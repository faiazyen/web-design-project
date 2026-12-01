# How we review another team's website (Seminar 6)

**Goal:** a `review.md` for the website we are assigned: (1) the methodology, (2) a list of findings. Every finding has a severity (critical, major, minor), how we found it, why it is a problem, and a concrete proposed change.

**Rules**
- We judge the product, not the people. Be specific, fair and kind. Also write down what works well.
- We use the other team's `project-specification.md` as the yardstick: what they promised (pages, functions, key scenarios) must work.
- AI may help, but nothing goes into `review.md` until a person has reproduced it and can defend it (see section 8).

---

## 1. The first 30 minutes after the link arrives

| Minutes | What | Who |
|---|---|---|
| 0 to 5 | Open the site on a phone and on a laptop. Open their `project-specification.md`. Write down their 2 key scenarios, their list of functions and their page list. | all three |
| 5 to 10 | Agree the split (section 7), create one shared findings sheet, give each person an ID prefix (A-01, B-01, C-01). | all three |
| 10 to 25 | Work in parallel on your own part. Take a screenshot for every problem (file name = ID). | each person |
| 25 to 30 | Read each other's first findings aloud, remove doubles, agree the severity of anything unclear. | all three |

After that: finish the methods, then check each other's findings (section 7), then write `review.md` from `review-template.md`.

---

## 2. Method 1: heuristic evaluation (Nielsen's 10 heuristics)

Go through the whole site once per heuristic group. Visit at least: home, a list page with filters or search, a detail page, a form, and the main navigation on a phone. Note every place where a heuristic is broken.

| # | Heuristic | What to look for on a festival or event website |
|---|---|---|
| 1 | Visibility of system status | After a filter, save, search or submit: is there a count, a message, a highlighted menu item? Does the page show where I am? |
| 2 | Match with the real world | Words a visitor uses (workshop, line-up, tickets, level). Dates, times and prices clear. No internal jargon. |
| 3 | User control and freedom | Can I undo or remove a saved item, clear filters, go back, leave a form, close a menu? |
| 4 | Consistency and standards | Same words, buttons, icons and layout on every page. Links look like links. Standard places for search and login. |
| 5 | Error prevention | Does the site stop mistakes before they happen (warnings, limits, confirmations, clash warnings, input hints)? |
| 6 | Recognition rather than recall | Labels are visible, not only placeholders. Options are shown, not remembered. Breadcrumbs. No need to remember details from the previous page. |
| 7 | Flexibility and efficiency | Search, filters, shortcuts, saved choices, keyboard use. Fast for experts, still clear for beginners. |
| 8 | Aesthetic and minimalist design | Clear hierarchy: dates, place and tickets first. No clutter. Text readable. Images support the content. |
| 9 | Help users with errors | Error messages in plain words, next to the field, saying what to do. Not only colour. |
| 10 | Help and documentation | FAQ, practical info, contact, hints where a task is unclear. Easy to find. |

For each problem write: place, what is wrong, heuristic number, severity.

---

## 3. Method 2: cognitive walkthrough of the 2 key scenarios

Take the 2 key scenarios from their specification. For each scenario:
1. Write the goal and the correct sequence of actions (step 1, 2, 3 ...), using their own scenario text.
2. Do the steps as a first-time visitor, on a phone for one scenario and on a laptop for the other.
3. At every step answer the four questions. Write yes, no or maybe, and why.

| Question | Meaning |
|---|---|
| Q1 | Will the visitor try to do the right thing at this point? (Do they know this step is needed?) |
| Q2 | Will they notice that the right action is available? (Is it visible?) |
| Q3 | Will they connect the action with what they want? (Are the label or icon clear?) |
| Q4 | After doing it, will they see that they are making progress? (Feedback, confirmation, next step) |

Every "no" or "maybe" becomes a finding. Also record if the scenario can be completed at all (that decides critical).

---

## 4. Method 3: accessibility check (WCAG 2.2 level AA, by hand and with tools)

**By hand (these catch what tools miss):**

| Check | How | WCAG criterion |
|---|---|---|
| Keyboard only | Put the mouse away. Use Tab, Shift+Tab, Enter, Space, Esc, arrow keys. Can I reach and use everything? Is the order logical? Is there a trap? | 2.1.1, 2.1.2, 2.4.3 |
| Focus visible | Is it always clear where the focus is? Is it hidden behind a sticky bar? | 2.4.7, 2.4.11 |
| Skip link | First Tab: is there a "skip to main content" link? | 2.4.1 |
| Headings | One h1, logical order, no skipped levels. Check with the browser's accessibility tree or an outline tool. | 1.3.1, 2.4.6 |
| Forms | Every field has a visible label. Errors are written next to the field and say how to fix it. | 1.3.1, 3.3.1, 3.3.2, 4.1.2 |
| Images | Meaningful images have a useful description, decorative ones an empty one. | 1.1.1 |
| Contrast | Text 4.5:1 (large text 3:1), buttons and icons 3:1. Check dark mode and text on photos too. Use the colour picker in the browser developer tools. | 1.4.3, 1.4.11 |
| Colour alone | Is anything shown only by colour (error, level, selected)? | 1.4.1 |
| Zoom 200 percent | Browser zoom to 200 percent: nothing is cut off or overlaps. | 1.4.4, 1.4.12 |
| Reflow at 320 px | Narrow window or phone: no sideways scrolling for normal content. | 1.4.10 |
| Target size | Buttons and links on a phone are easy to hit (at least 24 px, ideally 44 px). | 2.5.8 |
| Moving content | Carousels or video that move for more than 5 seconds can be paused. Motion respects the "reduce motion" setting. | 2.2.2, 2.3.3 |
| Page basics | Language is set, every page has a clear title, links make sense out of context. | 3.1.1, 2.4.2, 2.4.4 |

**With tools (they find only part of the problems, so they do not replace the hand checks):**
- Browser developer tools: Elements, then Accessibility pane; Rendering tab to switch dark mode and "reduce motion"; device toolbar for sizes.
- Lighthouse (Accessibility category) in Chrome.
- axe (axe DevTools browser extension). Open every issue it reports and reproduce it before using it as a finding.

---

## 5. Responsive and browser matrix

Test the home page, a list page, a detail page and a form at each size. Fill in a grid (page by size) with a tick or a problem ID.

| Size | Typical device | Check |
|---|---|---|
| 320 px | smallest phones | no sideways scroll, menu works, nothing cut off |
| 375 px | common phone | text readable, targets easy to hit, forms usable |
| 768 px | tablet | layout adapts, no wasted or broken space |
| 1280 px | laptop | layout uses the space, line length comfortable |

Also check: Day and Night looks if the site has them; portrait and landscape on one phone; at least two browsers (Chrome plus Safari or Firefox) and one real phone.

---

## 6. Severity scale

| Severity | Criteria | Example |
|---|---|---|
| **Critical** | Blocks a key scenario, breaks navigation, loses data, or makes the site unusable for a group (for example keyboard or screen reader users). | A button that cannot be used with the keyboard and is needed to finish scenario 1. |
| **Major** | Causes real difficulty, confusion or errors, but a workaround exists and the scenario can still be completed. | Error messages shown only at the top of the page, far from the field. |
| **Minor** | Small inconvenience, inconsistency or polish. | Two different words for the same button on two pages. |

If we disagree, we write down both views and the reason for the final choice.

---

## 7. Splitting the work among three people, and merging

| Person | Main part |
|---|---|
| Person 1 | Key scenario 1 (cognitive walkthrough), heuristics 1 to 5 |
| Person 2 | Key scenario 2 (cognitive walkthrough), heuristics 6 to 10 |
| Person 3 | Accessibility check, responsive and browser matrix |

- Everybody does the 5-minute first look and logs anything serious they see.
- One shared findings sheet, one row per finding, ID with the person's prefix.
- **Four eyes:** every finding is checked by a second person who did not find it. If they cannot reproduce it, it is removed or rewritten.
- Merge: remove doubles, agree severity, sort by severity, count by area for the summary.
- One person writes `review.md` from `review-template.md`, the others read it before we submit.

---

## 8. Checklist: verify AI suggestions before they go into the review

Use AI only as a helper (for example to remind us of heuristics, to suggest what to test, to polish wording). For every point AI gives:

- [ ] I reproduced it myself on the live site.
- [ ] I wrote down the browser, the device or window size, the look (Day or Night), and the exact steps.
- [ ] I took a screenshot or a short screen recording.
- [ ] I can justify it with a heuristic number or a WCAG criterion number.
- [ ] I checked that the site does not already handle it somewhere else.
- [ ] I rewrote it in my own words and made the proposed change concrete (what to change, where).
- [ ] If I could not reproduce it, I left it out and counted it under "Limits".
- [ ] The methodology section says what AI was used for and how we checked it.

---

## 9. Files in this kit

- `review-method.md`: this guide.
- `review-template.md`: the skeleton of `review.md`. Copy it to `review.md` (in the project root or as the course asks) and fill it in. Delete every line that starts with "Tip:" and the three example rows.
