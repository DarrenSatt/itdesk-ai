import { useState } from "react";
import { api } from "../lib/session";
import { useQuery } from "@tanstack/react-query";
export type Member = {
  id: string;
  name: string;
  role: string;
  active: boolean;
};
export type User = {
  id: string;
  name: string;
  platform: boolean;
  orgs: Member[];
};
export const label = (s: string) =>
  s.replaceAll("_", " ").replace(/^./, (x) => x.toUpperCase());
const roles = ["employee", "technician", "manager", "org_admin"].map((x) => (
  <option key={x} value={x}>
    {label(x)}
  </option>
));
export function People({
  base,
  user,
  run,
}: {
  base: string;
  user: User;
  run: Run;
}) {
  const [code, setCode] = useState("");
  const list = useQuery({
    queryKey: [base, "members"],
    queryFn: () => api<Member[]>(base + "/members"),
  });
  return (
    <>
      <form
        className="panel line"
        onSubmit={(e) => {
          e.preventDefault();
          setCode("");
          const data = Object.fromEntries(new FormData(e.currentTarget));
          run(async () =>
            setCode(
              (await api<{ code: string }>(base + "/invitations", data)).code,
            ),
          );
        }}
      >
        <label>
          Invite by email address
          <input required name="email" type="email" />
        </label>
        <label>
          Role<select name="role">{roles}</select>
        </label>
        <button>Create invitation</button>
      </form>
      {code && (
        <div className="panel">
          Share this single-use code privately with the recipient. It expires in
          24 hours.
          <input
            aria-label="Invitation code"
            readOnly
            value={code}
            onFocus={(e) => e.target.select()}
          />
        </div>
      )}
      <section className="panel">
        {list.isPending
          ? "Loading members…"
          : list.isError
            ? "Could not load members"
            : list.data.map((m) => (
                <form
                  className="line member"
                  key={m.id + m.role + m.active}
                  onSubmit={(e) => {
                    e.preventDefault();
                    const f = new FormData(e.currentTarget);
                    run(() =>
                      api(
                        base + "/members/" + m.id,
                        { role: f.get("role"), active: f.has("active") },
                        "PATCH",
                      ),
                    );
                  }}
                >
                  <strong>{m.name}</strong>
                  {m.id === user.id ? (
                    "You · Administrator"
                  ) : (
                    <>
                      <select
                        aria-label={"Role for " + m.name}
                        name="role"
                        defaultValue={m.role}
                      >
                        {roles}
                      </select>
                      <label>
                        <input
                          type="checkbox"
                          name="active"
                          defaultChecked={m.active}
                        />{" "}
                        Active
                      </label>
                      <button className="secondary">Save</button>
                    </>
                  )}
                </form>
              ))}
      </section>
    </>
  );
}
export type Run = (task: () => Promise<unknown>) => void;
export function Settings({
  user,
  org,
  run,
}: {
  user: User;
  org?: Member;
  run: Run;
}) {
  const [q, set] = useState("");
  const audit = useQuery({
    enabled: org?.role === "org_admin",
    queryKey: [org?.id, "audit", q],
    queryFn: () =>
      api<{ id: string; action: string; created_at: string; target: string }[]>(
        "/orgs/" + org?.id + "/audit?q=" + encodeURIComponent(q),
      ),
  });
  return (
    <>
      {[
        ["Display name", "/me", user.name],
        ["Join with invitation code", "/join", ""],
        ...(user.platform ? [["Create organisation", "/orgs", ""]] : []),
        ...(org?.role === "org_admin"
          ? [["Organisation name", "/orgs/" + org.id + "/settings", org.name]]
          : []),
      ].map(([title, path, value]) => (
        <form
          key={path + value}
          className="line panel"
          onSubmit={(e) => {
            e.preventDefault();
            const f = new FormData(e.currentTarget);
            run(() =>
              api(path, Object.fromEntries(f), value ? "PATCH" : "POST"),
            );
          }}
        >
          <label>
            {title}
            <input
              required
              defaultValue={value}
              name={path === "/join" ? "code" : "name"}
            />
          </label>
          <button>
            {value ? "Save" : path === "/join" ? "Join" : "Create"}
          </button>
        </form>
      ))}
      {org?.role === "org_admin" && (
        <section className="panel">
          <h2>Audit history</h2>
          <input
            aria-label="Search audit history"
            placeholder="Search actions"
            value={q}
            onChange={(e) => set(e.target.value)}
          />
          {audit.isError
            ? "Audit unavailable"
            : audit.data?.map((a) => (
                <p key={a.id}>
                  {a.action} · {new Date(a.created_at).toLocaleString()} ·{" "}
                  {a.target}
                </p>
              ))}
        </section>
      )}
    </>
  );
}
