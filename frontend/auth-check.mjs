import { chromium } from "playwright-core";
import { randomUUID } from "node:crypto";
import assert from "node:assert/strict";
import console from "node:console";

const browser = await chromium.launch({ channel: "msedge" });
try {
  const page = await browser.newPage({ baseURL: "http://127.0.0.1:3000", viewport: { width: 390, height: 844 } });
  page.setDefaultTimeout(20000);
  const ready = await page.request.get("/api/v1/health/ready");
  assert.equal(ready.headers()["x-biblion-test"], "1", "Start the test API first");
  const email = randomUUID() + "@example.com";
  const password = randomUUID();
  const alert = page.getByRole("main").getByRole("alert");
  const submit = async (name, action, expected) => {
    const result = page.waitForResponse(r => r.url().endsWith("/auth/" + action) && r.request().method() === "POST");
    await page.getByRole("button", { name }).click();
    const response = await result;
    console.log(action, response.status());
    assert.equal(response.status(), expected);
  };
  await page.goto("/account");
  await page.waitForURL("**/login");
  console.log("anonymous redirected");
  await page.getByRole("link", { name: "Create an account" }).click();
  await page.getByLabel("Display name").fill("Test Reader");
  await page.getByLabel("Email address").fill(email);
  await page.getByLabel("Password").fill(password);
  await submit("Create account", "register", 202);
  await page.waitForURL("**/login?registered=1");
  await page.getByLabel("Email address").fill(email);
  await page.getByLabel("Password").fill(randomUUID());
  await submit("Sign in", "login", 401);
  await alert.waitFor();
  assert.equal(await alert.innerText(), "Email or password is incorrect.");
  await page.getByLabel("Password").fill(password);
  await submit("Sign in", "login", 200);
  await page.waitForURL("**/account");
  await page.getByText(email).waitFor();
  await page.reload();
  await page.getByText("Test Reader").waitFor();
  assert.equal(await page.evaluate(() => globalThis.document.cookie.includes("biblion_local")), false);
  assert.equal(await page.evaluate(() => globalThis.document.body.scrollWidth > globalThis.innerWidth), false);
  console.log("account reload and mobile width OK");
  await submit("Sign out", "logout", 200);
  await page.waitForURL("**/login");
  await page.goto("/account");
  await page.waitForURL("**/login");
  await page.route("**/api/v1/auth/me", route => route.abort());
  await page.goto("/account");
  await alert.waitFor();
  assert.match(await alert.innerText(), /can’t reach/);
  console.log("logout redirect and interrupted network feedback OK");
} finally {
  await browser.close();
}
