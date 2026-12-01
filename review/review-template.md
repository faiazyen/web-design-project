# Review: [project name]

*Tip: copy this file to `review.md`, fill it in, and delete every line that starts with "Tip:" and the three EXAMPLE rows in section 3.*

| | |
|---|---|
| **Reviewed project** | [name of the festival or site] |
| **Link** | [live address of the website] |
| **Version reviewed** | [date and time we opened it, or the commit or zip name] |
| **Reviewers** | [name 1], [name 2], [name 3] |
| **Reviewing team** | [our team name] |
| **Date** | [YYYY-MM-DD] |

---

## 1. Methodology

**Methods used (at least two formal methods)**
1. Heuristic evaluation with Nielsen's 10 usability heuristics. Pages covered: [list].
2. Cognitive walkthrough of the 2 key scenarios, using the other team's `project-specification.md`.
3. Accessibility check against WCAG 2.2 level AA, by hand (keyboard only, focus, headings, labels, contrast, zoom 200 percent, reflow at 320 px) and with tools (browser developer tools, Lighthouse, axe).
4. Responsive check at 320, 375, 768 and 1280 px.

**Devices and browsers**

| Device or window size | Browser and version | Look (Day or Night, if offered) | Who |
|---|---|---|---|
| [phone, 375 px] | [Safari or Chrome] | [Day] | [name] |
| [laptop, 1280 px] | [Chrome] | [Day, Night] | [name] |
| [add rows] | | | |

**Scenarios walked** (from the other team's specification)

| # | Scenario name and goal | Where it is described |
|---|---|---|
| 1 | [name: goal] | [section of their specification] |
| 2 | [name: goal] | [section of their specification] |

**Severity scale**
- **Critical:** blocks a key scenario, breaks navigation, loses data, or makes the site unusable for a group of users (for example keyboard or screen reader users).
- **Major:** causes real difficulty or confusion, but a workaround exists.
- **Minor:** small inconvenience, inconsistency or polish.

**How we used AI, and how we verified it**
[For example: AI reminded us of the heuristics and helped us polish the wording. Every finding below was reproduced by at least two of us on the live site, with browser, size and steps noted, and has a screenshot. Suggestions we could not reproduce were left out.]

---

## 2. Scenario walkthroughs

*Tip: for every step answer the four questions of the cognitive walkthrough in the "What happened" column: Q1 will the user try the right thing, Q2 will they notice the action, Q3 will they connect it to their goal, Q4 will they see progress. Put the finding ID in the last column when something goes wrong.*

### Scenario 1: [name]
Goal: [what the user wants]. Device: [phone or laptop]. Completed: [yes, no, with difficulty].

| Step | What we did | What happened (Q1 to Q4) | Problem ID |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

### Scenario 2: [name]
Goal: [what the user wants]. Device: [phone or laptop]. Completed: [yes, no, with difficulty].

| Step | What we did | What happened (Q1 to Q4) | Problem ID |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

---

## 3. Findings

*Tip: one row per finding, sorted by severity (critical first). Justification names a heuristic number (Nielsen 1 to 10) or a WCAG criterion number. The proposed modification must say what to change and where.*

| ID | Page or place | Finding | Severity | How identified | Justification (heuristic or WCAG) | Proposed modification |
|---|---|---|---|---|---|---|
| **EXAMPLE, delete** E-01 | Phone menu, every page | At 375 px the menu button cannot be opened with the keyboard: it gets no focus and Enter does nothing, so the main navigation is out of reach. | Critical | Keyboard-only run at 375 px, scenario 1 step 1 (walkthrough) | WCAG 2.1.1 Keyboard; blocks scenario 1 | Use a real `button` element with `aria-expanded`, make it focusable and open it with Enter and Space. |
| **EXAMPLE, delete** E-02 | Sign-up form | A wrong email shows a red message only at the top of the page, not next to the field, and it does not say how to fix it. | Major | Form test and heuristic pass, scenario 1 step 4 | Nielsen 9 (help users with errors); WCAG 3.3.1 Error Identification, 3.3.3 Error Suggestion | Show the message in text next to the field, link it to the field with `aria-describedby`, say what is expected (for example "name@example.com"), and move focus to the first invalid field. |
| **EXAMPLE, delete** E-03 | Programme list | After choosing a level filter the list changes but nothing tells the visitor how many items are shown. | Minor | Heuristic pass, scenario 2 step 3 | Nielsen 1 (visibility of system status) | Add a line above the list such as "Showing 12 of 65 sessions" that updates after each change and is announced to screen readers. |
| F-01 | | | | | | |
| F-02 | | | | | | |
| F-03 | | | | | | |

*Tip: add screenshots in a folder next to this file named after the ID (F-01.png) and refer to them in "How identified" if useful.*

---

## 4. Summary

**By severity**

| Severity | Number of findings |
|---|---|
| Critical | |
| Major | |
| Minor | |
| **Total** | |

**By area**

| Area | Critical | Major | Minor |
|---|---|---|---|
| Information architecture and navigation | | | |
| Clarity of controls and interactions | | | |
| Responsiveness | | | |
| Basic accessibility | | | |
| Consistency | | | |
| Interactive functions | | | |
| Content and data | | | |

**Top 3 priorities for the other team**
1. [ID and one sentence]
2. [ID and one sentence]
3. [ID and one sentence]

---

## 5. Positives (what works well)

*Tip: be specific. Name the page or function and why it helps the user.*

- [Positive 1]
- [Positive 2]
- [Positive 3]

---

## 6. Limits of this review

- We reviewed the version named at the top, on [devices and browsers], in [time spent].
- We did not test: [for example a screen reader, other browsers, slow networks, real users].
- Findings we could not reproduce (left out): [number or list].
- AI was a helper only. All findings were checked by a person.
