"""Dapur 2 (bentuk L): view 1 point perspective, plan dan elevation dengan ukuran site.
Meja, tingkap dapur gas dan peti sejuk ikut ukuran site; siling, pintu dan tingkap sinki masih anggaran. Paksi (mm) bermula di bucu dalam:
u = sepanjang dinding sinki (ke arah pintu), w = sepanjang dinding dapur gas (ke arah peti sejuk), h = tinggi.
Guna: CHROMIUM=/laluan/chromium python3 jana.py"""
import os, math
from playwright.sync_api import sync_playwright
OUT=os.path.dirname(os.path.abspath(__file__)); F=775; NEAR=60; EYE=1630
# --- UKURAN SITE (dari foto bertanda) ---
T=25                                      # jubin timbul dari plaster
TOP,SB=860,774                            # atas meja, bawah slab (86)
PL=75                                     # tinggi tapak (sinki dan dapur gas, disahkan)
UE,WE=T+3340,T+3207                       # hujung meja sinki, hujung meja dapur gas
DU,DW=UE-2745,WE-2623                     # muka depan meja dapur gas (u), muka depan meja sinki (w)
LEG,LEGK,SET=107,108,33
SK=(DU+675,DU+675+710,DW-105-400,DW-105)  # sinki
PSU=UE-LEG-2165; PSU0,PSW=PSU-108,482   # penyekat meja sinki
PKW=WE-LEGK-1403; PKW0,PKU=PKW-110,483  # penyekat meja dapur gas
HW1=WE-1698; HW0,HU1=HW1-760,DU-87; HU0=HU1-440   # dapur gas
AL0,AL1=SK[0]-210,SK[1]+240               # sambungan meja kanan/kiri sinki
KW0,KW1,KH0,KH1=1740,3190,TOP+412,TOP+412+512     # tingkap dapur gas
WR,HB=4362,2380                           # dinding kanan, bawah kotak 50x80
SOK=(WR-3291-87,WR-3291,TOP+940,TOP+940+88)       # soket atas jubin
PETI=(920,640,1800)
TR=13                                     # jubin dalam lekuk tingkap sinki
H,TILE=TOP+2370,TOP+893                   # siling, atas jubin
WU1=UE-1125; WU0=WU1-1160                 # tingkap sinki (plaster)
WH0=TOP+100; WH1=WH0+1430                 # ambang, tinggi tingkap sinki
SL=(UE-163-170,UE-163,TOP+595,TOP+595+88) # soket kiri
SR=(WU0+TR-225-172,WU0+TR-225,TOP+597,TOP+597+86)  # soket kanan
# --- ANGGARAN (belum diukur) ---
UL,KD,WD=4380,120,130
DU0,DU1,DH=3410,4230,2075
FW=WE+90; FU=70                           # kedudukan peti sejuk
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
    rel(v,'S',WU1-TR,UE,TOP,TILE); rel(v,'S',T,WU0+TR,TOP,TILE); 
    v.W(T,WU0+TR,WU1-TR,TOP,WH0,cls='n'); v.line((1650,T,TOP),(1650,T,WH0)); v.line((WU0+TR,T,WH0-9),(WU1-TR,T,WH0-9))
    for a,b in ((WU1-TR,UE),(T,WU0+TR)): v.line((a,T,TILE),(b,T,TILE),cls='m')
    v.line((UE,T,TOP),(UE,T,TILE),cls='m')
    # soket dan suis
    for a,b,h0,h1 in (SL,SR):
        v.W(T+8,a,b,h0,h1,fill='#cfcfcf',cls='n'); m=(a+b)/2; v.line((m,T+8,h0),(m,T+8,h1),cls='n')
        v.W(T+8,m+22,m+64,h0+22,h1-22,cls='j'); v.circ((m-43,T+8,(h0+h1)/2),14,1,cls='j')
    v.W(T+8,52,116,1440,1505,cls='n'); v.circ((84,T+8,1472),12,1,cls='j')

def tingkap_sinki(v):
    d=-WD; a,b=WU0,WU1; m=(a+b)/2
    v.W(d,a,b,WH0,WH1,fill=BL)
    def kaca(u0,u1,h0,h1): v.W(d,u0,u1,h0,h1,fill='#f7f7f7',cls='n')
    for x0,x1 in ((a+35,m-28),(m+28,b-35)):
        kaca(x0,x1,WH1-300,WH1-35)
        v.W(d,x0,x1,WH0+30,WH1-360,fill='#9c9c9c',cls='n')     # daun tingkap
        x0+=40; x1-=40; c=(x0+x1)/2
        for p,q in ((x0,c-15),(c+15,x1)):
            for r,t in ((WH0+75,WH0+355),(WH0+387,WH0+680),(WH0+712,WH0+1030)): kaca(p,q,r,t)
    for x in (m-45,m+45): v.tube([(x,d+25,1520),(x,d+25,1400)],11)
    # lekuk (reveal): plaster di atas, jubin timbul di bawah
    for u,i in ((a,1),(b,-1)):
        v.U(u,d,0,TILE,WH1); v.U(u+i*TR,d,T,WH0,TILE,cls='n')
        for r in range(1,11):
            if r%4: v.line((u+i*TR,d,TILE-75*r),(u+i*TR,T,TILE-75*r),cls='f')
            else: v.line((u+i*TR,d,TILE-75*r),(u+i*TR,T,TILE-75*r))
        v.poly([(u,0,TILE),(u,d,TILE),(u+i*TR,d,TILE),(u+i*TR,T,TILE),(u,T,TILE)],'#ddd','n')
    v.P(WH1,a,b,d,0); v.P(WH0,a+TR,b-TR,d,T)
    v.line((1650,d,WH0),(1650,T,WH0))

def dinding_gas(v):
    v.U(0,0,WR,0,H)
    if v.n=='B':
        d=-KD; m=(KW0+KW1)/2
        v.U(d,KW0,KW1,KH0,KH1,fill=BL)
        v.U(d,KW0+40,m-22,KH0+45,KH1-40,fill='#f7f7f7',cls='n'); v.U(d,m+22,KW1-40,KH0+45,KH1-40,fill='#f7f7f7',cls='n')
        v.line((d,m-22,KH0),(d,m-22,KH1),cls='n'); v.line((d,m+22,KH0),(d,m+22,KH1),cls='n'); v.tube([(d+20,m+34,1560),(d+20,m+34,1500)],9)
        for w in (KW0,KW1): v.poly([(0,w,KH0),(d,w,KH0),(d,w,KH1),(0,w,KH1)])
        v.poly([(0,KW0,KH1),(d,KW0,KH1),(d,KW1,KH1),(0,KW1,KH1)]); v.poly([(T,KW0,KH0),(d,KW0,KH0),(d,KW1,KH0),(T,KW1,KH0)])
    rel(v,'K',T,KW0,TOP,TILE); rel(v,'K',KW0,WE,TOP,KH0)
    v.line((T,T,TILE),(T,KW0,TILE),(T,KW0,KH0),(T,WE,KH0),(T,WE,TOP),cls='m')
    v.U(8,*SOK,cls='n'); v.circ((8,SOK[0]+43,SOK[2]+34),12,0,cls='j'); v.U(8,SOK[0]+60,SOK[0]+76,SOK[2]+55,SOK[2]+75,cls='j')
    v.line((T,T,TOP),(T,T,TILE),cls='m')

def bawah(v):
    a,b=DU-SET,DW-SET; tint='#f4f4f4'
    v.W(0,0,UE-LEG,PL,SB,fill=G,cls='n'); v.U(0,0,WE-LEGK,PL,SB,fill=G,cls='n')
    v.poly([(0,0,PL),(UE-LEG,0,PL),(UE-LEG,b,PL),(a,b,PL),(a,WE-LEGK,PL),(0,WE-LEGK,PL)],G)
    v.line((a,0,PL),(a,b,PL)); v.line((0,b,PL),(a,b,PL))
    v.W(b,a,UE-LEG,0,PL); v.U(a,b,WE-LEGK,0,PL)
    v.line((a,b,PL-9),(UE-LEG,b,PL-9)); v.line((a,b,PL-9),(a,WE-LEGK,PL-9))
    if v.n=='A':
        c0,c1,c,d=SK
        x=(c0+c1)/2
        v.tube([(x,300,600),(x,300,535),(x,370,510),(x,378,PL)],25,'#ddd'); v.tube([(x,300,590),(x,300,550)],42,'#ddd'); v.tube([(x,378,PL+50),(x,378,PL)],36); v.tube([(x,340,525),(x,345,485)],38,'#ddd')
        v.W(d,c0,c1,605,SB,fill='#d5d5d5')
        v.U(PSU,0,PSW,PL,SB,fill=tint); v.W(PSW,PSU0,PSU,PL,SB)
        v.U(UE-LEG,0,DW,PL,SB,fill=tint); v.U(UE-LEG,b,DW,0,SB,fill=tint,cls='n'); v.W(DW,UE-LEG,UE,0,SB)
    else:
        v.U(PSU,0,PSW,PL,SB,fill=tint); v.W(PSW,PSU0,PSU,PL,SB)
        v.W(PKW0,0,PKU,PL,SB,fill=tint); v.W(PKW,0,PKU,PL,SB,fill=tint) if 0 else None; v.U(PKU,PKW0,PKW,PL,SB)
        v.W(WE-LEGK,0,DU,PL,SB,fill=tint); v.W(WE-LEGK,a,DU,0,SB,fill=tint,cls='n'); v.U(DU,WE-LEGK,WE,0,SB)

def meja(v):
    v.W(DW,DU,UE,SB,TOP); v.U(DU,DW,WE,SB,TOP)
    v.poly([(T,T,TOP),(UE,T,TOP),(UE,DW,TOP),(DU,DW,TOP),(DU,WE,TOP),(T,WE,TOP)])
    v.line((AL0,T,TOP),(AL0,DW-70,TOP),(AL1,DW-70,TOP),(AL1,T,TOP),cls='n')
    if v.n=='A':
        a,b,c,d=SK; r=lambda e,h:[(a+e,c+e,h),(b-e,c+e,h),(b-e,d-e,h),(a+e,d-e,h)]
        A=r(0,TOP); B=r(12,615); v.poly(A,'#bdbdbd'); v.clip(A); v.poly(B,'#a8a8a8','n')
        for p,q in zip(A,B): v.line(p,q,cls='n')
        v.end(); v.poly(A,'none')
        x=(a+b)/2; w=68; v.circ((x,w,TOP),30,2,cls='n')
        arc=[(x,w+105-105*math.cos(t*math.pi/10),1160+105*math.sin(t*math.pi/10)) for t in range(11)]
        v.tube([(x,w,TOP)]+arc+[(x,w+213,1095)],15); v.tube([(x,w+211,1145),(x,w+215,1060)],22); v.tube([(x,w,TOP),(x,w,960)],25)
        v.tube([(x+20,w+13,915),(x+62,w+13,915)],15); v.tube([(x+58,w+13,910),(x+66,w+13,1000)],7)
    v.P(TOP+6,HU0,HU1,HW0,HW1,fill='#d8d8d8')
    for w in (HW0+185,HW1-185):
        for r,f in ((108,'#fff'),(92,'#eee'),(58,'#999'),(26,'#fff')): v.circ((HU0+165,w,TOP+8),r,2,fill=f,cls='n')
    for w in (HW0+330,HW1-330): v.circ((HU1-90,w,TOP+8),26,2,cls='n'); v.tube([(HU1-90,w,TOP+8),(HU1-90,w,TOP+42)],15)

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
    # dinding kanan: kotak timbul 50 (keluar) x 80 (tinggi), skirting
    v.W(WR,0,2900,0,H); v.W(WR-12,0,2900,0,100,cls='n')
    v.W(WR-50,0,2900,HB,HB+80); v.poly([(0,WR-50,HB),(0,WR,HB),(2900,WR,HB),(2900,WR-50,HB)],'#ccc')
    v.U(12,WE,WR-12,0,100,cls='n')
    L,P,Q=PETI; f0,f1=FW,FW+L; u0,u1=FU,FU+P
    v.W(f0,u0,u1-60,25,Q-10,fill='#f4f4f4'); v.W(f0,u1-55,u1,40,Q,fill='#e4e4e4'); v.U(u1,f0,f1,40,Q)
    v.U(u1,f0+405,f0+433,40,Q,fill='#bbb',cls='n'); v.U(u1-30,f0+25,f1-25,0,40,fill='#999',cls='n')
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
def plan(bawah_meja=False):
    v=Plan(); Q=150; B='#bdbdbd'
    for k in range(8): v.line((60+600*k,0),(60+600*k,WR),cls='g')
    for k in range(8): v.line((0,200+600*k),(UL,200+600*k),cls='g') if 200+600*k<WR else None
    v.poly([(-Q,-Q),(WU0,-Q),(WU0,0),(0,0),(0,KW0),(-Q,KW0)],B)
    v.R(WU1,DU0,-Q,0,fill=B)
    v.poly([(DU1,-Q),(UL+Q,-Q),(UL+Q,1500),(UL,1500),(UL,0),(DU1,0)],B)
    v.poly([(-Q,KW1),(0,KW1),(0,WR),(3300,WR),(3300,WR+Q),(-Q,WR+Q)],B)
    z=lambda ps:v.line(*ps,cls='n')
    m=UL+Q/2; z([(UL-60,1500),(m-30,1500),(m-12,1535),(m+12,1465),(m+30,1500),(UL+Q+60,1500)])
    m=WR+Q/2; z([(3300,WR-60),(3300,m-30),(3335,m-12),(3265,m+12),(3300,m+30),(3300,WR+Q+60)])
    v.R(WU0,WU1,-Q,0,cls='n'); v.R(WU0,WU1,-WD-20,-WD+25,fill=BL,cls='n')
    m=(KW0+KW1)/2; v.R(-Q,0,KW0,KW1,cls='n'); v.R(-KD-20,-KD+20,KW0,KW1,fill=BL,cls='n'); v.R(-KD-2,-KD+38,m-22,KW1,cls='n'); v.R(-KD-20,-KD+18,KW0,m+22,cls='n')
    if not bawah_meja: v.poly([(UE,0),(WU1,0),(WU1,-WD+25),(WU1-TR,-WD+25),(WU1-TR,T),(UE,T)],cls='n')
    if not bawah_meja: v.poly([(0,0),(WU0,0),(WU0,-WD+25),(WU0+TR,-WD+25),(WU0+TR,T),(T,T),(T,WE),(0,WE)],cls='n')
    v.line((WU0+TR,T),(WU1-TR,T),cls='n')
    v.R(DU0,DU0+55,-Q,0,fill=BL,cls='n'); v.R(DU1-55,DU1,-Q,0,fill=BL,cls='n'); h=DU1-55; L=710
    v.R(h,h+40,0,L); v.line(*[(h-L*math.sin(i*math.pi/36),L*math.cos(i*math.pi/36)) for i in range(19)],cls='c')
    a,b=DU-SET,DW-SET; top=[(T,T),(UE,T),(UE,DW),(DU,DW),(DU,WE),(T,WE)]
    if bawah_meja:
        v.poly([(0,0),(UE-LEG,0),(UE-LEG,b),(a,b),(a,WE-LEGK),(0,WE-LEGK)],G)
        v.R(UE-LEG,UE,0,DW,fill=B); v.R(0,DU,WE-LEGK,WE,fill=B)
        v.R(PSU0,PSU,0,PSW,fill=B); v.R(0,PKU,PKW0,PKW,fill=B)
        v.poly(top,'none','h'); x=(SK[0]+SK[1])/2; v.R(*SK,fill='none',cls='h'); v.circ(x,378,30,cls='n'); v.circ(x,378,22,cls='j')
    else:
        v.poly(top); v.line((AL0,T),(AL0,DW-70),(AL1,DW-70),(AL1,T),cls='n')
        e,f,c,d=SK; v.R(e,f,c,d,fill='#d0d0d0'); v.R(e+22,f-22,c+22,d-22,fill='#e2e2e2',cls='n')
        for p,q in (((e,c),(e+22,c+22)),((f,c),(f-22,c+22)),((e,d),(e+22,d-22)),((f,d),(f-22,d-22))): v.line(p,q,cls='n')
        x=(e+f)/2; v.circ(x,300,45,cls='n'); v.circ(x,300,28,cls='j')
        v.circ(x,68,27,cls='n'); v.R(x-14,x+14,68,283,cls='n'); v.R(x+22,x+65,73,89,cls='n')
        v.R(HU0,HU1,HW0,HW1,fill='#d8d8d8')
        for w in (HW0+185,HW1-185):
            for r,f in ((108,'#fff'),(92,'#eee'),(58,'#999'),(26,'#fff')): v.circ(HU0+165,w,r,fill=f,cls='n')
        for w in (HW0+330,HW1-330): v.circ(HU1-90,w,26,cls='n')
        v.R(0,12,SOK[0],SOK[1],fill='#666',cls='n')
    L,P,_=PETI; v.R(FU,FU+P-60,FW,FW+L,fill='#f6f6f6'); v.R(FU+P-55,FU+P,FW,FW+L); v.line((FU+P-55,FW+419),(FU+P,FW+419),cls='n')
    v.R(12,3300,WR-12,WR,cls='n'); v.line((0,WR-50),(3300,WR-50),cls='h')
    return v

CSS='''@page{size:A4 portrait;margin:0}body{margin:0}.pg{width:210mm;height:296.5mm;break-after:page;display:flex;align-items:center;justify-content:center;background:#fff}.pg:last-child{break-after:auto}
svg{display:block;border:.3mm solid #111}polygon,polyline{stroke-linejoin:round}.x{stroke:none}.m{stroke:#111;stroke-width:2.4}.n{stroke:#222;stroke-width:1.3}.j{stroke:#888;stroke-width:.9}.g{stroke:#c4c4c4;stroke-width:.8}.f{stroke:#cfcfcf;stroke-width:.6}
.h{stroke:#444;stroke-width:1.2;stroke-dasharray:7 4}.c{stroke:#999;stroke-width:.9;stroke-dasharray:12 4 2 4}'''
# ================= DIMENSI =================
def dsvg(p,q,txt,t=.5,side=1,lab=None,calc=False,gap=7,fs=21,rot=True):
    """Garis ukuran dari p ke q (titik skrin). lab = kedudukan label dengan garis penunjuk."""
    c='c2' if calc else 'c1'; (x1,y1),(x2,y2)=p,q; L=math.hypot(x2-x1,y2-y1) or 1; ux,uy=(x2-x1)/L,(y2-y1)/L
    o=[f'<path class="{c}" d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}'+''.join(f'M{x-7*(ux-uy)*.75:.1f} {y-7*(uy+ux)*.75:.1f}L{x+7*(ux-uy)*.75:.1f} {y+7*(uy+ux)*.75:.1f}M{x-uy*8:.1f} {y+ux*8:.1f}L{x+uy*8:.1f} {y-ux*8:.1f}' for x,y in (p,q))+'"/>']
    mx,my=x1+(x2-x1)*t,y1+(y2-y1)*t
    if lab:
        lx,ly=lab; o.append(f'<path class="{c} ld" d="M{mx:.1f} {my:.1f}L{lx:.1f} {ly:.1f}"/><text class="{c}t" x="{lx:.1f}" y="{ly+7:.1f}" font-size="{fs}" text-anchor="middle">{txt}</text>')
    else:
        a=math.degrees(math.atan2(uy,ux)) if rot else 0
        if a>90.01: a-=180
        if a<=-90: a+=180
        r=math.radians(a); k=-gap if side>0 else gap+fs*.72
        o.append(f'<text class="{c}t" font-size="{fs}" text-anchor="middle" transform="translate({mx-k*math.sin(r):.1f} {my+k*math.cos(r):.1f}) rotate({a:.1f})">{txt}</text>')
    return ''.join(o)
def D3(v):
    return lambda a,b,txt,**k: v.o.append(dsvg(v.scr(v.cam(a)),v.scr(v.cam(b)),txt,**k))
def D2(v):
    pt=lambda p:tuple(float(z) for z in v.q([p]).split(','))
    def f(a,b,txt,ext=(),**k):
        for e,g in ext: v.o.append(f'<path class="ex" d="M{pt(e)[0]} {pt(e)[1]}L{pt(g)[0]} {pt(g)[1]}"/>')
        if 'lab' in k: k['lab']=pt(k['lab'])
        v.o.append(dsvg(pt(a),pt(b),txt,**k))
    return f

def dimA():
    v=viewA(); d=D3(v); y=DW
    d((UE,T,1180),(T,T,1180),'3340',t=.84)
    q=y-28; d((UE,q,TOP),(SK[1],q,TOP),'1360'); d((SK[1],q,TOP),(SK[0],q,TOP),'710',t=.3); d((SK[0],q,TOP),(DU,q,TOP),'675',t=.6)
    d((AL1,130,TOP),(SK[1],130,TOP),'240',lab=(505,1150)); d((SK[0],130,TOP),(AL0,130,TOP),'210',lab=(950,1150))
    d((1420,SK[2],TOP),(1420,SK[3],TOP),'400',lab=(845,1120)); d((1500,SK[3],TOP),(1500,y,TOP),'105',lab=(720,1385))
    d((UE,y,(TOP+SB)/2),(DU,y,(TOP+SB)/2),'2745',t=.3,gap=-7)
    d((UE-40,T,TOP),(UE-40,y,TOP),'590 / 585 / 583',lab=(235,1120))
    d((2900,y,SB),(2900,y,TOP),'86',lab=(345,1385))
    d((UE+70,y,0),(UE+70,y,TOP),'860')
    d((UE,y,330),(UE-LEG,y,330),'107',lab=(70,1580))
    d((UE-LEG,y,520),(PSU,y-103,520),'2165',t=.35)
    d((2560,y-SET,PL),(2560,y,SB),'700',t=.38); d((PSU0-50,PSW,PL),(PSU0-50,y,SB),'700')
    d((PSU,PSW,250),(PSU0,PSW,250),'108',lab=(1075,1545))
    d((PSU+60,0,PL),(PSU+60,PSW,PL),'482',lab=(868,1500)); d((2150,0,PL),(2150,y-SET,PL),'575 / 573',lab=(520,1525))
    d((UE-LEG,y+45,0),(DU-SET,y+45,0),'2668',t=.32)
    d((1900,y-SET,0),(1900,y-SET,PL),'75',lab=(700,1700)); d((UE-LEG-12,y-SET,0),(UE-LEG-12,y,0),'33',lab=(215,1705))
    return v
def dimA2():
    v=viewA(); d=D3(v); x=UE-40
    d((x,0,TOP),(x,0,H),'2370',t=.72); d((2560,T,TOP),(2560,T,TILE),'893',t=.42)
    d((UE,0,2010),(WU1,0,2010),'1125',t=.6); d((WU1,0,2010),(WU0,0,2010),'1160')
    d((UE,T,1330),(WU1-TR,T,1330),'1137',t=.55); d((WU1-TR,T,1330),(WU0+TR,T,1330),'1135',t=.3); d((WU0+TR,T,1330),(T,T,1330),'(1068)',t=.7,calc=True)
    d((WU0-60,T,WH0),(WU0-60,T,WH1),'1430',t=.8); d(((WU0+WU1)/2,0,WH1),((WU0+WU1)/2,0,H),'(840)',calc=True)
    a,b,c,e=SL; d((UE,T,e+45),(b,T,e+45),'163',fs=17); d((a+30,T,TOP),(a+30,T,c),'595',t=.45); d((a,T,e),(b,T,e),'170 × 88',lab=(415,962))
    a,b,c,e=SR; d((WU0+TR,T,e+45),(b,T,e+45),'225',fs=17); d((a+60,T,TOP),(a+60,T,c),'597',t=.45); d((a,T,e),(b,T,e),'172 × 86',lab=(1090,935))
    d((WU1,0,1720),(WU1-TR,0,1720),'13',lab=(535,850))
    d((1350,T,TOP),(1350,T,WH0),'100',lab=(1010,1335))
    return v
def dimB():
    v=viewB(); d=D3(v); u=DU
    d((0,0,2700),(0,WR,2700),'4362'); d((0,SOK[1],2130),(0,WR,2130),'3291')
    d((0,0,1960),(0,KW0,1960),'1740',t=.25); d((T,T,1560),(T,KW0,1560),'1710',t=.3)
    d((0,SOK[0]+43,TOP),(0,SOK[0]+43,SOK[2]),'940',t=.42); d((0,SOK[0],SOK[3]),(0,SOK[1],SOK[3]),'87 × 88',lab=(480,860))
    d((0,KW0,1400),(0,KW1,1400),'1450',t=.3); d((0,2850,KH0),(0,2850,KH1),'512'); d((T,1830,TOP),(T,1830,KH0),'412',side=-1)
    d((0,KW1,1900),(0,WR,1900),'(1172)',lab=(1170,905),calc=True)
    d((T,T,1020),(T,WE,1020),'3207',t=.88)
    d((u,DW,(TOP+SB)/2),(u,WE,(TOP+SB)/2),'2623',t=.42,gap=-7)
    d((T,2100,TOP),(u,2100,TOP),'591',lab=(745,1140))
    d((330,HW1,TOP+4),(330,WE,TOP),'1698',t=.72)
    d((HU0,HW0,TOP+8),(HU0,HW1,TOP+8),'440 × 760',lab=(330,1148)); d((HU1,960,TOP),(u,960,TOP),'87',lab=(285,1330))
    d((u,2300,SB),(u,2300,TOP),'86 / 84 / 85',lab=(800,1335))
    d((PKU,PKW0,560),(PKU,PKW,560),'110',lab=(470,1365)); d((0,PKW+70,PL),(PKU,PKW+70,PL),'483',lab=(630,1475))
    d((PKU,PKW,350),(u,WE-LEGK,350),'1403'); d((u,WE-LEGK,250),(u,WE,250),'108',lab=(960,1600))
    d((u-SET,1100,PL),(u,1100,SB),'705 / 707'); d((0,1350,PL),(u-SET,1350,PL),'586 / 593',lab=(395,1520))
    d((PKU,PKW0+55,PL),(u-SET,PKW0+55,PL),'101',lab=(560,1625)); d((u-SET,2300,0),(u-SET,2300,PL),'75',lab=(790,1625))
    d((FU+720,WE,560),(FU+720,WR,560),'1135')
    d((850,WR,0),(850,WR,HB),'2380',t=.5,side=-1)
    v.o.append(dsvg(v.scr(v.cam((900,WR-50,HB))),v.scr(v.cam((900,WR-50,HB+80))),'50 × 80',lab=(1330,560)))
    # plug peti sejuk (tersembunyi di belakang peti): 1090 dari lantai, 160 dari dinding tepi
    a,b=WR-160-87,WR-160; v.U(0,a,b,1090,1178,fill='none',cls='hd'); d((0,b,1134),(0,WR,1134),'160',lab=(1310,1120)); d((0,a+43,0),(0,a+43,1090),'1090',t=.55)
    return v
def dimPlan():
    v=plan(); d=D2(v)
    d((UE,850),(DU,850),'2745',ext=[((UE,DW),(UE,880)),]); d((UE,740),(SK[1],740),'1360',ext=[((SK[1],SK[3]),(SK[1],770))]); d((SK[1],740),(SK[0],740),'710',ext=[((SK[0],SK[3]),(SK[0],770))]); d((SK[0],740),(DU,740),'675')
    d((UE,-320),(T,-320),'3340',ext=[((UE,-150),(UE,-350)),((T,-150),(T,-350))]); d((UE,-215),(WU1,-215),'1125'); d((WU1,-215),(WU0,-215),'1160',ext=[((WU1,-150),(WU1,-245)),((WU0,-150),(WU0,-245))]); d((WU1-TR,-55),(WU0+TR,-55),'1135',t=.3,gap=4); d((UE,60),(WU1-TR,60),'1137',t=.3,side=-1); d((WU0+TR,60),(T,60),'(1068)',calc=True,side=-1)
    d((AL1,200),(SK[1],200),'240'); d((SK[0],200),(AL0,200),'210')
    d((1480,SK[2]),(1480,SK[3]),'400'); d((1800,SK[3]),(1800,DW),'105',lab=(1800,985)) 
    d((3180,T),(3180,DW),'590'); d((2900,T),(2900,DW),'585'); d((2600,T),(2600,DW),'583')
    d((850,DW),(850,WE),'2623',ext=[((DU,WE),(880,WE))]); d((740,HW1),(740,WE),'1698',ext=[((HU1,HW1),(770,HW1))]); d((740,HW0),(740,HW1),'760',ext=[((HU1,HW0),(770,HW0))]); d((740,DW),(740,HW0),'(165)',calc=True)
    d((HU1,HW1+90),(HU0,HW1+90),'440',ext=[((HU0,HW1),(HU0,HW1+110)),((HU1,HW1),(HU1,HW1+110))]); d((DU,HW1+90),(HU1,HW1+90),'87',fs=17)
    d((T,2250),(DU,2250),'591')
    x=-215; d((x,T),(x,WE),'3207',t=.35,ext=[((-150,T),(x-30,T)),((0,WE),(x-30,WE))]); d((x,WE),(x,WR),'1135',ext=[((-150,WR),(x-30,WR))])
    d((-60,0),(-60,KW0),'1740',gap=5) ; d((60,KW0),(60,KW1),'1450',side=-1); 
    d((-320,0),(-320,WR),'4362',ext=[((-150,0),(-350,0)),((-215,WR),(-350,WR))]); 
    d((FU,3560),(FU+PETI[1],3560),'640'); d((400,FW),(400,FW+PETI[0]),'920',t=.65)
    a=WR-160-87; v.R(0,12,a,a+87,fill='#666',cls='n'); d((-60,a+87),(-60,WR),'160',fs=17,gap=4)
    d((2300,WR-50),(2300,WR),'50',lab=(2300,4180))
    return v
def dimPlanB():
    v=plan(True); d=D2(v); b=DW-SET; a=DU-SET
    d((UE,850),(DU,850),'2745',ext=[((UE,DW),(UE,880))]); d((UE-LEG,740),(a,740),'2668',ext=[((UE-LEG,DW),(UE-LEG,770))])
    d((UE,300),(UE-LEG,300),'107',lab=(3780,300)); d((UE-LEG,430),(PSU,430),'2165'); d((PSU,300),(PSU0,300),'108',lab=(840,300))
    d((PSU0,545),(DU,545),'(365)',calc=True)
    d((2700,0),(2700,b),'575',t=.35); d((2350,0),(2350,b),'573',t=.35); d((PSU+60,0),(PSU+60,PSW),'482',t=.62)
    d((3000,b),(3000,DW),'33',lab=(3000,980))
    d((850,DW),(850,WE),'2623',ext=[((DU,WE),(880,WE))]); d((300,WE-LEGK),(300,WE),'108',lab=(1000,WE-54)); d((400,PKW),(400,WE-LEGK),'1403'); d((300,PKW0),(300,PKW),'110',lab=(1000,(PKW+PKW0)/2))
    d((700,DW),(700,PKW0),'(1002)',calc=True)
    d((PKU,PKW0+20),(a,PKW0+20),'101',lab=(1000,PKW0-110)); d((0,1000),(a,1000),'586'); d((0,1350),(a,1350),'593'); d((0,PKW+80),(PKU,PKW+80),'483',side=-1)
    d((-215,WE),(-215,WR),'1135',ext=[((0,WE),(-245,WE)),((-150,WR),(-245,WR))])
    return v

class Elev:
    """Elevation mendatar mengikut skala yang sama untuk kedua-dua dinding."""
    K=1500/4700; HT=3330
    def __init__(s,f,oy): s.o=[]; s.f=f; s.oy=oy
    def q(s,ps): return ' '.join('%.1f,%.1f'%(s.f(a)*s.K,s.oy+(s.HT-h)*s.K) for a,h in ps)
    def R(s,a,b,h0,h1,fill='#fff',cls='m'): s.o.append(f'<polygon points="{s.q([(a,h0),(b,h0),(b,h1),(a,h1)])}" fill="{fill}" class="{cls}"/>')
    def line(s,*p,cls='j'): s.o.append(f'<polyline points="{s.q(p)}" fill="none" class="{cls}"/>')
def jubin(e,a0,a1,h0,h1):
    e.R(a0,a1,h0,h1,cls='n')
    for k in range(8):
        if a0<T+600*k<a1: e.line((T+600*k,h0),(T+600*k,h1),cls='g')
    for h in (TILE-300,TILE-600):
        if h0<h<h1: e.line((a0,h),(a1,h),cls='g')
def elevA():
    e=Elev(lambda u:4300-u,20); d=D2(e)
    e.line((4250,H),(0,H),(0,0),(4250,0),cls='m'); jubin(e,WU1-TR,UE,TOP,TILE); jubin(e,T,WU0+TR,TOP,TILE); jubin(e,WU0,WU1,TOP,WH0)
    e.R(WU0,WU1,WH0,WH1,fill='#eee'); m=(WU0+WU1)/2; e.line((m,WH0),(m,WH1),cls='n'); e.line((WU0,WH1-330),(WU1,WH1-330),cls='n')
    for a,b in ((WU1-TR,WU1),(WU0,WU0+TR)): e.R(a,b,WH0,TILE,fill='#fff',cls='n')
    for q in (SL,SR): e.R(*q,fill='#ccc',cls='n')
    e.R(DU0,DU1,0,DH,fill='#eee')
    e.R(PSU,UE-LEG,PL,SB,fill=G,cls='n'); e.R(DU,PSU0,PL,SB,fill=G,cls='n'); e.R(SK[0],SK[1],605,SB,fill='#d5d5d5',cls='n')
    e.R(DU-SET,UE-LEG,0,PL); e.R(PSU0,PSU,PL,SB); e.R(UE-LEG,UE,0,SB); e.R(DU,UE,SB,TOP); e.R(T,DU,0,TOP,fill='#bdbdbd')
    d((UE,1000),(T,1000),'3340',t=.13); d((UE,-90),(DU,-90),'2745',ext=[((UE,0),(UE,-120)),((DU,0),(DU,-120))])
    d((UE+160,0),(UE+160,TOP),'860'); d((UE-LEG,480),(PSU,480),'2165',t=.3); d((2700,PL),(2700,SB),'700',t=.35); d((800,PL),(800,SB),'700')
    d((UE,300),(UE-LEG,300),'107',lab=(3680,-60)); d((PSU,300),(PSU0,300),'108',lab=(1240,220)); d((UE-LEG,140),(DU-SET,140),'2668',t=.42)
    d((2300,SB),(2300,TOP),'86',lab=(2400,680)); d((1900,0),(1900,PL),'75',lab=(1700,220))
    d((3290,TOP),(3290,H),'2370',t=.7); d((2500,TOP),(2500,TILE),'893',t=.66)
    d((UE,1900),(WU1,1900),'1125',t=.6); d((WU1,1900),(WU0,1900),'1160',t=.3); d((UE,1250),(WU1-TR,1250),'1137',t=.45); d((WU1-TR,1250),(WU0+TR,1250),'1135',t=.3); d((WU0+TR,1250),(T,1250),'(1068)',calc=True,t=.7)
    d((950,WH0),(950,WH1),'1430',t=.75); d(((WU0+WU1)/2,WH1),((WU0+WU1)/2,H),'(840)',calc=True); d((1500,TOP),(1500,WH0),'100',lab=(1500,690))
    a,b,c,f=SL; d((UE,f+40),(b,f+40),'163',fs=17); d((a+30,TOP),(a+30,c),'595',t=.8); d((a,f),(b,f),'170 × 88',lab=(2790,1830))
    a,b,c,f=SR; d((WU0+TR,f+40),(b,f+40),'225',fs=17); d((a+30,TOP),(a+30,c),'597',t=.8); d((a,f),(b,f),'172 × 86',lab=(480,1840))
    d((UE,920),(SK[1],920),'1360',t=.75); d((SK[1],920),(SK[0],920),'710',t=.3); d((SK[0],920),(DU,920),'675')
    return e
def elevB():
    e=Elev(lambda w:w+170,20); d=D2(e)
    e.R(0,WR,0,H); jubin(e,T,KW0,TOP,TILE); jubin(e,KW0,WE,TOP,KH0)
    e.R(KW0,KW1,KH0,KH1,fill='#eee'); m=(KW0+KW1)/2; e.line((m,KH0),(m,KH1),cls='n'); e.R(*SOK,fill='#ccc',cls='n'); e.R(WR-50,WR,HB,HB+80,fill='#ccc')
    e.R(DW,PKW0,PL,SB,fill=G,cls='n'); e.R(PKW,WE-LEGK,PL,SB,fill=G,cls='n'); e.R(DW-SET,WE-LEGK,0,PL); e.R(PKW0,PKW,PL,SB); e.R(WE-LEGK,WE,0,SB); e.R(DW,WE,SB,TOP); e.R(T,DW,0,TOP,fill='#bdbdbd')
    e.R(HW0,HW1,TOP,TOP+8,fill='#666',cls='n'); L,P,Q=PETI; e.R(FW,FW+L,0,Q,fill='none',cls='h'); a=WR-160-87; e.R(a,a+87,1090,1178,fill='none',cls='hd')
    d((0,2440),(WR,2440),'4362'); d((SOK[1],2120),(WR,2120),'3291',ext=[((SOK[1],SOK[3]),(SOK[1],2150))]); d((0,1990),(KW0,1990),'1740',t=.3,ext=[((KW0,KH1),(KW0,2020))]); d((T,1640),(KW0,1640),'1710',t=.3)
    d((KW0,1420),(KW1,1420),'1450',t=.3); d((2900,KH0),(2900,KH1),'512'); d((1860,TOP),(1860,KH0),'412',side=-1); d((KW1,1900),(WR,1900),'(1172)',calc=True)
    d((SOK[0]+43,TOP),(SOK[0]+43,SOK[2]),'940',t=.45); d((SOK[0],SOK[3]),(SOK[1],SOK[3]),'87 × 88',lab=(700,2110))
    d((T,1080),(WE,1080),'3207',t=.75); d((DW,-90),(WE,-90),'2623',ext=[((DW,0),(DW,-120)),((WE,0),(WE,-120))]); d((WE,-90),(WR,-90),'1135',ext=[((WR,0),(WR,-120))])
    d((HW0,950),(HW1,950),'760',ext=[((HW0,TOP),(HW0,975)),((HW1,TOP),(HW1,975))]); d((HW1,950),(WE,950),'1698',t=.7)
    d((PKW,450),(WE-LEGK,450),'1403'); d((PKW0,560),(PKW,560),'110',lab=(1430,300)); d((WE-LEGK,300),(WE,300),'108',lab=(2950,220))
    d((950,PL),(950,SB),'705 / 707'); d((2050,0),(2050,PL),'75',lab=(2200,220)); d((2500,SB),(2500,TOP),'86 / 84 / 85',lab=(2500,650))
    d((4060,TOP),(4060,H),'2370',t=.9) if 0 else d((2500,TOP),(2500,H),'2370',t=.85); d((WR+70,0),(WR+70,HB),'2380',t=.4); d((WR-50,HB+80),(WR,HB+80),'50 × 80',lab=(3980,2330))
    d((a+87,1134),(WR,1134),'160'); d((a+43,0),(a+43,1090),'1090'); d((FW,700),(FW+L,700),'920',t=.35); d((FW+120,0),(FW+120,Q),'1800',t=.6)
    return e
def sisi():
    """Sisi hujung meja sinki (dekat pintu)."""
    K=.42; X=lambda w:80+w*K; Y=lambda h:40+(TOP+60-h)*K; o=[]
    R=lambda a,b,c,d,f:o.append(f'<rect x="{X(a):.1f}" y="{Y(d):.1f}" width="{(b-a)*K:.1f}" height="{(d-c)*K:.1f}" fill="{f}" class="m"/>')
    R(-60,0,0,TOP+60,'#bdbdbd'); R(0,T,TOP,TOP+60,'#fff'); R(0,620,0,TOP,'#fff')
    o.append(dsvg((X(0),Y(560)),(X(620),Y(560)),'620')); o.append(dsvg((X(430),Y(0)),(X(430),Y(TOP)),'862')); o.append(dsvg((X(0),Y(TOP+30)),(X(T),Y(TOP+30)),'25',lab=(X(170),Y(TOP+45))))
    return f'<svg viewBox="0 0 400 450" width="66mm" height="74mm" style="border:0">{"".join(o)}</svg>'

CSS+='''.x{stroke:none}.c1{stroke:#d4002a;stroke-width:1.5;fill:none}.c2{stroke:#0b5cad;stroke-width:1.5;fill:none}.ld{stroke-width:.9}.ex{stroke:#d4002a;stroke-width:.7;fill:none}.hd{stroke:#d4002a;stroke-width:1.6;stroke-dasharray:6 4}
.c1t,.c2t{font-family:Arial,"Liberation Sans",sans-serif;font-weight:bold;paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}.c1t{fill:#d4002a}.c2t{fill:#0b5cad}
.pg{flex-direction:column}.pg,.pg *{box-sizing:border-box}.tt{width:196mm;font:bold 11pt Arial,"Liberation Sans",sans-serif;padding-bottom:2mm;display:flex;justify-content:space-between}.tt span{font-weight:normal;font-size:8.5pt}
.nt{justify-content:flex-start;padding:12mm 9mm;font:9.5pt/1.45 Arial,"Liberation Sans",sans-serif}.nt h2{font-size:12pt;margin:0 0 2mm;width:100%}.nt table{border-collapse:collapse;width:100%;margin-bottom:6mm}.nt td,.nt th{border:.25mm solid #888;padding:1.3mm 2mm;text-align:left;vertical-align:top}.nt th{background:#eee}.row{display:flex;gap:8mm;width:100%}.bad{color:#d4002a;font-weight:bold}.ok{color:#167a35;font-weight:bold}'''
def page(o,x,y,w,h,title,mm=196):
    return f'<div class="pg"><div class="tt">{title}<span>Unit: mm &nbsp; Merah = ukuran site &nbsp; <b style="color:#0b5cad">(Biru) = dikira</b></span></div><svg viewBox="{x} {y} {w} {h}" width="{mm}mm" height="{mm*h/w:.1f}mm">{"".join(o)}</svg></div>'
def nota():
    tb=lambda head,rows:'<table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
    ok,bad='<span class="ok">Padan</span>','<span class="bad">Semak</span>'
    return '<div class="pg nt"><div class="row"><div style="flex:1"><h2>Barang (L × D × T)</h2>'+tb(('Barang','L','D','T'),(('Peti sejuk',920,640,1800),('Oven',560,320,280),('Rice cooker',260,380,240),('Dispenser',310,470,490)))+'</div><div><h2>Sisi hujung meja sinki</h2>'+sisi()+'</div></div><h2>Semakan silang ukuran</h2>'+tb(('Semakan','Kiraan','Hasil'),(
      ('Meja sinki: pecahan sinki','1360 + 710 + 675 = 2745',ok),
      ('Meja sinki: belakang tolak depan','3340 − 2745 = 595 (dalam meja dapur gas 591)',ok+', beza 4'),
      ('Meja dapur gas: belakang tolak depan','3207 − 2623 = 584 (dalam meja sinki 583–590)',ok),
      ('Tinggi meja sinki','75 + 700 + 86 = 861 (diukur 860 / 862)',ok),
      ('Tingkap sinki: lebar plaster tolak jubin','1160 − 13 − 13 = 1134 (diukur 1135)',ok),
      ('Tepi jubin ke tingkap sinki','1125 + 13 = 1138 (diukur 1137)',ok),
      ('Atas tingkap sinki ke siling','2370 − 100 − 1430 = 840','Dikira'),
      ('Dinding dapur gas, aras meja','25 jubin + 3207 + 1135 = 4367 (diukur 4362)',ok+', beza 5'),
      ('Dinding dapur gas, aras tingkap','4362 − 1740 − 1450 = 1172 (diukur 1114, tak dipakai)','<b style="color:#0b5cad">Pakai 1172</b>, sahkan di site'),
      ('Tapak ke tiang tengah, bawah dapur gas','586 − 483 = 103 (diukur 101)',ok),
      ('Tinggi meja dapur gas','75 + 705/707 + 84–86 = 864–868 (meja sinki 860)',ok+', beza 4–8'),
      ('Jubin 25 mm','Hanya di atas meja. Bawah meja terus ke plaster',ok+', disahkan'),
      ('Plug power peti sejuk','1090 dari lantai, 160 dari dinding tepi (belakang peti)',ok+', disahkan'),
    ))+'<h2>Belum ada ukuran (dilukis ikut anggaran foto)</h2><div style="width:100%">Dalam lekuk tingkap sinki; saiz plug peti sejuk; pintu; soket kecil di bucu dinding sinki; tinggi atas jubin di dinding dapur gas; dalam lekuk tingkap dapur gas; kedudukan paip buang.</div></div>'
if __name__=='__main__':
    html=f'<meta charset=utf-8><style>{CSS}</style>'+page(dimA().o,-60,330,1560,1420,'1. Perspektif: dinding sinki')+page(dimA2().o,-60,330,1560,1130,'2. Perspektif: dinding sinki, atas meja')+page(dimB().o,-60,330,1560,1420,'3. Perspektif: dinding dapur gas')+page(dimPlan().o,0,0,1500,1480,'4. Plan: atas meja')+page(dimPlanB().o,0,0,1500,1480,'5. Plan: bawah meja')+page(elevA().o,0,0,1500,1135,'6. Elevation: dinding sinki')+page(elevB().o,0,0,1500,1135,'7. Elevation: dinding dapur gas')+nota()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None); g=b.new_page(viewport=dict(width=794,height=1123)); g.set_content(html)
        g.pdf(path=f'{OUT}/dapur-2-dengan-ukuran.pdf',prefer_css_page_size=True,print_background=True); b.close()
