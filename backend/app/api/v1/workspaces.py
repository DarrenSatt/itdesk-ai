import hashlib
import secrets
from typing import Annotated, Any, Literal
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from app.core.access import Desk, database, scoped

router = APIRouter(prefix="/api/v1")
DB = Annotated[Desk, Depends(database)]
Org = Annotated[Desk, Depends(scoped)]
Role = Literal["employee", "technician", "manager", "org_admin"]
Row = dict[str, Any]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Name(Input):
    name: str = Field(min_length=1, max_length=80)


class Invitation(Input):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+$", max_length=254)
    role: Role


class Join(Input):
    code: str = Field(min_length=32, max_length=100)


class Change(Input):
    role: Role
    active: bool


@router.get("/me")
async def me(d: DB) -> Row:
    profile = await d.one("SELECT id,name FROM desk.profiles WHERE id=:uid")
    orgs = await d.rows("""SELECT o.id,o.name,m.role FROM desk.memberships m JOIN desk.organisations o ON m.org_id=o.id
        WHERE m.user_id=:uid AND m.active AND o.active ORDER BY o.name""")
    return {**profile, "platform": d.user.platform, "orgs": orgs}


@router.patch("/me")
async def profile(data: Name, d: DB) -> Row:
    return await d.one(
        "UPDATE desk.profiles SET name=:name WHERE id=:uid RETURNING name", name=data.name
    )


@router.post("/orgs", status_code=201)
async def create(data: Name, d: DB) -> Row:
    if not d.user.platform:
        raise HTTPException(403, "Only platform administrators can create workspaces")
    d.org = uuid4()
    await d.context(org=d.org)
    await d.rows("INSERT INTO desk.organisations(id,name) VALUES(:org,:name)", name=data.name)
    await d.rows("INSERT INTO desk.memberships(org_id,user_id,role) VALUES(:org,:uid,'org_admin')")
    await d.audit("Created organisation", d.org)
    return {"id": d.org}


@router.patch("/orgs/{org_id}/settings")
async def settings(data: Name, d: Org) -> Row:
    d.require("org_admin")
    row = await d.one(
        "UPDATE desk.organisations SET name=:name WHERE id=:org RETURNING id", name=data.name
    )
    await d.audit("Renamed organisation", row["id"])
    return row


@router.get("/orgs/{org_id}/members")
async def members(d: Org) -> list[Row]:
    d.require("org_admin", "manager", "technician")
    return await d.rows(
        """SELECT m.user_id id,p.name,m.role,m.active FROM desk.memberships m JOIN desk.profiles p ON m.user_id=p.id
       WHERE m.org_id=:org AND (:admin OR (m.active AND p.active AND m.role='technician')) ORDER BY p.name""",
        admin=d.role == "org_admin",
    )


@router.patch("/orgs/{org_id}/members/{member}")
async def change(member: UUID, data: Change, d: Org) -> Row:
    d.require("org_admin")
    if member == d.user.uid:
        raise HTTPException(409, "Another administrator must change your access")
    await d.one("SELECT id FROM desk.organisations WHERE id=:org FOR UPDATE")
    d = await scoped(d.org or member, d)
    d.require("org_admin")
    result = await d.one(
        """UPDATE desk.memberships SET role=CAST(:role AS desk.member_role),active=:active
      WHERE org_id=:org AND user_id=:member RETURNING user_id""",
        member=member,
        **data.model_dump(),
    )
    await d.audit("Changed membership to " + (data.role if data.active else "inactive"), member)
    return result


@router.post("/orgs/{org_id}/invitations")
async def invite(data: Invitation, d: Org) -> Row:
    d.require("org_admin")
    code = secrets.token_urlsafe(32)
    row = await d.one(
        """INSERT INTO desk.invitations(org_id,email,role,digest,expires_at)
      VALUES(:org,:email,CAST(:role AS desk.member_role),:digest,now()+interval '24 hours')
      ON CONFLICT(org_id,email) WHERE NOT used DO UPDATE SET digest=excluded.digest,role=excluded.role,expires_at=excluded.expires_at RETURNING id""",
        email=data.email.lower(),
        role=data.role,
        digest=hashlib.sha256(code.encode()).hexdigest(),
    )
    await d.audit("Issued invitation", row["id"])
    return {"code": code}


@router.post("/join")
async def join(data: Join, d: DB) -> Row:
    digest = hashlib.sha256(data.code.encode()).hexdigest()
    await d.context(invite=digest)
    row = await d.one(
        """UPDATE desk.invitations SET used=true WHERE digest=:digest AND email=:email
        AND NOT used AND expires_at>now() RETURNING org_id,role""",
        digest=digest,
        email=d.user.email,
    )
    d.org = row["org_id"]
    await d.context(org=d.org, joining="yes")
    await d.one(
        """INSERT INTO desk.memberships(org_id,user_id,role) VALUES(:org,:uid,CAST(:role AS desk.member_role))
        ON CONFLICT DO NOTHING RETURNING user_id""",
        role=row["role"],
    )
    await d.audit("Joined organisation", d.user.uid)
    return {"id": d.org}


@router.get("/orgs/{org_id}/audit")
async def audit(d: Org, q: str = "") -> list[Row]:
    d.require("org_admin")
    return await d.rows(
        "SELECT * FROM desk.audit_events WHERE org_id=:org AND action ILIKE :pattern ORDER BY created_at DESC LIMIT 100",
        pattern="%" + q[:100] + "%",
    )
