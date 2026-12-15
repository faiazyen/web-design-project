const { SITE, launch } = require("./common");
(async () => {
  const { browser, ctx } = await launch();
  const widths = [320, 375, 414, 599, 600, 767, 768, 820, 900, 1024, 1099, 1100, 1280, 1440];
  const rows = [];
  for (const w of widths) {
    const page = await ctx.newPage();
    await page.setViewportSize({ width: w, height: 900 });
    await page.goto(SITE + "programme.html");
    await page.waitForTimeout(250);
    const measure = () => page.evaluate(() => {
      const t = document.querySelector(".menu-toggle");
      const p = document.getElementById("site-navigation");
      const ts = getComputedStyle(t), ps = getComputedStyle(p);
      const tb = t.getBoundingClientRect();
      const toggleShown = ts.display !== "none" && ts.visibility !== "hidden" && tb.width > 0 && tb.height > 0;
      const links = [...p.querySelectorAll("a")];
      let clickable = 0;
      for (const a of links) {
        const r = a.getBoundingClientRect();
        if (r.width === 0 || r.height === 0 || ps.visibility === "hidden" || p.inert) continue;
        const el = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        if (el && (el === a || a.contains(el))) clickable++;
      }
      return { toggleShown, expanded: t.getAttribute("aria-expanded"), panelInert: p.inert, panelVisibility: ps.visibility, panelDisplay: ps.display, linksTotal: links.length, linksClickable: clickable };
    });
    const closed = await measure();
    let open = null, tabLandsInNav = null, escapeOk = null, outsideOk = null;
    if (closed.toggleShown) {
      await page.click(".menu-toggle");
      await page.waitForTimeout(500);
      open = await measure();
      await page.focus(".menu-toggle");
      await page.keyboard.press("Tab");
      tabLandsInNav = await page.evaluate(() => !!document.activeElement.closest("#site-navigation"));
      // Escape closes the menu and returns focus to the button
      await page.keyboard.press("Escape");
      await page.waitForTimeout(450);
      escapeOk = await page.evaluate(() => document.querySelector(".menu-toggle").getAttribute("aria-expanded") === "false" && document.activeElement === document.querySelector(".menu-toggle"));
      // a click outside the header closes it too
      await page.click(".menu-toggle");
      await page.waitForTimeout(350);
      await page.mouse.click(5, 880);
      await page.waitForTimeout(450);
      outsideOk = await page.evaluate(() => document.querySelector(".menu-toggle").getAttribute("aria-expanded") === "false");
    }
    rows.push({ w, closed, open, tabLandsInNav, escapeOk, outsideOk });
    await page.close();
  }
  const f = o => o ? `toggle=${o.toggleShown ? "SHOWN" : "hidden"} exp=${o.expanded} inert=${o.panelInert} vis=${o.panelVisibility} links-clickable=${o.linksClickable}/${o.linksTotal}` : "-";
  for (const r of rows) console.log(String(r.w).padStart(5), "| closed:", f(r.closed), "\n      | after click:", f(r.open), "| Tab from toggle enters nav:", r.tabLandsInNav, "| Escape closes + focus back:", r.escapeOk, "| outside click closes:", r.outsideOk);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
