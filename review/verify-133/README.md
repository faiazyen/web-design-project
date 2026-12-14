# Verification scripts for the review of Project 133

These scripts repeat the checks behind `review/review.md` (Seminar 6). They are tools on our own computer, not part of our website.

Run (Node 18 or newer, Playwright and axe-core installed somewhere, for example with `npm i playwright axe-core` in a scratch folder):

```bash
SITE133=/path/to/the/extracted/package/web NODE_PATH=/path/to/scratch/node_modules node 01-nav-widths.js
```

Set `W=375` to run a script at phone width. External requests are blocked, so every run is offline.

| Script | What it checks | Finding |
|---|---|---|
| `01-nav-widths.js` | Menu button and navigation at 14 widths from 320 to 1440 px | draft point refuted (no finding) |
| `02-scenarios.js` | Both key scenarios step by step, the not-found state, the giveaway validation | F-02, F-03, F-04, F-05, F-06 |
| `03-search-queries.js` | 26 search queries and the performer name search | F-01 |
| `04-filter-combinations.js` | All 96 day, stage and genre combinations of the Programme | draft point refuted (no finding) |
| `05-axe-and-overflow.js` | axe-core on 10 pages, horizontal overflow at 320, 375, 768, 1280 px | positives |
| `06-keyboard-focus.js` | 365 keyboard stops: is a focus indicator visible? axe sanity run | draft point refuted, F-08 |
| `07-no-javascript.js` | Pages with JavaScript switched off | F-10 |
| `08-target-size.js` | WCAG 2.2 target size (24 px) with the spacing exception | no finding |
| `09-status-region-skiplink-contrast.js` | Live region of the performer count, skip link, contrast items axe cannot decide | F-07 |
| `10-headings-home-link-targets.js` | Heading levels, Home "View Full Programme", data behind the Home highlights | F-02 |

Playwright's Firefox and WebKit would not start on our Mac, so all runs use Chromium.
