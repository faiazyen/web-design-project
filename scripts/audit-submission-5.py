#!/usr/bin/env python3
"""Audit of the "Seminar 5 Submission" folder against the assignment. Standard library only.
Prints a checklist (requirement | result | evidence). Exit code 1 when something is missing.
Usage: python3 scripts/audit-submission-5.py ["Seminar 5 Submission"]
"""
import hashlib
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "Seminar 5 Submission")
rows = []


def add(req, ok, ev):
    rows.append((req, ok, ev))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# 1 required files
web = DIR / "web"
add("review-ready web/ folder with index.html", (web / "index.html").is_file(), "%d HTML files" % len(list(web.rglob("*.html"))) if web.exists() else "missing")
for name in ("project-specification.md", "progress-04.md", "presentation.pptx"):
    p = DIR / name
    add("%s present and not empty" % name, p.is_file() and p.stat().st_size > 500, "%d bytes" % p.stat().st_size if p.is_file() else "missing")

# 2 web/ equals the repository copy
diff = []
for f in sorted((ROOT / "web").rglob("*")):
    if f.is_file() and f.name != ".DS_Store":
        g = web / f.relative_to(ROOT / "web")
        if not g.is_file() or sha(f) != sha(g):
            diff.append(f.relative_to(ROOT).as_posix())
extra = [f for f in web.rglob("*") if f.is_file() and f.name != ".DS_Store" and not (ROOT / "web" / f.relative_to(web)).is_file()]
add("web/ in the folder is identical to web/ in the repository (checksums)", not diff and not extra, "%d differences" % (len(diff) + len(extra)))

# 3 progress-04 content
pm = (DIR / "progress-04.md").read_text(encoding="utf-8") if (DIR / "progress-04.md").is_file() else ""
for label, pat in (("current status", r"^## 1\. Current status"), ("known shortcomings", r"^## 2\. Known shortcomings"),
                   ("what we tested and how", r"^## 3\. What we tested and how"), ("use of AI and verification of AI outputs", r"^## 4\. Use of AI")):
    add("progress-04.md has: %s" % label, bool(re.search(pat, pm, re.M)), pat[3:])

# 4 no open markers
spec = (DIR / "project-specification.md").read_text(encoding="utf-8") if (DIR / "project-specification.md").is_file() else ""
open_md = [n for n, t in (("progress-04.md", pm), ("project-specification.md", spec)) if re.search(r"\[\[FILL|\bTODO\b|\bXX\b", t)]
slides = 0
open_pp = []
pp = DIR / "presentation.pptx"
if pp.is_file():
    with zipfile.ZipFile(pp) as z:
        names = z.namelist()
        slides = len([n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n)])
        for n in names:
            if n.endswith(".xml") and ("slides/" in n or "notesSlides/" in n):
                txt = " ".join(re.findall(r">([^<]+)<", z.read(n).decode("utf8", "ignore")))
                if re.search(r"(^|[^A-Za-z])XX([^A-Za-z]|$)|\[\[FILL", txt):
                    open_pp.append(n)
add("no open markers ([[FILL, XX, TODO) in the documents", not open_md, ", ".join(open_md) or "none")
add("presentation has slides and no XX markers", slides >= 5 and not open_pp, "%d slides; open markers in: %s" % (slides, ", ".join(open_pp) or "none"))

# 5 evidence files named in progress-04.md exist
missing = []
for m in sorted(set(re.findall(r"docs/evidence/[A-Za-z0-9_./-]+", pm))):
    m = m.rstrip(".,;:)`")
    if m.endswith("/"):
        ok = (DIR / m).is_dir()
    else:
        ok = (DIR / m).is_file()
    if not ok:
        missing.append(m)
add("every docs/evidence/ file named in progress-04.md is in the folder", not missing, "missing: %s" % ", ".join(missing) if missing else "all present")

# 6 the secret reference site must not appear anywhere
hits = []
for f in DIR.rglob("*"):
    if f.is_file() and f.suffix.lower() in (".md", ".html", ".js", ".css", ".json", ".txt", ".xml", ".csv", ".svg", ".webmanifest", ".pptx", ".py", ".sh"):
        data = f.read_bytes()
        if f.suffix.lower() == ".pptx":
            with zipfile.ZipFile(f) as z:
                data = b" ".join(z.read(n) for n in z.namelist() if n.endswith(".xml"))
        if re.search(rb"bachatageneva|geneva", data, re.I):
            hits.append(f.relative_to(DIR).as_posix())
add("the private design reference is not named anywhere", not hits, ", ".join(hits[:3]) or "0 files")

# 7 rules of the project
hard = []
for f in list(web.rglob("*.js")) + list(web.rglob("*.html")):
    t = f.read_text(encoding="utf-8", errors="ignore")
    if f.name != "data.js" and re.search(r"\bfetch\s*\(", t):
        hard.append(f.name)
add("no fetch() in the site (works from file://)", not hard, ", ".join(hard) or "0 files")
add("live link and the git tag are named in progress-04.md", "faiazyen.github.io/web-design-project/web" in pm and "seminar-5" in pm, "link and tag text found" if "seminar-5" in pm else "tag text missing")
add("photographs present (25 originals as WebP sets)", len(list((web / "images" / "photos").glob("*-*.webp"))) >= 60, "%d WebP files" % len(list((web / "images" / "photos").glob("*.webp"))))

w = max(len(r[0]) for r in rows)
print("%-*s  %-4s  %s" % (w, "Requirement", "OK", "Evidence"))
for req, ok, ev in rows:
    print("%-*s  %-4s  %s" % (w, req, "PASS" if ok else "FAIL", ev))
bad = [r for r in rows if not r[1]]
print("\n%s: %d of %d checks passed" % ("FAIL" if bad else "PASS", len(rows) - len(bad), len(rows)))
sys.exit(1 if bad else 0)
