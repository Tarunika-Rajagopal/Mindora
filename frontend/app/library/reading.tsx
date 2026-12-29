import {Recovery} from "./recovery";
import {Quiz} from "./quiz";
import {useEffect,useRef,useState} from "react";
import type {Book} from "./client";
import {Schedule,type Preview} from "./planner";

type Coverage={unique:number;continuous:number;total:number|null;remaining:number|null;percent:number|null;ranges:number[][];unread:number[][]};
type State={edition:string;physical:Coverage;sources:{name:string;kind:string;id:string;coverage:Coverage}[];
 target:{sequence:number;unit:string;baseline:number;coverage:Coverage;needs_review:boolean}|null;
 claims:{id:string;source:string;first:number;last:number;day:string;printed:number|null;duration:number;pace:{source:string;per_hour:number}|null}[]};
type Place={id:string;stamp:string;kind:string;unit:number;block:number;revision:number;count:number;chapters:string[];quality:string};
type Page={stamp:string;png?:string;text?:string[];chapter?:string;location?:string};
type Proposal={inputs:object;preview:Preview};
class Network extends Error{}
async function request<T>(path:string,body?:object):Promise<T>{
 const r=await fetch("/api/v1/"+path,{method:body?"POST":"GET",cache:"no-store",redirect:"error",credentials:"same-origin",headers:{"Content-Type":"application/json","X-Biblion-Request":"1"},body:body?JSON.stringify(body):undefined,signal:AbortSignal.timeout(32000)}).catch(()=>null);
 if(!r)throw new Network("Connection interrupted. Check the saved state and retry.");
 if(r.status===401)window.location.replace("/login");
 const data=await r.json().catch(()=>null);
 if(!data||r.status>=500)throw new Network("Server unavailable. Retry after reconnecting.");
 if(!r.ok)throw Error(data.message||"Check your selection.");
 return data;
}
function ranges(items:number[][]){return items.map(([a,b])=>a===b?a:a+"–"+b).join(", ")||"None";}
function Meter({value:c,label}:{value:Coverage;label:string}){
 return <div className="space-y-1 rounded-lg bg-white p-3">
 <strong>{label}</strong>
 <p>{c.unique} / {c.total??"unknown"} · {c.percent===null?"Percentage unavailable":c.percent+"%"} · {c.remaining??"Unknown"} remaining</p>
 {c.total&&<progress className="w-full accent-teal-800" value={c.unique} max={c.total} aria-label={label}/>}
 <p>Continuous through {c.continuous} · Confirmed {ranges(c.ranges)}</p>
 {c.total!==null&&<p>Unread {ranges(c.unread)}</p>}
 </div>
}
function today(){
 const d=new Date();
 return [d.getFullYear(),String(d.getMonth()+1).padStart(2,"0"),String(d.getDate()).padStart(2,"0")].join("-");
}
export function Reading({book}:{book:Book}){
 const [open,toggle]=useState(false);
 return <section className="mt-4 min-w-0 [overflow-wrap:anywhere]">
 <button aria-expanded={open} onClick={()=>toggle(!open)}>{open?"Close reader":"Reading & progress"}</button>
 {open&&<Workspace book={book}/>}</section>;
}
function Workspace({book}:{book:Book}){
 const path="reading/"+book.id;
 const [state,set]=useState<State>();
 const [busy,wait]=useState(true),[error,fail]=useState(""),[notice,say]=useState("");
 const [place,locate]=useState<Place>(),[page,display]=useState<Page>();
 const [jump,target]=useState(1),[zoom,scale]=useState(100);
 const [pending,queue]=useState<object|null>(null);
 const [proposal,propose]=useState<Proposal>();
 const [watch,observe]=useState(false),[seconds,tick]=useState(0);
 const last=useRef(0);
 const storage="biblion.pending."+book.id;
 useEffect(()=>{
  let current=true;
  request<State>(path).then(v=>{if(current){set(v);const raw=sessionStorage.getItem(storage);if(raw){const event=JSON.parse(raw);if(event.edition===v.edition)queue(event);}}}).catch(e=>{if(current)fail(e.message);}).finally(()=>{if(current)wait(false);});
  return ()=>{current=false;};
 },[path,storage]);
 useEffect(()=>{
  if(!watch)return;
  const update=()=>{last.current=performance.now();};
  const suspend=()=>{last.current=-60000;};
  update();
  const timer=setInterval(()=>{if(document.visibilityState==="visible"&&document.hasFocus()&&performance.now()-last.current<=30000)tick(s=>Math.min(1800,s+1));},1000);
  window.addEventListener("blur",suspend);document.addEventListener("visibilitychange",suspend);
  return ()=>{clearInterval(timer);window.removeEventListener("blur",suspend);document.removeEventListener("visibilitychange",suspend);};
 },[watch]);
 async function run(work:()=>Promise<void>){
  wait(true);fail("");say("");
  try{await work();}catch(e){fail((e as Error).message);}finally{wait(false);}
 }
 function reset(){observe(false);tick(0);}
 async function go(p:Place,unit:number,block=0,save=true){
  if(unit<1||unit>p.count||!Number.isInteger(unit))throw Error("Choose a location within this document.");
  reset();
  const route=path+"/files/"+p.id;
  const data=await request<Page>(route+"/"+unit);
  if(p.stamp!==data.stamp)throw Error("Document changed. Reopen it.");
  const revision=save?(await request<{revision:number}>(route+"/position",{stamp:p.stamp,unit,block,revision:p.revision})).revision:p.revision;
  locate({...p,unit,block,revision});display(data);target(unit);
  say(save?"Position saved. Reading coverage unchanged.":revision?"Saved position restored.":"Opened without recording progress.");
 }
 async function load(id:string){
  display(undefined);locate(undefined);reset();scale(100);
  const p=await request<Place>(path+"/files/"+id);
  await go(p,p.unit,p.block,false);
 }
 async function send(event:object){
  propose(undefined);
  try{
   const data=await request<{summary:State;replayed:boolean}>(path+"/events",event);
   set(data.summary);queue(null);sessionStorage.removeItem(storage);reset();
   say(data.replayed?"Already saved. No duplicate credit.":"Reading evidence saved.");
  }catch(e){
   if(e instanceof Network){queue(event);sessionStorage.setItem(storage,JSON.stringify(event));}
   throw e;
  }
 }
 const pdf=place?.kind==="pdf";
 const mark=()=>{last.current=performance.now();};
 const move=(n:number)=>place&&!busy&&void run(()=>go(place,n));
 return <div className="mt-4 space-y-4 rounded-xl bg-[#edf1eb] p-3 text-stone-900 sm:p-5" aria-busy={busy}>
 <h2 className="font-serif text-2xl">{book.title}</h2>
 <p>Edition · {book.edition||book.isbn||"Unspecified"} · {book.authors.join(", ")}</p>
 <p role="status" aria-live="polite">{busy?"Loading…":notice}</p>
 {error&&<p role="alert" className="text-red-900">{error}</p>}
 {pending&&<aside className="rounded-lg bg-amber-50 p-3"><p>Unconfirmed submission. Retry the same event after reconnecting, even if the server already received it.</p>
 <button disabled={busy} onClick={()=>void run(()=>send(pending))}>Retry saved event</button>
 <button disabled={busy} className="secondary" onClick={()=>{sessionStorage.removeItem(storage);queue(null);}}>Discard pending request</button></aside>}
 {state&&<>
 <Recovery key={state.claims.map(x=>x.id).join()} path={path} resume={id=>void run(()=>load(id))}/>
 {state.sources.map(s=><div key={s.id} className="space-y-2">
 <button disabled={busy} className="secondary" onClick={()=>void run(()=>load(s.id))}>Read {s.name}</button>
 <Meter label={s.kind==="pdf"?"PDF file pages only":"EPUB sections only"} value={s.coverage}/></div>)}
 {!state.sources.length&&<p>Attach a supported PDF or EPUB to read digitally. Physical entry works without a file.</p>}
 {place&&page&&<section className="space-y-3" aria-label="Digital reader" tabIndex={0} onPointerDown={mark} onWheel={mark} onKeyDown={e=>{
  mark();if(e.target!==e.currentTarget)return;
  if(e.key==="ArrowLeft"&&place.unit>1)move(place.unit-1);
  if(e.key==="ArrowRight"&&place.unit<place.count)move(place.unit+1);
 }}>
 <h3 className="font-semibold">{pdf?"PDF page":"Spine section"} {place.unit} of {place.count}{!pdf&&" · "+page.chapter}</h3>
 <p>Original source · Extraction {place.quality}. Navigation does not confirm reading.</p>
 <fieldset className="flex min-w-0 flex-wrap items-end gap-2" disabled={busy}>
 <button disabled={place.unit===1} onClick={()=>move(place.unit-1)}>Previous</button>
 <button disabled={place.unit===place.count} onClick={()=>move(place.unit+1)}>Next</button>
 {pdf?<><label className="w-24">Go to page<input type="number" min={1} max={place.count} value={jump} onChange={e=>target(Number(e.target.value))}/></label><button onClick={()=>move(jump)}>Go</button></>:<label>Chapter<select className="max-w-full border bg-white p-2" value={place.unit} onChange={e=>move(Number(e.target.value))}>{place.chapters.map((x,i)=><option key={i} value={i+1}>{i+1} · {x}</option>)}</select></label>}
 <button className="secondary" onClick={()=>scale(Math.max(75,zoom-25))} aria-label="Zoom out">−</button>
 <button className="secondary" onClick={()=>scale(100)}>Fit width</button>
 <button className="secondary" onClick={()=>scale(Math.min(250,zoom+25))} aria-label="Zoom in">+</button>{zoom}%
 </fieldset>
 {pdf?<div className="max-h-[75vh] overflow-auto rounded border bg-white" key={place.unit}>
 {/* eslint-disable-next-line @next/next/no-img-element */}
 <img src={"data:image/png;base64,"+page.png} alt={"Rendered PDF page "+place.unit} style={{width:zoom+"%",maxWidth:"none",margin:"auto"}} onError={()=>fail("Image could not be displayed.")}/>
 </div>:<div className="space-y-4 rounded-lg bg-white p-4">
 <p>Section {page.location} · Passage {place.block+1} of {page.text?.length}</p>
 <div id={path+"-passage"} className="whitespace-pre-wrap font-serif leading-relaxed" style={{fontSize:zoom*0.012+"rem"}}>{page.text?.[place.block]||"No displayable text in this block."}</div>
 <div className="flex flex-wrap gap-2">{[-1,1].map(delta=><button key={delta} className="secondary" disabled={busy||place.block+delta<0||place.block+delta>=(page.text?.length??0)} onClick={()=>void run(()=>go(place,place.unit,place.block+delta))}>{delta===1?"Next passage":"Previous passage"}</button>)}</div></div>}
 <p>Only explicit confirmations count. Activity estimates cannot establish attention or comprehension.</p>
 <label><input type="checkbox" className="!w-auto" checked={watch} onChange={e=>{observe(e.target.checked);tick(0);}}/> Include visible interaction time on this unit · {seconds}s</label>
 <form key={place.id+":"+place.unit} onSubmit={e=>{e.preventDefault();const form=new FormData(e.currentTarget);
 void run(()=>send({id:crypto.randomUUID(),edition:state.edition,document:place.id,stamp:place.stamp,first:place.unit,last:place.unit,day:today(),confirmed:true,printed:Number(form.get("printed"))||null,active:watch&&seconds?seconds:null}));}}>
 {pdf&&<label>Confirmed printed page (optional)<input name="printed" type="number" min={1} max={100000}/></label>}
 <p>{pdf?"Leave blank unless you verified this exact printed page in this edition.":"Section credit covers the entire section. EPUB sections do not map to printed pages."}</p>
 <button disabled={busy||!!pending}>{pdf?"Confirm page read":"Confirm whole section read"}</button>
 </form></section>}
 {place&&<Quiz key={[place.stamp,place.revision,...state.claims.map(x=>x.id)].join(":")} path={path} edition={state.edition} document={place.id} stamp={place.stamp} kind={place.kind}/>}
 <Notebook refresh={async()=>set(await request<State>(path))} path={path} edition={state.edition} claims={state.claims} place={place} restore={a=>void run(async()=>{
 const p=await request<Place>(path+"/files/"+a.document);
 if(p.stamp!==a.stamp)throw Error("Source changed.");
 await go(p,a.unit,a.block);
 setTimeout(()=>{
 const el=document.getElementById(path+"-passage");
 (el??document.querySelector('img[alt^="Rendered PDF"]'))?.scrollIntoView({block:"center"});
 if(el?.firstChild&&a.quote){
 const start=Array.from(el.textContent??"").slice(0,a.start).join("").length;
 if(el.textContent?.slice(start,start+a.quote.length)===a.quote)window.getSelection()?.setBaseAndExtent(el.firstChild,start,el.firstChild,start+a.quote.length);
 }
 },150);
 })}/>
 <Meter label="Edition pages · physical and mapped PDF" value={state.physical}/>
 <p>Unmapped pages stay separate. Overlaps count once. All reading claims are self-reported.</p>
 <details><summary>Record physical reading</summary>
 <form className="space-y-3" onSubmit={e=>{e.preventDefault();const form=new FormData(e.currentTarget);
 const first=Number(form.get("first")),last=Number(form.get("last"));
 if(last<first){fail("End page must follow or equal the start.");return;}
 void run(()=>send({id:crypto.randomUUID(),edition:state.edition,first,last,minutes:Number(form.get("minutes"))||null,day:form.get("day"),confirmed:true}));}}>
 <label>First printed page<input name="first" type="number" required min={1} max={book.pages??100000}/></label>
 <label>Last printed page (inclusive)<input name="last" type="number" required min={1} max={book.pages??100000}/></label>
 <label>Minutes (optional)<input name="minutes" type="number" min={1} max={720}/></label>
 <label>Reading date<input name="day" type="date" required max={today()} defaultValue={today()}/></label>
 <label><input type="checkbox" required className="!w-auto"/> I read these pages in the selected edition.</label>
 <button disabled={busy||!!pending}>Save physical reading</button>
 </form></details>
 {state.claims.length>0&&<details><summary>Review or correct claims</summary><p>Withdraw an incorrect claim and enter the correct range. This preserves the original evidence.</p>
 {state.claims.map(x=><div className="my-3" key={x.id}><p>{x.day} · {x.source} {x.first}–{x.last} {x.printed&&"→ printed "+x.printed}</p>
 <p>{x.duration?x.duration+"s · ":""}{x.pace?x.pace.per_hour+" units/hour · "+x.pace.source:"Insufficient pace evidence"}</p>
 <button disabled={busy||!!pending} className="secondary" onClick={()=>{if(window.confirm("Withdraw this reading claim?"))void run(()=>send({id:crypto.randomUUID(),edition:state.edition,undo:x.id,confirmed:true}));}}>Withdraw claim</button></div>)}</details>}
 {state.target&&<div className="space-y-3">
 <strong>Plan {state.target.sequence} · {state.target.needs_review?"Review workload":"Baseline unchanged"}</strong>
 <p>Planned baseline {state.target.baseline} · {state.target.coverage.remaining} {state.target.unit} units remaining. Unreported work is unknown.</p>
 <button disabled={busy||!!pending} onClick={()=>void run(async()=>{propose(undefined);propose(await request<Proposal>(path+"/revision",{}));})}>Preview updated plan</button>
 {proposal&&<><Schedule result={proposal.preview.result}/>
 {proposal.preview.signature&&<button disabled={busy} onClick={()=>void run(async()=>{
 if(!window.confirm("Confirm positions and availability across all listed books and save this revision?"))return;
 await request("plans/confirm",{inputs:proposal.inputs,signature:proposal.preview.signature,expires:proposal.preview.expires});
 propose(undefined);set(await request<State>(path));say("Revision saved. Reopen Reading planner for the latest schedule.");
 })}>Confirm updated plan</button>}</>}
 </div>}
 </>}
 </div>;
}
type Anchor={document?:string;stamp:string;unit:number;block:number;start:number;kind:string;quote:string;chapter:string;evidence:string};
type Entry={id:string;revision:number;body:string;concept:string;valid:boolean;anchor:Anchor;updated:string;session?:string};
type Session={id:string;revision:number;mode:string;state:string;seconds:{active:number;paused:number};events:string[];reported:number;created:string};
type Journal={sessions:Session[];notes:Entry[]};

function Notebook({path,edition,place,restore,claims,refresh}:{refresh:()=>Promise<void>;path:string;edition:string;place?:Place;restore:(a:Anchor)=>void;claims:State["claims"]}){
 const url=path+"/study";
 const [data,set]=useState<Journal>(),[msg,say]=useState(""),[busy,wait]=useState(false);
 const [q,search]=useState(""),[edit,change]=useState<Entry>(),[body,write]=useState(""),[concept,tag]=useState("");
 const [paper,physical]=useState(false),[selected,pick]=useState<{quote:string;start:number;key:string}>();
 const digital=!!place&&!paper;
 const key=[place?.stamp,place?.unit,place?.block].join("/");
 const selection=selected?.key===key?selected:undefined;
 const active=data?.sessions.find(x=>x.state==="active");
 useEffect(()=>{
  let ok=true;
  request<Journal>(url).then(d=>{if(ok)set(d);}).catch(e=>{if(ok)say(e.message);});
  return ()=>{ok=false;};
 },[url,claims]);
 useEffect(()=>{
  const capture=()=>{
   const sel=window.getSelection();
   const el=document.getElementById(path+"-passage");
   if(!sel?.rangeCount||sel.isCollapsed||!el)return;
   const r=sel.getRangeAt(0);
   if(!el.contains(r.commonAncestorContainer))return;
   const before=r.cloneRange();before.selectNodeContents(el);before.setEnd(r.startContainer,r.startOffset);
   pick({key,start:Array.from(before.toString()).length,quote:r.toString()});
  };
  document.addEventListener("selectionchange",capture);
  return ()=>document.removeEventListener("selectionchange",capture);
 },[key,path]);
 useEffect(()=>{
  if(!active)return;
  const t=setInterval(async()=>{
   if(document.visibilityState!=="visible"||!document.hasFocus())return;
   try{
    await request(url+"/session",{action:"pulse",id:active.id,mode:active.mode,revision:active.revision});
    set(await request<Journal>(url));
   }catch{say("Session interrupted or changed. Refresh notebook to reconcile.");}
  },30000);
  return ()=>clearInterval(t);
 },[url,active]);
 async function perform(work:()=>Promise<string>){
  wait(true);
  try{const message=await work();set(await request<Journal>(url));say(message);}
  catch(e){say((e as Error).message+" Refresh notebook before retrying.");}
  finally{wait(false);}
 }
 function session(action:string,x?:Session){
  void perform(async()=>{
   await request(url+"/session",{action,id:x?.id??crypto.randomUUID(),mode:x?.mode??(digital?"digital":"physical"),revision:x?.revision??0});
   return "Session saved.";
  });
 }
 function editor(v?:Entry){change(v);write(v?.body??"");tag(v?.concept??"");}
 function save(form:HTMLFormElement,kind:string){
  const f=new FormData(form);
  const location=digital?{document:place.id,unit:place.unit,block:place.block,stamp:place.stamp,...(kind==="highlight"&&place.kind==="epub"&&selection?{start:selection.start,quote:selection.quote}:{})}:{unit:Number(f.get("page"))||null,chapter:f.get("chapter"),quote:f.get("quote")};
  void perform(async()=>{
   const result=await request<{similar:string[]}>(url+"/notes",{edition,body,concept,...(edit?{id:edit.id,revision:edit.revision}:{kind,...location})});
   editor();pick(undefined);form.reset();search("");
   return result.similar.length?"Possible paraphrase found. Entries kept separate.":"Saved to notebook.";
  });
 }
 const matches=data?.notes.filter(v=>[v.body,v.concept,v.anchor.chapter,v.anchor.quote,v.anchor.kind].join(" ").toLowerCase().includes(q.trim().toLowerCase()))??[];
 return <section className="space-y-3 rounded-xl border border-stone-200 bg-white p-4 [overflow-wrap:anywhere]" aria-label="Notebook">
 <div className="flex flex-wrap items-center justify-between gap-2"><h3 className="font-serif text-xl">Reading notebook</h3><button className="secondary" disabled={busy} onClick={()=>void perform(async()=>"Updated.")}>Refresh notebook</button></div>
 <p role="status">{msg}</p>
 {data&&<Tutor refresh={refresh} key={[edition,key,...data.notes.map(n=>n.id+n.revision+n.valid),...claims.map(x=>x.id)].join(":")} path={path} edition={edition} place={place} entries={data.notes} restore={restore}/>} 
 <fieldset disabled={busy||!data} className="min-w-0 space-y-3">
 {place&&<label>Annotation source<select value={paper?"physical":"digital"} onChange={e=>physical(e.target.value==="physical")}><option value="digital">Open document</option><option value="physical">Printed book</option></select></label>}
 <p className="text-sm">Session time is separate from confirmed progress and pace. A disconnected session stops accruing time after 90 seconds.</p>
 {!active&&<button onClick={()=>session("start")}>Start {digital?"digital":"physical"} session</button>}
 {data?.sessions.map(x=><div key={x.id} className="space-y-2 border-l-2 border-teal-700 pl-3 text-sm">
 <strong>{x.mode} · {x.state}</strong> · {new Date(x.created).toLocaleString()}
 <p>{x.seconds.active}s active · {x.seconds.paused}s paused · {x.events.length} claims · {x.reported} reported min · {data.notes.filter(n=>n.session===x.id).length} marks</p>
 {!["ended","cancelled"].includes(x.state)&&<div className="flex flex-wrap gap-2">{x.state==="active"?<button onClick={()=>session("pause",x)}>Pause session</button>:<button onClick={()=>session("resume",x)}>Resume session</button>}
 <button onClick={()=>session("end",x)}>End session</button><button className="secondary" onClick={()=>session("cancel",x)}>Cancel session</button></div>}
 </div>)}
 <form className="space-y-2 border-t pt-3" onSubmit={e=>{e.preventDefault();save(e.currentTarget,((e.nativeEvent as SubmitEvent).submitter as HTMLButtonElement)?.value||"note");}}>
 {edit?<p>Editing personal text and concept. The original reference stays fixed.</p>:digital?<p>{place.kind==="pdf"?"PDF page only · text selection unavailable":"Select text in the displayed EPUB passage to highlight it."} · {place.unit}</p>:<>
 <div className="grid gap-2 sm:grid-cols-2"><label>Printed page<input type="number" name="page" min="1" max="100000"/></label><label>Chapter reference<input name="chapter" maxLength={120}/></label></div>
 <label>User-supplied quotation<input name="quote" maxLength={1500}/></label></>}
 {digital&&selection&&!edit&&<blockquote className="bg-amber-100 p-2">{selection.quote}</blockquote>}
 <label>Personal note<textarea rows={3} className="w-full rounded-lg border p-2" maxLength={4000} value={body} onChange={e=>write(e.target.value)}/></label>
 <label>Concept<input maxLength={80} value={concept} onChange={e=>tag(e.target.value)}/></label>
 <div className="flex flex-wrap gap-2"><button value="note">{edit?"Update note":"Save note"}</button>
 {edit?<button type="button" onClick={()=>editor()}>Cancel edit</button>:<><button className="secondary" value="bookmark">Add bookmark</button><button className="secondary" value="highlight">{digital&&place.kind==="pdf"?"Mark PDF page":"Save highlight"}</button></>}</div>
 </form>
 <label>Search notes and concepts<input value={q} onChange={e=>search(e.target.value)}/></label>
 <p>{matches.length} saved entries</p>
 {matches.map(v=><div key={v.id} className="space-y-2 rounded-lg bg-stone-50 p-3">
 <strong>{v.anchor.kind} · {v.concept}</strong><p className="text-xs">{new Date(v.updated).toLocaleString()} · {v.anchor.evidence} {v.anchor.unit} {v.anchor.chapter}</p>
 {!v.valid&&<p>Source changed or unavailable. Historical reference only.</p>}
 {v.anchor.quote&&<blockquote className="bg-amber-100 p-2">{v.anchor.quote}</blockquote>}
 {v.body&&<p className="whitespace-pre-wrap">Personal note · {v.body}</p>}
 <div className="flex flex-wrap items-center gap-3">
 {v.anchor.document&&v.valid&&<button onClick={()=>restore(v.anchor)}>Open mark</button>}
 <button className="secondary" onClick={()=>editor(v)}>Edit note</button>
 <a download={"annotation-"+v.id+".json"} href={"data:application/json;charset=utf-8,"+encodeURIComponent(JSON.stringify(v,null,2))}>Export JSON</a>
 <button className="secondary" onClick={()=>{if(window.confirm("Delete this entry permanently?"))void perform(async()=>{await request(url+"/notes/"+v.id+"/delete/"+v.revision,{});if(edit?.id===v.id)editor();return "Entry deleted.";});}}>Delete entry</button>
 </div></div>)}
 </fieldset></section>
}
type Citation={id:string;kind:string;unit?:number;block?:number;document?:string;stamp?:string;location?:string;text:string;semantic:number};
type Answer={query:{language:string};question:string;answer:string;mode:string;quote?:string;sources:Citation[];limit?:string};

function Tutor({path,edition,place,entries,restore,refresh}:{refresh:()=>Promise<void>;path:string;edition:string;place?:Place;entries:Entry[];restore:(a:Anchor)=>void}){
 const [messages,show]=useState<Answer[]>([]),[error,fail]=useState(""),[busy,wait]=useState(false);
 const [draft,fill]=useState("");
 const [source,choose]=useState("");
 async function ask(form:HTMLFormElement,mode:string|null|undefined){
  if(busy)return;
  const semantic=mode==="semantic",paid=semantic||mode==="sarvam";
  if(paid&&!window.confirm("Send your question and up to three matching passages of confirmed reading to Sarvam for "+(semantic?"EmbeddingGemma 2 ranking":"105B sentence selection")+"? Confirm you have permission. Charges may apply."))return;
  const f=new FormData(form),question=String(f.get("question")).trim();
  wait(true);fail("");
  try{
   const query={question,edition,level:f.get("level"),language:String(f.get("language")),...(source?{entry:source}:{document:place?.id,stamp:place?.stamp})};
   const result=await request<Answer>(path+"/ask",paid?{...query,external:!semantic,semantic,consent:true}:query);
   show(old=>[{...result,question,query},...old].slice(0,8));
  }catch(e){fail((e as Error).message);}finally{wait(false);}
 }
 return <details className="rounded-xl border border-teal-800 bg-white p-4">
 <summary className="cursor-pointer font-semibold">Ask about this book</summary>
 <p className="my-2 text-sm">Local search · Confirmed units through your saved position, or one chosen entry. Only verified selections count as book text. Save a highlight to ask about a selection. Use “Explain this passage” for the selected entry.</p>
 <VoicePanel path={path} edition={edition} refresh={refresh} setQuestion={fill}/>
 <form className="space-y-2" onSubmit={e=>{e.preventDefault();void ask(e.currentTarget,(e.nativeEvent as SubmitEvent).submitter?.getAttribute("value"));}}>
 <label>Evidence<select className="w-full" value={source} onChange={e=>{choose(e.target.value);show([]);}}>
 <option value="">Open document · read portions</option>
 {entries.filter(x=>x.valid&&(x.body||x.anchor.quote)).map(x=><option key={x.id} value={x.id}>{x.anchor.kind} · {(x.anchor.quote||x.body).slice(0,50)}</option>)}
 </select></label>
 <label>Book question<input required name="question" value={draft} onChange={e=>fill(e.target.value)} maxLength={400}/></label>
 <div className="flex flex-wrap gap-4"><label>Explanation<select name="level"><option value="direct">Exact evidence</option><option value="simple">Simple</option><option value="example">Study example</option></select></label>
 <label>Reply language<select name="language"><option value="en">English</option><option value="ta">தமிழ்</option></select></label></div>
 <div className="flex flex-wrap gap-2"><button className="secondary" disabled={busy}>{busy?"Searching…":"Ask question"}</button>
 {place&&!source&&<button type="submit" value="sarvam" disabled={busy}>Ask Sarvam · Paid</button>}
 {place&&!source&&<button type="submit" value="semantic" disabled={busy} className="secondary">Rank passages · Paid</button>}
 <button type="button" className="secondary" disabled={busy} onClick={()=>show([])}>Clear answers</button></div>
 {place&&!source&&<p className="text-sm text-stone-600">Ask locally for a quick answer. Ask Sarvam selects a sentence. Rank passages uses EmbeddingGemma 2 to compare two or three eligible passages. A single match stays local.</p>}
 </form>
 {error&&<p role="alert">{error}</p>}
 <div aria-live="polite">{messages.map((m,i)=><div key={i} className="mt-3 space-y-2 rounded-lg bg-stone-50 p-3">
 <strong>{m.question}</strong><p className="text-sm">{m.mode}</p><p>{m.answer}</p>
 {m.quote&&<blockquote className="border-l-2 border-teal-700 pl-3 font-serif">{m.quote}</blockquote>}
 {m.sources.map(c=><div key={c.id}><p>{c.kind} · {c.unit} {c.location} · {c.id.slice(0,10)}</p>
 {c.document&&<button className="secondary" onClick={()=>restore({document:c.document,stamp:c.stamp!,block:c.block!,unit:c.unit!,kind:"citation",start:Array.from(c.text.slice(0,c.text.indexOf(m.quote??""))).length,quote:"",chapter:"",evidence:c.kind})}>Open citation</button>}</div>)}
 {m.sources.length>0&&<SpeechOutput key={JSON.stringify(m.query)+m.sources[0].id} m={m} path={path} edition={edition}/>}
 <p className="text-xs">{m.limit}</p>
 </div>)}</div>
 </details>
}
type VoiceProps={path:string;edition:string;setQuestion:(s:string)=>void;refresh:()=>Promise<void>};

function encodeWav(buffer:AudioBuffer){
 const samples=buffer.getChannelData(0),raw=new ArrayBuffer(44+2*samples.length),v=new DataView(raw);
 function word(i:number,s:string){for(let j=0;j<s.length;j++)v.setUint8(i+j,s.charCodeAt(j));}
 word(0,"RIFF");v.setUint32(4,36+2*samples.length,true);word(8,"WAVEfmt ");v.setUint32(16,16,true);
 v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,buffer.sampleRate,true);v.setUint32(28,buffer.sampleRate*2,true);
 v.setUint16(32,2,true);v.setUint16(34,16,true);word(36,"data");v.setUint32(40,samples.length*2,true);
 samples.forEach((x,i)=>v.setInt16(44+i*2,Math.min(1,Math.max(-1,x))*32767,true));
 let s="";const bytes=new Uint8Array(raw);
 for(let i=0;i<bytes.length;i+=8192)s+=String.fromCharCode(...bytes.subarray(i,i+8192));
 return btoa(s);
}

function VoicePanel({path,edition,setQuestion,refresh}:VoiceProps){
 const [lang,language]=useState("en-IN"),[clip,store]=useState(""),[text,edit]=useState(""),[proposal,translate]=useState("");
 const [busy,wait]=useState(false),[msg,say]=useState(""),[recording,record]=useState(false);
 const recorder=useRef<MediaRecorder|null>(null),mounted=useRef(true),attempt=useRef("");
 useEffect(()=>{mounted.current=true;return ()=>{mounted.current=false;recorder.current?.stream.getTracks().forEach(t=>t.stop());};},[]);
 async function run(fn:()=>Promise<void>){
  wait(true);say("");
  try{await fn();}catch(e){say((e as Error).message+" You can still type a question.");}finally{wait(false);}
 }
 async function prepare(file:Blob){
  store("");if(!file.size||file.size>1500000)throw Error("Clip too large or empty.");
  const ctx=new AudioContext({sampleRate:16000});
  try{
   const audio=await ctx.decodeAudioData(await file.arrayBuffer());
   if(audio.duration>15||audio.numberOfChannels!==1)throw Error("Use a mono clip up to 15 seconds.");
   store(encodeWav(audio));say("Ready for review · "+audio.duration.toFixed(1)+" seconds");
  }finally{await ctx.close();}
 }
 async function start(){
  const stream=await navigator.mediaDevices.getUserMedia({audio:{channelCount:1}});
  if(!mounted.current){stream.getTracks().forEach(t=>t.stop());return;}
  try{
   const r=new MediaRecorder(stream);recorder.current=r;const chunks:Blob[]=[];
   r.ondataavailable=e=>chunks.push(e.data);
   const timer=setTimeout(()=>{if(r.state==="recording")r.stop();},14000);
   r.onstop=()=>{clearTimeout(timer);stream.getTracks().forEach(t=>t.stop());if(mounted.current){record(false);void run(()=>prepare(new Blob(chunks)));}};
   r.start();store("");record(true);
  }catch(e){stream.getTracks().forEach(t=>t.stop());throw e;}
 }
 const fields={edition,lang,consent:true};
 function confirmSend(action:string){return window.confirm("Send this "+action+" to Sarvam? Charges may apply. Confirm you have permission.");}
 const pages=text.match(/^(?:pages? |பக்கம் )?(\d+)\s*(?:to|through|–|-|முதல்)\s*(\d+)(?: வரை)?[.]?$/i);
 return <section className="my-3 space-y-2 rounded-lg bg-teal-50 p-3">
 <h4 className="font-semibold">Voice input</h4>
 <p className="text-sm">Recording stays local until you approve transcription. External processing requires a separate active budget.</p>
 <label>Spoken language<select value={lang} onChange={e=>{language(e.target.value);translate("");}}><option value="en-IN">English</option><option value="ta-IN">தமிழ்</option><option value="mixed">Tamil + English</option></select></label>
 {recording?<button className="bg-red-800" onClick={()=>recorder.current?.stop()}>Recording · Stop recording</button>:<button disabled={busy} onClick={()=>void run(start)}>Record up to 14 seconds</button>}
 <input type="file" aria-label="Voice clip" accept="audio/wav,audio/webm" disabled={recording||busy} onChange={e=>{const f=e.target.files?.[0];e.target.value="";if(f)void run(()=>prepare(f));}}/>
 {clip&&<><audio className="max-w-full" controls src={"data:audio/wav;base64,"+clip}/>
 <button disabled={busy} onClick={()=>{if(confirmSend("audio"))void run(async()=>{
 const r=await request<{transcript:string}>(path+"/voice/listen",{...fields,audio:clip});
 edit(r.transcript);translate("");store("");attempt.current="";say("Check the transcript before using it.");
 });}}>Transcribe clip</button><button onClick={()=>store("")}>Discard clip</button></>}
 <label>Review transcript<textarea className="w-full rounded-lg border bg-white p-2" maxLength={400} value={text} onChange={e=>{edit(e.target.value);translate("");attempt.current="";}}/></label>
 <div className="flex flex-wrap gap-2">
 <button disabled={!text.trim()||busy} onClick={()=>{setQuestion(text);say("Question ready. Review and ask below.");}}>Use as question</button>
 <button disabled={busy||!text.trim()||lang==="mixed"} onClick={()=>{if(confirmSend("transcript"))void run(async()=>translate((await request<{proposal:string}>(path+"/voice/translate",{...fields,text})).proposal));}}>Suggest translation</button>
 <button disabled={busy||!text.trim()} onClick={()=>{if(window.confirm("Save the reviewed transcript to this book?"))void run(async()=>{await request(path+"/study/notes",{edition,body:text,concept:"Voice transcript"});await refresh();});}}>Save voice note</button>
 {pages&&<button disabled={busy} onClick={()=>{if(window.confirm("Confirm printed pages "+pages[1]+"–"+pages[2]+" for this edition?"))void run(async()=>{
 attempt.current ||= crypto.randomUUID();
 await request(path+"/events",{edition,id:attempt.current,first:Number(pages[1]),last:Number(pages[2]),confirmed:true,day:today()});await refresh();
 });}}>Confirm pages {pages[1]}–{pages[2]}</button>}
 </div>
 {proposal&&<div>{proposal} <button onClick={()=>setQuestion(proposal)}>Use reviewed translation</button></div>}
 <p role="status">{busy?"Working…":msg}</p>
 </section>
}

function SpeechOutput({path,edition,m}:{path:string;edition:string;m:Answer}){
 const [voice,setVoice]=useState(""),[audio,play]=useState(""),[error,fail]=useState(""),[busy,wait]=useState(false);
 const player=useRef<HTMLAudioElement>(null);
 async function speak(){
  if(!window.confirm("Send this validated answer to Sarvam for paid speech synthesis?"))return;
  wait(true);fail("");
  try{const r=await request<{wav:string}>(path+"/voice/speak",{edition,consent:true,query:m.query,lang:m.query.language+"-IN",citation:m.sources[0].id,voice:voice||null});play("data:audio/wav;base64,"+r.wav);}
  catch(e){fail((e as Error).message);}finally{wait(false);}
 }
 return <div className="flex flex-wrap items-center gap-2">
 {!audio?<><label>Voice<select value={voice} onChange={e=>setVoice(e.target.value)}><option value="">Default</option><option value="simran_en_customer">Simran · English</option><option value="shubh_enhi_ads">Shubh</option></select></label>
 <button disabled={busy} onClick={()=>void speak()}>Prepare speech</button></>:<>
 <audio ref={player} controls className="max-w-full" src={audio}/>
 <button onClick={()=>{if(player.current){player.current.currentTime=0;void player.current.play();}}}>Play again</button>
 <button onClick={()=>{if(player.current){player.current.pause();player.current.currentTime=0;}}}>Stop playback</button></>}
 {error&&<p role="alert">{error}</p>}</div>
}
