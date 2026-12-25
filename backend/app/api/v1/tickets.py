from uuid import UUID
from typing import Literal
from fastapi import APIRouter, Header, HTTPException,Query
from pydantic import Field
from app.api.v1.workspaces import Org,Row,Input

router=APIRouter(prefix="/api/v1/orgs/{org_id}")
projection="""SELECT t.*,p.name assignee_name FROM desk.tickets t
LEFT JOIN desk.profiles p ON p.id=t.assignee WHERE t.org_id=:org """

@router.get("/dashboard")
async def dashboard(d:Org)->Row:
    groups={}
    for key in ("status","priority"):
        rows=await d.rows(f"SELECT {key} AS label,count(*) AS n FROM desk.tickets WHERE org_id=:org GROUP BY {key}")
        groups[key]={r["label"]:r["n"] for r in rows}
    return {**groups,"recent":await d.rows(projection+" ORDER BY t.updated_at DESC LIMIT 6")}
