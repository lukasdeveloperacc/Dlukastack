"""make-ppt 도식 키트: 도식을 HTML로 그리고 Chrome으로 찍어 figs/<이름>.jpg(2배 해상도)로 저장한다.

쓰는 법 (도식 스크립트에서):
    import sys; sys.path.insert(0, "<스킬>/scripts"); from figkit import *
    F = {}
    F["cf-app"] = page('<div class="row" ...>...</div>')     # 기본 1136×392 (교안 쪽 너비)
    render_all(F, "<작업 폴더>/figs", only=sys.argv[1:])

색 클래스(교안 장 색과 같음): .fe 청록 · .be 파랑 · .in 초록 · .ai 보라 · .hi 주황(강조/사람) · .gr 회색
  .chip(알약 라벨) .tint(연한 배경) .acc(진한 글자)  →  예: <span class="chip ai">AI</span>
상자: .box(손그림 느낌 테두리+그림자)  배치: .row .col .c(가운데)  글자: .ttl .cap .pen(손글씨) .emo .big .mono .arrow
"""
import os, shutil, subprocess, tempfile
from pathlib import Path

W, H = 1136, 392  # deck.fig()가 놓는 크기. 다른 크기로 그리면 fig()에서 비율이 깨진다.
CHROME = next((c for c in [os.environ.get("CHROME", ""), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                           shutil.which("google-chrome") or "", shutil.which("chromium") or ""] if c and Path(c).exists()), None)

CSS = """
*{box-sizing:border-box}body{margin:0;width:%dpx;height:%dpx;overflow:hidden;font-family:"Nanum Gothic",sans-serif;color:#272a2e;
background:#fffefa radial-gradient(#d7ddd9 .7px,transparent .8px);background-size:19px 19px;letter-spacing:-.02em;word-break:keep-all}
.pen{font-family:"Nanum Pen Script";font-weight:400}
.box{background:#fffefa;border:2px solid #313638;border-radius:7px 15px 6px 12px;box-shadow:3px 3px 0 #3334}
.row{display:flex;gap:18px}.col{display:flex;flex-direction:column}.c{align-items:center;justify-content:center;text-align:center}
.chip{display:inline-block;border-radius:999px;padding:3px 11px;font-size:15px;font-weight:700;white-space:nowrap}
.fe{--a:#21667b;--t:#d7eff3}.be{--a:#476291;--t:#e0ebff}.in{--a:#39725a;--t:#daefde}.ai{--a:#79548c;--t:#eee3f5}.hi{--a:#9b562d;--t:#fbe4ce}.gr{--a:#59605e;--t:#eceeed}
.chip{background:var(--t);color:var(--a);border:1.5px solid var(--a)}
.tint{background:var(--t)}.acc{color:var(--a)}
.emo{font-size:44px;line-height:1}.big{font-size:64px;line-height:1}
.cap{font-size:17px;color:#3d4543;line-height:1.4}
.ttl{font-weight:800;font-size:19px}
.arrow{font-size:30px;color:#59605e;font-family:"Chalkboard SE"}
.mono{font-family:Menlo,monospace;font-size:15px}
.phone{width:150px;border:3px solid #2b2f31;border-radius:22px;background:#fff;padding:14px 10px;box-shadow:3px 3px 0 #3334}
.bar{height:26px;border-radius:5px}
"""


def page(body, h=H):
    return f"<!doctype html><meta charset=utf-8><style>{CSS % (W, h)}</style><body>{body}</body>"


def ticket(cls, tag, title):
    return f'<div class="chip {cls}" style="font-size:16px">{tag}</div><div class="ttl" style="margin-top:8px">{title}</div>'


def panel(cls, tag, title, art, cap, w=360):
    """세 칸 나란히 놓는 업무 카드: [태그] 제목 / 가운데 그림 / 아래 한 줄. 세 개면 w=360."""
    return (f'<div class="box col {cls}" style="width:{w}px;padding:16px 18px;gap:10px">{ticket(cls, tag, title)}'
            f'<div class="col c" style="flex:1;gap:8px">{art}</div><div class="cap">{cap}</div></div>')


def bar(label, pct, color, text=""):
    """가로 막대 한 줄 (전/후 비교용)."""
    return (f'<div class="cap">{label}</div><div class="bar" style="width:{pct}%;background:{color};font-weight:800;'
            f'padding-left:8px;line-height:26px;white-space:nowrap">{text}</div>')


def render(html_text, out_jpg, h=H):
    assert CHROME, "Chrome을 찾지 못했습니다. CHROME 환경 변수로 경로를 주세요."
    out_jpg = Path(out_jpg); out_jpg.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        src, png = Path(td) / "f.html", Path(td) / "f.png"
        src.write_text(html_text, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size={W},{h}",
                        f"--user-data-dir={td}/prof", f"--screenshot={png}", f"file://{src}"], capture_output=True, timeout=90)
        assert png.exists(), f"도식 캡처 실패: {out_jpg.name}"
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "92", str(png), "--out", str(out_jpg)], capture_output=True, check=True)


def render_all(F, figs_dir, only=()):
    for name in (only or F):
        render(F[name], Path(figs_dir) / f"{name}.jpg"); print(name)
