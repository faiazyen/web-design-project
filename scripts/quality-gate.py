#!/usr/bin/env python3
"""Quality gate of the project (the six checks of .claude/skills/quality-gate) on the built site: web/ and 404.html.
Standard library only. Prints a table: check | result | evidence or file:line | fix. Exit code 1 when a check fails.

 1  data integrity                    runs scripts/validate-data.py
 2  every page: one h1, no skipped heading levels, title + meta description + viewport
 3  every img has alt, every input/select/textarea has a label, no div or span used as a button
 4  no external framework, no fetch() of local files, no npm imports, no external requests in web/
 5  no horizontal overflow at 320 px: CSS safeguards here, the real measurement is the browser audit
    (scripts/run-audit.js, report in docs/evidence/page-audit-seminar5.txt)
 6  JSON-LD values match the visible text   runs scripts/check-site.py
Usage: python3 scripts/quality-gate.py
"""
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
PAGES = sorted(WEB.rglob("*.html")) + [ROOT / "404.html"]
VOID = {"meta", "link", "img", "input", "br", "hr", "source", "area", "base", "col", "wbr"}
rows = []          # (number, name, ok, evidence, fix)


def rel(p):
    return Path(p).relative_to(ROOT).as_posix()


def run(cmd):
    r = subprocess.run([sys.executable] + cmd, cwd=str(ROOT), capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.h = []                     # (level, line)
        self.title = ""
        self._t = False
        self.desc = self.viewport = False
        self.imgs_bad = []              # lines
        self.fields = []                # (line, id, labelled_inline, aria)
        self.label_for = set()
        self.label_depth = 0
        self.fake_buttons = []          # lines

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        line = self.getpos()[0]
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.h.append((int(tag[1]), line))
        if tag == "title":
            self._t = True
        if tag == "meta" and a.get("name") == "description" and (a.get("content") or "").strip():
            self.desc = True
        if tag == "meta" and a.get("name") == "viewport" and "width=device-width" in (a.get("content") or ""):
            self.viewport = True
        if tag == "img" and "alt" not in a:
            self.imgs_bad.append(line)
        if tag == "label":
            self.label_depth += 1
            if a.get("for"):
                self.label_for.add(a["for"])
        if tag in ("input", "select", "textarea"):
            if tag == "input" and (a.get("type") or "text") in ("hidden", "submit", "button", "reset", "image"):
                pass
            else:
                self.fields.append((line, a.get("id"), self.label_depth > 0, bool(a.get("aria-label") or a.get("aria-labelledby"))))
        if tag in ("div", "span") and (a.get("role") == "button" or "onclick" in a):
            self.fake_buttons.append(line)

    def handle_endtag(self, tag):
        if tag == "title":
            self._t = False
        if tag == "label":
            self.label_depth = max(0, self.label_depth - 1)

    def handle_data(self, d):
        if self._t:
            self.title += d


# 1 data ---------------------------------------------------------------------------------------------------------
code, out = run(["scripts/validate-data.py"])
last = [l for l in out.splitlines() if l.strip()][-1] if out else ""
rows.append((1, "Data integrity (validate-data.py)", code == 0, last, "read the errors printed by scripts/validate-data.py"))

# 2 and 3 --------------------------------------------------------------------------------------------------------
bad2, bad3a, bad3b, bad3c = [], [], [], []
for p in PAGES:
    s = Scan()
    s.feed(p.read_text(encoding="utf-8"))
    levels = [l for l, _ in s.h]
    if levels.count(1) != 1:
        bad2.append("%s: %d h1" % (rel(p), levels.count(1)))
    prev = 0
    for lv, line in s.h:
        if prev and lv > prev + 1:
            bad2.append("%s:%d heading level skipped (h%d after h%d)" % (rel(p), line, lv, prev))
        prev = lv
    if not s.title.strip():
        bad2.append("%s: no title" % rel(p))
    if not s.desc:
        bad2.append("%s: no meta description" % rel(p))
    if not s.viewport:
        bad2.append("%s: no viewport meta" % rel(p))
    bad3a += ["%s:%d img without alt" % (rel(p), ln) for ln in s.imgs_bad]
    for line, fid, inline, aria in s.fields:
        if not (inline or aria or (fid and fid in s.label_for)):
            bad3b.append("%s:%d form control without label (id=%s)" % (rel(p), line, fid))
    bad3c += ["%s:%d div or span used as a button" % (rel(p), ln) for ln in s.fake_buttons]
n = len(PAGES)
rows.append((2, "One h1, no skipped levels, title, description, viewport on %d pages (static HTML)" % n, not bad2,
             "; ".join(bad2[:3]) if bad2 else "%d pages parsed, 0 problems" % n, "fix the page generator in scripts/build-site.py"))
rows.append((3, "Every img has alt; every input, select, textarea has a label; no div or span used as a button (static HTML)",
             not (bad3a or bad3b or bad3c), "; ".join((bad3a + bad3b + bad3c)[:3]) if (bad3a or bad3b or bad3c) else "0 images without alt, 0 unlabelled controls, 0 fake buttons",
             "add alt or a label, or use a real button or link"))

# JavaScript: are there div or span elements that get a click handler or a button role? (dynamic markup)
js_files = sorted((WEB / "js").glob("*.js"))
fake_js = []
for f in js_files:
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"""role=["']button["']|role:\s*["']button["']|onclick\s*=""", line):
            fake_js.append("%s:%d %s" % (rel(f), i, line.strip()[:80]))
rows.append((3, "No role=button or onclick markup in the JavaScript files (dynamic markup)", not fake_js,
             "; ".join(fake_js[:3]) if fake_js else "%d JavaScript files searched" % len(js_files), "use button or a elements"))

# 4 ---------------------------------------------------------------------------------------------------------------
bad4 = []
assets = js_files + sorted((WEB / "css").glob("*.css"))
OWN = "https://faiazyen.github.io/web-design-project/"      # the site's own address (404.html must use absolute links)
for f in assets:
    is_data = f.name == "data.js"                              # generated content (prose), not code: only URLs are checked
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        code_part = line.split("//")[0] if f.suffix == ".js" and "://" not in line.split("//")[0] else line
        if not is_data and re.search(r"\bfetch\s*\(|XMLHttpRequest|\bimport\s+[\w{*]|\brequire\s*\(|\bimport\s*\(", code_part):
            bad4.append("%s:%d %s" % (rel(f), i, line.strip()[:70]))
        for m in re.finditer(r"https?://[^\s\"')]+", line):
            if not m.group(0).startswith(("http://www.w3.org/", OWN)):   # the SVG namespace is a name, not a request
                bad4.append("%s:%d external URL %s" % (rel(f), i, m.group(0)[:60]))
        if not is_data and re.search(r"\b(react|vue|angular|bootstrap|tailwind|jquery|lodash|cdn\.)", line, re.I) and not line.strip().startswith(("/*", "*", "//")):
            bad4.append("%s:%d framework name %s" % (rel(f), i, line.strip()[:60]))
for p in PAGES:
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        for m in re.finditer(r"""<(?:script|link|img|source)\b[^>]*\b(?:src|href|srcset)=["'](https?:)?//[^"']+""", line):
            if "canonical" not in m.group(0) and 'rel="alternate"' not in m.group(0) and "og:" not in m.group(0) and OWN not in m.group(0):
                bad4.append("%s:%d external request %s" % (rel(p), i, m.group(0)[:70]))
rows.append((4, "No framework, no fetch(), no npm imports, no external requests in web/ (%d script and style files, %d pages)" % (len(assets), n),
             not bad4, "; ".join(bad4[:3]) if bad4 else "0 matches", "remove the dependency or inline the code"))

# 5 ---------------------------------------------------------------------------------------------------------------
css = (WEB / "css" / "style.css").read_text(encoding="utf-8")
safeguards = [("img max-width:100%", bool(re.search(r"img[^{]*\{[^}]*max-width:\s*100%", css))),
              ("box-sizing border-box", "box-sizing" in css),
              ("overflow-wrap or word-break on long words", bool(re.search(r"overflow-wrap|word-break", css))),
              ("min-width media queries only (mobile first)", "max-width" not in " ".join(re.findall(r"@media[^{]*", css)))]
missing = [name for name, ok in safeguards if not ok]
audit = ROOT / "docs" / "evidence" / "page-audit-seminar5.txt"
a320 = ""
if audit.exists():
    m = re.search(r"Width 320 px: .*", audit.read_text(encoding="utf-8"))
    a320 = m.group(0) if m else ""
rows.append((5, "No horizontal overflow at 320 px: CSS safeguards", not missing,
             ("missing: " + ", ".join(missing)) if missing else "%d of %d safeguards present%s" % (len(safeguards), len(safeguards), ("; browser audit: " + a320) if a320 else "; browser audit report not found: run scripts/run-audit.js"),
             "add the safeguard to web/css/style.css"))
rows.append((5, "No horizontal overflow at 320 px: browser measurement (scrollWidth of every page)", bool(a320) and a320.endswith(" 0 problems"),
             a320 or "docs/evidence/page-audit-seminar5.txt missing", "run scripts/run-audit.js and fix the pages it lists"))

# 6 ---------------------------------------------------------------------------------------------------------------
code, out = run(["scripts/check-site.py"])
lines = [l for l in out.splitlines() if l.strip()]
rows.append((6, "JSON-LD values match the visible text; links, assets, sitemap, contrast (check-site.py)", code == 0,
             (lines[0][:150] + " | " + lines[-1]) if lines else "no output", "read the problems printed by scripts/check-site.py"))

# report ----------------------------------------------------------------------------------------------------------
print("| # | Check | Result | Evidence or file:line | Fix |")
print("|---|---|---|---|---|")
for num, name, ok, ev, fix in rows:
    print("| %d | %s | %s | %s | %s |" % (num, name, "PASS" if ok else "FAIL", ev.replace("|", "/"), "-" if ok else fix))
failed = [r for r in rows if not r[2]]
print("\n%s: %d of %d checks passed" % ("FAIL" if failed else "PASS", len(rows) - len(failed), len(rows)))
sys.exit(1 if failed else 0)
