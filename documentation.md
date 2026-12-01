# Documentation: Atardecer Bachata Festival website

CZU Web Design course project. Team: Faiaz Hossain Mazumder Yen, Oscar Muz, Sebastian Betancur. This file is the running write-up. It grows with each seminar and is finished for the final submission.

Live site: https://faiazyen.github.io/web-design-project/web/ . Source: https://github.com/faiazyen/web-design-project

## 1. Project development and changes
The binding specification is `project-specification.md` (Seminar 2). After Seminar 2 only about 15% may change, each change with a reason. This table is the record.

| # | Date | Change | Reason | Effect on the spec |
|---|---|---|---|---|
| 1 | 2026-10-19 | Programme items cut from 72 to 65 | closer to the course minimum of 60, less filler | data only |
| 2 | 2026-11-03 | Login page added (13 pages in total), header login status, function 8, Scenario 6 | teacher feedback on Seminar 2: My Programme uses localStorage but the structure has no login step | +1 page |
| 3 | 2026-11-03 | Practical info (travel, accommodation, accessibility, FAQ, code of conduct) kept as one page with five sections | five thin pages would repeat the same header and footer and say little each | none (it was already one page in the sitemap) |
| 4 | 2026-11-17 | Detail pages: one static HTML file per session (65), performer (64) and venue (3) instead of three templates filled from `?slug=` | a template that is filled by JavaScript shows search engines, AI tools and HTML validators an empty page. The course asks for SEO and AEO/GEO, so the content must be in the HTML | URLs change, sitemap, entities and scenarios do not |
| 5 | 2026-11-17 | `image` paths in `data.json` point to AI-generated vector images in `web/images/` (12 avatars, 3 venue scenes) | the images had no files yet. Vector art loads fast and needs no photo licences | data only |
| 6 | 2026-11-17 | Day/Night switch in the header, following the system setting | the Day/Night theme was a planned function and part of the Golden Hour design decision | the planned theme function is now built |
| 7 | 2026-11-17 | Home page shows a short intro text and a four-number summary | the JSON-LD description must match visible text, and first-time visitors see the scale at once | none |
| 8 | 2026-11-17 | "Which level am I?" quiz (Programme page) and interactive venue map (Venues page) built as planned | functions 5 and 6 of the spec. They live on existing pages, so the sitemap does not change | none, both were planned |
| 9 | 2026-12-01 | Photographs made in Google Flow (Nano Banana) for the hero (Day and Night), the 3 venues, the 8 featured performers, a gallery and the Roots page. People policy: fictional AI faces only for the 8 featured performers, everyone else seen from behind, in silhouette or out of focus. Status: all 25 photographs delivered and in the site (2026-12-01) | Seminar 4 feedback: "still a prototype, needs to feel real". The site was all flat illustration | data only (image files and paths). The rule in `docs/design-kit.md` (section 6) is relaxed for those 8 images |
| 10 | 2026-12-01 | Timetable view on the Programme page: a grid of venues and times, one cell per session, the same filters as the list | same feedback. A festival timetable is what visitors expect, and the list alone looked like a prototype | none, it is a second view of function 1 |
| 11 | 2026-12-01 | Function 9: simulated ticket checkout on the Tickets page (choose a pass, details, order number, demo tickets, orders in My Programme). No card fields, nothing is sent | same feedback. Tickets was only a price table with no way to order, and Scenario 5 (group trip) had no end | one new function (the list goes from 8 to 9), Scenario 7 added (not a key scenario), no new page |
| 12 | 2026-12-01 | Function 10: small features: countdown to the festival, demo newsletter in the footer, a Tickets button that stays on phones after the first screen, per-session Add to calendar and Share, 404 page, favicons and web manifest | same feedback. They make the site behave like a live product | one group of small additions (function 10), no new page type (the 404 file is not part of the sitemap) |
| 13 | 2026-12-01 | Search also covers Roots and FAQ | the specification (function 2) already said so, the Seminar 4 site searched only sessions, performers and venues. Found when we compared the specification with the site | none, the site now matches the specification |
| 14 | 2026-12-01 | Content depth: new bios for 64 performers, new texts for 65 sessions, 12 FAQ answers (was 8), Roots timeline of 8 entries (was 5) with a story and a listening guide, a Privacy and cookies section, a June weather line, a home page story text | same feedback, and the course asks for sufficiently complete content. The old texts were short and formulaic | data only. The festival record gets the fields `story`, `weather`, `privacy` and `roots.story`, `roots.listening` |
| 15 | 2026-12-01 | Fraunces refined: softer and slightly wonky letters, an italic for key words. Same font pair | same feedback, and it keeps the team decision of 2026-11-03 | none |
| 16 | 2026-12-01 | New optional image fields in `data.json`: `festival.hero` (day, night), `festival.gallery[]`, and an `image` on each root instrument | the photographs need alt text, credit and source in the single source of truth | data model: optional fields added, listed in the specification (section 7) |
| 17 | 2026-12-01 | Visual layer: new home page (photo hero, mood tiles, lineup poster, three days, venues, story, passes, plan cards), photo or gradient headers on every inner page, richer footer, short fade between pages | same feedback. One card style on every page made the site look like a template | none: sitemap, entities and scenarios do not change |

After Seminar 4: the sitemap still had 13 page types. Only the address form of three of them (the detail pages) changed, and the entities, functions 1–4 and scenarios were the same. We counted this as one structural change plus small additions, inside the 15% limit.

After Seminar 5: the sitemap still has 13 page types (the 404 file is not a page type), and the entities are the same (only optional fields were added). What grew is the behaviour: one new function (9, ticket checkout), one new view of function 1 (timetable), one group of small features (10), and function 2 now does what the specification said. We count these as additions that answer the Seminar 4 feedback. A reader may count the checkout and the small features as more than 15% of the functions. The easiest items to remove, if needed, are the newsletter and the countdown.

### Seminar 5 in short
The site was made to feel real. Photographs from Google Flow replace most flat illustrations. The home page and the inner page headers were redesigned. The programme has a timetable, the Tickets page has a simulated checkout, and the content was rewritten. Everything was checked by scripts in three layers (data, built files, behaviour in real browser engines) and the specification was brought in line with the site before it was sent to the other team. Details: `progress-04.md`.

### Seminar 4 in short
The prototype (wireframe, grayscale) became the real site in colour. A script on our own computer (`scripts/build-site.py`) writes every page as plain HTML from `data.json`. The finished site needs no build and no server: it opens by double-click. JavaScript only improves the pages (filters, search, My Programme, login, Day/Night switch).

## 2. Cross-review
Each team member reviewed another part of the work. This table records the findings and the result.

| Reviewer | Reviewed | Finding | Result |
|---|---|---|---|
| Oscar Muz | Seminar 2: spec text and scenarios | no changes needed | accepted |
| Sebastian Betancur | Seminar 2: spec and data against the brief, name check | asked for the name change and for 65 items | both done |
| Teacher | Seminar 2 | My Programme needs a login step | simulated login added (change 2) |
| Teacher | Seminar 3 prototype | 7 points, no comments | accepted |
| Oscar Muz and Sebastian Betancur | Seminar 4: the live site on a phone and on a computer (2026-11-17): menu, Programme filters, "Which level am I?" quiz, venue map, Save then demo sign-up then My Programme, Day/Night button | everything worked, no problems reported | accepted, no changes |
| Oscar Muz and Sebastian Betancur | Seminar 5: the live site on real phones, in Firefox, with VoiceOver and with the keyboard only (planned, see `progress-04.md`, section 3.3) | not done yet | open |
| Another team (assigned in the seminar) | Our site (`web/` and `project-specification.md`): they walk through 2 key scenarios and run an expert evaluation | to be filled after the review session | open |
| Our team | The other team's project: 2 key scenarios, 2 formal methods, `review.md` (Seminar 6) | to be filled | open |

The Seminar 4 cross-review was done by Oscar and Sebastian by hand on the live site. The Seminar 5 rows stay open until the hand tests and the review session have happened. Not covered by anyone yet: real Safari, Firefox and screen readers (planned for Seminar 5).

## 3. Work process
- **Roles:** Faiaz (A) leads and decides, Oscar (B) checks the text and scenarios, Sebastian (C) checks against the brief and uploads. The split for each seminar is in `project-specification.md`, section 8.
- **Tools:** Claude Code (AI) wrote and tested the code, the prototype and the drafts of the documents. The team decided scope, names, look and tradeoffs and checked the results.
- **Version control:** one public GitHub repository. Every change is committed and pushed, so the local folder and GitHub are identical. Hosting is GitHub Pages from the `main` branch.
- **Single source of truth:** `data.json`. Generated from it: `data.xml`, `web/js/data.js`, and the 142 pages (plus the `404.html` file).
- **Quality gate after each task:** validate the data, build the pages, run the offline site check, run the page audit at four widths, run both key scenarios, then write the log entry.
- **Seminar 5, images:** the three of us make the photographs in Google Flow from the prompts in `docs/flow-prompt-pack.md`. Planned split: Faiaz the heroes and venues, Oscar the 8 portraits, Sebastian the gallery and the Roots images The log (`assets-src/flow/LOG.csv`) records the images as made by the team; who made which one was not noted per image.. `scripts/optimize-images.py` turns the originals into web files. The originals stay out of git.
- **Seminar 5, tests by script:** `scripts/e2e-scenarios.js` (Playwright, WebKit and Chrome, phone and desktop), `scripts/axe-all.js` (axe-core on every page, Day and Night), the offline W3C validator on all 143 documents, `scripts/check-site.py`, `scripts/audit-pages.js`, Lighthouse. Hand tests by Oscar and Sebastian are planned.

## 4. Use of AI
Every AI-assisted step is in `ai-log.md` with the prompt, what AI produced, how we checked it, and what we accepted, changed or rejected. Summary for Seminar 4:
- AI wrote the page generator, the CSS, the JavaScript, the 15 vector images and the check scripts.
- We verified the output with scripts (data, links, JSON-LD against visible text, contrast), a page audit of all 142 pages at four widths, Lighthouse, and both key scenarios in a real browser.
- Errors found in AI output are listed in `docs/evidence/web-verification.md` (11 problems, all fixed).

Summary for Seminar 5:
- AI wrote the new page generator and CSS, the checkout, the timetable and the other scripts, the new bios and session texts, the Flow prompts, the image and font tools and the check scripts.
- The team makes the photographs in Google Flow and runs the hand tests.
- We verified the output with the same scripts as before plus axe-core on every page and state, the offline W3C validator on all 143 documents, and the key scenarios in WebKit and Chrome at two sizes. Firefox could not be started by script and is a hand test.
- Errors found in AI output this round (all fixed): sessions lost from the timetable, a colour contrast problem, 149 sections without a heading, a skipped heading level, a 24 px checkbox, links 26 px high, and a search that skipped Roots and FAQ. Details: `progress-04.md` (section 4) and `ai-log.md`.
