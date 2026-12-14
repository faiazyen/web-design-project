/* Builds review/presentation-seminar6.pptx (6 slides, speaker notes) for the Seminar 6 review presentation.
   The numbers on the slides come from review/review.md and review/review-audit-133.md (checked by the scripts in review/verify-133/).
   Run on our own computer. pptxgenjs, react, react-dom, react-icons and sharp are installed outside the site.

   Usage:
     NODE_PATH=<node_modules with pptxgenjs>:<node_modules with react, react-dom, react-icons, sharp> \
     APPLY_THEME=<path to apply_theme.js of the pptx skill> node scripts/make-deck-6.js

   apply_theme.js writes the theme colours into the file (pptxgenjs cannot). Without it the colours of the layouts fall back to
   Office's stock palette, so the script stops with an error if APPLY_THEME is not set. Icons and the cropped screenshot need
   react-icons and sharp; without them the slides fall back to numbered circles and the full screenshot. */
"use strict";
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const REPO = path.resolve(__dirname, "..");
const EV = path.join(REPO, "review", "evidence-133");
const OUT = path.join(REPO, "review", "presentation-seminar6.pptx");
if (!process.env.APPLY_THEME || !fs.existsSync(process.env.APPLY_THEME)) {
  console.error("Set APPLY_THEME to the path of apply_theme.js (pptx skill). Nothing was written.");
  process.exit(1);
}
const { applyTheme } = require(process.env.APPLY_THEME);

const THEME = {
  name: "Review 133",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B2A41", lt1: "FFFFFF", dk2: "0D1B2A", lt2: "EEF3F8",
    accent1: "C93A22", accent2: "0B6E77", accent3: "FF7B5C", accent4: "F2C14E", accent5: "5B7083", accent6: "B8C4D0",
    hlink: "0B6E77", folHlink: "5B7083",
  },
};
const FOOT = "Review of Project 133 · Seminar 6 · CZU Web Design";
const HEAD = "+mj-lt";   // the theme's heading font, for big numbers

/* ---------------------------------------------------------------- optional helpers: icons and a cropped screenshot */
let sharp = null, React = null, ReactDOMServer = null, FA = null;
try {
  sharp = require("sharp"); React = require("react"); ReactDOMServer = require("react-dom/server"); FA = require("react-icons/fa");
} catch (e) { console.warn("Icons and cropping are off (" + e.message.split("\n")[0] + "). Using numbered circles."); }
async function iconPng(name, hex) {
  if (!sharp || !FA || !FA[name]) return null;
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(FA[name], { color: "#" + hex, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}
async function cropPng(file, box) {
  if (!sharp) return null;
  const buf = await sharp(file).extract(box).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

/* ---------------------------------------------------------------- the deck */
(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";   // 10 x 5.625 in
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = "Review of Project 133: Summerwave Festival 2027 (Seminar 6)";
  pres.author = "Faiaz Hossain Mazumder Yen, Oscar Muz, Sebastian Betancur";
  pres.subject = "Cross-review of the assigned project, Seminar 6";
  const C = pres.SchemeColor;
  const SHAPE = pres.ShapeType;

  // layouts: the frame of each slide type. Footer text and slide number live here, not on the slides.
  const titleBox = (color, size) => ({ placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.28, w: 9.0, h: 0.7, fontSize: size, bold: true, color, margin: 0, valign: "middle", align: "left" }, text: "" } });
  const footer = (color) => ({ text: { text: FOOT, options: { x: 0.5, y: 5.2, w: 6.5, h: 0.28, fontSize: 10, color, margin: 0, valign: "middle" } } });
  pres.defineSlideMaster({
    title: "TITLE", background: { color: C.text2 },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.5, y: 1.2, w: 9.0, h: 0.95, fontSize: 44, bold: true, color: C.background1, margin: 0, valign: "middle", align: "left" }, text: "" } }],
  });
  pres.defineSlideMaster({
    title: "LIGHT", background: { color: C.background2 },
    objects: [titleBox(C.text2, 32), footer(C.accent5)],
    slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.28, fontSize: 10, color: C.accent5, align: "right" },
  });
  pres.defineSlideMaster({
    title: "DARK", background: { color: C.text2 },
    objects: [titleBox(C.background1, 32), footer(C.accent6)],
    slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.28, fontSize: 10, color: C.accent6, align: "right" },
  });

  // small building blocks (fresh option objects on every call: pptxgenjs changes them in place)
  const card = (s, name, x, y, w, h, dark) => s.addShape(SHAPE.roundRect, {
    x, y, w, h, rectRadius: 0.08, objectName: name,
    fill: dark ? { color: C.background1, transparency: 90 } : { color: C.background1 },
    line: dark ? { color: C.accent5, width: 0.75 } : { color: C.accent6, width: 0.75 },
  });
  const text = (s, name, t, o) => s.addText(t, Object.assign({ isTextBox: true, margin: 0, valign: "top", objectName: name }, o));
  const chip = (s, name, label, x, y, w, kind) => {
    const fill = kind === "major" ? C.accent3 : kind === "critical" ? C.accent1 : C.accent4;
    s.addText(label, { isTextBox: true, shape: SHAPE.roundRect, rectRadius: 0.07, objectName: name, x, y, w, h: 0.3, fill: { color: fill }, color: kind === "critical" ? C.background1 : C.text2, fontSize: 11, bold: true, align: "center", valign: "middle", margin: 0 });
  };
  const dot = async (s, name, x, y, d, iconName, fallback, fillColor, iconHex) => {
    s.addShape(SHAPE.ellipse, { x, y, w: d, h: d, fill: { color: fillColor }, line: { color: fillColor, width: 0.25 }, objectName: name + " circle" });
    const png = await iconPng(iconName, iconHex);
    if (png) s.addImage({ data: png, x: x + d * 0.24, y: y + d * 0.24, w: d * 0.52, h: d * 0.52, altText: "", objectName: name + " icon" });
    else text(s, name + " number", fallback, { x, y, w: d, h: d, fontSize: 14, bold: true, color: C.background1, align: "center", valign: "middle" });
  };
  const notes = [];
  const addNotes = (s, t) => { s.addNotes(t); notes.push(t); };

  /* ---- 1. title slide */
  pres.addSection({ title: "Opening" });
  {
    const s = pres.addSlide({ masterName: "TITLE", sectionTitle: "Opening" });
    text(s, "Eyebrow", "SEMINAR 6 · CROSS-REVIEW", { x: 0.5, y: 0.8, w: 6, h: 0.3, fontSize: 12, bold: true, color: C.accent3, charSpacing: 3 });
    s.addText("Review of Project 133", { placeholder: "title" });
    text(s, "Subtitle", "Summerwave Festival 2027, Prague", { x: 0.5, y: 2.2, w: 9, h: 0.45, fontSize: 22, color: C.accent6 });
    text(s, "Reviewers", "Faiaz Hossain Mazumder Yen · Oscar Muz · Sebastian Betancur", { x: 0.5, y: 2.75, w: 9, h: 0.3, fontSize: 14, color: C.background1 });
    const stats = [["11", "findings in total", C.background1], ["1", "major: the search", C.accent3], ["0", "critical problems", C.accent4]];
    stats.forEach((st, i) => {
      const x = 0.5 + i * 3.1;
      card(s, "Stat card " + (i + 1), x, 3.45, 2.8, 1.35, true);
      text(s, "Stat number " + (i + 1), st[0], { x: x + 0.25, y: 3.55, w: 2.3, h: 0.75, fontSize: 44, bold: true, fontFace: HEAD, color: st[2], valign: "middle" });
      text(s, "Stat label " + (i + 1), st[1], { x: x + 0.25, y: 4.3, w: 2.3, h: 0.35, fontSize: 14, color: C.background1 });
    });
    addNotes(s, "Faiaz, about 20 seconds. We reviewed the website of Project 133, the Summerwave Festival 2027 in Prague. In one sentence: the site works well. We found no critical problem, one major problem and ten minor ones. Next: how we reviewed it, the four findings that matter most, and how we used AI.");
  }

  /* ---- 2. method */
  pres.addSection({ title: "Method" });
  {
    const s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Method" });
    s.addText("How we reviewed it", { placeholder: "title" });
    const methods = [
      ["FaListUl", "1", "Cognitive walkthrough", "Two key scenarios, four questions per step"],
      ["FaSearch", "2", "Nielsen's 10 heuristics", "On all 10 pages of the site"],
      ["FaUniversalAccess", "3", "WCAG 2.2 AA check", [{ text: "Keyboard, focus, labels,", options: { breakLine: true } }, { text: "and an axe-core scan" }]],
      ["FaMobileAlt", "4", "Responsive check", "320 to 1280 px; the menu at 14 widths"],
    ];
    for (let i = 0; i < methods.length; i++) {
      const m = methods[i], x = 0.5 + (i % 2) * 2.95, y = 1.2 + Math.floor(i / 2) * 1.85;
      card(s, "Method card " + m[1], x, y, 2.75, 1.65, false);
      await dot(s, "Method " + m[1], x + 0.18, y + 0.18, 0.5, m[0], m[1], C.accent2, "FFFFFF");
      text(s, "Method title " + m[1], m[2], { x: x + 0.8, y: y + 0.18, w: 1.85, h: 0.5, fontSize: 14, bold: true, color: C.text2, valign: "middle" });
      text(s, "Method text " + m[1], m[3], { x: x + 0.18, y: y + 0.85, w: 2.4, h: 0.7, fontSize: 14, color: C.text1 });
    }
    // right column: scenarios and the severity scale
    s.addShape(SHAPE.roundRect, { x: 6.5, y: 1.2, w: 3.0, h: 1.65, rectRadius: 0.08, fill: { color: C.text2 }, line: { color: C.text2, width: 0.25 }, objectName: "Scenarios card" });
    text(s, "Scenarios title", "Two scenarios walked", { x: 6.68, y: 1.32, w: 2.65, h: 0.3, fontSize: 14, bold: true, color: C.accent3 });
    text(s, "Scenarios text", [
      { text: "1 Find a performer", options: { breakLine: true } },
      { text: "2 Compare tickets, enter the giveaway", options: { breakLine: true } },
      { text: "Both done on laptop and phone" },
    ], { x: 6.68, y: 1.68, w: 2.65, h: 1.1, fontSize: 14, color: C.background1, paraSpaceAfter: 3 });
    card(s, "Severity card", 6.5, 3.05, 3.0, 1.85, false);
    text(s, "Severity title", "Severity scale", { x: 6.68, y: 3.15, w: 2.65, h: 0.3, fontSize: 14, bold: true, color: C.text2 });
    [["critical", "CRITICAL", "blocks a key scenario"], ["major", "MAJOR", "real difficulty, workaround exists"], ["minor", "MINOR", "small inconvenience, polish"]].forEach((r, i) => {
      const y = 3.55 + i * 0.44;
      chip(s, "Severity chip " + r[1], r[1], 6.68, y, 0.9, r[0]);
      text(s, "Severity text " + r[1], r[2], { x: 7.7, y, w: 1.7, h: 0.4, fontSize: 12, color: C.text1, valign: "middle" });
    });
    addNotes(s, "Faiaz, about 35 seconds. We used four methods. First, a cognitive walkthrough of two key scenarios from their own specification: finding a performer, and comparing tickets and entering the giveaway. We did both on a laptop and on a phone. Second, Nielsen's ten heuristics on all ten pages. Third, an accessibility check against WCAG 2.2 level AA, by keyboard and with the axe-core tool. Fourth, a responsive check at four widths, and at fourteen widths for the menu. For severity: critical blocks a key scenario, major causes real difficulty but has a workaround, minor is a small inconvenience or polish.");
  }

  /* ---- 3. finding F-01 */
  pres.addSection({ title: "Findings" });
  {
    const s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Findings" });
    s.addText("Search misses everyday words", { placeholder: "title" });
    chip(s, "Severity chip F-01", "MAJOR · F-01", 7.7, 0.48, 1.8, "major");
    const shot = path.join(EV, "F-01.png");
    s.addImage({ path: shot, x: 0.5, y: 1.25, w: 5.0, h: 5.0 * 700 / 1280, altText: "Search results page for the word vegan: 0 results", objectName: "Screenshot F-01" });
    s.addShape(SHAPE.rect, { x: 0.5, y: 1.25, w: 5.0, h: 5.0 * 700 / 1280, fill: { type: "none" }, line: { color: C.accent6, width: 0.75 }, objectName: "Screenshot frame" });
    text(s, "Screenshot caption", "Searching “vegan” gives 0 results, although Practical Information says vegan options are available.", { x: 0.5, y: 4.1, w: 5.0, h: 0.75, fontSize: 12, color: C.text1 });
    const blocks = [
      ["What we saw", "Prague, Friday, vegan, accessible: 0 results. “nectar neon”: 0 results. 26 queries tested."],
      ["Why it matters", "Visitors search with everyday words, and the page promises festival information."],
      ["Our fix", "Index the real page text, match each word in any order, add a search field to the header."],
    ];
    blocks.forEach((b, i) => {
      const y = 1.25 + i * 1.3;
      text(s, "Block title " + (i + 1), b[0], { x: 5.8, y, w: 3.7, h: 0.3, fontSize: 14, bold: true, color: C.accent2 });
      text(s, "Block text " + (i + 1), b[1], { x: 5.8, y: y + 0.32, w: 3.7, h: 0.9, fontSize: 14, color: C.text1 });
    });
    addNotes(s, "Oscar, about 45 seconds. The one major finding is the search. We tried 26 queries. Words that are on the site, like Prague, Friday, vegan or accessible, give zero results. Even \"nectar neon\" gives nothing, although \"Neon Nectar\" exists. The screenshot shows \"vegan\": the Practical Information page says vegan options are available, but the search does not find it. This matters because visitors search with everyday words, and the search page promises festival information. Our fix: build the search index from the real page text, match each word on its own in any order, and add a search field to the desktop header.");
  }

  /* ---- 4. findings F-02, F-03, F-04 */
  {
    const s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "Findings" });
    s.addText("Three minor findings", { placeholder: "title" });
    text(s, "Subtitle", "Each one costs visitors time.", { x: 0.5, y: 0.98, w: 9, h: 0.3, fontSize: 14, color: C.accent5 });
    const cols = [
      ["F-02", "“View Full Programme” is not full", "20 of 60", "performances shown from Home. From a performer page: 7 of 60.", "name each link by what it opens."],
      ["F-03", "Performer page is a dead end", "1 sentence", "is all it says, and no link leads back to the list.", "add “All performers” and a short bio."],
      ["F-04", "Tickets cannot be compared", "3 lists", "for three passes, and none mentions re-entry.", "same rows on every card, plus re-entry."],
    ];
    cols.forEach((c, i) => {
      const x = 0.5 + i * 3.05;
      card(s, "Finding card " + c[0], x, 1.45, 2.9, 3.5, false);
      chip(s, "Severity chip " + c[0], "MINOR · " + c[0], x + 0.18, 1.62, 1.35, "minor");
      text(s, "Finding title " + c[0], c[1], { x: x + 0.18, y: 2.02, w: 2.54, h: 0.62, fontSize: 15, bold: true, color: C.text2 });
      text(s, "Finding stat " + c[0], c[2], { x: x + 0.18, y: 2.66, w: 2.54, h: 0.5, fontSize: 30, bold: true, fontFace: HEAD, color: C.accent1, valign: "middle" });
      text(s, "Finding detail " + c[0], c[3], { x: x + 0.18, y: 3.2, w: 2.54, h: 0.8, fontSize: 14, color: C.text1 });
      text(s, "Finding fix " + c[0], [{ text: "Fix: ", options: { bold: true, color: C.accent2 } }, { text: c[4], options: { color: C.text1 } }], { x: x + 0.18, y: 4.08, w: 2.54, h: 0.75, fontSize: 14 });
    });
    addNotes(s, "Oscar, about 60 seconds. Three minor findings. One: \"View Full Programme\" is not the full programme. From Home it opens Friday only, 20 of 60 performances. From a performer page it opens one day and one stage, 7 of 60. That misleads visitors. Our fix: name each link by what it opens. Two: the performer page is a dead end. It has one generated sentence, and no link back to the list. Our fix: add an \"All performers\" link and a short bio for each act. Three: the tickets cannot be compared. The three cards list different things, and Practical Information points to a re-entry rule that the Tickets page does not have. Our fix: the same rows on every card, and a re-entry row.");
  }

  /* ---- 5. AI use and verification */
  pres.addSection({ title: "AI and close" });
  {
    const s = pres.addSlide({ masterName: "LIGHT", sectionTitle: "AI and close" });
    s.addText("AI use and how we checked it", { placeholder: "title" });
    text(s, "AI did title", "What AI did", { x: 0.5, y: 1.2, w: 4.3, h: 0.3, fontSize: 16, bold: true, color: C.accent2 });
    text(s, "AI did list", [
      { text: "Compared our first drafts with their code", options: { bullet: true, breakLine: true } },
      { text: "Wrote and ran the test scripts", options: { bullet: true, breakLine: true } },
      { text: "Helped with the wording", options: { bullet: true } },
    ], { x: 0.5, y: 1.55, w: 4.3, h: 1.0, fontSize: 14, color: C.text1, paraSpaceAfter: 3 });
    text(s, "AI cannot title", "What it cannot replace", { x: 0.5, y: 2.65, w: 4.3, h: 0.3, fontSize: 16, bold: true, color: C.accent2 });
    text(s, "AI cannot text", "Real phones, a screen reader, Safari. They are listed as limits.", { x: 0.5, y: 3.0, w: 4.3, h: 0.55, fontSize: 14, color: C.text1 });
    const tiles = [["14", "widths for the menu"], ["26", "search queries"], ["96", "filter combinations"], ["365", "keyboard stops"]];
    text(s, "Checks title", "What we ran", { x: 5.1, y: 1.2, w: 4.4, h: 0.3, fontSize: 16, bold: true, color: C.accent2 });
    tiles.forEach((t, i) => {
      const x = 5.1 + (i % 2) * 2.25, y = 1.58 + Math.floor(i / 2) * 1.0;
      card(s, "Check tile " + (i + 1), x, y, 2.15, 0.9, false);
      text(s, "Check number " + (i + 1), t[0], { x: x + 0.15, y: y + 0.05, w: 0.95, h: 0.8, fontSize: 28, bold: true, fontFace: HEAD, color: C.accent1, valign: "middle" });
      text(s, "Check label " + (i + 1), t[1], { x: x + 1.05, y: y + 0.05, w: 1.0, h: 0.8, fontSize: 12, color: C.text1, valign: "middle" });
    });
    // the caught error, with the tablet screenshot
    s.addShape(SHAPE.roundRect, { x: 0.5, y: 3.7, w: 9.0, h: 1.3, rectRadius: 0.08, fill: { color: C.text2 }, line: { color: C.text2, width: 0.25 }, objectName: "Caught error card" });
    const crop = await cropPng(path.join(EV, "R-01-tablet-menu-820.png"), { left: 0, top: 0, width: 820, height: 560 });
    const ih = 1.1, iw = ih * 820 / 560;
    if (crop) s.addImage({ data: crop, x: 0.65, y: 3.8, w: iw, h: ih, altText: "The menu open at 820 pixels width, showing all links", objectName: "Screenshot R-01" });
    else s.addImage({ path: path.join(EV, "R-01-tablet-menu-820.png"), x: 0.65, y: 3.8, w: 0.9, h: 1.1, altText: "The menu open at 820 pixels width", objectName: "Screenshot R-01" });
    text(s, "Caught error title", "A wrong draft point, caught by a test", { x: 2.6, y: 3.82, w: 6.7, h: 0.3, fontSize: 14, bold: true, color: C.accent3 });
    text(s, "Caught error text", "Our draft said the menu disappears on tablets. The test showed it on all 14 widths, so we deleted it, with three other draft points.", { x: 2.6, y: 4.15, w: 6.7, h: 0.8, fontSize: 14, color: C.background1 });
    addNotes(s, "Sebastian, about 60 seconds. How we used AI and how we checked it. Claude Code compared our first drafts with the other team's source code, wrote and ran the test scripts, and helped with the wording. We never kept a result without a number behind it: fourteen widths for the menu, 26 search queries, all 96 filter combinations, and 365 keyboard stops on ten pages. This caught errors in our own drafts. One draft said the menu disappears on tablets. The test showed the menu button on every width, and the screenshot shows it open at 820 pixels, so we deleted that point, together with three others. What AI cannot replace: real phones, a screen reader and Safari. Those are listed as limits in the review. [Say this only if it is true: each finding was also repeated by hand by one of us.]");
  }

  /* ---- 6. priorities and positives */
  {
    const s = pres.addSlide({ masterName: "DARK", sectionTitle: "AI and close" });
    s.addText("What to fix first", { placeholder: "title" });
    const prios = [
      ["1", "Search", "Find the words that are on the site (F-01)"],
      ["2", "Programme links and a way back", "Honest labels, a link from the performer page to the list (F-02, F-03)"],
      ["3", "Tickets", "Same rows on every card, with the re-entry rule (F-04)"],
    ];
    prios.forEach((p, i) => {
      const y = 1.25 + i * 1.12;
      text(s, "Priority number " + p[0], p[0], { x: 0.5, y, w: 0.6, h: 0.9, fontSize: 44, bold: true, fontFace: HEAD, color: C.accent3, valign: "middle" });
      text(s, "Priority title " + p[0], p[1], { x: 1.25, y: y + 0.05, w: 4.5, h: 0.38, fontSize: 18, bold: true, color: C.background1 });
      text(s, "Priority text " + p[0], p[2], { x: 1.25, y: y + 0.45, w: 4.5, h: 0.6, fontSize: 14, color: C.accent6 });
    });
    card(s, "Positives card", 6.1, 1.25, 3.4, 3.35, true);
    text(s, "Positives title", "What works well", { x: 6.3, y: 1.4, w: 3.0, h: 0.3, fontSize: 16, bold: true, color: C.accent3 });
    const ok = ["0 axe violations on 10 pages", "Menu works on every width", "No dead end in 96 filter combinations", "Focus ring on all 365 keyboard stops"];
    for (let i = 0; i < ok.length; i++) {
      const y = 1.9 + i * 0.66;
      await dot(s, "Positive " + (i + 1), 6.3, y + 0.04, 0.34, "FaCheck", "✓", C.accent2, "FFFFFF");
      text(s, "Positive text " + (i + 1), ok[i], { x: 6.78, y, w: 2.6, h: 0.55, fontSize: 14, color: C.background1, valign: "middle" });
    }
    text(s, "Closing", "Thank you. Questions?", { x: 0.5, y: 4.7, w: 5.5, h: 0.4, fontSize: 20, bold: true, fontFace: HEAD, color: C.accent3, valign: "middle" });
    addNotes(s, "Sebastian, about 25 seconds. What to fix first. One: the search, so that it finds the words that are on the site. Two: the programme links and a way back from the performer page. Three: comparable tickets with the re-entry rule. And what works well: axe-core found no violation on ten pages, the menu works on every width, no filter combination leads to a dead end, and every keyboard stop has a focus ring. The full review, with all eleven findings, steps and screenshots, is in review.md. Thank you. Questions?");
  }

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  const words = notes.join(" ").split(/\s+/).length;
  console.log("written " + OUT + " | slides: 6 | notes: " + words + " words, about " + (words / 145).toFixed(1) + " minutes at 145 words per minute");
})().catch((e) => { console.error(e); process.exit(1); });
