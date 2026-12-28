import {Practice} from "./practice";
import {KnowledgeGraph} from "./graph";
import {useState,useEffect} from "react";

export async function api<T>(path:string,body:object):Promise<T>{
 const response=await fetch("/api/v1/"+path,{method:"POST",headers:{"Content-Type":"application/json","X-Biblion-Request":"1"},body:JSON.stringify(body),cache:"no-store",signal:AbortSignal.timeout(25000)});
 const data=await response.json();
 if(!response.ok)throw Error(data.message||"Refresh this book.");
 return data;
}
export type Context={path:string;edition:string;document:string;stamp:string;kind:string};
export function scope(c:Context){return {edition:c.edition,document:c.document,stamp:c.stamp};}
type Question={id:string;prompt:string;form:string;options:string[];difficulty:string;concept:string;genre:string;unit:number;rubric:string};
type Result={eligible:number;level:string;question?:Question;history:(Question&{response:string;method:string;feedback:string;evidence:string})[]};
export function Quiz(c:Context){
 const [state,set]=useState<Result>(),[error,fail]=useState(""),[busy,wait]=useState(false);
 const [reply,write]=useState(""),[voice,say]=useState(false),[form,choose]=useState("");
 const [basis,mode]=useState(c.kind==="pdf"?"page":"chapter"),[interval,every]=useState(c.kind==="pdf"?5:1);
 const [focus,target]=useState<string>();
 const params={focus,...scope(c),interval,basis,form:form||null};
 const {path,edition,document,stamp}=c;
 useEffect(()=>{
  let active=true;
  api<Result>(path+"/quiz",{edition,document,stamp,basis,interval,focus,form:form||null}).then(r=>{if(active)set(r);}).catch(e=>{if(active)fail(e.message);});
  return ()=>{active=false;};
 },[path,edition,document,stamp,interval,basis,form,focus]);
 function reset(){set(undefined);write("");say(false);fail("");}
 async function submit(skip=false){
  if(!state?.question||(!skip&&voice&&!window.confirm("Attach this reviewed oral response to the displayed question?")))return;
  wait(true);fail("");
  try{set(await api<Result>(path+"/quiz/answer",{...params,question:state.question.id,response:skip?"":reply,method:skip?"skip":voice?"voice":"written",confirmed:true}));write("");say(false);}
  catch(e){fail((e as Error).message);}finally{wait(false);}
 }
 const q=state?.question;
 return <><details open={focus?true:undefined} className="rounded-xl border bg-white p-4">
 <summary className="cursor-pointer font-semibold">Reading checkpoint{q?" · Quiz ready":""}</summary>
 <fieldset disabled={busy} className="space-y-3 py-3">
 <div className="flex flex-wrap gap-2"><label>Count<select aria-label="Checkpoint unit" value={basis} onChange={e=>{reset();mode(e.target.value);}}><option value={c.kind==="pdf"?"page":"chapter"}>{c.kind==="pdf"?"Pages":"Chapters"}</option><option value="session">Ended sessions</option></select></label>
 <label>Every<select aria-label="Checkpoint interval" value={interval} onChange={e=>{reset();every(Number(e.target.value));}}>{Array.from({length:32},(_,i)=><option key={i}>{i+1}</option>)}</select></label>
 <label>Format<select aria-label="Quiz format" value={form} onChange={e=>{reset();choose(e.target.value);}}><option value="">Adaptive</option><option value="choice">Multiple choice</option><option value="short">Short answer</option><option value="describe">Descriptive</option></select></label></div>
 {focus&&<button onClick={()=>target(undefined)}>Return to regular quiz</button>}
 <p>{state?.eligible??0} eligible · {state?.level} · Only confirmed units with reliable text through your saved position count.</p>
 {q?<><strong>{q.prompt}</strong><p>Source unit {q.unit} · {q.genre} · {q.rubric}</p>
 {q.options.map(v=><button key={v} className="secondary" onClick={()=>{write(v);say(false);}}>{v}</button>)}
 <label>Quiz answer<input maxLength={1000} value={reply} onChange={e=>write(e.target.value)}/></label>
 <details><summary>Optional oral answer</summary>
 <p>Use a 15-second mono WAV. Sending it for recognition needs consent and an active budget. Review the words before submitting.</p>
 <input aria-label="Oral response" type="file" accept="audio/wav" onChange={async e=>{
 const f=e.target.files?.[0];e.target.value="";if(!f||!window.confirm("Send this answer clip to Sarvam for paid recognition?"))return;
 if(f.size>1500000){fail("Clip too large.");return;}
 wait(true);try{const buf=new Uint8Array(await f.arrayBuffer());let s="";for(let i=0;i<buf.length;i+=8192)s+=String.fromCharCode(...buf.subarray(i,i+8192));
 const r=await api<{transcript:string}>(path+"/voice/listen",{edition,consent:true,lang:"mixed",audio:btoa(s)});write(r.transcript);say(true);
 }catch(e){fail((e as Error).message);}finally{wait(false);}
 }}/></details>
 <button disabled={!reply.trim()} onClick={()=>void submit()}>Submit answer</button> <button className="secondary" onClick={()=>void submit(true)}>Skip question</button></>:<p>No new question for this interval and format. Continue reading or select another format.</p>}
 {error&&<p role="alert">{error}</p>}
 {state?.history.slice().reverse().map(r=><div key={r.id} className="rounded-lg bg-stone-50 p-3"><strong>{r.feedback}</strong><p>{r.prompt}</p><p>{r.method} · {r.response}</p><blockquote>Unit {r.unit} · {r.evidence}</blockquote></div>)}
 </fieldset></details>
 <NextAction c={c}/>
 <Practice key={"practice"+state?.history.length} c={c}/>
 <KnowledgeGraph key={c.stamp+state?.history.length} c={c}/>
 <Memory key={"memory"+state?.history.length} c={c}/>
 <Learning key={state?.history.length} c={c} focus={ref=>{reset();target(ref);choose("short");every(1);}}/></>
}

type Point={term:string;status:string;correct:number;scored:number;recognition:number;recall:number;explanations:string[];uncertainty:string;review?:{unit:number;quote:string;feedback:string;ref:string};prerequisites:{term:string;status:string}[]};
type Report={story:boolean;concepts:Point[];relations:{source:string;verb:string;target:string}[];recap:{unit:number;text:string}[];timeline:{unit:number;text:string}[]};
function Learning({c,focus}:{c:Context;focus:(ref:string)=>void}){
 const [report,view]=useState<Report>(),[error,fail]=useState("");
 async function refresh(){view(undefined);try{view(await api<Report>(c.path+"/learning",scope(c)));}catch(e){fail((e as Error).message);}}
 return <details className="space-y-3 rounded-xl bg-white p-4" onToggle={e=>{if(e.currentTarget.open)void refresh();else view(undefined);}}>
 <summary className="cursor-pointer font-semibold">Understanding and gaps</summary>
 <p>Based on current answers. Reading time and pages do not establish understanding.</p>
 {error&&<p role="alert">{error}</p>}
 {report&&<><h4>{report.story?"Revealed scenes in reading order":"Read passages"}</h4>
 {(report.story?report.timeline:report.recap).map((r,i)=><blockquote key={i}>Unit {r.unit} · {r.text}</blockquote>)}
 {report.relations.map((r,i)=><p key={i}>{r.source} → {r.verb} → {r.target}</p>)}
 {report.concepts.map(x=><div className="space-y-1 rounded-lg bg-stone-50 p-3" key={x.term}>
 <strong>{x.term} · {x.status}</strong>
 <p>{x.correct} of {x.scored} scored correct · {x.uncertainty}</p>
 <p>Recognition {x.recognition} · Recall {x.recall} · Unreviewed explanations {x.explanations.length}</p>
 {x.prerequisites.map(p=><p key={p.term}>Prerequisite {p.term} · {p.status}</p>)}
 {x.review&&<><p>{x.review.feedback}</p><blockquote>Unit {x.review.unit} · {x.review.quote}</blockquote><button onClick={()=>focus(x.review!.ref)}>Reassess {x.term}</button></>}
 </div>)}</>}
 </details>
}

type Recall={term:string;reviews:number;due:string|null;last:string|null;revision:number;estimate:number|null;status:string;source:{unit:number;text:string}};
type Queue={cards:Recall[];minutes:number;queue:string[]};
function NextAction({c}:{c:Context}){
 const [notice,say]=useState(""),[busy,wait]=useState(false);
 const [pending,retry]=useState<{id:string;action:string}>();
 async function send(action:string){
  const intent=pending??{id:crypto.randomUUID(),action};
  wait(true);retry(intent);
  try{
   const result=await api<{reason:string;replay?:boolean}>(c.path+"/workflow",{...scope(c),...intent});
   say((result.replay?"Previously recorded · ":"")+result.reason);retry(undefined);
  }catch{say("Action unavailable. Check reading progress or retry the same request.");}finally{wait(false);}
 }
 return <div className="space-y-2"><button disabled={busy} onClick={()=>void send("recommend")}>{pending?"Retry next action":"Suggest next action"}</button>
 {pending?<button onClick={()=>retry(undefined)} disabled={busy}>Dismiss request</button>:<button disabled={busy} className="secondary" onClick={()=>void send("graph")}>Update knowledge graph</button>}
 <p role="status">{busy?"Checking evidence…":notice}</p></div>;
}
function Memory({c}:{c:Context}){
 const [minutes,time]=useState(6),[state,set]=useState<Queue>(),[error,fail]=useState(""),[busy,wait]=useState(false);
 async function load(card?:Recall,rating?:number){
  wait(true);fail("");
  try{
   const action=card?{id:crypto.randomUUID(),term:card.term,revision:card.revision,...(rating?{rating}:{undo:card.last})}:{};
   set(await api<Queue>(c.path+"/memory"+(card?"/rate":""),{...scope(c),minutes,...action}));
  }catch(e){set(undefined);fail((e as Error).message);}finally{wait(false);}
 }
 return <details className="space-y-3 rounded-xl bg-white p-4">
 <summary className="cursor-pointer font-semibold">Recall practice</summary>
 <p>Recall the idea before revealing the source. Rate your own effort. Estimates are uncertain and separate from quiz scores.</p>
 <fieldset disabled={busy}><label>Review minutes<input type="number" min={0} max={120} value={minutes} onChange={e=>{time(Number(e.target.value));set(undefined);}}/></label>
 <button onClick={()=>void load()}>Plan review</button>
 {error&&<p role="alert">{error}</p>}
 {state&&<><p>{state.minutes} min available · {state.queue.length} suggested at two minutes each</p>
 {[...state.cards].sort((a,b)=>Number(state.queue.includes(b.term))-Number(state.queue.includes(a.term))).map(r=><div className="my-3 space-y-2 border-t pt-3" key={r.term+r.revision}>
 <strong>{r.term} · {state.queue.includes(r.term)?"Suggested":"Other"}</strong><p>{r.status} · {r.reviews} reviews</p>
 <p>{r.due?"Estimated recall "+Math.round((r.estimate??0)*100)+"% · Due "+new Date(r.due).toLocaleString():"Recall unknown"}</p>
 <details><summary>Reveal {r.term}</summary><blockquote>Unit {r.source.unit} · {r.source.text}</blockquote>
 <div className="flex flex-wrap gap-2">{["Again","Hard","Good","Easy"].map((label,i)=><button key={label} onClick={()=>void load(r,i+1)}>{label}</button>)}</div></details>
 {r.last&&<button className="secondary" onClick={()=>void load(r)}>Undo latest rating</button>}
 </div>)}</>}
 </fieldset></details>
}
