const $ = id => document.getElementById(id), esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const uid = () => Math.random().toString(36).slice(2, 10), clamp = (x, a, b) => Math.min(b, Math.max(a, x)), copy = o => JSON.parse(JSON.stringify(o));
const TYPES = Object.keys(JENIS), KAT = Object.fromEntries(KATALOG.map(c => [c.k, c]));
let db = null, assets = null, sample = null, downloads = null, limits = null, ready = false;
let projects = {}, P = null, tab = '', sel = null, mode = 'isi', base = 'foto', zoom = 1, undo = [], ctl = null, more = false, busy = false;
const imgs = {};   // kunci gambar -> {c: canvas, url, sk: {c, url}}

let toastT; const toast = m => { $('toast').textContent = m; $('toast').hidden = false; clearTimeout(toastT); toastT = setTimeout(() => $('toast').hidden = true, 5200); };

/* ---------- Simpanan: salinan dalam telefon dulu, kemudian awan ---------- */
const LK = 'peta-ukur:';
const lget = k => { try { return JSON.parse(localStorage.getItem(LK + k)); } catch (e) { return null; } };
const lset = (k, v) => { try { v === null ? localStorage.removeItem(LK + k) : localStorage.setItem(LK + k, JSON.stringify(v)); return true; } catch (e) { return false; } };
const queue = new Set(); let saving = false, saveT;
function touch() {
  if (!P || P.demo) return;
  P.updated = Date.now(); projects[P.id] = P;
  const ok = lset('p:' + P.id, { dirty: true, p: P }); queue.add(P.id);
  $('saveState').textContent = ok ? 'Disimpan dalam telefon' : 'Menyimpan'; clearTimeout(saveT); saveT = setTimeout(flush, 700);
}
async function flush() {
  if (saving || !db || !queue.size) return;
  saving = true; let fail = false;
  for (const id of [...queue]) {
    const p = projects[id]; queue.delete(id); if (!p) continue;
    const at = p.updated;
    try {
      for (const v of p.views) if (v.kind === 'foto' && !v.photo && imgs[v.id] && assets) v.photo = await upload(imgs[v.id].c);
      await db.doc('projects/' + id).set(copy(p));
      if (p.updated === at) lset('p:' + id, { dirty: false, p });
      if (P?.id === id) $('saveState').textContent = 'Disimpan';
    } catch (e) { fail = true; queue.add(id); if (P?.id === id) $('saveState').textContent = 'Belum ke awan, cuba lagi nanti'; clearTimeout(saveT); saveT = setTimeout(flush, 20000); break; }
  }
  saving = false; if (queue.size && !fail) saveT = setTimeout(flush, 700);
}
addEventListener('online', () => flush());
const upload = async c => (await assets.upload(await toBlob(c), { type: 'image/jpeg' })).id;
const toBlob = (c, t = 'image/jpeg', q = .86) => new Promise((ok, no) => c.toBlob(b => b ? ok(b) : no(new Error('blob')), t, q));

function loadLocal() {
  try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith(LK + 'p:')) { const s = lget(k.slice(LK.length)); if (s?.p) { projects[s.p.id] = s.p; if (s.dirty) queue.add(s.p.id); } } } } catch (e) { }
}
async function loadCloud() {
  const s = await db.collection('projects').get(), seen = new Set();
  for (const d of s.docs) { const p = copy(d.data()); if (!p?.id) continue; seen.add(p.id); const l = projects[p.id]; if (!l || (p.updated > l.updated)) {
    // Awan lebih baru: ambil versi awan, tapi jangan hilangkan bacaan yang diisi dalam telefon ini semasa tiada talian
    let mix = false; if (l && queue.has(p.id)) for (const i of p.items) { const o = l.items.find(x => x.id === i.id); if (o) i.vals = i.vals.map((x, k) => !x.trim() && o.vals[k]?.trim() ? (mix = true, o.vals[k]) : x); }
    if (mix) { p.updated = Date.now(); queue.add(p.id); } else queue.delete(p.id);
    projects[p.id] = p; lset('p:' + p.id, { dirty: mix, p }); if (P?.id === p.id && !busy) open(p, tab); } }
  if (!s.metadata?.fromCache) for (const id in projects) if (!seen.has(id) && !queue.has(id) && P?.id !== id) { delete projects[id]; lset('p:' + id, null); }
}

/* ---------- Model projek ---------- */
const mkItem = (c, o = {}) => ({ id: uid(), k: c.k || '', n: 0, name: c.name, parts: c.parts || [''], vals: (c.parts || ['']).map(() => ''), why: c.why || '', crit: c.c ? 1 : 0, na: false, src: 'wajib', ...o });
const forType = t => KATALOG.filter(c => c.t === 0 || c.t.includes(t));
const newProject = (type, name) => ({ id: uid() + uid(), name, type, client: '', note: '', created: Date.now(), updated: Date.now(), locked: false, views: [], items: forType(type).map(c => mkItem(c)) });
const filled = i => i.vals.some(v => v.trim()), full = i => i.vals.every(v => v.trim());
const byId = id => P.items.find(i => i.id === id);
function placed(p) { const s = new Set(); for (const v of p.views) for (const m of v.marks) s.add(m.item); return s; }
// Lukisan panduan hanya tunjuk ukuran wajib yang belum ditanda pada gambar
function allViews(p = P) {
  const done = placed(p), out = [...p.views];
  for (const g of PANDUAN) {
    const marks = p.items.filter(i => i.k && !i.na && !done.has(i.id) && KAT[i.k]?.v === g.id).map(i => { const m = KAT[i.k].m; return { id: 'g' + i.id, item: i.id, x1: m[0], y1: m[1], x2: m[2], y2: m[3] }; });
    if (marks.length) out.push({ ...g, id: 'g-' + g.id, kind: 'panduan', marks, notes: [] });
  }
  return out;
}
const loose = (p = P) => { const s = new Set(); for (const v of allViews(p)) for (const m of v.marks) s.add(m.item); return p.items.filter(i => !i.na && !s.has(i.id)); };
function renumber(p = P, force) {
  if (p.locked && !force) { let mx = Math.max(0, ...p.items.map(i => i.n)); for (const v of allViews(p)) for (const m of v.marks) { const i = p.items.find(x => x.id === m.item); if (i && !i.n) i.n = ++mx; } for (const i of p.items) if (!i.n && !i.na) i.n = ++mx; return; }
  let n = 0; for (const i of p.items) i.n = 0;
  for (const v of allViews(p)) for (const m of v.marks) { const i = p.items.find(x => x.id === m.item); if (i && !i.n) i.n = ++n; }
  for (const i of p.items) if (!i.n) i.n = ++n;
}
const snap = () => { undo.push(JSON.stringify({ items: P.items, views: P.views })); if (undo.length > 40) undo.shift(); };
const change = fn => { snap(); fn(); renumber(); touch(); draw(); };

/* ---------- Gambar ---------- */
const loadImg = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
const canv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
function shrink(i, mx) { const w = i.naturalWidth || i.width, h = i.naturalHeight || i.height, s = Math.min(1, mx / Math.max(w, h)), c = canv(Math.round(w * s), Math.round(h * s)), x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(i, 0, 0, c.width, c.height); return c; }
async function keep(id, c) { return imgs[id] = { c, url: URL.createObjectURL(await toBlob(c)) }; }
async function photo(v) {
  if (imgs[v.id]) return imgs[v.id];
  if (v.scene) return keep(v.id, shrink(await loadImg('data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">${adegan(false)}</svg>`)), 1200));
  if (!v.photo) throw new Error('tiada gambar');
  return keep(v.id, shrink(await loadImg('/_blob/' + v.photo), 1600));
}
// Gambar -> lukisan garisan: bahagi kecerahan dengan versi kabur, tinggal tepi objek
async function sketch(v) {
  const im = await photo(v); if (im.sk) return im.sk;
  const c = shrink(im.c, 1300), w = c.width, h = c.height, x = c.getContext('2d'), d = x.getImageData(0, 0, w, h), a = d.data, g = new Float32Array(w * h);
  for (let i = 0; i < g.length; i++) g[i] = a[i * 4] * .3 + a[i * 4 + 1] * .59 + a[i * 4 + 2] * .11;
  const blur = (s, r) => { let q = s; for (let k = 0; k < 2; k++) { const o = new Float32Array(w * h), z = new Float32Array(w * h);
    for (let j = 0; j < h; j++) { let t = 0; for (let i = -r; i <= r; i++) t += q[j * w + clamp(i, 0, w - 1)]; for (let i = 0; i < w; i++) { o[j * w + i] = t / (2 * r + 1); t += q[j * w + Math.min(w - 1, i + r + 1)] - q[j * w + Math.max(0, i - r)]; } }
    for (let i = 0; i < w; i++) { let t = 0; for (let j = -r; j <= r; j++) t += o[clamp(j, 0, h - 1) * w + i]; for (let j = 0; j < h; j++) { z[j * w + i] = t / (2 * r + 1); t += o[Math.min(h - 1, j + r + 1) * w + i] - o[Math.max(0, j - r) * w + i]; } } q = z; } return q; };
  const f = blur(g, 1), b = blur(g, Math.max(4, Math.round(w / 150)));
  for (let i = 0; i < g.length; i++) { const e = Math.abs(f[i] - b[i]) / (b[i] + 22), z = 255 - clamp((e - .025) * 1500, 0, 205); a[i * 4] = z; a[i * 4 + 1] = z; a[i * 4 + 2] = Math.min(255, z + 8); a[i * 4 + 3] = 255; }
  x.putImageData(d, 0, 0); return im.sk = { c, url: URL.createObjectURL(await toBlob(c)) };
}
async function addFiles(files) {
  let bad = 0; const list = [...files]; if (!list.length) return;
  if (!P) { open(newProject('dapur', 'Projek ' + new Date().toLocaleDateString('ms-MY', { day: 'numeric', month: 'short' }))); $('info').open = true; }
  if (P.demo) { toast('Ini contoh. Mula projek baru untuk gambar sendiri.'); return; }
  const proj = P;
  for (const f of list) {
    try {
      const u = URL.createObjectURL(f), c = shrink(await loadImg(u), 1600); URL.revokeObjectURL(u);
      const v = { id: uid(), kind: 'foto', title: 'Gambar ' + (proj.views.filter(x => x.kind === 'foto').length + 1), w: c.width, h: c.height, photo: '', done: false, marks: [], notes: [] };
      await keep(v.id, c); const at = proj.views.findIndex(x => x.kind !== 'foto'); proj.views.splice(at < 0 ? proj.views.length : at, 0, v); if (P === proj) tab = v.id;
    } catch (e) { bad++; }
  }
  if (P !== proj) return;
  undo = []; renumber(); touch(); draw();
  if (bad) toast(`${bad} gambar tak dapat dibuka. Guna JPG atau PNG.`);
}

/* ---------- AI ---------- */
const senarai = p => forType(p.type).map(c => `${c.k}: ${c.name}${c.parts ? ' (' + c.parts.join(', ') + ')' : ''}`).join('\n');
const sedia = p => { const s = placed(p); return p.items.filter(i => s.has(i.id)).map(i => `${i.n}: ${i.name}`).join('\n') || '(belum ada)'; };
const konteks = p => `Kerja: ${JENIS[p.type]}. Nota pelanggan (maklumat sahaja): ${p.note || 'tiada'}.`;
const PERATURAN = `Setiap tanda ialah objek:
{"key": kunci daripada senarai wajib atau null, "same": nombor ukuran sedia ada jika ukuran yang SAMA sudah ada, atau null, "name": nama ringkas Bahasa Melayu yang spesifik (maks 45 aksara), "x1","y1","x2","y2": hujung garis ukuran, "parts": senarai 1 hingga 4 label kotak jika perlu lebih satu bacaan atau null, "crit": true jika model/perabot tak boleh dibuat tanpanya, "why": satu ayat pendek cara atau sebab ukur (maks 90 aksara)}`;
const promptFoto = (p, grid) => `Anda juruukur tapak untuk pembuat perabot dan pelukis model 3D di Malaysia. ${konteks(p)}
Gambar 1 ialah gambar tapak.${grid ? ' Gambar 2 ialah gambar yang sama dengan grid berlabel 0 hingga 1000 pada kedua-dua paksi; guna grid itu untuk membaca koordinat dengan tepat.' : ''}
Tugas: tandakan SEMUA ukuran yang perlu diambil pada apa yang benar-benar kelihatan, supaya ruang boleh dilukis semula dan perabot dibuat tanpa datang balik.
Koordinat: x 0 (kiri) hingga 1000 (kanan), y 0 (atas) hingga 1000 (bawah), relatif kepada gambar penuh.
Panduan:
- Letak hujung garis tepat pada tepi sebenar objek. Ikut perspektif: garis lebar ikut garisan dinding/lantai, garis tinggi ikut garisan tegak.
- Untuk setiap tingkap, pintu, soket, suis, paip, buangan, tiang, rasuk, aircond, kotak siling, skirting dan perabot kekal: ambil saiznya DAN kedudukannya dari dinding atau lantai rujukan. Ulang untuk setiap satu, beri nama berbeza ("Soket kanan: tinggi dari lantai").
- Ukuran yang bergantung pada bahagian di luar gambar jangan ditanda.
- Elak garis bertindih. Alihkan garis sedikit selari jika dua ukuran berkongsi laluan.
- Jangan anggar atau tulis nilai ukuran. Jangan reka objek yang tak nampak.
- 8 hingga 28 tanda, yang paling kritikal dahulu.
Senarai wajib (guna key bila padan; key sama boleh diulang untuk objek berlainan):
${senarai(p)}
Ukuran sedia ada dari gambar lain (guna "same" jika objek yang sama):
${sedia(p)}
${PERATURAN}
Jawab dengan JSON sahaja: {"title": nama paparan ringkas contoh "Dinding sinki", "marks": [...], "notes": [maks 4 amaran tapak yang nampak, contoh "Paip gas di belakang peti ais"]}`;
const promptPelan = p => `Anda pelukis pelan untuk pembuat perabot di Malaysia. ${konteks(p)}
Gambar yang diberi menunjukkan satu tapak. Lukis semula tapak itu sebagai lukisan garisan skematik (tidak ikut skala) untuk diisi ukuran:
1. SATU pelan dari atas (kind "pelan") seluruh ruang yang boleh disimpulkan: dinding, bukaan, tiang, perabot kekal, kedudukan soket/paip.
2. Satu pandangan depan lurus tanpa perspektif (kind "elevasi") untuk setiap dinding utama yang nampak, maksimum 3.
Kanvas setiap lukisan 1000 lebar x 640 tinggi. Biar jidar 90 di setiap tepi untuk garis ukuran.
Bentuk: {"t":"r","p":[x,y,lebar,tinggi]} segi empat, {"t":"l","p":[x,y,x,y,...]} garis, {"t":"p","p":[x,y,...]} poligon; tambah "s": "dinding"|"potong"(bahagian pejal)|"bukaan"(tingkap, pintu)|"perabot"|"halus", dan "l": label ringkas atau "". Maks 30 bentuk setiap lukisan.
Tanda ukuran pula mesti guna "same" bila ukuran itu sudah ada. Tambah ukuran baru hanya jika belum ada, terutama panjang/lebar ruang, pepenjuru, tiang, laluan. Garis ukuran keseluruhan di jidar luar, garis kecil lebih dekat objek, jangan bertindih.
Jangan tulis nilai ukuran. Kalau sebahagian ruang tak nampak, jangan reka; nyatakan dalam notes.
Senarai wajib:
${senarai(p)}
Ukuran sedia ada:
${sedia(p)}
${PERATURAN}
Jawab dengan JSON sahaja: {"views":[{"kind":"pelan","title":"Pelan dari atas","shapes":[...],"marks":[...],"notes":[maks 3]}]}`;

const txt = (s, n) => String(s ?? '').replace(/\s+/g, ' ').trim().slice(0, n);
function addMarks(p, v, list, sx, sy) {
  let got = 0;
  for (const m of Array.isArray(list) ? list.slice(0, 40) : []) {
    const q = [m?.x1, m?.y1, m?.x2, m?.y2].map(Number); if (q.some(n => !isFinite(n))) continue;
    const [x1, x2] = [q[0], q[2]].map(x => Math.round(clamp(x * sx, 0, v.w))), [y1, y2] = [q[1], q[3]].map(y => Math.round(clamp(y * sy, 0, v.h)));
    if (Math.hypot(x2 - x1, y2 - y1) < v.w * .008) continue;
    const c = Object.hasOwn(KAT, m.key) && forType(p.type).includes(KAT[m.key]) ? KAT[m.key] : null, used = placed(p), name = txt(m.name, 60);
    let it = m.same ? p.items.find(i => i.n === Number(m.same) && used.has(i.id)) : null;
    if (it && v.marks.some(k => k.item === it.id)) continue;
    if (!it && c) { it = p.items.find(i => i.k === c.k && !used.has(i.id) && !i.na); if (it) { if (name && !filled(it)) it.name = name; } else it = null; }
    if (!it) { const parts = c ? c.parts : Array.isArray(m.parts) && m.parts.length ? m.parts.slice(0, 4).map(s => txt(s, 16)) : null;
      it = mkItem({ k: c?.k, name: name || c?.name || 'Ukuran', parts, why: txt(m.why, 120) || c?.why, c: c ? c.c : !!m.crit }, { src: 'ai', n: Math.max(0, ...p.items.map(i => i.n)) + 1 }); p.items.push(it); }
    v.marks.push({ id: uid(), item: it.id, x1, y1, x2, y2 }); got++;
  }
  return got;
}
// Buang tanda satu paparan; ukuran AI yang tinggal kosong dan tak ditanda di tempat lain turut dibuang
function clearMarks(p, v) {
  const ids = new Set(v.marks.map(m => m.item)); v.marks = []; const s = placed(p);
  p.items = p.items.filter(i => !(ids.has(i.id) && !s.has(i.id) && i.src === 'ai' && !filled(i)));
}
function withGrid(c) {
  const g = canv(c.width, c.height), x = g.getContext('2d'), f = Math.round(c.width / 55); x.drawImage(c, 0, 0); x.font = `bold ${f}px sans-serif`; x.textBaseline = 'top';
  for (let i = 0; i <= 10; i++) { const X = c.width * i / 10, Y = c.height * i / 10; x.strokeStyle = i % 5 ? 'rgba(255,0,200,.5)' : 'rgba(255,0,200,.9)'; x.lineWidth = i % 5 ? 1 : 2; x.beginPath(); x.moveTo(X, 0); x.lineTo(X, c.height); x.moveTo(0, Y); x.lineTo(c.width, Y); x.stroke();
    const lab = (t, a, b) => { const w = x.measureText(t).width + 6; a = clamp(a, 0, c.width - w); b = clamp(b, 0, c.height - f - 4); x.fillStyle = '#000'; x.fillRect(a, b, w, f + 4); x.fillStyle = '#fff'; x.fillText(t, a + 3, b + 2); }; lab(i * 100, X, 0); lab(i * 100, 0, Y); }
  return g;
}
const RALAT = { not_granted: 'AI belum dibenarkan. Muat semula halaman dan benarkan guna Claude.', rate_limited: 'Had penggunaan Claude dah dicapai. Cuba sekejap lagi.', cancelled: 'Dihentikan. Tanda yang dah siap kekal.', session_expired: 'Sesi tamat. Log masuk semula.', image_rejected: 'Gambar ini tak dapat dibaca. Cuba gambar lain.', invalid_json: 'Jawapan AI tak lengkap. Tekan jana sekali lagi.', refused: 'AI tak dapat proses gambar ini. Cuba gambar lain.' };
const canAI = () => !!(sample && limits?.images);
async function generate() {
  if (!canAI() || busy || !P || P.demo) return;
  const p = P, todo = p.views.filter(v => v.kind === 'foto' && !v.done); ctl = new AbortController(); busy = true; const t0 = Date.now(); let step = '';
  const say = s => { step = s; tick(); }, tick = () => { if (P === p) $('genmsg').textContent = `${step} (${Math.round((Date.now() - t0) / 1000)} saat)`; }, timer = setInterval(tick, 1000); undo = []; drawGen();
  const opt = images => ({ images, signal: ctl.signal, modelTier: 'complex', cache: false });
  try {
    for (const [i, v] of todo.entries()) {
      say(`Membaca gambar ${i + 1} daripada ${todo.length} dan menanda ukuran`);
      const c = shrink((await photo(v)).c, 1400), two = limits.images.maxCount > 1, list = [await toBlob(c)]; if (two) list.push(await toBlob(withGrid(c)));
      const j = await sample.json(promptFoto(p, two), opt(list));
      if (!p.views.includes(v)) continue;
      clearMarks(p, v); if (!addMarks(p, v, j?.marks, v.w / 1000, v.h / 1000)) throw { code: 'invalid_json' };
      v.title = txt(j.title, 40) || v.title; v.notes = (Array.isArray(j.notes) ? j.notes : []).slice(0, 4).map(s => txt(s, 140)); v.done = true; p.plan = false;
      renumber(p); if (P === p) { tab = v.id; sel = null; touch(); draw(); } else later(p);
    }
    const fotos = p.views.filter(v => v.kind === 'foto' && v.done);
    if (fotos.length && !p.plan) {
      say('Melukis pelan dan pandangan depan'); const list = []; for (const v of fotos.slice(0, limits.images.maxCount)) list.push(await toBlob(shrink((await photo(v)).c, 1200)));
      const j = await sample.json(promptPelan(p), opt(list)); 
      const fresh = (Array.isArray(j?.views) ? j.views : []).slice(0, 4).map(o => ({ o, v: { id: uid(), kind: 'lukisan', title: txt(o?.title, 40) || 'Pelan', w: 1000, h: 640, marks: [], notes: (Array.isArray(o?.notes) ? o.notes : []).slice(0, 3).map(s => txt(s, 140)), shapes: cleanShapes(o?.shapes) } })).filter(x => x.v.shapes.length);
      if (!fresh.length) throw { code: 'invalid_json' };
      for (const v of p.views.filter(v => v.kind === 'lukisan')) clearMarks(p, v);
      p.views = p.views.filter(v => v.kind !== 'lukisan');
      for (const { o, v } of fresh) { p.views.push(v); addMarks(p, v, o.marks, 1, 1); }
      p.plan = true; renumber(p);
    }
    if (P === p) touch(); else later(p); toast('Peta ukuran siap. Semak tanda, kemudian simpan PDF.');
  } catch (e) { toast(RALAT[e?.code] || 'Sambungan ke AI terputus. Tekan jana untuk sambung dari gambar yang belum siap.'); }
  finally { clearInterval(timer); busy = false; ctl = null; if (P) draw(); }
}
const later = p => { p.updated = Date.now(); lset('p:' + p.id, { dirty: true, p }); queue.add(p.id); flush(); };
const STYLE = ['dinding', 'potong', 'bukaan', 'perabot', 'halus'];
function cleanShapes(a) {
  return (Array.isArray(a) ? a : []).slice(0, 40).map(s => { const p = (Array.isArray(s?.p) ? s.p : []).map(Number); if (!['r', 'l', 'p'].includes(s?.t) || p.some(n => !isFinite(n)) || p.length < 4 || p.length > 80) return null;
    const q = s.t === 'r' ? p.slice(0, 4) : p.slice(0, p.length & ~1).map((n, i) => clamp(n, 0, i % 2 ? 640 : 1000)); if (s.t === 'r') { if (q[2] < 0) { q[0] += q[2]; q[2] *= -1; } if (q[3] < 0) { q[1] += q[3]; q[3] *= -1; } }
    return { t: s.t, p: q, s: STYLE.includes(s.s) ? s.s : 'halus', l: txt(s.l, 24) }; }).filter(Boolean);
}

/* ---------- Lukis peta ---------- */
// Letak tag tanpa bertindih. size(m) -> [w,h]; pulangkan kotak {x,y,w,h} dalam unit paparan
function layout(v, size) {
  const put = [], hit = (a, g) => put.reduce((s, b) => s + Math.max(0, Math.min(a.x + a.w + g, b.x + b.w) - Math.max(a.x - g, b.x)) * Math.max(0, Math.min(a.y + a.h + g, b.y + b.h) - Math.max(a.y - g, b.y)), 0), out = {};
  for (const m of v.marks) {
    const [w, h] = size(m), dx = m.x2 - m.x1, dy = m.y2 - m.y1, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L; let best = null, bs = Infinity;
    for (const off of [0, .8, -.8, 1.6, -1.6, 2.6, -2.6, 3.8, -3.8]) for (const t of [.5, .32, .68, .15, .85]) {
      const a = { x: clamp(m.x1 + dx * t + nx * off * (Math.abs(nx) * w + Math.abs(ny) * h) - w / 2, 0, v.w - w), y: clamp(m.y1 + dy * t + ny * off * (Math.abs(nx) * w + Math.abs(ny) * h) - h / 2, 0, v.h - h), w, h }, s = hit(a, h * .1) * 60 / (w * h) + Math.abs(off) * 3 + Math.abs(t - .5);
      if (s < bs) { bs = s; best = a; }
    }
    put.push(best); out[m.id] = best;
  }
  return out;
}
const GAYA = { lantai: ['#ffffff', '#131a2b', 5], dinding: ['none', '#131a2b', 5], potong: ['#d5dbe8', '#131a2b', 2.5], bukaan: ['#e3ecff', '#1b46c2', 2.5], perabot: ['#f4f6fb', '#525c73', 2.5], halus: ['none', '#7c879f', 2] };
const shapeD = s => { const p = s.p; if (s.t === 'r') return `M${p[0]} ${p[1]}h${p[2]}v${p[3]}h${-p[2]}z`; let d = ''; for (let i = 0; i < p.length; i += 2) d += (i ? 'L' : 'M') + p[i] + ' ' + p[i + 1]; return d + (s.t === 'p' ? 'z' : ''); };
const labelAt = s => { if (s.t === 'r') return [s.p[0] + s.p[2] / 2, s.p[1] + s.p[3] / 2]; const xs = s.p.filter((_, i) => !(i % 2)), ys = s.p.filter((_, i) => i % 2); return [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...ys) + Math.max(...ys)) / 2]; };
const shapesSvg = v => (v.shapes || []).map(s => { const g = GAYA[s.s], [x, y] = labelAt(s); return `<path d="${shapeD(s)}" fill="${s.t === 'l' ? 'none' : g[0]}" stroke="${g[1]}" stroke-width="${g[2]}" stroke-linejoin="round"/>${s.l ? `<text x="${x}" y="${y + 7}" text-anchor="middle" font-size="21" font-weight="600" fill="#3c465c">${esc(s.l)}</text>` : ''}`; }).join('');
const value = i => i.vals.filter(x => x.trim()).join(' / ');
function marksSvg(v, u, items, selected) {
  const size = m => { const i = items(m.item), t = value(i); return [u * (26 + (t ? Math.min(t.length, 16) * 8.4 + 10 : 34)), u * 24]; }, tags = layout(v, size);
  let a = '', b = '';
  for (const m of v.marks) {
    const i = items(m.item), on = m.id === selected, L = Math.hypot(m.x2 - m.x1, m.y2 - m.y1) || 1, nx = -(m.y2 - m.y1) / L * u * 7, ny = (m.x2 - m.x1) / L * u * 7, g = tags[m.id], cx = g.x + g.w / 2, cy = g.y + g.h / 2, t = clamp(((cx - m.x1) * (m.x2 - m.x1) + (cy - m.y1) * (m.y2 - m.y1)) / L / L, 0, 1), px = m.x1 + (m.x2 - m.x1) * t, py = m.y1 + (m.y2 - m.y1) * t;
    const d = `M${m.x1} ${m.y1}L${m.x2} ${m.y2}M${m.x1 - nx} ${m.y1 - ny}L${m.x1 + nx} ${m.y1 + ny}M${m.x2 - nx} ${m.y2 - ny}L${m.x2 + nx} ${m.y2 + ny}`, far = Math.hypot(px - cx, py - cy) > u * 16 ? `<path d="M${px} ${py}L${cx} ${cy}" stroke="#e5311d" stroke-width="${u}" stroke-dasharray="${u * 3}"/>` : '';
    a += `<g class="mk" data-m="${m.id}"><path d="M${m.x1} ${m.y1}L${m.x2} ${m.y2}" stroke="transparent" stroke-width="${u * 18}"/><path d="${d}" stroke="#fff" stroke-width="${u * (on ? 7 : 4.4)}" stroke-linecap="round" fill="none"/><path d="${d}" stroke="${on ? '#1b46c2' : '#e5311d'}" stroke-width="${u * (on ? 3.6 : 2)}" stroke-linecap="round" fill="none"/>${far}</g>`;
    const val = value(i);
    b += `<g class="mk" data-m="${m.id}"><rect x="${g.x}" y="${g.y}" width="${g.w}" height="${g.h}" rx="${u * 5}" fill="#fff" stroke="${on ? '#1b46c2' : '#131a2b'}" stroke-width="${u * (on ? 3 : 1.3)}"/><path d="M${g.x + u * 5} ${g.y}h${u * 21}v${g.h}h${-u * 21}a${u * 5} ${u * 5} 0 0 1 ${-u * 5} ${-u * 5}v${-(g.h - u * 10)}a${u * 5} ${u * 5} 0 0 1 ${u * 5} ${-u * 5}z" fill="${full(i) ? '#1b46c2' : '#ffd52e'}"/><text x="${g.x + u * 13}" y="${g.y + u * 17.5}" text-anchor="middle" font-size="${u * 15}" font-weight="700" fill="${full(i) ? '#fff' : '#131a2b'}">${i.n}</text>${val ? `<text x="${g.x + u * 31}" y="${g.y + u * 17.5}" font-size="${u * 14.5}" font-weight="600" fill="#131a2b">${esc(val.length > 16 ? val.slice(0, 15) + '…' : val)}</text>` : ''}</g>`;
    if (on && v.kind !== 'panduan') b += [1, 2].map(k => `<g class="hd" data-h="${k}"><circle cx="${m['x' + k]}" cy="${m['y' + k]}" r="${u * 22}" fill="transparent"/><circle cx="${m['x' + k]}" cy="${m['y' + k]}" r="${u * 9}" fill="#fff" fill-opacity=".85" stroke="#1b46c2" stroke-width="${u * 3}"/></g>`).join('');
  }
  return a + b;
}

/* ---------- Skrin ---------- */
const view = () => allViews().find(v => v.id === tab), mark = v => v?.marks.find(m => m.id === sel);
let drawId = 0;
async function drawStage() {
  const v = view(), id = ++drawId, box = $('box'); $('stage').hidden = !v; $('work').classList.toggle('two', !!v); if (!v) return;
  let href = '';
  if (v.kind === 'foto') { try { href = (await (base === 'garis' ? sketch(v) : photo(v))).url; } catch (e) { href = ''; } if (id !== drawId) return; }
  const u = v.w / Math.max(260, (box.clientWidth || 700)) / zoom;
  box.className = mode === 'tambah' ? 'add' : '';
  box.innerHTML = `<svg viewBox="0 0 ${v.w} ${v.h}" style="width:${zoom * 100}%;font-family:'Barlow Condensed',sans-serif" role="img" aria-label="${esc(v.title)}">${v.kind === 'foto' ? (href ? `<image href="${href}" width="${v.w}" height="${v.h}"/>` : `<rect width="${v.w}" height="${v.h}" fill="#dfe4ef"/><text x="${v.w / 2}" y="${v.h / 2}" text-anchor="middle" font-size="${u * 18}" fill="#131a2b">Gambar tak dapat dimuat. Semak talian.</text>`) : shapesSvg(v)}${marksSvg(v, u, byId, sel)}</svg>`;
  const B = (id, t, on, dis) => `<button data-t="${id}" class="${on ? 'on' : ''}" ${on !== undefined ? `aria-pressed="${!!on}"` : ''} ${dis ? 'disabled' : ''}>${t}</button>`;
  $('tools').innerHTML = (v.kind === 'foto' ? B('foto', 'Gambar', base === 'foto') + B('garis', 'Lukisan garisan', base === 'garis') : '') + (v.kind !== 'panduan' ? B('tambah', mode === 'tambah' ? 'Seret garis pada gambar' : 'Tambah ukuran', mode === 'tambah') : '') + B('zoom', zoom > 1 ? 'Kecilkan' : 'Besarkan') + B('undo', 'Undur', undefined, !undo.length) + (v.kind === 'foto' ? (v.done && canAI() && !P.demo ? B('semula', 'Jana semula', undefined, busy) : '') : '') + (v.kind !== 'panduan' && !P.demo ? B('buang', 'Buang paparan', undefined, busy) : '');
  $('notes').innerHTML = (v.kind === 'panduan' ? ['Ukuran wajib ini belum ditanda pada mana-mana gambar. Lukisan ini contoh umum, tak ikut bentuk tapak awak.'] : v.notes || []).map(n => `<li>${esc(n)}</li>`).join('');
}
const itemRow = (i, m) => `<button class="item ${full(i) ? 'ok' : ''} ${(m && m === sel) || (!m && sel === 'i' + i.id) ? 'sel' : ''}" data-i="${i.id}" data-m="${m || ''}"><i>${i.n}</i><b>${esc(i.name)}</b><em class="${filled(i) ? '' : 'no'}">${i.na ? 'tiada' : filled(i) ? esc(value(i)) + ' mm' : i.parts.length > 1 ? i.parts.length + ' bacaan' : 'kosong'}</em><small>${esc(i.why)}</small></button>`;
function drawItems() {
  const v = view(), el = $('items');
  if (v) { const seen = new Set(); el.innerHTML = `<h2>${esc(v.title)}</h2>` + (v.marks.filter(m => !seen.has(m.item) && seen.add(m.item)).map(m => itemRow(byId(m.item), m.id)).join('') || '<p style="margin-top:10px">Belum ada tanda. Tekan Jana peta ukuran, atau Tambah ukuran untuk tanda sendiri.</p>'); return; }
  const a = P.items.filter(i => !i.na).sort((x, y) => x.n - y.n), na = P.items.filter(i => i.na);
  el.innerHTML = `<h2>Semua ukuran</h2><div class="row" style="margin-block:8px"><button data-a="new">Tambah ukuran tanpa gambar</button><button data-a="num">Susun semula nombor</button></div>` + a.filter(i => !full(i)).map(i => itemRow(i)).join('') + (a.some(full) ? '<h2 style="margin-top:24px">Sudah diisi</h2>' : '') + a.filter(full).map(i => itemRow(i)).join('') + (na.length ? '<h2 style="margin-top:24px">Tak berkenaan di tapak ini</h2>' + na.map(i => itemRow(i)).join('') : '');
}
const current = () => { if (!sel) return null; if (sel[0] === 'i') return byId(sel.slice(1)) || null; const m = mark(view()); return m ? byId(m.item) : null; };
function drawDock() {
  const i = current(), d = $('dock'); d.hidden = !i; $('foot').hidden = !!i; if (!i) { more = false; return; }
  const m = mark(view()), own = m && view().kind !== 'panduan', free = P.items.filter(x => !x.na && x.id !== i.id).sort((a, b) => a.n - b.n);
  d.innerHTML = `<div class="hdr"><b>${i.n}. ${esc(i.name)}</b><button data-d="tutup">Tutup</button></div>
  <div class="vals">${i.parts.map((p, k) => `<label for="v${k}">${esc(p || 'Ukuran')} (mm)<input type="text" inputmode="decimal" id="v${k}" data-v="${k}" value="${esc(i.vals[k])}" autocomplete="off" maxlength="12" enterkeyhint="next"></label>`).join('')}</div>
  <div class="row" style="margin-top:10px"><button class="go" data-d="next">Seterusnya</button><button data-d="na">${i.na ? 'Ada di tapak' : 'Tak berkenaan'}</button><button data-d="more" aria-expanded="${more}">Edit</button></div>
  ${more ? `<div class="more"><label>Nama ukuran<input type="text" id="d-name" value="${esc(i.name)}" maxlength="60"></label><label>Label kotak, asingkan dengan koma<input type="text" id="d-parts" value="${esc(i.parts.join(', '))}" maxlength="80" placeholder="Contoh: Atas, Tengah, Bawah"></label>
  ${own ? `<label>Garis ini untuk ukuran<select id="d-to"><option value="">${i.n}. ${esc(i.name)}</option>${free.map(x => `<option value="${x.id}">${x.n}. ${esc(x.name)}</option>`).join('')}</select></label>` : ''}<div class="row">${own ? '<button data-d="buang">Buang garis ini</button>' : ''}${!i.k ? '<button data-d="padam">Padam ukuran</button>' : ''}</div></div>` : ''}`;
}
function drawTabs() {
  const V = allViews(); if (tab !== 'semua' && !V.some(v => v.id === tab)) { tab = V[0]?.id || 'semua'; sel = null; }
  $('tabs').innerHTML = V.map(v => { const n = new Set(v.marks.filter(m => !full(byId(m.item))).map(m => m.item)).size; return `<button data-v="${v.id}" class="${v.id === tab ? 'on' : ''}">${esc(v.title)}${v.marks.length ? ` (${n || 'siap'})` : ''}</button>`; }).join('') + `<button data-v="semua" class="${tab === 'semua' ? 'on' : ''}">Semua ukuran</button>`;
}
function drawGen() {
  const n = P.views.filter(v => v.kind === 'foto').length, todo = P.views.filter(v => v.kind === 'foto' && !v.done).length, m = $('genmsg');
  $('stop').hidden = !busy; $('run').hidden = busy || !canAI() || !!P.demo || !n || (!todo && P.plan); $('addp').hidden = busy || !!P.demo;
  $('run').textContent = todo || !n ? 'Jana peta ukuran' : 'Lukis pelan';
  if (busy) return;
  m.textContent = P.demo ? 'Projek contoh. Cuba tekan tag bernombor, isi ukuran, dan simpan PDF. Perubahan di sini tak disimpan.' : !n ? 'Tambah gambar tapak. Ambil setiap dinding dari depan, seluruh dinding dari lantai ke siling kalau boleh.' : !ready ? 'Menyambung ke Claude…' : !canAI() ? 'AI tak tersedia di paparan ini. Buka halaman ini dalam Claude, atau tanda sendiri dengan Tambah ukuran.' : todo ? `${todo} gambar belum ditanda. Semak jenis kerja: ${JENIS[P.type]}.` : P.plan ? 'Semua gambar dah ditanda. Semak dulu sebelum ke tapak: AI boleh terlepas atau tersasar.' : 'Gambar dah ditanda. Pelan belum dilukis.';
}
function draw() {
  if (!P) return; $('ttl').textContent = P.name; drawTabs(); drawGen(); drawStage(); drawItems(); drawDock();
  const a = P.items.filter(i => !i.na), crit = a.filter(i => i.crit && !full(i)).length; $('cnt').textContent = `${a.filter(full).length} / ${a.length} diisi`; $('cnt2').textContent = crit ? `${crit} ukuran kritikal lagi` : 'Semua ukuran kritikal ada';
}
function drawHome() {
  const a = Object.values(projects).sort((x, y) => y.updated - x.updated);
  $('projs').className = a.length ? 'projs' : ''; $('projs').innerHTML = a.map(p => { const n = p.items.filter(i => !i.na), f = n.filter(full).length; return `<button class="proj" data-p="${esc(p.id)}"><b>${esc(p.name)}</b><span>${esc(JENIS[p.type] || '')}${p.client ? ', ' + esc(p.client) : ''}</span><span>${f} / ${n.length} diisi, ${p.views.filter(v => v.kind === 'foto').length} gambar</span><div class="meter"><i style="width:${n.length ? f / n.length * 100 : 0}%"></i></div></button>`; }).join('') || '<div class="empty"><p><b>Belum ada projek.</b> Pilih gambar tapak dari telefon. Lepas itu pilih jenis kerja, dan Claude akan tandakan ukuran.</p><p>Tiada gambar? <button class="bare" id="blank">Mula dengan lukisan panduan saja</button></p></div>';
}
function open(p, t) {
  P = p; tab = t || ''; sel = null; undo = []; zoom = 1; mode = 'isi'; projects[p.id] = p; if (p.demo) delete projects[p.id]; renumberIfNew(p);
  $('home').hidden = true; $('proj').hidden = false; $('saveState').textContent = ''; $('f-name').value = p.name; $('f-type').value = p.type; $('f-client').value = p.client; $('f-note').value = p.note; $('info').open = false; $('info').hidden = !!p.demo; draw(); scrollTo(0, 0);
}
const renumberIfNew = p => { if (p.items.some(i => !i.n)) renumber(p); };
function home() { ctl?.abort(); P = null; sel = null; $('home').hidden = false; $('proj').hidden = true; drawHome(); scrollTo(0, 0); }
function contoh() {
  const p = { ...newProject('dapur', 'Contoh: dapur kosong'), demo: true, plan: true }, v = { id: 'demo-foto', kind: 'foto', scene: true, title: 'Dinding sinki', w: 1200, h: 800, done: true, marks: [], notes: ['Rasuk melintang di siling dan tiang di penjuru kanan.', 'Pintu di dinding kiri: semak ayunan sebelum letak kabinet.'] }, isi = { dinding_lebar: ['3012', '3008', '3015'], tingkap_lebar: ['1180'], tingkap_kiri: ['1055'], skirting: ['100', '12'] };
  for (const [k, x1, y1, x2, y2, name] of CONTOH_TANDA) { let i = p.items.find(i => i.k === k && !v.marks.some(m => m.item === i.id)); if (!i) p.items.push(i = mkItem(KAT[k], { src: 'ai' })); if (name) i.name = name; if (isi[k]) i.vals = isi[k]; v.marks.push({ id: uid(), item: i.id, x1, y1, x2, y2 }); }
  p.views.push(v); renumber(p); open(p, v.id);
}

/* ---------- Kejadian ---------- */
$('f-type').innerHTML = TYPES.map(t => `<option value="${t}">${JENIS[t]}</option>`).join('');
$('new').onclick = () => { P = null; $('file').click(); };
$('addp').onclick = () => $('file').click();
$('file').onchange = e => { const f = [...e.target.files]; e.target.value = ''; addFiles(f); };
$('demo').onclick = contoh; $('back').onclick = home; $('run').onclick = generate; $('stop').onclick = () => ctl?.abort();
$('projs').onclick = e => { const b = e.target.closest('[data-p]'); if (b) open(projects[b.dataset.p]); if (e.target.id === 'blank') { open(newProject('dapur', 'Projek baru')); $('info').open = true; touch(); } };
for (const k of ['name', 'client', 'note']) $('f-' + k).oninput = e => { P[k] = e.target.value; if (k === 'name') $('ttl').textContent = P.name; touch(); };
$('f-type').onchange = e => {   // tukar jenis: ukuran wajib yang kosong dan belum ditanda diganti
  const t = e.target.value; change(() => { P.type = t; const s = placed(P); P.items = P.items.filter(i => i.src !== 'wajib' || s.has(i.id) || filled(i)); for (const c of forType(t)) if (!P.items.some(i => i.k === c.k)) P.items.push(mkItem(c)); }); undo = []; draw();
};
let armed = 0;
$('del').onclick = async e => {
  if (Date.now() - armed > 5000) { armed = Date.now(); e.target.textContent = 'Tekan sekali lagi untuk padam'; setTimeout(() => $('del').textContent = 'Padam projek', 5000); return; }
  armed = 0; const p = P; 
  try { if (db) await db.doc('projects/' + p.id).delete(); } catch (x) { toast('Tak dapat padam sekarang. Semak talian.'); return; }
  queue.delete(p.id); delete projects[p.id]; lset('p:' + p.id, null); for (const v of p.views) if (v.photo && assets) assets.delete(v.photo).catch(() => { }); home();
};
$('tabs').onclick = e => { const b = e.target.closest('[data-v]'); if (b) { tab = b.dataset.v; sel = null; zoom = 1; mode = 'isi'; draw(); } };
$('tools').onclick = async e => {
  const t = e.target.closest('[data-t]')?.dataset.t, v = view(); if (!t) return;
  if (t === 'foto' || t === 'garis') base = t; if (t === 'zoom') zoom = zoom > 1 ? 1 : 2.2; if (t === 'tambah') { mode = mode === 'tambah' ? 'isi' : 'tambah'; sel = null; }
  if (t === 'undo' && undo.length) { Object.assign(P, JSON.parse(undo.pop())); sel = null; touch(); }
  if (t === 'semula') { v.done = false; toast('Tekan Jana peta ukuran untuk tanda semula gambar ini.'); touch(); }
  if (t === 'buang') { change(() => { clearMarks(P, v); P.views = P.views.filter(x => x.id !== v.id); }); toast('Paparan dibuang. Tekan Undur kalau tersilap.'); }
  draw();
};
const pick = (id, focus) => { sel = id; more = false; mode = 'isi'; draw(); if (focus) $('v0')?.focus({ preventScroll: true }); };
$('items').onclick = e => {
  const a = e.target.closest('[data-a]')?.dataset.a, b = e.target.closest('[data-i]');
  if (a === 'num') { change(() => renumber(P, true)); P.locked = false; toast('Nombor disusun semula. PDF lama tak lagi sepadan.'); return; }
  if (a === 'new') { let i; change(() => P.items.push(i = mkItem({ name: 'Ukuran baru' }, { src: 'saya' }))); sel = 'i' + i.id; more = true; draw(); return; }
  if (b) pick(b.dataset.m || 'i' + b.dataset.i, true);
};
function next() {
  const v = view(), i = current(), seen = new Set(), list = v ? v.marks.filter(m => !seen.has(m.item) && seen.add(m.item)).map(m => [m.id, byId(m.item)]) : P.items.filter(x => !x.na).sort((a, b) => a.n - b.n).map(x => ['i' + x.id, x]);
  const at = list.findIndex(x => x[1] === i), r = [...list.slice(at + 1), ...list.slice(0, Math.max(0, at))].find(x => !full(x[1]));
  if (r) pick(r[0], true); else { sel = null; draw(); toast('Semua ukuran di paparan ini dah diisi.'); }
}
$('dock').oninput = e => { const i = current(); if (!i) return; if (e.target.dataset.v !== undefined) { i.vals[+e.target.dataset.v] = e.target.value; touch(); } };
$('dock').onfocusin = e => { if (e.target.dataset.v !== undefined) snap(); };
$('dock').onkeydown = e => { if (e.key === 'Enter' && e.target.dataset.v !== undefined) { e.preventDefault(); const n = $('v' + (+e.target.dataset.v + 1)); n ? n.focus() : next(); } };
$('dock').onchange = e => {
  const i = current(); if (!i) return; const x = e.target;
  if (x.dataset.v !== undefined) { drawStage(); drawItems(); drawTabs(); return; }
  if (x.id === 'd-name' && x.value.trim()) change(() => i.name = x.value.trim());
  if (x.id === 'd-parts') change(() => { const p = x.value.split(',').map(s => s.trim()).filter(Boolean).slice(0, 4); i.parts = p.length ? p : ['']; i.vals = i.parts.map((_, k) => i.vals[k] || ''); });
  if (x.id === 'd-to' && x.value) change(() => { mark(view()).item = x.value; if (i.src !== 'wajib' && !filled(i) && !placed(P).has(i.id)) P.items = P.items.filter(z => z !== i); });
};
$('dock').onclick = e => {
  const d = e.target.closest('[data-d]')?.dataset.d, i = current(); if (!d || !i) return;
  if (d === 'tutup') { sel = null; draw(); } if (d === 'next') next(); if (d === 'more') { more = !more; drawDock(); }
  if (d === 'na') { change(() => { i.na = !i.na; if (i.na) for (const v of P.views) v.marks = v.marks.filter(m => m.item !== i.id); }); sel = null; draw(); toast(i.na ? 'Dialih ke senarai tak berkenaan dalam Semua ukuran.' : 'Dimasukkan semula ke dalam peta.'); }
  if (d === 'buang') { const v = P.views.find(v => v.id === tab); change(() => { v.marks = v.marks.filter(m => m.id !== sel); if (i.src !== 'wajib' && !filled(i) && !placed(P).has(i.id)) P.items = P.items.filter(x => x !== i); }); }
  if (d === 'padam') change(() => { for (const v of P.views) v.marks = v.marks.filter(m => m.item !== i.id); P.items = P.items.filter(x => x !== i); });
};
// Seret hujung garis, atau lukis garis baru
let drag = null;
const at = e => { const s = $('box').firstElementChild, r = s.getBoundingClientRect(), v = view(); return [clamp((e.clientX - r.left) / r.width * v.w, 0, v.w), clamp((e.clientY - r.top) / r.height * v.h, 0, v.h)].map(Math.round); };
$('box').onpointerdown = e => {
  const v = P.views.find(x => x.id === tab), h = e.target.closest('[data-h]');
  if (h && v) { snap(); drag = { m: mark(v), k: h.dataset.h }; }
  else if (mode === 'tambah' && v) { const [x, y] = at(e); snap(); drag = { fresh: true, k: 2, v, m: { id: uid(), item: '', x1: x, y1: y, x2: x, y2: y } }; }
  if (drag) { e.preventDefault(); $('box').setPointerCapture(e.pointerId); }
};
$('box').onpointermove = e => {
  if (!drag) return; const [x, y] = at(e), m = drag.m; m['x' + drag.k] = x; m['y' + drag.k] = y;
  if (drag.fresh) { const s = $('box').firstElementChild; let l = s.querySelector('#temp'); if (!l) { l = document.createElementNS('http://www.w3.org/2000/svg', 'path'); l.id = 'temp'; l.setAttribute('stroke', '#1b46c2'); l.setAttribute('stroke-width', drag.v.w / 200); s.append(l); } l.setAttribute('d', `M${m.x1} ${m.y1}L${m.x2} ${m.y2}`); } else drawStage();
};
const drop = e => {
  if (!drag) return; const d = drag; drag = null;
  if (d.fresh) { if (e.type === 'pointercancel' || Math.hypot(d.m.x2 - d.m.x1, d.m.y2 - d.m.y1) < d.v.w * .015) { undo.pop(); drawStage(); return; } const i = mkItem({ name: 'Ukuran baru' }, { src: 'saya' }); P.items.push(i); d.m.item = i.id; d.v.marks.push(d.m); sel = d.m.id; mode = 'isi'; more = true; renumber(); }
  touch(); draw(); if (d.fresh) $('d-name')?.select();
};
$('box').onpointerup = drop; $('box').onpointercancel = drop;
$('box').onclick = e => { if (mode === 'tambah') return; const g = e.target.closest('[data-m]'); if (g) pick(g.dataset.m, true); };
let rw = 0; const ro = new ResizeObserver(() => { const w = $('box').clientWidth; if (P && Math.abs(w - rw) > 20) { rw = w; drawStage(); } }); ro.observe($('box'));

async function save(filename, data) {
  if (downloads) { try { await downloads.save({ filename, data }); return true; } catch (e) { if (e?.code !== 'declined') toast(e?.code === 'host_unavailable' ? 'App ini tak boleh simpan fail. Buka halaman ini dalam browser telefon.' : 'Fail tak dapat disimpan. Cuba sekali lagi.'); return false; } }
  if (window.claude) { toast('Simpan fail tak tersedia di paparan ini.'); return false; }
  const a = document.createElement('a'); a.href = URL.createObjectURL(data); a.download = filename; a.click(); return true;
}
const fname = ext => (P.name.replace(/[^\w\- ]+/g, '').trim() || 'peta-ukur') + ext;
$('csv').onclick = () => { const q = s => { s = String(s); if (/^[=+\-@]/.test(s) && !/^-?[\d.]+$/.test(s)) s = "'" + s; return `"${s.replace(/"/g, '""')}"`; }; save(fname('.csv'), new Blob(['\ufeffNo,Ukuran,Bacaan,Nilai (mm),Kritikal\r\n' + P.items.filter(i => !i.na).sort((a, b) => a.n - b.n).flatMap(i => i.parts.map((p, k) => [i.n, i.name, p, i.vals[k], i.crit ? 'ya' : ''].map(q).join(','))).join('\r\n')], { type: 'text/csv' })); };
$('pdf').onclick = async e => { const b = e.target, p = P; b.disabled = true; b.textContent = 'Menyusun PDF…'; try { const blob = await buatPdf(p, base === 'garis'); if (await save(fname('.pdf'), blob)) { p.locked = true; if (P === p) touch(); } } catch (x) { console.error(x); toast('PDF gagal disusun. Semak talian dan cuba lagi.'); } b.disabled = false; b.textContent = 'Simpan PDF'; };

/* ---------- Mula ---------- */
{
  const T = [['dinding_tinggi', 275, 196, 275, 590, 1], ['tingkap_kiri', 240, 300, 450, 300, 2], ['tingkap_lebar', 450, 228, 690, 228, 3], ['dinding_lebar', 240, 440, 884, 440, 4], ['tingkap_tinggi', 725, 250, 725, 400, 5], ['paip_y', 650, 480, 650, 590, 6], ['soket_y', 777, 450, 777, 590, 7], ['tiang', 884, 340, 960, 340, 8], ['rasuk', 1010, 110, 1010, 690, 9]];
  const I = Object.fromEntries(T.map(t => [t[0], { n: t[5], vals: [''] }]));
  $('art').innerHTML = `<defs><clipPath id="kiri"><path d="M0 0H560L440 800H0z"/></clipPath><clipPath id="kanan"><path d="M560 0H1200V800H440z"/></clipPath></defs><g clip-path="url(#kiri)">${adegan(false)}</g><g clip-path="url(#kanan)"><path d="M0 0H1200V800H0z" fill="#1b46c2"/>${adegan(true)}</g><path d="M560 0L440 800" stroke="#ffd52e" stroke-width="7"/><g style="font-family:'Barlow Condensed',sans-serif">${marksSvg({ w: 1200, h: 800, marks: T.slice(1).map(t => ({ id: t[0], item: t[0], x1: t[1], y1: t[2], x2: t[3], y2: t[4] })) }, 1.75, k => I[k], null)}</g>`;
  loadLocal(); drawHome();
  const start = d => { const p = d?.pid && projects[d.pid]; if (p && !P) open(p, d.tab); };
  window.claude?.hot?.snapshot?.(() => ({ pid: P && !P.demo ? P.id : '', tab })); window.claude?.hot?.ready ? window.claude.hot.ready(start) : start(window.claude?.hot?.data);
  const use = n => window.claude?.use ? window.claude.use(n).catch(() => null) : Promise.resolve(null);
  use('downloads').then(d => downloads = d); use('assets').then(a => { assets = a; flush(); });
  use('sample').then(async s => { sample = s; limits = s ? await s.limits().catch(() => null) : null; ready = true; if (P) draw(); });
  use('db').then(async d => { db = d; if (!d) return; try { await loadCloud(); if (!P) drawHome(); } catch (e) { toast('Projek dari awan belum dapat dimuat. Yang dalam telefon masih boleh dibuka.'); } flush(); });
}
