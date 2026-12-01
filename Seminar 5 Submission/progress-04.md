# Progress 04: Seminar 5 (review-ready version)

**Festival:** Atardecer Bachata Festival, Valencia, 25–27 June 2027. **Team:** Faiaz Hossain Mazumder Yen, Oscar Muz, Sebastian Betancur. **Date:** 2026-12-01.

**Live (any computer, no installation):** [https://faiazyen.github.io/web-design-project/web/](https://faiazyen.github.io/web-design-project/web/). **Offline:** open `web/index.html` by double-click. **Specification sent with the site:** `project-specification.md`. **Reviewed version:** the commit tagged `seminar-5` in the repository (github.com/faiazyen/web-design-project). The live link shows the same files.

## How to review (2 minutes)
1. Open the live link on a phone and on a computer, or open `web/index.html` from the folder.
2. Walk through the three key scenarios. The full text is in `project-specification.md`, section 6.
   - **Scenario 1 (phone, beginner follower):** Programme, filter Saturday, Workshop, Beginner, Follow. Press Save, sign up with any fake name, email and password, come back, save a second workshop, open My Programme. Expected: both sessions, "No clashes".
   - **Scenario 2 (desktop, night dancer):** Programme, filter Friday, Social, Night, Marea Club. Open the 22:00 session, see the DJ and the end time, open the DJ page and see the set times.
   - **Scenario 3 (search by name):** type `marisol` in the search box, open Marisol & Tavo, see all their sessions, each with a Save button.
3. Other things to try: the "Which level am I?" quiz and the Timetable view (wide screens) on Programme, the venue map on Venues, the ticket checkout on Tickets (no payment, nothing is sent), the Day/Night button.
4. **Test data:** any fake name, any email like `test@example.com`, any password. The password is never stored.
5. **Reset:** clear the site data for the site in the browser settings, or use a private window. Accounts, saved sessions, orders and the newsletter address live only in the browser.

## 1. Current status

### 1.1 Pages and sections
All 13 page types of the specification are built. There are 142 pages (10 pages plus 65 session, 64 performer and 3 venue pages) and one utility file, `404.html`.

| Page type | File | Status | Notes |
|---|---|---|---|
| Home | `index.html` | Built | photo hero by theme, countdown, mood tiles, lineup poster, three days at a glance, venues, story, passes, plan cards, Roots teaser |
| Programme | `programme.html` | Built | 65 sessions, 6 filters, level quiz, List and Timetable views |
| Programme item | `sessions/<slug>.html` (65) | Built | facts, performers, Save, Add to calendar, Share |
| Performers | `performers.html` | Built | headliners, then all other artists, filter by name and type |
| Performer | `performers/<slug>.html` (64) | Built | photo for the 8 headliners, illustrated avatar for the other 56 |
| Venues | `venues.html` | Built | interactive map with a panel per venue, walking times, access facts |
| Venue | `venues/<slug>.html` (3) | Built | access facts, sessions held there |
| Roots | `roots.html` | Built | story, 8-entry timeline, 5 instruments, listening guide |
| Practical info | `practical.html` | Built | Travel (with the June weather), Accommodation, Accessibility, FAQ (12 questions), Code of conduct, Privacy and cookies |
| Tickets | `tickets.html` | Built | 4 pass cards, simulated checkout, comparison table |
| My Programme | `my-programme.html` | Built | saved sessions, clash warnings, calendar file, My tickets |
| Log in / Sign up | `login.html` | Built | simulated, nothing leaves the browser |
| Search results | `search.html` | Built | sessions, performers, venues, Roots and FAQ |

### 1.2 Functions
| # | Function | Status | Notes |
|---|---|---|---|
| 1 | Programme filters | Built | day, venue, type, level, role, Day or Night; result count; the filters are kept in the address. New: Timetable view on screens of 900 px and more |
| 2 | Search | Built | accent and case insensitive; now also finds Roots and FAQ |
| 3 | My Programme | Built | save, remove, clash warning, calendar file (.ics) |
| 4 | Day/Night theme | Built | follows the system setting, a button changes it, the choice is kept |
| 5 | Level quiz | Built | five questions, applies the workshop filters |
| 6 | Venue map | Built | schematic, keyboard operable, sessions per day |
| 7 | FAQ accordion | Built | native expandable sections |
| 8 | Simulated sign-up and login | Built | accounts in the browser, no password stored |
| 9 | Simulated ticket checkout | Built (new) | no card fields; order number, demo tickets, print, calendar file; orders in My Programme |
| 10 | Small features | Built (new) | countdown, demo newsletter, Tickets button on phones, per-session Add to calendar and Share. Hero loop video: dropped (it needs a clip from Google Flow and was the last item on the plan; the hero is a photograph) |

### 1.3 Content and data
- 3 days, 3 venues, 64 performers, 65 sessions, 4 passes, 5 places to stay, 4 travel texts, 12 FAQ answers, 8 Roots timeline entries. `data.json` is still the single source.
- Every performer has a new bio and every session a new text (see 1.4). The text is fictional and written by AI.
- Images: 25 photographs made in Google Flow (Day and Night hero, 3 venues, 8 headliners, 6 gallery, 6 Roots), shipped as responsive WebP (75 files, 3.8 MB in total). The 12 illustrated avatars stay for the other 56 performers, and the venue and hero illustrations stay as the fallback if a photo is missing.

### 1.4 What changed since Seminar 4
- **Feedback:** "between mid and high fidelity, still a prototype, needs to feel real." Everything below answers that.
- **Home page redesign:** full-width hero with a dark layer for the text, mood tiles for day and night, a lineup poster in large type, three days at a glance, venue tiles, a story section, pass cards, plan cards, a richer footer.
- **Page headers:** every inner page has a header with a photo.
- **Photo pipeline:** `scripts/optimize-images.py` turns Flow originals into small responsive WebP files and writes the image fields in `data.json`. The site uses the illustrations for any photo that is missing.
- **Timetable grid** on Programme: venues across, time down, one cell per session, the same filters as the list.
- **Ticket checkout** on Tickets: choose a pass, enter details, get an order number and demo tickets.
- **Countdown, demo newsletter, Tickets button on phones, per-session Add to calendar and Share.**
- **404 page, favicon set and web manifest.**
- **Search** covers Roots and FAQ, as the specification says.
- **Content:** new bios for all 64 performers, new texts for all 65 sessions, 12 FAQ answers (was 8), Roots timeline of 8 entries (was 5) with a story and a listening guide, a Privacy and cookies section, a June weather line.
- **Fonts:** Fraunces refined (softer, slightly wonky letters, italic for key words). The font pair is the same as before.

### 1.5 The teacher's remarks on Seminar 4, and what we did
| Remark | What we did | Where to see it |
|---|---|---|
| "Between mid and high fidelity, still a prototype, needs to feel real" | 25 photographs, a new home page and page headers, a timetable, a simulated ticket checkout, richer content, a 404 page and icons (see 1.4) | the whole site |
| Home highlights a later club night under "Opening Night" and leaves out the earlier "Opening Show" | The home page now lists the shows of each day and the first club night in time order, starting with "Opening Show: Ola Brava Dance Company and Sal y Compás" at 20:30 on Friday. No "Opening Night" label is left | Home, "Three days at a glance" |
| Search and My Programme use mostly empty containers, and their generated cards show times in plain paragraphs while the static cards use `time` | Generated cards use the same `<time datetime>` markup as the static cards. The containers stay filled by JavaScript because the content depends on the query and the account. Sessions, performers and venues themselves are static pages | `web/js/search.js`, `web/js/site.js`, Search and My Programme |
| Programme and session pages omit the data the clash checker uses | Cards and Save buttons carry `data-start`, `data-end` and `data-venue`, and a small generated file, `web/js/times.js`, gives the clash check the times on pages that do not load the full data | Programme and session pages |
| 65 sessions in one list, no way to compare parallel venues; at 390 px the quiz and filters move the first session about 1,700 px down | The Timetable (venues across, time down) works on phones too, in a scrollable region. On phones the filters are folded and the quiz sits below the list. The first session now starts at about 665 px at 390 px | Programme, List and Timetable buttons |
| Saving two overlapping sessions gives only standard confirmations; the clash shows after going to My Programme | The clash is shown at once, in the confirmation and in a status line, naming the other session and its time (for example Welcome Sea Social 12:00–13:00 and Your first bachata 12:30–13:45) | Programme and session pages, Save |
| Tickets mentions buttons that would open checkout, but no pass has a Buy or Select action | Each pass has a "Choose this pass" button that opens a simulated checkout (quantity, details, demo order, demo tickets). No payment, no card fields | Tickets, and the pass cards on Home |

## 2. Known shortcomings
- **Photographs are AI-generated.** Only the 8 headliners show clear fictional faces. Crowd and dance scenes show people from behind, at a distance or out of focus, but a few small, soft faces of fictional people can be seen. We looked at all 25 at page size and on a contact sheet, not at 100 % zoom in every corner, so small flaws in hands or fabric may remain. The six gallery photos were made as portraits (3:4) instead of the planned 3:2, so the site crops them to 3:2 and shows the middle.
- **Everything personal is simulated.** Accounts, saved sessions, ticket orders and the newsletter address live in the browser only. No password, payment or email is handled. Clearing the site data removes them. Another browser or device starts empty. An order placed before logging in is a guest order and does not show in My Programme.
- **The map is a drawing**, not a real map. The walking times come from our invented coordinates.
- **Timetable only on wide screens** (900 px and more). On a phone the list is the view.
- **English only.** There is no Spanish version.
- **No hero loop video** (dropped, see 1.2).
- **Content is fictional and written by AI.** The bios and session texts follow a pattern (where they teach, what they teach, one personal detail). A reader may notice.
- **The level quiz is a simple scoring guide.** It is not a validated test of dance level. It tells people to choose the lower level when unsure.
- **Browser coverage:** Firefox could not be run by script (see section 3). Safari was tested through the WebKit engine, not on a real Mac or iPhone. No screen reader was run by us yet. No real phone was used yet. The manual checks are planned (section 3).
- **Speed with photographs:** on a simulated slow phone connection the Home, Programme and one session page score 89 to 91 for performance (largest paint 2.4 to 3.6 s) and the session page shows a layout shift of 0.155 (above the 0.1 target). The run shared the computer with other tests, so the numbers may be a little pessimistic, but we treat them as real and have not fixed them yet. All other pages score 97 to 100.
- **Speed numbers come from lab tests** (a throttled simulation on a local server). Final build (with photographs, local server): performance 89 to 100, accessibility, best practices and SEO 100 to 100 on 12 key pages, phone and desktop (`docs/evidence/lighthouse-seminar5.md`).
- **Weight:** `programme.html` is large (the list plus the timetable are both in the HTML). It is smaller when the server compresses it, which GitHub Pages does.
- **Page transitions** (a short fade between pages) work only in browsers that support them. Others just load the next page.
- **Browser storage:** a browser that blocks storage (some private modes) shows a warning and the login, saved sessions and orders do not work.
- **The italic headline font** can show a fallback font for a moment on a slow connection.

## 3. What we tested and how
All commands are in the repository (`scripts/`) and can be run again. Records are in `docs/evidence/`.

### 3.1 Automated checks
| Check | How | Result |
|---|---|---|
| Data | `python3 scripts/validate-data.py` (counts, references, overlaps, bio and text length, duplicates, new fields, image files exist), `json-to-xml.py`, `build-data.py` | PASS, 0 errors, 0 warnings. `data.xml` matches `data.json` |
| Built site, offline | `python3 scripts/check-site.py`: links, assets, anchors, balanced tags, unique titles and descriptions, JSON-LD against visible text, sitemap, 30 colour pairs, image attributes, 404.html | PASS, 0 problems: 142 pages, 5045 internal links, 1700 asset references, 602 images with alt, width and height, 277 JSON-LD blocks, lowest contrast 4.81:1. Final build with the 25 photographs: all 75 photo files are inside the size budgets (230 KB for 1600 px and wider, 130 KB for 1000 px and wider, 75 KB below). |
| Page audit | `scripts/audit-pages.js` in a browser: all 142 pages at 320, 375, 768 and 1280 px (headings, labels, overflow, touch targets of at least 44 px, alt text, metadata) | The run found real problems: links 26 px high on the home page, a skipped heading level and a 24 px checkbox on Tickets. All fixed. Final run on the build with photographs (`scripts/run-audit.js`, report `docs/evidence/page-audit-seminar5.txt`): PASS: 0 problems at all widths |
| Accessibility rules | `scripts/axe-all.js`: axe-core on every page, with WCAG 2.0, 2.1 and 2.2 A and AA rules and best practices, plus 8 interactive states (search results, quiz result, timetable, map panel, login errors, My Programme with a clash, order confirmation, checkout errors) | First run (Chrome, 1280 px, Day, 150 scans): 1 problem, colour contrast 4.17:1 on timetable titles (link colour on a tinted cell). Fixed with the text colour and a coloured underline. Final run on the build with photographs: 449 scans (every page at 1280 px in Day and Night, at 375 px in Day, plus the interactive states), 0 violations. axe cannot read text laid over photographs, so contrast over photos was measured separately (see 4). |
| HTML validity | official W3C Nu validator, offline (`vnu.jar`) on all 143 documents (142 pages and `404.html`) | 0 errors, 0 warnings. The first run gave 149 warnings "Section lacks heading". Fixed: a full-width band without a heading is now a `div` |
| Speed | Lighthouse, phone and desktop preset, local server, final build with photographs | performance 89 to 100, accessibility, best practices and SEO 100 to 100 (all 12 pages, 24 runs). Home on a phone: 90, 100, 100, 100, largest paint 3.6 s. Record: `docs/evidence/lighthouse-seminar5.md` |
| Scenarios in real browser engines | `scripts/e2e-scenarios.js` (Playwright): home, Scenarios 1, 2 and 3, search for Roots and FAQ, level quiz, venue map, ticket checkout, Day/Night switch, newsletter, Timetable (wide) or menu and no sideways scroll (phone), and no errors in the console or the network. Phone 375 x 812 and desktop 1280 x 800 | Final run, Chrome and WebKit, phone and desktop: 62 of 62 steps passed over http (31 per engine, phone and desktop together), and 62 of 62 steps passed from `file://` (double-click). Records: `docs/evidence/e2e-http.json`, `e2e-file.json`, screenshots in `docs/evidence/cross-browser/`. In an earlier run Chrome had 1 failure, a connection reset on `logo.svg` caused by our single-thread test server (now multi-threaded). |

### 3.2 What could not be automated
- **Firefox:** Playwright's Firefox does not start on this Mac. It stops with "Could not find profile folder", also outside the sandbox and with another temporary folder. So Firefox is a manual check by Sebastian.
- **Real Safari, real phones, screen readers:** need people and devices (see 3.3).

### 3.3 Hand tests by Oscar and Sebastian (planned)
| Test | Who | Status |
|---|---|---|
| Scenarios 1 to 3 on a real iPhone (Safari) | Oscar | To do |
| Scenarios 1 to 3 on a real Android phone (Chrome) | Oscar | To do |
| Scenarios 1 and 2 in Firefox on a computer | Sebastian | To do |
| Scenarios 1 and 2 with VoiceOver in Safari | Sebastian | To do |
| Keyboard only: Tab through Home, Programme, Tickets, My Programme | Sebastian | To do |
| Day/Night button on a real phone | Oscar | To do |
| Read 10 random bios and 10 random session texts | Oscar | To do |
| Specification compared with the site, statement by statement (`docs/evidence/spec-conformance.md`) | Faiaz | Written: 40 statements of the specification, each with the place in the site and the check; all pass, two are by hand (`.ics` import, Share on a phone) |

## 4. Use of AI and how we checked it
- **What AI (Claude Code) did:** planned the work, wrote the page generator, the CSS, the JavaScript, the check scripts and the image and font tools, rewrote the bios and session texts, wrote the prompts for Google Flow, and drafted the documents.
- **What the team did:** decided the plan and the answers it needed (about a week, fictional faces only for the 8 headliners, keep and refine the fonts, include checkout, timetable and the small features). We made the photographs in Google Flow from `docs/flow-prompt-pack.md` (the record is `assets-src/flow/LOG.csv` and `docs/image-prompts.md`). We run the hand tests and write the review.
- **How each kind of output was checked:**

| Output | Check |
|---|---|
| Code (pages, CSS, JavaScript) | the scripts in section 3, the three key scenarios in WebKit and Chrome at two sizes, and screenshots read by a person |
| Texts (bios, sessions, FAQ, Roots) | the data validator (length, duplicates, banned real names), a match of every city, partner and duration to the data fields, and a sample read by Oscar |
| Photographs | a per-image checklist (hands, faces, instruments, lettering, watermark), credits and prompt IDs in `docs/image-prompts.md`; all 25 are recorded |
| Numbers in the documents | matched to the output of the scripts |

- **Accepted:** the generator approach, the layout, the checkout and the timetable. **Modified after testing:** the items listed under "errors found". **Rejected:** replacing the font pair, card fields in the checkout, stock photos.
- **Errors found in AI output this round (54 problems found by tests and review passes and fixed; 4 minor ones stay open):**
  - *Found by scripts (10 in the site):* the timetable first lost two sessions that start at 00:10, 01:40 or 03:10 (30-minute rows, now 5-minute rows); timetable titles had too little contrast (4.17:1); 149 sections without a heading; a heading level skipped on Tickets; a 24 px checkbox; links 26 px high; the search skipped Roots and FAQ although the specification says it covers them; a console error for the web manifest in WebKit from `file://`; the sticky Tickets button outside any landmark; and a `max-width` media query for tables that broke the mobile-first rule (found by `scripts/quality-gate.py`, present since Seminar 4).
  - *Found by a visual review of 74 page states with measured contrast (11 fixed):* Day hero text 1.9:1 to 2.8:1 on the sunset; portrait names 2.3:1 to 3.1:1 on phones; the phone hero cropped out the sun; timetable links 20 px high; Safari select boxes 29 px high; the toast painted into screenshots and print; no gap between icon and label on buttons; an oversized venue map; a cramped demo ticket on phones; straight quotes in the search count; a long quiz, level guide and filter block above the first session on phones. axe-core could not see the contrast problems because the text sits on an image.
  - *Found by a review of every text against the data (33 fixed, 3 optional ones skipped):* sessions described as "at sunset" at 18:30 when the sunset in Valencia is about 21:32; a quiet space claimed at a venue that has none; "closes the festival" before eight more sessions; "first live music of the festival" after live guitar in the classes; "until 06:00" on all three nights when only Saturday runs that late; unaccented "practica" in eight places.
  - *Still open (minor):* two tables repeat their heading as a caption; three optional wording fixes (a station name, a humidity note, the clean-up place).
- **Limits of AI seen:** it first checked the layout on desktop only, and the phone, the audit and the validators found the problems above. The bios are still fictional and formulaic. Every step is in `ai-log.md`.
