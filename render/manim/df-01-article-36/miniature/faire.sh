#!/bin/bash
# Miniature de l'article 36 : rend le fond (fond.py), puis photographie la principale (m.html) et la variante de test au titre seul (m_b.html).
# Usage : ./faire.sh <dossier de sortie>      (manim et playwright doivent être installés)
set -e
cd "$(dirname "$0")"; S="${1:-/tmp/mini36}"; mkdir -p "$S"
rm -rf "$S/media"; manim render -s -r 1920,1080 --media_dir "$S/media" fond.py Fond > "$S/fond.log" 2>&1
if grep -q "DEBORDE" "$S/fond.log"; then grep "DEBORDE" "$S/fond.log"; exit 1; fi
cp "$(find "$S/media" -name '*.png' | head -1)" fond.png
for v in m m_b; do
  node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+process.argv[1]);await p.waitForTimeout(500);await p.screenshot({path:process.argv[2]});await b.close()})()" "$PWD/$v.html" "$S/$v.png"
done
