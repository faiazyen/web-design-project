/* Runs the page audit (scripts/audit-pages.js) in Chromium at four widths and writes a short text report.
   The audit checks every page: one h1, no skipped headings, labelled controls, no horizontal overflow, touch targets of 44 px,
   alt text, JSON-LD, title, description, canonical, Open Graph, landmarks, text size, no external links.
   Run on our own computer; Playwright is installed outside the site.

   Usage:  NODE_PATH=<folder with node_modules> BASE=http://127.0.0.1:8765/web/ OUT=docs/evidence/page-audit-seminar5.txt node scripts/run-audit.js
   Options: WIDTHS=320,375,768,1280   Exit code 1 when there are problems. */
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const BASE = (process.env.BASE || "http://127.0.0.1:8765/web/").replace(/\/?$/, "/");
const WIDTHS = (process.env.WIDTHS || "320,375,768,1280").split(",").map(Number);
const OUT = process.env.OUT ? path.resolve(process.env.OUT) : null;
const SOURCE = fs.readFileSync(path.join(__dirname, "audit-pages.js"), "utf8");

(async () => {
  const browser = await chromium.launch({ channel: "chrome" }).catch(() => chromium.launch());
  const page = await (await browser.newContext({ viewport: { width: 1280, height: 900 }, locale: "en-GB" })).newPage();
  await page.goto(BASE + "index.html", { waitUntil: "load" });
  await page.evaluate(SOURCE);
  const lines = ["Page audit of " + BASE, "Date: " + new Date().toISOString().slice(0, 10), ""];
  let total = 0;
  for (const w of WIDTHS) {
    const res = await page.evaluate((width) => window.runAudit(width), w);
    total += res.problems.length;
    lines.push("Width " + w + " px: " + res.pages + " pages, " + res.problems.length + " problems");
    res.problems.slice(0, 40).forEach((p) => lines.push("  - " + p));
    console.log("width " + w + ": " + res.pages + " pages, " + res.problems.length + " problems");
  }
  lines.push("", total ? "FAIL: " + total + " problems in total" : "PASS: 0 problems at all widths");
  await browser.close();
  if (OUT) fs.writeFileSync(OUT, lines.join("\n") + "\n");
  console.log(lines.slice(-1)[0]);
  process.exit(total ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
