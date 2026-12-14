const { SITE, launch } = require("./common");
(async () => {
  const { browser, ctx } = await launch({ javaScriptEnabled: false });
  const page = await ctx.newPage();
  for (const [p, sel] of [["performers.html", "#performers-list"], ["programme.html", "#programme-list"], ["performer-detail.html?id=perf01", "main"], ["search-results.html?q=neon", "#site-search-results"], ["index.html", "main"]]) {
    await page.setViewportSize({ width: 1280, height: 900 });
    await page.goto(SITE + p);
    const t = (await page.innerText("main")).replace(/\s+/g, " ").trim();
    console.log(`[no JS, 1280] ${p}: ${t.length} chars of text in <main>; mentions 'Loading': ${/Loading/i.test(t)}; list container text length: ${(await page.innerText(sel)).trim().length}`);
  }
  await page.setViewportSize({ width: 375, height: 800 });
  await page.goto(SITE + "index.html");
  const m = await page.evaluate(() => { const p = document.getElementById("site-navigation"), s = getComputedStyle(p); const t = document.querySelector(".menu-toggle"); return { toggleVisible: getComputedStyle(t).display !== "none", panelVisibility: s.visibility, panelMaxHeight: s.maxHeight, inert: p.inert }; });
  console.log("[no JS, 375] nav:", JSON.stringify(m));
  await page.click(".menu-toggle").catch(() => {});
  const m2 = await page.evaluate(() => getComputedStyle(document.getElementById("site-navigation")).visibility);
  console.log("[no JS, 375] after clicking Menu, nav panel visibility:", m2);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
