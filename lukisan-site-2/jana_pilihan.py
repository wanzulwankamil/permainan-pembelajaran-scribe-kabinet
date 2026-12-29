"""Dapur 2: analisa ergonomik dan empat tempat untuk oven / rice cooker. Varian dibina daripada sketchup/v6.py.
Guna: THREE_JS=<bundle render.js> CHROMIUM=... python3 jana_pilihan.py"""
import os,sys,json,subprocess,tempfile,base64
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); SK=D+'/sketchup/'
j6=open(D+'/jana_v6.py').read(); exec(compile(j6[:j6.index('def plan():')].replace("__file__","sys.argv[0]"),'jana_v6','exec'))
src=open(SK+'v6.py').read()
a=src.index("s=grp('Stesen alat 700',C2)"); b=src.index("s=grp('Wall dinding dapur gas',C2)")
c=src.index("s=grp('Dispenser 310x470x490',AL)"); d=src.index("# --- pintu ---")
ALAT='''
def dispenser(a):
    s=grp('Dispenser 310x470x490',AL); box(s,'Badan',a,a+310,60,300,TOP,TOP+490,'Putih alat'); box(s,'Kepala',a,a+310,300,530,TOP+270,TOP+490,'Hitam'); box(s,'Tapak',a,a+310,300,530,TOP,TOP+40,'Putih alat')
def oven(k,a,h):
    s=grp('Oven 500x320x280',AL); bx(s,'Badan',k,a,a+500,60,380,h,h+280,'Hitam'); bx(s,'Kaca',k,a+10,a+365,380,386,h+30,h+250,'Kuali'); bx(s,'Tombol',k,a+385,a+490,380,388,h+30,h+250,'Aksesori kelabu')
def nasi(k,a):
    s=grp('Rice cooker 260x380x240',AL); bx(s,'Badan',k,a,a+260,100,480,TOP,TOP+200,'Putih alat'); bx(s,'Penutup',k,a+10,a+250,110,470,TOP+200,TOP+240,'Aksesori kelabu')
def menara(k,a,rak=True):
    s=grp('Stesen alat 700',C2); O='Oak jalur'
    bx(s,'Tepi',k,a,a+18,T,445,TOP,LO,O); bx(s,'Tepi',k,a+682,a+700,T,445,TOP,LO,O); bx(s,'Belakang',k,a+18,a+682,T,31,TOP,LO,'Oak belakang')
    if rak: bx(s,'Rak oven',k,a+18,a+682,31,445,1200,1218,O)
    for i in range(20): bx(s,'Jalur kayu',k,a+25+i*33,a+46+i*33,31,41,TOP,1200 if rak else LO,O)
    if rak: oven(k,a+100,1228); nasi(k,a+320)
'''
PIL=dict(A="menara('S',2665); dispenser(2310)\n",B="menara('S',25); dispenser(2990)\n",C="menara('K',2532); dispenser(2990)\n",
D="menara('S',2665,False); dispenser(3015); nasi('S',2715); oven('K',2680,TOP)\ns=grp('Soket',AL); box(s,'Soket sedia ada',3032,3202,41,50,1455,1543,'Aksesori chrome'); box(s,'Soket meja dapur gas',T,T+9,2420,2566,1100,1186,'Aksesori chrome')\n")
def model(k):
    t=src[:a]+src[b:c]+ALAT+PIL[k]+src[d:]
    if k!='A': t=t.replace("('LED oven',2700,3330,1580),('LED rice cooker',2700,3330,1200)","('LED W1',2700,3330,1580)")
    n='_pilihan'; open(SK+n+'.py','w').write(t); J=tempfile.mktemp('.json')
    try: subprocess.run([sys.executable,SK+'shim.py',J,n],check=True); return json.load(open(J))
    finally: os.remove(SK+n+'.py'); os.path.exists(J) and os.remove(J)
CU=((3700,3900,1700),(1230,1000,1250),66); V['utama']=scene('V6 Keseluruhan',*CU)
V['kiri']=scene('V6 Dinding sinki',(2700,3300,1650),(2500,0,1130),46); V['kanan']=scene('V6 Dinding dapur gas',(3500,2300,1650),(0,2350,1150),46)
CSS+='td.b{color:#1d7a3a;font-weight:700}td.x{color:#b3261e;font-weight:700}td.s{color:#9a6700;font-weight:700}'
def nilai(r): return '<tr><td>'+r[0]+''.join(f'<td class={x[0]}>{x[2:]}' for x in r[1:])+'</tr>'
T1=[('Kosong di kiri sinki (sekurang-kurangnya 460)','x 305','b 985','b 985','b 660'),('Kosong di kanan sinki (sekurang-kurangnya 610)','b 675 + bucu','x 570, bucu hilang','b 675 + bucu','b 675 + bucu'),
('Kosong di kanan dapur gas','b 1698','b 1698','s 998','b 1146'),('Tapak oven dari lantai (siku lebih kurang 990)','s 1228','s 1228','s 1228','b 860'),
('Cahaya tingkap dapur gas','b tak terganggu','b tak terganggu','x 45% tertutup','b tak terganggu'),('Jarak alat ke dapur gas','b jauh','x 330','b 998','b 1146'),
('Wap rice cooker','s bawah rak oven, kena tarik','s bawah rak oven, kena tarik','s bawah rak oven, kena tarik','b 480 kosong di atas'),('Dispenser','x kena alih dekat sinki','b kekal','b kekal','b kekal'),
('Beban soket','s 3 alat di satu tempat','s dekat kawasan basah dan api','s 2 alat, soket baru','b terbahagi dua dinding'),('Kerja kayu','s menara dan rak','s menara dan rak','s menara dan rak','b tiada rak oven')]
T2=[('b OK','Tinggi meja','860','Siku wanita Malaysia purata 989 dalam satu kajian. Meja lebih kurang 130 di bawah siku, selesa untuk memotong.'),
('b OK','Sinki → dapur gas → peti','1.2, 2.6, 3.3 m. Jumlah 7.0 m','Had biasa 7.9 m. Sinki ke dapur gas dekat, jadi air panas dan bahan basah tak dibawa jauh.'),
('s Terima','Peti ke sinki','3.3 m','Had biasa 2.7 m. Peti cuma muat di situ. Meja di tengahnya jadi tempat singgah.'),
('x Betulkan','Kiri sinki','305','Dispenser terlalu rapat. Tiada tempat letak pinggan kotor. Pilihan D jadikan 660.'),
('x Betulkan','Oven dalam menara','1228','Lebih kurang 240 di atas siku. Dulang panas berat di lengan. Pilihan D turunkan ke 860.'),
('s Terima','Rak atas dalam wall','1980','Orang 1.6 m perlu bangku kecil. Simpan barang jarang guna.'),
('b OK','Rak pinggan atas','1625 dan 1840','Pinggan harian boleh dicapai tanpa bangku.'),
('b OK','Laci dan rak tarik','B1, B2, B6, B8','Barang datang ke depan, tak perlu mencangkung mencari di belakang.'),
('s Ukur','Laluan ke meja makan','belum diukur','Laci keluar 450. Perlu sekurang-kurangnya 1070 dari muka kabinet ke kerusi. Meja makan dalam foto nampak dekat.')]
def main():
    im={}
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        g=br.new_page(viewport=dict(width=W*2,height=H*2)); g.add_script_tag(path=os.environ['THREE_JS'])
        for k in 'ABCD':
            o=model(k)['o']
            for v in (('utama','kiri','kanan') if k=='D' else ('utama',)):
                g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=o,t=[],s=[V[v]]),W*2,H*2]); im[k+v]='data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=90)).decode()
        kad=lambda k,t,s,col:f'<div><h2 style="color:{col};margin:0 0 1mm">{k}. {t}</h2><img src="{im[k+"utama"]}" style="width:100%;height:71mm;object-fit:cover;object-position:50% 58%;display:block"><div style="font-size:9pt;line-height:1.3;margin-top:1mm">{s}</div></div>'
        h=page('1. Empat tempat untuk oven dan rice cooker','Semua pilihan dibina dalam model yang sama, ikut ukuran site dan saiz sebenar alat.','<div class=g style="gap:3mm 6mm">'
        +kad('A','Menara di kiri sinki (versi 6)','Kemas, tapi dispenser tertolak ke sinki. Tinggal 305 untuk pinggan kotor.','#9a6700')+kad('B','Menara di bucu','Tempat potong terbaik hilang. Alat cuma 330 dari dapur gas. Lebih kurang macam keadaan sekarang.','#b3261e')
        +kad('C','Menara di kanan dapur gas','Hampir separuh tingkap tertutup. Ruang letak barang dari peti pun hilang.','#b3261e')+kad('D','Pisahkan ikut fungsi (cadangan)','Air dan nasi di kiri. Oven atas meja, dekat peti. Tiada menara tinggi.','#1d7a3a')+'</div>')
        h+=page('2. Perbandingan ikut ukuran','Unit mm. Hijau = baik. Kuning = boleh terima. Merah = masalah. Had minimum ikut panduan reka bentuk dapur NKBA.',
        '<table style="font-size:9.6pt"><tr><th style="width:28%">Perkara<th>A. Kiri sinki<th>B. Bucu<th>C. Kanan dapur gas<th>D. Pisah (cadangan)</tr>'+''.join(map(nilai,T1))+'</table>'
        '<div class=g><div><h2>Jawapan untuk klien</h2><ul style="font-size:9.6pt;line-height:1.4"><li><b>Kenapa bukan bucu?</b> Bucu ialah tempat potong, antara sinki dan dapur gas. Kalau alat duduk di situ, kita terpaksa memotong di tempat lain dan ulang-alik setiap kali masak.<li><b>Kenapa bukan menara di kanan dapur gas?</b> Di situ ada tingkap. Menara akan tutup hampir separuh cahaya dan angin.<li><b>Kenapa air dan nasi di kiri?</b> Ia diguna masa makan, bukan masa masak. Orang lain boleh ambil air tanpa masuk kawasan api.</ul></div>'
        '<div><h2>Kelemahan pilihan D</h2><ul style="font-size:9.6pt;line-height:1.4"><li>Meja kosong di kanan dapur gas turun dari 1698 ke 1146. Masih cukup untuk satu orang sediakan makanan.<li>Barang dari peti diletak lepas oven, lebih kurang 570 dari peti.<li>Oven nampak atas meja, tak tersorok dalam menara.<li>Perlu satu soket baru di dinding dapur gas. Dalam versi 6 pun soket ini memang ada.</ul></div></div>')
        h+=gambar('3. Pilihan D: dinding sinki','Dispenser kekal di tempat asal, bawah soket sedia ada.','kiri',im['Dkiri'],[
        ('L',(3170,530,1230),'Dispenser','Tempat asal. 230 kosong di atasnya. Semak cara isi air.'),('L',(3117,50,1500),'Soket sedia ada','Tarik ke muka panel oak. Cukup untuk dispenser dan rice cooker.'),('L',(2948,570,650),'B1: 3 laci','Sudu garfu dan beras, tepat di bawah rice cooker.'),
        ('R',(2845,480,990),'Rice cooker','480 kosong di atasnya. Tarik ke depan sikit masa memasak.'),('R',(2330,400,865),'660 kosong','Letak pinggan kotor sebelum basuh. Dalam versi 6 cuma 305.'),('R',(2465,364,1800),'W1 dan W2','Cawan dan kopi atas dispenser. Tak berubah.'),('R',(2398,570,300),'B2: rak pinggan bawah','Terus di sebelah sinki.')])
        h+=gambar('4. Pilihan D: dinding dapur gas','Oven atas meja, bawah aras tingkap.','kanan',im['Dkanan'],[
        ('L',(330,1154,872),'Dapur gas','Hood dan 2 pintu lurus tak berubah.'),('L',(330,1900,862),'1146 kosong','Letak periuk panas, dan ruang kedua untuk sediakan makanan.'),
        ('R',(0,2700,1500),'Tingkap bebas','Atas oven 1140, bawah tingkap 1272. Cahaya tak dihalang.'),('R',(386,2900,1010),'Oven','Tapak 860, bawah paras siku. Dulang panas keluar terus ke meja.'),('R',(34,2493,1143),'Soket oven','Satu soket sendiri, beban tak berkongsi dengan dispenser.'),('R',(570,2800,300),'B8: 3 laci','Laci bawah untuk loyang dan blender.')])
        h+=page('5. Semakan ergonomik seluruh dapur','Versi 6 disemak semula. Unit mm.','<table style="font-size:10pt"><tr><th>Keputusan<th>Perkara<th>Ukuran<th>Catatan</tr>'+''.join(f'<tr><td class={a[0]}>{a[2:]}<td><b>{b}</b><td>{c}<td>{d}</tr>' for a,b,c,d in T2)+'</table><p style="font-size:8.6pt;color:#6b6058;line-height:1.4">Panduan umum: NKBA Kitchen Planning Guidelines (melalui sumber sekunder). Tinggi siku: kajian Universiti Pertanian Malaysia, 52 wanita, purata tinggi 1590. Kalau tinggi pengguna sebenar jauh berbeza, ukur siku dan bahu dia, kemudian semak semula.</p>')
        g=br.new_page(); g.set_content(f'<meta charset=utf-8><style>{CSS}</style>'+h); g.pdf(path=D+'/dapur-2-analisa-alat.pdf',prefer_css_page_size=True,print_background=True); br.close()
main()
