import json, math, numpy as np
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as X, white
from reportlab.lib.utils import simpleSplit
import os; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'dapur-L-peta-ukur.pdf')
g=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'dapur-L.json')))['g']; H,T,TB,Cz,D,LA,LB,WB,d0,d1,dh,ft,w0,w1,ws,bh,f0,f1,fd,fh,sx,sz=[round(v) for v in g.values()]
ZC=H+120; CO=120; TH=90; PL=40; PF=D+15; MZ=310; LG=120; sx=1890; tap1,tap2=1820,2080; tr1,tr2=1560,1970
E2,E3=2085,1840
S0,S1,SY0,SY1=1320,2260,110,520; HB0,HB1,HX0,HX1=680,1380,130,520; sw=2160; swz=1457
W,Hh=842,595; c=canvas.Canvas(OUT,pagesize=(W,Hh)); c.setTitle('Peta ukur: dapur L')
INK,SOFT,RED,BLUE,YEL=X('#131a2b'),X('#5a6478'),X('#d9260f'),X('#1b46c2'),X('#ffd52e')
F0,F1,F2,F3=X('#ffffff'),X('#f1f3f7'),X('#dfe3eb'),X('#b9c0ce'); PINK=X('#ffc9c0'); DK=X('#6d7689'); GL=X('#e2edfb')
items=[]; pageitems=[]; title=''; pno=0
def txt(s,x,y,z=8,b=0,col=INK,al='l'):
    c.setFillColor(col); c.setFont('Helvetica-Bold' if b else 'Helvetica',z); {'l':c.drawString,'c':c.drawCentredString,'r':c.drawRightString}[al](x,y,s)
def page(t,sub):
    global pageitems,title,pno; pno+=1; title=t; pageitems=[]
    c.setFillColor(BLUE); c.rect(0,Hh-32,W,32,stroke=0,fill=1); txt(t,20,Hh-21,14,1,white); txt(sub,W-20,Hh-20,8.5,0,white,'r')
def line(a,b,w=.8,col=INK,dash=None):
    c.setStrokeColor(col); c.setLineWidth(w); c.setLineCap(1); c.setDash(*(dash or [[],0])); c.line(*a,*b); c.setDash([],0)
def poly(ps,fill=None,w=.8,col=INK,close=1,dash=None):
    p=c.beginPath(); p.moveTo(*ps[0]); [p.lineTo(*q) for q in ps[1:]]
    if close: p.close()
    c.setStrokeColor(col); c.setLineWidth(w); c.setLineJoin(1); c.setDash(*(dash or [[],0]))
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p,stroke=1 if w else 0,fill=fill is not None); c.setDash([],0)
def bubble(n,x,y,crit=1,r=7.5,ref=0):
    c.setStrokeColor(SOFT if ref else INK); c.setLineWidth(.8); c.setFillColor(white if ref or not crit else YEL); c.circle(x,y,r,fill=1); txt(str(n),x,y-2.9,8.2 if len(str(n))<3 else 6.5,1,SOFT if ref else INK,'c')
def field(n,k,x,y,w=40,h=15,cap=''):
    c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(.8); c.rect(x,y,w,h,fill=1)
    c.acroForm.textfield(name=f'u{n}_{k+1}',x=x+1,y=y+1,width=w-2,height=h-2,borderWidth=0,fillColor=white,textColor=INK,fontSize=9,fontName='Helvetica',forceBorder=False,maxlen=12)
    if cap: txt(cap,x+w/2,y+h+1.6,5.6,0,SOFT,'c')
later=[]
def item(name,parts=None,crit=1,code=None):
    it=dict(n=code or sum(isinstance(i['n'],int) for i in items)+1,name=name,parts=parts or [''],crit=crit,page=pno); items.append(it); pageitems.append(it); return it
def dim(a,b,name=None,parts=None,crit=1,t=.5,s=(0,0),ref=None,ext=None):
    """garis ukuran a-b (koordinat halaman). s = anjakan kotak, ext = titik asal garis unjuran"""
    if ext:
        for p,q in zip(ext,(a,b)): line(p,q,.35,RED)
    L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/L*3.5,(b[0]-a[0])/L*3.5
    for w,col in((3,white),(1.1,RED)):
        line(a,b,w,col); [line((p[0]-nx,p[1]-ny),(p[0]+nx,p[1]+ny),w,col) for p in(a,b)]
    m=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t); q=(m[0]+s[0],m[1]+s[1])
    it=ref or item(name,parts,crit); later.append((it,q,m if s!=(0,0) else None,bool(ref)))
def flush():
    for it,q,m,ref in later:
        if m: line(m,q,.7,RED,([2,2],0))
    for it,q,m,ref in later:
        if ref: bubble(it['n'],*q,ref=1); continue
        P=it['parts']; w=38 if len(P)==1 else 34; tot=15+w*len(P); x=q[0]-tot/2+7.5
        for k,cap in enumerate(P): field(it['n'],k,x+6.5+k*w,q[1]-7.5,w,15,cap)
        bubble(it['n'],x,q[1],it['crit'])
    later.clear()
def legend(x=628,y=Hh-52,refs=()):
    w=W-20-x; txt('Ukuran di muka ini (mm)',x,y,10,1); y-=15
    for it in pageitems:
        ls=simpleSplit(it['name']+(' ('+', '.join(it['parts'])+')' if len(it['parts'])>1 else ''),'Helvetica',7.8,w-20); bubble(it['n'],x+7,y+1,it['crit'],6.5)
        for l in ls: txt(l,x+20,y-1.5,7.8); y-=9.4
        y-=6.2
    if refs:
        y-=2; txt('Diukur di muka lain',x,y,8,1,SOFT); y-=11
        for r in refs:
            for l in simpleSplit(f"{r['n']}. {r['name']} (m/s {r['page']})",'Helvetica',7.2,w): txt(l,x,y,7.2,0,SOFT); y-=9
    assert y>18,(title,y); return y
def done():
    flush(); txt(f'm/s {pno} / 10',W-20,10,7.5,0,SOFT,'r'); txt('Bentuk dan kedudukan dianggar daripada gambar, bukan ikut skala. Kuning = kritikal. Bulatan putih kelabu = nombor yang sama di muka lain.',20,10,7.5,0,SOFT); c.showPage()

# ---------- 1. Perspektif dua titik lenyap (kamera aras, garis tegak kekal tegak) ----------
page('Keseluruhan, perspektif 2 titik','Dapur L sedia ada')
E=np.array([4350,4950,1750.]); A=np.array([1230,1230,0.])-E; A[2]=0; A/=np.linalg.norm(A); Rt=np.array([-A[1],A[0],0]); FL=475; O0=(345,285)
def P(x,y,z):
    d=np.array([x,y,z],float)-E; w=max(d@A,60); u=d@Rt; return (O0[0]+FL*u/w,O0[1]+FL*d[2]/w)
if P(3000,0,0)[0]<P(0,3000,0)[0]: Rt=-Rt
q=lambda ps,f=None,w=.8,col=INK,**k: poly([P(*p) for p in ps],f,w,col,**k)
def bx(x0,x1,y0,y1,z0,z1,top=F1,fr=F0,sd=F2,w=.8):
    q([(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],fr,w); q([(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],sd,w)
    if z1<E[2]: q([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],top,w)
YE=3560
c.saveState(); cp=c.beginPath(); cp.rect(14,20,604,538); c.clipPath(cp,stroke=0)
q([(0,0,0),(WB,0,0),(WB,2300,0),(0,YE+300,0)],F1,0); q([(0,0,0),(0,YE,0),(0,YE,ZC),(0,0,ZC)],F0); q([(0,0,0),(WB,0,0),(WB,0,ZC),(0,0,ZC)],F0); 
q([(WB,0,0),(WB,1100,0)],None,.8,close=0); q([(WB,0,ZC),(WB,700,ZC)],None,.8,close=0)
# cornice
for o,z in((0,H),(CO*.5,H+40),(CO,ZC)): q([(o,YE,z),(o,o,z),(WB,o,z)],None,.6,close=0)
# jubin
q([(0,0,0),(0,d0,0),(0,d0,TB),(0,0,TB)],F1,.4,DK); q([(0,0,0),(WB,0,0),(WB,0,TB),(0,0,TB)],F1,.4,DK)
q([(0,0,TB),(0,d0,TB),(0,d0,T),(0,0,T)],F3,.6); q([(0,0,TB),(WB,0,TB),(WB,0,T),(0,0,T)],F3,.6)
for i in range(1,4): q([(0,d0*i/4,TB),(0,d0*i/4,T)],None,.4,close=0); q([(WB*i/4,0,TB),(WB*i/4,0,T)],None,.4,close=0)
# pintu
q([(0,d0,0),(0,d1,0),(0,d1,ft),(0,d0,ft)],F2); q([(0,d0+55,0),(0,d1-55,0),(0,d1-55,dh),(0,d0+55,dh)],GL,.7); q([(0,d0+55,dh+55),(0,d1-55,dh+55),(0,d1-55,ft-55),(0,d0+55,ft-55)],GL,.7); q([(0,(d0+d1)/2,dh+55),(0,(d0+d1)/2,ft-55)],None,.7,close=0)
q([(0,d1-55,0),(850,d1+40,0),(850,d1+40,dh),(0,d1-55,dh)],F1,.8)
# tingkap + bidai
q([(w0,0,ws),(w1,0,ws),(w1,0,bh),(w0,0,bh)],F2); q([(w0+50,0,ws+50),(w1-50,0,ws+50),(w1-50,0,bh-50),(w0+50,0,bh-50)],GL,.7); wm=(w0+w1)/2; q([(wm,0,ws+50),(wm,0,bh)],None,1.4,close=0)
for i in range(1,5): q([(w0+50,0,ws+50+i*95),(w1-50,0,ws+50+i*95)],None,.4,DK,close=0)
q([(w0+20,40,1560),(w1-20,40,1560),(w1-20,40,bh),(w0+20,40,bh)],F1,.7)
for i in range(1,8): q([(w0+20,40,1560+i*105),(w1-20,40,1560+i*105)],None,.4,DK,close=0)
bx(w0,w1,0,80,bh-20,bh+70)
# soket, foil
for a,b,z in((sx-140,sx+140,sz),(sw-45,sw+45,swz)): q([(0,a,z-45),(0,b,z-45),(0,b,z+45),(0,a,z+45)],F0,.7)
# bawah kaunter
q([(0,0,PL),(LB-LG,0,PL),(LB-LG,PF,PL),(PF,PF,PL),(PF,LA-LG,PL),(0,LA-LG,PL)],F2,.6); q([(MZ,LA-LG,PL),(MZ,MZ,PL),(LB-LG,MZ,PL)],None,.5,DK,close=0); q([(PF,LA-LG,0),(PF,PF,0),(PF,PF,PL),(PF,LA-LG,PL)],F3,.6); q([(PF,PF,0),(LB-LG,PF,0),(LB-LG,PF,PL),(PF,PF,PL)],F3,.6)
q([(0,0,PL),(0,0,Cz)],None,.5,close=0)
def cyl(x,y,r,z0,z1,f=F1):
    a,b=P(x,y,z0),P(x,y,z1); rr=abs(P(x+r*Rt[0],y+r*Rt[1],z0)[0]-a[0]); k=.32
    c.setFillColor(f); c.setStrokeColor(INK); c.setLineWidth(.7); c.ellipse(a[0]-rr,a[1]-rr*k,a[0]+rr,a[1]+rr*k,fill=1); c.rect(a[0]-rr,a[1],2*rr,b[1]-a[1],fill=1,stroke=0); line((a[0]-rr,a[1]),(a[0]-rr,b[1]),.7); line((a[0]+rr,a[1]),(a[0]+rr,b[1]),.7); c.setFillColor(f); c.ellipse(b[0]-rr,b[1]-rr*k,b[0]+rr,b[1]+rr*k,fill=1)
cyl(300,950,150,PL,PL+470); cyl(300,950,75,PL+480,PL+590)
for t in(tr1,tr2): cyl(t,300,38,390,660,F0)
q([(tr1,300,560),(tr2,300,560)],None,3,close=0)
bx(1329,1720,130,480,660,790,sd=F2); bx(1750,2148,130,480,660,790)
# kaki, papan kaunter L
bx(LB-LG,LB,0,D,0,Cz-TH,sd=F2,fr=F3); bx(0,D,LA-LG,LA,0,Cz-TH,sd=F2,fr=F3)
q([(D,LA,Cz-TH),(D,D,Cz-TH),(D,D,Cz),(D,LA,Cz)],F2); q([(0,LA,Cz-TH),(D,LA,Cz-TH),(D,LA,Cz),(0,LA,Cz)],F3); q([(D,D,Cz-TH),(LB,D,Cz-TH),(LB,D,Cz),(D,D,Cz)],F3); q([(LB,0,Cz-TH),(LB,D,Cz-TH),(LB,D,Cz),(LB,0,Cz)],F2)
q([(0,0,Cz),(LB,0,Cz),(LB,D,Cz),(D,D,Cz),(D,LA,Cz),(0,LA,Cz)],F0,1)
q([(S0,SY0+40,Cz),(S1,SY0+40,Cz),(S1,SY1,Cz),(S0,SY1,Cz)],F1); 
for a,b in((S0+35,1760),(1800,S1-35)): q([(a,SY0+80,Cz),(b,SY0+80,Cz),(b,SY1-35,Cz),(a,SY1-35,Cz)],DK,.6)
for t,h in((tap1,190),(tap2,400)): q([(t,90,Cz),(t,90,Cz+h)],None,2.2,close=0); q([(t,90,Cz+h),(t,150,Cz+h+20),(t,230,Cz+h),(t,235,Cz+h-70)],None,2,close=0)
bx(HX0,HX1,HB0,HB1,Cz+10,Cz+90,top=F2)
for y in(870,1200):
    m=P(320,y,Cz+92); c.setStrokeColor(INK); c.setLineWidth(1); c.setFillColor(F1); c.ellipse(m[0]-13,m[1]-5,m[0]+13,m[1]+5,fill=1)
bx(f0,f1,60,fd,30,fh,fr=F2,sd=F3); q([(f0,fd,1100),(f1,fd,1100)],None,1.6,close=0)
c.restoreState()
for s,p in(('Dinding A',(0,1500,2900)),('Dinding B',(650,0,2900)),('Dinding C (dibuka)',(WB+60,1250,0))): m=P(*p); txt(s,m[0]-(45 if 'C' in s else 0),m[1]+(4 if 'C' in s else 0),9,1,BLUE,'c')
g_=lambda a,b,*r,**k: dim(P(*a),P(*b),*r,**k)
R={}
def keep(k): R[k]=items[-1]
g_((0,YE-90,0),(0,YE-90,ZC),'Tinggi lantai siap ke siling, hujung pintu',t=.8); keep('hsil')
g_((0,60,Cz),(0,60,ZC),'Atas kaunter ke siling, di penjuru',t=.72); keep('hkaun')
g_((D,D,Cz+15),(D,LA,Cz+15),'Panjang kaunter A, tepi depan (bucu dalam ke hujung)',t=.2,s=(22,-38)); keep('kA')
g_((D,D,Cz+15),(LB,D,Cz+15),'Panjang kaunter B, tepi depan (bucu dalam ke hujung)',t=.3,s=(-5,-50)); keep('kB')
g_((0,LA+50,Cz),(D,LA+50,Cz),'Dalam kaunter A di hujung',s=(-12,18)); keep('kD')
g_((D+30,LA+40,0),(D+30,LA+40,Cz),'Tinggi kaunter dari lantai siap',['A','Bucu','B'],s=(20,-52),t=.3); keep('kH')
g_((w0,0,bh+170),(w1,0,bh+170),'Lebar bukaan tingkap'); keep('wW')
g_((w0-110,0,ws),(w0-110,0,bh),'Tinggi bukaan tingkap',t=.6,s=(-14,0)); keep('wH')
g_((0,d0,ft+80),(0,d1,ft+80),'Lebar bukaan pintu termasuk bingkai',s=(22,24)); keep('pW')
g_((0,d1-250,0),(0,d1-250,dh),'Tinggi daun pintu',t=.55); keep('pH')
g_((f0,fd+30,fh+40),(f1,fd+30,fh+40),'Lebar peti ais',s=(4,24)); keep('fW')
g_((f1+20,fd+20,30),(f1+20,fd+20,fh),'Tinggi peti ais',t=.45,s=(-22,0)); keep('fH')
g_((f1+50,60,fh+30),(f1+50,fd,fh+30),'Dalam peti ais termasuk pemegang',s=(-2,-38)); keep('fD')
legend(); done()

# ---------- pembantu 2D ----------
def proj(ox,oy,s,fx=1): return lambda u,v:(ox+fx*u*s,oy+v*s)
def rc(M,a,b,d,e,fill=None,w=.8,col=INK,**k): poly([M(a,d),M(b,d),M(b,e),M(a,e)],fill,w,col,**k)

def tag(code,x,y):
    w=8+len(code)*5; c.setFillColor(BLUE); c.setStrokeColor(white); c.setLineWidth(.8); c.roundRect(x-w/2,y-6,w,12,3,fill=1); txt(code,x,y-2.8,7.8,1,white,'c')

# ---------- Perspektif 1 titik lenyap: mata tegak lurus dengan dinding ----------
s=.117; FD=800; DE=4500; EY=1500
def cam1(ox,oy,fx,uc):
    def m(u,v,dep=0):
        k=DE/(DE-dep); return (ox+fx*(uc+(u-uc)*k)*s, oy+(EY+(v-EY)*k)*s)
    m.uc=uc; return m
def Q(M,ps,f=None,w=.8,col=INK,**k): poly([M(*p) for p in ps],f,w,col,**k)
def B1(M,u0,u1,e0,e1,z0,z1,fr=F0,sd=F2,tp=F1,w=.8):
    if z1<EY: Q(M,[(u0,z1,e0),(u1,z1,e0),(u1,z1,e1),(u0,z1,e1)],tp,w)
    if z0>EY: Q(M,[(u0,z0,e0),(u1,z0,e0),(u1,z0,e1),(u0,z0,e1)],sd,w)
    if u1<M.uc: Q(M,[(u1,z0,e0),(u1,z1,e0),(u1,z1,e1),(u1,z0,e1)],sd,w)
    if u0>M.uc: Q(M,[(u0,z0,e0),(u0,z1,e0),(u0,z1,e1),(u0,z0,e1)],sd,w)
    Q(M,[(u0,z0,e1),(u1,z0,e1),(u1,z1,e1),(u0,z1,e1)],fr,w)
def bilik(M,w,kiri=1,kanan=1):
    """lantai, siling, cornice dan dua dinding tepi hingga satah potongan FD"""
    Q(M,[(0,0,0),(w,0,0),(w,0,FD),(0,0,FD)],F1,.8); Q(M,[(0,ZC,0),(w,ZC,0),(w,ZC,FD),(0,ZC,FD)],F0,.8)
    for d_ in(200,400,600): Q(M,[(0,0,d_),(w,0,d_)],None,.3,DK,close=0)
    Q(M,[(0,0,0),(w,0,0),(w,ZC,0),(0,ZC,0)],F0,1.2)
    for on,u in((kiri,0),(kanan,w)):
        if on: Q(M,[(u,0,0),(u,ZC,0),(u,ZC,FD),(u,0,FD)],F0,.9)
def cornice(M,w,a,b):
    """a,b = 1 jika cornice membelok di tepi itu"""
    for o,z in((0,H),(CO*.5,H+40),(CO,ZC)):
        ps=([(o,z,FD)] if a else [])+[(o if a else 0,z,o),(w-(o if b else 0),z,o)]+([(w-o,z,FD)] if b else []); Q(M,ps,None,.6,close=0)
def jubin(M,u0,u1,corak=1):
    Q(M,[(u0,0,0),(u1,0,0),(u1,TB,0),(u0,TB,0)],F1 if corak else F0,.4,DK); Q(M,[(u0,TB,0),(u1,TB,0),(u1,T,0),(u0,T,0)],F3,.6)
    if corak:
        for u in range(int(u0)+100,int(u1)-40,200):
            for z in range(960,TB-30,130): a=M(u,z); c.setFillColor(F3); c.rect(a[0]-1.2,a[1]-1.2,2.4,2.4,stroke=0,fill=1)
def tepi_jubin(M,u,dmax=FD):
    Q(M,[(u,0,0),(u,TB,0),(u,TB,dmax),(u,0,dmax)],F1,.4,DK); Q(M,[(u,TB,0),(u,T,0),(u,T,dmax),(u,TB,dmax)],F3,.6)
def potong(M,ps):
    """muka potongan kaunter pada satah FD, berlorek"""
    Q(M,ps,F3,1.2); pp=[M(*p) for p in ps]; c.saveState(); p=c.beginPath(); p.moveTo(*pp[0]); [p.lineTo(*a) for a in pp[1:]]; p.close(); c.clipPath(p,stroke=0)
    x0=min(a[0] for a in pp); x1=max(a[0] for a in pp); y0=min(a[1] for a in pp); y1=max(a[1] for a in pp); x=x0-(y1-y0)
    while x<x1: line((x,y0),(x+(y1-y0),y1),.4,INK); x+=4
    c.restoreState()
def kaunter_balik(M):
    """kaunter dinding sebelah yang datang ke arah kita, dipotong pada FD"""
    Q(M,[(0,PL,PF),(PF,PL,PF),(PF,PL,FD),(0,PL,FD)],F2,.5); Q(M,[(PF,0,PF),(PF,PL,PF),(PF,PL,FD),(PF,0,FD)],F3,.5); potong(M,[(0,0,FD),(PF,0,FD),(PF,PL,FD),(0,PL,FD)])
    Q(M,[(0,Cz,D),(D,Cz,D),(D,Cz,FD),(0,Cz,FD)],F0,.8); Q(M,[(D,Cz-TH,D),(D,Cz,D),(D,Cz,FD),(D,Cz-TH,FD)],F2,.8); potong(M,[(0,Cz-TH,FD),(D,Cz-TH,FD),(D,Cz,FD),(0,Cz,FD)])
def putus(M,w,sg):
    a,b=M(w,-40,FD),M(w,ZC+40,FD); line(M(w,0),M(w,ZC),1); 
    m=M(w,1900); poly([(m[0],m[1]-14),(m[0]-6,m[1]-5),(m[0]+6,m[1]+5),(m[0],m[1]+14)],F0,.9,close=0)
def nota(ls,y=112):
    for l in ls:
        for z in simpleSplit(l,'Helvetica',7.8,190): txt(z,628,y,7.8,0,SOFT); y-=10
        y-=2

# ---------- 2. Dinding A ----------
page('Dinding A, perspektif 1 titik','Dinding dapur gas dan pintu belakang'); WA=3700
M=cam1(516,78,-1,1800); bilik(M,WA,1,0); jubin(M,0,d0); tepi_jubin(M,0); cornice(M,WA,1,0)
rc(M,d0,d1,0,ft,F2,1); rc(M,d0+55,d1-55,0,dh,GL); rc(M,d0+55,d1-55,dh+55,ft-55,GL); line(M((d0+d1)/2,dh+55),M((d0+d1)/2,ft-55),1)
Q(M,[(d1-50,0,0),(d1-50,dh,0),(d1-10,dh,FD-20),(d1-10,0,FD-20)],F1,.9); txt('Pintu',*M(2720,1450),8.5,0,SOFT,'c'); putus(M,WA,-1)
rc(M,sx-140,sx+140,sz-43,sz+43,F0); [ (c.setFillColor(INK),c.circle(*M(sx+k,sz),1.4,fill=1)) for k in(-93,0,93) ]; rc(M,sw-43,sw+43,swz-43,swz+43,F0)
rc(M,520,1439,Cz,1376,F0,.5,SOFT); txt('Pelapik foil',*M(980,1290),6.5,0,SOFT,'c')
B1(M,0,LA-LG,0,PF,0,PL,fr=F3); Q(M,[(0,PL,MZ),(LA-LG,PL,MZ)],None,.5,DK,close=0)
line(M(1100,Cz-TH,150),M(1130,470,200),1.4,DK); B1(M,810,1090,160,440,PL,PL+470,fr=F0); B1(M,880,1020,220,380,PL+470,PL+590); txt('Tong gas',*M(950,400,440),6.5,0,SOFT,'c')
B1(M,LA-LG,LA,0,D,0,Cz-TH,fr=F3); B1(M,0,LA,0,D,Cz-TH,Cz,fr=F3,tp=F0,w=1); B1(M,HB0,HB1,HX0,HX1,Cz+8,Cz+90)
for y in(870,1200): a=M(y,Cz+94,320); c.setFillColor(F1); c.setStrokeColor(INK); c.ellipse(a[0]-12,a[1]-2.5,a[0]+12,a[1]+2.5,fill=1)
kaunter_balik(M); a=M(300,400,FD); txt('Kaunter B',a[0],a[1]+4,7,1,INK,'c'); txt('(dipotong)',a[0],a[1]-5,6.5,0,INK,'c')
dim(M(0,2950),M(d0,2950),'Dinding A: penjuru ke bingkai pintu',['Atas','Bawah'],t=.3); keep('jp')
dim(M(3500,0),M(3500,ZC),ref=R['hsil'],t=.78)
dim(M(1250,T),M(1250,H),'Atas jubin ke bawah cornice (ruang kabinet atas)',t=.45)
dim(M(1900,H),M(1900,ZC),'Cornice',['Tinggi','Unjur'],s=(0,-22))
dim(M(3390,0),M(3390,ft),'Lantai ke atas bingkai panel atas pintu',crit=0,t=.93)
dim(M(d0,ft+130),M(d1,ft+130),ref=R['pW'])
dim(M(420,Cz),M(420,T),'Atas kaunter ke atas jubin',t=.62); keep('aj'); dim(M(1650,TB),M(1650,T),'Tinggi jalur jubin hitam',crit=0)
dim(M(0,Cz+20),M(HB0,Cz+20),'Penjuru ke tepi dapur gas',t=.62,s=(0,20))
dim(M(PF,270,D),M(LA-LG,270,D),'Bawah kaunter A: penjuru dinding ke kaki',t=.86)
dim(M(LA-LG,-60,D),M(LA,-60,D),'Tebal kaki kaunter A',s=(-52,-4))
dim(M(1740,Cz-TH,D),M(1740,Cz,D),'Tebal papan kaunter',s=(4,-23)); keep('pt')
dim(M(LA,Cz,D),M(LA,0,D),ref=R['kH'],t=.35)
for k,x,y in(('E1',sw+10,1575),('E2',2090,1180),('E3',1820,1180),('G1',1250,600),('H1',1030,1900)): tag(k,*M(x,y))
line(M(1030,1900),M(1030,1400),.5,BLUE,([2,2],0))
legend(refs=[R['hsil'],R['pW'],R['kH']]); nota(['Kotak biru = poin. Isi di m/s 8.','Bahagian berlorek = kaunter B dipotong supaya dinding A nampak.','Plinth: butiran di m/s 5. Backsplash: m/s 6.']); done()

# ---------- 3. Dinding B ----------
page('Dinding B, perspektif 1 titik','Dinding sinki, tingkap dan peti ais')
M=cam1(112,78,1,1760); bilik(M,WB); jubin(M,0,2640); jubin(M,2640,WB,0); tepi_jubin(M,0); cornice(M,WB,1,1)
Q(M,[(WB,0,0),(WB,100,0),(WB,100,FD),(WB,0,FD)],F2,.6)
rc(M,w0,w1,ws,bh+60,F2,1); rc(M,w0+50,w1-50,ws+50,bh,GL); line(M(wm,ws+50),M(wm,bh),1.8)
for i in range(1,6): line(M(w0+50,ws+50+i*85),M(w1-50,ws+50+i*85),.4,DK)
rc(M,w0+20,w1-20,1620,bh-20,F1,.7); [line(M(w0+20,1620+i*110),M(w1-20,1620+i*110),.4,DK) for i in range(1,7)]; B1(M,w0-20,w1+20,0,80,bh-20,bh+70)
rc(M,2540,2626,1411,1497,F0)
B1(M,0,LB-LG,0,PF,0,PL,fr=F3); Q(M,[(0,PL,MZ),(LB-LG,PL,MZ)],None,.5,DK,close=0)
B1(M,2370,2410,20,60,PL,480,fr=F0); line(M(2000,470,60),M(2140,410,60),3.2,DK)
Q(M,[(tr1,560,300),(tr2,560,300)],None,4,DK,close=0)
for t in(tr1,tr2): B1(M,t-35,t+35,265,335,400,660)
B1(M,1329,1720,130,480,660,Cz-TH,fr=F2); B1(M,1750,2148,130,480,660,Cz-TH,fr=F2)
B1(M,LB-LG,LB,0,D,0,Cz-TH,fr=F3); B1(M,0,LB,0,D,Cz-TH,Cz,fr=F3,tp=F0,w=1); Q(M,[(S0,Cz,SY0),(S1,Cz,SY0),(S1,Cz,SY1),(S0,Cz,SY1)],DK,.8)
for t,h in((tap1,180),(tap2,390)): Q(M,[(t,Cz,90),(t,Cz+h,90)],None,2.4,close=0); Q(M,[(t,Cz+h,90),(t-60,Cz+h,200),(t-60,Cz+h-60,200)],None,2.2,close=0)
B1(M,f0,f1,60,fd,30,fh,fr=F2,sd=F3,w=1); Q(M,[(f0,1100,fd),(f1,1100,fd)],None,1.5,close=0); txt('Peti ais',*M((f0+f1)/2,800,fd),8,0,INK,'c')
kaunter_balik(M); a=M(300,400,FD); txt('Kaunter A',a[0],a[1]+4,7,1,INK,'c'); txt('(dipotong)',a[0],a[1]-5,6.5,0,INK,'c')
dim(M(0,3150),M(WB,3150),'Lebar dinding B, dinding A ke dinding C',['Atas','Tengah','Bawah'],t=.27); keep('wB')
dim(M(0,2150),M(w0,2150),'Penjuru ke tepi kiri tingkap'); dim(M(w1,2150),M(WB,2150),'Tepi kanan tingkap ke dinding C')
dim(M(w0,2690),M(w1,2690),ref=R['wW'],t=.4); dim(M(w0+170,ws),M(w0+170,bh),ref=R['wH'],t=.72)
dim(M(1950,bh+70),M(1950,H),'Atas kotak bidai ke bawah cornice',t=.8)
dim(M(w0-20,bh+25),M(w0-150,bh+25),'Kotak bidai',['Lebar','Tinggi','Unjur'],crit=0,s=(-58,30))
dim(M(w0+60,Cz),M(w0+60,ws),'Atas kaunter ke bawah tingkap',s=(-46,14))
dim(M(1190,PL,D),M(1190,660,480),'Atas plinth ke bawah mangkuk sinki',t=.35)
dim(M(PF,-60,D),M(LB-LG,-60,D),'Bawah kaunter B: penjuru dinding ke kaki',t=.4)
dim(M(LB-LG,-60,D),M(LB,-60,D),'Tebal kaki kaunter B',s=(48,-3))
dim(M(2640,1800),M(WB,1800),'Jubin bertukar corak: jarak dari dinding C',t=.5)
for k,x,y in(('W1',tap1-190,Cz+150),('W2',tap2+120,Cz+330),('W3',2250,330),('W4',tr1-130,400),('W5',tr2-130,330),('W6',2240,190),('E4',2470,1575)): tag(k,*M(x,y))
legend(refs=[R['wW'],R['wH']]); nota(['Kotak biru = poin. Isi di m/s 9.','Corak jubin bertukar di belakang peti ais. Alih peti ais untuk cari garisan sebenar.','Plinth: butiran di m/s 5. Backsplash: m/s 6.']); done()

# ---------- 4. Pelan ----------
page('Pelan dari atas','Dinding A di kiri, dinding B di atas')
s=.128; M=(lambda x,y:(118+x*s,Hh-92-y*s)); TK=130; YM=3700
poly([M(-TK,-TK),M(WB+TK,-TK),M(WB+TK,YM),M(WB,YM),M(WB,0),M(0,0),M(0,YM),M(-TK,YM)],F3,0)
poly([M(0,YM),M(0,0),M(WB,0),M(WB,YM)],None,1.6,close=0); poly([M(-TK,YM),M(-TK,-TK),M(WB+TK,-TK),M(WB+TK,YM)],None,1.6,close=0)
for x in(-TK,WB): m=M(x,YM); poly([(m[0]-6,m[1]),(m[0]+5,m[1]+4),(m[0]+11,m[1]-4),(m[0]+22,m[1])],None,.8,close=0)
rc(M,w0,w1,-TK,0,GL); line(M(w0,-65),M(w1,-65),.8); rc(M,-TK,0,d0,d1,F0); 
line(M(0,d1-50),M(900,d1-50),1.6); 
ar=[M((900)*math.cos(a),d1-50-900*math.sin(a)) for a in np.linspace(0,math.pi/2,24)]; poly(ar,None,.6,SOFT,close=0,dash=([3,2],0))
poly([M(0,0),M(LB,0),M(LB,D),M(D,D),M(D,LA),M(0,LA)],F1,1.2); rc(M,S0,S1,SY0,SY1,F0); rc(M,S0+35,1760,SY0+40,SY1-35,F2,.6); rc(M,1800,S1-35,SY0+40,SY1-35,F2,.6)
for t in(tap1,tap2): m=M(t,70); c.setFillColor(INK); c.circle(*m,2.2,fill=1)
rc(M,HX0,HX1,HB0,HB1,F2)
for y in(870,1200): m=M(320,y); c.setFillColor(F0); c.circle(*m,11,fill=1); c.circle(*m,5,fill=0)
rc(M,f0,f1,60,fd,F2,1.2); line(M(f0,fd-60),M(f1,fd-60),.8); m=M((f0+f1)/2,330); txt('Peti ais',*m,8,0,INK,'c')
for x,y in((1000,880),(2800,1000)): m=M(x,y); c.setFillColor(F0); c.setDash([2,2],0); c.circle(*m,7,fill=1); c.setDash([],0); txt('L',m[0],m[1]-2.5,7,0,SOFT,'c')
m=M(2130,1920); c.setDash([2,2],0); c.setStrokeColor(SOFT); c.circle(*m,68*s/.128*.9,fill=0); c.setDash([],0); c.circle(*m,5,fill=1); 
for k in range(5): a=k*math.tau/5+.4; line((m[0]+6*math.cos(a),m[1]+6*math.sin(a)),(m[0]+58*math.cos(a),m[1]+58*math.sin(a)),3,F3)
txt('Kipas',m[0]+9,m[1]-14,7.5,0,SOFT); txt('Sinki',*M(1480,330),7.5,0,INK,'c')
m=M(-TK/2,1100); c.saveState(); c.translate(m[0]-9-3,m[1]); c.rotate(90); c.restoreState()
m=M(700,2850); txt('Dinding A',M(60,1960)[0]-0,M(0,2330)[1]+4,9,1,BLUE); txt('Dinding B',M(300,0)[0],M(0,0)[1]+4.5,9,1,BLUE); txt('Dinding C',M(WB,0)[0]-4,M(0,1500)[1],9,1,BLUE,'r')
top=-340; 
dim(M(0,top),M(WB,top),ref=R['wB'],ext=(M(0,-TK),M(WB,-TK)))
dim(M(0,300),M(S0,300),'Penjuru ke tepi kiri sinki',t=.4)
dim(M(S0,720),M(S1,720),'Sinki: panjang dan dalam luar',['P','D'],ext=(M(S0,SY1),M(S1,SY1)))
dim(M(LB,960),M(f0,960),'Sela kaunter B ke peti ais',crit=0,s=(4,-22),ext=(M(LB,D),M(f0,fd)))
dim(M(f1,960),M(WB,960),'Sela peti ais ke dinding C',s=(-4,-46),ext=(M(f1,fd),M(WB,960)))
dim(M(950,HB0),M(950,HB1),'Panjang dapur gas (hob)',t=.7,s=(30,0),ext=(M(HX1,HB0),M(HX1,HB1)))
dim(M(HX0,1500),M(HX1,1500),'Dalam dapur gas (hob)',crit=0,s=(8,0),ext=(M(HX0,HB1),M(HX1,HB1)))
dim(M(0,1720),M(D,1720),'Dalam kaunter A di tengah',s=(0,0))
dim(M(-330,0),M(-330,d0),ref=R['jp'],t=.6,ext=(M(-TK,0),M(-TK,d0)))
dim(M(-280,LA),M(-280,d0),'Hujung kaunter A ke bingkai pintu',s=(-20,-26),ext=(M(0,LA),M(-TK,d0)))
dim(M(0,2560),M(900,2560),'Ayunan daun pintu ke dalam bilik',crit=0)
dim(M(0,2900),M(WB,2900),'Lebar ruang di depan pintu',t=.6)
a,b=M(D,LA),M(LB,D); dim(a,b,'Semak siku: antara dua bucu hujung kaunter',t=.42)
dim(M(2170,1920),M(WB,1920),'Kipas: tepi mangkuk siling ke dinding',['C','B','Dia'],crit=0,t=.56)
dim(M(1000,20),M(1000,825),'Lampu siling: tepi lampu ke dinding',['A','B','Dia'],crit=0,t=1,s=(80,-23))
legend(refs=[R['wB'],R['jp'],R['kA'],R['kB'],R['pW']]); done()

# ---------- 5. Lantai bawah kaunter ----------
page('Butiran lantai bawah kaunter (plinth)','Pelan dengan papan kaunter dibuka, dan keratan X'); s=.18; M=(lambda x,y:(112+x*s,Hh-88-y*s))
poly([M(-90,-90),M(LB+260,-90),M(LB+260,0),M(0,0),M(0,LA+160),M(-90,LA+160)],F3,1.2)
poly([M(0,0),M(LB-LG,0),M(LB-LG,PF),M(PF,PF),M(PF,LA-LG),M(0,LA-LG)],F0,1.3)
poly([M(0,0),M(LB-LG,0),M(LB-LG,MZ),M(MZ,MZ),M(MZ,LA-LG),M(0,LA-LG)],F2,.6)
import random; random.seed(4)
def crack(x0,x1,y0,y1,n):
    for _ in range(n):
        x,y=random.uniform(x0+65,x1-65),random.uniform(y0+20,y1-65); poly([M(x+random.uniform(-14,14)+45*math.cos(a),y+25+35*math.sin(a)) for a in np.linspace(0,math.tau,6)[:-1]],F1,.35,DK)
crack(0,MZ,MZ,LA-LG,46); crack(0,LB-LG,0,MZ,60)
for y in range(900,LA-LG,300): line(M(MZ,y),M(PF,y),.5,DK)
for x in range(900,LB-LG,300): line(M(x,MZ),M(x,PF),.5,DK)
line(M(MZ,MZ),M(PF,PF),.5,DK)
rc(M,0,D,LA-LG,LA,F3,1.2); rc(M,LB-LG,LB,0,D,F3,1.2); txt('Kaki A',*M(300,LA-LG/2+18),7,0,INK,'c')
m=M(LB-LG/2,300); c.saveState(); c.translate(m[0]+2.5,m[1]); c.rotate(90); txt('Kaki B',0,0,7,0,INK,'c'); c.restoreState()
txt('Dinding B',M(1200,0)[0],M(0,-30)[1],8.5,1,BLUE,'c'); txt('Jalur mozek',*M(1350,170),8,1,INK,'c'); txt('Tapak granit',*M(1350,480),8,1,INK,'c')
PT=[('P1',PF,1900),('P2',PF,1250),('P3',PF,PF),('P4',1500,PF),('P5',2290,PF)]
dim(M(0,PF+90),M(PF,PF+90),'Dalam plinth A: dinding ke muka',['P1','P2'],t=.55); dim(M(0,1560),M(MZ,1560),'Lebar jalur mozek',['A','B'],s=(-2,0)); 
dim(M(940,0),M(940,PF),'Dalam plinth B: dinding ke muka',['P4','P5'],t=.3)
dim(M(1900,MZ),M(1900,PF),'Lebar tapak granit',['A','B'],s=(0,-40),t=1)
dim(M(PF+140,PF),M(PF+140,LA-LG),'Muka plinth A: bucu ke kaki A',t=.62,ext=(M(PF,PF),M(PF,LA-LG)))
dim(M(PF,PF+330),M(LB-LG,PF+330),'Muka plinth B: bucu ke kaki B',t=.2,ext=(M(PF,PF),M(LB-LG,PF)))
dim(M(D-14,LA+70),M(PF+14,LA+70),'Plinth terkeluar dari muka kaki',['A','B'],s=(70,-4))
line(M(LB-LG,D),M(LB+90,D),.5,RED,([2,2],0)); line(M(LB-LG,PF),M(LB+90,PF),.5,RED,([2,2],0)); txt('B',M(LB+100,0)[0],M(0,D+22)[1],8,1,RED); txt('A',M(D-75,0)[0],M(0,LA+82)[1],8,1,RED)
for k,x,y in PT:
    m=M(x,y); c.setFillColor(RED); c.setStrokeColor(white); c.circle(*m,3.4,fill=1); txt(k,m[0]+5,m[1]-9,8,1,RED)
gx,gy=290,Hh-292; txt('Ukur pada titik P1 hingga P5 (mm)',gx,gy+14,9.5,1)
for k in range(5): txt(PT[k][0],gx+146+k*36+18,gy-3,7.5,1,RED,'c')
for n_,(nm,cr) in enumerate((('Tinggi plinth, muka depan',1),('Tinggi plinth, tepi dinding',1),('Aras lantai siap ke garis laser',1),('Plinth ke bawah kaunter, depan',1),('Plinth ke bawah kaunter, belakang',1),('Mozek tinggi/rendah dari granit',0))):
    it=item(nm,['P1','P2','P3','P4','P5'],cr); yy=gy-14-n_*21; bubble(it['n'],gx+7,yy,cr); txt(nm,gx+18,yy-2.7,7.6)
    for k in range(5): field(it['n'],k,gx+146+k*36,yy-8,36,16)
dim(M(1200,PF-40),M(1500,PF-40),'Keping granit: panjang',crit=0,s=(-32,-40))
# keratan X: tinggi dibesarkan 2.2 kali
kx,ky=352,36; KX=lambda a,h:(kx+a*.36,ky+h*.36*1.9)
rc(KX,-60,0,-22,125,F3,1); rc(KX,0,860,-22,0,F3,.8); rc(KX,0,MZ,0,PL-4,F2,.8); rc(KX,MZ,PF,0,PL,F0,.9); rc(KX,MZ,PF,PL-10,PL,F3,.6); line(KX(D,0),KX(D,125),.8,INK,([3,2],0))
txt('Keratan X (tinggi dibesarkan)',kx+30,ky+86,8.5,1); txt('Mozek',*KX(110,8),7,0,INK); txt('Granit',*KX(415,8),7,0,INK); txt('Muka kaki',KX(D,0)[0]-3,KX(0,112)[1],6.5,0,SOFT,'r'); txt('Lantai siap',*KX(700,-17),6.5,0,INK)
by={i['name']:i for i in items}
for nm,p,q_,o in(('Tinggi plinth, muka depan',(700,0),(700,PL),(14,0)),('Tinggi plinth, tepi dinding',(30,0),(30,PL-4),(0,26)),('Mozek tinggi/rendah dari granit',(MZ,PL-4),(MZ,PL),(0,24)),('Plinth terkeluar dari muka kaki',(D,72),(PF,72),(26,2))): dim(KX(*p),KX(*q_),ref=by[nm],s=o)
line(M(1130,-60),M(1130,PF+60),.9,BLUE,([6,3],0)); nota(['Daripada gambar: plinth rendah, anggaran 30 hingga 45 mm, dan mukanya terkeluar sedikit dari muka kaki.','Beza tinggi antara titik terlalu kecil untuk dipastikan daripada gambar. Alih barang, kemudian ukur semua lima titik.'],240)
txt('X',M(1130,0)[0]+3,M(0,PF+58)[1],9,1,BLUE)
legend(); done()

# ---------- 6. Backsplash dan scribe ----------
page('Butiran backsplash dan scribe kabinet atas','Jubin timbul dari dinding, jadi belakang kabinet ikut terkesan')
# dinding A dan B dibentangkan sebaris, penjuru di tengah
s=.093; UX=28+d0*s+14; VY=304; V0=Cz-60; V1=2560
def M(u,v): return (UX+u*s,VY+(v-V0)*s*1.18)
rc(M,-d0-150,WB,Cz,V1,F0,.8); rc(M,-d0,WB,Cz,TB,F1,.4,DK); rc(M,-d0,WB,TB,T,F3,.8); line(M(-d0,(TB+T)/2),M(WB,(TB+T)/2),.4)
for u in range(-d0+90,2640,170):
    for v in range(Cz+90,TB-40,110):
        if not(w0-40<u<w1+40): a=M(u,v); c.setFillColor(F3); c.rect(a[0]-1,a[1]-1,2,2,stroke=0,fill=1)
rc(M,-d0-150,-d0-22,Cz,V1,F2,.8); rc(M,w0,w1,ws,V1,F2,.8); rc(M,w0+50,w1-50,ws+50,V1,GL,.6); rc(M,f0,f1,Cz,fh,F2,.9); rc(M,-d0-150,WB,Cz-60,Cz,F3,.8); line(M(0,Cz),M(0,V1),1.6)
rc(M,-sw-43,-sw+43,swz-43,swz+43,F0,.7); rc(M,-sx-140,-sx+140,sz-43,sz+43,F0,.7); rc(M,2540,f0,1411,1497,F0,.7)
txt('Dinding A',*M(-1250,2390),9,1,BLUE,'c'); txt('Dinding B',*M(560,2390),9,1,BLUE,'c'); txt('Tingkap',*M((w0+w1)/2,1800),7.5,0,SOFT,'c'); txt('Peti ais',*M((f0+f1)/2,1250),7,0,SOFT,'c'); txt('Pintu',M(-d0-86,1200)[0]+3,M(0,V1)[1]+4,7,0,SOFT,'c'); a=M(0,V1); txt('Penjuru',a[0],a[1]+4,7,0,SOFT,'c')
for k,u in enumerate((-2290,-1030,-110,110,1000,2460)):
    a=M(u,T); c.setFillColor(RED); c.circle(*a,3,stroke=0,fill=1); txt(f'T{k+1}',a[0]+(6 if k in(0,) else 0),a[1]+6,8,1,RED,'c')
dim(M(-d0-22,1960),M(-d0,1960),'Sela bingkai pintu ke hujung jubin',['Atas','Bawah'],s=(56,8))
dim(M(w0,1960),M(w0-60,1960),'Bingkai tingkap terkeluar dari jubin',['Kiri','Kanan'],s=(-62,14))
dim(M(-sw-43,swz-75),M(-sw+43,swz-75),'Suis / soket terkeluar dari jubin',['E1','E3','E4'],crit=0,s=(30,-34))
dim(M(-45,1000),M(45,1000),'Grout bucu: lebar',crit=0,s=(40,8))
# jadual titik
TP=[f'T{k}' for k in range(1,7)]; ty=276; txt('Ukur pada titik T1 hingga T6 (mm)',20,ty,9.5,1)
for k,t in enumerate(TP): txt(t,256+k*56+28,ty,8,1,RED,'c')
for k,(nm,cr) in enumerate((('Jubin hitam terkeluar dari plaster',1),('Mozek putih terkeluar dari plaster',1),('Atas jubin ke garis laser (rata atau tidak)',1),('Grout atas jubin: tinggi',0))):
    it=item(nm,TP,cr); y=ty-15-k*18; bubble(it['n'],28,y,cr); txt(nm,40,y-2.5,7.8)
    for q_ in range(6): field(it['n'],q_,256+q_*56,y-7.5,56,15)
by={i['name']:i for i in items}
# tiga cara kabinet atas duduk
yb,yt,yj=34,160,104
def sek(x,jd,ls,cara):
    c.acroForm.checkbox(name=f'cara_{cara}',x=x,y=177,size=10,borderWidth=.8,fillColor=white,buttonStyle='check'); txt(jd,x+15,179,8.5,1)
    X=x+24; poly([(x+4,yb),(X,yb),(X,yt+10),(x+4,yt+10)],F3,.9); poly([(X,yb),(X+11,yb),(X+11,yj),(X,yj)],DK,.8); poly([(X,yj),(X+11,yj),(X,yj+7)],F0,.6)
    for k,l in enumerate(ls): txt(l,x+4,24-k*0 if len(ls)==1 else 26-k*8.5,7,0,SOFT)
    return X
X=sek(20,'1. Di atas jubin',['Tak perlu scribe.'],1); poly([(X,yj+16),(X+84,yj+16),(X+84,yt+4),(X,yt+4)],F1,1); txt('Kabinet',X+42,yj+34,7.5,0,INK,'c')
X=sek(215,'2. Bertindih, scribe',['Panel tepi ditakuk ikut jubin dan grout.'],2); yc=yj-44; poly([(X,yj+9),(X+13,yj+9),(X+13,yc),(X+84,yc),(X+84,yt+4),(X,yt+4)],F1,1); txt('Kabinet',X+48,yj+14,7.5,0,INK,'c')
dim((X+104,yc),(X+104,yj),'Takuk scribe',['Tinggi','Dalam'],s=(44,-24),ext=((X+84,yc),(X+11,yj)))
X=sek(445,'3. Bertindih, tak scribe',['Kabinet tergantung renggang dari dinding.'],3); poly([(X,yj+7),(X+11,yj),(X+11,yt+4),(X,yt+4)],PINK,0); poly([(X+11,yc),(X+95,yc),(X+95,yt+4),(X+11,yt+4)],F1,1); txt('Kabinet',X+53,yj+14,7.5,0,INK,'c')
line((X+5,yt-8),(X+40,yt-8),.7,RED,([2,2],0)); txt('Sela',X+42,yt-10.5,7,0,RED)
yy=legend(refs=[R['aj']])
pl=item('Rancangan: atas kaunter ke bawah kabinet atas'); bubble(pl['n'],635,yy-6,1); txt(pl['name'],648,yy-8.5,7.8); field(pl['n'],0,648,yy-30,60,15)
nota([f"Daripada gambar, jubin habis lebih kurang {round((T-Cz)/10)*10} mm dari atas kaunter. Kabinet atas yang turun lebih rendah daripada itu akan bertindih dengan jubin.",'Tanda satu daripada tiga cara dalam lukisan. Kalau cara 2, takuk ikut bacaan paling besar antara T1 hingga T6.','Tebal jubin dalam lukisan dibesarkan.'],112); done()

# ---------- 7. Potongan ----------
page('Potongan kaunter dan ketepatan dinding','Potongan melalui sinki, dinding B'); s=.36; M=proj(110,120,s)
rc(M,-110,0,-90,1190,F3,1); rc(M,-110,1250,-90,0,F3,1); rc(M,0,14,PL,1190,F0,.6); rc(M,0,PF,0,PL,F2); rc(M,0,MZ,0,PL,F3,.6); rc(M,0,D,Cz-TH,Cz,F3,1.2); rc(M,SY0,SY1-30,660,Cz-TH,F0,.8); rc(M,SY0,SY1-30,Cz-TH,Cz,F0,.8); rc(M,SY0+12,SY1-42,672,Cz+1,F1,0)
rc(M,265,335,420,660,F0); line(M(300,420),M(300,380),6,F3); line(M(80,Cz),M(80,1130),3); line(M(80,1130),M(230,1130),3); line(M(230,1130),M(230,1080),3)
txt('Dinding B',M(-55,0)[0]-22,M(0,1205)[1],9,1,BLUE); txt('Mangkuk sinki',*M(300,735),7.5,0,SOFT,'c');  
line(M(1150,-20),M(1150,1190),.7,SOFT,([5,3],0)); txt('Garis tegak laser',*M(1165,1170),7.5,0,SOFT)
dim(M(0,985),M(D,985),'Dalam kaunter B',['Kiri','Kanan'],t=.68); dim(M(D+60,Cz-TH),M(D+60,Cz),ref=R['pt'],ext=(M(D,Cz-TH),M(D,Cz))); txt('Mozek',*M(120,PL+8),7.5,0,SOFT); txt('Granit',*M(420,PL+8),7.5,0,SOFT); txt('Plinth: ukur di m/s 5',*M(D+40,12),8,0,SOFT); dim(M(560,660),M(560,Cz),'Dalam mangkuk sinki dari atas kaunter',s=(78,-28),ext=(M(SY1-30,660),M(560,Cz)))

dim(M(14,1080),M(1150,1080),'Dinding A: garis tegak ke dinding',['Atas','Tengah','Bawah'],t=.62)
dim(M(14,1150),M(1150,1150),'Dinding B: garis tegak ke dinding',['Atas','Tengah','Bawah'],t=.62)
x,y=628,legend(refs=[R['pt']]); y-=6; txt('Ukuran tambahan',x,y,10,1); y-=20
for n,p,k in(('Jubin lantai',['P','L'],0),('Ruang udara peti ais',['Atas','Tepi','Blkg'],0),('Laluan paling sempit bawa masuk',['Lebar','Tinggi'],1)):
    it=item(n,p,k); bubble(it['n'],x+7,y,k); txt(n,x+18,y+3 if 0 else y-2.5,7.8); y-=21
    for i,cp in enumerate(it['parts']): field(it['n'],i,x+18+i*44,y-4,42,14,cp)
    y-=15
assert y>14,y
done()

# ---------- 8 dan 9. Poin: satu kad satu poin, ukur dari rujukan terdekat ke SISI poin ----------
GRN=HexColor('#0a7a43'); KW,KH=196,170
def garis(a,b,w=1.1):
    L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/L*3.5,(b[0]-a[0])/L*3.5
    for w_,col in((w+2,white),(w,RED)): line(a,b,w_,col); [line((p[0]-nx,p[1]-ny),(p[0]+nx,p[1]+ny),w_,col) for p in(a,b)]
def rujuk(x,y,w,h,s_,tegak=0):
    c.setFillColor(GRN); c.rect(x,y,w,h,stroke=0,fill=1)
    if tegak: c.saveState(); c.translate(x+w/2+2.5,y+h/2); c.rotate(90); txt(s_,0,0,7.2,1,white,'c'); c.restoreState()
    else: txt(s_,x+w/2,y+h/2-2.6,7.2,1,white,'c')
def kepala(k,code,name,crit):
    col,row=k; x=20+col*(KW+6); y=Hh-40-row*(KH+4); c.setStrokeColor(F3); c.setLineWidth(.7); c.setFillColor(white); c.roundRect(x,y-KH,KW,KH,4,fill=1)
    if crit: c.setFillColor(YEL); c.rect(x+1,y-19,3,15,stroke=0,fill=1)
    tag(code,x+18,y-11.5); txt(name,x+33,y-14,8,1); return x,y
def saiz(n,k0,caps,x,y):
    txt('Saiz',x+8,y-KH+10,7.5,1,SOFT)
    for k,cp in enumerate(caps): field(n,k0+k,x+32+k*53,y-KH+5,50,15,cp)
def kad(k,code,name,bentuk,hs,hl,vs,vl,caps,crit=1,jauh=0,nota_='',lebar=34,tinggi=30):
    """hs: rujukan tegak di 'l'/'r'. vs: rujukan datar di 't'/'b'. jauh=1: ukur hingga hujung poin yang jauh dari rujukan datar"""
    x,y=kepala(k,code,name,crit); it=item(name,['Sisi','Aras']+caps,crit,code); n=it['n']; B=11
    top,bot=y-22,y-KH+31; xa,xb=x+7,x+KW-7
    rujuk(xa if hs=='l' else xb-B,bot,B,top-bot,hl,1); hx0=xa+B+1 if hs=='l' else xa; hw=xb-xa-B-1
    rujuk(hx0,top-B if vs=='t' else bot,hw,B,vl)
    ox=xa+128 if hs=='l' else xb-128; oy=(bot+B+66) if vs=='b' else (top-B-66)
    a,b,d,e=ox-lebar/2,ox+lebar/2,oy-tinggi/2,oy+tinggi/2
    if bentuk=='bulat': rr=min(lebar,tinggi)/2; c.setFillColor(F2); c.setStrokeColor(INK); c.setLineWidth(1.1); c.circle(ox,oy,rr,fill=1); a,b,d,e=ox-rr,ox+rr,oy-rr,oy+rr
    else:
        c.setFillColor(F2 if bentuk=='paip' else white); c.setStrokeColor(INK); c.setLineWidth(1.1); c.rect(a,d,b-a,e-d,fill=1)
        if bentuk=='suis': line((ox,d+4),(ox,e-4),.7)
        if bentuk=='suis1': c.rect(ox-5,oy-8,10,16,fill=0)
        if bentuk=='soket':
            for q_ in(-13,13): [c.rect(ox+q_+u,oy+v,3,4,fill=0) for u,v in((-1.5,4),(-6,-5),(3,-5))]
        if bentuk=='soket1': [c.rect(ox+u,oy+v,3,4,fill=0) for u,v in((-1.5,4),(-6,-5),(3,-5))]
    # mendatar: rujukan ke sisi terdekat
    p=(xa+B,oy) if hs=='l' else (xb-B,oy); q_=(a,oy) if hs=='l' else (b,oy); garis(p,q_); mx=(p[0]+q_[0])/2; field(n,0,mx-20,oy-7.5,40,15)
    # menegak: rujukan ke sisi terdekat, atau hujung jauh
    ry=bot+B if vs=='b' else top-B; near=(d if vs=='b' else e)
    if jauh:
        fy=d if vs=='t' else e; gx=ox+(lebar/2+13)*(1 if hs=='l' else -1); line((ox,fy),(gx+4*(1 if hs=='l' else -1),fy),.4,RED); garis((gx,ry),(gx,fy)); field(n,1,gx-20,(ry+near)/2-7.5,40,15)
    else: garis((ox,ry),(ox,near)); field(n,1,ox-20,(ry+near)/2-7.5,40,15)
    if nota_: txt(nota_,(xa+B+5) if hs=='l' else xa+3,(top-B-9) if vs=='b' else bot+3,6.5,0,SOFT)
    saiz(n,2,caps,x,y)
def kosong(k,code,name,crit=0,nota_='',namakan=0):
    """poin yang belum nampak: pengguna tulis sendiri rujukannya"""
    x,y=kepala(k,code,name,crit); it=item(name,['Sisi','Aras','L / Dia','T'],crit,code); n=it['n']; yy=y-34
    if namakan: txt('Nama poin',x+8,yy-9,7.5,0,SOFT); c.acroForm.textfield(name=f'nama_{n}',x=x+58,y=yy-14,width=130,height=15,borderWidth=.6,fillColor=white,fontSize=8); yy-=26
    elif nota_:
        for l in simpleSplit(nota_,'Helvetica',7.5,KW-18): txt(l,x+8,yy-3,7.5,0,SOFT); yy-=9.5
        yy-=6
    for q_,(a,b) in enumerate((('Kiri / kanan, dari:','sisi'),('Atas / bawah, dari:','aras'))):
        txt(a,x+8,yy-3,7.5,0,GRN); c.acroForm.textfield(name=f'ruj_{n}_{b}',x=x+8,y=yy-22,width=122,height=15,borderWidth=.6,fillColor=white,fontSize=8); field(n,q_,x+140,yy-22,48,15,'Jarak'); yy-=36
    saiz(n,2,['L / Dia','T'],x,y)
def ibu(jd):
    x,y=20,Hh-40; txt(jd,x,y-9,9,1,BLUE); txt('Hijau = tempat mula ukur.',x+58,y-9,7.8,1,GRN); txt('Ukur ke sisi poin, bukan ke tengah.',x+166,y-9,7.8,0,INK)
    c.setFillColor(YEL); c.rect(x+308,y-12,3,10,stroke=0,fill=1); txt('= kritikal',x+314,y-9,7.8,0,INK); return y
def GR(M,a,b): line(M(*a),M(*b),3.4,GRN)

page('Poin dinding A: api, gas dan hood','Setiap poin diukur dari rujukan terdekat ke sisi poin'); y=ibu('Dinding A')
s=.0655; M=proj(300,y-KH+2,s,-1); VT=2330
rc(M,0,2900,0,VT,F0,.8); rc(M,0,d0,0,TB,F1,.4,DK); rc(M,0,d0,TB,T,F3,.6); rc(M,d0,2900,0,VT,F2,.8); rc(M,0,LA,Cz-TH,Cz,F3,.8); rc(M,LA-LG,LA,0,Cz-TH,F3,.8); rc(M,0,LA-LG,0,PL,F2,.6); rc(M,HB0,HB1,Cz,Cz+80,F2,.7)
rc(M,sw-43,sw+43,swz-43,swz+43,F0); rc(M,sx+55,sx+140,sz-43,sz+43,F0); rc(M,sx-140,sx+45,sz-43,sz+43,F0); rc(M,480,790,PL,PL+560,F0); rc(M,HB0,HB1,1720,1850,None,.7,SOFT,dash=([3,2],0)); rc(M,980,1080,1850,VT,None,.7,SOFT,dash=([3,2],0)); line(M(1100,Cz-TH),M(1180,480),1,DK)
GR(M,(d0,Cz),(d0,VT)); GR(M,(0,Cz),(LA,Cz)); GR(M,(LA-LG,0),(LA-LG,Cz-TH)); GR(M,(0,0),(0,VT))
txt('Pintu',M(2650,1100)[0],M(0,1100)[1],7,0,SOFT,'c')
for k,u,v in(('E1',2160,1600),('E2',2040,1110),('E3',1730,1110),('G1',1330,620),('G2',635,340),('H1',1500,1785),('H2',1030,2130),('E5',420,1990)): tag(k,*M(u,v))
for k,l in enumerate(('Rujukan di dinding A','Bingkai pintu','Atas kaunter konkrit','Kaki kaunter','Dinding B (penjuru)')): txt(('' if k==0 else '•  ')+l,312,y-34-k*13,7.8,k==0,GRN if k else INK)
LT=['L','T']
kad((2,0),'E1','Suis dua kekunci','suis','l','Bingkai pintu','b','Atas kaunter',LT)
kad((3,0),'E2','Suis tunggal (fungsi?)','suis1','l','Bingkai pintu','b','Atas kaunter',LT)
kad((0,1),'E3','Dua soket 13A','soket','l','Bingkai pintu','b','Atas kaunter',LT,lebar=56)
kad((1,1),'G1','Lubang hos gas','bulat','l','Kaki kaunter A','t','Dinding A',['Dia'],nota_='Pandangan dari atas',tinggi=24)
x,y=kepala((2,1),'G2','Tong gas',1); it=item('Tong gas: saiz',['Dia','Tinggi'],1,'G2'); a,b,d,e=x+62,x+112,y-122,y-48
c.setFillColor(F2); c.setStrokeColor(INK); c.setLineWidth(1.1); c.roundRect(a,d,b-a,e-d,8,fill=1); c.rect(a+15,e,20,14,fill=1); garis((a,d-9),(b,d-9)); garis((b+22,d),(b+22,e+14)); line((b,d),(b+26,d),.4,RED); line((b-15,e+14),(b+26,e+14),.4,RED)
field('G2',0,a+5,d-28,40,15); field('G2',1,b+2+0,y-90,40,15); txt('Dia',a-2,d-23,7,0,SOFT,'r'); txt('Tinggi',b+46,y-85,7,0,SOFT)
kad((3,1),'H1','Hood (jika ada)','petak','r','Dinding B','b','Atas dapur gas',['L','T','D'],lebar=58,nota_='Tak ada dalam gambar')
kad((0,2),'H2','Lubang ekzos hood','bulat','r','Dinding B','t','Siling',['Dia'],crit=0,nota_='Tak ada dalam gambar')
kosong((1,2),'E5','Poin api hood',1,'Tak nampak dalam gambar. Cari, kemudian tulis rujukan paling dekat.')
kosong((2,2),'X1','Poin lain',namakan=1); kosong((3,2),'X2','Poin lain',namakan=1); done()

page('Poin dinding B: api, air dan buangan','Setiap poin diukur dari rujukan terdekat ke sisi poin'); y=ibu('Dinding B')
s=.078; M=proj(24,y-KH+2,s,1); VT=1960
rc(M,0,WB,0,VT,F0,.8); rc(M,0,WB,0,TB,F1,.4,DK); rc(M,0,WB,TB,T,F3,.6); rc(M,w0,w1,ws,VT,GL,.8); rc(M,0,LB,Cz-TH,Cz,F3,.8); rc(M,LB-LG,LB,0,Cz-TH,F3,.8); rc(M,0,LB-LG,0,PL,F2,.6); rc(M,1329,1720,660,Cz-TH,F2,.6); rc(M,1750,2148,660,Cz-TH,F2,.6)
line(M(tr1,560),M(tr2,560),2,DK); [rc(M,t-35,t+35,400,660,F0,.7) for t in(tr1,tr2)]; line(M(2010,470),M(2140,410),2.4,DK); rc(M,2345,2385,PL,480,F0,.7); rc(M,2540,2626,1411,1497,F0); [line(M(t,Cz),M(t,Cz+h),2) for t,h in((tap1,180),(tap2,390))]; rc(M,f0,f1,30,fh,F2,.9)
GR(M,(w1,ws),(w1,VT)); GR(M,(w1,T),(f0,T)); GR(M,(0,Cz-TH),(LB-LG,Cz-TH)); GR(M,(LB-LG,0),(LB-LG,Cz-TH)); GR(M,(S1,Cz),(S1,Cz+45)); txt('Tingkap',*M(1500,1600),7,0,SOFT,'c'); txt('Peti ais',*M((f0+f1)/2,850),7,0,SOFT,'c')
for k,u,v in(('E4',2475,1780),('W1',1640,1130),('W2',1890,1290),('W3',2215,560),('W4',1400,420),('W5',1810,420),('W6',2205,220),('E6',2925,1250),('W7',700,350)): tag(k,*M(u,v))
for k,l in enumerate(('Rujukan di dinding B','Bingkai tingkap','Atas jubin','Tepi kanan sinki','Bawah kaunter','Kaki kaunter B','Dinding B')): txt(('' if k==0 else '•  ')+l,312,y-34-k*13,7.8,k==0,GRN if k else INK)
kad((2,0),'E4','Soket 13A tepi peti ais','soket1','l','Bingkai tingkap','t','Atas jubin',LT)
kad((3,0),'W1','Paip sinki kiri','bulat','r','Tepi kanan sinki','t','Dinding B',['Dia','Tinggi'],nota_='Pandangan dari atas',tinggi=24)
kad((0,1),'W2','Paip sinki kanan','bulat','r','Tepi kanan sinki','t','Dinding B',['Dia','Tinggi'],nota_='Pandangan dari atas',tinggi=24)
kad((1,1),'W3','Injap / keluaran air','bulat','r','Kaki kaunter B','t','Bawah kaunter',['Dia','Unjur'],tinggi=26)
kad((2,1),'W4','Perangkap buangan kiri','paip','r','Kaki kaunter B','t','Bawah kaunter',['Dia','Ke dinding'],jauh=1,lebar=20,tinggi=52,nota_='Hingga hujung bawah')
kad((3,1),'W5','Perangkap buangan kanan','paip','r','Kaki kaunter B','t','Bawah kaunter',['Dia','Ke dinding'],jauh=1,lebar=20,tinggi=52,nota_='Hingga hujung bawah')
kad((0,2),'W6','Paip putih tegak (fungsi?)','paip','r','Kaki kaunter B','t','Bawah kaunter',['Dia'],lebar=18,tinggi=44)
kosong((1,2),'W7','Buangan masuk dinding / lantai',1,'Tak nampak dalam gambar. Cari, kemudian tulis rujukan paling dekat.')
kosong((2,2),'E6','Soket belakang peti ais',0,'Alih peti ais. Kalau tak ada soket, tulis "tiada".')
kosong((3,2),'X3','Poin lain',namakan=1); done()

# ---------- 10. Semakan ----------
page('Semakan sebelum balik','Tanda bila setiap nombor sudah diisi'); 
for i,l in enumerate(('Projek','Tarikh ukur','Diukur oleh')): xx=20+i*200; txt(l,xx,Hh-48,8,0,SOFT); c.acroForm.textfield(name='maklumat_%d'%i,x=xx+52,y=Hh-54,width=130,height=15,borderWidth=.5,fillColor=white,fontSize=9)
cw=268; y0=Hh-76; chk=[i for i in items if str(i['n'])[0]!='X']; rows=math.ceil(len(chk)/3); RH=14.3; sk=next(i['n'] for i in items if i['name'].startswith('Semak siku'))
for i,it in enumerate(chk):
    x=20+(i//rows)*cw; y=y0-(i%rows)*RH; c.acroForm.checkbox(name=f'siap_{it["n"]}',x=x,y=y-2,size=10,borderWidth=.8,fillColor=white,buttonStyle='check'); txt(str(it['n']),x+14,y,8.5,1); nm=simpleSplit(it['name'],'Helvetica',8,196)[0]; nm=nm if nm==it['name'] else nm+'…'; txt(nm,x+32,y,8); txt(f"m/s {it['page']}",x+cw-12,y,7,0,SOFT,'r')
y=y0-rows*RH-6
for l in('Ukur lebar dinding di tiga aras dan guna bacaan paling kecil. Ambil gambar pita ukur pada setiap ukuran kuning.',f'Semak siku: nombor {sk} patut sama dengan √(nombor 3² + nombor 4²). Kalau lain, bucu kaunter tak 90 darjah.','Alih barang bawah kaunter sebelum ukur paip, plinth dan tong gas.'): txt('•  '+l.replace('√','punca kuasa dua '),20,y,8.5,0,INK); y-=13
gy=y-2; 
if gy>60:
    txt('Catatan',20,gy-6,9,1); [line((20,gy-24-k*18),(W-20,gy-24-k*18),.4,F3) for k in range(int((gy-45)//18))]
done(); c.save(); print(len(chk),'baris,',sum(len(i['parts']) for i in chk),'kotak')
