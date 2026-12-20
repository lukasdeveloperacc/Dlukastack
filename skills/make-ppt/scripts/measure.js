(() => {
 const R = (el, base) => { if (!el) return null; const r = el.getBoundingClientRect(); return [r.left-base.left, r.top-base.top, r.width, r.height].map(v=>Math.round(v*10)/10); };
 const fs = el => el ? parseFloat(getComputedStyle(el).fontSize) : null;
 const out = [];
 document.querySelectorAll('section[data-key]').forEach(s => {
  const old = s.getAttribute('style') || '';
  s.style.cssText = old + ';display:block!important;transform:none!important;left:0!important;top:0!important';
  const b = s.getBoundingClientRect(), r = el => R(el, b), q = x => s.querySelector(x), qa = x => [...s.querySelectorAll(x)];
  const head = q('.head');
  out.push({key: s.dataset.key,
   head: head && {rect: r(head), parts: [...head.children].map(c => ({tag: c.tagName, cls: c.className, rect: r(c), fs: fs(c)}))},
   title: q('.page-title') && {rect: r(q('.page-title')), fs: fs(q('.page-title'))},
   desc: q('.desc') && {rect: r(q('.desc')), fs: fs(q('.desc'))},
   lines: qa('.notes .line').map(l => ({rect: r(l), b: r(l.querySelector('b')), span: r(l.querySelector('span')), fs: fs(l)})),
   note: q('.note') && {rect: r(q('.note')), fs: fs(q('.note'))},
   tip: q('.tipbox') && {rect: r(q('.tipbox')), fs: fs(q('.tipbox'))},
   frames: qa('.frame').map(f => ({rect: r(f), strong: r(f.querySelector('strong')), p: r(f.querySelector('p')), sfs: fs(f.querySelector('strong')), pfs: fs(f.querySelector('p'))})),
   arts: qa('.flowgrid article').map(a => ({rect: r(a), b: r(a.querySelector('b')), p: r(a.querySelector('p')), bfs: fs(a.querySelector('b')), pfs: fs(a.querySelector('p'))})),
   table: q('table.tt') && {rect: r(q('table.tt')), fs: fs(q('table.tt td')), rows: qa('table.tt tr').map(tr => [...tr.children].map(c => r(c)))},
   dash: qa('.dashgrid button').map(x => ({rect: r(x), b: r(x.querySelector('b')), st: r(x.querySelector('strong')), fs: fs(x), bfs: fs(x.querySelector('b')), sfs: fs(x.querySelector('strong'))})),
   chap: q('.chapter .col') && {small: r(q('.col small')), h1: r(q('.col h1')), h2: r(q('.col h2')), p: r(q('.col p')), tag: r(q('.col h1 .tag')), fss: [fs(q('.col small')), fs(q('.col h1')), fs(q('.col h2')), fs(q('.col p'))]},
   hook: s.classList.contains('opening') && {tag: r(q('h1 .tag')), box: r(q('h1').parentElement), h1: r(q('h1')), fs: fs(q('h1')), head: r(q('.head')), hfs: fs(q('.head'))},
   footer: r(q('footer')),
  });
  s.setAttribute('style', old);
 });
 return JSON.stringify(out);
})()
