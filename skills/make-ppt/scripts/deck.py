"""make-ppt 교안 엔진: 손글씨 제목 · 점 무늬 종이 · 장별 색 디자인의 1280×720 HTML 교안을 만들고,
PPT 변환(make.sh)용 deck_spec.json을 함께 쓴다.

쓰는 법 (교안 스크립트에서):
    import sys; sys.path.insert(0, "<스킬>/scripts"); import deck as D
    D.init("교안 제목", figs_dir)          # figs_dir: 도식 jpg(figkit.py가 찍은 것)가 있는 폴더
    D.chapter(...); D.fig(...); D.cards(...); D.table(...); D.two(...)
    D.build(out_html)                      # HTML + 작업 폴더에 deck_spec.json
"""
import base64, html, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
TITLE = "교안"
FIGS = Path(".")

C = {  # 장별 색: 기존 교안과 같은 값
    "intro": ("#21667b", "#d7eff3"), "skill": ("#476291", "#e0ebff"), "brain": ("#39725a", "#daefde"),
    "routine": ("#9b562d", "#fbe4ce"), "ext": ("#79548c", "#eee3f5"), "git": ("#3d4a5c", "#e3e8ef"),
}
OUTLINE = ('<svg class="outline" preserveAspectRatio="none" viewBox="0 0 350 130"><path d="M5 5 Q171 1 344 5 L346 124 Q171 129 5 125 Q1 66 5 5 Z" '
           'fill="var(--card,white)" stroke="currentColor" stroke-width="1.9" vector-effect="non-scaling-stroke"/><path d="M12 3 Q173 6 336 2 M347 14 L344 119 M338 127 Q172 124 15 127" '
           'fill="none" stroke="currentColor" stroke-width=".7" vector-effect="non-scaling-stroke"/></svg>')
MARK = ('<svg class="mark" preserveAspectRatio="none" viewBox="0 0 355 14"><path d="M3 9 Q90 2 172 7 T351 6" fill="none" stroke="var(--tint)" stroke-width="9" stroke-linecap="round"/>'
        '<path d="M3 12 Q95 5 174 9 T351 9" stroke="var(--accent)" stroke-width="1.4" fill="none"/></svg>')

slides = []
SPECS = []  # PPT용: 쪽마다 같은 내용을 구조로 남긴다 (build_pptx.js가 읽음)
_img_cache = {}


def img(name):
    if name not in _img_cache:
        _img_cache[name] = "data:image/jpeg;base64," + base64.b64encode((FIGS / f"{name}.jpg").read_bytes()).decode()
    return _img_cache[name]


def size(name):
    """JPEG 가로·세로 (캡처마다 창 크기가 달라서)"""
    b, i = (FIGS / f"{name}.jpg").read_bytes(), 2
    while b[i + 1] not in (0xC0, 0xC1, 0xC2):
        i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")


def esc(t):
    return html.escape(t, quote=False)


def add(key, title, cls, theme, body, part="", spec=None):
    a, t = C[theme]
    slides.append((key, title, cls, a, t, body, part))
    SPECS.append(dict(spec or {}, key=key, title=title, theme=theme, accent=a, tint=t, part=part))


def head(left, mid, right):
    return f'<header class="head"><span class="latin">{left}</span><span class="dash"></span><span>{mid}</span><em>{right}</em></header>'


def chapter(key, theme, small, h1, h2, p, part=""):
    body = (f'<div class="col"><small>{small}</small><h1><span class="tag">{h1}{MARK}</span></h1><h2>{h2}</h2><p>{p}</p></div>')
    add(key, h1, "chapter", theme, body, part, spec=dict(t="chapter", small=small, h1=h1, h2=h2, p=p))


def frame(label, text, extra="", cls=""):
    return f'<div class="frame {cls}"{extra}>{OUTLINE}<strong>{label}</strong><p>{text}</p></div>'



def cards(key, theme, hd, title, desc, items, note=None, cols=3, top=232, part=""):
    arts = "".join(f'<article><b>{b}</b><p>{p}</p></article>' for b, p in items)
    body = (head(*hd) + f'<h1 class="page-title">{title}</h1><p class="desc">{desc}</p>'
            f'<div class="flowgrid" style="top:{top}px;grid-template-columns:repeat({cols},1fr)">{arts}</div>')
    if note:
        body += f'<div class="note">{note}</div>'
    add(key, title, "guide", theme, body, part, spec=dict(t="cards", hd=hd, desc=desc, items=items, note=note, cols=cols, top=top))


def table(key, theme, hd, title, desc, rows, note=None, top=200, part=""):
    tr = "".join("<tr>" + "".join(f"<{'th' if i == 0 else 'td'}>{c}</{'th' if i == 0 else 'td'}>" for c in r) + "</tr>" for i, r in enumerate(rows))
    tr = tr.replace("<tr><td>", "<tr><td>")
    body = head(*hd) + f'<h1 class="page-title">{title}</h1><p class="desc">{desc}</p><table class="tt" style="top:{top}px">{tr}</table>'
    if note:
        body += f'<div class="note">{note}</div>'
    add(key, title, "guide", theme, body, part, spec=dict(t="table", hd=hd, desc=desc, rows=rows, note=note, top=top))


def two(key, theme, hd, title, desc, frames, note, top, part, cls="", style=""):
    body = head(*hd) + f'<h1 class="page-title">{title}</h1>' + (f'<p class="desc">{desc}</p>' if desc else "")
    body += f'<div class="{"twocol" if cls else "big twocol"}" style="top:{top}px">' + "".join(frame(l, t, style if i == 0 else "", cls) for i, (l, t) in enumerate(frames))
    add(key, title, "guide", theme, body + f'</div><div class="note">{note}</div>', part,
        spec=dict(t="two", hd=hd, desc=desc, frames=frames, note=note, top=top, small=cls == "sm"))



def pics(key, theme, hd, title, desc, items, note, part):
    """items: [(라벨, 그림 이름, (x, y, w, h))] 휴대폰 캡처처럼 화면 밖 그림을 그대로 놓는다."""
    body = head(*hd) + f'<h1 class="page-title">{title}</h1><p class="desc">{desc}</p>'
    sp = []
    for lab, name, (x, y, w, h) in items:
        body += (f'<div style="position:absolute;left:{x}px;top:{y - 44}px;font:34px/40px \'Nanum Pen Script\';color:var(--accent)">{lab}</div>'
                 f'<img alt="" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:10px;box-shadow:0 3px 9px #0003" src="{img(name)}">')
        sp.append(dict(label=lab, img=name, box=[x, y, w, h], lab=[x, y - 44, w, 40]))
    add(key, title, "guide", theme, body + f'<div class="note">{note}</div>', part, spec=dict(t="pics", hd=hd, desc=desc, items=sp, note=note))


def init(title, figs_dir):
    """교안마다 처음 한 번. 꼬리말 제목과 도식 폴더를 정하고 쪽 목록을 비운다."""
    global TITLE, FIGS
    TITLE, FIGS = title, Path(figs_dir).resolve()
    slides.clear(); SPECS.clear(); _img_cache.clear()


def fig(key, theme, hd, title, desc, name, note, part="", top=200):
    """제목 + 한 줄 설명 + 쪽 너비 도식(1136×392 jpg) + 말할 한 줄. 내용 쪽의 기본형."""
    pics(key, theme, hd, title, desc, [("", name, (72, top, 1136, 392))], note, part)


EXTRA_CSS = """
.line b.dot{width:12px;height:12px;margin:9px 9px 0;background:var(--accent);flex:none}
.notes .line{font-size:21px}
.tipbox{position:absolute;right:58px;bottom:62px;background:var(--tint);padding:13px 16px;border-radius:8px;font-size:19px;line-height:1.42;word-break:keep-all;letter-spacing:-.03em}
.hl{border-color:#ffb648;box-shadow:0 0 0 2px #0007,0 0 0 9999px #0000}
.hl i{width:34px;height:34px;font:800 20px/30px Arial;border:2px solid #fff;box-shadow:0 0 0 2px #221b16,0 2px 6px #0008;top:50%;margin-top:-17px}
.hl.l i{left:-44px}
.hl.r i{left:auto;right:-44px}
.hl.in i{left:3px;top:3px;margin-top:0}
.hl.t i{left:0;top:-40px;margin-top:0}
table.tt{position:absolute;left:72px;right:72px;width:1136px;border-collapse:collapse;font-size:21px;line-height:1.35;word-break:keep-all;letter-spacing:-.03em;background:#fffefa}
table.tt th{background:var(--tint);color:var(--accent);text-align:left;font-weight:700}
table.tt th,table.tt td{border:1.5px solid #9aa8a3;padding:8px 14px}
table.tt tr td:first-child{font-weight:700;color:var(--accent)}
.frame.sm p{font-size:20px!important;line-height:1.55!important}
code{font-size:.9em;background:#0001;padding:0 4px;border-radius:4px}
.dashgrid strong{font-size:40px}
"""

SCRIPT = """<script>
(() => {
 const get = id => document.getElementById(id);
 const stage = get('stage'), pages = get('pages'), memo = get('memo'), saved = get('saved');
 const slides = Array.from(document.querySelectorAll('section[data-key]'));
 const notes = new Map(), key = s => 'deck-review:' + document.title + ':' + s.dataset.key;
 let index = 0, offline = false;
 slides.forEach((s,i) => {
   stage.append(s);
   pages.add(new Option(`${i+1} / ${slides.length}　${s.dataset.title}`, i));
   try { notes.set(s, localStorage.getItem(key(s)) || ''); } catch { offline = true; }
 });
 new ResizeObserver(() => stage.style.setProperty('--fit', Math.min(stage.clientWidth/1280, stage.clientHeight/720))).observe(stage);
 function status() {
   saved.textContent = offline ? '저장 불가 · 닫기 전 복사하세요' : memo.value ? '이 브라우저에 저장됨' : '이 브라우저에 자동 저장';
   saved.classList.toggle('warn', offline);
   const count = Array.from(notes.values()).filter(n => n.trim()).length;
   get('collect').disabled = count === 0;
   get('collect').textContent = '의견 모아 복사' + (count ? ' (' + count + ')' : '');
 }
 function show(n) {
   slides[index].classList.remove('current');
   index = Number.isInteger(n) ? Math.max(0, Math.min(slides.length-1, n)) : 0;
   const slide = slides[index];
   slide.classList.add('current');
   pages.selectedIndex = index;
   get('prev').disabled = index === 0;
   get('next').disabled = index === slides.length-1;
   document.querySelector('#feedback label').textContent = (index+1) + '쪽 의견';
   memo.value = notes.get(slide) || '';
   status();
   history.replaceState(null, '', '#' + (index+1));
 }
 document.querySelectorAll('[data-jump]').forEach(b => b.onclick = () => show(slides.findIndex(s => s.dataset.key === b.dataset.jump)));
 const fromHash = () => show(Number(location.hash.slice(1)) - 1);
 window.addEventListener('hashchange', fromHash);
 fromHash();
 pages.onchange = () => show(pages.selectedIndex);
 get('prev').onclick = () => show(index-1);
 get('next').onclick = () => show(index+1);
 document.addEventListener('keydown', e => {
   if (e.target.matches('textarea,select,input') || get('manual').open || e.metaKey || e.ctrlKey || e.altKey || e.isComposing) return;
   if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); show(index + (e.key === 'ArrowLeft' ? -1 : 1)); }
 });
 memo.oninput = () => {
   const slide = slides[index];
   notes.set(slide, memo.value);
   try { memo.value ? localStorage.setItem(key(slide), memo.value) : localStorage.removeItem(key(slide)); } catch { offline = true; }
   status();
 };
 get('collect').onclick = async () => {
   const text = slides.map((s,i) => { const n = notes.get(s)?.trim(); return n ? `${i+1}쪽 · ${s.dataset.title}\\n${n}` : ''; }).filter(Boolean).join('\\n\\n');
   try { await navigator.clipboard.writeText(text); saved.textContent = '복사 완료 · 채팅에 붙여 넣으세요'; }
   catch { get('summary').value = text; get('manual').showModal(); get('summary').select(); }
 };
})();
</script>"""


def build(out, title=None, chosen=None):
    """HTML 한 파일(그림 포함)과, 작업 폴더(figs의 부모)에 PPT용 deck_spec.json을 쓴다."""
    title, chosen, out = title or TITLE, chosen or slides, Path(out)
    secs, n = [], len(chosen)
    for i, (key, _t, cls, a, t, body, part) in enumerate(chosen, 1):
        secs.append(f'<section data-key="{key}" data-title="{html.escape(_t)}" class="{cls}" style="--accent:{a};--tint:{t}">{body}'
                    f'<footer><span>{TITLE}　 /　 {part}</span><b>{i:02d} / {n}</b></footer></section>')
    controls = (ASSETS / "controls.html").read_text().replace("나만의 학습 Agent 만들기", title)
    doc = (f'<!doctype html><html lang="ko"><head><meta name="viewport" content="width=device-width,initial-scale=1"><meta charset="utf-8"><title>{title}</title>'
           f'<style>{(ASSETS / "base.css").read_text()}{EXTRA_CSS}</style></head><body>\n' + "\n".join(secs)
           + f'\n<style>{(ASSETS / "controls.css").read_text()}</style>\n{controls}{SCRIPT}\n</body></html>')
    out.write_text(doc, encoding="utf-8")
    keys = [s[0] for s in chosen]
    assert len(set(keys)) == len(keys), "쪽 key가 겹칩니다"
    spec = [sp for sp in SPECS if sp["key"] in set(keys)]
    (FIGS.parent / "deck_spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out, n, "slides", round(len(doc) / 1e6, 1), "MB")
    return doc
