// 교안 PPT 생성기: HTML 교안과 같은 배치로, 글자·표를 PowerPoint에서 바로 고칠 수 있게 만든다.
// 실행은 make.sh가 한다: node build_pptx.js <deck_spec.json> <measure.json> <out.pptx> <figs 폴더> <제목>
//  - deck_spec.json(deck.py가 씀): 쪽마다 내용
//  - measure.json(HTML에서 잰 위치·글자 크기, px 단위 1280×720)
const fs = require("fs"), path = require("path"), os = require("os");
const pptxgen = require("pptxgenjs"), sharp = require("sharp");

const [SPEC, MEAS, OUT, FIGS, TITLE] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(SPEC, "utf8"));
const meas = Object.fromEntries(JSON.parse(fs.readFileSync(MEAS, "utf8")).map(m => [m.key, m]));
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), "deckppt-"));

const I = px => px / 96, PT = px => Math.round(px * 0.75 * 10) / 10;  // 1280×720px = 13.333×7.5in
const hex = c => c.replace("#", "").toUpperCase();
const PEN = "Nanum Pen Script", GOTHIC = "Nanum Gothic", LATIN = "Chalkboard SE";
const INK = "1F2A28", GRAY = "4A5351", BG = "FDFBF5", HL = "FFB648";

// HTML 조각 → pptxgenjs 글자 조각 (<b>, <br>만 살리고 나머지 태그는 지움)
function runs(html, base) {
  const out = [];
  const parts = String(html).replace(/<br\s*\/?>/g, "\n").split(/(<\/?b[^>]*>)/);
  let bold = false;
  for (const p of parts) {
    if (/^<b/.test(p)) { bold = true; continue; }
    if (p === "</b>") { bold = false; continue; }
    const t = p.replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&").replace(/&quot;/g, '"');
    t.split("\n").forEach((seg, i, arr) => {
      if (seg) out.push({ text: seg, options: { ...base, bold: bold || base.bold } });
      if (i < arr.length - 1) out.push({ text: "", options: { ...base, breakLine: true } });
    });
  }
  return out.length ? out : [{ text: "", options: base }];
}
const plain = h => runs(h, {}).map(r => r.text).join("");

function text(slide, html, r, o = {}) {
  const base = { fontFace: o.face || GOTHIC, fontSize: PT(o.fs || 22), color: o.color || INK, bold: !!o.bold };
  // HTML은 글자 사이를 -0.03em 좁힌다. 한 줄로 잰 글자는 줄바꿈하지 않는다(글꼴 폭 차이로 끊기지 않게).
  const fsz = o.fs || 22, oneLine = r[3] < fsz * 1.75 && !String(html).includes("<br");
  base.charSpacing = o.face === GOTHIC || !o.face ? -0.03 * fsz * 0.75 : 0;
  slide.addText(runs(html, base), {
    x: I(r[0]), y: I(r[1]), w: I(r[2] + (o.padW ?? 14)), h: I(r[3] + (o.padH ?? 4)), margin: o.margin ?? 0, wrap: !oneLine,
    valign: o.valign || "top", align: o.align || "left", fit: "none", isTextBox: true, lineSpacingMultiple: o.ls || 1.12,
    fill: o.fill ? { color: o.fill } : undefined, objectName: o.name,
  });
}

function head(slide, sp, m) {
  if (!sp.hd || !m.head) return;
  const parts = m.head.parts;
  text(slide, sp.hd[0], parts[0].rect, { face: /[가-힣]/.test(sp.hd[0]) ? GOTHIC : LATIN, fs: parts[0].fs, color: sp.accent, bold: true, name: "head-left" });
  const d = parts[1].rect;
  slide.addShape("line", { x: I(d[0]), y: I(d[1] + 2), w: I(d[2]), h: 0, line: { color: hex(sp.accent), width: 1.5 } });
  text(slide, sp.hd[1], parts[2].rect, { fs: parts[2].fs, color: sp.accent, bold: true, name: "head-mid" });
  const e = parts[3].rect;
  text(slide, sp.hd[2], [e[0] - 200, e[1], e[2] + 200, e[3]], { fs: parts[3].fs, color: sp.accent, bold: true, align: "right", padW: 0, name: "head-right" });
}

function footer(slide, sp, m, i, n) {
  const f = m.footer || [72, 675.5, 1136, 22.5];
  slide.addShape("line", { x: I(f[0]), y: I(f[1] - 8), w: I(f[2]), h: 0, line: { color: "C9CFCB", width: 0.75 } });
  text(slide, `${TITLE}　 /　 ${sp.part}`, [f[0], f[1], 800, f[3]], { fs: 15, color: GRAY, name: "footer" });
  text(slide, `${String(i).padStart(2, "0")} / ${n}`, [f[0] + f[2] - 200, f[1], 200, f[3]], { face: LATIN, fs: 15, color: INK, bold: true, align: "right", padW: 0, name: "page" });
}

function badge(slide, x, y, n, size = 34) {
  slide.addText(String(n), { x: I(x), y: I(y), w: I(size), h: I(size), shape: "ellipse", fill: { color: HL }, line: { color: "FFFFFF", width: 1.5 },
    fontFace: "Arial", fontSize: PT(size * 0.58), bold: true, color: "221B16", align: "center", valign: "middle", margin: 0, objectName: `badge-${n}` });
}

function box(slide, r, o) {
  slide.addShape(o.round ? "roundRect" : "rect", { x: I(r[0]), y: I(r[1]), w: I(r[2]), h: I(r[3]), rectRadius: o.round ? 0.08 : undefined,
    fill: o.fill ? { color: o.fill } : { type: "none" }, line: o.line ? { color: o.line, width: o.lw || 1.5 } : { type: "none" },
    shadow: o.shadow ? { type: "outer", angle: 90, blur: 4, offset: 2, color: "000000", opacity: 0.18 } : undefined, objectName: o.name });
}

async function shotPart(slide, sp, m) {
  for (const [i, p] of sp.panels.entries()) {
    const [x, y, w, h] = p.crop.map(Math.round), f = path.join(TMP, `${sp.key}-${i}.jpg`);
    await sharp(path.join(FIGS, sp.img + ".jpg")).extract({ left: x, top: y, width: Math.min(w, 1280 - x), height: Math.min(h, 800 - y) }).jpeg({ quality: 90 }).toFile(f);
    const [bx, by, bw, bh] = p.box;
    slide.addImage({ path: f, x: I(bx), y: I(by), w: I(bw), h: I(bh), rounding: false, objectName: `screen-${i}` });
  }
  for (const k of sp.marks) {
    box(slide, [k.x, k.y, k.w, k.h], { line: HL, lw: 2.5, name: `mark-${k.n}` });
    const cy = k.y + k.h / 2 - 17;
    const [bx, by] = { l: [k.x - 44, cy], r: [k.x + k.w + 10, cy], t: [k.x, k.y - 40], in: [k.x + 3, k.y + 3] }[k.pos];
    badge(slide, bx, by, k.n);
  }
  sp.lines.forEach(([n, t], i) => {
    const L = m.lines[i];
    if (!L) return;
    if (n === "") slide.addShape("ellipse", { x: I(L.b[0] + 9), y: I(L.b[1] + 9), w: I(12), h: I(12), fill: { color: hex(sp.accent) }, line: { type: "none" } });
    else badge(slide, L.b[0], L.b[1], n, 30);
    text(slide, t, L.span, { fs: L.fs, ls: 1.3, name: `line-${i + 1}` });
  });
}

async function make(chosen, file, title) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.title = title;
  const n = chosen.length;
  for (const [idx, sp] of chosen.entries()) {
    const m = meas[sp.key], slide = pres.addSlide();
    slide.background = { color: BG };
    const tint = hex(sp.tint), acc = hex(sp.accent);
    head(slide, sp, m);
    if (m.title) text(slide, sp.title, m.title.rect, { face: PEN, fs: m.title.fs, name: "title" });
    if (m.desc && sp.desc) text(slide, sp.desc, m.desc.rect, { fs: m.desc.fs, name: "desc" });

    if (sp.t === "chapter") {
      const c = m.chap;
      text(slide, sp.small, c.small, { face: LATIN, fs: c.fss[0], color: sp.accent, name: "chapter-small" });
      slide.addShape("rect", { x: I(c.tag[0]), y: I(c.tag[1] + c.tag[3] - 26), w: I(c.tag[2]), h: I(14), fill: { color: tint }, line: { type: "none" } });
      text(slide, sp.h1, c.h1, { face: PEN, fs: c.fss[1], name: "chapter-title" });
      text(slide, sp.h2, c.h2, { fs: c.fss[2], bold: true, name: "chapter-sub" });
      text(slide, sp.p, c.p, { fs: c.fss[3], color: GRAY, ls: 1.4, name: "chapter-text" });
    } else if (sp.t === "hook") {
      const h = m.hook;
      text(slide, TITLE, h.head, { fs: h.hfs, color: sp.accent, bold: true });
      box(slide, h.box, { line: acc, lw: 2, fill: "FFFFFF", name: "hook-frame" });
      slide.addShape("rect", { x: I(h.tag[0]), y: I(h.tag[1] + h.tag[3] - 30), w: I(h.tag[2]), h: I(16), fill: { color: tint }, line: { type: "none" } });
      text(slide, sp.lines.join("<br>"), h.h1, { face: PEN, fs: h.fs, ls: 1.25, name: "hook-text" });
    } else if (sp.t === "shot") {
      await shotPart(slide, sp, m);
    } else if (sp.t === "cards") {
      sp.items.forEach(([b, p], i) => {
        const a = m.arts[i];
        box(slide, a.rect, { line: INK, lw: 1.5, fill: i % 3 === 1 ? tint : "FFFFFF", shadow: true, name: `card-${i + 1}` });
        text(slide, b, a.b, { fs: a.bfs, bold: true, color: sp.accent, name: `card-${i + 1}-title` });
        text(slide, p, a.p, { fs: a.pfs, ls: 1.35, name: `card-${i + 1}-text` });
      });
    } else if (sp.t === "two" || sp.t === "prompt") {
      const fr = sp.t === "two" ? sp.frames : [[sp.label, sp.text]];
      fr.forEach(([l, t], i) => {
        const f = m.frames[i];
        box(slide, f.rect, { line: INK, lw: 1.5, fill: sp.t === "two" && i === 1 ? tint : (sp.t === "prompt" ? tint : "FFFFFF"), shadow: true, name: `frame-${i + 1}` });
        text(slide, l, f.strong, { face: PEN, fs: f.sfs, color: sp.accent, name: `frame-${i + 1}-label` });
        text(slide, t, [f.p[0], f.p[1], f.p[2], Math.max(f.p[3], 40)], { fs: f.pfs, ls: 1.4, name: `frame-${i + 1}-text` });
      });
    } else if (sp.t === "pics") {
      sp.items.forEach((it, i) => {
        text(slide, it.label, it.lab, { face: PEN, fs: 34, color: sp.accent, name: `pic-${i + 1}-label` });
        slide.addImage({ path: path.join(FIGS, it.img + ".jpg"), x: I(it.box[0]), y: I(it.box[1]), w: I(it.box[2]), h: I(it.box[3]), objectName: `pic-${i + 1}` });
      });
    } else if (sp.t === "table") {
      const T = m.table, colW = T.rows[0].map(c => I(c[2])), rowH = T.rows.map(r => I(r[0][3]));
      const rows = sp.rows.map((r, ri) => r.map((c, ci) => ({
        text: runs(c, { fontFace: GOTHIC, fontSize: PT(T.fs), color: ri === 0 || ci === 0 ? acc : INK, bold: ri === 0 || ci === 0 }),
        options: { fill: { color: ri === 0 ? tint : "FFFEFA" }, valign: "middle" },
      })));
      slide.addTable(rows, { x: I(T.rect[0]), y: I(T.rect[1]), colW, rowH, border: { type: "solid", pt: 1.1, color: "9AA8A3" }, margin: [0.03, 0.12, 0.03, 0.12], autoPage: false, objectName: "table" });
    } else if (sp.t === "dash") {
      sp.items.forEach((it, i) => {
        const d = m.dash[i];
        box(slide, d.rect, { line: hex(it.accent), lw: 2, fill: hex(it.tint), shadow: true, name: `card-${i + 1}` });
        text(slide, it.b, d.b, { fs: d.bfs, bold: true, color: it.accent, padW: 300 });
        text(slide, it.st, d.st, { face: PEN, fs: d.sfs });
        text(slide, it.sm, [d.st[0], d.st[1] + d.st[3] + 4, d.st[2], 30], { fs: d.fs, color: it.accent });
      });
    }
    if (m.note && sp.note) {
      const r = m.note.rect;
      box(slide, r, { fill: tint, name: "note-box" });
      text(slide, sp.note, [r[0] + 20, r[1] + 14, r[2] - 40, r[3] - 28], { fs: m.note.fs, name: "note" });
    }
    if (m.tip && sp.tip) {
      const r = m.tip.rect;
      box(slide, r, { fill: tint, round: true, name: "tip-box" });
      text(slide, sp.tip, [r[0] + 16, r[1] + 13, r[2] - 32, r[3] - 26], { fs: m.tip.fs, ls: 1.3, name: "tip" });
    }
    footer(slide, sp, m, idx + 1, n);
    if (sp.title) slide.addNotes(plain(sp.title));
  }
  await pres.writeFile({ fileName: file });
  console.log(file, n, "slides");
}

(async () => {
  for (const s of spec) if (!meas[s.key]) throw new Error("측정값 없음: " + s.key);
  await make(spec, OUT, TITLE);
  fs.rmSync(TMP, { recursive: true, force: true });
})().catch(e => { console.error(e); process.exit(1); });
