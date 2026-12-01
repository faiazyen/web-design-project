#!/bin/sh
# Lighthouse (performance, accessibility, best practices, SEO) on 12 key pages, phone and desktop preset.
# Needs Node and Google Chrome. Lighthouse is fetched by npx for this run only; it is not part of the site.
# Appends a Markdown section to the output file, so a local and a live run can share one evidence file.
#
# Usage:  sh scripts/run-lighthouse.sh http://127.0.0.1:8765/web/ docs/evidence/lighthouse-seminar5.md
#         sh scripts/run-lighthouse.sh https://faiazyen.github.io/web-design-project/web/ docs/evidence/lighthouse-seminar5.md
set -e
BASE="${1:?base address of the site, ending in /web/}"
OUT="${2:?output file}"
BASE="${BASE%/}/"
TMP="$(mktemp -d)"
export CHROME_PATH="${CHROME_PATH:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[ -s "$OUT" ] || printf '# Lighthouse, Seminar 5 build\n\nScores are 0 to 100. Largest paint is when the biggest element appears, layout shift (CLS) measures jumping content, blocking time (TBT) measures how long the page was stuck.\n\n' > "$OUT"
printf '## %s\n\nRun on %s in headless Chrome. Phone is the default mobile preset (simulated slow 4G, 4 times slower processor). Desktop is the desktop preset.\n\n| Page | Device | Performance | Accessibility | Best practices | SEO | Largest paint | Layout shift | Blocking time |\n|---|---|---|---|---|---|---|---|---|\n' "$BASE" "$(date +%Y-%m-%d)" >> "$OUT"
for pg in "index.html" "programme.html" "performers.html" "venues.html" "roots.html" "practical.html" "tickets.html" "login.html" "my-programme.html" "search.html?q=guitar" "sessions/club-night-dj-tarek-noor-fri.html" "performers/marisol-and-tavo.html"; do
  n=$(echo "$pg" | tr '/.?=' '____')
  for dev in mobile desktop; do
    PRESET=""; [ "$dev" = desktop ] && PRESET="--preset=desktop"
    npx --yes lighthouse "$BASE$pg" $PRESET --only-categories=performance,accessibility,best-practices,seo \
      --chrome-flags="--headless=new --no-sandbox" --output=json --output-path="$TMP/$n-$dev.json" --quiet >/dev/null 2>&1 || true
    python3 - "$pg" "$dev" "$TMP/$n-$dev.json" >> "$OUT" <<'PY'
import json, sys
pg, dev, path = sys.argv[1:4]
name = {"mobile": "Phone", "desktop": "Desktop"}[dev]
try:
    d = json.load(open(path)); c = d["categories"]; a = d["audits"]
    s = lambda k: str(round(c[k]["score"] * 100))
    print("| `%s` | %s | %s | %s | %s | %s | %s | %s | %s |" % (pg, name, s("performance"), s("accessibility"), s("best-practices"), s("seo"),
          a["largest-contentful-paint"]["displayValue"], a["cumulative-layout-shift"]["displayValue"], a["total-blocking-time"]["displayValue"]))
except Exception as e:
    print("| `%s` | %s | run failed: %s | | | | | | |" % (pg, name, e))
PY
  done
done
printf '\n' >> "$OUT"
rm -rf "$TMP"
echo "written: $OUT"
