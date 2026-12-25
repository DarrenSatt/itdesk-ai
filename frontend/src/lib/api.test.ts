import { afterEach, describe, expect, it, vi } from "vitest";
import { getHealth } from "./api";

afterEach(() => vi.unstubAllGlobals());

describe("health client", () => {
  it("accepts the backend contract", async () => {
    const payload = {
      status: "ok",
      service: "itdesk-ai-backend",
      version: "0.1.0",
    };
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValue(new Response(JSON.stringify(payload))),
    );
    expect(await getHealth()).toEqual(payload);
  });
  it("rejects malformed responses", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response("{}")));
    await expect(getHealth()).rejects.toThrow("Unexpected health response");
  });
  it("reports HTTP failures", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValue(new Response("", { status: 503 })),
    );
    await expect(getHealth()).rejects.toThrow("Backend unavailable");
  });
});
