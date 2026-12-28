"""Dapur 2 (bentuk L): 2 view 1 point perspective + plan, tanpa label.
Dimensi anggaran dari foto, BUKAN ukuran sebenar. Paksi (mm) bermula di bucu dalam:
u = sepanjang dinding sinki (ke arah pintu), w = sepanjang dinding dapur gas (ke arah peti sejuk), h = tinggi.
Guna: CHROMIUM=/laluan/chromium python3 jana.py"""
import os, math
from playwright.sync_api import sync_playwright
OUT=os.path.dirname(os.path.abspath(__file__)); F=775; NEAR=60; EYE=1630
H,TILE,TOP,SB,PL,T=3240,1830,930,830,100,20
D,SET=600,30                              # dalam meja, tapak masuk
UE,WE,LEG=3410,3180,115                   # hujung meja sinki, hujung meja dapur gas, tebal kaki
UL,WR,WB,HB=4380,4230,4150,2640           # dinding kiri, dinding kanan, muka beam, bawah beam
WU0,WU1,WH0,WH1,WD=1085,2215,1005,2415,130   # tingkap sinki + dalam lekuk
KW0,KW1,KH0,KH1,KD=1720,3180,1340,1865,120   # tingkap dapur gas
DU0,DU1,DH=3410,4230,2145                 # pintu (luar bingkai)
SK=(1320,2010,140,515)                    # sinki
G='#ededed'; BL='#8a8a8a'
class V:
    def __init__(s,n): s.n=n; s.o=[]; s.c=0
    def cam(s,p):
        u,w,h=p
        return (1680-u,EYE-h,2720-w) if s.n=='A' else (w-2357,EYE-h,2985-u)
    def scr(s,c):
        cx,cy=(743,1047) if s.n=='A' else (741,1015)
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
    def U(s,u,w0,w1,h0,h1,**k): s.poly([(u,w0,h0),(u,w1,h0),(u,w1,h1),(u,w0,h1)],**k)
    def W(s,w,u0,u1,h0,h1,**k): s.poly([(u0,w,h0),(u1,w,h0),(u1,w,h1),(u0,w,h1)],**k)
    def P(s,h,u0,u1,w0,w1,**k): s.poly([(u0,w0,h),(u1,w0,h),(u1,w1,h),(u0,w1,h)],**k)
    def circ(s,c,r,ax,**k):
        q=[]; a,b=[j for j in range(3) if j!=ax]
        for i in range(36):
            p=list(c); p[a]+=r*math.cos(i*math.pi/18); p[b]+=r*math.sin(i*math.pi/18); q.append(tuple(p))
        s.poly(q,**k)
    def tube(s,ps,r,fill='#fff'):
        c=[s.cam(p) for p in ps]
        if min(q[2] for q in c)<NEAR: return
        w=2*r*F/(sum(q[2] for q in c)/len(c)); q=[s.scr(k) for k in c]
        def trim(a,b):
            L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; return (a[0]+(b[0]-a[0])*1.3/L,a[1]+(b[1]-a[1])*1.3/L)
        i=[trim(q[0],q[1])]+q[1:-1]+[trim(q[-1],q[-2])]
        for z,col,wd in ((q,'#111',w+1.3),(i,fill,max(w-1.3,.6))):
            s.o.append(f'<polyline points="{" ".join("%.1f,%.1f"%k for k in z)}" fill="none" stroke="{col}" stroke-width="{wd:.1f}" stroke-linejoin="round"/>')
    def clip(s,ps):
        s.c+=1; i=f'c{s.n}{s.c}'; s.o.append(f'<clipPath id="{i}"><polygon points="{s.pts(ps,1)}"/></clipPath><g clip-path="url(#{i})">')
    def end(s): s.o.append('</g>')

def rel(v,wall,a0,a1,h0,h1):
    """Blok jubin 600x300 dengan relief bata 150x75 yang timbul-tenggelam."""
    p=(lambda a,h:(a,T,h)) if wall=='S' else (lambda a,h:(T,a,h))
    v.poly([p(a0,h0),p(a1,h0),p(a1,h1),p(a0,h1)],cls='n' if wall=='S' else 'x')
    for i in range(int(a0//150),int(a1//150)+1):
        x0,x1=max(a0,i*150),min(a1,(i+1)*150)
        if x1<=x0: continue
        for r in range(1,60):
            h=TILE-75*r+(14 if i%2 else 0)
            if (TILE-75*r-TILE)%300 and h0<h<h1: v.line(p(x0,h),p(x1,h),cls='f')
    for k in range(0,8):
        if a0<600*k<a1: v.line(p(600*k,h0),p(600*k,h1))
    for h in (TILE-300,TILE-600,TILE-900):
        if h0<h<h1: v.line(p(a0,h),p(a1,h))

def lantai(v):
    for k in range(-1,14): v.line((60+600*k,-0,0),(60+600*k,7000,0),cls='g')
    for k in range(-1,12): v.line((0,200+600*k,0),(7000,200+600*k,0),cls='g')
def lampu(v):
    for u,w in ((1070,930),(3310,955),(1150,3175)): v.circ((u,w,H),75,2,cls='n'); v.circ((u,w,H),58,2,cls='j')

def dinding_sinki(v):
    v.W(0,0,UL,0,H)
    if v.n=='A':
        # pintu: ruang belakang, bingkai, lekuk bingkai
        v.W(0,DU0,DU1,0,DH,fill=BL); v.W(0,DU0+55,DU1-55,0,DH-55,fill='#fafafa',cls='n')
        v.clip([(DU0+55,0,0),(DU1-55,0,0),(DU1-55,0,DH-55),(DU0+55,0,DH-55)])
        v.U(DU1-55,-110,0,0,DH-55,fill='#bbb',cls='n')
        v.poly([(DU0+55,0,DH-55),(DU0+55,-110,DH-55),(DU1-55,-110,DH-55),(DU1-55,0,DH-55)],'#aaa','n'); v.end()
        tingkap_sinki(v)
    rel(v,'S',WU1-T,3360,TOP,TILE); rel(v,'S',T,WU0+T,TOP,TILE); 
    v.W(T,WU0+T,WU1-T,TOP,WH0,cls='n'); v.line((1650,T,TOP),(1650,T,WH0)); v.line((WU0+T,T,WH0-9),(WU1-T,T,WH0-9))
    for a,b in ((WU1-T,3360),(T,WU0+T)): v.line((a,T,TILE),(b,T,TILE),cls='m')
    v.line((3360,T,TOP),(3360,T,TILE),cls='m')
    # soket dan suis
    for a,b,h0,h1 in ((3042,3218,1540,1626),(680,852,1512,1600)):
        v.W(T+8,a,b,h0,h1,fill='#cfcfcf',cls='n'); m=(a+b)/2; v.line((m,T+8,h0),(m,T+8,h1),cls='n')
        v.W(T+8,m+22,m+64,h0+22,h1-22,cls='j'); v.circ((m-43,T+8,(h0+h1)/2),14,1,cls='j')
    v.W(T+8,52,116,1510,1575,cls='n'); v.circ((84,T+8,1542),12,1,cls='j')

def tingkap_sinki(v):
    d=-WD; a,b=WU0,WU1; m=(a+b)/2
    v.W(d,a,b,WH0,WH1,fill=BL)
    def kaca(u0,u1,h0,h1): v.W(d,u0,u1,h0,h1,fill='#f7f7f7',cls='n')
    for x0,x1 in ((a+35,m-28),(m+28,b-35)):
        kaca(x0,x1,2115,WH1-35)
        v.W(d,x0,x1,WH0+30,2055,fill='#9c9c9c',cls='n')     # daun tingkap
        x0+=40; x1-=40; c=(x0+x1)/2
        for p,q in ((x0,c-15),(c+15,x1)):
            for r,t in ((WH0+75,1350),(1382,1680),(1712,2015)): kaca(p,q,r,t)
    for x in (m-45,m+45): v.tube([(x,d+25,1590),(x,d+25,1470)],11)
    # lekuk (reveal): plaster di atas, jubin timbul di bawah
    for u,i in ((a,1),(b,-1)):
        v.U(u,d,0,TILE,WH1); v.U(u+i*T,d,T,WH0,TILE,cls='n')
        for r in range(1,11):
            if r%4: v.line((u+i*T,d,TILE-75*r),(u+i*T,T,TILE-75*r),cls='f')
            else: v.line((u+i*T,d,TILE-75*r),(u+i*T,T,TILE-75*r))
        v.poly([(u,0,TILE),(u,d,TILE),(u+i*T,d,TILE),(u+i*T,T,TILE),(u,T,TILE)],'#ddd','n')
    v.P(WH1,a,b,d,0); v.P(WH0,a+T,b-T,d,T)
    v.line((1650,d,WH0),(1650,T,WH0))

def dinding_gas(v):
    v.U(0,0,WR,0,H)
    if v.n=='B':
        d=-KD; m=(KW0+KW1)/2
        v.U(d,KW0,KW1,KH0,KH1,fill=BL)
        v.U(d,KW0+40,m-22,KH0+45,KH1-40,fill='#f7f7f7',cls='n'); v.U(d,m+22,KW1-40,KH0+45,KH1-40,fill='#f7f7f7',cls='n')
        v.line((d,m-22,KH0),(d,m-22,KH1),cls='n'); v.line((d,m+22,KH0),(d,m+22,KH1),cls='n'); v.tube([(d+20,m+34,1640),(d+20,m+34,1580)],9)
        for w in (KW0,KW1): v.poly([(0,w,KH0),(d,w,KH0),(d,w,KH1),(0,w,KH1)])
        v.poly([(0,KW0,KH1),(d,KW0,KH1),(d,KW1,KH1),(0,KW1,KH1)]); v.poly([(T,KW0,KH0),(d,KW0,KH0),(d,KW1,KH0),(T,KW1,KH0)])
    rel(v,'K',T,KW0,TOP,TILE); rel(v,'K',KW0,WE,TOP,KH0)
    v.line((T,T,TILE),(T,KW0,TILE),(T,KW0,KH0),(T,WE,KH0),(T,WE,TOP),cls='m')
    v.U(8,980,1068,1870,1958,cls='n'); v.circ((8,1024,1905),12,0,cls='j'); v.U(8,1040,1056,1925,1945,cls='j')
    v.line((T,T,TOP),(T,T,TILE),cls='m')

def bawah(v):
    e=SET
    v.W(T,T,UE-LEG,PL,SB,fill=G,cls='n'); v.U(T,T,WE-LEG,PL,SB,fill=G,cls='n')
    v.poly([(T,T,PL),(UE-LEG,T,PL),(UE-LEG,D-e,PL),(D-e,D-e,PL),(D-e,WE-LEG,PL),(T,WE-LEG,PL)],G)
    for u in (1200,1800,2400,3000): v.line((u,T,PL),(u,D-e,PL))
    for w in (1200,1800,2400,3000): v.line((T,w,PL),(D-e,w,PL))
    v.line((D-e,T,PL),(D-e,D-e,PL)); v.line((T,D-e,PL),(D-e,D-e,PL))
    v.W(D-e,D-e,UE-LEG,0,PL); v.U(D-e,D-e,WE-LEG,0,PL)
    v.line((D-e,D-e,PL-10),(UE-LEG,D-e,PL-10)); v.line((D-e,D-e,PL-10),(D-e,WE-LEG,PL-10))
    if v.n=='A':
        # bawah mangkuk sinki, paip buang
        a,b,c,d=SK
        v.tube([(1665,300,650),(1665,300,585),(1665,370,560),(1665,378,PL)],25,'#ddd'); v.tube([(1665,300,640),(1665,300,600)],42,'#ddd'); v.tube([(1665,378,150),(1665,378,PL)],36)
        v.tube([(1665,340,575),(1665,345,535)],38,'#ddd')
        v.W(d,a,b,665,SB,fill='#d5d5d5'); 
        # penyekat meja sinki
        v.U(1127,T,555,PL,SB,fill='#f4f4f4'); v.W(555,1018,1127,PL,SB)
        # kaki hujung
        v.U(UE-LEG,T,D,PL,SB,fill='#f4f4f4'); v.U(UE-LEG,D-e,D,0,SB,fill='#f4f4f4',cls='n')
        v.W(D,UE-LEG,UE,0,SB); v.line((UE-LEG,D,665),(UE,D,665)); v.line((UE-LEG,T,665),(UE-LEG,D,665))
    else:
        v.U(1127,T,555,PL,SB,fill='#f4f4f4'); v.W(555,1018,1127,PL,SB)
        v.W(1570,T,555,PL,SB,fill='#f4f4f4'); v.U(555,1570,1675,PL,SB)
        v.W(WE-LEG,T,D,PL,SB,fill='#f4f4f4'); v.W(WE-LEG,D-e,D,0,SB,fill='#f4f4f4',cls='n')
        v.U(D,WE-LEG,WE,0,SB); v.line((D,WE-LEG,640),(D,WE,640)); v.line((T,WE-LEG,640),(D,WE-LEG,640))

def meja(v):
    v.W(D,D,UE,SB,TOP); v.U(D,D,WE,SB,TOP)
    ju=(1240,1845,2450,3075); jw=(1700,2300,2930)
    for u in ju: v.line((u,D,SB),(u,D,TOP))
    for w in jw: v.line((D,w,SB),(D,w,TOP))
    v.poly([(T,T,TOP),(UE,T,TOP),(UE,D,TOP),(D,D,TOP),(D,WE,TOP),(T,WE,TOP)])
    v.line((D,D-9,TOP),(UE,D-9,TOP)); v.line((D-9,D,TOP),(D-9,WE,TOP))
    # alur sambungan: jalur bucu depan + potongan
    v.line((1070,T,TOP),(1070,530,TOP),(UE,530,TOP),cls='n')
    for u in ju: v.line((u,530,TOP),(u,D,TOP))
    for w in jw: v.line((T,w,TOP),(D,w,TOP))
    if v.n=='A':
        a,b,c,d=SK; r=lambda e,h:[(a+e,c+e,h),(b-e,c+e,h),(b-e,d-e,h),(a+e,d-e,h)]
        A=r(0,TOP); B=r(12,675); v.poly(A,'#bdbdbd'); v.clip(A); v.poly(B,'#a8a8a8','n')
        for p,q in zip(A,B): v.line(p,q,cls='n')
        v.end(); v.poly(A,'none')
        x=1655; v.circ((x,82,TOP),32,2,cls='n')
        arc=[(x,82+105-105*math.cos(t*math.pi/10),1230+105*math.sin(t*math.pi/10)) for t in range(11)]
        v.tube([(x,82,TOP)]+arc+[(x,295,1165)],15); v.tube([(x,293,1215),(x,297,1130)],22); v.tube([(x,82,TOP),(x,82,1030)],25)
        v.tube([(x+20,95,985),(x+62,95,985)],15); v.tube([(x+58,95,980),(x+66,95,1070)],7)
    # dapur gas
    v.P(TOP+6,100,530,770,1510,fill='#d8d8d8')
    for w in (945,1335):
        for r,f in ((108,'#fff'),(92,'#eee'),(58,'#999'),(26,'#fff')): v.circ((265,w,TOP+8),r,2,fill=f,cls='n')
    for w in (1090,1190): v.circ((430,w,TOP+8),26,2,cls='n'); v.tube([(430,w,TOP+8),(430,w,TOP+42)],15)

def viewA():
    v=V('A'); lantai(v); lampu(v)
    v.U(UL,0,2650,0,H); v.U(UL,0,2650,0,100,cls='n')
    dinding_sinki(v)
    # daun pintu terbuka ke dalam
    v.U(DU1-50,0,730,8,DH-60,fill='#dcdcdc'); v.poly([(DU1-50,730,8),(DU1-10,730,8),(DU1-10,730,DH-60),(DU1-50,730,DH-60)],'#bbb','n')
    v.U(DU1-50,230,520,900,1900,fill='none',cls='n')
    dinding_gas(v); v.line((0,0,TILE),(0,0,H),cls='m')
    bawah(v); meja(v); return v
def viewB():
    v=V('B'); lantai(v); lampu(v)
    dinding_gas(v); dinding_sinki(v); v.line((T,T,TOP),(T,T,TILE),cls='m')
    # dinding kanan: beam timbul di atas, skirting di bawah
    v.W(WR,0,2900,0,HB); v.W(WR-12,0,2900,0,100,cls='n')
    v.poly([(0,WB,HB),(0,WR,HB),(2900,WR,HB),(2900,WB,HB)],'#ccc'); v.W(WB,0,2900,HB,H)
    v.U(12,WE,WR-12,0,100,cls='n')
    # peti sejuk (di belakang hujung meja dari sudut ini)
    v.W(3215,60,760,25,1780,fill='#f4f4f4'); v.W(3215,768,830,40,1790,fill='#e4e4e4'); v.U(830,3215,4125,40,1790)
    v.U(830,3622,3650,40,1790,fill='#bbb',cls='n');
    v.U(800,3240,4100,0,40,fill='#999',cls='n')
    bawah(v); meja(v)
    return v

class Plan:
    """Pandangan atas, arah sama dengan view dinding sinki: dinding sinki di atas, dapur gas di kanan."""
    K=1500/5150
    def __init__(s): s.o=[]
    def q(s,ps): return ' '.join('%.1f,%.1f'%((4680-u)*s.K,(w+430)*s.K) for u,w in ps)
    def poly(s,ps,fill='#fff',cls='m'): s.o.append(f'<polygon points="{s.q(ps)}" fill="{fill}" class="{cls}"/>')
    def R(s,u0,u1,w0,w1,**k): s.poly([(u0,w0),(u1,w0),(u1,w1),(u0,w1)],**k)
    def line(s,*ps,cls='j'): s.o.append(f'<polyline points="{s.q(ps)}" fill="none" class="{cls}"/>')
    def circ(s,u,w,r,**k): s.poly([(u+r*math.cos(i*math.pi/18),w+r*math.sin(i*math.pi/18)) for i in range(36)],**k)
def plan():
    v=Plan(); Q=150; B='#bdbdbd'
    for k in range(8): v.line((60+600*k,0),(60+600*k,WR),cls='g')
    for k in range(7): v.line((0,200+600*k),(UL,200+600*k),cls='g')
    # dinding dipotong (bukaan pintu dan tingkap dibiarkan)
    v.poly([(-Q,-Q),(WU0,-Q),(WU0,0),(0,0),(0,KW0),(-Q,KW0)],B)
    v.R(WU1,DU0,-Q,0,fill=B)
    v.poly([(DU1,-Q),(UL+Q,-Q),(UL+Q,1500),(UL,1500),(UL,0),(DU1,0)],B)
    v.poly([(-Q,KW1),(0,KW1),(0,WR),(3300,WR),(3300,WR+Q),(-Q,WR+Q)],B)
    z=lambda ps:v.line(*ps,cls='n')
    m=UL+Q/2; z([(UL-60,1500),(m-30,1500),(m-12,1535),(m+12,1465),(m+30,1500),(UL+Q+60,1500)])
    m=WR+Q/2; z([(3300,WR-60),(3300,m-30),(3335,m-12),(3265,m+12),(3300,m+30),(3300,WR+Q+60)])
    # tingkap: lekuk dan bingkai
    v.R(WU0,WU1,-Q,0,cls='n'); v.R(WU0,WU1,-WD-20,-WD+25,fill=BL,cls='n'); v.R((WU0+WU1)/2-28,(WU0+WU1)/2+28,-WD-20,-WD+45,cls='n')
    v.R(-Q,0,KW0,KW1,cls='n'); v.R(-KD-20,-KD+20,KW0,KW1,fill=BL,cls='n'); m=(KW0+KW1)/2; v.R(-KD-2,-KD+38,m-22,KW1,cls='n'); v.R(-KD-20,-KD+18,KW0,m+22,cls='n')
    # jubin timbul, termasuk masuk ke lekuk tingkap sinki
    v.poly([(3360,0),(WU1,0),(WU1,-WD+25),(WU1-T,-WD+25),(WU1-T,T),(3360,T)],cls='n')
    v.poly([(0,0),(WU0,0),(WU0,-WD+25),(WU0+T,-WD+25),(WU0+T,T),(T,T),(T,WE),(0,WE)],cls='n')
    v.line((WU0+T,T),(WU1-T,T),cls='n')
    # pintu: bingkai, daun terbuka, lengkung ayunan
    v.R(DU0,DU0+55,-Q,0,fill=BL,cls='n'); v.R(DU1-55,DU1,-Q,0,fill=BL,cls='n'); h=DU1-55; L=710
    v.R(h,h+40,0,L); v.line(*[(h-L*math.sin(i*math.pi/36),L*math.cos(i*math.pi/36)) for i in range(19)],cls='c')
    # meja L
    v.poly([(T,T),(UE,T),(UE,D),(D,D),(D,WE),(T,WE)])
    v.line((UE,D-9),(D-9,D-9),(D-9,WE)); v.line((1070,T),(1070,530),(UE,530),cls='n')
    for u in (1240,1845,2450,3075): v.line((u,530),(u,D))
    for w in (1700,2300,2930): v.line((T,w),(D,w))
    # terlindung di bawah meja: tapak, penyekat, kaki, paip buang
    e=SET; v.line((UE-LEG,D-e),(D-e,D-e),(D-e,WE-LEG),cls='h'); v.line((UE-LEG,T),(UE-LEG,D),cls='h'); v.line((T,WE-LEG),(D,WE-LEG),cls='h')
    v.R(1018,1127,T,555,fill='none',cls='h'); v.R(T,555,1570,1675,fill='none',cls='h')
    a,b,c,d=SK; v.R(a,b,c,d,fill='#d0d0d0'); v.R(a+22,b-22,c+22,d-22,fill='#e2e2e2',cls='n')
    for p,q in (((a,c),(a+22,c+22)),((b,c),(b-22,c+22)),((a,d),(a+22,d-22)),((b,d),(b-22,d-22))): v.line(p,q,cls='n')
    v.circ(1665,325,45,cls='n'); v.circ(1665,325,28,cls='j'); v.circ(1665,378,30,fill='none',cls='h')
    v.circ(1655,82,27,cls='n'); v.R(1641,1669,82,300,cls='n'); v.R(1677,1720,87,103,cls='n')
    # dapur gas
    v.R(100,530,770,1510,fill='#d8d8d8')
    for w in (945,1335):
        for r,f in ((108,'#fff'),(92,'#eee'),(58,'#999'),(26,'#fff')): v.circ(265,w,r,fill=f,cls='n')
    for w in (1090,1190): v.circ(430,w,26,cls='n')
    # soket (muka plat)
    for p in ((3042,3218),(680,852),(52,116)): v.R(*p,T,T+12,fill='#666',cls='n')
    v.R(0,12,980,1068,fill='#666',cls='n')
    # peti sejuk, skirting, muka beam di atas
    v.R(60,760,3215,4125,fill='#f6f6f6'); v.R(768,830,3215,4125); v.line((768,3636),(830,3636),cls='n')
    v.R(12,3300,WR-12,WR,cls='n'); v.line((0,WB),(3300,WB),cls='h')
    for u,w in ((1070,930),(3310,955),(1150,3175)): v.circ(u,w,75,fill='none',cls='c')
    return v
CSS='''@page{size:A4 portrait;margin:0}body{margin:0}.pg{width:210mm;height:296.5mm;break-after:page;display:flex;align-items:center;justify-content:center;background:#fff}.pg:last-child{break-after:auto}
svg{display:block;border:.3mm solid #111}polygon,polyline{stroke-linejoin:round}.x{stroke:none}.m{stroke:#111;stroke-width:2.4}.n{stroke:#222;stroke-width:1.3}.j{stroke:#888;stroke-width:.9}.g{stroke:#c4c4c4;stroke-width:.8}.f{stroke:#cfcfcf;stroke-width:.6}
.h{stroke:#444;stroke-width:1.2;stroke-dasharray:7 4}.c{stroke:#999;stroke-width:.9;stroke-dasharray:12 4 2 4}'''
def page(v,x,y,w,h): return f'<div class="pg"><svg viewBox="{x} {y} {w} {h}" width="196mm" height="{196*h/w:.1f}mm">{"".join(v.o)}</svg></div>'
if __name__=='__main__':
    html=f'<meta charset=utf-8><style>{CSS}</style>'+page(viewA(),-60,120,1560,1850)+page(viewB(),-60,120,1560,1850)+page(plan(),0,0,1500,1480)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None); g=b.new_page(viewport=dict(width=794,height=1123),device_scale_factor=3); g.set_content(html)
        g.pdf(path=f'{OUT}/dapur-2-ukuran-site.pdf',prefer_css_page_size=True,print_background=True)
        for e,n in zip(g.query_selector_all('.pg'),['view-1-sinki','view-2-dapur-gas','plan']): e.screenshot(path=f'{OUT}/{n}.png')
        b.close()
