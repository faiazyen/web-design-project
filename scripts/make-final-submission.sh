#!/bin/sh
# Build the "Final Submission" folder and zip in the mandatory structure of the final brief, and verify the copies.
#   projekt/
#     project-specification.md, documentation.md, data.json, data.xml
#     prototype/            (frozen since Seminar 3)
#     web/                  (the site: index.html, css/, js/, images/ ...)
#     review/received-review.md
# Run from the repo root:  sh scripts/make-final-submission.sh
set -e
DIR="Final Submission"
P="$DIR/projekt"
rm -rf "$DIR" "$DIR.zip"
mkdir -p "$P/review"

for f in project-specification.md documentation.md data.json data.xml; do
  [ -f "$f" ] || { echo "MISSING: $f"; exit 1; }
  cp "$f" "$P/$f"
done
[ -f review/received-review.md ] || { echo "MISSING: review/received-review.md"; exit 1; }
cp review/received-review.md "$P/review/received-review.md"
cp -R prototype "$P/prototype"
cp -R web "$P/web"
find "$DIR" \( -name .DS_Store -o -name .gitkeep \) -delete

for f in project-specification.md documentation.md data.json data.xml review/received-review.md; do
  cmp -s "$f" "$P/$f" && echo "identical: $f" || { echo "DIFFERENT: $f"; exit 1; }
done
diff -rq --exclude=.DS_Store --exclude=.gitkeep web "$P/web" && echo "identical: web/"
diff -rq --exclude=.DS_Store --exclude=.gitkeep prototype "$P/prototype" && echo "identical: prototype/"

# the zip has the folder "projekt" at its top, as the brief shows
(cd "$DIR" && zip -qrX "../$DIR.zip" projekt -x "*.DS_Store")
echo "zip written: $DIR.zip"
