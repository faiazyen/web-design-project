#!/usr/bin/env python3
"""Audit of the "Final Submission" folder and zip against the final brief. Standard library only.
Prints a checklist (requirement | result | evidence). Exit code 1 when something is missing.
Usage: python3 scripts/audit-final.py
"""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "Final Submission"
P = DIR / "projekt"
ZIP = ROOT / "Final Submission.zip"
rows = []


def add(req, ok, ev):
    rows.append((req, ok, ev))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# 1 mandatory structure
for name in ("project-specification.md", "documentation.md", "data.json", "data.xml"):
    add("projekt/%s present" % name, (P / name).is_file() and (P / name).stat().st_size > 500, "%d bytes" % (P / name).stat().st_size if (P / name).is_file() else "missing")
add("projekt/prototype/ present", (P / "prototype" / "index.html").is_file(), "%d files" % len([f for f in (P / "prototype").rglob("*") if f.is_file()]) if (P / "prototype").exists() else "missing")
web = P / "web"
add("projekt/web/index.html, css/, js/, images/", all([(web / "index.html").is_file(), (web / "css").is_dir(), (web / "js").is_dir(), (web / "images").is_dir()]),
    "%d HTML files" % len(list(web.rglob("*.html"))) if web.exists() else "missing")
add("projekt/review/received-review.md present", (P / "review" / "received-review.md").is_file(), "%d bytes" % (P / "review" / "received-review.md").stat().st_size if (P / "review" / "received-review.md").is_file() else "missing")
top = sorted(x.name for x in P.iterdir() if x.name != ".DS_Store") if P.exists() else []
allowed = {"project-specification.md", "prototype", "documentation.md", "data.json", "data.xml", "web", "review"}
add("nothing outside the mandatory structure at the top level", set(top) <= allowed, ", ".join(top))
rev = sorted(x.name for x in (P / "review").iterdir() if x.name != ".DS_Store") if (P / "review").exists() else []
add("review/ holds only received-review.md", rev == ["received-review.md"], ", ".join(rev))

# 2 copies equal the repository
diff = []
for src, dst in (("web", web), ("prototype", P / "prototype")):
    for f in sorted((ROOT / src).rglob("*")):
        if f.is_file() and f.name not in (".DS_Store", ".gitkeep"):
            g = dst / f.relative_to(ROOT / src)
            if not g.is_file() or sha(f) != sha(g):
                diff.append(f.relative_to(ROOT).as_posix())
for name in ("project-specification.md", "documentation.md", "data.json", "data.xml"):
    if sha(ROOT / name) != sha(P / name):
        diff.append(name)
add("web/, prototype/ and the four files equal the repository (checksums)", not diff, "%d differences %s" % (len(diff), diff[:3]))

# 3 data foundation minimum scope
try:
    d = json.loads((P / "data.json").read_text(encoding="utf-8"))
    n = (len(d["days"]), len(d["venues"]), len(d["performers"]), len(d["programmeItems"]))
    add("data.json: at least 3 days, 2 venues, 60 performers, 60 programme items", n[0] >= 3 and n[1] >= 2 and n[2] >= 60 and n[3] >= 60, "%d days, %d venues, %d performers, %d items" % n)
except Exception as e:  # noqa
    add("data.json readable", False, str(e))

# 4 documentation.md sections and template
doc = (P / "documentation.md").read_text(encoding="utf-8") if (P / "documentation.md").is_file() else ""
for label, pat in (("Project Development and Changes", r"^#+ .*Project development and changes"), ("Cross-Review", r"^#+ .*Cross-review"),
                   ("Work Process", r"^#+ .*Work process"), ("Use of AI", r"^#+ .*Use of AI")):
    add("documentation.md has section: %s" % label, bool(re.search(pat, doc, re.M | re.I)), pat[4:])
add("Cross-Review table has the template columns", bool(re.search(r"\|\s*Comment\s*\|\s*Severity\s*\|\s*Decision\s*\|\s*Implemented change", doc, re.I)), "Comment | Severity | Decision | Implemented change")
add("documentation.md names trends and best practices, and SEO/AEO/GEO", bool(re.search(r"trends and best practices", doc, re.I)) and bool(re.search(r"AEO", doc)) and bool(re.search(r"GEO", doc)), "text found")
add("no open markers in the documents", not re.search(r"\[\[|\bTODO\b|\bXX\b", doc + (P / "review" / "received-review.md").read_text(encoding="utf-8")), "none" )
add("documentation.md mentions Group 188's five comments", all(w in doc.lower() for w in ("quantity", "share", "map", "filter")), "keywords found")

# 5 site rules: client-side only, metadata on every page, no secrets
bad_fetch, no_meta, ext = [], [], []
for f in web.rglob("*.html"):
    t = f.read_text(encoding="utf-8", errors="ignore")
    if not re.search(r"<title>[^<]{5,}</title>", t) or 'name="description"' not in t or 'name="viewport"' not in t:
        no_meta.append(f.relative_to(web).as_posix())
for f in list(web.rglob("*.js")):
    if f.name not in ("data.js", "times.js") and re.search(r"\bfetch\s*\(", f.read_text(encoding="utf-8", errors="ignore")):
        bad_fetch.append(f.name)
for f in list(web.rglob("*.html")) + list(web.rglob("*.css")):
    t = f.read_text(encoding="utf-8", errors="ignore")
    if re.search(r"(react|vue|bootstrap|tailwind)[.@/-]", t, re.I) and re.search(r"<script[^>]+src=\"https?://", t):
        ext.append(f.name)
add("every page has a specific title, a description and a viewport tag", not no_meta, "%d of %d pages" % (len(list(web.rglob("*.html"))) - len(no_meta), len(list(web.rglob("*.html")))) if web.exists() else "missing")
add("no fetch() of local data, no framework from a CDN (works from file://)", not bad_fetch and not ext, ", ".join(bad_fetch + ext) or "0 files")
add("no package.json, node_modules or build step inside the package", not list(P.rglob("package.json")) and not list(P.rglob("node_modules")), "none")
hits = []
for f in P.rglob("*"):
    if f.is_file() and f.suffix.lower() in (".md", ".html", ".js", ".css", ".json", ".txt", ".xml"):
        if re.search(rb"bachatageneva|geneva", f.read_bytes(), re.I):
            hits.append(f.relative_to(P).as_posix())
add("the private design reference is not named anywhere", not hits, ", ".join(hits[:3]) or "0 files")

junk = [f.relative_to(P).as_posix() for f in P.rglob("*") if f.name in (".DS_Store", ".gitkeep", "Thumbs.db")]
add("no junk files (.DS_Store, .gitkeep) in the package", not junk, ", ".join(junk[:4]) or "none")
spec = (P / "project-specification.md").read_text(encoding="utf-8") if (P / "project-specification.md").is_file() else ""
add("no unfinished status (To do, In progress) left in the specification", not re.search(r"\|\s*(To do|In progress)\s*\|", spec), "none")
credit = (web / "index.html").read_text(encoding="utf-8") if (web / "index.html").is_file() else ""
add("the site tells visitors the content is AI-generated", "AI-generated" in credit, "footer text")
add("font licence file is bundled", (web / "fonts" / "LICENSE.txt").is_file(), "web/fonts/LICENSE.txt")

# 6 the zip equals the folder
if ZIP.is_file():
    with zipfile.ZipFile(ZIP) as z:
        names = sorted(n for n in z.namelist() if not n.endswith("/"))
        want = sorted("projekt/" + f.relative_to(P).as_posix() for f in P.rglob("*") if f.is_file())
        add("zip has projekt/ at its top and the same files as the folder", names == want and all(n.startswith("projekt/") for n in names), "%d files" % len(names))
else:
    add("Final Submission.zip exists", False, "missing")

w = max(len(r[0]) for r in rows)
print("%-*s  %-4s  %s" % (w, "Requirement", "OK", "Evidence"))
for req, ok, ev in rows:
    print("%-*s  %-4s  %s" % (w, req, "PASS" if ok else "FAIL", ev))
bad = [r for r in rows if not r[1]]
print("\n%s: %d of %d checks passed" % ("FAIL" if bad else "PASS", len(rows) - len(bad), len(rows)))
sys.exit(1 if bad else 0)
