import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, expect, it, vi } from "vitest";
import { Startup } from "./Startup";

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});

function mount() {
  const client = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });
  render(
    <QueryClientProvider client={client}>
      <Startup />
    </QueryClientProvider>,
  );
}
it("shows a real connection result", async () => {
  vi.stubGlobal(
    "fetch",
    vi.fn().mockResolvedValue(
      new Response(
        JSON.stringify({
          status: "ok",
          service: "itdesk-ai-backend",
          version: "0.1.0",
        }),
      ),
    ),
  );
  mount();
  expect(await screen.findByText("Connected")).toBeTruthy();
});
it("shows an unavailable backend", async () => {
  vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new Error("offline")));
  mount();
  expect(await screen.findByText("Unavailable")).toBeTruthy();
});
