# Specification against the site (Seminar 5)

Every requirement of `project-specification.md` is listed with the place in the site and how it was checked. **E2E** = `scripts/e2e-scenarios.js` (Playwright, WebKit and Chromium, 375 and 1280 px). **Site check** = `scripts/check-site.py`. **Audit** = `scripts/audit-pages.js` (142 pages, 4 widths). **Axe** = `scripts/axe-all.js`. **Data** = `scripts/validate-data.py`. **W3C** = the official validator (Nu), offline, on all 143 documents. "By hand" means a person has to look; the person and date go in `progress-04.md`.

## 2 and 4. Purpose and information architecture

| Requirement | Where | Checked by | Result |
|---|---|---|---|
| 13 page types: Home, Programme, session, Performers, performer, Venues, venue, Roots, Practical info, Tickets, My Programme, Log in / Sign up, Search results | `web/` (142 files) | Site check (sitemap lists 140, all files exist), build script | Pass |
| Each session, performer and venue has its own page | `sessions/`, `performers/`, `venues/` | Site check, E2E (opens a session, a DJ and an instructor page) | Pass |
| Main navigation: Programme, Performers, Venues, Roots, Practical info, My Programme; Tickets as a button; search and login status in every header | header of every page | Audit (all pages have the header, skip link, one h1) | Pass |
| Footer: Practical info, Tickets, dates, location, contact email | footer of every page | Site check (links resolve), Audit | Pass |
| Breadcrumbs on every page except Home, current page marked `aria-current` | every page | Site check (breadcrumb text equals visible text), Axe | Pass |
| Search breadcrumb reads "Search results for <query>" | `search.html` | E2E (Search step), by hand | Pass |
| Session ⇄ performer ⇄ venue links in both directions | session, performer and venue pages | Site check (3,800+ links resolve), E2E | Pass |
| Save sends a logged-out visitor to log in and back, and finishes the save | `login.html`, `site.js` | E2E Scenario 1 | Pass |
| My Programme asks a logged-out visitor to log in | `my-programme.html` | E2E Scenario 6 | Pass |
| Search covers sessions, performers, venues, Roots and FAQ | `search.html` | E2E (queries "marisol", "requinto", "cloakroom") | Pass |
| Accessibility facts on each venue page and in Practical info | venue pages, `practical.html#accessibility` | E2E Scenario 4 | Pass |
| Home links to Programme, Tickets and Roots | home page | Site check | Pass |
| Simulated sign-up and login, steps 1 to 8 (no password stored, "Demo only" notice, header shows "Hi, name" and Log out) | `login.html`, `site.js` | E2E Scenarios 1 and 6, by hand | Pass |
| Mobile first, no horizontal overflow at 320 px | all pages | Audit at 320, 375, 768, 1280 px (0 problems) | Pass |
| One h1 per page, no skipped heading levels, every control labelled | all pages | Audit, W3C, Axe | Pass |
| Every page has title, description, canonical, Open Graph | all pages | Audit, Site check (titles and descriptions unique) | Pass |
| JSON-LD matches the visible text | all pages | Site check (277 blocks) | Pass |
| Works from `file://` | all pages | E2E run with `BASE=file://…` | See `docs/evidence/e2e-file.json` |
| No external requests (fonts, scripts, images) | all pages | Site check, E2E (no failed requests) | Pass |

## 5. Interactive functions

| # | Function | Where | Checked by | Result |
|---|---|---|---|---|
| 1 | Programme filters (day, venue, type, level, role, Day/Night), count, clear all; Timetable view | `programme.html` | E2E Scenarios 1 and 2, Timetable step (65 cells, filters dim cells and hide empty days), Axe on the timetable state | Pass |
| 2 | Search (header field, results grouped, accent- and case-insensitive) | every header, `search.html` | E2E Scenario 3, Search step | Pass |
| 3 | My Programme: save, remove, clash warning, `.ics` download, kept per account | `my-programme.html` | E2E Scenarios 1 and 6, Axe on a page with a clash, by hand for the `.ics` file | Pass |
| 4 | Day/Night theme, follows the system, remembered | header button | E2E (Day/Night step, kept after reload), Axe in both themes, dark system setting in Chrome | Pass |
| 5 | "Which level am I?" quiz | `programme.html` | E2E (quiz applies the workshop filters), Axe on the result state | Pass |
| 6 | Interactive venue map and day picker | `venues.html` | E2E (pin, panel, Saturday list of 6), Axe on the panel state | Pass |
| 7 | FAQ accordion with native `<details>` | `practical.html#faq` | E2E Scenario 4 (12 questions), W3C | Pass |
| 8 | Simulated sign-up and login | `login.html` | E2E Scenarios 1 and 6, Axe on the error state | Pass |
| 9 | Simulated ticket checkout, order kept in the browser, tickets, My tickets | `tickets.html`, `my-programme.html` | E2E (validation error, order, 4 demo tickets, My Programme lists the order), Axe on both states | Pass |
| 10 | Countdown, demo newsletter, sticky Tickets button, per-session Add to calendar and Share | home, footer, session pages | E2E (countdown, newsletter step), by hand (Share on a phone, `.ics` import) | Pass, share by hand |

## 6. Scenarios

| Scenario | Checked by | Result |
|---|---|---|
| 1 First-timer, beginner follower (key) | E2E Scenario 1, phone and desktop, WebKit and Chromium | Pass |
| 2 Experienced dancer, evening (key) | E2E Scenario 2 | Pass |
| 3 Returning visitor searching by name (key) | E2E Scenario 3 | Pass |
| 4 Access before booking | E2E Scenario 4 and 5 step | Pass |
| 5 Group planning the trip | E2E Scenario 4 and 5 step | Pass |
| 6 Returning visitor logs in | E2E Scenario 6 | Pass |
| 7 Ordering passes for the group | E2E checkout step | Pass |

## 7. Data model

| Requirement | Checked by | Result |
|---|---|---|
| 3 days, 3 venues, 64 performers, 65 items, all references resolve, no overlaps, no double booking, dayId and dayPart match the start, workshop times | Data (`PASS, 0 errors, 0 warnings`) | Pass |
| `data.xml` equals `data.json` | `scripts/json-to-xml.py` | Pass |
| Every image has `alt`, `credit`, `source` and an existing file | Data | Pass (photos: after delivery, see `progress-04.md`) |
| Every bio and description is unique and within length | Data | Pass |

## Known gaps against the specification
- Firefox could not be started by the test tool on this computer. The same checks were run in Chromium and WebKit (the Safari engine). Firefox is a hand check.
- The `.ics` import into a real calendar app and the Share sheet on a phone are hand checks.
