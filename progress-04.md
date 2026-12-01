# Progress 04: Seminar 5 (review-ready version)

**Festival:** Atardecer Bachata Festival, Valencia, 25–27 June 2027. **Team:** Faiaz Hossain Mazumder Yen, Oscar Muz, Sebastian Betancur. **Date:** draft of 2026-12-01, final date [[FILL: submission date]].

**Live (any computer, no installation):** [https://faiazyen.github.io/web-design-project/web/](https://faiazyen.github.io/web-design-project/web/). **Offline:** open `web/index.html` by double-click. **Specification sent with the site:** `project-specification.md`. **Reviewed version:** [[FILL: git tag and commit of the frozen version]].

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
| Performer | `performers/<slug>.html` (64) | Built | photo for the 8 headliners [[FILL: photos delivered and their count]], illustrated avatar for the other 56 |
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
| 10 | Small features | Built (new) | countdown, demo newsletter, Tickets button on phones, per-session Add to calendar and Share. Hero loop video: [[FILL: built or dropped]] |

### 1.3 Content and data
- 3 days, 3 venues, 64 performers, 65 sessions, 4 passes, 5 places to stay, 4 travel texts, 12 FAQ answers, 8 Roots timeline entries. `data.json` is still the single source.
- Every performer has a new bio and every session a new text (see 1.4). The text is fictional and written by AI.
- Images: 12 illustrated avatars and 3 venue illustrations are the fallback for every picture. Photographs from Google Flow: [[FILL: photos delivered and their count, out of 25]].

### 1.4 What changed since Seminar 4
- **Feedback:** "between mid and high fidelity, still a prototype, needs to feel real." Everything below answers that.
- **Home page redesign:** full-width hero with a dark layer for the text, mood tiles for day and night, a lineup poster in large type, three days at a glance, venue tiles, a story section, pass cards, plan cards, a richer footer.
- **Page headers:** every inner page has a header with a photo (or a warm gradient until the photo exists).
- **Photo pipeline:** `scripts/optimize-images.py` turns Flow originals into small responsive WebP files and writes the image fields in `data.json`. The site uses the illustrations for any photo that is missing.
- **Timetable grid** on Programme: venues across, time down, one cell per session, the same filters as the list.
- **Ticket checkout** on Tickets: choose a pass, enter details, get an order number and demo tickets.
- **Countdown, demo newsletter, Tickets button on phones, per-session Add to calendar and Share.**
- **404 page, favicon set and web manifest.**
- **Search** covers Roots and FAQ, as the specification says.
- **Content:** new bios for all 64 performers, new texts for all 65 sessions, 12 FAQ answers (was 8), Roots timeline of 8 entries (was 5) with a story and a listening guide, a Privacy and cookies section, a June weather line.
- **Fonts:** Fraunces refined (softer, slightly wonky letters, italic for key words). The font pair is the same as before.

## 2. Known shortcomings
- **Photographs:** [[FILL: photos delivered and their count]]. Until a photo exists, the page shows the flat illustration. All photos are AI-generated. Only the 8 headliners show fictional faces. Everyone else is seen from behind, in silhouette or out of focus.
- **Everything personal is simulated.** Accounts, saved sessions, ticket orders and the newsletter address live in the browser only. No password, payment or email is handled. Clearing the site data removes them. Another browser or device starts empty. An order placed before logging in is a guest order and does not show in My Programme.
- **The map is a drawing**, not a real map. The walking times come from our invented coordinates.
- **Timetable only on wide screens** (900 px and more). On a phone the list is the view.
- **English only.** There is no Spanish version.
- **Hero loop video:** [[FILL: built or dropped]].
- **Content is fictional and written by AI.** The bios and session texts follow a pattern (where they teach, what they teach, one personal detail). A reader may notice.
- **The level quiz is a simple scoring guide.** It is not a validated test of dance level. It tells people to choose the lower level when unsure.
- **Browser coverage:** Firefox could not be run by script (see section 3). Safari was tested through the WebKit engine, not on a real Mac or iPhone. No screen reader was run by us yet. No real phone was used yet. The manual checks are planned (section 3).
- **Speed numbers come from lab tests** (a throttled simulation on a local server). [[FILL: Lighthouse scores of the final build, local and live]].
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
| Built site, offline | `python3 scripts/check-site.py`: links, assets, anchors, balanced tags, unique titles and descriptions, JSON-LD against visible text, sitemap, 30 colour pairs, image attributes, 404.html | PASS, 0 problems: 142 pages, 5,042 internal links, 1,096 asset references, 518 images with alt, width and height, 277 JSON-LD blocks, lowest contrast 4.81:1. Numbers are from before the photos. [[FILL: result after the photos are in, with the image size budgets]] |
| Page audit | `scripts/audit-pages.js` in a browser: all 142 pages at 320, 375, 768 and 1280 px (headings, labels, overflow, touch targets of at least 44 px, alt text, metadata) | The run found real problems: links 26 px high on the home page, a skipped heading level and a 24 px checkbox on Tickets. All fixed. [[FILL: final result of the 4-width audit]] |
| Accessibility rules | `scripts/axe-all.js`: axe-core on every page, with WCAG 2.0, 2.1 and 2.2 A and AA rules and best practices, plus 8 interactive states (search results, quiz result, timetable, map panel, login errors, My Programme with a clash, order confirmation, checkout errors) | First run (Chrome, 1280 px, Day, 150 scans): 1 problem, colour contrast 4.17:1 on timetable titles (link colour on a tinted cell). Fixed with the text colour and a coloured underline. [[FILL: final axe result: both widths, Day and Night]] |
| HTML validity | official W3C Nu validator, offline (`vnu.jar`) on all 143 documents (142 pages and `404.html`) | 0 errors, 0 warnings. The first run gave 149 warnings "Section lacks heading". Fixed: a full-width band without a heading is now a `div` |
| Speed | Lighthouse, phone preset, local server, before the photos | Home 100, 100, 100, 100 (largest paint 1.4 s). Programme 99, 100, 100, 100. Tickets 100, 100, 100, 100. Venues 100, 100, 100, 100 (performance, accessibility, best practices, SEO). [[FILL: scores of the final build with photos, local and live]] |
| Scenarios in real browser engines | `scripts/e2e-scenarios.js` (Playwright): home, Scenarios 1, 2 and 3, search for Roots and FAQ, level quiz, venue map, ticket checkout, Day/Night switch, newsletter, Timetable (wide) or menu and no sideways scroll (phone), and no errors in the console or the network. Phone 375 x 812 and desktop 1280 x 800 | WebKit (the engine of Safari): 25 of 25 steps passed. Chrome: 24 of 25 in the first run. The one failure was a connection reset on `logo.svg` caused by our single-thread test server. The server is now multi-threaded. [[FILL: result of the repeated Chrome run and of the run on the live site]] |

### 3.2 What could not be automated
- **Firefox:** Playwright's Firefox does not start on this Mac. It stops with "Could not find profile folder", also outside the sandbox and with another temporary folder. So Firefox is a manual check by Sebastian.
- **Real Safari, real phones, screen readers:** need people and devices (see 3.3).

### 3.3 Hand tests by Oscar and Sebastian (planned)
| Test | Who | Status |
|---|---|---|
| Scenarios 1 to 3 on a real iPhone (Safari) | Oscar | TO DO [[FILL: result and date]] |
| Scenarios 1 to 3 on a real Android phone (Chrome) | Oscar | TO DO [[FILL: result and date]] |
| Scenarios 1 and 2 in Firefox on a computer | Sebastian | TO DO [[FILL: result and date]] |
| Scenarios 1 and 2 with VoiceOver in Safari | Sebastian | TO DO [[FILL: result and date]] |
| Keyboard only: Tab through Home, Programme, Tickets, My Programme | Sebastian | TO DO [[FILL: result and date]] |
| Day/Night button on a real phone | Oscar | TO DO [[FILL: result and date]] |
| Read 10 random bios and 10 random session texts | Oscar | TO DO [[FILL: result and date]] |
| Specification compared with the site, statement by statement (`docs/evidence/spec-conformance.md`) | Faiaz | [[FILL: written, with the result]] |

## 4. Use of AI and how we checked it
- **What AI (Claude Code) did:** planned the work, wrote the page generator, the CSS, the JavaScript, the check scripts and the image and font tools, rewrote the bios and session texts, wrote the prompts for Google Flow, and drafted the documents.
- **What the team did:** decided the plan and the answers it needed (about a week, fictional faces only for the 8 headliners, keep and refine the fonts, include checkout, timetable and the small features). We make the photographs in Google Flow from `docs/flow-prompt-pack.md`: [[FILL: who generated which images]]. We run the hand tests and write the review.
- **How each kind of output was checked:**

| Output | Check |
|---|---|
| Code (pages, CSS, JavaScript) | the scripts in section 3, the three key scenarios in WebKit and Chrome at two sizes, and screenshots read by a person |
| Texts (bios, sessions, FAQ, Roots) | the data validator (length, duplicates, banned real names), a match of every city, partner and duration to the data fields, and a sample read by Oscar |
| Photographs | a per-image checklist (hands, faces, instruments, lettering, watermark), credits and prompt IDs in `docs/image-prompts.md` [[FILL: record filled for each delivered image]] |
| Numbers in the documents | matched to the output of the scripts |

- **Accepted:** the generator approach, the layout, the checkout and the timetable. **Modified after testing:** the items listed under "errors found". **Rejected:** replacing the font pair, card fields in the checkout, stock photos.
- **Errors found in AI output this round:**
  - the timetable first lost two sessions that start at 00:10, 01:40 or 03:10 (30-minute rows). It now uses 5-minute rows;
  - timetable titles had too little colour contrast (4.17:1);
  - 149 sections without a heading, and a heading level skipped on Tickets;
  - a 24 px checkbox and links 26 px high;
  - the search skipped Roots and FAQ although the specification says it covers them.
- **Limits of AI seen:** it first checked the layout on desktop only, and the phone, the audit and the validators found the problems above. The bios are still fictional and formulaic. Every step is in `ai-log.md`.
