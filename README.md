# Atardecer Bachata Festival (web-design-project)

CZU Web Design course project: a website for a fictional bachata festival in Valencia, 25–27 June 2027. Sea by day, club by night.

**Team:** Faiaz Hossain Mazumder Yen (A), Oscar Muz (B), Sebastian Betancur (C).

## Final submission

| File | What it is |
|---|---|
| `Final Submission.zip` | The upload file: one folder `projekt/` with `project-specification.md`, `documentation.md`, `data.json`, `data.xml`, `prototype/`, `web/` and `review/received-review.md`. Build with `sh scripts/make-final-submission.sh`, check with `python3 scripts/audit-final.py` |
| `documentation.md` | Development and changes, cross-review, work process, use of AI |

The site: https://faiazyen.github.io/web-design-project/web/ , or open `web/index.html` by double-click. Our Seminar 6 review of the assigned project is `review/review.md`.

## Seminar 2 deliverables

| File | What it is |
|---|---|
| `project-specification.md` | Specification: identity, purpose, target groups, information architecture, interactive functions, scenarios, data model, AI use |
| `data.json` | Data foundation (source of truth): 1 festival, 3 days, 3 venues, 64 performers, 65 programme items |
| `data.xml` | The same data as XML, generated from `data.json` |
| `presentation.pptx` | 5-slide presentation (3 to 5 minutes) |

**Upload zip:** `Seminar 2 Submission.zip` is the same folder, zipped.

**Upload folder:** `Seminar 2 Submission/` holds a copy of these four files, ready for Moodle. If a root file changes, run `sh scripts/make-submission.sh` to refresh the copies and check they are identical.

## Seminar 3 deliverables

| File | What it is |
|---|---|
| `prototype/` | Mid-fidelity HTML prototype. Live: https://faiazyen.github.io/web-design-project/prototype/ . Offline: open `prototype/index.html` by double-click |
| `progress-02.md` | Functions, user needs, verification, use of AI |
| `presentation-seminar3.pptx` | 5-slide presentation |

Visual preview of the planned look: `prototype/visual-preview.html` (live: https://faiazyen.github.io/web-design-project/prototype/visual-preview.html).

`Seminar 3 Submission/` holds a copy of these (plus `docs/design-kit.md` and the verification evidence), and `Seminar 3 Submission.zip` is the same folder zipped. Refresh with `sh scripts/make-submission-3.sh`.

## Seminar 4 deliverables

| File | What it is |
|---|---|
| `web/` | The real website: 142 plain HTML pages, CSS, JavaScript. Live: https://faiazyen.github.io/web-design-project/web/ . Offline: open `web/index.html` by double-click |
| `progress-03.md` | What was implemented, UX and design trends used, changes since the prototype, tests, use of AI |
| `presentation-seminar4.pptx` | 6-slide presentation (about 4 minutes) |
| `documentation.md` | Running write-up: change table for the 15% rule, cross-review, work process, use of AI |

`Seminar 4 Submission/` holds a copy of these (plus the verification record and screenshots), and `Seminar 4 Submission.zip` is the same folder zipped. Refresh with `sh scripts/make-submission-4.sh`.

## Seminar 5 deliverables

| File | What it is |
|---|---|
| `web/` | The review-ready website: 142 plain HTML pages plus `404.html`, with photographs, a timetable, a simulated ticket checkout and the other functions. Live: https://faiazyen.github.io/web-design-project/web/ . Offline: open `web/index.html` by double-click |
| `project-specification.md` | The specification, sent with the site to the other team. It matches the site |
| `progress-04.md` | Current status, known shortcomings, what we tested and how, use of AI and how we checked it, and how to review |
| `presentation-seminar5.pptx` | The short presentation of the site in the state that is reviewed |
| `documentation.md` | Running write-up: change table for the 15% rule (rows 9 to 17 are Seminar 5), cross-review, work process, use of AI |

`Seminar 5 Submission/` holds a copy of `web/`, `project-specification.md`, `progress-04.md` and the presentation, and `Seminar 5 Submission.zip` is the same folder zipped. Refresh with `sh scripts/make-submission-5.sh`.

Photographs are made in Google Flow from the prompts in `docs/flow-prompt-pack.md`. The big originals stay in `assets-src/flow/` (not in git). The credit and the prompt of every image are recorded in `docs/image-prompts.md`.

## Supporting files

- `ai-log.md`: log of every AI-assisted step (what AI did, how it was checked, what was accepted, changed, rejected)
- `docs/data-schema.md`: data schema with one example per entity
- `review/spec-critique-checklist.md`: checklist for B and C
- `CLAUDE.md` and `.claude/skills/`: project rules and skills for Claude Code

## Commands (Python 3, no installs)

```bash
python3 scripts/validate-data.py   # check data.json
python3 scripts/build-data.py      # data.json -> web/js/data.js
python3 scripts/json-to-xml.py     # data.json -> data.xml, and check they match
python3 scripts/build-site.py      # data.json -> the 142 pages, sitemap.xml, robots.txt, llms.txt in web/
python3 scripts/check-site.py      # offline check of the built site: links, tags, JSON-LD, contrast
```

Tools for images, fonts, icons and tests. They run on our own computers and need extra installs (Pillow, fonttools, Playwright, axe-core, Java for the W3C validator). None of them is part of the site:

```bash
python3 scripts/make-flow-pack.py        # docs/flow-prompt-pack.md and assets-src/flow/LOG.csv (the Google Flow prompts)
python3 scripts/optimize-images.py       # assets-src/flow/*.png -> web/images/photos/*.webp, manifest, image fields in data.json (Pillow)
python3 -I scripts/make-fonts.py <fraunces-normal.woff2> <fraunces-italic.woff2>   # cut the two Fraunces files (fonttools, brotli)
sh scripts/make-icons.sh                 # favicon and app icons from web/images/logo.svg (headless Chrome)
python3 scripts/make-logos.py            # one logo per performer without a photograph (writes web/images/logos and data.json)
NODE_PATH=<node_modules> BASE=http://127.0.0.1:8765/web/ node scripts/e2e-scenarios.js   # key scenarios in WebKit, Chrome, Firefox (Playwright)
NODE_PATH=<node_modules> BASE=http://127.0.0.1:8765/web/ node scripts/axe-all.js         # axe-core on every page, Day and Night, plus states
NODE_PATH=<node_modules> BASE=http://127.0.0.1:8765/web/ node scripts/run-audit.js       # page audit of every page at 320, 375, 768 and 1280 px (runs scripts/audit-pages.js)
python3 scripts/quality-gate.py          # the six project checks in one table: data, headings, alt and labels, no framework, overflow, JSON-LD
sh scripts/run-lighthouse.sh http://127.0.0.1:8765/web/ docs/evidence/lighthouse-seminar5.md   # Lighthouse on 12 key pages (npx fetches it)
sh scripts/make-submission-5.sh          # the Seminar 5 submission folder and zip
```

The website itself (`web/`) is plain HTML, CSS and JavaScript, needs no build to run, and works from `file://`. `build-site.py` is only run on our own computers when `data.json` changes.
