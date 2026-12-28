import { chromium } from "playwright-core";
import { randomUUID } from "node:crypto";
import assert from "node:assert/strict";
import console from "node:console";



const browser = await chromium.launch({ channel: "msedge" });
try {
  const page = await browser.newPage({baseURL:"http://127.0.0.1:3000", viewport:{width:390,height:844}});
  page.setDefaultTimeout(45000);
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

  page.setDefaultTimeout(12000);
  const see=async text=>page.getByText(text,{exact:true}).filter({visible:true}).first().waitFor();
  const label=name=>page.getByLabel(name).first();
  const fits=async()=>assert.equal(await page.evaluate(()=>globalThis.document.body.scrollWidth>globalThis.innerWidth),false);
  const ids=[];
  for(const title of ["Oak","Ash"]){
    await click("Manual entry");
    await fill("title",title);
    const pending=page.waitForResponse(r=>r.url().endsWith("/books/manual"));
    await click("Save book");
    ids.push((await (await pending).json()).id);
    await see(title);
  }
  await click("Reading planner");
  await label("Add saved book").selectOption(ids[0]);
  await click("Preview plan");await see("insufficient");
  await label("Total pages").fill("14");
  await label("Units per hour").fill("60");
  await click("Preview plan");await see("feasible · checked");
  await fits();
  await click("Confirm plan");await see("Confirmed plan · version 1");
  await page.reload();await click("Reading planner");await see("Confirmed plan · version 1");
  await label("Add saved book").selectOption(ids[1]);
  await page.getByLabel("Total pages").nth(1).fill("21");
  assert.equal(await label("Total pages").inputValue(),"14");
  await label("I confirm").check();
  await label("Set all days").fill("1");
  await click("Preview revision");await see("infeasible");await see("Options to review");
  assert.equal(await page.getByRole("button",{name:"Confirm plan"}).count(),0);
  assert.equal((await (await page.request.get("/api/v1/plans")).json()).length,1);
  await fits();
  await page.screenshot({path:"../.local/planner-mobile.png",fullPage:true});
  await label("Set all days").fill("20");
  const pending=page.waitForResponse(r=>r.url().endsWith("/plans/preview"));
  await click("Preview revision");await see("feasible · checked");
  const {result}=await (await pending).json();
  assert.equal(result.jobs.length,2);
  for(const d of Object.keys(result.capacity)){
    assert(result.slots.filter(x=>x.day===d).reduce((n,x)=>n+x.reading+x.assessment+x.revision,0)<=1200);
  }
  await page.setViewportSize({width:1280,height:900});await fits();
  await page.screenshot({path:"../.local/planner-desktop.png",fullPage:true});
  await click("Confirm plan");await see("Confirmed plan · version 2");
  await page.getByText("Version history").click();await page.getByText(/Historical plan 1/).click();
  await page.getByRole("link",{name:"Your account"}).click();await click("Sign out");
  await page.waitForURL("**/login");
  assert.equal((await page.request.get("/api/v1/plans")).status(),401);
  await credentials();await click("Sign in");await library();await click("Reading planner");await see("Confirmed plan · version 2");
  await page.route("**/plans/preview",route=>route.abort(),{times:1});
  await label("I confirm").check();await click("Preview revision");
  await see("Planner unavailable. Check your connection and reopen.");
  console.log("Planner Edge workflows passed. Transport failure injected.");
}finally{await browser.close();}
