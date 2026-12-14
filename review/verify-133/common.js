// Shared helper for the review scripts of Project 133 (Summerwave Festival 2027).
// Usage: SITE133=/path/to/133_.../web  [W=375]  NODE_PATH=<folder with node_modules/playwright and axe-core>  node 01-nav-widths.js
const path = require("path");
const { pathToFileURL } = require("url");
const { chromium } = require("playwright");
if (!process.env.SITE133) throw new Error("Set SITE133 to the extracted web/ folder of the other team's package.");
const SITE = pathToFileURL(path.resolve(process.env.SITE133)).href + "/";
async function launch(opts = {}) {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: Number(process.env.W) || 1280, height: 900 }, ...opts });
  // external photos are decorative backgrounds: block them so every run is offline and repeatable
  await ctx.route("**/*", r => (r.request().url().startsWith("file:") ? r.continue() : r.abort()));
  return { browser, ctx };
}
module.exports = { SITE, launch };
