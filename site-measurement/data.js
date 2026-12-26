// Kandungan: sistem LUKIS, kerja tapak, latihan formula, kad tapak. Semua ukuran dalam mm.
const RI = (a, b) => Math.round(a + Math.random() * (b - a)), pick = a => a[Math.floor(Math.random() * a.length)];
const LUKIS = {
  L: ['Lakar', 'Lukis pelan, namakan dinding A, B, C ikut arah jam. Foto setiap dinding penuh.'],
  U: ['Ukur ruang', 'Lebar pada 3 aras, tinggi pada 3 titik, aras lantai dengan laser. Guna yang terkecil.'],
  K: ['Kedudukan', 'Setiap tingkap, pintu, soket dan paip ada X dari penjuru dan Y dari lantai.'],
  I: ['Intai', 'Cari yang tersorok: penjuru lari, beam, skirting, arah buka, barang di belakang kotak.'],
  S: ['Semak dan sahkan', 'Pecahan mesti sama dengan jumlah. Tanya pelanggan sebelum keluar rumah.']
};

/* Objek: k jenis, n nama, x y w h (kiri, bawah; titik guna pusat). acts: {kunci:[butang, hasil, sebab wajib | 0]}.
   Setiap tepi objek yang tak melekat pada penjuru/lantai/siling mesti diukur. only hadkan paksi. */
const j = n => RI(-n, n);
const elev = (id, w, h, objs, o = {}) => {
  w += j(50); h += j(30);
  const a = [0, RI(4, 9), RI(11, 19)], c = [0, RI(5, 9), RI(12, 20)], f = [0, RI(3, 7), RI(8, 15)], mix = v => Math.random() < .5 ? v : Math.random() < .5 ? [...v].reverse() : [v[1], v[0], v[2]];
  return { id, n: 'Dinding ' + id, type: 'elev', w, h, dw: mix(a), dc: mix(c), df: mix(f), objs: objs(w, h), wall: {}, floor: {}, ceil: {}, ...o };
};
const plan = (w, h, objs) => ({ id: 'P', n: 'Pelan', type: 'plan', w, h, dw: [0, 0, 0], dc: [0, 0, 0], df: [0, 0, 0], objs, wall: {}, floor: {}, ceil: {} });
const box = (k, id, n, x, y, w, h, o = {}) => ({ k, id, n, x, y, w, h, ...o });
const pt = (k, id, n, x, y, o = {}) => ({ k, id, n, x: x + j(25), y: y + j(15), w: 0, h: 0, pt: 1, ...o });
const corner = (id, n, x) => { const e = pick([-14, -9, 8, 12, 16]), d = Math.round(Math.sqrt(2250000 + 2400 * e));
  return box('corner', id, n, x, 0, 0, 0, { acts: { sq: ['Uji 3-4-5: tanda 900 dan 1200', `Pepenjuru ${d} mm, sepatutnya 1500. Penjuru ${d > 1500 ? 'terbuka' : 'tertutup'}.`, 'Penjuru tak 90° buat countertop dan kabinet ada celah. Saya perlu tahu berapa lari.'] } }); };
const swing = (r) => ({ arah: ['Tengok arah buka', r, 'Daun pintu atau tingkap boleh langgar kabinet, paip sinki atau laci.'] });
const cover = (x, w, h, hides) => box('cover', 'kotak', 'Kotak barang', x, 0, w, h, { hides, acts: { alih: ['Minta izin, alihkan kotak', 'Ada benda di belakangnya!', 0] } });
const skirt = (w) => box('skirt', 'skirt', 'Skirting', 0, 0, w, RI(90, 105), { acts: { tebal: ['Ukur tebal skirting', `${RI(10, 15)} mm keluar dari dinding.`, 'Kabinet tak boleh rapat ke dinding kalau skirting menonjol. Saya perlu tebalnya.'] } });

const JOBS = [
{ t: 'Dapur lurus', s: 'Satu dinding, satu tingkap. Senarai semak penuh dibuka.', help: 2,
  brief: 'Pelanggan dah setuju dengan anggaran untuk kabinet dapur satu dinding. Designer tunggu ukuran awak.',
  make: () => { const A = elev('A', 3000, 2650, () => [
      box('window', 'tkp', 'Tingkap', 1050 + j(30), 1120 + j(20), 900, 1000, { acts: swing('Buka ke dalam. Paip tinggi akan langgar.') }),
      pt('socket', 's1', 'Soket kaunter', 480, 1180), pt('socket', 's2', 'Soket hood', 2450, 2050),
      pt('water', 'air', 'Paip air', 1340, 560), pt('waste', 'buang', 'Paip buangan', 1640, 330)]);
    return [A, plan(A.w, 2200, [corner('c1', 'Penjuru kiri', 0), corner('c2', 'Penjuru kanan', A.w)])]; },
  ask: [['Peti ais model apa, berapa lebar, tinggi dan dalam?', 'Lebar 700, tinggi 1780, dalam 720 mm.', 'Saya tak tahu saiz peti ais. Ruangnya boleh jadi terlalu sempit.'], ['Dapur gas atau induksi? Ada model hob, hood dan sinki?', 'Hob gas dua tungku. Model akan dihantar melalui WhatsApp.', 'Saya perlu jenis hob, hood dan sinki untuk potong lubang countertop.'], ['Siapa nama kucing awak?', 'Comel.', 0]],
  fin: ['w', 'h', 'sill'] },
{ t: 'Almari dalam alcove', s: 'Bukaan sempit, beam, skirting. Tengok juga pelan.', help: 1,
  brief: 'Pasangan muda nak almari penuh antara dua dinding, sampai ke siling. Bilik masih berbarang.',
  make: () => { const A = elev('A', 1950, 2750, (w, h) => [
      box('beam', 'beam', 'Beam', 0, h - 290, w, 290, { acts: { dalam: ['Ukur beam menonjol', `${RI(140, 165)} mm dari dinding belakang.`, 'Beam makan ruang atas almari. Saya perlu tahu berapa jauh menonjol.'] } }), skirt(w),
      cover(120, 560, 620, 'soket'), pt('socket', 'soket', 'Soket tersorok', 420, 330, { hidden: 1 }), pt('switch', 'suis', 'Suis lampu', 1620, 1300)]);
    return [A, plan(A.w, 2600, [corner('c1', 'Penjuru kiri', 0), corner('c2', 'Penjuru kanan', A.w), box('nib', 'n1', 'Dinding sisi kiri', 0, 0, 0, 640 + j(10), { only: 'y' }), box('nib', 'n2', 'Dinding sisi kanan', A.w, 0, 0, 615 + j(10), { only: 'y' }),
      box('pdoor', 'pintu', 'Pintu bilik', 1050, 1800, 850, 60, { only: '-', acts: swing('Buka ke arah almari, daun 850 mm.') })])]; },
  ask: [['Pintu almari ayun atau gelongsor?', 'Gelongsor, sebab katil dekat.', 'Pintu gelongsor makan kedalaman. Saya tak boleh mula tanpa jenis pintu.'], ['Katil dan perabot lain duduk di mana?', 'Katil queen, 700 mm dari almari.', 'Laci dan pintu perlu ruang buka. Saya tak tahu jarak ke katil.'], ['Berapa harga rumah ini?', 'Soalan lain, boleh?', 0]],
  fin: ['w', 'h', 'depth'] },
{ t: 'Dapur bentuk L', s: 'Dua dinding, tiang di penjuru, kotak DB.', help: 0,
  brief: 'Rumah teres lama. Kabinet lama dah dibuka. Mulai kerja ini, tiada baki kiraan ditunjukkan.',
  make: () => { const cw = RI(270, 310), cd = RI(230, 260);
    const A = elev('A', 3400, 2700, (w, h) => [box('column', 'tiang', 'Tiang', w - cw, 0, cw, h), box('window', 'tkp', 'Tingkap', 1200 + j(30), 1080 + j(15), 1100, 1050, { acts: swing('Buka ke luar, ada gril di dalam.') }),
      pt('water', 'air', 'Paip air', 1520, 540), cover(1720, 520, 560, 'buang'), pt('waste', 'buang', 'Paip buangan tersorok', 1980, 290, { hidden: 1 }), pt('socket', 's1', 'Soket kaunter', 650, 1200)], { wall: { jubin: ['Ukur tebal dan tinggi jubin dinding', 'Jubin 10 mm, naik sampai 1500 mm. Atasnya plaster.', 'Kabinet bawah duduk atas jubin, kabinet atas pada plaster. Saya perlu beza tebalnya.'] } });
    const B = elev('B', 3000, 2700, (w, h) => [box('column', 'tiang', 'Tiang', 0, 0, cd, h), pt('socket', 's2', 'Soket ketuhar', 800, 420), pt('gas', 'gas', 'Titik gas', 1250, 600),
      box('db', 'db', 'Kotak DB', 1420 + j(15), 1700 + j(15), 360, 280, { acts: { buka: ['Semak ruang buka penutup', 'Penutup buka ke kiri. Mesti boleh dicapai.', 'Kotak DB tak boleh ditutup mati. Saya perlu tahu arah penutupnya.'] } }),
      box('door', 'pintu', 'Pintu belakang', 2060 + j(15), 0, 860, 2120, { acts: swing('Buka ke dalam, ke arah kabinet.') })]);
    return [A, B, plan(A.w, 3000, [corner('c1', 'Penjuru kiri A', 0), corner('c2', 'Penjuru A dan B', A.w)])]; },
  ask: [['Peti ais, ketuhar dan hob model apa?', 'Peti ais dua pintu 910 mm. Ketuhar tanam 600 mm.', 'Peti ais dua pintu dan ketuhar tanam tentukan susun atur. Saya perlu saiznya.'], ['Titik elektrik atau paip ada nak dialih?', 'Ya, soket ketuhar akan dinaikkan minggu depan.', 'Kalau titik berubah lepas ukur, kabinet yang siap tak kena. Saya perlu lokasi baharu.'], ['Jiran awak baik?', 'Baik juga.', 0]],
  fin: ['w', 'h', 'col'] },
{ t: 'Kabinet TV ruang tamu', s: 'Dinding berongga, aircond, kotak siling.', help: 0,
  brief: 'Kabinet TV gantung penuh satu dinding. Nampak kosong dan mudah. Betul ke?',
  make: () => { const A = elev('A', 4000, 2850, (w, h) => [box('beam', 'cove', 'Kotak siling', 0, h - 210, w, 210, { acts: { dalam: ['Ukur kotak siling menonjol', '300 mm dari dinding, ada lampu di dalam.', 'Kabinet tinggi akan langgar kotak siling. Saya perlu berapa jauh menonjol.'] } }), skirt(w),
      box('ac', 'ac', 'Aircond', 2850 + j(20), 2200 + j(10), 850, 290, { acts: { servis: ['Tengok ruang servis dan paip', 'Paip keluar di kanan. Penutup depan buka ke atas.', 'Aircond perlu ruang angin dan servis. Saya perlu tahu laluan paipnya.'] } }),
      pt('tv', 'tv', 'Titik TV dan data', 1750, 1150), pt('socket', 's1', 'Soket TV', 2100, 1150), cover(350, 600, 520, 's2'), pt('socket', 's2', 'Soket tersorok', 650, 330, { hidden: 1 })], { wall: { ketuk: ['Ketuk dinding, kenal pasti jenisnya', 'Bunyi kosong di tengah: partition gypsum. Kiri kanan bata.', 'Kabinet gantung pada gypsum perlu sokongan khas. Saya ingat dinding itu bata.'] } });
    return [A, plan(A.w, 2800, [corner('c1', 'Penjuru kiri', 0), corner('c2', 'Penjuru kanan', A.w), box('pcol', 'tiang', 'Tiang sisi kanan', A.w - 200, 700, 200, 350), box('pdoor', 'gelongsor', 'Pintu balkoni', 200, 2690, 1600, 60, { only: '-', acts: swing('Gelongsor, dengan langsir setebal 150 mm di sisi.') })])]; },
  ask: [['TV berapa inci dan nak gantung atau letak?', '65 inci, gantung.', 'Saiz TV dan cara pasang tentukan kedudukan soket serta panel belakang.'], ['Ada soundbar, router atau konsol?', 'Soundbar, router dan satu konsol.', 'Peralatan ini perlu ruang, lubang wayar dan pengudaraan.'], ['Suka drama apa?', 'Drama pukul tujuh.', 0]],
  fin: ['w', 'h', 'sum'] },
{ t: 'Dapur U belum siap', s: 'Tiga dinding, jubin belum dipasang. Ujian sebenar.', help: 0,
  brief: 'Kontraktor masih bekerja. Pelanggan kata, "Ukur je dulu." Fikir apa yang akan berubah selepas awak balik.',
  make: () => { const A = elev('A', 2400, 2800, (w, h) => [pt('socket', 's1', 'Soket kaunter', 450, 1200), pt('water', 'air', 'Paip air', 1050, 520), pt('waste', 'buang', 'Paip buangan', 1350, 300), pt('socket', 's2', 'Soket penapis air', 1900, 550)], { wall: { siap: ['Semak kemasan dinding', 'Bata plaster sahaja. Jubin dan simen nanti tambah 12 mm setiap dinding.', 'Dinding belum berjubin. Lebar siap akan mengecil dan saya tak diberitahu.'] }, floor: { fl: ['Tanya tebal kemasan lantai', 'Lantai akan naik 50 mm selepas jubin.', 'Semua ukuran Y akan berubah bila lantai naik. Saya perlu tebal kemasan lantai.'] } });
    const B = elev('B', 3200, 2800, (w, h) => [box('window', 'tkp', 'Tingkap', 900 + j(20), 1150 + j(15), 1200, 1000, { acts: swing('Gelongsor, tiada halangan.') }), pt('gas', 'gas', 'Titik gas', 2450, 600), pt('socket', 's3', 'Soket hood', 2750, 2100)], { ceil: { drop: ['Tanya siling akan diturunkan?', 'Ya, siling plaster turun 150 mm minggu depan.', 'Siling akan turun. Kabinet tinggi saya tak akan muat.'] } });
    const C = elev('C', 3200, 2800, (w, h) => [box('beam', 'beam', 'Beam', 0, h - 380, w, 380, { acts: { dalam: ['Ukur beam menonjol', '200 mm dari dinding.', 'Kabinet atas akan langgar beam. Saya perlu berapa jauh menonjol.'] } }), box('door', 'pintu', 'Pintu', 220 + j(10), 0, 900, 2130, { acts: swing('Buka ke dalam dapur, engsel di kanan.') }), cover(1500, 560, 600, 'trap'), pt('waste', 'trap', 'Paip mesin basuh tersorok', 1780, 420, { hidden: 1 }), pt('socket', 's4', 'Soket peti ais', 2650, 1350)]);
    return [A, B, C, plan(A.w, 3200, [corner('c1', 'Penjuru C dan A', 0), corner('c2', 'Penjuru A dan B', A.w), pt('trap', 'ft', 'Perangkap lantai', 1500, 1300)])]; },
  ask: [['Bila jubin, siling dan pendawaian siap?', 'Dua minggu lagi.', 'Ukuran muktamad patut dibuat selepas kerja basah siap. Saya perlu tarikhnya.'], ['Senarai peralatan dengan nombor model?', 'Peti ais, mesin basuh, ketuhar dan hob. Senarai dihantar.', 'Dapur U sempit. Setiap peralatan perlu saiz sebenar.'], ['Lif dan tangga muat panel panjang?', 'Lif setinggi 2100 mm. Panel 2400 kena ikut tangga.', 'Panel panjang mungkin tak boleh naik. Saya kena pecahkan kabinet.'], ['Warna kereta awak?', 'Putih.', 0]],
  fin: ['w', 'h', 'net'] }
];

/* ---------- Latihan formula ---------- */
const svgT = (x, y, t, o = {}) => `<text x="${x}" y="${y}" font-size="${o.s || 21}" font-weight="700" text-anchor="${o.a || 'middle'}" fill="${o.f || '#13203a'}" font-family="Barlow,sans-serif">${t}</text>`;
const dim = (x1, y1, x2, y2, t, dx = 0, dy = -9) => `<path d="M${x1} ${y1}L${x2} ${y2}" stroke="#c5281c" stroke-width="3"/><circle cx="${x1}" cy="${y1}" r="5" fill="#c5281c"/><circle cx="${x2}" cy="${y2}" r="5" fill="#c5281c"/>${svgT((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, t, { f: '#a01c12' })}`;
const pic = (b, h = 240, l = 'Rajah soalan') => `<svg viewBox="0 0 480 ${h}" role="img" aria-label="${l}">${b}</svg>`;
const DRILLS = [
{ t: 'Baca pita ukur', f: 'Bacaan mm = nombor cm × 10 + garisan kecil', why: 'Tulis semua dalam mm. Mata mesti tegak di atas garisan, dan cangkuk pita mesti ketat.',
  gen() { const v = RI(400, 3200), s = v - RI(14, 30); let b = '<rect y="50" width="480" height="110" fill="#ffc919"/>'; for (let m = s; m <= s + 44; m++) { const x = 8 + (m - s) * 10.6; b += `<path d="M${x} 50v${m % 10 ? m % 5 ? 24 : 38 : 56}" stroke="#13203a" stroke-width="${m % 10 ? 1.5 : 3}"/>`; if (m % 10 === 0) b += svgT(x, 140, m / 10, { s: 30, a: m - s < 3 ? 'start' : m - s > 41 ? 'end' : 'middle' }); }
    const x = 8 + (v - s) * 10.6; b += `<path d="M${x} 14V112" stroke="#c5281c" stroke-width="3"/><path d="M${x - 9} 8h18l-9 15z" fill="#c5281c"/>`;
    return { q: 'Berapa mm pada anak panah merah? Nombor besar ialah cm.', a: v, u: 'mm', w: `${Math.floor(v / 10)} cm × 10 + ${v % 10} = ${v} mm.`, p: pic(b, 170, 'Pita ukur dengan anak panah merah') }; } },
{ t: 'Tiga aras lebar', f: 'Lebar design = lebar TERKECIL − filler kiri − filler kanan', why: 'Dinding jarang tegak. Ukur dekat lantai, aras kaunter dan dekat siling. Kabinet kena lalu di tempat paling sempit.',
  gen() { const m = RI(1700, 3300), a = [m, m + RI(4, 9), m + RI(11, 20)].sort(() => Math.random() - .5), f = pick([0, 20, 30, 40]);
    return { q: f ? `Filler ${f} mm di setiap sisi. Berapa lebar carcass?` : 'Lebar mana yang diberi kepada designer?', a: m - 2 * f, u: 'mm', w: `Terkecil ${m}${f ? ` − ${f} − ${f}` : ''} = ${m - 2 * f} mm. Purata tak boleh pakai, kabinet akan tersangkut.`, p: pic('<path d="M40 10L20 230H0V0H40zM440 10l12 220h28V0H440z" fill="#b98d70"/>' + dim(40, 50, 440, 50, 'Atas ' + a[0]) + dim(32, 125, 444, 125, 'Tengah ' + a[1]) + dim(24, 205, 450, 205, 'Bawah ' + a[2])) }; } },
{ t: 'Semak jumlah', f: 'Kiri + bukaan + kanan = jumlah pada aras yang sama', why: 'Inilah penangkap silap terbaik. Kalau beza lebih 3 mm, ukur semula sebelum balik.',
  gen() { const l = RI(500, 1200), w = RI(800, 1500), r = RI(500, 1200), e = pick([0, 0, 10, 100, -10, 50]), T = l + w + r + e;
    const o = e ? [`Tak sama, beza ${Math.abs(e)} mm. Ukur semula`, 'Sama, boleh balik', 'Beza sikit, ambil purata'] : ['Sama, boleh teruskan', 'Tak sama, beza 10 mm', 'Tak sama, beza 100 mm'];
    return { q: `Jumlah dinding diukur ${T} mm. Betul tak ukuran ini?`, o, w: `${l} + ${w} + ${r} = ${l + w + r} mm, jumlah ${T} mm.${e ? ' Beza bulat 10, 50 atau 100 biasanya silap baca pita.' : ''}`, p: pic('<rect x="170" y="35" width="140" height="95" fill="#a9d3ee" stroke="#fff" stroke-width="8"/>' + dim(20, 165, 166, 165, l) + dim(166, 165, 314, 165, w) + dim(314, 165, 460, 165, r) + dim(20, 215, 460, 215, T)) }; } },
{ t: 'Garis laser', f: 'Tinggi = laser ke lantai + laser ke siling. Cerun = terbesar − terkecil', why: 'Laser rata walaupun lantai tidak. Semua tinggi diukur dari satu garis yang sama.',
  gen() { const f = [1000, 1000 + RI(3, 8), 1000 + RI(10, 18)].sort(() => Math.random() - .5), c = [0, 1, 2].map(() => RI(1600, 1640)), H = f.map((x, i) => x + c[i]), t = pick([0, 1]);
    const X = [100, 240, 380], b = '<rect width="480" height="16" fill="#8f9bb0"/><path d="M0 224L480 232V250H0z" fill="#8b5a44"/><path d="M0 128H480" stroke="#e5231b" stroke-width="3"/>' + X.map((x, i) => dim(x, 18, x, 126, c[i], 34, 6) + dim(x, 130, x, 226, f[i], 34, 6)).join('');
    return t ? { q: 'Berapa beza aras lantai?', a: Math.max(...f) - 1000, u: 'mm', w: `${Math.max(...f)} − 1000 = ${Math.max(...f) - 1000} mm. Bacaan paling besar bermakna lantai paling rendah.`, p: pic(b, 250) } : { q: 'Berapa tinggi siling paling rendah untuk designer?', a: Math.min(...H), u: 'mm', w: `${H.map((h, i) => `${f[i]} + ${c[i]} = ${h}`).join('; ')}. Terkecil ${Math.min(...H)} mm.`, p: pic(b, 250) }; } },
{ t: 'Penjuru 3-4-5', f: '900 dan 1200 → pepenjuru 1500 = tepat 90°', why: 'Lebih 1500 bermakna terbuka, kurang bermakna tertutup. Uji setiap penjuru yang ada kabinet.',
  gen() { const e = pick([-12, -7, 0, 6, 11]), d = 1500 + e, o = ['Tepat 90°', 'Terbuka, lebih 90°', 'Tertutup, kurang 90°'], i = e ? e > 0 ? 1 : 2 : 0;
    return { q: 'Macam mana penjuru ini?', o: [o[i], ...o.filter((_, k) => k !== i)], w: `Pepenjuru ${d} mm berbanding 1500 mm.`, p: pic(`<path d="M50 0H480V26H76V250H50z" fill="#b98d70"/>` + dim(80, 34, 380, 34, 1200, 0, 28) + dim(80, 34, 80, 225, 900, 32, 10) + dim(80, 225, 380, 34, d, 30, 32), 250) }; } },
{ t: 'Titik X dan Y', f: 'Tengah = jarak ke tepi + separuh lebar', why: 'Soket dan paip diberi ukuran ke tengah. X sentiasa dari penjuru yang sama, Y dari lantai siap.',
  gen() { const w = pick([86, 146]), e = RI(300, 1900);
    return { q: `Soket selebar ${w} mm. Berapa X ke tengah soket?`, a: e + w / 2, u: 'mm', w: `${e} + ${w} ÷ 2 = ${e + w / 2} mm.`, p: pic(`<path d="M0 0H30V240H0zM0 216H480V240H0z" fill="#b98d70"/><rect x="290" y="75" width="120" height="70" rx="6" fill="#fff" stroke="#13203a" stroke-width="2"/>` + dim(30, 110, 290, 110, e) + dim(290, 175, 410, 175, w, 0, 28)) }; } },
{ t: 'Ruang siap', f: 'Lebar siap = lebar sekarang − kemasan kiri − kemasan kanan', why: 'Kalau jubin, siling atau lantai belum siap, ukuran hari ini bukan ukuran muktamad. Catat dan buat pengesahan selepas siap.',
  gen() { const W = RI(1900, 3400), t = RI(10, 16), H = RI(270, 290) * 10, f = pick([40, 50, 60]), c = pick([100, 150]);
    const b = '<path d="M0 0H30V240H0zM450 0H480V240H450z" fill="#b98d70"/><path d="M30 0H46V240H30zM434 0H450V240H434z" fill="#7fa6d8"/>';
    return pick([0, 1]) ? { q: `Kemasan jubin ${t} mm akan ditambah pada kedua-dua dinding. Berapa lebar siap?`, a: W - 2 * t, u: 'mm', w: `${W} − ${t} − ${t} = ${W - 2 * t} mm.`, p: pic(b + dim(30, 120, 450, 120, W)) } : { q: `Lantai akan naik ${f} mm, siling turun ${c} mm. Berapa tinggi siap?`, a: H - f - c, u: 'mm', w: `${H} − ${f} − ${c} = ${H - f - c} mm.`, p: pic(`<rect width="480" height="16" fill="#8f9bb0"/><rect y="16" width="480" height="22" fill="#7fa6d8"/><rect y="202" width="480" height="16" fill="#7fa6d8"/><rect y="218" width="480" height="22" fill="#8b5a44"/>` + dim(240, 16, 240, 218, H, 40, 6)) }; } }
];

/* ---------- Kad tapak sebenar ---------- */
const SITE = [
['Sebelum pergi', ['Baca quotation: apa skopnya, di dinding mana', 'Telefon: jubin, siling, lantai dan pendawaian dah siap?', 'Minta senarai peralatan dengan nombor model', 'Minta ruang dikosongkan, sahkan masa dan tempat letak kereta', 'Pita 5 m, laser jarak, laser aras, waterpas, sesiku', 'Bateri simpanan, pensel, papan klip, pita pelekat, tangga']],
['L: Lakar', ['Lukis pelan dari atas, tanda pintu masuk', 'Label dinding A, B, C ikut arah jam', 'Foto setiap dinding penuh dan setiap penjuru', 'Video 360° seluruh ruang']],
['U: Ukur ruang', ['Lebar setiap dinding: bawah, tengah, atas', 'Tinggi setiap dinding: kiri, tengah, kanan', 'Aras lantai dengan laser, cari titik tertinggi', 'Kedalaman ruang di kiri dan kanan']],
['K: Kedudukan', ['Tingkap dan pintu: X, lebar dengan bingkai, Y bawah, tinggi', 'Soket dan suis: X dan Y ke tengah', 'Paip air, buangan, gas: X, Y dan jarak keluar dari dinding', 'Aircond, DB, meter, perangkap lantai, lubang hood']],
['I: Intai', ['Penjuru 3-4-5 pada setiap penjuru berkabinet', 'Tiang, beam, kornis dan kotak siling: lebar, tinggi, menonjol', 'Skirting dan jubin: tinggi dan tebal', 'Arah buka pintu, tingkap, gril dan langsir', 'Jenis dinding: bata, konkrit atau gypsum', 'Belakang kotak, langsir dan kabinet lama', 'Tanda lembap, anai-anai atau bocor']],
['S: Semak dan sahkan', ['Kiri + bukaan + kanan = jumlah, setiap dinding', 'Ukur sekali lagi semua nombor yang kritikal', 'Saiz peralatan, sinki, hob, hood disahkan', 'Titik yang akan dialih ditanda pada lakaran', 'Lif, tangga dan pintu muat panel paling panjang', 'Kerja yang belum siap dicatat, dengan tarikh siap', 'Pelanggan setuju dengan lakaran, tarikh ditulis', 'Berdiri di pintu, pandang sekeliling sekali lagi']]
];
