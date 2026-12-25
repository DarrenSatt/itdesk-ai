import { createClient } from "@supabase/supabase-js";
const url = import.meta.env.VITE_SUPABASE_URL;
const key = import.meta.env.VITE_SUPABASE_PUBLISHABLE_KEY;
export const auth =
  url && key
    ? createClient(url, key, {
        auth: {
          persistSession: false,
          autoRefreshToken: true,
          detectSessionInUrl: true,
        },
      }).auth
    : null;
export async function api<T>(
  path: string,
  body?: unknown,
  method = body ? "POST" : "GET",
  headers: Record<string, string> = {},
): Promise<T> {
  const token = (await auth?.getSession())?.data.session?.access_token;
  if (!token) throw Error("Sign in again");
  const res = await fetch(
    (import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1") +
      path,
    {
      method,
      headers: {
        Authorization: "Bearer " + token,
        "Content-Type": "application/json",
        ...headers,
      },
      body: body ? JSON.stringify(body) : undefined,
    },
  );
  if (res.status === 401) await auth?.signOut({ scope: "local" });
  const data = await res.json();
  if (!res.ok)
    throw Error(
      typeof data.detail === "string"
        ? data.detail
        : "Check your entries and try again.",
    );
  return data;
}
