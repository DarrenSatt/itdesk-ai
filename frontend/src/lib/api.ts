export type Health = {
  status: "ok";
  service: "itdesk-ai-backend";
  version: string;
};

export async function getHealth(signal?: AbortSignal): Promise<Health> {
  const base =
    import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1";
  const response = await fetch(base.replace(/\/$/, "") + "/health", { signal });
  if (!response.ok) throw new Error("Backend unavailable");
  const data: unknown = await response.json();
  if (
    !data ||
    typeof data !== "object" ||
    !("status" in data) ||
    data.status !== "ok" ||
    !("service" in data) ||
    data.service !== "itdesk-ai-backend" ||
    !("version" in data) ||
    typeof data.version !== "string"
  ) {
    throw new Error("Unexpected health response");
  }
  return { status: "ok", service: "itdesk-ai-backend", version: data.version };
}
