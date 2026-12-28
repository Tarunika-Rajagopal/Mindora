import {useState} from "react";
import {ReactFlow,Controls,Background,MarkerType} from "@xyflow/react";
import "@xyflow/react/dist/style.css";
import {api,scope,type Context} from "./quiz";

type Source={text:string;unit:number;location:string;version:number;book:string;block:number};
type Item={id:string;term:string;kind:string;title:string;book:string;source:Source;status:string;ready:boolean;due:string|null;notes:{id:string;kind:string}[];quiz:string[];requires:string[];memory:string|null};
type Edge={id:string;label:string;source:string;target:string;evidence:Source[]};
type Data={nodes:Item[];edges:Edge[]};

export function KnowledgeGraph({c}:{c:Context}){
 const [data,set]=useState<Data>({nodes:[],edges:[]});
 const [message,say]=useState("");
 const [search,query]=useState("");
 const [id,select]=useState("");
 const [book,filter]=useState("");
 const [type,relation]=useState("");
 async function refresh(){
  set({nodes:[],edges:[]});say("Checking sources…");filter("");relation("");query("");select("");
  try{const result=await api<Data>(c.path+"/graph",scope(c));set(result);say(result.nodes.length?"":"Confirm reading to find concepts.");}catch(e){say((e as Error).message);}
 }
 const books=new Map(data.nodes.map(n=>[n.book,n.title]));
 const byId=new Map(data.nodes.map(n=>[n.id,n]));
 const matches=data.nodes.filter(n=>(!book||n.book===book)&&n.term.toLowerCase().includes(search.trim().toLowerCase()));
 const focus=matches.find(n=>n.id===id)??matches[0];
 const links=data.edges.filter(e=>(!type||type===e.label)&&(e.source===focus?.id||e.target===focus?.id)&&(!book||[e.source,e.target].every(i=>byId.get(i)?.book===book)));
 const other=(e:Edge)=>byId.get(e.source===focus?.id?e.target:e.source)!;
 const shown=[...new Set([...(focus?[focus]:[]),...links.map(other)])].slice(0,16);
 const visible=links.filter(e=>shown.includes(other(e)));
 function visit(key:string){query("");select(key);}
 const cite=(s:Source)=><blockquote>{s.text}<footer>{books.get(s.book)} · {s.location||s.unit} · block {s.block+1} · v{s.version}</footer></blockquote>;
 return <details onToggle={e=>{if(e.currentTarget.open)void refresh();}}>
 <summary>Personal knowledge graph</summary>
 <p>Explore confirmed passages. Open this graph in another book to compare terms. Shared wording can have different meanings.</p>
 <button type="button" onClick={refresh} disabled={message==="Checking sources…"}>Refresh graph</button>
 <p role="status">{message}</p>
 <label>Find concept<input value={search} onChange={e=>query(e.target.value)}/></label>
 <label>Graph book<select value={book} onChange={e=>filter(e.target.value)}><option value="">All books</option>{[...books].map(([k,v])=><option key={k} value={k}>{v}</option>)}</select></label>
 <label>Connection<select value={type} onChange={e=>relation(e.target.value)}><option value="">All types</option>{[...new Set(data.edges.map(e=>e.label))].map(v=><option key={v}>{v}</option>)}</select></label>
 <label>Explore concept<select value={focus?.id??""} onChange={e=>select(e.target.value)}>{matches.map(n=><option key={n.id} value={n.id}>{n.term} · {n.title} · {n.kind}</option>)}</select></label>
 {focus?<><div style={{height:365,width:"100%",background:"#edf5f1",color:"#18362b"}}>
 <ReactFlow key={[focus.id,type,book].join()} fitView nodesDraggable={false} nodesConnectable={false} onNodeClick={(_,n)=>visit(n.id)}
 nodes={shown.map((n,i)=>({id:n.id,position:{x:i?340:0,y:i?(i-1)*120:Math.max(0,shown.length-2)*60},style:{background:i?"#fff":"#ccf0df",width:185},data:{label:<><strong>{n.term}</strong><br/>{n.title}<br/>{n.status}{n.ready?" · due":""}</>}}))}
 edges={visible.map(e=>({...e,markerEnd:e.label==="requires"||e.evidence.length===1?{type:MarkerType.ArrowClosed}:undefined}))}><Background/><Controls/></ReactFlow></div>
 <h4>{focus.term} · {focus.status}{focus.ready?" · review due":""}</h4>
 {cite(focus.source)}
 <p>{focus.quiz.length} recent assessments · {focus.notes.length} linked annotations · {focus.due?"Next review "+new Date(focus.due).toLocaleString():"No scheduled review"}</p>
 <details><summary>Evidence references</summary>{focus.notes.map(n=><p key={n.id}>{n.kind} {n.id}</p>)}{focus.quiz.map(k=><p key={k}>Quiz {k}</p>)}{focus.memory&&<p>Review {focus.memory}</p>}</details>
 {focus.requires.length>0&&<p>Prerequisite chain includes {focus.requires.map(i=>byId.get(i)?.term).join(", ")}</p>}
 {links.map(e=><article key={e.id}><button type="button" onClick={()=>visit(other(e).id)}>{byId.get(e.source)?.term} · {e.label} · {byId.get(e.target)?.term}</button>{e.evidence.map(s=><div key={s.book}>{cite(s)}</div>)}</article>)}
 </>:!message&&<p>No matching concepts.</p>}
 </details>;
}
