"""Dapur 2: analisa jarak dispenser dan rice cooker. Guna: THREE_JS=... CHROMIUM=... python3 jana_jarak.py"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__))
c=open(D+'/jana_curve.py').read(); exec(compile(c[:c.index('CV=scene(')].replace("__file__","sys.argv[0]"),'jana_curve','exec'))
t=ganti(tp,"dispenser(3015); nasi('S',2715)","dispenser(2860); nasi('K',2120)"); t=ganti(t,"2420,2566,1100","2500,2646,1100")
z="a,a+310,60,300,TOP,TOP+490"; assert z in t; t=t.replace(z,"a,a+310,131,340,TOP,TOP+490").replace("a,a+310,300,530","a,a+310,340,601")
V['j1']=scene('V7 Dinding sinki',(2650,3300,1650),(2650,0,1400),46); V['j2']=scene('V7 Dinding dapur gas',(3500,2300,1650),(0,2350,1150),46)
def depan(tajuk,alat,gap,col):
    X=lambda u:3365-u; Y=lambda h:1640-h; o=[f'<svg viewBox="-60 -40 830 940" style="height:92mm;margin:auto">']
    R=lambda u0,u1,h0,h1,f,s='#5b5148':o.append(f'<rect x="{X(u1)}" y="{Y(h1)}" width="{u1-u0}" height="{h1-h0}" fill="{f}" stroke="{s}" stroke-width="3"/>')
    R(2683,3347,860,1580,'#f1e2c8'); R(3347,3365,860,1580,'#cfc3b5'); R(2665,2683,860,1580,'#cfc3b5'); R(2665,3365,1580,1605,'#d6a668'); R(2665,3365,780,860,'#e1e2e4')
    for n,a,b,h,f,tc in alat: R(a,b,860,860+h,f); o.append(f'<text x="{X((a+b)/2)}" y="{Y(860+h/2)}" font-size="30" text-anchor="middle" fill="{tc}">{n}</text>')
    for a,b in gap: x=(X(a)+X(b))/2; o.append(f'<line x1="{X(a)}" x2="{X(b)}" y1="{Y(1395)}" y2="{Y(1395)}" stroke="{col}" stroke-width="5"/><line x1="{X(a)}" x2="{X(a)}" y1="{Y(1410)}" y2="{Y(1000)}" stroke="{col}" stroke-width="2" stroke-dasharray="8 6"/><line x1="{X(b)}" x2="{X(b)}" y1="{Y(1410)}" y2="{Y(1000)}" stroke="{col}" stroke-width="2" stroke-dasharray="8 6"/><text x="{x}" y="{Y(1412)}" font-size="34" font-weight="700" text-anchor="middle" fill="{col}">{abs(b-a)}</text>')
    return f'<div><h2 style="color:{col}">{tajuk}</h2>'+''.join(o)+'</svg></div>'
CSS+='td.b{color:#1d7a3a;font-weight:700}td.x{color:#b3261e;font-weight:700}td.s{color:#9a6700;font-weight:700}'
def nilai(r): return '<tr>'+''.join(f'<td class={x[0]}>{x[2:]}' if x[:2] in ('b ','x ','s ') else f'<td>{x}' for x in r)+'</tr>'
J1=[('Kiri dan kanan dispenser','100','x 22 dan 40','b 177 dan 177'),('Belakang dispenser','100','x 19','b 90 hingga 100'),('Rice cooker ke alat atau kabinet di sebelah','300','x 40 dan 32','b 300 ke oven, 586 ke dapur gas'),('Atas rice cooker ke kabinet','lagi tinggi lagi baik','s 480','b 700')]
J2=[('Sebelah dispenser (versi 7)','Dekat ruang makan','Wap kena badan dispenser, panel oak dan rak. Celah 40, tangan tak masuk untuk servis.','x Tolak'),
('Kanan sudut dispenser, bawah W2','Dekat sinki','Kiri sinki tinggal 300 sahaja. Wap kena W2.','x Tolak'),
('Bucu, tempat sekarang','Dekat sinki','Ambil tempat potong utama.','x Tolak'),
('Dulang tarik dalam base','Tersorok','Wap kena bawah meja dan kotak kalau lupa tarik. Tambah aksesori.','x Tolak'),
('<b>Kanan dapur gas, bawah tingkap</b>','Dinding jubin, tiada kayu rapat, 700 kosong di atas, dekat tingkap','Meja kosong di situ turun dari 1146 ke 586.','b Cadangan')]
M_=[('Wap pada dispenser','Boleh sebabkan kulat, titisan air dan rosak bahagian elektrik.','Pisahkan dua alat ini ke dua dinding.'),('Dispenser perlu servis atau tukar filter','Kalau rapat, alat kena dialih keluar setiap kali.','177 kiri kanan. Tangan masuk, dan alat boleh ditarik lurus ke depan.'),
('Air bocor atau menitis','Kayu kembang.','Alat duduk terus atas batu. Panel belakang bahan kalis air, pasang dengan skru supaya boleh dibuka.'),('Haba dispenser','Alat sejuk panas buang haba. Ruang tertutup buat ia kerja lebih kuat.','Depan sudut sentiasa terbuka, jangan pasang pintu.'),
('Oven dan rice cooker guna serentak','Beban tinggi pada satu soket.','Dua titik soket. Wireman tentukan litar.'),('Wap di dinding dapur gas','Jubin dan tingkap berair.','Lap sahaja. Buka tingkap masa memasak nasi.')]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    g=br.new_page(viewport=dict(width=W*2,height=H*2)); g.add_script_tag(path=os.environ['THREE_JS']); o=model(t,'_j'); im={}
    for k in ('j1','j2'): g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=o,t=[],s=[V[k]]),W*2,H*2]); im[k]='data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=90)).decode()
    dp='#2b2b2f'
    h=page('1. Dispenser dan rice cooker: jangan rapat','Pandangan depan sudut kiri. Lebar dalam 664. Unit mm.','<div class=g>'+depan('Versi 7: dua alat bersebelahan',[('Dispenser',3015,3325,490,dp,'#fff'),('Nasi',2715,2975,240,'#fff','#222')],[(3325,3347),(2975,3015),(2683,2715)],'#b3261e')+depan('Cadangan: dispenser sahaja',[('Dispenser',2860,3170,490,dp,'#fff')],[(3170,3347),(2683,2860)],'#1d7a3a')+'</div>'
    '<table style="font-size:10pt;margin-top:3mm"><tr><th>Jarak<th>Panduan pengeluar<th>Versi 7<th>Cadangan</tr>'+''.join(map(nilai,J1))+'</table><p style="font-size:8.6pt;color:#6b6058">Panduan: 100 ikut manual dispenser LG, 300 ikut manual rice cooker Tiger dan Midea. Manual model sebenar tak dijumpai, jadi semak buku manual klien. Untuk ikut panduan, dua alat bersebelahan perlukan lebar lebih kurang 1270.</p>')
    h+=page('2. Di mana rice cooker patut duduk','Dan masalah lain yang mungkin timbul.','<table style="font-size:9.8pt"><tr><th style="width:24%">Tempat<th style="width:28%">Baik<th>Masalah<th style="width:12%">Keputusan</tr>'+''.join(map(nilai,J2))+'</table><h2>Masalah lain dan penyelesaian</h2><table style="font-size:9.8pt"><tr><th style="width:24%">Perkara<th style="width:34%">Kesan<th>Penyelesaian</tr>'+''.join(map(nilai,M_))+'</table>')
    h+=gambar('3. Sudut kiri: dispenser sahaja','Dilukis dengan gerbang penuh. Curve rendah pun boleh guna susunan yang sama.','j1',im['j1'],[
    ('L',(3017,530,1240),'Dispenser di tengah','177 kosong kiri dan kanan untuk angin dan servis.'),('L',(3117,50,1500),'Soket sedia ada','Atas dispenser, jadi plug senang dicabut.'),('L',(2948,570,650),'B1: laci','Sudu garfu, kopi dan teh. Beras pindah ke B8.'),
    ('R',(2720,330,1592),'Rak pertama','230 di atas dispenser. Naikkan rak kalau air diisi dari atas.'),('R',(2330,400,865),'660 kosong','Kiri sinki tak berubah.')])
    h+=gambar('4. Dinding dapur gas: rice cooker dan oven','Dua alat panas satu dinding, jauh dari dispenser.','j2',im['j2'],[
    ('L',(300,1800,862),'586 kosong','Letak periuk panas. Tempat potong utama kekal di antara sinki dan dapur gas.'),('L',(470,2250,1000),'Rice cooker','Wap naik bebas, 700 ke kabinet atas. Bawah tingkap.'),
    ('R',(300,2530,862),'300 antara dua alat','Wap tak kena oven. Tempat letak mangkuk nasi.'),('R',(34,2573,1143),'Soket','Dua titik, di celah antara alat supaya tak kena wap.'),('R',(386,2900,1000),'Oven','Tak berubah.'),('R',(570,2800,200),'B8: laci bawah','Beras, dekat rice cooker. Blender pindah ke B1.')])
    g=br.new_page(); g.set_content(f'<meta charset=utf-8><style>{CSS}</style>'+h); g.pdf(path=D+'/dapur-2-analisa-jarak.pdf',prefer_css_page_size=True,print_background=True); br.close()
