#!/bin/sh
# Make web/images/social-card.png (1200 x 630, the picture shown when a link is shared) from the day hero photo,
# with the title set in the site's own font. Needs web/images/photos/hero-day-1920.webp (or -1280). Run on our own computer.
# Usage: sh scripts/make-social-card.sh
set -e
cd "$(dirname "$0")/.."
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
IMG=""
for f in web/images/photos/hero-day-1920.webp web/images/photos/hero-day-1280.webp; do [ -f "$f" ] && IMG="$PWD/$f" && break; done
if [ -z "$IMG" ]; then echo "No hero photo yet: keeping the existing social card."; exit 0; fi
T="$(mktemp -d)"
cat > "$T/card.html" <<HTML
<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:"Fraunces";src:url("file://$PWD/web/fonts/fraunces-display-latin.woff2") format("woff2");font-weight:500 900;font-style:normal}
@font-face{font-family:"Fraunces";src:url("file://$PWD/web/fonts/fraunces-display-italic-latin.woff2") format("woff2");font-weight:500 800;font-style:italic}
html,body{margin:0;width:1200px;height:630px;overflow:hidden;background:#0D1B2A;color:#FFF7EC;font-family:Fraunces,Georgia,serif}
.bg{position:absolute;inset:0;background:url("file://$IMG") center/cover}
.sc{position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,16,28,.92) 0%,rgba(8,16,28,.7) 45%,rgba(8,16,28,.1) 85%)}
.t{position:absolute;left:72px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;width:640px}
.e{font:700 22px/1 Georgia,serif;letter-spacing:.14em;text-transform:uppercase;color:#FFD9A0;margin:0 0 22px}
h1{font-weight:800;font-size:96px;line-height:1;margin:0 0 22px;letter-spacing:-.01em}
p{margin:0;font-size:34px;line-height:1.3}
em{color:#FFD9A0}
.d{margin-top:26px;font-weight:700;font-size:30px}
</style><div class="bg"></div><div class="sc"></div><div class="t"><p class="e">1st edition · Primera Ola</p><h1>Atardecer Bachata Festival</h1><p>Sea by day, <em>club by night</em></p><p class="d">Valencia · 25–27 June 2027</p></div>
HTML
"$C" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=3000 --window-size=1200,630 --screenshot="$PWD/web/images/social-card.png" "file://$T/card.html" >/dev/null 2>&1
rm -rf "$T"
ls -la web/images/social-card.png
