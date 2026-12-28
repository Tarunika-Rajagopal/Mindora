"use client";

import { useEffect, useState } from "react";
import { auth, ApiError, type Account } from "../api";
import Link from "next/link";

export default function AccountPage() {
  const [user, setUser] = useState<Account | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    let active = true;
    const refresh = () => {
      auth("me").then(value => {
        if (active) setUser(value);
      }).catch(e => {
        if (!active) return;
        setUser(null);
        if (e.status === 401) window.location.replace("/login");
        else setError(e.message);
      });
    };
    const restore = (event: PageTransitionEvent) => { if (event.persisted) window.location.reload(); };
    refresh();
    window.addEventListener("pageshow", restore);
    return () => { active = false; window.removeEventListener("pageshow", restore); };
  }, []);
  async function logout() {
    setBusy(true);
    try {
      await auth("logout", {});
      window.location.replace("/login");
    } catch (e) {
      if (e instanceof ApiError && e.status === 401) window.location.replace("/login");
      else {
        setError("Sign out could not be confirmed. Please try again.");
        setBusy(false);
      }
    }
  }
  return <>
    {error && <p role="alert">{error}</p>}
    {user ? <>
      <h1>Your account</h1>
      <dl className="my-8 space-y-2 wrap-anywhere">
        <dt>Display name</dt><dd>{user.display_name}</dd>
        <dt>Email address</dt><dd>{user.email}</dd>
      </dl>
      <Link href="/library">Open my library</Link>
      <button disabled={busy} onClick={logout}>Sign out</button>
    </> : error ? <button onClick={() => window.location.reload()}>Retry</button> : <p role="status">Checking your session…</p>}
  </>;
}
