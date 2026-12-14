const { SITE, launch } = require("./common");
(async () => {
  const { browser, ctx } = await launch();
  const page = await ctx.newPage();
  for (const w of [375, 1280]) {
    await page.setViewportSize({ width: w, height: 900 });
    const res = {};
    for (const p of ["index", "programme", "performers", "venues", "tickets", "practical", "free-ticket", "search"]) {
      await page.goto(SITE + p + ".html");
      if (w === 375) await page.click(".menu-toggle").catch(() => {});
      await page.waitForTimeout(100);
      const fails = await page.evaluate(() => {
        const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none"; };
        const els = [...document.querySelectorAll("a,button,input:not([type=hidden]),select,textarea,summary")].filter(vis).filter(e => !e.closest("[inert]"));
        // radios are visually hidden; their <label> is the real target
        const boxes = els.map(e => { const t = e.matches("input[type=radio],input[type=checkbox]") && e.closest("label") ? e.closest("label") : e; const r = t.getBoundingClientRect(); return { e, t, r, inline: !!e.closest("p, li") && getComputedStyle(e).display === "inline" }; });
        const small = boxes.filter(b => (b.r.width < 24 || b.r.height < 24) && !b.inline);
        const fails = [];
        for (const s of small) {
          const cx = s.r.left + s.r.width / 2, cy = s.r.top + s.r.height / 2;
          let hit = null;
          for (const o of boxes) {
            if (o === s || o.t === s.t) continue;
            // circle (r=12) vs rectangle
            const dx = Math.max(o.r.left - cx, 0, cx - o.r.right), dy = Math.max(o.r.top - cy, 0, cy - o.r.bottom);
            if (Math.hypot(dx, dy) < 12) { hit = o; break; }
          }
          if (hit) fails.push((s.e.innerText || s.e.getAttribute("aria-label") || "").trim().slice(0, 22) + " " + Math.round(s.r.width) + "x" + Math.round(s.r.height));
        }
        return { undersized: small.length, failing: fails };
      });
      res[p] = fails;
    }
    console.log(`\n== ${w}px: undersized targets and those that ALSO fail the 24px spacing exception ==`);
    for (const [p, f] of Object.entries(res)) console.log(p.padEnd(12), "undersized:", String(f.undersized).padStart(2), "| failing spacing exception:", f.failing.length, f.failing.slice(0, 4).join(" ; "));
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
