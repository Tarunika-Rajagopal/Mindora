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

  await click("Manual entry");
  await fill("title","Silent Atlas");
  await fill("categories","Fiction; Fantasy");
  await click("Save book");
  const open=()=>click("Why read this book?");
  await open();
  const see=async text=>page.getByText(text,{exact:true}).first().waitFor({state:"visible"});
  await fill("goal","study");
  await click("Generate motivation");
  await see("Suggested genre · Fantasy");
  await see("Secondary · Fiction");
  await page.getByText("Supporting sources (2)").click();
  await page.getByText(/E1 · category · reader supplied/).waitFor();
  await page.getByLabel("Genre policy").selectOption("Technical");
  await click("Generate motivation");
  await see("Active policy · Technical");
  await click("Generate motivation");await see("Cached result");
  await page.reload();await open();await see("Active policy · Technical");
  assert.equal(await page.locator("input[name=goal]").inputValue(),"study");
  const fits=async()=>assert.equal(await page.evaluate(()=>globalThis.document.body.scrollWidth>globalThis.innerWidth),false);
  await fits();
  await page.screenshot({path:"../.local/stage4-fixtures/insight-mobile.png",fullPage:true});
  await page.setViewportSize({width:1280,height:900});
  page.once("dialog",d=>d.dismiss());await click("Review external option");
  await see("Cancelled. No external request sent.");
  page.once("dialog",d=>d.accept());await click("Review external option");
  await see("Provider disabled. Local guidance shown.");
  await page.route("**/insights",route=>route.abort(),{times:1});
  await click("Generate motivation");await see("Connection interrupted. Please try again.");
  await click("Manual entry");await fill("title","Nothing Known");await click("Save book");
  await page.getByText("Nothing Known",{exact:true}).first().waitFor();
  await page.getByRole("button",{name:"Why read this book?"}).first().click();
  await page.getByRole("button",{name:"Generate motivation"}).first().click();
  await see("Suggested genre · Unknown");await see("General encouragement · Title only");
  await fits();
  await page.screenshot({path:"../.local/stage4-fixtures/insight-desktop.png",fullPage:true});
  await click("Start with a title or concept");await page.getByLabel("Start from").selectOption("Concept");
  await fill("value","Astronomy");await click("Explore locally");await see("Astronomy");
  console.log("Edge passed source labels, saved policy, cache, consent, interruption, unknown, concept and two widths");
} finally {await browser.close();}
