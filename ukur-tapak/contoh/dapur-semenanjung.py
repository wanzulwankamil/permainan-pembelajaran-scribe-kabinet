"""Borang ukur: kaunter dinding sinki + kaunter semenanjung. Jalankan: python3 dapur-semenanjung.py [fail.pdf] [folder gambar]
Gambar tapak (1.jpg .. 9.jpg) tidak disimpan dalam repo kerana ia gambar rumah pelanggan."""
import sys, numpy as np
import lukis
from lukis import *
DIR=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(DIR,'dapur-semenanjung.pdf'); FT=sys.argv[2] if len(sys.argv)>2 else ''
c=mula(OUT,'Peta ukur: dapur semenanjung',10); gb=lambda k,**a: foto(os.path.join(FT,f'{k}.jpg') if FT else '',**a)
# anggaran daripada gambar (mm). Asal = penjuru dinding A (sinki) dan dinding B (pintu); x sepanjang A, y sepanjang B
H,T,Cz,TH,D,W,X0,X1,YP,YB,y0,y1,dh,PL,PF=2996,1703,836,103,558,4180,3199,3721,2175,3615,2148,3474,2372,63,518
U=Cz-TH; LG=95; XG=3640; TW=150; IN=40; SK=(2420,2870,60,440); ZJ=1131; JX=[216,816,1416,2016,2616,3216,3816]
PILI,WAY,TAP,INJ,TRAP,PAIP=(850,2210),(1430,1672),2640,(2504,378),2636,(2905,200)
LAMPU=[(1420,1060),(2200,1060),(2980,1060),(930,1908),(1512,2820),(2298,2834),(3695,1922)]

def mini(mata=None,panas=()):
    """pelan kecil: kedudukan berdiri (merah) dan bahagian yang diukur (kuning)"""
    s=.0142; M=lambda x,y:(634+x*s,146-y*s); txt('Berdiri di sini',628,154,7,1,SOFT)
    poly([M(0,YB),M(0,0),M(W,0)],None,2.4,close=0); line(M(0,y0),M(0,y1),2.4,GL)
    poly([M(0,0),M(X1,0),M(X1,YP),M(X0,YP),M(X0,D),M(0,D)],F2,.7)
    for p in panas: poly([M(*q) for q in p],YEL,.7)
    if mata:
        x,y,a=mata; m=M(x,y); a=math.radians(a); d=lambda t,r:(m[0]+r*math.cos(t),m[1]-r*math.sin(t))
        poly([m,d(a-.45,18),d(a+.45,18)],PINK,.5,RED); bulat(*m,3,RED,.6,white)
KA=[(0,0),(X1,0),(X1,D),(0,D)]; KS=[(X0,0),(X1,0),(X1,YP),(X0,YP)]; DA=[(0,-150),(W,-150),(W,60),(0,60)]; DB=[(-90,0),(90,0),(90,YB),(-90,YB)]

# ---------- 1. Keseluruhan, perspektif 2 titik ----------
y=langkah('Keseluruhan, perspektif 2 titik','Ambil ukuran besar dulu. Kosongkan atas kaunter supaya pita boleh lurus.')
E=np.array([6100,4500,1950.]); A=np.array([1700,700,0.])-E; A[2]=0; A/=np.linalg.norm(A); Rt=np.array([A[1],-A[0],0]); Rt=Rt if (np.array([4000,0,0])-np.array([0,3000,0]))@Rt>0 else -Rt
raw=lambda x,y_,z:(lambda d:(d@Rt/(d@A),d[2]/(d@A)))(np.array([x,y_,z],float)-E)
bt=[raw(*p) for p in((0,YB,H),(0,YB,0),(W,0,H),(W,0,0),(X1,YP,0),(W,-TW,H))]; x0,x1=min(p[0] for p in bt),max(p[0] for p in bt); z0,z1=min(p[1] for p in bt),max(p[1] for p in bt); FL=min(560/(x1-x0),470/(z1-z0)); ox,oy=315-FL*(x0+x1)/2,292-FL*(z0+z1)/2
P=lambda x,y_,z:(lambda r:(ox+FL*r[0],oy+FL*r[1]))(raw(x,y_,z))
q=lambda ps,f=None,w=.8,col=INK,**k: poly([P(*p) for p in ps],f,w,col,**k)
def bx(a0,a1,b0,b1,c0,c1,top=F1,fr=F0,sd=F2,w=.8):
    q([(a0,b1,c0),(a1,b1,c0),(a1,b1,c1),(a0,b1,c1)],fr,w); q([(a1,b0,c0),(a1,b1,c0),(a1,b1,c1),(a1,b0,c1)],sd,w)
    if c1<E[2]: q([(a0,b0,c1),(a1,b0,c1),(a1,b1,c1),(a0,b1,c1)],top,w)
q([(0,0,0),(W,0,0),(W,2650,0),(0,YB+100,0)],F1,0); q([(0,0,0),(0,YB,0),(0,YB,H),(0,0,H)],F0); q([(0,0,0),(W,0,0),(W,0,H),(0,0,H)],F0); q([(W,-TW,0),(W,0,0),(W,0,H),(W,-TW,H)],F2)
q([(0,0,0),(0,y0,0),(0,y0,T),(0,0,T)],F1,.7); q([(0,0,0),(W,0,0),(W,0,T),(0,0,T)],F1,.7); q([(0,0,PL),(XG,0,PL),(XG,0,U),(0,0,U)],F2,.4,DK)
for x in JX: q([(x,0,0 if x>XG else Cz),(x,0,T)],None,.35,DK,close=0)
q([(0,0,ZJ),(W,0,ZJ)],None,.35,DK,close=0); q([(0,y0,ZJ),(0,0,ZJ)],None,.35,DK,close=0)
q([(0,y0,0),(0,y1,0),(0,y1,dh),(0,y0,dh)],F3,1); q([(0,y0+50,40),(0,y1-50,40),(0,y1-50,dh-60),(0,y0+50,dh-60)],GL,.7)
for k in(1,2): v=y0+(y1-y0)*k/3; q([(0,v,40),(0,v,dh-60)],None,1.3,close=0); z=dh*k/3; q([(0,y0+50,z),(0,y1-50,z)],None,1.3,close=0)
bulat(*P(PILI[0],20,PILI[1]),3.2,INK); a,b=P(WAY[0],10,WAY[1]),P(WAY[0]-20,30,1330); line(a,b,1.1); bulat(b[0],b[1]-5,5,F0,1)
bx(0,X0+IN,0,PF,0,PL); a,b=P(PAIP[0],PAIP[1],PL),P(PAIP[0],PAIP[1],480); line(a,b,5,DK); line(b,P(TRAP,250,480),4,DK); line(P(TRAP,250,400),P(TRAP,250,650),6,DK); bx(2411,2824,80,470,650,U,fr=F2)
bx(0,X0,0,D,U,Cz); q([(SK[0],SK[2],Cz),(SK[1],SK[2],Cz),(SK[1],SK[3],Cz),(SK[0],SK[3],Cz)],DK,.7); q([(TAP,40,Cz),(TAP,40,Cz+300),(TAP,200,Cz+300),(TAP,200,Cz+250)],None,2.2,close=0)
bx(X0+IN,X1-IN,0,YP-LG,0,PL); bx(X0,X1,YP-LG,YP,0,U,fr=F2,sd=F3); q([(X0,YP-LG,0),(X0,YP-LG,U)],None,.5,close=0); bx(X0,X1,0,YP,U,Cz,fr=F2,sd=F3,top=F0,w=1)
for s_,p,dy in(('Dinding A',(3050,0,2500),0),('Dinding B',(0,1150,2680),0),('Semenanjung',((X0+X1)/2,1250,Cz),-3),('Kaunter A',(500,D,U),-20)): m=P(*p); txt(s_,m[0],m[1]+dy,9,1,BLUE,'c')
g=lambda a,b,*r,**k: dim(P(*a),P(*b),*r,**k)
g((0,YB-70,0),(0,YB-70,H),'Tinggi lantai siap ke siling',['Dinding B','Penjuru','Dinding A'],t=.88,s=(48,0),key='hs')
g((0,30,2820),(W,30,2820),'Panjang dinding A: penjuru ke hujung dinding',['Atas','Bawah'],t=.42,key='pA')
g((0,D,Cz+30),(X0,D,Cz+30),'Panjang kaunter A: dinding B ke bucu dalam',t=.35,s=(-20,52),key='kA')
g((X1+40,0,Cz+20),(X1+40,YP,Cz+20),'Panjang semenanjung sebelah luar: dinding A ke hujung',t=.42,s=(48,-60),key='kL')
g((X0,YP+60,Cz+20),(X1,YP+60,Cz+20),'Lebar semenanjung',['Hujung','Tengah','Dinding'],s=(-62,8),key='lS')
g((X1+90,YP+30,0),(X1+90,YP+30,Cz),'Tinggi kaunter dari lantai siap',['Dinding B','Bucu','Hujung'],t=.4,s=(80,-14),key='hK')
legend(y); mini((5300,3300,215),[KA,KS]); gb(1); done()

# ---------- 2. Dinding A ----------
y=langkah('Dinding A (sinki), perspektif 1 titik','Berdiri tegak menghadap sinki. Ukur dari kiri ke kanan, atas ke bawah.')
FD=800; M=cam1(76,84,1,2000,.115)
def lantai(M,w,a=0,b=FD): Q(M,[(0,0,a),(w,0,a),(w,0,b),(0,0,b)],F1,.7); [Q(M,[(0,0,a+(b-a)*k/4),(w,0,a+(b-a)*k/4)],None,.3,DK,close=0) for k in(1,2,3)]
lantai(M,W); Q(M,[(0,0,0),(W,0,0),(W,H,0),(0,H,0)],F0,1.2); Q(M,[(0,0,0),(0,H,0),(0,H,FD),(0,0,FD)],F0,.9); Q(M,[(0,H,0),(W,H,0),(W,H,FD),(0,H,FD)],F0,.7)
rc(M,0,W,0,T,F1,1); rc(M,0,XG,PL,U,F2,.4,DK); Q(M,[(0,0,0),(0,T,0),(0,T,FD),(0,0,FD)],F1,.8)
for x in JX: line(M(x,0 if x>XG else Cz),M(x,T),.4,DK)
line(M(0,ZJ),M(W,ZJ),.4,DK); line(M(W,0),M(W,H),2)
bulat(*M(*PILI),4,INK); line(M(*WAY),M(WAY[0]-15,1330),1.1); bulat(*M(WAY[0]-15,1290),5,F0,1); bulat(*M(*WAY),2,INK)
bulat(*M(*INJ),3,DK); Q(M,[(INJ[0],INJ[1],40),(TRAP-30,INJ[1]-50,150)],None,2,DK,close=0)
B1(M,0,X0+IN,0,PF,0,PL,fr=F3); B1(M,2411,2824,80,470,650,U,fr=F2); B1(M,TRAP-40,TRAP+40,220,300,400,650); Q(M,[(TRAP+40,520,250),(PAIP[0],520,250),(PAIP[0],PL+130,200)],None,5,DK,close=0); B1(M,PAIP[0]-55,PAIP[0]+55,150,260,PL,PL+130)
B1(M,0,X0,0,D,U,Cz,fr=F3,tp=F0,w=1); Q(M,[(SK[0],Cz,SK[2]),(SK[1],Cz,SK[2]),(SK[1],Cz,SK[3]),(SK[0],Cz,SK[3])],DK,.8); Q(M,[(TAP,Cz,40),(TAP,Cz+300,40),(TAP,Cz+300,200),(TAP,Cz+240,200)],None,2.4,close=0)
Q(M,[(70,Cz,120),(330,Cz,120),(330,Cz+500,120),(70,Cz+500,120)],F0,.6,SOFT,dash=([3,2],0)); m=M(200,Cz+270,120); txt('Dispenser',m[0],m[1]+3,6.3,0,SOFT,'c'); txt('air',m[0],m[1]-5,6.3,0,SOFT,'c')
B1(M,X0+IN,X1-IN,PF,FD,0,PL,fr=F3); potong(M,[(X0+IN,0,FD),(X1-IN,0,FD),(X1-IN,PL,FD),(X0+IN,PL,FD)])
Q(M,[(X0,Cz,0),(X1,Cz,0),(X1,Cz,FD),(X0,Cz,FD)],F0,.9); line(M(X0,Cz,0),M(X0,Cz,D),1.2,F0); Q(M,[(X0,U,D),(X0,Cz,D),(X0,Cz,FD),(X0,U,FD)],F2,.8); potong(M,[(X0,U,FD),(X1,U,FD),(X1,Cz,FD),(X0,Cz,FD)]); m=M((X0+X1)/2,500,FD); txt('Semenanjung',m[0],m[1]+4,7.5,1,INK,'c'); txt('(dipotong)',m[0],m[1]-6,6.8,0,INK,'c')
dim(M(0,2790),M(W,2790),ref='pA',t=.62); dim(M(2050,T),M(2050,H),'Atas jubin ke siling (ruang kabinet atas)',['Kiri','Tengah','Kanan'],t=.45,key='js')
dim(M(760,Cz),M(760,T),'Atas kaunter ke atas jubin',['Kiri','Tengah','Kanan'],t=.62,key='aj')
dim(M(X1,1400),M(W,1400),'Semenanjung ke hujung dinding A')
dim(M(0,Cz+20,D),M(SK[0],Cz+20,D),'Dinding B ke tepi kiri sinki',t=.5,s=(0,16),key='ks'); dim(M(SK[1],Cz+20,D),M(X0,Cz+20,D),'Tepi kanan sinki ke bucu kaunter',s=(4,22))
dim(M(1900,U,D),M(1900,Cz,D),'Tebal muka kaunter',['Jubin','Konkrit'],s=(-34,-24),key='tk')
dim(M(2360,PL,PF),M(2360,650,470),'Atas plinth ke bawah mangkuk sinki',t=.4,s=(-46,0))
dim(M(0,250),M(XG,250),'Dinding B ke hujung jubin kelabu',crit=0,t=.22)
for k,u,v in(('W1',PILI[0],PILI[1]+130),('E1',WAY[0]+190,1450),('W2',TAP+170,1330),('W3',INJ[0]-10,INJ[1]-150),('W4',TRAP+110,300),('W5',PAIP[0]+165,390),('E2',470,1560)): tag(k,*M(u,v))
txt('Kotak biru = poin. Isi di langkah 8.',628,legend(y,['pA'])-2,7.8,0,BLUE); mini((1900,2700,270),[DA]); gb(2); done()

# ---------- 3. Dinding B ----------
y=langkah('Dinding B (pintu gelangsar), perspektif 1 titik','Pusing ke kiri, menghadap pintu kaca. Ukur dari penjuru sinki keluar.')
M=cam1(568,84,-1,1750,.13); lantai(M,YB); Q(M,[(0,0,0),(YB,0,0),(YB,H,0),(0,H,0)],F0,1.2); Q(M,[(0,0,0),(0,H,0),(0,H,FD),(0,0,FD)],F0,.9); Q(M,[(0,H,0),(YB,H,0),(YB,H,FD),(0,H,FD)],F0,.7)
rc(M,0,y0,0,T,F1,1); Q(M,[(0,0,0),(0,T,0),(0,T,FD),(0,0,FD)],F1,.8); line(M(0,ZJ),M(y0,ZJ),.4,DK); [line(M(u,0),M(u,T),.4,DK) for u in(350,950,1550)]; line(M(YB,0),M(YB,H),2)
rc(M,y0,y1,0,dh,F3,1.1); rc(M,y0+45,y1-45,40,dh-70,GL)
for k in(1,2): line(M(y0+(y1-y0)*k/3,40),M(y0+(y1-y0)*k/3,dh-70),1.8); line(M(y0+45,dh*k/3),M(y1-45,dh*k/3),1.8)
txt('Pintu gelangsar',*M((y0+y1)/2,1180),8,0,INK,'c')
Q(M,[(0,PL,0),(PF,PL,0),(PF,PL,FD),(0,PL,FD)],F2,.6); Q(M,[(PF,0,0),(PF,PL,0),(PF,PL,FD),(PF,0,FD)],F3,.6); potong(M,[(0,0,FD),(PF,0,FD),(PF,PL,FD),(0,PL,FD)])
Q(M,[(0,Cz,0),(D,Cz,0),(D,Cz,FD),(0,Cz,FD)],F0,.8); Q(M,[(D,U,0),(D,Cz,0),(D,Cz,FD),(D,U,FD)],F2,.8); potong(M,[(0,U,FD),(D,U,FD),(D,Cz,FD),(0,Cz,FD)]); m=M(280,400,FD); txt('Kaunter A',m[0],m[1]+4,7.5,1,INK,'c'); txt('(dipotong)',m[0],m[1]-6,6.8,0,INK,'c')
dim(M(0,2790),M(YB,2790),'Lebar dinding B: penjuru ke hujung dinding',['Atas','Bawah'],t=.4,key='pB')
dim(M(0,2060),M(y0,2060),'Penjuru ke bingkai pintu',['Atas','Bawah'],t=.5); dim(M(y0,dh+110),M(y1,dh+110),'Lebar bingkai pintu gelangsar',t=.5); dim(M(y1-190,0),M(y1-190,dh),'Tinggi bingkai pintu gelangsar',t=.3)
dim(M(y1,1950),M(YB,1950),'Bingkai pintu ke hujung dinding',crit=0,s=(-14,26))
dim(M(1700,0),M(1700,T),'Tinggi jubin dari lantai siap',t=.76); dim(M(D,600),M(y0,600),'Muka kaunter ke bingkai pintu',t=.45); dim(M(1000,T),M(1000,H),ref='js',t=.6)
item('Rel dan bingkai pintu terkeluar dari dinding',['Atas','Tepi']); n=items[-1]['n']; m=M(y0,250); bubble(n,m[0]+42,m[1],1); [field(n,k,m[0]+49+k*34,m[1]-7.5,34,15,cp) for k,cp in enumerate(('Atas','Tepi'))]; line((m[0]+35,m[1]),(m[0]-3,m[1]),.7,RED,([2,2],0))
legend(y,['js']); mini((2900,1900,180),[DB]); gb(3); done()

# ---------- 4. Semenanjung ----------
y=langkah('Semenanjung dari luar, perspektif 1 titik','Keluar dari dapur, menghadap kaunter yang terbuka di bawah. Ukur luar dan dalam, sebab dua-dua muka mungkin tak sama.')
M=cam1(548,92,-1,1250,.19); ZT=1950; f=W-X1; bk=-900
Q(M,[(0,0,bk),(2700,0,bk),(2700,0,f),(0,0,f)],F1,0); [Q(M,[(0,0,d_),(2700,0,d_)],None,.3,DK,close=0) for d_ in(-600,0,250)]
Q(M,[(0,0,bk),(0,ZT,bk),(0,ZT,f),(0,0,f)],F0,.8); Q(M,[(0,0,bk),(0,T,bk),(0,T,f),(0,0,f)],F1,.8); Q(M,[(0,PL,bk),(0,U,bk),(0,U,XG-X1),(0,PL,XG-X1)],F2,.5,DK); Q(M,[(0,ZJ,bk),(0,ZJ,f)],None,.4,DK,close=0)
Q(M,[(-TW,0,f),(0,0,f),(0,ZT,f),(-TW,ZT,f)],F3,1); m=M(-TW/2,1000,f); tegak('Hujung dinding A',m[0],m[1],7.5,0,INK)
B1(M,0,PF,bk,-522+IN,0,PL,fr=F3); B1(M,0,D,bk,-522,U,Cz,fr=F2,tp=F0); B1(M,0,YP-LG,-522+IN,-IN,0,PL,fr=F3,tp=F2); Q(M,[(YP-LG,0,-522),(YP-LG,U,-522),(YP-LG,U,0),(YP-LG,0,0)],F2,.8); B1(M,YP-LG,YP,-522,0,0,U,fr=F0); B1(M,0,YP,-522,0,U,Cz,fr=F0,tp=F1,w=1.1); line(M(YP-LG,U),M(YP-LG,U+1),.8)
m=M(1050,Cz,-250); txt('Atas semenanjung',m[0],m[1]-2,8,0,SOFT,'c'); txt('Tembus ke dapur',*M(820,590,-522),8,0,SOFT,'c'); txt('Dinding A',*M(330,1500,0),9,1,BLUE,'c')
dim(M(0,Cz+260),M(YP,Cz+260),ref='kL',t=.5); dim(M(YP+110,0),M(YP+110,Cz),ref='hK',t=.5)
dim(M(0,410),M(YP-LG,410),'Bukaan bawah, luar: dinding A ke kaki',['Atas','Bawah'],t=.35); dim(M(0,190,-522),M(YP-LG,190,-522),'Bukaan bawah, dalam: dinding A ke kaki',['Atas','Bawah'],t=.72)
dim(M(YP-LG,-70),M(YP,-70),'Tebal kaki hujung (termasuk jubin)',['Atas','Bawah'],s=(66,-6)); dim(M(900,U),M(900,Cz),ref='tk')
dim(M(YP,Cz+30,-522),M(YP,Cz+30,0),ref='lS',s=(-14,30)); dim(M(YP-LG-20,650,-522),M(YP-LG-20,650,0),'Lebar kaki hujung',s=(56,0))
dim(M(1350,Cz-22),M(1350,Cz),'Trim tepi jubin: lebar',crit=0,s=(0,44))
yy=legend(y,['kL','hK','lS','tk']); txt('Kabinet buka ke arah:',628,yy-3,7.8,1); [(kotak(f'arah_{k}',628+k*64,yy-20),txt(t_,641+k*64,yy-18,7.8)) for k,t_ in enumerate(('Dapur','Luar','Dua-dua'))]
mini((5300,1200,180),[KS]); gb(4); done()

# ---------- 5. Pelan ----------
y=langkah('Pelan dari atas','Semak sudut, sinki dan ruang berjalan. Jarak lampu dan kipas diambil ke tepi, bukan ke tengah.')
s=.123; M=lambda x,y_:(72+x*s,Hh-86-y_*s); YM=3660
poly([M(-TW,-TW),M(W,-TW),M(W,0),M(0,0),M(0,YB),M(-TW,YB)],F3,1.3); rc(M,-TW,0,y0,y1,GL); line(M(-75,y0),M(-75,y1),1.2)
poly([M(0,0),M(X1,0),M(X1,YP),M(X0,YP),M(X0,D),M(0,D)],F1,1.3); rc(M,SK[0],SK[1],SK[2],SK[3],F2,1); bulat(*M(TAP,35),2.2,INK); rc(M,70,330,40,D-10,F0,.6,SOFT,dash=([3,2],0)); tegak('Dispenser',*M(200,290),6.5,0,SOFT)
poly([M(340,YM),M(340,710),M(3950,710),M(3950,YM)],None,.7,SOFT,close=0,dash=([6,3],0)); txt('Tepi kotak siling',*M(420,YM-40),6.8,0,SOFT)
for x,v in LAMPU: m=M(x,v); bulat(*m,4.5,F0,.7,SOFT,([2,1.5],0))
m=M(2340,1900); bulat(*m,60,None or F0,.6,SOFT,([3,2],0)); [line((m[0]+6*math.cos(a),m[1]+6*math.sin(a)),(m[0]+54*math.cos(a),m[1]+54*math.sin(a)),2.6,F3) for a in[k*math.tau/5+.3 for k in range(5)]]; bulat(*m,6,SOFT); txt('Kipas',m[0],m[1]-17,7,0,SOFT,'c')
m=M(2200,1060); bulat(*m,4.5,F0,.7,SOFT,([2,1.5],0)); rc(M,1270,2190,3560,YM,F2,1); txt('Peti ais',*M(1730,3640),7.5,0,INK,'c')
txt('Dinding A',M(1300,0)[0],M(0,-45)[1],8.5,1,BLUE,'c'); tegak('Dinding B',*M(-75,1200),8.5,1,BLUE); txt('Semenanjung',M(3460,0)[0],M(0,1500)[1],8,1,INK,'c'); txt('Sinki',*M(2560,270),7.5,0,INK,'c')
dim(M(0,-330),M(W,-330),ref='pA'); dim(M(0,D+130),M(X0,D+130),ref='kA',t=.12); dim(M(X1+110,0),M(X1+110,YP),ref='kL',t=.6); dim(M(X0,YP+130),M(X1,YP+130),ref='lS',t=.5)
dim(M(1150,0),M(1150,D),'Dalam kaunter A',['Kiri','Tengah','Kanan'],t=.5,key='dA'); dim(M(SK[0],SK[3]+45),M(SK[1],SK[3]+45),'Sinki: panjang dan dalam potongan',['P','D'],s=(0,-24)); dim(M(SK[1]-60,SK[3]),M(SK[1]-60,D),'Muka kaunter ke tepi depan sinki',s=(64,-34))
dim(M(X0-110,D),M(X0-110,YP),'Panjang semenanjung sebelah dalam: bucu ke hujung',t=.62,key='kD'); dim(M(0,D),M(X0,YP),'Semak siku: hujung kaunter A ke hujung semenanjung',t=.42,key='sk')
dim(M(1500,D),M(1500,3560),'Muka kaunter A ke peti ais (ruang berjalan)',t=.82); dim(M(0,LAMPU[0][1]),M(LAMPU[0][0]-38,LAMPU[0][1]),'Lampu pertama: tepi ke dinding',['A','B','Dia'],crit=0,t=.5)
dim(M(2340,0),M(2340,1850),'Kipas: tepi mangkuk ke dinding',['A','B','Dia'],crit=0,t=1,s=(-84,-50)); dim(M(0,2500),M(340,2500),'Tepi kotak siling ke dinding',['A','B'],crit=0,s=(70,0))
legend(y,['pA','kA','kL','lS'],had=160); mini(None,[KA,KS]); gb(1,cap='Gambar 1'); done()

# ---------- 6. Bawah kaunter ----------
y=langkah('Butiran bawah kaunter: plinth dan papan','Keluarkan semua barang bawah kaunter. Ukur keenam-enam titik, P1 hingga P6.')
s=.128; M=lambda x,y_:(52+x*s,Hh-72-y_*s)
poly([M(-TW,-TW),M(W-40,-TW),M(W-40,0),M(0,0),M(0,D+300),M(-TW,D+300)],F3,1.2); poly([M(0,0),M(X1-IN,0),M(X1-IN,YP-LG),M(X0+IN,YP-LG),M(X0+IN,PF),M(0,PF)],F2,1.3)
poly([M(0,D),M(X0,D),M(X0,YP),M(X1,YP),M(X1,0)],None,.8,SOFT,close=0,dash=([4,3],0)); rc(M,X0,X1,YP-LG,YP,F3,1.2)
for x in range(600,3200,600): line(M(x,0),M(x,PF),.4,DK)
for v in(PF,1100,1700): line(M(X0+IN,v),M(X1-IN,v),.4,DK)
txt('Dinding A',M(650,0)[0],M(0,-45)[1],8.5,1,BLUE,'c'); txt('Plinth berjubin kelabu',*M(2250,290),8,1,INK,'c'); txt('Kaki',*M(3460,YP-25),7,0,INK,'c'); bulat(*M(*PAIP),6,F0,1); txt('W5',M(PAIP[0],0)[0]+8,M(0,PAIP[1])[1]-3,7,1,BLUE); txt('Garis putus = muka kaunter di atas',*M(60,D+95),6.8,0,SOFT)
PT=[('P1',260,PF,-4,-11),('P2',1650,PF,-4,-11),('P3',X0+IN,PF,-17,-11),('P4',X0+IN,1900,-17,-3),('P5',X1-IN,1900,7,-3),('P6',X1-IN,350,7,-3)]
for k,x,v,dx,dy in PT: m=M(x,v); bulat(*m,3.4,RED,.8,white); txt(k,m[0]+dx,m[1]+dy,8,1,RED)
dim(M(900,0),M(900,PF),'Dalam plinth A: dinding ke muka',['P1','P2','P3'],t=.5); dim(M(0,D+230),M(X0+IN,D+230),'Muka plinth A: dinding B ke bucu',t=.3); dim(M(X0+IN,1420),M(X1-IN,1420),'Lebar plinth semenanjung',['P3','P4'],t=.5); dim(M(X0-190,PF),M(X0-190,YP-LG),'Muka plinth semenanjung: bucu ke kaki',t=.34,s=(-26,0),ext=(M(X0+IN,PF),M(X0,YP-LG)))
TP=[p[0] for p in PT]; gx,gy=24,Hh-222; txt('Ukur pada titik P1 hingga P6 (mm)',gx,gy+3,9.5,1); [txt(t_,gx+152+k*42+21,gy-9,7.8,1,RED,'c') for k,t_ in enumerate(TP)]
for k,(nm,cr) in enumerate((('Tinggi plinth di muka',1),('Plinth ke bawah papan, di muka',1),('Plinth ke bawah papan, di dinding',1),('Plinth masuk dari muka kaunter',1),('Aras lantai siap ke garis laser',1))):
    it=item(nm,TP,cr); yy=gy-21-k*20; bubble(it['n'],gx+7,yy,cr); txt(nm,gx+18,yy-2.7,7.8); [field(it['n'],j,gx+152+j*42,yy-7.5,42,15) for j in range(6)]; R[nm]=it
txt('P4, P5: tiada dinding. Untuk "di dinding", ukur di tengah papan.',gx+18,gy-120,7,0,SOFT)
# keratan kaunter A dan semenanjung, tinggi ikut anggaran
def K(ox): return lambda a,h:(ox+a*.215,46+h*.165)
k1=K(72); rc(k1,-70,0,-30,1000,F3,1); rc(k1,0,790,-30,0,F3,.8); rc(k1,0,PF,0,PL,F2,1); rc(k1,0,D,U+14,Cz,F3,1.1); rc(k1,D-14,D+4,U,Cz,F0,1); txt('Keratan kaunter A',k1(0,0)[0],k1(0,1065)[1],8.5,1); txt('Papan konkrit',*k1(130,U+42),7,0,INK); txt('Dinding A',*k1(30,470),7,0,SOFT)
k2=K(400); rc(k2,-200,X1-X0+230,-30,0,F3,.8); w=X1-X0; rc(k2,IN,w-IN,0,PL,F2,1); rc(k2,0,w,U+14,Cz,F3,1.1); rc(k2,-4,14,U,Cz,F0,1); rc(k2,w-14,w+4,U,Cz,F0,1); txt('Keratan semenanjung',k2(-60,0)[0],k2(0,1065)[1],8.5,1); txt('Dapur',*k2(-190,420),7,0,SOFT); txt('Luar',*k2(w+60,420),7,0,SOFT)
dim(k1(PF+110,0),k1(PF+110,PL),ref='Tinggi plinth di muka',s=(24,8)); dim(k1(PF-60,PL),k1(PF-60,U+14),ref='Plinth ke bawah papan, di muka',t=.45); dim(k1(80,PL),k1(80,U+14),ref='Plinth ke bawah papan, di dinding',t=.25); dim(k1(PF,PL+90),k1(D+4,PL+90),ref='Plinth masuk dari muka kaunter',s=(24,16)); dim(k1(D+60,U),k1(D+60,U+14),'Bibir jubin turun dari bawah konkrit',['A','Dalam','Luar'],s=(84,-4))
dim(k2(-4,PL+110),k2(IN,PL+110),ref='Plinth masuk dari muka kaunter',s=(-22,14)); dim(k2(w-IN,PL+110),k2(w+4,PL+110),ref='Plinth masuk dari muka kaunter',s=(22,14))
legend(y); mini((2300,1700,300),[KA,KS]); gb(5); done()

# ---------- 7. Backsplash ----------
y=langkah('Butiran backsplash, hujung dinding dan scribe','Letak pembaris lurus pada plaster di atas jubin, kemudian ukur berapa jubin terkeluar.')
s=.0865; UX=24+(y0+170)*s; VY=350; V0=Cz-70; VT=2480; M=lambda u,v:(UX+u*s,VY+(v-V0)*s*1.12)
rc(M,-y0-170,W,Cz,VT,F0,.8); rc(M,-y0,W,Cz,T,F1,.8); rc(M,-y0-170,-y0,Cz,VT-120,F3,.8); rc(M,-D,X0,Cz-70,Cz,F3,.8); rc(M,X0,X1,Cz-70,Cz,F2,.8); line(M(0,Cz),M(0,VT),1.8); line(M(-y0,ZJ),M(W,ZJ),.4,DK)
[line(M(u,Cz),M(u,T),.4,DK) for u in JX+[-350,-950,-1550]]; bulat(*M(*PILI),3,INK); bulat(*M(*WAY),2.2,INK)
txt('Dinding B',*M(-1100,2250),9,1,BLUE,'c'); txt('Dinding A',*M(2100,2250),9,1,BLUE,'c'); txt('Penjuru',M(0,0)[0],M(0,VT)[1]+4,7,0,SOFT,'c'); tegak('Pintu',*M(-y0-85,1500),7,0,INK); txt('Hujung dinding',M(W,0)[0],M(0,VT)[1]+4,7,0,SOFT,'r'); txt('W1',M(PILI[0],0)[0]+7,M(0,PILI[1])[1]-3,7,1,BLUE); txt('E1',M(WAY[0],0)[0]+5,M(0,1560)[1],7,1,BLUE)
TT=[('T1',-2000),('T2',-1000),('T3',-120),('T4',120),('T5',1650),('T6',2900),('T7',4080)]
for k,u in TT: m=M(u,T); bulat(*m,3.2,RED,.6,white); txt(k,m[0],m[1]+6,8,1,RED,'c')
dim(M(-y0-50,1330),M(-y0+10,1330),'Sela atau tindih jubin dengan bingkai pintu',['Atas','Bawah'],s=(74,0)); dim(M(-35,1330),M(35,1330),'Grout bucu: lebar',crit=0,s=(44,0))
ty=333; txt('Ukur pada titik T1 hingga T7 (mm)',20,ty,9.5,1); [txt(t_[0],218+k*56+28,ty,8,1,RED,'c') for k,t_ in enumerate(TT)]
for k,(nm,cr) in enumerate((('Jubin terkeluar dari plaster',1),('Atas jubin ke garis laser',1),('Plaster ke garis tegak laser, atas jubin',1),('Plaster ke garis tegak laser, siling',1),('Lereng plaster atas jubin: tinggi',0))):
    it=item(nm,[t_[0] for t_ in TT],cr); yy=ty-15-k*17.5; bubble(it['n'],28,yy,cr); txt(nm,40,yy-2.6,7.8); [field(it['n'],j,218+j*56,yy-7.5,56,15) for j in range(7)]
# hujung dinding A, pandangan depan seperti gambar
hx,hy=62,44; txt('Hujung dinding A, pandangan depan',20,226,8.5,1); poly([(hx+10,hy+84),(hx+66,hy+84),(hx+66,hy+162),(hx+10,hy+162)],F0,1); poly([(hx,hy),(hx+76,hy),(hx+76,hy+78),(hx,hy+78)],F2,1.1); poly([(hx,hy+78),(hx+76,hy+78),(hx+66,hy+84),(hx+10,hy+84)],F1,.8); txt('Plaster',hx+38,hy+106,7,0,SOFT,'c'); txt('Jubin',hx+38,hy+52,7,0,SOFT,'c')
dim((hx+10,hy+132),(hx+66,hy+132),'Tebal hujung dinding, plaster',['Atas','Bawah'],s=(82,8)); dim((hx,hy+24),(hx+76,hy+24),'Tebal hujung dinding, termasuk jubin',['Atas','Bawah'],s=(82,-10)); dim((hx,hy+92),(hx+10,hy+92),'Jubin terkeluar di hujung dinding',['Dapur','Luar','Muka'],s=(118,4))
# tiga cara kabinet atas duduk
yb,yt,yj=44,168,112
def sek(x,jd,n_,cara):
    kotak(f'cara_{cara}',x,214); txt(jd,x+14,216,8,1); X_=x+20; poly([(x+4,yb),(X_,yb),(X_,yt+30),(x+4,yt+30)],F3,.9); poly([(X_,yb),(X_+9,yb),(X_+9,yj),(X_,yj)],DK,.8); poly([(X_,yj),(X_+9,yj),(X_,yj+6)],F0,.6); perenggan(n_,x+4,34,104,6.6,SOFT); return X_
a=sek(268,'1. Di atas jubin','Tak perlu scribe.',1); poly([(a,yj+14),(a+62,yj+14),(a+62,yt+24),(a,yt+24)],F1,1); txt('Kabinet',a+31,yj+44,7,0,INK,'c')
a=sek(378,'2. Tindih, scribe','Panel tepi ditakuk ikut jubin.',2); yc=yj-36; poly([(a,yj+8),(a+11,yj+8),(a+11,yc),(a+62,yc),(a+62,yt+24),(a,yt+24)],F1,1); txt('Kabinet',a+34,yj+24,7,0,INK,'c')
a=sek(488,'3. Tindih, tak scribe','Kabinet tergantung renggang.',3); poly([(a,yj+6),(a+9,yj),(a+9,yt+24),(a,yt+24)],PINK,0); poly([(a+9,yc),(a+71,yc),(a+71,yt+24),(a+9,yt+24)],F1,1); txt('Kabinet',a+40,yj+24,7,0,INK,'c')
it=item('Rancangan: atas kaunter ke bawah kabinet atas'); yy=legend(y,['aj','js']); txt(f"Nombor {it['n']}:",628,yy-9,7.8,1); field(it['n'],0,680,yy-13,60,15)
mini((5200,700,165),[DA,DB]); gb(6); done()

# ---------- 8. Poin ----------
langkah('Poin air, api dan buangan',''); y=Hh-40
txt('Dinding A',20,y-9,9,1,BLUE); txt('Hijau = tempat mula ukur.',78,y-9,7.8,1,GRN); txt('Ukur ke sisi poin, bukan ke tengah.',186,y-9,7.8); c.setFillColor(YEL); c.rect(328,y-12,3,10,stroke=0,fill=1); txt('= kritikal',334,y-9,7.8)
s=.0595; M=lambda u,v:(22+u*s,y-KH+4+v*s); VT=2430
rc(M,0,W,0,VT,F0,.8); rc(M,0,W,0,T,F1,.6); rc(M,0,XG,PL,U,F2,.4,DK); rc(M,0,X0+IN,0,PL,F3,.6); rc(M,2411,2824,650,U,F2,.8); rc(M,0,X0,U,Cz,F3,.8); rc(M,X0,X1,U,Cz,F2,.8); rc(M,X0+IN,X1-IN,0,PL,F2,.6); rc(M,TRAP-40,TRAP+40,400,650,F0,.8); line(M(TRAP+40,520),M(PAIP[0],520),2.4,DK); line(M(PAIP[0],520),M(PAIP[0],PL),2.4,DK); bulat(*M(*INJ),2.4,INK); line(M(TAP,Cz),M(TAP,Cz+300),2); bulat(*M(*PILI),2.8,INK); line(M(*WAY),M(WAY[0],1330),1); rc(M,70,330,Cz,Cz+500,F0,.6,SOFT,dash=([2,2],0))
G=lambda a,b: line(M(*a),M(*b),3.2,GRN); G((0,Cz),(0,VT)); G((0,T),(W,T)); G((0,U),(2411,U)); G((2824,U),(X0,U)); G((2411,650),(2411,U)); G((2824,650),(2824,U))
for k,u,v in(('W1',1090,2210),('E1',1680,1450),('W2',2890,1130),('W3',2280,360),('W4',2640,240),('W5',3110,330),('E2',560,1130)): tag(k,*M(u,v))
[txt(('•  ' if k else '')+l,290,y-34-k*13,7.8,k==0,GRN if k else INK) for k,l in enumerate(('Rujukan','Dinding B','Atas jubin','Bawah papan kaunter','Tepi mangkuk sinki','Dinding A'))]
kad((2,0),'W1','Pili air atas','bulat','l','Dinding B','b','Atas jubin',['Dia','Unjur'],tinggi=24); kad((3,0),'E1','Wayar keluar jubin (untuk apa?)','bulat','l','Dinding B','t','Atas jubin',['Dia'],tinggi=18)
kad((0,1),'W2','Paip sinki','bulat','l','Tepi kiri sinki','t','Dinding A',['Dia','Tinggi'],nota='Pandangan dari atas',tinggi=24); kad((1,1),'W3','Injap air','bulat','l','Tepi kiri mangkuk','t','Bawah papan',['Dia','Unjur'],tinggi=24); kad((2,1),'W4','Perangkap buangan','paip','l','Tepi kiri mangkuk','t','Bawah papan',['Dia','Ke dinding'],jauh=1,lebar=20,tinggi=52,nota='Hingga hujung bawah'); kad((3,1),'W5','Paip buangan masuk plinth','bulat','l','Tepi kanan mangkuk','t','Dinding A',['Dia paip','Dia soket','T soket'],nota='Pandangan dari atas',tinggi=28)
kosong((0,2),'E2','Soket dispenser air',1,'Terlindung di belakang dispenser. Alih, kemudian tulis rujukan paling dekat.'); kosong((1,2),'H1','Hob dan hood',1,'Tak ada dalam gambar. Tanya pelanggan sama ada perlu, dan di mana.'); kosong((2,2),'X1','Poin lain',namakan=1); kosong((3,2),'X2','Poin lain',namakan=1); done()

# ---------- 9. Sinki dan alat ----------
y=langkah('Keratan sinki dan saiz alat','Ukur mangkuk sinki dan paip bawahnya, kemudian ambil saiz setiap alat yang akan masuk dalam kabinet.')
s=.42; M=lambda a,h:(100+a*s,60+h*s); rc(M,-90,0,-60,1140,F3,1); rc(M,-90,1150,-60,0,F3,1); rc(M,0,14,PL,1140,F1,.7); rc(M,0,PF,0,PL,F2,1); rc(M,0,D-12,U+14,Cz-10,F3,1.1); rc(M,0,D,Cz-10,Cz,F0,.9); rc(M,D-12,D,U,Cz,F0,.9)
rc(M,SK[2],SK[3],645,Cz,F0,1); rc(M,SK[2]+8,SK[3]-8,655,Cz+2,F1,0); poly([M(30,Cz),M(30,1120),M(200,1120),M(200,1070)],None,3,close=0); rc(M,215,295,400,645,F0,1); poly([M(255,520),M(200,520),M(200,PL)],None,6,DK,close=0); rc(M,145,255,PL,PL+130,F0,1); line(M(14,378),M(70,378),4,DK); tag('W3',*M(75,335)); tag('W4',*M(350,470)); tag('W5',*M(310,130)); tag('W2',*M(110,960))
txt('Mangkuk sinki',*M(250,745),7.5,0,SOFT,'c'); txt('Plinth',*M(400,20),7,0,INK); txt('Dinding A',M(-45,0)[0],M(0,1155)[1],9,1,BLUE,'c')
dim(M(480,645),M(480,Cz),'Dalam mangkuk sinki dari atas kaunter',s=(70,-30),ext=(M(SK[3],645),M(480,Cz))); dim(M(SK[2],690),M(SK[3],690),'Mangkuk sinki dari bawah',['P','D'],crit=1,t=.5,s=(112,-60)); dim(M(D+70,U),M(D+70,Cz),ref='tk',s=(24,0)); dim(M(14,900),M(D,900),ref='dA',t=.75)
dim(M(330,PL),M(330,400),'Atas plinth ke hujung bawah perangkap',s=(90,0),ext=(M(330,PL),M(295,400)))
ax,ay=425,470; txt('Saiz alat dan barang',ax,ay+24,10,1)
for k,(nm,pt,cr) in enumerate((('Dispenser air',['L','T','D'],1),('Peti ais',['L','T','D'],1),('Ruang udara peti ais',['Atas','Tepi','Blkg'],0),('Alat atas kaunter (air fryer)',['L','T','D'],0),('Jubin backsplash (sekeping)',['P','L'],0),('Laluan paling sempit bawa masuk',['Lebar','Tinggi'],1))):
    it=item(nm,pt,cr); yy=ay-k*43; bubble(it['n'],ax+7,yy,cr); txt(nm,ax+19,yy-2.7,8); [field(it['n'],j,ax+19+j*52,yy-28,48,14,cp) for j,cp in enumerate(pt)]
legend(y,['tk','dA']); mini((2600,1500,270),[[(2300,0),(2990,0),(2990,D),(2300,D)]]); gb(7); done()

# ---------- 10. Semakan ----------
langkah('Semakan sebelum balik',''); n=lambda k:R[k]['n']
chk=semakan(['Guna bacaan paling kecil bila satu ukuran ada beberapa kotak. Ambil gambar pita ukur pada setiap ukuran kuning.',f"Semak siku: nombor {n('sk')} patut sama dengan punca kuasa dua (nombor {n('kA')}² + nombor {n('kD')}²). Kalau lain, bucu kaunter tak 90 darjah."])
done(); lukis.c.save(); print(len(chk),'baris,',sum(len(i['parts']) for i in chk),'kotak')
