-- Isolated local PostgreSQL only. Requires migration owner with BYPASSRLS.
BEGIN;
DO $$ BEGIN IF to_regclass('auth.users') IS NOT NULL THEN RAISE EXCEPTION 'Use a disposable standalone database'; END IF; END $$;
INSERT INTO desk.profiles(id,name)
SELECT md5('user'||i)::uuid, (ARRAY['Alex','Jo','Sam','Kim','Ash','Lee'])[i] FROM generate_series(1,6) i ON CONFLICT DO NOTHING;
INSERT INTO desk.organisations(id,name) VALUES(md5('north')::uuid,'North Studio'),(md5('south')::uuid,'South Studio') ON CONFLICT DO NOTHING;
INSERT INTO desk.memberships(org_id,user_id,role)
SELECT md5(case when i=4 then 'south' else 'north' end)::uuid,md5('user'||i)::uuid,
(ARRAY['employee','technician','org_admin','employee','manager','employee'])[i]::desk.member_role FROM generate_series(1,6) i ON CONFLICT DO NOTHING;
INSERT INTO desk.tickets(org_id,id,requester,title,description,category,priority,request_key)
SELECT md5(s)::uuid,md5('ticket'||s)::uuid,md5(case when s='north' then 'user1' else 'user4' end)::uuid,'Printer offline','The shared printer is offline.','Hardware','normal',md5(s)::uuid FROM unnest(ARRAY['north','south']) s ON CONFLICT DO NOTHING;
INSERT INTO desk.ticket_messages(org_id,id,ticket_id,author,body) VALUES(md5('north')::uuid,md5('message')::uuid,md5('ticketnorth')::uuid,md5('user2')::uuid,'Can you check the power light?') ON CONFLICT DO NOTHING;
COMMIT;
