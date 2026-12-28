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
  const create=edition=>post("library/books/manual",{title:"River",edition,pages:3},201);
  const second=await create("B");
  const first=await create("A");
  const path="reading/"+first.id;
  const date=new Date(Date.now()+86400000).toISOString().slice(0,10);
  const inputs={start:date,timezone:"UTC",week:Array(7).fill(30),books:[{book:first.id,days:3}]};
  const proposed=await post("plans/preview",inputs);
  await post("plans/confirm",{inputs,signature:proposed.signature,expires:proposed.expires},201);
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
  await upload("River.pdf");
  await upload("River.epub");
  await page.reload();
  await article(1).getByRole("button",{name:"Attach or verify files"}).click();
  await upload("Excerpt.pdf",second.id);
  await page.reload();await read();
  const state=async()=>(await page.request.get("/api/v1/"+path)).json();
  const fits=async p=>assert.equal(await p.evaluate(()=>globalThis.document.body.scrollWidth>globalThis.innerWidth),false);
  const image=async()=>page.waitForFunction(()=>globalThis.document.querySelector('img[alt^="Rendered PDF"]')?.naturalWidth>300);
  await click("Start physical session");
  await click("Pause session");await click("Resume session");await click("End session");
  await see("physical · ended");
  const note=page.locator("textarea[maxlength='4000']").first();
  await note.fill("Practice improves recall");
  await page.getByLabel("Concept",{exact:true}).fill("Memory");
  await page.getByLabel("Printed page",{exact:true}).fill("2");
  await click("Save note");await see("1 saved entries");
  await note.fill("Repetition strengthens memory");await click("Save note");await see("Possible paraphrase found. Entries kept separate.");
  const filter=page.getByLabel("Search notes and concepts");
  await filter.fill("Practice");await click("Edit note");await note.fill("Spaced review");await click("Update note");
  await see("Personal note · Spaced review");await filter.fill("Spaced");
  const download=page.waitForEvent("download");await page.getByRole("link",{name:"Export JSON"}).click();
  const stream=await (await download).createReadStream();let out="";for await(const chunk of stream)out+=chunk;
  assert.equal(JSON.parse(out).body,"Spaced review");
  page.once("dialog",d=>d.accept());await click("Delete entry");await see("0 saved entries");await filter.fill("");await see("Personal note · Repetition strengthens memory");
  const start=Date.now();
  await click("Read River.pdf").catch(async e=>{console.log((await article(0).innerText()).slice(-780));throw e;});await see("PDF page 1 of 3");await image();
  console.log("PDF open ms",Date.now()-start);
  await click("Next");await see("PDF page 2 of 3");await click("Previous");await see("PDF page 1 of 3");
  await page.getByLabel("Go to page").fill("3");await click("Go");await see("PDF page 3 of 3");await image();
  await click("Zoom in");await click("Zoom out");await click("Fit width");await fits(page);
  await page.screenshot({path:"../.local/stage7/study-mobile.png",fullPage:true});
  await page.reload();await read();await click("Read River.pdf");await see("PDF page 3 of 3");
  assert.equal((await state()).claims.length,0);
  await click("Previous");await see("PDF page 2 of 3");
  await page.getByLabel("Confirmed printed page").fill("1");
  await click("Start digital session");await click("Mark PDF page");await see("2 saved entries");
  await click("Confirm page read");await see("Reading evidence saved.");
  assert.equal((await state()).physical.unique,1);
  await click("End session");await see("digital · ended");
  await page.getByText(/1 claims .* 0 reported min/).first().waitFor();
  const startE=Date.now();
  await click("Read River.epub");await see("River");
  await page.getByText(/Spine section 1 of 2/).waitFor();
  console.log("EPUB open ms",Date.now()-startE);
  await click("Next passage");await see("Water flows east.");
  await page.locator('[id$="-passage"]').evaluate(el=>globalThis.getSelection().selectAllChildren(el));
  await page.locator("blockquote").filter({hasText:"Water flows east."}).first().waitFor();
  await click("Save highlight");await see("3 saved entries");
  await page.getByText("Ask about this book",{exact:true}).click();
  const source=page.locator("details[open] form select").first();
  await source.selectOption({label:"highlight · Water flows east."});
  const approve=()=>page.once("dialog",d=>d.accept());
  const transcript=page.getByLabel(/Review transcript/);
  for(const [i,lang] of ["en-IN","ta-IN","mixed"].entries()){
    await page.getByLabel(/Spoken language/).selectOption(lang);
    await page.getByLabel("Voice clip").setInputFiles("../.local/testq"+i+".wav");
    approve();await click("Transcribe clip");
    await see("Check the transcript before using it.");
    assert.ok((await transcript.inputValue()).length>0);
    if(i===1){
     await transcript.fill("தண்ணீர் எங்கே செல்கிறது?");approve();await click("Suggest translation");await click("Use reviewed translation");
    }else{
     if(i===2)await transcript.fill("Water எங்கே செல்கிறது?");
     await click("Use as question");
    }
    await page.locator("select[name=level]").selectOption("simple");
    await page.locator("select[name=language]").selectOption(i?"ta":"en");
    await click("Ask question");await page.getByText(i?/செல்லும் திசை/:/direction of movement/).first().waitFor();
    approve();await click("Prepare speech");await click("Play again");
    await page.waitForFunction(()=>globalThis.document.querySelector("audio")?.currentTime>0);
    await click("Stop playback");await fits(page);await click("Clear answers");
  }
  await transcript.fill("Reviewed voice note");approve();await click("Save voice note");await see("Personal note · Reviewed voice note");
  await page.getByText("Ask about this book",{exact:true}).click();
  await transcript.fill("2 to 3");approve();await click("Confirm pages 2–3");await see("3 / 3 · 100% · 0 remaining");
  assert.equal((await state()).physical.unique,3);
  console.log("Speech replay with corrections, three audio playbacks, note and progress passed.");
}finally{await browser.close();}
