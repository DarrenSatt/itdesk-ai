import { useState } from "react";
import { auth } from "../lib/session";
import { Headset } from "lucide-react";
export function Login({
  recovery = false,
  done,
}: {
  recovery?: boolean;
  done: () => void;
}) {
  const [mode, set] = useState(recovery ? "Choose a new password" : "Sign in");
  const [message, say] = useState("");
  const [busy, wait] = useState(false);
  return (
    <main className="login">
      <form
        className="panel"
        onSubmit={async (e) => {
          e.preventDefault();
          if (!auth) return;
          const f = new FormData(e.currentTarget),
            email = String(f.get("email")),
            password = String(f.get("password"));
          wait(true);
          say("");
          try {
            const redirectTo = location.origin + "/recover";
            const result = recovery
              ? await auth.updateUser({ password })
              : mode === "Register"
                ? await auth.signUp({
                    email,
                    password,
                    options: { emailRedirectTo: location.origin },
                  })
                : mode === "Reset password"
                  ? await auth.resetPasswordForEmail(email, { redirectTo })
                  : await auth.signInWithPassword({ email, password });
            if (result.error) throw result.error;
            if (recovery) done();
            else say("Check your inbox for the next step.");
          } catch {
            say("Request failed. Check your details and try again.");
          } finally {
            wait(false);
          }
        }}
      >
        <strong className="brand">
          <Headset />
          ITDesk AI
        </strong>
        <h1>{mode}</h1>
        {!recovery && (
          <label>
            Email
            <input type="email" name="email" required autoComplete="email" />
          </label>
        )}
        {mode !== "Reset password" && (
          <label>
            Password
            <input
              type="password"
              required
              minLength={8}
              name="password"
              autoComplete={
                mode === "Sign in" ? "current-password" : "new-password"
              }
            />
          </label>
        )}
        <button disabled={busy}>{busy ? "Please wait…" : mode}</button>
        <p role="status">{message}</p>
        {!recovery &&
          ["Sign in", "Register", "Reset password"]
            .filter((x) => x !== mode)
            .map((x) => (
              <button
                key={x}
                type="button"
                className="plain"
                onClick={() => {
                  set(x);
                  say("");
                }}
              >
                {x}
              </button>
            ))}
      </form>
    </main>
  );
}
