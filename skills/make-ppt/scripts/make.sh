#!/bin/bash
# make-ppt 파이프라인: HTML 교안 → (Chrome으로 위치 측정) → 고칠 수 있는 PPT → 검사용 렌더 시트
# 사용: make.sh <교안.html> <작업 폴더(deck_spec.json, figs/)> "<제목>" [--no-check]
#   PPT는 HTML 옆에 같은 이름(.pptx)으로. 검사 시트는 <작업 폴더>/check/: html-N.jpg, ppt-N.jpg(4쪽씩), figs-N.jpg(도식 6장씩)
set -euo pipefail
HTML="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; WORK="$(cd "$2" && pwd)"; TITLE="$3"; CHECK="${4:-}"
DIR="$(cd "$(dirname "$0")" && pwd)"; PPTX="${HTML%.html}.pptx"
CH="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
NM="${MAKE_PPT_NODE:-$HOME/.cache/make-ppt}"; TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

# 1) node 패키지(처음 한 번만 설치)
if [ ! -d "$NM/node_modules/pptxgenjs" ] || [ ! -d "$NM/node_modules/sharp" ]; then
  mkdir -p "$NM" && npm install --prefix "$NM" --silent pptxgenjs sharp >/dev/null
fi

# 2) HTML에서 쪽마다 글자 위치·크기 재기 (PPT가 같은 배치가 되도록)
python3 - "$HTML" "$DIR/measure.js" "$TMP/m.html" <<'PY'
import sys; from pathlib import Path
d, m, o = Path(sys.argv[1]).read_text(), Path(sys.argv[2]).read_text().strip(), Path(sys.argv[3])
o.write_text(d.replace("</body>", f"<script>window.addEventListener('load',()=>document.fonts.ready.then(()=>setTimeout(()=>{{const p=document.createElement('pre');p.id='MEAS';p.textContent={m};document.body.append(p)}},500)))</script></body>"))
PY
"$CH" --headless=new --disable-gpu --window-size=1600,1000 --user-data-dir="$TMP/prof" --virtual-time-budget=15000 --dump-dom "file://$TMP/m.html" 2>/dev/null > "$TMP/dom.html"
python3 - "$TMP/dom.html" "$WORK/measure.json" <<'PY'
import re, html, json, sys
d = open(sys.argv[1]).read(); m = re.search(r'<pre id="MEAS">(.*?)</pre>', d, re.S)
assert m, "측정 실패: HTML이 열리지 않았거나 글꼴 로딩이 끝나지 않았습니다"
json.dump(json.loads(html.unescape(m.group(1))), open(sys.argv[2], "w"), ensure_ascii=False); print(len(json.loads(html.unescape(m.group(1)))), "measured")
PY

# 3) PPT
NODE_PATH="$NM/node_modules" node "$DIR/build_pptx.js" "$WORK/deck_spec.json" "$WORK/measure.json" "$PPTX" "$WORK/figs" "$TITLE"
(zip -dq "$PPTX" '*/' 2>/dev/null || true)  # 폴더 항목이 있으면 PowerPoint가 복구를 묻는다

[ "$CHECK" = "--no-check" ] && exit 0

# 4) 검사용 시트: HTML(인쇄 PDF)과 PPT(LibreOffice)를 같은 크기로 4쪽씩, 도식은 6장씩 모은다
C="$WORK/check"; rm -rf "$C"; mkdir -p "$C/h" "$C/p"
if ! command -v pdftoppm >/dev/null; then echo "pdftoppm이 없어 검사 시트를 건너뜀 (brew install poppler)"; exit 0; fi
"$CH" --headless=new --disable-gpu --no-pdf-header-footer --user-data-dir="$TMP/prof2" --virtual-time-budget=8000 --print-to-pdf="$C/h/deck.pdf" "file://$HTML" 2>/dev/null
pdftoppm -png -r 60 "$C/h/deck.pdf" "$C/h/s"
if command -v soffice >/dev/null; then
  cp "$PPTX" "$C/p/deck.pptx" && (cd "$C/p" && soffice --headless --convert-to pdf deck.pptx >/dev/null 2>&1 && pdftoppm -png -r 60 deck.pdf s)
else echo "soffice가 없어 PPT 렌더는 건너뜀 (brew install --cask libreoffice)"; fi
python3 - "$C" "$WORK/figs" <<'PY2'
import sys, glob, os
C, F = sys.argv[1], sys.argv[2]
def sheet(name, files, per, cw, ch):
    for k in range(0, len(files), per):
        cells = "".join(f'<figure><img src="file://{f}"><figcaption>{os.path.basename(f)}</figcaption></figure>' for f in files[k:k + per])
        open(f"{C}/{name}-{k // per}.html", "w").write(
            f'<style>body{{margin:0;display:grid;grid-template-columns:{cw}px {cw}px;background:#fff}}figure{{margin:0;position:relative}}'
            f'img{{width:{cw}px;height:{ch}px;object-fit:contain;outline:1px solid #bbb;display:block}}'
            f'figcaption{{position:absolute;right:4px;bottom:2px;font:11px sans-serif;background:#fffc;padding:0 3px}}</style>{cells}')
sheet("html", sorted(glob.glob(f"{C}/h/s-*.png")), 4, 800, 450)
sheet("ppt", sorted(glob.glob(f"{C}/p/s-*.png")), 4, 800, 450)
sheet("figs", sorted(glob.glob(f"{F}/*.jpg")), 6, 800, 276)
PY2
for f in "$C"/*.html; do
  case "$f" in */figs-*) WS=1600,828 ;; *) WS=1600,900 ;; esac
  "$CH" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=$WS --user-data-dir="$TMP/prof3" --screenshot="${f%.html}.png" "file://$f" >/dev/null 2>&1
  sips -s format jpeg "${f%.html}.png" --out "${f%.html}.jpg" >/dev/null && rm "${f%.html}.png" "$f"
done
ls "$C"/*.jpg
