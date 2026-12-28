import { chromium } from "playwright-core";
import { randomUUID } from "node:crypto";
import assert from "node:assert/strict";
import console from "node:console";



const browser = await chromium.launch({ channel: "msedge" });
try {
  const page = await browser.newPage({baseURL:"http://127.0.0.1:3000", viewport:{width:390,height:844}});
  page.setDefaultTimeout(11000);
  page.on("pageerror",e=>console.log("UI",e.message.slice(0,160)));
  const ready = await page.request.get("/api/v1/health/ready");
  assert.equal(ready.headers()["x-biblion-test"],"1");
  const email=randomUUID()+"@example.org", password=randomUUID();
  const click = name => page.getByRole("button",{name,exact:true}).click();
  const fill = (name,value) => page.locator("input[name="+name+"]").fill(value);
  const credentials = async () => {await fill("email",email);await fill("password",password);};
  const library = async () => {
    await page.waitForURL("**/account");
    await page.getByText("Open my library").click();
    await page.waitForURL("**/library");
  };
  await page.goto("/library");
  await page.waitForURL("**/login");
  await page.getByRole("link",{name:"Create an account"}).click();
  await fill("display_name","Library test");
  await credentials();
  await click("Create account");
  await page.waitForURL("**/login?registered=1");
  await credentials();
  await click("Sign in");
  await library();

  const origin="http://127.0.0.1:3000";
  const headers={"Origin":origin,"X-Biblion-Request":"1"};
  const post=async(url,data,code=200)=>{
    const res=await page.request.post("/api/v1/"+url,{headers,data});
    assert.equal(res.status(),code,url);return res.json();
  };
  const create=edition=>post("library/books/manual",{title:"River",edition,pages:7},201);
  
  const first=await create("A");
  const path="reading/"+first.id;
  await page.reload();
  const see=async text=>page.getByText(text,{exact:true}).filter({visible:true}).first().waitFor();
  const article=(edition)=>page.locator("article").filter({hasText:"River"}).nth(edition);
  const read=async(i=0)=>article(i).getByRole("button",{name:"Reading & progress"}).click();
  const upload=async(file,ownerBook=first.id)=>{
    await page.locator("input[type=file]").setInputFiles("../.local/stage7/"+file);
    await page.getByRole("checkbox").check();
    const pending=page.waitForResponse(r=>r.request().method()==="POST"&&r.url().endsWith("/documents"));
    await click("Upload document");
    const res=await pending;assert.equal(res.status(),202);const doc=await res.json();
    assert.equal(doc.book,ownerBook);
    for(let attempt=0;attempt<90;attempt++){
      const snapshot=await (await page.request.get("/api/v1/reading/"+ownerBook)).json();
      if(snapshot.sources.some(s=>s.id===doc.id))return doc.id;
      if(file==="Excerpt.pdf"){
        const docs=await (await page.request.get("/api/v1/library/books/"+ownerBook+"/documents")).json();
        if(docs.some(d=>d.id===doc.id&&d.state==="confirm"))await post("documents/"+doc.id,{action:"confirm"});
      }
      await page.waitForTimeout(750);
    }
    assert.fail("Source not ready");
  };
  await article(0).getByRole("button",{name:"Attach or verify files"}).click();
 const doc=await upload("Lessons.pdf");
 const get=async suffix=>(await page.request.get("/api/v1/"+path+suffix)).json();
 const scope={document:doc,edition:(await get("")).edition,stamp:(await get("/files/"+doc)).stamp};
 await post(path+"/files/"+doc+"/position",{stamp:scope.stamp,revision:0,unit:5});
 await post(path+"/events",{...scope,id:randomUUID(),first:1,last:5,day:new Date().toISOString().slice(0,10),confirmed:true});
 await page.reload();await read();await click("Read Lessons.pdf");
 const open=async()=>page.locator("summary").filter({hasText:"Reading checkpoint"}).click();
 await see("Reading checkpoint · Quiz ready");await open();
 const answer=async value=>{await page.getByLabel("Quiz answer").fill(value);await click("Submit answer");};
 await answer("west");await page.getByText(/Compare your answer/).first().waitFor();

 const toggle=()=>page.locator("summary").filter({hasText:"Reading dashboard"}).click();
 await page.route("**/api/v1/dashboard",route=>route.abort(),{times:1});await toggle();await click("Retry dashboard");
 await page.getByText(/Assessment history · 1 quizzes/).waitFor();
 const download=page.waitForEvent("download");await click("Export this page as JSON");
 const fs=await import("node:fs/promises");
 const data=JSON.parse(await fs.readFile(await (await download).path(),"utf8"));
 assert.equal(data.books[0].quiz[0].correct,false);assert.equal(data.books[0].documents[0].coverage.unique,5);
 await page.getByText(/Learning and revision ·/).click();
 await page.getByText(/water · possible gap/).first().waitFor();
 assert.ok(await page.evaluate(()=>globalThis.document.documentElement.scrollWidth<=globalThis.innerWidth));
 await page.setViewportSize({width:1280,height:840});await click("Refresh dashboard");
 await page.getByText(/Assessment history · 1 quizzes/).waitFor();
 console.log("Checkpoint flow passed");
}finally{await browser.close();}
