// Ukuran wajib dan lukisan panduan. Setiap ukuran wajib mesti muncul dalam peta:
// sama ada AI tandakan pada gambar, atau ia keluar pada lukisan panduan di bawah.
const JENIS = {
  dapur: 'Kabinet dapur', almari: 'Almari / wardrobe', tv: 'Kabinet TV', kaunter: 'Kaunter / meja', vanity: 'Vanity bilik air',
  bilik: 'Model 3D ruang', perabot: 'Tiru perabot sedia ada', lain: 'Lain-lain'
};
const RUANG = ['dapur', 'almari', 'tv', 'kaunter', 'vanity', 'bilik', 'lain'], AIR = ['dapur', 'vanity'];
const ATB = ['Atas', 'Tengah', 'Bawah'], KTK = ['Kiri', 'Tengah', 'Kanan'];

// v = lukisan panduan, m = garis ukuran [x1,y1,x2,y2] pada lukisan, c = 1 kalau kritikal
const KATALOG = [
  { k: 'dinding_lebar', name: 'Lebar dinding', parts: ATB, v: 'depan', m: [120, 300, 880, 300], c: 1, t: RUANG, why: 'Ukur di tiga aras. Saiz perabot ikut bacaan paling sempit.' },
  { k: 'dinding_tinggi', name: 'Tinggi lantai siap ke siling', parts: KTK, v: 'depan', m: [160, 80, 160, 560], c: 1, t: RUANG, why: 'Siling dan lantai jarang selari. Ikut bacaan paling rendah.' },
  { k: 'tingkap_lebar', name: 'Lebar tingkap', v: 'depan', m: [400, 150, 640, 150], c: 1, t: RUANG, why: 'Ukur bukaan dari tepi ke tepi, termasuk bingkai.' },
  { k: 'tingkap_tinggi', name: 'Tinggi tingkap', v: 'depan', m: [665, 165, 665, 340], c: 1, t: RUANG, why: 'Dari ambang bawah ke tepi atas bukaan.' },
  { k: 'tingkap_ambang', name: 'Lantai ke ambang tingkap', v: 'depan', m: [440, 340, 440, 560], c: 1, t: RUANG, why: 'Menentukan tinggi kabinet bawah dan backsplash.' },
  { k: 'tingkap_kiri', name: 'Dinding kiri ke tepi tingkap', v: 'depan', m: [120, 215, 400, 215], c: 1, t: RUANG, why: 'Menentukan kedudukan tingkap pada dinding.' },
  { k: 'soket_x', name: 'Soket: jarak dari dinding kiri', v: 'depan', m: [120, 390, 270, 390], c: 1, t: RUANG, why: 'Ukur ke tengah soket. Ulang untuk setiap soket dan suis.' },
  { k: 'soket_y', name: 'Soket: tinggi dari lantai', v: 'depan', m: [285, 405, 285, 560], c: 1, t: RUANG, why: 'Ukur dari lantai siap ke tengah soket.' },
  { k: 'paip_x', name: 'Paip air: jarak dari dinding kiri', v: 'depan', m: [120, 450, 540, 450], c: 1, t: AIR, why: 'Ukur ke tengah paip.' },
  { k: 'paip_y', name: 'Paip air: tinggi dari lantai', v: 'depan', m: [560, 450, 560, 560], c: 1, t: AIR, why: 'Supaya lubang belakang kabinet kena pada tempatnya.' },
  { k: 'buangan', name: 'Paip buangan', parts: ['Dari kiri', 'Dari lantai', 'Diameter'], v: 'depan', m: [120, 510, 605, 510], c: 1, t: AIR, why: 'Ukur ke tengah lubang buangan.' },
  { k: 'ekzos', name: 'Lubang ekzos hood', parts: ['Dari kiri', 'Dari lantai', 'Diameter'], v: 'depan', m: [120, 120, 760, 120], c: 0, t: ['dapur'], why: 'Perlu kalau hood jenis berpaip keluar.' },
  { k: 'skirting', name: 'Skirting', parts: ['Tinggi', 'Tebal'], v: 'depan', m: [840, 536, 840, 560], c: 1, t: RUANG, why: 'Kabinet mesti ditakuk atau skirting dibuang.' },

  { k: 'bilik_panjang', name: 'Panjang ruang', v: 'pelan', m: [140, 590, 860, 590], c: 1, t: RUANG, why: 'Dinding ke dinding, bukan dari skirting.' },
  { k: 'bilik_lebar', name: 'Lebar ruang', v: 'pelan', m: [100, 90, 100, 540], c: 1, t: RUANG, why: 'Dinding ke dinding, bukan dari skirting.' },
  { k: 'pepenjuru', name: 'Pepenjuru ruang', parts: ['1', '2'], v: 'pelan', m: [140, 90, 860, 540], c: 1, t: RUANG, why: 'Kalau dua bacaan tak sama, penjuru tak 90 darjah.' },
  { k: 'tiang', name: 'Tiang menonjol', parts: ['Lebar', 'Dalam'], v: 'pelan', m: [760, 185, 860, 185], c: 1, t: RUANG, why: 'Badan kabinet kena ditakuk atau dimulakan selepas tiang.' },
  { k: 'pintu_bilik', name: 'Bukaan pintu bilik', parts: ['Lebar', 'Tinggi'], v: 'pelan', m: [250, 515, 370, 515], c: 1, t: RUANG, why: 'Ukur bukaan sebenar tanpa bingkai, dan juga bingkai kalau perabot rapat.' },
  { k: 'pintu_jarak', name: 'Penjuru ke bingkai pintu', v: 'pelan', m: [140, 500, 250, 500], c: 1, t: RUANG, why: 'Had perabot supaya tak menghalang pintu.' },
  { k: 'pintu_ayun', name: 'Ayunan daun pintu', v: 'pelan', m: [250, 540, 250, 420], c: 0, t: RUANG, why: 'Daun pintu bilik tak boleh langgar perabot.' },
  { k: 'laluan', name: 'Ruang laluan di depan perabot', v: 'pelan', m: [560, 210, 560, 540], c: 1, t: RUANG, why: 'Sasarkan sekurang-kurangnya 900 mm supaya selesa lalu.' },
  { k: 'kipas', name: 'Kipas / aircond / lampu', parts: ['Dari dinding', 'Tinggi bawah'], v: 'pelan', m: [140, 330, 440, 330], c: 0, t: RUANG, why: 'Pintu tinggi mesti lepas bila dibuka.' },

  { k: 'dalam_ruang', name: 'Kedalaman tersedia', parts: ['Atas', 'Bawah'], v: 'sisi', m: [250, 440, 520, 440], c: 1, t: RUANG, why: 'Dari dinding ke halangan terdekat di depan.' },
  { k: 'condong', name: 'Dinding condong (beza dari garis tegak)', parts: ATB, v: 'sisi', m: [250, 250, 300, 250], c: 1, t: RUANG, why: 'Guna laser tegak. Beza ini jadi lebar filler untuk scribe.' },
  { k: 'aras_lantai', name: 'Aras lantai (dari garis laser)', parts: KTK, v: 'sisi', m: [610, 330, 610, 560], c: 1, t: RUANG, why: 'Bacaan paling kecil ialah titik lantai tertinggi. Mula set kabinet di situ.' },
  { k: 'rasuk', name: 'Rasuk', parts: ['Tinggi bawah', 'Tebal', 'Unjuran'], v: 'sisi', m: [470, 150, 470, 560], c: 1, t: RUANG, why: 'Had tinggi sebenar bagi kabinet penuh.' },
  { k: 'siling_plaster', name: 'Kotak siling / cornice', parts: ['Tinggi', 'Unjuran'], v: 'sisi', m: [720, 80, 720, 130], c: 0, t: RUANG, why: 'Kabinet sampai siling mesti lepas cornice.' },

  { k: 'peti_ais', name: 'Peti ais', parts: ['Lebar', 'Tinggi', 'Dalam'], v: 'alat', m: [90, 330, 230, 330], c: 1, t: ['dapur'], why: 'Ambil saiz termasuk pemegang dan ruang udara ikut manual.' },
  { k: 'sinki', name: 'Sinki', parts: ['Lebar', 'Dalam', 'Potongan'], v: 'alat', m: [290, 440, 470, 440], c: 1, t: AIR, why: 'Potongan ialah saiz lubang pada countertop.' },
  { k: 'hob', name: 'Dapur / hob', parts: ['Lebar', 'Dalam', 'Potongan'], v: 'alat', m: [530, 440, 710, 440], c: 1, t: ['dapur'], why: 'Ambil saiz potongan daripada manual hob.' },
  { k: 'hood', name: 'Hood', parts: ['Lebar', 'Tinggi', 'Dalam'], v: 'alat', m: [530, 205, 710, 205], c: 1, t: ['dapur'], why: 'Jarak hood ke hob ikut manual hood.' },
  { k: 'oven', name: 'Oven / microwave', parts: ['Lebar', 'Tinggi', 'Dalam'], v: 'alat', m: [770, 260, 920, 260], c: 0, t: ['dapur'], why: 'Tambah ruang pengudaraan ikut manual.' },
  { k: 'mesin_basuh', name: 'Mesin basuh', parts: ['Lebar', 'Tinggi', 'Dalam'], v: 'alat', m: [770, 555, 920, 555], c: 0, t: AIR, why: 'Kalau masuk bawah kaunter, ukur termasuk hos belakang.' },
  { k: 'tv', name: 'TV', parts: ['Lebar', 'Tinggi', 'Dalam'], v: 'media', m: [280, 330, 720, 330], c: 1, t: ['tv'], why: 'Ukur badan TV sebenar, bukan inci skrin.' },
  { k: 'tv_mata', name: 'Tinggi tengah TV dari lantai', v: 'media', m: [500, 210, 500, 580], c: 1, t: ['tv'], why: 'Lebih kurang sama aras mata bila duduk.' },
  { k: 'media', name: 'Soundbar / dekoder / konsol', parts: ['Lebar', 'Tinggi', 'Dalam'], v: 'media', m: [350, 440, 650, 440], c: 0, t: ['tv'], why: 'Pastikan rak cukup dalam termasuk kabel.' },

  { k: 'p_lebar', name: 'Lebar keseluruhan', v: 'perabot', m: [120, 590, 520, 590], c: 1, t: ['perabot'], why: 'Tepi luar ke tepi luar.' },
  { k: 'p_tinggi', name: 'Tinggi keseluruhan', v: 'perabot', m: [85, 80, 85, 560], c: 1, t: ['perabot'], why: 'Lantai ke bahagian paling tinggi.' },
  { k: 'p_dalam', name: 'Dalam keseluruhan', v: 'perabot', m: [650, 590, 880, 590], c: 1, t: ['perabot'], why: 'Termasuk pintu dan pemegang, catat berasingan.' },
  { k: 'p_tebal', name: 'Tebal panel', parts: ['Badan', 'Pintu', 'Atas'], v: 'perabot', m: [120, 250, 140, 250], c: 1, t: ['perabot'], why: 'Guna angkup vernier.' },
  { k: 'p_kaki', name: 'Kaki / plinth', parts: ['Tinggi', 'Undur'], v: 'perabot', m: [560, 510, 560, 560], c: 1, t: ['perabot'], why: 'Undur ialah jarak plinth masuk dari muka depan.' },
  { k: 'p_pintu', name: 'Daun pintu', parts: ['Lebar', 'Tinggi'], v: 'perabot', m: [325, 200, 515, 200], c: 1, t: ['perabot'], why: 'Ambil sekali sela antara pintu.' },
  { k: 'p_laci', name: 'Muka laci', parts: ['Lebar', 'Tinggi'], v: 'perabot', m: [145, 460, 315, 460], c: 1, t: ['perabot'], why: 'Ukur setiap laci kalau tingginya berlainan.' },
  { k: 'p_rak', name: 'Jarak antara rak', parts: ATB, v: 'perabot', m: [230, 160, 230, 270], c: 0, t: ['perabot'], why: 'Dari atas rak ke bawah rak seterusnya.' },
  { k: 'p_top', name: 'Unjuran top', parts: ['Depan', 'Tepi'], v: 'perabot', m: [650, 130, 680, 130], c: 0, t: ['perabot'], why: 'Jarak top melebihi badan.' },
  { k: 'p_tangan', name: 'Pemegang: jarak lubang', v: 'perabot', m: [345, 280, 345, 350], c: 0, t: ['perabot'], why: 'Tengah skru ke tengah skru.' },

  { k: 'm_pintu', name: 'Pintu masuk rumah', parts: ['Lebar', 'Tinggi'], v: 'masuk', m: [90, 330, 250, 330], c: 1, t: 0, why: 'Bukaan bersih paling sempit. Panel terpanjang mesti lepas.' },
  { k: 'm_koridor', name: 'Koridor paling sempit', v: 'masuk', m: [310, 440, 480, 440], c: 1, t: 0, why: 'Semak juga ruang untuk pusing di selekoh.' },
  { k: 'm_tangga', name: 'Tangga', parts: ['Lebar', 'Tinggi bebas'], v: 'masuk', m: [540, 300, 540, 470], c: 0, t: 0, why: 'Tinggi bebas diukur tegak dari mata tangga ke siling.' },
  { k: 'm_lif', name: 'Lif', parts: ['Pintu L', 'Pintu T', 'Dalam'], v: 'masuk', m: [770, 330, 910, 330], c: 0, t: 0, why: 'Tentukan sama ada kabinet perlu dipecahkan.' }
];

// Bentuk: t r=segi empat [x,y,w,h], l=garis [x,y,...], p=poligon. s = gaya. l = label
const r = (x, y, w, h, s = 'halus', l = '') => ({ t: 'r', p: [x, y, w, h], s, l }), ln = (p, s = 'halus') => ({ t: 'l', p, s, l: '' }), pg = (p, s = 'halus', l = '') => ({ t: 'p', p, s, l });
const PANDUAN = [
  { id: 'depan', title: 'Panduan: dinding dari depan', w: 1000, h: 640, shapes: [
    r(120, 80, 760, 480, 'dinding'), r(60, 40, 880, 40, 'potong', 'Siling'), r(60, 560, 880, 40, 'potong', 'Lantai'),
    r(400, 165, 240, 175, 'bukaan'), ln([520, 165, 520, 340]), r(255, 376, 30, 28, 'perabot'), r(530, 440, 20, 20, 'perabot'), r(595, 500, 20, 20, 'perabot'), r(745, 105, 30, 30, 'perabot'), ln([120, 536, 880, 536])] },
  { id: 'pelan', title: 'Panduan: pelan dari atas', w: 1000, h: 660, shapes: [
    pg([110, 60, 890, 60, 890, 570, 110, 570], 'potong'), r(140, 90, 720, 450, 'lantai'), r(400, 62, 240, 26, 'bukaan', 'Tingkap'), r(760, 90, 100, 80, 'potong', 'Tiang'),
    r(140, 90, 620, 120, 'perabot', 'Perabot'), r(250, 542, 120, 27, 'bukaan'), ln([250, 540, 250, 420]), ln([250, 420, 296, 429, 335, 455, 361, 494, 370, 540]), r(425, 315, 30, 30, 'perabot')] },
  { id: 'sisi', title: 'Panduan: potongan sisi', w: 1000, h: 640, shapes: [
    r(60, 40, 880, 40, 'potong', 'Siling'), r(60, 560, 880, 40, 'potong', 'Lantai'), pg([200, 80, 235, 80, 265, 560, 200, 560], 'potong'), r(400, 80, 140, 70, 'potong', 'Rasuk'),
    ln([300, 80, 300, 560]), ln([250, 330, 900, 330]), r(520, 400, 34, 160, 'perabot'), pg([700, 80, 940, 80, 940, 130, 740, 130, 740, 105, 700, 105], 'bukaan', 'Kotak siling')] },
  { id: 'alat', title: 'Panduan: peralatan', w: 1000, h: 640, shapes: [
    r(90, 150, 140, 410, 'perabot', 'Peti ais'), ln([90, 290, 230, 290]), r(290, 400, 180, 120, 'perabot'), r(310, 418, 105, 84, 'bukaan'), r(530, 400, 180, 120, 'perabot'), r(550, 460, 50, 44, 'bukaan'), r(640, 460, 50, 44, 'bukaan'),
    pg([530, 230, 710, 230, 660, 170, 580, 170], 'perabot', ''), r(596, 80, 48, 90, 'perabot'), r(770, 200, 150, 120, 'perabot', 'Oven'), r(770, 400, 150, 160, 'perabot'), pg([845, 430, 885, 455, 885, 505, 845, 530, 805, 505, 805, 455], 'bukaan')] },
  { id: 'media', title: 'Panduan: TV dan media', w: 1000, h: 640, shapes: [
    r(60, 580, 880, 34, 'potong', 'Lantai'), r(280, 90, 440, 240, 'bukaan', 'TV'), r(350, 400, 300, 40, 'perabot'), r(180, 470, 640, 90, 'perabot', 'Kabinet')] },
  { id: 'perabot', title: 'Panduan: perabot dari depan dan sisi', w: 1000, h: 660, shapes: [
    r(120, 80, 400, 430, 'perabot'), r(110, 60, 420, 20, 'perabot'), r(135, 510, 370, 50, 'halus'), ln([320, 80, 320, 510]), r(140, 420, 180, 80, 'bukaan'), ln([140, 160, 320, 160]), ln([140, 270, 320, 270]), r(325, 90, 190, 410, 'bukaan'), ln([345, 280, 345, 350]),
    r(680, 80, 200, 430, 'perabot', 'Sisi'), r(650, 60, 230, 20, 'perabot'), r(710, 510, 170, 50, 'halus')] },
  { id: 'masuk', title: 'Panduan: laluan bawa masuk', w: 1000, h: 640, shapes: [
    r(90, 130, 160, 400, 'bukaan', 'Pintu'), r(310, 80, 170, 480, 'halus', 'Koridor'), ln([500, 560, 540, 560, 540, 470, 590, 470, 590, 400, 640, 400, 640, 330, 700, 330], 'dinding'), ln([500, 330, 700, 130], 'halus'),
    r(740, 100, 200, 430, 'dinding'), r(770, 150, 140, 380, 'bukaan', 'Lif'), ln([840, 150, 840, 530]), ln([60, 562, 950, 562], 'dinding')] }
];

/* ---------- Contoh dapur untuk hero dan projek contoh ---------- */
function adegan(garis) {
  const P = (d, f, e = '') => garis ? `<path d="${d}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round" ${e}/>` : `<path d="${d}" fill="${f}" ${e}/>`;
  const R = (x, y, w, h, f) => P(`M${x} ${y}h${w}v${h}h${-w}z`, f);
  let s = P('M0 0H1200L960 150H240z', '#f1ece4') + P('M0 0L240 150V590L0 800z', '#cfc3b4') + P('M1200 0L960 150V590L1200 800z', '#bfb2a2') + R(240, 150, 720, 440, '#e6dccd') + P('M0 800L240 590H960L1200 800z', '#a88767');
  if (!garis) for (let i = 1; i < 9; i++) s += `<path d="M${i * 80 + 240} 590L${i * 150 - 75} 800" stroke="#8f7053" stroke-width="2"/>`;
  s += P('M60 748V170L170 216V651z', '#8a5a3c') + P('M150 440l8 3v26l-8 2z', '#e8d9a0');
  s += R(240, 150, 720, 46, '#d3c7b6') + R(884, 196, 76, 394, '#d8ccbb');
  s += R(450, 250, 240, 150, '#fff') + R(462, 262, 102, 126, '#9fd0e6') + R(576, 262, 102, 126, '#b4dcec') + R(440, 400, 260, 12, '#f7f3ec');
  s += R(322, 420, 34, 26, '#fff') + R(331, 429, 5, 8, '#777') + R(342, 429, 5, 8, '#777') + R(760, 420, 34, 26, '#fff') + R(769, 429, 5, 8, '#777') + R(780, 429, 5, 8, '#777');
  s += R(590, 470, 14, 18, '#7d8790') + R(622, 470, 14, 18, '#7d8790') + `<circle cx="613" cy="538" r="15" ${garis ? 'fill="none" stroke="#fff" stroke-width="3"' : 'fill="#5a6167"'}/>` + R(240, 576, 644, 14, '#fbf8f2');
  return s;
}
const CONTOH_TANDA = [
  ['dinding_lebar', 240, 335, 884, 335], ['dinding_tinggi', 275, 196, 275, 590], ['tingkap_lebar', 450, 232, 690, 232], ['tingkap_tinggi', 715, 250, 715, 400], ['tingkap_ambang', 480, 412, 480, 576], ['tingkap_kiri', 240, 300, 450, 300],
  ['soket_x', 240, 433, 339, 433, 'Soket kiri: jarak dari dinding kiri'], ['soket_y', 339, 447, 339, 590, 'Soket kiri: tinggi dari lantai'], ['soket_x', 777, 433, 884, 433, 'Soket kanan: jarak dari tiang'], ['soket_y', 777, 447, 777, 590, 'Soket kanan: tinggi dari lantai'],
  ['paip_x', 240, 480, 597, 480], ['paip_y', 650, 479, 650, 590], ['buangan', 240, 538, 613, 538], ['skirting', 850, 576, 850, 590], ['tiang', 884, 500, 960, 500], ['rasuk', 922, 196, 922, 590], ['pintu_bilik', 60, 480, 170, 455], ['pintu_jarak', 170, 610, 240, 566]
];
