import { chromium } from "playwright-core";
import { randomUUID } from "node:crypto";
import assert from "node:assert/strict";
import console from "node:console";
import process from "node:process";

const live = process.argv.includes("--live");
const browser = await chromium.launch({ channel: "msedge" });
try {
  const page = await browser.newPage({baseURL:"http://127.0.0.1:3000", viewport:{width:390,height:844}});
  page.setDefaultTimeout(15000);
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
  await page.getByText(/Your library is empty/).waitFor();
  await click("Search");
  if (!live) {
    await fill("title","No results");
    await click("Find editions");
    await page.getByText(/No matches/).waitFor();
    await page.waitForTimeout(1200);
    await fill("title","Unavailable");
    await click("Find editions");
    await page.getByText(/Service unavailable/).waitFor();
    await page.waitForTimeout(1200);
    await fill("title","Test edition");
  } else {
    await fill("isbn","9780141439518");
  }
  const find = async () => {
    const reply=page.waitForResponse(r=>r.url().endsWith("/books/search"));
    await click("Find editions");
    const r=await reply;
    assert.equal(r.status(),200);
    const data=await r.json();
    console.log(live?"LIVE":"FIXTURE",data.items.length,data.cached);
    return data;
  };
  const data=await find();
  assert.equal(data.items.length,live?1:2);
  if(live) assert.equal(data.items[0].isbn,"9780141439518");
  assert.deepEqual((await find()).cached,["openlibrary"]);
  const card=page.getByRole("article").filter({hasText:live?"9780141439518":"OL2M"}).filter({has:page.getByRole("link",{name:live?/Open Library/:/OL2M/})});
  if (!live) await card.getByText(/Conflicting evidence/).waitFor();
  await card.getByText("Add this edition").click();
  const saved=page.getByRole("article").filter({hasText:live?"9780141439518":"OL2M"}).filter({has:page.getByRole("link",{name:live?/Open Library/:/OL2M/})});
  await saved.waitFor();
  await click("Manual entry");
  await fill("title","Private browser fixture");
  await click("Save book");
  await page.getByText("Private browser fixture").waitFor();
  if (!live) {
    await saved.getByText(/Conflicting evidence/).waitFor();
    assert.equal(await saved.getByRole("link").first().getAttribute("href"),"https://openlibrary.org/books/OL2M");
  }
  await page.reload();
  await saved.waitFor();
  await page.getByRole("article").filter({hasText:"Private browser fixture"}).getByText("Author unknown").waitFor();
  assert.equal(await page.getByRole("article").count(),2);
  assert.equal(await page.evaluate(()=>globalThis.document.body.scrollWidth>globalThis.innerWidth),false);
  if(live){
    await page.setViewportSize({width:1050,height:780});
    await page.screenshot({path:"../.local/library-stage3.png",fullPage:true});
  }
  await page.getByText("Your account",{exact:true}).click();
  await click("Sign out");
  await page.waitForURL("**/login");
  await credentials();
  await click("Sign in");
  await library();
  await saved.waitFor();
  await page.getByText("Private browser fixture").waitFor();
  console.log("anonymous denial, empty, edition, manual, reload, mobile and relogin OK");
  if (!live) {
    for(let i=0;i<23;i++){
      const res=await page.request.post("/api/v1/library/books/manual",{
        headers:{Origin:"http://127.0.0.1:3000","X-Biblion-Request":"1"},
        data:{title:"Pagination "+i}
      });
      assert.equal(res.status(),201);
    }
    await page.reload();
    await click("More books");
    await saved.waitFor();
    await click("Manual entry");
    await fill("title","New first page");
    await click("Save book");
    await page.getByText("New first page").waitFor();
    assert.equal(await page.getByRole("article").count(),24);
    await click("More books");
    await saved.waitFor();
    console.log("Conflict provenance, save from second page and pagination OK");
  }
} finally { await browser.close(); }

