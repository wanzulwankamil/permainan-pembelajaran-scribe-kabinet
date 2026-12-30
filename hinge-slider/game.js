const $ = id => document.getElementById(id), stage = $('stage'), panel = $('panel');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, PEN = 5;
const KEY = 'jaguh-hinge-slider-1';
let save = { stars: {}, best: {}, all: 0, sprint: 0 };
try { save = { ...save, ...JSON.parse(localStorage.getItem(KEY) || '{}') }; } catch (e) { }
const persist = () => { try { localStorage.setItem(KEY, JSON.stringify(save)); } catch (e) { } };
const fmt = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
const stars = (n, big) => `<span class="stars ${big ? 'big' : ''}" role="img" aria-label="${n} daripada 3 bintang">${[1, 2, 3].map(i => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.600 7.100.8-5.300 4.800 1.500 7.100L12 17.700l-6.300 3.600 1.500-7.100L1.900 9.400 9 8.600z" fill="${i <= n ? '#ff6b2c' : 'none'}" stroke="currentColor" stroke-width="1.500" stroke-linejoin="round"/></svg>`).join('')}</span>`;
const isOpen = i => save.all || i === 0 || save.stars[i - 1] > 0;

/* ---------- Menu ---------- */
let G = null, hero = { a: 100, e: 330 }, heroRaf = 0;
const drawRoom = () => { $('room').innerHTML = drawHero(hero.a, hero.e); };
$('room').onclick = ev => {
  const t = ev.target.closest('.tap')?.dataset.t; if (!t) return;
  cancelAnimationFrame(heroRaf); const max = t === 'a' ? 100 : 330, from = hero[t], to = from > max / 2 ? 0 : max, t0 = performance.now(), ms = calm ? 1 : 600;
  const f = now => { const p = Math.min(1, (now - t0) / ms); hero[t] = from + (to - from) * (1 - (1 - p) ** 3); drawRoom(); if (p < 1) heroRaf = requestAnimationFrame(f); }; heroRaf = requestAnimationFrame(f);
};
function home(keep) {
  stopAll(); G = null; $('game').hidden = true; $('home').hidden = false; if (!keep) scrollTo(0, 0); snap(); drawRoom();
  const done = LV.filter((_, i) => save.stars[i]).length, f = LV.findIndex((_, i) => !save.stars[i]), n = f < 0 ? 0 : f;
  $('start').textContent = !done ? 'Mula tahap 1' : f < 0 ? 'Ulang tahap 1' : `Sambung tahap ${n + 1}`; $('start').onclick = () => startLevel(n);
  $('map').innerHTML = GROUPS.map(([g, d], k) => `<section><h2>${g}</h2><p>${d}</p><div class="cards">${LV.map((l, i) => l.g !== k ? '' : `<button class="card" data-lv="${i}" ${isOpen(i) ? '' : 'disabled'}><span class="num">${i + 1}</span><b>${l.t}</b><span>${l.s}</span>${isOpen(i) ? `<span>${stars(save.stars[i] || 0)}</span><span>${save.best[i] ? `Terbaik ${fmt(save.best[i])}, ` : ''}sasaran ${fmt(l.par)}</span>` : `<span>Terkunci: siapkan tahap ${i}</span>`}</button>`).join('')}</div></section>`).join('')
    + `<section><h2>Ujian laju 90 saat</h2><p>Soalan pantas bercampur. Setiap jawapan betul satu mata, silap tolak 5 saat.${save.sprint ? ` Rekod awak: ${save.sprint} mata.` : ''}</p><div class="row"><button class="go" id="sprint2">Mula ujian laju</button><button id="all">${save.all ? 'Kunci ikut turutan' : 'Buka semua tahap'}</button></div></section>
    <section><h2>Kad saku</h2><p>Ukuran biasa untuk hardware jenis Euro. Jenama berbeza, jadi helaian dalam kotak sentiasa menang.</p><div class="ref">${REF.map(([a, b]) => `<div><b>${a}</b>${b}</div>`).join('')}</div><p class="note">Kemajuan disimpan dalam pelayar ini sahaja.</p></section>`;
  document.querySelectorAll('[data-lv]').forEach(b => b.onclick = () => startLevel(+b.dataset.lv));
  $('sprint2').onclick = startSprint; $('all').onclick = () => { save.all = save.all ? 0 : 1; persist(); home(1); };
}
$('sprint1').onclick = () => startSprint(); $('back').onclick = () => home();

/* ---------- Jam ---------- */
let tick = 0, holdRaf = 0;
const elapsed = () => G.used + (G.t0 ? (performance.now() - G.t0) / 1000 : 0);
const run = on => { if (on && !G.t0) G.t0 = performance.now(); else if (!on && G.t0) { G.used += (performance.now() - G.t0) / 1000; G.t0 = 0; } show(); };
const show = () => { if (!G) return; const t = elapsed() + G.err * PEN; $('clock').textContent = G.sprint ? fmt(Math.max(0, Math.ceil(90 - t))) : fmt(t); if (G.sprint && t >= 90 && !G.over) endSprint(); };
function stopAll() { clearInterval(tick); cancelAnimationFrame(holdRaf); document.onkeydown = null; }
const miss = () => { G.err++; show(); };
const snap = () => window.claude?.hot?.snapshot?.(() => ({ lv: G && !G.sprint ? G.lv : null }));
function enter(title) { stopAll(); $('home').hidden = true; $('game').hidden = false; $('ttl').textContent = title; tick = setInterval(show, 200); scrollTo(0, 0); show(); }
const two = on => { $('play').className = 'band' + (on ? ' two' : ''); stage.hidden = !on; };
const fb = (ok, msg) => `<p><span class="${ok ? 'good' : 'bad'}">${ok ? 'Betul.' : `Belum tepat, +${PEN} saat.`}</span> ${msg}</p>`;

/* ---------- Aliran tahap ---------- */
function startLevel(i) {
  const L = LV[i]; G = { lv: i, L, tasks: L.tasks(), part: 0, used: 0, t0: 0, err: 0 }; enter(`${i + 1}. ${L.t}`); snap(); prog(); two(1);
  stage.innerHTML = L.fig();
  panel.innerHTML = `<h2>Belajar dulu</h2><ul>${L.learn.map(x => `<li>${x}</li>`).join('')}</ul><p class="note">Jam bermula bila awak tekan mula. Sasaran tiga bintang: ${fmt(L.par)}.</p><button class="go" id="go">Mula kerja</button>`;
  $('go').onclick = () => { G.part = 1; goTask(); };
}
function prog() { $('prog').hidden = !!G.sprint; if (G.sprint) return; $('prog').innerHTML = ['Belajar', ...G.tasks.map(t => t.name)].map((x, i) => `<span class="${i < G.part ? 'done' : i === G.part ? 'now' : ''}">${x}</span>`).join(''); const b = $('prog'), n = b.querySelector('.now'); if (n) b.scrollLeft = n.offsetLeft - b.offsetLeft - 16; }
function goTask() { document.onkeydown = null; cancelAnimationFrame(holdRaf); if (G.part > G.tasks.length) return finish(); prog(); two(1); scrollTo(0, 0); run(true); const t = G.tasks[G.part - 1]; ({ soal: playSoal, letak: playLetak, tebuk: playTebuk, susun: playSusun, laras: playLaras })[t.type](t); }
// Selepas satu tugasan siap: jam berhenti sementara pemain membaca
function done(msg, el = panel) { run(false); document.onkeydown = null; el.innerHTML += `<div class="fb"><p><span class="good">Siap.</span> ${msg}</p></div><button class="go" id="nx">${G.part < G.tasks.length ? 'Kerja seterusnya' : 'Tengok keputusan'}</button>`; $('nx').onclick = () => { G.part++; goTask(); }; $('nx').focus({ preventScroll: true }); $('nx').scrollIntoView({ block: 'nearest' }); }
function finish() {
  run(false); prog(); two(0); const t = elapsed() + G.err * PEN, i = G.lv, n = G.err > 2 ? 1 : t <= G.L.par ? 3 : 2, rec = !save.best[i] || t < save.best[i];
  const was = save.best[i]; save.stars[i] = Math.max(save.stars[i] || 0, n); if (rec) save.best[i] = t; persist(); stopAll();
  const why = n === 3 ? 'Tepat dan laju. Ini standard tukang.' : n === 2 ? `Kerja kemas. Untuk bintang ketiga, siapkan dalam ${fmt(G.L.par)}.` : 'Siap, tapi banyak silap. Kurangkan kepada 2 silap atau kurang dulu, laju kemudian.';
  panel.innerHTML = `${stars(n, 1)}<h2 style="margin-top:10px">${why}</h2><div class="read"><div><b>${fmt(t)}</b>Masa termasuk penalti</div><div><b>${G.err}</b>Silap</div><div><b>${fmt(save.best[i])}</b>${rec && was ? `Rekod baharu, dulu ${fmt(was)}` : 'Masa terbaik'}</div></div><div class="fb"><h3>Buat di tapak</h3><p>${G.L.tip}</p></div><div class="row">${i + 1 < LV.length ? '<button class="go" id="nl">Tahap seterusnya</button>' : '<button class="go" id="nl">Ujian laju 90 saat</button>'}<button id="ag">Ulang, kejar masa</button></div>`;
  $('nl').onclick = () => i + 1 < LV.length ? startLevel(i + 1) : startSprint(); $('ag').onclick = () => startLevel(i);
}

/* ---------- Soalan ---------- */
function ask(q, next, head) { // dipakai oleh tahap dan ujian laju
  const fig = q.fig; two(fig || !G.sprint); stage.innerHTML = fig ? fig(0) : G.sprint ? '' : G.L.fig();
  const opts = q.o && shuf(q.o);
  panel.innerHTML = `<p class="note">${head}</p><h2>${q.q}</h2>` + (opts ? `<div class="opts">${opts.map((o, i) => `<button data-i="${i}">${o}</button>`).join('')}</div>` : `<form id="f"><label for="ans">Jawapan (mm)</label><div class="row" style="margin-top:0"><input type="number" id="ans" step="0.1" inputmode="decimal" autocomplete="off"><button class="go">Semak</button></div></form>`) + '<div id="fb" class="fb" aria-live="polite"></div>';
  const end = ok => { run(false); if (fig) stage.innerHTML = fig(1); if (!ok) miss(); if (G.over) return; if (ok && G.sprint) return setTimeout(() => G && !G.over && next(), 350);
    $('fb').innerHTML = fb(ok, q.w); $('fb').insertAdjacentHTML('afterend', '<button class="go" id="nx">Teruskan</button>'); $('nx').onclick = next; $('nx').focus({ preventScroll: true }); $('nx').scrollIntoView({ block: 'nearest' }); };
  if (opts) panel.querySelectorAll('[data-i]').forEach(b => b.onclick = () => { const ok = opts[b.dataset.i] === q.o[0]; panel.querySelectorAll('[data-i]').forEach(c => { c.disabled = true; if (opts[c.dataset.i] === q.o[0]) c.classList.add('yes'); }); if (!ok) b.classList.add('no'); if (ok && G.sprint) G.score++; end(ok); });
  else { if (matchMedia('(pointer:fine)').matches) $('ans').focus(); $('f').onsubmit = e => { e.preventDefault(); const s = $('ans').value; if (s === '') return; const v = +s, ok = v >= (q.lo ?? q.a) - .051 && v <= (q.hi ?? q.a) + .051; $('ans').disabled = true; $('f').querySelector('button').disabled = true; end(ok); }; }
}
function playSoal(t) { let k = 0; const go = () => { if (k >= t.qs.length) { G.part++; return goTask(); } run(true); const q = t.qs[k++]; ask(q, go, `${t.name}, ${k} daripada ${t.qs.length}`); }; go(); }

/* ---------- Letak ---------- */
function playLetak(t) {
  const back = t.obj === 'belakang'; let x = back ? 0 : t.x + RI(14, 40), y = t.up ? t.y - RI(12, 25) : t.y - RI(15, 30), drag = null;
  const lim = () => { x = Math.max(0, Math.min(105, Math.round(x * 2) / 2)); y = Math.max(24, Math.min(112, Math.round(y * 2) / 2)); };
  panel.innerHTML = `<h2>${t.name}</h2><p>${t.ask}</p><p class="note">${t.g ? 'Seret pada papan, kemudian halusi dengan butang.' : 'Tiada bacaan. Ikut garis merah ke pembaris.'}</p>${t.g ? '<div class="read" id="rd"></div>' : ''}<div class="pad">${[['Kiri', -.5, 0], ['Kanan', .5, 0], ['Naik', 0, -.5], ['Turun', 0, .5]].map(([n, a, b]) => `<button data-d="${a},${b}" ${back && a ? 'disabled' : ''}>${n}</button>`).join('')}</div><button class="go" id="ok">Kunci kedudukan</button><div class="fb" id="fb" aria-live="polite"></div>`;
  const draw = () => { lim(); stage.innerHTML = figLetak(t, x, y); const s = stage.firstChild; s.onpointerdown = e => { drag = { X: e.clientX, Y: e.clientY, x, y, k: s.getScreenCTM().a }; e.preventDefault(); }; rd(); };
  const rd = () => { if (t.g) $('rd').innerHTML = (back ? '' : `<div><b>${x.toFixed(1)}</b>${t.lx}</div>`) + `<div><b>${y.toFixed(1)}</b>${t.ly}</div>`; };
  const mv = (dx, dy) => { if (!back) x += dx; y += t.up ? -dy : dy; draw(); };
  stage.onpointermove = e => { if (!drag || !e.buttons) return; if (!back) x = drag.x + (e.clientX - drag.X) / drag.k; y = drag.y + (t.up ? -1 : 1) * (e.clientY - drag.Y) / drag.k; const d = drag; draw(); drag = d; };
  stage.onpointerup = stage.onpointerleave = () => { drag = null; };
  panel.querySelectorAll('[data-d]').forEach(b => b.onclick = () => mv(...b.dataset.d.split(',').map(Number)));
  document.onkeydown = e => { const d = { ArrowLeft: [-.5, 0], ArrowRight: [.5, 0], ArrowUp: [0, -.5], ArrowDown: [0, .5] }[e.key]; if (d) { e.preventDefault(); mv(...d); } };
  $('ok').onclick = () => {
    const ex = back ? 0 : x - t.x, ey = y - t.y, okx = Math.abs(ex) <= t.tx, oky = Math.abs(ey) <= t.ty;
    if (okx && oky) { stage.onpointermove = null; stage.firstChild.onpointerdown = null; panel.querySelectorAll('button').forEach(b => b.disabled = true); $('fb').remove(); return done({ cup: 'Tanda dah tepat. Sekarang boleh tebuk.', plate: 'Plate sebaris dengan hinge, pintu akan klip terus.', depan: 'Hujung depan kemas.', belakang: 'Slider aras. Drawer tak akan lari sendiri.' }[t.obj]); }
    miss(); $('fb').innerHTML = fb(0, [okx ? '' : `${t.lx} sekarang ${x.toFixed(1)} mm, sepatutnya ${t.x} mm.`, oky ? '' : `${t.ly} sekarang ${y.toFixed(1)} mm, sepatutnya ${t.y} mm.`].join(' '));
  };
  draw();
}

/* ---------- Tebuk ---------- */
function playTebuk() {
  let d = 0, on = 0, last = 0; stage.innerHTML = figTebuk(0);
  panel.innerHTML = `<h2>Tebuk cup</h2><p>Tahan butang untuk menebuk. Lepas bila sampai <b>13 mm</b>. Boleh tebuk sikit-sikit, tapi tak boleh undur.</p><div class="read"><div><b id="dep">0.0</b>Dalam (mm)</div></div><button class="go" id="hold">Tahan untuk tebuk</button><div class="fb" id="fb" aria-live="polite"></div>`;
  const b = $('hold'), step = now => { if (!on) return; d += Math.min(.05, (now - last) / 1000) * 6.5; last = now; stage.innerHTML = figTebuk(Math.min(d, 19)); $('dep').textContent = d.toFixed(1); if (d > 16) return stop(); holdRaf = requestAnimationFrame(step); };
  const start = () => { if (on || b.disabled) return; on = 1; last = performance.now(); holdRaf = requestAnimationFrame(step); };
  const stop = () => { if (!on) return; on = 0; cancelAnimationFrame(holdRaf);
    if (d > 13.8) { miss(); $('fb').innerHTML = fb(0, d > 15.5 ? 'Tembus muka pintu. Papan baharu dah disediakan, lepas awal sikit.' : `${d.toFixed(1)} mm terlalu dalam, tinggal nipis sangat. Cuba pada papan baharu.`); d = 0; b.disabled = true; setTimeout(() => { if (!b.isConnected) return; b.disabled = false; stage.innerHTML = figTebuk(0); $('dep').textContent = '0.0'; }, 1100); }
    else if (d >= 12.4) { b.disabled = true; $('fb').remove(); done(`Dalam ${d.toFixed(1)} mm. Cup duduk rata, muka pintu selamat.`); }
    else $('fb').innerHTML = `<p>Baru ${d.toFixed(1)} mm. Sambung lagi.</p>`; };
  b.onpointerdown = e => { e.preventDefault(); b.focus(); try { b.setPointerCapture(e.pointerId); } catch (x) { } start(); }; b.onpointerup = b.onpointercancel = b.onblur = stop; b.oncontextmenu = e => e.preventDefault();
  b.onkeydown = e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); start(); } }; b.onkeyup = e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); stop(); } };
}

/* ---------- Susun langkah ---------- */
function playSusun(t) {
  let k = 0, st = { ...t.init }, raf2; const list = shuf([...t.s.map((s, i) => ({ s, i })), ...t.x.map(s => ({ s, i: -1 }))]);
  const paint = () => { stage.innerHTML = figUnit(t.unit, st); }; paint();
  panel.innerHTML = `<h2>${t.name}</h2><p>Tekan langkah ikut urutan yang betul. Ada langkah palsu.</p><p class="note" id="cnt"></p><div class="fb" id="fb" aria-live="polite"></div><div class="steps">${list.map((l, j) => `<button data-j="${j}">${l.s[0]}</button>`).join('')}</div>`;
  const cnt = () => $('cnt').textContent = `Langkah ${Math.min(k + 1, t.s.length)} daripada ${t.s.length}`; cnt();
  const anim = to => { cancelAnimationFrame(raf2); const from = { ...st }; st = { ...st, ...to }; const keys = ['a', 'e'].filter(x => to[x] !== undefined && from[x] !== undefined && from[x] !== to[x]); if (!keys.length || calm) return paint(); const t0 = performance.now(), end = { ...st };
    const f = now => { if (!stage.isConnected || G?.tasks?.[G.part - 1] !== t) return; const p = Math.min(1, (now - t0) / 450); keys.forEach(x => st[x] = from[x] + (end[x] - from[x]) * p); paint(); if (p < 1) raf2 = requestAnimationFrame(f); }; raf2 = requestAnimationFrame(f); };
  panel.querySelectorAll('[data-j]').forEach(b => b.onclick = () => {
    const l = list[b.dataset.j]; if (l.i === k) { k++; b.remove(); anim(l.s[2]); $('fb').innerHTML = `<p><span class="good">${k}.</span> ${l.s[0]}</p>`; cnt(); if (k === t.s.length) { panel.querySelectorAll('.steps,#cnt,#fb').forEach(e => e.remove()); done(`Urutan penuh:</p><ol style="margin:6px 0 0;padding-left:22px">${t.s.map(s => `<li>${s[0]}</li>`).join('')}</ol><p>`); } }
    else { miss(); b.classList.add('no'); setTimeout(() => b.classList.remove('no'), 900); if (l.i < 0) b.disabled = true; $('fb').innerHTML = fb(0, l.s[1]); $('fb').scrollIntoView({ block: 'nearest' }); }
  });
}

/* ---------- Laras ---------- */
function playLaras(t) {
  const laci = t.kind === 'laci', half = m => { let v; do v = RI(-m * 2, m * 2) / 2; while (!v); return v; };
  const ds = Array.from({ length: t.n }, () => ({ ...Z })), keys = laci ? ['t', 'b', 'h'] : ['t', 'b', 'h', 'dt', 'db'];
  ds.forEach(d => { some(keys, laci ? 3 : t.n === 2 ? 2 : 3).forEach(k => d[k] = half(k[0] === 'd' ? 1.5 : 2)); });
  t.ds = ds;
  const min = ds.reduce((s, d) => s + keys.reduce((a, k) => a + Math.abs(d[k]) * 2, 0), 0); let n = 0;
  const N = laci ? { t: ['Tinggi kiri', 'Naik', 'Turun'], b: ['Tinggi kanan', 'Naik', 'Turun'], h: ['Geser front', 'Kiri', 'Kanan'] } : { h: ['Tinggi, skru plate', 'Naik', 'Turun'], t: ['Sisi, hinge atas', 'Kiri', 'Kanan'], b: ['Sisi, hinge bawah', 'Kiri', 'Kanan'], dt: ['Dalam, hinge atas', 'Masuk', 'Keluar'], db: ['Dalam, hinge bawah', 'Masuk', 'Keluar'] };
  const paint = () => { stage.innerHTML = laci ? figFront(ds[0], t.num) : figDoors(ds, t.num); $('tn').textContent = n; };
  panel.innerHTML = `<h2>${laci ? 'Laras front drawer' : t.n === 2 ? 'Laras pintu berkembar' : 'Laras pintu'}</h2><p>Jadikan semua gap 2 mm${laci ? '' : ' dan pintu rapat ke garis merah pada pandangan sisi'}. Satu tekan ialah separuh pusingan, 0.5 mm.</p>${ds.map((_, i) => (t.n === 2 ? `<h3 style="margin-top:10px">Pintu ${i ? 'kanan' : 'kiri'}</h3>` : '') + Object.entries(N).map(([k, [a, x, y]]) => `<div class="ctl"><span>${a}</span><button data-c="${i},${k},-1" aria-label="${a}: ${x}">${x}</button><button data-c="${i},${k},1" aria-label="${a}: ${y}">${y}</button></div>`).join('')).join('')}<div class="read"><div><b id="tn">0</b>Putaran dibuat</div><div><b>${min}</b>Paling sikit</div></div><button class="go" id="ok">Siap, tutup pintu</button><div class="fb" id="fb" aria-live="polite"></div>`;
  if (laci) $('ok').textContent = 'Siap, tutup drawer';
  panel.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { const [i, k, s] = b.dataset.c.split(','), m = +i && (k === 't' || k === 'b') ? -1 : 1; ds[i][k] = Math.max(-3, Math.min(3, ds[i][k] + s * m * .5)); n++; paint(); });
  $('ok').onclick = () => { const bad = []; ds.forEach((d, i) => keys.forEach(k => d[k] && bad.push((t.n === 2 ? `pintu ${i ? 'kanan' : 'kiri'} ` : '') + N[k][0].toLowerCase())));
    if (!bad.length) { panel.querySelectorAll('button').forEach(b => b.disabled = true); $('fb').remove(); return done(n <= min + 2 ? `Semua gap 2 mm dengan ${n} putaran. Hampir tiada pembaziran.` : `Semua gap 2 mm. ${n} putaran, boleh turun ke ${min}. Tengok dulu, baru pusing.`); }
    miss(); $('fb').innerHTML = fb(0, `Semak lagi: ${bad.slice(0, 2).join(', ')}${bad.length > 2 ? ` dan ${bad.length - 2} lagi` : ''}.`); };
  paint();
}

/* ---------- Ujian laju ---------- */
function startSprint() { G = { sprint: 1, score: 0, used: 0, t0: 0, err: 0 }; enter('Ujian laju'); snap(); prog(); let last; const go = () => { if (G.over) return; let q; do q = sprintQ(); while (q.q === last && !q.fig); last = q.q; run(true); ask(q, go, `${G.score} mata`); }; go(); }
function endSprint() {
  G.over = 1; const s = G.score, was = save.sprint; save.sprint = Math.max(was, s); persist(); stopAll(); G.t0 = 0; $('clock').textContent = '0:00'; two(0);
  panel.innerHTML = `<h2>${s > was ? 'Rekod baharu' : 'Masa tamat'}</h2><div class="read"><div><b>${s}</b>Mata</div><div><b>${G.err}</b>Silap</div><div><b>${save.sprint}</b>Rekod</div></div><p>${G.err > 2 ? 'Laju tapi banyak silap. Baca kad saku di menu, kemudian cuba lagi.' : 'Kepala dah laju. Sekarang bawa ke tangan.'}</p><div class="row"><button class="go" id="ag">Cuba lagi</button><button id="mn">Menu</button></div>`;
  $('ag').onclick = startSprint; $('mn').onclick = () => home();
}

const boot = d => { home(); if (d && Number.isInteger(d.lv) && LV[d.lv]) startLevel(d.lv); };
if (window.claude?.hot?.ready) window.claude.hot.ready(boot); else boot(window.claude?.hot?.data);
