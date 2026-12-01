#!/bin/sh
# Make the favicon and app icons from web/images/logo.svg with headless Chrome (run on our own computer).
# Usage: sh scripts/make-icons.sh
set -e
cd "$(dirname "$0")/.."
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
T="$(mktemp -d)"
shot() {  # name size padding background
  cat > "$T/i.html" <<HTML
<!doctype html><meta charset="utf-8"><style>html,body{margin:0;width:$2px;height:$2px;background:$4}body{display:grid;place-items:center}img{width:calc(100% - $3px * 2);height:calc(100% - $3px * 2)}</style><img src="file://$PWD/web/images/logo.svg" alt="">
HTML
  "$C" --headless=new --disable-gpu --hide-scrollbars --default-background-color=00000000 --window-size=$2,$2 --screenshot="$PWD/web/images/$1" "file://$T/i.html" >/dev/null 2>&1
}
shot favicon-32.png 32 0 transparent
shot icon-192.png 192 12 "#FFF7EC"
shot icon-512.png 512 32 "#FFF7EC"
shot apple-touch-icon.png 180 20 "#FFF7EC"
rm -rf "$T"
ls -la web/images/*.png
