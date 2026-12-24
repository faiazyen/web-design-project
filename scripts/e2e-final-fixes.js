/* Checks for the five fixes after the Group 188 review (Seminar 6): ticket quantity, Share, guest orders, active filters, venue map.
   Run on our own computer; Playwright is installed outside the site.
   Usage: NODE_PATH=<folder with node_modules/playwright> BASE=http://127.0.0.1:8765/web/ node scripts/e2e-final-fixes.js
   Options: BROWSERS=chrome,webkit,firefox (default chrome)  W=1280  H=900   Exit code 1 when a step fails. */
const pw = require("playwright");
const fsx = require("fs");
const BASE = (process.env.BASE || "http://127.0.0.1:8765/web/").replace(/\/?$/, "/");
const W = Number(process.env.W) || 1280, H = Number(process.env.H) || 900;
const results = [];
function step(engine, name, ok, detail) { results.push({ engine, name, ok: !!ok, detail: detail || "" }); console.log((ok ? "PASS " : "FAIL ") + engine.padEnd(8) + name + (ok ? "" : "  -> " + detail)); }

async function launch(engine) {
  if (engine === "chrome") return pw.chromium.launch({ channel: "chrome" }).catch(() => pw.chromium.launch());
  return pw[engine].launch({ executablePath: process.env[engine.toUpperCase() + "_PATH"] || undefined });
}

async function run(engine) {
  const browser = await launch(engine);
  const ctx = await browser.newContext({ viewport: { width: W, height: H }, locale: "en-GB", permissions: engine === "chrome" ? ["clipboard-read", "clipboard-write"] : [] });
  const errors = [];
  const page = await ctx.newPage();
  page.on("pageerror", (e) => errors.push(e.message));
  const S = (name, ok, detail) => step(engine, name, ok, detail);

  /* 1. ticket quantity: whole numbers only */
  await page.goto(BASE + "tickets.html#checkout", { waitUntil: "load" });
  const err = () => page.$eval("#co-qty-err", (e) => (e.hidden ? "" : e.textContent.trim()));
  for (const [val, expect] of [["1.5", /whole number/i], ["1e1", /whole number/i], ["-2", /whole number/i], ["0", /needs 1 or more/i], ["11", /up to 10/i]]) {
    await page.fill("#co-qty", val);
    await page.dispatchEvent("#co-qty", "input");
    await page.dispatchEvent("#co-qty", "blur");
    const m = await err();
    S("quantity " + JSON.stringify(val) + " shows an error", expect.test(m), m);
  }
  for (const typed of ["0,5", "1,0"]) {
    await page.fill("#co-qty", ""); await page.click("#co-qty"); await page.keyboard.type(typed); await page.dispatchEvent("#co-qty", "blur");
    S("quantity typed " + typed + " stays as typed and shows an error", (await page.inputValue("#co-qty")) === typed && /whole number/i.test(await err()), (await page.inputValue("#co-qty")) + " / " + (await err()));
  }
  await page.fill("#co-qty", "1.5");
  await page.fill("#co-name", "Ana Test"); await page.fill("#co-email", "ana@example.com"); await page.locator("#co-ok").check({ force: true });
  await page.click("#order-form button[type=submit]");
  S("quantity 1.5 blocks the order and keeps the focus on the field", await page.$eval("#order-confirmation", (e) => e.hidden) && (await page.evaluate(() => document.activeElement.id)) === "co-qty");
  S("summary shows a dash, not 1, for 1.5", /–/.test(await page.$eval("#os-body", (e) => e.textContent)) && !/Passes1/.test((await page.$eval("#os-body", (e) => e.textContent)).replace(/\s/g, "")));
  await page.fill("#co-qty", "2"); await page.dispatchEvent("#co-qty", "input");
  S("quantity 2 clears the error", (await err()) === "");

  /* 2. guest order, then sign-up with another email, claimed through the link */
  await page.click("#order-form button[type=submit]");
  await page.waitForSelector("#order-confirmation:not([hidden])");
  const orderId = await page.$eval("#order-confirmation strong.order-no", (e) => e.textContent.trim());
  const claimHref = await page.$eval("#order-confirmation a[href*='claim=']", (a) => a.getAttribute("href")).catch(() => "");
  S("guest confirmation offers to keep the order in the profile", claimHref.indexOf("claim=" + orderId) > -1, claimHref);
  await page.goto(BASE + claimHref, { waitUntil: "load" });
  S("login page names the order", (await page.$eval("#reason", (e) => (e.hidden ? "" : e.textContent))).indexOf(orderId) > -1);
  await page.fill("#su-name", "Ana Test"); await page.fill("#su-email", "other.address@example.com"); await page.fill("#su-pass", "demo");
  await page.click("#signup button[type=submit]");
  await page.waitForURL(/my-programme\.html/);
  await page.waitForSelector(".order-card");
  S("the guest order is in My tickets after sign-up", (await page.$$eval(".order-card .order-no", (els) => els.map((e) => e.textContent.trim()))).indexOf(orderId) > -1);
  S("the guest store no longer holds it", !(await page.evaluate((id) => (JSON.parse(localStorage.getItem("atardecer.orders.guest") || "[]")).some((o) => o.id === id), orderId)));
  S("a message says the order was added", /added to your profile/i.test(await page.evaluate(() => (document.getElementById("toast") || {}).textContent || "") + (await page.textContent("body"))));

  for (const [url, box] of [["search.html?q=social", "main"], ["my-programme.html", "#content"]]) {
    if (url === "my-programme.html") {
      await page.goto(BASE + "programme.html", { waitUntil: "load" });
      await page.click(".session [data-save]");
    }
    await page.goto(BASE + url, { waitUntil: "load" });
    await page.waitForSelector(box + " [data-save]");
    const bad = await page.$$eval(box + " [data-save]", (bs) => bs.filter((b) => !b.getAttribute("data-start") || !b.getAttribute("data-venue") || b.hasAttribute("undefined")).length);
    S("generated Save/Remove buttons on " + url.split("?")[0] + " carry start and venue, no stray attribute", bad === 0, bad + " bad buttons");
  }
  /* 3. guest order with the same email as the account is claimed without the link */
  await page.evaluate(() => { localStorage.removeItem("atardecer.session"); });
  await page.goto(BASE + "tickets.html#checkout", { waitUntil: "load" });
  await page.fill("#co-name", "Ana Test"); await page.fill("#co-email", "other.address@example.com"); await page.locator("#co-ok").check({ force: true });
  await page.click("#order-form button[type=submit]");
  await page.waitForSelector("#order-confirmation:not([hidden])");
  const id2 = await page.$eval("#order-confirmation strong.order-no", (e) => e.textContent.trim());
  await page.goto(BASE + "login.html", { waitUntil: "load" });
  await page.fill("#li-email", "other.address@example.com"); await page.fill("#li-pass", "demo");
  await page.click("#login button[type=submit]");
  await page.waitForURL(/my-programme\.html/); await page.waitForSelector(".order-card");
  S("a guest order with the account's email is claimed at log-in", (await page.$$eval(".order-card .order-no", (els) => els.map((e) => e.textContent.trim()))).indexOf(id2) > -1);

  /* 4. Share on a session page: every path ends with a visible message */
  const slug = (BASE.startsWith("file:") ? fsx.readFileSync(require("url").fileURLToPath(BASE + "sitemap.xml"), "utf8") : await (await ctx.request.get(BASE + "sitemap.xml")).text()).match(/sessions\/([a-z0-9-]+)\.html/)[1];
  async function shareCase(name, setup, check) {
    await page.goto(BASE + "sessions/" + slug + ".html", { waitUntil: "load" });
    await page.evaluate(setup);
    await page.click("[data-share]");
    await page.waitForTimeout(400);
    const seen = await page.evaluate(() => ({ toast: (document.getElementById("toast") || {}).textContent || "", box: !!document.getElementById("share-box") && !document.getElementById("share-box").hidden, url: (document.getElementById("share-url") || {}).value || "", status: (document.getElementById("share-status") || {}).textContent || "" }));
    S(name, check(seen), JSON.stringify(seen));
  }
  const def = (o) => "Object.defineProperty(navigator, 'share', { value: " + o + ", configurable: true });";
  const panel = (s) => s.box && /^https?:/.test(s.url);
  await shareCase("share: no share menu -> panel with the address", "Object.defineProperty(navigator,'share',{value:undefined,configurable:true});", panel);
  await shareCase("share: share menu that never answers -> panel still shown", def("() => new Promise(() => {})"), panel);
  await shareCase("share: share menu that answers without showing anything -> panel still shown", def("() => Promise.resolve()"), panel);
  await shareCase("share: visitor cancels the share menu -> panel, no error text", def("() => Promise.reject(Object.assign(new Error('x'), { name: 'AbortError' }))"), (s) => panel(s) && !/could not/i.test(s.status));
  await shareCase("share: share menu refuses -> panel says so", def("() => Promise.reject(Object.assign(new Error('x'), { name: 'NotAllowedError' }))"), (s) => panel(s) && /could not/i.test(s.status));
  await page.click("#share-copy"); await page.waitForTimeout(400);
  S("share: Copy link says the link was copied", /copied|press ctrl/i.test(await page.textContent("#share-status")), await page.textContent("#share-status"));
  await page.evaluate(() => { Object.defineProperty(navigator, "clipboard", { value: { writeText: () => Promise.reject(new Error("no")) }, configurable: true }); document.execCommand = () => false; });
  await page.click("#share-copy"); await page.waitForTimeout(400);
  S("share: blocked clipboard -> address selected and instructions", /press ctrl/i.test(await page.textContent("#share-status")) && (await page.evaluate(() => document.activeElement.id)) === "share-url");

  /* 5. active filters are highlighted and shown as chips, also when the panel is folded */
  await page.goto(BASE + "programme.html", { waitUntil: "load" });
  S("no chips and no highlight before a filter is set", (await page.$eval("#active-filters", (e) => e.hidden)) && (await page.$$(".filters .field.is-active")).length === 0);
  if (!(await page.$eval("#filters", (d) => d.open))) await page.click("#filters > summary");
  await page.selectOption("#f-day", { index: 1 });
  await page.selectOption("#f-level", { index: 1 });
  S("a chosen filter is highlighted (class is-active, not colour alone)", (await page.$$(".filters .field.is-active")).length === 2);
  const chips = await page.$$eval("#active-filters .chips button", (bs) => bs.map((b) => b.getAttribute("aria-label") || b.textContent));
  S("a chip per active filter plus Clear all", chips.length === 3 && chips.some((c) => /Remove filter Day/.test(c)), JSON.stringify(chips));
  if (W < 900) { await page.click("#filters > summary"); S("chips stay visible when the filter panel is folded", await page.$eval("#active-filters", (e) => !e.hidden && e.getBoundingClientRect().height > 0)); }
  await page.click("#active-filters .chips button:has-text('Day')");
  S("removing a chip clears that filter", (await page.$eval("#f-day", (s) => s.value)) === "" && (await page.$$(".filters .field.is-active")).length === 1);
  await page.click("#active-filters .chips button:has-text('Clear all')");
  S("Clear all removes every chip", await page.$eval("#active-filters", (e) => e.hidden));
  await page.goto(BASE + "performers.html", { waitUntil: "load" });
  await page.fill("#p-name", "ana");
  S("performers: the name filter shows a chip", (await page.$$eval("#active-filters .chips button", (b) => b.length)) >= 1);

  /* 6. venue map */
  await page.goto(BASE + "venues.html", { waitUntil: "load" });
  S("map: a venue is selected on load", (await page.$$eval("#venue-map .pin[aria-pressed='true']", (p) => p.length)) === 1);
  S("map: legend and walking minutes are shown", (await page.$$(".map-legend")).length >= 1 && /min/.test(await page.$eval("#venue-map", (e) => e.textContent)));
  const osm = await page.$$eval(".map-panel a[href*='openstreetmap.org']", (a) => a.map((x) => x.getAttribute("href")));
  S("map: each venue links to OpenStreetMap with coordinates", osm.length >= 3 && osm.every((h) => /mlat=-?\d+\.\d+&mlon=-?\d+\.\d+/.test(h)), JSON.stringify(osm.slice(0, 1)));
  const before = await page.$eval("#venue-map .pin[aria-pressed='true']", (p) => p.getAttribute("data-venue"));
  await page.focus("#venue-map .pin[aria-pressed='true']");
  await page.keyboard.press("ArrowRight");
  const focused = await page.evaluate(() => document.activeElement.getAttribute("data-venue"));
  S("map: arrow keys move between pins", focused && focused !== before, before + " -> " + focused);

  S("no page errors in the run", errors.length === 0, errors.join(" | "));
  await ctx.close(); await browser.close();
}

(async () => {
  for (const engine of (process.env.BROWSERS || "chrome").split(",")) {
    try { await run(engine); } catch (e) { step(engine, "run", false, e.message.split("\n")[0]); }
  }
  const bad = results.filter((r) => !r.ok);
  console.log("\n" + (results.length - bad.length) + " of " + results.length + " steps passed");
  if (process.env.OUT) require("fs").writeFileSync(process.env.OUT, JSON.stringify(results, null, 1));
  process.exit(bad.length ? 1 : 0);
})();
