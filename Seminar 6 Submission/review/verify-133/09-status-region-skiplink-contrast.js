const fs = require("fs");
const { SITE, launch } = require("./common");
const AXE = fs.readFileSync(require.resolve("axe-core/axe.min.js"), "utf8");
(async () => {
  const { browser, ctx } = await launch();
  const page = await ctx.newPage();
  // 1) status message on the performers page
  await page.goto(SITE + "performers.html");
  const live = await page.evaluate(() => { const c = document.getElementById("performer-count"); const chain = []; for (let e = c; e && e !== document.body; e = e.parentElement) chain.push(e.tagName.toLowerCase() + "[role=" + (e.getAttribute("role") || "-") + ",aria-live=" + (e.getAttribute("aria-live") || "-") + "]"); return chain.join(" < "); });
  console.log("performers #performer-count ancestry:", live);
  await page.fill("#performer-search", "zzz");
  console.log("typing 'zzz' ->", (await page.textContent("#performer-count")).trim(), "| list:", (await page.textContent("#performers-list")).trim());
  // same on the programme + results pages for comparison
  await page.goto(SITE + "programme.html");
  console.log("programme #results-count: role=", await page.getAttribute("#results-count", "role"));
  // 2) skip link
  await page.goto(SITE + "index.html");
  await page.keyboard.press("Tab");
  console.log("first Tab ->", await page.evaluate(() => { const a = document.activeElement, r = a.getBoundingClientRect(); return `${a.tagName} "${a.textContent.trim()}" href=${a.getAttribute("href")} top=${Math.round(r.top)} left=${Math.round(r.left)} visible=${r.top >= 0 && r.left >= 0}`; }));
  // 3) contrast items axe could not decide: what are they and what are the numbers?
  const seen = new Set();
  for (const [p, w] of [["index", 1280], ["programme", 1280], ["performers", 1280], ["practical", 1280], ["tickets", 1280], ["venues", 1280], ["index", 375], ["programme", 375]]) {
    await page.setViewportSize({ width: w, height: 900 });
    await page.goto(SITE + p + ".html"); await page.evaluate(AXE);
    const inc = await page.evaluate(() => axe.run(document, { runOnly: ["color-contrast"] }).then(r => r.incomplete.flatMap(i => i.nodes.map(n => { const d = (n.any[0] || {}).data || {}; return { html: n.html.slice(0, 70).replace(/\s+/g, " "), msg: d.messageKey, fg: d.fgColor, bg: d.bgColor, ratio: d.contrastRatio }; }))));
    inc.forEach(x => seen.add(`${p}@${w}: ${x.html} | ${x.msg || "?"} fg=${x.fg} bg=${x.bg} ratio=${x.ratio}`));
  }
  console.log("\ncontrast items axe could not resolve (images/gradients behind text, or disabled):");
  [...seen].slice(0, 12).forEach(s => console.log(" -", s));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
