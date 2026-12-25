# Documentation: Atardecer Bachata Festival website

CZU Web Design course project, fictional festival (Valencia, 25–27 June 2027, 1st edition "Primera Ola", "Sea by day, club by night"). Team of three: Faiaz Hossain Mazumder Yen, Oscar Muz, Sebastian Betancur.

Live site: https://faiazyen.github.io/web-design-project/web/ . Source: https://github.com/faiazyen/web-design-project (public, local folder and GitHub are kept identical). The site needs no installation: `web/index.html` opens by double-click.

**How to read this package.** The site is in `web/` and opens by double-clicking `web/index.html`; no installation or server is needed (an internet connection is used only when you follow an external link). The binding specification, the data, the prototype and the received review are next to this file. Other files named below (`scripts/`, `docs/`, `ai-log.md`, the progress reports, `404.html`, our review of Project 133) are not part of the mandatory package structure; they are in the public repository above.

**Where things are:** `project-specification.md` (binding specification of Seminar 2, with a change record in section 8), `prototype/` (mid-fidelity prototype of Seminar 3, frozen), `data.json` and `data.xml` (single source of truth for the content), `web/` (the website), `review/received-review.md` (the review we received). The scripts that generate and test the site (`scripts/`), the evidence files (`docs/evidence/`) and the full AI log (`ai-log.md`) are in the GitHub repository.

## 1. Project development and changes

### 1.1 Interim versions
| Version | What it was | Main output |
|---|---|---|
| Seminar 2 (2026-10-19, feedback 2026-11-03) | Concept, specification, data. 3 days, 3 venues, 64 performers, 65 programme items. After the teacher's feedback a simulated login was added (13 page types) | `project-specification.md`, `data.json`, `data.xml` |
| Seminar 3 (2026-11-03) | Mid-fidelity grayscale prototype, 9 pages, 4 interactive functions | `prototype/`, `progress-02.md` |
| Seminar 4 (2026-11-17) | The real site in colour: a script writes 142 plain HTML pages from `data.json`; JavaScript only improves them | `web/`, `progress-03.md` |
| Seminar 5 (2026-12-01) | Review-ready version that feels real: 25 photographs, new home page, timetable, simulated checkout, richer content | `web/`, `progress-04.md`, tag `seminar-5` |
| Seminar 6 (2026-12) | We reviewed Project 133 and received the review of Group 188 | `review/review.md` (ours), `review/received-review.md` |
| Final (2026-12) | The five comments of Group 188 implemented, this documentation, final package | this folder |

### 1.2 Change table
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
| 18 | 2026-12 (after Seminar 6) | Ticket quantity (function 9) accepts whole numbers only. 1.5, 0, negative numbers, `1e1`, text and an empty field give a message next to the field, while typing and on submit; the order summary shows "–" until the number is valid | Group 188: "ticket quantity for non decimal numbers, example 1.5 should display error and ask for change". The checkout read 1.5 as 1 and ordered 1 pass without saying so | none, inside function 9. Tested in the final test round (section 3.5) |
| 19 | 2026-12 (after Seminar 6) | Share on session pages (function 10) always shows something: a panel with the public address and a Copy link button, in every browser. Where the browser has a share menu it opens too. If copying is blocked, the address is selected with instructions | Group 188: the Share button in another browser does nothing after a session is selected. The script ignored every error of the share menu, and a menu can also open nothing and report nothing, which our test on the live site showed | none, inside function 10. Tested in the final test round (section 3.5) |
| 20 | 2026-12 (after Seminar 6) | Orders placed without logging in are kept when the visitor logs in or signs up: the confirmation offers "Log in or sign up to keep this order in your profile"; after login or sign-up, guest orders with the same email, and the order that was claimed, move into the account and show in My Programme under My tickets. My Programme tells a logged-out visitor where guest orders are | Group 188: tickets are not saved in the profile when not logged in. Guest orders were kept in a separate store that My Programme did not read | none, inside functions 8 and 9. Tested in the final test round (section 3.5) |
| 21 | 2026-12 (after Seminar 6) | Active filters are highlighted on Programme and Performers: a filter with a value gets a marked style that does not rely on colour alone, and a row of removable chips ("Friday ✕") stays visible when the filter panel is folded on a phone | Group 188: "highlight filters". Before, only a badge on the folded panel showed that filters were on | none, inside function 1 and the Performers filter. Tested in the final test round (section 3.5) |
| 22 | 2026-12 (after Seminar 6) | Venue map (function 6) improved: labels for the beach, promenade and sea, a north arrow and scale note, walking minutes on the routes, a legend, a venue selected from the start, a link per venue to open it in OpenStreetMap, map and panel side by side on wide screens | Group 188: "improve the map". The comment is short, so we read it as: make the map clearer and more useful. The map stays a schematic drawing | none, inside function 6. Tested in the final test round (section 3.5) |
| 23 | 2026-12 | Cross-review work of Seminar 6: we reviewed Project 133 (11 findings, 0 critical, 1 major) and received the review of Group 188 | course assignment. No change to our site came from our own review; it confirmed our method of checking each finding by script before writing it down | none |
| 24 | 2026-12 (final audit) | Fix: the Save and Remove buttons on Search results and My Programme now carry the session's start, end and venue, as the generated cards do | A red-team audit of the finished package found that these buttons carried a meaningless `undefined` attribute (invalid HTML in the generated page) instead of the data we had said they carried after the Seminar 4 remark about the clash checker. The check of the clash itself was not affected, because it reads `data.js` | none, a defect fix |
| 25 | 2026-12 (final audit) | Fix: less layout shift on phones. The Programme filters fold while the page is read, not after it; the Save, calendar and Share buttons keep their place before JavaScript reveals them; a system font squeezed to the width of Source Sans 3 stands in until the web font arrives | Lab measurement in the final audit: layout shift 0.33 on Programme and 0.15 on a session page on a slow phone profile, above the 0.1 target | none, a defect fix |
| 26 | 2026-12-25 (last visual pass) | 56 individual performer logos replace the 12 shared avatars (`scripts/make-logos.py`); frames, shadows and backgrounds around content blocks removed; the programme list shows only day, time, title, act and venue | the teacher's three remarks in the Seminar 5 session (2026-12-01) | data only (image paths); no page, entity, function or scenario added or removed |

After Seminar 4: the sitemap still had 13 page types. Only the address form of three of them (the detail pages) changed, and the entities, functions 1–4 and scenarios were the same. We counted this as one structural change plus small additions, inside the 15% limit.

After Seminar 5: the sitemap still has 13 page types (the 404 file is not a page type), and the entities are the same (only optional fields were added). What grew is the behaviour: one new function (9, ticket checkout), one new view of function 1 (timetable), one group of small features (10), and function 2 now does what the specification said. We count these as additions that answer the Seminar 4 feedback. A reader may count the checkout and the small features as more than 15% of the functions. The easiest items to remove, if needed, are the newsletter and the countdown.

### 1.3 What changed after Seminar 6
Five refinements, each answering one comment of Group 188 (rows 18 to 22): whole-number validation of the ticket quantity, a Share button that always shows a panel with the link, guest orders kept when the visitor logs in, highlighted active filters with chips, and a clearer venue map. No page, entity or scenario was added or removed. A final red-team audit then fixed two defects (rows 24 and 25), and a last visual pass answered the teacher's three remarks of 2026-12-01 (row 26). The rest of the final round is documentation and the final package.

### 1.4 The final version against Seminars 1 and 2
The final version does not differ substantially from the first two deliverables:
- **Sitemap:** 13 page types. The Seminar 2 specification had 12, and the 13th (Log in / Sign up) was added after the teacher's feedback of 2026-11-03 (row 2). Nothing after that changed the page types.
- **Entities:** festival, venues, performers, programme items. Only optional fields were added (rows 14 and 16). The counts are the Seminar 2 counts: 3 days, 3 venues, 64 performers, 65 programme items.
- **Scenarios:** the three key scenarios (first-timer beginner follower, night dancer, search by name) are unchanged. Scenario 6 (login) was added in Seminar 2, scenario 7 (ordering passes) in Seminar 5, and neither is a key scenario.
- **Functions:** functions 1–7 are from Seminar 2, function 8 (simulated login) from the teacher's feedback, functions 9 and 10 from Seminar 5. The changes after Seminar 6 stay inside existing functions.
- **Changes in total:** one structural change (the login page, 1 of 12 page types, about 8%) plus additions and refinements inside existing pages. The additions of Seminar 5 are the biggest item and are named as such in 1.2.

## 2. Cross-review

### 2.1 Feedback received and how we reacted
**Severity:** Group 188 and the teacher gave no severity to their comments. For Group 188 we assigned the severity ourselves with the scale of the course (critical blocks a key scenario, major causes real difficulty but has a workaround, minor is a small inconvenience). For the teacher's remarks the column says "not rated".

| Comment | Severity | Decision | Implemented Change / Justification for Rejection |
|---|---|---|---|
| **Group 188:** Ticket quantity for non decimal numbers. Example 1.5 should display error and ask for change | Major (our rating): a wrong input was accepted without a word | Accepted | The order form has `novalidate` and the script read the quantity with `parseInt`, so 1.5 became 1. Now only whole numbers pass; 1.5, 0, negative numbers, `1e1`, text and an empty field show a message next to the field while typing and on submit (row 18). The field is a text field with a number keypad, because typing on the live site showed that a number field in Safari silently turned `0,5` into 5 passes. Tested in the final test round (section 3.5) |
| **Group 188:** Share button in other browser. It is located in Programme and then when select session it does nothing | Major (our rating): a visible button that does nothing | Accepted | The script ignored every error of the browser's share menu, so where the menu refused or showed nothing, nothing happened. Now Share always opens a panel with the address and a Copy link button, and the share menu opens on top of it where there is one (row 19). We could test the paths in the browser engines we have (section 3.5); we could not test every browser, and Group 188 did not say which one they used |
| **Group 188:** Tickets not saved in the profile when not login | Minor (our rating): there is a workaround, log in before ordering, and the page said so | Accepted | Guest orders are moved into the account on login or sign-up (same email, or the order claimed from the confirmation) and My Programme explains where guest orders are (row 20). Tested in the final test round (section 3.5) |
| **Group 188:** Highlight filters | Minor (our rating) | Accepted | Active filters get a marked style and removable chips that stay visible when the panel is folded (row 21). The comment does not say which filters; we did Programme and Performers, the two pages that have filters. Tested in the final test round (section 3.5) |
| **Group 188:** Improve the map | Minor (our rating) | Accepted | Clearer map with labels, walking minutes, a legend, a venue selected from the start and an OpenStreetMap link per venue (row 22). The comment gives no detail, so this is our reading of it. The map is still a schematic drawing, not a real map service. Tested in the final test round (section 3.5) |
| **Teacher, Seminar 2:** My Programme uses localStorage but there is no login step in the structure | Not rated | Accepted | Simulated sign-up and login added: one page, header status, function 8, scenario 6 (row 2). The teacher also confirmed that browser storage can keep the programme |
| **Teacher, Seminar 3:** the prototype was graded 7 points, with no written comments | Not rated | No change needed | There was no comment to act on |
| **Teacher, Seminar 4:** between mid and high fidelity, still a prototype, needs further work to feel real | Not rated | Accepted | 25 photographs, a new home page and page headers, a timetable, a simulated ticket checkout, richer content, a 404 page (rows 9 to 17, `progress-04.md` section 1.4) |
| **Teacher, Seminar 4:** Home highlights a later club night under "Opening Night" and leaves out the earlier "Opening Show" | Not rated | Accepted | Home lists the shows of each day in time order and starts Friday with "Opening Show" at 20:30 |
| **Teacher, Seminar 4:** Search and My Programme use mostly empty containers; generated cards show times in plain paragraphs | Not rated | Accepted in part | Generated cards use the same `<time datetime>` markup as the static cards. The containers stay filled by JavaScript, because their content depends on the query and the account. Rebuilding them as static pages was rejected |
| **Teacher, Seminar 4:** Programme and session pages omit the data the clash checker uses | Not rated | Accepted | Cards and Save buttons carry start, end and venue, and a small generated file, `web/js/times.js`, serves the clash check on pages without the full data. The buttons on Search results and My Programme got this only in the final audit (row 24) |
| **Teacher, Seminar 4:** 65 sessions in one list, no way to compare parallel venues; at 390 px the first session is about 1,700 px down | Not rated | Accepted | The Timetable view works on phones too, filters fold on phones and the quiz sits below the list: the first session starts at about 665 px at 390 px (`progress-04.md` section 1.5) |
| **Teacher, Seminar 4:** the clash between two saved sessions appears only after going to My Programme | Not rated | Accepted | The clash is shown at once when saving, in the confirmation and in a status line, naming the other session |
| **Teacher, Seminar 4:** Tickets mentions buttons that would open checkout, but no pass has a Buy or Select action | Not rated | Accepted | Each pass has "Choose this pass", opening the simulated checkout (row 11) |
| **Teacher, Seminar 5 session (2026-12-01):** use real or AI-generated pictures and logos for performers instead of simple graphics | Not rated | Implemented (2026-12-25, row 26) | The 8 headliners keep their photographs. Each of the other 56 performers now has their own generated logo (initials, a motif for the kind of act, a colour pair of the palette) instead of one of 12 shared avatars |
| **Teacher, Seminar 5 session (2026-12-01):** remove the frames, borders and backgrounds around blocks, they cost cognitive effort (Gestalt: proximity and common region are enough) | Not rated | Implemented (2026-12-25, row 26) | Content blocks are now grouped by space and headings. Borders stay only where they carry meaning: form fields, buttons, chips, warnings, the timetable colour blocks and the demo tickets |
| **Teacher, Seminar 5 session (2026-12-01):** show less in the programme: day, time, act, stage | Not rated | Implemented (2026-12-25, row 26) | A list entry now shows day and time, title, act and venue, with the Save button that Scenarios 1 and 2 need. Level, type and role focus moved off the list; they stay in the filters and on each session page |
| **Oscar and Sebastian, Seminar 4 (2026-11-17):** hand review of the live site on a phone and a computer: menu, Programme filters, level quiz, venue map, Save then demo sign-up then My Programme, Day/Night | Not rated | Accepted | Everything worked, no problems reported, no changes |
| **Oscar, Seminar 2:** specification text and scenarios | Not rated | Accepted | No changes needed |
| **Sebastian, Seminar 2:** specification and data against the brief, name check | Not rated | Accepted | The festival was renamed to "Atardecer Bachata Festival" and the data was cut to 65 items |

### 2.2 The review we gave
In Seminar 6 we reviewed Project 133, the Summerwave Festival 2027, with a cognitive walkthrough of two key scenarios, Nielsen's ten heuristics, a WCAG 2.2 AA check by hand and with axe-core, and a responsive check. The result is 11 findings (0 critical, 1 major, 10 minor). Four points of our own first drafts were removed because a test refuted them. The review file (`review/review.md`) is not part of the mandatory final structure, so it is not in the final package; it is in the GitHub repository. What we took from it: every finding must be reproduced by a script or a person before it is written down, the same rule we use for our own tests.

## 3. Work process

### 3.1 Phases
| Phase | When | What we did | Checked by |
|---|---|---|---|
| 1. Concept and data | 2026-10-19 | Chose Valencia with the Dominican-roots theme from three options. Renamed the festival twice after name checks (see section 4). Wrote the specification and the data schema, generated 64 performers and 65 programme items, wrote the validator | `validate-data.py` (first run: 9 real errors, after-midnight sets; the validator caught all 11 errors we planted on purpose); Oscar read the specification and fact-checked two lines; Sebastian ticked the critique checklist and searched the name |
| 2. Prototype | 2026-11-03 | Mid-fidelity grayscale prototype: 9 pages and 4 interactive functions (filters, search, My Programme with clash warning, simulated login) | Both key scenarios run in a browser at 375 and 1280 px; 5 problems found and fixed |
| 3. Real site | 2026-11-17 | A generator writes 142 pages from `data.json`, CSS and JavaScript written by hand, bundled fonts, vector images, the level quiz and the venue map | Page audit at 4 widths, offline site check, Lighthouse, both key scenarios; 11 problems found and fixed; hand review by Oscar and Sebastian |
| 4. Review-ready | 2026-12-01 | Photographs, new home page, timetable, simulated checkout, richer content, small features, tests in real browser engines, answers to the teacher's remarks | Data validator, offline site check, page audit, axe-core, W3C validator, Playwright, Lighthouse (section 3.5); 54 problems found by tests and review passes and fixed |
| 5. Review given | 2026-12 | Reviewed Project 133 | each finding re-run by script before it was written down |
| 6. Final | 2026-12 | The five comments of Group 188, this documentation, the final package | final test round (section 3.5) |

### 3.2 Tools
- **Claude Code** (AI) wrote and tested the code and drafted the documents. Skills in the repository (`.claude/skills/`) enforce an AI log entry and a quality gate after each task; `CLAUDE.md` holds the project rules (plain HTML, CSS and JavaScript, no framework, works from `file://`, `data.json` is the single source).
- **Python 3 (standard library) scripts:** `validate-data.py`, `build-data.py`, `json-to-xml.py`, `build-site.py` (writes 142 pages, `sitemap.xml`, `robots.txt`, `llms.txt`), `check-site.py`, `quality-gate.py`; `optimize-images.py` (Pillow) for the photographs.
- **Test tools, installed outside the repository:** Playwright (Chrome and WebKit), axe-core, the W3C Nu validator (`vnu.jar`), Lighthouse, headless Chrome.
- **Google Flow (Nano Banana Pro)** for the 25 photographs.
- **GitHub and GitHub Pages** (hosting from the `main` branch), **pptxgenjs and LibreOffice** for the decks.
- **Fonts:** Fraunces and Source Sans 3, SIL Open Font License, bundled in `web/fonts/` (no external request).

### 3.3 Key design and technical decisions
- **Pages are written as HTML by a script, not filled by JavaScript** (row 4): search engines, AI tools and validators read the content without running scripts. The finished site needs no build and no server; the script runs only on our computer.
- **`data.json` is the single source.** `data.xml`, `web/js/data.js` and all pages are generated from it. We never edit generated files by hand.
- **Everything personal is simulated in the browser:** accounts, saved sessions, orders and the newsletter address live in `localStorage`; no password is stored, no card field exists, nothing leaves the browser. The pages say so.
- **Mobile first:** base CSS for 320 px, larger layouts from 600 and 900 px, tables turn into stacked cards on phones, touch targets of at least 44 px.
- **Golden Hour palette with a Day and a Night look** that follows the system setting, in line with the concept "Sea by day, club by night". Fraunces for headlines, Source Sans 3 for text.
- **People in photographs:** fictional AI faces only for the 8 headliners, labelled AI in the credits; everyone else from behind or out of focus.
- **No external requests** (fonts, scripts, images are local), so the site works offline and has no tracking.
- **The prototype stays frozen** in `prototype/` after Seminar 3.

### 3.4 Changes compared with the original designs
The full list with reasons is the change table in section 1.2. The biggest differences between the prototype (Seminar 3) and the final site:

| Prototype (Seminar 3) | Final site | Why |
|---|---|---|
| Grayscale wireframe, placeholder boxes | Golden Hour colours, real fonts, photographs and illustrations | the prototype was mid-fidelity on purpose; the build is the final look |
| Pages built in the browser by JavaScript from `data.js` | Pages written as HTML by `scripts/build-site.py` | search engines, AI tools and validators must see the content |
| 3 template pages with `?slug=` | 142 pages, one per entity | same reason; unique title, description and JSON-LD each |
| Roots, Practical info and Tickets were placeholders | real pages from `data.json`; Tickets has a simulated checkout | they were outside the two key scenarios at first |
| Tables | stacked cards on a phone | four columns do not fit 320 px |
| 4 interactive functions | 10 functions | functions 5 to 7 planned, 8 from the teacher's feedback, 9 and 10 from the Seminar 4 feedback |

### 3.5 Test results
Baseline, the Seminar 5 build (tag `seminar-5`, details in `progress-04.md` section 3 and `docs/evidence/`): data check PASS (0 errors, 0 warnings); offline site check PASS (142 pages, 5045 internal links, 602 images with alt text, 277 JSON-LD blocks, lowest contrast 4.81:1); page audit of 142 pages at 320, 375, 768 and 1280 px, 0 problems; axe-core 449 scans, 0 violations; W3C validator 143 documents, 0 errors, 0 warnings; end-to-end 62 of 62 steps over http and 62 of 62 from `file://` (Chrome and WebKit, phone and desktop); Lighthouse performance 89 to 100 and accessibility, best practices and SEO 100 on 12 key pages.

Final test round, after the five changes of rows 18 to 22:

| Check | How | Result |
|---|---|---|
| The five changes | new script `scripts/e2e-final-fixes.js`: 1.5, `1e1`, -2, 0 and 11 as quantity, and `0,5` and `1,0` typed with real keys; a guest order claimed through the link and by the same email; the Share panel with the share menu missing, never answering, answering with nothing, cancelled and refusing, and Copy link with the clipboard allowed and blocked; filter highlight and chips (also folded on a phone); the map (venue selected on load, legend, minutes, OpenStreetMap links, arrow keys); the generated Save and Remove buttons carry start and venue | Chrome at 1280 px: 36 of 36 steps. Chrome at 375 px: 37 of 37. WebKit (the Safari engine) at 1280 px: 36 of 36 |
| Scenarios and functions as before | `scripts/e2e-scenarios.js`, phone and desktop | Chromium and WebKit from `file://`: 31 of 31 steps each. 0 failed |
| HTML validity | W3C Nu validator on the 142 pages of `web/` plus `index.html` and `404.html` at the root | 144 documents, 0 errors, 0 warnings (`docs/evidence/w3c-final.txt`) |
| Accessibility rules | axe-core (WCAG 2.0, 2.1 and 2.2 AA, best practices) on every page in Day and Night and in the interactive states | 449 scans, 0 violations (`docs/evidence/axe-final.json`) |
| Layout, targets, metadata | `scripts/run-audit.js` at 320, 375, 768 and 1280 px | 142 pages, 0 problems at every width (`docs/evidence/page-audit-final.txt`) |
| Site check and quality gate | `scripts/check-site.py` (links, assets, JSON-LD against visible text, contrast, image budgets); `scripts/quality-gate.py` | 0 problems; 8 of 8 checks passed |
| Firefox | Playwright's Firefox does not start on our Mac | not tested by script; covered by the team's hand tests below. Group 188 used another browser and reported the Share problem, which was the only browser-specific finding |

**Hand tests by the team.** After the scripted tests, Oscar (real iPhone and Android phone) and Sebastian (Firefox, VoiceOver in Safari, keyboard only) did the planned hand tests. The team reported on 2026-12-25 that they are complete and that no problems were found. Device models, browser versions and step-by-step results were not written down. The hand tests were done before the last visual pass of 2026-12-25 (row 26).

**Last check before upload (2026-12-25).** On the unzipped upload file, opened from `file://`: scenarios and functions 62 of 62 steps (Chromium and WebKit, phone and desktop); the five changes 72 of 72 steps (Chrome and WebKit, desktop) and 37 of 37 (Chrome, phone); axe-core 449 scans, 0 violations; W3C validator 0 errors and 0 warnings on the pages of `web/`; 6,741 links and assets found with exact letter case; `web/js/data.js` and `data.xml` hold the data of `data.json`. Served by a local server: page audit of 142 pages at four widths, 0 problems; Lighthouse on 12 key pages. The same checks and the Lighthouse run were repeated after the last visual pass of that day (row 26), with the same pass results.

Two things the test round taught us. The audit found map labels set at 11 px (our rule is 14 px), so the map text was enlarged. The checks `check-site.py` and `run-audit.js` flagged the new OpenStreetMap links as external references; we allowed this one address for links only, because nothing is loaded from it. One desktop run of the new script failed 8 of 9 steps when another test ran against the same single-thread test server at the same time; alone it passed, so this was a test set-up problem and not a site problem. The same happened once more at 375 px during the final audit.

**Final red-team audit.** We unpacked the finished zip and attacked it like a grader: links checked with exact letter case (6,744 links and assets, 0 broken), the live page code of 17 states validated (0 errors), every promise of the specification (functions 1 to 10, scenarios 4, 5 and 7) run in a browser (14 of 14), and Lighthouse on 12 key pages. It found two real defects that our earlier checks had missed, both fixed: the generated Save and Remove buttons carried an invalid `undefined` attribute instead of the session times (row 24), and pages jumped while loading on phones (row 25). The jump was already in the Seminar 5 build (measured the same way, layout shift 0.33 on Programme), so it was not caused by the last changes.

### 3.6 Current trends and best practices
We looked for current practice in UX, accessibility, speed and search, and wrote down for each item what we implemented and how we checked it. The first version of this table was in `progress-03.md` (Seminar 4); it is updated for the final site.

| Practice or trend | Where it comes from | How we implemented it | How we checked it |
|---|---|---|---|
| Content in HTML first, JavaScript as an improvement (progressive enhancement) | web standards practice; search and AI crawlers that do not run scripts | all 142 pages are complete HTML; filters hide and show cards that are already there; without JavaScript the full list is readable. The login, checkout, search results and My Programme need JavaScript and say so | offline site check, page audit, Playwright from `file://` |
| Structured data and answer-first content (SEO, AEO, GEO) | schema.org, search engine guidance | JSON-LD on each page; FAQ with real questions and short answers; `llms.txt` with the key facts (details in 3.7) | `check-site.py` compares JSON-LD with visible text; Lighthouse SEO |
| Speed and Core Web Vitals | Google's page experience metrics | no framework, one stylesheet, one small script per page, fonts bundled with a matched fallback, photographs as responsive WebP with width, height and `srcset`, lazy loading except the hero, size budgets per image, space kept for content that JavaScript reveals | Lighthouse lab test of 12 key pages, phone and desktop (final build): performance 96 to 100, largest layout shift 0.08 (`docs/evidence/lighthouse-final.md`) |
| Mobile first, thumb-friendly targets | usage patterns, WCAG 2.2 target size guidance | base CSS for 320 px, 44 px minimum targets, the header folds behind a Menu button, filters fold on phones so the first session is near the top | page audit at 320, 375, 768, 1280 px (0 problems) |
| Accessibility as a base layer | WCAG 2.0 AA (our minimum), parts of 2.2 | contrast of 4.81:1 or higher on 30 colour pairs, visible focus ring, skip link, labelled forms with errors next to the field, `aria-live` for counts and the toast, `prefers-reduced-motion` | axe-core 449 scans, W3C validator, a separate pixel measurement of text over photographs |
| Dark mode that follows the system | `prefers-color-scheme` | starts in the system mode, a button changes it, the choice is remembered; it is also the concept (Sea by day, club by night) | end-to-end step, axe-core in both looks |
| Clear hierarchy and plain language | usability practice | one h1, dates and place first, two big choices (day, night), short paragraphs, lines of about 70 characters | page audit (headings), text review against the data |
| Empty, error and success states | interaction design practice | "no sessions match", "log in to see your programme", "no clashes", toast messages, inline form errors | end-to-end steps, axe-core on the error states |
| Error prevention at the moment of action | usability practice, the teacher's remark | a clash is warned about when a session is saved; the ticket quantity accepts whole numbers only (row 18) | end-to-end clash step; quantity tested in the final round |
| Compare parallel items at a glance | teacher's remark, festival timetables | Timetable grid: venues across, time down, same filters as the list | end-to-end timetable step, axe-core on the timetable state |
| Visible feedback for active filters | Group 188, usability practice | marked filters and removable chips (row 21) | final test round |
| Native sharing with a fallback | Web Share API where available | a panel with the address and Copy link is always shown; the share menu opens too where the browser has one (row 19) | final test round |
| Design tokens and a spacing scale | design system practice | colours, sizes and spacing are CSS variables on a 4 px grid; Day and Night only swap the colour variables | site check (contrast pairs in both looks) |
| Photographs with an honest people policy | AI image practice, licensing | 25 AI photographs with credit, source and prompt ID per image; fictional faces only for 8 headliners; an individual logo for each of the other 56 | per-image checklist, `docs/image-prompts.md` |
| Honest demo wording for simulations | privacy practice | every simulated login, checkout and newsletter says that nothing leaves the browser; no cookies, no tracking | page text review |

**Published sources we checked against (2026-12-25).**

| Source | What it says | What it means for our site |
|---|---|---|
| [web.dev, Web Vitals](https://web.dev/articles/vitals) | Good: largest paint within 2.5 s, interaction delay 200 ms or less, layout shift 0.1 or less | Layout shift is within the limit on all 12 key pages (highest 0.08). On the simulated slow phone, Home, Programme and My Programme paint after 2.6 to 2.7 s, slightly above the limit. Interaction delay needs real users and was not measured |
| [W3C, Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) | Targets of at least 24 by 24 CSS pixels (WCAG 2.2 AA), with exceptions | Our own rule is stricter, 44 px |
| [Google, structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) | Do not mark up content that readers cannot see | Our check script compares the JSON-LD with the visible text |
| [Google, guide to generative AI features in Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | No AI text files or special markup are needed to appear in Google Search, including its AI features | We do not expect `llms.txt` or JSON-LD to change Google's AI answers. What counts there is ordinary SEO: the content in HTML, crawlable links, unique titles. We keep JSON-LD for rich results and `llms.txt` for other tools |
| [The /llms.txt proposal](https://llmstxt.org/) | A proposed file, at the root of a site or in a sub-folder, that helps AI agents use a website | Ours is `web/llms.txt`. It is a proposal, not a standard |

### 3.7 SEO, AEO and GEO
The course asks to follow current practice for search engines, answer engines and AI agents, to verify it with tools and to describe what we found. What we did and what the tools showed:
- **Metadata on every page:** a unique title, a meta description, a viewport tag, a canonical address and Open Graph tags (title, description, image with alt text, locale). `check-site.py` reports a duplicate title or description as a problem. The utility pages (My Programme, Log in) are marked as not for indexing in `robots.txt`.
- **Structured data:** JSON-LD for the Festival, Events (sessions), Place (venues), Person or PerformingGroup (performers), BreadcrumbList and FAQPage, with offers for the passes: 277 blocks in the Seminar 5 build. The rule is that structured data must match the visible text. The script checks that names, times, prices, addresses and FAQ answers appear in the page text. It found real mismatches in the first version (performer bios and venue lists in places where the page does not show them); we removed those fields instead of showing text for them. We also left out an `availability` field in the ticket offers, because it has no visible counterpart and there is no real sale.
- **Content in the HTML, not in JavaScript** (row 4): every session, performer and venue has its own static page, so a crawler or an AI agent that does not run scripts reads the full content.
- **Answer-first content:** the FAQ has 12 real questions with short direct answers, also as FAQPage data; session and venue pages put date, time, place and level in the first lines.
- **Files for crawlers and agents:** `sitemap.xml` (140 URLs, all files exist), `robots.txt` (with the sitemap address) and `llms.txt` (the festival in a few lines and the key addresses).
- **Tool results (final build):** Lighthouse SEO 100 and accessibility 100 on all 12 key pages in the phone and desktop presets (`docs/evidence/lighthouse-final.md`). Best practices is 100, except single runs at 96 where our small local test server dropped a connection (its log shows broken connections), which is not a fault of the pages: the same pages score 100 when run again on their own.
- **Limits of these files:** `robots.txt` is only read by crawlers at the root of a domain. Our site lives in a sub-folder of GitHub Pages, so this file records our intent but has no effect there; `llms.txt` is a young proposal that not every tool reads. Canonical addresses point to the live site, also in the downloaded copy.
- **What we could not verify:** how any search engine or AI assistant indexes or cites the site (the site is a coursework page on GitHub Pages, with no search console), whether Google's rich-result tester accepts every JSON-LD type, and whether any AI tool reads `llms.txt`. The numbers above are lab tests on a local server.

### 3.8 Team collaboration
- **Roles:** Faiaz (A) leads, decides and works with Claude Code (repository, rules, generator, tests, deck, deployment), and submits the final project on Moodle. Oscar (B) checks texts and scenarios, was assigned the portraits of the 8 headliners in the Flow plan, reads samples of bios and session texts, and did the hand tests on real phones. Sebastian (C) checks the work against the brief, did the name check and the critique checklist, did the Firefox, VoiceOver and keyboard tests, and uploaded the Seminar 4 submission.
- **Team size:** three people. The course brief says groups of four; the teacher gave permission by email for this team to do the project with three (reported by the team on 2026-12-25).
- **Decisions by the team, not by AI:** the concept and the name (from options the AI proposed), the people policy for photographs, keeping and refining the font pair, which extras to build in Seminar 5, what to defer in the final round.
- **Working rules:** one public GitHub repository; every change is committed and pushed, so the local folder and GitHub are identical; specification changes are limited to about 15% and recorded in the change table; every AI-assisted step gets an entry in `ai-log.md` and a quality gate runs after each task.
- **Reviews inside the team:** Oscar and Sebastian read the specification (Seminar 2) and tested the live site by hand (Seminar 4); all three did the Project 133 review. Who generated which photograph in Google Flow was not recorded per image.

## 4. Use of AI

### 4.1 Tools and what they were used for
| Tool | Used for |
|---|---|
| Claude Code (Claude Sonnet 5.5 and 5.6) | specification draft, data schema and data, validator and conversion scripts, the page generator, CSS and JavaScript, check scripts, the bios and session texts, the prompts for Google Flow, the decks, the review of Project 133, the changes after Seminar 6, drafts of all documents |
| Google Flow (Nano Banana Pro) | the 25 photographs (heroes, venues, 8 headliners, gallery, Roots), made by the team from the prompts of `docs/flow-prompt-pack.md` |

Every AI-assisted step is in `ai-log.md` with tool, prompt, output, check, and what we accepted, modified or rejected.

### 4.2 Representative prompts
Shortened, from `ai-log.md` and `docs/flow-prompt-pack.md`:
1. Seminar 2 feedback (2026-11-03): the teacher wrote "My Programme uses localStorage, but the IA has no login step. Add a simulated sign-up/login flow to the IA and scenarios." The team approved a 9-point plan; the result is row 2.
2. "Write a script that builds every page as plain HTML from `data.json`, with metadata and JSON-LD." (2026-11-17) Result: `scripts/build-site.py`, 142 pages.
3. "Download Fraunces and Source Sans 3 so the site needs no external request." (2026-11-17)
4. Seminar 5: the brief plus the feedback "still a prototype": "plan first, then make the site feel real; give Flow prompts for 2K images." Result: an approved plan and 25 complete prompts. A prompt starts with a style block, for example: "Editorial travel photograph, full-frame camera, 35mm lens, natural film look like Kodak Portra 400, fine grain … Valencia beachfront, Spain, early summer …", followed by subject, composition and light.
5. "Run the project quality gate; look at every page type on phone and desktop in Day and Night; read every text in `data.json` against the data fields." (2026-12-01) Result: 54 problems found and fixed over the round.
6. "Check the two review files our teammates wrote about the assigned project like a red team, against the other team's package and the course brief." (2026-12-15) Result: the merged review of Project 133.
7. After Seminar 6: implement the five comments of Group 188, then prepare the final submission from the final-project requirements.

### 4.3 How we checked the outputs
| Output | Check |
|---|---|
| Code (pages, CSS, JavaScript) | scripts over all pages (links, headings, labels, overflow, targets), the three key scenarios in WebKit and Chrome at two sizes, axe-core, the W3C validator, screenshots read by a person |
| Texts (bios, sessions, FAQ, Roots) | the data validator (length, duplicates, banned real names), a match of every city, partner and duration against the data fields, a sample read by Oscar |
| Data | `validate-data.py`, planted errors (11 of 11 caught), 10 random records read by hand twice |
| Photographs | per-image checklist (hands, faces, instruments, lettering, watermark), credit and prompt ID recorded for all 25 |
| Numbers in the documents | matched to the output of the scripts; where a number is not in a record, we do not state it |
| Review findings (Project 133) | each finding re-run in a script and a browser before it was written down |

"We verified it using AI" is not a check we accept: a check is a script, a tool run, a measurement or a person reading the result.

### 4.4 What we accepted, modified or rejected
- **Accepted after the checks of 4.3:** the data schema (approved by Faiaz), the page generator and the site code, the 25 photographs, the prototype and the five changes after Seminar 6. The bios and session texts were accepted only after the rewrite described below.
- **Names:** the AI proposed "Raíces del Mar", which clashed with a real festival (RAICES); a second name was too close to an existing festival (Sebastian's search). Both rejected; the team chose "Atardecer Bachata Festival".
- **Scope:** the first draft of the specification was longer than the course asked (17 pages, 7 functions, a technical section, 72 items). We cut it to 65 items and removed the extras.
- **Bios:** generic, formulaic performer bios (Oscar noticed) were kept for Seminar 2 and rewritten in Seminar 5, 64 bios and 65 session texts. They still follow a pattern.
- **Content errors:** a text review against the data found 33 false statements, for example sessions described as "at sunset" at 18:30 when the sunset in Valencia is about 21:32, and a quiet space claimed at a venue that has none.
- **Contrast:** axe-core could not see the contrast problems of text over images (hero text 1.9:1 to 2.8:1, portrait names 2.3:1 to 3.1:1). We did not trust axe alone for these and measured them by pixels, then fixed them.
- **Firefox:** Playwright's Firefox does not start on our Mac. We did not report Firefox as tested by script; it was left to a hand test (section 3.5).
- **Static Search and My Programme:** rebuilding them as static pages was rejected, because their content depends on the query and the account.
- **Replacing the font pair, stock photos and a hero loop video:** rejected or dropped.
- **JSON-LD:** the first generated JSON-LD did not match the visible text on three page types. Only the checker found it; we removed the fields.
- **The wrong draft finding in the Project 133 review:** a draft said the menu button is hidden on tablets (768 to 1099 px). A test over 14 widths showed the button and a working menu everywhere, so the finding was removed together with three other draft points.

### 4.5 Our own assessment
- **Benefits:** speed and breadth. One person with Claude Code built a 142-page site, ten functions and a set of repeatable checks in about ten weeks, and ran checks (449 axe scans, four widths on every page) that we would not have done by hand.
- **Costs:** AI output looked right and was often wrong in a way that only a check showed: layouts tested on desktop only, JSON-LD that did not match the page, texts with false facts, a review finding that was false. Verification took as much care as writing. Texts and images stay formulaic or flawed in places.
- **Limits:** AI cannot replace real devices, a screen reader or real users. The first two were hand tests by the team (section 3.5); we did no study with real users. Some work was lost once when a temporary working folder was cleared (a deck builder script, 2026-11-03); builder scripts such as `scripts/make-deck-5.js` are now kept in the repository.
- **Responsibility:** the team decides, and answers for the result. The AI log exists so that each step can be explained.

## 5. Known shortcomings and what is still open
- **Hand tests without detailed records:** the hand tests on real phones, in Firefox, with VoiceOver and with the keyboard are reported as passed (section 3.5), but device models, browser versions and steps were not written down, so they cannot be repeated exactly. By script, Safari was tested through the WebKit engine and Firefox not at all.
- **The slimmer programme list no longer shows the level:** a visitor uses the Level filter or opens the session page.
- **The last visual pass came after the hand tests:** the pages changed on 2026-12-25 (logos, no frames, shorter list) were checked by script and screenshots only.
- **Speed is a lab result:** Lighthouse ran on our own computer against a local server (performance 96 to 100). Real phones and networks were not measured. On the simulated slow phone the largest element of Home, Programme and My Programme appears after 2.6 to 2.7 s, above the 2.5 s that web.dev calls good. The Seminar 5 build scored 89 to 91 on some phone pages; the causes (content jumping while loading) were fixed in the final audit (row 25).
- **Everything personal is simulated:** accounts, saved sessions, orders and the newsletter live in the browser; another browser or device starts empty. The venue map is a drawing, the walking times come from invented coordinates.
- **English only,** no Spanish version.
- **Content is fictional and AI-written:** bios and session texts follow a pattern; images were checked at page size, not at 100 % zoom in every corner.
- **Small open items:** two tables repeat their heading as a caption, three optional wording fixes, the level quiz is a scoring guide and not a validated test.
