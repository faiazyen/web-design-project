# Review: Summerwave Festival 2027 (Project 133)

| | |
|---|---|
| **Reviewed project** | Summerwave Festival 2027, Project 133 (fictional three-day alternative music festival, Prague, 16–18 July 2027) |
| **Link** | No live address was supplied. We reviewed the delivered package `133.zip` ("NEON FINAL, Seminar 5 review submission" in its QA report), extracted, and opened from `web/index.html` |
| **Version reviewed** | `133.zip` received on 2026-12-01, 41 files, ten pages in `web/` (`web/js/app.js` is dated 2026-11-30 22:10 inside the archive) |
| **Reviewers** | Faiaz Hossain Mazumder Yen, Oscar Muz, Sebastian Betancur |
| **Reviewing team** | CZU Web Design team of the Atardecer Bachata Festival project |
| **Date** | 2026-12-15 (final version). Our first drafts are dated 2026-12-06 |

---

## 1. Methodology

**Methods used (four, two of them formal)**
1. **Cognitive walkthrough** of two key scenarios from the other team's `project-specification.md` (section 5), with the four questions at every step. Pages covered: Home, Performers, Performer Detail, Venues, Programme, Tickets, Free Ticket.
2. **Heuristic evaluation** with Nielsen's 10 usability heuristics on all ten pages: Home, Programme, Performers, Performer Detail, Venues, Tickets, Practical Information, Free Ticket, Search, Search Results.
3. **Accessibility check against WCAG 2.2 level AA**, by hand (keyboard only, focus, skip link, headings, labels, status messages) and with a tool (axe-core 4.14.0).
4. **Responsive check** at 320, 375, 768 and 1280 px, and at every width from 320 to 1440 px for the navigation.

**Devices and browsers**

| Device or window size | Browser and version | Look | Who |
|---|---|---|---|
| Laptop window, about 1280 px | Chrome and Firefox, by hand, through a local live server (first drafts, 2026-12-06) | Dark (the site has one look) | all three |
| 14 widths from 320 to 1440 px, among them phone 375×800, tablet 768–1099 px, laptop 1280×900 | Chromium 147 driven by Playwright, offline (external photos blocked); axe-core 4.14.0 | Dark | scripted run, scripts in `review/verify-133/` |

**Scenarios walked** (from the other team's specification)

| # | Scenario name and goal | Where it is described |
|---|---|---|
| 1 | Find a performer and performance information: find Neon Nectar and see when and where they play | `project-specification.md`, section 5, Key Scenario 2 (also `REVIEW-GUIDE.md`, scenario 1) |
| 2 | Compare tickets and enter the giveaway: compare the three passes and enter the Free Ticket giveaway | Section 5, Additional Scenario "Find Ticket Information" and Key Scenario 3 (also `REVIEW-GUIDE.md`, scenario 2) |

Key Scenario 1 (learn about the festival) was checked on Home only: dates, location and the three highlights match the programme data (see section 5).

**Severity scale**
- **Critical:** blocks a key scenario, breaks navigation, loses data, or makes the site unusable for a group of users (for example keyboard or screen reader users).
- **Major:** causes real difficulty or confusion, but a workaround exists.
- **Minor:** small inconvenience, inconsistency or polish.

**How we used AI, and how we verified it.** We used Claude Code (an AI assistant) in three ways: it compared our two first drafts with the other team's source code, it wrote and ran test scripts (Playwright and axe-core), and it helped with the wording of this file. It did not set severities on its own; we applied the scale above. Every finding in section 3 names the steps to repeat it in about a minute, and the script behind each number is in `review/verify-133/`. Four points from our first drafts did not survive these checks and were removed (section 6). Example: a draft said the menu button disappears on tablets. The script showed the button on every width from 320 to 1099 px and the menu opening on each; the cause of the wrong reading is a later CSS rule (`style.css:1252`) that overrides the earlier one (`style.css:989`). The first drafts came from a manual run by the team in Chrome and Firefox (both scenarios, keyboard use and focus). Things AI cannot replace, and which we did not do, are listed in section 6.

---

## 2. Scenario walkthroughs

### Scenario 1: Find a performer and performance information
Goal: find Neon Nectar and see when and where they play. Device: laptop (1280 px) and phone (375 px), same result. Completed: yes, with two small stumbles (F-02, F-03).

| Step | What we did | What happened (Q1 to Q4) | Problem ID |
|---|---|---|---|
| 1 | Home, then Performers (on the phone through the Menu button) | Q1 yes. Q2 yes: the label is clear and the Menu button is visible. Q3 yes. Q4 yes: "60 performers found". | |
| 2 | Typed "Neon Nectar", chose Darkwave | Q1 to Q3 yes: both controls have labels. Q4 yes for sighted users: one card, but the count reads "1 performers found" and is not announced to a screen reader. | F-07 |
| 3 | Opened the card | Q1 to Q3 yes: the name is a link. Q4 yes: Friday 16 July 2027, 14:00–14:50, River Stage, Darkwave. The page is thin and has no way back to the list. | F-03 |
| 4 | Followed the stage link, then "View Full Programme" | Stage link: yes, Venues page at River Stage. Programme link: Q3 maybe. The label says "Full", the page opens on Friday and River Stage only ("7 performances shown"). | F-02 |
| 5 | Pressed "Reset filters" | Q3 yes. Q4 yes: Friday, all stages, all genres, "20 performances shown". The other 40 performances need the ALL button. | F-02 |

### Scenario 2: Compare tickets and enter the giveaway
Goal: compare the passes and enter the Free Ticket giveaway. Device: laptop (1280 px) and phone (375 px), same result. Completed: yes.

| Step | What we did | What happened (Q1 to Q4) | Problem ID |
|---|---|---|---|
| 1 | Opened Tickets from the menu | Q1 to Q4 yes: three cards with 990, 2,290 and 3,490 CZK, the same prices as on Home. The intro uses project wording. | F-04 |
| 2 | Compared the cards | Q2 yes. Q3 maybe: the lists name different things, the Wave Pass does not say whether it includes stages and performances, the re-entry rule is missing, and no card has a button. | F-04 |
| 3 | Followed "Enter Giveaway" (below the cards) to Free Ticket | Q1 yes (there is also a "Free Ticket" button in the header). Q2 to Q4 yes: the form page opens. | |
| 4 | Submitted empty, with "abc", and with a valid address but no tick | Q1 to Q3 yes. Q4 maybe: each attempt is stopped by the browser's own bubble. The site's own messages never appear, and the bubble text differs by browser. | F-05 |
| 5 | Valid address, box ticked, submitted | Q4 yes: "You're in! … No data has been sent." in a live region, the form resets. It is clear that this is a demo. | |

---

## 3. Findings

Steps in "How identified" use the extracted `web/` folder. Screenshots are in `review/evidence-133/` (file name = ID).

| ID | Page or place | Finding | Severity | How identified | Justification (heuristic or WCAG) | Proposed modification |
|---|---|---|---|---|---|---|
| F-01 | Search and Search Results (`app.js:633–766`) | The search looks only at performer name, genre and stage name, stage descriptions, and four fixed keyword lists (11 words for Practical Information). Ordinary words that are on the site give "0 results": Prague, Friday, vegan, alcohol, accessible, tram, 13:00, Gate A, Holešovická, re-entry. Reversed words ("nectar neon") also give 0 although "Neon Nectar" exists. The page promises "important festival sections". | **Major** | Search scenario of the specification, 26 test queries. Steps: open `search-results.html?q=vegan`, then `?q=Prague`, then `?q=nectar neon`. Screenshot `F-01.png`. | Nielsen 7 (flexibility and efficiency of use), Nielsen 2 (visitors use everyday words). The specification promises a site-wide search. | Build the search index from the real page texts (Practical cards, Tickets, times, dates). Match every word of the query on its own, in any order. Accept close forms (accessible and accessibility). Add a search field to the desktop header. |
| F-02 | "View Full Programme" on Home and on Performer Detail; "Reset filters" on Programme | "View Full Programme" never shows the full programme. From Home it opens Friday only (20 of 60 performances). From Performer Detail it opens one day and one stage (7 of 60 for Neon Nectar). "Reset filters" returns to Friday even when the visitor was on All Days. | Minor | Walkthrough scenario 1, steps 4 and 5 (Q3 maybe). Steps: Performers, Neon Nectar, "View Full Programme", read "7 performances shown"; Home, "View Full Programme", read "20 performances shown"; Programme with All Days, "Reset filters", read the day. Screenshot `F-02.png`. | Nielsen 2 (match with the real world), Nielsen 3 (user control and freedom). A workaround exists: the ALL button. | Name the performer link by what it opens ("See River Stage on Friday"). Link Home to `programme.html?day=all` or call the link "Programme". Let "Reset filters" go back to All Days or name it "Back to Friday". |
| F-03 | Performer Detail (`performer-detail.html`) | There is no "Back to performers" link or breadcrumb, only the header menu. The only text is one generated sentence, the same pattern for all 60 performers ("X is a fictional Genre performer appearing at …"). The name appears twice (h1 and h2) and the left card is empty below the sentence at 1280 px. Key Scenario 2 ends on this page. | Minor | Walkthrough scenario 1, step 3. Steps: open any performer, look for a link to `performers.html` inside `main` (none). Screenshot `F-03.png`. | Nielsen 3 (user control and freedom), Nielsen 8 (minimalist design: repeated heading, empty space). The specification promises a performer description. | Add "All performers" above the h1. Write a short bio for each act. Remove the second heading. Show other acts on the same stage and day to keep the visitor exploring. |
| F-04 | Tickets (`tickets.html`), Practical Information ("Entry" card) | The three cards list different things: Day Ticket has stages, performances on the day and festival area; Weekend Pass has dates, stages and performances; Wave Pass has entry, priority entrance and merchandise, and does not say whether it includes stages. Practical Information says re-entry "depends on the ticket type shown on the Tickets page", but the Tickets page says nothing about re-entry. The intro says purchasing is "outside the scope of this client-side implementation" (project wording), and no card has an action. | Minor | Walkthrough scenario 2, steps 1 and 2. Steps: open Tickets and compare the lists; search the page text for "re-entry" (no match); read the "Entry" card on Practical Information. Screenshot `F-04.png`. | Nielsen 6 (recognition rather than recall: compare line by line), Nielsen 4 (same structure on every card), Nielsen 2 (no project jargon), Nielsen 10 (help). The specification's Target Group 2 needs "entry information". | Give every card the same four rows (days, stages, entry and re-entry, extras) and add the re-entry row. Write the intro in visitor language ("Tickets go on sale soon. Enter the giveaway for a chance of a free pass"). Add a button to each card (giveaway or "Notify me"). |
| F-05 | Free Ticket form (`free-ticket.html:144`, `app.js:563–626`) | The form has `required` and `type="email"` but no `novalidate`, so the browser stops the submit with its own bubble before the script runs. The script's messages ("Please enter your email address." and the others) and the message area stay empty for an empty field, for "abc" and for a missing tick. The bubble text and look differ by browser and language and disappear after a moment. | Minor | Walkthrough scenario 2, step 4. Steps: on Free Ticket press "Enter Giveaway" empty, with "abc", and with a valid address but no tick; the area under the form stays empty (scripted check). | Nielsen 9 (errors in plain words, next to the field), Nielsen 4. WCAG 3.3.1 and 3.3.3 (error identification and suggestion kept on the page). | Add `novalidate` to the form and keep the existing checks. Show each message next to its field with `aria-invalid` and `aria-describedby`, and move focus to the first invalid field. |
| F-06 | Performer Detail with an unknown id (`app.js:468–478`) | `performer-detail.html?id=nope` shows "Performer not found", but the "Performance" card with four dashes and the button "View Full Programme" stay, and nothing leads back to the performer list. The team's own QA report lists this as L01. | Minor | Open `performer-detail.html?id=nope`. Screenshot `F-06.png`. | Nielsen 9 (help users recover from errors). | Hide the card and the button when the id is unknown. Show "Back to all performers" and a link to Search. |
| F-07 | Performers page (`performers.html:146`, `app.js:372`) and the other result counters | The count `#performer-count` is a plain paragraph, so a screen reader announces nothing when the visitor types or changes the genre. The Programme page (`role="status"`) and the search summary (`aria-live`) do announce. The texts also read "1 performers found", "1 performances shown" and "1 results for". | Minor | Walkthrough scenario 1, step 2 (Q4 for a screen reader user). DOM check: no `role` or `aria-live` on the element or its four ancestors; typed "zzz" and read "0 performers found". | WCAG 4.1.3 Status Messages (AA), Nielsen 1 (visibility of system status), Nielsen 4 (the Programme does it, Performers does not). | Add `role="status"` to `#performer-count`. Write the singular form for one result ("1 performer found"). |
| F-08 | Header link state on child pages; empty timetable cells (`app.js:202`) | (a) `aria-current="page"` is set on the section link of child pages: "Performers" on Performer Detail and "Search" on Search Results, although each link points to another URL. (b) Empty timetable cells carry an `aria-label` on a `div` without a role; axe-core lists it as "aria-prohibited-attr" (needs review). | Minor | Source inspection of all ten pages; axe-core run on Programme (`06-keyboard-focus.js`). | WCAG 4.1.2 (name, role, value). | (a) Use `aria-current="true"` or none on child pages and keep `page` for the exact page. (b) Remove the `aria-label` and hide empty cells from assistive technology (`aria-hidden="true"`). |
| F-09 | Menu, headings, buttons on all pages | The same thing has different names. Menu "Venues", page title "Stages & Venues", filter "Stage", cards "River Stage". Giveaway: "Free Ticket" (menu), "Win a Free Ticket" (h1), "Free Ticket Giveaway" (Home button), "Enter Giveaway" (buttons). The specification itself says "Venues / Stages". | Minor | Heuristic pass over all ten pages, reading menu, h1 and button texts. | Nielsen 4 (consistency and standards). | Choose one term each: "Stages" in menu, heading and filters; "Free Ticket Giveaway" for every link and heading; "Enter Giveaway" only on the submit button. |
| F-10 | All dynamic pages (`app.js`), page heads | Without JavaScript, Programme and Performers show only "Loading …", Search Results and Performer Detail are empty, and below 1100 px the Menu button does nothing, so the menu cannot be opened. All 60 performer pages share one static title and description (the script changes only the title). No page has a canonical link, Open Graph tags or JSON-LD. | Minor | Scripted run with JavaScript switched off at 1280 and 375 px (`07-no-javascript.js`); search of the ten pages for `canonical`, `og:` and `ld+json` (no match). | WCAG principle 4 (robust). The course asks for content in the HTML and for SEO and AEO in the final project. | Generate the pages ahead of time, or put a static list of performers and programme in `<noscript>`. Show the menu links without JavaScript and hide them only after the script loads. Give each performer a unique title and description. Add canonical, Open Graph and JSON-LD. |
| F-11 | Photos in `style.css` | Nine photos from pexels.com (ten references) are loaded from the internet at 1000 or 2000 px width on every screen size. The package has no `web/images/` folder (the README says so). Offline, or if the host blocks hot-linking, all hero, stage and venue photos disappear (the pages stay readable). On phones the large files cost data. | Minor | Search of `style.css` for `https://`; run with all external requests blocked (pages readable, photos missing). | Responsiveness and performance; the course's final structure expects `web/images/`. | Download the photos (the licence allows it), resize them to 640 and 1280 px WebP, store them in `web/images/`, and serve the small one to phones. |

---

## 4. Summary

**By severity**

| Severity | Number of findings |
|---|---|
| Critical | 0 |
| Major | 1 |
| Minor | 10 |
| **Total** | **11** |

**By area**

| Area | Critical | Major | Minor |
|---|---|---|---|
| Information architecture and navigation | 0 | 0 | 1 (F-03) |
| Clarity of controls and interactions | 0 | 0 | 1 (F-02) |
| Responsiveness | 0 | 0 | 1 (F-11) |
| Basic accessibility | 0 | 0 | 2 (F-07, F-08) |
| Consistency | 0 | 0 | 1 (F-09) |
| Interactive functions | 0 | 1 (F-01) | 2 (F-05, F-06) |
| Content and data | 0 | 0 | 2 (F-04, F-10) |

**Top 3 priorities for the other team**
1. **F-01:** make the search find the words that are on the site (Prague, Friday, vegan, accessible) and ignore word order.
2. **F-02 and F-03:** make "View Full Programme" and "Reset filters" do what they say, and give Performer Detail a way back and a real description.
3. **F-04:** make the three passes comparable line by line and add the re-entry rule that Practical Information points to.

---

## 5. Positives (what works well)

- **Keyboard and focus:** the skip link appears at the top left on the first Tab, and all 365 keyboard stops on the ten pages (desktop, and phone with the menu open) show a visible focus ring.
- **Automated accessibility:** axe-core 4.14.0 found 0 violations on all ten pages at 375 and 1280 px, and there is no horizontal scrolling at 320, 375, 768 and 1280 px.
- **Navigation:** the Menu button opens the full navigation on every width from 320 to 1099 px, Escape closes it and returns the focus to the button, `aria-expanded` is updated, and the navigation is open from 1100 px.
- **Programme:** the day picker (FRI, SAT, SUN, ALL), the previous and next buttons and the stage and genre filters work together and are keyboard operable. The count is announced (`role="status"`). All 96 combinations the filters offer return at least one performance, so there is no dead end. On wide screens the three stages line up by time, on phones the cards stack.
- **Consistent content:** the three highlights on Home match the programme data, the prices are the same on Home and Tickets, every page has its own title, one h1, no skipped heading level and `lang="en"`.
- **Honest wording:** the giveaway confirmation says "No data has been sent", so the demo is clear.
- **Search page:** the query is repeated in the field, the count is announced, and a search without result suggests where to look.

---

## 6. Limits of this review

- We reviewed `133.zip` as named at the top, from the extracted folder in a browser, on a laptop and with device-width emulation. Our first drafts were written on 2026-12-06, the checks behind this version on 2026-12-15.
- We did not test: a screen reader, Safari, real phones and tablets, browser zoom at 200 percent and text spacing (WCAG 1.4.4, 1.4.12), voice control, a slow network, or real users. Playwright's Firefox and WebKit would not start on our computer, so the scripts use Chromium only; the Chrome and Firefox runs in our first drafts were by hand.
- The text over the home page photo looked readable in a screenshot, but its contrast was not measured: axe-core cannot compute it over a photo.
- We used the specification in the package root (`project-specification.md`). The package also holds a different, older copy in `specification/`.
- Points from our own first drafts that we could not reproduce and therefore left out: **4**.
  1. "The menu button is hidden between 768 and 1099 px": it is visible and working on every width (14 widths, `01-nav-widths.js`; screenshot `R-01-tablet-menu-820.png`). What remains is only duplicated navigation CSS (`style.css` lines 989, 1212, 1252, 1258), which is a code note and not a visitor problem.
  2. "No reset button in an empty filter result": the empty state cannot be reached, because all 96 combinations of day, stage and genre return at least one performance (`04-filter-combinations.js`).
  3. "Keyboard focus friction": all 365 keyboard stops show a visible focus ring (`06-keyboard-focus.js`), and we found no concrete defect.
  4. "Duplicate giveaway submissions": the giveaway is a demo that stores nothing, so blocking repeats would add nothing.
- One example word in a first draft ("wheelchair") is not on the Practical Information page, so it was replaced by words that are (accessible, vegan, tram).
- AI was a helper only. The steps and scripts for every finding are given so that a person can repeat them.
