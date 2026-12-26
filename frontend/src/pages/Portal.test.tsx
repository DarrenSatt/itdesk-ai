import { afterEach, expect, it, vi } from "vitest";
import { cleanup, render, screen, fireEvent } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import App from "../App";
import { api } from "../lib/session";
let loggedIn = false;
vi.mock("../lib/session", () => ({
  api: vi.fn(),
  auth: {
    onAuthStateChange: (fn: (evt: string, s: unknown) => void) => {
      fn("INITIAL_SESSION", loggedIn ? { user: { id: "1" } } : null);
      return { data: { subscription: { unsubscribe: vi.fn() } } };
    },
    signInWithPassword: async () => ({ error: new Error("invalid") }),
  },
}));
afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});
function mount(path: string) {
  render(
    <QueryClientProvider
      client={
        new QueryClient({ defaultOptions: { queries: { retry: false } } })
      }
    >
      <MemoryRouter initialEntries={[path]}>
        <App />
      </MemoryRouter>
    </QueryClientProvider>,
  );
}
it("protects ticket URLs and lets visitors switch to registration", async () => {
  loggedIn = false;
  mount("/tickets");
  fireEvent.click(await screen.findByText("Register"));
  expect(screen.getByRole("heading").textContent).toBe("Register");
  expect(api).not.toHaveBeenCalled();
});
it("shows invalid credentials without revealing account information", async () => {
  loggedIn = false;
  mount("/");
  fireEvent.submit((await screen.findByLabelText("Email")).closest("form")!);
  expect(await screen.findByText(/Request failed/)).toBeTruthy();
});
it("renders an empty employee dashboard and hides role management", async () => {
  loggedIn = true;
  vi.mocked(api)
    .mockResolvedValueOnce({
      name: "Test",
      orgs: [{ id: "org", name: "North", role: "employee" }],
    })
    .mockResolvedValue({ status: {}, priority: {}, recent: [] });
  mount("/");
  expect(await screen.findByText("No tickets to display.")).toBeTruthy();
  expect(screen.queryByText("People")).toBeNull();
  expect(screen.getByText("New ticket")).toBeTruthy();
});

it.each(["org_admin", "technician", "manager", "employee"])(
  "renders ticket controls for %s",
  async (role) => {
    loggedIn = true;
    vi.mocked(api).mockImplementation(async (path) => {
      if (path === "/me")
        return { name: "Test", orgs: [{ id: "org", name: "North", role }] };
      if (path.endsWith("/members"))
        return [
          { id: "a", name: "Admin", role: "org_admin", active: true },
          { id: "b", name: "Available", role: "technician", active: true },
          { id: "c", name: "Disabled", role: "technician", active: false },
        ];
      return {
        number: 1,
        title: "Printer",
        status: "open",
        priority: "normal",
        messages: [],
        history: [],
      };
    });
    mount("/tickets/1");
    await screen.findByText("Conversation");
    const operator = role === "org_admin" || role === "technician";
    expect(!!screen.queryByText("Manage ticket")).toBe(operator);
    expect(!!screen.queryByLabelText("Internal note")).toBe(operator);
    expect(!!screen.queryByLabelText("Reply")).toBe(role !== "manager");
    if (operator) {
      await screen.findByText("Available");
      expect(screen.queryByText("Disabled")).toBeNull();
      expect(screen.queryByText("Admin")).toBeNull();
    }
  },
);
