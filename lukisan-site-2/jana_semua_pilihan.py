"""Dapur 2: semua pilihan tempat oven, rice cooker dan dispenser, dengan analisa. Guna: THREE_JS=... CHROMIUM=... python3 jana_semua_pilihan.py"""
import os,sys,json,subprocess,tempfile,base64
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); SK=D+'/sketchup/'
def muat(f,tanda):
    n={'__file__':D+'/'+f,'__name__':'bahagian'}; s=open(D+'/'+f).read(); exec(compile(s[:s.index(tanda)],f,'exec'),n); return n
kv=muat('jana_dua_petak.py','\nCV=scene('); jr=muat('jana_jarak.py',"\nV['j1']"); sb=muat('jana_sebelah.py','\nCV=scene('); pl=muat('jana_pilihan.py','\ndef model(k)')
def abc(k):
    t=pl['src'][:pl['a']]+pl['src'][pl['b']:pl['c']]+pl['ALAT']+pl['PIL'][k]+pl['src'][pl['d']:]
    return t if k=='A' else t.replace("('LED oven',2700,3330,1580),('LED rice cooker',2700,3330,1200)","('LED W1',2700,3330,1580)")
PETAK='''s=grp('Petak oven',C2); O='Oak jalur'; A=2596; B=3232; r=90; hi=1232
lk=[(B-18-r+r*math.cos(math.pi*i/24),hi-r+r*math.sin(math.pi*i/24)) for i in range(13)]+[(A+18+r+r*math.cos(math.pi*i/24),hi-r+r*math.sin(math.pi*i/24)) for i in range(12,25)]
bx(s,'Tepi 1','K',A,A+18,T,400,TOP,1250,'Greige'); bx(s,'Tepi 2','K',B-18,B,T,400,TOP,1250,'Greige'); bx(s,'Atas','K',A+18,B-18,T,400,1232,1250,'Greige'); bx(s,'Belakang','K',A+18,B-18,T,31,TOP,1232,'Oak belakang')
for i in range(18): bx(s,'Jalur kayu','K',A+22+i*33,A+43+i*33,31,41,TOP,1232,O)
ext(s,'Muka curve','u',400,420,[(B,TOP),(B,1250),(A,1250),(A,TOP),(A+18,TOP)]+lk[::-1]+[(B-18,TOP)],[],'Greige')
'''
best=kv['ganti'](kv['r1'],"oven('K',2680,TOP)","oven('K',2664,TOP)\n"+PETAK)
# no, nama, kod, data: kiri sinki, kanan dapur gas, celah dispenser, wap, tapak oven, simpanan, fungsi, estetik, ulasan
P=[('1','Menara kiri sinki',abc('A'),'x 305','b 1698','x 45','x bawah rak oven','s 1228','b 1100',2,4,'Kemas, tapi pinggan kotor tiada tempat.'),
('2','Menara di bucu',abc('B'),'b 985','b 1698','b terbuka','x bawah rak oven','s 1228','b 1100',1,2,'Tempat potong utama hilang.'),
('3','Menara kanan dapur gas',abc('C'),'b 985','s 998','b terbuka','x bawah rak oven','s 1228','b 1100',2,2,'Tutup 45% tingkap.'),
('4','Satu petak, dispenser + rice cooker',open(SK+'v7.py').read(),'b 660','b 1146','x 22 dan 40','x 40 ke dispenser','b 860','b 1100',2,4,'Cantik, tapi terlalu rapat.'),
('5','Rice cooker + oven di dinding dapur gas',jr['t'],'b 660','b 586','b 177','b 300, bawah tingkap','b 860','s 400',5,4,'Paling berfungsi. Dua alat nampak atas meja.'),
('6','Bersebelahan, panel gerbang tanpa kaki',sb['m1'],'b 460','b 1146','b 290, kiri terbuka','s 290','b 860','s 400',4,3,'Ringan, tapi tiada panel mengapit.'),
('7','Oven + dispenser dalam panel',kv['q'],'x 350','b 1140','s 50 hingga 60','b 300, sebelah peti','b 860','x tiada',2,4,'Haba oven rapat dengan dispenser.'),
('8','Dispenser dalam gerbang, rice cooker di luar',kv['p1'],'b 460','b 1146','b 100','s 94, ada panel','b 860','s 554',4,4,'Seimbang. Rice cooker nampak tergantung sendiri.'),
('9','Dua petak, curve rendah',kv['r1'],'b 460','b 1146','b 100','s 38, ada pemisah','b 860','b 1100',4,4,'Semua kabinet atas kekal. Oven masih terdedah.'),
('10','Dua petak, gerbang penuh',kv['g1'],'b 460','b 1146','b 100','s 38, ada pemisah','b 860','s 554',3,5,'Paling dekat dengan gambar client. Kurang simpanan.'),
('11','Dua petak curve rendah + petak oven',best,'b 460','b 1062','b 100','s 38, ada pemisah','b 860','b 1100',4,5,'Bentuk curve berulang di dua hujung. Semua alat ada tempat.')]
E_=dict(kv); scene,page,gambar,model,V,W,H=[kv[k] for k in ('scene','page','gambar','model','V','W','H')]
CU=scene('V7 Keseluruhan',(3700,3900,1700),(1230,1000,1250),66)
V['s1']=scene('V7 Dinding sinki',(2550,3300,1650),(2600,0,1350),44); V['j2']=scene('V7 Dinding dapur gas',(3500,2300,1650),(0,2350,1150),46)
nl=kv['nl']; bt=lambda n:'●'*n+'○'*(5-n)
with ThreadPoolExecutor(4) as ex: O=list(ex.map(lambda x:model(x[2],'_sp'+x[0]),P))
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    def foto(o,v,k):
        g=br.new_page(viewport=dict(width=W*k,height=H*k)); g.add_script_tag(path=os.environ['THREE_JS']); g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=o,t=[],s=[v]),W*k,H*k]); x='data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=88)).decode(); g.close(); return x
    im=[foto(o,CU,1) for i,o in enumerate(O)]; f1,f2=foto(O[10],V['s1'],2),foto(O[10],V['j2'],2)
    kad=lambda i:(lambda x:f'<div><h2 style="margin:0 0 1mm;font-size:10pt">{x[0]}. {x[1]}</h2><img src="{im[i]}" style="width:100%;height:56mm;object-fit:cover;object-position:50% 60%;display:block"><div style="font-size:9pt;margin-top:1mm">Fungsi <b>{bt(x[9])}</b> &nbsp; Estetik <b>{bt(x[10])}</b><br>{x[11]}</div></div>')(P[i])
    grid=lambda r:'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:5mm">'+''.join(map(kad,r))+'</div>'
    h=page('1. Semua pilihan, 1 hingga 6','Markah 1 hingga 5 ialah penilaian reka bentuk, bukan ukuran.',grid(range(6)))+page('2. Semua pilihan, 7 hingga 11','Pilihan 11 baru: pilihan 9 ditambah petak untuk oven.',grid(range(6,11)))
    h+=page('3. Perbandingan','Unit mm. Hijau = baik. Kuning = boleh terima. Merah = masalah.','<table style="font-size:8.8pt"><tr><th style="width:23%">Pilihan<th>Kosong kiri sinki<th>Kosong kanan dapur gas<th>Tepi dispenser<th>Rice cooker dan wap<th>Tapak oven<th>Wall tertutup kiri tingkap<th>Fungsi<th>Estetik</tr>'+''.join(nl([f'<b>{x[0]}</b>. {x[1]}']+list(x[3:9])+[str(x[9]),str(x[10])]) for x in P)+'</table>'
    '<div class=g><div><h2>Tempat lain yang ditolak</h2><ul style="font-size:9.4pt"><li><b>Oven dalam base:</b> terlalu rendah, kena tunduk, dan set laci hilang.<li><b>Oven dalam wall atas tingkap:</b> tapak 1800, bahaya angkat dulang panas.<li><b>Kabinet tinggi sebelah peti:</b> baki ruang cuma 150.<li><b>Rice cooker atas dulang tarik dalam base:</b> wap kena bawah meja.</ul></div><div><h2>Tiga terbaik</h2><ul style="font-size:9.4pt"><li><b>11:</b> imbangan terbaik antara fungsi dan rupa. Cadangan utama.<li><b>5:</b> paling berfungsi, wap langsung tak kena kayu. Pilih kalau client masak nasi banyak setiap hari.<li><b>10:</b> paling dekat dengan gambar client. Pilih kalau dia sanggup kurang simpanan.</ul></div></div>')
    h+=gambar('4. Cadangan 11: dinding sinki','Dua petak, satu untuk dispenser dan satu untuk rice cooker.','s1',f1,[
    ('L',(3092,601,1240),'Dispenser','100 kosong kiri dan kanan untuk angin dan servis.'),('L',(3092,365,1568),'Curve rendah','Jejari 255, dengan panel oak dan LED. Titik tarikan pertama.'),('L',(3092,365,1950),'W1 546 dan W2 554','Simpanan tertutup kekal.'),
    ('R',(2828,560,1200),'Panel pemisah','Halang wap dari dispenser.'),('R',(2650,590,960),'Rice cooker','Tarik ke depan semasa memasak nasi. Belakangnya jubin.'),('R',(2235,420,861),'460','Minimum kiri sinki, dikekalkan.')])
    h+=gambar('5. Cadangan 11: dinding dapur gas','Petak oven ulang bentuk curve yang sama, tapi rendah.','j2',f2,[
    ('L',(420,2914,1240),'Petak oven 636','Bucu bulat jejari 90, belakang oak. Titik tarikan kedua.'),('L',(400,2000,862),'1062 kosong','Letak periuk panas dan bahan dari peti.'),
    ('R',(250,2800,1251),'Atas petak 1250','Rak kecil untuk balang. Tingkap mula pada 1272, jadi cahaya tak terhalang.'),('R',(388,2850,1000),'Oven','50 di tepi, 92 di atas. Semak manual oven dulu.'),('R',(34,2493,1143),'Soket','Di luar petak, senang dicapai. Wayar masuk ikut lubang di panel tepi.')])
    g=br.new_page(); g.set_content(f'<meta charset=utf-8><style>{kv["CSS"]}</style>'+h); g.pdf(path=D+'/dapur-2-semua-pilihan.pdf',prefer_css_page_size=True,print_background=True); br.close()
