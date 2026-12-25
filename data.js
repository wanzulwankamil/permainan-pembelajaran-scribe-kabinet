// Kandungan tahap: ajaran, tugasan dan soalan. Dalam setiap soalan, pilihan pertama ialah jawapan betul (dikocok semasa main).
const N = 360;
const R = (a, b) => a + Math.random() * (b - a), RI = (a, b) => Math.round(R(a, b)), pick = a => a[Math.floor(Math.random() * a.length)];

/* ---------- Bentuk permukaan: f = 0..1 sepanjang bahan, pulangan = mm menonjol ke arah bahan ---------- */
const prof = fn => Array.from({ length: N + 1 }, (_, i) => fn(i / N));
const norm = (a, amp) => { const lo = Math.min(...a), hi = Math.max(...a); return a.map(x => (x - lo) / (hi - lo) * amp); };
const waves = amp => { const p = R(0, 6), q = R(0, 6); return norm(prof(f => Math.sin(f * 7 + p) + .55 * Math.sin(f * 15 + q)), amp); };
const plus = (a, b) => { const c = a.map((x, i) => x + b[i]), lo = Math.min(...c); return c.map(x => x - lo); };
const lean = mm => prof(f => mm * f);
const belly = mm => prof(f => mm * Math.sin(Math.PI * f));
const step = (a, b, mm, soft) => prof(f => { const s = x => 1 / (1 + Math.exp(-x / soft)); return mm * (s(f - a) - s(f - b)); });
const pipe = (at, r, w) => prof(f => { const x = (f - at) / w; return Math.abs(x) < 1 ? r * Math.sqrt(1 - x * x) : 0; });

// Tugasan scribe. need = jarak bahan mesti bergerak; T = kedudukan akhir tepi satu lagi
const scribe = (o) => {
  const mx = Math.max(...o.s), mn = Math.min(...o.s);
  return { type: 'scribe', L: 2100, extra: 0, brand: 'Filler', target: 'tepi kabinet', T: mx + 38, ...o, need: Math.ceil(mx - mn) + (o.extra || 0) };
};
const wallR = o => scribe({ side: 'right', surf: 'Dinding', piece: 'Filler', target: 'tepi kabinet', ...o });
const wallL = o => wallR({ side: 'left', ...o });
const ceil = o => scribe({ side: 'top', surf: 'Siling', piece: 'Filler atas', target: 'tepi atas kabinet', L: 2400, ...o });
const floor = o => scribe({ side: 'bottom', surf: 'Lantai', piece: 'Kickboard', target: 'bawah kabinet', L: 2400, ...o });
const back = o => scribe({ side: 'top', surf: 'Dinding belakang', piece: 'Countertop', target: 'garis overhang depan', L: 2400, plan: 1, ...o });

const legs = (o = {}) => {
  let r; do r = [0, 0, 0, 0].map(() => RI(0, o.amp || 18)); while (Math.max(...r) - Math.min(...r) < 9 || new Set(r).size < 4);
  const lo = Math.min(...r); return { type: 'legs', base: 100, ref: 1000, ...o, f: r.map(x => -(x - lo)), read: r.map(x => x - lo + (o.ref || 1000)) };
};

/* ---------- Tugasan kiraan ---------- */
const calc = {
  alcove() { const m = RI(1790, 1830), a = [m + RI(4, 9), m, m + RI(10, 17)], [t, c, b] = Math.random() < .5 ? a : [a[2], a[1], a[0]], mx = Math.max(t, b);
    return { type: 'calc', draw: 'alcove', v: { t, c, b }, name: 'Ukur bukaan', qs: [
      { q: 'Awak ukur lebar bukaan di atas, tengah dan bawah. Lebar mana yang jadi asas saiz kabinet?', a: m, u: 'mm', w: `Ambil yang paling sempit: ${m} mm. Kalau ikut yang lebar, kabinet tersangkut di bahagian sempit.` },
      { q: 'Awak nak filler 30 mm siap di kiri dan 30 mm di kanan pada titik tersempit. Berapa lebar carcass?', a: m - 60, u: 'mm', w: `${m} − 30 − 30 = ${m - 60} mm.` },
      { q: 'Andaikan dinding kiri tegak dan semua lebihan jatuh di kanan. Di titik terlebar, berapa lebar filler kanan?', a: mx - m + 30, u: 'mm', w: `Beza lebar ${mx} − ${m} = ${mx - m} mm, tambah filler asal 30 mm = ${mx - m + 30} mm. Filler kasar mesti lebih lebar daripada ini.` }] }; },
  tilt() { const Hc = pick([2400, 2450, 2500, 2600]), D = 600, ok = Math.random() < .5, mx = Math.sqrt(Hc * Hc - D * D), H = Math.floor(mx / 10) * 10 + (ok ? -20 : 30), d = Math.sqrt(H * H + D * D);
    return { type: 'calc', draw: 'tilt', v: { Hc, D, H }, name: 'Boleh tegakkan?', pyt: 1, qs: [
      { q: `Kabinet setinggi ${H} mm, dalam ${D} mm, dipasang baring lalu ditegakkan. Berapa panjang pepenjurunya?`, a: d, tol: 3, u: 'mm', w: `√(${H}² + ${D}²) = ${Math.round(d)} mm. Inilah tinggi paling besar semasa kabinet diputar naik.` },
      { q: `Titik siling paling rendah ${Hc} mm. Boleh tegakkan kabinet ini di situ?`, o: d <= Hc ? ['Boleh, pepenjuru lebih pendek daripada siling', 'Tak boleh, bucu akan langgar siling'] : ['Tak boleh, bucu akan langgar siling', 'Boleh, tinggi kabinet lebih rendah daripada siling'], w: `Bandingkan pepenjuru ${Math.round(d)} mm dengan siling ${Hc} mm, bukan tinggi kabinet dengan siling.` },
      { q: `Berapa tinggi maksimum kabinet sedalam ${D} mm yang masih boleh ditegakkan bawah siling ${Hc} mm?`, a: mx, tol: 3, u: 'mm', w: `√(${Hc}² − ${D}²) = ${Math.floor(mx)} mm. Kalau perlu lebih tinggi, asingkan tapak atau pecahkan kepada dua kotak.` }] }; },
  square() { const e = pick([9, 12, 15, 18]), big = Math.random() < .5, d = Math.round(Math.sqrt(2250000 + (big ? 1 : -1) * 2400 * e));
    return { type: 'calc', draw: 'square', v: { d, big }, name: 'Uji 3-4-5', pyt: 1, qs: [
      { q: 'Tanda 900 mm pada satu dinding dan 1200 mm pada dinding satu lagi. Kalau penjuru tepat 90°, berapa pepenjurunya?', a: 1500, u: 'mm', w: 'Kaedah 3-4-5: 3 × 300 = 900, 4 × 300 = 1200, jadi 5 × 300 = 1500 mm.' },
      { q: `Pepenjuru sebenar ${d} mm. Penjuru ini macam mana?`, o: big ? ['Terbuka, lebih daripada 90°', 'Tertutup, kurang daripada 90°', 'Tepat 90°'] : ['Tertutup, kurang daripada 90°', 'Terbuka, lebih daripada 90°', 'Tepat 90°'], w: 'Pepenjuru lebih panjang daripada 1500 bermakna penjuru terbuka. Lebih pendek bermakna penjuru tertutup.' },
      { q: `Dinding itu lari ${e} mm dalam jarak 900 mm. Berapa mm larinya pada kedalaman countertop 600 mm?`, a: e * 600 / 900, tol: .5, u: 'mm', w: `${e} × 600 ÷ 900 = ${e * 600 / 900} mm. Hujung countertop mesti ada lebihan sekurang-kurangnya sebanyak ini.` }] }; },
  slope() { const k = RI(20, 34), h = RI(238, 246) * 10;
    return { type: 'calc', draw: 'slope', v: { h, r: h - 3 * k, k }, name: 'Kira cerun', qs: [
      { q: 'Berapa jumlah jatuh siling dari kiri ke kanan?', a: 3 * k, u: 'mm', w: `${h} − ${h - 3 * k} = ${3 * k} mm.` },
      { q: 'Berapa tinggi siling pada 600 mm dari kiri?', a: h - k, u: 'mm', w: `Jatuh ${3 * k} mm dalam 1800 mm, jadi ${k} mm setiap 600 mm. ${h} − ${k} = ${h - k} mm.` },
      { q: 'Filler atas untuk kabinet paling kiri (0 hingga 600 mm). Kabinet setinggi 2300 mm. Berapa tinggi filler di sisi yang paling tinggi?', a: h - 2300, u: 'mm', w: `Sisi paling tinggi ialah sebelah kiri: ${h} − 2300 = ${h - 2300} mm. Potong kasar ikut sisi ini, baru scribe.` }] }; },
  between() { const f = RI(1835, 1850), dl = pick([-1, 1]) * RI(5, 12), b = f + dl, mx = Math.max(f, b);
    return { type: 'calc', draw: 'between', v: { f, b }, name: 'Ukur antara dinding', qs: [
      { q: 'Berapa beza lebar bukaan di depan dengan di belakang?', a: Math.abs(dl), u: 'mm', w: `Beza ${f} dengan ${b} ialah ${Math.abs(dl)} mm. Countertop segi empat tepat pasti ada celah.` },
      { q: 'Awak nak potong countertop kasar 10 mm lebih daripada lebar terbesar. Berapa panjangnya?', a: mx + 10, u: 'mm', w: `${mx} + 10 = ${mx + 10} mm. Lebihan ini nanti hilang semasa scribe dua hujung.` }] }; }
};

/* ---------- Tahap ---------- */
const GROUPS = [['Asas', 'Satu tepi, satu masalah. Di sini awak dapat rentak: tegak, ukur, guris, potong, rapat.'], ['Sederhana', 'Lantai, skirting, dinding bengkok dan overhang masuk dalam kiraan.'], ['Sukar', 'Penjuru tak 90°, dua dinding serentak, paip dan kabinet tinggi.'], ['Pakar', 'Semua sekali dalam satu kerja.']];
const LV = [
{ g: 0, t: 'Filler tepi pertama', s: 'Dinding bergelombang, sebelah tepi', pin: [882, 330],
  learn: ['<b>Scribe</b> ialah memindahkan bentuk dinding ke atas bahan, supaya bahan yang lurus boleh rapat pada dinding yang tak lurus.', 'Yang di-scribe biasanya <b>filler</b>: jalur antara kabinet dengan dinding. Kabinet sendiri kekal tegak dan segi.', 'Buka kompas sekurang-kurangnya sebesar <b>jurang terbesar</b>. Kalau kurang, pensel terkeluar dari bahan.', 'Potong di sebelah buangan. Lebihan boleh diketam, terlebih potong tak boleh ditampal.'],
  tasks: () => [wallR({ s: waves(R(10, 13)), help: 1 })],
  quiz: [
   ['Apa tujuan scribe?', ['Memindahkan bentuk dinding ke tepi bahan', 'Meluruskan dinding supaya sama dengan kabinet', 'Menutup celah besar dengan silikon'], 'Dinding tak diusik dan kabinet tak disengetkan. Hanya tepi bahan yang diubah.'],
   ['Jurang terbesar 11 mm, jurang terkecil 0. Bukaan kompas minimum?', ['11 mm', '5.5 mm', '0 mm'], 'Dengan 11 mm, pensel masih kena bahan di tempat paling jauh dari dinding.'],
   ['Semasa memotong garisan scribe, bilah patut di mana?', ['Di sebelah buangan, garisan masih nampak', 'Betul-betul atas garisan sampai garisan hilang', 'Di sebelah dalam garisan'], 'Tinggalkan garisan, kemudian ketam atau kikir perlahan sampai kena garisan.']] },
{ g: 0, t: 'Dinding senget', s: 'Dinding tak plumb dari bawah ke atas', pin: [104, 250],
  learn: ['<b>Plumb</b> bermaksud tegak lurus. Dinding boleh nampak licin tetapi condong 10 hingga 20 mm dari lantai ke siling.', 'Tegakkan <b>bahan</b> dengan waterpas dulu, baru guris. Kalau bahan ikut senget dinding, garisan pun ikut senget.', 'Hasilnya filler tirus: lebar di satu hujung, nipis di hujung lain. Itu betul, asalkan tepi yang bertemu kabinet tegak.', 'Pegang kompas mendatar sepanjang guris, iaitu searah dengan pergerakan bahan nanti.'],
  tasks: () => [wallL({ s: plus(lean(pick([-1, 1]) * R(11, 15)), waves(4)), tilt: 1, help: 1 })],
  quiz: [
   ['Dinding condong 14 mm. Apa yang patut tegak?', ['Kabinet dan filler, ikut waterpas', 'Filler sahaja ikut dinding', 'Kabinet dicondongkan 7 mm, separuh jalan'], 'Kabinet yang condong menyebabkan pintu lari dan jidar pintu tak sama.'],
   ['Filler yang siap jadi tirus: 48 mm di atas, 34 mm di bawah. Ini maksudnya?', ['Dinding condong dan filler betul', 'Filler salah potong, kena buang', 'Kabinet dipasang tak tegak'], 'Tirus itulah bentuk sebenar ruang antara kabinet tegak dengan dinding senget.'],
   ['Kenapa perlu tegakkan bahan sebelum mengguris?', ['Garisan hanya betul untuk kedudukan bahan masa diguris', 'Supaya pensel lebih gelap', 'Supaya jurang terbesar jadi sifar'], 'Kalau bahan diluruskan selepas diguris, garisan tak lagi sama dengan dinding.']] },
{ g: 0, t: 'Scribe belah atas', s: 'Siling melendut atas kabinet', pin: [760, 78],
  learn: ['Siling jarang rata. Tengah bilik selalu melendut, atau ada kesan sambungan plaster.', 'Pasang kabinet ikut <b>aras laser</b>, bukan ikut siling. Ruang yang tinggal ditutup dengan filler atas.', 'Mulai sekarang, kompas bukan setakat jurang terbesar. Set kompas ikut <b>jarak bahan perlu bergerak</b> sampai tepi bawahnya kena garis sasaran.', 'Jarak itu mesti sama atau lebih besar daripada jurang terbesar. Kalau tidak, guna bahan yang lebih lebar.'],
  tasks: () => [ceil({ s: plus(belly(9), waves(4)), extra: 6, tilt: 1, help: 1 })],
  quiz: [
   ['Filler atas masih menindih kabinet 18 mm. Jurang terbesar pada siling 12 mm. Set kompas berapa?', ['18 mm', '12 mm', '30 mm'], 'Bahan perlu naik 18 mm untuk kena sasaran, dan 18 lebih besar daripada 12, jadi garisan lengkap.'],
   ['Filler menindih 8 mm sahaja, tetapi jurang terbesar 13 mm. Apa patut dibuat?', ['Guna filler yang lebih lebar', 'Set kompas 8 mm dan teruskan', 'Turunkan kabinet 5 mm sebelah'], 'Dengan 8 mm garisan putus di tempat jurang besar. Bahan perlu cukup lebar supaya tindihnya melebihi 13 mm.'],
   ['Apa rujukan untuk tepi atas deretan kabinet dinding?', ['Garis laser yang aras', 'Titik siling paling tinggi', 'Garisan jubin sedia ada'], 'Siling dan jubin boleh lari. Laser memberi satu garis aras untuk semua kabinet.']] },
{ g: 0, t: 'Kickboard ke lantai', s: 'Toe kick atas lantai beralun', pin: [640, 424],
  learn: ['<b>Kickboard</b> atau toe kick menutup kaki kabinet. Tepi atasnya lurus ikut kabinet, tepi bawah ikut lantai.', 'Letak kickboard atas lantai dan depan kabinet. Ia menindih kabinet sebanyak jarak yang perlu turun.', 'Luncurkan kompas atas lantai dengan pensel tegak di atas jarumnya.', 'Dapur selalu basah. <b>Kedap semua tepi yang dipotong</b>, kemudian silikon nipis di garis lantai.'],
  tasks: () => [floor({ s: plus(waves(8), lean(pick([-1, 1]) * 6)), extra: 5, tilt: 1, help: 1 })],
  quiz: [
   ['Kenapa tepi bawah kickboard yang dipotong perlu dikedap?', ['Teras papan menyerap air dan kembang', 'Supaya kompas mudah meluncur', 'Supaya kickboard lebih berat'], 'Potongan membuka teras MDF, chipboard atau plywood. Air mop masuk dari situ.'],
   ['Kickboard diangkat dengan pelapik di sebelah kiri sahaja supaya tepi atasnya aras. Lepas itu?', ['Guris seluruh panjang dalam kedudukan itu', 'Turunkan semula sebelum guris', 'Guris sebelah kiri sahaja'], 'Aras dulu, tahan, kemudian guris semuanya tanpa menggerakkan bahan.'],
   ['Kickboard panjang 2400 mm ditekan di tengah semasa guris, sampai melentur. Kesannya?', ['Garisan salah kerana bahan bengkok masa diguris', 'Tiada kesan', 'Garisan jadi lebih tepat'], 'Bahan mesti dalam bentuk asalnya. Sokong tanpa paksa.']] },
{ g: 1, t: 'Titik tertinggi lantai', s: 'Aras kabinet bawah dengan kaki laras', pin: [330, 430],
  learn: ['Bukan semua masalah diselesaikan dengan memotong. Untuk kabinet bawah, <b>aras kaki dulu</b>, scribe kickboard kemudian.', 'Pasang laser. Ukur dari garis laser turun ke lantai. <b>Bacaan paling kecil ialah titik lantai paling tinggi.</b>', 'Mula di titik tertinggi dengan tinggi kaki standard, contohnya 100 mm. Tempat lain dipanjangkan ikut beza bacaan.', 'Rumus: <b>kaki = 100 + (bacaan di situ − bacaan paling kecil)</b>.'],
  tasks: () => [legs(), floor({ s: plus(lean(pick([-1, 1]) * 11), waves(5)), extra: 4, tilt: 1 })],
  quiz: [
   ['Bacaan laser ke lantai: 1004, 992, 998. Titik lantai tertinggi?', ['992', '1004', '998'], 'Jarak paling pendek dari laser bermakna lantai paling dekat dengan laser, iaitu paling tinggi.'],
   ['Kaki di titik 992 ialah 100 mm. Kaki di titik 1004?', ['112 mm', '88 mm', '104 mm'], '1004 − 992 = 12. Lantai lebih rendah 12 mm, jadi kaki lebih panjang 12 mm.'],
   ['Kenapa tak mula dari titik terendah?', ['Di titik tinggi, kaki mungkin tak cukup ruang untuk dipendekkan', 'Laser tak sampai ke titik rendah', 'Kickboard tak boleh dipasang'], 'Dari titik tertinggi, kaki lain hanya perlu dipanjangkan. Itu sentiasa boleh dibuat dalam had kaki.']] },
{ g: 1, t: 'Panel sisi lawan skirting', s: 'Gable ke dinding belakang yang ada skirting', pin: [244, 190],
  learn: ['Panel sisi yang nampak (<b>gable</b> atau end panel) mesti rapat ke dinding belakang, termasuk bentuk skirting.', 'Pada bentuk bertingkat, <b>arah kompas sangat penting</b>. Jarum dan pensel mesti kekal pada satu garis mendatar, tak berpusing ikut lekuk.', 'Potong dengan <b>back-bevel</b> 5 hingga 10 darjah: muka depan panjang sedikit, belakang lari. Muka depan yang nampak kena dinding dulu.', 'Kalau boleh, buka skirting di belakang kabinet. Lebih cepat dan lebih bersih.'],
  tasks: () => [wallR({ s: plus(waves(4), step(-1, .14, 13, .0015)), L: 720, extra: 4, piece: 'Gable', target: 'garis depan kabinet', tilt: 1, hold: 1, bevel: 1, surf: 'Dinding + skirting' })],
  quiz: [
   ['Semasa melalui skirting, kompas dipusing ikut bentuk. Kesannya?', ['Garisan lari di bahagian bertingkat', 'Garisan lebih tepat', 'Tiada kesan pada mana-mana bentuk'], 'Panel bergerak lurus ke dinding. Jarak mesti diukur pada arah gerak itu, bukan serenjang dengan permukaan.'],
   ['Apa guna back-bevel?', ['Tepi muka yang nampak kena dinding dulu', 'Panel jadi lebih ringan', 'Skru lebih mudah masuk'], 'Belakang yang dilarikan memberi ruang jika dinding tak rata pada ketebalan panel. Ia juga cepat diketam.'],
   ['Bila back-bevel tak sesuai?', ['Bila tepi potongan itu sendiri akan nampak', 'Bila dinding bergelombang', 'Bila filler dicat'], 'Bevel hanya elok jika bahagian belakang tepi itu tersembunyi.']] },
{ g: 1, t: 'Dinding belakang bengkok', s: 'Kabinet dinding dan pelapik (shim)', pin: [700, 160],
  learn: ['Kalau kabinet dinding diskru terus pada dinding bengkok, carcass <b>terpulas</b>. Pintu lari dan jidar tak sama.', 'Regang benang lurus di depan dinding. Ukur dari benang ke dinding. Bacaan paling kecil ialah bonjol paling tinggi.', 'Kabinet duduk rapat di bonjol itu. Tempat lain diisi <b>shim</b>: <b>shim = bacaan − bacaan paling kecil</b>.', 'Letak shim betul-betul di titik skru, kemudian ketatkan. Celah di hujung deretan yang nampak ditutup dengan panel scribe.'],
  tasks: () => [legs({ base: 0, ref: 40, amp: 14, wall: 1 }), wallR({ s: plus(belly(8), waves(4)), L: 720, extra: 5, piece: 'Panel sisi', target: 'garis depan kabinet', tilt: 1, bevel: 1 })],
  quiz: [
   ['Pintu kabinet tiba-tiba lari selepas skru diketatkan. Punca paling mungkin?', ['Carcass terpulas kerana tiada shim di belakang', 'Engsel terlalu baru', 'Filler terlalu lebar'], 'Longgarkan skru, isi shim di titik skru, dan ketatkan semula.'],
   ['Benang ke dinding: 40, 47, 43 mm. Shim di titik 47?', ['7 mm', '47 mm', '3 mm'], '47 − 40 = 7 mm. Titik 40 ialah bonjol, tak perlu shim.'],
   ['Shim patut diletak di mana?', ['Di titik skru', 'Di antara dua skru', 'Di bucu bawah sahaja'], 'Skru menarik carcass ke dinding tepat di situ, jadi di situlah perlu sokongan.']] },
{ g: 1, t: 'Countertop ke dinding', s: 'Dinding belakang membonjol, jaga overhang', pin: [560, 284],
  learn: ['Letak countertop kasar atas kabinet, rapat ke dinding. Pastikan tepi depan <b>selari</b> dengan muka kabinet.', 'Kira: <b>kompas = overhang sekarang − overhang yang awak nak</b>. Contoh 42 − 20 = 22 mm.', 'Semak 22 itu lebih besar daripada jurang terbesar. Kalau tidak, countertop kasar terlalu cetek.', 'Batu dan quartz tak di-scribe dengan jigsaw. Buat <b>templat</b> selepas kabinet aras dan siap diskru, dan kilang yang potong. Celah kecil ditutup upstand, jubin atau silikon.'],
  tasks: () => [back({ s: plus(belly(pick([-1, 1]) * 9), waves(4)), extra: 8, tilt: 1, over: 20 })],
  quiz: [
   ['Overhang sekarang 45 mm, sasaran 20 mm. Jurang terbesar 14 mm. Set kompas?', ['25 mm', '14 mm', '20 mm'], '45 − 20 = 25 mm, dan 25 melebihi 14. Lepas scribe, overhang jadi tepat 20.'],
   ['Overhang tak sama di kiri dan kanan semasa mengguris. Apa jadi?', ['Tepi depan akan senget dengan muka kabinet', 'Garisan belakang akan putus', 'Countertop retak'], 'Selarikan tepi depan dengan kabinet dulu. Itu macam menegakkan filler.'],
   ['Bila masa terbaik buat templat untuk countertop batu?', ['Selepas kabinet bawah siap aras dan diskru', 'Sebelum kabinet dipasang', 'Semasa kabinet masih di kilang'], 'Kabinet yang bergerak selepas templat akan mengubah ukuran.']] },
{ g: 2, t: 'Penjuru tak 90°', s: 'Countertop di penjuru yang lari', pin: [906, 262],
  learn: ['Uji penjuru dengan <b>3-4-5</b>: 900 mm, 1200 mm, pepenjuru mesti 1500 mm.', 'Pepenjuru lebih panjang: penjuru <b>terbuka</b>. Lebih pendek: penjuru <b>tertutup</b>.', 'Larinya berkadar dengan jarak. Lari 15 mm dalam 900 mm bermakna 10 mm pada 600 mm.', 'Untuk countertop L, scribe setiap kaki pada dindingnya dulu, <b>baru potong sambungan</b>. Potong mitre 45° dari awal akan terbuka jika penjuru lari.'],
  tasks: () => [calc.square(), wallR({ s: plus(lean(pick([-1, 1]) * R(10, 14)), waves(3)), L: 600, extra: 5, piece: 'Hujung countertop', target: 'garis hujung kabinet', surf: 'Dinding sisi', plan: 1, tilt: 1 })],
  quiz: [
   ['Tanda 900 dan 1200, pepenjuru 1488. Penjuru ini?', ['Tertutup, kurang 90°', 'Terbuka, lebih 90°', 'Tepat 90°'], '1488 lebih pendek daripada 1500, jadi dua dinding itu saling merapat.'],
   ['Urutan terbaik untuk countertop L di penjuru lari?', ['Scribe dua kaki ke dinding, baru tentukan sambungan', 'Potong mitre 45° di bengkel, baru scribe', 'Gam sambungan, kemudian paksa masuk'], 'Scribe menggerakkan setiap kaki. Kalau sambungan sudah dipotong, ia akan terbuka.'],
   ['Kabinet penjuru di penjuru tertutup. Perlu jaga apa?', ['Filler cukup supaya laci dan pemegang tak berlaga', 'Kickboard lebih tinggi', 'Pintu lebih tebal'], 'Di penjuru, pemegang dan laci perlu ruang. Kira filler penjuru sebelum pesan kabinet.']] },
{ g: 2, t: 'Antara dua dinding', s: 'Countertop terperangkap kiri dan kanan', pin: [430, 262],
  learn: ['Ukur lebar di <b>depan, tengah dan belakang</b>. Jarang sekali sama.', 'Countertop yang lebih panjang daripada bukaan tak boleh dibaringkan untuk diguris. Guna <b>templat</b> dua keping plywood nipis yang bertindih di tengah.', 'Scribe keping kiri ke dinding kiri dan keping kanan ke dinding kanan. Kemudian cantum templat dengan skru atau gam panas.', 'Pindahkan bentuk templat ke countertop. Back-bevel di hujung membantu semasa menurunkannya ke tempatnya.'],
  tasks: () => [calc.between(), wallL({ s: plus(lean(8), waves(4)), L: 600, extra: 4, piece: 'Templat kiri', target: 'garis tanda', plan: 1, tilt: 1 }), wallR({ s: plus(lean(-9), waves(5)), L: 600, extra: 6, piece: 'Templat kanan', target: 'garis tanda', plan: 1, tilt: 1, bevel: 1 })],
  quiz: [
   ['Kenapa guna templat dua keping untuk ruang antara dua dinding?', ['Panjangnya boleh laras semasa kedua hujung di-scribe', 'Plywood lebih kuat daripada countertop', 'Supaya tak perlu ukur overhang'], 'Selepas dua hujung kena dinding, templat dicantum dan menjadi salinan tepat ruang itu.'],
   ['Ukuran depan 1842, belakang 1849. Awak potong segi empat 1842. Hasilnya?', ['Celah sampai 7 mm di belakang', 'Muat sempurna', 'Tersangkut di belakang'], 'Bentuk sebenar ruang ialah trapezium. Beza 7 mm itu jadi celah.'],
   ['Kedua hujung sudah betul tetapi countertop tersangkut semasa diturunkan. Bantuan terbaik?', ['Back-bevel sedikit di bahagian bawah hujung', 'Potong 10 mm dari satu hujung', 'Ketuk dengan tukul besi'], 'Bevel di bawah memberi ruang, sementara tepi atas kekal rapat.']] },
{ g: 2, t: 'Paip, jubin dan bentuk pelik', s: 'Panel melepasi paip dan tepi jubin', pin: [610, 236],
  learn: ['Untuk tepi jubin, batu atau paip, <b>kompas mesti dipegang searah dengan gerak bahan</b> dan tak berpusing langsung.', 'Jurang besar? Guna <b>blok kayu</b> lurus bersama pensel, atau <b>tick stick</b>: kayu runcing yang ditanda satu demi satu pada papan.', 'Untuk bentuk kecil berulang, guna <b>profile gauge</b>. Untuk paip, tebuk lubang dengan holesaw lebih besar sedikit, dan tutup dengan pipe collar.', 'Panel backsplash: duduk atas countertop yang sudah siap, scribe tepi yang bertemu dinding, dan tinggalkan celah kecil untuk silikon.'],
  tasks: () => [wallL({ s: plus(plus(waves(3), step(.55, 2, 9, .0015)), pipe(R(.24, .34), 17, .035)), L: 900, extra: 4, piece: 'Panel', surf: 'Dinding, paip, jubin', target: 'tepi kabinet', tilt: 1, hold: 1, bevel: 1 })],
  quiz: [
   ['Jurang 70 mm, kompas awak hanya buka 40 mm. Cara lain?', ['Guna blok kayu 70 mm atau tick stick', 'Guris dua kali dengan 35 mm pada garis sama', 'Anggarkan dengan mata'], 'Blok memberi jarak tetap yang besar. Tick stick memindahkan titik demi titik.'],
   ['Panel perlu melepasi paip 32 mm yang keluar dari dinding dan masuk melalui panel. Paling kemas?', ['Tebuk lubang lebih besar sedikit, tutup dengan collar', 'Buat takuk segi empat besar', 'Gerudi lubang tepat 32 mm'], 'Lubang perlu sedikit ruang untuk pemasangan dan gerakan. Collar menutup celah itu.'],
   ['Selepas backsplash dipasang, sambungan dengan countertop patut diisi apa?', ['Silikon, sebab dua bahan bergerak berbeza', 'Grout keras', 'Dibiarkan kosong'], 'Silikon anjal menahan pergerakan dan air. Isian keras akan retak.']] },
{ g: 2, t: 'Kabinet tinggi', s: 'Lantai ke siling, dan cara menegakkannya', pin: [175, 82],
  learn: ['Kabinet tinggi yang ditegakkan dari keadaan baring perlu ruang <b>pepenjuru</b>, bukan tinggi sahaja: √(tinggi² + dalam²).', 'Ukur siling di <b>beberapa titik</b> dan guna yang paling rendah.', 'Kalau tak lepas: asingkan tapak daripada carcass, atau pecahkan kepada kotak bawah dan atas.', 'Tinggalkan ruang di atas, kemudian tutup dengan filler atas yang di-scribe. Jangan cuba buat carcass kena siling.'],
  tasks: () => [calc.tilt(), ceil({ s: plus(step(.4, .62, 8, .0015), waves(6)), L: 1200, extra: 5, tilt: 1, hold: 1, surf: 'Siling + sambungan' })],
  quiz: [
   ['Siling 2400, kabinet 2380 × 600 dalam. Boleh ditegakkan dari baring?', ['Tak, pepenjurunya kira-kira 2454', 'Boleh, ada ruang 20 mm', 'Boleh jika dua orang angkat'], '√(2380² + 600²) ≈ 2454 mm, lebih tinggi daripada siling.'],
   ['Cara biasa supaya almari tinggi boleh masuk?', ['Pasang tapak berasingan, kemudian letak carcass di atasnya', 'Potong siling', 'Kurangkan bilangan rak'], 'Carcass yang lebih pendek mempunyai pepenjuru lebih pendek. Tapak pula mudah diaras dulu.'],
   ['Siling diukur 2412, 2405, 2396. Guna yang mana untuk had tinggi?', ['2396', '2412', 'Purata 2404'], 'Titik paling rendah menentukan sama ada kabinet lepas.']] },
{ g: 3, t: 'Island atas lantai senget', s: 'Gable ke lantai, nampak dari semua sisi', pin: [770, 440],
  learn: ['Island tiada dinding untuk menyorok kesilapan. Aras kotak dulu dengan kaki, dan <b>skru ke lantai</b> pada cleat.', 'Gable berdiri atas lantai dan mesti turun sampai tepi atasnya <b>rata dengan bahagian atas kabinet</b>. Jarak turun itulah bukaan kompas.', 'Scribe setiap gable di tempatnya sendiri. Lantai di kiri dan kanan tak sama, jadi <b>tandakan kiri dan kanan</b>.', 'Lapisan melamin mudah sumbing. Gores garisan dengan pisau, guna bilah gigi halus, dan potong dari muka yang betul untuk arah gigi bilah itu.'],
  tasks: () => [legs({ amp: 24 }), floor({ s: plus(lean(R(13, 17)), waves(5)), L: 900, extra: 6, piece: 'Gable island', target: 'garis atas kabinet', tilt: 1, bevel: 1 })],
  quiz: [
   ['Gable menonjol 16 mm lebih tinggi daripada kabinet. Jurang terbesar di lantai 12 mm. Kompas?', ['16 mm', '12 mm', '28 mm'], 'Gable perlu turun 16 mm supaya rata di atas.'],
   ['Bilah jigsaw biasa memotong semasa naik. Untuk elak sumbing pada muka melamin yang nampak?', ['Potong dengan muka baik di bawah, atau guna bilah reverse', 'Potong dengan muka baik di atas', 'Laju maksimum tanpa pita'], 'Gigi yang memotong ke atas menyumbingkan muka atas. Terbalikkan panel atau bilah. Ingat, garisan perlu dipindahkan jika panel dibalikkan.'],
   ['Panel dibalikkan sebelum digaris semula. Risiko utama?', ['Bentuk jadi cermin dan salah sisi', 'Panel jadi pendek', 'Bevel hilang sendiri'], 'Tandakan muka, atas, dan arah pada setiap bahan sebelum memotong.']] },
{ g: 3, t: 'Siling cerun', s: 'Bawah tangga atau siling yang jatuh', pin: [300, 78],
  learn: ['Cerun dikira dengan <b>nisbah</b>: jatuh setiap mm sama sepanjang siling lurus.', 'Ukur tinggi di dua hujung, kira tinggi di setiap sempadan kabinet, dan potong kasar ikut <b>sisi yang paling tinggi</b>.', 'Cerun yang nampak lurus masih ada gelombang. Kiraan untuk potong kasar, scribe untuk muat akhir.', 'Kadang-kadang lebih elok <b>jangan scribe</b>: tinggalkan shadow gap sekata 10 hingga 15 mm. Mata tak nampak beza kecil bila ada celah gelap yang disengajakan.'],
  tasks: () => [calc.slope(), ceil({ s: plus(lean(pick([-1, 1]) * R(17, 21)), waves(5)), L: 600, extra: 5, tilt: 1, bevel: 1, surf: 'Siling cerun' })],
  quiz: [
   ['Siling jatuh 90 mm dalam 1800 mm. Jatuh dalam 600 mm?', ['30 mm', '45 mm', '90 mm'], '90 × 600 ÷ 1800 = 30 mm.'],
   ['Bila shadow gap lebih sesuai daripada scribe?', ['Bila reka bentuk mahukan celah gelap yang disengajakan', 'Bila celah berubah 5 hingga 40 mm', 'Bila tiada sesiapa akan nampak'], 'Shadow gap menyorok beza kecil. Kalau dinding lari teruk, celah itu sendiri nampak tirus.'],
   ['Kenapa masih perlu scribe selepas kira cerun dengan tepat?', ['Permukaan sebenar masih bergelombang', 'Kiraan nisbah selalu salah', 'Supaya panel lebih pendek'], 'Nisbah beri garis lurus. Plaster jarang lurus.']] },
{ g: 3, t: 'Projek penuh', s: 'Almari dinding ke dinding, lantai ke siling', pin: [60, 440],
  learn: ['Urutan kerja: <b>ukur bukaan → aras tapak → pasang dan skru carcass → filler kiri dan kanan → filler atas → kickboard</b>.', 'Saiz carcass ikut titik <b>tersempit dan terendah</b>. Filler ambil semua kesilapan rumah.', 'Filler tepi mesti cukup lebar supaya pintu dan laci boleh buka penuh tanpa langgar dinding. Semak engsel dan pemegang.', 'Tiada petunjuk jurang terbesar di sini. Ukur sendiri di seluruh panjang.'],
  tasks: () => [calc.alcove(), legs({ amp: 22 }), wallL({ s: plus(lean(9), waves(7)), extra: 5, tilt: 1, hold: 1, bevel: 1 }), wallR({ s: plus(plus(lean(-6), waves(6)), step(-1, .1, 11, .0015)), extra: 5, tilt: 1, hold: 1, bevel: 1, surf: 'Dinding + skirting' }), ceil({ s: plus(belly(-10), waves(5)), extra: 7, tilt: 1, hold: 1, bevel: 1 }), floor({ s: plus(lean(10), waves(5)), extra: 4, tilt: 1 })],
  quiz: [
   ['Urutan betul untuk almari dinding ke dinding?', ['Aras tapak, skru carcass, filler tepi, filler atas, kickboard', 'Filler tepi, carcass, tapak, kickboard', 'Kickboard, filler atas, carcass, tapak'], 'Filler dan kickboard mengikut kabinet, jadi kabinet mesti sudah tetap.'],
   ['Pintu paling tepi langgar dinding bila dibuka. Apa yang tersilap?', ['Filler tepi terlalu nipis', 'Filler atas terlalu tinggi', 'Kompas dibuka terlalu besar sahaja'], 'Lebar filler ditentukan oleh bukaan pintu, laci dan pemegang, bukan setakat menutup celah.'],
   ['Filler siap rapat tetapi ada celah 1 mm di beberapa tempat pada dinding cat. Kemasan?', ['Garis nipis sealant atau caulk yang boleh dicat', 'Potong filler baru dengan kompas lebih besar', 'Ketuk filler sampai rapat'], 'Celah sekecil itu normal. Sealant ialah kemasan akhir, bukan pengganti scribe.']] }
];
const EXTRA = [
 ['Selepas scribe, filler rapat di satu titik dan renggang 3 mm di tempat lain. Tindakan pertama?', ['Tanda titik yang kena dan ketam di situ', 'Tekan filler lebih kuat', 'Terus guna silikon'], 'Satu titik yang tinggi menahan seluruh bahan. Buang sedikit di titik itu, cuba lagi.'],
 ['Pensel tumpul dan tebal 2 mm semasa scribe. Kesannya?', ['Tak pasti tepi garisan mana yang betul', 'Garisan lebih tepat', 'Kompas perlu dibuka 2 mm lebih'], 'Guna pensel tajam. Pada melamin gelap, lekat masking tape dulu supaya garisan nampak.'],
 ['Skru kompas longgar dan bukaannya berubah di tengah jalan. Tindakan?', ['Padam, set semula, guris dari mula', 'Sambung sahaja', 'Ambil purata dua garisan'], 'Satu garisan mesti dibuat dengan satu bukaan. Kalau bercampur, bentuknya salah.'],
 ['Countertop kayu solid di-scribe rapat. Apa lagi perlu diambil kira?', ['Kayu kembang dan kecut, jadi pengikat perlu boleh bergerak', 'Kayu tak pernah bergerak', 'Kayu mesti digam ke dinding'], 'Kayu solid berubah lebar mengikut kelembapan. Guna lubang slot atau klip.']
];
