"use client";

import Link from "next/link";
import { useEffect, useState, type FormEvent } from "react";
import { catalog, type Book, type Result } from "./client";
import { Documents } from "./documents";
import { Insights } from "./insights";
import { Dashboard } from "./dashboard";
import { Planner } from "./planner";
import { Reading } from "./reading";

type Mode = "My books" | "Search" | "Manual entry";
type Fields = Record<string,string | number | string[]>;

function BookInfo({book}: {book: Book}) {
  const published = book.published || book.raw_date;
  return <>
    <div className="flex gap-4">
      <div aria-hidden="true" className="shrink-0 rounded-r-sm border-l-4 border-teal-950/40 bg-[#336259] w-14 h-20 text-center pt-4 font-serif text-3xl text-stone-100">{Array.from(book.title)[0]}</div>
      <div>
        <h2 className="font-serif text-2xl leading-tight">{book.title}</h2>
        {book.subtitle && <p>{book.subtitle}</p>}
        <p className="mt-1">{book.authors.join(", ") || "Author unknown"}</p>
      </div>
    </div>
    <p className="mt-4 text-sm">{[book.edition, book.publisher, published, book.language, book.pages ? book.pages + " pages" : "Page count unknown"].filter(Boolean).join(" · ")}</p>
    <p className="my-2 text-sm">{book.isbn ? "ISBN " + book.isbn : "ISBN unknown"}</p>
    <p className="mb-3 text-sm">{book.origin === "manual" ? "Manual · supplied by you" :
      <a href={book.source_url!} target="_blank" rel="noreferrer">Open Library · {book.record}</a>}</p>
    {book.warnings.concat(book.competing).map(w => <p className="text-amber-900" key={w}>{w}</p>)}
    <details>
      <summary>Edition details</summary>
      <dl>
        <dt>Edition / publisher</dt><dd>{book.edition ?? "Unknown"} / {book.publisher ?? "Unknown"}</dd>
        <dt>Published / language</dt><dd>{published ?? "Unknown"} / {book.language ?? "Unknown"}</dd>
        <dt>ISBN-10 equivalent</dt><dd>{book.isbn10 ?? "Unavailable"}</dd>
        <dt>Categories</dt><dd>{book.categories.join(", ") || "Unknown"}</dd>
        <dt>{book.origin === "manual" ? "Entered" : "Retrieved"}</dt><dd>{new Date(book.retrieved).toLocaleString()}</dd>
        {book.description && <><dt>Source description</dt><dd>{book.description}</dd></>}
      </dl>
      {book.cover_url && <a href={book.cover_url} target="_blank" rel="noreferrer">View Open Library cover</a>}
    </details>
  </>;
}

function fields(event: FormEvent<HTMLFormElement>) {
  event.preventDefault();
  const values: Fields = {};
  for (const [key, raw] of new FormData(event.currentTarget)) {
    const text = String(raw).trim();
    if (text) values[key] = key === "pages" ? Number(text) :
      ["authors", "categories"].includes(key) ? text.split(";").map(v => v.trim()).filter(Boolean) : text;
  }
  return values;
}

export default function Library() {
  const [mode,setMode] = useState<Mode>("My books");
  const [books,setBooks] = useState<Book[] | null>(null);
  const [results,setResults] = useState<Result | null>(null);
  const [query,setQuery] = useState<Fields>({});
  const [page,setPage] = useState(1);
  const [error,setError] = useState("");
  const [busy,setBusy] = useState(false);
  const [notice,setNotice] = useState("");

  useEffect(() => {
    let active = true;
    catalog<Book[]>("library/books").then(data => { if (active) setBooks(data); })
      .catch(e => { if (active) setError(e.message); });
    const restore = (event: PageTransitionEvent) => { if (event.persisted) window.location.reload(); };
    window.addEventListener("pageshow",restore);
    return () => { active = false; window.removeEventListener("pageshow",restore); };
  }, []);

  async function run(action: () => Promise<void>) {
    if (busy) return;
    setBusy(true); setError(""); setNotice("");
    try { await action(); }
    catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }

  function search(params: Fields) {
    run(async () => {
      setResults(null);
      if (!params.title && !params.author && !params.isbn && !params.work) throw new Error("Enter a title, author or ISBN.");
      if (params.isbn && (params.title || params.author)) throw new Error("Search by ISBN separately from title and author.");
      setQuery(params);
      setResults(await catalog<Result>("books/search",params));
    });
  }

  function save(data: Fields, manual = false) {
    run(async () => {
      const book = await catalog<Book>("library/books" + (manual ? "/manual" : ""),data);
      setPage(1); setMode("My books"); setResults(null);
      setNotice("Saved to your library.");
      if (page === 1) {
        setBooks(prev => [book,...(prev ?? [])].slice(0,24));
      } else {
        setBooks(null);
        setBooks(await catalog<Book[]>("library/books"));
      }
    });
  }

  function turn(n: number) {
    run(async () => {
      setBooks(await catalog<Book[]>("library/books/page/"+n));
      setPage(n);
    });
  }

  const candidates = mode === "Search";
  const list = candidates ? results?.items : books;
  return <div className="library">
    <div className="flex items-center justify-between gap-2"><h1>Library</h1><Link href="/account">Your account</Link></div>
    <p className="mt-2 mb-5 text-stone-600">Explore saved editions or start with a reading idea.</p>
    <Insights/>
    {books && <Dashboard key={books.map(x=>x.id).join()} books={books}/>}
    {books && <Planner books={books}/>}
    <nav aria-label="Library views">{(["My books","Search","Manual entry"] as Mode[]).map(m =>
      <button key={m} disabled={busy || !books} aria-pressed={mode===m} className={mode===m ? "" : "secondary"}
        onClick={() => { setMode(m); setNotice(""); setError(""); }}>{m}</button>)}</nav>
    {candidates && <form method="post" onSubmit={e => search({...fields(e),page:1})}>
      <div className="grid gap-4 sm:grid-cols-3">
        <label>Title<input name="title" maxLength={240}/></label>
        <label>Author<input name="author" maxLength={240}/></label>
        <label>Or ISBN<input name="isbn" maxLength={32} pattern="[0-9Xx \-]+"/></label>
      </div>
      <p className="my-4 text-sm">Only search terms go to Open Library. Use manual entry to keep details private.</p>
      <button disabled={busy}>Find editions</button>
    </form>}
    {mode==="Manual entry" && <form method="post" onSubmit={e => save(fields(e),true)}>
      <h2 className="font-serif text-2xl">Add a book privately</h2>
      <p className="my-3 text-sm">Only the title is required. Leave unknown fields blank. ISBN checks are local.</p>
      <div className="grid gap-4 sm:grid-cols-2 mb-5">
        <label>Title (required)<input name="title" maxLength={240} required pattern=".*\S.*" /></label>
        <label>Authors (separate with ;)<input name="authors" maxLength={500}/></label>
        <label>ISBN<input name="isbn" maxLength={32} pattern="[0-9Xx \-]+"/></label>
        <label>Publisher<input name="publisher" maxLength={240}/></label>
        <label>Publication date<input name="published" placeholder="YYYY, YYYY-MM or YYYY-MM-DD" maxLength={10} pattern="[0-9]{4}(-[0-9]{2}){0,2}"/></label>
        <label>Language<input name="language" maxLength={80}/></label>
        <label>Edition<input name="edition" maxLength={240}/></label>
        <label>Pages<input name="pages" type="number" min="1" max="100000"/></label>
        <label>Categories (separate with ;)<input name="categories" maxLength={500}/></label>
      </div>
      <button disabled={busy}>Save book</button>
    </form>}
    {error && <p role="alert">{error}</p>}
    {busy || (!books && !error) ? <p role="status">Loading…</p> : null}
    {notice && <p role="status">{notice}</p>}
    {!books && error && <button onClick={() => window.location.reload()}>Retry</button>}
    {results && candidates && Object.keys(results.issues).length>0 && <p role="status">Some sources are unavailable. Showing the available editions.</p>}
    {results && candidates && <p className="my-5">{results.items.length ? "Check the edition before adding it." : "No matches. Try another search or use manual entry."}</p>}
    {mode==="My books" && books?.length===0 && <p className="border-y border-stone-300 py-8">{page===1 ? "Your library is empty. Search for a book or add one manually." : "No more books."}</p>}
    {mode!=="Manual entry" && <div className="grid gap-4 sm:grid-cols-2 my-5">
      {list?.map(book => <article key={book.id} className="rounded-xl border border-stone-300 p-5 bg-white min-w-0">
        <BookInfo book={book}/>
        {!candidates && <Documents book={book}/>}
        {!candidates && <Insights book={book}/>}
        {!candidates && <Reading book={book}/>}
        {candidates && <div className="mt-5 flex flex-wrap gap-2">
          <button disabled={busy} onClick={() => save({candidate_id:book.id})}>Add this edition</button>
          {book.work && !query.work && <button disabled={busy} className="secondary" onClick={() => search({work:book.work!,page:1})}>Other editions</button>}
        </div>}
      </article>)}
    </div>}
    {candidates && results && !query.isbn && <div className="flex gap-3">
      {Number(query.page)>1 && <button disabled={busy} onClick={()=>search({...query,page:Number(query.page)-1})}>Previous results</button>}
      {results.items.length>0 && Number(query.page)<10 && <button disabled={busy} onClick={()=>search({...query,page:Number(query.page)+1})}>More results</button>}
    </div>}
    {mode==="My books" && <div className="flex gap-3">
      {page>1 && <button disabled={busy} onClick={()=>turn(page-1)}>Previous books</button>}
      {books?.length===24 && <button disabled={busy} onClick={()=>turn(page+1)}>More books</button>}
    </div>}
  </div>;
}
