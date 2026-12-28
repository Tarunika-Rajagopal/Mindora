import {useEffect,useState} from "react";
type Info={offer:boolean;days:number;position:number;document:string|null;review:{term:string;estimate:number|null;status:string}|null;recap:{text:string;unit:number}[];notes:{kind:string;unit:number;id:string}[];plan:boolean};
export function Recovery({path,resume}:{path:string;resume:(id:string)=>void}){
 const [r,set]=useState<Info>();
 const [message,say]=useState("");
 useEffect(()=>{let live=true;fetch("/api/v1/"+path+"/recovery",{cache:"no-store"}).then(x=>{if(!x.ok)throw Error();return x.json();}).then(x=>{if(live)set(x);}).catch(()=>{if(live)say("Recovery unavailable. Your reader still works.");});return()=>{live=false;window.speechSynthesis?.cancel();};},[path]);
 if(!r?.offer)return message?<p>{message}</p>:null;
 const text="Welcome back. Saved position "+r.position+". "+(r.review?"Revisit "+r.review.term+". ":"")+r.recap.map(x=>x.text).join(" ");
 function speak(){
  const synth=window.speechSynthesis;
  const voice=synth?.getVoices().find(x=>x.localService&&x.lang.startsWith("en"));
  if(!voice){say("Local English voice unavailable. Use the text recap.");return;}
  const clip=new SpeechSynthesisUtterance(text);clip.voice=voice;
  clip.onend=()=>say("Recap finished.");clip.onerror=()=>say("Playback interrupted. Use the text recap.");
  synth.cancel();synth.speak(clip);say("Playing on this device…");
 }
 return <aside aria-label="Reading recovery" className="space-y-3 rounded-xl bg-white p-4">
 <h3>Welcome back · {r.days} days since recorded reading</h3>
 <p>Pick up at {r.document?"saved location":"printed page"} {r.position} whenever you like.</p>
 {r.review&&<p>Revisit {r.review.term} · {r.review.status} {r.review.estimate!==null&&" · estimated recall "+Math.round(r.review.estimate*100)+"%"}</p>}
 {r.recap.map((x,i)=><blockquote key={i}>{x.text} · unit {x.unit}</blockquote>)}
 {r.notes.map(n=><p key={n.id}>Notebook · {n.kind} at unit {n.unit}</p>)}
 <button onClick={speak}>Read recap locally</button> <button onClick={()=>window.speechSynthesis?.cancel()}>Stop audio</button>
 <p role="status">{message}</p>
 {r.document&&<><button onClick={()=>resume(r.document!)}>Resume saved position</button><p>After opening, use Reading checkpoint for an optional recall check or explore your personal graph.</p></>}
 <p>{r.plan?"Preview updated plan below to recalculate remaining work.":"Use Reading planner to schedule remaining work."} Pause or discontinue in Journey state to stop suggestions.</p>
 <button onClick={()=>{window.speechSynthesis?.cancel();say("");set(undefined);}}>Not now</button></aside>;
}
