"""Private workspace data. Run as the schema owner, never the application role."""

from alembic import op

revision = "0002_desk"
down_revision = "0001_vector_foundation"


def upgrade():
    op.execute("CREATE SCHEMA desk")
    op.execute("REVOKE ALL ON SCHEMA desk FROM PUBLIC")
    op.execute("GRANT USAGE ON SCHEMA desk TO itdesk_app")
    op.execute("""CREATE FUNCTION desk.ctx(k text) RETURNS text LANGUAGE sql STABLE AS
        $$ SELECT nullif(current_setting('desk.' || k,true),'') $$""")
    op.execute("""CREATE FUNCTION desk.touch() RETURNS trigger LANGUAGE plpgsql AS
        $$ BEGIN NEW.updated_at=now(); RETURN NEW; END $$""")
    op.execute(
        "CREATE TYPE desk.member_role AS ENUM ('employee','technician','manager','org_admin')"
    )
    tables = {
        "profiles": "id uuid PRIMARY KEY, name text NOT NULL, active boolean NOT NULL DEFAULT true",
        "organisations": "id uuid PRIMARY KEY DEFAULT gen_random_uuid(), name text NOT NULL, active boolean NOT NULL DEFAULT true",
        "memberships": """user_id uuid REFERENCES desk.profiles, role desk.member_role NOT NULL,
        active boolean NOT NULL DEFAULT true, PRIMARY KEY(org_id,user_id)""",
        "invitations": """id uuid PRIMARY KEY DEFAULT gen_random_uuid(), email text NOT NULL,
        role desk.member_role NOT NULL, digest text UNIQUE NOT NULL, expires_at timestamptz NOT NULL,
        used boolean NOT NULL DEFAULT false""",
        "tickets": """id uuid DEFAULT gen_random_uuid(), PRIMARY KEY(org_id,id),
        number bigint GENERATED ALWAYS AS IDENTITY UNIQUE, requester uuid NOT NULL, assignee uuid,
        title text NOT NULL CHECK(length(trim(title)) BETWEEN 1 AND 160), description text NOT NULL,
        category text NOT NULL, priority text NOT NULL CHECK(priority IN ('low','normal','high','urgent')),
        status text NOT NULL DEFAULT 'open' CHECK(status IN ('open','assigned','in_progress','awaiting_requester','escalated','resolved','closed')),
        verified_at timestamptz, resolution text, version int NOT NULL DEFAULT 1,
        request_key uuid NOT NULL, UNIQUE(org_id,requester,request_key),
        CHECK(status NOT IN ('resolved','closed') OR (verified_at IS NOT NULL AND resolution IS NOT NULL)),
        FOREIGN KEY(org_id,requester) REFERENCES desk.memberships,
        FOREIGN KEY(org_id,assignee) REFERENCES desk.memberships""",
        "ticket_messages": """id uuid PRIMARY KEY DEFAULT gen_random_uuid(),ticket_id uuid NOT NULL,
        author uuid NOT NULL, body text NOT NULL, internal boolean NOT NULL DEFAULT false,
        FOREIGN KEY(org_id,author) REFERENCES desk.memberships,
        FOREIGN KEY(org_id,ticket_id) REFERENCES desk.tickets""",
        "audit_events": """id uuid PRIMARY KEY DEFAULT gen_random_uuid(),actor uuid NOT NULL,
        action text NOT NULL, target uuid NOT NULL, ticket_id uuid,
        FOREIGN KEY(org_id,ticket_id) REFERENCES desk.tickets""",
    }
    for table, fields in tables.items():
        scope = (
            ""
            if table in ("profiles", "organisations")
            else "org_id uuid NOT NULL REFERENCES desk.organisations,"
        )
        op.execute(f"""CREATE TABLE desk.{table} ({scope}{fields},
          created_at timestamptz NOT NULL DEFAULT now(), updated_at timestamptz NOT NULL DEFAULT now())""")
        op.execute(
            f"CREATE TRIGGER touch BEFORE UPDATE ON desk.{table} FOR EACH ROW EXECUTE FUNCTION desk.touch()"
        )
        op.execute(f"ALTER TABLE desk.{table} ENABLE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE desk.{table} FORCE ROW LEVEL SECURITY")
        grants = (
            "SELECT,INSERT"
            if table in ("audit_events", "ticket_messages")
            else "SELECT,INSERT,UPDATE"
        )
        op.execute(f"GRANT {grants} ON desk.{table} TO itdesk_app")
    op.execute("""DO $$ BEGIN IF to_regclass('auth.users') IS NOT NULL THEN
      ALTER TABLE desk.profiles ADD FOREIGN KEY(id) REFERENCES auth.users(id); END IF; END $$""")
    for table, cols in [
        ("tickets", "org_id,status,updated_at"),
        ("tickets", "org_id,assignee"),
        ("memberships", "user_id,active"),
        ("ticket_messages", "org_id,ticket_id,created_at"),
        ("audit_events", "org_id,created_at"),
    ]:
        op.execute(f"CREATE INDEX ON desk.{table} ({cols})")
    op.execute(
        "CREATE UNIQUE INDEX pending_invite ON desk.invitations(org_id,email) WHERE NOT used"
    )
    uid = "desk.ctx('uid')::uuid"
    org = "desk.ctx('org')::uuid"
    role = "desk.ctx('role')"
    tenant = f"org_id={org}"
    admin = f"{role}='org_admin'"
    staff = f"{role} IN ('technician','manager')"
    platform = "desk.ctx('platform')='yes'"

    def policy(table, read, write=None):
        op.execute(f"CREATE POLICY visible ON desk.{table} FOR SELECT USING ({read})")
        write = write or read
        op.execute(
            f"CREATE POLICY add_row ON desk.{table} FOR INSERT WITH CHECK ({write})"
        )
        if table not in ("ticket_messages", "audit_events"):
            op.execute(
                f"CREATE POLICY change ON desk.{table} FOR UPDATE USING ({write}) WITH CHECK ({write})"
            )

    policy(
        "profiles",
        f"id={uid} OR EXISTS (SELECT 1 FROM desk.memberships m WHERE m.org_id={org} AND m.user_id=profiles.id)",
        f"id={uid}",
    )
    policy(
        "memberships",
        f"user_id={uid} OR ({tenant} AND ({admin} OR {staff} OR ({role}='employee' AND role='technician' AND active)))",
        f"{tenant} AND ({admin} OR ({platform} AND user_id={uid}) OR (user_id={uid} AND desk.ctx('joining')='yes'))",
    )
    policy(
        "organisations",
        f"id={org} OR EXISTS(SELECT 1 FROM desk.memberships m WHERE m.org_id=organisations.id AND m.user_id={uid} AND m.active)",
        f"id={org} AND ({admin} OR {platform})",
    )
    policy("invitations", f"({tenant} AND {admin}) OR digest=desk.ctx('invite')")
    policy(
        "tickets",
        f"{tenant} AND ({staff} OR requester={uid})",
        f"{tenant} AND ({role}='technician' OR requester={uid})",
    )
    policy(
        "ticket_messages",
        f"{tenant} AND (NOT internal OR {staff}) AND EXISTS(SELECT 1 FROM desk.tickets t WHERE t.org_id=ticket_messages.org_id AND t.id=ticket_id)",
    )
    policy(
        "audit_events",
        f"{tenant} AND ({admin} OR EXISTS(SELECT 1 FROM desk.tickets t WHERE t.org_id=audit_events.org_id AND t.id=ticket_id))",
        f"{tenant} AND actor={uid}",
    )


def downgrade():
    raise RuntimeError("Restore a reviewed backup instead of dropping workspace data")
