// Kandungan tahap. Dalam setiap soalan pilihan, pilihan pertama ialah jawapan betul (dikocok semasa main).
const RI = (a, b) => Math.round(a + Math.random() * (b - a)), pick = a => a[Math.floor(Math.random() * a.length)];
const shuf = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const some = (a, n) => shuf(a).slice(0, n);

/* ---------- Bank soalan ---------- */
const JENIS = {
  penuh: ['Hinge lurus (full overlay)', 'Pintu tutup hampir seluruh tebal dinding kabinet, jadi lengan hinge lurus.'],
  separuh: ['Hinge separuh bengkok (half overlay)', 'Dua pintu berkongsi satu dinding tengah, setiap pintu dapat separuh. Lengan hinge bengkok sedikit.'],
  dalam: ['Hinge bengkok penuh (inset)', 'Pintu duduk di dalam bukaan, rata dengan muka kabinet. Lengan hinge paling bengkok.']
};
const qJenis = k => ({ q: 'Pandangan dari atas. Hinge mana untuk pintu ini?', o: [k, ...Object.keys(JENIS).filter(x => x !== k)].map(x => JENIS[x][0]), w: JENIS[k][1], fig: s => figHinge(k, s) });
const Z = { t: 0, b: 0, h: 0, dt: 0, db: 0 };
const qSkru = [
  { q: 'Bahagian atas pintu renggang dari pintu jiran, bawah dah elok. Skru mana?', o: ['Skru sisi pada hinge atas', 'Skru sisi pada hinge bawah', 'Skru dalam pada hinge atas'], w: 'Atas pintu ikut hinge atas. Gerak kiri dan kanan ialah kerja skru sisi, iaitu skru depan yang dekat dengan pintu.', fig: () => figDoors([{ ...Z, t: -2.5 }]) },
  { q: 'Seluruh pintu terlalu rendah, tapi lurus. Laras apa?', o: ['Skru tinggi pada plate', 'Skru sisi atas dan bawah', 'Skru dalam'], w: 'Naik turun ialah kerja plate. Laras semua plate sama banyak supaya setiap hinge memikul beban.', fig: () => figDoors([{ ...Z, h: 2.5 }]) },
  { q: 'Pintu tutup, tapi bahagian bawah terkeluar 2 mm dari jiran. Skru mana?', o: ['Skru dalam pada hinge bawah', 'Skru sisi pada hinge bawah', 'Skru tinggi pada plate'], w: 'Masuk dan keluar ialah skru dalam, iaitu skru belakang pada lengan hinge.', fig: () => figDoors([{ ...Z, db: 2 }]) },
  { q: 'Bawah pintu rapat sangat ke jiran, atas dah elok. Skru mana?', o: ['Skru sisi pada hinge bawah', 'Skru sisi pada hinge atas', 'Skru tinggi pada plate'], w: 'Bawah pintu ikut hinge bawah. Gerakkan bawah pintu balik ke arah hinge.', fig: () => figDoors([{ ...Z, b: 1.8 }]) }
];
const qHinge = [
  { q: 'Pintu 720 mm tinggi, 18 mm tebal. Berapa hinge?', o: ['2', '3', '5'], w: 'Bawah kira-kira 900 mm, 2 hinge biasanya cukup. Pintu berat perlukan lebih.' },
  { q: 'Pintu 1500 mm tinggi. Berapa hinge?', o: ['3', '2', '6'], w: 'Panduan biasa: 900 hingga 1600 mm pakai 3 hinge.' },
  { q: 'Pintu almari 2300 mm tinggi. Berapa hinge?', o: ['5', '3', '2'], w: 'Panduan biasa: 2000 hingga 2400 mm pakai 5 hinge. Semak juga berat pintu dalam helaian jenama.' },
  { q: 'Mata Forstner untuk cup hinge biasa saiz berapa?', o: ['35 mm', '32 mm', '26 mm'], w: 'Cup hinge pintu kabinet biasa ialah 35 mm. 26 mm untuk hinge mini.' },
  { q: 'Papan 18 mm. Skru mana selamat untuk cup hinge?', o: ['3.5 × 16 mm', '4 × 30 mm', '3.5 × 25 mm'], w: 'Skru mesti lebih pendek daripada tebal papan. 25 mm akan tembus muka pintu.' },
  { q: 'Skru cup dah longgar, lubang haus. Buat apa?', o: ['Isi lubang dengan gam dan kayu, tebuk pilot semula', 'Ketatkan lagi dengan impact driver', 'Pakai skru 30 mm'], w: 'Lubang haus perlukan isi baharu. Impact driver merosakkan lagi papan, skru panjang tembus.' },
  { q: 'Pintu melantun, tak mahu tutup rapat. Semak apa dulu?', o: ['Dalam pintu: hinge terlalu masuk dan pintu tekan badan', 'Tukar pemegang pintu', 'Tambah shim bawah kabinet'], w: 'Kalau tepi hinge pintu tersekat pada badan kabinet, ia melantun. Keluarkan sedikit dengan skru dalam.' },
  { q: 'Lubang cup terkeluar dari garisan. Apa cara paling laju elak ini untuk 10 pintu?', o: ['Pakai jig dengan stopper tetap', 'Ukur semula setiap lubang', 'Tebuk ikut mata kasar'], w: 'Jig ditetapkan sekali, diuji pada papan buang, kemudian semua pintu sama.' }
];
const qSlider = [
  { q: 'Drawer berat dan sendat sepanjang jalan. Punca paling mungkin?', o: ['Kotak drawer terlalu lebar, ruang sisi kurang 12.7 mm', 'Pemegang terlalu panjang', 'Front terlalu tinggi'], w: 'Slider bola perlukan sekurang-kurangnya 12.7 mm setiap sisi. Kurang daripada itu, ia terhimpit.' },
  { q: 'Drawer terbuka sendiri selepas ditutup. Punca?', o: ['Slider condong ke depan', 'Slider condong ke belakang', 'Kotak terlalu pendek'], w: 'Hujung depan lebih rendah, drawer menggelongsor keluar. Aras slider dan kabinet.' },
  { q: 'Drawer senget, satu sisi lebih tinggi. Semak apa dulu?', o: ['Tinggi slider kiri dan kanan tak sama', 'Jenis skru pemegang', 'Warna front'], w: 'Ukur kedua-dua slider dari dasar yang sama, atau guna spacer yang sama kiri dan kanan.' },
  { q: 'Slider kiri dipasang 4 mm lebih ke dalam daripada kanan. Apa jadi?', o: ['Drawer serong dan tak tutup rata', 'Drawer lebih laju', 'Tak ada kesan'], w: 'Kedua-dua hujung depan mesti sama jarak dari tepi kabinet.' },
  { q: 'Slider bola: kotak drawer kurang berapa mm daripada bukaan?', o: ['26 mm', '13 mm', '42 mm'], w: '13 mm kiri dan 13 mm kanan. Julat selamat biasa ialah 25.4 hingga 27 mm.' },
  { q: 'Nak cabut drawer slider bola. Macam mana?', o: ['Tarik penuh, tekan tuil kedua-dua sisi serentak', 'Tarik kuat sampai lepas', 'Buka skru slider dari kabinet'], w: 'Tuil plastik ada pada bahagian drawer. Biasanya satu ditekan ke atas dan satu ke bawah.' },
  { q: 'Drawer undermount tak berkunci di depan. Punca paling mungkin?', o: ['Klip kiri dan kanan tertukar atau tak rapat ke front', 'Kotak dicat', 'Slider terlalu baru'], w: 'Klip ada kiri dan kanan. Ia mesti rapat ke belakang front sebelum diskru.' },
  { q: 'Front jenis inset 18 mm, slider bola. Slider bermula di mana?', o: ['Undur tebal front tambah kira-kira 3 mm', 'Sama rata dengan tepi kabinet', 'Terkeluar 3 mm'], w: 'Front duduk di dalam bukaan, jadi slider perlu undur 18 + 3 = lebih kurang 21 mm.' }
];

/* ---------- Kiraan ---------- */
const K = {
  overlay() { const b = RI(3, 7), p = pick([0, 0, 2]); return { q: `Hinge ini ada jarak tetap 11 mm. Tepi cup ${b} mm dari tepi pintu, plate ${p} mm. Berapa overlay?`, a: 11 + b - p, w: `Overlay = jarak tetap + jarak tepi cup − plate = 11 + ${b} − ${p} = ${11 + b - p} mm.` }; },
  tepi() { const o = RI(14, 18); return { q: `Awak nak overlay ${o} mm. Jarak tetap hinge 11 mm, plate 0 mm. Cup berapa mm dari tepi pintu?`, a: o - 11, w: `${o} − 11 = ${o - 11} mm. Biasanya 3 hingga 7 mm sahaja dibenarkan.` }; },
  tengah() { const b = RI(3, 6); return { q: `Tepi cup ${b} mm dari tepi pintu. Mata 35 mm. Pusat lubang berapa mm dari tepi pintu?`, a: b + 17.5, w: `Separuh 35 ialah 17.5. Jadi ${b} + 17.5 = ${b + 17.5} mm.` }; },
  inset() { const t = pick([16, 18, 19]); return { q: `Pintu inset ${t} mm. Helaian kata: undurkan plate 37 mm tambah tebal pintu tambah 1.5 mm. Berapa dari tepi depan?`, a: 38.5 + t, w: `37 + ${t} + 1.5 = ${38.5 + t} mm.` }; },
  bola(w = pick([400, 450, 500, 600, 800])) { const o = w - 36; return { q: `Kabinet luar ${w} mm, papan 18 mm kiri dan kanan. Pakai slider bola. Berapa lebar luar kotak drawer?`, a: o - 26, lo: o - 27, hi: o - 25.4, w: `Bukaan ${w} − 36 = ${o} mm. Tolak 13 mm kiri dan 13 mm kanan: ${o} − 26 = ${o - 26} mm. Jawapan dari ${o - 27} hingga ${o - 25.4} mm diterima.`, fig: () => figLaci(w, 'bola') }; },
  under(w = pick([400, 450, 500, 600, 900])) { const o = w - 36; return { q: `Kabinet luar ${w} mm, papan 18 mm. Pakai undermount, sisi drawer 16 mm atau kurang. Berapa lebar DALAM kotak drawer?`, a: o - 42, w: `Bukaan ${w} − 36 = ${o} mm. Undermount jenis ini: lebar dalam = bukaan − 42 = ${o - 42} mm.`, fig: () => figLaci(w, 'under') }; },
  luar() { const o = pick([414, 464, 564]), s = pick([12, 15, 16]); return { q: `Lebar dalam kotak ${o - 42} mm, sisi drawer ${s} mm. Berapa lebar luar kotak?`, a: o - 42 + 2 * s, w: `${o - 42} + ${s} + ${s} = ${o - 42 + 2 * s} mm.` }; },
  panjang() { const n = pick([350, 400, 450, 500]); return { q: `Undermount panjang nominal ${n} mm. Berapa panjang kotak drawer?`, a: n - 10, w: `Panjang kotak = nominal − 10 = ${n - 10} mm, supaya klip depan dan cangkuk belakang masuk tepat.` }; },
  front() { const h = pick([700, 720, 760]), n = 3; return { q: `Muka kabinet ${h} mm tinggi, 3 front drawer sama tinggi, 2 gap antara front, setiap gap 2 mm. Berapa tinggi setiap front? Bundarkan ke mm terdekat.`, a: Math.round((h - 4) / n), w: `(${h} − 4) ÷ 3 = ${((h - 4) / n).toFixed(1)}, jadi ${Math.round((h - 4) / n)} mm.` }; }
};

/* ---------- Letak: jarak dalam mm dari tepi ---------- */
const cup = (g) => { const k = RI(3, 6), y = pick([80, 90, 100]); return { type: 'letak', obj: 'cup', name: 'Tanda cup', x: k, y, tx: .5, ty: 1, g, ask: `Tepi cup <b>${k} mm</b> dari tepi pintu, pusat cup <b>${y} mm</b> dari atas.`, lx: 'Tepi cup ke tepi pintu', ly: 'Pusat cup dari atas' }; };
const plate = (g, y = pick([80, 90, 100])) => ({ type: 'letak', obj: 'plate', name: 'Letak plate', x: 37, y, tx: .5, ty: .5, g, ask: `Garis lubang plate <b>37 mm</b> dari tepi depan, tengah plate <b>${y} mm</b> dari atas, sama dengan hinge.`, lx: 'Garis lubang ke tepi depan', ly: 'Tengah plate dari atas' });
const rail = (g, side, y) => [
  { type: 'letak', obj: 'depan', name: `Slider ${side}, depan`, x: 3, y, tx: .5, ty: .5, up: 1, g, ask: `Sisi ${side}, hujung depan. Undur <b>3 mm</b> dari tepi depan, garis tengah <b>${y} mm</b> dari dasar.`, lx: 'Undur dari depan', ly: 'Tengah slider dari dasar' },
  { type: 'letak', obj: 'belakang', name: `Slider ${side}, belakang`, x: 0, y, tx: 99, ty: .5, up: 1, g, ask: `Hujung belakang slider ${side}. Mesti sama <b>${y} mm</b> dari dasar supaya slider betul-betul aras.`, ly: 'Tengah slider dari dasar' }];
const tebuk = { type: 'tebuk', name: 'Tebuk cup' };

/* ---------- Susun: s = langkah [teks, sebab kalau terlalu awal, perubahan pada lukisan], x = umpan [teks, sebab] ---------- */
const S = {
  hinge: () => ({ type: 'susun', name: 'Gantung pintu', unit: 'pintu', init: { off: 1, a: 100 }, s: [
    ['Tebuk lubang cup 35 mm, dalam 13 mm', 'Hinge tak boleh masuk selagi tiada lubang cup.', { cup: 1 }],
    ['Tekan hinge masuk, tegakkan dengan pembaris siku', 'Tebuk cup dulu, baru hinge masuk.', { arm: 1 }],
    ['Skru cup dengan 2 skru 3.5 × 16 mm', 'Hinge mesti duduk siku dulu sebelum diskru.', { scr: 1 }],
    ['Skru plate pada garis 37 mm di dinding kabinet', 'Siapkan pintu di meja dulu, kemudian baru ke kabinet.', { plate: 1 }],
    ['Klip hinge atas dulu, sambil tangan sokong pintu', 'Plate mesti ada di dinding sebelum hinge boleh diklip.', { off: 0, a: 95 }],
    ['Klip hinge bawah, tarik sedikit untuk uji', 'Mula dari atas supaya hinge atas menanggung berat pintu.', { clip: 1 }],
    ['Tutup pintu dan laras gap', 'Klip semua hinge dulu sebelum melaras.', { a: 0 }]],
    x: [['Tebuk terus sampai tembus papan', 'Papan 18 mm, cup cuma 13 mm. Kalau tembus, pintu rosak.'], ['Laras skru dalam sebelum pintu digantung', 'Tiada rujukan lagi. Laras selepas pintu tergantung.']] }),
  bola: () => ({ type: 'susun', name: 'Pasang drawer', unit: 'laci', init: { e: 520 }, s: [
    ['Tarik slider habis, tekan tuil dan asingkan bahagian kecil', 'Asingkan slider dulu. Bahagian besar ke kabinet, bahagian kecil ke drawer.', {}],
    ['Tanda garis aras kiri dan kanan dalam kabinet', 'Asingkan slider dulu supaya awak pegang bahagian yang betul.', { line: 1 }],
    ['Skru bahagian besar pada garis, undur 3 mm dari depan', 'Tanpa garis aras, kiri dan kanan tak akan sama.', { rc: 1 }],
    ['Skru bahagian kecil pada sisi kotak drawer', 'Siapkan bahagian kabinet dulu, tinggi drawer ikut garis itu.', { box: 1, rd: 1 }],
    ['Masukkan drawer lurus kedua-dua sisi serentak', 'Kedua-dua bahagian slider mesti dah siap diskru.', { e: 330 }],
    ['Tolak sampai habis, tarik semula untuk uji', 'Drawer belum masuk ke landasan.', { e: 0 }],
    ['Pasang front dengan spacer gap 2 mm', 'Uji gerakan dulu. Front susah dibuka semula kalau slider silap.', { front: 1, e: 0 }]],
    x: [['Tolak satu sisi dulu, lepas itu sisi lagi satu', 'Drawer serong akan menolak bebola keluar dari landasan.'], ['Skru semua lubang ketat terus', 'Mula dengan lubang bujur untuk laras. Kunci lubang bulat selepas uji.']] }),
  under: () => ({ type: 'susun', name: 'Pasang undermount', unit: 'laci', init: { e: 520, u: 1 }, s: [
    ['Semak lebar dalam kotak: bukaan − 42 mm', 'Kotak salah saiz tak boleh dilaras. Semak saiz dulu.', { box: 1 }],
    ['Potong takuk belakang dan tebuk lubang cangkuk 6 mm', 'Pastikan saiz kotak betul dulu.', {}],
    ['Skru klip kiri dan kanan di bawah kotak, rapat ke front', 'Siapkan takuk dan lubang di belakang dulu.', {}],
    ['Skru slider ke dinding kabinet, undur 3 mm dan aras', 'Siapkan kotak drawer di meja dulu.', { rc: 1 }],
    ['Tarik slider keluar, letak drawer di atasnya', 'Slider mesti ada dalam kabinet dulu.', { e: 340 }],
    ['Tolak masuk sampai dengar klik kiri dan kanan', 'Letak drawer atas slider dulu.', { e: 0 }],
    ['Laras tinggi dan gap front', 'Drawer mesti berkunci pada klip dulu.', { front: 1 }]],
    x: [['Skru slider pada sisi luar kotak drawer', 'Itu cara slider bola. Undermount duduk di bawah kotak.'], ['Ketuk front dengan tukul sampai masuk', 'Kalau tak klik, cari halangan. Jangan ketuk.']] }),
  banyak: () => ({ type: 'susun', name: '10 pintu sekali jalan', unit: 'pintu', init: { off: 1, a: 100 }, s: [
    ['Asingkan pintu kiri dan kanan, tanda bahagian atas', 'Pintu terbalik ialah silap paling mahal. Tanda dulu.', {}],
    ['Set jig dan uji pada papan buang', 'Tanda pintu dulu supaya jig tak dipakai pada sisi salah.', {}],
    ['Tebuk cup semua 10 pintu', 'Jangan tebuk pintu sebenar sebelum jig diuji.', { cup: 1 }],
    ['Pasang dan skru hinge semua pintu', 'Semua lubang cup dulu, satu alat sekali jalan.', { arm: 1, scr: 1 }],
    ['Skru plate semua kabinet dengan jig yang sama', 'Habiskan kerja meja dulu, baru bergerak ke kabinet.', { plate: 1 }],
    ['Klip semua pintu', 'Plate belum ada.', { off: 0, a: 90, clip: 1 }],
    ['Laras semua dari satu hujung ke hujung', 'Gantung semua dulu. Gap satu pintu bergantung pada jirannya.', { a: 0 }]],
    x: [['Siapkan satu pintu sampai habis, baru mula pintu kedua', 'Tukar mata dan alat 10 kali membazir masa.'], ['Laras pintu pertama sampai sempurna sebelum gantung yang lain', 'Awak akan laras semula bila jirannya naik.']] })
};

const laras = (kind, n, num, name = 'Laras gap') => ({ type: 'laras', kind, n, num, name });
const soal = (name, qs) => ({ type: 'soal', name, qs });

const GROUPS = [['Hinge', 'Dari kenal jenis sampai laras pintu berkembar.'], ['Slider', 'Slider bola dan undermount.'], ['Laju', 'Semua kemahiran digabung, sedikit bantuan, masa lebih ketat.']];
// par = saat untuk bintang ketiga
const LV = [
  { g: 0, t: 'Kenal hinge', s: 'Lurus, separuh bengkok, bengkok penuh', par: 45, fig: () => figHinge('penuh', 1), learn: ['Tengok <b>di mana pintu duduk</b>, bukan rupa hinge dulu.', '<b>Lurus</b>: pintu tutup dinding tepi. <b>Separuh bengkok</b>: dua pintu kongsi satu dinding. <b>Bengkok penuh</b>: pintu di dalam bukaan.', 'Cup masuk ke pintu, plate diskru ke dinding kabinet, lengan menyambung kedua-duanya.'], tip: 'Sebelum buka kotak hinge di tapak, tunjuk setiap pintu dan sebut jenisnya. Asingkan ikut timbunan.',
    tasks: () => [soal('Pilih hinge', shuf(['penuh', 'separuh', 'dalam', 'penuh', 'separuh', 'dalam']).map(qJenis))] },
  { g: 0, t: 'Tanda dan tebuk cup', s: 'Mata 35 mm, dalam 13 mm', par: 60, fig: () => figLetak({ obj: 'cup', x: 5, y: 90 }, 5, 90), learn: ['Tepi cup biasanya <b>3 hingga 7 mm</b> dari tepi pintu. Lebih jauh, lebih besar overlay.', 'Pusat hinge biasanya <b>80 hingga 100 mm</b> dari atas dan bawah pintu.', 'Dalam cup kira-kira <b>13 mm</b>. Papan 18 mm, jadi tinggal 5 mm sahaja. Pakai depth stop.', 'Semak plate dan rak: hinge tak boleh berlaga dengan rak dalam.'], tip: 'Balut pita pada mata Forstner di 13 mm kalau tiada depth stop, dan uji pada papan buang.',
    tasks: () => [cup(1), tebuk, cup(1), tebuk] },
  { g: 0, t: 'Garis 37 mm', s: 'Letak plate sebaris dengan hinge', par: 55, fig: () => figLetak({ obj: 'plate', x: 37, y: 90 }, 37, 90), learn: ['Garis lubang plate ialah <b>37 mm</b> dari tepi depan untuk pintu overlay.', 'Tinggi plate mesti <b>sama tepat</b> dengan tinggi hinge pada pintu. Silap 2 mm, hinge susah diklip.', 'Pintu inset: undurkan lagi setebal pintu, ikut helaian jenama.', 'Ukur atas dan bawah dari hujung yang sama supaya silap tak bertambah.'], tip: 'Buat satu kayu cerita: tanda tinggi hinge sekali, pindahkan ke pintu dan kabinet.',
    tasks: () => [plate(1), plate(1), soal('Kira', [K.tengah(), K.inset()])] },
  { g: 0, t: 'Gantung pintu', s: 'Susun langkah dari meja ke kabinet', par: 50, fig: () => figUnit('pintu', { cup: 1, arm: 1, scr: 1, plate: 1, clip: 1, a: 95 }), learn: ['Kerja <b>meja dulu</b>: tebuk, tekan hinge, skru. Kemudian baru <b>kabinet</b>.', 'Klip <b>hinge atas dulu</b> supaya ia menanggung berat pintu.', 'Laras selepas semua hinge berklip, bukan sebelum.'], tip: 'Sebut langkah seterusnya sebelum tangan bergerak. Itu yang buat tukang nampak laju.',
    tasks: () => [S.hinge(), soal('Uji', some(qHinge.slice(3), 3))] },
  { g: 0, t: 'Laras satu pintu', s: 'Skru sisi, dalam dan tinggi', par: 60, fig: () => figDoors([{ ...Z, t: -2.5, h: 1.5 }]), learn: ['<b>Skru sisi</b> (depan, dekat pintu): gerak kiri dan kanan.', '<b>Skru dalam</b> (belakang lengan): masuk dan keluar.', '<b>Skru tinggi</b> (pada plate): naik dan turun.', 'Urutan paling jimat: <b>tinggi, sisi, kemudian dalam</b>. Hinge atas gerakkan atas pintu, hinge bawah gerakkan bawah pintu.', 'Kedudukan skru boleh lain ikut jenama. Pusing separuh dan tengok dulu.'], tip: 'Guna pemutar tangan untuk melaras. Drill terlalu laju dan awak terlajak.',
    tasks: () => [soal('Skru mana', some(qSkru, 3)), laras('pintu', 1, 1), laras('pintu', 1, 1)] },
  { g: 0, t: 'Pintu berkembar', s: 'Dua pintu, empat hinge, ikut mata', par: 80, fig: () => figDoors([{ ...Z, t: -1.5 }, { ...Z, b: -2 }]), learn: ['Siapkan <b>satu pintu dulu</b> ikut tepi kabinet, kemudian jadikan rujukan untuk pintu kedua.', 'Gap tengah berbentuk V bermakna salah satu pintu senget.', 'Kali ini tiada nombor. Guna mata, macam di tapak.', 'Kalau kabinet tak aras, pintu tak akan elok. Semak kabinet sebelum pusing skru.'], tip: 'Selit dua keping spacer 2 mm antara pintu. Lebih laju daripada mengukur.',
    tasks: () => [laras('pintu', 2, 1), laras('pintu', 2, 0)] },
  { g: 1, t: 'Kira kotak drawer', s: 'Slider bola perlu 12.7 mm setiap sisi', par: 90, fig: () => figLaci(500, 'bola'), learn: ['Slider bola biasa perlukan <b>12.7 hingga 13.5 mm</b> ruang setiap sisi.', 'Cara senang: <b>lebar kotak = bukaan − 26 mm</b>.', 'Bukaan = lebar luar kabinet tolak dua papan tepi.', 'Terlalu lebar, drawer sendat. Terlalu sempit, bebola longgar.'], tip: 'Ukur bukaan di depan dan di belakang. Pakai yang paling sempit.',
    tasks: () => [soal('Kira lebar', [K.bola(500), K.bola(pick([400, 450])), K.bola(pick([600, 800, 900]))])] },
  { g: 1, t: 'Aras slider', s: 'Undur 3 mm, kiri sama kanan', par: 80, fig: () => figLetak({ obj: 'depan', x: 3, y: 70, up: 1 }, 3, 70), learn: ['Slider mula kira-kira <b>3 mm</b> dari tepi depan untuk front overlay.', 'Hujung depan dan belakang <b>sama tinggi dari dasar</b>.', 'Sisi kiri dan kanan mesti serupa. Kalau tidak, drawer senget.', 'Mula skru pada <b>lubang bujur</b> supaya masih boleh laras.'], tip: 'Potong satu spacer ikut tinggi slider. Letak slider atasnya, skru, pindah ke sebelah. Tak perlu ukur dua kali.',
    tasks: () => { const y = pick([60, 70, 80]); return [...rail(1, 'kiri', y), ...rail(1, 'kanan', y)]; } },
  { g: 1, t: 'Pasang drawer bola', s: 'Asing, skru, masukkan, uji', par: 55, fig: () => figUnit('laci', { rc: 1, box: 1, rd: 1, e: 330, front: 1 }), learn: ['Slider ada dua bahagian: <b>besar ke kabinet, kecil ke drawer</b>.', 'Masukkan drawer <b>lurus, kedua-dua sisi serentak</b>.', 'Uji gerakan <b>sebelum</b> pasang front.'], tip: 'Tarik bekas bebola ke hadapan dalam landasan sebelum masukkan drawer. Masuk lebih licin.',
    tasks: () => [S.bola(), soal('Uji', some(qSlider, 3))] },
  { g: 1, t: 'Laras front drawer', s: 'Gap sama atas, tepi dan antara front', par: 70, fig: () => figFront({ t: 1.5, b: -1, h: 1 }), learn: ['Siapkan <b>tinggi kiri dan kanan dulu</b> sampai front lurus.', 'Kemudian baru <b>geser ke tepi</b>.', 'Mula dari front paling bawah kalau ada tiga tingkat, kemudian naik.'], tip: 'Lekat front dengan pita dua muka dan spacer 2 mm, buka drawer perlahan, kemudian skru dari dalam.',
    tasks: () => [laras('laci', 1, 1), laras('laci', 1, 0), soal('Kira', [K.front()])] },
  { g: 1, t: 'Undermount', s: 'Bukaan − 42, nominal − 10, klip', par: 130, fig: () => figLaci(600, 'under'), learn: ['Slider duduk <b>di bawah</b> kotak, jadi tak nampak dari atas.', '<b>Lebar dalam kotak = bukaan − 42 mm</b> untuk sisi drawer 16 mm atau kurang (jenis macam Blum Tandem).', '<b>Panjang kotak = panjang nominal − 10 mm</b>.', 'Belakang kotak perlu takuk dan lubang cangkuk 6 mm. Depan perlu klip kiri dan kanan.', 'Jenama lain ada ukuran lain. Baca helaian sebelum potong.'], tip: 'Potong satu kotak ujian dulu. Kalau klik elok, baru potong semua.',
    tasks: () => [soal('Kira kotak', [K.under(), K.luar(), K.panjang()]), S.under()] },
  { g: 2, t: 'Cari punca', s: 'Pintu dan drawer bermasalah, baiki cepat', par: 90, fig: () => figDoors([{ ...Z, t: 2, b: -1 }]), learn: ['Tengok <b>bentuk gap</b>: sama lebar bermakna gerak semua, bentuk V bermakna satu hinge sahaja.', 'Drawer: sendat sepanjang jalan ialah <b>lebar</b>. Gerak sendiri ialah <b>aras</b>. Serong ialah <b>kiri tak sama kanan</b>.', 'Semak yang murah dulu: skru longgar, kabinet tak aras, kemudian baru cabut hardware.'], tip: 'Bila pelanggan mengadu, buka tutup tiga kali dan dengar dulu sebelum capai pemutar.',
    tasks: () => [soal('Diagnosis', shuf([...some(qSkru, 3), ...some(qSlider, 4), ...some(qHinge, 3)]))] },
  { g: 2, t: 'Kerja 10 pintu', s: 'Kumpul kerja ikut alat', par: 105, fig: () => figUnit('pintu', { cup: 1, arm: 1, scr: 1, off: 1, a: 100 }), learn: ['Laju datang daripada <b>kurang bertukar alat</b>, bukan tangan yang gopoh.', 'Tebuk semua, skru semua, klip semua, laras semua.', 'Jig diuji <b>sekali</b> pada papan buang, kemudian dipercayai.', 'Tiada bacaan automatik kali ini. Baca pembaris sendiri.'], tip: 'Guna dua drill: satu dengan mata 35 mm, satu dengan mata skru. Tak payah tukar mata.',
    tasks: () => [S.banyak(), cup(0), tebuk, plate(0)] },
  { g: 2, t: 'Kabinet penuh', s: 'Pintu dan drawer, dari tanda sampai laras', par: 270, fig: () => figUnit('laci', { rc: 1, box: 1, rd: 1, e: 0, front: 1 }), learn: ['Semua sekali: hinge, slider, kiraan dan laras. Tiada bacaan.', 'Betul dulu. Setiap silap menambah <b>5 saat</b>, sama macam kerja ulang di tapak.', 'Main semula sampai dapat tiga bintang.'], tip: 'Lepas ini, ambil masa satu pintu sebenar dari tebuk sampai laras. Catat dan cuba kalahkan esok.',
    tasks: () => { const y = pick([60, 70, 80]); return [cup(0), tebuk, plate(0), S.hinge(), laras('pintu', 2, 0), soal('Kira', [K.bola()]), ...rail(0, 'kiri', y), S.bola(), laras('laci', 1, 0)]; } }
];
const sprintQ = () => pick([() => qJenis(pick(Object.keys(JENIS))), () => pick(qSkru), () => pick(qHinge), () => pick(qSlider), () => pick(qSlider)])();

const REF = [['35 mm', 'Diameter cup hinge biasa, dalam kira-kira 13 mm'], ['3 – 7 mm', 'Tepi cup ke tepi pintu'], ['37 mm', 'Garis lubang plate dari tepi depan, pintu overlay'], ['2 · 3 · 4 · 5', 'Bilangan hinge untuk pintu sampai 900, 1600, 2000 dan 2400 mm. Tambah kalau berat atau lebar'], ['Bukaan − 26', 'Lebar luar kotak drawer, slider bola'], ['Bukaan − 42', 'Lebar dalam kotak, undermount dengan sisi 16 mm atau kurang'], ['Nominal − 10', 'Panjang kotak undermount'], ['3 mm', 'Undur slider dari tepi depan, front overlay']];
