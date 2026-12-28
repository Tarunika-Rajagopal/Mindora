import {useState} from "react";
import type {Book} from "./client";

type Goal={book:string;state:string;unit:string;document:string|null;total:number|null;offset:number;priority:number;support:boolean;pace:number|null;days:number|null;deadline:string|null;begin:string|null;observed_units?:number|null;observed_minutes?:number|null};
type Inputs={start:string;timezone:string;week:number[]|null;exceptions:Record<string,number>;books:Goal[];previous:string|null;reason:string;baseline:boolean};
type Sources={genre:string;rate:number;files:{id:string;name:string;kind:string;count:number}[]};
type Output={status:string;issues:string[];alternatives:string[];capacity:Record<string,number>;validated:boolean;
 jobs:(Goal&{total:number;title:string;first:string;last:string;genre:string;basis:string;source:string;notes:string[];pace_source:string})[];
 summaries:{units:number;eligible:number;daily_read:number|null;daily_total:number|null;reading:number;assessment:number;revision:number}[];
 slots:{book:string;day:string;low:number;high:number;reading:number;assessment:number;revision:number}[]};
type Snapshot={sequence:number;id:string;created:string;inputs:Inputs;result:Output};
export type Preview={signature:string|null;expires:number;result:Output};
async function api<T>(suffix="",data?:object):Promise<T>{
 const res=await fetch("/api/v1/plans"+suffix,{method:data?"POST":"GET",credentials:"same-origin",cache:"no-store",headers:{"Content-Type":"application/json","X-Biblion-Request":"1"},body:data?JSON.stringify(data):undefined,signal:AbortSignal.timeout(18000)}).catch(()=>null);
 if(!res)throw Error("Planner unavailable. Check your connection and reopen.");
 if(res.status===401)window.location.replace("/login");
 const out=await res.json().catch(()=>null);
 if(!res.ok||!out)throw Error(out?.message||"Unable to load the planner.");
 return out;
}
const minutes=(s:number)=>Math.ceil(s/60);
const time=(s:number)=>Math.floor(s/60)+"m "+s%60+"s";
const days=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"];
const selectStyle="block max-w-full w-full rounded-lg bg-white border border-stone-300 p-2";
export function Schedule({result:r}:{result:Output}){
 const dates=new Map<string,typeof r.slots>();
 for(const row of r.slots){const group=dates.get(row.day)??[];group.push(row);dates.set(row.day,group);}
 return <div className="space-y-3">
 <h3 className="font-serif text-2xl capitalize">{r.status} {r.validated?"· checked":""}</h3>
 {r.validated&&<p>Earlier deadlines come first, then higher priority. Whole units share one budget. Small conflicts may require reordering. Support time is reserved per unit.</p>}
 {r.issues.map((x,i)=><p key={i} className="text-amber-900">{x}</p>)}
 {r.alternatives.length>0&&<aside className="rounded-lg bg-amber-50 p-3"><strong>Options to review</strong>{r.alternatives.map((x,i)=><p key={i}>{x}</p>)}<p>Edit your inputs and preview again. Priority cannot add time.</p></aside>}
 {r.jobs.map((j,i)=>{const s=r.summaries[i];const last=r.slots.filter(x=>x.book===j.book).at(-1);return <div className="rounded-lg bg-white p-3" key={j.book}>
 <strong>{j.title} · {j.state}</strong>
 <p>{j.genre} · {j.basis} · Priority {j.priority}</p>
 <p>{j.pace} {j.unit} units/hour · {j.pace_source}</p>
 {s&&<><p>{s.units} units · {s.eligible} eligible days · {s.daily_read??"—"} min reading/day on average ({s.daily_total??"—"} with support, rounded up)</p>
 <p>Reading {time(s.reading)} · Assessment {time(s.assessment)} · Revision {time(s.revision)}</p>
 <p>Window {j.first} – {j.last} · Estimated finish {last?.day??"—"}</p></>}
 <details><summary>Workload source</summary>{j.source}{j.notes.map(n=><p key={n}>{n}</p>)}</details></div>})}
 {[...dates].map(([date,rows])=><div key={date} className="border-t border-stone-300 pt-2">
 <strong>{date} · {minutes(rows.reduce((n,x)=>n+x.reading+x.assessment+x.revision,0))} / {r.capacity[date]/60} min</strong>
 <p>{time(r.capacity[date]-rows.reduce((n,x)=>n+x.reading+x.assessment+x.revision,0))} remaining · totals rounded up</p>
 {rows.map(x=><p key={x.book}>{r.jobs.find(j=>j.book===x.book)?.title} · {x.low}–{x.high} · {time(x.reading)} reading + {time(x.assessment+x.revision)} support</p>)}</div>)}
 </div>;
}
function fresh():Inputs{
 const now=new Date();
 return {start:[now.getFullYear(),String(now.getMonth()+1).padStart(2,"0"),String(now.getDate()).padStart(2,"0")].join("-"),timezone:Intl.DateTimeFormat().resolvedOptions().timeZone,week:days.map(()=>30),exceptions:{},books:[],previous:null,reason:"Initial plan",baseline:false};
}
export function Planner({books}:{books:Book[]}){
 const [open,toggle]=useState(false),[busy,wait]=useState(false),[error,fail]=useState("");
 const [draft,set]=useState<Inputs|null>(null),[versions,save]=useState<Snapshot[]>([]);
 const [sources,store]=useState<Record<string,Sources>>({}),[preview,show]=useState<Preview|null>(null);
 const [exception,when]=useState("");
 const active=versions[0];
 function edit(patch:Partial<Inputs>){if(draft)set({...draft,...patch});show(null);fail("");}
 async function run(action:()=>Promise<void>){wait(true);fail("");try{await action();}catch(e){fail((e as Error).message);}finally{wait(false);}}
 async function load(){
  const all=await api<Snapshot[]>();save(all);show(null);
  const current=all[0], next=fresh();
  if(current){
   const data=current.inputs;
   const refs:Record<string,Sources>={};
   for(const b of data.books)refs[b.book]=await api<Sources>("/sources/"+b.book);
   store(refs);
   const start=data.start<next.start?next.start:data.start;
   set({...data,start,books:data.books.map(g=>({...g,begin:g.begin&&g.begin<start?start:g.begin})),exceptions:Object.fromEntries(Object.entries(data.exceptions).filter(([d])=>d>=start)),previous:current.id,baseline:false,reason:"Revised availability or commitments"});
  }else set(next);
 }
 async function add(id:string){
  if(!id||!draft)return;
  const src=await api<Sources>("/sources/"+id);
  store({...sources,[id]:src});
  edit({books:[...draft.books,{book:id,unit:"page",state:"active",total:books.find(b=>b.id===id)?.pages??null,document:null,days:7,deadline:null,begin:null,pace:null,offset:0,support:true,priority:2}]});
 }
 return <section className="my-4 min-w-0 [overflow-wrap:anywhere]">
 <button disabled={busy} aria-expanded={open} onClick={()=>{toggle(!open);set(null);if(!open)void run(load);}}>Reading planner</button>
 {open&&<div className="mt-3 space-y-4 rounded-xl border border-stone-300 bg-stone-50 p-3">
 <h2 className="font-serif text-3xl">Your reading week</h2>
 <p>One daily budget for all books. Plans never count as completed reading.</p>
 {active&&<details><summary>Confirmed plan · version {active.sequence}</summary><Schedule result={active.result}/></details>}
 {versions.length>1&&<details><summary>Version history</summary>{versions.slice(1).map(v=><details key={v.id}><summary>Historical plan {v.sequence} · {v.inputs.reason}</summary><Schedule result={v.result}/></details>)}
 {(versions.at(-1)?.sequence??0)>1&&<button disabled={busy} onClick={()=>void run(async()=>save([...versions,...await api<Snapshot[]>("/older/"+versions.at(-1)?.sequence)]))}>Older versions</button>}</details>}
 {draft&&<form onSubmit={e=>{e.preventDefault();void run(async()=>{show(null);show(await api<Preview>("/preview",draft));});}}>
 <fieldset disabled={busy} className="min-w-0 space-y-4">
 <div className="grid gap-3 sm:grid-cols-2">
 <label>Start date<input required type="date" value={draft.start} onChange={e=>edit({start:e.target.value})}/></label>
 <label>Timezone<input required readOnly={!!active} value={draft.timezone} onChange={e=>edit({timezone:e.target.value})}/></label></div>
 <label className="flex items-center gap-2"><input className="!w-auto" type="checkbox" checked={!draft.week} onChange={e=>edit({week:e.target.checked?null:days.map(()=>30)})}/>Suggest daily minutes from my deadlines</label>
 {draft.week&&<><label>Set all days (minutes)<input type="number" min={0} max={1440} value={new Set(draft.week).size===1?draft.week[0]:""} onChange={e=>edit({week:days.map(()=>Number(e.target.value))})}/></label>
 <p>Shared minutes by weekday · 0 means unavailable</p>
 <div className="grid grid-cols-3 gap-2 md:grid-cols-7">{days.map((day,i)=><label key={day}>{day}<input type="number" min={0} max={1440} value={draft.week![i]} onChange={e=>edit({week:draft.week!.map((v,k)=>k===i?Number(e.target.value):v)})}/></label>)}</div></>}
 <label>Skip a date<input type="date" value={exception} onChange={e=>when(e.target.value)}/></label>
 <button className="secondary" type="button" disabled={!exception} onClick={()=>{edit({exceptions:{...draft.exceptions,[exception]:0}});when("");}}>Exclude date</button>
 {Object.keys(draft.exceptions).map(x=><button className="secondary" type="button" key={x} onClick={()=>{const rest={...draft.exceptions};delete rest[x];edit({exceptions:rest});}}>Restore {x}</button>)}
 <label>Add saved book<select className={selectStyle} disabled={draft.books.length>=8} value="" onChange={e=>void run(()=>add(e.target.value))}><option value="">Choose a book</option>{books.filter(b=>!draft.books.some(g=>g.book===b.id)).map(b=><option key={b.id} value={b.id}>{b.title} {b.edition}</option>)}</select></label>
 {draft.books.map((g,i)=>{
 const src=sources[g.book],book=books.find(b=>b.id===g.book);
 const update=(patch:Partial<Goal>)=>edit({books:draft.books.map((b,k)=>k===i?{...g,...patch}:b)});
 return <fieldset key={g.book} className="min-w-0 rounded-lg bg-white p-3">
 <h3 className="font-serif text-xl">{book?.title} · {book?.edition}</h3>
 <p>{src.genre} · {src.rate} pages/hour provisional. Verify the edition and count ({book?.origin}). Change genre in book guidance and reopen.</p>
 <div className="mt-3 grid gap-3 sm:grid-cols-2">
 <label>Source<select className={selectStyle} value={g.document??""} onChange={e=>{const f=src.files.find(x=>x.id===e.target.value);update({document:f?.id??null,unit:f?.kind??"page",total:f?.count??book?.pages??null,offset:0,pace:null,observed_minutes:null,observed_units:null});}}><option value="">Physical pages</option>{src.files.map(f=><option key={f.id} value={f.id}>{f.kind} · {f.name} ({f.count})</option>)}</select></label>
 <label>Journey state<select className={selectStyle} value={g.state} onChange={e=>update({state:e.target.value})}>{["active","paused","completed","discontinued"].map(x=><option key={x}>{x}</option>)}</select></label>
 <label>{g.unit==="page"?"Total pages":g.unit==="pdf"?"Last PDF file page":"Last EPUB section"}<input type="number" min={1} value={g.total??""} onChange={e=>update({total:Number(e.target.value)||null})}/></label>
 <label>Confirmed units before start<input type="number" min={0} value={g.offset} onChange={e=>update({offset:Number(e.target.value)})}/></label>
 <label>Start this book (optional)<input type="date" value={g.begin??""} onChange={e=>update({begin:e.target.value||null})}/></label>
 <label>Target days<input type="number" min={1} max={366} value={g.days??""} onChange={e=>update({days:Number(e.target.value)||null,deadline:null})}/></label>
 <label>Or deadline<input type="date" value={g.deadline??""} onChange={e=>update({deadline:e.target.value||null,days:null})}/></label>
 <label>Units per hour<input type="number" min={1} max={240} value={g.pace??""} placeholder={g.unit==="epub"?"Enter section pace":"Use estimate"} onChange={e=>update({pace:Number(e.target.value)||null})}/></label>
 <label>Priority<select className={selectStyle} value={g.priority} onChange={e=>update({priority:Number(e.target.value)})}><option value="3">High</option><option value="2">Normal</option><option value="1">Low</option></select></label>
 <label><input className="!w-auto" type="checkbox" checked={g.support} onChange={e=>update({support:e.target.checked})}/> Include assessment and revision</label></div>
 <details><summary>Optional reader-reported pace sample</summary>Use this edition and same unit. Explicit pace takes precedence.
 <label>Observed units<input type="number" min={1} value={g.observed_units??""} onChange={e=>update({observed_units:Number(e.target.value)||null})}/></label>
 <label>Observed minutes<input type="number" min={1} value={g.observed_minutes??""} onChange={e=>update({observed_minutes:Number(e.target.value)||null})}/></label></details>
 {!active?.inputs.books.some(x=>x.book===g.book&&["active","paused"].includes(x.state))&&<button type="button" className="secondary" onClick={()=>edit({books:draft.books.filter(x=>x!==g)})}>Remove selection</button>}
 </fieldset>;})}
 <p>Dates are inclusive. Clear both targets for an estimate within 366 days. For a missed day, set a new start and confirm the actual position.</p>
 {active&&<><label>Revision reason<input required value={draft.reason} onChange={e=>edit({reason:e.target.value})}/></label>
 <label><input required className="!w-auto" type="checkbox" checked={draft.baseline} onChange={e=>edit({baseline:e.target.checked})}/> I confirm the current positions and remaining daily availability.</label></>}
 <button disabled={!draft.books.length}>{active?"Preview revision":"Preview plan"}</button>
 </fieldset></form>}
 <p role="status">{busy?"Checking your plan…":""}</p>
 {error&&<p role="alert">{error}</p>}
 {preview&&draft&&<div className="space-y-3">
 <h3 className="font-serif text-xl">Proposed schedule</h3>
 {active&&<details><summary>Compare inputs and effects</summary>{preview.result.jobs.map(j=>{const prior=active.result.jobs.find(x=>x.book===j.book);return <p key={j.book}>{j.title} · {prior?prior.total-prior.offset+" units at "+prior.pace+"/h through "+prior.last:"New"} → {j.state}, {j.total-j.offset} units at {j.pace}/h through {j.last}</p>})}<p>Weekly minutes · {active.inputs.week?.join(", ")} → {draft.week?.join(", ")}</p></details>}
 <Schedule result={preview.result}/>
 {preview.signature&&<button disabled={busy} onClick={()=>void run(async()=>{await api("/confirm",{inputs:draft,signature:preview.signature,expires:preview.expires});await load();})}>Confirm plan</button>}
 <button disabled={busy} className="secondary" onClick={()=>show(null)}>Cancel preview</button>
 </div>}
 </div>}
 </section>
}
