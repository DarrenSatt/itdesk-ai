import os
import time
from hashlib import md5
from types import SimpleNamespace
from uuid import UUID, uuid4

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric import ec
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def fixture_id(name):
    return str(UUID(md5(name.encode(), usedforsecurity=False).hexdigest()))


issuer = "https://identity.example.test/auth/v1"


@pytest.fixture
def signed(monkeypatch):
    key = ec.generate_private_key(ec.SECP256R1())
    monkeypatch.setattr(
        "app.core.access.keys",
        lambda url: SimpleNamespace(
            get_signing_key_from_jwt=lambda token: SimpleNamespace(key=key.public_key())
        ),
    )

    def token(i, expiry=600):
        now = int(time.time())
        claims = {
            "iss": issuer,
            "sub": fixture_id(f"user{i}"),
            "email": f"user{i}@example.test",
            "iat": now,
            "exp": now + expiry,
            "aud": "authenticated",
            "role": "authenticated",
        }
        return {"Authorization": "Bearer " + jwt.encode(claims, key, algorithm="ES256")}

    return token


def test_invalid_sessions(signed):
    with TestClient(create_app(Settings(auth_issuer=issuer, database_url=None))) as client:
        for headers in [{}, {"Authorization": "Bearer invalid"}, signed(1, -60)]:
            assert client.get("/api/v1/me", headers=headers).status_code == 401


@pytest.mark.skipif(
    not os.getenv("TEST_DATABASE_URL"), reason="Needs a fresh seeded local test database"
)
def test_workflow(signed):
    cfg = Settings(
        auth_issuer=issuer,
        platform_user_id=fixture_id("user7"),
        database_url=os.environ["TEST_DATABASE_URL"],
    )
    with TestClient(create_app(cfg)) as client:
        root = "/orgs/" + fixture_id("north")

        def req(i, method, path, data=None, status=200, **headers):
            r = client.request(
                method, "/api/v1" + path, headers={**signed(i), **headers}, json=data
            )
            assert r.status_code == status, (method, path, r.text)
            return r.json()

        assert req(1, "GET", "/ready")["database"] == "connected"
        assert req(1, "GET", "/me")["orgs"][0]["role"] == "employee"
        req(1, "POST", "/orgs", {"name": "Unauthorised"}, 403)
        new = req(7, "POST", "/orgs", {"name": "Test"}, 201)["id"]
        req(7, "PATCH", "/orgs/" + new + "/settings", {"name": "Renamed"})
        req(1, "GET", root + "/members", status=403)
        req(4, "GET", root + "/members", status=404)
        code = req(
            3, "POST", root + "/invitations", {"email": "user8@example.test", "role": "employee"}
        )["code"]
        req(9, "POST", "/join", {"code": code}, 404)
        req(8, "POST", "/join", {"code": code})
        req(8, "POST", "/join", {"code": code}, 404)
        change = root + "/members/" + fixture_id("user8")
        req(8, "PATCH", change, {"role": "org_admin", "active": True}, 403)
        req(3, "PATCH", change, {"role": "employee", "active": False})
        req(8, "GET", root + "/dashboard", status=404)
        url = root + "/tickets"
        data = {
            "title": "VPN error",
            "description": "Cannot connect",
            "category": "Network",
            "priority": "high",
        }
        key = {"Idempotency-Key": str(uuid4())}
        req(1, "POST", url, {**data, "title": ""}, 422, **key)
        result = req(1, "POST", url, data, 201, **key)
        assert req(1, "POST", url, data, 201, **key) == result
        assert len(req(2, "GET", url + "?q=VPN&priority=high")["items"]) == 1
        ticket = url + "/" + result["id"]
        for i in [3, 4, 6]:
            req(i, "GET", ticket, status=404)
        assert req(5, "GET", ticket)["status"] == "open"

        def update(i, path, body, v, status=200):
            req(i, "POST" if path else "PATCH", ticket + path, body, status, **{"If-Match": str(v)})

        edit = {"priority": "high", "category": "Network", "assignee": fixture_id("user2")}
        update(1, "", edit, 1, 403)
        update(2, "", {**edit, "assignee": fixture_id("user4")}, 1, 404)
        update(2, "", edit, 1)
        update(2, "", edit, 1, 409)
        update(2, "/messages", {"body": "Please reconnect"}, 2)
        update(2, "/messages", {"body": "Private", "internal": True}, 3)
        assert len(req(1, "GET", ticket)["messages"]) == 1

        def step(i, target, v, status=200):
            update(i, "/transition", {"target": target, "reason": "Test response"}, v, status)

        step(2, "closed", 4, 409)
        step(2, "in_progress", 4)
        step(2, "resolved", 5, 409)
        step(2, "awaiting_requester", 5)
        step(1, "verify", 6)
        step(2, "resolved", 7)
        assert req(2, "GET", root + "/dashboard")["status"]["resolved"] == 1
        step(2, "closed", 8)
        step(1, "in_progress", 9)
        assert req(1, "GET", ticket)["verified_at"] is None
        assert req(3, "GET", root + "/audit")

        for n in range(21):
            req(
                1,
                "POST",
                url,
                {**data, "title": f"Page {n}"},
                201,
                **{"Idempotency-Key": str(uuid4())},
            )
        for sort in ("recent", "oldest", "title"):
            first = req(2, "GET", url + "?q=Page&sort=" + sort)
            second = req(2, "GET", url + "?q=Page&sort=" + sort + "&cursor=" + first["next"])
            assert len({r["id"] for r in first["items"] + second["items"]}) == 21
            assert second["next"] is None
