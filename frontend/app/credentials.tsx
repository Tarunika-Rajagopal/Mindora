"use client";

import Link from "next/link";
import { FormEvent, useState } from "react";
import { auth } from "./api";

export default function Credentials({ register = false }: { register?: boolean }) {
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy) return;
    setBusy(true);
    setError("");
    try {
      const data = Object.fromEntries(new FormData(event.currentTarget));
      await auth(register ? "register" : "login", data);
      window.location.replace(register ? "/login?registered=1" : "/account");
    } catch (e) {
      setError((e as Error).message);
      setBusy(false);
    }
  }
  return (
    <>
      <h1>{register ? "Create an account" : "Welcome back"}</h1>
      <p className="intro">{register ? "Enter your details to join BIBLION." : "Sign in to your BIBLION account."}</p>
      <form method="post" onSubmit={submit}>
        {register && <label>Display name<input name="display_name" autoComplete="name" maxLength={80} required /></label>}
        <label>Email address<input name="email" type="email" autoComplete="email" required /></label>
        <label>Password<input name="password" type="password" autoComplete={register ? "new-password" : "current-password"} required aria-describedby={register ? "hint" : undefined} /></label>
        {register && <p id="hint">Use 15–256 characters. A long passphrase works well.</p>}
        {error && <p role="alert">{error}</p>}
        <button disabled={busy}>{busy ? "Please wait…" : register ? "Create account" : "Sign in"}</button>
      </form>
      <p className="switch">{register ? "Already have an account? " : "New to BIBLION? "}
        <Link href={register ? "/login" : "/register"}>{register ? "Sign in" : "Create an account"}</Link>
      </p>
    </>
  );
}
