import { chromium } from "playwright-core";
import { randomUUID } from "node:crypto";
import assert from "node:assert/strict";
import console from "node:console";



const browser = await chromium.launch({ channel: "msedge" });
try {
  const page = await browser.newPage({baseURL:"http://127.0.0.1:3000", viewport:{width:1180,height:770}});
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
  await fill("display_name","Demo reader");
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
  const shot=async(name,loc)=>{await loc.first().waitFor();await loc.first().evaluate(el=>el.scrollIntoView({block:"center"}));await page.waitForTimeout(450);await page.screenshot({path:"../demo/screens/"+name+".png"});};
  await click("Why read this book?");await fill("goal","Learn about water and plants");await page.getByLabel("Genre policy").selectOption("Science");await click("Generate motivation");
  await shot("01-motivation",page.getByText(/Active policy · Science/));
  await page.reload();
  await article(0).getByRole("button",{name:"Attach or verify files"}).click();
 const doc=await upload("Lessons.pdf");
 const get=async suffix=>(await page.request.get("/api/v1/"+path+suffix)).json();
 const scope={document:doc,edition:(await get("")).edition,stamp:(await get("/files/"+doc)).stamp};
 await post(path+"/files/"+doc+"/position",{stamp:scope.stamp,revision:0,unit:5});
 await post(path+"/events",{...scope,id:randomUUID(),first:1,last:5,day:new Date(Date.now()-864000000).toISOString().slice(0,10),confirmed:true});
 await page.reload();await read();await click("Read Lessons.pdf");
 await shot("02-reader",page.getByRole("img",{name:"Rendered PDF page 5"}).locator(".."));
 await page.locator("textarea[maxlength='4000']").first().fill("How do roots get water?");await click("Save note");await see("1 saved entries");
 await shot("03-notebook",page.getByText("1 saved entries",{exact:true}));
 const toggle=async name=>page.locator("summary").filter({hasText:name}).first().click();
 await toggle("Ask about this book");await fill("question","Where does water flow?");await click("Ask question");
 await shot("04-evidence",page.getByRole("button",{name:"Open citation"}));
 await fill("question","What is the capital of France?");await click("Ask question");await shot("05-gap",page.getByText(/Insufficient evidence/));
 await toggle("Ask about this book");
 const open=async()=>page.locator("summary").filter({hasText:"Reading checkpoint"}).click();
 await see("Reading checkpoint · Quiz ready");await open();
 const answer=async value=>{await page.getByLabel("Quiz answer").fill(value);await click("Submit answer");};
 await answer("west");await page.getByText(/Compare your answer/).first().waitFor();

 await shot("06-checkpoint",page.getByText(/Compare your answer/));
 await toggle("Understanding and gaps");await shot("07-learning",page.getByText(/possible gap/));await toggle("Understanding and gaps");
 await toggle("Recall practice");await page.getByLabel("Review minutes").fill("2");await click("Plan review");await see("water · Suggested");
 await toggle("Reveal water");await click("Good");await shot("08-memory",page.getByText(/Estimated recall/));await toggle("Recall practice");
 await toggle("Personal knowledge graph");await page.locator(".react-flow__node").first().waitFor();await page.getByLabel("Find concept").fill("water");
 await shot("09-graph",page.locator(".react-flow"));await toggle("Personal knowledge graph");
 await page.reload();await read();await shot("10-return",page.getByRole("complementary",{name:"Reading recovery"}));
 await click("Resume saved position");await open();await click("Suggest next action");await shot("11-action",page.getByText(/Resume from the saved position/));
 await post(path+"/files/"+doc+"/position",{stamp:scope.stamp,revision:1,unit:7});
 await post(path+"/events",{...scope,id:randomUUID(),first:6,last:7,day:new Date().toISOString().slice(0,10),confirmed:true});
 await page.reload();await read();await click("Read Lessons.pdf");await open();await toggle("Practice and teach-back");await click("Start optional final review");
 await page.getByText(/Teach the idea/).waitFor();
 await page.getByLabel("Missing word").fill("flows");await page.getByLabel("Explain your choice").fill("I would test the water direction because it flows east.");
 await shot("12-teach",page.getByLabel("Missing word"));await click("Confirm and assess");
 await shot("13-feedback",page.getByText(/Follow-up ·/));await toggle("Reading dashboard");
 await shot("14-dashboard",page.getByText(/Assessment history · 1 quizzes/));
 await page.setViewportSize({width:390,height:844});await shot("15-mobile",page.getByText(/Assessment history · 1 quizzes/));
 console.log("Demo complete");
}finally{await browser.close();}
