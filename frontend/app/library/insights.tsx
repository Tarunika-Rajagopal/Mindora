import {useState} from "react";
import {catalog,type Book} from "./client";

type Result = {
 title:string; selection?:string; mode:string; goal:string; chosen:string; origin?:string;
 state:string; practice:string; encouragement:string; benefit:string; line:string;
 limits:string[]; policy:Record<string,string>;
 genre:{suggestion:string;secondary:string[];topics:string[];support:string;references:Record<string,string[]>;topic_sources:Record<string,string[]>};
 sources:{id:string;source:string;reference:string;status:string}[];
 ai?:{genre:string;source:string}
};
type Saved={options:string[];settings:{goal?:string;override?:string};available:boolean;stale:boolean;result:Result|null};

export function Insights({book}:{book?:Book}) {
 const [open,toggle]=useState(false);
 const [busy,wait]=useState(false);
 const [goal,setGoal]=useState("");
 const [override,choose]=useState("");
 const [saved,save]=useState<Saved>();
 const [result,show]=useState<Result|null>(null);
 const [notice,say]=useState("");
 const [error,fail]=useState("");
 const path=book?"library/books/"+book.id+"/insights":"insights/start";
 async function run(action:"load"|"local"|"external",input?:FormData){
  fail("");say("");
  if(action==="external"&&!window.confirm("Allow one potentially paid Sarvam request using only genre labels and source codes? Account retention is unverified. No book text or goals are sent.")){
   say("Cancelled. No external request sent.");return;
  }
  wait(true);
  try{
   if(action==="load"){
    const data=await catalog<Saved>(path);
    save(data);show(data.result);setGoal(data.settings.goal??"");choose(data.settings.override??"");
    say(data.stale?"Sources changed. Generate fresh guidance.":data.result?"Saved result":"");
   }else if(book){
    const external=action==="external";
    const data=await catalog<{result:Result;cached:boolean}>(path,{goal,override:override||null,external,consent:external});
    show(data.result);say(data.cached?"Cached result":"Saved to this book");
   }else if(input){
    show(await catalog<Result>(path,{goal,kind:input.get("kind"),value:input.get("value")}));
   }
  }catch(e){show(null);fail(e instanceof Error?e.message:"Guidance unavailable.");}
  finally{wait(false);}
 }
 const g=result?.genre;
 return <section className="my-4 min-w-0 [overflow-wrap:anywhere]">
  <button type="button" className="secondary" aria-expanded={open} disabled={busy}
   onClick={()=>{toggle(!open);if(!open&&book){show(null);save(undefined);void run("load");}}}>
   {book?"Why read this book?":"Start with a title or concept"}</button>
  {open&&<div className="mt-3 space-y-4 rounded-xl border border-stone-300 bg-stone-50 p-4 text-stone-900" aria-busy={busy}>
   <h3 className="font-serif text-2xl">{book?"Reading motivation":"Explore a reading idea"}</h3>
   <form onSubmit={e=>{e.preventDefault();void run("local",new FormData(e.currentTarget));}}>
    <fieldset disabled={busy||!!book&&!saved} className="min-w-0 space-y-3">
    {!book&&<><label>Start from<select name="kind">{["Title","Author","ISBN","Description","Concept"].map(k=><option key={k}>{k}</option>)}</select></label>
    <label>Book or idea<input name="value" required maxLength={400}/></label></>}
    <label>Reading goal (optional)<input name="goal" value={goal} maxLength={200} onChange={e=>setGoal(e.target.value)} placeholder="Learn a skill, study or unwind"/></label>
    {book&&<label>Genre policy<select className="block w-full rounded border bg-white p-2" value={override} onChange={e=>choose(e.target.value)}>
     <option value="">Use suggestion</option>{saved?.options.map(k=><option key={k}>{k}</option>)}</select></label>}
    <button type="submit">{book?"Generate motivation":"Explore locally"}</button>
    {book&&<><p className="text-sm">{saved?.available?"External selection requires consent.":"External selection disabled or budget unavailable. Local guidance is free."}</p>
    <button type="button" className="secondary" onClick={()=>void run("external")}>Review external option</button></>}
    </fieldset>
   </form>
   <p role="status">{busy?"Checking sources…":notice}</p>{error&&<p role="alert">{error}</p>}
   {result&&g&&<div className="space-y-3">
    <p className="text-sm font-semibold">{result.mode} · {result.state}</p>
    <h4 className="font-serif text-xl">{result.selection||result.title}</h4>
    <p>{result.encouragement}</p>
    <p><strong>Potential benefit</strong> · {result.benefit}</p>
    {result.goal&&<p>Your goal · {result.goal}</p>}
    <p>{result.practice}</p>
    <blockquote className="border-l-2 border-teal-700 pl-3 italic">{result.line}<footer>Original BIBLION encouragement</footer></blockquote>
    <h4 className="font-semibold">Suggested genre · {g.suggestion}</h4>
    <p>Evidence support · {g.support}</p>
    {g.secondary.length>0&&<p>Secondary · {g.secondary.join(", ")}</p>}
    {g.topics.map(t=><p key={t}>Topic · {t} ({g.topic_sources[t].join(", ")})</p>)}
    {Object.entries(g.references).map(([k,v])=><p key={k}>{k} label found in {v.join(", ")}</p>)}
    {result.ai&&<p>Model choice · {result.ai.genre} ({result.ai.source})</p>}
    <h4 className="font-semibold">Active policy · {result.chosen}</h4>
    {Object.entries(result.policy).map(([k,v])=><p key={k}><span className="capitalize">{k}</span> · {v}</p>)}
    {result.limits.map(x=><p key={x} className="text-sm text-stone-700">{x}</p>)}
    <details><summary>Supporting sources ({result.sources.length})</summary>
    {result.origin&&<p>Library record · {result.origin}</p>}
    {result.sources.map(s=><p key={s.id}>{s.id} · {s.source} · {s.status} · {s.reference}</p>)}</details>
   </div>}
  </div>}
 </section>
}
