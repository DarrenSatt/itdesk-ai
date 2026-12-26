"""Allow organisation administrators to manage their own tenant's queue."""

from alembic import op

revision = "0003_admin_tickets"
down_revision = "0002_desk"


def _policies(include_admin: bool) -> None:
    tenant = "org_id = desk.ctx('org')::uuid"
    requester = "requester = desk.ctx('uid')::uuid"
    admin = " OR desk.ctx('role') = 'org_admin'" if include_admin else ""
    staff = f"desk.ctx('role') IN ('technician','manager'){admin}"
    read = f"{tenant} AND ({staff} OR {requester})"
    update = f"{tenant} AND (desk.ctx('role') = 'technician'{admin} OR {requester})"
    messages = f"""{tenant} AND (NOT internal OR {staff})
        AND EXISTS (SELECT 1 FROM desk.tickets t
            WHERE t.org_id = ticket_messages.org_id AND t.id = ticket_messages.ticket_id)"""

    op.execute("SET LOCAL lock_timeout = '5s'")
    op.execute(f"ALTER POLICY visible ON desk.tickets USING ({read})")
    op.execute(
        f"ALTER POLICY change ON desk.tickets USING ({update}) WITH CHECK ({update})"
    )
    op.execute(f"ALTER POLICY visible ON desk.ticket_messages USING ({messages})")
    op.execute(f"ALTER POLICY add_row ON desk.ticket_messages WITH CHECK ({messages})")


def upgrade() -> None:
    _policies(True)


def downgrade() -> None:
    _policies(False)
