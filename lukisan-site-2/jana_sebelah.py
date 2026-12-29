"""Dapur 2: dispenser dan rice cooker bersebelahan dengan jarak lebih. Guna: THREE_JS=... CHROMIUM=... python3 jana_sebelah.py"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__))
c=open(D+'/jana_curve.py').read(); exec(compile(c[:c.index('CV=scene(')].replace("__file__","sys.argv[0]"),'jana_curve','exec'))
def panel(a0,a1,rak):
    """Panel oak berbentuk gerbang, rata pada dinding, tiada kaki."""
    return f'''s=grp('Panel gerbang oak',C2); O='Oak jalur'; A0,A1={a0},{a1}; R=(A1-A0)/2; m=(A0+A1)/2; sp=CE-R
def lk(r): return [(m+r*math.cos(math.pi*i/28),sp+r*math.sin(math.pi*i/28)) for i in range(29)]
ext(s,'Panel belakang','w',T,31,[(A1,TOP)]+lk(R)+[(A0,TOP)],[],'Oak belakang')
ext(s,'Bingkai gerbang','w',31,75,[(A1,TOP)]+lk(R)+[(A0,TOP),(A0+28,TOP)]+lk(R-28)[::-1]+[(A1-28,TOP)],[],'Greige')
n=int((A1-A0-70)//33)
for i in range(n):
    x=A0+36+i*33; q=max(abs(x-m),abs(x+21-m)); box(s,'Jalur kayu',x,x+21,31,41,TOP,sp+math.sqrt(max((R-30)**2-q*q,1)),O)
for u0,u1,h in {rak}:
    box(s,'Rak oak',u0,u1,75,300,h,h+30,O); box(s,'LED rak',u0+20,u1-20,270,282,h-6,h,'LED')
for k in range(3): cyl(s,'Cawan',2900+k*140,190,1610,1695,42,'Pinggan')
cyl(s,'Teko',2960,190,1960,2100,70,'Pinggan'); cyl(s,'Balang',3140,190,1960,2140,55,'Botol')
'''
def alat(t):
    t=ganti(t,"dispenser(3015); nasi('S',2715)","dispenser(3015); nasi('S',2465)")
    for x,y in (("a,a+310,60,300,TOP,TOP+490","a,a+310,131,340,TOP,TOP+490"),("a,a+310,300,530","a,a+310,340,601"),("k,a,a+260,100,480","k,a,a+260,210,590"),("k,a+10,a+250,110,470","k,a+10,a+250,220,580")): assert x in t; t=t.replace(x,y)
    return t
JLR='''s=grp('Panel oak 900',C2)
box(s,'Belakang',2465,3365,T,31,TOP,LO,'Oak belakang')
for i in range(27): box(s,'Jalur kayu',2472+i*33,2493+i*33,31,41,TOP,LO,'Oak jalur')
'''
W2="kotak(s,'W2 400','S',2265,2665,T,WF,LO,CE,rak=(1980,)); "; P2="X('W2 pintu',2665,2265,LO,CE,WF,'B'); "
def bina(x): return alat(tp.replace(PENUH,x))
m1=bina(panel(2725,3365,'((2765,3325,1580),(2765,3325,1930))'))
m2=ganti(ganti(ganti(bina(panel(2465,3365,'((2880,3335,1580),(2560,3270,1930))')),W2),P2),"('LED W2',2280,2650,1580),('LED W3',480,1050,1580)","('LED W3',480,1050,1580),")
m3=alat(src[:a]+JLR+src[b:])
CV=scene('V7 Dinding sinki',(2350,3600,1620),(2350,0,1420),46); V['s1']=scene('V7 Dinding sinki',(2700,3300,1650),(2600,0,1400),46)
def tolok():
    X=lambda u:3420-u; Y=lambda h:1500-h; o=['<svg viewBox="-20 -20 1620 800" style="width:190mm;margin:0 auto">']
    R=lambda u0,u1,h0,h1,f:o.append(f'<rect x="{X(u1)}" y="{Y(h1)}" width="{u1-u0}" height="{h1-h0}" fill="{f}" stroke="#5b5148" stroke-width="3"/>')
    tx=lambda u,h,s,z,c,b=400:o.append(f'<text x="{X(u)}" y="{Y(h)}" font-size="{z}" text-anchor="middle" fill="{c}" font-weight="{b}">{s}</text>')
    R(1900,3365,774,860,'#e1e2e4'); R(1900,2005,800,861,'#b9bcc0'); R(3015,3325,860,1350,'#2b2b2f'); R(2465,2725,860,1100,'#fff'); tx(3170,1090,'Dispenser 310',30,'#fff'); tx(2595,965,'Nasi 260',30,'#222'); tx(1952,890,'Sinki',30,'#222')
    for p,q,s,h in ((3325,3365,'40',1400),(2725,3015,'290',1400),(2005,2465,'460',1180)): o.append(f'<path d="M{X(q)} {Y(h)}H{X(p)}M{X(q)} {Y(h+14)}V{Y(870)}M{X(p)} {Y(h+14)}V{Y(870)}" stroke="#1d7a3a" stroke-width="4" fill="none"/>'); tx((p+q)/2,h+18,s,38,'#1d7a3a',700)
    return ''.join(o)+'</svg>'
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    g=br.new_page(viewport=dict(width=W*2,height=H*2)); g.add_script_tag(path=os.environ['THREE_JS']); im=[]
    def foto(o,v): g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=o,t=[],s=[v]),W*2,H*2]); return 'data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=90)).decode()
    o1=model(m1,'_s1'); f1=foto(o1,V['s1']); im=[foto(o1,CV),foto(model(m2,'_s2'),CV),foto(model(m3,'_s3'),CV)]
    k=lambda t,i,l:f'<div><h2>{t}</h2><img src="{i}" style="width:100%;display:block"><ul style="font-size:9.4pt;margin-top:2mm">{l}</ul></div>'
    h=page('1. Bersebelahan, tapi dijarakkan','Panel tepi dibuang, dan rice cooker diletak di luar panel oak. Unit mm.',tolok()+'<table style="font-size:10pt;margin-top:2mm"><tr><th>Jarak<th>Panduan<th>Versi 7<th>Sekarang</tr><tr><td>Antara dispenser dan rice cooker<td>300<td>40<td><b>290</b></tr><tr><td>Kiri dispenser<td>100<td>22, ada panel<td><b>40, tepi terbuka</b></tr><tr><td>Kanan rice cooker<td>300<td>32, ada panel<td><b>terbuka sampai sinki</b></tr><tr><td>Belakang dispenser<td>100<td>19<td><b>90</b></tr><tr><td>Kosong di kiri sinki<td>460<td>660<td><b>460, tepat pada minimum</b></tr><tr><td>Kosong di kanan dapur gas<td>380<td>1146<td><b>1146, tak berubah</b></tr></table>')
    h+=page('2. Tiga cara untuk bahagian atas','Kedudukan alat sama dalam ketiga-tiga cara.','<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:5mm">'
    +k('A. Gerbang 640 + W2 (cadangan)',im[0],'<li>Curve ada, W2 400 kekal.<li>Belakang rice cooker ialah jubin, bukan kayu.<li>480 dari rice cooker ke W2. Pasang kepingan aluminium di bawah W2.<li>W1 700 diganti dua rak.')
    +k('B. Gerbang lebar 900',im[1],'<li>Curve paling menonjol.<li>Wap paling bebas, tiada kabinet atas rice cooker.<li>W1 dan W2 hilang, simpanan tertutup 1100 tiada.<li>Panel oak di belakang rice cooker perlu kalis air.')
    +k('C. W1 dan W2 kekal, tiada curve',im[2],'<li>Simpanan paling banyak.<li>Panel oak melebar ke 900.<li>Kepingan aluminium di bawah W2.<li>Tiada bentuk yang client minat.')+'</div>')
    h+=gambar('3. Cadangan A','Panel gerbang rata pada dinding. Tiada kaki, jadi angin dan tangan bebas.','s1',f1,[
    ('L',(3170,601,1240),'Dispenser','40 dari hujung meja, sisi kiri terbuka. Boleh ditarik terus ke depan.'),('L',(3117,30,1500),'Soket sedia ada','Atas dispenser. Cukup untuk dua alat, wireman sahkan beban.'),('L',(3045,60,2378),'Panel gerbang','Satu panel melengkung, lekat pada dinding. Paling senang pasang.'),
    ('R',(2595,590,960),'Rice cooker','Rapat ke depan meja. Wap jauh dari dispenser dan panel oak.'),('R',(2870,350,861),'290 di tengah','Tangan masuk untuk servis dan tukar filter.'),('R',(2465,200,1580),'Bawah W2','Kepingan aluminium, supaya wap tak kena papan.'),('R',(2235,400,861),'460','Minimum untuk pinggan kotor.')])
    g=br.new_page(); g.set_content(f'<meta charset=utf-8><style>{CSS}</style>'+h); g.pdf(path=D+'/dapur-2-alat-bersebelahan.pdf',prefer_css_page_size=True,print_background=True); br.close()
