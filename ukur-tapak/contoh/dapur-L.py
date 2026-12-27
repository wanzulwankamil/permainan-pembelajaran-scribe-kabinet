import json, math, numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as X, white
from reportlab.lib.utils import simpleSplit
import os; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'dapur-L-peta-ukur.pdf')
g=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'dapur-L.json')))['g']; H,T,TB,Cz,D,LA,LB,WB,d0,d1,dh,ft,w0,w1,ws,bh,f0,f1,fd,fh,sx,sz=[round(v) for v in g.values()]
ZC=H+120; CO=120; TH=90; PL=40; PF=D+15; MZ=310; LG=120; sx=1890; tap1,tap2=1820,2080; tr1,tr2=1560,1970
S0,S1,SY0,SY1=1320,2260,110,520; HB0,HB1,HX0,HX1=680,1380,130,520; sw=2160; swz=1457
W,Hh=842,595; c=canvas.Canvas(OUT,pagesize=(W,Hh)); c.setTitle('Peta ukur: dapur L')
INK,SOFT,RED,BLUE,YEL=X('#131a2b'),X('#5a6478'),X('#d9260f'),X('#1b46c2'),X('#ffd52e')
F0,F1,F2,F3=X('#ffffff'),X('#f1f3f7'),X('#dfe3eb'),X('#b9c0ce'); DK=X('#6d7689'); GL=X('#e2edfb')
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
    flush(); txt(f'm/s {pno} / 8',W-20,10,7.5,0,SOFT,'r'); txt('Bentuk dan kedudukan dianggar daripada gambar, bukan ikut skala. Kuning = kritikal. Bulatan putih kelabu = nombor yang sama di muka lain.',20,10,7.5,0,SOFT); c.showPage()

# ---------- 1. Perspektif dua titik lenyap (kamera aras, garis tegak kekal tegak) ----------
page('Perspektif dapur, 2 titik lenyap','Dapur L sedia ada')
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

# ---------- 2. Pelan ----------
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
m=M(700,2850); txt('Dinding A',M(60,1960)[0]-0,M(0,2330)[1]+4,9,1,BLUE); txt('Dinding B',M(300,0)[0],M(0,0)[1]+4.5,9,1,BLUE); txt('Dinding C',M(WB,0)[0]-4,M(0,1500)[1],9,1,BLUE,'r'); txt('Bahagian ini tak nampak dalam gambar',M(WB/2,0)[0],M(0,3560)[1],8,0,SOFT,'c')
top=-340; 
dim(M(0,top),M(WB,top),'Lebar dinding B, dinding A ke dinding C',['Atas','Tengah','Bawah'],ext=(M(0,-TK),M(WB,-TK))); keep('wB')
dim(M(0,300),M(S0,300),'Penjuru ke tepi kiri sinki',t=.4)
dim(M(S0,720),M(S1,720),'Sinki: panjang dan dalam luar',['P','D'],ext=(M(S0,SY1),M(S1,SY1)))
dim(M(LB,960),M(f0,960),'Sela kaunter B ke peti ais',crit=0,s=(4,-22),ext=(M(LB,D),M(f0,fd)))
dim(M(f1,960),M(WB,960),'Sela peti ais ke dinding C',s=(-4,-46),ext=(M(f1,fd),M(WB,960)))
dim(M(950,HB0),M(950,HB1),'Panjang dapur gas (hob)',t=.7,s=(30,0),ext=(M(HX1,HB0),M(HX1,HB1)))
dim(M(HX0,1500),M(HX1,1500),'Dalam dapur gas (hob)',crit=0,s=(8,0),ext=(M(HX0,HB1),M(HX1,HB1)))
dim(M(0,1720),M(D,1720),'Dalam kaunter A di tengah',s=(0,0))
dim(M(-330,0),M(-330,d0),'Dinding A: penjuru ke bingkai pintu',['Atas','Bawah'],t=.75,s=(-6,0),ext=(M(-TK,0),M(-TK,d0)))
dim(M(-280,LA),M(-280,d0),'Hujung kaunter A ke bingkai pintu',s=(-20,-26),ext=(M(0,LA),M(-TK,d0)))
dim(M(0,2560),M(900,2560),'Ayunan daun pintu ke dalam bilik',crit=0)
dim(M(0,2900),M(WB,2900),'Lebar ruang di depan pintu',t=.6)
a,b=M(D,LA),M(LB,D); dim(a,b,'Semak siku: antara dua bucu hujung kaunter',t=.42)
dim(M(2130,1920),M(WB,1920),'Tengah kipas ke dinding C dan ke dinding B',['C','B'],crit=0,t=.6)
dim(M(1000,20),M(1000,880),'Lampu siling: dari dinding A dan dinding B',['A','B'],crit=0,t=1,s=(66,-16))
legend(refs=[R['kA'],R['kB'],R['pW']]); done()

# ---------- 3. Dinding A ----------
s=.13; page('Dinding A dari depan','Dinding dapur gas dan pintu belakang')
M=proj(585,62,s,-1); XE=3950
def shell(w,x1):
    rc(M,0,w,0,ZC,F0,1.4); rc(M,0,x1,TB,T,F3,.7); rc(M,0,x1,0,TB,F1,.4,DK); rc(M,0,w,H,ZC,F1,.6); line(M(0,H+45),M(w,H+45),.4)
shell(XE,d0); poly([M(XE,-60),M(XE,1700),(M(XE,0)[0]-5,M(0,1760)[1]),(M(XE,0)[0]+5,M(0,1830)[1]),M(XE,1890),M(XE,ZC+60)],None,.8,close=0)
rc(M,d0,d1,0,ft,F2,1); rc(M,d0+55,d1-55,0,dh,GL); rc(M,d0+55,d1-55,dh+55,ft-55,GL); line(M((d0+d1)/2,dh+55),M((d0+d1)/2,ft-55),1); txt('Pintu',*M((d0+d1)/2,1350),9,0,SOFT,'c'); txt('Panel atas',*M((d0+d1)/2,2255),7.5,0,SOFT,'c')
rc(M,0,LA,0,PL,F2,.7); rc(M,LA-LG,LA,0,Cz-TH,F3); rc(M,0,LA,Cz-TH,Cz,F3,1.2); rc(M,0,D,Cz-TH,Cz,F2,.8); rc(M,D-60,D,0,Cz-TH,None,.4,SOFT,dash=([2,2],0))
rc(M,HB0,HB1,Cz+8,Cz+90,F2); 
for y in(870,1200): rc(M,y-90,y+90,Cz+90,Cz+110,F3,.6)
rc(M,sx-140,sx+140,sz-43,sz+43,F0); 
for k in(-93,0,93): c.setFillColor(INK); c.circle(*M(sx+k,sz),1.6,fill=1)
rc(M,sw-43,sw+43,swz-43,swz+43,F0)
txt('Hos gas',*M(1330,420),7,0,SOFT,'c'); line(M(1100,Cz-TH),M(1180,480),1.2,DK)
dim(M(0,2950),M(d0,2950),'Penjuru ke bingkai pintu',ref=items[[i['name'] for i in items].index('Dinding A: penjuru ke bingkai pintu')])
dim(M(XE-150,0),M(XE-150,ZC),ref=R['hsil'],t=.75)
dim(M(1150,T),M(1150,H),'Atas jubin ke bawah cornice (ruang kabinet atas)',t=.62)
dim(M(1700,H),M(1700,ZC),'Cornice',['Tinggi','Unjur'],s=(0,-26))
dim(M(3420,0),M(3420,ft),'Lantai ke atas bingkai panel atas pintu',crit=0,t=.6)
E2=2085; E3=1840
tag('E1',*M(sw,1570)); tag('E2',*M(2000,1180)); tag('E3',*M(1830,1180)); tag('G1',*M(1130,640))
dim(M(420,Cz),M(420,T),'Atas kaunter ke atas jubin',t=.9); dim(M(1250,TB),M(1250,T),'Tinggi jalur jubin hitam',crit=0,s=(0,0))
dim(M(0,1040),M(HB0,1040),'Penjuru ke tepi dapur gas',t=.55)
dim(M(0,250),M(LA-LG,250),'Bukaan bawah kaunter A: penjuru ke kaki',t=.35)
dim(M(LA-LG,130),M(LA,130),'Tebal kaki kaunter A',s=(34,0))
dim(M(1700,Cz-TH),M(1700,Cz),'Tebal papan kaunter',s=(0,-24)); keep('pt'); txt('Plinth: lihat m/s 5',M(900,0)[0],M(0,0)[1]-11,7.5,0,SOFT,'c')
legend(refs=[R['hsil']]); txt('Kotak biru = poin. Isi di m/s 6.',628,60,8,0,BLUE); done()

# ---------- 4. Dinding B ----------
page('Dinding B dari depan','Dinding sinki, tingkap dan peti ais'); M=proj(70,62,s)
shell(WB,WB); rc(M,w0,w1,ws,bh+60,F2,1); rc(M,w0+50,w1-50,ws+50,bh,GL); line(M(wm,ws+50),M(wm,bh),1.8)
for i in range(1,6): line(M(w0+50,ws+50+i*85),M(w1-50,ws+50+i*85),.4,DK)
rc(M,w0+20,w1-20,1620,bh-20,F1,.7); [line(M(w0+20,1620+i*110),M(w1-20,1620+i*110),.4,DK) for i in range(1,7)]; rc(M,w0-20,w1+20,bh-20,bh+70,F0)
rc(M,0,LB,0,PL,F2,.7); rc(M,1329,1720,660,Cz-TH,F2); rc(M,1750,2148,660,Cz-TH,F2)
for t in(tr1,tr2): rc(M,t-35,t+35,400,660,F0,.8)
rc(M,tr1+35,tr2-35,535,580,F0,.7); rc(M,2375,2410,PL,480,F0,.7); m=M(2110,350); c.setFillColor(F3); c.circle(*m,4,fill=1)
rc(M,LB-LG,LB,0,Cz-TH,F3); rc(M,0,LB,Cz-TH,Cz,F3,1.2); rc(M,0,D,Cz-TH,Cz,F2)
for t,h in((tap1,180),(tap2,390)): line(M(t,Cz),M(t,Cz+h),2.4); line(M(t,Cz+h),M(t-90,Cz+h),2.4); line(M(t-90,Cz+h),M(t-90,Cz+h-60),2.4)
rc(M,2540,2626,1411,1497,F0); rc(M,f0,f1,30,fh,F2,1.2); line(M(f0,1100),M(f1,1100),1.6); txt('Peti ais',*M((f0+f1)/2,900),8.5,0,INK,'c')
dim(M(0,3150),M(WB,3150),ref=R['wB'],t=.5)
dim(M(0,2150),M(w0,2150),'Penjuru ke tepi kiri tingkap'); dim(M(w1,2150),M(WB,2150),'Tepi kanan tingkap ke dinding C')
dim(M(w0,2720),M(w1,2720),ref=R['wW'],t=.2); dim(M(w0+170,ws),M(w0+170,bh),ref=R['wH'],t=.72)
dim(M(1950,bh+70),M(1950,H),'Atas kotak bidai ke bawah cornice',t=.32)
dim(M(w0-20,bh+25),M(w0-150,bh+25),'Kotak bidai',['Lebar','Tinggi','Unjur'],crit=0,s=(-58,28))
dim(M(w0+60,Cz),M(w0+60,ws),'Atas kaunter ke bawah tingkap',s=(-46,14))
for k,x,y in(('W1',tap1-190,Cz+110),('W2',tap2+110,Cz+300),('W3',2230,360),('W4',tr1-120,430),('W5',tr2-120,430),('W6',2290,180),('E4',2583,1580)): tag(k,*M(x,y))
dim(M(1250,PL),M(1250,660),'Atas plinth ke bawah mangkuk sinki',ext=(M(1250,PL),M(1329,660)),t=.4)
dim(M(0,-170),M(LB-LG,-170),'Bukaan bawah kaunter B: penjuru ke kaki',ext=(M(0,0),M(LB-LG,0)))
dim(M(LB-LG,-170),M(LB,-170),'Tebal kaki kaunter B',s=(52,0),ext=(M(LB-LG,0),M(LB,0)))
legend(refs=[R['wB'],R['wW'],R['wH']]); txt('Kotak biru = poin. Isi di m/s 6.',628,60,8,0,BLUE); done()

# ---------- 5. Lantai bawah kaunter ----------
page('Lantai bawah kaunter (plinth)','Pelan, papan kaunter dibuka'); s=.18; M=(lambda x,y:(112+x*s,Hh-88-y*s))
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
dim(M(PF,PF+330),M(LB-LG,PF+330),'Muka plinth B: bucu ke kaki B',t=.42,ext=(M(PF,PF),M(LB-LG,PF)))
dim(M(D-14,LA+70),M(PF+14,LA+70),'Plinth terkeluar dari muka kaki',['A','B'],s=(70,-4))
line(M(LB-LG,D),M(LB+90,D),.5,RED,([2,2],0)); line(M(LB-LG,PF),M(LB+90,PF),.5,RED,([2,2],0)); txt('B',M(LB+100,0)[0],M(0,D+22)[1],8,1,RED); txt('A',M(D-75,0)[0],M(0,LA+82)[1],8,1,RED)
for k,x,y in PT:
    m=M(x,y); c.setFillColor(RED); c.setStrokeColor(white); c.circle(*m,3.4,fill=1); txt(k,m[0]+5,m[1]-9,8,1,RED)
gx,gy=290,Hh-292; txt('Ukur pada titik P1 hingga P5 (mm)',gx,gy+14,9.5,1)
for k in range(5): txt(PT[k][0],gx+146+k*36+18,gy-3,7.5,1,RED,'c')
for n_,(nm,cr) in enumerate((('Tinggi plinth, muka depan',1),('Tinggi plinth, tepi dinding',1),('Aras lantai siap ke garis laser',1),('Plinth ke bawah kaunter, depan',1),('Plinth ke bawah kaunter, belakang',1),('Mozek tinggi/rendah dari granit',0))):
    it=item(nm,['P1','P2','P3','P4','P5'],cr); yy=gy-14-n_*21; bubble(it['n'],gx+7,yy,cr); txt(nm,gx+18,yy-2.7,7.6)
    for k in range(5): field(it['n'],k,gx+146+k*36,yy-8,36,16)
yy=gy-150
for l in simpleSplit('Daripada gambar: plinth rendah, anggaran 30 hingga 45 mm, dan mukanya terkeluar sedikit dari muka kaki. Tinggi di setiap titik mungkin berlainan, tapi bezanya terlalu kecil untuk dipastikan daripada gambar. Alih barang, kemudian ukur semua lima titik.','Helvetica',8.3,325): txt(l,gx,yy,8.3,0,SOFT); yy-=11
legend(); done()

# ---------- 6. Poin ----------
page('Poin api, air, gas dan hood','Kedudukan daripada gambar, ukuran diisi di jadual'); s=.088; TOP=2650
MA=proj(312,Hh-290,s,-1); MB=proj(352,Hh-290,s)
for M,w,e in((MA,3340,d0),(MB,WB,WB)):
    rc(M,0,w,0,TOP,F0,1); rc(M,0,e,TB,T,F3,.5); rc(M,0,e,0,TB,F1,.3,DK)
rc(MA,d0,d1,0,ft,F2,.8); rc(MA,0,LA,Cz-TH,Cz,F3,.9); rc(MA,LA-LG,LA,0,Cz-TH,F3,.8); rc(MA,0,LA-LG,0,PL,F2,.5); rc(MA,HB0,HB1,Cz+5,Cz+90,F2,.7); rc(MA,HB0,HB1,1720,1880,F0,.8,SOFT,dash=([3,2],0)); rc(MA,930,1130,1880,TOP,F0,.8,SOFT,dash=([3,2],0)); txt('Hood',*MA(1030,1770),7,0,SOFT,'c')
rc(MA,sw-60,sw+60,swz-43,swz+43,F0,.7); rc(MA,E2-120,E2-20,sz-43,sz+43,F0,.7); rc(MA,E3-120,E3+100,sz-43,sz+43,F0,.7); rc(MA,480,790,PL,PL+560,F0,.7); txt('Tong',*MA(635,300),6.5,0,SOFT,'c'); line(MA(1100,Cz-TH),MA(1180,480),1,DK)
rc(MB,w0,w1,ws,bh,GL,.8); rc(MB,0,LB,Cz-TH,Cz,F3,.9); rc(MB,LB-LG,LB,0,Cz-TH,F3,.8); rc(MB,0,LB-LG,0,PL,F2,.5); rc(MB,1329,1720,660,Cz-TH,F2,.6); rc(MB,1750,2148,660,Cz-TH,F2,.6)
for t in(tr1,tr2): rc(MB,t-35,t+35,400,660,F0,.6)
rc(MB,tr1+35,tr2-35,535,580,F0,.6); rc(MB,2375,2410,PL,480,F0,.6); line(MB(2000,480),MB(2140,420),2.4,DK); line(MB(tap1,Cz),MB(tap1,Cz+190),1.8); line(MB(tap2,Cz),MB(tap2,Cz+390),1.8); rc(MB,2540,2626,1411,1497,F0,.6); rc(MB,f0,f1,30,fh,F2,.9); txt('Peti ais',*MB((f0+f1)/2,800),7,0,INK,'c')
txt('Dinding A',MA(1750,0)[0],MA(0,TOP)[1]+5,9,1,BLUE,'c'); txt('Dinding B',MB(1750,0)[0],MB(0,TOP)[1]+5,9,1,BLUE,'c')
for k,x,y in(('E1',sw,1575),('E2',2130,1175),('E3',1800,1175),('E5',500,1960),('H1',HB1+160,1800),('H2',1030,1330),('H3',1030,2300),('G1',1330,560),('G2',635,480)): tag(k,*MA(x,y))
for k,x,y in(('W1',tap1-190,Cz+230),('W2',tap2+190,Cz+330),('W3',2200,560),('W4',tr1-170,460),('W5',tr2-120,250),('W6',2230,130),('W7',700,300),('E4',2440,1575),('E6',2935,1250)): tag(k,*MB(x,y))
line(MA(0,0),MA(0,TOP),2.4,RED); line(MB(0,0),MB(0,TOP),2.4,RED); 
xx=674; yy=Hh-58
for h,ls in(('Cara ambil kedudukan',['Kiri-kanan: dari penjuru dinding A dan B (garis merah).','Tinggi: dari lantai siap, bukan dari atas plinth.','Ukur ke tengah poin.']),('Garis putus',['Hood tak ada dalam gambar. Kedudukannya cadangan, tengah atas dapur gas.'])):
    txt(h,xx,yy,9,1); yy-=12
    for l in ls:
        for z in simpleSplit(l,'Helvetica',8,148): txt(z,xx,yy,8); yy-=10
        yy-=2
    yy-=5
XY=['Penjuru','Lantai']; rows=[('E1','Suis dua kekunci',XY,1),('E2','Suis tunggal sebelah soket (fungsi?)',XY,1),('E3','Dua soket 13A',XY,1),('E4','Soket 13A tepi peti ais',XY,1),('E5','Poin api hood (belum nampak)',XY,1),('E6','Soket belakang peti ais (jika ada)',XY,0),('H1','Hood: saiz',['L','T','D'],1),('H2','Atas hob ke bawah hood',['Jarak'],1),('H3','Lubang ekzos hood',XY+['Dia'],0),('G1','Hos gas: lubang pada papan',['Penjuru','Dinding','Dia'],1),('G2','Tong gas: tempat dan saiz',['Penjuru','Tinggi','Dia'],1),
 ('W1','Paip sinki kiri',['Penjuru','Dinding','Tinggi'],1),('W2','Paip sinki kanan (tinggi)',['Penjuru','Dinding','Tinggi'],1),('W3','Injap / keluaran air sejuk',XY+['Unjur'],1),('W4','Perangkap buangan kiri',XY+['Dia'],1),('W5','Perangkap buangan kanan',XY+['Dia'],1),('W6','Paip putih tegak (fungsi?)',XY+['Dia'],1),('W7','Buangan masuk dinding / lantai (cari)',XY+['Dia'],1),('X1','Poin lain:',XY+['Saiz'],0),('X2','Poin lain:',XY+['Saiz'],0),('X3','Poin lain:',XY+['Saiz'],0),('X4','Poin lain:',XY+['Saiz'],0)]
for i,(k,nm,ps,cr) in enumerate(rows):
    it=item(nm,ps,cr,k); x=20+(i//11)*406; y=Hh-326-(i%11)*21.4
    if cr: c.setFillColor(YEL); c.setStrokeColor(YEL); c.rect(x-2,y-9,3,16,stroke=0,fill=1)
    tag(k,x+16,y); txt(nm,x+32,y-2.8,8)
    if k[0]=='X': c.acroForm.textfield(name=k+'_nama',x=x+82,y=y-8,width=100,height=15,borderWidth=.5,fillColor=white,fontSize=8)
    for q_,cp in enumerate(ps): field(k,q_,x+196+q_*62,y-9,58,15,cp)
done()

# ---------- 7. Potongan ----------
page('Potongan kaunter dan ketepatan dinding','Potongan melalui sinki, dinding B'); s=.36; M=proj(110,120,s)
rc(M,-110,0,-90,1190,F3,1); rc(M,-110,1250,-90,0,F3,1); rc(M,0,14,PL,1190,F0,.6); rc(M,0,PF,0,PL,F2); rc(M,0,MZ,0,PL,F3,.6); rc(M,0,D,Cz-TH,Cz,F3,1.2); rc(M,SY0,SY1-30,660,Cz-TH,F0,.8); rc(M,SY0,SY1-30,Cz-TH,Cz,F0,.8); rc(M,SY0+12,SY1-42,672,Cz+1,F1,0)
rc(M,265,335,420,660,F0); line(M(300,420),M(300,380),6,F3); line(M(80,Cz),M(80,1130),3); line(M(80,1130),M(230,1130),3); line(M(230,1130),M(230,1080),3)
txt('Dinding B',M(-55,0)[0]-22,M(0,1205)[1],9,1,BLUE); txt('Mangkuk sinki',*M(300,735),7.5,0,SOFT,'c');  
line(M(1150,-20),M(1150,1190),.7,SOFT,([5,3],0)); txt('Garis tegak laser',*M(1165,1170),7.5,0,SOFT)
dim(M(0,985),M(D,985),'Dalam kaunter B',['Kiri','Kanan'],t=.68); dim(M(D+60,Cz-TH),M(D+60,Cz),ref=R['pt'],ext=(M(D,Cz-TH),M(D,Cz))); txt('Mozek',*M(120,PL+8),7.5,0,SOFT); txt('Granit',*M(420,PL+8),7.5,0,SOFT); txt('Plinth: ukur di m/s 5',*M(D+40,12),8,0,SOFT); dim(M(560,660),M(560,Cz),'Dalam mangkuk sinki dari atas kaunter',s=(78,-28),ext=(M(SY1-30,660),M(560,Cz)))

dim(M(14,1080),M(1150,1080),'Dinding A: garis tegak ke dinding',['Atas','Tengah','Bawah'],t=.62)
dim(M(14,1150),M(1150,1150),'Dinding B: garis tegak ke dinding',['Atas','Tengah','Bawah'],t=.62)
x,y=628,legend(refs=[R['pt']]); y-=6; txt('Tak nampak dalam gambar',x,y,10,1); y-=20
for n,p,k in(('Panjang penuh dinding A',None,1),('Panjang penuh dinding C',None,1),('Perabot di dinding C',['P','D','T'],0),('Skirting',['Tinggi','Tebal'],1),('Ruang udara peti ais',['Atas','Tepi','Blkg'],0),('Laluan paling sempit bawa masuk',['Lebar','Tinggi'],1)):
    it=item(n,p,k); bubble(it['n'],x+7,y,k); txt(n,x+18,y+3 if 0 else y-2.5,7.8); y-=21
    for i,cp in enumerate(it['parts']): field(it['n'],i,x+18+i*44,y-4,42,14,cp)
    y-=15
assert y>14,y
done()

# ---------- 8. Semakan ----------
page('Semakan sebelum balik','Tanda bila setiap nombor sudah diisi'); 
for i,l in enumerate(('Projek','Tarikh ukur','Diukur oleh')): xx=20+i*200; txt(l,xx,Hh-48,8,0,SOFT); c.acroForm.textfield(name='maklumat_%d'%i,x=xx+52,y=Hh-54,width=130,height=15,borderWidth=.5,fillColor=white,fontSize=9)
cw=268; y0=Hh-76; chk=[i for i in items if str(i['n'])[0]!='X']; rows=math.ceil(len(chk)/3); RH=14.9; sk=next(i['n'] for i in items if i['name'].startswith('Semak siku'))
for i,it in enumerate(chk):
    x=20+(i//rows)*cw; y=y0-(i%rows)*RH; c.acroForm.checkbox(name=f'siap_{it["n"]}',x=x,y=y-2,size=10,borderWidth=.8,fillColor=white,buttonStyle='check'); txt(str(it['n']),x+14,y,8.5,1); nm=simpleSplit(it['name'],'Helvetica',8,196)[0]; nm=nm if nm==it['name'] else nm+'…'; txt(nm,x+32,y,8); txt(f"m/s {it['page']}",x+cw-12,y,7,0,SOFT,'r')
y=y0-rows*RH-6
for l in('Ukur lebar dinding di tiga aras dan guna bacaan paling kecil. Ambil gambar pita ukur pada setiap ukuran kuning.',f'Semak siku: nombor {sk} patut sama dengan √(nombor 3² + nombor 4²). Kalau lain, bucu kaunter tak 90 darjah.','Alih barang bawah kaunter sebelum ukur paip, plinth dan tong gas.'): txt('•  '+l.replace('√','punca kuasa dua '),20,y,8.5,0,INK); y-=13
gy=y-2; 
if gy>60:
    txt('Catatan',20,gy-6,9,1); [line((20,gy-24-k*18),(W-20,gy-24-k*18),.4,F3) for k in range(int((gy-45)//18))]
done(); c.save(); print(len(chk),'baris,',sum(len(i['parts']) for i in chk),'kotak')
