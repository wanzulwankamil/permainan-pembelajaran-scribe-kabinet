"""Lukisan garisan 1 point perspective dapur, tanpa label. Dimensi anggaran dari foto, BUKAN ukuran sebenar.
Paksi (mm): x = sepanjang dinding sinki dari kiri, h = tinggi, d = jarak dari dinding sinki.
Guna: CHROMIUM=/laluan/chromium python3 jana.py"""
import os, math
from playwright.sync_api import sync_playwright
OUT=os.path.dirname(os.path.abspath(__file__)); F=775; NEAR=60
H,TILE,TOP,SB=3200,1800,900,800      # siling, atas jubin, atas meja, bawah slab
PL,T=100,25                          # tinggi tapak, jubin timbul dari plaster
W,PI,PO,CD,LEN,LEG=4360,3370,3920,550,2315,120
SET=40                               # tapak masuk ke dalam dari muka meja
G='#ededed'
class V:
    def __init__(s,n): s.n=n; s.o=[]; s.c=0
    def cam(s,p):
        x,h,d=p
        return (x-1737,1570-h,2850-d) if s.n==1 else (1090-d,1450-h,5525-x)
    def scr(s,c):
        cx,cy=(677,979) if s.n==1 else (709,987)
        return cx+F*c[0]/c[2],cy+F*c[1]/c[2]
    def pts(s,ps,closed):
        c=[s.cam(p) for p in ps]; r=[]
        for i in range(len(c) if closed else len(c)-1):
            a,b=c[i],c[(i+1)%len(c)]
            if a[2]>=NEAR: r.append(a)
            if (a[2]>=NEAR)!=(b[2]>=NEAR):
                t=(NEAR-a[2])/(b[2]-a[2]); r.append(tuple(a[k]+t*(b[k]-a[k]) for k in range(3)))
        if not closed and c[-1][2]>=NEAR: r.append(c[-1])
        return ' '.join('%.1f,%.1f'%s.scr(q) for q in r)
    def poly(s,ps,fill='#fff',cls='m'): s.o.append(f'<polygon points="{s.pts(ps,1)}" fill="{fill}" class="{cls}"/>')
    def line(s,*ps,cls='j'): s.o.append(f'<polyline points="{s.pts(ps,0)}" fill="none" class="{cls}"/>')
    # segi empat pada satah x, h atau d tetap
    def X(s,x,d0,d1,h0,h1,**k): s.poly([(x,h0,d0),(x,h0,d1),(x,h1,d1),(x,h1,d0)],**k)
    def D(s,d,x0,x1,h0,h1,**k): s.poly([(x0,h0,d),(x1,h0,d),(x1,h1,d),(x0,h1,d)],**k)
    def P(s,h,x0,x1,d0,d1,**k): s.poly([(x0,h,d0),(x1,h,d0),(x1,h,d1),(x0,h,d1)],**k)
    def circ(s,c,r,ax,**k):
        q=[]
        for i in range(32):
            u,v=r*math.cos(i*math.pi/16),r*math.sin(i*math.pi/16); p=list(c)
            a,b=[j for j in range(3) if j!=ax]; p[a]+=u; p[b]+=v; q.append(tuple(p))
        s.poly(q,**k)
    def tube(s,ps,r,fill='#fff'):
        c=[s.cam(p) for p in ps]; w=2*r*F/(sum(q[2] for q in c)/len(c)); q=[s.scr(k) for k in c]
        def trim(a,b):
            L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; return (a[0]+(b[0]-a[0])*1.3/L,a[1]+(b[1]-a[1])*1.3/L)
        i=[trim(q[0],q[1])]+q[1:-1]+[trim(q[-1],q[-2])]
        for z,col,wd in ((q,'#111',w+1.3),(i,fill,max(w-1.3,.6))):
            s.o.append(f'<polyline points="{" ".join("%.1f,%.1f"%k for k in z)}" fill="none" stroke="{col}" stroke-width="{wd:.1f}" stroke-linejoin="round"/>')
    def clip(s,ps):
        s.c+=1; i=f'c{s.n}{s.c}'; s.o.append(f'<clipPath id="{i}"><polygon points="{s.pts(ps,1)}"/></clipPath><g clip-path="url(#{i})">')
    def end(s): s.o.append('</g>')

def lantai(v):
    for k in range(-6,14): a=-600 if v.n==1 else -3000; v.line((95+600*k,0,a),(95+600*k,0,6500),cls='f')
    for k in range(-1 if v.n==1 else -7,12): v.line((-4000,0,370+600*k),(8000,0,370+600*k),cls='f')

def siling(v):
    """Tray berlekuk: kumai 3 garis, lengkung cove naik 120 mm, bingkai panel tengah, downlight."""
    def ring(e,h,cls): v.poly([(460+e,h,750+e),(4080-e,h,750+e),(4080-e,h,3490-e),(460+e,h,3490-e)],'none',cls)
    ring(0,H,'n'); ring(18,H+8,'j'); ring(42,H+16,'n'); ring(80,H+70,'f'); ring(130,H+120,'n')
    for x,sx in ((460,1),(4080,-1)):
        for d,sd in ((750,1),(3490,-1)): v.line(*[(x+sx*e,H+h,d+sd*e) for e,h in ((0,0),(18,8),(42,16),(80,70),(130,120))],cls='j')
    h=H+120
    for e,c in ((0,'n'),(18,'j'),(36,'j'),(54,'n')): v.poly([(960+e,h,1260+e),(3650-e,h,1260+e),(3650-e,h,2950-e),(960+e,h,2950-e)],'none',c)
    for x in (960,3650):
        for d in (1260,2950): v.line((x,h,d),(x+(54 if x<2000 else -54),h,d+(54 if d<2000 else -54)),cls='j')
    for x,d in [(x,d) for x in (1476,2311,3175) for d in (1060,3190)]+[(820,2114),(3844,2130)]:
        v.circ((x,h,d),48,1,cls='n'); v.circ((x,h,d),34,1,cls='j')

def dinding_sinki(v):
    v.D(0,0,W,0,H)                                   # plaster
    v.D(T,T,W+T,0,TILE)                              # jubin timbul
    v.line((T,TILE-10,T),(W+T,TILE-10,T))
    for h in (600,1200): v.line((T,h,T),(W+T,h,T))
    for x in range(360,W,600): v.line((x,0,T),(x,TILE,T))
def kelabu_sinki(v):
    v.D(T,T,3890,PL,SB,fill=G,cls='n')               # jubin kelabu bawah meja
    v.line((T,450,T),(3890,450,T))
    for x in (117,717,1300,1900,2487,3057,3454): v.line((x,PL,T),(x,SB,T))
def kelabu_kiri(v):
    v.X(T,T,CD-SET,PL,SB,fill=G,cls='n'); v.line((T,450,T),(T,450,CD-SET)); v.line((T,PL,455),(T,SB,455))

def tapak(v):
    e=SET
    v.D(CD-e,T,PI+e,0,PL)
    if v.n==1: v.X(PI+e,CD-e,LEN-LEG,0,PL)
    v.poly([(T,PL,T),(PO-e,PL,T),(PO-e,PL,LEN-LEG),(PI+e,PL,LEN-LEG),(PI+e,PL,CD-e),(T,PL,CD-e)],G)
    for x in range(445,3300,600): v.line((x,PL,T),(x,PL,CD-e))
    for d in (CD-e,1150,1750): v.line((PI+e,PL,d),(PO-e,PL,d))
    # trim bucu tapak
    v.line((T,PL-10,CD-e),(PI+e,PL-10,CD-e))
    if v.n==1: v.line((PI+e,PL-10,CD-e),(PI+e,PL-10,LEN-LEG))

def paip(v):
    # injap dinding dan hos fleksibel
    v.circ((2750,400,T+2),30,2,cls='n'); v.tube([(2750,400,T),(2750,400,110)],14)
    v.tube([(2750,400,110),(2800,365,130),(2865,375,140),(2905,440,140),(2915,560,130),(2900,SB,110)],9)
    # mangkuk sinki tergantung bawah slab
    v.poly([(2655,SB,430),(3070,SB,430),(3040,700,410),(2700,700,410)],'#d5d5d5')
    v.poly([(3070,SB,130),(3070,SB,430),(3040,700,410),(3040,700,150)],'#c8c8c8')
    # bottle trap, paip mendatar, paip tegak, kolar
    v.tube([(3090,215,150),(3090,PL,150)],46)
    v.tube([(2923,545,200),(3060,545,155),(3090,525,150),(3090,215,150)],22)
    v.tube([(3090,240,150),(3090,205,150)],32)
    v.tube([(2923,700,200),(2923,610,200)],24); v.tube([(2923,620,200),(2923,590,200)],34)
    v.tube([(2923,590,200),(2923,500,200)],30); v.tube([(2923,510,200),(2923,480,200)],42); v.tube([(2923,480,200),(2923,415,200)],36)

def meja(v):
    TL=[(T,TOP,T),(PO,TOP,T),(PO,TOP,LEN),(PI,TOP,LEN),(PI,TOP,CD),(T,TOP,CD)]
    v.D(CD,T,PI,SB,TOP); v.line((T,TOP-14,CD),(PI,TOP-14,CD),cls='n')
    J=range(445,3300,600)
    for x in J: v.line((x,SB,CD),(x,TOP-14,CD))
    v.poly(TL)
    for x in J: v.line((x,TOP,T),(x,TOP,CD))
    for d in (CD,1150,1750): v.line((PI,TOP,d),(PO,TOP,d))
    # sinki: bibir + mangkuk dalam
    r=lambda e,h:[(2655+e,h,130+e),(3070-e,h,130+e),(3070-e,h,430-e),(2655+e,h,430-e)]
    v.poly(r(-14,TOP)); a=r(0,TOP); b=r(25,705); v.poly(a,'#bdbdbd'); v.clip(a)
    v.poly(b,'#a8a8a8','n'); [v.line(p,q,cls='n') for p,q in zip(a,b)]
    v.circ((2862,705,280),45,1,fill='#ddd',cls='n'); v.end(); v.poly(a,'none')
    # paip sinki
    v.circ((2884,TOP,85),32,1,cls='n')
    v.tube([(2884,TOP,85),(2884,1235,85),(2895,1262,105),(2950,1262,205),(2968,1250,235),(2970,1190,238)],16)
    v.tube([(2884,TOP,85),(2884,1000,85)],24); v.tube([(2905,960,90),(2950,985,105)],8)

def aksesori(v):
    c=(1020,2340)
    v.circ((*c,2),42,2,cls='n'); v.tube([(*c,2),(*c,75)],16) if v.n==2 else v.circ((*c,75),16,2,cls='n')
    v.tube([(c[0],c[1]-45,75),(c[0],c[1]+45,75)],9); v.tube([(c[0]-45,c[1],75),(c[0]+45,c[1],75)],9)
    v.circ((1660,1768,T),12,2,cls='n')
    v.line((1660,1768,T),(1645,1640,45),(1650,1500,45),cls='m')
    for r,o in ((75,0),(62,8),(50,-6)): v.circ((1655+o,1430,50),r,2,fill='none',cls='n')

def v1():
    v=V(1); lantai(v)
    # ruang tamu di belakang: tepi siling + kumai
    v.line((4990,H,-750),(4990,H,2800),cls='m'); v.line((4990,H,-750),(W,H,-750),cls='m')
    for h in (3700,3610,3570,3540,3440): v.line((W,h,-2500),(9000,h,-2500),cls='n')
    v.X(0,0,2800,0,H)
    dinding_sinki(v)
    v.X(T,T,2800,0,TILE); v.line((T,TILE-10,T),(T,TILE-10,2800))
    for h in (600,1200): v.line((T,h,T),(T,h,2800))
    for d in (455,1055,1655): v.line((T,0,d),(T,TILE,d))
    siling(v); kelabu_sinki(v); kelabu_kiri(v); tapak(v); paip(v); meja(v)
    v.X(PI,CD,LEN,SB,TOP); v.line((PI,TOP-14,CD),(PI,TOP-14,LEN),cls='n')
    for d in (1150,1750): v.line((PI,SB,d),(PI,TOP-14,d))
    aksesori(v); return v

def v2():
    v=V(2); lantai(v); siling(v)
    # koridor: pintu, suis
    v.D(5790,-9000,1335,0,H)
    v.D(5790,-2965,-2000,0,2120,cls='n'); v.D(5790,-2890,-2075,0,2045,fill=G,cls='n'); v.D(5790,-3330,-3170,1390,1510,fill='#777',cls='n')
    # dinding pintu
    v.X(0,0,4030,0,H); v.X(0,3890,4030,0,100,cls='n'); v.line((0,88,3890),(0,88,4030))
    v.X(T,T,2300,0,TILE); v.line((T,TILE-10,T),(T,TILE-10,2300))
    for h in (600,1200): v.line((T,h,T),(T,h,2300))
    for d in (440,1040,1640,2240): v.line((T,0,d),(T,TILE,d))
    # pintu gelangsar: rel atas, jamb, bingkai dan 9 panel kaca
    v.X(0,3800,3870,0,2490,cls='n')
    v.X(40,2310,3800,0,2490,fill='#8a8a8a')
    d=[2370,2840,2885,3300,3345,3740]; h=[70,840,885,1660,1705,2430]
    for i in (0,2,4):
        for k in (0,2,4):
            v.X(40,d[i],d[i+1],h[k],h[k+1],cls='n')
            for q in range(1,9): z=d[i]+(d[i+1]-d[i])*q/9; v.line((40,h[k],z),(40,h[k+1],z),cls='f')
    v.X(70,3750,3785,930,1150,fill='#fff',cls='n')
    v.X(70,2290,3890,2480,2565,fill='#8a8a8a'); v.poly([(0,2480,2290),(70,2480,2290),(70,2565,2290),(0,2565,2290)],'#666')
    # lekuk peti sejuk + peti sejuk
    v.D(3910,1335,1500,0,H); v.X(1500,3910,4530,0,H); v.D(4530,1500,5400,0,H)
    v.X(2520,3670,4430,30,1855,fill='#f6f6f6'); v.D(3670,1700,2520,30,1855)
    v.D(3670,2075,2095,30,1855,fill='#bbb',cls='n'); v.D(3670,1700,2520,735,775,fill='#bbb',cls='n'); v.D(3670,1760,2020,1155,1185,fill='#999',cls='n')
    # dinding sinki + bucu ke ruang tamu
    dinding_sinki(v); v.X(W,0,-3000,0,H); v.X(W+T,T,-3000,0,TILE)
    v.line((W+T,0,12),(W+T,TILE,12),cls='n'); v.line((W+T,TILE-10,T),(W+T,TILE-10,-3000))
    for q in (600,1200): v.line((W+T,q,T),(W+T,q,-3000))
    kelabu_sinki(v); kelabu_kiri(v); aksesori(v)
    tapak(v); paip(v)
    v.D(LEN-LEG,PO-SET,PO,0,PL,fill='#f4f4f4'); v.D(LEN-LEG,PI,PO,PL,SB,fill='#f4f4f4'); v.line((PI,560,LEN-LEG),(PO,560,LEN-LEG)); v.line((PO-14,PL,LEN-LEG),(PO-14,SB,LEN-LEG))
    meja(v)
    # muka tapak (masuk ke dalam), kaki dan slab depan
    v.X(PO-SET,T,LEN-LEG,0,PL); v.line((PO-SET,PL-10,T),(PO-SET,PL-10,LEN-LEG))
    for z in (550,1150,1750): v.line((PO-SET,0,z),(PO-SET,PL-10,z))
    v.X(PO,LEN-LEG,LEN,0,SB); v.X(PO,T,LEN,SB,TOP); v.line((PO,TOP-14,T),(PO,TOP-14,LEN),cls='n')
    v.line((PO,SB,LEN-LEG),(PO,TOP-14,LEN-LEG)); v.line((PO,560,LEN-LEG),(PO,560,LEN))
    v.line((PO,0,LEN-10),(PO,TOP-14,LEN-10))
    for z in (550,1150,1750): v.line((PO,SB,z),(PO,TOP-14,z))
    return v
CSS='''@page{size:A4 portrait;margin:0}body{margin:0}.pg{width:210mm;height:296.5mm;break-after:page;display:flex;align-items:center;justify-content:center;background:#fff}
svg{display:block;border:.3mm solid #111}polygon,polyline{stroke-linejoin:round}.m{stroke:#111;stroke-width:2.4}.n{stroke:#222;stroke-width:1.3}.j{stroke:#888;stroke-width:.9}.f{stroke:#c4c4c4;stroke-width:.8}'''
page=lambda v,b:f'<div class="pg"><svg viewBox="{b}" width="196mm" height="{196*2060/1500:.1f}mm">{"".join(v.o)}</svg></div>'
html=f'<meta charset=utf-8><style>{CSS}</style>'+page(v1(),'-10 0 1500 2060')+page(v2(),'0 0 1500 2060')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None); g=b.new_page(viewport=dict(width=794,height=1123),device_scale_factor=3); g.set_content(html)
    g.pdf(path=f'{OUT}/dapur-1-point-perspective.pdf',prefer_css_page_size=True,print_background=True)
    for e,n in zip(g.query_selector_all('.pg'),['view-1','view-2']): e.screenshot(path=f'{OUT}/{n}.png')
    b.close()
