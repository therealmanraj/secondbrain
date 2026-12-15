// Server-side client for the FastAPI backend. API_URL is only defined on the server,
// so call these helpers from Server Components, Server Functions or route handlers.
const API_URL = process.env.API_URL ?? "http://localhost:8000";

export async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, init);
  if (!response.ok) {
    throw new Error(`${init?.method ?? "GET"} ${path} failed with ${response.status}`);
  }
  return response.json() as Promise<T>;
}
