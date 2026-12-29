"""Dapur 2: panel mengepit. Oven + dispenser, atau dispenser sahaja dengan rice cooker di luar panel. Guna: THREE_JS=... CHROMIUM=... python3 jana_kepit.py"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__))
c=open(D+'/jana_curve.py').read(); exec(compile(c[:c.index('CV=scene(')].replace("__file__","sys.argv[0]"),'jana_curve','exec'))
def gerbang(A,r,cawan):
    """Gerbang kotak dari u=A hingga 3365, dua panel tepi 18, jejari bucu r."""
    return f'''s=grp('Gerbang',C2); O='Oak jalur'; A={A}; B=3365; a=A+18; b=B-18; r={r}; sp=2355-r
lk=[(b-r+r*math.cos(math.pi*i/28),sp+r*math.sin(math.pi*i/28)) for i in range(15)]+[(a+r+r*math.cos(math.pi*i/28),sp+r*math.sin(math.pi*i/28)) for i in range(14,29)]
if b-a==2*r: lk.pop(14)
box(s,'Tepi kiri',b,B,T,425,TOP,CE,'Greige'); box(s,'Tepi kanan',A,a,T,425,TOP,CE,'Greige'); box(s,'Atas',a,b,T,425,CE-18,CE,'Greige'); box(s,'Belakang',a,b,T,31,TOP,CE-18,'Oak belakang')
for i in range(int((b-a-10)//33)): box(s,'Jalur kayu',a+8+i*33,a+29+i*33,31,41,TOP,CE-18,O)
ext(s,'Muka gerbang','w',425,445,[(B,TOP),(B,CE),(A,CE),(A,TOP),(a,TOP)]+lk[::-1]+[(b,TOP)],[],'Greige')
for h in (1580,1930): box(s,'Rak oak',a,b,41,330,h,h+25,O); box(s,'LED rak',a+20,b-20,300,312,h-6,h,'LED')
for u in {cawan}: cyl(s,'Cawan',u,190,1605,1690,42,'Pinggan')
cyl(s,'Teko',3000,190,1955,2095,70,'Pinggan'); cyl(s,'Balang',3180,190,1955,2135,55,'Botol')
'''
def alat(t,d,lain):
    t=ganti(t,"dispenser(3015); nasi('S',2715); oven('K',2680,TOP)",f"dispenser({d}); "+lain)
    for x,y in (("a,a+310,60,300,TOP,TOP+490","a,a+310,131,340,TOP,TOP+490"),("a,a+310,300,530","a,a+310,340,601")): assert x in t; t=t.replace(x,y)
    return t
W2="kotak(s,'W2 400','S',2265,2665,T,WF,LO,CE,rak=(1980,)); "; P2="X('W2 pintu',2665,2265,LO,CE,WF,'B'); "; L2="('LED W2',2280,2650,1580)"
OV="\ns=grp('Oven 500x320x280',AL); box(s,'Badan',2427,2927,130,450,TOP,TOP+280,'Hitam'); box(s,'Kaca',2562,2917,450,456,TOP+30,TOP+250,'Kuali'); box(s,'Tombol',2437,2542,450,458,TOP+30,TOP+250,'Aksesori kelabu')"
q=alat(tp.replace(PENUH,gerbang(2355,320,(2560,2700,2840))),2977,"nasi('K',2674)"+OV)
q=ganti(ganti(ganti(q,W2),P2),L2+",('LED W3',480,1050,1580)","('LED W3',480,1050,1580),")
p1=alat(tp.replace(PENUH,gerbang(2819,255,(2960,3090,3220))),2937,"nasi('S',2465); oven('K',2680,TOP)")
p1=ganti(p1,W2,"kotak(s,'W2 554','S',2265,2819,T,WF,LO,CE,rak=(1980,)); "); p1=ganti(p1,P2,"X('W2 pintu',2819,2542,LO,CE,WF,'B'); X('W2 pintu',2265,2542,LO,CE,WF,'B'); "); p1=ganti(p1,L2,"('LED W2',2280,2800,1580)")
p1=p1.replace("k,a,a+260,100,480","k,a,a+260,210,590").replace("k,a+10,a+250,110,470","k,a+10,a+250,220,580")
CV=scene('V7 Dinding sinki',(2350,3600,1620),(2350,0,1420),46); V['s1']=scene('V7 Dinding sinki',(2600,3300,1650),(2600,0,1400),46)
def tolok(A,ob,dims,col):
    X=lambda u:3400-u; Y=lambda h:1640-h; o=['<svg viewBox="-20 -10 1540 900" style="width:100%">']
    R=lambda u0,u1,h0,h1,f:o.append(f'<rect x="{X(u1)}" y="{Y(h1)}" width="{u1-u0}" height="{h1-h0}" fill="{f}" stroke="#5b5148" stroke-width="3"/>')
    tx=lambda u,h,s,z,k,b=400:o.append(f'<text x="{X(u)}" y="{Y(h)}" font-size="{z}" text-anchor="middle" fill="{k}" font-weight="{b}">{s}</text>')
    R(A,3365,860,1580,'#f1e2c8'); R(A,A+18,860,1580,'#cdbfae'); R(3347,3365,860,1580,'#cdbfae'); R(1920,3365,774,860,'#e1e2e4'); R(1920,2005,800,861,'#b9bcc0'); tx(1963,885,'Sinki',30,'#222')
    for n,a,b,h,f,k in ob: R(a,b,860,860+h,f); tx((a+b)/2,860+h/2-10,n,32,k)
    for a,b,h,bad in dims: k='#b3261e' if bad else '#1d7a3a'; o.append(f'<path d="M{X(b)} {Y(h)}H{X(a)}M{X(b)} {Y(h+14)}V{Y(870)}M{X(a)} {Y(h+14)}V{Y(870)}" stroke="{k}" stroke-width="4" fill="none"/>'); tx((a+b)/2,h+20,b-a,40,k,700)
    return ''.join(o)+'</svg>'
dk='#2b2b2f'
CSS+='td.b{color:#1d7a3a;font-weight:700}td.x{color:#b3261e;font-weight:700}td.s{color:#9a6700;font-weight:700}'
nl=lambda r:'<tr>'+''.join(f'<td class={x[0]}>{x[2:]}' if x[:2] in ('b ','x ','s ') else f'<td>{x}' for x in r)+'</tr>'
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    g=br.new_page(viewport=dict(width=W*2,height=H*2)); g.add_script_tag(path=os.environ['THREE_JS'])
    def foto(o,v): g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=o,t=[],s=[v]),W*2,H*2]); return 'data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=90)).decode()
    oq=model(q,'_k1'); op=model(p1,'_k2'); fq,fp,f1=foto(oq,CV),foto(op,CV),foto(op,V['s1'])
    h=page('1. Panel mengepit: oven atau rice cooker?','Unit mm. Hijau = ikut panduan. Merah = kurang dari panduan.','<div class=g><div><h2>P. Oven + dispenser dalam panel</h2>'
    +tolok(2355,[('Dispenser',2977,3287,490,dk,'#fff'),('Oven 500',2427,2927,280,'#55565b','#fff')],[(3287,3347,1400,1),(2927,2977,1400,1),(2373,2427,1220,1),(2005,2355,1220,1)],'')+'</div><div><h2>Q. Dispenser dalam panel, rice cooker di luar (cadangan)</h2>'
    +tolok(2819,[('Dispenser',2937,3247,490,dk,'#fff'),('Nasi 260',2465,2725,240,'#fff','#222')],[(3247,3347,1400,0),(2837,2937,1400,0),(2725,2819,1220,1),(2005,2465,1220,0)],'')+'</div></div>'
    '<table style="font-size:10pt;margin-top:2mm"><tr><th style="width:30%">Perkara<th>Panduan<th>P. Oven + dispenser<th>Q. Dispenser sahaja</tr>'+''.join(map(nl,[('Kiri dan kanan dispenser','100','s 60 dan 50','b 100 dan 100'),('Tepi oven ke panel kayu','ikut manual','s 54, haba kena panel','b oven sebelah peti, tak berubah'),('Wap kena dispenser','elak','b tiada, rice cooker di dinding lain','b dihalang panel tepi'),('Wap kena panel kayu','300','b 300','s 94, muka luar panel mesti kalis air'),('Kosong di kiri sinki','460','x 350','b 460'),('Kosong di kanan dapur gas','380','b 1140','b 1146'),('Kabinet tertutup di kiri tingkap','','x tiada','b W2 554, 2 pintu'),('Beban soket kiri','','x oven dan dispenser serentak, tinggi','s rice cooker dan dispenser')]))+'</table>')
    h+=page('2. Kenapa oven dan dispenser susah muat dalam panel','Dua alat ini sahaja sudah 810 lebar. Unit mm.','<div class=g><div><img src="'+fq+'" style="width:100%"><h2>P. Oven + dispenser, panel 1010</h2></div><div><img src="'+fp+'" style="width:100%"><h2>Q. Dispenser, panel 546 (cadangan)</h2></div></div>'
    '<table style="font-size:10pt;margin-top:2mm"><tr><th>Kalau P, lebar luar panel<th>Kosong di kiri sinki<th>Purata celah tepi alat<th>Keputusan</tr>'+''.join(map(nl,[('900','b 460','x 18','x Terlalu rapat, haba dan servis bermasalah'),('1010 (dilukis)','s 350','s 55','s Boleh dibuat, kalau manual kedua-dua alat benarkan'),('1146','x 214','b 100','x Kiri sinki terlalu sempit')]))+'</table>')
    h+=gambar('3. Cadangan Q','Panel tepi jadi penghalang wap untuk dispenser.','s1',f1,[
    ('L',(3092,601,1240),'Dispenser','100 kosong di kiri dan kanan. Boleh ditarik terus ke depan.'),('L',(3117,50,1500),'Soket sedia ada','Atas dispenser. Untuk rice cooker, tebuk lubang wayar pada panel kanan.'),('L',(3092,445,2368),'Gerbang 546','Curve jejari 255. Dua rak oak dengan LED.'),
    ('R',(2828,445,1250),'Panel kanan','Halang wap dari dispenser. Muka luar guna laminate kalis air, tepi dikedap.'),('R',(2595,590,960),'Rice cooker','Rapat ke depan meja. Belakangnya jubin.'),('R',(2400,365,1900),'W2 554','Dua pintu, lebih besar dari W2 400 asal. Kepingan aluminium di bawahnya.'),('R',(2235,400,861),'460','Minimum untuk pinggan kotor.')])
    g=br.new_page(); g.set_content(f'<meta charset=utf-8><style>{CSS}</style>'+h); g.pdf(path=D+'/dapur-2-panel-mengepit.pdf',prefer_css_page_size=True,print_background=True); br.close()
