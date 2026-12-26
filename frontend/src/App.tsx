import { Tickets, Create, Conversation } from "./pages/Tickets";
import { useEffect, useState } from "react";
import {
  Link,
  NavLink,
  Routes,
  Route,
  Navigate,
  useNavigate,
  useLocation,
} from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import {
  Headset,
  LayoutDashboard,
  Ticket,
  Users,
  Settings as Cog,
  Menu,
  Plus,
  Clock,
  Inbox,
  CheckCircle,
  Flag,
} from "lucide-react";
import { auth, api } from "./lib/session";
import { Startup } from "./pages/Startup";
import { Login } from "./pages/Login";
import { People, Settings, label, type User, type Run } from "./pages/People";

export default function App() {
  const [session, set] = useState<string | null | undefined>();
  const [recover, recovery] = useState(location.pathname === "/recover");
  const cache = useQueryClient();
  useEffect(() => {
    const sub = auth?.onAuthStateChange((event, s) => {
      if (event === "SIGNED_OUT") cache.clear();
      if (event === "PASSWORD_RECOVERY") recovery(true);
      set(s?.user.id || null);
    });
    return () => sub?.data.subscription.unsubscribe();
  }, [cache]);
  if (!auth || location.pathname === "/health")
    return (
      <main className="login">
        <Startup />
      </main>
    );
  if (session === undefined) return <p role="status">Checking session…</p>;
  if (!session || recover)
    return (
      <Login
        recovery={recover && !!session}
        done={() => {
          recovery(false);
          history.replaceState(null, "", "/");
        }}
      />
    );
  return <Portal key={session} />;
}
function Portal() {
  const cache = useQueryClient(),
    nav = useNavigate(),
    path = useLocation().pathname;
  const [selected, select] = useState(""),
    [open, toggle] = useState(false),
    [notice, tell] = useState("");
  const me = useQuery({
    queryKey: ["me"],
    queryFn: () => api<User>("/me"),
    retry: false,
  });
  const org = me.data?.orgs.find((x) => x.id === selected) || me.data?.orgs[0];
  const base = "/orgs/" + org?.id;
  const run: Run = async (task) => {
    tell("");
    try {
      await task();
      await cache.invalidateQueries();
      tell("Saved successfully");
    } catch (e) {
      tell((e as Error).message);
    }
  };
  const logout = () => auth?.signOut({ scope: "local" });
  if (me.isPending) return <p role="status">Loading workspace…</p>;
  if (me.isError)
    return (
      <div className="panel" role="alert">
        {me.error.message} <button onClick={() => me.refetch()}>Retry</button>{" "}
        <button onClick={logout}>Sign out</button>
      </div>
    );
  const user = me.data,
    admin = org?.role === "org_admin";
  const links = [
    ["/", "Dashboard", LayoutDashboard],
    ["/tickets", "Tickets", Ticket],
    ...(admin ? [["/people", "People", Users] as const] : []),
    ["/settings", "Settings", Cog],
  ] as const;
  const heading = !org
    ? "Join a workspace"
    : path === "/tickets/new"
      ? "New ticket"
      : path.startsWith("/tickets/")
        ? "Ticket details"
        : links.find((x) => x[0] === path)?.[1] || "Dashboard";
  return (
    <div className="shell">
      <aside className={open ? "show" : ""}>
        <strong className="brand">
          <Headset />
          ITDesk AI
        </strong>
        <nav>
          {links.map(([url, title, Icon]) => (
            <NavLink
              to={url}
              key={url}
              onClick={() => {
                toggle(false);
                tell("");
              }}
            >
              <Icon />
              {title}
            </NavLink>
          ))}
        </nav>
      </aside>
      <div className="workspace">
        <header>
          <button
            className="mobile plain"
            aria-label="Toggle navigation"
            onClick={() => toggle(!open)}
          >
            <Menu />
          </button>
          {org && (
            <select
              aria-label="Organisation"
              value={org.id}
              onChange={(e) => {
                cache.removeQueries({
                  predicate: (q) => q.queryKey[0] !== "me",
                });
                select(e.target.value);
                tell("");
                nav("/");
              }}
            >
              {user.orgs.map((x) => (
                <option key={x.id} value={x.id}>
                  {x.name}
                </option>
              ))}
            </select>
          )}
          <details>
            <summary>{user.name} ▾</summary>
            <div className="panel">
              <Link to="/settings">Profile</Link>
              <button className="plain" onClick={logout}>
                Sign out
              </button>
            </div>
          </details>
        </header>
        <main key={base + org?.role}>
          <div className="line title">
            <h1>{heading}</h1>
            {org?.role === "employee" && path !== "/tickets/new" && (
              <Link className="action" to="/tickets/new">
                <Plus />
                New ticket
              </Link>
            )}
          </div>
          {notice && (
            <button role="status" className="plain" onClick={() => tell("")}>
              {notice} ×
            </button>
          )}
          {!org ? (
            <Settings user={user} run={run} />
          ) : (
            <Routes>
              <Route
                path="/"
                element={<Dashboard role={org.role} base={base} />}
              />
              <Route
                path="/tickets"
                element={<Tickets base={base} role={org.role} run={run} />}
              />
              <Route
                path="/tickets/new"
                element={<Create base={base} role={org.role} run={run} />}
              />
              <Route
                path="/tickets/:id"
                element={<Conversation base={base} role={org.role} run={run} />}
              />
              <Route
                path="/settings"
                element={<Settings user={user} org={org} run={run} />}
              />
              {admin && (
                <Route
                  path="/people"
                  element={<People user={user} base={base} run={run} />}
                />
              )}
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          )}
        </main>
      </div>
    </div>
  );
}
export type TicketRow = {
  id: string;
  number: number;
  title: string;
  priority: string;
  status: string;
  updated_at: string;
  assignee_name?: string;
};
export function Queue({ items }: { items: TicketRow[] }) {
  return items.length ? (
    <div className="table">
      <table>
        <thead>
          <tr>
            {["Ticket", "Status", "Priority", "Assigned to", "Updated"].map(
              (x) => (
                <th key={x}>{x}</th>
              ),
            )}
          </tr>
        </thead>
        <tbody>
          {items.map((t) => (
            <tr key={t.id}>
              <td>
                <Link to={"/tickets/" + t.id}>
                  #{t.number} · {t.title}
                </Link>
              </td>
              <td>
                <span className={"tag " + t.status}>{label(t.status)}</span>
              </td>
              <td className={t.priority}>{label(t.priority)}</td>
              <td>{t.assignee_name || "Unassigned"}</td>
              <td>{new Date(t.updated_at).toLocaleDateString("en-GB")}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  ) : (
    <p>No tickets to display.</p>
  );
}
function Dashboard({ base, role }: { base: string; role: string }) {
  const result = useQuery({
    queryKey: [base, role, "summary"],
    queryFn: () =>
      api<{
        status: Record<string, number>;
        priority: Record<string, number>;
        recent: TicketRow[];
      }>(base + "/dashboard"),
  });
  if (result.isPending) return <p>Loading dashboard…</p>;
  if (result.isError) return <p role="alert">{result.error.message}</p>;
  const { status, priority, recent } = result.data,
    total = Object.values(status).reduce((a, b) => a + b, 0);
  return (
    <>
      <div className="stats">
        {(
          [
            ["Total tickets", total, Ticket],
            ["Open", status.open, Inbox],
            ["In progress", status.in_progress, Clock],
            ["Resolved", status.resolved, CheckCircle],
            ["High priority", priority.high, Flag],
          ] as const
        ).map(([name, n, Icon]) => (
          <section className="panel" key={name}>
            <Icon />
            {name}
            <b>{n || 0}</b>
          </section>
        ))}
      </div>
      <section className="panel">
        <div className="line title">
          <h2>Recent tickets</h2>
          <Link to="/tickets">View all →</Link>
        </div>
        <Queue items={recent} />
      </section>
      <div className="pair">
        {[status, priority].map((group, i) => (
          <section className="panel" key={i}>
            <h2>Tickets by {i ? "priority" : "status"}</h2>
            {Object.entries(group).map(([k, v]) => (
              <div className="bar" key={k}>
                {label(k)}
                <progress value={v} max={total || 1} />
                {v}
              </div>
            ))}
            {!total && <p>No tickets yet.</p>}
          </section>
        ))}
      </div>
    </>
  );
}
