import { useQuery } from "@tanstack/react-query";
import { getHealth } from "../lib/api";

export function Startup() {
  const health = useQuery({
    queryKey: ["health"],
    queryFn: ({ signal }) => getHealth(signal),
    retry: false,
  });
  return (
    <section className="w-full max-w-xl rounded-3xl border border-slate-200 bg-white p-8 shadow-sm">
      <p className="text-sm font-medium text-teal-700">
        Development environment
      </p>
      <h1 className="mt-2 text-3xl font-semibold tracking-tight">ITDesk AI</h1>
      <p className="mt-3 text-slate-600">Project foundation · Phase 1.0</p>
      <dl className="mt-8 divide-y divide-slate-200">
        <div className="flex justify-between gap-3 py-4">
          <dt>Frontend</dt>
          <dd className="font-medium text-teal-700">Ready</dd>
        </div>
        <div className="flex justify-between gap-3 py-4">
          <dt>Backend connection</dt>
          <dd role="status" aria-live="polite" className="font-medium">
            {health.isPending
              ? "Checking…"
              : health.isError
                ? "Unavailable"
                : "Connected"}
          </dd>
        </div>
        <div className="flex justify-between gap-3 py-4">
          <dt>Application version</dt>
          <dd>0.1.0</dd>
        </div>
        {health.data && (
          <div className="flex justify-between gap-3 py-4">
            <dt>Backend version</dt>
            <dd>{health.data.version}</dd>
          </div>
        )}
      </dl>
      <button
        type="button"
        disabled={health.isFetching}
        onClick={() => void health.refetch()}
        className="mt-4 rounded-lg bg-slate-900 px-4 py-2 text-white focus-visible:outline-2 focus-visible:outline-offset-4 disabled:opacity-50"
      >
        Check connection
      </button>
    </section>
  );
}
