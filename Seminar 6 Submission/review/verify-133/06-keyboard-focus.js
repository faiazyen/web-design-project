const fs = require("fs");
const { SITE, launch } = require("./common");
const AXE = fs.readFileSync(require.resolve("axe-core/axe.min.js"), "utf8");
const pages = ["index", "programme", "performers", "performer-detail?id=perf01", "venues", "tickets", "practical", "free-ticket", "search", "search-results?q=neon"];
(async () => {
  const { browser, ctx } = await launch();
  const page = await ctx.newPage();
  // 0) sanity: axe really ran
  await page.goto(SITE + "programme.html"); await page.evaluate(AXE);
  const r = await page.evaluate(() => axe.run(document));
  console.log(`axe sanity on programme.html: passes=${r.passes.length} violations=${r.violations.length} incomplete=${r.incomplete.map(i => i.id + "(" + i.nodes.length + ")").join(", ") || "none"}`);

  // 1) keyboard: every focusable thing must show a focus indicator (desktop 1280 and phone 375 with menu open)
  const bad = []; let stops = 0;
  for (const [w, openMenu] of [[1280, false], [375, true]]) {
    await page.setViewportSize({ width: w, height: 900 });
    for (const p of pages) {
      await page.goto(SITE + p.replace(/^([a-z-]+)(\?.*)?$/, "$1.html$2"));
      if (openMenu) await page.click(".menu-toggle");
      await page.evaluate(() => document.activeElement && document.activeElement.blur());
      for (let i = 0; i < 70; i++) {
        await page.keyboard.press("Tab");
        const info = await page.evaluate(() => {
          const el = document.activeElement; if (!el || el === document.body) return null;
          const ind = e => { const s = getComputedStyle(e); return (s.outlineStyle !== "none" && parseFloat(s.outlineWidth) > 0) || s.boxShadow !== "none"; };
          let ok = ind(el);
          if (!ok && el.type === "radio") { const sp = el.nextElementSibling; ok = !!sp && ind(sp); }
          const r = el.getBoundingClientRect();
          return { tag: el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + (el.className && typeof el.className === "string" ? "." + el.className.split(" ")[0] : ""), text: (el.innerText || el.value || el.getAttribute("aria-label") || "").trim().slice(0, 28), ok, visible: r.width > 0 && r.height > 0 };
        });
        if (!info) break;
        stops++;
        if (!info.ok || !info.visible) bad.push(`${p}@${w}: ${info.tag} "${info.text}" indicator=${info.ok} visible=${info.visible}`);
        const first = await page.evaluate(() => document.activeElement.__seen ? true : (document.activeElement.__seen = true, false));
        if (first) break;
      }
    }
  }
  console.log(`keyboard stops checked: ${stops}; elements without a visible focus indicator: ${bad.length}`);
  [...new Set(bad)].slice(0, 12).forEach(b => console.log("  -", b));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
