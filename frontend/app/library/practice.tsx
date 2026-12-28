import {useState,useEffect} from "react";
import {api,scope,type Context} from "./quiz";
type Result={term:string;response:string;method:string;final:boolean;recall:boolean;application:string;feedback:string;follow:string;selection:string;source:{text:string;unit:number};at:string};
type Report={coverage:{unique:number;total:number;remaining:number};genre:string;history:Result[];gaps:string[];task:null|{ref:string;prompt:string;level:string;unit:number;exercise:string;estimate:number|null;status:string}};
export function Practice({c}:{c:Context}){
 const [goal,setGoal]=useState("Daily life"),[final,setFinal]=useState(false);
 const [data,set]=useState<Report>(),[busy,wait]=useState(false),[error,fail]=useState("");
 const [audio,clip]=useState(""),[token,reset]=useState("");
 useEffect(()=>()=>{if(audio)URL.revokeObjectURL(audio);},[audio]);
 async function run(form?:FormData,end=final,choice=goal){
  wait(true);fail("");
  try{
   const body={...scope(c),goal:choice,final:end};
   if(form)await api(c.path+"/practice/answer",{...body,id:token,ref:data?.task?.ref,method:audio?"oral":"written",response:form.get("explain"),recall:form.get("recall"),confirmed:true});
   set(await api<Report>(c.path+"/practice",body));reset(crypto.randomUUID());clip("");setFinal(end);setGoal(choice);
  }catch(e){fail((e as Error).message);}finally{wait(false);}
 }
 const t=data?.task;
 return <details onToggle={e=>{if(e.currentTarget.open&&!data&&!busy)void run();}}>
 <summary>Practice and teach-back</summary>
 <fieldset disabled={busy} className="space-y-3">
 {busy&&<p role="status">Checking reading evidence…</p>}
 {error&&<p role="alert">{error} <button onClick={()=>void run()}>Reload practice</button></p>}
 {data&&<>
 <h3>{data.coverage.unique} of {data.coverage.total} units confirmed · {data.genre}</h3>
 <p>{data.coverage.remaining===0?"Reading complete. Teach-back is optional.":"Final review unlocks after confirmed completion."} {data.gaps.length?"Review quiz gaps in "+data.gaps.join(", "):"No recorded quiz gaps in this sample."}</p>
 {data.coverage.remaining===0&&<button onClick={()=>void run(undefined,!final)}>{final?"Leave final review":"Start optional final review"}</button>}
 <label>Practice goal<select value={goal} onChange={e=>void run(undefined,final,e.target.value)}>{["Daily life","Programming","Reflection"].map(x=><option key={x}>{x}</option>)}</select></label>
 {data.history.map((h,i)=><details key={h.at} open={i===0}><summary>{h.final?"Final":"Practice"} · {h.term} · {h.method} · {new Date(h.at).toLocaleString()}</summary>
 <p>{h.response}</p><p>Recall {h.recall?"matched":"missed"} · Application {h.application}</p>
 <blockquote>{h.source.text} · unit {h.source.unit}</blockquote>
 <p>{h.feedback} {h.recall&&h.application==="supported structure"?"Try a new example.":"Revisit this unit and try again."}</p>
 <p>Follow-up · {h.follow} ({h.selection})</p></details>)}
 {t?<form key={token} className="space-y-3" onSubmit={e=>{e.preventDefault();void run(new FormData(e.currentTarget));}}>
 <p>Unit {t.unit} · {t.level} · quiz evidence {t.status} · estimated recall {t.estimate===null?"unavailable":Math.round(t.estimate*100)+"%"}</p>
 <p>{t.prompt}</p><label>Missing word<input name="recall" maxLength={100} required/></label>
 <p>{t.exercise}</p>
 <label>Optional spoken explanation (local playback)<input type="file" accept="audio/*" onChange={e=>{const f=e.target.files?.[0];clip(f&&f.type.startsWith("audio/")&&f.size<10000000?URL.createObjectURL(f):"");}}/></label>
 {audio&&<><audio controls src={audio}/><p>Listen and enter your own transcript. Audio stays on this device.</p></>}
 <label>{audio?"Confirmed transcript":"Explain your choice"}<textarea name="explain" maxLength={1500} required/></label>
 <p>Exact missing word for recall. English keyword checks look for the concept, an action and a reason. This heuristic cannot verify correctness or code execution.</p>
 <button>Confirm and assess</button></form>:<p>No supported text for practice yet.</p>}
 </>}</fieldset></details>;
}
