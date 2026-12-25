# AI Log

Format per entry: **Prompt → What AI did → How I checked → Accepted / Rejected.**

## 2026-10-19 — Setup (Claude Code, Sonnet 5.5)

### 1. Which GitHub account is active?
- **AI did:** ran `gh auth status`; reported account `faiazyen`, HTTPS, scopes `repo`, `workflow`, `read:org`, `gist`.
- **Checked:** read the command output myself.
- **Accepted:** yes.

### 2. Create a GitHub repo for this folder
- **AI did:** found the folder empty, asked for name and visibility, then created public repo `web-design-project` with a one-line README.
- **Checked:** opened the repo link; `gh` reported it public.
- **Accepted:** yes.

### 3. Separate `bachata-festival` repo (rejected)
- **AI did:** created a *private* `bachata-festival` repo and cloned it, which went against my instruction that repos be public. After I corrected it, it switched the repo to public. The first push failed with `403 repository is disabled`; a retry minutes later worked.
- **Checked:** `gh repo view` for visibility, `git ls-remote` to compare hashes.
- **Rejected:** I decided to keep the project name **web-design-project** and not use `bachata-festival`. That repo is unused.
- **Lesson:** state visibility explicitly; verify local and remote match after every push.

### 5. Festival identity options
- **AI did:** proposed three fictional festivals (Sabor del Mar in Valencia, Noches de Bachata in Berlin, Raíces in Santo Domingo) with name, edition, location, dates, character, genres and themes, and recommended A.
- **Checked:** I compared them against site workload, imagery and WCAG AA contrast.
- **Accepted:** location, edition and dates from A; genres and themes from C.
- **Rejected:** B (dark neon theme, harder AA contrast) and the Santo Domingo location.
- **Follow-up from me:** "theme of the sea" and "theme of number C". AI read this as two themes together (the sea plus C's roots and heritage) and made both explicit in the themes row.
- **AI then:** wrote section 1 of `project-specification.md`. It invented the merged working name "Raíces del Mar", which I have not yet confirmed.

### 6. Audience, sitemap, navigation and search
- **AI did:** I chose to keep the name "Raíces del Mar". AI wrote sections 2–5 of the spec: three audiences, goals with testable checks, a 12-page sitemap, navigation and breadcrumb rules, and search behaviour.
- **Design choice to check:** artist and workshop detail pages are one template each, filled from `?id=` and `data.js`, which keeps the site build-free and `file://`-safe.
- **Flagged by AI:** the final brief's list of required sections was not available, so the sitemap carries an assumption note to confirm.
- **Checked:** I need to compare the sitemap with the final brief. Not done yet.

### 4. Project setup in this repo
- **AI did:** created the required folder structure, `CLAUDE.md` with the project rules, and this log.
- **Checked:** reviewed the rules against the brief (no build, `file://`, semantic HTML, AI logging).
- **Accepted:** yes.

## 2026-10-19 – Install project rules and skills; analyse reference site – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), Firecrawl scrape of a reference site
- Prompt (short): "Inspect this festival website A to Z, every page and its structure"; paste of CLAUDE.md rules and the ai-log and quality-gate skills.
- What AI produced: `CLAUDE.md` (replaced my earlier version with the supplied rules, kept the public-repo and commit-and-push rule), `.claude/skills/ai-log/SKILL.md`, `.claude/skills/quality-gate/SKILL.md`, and a private inspiration note kept outside the repo (sitemap, patterns, gaps, proposed adaptations).
- How we verified it: page lists and links came from the scraped home-page link list; 19 of the linked pages returned HTTP 200. Facts in the analysis were checked against the scraped text. Not yet checked visually in a browser.
- Accepted: pending review by the user.
- Modified (what and why): none yet.
- Rejected (what and why): `/terms`, `/privacy` and `/hq` were not analysed (legal text and a private dashboard).
- Errors/limitations found: Firecrawl rate-limited the first batch (`429`), so nine pages were retried, and the last 11 pages were read as summaries, not full text. Visual design, fonts and the interactive maps were not inspected. `scripts/validate-data.py` and `scripts/build-data.py`, which the rules and the quality-gate skill call, do not exist yet.

## 2026-10-19 – Name check, concept decisions, deeper reference analysis – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), Firecrawl search and scrape, built-in browser
- Prompt (short): check the name for clashes; suggest new names; analyse the reference site further for visual identity and ideas we are missing.
- What AI produced: six candidate names; a rename recommendation; sections 7 and 8 added to a private inspiration note kept outside the repo (visual and navigation findings, 14 vibe ideas).
- How we verified it: name searches (5 results each) dropped three names that already exist (Ola Latina, Sal y Sol, Brisa Bachata) and found a real festival "RAICES" (5th edition) that clashed with our first name. The reference site's navigation, fonts and the missing search and breadcrumbs were checked in the live page DOM, not only from scraped text. Excerpt-level search is not proof, so the team must still search the chosen name by hand.
- Accepted (team decisions, by Faiaz): name **Latino Mar Bachata Festival**; dates Fri 25 – Sun 27 June 2027; genres bachata dominicana, sensual, moderna plus salsa; character social-first, beginner-friendly, sea by day and club by night; keep the Roots page and the sustainability note; drop the partners row, the Volunteers page and talks and live music as item types. Team concept call with B and C: done.
- Reason for the concept (Faiaz, in own words): a Latin bachata festival where people from around the world come to dance. Valencia is a clean, modern Spanish city with good sea access, so there is outdoor dancing by the sea and indoor dancing at night, with bars, artists, shows and DJs playing bachata, Latin American music and salsa.
- Modified: none yet.
- Rejected: the name "Raíces del Mar" (clashes with the real festival RAICES); the 4-day length (brief asks for 3 days).
- Errors/limitations found: browser inspection did not show the dropdown contents except Support, which lists FAQ. The earlier JSON extraction of the nav menu disagreed with the live page and was discarded. Open: names of team members B and C not yet provided; edition number (1st) not yet confirmed.

## 2026-10-19 – Step 1.1 Lock the concept – Claude Code (chat), decided by the team
- Tool/model: Claude Code (Sonnet 5.5); Firecrawl web search
- Prompt (short): asked for concept options for a fictional bachata festival, then for new names after a clash was found.
- What AI produced: three concepts (Valencia, Berlin, Santo Domingo), six name candidates.
- How we verified it: web searches per name (5–8 results each). A real festival "RAICES" (5th edition) clashed with the first name, so it was rejected. Three further names (Ola Latina, Sal y Sol, Brisa Bachata) already exist. Exact search for "Latino Mar Bachata Festival" found no match. The team still searches by hand.
- Accepted: Valencia location with the Dominican-roots theme; name Latino Mar Bachata Festival; 3 days, 25–27 June 2027. Decided by Faiaz after the team call with Oscar Muz and Sebastian Betancur.
- Modified (what and why): date range cut from 4 days to 3 because the brief asks for 3.
- Rejected (what and why): Berlin concept (dark neon, harder AA contrast, too different from the team's vision); the name "Raíces del Mar" (clash with RAICES).
- Errors/limitations found: the brief asks for 5 concepts; AI gave 3. Search results were excerpts only.
- Reason for the choice (Faiaz): a Latin bachata festival where people from around the world come to dance. Valencia is clean and modern with good sea access, so dancing outdoors by the sea and indoors at night, with bars, artists, shows and DJs playing bachata, Latin music and salsa.

## 2026-10-19 – Step 1.2 Draft the specification – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): write `project-specification.md` with the 9 required sections for the chosen concept; the sitemap must include all pages named in the brief.
- What AI produced: the spec with 9 sections, a 17-page sitemap, 4 target groups, 7 interactive functions, 5 scenarios (3 KEY), data model summary.
- How we verified it: AI re-read the brief line by line: identity table has the 6 fields; sitemap includes Home, Programme with day/venue/type/level filters, item detail, performers and venues lists and details, six practical pages, search on every page plus results page, My Programme, and breadcrumbs; every scenario has user type, goal, situation and outcome; every function names its user need. Independent review by B and C is still to do.
- Accepted: pending B and C review.
- Modified (what and why): an earlier free-form draft was replaced because it did not follow the 9-section structure. Detail URLs changed from `?id=` to `?slug=` to match the brief's schema step. Timezone Europe/Madrid instead of the brief's Europe/Prague (our festival is in Valencia; both are UTC+02:00 in June).
- Rejected (what and why): Volunteers page, partners row, talks as item types (team decision, not needed for the brief).
- Errors/limitations found: B and C role assignment for Oscar Muz and Sebastian Betancur not yet confirmed. Section 9 is partly filled and needs validator results.

## 2026-10-19 – Step 1.4 Propose the data schema – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): propose a JSON schema for `data.json` with ids, slugs, ISO 8601 times with timezone, address fields, performer and venue references, and fields for every filter. Do not generate data.
- What AI produced: `docs/data-schema.md` with field tables for festival, days, categories, venues, performers, programme items, one example record per entity, and a self-check table mapping every spec feature and scenario to fields.
- How we verified it: mapped each filter, search, function and scenario in the spec to a field; all rows answered. Examples are valid JSON by inspection; the validator will test real data.
- Accepted: waiting for Faiaz's approval.
- Modified (what and why): none yet.
- Rejected (what and why): none yet.
- Errors/limitations found: none yet. Data has not been generated (the brief says to wait for approval).

## 2026-10-19 – Step 1.5 Generate the data – Claude Code
- Tool/model: Claude Code (Sonnet 5.5). A one-off Python generator (kept outside the repo, in the session scratchpad) produced `data.json` from hand-written content lists.
- Prompt (short): generate `data.json` from the approved schema: 3 days, 3 venues, 64 performers, 72 programme items; fictional names only; every performer in at least one item; no venue overlaps; no performer in two places at once.
- What AI produced: `data.json` with 3 venues, 64 performers (22 instructors, 14 DJs, 6 bands, 6 singers, 16 show teams) and 72 items (36 workshops, 27 socials, 9 shows), plus festival content (tickets, accommodation, travel, FAQ, code of conduct, accessibility, sustainability, roots).
- How we verified it: `python3 scripts/validate-data.py`. First run: **9 errors** (8 after-midnight sets with the wrong `dayId`, 1 set starting on 28 June). Final run: 0 errors, 0 warnings. 10 random records read by hand. Scenario 1, 2 and 3 checked against real records.
- Accepted: the schema, the venue and performer mix, the content structure.
- Modified (what and why): added a programme-day rule (06:00 to 06:00) to the schema and the spec, because the validator showed the schema had no rule for sets after midnight. Changed `dayPart` so that 00:00–05:59 counts as night (a 01:30 set had been labelled day). Removed an internal note ("the team will confirm this fact") from the visible Roots text.
- Rejected (what and why): nothing rejected so far. Image files do not exist yet: the `src` paths in `data.json` are planned paths for AI-generated images, to be created and credited later.
- Errors/limitations found: performer bios and event descriptions are short and somewhat formulaic and need a human pass. Travel facts (airport metro time) and the 2019 UNESCO listing in the Roots timeline must be checked before publishing. Fictional venue and performer names were not individually searched online.

## 2026-10-19 – Step 1.5 Write and test the validator – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): write `scripts/validate-data.py` that checks the rules plus minimum counts, duplicate ids and slugs, and dates inside the festival range; run it and show the output.
- What AI produced: `scripts/validate-data.py` (standard library only, exit code 1 on any error).
- How we verified it: ran it on the real data (PASS), then on 11 deliberately broken copies. It failed all 11 with a clear message: venue overlap, performer double-booking, unknown performer id, duplicate slug, unused performer, beginner workshop at 02:00, real artist name, date outside the range, wrong `dayPart`, wrong UTC offset, too few performers.
- Accepted: the validator as written.
- Modified (what and why): the date and `dayPart` checks were rewritten for the programme-day rule after the first run.
- Rejected (what and why): none.
- Errors/limitations found: the real-artist list is a short blocklist of well-known names and cannot guarantee no clash with any real person. The validator checks structure and logic, not whether the text makes sense.

## 2026-10-19 – Step 1.6 Data for the website – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): write `scripts/build-data.py` that converts `data.json` into `web/js/data.js` as `window.FESTIVAL_DATA = {...};` with a generated-file header.
- What AI produced: `scripts/build-data.py` and the generated `web/js/data.js` (about 110 KB).
- How we verified it: ran the script, read the header and the end of the file, and confirmed the file parses as JavaScript (a one-off check in a local runtime; the site itself uses no Node).
- Accepted: yes.
- Modified (what and why): none.
- Rejected (what and why): none.
- Errors/limitations found: `data.js` is not yet loaded by any page, so the `file://` behaviour has not been tested in a browser.

## 2026-10-19 – Step 1.7 Roles confirmed, final commit – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): Faiaz confirmed Oscar Muz is B and Sebastian Betancur is C; fill section 9 from the log and commit.
- What AI produced: section 9 of the spec updated with the roles, concrete validator evidence and the test results.
- How we verified it: compared each claim in section 9 with the validator output and this log.
- Accepted: pending review by B and C.
- Modified (what and why): none.
- Rejected (what and why): none.
- Errors/limitations found: B has not yet reviewed the spec text and C has not yet written the critique (step 1.3), so the "changed versus the AI draft" list is still to be written by them.

## 2026-10-19 – Strict audit against the official Seminar 2 requirements – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), scripts in `scripts/`, LibreOffice render of the deck
- Prompt (short): audit everything against the official Seminar 1/2 requirements and fix what is missing so the Seminar 2 deliverables are complete.
- What AI produced: an audit table; `data.xml` and `scripts/json-to-xml.py`; `presentation.pptx` (5 slides, speaker notes); `docs/image-prompts.md`; `review/spec-critique-checklist.md`; a rewritten `README.md`; small edits to the spec (data.xml, limits of our checking).
- How we verified it: `python3 scripts/validate-data.py` (0 errors); `python3 scripts/json-to-xml.py` (3 venues, 64 performers, 72 items, ids and references match JSON); `xmllint` finds `data.xml` well-formed; deck file passes the pptx validator; every slide was rendered and read as an image.
- Accepted: the deliverable set (spec, data.json, data.xml, deck).
- Modified (what and why): slide 1 had a heading that wrapped over its text and several slides had large empty areas; fixed by shortening the heading and raising body text to 17–18 pt.
- Rejected (what and why): nothing new.
- Errors/limitations found by the audit: (1) the official text says groups of 4, but only 3 people are named. Open question. (2) The submission list names `data.xml` and `data.json`, and we only had JSON. Fixed. (3) `data.json` pointed to `docs/image-prompts.md`, which did not exist. Fixed. (4) No presentation file existed, and only submitted files may be presented. Fixed. (5) Our own check of the spec against the brief was done by the AI. That is not valid verification, so a manual checklist for B and C was written. Still open until they tick it. (6) Bios and descriptions need a human pass; images do not exist yet; the name search must be repeated by hand.

## 2026-10-19 – Team size and presentation split confirmed – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): Oscar Muz and Sebastian Betancur, with Faiaz, confirmed the team has three members (no fourth assigned yet) and accepted the proposed slide split.
- What AI produced: a "Presentation split" table in section 9 of the spec.
- How we verified it: matched the table with the presenter lines in the speaker notes of `presentation.pptx` (slides 1 and 5 Faiaz, 2 and 3 Oscar, 4 Sebastian).
- Accepted: the split and the team size of three.
- Modified (what and why): closes the open question from the audit entry about "groups of 4". If the course adds a fourth member, the spec header, `CLAUDE.md` and slide 5 need updating.
- Rejected (what and why): none.
- Errors/limitations found: none new.

## 2026-10-19 – Sebastian's review round: 65 items, checklist ticks, name search – Claude Code, on request of Sebastian Betancur (C)
- Tool/model: Claude Code (Sonnet 5.5); Firecrawl web search; the one-off generator in the session scratchpad
- Prompt (short): Sebastian (C) asked to cut programme items from 72 to 65 (closer to the minimum of 60), reported that he checked the checklist by hand, and reported that the name needs to change because a similar festival exists.
- What AI produced: `data.json` regenerated with 65 items (36 workshops, 20 socials, 9 shows) and 64 performers; `data.xml`, `web/js/data.js` rebuilt; deck and docs updated to 65; checklist ticks entered; candidate festival names with web searches.
- How we verified it: `validate-data.py` 0 errors (minimum items now 65); `json-to-xml.py` match; every performer still appears in an item; spot check repeated on 10 random records of the final data.
- Accepted: 65 items; Sebastian's finding that the name is too generic and needs a new Latin-word name.
- Modified (what and why): the 7 socials removed were extra late practicas and late sets, so no performer lost all their sessions and the club schedule that the FAQ and scenarios describe is unchanged. Ticks on the checklist were entered by Claude on Sebastian's verbal confirmation because he cannot edit `.md` files; item 31 (name search) stays open.
- Rejected (what and why): candidate names that already exist: Ola Latina, Sal y Sol, Brisa Bachata, Marejada (a Latin music event and venue), Oleaje (a dance act at a salsa and bachata festival), Brisamar (clubs and bars), Ritmo y Raíz (a dance school offering bachata workshops).
- Errors/limitations found: **the hand spot check found a real error the validator cannot see:** a beginner specialist (Jimena Cruz) was co-teaching an advanced lead class, and instructors who teach leaders were teaching a follower workshop. Fixed with teaching-fit rules in the generator (0 mismatches afterwards). The spec's spot-check text had cited item ids from the old 72-item version; it was rewritten to match the new data. Name searches are excerpt-only (5 results each).

## 2026-10-19 – Spec trimmed to what the course asks for – Claude Code, on request of Sebastian Betancur (C)
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): Sebastian asked to remove from `project-specification.md` the "limits of our checking" part, the tools list with Firecrawl and the reference-site text, the "closest real festivals" block, and the technical principles section (SEO, AEO, GEO), and to mark his role as done.
- What AI produced: the trimmed spec. Technical and Quality Principles removed (old section 8); "Use of AI and Verification" renumbered to section 8 and reduced to one tool line, the roles and presentation tables, and the decisions and checks; Sebastian's status set to done.
- How we verified it: checked the official requirements text. The spec must contain identity, purpose, target groups, information architecture and user scenarios. It does not mention SEO, AEO, GEO, structured data, WCAG or any technical rules, so removing them does not break a requirement. A search of the spec for "Firecrawl", "SEO", "AEO", "GEO", "WCAG", "inspiration" and "Limits of our" returns nothing.
- Accepted: all removals asked for.
- Modified (what and why): the technical rules (no build, `file://`, semantic HTML, WCAG, SEO) are no longer in the spec, but they stay in `CLAUDE.md` as the project's implementation rules, so later phases still follow them. Sebastian's status says "To do: Moodle upload" because the upload has not happened yet.
- Rejected (what and why): nothing.
- Errors/limitations found: the instruction "the third of the 9 sections, Use of AI and Verification, should be removed" conflicts with keeping the roles table inside that section, so the section was kept in short form and the question was sent back to the team. The record of the closest real festivals is still in this log (name search entries).

## 2026-10-19 – Festival renamed to Atardecer Bachata Festival – Claude Code, decided by the team (Sebastian proposed the change)
- Tool/model: Claude Code (Sonnet 5.5); Firecrawl web search
- Prompt (short): Sebastian found a festival with a name similar to "Latino Mar Bachata Festival" and called it too generic; the team asked for a Latin-word name. The team picked "Atardecer Bachata Festival".
- What AI produced: candidate names with exact web searches; a repo-wide rename (spec, data, XML, `data.js`, deck, README, `CLAUDE.md`, docs, checklist); the new slug `atardecer-bachata-festival-2027` and email domain `atardecer.example`.
- How we verified it: searched the exact name: no festival called "Atardecer Bachata Festival" appeared; results were songs and posts that use the word (for example "Bachata al Atardecer", "Bachata Sunset"). A search of the repo for the old name now finds it only in older log entries, which are kept as history. `validate-data.py` passes; `json-to-xml.py` confirms the XML matches; the deck file validates and slide 1 was re-read.
- Accepted: the name "Atardecer Bachata Festival" (Spanish for sunset; fits the daily sunset social).
- Modified (what and why): the spec's name story now lists both rejected names and the reason. Deck slides 1 and 5 say "renamed twice".
- Rejected (what and why): Orilla, Cala and Ola y Sal were kept in reserve; Marejada, Oleaje, Brisamar, Ritmo y Raíz were rejected because they already exist.
- Errors/limitations found: "Atardecer" is a common word, so the name is distinctive only with "Bachata Festival" after it, and searches only return excerpts. Sebastian must search the name by hand (checklist item 31 is still open).

## 2026-10-19 – Sitemap reduced from 17 to 12 pages – Claude Code, decided by the team
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): after an audit against the teacher's requirements, the team agreed to merge the six practical pages into one so the sitemap shrinks from 17 to about 12 pages. Everything else in the audit suggestions stays as it is.
- What AI produced: spec section 4 with one Practical info page (sections Travel, Accommodation, Accessibility, FAQ, Code of conduct) and a separate Tickets page, 12 pages in total; updated breadcrumbs, relationships, scenarios 4 and 5 and the target group table; deck slides 2 and 3 redrawn.
- How we verified it: searched the spec, README, docs and checklist for the old page names and the number 17 (no leftovers); rebuilt the deck, validated the file and read slide 3 as an image; data files unchanged (`validate-data.py` still passes).
- Accepted: the 12-page sitemap. Tickets stays its own page because it is the main call to action and the key user action "find ticket prices".
- Modified (what and why): the team said "about 12"; merging all six pages would give 11, so Tickets was kept separate to make 12.
- Rejected (what and why): the other audit suggestions (fewer interactive functions, shorter data model and section 8) were not applied, by the team's decision.
- Errors/limitations found: the spec still mentions `docs/data-schema.md` and scripts that are not in the Moodle upload.

## 2026-10-19 – Hand search of the final name – Sebastian Betancur (C), entered by Claude Code
- Tool/model: none (manual web search by Sebastian)
- Prompt (short): Sebastian searched "Atardecer Bachata Festival" by hand and reported the result.
- What AI produced: ticks for checklist items 1 and 31, and this entry.
- How we verified it: Sebastian's own search, reported to Claude on 2026-10-19. It agrees with the earlier AI search, which found only songs and posts that use the word.
- Accepted: the name, with no festival found under it.
- Modified (what and why): none.
- Rejected (what and why): none.
- Errors/limitations found: web searches cannot prove that no small local event uses a name.

## 2026-10-19 – Sebastian's section 8 answers – Sebastian Betancur (C), written into the spec by Claude Code
- Tool/model: Claude Code (Sonnet 5.5), questions answered by Sebastian as multiple choice
- Prompt (short): Claude asked Sebastian what he checked, found, decided, accepted and saw the AI get wrong; he chose the options.
- What AI produced: the "Sebastian's part (C)" subsection of section 8 in the spec, using only the options Sebastian ticked.
- How we verified it: each line matches a choice Sebastian made in this session; the spec facts (65 items, 12 pages, final name) match the files in the repo.
- Accepted: Sebastian ticked: spec and data checked against the brief; found the name too similar, 72 items too many, the spec trimmed, the sitemap cut to 12 pages; accepted the target groups, the scenarios and the presentation; saw the AI overdo names, scope, data count and bios.
- Modified (what and why): none.
- Rejected (what and why): none.
- Errors/limitations found: the answers are multiple choice, so the wording is Claude's. Sebastian should read his subsection and change anything that is not how he would say it.

## 2026-10-19 – Oscar's section 8 answers – Oscar Muz (B), written into the spec by Claude Code
- Tool/model: Claude Code (Sonnet 5.5), questions answered by Oscar as multiple choice
- Prompt (short): Claude asked Oscar what he checked, found, decided, accepted and saw the AI get wrong; he chose the options.
- What AI produced: the "Oscar's part (B)" subsection of section 8 in the spec and his status in the roles table.
- How we verified it: each line matches a choice Oscar made in this session; the facts (12 pages, section kept short) match the repo.
- Accepted: Oscar checked spec sections 1–6, the scenarios against the data, the data files and slides 2 and 3. He accepted the spec text, the scenarios, the schema, the venues and the validator results.
- Modified (what and why): none yet. Oscar chose to rewrite some featured performer bios in his own words; they are still to be sent and added to `data.json`.
- Rejected (what and why): none.
- Errors/limitations found: Oscar's status says "to do: rewrite bios". The UNESCO 2019 line and the airport metro time still need a fact check. The answers are multiple choice, so the wording is Claude's and Oscar should read his subsection.

## 2026-10-19 – Fact check of two data lines – Oscar Muz (B), entered by Claude Code
- Tool/model: none (manual look-up by Oscar)
- Prompt (short): Claude asked Oscar to confirm the 2019 UNESCO line in the Roots timeline and the airport metro time in the Travel text.
- What AI produced: nothing new; the two lines were written by the AI earlier from general knowledge and flagged as unchecked.
- How we verified it: Oscar looked both facts up himself and reported on 2026-10-19 that both are right. Claude has not seen his sources, so the check is Oscar's, not Claude's.
- Accepted: both lines stay unchanged in `data.json`.
- Modified (what and why): none.
- Rejected (what and why): none.
- Errors/limitations found: no source link was recorded. If the teacher asks, Oscar should be ready to show where he checked.

## 2026-10-19 – Bios decision – Oscar Muz (B), entered by Claude Code
- Tool/model: none (decision by Oscar, chosen as multiple choice)
- Prompt (short): Oscar was asked whether to send his own bios, let the AI rewrite them, or keep the current ones. He chose to keep the current bios.
- What AI produced: an update of Oscar's status and subsection in the spec ("bios stay as they are for Seminar 2"). This replaces the earlier note that Oscar would rewrite some bios.
- How we verified it: `validate-data.py` still passes; `data.json` was not changed.
- Accepted: the current bios, which Oscar judged good enough for Seminar 2.
- Modified (what and why): none.
- Rejected (what and why): rewriting the bios now, to save time before submission.
- Errors/limitations found: the bios are still short and formulaic. Slide 5 and the spec both say so honestly.

## 2026-10-19 – "Seminar 2 Submission" folder – Claude Code, on request of the team
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): check that a separate "Seminar 2 Submission" folder exists locally and on GitHub with the four final files, and create it if not.
- What AI produced: the folder `Seminar 2 Submission/` with `project-specification.md`, `data.json`, `data.xml` and `presentation.pptx`; `scripts/make-submission.sh` to refresh and verify the copies; a README line.
- How we verified it: the folder did not exist before (checked locally and in `git ls-files`). After the copy, SHA-256 checksums of all four copies equal the root files, and `validate-data.py` passes on the copied `data.json`.
- Accepted: the copies as the files to upload to Moodle.
- Modified (what and why): none.
- Rejected (what and why): none.
- Errors/limitations found: the copies can drift if a root file is edited later. Run `sh scripts/make-submission.sh` after any change and before uploading.

## 2026-11-03 – Seminar 2 feedback: simulated sign-up and login – Claude Code, approved by the team
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): the teacher wrote: "My Programme uses localStorage, but the IA has no login step. Add a simulated sign-up/login flow to the IA and scenarios. Browser storage can retain the programme in the client-only prototype without a backend." The team approved a 9-point plan and a rebuilt zip.
- What AI produced: spec changes (new page Log in / Sign up, 13 pages; header login link; a "Simulated sign-up and login flow" subsection with 9 steps; function 8; Scenario 1 updated; new Scenario 6; "Browser data (not in data.json)" with the localStorage keys; a change record in section 8); deck slide 3 (new box, 13 pages) and slide 4 (sign-up in the path) plus speaker notes; `CLAUDE.md` name fixed and the login and mid-fidelity wireframe rules added; `.gitignore`; refreshed `Seminar 2 Submission/` and a rebuilt zip.
- How we verified it: the spec now has `login.html` in the sitemap and the flow; `validate-data.py` and `json-to-xml.py` still pass (data files unchanged); the deck file passes the pptx validator and slides 3 and 4 were rendered and read as images; the four files in the zip have the same SHA-256 checksums as the files in the repo root.
- Accepted: the simulated flow design. Passwords are accepted but never stored, as the team approved.
- Modified (what and why): `CLAUDE.md` still said "Raíces del Mar" (the first name) because earlier renames missed it; fixed. Spec lines saying Oscar was "still reviewing" and the name search was "to be repeated by hand" were out of date and were corrected.
- Rejected (what and why): nothing.
- Errors/limitations found: the AI's deck builder script was lost when the session scratchpad was cleared, so the deck was edited directly in its XML instead of regenerated. If we need big deck changes, the deck should be rebuilt. The login is a simulation: another browser or device sees no accounts, and the spec says so. This change is about 1 page in 12 (8%), inside the 15% limit, and is justified by the teacher's feedback.

## 2026-11-03 – Inspiration source hidden from the repository – Claude Code, on request of the team
- Tool/model: Claude Code (Sonnet 5.5), git
- Prompt (short): the team asked that the website used as design inspiration is not named or described anywhere in the repository or on GitHub.
- What AI produced: the analysis note was moved out of the repository into a private local folder; mentions in project files and log entries were removed or made generic; the 24 commits of `main` were rewritten so no old commit contains the text; a private backup of the old history was kept outside the repo; the cleaned history was force-pushed.
- How we verified it: before and after, every commit of `main` was searched for the source's name, city, venue and file names: 4 commits matched before, 0 matched after, locally and on the remote. The final files are identical to the old ones except the four cleaned files, and the data checks still pass.
- Accepted: the team chose "remove it and rewrite history" over "remove from files only" and "make the repo private".
- Modified (what and why): old log entries were edited, which the log rule normally forbids, because the privacy request overrides it. Only identifying details were removed.
- Rejected (what and why): keeping the analysis in the repository.
- Errors/limitations found: copies that others already cloned or viewed before the rewrite cannot be recalled, and GitHub may keep old commit pages reachable by their hash for a while. A separate local worktree from another session still holds the old files on this computer; it is not on GitHub.

## 2026-11-03 – Seminar 3 design kit – Claude Code, decided by the team
- Tool/model: Claude Code (Sonnet 5.5), a contrast calculator script
- Prompt (short): act as senior web designer: propose a palette, type and an image brief for AI image tools.
- What AI produced: `docs/design-kit.md` with three palette options (Day and Night tokens), two font pairs, UI basics, and a prioritised image brief with prompt templates.
- How we verified it: WCAG contrast ratios were computed for the intended pairs of every option (text 13.6:1 or more, button text 5.1:1 or more). The team chose palette A "Golden Hour", fonts Fraunces and Source Sans 3, and 12 illustrated avatars for 56 performers.
- Accepted: option A, the font pair, the avatar plan.
- Modified (what and why): the kit is applied to the real build only. The prototype stays grayscale because of the team's mid-fidelity rule.
- Rejected (what and why): options B and C; 56 individual images.
- Errors/limitations found: image generation is still to be done by the team; no fonts are downloaded yet.

## 2026-11-03 – Seminar 3 prototype, verification and submission – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), the app's built-in browser, a local test server, pptx tooling
- Prompt (short): build a mobile-first mid-fidelity prototype that lets users complete two key scenarios, with at least 3 interactive functions; write `progress-02.md` and a presentation.
- What AI produced: `prototype/` (9 pages plus a guide, 4 interactive functions: filters, search, My Programme with clash warnings, simulated login), a data snapshot for it, `progress-02.md`, `presentation-seminar3.pptx` (5 slides), `docs/evidence/` (verification record and 5 screenshots), and `Seminar 3 Submission/` with a zip.
- How we verified it: both key scenarios were run step by step in a real browser (phone 375 px and desktop 1280 px); an automated page check ran on 11 pages at 320 px and 7 at 1280 px (headings, labels, names, overflow, touch size, titles, duplicate ids); the code was searched for network calls (none); the deck file passed the pptx validator and every slide was read as an image.
- Accepted: the page structure, the four functions, the filter and search logic.
- Modified (what and why): five problems found by testing were fixed: a pending Save lost on the login page, a skipped heading level, a missing space in the filter title, a confusing "Fri 00:00" label for sets after midnight, and filters filling a whole phone screen.
- Rejected (what and why): colours and photos in the prototype (team rule); showing the unbuilt pages as finished designs (they open a placeholder).
- Errors/limitations found: opening by double-click (`file://`) could not be tested in the tool, so the team must check it in their own browser; no screen reader or real-user test; the .ics file was not opened in a calendar app.

## 2026-11-03 – Hosting and grader-style audit of the Seminar 3 submission – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), GitHub Pages, real Chrome (headless, for `file://`), the app's built-in browser
- Prompt (short): the teacher wants the site viewable from any computer, so host it free; then audit everything against the Seminar 3 task as a teacher would, and fix gaps.
- What AI produced: the site published on free GitHub Pages (a landing page and `.nojekyll` were added; Vercel was not used because the CLI was not logged in); a Venues page for the prototype; a shorter `progress-02.md` with the live link; an updated deck (live link on slide 1) and evidence record; a rebuilt `Seminar 3 Submission/` and zip.
- How we verified it: every key URL answers 200 over HTTPS; both key scenarios were run again on the live site (phone and desktop widths); the main pages were opened from `file://` in real Chrome and render with storage available; the calendar download was inspected (2 valid events, correct UTC times).
- Accepted: GitHub Pages as the host, because the repository is already public and needs no new account.
- Modified (what and why): the navigation entry "Venues" now opens a real page instead of a placeholder, because venues are a required part of the website structure. `progress-02.md` was shortened because the task asks for a short file. Screen counts were made consistent between the file and the slides.
- Rejected (what and why): applying brand colours to the prototype to show "visual design" (team rule: mid-fidelity grayscale); the visual design is shown as the palette slide and the design kit.
- Errors/limitations found: the hosted site is public, so anyone with the link can open it. Safari, Firefox, screen readers and real users were not tested. Pages can take a few minutes to update after a push.

## 2026-11-03 – Design-audit round on the prototype and the Seminar 3 submission – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), the design-auditor skill checklist, CSS measurement scripts, the app's built-in browser, real Chrome for `file://`
- Prompt (short): run a strict expert audit of the prototype against the Seminar 3 task and design rules, and fix what is found.
- What AI produced: measurements of contrast, spacing, radius, type scale, tokens, line length and touch targets; fixes in `proto.css` and the login page; a separate "Visual design direction" page; a shorter `progress-02.md`; an updated verification record; rebuilt submission folder and zip.
- How we verified it: all 12 pages were re-checked at 320 px by an automated page script (0 issues); sign-up validation and the pending-save flow were re-run; the copied prototype was opened from `file://` in real Chrome; the deck file was validated.
- Accepted: the audit findings as listed in the verification record.
- Modified (what and why): spacing, radius and font sizes were snapped to scales; text line length was limited; login errors announce themselves; decorative symbols are no longer read twice.
- Rejected (what and why): a bottom navigation bar for phones (a larger redesign; listed as a recommendation for the build); colouring the wireframe pages (team rule).
- Errors/limitations found: primary navigation sits behind a Menu button on phones; form errors appear only on submit, not when leaving a field; no loading or disabled states exist because nothing loads or is disabled; Safari, Firefox, screen readers and real users were not tested.

## 2026-11-03 – Final check before the Seminar 3 upload – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), real Chrome, the W3C HTML checker, shell checks
- Prompt (short): final strict check of the prototype, `progress-02.md` and the presentation against the Seminar 3 task, then apply the agreed hero plan (two stills, optional loop video last).
- What AI produced: the hero placeholder text in the prototype, a "Hero plan" note on the visual design page, a "Next" section in `progress-02.md`, slide 3 and slide 5 text updated to the final test numbers (12 problems found and fixed), a rebuilt submission folder and zip.
- How we verified it: see the verification record; every deliverable was opened and compared with the files on the live site.
- Accepted: the hero plan from the team.
- Modified (what and why): slide 5 and `progress-02.md` said "5 problems" and "Chrome double-click not tested"; they now say 12 problems and Chrome tested, matching what was done.
- Rejected (what and why): nothing.
- Errors/limitations found: Safari, Firefox, screen readers and real users are still untested.

## 2026-11-03 – Hosting question and how long the site stays online – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), GitHub Pages settings
- Prompt (short): will the deployed site stay live if the computer is off, for how long, and is it the same as Vercel?
- What AI produced: an explanation: GitHub Pages runs on GitHub's servers, has no expiry for a public repository, and stays up as long as the repository stays public, is not deleted or renamed, and the account stays active. Vercel's free plan is similar, but preview links may ask for a login.
- How we verified it: the Pages settings were read from GitHub (status built, source main, HTTPS enforced); the live address was fetched after the computer's browser tests.
- Accepted: GitHub Pages as the host.
- Modified (what and why): none.
- Rejected (what and why): Vercel, because its command-line tool was not logged in and Pages needed no new account.
- Errors/limitations found: the site is public and the address changes if the repository is renamed; Pages can take a minute to update after a push.

## 2026-11-03 – Advice on a looping hero video – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): should a high-quality 3D looping video be the hero of the front page, and when?
- What AI produced: a recommendation to use two AI-generated hero stills (Day and Night) with the dates and button as real text, and to add a short silent loop video only last, with a poster image, a pause button, small file size and no loading on slow connections or reduced motion. Reasons: the video earns no marks, speed is part of SEO, moving content needs a pause control, and GitHub rejects files over 100 MB.
- How we verified it: checked against the course text (SEO and AEO/GEO, WCAG 2.0 AA, semantic HTML, interactive-function rule). Nothing forbids a video, but it does not count as a function.
- Accepted: the team followed the recommendation. The hero placeholder, the visual design page, `progress-02.md` ("Next") and the slides now say so.
- Modified (what and why): none.
- Rejected (what and why): a video-first hero.
- Errors/limitations found: no video or hero image exists yet; the team has to generate the two stills.

## 2026-11-03 – Advice from the full list of course requirements – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): given all the seminar requirements, what should we do after Seminar 3?
- What AI produced: advice that the real site must have its content as plain HTML (not built only by JavaScript) so search engines, AI tools and HTML checkers can read it; one page per performer, session and venue written by a script on our own computer, with unique titles and matching JSON-LD; semantic elements (`time`, `address`, `article`); `progress-03.md` must list current UX trends and how they were used; `documentation.md` must be started now; `review/` must hold only the received review; keep one table of changes against the 15% rule.
- How we verified it: each point was matched to a sentence in the pasted requirements.
- Accepted: the team asked for a plan before any code, as the project rule says; no code was written for this step.
- Modified (what and why): none yet.
- Rejected (what and why): none.
- Errors/limitations found: the static-pages approach changes the spec's "one template with ?slug" into one file per entity; it needs a written justification (SEO and AEO requirement) in the change table.

## 2026-11-03 – Preview of the planned look, link in the deck, log update – Claude Code, requested by the team
- Tool/model: Claude Code (Sonnet 5.5), the app's built-in browser, pptx tooling, W3C HTML checker
- Prompt (short): add the website link to the presentation, add a slide that shows how the website will look with our palette, and record every step of the day in the AI log.
- What AI produced: `prototype/visual-preview.html` and `css/preview.css` (the home page in Golden Hour, Day and Night, with a toggle); 4 screenshots in `docs/evidence/`; a sixth slide "Preview: how the website will look"; a clickable live link on slides 1, 4 and 6 and the address in every slide footer; shorter speaker notes (about 4 minutes 25 seconds in total); updates to `progress-02.md`, the verification record and the README; this set of log entries.
- How we verified it: the preview was opened on phone and desktop in both moods and the screenshots were read. This found two defects, both fixed: the header overflowed on a phone (a button was cut off), and the "tonight" card named the wrong venue and showed a lower-case type because both were typed in by hand instead of read from the data. The deck passed the file validator and every slide was rendered and read; links were read back from the file.
- Accepted: a CSS-drawn hero for the preview, because the real AI photos do not exist yet.
- Modified (what and why): the Day/Night toggle label was shortened to "Night" / "Day" so the header fits at 375 px.
- Rejected (what and why): a Claude artifact page; the preview lives in the prototype folder so the teacher can open it from the same live link.
- Errors/limitations found: the preview uses system fonts instead of Fraunces and Source Sans 3, and drawn shapes instead of photos; it is sample content, not the final site. The W3C HTML checker answered "too many requests" for the new page, so it was only checked offline for balanced tags and duplicate ids; the other pages passed the W3C checker with 0 errors.

## 2026-11-03 – Notes kept outside the repository (for completeness) – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), Claude's local memory
- Prompt (short): remember the team's rules for later sessions.
- What AI produced: local memory notes (not in the repository) for: wireframes are mid-fidelity grayscale for the whole project; the design reference is never named in the repository or documents; design decisions (palette Golden Hour, fonts, avatars, 13-page sitemap with simulated login); commit and push after every change.
- How we verified it: the notes were read back from the memory folder.
- Accepted: all notes were requested or approved by the team.
- Modified (what and why): none.
- Rejected (what and why): none.
- Errors/limitations found: the notes are only on this computer, so a teammate's session will not see them; the same rules are written in `CLAUDE.md` in the repository, apart from the private reference rule, which is intentionally not written there.

## 2026-11-17 – Plan for Seminar 4 (first functional implementation) – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): we got 7 points for Seminar 3; here is the Seminar 4 brief; plan first, then build.
- What AI produced: a plan with four questions for the team: build all pages by script or by hand, who makes the images, whether to download the fonts, and whether to commit the edited Seminar 3 deck and zip as they are. It also proposed static pre-built pages for every session, performer and venue instead of the prototype's `?slug=` templates, with JavaScript only as an improvement.
- How we verified it: the plan was matched point by point to the brief (home page, a second page with different content, working navigation, responsive, functional features, semantic HTML, `progress-03.md` with five parts, a presentation with mobile and desktop views).
- Accepted: all four recommended answers (all pages via the script; AI draws the images as SVG now; download both fonts; commit the deck and zip as they are).
- Modified (what and why): none.
- Rejected (what and why): hand-writing 140 pages (slow and inconsistent); waiting for AI photos (blocks the whole build).
- Errors/limitations found: the plan changes the spec's `?slug=` templates to one file per entity, so it needs an entry in the change table and in section 8 of the spec (done below).

## 2026-11-17 – Bundled fonts – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), Google Fonts (download only)
- Prompt (short): download Fraunces and Source Sans 3 so the site needs no external request.
- What AI produced: `web/fonts/fraunces-latin.woff2` (67 KB), `web/fonts/source-sans-3-latin.woff2` (29 KB) and `web/fonts/LICENSE.txt` (SIL Open Font License, source and date).
- How we verified it: both files are the variable latin subsets; the site check finds no external request; the pages render in the fonts when opened from `file://`. Spanish accents (ó, í) display correctly in venue names.
- Accepted: both fonts as the design decision of 2026-11-03.
- Modified (what and why): none.
- Rejected (what and why): linking the fonts from Google's servers (extra request, privacy, breaks offline).
- Errors/limitations found: only the latin subset is included, which covers every character in our data; other alphabets would need more files.

## 2026-11-17 – Vector images and image paths in the data – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): draw the avatars, venue scenes, logo and social card as SVG in the Golden Hour palette.
- What AI produced: `scripts/make-images.py`, which writes 12 avatars (4 kinds in 3 colour variants), 3 venue scenes, a logo and a social card; a rewrite of the image fields in `data.json` for 64 performers and 3 venues (path, alt text, credit "AI-generated vector illustration", source); `docs/image-prompts.md`; the social card rendered to a PNG for Open Graph.
- How we verified it: a contact sheet of all images was rendered and read. The text and waves on the social card overlapped, so positions were moved and the script re-run. `validate-data.py` passed with 0 errors, `json-to-xml.py` and `build-data.py` re-ran without errors.
- Accepted: simple flat illustrations instead of photos.
- Modified (what and why): social card text and wave positions, after reading the first render.
- Rejected (what and why): AI photos for performers (real-looking faces of people who do not exist, licence and trust questions, and they would block the build).
- Errors/limitations found: the avatars are generic by design (4 kinds in 3 colours). Open Graph readers need PNG or JPG, so `social-card.png` is a render of the SVG made in headless Chrome.

## 2026-11-17 – Page generator for the whole site – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): write a script that builds every page as plain HTML from `data.json`, with metadata and JSON-LD.
- What AI produced: `scripts/build-site.py`: 142 pages (10 page types, 65 sessions, 64 performers, 3 venues), relative links that work from `file://` and from the Pages subfolder, header, footer and breadcrumbs, `time`, `address`, `details` and tables, a themed SVG hero, unique title, description, canonical and Open Graph tags, JSON-LD, `sitemap.xml`, `robots.txt`, `llms.txt`.
- How we verified it: ran it (142 pages), then wrote `scripts/check-site.py` to check every link and asset, balanced tags, unique titles and descriptions, and whether each JSON-LD value appears as visible text.
- Accepted: static pages as the main structure.
- Modified (what and why): country codes (CU, DO) were shown on pages and now show names; the JSON-LD for performers inside a session no longer carries the bio, because the bio is not visible on that page; the tickets JSON-LD lost its venue list for the same reason; session page titles now include the day, because two sessions had the same title.
- Rejected (what and why): `availability` in ticket offers (not visible text, and there is no real sale).
- Errors/limitations found: the first version of the JSON-LD did not match the visible text on three page types. Only the checker found this.

## 2026-11-17 – CSS and JavaScript of the real site – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): write the Golden Hour stylesheet (mobile first, Day and Night) and the scripts for filters, search, My Programme, login and the theme switch.
- What AI produced: `web/css/style.css` (17 KB, one spacing grid, one radius scale, 7 font sizes), `web/js/site.js` (menu, theme, login status, Save buttons, toast), `programme.js`, `performers.js`, `search.js`, `my-programme.js`, `login.js`. The login, saved-programme and clash logic were ported from the Seminar 3 prototype, including the fix that keeps a pending save until the visitor is logged in.
- How we verified it: both key scenarios were run in a real browser (phone 375 px and desktop 1280 px), a deliberate clash was created and removed, search for "marisol" was run, and the keyboard focus ring and skip link were checked.
- Accepted: JavaScript that only improves pages that already work as HTML.
- Modified (what and why): after the audit and screenshots the header folds behind the Menu button on phones, the phone hero shows its art above the card, the Night sky got a dusk gradient and the hero card a border, and tables became stacked cards on phones.
- Rejected (what and why): copying the prototype's JavaScript-rendered lists, because they hide content from search engines.
- Errors/limitations found: AI's first layout looked fine on desktop and failed on a phone in three places. Headless Chrome cannot render below 500 px, so phone screenshots were taken in the browser pane.

## 2026-11-17 – Audits, Lighthouse and evidence – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), the app's built-in browser, headless Chrome, Lighthouse (installed outside the repository only to measure)
- Prompt (short): test the real site on all pages, at phone and desktop widths, and record what is found.
- What AI produced: `scripts/audit-pages.js` (all pages at a given width: headings, labels, overflow, touch targets, alt text, metadata), `scripts/check-site.py` (offline check with 30 contrast pairs), `scripts/make-evidence-shots.sh`, screenshots in `docs/evidence/`, `docs/evidence/web-verification.md`, Lighthouse runs on Home, Programme and a session page for phone and desktop.
- How we verified it: the scripts were run and their output read; problems were fixed and the scripts re-run until 0 problems at 320, 375, 768 and 1280 px (142 pages each). Lighthouse gave 100 in all four categories on all six runs (local server). Screenshots of phone and desktop, Day and Night, were read.
- Accepted: all results above as the Seminar 4 evidence.
- Modified (what and why): ten problems were fixed (listed in `web-verification.md`), among them 142 pages with footer, breadcrumb and navigation links narrower than 44 px, and a layout shift of 0.567 on the Search page that only Lighthouse on the live site showed (the footer is now hidden until the JavaScript results are in place; shift 0).
- Rejected (what and why): reporting Lighthouse as a live-site result; it was run on a local server and is labelled that way.
- Errors/limitations found: not tested in Safari, Firefox, with a screen reader, or by real users. The W3C online validator was not run on the 142 pages in this round (rate limit).

## 2026-11-17 – Documents for Seminar 4 – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): write `progress-03.md`, start `documentation.md`, record the spec change, point the root page at the real site.
- What AI produced: `progress-03.md` (five parts), `documentation.md` (change table for the 15% rule, cross-review table, work process, use of AI), a change note in the sitemap section and section 8 of `project-specification.md`, a root `index.html` that opens `web/` and still links the prototype.
- How we verified it: every number in `progress-03.md` (142 pages, 3,750 links, 277 JSON-LD blocks, 30 contrast pairs, 10 problems, Lighthouse 98 to 100) was checked against the script output. The trends table cites general standards (WCAG, Core Web Vitals, schema.org), not a particular site.
- Accepted: the structure with five required parts.
- Modified (what and why): AI first called the level quiz and venue map "planned" without saying they are not built; both documents now say so. A first draft also claimed the change stays "under 15%" with a vague count; it now states what changed and what did not.
- Rejected (what and why): none.
- Errors/limitations found: the cross-review of the Seminar 4 build by Oscar and Sebastian has not happened yet and is marked open in `documentation.md`.

## 2026-11-17 – Seminar 4 deck and submission folder – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), pptxgenjs, LibreOffice (to render slides), the pptx file validator
- Prompt (short): make a 6-slide presentation with phone and desktop views, the main navigation, working features, trends, and AI use, and build the submission folder and zip.
- What AI produced: `presentation-seminar4.pptx` (6 slides, presenters Faiaz, Oscar, Sebastian, speaker notes of about 4 minutes in total, the live link on slides 1 and 6, alt text on every screenshot), `scripts/make-submission-4.sh`, `Seminar 4 Submission/` and its zip (the current `web/`, `progress-03.md`, the presentation, the verification record and screenshots), and the Seminar 4 section of `README.md`.
- How we verified it: the deck passed the file validator; every slide was rendered to an image and read. The first render had the live link wrapping across lines on slide 1 and cards with large empty areas on slide 5, both fixed. The submission script compares every copied file with its source (identical) and writes the zip. Numbers on the slides (142 pages, 100 Lighthouse, 10 problems) were matched to `docs/evidence/web-verification.md`.
- Accepted: the six-slide structure, the speaker split (the team can change who presents which slide).
- Modified (what and why): link layout on slide 1; card text size on slide 5; the slide 5 heading "System-aware dark mode" replaced a heading that wrapped into its text.
- Rejected (what and why): a video demo (more files to submit, not required, and only materials submitted beforehand may be shown).
- Errors/limitations found: the deck has not been rehearsed against the clock by the team; the timing (about 4 minutes) is an estimate from the speaker notes. The Lighthouse numbers on slide 5 and 6 are from a local test and say so.

## 2026-11-17 – Level quiz and venue map – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), the app's built-in browser, Lighthouse
- Prompt (short): build the two planned functions that were still missing, the "Which level am I?" quiz and the interactive venue map.
- What AI produced: in `scripts/build-site.py` the quiz (a level guide and five radio-group questions on the Programme page) and the map (an SVG scene with three native buttons, a pre-rendered panel for each venue with access facts and session lists per day, walking times worked out from the venue coordinates); `web/js/quiz.js`, `web/js/venues.js`; CSS for both; two screenshots in `docs/evidence/`.
- How we verified it: in a real browser on a 375 px phone size: submitting an empty quiz, a scored quiz (3 points gave Beginner) and the result button applying the filters (13 of 65 sessions); the map pin, the panel and the day switch (Friday 5 sessions, Saturday 6). Offline check 0 problems (3,818 links). Lighthouse found a layout shift (0.143 on Venues) because JavaScript revealed the new parts after load; they are now visible from the first paint with JavaScript on, and the shift is 0.
- Accepted: the quiz on the Programme page and the map on the Venues page, so the sitemap does not change. The map is schematic and says "not to scale".
- Modified (what and why): radio inputs were made as large as their label (44 px touch target); venue cards under the map became h3 to keep heading order; "today's sessions" from the spec became a day picker, because the festival is not running yet.
- Rejected (what and why): a map drawn from real coordinates or a map service (outside request, and our venues are fictional); a separate quiz page (a 14th page type).
- Errors/limitations found: the quiz is a simple scoring guide, not a validated test of dance level, and says to choose the lower level when unsure. Not tested with a screen reader.

## 2026-11-17 – Final audit before the Seminar 4 submission – Claude Code, requested by Oscar and Sebastian
- Tool/model: Claude Code (Sonnet 5.5), the repository scripts, curl
- Prompt (short): after our hand review, double-check everything, fill in anything empty and make the files ready to submit.
- What AI produced: a search of the repository for empty files and unfinished text; the filled cross-review row and a "Team review" line in `progress-03.md`; a Seminar 4 roles and presentation table in the specification (section 8); a re-run of all checks (data validation, page build, offline site check, comparison of the live files with the local files, submission folder and zip); a rebuilt submission folder and zip.
- How we verified it: the team's own hand test (phone and computer: menu, filters, quiz, venue map, save and sign-up, Day/Night) is recorded as told by the team; AI only wrote it down and added no findings. The only unfinished text found was the open cross-review row. The checks were read from their output.
- Accepted: the roles and presentation split as in the deck (Faiaz slides 1 and 2, Oscar 3 and 4, Sebastian 5 and 6), unless the team says otherwise.
- Modified (what and why): the "Next" lines in `progress-03.md` no longer list the cross-review.
- Rejected (what and why): inventing review findings; the team reported none.
- Errors/limitations found: still not covered: Safari, Firefox, a screen reader, the W3C online validator on all pages, and the Moodle upload (Sebastian).

## 2026-12-01 – Plan for Seminar 5 and the Flow prompt pack – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), web search (Flow and Nano Banana facts), the Flow prompt skill
- Prompt (short): Seminar 5 brief plus the Seminar 4 feedback ("still a prototype"): plan first, then make the site feel real; give Flow prompts for 2K images.
- What AI produced: an approved plan (about one week, photos, new home page, richer content, checkout, timetable, extras, tests, documents) and `docs/flow-prompt-pack.md` with 25 complete prompts, three style blocks, who makes what, fix-up prompts and a troubleshooting table, generated by `scripts/make-flow-pack.py`, plus `assets-src/flow/LOG.csv`.
- How we verified it: the team answered the plan's questions (deadline, people in photos, fonts, extras). The Flow facts (aspect ratios, up to 14 reference images, reported 1365 px download from Flow on some plans) come from Google's prompting guide and a support thread, and are marked as likely. Nothing has been generated yet.
- Accepted: hybrid people policy (fictional AI faces only for the 8 featured performers), refine the current fonts, all four extras.
- Modified (what and why): none yet.
- Rejected (what and why): replacing the font pair (it would contradict the documented decision), stock photos.
- Errors/limitations found: Flow's real download size depends on the plan. The pack asks the team to report the first file's pixel size so the layout can adapt.

## 2026-12-01 – Fraunces refinement – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), fonttools and brotli (scratch folder only)
- Prompt (short): refine the headline font without replacing it.
- What AI produced: `scripts/make-fonts.py`, which cuts two files from the Google Fonts latin variable files: Fraunces normal (57 KB) and italic (67 KB), with the SOFT axis pinned to 50 and WONK to 1, subset to Latin and Latin-1; new `@font-face` rules; an updated font licence note; the old 67 KB file removed.
- How we verified it: a specimen page compared five settings (SOFT 0, 50 and 100, WONK 0 and 1) at 84 px, 34 px and 19 px and the middle setting was chosen by eye. The home page was screenshotted from `file://` with the new files and the headline showed the rounder forms.
- Accepted: SOFT 50 and WONK 1.
- Modified (what and why): the first attempt (instance first, subset second) failed on the italic font with a missing `.notdef` in the variation tables; the script now subsets first, then pins the axes.
- Rejected (what and why): SOFT 100 (too chunky for body-size headings) and SOFT 0 (no change from before).
- Errors/limitations found: the two files together are about 124 KB, 28 KB more than before, so the hero italic can flash a fallback font briefly on a slow connection.

## 2026-12-01 – Content depth: bios, session texts, FAQ, Roots, story – Claude Code
- Tool/model: Claude Code (Sonnet 5.5)
- Prompt (short): rewrite the generic bios and session texts, grow the FAQ and Roots, add privacy and weather text.
- What AI produced: new bios for all 64 performers (2 to 4 sentences, the 8 headliners longer), new texts for all 65 sessions, walking times in the three venue descriptions, 4 new FAQ answers (children, bags, getting home late, rain) and two corrected ones, an 8-entry Roots timeline, a Roots story and a "how to listen" guide, a home page story, a weather line and a privacy text, all written into `data.json`. Item `item-034` changed style from moderna to dominicana because DJ Soledad Rey plays traditional bachata. New validator rules check text length, duplicates, new fields and that image files exist.
- How we verified it: `validate-data.py` (0 errors), `json-to-xml.py` and `build-data.py` re-ran, the duplicate check found 0 repeated bios or texts, every venue, city, collaborator and duration in the texts was matched to the data fields (for example the 40-minute shows), and the Roots history avoids named real artists. The first validator run caught one headliner bio that was too short, fixed.
- Accepted: all new texts as a draft. Oscar and Sebastian read a random sample of 10 bios and 10 sessions (to do).
- Modified (what and why): FAQ answers that said "Accessibility page" and "Code of conduct page" now say "section", because they are sections of Practical info.
- Rejected (what and why): naming real bachata artists and dates in the Roots timeline (accuracy risk and the validator forbids real names); invented statistics.
- Errors/limitations found: the bios are still fictional and follow a pattern (where they teach, what they teach, one personal detail); a human reader may spot it.

## 2026-12-01 – Image pipeline for the Flow photographs – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), Pillow (WebP)
- Prompt (short): turn the images we make in Google Flow into small web files and record them in the data.
- What AI produced: `scripts/optimize-images.py`. It reads the originals from `assets-src/flow/` (not in git), crops each one to its ratio (16:9, 4:3, 3:4, 3:2 or 1:1; portraits keep the face area high), writes WebP files at several widths without enlarging, writes `web/images/photos/manifest.json` with a dominant colour, and updates the image objects in `data.json` (src, alt, credit, source, read from `assets-src/flow/LOG.csv`). `build-site.py` uses the photo when it exists and the illustration when it does not. `check-site.py` checks alt text, width and height, srcset and size budgets (230 KB for widths of 1600 and more, 130 KB for 1000 and more, 75 KB below).
- How we verified it: the script was run on five synthetic test images of different sizes (2048 x 1152, 1365 x 768, 1200 x 1600, 1000 x 1000, 1800 x 1200) outside the repository. It wrote the right widths, skipped widths that would enlarge an image, and wrote the manifest. The offline check passed with no photos present.
- Accepted: WebP only, one crop per image, the illustrations as the fallback.
- Modified (what and why): none yet.
- Rejected (what and why): AVIF files next to the WebP files. The plan names WebP only, which keeps the list of files and the checks short.
- Errors/limitations found: not yet run on real Flow output. The data update step has not run on real images. A 16:9 original of 1365 px width gives no 1920 px file, so a full-width hero from such a file would be enlarged on big screens. First real run on 2026-12-01 with 25 Flow photographs: all processed, one portrait (a dancer circle seen from above) exceeded the size budget and got a lower quality setting; the six gallery photos arrived as 3:4 portraits and are cropped to 3:2.

## 2026-12-01 – New visual layer and home page – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), the app's built-in browser, headless Chrome, Lighthouse
- Prompt (short): make the site feel real (Seminar 4 feedback): a new home page and page headers that work with photographs and without them.
- What AI produced: a rewrite of `scripts/build-site.py` and about 260 new lines in `web/css/style.css`. Home: full-width hero (photo by theme or the drawn scene, with a dark layer for the text), countdown, mood tiles, lineup poster in large type, portraits, three days at a glance, venue tiles, story, pass cards, plan cards, Roots teaser. Inner pages: a header with a photo or a warm gradient. A footer with four columns and a newsletter box, an inline icon sprite (external sprites do not load from `file://`), a short fade between pages (CSS only), new colour and size tokens.
- How we verified it: screenshots of the home page on desktop and phone, in Day and Night, read by a person. The offline check passed (0 problems). Lighthouse on a local server, phone preset: home 100, 100, 100, 100 (largest paint 1.4 s), programme 99, tickets 100, venues 100. The page audit then found links only 26 px high on the home page, and they were fixed.
- Accepted: the structure, the lineup poster and the dark layer over photos.
- Modified (what and why): the hero text block was centred instead of left-aligned (fixed with a width rule); the Tickets button on phones now appears only after the hero, so it does not cover the text.
- Rejected (what and why): the same card grid on every page. The plan named it as one reason the site still felt like a prototype, so the home page now mixes a poster, tiles, bands and columns.
- Errors/limitations found: the contrast of the hero text over real photographs could not be measured before the photographs existed. With the 25 photographs in, a pixel-sampling script (text hidden, the area behind it photographed, the brightest 3 % of pixels compared with the text colour) flagged text in page headers and mood tiles, because stage lights sat under letters. The dark layers over page headers and tiles were made stronger (0.3 to 0.56 and 0.2 to 0.5 at the top) and the flags for headers and tiles disappeared. The script also flags chip borders and the countdown chip, which are false alarms (read by eye).

## 2026-12-01 – Timetable grid – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), the app's built-in browser, axe-core, Playwright
- Prompt (short): add a timetable (venues across, time down) next to the programme list, with the same filters.
- What AI produced: `timetable_html()` in `scripts/build-site.py` (one table per day, a cell per session), the List and Timetable switch and the filter handling in `web/js/programme.js` (cells that do not match are dimmed and made inert), and the CSS.
- How we verified it: a count of the cells (must be 65), screenshots with the cells compared to their times, the Playwright step (65 cells, Saturday hidden when Friday is chosen) and axe-core on the timetable state.
- Accepted: a real table (venues are columns, every cell carries its own start and end time as text), shown on screens of 900 px and more.
- Modified (what and why): the first version used 30-minute rows, as the plan said. It lost two of the 65 sessions (63 cells instead of 65): many sets do not start or end on a half hour (for example the Saturday night sets at 00:10, 01:40 and 03:10), so their cells overlapped. It now uses 5-minute rows of 10 px, with the session content placed inside the cell so the rows do not grow, and the script stops if a time is not a multiple of 5 minutes or if sessions overlap. axe-core then found a colour contrast of 4.17:1 on timetable titles (link colour on a tinted cell). The titles now use the text colour with a coloured underline. Short cells hide the type label so the title fits.
- Rejected (what and why): a grid made of positioned blocks without a table (worse for screen readers), and showing the timetable on phones (too narrow; the list stays the phone view).
- Errors/limitations found: `programme.html` grew to about 175 KB because both views are in the HTML (the server compresses it). The first column with the times is drawn by CSS and hidden from screen readers; the times are in the cells.

## 2026-12-01 – Simulated ticket checkout – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), the app's built-in browser, Playwright, axe-core
- Prompt (short): let a visitor choose a pass and place a demo order, without any payment.
- What AI produced: `web/js/tickets.js` and the markup in `build_tickets()`. One form: pass cards, number of passes (the Group Full Pass needs 4 or more), name, email, a box to confirm that this is a demonstration, a live summary. The confirmation shows an order number, demo tickets with a drawn pattern that cannot be scanned, a print button (print CSS), a calendar file for the three days, and a link back to My Programme. Orders are kept in `localStorage` under `atardecer.orders.<account or guest>`. My Programme lists them under My tickets. A saved order opens again with `?order=`. There are no card fields.
- How we verified it: Playwright (WebKit and Chrome, phone and desktop): the group pass starts at 4, the consent error shows, an order gives 4 demo tickets, My Programme lists the order. A saved order reopens from its `?order=` link (checked in Chrome). axe-core on the order confirmation and on the checkout errors.
- Accepted: a form on the existing Tickets page, no new page, no account needed.
- Modified (what and why): the Tickets page jumped from the page header to the pass cards (h3) with no h2, so an h2 "Choose a pass" was added; the confirmation box was a 24 px checkbox, so the whole label is now the click area; the link parameter `pass` became `ticket` (a tool shortened the old name in its logs).
- Rejected (what and why): any card, bank or address fields (even for a demonstration), and a real QR code (it would look like a valid ticket).
- Errors/limitations found: an order placed while logged out is a guest order and does not show in My Programme. The tickets are not valid for anything and say so on the ticket itself.

## 2026-12-01 – Small features: countdown, newsletter, Tickets button, 404, icons – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), headless Chrome, the app's built-in browser, Playwright
- Prompt (short): add the small features that make the site behave like a live product.
- What AI produced: a countdown on the home page ("206 days to go", worked out in the browser; hidden after the festival), a demo newsletter in the footer (the address stays in `localStorage`), a Tickets button on phones that appears after the hero (IntersectionObserver) and is hidden on wide screens, on Tickets and on Login, a per-session Add to calendar and Share (Web Share, otherwise copy the link), `404.html` at the repository root with absolute links (GitHub Pages serves it for any unknown address, no canonical, noindex), favicons and an app icon made from `web/images/logo.svg` by `scripts/make-icons.sh`, and `web/manifest.webmanifest`.
- How we verified it: the countdown text on the home page was compared with the date arithmetic (206 days on 2026-12-01), the Playwright steps (newsletter message, phone menu, Day/Night choice kept after reload, no horizontal scroll) and the offline check (which now also reads `404.html`).
- Accepted: all of these as small additions, none changes the sitemap.
- Modified (what and why): the Tickets button first stayed on screen over the home page text on phones, so it now waits until the hero is out of view.
- Rejected (what and why): social media links in the footer (the festival is fictional, so there are no accounts to link) and a service worker (not in the plan; the manifest gives the name, icons and colours only).
- Errors/limitations found: the share card was remade from the Day hero photograph by `scripts/make-social-card.sh` (1200 x 630, 0.8 MB, title in the site's own font). The 404 page works only on the GitHub Pages address, not from `file://`. Share and Add to calendar were not tried on real phones.

## 2026-12-01 – Search covers Roots and FAQ – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), the app's built-in browser, Playwright
- Prompt (short): make the search do what the specification says (sessions, performers, venues, Roots, FAQ).
- What AI produced: an extension of `web/js/search.js`. It now builds results for the Roots story, timeline, instruments and listening guide and for the FAQ, shows them as their own groups, and writes the query into the heading and the breadcrumb ("Search results for ...").
- How we verified it: a search for "guitar" gave 28 results with a Roots group of 9 (it gave 19 before); a Playwright step searches "requinto" (Roots) and "cloakroom" (FAQ) and checks the groups.
- Accepted: the change, which brings the site in line with function 2 of the specification.
- Modified (what and why): none.
- Rejected (what and why): none recorded for this step.
- Errors/limitations found: the gap was found only when the specification was compared with the site. During testing the browser kept serving the old script from its cache, so the first test looked as if nothing had changed. This was a test setup problem, not a site problem; the tests now use a server that sends no-store headers and a new address.

## 2026-12-01 – Testing round: axe-core, W3C validator, Playwright – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), Playwright (Chrome and WebKit), axe-core, the W3C Nu validator (Java through Homebrew, `vnu-jar` from npm), all installed outside the repository
- Prompt (short): test the review-ready version in real browser engines and with the official validators, and record what is found.
- What AI produced: `scripts/e2e-scenarios.js` (three engines, two screen sizes; 12 shared steps, 1 or 2 more per size and a check for errors in the console and network), `scripts/axe-all.js` (axe-core on every page, in Day and Night, plus 8 interactive states) and the commands for the offline W3C validator on all 143 documents.
- How we verified it: the scripts were run and their output read. In the first runs WebKit passed 25 of 25 steps and Chrome 24 of 25 (the script now has 30 checks per engine, so the final run replaces these counts). The first axe-core run (Chrome, 1280 px, Day only, 150 scans) found 1 problem: timetable title contrast of 4.17:1 (fixed). The W3C validator found 0 errors and 149 warnings "Section lacks heading" on the first run. It now reports 0 errors and 0 warnings after full-width bands without a heading became `div` elements.
- Accepted: the WebKit engine as the stand-in for Safari, and the offline W3C validator as the HTML check (the online one limits repeated use).
- Modified (what and why): the one Chrome failure was a connection reset on `logo.svg` caused by our single-thread test server, so the test server is now multi-threaded; a test expected an empty name field after sign-up, but the account name is prefilled, so the test now checks the consent error.
- Rejected (what and why): calling Firefox tested. Playwright's Firefox does not start on this Mac: it stops with "Could not find profile folder", also outside the sandbox and with another temporary folder. Firefox is a hand test for Sebastian.
- Errors/limitations found: WebKit as built by Playwright is not Safari on a real Mac or iPhone. No screen reader was run by us. The runs used a local server. Final run (2026-12-01, build with photographs and the teacher-feedback fixes): axe 449 scans, 0 violations; page audit 142 pages at 4 widths, 0 problems; end-to-end 62 of 62 steps in Chrome and WebKit over http and 62 of 62 from file://; W3C 143 documents, 0 errors, 0 warnings. Not run on the live site by the time of this entry.

## 2026-12-01 – Quality gate, visual QA and content QA passes – Claude Code (three parallel forks)
- Tool/model: Claude Code (Sonnet 5.5), `scripts/quality-gate.py`, two read-only review agents (visual, content) that worked in parallel with the main session, Playwright, headless Chrome
- Prompt (short): run the project quality gate; look at every page type on phone and desktop in Day and Night; read every text in `data.json` against the data fields and each other.
- What AI produced: `scripts/quality-gate.py` (the six checks of the project skill in one table), `scripts/run-audit.js`, `scripts/run-lighthouse.sh`, `scripts/make-submission-5.sh`; a visual report with 12 defects and tested CSS patches; a content report with 36 problem groups (3 high) and 56 exact fixes.
- How we verified it: the gate first reported 3 failures; two were mistakes of the script itself (the word "react" inside a bio, and the 404 page's links to our own address) and one was real: a `max-width` media query for tables, which breaks the mobile-first rule (present since Seminar 4). The table CSS was turned mobile first and the computed style of every table element was compared before and after at five widths (only an invisible pseudo-element value differed). The visual pass found contrast failures axe cannot see (hero and portrait text over images, 1.9:1 to 3.1:1); fixes were applied, the home page was re-screenshotted at phone and desktop size and read. The content pass found false statements (a sunset at 18:30 when the real sunset is about 21:32, a quiet space at a venue that has none, "closes the festival" before eight more sessions). 52 of 56 text fixes were applied by a script that checks that each old text occurs exactly once, plus one optional fix; the data check and all later checks were re-run.
- Accepted: all patches and fixes except four optional text fixes (three skipped), and two minor visual items (long phone filter list on Programme, duplicate heading and caption on two tables), which stay as known shortcomings.
- Modified (what and why): one patch used a spacing token that does not exist (`--s10`), so it was changed to `--s8`; the id check of the fix script was loosened to "any parent has the id" for nested fields.
- Rejected (what and why): trusting axe alone for contrast on images.
- Errors/limitations found: the review agents did not run Firefox. The photographs are still missing, so the photo contrast must be measured again when they arrive.

## 2026-12-01 – Teacher's remarks on Seminar 4 and the 25 photographs – Claude Code (two parallel forks)
- Tool/model: Claude Code (Sonnet 5.5), `scripts/optimize-images.py`, Pillow, Playwright; two forks worked on separate files at the same time
- Prompt (short): the team delivered the 25 Flow photographs; the user pasted the teacher's full remarks and asked to fix them as a senior web designer, with agents in parallel and a short deadline.
- What AI produced: the photographs processed to 75 WebP files (3.8 MB) with credits in `data.json` and `assets-src/flow/LOG.csv`, a new share card; stronger dark layers over photos; Fork A: quiz and level guide moved below the session list on phones, filters folded, the Timetable usable on phones in a scrollable region (first session card at 665 px instead of about 1,700 px at 390 px); Fork B: `<time datetime>` in every generated card, `data-start`, `data-end`, `data-venue` on cards and Save buttons, a generated `web/js/times.js` (7 KB), and a clash warning at the moment of saving; one new end-to-end step.
- How we verified it: the 25 images were read on a contact sheet and in the pages; the pipeline output was checked against size budgets (one image over budget got a lower quality); contrast over photos was sampled by pixels; Fork A measured the card position and scroll width at 320, 390 and 1280 px and read screenshots; Fork B ran a Playwright test that saves the two sessions from the teacher's example (Welcome Sea Social 12:00–13:00 and Your first bachata 12:30–13:45) on the programme and session pages and checks the toast; the main session re-ran data validation, the offline check, the quality gate, W3C, axe, the page audit, the end-to-end steps in two engines (http and file://) and Lighthouse.
- Accepted: all of the above. Two of the teacher's remarks were already answered by earlier work (the Tickets passes have Choose buttons that open a checkout, and the home page lists the Opening Show); we checked them in the built pages instead of assuming.
- Modified (what and why): the toast names the session saved earlier, not the new one, which is clear enough; the gallery photos came as portraits, so they are cropped to 3:2.
- Rejected (what and why): rebuilding Search and My Programme as static pages, because their content depends on the query and the account.
- Errors/limitations found: the images were checked at page size, not at 100 % zoom in every corner; Firefox, real phones and a screen reader are still hand tests.

## 2026-12-15 – Seminar 6: red-team audit of our two draft reviews of Project 133 – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), Playwright with Chromium 147 (offline), axe-core 4.14.0, a screenshot viewer; the scripts are kept in `review/verify-133/`
- Prompt (short): check the two review files our teammates wrote about the assigned project (Project 133, Summerwave Festival 2027) like a red team, against the other team's package and the course brief for Seminar 6, and say whether to fix or submit.
- What AI produced: `review/review.md` (merged review: 11 findings, 1 major and 10 minor, two step tables for the key scenarios, positives, limits), `review/review-audit-133.md` (verdict for each draft point, course checklist, one-minute hand checks), 10 test scripts and 6 screenshots.
- How we verified it: each claim was run, not only read. Menu at 14 widths from 320 to 1440 px, with Escape, focus return and outside click; both key scenarios at 1280 and 375 px; 26 search queries; all 96 day, stage and genre combinations (computed from the site's own data and through the page); axe-core on 10 pages at 2 widths (0 violations, 42 passed rules on Programme); 365 keyboard stops (0 without a focus ring); horizontal overflow at 4 widths (0); JavaScript switched off; target sizes with the 24 px spacing exception; the exact CSS rules read at `style.css:989`, `:1252`, `:1268`. Each number in `review.md` comes from one of these runs. Screenshots were read before they were used.
- Accepted: 8 of the 11 draft points in some form (labels, back link, search, tickets, giveaway validation, not-found state, `aria-current`, naming), plus new findings F-07, F-08 (b), F-10, F-11 that neither draft had.
- Modified (what and why): severity of "View Full Programme" from Major to Minor (a workaround exists and the page shows the count); the two search points were merged and kept as Major; the naming finding was reworded because the page heading is "Stages & Venues" and the other team's specification itself says "Venues / Stages"; the `aria-current` finding was widened to Performer Detail so the fix is consistent.
- Rejected (what and why): the draft claim that the menu button is hidden between 768 and 1099 px (false: a later CSS rule overrides the earlier one, the button works on every width); "no reset button in an empty filter result" (the empty state cannot be reached, every combination has a result); "keyboard focus friction" (no defect found in 365 stops); "duplicate giveaway submissions" (a demo that stores nothing); the example word "wheelchair" (not on the page). Two guesses of the AI itself also failed their checks: a label-in-name problem on the day buttons (axe flagged only the arrow symbols) and a target-size failure on the programme links (the spacing exception applies).
- Errors/limitations found: Firefox and WebKit would not start (the installed Playwright builds do not match), so all runs use Chromium; no screen reader, real phone or Safari run; text contrast over the home photo was judged from a screenshot, not measured. A lilac menu link in a screenshot looked like a bug and was a hover state from the test mouse. An early script read the wrong list and was rewritten. A person still has to repeat the findings by hand; the steps are in `review/review-audit-133.md`, section 6. The presentation file for Seminar 6 is not built yet.

## 2026-12-15 – Seminar 6: review presentation – Claude Code
- Tool/model: Claude Code (Sonnet 5.5), pptxgenjs (outside the repository), react-icons and sharp (icons and one crop of a screenshot), LibreOffice (rendering), the validator and text reader of the pptx skill
- Prompt (short): build the Seminar 6 presentation (3 to 5 minutes) from the verified findings: methods, the most important findings with severity, why, fix, AI use and its verification.
- What AI produced: `scripts/make-deck-6.js` and `review/presentation-seminar6.pptx`: 6 slides with speaker notes (614 words, about 4.2 minutes at 145 words per minute), built on a theme with three layouts and four sections. Slides: title with the result (11 findings, 1 major, 0 critical); methods and severity scale; the major finding (search) with a screenshot; three minor findings; AI use with the numbers of the checks and the draft point that a test refuted; priorities and what works well.
- How we verified it: the file validator passed ("All validations PASSED"); the text was read back from the file and holds no placeholder marker; every number on the slides was compared with `review/review.md` and the script results (11, 1 and 0 findings; 26 search queries; 14 widths; 96 filter combinations; 365 keyboard stops; 20 of 60 and 7 of 60 performances); all six slides were rendered to images and read one by one.
- Accepted: the six slides and the notes, after the two fixes below. Only F-01 to F-04 are shown, because all eleven findings do not fit into five minutes; the full list stays in `review.md`.
- Modified (what and why): the first render had centred titles, and on slide 3 the title ran under the severity chip, so titles are now left-aligned. Two words were split over two lines ("axe-core" and "re-entry"), so the sentences were rewritten. Small screenshots of F-02 to F-04 were dropped because the text in them is unreadable at that size; big numbers carry those slides instead.
- Rejected (what and why): a deck with one slide per finding, which would have needed about 9 slides for 5 minutes.
- Errors/limitations found: the speaking time is estimated from the word count and has not been rehearsed aloud. The slides were rendered in LibreOffice, not in PowerPoint (Cambria and Calibri are standard Office fonts). The notes of slide 5 contain one bracketed sentence about a hand check by the team, which may be said only if it is true. The split of speakers is a suggestion. The checker needed Python 3.12 and a few packages in a scratch environment, which is not part of the repository.

## 2026-12-24 – Final round: the five fixes from Group 188's review, final documentation and package – Claude Code (four parallel forks)
- Tool/model: Claude Code (Sonnet 5.5), four forks that worked on separate files at the same time (guest orders; filters; map; documentation), Playwright 1.66 (Chrome, and WebKit through its executable path), axe-core, the W3C Nu validator (Java through Homebrew, `vnu-jar` from npm in a scratch folder)
- Prompt (short): improve the site after the review of Group 188 (quantity 1.5, Share in another browser, tickets not kept without login, highlight filters, improve the map), then prepare the final submission in the mandatory structure with `documentation.md`.
- What AI produced: whole-number validation of the ticket quantity (`web/js/tickets.js`); one `Site.share` with share sheet, clipboard, copy command and a link box (`web/js/site.js`); `Site.claimGuestOrders` with the claim link and the same-email rule (`site.js`, `login.js`, `tickets.js`, `my-programme.js`); filter highlight and removable chips (`programme.js`, `performers.js`, generator, CSS); a scaled map with labels, walking minutes, legend, a default venue, arrow keys and OpenStreetMap links (generator, `venues.js`, CSS); `documentation.md` in the four mandatory sections, `review/received-review.md`, a change line in the specification; `scripts/e2e-final-fixes.js`, `scripts/make-final-submission.sh`, `scripts/audit-final.py`.
- How we verified it: the new script ran 29 of 29 steps in Chrome at 1280 px, 30 of 30 at 375 px and 29 of 29 in WebKit; the old scenarios ran 31 of 31 steps in Chromium (http and file://) and in WebKit; the W3C validator gave 0 errors and 0 warnings on 144 documents; axe-core 449 scans, 0 violations; the page audit 0 problems at four widths; `check-site.py` and the quality gate 8 of 8. The map was also read in screenshots at 320, 375 and 1280 px in Day and Night. The documentation texts about the fixes were compared with the code and the test output before the test results were written in.
- Accepted: all five fixes and the documentation structure. The two documentation forks' claims were kept only where the code agreed (for example the specification line names functions 1, 6, 8, 9 and 10, which is right, instead of the 5, 6, 8 and 9 that I had written in the prompt).
- Modified (what and why): the audit rule "text under 14 px" caught the new map labels at 11 px, so they were set to 14 px; `check-site.py` and `audit-pages.js` flagged the OpenStreetMap links as external references and now allow that one address for links only (nothing is loaded from it); the e2e script takes a WebKit path because the installed browser build does not match the new Playwright.
- Rejected (what and why): the teacher's visual remarks of 2026-12-01 (fewer frames, pictures for all performers, a slimmer programme list) were deferred, because they touch every page type and every test baseline this late; they are written down as known shortcomings. Hiding the guest-order claim behind a log-in-only checkout was rejected, because guest ordering is what the review asked us to keep working.
- Errors/limitations found: one desktop run failed 8 of 9 steps because a second test ran against the same single-thread test server; it passed alone, so it was a test set-up problem. Playwright's Firefox does not start on this Mac, so Firefox is untested by script. The Share paths were tested by replacing the browser functions with ones that refuse or fail, not on every real browser. "Improve the map" and "highlight filters" were short comments, so the changes are our reading of them. The "2 min" label on the map touches pin 2 at 320 px.

## 2026-12-24 – Red-team audit of the final package – Claude Code
- Tool/model: Claude Code (Sonnet 5.6), Playwright (Chrome, WebKit), axe-core, the W3C Nu validator, Lighthouse, a layout-shift probe and Python scripts written for the audit
- Prompt (short): red-team all requirements, feedback, the final submission file and the required formats.
- What AI produced: an attack on the unzipped package (live page code of 17 states, links with exact letter case, personal data and junk files, every specification promise in a browser), fixes for what it found, more checks in `scripts/audit-final.py` and `scripts/e2e-final-fixes.js`, and `docs/evidence/lighthouse-final.md`.
- How we verified it: each finding was reproduced first and re-measured after the fix. Invalid `undefined` attribute on generated buttons: seen in the validator output and in the DOM; after the fix the new test steps pass. Layout shift: 0.33 (Programme) and 0.15 (session page) before, 0.002 both after, with the same probe; Lighthouse maximum 0.079. After the fixes: five-change test 31 of 31 (desktop), 32 of 32 (phone), 31 of 31 (WebKit); scenarios 31 of 31 in Chromium (http, file) and WebKit; W3C 144 documents, 0 errors and warnings; axe 449 scans, 0 violations; page audit 0 problems.
- Accepted: the two site fixes, a no-JavaScript message on the login page, honest wording for the team statuses in the specification, a package note that names the files kept only in the repository, removal of placeholder `.gitkeep` files from the package.
- Modified (what and why): my first reading that the layout shift was caused by the last round was wrong; the Seminar 5 build measures the same, so the documentation says so.
- Rejected (what and why): marking the hand tests of Oscar and Sebastian as done, because no result is recorded; adding `scripts/` or `docs/` to the package, because the brief fixes its structure.
- Errors/limitations found: the earlier checks missed both defects, because the validator only read the static pages and no layout-shift test existed. Parallel test runs can reset connections on the local test server and show false failures; those runs were repeated alone. Firefox, real phones and a screen reader are still not tested.

## 2026-12-24 – Re-check of Group 188's five points on the live site – Claude Code
- Tool/model: Claude Code (Sonnet 5.6), Playwright (Chrome, WebKit), axe-core, the W3C Nu validator
- Prompt (short): double-check that the five mistakes the review group found are solved.
- What AI produced: the five-change test run against the live address, a script that types the reviewers' inputs with real keys and presses Share with nothing replaced, then two fixes.
- How we verified it: the first run on the live site passed 31, 32 and 31 steps, but the real-key script showed two gaps: in WebKit `0,5` placed an order for 5 passes (the number field dropped the comma; `0,8` ordered 8, `1,0` ordered 10), and Share gave no visible response on the page where the browser had a share menu. After the fixes: 36 of 36 (Chrome desktop), 37 of 37 (Chrome phone), 36 of 36 (WebKit); scenarios 31 of 31 in Chromium and WebKit; the Share panel read in two screenshots, 0 axe violations on it.
- Accepted: the quantity field as text with a number keypad; a Share panel that is always shown.
- Modified (what and why): the panel is scrolled clear of the floating Tickets button, which covered Copy link on a phone.
- Rejected (what and why): catching only the comma key, because a value can also be pasted.
- Errors/limitations found: the earlier scripted test set the field values directly and replaced the share functions, so it could not see either gap; "all five points solved" had been reported too early. The real share menus of Safari, Android and Windows cannot be seen by script, and Firefox is still untested.

## 2026-12-25 – Record the team's hand tests – Faiaz
- Tool/model: Claude Code (Claude Sonnet 5.6)
- Prompt (short): the manual tests by Oscar and Sebastian are all done and everything is okay.
- What AI produced: updated the test results, team roles and known shortcomings in documentation.md and the two Seminar 5 status lines in project-specification.md; rebuilt the final package.
- How we verified it (concrete check, script, tool, manual review, with result): the hand-test result itself comes from the team's report and was not checked by AI. The package was checked with scripts/make-final-submission.sh (copies identical) and scripts/audit-final.py.
- Accepted: the team's report that the planned hand tests passed.
- Modified (what and why): written as a team report, with a note that devices, browser versions and steps were not recorded, because no such notes were given.
- Rejected (what and why): listing device models or browser versions, because none were provided.
- Errors/limitations found: the hand tests have no step-by-step record.

## 2026-12-25 – Last check of the final package against the brief – Faiaz
- Tool/model: Claude Code (Claude Sonnet 5.6)
- Prompt (short): I am the one who submits it; make sure everything checks the box.
- What AI produced: a line-by-line check of the unzipped zip against the final brief; fixes in the documents (Faiaz named as submitter, "six weeks" corrected to ten, change-table row order, unclear Seminar 3 row, a stale "To do" and stale status line in the specification, a statement of what was accepted, a table of published sources for performance, accessibility and search); new Lighthouse evidence; a README section.
- How we verified it (concrete check, script, tool, manual review, with result): a grader script on the unzipped zip (links, metadata, headings, semantic elements, data files, privacy, tables); Playwright 62/62, 72/72 and 37/37 steps; axe-core 449 scans, 0 violations; W3C validator 0 errors; page audit 0 problems; Lighthouse on 12 pages (performance 96 to 100); source statements read in search excerpts of web.dev, w3.org, developers.google.com and llmstxt.org.
- Accepted: the fixes above.
- Modified (what and why): the Lighthouse text now says that three phone pages paint after 2.6 to 2.7 s, above the 2.5 s of web.dev.
- Rejected (what and why): changing site code on the upload day to gain 0.2 s of paint time, because a tested site is worth more.
- Errors/limitations found: earlier documents had a wrong duration and stale lines; the sources were read as excerpts, not as whole pages.

## 2026-12-25 – Last visual pass: teacher's three remarks of 2026-12-01 – Faiaz with Claude Code
- Tool/model: Claude Code (Claude Sonnet 5.6).
- Prompt (short): "Can we fix it, so we don't lose marks and we follow the teacher?", then "Yes, go ahead" to the plan: logos, no frames, slimmer programme list.
- What AI produced: `scripts/make-logos.py` and 56 SVG logos in place of 12 shared avatars; CSS that removes frames around content blocks; a programme list entry with day and time, title, act and venue; updated documents.
- How we verified it: screenshots of 14 page states read one by one; `validate-data.py`, `check-site.py`, `quality-gate.py` (first run 7 of 8: a max-width media query broke the mobile-first rule, rewritten, then 8 of 8); scenarios 62 of 62 (Chromium and WebKit, phone and desktop, `file://`); five cross-review fixes 36 + 36 + 37 steps; axe-core 449 scans, 0 violations; W3C validator 0 messages; page audit 0 problems at 320, 375, 768 and 1280 px.
- Accepted: the logos, the open layout, the shorter list.
- Modified (what and why): table styling on phones rewritten mobile first; the legend indent in the checkout removed.
- Rejected (what and why): AI portraits for the 25 instructors and singers (25 new images to generate and check, and a change to the team's people policy).
- Errors/limitations found: the first edit of `make-images.py` also removed a helper it still needed; a rerun showed the crash and it was repaired. The list no longer shows the level. The team's hand tests were done before this pass.
