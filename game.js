const $ = id => document.getElementById(id), cv = $('cv'), cx = cv.getContext('2d'), panel = $('panel');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), mm = x => (Math.round(x * 10) / 10).toString();
const C = { room: '#f3e7dc', wall: '#c98f76', wallD: '#a86e57', ceil: '#d8cdc3', ceilD: '#b5a69a', floor: '#b4533a', floorD: '#8f3c28', wood: '#eac68c', woodD: '#c99a57', cab: '#2f6796', cabD: '#214d73', cabL: '#5b92c0', ink: '#201a17', red: '#d6321e', tape: '#ffc919', steel: '#a9b3ba', steelD: '#5c676e' };

/* ---------- Simpanan ---------- */
const KEY = 'jaguh-scribe-1';
let save = { stars: {}, all: 0, exam: 0 };
try { save = { ...save, ...JSON.parse(localStorage.getItem(KEY) || '{}') }; } catch (e) { }
const persist = () => { try { localStorage.setItem(KEY, JSON.stringify(save)); } catch (e) { } };
const starSvg = on => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.6 7.1.8-5.3 4.8 1.500 7.100L12 17.700l-6.300 3.600 1.500-7.100L1.900 9.400 9 8.600z" fill="${on ? '#ffc919' : 'none'}" stroke="currentColor" stroke-width="1.500" stroke-linejoin="round"/></svg>`;
const stars = (n, big) => `<span class="stars ${big ? 'big' : ''}" role="img" aria-label="${n} daripada 3 bintang">${[1, 2, 3].map(i => starSvg(i <= n)).join('')}</span>`;

/* ---------- Peta ---------- */
const open = i => save.all || i === 0 || save.stars[i - 1] > 0;
const nextLv = () => { const i = LV.findIndex((_, i) => !save.stars[i]); return i < 0 ? 0 : i; };
function drawRoom() {
  const red = (d) => `<path d="${d}" fill="#d6321e"/>`, door = (x, y, w, h, hx) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#2f6796"/><path d="M${x + 7} ${y + 7}h${w - 14}v${h - 14}" fill="none" stroke="#214d73" stroke-width="3"/><path d="M${x + 7} ${y + h - 7}v${14 - h}h${w - 14}" fill="none" stroke="#5b92c0" stroke-width="2"/><rect x="${x + hx}" y="${y + h / 2 - 18}" width="5" height="36" rx="2" fill="#ffc919"/>`;
  let doors = ''; for (let i = 0; i < 6; i++) doors += door(250 + i * 100, 304, 98, 106, i % 2 ? 10 : 83);
  for (const x of [250, 350, 650, 750]) doors += door(x, 106, 98, 118, x % 200 ? 83 : 10);
  $('room').innerHTML = `<defs><linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7dcc8"/><stop offset="1" stop-color="#e2ae93"/></linearGradient><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe3f2"/><stop offset="1" stop-color="#f9efcf"/></linearGradient></defs>
  <path d="M0 0H1000V480H0Z" fill="#8d5a45"/><g fill="none" stroke="#784836" stroke-width="3">${[40, 100, 160, 220, 280, 340, 400].map((y, i) => `<path d="M0 ${y}H1000M${20 + i % 2 * 24} ${y}v60M${960 + i % 2 * 22} ${y}v60"/>`).join('')}</g>
  <path id="rm" d="M78 62Q250 22 420 66T720 44T905 62Q936 160 902 250T926 444Q760 428 600 446T330 440T108 456Q130 250 78 62Z" fill="url(#g1)"/>
  <path d="M108 456Q104 446 109 428L918 420L926 444Q760 428 600 446T330 440T108 456Z" fill="#b4533a"/>
  <path d="M78 62Q250 22 420 66T720 44T905 62L904 78Q720 60 600 78T420 82T84 80Z" fill="#fff" opacity=".35"/>
  <rect x="462" y="112" width="176" height="122" fill="#fff8ec"/><rect x="472" y="122" width="156" height="102" fill="url(#g2)"/><path d="M472 196q40-26 78-6t78-12v46H472Z" fill="#7ba36b"/><path d="M550 122v102M472 170h156" stroke="#fff8ec" stroke-width="6"/>
  ${red('M120 104H130V410H122Q128 250 108 100Z')}${red('M130 104V60Q190 45 246 46V104Z')}
  <rect x="130" y="104" width="116" height="306" fill="#214d73"/>${door(132, 106, 55, 302, 45)}${door(189, 106, 55, 302, 5)}
  <path d="M246 106h10v304h-10z" fill="#1b3f5e" opacity=".45"/>
  ${red('M250 104V46Q340 46 420 66L450 72V104Z')}${red('M650 104V56Q720 44 850 53V104Z')}
  ${doors}<path d="M250 224h200v9H250zM650 224h200v9H650z" fill="#1b3f5e" opacity=".5"/>
  ${red('M850 304H912Q918 350 922 410H850Z')}${red('M850 104H920Q922 160 910 222H850Z')}
  <path d="M246 282H905L907 304H246Z" fill="#eac68c"/><path d="M246 282H905l0 5H246Z" fill="#fbe3b8"/><path d="M246 304H908v6H246Z" fill="#1b3f5e" opacity=".5"/>
  <path d="M124 410H922L924 436Q760 428 600 446T330 440L122 450Z" fill="#d6321e"/>
  <path d="M530 282v-40q0-18 18-18t18 18v8" fill="none" stroke="#5c676e" stroke-width="8" stroke-linecap="round"/><path d="M700 282l6-34h44l6 34z" fill="#fff8ec"/><path d="M728 250q-22-30-8-52q16 22 8 52q4-34 26-40q0 28-26 40" fill="#4c7d45"/>
  <g transform="translate(330 262)"><rect width="120" height="19" rx="3" fill="#ffc919"/><rect x="46" y="4" width="28" height="11" rx="5" fill="#d8f07a"/><circle cx="60" cy="9.500" r="4" fill="#fff"/><path d="M52 4v11M68 4v11" stroke="#201a17" stroke-width="1.500"/></g>
  ${LV.map((l, i) => `<g class="pin" data-i="${i}" transform="translate(${l.pin})"><circle r="17" fill="#fff" stroke="#201a17" stroke-width="3"/><text y="7" fill="#201a17">${i + 1}</text><title>${l.t}</title></g>`).join('')}`;
  $('room').querySelectorAll('.pin').forEach(p => p.onclick = () => open(+p.dataset.i) ? startLevel(+p.dataset.i) : document.querySelector(`[data-lv="${p.dataset.i}"]`).scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' }));
}
function home() {
  G = null; $('game').hidden = true; $('home').hidden = false; scrollTo(0, 0); snap();
  const n = nextLv(), done = LV.filter((_, i) => save.stars[i]).length;
  $('start').textContent = done ? (done === LV.length ? 'Ulang tahap 1' : `Sambung tahap ${n + 1}`) : 'Mula tahap 1';
  $('start').onclick = () => startLevel(n);
  const exOpen = save.all || save.stars[LV.length - 1] > 0;
  $('map').innerHTML = GROUPS.map(([g, d], k) => `<section><h2>${g}</h2><p>${d}</p><div class="cards">${LV.map((l, i) => l.g !== k ? '' : `<button class="card" data-lv="${i}" ${open(i) ? '' : 'disabled'}><span class="num">${i + 1}</span><b>${l.t}</b><span>${l.s}</span><span>${open(i) ? stars(save.stars[i] || 0) : 'Terkunci: siapkan tahap ' + i}</span></button>`).join('')}</div></section>`).join('')
    + `<section><h2>Peperiksaan</h2><p>20 soalan rawak daripada semua tahap, tanpa bantuan. Lulus pada 80%.${save.exam ? ` Markah terbaik: ${save.exam}%.` : ''}</p><div class="row"><button class="go" id="exam" ${exOpen ? '' : 'disabled'}>${exOpen ? 'Mula peperiksaan' : 'Siapkan tahap 15 dulu'}</button><button id="all">${save.all ? 'Kunci ikut turutan' : 'Buka semua tahap'}</button></div><p class="note">Kemajuan disimpan dalam pelayar ini sahaja.</p></section>`;
  document.querySelectorAll('[data-lv]').forEach(b => b.onclick = () => startLevel(+b.dataset.lv));
  $('exam').onclick = startExam; $('all').onclick = () => { save.all = save.all ? 0 : 1; persist(); const y = scrollY; home(); scrollTo(0, y); };
}

/* ---------- Aliran tahap ---------- */
let G = null, raf = 0;
const snap = () => window.claude?.hot?.snapshot?.(() => ({ lv: G && !G.exam ? G.lv : null, part: G && !G.exam ? G.part : 0 }));
function enter(title) { $('home').hidden = true; $('game').hidden = false; $('ttl').textContent = title; scrollTo(0, 0); }
$('back').onclick = () => { cancelAnimationFrame(raf); home(); };
function startLevel(i, part = 0) {
  G = { lv: i, L: LV[i], tasks: LV[i].tasks(), part: 0, got: [] };
  enter(`${i + 1}. ${LV[i].t}`); G.part = clamp(part, 0, G.tasks.length + 1);
  for (let k = 0; k < G.part - 1; k++) G.got[k] = 1; // disambung selepas halaman dimuat semula
  goPart();
}
const TN = { scribe: 'Scribe', legs: 'Aras', calc: 'Kira' };
function goPart() {
  cancelAnimationFrame(raf); G.st = null; const p = G.part, n = G.tasks.length;
  const names = ['Belajar', ...G.tasks.map(t => t.type === 'scribe' ? 'Scribe: ' + t.piece : t.name || (t.wall ? 'Shim' : 'Aras kaki')), 'Uji'];
  $('prog').hidden = false; $('prog').innerHTML = names.map((x, i) => `<span class="${i < p ? 'done' : i === p ? 'now' : ''}">${x}</span>`).join('');
  scrollTo(0, 0); snap();
  if (p === 0) return learn();
  if (p <= n) { layout(true); const t = G.tasks[p - 1]; return ({ scribe: playScribe, legs: playLegs, calc: playCalc })[t.type](t); }
  quiz(G.L.quiz.map(q => ({ q })), r => { G.got.push(r >= G.L.quiz.length ? 3 : r === G.L.quiz.length - 1 ? 2 : r > 0 ? 1 : 0); finish(r); });
}
const layout = two => { $('stage').hidden = !two; $('play').classList.toggle('two', two); };
const nextPart = s => { G.got.push(s); G.part++; goPart(); };
function finish(r) {
  layout(false); const q = G.got.at(-1), s = q === 0 ? 0 : Math.max(1, Math.round(G.got.reduce((a, b) => a + b, 0) / G.got.length));
  save.stars[G.lv] = Math.max(save.stars[G.lv] || 0, s); persist(); $('prog').hidden = true;
  const last = G.lv === LV.length - 1;
  panel.innerHTML = `<div class="quiz"><h2>${s ? ['', 'Lepas, tapi boleh lebih kemas', 'Kerja kemas', 'Rapat macam tukang mahir'][s] : 'Belum lepas lagi'}</h2>${stars(s, 1)}<p style="margin-top:14px">Soalan betul: ${r} daripada ${G.L.quiz.length}. ${s ? 'Ulang bila-bila masa, bentuk dinding akan berubah setiap kali.' : 'Baca semula bahagian Belajar, kemudian cuba soalan lagi.'}</p><div class="row">${s ? `<button class="go" id="n1">${last ? 'Peperiksaan' : 'Tahap ' + (G.lv + 2)}</button>` : ''}<button id="n2">Ulang tahap ini</button><button id="n3">Peta</button></div></div>`;
  if (s) $('n1').onclick = last ? startExam : () => startLevel(G.lv + 1);
  $('n2').onclick = () => startLevel(G.lv); $('n3').onclick = home; scrollTo(0, 0);
}
const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1));[a[i], a[j]] = [a[j], a[i]]; } return a; };
function quiz(list, done, exam) {
  layout(false); let i = 0, ok = 0; const wrong = [];
  const show = () => {
    const [q, o, w] = list[i].q;
    panel.innerHTML = `<div class="quiz"><p class="note">Soalan ${i + 1} daripada ${list.length}</p><h2>${q}</h2><div class="opts">${shuffle(o.map((t, k) => [t, k])).map(([t, k]) => `<button data-k="${k}">${t}</button>`).join('')}</div><div id="ans"></div></div>`;
    const bs = [...panel.querySelectorAll('[data-k]')];
    bs.forEach(b => b.onclick = () => {
      const good = b.dataset.k === '0'; if (good) ok++; else wrong.push({ ...list[i], got: b.textContent });
      const nx = () => { if (++i < list.length) show(); else done(ok, wrong); };
      if (exam) return nx();
      bs.forEach(x => { x.disabled = true; if (x.dataset.k === '0') x.classList.add('yes'); }); if (!good) b.classList.add('no');
      $('ans').innerHTML = `<div class="fb"><p><span class="${good ? 'good' : 'bad'}">${good ? 'Betul.' : 'Belum tepat.'}</span> ${w}</p></div><button class="go" id="nx">${i + 1 < list.length ? 'Soalan seterusnya' : 'Lihat keputusan'}</button>`;
      $('nx').onclick = nx; $('nx').focus();
    });
  }; show();
}
function startExam() {
  cancelAnimationFrame(raf); G = { exam: 1 }; snap(); enter('Peperiksaan'); $('prog').hidden = true;
  const bank = [...LV.flatMap((l, i) => l.quiz.map(q => ({ q, lv: i }))), ...EXTRA.map(q => ({ q }))];
  quiz(shuffle(bank).slice(0, 20), (ok, wrong) => {
    const p = ok * 5; save.exam = Math.max(save.exam, p); persist();
    panel.innerHTML = `<div class="quiz"><p class="num" style="font-size:96px;margin:0">${p}%</p><h2>${p >= 80 ? 'Lulus. Awak faham scribe.' : 'Belum lulus. Sasaran 80%.'}</h2><p style="margin-top:12px">${ok} daripada 20 betul.</p>${wrong.length ? '<h3>Yang perlu diulang kaji</h3>' : ''}${wrong.map(x => `<div class="fb"><p><b>${x.q[0]}</b></p><p>Jawapan awak: ${x.got}</p><p><span class="good">${x.q[1][0]}.</span> ${x.q[2]}</p>${x.lv != null ? `<p class="note">Tahap ${x.lv + 1}: ${LV[x.lv].t}</p>` : ''}</div>`).join('')}<div class="row"><button class="go" id="n1">Cuba lagi</button><button id="n3">Peta</button></div></div>`;
    $('n1').onclick = startExam; $('n3').onclick = home; scrollTo(0, 0);
  }, 1);
}

/* ---------- Kanvas ---------- */
let W = 700, H = 440, redraw = () => { };
function size(h) { const w = Math.max(280, cv.parentNode.clientWidth), d = Math.min(3, devicePixelRatio || 1); W = w; H = h; cv.style.height = h + 'px'; cv.width = w * d; cv.height = h * d; cx.setTransform(d, 0, 0, d, 0, 0); }
const rs = new ResizeObserver(() => { if (!$('stage').hidden && G && !$('game').hidden) redraw(); }); rs.observe($('stage'));
const poly = (c, pts, fill) => { c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.closePath(); c.fillStyle = fill; c.fill(); };
const line = (c, pts, col, w = 2, dash = []) => { c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.strokeStyle = col; c.lineWidth = w; c.setLineDash(dash); c.lineJoin = 'round'; c.stroke(); c.setLineDash([]); };
function tag(c, t, x, y, o = {}) { // label dalam kotak, sentiasa kekal dalam kanvas
  c.font = `600 ${o.s || 15}px Barlow, sans-serif`; c.textAlign = 'left'; c.textBaseline = 'middle'; const w = c.measureText(t).width + 16, h = (o.s || 15) + 11;
  x = clamp(x - w / 2, 4, W - w - 4); y = clamp(y - h / 2, 4, H - h - 4); c.fillStyle = o.bg || '#fff'; c.beginPath(); c.roundRect(x, y, w, h, 5); c.fill(); c.fillStyle = o.fg || C.ink; c.fillText(t, x + 8, y + h / 2 + 1);
}

/* ---------- Scribe: model ---------- */
class Sim {
  constructor(t) {
    this.t = t; this.max = Math.max(...t.s); this.R = t.T + t.need - this.max; this.vw = 12; this.vmax = t.T + t.need + 10;
    this.tilt = t.tilt ? pick([-1, 1]) * R(6, 9) : 0; this.tiltMin = -R(11, 16); this.tiltMax = R(11, 16);
    this.c = 5; this.hold = t.hold ? null : 0; this.bevel = t.bevel ? null : 0; this.reset();
  }
  reset() { this.d = new Float64Array(N + 1); this.tr = new Uint8Array(N + 1); this.ln = null; this.sh = 0; this.f = .5; this.cv = 0; this.seen = 0; }
  base(i) { if (this._k !== this.tilt) { this._k = this.tilt; this.b0 = Math.max(...this.t.s.map((s, j) => s - this.tilt * (j / N - .5))); } return this.b0 + this.tilt * (i / N - .5); }
  gap(i) { return this.base(i) + this.d[i] - this.t.s[i] - this.sh; }
  maxGap() { let m = 0; for (let i = 0; i <= N; i++) m = Math.max(m, this.base(i) - this.t.s[i]); return m; }
  overlap(i) { return this.base(i) + this.R - this.sh - this.t.T; }
  slope(i) { const s = this.t.s, a = Math.max(0, i - 1), b = Math.min(N, i + 1); return (s[b] - s[a]) / ((b - a) / N * this.t.L); }
  pen(i) { const s = this.t.s[i]; if (!this.hold) return [i / N, s + this.c]; const k = this.slope(i), q = Math.hypot(1, k); return [i / N - k / q * this.c / this.t.L, s + this.c / q]; }
  makeLine() { // garisan sebagai kedalaman dari tepi asal bahan
    const v = new Float64Array(N + 1).fill(-1); let p = this.pen(0);
    for (let i = 1; i <= N; i++) { const q = this.pen(i), a = p[0] * N, b = q[0] * N; for (let j = Math.max(0, Math.ceil(Math.min(a, b))); j <= Math.min(N, Math.max(a, b)); j++) { const k = b === a ? 0 : (j - a) / (b - a); v[j] = Math.max(v[j], p[1] + k * (q[1] - p[1])); } p = q; }
    for (let i = 0; i <= N; i++) if (v[i] < 0) v[i] = this.t.s[i] + this.c;
    this.ln = v.map((x, i) => x - this.base(i));
  }
  fit() { let m = 1e9; this.touch = 0; for (let i = 0; i <= N; i++) { const g = this.base(i) + this.d[i] - this.t.s[i]; if (g < m) { m = g; this.touch = i; } } return m; }
  resid() { // baki jurang selepas dirapatkan; jiran dekat diambil supaya bentuk bertingkat dinilai adil
    const sh = this.sh, out = []; this.sh = this.fit(); for (let i = 0; i <= N; i++) { let g = 1e9; for (let k = -3; k <= 3; k++) { const j = clamp(i + k, 0, N); g = Math.min(g, this.base(j) + this.d[j] - this.t.s[i] - this.sh); } out.push(Math.max(0, g)); } this.fitSh = this.sh; this.sh = sh; return out;
  }
  waste() { let m = 0; for (let i = 0; i <= N; i++) m = Math.max(m, this.ln[i] - this.d[i]); return m; }
}
/* ---------- Scribe: lukisan ---------- */
const vert = t => t.side === 'left' || t.side === 'right';
const horizH = () => W < 560 ? 390 : 450;
function mapper(S) {
  const t = S.t, p = 24, k = (vert(t) ? W : H) / (S.vw + S.vmax);
  const P = (f, v) => vert(t) ? [t.side === 'right' ? W - (v + S.vw) * k : (v + S.vw) * k, H - p - f * (H - 2 * p)] : [p + f * (W - 2 * p), t.side === 'top' ? (v + S.vw) * k : H - (v + S.vw) * k];
  const Q = (x, y) => vert(t) ? [(H - p - y) / (H - 2 * p), (t.side === 'right' ? W - x : x) / k - S.vw] : [(x - p) / (W - 2 * p), (t.side === 'top' ? y : H - y) / k - S.vw];
  return { P, Q, k };
}
function drawScribe(S, m = {}) {
  size(vert(S.t) ? (W < 560 ? 430 : 520) : horizH()); if (vert(S.t)) { } scene(cx, S, m);
  if (m.loupe) { // kanta pembesar supaya jari tak melindungi bilah
    const M = mapper(S), [x, y] = M.P(S.f, S.cv), r = 68, lx = x < W / 2 ? W - r - 10 : r + 10, ly = y < H / 2 ? H - r - 10 : r + 10, z = 2.6;
    cx.save(); cx.beginPath(); cx.arc(lx, ly, r, 0, 7); cx.clip(); cx.translate(lx, ly); cx.scale(z, z); cx.translate(-x, -y); scene(cx, S, { ...m, mini: 1 }); cx.restore();
    cx.beginPath(); cx.arc(lx, ly, r, 0, 7); cx.lineWidth = 5; cx.strokeStyle = C.ink; cx.stroke();
  }
}
function scene(c, S, m) {
  const t = S.t, { P, k } = mapper(S), idx = []; for (let i = 0; i <= N; i += 1) idx.push(i);
  c.fillStyle = C.room; c.fillRect(-W, -H, 3 * W, 3 * H);
  const far = S.vmax + 4;
  // kabinet, atau lantai depan kabinet dalam pandangan pelan
  if (t.plan) { poly(c, [P(-.2, t.T), P(1.2, t.T), P(1.2, far), P(-.2, far)], '#e3cdb9'); }
  else {
    poly(c, [P(-.2, t.T), P(1.2, t.T), P(1.2, far), P(-.2, far)], C.cab);
    const n = 3; for (let i = 0; i < n; i++) { const a = .02 + i / n * .98, b = a + .98 / n - .03; line(c, [P(a, t.T + 7), P(b, t.T + 7), P(b, far + 9)], C.cabL, 2); line(c, [P(a, far + 9), P(a, t.T + 7)], C.cabD, 3); }
  }
  // bahan
  const e = i => S.base(i) + S.d[i] - S.sh, o = i => S.base(i) + S.R - S.sh;
  c.save(); c.shadowColor = 'rgba(60,30,10,.35)'; c.shadowBlur = m.mini ? 0 : 9; c.shadowOffsetY = 3; poly(c, [...idx.map(i => P(i / N, e(i))), P(1, o(N)), P(0, o(0))], C.wood); c.restore();
  c.save(); c.beginPath(); idx.forEach(i => { const p = P(i / N, e(i)); i ? c.lineTo(...p) : c.moveTo(...p); }); c.lineTo(...P(1, o(N))); c.lineTo(...P(0, o(0))); c.closePath(); c.clip();
  for (let g = 0; g < 9; g++) { const q = []; for (let i = 0; i <= N; i += 12) q.push(P(i / N, S.base(i) - S.sh + S.R * (g + .5) / 9 + Math.sin(i / 34 + g * 1.900) * 1.300)); line(c, q, C.woodD, g % 3 ? 1 : 1.800); }
  if (S.ln && !m.fitted) { // kawasan buangan berlorek
    c.beginPath(); idx.forEach(i => { const p = P(i / N, S.base(i) - S.sh); i ? c.lineTo(...p) : c.moveTo(...p); }); for (let i = N; i >= 0; i--) c.lineTo(...P(i / N, S.base(i) - S.sh + (S.tr[i] ? Math.max(0, S.ln[i]) : 0))); c.closePath(); c.fillStyle = 'rgba(214,50,30,.2)'; c.fill();
  }
  c.restore(); line(c, [P(0, o(0)), P(1, o(N))], '#8a5f2a', 2);
  // garis sasaran
  line(c, [P(-.2, t.T), P(1.2, t.T)], '#fff', 5); line(c, [P(-.2, t.T), P(1.2, t.T)], C.red, 2.500, [9, 6]);
  // permukaan
  const fl = t.side === 'bottom', ce = t.side === 'top' && !t.plan, col = fl ? C.floor : ce ? C.ceil : C.wall, cd = fl ? C.floorD : ce ? C.ceilD : C.wallD;
  const sp = [P(-.2, t.s[0]), ...idx.map(i => P(i / N, t.s[i])), P(1.2, t.s[N])]; poly(c, [...sp, P(1.2, -30), P(-.2, -30)], col);
  c.save(); c.beginPath(); sp.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); c.lineTo(...P(1.2, -30)); c.lineTo(...P(-.2, -30)); c.closePath(); c.clip();
  for (let g = 0; g < 12; g++) line(c, [P(g / 11 - .02, -14), P(g / 11 + (fl ? 0 : .03), 30)], cd, fl ? 3 : 1.500); c.restore(); line(c, sp, cd, 3);
  // garisan pensel
  if (S.ln) { c.beginPath(); let on = 0; idx.forEach(i => { const ok = S.tr[i] && S.ln[i] >= 0 && S.ln[i] >= S.d[i] - .15; if (!ok) { on = 0; return; } const p = P(i / N, S.base(i) - S.sh + S.ln[i]); on ? c.lineTo(...p) : c.moveTo(...p); on = 1; }); if (!m.fitted) { c.strokeStyle = C.ink; c.lineWidth = m.mini ? 1 : 2; c.stroke(); } }
  // jurang selepas dirapatkan
  if (m.fitted) {
    c.beginPath(); idx.forEach(i => { const p = P(i / N, t.s[i]); i ? c.lineTo(...p) : c.moveTo(...p); }); for (let i = N; i >= 0; i--) c.lineTo(...P(i / N, Math.max(t.s[i], e(i)))); c.closePath(); c.fillStyle = 'rgba(214,50,30,.75)'; c.fill();
    if (S.showTouch) { const p = P(S.touch / N, t.s[S.touch]); c.beginPath(); c.arc(p[0], p[1], 9, 0, 7); c.fillStyle = C.tape; c.fill(); c.lineWidth = 3; c.strokeStyle = C.ink; c.stroke(); const q = P(S.touch / N, t.s[S.touch] + 14); tag(c, 'Kena di sini', q[0], q[1], { bg: C.tape }); }
  }
  if (m.mini) { if (m.saw) { const p = P(S.f, S.cv); c.beginPath(); c.arc(p[0], p[1], 2.200, 0, 7); c.fillStyle = C.red; c.fill(); } return; }
  const i = clamp(Math.round(S.f * N), 0, N);
  if (m.ruler) {
    const a = P(S.f, t.s[i]), b = P(S.f, S.base(i)), z = P(S.f, S.base(i) + S.R), T = P(S.f, t.T), n = vert(t) ? [0, 1] : [1, 0], w = 9;
    poly(c, [[a[0] - n[0] * w, a[1] - n[1] * w], [a[0] + n[0] * w, a[1] + n[1] * w], [b[0] + n[0] * w, b[1] + n[1] * w], [b[0] - n[0] * w, b[1] - n[1] * w]], C.tape);
    line(c, [a, b], C.red, 2); line(c, [[a[0] - n[0] * 14, a[1] - n[1] * 14], [a[0] + n[0] * 14, a[1] + n[1] * 14]], C.ink, 3); line(c, [[b[0] - n[0] * 14, b[1] - n[1] * 14], [b[0] + n[0] * 14, b[1] + n[1] * 14]], C.ink, 3);
    line(c, [T, z], C.ink, 4); const g = Math.max(0, S.base(i) - t.s[i]), off = vert(t) ? [0, S.f > .85 ? 32 : -32] : [S.f > .5 ? -70 : 70, 0], mid = P(S.f, S.base(i) + 9);
    tag(c, `Jurang ${mm(g)} mm`, mid[0] + off[0], mid[1] + off[1] - (vert(t) ? 0 : 0), { bg: C.tape, s: 17 }); const m2 = P(S.f, t.T + S.overlap(i) / 2); tag(c, `Lebihan ${mm(S.overlap(i))} mm`, m2[0] + off[0], m2[1] - off[1] * 1, { s: 15 });
  }
  if (m.compass) {
    const a = P(S.f, t.s[i]), pn = S.pen(i), b = P(pn[0], pn[1]); let h = vert(t) ? [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 105] : [(a[0] + b[0]) / 2 + 105, (a[1] + b[1]) / 2]; if (h[1] < 14) h[1] += 210; if (h[0] > W - 14) h[0] -= 210;
    const g = c.createLinearGradient(h[0] - 8, h[1], h[0] + 8, h[1]); g.addColorStop(0, '#dfe6ea'); g.addColorStop(1, C.steelD);
    line(c, [a, h], C.ink, 11); line(c, [b, h], C.ink, 11); line(c, [a, h], g, 7); line(c, [b, h], C.tape, 7);
    c.beginPath(); c.arc(h[0], h[1], 13, 0, 7); c.fillStyle = C.red; c.fill(); c.lineWidth = 3; c.strokeStyle = C.ink; c.stroke(); c.beginPath(); c.arc(h[0], h[1], 4, 0, 7); c.fillStyle = '#fff'; c.fill();
    for (const [p, q] of [[a, C.steelD], [b, C.ink]]) { c.beginPath(); c.arc(p[0], p[1], 5, 0, 7); c.fillStyle = q; c.fill(); c.lineWidth = 2; c.strokeStyle = '#fff'; c.stroke(); }
  }
  if (m.saw || m.plane) {
    const v = m.plane ? S.base(i) + S.d[i] : S.cv, p = P(S.f, v), q = P(S.f, v - 1), out = [q[0] - p[0], q[1] - p[1]], l = Math.hypot(...out) || 1; c.save(); c.translate(p[0], p[1]); c.rotate(Math.atan2(out[1], out[0]) + Math.PI / 2);
    if (m.plane) { c.fillStyle = C.ink; c.beginPath(); c.roundRect(-46, -30, 92, 30, 6); c.fill(); c.fillStyle = C.red; c.beginPath(); c.roundRect(-42, -27, 84, 20, 4); c.fill(); c.fillStyle = C.steel; c.fillRect(-42, -7, 84, 5); c.fillStyle = C.wood; c.beginPath(); c.roundRect(12, -40, 16, 22, 7); c.fill(); }
    else { c.fillStyle = C.ink; c.beginPath(); c.roundRect(-19, -72, 38, 62, 9); c.fill(); c.fillStyle = C.tape; c.beginPath(); c.roundRect(-16, -69, 32, 44, 7); c.fill(); c.fillStyle = C.steel; c.fillRect(-16, -23, 32, 9); c.fillStyle = C.steelD; c.fillRect(-2, -14, 4, 14); c.beginPath(); c.arc(0, 0, 4, 0, 7); c.fillStyle = C.red; c.fill(); }
    c.restore();
  }
  // nama
  if (!m.ruler) { const at = m.saw || m.plane || m.compass || m.fitted ? (S.f > .5 ? .13 : .87) : .8, a2 = vert(t) ? .97 : at; const pw = P(vert(t) ? .03 : at, -S.vw / 2 + 1); tag(c, t.surf, pw[0], pw[1], { bg: cd, fg: ce ? C.ink : '#fff', s: 14 }); const pt = P(a2, t.T + (vert(t) ? 4 : 9)); tag(c, 'Sasaran: ' + t.target, pt[0], pt[1], { bg: C.red, fg: '#fff', s: 14 }); const pb = P(vert(t) ? .1 : 1 - at, S.max - S.sh + S.R * (vert(t) ? .5 : .6)); tag(c, t.piece, pb[0], pb[1], { s: 14, bg: '#fff3d9' }); }
}
const NOTE = t => `${t.plan ? 'Pandangan dari atas. ' : 'Pandangan dari depan. '}Lebar jurang dibesarkan supaya nampak jelas.`;

/* ---------- Belajar: demo automatik ---------- */
function learn() {
  layout(true); const t = G.tasks.find(x => x.type === 'scribe'), S = new Sim(t); S.hold = 0; S.bevel = 0; const t0 = S.tilt || 0;
  const ph = [...(t.tilt ? [['Tegak', 'Laraskan bahan sampai waterpas betul. Tepi luar mesti selari dengan garis sasaran.', 1800]] : []), ['Ukur', 'Cari jurang terbesar dan ukur lebihan pada garis sasaran.', 3400], ['Kompas', `Buka kompas ${t.need} mm, sama dengan jarak bahan perlu bergerak.`, 1700], ['Guris', 'Jarum ikut permukaan, pensel lukis bentuknya atas bahan. Arah kompas tak berubah.', 3600], ['Potong', 'Potong di sebelah buangan, kemudian ketam sampai garisan.', 3400], ['Rapat', 'Tolak masuk. Tepi dalam rapat, tepi luar jatuh tepat pada sasaran.', 1600]];
  let k = 0, u = 0, play = !calm, last = 0; S.c = 5;
  const set = () => {
    S.reset(); const n = ph[k][0], x = clamp(u, 0, 1), after = nm => k > ph.findIndex(p => p[0] === nm), m = {};
    S.tilt = !t.tilt || after('Tegak') ? 0 : t0 * (1 - x); S.c = after('Kompas') ? t.need : n === 'Kompas' ? 3 + x * (t.need - 3) : 3;
    if (n === 'Ukur') { m.ruler = 1; S.f = x; }
    if (n === 'Kompas') { m.compass = 1; S.f = 0; }
    if (n === 'Guris' || after('Guris')) { S.makeLine(); const q = after('Guris') ? 1 : x; for (let i = 0; i <= N * q; i++) S.tr[i] = 1; if (n === 'Guris') { m.compass = 1; S.f = q; } }
    if (n === 'Potong' || after('Potong')) { const q = after('Potong') ? 1 : x; for (let i = 0; i <= N * q; i++) S.d[i] = S.ln[i]; if (n === 'Potong') { m.saw = 1; S.f = q; const i = Math.round(q * N); S.cv = S.base(i) + S.ln[i]; } }
    if (n === 'Rapat') { S.sh = S.fit() * x; if (x >= 1) m.fitted = 1; S.f = .5; }
    drawScribe(S, m);
  };
  const mark = () => { panel.querySelectorAll('[data-p]').forEach(b => { b.classList.toggle('on', +b.dataset.p === k); }); $('cap').textContent = ph[k][1]; $('pp').textContent = play ? 'Jeda' : 'Main'; };
  panel.innerHTML = `<h2>${G.L.s}</h2><ul>${G.L.learn.map(x => `<li>${x}</li>`).join('')}</ul><div class="chips">${ph.map((p, i) => `<button data-p="${i}">${p[0]}</button>`).join('')}<button id="pp"></button></div><div class="cap" id="cap" aria-live="off"></div><div class="row"><button class="go" id="go">Cuba sendiri</button></div>`;
  $('note').textContent = NOTE(t);
  panel.querySelectorAll('[data-p]').forEach(b => b.onclick = () => { k = +b.dataset.p; play = false; u = ph[k][0] === 'Guris' || ph[k][0] === 'Potong' ? .6 : ph[k][0] === 'Ukur' ? .5 : 1; set(); mark(); });
  $('pp').onclick = () => { play = !play; last = 0; mark(); if (play) { if (u >= 1) { u = 0; } raf = requestAnimationFrame(tick); } };
  $('go').onclick = () => { G.part = 1; goPart(); };
  const tick = now => { if (!play) return; if (last) u += Math.min(60, now - last) / ph[k][2]; last = now; if (u > (k === ph.length - 1 ? 2.2 : 1.12)) { u = 0; k = (k + 1) % ph.length; mark(); } set(); raf = requestAnimationFrame(tick); };
  redraw = set; if (!play) { k = ph.findIndex(p => p[0] === 'Guris'); u = .6; } mark(); set(); if (play) raf = requestAnimationFrame(tick);
  act = null; cv.style.touchAction = 'auto';
}

/* ---------- Scribe: main ---------- */
let act = null; // pengendali seret semasa: {down, move, up}
const at = ev => { const r = cv.getBoundingClientRect(); return [(ev.clientX - r.left) * W / r.width, (ev.clientY - r.top) * H / r.height]; };
let held = false;
cv.addEventListener('pointerdown', e => { if (!act) return; held = true; cv.setPointerCapture(e.pointerId); act.down(...at(e)); });
cv.addEventListener('pointermove', e => { if (act && held) act.move(...at(e)); });
for (const n of ['pointerup', 'pointercancel']) cv.addEventListener(n, () => { if (act && held && act.up) act.up(); held = false; });
cv.addEventListener('keydown', e => { const d = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[e.key]; if (!act || !act.key || !d) return; e.preventDefault(); act.key(...d); });

function playScribe(t) {
  const S = G.st = new Sim(t), M = () => mapper(S); let stepN, mode = {}, tool = 'saw', warned = false;
  $('note').textContent = NOTE(t);
  cv.setAttribute('aria-label', `Simulasi scribe ${t.piece} ke ${t.surf}. Guna anak panah untuk gerakkan alat.`);
  redraw = () => drawScribe(S, mode); const draw = () => redraw();
  const seg = (id, lab, opts) => `<div class="lab">${lab}</div><div class="seg" id="${id}">${opts.map((o, i) => `<button data-v="${i}" class="${S[id] === i ? 'on' : ''}" aria-pressed="${S[id] === i}">${o}</button>`).join('')}</div>`;
  const bindSeg = (id, cb) => $(id).querySelectorAll('button').forEach(b => b.onclick = () => { S[id] = +b.dataset.v; $(id).querySelectorAll('button').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); }); cb && cb(); draw(); });
  const go = f => { stepN = f; act = null; held = false; cv.style.touchAction = 'none'; f(); draw(); };
  const flip = vert(t) ? (dx, dy) => [-dy / 60, 0] : dx => [dx / 60, 0];

  const tilt = () => {
    mode = {}; panel.innerHTML = `<h2>${vert(t) && !t.plan ? 'Tegakkan bahan' : t.plan ? 'Selarikan bahan' : 'Araskan bahan'}</h2><p>${t.plan ? 'Tepi luar mesti selari dengan garis sasaran, iaitu sama lebihan di kedua hujung.' : 'Laraskan sampai buih berada di tengah. Permukaan boleh senget, bahan tak boleh.'}</p>
    <svg id="vial" ${t.plan ? 'hidden' : ''} viewBox="0 0 300 70" style="width:100%;max-width:340px;display:block" aria-hidden="true"><rect width="300" height="70" rx="8" fill="#ffc919"/><rect x="50" y="15" width="200" height="40" rx="20" fill="#d3ec6c" stroke="#201a17" stroke-width="3"/><ellipse id="bub" cx="150" cy="33" rx="21" ry="12" fill="#fbffe6" stroke="#6f8a1c" stroke-width="2"/><path d="M126 15v40M174 15v40" stroke="#201a17" stroke-width="3"/></svg>
    <label for="tl">Laras ${t.piece.toLowerCase()}</label><input type="range" id="tl" min="${S.tiltMin}" max="${S.tiltMax}" step="any"><div class="row"><button id="a" aria-label="Laras sedikit ke satu arah">− halus</button><button id="b" aria-label="Laras sedikit ke arah lain">+ halus</button></div><div class="row"><button class="go" id="ok">Tahan, teruskan</button></div>`;
    const tl = $('tl'), up = () => { S.tilt = +tl.value; $('bub').setAttribute('cx', 150 + clamp(S.tilt * 9, -74, 74)); draw(); }; tl.value = S.tilt; tl.oninput = up; up();
    $('a').onclick = () => { tl.value = +tl.value - .3; up(); }; $('b').onclick = () => { tl.value = +tl.value + .3; up(); }; $('ok').onclick = () => go(measure);
  };
  const measure = () => {
    S.d.fill(0); S.tr.fill(0); S.ln = null; S.sh = 0; S.f = .5; mode = { ruler: 1 }; let seen = 0;
    panel.innerHTML = `<h2>Ukur, kemudian set kompas</h2><p>Seret pembaris sepanjang ${t.surf.toLowerCase()}. ${t.over ? `Overhang yang dikehendaki ${t.over} mm; lebihan ialah overhang sekarang tolak ${t.over}.` : 'Lebihan ialah jarak bahan perlu bergerak untuk sampai ke sasaran.'}</p><div class="read">${t.help ? '<div>Jurang terbesar dijumpai<b id="mx">0 mm</b></div>' : ''}${t.over ? '<div>Overhang sekarang<b id="oh"></b></div>' : ''}</div>
    <label for="cp">Bukaan kompas: <output id="co"></output></label><input type="range" id="cp" min="3" max="45" step="0.5" value="${S.c}">
    ${t.hold ? seg('hold', 'Cara pegang kompas', ['Tetap searah dengan gerak bahan', 'Berpusing ikut lekuk permukaan']) : ''}<div class="row"><button class="go" id="ok">Mula mengguris</button></div><p class="note bad" id="er"></p>`;
    const up = () => { const i = Math.round(clamp(S.f, 0, 1) * N); seen = Math.max(seen, S.base(i) - t.s[i]); if ($('mx')) $('mx').textContent = mm(seen) + ' mm'; if ($('oh')) $('oh').textContent = mm(t.over + S.overlap(i)) + ' mm'; draw(); };
    const mv = (x, y) => { S.f = clamp(M().Q(x, y)[0], 0, 1); up(); };
    act = { down: mv, move: mv, key: (dx, dy) => { S.f = clamp(S.f + flip(dx, dy)[0], 0, 1); up(); } };
    const co = () => { S.c = +$('cp').value; $('co').textContent = mm(S.c) + ' mm'; }; $('cp').oninput = () => { co(); mode = { compass: 1 }; draw(); mode = { ruler: 1 }; }; co(); if (t.hold) bindSeg('hold'); up();
    $('ok').onclick = () => { if (S.hold === null) { $('er').textContent = 'Pilih cara pegang kompas dulu.'; return; } go(trace); };
  };
  const trace = () => {
    mode = { compass: 1 }; S.f = 0; S.makeLine(); let last = null; warned = false;
    panel.innerHTML = `<h2>Guris bentuk</h2><p>Seret kompas dari hujung ke hujung. Jarum kekal pada permukaan, pensel menanda bahan.</p><div class="read"><div>Siap diguris<b id="pc">0%</b></div><div>Bukaan kompas<b>${mm(S.c)} mm</b></div></div><p id="w" class="bad"></p><div class="row"><button class="go" id="ok" disabled>Potong</button><button id="re">Padam, set semula kompas</button></div>`;
    const to = (f, draws) => {
      f = clamp(f, 0, 1); const j = Math.round(f * N); if (draws && last !== null) { for (let i = Math.min(last, j); i <= Math.max(last, j); i++) S.tr[i] = 1; let off = 0; for (let i = 0; i <= N; i++) if (S.tr[i] && S.ln[i] < 0) off++; if (off > 2 && !warned) { warned = true; $('w').textContent = 'Pensel terkeluar dari bahan. Kompas lebih kecil daripada jurang di sini, jadi garisan putus. Set semula kompas.'; } }
      last = j; S.f = f; const pc = S.tr.reduce((a, b) => a + b, 0) / (N + 1); $('pc').textContent = Math.floor(pc * 100) + '%'; if (pc > .985) { S.tr.fill(1); $('pc').textContent = '100%'; $('ok').disabled = false; } draw();
    };
    act = { down: (x, y) => { last = null; to(M().Q(x, y)[0], 0); }, move: (x, y) => to(M().Q(x, y)[0], 1), key: (dx, dy) => to(S.f + flip(dx, dy)[0], 1) };
    $('ok').onclick = () => go(cut); $('re').onclick = () => go(measure);
  };
  const cut = () => {
    S.sh = 0; S.cv = S.base(0) + S.d[0]; S.f = S.f > .5 ? 1 : 0; let li = null, lv = 0;
    panel.innerHTML = `<h2>Potong sampai garisan</h2><p>Seret jigsaw di kawasan merah, sebelah luar garisan. Tinggalkan sedikit, kemudian ketam. Ketam berhenti sendiri di garisan.</p>${t.bevel ? seg('bevel', 'Sudut potongan', ['Back-bevel: belakang dilarikan', 'Front-bevel: muka depan dilarikan', 'Tegak 90°']) : ''}
    <div class="lab">Alat</div><div class="chips" id="tool"><button data-t="saw">Jigsaw</button><button data-t="plane">Ketam</button></div><div class="read"><div>Baki buangan paling tebal<b id="ws"></b></div><div>Terlebih potong<b id="ov"></b></div></div><p id="w" class="bad"></p><div class="row"><button class="go" id="ok">Cuba rapatkan</button><button id="nw">Ganti bahan baru</button></div>`;
    const stat = () => { let o = 0; for (let i = 0; i <= N; i++) o = Math.max(o, S.d[i] - Math.max(0, S.ln[i])); $('ws').textContent = mm(Math.max(0, S.waste())) + ' mm'; $('ov').textContent = mm(o) + ' mm'; draw(); };
    const setT = x => { tool = x; mode = x === 'saw' ? { saw: 1 } : { plane: 1 }; $('tool').querySelectorAll('button').forEach(b => { b.classList.toggle('on', b.dataset.t === x); b.setAttribute('aria-pressed', b.dataset.t === x); }); draw(); };
    const lim = (f, v) => { const i = Math.round(clamp(f, 0, 1) * N), g = S.base(i) + Math.max(0, S.ln[i]); return Math.min(v, g + 6); };
    const to = (f, v, cuts) => {
      f = clamp(f, 0, 1); const j = Math.round(f * N);
      if (tool === 'saw') { v = lim(f, v); if (cuts && li !== null) for (let i = Math.min(li, j), e = Math.max(li, j); i <= e; i++) { const k = j === li ? 1 : (i - li) / (j - li); S.d[i] = Math.max(S.d[i], lv + k * (v - lv) - S.base(i)); } S.cv = v; lv = v; }
      else if (cuts && li !== null) { const w = 11, am = Math.abs(j - li) * .045; let thick = 0; for (let i = Math.max(0, j - w); i <= Math.min(N, j + w); i++) { const lf = S.ln[i] - S.d[i]; if (lf <= 0) continue; if (lf > 5) { thick = 1; continue; } S.d[i] += Math.min(lf, am); } $('w').textContent = thick ? 'Terlalu tebal untuk ketam. Potong dengan jigsaw dulu.' : ''; }
      li = j; S.f = f; stat();
    };
    act = { down: (x, y) => { const [f, v] = M().Q(x, y); li = null; mode.loupe = tool === 'saw'; to(f, v, 0); }, move: (x, y) => { const [f, v] = M().Q(x, y); to(f, v, 1); }, up: () => { mode.loupe = 0; draw(); },
      key: (dx, dy) => { const q = vert(t) ? [-dy, t.side === 'right' ? -dx : dx] : [dx, t.side === 'top' ? dy : -dy]; to(S.f + q[0] / 90, S.cv + q[1] * .4, 1); } };
    if (t.bevel) bindSeg('bevel'); $('tool').querySelectorAll('button').forEach(b => b.onclick = () => { setT(b.dataset.t); });
    $('nw').onclick = () => { S.reset(); go(t.tilt ? tilt : measure); };
    $('ok').onclick = () => { if (S.bevel === null) { $('w').textContent = 'Pilih sudut potongan dulu.'; return; } go(fit); }; setT(S.waste() > 3 ? 'saw' : 'plane'); stat();
  };
  const fit = () => {
    cv.style.touchAction = 'auto'; const r = S.resid(), g = Math.max(...r), sh = S.fitSh, ws = S.waste(); mode = { fitted: 1 }; S.showTouch = false;
    panel.innerHTML = `<h2>Cuba rapatkan</h2><div class="read"><div>Celah terbesar<b>${mm(g)} mm</b></div><div>Baki ke sasaran<b>${mm(S.R + S.b0 - sh - t.T)} mm</b></div></div><p>${g <= 1.5 ? 'Rapat di seluruh panjang.' : ws > .4 ? 'Titik kuning menahan bahan. Ketam lagi di situ sebelum menilai.' : 'Garisan sudah habis dipotong, tetapi masih ada celah. Nilai untuk tahu puncanya.'}</p><div class="row"><button class="go" id="ok">Nilai kerja</button><button id="bk">Ketam lagi</button></div>`;
    $('ok').onclick = () => go(() => grade(r, sh)); $('bk').onclick = () => go(cut);
    const t0 = performance.now(), D = calm ? 1 : 700; const an = now => { const x = clamp((now - t0) / D, 0, 1); S.sh = sh * (1 - (1 - x) ** 3); S.showTouch = x === 1 && g > 1; draw(); if (x < 1) raf = requestAnimationFrame(an); }; raf = requestAnimationFrame(an);
  };
  const grade = (r, sh) => {
    cancelAnimationFrame(raf); S.sh = sh; mode = { fitted: 1 }; cv.style.touchAction = 'auto'; S.showTouch = false; const srt = [...r].sort((a, b) => a - b), g = srt[N - 2], ti = Math.abs(S.tilt), df = S.b0 + S.R - sh - t.T, b = []; let s = 3;
    if (g <= 1.5) b.push(['good', `Celah ${mm(g)} mm. Cukup rapat, tinggal garis sealant nipis.`]); else { s -= g > 6 ? 3 : g > 3 ? 2 : 1; const cz = t.hold && S.hold === 1 ? 'Kompas berpusing ikut lekuk, jadi garisan lari di bahagian bertingkat. Kekalkan arah kompas searah gerak bahan.' : S.ln.some(x => x < -.3) ? 'Kompas lebih kecil daripada jurang terbesar, jadi sebahagian tepi tak bergaris dan tak dipotong.' : S.waste() > 1 ? 'Masih ada buangan yang menahan bahan. Ketam sampai garisan sebelum merapatkan.' : 'Jigsaw masuk melepasi garisan. Tinggalkan 1 mm dan habiskan dengan ketam.'; b.push(['bad', `Celah ${mm(g)} mm. ${cz}`]); }
    if (t.hold && S.hold === 1 && g <= 1.5) { s--; b.push(['bad', 'Kompas berpusing ikut lekuk. Kali ini larinya kecil, tetapi pada bentuk yang lebih tajam garisan akan jauh tersasar.']); }
    if (t.tilt) { if (ti > 1.2) { s--; b.push(['bad', `Bahan lari ${mm(ti)} mm dari tegak atau aras semasa diguris, jadi tepi luar tak selari dengan sasaran.`]); } else b.push(['good', 'Bahan tegak dan selari semasa diguris.']); }
    if (Math.abs(df) <= 2) b.push(['good', `Tepi luar kena sasaran (beza ${mm(Math.abs(df))} mm).`]); else { s -= Math.abs(df) > 6 ? 2 : 1; b.push(['bad', df > 0 ? `Masih lebih ${mm(df)} mm dari sasaran. Kompas perlu dibuka ${t.need} mm, awak set ${mm(S.c)} mm.` : `Terlajak ${mm(-df)} mm melepasi sasaran. Kompas sepatutnya ${t.need} mm, awak set ${mm(S.c)} mm.`]); }
    if (t.bevel) { if (S.bevel === 0) b.push(['good', 'Back-bevel betul: muka yang nampak kena dulu.']); else { s--; b.push(['bad', S.bevel === 1 ? 'Front-bevel terbalik: belakang kena dulu dan muka depan renggang.' : 'Potongan 90° mudah tersangkut di belakang bila dinding tak rata pada ketebalan panel. Guna back-bevel.']); } }
    s = clamp(s, 0, 3); panel.innerHTML = `<h2>${['Kena buat semula', 'Boleh guna, belum kemas', 'Kemas', 'Rapat sempurna'][s]}</h2>${stars(s, 1)}<div class="fb">${b.map(([k, x]) => `<p><span class="${k}">${k === 'good' ? 'Betul.' : 'Silap.'}</span> ${x}</p>`).join('')}</div><div class="row">${s ? '<button class="go" id="ok">Teruskan</button>' : ''}<button id="re">Cuba semula</button></div>`;
    if (s) $('ok').onclick = () => nextPart(s); $('re').onclick = () => { G.tasks = G.tasks.map((x, i) => i === G.part - 1 ? fresh(i) : x); goPart(); };
  };
  go(t.tilt ? tilt : measure);
}
const fresh = i => G.L.tasks()[i];

/* ---------- Aras kaki dan shim ---------- */
function playLegs(t) {
  const h = t.f.map(() => t.base), w = t.wall; act = null; cv.style.touchAction = 'auto'; let shown = false;
  $('note').textContent = (w ? 'Pandangan dari atas. ' : 'Pandangan dari depan. ') + 'Beza ketinggian dibesarkan.';
  cv.setAttribute('aria-label', w ? 'Benang lurus di depan dinding bengkok dengan empat titik skru' : 'Garis laser di atas lantai tak rata dengan empat kaki kabinet');
  const X = i => W * (.12 + i * .253);
  redraw = () => {
    size(W < 560 ? 390 : 450); const c = cx, k = W < 560 ? 2.4 : 3, sg = w ? -1 : 1, g0 = w ? 92 : H - 80, ref = w ? H - 62 : 46;
    c.fillStyle = C.room; c.fillRect(0, 0, W, H); const fy = i => g0 - sg * t.f[i] * k, ly = i => fy(i) - sg * ((h[i] - t.base) * k + (w ? 0 : 58));
    const pts = []; for (let x = 0; x <= W; x += 6) { let u = clamp((x - X(0)) / (X(1) - X(0)), 0, 2.999), i = Math.floor(u), q = (1 - Math.cos((u - i) * Math.PI)) / 2; pts.push([x, fy(i) * (1 - q) + fy(i + 1) * q]); }
    // tiga kabinet
    for (let i = 0; i < 3; i++) { const a = [X(i) + 3, ly(i)], b = [X(i + 1) - 3, ly(i + 1)], dy = sg * (w ? 118 : H < 400 ? 118 : 150); poly(c, [a, b, [b[0], b[1] - dy], [a[0], a[1] - dy]], C.cab); line(c, [[a[0] + 9, a[1] - sg * 9], [b[0] - 9, b[1] - sg * 9], [b[0] - 9, b[1] - dy + sg * 9], [a[0] + 9, a[1] - dy + sg * 9], [a[0] + 9, a[1] - sg * 9]], C.cabL, 2); line(c, [[a[0], a[1] - dy], [b[0], b[1] - dy]], C.wood, 7); }
    poly(c, [...pts, [W, w ? 0 : H], [0, w ? 0 : H]], w ? C.wall : C.floor); line(c, pts, w ? C.wallD : C.floorD, 3);
    for (let i = 0; i < 4; i++) { if (w) { if (h[i] > 0) { c.fillStyle = C.tape; c.fillRect(X(i) - 14, fy(i), 28, h[i] * k); line(c, [[X(i) - 14, ly(i)], [X(i) + 14, ly(i)]], C.ink, 2); } } else { c.fillStyle = C.ink; c.fillRect(X(i) - 6, ly(i), 12, fy(i) - ly(i)); c.fillRect(X(i) - 14, fy(i) - 6, 28, 7); c.fillRect(X(i) - 14, ly(i), 28, 5); } line(c, [[X(i), ref], [X(i), fy(i)]], C.red, 1.500, [4, 5]); }
    line(c, [[0, ref], [W, ref]], C.red, 3); for (let i = 0; i < 4; i++) { tag(c, t.read[i] + '', X(i), ref + (w ? 24 : -22), { bg: C.red, fg: '#fff', s: W < 460 ? 15 : 17 }); tag(c, 'ABCD'[i], X(i), w ? 22 : H - 22, { s: 17 }); }
  };
  const lo = Math.min(...t.read), ans = t.read.map(x => x - lo + t.base);
  panel.innerHTML = `<h2>${w ? 'Kira shim setiap titik' : 'Araskan kabinet dari titik tertinggi'}</h2><p>${w ? 'Nombor merah ialah jarak dari benang ke dinding (mm). Titik yang paling menonjol tak perlu shim.' : 'Nombor merah ialah jarak dari laser ke lantai (mm). Di titik lantai paling tinggi, kaki mesti 100 mm.'}</p><div class="legs">${[0, 1, 2, 3].map(i => `<div><label for="h${i}">${w ? 'Shim' : 'Kaki'} ${'ABCD'[i]} (mm)</label><input type="number" inputmode="numeric" id="h${i}" value="${t.base}" min="0" max="160"></div>`).join('')}</div><div class="row"><button class="go" id="ok">Semak</button></div><div id="res" aria-live="polite"></div>`;
  let miss = 0; [0, 1, 2, 3].forEach(i => $('h' + i).oninput = () => { const v = +$('h' + i).value; h[i] = clamp(v || 0, w ? 0 : 70, w ? 40 : 150); redraw(); });
  $('ok').onclick = () => {
    const v = [0, 1, 2, 3].map(i => +$('h' + i).value), e = v.map((x, i) => x - ans[i]), sp = Math.max(...e) - Math.min(...e);
    if (Math.max(...e.map(Math.abs)) <= 1) { const s = shown ? 1 : Math.max(1, 3 - miss); $('ok').disabled = true; $('res').innerHTML = `<div class="fb">${stars(s, 1)}<p><span class="good">Betul.</span> ${w ? 'Bahagian belakang kabinet kini satah lurus, carcass tak terpulas.' : 'Atas kabinet segaris. Kickboard akan menutup beza di bawah.'}</p></div><button class="go" id="nx">Teruskan</button>`; $('nx').onclick = () => nextPart(s); $('nx').focus(); return; }
    miss++; if (miss >= 3) shown = true;
    $('res').innerHTML = `<div class="fb"><p><span class="bad">Belum.</span> ${sp <= 1 ? (w ? 'Rata, tetapi semua shim terlalu tebal atau nipis. Titik paling menonjol mesti 0.' : 'Kabinet aras, tetapi tinggi asas salah. Titik lantai tertinggi mesti 100 mm.') : `Cari bacaan paling kecil dulu. ${w ? 'Shim = bacaan − bacaan paling kecil.' : 'Kaki = 100 + (bacaan − bacaan paling kecil).'}`}</p>${shown ? `<p>Kiraan: ${t.read.map((r, i) => `${'ABCD'[i]} = ${w ? '' : '100 + '}${r} − ${lo} = <b>${ans[i]}</b>`).join('; ')}.</p>` : ''}</div>`;
  };
  redraw();
}

/* ---------- Kiraan ---------- */
const DIM = (c, a, b, t, o = {}) => { line(c, [a, b], C.red, 2.500); const n = Math.atan2(b[1] - a[1], b[0] - a[0]); for (const [p, s] of [[a, 0], [b, Math.PI]]) { c.save(); c.translate(...p); c.rotate(n + s); poly(c, [[0, 0], [11, -5], [11, 5]], C.red); c.restore(); } tag(c, t, (a[0] + b[0]) / 2 + (o.dx || 0), (a[1] + b[1]) / 2 + (o.dy || 0), { bg: C.red, fg: '#fff', s: 16 }); };
const CD = {
  alcove(c, v) { const k = 2, m = v.c, x = q => (q - m) * k, l = W * .14, r = W * .84, y = [44, H / 2, H - 56]; c.fillStyle = C.wall; c.fillRect(0, 0, W, H); poly(c, [[l, 0], [r + x(v.t), 0], [r, y[1]], [r + x(v.b), H - 24], [l, H - 24]], C.room); c.fillStyle = C.floor; c.fillRect(0, H - 24, W, 24); [v.t, v.c, v.b].forEach((q, i) => DIM(c, [l, y[i]], [r + x(q), y[i]], q + ' mm')); },
  between(c, v) { const d = clamp((v.b - v.f) * 3, -40, 40), l = W * .13, r = W * .84; c.fillStyle = C.wall; c.fillRect(0, 0, W, H); poly(c, [[l, 60], [r + d, 60], [r, H], [l, H]], C.room); poly(c, [[l + 6, 66], [r + d - 6, 66], [r - 6, H - 90], [l + 6, H - 90]], C.wood); DIM(c, [l, 96], [r + d * .9, 96], `Belakang ${v.b} mm`); DIM(c, [l, H - 118], [r + d * .1, H - 118], `Depan ${v.f} mm`); tag(c, 'Countertop, pandangan atas', W / 2, H - 46); },
  square(c, v) { const e = (v.big ? -1 : 1) * 40, o = [W * .18, 56], a = [o[0] + e, H - 60], b = [W * .88, 56]; c.fillStyle = C.room; c.fillRect(0, 0, W, H); poly(c, [[0, 0], [W, 0], [W, o[1]], o, [a[0] + e * .3, H], [0, H]], C.wall); line(c, [[W, o[1]], o, [a[0] + e * .3, H]], C.wallD, 4); DIM(c, [o[0] + 4, o[1] + 14], [b[0], b[1] + 14], '1200'); DIM(c, [o[0] + 12, o[1] + 6], [a[0] + 12, a[1]], '900', { dx: 14 }); DIM(c, [a[0] + 12, a[1]], [b[0], b[1] + 14], `Pepenjuru ${v.d}`); tag(c, 'Penjuru dilukis berlebihan, pandangan atas', W / 2, H - 22, { s: 14 }); },
  tilt(c, v) { const k = (H - 90) / v.Hc, an = .42, g = H - 40; c.fillStyle = C.room; c.fillRect(0, 0, W, H); c.fillStyle = C.ceil; c.fillRect(0, 0, W, g - v.Hc * k); c.fillStyle = C.floor; c.fillRect(0, g, W, 40); const p = [W * .3, g], R2 = (x, y) => [p[0] + x * Math.cos(an) + y * Math.sin(an), p[1] + x * Math.sin(an) - y * Math.cos(an)], w = v.D * k, h = v.H * k, dy = Math.max(0, R2(w, 0)[1] - g), q = (x, y) => { const z = R2(x, y); return [z[0], z[1] - dy]; }; poly(c, [q(0, 0), q(w, 0), q(w, h), q(0, h)], C.cab); line(c, [q(8, 8), q(w - 8, 8), q(w - 8, h - 8), q(8, h - 8), q(8, 8)], C.cabL, 2); DIM(c, q(w, 0), q(0, h), 'Pepenjuru ?', { dx: 78, dy: -34 }); tag(c, `${v.H} mm`, ...q(-46, h * .4), { bg: C.cabD, fg: '#fff' }); tag(c, `${v.D} mm`, ...q(w / 2, -4), { bg: C.cabD, fg: '#fff' }); DIM(c, [W - 50, g], [W - 50, g - v.Hc * k], `Siling ${v.Hc}`, { dx: -14 }); },
  slope(c, v) { const l = W * .1, r = W * .9, y = q => 60 + (v.h - q) * 1.1, g = H - 40, m = l + (r - l) / 3; c.fillStyle = C.room; c.fillRect(0, 0, W, H); poly(c, [[0, 0], [W, 0], [W, y(v.r)], [l, y(v.h)], [0, y(v.h)]], C.ceil); c.fillStyle = C.floor; c.fillRect(0, g, W, 40); const u = (r - l) / 3, tp = y(v.r) + 26; for (let i = 0; i < 3; i++) { c.fillStyle = C.cab; c.fillRect(l + i * u + 2, tp, u - 4, g - tp); line(c, [[l + i * u + 10, g], [l + i * u + 10, tp + 9], [l + (i + 1) * u - 10, tp + 9]], C.cabL, 2); } DIM(c, [l + 12, y(v.h)], [l + 12, g], v.h + '', { dx: 12 }); DIM(c, [r - 12, y(v.r)], [r - 12, g], v.r + '', { dx: -12 }); DIM(c, [m, y(v.h - v.k)], [m, g], '?'); DIM(c, [l, g - 24], [m, g - 24], '600'); tag(c, 'Lebar 1800 mm', W / 2, H - 19); }
};
function playCalc(t) {
  act = null; cv.style.touchAction = 'auto'; let i = 0, miss = 0; cv.setAttribute('aria-label', 'Rajah ukuran: ' + t.name); $('note').textContent = 'Rajah tidak ikut skala.';
  redraw = () => { size(W < 560 ? 360 : 440); CD[t.draw](cx, t.v); }; redraw();
  const show = () => {
    const q = t.qs[i]; let tries = 0; const end = good => { if (!good) miss++; $('res').innerHTML = `<div class="fb"><p><span class="${good ? 'good' : 'bad'}">${good ? 'Betul.' : 'Jawapannya:'}</span> ${q.w}</p></div><button class="go" id="nx">${i + 1 < t.qs.length ? 'Seterusnya' : 'Teruskan'}</button>`; $('nx').onclick = () => { if (++i < t.qs.length) show(); else { const s = clamp(3 - miss, 1, 3); nextPart(s); } }; $('nx').focus(); };
    panel.innerHTML = `<p class="note">${t.name}, soalan ${i + 1} daripada ${t.qs.length}</p><h2>${q.q}</h2>${q.o ? `<div class="opts">${shuffle(q.o.map((x, k) => [x, k])).map(([x, k]) => `<button data-k="${k}">${x}</button>`).join('')}</div>` : `<form id="fm"><label for="an">Jawapan (${q.u})</label><div class="row" style="margin:0"><input type="number" step="any" inputmode="decimal" id="an" autocomplete="off"><button class="go">Semak</button></div></form>`}${t.pyt && !q.o ? `<details><summary>Kalkulator pepenjuru</summary><div class="pyt"><div><label for="pa">a</label><input type="number" id="pa"></div><div><label for="pb">b</label><input type="number" id="pb"></div></div><p id="po" style="margin-top:10px">√(a² + b²) dan √(a² − b²)</p></details>` : ''}<div id="res" aria-live="polite"></div>`;
    if (q.o) panel.querySelectorAll('[data-k]').forEach(b => b.onclick = () => { panel.querySelectorAll('[data-k]').forEach(x => { x.disabled = true; if (x.dataset.k === '0') x.classList.add('yes'); }); const g = b.dataset.k === '0'; if (!g) b.classList.add('no'); end(g); });
    else $('fm').onsubmit = e => { e.preventDefault(); if ($('an').disabled || $('an').value === '') return; const g = Math.abs(+$('an').value - q.a) <= (q.tol || .5); if (g || ++tries >= 2) { $('an').disabled = true; end(g); } else $('res').innerHTML = '<div class="fb"><p><span class="bad">Belum tepat.</span> Semak rajah dan cuba sekali lagi.</p></div>'; };
    if ($('pa')) $('pa').oninput = $('pb').oninput = () => { const a = +$('pa').value, b = +$('pb').value; $('po').textContent = a && b ? `√(a² + b²) = ${Math.hypot(a, b).toFixed(1)}    √(a² − b²) = ${a > b ? Math.sqrt(a * a - b * b).toFixed(1) : 'tiada'}` : '√(a² + b²) dan √(a² − b²)'; };
  }; show();
}

/* ---------- Mula ---------- */
drawRoom();
const boot = d => { if (d && d.lv != null && LV[d.lv]) startLevel(d.lv, d.part || 0); else home(); };
window.claude?.hot?.ready ? window.claude.hot.ready(boot) : boot(window.claude?.hot?.data ?? {});
document.fonts?.ready.then(() => { if (G && !$('stage').hidden) redraw(); });
