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
  await fill("title","Night reading");
  const creation=page.waitForResponse(r=>r.url().endsWith("/books/manual"));
  await click("Save book");
  const book=await (await creation).json();
  const open=()=>click("Attach or verify files");
  await open();
  const upload=async file=>{
    await page.locator("input[type=file]").setInputFiles(file);
    await page.getByRole("checkbox").check();
    await click("Upload document");
  };
  await upload("package.json");
  await page.getByText(/Choose a PDF/).waitFor();
  const accepted=page.waitForResponse(r=>r.request().method()==="POST" && r.url().endsWith("/documents"));
  await upload("../.local/stage4-fixtures/ingest.pdf");
  const response=await accepted;
  const doc=await response.json();
  assert.equal(response.status(),202,doc.message);
  assert.equal(doc.book,book.id);
  assert.equal(doc.state,"queued");
  await page.getByText("Completed with limitations").waitFor();
  await click("Verify extraction");
  await page.getByText(/2 of 2 locations/).waitFor();
  await page.getByText(/pdf:1/).click();
  await page.getByText("A lantern beside the river.").waitFor();
  await page.getByText(/^pdf:2/).click();
  await page.getByText("Consider external OCR").click();
  await page.screenshot({path:"../.local/stage4-fixtures/verification.png",fullPage:true});
  page.once("dialog",dialog=>dialog.dismiss());
  await click("Authorize one page");
  page.once("dialog",dialog=>dialog.accept());
  await click("Authorize one page");
  await page.getByText(/Paid processing is disabled/).waitFor();
  await page.locator("textarea").fill("?!");
  await click("Save correction");
  await page.getByText("Extraction complete").waitFor();
  await upload("../.local/stage4-fixtures/failure.pdf");
  await page.getByText("Extraction failed",{exact:true}).waitFor();
  await page.reload();
  await open();
  await page.getByText("ingest.pdf").waitFor();
  assert.equal(await page.evaluate(()=>globalThis.document.body.scrollWidth>globalThis.innerWidth),false);
  await page.getByText("Your account",{exact:true}).click();
  await click("Sign out");
  await page.waitForURL("**/login");
  assert.equal((await page.request.get("/api/v1/documents/"+doc.id)).status(),401);
  await credentials();
  await click("Sign in");
  await library();
  await open();
  await page.getByText("ingest.pdf").waitFor();
  const books=await (await page.request.get("/api/v1/library/books")).json();
  assert.deepEqual(books.map(b=>b.id),[book.id]);
  assert.equal((await (await page.request.get("/api/v1/documents/"+doc.id)).json()).units[1].method,"correction");
  console.log("Manual UUID preserved, upload, preview, failed extraction, consent denial, correction, mobile, reload, logout and relogin OK");
} finally {await browser.close();}

