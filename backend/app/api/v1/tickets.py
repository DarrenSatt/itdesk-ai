from typing import Annotated, Literal
from uuid import UUID

from fastapi import APIRouter, Header, HTTPException, Query
from pydantic import Field

from app.api.v1.workspaces import Input, Org, Row

router = APIRouter(prefix="/api/v1/orgs/{org_id}")
TICKET_OPERATORS = ("technician", "org_admin")
projection = """SELECT t.*,p.name assignee_name FROM desk.tickets t
LEFT JOIN desk.profiles p ON p.id=t.assignee WHERE t.org_id=:org """


@router.get("/dashboard")
async def dashboard(d: Org) -> Row:
    groups = {}
    for key in ("status", "priority"):
        rows = await d.rows(
            f"SELECT {key} AS label,count(*) AS n FROM desk.tickets WHERE org_id=:org GROUP BY {key}"
        )
        groups[key] = {r["label"]: r["n"] for r in rows}
    return {**groups, "recent": await d.rows(projection + " ORDER BY t.updated_at DESC LIMIT 6")}


Priority = Literal["low", "normal", "high", "urgent"]


class New(Input):
    title: str = Field(min_length=1, max_length=160)
    description: str = Field(min_length=1, max_length=6000)
    category: str = Field(min_length=1, max_length=60)
    priority: Priority


class Edit(Input):
    assignee: UUID | None = None
    category: str = Field(min_length=1, max_length=60)
    priority: Priority


class Message(Input):
    body: str = Field(min_length=1, max_length=4000)
    internal: bool = False


class Transition(Input):
    target: str
    reason: str = Field(min_length=1, max_length=1000)


@router.get("/tickets")
async def listing(
    d: Org,
    q: str = Query("", max_length=160),
    status: str = "",
    priority: str = "",
    sort: Literal["recent", "oldest", "title"] = "recent",
    cursor: UUID | None = None,
) -> Row:
    column = {"recent": "updated_at", "oldest": "created_at", "title": "title"}[sort]
    descending = sort == "recent"
    op = "<" if descending else ">"
    direction = "DESC" if descending else "ASC"
    args: Row = {}
    after = ""
    if cursor:
        anchor = await d.one(
            f"SELECT {column} FROM desk.tickets WHERE org_id=:org AND id=:id", id=cursor
        )
        args = {"anchor": anchor[column], "cursor": cursor}
        after = f" AND (t.{column},t.id) {op} (:anchor,:cursor)"
    rows = await d.rows(
        projection
        + """ AND (t.title ILIKE :q OR t.description ILIKE :q OR t.number::text ILIKE :q)
      AND (:status='' OR t.status=:status) AND (:priority='' OR t.priority=:priority) """
        + after
        + f" ORDER BY t.{column} {direction}, t.id {direction} LIMIT 21",
        q="%" + q + "%",
        status=status,
        priority=priority,
        **args,
    )
    return {"items": rows[:20], "next": rows[19]["id"] if len(rows) > 20 else None}


@router.post("/tickets", status_code=201)
async def create(data: New, d: Org, idempotency_key: Annotated[UUID, Header()]) -> Row:
    d.require("employee")
    rows = await d.rows(
        """INSERT INTO desk.tickets(org_id,requester,request_key,title,description,category,priority)
    VALUES(:org,:uid,:key,:title,:description,:category,:priority)
    ON CONFLICT(org_id,requester,request_key) DO NOTHING RETURNING id""",
        key=idempotency_key,
        **data.model_dump(),
    )
    if rows:
        await d.audit("Opened ticket", rows[0]["id"], True)
        return rows[0]
    prev = await d.one(
        "SELECT * FROM desk.tickets WHERE org_id=:org AND requester=:uid AND request_key=:key",
        key=idempotency_key,
    )
    if any(prev[k] != v for k, v in data.model_dump().items()):
        raise HTTPException(409, "Request key already used")
    return {"id": prev["id"]}


@router.get("/tickets/{ticket}")
async def detail(ticket: UUID, d: Org) -> Row:
    row = await d.one(projection + " AND t.id=:id", id=ticket)
    row["messages"] = await d.rows(
        """SELECT m.*,p.name FROM desk.ticket_messages m LEFT JOIN desk.profiles p ON p.id=m.author
      WHERE m.org_id=:org AND m.ticket_id=:id ORDER BY m.created_at""",
        id=ticket,
    )
    row["history"] = await d.rows(
        "SELECT action,created_at FROM desk.audit_events WHERE org_id=:org AND ticket_id=:id ORDER BY created_at",
        id=ticket,
    )
    return row


async def lock(d: Org, ticket: UUID, version: int) -> Row:
    row = await d.one(
        "SELECT * FROM desk.tickets WHERE org_id=:org AND id=:id FOR UPDATE", id=ticket
    )
    if row["version"] != version:
        raise HTTPException(409, "Ticket changed. Refresh before saving.")
    return row


@router.patch("/tickets/{ticket}")
async def edit(ticket: UUID, data: Edit, d: Org, if_match: int = Header()) -> Row:
    d.require(*TICKET_OPERATORS)
    row = await lock(d, ticket, if_match)
    if row["status"] in ("resolved", "closed"):
        raise HTTPException(409, "Reopen first")
    status = row["status"]
    if data.assignee:
        await d.one(
            """SELECT user_id FROM desk.memberships m JOIN desk.profiles p ON p.id=m.user_id
        WHERE m.org_id=:org AND m.user_id=:who AND m.role='technician' AND m.active AND p.active""",
            who=data.assignee,
        )
        if data.assignee != row["assignee"]:
            status = "assigned"
    elif row["assignee"]:
        raise HTTPException(422, "Select a technician")
    await d.rows(
        """UPDATE desk.tickets SET category=:category,priority=:priority,assignee=:assignee,status=:status,
      verified_at=NULL,version=version+1 WHERE org_id=:org AND id=:id""",
        id=ticket,
        status=status,
        **data.model_dump(),
    )
    await d.audit(f"Updated {data.category} · {data.priority} · {status}", ticket, True)
    return {"id": ticket}


@router.post("/tickets/{ticket}/messages")
async def message(ticket: UUID, data: Message, d: Org, if_match: int = Header()) -> Row:
    d.require("employee", *TICKET_OPERATORS)
    if data.internal:
        d.require(*TICKET_OPERATORS)
    row = await lock(d, ticket, if_match)
    if row["status"] in ("resolved", "closed"):
        raise HTTPException(409, "Reopen first")
    await d.rows(
        "INSERT INTO desk.ticket_messages(org_id,ticket_id,author,body,internal) VALUES(:org,:id,:uid,:body,:internal)",
        id=ticket,
        **data.model_dump(),
    )
    await d.rows(
        "UPDATE desk.tickets SET version=version+1 WHERE org_id=:org AND id=:id", id=ticket
    )
    if not data.internal:
        await d.audit("Posted a reply", ticket, True)
    return {"id": ticket}


edges = {
    "assigned": ["in_progress"],
    "in_progress": ["awaiting_requester", "escalated", "resolved"],
    "awaiting_requester": ["in_progress", "resolved"],
    "escalated": ["in_progress"],
    "resolved": ["closed", "in_progress"],
    "closed": ["in_progress"],
}


@router.post("/tickets/{ticket}/transition")
async def transition(ticket: UUID, data: Transition, d: Org, if_match: int = Header()) -> Row:
    d.require("employee", *TICKET_OPERATORS)
    row = await lock(d, ticket, if_match)
    old, new = row["status"], data.target
    if d.role == "employee" and row["requester"] != d.user.uid:
        raise HTTPException(403)
    if (
        d.role == "employee"
        and new == "verify"
        and old in ("awaiting_requester", "in_progress")
        and not row["verified_at"]
    ):
        await d.rows(
            "UPDATE desk.tickets SET verified_at=now(),version=version+1 WHERE org_id=:org AND id=:id",
            id=ticket,
        )
    else:
        if d.role == "employee" and not (old in ("resolved", "closed") and new == "in_progress"):
            raise HTTPException(403)
        if new not in edges.get(old, []):
            raise HTTPException(409, "Invalid transition")
        if new == "resolved" and not row["verified_at"]:
            raise HTTPException(409, "Requester confirmation required")
        await d.rows(
            """UPDATE desk.tickets SET status=:status,version=version+1,
          verified_at=CASE WHEN :status IN ('resolved','closed') THEN verified_at END,
          resolution=CASE WHEN :status='resolved' THEN :reason WHEN :status='closed' THEN resolution END
          WHERE org_id=:org AND id=:id""",
            status=new,
            reason=data.reason,
            id=ticket,
        )
    await d.rows(
        "INSERT INTO desk.ticket_messages(org_id,ticket_id,author,body) VALUES(:org,:id,:uid,:body)",
        id=ticket,
        body=data.reason,
    )
    await d.audit(
        "Requester confirmed resolution" if new == "verify" else "Changed status to " + new,
        ticket,
        True,
    )
    return {"id": ticket}
