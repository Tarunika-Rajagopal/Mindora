import {useState} from "react";
import {catalog,type Book} from "./client";

type Guide = {
 genre:string; intensity:string; why:string; sequence:string[];
 strategy:string[]; motivation:string; first_step:string;
};

function ReadingGuide({plan, result}:{plan:Guide;result:Result}) {
 const exam=/exam|revision|semester|test|study/i.test(result.goal);
 return <article aria-label="Personal reading guide" className="space-y-5 rounded-xl border border-stone-200 bg-white p-5 leading-relaxed">
   {result.guide_notice&&<p role="alert">{result.guide_notice} Showing local guidance.</p>}
   <div>
    <p className="text-xs font-semibold uppercase tracking-widest text-teal-800">{result.guide_source}</p>
    <h4 className="mt-2 font-serif text-3xl">{result.selection}</h4>
    {result.goal&&<p className="mt-2"><strong>Your learning goal</strong> · {result.goal}</p>}
   </div>
   <div className="flex flex-wrap gap-3 text-sm">
    <span className="rounded-lg bg-teal-50 px-3 py-2">Suggested genre · {plan.genre}</span>
    <span className="rounded-lg bg-amber-50 px-3 py-2">Recommended reading intensity · {plan.intensity}</span>
   </div>
   <div><h5 className="mb-1 font-semibold">Why read this?</h5><p>{plan.why}</p></div>
   <div className="grid gap-5 md:grid-cols-2">
    <div><h5 className="font-semibold">Recommended learning sequence</h5>
     <ol className="mt-2 list-decimal space-y-2 pl-5 marker:text-teal-700">{plan.sequence.map(item=><li key={item}>{item}</li>)}</ol>
    </div>
    <div><h5 className="font-semibold">{exam?"Examination preparation strategy":"Reading strategy"}</h5>
     <ul className="mt-2 list-disc space-y-2 pl-5 marker:text-teal-700">{plan.strategy.map(item=><li key={item}>{item}</li>)}</ul>
    </div>
   </div>
   <div><h5 className="font-semibold">Personalized motivation</h5><p>{plan.motivation}</p></div>
   <div className="rounded-lg bg-teal-900 p-4 text-white"><h5 className="font-semibold">Your first 10 minutes</h5><p>{plan.first_step}</p></div>
   <p className="text-sm text-stone-600">Suggested reading plan. Check factual details against your book or syllabus.</p>
 </article>;
}

type Result = {
 guide?:Guide; guide_source?:string; guide_notice?:string;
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
 const [paid,charging]=useState(false);
 const [kind,selectKind]=useState("Title");
 const [goal,setGoal]=useState("");
 const [override,choose]=useState("");
 const [saved,save]=useState<Saved>();
 const [result,show]=useState<Result|null>(null);
 const [notice,say]=useState("");
 const [error,fail]=useState("");
 const path=book?"library/books/"+book.id+"/insights":"insights/start";
 async function run(action:"load"|"local"|"external"|"guide",input?:FormData){
  if(busy)return;
  const isGuide=action==="guide";
  if(isGuide&&!window.confirm("Send the selected input type, book or idea and reading goal to Sarvam for one paid AI guide? Do not include private information. Charges may apply."))return;
  charging(isGuide);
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
   }else if(book&&isGuide){
    show(null);
    show(await catalog<Result>("insights/start",{kind:"Title",value:book.title,goal,
     external:true,consent:true,request_id:crypto.randomUUID()}));
   }else if(book){
    const external=action==="external";
    const data=await catalog<{result:Result;cached:boolean}>(path,{goal,override:override||null,external,consent:external});
    show(data.result);say(data.cached?"Cached result":"Saved to this book");
   }else if(input){
    show(null);
    show(await catalog<Result>(path,{goal,kind:input.get("kind"),value:input.get("value"),
     ...(isGuide?{external:true,consent:true,request_id:crypto.randomUUID()}:{})}));
   }
  }catch(e){show(null);fail((e instanceof Error?e.message:"Guidance unavailable.")+(isGuide?" No automatic retry. Check usage before sending again.":""));}
  finally{wait(false);charging(false);}
 }
 const g=result?.genre;
 return <section className="my-4 min-w-0 [overflow-wrap:anywhere]">
  <button type="button" className="secondary" aria-expanded={open} disabled={busy}
   onClick={()=>{toggle(!open);if(!open&&book){show(null);save(undefined);void run("load");}}}>
   {book?"Why read this book?":"Start with a title or concept"}</button>
  {open&&<div className="mt-3 space-y-4 rounded-xl border border-stone-300 bg-stone-50 p-4 text-stone-900" aria-busy={busy}>
   <h3 className="font-serif text-2xl">{book?"Reading motivation":"Explore a reading idea"}</h3>
   <form onChange={()=>{if(!book){show(null);fail("");}}} onSubmit={e=>{e.preventDefault();const submit=(e.nativeEvent as SubmitEvent).submitter;void run(submit?.getAttribute("value")==="guide"?"guide":"local",new FormData(e.currentTarget));}}>
    <fieldset disabled={busy||!!book&&!saved} className="min-w-0 space-y-3">
    {!book&&<><label>Start from<select name="kind" value={kind} onChange={e=>selectKind(e.target.value)}>{["Title","Author","ISBN","Description","Concept"].map(k=><option key={k}>{k}</option>)}</select></label>
    <label>Book or idea<input name="value" required maxLength={400}/></label></>}
    <label>Reading goal (optional)<input name="goal" value={goal} maxLength={200} onChange={e=>setGoal(e.target.value)} placeholder="Learn a skill, study or unwind"/></label>
    {book&&<label>Genre policy<select className="block w-full rounded border bg-white p-2" value={override} onChange={e=>choose(e.target.value)}>
     <option value="">Use suggestion</option>{saved?.options.map(k=><option key={k}>{k}</option>)}</select></label>}
    <div className="flex flex-wrap gap-3">
     <button type="submit" className="secondary">{book?"Generate motivation":"Explore locally"}</button>
     {kind!=="ISBN"&&<button type="submit" value="guide">Generate with Sarvam · Paid</button>}
    </div>
    {!book&&<p className="text-sm text-stone-600">{kind==="ISBN"?"Use Search to find the title before requesting a guide.":"Local prompts are free. Sarvam uses your input and goal to write a tailored plan after confirmation."}</p>}
    {book&&<><p className="text-sm">The paid reading guide uses the title and goal only. Generate motivation saves your local genre policy.</p>
    <p className="text-sm">{saved?.available?"External selection requires consent.":"External selection disabled or budget unavailable. Local guidance is free."}</p>
    <button type="button" className="secondary" onClick={()=>void run("external")}>Review external option</button></>}
    </fieldset>
   </form>
   <p role="status">{busy?"Checking sources…":notice}</p>{error&&<p role="alert">{error}</p>}
   {paid&&busy&&<p role="status">Preparing your Sarvam guide…</p>}
   {result?.guide?<ReadingGuide result={result} plan={result.guide}/>:result&&g&&<div className="space-y-3">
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
