export type Account = { id: string; display_name: string; email: string };

export class ApiError extends Error {
  constructor(public status: number, message: string) { super(message); }
}

export async function auth(action: "register" | "login" | "me" | "logout", data?: object) {
  const failure = new ApiError(503, "We can’t reach the account service. Please try again.");
  try {
    const response = await fetch("/api/v1/auth/" + action, {
      method: action === "me" ? "GET" : "POST",
      headers: { "Content-Type": "application/json", "X-Biblion-Request": "1" },
      credentials: "same-origin", cache: "no-store", redirect: "error",
      signal: AbortSignal.timeout(12000),
      body: data ? JSON.stringify(data) : undefined,
    });
    if (!response.ok) {
      if (response.status === 401) throw new ApiError(401, "Email or password is incorrect.");
      if (response.status === 422) throw new ApiError(422, "Check your name, email and password length (15–256 characters).");
      if (response.status === 429) throw new ApiError(429, "Too many attempts. Please wait a minute.");
      throw failure;
    }
    const result = await response.json();
    if (action === "me" || action === "login") {
      if (![result.id, result.email, result.display_name].every(v => typeof v === "string")) throw failure;
      return result as Account;
    }
    if (result.status !== (action === "logout" ? "signed_out" : "registered")) throw failure;
    return null;
  } catch (e) {
    throw e instanceof ApiError ? e : failure;
  }
}
