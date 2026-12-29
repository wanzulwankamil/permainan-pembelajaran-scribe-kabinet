"""Dapur 2, versi 7: sebab dan justifikasi. Imej dari model yang sama dengan SketchUp (sketchup/v7.py).
Guna: THREE_JS=<bundle render.js> CHROMIUM=... python3 jana_v7.py"""
import os,sys,json,math,base64,subprocess,tempfile
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); W,H=900,800
J=tempfile.mktemp('.json'); subprocess.run([sys.executable,D+'/sketchup/shim.py',J,'v7'],check=True); M=json.load(open(J)); os.remove(J)
sc={s['n']:s for s in M['s']}
def P(u,w,h): return [(4380-u)/25.4,(4362-w)/25.4,h/25.4]
def scene(n,e,t,f): return dict(sc[n],e=P(*e),q=P(*t),f=f)
KR='Dinding kanan dan kiri'
CS=((1900,4900,1600),(1900,0,1600),45); CK=((4260,2230,1600),(0,2230,1500),56); CB=((1500,2600,1500),(650,350,420),48)
V=dict(utama=scene('V7 Keseluruhan',(3150,6300,1600),(1690,900,1400),48),sinki=scene('V7 Dinding sinki',*CS),dapur=scene('V7 Dinding dapur gas',*CK),sinkib=scene('V7 Sinki buka',*CS),dapurb=scene('V7 Dapur gas buka',*CK),bucua=scene('V7 Bucu A bakul',*CB),bucub=scene('V7 Bucu B folding',*CB))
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
    X0=225; TW=W+2*X0; o=[f'<svg viewBox="0 0 {TW} {H+10}" style="width:279mm">',f'<image href="{img}" x="{X0}" y="0" width="{W}" height="{H}"/>']
    for sd in 'LR':
        ns=[]
        for n in notes:
            if n[0]==sd:
                x,y=proj(V[v],n[1]); ns.append((y,x+X0,n[2],bungkus(n[3],37)))
        ns.sort(key=lambda a:a[0]); hs=[24+14.5*len(a[3]) for a in ns]; gap=8; ys=[];y=4
        for a,h in zip(ns,hs): y=max(y,a[0]-h/2); ys.append(y); y+=h+gap
        lim=H-2
        for i in range(len(ns)-1,-1,-1): ys[i]=min(ys[i],lim-hs[i]); lim=ys[i]-gap
        for (py,px,tt,ls),y,h in zip(ns,ys,hs):
            assert X0-1<=px<=X0+W+1 and 0<=py<=H and y>=0,(tt,px,py,y)
            x=2 if sd=='L' else TW-X0+7; xe=X0-6 if sd=='L' else TW-X0+6; ym=y+h/2
            o.append(f'<path d="M{xe} {ym}L{px} {py}" stroke="#fff" stroke-width="3" fill="none" opacity=".75"/><path d="M{xe} {ym}L{px} {py}" stroke="{warna}" stroke-width="1.3" fill="none"/><circle cx="{px}" cy="{py}" r="4" fill="{warna}" stroke="#fff" stroke-width="1.2"/>')
            o.append(f'<rect x="{x}" y="{y}" width="{X0-9}" height="{h}" rx="3" fill="#faf6f0" stroke="#d9d0c5"/><text x="{x+6}" y="{y+15}" font-size="13" font-weight="700" fill="{warna}">{tt}</text>'+''.join(f'<text x="{x+6}" y="{y+30+14.5*i}" font-size="11.8" fill="#2b2622">{l}</text>' for i,l in enumerate(ls)))
    return page(t,k,''.join(o)+'</svg>')

def plan():
    vb=(-330,-560,5080,4440); o=[f'<svg viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" style="height:172mm;float:left;width:196mm">']; X=lambda u:4000-u
    def r(u0,u1,w0,w1,f='#fff',s='#5b5148',sw=5,ex=''): o.append(f'<rect x="{X(max(u0,u1))}" y="{min(w0,w1)}" width="{abs(u1-u0)}" height="{abs(w1-w0)}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ex}/>')
    def tx(u,w,s,z=62,c='#2b2622',rot=0,b=0):
        t=f'transform="rotate({rot} {X(u)} {w})"' if rot else ''
        o.append(f'<text x="{X(u)}" y="{w}" font-size="{z}" fill="{c}" text-anchor="middle" dominant-baseline="middle" font-weight="{700 if b else 400}" {t}>{s}</text>')
    def dim(ax,a,b,c,lb=None):
        L=lambda x1,y1,x2,y2:o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0b5cad" stroke-width="5"/>'); lb=lb or f'{abs(b-a):g}'
        if ax=='u': L(X(a),c,X(b),c); [L(X(q),c-26,X(q),c+26) for q in (a,b)]; tx((a+b)/2,c-42,lb,58,'#0b5cad')
        else: L(X(c),a,X(c),b); [L(X(c)-26,q,X(c)+26,q) for q in (a,b)]; tx(c-46,(a+b)/2,lb,58,'#0b5cad',-90)
    r(-150,4000,-150,0,'#8f8a84'); r(-150,0,0,3850,'#8f8a84'); G='#d9cbb8'; CR='#f7f1e8'; F='#b9a386'
    r(985,1093,0,482,'#aaa59d'); r(0,483,1611,1721,'#aaa59d'); r(3258,3365,0,609,'#aaa59d'); r(0,620,3124,3232,'#aaa59d')
    for c,a,b,f in (('B1',2698,3198,'laci'),('B2',2098,2698,'pinggan'),('B3',1098,2098,'sinki'),('B4',185,985,'bucu')): r(a,b,10,530,CR); tx((a+b)/2 if c!='B4' else 560,200,c,95,b=1); tx((a+b)/2 if c!='B4' else 560,310,f,60)
    for a,b in ((2698,3198),(2098,2698),(1098,2098),(553,1003)): r(a,b,530,550,G)
    for c,a,b,f in (('B5',711,1611,'dapur + gas'),('B6',1751,1951,'botol'),('B7',1951,2551,'kuali'),('B8',2551,3051,'laci')): r(10,530,a,b,CR); r(530,550,a,b,G); tx(270,(a+b)/2-28,c,80 if b-a<300 else 95,b=1); tx(270,(a+b)/2+50,f,56)
    for a,b in ((3198,3258),(1003,1098)): r(a,b,530,550,F)
    for a,b in ((550,711),(1611,1751),(3051,3124)): r(530,550,a,b,F)
    for a,b in ((3198,3258),(2698,3198),(2098,2698),(1098,2098),(553,1003)): dim('u',a,b,-230)
    dim('u',1003,1098,-230,' '); tx(1050,-330,'95',58,'#0b5cad')
    for a,b in ((570,711),(711,1611),(1611,1751),(1751,1951),(1951,2551),(2551,3051),(3051,3124)): dim('w',a,b,-230)
    r(0,640,3310,3850,'#e8e8e8'); tx(320,3580,'peti sejuk',70)
    pts=[(900,3560),(900,2550),(1650,1000),(800,800),(900,1160),(2700,1000)]
    o.append('<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#b5651d"/></marker></defs>')
    N=[(900,3560),(900,2450),(1700,900),(1150,800),(900,1250),(2950,900)]
    for (a,b),(c,d) in zip(N,N[1:]):
        x1,y1,x2,y2=X(a),b,X(c),d; q=math.hypot(x2-x1,y2-y1); e=105/q; o.append(f'<line x1="{x1+(x2-x1)*e}" y1="{y1+(y2-y1)*e}" x2="{x2-(x2-x1)*e}" y2="{y2-(y2-y1)*e}" stroke="#b5651d" stroke-width="16" marker-end="url(#a)"/>')
    for i,(a,b) in enumerate(N): o.append(f'<circle cx="{X(a)}" cy="{b}" r="88" fill="#b5651d"/>'); tx(a,b+6,str(i+1),110,'#fff',b=1)
    T=[('Ambil','Barang keluar dari peti.'),('Letak','Meja kosong 1146, lepas oven.'),('Basuh','Sinki. Rak pinggan bawah dan atas dua-dua dekat sinki.'),('Potong','Bucu dan 675 antara sinki dengan dapur gas. Tiada alat elektrik di sini.'),('Masak','Botol dan kuali di kanan api. Gas dan periuk di bawah.'),('Hidang','Nasi dan air minum satu tempat, dekat ruang makan. Orang ambil air tak masuk kawasan masak.')]
    t=''.join(f'<li><b>{a}.</b> {b}</li>' for a,b in T)
    return page('7. Aliran kerja dan plan base','Unit mm. Biru = lebar kabinet dan panel. Kelabu = batu sedia ada. Coklat = panel filler.',''.join(o)+f'</svg><div style="margin-left:200mm"><h2>Aliran kerja</h2><ol style="font-size:9.6pt;line-height:1.4">{t}</ol><h2>Yang tak dapat diubah</h2><ul style="font-size:9.6pt;line-height:1.4"><li>Peti ke sinki agak jauh, sebab peti cuma muat di situ. Meja di tengah laluan itu dibiarkan kosong sebagai tempat singgah.</li></ul></div>')
def bucu(im):
    k=lambda t,i,b:f'<div><h2>{t}</h2><img src="{i}" style="width:100%;height:96mm;object-fit:cover;display:block"><ul style="margin-top:2mm;font-size:9.4pt">{b}</ul></div>'
    return page('6. Bucu: dua pilihan, buka dari sebelah sinki','Bawah dapur gas kekal lurus dengan 2 pintu. Bukaan sebelah sinki antara tiang batu dan bucu cuma 415 mm.',
    '<div class=g>'+k('Pilihan A (cadangan): bakul pusing RENO AK180/01',im['bucua'],'<li>Tarik keluar, periuk datang ke depan. Tak perlu tunduk masuk.<li>Kotak 800, bukaan minimum 400. Kita ada 415.<li>Ketat: ruang pusing lebih kurang 5 mm setiap sisi. Beli dulu, cuba dalam kotak, baru pasang.<li>Beban 10 kg. RM310.')
    +k('Pilihan B: folding door dan rak tetap',im['bucub'],'<li>Pintu 450 dan panel 141 dilipat sekali, jadi bucu terbuka dua sisi.<li>Capai dengan tangan. Muat barang lebih besar, contohnya multi cooker.<li>Tiada bakul untuk rosak, dan paling senang pasang.<li>Ambil pilihan ini kalau AK180/01 tak lepas masa dicuba. Lantai dan panel bucunya lain, jadi pilih sebelum potong B4.')+'</div>'
    '<h2>Kenapa bukan magic corner lain dalam katalog</h2><table><tr><th>Kod<th>Muka<th>Pintu / bukaan minimum<th>Kita ada<th>Keputusan</tr><tr><td>AG900/02<td>13<td>450<td>415<td>Tak muat</tr><tr><td>AS182L / R<td>12<td>450, depth 550<td>415, depth 514<td>Tak muat</tr><tr><td>RN2020<td>14<td>450, depth 550<td>415, depth 514<td>Tak muat</tr><tr><td>RN180-2<td>11<td>400, depth 550<td>415, depth 514<td>Depth tak cukup</tr><tr><td><b>AK180/01</b><td>41<td>400, depth 500<td>415, depth 514<td><b>Muat</b></tr></table>')
KL=[('Gerbang hiasan sampai siling','Sudut air dan nasi, panel oak dengan LED','Gerbang makan 640 meja untuk hiasan sahaja. Rupa kayu dan lampu dikekalkan, tapi tempat itu diguna untuk dispenser dan rice cooker.'),
('Kabinet atas sampai siling','Wall 800, atas pada 2380','Ikut permintaan terbaru. Garis atas sama dengan tingkap sinki. Rak paling atas untuk barang jarang guna.'),
('Tiada tempat oven dan rice cooker','Rice cooker di kiri, oven sebelah peti','Dalam gambar tiada dua alat itu. Kalau ikut bulat-bulat, dua-dua akan duduk di meja potong.'),
('Tiada hood','Ruang 900 × 400 ditanda biru','Hood dibeli kemudian. W5 di atasnya dipasang paling akhir.'),
('Laci di bucu','Laci di hujung setiap dinding','Laci di bucu berlanggar dengan pintu sebelah. Di hujung, laci boleh buka penuh.'),
('Pintu shaker greige, pemegang emas','Dikekalkan','Ini memang citarasa client dan sesuai dengan meja batu putih.')]
def klien():
    return page('8. Gambar client dan cadangan kita','Gaya diambil daripada gambar. Susunan ditentukan oleh cara dapur ini digunakan.','<table style="font-size:10.5pt"><tr><th style="width:24%">Dalam gambar client<th style="width:27%">Cadangan kita<th>Sebab</tr>'+''.join(f'<tr><td style="padding:3mm 2mm">{a}<td style="padding:3mm 2mm"><b>{b}</b><td style="padding:3mm 2mm">{c}</tr>' for a,b,c in KL)+'</table>')
AKS=[('c','Rak pinggan bawah','RE30160+31160','9','B2','600 × 690 × 520','564 × 455 × 175, 2 tingkat',798),('d','Rak botol','RENO 200','4','B6','200 × 690 × 520','160 × 480 × 620',296),('e','Tarik kuali','TS02 RN-6','49','B7','600 × 690 × 520','140 × 460 × 110, 15 kg',130),('f','Tarik gas','AR-14GC','46','B5','900 × 690 × 520','330 × 470 × 45, 35 kg',176),('g','Rak pinggan atas','304-600','35','W3','600 × 800 × 320','525–575 × 250 × 325',110),('h','3 tier drawer, 2 set','RN-690-84 + 2 × RN-690-167','43','B1, B8','500 × 690 × 520','panjang 500, 40 kg',720),('i','Tray sudu garfu','C450K','52','B1, laci atas','500 × 690 × 520','390 × 485, potong ke 385 × 470',42),('j','Lampu atas dan bawah','tiada dalam katalog','–','bawah wall, bibir meja','–','strip LED warm white',None),('+','Corner, pilihan A','AK180/01','41','B4','800 × 690 × 520','710 × 425 × 580–750, 10 kg',310)]
def aksesori():
    tot=sum(a[7] or 0 for a in AKS); th='<tr><th><th>Item<th>Kod RENO<th class=n>Muka<th>Kabinet<th>Carcass W × H × D<th>Saiz aksesori W × D × H<th class=n>RM</tr>'
    return page('9. Kod aksesori RENO dan saiz carcass','Huruf ikut senarai aksesori. Harga ikut katalog RENO 2026, untuk rujukan.',f'<table>{th}'+''.join(f'<tr><td><b>{a}</b><td><b>{b}</b><td>{c}<td class=n>{d}<td>{e}<td>{f}<td>{g}<td class=n>{h if h is not None else "–"}</tr>' for a,b,c,d,e,f,g,h in AKS)+f'<tr><td><td colspan=6><b>Jumlah, tanpa LED, engsel dan pemegang</b><td class=n><b>{tot:,}</b></tr></table>'
    '<div class=g><div><h2>Carcass lain</h2><table><tr><th>Kod<th>W × H × D<th>Bukaan</tr><tr><td>B3 sinki<td>1000 × 690 × 520<td>2 pintu, tiada papan atas</tr><tr><td>W1 atas dispenser<td>700 × 800 × 400<td>2 pintu</tr><tr><td>W2 sebelah tingkap<td>400 × 800 × 320<td>1 pintu</tr><tr><td>W4 bucu<td>679 × 800 × 320<td>1 pintu 319</tr><tr><td>W5 atas hood<td>900 × 400 × 320<td>2 pintu</tr><tr><td>W6, W7<td>800 × 580 × 320<td>2 pintu setiap satu</tr><tr><td>T1 atas peti<td>950 × 520 × 590<td>2 pintu</tr><tr><td>T2 penyapu<td>132 × 2295<td>1 pintu</tr></table></div>'
    '<div><h2>Kenapa senang pasang</h2><ul><li>Semua base tinggi 690 dan dalam 520. Dua kotak laci sama saiz.<li>Wall penuh semua tinggi 800, jadi 3 keping dari satu papan 2440.<li>Tiang batu tak dipecah. Panel 95 dan 140 menutupnya.<li>Setiap dinding ada filler di hujung untuk ambil lari ukuran.<li>Turutan: B4 bucu dulu, kemudian B5, B3, baru yang lain. W5 selepas hood dibeli.</ul>'
    '<h2>Sahkan sebelum potong</h2><ul><li>Item a) dan b) dalam senarai tak nampak dalam gambar.<li>Tinggi tong gas dengan kepala mesti bawah 575.<li>Badan dapur gas tak turun lebih 130 dari atas meja.<li>Jarak 1172, tingkap dapur gas ke dinding kanan. Masih kiraan.<li>Soket kiri ditarik ke muka panel oak. Satu soket baru untuk oven.<li>Jarak muka meja ke kerusi makan, lebih kurang 1070.<li>Cara isi air dispenser, 230 kosong di atasnya.</ul></div></div>')
def main():
    im={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        g=b.new_page(viewport=dict(width=W*2,height=H*2)); g.add_script_tag(path=os.environ['THREE_JS'])
        for k,s in V.items():
            g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=M['o'],t=[],s=[s]),W*2,H*2]); im[k]='data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=90)).decode()
        h=gambar('1. Cadangan keseluruhan','Tiga idea utama: setiap alat elektrik duduk ikut fungsi, meja potong kosong, dan setiap barang disimpan dekat tempat ia diguna.','utama',im['utama'],[
        ('L',(3015,445,1880),'Wall standard 800','Atas pada 2380, sama aras tingkap. Tak sampai siling, ikut permintaan client.'),('L',(3170,530,1230),'Sudut air dan nasi','Dispenser dan rice cooker satu tempat, diguna masa makan. Ini juga titik tarikan dapur: oak dan LED.'),('L',(2950,550,400),'Base','Muka greige sama tinggi. Laci di hujung, pintu di tengah.'),
        ('R',(365,2000,2200),'Garis atas sama','Semua wall dan rumah peti habis di 2380, jadi nampak kemas walaupun tak sampai siling.'),('R',(500,1200,1780),'Ruang hood','Kotak biru 900 × 400. Tempat untuk hood yang client beli nanti.'),('R',(300,2100,870),'Meja kosong 1146','Letak periuk panas, dan ruang kedua untuk sediakan makanan. Oven di hujungnya, sebelah peti.')])
        h+=gambar('2. Dinding sinki: kenapa susun begini','Dari kiri ke kanan: hidang, simpan pinggan, basuh, potong.','sinki',im['sinki'],[
        ('L',(3200,445,2150),'W1 700 + W2 400','Cawan, kopi dan teh, betul-betul atas dispenser.'),('L',(3170,530,1230),'Dispenser','Tempat asal, bawah soket sedia ada. Orang ambil air tanpa masuk kawasan masak.'),('L',(2845,480,990),'Rice cooker','Dekat sinki dan ruang makan. 480 kosong di atasnya. Tarik ke depan sikit masa memasak.'),('L',(2948,550,650),'B1 500: 3 laci','Sudu garfu dan beras, tepat di bawah rice cooker. Dekat ruang makan.'),('L',(2398,550,280),'B2 600: rak pinggan bawah','Sebelah sinki. Basuh, pusing, terus simpan.'),
        ('R',(2330,400,865),'660 kosong','Letak pinggan kotor sebelum basuh.'),('R',(765,365,2200),'W3 600: rak pinggan atas','Sebelah kanan tingkap. Pinggan basah kering di sini, air jatuh ke dulangnya.'),('R',(800,300,870),'Tempat potong utama','675 dan bucu, antara sinki dan dapur gas. Dibiarkan kosong, dengan LED di atasnya.'),('R',(1500,550,400),'B3 1000: bawah sinki','Lebar, supaya paip senang dibaiki. Tong sampah di sini.'),('R',(778,550,300),'B4: pintu bucu','Bucu dibuka dari sini, bukan dari bawah dapur gas. Rujuk muka 6.')])
        h+=gambar('3. Dinding dapur gas: kenapa susun begini','Barang memasak dekat api, barang berat di bawah.','dapur',im['dapur'],[
        ('L',(365,550,2150),'W4 bucu','Makanan kering dan tin.'),('L',(365,950,2200),'W5 atas hood','400 tinggi. Dipasang paling akhir. Kalau hood jenis cerobong, W5 boleh dibuang tanpa ubah kabinet lain.'),('L',(500,1100,1700),'Ruang hood 900 × 400','Lebar sama dengan kabinet dapur gas. Bawahnya 720 dari meja.'),('L',(550,1000,500),'B5 900: 2 pintu, lurus','Kiri periuk besar, kanan tong gas atas dulang tarik. Tiada corner di sini.'),('L',(550,1386,150),'Gril angin','Gas berat dan berkumpul di bawah, jadi gril ini mesti terbuka sentiasa.'),
        ('R',(365,2700,2100),'W6 dan W7: 800 × 580','Atas tingkap, jadi cahaya tak dihalang. Bekas dan balang.'),('R',(620,3700,2100),'T1 atas peti','600 dalam. Kotak dan barang musim.'),('R',(550,1851,480),'B6 200: rak botol','Minyak dan kicap di kanan api, capai sambil kacau kuali.'),('R',(550,2251,200),'B7 600: kuali','Kuali bergantung, tak bertindih.'),('R',(550,2800,130),'B8 500: 3 laci','Sudip di atas, rempah di tengah, blender di bawah.'),('R',(386,2930,1000),'Oven','Tapak 860, bawah paras siku. Dulang panas terus ke meja. Atasnya 1140, tak kena tingkap.')])
        h+=gambar('4. Dinding sinki: isi dalam','Kod daripada katalog RENO. Huruf ikut senarai aksesori.','sinkib',im['sinkib'],[
        ('L',(2850,200,2200),'W1 dan W2','2 ruang setiap satu.'),('L',(2948,800,720),'h) dan i) Laci dan tray','RN-690-84 + 2 × RN-690-167. Tray C450K di laci atas.'),('L',(2398,848,660),'c) Rak pinggan bawah','RE30160+31160. Pinggan di atas, mangkuk di bawah.'),('L',(2398,990,300),'c) Tingkat bawah','Tarik penuh, jadi barang belakang pun nampak.'),
        ('R',(765,150,1950),'g) Rak pinggan atas','304-600, SUS304. Pinggan di atas, mangkuk di bawah.'),('R',(1550,300,150),'B3','Tiada rak, supaya paip senang dibaiki.'),('R',(800,640,560),'Corner','AK180/01. Bakul pusing keluar bawa periuk.')])
        h+=gambar('5. Dinding dapur gas: isi dalam','Semua dibuka serentak untuk tunjuk isi sahaja.','dapurb',im['dapurb'],[
        ('L',(330,900,300),'Periuk besar','Separuh kiri B5. Terus bawah api.'),('L',(520,1365,420),'f) Tarik gas','AR-14GC, 35 kg. Tukar tong tanpa merangkak masuk.'),('L',(1000,1851,500),'d) Rak botol','RENO 200. Dua tingkat, botol tinggi di bawah.'),
        ('R',(200,2900,2230),'W6, W7','2 ruang setiap satu.'),('R',(300,3700,2100),'T1','Satu ruang besar.'),('R',(690,2251,440),'e) Tarik kuali','TS02 RN-6, soft close, 15 kg. Kuali besi berat letak di lantai kabinet.'),('R',(800,2800,700),'h) 3 laci','Set kedua, sama saiz dengan B1.')])
        h+=bucu(im)+plan()+klien()+aksesori()
        g=b.new_page(); g.set_content(f'<meta charset=utf-8><style>{CSS}</style>'+h); g.pdf(path=D+'/dapur-2-justifikasi-v7.pdf',prefer_css_page_size=True,print_background=True); b.close()
main()
