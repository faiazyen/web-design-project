const { SITE, launch } = require("./common");
(async () => {
  const { browser, ctx } = await launch();
  const page = await ctx.newPage();
  const qs = ["Neon Nectar", "nectar neon", "neon", "tickets", "ticket", "accessibility", "accessible", "River Stage", "river", "rules", "vegan", "wheelchair", "alcohol", "13:00", "Gate A", "Holešovická", "tram", "parking", "refund", "re-entry", "Friday", "Prague", "free", "giveaway", "darkwave", "Lunar Lace"];
  console.log("query".padEnd(16), "results");
  for (const q of qs) {
    await page.goto(SITE + "search-results.html?q=" + encodeURIComponent(q));
    const s = (await page.textContent("#search-results-summary")).trim();
    const first = await page.$$eval("#site-search-results h2", els => els.slice(0, 3).map(e => e.textContent.trim()).join(" | "));
    console.log(q.padEnd(16), s.replace(/“.*”/, "").padEnd(14), first);
  }
  // is there a search box in the header on desktop?
  await page.goto(SITE + "index.html");
  console.log("\nsearch input in header (desktop):", await page.locator("header input[type=search], header [role=search]").count());
  // empty query on results page
  await page.goto(SITE + "search-results.html");
  console.log("results page, no query:", (await page.textContent("#search-results-summary")).trim());
  // performers page name-only search
  await page.goto(SITE + "performers.html");
  await page.fill("#performer-search", "darkwave");
  console.log("performers page, search by genre word 'darkwave':", (await page.textContent("#performer-count")).trim());
  await page.fill("#performer-search", "nectar neon");
  console.log("performers page, 'nectar neon':", (await page.textContent("#performer-count")).trim());
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
