import {useState} from "react";
import {api} from "./quiz";
import type {Book} from "./client";
import {Reading} from "./reading";

type Progress={unique:number;total:number|null};
type RecordRow={id:string;title:string;state:string;message:string;days:number;seconds:number;physical:Progress;documents:{name:string;coverage:Progress;unavailable?:boolean}[];planned:{day:string}[];completed:number;sessions:{state:string}[];notes:Record<string,number>;quiz:{correct:boolean|null;at:string}[];practice:{application:string;recall:boolean;at:string}[];concepts:{term:string;status:string;due:string|null;estimate:number|null;ready:boolean}[]};
type Report={asOf:string;books:RecordRow[]};
function Bar({label,p}:{label:string;p:Progress}){
 return <div className="my-3"><p>{label} · {p.unique} / {p.total??"unknown"}</p>{p.total&&<progress aria-label={label} className="w-full accent-teal-700" max={p.total} value={p.unique}/>}</div>;
}
export function Dashboard({books}:{books:Book[]}){
 const [report,set]=useState<Report>(),[error,fail]=useState(""),[busy,wait]=useState(false);
 async function refresh(){
  wait(true);fail("");set(undefined);
  try{set(await api<Report>("dashboard",{books:books.map(b=>b.id)}));}catch(e){fail((e as Error).message);}finally{wait(false);}
 }
 function download(){
  const link=document.createElement("a");link.href=URL.createObjectURL(new Blob([JSON.stringify(report,null,2)],{type:"application/json"}));link.download="biblion-reading.json";link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000);
 }
 return <details className="my-5 rounded-2xl border border-stone-300 bg-white p-4" onToggle={e=>{if(e.currentTarget.open&&!busy)void refresh();}}>
 <summary className="cursor-pointer font-serif text-2xl">Reading dashboard</summary>
 <p className="my-3">Current library page · Reading time comes from confirmed claims. Timers and overlapping print and file units are kept separate.</p>
 <button disabled={busy} onClick={refresh}>{busy?"Updating…":error?"Retry dashboard":"Refresh dashboard"}</button>
 {error&&<p role="alert">{error}</p>}
 {report&&<><button className="secondary" onClick={download}>Export this page as JSON</button>
 <p className="my-4">{new Date(report.asOf).toLocaleString()} · {report.books.length} books · {report.books.reduce((n,b)=>n+b.seconds,0)} seconds recorded</p>
 {!report.books.length&&<p>Add a book to start tracking your reading.</p>}
 {report.books.map(b=><section key={b.id} className="my-4 min-w-0 rounded-xl bg-[#f4f5ef] p-4 [overflow-wrap:anywhere]">
 <div className="flex flex-wrap items-baseline justify-between"><h2 className="font-serif text-2xl">{b.title}</h2><strong>{b.state}</strong></div>
 <p>{b.message}</p>
 <div className="my-4 grid grid-cols-2 gap-3 sm:grid-cols-4">{[[b.days,"Reading days"],[b.seconds,"Seconds recorded"],[b.planned.length,"Planned sessions"],[b.completed,"Sessions ended"]].map(([n,label])=><div key={label} className="rounded-lg bg-white p-3"><strong className="block text-xl">{n}</strong>{label}</div>)}</div>
 <Bar label="Print" p={b.physical}/>{b.documents.map((d,i)=><div key={i}><Bar label={d.name} p={d.coverage}/>{d.unavailable&&<p>Reopen this document to check evidence.</p>}</div>)}
 <p>{b.sessions.filter(s=>s.state==="active").length} live sessions · {b.notes.note??0} notes · {b.notes.highlight??0} highlights</p>
 <details><summary>Assessment history · {b.quiz.length} quizzes · {b.practice.length} explanations</summary>
 {b.quiz.map((q,i)=><p key={i}>{new Date(q.at).toLocaleDateString()} · {q.correct===null?"Unscored":q.correct?"Correct":"Missed"}</p>)}
 {b.practice.map((p,i)=><p key={i}>{new Date(p.at).toLocaleDateString()} · recall {p.recall?"matched":"missed"} · {p.application}</p>)}</details>
 <details><summary>Learning and revision · {b.concepts.filter(c=>c.ready).length} due</summary>
 {!b.concepts.length&&<p>No current concept evidence.</p>}
 {b.concepts.map((c,i)=><p key={i}>{c.term} · {c.status} · {c.estimate===null?"No recall estimate":"Estimated recall "+Math.round(c.estimate*100)+"%"} {c.due&&" · Review "+new Date(c.due).toLocaleString()}</p>)}</details>
 <p className="my-3">Open a file for its checkpoint, review queue and personal knowledge graph.</p>
 <Reading book={books.find(x=>x.id===b.id)!}/>
 </section>)}</>}
 </details>;
}
