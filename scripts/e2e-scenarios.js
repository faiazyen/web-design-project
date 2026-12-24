/* End-to-end run of the key scenarios and the main functions in three browser engines (Chrome, Firefox, WebKit),
   at a phone size (375 x 812) and a desktop size (1280 x 800). Run on our own computer; Playwright is installed outside the site.

   Usage (the site must be served, or use file://):
     NODE_PATH=<folder with node_modules/playwright> BASE=http://127.0.0.1:8765/web/ node scripts/e2e-scenarios.js
     BASE=file:///path/to/web/  or  BASE=https://faiazyen.github.io/web-design-project/web/
   Options: BROWSERS=chromium,firefox,webkit  SHOTS=docs/evidence/cross-browser  OUT=docs/evidence/e2e-results.json
   Exit code 1 when a step fails or a page logs an error. */
const fs = require("fs");
const path = require("path");
const { chromium, firefox, webkit } = require("playwright");

const BASE = (process.env.BASE || "http://127.0.0.1:8765/web/").replace(/\/?$/, "/");
const WANT = (process.env.BROWSERS || "chromium,firefox,webkit").split(",");
const SHOTS = process.env.SHOTS ? path.resolve(process.env.SHOTS) : null;
const OUT = process.env.OUT ? path.resolve(process.env.OUT) : null;
const ENGINES = {
  chromium: () => chromium.launch({ channel: "chrome" }).catch(() => chromium.launch()),
  firefox: () => firefox.launch(),
  webkit: () => webkit.launch({ executablePath: process.env.WEBKIT_PATH || undefined }),
};
const SIZES = [["phone", { width: 375, height: 812 }], ["desktop", { width: 1280, height: 800 }]];

async function run() {
  const results = [];
  if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
  for (const name of WANT) {
    const browser = await ENGINES[name]();
    for (const [sizeName, viewport] of SIZES) {
      const ctx = await browser.newContext({ viewport, locale: "en-GB", hasTouch: sizeName === "phone" });
      const page = await ctx.newPage();
      const problems = [];
      page.on("pageerror", (e) => problems.push("page error: " + e.message));
      page.on("console", (m) => { if (m.type() === "error" && !/ERR_ABORTED|cancel/i.test(m.text())) problems.push("console error: " + m.text().slice(0, 160)); });
      page.on("requestfailed", (r) => { const why = (r.failure() || {}).errorText || ""; if (!/ABORTED|cancel/i.test(why)) problems.push("request failed (" + why + "): " + r.url().slice(-80)); });   // a load stopped by our own navigation is not an error
      page.on("response", (r) => { if (r.status() >= 400) problems.push("HTTP " + r.status() + ": " + r.url().slice(-80)); });
      const tag = name + "/" + sizeName;
      const go = (p) => page.goto(BASE + p, { waitUntil: "load" });
      const openFilters = async () => { if (!(await page.$eval("#filters", (d) => d.open))) await page.click("#filters > summary"); };
      const shot = async (file) => { if (SHOTS) await page.screenshot({ path: path.join(SHOTS, name + "-" + sizeName + "-" + file + ".jpg"), type: "jpeg", quality: 55 }); };
      async function step(label, fn) {
        const t0 = Date.now();
        try { await fn(); results.push({ tag, step: label, ok: true, ms: Date.now() - t0 }); }
        catch (e) { results.push({ tag, step: label, ok: false, error: String(e.message || e).split("\n")[0].slice(0, 220) }); }
      }
      const text = async (sel) => (await page.locator(sel).first().innerText()).replace(/\s+/g, " ").trim();
      const expect = (cond, msg) => { if (!cond) throw new Error(msg); };

      await step("Home loads with headline, countdown and nav", async () => {
        await go("index.html");
        expect((await text("h1")).includes("Atardecer"), "h1 missing");
        await page.waitForSelector(".countdown:not([hidden])", { timeout: 4000 });
        await shot("home");
      });

      await step("Scenario 1: filter, save, sign up, return, save second, My Programme with no clashes", async () => {
        await ctx.clearCookies();
        await page.evaluate(() => { try { localStorage.clear(); sessionStorage.clear(); } catch (e) { /* ignore */ } });
        await go("programme.html");
        await openFilters();   // on a phone the filter panel starts folded: a visitor taps "Filters" first
        await page.selectOption("#f-day", "day-sat"); await page.selectOption("#f-type", "workshop");
        await page.selectOption("#f-level", "beginner"); await page.selectOption("#f-role", "follow");
        expect((await text("#count")).startsWith("Showing 4 of"), "filter count: " + (await text("#count")));
        await shot("programme-filtered");
        await page.locator(".session:not([hidden]) [data-save]").first().click();
        await page.waitForURL(/login\.html/);
        expect((await text("#reason")).includes("save"), "login reason not shown");
        await page.fill("#su-name", "Test Tester"); await page.fill("#su-email", "tester@example.com"); await page.fill("#su-pass", "demo-only");
        await page.click("#signup button[type=submit]");
        await page.waitForURL(/programme\.html/);
        expect((await text("#count")).startsWith("Showing 4 of"), "filters lost after login");
        expect(await page.locator(".session:not([hidden]) [data-save][aria-pressed=true]").count() === 1, "pending save not completed");
        await page.locator(".session:not([hidden]) [data-save]").nth(2).click();
        await go("my-programme.html");
        await page.waitForSelector("#content .session");
        expect(await page.locator("#content .session").count() === 2, "expected 2 saved sessions");
        expect((await text("#content .banner")).includes("No clashes"), "clash banner: " + (await text("#content .banner")));
        await shot("my-programme");
      });

      await step("Scenario 2: Friday night socials at the club, 22:00 session, DJ page", async () => {
        await go("programme.html?day=day-fri&venue=ven-003&type=social&daypart=night");
        expect((await text("#count")).startsWith("Showing 4 of"), "count " + (await text("#count")));
        await page.locator(".session:not([hidden]) a", { hasText: "Club Night: DJ Tarek Noor" }).first().click();
        await page.waitForURL(/sessions\//);
        expect((await text("h1")).includes("Tarek"), "session h1");
        await page.locator("main a", { hasText: /^DJ Tarek Noor$/ }).first().click();
        await page.waitForURL(/performers\//);
        expect(await page.locator(".session").count() === 2, "DJ should have 2 sessions");
        await shot("performer");
      });

      await step("Scenario 6: logged out, My Programme asks to log in, log in, saved sessions are back", async () => {
        await go("my-programme.html");
        if (sizeName === "phone") await page.click(".menu-btn");
        await page.click("#logout");
        await page.waitForURL(/index\.html/);
        await go("my-programme.html");
        await page.waitForSelector("#content .empty");
        expect((await text("#content .empty")).includes("Log in to see your programme"), "login prompt missing");
        await page.click("#content .empty a.btn");
        await page.waitForURL(/login\.html/);
        await page.fill("#li-email", "tester@example.com"); await page.fill("#li-pass", "demo-only");
        await page.click("#login button[type=submit]");
        await page.waitForURL(/my-programme\.html/);
        await page.waitForSelector("#content .session");
        expect(await page.locator("#content .session").count() === 2, "saved sessions not back");
      });

      await step("Scenario 4 and 5: access facts, conduct and contact, prices, stay and travel", async () => {
        await go("practical.html#accessibility");
        for (const id of ["travel", "accommodation", "accessibility", "faq", "code-of-conduct", "privacy"]) expect(await page.locator("#" + id).count() === 1, "section missing: " + id);
        expect((await text("#accessibility")).includes("Step-free"), "no step-free fact");
        expect(await page.locator("#faq details").count() >= 12, "FAQ has fewer than 12 questions");
        expect((await page.locator("#faq").textContent()).includes("info@atardecer.example"), "contact address not in the FAQ");
        expect(await page.locator("#accommodation tbody tr").count() === 5, "accommodation rows");
        await go("venues/marea-club.html");
        expect((await text("main")).includes("Step-free"), "venue page access facts");
        await go("tickets.html");
        expect(await page.locator(".pass").count() === 4, "four passes expected");
      });

      await step("Scenario 3: search by name, open the instructor, sessions with Save", async () => {
        await go("index.html");
        if (sizeName === "phone") { await page.click(".menu-btn"); }
        await page.fill("#site-search", "marisol"); await page.press("#site-search", "Enter");
        await page.waitForURL(/search\.html/);
        await page.waitForSelector("#results .count");
        await page.locator("#results h3 a", { hasText: "Marisol" }).first().click();
        await page.waitForURL(/performers\/marisol-and-tavo/);
        expect(await page.locator(".session").count() >= 3, "expected 3 sessions");
        expect(await page.locator(".session [data-save]:not([hidden])").count() >= 3, "Save buttons missing");
      });

      await step("Search also finds Roots and FAQ", async () => {
        await go("search.html?q=requinto");
        await page.waitForSelector("#results h2");
        const heads = await page.locator("#results h2").allInnerTexts();
        expect(heads.some((h) => h.startsWith("Roots")), "no Roots group: " + heads.join("|"));
        await go("search.html?q=cloakroom");
        await page.waitForSelector("#results h2");
        expect((await page.locator("#results h2").allInnerTexts()).some((h) => h.startsWith("FAQ")), "no FAQ group");
      });

      await step("Level quiz applies the workshop filters", async () => {
        await go("programme.html");
        await page.click("#quiz summary");
        for (let i = 1; i <= 5; i++) await page.locator('input[name="q' + i + '"][value="0"]').check({ force: true });
        await page.click("#quiz-form button[type=submit]");
        await page.waitForSelector("#quiz-go");
        await page.click("#quiz-go");
        expect((await text("#count")).startsWith("Showing 13 of"), "count " + (await text("#count")));
      });

      await step("Venue map: pick a venue and a day", async () => {
        await go("venues.html");
        await page.click('.pin[data-venue="ven-003"]');
        await page.waitForSelector("#panel-ven-003.active");
        await page.selectOption("#day-ven-003", "day-sat");
        expect(await page.locator("#panel-ven-003 .map-day:not([hidden]) li").count() === 6, "Saturday list at the club should have 6 sessions");
        await shot("venue-map");
      });

      await step("Ticket checkout: validation, order, tickets, My Programme", async () => {
        await go("tickets.html?ticket=tick-group");
        expect(await page.inputValue("#co-qty") === "4", "group pass should start at 4");
        await page.click("#order-form button[type=submit]");
        expect(await page.locator("#co-ok-err:not([hidden])").count() === 1, "consent error missing");   // name and email are prefilled from the account
        await page.fill("#co-name", "Test Tester"); await page.fill("#co-email", "tester@example.com"); await page.locator("#co-ok").check({ force: true });
        await page.click("#order-form button[type=submit]");
        await page.waitForSelector("#order-confirmation:not([hidden])");
        expect(await page.locator(".ticket").count() === 4, "expected 4 demo tickets");
        await shot("order");
        await go("my-programme.html");
        await page.waitForSelector("#content .order-card");
      });

      await step("Saving an overlapping session warns at once; generated cards use <time>", async () => {
        await go("programme.html?day=day-fri");
        for (const id of ["item-001", "item-002"]) { const b = page.locator('article.session[data-id="' + id + '"] [data-save]'); if (await b.getAttribute("aria-pressed") === "true") await b.click(); }
        await page.locator('article.session[data-id="item-001"] [data-save]').click();
        await page.locator('article.session[data-id="item-002"] [data-save]').click();
        const toast = await page.locator("#toast").textContent();
        expect(/^Saved\. Clash: this overlaps .Welcome Sea Social: DJ Kiko Mar. \(12:00.13:00\)/.test(toast), "clash toast missing: " + toast);
        expect(await page.locator("p.clash").count() === 2, "expected a clash note under both cards");
        await page.locator('article.session[data-id="item-002"] [data-save]').click();
        expect(await page.locator("p.clash").count() === 0, "removing one session should clear the clash note");
        await page.locator('article.session[data-id="item-001"] [data-save]').click();
        await go("search.html?q=guitar");
        await page.waitForSelector("#results .session");
        expect(await page.locator("#results .session .when time").count() >= 2, "generated cards should use <time>");
      });

      await step("Day/Night switch keeps its choice after reload", async () => {
        await go("index.html");
        if (sizeName === "phone") await page.click(".menu-btn");
        await page.click("#theme-btn");
        expect(await page.getAttribute("html", "data-theme") === "night", "theme did not change");
        await page.reload();
        expect(await page.getAttribute("html", "data-theme") === "night", "theme not kept");
        await shot("home-night");
      });

      await step("Newsletter demo sign-up", async () => {
        await go("index.html");
        await page.fill("#nl-email", "fan@example.com"); await page.click("#newsletter button[type=submit]");
        await page.waitForFunction(() => document.getElementById("nl-msg").textContent.indexOf("Thanks") === 0);
      });

      if (sizeName === "desktop") {
        await step("Timetable view with filters", async () => {
          await go("programme.html");
          await page.click("#view-tt");
          expect(await page.locator("#tt-view").isVisible(), "timetable not visible");
          expect(await page.locator(".tt-cell").count() === 65, "expected 65 cells");
          await openFilters();
          await page.selectOption("#f-day", "day-fri");
          expect(await page.locator(".tt-day[data-day=day-sat]").isHidden(), "Saturday should be hidden");
          await shot("timetable");
        });
      } else {
        await step("Phone menu opens and closes with Escape", async () => {
          await go("index.html");
          await page.click(".menu-btn");
          expect(await page.locator("#main-nav").isVisible(), "menu not open");
          await page.keyboard.press("Escape");
          expect(await page.locator("#main-nav").isHidden(), "menu not closed");
        });
        await step("No horizontal scroll on the home and programme pages", async () => {
          for (const p of ["index.html", "programme.html", "tickets.html"]) {
            await go(p);
            const over = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
            expect(over <= 0, p + " overflows by " + over + " px");
          }
        });
      }
      if (problems.length) results.push({ tag, step: "No errors in the console or network", ok: false, error: problems.slice(0, 4).join(" | ") });
      else results.push({ tag, step: "No errors in the console or network", ok: true });
      await ctx.close();
    }
    await browser.close();
  }
  const bad = results.filter((r) => !r.ok);
  const by = {};
  results.forEach((r) => { (by[r.tag] = by[r.tag] || { ok: 0, fail: 0 })[r.ok ? "ok" : "fail"]++; });
  console.log("BASE " + BASE);
  Object.keys(by).forEach((k) => console.log("  " + k.padEnd(18) + by[k].ok + " passed, " + by[k].fail + " failed"));
  bad.forEach((r) => console.log("  FAIL [" + r.tag + "] " + r.step + ": " + r.error));
  if (OUT) fs.writeFileSync(OUT, JSON.stringify({ base: BASE, date: new Date().toISOString(), results }, null, 1));
  process.exit(bad.length ? 1 : 0);
}
run().catch((e) => { console.error(e); process.exit(2); });
