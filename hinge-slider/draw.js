// Semua lukisan: kabinet 3D ringkas, keratan hinge, pintu dengan gap dibesarkan, papan untuk menanda.
const P = { wood: '#e6c088', woodL: '#f5dcb2', woodD: '#b98a4e', in: '#d3a96c', deep: '#a87a43', teal: '#15707a', tealL: '#2f929c', tealD: '#0b4a52', st: '#c3ccd1', stL: '#eef2f4', stD: '#6d7a82', ink: '#1d1512', red: '#c4271f', or: '#ff6b2c' };
const rect = (x, y, w, h, f, more = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" ${more}/>`;
const path = (d, f, more = '') => `<path d="${d}" fill="${f}" ${more}/>`;
const text = (x, y, s, size = 16, f = P.ink, a = 'middle', more = '') => `<text x="${x}" y="${y}" font-size="${size}" fill="${f}" text-anchor="${a}" ${more}>${s}</text>`;
const svg = (vb, body, label, cls = '') => `<svg viewBox="${vb}" class="${cls}" role="img" aria-label="${label}">${body}</svg>`;

/* ---------- Kabinet 3D: x kanan, y bawah, z ke dalam (negatif = ke arah pemain) ---------- */
const HD = 440; let uid = 0;
function cam(ox, oy, cx, cy, s, d = 1500) {
  const p = (x, y, z) => { const k = s * d / (d + z); return [(ox + (x - cx) * k).toFixed(1), (oy + (y - cy) * k).toFixed(1)]; };
  const poly = (pts, f, more = '') => `<path d="M${pts.map(q => p(...q)).join('L')}Z" fill="${f}" ${more}/>`;
  return { p, poly, line: (pts, c, w, more = '') => `<path d="M${pts.map(q => p(...q)).join('L')}" fill="none" stroke="${c}" stroke-width="${w * s}" stroke-linejoin="round" stroke-linecap="round" ${more}/>` };
}
// kiri = kamera di sebelah kiri kabinet: nampak dinding luar, bukan dinding dalam kiri
function shell(c, x, W, H, kiri) {
  const q = c.poly, D = HD, i = x + 18, r = x + W - 18, b = H - 18;
  const k = 's' + (++uid);
  return `<clipPath id="${k}">${q([[i, 18, 0], [r, 18, 0], [r, b, 0], [i, b, 0]], '#000')}</clipPath><g clip-path="url(#${k})">` + q([[i, 18, D], [r, 18, D], [r, b, D], [i, b, D]], P.in) + (kiri ? '' : q([[i, 18, 0], [i, 18, D], [i, b, D], [i, b, 0]], P.deep)) + q([[r, 18, 0], [r, 18, D], [r, b, D], [r, b, 0]], '#c2945a')
    + q([[i, b, 0], [i, b, D], [r, b, D], [r, b, 0]], P.woodL)
    + `</g><path fill-rule="evenodd" fill="${P.wood}" d="M${[[x, 0, 0], [x + W, 0, 0], [x + W, H, 0], [x, H, 0]].map(a => c.p(...a)).join('L')}ZM${[[i, 18, 0], [r, 18, 0], [r, b, 0], [i, b, 0]].map(a => c.p(...a)).join('L')}Z"/>`
    + q([[x, 0, 0], [x + W, 0, 0], [x + W, 0, D], [x, 0, D]], P.woodL) + (kiri ? q([[x, 0, 0], [x, 0, D], [x, H, D], [x, H, 0]], P.woodD) : '');
}
function unitDoor(c, x, W, H, o) {
  const D = HD, q = c.poly, ys = [95, H - 95], a = o.a * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
  const dx = o.off ? -40 : 0, dz = o.off ? -150 : -3, at = (u, y, t = 0) => [x + dx + u * ca - t * sa, y, dz - u * sa - t * ca];
  let s = shell(c, x, W, H), i = x + 18;
  s += q([[i, H * .52, 30], [x + W - 18, H * .52, 30], [x + W - 18, H * .52, D], [i, H * .52, D]], P.woodL) + q([[i, H * .52, 30], [x + W - 18, H * .52, 30], [x + W - 18, H * .52 + 18, 30], [i, H * .52 + 18, 30]], P.wood);
  if (o.plate) for (const y of ys) s += q([[i, y - 24, 22], [i, y - 24, 54], [i, y + 24, 54], [i, y + 24, 22]], P.stL) + q([[i, y - 9, 20], [i, y - 9, 90], [i, y + 9, 90], [i, y + 9, 20]], P.st);
  const T = 18, w = W - 4;
  if (o.a < 60) { // muka luar pintu menghadap pemain
    s += q([at(0, 2, T), at(w, 2, T), at(w, H - 2, T), at(0, H - 2, T)], P.teal) + q([at(w, 2), at(w, 2, T), at(w, H - 2, T), at(w, H - 2)], P.tealD)
      + c.line([at(16, H - 18, T), at(16, 18, T), at(w - 16, 18, T)], P.tealL, 3) + c.line([at(w - 45, H * .12, T + 6), at(w - 45, H * .12 + 130, T + 6)], P.stL, 11);
    return s;
  }
  s += q([at(0, 2, T), at(w, 2, T), at(w, 2), at(0, 2)], P.tealL) + q([at(0, 2), at(w, 2), at(w, H - 2), at(0, H - 2)], '#f7ead9') + q([at(0, 2), at(w * .5, 2), at(w * .5, H - 2), at(0, H - 2)], '#e8d3ba', 'opacity=".6"') + q([at(w, 2), at(w, 2, T), at(w, H - 2, T), at(w, H - 2)], P.teal);
  for (const [k, y] of ys.entries()) {
    const ring = r => Array.from({ length: 24 }, (_, j) => at(24 + r * Math.cos(j * Math.PI / 12), y + r * Math.sin(j * Math.PI / 12)));
    if (o.cup) s += q(ring(19), o.arm ? P.st : '#7b5529', `stroke="${P.stD}" stroke-width="1"`);
    if (o.arm) {
      s += q([at(34, y - 27), at(46, y - 27), at(46, y + 27), at(34, y + 27)], P.stL, `stroke="${P.stD}" stroke-width="1"`);
      if (o.scr) for (const v of [-20, 20]) { const [X, Y] = c.p(...at(40, y + v)); s += `<circle cx="${X}" cy="${Y}" r="2.6" fill="${P.ink}"/>`; }
      const ends = o.off ? [at(24, y), [at(24, y)[0] + 30, y, at(24, y)[2] + 10], [at(24, y)[0] + 42, y, at(24, y)[2] + 75]] : [at(24, y), [i + 16, y, -8], [i + 7, y, 20], [i + 5, y, 88]];
      s += c.line(ends, P.stD, 19) + c.line(ends, k && !o.off && !o.clip ? P.st : P.stL, 13);
    }
  }
  return s;
}
function unitLaci(c, x, W, H, o) {
  const D = 420, q = c.poly, i = x + 18, r = x + W - 18, n = 3, fh = H / n, id = 'k' + (++uid);
  let s = shell(c, x, W, H, 1) + `<clipPath id="${id}">${q([[i, 18, 0], [r, 18, 0], [r, H, 0], [i, H, 0]], '#000')}</clipPath><g clip-path="url(#${id})">`;
  const y0 = 52, y1 = fh - 22, ry = o.u ? y1 + 5 : (y0 + y1) / 2 + 8, L = i + 13, R = r - 13, e = o.e, T = 14;
  if (o.line) { const X = r; s += c.line([[X, ry, 0], [X, ry, HD]], P.ink, 2, 'stroke-dasharray="6 5"'); }
  if (o.rc) { const X = r; s += q([[X, ry - 14, 3], [X, ry - 14, D], [X, ry + 14, D], [X, ry + 14, 3]], P.st) + c.line([[X, ry, 8], [X, ry, D]], P.stD, 4); }
  s += '</g>';
  const seg = (z0, z1) => { // sebahagian kotak drawer, dari z0 (depan) ke z1 (belakang)
    let t = q([[L, y1, z0], [L, y1, z1], [R, y1, z1], [R, y1, z0]], '#f7e3c0') + (z1 >= D - e - 1 ? q([[L, y0, z1], [R, y0, z1], [R, y1, z1], [L, y1, z1]], P.wood) : '') + q([[R - T, y0, z0], [R - T, y0, z1], [R - T, y1, z1], [R - T, y1, z0]], P.woodL) + q([[R - T, y0, z0], [R, y0, z0], [R, y0, z1], [R - T, y0, z1]], '#fff1d6');
    t += q([[L, y0, z0], [L, y0, z1], [L, y1, z1], [L, y1, z0]], P.in) + q([[L, y0, z0], [L + T, y0, z0], [L + T, y0, z1], [L, y0, z1]], '#fff1d6');
    if (o.rd) t += q([[L - 4, ry - 12, z0], [L - 4, ry - 12, z1], [L - 4, ry + 12, z1], [L - 4, ry + 12, z0]], P.stL) + c.line([[L - 5, ry, z0], [L - 5, ry, z1]], P.stD, 4);
    if (o.u && o.rc) t += q([[L, ry - 5, z0], [L, ry - 5, z1], [L, ry + 9, z1], [L, ry + 9, z0]], P.st);
    return t;
  };
  if (o.box && D - e > 0) s += `<g clip-path="url(#${id})">${seg(Math.max(0, -e), D - e)}</g>`;
  const face = (y, z) => q([[x + 2, y + 2, z], [x + W - 2, y + 2, z], [x + W - 2, y + fh - 2, z], [x + 2, y + fh - 2, z]], P.teal) + q([[x + 2, y + 2, z], [x + W - 2, y + 2, z], [x + W - 2, y + 2, z + 18], [x + 2, y + 2, z + 18]], P.tealL) + c.line([[x + 14, y + fh - 14, z], [x + 14, y + 14, z], [x + W - 14, y + 14, z]], P.tealL, 3) + c.line([[x + W / 2 - 65, y + 42, z - 6], [x + W / 2 + 65, y + 42, z - 6]], P.stL, 11);
  s += face(fh, -19) + face(2 * fh, -19);
  if (o.box) {
    if (e > 0) s += seg(-e, Math.min(0, D - e));
    s += o.front ? q([[x + 2, 2, -e - 19], [x + 2, 2, -e], [x + 2, fh - 2, -e], [x + 2, fh - 2, -e - 19]], P.tealD) + face(0, -e - 19) : q([[L, y0, -e], [R, y0, -e], [R, y1, -e], [L, y1, -e]], P.wood);
  }
  return s;
}
const figUnit = (u, o) => u === 'pintu'
  ? svg('0 0 640 560', rect(0, 0, 640, 560, '#f4e4d6') + rect(0, 400, 640, 160, '#e0c4ad') + unitDoor(cam(500, 60, 640, -160, .53), 60, 520, 640, { a: 90, ...o }), 'Kabinet dengan pintu, dilukis ikut langkah')
  : svg('0 0 640 560', rect(0, 0, 640, 560, '#f4e4d6') + rect(0, 400, 640, 160, '#e0c4ad') + unitLaci(cam(20, -40, -330, -480, .5), 60, 520, 600, { e: 0, ...o }), 'Kabinet dengan drawer, dilukis ikut langkah');
function drawHero(a, e) {
  const c = cam(560, 30, 40, -160, .5), k = cam(440, -75, -330, -480, .47);
  return rect(-2000, 330, 5000, 400, '#d94f1b') + path('M150 400L60 470H1000L960 380Z', '#a83a12') + '<g class="tap" data-t="a">' + unitDoor(c, -560, 540, 600, { a, cup: 1, arm: 1, scr: 1, plate: 1, clip: 1 }) + '</g><g class="tap" data-t="e">' + unitLaci(k, 60, 540, 600, { e, box: 1, rc: 1, rd: 1, front: 1 }) + '</g>';
}

/* ---------- Keratan hinge dari atas ---------- */
function figHinge(k, show) {
  const px = 270, w = 72, dy = 300; // dinding 18 mm = 72
  const door = (x, W) => rect(x, dy, W, 72, P.teal) + path(`M${x} ${dy + 72}h${W}`, 'none', `stroke="${P.tealD}" stroke-width="6"`);
  let s = rect(0, 0, 640, 430, '#f4e4d6') + rect(px, 20, w, k === 'dalam' ? dy + 52 : dy - 26, P.wood) + path(`M${px + w} 20v${k === 'dalam' ? dy + 52 : dy - 26}`, 'none', `stroke="${P.woodD}" stroke-width="5"`);
  const D = { penuh: px + 8, separuh: px + 40, dalam: px + w + 8 }[k];
  s += door(D, 640 - D); if (k === 'separuh') s += door(0, px + 32);
  s += text(px - 14, 60, 'Dinding kabinet', 20, P.ink, 'end') + text(620, dy + 45, 'Pintu', 20, '#fff', 'end') + text(620, 60, 'Dalam kabinet', 20, '#7a5b45', 'end');
  if (show) {
    const X = px + w, cx = D + 20, y0 = k === 'dalam' ? dy - 90 : dy - 70, bend = { penuh: [cx + 60, X + 26], separuh: [cx + 60, X + 26], dalam: [cx + 70, X + 26] }[k];
    s += rect(X, y0 - 120, 16, 100, P.stD) + rect(cx, dy, 140, 50, P.st, 'rx="6"') + rect(cx - 6, dy - 6, 152, 9, P.stL)
      + ['#6d7a82', '#dfe6ea'].map((c, i) => `<path d="M${bend[0]} ${dy + 16}V${dy - 26}${k === 'penuh' ? '' : `Q${bend[0]} ${dy - 44} ${(bend[0] + bend[1]) / 2} ${dy - 50}T`}${k === 'penuh' ? `Q${bend[0]} ${dy - 60} ${bend[1]} ${dy - 80}` : `${bend[1]} ${y0 - 14}`}V${y0 - 130}" fill="none" stroke="${c}" stroke-width="${i ? 18 : 25}" stroke-linecap="round"/>`).join('')
      + `<circle cx="${bend[1]}" cy="${y0 - 40}" r="6" fill="${P.ink}"/><circle cx="${bend[1]}" cy="${y0 - 105}" r="6" fill="${P.ink}"/>` + text(cx + 160, dy - 16, 'Cup', 18, P.ink, 'start') + text(bend[1] + 24, y0 - 98, 'Lengan dan plate', 18, P.ink, 'start');
  }
  return svg('0 0 640 430', s, 'Pandangan atas pintu dan dinding kabinet');
}

/* ---------- Kotak drawer dari depan ---------- */
function figLaci(W, k) {
  const g = k === 'bola' ? 34 : 14, t = 30; let s = rect(0, 0, 640, 400, '#f4e4d6');
  s += rect(70, 70, 500, 270, P.deep) + rect(70, 70, t, 270, P.wood) + rect(540, 70, t, 270, P.wood) + rect(70, 340, 500, t, P.wood);
  const x = 100 + g, w = 440 - 2 * g;
  s += rect(x, 130, w, 150, P.in) + rect(x, 130, 24, 160, P.woodL) + rect(x + w - 24, 130, 24, 160, P.woodL) + rect(x + 24, 262, w - 48, 14, P.woodL);
  for (const [a, b] of [[100, x], [x + w, 540]]) s += k === 'bola' ? rect(a + 2, 185, b - a - 4, 50, P.st) + rect(a + 9, 194, b - a - 18, 32, P.stD) : '';
  if (k !== 'bola') s += rect(100, 282, 62, 24, P.st) + rect(478, 282, 62, 24, P.st) + rect(110, 290, 44, 8, P.stD) + rect(486, 290, 44, 8, P.stD);
  s += `<g stroke="${P.ink}" stroke-width="3"><path d="M70 44H570M70 34v20M570 34v20"/></g>` + rect(250, 26, 140, 34, '#f4e4d6') + text(320, 52, W + ' mm', 26);
  s += k === 'bola' ? text(320, 215, 'Lebar luar kotak?', 22) + `<path d="M${x} 230H${x + w}" stroke="${P.ink}" stroke-width="3" stroke-dasharray="8 6"/>` : text(320, 205, 'Lebar dalam kotak?', 22) + `<path d="M${x + 24} 220H${x + w - 24}" stroke="${P.ink}" stroke-width="3" stroke-dasharray="8 6"/>`;
  return svg('0 0 640 400', s + text(85, 392, '18', 18) + text(555, 392, '18', 18), 'Drawer dalam kabinet, pandangan depan');
}

/* ---------- Pintu dari depan, gap dibesarkan. +t/+b = menjauhi hinge, +h = turun, +dt/+db = terkeluar ---------- */
const GE = 8;
function figDoors(ds, num) {
  const n = ds.length, W = n === 1 ? 250 : 215, H = 330, y = 70, g = 2 * GE, x0 = n === 1 ? 150 : 90; let s = rect(0, 0, 640, 520, '#f4e4d6');
  s += rect(x0 - 40, y - 50, n * W + g * (n + 1) + 80, H + g * 2 + 100, P.deep);
  const jir = (x, y, w, h) => rect(x, y, w, h, P.tealD);
  s += jir(x0 - 40, y, 40, H + g * 2) + jir(x0 + n * W + g * (n + 1), y, 40, H + g * 2) + rect(x0 - 40, y - 50, n * W + g * (n + 1) + 80, 50, P.wood);
  const lab = (x, yy, v) => num ? `<g>${rect(x - 23, yy - 14, 46, 26, Math.abs(v - 2) < .1 ? '#0d626b' : P.red, 'rx="5"')}${text(x, yy + 5, v.toFixed(1), 17, '#fff')}</g>` : '';
  let L = '', side = '';
  ds.forEach((d, i) => {
    const m = i ? -1 : 1, hx = i ? x0 + 2 * W + 2 * g : x0 + g, top = y + g + d.h * GE, drop = (d.t - d.b) * GE * W / H, a = [hx + m * d.t * GE, top], b = [hx + m * d.t * GE + m * W, top + drop], c = [hx + m * d.b * GE + m * W, top + drop + H], e = [hx + m * d.b * GE, top + H];
    s += path(`M${a}L${b}L${c}L${e}Z`, P.teal) + path(`M${a[0] + m * 14} ${a[1] + 14}L${b[0] - m * 14} ${b[1] + 14}`, 'none', `stroke="${P.tealL}" stroke-width="4"`) + path(`M${b[0] - m * 34} ${b[1] + 40}v70`, 'none', `stroke="${P.stL}" stroke-width="11" stroke-linecap="round"`);
    for (const [q, w] of [[a[0], a[1] + 52], [e[0], e[1] - 52]]) s += `<circle cx="${q + m * 22}" cy="${w}" r="13" fill="none" stroke="${P.stL}" stroke-width="2" stroke-dasharray="4 4"/>`;
    if (n === 1) L += lab(b[0] + 8, b[1] + 60, 2 - d.t) + lab(c[0] + 8, c[1] - 60, 2 - d.b) + lab(hx + W / 2, y + 10, 2 + d.h);
    else L += lab(hx + m * 4, a[1] + 95, 2 + d.t) + lab(hx + m * 4, e[1] - 95, 2 + d.b) + lab(hx + m * W / 2, y + 10, 2 + d.h);
    const sx = n === 1 ? 530 : i ? 585 : 20, sy = y + g, dd = v => (v + 1.5) * 7; // pandangan sisi
    side += rect(sx - 6, sy - 40, 60, H + 80, '#fff6ec') + rect(sx, sy, 14, H, P.wood) + path(`M${sx + 14 + dd(d.dt)} ${sy}h12L${sx + 26 + dd(d.db)} ${sy + H}h-12Z`, P.teal) + `<path d="M${sx + 24.500} ${sy - 12}V${sy + H + 12}" stroke="${P.red}" stroke-width="2" stroke-dasharray="6 5"/>` + text(sx + 24, sy - 20, 'Sisi', 16);
  });
  return svg('0 0 660 520', s + L + side + text(330, 510, 'Gap dibesarkan. Garis merah ialah kedudukan pintu yang betul.', 17), 'Pintu kabinet dari depan dengan gap');
}
/* Front drawer: t = tinggi kiri, b = tinggi kanan, h = ke tepi */
function figFront(d, num) {
  const x = 110, y = 90, W = 420, H = 150, g = 2 * GE; let s = rect(0, 0, 640, 520, '#f4e4d6') + rect(60, 40, 520, 420, P.deep) + rect(60, 40, 520, 50, P.wood) + rect(60, y, 34, 370, P.tealD) + rect(546, y, 34, 370, P.tealD);
  const X = x + d.h * GE, L = y + g + d.t * GE, R = y + g + d.b * GE;
  s += path(`M${X} ${L}L${X + W} ${R}V${R + H}L${X} ${L + H}Z`, P.teal) + path(`M${X + 14} ${L + 14}L${X + W - 14} ${R + 14}`, 'none', `stroke="${P.tealL}" stroke-width="4"`) + path(`M${X + 150} ${L + 45 + (R - L) * .36}L${X + 270} ${L + 45 + (R - L) * .64}`, 'none', `stroke="${P.stL}" stroke-width="12" stroke-linecap="round"`);
  s += rect(x, y + H + 2 * g, W, 180, P.tealD) + path(`M260 ${y + H + 2 * g + 45}h120`, 'none', `stroke="${P.stL}" stroke-width="12" stroke-linecap="round"`);
  const lab = (a, b, v) => num ? rect(a - 23, b - 14, 46, 26, Math.abs(v - 2) < .1 ? '#0d626b' : P.red, 'rx="5"') + text(a, b + 5, v.toFixed(1), 17, '#fff') : '';
  return svg('0 0 640 520', s + lab(170, y + 6, 2 + d.t) + lab(470, y + 6, 2 + d.b) + lab(102, y + 100, 2 + d.h) + lab(538, y + 100, 2 - d.h) + text(320, 500, 'Gap dibesarkan. Semua gap sepatutnya 2 mm.', 17), 'Front drawer dengan gap');
}

/* ---------- Papan untuk menanda, 1 unit = 1 mm ---------- */
const BX = 26, BY = 22, VW = 176, VH = 138;
function figLetak(t, x, y) {
  const back = t.obj === 'belakang', base = t.up ? VH - 22 : BY, Y = t.up ? base - y : base + y, door = t.obj === 'cup';
  let s = rect(0, 0, VW, VH, '#7a4a33');
  const face = door ? '#f7ead9' : P.wood;
  s += back ? rect(0, 0, VW - BX, base, face) : rect(BX, t.up ? 0 : BY, VW, t.up ? base : VH, face);
  if (!door) for (let i = 0; i < 5; i++) s += path(back ? `M0 ${14 + i * 21}q70 -7 ${VW - BX} 2` : `M${BX} ${(t.up ? 4 : BY + 6) + i * 21}q70 8 ${VW} -2`, 'none', `stroke="${P.woodD}" stroke-width=".5" opacity=".6"`);
  if (t.up) s += rect(0, base, VW, 9, P.woodL);
  // pembaris
  const tick = (i, long, a, b) => `<path d="M${a}${b}" stroke="${P.ink}" stroke-width="${i % 10 ? .25 : .5}"/>`;
  const ex = back ? VW - BX : BX;
  if (!back) { const ry = t.up ? base + 9 : 5; s += rect(BX, ry, VW, 13, '#ffd84a'); for (let i = 0; i <= 148; i++) { const h = i % 10 ? i % 5 ? 3 : 4.5 : 6; s += tick(i, 0, `${BX + i} ${t.up ? ry : ry + 13}`, `v${t.up ? h : -h}`); if (i && !(i % 10)) s += text(BX + i, t.up ? ry + 11 : ry + 6, i, 4.8); } }
  const rx = back ? ex + 4 : 6; s += rect(rx, t.up ? 0 : BY, 16, t.up ? base : VH, '#ffd84a');
  for (let i = 0; i <= 116; i++) { const h = i % 10 ? i % 5 ? 3 : 4.5 : 6, yy = t.up ? base - i : base + i; s += tick(i, 0, back ? `${rx} ${yy}` : `${rx + 16} ${yy}`, `h${back ? h : -h}`); if (i && !(i % 10)) s += text(back ? rx + 11 : rx + 5, yy + 1.7, i, 4.8); }
  const X = BX + x, hair = (hx) => `<path d="M${back ? 0 : 22} ${Y}H${back ? rx + 6 : VW}${back ? '' : `M${hx} ${t.up ? 0 : 12}V${t.up ? base + 15 : VH}`}" stroke="${P.red}" stroke-width=".45" stroke-dasharray="2 1.3"/>`;
  if (door) { const c = X + 17.5; s += `<circle cx="${c}" cy="${Y}" r="17.5" fill="#c99a5c" stroke="${P.ink}" stroke-width=".6"/><circle cx="${c}" cy="${Y}" r="13" fill="none" stroke="#a87a43" stroke-width=".5"/><circle cx="${c + 9.500}" cy="${Y - 22.500}" r="1.800" fill="#7b5529"/><circle cx="${c + 9.500}" cy="${Y + 22.500}" r="1.800" fill="#7b5529"/><path d="M${c - 3} ${Y}h6M${c} ${Y - 3}v6" stroke="${P.ink}" stroke-width=".6"/>` + hair(X); }
  else if (t.obj === 'plate') s += rect(X - 7, Y - 23, 14, 46, P.stL, `rx="3" stroke="${P.stD}" stroke-width=".6"`) + rect(X - 14, Y - 8, 52, 16, P.st, `rx="2" stroke="${P.stD}" stroke-width=".6"`) + [-16, 16].map(v => `<circle cx="${X}" cy="${Y + v}" r="3" fill="${P.stD}"/><path d="M${X - 1.800} ${Y + v}h3.600M${X} ${Y + v - 1.800}v3.600" stroke="#fff" stroke-width=".7"/>`).join('') + hair(X);
  else { const a = back ? -5 : X, w = back ? VW - BX - 18 : VW; s += rect(a, Y - 22.5, w, 45, P.st, `rx="1.500" stroke="${P.stD}" stroke-width=".6"`) + rect(a, Y - 17, w, 34, P.stL) + rect(a, Y - 9, w, 18, P.stD, 'opacity=".35"') + [24, 60, 100].map((v, i) => rect((back ? 8 : X) + v - (i % 2 ? 6 : 3), Y - 3, i % 2 ? 12 : 6, 6, P.ink, 'rx="3"')).join('') + hair(X); }
  s += text(back ? 6 : VW - 4, t.up ? 9 : VH - 5, { cup: 'Belakang pintu', plate: 'Dinding dalam kabinet', depan: 'Depan kabinet di kiri', belakang: 'Belakang kabinet di kanan' }[t.obj], 6, '#6a4327', back ? 'start' : 'end');
  return svg(`0 0 ${VW} ${VH}`, s, 'Papan dengan pembaris untuk menanda', 'drag');
}
const figTebuk = d => { // keratan papan 18 mm
  const s = 15, y = 210, h = 18 * s, D = d * s; return svg('0 0 640 560', rect(0, 0, 640, 560, '#f4e4d6') + rect(40, y, 560, h, P.wood) + rect(40, y, 560, 12, '#fbf3e8') + rect(40, y + h - 12, 560, 12, P.teal)
    + rect(190, y, 260, Math.min(D, h + 30), '#7a4a33') + rect(190, y + D - 50, 260, 50, P.st) + rect(190, y + D - 10, 260, 10, P.stD) + path(`M312 ${y + D}h16l-8 9z`, P.stD) + rect(300, -60, 40, y + D + 12, P.stD) + rect(308, -60, 9, y + D + 12, P.stL)
    + `<path d="M150 ${y + 13 * s}H490" stroke="${P.red}" stroke-width="3" stroke-dasharray="9 7"/>` + text(500, y + 13 * s + 7, '13 mm', 22, P.red, 'start') + text(60, y + 40, 'Papan 18 mm', 20, P.ink, 'start') + text(60, y + h + 34, 'Muka depan pintu', 20, P.ink, 'start')
    + (d > 15.5 ? path(`M200 ${y + h}l30 24 25-14 40 30 30-26 45 20 60-34z`, P.woodD) : ''), 'Keratan papan semasa menebuk');
};
