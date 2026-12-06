#!/bin/bash
# Renders data/megas/thumbs/<id>.webp from mega.html?thumb with headless Chromium (served on :8765).
cd "$(dirname "$0")/.."
mkdir -p data/megas/thumbs
(curl -s -o /dev/null localhost:8765 && S=) || { python3 -m http.server 8765 >/dev/null 2>&1 & S=$!; sleep 1; }
for id in $(python3 -c "import json;print(' '.join(m['id'] for m in json.load(open('data/megas/index.json'))))"); do
  timeout 120 chromium --headless=new --user-data-dir=/tmp/claude-1000/chr --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --hide-scrollbars \
    --window-size=640,420 --virtual-time-budget=25000 --screenshot=/tmp/thumb_$id.png "http://localhost:8765/mega.html?id=$id&thumb" >/dev/null 2>&1
  python3 -c "from PIL import Image; Image.open('/tmp/thumb_$id.png').convert('RGB').save('data/megas/thumbs/$id.webp', quality=82)"
  echo "$id"
done
[ -n "$S" ] && kill $S
