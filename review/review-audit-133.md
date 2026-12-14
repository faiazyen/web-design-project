# Red-team audit of our two draft reviews of Project 133 (2026-12-15)

**Verdict: do not submit either draft as it is.** Submit `review/review.md` (merged, every point re-checked against the other team's code and in a browser). Reasons in short: one "Major" finding in the second draft is false, two findings in the first draft are not reproducible or overstated, and both drafts lack the AI-use statement, the limits and a link to the other team's specification that the course asks for.

Drafts audited: **Draft A** = `expert_evaluation_review.md` (7 findings), **Draft B** = `review.md` (4 findings). Package: `133.zip` (41 files). Scripts: `review/verify-133/`. Screenshots: `review/evidence-133/`.

## 1. What was checked

- Read the package: `REVIEW-GUIDE.md`, `QA-REPORT.md`, `project-specification.md`, `progress-04.md`, `README.md`, all ten pages, `app.js` (767 lines), `style.css` (1,300+ lines), `data.js`.
- Ran Chromium (Playwright) offline against the extracted folder: both scenarios at 1280 and 375 px, 14 viewport widths for the menu, 26 search queries, all 96 filter combinations, axe-core 4.14.0 on 10 pages at 375 and 1280 px, 365 keyboard stops, JavaScript switched off, target sizes, live regions.
- Not possible here: Firefox and WebKit (Playwright builds not installed), real devices, a screen reader.

## 2. Verdict per draft point

### Draft A (`expert_evaluation_review.md`)

| # | Claim (severity in draft) | Verdict | Evidence | Action in `review.md` |
|---|---|---|---|---|
| A1 | "View Full Programme" mislabelled, no back link (Major) | **True, severity too high** | Button text and `href="programme.html?day=…&stage=…"` (`app.js:549`); no link to `performers.html` in `main`. A workaround exists (ALL button, menu). Also true on Home (20 of 60). | F-02 and F-03, Minor |
| A2 | Search misses practical words (Major) | **True, one factual slip** | 0 results for vegan, alcohol, 13:00, Gate A, Holešovická, tram, accessible, Prague, Friday. But "wheelchair" is **not** on the Practical page (it says "reduced mobility"). 11 keywords: correct. | F-01, Major, with better examples |
| A3 | No reset in empty filter result; reset goes to Friday (Major) | **First half not reproducible** | All 96 combinations return at least 1 performance (minimum 1). The example "Pulse Stage with a genre that only plays elsewhere" does not exist. Second half is true, but their own `REVIEW-GUIDE.md` documents "Friday and all stages/genres" as the expected reset. | Dropped the first half; the second half is in F-02, Minor |
| A4 | Venues vs Stages (Minor) | **Partly true, overstated** | The h1 is "Stages & Venues", and the specification itself says "Venues / Stages". The "different buildings around Prague" worry is a guess: the page says all three stages share one festival area. | F-09, widened with the Free Ticket names |
| A5 | Tickets hard to compare, re-entry missing (Minor) | **True** | Three different bullet lists; "re-entry" appears on Practical (`practical.html:148`) and nowhere on Tickets. | F-04, plus project wording and no card action |
| A6 | Custom validation never used; duplicate entries (Minor) | **First half true, second half not a defect** | No `novalidate` (`free-ticket.html:144`); the message area stayed empty for 3 invalid attempts. Duplicates: the giveaway is a demo that stores nothing. | F-05; duplicates dropped |
| A7 | `aria-current` on Search Results (Minor) | **True, incomplete** | Same pattern on Performer Detail (`performer-detail.html:44`); fixing only one page would leave it inconsistent. | F-08 (a), both pages |

Other problems in Draft A: it says "two methods" and lists three; no AI-use statement; no devices, no limits, no positives, no step tables; its scenarios are its own ("Exploring the Lineup and Schedule") and not the ones in the other team's specification; the file name is not `review.md`.

### Draft B (`review.md`)

| # | Claim (severity in draft) | Verdict | Evidence | Action in `review.md` |
|---|---|---|---|---|
| B-F01 | Navigation unavailable on tablets, 768–1099 px (Major) | **False** | The menu button is visible and opens all 8 links on every width from 320 to 1099 px; Escape and an outside click close it and Escape returns focus to the button; at 1100 px and above the menu is open. Cause of the misreading: `style.css:989` hides the button at 768 px, but the later rule at `:1252` (`display:inline-flex`, same specificity) wins, and `:1268` hides it again only from 1100 px. Screenshot `R-01-tablet-menu-820.png`. | **Removed.** Only a code note remains (duplicated nav CSS). |
| B-F02 | Not-found state keeps empty details (Minor) | **True** | `performer-detail.html?id=nope`: four dashes and the programme button stay. Screenshot `F-06.png`. | F-06, Minor |
| B-F03 | Search matches only substrings (Minor) | **True** | "nectar neon" gives 0 results. | Merged into F-01 (together with A2 it is Major) |
| B-F04 | Keyboard focus and external assets (Minor) | **Not reproducible, too vague** | 365 keyboard stops on 10 pages: every one shows a visible focus ring. No concrete control is named. External assets are already the team's own L03. | **Removed.** Real issue found instead: hot-linked photos, F-11 |

Other problems in Draft B: no AI-use statement and no limits; no device table; no summary table; scenario 2 says invalid input gets "clear validation feedback", but what the visitor sees is only the browser's own bubble (the site's text never shows, F-05); the conclusion names F01 as the main issue, so it must change when F01 goes; the author line says "Faiaz Yen" (the other documents use the full name); the scenarios come from `REVIEW-GUIDE.md` and are not mapped to the specification's section 5. Its scenario notes are correct: re-running them gave one card for Neon Nectar plus Darkwave, Friday 14:00 on River Stage, and a reset to Friday with all stages and genres.

## 3. Checklist against the course brief

| Requirement | Draft A | Draft B | `review/review.md` |
|---|---|---|---|
| Walk through 2 key scenarios | Partly (own names, no steps) | Yes (5 steps, no questions) | Yes, step tables with Q1 to Q4, mapped to the specification |
| At least 2 formal methods | Says 2, lists 3 | Yes (3) | Yes (4) |
| Checks: navigation, controls, responsiveness, accessibility, consistency, interactive functions | Partly | Partly | All in the area table |
| Per finding: severity, how identified, justification, modification | Yes | Yes | Yes, plus repeat steps |
| Findings verified | 2 of 7 not (A3a, A2 slip) | 2 of 4 not (F01 false, F04 vague) | All 11 re-run |
| AI use and its verification | Missing | Missing | Section 1 |
| Devices and browsers, limits, positives | Missing | Partly | Sections 1, 5, 6 |

## 4. What both drafts missed (now in `review.md`)

F-07 (performer count not announced, "1 performers found"), F-08 (b) (`aria-label` on an empty `div`), F-10 (everything built by JavaScript, no navigation without it, generic metadata), F-11 (hot-linked photos, no `web/images/`), the thin Performer Detail page (F-03), and the project wording on Tickets (F-04).

## 5. Checked, and deliberately not a finding

- Target size (WCAG 2.5.8): the performer links on Programme are 22 px high, but no 24 px circle around them touches another target, so the spacing exception applies.
- axe-core: 0 violations on 10 pages; headings in order with one h1 per page; no horizontal scroll at 320, 375, 768, 1280 px; skip link visible on first Tab.
- The lilac "Performers" link in some screenshots is a hover state from the test mouse, not a bug.
- The package holds two different copies of the specification (`project-specification.md` and `specification/project-specification.md`); we used the root one (noted in section 6 of the review).

## 6. Hand check before you submit (the course says a person must verify every finding)

Each takes about a minute in Chrome. Open `web/index.html` from the extracted zip.

| ID | Do this | You should see |
|---|---|---|
| F-01 | Header, Search, type `Prague`; then `nectar neon`; then `neon nectar` | 0 results, 0 results, 1 result |
| F-02 | Performers, search `Neon Nectar`, open, click "View Full Programme"; then Home, "View Full Programme" | "7 performances shown"; "20 performances shown" |
| F-03 | On the Neon Nectar page, look for any link back to the performer list (not in the menu) | none; one short sentence only |
| F-04 | Tickets: compare the three lists; press Ctrl+F and type `re-entry`; then Practical Information, card "Entry" | no match on Tickets; the card sends you to Tickets |
| F-05 | Free Ticket: press "Enter Giveaway" with the empty form | a browser bubble; nothing appears under the form |
| F-06 | Change the address to `performer-detail.html?id=nope` | "Performer not found", four dashes, a programme button |
| F-07 | Performers, right-click the count, Inspect | a plain `<p>` without `role` or `aria-live`; "1 performers found" when one card is left |
| F-08 | In DevTools search `aria-current` on Performer Detail and on Search Results | the section link is marked "page" |
| F-09 | Read the menu, the Venues page heading and the giveaway buttons | Venues / Stages & Venues; Free Ticket / Win a Free Ticket / Enter Giveaway |
| F-10 | DevTools, three dots, Run command, "Disable JavaScript", reload Programme | "Loading programme…" and an empty list |
| F-11 | Open `web/css/style.css`, search `pexels` | 10 references to images.pexels.com |
| refuted F01 | Make the window 820 px wide | the Menu button is there and works |

If you did these checks, add this sentence to section 1 of `review.md`: "Each finding was reproduced by hand by a member of the team in Chrome, following the steps in the table." Do not add it if you did not.

## 7. Still open

- **Presentation file:** built as `review/presentation-seminar6.pptx` (6 slides, speaker notes, about 4 minutes; builder `scripts/make-deck-6.js`). It covers the methods, the major finding and three minor ones with severity, why they matter and the fix, AI use and its verification, and the priorities. The notes suggest who speaks (Faiaz slides 1–2, Oscar 3–4, Sebastian 5–6; change it as you like). The notes of slide 5 hold one sentence in square brackets about the hand check: say it only if you did the check. The course says the file must be submitted before the seminar and cannot be replaced there.
- Decide the date line in `review.md` (2026-12-15 is the date of this verification).
- Our own project: add a "trends and best practices" section to `documentation.md` before the final submission (unrelated to this review).
