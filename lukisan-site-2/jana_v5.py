"""Dapur 2, versi 5: gaya gambar client + aksesori katalog RENO. Imej dari model SketchUp yang sama (sketchup/v5.py).
Guna: THREE_JS=<bundle render.js> CHROMIUM=... python3 jana_v5.py"""
import os,sys,json,math,base64,subprocess,tempfile
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); W,H=1040,860
J=tempfile.mktemp('.json'); subprocess.run([sys.executable,D+'/sketchup/shim.py',J],check=True); M=json.load(open(J)); os.remove(J)
sc={s['n']:s for s in M['s']}
def P(u,w,h): return [(4380-u)/25.4,(4362-w)/25.4,h/25.4]
def scene(n,e,t,f): return dict(sc[n],e=P(*e),q=P(*t),f=f)
KR='Dinding kanan dan kiri'
CS=((1900,4900,1600),(1900,0,1600),45); CK=((4260,2230,1600),(0,2230,1600),52)
V=dict(utama=scene('V5 Macam gambar client',(3150,6300,1600),(1660,900,1590),47),sinki=scene('V5 Dinding sinki',*CS),dapur=scene('V5 Dinding dapur gas',*CK),sinkib=scene('V5 Sinki buka',*CS),dapurb=scene('V5 Dapur gas buka',*CK))
def proj(s,p):
    e,q=s['e'],s['q']; sub=lambda a,b:[x-y for x,y in zip(a,b)]; dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    cr=lambda a,b:[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]; nr=lambda a:[x/math.sqrt(dot(a,a)) for x in a]
    f=nr(sub(q,e)); r=nr(cr(f,[0,0,1])); u=cr(r,f); d=sub(P(*p),e); z=dot(d,f); k=H/2/math.tan(math.radians(s['f']/2))
    return W/2+k*dot(d,r)/z, H/2-k*dot(d,u)/z
CSS='''@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Arial,Helvetica,sans-serif;color:#2b2622}
.p{width:297mm;height:209.5mm;padding:7mm 8mm 5mm;page-break-after:always;position:relative;overflow:hidden}.p:last-child{page-break-after:auto}
h1{font-size:15pt;margin:0;font-weight:700}.k{font-size:8.5pt;color:#6b6058;margin:1mm 0 2mm}svg{display:block}
table{border-collapse:collapse;width:100%;font-size:8.6pt}td,th{border-bottom:.3mm solid #d9d0c5;padding:1.35mm 1.6mm;text-align:left;vertical-align:top}th{background:#efe8df;font-size:8pt}
.g{display:grid;grid-template-columns:1fr 1fr;gap:6mm}h2{font-size:10.5pt;margin:3mm 0 1.2mm;color:#8a6420}.n{text-align:right;white-space:nowrap}li{margin-bottom:.9mm}ul,ol{margin:0;padding-left:5mm;font-size:8.8pt;line-height:1.3}'''
def bungkus(t,n):
    o=[];l=''
    for w in t.split():
        if len(l)+len(w)+1>n: o.append(l);l=w
        else: l=(l+' '+w).strip()
    return o+[l]
def page(t,k,b): return f'<div class=p><h1>{t}</h1><div class=k>{k}</div>{b}</div>'
def gambar(t,k,v,img,notes,warna='#8a6420'):
    """notes: (sisi, titik uwh, tajuk, isi)."""
    X0=205; TW=W+2*X0; o=[f'<svg viewBox="0 0 {TW} {H+10}" style="width:279mm">',f'<image href="{img}" x="{X0}" y="0" width="{W}" height="{H}"/>']
    for sd in 'LR':
        ns=[]
        for n in notes:
            if n[0]==sd:
                x,y=proj(V[v],n[1]); ns.append((y,x+X0,n[2],bungkus(n[3],33)))
        ns.sort(key=lambda a:a[0]); hs=[20+13*len(a[3]) for a in ns]; gap=8; ys=[];y=4
        for a,h in zip(ns,hs): y=max(y,a[0]-h/2); ys.append(y); y+=h+gap
        lim=H-2
        for i in range(len(ns)-1,-1,-1): ys[i]=min(ys[i],lim-hs[i]); lim=ys[i]-gap
        for (py,px,tt,ls),y,h in zip(ns,ys,hs):
            assert X0-1<=px<=X0+W+1 and 0<=py<=H and y>=0,(tt,px,py,y)
            x=2 if sd=='L' else TW-X0+7; xe=X0-6 if sd=='L' else TW-X0+6; ym=y+h/2
            o.append(f'<path d="M{xe} {ym}L{px} {py}" stroke="#fff" stroke-width="3" fill="none" opacity=".75"/><path d="M{xe} {ym}L{px} {py}" stroke="{warna}" stroke-width="1.3" fill="none"/><circle cx="{px}" cy="{py}" r="4" fill="{warna}" stroke="#fff" stroke-width="1.2"/>')
            o.append(f'<rect x="{x}" y="{y}" width="{X0-9}" height="{h}" rx="3" fill="#faf6f0" stroke="#d9d0c5"/><text x="{x+6}" y="{y+13}" font-size="11.5" font-weight="700" fill="{warna}">{tt}</text>'+''.join(f'<text x="{x+6}" y="{y+26+13*i}" font-size="10.6" fill="#2b2622">{l}</text>' for i,l in enumerate(ls)))
    return page(t,k,''.join(o)+'</svg>')
# ---------- plan ----------
def plan(t,k,wall):
    vb=(-330,-560,5080,4440); o=[f'<svg viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" style="height:183mm;margin:auto">']
    X=lambda u:4000-u; Y=lambda w:w
    def r(u0,u1,w0,w1,f='#fff',s='#5b5148',sw=5,da=''): o.append(f'<rect x="{X(max(u0,u1))}" y="{min(w0,w1)}" width="{abs(u1-u0)}" height="{abs(w1-w0)}" fill="{f}" stroke="{s}" stroke-width="{sw}" {"stroke-dasharray=%r"%da if da else ""}/>')
    def tx(u,w,s,z=62,c='#2b2622',rot=0,b=0): o.append(f'<text x="{X(u)}" y="{w}" font-size="{z}" fill="{c}" text-anchor="middle" dominant-baseline="middle" font-weight="{700 if b else 400}" {f"transform=%crotate({rot} {X(u)} {w})%c"%(34,34) if rot else ""}>{s}</text>')
    def dim(ax,a,b,c,lb=None,z=50,off=0):
        L=lambda x1,y1,x2,y2:o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0b5cad" stroke-width="4"/>'); lb=lb or f'{abs(b-a):g}'
        if ax=='u':
            L(X(a),c,X(b),c); [L(X(q),c-26,X(q),c+26) for q in (a,b)]; tx((a+b)/2,c-36-off,lb,z,'#0b5cad')
        else:
            L(X(c),a,X(c),b); [L(X(c)-26,q,X(c)+26,q) for q in (a,b)]; tx(c+36+off,(a+b)/2,lb,z,'#0b5cad',-90)
    r(-150,4000,-150,0,'#8f8a84'); r(-150,0,0,3850,'#8f8a84')
    G='#d9cbb8'; CR='#f7f1e8'; F='#b9a386'
    if not wall:
        r(0,3365,0,609,'none','#999',4,'24 16'); r(0,620,609,3232,'none','#999',4,'24 16')
        r(985,1093,0,482,'#aaa59d'); r(0,483,1611,1721,'#aaa59d'); r(3258,3365,0,609,'#aaa59d'); r(0,620,3124,3232,'#aaa59d')
        for c,a,b,s in (('B1',2641,3241,'rak'),('B2',2041,2641,'pinggan'),('B3',1111,2041,'bawah sinki'),('B4',633,983,'3 laci')): r(a,b,10,550,CR); r(a,b,550,570,G); tx((a+b)/2,230,c,95,b=1); tx((a+b)/2,340,s,56)
        for c,a,b,s in (('B5',235,1155,'magic corner'),('GAS',1155,1605,'tong gas'),('B6',1733,1933,'botol'),('B7',1933,2583,'kuali'),('B8',2583,3083,'3 laci')): r(10,550,a,b,CR); r(550,570,a,b,G); tx(290,(a+b)/2-25,c,80 if b-a<300 else 95,b=1); tx(290,(a+b)/2+50,s,52)
        for a,b in ((3241,3258),(983,1111),(570,633)): r(a,b,550,570,F)
        for a,b in ((570,705),(1605,1733),(3083,3124)): r(550,570,a,b,F)
        q=0
        for a,b in ((3241,3258),(2641,3241),(2041,2641),(1111,2041),(983,1111),(633,983),(570,633)): dim('u',a,b,-230,z=46); 
        for a,b in ((570,705),(705,1155),(1155,1605),(1605,1733),(1733,1933),(1933,2583),(2583,3083),(3083,3124)): dim('w',a,b,-330,z=46)
        dim('u',0,3365,-400,'meja 3340 + jubin 25'); r(0,640,3310,3850,'#e8e8e8'); tx(320,3580,'peti sejuk',70)
        tx(2300,1450,'Muka pintu 570 dari dinding, 39 belakang tepi meja sinki',62,'#6b6058'); tx(2300,1550,'Kelabu = kaki dan tiang batu. Coklat = panel filler.',62,'#6b6058'); tx(2300,1650,'Kotak 690 tinggi, atas tapak batu 75.',62,'#6b6058')
    else:
        r(2725,3365,33,345,'#e9cfa5'); r(2725,3365,345,365,G); tx(3045,190,'Gerbang',72,b=1)
        for c,a,b,s in (('W1',2255,2725,'1 pintu'),('W2',1065,2255,'atas tingkap'),('W3',465,1065,'rak pinggan')): r(a,b,25,345,CR); r(a,b,345,365,G); tx((a+b)/2,150,c,90,b=1); tx((a+b)/2,250,s,54)
        for c,a,b,s in (('W4',25,704,'bucu'),('W5',704,1604,'atas hood'),('W6',1604,2404,'2 pintu'),('W7',2404,3204,'2 pintu')): r(25,345,a,b,CR); r(345,365,max(a,385),b,G); tx(185,(a+b)/2-25,c,90,b=1); tx(185,(a+b)/2+55,s,50)
        r(365,465,345,365,F); r(345,365,365,385,F); r(345,365,3204,3234,F); r(0,620,3234,3252,G); r(10,600,3252,3850,CR); r(600,620,3252,3850,G); tx(300,3560,'T1',90,b=1); tx(300,3650,'atas peti, 950',54)
        for a,b in ((2725,3365),(2255,2725),(1065,2255),(465,1065),(365,465)): dim('u',a,b,-230,z=46)
        for a,b in ((385,704),(704,1604),(1604,2404),(2404,3204),(3204,3234)): dim('w',a,b,-330,z=46)
        dim('u',0,3365,-400,'3365'); dim('w',0,365,1900 if 0 else 3480,'365',off=0)
        for i,l in enumerate(('Muka pintu wall 365 dari dinding. T1 620, rata dengan panel peti.','Bawah W1, W3, W4: 1580 dari lantai (720 dari meja).','Bawah W2: 2400. Bawah W6, W7: 1800. Bawah hood: 1580.','Atas semua kotak 3180, filler 50 ke siling 3230.','T2: pintu 132 di kanan peti, untuk penyapu.')): tx(2250,1450+i*100,l,60,'#6b6058')
    return page(t,k,''.join(o)+'</svg>')
AKS=[('c','Rak pinggan bawah 600','RE30160+31160','9','564 × 455 × 175, 2 tingkat','B2, kiri sinki','dalam 564, depth 540 (min 470)',798),
('d','Rak botol 200','RENO 200','4','160 × 480 × 620','B6, kanan dapur gas','dalam 164, depth 540 (min 485)',296),
('e','Tempat tarik kuali','TS02 RN-6','49','140 × 460 × 110, 15 kg','B7, kanan rak botol','gantung bawah papan atas',130),
('f','Tempat tarik gas','AR-14GC','46','330 × 470 × 45, 35 kg','bawah dapur gas, kanan','bukaan bersih 432',176),
('g','Rak pinggan atas 600','304-600','35','525–575 × 250 × 325, SUS304','W3, kanan tingkap sinki','dalam 564, depth 314',110),
('h','3 tier drawer soft close','RN-690-84 + 2 × RN-690-167','43','panjang 500, 40 kg','B4 dan B8 (2 set)','depth 540; RM360 satu set',720),
('i','Tray sudu dan garfu','C450K','52','390 × 485 × 60, boleh potong ke 350','laci atas B8','tapak laci 389 × 476',42),
('j','Lampu atas dan bawah','tiada dalam katalog','–','strip LED warm white 3000K','gerbang, bawah wall, bawah bibir meja','beli berasingan',None),
('+','Magic corner (tambahan)','AG900/02','13','620 × 480 × 563','B5, bucu','kotak 920, pintu 450 (min 900 / 450 / 500)',1100)]
def aksesori():
    tot=sum(a[7] or 0 for a in AKS); rows=''.join(f'<tr><td><b>{a}</b><td><b>{b}</b><td>{c}<td class=n>{d}<td>{e}<td>{f}<td>{g}<td class=n>{h if h is not None else "–"}</tr>' for a,b,c,d,e,f,g,h in AKS)
    return page('6. Senarai aksesori RENO','Harga ialah harga senarai dalam katalog RENO 2026 untuk rujukan. Huruf ikut senarai yang diberi.',
    f'<table><tr><th><th>Item<th>Kod RENO<th class=n>Muka katalog<th>Saiz produk W × D × H (mm)<th>Tempat<th>Semakan muat<th class=n>RM</tr>{rows}<tr><td><td colspan=6><b>Jumlah ikut harga katalog, tanpa LED, engsel dan pemegang</b><td class=n><b>{tot:,}</b></tr></table>'
    '<div class=g><div><h2>Kenapa model ini</h2><ul><li><b>RE301, bukan Vortex VX600-TC:</b> memang rak pinggan dan mangkuk, dan RM102 lebih murah.<li><b>SUS304, bukan SUS202:</b> beza RM52, lebih tahan karat untuk pinggan basah.<li><b>B8 dibuat 500, bukan 450:</b> dalam laci Slimline 450 cuma 339 lebar, tray C450K tak masuk.<li><b>Magic corner AG900/02:</b> tinggi 563, muat di bawah badan dapur gas (ruang 637).</ul></div>'
    '<div><h2>Sahkan sebelum order</h2><ul><li><b>a) dan b)</b> tak nampak dalam gambar senarai, jadi belum dimasukkan.<li><b>Tong gas:</b> dulang 45 dan papan 18 makan ruang. Tinggi tong dengan kepala mesti bawah <b>575</b>.<li><b>Magic corner:</b> pesan yang ruang mati di sebelah kiri, pintu di kanan.<li><b>Slimline:</b> tanya sama ada harga itu satu set lengkap kiri dan kanan.<li>Beli aksesori dulu, ukur barang sebenar, baru potong kotak.</ul></div></div>')
MOD=[('B1','600 × 690 × 540','2 pintu, 1 rak','Mug, botol air, tong beras'),('B2','600 × 690 × 540','2 muka tarik 345','Rak pinggan RE301'),('B3','930 × 690 × 540','2 pintu, tiada atas','Paip sinki, tong sampah'),('B4','350 × 690 × 540','3 laci','Pisau, talam, tuala'),('B5','920 × 690 × 540','1 pintu 450 bergril','Magic corner'),('GAS','450 bukaan','1 pintu 450 bergril','Tong gas atas dulang tarik'),('B6','200 × 690 × 540','1 muka tarik','Minyak, kicap, rempah'),('B7','650 × 690 × 540','2 pintu','Kuali gantung, periuk di bawah'),('B8','500 × 690 × 540','3 laci','Sudu garfu, balang, blender'),
('Gerbang','640 × 2370 × 340','terbuka, 3 rak','Hiasan, teko'),('W1','470 × 1600 × 320','1 pintu','Kopi, teh, ruang dispenser di bawah'),('W2','1190 × 780 × 320','2 pintu','Barang jarang guna'),('W3','600 × 1600 × 320','2 pintu','Rak pinggan 304-600'),('W4','679 × 1600 × 320','1 pintu 319','Makanan kering'),('W5','900 × 1555 × 320','2 pintu','Hood, salur asap'),('W6, W7','800 × 1380 × 320','2 pintu setiap satu','Balang, bekas, alat baking'),('T1','950 × 1320 × 590','2 pintu','Kotak, barang musim'),('T2','132 × 2295','1 pintu','Penyapu, mop')]
def modulan():
    rows=lambda l:''.join(f'<tr><td><b>{a}</b><td>{b}<td>{c}<td>{d}</tr>' for a,b,c,d in l); th='<tr><th>Kod<th>Lebar × tinggi × dalam<th>Bukaan<th>Isi</tr>'
    return page('9. Senarai modul dan semakan','Saiz kotak dalam mm, belum termasuk pintu 20 mm.',
    f'<div class=g><div><h2>Base</h2><table>{th}{rows(MOD[:9])}</table><h2>Bila dibuka</h2><ul><li>Laci B4 dan magic corner guna ruang lantai yang sama. Buka satu-satu.<li>Pintu W3 dan W4 bertemu di bucu. Buka satu-satu.<li>Pemegang jangan keluar lebih 40 mm, supaya laci B4 tak kena pemegang pintu B5.</ul></div><div><h2>Wall dan tall</h2><table>{th}{rows(MOD[9:])}</table><h2>Ukur dan sahkan di site</h2><ol><li>Siling di setiap bucu, sekurang-kurangnya 3190.<li>Jarak 1172, tingkap dapur gas ke dinding kanan. Masih kiraan.<li>Badan dapur gas, tak turun lebih 130 dari atas meja.<li>Daun tingkap sinki mesti buka ke luar. W2 cuma 10 mm di atas bingkai.<li>Soket lama di belakang gerbang: wireman pindahkan ke tepi dispenser.<li>Pintu 1600 tinggi: guna 4 engsel, dan papan yang tak melengkung.</ol></div></div>')
def main():
    im={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        g=b.new_page(viewport=dict(width=W*2,height=H*2)); g.add_script_tag(path=os.environ['THREE_JS'])
        for k,s in V.items():
            g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=M['o'],t=[],s=[s]),W*2,H*2]); im[k]='data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=90)).decode()
        h=gambar('1. Cadangan baru, gaya gambar client','Greige shaker, pemegang emas, meja batu sedia ada. Meja makan, bunga dan pokok tak dilukis.','utama',im['utama'],[
        ('L',(3045,60,2300),'Gerbang oak','Jalur kayu, 3 rak dan LED keliling. Ganti menara alat lama.'),('L',(2490,365,2900),'Pintu sampai siling','Satu pintu tinggi. Tiada garis loft di tengah.'),('L',(3300,570,700),'Base','Muka greige sama. Meja batu dan kaki hujung kekal.'),
        ('R',(365,2000,2700),'Garis bersih','Filler 50 di siling, warna sama dengan pintu.'),('R',(620,3330,2300),'Rumah peti','Panel kiri kanan, kabinet 600 dalam di atas peti.'),('R',(200,2500,1080),'Oven dan rice cooker','Di hujung meja dapur gas, dekat peti dan soket baru.')])
        h+=gambar('2. Dinding sinki: tertutup','1 point perspective. Biasa guna di aras tangan, jarang guna di atas.','sinki',im['sinki'],[
        ('L',(3045,60,2300),'Gerbang 640','Bukaan 520, papan belakang oak. LED di bawah setiap rak.'),('L',(2490,365,2300),'W1 470','Bawah 1580, jadi dispenser 490 tinggi muat di bawahnya.'),('L',(2490,530,1200),'Dispenser','Sebelah sinki, senang isi air. Soket baru di tepinya.'),('L',(2941,570,450),'B1 600','Mug, botol air, tong beras.'),('L',(2341,570,300),'B2 600','Rak pinggan tarik, betul-betul sebelah sinki.'),
        ('R',(1660,365,2800),'W2 1190','Atas tingkap. Untuk barang yang jarang guna.'),('R',(765,365,2200),'W3 600','Rak pinggan atas, sebelah kanan sinki.'),('R',(800,300,870),'Ruang potong','675 dan bucu, dibiarkan kosong. LED terus di atasnya.'),('R',(1300,570,500),'B3 930','Bawah sinki. Paip dan tong sampah.'),('R',(808,570,300),'B4 350','3 laci di tempat potong: pisau dan talam.')])
        h+=gambar('3. Dinding dapur gas: tertutup','1 point perspective.','dapur',im['dapur'],[
        ('L',(365,545,2700),'W4 bucu','Pintu 319. Makanan kering.'),('L',(365,1000,2300),'W5 atas hood','Salur asap dalam kabinet. Hood slim 900 rata bawah.'),('L',(570,900,300),'B5 magic corner','Pintu 450 bergril. Bucu jadi boleh guna.'),('L',(570,1380,160),'Pintu gas','Gril bawah mesti sentiasa terbuka, sebab gas berkumpul di bawah.'),('L',(570,1833,400),'B6 200','Rak botol, tepat di kanan api.'),
        ('R',(365,2700,2700),'W6 dan W7','Bawah 1800, tepat atas tingkap. LED untuk meja.'),('R',(620,3700,2400),'T1','600 dalam. Kotak dan barang musim.'),('R',(200,2600,1100),'Oven, rice cooker','Rice cooker tarik ke depan masa memasak, supaya wap tak kena W7.'),('R',(570,2400,400),'B7 650','Kuali gantung dan periuk.'),('R',(570,2850,300),'B8 500','3 laci. Atas untuk sudu garfu.')])
        h+=gambar('4. Dinding sinki: terbuka','Huruf ikut senarai aksesori. Kod daripada katalog RENO.','sinkib',im['sinkib'],[
        ('L',(2490,300,1700),'W1','4 ruang. Cawan dan kopi paling bawah.'),('L',(2900,500,560),'B1','Rak 440 dalam supaya barang bawah masih nampak.'),('L',(2400,868,650),'c) Rak pinggan bawah','RE30160+31160. Pinggan di atas, mangkuk di bawah. Soft close.'),('L',(2341,1018,300),'c) Tingkat bawah','Muka 345 setiap satu.'),
        ('R',(765,200,1800),'g) Rak pinggan atas','304-600, pasang di ruang bawah W3. Tinggi 325. Raknya tak dilukis.'),('R',(1500,60,2600),'W2','2 ruang.'),('R',(1250,400,300),'B3','Kosong tanpa rak, senang baiki paip.'),('R',(808,950,480),'h) 3 laci','Slimline H84 dan 2 × H167. Soft close, 40 kg.')])
        h+=gambar('5. Dinding dapur gas: terbuka','Semua dibuka serentak untuk tunjuk isi sahaja.','dapurb',im['dapurb'],[
        ('L',(365,1300,2550),'W5','Rak atas masih boleh guna.'),('L',(850,850,500),'Magic corner','AG900/02. Bakul depan keluar, bakul belakang ikut ke pintu.'),('L',(680,1380,400),'f) Tarik gas','AR-14GC, 35 kg. Tukar tong tanpa angkat dari dalam.'),('L',(1020,1833,500),'d) Rak botol 200','RENO 200, 2 tingkat.'),
        ('R',(200,2800,2300),'W6, W7','4 ruang setiap satu.'),('R',(690,2258,500),'e) Tarik kuali','TS02 RN-6. 6 cangkuk, jumlah 15 kg. Kuali besi berat letak di bawah.'),('R',(820,2850,700),'i) Tray sudu garfu','C450K, dipotong ke 385 × 470.'),('R',(1000,2850,260),'h) 3 laci','Set kedua. Balang dan blender.'),('R',(300,3700,2200),'T1','Ruang 600 dalam.')])
        h+=aksesori()+plan('7. Plan base','Unit mm. Biru = saiz cadangan.',0)+plan('8. Plan wall','Unit mm. Biru = saiz cadangan.',1)+modulan()
        g=b.new_page(); g.set_content(f'<meta charset=utf-8><style>{CSS}</style>'+h); g.pdf(path=D+'/dapur-2-proposal-v5.pdf',prefer_css_page_size=True,print_background=True); b.close()
main()
