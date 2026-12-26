import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { useNavigate, useParams } from "react-router-dom";
import { Queue, type TicketRow } from "../App";
import { api } from "../lib/session";
import { label, type Member, type Run } from "./People";
const levels = ["low", "normal", "high", "urgent"];
const states = [
  "open",
  "assigned",
  "in_progress",
  "awaiting_requester",
  "escalated",
  "resolved",
  "closed",
];
const options = (xs: string[]) =>
  xs.map((x) => (
    <option key={x} value={x}>
      {label(x)}
    </option>
  ));
type Props = { base: string; role: string; run: Run };
export function Tickets({ base, role }: Props) {
  const [filters, set] = useState({
      q: "",
      status: "",
      priority: "",
      sort: "recent",
    }),
    [pages, go] = useState<string[]>([]);
  const page = pages.length + 1,
    cursor = pages.at(-1);
  const list = useQuery({
    queryKey: [base, role, "list", filters, cursor],
    queryFn: () =>
      api<{ items: TicketRow[]; next: string | null }>(
        base +
          "/tickets?" +
          new URLSearchParams({ ...filters, ...(cursor ? { cursor } : {}) }),
      ),
  });
  return (
    <section className="panel stack">
      <div className="line">
        <label>
          Search
          <input
            type="search"
            placeholder="Number, title or description"
            value={filters.q}
            onChange={(e) => {
              set({ ...filters, q: e.target.value });
              go([]);
            }}
          />
        </label>
        {(["status", "priority", "sort"] as const).map((k) => (
          <label key={k}>
            {label(k)}
            <select
              value={filters[k]}
              onChange={(e) => {
                set({ ...filters, [k]: e.target.value });
                go([]);
              }}
            >
              {k !== "sort" && <option value="">All</option>}
              {options(
                k === "status"
                  ? states
                  : k === "priority"
                    ? levels
                    : ["recent", "oldest", "title"],
              )}
            </select>
          </label>
        ))}
      </div>
      {list.isPending ? (
        "Loading tickets…"
      ) : list.isError ? (
        <p role="alert">{list.error.message}</p>
      ) : (
        <>
          <Queue items={list.data.items} />
          <div className="line">
            <button
              className="secondary"
              disabled={page === 1}
              onClick={() => go(pages.slice(0, -1))}
            >
              Previous
            </button>
            Page {page}
            <button
              disabled={!list.data.next}
              onClick={() => list.data.next && go([...pages, list.data.next])}
            >
              Next
            </button>
          </div>
        </>
      )}
    </section>
  );
}
function Fields({ ticket }: { ticket?: Detail }) {
  return (
    <>
      <label>
        Category
        <input
          name="category"
          required
          maxLength={60}
          defaultValue={ticket?.category}
          placeholder="e.g. Hardware"
        />
      </label>
      <label>
        Priority
        <select name="priority" defaultValue={ticket?.priority || "normal"}>
          {options(levels)}
        </select>
      </label>
    </>
  );
}
export function Create({ base, run, role }: Props) {
  const nav = useNavigate(),
    [key] = useState(() => crypto.randomUUID());
  if (role !== "employee") return <p>Only employees can submit requests.</p>;
  return (
    <form
      className="panel stack"
      onSubmit={(e) => {
        e.preventDefault();
        const data = Object.fromEntries(new FormData(e.currentTarget));
        run(async () => {
          const result = await api<{ id: string }>(
            base + "/tickets",
            data,
            "POST",
            { "Idempotency-Key": key },
          );
          nav("/tickets/" + result.id);
        });
      }}
    >
      <label>
        Title
        <input required maxLength={160} name="title" />
      </label>
      <label>
        Description
        <textarea required name="description" maxLength={6000} />
      </label>
      <Fields />
      <button>Submit ticket</button>
    </form>
  );
}
type Detail = TicketRow & {
  assignee: string;
  category: string;
  description: string;
  version: number;
  created_at: string;
  verified_at: string;
  messages: {
    id: string;
    name: string;
    body: string;
    created_at: string;
    internal: boolean;
  }[];
  history: { action: string; created_at: string }[];
};
const moves: Record<string, string[]> = {
  assigned: ["in_progress"],
  in_progress: ["awaiting_requester", "escalated", "resolved"],
  awaiting_requester: ["in_progress", "resolved"],
  escalated: ["in_progress"],
  resolved: ["closed", "in_progress"],
  closed: ["in_progress"],
};
export function Conversation({ base, role, run }: Props) {
  const path = base + "/tickets/" + useParams().id;
  const result = useQuery({
    queryKey: [base, role, path],
    queryFn: () => api<Detail>(path),
    retry: false,
  });
  const canManage = role === "technician" || role === "org_admin",
    employee = role === "employee";
  const staff = useQuery({
    queryKey: [base, role, "members"],
    enabled: canManage,
    queryFn: () => api<Member[]>(base + "/members"),
  });
  if (result.isPending) return <p>Loading conversation…</p>;
  if (result.isError) return <p role="alert">{result.error.message}</p>;
  const t = result.data,
    closed = ["resolved", "closed"].includes(t.status);
  const targets = canManage
    ? (moves[t.status] || []).filter((x) => x !== "resolved" || t.verified_at)
    : employee
      ? closed
        ? ["in_progress"]
        : ["in_progress", "awaiting_requester"].includes(t.status) &&
            !t.verified_at
          ? ["verify"]
          : []
      : [];
  function save(suffix: string, data: unknown) {
    run(() =>
      api(path + suffix, data, suffix ? "POST" : "PATCH", {
        "If-Match": String(t.version),
      }),
    );
  }
  return (
    <div className="pair" key={t.version}>
      <div>
        <section className="panel">
          <h2>
            #{t.number} · {t.title}
          </h2>
          <span className={"tag " + t.status}>{label(t.status)}</span> ·{" "}
          {t.category} · {label(t.priority)} priority<p>{t.description}</p>
          <small>
            Assigned to {t.assignee_name || "nobody"}
            <br />
            Opened {new Date(t.created_at).toLocaleString()} · Updated{" "}
            {new Date(t.updated_at).toLocaleString()}
          </small>
          {t.verified_at && <p>Requester confirmed the fix.</p>}
        </section>
        <section className="panel">
          <h2>Conversation</h2>
          {t.messages.map((m) => (
            <article key={m.id}>
              <strong>{m.name || "Support team"}</strong>{" "}
              {m.internal ? "· Internal note" : ""}{" "}
              <small>{new Date(m.created_at).toLocaleString()}</small>
              <p>{m.body}</p>
            </article>
          ))}
          {(canManage || employee) && !closed && (
            <form
              className="stack"
              onSubmit={(e) => {
                e.preventDefault();
                const f = new FormData(e.currentTarget);
                save("/messages", {
                  body: f.get("body"),
                  internal: f.has("internal"),
                });
              }}
            >
              <label>
                Reply
                <textarea required name="body" maxLength={4000} />
              </label>
              {canManage && (
                <label>
                  <input type="checkbox" name="internal" /> Internal note
                </label>
              )}
              <button>Send reply</button>
            </form>
          )}
        </section>
      </div>
      <div>
        {canManage && !closed && (
          <form
            className="panel stack"
            onSubmit={(e) => {
              e.preventDefault();
              const f = Object.fromEntries(new FormData(e.currentTarget));
              save("", { ...f, assignee: f.assignee || null });
            }}
          >
            <h2>Manage ticket</h2>
            <label>
              Assign to
              <select
                name="assignee"
                defaultValue={t.assignee || ""}
                key={staff.data?.length}
              >
                <option value="">Unassigned</option>
                {staff.data
                  ?.filter((m) => m.active && m.role === "technician")
                  .map((m) => (
                    <option key={m.id} value={m.id}>
                      {m.name}
                    </option>
                  ))}
              </select>
            </label>
            {staff.isError && <p>Could not load technicians</p>}
            <Fields ticket={t} />
            <button>Save changes</button>
          </form>
        )}
        {!!targets.length && (
          <form
            className="panel stack"
            onSubmit={(e) => {
              e.preventDefault();
              save(
                "/transition",
                Object.fromEntries(new FormData(e.currentTarget)),
              );
            }}
          >
            <label>
              Next action
              <select name="target">
                {targets.map((x) => (
                  <option key={x} value={x}>
                    {x === "verify"
                      ? "Confirm the issue is fixed"
                      : closed && x === "in_progress"
                        ? "Reopen"
                        : label(x)}
                  </option>
                ))}
              </select>
            </label>
            <label>
              Reason or resolution
              <textarea required maxLength={1000} name="reason" />
            </label>
            <button>Update ticket</button>
          </form>
        )}
        <section className="panel">
          <h2>History</h2>
          {t.history.map((h) => (
            <p key={h.created_at}>
              {h.action}
              <br />
              <small>{new Date(h.created_at).toLocaleString()}</small>
            </p>
          ))}
        </section>
      </div>
    </div>
  );
}
