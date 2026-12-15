const fs = require("fs");
const { SITE, launch } = require("./common");
const AXE = fs.readFileSync(require.resolve("axe-core/axe.min.js"), "utf8");
(async () => {
  const { browser, ctx } = await launch();
  const page = await ctx.newPage();
  // (1) the nodes axe could not decide on the Programme page
  await page.goto(SITE + "programme.html"); await page.evaluate(AXE);
  const inc = await page.evaluate(() => axe.run(document).then(r => r.incomplete.filter(i => i.id !== "color-contrast").map(i => ({ id: i.id, help: i.help, nodes: i.nodes.map(n => n.html.slice(0, 140)) }))));
  console.log("axe 'needs review' (non-contrast) on Programme:\n" + JSON.stringify(inc, null, 1));
  // (2) Home -> "View Full Programme" really full?
  await page.goto(SITE + "index.html");
  await page.click("a.button:has-text('View Full Programme')");
  await page.waitForLoadState();
  console.log("\nHome 'View Full Programme' ->", page.url().split("/web/")[1], "|", (await page.textContent("#results-count")).trim());
  // (3) highlights on Home agree with the data?
  await page.goto(SITE + "index.html");
  const chk = await page.evaluate(() => {
    const D = window.SUMMERWAVE_DATA || null; return D ? "data present on index" : "data.js not loaded on index (home is static HTML)";
  });
  console.log(chk);
  await page.goto(SITE + "programme.html");
  const hl = await page.evaluate(() => { const D = window.SUMMERWAVE_DATA; return ["perf13", "perf37", "perf55"].map(id => { const p = D.performers.find(x => x.id === id), i = D.programme.find(x => x.performerId === id); return `${p.name} | ${p.genre} | ${i.date} ${i.startTime} | ${i.venueId}`; }); });
  console.log("data for the three Home highlights:\n  " + hl.join("\n  "));
  // (4) heading levels per page after JS
  console.log("\nheading outline (skipped levels?)");
  for (const p of ["index", "programme", "performers", "performer-detail?id=perf01", "venues", "tickets", "practical", "free-ticket", "search", "search-results?q=neon"]) {
    await page.goto(SITE + p.replace(/^([a-z-]+)(\?.*)?$/, "$1.html$2"));
    const hs = await page.$$eval("h1,h2,h3,h4", els => els.map(e => +e.tagName[1]));
    let skipped = false; for (let i = 1; i < hs.length; i++) if (hs[i] - hs[i - 1] > 1) skipped = true;
    console.log("  ", p.split("?")[0].padEnd(16), "h1:", hs.filter(x => x === 1).length, "h2:", hs.filter(x => x === 2).length, "h3:", hs.filter(x => x === 3).length, "skipped level:", skipped);
  }
  // (5) touch targets under 24x24 px (WCAG 2.2 SC 2.5.8) on phone and desktop
  for (const w of [375, 1280]) {
    await page.setViewportSize({ width: w, height: 900 });
    const small = new Set();
    for (const p of ["index", "programme", "performers", "venues", "tickets", "practical", "free-ticket", "search"]) {
      await page.goto(SITE + p + ".html");
      if (w === 375) await page.click(".menu-toggle").catch(() => {});
      const s = await page.$$eval("a,button,input,select", els => els.filter(e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== "hidden" && cs.opacity !== "0" && !e.closest("p,li.inline") && (r.width < 24 || r.height < 24); }).map(e => e.tagName.toLowerCase() + ":" + (e.innerText || e.getAttribute("aria-label") || e.id || "").trim().slice(0, 20) + " " + Math.round(e.getBoundingClientRect().width) + "x" + Math.round(e.getBoundingClientRect().height)));
      s.forEach(x => small.add(p + " " + x));
    }
    console.log(`\ntargets < 24px at ${w}px:`, small.size ? [...small].slice(0, 8).join(" ; ") : "none");
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
