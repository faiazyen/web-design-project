const { SITE, launch } = require("./common");
(async () => {
  const { browser, ctx } = await launch();
  const page = await ctx.newPage();
  await page.goto(SITE + "programme.html");
  // independent check straight from the site's own data, using the same filter rule as app.js
  const res = await page.evaluate(() => {
    const D = window.SUMMERWAVE_DATA;
    const perf = id => D.performers.find(p => p.id === id);
    const days = ["2027-07-16", "2027-07-17", "2027-07-18", "all"];
    const stages = ["all", ...D.venues.map(v => v.id)];
    const genres = ["all", ...new Set(D.performers.map(p => p.genre))];
    let min = 1e9, minCombo = "", empties = [], n = 0;
    for (const d of days) for (const s of stages) for (const g of genres) {
      n++;
      const c = D.programme.filter(i => (d === "all" || i.date === d) && (s === "all" || i.venueId === s) && (g === "all" || (perf(i.performerId) || {}).genre === g)).length;
      if (c < min) { min = c; minCombo = d + "/" + s + "/" + g; }
      if (c === 0) empties.push(d + "/" + s + "/" + g);
    }
    // is every genre offered in the <select> equal to the real genres?
    const selGenres = [...document.querySelectorAll("#genre-filter option")].map(o => o.value).filter(v => v !== "all");
    return { combos: n, empties, min, minCombo, genres: genres.slice(1), selGenres, perDay: days.slice(0, 3).map(d => D.programme.filter(i => i.date === d).length), performers: D.performers.length, programme: D.programme.length };
  });
  console.log(JSON.stringify(res, null, 1));
  // the empty-state branch can only appear if some combination is empty
  await page.setViewportSize({ width: 375, height: 800 });
  await page.goto(SITE + "programme.html");
  console.log("results-count role/aria-live:", await page.$eval("#results-count", e => e.getAttribute("role") + "/" + (e.getAttribute("aria-live") || "-")));
  console.log("at 375: horizontal overflow:", await page.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth));
  console.log("first card top (px) at 375x800 (Programme, Friday):", await page.evaluate(() => Math.round(document.querySelector(".schedule-card").getBoundingClientRect().top)));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
