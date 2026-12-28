"use client";

import { useEffect, useState, type FormEvent } from "react";
import type { Book } from "./client";

type Item = { id: string; name: string; state: string; attempt: number; issue: string|null };
type Unit = { index: number; location: string; method: string; quality: string; sample: string; warnings: string[]; external: boolean; reason: string; label: string | null };
type Detail = Item & { title: string; expected: number; unresolved: number; units: Unit[] };
const labels: Record<string,string> = {
  queued: "Uploaded · waiting for local extraction", running: "Local extraction running",
  confirm: "Confirm edition", review: "Completed with limitations", complete: "Extraction complete",
  failed: "Extraction failed", cancelled: "Cancelled"
};
async function call<T>(path: string, body?: FormData | object): Promise<T> {
  const multipart = body instanceof FormData;
  const response = await fetch("/api/v1/"+path, {
    method:body?"POST":"GET", credentials:"same-origin", cache:"no-store", redirect:"error",
    headers:{"X-Biblion-Request":"1", ...(multipart?{}:{"Content-Type":"application/json"})},
    body:multipart?body:JSON.stringify(body), signal:AbortSignal.timeout(105000)
  }).catch(()=>null);
  if(!response) throw new Error("Connection interrupted. Check status before retrying.");
  if(response.status===401) window.location.replace("/login");
  const result=await response.json().catch(()=>null);
  if(!response.ok || !result) throw new Error(result?.message || "Document request failed.");
  return result as T;
}

function Panel({book}:{book:Book}) {
  const path="library/books/"+book.id+"/documents";
  const [items,setItems]=useState<Item[]>([]);
  const [detail,setDetail]=useState<Detail|null>(null);
  const [message,setMessage]=useState("");
  const [busy,setBusy]=useState("");
  const [revision,setRevision]=useState(0);
  useEffect(()=>{
    let active=true;
    let timer:ReturnType<typeof setTimeout>;
    async function refresh(){
      try {
        const list=await call<Item[]>(path);
        if(!active)return;
        setItems(list);
        if(list.some(d=>["queued","running"].includes(d.state)))timer=setTimeout(refresh,1500);
      } catch(e){if(active)setMessage((e as Error).message);}
    }
    refresh();
    return ()=>{active=false;clearTimeout(timer);};
  },[path,revision]);
  async function run(label:string, action:()=>Promise<void>){
    setBusy(label);setMessage("");
    try {await action();setRevision(v=>v+1);}
    catch(e){setMessage((e as Error).message);}
    finally {setBusy("");}
  }
  function upload(e:FormEvent<HTMLFormElement>){
    e.preventDefault();
    const form=e.currentTarget;
    run("Validating upload",async()=>{
      await call(path,new FormData(form));
      form.reset(); setDetail(null);
    });
  }
  function action(id:string,command:string,index=0,text=""){
    if(command==="remove" && !window.confirm("Delete this original and its extraction evidence?"))return;
    if(command==="external" && !window.confirm("Allow sending this one rendered page to Sarvam for external processing?"))return;
    run(command==="external" ? "Checking authorization and processing the selected page if permitted…" : "Checking document",async()=>{
      if(command!=="preview")await call("documents/"+id,{action:command,index,text,consent:command==="external"});
      setDetail(["preview","correct","confirm","external"].includes(command)?await call<Detail>("documents/"+id):null);
    });
  }
  return <section className="mt-4 border-t border-stone-300 pt-4">
    <h3 className="text-lg font-semibold">Files for {book.title}</h3>
    <p className="text-sm">{[book.edition,book.publisher,book.isbn].filter(Boolean).join(" · ") || "Library entry " + book.id.slice(0,8)}</p>
    <p className="text-sm my-2">Book metadata contains no reading content. Attach your own PDF, EPUB, JPEG or PNG. Up to 5 MiB, 32 pages or sections, 12 MP per photo.</p>
    <form onSubmit={upload}>
      <label>Choose a document<input type="file" name="file" accept=".pdf,.epub,.png,.jpg,.jpeg" required/></label>
      <label className="py-4"><input name="permission" value="local" type="checkbox" required style={{width:"auto",display:"inline"}}/> I have permission to store and process this file locally. No external sharing.</label>
      <button disabled={!!busy}>Upload document</button>
    </form>
    {busy && <p role="status">{busy}</p>}
    {message && <p role="alert">{message}</p>}
    <button className="secondary" onClick={()=>{setMessage("");setRevision(v=>v+1);}}>Refresh status</button>
    {items.map(d=><div key={d.id} className="my-5 space-y-3 border-t border-stone-300 pt-3">
      <strong>{d.name}</strong>
      <p aria-live="polite">{labels[d.state]}</p>
      {d.issue && <p role="alert">{d.issue}</p>}
      <div className="flex gap-2 flex-wrap">
        {["review","complete","confirm"].includes(d.state) && <button disabled={!!busy} onClick={()=>action(d.id,"preview")}>Verify extraction</button>}
        {["queued","running"].includes(d.state) && <button disabled={!!busy} onClick={()=>action(d.id,"cancel")}>Cancel job</button>}
        {["failed","cancelled"].includes(d.state) && d.attempt<3 && <button disabled={!!busy} onClick={()=>action(d.id,"retry")}>Retry locally</button>}
        <button className="secondary" disabled={!!busy} onClick={()=>action(d.id,"remove")}>Delete file</button>
      </div>
      <a href={"/api/v1/documents/"+d.id+"/original"} download>Download original</a>
      {detail?.id===d.id && <div>
        {d.state==="confirm" && <><p>Check this edition before continuing. The title or page count differs. File title: {detail.title || "unknown"}. File locations: {detail.expected}. Saved pages: {book.pages ?? "unknown"}. A partial file does not establish the full book length.</p><button disabled={!!busy} onClick={()=>action(d.id,"confirm")}>Confirm this edition</button></>}
        <p className="font-semibold">{detail.units.length} of {detail.expected} locations inspected · {detail.unresolved} unresolved</p>
        {detail.units.map(u=><details key={u.index} className="my-3">
          <summary>{u.location} · {u.method} · {u.quality}</summary>
          <p className="mt-2 text-sm">{u.reason}. {u.label ? "PDF label " + u.label + ". " : ""}Printed page unverified.</p>
          <p className="my-3 whitespace-pre-wrap">{u.sample || "No usable sample"}</p>
          <p>{u.warnings.join(" · ")}</p>
          {d.state==="review" && u.quality==="review" && <form onSubmit={e=>{e.preventDefault();action(d.id,"correct",u.index,String(new FormData(e.currentTarget).get("text")));}}>
            <label>Verified transcription of this entire location<textarea name="text" className="w-full bg-white p-2" required maxLength={1500}/></label>
            <button disabled={!!busy}>Save correction</button>
          </form>}
          {u.external && <details className="my-2">
            <summary>Consider external OCR</summary>
            <p className="font-semibold">Separate authorization required</p>
            <p>Local evidence needs review. Only a rendering of {u.location} would go to Sarvam Akshar. Estimate ₹0.50 before GST. Retention guidance differs between 8 and 45 days. Account terms and spending approval are required. Close this section to decline.</p>
            <button disabled={!!busy} onClick={()=>action(d.id,"external",u.index)}>Authorize one page</button>
          </details>}
        </details>)}
      </div>}
    </div>)}
  </section>;
}

export function Documents({book}:{book:Book}){
  const [open,setOpen]=useState(false);
  return <div className="mt-4">
    <button className="secondary" aria-expanded={open} onClick={()=>setOpen(!open)}>{open?"Close documents":"Attach or verify files"}</button>
    {open && <Panel book={book}/>}
  </div>;
}
