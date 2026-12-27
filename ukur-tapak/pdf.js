// PDF A4 yang boleh dicetak dan ditulis tangan, atau diisi terus dalam pembaca PDF
let libP;
const lib = () => window.PDFLib ? Promise.resolve(window.PDFLib) : libP ||= new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js'; s.onload = () => ok(window.PDFLib); s.onerror = e => { libP = null; s.remove(); no(e); }; document.head.append(s); });
lib().catch(() => { });   // muat awal supaya PDF masih boleh dibuat bila talian hilang

async function buatPdf(p, garis) {
  const { PDFDocument, StandardFonts, rgb } = await lib(), doc = await PDFDocument.create(), F = await doc.embedFont(StandardFonts.Helvetica), B = await doc.embedFont(StandardFonts.HelveticaBold), form = doc.getForm();
  const W = 595.28, H = 841.89, M = 28, CW = W - 2 * M, hex = h => rgb(...[1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255)), INK = hex('#131a2b'), SOFT = hex('#525c73'), LINE = hex('#9aa5bd'), RED = hex('#d9260f'), BLUE = hex('#1b46c2'), YEL = hex('#ffd52e'), WHITE = rgb(1, 1, 1);
  const T = s => String(s ?? '').normalize('NFC').replace(/[^\x20-\x7E\xA0-\xFF–—‘’“”•…]/g, '');
  const wrap = (s, f, z, w, max) => { const out = []; let l = ''; for (const q of T(s).split(' ')) { const t = l ? l + ' ' + q : q; if (f.widthOfTextAtSize(t, z) <= w || !l) l = t; else { out.push(l); l = q; } } out.push(l); if (out.length > max) { out.length = max; out[max - 1] += '…'; } return out.map(x => { while (x.length > 2 && f.widthOfTextAtSize(x, z) > w + 4) x = x.slice(0, -2) + '…'; return x; }); };
  const pages = [], fields = {}, items = id => p.items.find(i => i.id === id), where = {};
  let pg, y;
  const text = (s, x, yy, z = 9, f = F, color = INK) => pg.drawText(T(s), { x, y: H - yy, size: z, font: f, color }), rect = (x, yy, w, h, o) => pg.drawRectangle({ x, y: H - yy - h, width: w, height: h, ...o }), line = (x1, y1, x2, y2, t, color, o) => pg.drawLine({ start: { x: x1, y: H - y1 }, end: { x: x2, y: H - y2 }, thickness: t, color, ...o });
  const page = title => { pg = doc.addPage([W, H]); pages.push(pg); rect(0, 0, W, 40, { color: BLUE }); text(wrap(title, B, 15, 330, 1)[0], M, 26, 15, B, WHITE); const n = wrap(p.name, F, 9, 170, 1)[0]; text(n, W - M - F.widthOfTextAtSize(n, 9), 25, 9, F, WHITE); y = 50; };
  // Medan yang sama pada gambar dan jadual berkongsi nilai
  const box = (i, k, x, yy, w, h) => {
    rect(x, yy, w, h, { color: WHITE, borderColor: INK, borderWidth: .8 }); const key = `u${i.n}_${k + 1}`; let f = fields[key]; if (!f) { f = fields[key] = form.createTextField(key); f.setMaxLength(14); if (i.vals[k]?.trim()) f.setText(T(i.vals[k]).slice(0, 14)); }
    f.addToPage(pg, { x: x + 1, y: H - yy - h + 1, width: w - 2, height: h - 2, borderWidth: 0, textColor: INK, font: F });
    f.setFontSize(h > 17 ? 11 : 9);
  };
  const bubble = (i, cx, cy, r) => { pg.drawCircle({ x: cx, y: H - cy, size: r, color: i.crit ? YEL : WHITE, borderColor: INK, borderWidth: .8 }); const s = String(i.n), z = r * (s.length > 2 ? .85 : 1.15); text(s, cx - B.widthOfTextAtSize(s, z) / 2, cy + z * .36, z, B); };

  const V = allViews(p).filter(v => v.marks.length);
  for (const [vi, v] of V.entries()) {
    page(v.title);
    if (!vi) {
      const c = (l, x, w, val) => { text(l, x, y + 9, 7.5, F, SOFT); line(x, y + 26, x + w, y + 26, .6, INK); if (val) text(wrap(val, F, 9, w, 1)[0], x, y + 22, 9); };
      c('Alamat / pelanggan', M, 200, p.client); c('Jenis kerja', M + 212, 100, JENIS[p.type]); c('Tarikh ukur', M + 324, 90); c('Diukur oleh', M + 426, CW - 426); y += 34;
      text('Semua dalam mm. Bulatan kuning = kritikal. Tulis dalam kotak pada gambar atau dalam jadual di bawah.', M, y + 8, 8, F, SOFT); y += 15;
    }
    const s = Math.min(CW / v.w, 385 / v.h), iw = v.w * s, ih = v.h * s, ox = M + (CW - iw) / 2, oy = y, X = a => ox + a * s, Y = a => oy + a * s;
    if (v.kind === 'foto') { try { const im = await (garis ? sketch(v) : photo(v)), c = shrink(im.c, 1300), e = await doc.embedJpg(new Uint8Array(await (await toBlob(c, 'image/jpeg', .8)).arrayBuffer())); pg.drawImage(e, { x: ox, y: H - oy - ih, width: iw, height: ih }); } catch (e) { rect(ox, oy, iw, ih, { color: hex('#eef1f8') }); text('Gambar tak dapat dimuat', ox + 12, oy + 20, 10); } }
    for (const q of v.shapes || []) { const g = GAYA[q.s]; pg.drawSvgPath(shapeD(q), { x: ox, y: H - oy, scale: s, borderColor: hex(g[1]), borderWidth: g[2], ...(q.t === 'l' || g[0] === 'none' ? {} : { color: hex(g[0]) }) }); if (q.l) { const [a, b] = labelAt(q); text(q.l, X(a) - F.widthOfTextAtSize(T(q.l), 8.5) / 2, Y(b) + 3, 8.5, F, SOFT); } }
    rect(ox, oy, iw, ih, { borderColor: LINE, borderWidth: .7 });
    const one = i => i.parts.length === 1, tags = layout(v, m => [(one(items(m.item)) ? 57 : 16) / s, 16 / s]);
    for (const m of v.marks) {
      const a = [X(m.x1), Y(m.y1), X(m.x2), Y(m.y2)], L = Math.hypot(a[2] - a[0], a[3] - a[1]) || 1, nx = -(a[3] - a[1]) / L * 4, ny = (a[2] - a[0]) / L * 4;
      for (const [t, c] of [[2.8, WHITE], [1.2, RED]]) { line(...a, t, c); line(a[0] - nx, a[1] - ny, a[0] + nx, a[1] + ny, t, c); line(a[2] - nx, a[3] - ny, a[2] + nx, a[3] + ny, t, c); }
      const g = tags[m.id], cx = X(g.x + g.w / 2), cy = Y(g.y + g.h / 2), t = clamp(((cx - a[0]) * (a[2] - a[0]) + (cy - a[1]) * (a[3] - a[1])) / L / L, 0, 1), px = a[0] + (a[2] - a[0]) * t, py = a[1] + (a[3] - a[1]) * t; if (Math.hypot(px - cx, py - cy) > 11) line(px, py, cx, cy, .7, RED, { dashArray: [2, 2] });
    }
    for (const m of v.marks) { const i = items(m.item), g = tags[m.id], x = X(g.x), yy = Y(g.y); if (one(i)) box(i, 0, x + 13, yy, 44, 16); bubble(i, x + 8, yy + 8, 8); }
    y = oy + ih + 8;
    for (const n of v.kind === 'panduan' ? ['Ukuran wajib yang belum ditanda pada gambar. Lukisan ini contoh umum, tak ikut bentuk tapak.'] : v.notes || []) for (const l of wrap('• ' + n, F, 8.5, CW, 2)) { text(l, M, y + 8, 8.5, F, SOFT); y += 11; }
    y += 4;
    const ids = [...new Set(v.marks.map(m => m.item))], fresh = ids.filter(id => !where[id]).map(items), old = ids.filter(id => where[id]).map(items);
    if (old.length) { for (const l of wrap('Sudah ada di muka lain: ' + old.map(i => `${i.n} (m/s ${where[i.id]})`).join(', '), F, 8.5, CW, 3)) { text(l, M, y + 8, 8.5); y += 11; } y += 4; }
    table(fresh, v.title);
  }
  const lo = loose(p).sort((a, b) => a.n - b.n); if (lo.length) { page('Ukuran tambahan'); table(lo, 'Ukuran tambahan'); }
  function table(list, title) {
    const cw = (CW - 14) / 2, meas = i => { const nm = wrap(i.name, B, 9, cw - 26, 2), wy = wrap(i.why, F, 7.2, cw - 26, 2); return { i, nm, wy, h: nm.length * 11 + (i.why ? wy.length * 9 : 0) + (i.parts.length > 1 ? 10 : 2) + 20 + 9 }; };
    list.sort((a, b) => a.n - b.n); const rows = list.map(meas), half = [];
    for (let k = 0; k < rows.length; k += 2) half.push(rows.slice(k, k + 2));
    for (const r of half) {
      const h = Math.max(...r.map(c => c.h)); if (y + h > H - 34) page(title + ' (sambungan)');
      r.forEach((c, k) => { const x = M + k * (cw + 14), i = c.i; let yy = y; where[i.id] = pages.length; line(x, yy, x + cw, yy, .5, LINE); bubble(i, x + 9, yy + 12, 8.5);
        for (const l of c.nm) { text(l, x + 24, yy + 12, 9, B); yy += 11; } if (i.why) for (const l of c.wy) { text(l, x + 24, yy + 11, 7.2, F, SOFT); yy += 9; }
        const n = i.parts.length, bw = n === 1 ? 110 : (cw - 24 - (n - 1) * 5) / n; yy += n > 1 ? 10 : 2;
        i.parts.forEach((q, j) => { const bx = x + 24 + j * (bw + 5); if (n > 1) text(wrap(q, F, 7.2, bw, 1)[0], bx, yy + 1, 7.2); box(i, j, bx, yy + 4, bw, 20); }); if (n === 1) text('mm', x + 24 + bw + 5, yy + 18, 8, F, SOFT); });
      y += h + 4;
    }
  }
  // Semakan akhir: satu tanda untuk setiap nombor sebelum meninggalkan tapak
  page('Semakan sebelum balik'); const all = p.items.filter(i => !i.na).sort((a, b) => a.n - b.n), col = (CW - 14) / 2; let k = 0, top = y + 4; y = top;
  for (const i of all) {
    if (y > H - 45) { if (k === 0) { k = 1; y = top; } else { page('Semakan sebelum balik (sambungan)'); k = 0; top = y + 4; y = top; } }
    const x = M + k * (col + 14), cb = form.createCheckBox('siap_' + i.n); cb.addToPage(pg, { x, y: H - y - 11, width: 10, height: 10, borderWidth: .8, borderColor: INK }); if (full(i)) cb.check(); text(`${i.n}`, x + 16, y + 9, 9, B); text(wrap(i.name, F, 9, col - 74, 1)[0], x + 36, y + 9, 9); text('m/s ' + (where[i.id] || '-'), x + col - 28, y + 9, 7.5, F, SOFT); y += 16;
  }
  page('Catatan dan ukuran tambahan');
  text('Sebelum balik: ambil gambar pita ukur pada setiap ukuran kritikal, gambar semua penjuru, dan catat jenama serta model peralatan.', M, y + 8, 8, F, SOFT); y += 20;
  const g = 14.17; for (let a = 0; a <= Math.floor(CW / g); a++) line(M + a * g, y, M + a * g, y + g * 50, .35, hex('#cfd6e6')); for (let b = 0; b <= 50; b++) line(M, y + b * g, M + Math.floor(CW / g) * g, y + b * g, .35, hex('#cfd6e6'));
  pages.forEach((q, n) => { pg = q; const s = `m/s ${n + 1} / ${pages.length}`; text(s, W - M - F.widthOfTextAtSize(s, 8), H - 14, 8, F, SOFT); });
  form.updateFieldAppearances(F); doc.setTitle(T(p.name)); return new Blob([await doc.save()], { type: 'application/pdf' });
}
