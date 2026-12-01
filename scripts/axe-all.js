/* Accessibility check with axe-core (the engine behind many audit tools) on every page, in the Day and the Night look,
   plus pages in their interactive states (timetable, quiz result, map panel, order confirmation, search results, My Programme).
   Run on our own computer; Playwright and axe-core are installed outside the site.

   Usage:  NODE_PATH=<folder with node_modules> BASE=http://127.0.0.1:8765/web/ node scripts/axe-all.js
   Options: OUT=docs/evidence/axe-results.json  WIDTHS=1280,375  THEMES=day,night
   Rules: WCAG 2.0 and 2.1 A and AA, WCAG 2.2 AA (including target size) and axe best practices. Exit code 1 when there are violations. */
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");
const axe = require("axe-core");

const BASE = (process.env.BASE || "http://127.0.0.1:8765/web/").replace(/\/?$/, "/");
const OUT = process.env.OUT ? path.resolve(process.env.OUT) : null;
const WIDTHS = (process.env.WIDTHS || "1280,375").split(",").map(Number);
const THEMES = (process.env.THEMES || "day,night").split(",");
const TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"];

function pageList() {
  const root = path.join(__dirname, "..", "web");
  const out = [];
  (function walk(d, pre) {
    fs.readdirSync(d, { withFileTypes: true }).forEach((e) => {
      if (e.isDirectory() && ["css", "js", "images", "fonts"].indexOf(e.name) === -1) walk(path.join(d, e.name), pre + e.name + "/");
      else if (e.name.endsWith(".html")) out.push(pre + e.name);
    });
  })(root, "");
  return out.sort();
}

(async () => {
  const browser = await chromium.launch({ channel: "chrome" }).catch(() => chromium.launch());
  const pages = pageList();
  const rows = [];
  let runs = 0;
  for (const width of WIDTHS) {
    for (const theme of THEMES) {
      if (width === 375 && theme === "night" && !process.env.THEMES) continue;   // phone: Day only by default
      const ctx = await browser.newContext({ viewport: { width, height: 900 }, locale: "en-GB" });
      await ctx.addInitScript((t) => { try { localStorage.setItem("atardecer.theme", t); } catch (e) { /* ignore */ } }, theme);
      const page = await ctx.newPage();
      async function scan(label) {
        await page.evaluate(axe.source);
        const res = await page.evaluate((tags) => axe.run(document, { runOnly: { type: "tag", values: tags }, resultTypes: ["violations"] }), TAGS);
        runs++;
        res.violations.forEach((v) => rows.push({ page: label, width, theme, rule: v.id, impact: v.impact, count: v.nodes.length, sample: v.nodes[0].target.join(" ") + " :: " + (v.nodes[0].failureSummary || "").split("\n")[1] }));
      }
      for (const p of pages) {
        await page.goto(BASE + p, { waitUntil: "load" });
        await scan(p);
      }
      // states
      await page.goto(BASE + "search.html?q=guitar"); await page.waitForSelector("#results .count"); await scan("state: search results");
      await page.goto(BASE + "programme.html"); await page.click("#quiz summary");
      for (let i = 1; i <= 5; i++) await page.locator('input[name="q' + i + '"][value="1"]').check({ force: true });
      await page.click("#quiz-form button[type=submit]"); await page.waitForSelector("#quiz-go"); await scan("state: quiz result");
      if (width >= 900) { await page.goto(BASE + "programme.html?view=timetable"); await page.waitForSelector("#tt-view:not([hidden])"); await scan("state: timetable"); }
      await page.goto(BASE + "venues.html"); await page.click('.pin[data-venue="ven-002"]'); await scan("state: venue map panel");
      await page.goto(BASE + "login.html?reason=save"); await page.click("#signup button[type=submit]"); await scan("state: login errors");
      await page.fill("#su-name", "Ana Test"); await page.fill("#su-email", "ana@example.com"); await page.fill("#su-pass", "demo"); await page.click("#signup button[type=submit]");
      await page.waitForURL(/my-programme/); await page.waitForSelector("#content");
      await page.goto(BASE + "programme.html?day=day-sat&type=workshop&level=beginner");
      for (let i = 0; i < 3; i++) await page.locator(".session:not([hidden]) [data-save]").nth(i).click();   // two overlap: a clash
      await page.goto(BASE + "my-programme.html"); await page.waitForSelector("#content .session"); await scan("state: my programme with a clash");
      await page.goto(BASE + "tickets.html?ticket=tick-full"); await page.fill("#co-name", "Ana Test"); await page.fill("#co-email", "ana@example.com");
      await page.locator("#co-ok").check({ force: true }); await page.click("#order-form button[type=submit]"); await page.waitForSelector("#order-confirmation:not([hidden])"); await scan("state: order confirmation");
      await page.goto(BASE + "tickets.html"); await page.click("#order-form button[type=submit]"); await scan("state: checkout errors");
      await ctx.close();
    }
  }
  await browser.close();
  const byRule = {};
  rows.forEach((r) => { const k = r.rule + " (" + r.impact + ")"; byRule[k] = (byRule[k] || 0) + 1; });
  console.log("BASE " + BASE + " | scans: " + runs + " | violations: " + rows.length);
  Object.keys(byRule).forEach((k) => console.log("  " + k + ": " + byRule[k] + " page-scans"));
  rows.slice(0, 25).forEach((r) => console.log("  - " + r.page + " [" + r.width + " " + r.theme + "] " + r.rule + " x" + r.count + " " + r.sample));
  if (OUT) fs.writeFileSync(OUT, JSON.stringify({ base: BASE, date: new Date().toISOString(), scans: runs, tags: TAGS, violations: rows }, null, 1));
  process.exit(rows.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
