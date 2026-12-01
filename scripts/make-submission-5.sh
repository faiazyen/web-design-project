#!/bin/sh
# Build the "Seminar 5 Submission" folder and zip from the files in the repo, and verify the copies.
# Contents: web/ (the review-ready site), project-specification.md, progress-04.md, presentation.pptx,
# and the evidence files that progress-04.md refers to (docs/evidence/).
# Run from the repo root:  sh scripts/make-submission-5.sh
set -e
DIR="Seminar 5 Submission"
rm -rf "$DIR" "$DIR.zip"
mkdir -p "$DIR/docs/evidence"

cp -R web "$DIR/web"
find "$DIR/web" -name .DS_Store -delete
cp project-specification.md "$DIR/project-specification.md"
cp progress-04.md "$DIR/progress-04.md"
cp presentation-seminar5.pptx "$DIR/presentation.pptx"

# Evidence that progress-04.md names. A missing file stops the script, so the document never points at nothing.
EVIDENCE="spec-conformance.md axe-results.json e2e-http.json e2e-file.json lighthouse-seminar5.md w3c-seminar5.txt page-audit-seminar5.txt"
for f in $EVIDENCE; do
  [ -f "docs/evidence/$f" ] || { echo "MISSING evidence file: docs/evidence/$f"; exit 1; }
  cp "docs/evidence/$f" "$DIR/docs/evidence/$f"
done
cp -R docs/evidence/cross-browser "$DIR/docs/evidence/cross-browser"
find "$DIR" -name .DS_Store -delete

for f in project-specification.md progress-04.md; do
  cmp -s "$f" "$DIR/$f" && echo "identical: $f" || { echo "DIFFERENT: $f"; exit 1; }
done
cmp -s presentation-seminar5.pptx "$DIR/presentation.pptx" && echo "identical: presentation.pptx" || { echo "DIFFERENT: presentation.pptx"; exit 1; }
diff -rq --exclude=.DS_Store web "$DIR/web" && echo "identical: web/"
diff -rq --exclude=.DS_Store docs/evidence/cross-browser "$DIR/docs/evidence/cross-browser" && echo "identical: docs/evidence/cross-browser/"
zip -qrX "$DIR.zip" "$DIR" -x "*.DS_Store"
echo "zip written: $DIR.zip"
