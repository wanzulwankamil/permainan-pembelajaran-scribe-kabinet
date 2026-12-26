const $ = id => document.getElementById(id), pic = $('pic'), panel = $('panel');
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), sum = a => a.reduce((x, y) => x + y, 0);
const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1));[a[i], a[j]] = [a[j], a[i]]; } return a; };
const KEY = 'jaguh-dapur-1';
let save = { stars: {}, all: 0, exam: 0, me: 1620, studio: null };
try { save = { ...save, ...JSON.parse(localStorage.getItem(KEY) || '{}') }; } catch (e) { }
const persist = () => { try { localStorage.setItem(KEY, JSON.stringify(save)); } catch (e) { } };
const starSvg = on => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.6 7.100.8-5.300 4.800 1.500 7.100L12 17.700l-6.300 3.600 1.500-7.100L1.900 9.400 9 8.600z" fill="${on ? '#ff7038' : 'none'}" stroke="${on ? '#ff7038' : 'currentColor'}" stroke-width="1.500"/></svg>`;
const stars = (n, big) => `<span class="stars ${big ? 'big' : ''}" role="img" aria-label="${n} daripada 3 bintang">${[1, 2, 3].map(i => starSvg(i <= n)).join('')}</span>`;

/* ---------- Alat lukis: semua koordinat dalam mm, u = mm bagi setiap piksel ---------- */
const C = { wall: '#ffd2bd', wall2: '#f8bfa5', floor: '#d98f73', cab: '#7a2f66', cabD: '#5b1f4b', edge: '#a85a92', top: '#fff4ea', topD: '#dcc3b6', steel: '#cdd3d8', steelD: '#8d979f', ink: '#2b0f25', hot: '#ff7038', red: '#b8261a', blue: '#17638a', skin: '#c98a63', cloth: '#f2b632', clothD: '#cf9317', pants: '#2f4a63', white: '#ffffff' };
let u = 5, VB = [3000, 2000];
const r = (x, y, w, h, f, e = '') => `<rect x="${x}" y="${y}" width="${Math.max(0, w)}" height="${Math.max(0, h)}" fill="${f}" ${e}/>`;
const ln = (x1, y1, x2, y2, c = C.ink, w = 2, e = '') => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${w * u}" ${e}/>`;
const tx = (x, y, s, o = {}) => { const z = (o.z || 14) * u; return `<text x="${x}" y="${y + z * .36}" font-size="${z}" text-anchor="${o.a || 'middle'}" fill="${o.c || C.ink}" ${o.halo ? `stroke="${o.halo}" stroke-width="${4 * u}" paint-order="stroke" stroke-linejoin="round"` : ''} ${o.r ? `transform="rotate(${o.r} ${x} ${y})"` : ''}>${s}</text>`; };
const tag = (x, y, s, o = {}) => { const z = 14 * u, w = s.length * z * .56 + 14 * u, X = clamp(x, w / 2 + 3 * u, VB[0] - w / 2 - 3 * u); return r(X - w / 2, y - 12 * u, w, 24 * u, o.f || C.ink, `rx="${6 * u}"`) + tx(X, y, s, { c: o.c || '#fff' }); };
function dim(x1, y1, x2, y2, s, o = {}) { // garis ukur dengan hujung serong
  const c = o.c || C.red, k = 5 * u, v = x1 === x2, t = (x, y) => ln(x - k, y + k, x + k, y - k, c, 2);
  return ln(x1, y1, x2, y2, c, 1.5) + t(x1, y1) + t(x2, y2) + tag(v ? x1 + (o.dx || 0) * u : (x1 + x2) / 2, v ? (y1 + y2) / 2 : y1 + (o.dy || 0) * u, s, { f: c });
}
const frame = (w, h) => { VB = [w, h]; u = w / Math.max(280, pic.parentNode.clientWidth || 700); pic.setAttribute('viewBox', `0 0 ${w} ${h}`); };
// Muka kabinet dari depan
function cab(x, y, w, h, t, o = {}) {
  const g = 6, F = (a, b, c, d) => r(a + g, b + g, c - 2 * g, d - 2 * g, o.f || C.cab, 'rx="6"') + r(a + g, b + g, c - 2 * g, 14, C.edge, 'opacity=".55"');
  const hv = (a, b) => r(a - 8, b, 16, 130, C.top, 'rx="8"'), hh = (a, b, L = 170) => r(a - L / 2, b, L, 16, C.top, 'rx="8"');
  let s = r(x, y, w, h, C.cabD);
  const up = o.up, hy = up ? y + h - 175 : y + 45;
  if (t === 'laci') { const a = [.2, .33, .47]; let Y = y; for (const k of a) { s += F(x, Y, w, h * k) + hh(x + w / 2, Y + 36, Math.min(220, w * .45)); Y += h * k; } }
  else if (t === 'pintu1' || t === 'tarik') s += F(x, y, w, h) + (t === 'tarik' ? hh(x + w / 2, y + 40, Math.min(140, w * .5)) : hv(x + w - 50, hy));
  else s += F(x, y, w / 2, h) + F(x + w / 2, y, w / 2, h) + hv(x + w / 2 - 45, hy) + hv(x + w / 2 + 45, hy);
  return s;
}
const hob = (cx, y, side) => r(cx - 300, y - 22, 600, 22, C.ink, 'rx="6"') + [-150, 150].map(d => r(cx + d - 85, y - 44, 170, 14, '#555')).join('') + r(cx - 260, y - 214, 220, 170, C.steel, 'rx="14"') + r(cx - 260, y - 214, 60, 170, '#fff', 'rx="14" opacity=".5"') + r(cx - 275, y - 228, 250, 18, C.steelD, 'rx="8"') + r(cx - 162, y - 246, 26, 20, C.ink, 'rx="6"');
const tap = (cx, y) => `<path d="M${cx} ${y}v-230a75 75 0 0 1 150 0v35" fill="none" stroke="${C.steelD}" stroke-width="26" stroke-linecap="round"/>` + r(cx - 30, y - 34, 60, 34, C.steelD, 'rx="8"');
const hoodF = (cx, y, w = 800) => `<path d="M${cx - w / 2} ${y}h${w}v-70l-${w / 2 - 130} -170h-260l-${w / 2 - 130} 170z" fill="${C.steel}"/>` + r(cx - w / 2, y - 26, w, 26, C.steelD);
// Orang dari sisi (muka ke kanan) atau dari depan
function person(x, F, h, o = {}) {
  const Y = k => F - h * k, w = h * .055, L = (p, c, k) => `<path d="M${p.map(a => a.join(' ')).join('L')}" fill="none" stroke="${c}" stroke-width="${k}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const sh = h * .82, hd = o.hand ?? h * .56;
  if (o.front) return L([[x - w, Y(.48)], [x - w, Y(.055)]], C.pants, h * .085) + L([[x + w, Y(.48)], [x + w, Y(.055)]], C.pants, h * .085) + r(x - w * 2, Y(.028), w * 1.900, h * .028, C.ink, 'rx="12"') + r(x + w * .1, Y(.028), w * 1.900, h * .028, C.ink, 'rx="12"')
    + `<path d="M${x - h * .105} ${Y(.8)}q${h * .105} -${h * .05} ${h * .21} 0l${h * .015} ${h * .45}h-${h * .24}z" fill="${C.cloth}"/>` + L([[x - h * .1, Y(.79)], [x - h * .15, Y(.63)], [x - h * .13, F - hd]], C.clothD, h * .05) + L([[x + h * .1, Y(.79)], [x + h * .15, Y(.63)], [x + h * .13, F - hd]], C.clothD, h * .05)
    + [-1, 1].map(k => `<circle cx="${x + k * h * .13}" cy="${F - hd + h * .03}" r="${h * .025}" fill="${C.skin}"/>`).join('')
    + (o.male ? r(x - h * .02, Y(.89), h * .04, h * .075, C.skin) + `<ellipse cx="${x}" cy="${Y(.95)}" rx="${h * .05}" ry="${h * .05}" fill="${C.ink}"/>` : `<path d="M${x - h * .09} ${Y(.79)}q-${h * .01} -${h * .21} ${h * .09} -${h * .21}t${h * .09} ${h * .21}q-${h * .09} ${h * .08} -${h * .18} 0z" fill="${C.hot}"/>`) + `<ellipse cx="${x}" cy="${Y(.925)}" rx="${h * .043}" ry="${h * .052}" fill="${C.skin}"/>`
    + [-1, 1].map(k => `<circle cx="${x + k * h * .017}" cy="${Y(.93)}" r="${h * .005}" fill="${C.ink}"/>`).join('') + `<path d="M${x - h * .014} ${Y(.902)}q${h * .014} ${h * .014} ${h * .028} 0" stroke="${C.ink}" stroke-width="7" fill="none"/>`;
  return L([[x - 10, Y(.5)], [x + 6, Y(.27)], [x - 14, Y(.055)]], C.pants, h * .09) + `<path d="M${x - h * .05} ${F}v-${h * .035}h${h * .09}q${h * .05} 0 ${h * .055} ${h * .035}z" fill="${C.ink}"/>`
    + `<path d="M${x - h * .06} ${Y(.8)}q${h * .06} -${h * .05} ${h * .12} 0l${h * .012} ${h * .42}h-${h * .15}z" fill="${C.cloth}"/>`
    + (o.male ? r(x - h * .02, Y(.9), h * .045, h * .09, C.skin) + `<ellipse cx="${x + h * .012}" cy="${Y(.935)}" rx="${h * .05}" ry="${h * .065}" fill="${C.ink}"/><ellipse cx="${x + h * .03}" cy="${Y(.922)}" rx="${h * .034}" ry="${h * .045}" fill="${C.skin}"/>` : `<path d="M${x - h * .068} ${Y(.75)}q-${h * .02} -${h * .25} ${h * .075} -${h * .25}q${h * .06} 0 ${h * .055} ${h * .07}l-${h * .01} ${h * .13}q-${h * .06} ${h * .09} -${h * .12} ${h * .05}z" fill="${C.hot}"/>`) + `<path d="M${x + h * .03} ${Y(.968)}q${h * .035} ${h * .01} ${h * .037} ${h * .035}l${h * .012} ${h * .018}l-${h * .012} ${h * .006}q0 ${h * .035} -${h * .037} ${h * .03}z" fill="${C.skin}"/><circle cx="${x + h * .048}" cy="${Y(.935)}" r="${h * .005}" fill="${C.ink}"/>`
    + L([[x, sh ? F - sh + h * .03 : 0], [x + h * .02, Y(.63)], [x + h * .2, F - hd]], C.clothD, h * .052) + `<circle cx="${x + h * .215}" cy="${F - hd}" r="${h * .027}" fill="${C.skin}"/>`;
}

/* ---------- Enjin tugasan: init, draw, ui, checks, solve ---------- */
const ck = (ok, t, w) => ({ ok: !!ok, t, w });
const E = {};
const LAB = { top: ['Tinggi table top', 700, 1050, 10], gap: ['Table top ke kabinet atas', 350, 850, 10], hood: ['Permukaan dapur ke hood', 450, 950, 10], kick: ['Tinggi kickboard', 40, 200, 10], oven: ['Dasar oven dari lantai', 200, 1400, 10], micro: ['Dasar microwave dari lantai', 600, 1700, 10] };
const slider = (k, v, L) => `<label for="s-${k}"><span class="sl"><span>${L[0]}</span><b id="v-${k}">${v} mm</b></span><input type="range" id="s-${k}" data-s="${k}" min="${L[1]}" max="${L[2]}" step="${L[3]}" value="${v}"></label>`;
const bindSl = (S, ch) => panel.querySelectorAll('[data-s]').forEach(e => e.oninput = () => { S[e.dataset.s] = +e.value; $('v-' + e.dataset.s).textContent = e.value + ' mm'; ch(); });

E.ergo = {
  init: t => { const g = RULE.top(t.client.h), has = k => t.ctl.includes(k); return { top: has('top') ? (Math.abs(850 - g) > 30 ? 850 : 950) : g, gap: has('gap') ? 700 : 550, hood: 550, kick: has('kick') ? 60 : 120, oven: 300, micro: 1500 }; },
  brief: t => `<p><b>${t.client.n}, ${t.client.h} mm.</b> ${t.tall ? 'Oven dan microwave duduk bersebelahan. Cari paras yang selamat untuk benda panas.' : t.hood ? 'Memasak setiap hari dengan dapur gas. Manual hood: 650 hingga 750 mm.' : 'Tukang masak utama rumah ini. Laraskan kabinet ikut badan, bukan ikut kebiasaan.'}</p>`,
  draw(S, t) {
    const h = t.client.h, W = 3300, H = 2560, F = 2430; frame(W, H); const Y = k => F - k; let s = r(0, 0, W, F, C.wall) + r(0, F, W, H - F, C.floor);
    if (t.tall) {
      const box = (x, w, n, b, bh) => r(x, Y(2250), w, 2150, C.cabD) + r(x + 8, Y(2242), w - 16, 2242 - b - bh - 8, C.cab, 'rx="6"') + r(x + 8, Y(b - 8), w - 16, b - 108, C.cab, 'rx="6"') + r(x + 14, Y(b + bh), w - 28, bh, C.steel, 'rx="10"') + r(x + 60, Y(b + bh - (n === 'Oven' ? 120 : 50)), w - (n === 'Oven' ? 120 : 210), bh - (n === 'Oven' ? 180 : 100), C.ink, 'rx="10"') + r(x + 20, Y(100), w - 40, 100, C.ink);
      s += box(1500, 600, 'Oven', S.oven, 595) + r(1590, Y(S.oven + 530), 420, 22, C.steelD, 'rx="10"') + box(2100, 600, 'Microwave', S.micro, 380) + tx(1800, Y(S.oven + 300), 'Oven', { c: '#fff' }) + tx(2330, Y(S.micro + 190), 'Micro', { c: '#fff' });
      s += person(900, F, h, { front: 1, hand: h * .6, male: t.client.m });
      for (const [k, n] of [[.45, ''], [.6, ''], [.82, 'Bahu']]) s += n ? ln(500, Y(h * k), 1500, Y(h * k), C.blue, 1.5, `stroke-dasharray="${6 * u} ${5 * u}"`) + tag(300, Y(h * k), `${n} ${Math.round(h * k)}`, { f: C.blue }) : '';
      return s + ln(500, Y(h * .63), 1500, Y(h * .63), C.blue, 1.5, `stroke-dasharray="${6 * u} ${5 * u}"`) + tag(300, Y(h * .63), `Siku ${RULE.elbow(h)}`, { f: C.blue }) + dim(1440, F, 1440, Y(S.oven), `${S.oven}`) + dim(2820, F, 2820, Y(S.micro), `${S.micro}`);
    }
    const X = 1950, wall = X + 600; s += r(wall, 0, W - wall, F, C.wall2);
    s += r(X + 30, Y(S.top - 20), 570, S.top - 20 - S.kick, C.cab, 'rx="4"') + r(X + 30, Y(S.top - 20), 18, S.top - 20 - S.kick, C.edge) + r(X + 90, Y(S.kick), 510, S.kick, C.cabD) + r(X, Y(S.top), 600, 24, C.top) + r(X, Y(S.top) + 24, 600, 10, C.topD);
    let under;
    if (t.hood) { s += r(X + 60, Y(S.top) - 24, 480, 24, C.ink, 'rx="6"') + r(X + 170, Y(S.top) - 194, 260, 160, C.steel, 'rx="12"') + r(X + 155, Y(S.top) - 208, 290, 18, C.steelD, 'rx="8"'); under = S.top + S.hood; s += `<path d="M${wall - 500} ${Y(under)}h500v-300h-260l-240 230z" fill="${C.steel}"/>` + r(wall - 260, 0, 260, Math.max(0, Y(under) - 300), C.steelD); }
    else { under = S.top + S.gap; s += r(wall - 330, Y(under + 700), 330, 700, C.cab, 'rx="4"') + r(wall - 330, Y(under + 700), 18, 700, C.edge) + [1, 2].map(k => r(wall - 306, Y(under + 350 * k - 0) + (k === 2 ? 0 : 0), 306, 14, C.top, 'opacity=".7"')).join('') + r(X + 180, Y(S.top) - 26, 330, 26, '#b5793f', 'rx="8"') + `<circle cx="${X + 330}" cy="${Y(S.top) - 66}" r="42" fill="#e23b26"/>`; }
    s += person(X - 170, F, h, { hand: S.top + 45, male: t.client.m });
    const g = (k, n, v) => ln(700, Y(k), X - 260, Y(k), C.blue, 1.5, `stroke-dasharray="${6 * u} ${5 * u}"`) + tag(480, Y(k), `${n} ${v}`, { f: C.blue });
    s += g(h * .63, 'Siku', RULE.elbow(h)) + tag(480, Y(h) - 0, `Tinggi ${h}`, { f: C.blue });
    if (t.ctl.includes('gap')) s += ln(X - 260, Y(RULE.reach(h)), wall, Y(RULE.reach(h)), C.blue, 1.5, `stroke-dasharray="${6 * u} ${5 * u}"`) + tag(900, Y(RULE.reach(h)), `Had capaian ${RULE.reach(h)}`, { f: C.blue });
    s += dim(wall + 140, F, wall + 140, Y(S.top), `${S.top}`, { dx: 10 }) + dim(wall + 140, Y(S.top), wall + 140, Y(under), `${under - S.top}`, { dx: 10 });
    if (t.ctl.includes('kick')) s += dim(X - 20, F, X - 20, Y(S.kick), `${S.kick}`, { dx: 34 });
    return s;
  },
  ui: (S, t) => t.ctl.map(k => slider(k, S[k], LAB[k])).join(''), bind: bindSl,
  checks(S, t) {
    const h = t.client.h, o = [], g = RULE.top(h), has = k => t.ctl.includes(k), inn = (v, a) => v >= a[0] && v <= a[1];
    if (has('top')) o.push(ck(Math.abs(S.top - g) <= RULE.topTol, 'Tinggi table top', `${h} ÷ 2 + 50 = ${g} mm, boleh lari 30 mm. Awak: ${S.top} mm, iaitu ${RULE.elbow(h) - S.top} mm di bawah siku.`));
    if (has('kick')) o.push(ck(inn(S.kick, RULE.kick), 'Ruang kaki', `Julat 100 hingga 150 mm. Awak: ${S.kick} mm.`));
    if (has('gap')) o.push(ck(inn(S.gap, RULE.gap), 'Jarak ke kabinet atas', `Julat 500 hingga 600 mm. Awak: ${S.gap} mm.`), ck(S.top + S.gap + 350 <= RULE.reach(h), 'Rak kedua boleh dicapai', `Rak kedua pada ${S.top + S.gap + 350} mm. Had capaian ${RULE.reach(h)} mm. Untuk orang rendah, guna jarak yang lebih kecil.`));
    if (has('hood')) o.push(ck(inn(S.hood, RULE.hood), 'Jarak hood', `Manual minta 650 hingga 750 mm. Awak: ${S.hood} mm. ${S.hood < 650 ? 'Terlalu rendah: risiko api dan kepala terhantuk.' : S.hood > 750 ? 'Terlalu tinggi: asap terlepas sebelum disedut.' : ''}`));
    if (has('oven')) o.push(ck(inn(S.oven, RULE.oven(h)), 'Dasar oven', `Untuk ${h} mm: ${RULE.oven(h).join(' hingga ')} mm. Awak: ${S.oven} mm.`));
    if (has('micro')) o.push(ck(inn(S.micro, RULE.micro(h)), 'Dasar microwave', `Antara ${RULE.micro(h).join(' dan ')} mm, supaya mangkuk panas kekal di bawah bahu. Awak: ${S.micro} mm.`));
    return o;
  },
  solve(S, t) { const h = t.client.h; Object.assign(S, { top: Math.round(RULE.top(h) / 10) * 10, gap: 500, hood: 700, kick: 120, oven: 780, micro: 950 }); }
};

/* ---------- Pelan ---------- */
const AP = [['P', 'Peti sejuk', 700, C.steel], ['S', 'Sinki', 800, '#bfe0ee'], ['D', 'Dapur', 750, '#5c5560']];
const segsOf = (S, t) => LAY[t.lay].segs.map(g => { const dep = g.dep || 600; return { ...g, dep, o: g.face ? [g.o[0], 600 + S.aisle + dep] : g.o }; });
const ptOf = (g, s, n) => [g.o[0] + g.d[0] * s + g.n[0] * n, g.o[1] + g.d[1] * s + g.n[1] * n];
const limits = (g, w) => [(g.c0 ? 600 : 0) + w / 2, g.len - (g.c1 ? 600 : 0) - w / 2];
function geo(S, t) {
  const G = segsOf(S, t), P = S.a.map((a, i) => ptOf(G[a.k], a.s, G[a.k].dep)), D = (i, j) => Math.round(Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]));
  const free = i => { const a = S.a[i], g = G[a.k], w = AP[i][2] / 2; let lo = 0, hi = g.len; S.a.forEach((b, j) => { if (j === i || b.k !== a.k) return; const e = AP[j][2] / 2; if (b.s < a.s) lo = Math.max(lo, b.s + e); else hi = Math.min(hi, b.s - e); }); return [a.s - w - lo, hi - a.s - w].sort((x, y) => y - x); };
  return { G, P, legs: [D(0, 1), D(1, 2), D(2, 0)], free: [free(0), free(1), free(2)] };
}
E.plan = {
  init: t => { const L = LAY[t.lay], q = { I: [[0, 4150], [0, 1200], [0, 2100]], L: [[0, 3300], [0, 1100], [0, 2000]], U: [[1, 2300], [1, 1100], [0, 1500]], G: [[0, 350], [0, 1200], [0, 2100]], P: [[1, 400], [0, 1000], [1, 1500]] }[t.lay]; return { a: q.map(([k, s]) => ({ k, s })), aisle: L.aisle ? 900 : 0, sel: 1 }; },
  brief: t => `<p>Seret <b>peti sejuk, sinki dan dapur</b> pada pelan, atau guna butang di bawah.${t.cooks === 2 ? ' Suami isteri memasak serentak.' : t.cooks ? ' Seorang sahaja memasak.' : ''}${t.want.includes('pipe') ? ' Titik biru ialah paip sedia ada.' : ''}</p>`,
  dragOn: 1,
  view: (S, t) => { const v = LAY[t.lay].vb, m = 260; return [v[0] + 2 * m, (LAY[t.lay].aisle ? 1200 + S.aisle + (t.lay === 'P' ? 300 : 0) + 200 : v[1]) + 2 * m, m]; },
  draw(S, t) {
    const [w, h, m] = this.view(S, t); frame(w, h); const g = geo(S, t), L = LAY[t.lay], rw = L.vb[0], rh = h - 2 * m; let s = r(0, 0, w, h, C.wall2) + `<g transform="translate(${m} ${m})">` + r(-90, -90, rw + 180, rh + 90, C.cabD) + r(0, 0, rw, rh + 260, '#f3d9c6');
    for (let x = 600; x < rw; x += 600) s += ln(x, 0, x, rh + 260, '#e6c3ab', 1); for (let y = 600; y < rh + 260; y += 600) s += ln(0, y, rw, y, '#e6c3ab', 1);
    const box = (G, a, b, n0, n1) => { const p = ptOf(G, a, n0), q = ptOf(G, b, n1); return [Math.min(p[0], q[0]), Math.min(p[1], q[1]), Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1])]; };
    g.G.forEach(G => { s += r(...box(G, 0, G.len, 0, G.dep), C.top, `stroke="${C.topD}" stroke-width="${2 * u}"`); });
    if (t.win) { const b = box(g.G[t.win.seg], t.win.a, t.win.b, -90, 0); s += r(...b, '#9fdcf5') + tx(b[0] + b[2] / 2, b[1] + 45, 'Tingkap', { z: 13 }); }
    if (t.want.includes('pipe')) { const p = ptOf(g.G[t.pipe.seg], t.pipe.s, 70); s += `<circle cx="${p[0]}" cy="${p[1]}" r="${8 * u}" fill="${C.blue}"/>`; }
    if (t.want.includes('tri')) { s += `<path d="M${g.P.map(p => p.join(' ')).join('L')}Z" fill="${C.hot}" fill-opacity=".16" stroke="${C.hot}" stroke-width="${2.5 * u}"/>`; }
    S.a.forEach((a, i) => { const G = g.G[a.k], W = AP[i][2], b = box(G, a.s - W / 2, a.s + W / 2, i ? 60 : 0, i ? 560 : G.dep + 60), cx = b[0] + b[2] / 2, cy = b[1] + b[3] / 2; s += r(...b, AP[i][3], `rx="40" stroke="${S.sel === i ? C.hot : C.ink}" stroke-width="${(S.sel === i ? 4 : 1.5) * u}"`); if (i === 2) s += [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(k => `<circle cx="${cx + k[0] * b[2] * .28}" cy="${cy + k[1] * b[3] * .3}" r="75" fill="none" stroke="#fff" stroke-width="14"/>`).join(''); if (i === 1) s += r(b[0] + 70, b[1] + 70, b[2] - 140, b[3] - 140, '#e9f6fb', 'rx="40"'); s += tag(cx + m, cy, AP[i][1].split(' ')[0]).replace(/x="([\d.-]+)"/g, (_, v) => `x="${v - m}"`); });
    if (t.want.includes('tri')) [[0, 1], [1, 2], [2, 0]].forEach(([i, j], k) => { const flat = 2 * Math.max(...g.legs) > sum(g.legs) - 60 && g.legs[k] === Math.max(...g.legs); s += tx((g.P[i][0] + g.P[j][0]) / 2, (g.P[i][1] + g.P[j][1]) / 2 + (flat ? 24 * u : 0), `${g.legs[k]}`, { c: C.red, halo: '#f3d9c6', z: 15 }); });
    if (L.aisle) s += dim(L.vb[0] / 2, 600, L.vb[0] / 2, 600 + S.aisle, `${S.aisle}`, { c: C.blue });
    return s + '</g>';
  },
  ui: (S, t) => `<span class="lab">Alat yang digerakkan</span><div class="chips">${AP.map((a, i) => `<button data-p="${i}" class="${S.sel === i ? 'on' : ''}" aria-pressed="${S.sel === i}">${a[1]}</button>`).join('')}</div><div class="chips"><button data-m="-50" aria-label="Gerak undur 50 mm">◄ 50</button><button data-m="50" aria-label="Gerak maju 50 mm">50 ►</button>${LAY[t.lay].segs.length > 1 ? '<button data-m="k">Tukar dinding</button>' : ''}</div>${LAY[t.lay].aisle ? slider('aisle', S.aisle, ['Laluan', 750, 1700, 50]) : ''}<div class="read" id="rd"></div>`,
  reads: (S, t) => { const g = geo(S, t); return [...(t.want.includes('tri') ? [['Jumlah segi tiga', sum(g.legs)]] : []), ...(t.want.some(x => ['sink', 'prep'].includes(x)) ? [['Kiri kanan sinki', g.free[1].join(' / ')]] : []), ...(t.want.includes('hob') ? [['Kiri kanan dapur', g.free[2].join(' / ')]] : []), ...(t.want.includes('fridge') ? [['Tepi peti sejuk', g.free[0][0]]] : [])]; },
  place(S, t, i, k, s) { const g = LAY[t.lay].segs[k], [a, b] = limits(g, AP[i][2]); S.a[i] = { k, s: clamp(Math.round(s / 50) * 50, a, b) }; },
  bind(S, ch, t, re) {
    bindSl(S, ch); panel.querySelectorAll('[data-p]').forEach(b => b.onclick = () => { S.sel = +b.dataset.p; re(); });
    panel.querySelectorAll('[data-m]').forEach(b => b.onclick = () => { const a = S.a[S.sel], n = LAY[t.lay].segs.length; if (b.dataset.m === 'k') this.place(S, t, S.sel, (a.k + 1) % n, a.s); else this.place(S, t, S.sel, a.k, a.s + +b.dataset.m); ch(); });
    const at = e => { const q = pic.getBoundingClientRect(), v = this.view(S, t); return [(e.clientX - q.left) * v[0] / q.width - v[2], (e.clientY - q.top) * v[1] / q.height - v[2]]; };
    const near = p => { let best = [1e9]; segsOf(S, t).forEach((g, k) => { const d = [p[0] - g.o[0], p[1] - g.o[1]], s = clamp(d[0] * g.d[0] + d[1] * g.d[1], 0, g.len), n = d[0] * g.n[0] + d[1] * g.n[1], q = ptOf(g, s, clamp(n, 0, g.dep)), e = Math.hypot(p[0] - q[0], p[1] - q[1]); if (e < best[0]) best = [e, k, s]; }); return best; };
        pic.onpointerdown = e => { const p = at(e), G = segsOf(S, t); let b = [600, -1]; S.a.forEach((a, i) => { const q = ptOf(G[a.k], a.s, 300), d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (d < b[0]) b = [d, i]; }); if (b[1] < 0) return; S.sel = b[1]; S.on = true; try { pic.setPointerCapture(e.pointerId); } catch (x) { } re(); };
    pic.onpointermove = e => { if (!S.on) return; const n = near(at(e)); this.place(S, t, S.sel, n[1], n[2]); ch(); };
    pic.onpointerup = pic.onpointercancel = () => { S.on = false; };
  },
  checks(S, t) {
    const g = geo(S, t), o = [], [P, K, D] = S.a, over = S.a.some((a, i) => S.a.some((b, j) => j > i && a.k === b.k && Math.abs(a.s - b.s) < (AP[i][2] + AP[j][2]) / 2));
    o.push(ck(!over, 'Tiada alat bertindih', over ? 'Dua alat berada di tempat yang sama. Alihkan salah satu.' : 'Semua ada tempat sendiri.'));
    const T = { tri: () => { const s = sum(g.legs), a = g.legs.every(x => x >= 1200 && x <= 2700); o.push(ck(a, 'Setiap sisi segi tiga', `1200 hingga 2700 mm. Awak: ${g.legs.join(', ')}.`), ck(s >= 4000 && s <= 7900, 'Jumlah segi tiga', `4000 hingga 7900 mm. Awak: ${s}.`)); },
      win: () => { const w = AP[2][2] / 2; o.push(ck(!(D.k === t.win.seg && D.s + w > t.win.a && D.s - w < t.win.b), 'Dapur jauh dari tingkap', 'Angin ganggu api, langsir berisiko dan hood tiada tempat.')); },
      pipe: () => o.push(ck(K.k === t.pipe.seg && Math.abs(K.s - t.pipe.s) <= 600, 'Sinki dekat paip', 'Dalam 600 mm dari titik paip sedia ada, pada dinding yang sama.')),
      prep: () => o.push(ck(g.free[1][0] >= 900, 'Meja sediaan 900 mm', `Perlu 900 mm bersambung di satu sisi sinki. Awak: ${g.free[1][0]} mm.`)),
      sink: () => o.push(ck(g.free[1][1] >= 450, 'Sisi kedua sinki', `Perlu 450 mm untuk pinggan. Awak: ${g.free[1][1]} mm.`)),
      hob: () => o.push(ck(g.free[2][0] >= 400 && g.free[2][1] >= 300, 'Tepi dapur', `Perlu 400 dan 300 mm. Awak: ${g.free[2].join(' dan ')} mm.`)),
      fridge: () => o.push(ck(g.free[0][0] >= 400, 'Tepi peti sejuk', `Perlu 400 mm di satu sisi. Awak: ${g.free[0][0]} mm.`)),
      order: () => o.push(ck((K.s - P.s) * (D.s - K.s) > 0, 'Turutan kerja', 'Sinki di tengah: peti sejuk, sinki, dapur.')),
      hobwall: () => o.push(ck(D.k === 0, 'Dapur di dinding', 'Dapur di island perlukan hood siling dan paip gas bawah lantai. Pelanggan ini tiada bajet untuk itu.')),
      over: () => o.push(ck(!(P.k !== D.k && Math.abs(P.s - D.s) < 500), 'Pintu tak bertentangan', 'Peti sejuk dan dapur jangan berhadapan tepat. Anjakkan sekurang-kurangnya 500 mm.')),
      aisle: () => { const q = t.cooks === 2 ? [1200, 1400] : [1050, 1200]; o.push(ck(S.aisle >= q[0] && S.aisle <= q[1], 'Lebar laluan', `${t.cooks === 2 ? 'Dua orang' : 'Seorang'}: ${q.join(' hingga ')} mm. Awak: ${S.aisle} mm.`)); } };
    t.want.forEach(k => T[k]()); return o;
  },
  solve(S, t) { if (S.aisle) S.aisle = 1200; const segs = LAY[t.lay].segs, spots = i => segs.flatMap((g, k) => { const [a, b] = limits(g, AP[i][2]), o = []; for (let s = a; s <= b; s += 150) o.push({ k, s: clamp(Math.round(s / 50) * 50, a, b) }); return o; }); const A = [0, 1, 2].map(spots); for (const s of A[1]) for (const d of A[2]) for (const p of A[0]) { S.a = [p, s, d]; if (this.checks(S, t).every(c => c.ok)) return true; } return false; }
};

/* ---------- Bahagi kabinet ---------- */
const RANGE = { pintu1: [300, 450], pintu2: [600, 900], laci: [400, 900], tarik: [150, 300], sinki: [800, 900], dapur: [600, 900] };
const rest = (S, t) => t.W - sum(S.m.map(m => m.w));
E.split = {
  init: t => ({ m: t.start.map(x => ({ ...x })), sel: 0 }),
  brief: t => `<p>Dinding <b>${t.W} mm</b>, ${t.walls === 2 ? 'dinding di kedua-dua hujung' : 'dinding di sebelah kiri sahaja'}. Penuhkan dengan kabinet, tinggalkan filler 30 hingga 80 mm di ${t.walls === 2 ? 'setiap hujung' : 'hujung dinding'}. Paling banyak <b>${t.kinds} lebar berbeza</b>.${t.usePipe ? ' Sinki mesti meliputi titik paip biru.' : ''}</p>`,
  draw(S, t) {
    const W = t.W, m = 120, H = 2620, F = 2330; frame(W + 2 * m, H); const rs = rest(S, t), f = Math.max(0, rs / t.walls), Y = k => F - k; let x = m + f, s = r(0, 0, W + 2 * m, F, C.wall) + r(0, F, W + 2 * m, H - F, C.floor) + r(0, 0, m, F, C.wall2) + (t.walls === 2 ? r(W + m, 0, m, F, C.wall2) : '');
    s += r(m, Y(850), W, 22, C.top); let col = [];
    if (rs > 0) { s += r(m, Y(828), f, 728, C.hot, 'opacity=".85"') + (t.walls === 2 ? r(m + W - f, Y(828), f, 728, C.hot, 'opacity=".85"') : ''); }
    S.m.forEach((c, i) => { const b = i === S.sel, bad = x + c.w > m + W + 1;
      s += `<g data-i="${i}" style="cursor:pointer">` + r(x, Y(100), c.w, 100, C.ink) + cab(x, Y(828), c.w, 728, c.t, bad ? { f: C.red } : {}); col.push([x, c.w, i]);
      if (c.t === 'dapur') s += hob(x + c.w / 2, Y(850)) + hoodF(x + c.w / 2, Y(1550), c.w) + r(x + c.w / 2 - 130, 80, 260, Y(1790) - 80, C.steel); else s += cab(x, Y(2200), c.w, 780, c.w > 450 ? 'pintu2' : 'pintu1', { up: 1 }); if (c.t === 'sinki') s += tap(x + c.w / 2, Y(850));
      if (b) s += r(x + 3 * u, Y(850), c.w - 6 * u, 850, 'none', `stroke="${C.hot}" stroke-width="${5 * u}"`); s += '</g>'; x += c.w; });
    if (t.usePipe) s += `<circle cx="${m + t.pipe}" cy="${Y(330)}" r="${9 * u}" fill="${C.blue}" stroke="#fff" stroke-width="${2 * u}"/>`;
    col.forEach(([a, w]) => { s += ln(a, F + 60, a, F + 150, C.ink, 1.5) + ln(a + w, F + 60, a + w, F + 150, C.ink, 1.5) + tx(a + w / 2, F + 120, `${w}`, { z: w / u < 34 ? 10 : 14 }); });
    return s;
  },
  ui(S, t) { const c = S.m[S.sel]; return `<div class="read"><div><b class="${rest(S, t) < 0 ? 'bad' : ''}">${rest(S, t)} mm</b>baki dinding</div><div><b>${(rest(S, t) / t.walls).toFixed(1).replace('.0', '')} mm</b>setiap filler</div><div><b>${new Set(S.m.map(m => m.w)).size}</b>jenis lebar</div></div>
    <span class="lab">Tambah kabinet</span><div class="chips">${Object.keys(TYPES).map(k => `<button data-add="${k}">+ ${TYPES[k]}</button>`).join('')}</div>
    ${c ? `<div class="step"><span><b style="text-align:left;display:block">${TYPES[c.t]}</b>Kabinet ${S.sel + 1} daripada ${S.m.length}</span><button data-w="-50" aria-label="Kecilkan 50 mm">−</button><b>${c.w}</b><button data-w="50" aria-label="Besarkan 50 mm">+</button></div><div class="chips"><button data-mv="-1">◄ Pindah</button><button data-mv="1">Pindah ►</button><button data-del="1">Buang</button><button data-nx="1">Pilih seterusnya</button></div>` : '<p>Tiada kabinet lagi. Tambah satu.</p>'}${S.un?.length ? '<div class="chips"><button data-un="1">Buat asal</button></div>' : ''}`; },
  bind(S, ch, t, re) {
    const mem = () => { (S.un ??= []).push(JSON.stringify([S.m, S.sel])); if (S.un.length > 40) S.un.shift(); }, on = (q, f) => panel.querySelectorAll(q).forEach(b => b.onclick = () => { f(b.dataset); re(); });
    on('[data-add]', d => { mem(); S.m.splice(S.sel + 1, 0, { t: d.add, w: { pintu1: 400, pintu2: 600, laci: 600, tarik: 300, sinki: 800, dapur: 800 }[d.add] }); S.sel = Math.min(S.sel + 1, S.m.length - 1); });
    on('[data-w]', d => { mem(); const c = S.m[S.sel]; c.w = clamp(c.w + +d.w, 150, 1200); });
    on('[data-mv]', d => { const j = S.sel + +d.mv; if (!S.m[j]) return; mem(); [S.m[S.sel], S.m[j]] = [S.m[j], S.m[S.sel]]; S.sel = j; });
    on('[data-del]', () => { mem(); S.m.splice(S.sel, 1); S.sel = Math.max(0, S.sel - 1); }); on('[data-nx]', () => { S.sel = (S.sel + 1) % S.m.length; });
    on('[data-un]', () => { [S.m, S.sel] = JSON.parse(S.un.pop()); });
    pic.onclick = e => { const g = e.target.closest?.('[data-i]'); if (g) { S.sel = +g.dataset.i; re(); } };
  },
  checks(S, t) {
    const o = [], f = rest(S, t) / t.walls, ix = k => S.m.map((m, i) => m.t === k ? i : -1).filter(i => i >= 0), si = ix('sinki'), da = ix('dapur'), la = ix('laci'), kinds = new Set(S.m.map(m => m.w)).size;
    o.push(ck(f >= 30 && f <= 80, 'Filler di dinding', f < 0 ? `Kabinet terlebih ${-rest(S, t)} mm daripada dinding.` : `Setiap filler ${f.toFixed(1).replace('.0', '')} mm. Sasaran 30 hingga 80 mm.`));
    o.push(ck(si.length === 1 && da.length === 1, 'Satu sinki, satu dapur', `Sekarang: ${si.length} sinki, ${da.length} dapur.`), ck(la.length > 0, 'Ada kabinet laci', 'Sekurang-kurangnya satu.'));
    const bad = S.m.filter(m => m.w < RANGE[m.t][0] || m.w > RANGE[m.t][1]); o.push(ck(!bad.length, 'Lebar pintu dan laci', bad.length ? bad.map(m => `${TYPES[m.t]} ${m.w}: patut ${RANGE[m.t].join(' hingga ')} mm`).join('. ') + '.' : 'Semua daun pintu 300 hingga 450 mm, tiada carcass lebih 900 mm.'));
    if (la.length && da.length) o.push(ck(la.some(i => da.some(j => Math.abs(i - j) === 1)), 'Laci sebelah dapur', 'Senduk dan periuk dicapai semasa memasak.'));
    if (si.length && da.length) { const a = Math.min(si[0], da[0]), b = Math.max(si[0], da[0]), g = sum(S.m.slice(a + 1, b).map(m => m.w)); o.push(ck(g >= t.sep, 'Jarak sinki ke dapur', `Perlu ${t.sep} mm untuk menyedia. Awak: ${g} mm.`)); }
    o.push(ck(kinds <= t.kinds, 'Jenis lebar', `Paling banyak ${t.kinds}. Awak guna ${kinds}: ${[...new Set(S.m.map(m => m.w))].sort((a, b) => a - b).join(', ') || 'tiada'}.`));
    if (t.usePipe && si.length) { const x = f + sum(S.m.slice(0, si[0]).map(m => m.w)); o.push(ck(t.pipe > x + 50 && t.pipe < x + S.m[si[0]].w - 50, 'Paip dalam kabinet sinki', `Paip pada ${t.pipe} mm. Kabinet sinki awak dari ${Math.round(x)} hingga ${Math.round(x + S.m[si[0]].w)} mm.`)); }
    return o;
  },
  solve(S, t) { S.m = t.sol.map(m => ({ ...m })); S.sel = 0; }
};

/* ---------- Laci ---------- */
E.stack = {
  init: t => ({ f: [234, 234], put: {}, sel: null }),
  fr: (S, t) => { const n = S.f.length + 1; return [...S.f, t.F - 3 * n - sum(S.f)]; },
  brief: t => `<p>Carcass tinggi <b>${t.F} mm</b>. Pilih bilangan laci, tetapkan tinggi muka, lalu letak setiap barang dalam lacinya. Ruang guna = muka − 45 mm.</p>`,
  draw(S, t) {
    const W = 1500, H = 1000, x = 90, w = 860, fr = this.fr(S, t); frame(W, H); let y = 110, s = r(0, 0, W, H, C.wall) + r(0, 900, W, 100, C.floor) + r(x - 30, y - 34, w + 60, 30, C.top) + r(x, y, w, t.F, C.cabD) + r(x + 30, y + t.F, w - 60, 70, C.ink), used = 0;
    const col = { sudu: '#cdd3d8', alat: '#b5793f', rempah: '#e23b26', bekas: '#9fdcf5', pinggan: '#ffffff', kuali: '#3b3540', sup: '#8d979f' };
    fr.forEach((f, i) => { const a = Math.max(0, f); s += `<g data-d="${i}" style="cursor:pointer">` + r(x + 16, y + 3, w - 32, a, C.cab, 'rx="8"') + r(x + 40, y + 30, w - 80, Math.max(0, a - 45), '#f9e3d6', 'rx="6"');
      const its = t.items.filter(k => S.put[k] === i), ww = (w - 120) / Math.max(1, its.length); its.forEach((k, j) => { const h = SI[k][1], ok = h <= a - 45; s += r(x + 60 + j * ww, y + 30 + a - 45 - h, ww - 20, h, col[k], `rx="14" ${ok ? '' : `stroke="${C.red}" stroke-width="${4 * u}"`}`); if (h / u > 13) s += tx(x + 50 + (j + .5) * ww, y + 30 + a - 45 - h / 2, SI[k][0].split(' ')[0], { z: 13, c: ['kuali', 'alat', 'rempah'].includes(k) ? '#fff' : C.ink }); });
      s += '</g>' + dim(x + w + 90, y + 3, x + w + 90, y + 3 + a, `${f}`, { dx: 6 }) + (a / u > 40 || W / u > 500 ? tx(x + w + 190 + 20 * u, y + a / 2, `guna ${Math.max(0, f - 45)}`, { a: 'start', z: 13 }) : ''); y += a + 3; });
    return s;
  },
  ui(S, t) { const fr = this.fr(S, t), n = fr.length; return `<div class="step"><span>Bilangan laci</span><button data-n="-1" aria-label="Kurang laci">−</button><b>${n}</b><button data-n="1" aria-label="Tambah laci">+</button></div>${fr.map((f, i) => i < n - 1 ? `<div class="step"><span>Laci ${i + 1}${i ? '' : ' (atas)'}</span><button data-f="${i},-5" aria-label="Rendahkan laci ${i + 1}">−</button><b>${f}</b><button data-f="${i},5" aria-label="Tinggikan laci ${i + 1}">+</button></div>` : `<div class="step"><span>Laci ${n} (bawah), ambil baki</span><i></i><b class="${f < 80 ? 'bad' : ''}">${f}</b><i></i></div>`).join('')}
    <span class="lab">${S.sel ? 'Sekarang pilih laci untuk ' + SI[S.sel][0].toLowerCase() : 'Pilih barang'}</span><div class="chips">${t.items.map(k => `<button data-it="${k}" class="${S.sel === k ? 'on' : S.put[k] != null ? 'put' : ''}">${SI[k][0]}, ${SI[k][1]} mm${S.put[k] != null ? ` → ${S.put[k] + 1}` : ''}</button>`).join('')}</div>${S.sel ? `<div class="chips">${fr.map((_, i) => `<button data-dr="${i}">Laci ${i + 1}</button>`).join('')}</div>` : ''}`; },
  bind(S, ch, t, re) {
    const on = (q, f) => panel.querySelectorAll(q).forEach(b => { b.onclick = () => { f(b.dataset); re(); }; });
    on('[data-n]', d => { const n = clamp(S.f.length + 1 + +d.n, 2, 5), h = Math.floor((t.F / n - 3) / 5) * 5; if (n === S.f.length + 1) return; S.f = Array(n - 1).fill(h); for (const k in S.put) if (S.put[k] >= n) delete S.put[k]; });
    panel.querySelectorAll('[data-f]').forEach(b => { const go = () => { const [i, d] = b.dataset.f.split(',').map(Number); S.f[i] = clamp(Math.round((S.f[i] + d) / 5) * 5, 80, 500); re(`[data-f="${b.dataset.f}"]`); }; b.onclick = go; });
    const put = i => { if (S.sel) { S.put[S.sel] = i; S.sel = t.items.find(k => S.put[k] == null) || null; re(); } };
    on('[data-it]', d => { S.sel = S.sel === d.it ? null : d.it; }); panel.querySelectorAll('[data-dr]').forEach(b => b.onclick = () => put(+b.dataset.dr)); pic.onclick = e => { const g = e.target.closest?.('[data-d]'); if (g) put(+g.dataset.d); };
  },
  checks(S, t) {
    const fr = this.fr(S, t), n = fr.length, o = [], L = i => `Laci ${i + 1}`, inn = fr.map((_, i) => t.items.filter(k => S.put[k] === i)), mis = t.items.filter(k => S.put[k] == null);
    o.push(ck(!mis.length, 'Semua barang ada laci', mis.length ? 'Belum diletak: ' + mis.map(k => SI[k][0].toLowerCase()).join(', ') + '.' : 'Lengkap.'));
    const no = t.items.filter(k => S.put[k] != null && SI[k][1] > fr[S.put[k]] - 45); o.push(ck(!no.length, 'Barang muat', no.length ? no.map(k => `${SI[k][0]} perlu muka ${SI[k][1] + 45} mm`).join('. ') + '.' : 'Semua muat dalam ruang guna.'));
    const air = fr.map((f, i) => [i, f - 45 - Math.max(0, ...inn[i].map(k => SI[k][1]))]).filter(a => a[1] > 90); o.push(ck(!air.length, 'Tiada ruang terbuang', air.length ? air.map(([i, a]) => `${L(i)} ada ${a} mm kosong di atas barang`).join('. ') + '. Had 90 mm.' : 'Setiap laci kurang 90 mm kosong.'));
    o.push(ck(S.put.sudu === 0, 'Sudu garfu paling atas', 'Paling kerap diambil, paling ringan.')); const hv = t.items.filter(k => ['kuali', 'sup'].includes(k)); if (hv.length) o.push(ck(hv.every(k => S.put[k] === n - 1), 'Yang berat paling bawah', 'Periuk dan kuali di laci bawah: stabil, dan tak diangkat tinggi.'));
    return o;
  },
  solve(S, t) { S.f = t.sol.slice(0, -1).map(x => x[1]); S.put = {}; t.sol.forEach((x, i) => S.put[x[0]] = i); S.sel = null; }
};

/* ---------- Simpan barang ---------- */
const accept = (k, t) => (t.kids && ITEMS[k][3] ? ITEMS[k][3] : ITEMS[k][1]).split(' ');
E.zone = {
  init: t => ({ put: {}, sel: t.items[0] }),
  brief: t => `<p>Pilih barang, kemudian tekan tempatnya pada gambar atau huruf di bawah.${t.kids ? ' <b>Rumah ini ada anak umur tiga tahun.</b>' : ''} Fikir: di mana guna, berapa kerap, berapa berat.</p>`,
  draw(S, t) {
    const W = 3900, H = 2560, F = 2380, Y = k => F - k; frame(W, H); let s = r(0, 0, W, F, C.wall) + r(0, F, W, H - F, C.floor) + r(30, Y(1850), 640, 1850, C.steel, 'rx="20"') + r(30, Y(1230), 640, 14, C.steelD) + r(590, Y(1700), 24, 380, C.steelD, 'rx="12"') + r(590, Y(1130), 24, 380, C.steelD, 'rx="12"') + tx(330, Y(1480), 'Peti sejuk', { z: 13 });
    s += r(700, Y(100), 3100, 100, C.ink) + r(1200, Y(862), 2620, 22, C.top) + hob(3100, Y(862)) + tap(1600, Y(862)) + hoodF(3100, Y(1560)) + r(2970, 0, 260, Y(1800), C.steel);
    for (const k in SLOTS) { const [L, , x, b, w, h] = SLOTS[k], n = Object.values(S.put).filter(v => v === k).length, y = Y(b + h); s += `<g data-z="${k}" style="cursor:pointer">` + r(x, y, w, h, C.cabD) + r(x + 8, y + 8, w - 16, h - 16, n ? '#a14588' : C.cab, 'rx="10"') + r(x + w / 2 - 60, k[0] === 'u' ? y + h - 40 : y + 24, 120, 14, C.top, 'rx="7"') + tx(x + w / 2, y + h / 2 + (h < 200 ? 20 : 0), L + (n ? ` · ${n}` : ''), { c: '#fff', z: 16 }) + '</g>'; }
    const h = 1600; return s + (t.kids ? '' : '');
  },
  ui: (S, t) => `<div class="chips">${t.items.map(k => `<button data-it="${k}" class="${S.sel === k ? 'on' : S.put[k] ? 'put' : ''}">${ITEMS[k][0]}${S.put[k] ? ` → ${SLOTS[S.put[k]][0]}` : ''}</button>`).join('')}</div><span class="lab">${S.sel ? 'Letak ' + ITEMS[S.sel][0].toLowerCase() + ' di' : 'Semua sudah ada tempat'}</span><div class="chips">${Object.keys(SLOTS).map(k => `<button data-to="${k}" ${S.sel ? '' : 'disabled'}><b>${SLOTS[k][0]}</b> ${SLOTS[k][1]}</button>`).join('')}</div>`,
  bind(S, ch, t, re) {
    const put = z => { if (!S.sel) return; S.put[S.sel] = z; S.sel = t.items.find(k => !S.put[k]) || null; re(); };
    panel.querySelectorAll('[data-it]').forEach(b => b.onclick = () => { S.sel = b.dataset.it; re(); }); panel.querySelectorAll('[data-to]').forEach(b => b.onclick = () => put(b.dataset.to)); pic.onclick = e => { const g = e.target.closest?.('[data-z]'); if (g) put(g.dataset.z); };
  },
  checks: (S, t) => t.items.map(k => ck(accept(k, t).includes(S.put[k]), ITEMS[k][0], `${S.put[k] ? 'Awak letak di ' + SLOTS[S.put[k]][0] + '. ' : 'Belum diletak. '}${t.kids && ITEMS[k][4] || ITEMS[k][2]}`)),
  solve(S, t) { t.items.forEach(k => S.put[k] = accept(k, t)[0]); S.sel = null; }
};

/* ---------- Papan ---------- */
function pack(mods, D, H, shelf = mods.map(() => true)) { // potong jalur sepanjang 2440, kemudian isi setiap jalur dengan bahagian paling panjang dulu
  const { t, kerf: K } = RULE, UL = 2420, UW = 1200, strips = (list, h) => { const o = []; list.sort((a, b) => b[0] - a[0]).forEach(([l, k]) => { let s = o.find(q => q.x + l <= UL); if (!s) o.push(s = { x: 0, h, p: [] }); s.p.push([s.x, l, k]); s.x += l + K; }); return o; };
  const A = strips(mods.flatMap((w, i) => [[H, 'Sisi'], [H, 'Sisi'], [w - 2 * t, 'Dasar'], ...(shelf[i] ? [[w - 2 * t - 2, 'Rak']] : [])]), D), B = strips(mods.flatMap(w => [[w - 2 * t, 'Palang'], [w - 2 * t, 'Palang']]), 100), sh = [];
  while (A.length || B.length) { const s = { y: 0, r: [] }; for (const Q of [A, B]) while (Q.length && s.y + Q[0].h <= UW) { const q = Q.shift(); q.y = s.y; s.r.push(q); s.y += q.h + K; } sh.push(s); if (sh.length > 40) break; }
  const area = sum(mods.map((w, i) => 2 * H * D + (w - 2 * t) * D + (shelf[i] ? (w - 2 * t - 2) * (D - 20) : 0) + 2 * (w - 2 * t) * 100)); return { sh, n: sh.length, y: area / (sh.length * 2440 * 1220) };
}
const nestTop = S => S.H + RULE.base + RULE.topT;
E.nest = {
  init(t) { const g = RULE.top(t.client.h); t.best = 99; for (let D = 540; D <= 620; D += 2) for (let H = 600; H <= 860; H += 5) if (Math.abs(H + 120 - g) <= 30) t.best = Math.min(t.best, pack(t.mods, D, H).n); return { D: 600, H: 850 }; },
  brief: t => `<p>${t.own ? 'Kabinet daripada pembahagian awak: ' : 'Kabinet: '}<b>${t.mods.join(', ')} mm</b>. Pelanggan ${t.client.n}, ${t.client.h} mm. Base 100 mm, table top 20 mm. Cari carcass yang jimat papan tapi masih betul untuk dia.</p>`,
  draw(S, t) {
    const p = pack(t.mods, S.D, S.H), c = p.n > 3 || (pic.parentNode.clientWidth < 500 && p.n > 1) ? 2 : Math.min(2, p.n), g = 90, rows = Math.ceil(p.n / c), fw = c * (2440 + g) + g, lb = Math.max(110, 24 * fw / Math.max(280, pic.parentNode.clientWidth)); frame(fw, rows * (1220 + lb) + g); let s = r(0, 0, VB[0], VB[1], C.wall); const F = { Sisi: C.cab, Dasar: '#17638a', Rak: '#c06a2c', Palang: C.ink };
    p.sh.forEach((q, i) => { const X = g + (i % c) * (2440 + g), Y = lb + Math.floor(i / c) * (1220 + lb); s += tx(X, Y - lb / 2, `Papan ${i + 1}`, { a: 'start', z: 13 }) + r(X, Y, 2440, 1220, '#f2c9a0', `stroke="${C.ink}" stroke-width="${1.5 * u}"`); q.r.forEach(k => k.p.forEach(([x, l, n]) => { s += r(X + 10 + x, Y + 10 + k.y, l, k.h, F[n], 'rx="4"'); if (k.h > 200 && l / u > n.length * 9) s += tx(X + 10 + x + l / 2, Y + 10 + k.y + k.h / 2 - 9 * u, n, { c: '#fff', z: 13 }) + tx(X + 10 + x + l / 2, Y + 10 + k.y + k.h / 2 + 8 * u, `${l}`, { c: '#fff', z: 13 }); })); });
    return s;
  },
  ui: S => slider('D', S.D, ['Dalam carcass', 480, 620, 2]) + slider('H', S.H, ['Tinggi carcass', 600, 860, 5]) + '<div class="read" id="rd"></div>', bind: bindSl,
  reads: (S, t) => { const p = pack(t.mods, S.D, S.H); return [['Papan', p.n], ['Guna papan', Math.round(p.y * 100) + '%'], ['Tinggi table top', nestTop(S)]]; },
  checks(S, t) { const p = pack(t.mods, S.D, S.H), g = RULE.top(t.client.h); return [ck(p.n <= t.best, 'Bilangan papan', p.n <= t.best ? `${p.n} papan, paling sikit untuk syarat ini.` : `Awak guna ${p.n}, boleh jadi ${t.best}. ${S.D > 598 ? 'Dua jalur tak muat bila dalam melebihi 598 mm.' : S.D > 548 ? 'Cuba 548 ke bawah supaya palang masuk dalam baki jalur.' : 'Laraskan tinggi carcass supaya lebih banyak bahagian muat sejalur.'}`), ck(S.D >= 540, 'Dalam yang berfungsi', `Minimum 540 mm untuk rel 500, sinki dan paip. Awak: ${S.D} mm.`), ck(Math.abs(nestTop(S) - g) <= 30, 'Tinggi untuk pelanggan', `${S.H} + 100 + 20 = ${nestTop(S)} mm. Sasaran ${g} mm, boleh lari 30 mm.`)]; },
  solve(S, t) { const g = RULE.top(t.client.h); for (let D = 598; D >= 540; D -= 2) for (let H = 600; H <= 860; H += 5) if (Math.abs(H + 120 - g) <= 30 && pack(t.mods, D, H).n <= t.best) { S.D = D; S.H = H; return; } }
};

/* ---------- Kiraan ---------- */
const FIG = {
  pintu({ W, H }) { frame(1500, 1150); const x = (1500 - W) / 2; return r(0, 0, 1500, 1150, C.wall) + r(0, 1020, 1500, 130, C.floor) + r(x + 30, 200 + H, W - 60, 1020 - 200 - H, C.ink) + cab(x, 200, W, H, 'pintu2') + dim(x, 120, x + W, 120, `${W}`) + dim(x - 110, 200, x - 110, 200 + H, `${H}`) + tag(750, 200 + H * .62, 'celah 3', { f: C.blue }); },
  tinggi({ h }) { frame(2400, 2640); const x = 1100, y = 2560 - h - 40, n = h <= 1600 ? 0 : 0; return r(0, 0, 2400, 2560, C.wall) + r(0, 2560, 2400, 80, C.floor) + cab(x, y, 450, h, 'pintu1') + person(700, 2560, 1600, { front: 1 }) + dim(x + 640, y, x + 640, y + h, `${h}`) + dim(x, y - 40 < 120 ? y + 160 : y - 90, x + 450, y - 40 < 120 ? y + 160 : y - 90, '450'); },
  laci({ W }) { frame(1400, 900); const x = (1400 - W) / 2; return r(0, 0, 1400, 900, C.wall) + r(x, 220, W, 420, C.cab) + r(x + 16, 236, W - 32, 388, '#f9e3d6') + r(x + 16, 420, 13, 60, C.steelD) + r(x + W - 29, 420, 13, 60, C.steelD) + r(x + 29, 330, W - 58, 230, '#b5793f') + r(x + 45, 330, W - 90, 214, '#f3d3ae') + dim(x, 150, x + W, 150, `${W}`) + dim(x + 16, 720, x + W - 16, 720, 'bukaan = ?') + dim(x + 29, 445, x + W - 29, 445, 'kotak = ?', { c: C.blue }) + tx(700, 830, 'Pandangan dari depan, muka laci ditanggalkan', { z: 13 }); },
  muka({ n, H }) { frame(1400, 1000); let s = r(0, 0, 1400, 1000, C.wall) + r(0, 900, 1400, 100, C.floor) + r(300, 110, 700, H, C.cabD) + r(330, 110 + H, 640, 70, C.ink); const h = H / n; for (let i = 0; i < n; i++) s += r(306, 110 + i * h + 1.5, 688, h - 3, C.cab, 'rx="8"') + r(550, 110 + i * h + 40, 200, 16, C.top, 'rx="8"'); return s + dim(1090, 110, 1090, 110 + H, `${H}`) + dim(200, 110, 200, 110 + h, '?'); },
  penjuru({ f, d }) { frame(2100, 1500); const o = 150, L = 580 + f + d; return r(0, 0, 2100, 1500, '#f3d9c6') + r(0, 0, 2100, o, C.cabD) + r(0, 0, o, 1500, C.cabD) + r(o, o, L, 560, C.edge) + r(o, o + 560, 580, 650, C.cab) + r(o + 560, o + 560, 20, 650, C.hot) + r(o + 580, o + 560, f, 20, C.hot) + r(o + 580 + f, o + 560, d, 20, C.ink) + `<path d="M${o + 580 + f + d} ${o + 580}v${d}A${d} ${d} 0 0 1 ${o + 580 + f} ${o + 580}" fill="${C.hot}" fill-opacity=".18" stroke="${C.ink}" stroke-width="${2 * u}"/>` + dim(o, o + 900, o + 580, o + 900, '560 + 20', { c: C.ink }) + dim(o + 580 + f, o + 440, o + L, o + 440, `bukaan ${d}`, { c: C.blue }) + dim(o, o + 200, o + L, o + 200, '?') + tag(o + 580 + f / 2 + 330, o + 700 + d * .7 + 60, `filler ${f}`, { f: C.hot, c: C.ink }) + tx(1050, 75, 'Dinding', { c: '#fff', z: 13 }); },
  laluan({ a }) { frame(2300, 2300); return r(0, 0, 2300, 2300, '#f3d9c6') + r(0, 0, 2300, 600, C.top) + r(0, 600 + a, 2300, 600, C.top) + r(850, 40, 600, 560, C.ink, 'rx="20"') + r(850, 600, 600, 550, C.steelD, 'rx="10"') + tx(1150, 880, 'Pintu oven terbuka', { c: '#fff', z: 13 }) + dim(500, 600, 500, 600 + a, `${a}`) + dim(1750, 600, 1750, 1150, '550', { c: C.blue }) + tx(500, 300, 'Kabinet') + tx(500, 900 + a, 'Kabinet') + r(0, 1200 + a, 2300, 2300, C.wall2); },
  peti({ w, g }) { frame(2000, 2300); const x = (2000 - w) / 2; return r(0, 0, 2000, 2200, C.wall) + r(0, 2200, 2000, 100, C.floor) + r(0, 200, x - g, 2000, C.cab) + r(x + w + g, 200, 2000 - x - w - g, 2000, C.cab) + r(x - g, 200, w + 2 * g, 2000, C.cabD) + r(x, 400, w, 1780, C.steel, 'rx="24"') + r(x, 1050, w, 14, C.steelD) + r(x + w - 90, 560, 24, 400, C.steelD, 'rx="12"') + dim(x, 1400, x + w, 1400, `${w}`) + dim(x - g, 110, x + w + g, 110, 'bukaan = ?') + tag(x - 160, 800, `${g}`, { f: C.blue }) + tag(x + w + 160, 800, `${g}`, { f: C.blue }); }
};

/* ---------- Aliran ---------- */
let G = null, redraw = () => { };
const clearPic = () => { pic.onclick = pic.onpointerdown = pic.onpointermove = pic.onpointerup = pic.onpointercancel = null; pic.classList.remove('drag'); };
const open = i => save.all || i === 0 || save.stars[i - 1] > 0;
const snap = () => window.claude?.hot?.snapshot?.(() => ({ v: !G ? 'home' : G.studio ? 'studio' : G.exam ? 'home' : 'lv', lv: G?.lv, part: G?.part }));
const layout = two => { $('stage').hidden = !two; $('play').classList.toggle('two', two); if (!two) { redraw = () => { }; clearPic(); } };
function enter(t) { $('home').hidden = true; $('game').hidden = false; $('ttl').textContent = t; scrollTo(0, 0); }
$('back').onclick = () => home();
const paint = (S, t) => { pic.innerHTML = E[t.type].draw(S, t); };

function startLevel(i, part = 0) {
  G = { lv: i, L: LV[i], tasks: LV[i].tasks(), part: clamp(part, 0, 99), got: [], mods: null }; G.part = Math.min(G.part, G.tasks.length + 1);
  for (let k = 0; k < G.part - 1; k++) G.got[k] = 1; enter(`${i + 1}. ${LV[i].t}`); goPart();
}
function goPart() {
  const p = G.part, n = G.tasks.length; $('prog').hidden = false; $('prog').innerHTML = ['Belajar', ...G.tasks.map(t => t.name), 'Uji'].map((x, i) => `<span class="${i < p ? 'done' : i === p ? 'now' : ''}">${x}</span>`).join(''); $('prog').querySelector('.now')?.scrollIntoView({ block: 'nearest', inline: 'center' }); scrollTo(0, 0); snap(); clearPic();
  if (p === 0) return learn(); if (p <= n) { const t = G.tasks[p - 1]; if (t.own) { const k = G.tasks.find(x => x.keep); t.mods = G.mods || k.sol.map(m => m.w); } return t.type === 'calc' ? playCalc(t) : play(t); }
  quiz(G.L.quiz.map(q => ({ q })), ok => { const m = G.L.quiz.length; G.got.push(ok >= m ? 3 : ok === m - 1 ? 2 : ok > 0 ? 1 : 0); finish(ok); });
}
const nextPart = s => { G.got.push(s); G.part++; goPart(); };
function learn() {
  layout(false); const L = G.L; panel.innerHTML = `<div class="quiz"><h2>${L.s}</h2><ul style="margin-top:16px;font-size:18px">${L.learn.map(x => `<li>${x}</li>`).join('')}</ul><p class="note">Angka ini panduan biasa. Manual alat, ukuran tapak dan standard bengkel awak mengatasinya.</p><div class="row"><button class="go" id="nx">Mula tugasan</button></div></div>`; $('nx').onclick = () => { G.part++; goPart(); };
}
const list = c => `<ul class="chk">${[...c].sort((a, b) => a.ok - b.ok).map(x => `<li><span class="${x.ok ? 'good' : 'bad'}">${x.ok ? 'Lepas' : 'Baiki'}</span><span><b>${x.t}</b>${x.w}</span></li>`).join('')}</ul>`;
function play(t) {
  layout(true); const e = E[t.type], S = e.init(t); let tries = 0, done = false, peek = false; pic.classList.toggle('drag', !!e.dragOn);
  $('note').textContent = { ergo: 'Lukisan ikut skala. Garis biru dikira daripada tinggi pelanggan.', plan: 'Pandangan dari atas, jubin 600 mm. Segi tiga diukur dari tengah depan setiap alat.', split: 'Pandangan dari depan. Tekan kabinet untuk memilihnya. Kabinet atas ikut lebar kabinet bawah.', stack: 'Muka laci dilutsinarkan supaya nampak isi.', zone: 'Tekan huruf pada kabinet untuk meletakkan barang.', nest: 'Bahagian belakang dan pintu tak dikira di sini. Setiap kabinet: 2 sisi, 1 dasar, 1 rak, 2 palang.' }[t.type];
  panel.innerHTML = `<h2>${t.name}</h2><div class="who">${e.brief(t)}</div><div id="ctl"></div><div class="row"><button class="go" id="chk">Semak design</button><button id="ans" hidden>Tunjuk contoh</button></div><div id="res" aria-live="polite"></div>`;
  const read = () => { if ($('rd') && e.reads) $('rd').innerHTML = e.reads(S, t).map(([a, b]) => `<div><b>${b}</b>${a}</div>`).join(''); };
  redraw = () => paint(S, t); const stale = () => { if (!done && $('res').innerHTML) $('res').innerHTML = ''; };
  const ch = () => { redraw(); read(); stale(); };
  const re = f => { const a = document.activeElement, q = typeof f === 'string' ? f : a && $('ctl').contains(a) ? Object.entries(a.dataset).map(([k, v]) => `[data-${k}="${v}"]`).join('') : ''; $('ctl').innerHTML = e.ui(S, t); e.bind(S, ch, t, re); if (q) $('ctl').querySelector(q)?.focus({ preventScroll: true }); redraw(); read(); stale(); };
  re();
  $('chk').onclick = () => {
    if (done) return; const c = e.checks(S, t), ok = c.every(x => x.ok); tries++; $('res').innerHTML = list(c);
    if (ok) { done = true; const s = peek ? 1 : tries === 1 ? 3 : tries === 2 ? 2 : 1; if (t.keep) G.mods = S.m.map(m => m.w); $('chk').hidden = $('ans').hidden = true; clearPic(); $('ctl').inert = true; $('res').insertAdjacentHTML('afterbegin', `<div class="fb"><p class="good">Design lulus.</p>${stars(s, 1)}</div><button class="go" id="nx">Teruskan</button>`); $('nx').onclick = () => nextPart(s); $('nx').focus({ preventScroll: true }); }
    else { $('res').insertAdjacentHTML('afterbegin', `<p class="bad" style="margin-top:14px">${c.filter(x => !x.ok).length} perkara perlu dibaiki.</p>`); if (tries >= 2) $('ans').hidden = false; }
    $('res').scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };
  $('ans').onclick = () => { peek = true; e.solve(S, t); re(); $('res').innerHTML = '<div class="fb"><p>Ini satu contoh yang sah, bukan satu-satunya. Tengok bezanya dengan design awak, kemudian tekan Semak.</p></div>'; };
}
function playCalc(t) {
  layout(true); redraw = () => { pic.innerHTML = FIG[t.fig](t.v); }; redraw(); $('note').textContent = 'Lukisan ikut skala.'; let i = 0, ok = 0;
  const show = () => {
    const q = t.qs[i]; let tries = 0; panel.innerHTML = `<p class="note">Kiraan ${i + 1} daripada ${t.qs.length}</p><h2>${q.q}</h2>${q.o ? `<div class="opts">${shuffle(q.o.map((x, k) => [x, k])).map(([x, k]) => `<button data-k="${k}">${x}</button>`).join('')}</div>` : `<form class="ans" id="fm"><label for="an">Jawapan (${q.u || 'mm'})<br><input type="number" id="an" step="any" inputmode="decimal" autocomplete="off"></label><button class="go">Semak</button></form>`}<div id="res" aria-live="polite"></div>`;
    const end = g => { if (g && !tries) ok++; $('res').innerHTML = `<div class="fb"><p><span class="${g ? 'good' : 'bad'}">${g ? 'Betul.' : 'Belum tepat.'}</span> ${q.w}</p></div><button class="go" id="nx">Teruskan</button>`; $('nx').onclick = () => { if (++i < t.qs.length) show(); else nextPart(ok === t.qs.length ? 3 : ok / t.qs.length >= .5 ? 2 : 1); }; $('nx').focus({ preventScroll: true }); };
    if (q.o) { const bs = [...panel.querySelectorAll('[data-k]')]; bs.forEach(b => b.onclick = () => { const g = b.dataset.k === '0'; bs.forEach(x => { x.disabled = true; if (x.dataset.k === '0') x.classList.add('yes'); }); if (!g) b.classList.add('no'); end(g); }); }
    else $('fm').onsubmit = e => { e.preventDefault(); if ($('an').disabled || $('an').value === '') return; const g = Math.abs(+$('an').value - q.a) <= (q.tol || .5); if (g || tries) { $('an').disabled = true; end(g); } else { tries++; $('res').innerHTML = '<div class="fb"><p><span class="bad">Belum tepat.</span> Tengok lukisan dan cuba sekali lagi.</p></div>'; } };
  }; show();
}
function finish(ok) {
  layout(false); $('prog').hidden = true; const s = G.got.at(-1) === 0 ? 0 : Math.max(1, Math.round(sum(G.got) / G.got.length)), last = G.lv === LV.length - 1; save.stars[G.lv] = Math.max(save.stars[G.lv] || 0, s); persist();
  panel.innerHTML = `<div class="quiz"><h2>${['Belum lepas lagi', 'Lepas, tapi masih boleh dikemaskan', 'Design yang kemas', 'Design macam pakar'][s]}</h2>${stars(s, 1)}<p style="margin-top:14px">Soalan betul: ${ok} daripada ${G.L.quiz.length}. ${s ? 'Nombor dan pelanggan bertukar kalau awak ulang.' : 'Baca semula bahagian Belajar, kemudian cuba lagi.'}</p><div class="row">${s ? `<button class="go" id="n1">${last ? 'Peperiksaan' : 'Tahap ' + (G.lv + 2)}</button>` : ''}<button id="n2">Ulang tahap ini</button><button id="n3">Peta</button></div></div>`;
  if (s) $('n1').onclick = last ? startExam : () => startLevel(G.lv + 1); $('n2').onclick = () => startLevel(G.lv); $('n3').onclick = home; scrollTo(0, 0);
}
function quiz(L, done, exam) {
  layout(false); let i = 0, ok = 0; const wrong = [];
  const show = () => {
    const [q, o, w] = L[i].q; panel.innerHTML = `<div class="quiz"><p class="note">Soalan ${i + 1} daripada ${L.length}</p><h2>${q}</h2><div class="opts">${shuffle(o.map((t, k) => [t, k])).map(([t, k]) => `<button data-k="${k}">${t}</button>`).join('')}</div><div id="res" aria-live="polite"></div></div>`;
    const bs = [...panel.querySelectorAll('[data-k]')]; bs.forEach(b => b.onclick = () => {
      const g = b.dataset.k === '0'; if (g) ok++; else wrong.push({ ...L[i], got: b.textContent }); const nx = () => { if (++i < L.length) show(); else done(ok, wrong); }; if (exam) return nx();
      bs.forEach(x => { x.disabled = true; if (x.dataset.k === '0') x.classList.add('yes'); }); if (!g) b.classList.add('no');
      $('res').innerHTML = `<div class="fb"><p><span class="${g ? 'good' : 'bad'}">${g ? 'Betul.' : 'Belum tepat.'}</span> ${w}</p></div><button class="go" id="nx">${i + 1 < L.length ? 'Soalan seterusnya' : 'Lihat keputusan'}</button>`; $('nx').onclick = nx; $('nx').focus({ preventScroll: true });
    });
  }; show();
}
function startExam() {
  G = { exam: 1 }; snap(); enter('Peperiksaan'); $('prog').hidden = true;
  quiz(shuffle([...LV.flatMap((l, i) => l.quiz.map(q => ({ q, lv: i }))), ...EXTRA.map(q => ({ q }))]).slice(0, 25), (ok, wrong) => {
    const p = ok * 4; save.exam = Math.max(save.exam, p); persist();
    panel.innerHTML = `<div class="quiz"><p class="num" style="font-size:92px;margin:0">${p}%</p><h2>${p >= 80 ? 'Lulus. Awak faham dapur dari badan sampai papan.' : 'Belum lulus. Sasaran 80%.'}</h2><p style="margin-top:12px">${ok} daripada 25 betul.</p>${wrong.length ? '<h3>Yang perlu diulang kaji</h3>' : ''}${wrong.map(x => `<div class="fb"><p><b>${x.q[0]}</b></p><p>Jawapan awak: ${x.got}</p><p><span class="good">${x.q[1][0]}.</span> ${x.q[2]}</p>${x.lv != null ? `<p class="note">Tahap ${x.lv + 1}: ${LV[x.lv].t}</p>` : ''}</div>`).join('')}<div class="row"><button class="go" id="n1">Cuba lagi</button><button id="n3">Peta</button></div></div>`; $('n1').onclick = startExam; $('n3').onclick = home; scrollTo(0, 0);
  }, 1);
}

/* ---------- Studio: ukuran sebenar, semakan langsung, senarai potong ---------- */
function studio() {
  G = { studio: 1 }; snap(); enter('Studio kabinet'); $('prog').hidden = true; layout(true); clearPic();
  const d = save.studio || { W: 3660, h: 1580, D: 560, H: 720, m: [{ t: 'laci', w: 600 }, { t: 'sinki', w: 900 }, { t: 'laci', w: 600 }, { t: 'dapur', w: 900 }, { t: 'pintu2', w: 600 }] };
  const S = { m: d.m, sel: 0 }, t = { type: 'split', W: d.W, walls: d.walls || 2, kinds: 3, sep: 600 }, e = E.split; $('note').textContent = 'Tekan kabinet untuk memilihnya. Oren di hujung ialah filler.';
  panel.innerHTML = `<h2>Dinding awak</h2><div class="nums">${[['W', 'Panjang dinding'], ['h', 'Tinggi tukang masak'], ['H', 'Tinggi carcass'], ['D', 'Dalam carcass']].map(([k, n]) => `<label for="st-${k}">${n} (mm)<input type="number" id="st-${k}" value="${d[k]}" inputmode="numeric"></label>`).join('')}</div><div class="chips"><button id="wl"></button></div><div id="ctl"></div><div id="res"></div><h3 style="margin-top:20px">Senarai potong carcass</h3><p class="note">Papan 16 mm. Lebar × panjang siap, belum tolak edging. Belakang, pintu dan kotak laci dikira berasingan. Kabinet laci dan sinki tiada rak.</p><div class="scroll" id="cut"></div><div class="row"><button class="go" id="cp">Salin senarai</button><button id="rs">Mula semula</button></div><p class="note" id="cpm" aria-live="polite"></p>`;
  let text = '';
  const re = () => {
    $('wl').textContent = t.walls === 2 ? 'Hujung: dua dinding' : 'Hujung: satu dinding'; const a = document.activeElement, q = a && $('ctl').contains(a) ? Object.entries(a.dataset).map(([k, v]) => `[data-${k}="${v}"]`).join('') : '';
    $('ctl').innerHTML = e.ui(S, t); e.bind(S, redraw, t, re); if (q) $('ctl').querySelector(q)?.focus({ preventScroll: true }); redraw(); d.m = S.m; d.W = t.W; d.walls = t.walls; save.studio = d; persist();
    const g = RULE.top(d.h), T = d.H + 120, w = S.m.map(m => m.w), sh = S.m.map(m => ['pintu1', 'pintu2', 'dapur'].includes(m.t)), p = w.length ? pack(w, d.D, d.H, sh) : { n: 0, y: 0 };
    $('res').innerHTML = `<div class="read"><div><b>${p.n}</b>papan carcass</div><div><b>${Math.round(p.y * 100)}%</b>guna papan</div><div><b>${T} mm</b>table top</div></div>` + list([...e.checks(S, t), ck(Math.abs(T - g) <= 30, 'Tinggi untuk pelanggan', `Carcass + base 100 + table top 20 = ${T} mm. Sasaran ${g} mm.`), ck(d.D >= 540 && d.D <= 598, 'Dalam carcass', `540 hingga 598 mm: cukup untuk rel 500 dan muat dua jalur sepapan. Awak: ${d.D} mm.`)]);
    const by = {}, add = (n, x, y, c) => { const k = `${n}|${x}|${y}`; by[k] = (by[k] || 0) + c; }; w.forEach((x, i) => { add('Sisi', d.D, d.H, 2); add('Dasar', d.D, x - 32, 1); if (sh[i]) add('Rak', d.D - 20, x - 34, 1); add('Palang atas', 100, x - 32, 2); });
    const rows = Object.entries(by).map(([k, c]) => [...k.split('|'), c]); $('cut').innerHTML = `<table><thead><tr><th>Bahagian</th><th>Lebar</th><th>Panjang</th><th>Bil.</th></tr></thead><tbody>${rows.map(x => `<tr>${x.map(y => `<td>${y}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
    text = `Dinding ${t.W} mm, filler ${(rest(S, t) / t.walls).toFixed(1)} mm x ${t.walls}\nKabinet: ${S.m.map(m => `${TYPES[m.t]} ${m.w}`).join(', ')}\nBahagian\tLebar\tPanjang\tBil.\n` + rows.map(x => x.join('\t')).join('\n');
  };
  redraw = () => paint(S, t); re();
  for (const [k, lo, hi] of [['W', 600, 8000], ['h', 1300, 2100], ['H', 400, 1000], ['D', 300, 700]]) $('st-' + k).oninput = ev => { const v = Math.round(+ev.target.value); if (v < lo || v > hi) return; if (k === 'W') t.W = v; else d[k] = v; re(); };
  $('wl').onclick = () => { t.walls = 3 - t.walls; re(); }; $('rs').onclick = () => { save.studio = null; persist(); studio(); };
  $('cp').onclick = async () => { try { await navigator.clipboard.writeText(text); $('cpm').textContent = 'Senarai disalin. Tampal dalam WhatsApp atau Excel.'; } catch (x) { $('cpm').textContent = 'Pelayar tak benarkan salin. Pilih jadual di atas dan salin sendiri.'; } };
}

/* ---------- Laman utama ---------- */
function hero() {
  const box = $('heroPic'), h = save.me, nar = box.clientWidth < 620, W = nar ? 2500 : 4700, H = 2180, F = 2080, tp = RULE.top(h), Y = k => F - k, off = nar ? 1100 : 0; u = W / Math.max(280, box.clientWidth); VB = [W, H];
  let s = r(-100, 0, 5000, F, C.wall) + r(-100, F, 5000, 200, C.floor) + `<path d="M2050 ${Y(tp + 1250)}h900v${-0 + 700}h-900z" fill="#9fdcf5"/><path d="M2050 ${Y(tp + 800)}q220 -170 430 -40t470 -90v${480 - 200}h-900z" fill="#5fae7a"/><path d="M2500 ${Y(tp + 1250)}v700M2050 ${Y(tp + 1250)}h900v700h-900z" fill="none" stroke="${C.top}" stroke-width="46"/>`;
  s += `<path d="M2050 ${Y(tp + 550)}L1500 ${Y(tp)}h900l550 -550z" fill="#fff" opacity=".22"/>`;
  const B = [[700, 500, 'laci'], [1200, 800, 'pintu2'], [2000, 900, 'sinki'], [2900, 600, 'laci'], [3500, 900, 'dapur'], [4400, 400, 'pintu1']];
  s += r(0, Y(1900), 660, 1900, C.steel, 'rx="24"') + r(0, Y(1900), 90, 1900, '#fff', 'opacity=".35"') + r(0, Y(1250), 660, 14, C.steelD) + r(580, Y(1750), 26, 400, C.steelD, 'rx="13"') + r(580, Y(1150), 26, 400, C.steelD, 'rx="13"');
  B.forEach(([x, w, t]) => { s += r(x, Y(110), w, 110, C.ink) + cab(x, Y(tp - 26), w, tp - 136, t); }); s += r(680, Y(tp), 4120, 30, C.top) + r(680, Y(tp) + 30, 4120, 12, C.ink, 'opacity=".3"');
  [[700, 500, 'pintu1'], [1200, 700, 'pintu2'], [4400, 400, 'pintu1']].forEach(([x, w, t]) => { s += cab(x, Y(tp + 550 + 640), w, 640, t, { up: 1 }) + r(x, Y(tp + 550), w, 40, C.ink, 'opacity=".12"'); });
  s += tap(2420, Y(tp)) + hob(3950, Y(tp)) + hoodF(3950, Y(tp + 700)) + r(3820, -200, 260, Y(tp + 940) + 200, C.steel);
  s += `<path d="M1330 ${Y(tp)}l-16 -150h130l-16 150z" fill="#c0562c"/><path d="M1380 ${Y(tp + 140)}q-130 -60 -110 -210q90 40 110 210q0 -190 90 -260q50 160 -90 260" fill="#3f8f5c"/>` + r(1700, Y(tp) - 28, 420, 28, '#b5793f', 'rx="10"') + `<circle cx="1800" cy="${Y(tp) - 68}" r="42" fill="#e23b26"/><circle cx="1890" cy="${Y(tp) - 62}" r="36" fill="#e23b26"/>`;
  const px = nar ? 3180 : 3180; s += `<ellipse cx="${px}" cy="${F + 26}" rx="300" ry="30" fill="${C.ink}" opacity=".22"/>` + person(px, F + 30, h, { front: 1, hand: tp - 10 });
  const l = nar ? 2700 : 2640, ex = `stroke-dasharray="${6 * u} ${5 * u}"`; const save0 = VB; VB = [1e5, H]; s += ln(l, Y(h) + 30, px, Y(h) + 30, C.blue, 1.5, ex) + dim(l, F, l, Y(h) + 30, `${h}`, { c: C.blue }) + dim(px + (nar ? 330 : 420), F, px + (nar ? 330 : 420), Y(tp), `${tp}`); VB = save0;
  box.innerHTML = `<svg viewBox="${nar ? 1980 : 0} 0 ${W} ${H}" role="img" aria-label="Dapur dengan table top ${tp} mm untuk orang setinggi ${h} mm">${s}</svg>`;
  $('myV').textContent = h + ' mm'; $('myT').textContent = `Table top awak: ${tp} mm. Itu ${RULE.elbow(h) - tp} mm di bawah siku. ${Math.abs(tp - 850) <= 20 ? 'Kebetulan hampir sama dengan standard 850.' : tp > 850 ? `Standard 850 membuat awak membongkok ${tp - 850} mm.` : `Standard 850 terlebih tinggi ${850 - tp} mm untuk awak.`}`;
}
function home() {
  G = null; layout(false); $('game').hidden = true; $('home').hidden = false; scrollTo(0, 0); snap(); hero();
  const done = LV.filter((_, i) => save.stars[i]).length, k = LV.findIndex((_, i) => !save.stars[i]), n = k < 0 ? 0 : k, ex = save.all || save.stars[LV.length - 1] > 0;
  $('start').textContent = !done ? 'Mula tahap 1' : k < 0 ? 'Ulang tahap 1' : `Sambung tahap ${n + 1}`; $('start').onclick = () => startLevel(n);
  $('map').innerHTML = GROUPS.map(([g, d], q) => `<section><h2>${g}</h2><p>${d}</p><div class="cards">${LV.map((l, i) => l.g !== q ? '' : `<button class="card" data-lv="${i}" ${open(i) ? '' : 'disabled'}><span class="num">${i + 1}</span><b>${l.t}</b><span>${l.s}</span><span>${open(i) ? stars(save.stars[i] || 0) : 'Terkunci: siapkan tahap ' + i}</span></button>`).join('')}</div></section>`).join('')
    + `<section class="two2"><div><h2>Peperiksaan</h2><p>25 soalan rawak, tanpa bantuan. Lulus pada 80%.${save.exam ? ` Markah terbaik: ${save.exam}%.` : ''}</p></div><div class="btns"><button class="go" id="exam" ${ex ? '' : 'disabled'}>${ex ? 'Mula peperiksaan' : 'Siapkan tahap 16 dulu'}</button><button id="all">${save.all ? 'Kunci ikut turutan' : 'Buka semua tahap'}</button></div></section>
    <section class="two2"><div><h2>Studio kabinet</h2><p>Masukkan ukuran dinding sebenar, bahagi kabinet, dapat semakan dan senarai potong terus.</p></div><button class="go" id="st2">Buka studio</button></section>
    <section><h2>Kad saiz</h2><p>Semua angka yang dipakai dalam game ini, dalam mm. Panduan biasa: manual alat dan standard bengkel awak mengatasinya.</p><div class="ref">${REF.map(([t, a]) => `<div><h3>${t}</h3><dl>${a.map(([x, y]) => `<div><dt>${x}</dt><dd>${y}</dd></div>`).join('')}</dl></div>`).join('')}</div></section><p class="note" style="margin:0">Kemajuan disimpan dalam pelayar ini sahaja.</p>`;
  document.querySelectorAll('[data-lv]').forEach(b => b.onclick = () => startLevel(+b.dataset.lv)); $('exam').onclick = startExam; $('st2').onclick = $('toStudio').onclick = studio; $('all').onclick = () => { save.all = save.all ? 0 : 1; persist(); const y = scrollY; home(); scrollTo(0, y); };
}
$('myH').value = save.me; $('myH').oninput = e => { save.me = +e.target.value; hero(); persist(); };
let lastW = 0; const rs = new ResizeObserver(() => { const w = document.documentElement.clientWidth; if (w === lastW) return; lastW = w; if (!$('home').hidden) hero(); else if (!$('stage').hidden) redraw(); }); rs.observe(document.body);
const boot = d => { if (d?.v === 'studio') studio(); else if (d?.v === 'lv' && LV[d.lv]) startLevel(d.lv, d.part || 0); else home(); };
window.claude?.hot?.ready ? window.claude.hot.ready(boot) : boot(window.claude?.hot?.data ?? {});
