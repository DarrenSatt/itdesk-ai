from collections.abc import AsyncIterator
from dataclasses import dataclass
from functools import lru_cache
from typing import Annotated, Any
from uuid import UUID

import jwt
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncConnection


@lru_cache
def keys(issuer: str) -> jwt.PyJWKClient:
    return jwt.PyJWKClient(issuer + "/.well-known/jwks.json", timeout=5)


@dataclass
class Identity:
    uid: UUID
    email: str
    platform: bool


def identify(
    request: Request, auth: Annotated[HTTPAuthorizationCredentials, Depends(HTTPBearer())]
) -> Identity:
    cfg = request.app.state.settings
    issuer = cfg.auth_issuer or (
        cfg.supabase_url.rstrip("/") + "/auth/v1" if cfg.supabase_url else None
    )
    if not issuer:
        raise HTTPException(503, "Configure Supabase Auth first")
    try:
        key = keys(issuer).get_signing_key_from_jwt(auth.credentials)
        claims = jwt.decode(
            auth.credentials,
            key.key,
            algorithms=["ES256", "RS256"],
            issuer=issuer,
            audience=cfg.auth_audience,
            leeway=10,
            options={"require": ["exp", "iat", "sub", "email"]},
        )
        uid = UUID(claims["sub"])
        if (
            claims.get("role") != "authenticated"
            or not claims["email"]
            or claims.get("is_anonymous")
        ):
            raise ValueError
        return Identity(uid, claims["email"].lower(), str(uid) == cfg.platform_user_id)
    except (jwt.PyJWTError, ValueError, TypeError, AttributeError) as exc:
        print("AUTH ERROR:", type(exc).__name__, flush=True)
        raise HTTPException(401, "Sign in again") from None


@dataclass
class Desk:
    conn: AsyncConnection
    user: Identity
    org: UUID | None = None
    role: str = ""

    async def rows(self, sql: str, **params: Any) -> list[dict[str, Any]]:
        result = await self.conn.execute(
            text(sql), {"uid": self.user.uid, "org": self.org, **params}
        )
        return [dict(row) for row in result.mappings()] if result.returns_rows else []

    async def one(self, sql: str, **params: Any) -> dict[str, Any]:
        rows = await self.rows(sql, **params)
        if not rows:
            raise HTTPException(404, "Record unavailable")
        return rows[0]

    async def context(self, **values: Any) -> None:
        for k, v in values.items():
            await self.rows("SELECT set_config(:key,:val,true)", key="desk." + k, val=str(v))

    def require(self, *roles: str) -> None:
        if self.role not in roles:
            raise HTTPException(403, "Permission denied")

    async def audit(self, action: str, target: UUID, ticket: bool = False) -> None:
        await self.rows(
            "INSERT INTO desk.audit_events(org_id,actor,action,target,ticket_id) VALUES(:org,:uid,:action,:target,:ticket)",
            action=action,
            target=target,
            ticket=target if ticket else None,
        )


async def database(
    request: Request, user: Annotated[Identity, Depends(identify)]
) -> AsyncIterator[Desk]:
    engine = request.app.state.engine
    if engine is None:
        raise HTTPException(503, "Database unavailable")
    async with engine.begin() as conn:
        d = Desk(conn, user)
        await d.context(uid=user.uid, platform="yes" if user.platform else "no")
        await d.rows(
            "INSERT INTO desk.profiles(id,name) VALUES(:uid,:name) ON CONFLICT DO NOTHING",
            name=user.email.split("@")[0][:80],
        )
        await d.one("SELECT id FROM desk.profiles WHERE id=:uid AND active")
        yield d


async def scoped(org_id: UUID, d: Annotated[Desk, Depends(database)]) -> Desk:
    d.org = org_id
    row = await d.one("""SELECT role FROM desk.memberships m JOIN desk.organisations o ON o.id=m.org_id
        WHERE m.user_id=:uid AND m.org_id=:org AND m.active AND o.active""")
    d.role = row["role"]
    await d.context(org=org_id, role=d.role)
    return d
