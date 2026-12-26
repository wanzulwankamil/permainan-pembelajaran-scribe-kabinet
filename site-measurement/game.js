const $ = id => document.getElementById(id), view = $('view'), KEY = 'sekali-ukur-1';
const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const shuffle = a => a.map(x => [Math.random(), x]).sort((p, q) => p[0] - q[0]).map(x => x[1]);
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
let save = { jobs: {}, drills: {}, miss: {}, tick: {}, walls: [], note: '' };
try { save = { ...save, ...JSON.parse(localStorage.getItem(KEY) || '{}') }; } catch (e) { }
const persist = () => { try { localStorage.setItem(KEY, JSON.stringify(save)); } catch (e) { } };
let S = null, where = 'home'; // S = kerja semasa, JSON tulen

/* ---------- Lukisan muka ---------- */
function geo(F, W) { const m = Math.max(16, W * .035), k = Math.min((W - 2 * m) / F.w, F.id === 'H' ? 1 : Math.max(300, innerHeight * .6) / F.h), p = (W - F.w * k) / 2, top = m * 1.1, H = F.h * k + top + m * 1.5, el = F.type === 'elev'; return { p, k, top, W, H, el, X: v => p + v * k, Y: v => el ? top + (F.h - v) * k : top + v * k, ux: x => (x - p) / k, uy: y => el ? F.h - (y - top) / k : (y - top) / k }; }
function art(o, g, F) {
  const x = g.X(o.x), w = o.w * g.k, h = o.h * g.k, y = g.el ? g.Y(o.y + o.h) : g.Y(o.y), r = (x, y, w, h, f, e = '') => `<rect x="${x}" y="${y}" width="${Math.max(0, w)}" height="${Math.max(0, h)}" fill="${f}" ${e}/>`, t = Math.max(3, 45 * g.k), sh = r(x + t * .8, y + t * .8, w, h, '#7a614d', 'opacity=".28"');
  const q = Math.max(6, 75 * g.k);
  switch (o.k) {
    case 'window': return sh + r(x, y, w, h, '#fff') + [0, 1].map(i => { const a = x + t + i * (w - t) / 2, b = (w - 3 * t) / 2; return r(a, y + t, b, h - 2 * t, 'url(#sky' + F.id + ')') + `<path d="M${a} ${y + h - t}v${-h * .25}q${b * .5} ${-h * .2} ${b} ${h * .04}v${h * .21}z" fill="#5f9a62"/><path d="M${a + b * .15} ${y + h * .55}L${a + b * .6} ${y + t}h${b * .2}L${a + b * .15} ${y + h * .75}z" fill="#fff" opacity=".35"/>`; }).join('') + r(x - t * .6, y + h, w + t * 1.2, t * .8, '#d9d2c6');
    case 'door': return sh + r(x, y, w, h, '#7a4d31') + r(x + t, y + t, w - 2 * t, h - t, '#a9703f') + [.1, .55].map(f => r(x + w * .22, y + h * f, w * .56, h * .36, '#93592f') + r(x + w * .22, y + h * f, w * .56, 2, '#6d3f20')).join('') + `<circle cx="${x + w * .86}" cy="${y + h * .54}" r="${t * .7}" fill="#ffc919"/>`;
    case 'beam': return r(x, y, w, h, '#d3bf9f') + r(x, y + h * .82, w, h * .18, '#ab9272') + r(x, y + h, w, t * 1.2, '#7a614d', 'opacity=".28"');
    case 'column': return r(x, y, w, h, '#d3bf9f') + (o.x > 1 ? r(x, y, t * .8, h, '#ab9272') : r(x + w - t * .8, y, t * .8, h, '#ab9272') + r(x + w, y, t, h, '#7a614d', 'opacity=".28"'));
    case 'skirt': return r(x, y, w, h, '#fbf8f1') + r(x, y, w, 1.5, '#a79c8b');
    case 'ac': return sh + r(x, y, w, h, '#fdfdfb', `rx="${t}"`) + r(x + w * .05, y + h * .72, w * .9, h * .12, '#9aa6b5') + r(x + w * .82, y + h * .35, t, t, '#c5281c');
    case 'db': return sh + r(x, y, w, h, '#c9d0d9') + r(x + t * .7, y + h * .3, w - t * 1.4, h * .4, '#4d5b70') + [0, 1, 2, 3].map(i => r(x + t + i * (w - 2 * t) / 4, y + h * .38, w * .1, h * .2, '#fff')).join('');
    case 'cover': return sh + r(x, y + h * .42, w, h * .58, '#c08a4e') + r(x + w * .12, y, w * .7, h * .42, '#d6a364') + r(x + w * .42, y, w * .1, h * .42, '#efd9a7') + r(x + w * .44, y + h * .42, w * .12, h * .58, '#e3c288') + r(x, y + h * .42, w, 2, '#8a5d2d');
    case 'nib': return r(o.x ? x : 0, 0, o.x ? g.W - x : g.p, y + h, '#b98d70') + r(o.x ? x : 0, y + h - 3, o.x ? g.W - x : g.p, 3, '#80573d');
    case 'pcol': return r(x, y, w, h, '#b98d70') + r(x, y + h - 3, w, 3, '#80573d');
    case 'pdoor': return r(x, y, w, Math.max(5, h), '#a9703f') + `<path d="M${x} ${y}A${w} ${w} 0 0 1 ${x + w * .3} ${y - w * .7}L${x + w} ${y}" fill="none" stroke="#a9703f" stroke-width="2" stroke-dasharray="5 4"/>`;
    case 'corner': return `<path d="M${x} ${g.Y(0)}h${o.x ? -q * 3 : q * 3}v${q * 3}h${o.x ? q * 3 : -q * 3}z" fill="#1b49a8" opacity=".22"/><circle cx="${x}" cy="${g.Y(0)}" r="${q}" fill="#1b49a8"/>`;
  }
  const c = g.X(o.x), d = g.Y(o.y), a = q;
  if (o.k === 'water') return `<path d="M${c - a} ${d - a * .5}h${a * 1.4}q${a} 0 ${a} ${a * 1.5}h${-a * .7}q0 ${-a * .6} ${-a * .6} ${-a * .6}h${-a * 1.1}z" fill="#8894a6" stroke="#4d5b70"/><circle cx="${c}" cy="${d}" r="${a * .45}" fill="#2f7fd0"/>`;
  if (o.k === 'waste') return `<circle cx="${c}" cy="${d}" r="${a}" fill="#fff" stroke="#7d8898" stroke-width="2"/><circle cx="${c}" cy="${d}" r="${a * .6}" fill="#2d3748"/>`;
  if (o.k === 'gas') return `<path d="M${c - a} ${d}h${2 * a}M${c} ${d}v${-a}" stroke="#d89f00" stroke-width="${a * .6}"/><circle cx="${c}" cy="${d}" r="${a * .5}" fill="#c5281c"/>`;
  if (o.k === 'trap') return `<rect x="${c - a}" y="${d - a}" width="${2 * a}" height="${2 * a}" fill="#8894a6"/><path d="M${c - a * .6} ${d - a * .4}h${a * 1.2}m${-a * 1.2} ${a * .4}h${a * 1.2}m${-a * 1.2} ${a * .4}h${a * 1.2}" stroke="#2d3748" stroke-width="1.500"/>`;
  return `<rect x="${c - a * 1.2 + 2}" y="${d - a + 2}" width="${a * 2.4}" height="${a * 2}" fill="#7a614d" opacity=".3"/><rect x="${c - a * 1.2}" y="${d - a}" width="${a * 2.4}" height="${a * 2}" rx="2" fill="#fff" stroke="#7d8898"/>` + (o.k === 'switch' ? `<rect x="${c - a * .4}" y="${d - a * .5}" width="${a * .8}" height="${a}" fill="#c9d0d9"/>` : o.k === 'tv' ? `<circle cx="${c}" cy="${d}" r="${a * .45}" fill="#1b49a8"/>` : `<path d="M${c} ${d - a * .6}v${a * .5}M${c - a * .5} ${d + a * .4}h${a * .4}M${c + a * .1} ${d + a * .4}h${a * .4}" stroke="#2d3748" stroke-width="${Math.max(1.5, a * .2)}"/>`);
}
function line(g, m, hot, txt) {
  const h = m.ax === 'x', x1 = h ? g.X(m.p) : g.X(m.at), x2 = h ? g.X(m.q) : x1, y1 = h ? g.Y(m.at) : g.Y(m.p), y2 = h ? y1 : g.Y(m.q), c = hot ? '#e5231b' : '#1b49a8', t = String(m.val), tw = t.length * 9 + 10, mx = clamp((x1 + x2) / 2, tw / 2, g.W - tw / 2), my = clamp((y1 + y2) / 2, 12, g.H - 12);
  return `<path d="M${x1} ${y1}L${x2} ${y2}" stroke="${hot ? '#ffc919' : 'none'}" stroke-width="9"/><path d="M${x1} ${y1}L${x2} ${y2}${h ? `M${x1} ${y1 - 7}v14M${x2} ${y1 - 7}v14` : `M${x1 - 7} ${y1}h14M${x1 - 7} ${y2}h14`}" stroke="${c}" stroke-width="${hot ? 2.5 : 1.5}" fill="none"/>` + (txt ? `<rect x="${mx - tw / 2}" y="${my - 11}" width="${tw}" height="22" rx="4" fill="${c}"/><text x="${mx}" y="${my + 5}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff" font-family="Barlow,sans-serif">${t}</text>` : '');
}
function faceSvg(F, W, ms = [], live = null) {
  const g = geo(F, W), hid = o => o.hidden || o.moved, wall = '#eadcc3';
  let b = `<defs><linearGradient id="sky${F.id}" x2="0" y2="1"><stop stop-color="#7fc0ea"/><stop offset="1" stop-color="#d8eefa"/></linearGradient><linearGradient id="wl${F.id}" x2="1" y2="1"><stop stop-color="#f3e8d3"/><stop offset="1" stop-color="#e2d0b2"/></linearGradient></defs>`;
  if (g.el) b += `<rect width="${W}" height="${g.H}" fill="#c9b493"/><path d="M0 0H${W}L${g.X(F.w)} ${g.Y(F.h)}H${g.p}z" fill="#f8f5ee"/><rect x="${g.p}" y="${g.Y(F.h)}" width="${F.w * g.k}" height="${F.h * g.k}" fill="url(#wl${F.id})"/><path d="M0 ${g.H}L${g.p} ${g.Y(0)}H${g.X(F.w)}L${W} ${g.H}z" fill="#8b5a44"/><path d="M${g.p * .5} ${(g.H + g.Y(0)) / 2}H${W - g.p * .5}" stroke="#74462f" stroke-width="1.500"/>` + (F.wall.jubin ? `<path d="${Array.from({ length: 6 }, (_, i) => `M${g.p} ${g.Y(i * 300)}H${g.X(F.w)}`).join('') + Array.from({ length: Math.ceil(F.w / 300) }, (_, i) => `M${g.X(i * 300)} ${g.Y(0)}V${g.Y(1500)}`).join('')}" stroke="#b9a27f" stroke-width="1"/>` : '');
  else b += `<rect width="${W}" height="${g.H}" fill="#b98d70"/><rect x="${g.p}" y="${g.top}" width="${F.w * g.k}" height="${F.h * g.k}" fill="#e6dac6"/>` + `<text x="${W / 2}" y="${g.top - 4}" text-anchor="middle" font-size="14" font-weight="700" fill="#13203a" font-family="Barlow,sans-serif">Dinding A, dilihat dari atas</text>`;
  b += F.objs.filter(o => !hid(o)).map(o => art(o, g, F)).join('');
  b += ms.map((m, i) => line(g, m, i === ms.length - 1 && !live, W > 620 || (i === ms.length - 1 && !live))).join('') + (live ? line(g, live, 1, 1) : '');
  return `<svg width="${W}" height="${g.H}" viewBox="0 0 ${W} ${g.H}" role="img" aria-label="${F.n}. Seret untuk mengukur, ketik objek untuk menyiasat.">${b}</svg>`;
}

/* ---------- Enjin ukuran ---------- */
const BX = ['aras bawah', 'aras tengah', 'aras atas'], BY = ['sebelah kiri', 'di tengah', 'sebelah kanan'];
const band = (F, ax, at) => ax === 'x' ? at < 700 ? 0 : at < 1600 ? 1 : 2 : clamp(Math.floor(at / F.w * 3), 0, 2);
function nodes(F, ax) {
  const el = F.type === 'elev', M = ax === 'x' ? F.w : F.h;
  const n = ax === 'x' ? [{ id: 'L', v: 0, n: 'penjuru kiri' }, { id: 'R', v: M, n: 'penjuru kanan' }] : [{ id: 'F', v: 0, n: el ? 'lantai' : 'dinding A' }, { id: 'C', v: M, n: el ? 'siling' : 'dinding depan' }];
  n.forEach(a => { a.a = -1e4; a.b = 1e4; });
  for (const o of F.objs) {
    if (o.hidden || o.moved || o.k === 'cover' || o.k === 'corner' || (o.only && o.only !== ax)) continue;
    const s = ax === 'x' ? o.x : o.y, l = ax === 'x' ? o.w : o.h, a = ax === 'x' ? o.y : o.x, b = a + (ax === 'x' ? o.h : o.w);
    const add = (id, v, t) => { if (v > 5 && v < M - 5) n.push({ id: o.id + id, v, n: o.n[0].toLowerCase() + o.n.slice(1) + t, a, b }); };
    if (o.pt) add('.c', s, ' (tengah)'); else { add('.0', s, ax === 'x' ? ' (tepi kiri)' : el ? ' (bawah)' : ' (tepi belakang)'); add('.1', s + l, ax === 'x' ? ' (tepi kanan)' : el ? ' (atas)' : ' (hujung depan)'); }
  }
  return n;
}
function reading(F, ax, A, B, at) {
  const i = band(F, ax, at), v = n => n.id === 'R' ? F.w + F.dw[i] : n.id === 'C' ? F.h + F.dc[i] : n.id === 'F' ? -F.df[i] : n.v;
  if (A.v > B.v) [A, B] = [B, A];
  return { f: F.id, ax, a: A.id, b: B.id, an: A.n, bn: B.n, p: A.v, q: B.v, at, i, val: Math.round(v(B) - v(A)) };
}
const isFull = m => (m.a === 'L' && m.b === 'R') || (m.a === 'F' && m.b === 'C');
const mName = m => `${m.an} → ${m.bn}` + (isFull(m) ? `, ${(m.ax === 'x' ? BX : BY)[m.i]}` : '');
function known(F, ax) { // nod yang bersambung dengan penjuru, lantai atau siling
  const k = new Set(ax === 'x' ? ['L', 'R'] : ['F', 'C']), e = S.m.filter(m => m.f === F.id && m.ax === ax);
  for (let go = 1; go;) { go = 0; for (const m of e) if (k.has(m.a) !== k.has(m.b)) { k.add(m.a); k.add(m.b); go = 1; } } return k;
}
function reqs() {
  const J = JOBS[S.j], r = [], add = (l, F, t, msg, ok) => r.push({ l, f: F ? F.id : '', t, msg, ok }), did = k => !!S.done[k];
  for (const F of S.F) {
    if (F.type === 'plan') add('L', F, 'Lakar pelan dan label dinding', 'Saya tak tahu dinding mana A, mana B. Lakaran pelan tak ada.', did('P.foto'));
    else {
      add('L', F, F.n + ': foto penuh', `Tak ada foto dinding ${F.id}. Saya tak boleh semak bila ragu.`, did(F.id + '.foto'));
      for (const [ax, t, w] of [['x', 'lebar pada 3 aras', 'Dinding senget. Saya tak tahu bahagian paling sempit.'], ['y', 'tinggi pada 3 titik', 'Siling tak rata. Saya tak tahu titik paling rendah.']]) { const c = new Set(S.m.filter(m => m.f === F.id && m.ax === ax && isFull(m)).map(m => m.i)).size; add('U', F, `${F.n}: ${t}`, `${c} daripada 3 bacaan. ${w}`, c === 3); }
      add('U', F, F.n + ': aras lantai dengan laser', 'Lantai rata atau tidak? Kaki kabinet dan kickboard bergantung padanya.', did(F.id + '.lantai.laser'));
    }
    const kx = known(F, 'x'), ky = known(F, 'y');
    for (const o of F.objs) {
      if (o.k === 'cover' || o.k === 'corner') { if (o.k === 'corner') acts(o.acts, o.id, o.n); continue; }
      for (const [ax, ks] of [['x', kx], ['y', ky]]) {
        const f2 = o.hidden ? { ...F, objs: [{ ...o, hidden: 0 }] } : { ...F, objs: [o] }, ns = nodes(f2, ax).slice(2); if (!ns.length) continue;
        const t = ax === 'x' ? 'kedudukan kiri dan kanan (X)' : F.type === 'plan' ? 'jarak dari dinding A' : 'ketinggian (Y)';
        add('K', F, `${F.n}: ${o.n}, ${t}`, o.hidden ? 'Awak tak nampak benda ini sebab ada kotak di depannya. Alihkan, kemudian ukur.' : ax === 'x' ? 'Saya tak boleh letak pada lukisan. Ukur setiap tepi, atau tengahnya, dari penjuru.' : 'Kabinet mungkin tertutup atau terpotong di sini. Saya perlu ukurannya.', !o.hidden && ns.every(n => ks.has(n.id)));
      }
      acts(o.acts, o.id, o.n);
    }
    acts(F.wall, 'dinding', 'Kemasan dan jenis dinding'); acts(F.floor, 'lantai', 'Kemasan lantai'); acts(F.ceil, 'siling', 'Siling');
    function acts(a, id, n) { for (const k in a || {}) if (a[k][2]) add('I', F, `${F.n}: ${n}, ${a[k][0].toLowerCase()}`, a[k][2], did(`${F.id}.${id}.${k}`)); }
  }
  J.ask.forEach((q, i) => q[2] && add('S', null, 'Tanya: ' + q[0], q[2], did('ask.' + i)));
  return r;
}

/* ---------- Skrin ---------- */
const snap = () => window.claude?.hot?.snapshot?.(() => ({ where, S }));
function screen(w, title) { where = w; $('home').hidden = w !== 'home'; $('game').hidden = w === 'home'; if (title) $('ttl').textContent = title; scrollTo(0, 0); snap(); }
const starTxt = n => n ? `${n} daripada 3 bintang` : 'Belum dicuba';
function drawHero() {
  const w = $('heroPic').clientWidth; if (!w) return;
  const F = { id: 'H', n: 'Contoh dinding dapur yang diukur', type: 'elev', w: 4200, h: w < 600 ? 2500 : 1950, dw: [0, 0, 0], dc: [0, 0, 0], df: [0, 0, 0], wall: { jubin: 1 }, objs: [{ k: 'window', x: 1250, y: 850, w: 1300, h: 850 }, { k: 'door', x: 3150, y: 0, w: 800, h: 1800 }, { k: 'socket', x: 650, y: 1150 }, { k: 'water', x: 1650, y: 520 }, { k: 'waste', x: 2100, y: 300 }] };
  $('heroPic').innerHTML = faceSvg(F, w, [{ ax: 'x', p: 0, q: 1250, at: 1400, val: 1250 }, { ax: 'x', p: 2550, q: 3150, at: 1400, val: 600 }, { ax: 'y', p: 0, q: 850, at: 2400, val: 850 }, { ax: 'y', p: 0, q: 1150, at: 650, val: 1150 }]).replace(' Seret untuk mengukur, ketik objek untuk menyiasat.', '');
}
function home() {
  S = null; screen('home'); drawHero();
  $('lukis').innerHTML = Object.entries(LUKIS).map(([k, v]) => `<div><i class="num" style="font-style:normal">${k}</i><b>${v[0]}</b><span>${v[1]}</span></div>`).join('');
  const w = Object.entries(save.miss).sort((a, b) => b[1] - a[1])[0];
  $('weak').innerHTML = w ? `Huruf yang paling kerap awak terlepas: <b class="bad">${w[0]}, ${LUKIS[w[0]][0]}</b> (${w[1]} kali). Beri perhatian lebih di situ.` : '';
  $('jobs').innerHTML = JOBS.map((x, i) => `<button class="card" data-i="${i}"><b>${x.t}</b><span>${x.s}</span><span class="st">${starTxt(save.jobs[i])}</span></button>`).join('');
  $('drills').innerHTML = DRILLS.map((x, i) => `<button class="card" data-i="${i}"><b>${x.t}</b><span>${x.f}</span><span class="st">${save.drills[i] != null ? 'Terbaik ' + save.drills[i] + '/5' : 'Belum dicuba'}</span></button>`).join('');
  $('jobs').querySelectorAll('button').forEach(b => b.onclick = () => startJob(+b.dataset.i));
  $('drills').querySelectorAll('button').forEach(b => b.onclick = () => drill(+b.dataset.i));
  const n = JOBS.findIndex((_, i) => !save.jobs[i]); $('start').textContent = n === 0 ? 'Mula kerja pertama' : n < 0 ? 'Ulang kerja terakhir' : 'Kerja seterusnya'; $('start').onclick = () => startJob(n < 0 ? JOBS.length - 1 : n);
}
function startJob(i) { S = { j: i, F: JOBS[i].make(), m: [], done: {}, cur: 0, visit: 1, sel: null, say: '', wrong: 0, st: 'brief' }; job(); }
function job() {
  const J = JOBS[S.j]; screen('job', J.t);
  if (S.st === 'brief') {
    view.innerHTML = `<div class="one"><h2>${J.t}</h2><p>${J.brief}</p><ul><li><b>Seret</b> pada dinding untuk tarik pita. Hujung pita melekat pada penjuru, tepi objek, lantai atau siling.</li><li><b>Ketik</b> tingkap, soket, lantai, siling, dinding atau penjuru biru pada pelan untuk menyiasat.</li><li>Ukur lebar pada tiga aras, tinggi pada tiga titik.</li><li>Bila yakin tiada yang tertinggal, hantar kepada designer.</li></ul><div class="row" style="margin-top:18px"><button class="go" id="in">Masuk rumah</button></div></div>`;
    $('in').onclick = () => { S.st = 'work'; job(); }; return;
  }
  if (S.st === 'fin') return finals();
  view.innerHTML = `<div id="play"><div><div class="tabs" id="tabs"></div><div id="stage"></div><div id="say" aria-live="polite"></div><div class="row"><button id="foto"></button><button id="ask">Tanya pelanggan</button></div>
   <details><summary>Ukur tanpa menyeret</summary><div class="pick"><label>Arah<select id="pax"><option value="x">Melintang</option><option value="y">Menegak</option></select></label><label>Di mana<select id="pat"></select></label><label>Dari<select id="pa"></select></label><label>Ke<select id="pb"></select></label></div><button id="pgo">Ukur</button></details></div>
   <div><div class="box" id="sel" hidden></div><div class="box" id="chk"></div><div class="box"><h3>Kertas ukuran</h3><ul class="log" id="log"></ul></div><button class="go" id="send" style="width:100%">Hantar kepada designer</button></div></div>`;
  $('foto').onclick = () => { const F = S.F[S.cur]; S.done[F.id + '.foto'] = 1; S.say = F.type === 'plan' ? '<b>Pelan dilakar</b>Dinding dilabel ikut arah jam, pintu ditanda.' : `<b>Foto diambil</b>${F.n} penuh, dari lantai ke siling.`; paint(); };
  $('ask').onclick = () => { S.sel = 'ask'; paint(); if (innerWidth < 900) $('sel').scrollIntoView({ block: 'nearest' }); };
  $('pax').onchange = picks; $('pgo').onclick = () => { const F = S.F[S.cur], ax = $('pax').value, n = nodes(F, ax), a = n.find(x => x.id === $('pa').value), b = n.find(x => x.id === $('pb').value), at = ax === 'x' && F.type === 'elev' ? [300, 1000, 2100][$('pat').value] : (ax === 'x' ? F.h : F.w) * [.17, .5, .83][$('pat').value]; measure(F, ax, a, b, at); };
  $('send').onclick = send; drag(); paint();
}
function picks() { const F = S.F[S.cur], ax = $('pax').value, n = nodes(F, ax), o = n.map(x => `<option value="${x.id}">${x.n}</option>`).join(''); $('pa').innerHTML = o; $('pb').innerHTML = o; $('pb').selectedIndex = 1; $('pat').innerHTML = (ax === 'x' ? F.type === 'plan' ? ['dekat dinding A', 'tengah bilik', 'depan bilik'] : BX : BY).map((t, i) => `<option value="${i}">${t}</option>`).join(''); }
function measure(F, ax, a, b, at) {
  if (!a || !b || a.id === b.id) { S.say = 'Pita perlu dua titik berlainan. Mula dan tamat pada penjuru, tepi objek, lantai atau siling.'; return paint(); }
  const m = reading(F, ax, a, b, at); S.m = S.m.filter(x => !(x.f === m.f && x.ax === ax && x.a === m.a && x.b === m.b && (!isFull(m) || x.i === m.i))); S.m.push(m); S.say = `<b>${m.val} mm</b>${mName(m)}`; paint();
}
function paint(live) {
  const F = S.F[S.cur], st = $('stage'); if (!st) return;
  st.innerHTML = faceSvg(F, Math.max(280, st.clientWidth), S.m.filter(m => m.f === F.id), live); if (live) return;
  $('tabs').innerHTML = S.F.map((f, i) => `<button class="${i === S.cur ? 'on' : ''}" aria-pressed="${i === S.cur}">${f.n}</button>`).join('');
  [...$('tabs').children].forEach((b, i) => b.onclick = () => { S.cur = i; S.sel = null; S.say = ''; paint(); });
  $('say').innerHTML = S.say || (F.type === 'plan' ? 'Pelan dari atas. Ketik bulatan biru untuk uji penjuru.' : 'Seret untuk ukur, ketik objek untuk siasat.');
  $('foto').textContent = (S.done[F.id + '.foto'] ? 'Siap: ' : '') + (F.type === 'plan' ? 'Lakar dan label dinding' : 'Ambil foto dinding');
  picks(); sel(F);
  const ms = S.m.filter(m => m.f === F.id); $('log').innerHTML = ms.length ? ms.map((m, i) => `<li><span>${mName(m)}</span><b>${m.val} mm</b><button data-i="${i}" aria-label="Padam ${mName(m)}">Padam</button></li>`).join('') : `<li><span>Belum ada ukuran untuk ${F.type === 'plan' ? 'pelan' : 'dinding ' + F.id}.</span></li>`;
  $('log').querySelectorAll('button').forEach(b => b.onclick = () => { S.m.splice(S.m.indexOf(ms[b.dataset.i]), 1); S.say = ''; paint(); });
  const r = reqs(), h = S.visit > 1 ? 2 : JOBS[S.j].help;
  $('chk').innerHTML = h === 2 ? `<h3>${S.visit > 1 ? 'Masih tertinggal' : 'Senarai semak'}</h3>` + Object.keys(LUKIS).map(k => { const a = r.filter(x => x.l === k && (S.visit < 2 || S.back.includes(x.t))); return a.length ? `<b>${k}: ${LUKIS[k][0]}</b><ul class="chk">${a.map(x => `<li class="${x.ok ? 'ok' : ''}">${x.t}</li>`).join('')}</ul>` : ''; }).join('')
    : `<h3>LUKIS</h3><ul class="chk">${Object.keys(LUKIS).map(k => { const a = r.filter(x => x.l === k), n = a.filter(x => !x.ok).length; return `<li class="${h && !n ? 'ok' : ''}"><b>${LUKIS[k][0]}</b>${h ? n ? `: ${n} lagi` : ': siap' : ''}</li>`; }).join('')}</ul>${h ? '' : '<p style="margin:8px 0 0;font-size:15px">Tiada baki ditunjukkan, sama macam di rumah sebenar. Jalan ikut huruf.</p>'}`;
  snap();
}
function sel(F) {
  const b = $('sel'); b.hidden = !S.sel; if (!S.sel) return;
  let n, a, pre; const extra = { laser: ['Pasang laser, ukur aras lantai', `Laser ke lantai: kiri ${1000 + F.df[0]}, tengah ${1000 + F.df[1]}, kanan ${1000 + F.df[2]}. Beza ${Math.max(...F.df)} mm.`, 1] };
  if (S.sel === 'ask') { n = 'Tanya pelanggan'; pre = 'ask'; a = JOBS[S.j].ask; }
  else if (S.sel === 'lantai') { n = 'Lantai'; pre = F.id + '.lantai'; a = { ...extra, ...F.floor, warna: ['Catat warna lantai', 'Coklat. Designer tak perlukan ini untuk ukuran.', 0] }; }
  else if (S.sel === 'siling') { n = 'Siling'; pre = F.id + '.siling'; a = { ...F.ceil, bersih: ['Tengok keadaan siling', 'Bersih, tiada kesan bocor.', 0] }; }
  else if (S.sel === 'dinding') { n = F.n; pre = F.id + '.dinding'; a = { ...F.wall, cat: ['Catat warna cat', 'Krim. Tak menjejaskan ukuran.', 0] }; }
  else { const o = F.objs.find(x => x.id === S.sel); if (!o) { b.hidden = true; return; } n = o.n; pre = F.id + '.' + o.id; a = o.acts || {}; }
  const ks = Object.keys(a); b.innerHTML = `<h3>${n}</h3><div class="acts">${ks.length ? ks.map(k => `<button data-k="${k}">${a[k][0]}</button>${S.done[pre + '.' + k] ? `<p class="res">${a[k][1]}</p>` : ''}`).join('') : '<p style="margin:0">Nampak biasa. Yang penting ialah kedudukannya: tarik pita ke objek ini, melintang dan menegak.</p>'}</div>`;
  b.querySelectorAll('button').forEach(e => e.onclick = () => { const k = e.dataset.k; S.done[pre + '.' + k] = 1; S.say = `<b>${n}</b>${a[k][1]}`; if (k === 'alih') { const c = F.objs.find(x => x.k === 'cover'); c.moved = 1; F.objs.find(x => x.id === c.hides).hidden = 0; S.sel = null; } paint(); });
}
function drag() {
  let d = null; const st = $('stage'), pos = e => { const r = st.firstChild.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  const near = (F, g, ax, x, y) => { let best = null, bd = 30; const el = ax === 'x' ? g.uy(y) : g.ux(x); for (const n of nodes(F, ax)) { const s = Math.abs(ax === 'x' ? g.X(n.v) - x : g.Y(n.v) - y), off = Math.max(0, n.a - el, el - n.b) * g.k, dd = s + Math.max(0, off - 12) * .35; if (dd < bd) { bd = dd; best = n; } } return best; };
  const calc = e => { const F = S.F[S.cur], g = geo(F, Math.max(280, st.clientWidth)), [x, y] = pos(e), ax = Math.abs(x - d[0]) > Math.abs(y - d[1]) ? 'x' : 'y', at = clamp(ax === 'x' ? g.uy(d[1]) : g.ux(d[0]), 0, ax === 'x' ? F.h : F.w); return { F, g, ax, at, x, y, a: near(F, g, ax, d[0], d[1]), b: near(F, g, ax, x, y) }; };
  st.onpointerdown = e => { d = pos(e); d.mv = 0; try { st.setPointerCapture(e.pointerId); } catch (_) { } };
  st.onpointermove = e => { if (!d) return; const [x, y] = pos(e); if (!d.mv && Math.hypot(x - d[0], y - d[1]) < 9) return; d.mv = 1; const c = calc(e), h = c.ax === 'x', u = p => h ? c.g.ux(p[0]) : c.g.uy(p[1]); const ok = c.a && c.b && c.a.id !== c.b.id;
    paint({ ax: c.ax, at: c.at, p: c.a ? c.a.v : u(d), q: c.b ? c.b.v : u([x, y]), val: ok ? reading(c.F, c.ax, c.a, c.b, c.at).val : '…' }); $('say').innerHTML = `<b>${ok ? reading(c.F, c.ax, c.a, c.b, c.at).val + ' mm' : 'Menarik pita'}</b>${c.a ? c.a.n : 'mula tak melekat'} → ${c.b ? c.b.n : '…'}`; };
  st.onpointercancel = () => { d = null; paint(); };
  st.onpointerup = e => { if (!d) return; const c = d.mv ? calc(e) : null, p = d; d = null; if (c) return measure(c.F, c.ax, c.a, c.b, c.at);
    const F = S.F[S.cur], g = geo(F, Math.max(280, st.clientWidth)), [x, y] = p; let hit = null, area = 1e9;
    for (const o of F.objs) { if (o.hidden || o.moved) continue; const m = o.pt || o.k === 'corner' ? 20 : 7, x0 = g.X(o.x) - m, x1 = g.X(o.x + o.w) + m, ya = g.Y(o.y), yb = g.Y(o.y + o.h), z = (x1 - x0) * (Math.abs(ya - yb) + 2 * m); if (x > x0 && x < x1 && y > Math.min(ya, yb) - m && y < Math.max(ya, yb) + m && z < area) { hit = o.id; area = z; } }
    if (F.type === 'elev') { if (y > g.Y(0) + 1) hit = 'lantai'; else if (y < g.Y(F.h) - 1) hit = 'siling'; else hit = hit || (y > g.Y(0) - 10 ? 'lantai' : y < g.Y(F.h) + 10 ? 'siling' : 'dinding'); }
    S.sel = hit; S.say = ''; paint(); if (hit && innerWidth < 900) $('sel').scrollIntoView({ block: 'nearest' }); };
}
function send() {
  const bad = reqs().filter(x => !x.ok); if (!bad.length) { S.st = 'fin'; return finals(); }
  if (S.visit === 1) { bad.forEach(x => save.miss[x.l] = (save.miss[x.l] || 0) + 1); persist(); }
  S.back = bad.map(x => x.t); scrollTo(0, 0);
  view.innerHTML = `<div class="one"><h2>Designer telefon: ${bad.length} perkara tertinggal</h2><p>Lawatan ${S.visit} belum cukup. Awak kena buat temu janji semula dengan pelanggan. Baca sebabnya, supaya lain kali tak berulang.</p><div class="miss">${bad.map(x => `<div><span class="num">${x.l}</span><span><b>${x.t}</b><p>${x.msg}</p></span></div>`).join('')}</div><button class="go" id="again">Pergi semula, lawatan ${S.visit + 1}</button></div>`;
  $('again').onclick = () => { S.visit++; S.sel = null; S.say = ''; job(); };
}
function finals() {
  const A = S.F[0], P = S.F.find(f => f.type === 'plan'), rd = ax => S.m.filter(m => m.f === 'A' && m.ax === ax && isFull(m)).map(m => m.val), w = rd('x'), h = rd('y'), o = (F, id) => F.objs.find(x => x.id === id), mw = Math.min(...w);
  const Q = { w: () => [`Dinding A: lebar ${w.join(', ')} mm. Lebar mana untuk design?`, mw, 'Ambil yang terkecil supaya kabinet tak tersangkut.'], h: () => [`Dinding A: tinggi ${h.join(', ')} mm. Tinggi mana untuk design?`, Math.min(...h), 'Ambil titik siling paling rendah.'],
    sill: () => { const y = o(A, 'tkp').y; return [`Bawah tingkap ${y} mm dari lantai, countertop siap 900 mm. Berapa ruang untuk backsplash bawah tingkap?`, y - 900, `${y} − 900 = ${y - 900} mm.`]; },
    depth: () => { const a = o(P, 'n1').h, b = o(P, 'n2').h; return [`Dinding sisi kiri ${a} mm, kanan ${b} mm. Kedalaman mana jadi had almari?`, Math.min(a, b), 'Lebih dalam daripada sisi yang pendek, almari akan terkeluar.']; },
    col: () => { const c = Math.round(o(A, 'tiang').w); return [`Lebar terkecil ${mw} mm, tiang di kanan makan ${c} mm. Berapa lebar bersih sebelum tiang?`, mw - c, `${mw} − ${c} = ${mw - c} mm.`]; },
    sum: () => { const a = o(A, 'ac'), r = mw - a.x - a.w; return [`Lebar ${mw} mm. Kiri ke aircond ${a.x} mm, aircond ${a.w} mm. Berapa sepatutnya baki di kanan?`, r, `${mw} − ${a.x} − ${a.w} = ${r} mm. Banding dengan ukuran sebenar.`]; },
    net: () => [`Lebar terkecil ${mw} mm, jubin tambah 12 mm pada setiap dinding sisi. Berapa lebar siap?`, mw - 24, `${mw} − 12 − 12 = ${mw - 24} mm. Sahkan semula selepas jubin siap.`] };
  let i = 0; const L = JOBS[S.j].fin.map(k => Q[k]());
  const next = () => { if (i === L.length) return done(); const [q, a, y] = L[i]; view.innerHTML = `<div class="one"><h2>Angka akhir ${i + 1} daripada ${L.length}</h2><p>Ukuran cukup. Sekarang tentukan nombor yang designer patut guna.</p><p class="form">${q}</p><div id="qa"></div></div>`; ask($('qa'), { a, u: 'mm', w: y }, ok => { if (!ok) S.wrong++; }, () => { i++; next(); }); };
  next(); snap();
}
function done() {
  const s = Math.max(1, 4 - S.visit - (S.wrong ? 1 : 0)), i = S.j; save.jobs[i] = Math.max(save.jobs[i] || 0, s); persist();
  view.innerHTML = `<div class="one"><h2>${S.visit === 1 ? 'Sekali ukur, terus siap' : `Siap selepas ${S.visit} lawatan`}</h2><p class="form">${s} daripada 3 bintang. ${S.m.length} ukuran, ${S.wrong} silap pada angka akhir.</p><p>${s === 3 ? 'Designer boleh terus mendesign. Inilah standard untuk setiap rumah.' : 'Ulang kerja ini. Ukurannya bertukar, tetapi turutan LUKIS tetap sama.'}</p><div class="row"><button class="${s === 3 ? '' : 'go'}" id="re">Ulang kerja</button>${i < JOBS.length - 1 ? `<button class="${s === 3 ? 'go' : ''}" id="nx">Kerja seterusnya</button>` : ''}<button id="hm">Halaman utama</button></div></div>`;
  $('re').onclick = () => startJob(i); if ($('nx')) $('nx').onclick = () => startJob(i + 1); $('hm').onclick = home; scrollTo(0, 0);
}
function ask(el, q, res, next) {
  const end = (ok) => { res(ok); el.insertAdjacentHTML('beforeend', `<p><span class="${ok ? 'good' : 'bad'}">${ok ? 'Betul.' : `Belum tepat. Jawapan: ${q.o ? q.o[0] : q.a + ' ' + q.u}.`}</span> ${q.w}</p><button class="go" id="nq">Teruskan</button>`); $('nq').onclick = next; $('nq').focus(); };
  if (q.o) { el.innerHTML = `<div class="acts">${shuffle(q.o).map(t => `<button>${t}</button>`).join('')}</div><br>`; el.querySelectorAll('button').forEach(b => b.onclick = () => { el.querySelectorAll('button').forEach(x => x.disabled = true); b.style.borderWidth = '3px'; end(b.textContent === q.o[0]); }); }
  else { el.innerHTML = `<form class="ans"><label>Jawapan (${q.u})<input id="an" inputmode="numeric" autocomplete="off"></label><button>Semak</button></form>`; const f = el.firstChild; $('an').focus({ preventScroll: true }); f.onsubmit = e => { e.preventDefault(); const v = $('an').value.trim().replace(/\s|mm/g, ''); if (!v || isNaN(v) || $('an').disabled) return; $('an').disabled = true; f.lastChild.hidden = true; end(Math.abs(v - q.a) <= 1); }; }
}
function drill(i) {
  const D = DRILLS[i]; let n = 0, ok = 0; S = null; screen('drill', D.t);
  const next = () => { if (n === 5) { save.drills[i] = Math.max(save.drills[i] || 0, ok); persist(); view.innerHTML = `<div class="one"><h2>${ok} daripada 5 betul</h2><p class="form">${D.f}</p><p>${ok === 5 ? 'Formula ini dah melekat.' : 'Baca formula sekali lagi dan ulang sampai lima betul.'}</p><div class="row"><button class="${ok < 5 ? 'go' : ''}" id="re">Ulang</button>${i < DRILLS.length - 1 ? `<button class="${ok < 5 ? '' : 'go'}" id="nx">Latihan seterusnya</button>` : ''}<button id="hm">Halaman utama</button></div></div>`; $('re').onclick = () => drill(i); if ($('nx')) $('nx').onclick = () => drill(i + 1); $('hm').onclick = home; return; }
    const q = D.gen(); n++; view.innerHTML = `<div class="one"><p class="form">${D.f}</p>${n === 1 ? `<p>${D.why}</p>` : ''}<h3>Soalan ${n} daripada 5. ${q.q}</h3><div class="pic">${q.p}</div><div id="qa"></div></div>`; ask($('qa'), q, r => { if (r) ok++; }, next); };
  next();
}

/* ---------- Kad tapak ---------- */
const NW = () => ({ n: '', x: ['', '', ''], y: ['', '', ''], s: '' }), num = a => a.map(v => parseFloat(v)).filter(v => v > 0);
function wallRes(w) { const x = num(w.x), y = num(w.y), p = num(String(w.s).split(/[+,\s]+/)), t = p.reduce((a, b) => a + b, 0), o = [];
  if (x.length) o.push(`Lebar design ${Math.min(...x)} mm (${x.length}/3 bacaan, beza ${Math.max(...x) - Math.min(...x)})`); if (y.length) o.push(`Tinggi design ${Math.min(...y)} mm (${y.length}/3 bacaan, beza ${Math.max(...y) - Math.min(...y)})`);
  if (p.length > 1 && x.length) { const d = Math.min(...x.map(v => Math.abs(v - t))); o.push(d <= 3 ? `Pecahan ${t} mm, sepadan` : `Pecahan ${t} mm, beza ${d} mm. Ukur semula`); } return o; }
function site() {
  S = null; screen('site', 'Kad tapak sebenar'); if (!save.walls.length) save.walls.push(NW());
  view.innerHTML = `<p>Buka di rumah pelanggan dan tanda satu per satu. Tanda serta ukuran disimpan dalam pelayar telefon ini sahaja, jadi salin dan hantar sebelum balik. Jika syarikat ada borang sendiri, ikut borang itu dahulu.</p><div class="row"><button class="go" id="copy">Salin laporan</button><button id="reset">Kosongkan untuk rumah baharu</button></div><p id="cmsg" role="status" style="margin-top:10px"></p><textarea id="ctext" rows="8" hidden readonly aria-label="Laporan"></textarea>
  <div class="site"><div class="box"><h3>Ukuran dinding</h3><div id="walls"></div><button id="addw">Tambah dinding</button><label for="note" style="margin-top:14px">Catatan</label><textarea id="note" rows="4">${esc(save.note)}</textarea></div>${SITE.map(([t, l], i) => `<div class="box tick"><h3>${t}</h3>${l.map((x, k) => `<label><input type="checkbox" id="t${i}-${k}" ${save.tick[i + '-' + k] ? 'checked' : ''}>${x}</label>`).join('')}</div>`).join('')}</div>`;
  view.querySelectorAll('[type=checkbox]').forEach(c => c.onchange = () => { save.tick[c.id.slice(1)] = c.checked; persist(); });
  $('note').oninput = e => { save.note = e.target.value; persist(); };
  const F = [['x', 'Lebar', ['bawah', 'tengah', 'atas']], ['y', 'Tinggi', ['kiri', 'tengah', 'kanan']]];
  const walls = () => { $('walls').innerHTML = save.walls.map((w, i) => `<div class="wall"><label>Nama dinding<input id="w${i}n" data-i="${i}" data-k="n" value="${esc(w.n)}" placeholder="Dinding ${'ABCDEFGH'[i] || i + 1}"></label>${F.map(([k, n, l]) => `<div class="g3">${l.map((t, q) => `<label>${n} ${t}<input id="w${i}${k}${q}" data-i="${i}" data-k="${k}" data-q="${q}" inputmode="numeric" value="${esc(w[k][q])}"></label>`).join('')}</div>`).join('')}<label>Pecahan kiri + bukaan + kanan<input id="w${i}s" data-i="${i}" data-k="s" value="${esc(w.s)}" placeholder="640 + 900 + 1460"></label><p id="w${i}r" class="good" style="margin:8px 0 0"></p></div>`).join('');
    save.walls.forEach((w, i) => $(`w${i}r`).textContent = wallRes(w).join('. '));
    $('walls').querySelectorAll('input').forEach(e => e.oninput = () => { const w = save.walls[e.dataset.i], k = e.dataset.k; e.dataset.q ? w[k][e.dataset.q] = e.value : w[k] = e.value; $(`w${e.dataset.i}r`).textContent = wallRes(w).join('. '); persist(); }); };
  walls(); $('addw').onclick = () => { save.walls.push(NW()); persist(); walls(); };
  $('copy').onclick = async () => { const t = ['LAPORAN SITE MEASUREMENT', new Date().toLocaleDateString('ms-MY'), '', ...save.walls.flatMap((w, i) => [`${w.n || 'Dinding ' + ('ABCDEFGH'[i] || i + 1)}`, `Lebar bawah/tengah/atas: ${w.x.map(v => v || '-').join(' / ')}`, `Tinggi kiri/tengah/kanan: ${w.y.map(v => v || '-').join(' / ')}`, ...(w.s ? ['Pecahan: ' + w.s] : []), ...wallRes(w), '']), ...(save.note ? ['Catatan: ' + save.note, ''] : []), 'BELUM DITANDA:', ...(SITE.flatMap(([, l], i) => l.filter((_, k) => !save.tick[i + '-' + k]).map(x => '- ' + x)))]; if (t[t.length - 1] === 'BELUM DITANDA:') t[t.length - 1] = 'Semua senarai semak siap.';
    try { await navigator.clipboard.writeText(t.join('\n')); $('cmsg').textContent = 'Laporan disalin. Tampal dalam WhatsApp atau e-mel.'; } catch (e) { $('ctext').hidden = false; $('ctext').value = t.join('\n'); $('ctext').select(); $('cmsg').textContent = 'Tak dapat salin automatik. Salin teks di bawah.'; } };
  $('reset').onclick = e => { if (e.target.dataset.s) { save.tick = {}; save.walls = []; save.note = ''; persist(); site(); } else { e.target.dataset.s = 1; e.target.textContent = 'Tekan lagi untuk padam semua'; } };
}
$('back').onclick = home; $('toSite').onclick = site;
const ro = new ResizeObserver(() => { if (where === 'home') drawHero(); else if (S && S.st === 'work' && $('stage')) paint(); }); ro.observe(document.body);
const boot = d => { if (d && d.where === 'job' && d.S) { S = d.S; job(); } else if (d && d.where === 'site') site(); else home(); };
window.claude?.hot?.ready ? window.claude.hot.ready(boot) : boot(window.claude?.hot?.data);
