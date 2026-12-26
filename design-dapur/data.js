// Kandungan tahap. Dalam setiap soalan, pilihan pertama ialah jawapan betul (dikocok semasa main). Semua ukuran dalam mm.
const RI = (a, b) => Math.round(a + Math.random() * (b - a)), pick = a => a[Math.floor(Math.random() * a.length)];

/* ---------- Peraturan yang dipakai oleh semua tugasan ---------- */
const RULE = {
  top: h => Math.round((h / 2 + 50) / 5) * 5, topTol: 30,   // tinggi table top = separuh tinggi badan + 50
  elbow: h => Math.round(h * .63), shoulder: h => Math.round(h * .82), reach: h => Math.round(h * 1.15 / 5) * 5,
  gap: [500, 600], hood: [650, 750], kick: [100, 150],
  oven: h => [Math.round(h * .45 / 10) * 10, Math.round(h * .6 / 10) * 10], micro: h => [800, Math.round(h * .77 / 10) * 10],
  leg: [1200, 2700], tri: [4000, 7900], prep: 900, sink2: 450, hob: [400, 300], fridge: 400,
  filler: [30, 80], leaf: [300, 450], pull: [150, 300], maxW: 900,
  air: 45, waste: 90, sheet: [2440, 1220], trim: 10, kerf: 4, t: 16, topT: 20, base: 100
};
const PEOPLE = [['Mak Teh', 1480], ['Kak Lina', 1520], ['Farid', 1700, 1], ['Abang Zul', 1760, 1], ['Aina', 1500], ['Cikgu Hafiz', 1730, 1]];
const who = () => { const [n, h, m] = pick(PEOPLE); return { n, h, m }; };

/* ---------- Pembina tugasan ---------- */
const ergo = o => ({ type: 'ergo', name: 'Laras tinggi', client: who(), ...o });
const plan = o => ({ type: 'plan', name: 'Susun pelan', ...o });
const LAY = {
  I: { vb: [4500, 2100], room: [0, 0, 4500, 2100], segs: [{ o: [0, 0], d: [1, 0], n: [0, 1], len: 4500 }] },
  L: { vb: [3700, 2900], room: [0, 0, 3700, 2900], segs: [{ o: [0, 0], d: [1, 0], n: [0, 1], len: 3700, c0: 1 }, { o: [0, 0], d: [0, 1], n: [1, 0], len: 2700, c0: 1 }] },
  U: { vb: [3200, 2900], room: [0, 0, 3200, 2900], segs: [{ o: [0, 0], d: [1, 0], n: [0, 1], len: 3200, c0: 1, c1: 1 }, { o: [0, 0], d: [0, 1], n: [1, 0], len: 2700, c0: 1 }, { o: [3200, 0], d: [0, 1], n: [-1, 0], len: 2700, c0: 1 }] },
  G: { vb: [3600, 2900], aisle: 1, segs: [{ o: [0, 0], d: [1, 0], n: [0, 1], len: 3600 }, { o: [0, 0], d: [1, 0], n: [0, -1], len: 3600, face: 1 }] },
  P: { vb: [4400, 3400], aisle: 1, segs: [{ o: [0, 0], d: [1, 0], n: [0, 1], len: 4400 }, { o: [900, 0], d: [1, 0], n: [0, -1], len: 2600, face: 1, dep: 900, island: 1 }] }
};
// W dikira daripada satu jawapan yang sah, jadi tugasan sentiasa boleh diselesaikan
const TYPES = { pintu1: 'Satu pintu', pintu2: 'Dua pintu', laci: 'Laci', tarik: 'Rak tarik', sinki: 'Sinki', dapur: 'Dapur' };
const split = (sol, o = {}) => {
  const walls = o.walls || 2, rest = walls * RI(35, 72) + RI(0, 1), W = sol.reduce((a, m) => a + m[1], 0) + rest;
  let x = rest / walls, pipe = 0; for (const [t, w] of sol) { if (t === 'sinki') pipe = Math.round((x + w / 2) / 10) * 10 + pick([-60, 0, 80]); x += w; }
  return { type: 'split', name: 'Bahagi kabinet', W, walls, pipe, sol: sol.map(([t, w]) => ({ t, w })), start: [{ t: 'sinki', w: 800 }, { t: 'dapur', w: 800 }], kinds: 4, sep: 600, ...o };
};
const SI = { sudu: ['Sudu garfu', 50], alat: ['Senduk dan alat', 80], rempah: ['Botol rempah pendek', 90], bekas: ['Bekas makanan', 125], pinggan: ['Pinggan dan mangkuk', 160], kuali: ['Kuali dan periuk sederhana', 205], sup: ['Periuk sup besar', 275] };
const stack = (sol, o = {}) => ({ type: 'stack', name: 'Bahagi laci', F: 720, items: sol.map(x => x[0]), sol, ...o });
const nest = o => ({ type: 'nest', name: 'Jimat papan', client: who(), mods: [600, 800, 900, 450], ...o });
const zone = (items, o = {}) => ({ type: 'zone', name: 'Simpan barang', items, ...o });

/* ---------- Tempat simpan: [huruf, nama, x, bawah, lebar, tinggi] ---------- */
const SLOTS = {
  ps: ['A', 'Pantri, rak paling atas', 700, 1850, 500, 400], pt: ['B', 'Pantri, paras tengah', 700, 750, 500, 1090], pb: ['C', 'Pantri, bawah', 700, 100, 500, 640],
  ua2: ['D', 'Atas sinki, rak tinggi', 1200, 1850, 800, 400], ua1: ['E', 'Atas sinki, rak bawah', 1200, 1430, 800, 410],
  up2: ['F', 'Atas meja sediaan, rak tinggi', 2000, 1850, 700, 400], up1: ['G', 'Atas meja sediaan, rak bawah', 2000, 1430, 700, 410],
  sk: ['H', 'Bawah sinki', 1200, 100, 800, 740], l1: ['J', 'Laci atas meja sediaan', 2000, 660, 700, 180], l2: ['K', 'Laci bawah meja sediaan', 2000, 100, 700, 550],
  d1: ['M', 'Laci dalam bawah dapur', 2700, 100, 800, 740], b1: ['N', 'Rak tarik tepi dapur', 3500, 100, 300, 740]
};
// [nama, tempat sesuai, sebab, tempat sesuai kalau ada anak kecil, sebab]
const ITEMS = {
  pinggan: ['Pinggan harian', 'ua1 l2', 'Dekat sinki supaya siap basuh terus simpan, dan pada paras yang tak perlu menjengket.'],
  gelas: ['Gelas harian', 'ua1 up1', 'Ringan dan dipakai selalu: rak bawah kabinet atas, dekat sinki.'],
  sudu: ['Sudu garfu', 'l1', 'Barang kecil perlu laci cetek paling atas. Dalam laci dalam, semuanya bertindih.'],
  pisau: ['Pisau', 'l1', 'Dekat meja sediaan, dalam laci atas dengan pembahagi.', 'up1 up2', 'Ada anak kecil: naikkan pisau keluar dari capaian mereka, tapi masih dekat meja sediaan.'],
  periuk: ['Periuk besar', 'd1', 'Berat dan dipakai di dapur: laci dalam di bawah dapur, tak perlu angkat tinggi.'],
  kuali: ['Kuali', 'd1', 'Simpan di tempat guna. Laci dalam lebih mudah daripada rak dalam kabinet pintu.'],
  minyak: ['Minyak masak dan kicap', 'b1', 'Botol tinggi sesuai rak tarik sebelah dapur, sekali tarik nampak semua.'],
  beras: ['Beras 10 kg', 'pb', 'Berat, jadi letak rendah dalam zon simpanan makanan.'],
  tin: ['Makanan tin', 'pt', 'Zon simpanan makanan, pada paras mata supaya label dan tarikh luput nampak.'],
  kuih: ['Bekas kuih raya', 'ps ua2 up2', 'Ringan dan setahun sekali: tempat paling tinggi, supaya paras selesa kekal untuk barang harian.'],
  cawan: ['Set cawan tetamu', 'ps ua2 up2', 'Jarang dipakai, jadi boleh duduk di rak tinggi.'],
  cuci: ['Bahan pencuci', 'sk', 'Dekat sinki dan jauh dari makanan.', 'ua2', 'Ada anak kecil: bahan kimia mesti tinggi dan berkunci, masih di zon sinki dan jauh dari makanan.'],
  sampah: ['Tong sampah', 'sk', 'Kebanyakan sisa datang dari sinki dan meja sediaan.'],
  papan: ['Papan pemotong', 'l1 l2', 'Simpan di zon sediaan, tempat ia dipakai.'],
  adun: ['Mangkuk adunan', 'l2 up1', 'Zon sediaan, dalam ruang yang cukup tinggi.'],
  blender: ['Blender', 'l2 pt', 'Agak berat: jangan di atas kepala. Paras pinggang atau laci dalam paling selamat.']
};

/* ---------- Kiraan ---------- */
const calc = {
  pintu() { const W = pick([700, 800, 900]), H = pick([700, 720, 750]); return { type: 'calc', name: 'Saiz pintu', fig: 'pintu', v: { W, H }, qs: [
    { q: `Carcass lebar ${W}, dua pintu jenis tutup penuh. Setiap pintu ditolak 3 mm daripada ruangnya untuk jarak. Berapa lebar satu pintu?`, a: W / 2 - 3, w: `${W} ÷ 2 = ${W / 2}, tolak 3 = ${W / 2 - 3} mm.` },
    { q: `Tinggi carcass ${H}. Tolak 3 mm juga pada tinggi. Berapa tinggi pintu?`, a: H - 3, w: `${H} − 3 = ${H - 3} mm.` },
    { q: `Pelanggan nak tukar kepada satu pintu sahaja selebar ${W - 3} mm. Nasihat awak?`, o: ['Jangan. Pintu selebar itu berat, engsel cepat jatuh dan hayunannya makan laluan', 'Boleh, asal guna engsel soft close', 'Boleh, sebab jimat satu pemegang'], w: 'Satu pintu selesa pada lebar 300 hingga 450 mm. Lebih daripada 600 mm, pecahkan kepada dua atau tukar jadi laci.' }] }; },
  engsel() { const h = pick([1300, 1500, 1800, 1900, 2150, 2300]), n = h <= 1600 ? 3 : h <= 2000 ? 4 : 5; return { type: 'calc', name: 'Engsel dan pintu tinggi', fig: 'tinggi', v: { h, n }, qs: [
    { q: `Pintu setinggi ${h} mm, lebar 450 mm. Berapa engsel?`, a: n, u: 'engsel', w: `Panduan biasa: sampai 900 mm 2 engsel, sampai 1600 mm 3, sampai 2000 mm 4, sampai 2400 mm 5. Pintu berat atau lebar perlu lebih.` },
    { q: 'Kenapa pintu setinggi ini selalu dipecah dua atau dipasang alat pelurus?', o: ['Papan panjang mudah melengkung', 'Supaya pemegang nampak lebih cantik', 'Sebab engsel tak dijual untuk pintu tinggi'], w: 'Papan nipis yang panjang boleh melengkung beberapa mm, dan celah pintu nampak lari.' }] }; },
  laci() { const W = pick([500, 600, 800, 900]); return { type: 'calc', name: 'Kotak laci', fig: 'laci', v: { W }, qs: [
    { q: `Carcass luar ${W} mm, papan 16 mm. Berapa bukaan dalam?`, a: W - 32, w: `${W} − 16 − 16 = ${W - 32} mm.` },
    { q: 'Rel sisi bebola perlu 13 mm setiap sebelah. Berapa lebar luar kotak laci?', a: W - 58, w: `${W - 32} − 13 − 13 = ${W - 58} mm. Rel bawah (undermount) lain kiraannya, ikut helaian data pengeluar.` },
    { q: 'Dalam carcass 560 mm. Rel panjang berapa paling sesuai?', o: ['500 mm', '600 mm', '350 mm'], w: 'Rel 500 mm muat dan masih ada ruang di belakang. 600 mm tak muat, 350 mm membazir isi laci.' }] }; },
  muka() { const n = pick([3, 4]), H = 720; return { type: 'calc', name: 'Muka laci', fig: 'muka', v: { n, H }, qs: [
    { q: `Carcass tinggi ${H}, ${n} laci sama tinggi, jarak 3 mm bagi setiap muka. Berapa tinggi satu muka?`, a: H / n - 3, w: `${H} ÷ ${n} = ${H / n}, tolak 3 = ${H / n - 3} mm.` },
    { q: `Laci atas ditetapkan 140 mm dan dua laci bawah sama tinggi. Berapa tinggi setiap laci bawah?`, a: (H - 9 - 140) / 2, tol: .6, w: `Tiga muka, tiga jarak: ${H} − 9 = ${H - 9}. Tolak 140 = ${H - 149}. Bahagi dua = ${(H - 149) / 2} mm.` }] }; },
  penjuru() { const f = pick([40, 50, 60]), d = pick([400, 450]); return { type: 'calc', name: 'Kabinet penjuru', fig: 'penjuru', v: { f, d }, qs: [
    { q: 'Kabinet dinding sebelah: carcass 560 mm dan pintu 20 mm. Berapa jauh mukanya dari dinding penjuru?', a: 580, w: '560 + 20 = 580 mm. Bahagian ini tertutup, tak boleh dibuka.' },
    { q: `Tambah filler ${f} mm supaya pemegang tak berlaga, dan bukaan pintu ${d} mm. Berapa panjang minimum kabinet penjuru ini dari dinding?`, a: 580 + f + d, w: `580 + ${f} + ${d} = ${580 + f + d} mm.` },
    { q: 'Apa jadi kalau filler di penjuru ditinggalkan?', o: ['Pemegang atau laci berlaga dengan kabinet sebelah', 'Table top jadi terlalu berat', 'Kabinet tak boleh diskru ke dinding'], w: 'Laci pada satu sisi mesti keluar melepasi pintu dan pemegang di sisi satu lagi.' }] }; },
  laluan() { const a = pick([950, 1000, 1050, 1100]); return { type: 'calc', name: 'Pintu dan laluan', fig: 'laluan', v: { a }, qs: [
    { q: `Laluan antara dua barisan kabinet ${a} mm. Pintu oven yang dibuka menjulur 550 mm. Berapa baki laluan?`, a: a - 550, w: `${a} − 550 = ${a - 550} mm. Orang perlu lebih kurang 600 mm untuk lalu dengan selesa.` },
    { q: 'Laci keluar 500 mm dan orang yang berdiri di depannya perlu 550 mm. Berapa laluan minimum?', a: 1050, w: '500 + 550 = 1050 mm. Sebab itulah 1050 mm jadi minimum untuk seorang tukang masak.' }] }; },
  peti() { const w = pick([600, 700, 830, 910]), g = pick([20, 30]); return { type: 'calc', name: 'Ruang peti sejuk', fig: 'peti', v: { w, g }, qs: [
    { q: `Peti sejuk lebar ${w} mm. Manual minta ${g} mm pengudaraan setiap sisi. Berapa lebar bukaan?`, a: w + 2 * g, w: `${w} + ${g} + ${g} = ${w + 2 * g} mm.` },
    { q: 'Peti sejuk diletak rapat ke dinding sisi. Apa risikonya?', o: ['Pintu tak buka habis, laci dalam peti tak boleh ditarik', 'Peti sejuk jadi terlalu sejuk', 'Tiada risiko kalau ada pengudaraan atas'], w: 'Banyak peti sejuk perlu pintunya buka lebih 90° untuk menarik laci. Beri filler atau panel di sisi dinding.' }] }; }
};

/* ---------- Tahap ---------- */
const GROUPS = [['Asas', 'Badan manusia dulu, kabinet kemudian. Tinggi, capaian dan pergerakan.'], ['Sederhana', 'Bahagi dinding jadi kabinet, pintu dan laci yang masuk akal.'], ['Mahir', 'Susunan barang, penjuru, kabinet tinggi dan island.'], ['Pakar', 'Design yang sedap diguna dan murah dibuat, dalam satu lukisan yang sama.']];
const LV = [
{ g: 0, t: 'Tinggi ikut tuan rumah', s: 'Table top yang tak buat pinggang sakit',
  learn: ['Peraturan cepat: <b>tinggi table top = separuh tinggi badan + 50 mm</b>. Orang 1600 mm dapat 850 mm.', 'Sebabnya siku. Tangan bekerja paling selesa <b>100 hingga 150 mm di bawah siku</b>. Rendah sangat, pinggang bongkok. Tinggi sangat, bahu terangkat.', 'Kerja menekan seperti menguli doh selesa rendah sedikit. Sinki selesa tinggi sedikit, sebab tangan bekerja di dasar sinki.', 'Ruang kaki (kickboard) <b>100 hingga 150 mm</b> tinggi dan 50 hingga 75 mm ke dalam, supaya badan boleh berdiri rapat.', 'Ukur orang yang <b>paling selalu memasak</b>, dan ukur dengan selipar rumahnya.'],
  tasks: () => { const a = who(); let b; do b = who(); while (b.n === a.n); return [ergo({ name: 'Pelanggan 1', client: a, ctl: ['top'] }), ergo({ name: 'Pelanggan 2', client: b, ctl: ['top', 'kick'] })]; },
  quiz: [
   ['Pelanggan setinggi 1700 mm. Tinggi table top yang sesuai?', ['900 mm', '800 mm', '1000 mm'], '1700 ÷ 2 + 50 = 900 mm.'],
   ['Kenapa kickboard dimasukkan ke dalam 50 hingga 75 mm?', ['Supaya jari kaki ada ruang dan badan boleh rapat ke table top', 'Supaya kabinet nampak terapung', 'Supaya jimat papan pintu'], 'Tanpa ruang kaki, orang berdiri jauh dan terpaksa membongkok ke depan.'],
   ['Suami 1780 mm, isteri 1550 mm. Isteri memasak setiap hari, suami sebulan sekali. Ikut siapa?', ['Isteri, sebab dia pengguna utama', 'Suami, sebab dia lebih tinggi', 'Purata kedua-duanya'], 'Purata menghasilkan dapur yang tak selesa untuk dua-dua. Ikut pengguna utama.'],
   ['Kerja mana yang patut dibuat pada permukaan lebih rendah?', ['Menguli doh', 'Membasuh pinggan', 'Membaca resipi'], 'Menguli perlukan berat badan menekan ke bawah.']] },
{ g: 0, t: 'Zon capaian tangan', s: 'Kabinet atas dan hood pada paras betul',
  learn: ['Jarak table top ke bawah kabinet atas: <b>500 hingga 600 mm</b>. Kurang, pandangan terlindung. Lebih, rak tak sampai.', 'Had capaian selesa merentas table top, anggaran kasar: <b>1.15 × tinggi badan</b>. Orang rendah perlu jarak yang lebih kecil dalam julat itu.', 'Hood atas dapur gas: <b>650 hingga 750 mm</b> dari permukaan dapur. Manual hood sentiasa mengatasi angka ini.', 'Kabinet atas dalamnya 300 hingga 350 mm, bukan 600, supaya dahi tak terhantuk dan table top nampak.', 'Barang harian duduk antara <b>lutut dan bahu</b>. Atas bahu untuk barang ringan dan jarang guna.'],
  tasks: () => [ergo({ name: 'Kabinet atas', ctl: ['top', 'gap'] }), ergo({ name: 'Hood', ctl: ['top', 'hood'], hood: 1 }), zone(['pinggan', 'sudu', 'periuk', 'beras', 'kuih'])],
  quiz: [
   ['Jarak biasa table top ke bawah kabinet atas?', ['500 hingga 600 mm', '300 hingga 400 mm', '750 hingga 900 mm'], 'Cukup untuk blender dan pandangan, tapi rak bawah masih sampai.'],
   ['Kenapa kabinet atas tak dibuat sedalam kabinet bawah?', ['Kepala akan terhantuk dan table top terlindung', 'Dinding tak boleh tahan berat', 'Papan tak dijual selebar itu'], 'Dalam 300 hingga 350 mm sudah muat pinggan makan biasa.'],
   ['Manual hood minta 700 mm, tapi rumah lain awak pasang 650 mm. Ikut yang mana?', ['Manual hood ini', '650 mm sebab biasa buat', 'Mana-mana, sama sahaja'], 'Jarak hood berkait keselamatan api dan waranti. Manual menang.'],
   ['Di mana periuk besar yang berat patut disimpan?', ['Rendah, dalam laci dalam', 'Rak paling atas', 'Atas peti sejuk'], 'Mengangkat berat dari atas bahu berisiko jatuh dan mencederakan.']] },
{ g: 0, t: 'Segi tiga kerja', s: 'Sinki, dapur dan peti sejuk',
  learn: ['Sambungkan <b>sinki, dapur dan peti sejuk</b>. Setiap sisi <b>1200 hingga 2700 mm</b>, jumlah <b>4000 hingga 7900 mm</b>.', 'Terlalu rapat, tiada ruang sediaan. Terlalu jauh, awak berjalan seharian.', 'Turutan kerja: ambil, <b>basuh, sedia, masak</b>, hidang. Jadi sinki biasanya di tengah.', 'Jangan letak dapur bawah tingkap: angin ganggu api, langsir berisiko terbakar dan hood tiada tempat.', 'Sinki elok dekat paip dan salur keluar yang sedia ada. Pindah jauh bermakna kos dan cerun paip.'],
  tasks: () => [plan({ lay: 'L', want: ['tri', 'win'], win: { seg: 0, a: 1500, b: 2700 }, name: 'Dapur L' }), plan({ lay: 'U', want: ['tri', 'win', 'pipe'], win: { seg: 0, a: 1000, b: 2200 }, pipe: { seg: 0, s: 1600 }, name: 'Dapur U' })],
  quiz: [
   ['Sisi segi tiga dari sinki ke dapur hanya 700 mm. Apa masalahnya?', ['Tiada ruang sediaan antara keduanya', 'Terlalu jauh untuk berjalan', 'Tiada masalah'], 'Kurang daripada 1200 mm, percikan air dan kerja memotong berebut tempat.'],
   ['Turutan kerja yang paling lancar?', ['Peti sejuk, sinki, meja sediaan, dapur', 'Dapur, peti sejuk, sinki, meja sediaan', 'Sinki, dapur, peti sejuk, meja sediaan'], 'Barang bergerak sehala: ambil, basuh, potong, masak.'],
   ['Kenapa dapur gas tak sesuai bawah tingkap?', ['Angin ganggu api, langsir berisiko dan hood susah dipasang', 'Cahaya terlalu terang', 'Gas cepat habis semasa hujan'], 'Tempat bawah tingkap lebih sesuai untuk sinki.']] },
{ g: 0, t: 'Laluan dan bukaan pintu', s: 'Orang mesti boleh lalu semasa pintu terbuka',
  learn: ['Laluan antara dua barisan: seorang tukang masak <b>1050 hingga 1200 mm</b>, dua orang <b>1200 hingga 1400 mm</b>.', 'Kira <b>pintu dan laci yang terbuka</b>, bukan kabinet tertutup.', 'Laci tarik penuh menjulur lebih kurang 500 mm, dan orang perlukan 550 mm lagi untuk berdiri di depannya.', 'Terlalu luas pun tak bagus. Lebih 1400 mm, setiap pusingan jadi dua tiga langkah.', 'Jangan letak dua pintu besar bertentangan tepat, contohnya oven dan peti sejuk.'],
  tasks: () => [calc.laluan(), plan({ lay: 'G', want: ['aisle', 'tri', 'over'], cooks: 1, name: 'Dapur dua barisan' })],
  quiz: [
   ['Suami isteri selalu memasak bersama. Laluan yang sesuai?', ['1200 hingga 1400 mm', '900 hingga 1000 mm', '1800 hingga 2000 mm'], 'Dua orang perlu berselisih tanpa salah seorang mengalah.'],
   ['Laluan 900 mm dengan laci di kedua-dua belah. Kesannya?', ['Badan tak cukup ruang di depan laci yang terbuka', 'Tiada kesan', 'Laci tak boleh pakai rel soft close'], '900 − 500 = 400 mm sahaja untuk berdiri.'],
   ['Laluan utama rumah merentas tengah segi tiga kerja. Patut?', ['Elakkan, orang lalu akan berlaga dengan orang membawa benda panas', 'Bagus, dapur jadi meriah', 'Tak penting'], 'Lencongkan laluan ke luar segi tiga.']] },
{ g: 1, t: 'Ruang mendarat', s: 'Tempat letak barang di tepi setiap alat',
  learn: ['Setiap alat perlu permukaan di sebelahnya untuk <b>mendaratkan</b> barang.', 'Sinki: satu sisi <b>900 mm</b> untuk sediaan, sisi lain sekurang-kurangnya <b>450 mm</b>.', 'Dapur: <b>400 mm</b> satu sisi dan <b>300 mm</b> sisi lain. Pemegang kuali tak patut terkeluar ke laluan atau kena dinding.', 'Peti sejuk: <b>400 mm</b> di sekurang-kurangnya satu sisi, tempat turunkan barang pasar.', 'Kalau terpaksa korbankan sesuatu, <b>jangan korbankan 900 mm sediaan</b>. Di situlah masa paling banyak dihabiskan.'],
  tasks: () => [plan({ lay: 'I', want: ['order', 'prep', 'sink', 'hob', 'fridge'], name: 'Dapur satu dinding' }), plan({ lay: 'L', want: ['tri', 'prep', 'sink', 'hob', 'fridge', 'win'], win: { seg: 0, a: 1400, b: 2500 }, name: 'Dapur L' })],
  quiz: [
   ['Di mana permukaan paling panjang patut berada?', ['Antara sinki dan dapur', 'Sebelah peti sejuk', 'Atas mesin basuh'], 'Kerja memotong berlaku antara basuh dan masak.'],
   ['Dapur diletak rapat ke dinding sisi. Masalah utama?', ['Pemegang kuali kena dinding dan dinding panas serta berminyak', 'Dapur susah dihidupkan', 'Tiada masalah kalau dinding bertile'], 'Beri sekurang-kurangnya 300 mm.'],
   ['Peti sejuk tiada permukaan di sebelah. Apa yang jadi?', ['Barang pasar diletak atas lantai atau dibawa jauh', 'Peti sejuk cepat rosak', 'Pintunya tak boleh dibuka'], '400 mm sudah cukup untuk satu beg barang.']] },
{ g: 1, t: 'Bahagi satu dinding', s: 'Dari ukuran dinding jadi barisan kabinet',
  learn: ['Mula dengan yang <b>tak boleh bergerak</b>: sinki ikut paip, dapur ikut hood. Baki baru dibahagi.', 'Simpan <b>filler 30 hingga 80 mm</b> di setiap hujung yang kena dinding. Dinding tak lurus, dan pintu perlu ruang buka.', 'Guna lebar standard gandaan 50: 300, 400, 450, 600, 800, 900. Baki ganjil masuk ke filler, bukan ke kabinet.', 'Jangan lebih <b>900 mm</b> satu carcass. Rak 16 mm yang lebih panjang akan melendut.', '<b>Laci sebelah dapur</b> atau sebelah meja sediaan, bukan jauh di hujung.'],
  tasks: () => [split([['laci', 600], ['sinki', 800], ['pintu2', 600], ['dapur', 800], ['laci', 600]], { name: 'Dinding pertama' }), split([['pintu1', 400], ['sinki', 900], ['laci', 800], ['dapur', 900], ['pintu1', 400]], { name: 'Dinding kedua' })],
  quiz: [
   ['Dinding 3630 mm. Kenapa tak buat jumlah carcass tepat 3630?', ['Dinding tak lurus, kabinet tak akan masuk dan pintu hujung tersekat', 'Papan tak cukup panjang', 'Supaya nampak lebih kecil'], 'Tinggalkan filler di hujung dan scribe di tapak.'],
   ['Apa yang ditetapkan dulu dalam pembahagian?', ['Sinki dan dapur', 'Warna pintu', 'Kabinet paling hujung'], 'Paip, gas dan hood mengikat kedudukan.'],
   ['Baki 37 mm selepas semua kabinet standard disusun. Letak di mana?', ['Dalam filler', 'Lebarkan satu kabinet jadi 637 mm', 'Biar terbuka'], 'Satu saiz ganjil bermakna satu set potongan, pintu dan rak yang lain daripada yang lain.']] },
{ g: 1, t: 'Pintu yang selesa', s: 'Lebar daun, engsel dan jarak celah',
  learn: ['Satu daun pintu selesa pada <b>300 hingga 450 mm</b>. Kurang, bukaan sempit. Lebih, pintu berat dan hayunannya makan laluan.', 'Kabinet 600 ke atas: <b>dua pintu</b>. Kabinet 800 jadi dua daun 397 mm.', 'Jarak celah biasa 3 mm. Tolak <b>3 mm</b> daripada ruang setiap muka, lebar dan tinggi.', 'Engsel: sampai 900 mm tinggi 2, sampai 1600 mm 3, sampai 2000 mm 4, sampai 2400 mm 5.', 'Arah bukaan: pintu dibuka <b>menjauhi</b> tempat orang berdiri bekerja. Bawah table top, laci selalunya mengalahkan pintu.'],
  tasks: () => [calc.pintu(), calc.engsel(), split([['pintu1', 450], ['sinki', 900], ['laci', 600], ['dapur', 900], ['tarik', 300]], { name: 'Pintu ikut lebar' })],
  quiz: [
   ['Kabinet 600 mm patut dapat pintu macam mana?', ['Dua daun 297 mm, atau tukar jadi laci', 'Satu daun 597 mm', 'Tiga daun 197 mm'], 'Satu daun 597 masih dibuat orang, tapi hayunannya besar dan engsel menanggung berat.'],
   ['Pintu atas siling setinggi 2200 mm. Berapa engsel?', ['5', '3', '2'], 'Sampai 2400 mm, 5 engsel.'],
   ['Celah antara pintu 1 mm sahaja. Risikonya?', ['Pintu berlaga bila papan bergerak atau engsel jatuh sikit', 'Habuk masuk', 'Tiada risiko'], '3 mm memberi ruang untuk laras dan toleransi pemotongan.'],
   ['Kelebihan laci berbanding pintu di kabinet bawah?', ['Semua isi keluar kepada awak, tak perlu membongkok mencari', 'Lebih murah dibuat', 'Tak perlu rel'], 'Laci lebih mahal, tapi isi di belakang tak hilang.']] },
{ g: 1, t: 'Laci ikut isi', s: 'Tinggi laci datang dari barang, bukan dari mata',
  learn: ['Ukur <b>barang dulu</b>, baru tentukan muka laci.', 'Anggaran: <b>ruang guna = tinggi muka − 45 mm</b>. Yang hilang ialah dasar laci, rel dan kelegaan.', 'Laci atas cetek, lebih kurang 140 mm, untuk sudu garfu. Laci bawah dalam untuk periuk.', 'Ruang kosong atas barang lebih <b>90 mm</b> ialah pembaziran.', 'Barang <b>berat di bawah</b>. Laci lebar 600 hingga 900 mm lebih berbaloi: set relnya sama banyak dengan laci sempit.'],
  tasks: () => [calc.muka(), stack([['sudu', 140], ['pinggan', 220], ['sup', 351]], { name: 'Tiga laci' }), stack([['sudu', 130], ['alat', 145], ['bekas', 180], ['kuali', 253]], { name: 'Empat laci' })],
  quiz: [
   ['Pinggan bertindih setinggi 160 mm. Muka laci minimum?', ['205 mm', '160 mm', '300 mm'], '160 + 45 = 205 mm.'],
   ['Kenapa empat laci sama tinggi selalunya pilihan lemah?', ['Terlalu dalam untuk sudu, terlalu cetek untuk periuk', 'Susah dipotong', 'Rel tak muat'], '720 ÷ 4 − 3 = 177 mm: ruang guna 132 mm, tanggung untuk semua.'],
   ['Dua laci 450 atau satu laci 900 untuk ruang yang sama. Mana lebih jimat dibuat?', ['Satu laci 900', 'Dua laci 450', 'Sama'], 'Separuh jumlah rel, kotak dan pemegang. Pastikan rel cukup kuat untuk muatan.']] },
{ g: 2, t: 'Lima zon simpanan', s: 'Barang duduk di tempat ia digunakan',
  learn: ['Lima zon: <b>makanan, pinggan mangkuk, cucian, sediaan, memasak</b>. Setiap barang ada satu rumah.', 'Tiga soalan untuk setiap barang: <b>di mana guna, berapa kerap, berapa berat</b>.', 'Kerap: antara lutut dan bahu. Jarang dan ringan: atas. Berat: bawah.', 'Laci cetek untuk barang kecil, laci dalam untuk periuk, rak tarik sempit untuk botol.', 'Ada anak kecil? <b>Pisau dan bahan kimia naik ke atas</b>, berkunci dan jauh dari makanan.'],
  tasks: () => [zone(['pinggan', 'gelas', 'sudu', 'pisau', 'minyak', 'kuali', 'tin', 'sampah', 'cawan'], { name: 'Keluarga dewasa' }), zone(['pisau', 'cuci', 'beras', 'blender', 'papan', 'adun', 'kuih', 'periuk', 'gelas'], { name: 'Ada anak kecil', kids: 1 })],
  quiz: [
   ['Barang harian yang ringan patut di mana?', ['Antara lutut dan bahu', 'Rak paling atas', 'Belakang kabinet penjuru'], 'Zon ini boleh dicapai tanpa bongkok atau menjengket.'],
   ['Pinggan harian paling sesuai dekat dengan apa?', ['Sinki atau mesin basuh pinggan', 'Peti sejuk', 'Pintu masuk'], 'Kerja menyimpan pinggan berlaku setiap hari, jadi pendekkan perjalanannya.'],
   ['Rak tarik botol selebar 200 mm paling sesuai di mana?', ['Sebelah dapur', 'Bawah sinki', 'Atas hood'], 'Minyak dan kicap dicapai semasa memasak.'],
   ['Keluarga dengan anak dua tahun. Bahan pencuci?', ['Kabinet tinggi berkunci, jauh dari makanan', 'Bawah sinki macam biasa', 'Pantri, sebelah biskut'], 'Bawah sinki ialah paras mata anak kecil.']] },
{ g: 2, t: 'Penjuru dan paip', s: 'Dua tempat design selalu tersangkut',
  learn: ['Penjuru L: muka kabinet sebelah menutup lebih kurang <b>580 mm</b> dari dinding. Bukaan bermula selepas itu.', 'Beri <b>filler penjuru 40 hingga 60 mm</b> supaya pemegang dan laci tak berlaga.', 'Tiga pilihan penjuru: rak buta dengan rak tarik, pintu lipat dengan rak pusing, atau <b>tutup sahaja</b> dan besarkan laci di sebelah. Pilihan ketiga selalunya paling murah.', 'Bawah sinki: guna kabinet pintu, bukan laci penuh. Paip, perangkap dan penapis air perlukan ruang.', 'Kabinet sinki mesti <b>meliputi titik paip</b>. Belakangnya dipotong atau dibuka untuk servis.'],
  tasks: () => [calc.penjuru(), split([['laci', 600], ['sinki', 900], ['pintu1', 450], ['laci', 600], ['dapur', 900], ['tarik', 300]], { name: 'Ikut paip', usePipe: 1, sep: 900 })],
  quiz: [
   ['Pilihan penjuru yang paling murah dibuat?', ['Tutup penjuru dan lebarkan laci di sebelah', 'Rak pusing dengan pintu lipat', 'Rak buta dengan mekanisme tarik'], 'Kira kos mekanisme berbanding isi yang diperoleh.'],
   ['Apa fungsi filler di penjuru?', ['Beri ruang supaya laci dan pemegang dua barisan tak berlaga', 'Sokong table top', 'Tutup paip'], '40 hingga 60 mm biasa, tambah kalau pemegang besar.'],
   ['Kenapa bawah sinki jarang dibuat laci penuh?', ['Paip dan perangkap mengambil ruang tengah', 'Sinki terlalu berat', 'Laci tak tahan air'], 'Kalau nak laci juga, guna laci bentuk U di sekeliling paip.']] },
{ g: 2, t: 'Kabinet tinggi dan alat', s: 'Oven, microwave dan peti sejuk',
  learn: ['Oven terbina dalam: dasar oven antara <b>0.45 dan 0.6 × tinggi badan</b>. Dulang panas keluar pada paras pinggang, bukan paras lutut atau muka.', 'Microwave: dasar antara <b>800 mm dan 0.77 × tinggi badan</b>. Mangkuk sup panas jangan melepasi bahu.', 'Sebab itu oven dan microwave selalunya lebih selesa <b>bersebelahan</b>, bukan bertindih.', 'Alat perlu <b>udara</b>. Ambil saiz bukaan dan pengudaraan dari manual, bukan dari saiz alat sahaja.', 'Kumpulkan kabinet tinggi di <b>satu hujung</b>, supaya table top tak terputus.'],
  tasks: () => [ergo({ name: 'Oven dan microwave', ctl: ['oven', 'micro'], tall: 1 }), calc.peti(), calc.engsel()],
  quiz: [
   ['Kenapa kabinet tinggi dikumpul di hujung barisan?', ['Supaya table top bersambung panjang', 'Supaya senang dibersihkan', 'Supaya dinding lebih kuat'], 'Kabinet tinggi di tengah memecahkan ruang sediaan.'],
   ['Microwave dipasang pada 1600 mm untuk pelanggan 1550 mm. Bahayanya?', ['Cecair panas dikeluarkan pada paras muka', 'Microwave cepat panas', 'Tiada'], 'Dasar microwave patut di bawah bahu.'],
   ['Sebelum potong kabinet oven, dokumen apa mesti ada?', ['Lukisan pemasangan model sebenar', 'Gambar oven dari iklan', 'Resit pelanggan'], 'Bukaan, soket dan pengudaraan berbeza setiap model.']] },
{ g: 2, t: 'Island dan dua tukang masak', s: 'Bila ruang besar pun boleh salah',
  learn: ['Island perlukan laluan <b>1200 hingga 1400 mm</b> di sisi kerja kalau dua orang memasak.', 'Tetapkan <b>satu tugas utama</b> untuk island: sediaan, sinki atau dapur. Dapur di island perlukan hood siling yang mahal.', 'Kaunter makan: <b>300 mm</b> ruang lutut pada ketinggian 900 mm, dan <b>600 mm</b> lebar setiap kerusi.', 'Jangan biar island memotong garisan peti sejuk ke sinki.', 'Kalau laluan jatuh bawah 1050 mm, buang island. Meja beroda atau semenanjung lebih jujur.'],
  tasks: () => [plan({ lay: 'P', want: ['aisle', 'tri', 'prep', 'hobwall', 'fridge'], cooks: 2, name: 'Dapur island' })],
  quiz: [
   ['Island 1800 mm panjang. Berapa kerusi muat dengan selesa?', ['3', '4', '5'], '1800 ÷ 600 = 3.'],
   ['Ruang dapur hanya tinggal 850 mm laluan kalau ada island. Nasihat awak?', ['Tiada island, guna semenanjung atau meja beroda', 'Kecilkan pintu kabinet', 'Teruskan, pelanggan yang minta'], '850 mm tak cukup untuk buka laci dan berdiri.'],
   ['Kelebihan sinki sediaan di island?', ['Orang kedua boleh bekerja tanpa berebut sinki utama', 'Lebih murah daripada sinki dinding', 'Tak perlu paip buangan'], 'Kosnya naik, sebab air dan buangan perlu lalu bawah lantai.']] },
{ g: 3, t: 'Kotak yang jimat papan', s: 'Tinggi dan dalam carcass menentukan bilangan papan',
  learn: ['Papan biasa <b>2440 × 1220</b>. Selepas trim 10 mm setiap tepi, tinggal <b>2420 × 1200</b>. Mata gergaji makan 4 mm setiap potongan.', 'Dalam carcass 600 <b>tak muat dua jalur</b>: 600 + 4 + 600 = 1204. Dalam 598 muat dua. Dua milimeter, separuh papan.', 'Kalau dalam ialah <b>548 atau kurang</b>, dua jalur masih meninggalkan satu jalur 100 mm untuk palang atas.', 'Tiga panel sisi dalam satu jalur: tinggi carcass maksimum <b>804 mm</b>.', 'Tapi jangan kurang <b>540 mm</b> dalam untuk kabinet bawah: rel 500 mm, sinki dan paip perlukan ruang. Dan tinggi masih ikut badan pelanggan.'],
  tasks: () => [nest({ name: 'Empat kabinet' }), nest({ name: 'Enam kabinet', mods: [450, 800, 600, 900, 600, 450] })],
  quiz: [
   ['Carcass dalam 600 mm. Berapa jalur muat dalam lebar guna 1200 mm dengan mata gergaji 4 mm?', ['1', '2', '3'], '600 + 4 + 600 = 1204, lebih 4 mm.'],
   ['Kenapa tepi papan di-trim dulu?', ['Tepi kilang mungkin calar atau tak lurus', 'Supaya papan lebih ringan', 'Supaya edging melekat pada tepi kilang'], 'Trim memberi satu tepi rujukan yang lurus dan bersih.'],
   ['Corak kayu pada pintu mesti menegak. Kesannya pada nesting?', ['Bahagian tak boleh dipusing, jadi pembaziran naik', 'Tiada kesan', 'Papan perlu dipotong dua kali'], 'Kira arah corak sebelum beri harga.'],
   ['Panel 3 × 820 mm dalam panjang guna 2420 mm. Muat?', ['Tak muat, perlu 2468 mm', 'Muat ngam-ngam', 'Muat dengan lebihan besar'], '3 × 820 + 2 × 4 = 2468 mm.']] },
{ g: 3, t: 'Modul berulang', s: 'Kurang jenis, kurang silap',
  learn: ['Setiap lebar baru bermakna set potongan, label, pintu dan laci yang baru. Sasarkan <b>dua atau tiga lebar</b> sahaja untuk satu dapur.', 'Lebar sama bermakna rak, dasar dan palang <b>boleh saling tukar</b>. Panel rosak senang diganti.', 'Satu tinggi carcass dan satu dalam untuk semua kabinet bawah.', 'Garisan menegak pintu atas dan bawah <b>selari</b>: nampak kemas dan boleh kongsi ukuran.', 'Guna sistem lubang <b>32 mm</b> dan kedudukan engsel yang sama, supaya mesin tak perlu diset semula.'],
  tasks: () => [split([['laci', 600], ['sinki', 900], ['pintu2', 600], ['dapur', 900], ['laci', 600]], { kinds: 2, name: 'Dua lebar sahaja', usePipe: 1, keep: 1 }), nest({ name: 'Papan untuk design awak', own: 1 })],
  quiz: [
   ['Dapur A guna 6 lebar kabinet, dapur B guna 2. Jumlah kabinet sama. Kelebihan B?', ['Kurang set mesin, label dan silap', 'Lebih banyak ruang simpan', 'Tiada kelebihan'], 'Kos buruh dan silap selalunya datang dari variasi.'],
   ['Apa itu sistem 32 mm?', ['Lubang rak dan perkakasan disusun pada jarak 32 mm yang sama', 'Papan setebal 32 mm', 'Celah 32 mm di belakang kabinet'], 'Rel, engsel dan pin rak direka ikut grid ini.'],
   ['Dinding 3000 mm: 5 × 580 mm atau 4 × 600 + 1 × 500 dengan filler?', ['4 × 600 + 1 × 500, sebab lebar standard dan ada filler', '5 × 580, sebab semua sama', 'Tiada beza'], '5 × 580 = 2900, bakinya 100 mm memang cukup untuk filler, tapi 580 bukan saiz standard untuk aksesori dan perkakasan.']] },
{ g: 3, t: 'Toleransi dan perkakasan', s: 'Rel, kotak laci dan kiraan yang tak boleh lari',
  learn: ['Papan <b>16 mm</b>: bukaan dalam = lebar luar − 32.', 'Rel sisi bebola: <b>13 mm setiap sisi</b>. Kotak laci = bukaan − 26. Rel undermount lain, ikut helaian data.', 'Rel mesti lebih pendek daripada dalam carcass. Carcass 560 mm ambil rel <b>500 mm</b>.', 'Tetapkan perkakasan <b>sebelum</b> melukis senarai potong. Tukar jenama rel selepas potong bermakna potong semula.', 'Edging ada tebal: 1 mm di dua tepi menambah 2 mm. Putuskan sama ada saiz potong atau saiz siap yang ditulis, dan kekal dengan satu cara.'],
  tasks: () => [calc.laci(), calc.pintu(), stack([['sudu', 135], ['rempah', 150], ['bekas', 173], ['kuali', 250]], { name: 'Laci untuk dibuat' })],
  quiz: [
   ['Carcass 600 mm, papan 16 mm, rel sisi 13 mm. Lebar kotak laci?', ['542 mm', '568 mm', '574 mm'], '600 − 32 − 26 = 542 mm.'],
   ['Bila jenama rel patut dimuktamadkan?', ['Sebelum senarai potong dibuat', 'Semasa pemasangan', 'Selepas pintu siap'], 'Setiap sistem ada kelegaan sendiri.'],
   ['Pintu siap mesti 397 mm, edging 1 mm di kiri dan kanan. Saiz potong papan?', ['395 mm', '397 mm', '399 mm'], '397 − 1 − 1 = 395 mm, kalau mesin edging tak mengetam dulu.'],
   ['Rak 16 mm merentang 1100 mm penuh pinggan. Apa jadi?', ['Melendut', 'Kekal lurus', 'Terkeluar dari carcass'], 'Hadkan 900 mm, atau tambah penyokong tengah atau papan lebih tebal.']] },
{ g: 3, t: 'Projek penuh', s: 'Satu pelanggan, enam keputusan, satu dapur',
  learn: ['Sekarang semua sekali, untuk <b>seorang pelanggan yang sama</b>.', 'Turutan kerja designer: <b>orang, pelan, bahagian, laci, simpanan, papan</b>.', 'Kabinet yang awak bahagi akan terus masuk ke kiraan papan di hujung. Keputusan awal ada harganya.', 'Kalau dua peraturan bercanggah, ikut susunan ini: <b>keselamatan, badan pengguna, fungsi, kos, rupa</b>.'],
  tasks: () => { const client = who(); return [ergo({ name: 'Orang', client, ctl: ['top', 'gap', 'kick'] }), plan({ lay: 'L', name: 'Pelan', want: ['tri', 'prep', 'sink', 'hob', 'fridge', 'win', 'pipe'], win: { seg: 0, a: 1400, b: 2500 }, pipe: { seg: 0, s: 1900 } }), split([['laci', 600], ['sinki', 900], ['laci', 600], ['dapur', 900], ['tarik', 300], ['pintu1', 300]], { name: 'Bahagian', kinds: 3, usePipe: 1, keep: 1 }), stack([['sudu', 130], ['alat', 145], ['bekas', 180], ['kuali', 253]], { name: 'Laci' }), zone(['pinggan', 'pisau', 'cuci', 'periuk', 'minyak', 'beras', 'kuih', 'papan', 'tin', 'sudu'], { kids: 1, name: 'Simpanan' }), nest({ client, own: 1, name: 'Papan' })]; },
  quiz: [
   ['Pelanggan nak dapur di bawah tingkap sebab cantik. Langkah pertama?', ['Terangkan risiko api dan hood, dan tawarkan sinki di situ', 'Ikut sahaja', 'Tolak projek'], 'Keselamatan mengatasi rupa, tapi beri jalan lain.'],
   ['Tinggi yang jimat papan ialah 800 mm carcass, tapi pelanggan 1500 mm. Keputusan?', ['Ikut badan pelanggan, cari jimat pada dalam dan lebar', 'Ikut papan', 'Naikkan lantai'], '800 + 100 + 20 = 920 mm, 120 mm terlalu tinggi untuk pelanggan ini.'],
   ['Bajet dipotong 15%. Apa yang dikecilkan dulu?', ['Bilangan jenis modul dan mekanisme penjuru', 'Ruang laluan', 'Bilangan engsel pintu tinggi'], 'Kurangkan kerumitan sebelum menyentuh keselamatan dan keselesaan.']] }
];
const EXTRA = [
  ['Berapa lebar biasa untuk satu tempat duduk di kaunter?', ['600 mm', '400 mm', '900 mm'], 'Bahu dan siku perlu lebih kurang 600 mm.'],
  ['Dalam table top yang biasa untuk kabinet bawah?', ['600 mm', '450 mm', '750 mm'], 'Carcass 540 hingga 580 mm, campur pintu dan sedikit unjuran.'],
  ['Dalam kabinet atas yang biasa?', ['300 hingga 350 mm', '500 hingga 600 mm', '150 hingga 200 mm'], 'Muat pinggan makan tanpa menghalang kepala.'],
  ['Kabinet bawah 1200 mm satu carcass. Nasihat?', ['Pecahkan kepada 2 × 600', 'Teruskan', 'Tambah engsel'], 'Rak melendut, dan kotak besar susah diangkat serta diaras.'],
  ['Pelanggan guna kerusi roda. Apa yang diutamakan?', ['Ruang lutut kosong bawah sinki dan table top lebih rendah', 'Kabinet atas lebih banyak', 'Kickboard lebih rendah'], 'Permukaan sekitar 850 mm atau boleh laras, dengan ruang lutut dan ruang pusing 1500 mm.'],
  ['Lampu bawah kabinet atas dipasang di mana?', ['Dekat bahagian depan kabinet atas', 'Rapat dinding belakang', 'Atas kabinet'], 'Dari depan, cahaya jatuh pada tangan dan papan pemotong.']
];
const REF = [
  ['Badan', [['Tinggi table top', 'tinggi badan ÷ 2 + 50'], ['Kickboard tinggi', '100–150'], ['Kickboard ke dalam', '50–75'], ['Table top ke kabinet atas', '500–600'], ['Dapur gas ke hood', '650–750, ikut manual'], ['Had capaian selesa', '1.15 × tinggi badan'], ['Dasar oven', '0.45–0.6 × tinggi badan'], ['Dasar microwave', '800 hingga 0.77 × tinggi']]],
  ['Ruang', [['Laluan, seorang', '1050–1200'], ['Laluan, dua orang', '1200–1400'], ['Sisi segi tiga kerja', '1200–2700'], ['Jumlah segi tiga', '4000–7900'], ['Meja sediaan sebelah sinki', '900 ke atas'], ['Tepi dapur', '400 dan 300'], ['Tepi peti sejuk', '400'], ['Satu kerusi kaunter', '600']]],
  ['Pintu dan laci', [['Satu daun pintu', '300–450'], ['Carcass paling lebar', '900'], ['Rak tarik botol', '150–300'], ['Celah setiap muka', '3'], ['Ruang guna laci', 'tinggi muka − 45'], ['Laci sudu garfu', 'muka lebih kurang 140'], ['Filler tepi dinding', '30–80'], ['Filler penjuru', '40–60']]],
  ['Pembuatan', [['Papan', '2440 × 1220'], ['Selepas trim', '2420 × 1200'], ['Mata gergaji', '4'], ['Dalam carcass, dua jalur', '598 ke bawah'], ['Dua jalur + palang 100', '548 ke bawah'], ['Tinggi, tiga sisi sejalur', '804 ke bawah'], ['Kotak laci, rel sisi', 'lebar luar − 58'], ['Engsel', '2 / 3 / 4 / 5 pada 900 / 1600 / 2000 / 2400']]]
];
