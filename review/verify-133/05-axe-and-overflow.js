const fs = require("fs");
const { SITE, launch } = require("./common");
const AXE = fs.readFileSync(require.resolve("axe-core/axe.min.js"), "utf8");
const pages = ["index", "programme", "performers", "performer-detail?id=perf01", "venues", "tickets", "practical", "free-ticket", "search", "search-results?q=neon"];
(async () => {
  const { browser, ctx } = await launch();
  const page = await ctx.newPage();
  const agg = {};
  const overflow = [];
  for (const p of pages) for (const w of [320, 375, 768, 1280]) {
    await page.setViewportSize({ width: w, height: 900 });
    await page.goto(SITE + p.replace(/^([a-z-]+)(\?.*)?$/, "$1.html$2"));
    await page.waitForTimeout(150);
    if (await page.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth + 1)) overflow.push(p + "@" + w);
    if (w === 375 || w === 1280) {
      await page.evaluate(AXE);
      const r = await page.evaluate(() => axe.run(document, { runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"] } }));
      for (const v of r.violations) {
        const k = v.id + " [" + v.impact + "]";
        (agg[k] = agg[k] || { help: v.help, where: new Set(), n: 0, sample: v.nodes[0].html.slice(0, 110) });
        agg[k].where.add(p.split("?")[0] + "@" + w); agg[k].n += v.nodes.length;
      }
    }
  }
  console.log("horizontal overflow cases (320/375/768/1280, 10 pages):", overflow.length ? overflow.join(", ") : "none");
  console.log("\naxe violations (wcag2a/aa, 2.1, 2.2 AA, best-practice), aggregated:");
  if (!Object.keys(agg).length) console.log("  none");
  for (const [k, v] of Object.entries(agg)) console.log(`- ${k}: ${v.help}\n    nodes: ${v.n}; pages: ${[...v.where].join(", ")}\n    e.g. ${v.sample}`);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
