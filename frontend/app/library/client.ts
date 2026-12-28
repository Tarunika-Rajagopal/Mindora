export type Book = {
  id: string; title: string; subtitle: string | null; authors: string[];
  isbn: string | null; isbn10: string | null; published: string | null;
  raw_date: string | null; language: string | null; edition: string | null;
  publisher: string | null; pages: number | null; origin: "manual" | "openlibrary";
  record: string | null; source_url: string | null; work: string | null;
  categories: string[]; warnings: string[]; competing: string[];
  retrieved: string; description: string | null; cover_url: string | null;
};

export type Result = { items: Book[]; issues: Record<string,string>; cached: string[] };

export async function catalog<T>(path: string, data?: object): Promise<T> {
  const response = await fetch("/api/v1/" + path, {
    method: data ? "POST" : "GET",
    cache: "no-store", credentials: "same-origin", redirect: "error",
    headers: { "Content-Type": "application/json", "X-Biblion-Request": "1" },
    body: data ? JSON.stringify(data) : undefined, signal: AbortSignal.timeout(22000),
  }).catch(() => null);
  if (!response) throw new Error("Connection interrupted. Please try again.");
  if (response.status === 401) {
    window.location.replace("/login");
    throw new Error("Please sign in.");
  }
  const result = await response.json().catch(() => null);
  if (response.ok && result) return result as T;
  const messages: Record<number,string> = {
    404: "This selection has expired. Search again.",
    409: "That ISBN or edition is already in your library. Check its details.",
    422: result?.code === "invalid_isbn" ? "Check the ISBN length and checksum." : "Check the fields and publication date.",
    429: "Rate limit reached. Wait before trying again or add manually.",
  };
  throw new Error(messages[response.status] ?? "Service unavailable. Try again later or add manually.");
}
