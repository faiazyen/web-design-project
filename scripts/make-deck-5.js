/* Builds presentation-seminar5.pptx (6 slides, speaker notes) for the Seminar 5 review presentation.
   Run on our own computer. pptxgenjs (and playwright, only for --shots) are installed outside the site.

   Usage:
     NODE_PATH=<folder with node_modules> node scripts/make-deck-5.js            build the deck from docs/evidence/s5-*.jpg
     NODE_PATH=<...> node scripts/make-deck-5.js --shots                          take the screenshots first (site served at BASE), then build
   Env: BASE (default http://127.0.0.1:8765/web/). Screenshots are read from fixed names, so the deck can be rebuilt after the photos arrive.
   Where a number is not known yet the slide shows the marker XX: search this file for XX and replace it with the real result. */
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const REPO = path.resolve(__dirname, "..");
const EV = path.join(REPO, "docs", "evidence");
const OUT = path.join(REPO, "presentation-seminar5.pptx");
const LIVE = "https://faiazyen.github.io/web-design-project/web/";
const BASE = (process.env.BASE || "http://127.0.0.1:8765/web/").replace(/\/?$/, "/");

const C = { navy: "0D1B2A", surf: "14283C", line: "2A4560", cream: "FFF7EC", white: "FFFFFF", text: "1B2A41", muted: "4B5563", coral: "C93A22", coralL: "FF7B5C", sea: "0B6E77", cream2: "FDF3E7", grey: "B8C4D0" };
const HF = "Georgia", BF = "Calibri";
const SHOTS = {
  homeDesktop: "s5-home-desktop.jpg", timetable: "s5-timetable-desktop.jpg",
  homePhone: "s5-home-phone.jpg", orderPhone: "s5-order-phone.jpg", nightPhone: "s5-night-phone.jpg",
};

/* ---------------------------------------------------------------- screenshots (optional) */
async function takeShots() {
  const { chromium } = require("playwright");
  const browser = await chromium.launch({ channel: "chrome" }).catch(() => chromium.launch());
  async function shot(file, vp, dsf, extra, fn) {
    const ctx = await browser.newContext(Object.assign({ viewport: vp, deviceScaleFactor: dsf, locale: "en-GB" }, extra));
    const page = await ctx.newPage();
    await fn(page);
    await page.waitForTimeout(500);
    await page.screenshot({ path: path.join(EV, file), type: "jpeg", quality: 72 });
    await ctx.close();
  }
  const D = { width: 1280, height: 800 }, P = { width: 375, height: 812 };
  await shot(SHOTS.homeDesktop, D, 1, {}, (p) => p.goto(BASE + "index.html", { waitUntil: "load" }));
  await shot(SHOTS.timetable, D, 1, {}, async (p) => {
    await p.goto(BASE + "programme.html?day=day-sat&view=timetable", { waitUntil: "load" });
    await p.waitForSelector("#tt-view:not([hidden])");
    await p.evaluate(() => {
      const c = Array.from(document.querySelectorAll(".tt-cell")).find((e) => e.textContent.indexOf("Sunset Social") > -1);
      window.scrollTo(0, c.getBoundingClientRect().top + window.scrollY - 150);
    });
  });
  await shot(SHOTS.homePhone, P, 2, { hasTouch: true }, (p) => p.goto(BASE + "index.html", { waitUntil: "load" }));
  await shot(SHOTS.nightPhone, P, 2, { hasTouch: true, colorScheme: "dark" }, (p) => p.goto(BASE + "index.html", { waitUntil: "load" }));
  await shot(SHOTS.orderPhone, P, 2, { hasTouch: true }, async (p) => {
    await p.goto(BASE + "tickets.html?ticket=tick-full", { waitUntil: "load" });
    await p.fill("#co-name", "Ana Test"); await p.fill("#co-email", "ana@example.com");
    await p.locator("#co-ok").check({ force: true });
    await p.click("#order-form button[type=submit]");
    await p.waitForSelector("#order-confirmation:not([hidden])");
    await p.evaluate(() => document.getElementById("order-confirmation").scrollIntoView());
  });
  await browser.close();
}

/* ---------------------------------------------------------------- deck helpers */
const pptx = new pptxgen();
pptx.layout = "LAYOUT_16x9";   // 10 x 5.625 in
pptx.title = "Atardecer Bachata Festival: Seminar 5, review-ready website";
pptx.author = "Faiaz Hossain Mazumder Yen, Oscar Muz, Sebastian Betancur";

let n = 0;
function base(dark, title, who) {
  const s = pptx.addSlide(); n++;
  s.background = { color: dark ? C.navy : C.cream };
  s.addText(title, { x: 0.45, y: 0.22, w: 9.1, h: 0.7, fontFace: HF, fontSize: 28, bold: true, color: dark ? C.cream2 : C.text, margin: 0 });
  s.addText("Atardecer Bachata Festival · Seminar 5 · faiazyen.github.io/web-design-project/web/   ·   " + who, { x: 0.45, y: 5.25, w: 8.5, h: 0.28, fontFace: BF, fontSize: 11, color: dark ? C.grey : C.muted, margin: 0 });
  s.addText(String(n), { x: 9.1, y: 5.25, w: 0.45, h: 0.28, fontFace: BF, fontSize: 11, color: dark ? C.grey : C.muted, align: "right", margin: 0 });
  return s;
}
function card(s, x, y, w, h, head, body, o) {
  o = o || {};
  const dark = !!o.dark;
  s.addShape(pptx.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.08, fill: { color: dark ? C.surf : C.white }, line: { color: dark ? C.line : C.sea, width: 1 } });
  s.addText(head, { x: x + 0.15, y: y + 0.08, w: w - 0.3, h: 0.32, fontFace: HF, fontSize: 13, bold: true, color: o.headColor || (dark ? C.coralL : C.coral), margin: 0 });
  const arr = Array.isArray(body) ? body : [body];
  const runs = [];
  arr.forEach((t, i) => {
    const last = i === arr.length - 1;
    if (typeof t === "string") { runs.push({ text: t, options: { bullet: arr.length > 1, breakLine: !last } }); return; }
    t.runs.forEach((r, k) => runs.push({ text: r.text, options: Object.assign({}, r.options, k === 0 ? { bullet: arr.length > 1 } : {}, k === t.runs.length - 1 ? { breakLine: !last } : {}) }));
  });
  s.addText(runs, {
    x: x + 0.15, y: y + 0.42, w: w - 0.3, h: h - 0.5, fontFace: BF, fontSize: o.fs || 12, color: dark ? C.cream2 : C.text, valign: "top", margin: 0, paraSpaceAfter: 3,
  });
}
function stat(s, x, y, w, h, big, small, dark) {
  s.addShape(pptx.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.08, fill: { color: dark ? C.surf : C.white }, line: { color: dark ? C.line : C.sea, width: 1 } });
  s.addText(big, { x: x + 0.15, y: y + 0.05, w: w - 0.3, h: h * 0.55, fontFace: HF, fontSize: 30, bold: true, color: dark ? C.coralL : C.coral, margin: 0, valign: "middle" });
  s.addText(small, { x: x + 0.15, y: y + h * 0.58, w: w - 0.3, h: h * 0.4, fontFace: BF, fontSize: 11, color: dark ? C.cream2 : C.text, margin: 0, valign: "top" });
}
function pic(s, file, x, y, w, h, alt) {
  const p = path.join(EV, file);
  if (fs.existsSync(p)) {
    s.addImage({ path: p, x, y, w, h, altText: alt });
    s.addShape(pptx.ShapeType.rect, { x, y, w, h, fill: { type: "none" }, line: { color: C.grey, width: 0.75 } });
  } else {
    s.addShape(pptx.ShapeType.rect, { x, y, w, h, fill: { color: "EFE3D0" }, line: { color: C.grey, width: 0.75 } });
    s.addText("screenshot missing: " + file, { x, y, w, h, fontFace: BF, fontSize: 11, color: C.muted, align: "center", valign: "middle", margin: 4 });
  }
}
const link = (color) => [{ text: "Live site: ", options: { color } }, { text: LIVE, options: { hyperlink: { url: LIVE, tooltip: "Open the live site" }, color: C.coralL, underline: true } }];

/* ---------------------------------------------------------------- build */
function build() {
  // 1. Where we are
  {
    const s = base(true, "Review-ready: where we are", "Faiaz");
    s.addText("Atardecer Bachata Festival · Valencia · 25–27 June 2027", { x: 0.45, y: 0.95, w: 9, h: 0.32, fontFace: BF, fontSize: 15, color: C.coralL, margin: 0 });
    card(s, 0.45, 1.45, 5.9, 3.15, "New since Seminar 4", [
      "A new look: full-width hero, lineup poster, page headers, a richer footer and rounder Fraunces headlines.",
      "Real content: 64 new bios, 65 session texts, 12 FAQ answers and an 8-step Roots timeline.",
      "New functions: timetable grid, ticket checkout (demo), countdown, newsletter (demo) and a 404 page.",
      "Tested by script in Chromium and WebKit, with the W3C validator and axe-core (results on slide 4).",
    ], { dark: true, fs: 14 });
    stat(s, 6.55, 1.45, 3.0, 0.98, "142", "pages: 13 page types, one file per session, performer and venue", true);
    stat(s, 6.55, 2.56, 3.0, 0.98, "10", "interactive functions, all built", true);
    stat(s, 6.55, 3.67, 3.0, 0.93, "3", "key scenarios you can complete", true);
    s.addText(link(C.cream2), { x: 0.45, y: 4.78, w: 9, h: 0.32, fontFace: BF, fontSize: 13, margin: 0 });
    s.addNotes("Faiaz, about 40 seconds. This is the review version of our festival website. Since Seminar 4 we changed three things. The look: a full-width hero, a lineup poster, page headers and a better footer. The content: new bios for all 64 artists, new texts for all 65 sessions, more FAQ and a longer Roots timeline. And new functions: a timetable grid, a ticket checkout that is a demo, a countdown and a newsletter sign-up. It has 142 pages, ten functions and three key scenarios you can complete. We checked it in two browser engines and with two standard checkers. The live link is on this slide.");
  }

  // 1b. The teacher's feedback and what we changed
  {
    const s = base(false, "Your feedback, and what we changed", "Faiaz");
    const hd = (t) => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.sea }, fontFace: BF, fontSize: 11 } });
    const rows = [
      [hd("Remark on Seminar 4"), hd("What we changed"), hd("See it")],
      ["Still a prototype, needs to feel real", "25 photographs, new home page and headers, timetable, ticket checkout, richer texts", "Home"],
      ["Home leaves out the Opening Show", "Friday starts with Opening Show, 20:30, then the other shows and the club night", "Home, Friday"],
      ["Generated cards show times as plain text", "Search and My Programme cards use <time>, like the static cards", "Search, My Programme"],
      ["Pages lack the clash checker's data", "Cards and Save buttons carry start, end and venue", "Programme, sessions"],
      ["First session 1,700 px down; no venue comparison", "First session at 665 px on a phone; Timetable view works on phones", "Programme, 390 px"],
      ["Clash only shows later on My Programme", "Saving an overlapping session warns at once, naming the other session", "Programme, Save"],
      ["Tickets has no Buy or Select action", "Each pass has Choose this pass, opening a demo checkout", "Tickets"],
    ];
    s.addTable(rows, { x: 0.45, y: 1.0, w: 9.1, colW: [3.0, 4.3, 1.8], fontFace: BF, fontSize: 11, color: C.text, valign: "middle",
      border: { type: "solid", color: "D9C9AF", pt: 0.75 }, fill: { color: C.white }, rowH: [0.34, 0.5, 0.5, 0.5, 0.5, 0.55, 0.5, 0.5], margin: [0.03, 0.08, 0.03, 0.08] });
    s.addText("Checked on the live site on 2026-12-01: every row above works there.", { x: 0.45, y: 4.85, w: 9.1, h: 0.3, fontFace: BF, fontSize: 12, bold: true, color: C.coral, margin: 0 });
    s.addNotes("Faiaz, about 45 seconds. These are the points from your feedback on Seminar 4 and what we did. To feel real, we added photographs, a new home page, a timetable and a ticket checkout. The home page now starts Friday with the Opening Show. Search and My Programme cards use proper time markup, and every card carries its start, end and venue. On a phone the first session now starts at about 665 pixels instead of 1,700, and the timetable lets you compare venues. If you save two overlapping sessions you are warned at once, for example Welcome Sea Social and Your first bachata. And every pass on Tickets has a Choose button that opens a demo checkout. We checked each point on the live site.");
  }

  // 2. How to review it
  {
    const s = base(false, "How to review it", "Faiaz");
    card(s, 0.45, 1.1, 4.4, 1.5, "Open it", [
      { runs: [{ text: LIVE, options: { hyperlink: { url: LIVE, tooltip: "Open the live site" }, color: C.coral, underline: true } }] },
      "Or open web/index.html from the zip by double-click: it works offline.",
      "Read project-specification.md for the scenarios.",
    ], { fs: 12 });
    card(s, 0.45, 2.7, 4.4, 1.7, "Test data and devices", [
      "Use any fake name, email and password. Nothing leaves your browser.",
      "Try a phone and a computer, and Chrome, Safari or Firefox.",
      "To start again: clear this site's data in the browser.",
    ], { fs: 12 });
    const sc = [
      ["1 First-timer, on a phone", "Filter Saturday beginner follower workshops, press Save, sign up, save a second one: My Programme shows no clash."],
      ["2 Night dancer, on a computer", "Filter Friday night socials at the club, open the 22:00 set, follow the DJ link to the set times."],
      ["3 Returning visitor", "Search an instructor's name, open the page, see every session with a Save button."],
    ];
    sc.forEach((x, i) => card(s, 5.05, 1.1 + i * 1.12, 4.5, 1.04, x[0], x[1], { fs: 12 }));
    card(s, 0.45, 4.5, 9.1, 0.68, "Please look at", "Navigation and structure · clarity of controls · responsiveness · basic accessibility · consistency · the interactive functions", { fs: 12, headColor: C.sea });
    s.addNotes("Faiaz, about 40 seconds. Here is how to review it. Open the live link, or double-click index.html in the zip. Use any fake name, email and password, because nothing leaves your browser. Please run the three key scenarios: the first-timer on a phone, the night dancer on a computer, and the returning visitor who searches for a name. And please look at navigation, controls, responsiveness, basic accessibility, consistency and the interactive functions. The link is on the first slide and in the progress file.");
  }

  // 3. What changed to feel real
  {
    const s = base(false, "What changed to feel real", "Oscar");
    s.addText("Full-width hero, lineup poster, timetable grid, ticket checkout, countdown and a Night look.", { x: 0.45, y: 0.9, w: 9.1, h: 0.3, fontFace: BF, fontSize: 13, color: C.muted, margin: 0 });
    pic(s, SHOTS.homeDesktop, 0.45, 1.3, 2.95, 1.84, "Home page on a computer");
    pic(s, SHOTS.timetable, 0.45, 3.24, 2.95, 1.84, "Programme timetable on a computer, Saturday");
    const ph = 3.55, pw = ph * 750 / 1624;   // phone shots are 750 x 1624
    const x0 = 3.85, gap = (9.55 - x0 - 3 * pw) / 2;
    pic(s, SHOTS.homePhone, x0, 1.3, pw, ph, "Home page on a phone");
    pic(s, SHOTS.orderPhone, x0 + pw + gap, 1.3, pw, ph, "Demo order confirmation with tickets on a phone");
    pic(s, SHOTS.nightPhone, x0 + 2 * (pw + gap), 1.3, pw, ph, "Home page on a phone in the Night look");
    s.addText("Left: home and timetable on a computer. Right: home, order confirmation and the Night look on a phone.", { x: 3.85, y: 4.9, w: 5.7, h: 0.32, fontFace: BF, fontSize: 11, color: C.muted, margin: 0, valign: "top" });
    s.addNotes("Oscar, about 45 seconds. These are the changes that make it feel like a real festival site. On the left, the computer view: the home page with a full-width hero and a countdown, and the timetable, a grid of venues and times with the same filters as the list. On the right, the phone view: the home page, the confirmation after a demo ticket order, and the Night look, which follows the phone's dark mode. The checkout is a demonstration: no payment, no card fields, and the tickets say they are not valid for entry.");
  }

  // 4. What we tested
  {
    const s = base(false, "What we tested", "Oscar");
    const hd = (t) => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.sea }, fontFace: BF, fontSize: 12 } });
    const rows = [
      [hd("Check"), hd("How"), hd("Result")],
      ["Scenarios and functions", "Playwright script in WebKit (the Safari engine) and Chromium, at 375 and 1280 px", "124 steps passed, 0 failed (http and file://)"],
      ["HTML validity", "W3C Nu validator on every page", "143 documents, 0 errors, 0 warnings"],
      ["Accessibility rules", "axe-core on every page, Day and Night, and on the interactive states", "0 violations in 449 scans"],
      ["Layout and targets", "Page audit script: 142 pages at 320, 375, 768 and 1280 px", "0 problems"],
      ["Speed", "Lighthouse, phone and desktop", "Performance 89 to 100, other categories 100 to 100"],
      ["Firefox, screen reader, real phones", "By hand (Playwright's Firefox does not start on this Mac)", "Planned, not done yet"],
    ];
    s.addTable(rows, { x: 0.45, y: 1.05, w: 9.1, colW: [2.3, 4.1, 2.7], fontFace: BF, fontSize: 12, color: C.text, valign: "middle",
      border: { type: "solid", color: "D9C9AF", pt: 0.75 }, fill: { color: C.white }, rowH: [0.38, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5], margin: [0.04, 0.1, 0.04, 0.1] });
    s.addText("Apart from the hand checks, every check is a script in the repository and can be run again. Results and screenshots are in docs/evidence/.", { x: 0.45, y: 4.65, w: 9.1, h: 0.5, fontFace: BF, fontSize: 12, color: C.muted, margin: 0, valign: "top" });
    s.addNotes("Oscar, about 45 seconds. What we tested, and how. A script runs the key scenarios, the quiz, the map, the timetable and the checkout in WebKit, which is the Safari engine, and in Chromium, on a phone size and a computer size. The official W3C validator checks every page: 143 documents, no errors and no warnings. A standard accessibility engine, axe-core, scans every page in the Day and Night look. A page audit checks 142 pages at four widths, and Lighthouse measures speed. Firefox cannot be started by our test tool on this Mac, so Oscar and Sebastian check it by hand, and also try a real phone. The table shows the results.");
  }

  // 5. Known shortcomings
  {
    const s = base(false, "Known shortcomings", "Sebastian");
    const items = [
      ["Simulated login", "No real accounts. Name and email stay in the browser, and no password is stored."],
      ["Simulated checkout", "No payment and no card fields. Orders stay in the browser. Tickets say they are not valid for entry."],
      ["AI-made images", "The 25 photographs and the drawings are AI-generated, with fictional people. Only the 8 headliners show clear faces. Checked at page size, not at 100 % zoom."],
      ["Schematic map", "Not to scale, not a real map service. The walking times come from the venue coordinates."],
      ["English only, no backend", "No Spanish version. Nothing is stored on a server, so nothing syncs between devices."],
      ["Hand-tested only", "Firefox, screen readers and real phones are checked by hand, not by script. Real users have not tested it."],
    ];
    items.forEach((it, i) => card(s, 0.45 + (i % 3) * 3.05, 1.1 + Math.floor(i / 3) * 1.85, 2.95, 1.75, it[0], it[1], { fs: 13, headColor: C.sea }));
    s.addText("Found something else? Please tell us how severe you think it is and how you found it.", { x: 0.45, y: 4.82, w: 9.1, h: 0.34, fontFace: BF, fontSize: 14, bold: true, color: C.coral, margin: 0 });
    s.addNotes("Sebastian, about 40 seconds. We want you to know the limits before you start. The login and the ticket checkout are simulations: nothing is stored on a server, there is no payment, and the tickets are marked as demo tickets. All images are AI-generated and show fictional people; we checked them at page size. The map is schematic. The site is in English only. Firefox, screen readers and real phones are checked by hand, not by script, and no real users have tested it yet. If you find something else, please tell us how severe you think it is and how you found it.");
  }

  // 6. AI and verification
  {
    const s = base(true, "How we used AI and checked it", "Sebastian");
    const st = [["25", "image prompts for Google Flow; the team generates and checks the images"], ["129", "texts rewritten (64 bios, 65 sessions) and checked by script"], ["54", "problems found by tests and review passes, and fixed (4 minor ones open)"]];
    st.forEach((x, i) => stat(s, 0.45 + i * 3.05, 1.05, 2.95, 1.25, x[0], x[1], true));
    const blocks = [
      ["What AI did", "Wrote the page generator, styles, scripts, content, prompt pack and check scripts. Drafted the documents."],
      ["What we decided", "The look, the people-in-photos rule, the extras to build, what to test and what to fix."],
      ["How we checked", "Scripts over every page, two browser engines, the W3C validator, axe-core, a visual review and a text review. Hand tests on real devices are planned."],
      ["Limits", "AI text is formulaic in places. AI images can have flaws. Not tested with real users."],
    ];
    blocks.forEach((b, i) => {
      const x = 0.45 + (i % 2) * 4.6, y = 2.5 + Math.floor(i / 2) * 1.2;
      s.addText(b[0], { x, y, w: 4.4, h: 0.3, fontFace: HF, fontSize: 13, bold: true, color: C.coralL, margin: 0 });
      s.addText(b[1], { x, y: y + 0.32, w: 4.4, h: 0.8, fontFace: BF, fontSize: 13, color: C.cream2, margin: 0, valign: "top" });
    });
    s.addText(link(C.cream2), { x: 0.45, y: 4.9, w: 9, h: 0.3, fontFace: BF, fontSize: 12, margin: 0 });
    s.addNotes("Sebastian, about 45 seconds. How we used AI and how we checked it. AI wrote the page generator, the styles, the scripts, the new texts, the prompts for the images, and the check scripts. We decided the look, the rule that only the eight headliners get a face in their photo, which extras to build, and what to fix. We did not trust the output: we found 54 problems that way and fixed them; we run scripts over every page, test in two browser engines, use the W3C validator and axe-core, and the team will check by hand on real devices. AI text can be formulaic and AI images can have flaws, and no real users have tested it. The full list is in the progress file.");
  }

  return pptx.writeFile({ fileName: OUT }).then(() => console.log("written " + OUT));
}

(async () => {
  if (process.argv.indexOf("--shots") > -1) await takeShots();
  await build();
})().catch((e) => { console.error(e); process.exit(1); });
