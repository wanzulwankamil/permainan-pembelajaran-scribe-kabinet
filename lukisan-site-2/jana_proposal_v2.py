"""Proposal kabinet dapur 2, versi 2 (menara alat). Guna model dan ukuran site dari jana_ukuran.py."""
import textwrap
from jana_ukuran import *
OAK,OAK2,WHT,WHT2,BLK='#dcbd92','#c7a677','#f6f2e9','#e2dccf','#2b2b2b'
WB,WT,WDp=1580,2380,363          # bawah/atas wall cabinet, muka depan dari plaster (25 jubin + 320 + 18)
BF,BH0,BH1=568,80,750            # muka depan base dari plaster, bawah/atas pintu
# --- modul: (kod, mula, tamat) ---
SB_=[('B1',2641,3241),('B2',2041,2641),('B3',1111,2041),('B4',618,983)]
HB_=[('B5',705,1155),('B6',1155,1605),('B7',1733,2183),('B8',2183,2633),('B9',2633,3083)]   # B6 = tong gas bawah dapur gas
SW_=[('W3',415,1065)]
TW=(2250,3360); C2=(2268,2974); C1=(2992,3342); TWd=425; SHF=1190   # menara alat T3 atas meja, rak oven
LC=(130,200,340)                     # satu pembahagian laci untuk semua
HW_=[('W4',30,700),('W5',704,1604),('W6',1608,2408),('W7',2408,3208)]
TP0,TP1=3234,3252; T1=(3252,4202); T2=(4202,4352); TF=618; TB=1860
FRG=T1[0]+15

def box(v,u0,u1,w0,w1,h0,h1,f='#fff',g='#ddd',cls='m'):
    if v.n=='A':
        if u1<1680: v.U(u1,w0,w1,h0,h1,fill=g,cls=cls)
        if u0>1680: v.U(u0,w0,w1,h0,h1,fill=g,cls=cls)
        if h1<EYE: v.P(h1,u0,u1,w0,w1,fill=g,cls=cls)
        v.W(w1,u0,u1,h0,h1,fill=f,cls=cls)
    else:
        if w1<2357: v.W(w1,u0,u1,h0,h1,fill=g,cls=cls)
        if w0>2357: v.W(w0,u0,u1,h0,h1,fill=g,cls=cls)
        if h1<EYE: v.P(h1,u0,u1,w0,w1,fill=g,cls=cls)
        if h0>EYE: v.P(h0,u0,u1,w0,w1,fill=g,cls=cls)
        v.U(u1,w0,w1,h0,h1,fill=f,cls=cls)
def pan(v,pl,d,a0,a1,h0,h1,f=OAK,hd='top',grain=True):
    """Satu muka pintu/laci. pl 'S' = dinding sinki, 'K' = dinding dapur gas."""
    q=(lambda a0,a1,h0,h1,**k:v.W(d,a0,a1,h0,h1,**k)) if pl=='S' else (lambda a0,a1,h0,h1,**k:v.U(d,a0,a1,h0,h1,**k))
    p=(lambda a,h:(a,d,h)) if pl=='S' else (lambda a,h:(d,a,h))
    q(a0+1.5,a1-1.5,h0+1.5,h1-1.5,fill=f,cls='n')
    if grain and f==OAK:
        for k in (.17,.36,.61,.83):
            a=a0+(a1-a0)*k; v.line(p(a,h0+8),p(a+9*(-1)**int(k*10),(h0+h1)/2),p(a,h1-8),cls='wd')
    if hd=='top': q(a0+1.5,a1-1.5,h1-16,h1-1,fill=BLK,cls='x')
    if hd=='bot': q(a0+1.5,a1-1.5,h0+1,h0+15,fill=BLK,cls='x')
    if hd in('l','r'):
        a=a0+22 if hd=='l' else a1-34; q(a,a+12,(h0+h1)/2-110,(h0+h1)/2+110,fill=BLK,cls='x')
def laci(v,pl,a0,a1,hs):
    h=BH1
    for t in hs: pan(v,pl,BF,a0,a1,h-t,h); h-=t
def base_sinki(v):
    v.W(BF-2,568,618,PL,SB-6,fill=OAK2,cls='n'); v.W(BF-2,618,UE-LEG,PL,SB-8,fill='#4a4036',cls='n')
    for k,a,b in SB_[:2]: laci(v,'S',a,b,LC)
    k,a,b=SB_[2]; m=(a+b)/2; pan(v,'S',BF,a,m,BH0,BH1); pan(v,'S',BF,m,b,BH0,BH1)
    k,a,b=SB_[3]; pan(v,'S',BF,a,b,BH0,BH1)
    v.W(BF,983,1111,BH0,SB-6,fill=OAK2,cls='n'); v.W(BF,3241,3258,BH0,SB-6,fill=OAK2,cls='n')
def base_gas(v):
    v.U(BF-2,568,WE-LEGK,PL,SB-8,fill='#4a4036',cls='n')
    v.U(BF,568,705,BH0,SB-6,fill=OAK2,cls='n'); v.U(BF,1605,1733,BH0,SB-6,fill=OAK2,cls='n'); v.U(BF,3083,3124,BH0,SB-6,fill=OAK2,cls='n')
    laci(v,'K',705,1155,LC)
    pan(v,'K',BF,1155,1605,BH0,BH1)
    v.U(BF,1163,1597,95,155,fill=BLK,cls='x')
    for i in range(1,12): v.line((BF,1163+i*36,97),(BF,1163+i*36,153),cls='j')
    laci(v,'K',1733,2183,LC); laci(v,'K',2183,2633,LC); laci(v,'K',2633,3083,LC)
def wall_sinki(v):
    for k,a,b in SW_:
        box(v,a,b,T,WDp,WB,WT,WHT,WHT2); m=(a+b)/2
        pan(v,'S',WDp,a,m,WB,WT,WHT,'bot'); pan(v,'S',WDp,m,b,WB,WT,WHT,'bot')
def wall_gas(v):
    order=HW_ if v.n=='A' else HW_[::-1]
    for k,a,b in order:
        h0=1800 if k in('W6','W7') else (WB+45 if k=='W5' else WB)
        box(v,0,WDp,a,b,h0,WT,WHT,WHT2)
        if k=='W4': v.U(WDp,a,383,h0,WT,fill=WHT2,cls='n'); pan(v,'K',WDp,383,b,h0,WT,WHT,'bot')
        else: m=(a+b)/2; pan(v,'K',WDp,a,m,h0,WT,WHT,'bot'); pan(v,'K',WDp,m,b,h0,WT,WHT,'bot')
        if k=='W5': box(v,0,500,a,b,WB,WB+45,'#3a3a3a','#555')
def menara(v):
    """T3: menara alat atas meja. Kiri dispenser, kanan oven di atas rice cooker."""
    if v.n!='A': return
    D='#c49c69'; F=TWd
    def ruang(a,b,h0,h1):
        v.W(T,a,b,h0,h1,fill=D,cls='n'); v.U(b,T,F,h0,h1,fill='#b48a58',cls='n'); v.P(h0,a,b,T,F,fill='#d3ad7b',cls='n')
    box(v,*TW,T,F+18,WB,WT,WHT,WHT2)
    for i in range(3): a=TW[0]+370*i; pan(v,'S',F+18,a,a+370,WB,WT,WHT,'bot')
    ruang(*C1,TOP,WB); ruang(*C2,TOP,SHF); ruang(*C2,SHF+18,WB)
    v.W(T+3,*SL[:2],SL[2],SL[3],fill='#ddd',cls='n'); v.W(T+3,2300,2470,1500,1575,fill='#ddd',cls='n')
    a=2341; box(v,a,a+560,95,415,SHF+26,SHF+298,'#2f2f2f','#555'); v.W(415,a+140,a+535,SHF+55,SHF+268,fill='#6a6a6a',cls='n')
    for h in (1265,1335,1405): v.circ((a+70,415,h),20,1,fill='#999',cls='n')
    v.W(420,C2[0]+8,C2[1]-8,TOP+4,TOP+22,fill=OAK2,cls='n'); box(v,2491,2751,40,420,TOP+22,TOP+262,'#fff','#e9e9e9'); v.W(421,2565,2680,TOP+80,TOP+150,fill='#555',cls='n')
    u0,u1=3012,3322; box(v,u0,u1,45,F,TOP+5,TOP+490,'#2f2f2f','#555')
    for q in ((TW[0],C2[0]),(C2[1],C1[0]),(C1[1],TW[1])): v.W(F,*q,TOP,WB,fill=OAK,cls='n')
    v.W(F,*C2,SHF,SHF+18,fill=OAK,cls='n'); v.U(TW[0],T,F,TOP,WB,fill=OAK2)
    box(v,u0,u1,F,515,TOP+5,TOP+490,'#2f2f2f','#555'); v.W(515,3035,3297,TOP+60,TOP+280,fill='#777',cls='n')
    for u in (3085,3166,3247): v.W(516,u-15,u+15,TOP+240,TOP+290,fill='#eee',cls='n')
    v.line((C2[0]+10,F-20,WB-5),(C2[1]-10,F-20,WB-5),cls='led'); v.line((C1[0]+10,F-20,WB-5),(C1[1]-10,F-20,WB-5),cls='led')
def rel_dinding(v):
    """Rel hitam untuk pisau, senduk dan papan di ruang penyediaan."""
    v.tube([(400,60,1385),(1040,60,1385)],7,BLK)
    for u,L in ((470,190),(530,170),(590,200),(655,160)): v.tube([(u,66,1380),(u,66,1380-L)],5,'#999'); v.circ((u,68,1380-L-20),26,1,fill='#bbb',cls='n')
    for u,L in ((770,150),(820,170),(870,140)): v.W(66,u-13,u+13,1380-L,1385,fill='#ccc',cls='n'); v.W(67,u-11,u+11,1385-60,1390,fill=BLK,cls='x')
def tall(v):
    if v.n=='A': return
    box(v,0,TF,*T2,PL,WT,OAK,OAK2); pan(v,'K',TF,*T2,80,WT-2,OAK,None); v.U(TF-20,*T2,0,75,fill='#4a4036',cls='n')
    v.U(4,*T1,0,TB,fill='#cfc8bb',cls='n'); v.W(T2[0],0,TF,0,TB,fill=OAK2,cls='n')
    L,P,Q=PETI; f0,f1=FRG,FRG+L; v.W(f0,60,650,25,Q,fill='#3b3b3b'); v.U(700,f0,f1,40,Q,fill='#2f2f2f'); v.P(Q,60,700,f0,f1,fill='#444',cls='n') if Q<EYE else None
    v.U(701,f0+405,f0+420,40,Q,fill='#888',cls='n'); v.U(690,f0+20,f1-20,0,40,fill='#777',cls='n')
    v.P(TB,0,TF,*T1,fill=OAK2,cls='n'); m=sum(T1)/2; pan(v,'K',TF,T1[0],m,TB,WT,OAK,'bot'); pan(v,'K',TF,m,T1[1],TB,WT,OAK,'bot')
    v.W(TP0,0,TF+32,0,WT,fill=OAK); v.U(TF+32,TP0,TP1,0,WT,fill=OAK2)
def led(v):
    v.line((420,T+4,WB-6),(1060,T+4,WB-6),cls='led'); v.line((T+4,30,WB-6),(T+4,700,WB-6),cls='led')
def propA():
    v=V('A'); lantai(v); lampu(v); v.U(UL,0,2650,0,H); v.U(UL,0,2650,0,100,cls='n'); dinding_sinki(v)
    v.U(DU1-50,0,730,8,DH-60,fill='#dcdcdc'); v.poly([(DU1-50,730,8),(DU1-10,730,8),(DU1-10,730,DH-60),(DU1-50,730,DH-60)],'#bbb','n')
    dinding_gas(v); v.line((0,0,TILE),(0,0,H),cls='m'); led(v)
    wall_sinki(v); rel_dinding(v); wall_gas(v); bawah(v); base_sinki(v); base_gas(v); meja(v); v.P(TOP+14,760,1160,230,500,fill='#cfa36a',cls='n'); menara(v); return v
def propB():
    v=V('B'); lantai(v); lampu(v); dinding_gas(v); dinding_sinki(v); v.line((T,T,TOP),(T,T,TILE),cls='m')
    v.W(WR,0,2900,0,H); v.W(WR-12,TF,2900,0,100,cls='n'); v.W(WR-50,0,2900,HB,HB+80); v.poly([(0,WR-50,HB),(0,WR,HB),(2900,WR,HB),(2900,WR-50,HB)],'#ccc')
    led(v); tall(v); wall_sinki(v); rel_dinding(v); wall_gas(v); bawah(v); base_sinki(v); base_gas(v); meja(v); v.P(TOP+14,760,1160,230,500,fill='#cfa36a',cls='n')
    for w,h,f in ((1665,250,'#d9a441'),(1735,210,'#5b7f3a'),(1800,180,'#8a3b2a')): v.tube([(130,w,TOP),(130,w,TOP+h)],27,f)
    for w in (2330,2620): v.circ((330,w,TOP+6),118,2,fill='#fff',cls='n'); v.circ((330,w,TOP+7),78,2,cls='j')
    return v

# ================= KOMEN =================
def tag(v,p,k):
    x,y=v.scr(v.cam(p)); w=19 if len(k)>1 else 15
    v.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w}" fill="#0b5cad" stroke="#fff" stroke-width="2"/><text class="tg" x="{x:.1f}" y="{y+6:.1f}" text-anchor="middle">{k}</text>')
def nota_(v,side,y,k,tajuk,isi,p):
    """Kotak komen di tepi lukisan dengan garis penunjuk ke p (titik 3D)."""
    x=-425 if side=='L' else 1512; W=353; ln=textwrap.wrap(isi,33); h=38+25*len(ln)
    tx,ty=v.scr(v.cam(p)); ex=x+W if side=='L' else x
    v.o.append(f'<path class="ldr" d="M{ex} {y+20}L{tx:.1f} {ty:.1f}"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="5" fill="#0b5cad" stroke="#fff" stroke-width="1.5"/>')
    v.o.append(f'<rect x="{x}" y="{y}" width="{W}" height="{h}" rx="6" fill="#f3f8fd" stroke="#0b5cad" stroke-width="1.4"/><text class="kt" x="{x+10}" y="{y+25}">{k+" " if k else ""}{tajuk}</text>'+''.join(f'<text class="ki" x="{x+10}" y="{y+50+25*i}">{t}</text>' for i,t in enumerate(ln)))
    return y+h+15
def komen(v,side,y0,rows):
    """Susun kotak ikut tinggi sasaran supaya garisan tak bersilang."""
    rows=sorted(rows,key=lambda r:v.scr(v.cam(r[3]))[1]); H_=[53+25*len(textwrap.wrap(r[2],33)) for r in rows]
    ys=[]; y=y0
    for r,h in zip(rows,H_): y=max(y,v.scr(v.cam(r[3]))[1]-45); ys.append(y); y+=h
    end=1782
    for k in range(len(rows)-1,-1,-1): ys[k]=min(ys[k],end-H_[k]); end=ys[k]
    if ys[0]<y0-1: print('PERINGATAN komen terlalu banyak',v.n,side,ys[0])
    for r,y in zip(rows,ys): nota_(v,side,round(y),*r)

def kA():
    v=propA(); m=lambda a,b:(a+b)/2
    komen(v,'L',412,[
     ('T3','Menara alat','Semua alat elektrik satu tempat. Dari pintu nampak panel oak, bukan wayar dan barang.',(2800,TWd,2150)),
     ('','Oven naik ke atas','Tapak oven 1208 dari lantai, bawah paras bahu. Selamat angkat dulang panas.',(2640,415,1330)),
     ('','Dispenser','Bawah soket sedia ada. Ruang 230 di atasnya untuk isi air.',(3166,516,1060)),
     ('','Rice cooker atas dulang tarik','Tarik keluar masa memasak, wap lepas ke depan. Tolak masuk bila siap.',(2620,421,940)),
     ('B1','Laci minuman','Sudu, mug, tumbler. Terus bawah dispenser.',(2955,BF,470)),
     ('B2','Laci beras + pinggan','Tong beras betul-betul bawah rice cooker.',(2355,BF,250))])
    komen(v,'R',412,[
     ('W3','Rak pengering pinggan','Basuh, angkat, simpan. Dulang titis di bawah.',(720,WDp,1950)),
     ('','Rel hitam','Pisau, senduk dan gunting capai tangan. Laci tak perlu dibuka masa memotong.',(870,66,1330)),
     ('','RUANG PENYEDIAAN UTAMA','Antara sinki dan dapur gas, kosong sepenuhnya. Basuh, potong, masuk kuali.',(900,400,TOP+15)),
     ('B4','Korner bawah','Multi cooker, periuk kenduri, besen.',(800,BF,520)),
     ('B3','Sinki + tong sampah','Sisa potong terus buang, selangkah sahaja.',(1330,BF,330)),
     ('','Garisan laci selari','Semua unit laci 130 / 200 / 340, jadi garis hitam sama aras.',(BF,1100,420))])
    tag(v,(720,WDp,1700),'W3'); tag(v,(WDp,540,1700),'W4'); tag(v,(2805,TWd,1960),'T3')
    for k,a,b in SB_: tag(v,(m(a,b),BF,685 if k in('B1','B2') else 640),k)
    return v
def kB():
    v=propB(); m=lambda a,b:(a+b)/2
    komen(v,'L',412,[
     ('W5','Hood 900','Lebar sama dengan B5 + B6. Tengah hood satu garisan dengan dapur gas. Soket tersorok dalam kabinet.',(WDp,1250,2150)),
     ('W4','Korner atas','Barang ringan yang jarang guna.',(WDp,500,2000)),
     ('','RUANG PENYEDIAAN UTAMA','Bucu kosong. Tiada alat elektrik di sini lagi.',(700,330,TOP+15)),
     ('B5','Laci periuk harian','Muka atas palsu sebab badan dapur gas.',(BF,900,560)),
     ('B6','Tong gas','Bawah dapur gas, tempat sama macam sekarang. Hos pendek. Gril angin di bawah, celah di atas. Kepala gas terus nampak bila buka pintu.',(BF,1380,300))])
    komen(v,'R',412,[
     ('W6 W7','Atas tingkap','Tupperware dan makanan kering. Semua ringan.',(WDp,2900,2200)),
     ('T1','Rumah peti sejuk','Panel oak sama dengan menara alat. Dua hujung dapur nampak seimbang.',(TF,3900,2150)),
     ('T2','Slim 150','Penyapu dan dulang. Pintu tekan-buka tanpa handle, nampak macam panel sahaja.',(TF,4277,1500)),
     ('','Meja hidang 1.7 m','Letak barang dari peti, hidang lauk, guna blender. Dekat meja makan.',(330,2620,TOP+8)),
     ('B7','Laci rempah','Rempah, tin, minyak berdiri. Sebelah dapur gas.',(BF,1972,560)),
     ('B8','Laci periuk besar','Periuk besar, mangkuk adunan.',(BF,2422,420)),
     ('B9','Laci blender','Blender dan food processor di bawah, dekat soket baru.',(BF,2872,250))])
    for k,a,b in HW_: tag(v,(WDp,m(a,b) if k!='W4' else 540,1930 if k in('W6','W7') else 1750),k)
    for k,a,b in HB_: tag(v,(BF,m(a,b),685 if k!='B6' else 560),k)
    tag(v,(TF,m(*T1),2000),'T1'); tag(v,(TF,m(*T2),1900),'T2')
    return v

# ================= ELEVATION DALAM =================
class E2(Elev): K=1440/4470; HT=2560
def isi(e,a,b,h0,h1,txt,fs=15,cls='it',col='#222'):
    (x0,y0),(x1,y1)=[tuple(map(float,z.split(','))) for z in e.q([(a,h1),(b,h0)]).split()]; x0,x1=sorted((x0,x1)); w=x1-x0
    ln=[]
    for part in txt.split('|'): ln+=textwrap.wrap(part,max(5,int(w/(fs*.53))))
    H_=fs*1.18; y=(y0+y1)/2-(len(ln)-1)*H_/2+fs*.35
    if len(ln)*H_>abs(y1-y0)+3: print('TEKS PENUH',txt)
    e.o.append(''.join(f'<text class="{cls}" font-size="{fs}" x="{(x0+x1)/2:.1f}" y="{y+i*H_:.1f}" text-anchor="middle" fill="{col}">{t}</text>' for i,t in enumerate(ln)))
def modul(e,k,a,b,h0,h1,rows,col):
    """rows: (tinggi, teks) dari atas ke bawah."""
    e.R(a,b,h0,h1,fill=col); s=sum(r[0] for r in rows); h=h1
    for i,(t,x) in enumerate(rows):
        t=t*(h1-h0)/s
        if i: e.line((a,h),(b,h),cls='n')
        isi(e,a,b,h-t,h,x); h-=t
def kod(e,k,a,b,h):
    x,y=map(float,e.q([((a+b)/2,h)]).split(',')); e.o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#0b5cad"/><text class="tg" font-size="14" x="{x}" y="{y+5}" text-anchor="middle">{k}</text>')
def rantai(d,h,pts):
    for a,b in zip(pts,pts[1:]):
        if abs(b-a)>40: d((a,h),(b,h),str(abs(b-a)),fs=17,calc=True)
def alat(e,a,b,h0,h1,t): e.R(a,b,h0,h1,fill='#4a4a4a',cls='n'); isi(e,a,b,h0,h1,t,col='#fff')
def eA():
    e=E2(lambda u:4330-u,45); d=D2(e); L1,L2='#f3e4cc','#fbf8f1'
    e.line((4300,0),(0,0),(0,2540),cls='m'); jubin(e,WU1-TR,UE,TOP,TILE); jubin(e,T,WU0+TR,TOP,TILE)
    e.R(WU0,WU1,WH0,WH1,fill='#e6edf2'); e.line((1660,WH0),(1660,WH1),cls='n'); isi(e,WU0,WU1,1500,1800,'Tingkap kekal',fs=17)
    e.R(DU0,DU1,0,DH,fill='#eee'); isi(e,DU0,DU1,900,1200,'Pintu',fs=17); e.R(DU,UE,SB,TOP); e.R(DU-SET,UE-LEG,0,PL,fill='#ddd'); e.R(UE-LEG,UE,0,SB); e.R(T,DU,0,TOP,fill='#c9c9c9'); isi(e,T,DU,200,700,'Meja dapur gas (hujung)')
    for i,t in enumerate((((1,'Stok plastik'),(1,'Bekas snek'),(1,'Tumbler')),((1,'Mangkuk tamu'),(1,'Biskut, bijirin'),(1,'Mug tamu')),((1,'Stok kopi'),(1,'Teh, gula'),(1,'Cawan, gelas')))): modul(e,'T3',TW[0]+370*i,TW[0]+370*(i+1),WB,WT,t,L2)
    e.R(*TW,TOP,WB,fill='#cfae80'); e.R(*C1,TOP,WB,fill='#efe0c8',cls='n'); e.R(*C2,TOP,SHF,fill='#efe0c8',cls='n'); e.R(*C2,SHF+18,WB,fill='#efe0c8',cls='n')
    modul(e,'W3',415,1065,WB,WT,((1,'Pinggan tamu'),(2,'Rak pengering 2 tingkat|Pinggan, gelas, mangkuk|Dulang titis di bawah')),L2)
    e.R(0,WDp,WB,WT,fill='#e8e2d4'); isi(e,0,WDp,WB,WT,'W4 (muka 6)')
    modul(e,'B1',2641,3241,BH0,BH1,((130,'Sudu, uncang, kopi'),(200,'Mug, cawan harian'),(340,'Botol air, tumbler, jag')),L1)
    modul(e,'B2',2041,2641,BH0,BH1,((130,'Kutleri'),(200,'Pinggan, mangkuk harian'),(340,'Tong beras 10 kg')),L1)
    modul(e,'B3',1111,2041,BH0,BH1,((200,'Mangkuk sinki + paip'),(470,'Tong sampah 2 × 15 L   |   Pencuci, span, plastik sampah')),L1)
    modul(e,'B4',618,983,BH0,BH1,((270,'Besen, kuali besar'),(400,'Multi cooker, periuk kenduri')),L1)
    e.R(983,1111,BH0,SB-6,fill='#cfae80',cls='n')
    for q in (SL,SR): e.R(*q,fill='#999',cls='n')
    alat(e,3012,3322,TOP,TOP+490,'Dispenser 310 × 470 × 490'); alat(e,2341,2901,SHF+18,SHF+298,'Oven 560 × 320 × 280'); alat(e,2491,2751,TOP+22,TOP+262,'Rice cooker 260×380×240'); e.R(2300,2470,1500,1575,fill='#fff',cls='h')
    e.R(400,1040,1380,1392,fill='#222',cls='x'); isi(e,60,1040,960,1200,'RUANG PENYEDIAAN|KOSONG',fs=17,col='#167a35'); d((2620,SHF+18),(2620,WB),'',calc=True) if 0 else None
    d((2215,TOP),(2215,SHF),'330',fs=15,calc=True); d((2215,SHF+18),(2215,WB),'372',fs=15,calc=True); d((2110,0),(2110,SHF+18),'1208',fs=15,calc=True,t=.93)
    rantai(d,2440,TW[::-1]); rantai(d,2440,(1065,415)); rantai(d,-85,(3241,2641,2041,1111,983,618))
    d((-70,WB),(-70,WT),'800',fs=17,calc=True); d((-70,TOP),(-70,WB),'720',fs=17,calc=True); d((-70,0),(-70,TOP),'860',fs=17)
    kod(e,'T3',*TW,WT)
    for k,a,b in SW_: kod(e,k,a,b,WT)
    for k,a,b in SB_: kod(e,k,a,b,BH1+8)
    return e
def eB():
    e=E2(lambda w:w+60,45); d=D2(e); L1,L2='#f3e4cc','#fbf8f1'
    e.line((0,2540),(0,0),(WR,0),(WR,2540),cls='m'); jubin(e,T,KW0,TOP,TILE); jubin(e,KW0,WE,TOP,KH0); e.R(KW0,KW1,KH0,KH1,fill='#e6edf2'); isi(e,KW0,KW1,KH0,KH1,'Tingkap kekal',fs=17)
    e.R(DW,WE,SB,TOP); e.R(DW-SET,WE-LEGK,0,PL,fill='#ddd'); e.R(WE-LEGK,WE,0,SB); e.R(T,DW,0,TOP,fill='#c9c9c9'); isi(e,T,DW,200,700,'Meja sinki (hujung)'); e.R(WR-50,WR,HB,HB+80,fill='#ccc')
    modul(e,'W4',30,700,WB,WT,((1,'Bakul, dulang'),(1,'Bekas kuih'),(1,'Bekas ringan')),L2)
    modul(e,'W5',704,1604,WB+45,WT,((1,'Saluran hood'),(1,'Soket hood di sini'),(1,'Badan hood')),L2); e.R(704,1604,WB,WB+45,fill='#3a3a3a')
    e.R(*SOK,fill='#999',cls='n') if 0 else None
    modul(e,'W6',1608,2408,1800,WT,((1,'Tupperware besar'),(1,'Tupperware harian + penutup')),L2); modul(e,'W7',2408,3208,1800,WT,((1,'Stok tisu, balang kosong'),(1,'Mi, pasta, tepung, bijirin')),L2)
    modul(e,'B5',705,1155,BH0,BH1,((130,'Muka palsu'),(200,'Kuali leper'),(340,'Periuk harian')),L1)
    modul(e,'B6',1155,1605,BH0,BH1,((1,'TONG GAS|Terus atas tapak batu|Gril bawah, celah atas'),),'#e3efe9')
    modul(e,'B7',1733,2183,BH0,BH1,((130,'Rempah berlabel'),(200,'Tin, balang rendah'),(340,'Minyak, sos, kicap (berdiri)')),L1)
    modul(e,'B8',2183,2633,BH0,BH1,((130,'Senduk, sudip'),(200,'Mangkuk adunan'),(340,'Periuk besar, penutup')),L1)
    modul(e,'B9',2633,3083,BH0,BH1,((130,'Plastik, kerajang'),(200,'Bekas kecil'),(340,'Blender, food processor')),L1)
    e.R(1605,1733,BH0,SB-6,fill='#cfae80',cls='n'); e.R(HW0,HW1,TOP,TOP+10,fill='#555',cls='n')
    e.R(TP0,TP1,0,WT,fill='#cfae80',cls='n'); modul(e,'T1',*T1,TB,WT,((1,'Kotak barang, polistirena'),(1,'Barang musim, tong ais')),L1)
    alat(e,FRG,FRG+920,20,1800,'Peti sejuk 920 × 640 × 1800'); a=WR-160-87; e.R(a,a+87,1090,1178,fill='none',cls='pg2')
    e.R(*T2,0,WT,fill=L1); 
    x,y=map(float,e.q([(sum(T2)/2,1100)]).split(',')); e.o.append(f'<text class="it" font-size="15" text-anchor="middle" transform="translate({x+5},{y}) rotate(-90)">Penyapu, mop, dulang, papan</text>')
    isi(e,1720,3150,900,1200,'Meja hidang. Tambah 1 soket berkembar di sini untuk blender',fs=17)
    rantai(d,2440,(30,700)); rantai(d,2440,(704,1604)); rantai(d,2440,(1608,2408,3208)); rantai(d,2440,(3234,T1[0],T1[1],T2[1])); rantai(d,-85,(705,1155,1605,1733,2183,2633,3083)); rantai(d,-85,(T1[0],T1[1],T2[1]))
    d((1154,TOP+10),(1154,WB),'720',fs=17,calc=True); d((3110,1800),(3110,WT),'580',fs=17,calc=True); d((3300,1800),(3300,TB),'60',fs=15,calc=True,lab=(3420,1830)) if 0 else None
    for k,a,b in HW_: kod(e,k,a,b,WT)
    for k,a,b in HB_: kod(e,k,a,b,BH1+8)
    kod(e,'T1',*T1,WT); kod(e,'T2',*T2,WT)
    return e

# ================= JADUAL =================
def tb(head,rows,w=None): return '<table><tr>'+''.join(f'<th{f" style=width:{w[i]}%" if w else ""}>{h}</th>' for i,h in enumerate(head))+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
def jadual1():
    B=(('B1','600 × 690 × 540','3 laci','Bawah dispenser. Barang minuman satu tempat.'),
       ('B2','600 × 690 × 540','3 laci','Beras bawah rice cooker, pinggan sebelah sinki.'),
       ('B3','930 × 690 × 540','2 pintu, tiada belakang','Sinki 710 duduk penuh, paip tak ubah. Tong sampah dekat tempat potong.'),
       ('B4','365 bukaan, kotak ke bucu','1 pintu, 1 rak','Bukaan sebenar kecil, jadi untuk barang besar yang jarang guna.'),
       ('B5','450 × 690 × 540','1 muka palsu, 2 laci','Periuk harian betul-betul bawah dapur gas.'),
       ('B6','450 bukaan, tiada kotak','1 pintu, gril bawah','Tong gas bawah dapur gas. Guna tepi B5 dan tiang batu sahaja, tong duduk terus atas tapak batu.'),
       ('B7','450 × 690 × 540','3 laci','Rempah dan minyak sebelah dapur gas.'),
       ('B8','450 × 690 × 540','3 laci','Periuk besar, ganti ruang yang diambil tong gas.'),
       ('B9','450 × 690 × 540','3 laci','Blender rendah sebab berat. Jag ditanggalkan.'))
    W=(('W3','650 × 800 × 320','2 pintu + rak pengering','Sebelah sinki.'),
       ('W4','670 × 800 × 320','1 pintu + panel bucu','Guna bucu tanpa engsel khas.'),
       ('W5','900 × 755 × 320','2 pintu + hood slim 900','Sorok saluran dan soket hood.'),
       ('W6, W7','800 × 580 × 320','2 pintu setiap satu','Guna dinding atas tingkap tanpa tutup cahaya.'))
    Tt=(('T1','950 dalam × 2380','2 pintu atas (520)','Peti nampak built-in. Ruang 15 kiri kanan, 60 atas.'),
       ('T2','150 × 2305 × 600','1 pintu tekan-buka','Guna baki ruang, peti boleh buka penuh.'),
       ('T3 bawah','1110 × 720 × 400','Terbuka, 1 dulang tarik','Rumah oven, rice cooker, dispenser. Duduk atas meja batu.'),
       ('T3 atas','1110 × 800 × 400','3 pintu 370','Tinggi sama dengan W3–W5.'))
    h=('Kod','L × T × D (mm)','Bukaan','Sebab'); w=(9,21,24,46)
    return '<div class="pg nt2"><h1>8. Senarai modul</h1><div class="col2"><div><h2>Base (bawah meja batu sedia ada)</h2>'+tb(h,B,w)+'</div><div><h2>Wall</h2>'+tb(h,W,w)+'<h2>Tall</h2>'+tb(h,Tt,w)+'</div></div><div class="col2"><div><h2>Senang dibuat</h2><ul><li>Semua kotak lurus. Semua laci 130 / 200 / 340, jadi satu senarai potong.</li><li>Tepi T3 400 dalam: 3 jalur dari papan 1220. T3 dibuat dua kotak, senang angkat.</li><li>Pasang B4 dulu, sebelum B3 dan B5.</li></ul></div><div><ul><li>Jubin timbul 25 dan habis di 1753. Pasang lapik 25 di atas aras tu supaya belakang kabinet rata.</li><li>Sisa ditutup panel scribe: dua tiang batu 128 setiap satu, bucu 50 + 137, hujung 17 dan 41.</li></ul></div></div></div>'
class Mini:
    def __init__(s,ox,oy): s.o=[]; s.ox=ox; s.oy=oy
    K=.128
    def q(s,ps): return ' '.join('%.1f,%.1f'%(s.ox+(3420-u)*s.K,s.oy+(2400-h)*s.K) for u,h in ps)
    R=Elev.R; line=Elev.line
def mini(ox,oy,opt):
    e=Mini(ox,oy); w='#f6f2e9'
    e.R(WU0,WU1,WH0,WH1,fill='#e6edf2',cls='n'); e.R(DU,UE,SB,TOP,cls='n'); e.R(DU,UE,0,SB,fill=OAK,cls='n'); e.R(0,DU,0,TOP,fill='#ddd',cls='n')
    e.R(415,1065,WB,WT,fill=w,cls='n'); e.R(0,363,WB,WT,fill='#e2dccf',cls='n')
    hij=lambda a,b:e.R(a,b,TOP,TOP+45,fill='#2fa65a',cls='x')
    al=lambda a,b,h0,h1,t:(e.R(a,b,h0,h1,fill='#4a4a4a',cls='n'),e.o.append('<text class="it" font-size="13" fill="#fff" text-anchor="middle" x="%s" y="%s">%s</text>'%(*e.q([((a+b)/2,(h0+h1)/2-30)]).split(','),t)))
    if opt in 'AB':
        e.R(2250,2800,WB,WT,fill=w,cls='n'); e.R(2800,3350,WB,WT,fill=w,cls='n'); al(3010,3320,TOP,TOP+490,'D')
    if opt=='A': al(2360,2920,TOP,TOP+280,'O'); al(720,980,TOP,TOP+240,'R'); hij(2005,2360); hij(980,1295); hij(620,720)
    if opt=='B': e.R(2250,2950,WB,WB+380,fill=OAK,cls='n'); al(2320,2880,WB+18,WB+298,'O'); al(2700,2960,TOP,TOP+240,'R'); hij(2005,2700); hij(620,1295)
    if opt=='C':
        e.R(*TW,TOP,WB,fill=OAK,cls='n'); e.R(*TW,WB,WT,fill=w,cls='n'); al(3012,3322,TOP,TOP+490,'D'); al(2341,2901,SHF+18,SHF+298,'O'); al(2491,2751,TOP,TOP+240,'R'); hij(2005,2250); hij(620,1295)
    if opt!='A': pass
    e.line((3420,1300),(2100,1300),cls='bahu'); return e.o
def analisis():
    o=[]
    for i,(k,t) in enumerate((('A','A. Versi lama: semua atas meja'),('B','B. Oven dalam wall cabinet'),('C','C. Menara alat (dipilih)'))):
        x=20+i*490; o+=mini(x,45,k); o.append(f'<text class="it" font-weight="bold" font-size="19" x="{x}" y="24" fill="{"#167a35" if k=="C" else "#222"}">{t}</text>')
    svg=f'<svg viewBox="0 0 1480 385" width="279mm" height="{279*385/1480:.1f}mm" style="border:0">{"".join(o)}<text class="it" font-size="15" x="20" y="376">D = dispenser &#160; O = oven &#160; R = rice cooker &#160; <tspan fill="#167a35" font-weight="bold">Hijau = meja kosong</tspan> &#160; <tspan fill="#d4002a" font-weight="bold">Merah = paras bahu, lebih kurang 1300</tspan></text></svg>'
    b=lambda t:f'<span class="ok">{t}</span>'; x=lambda t:f'<span class="bad">{t}</span>'
    R=(('Meja antara sinki dan dapur gas',x('415, terpecah dua'),b('675 + bucu, kosong'),b('675 + bucu, kosong')),
       ('Meja kiri sinki','355',b('695'),'245, cukup untuk letak pinggan kotor'),
       ('Angkat dulang panas dari oven',b('Aras meja, selamat'),x('Tapak 1600, atas bahu. Risiko melecur'),b('Tapak 1208, bawah bahu')),
       ('Wap rice cooker',x('Naik ke W3'),x('Naik ke kabinet dan oven'),b('Dulang tarik, wap di depan')),
       ('Rupa',x('Tiga alat dan wayar atas meja'),'Dua alat masih atas meja',b('Semua dalam satu bingkai oak')),
       ('Kos dan kerja',b('Paling murah'),'Wall perlu 400 dalam','Tambah 1 kotak, 1 dulang tarik, 1 soket'),
       ('Simpanan atas',b('Penuh'),x('Hilang separuh W2'),b('Penuh, 3 pintu')))
    return '<div class="pg nt2"><h1>1. Analisis: di mana oven dan rice cooker patut duduk?</h1>'+svg+tb(('Perkara (mm)','A','B','C'),R,(22,25,26,27))+'<p style="margin:0"><b>Kesimpulan:</b> oven memang patut naik, tapi bukan setinggi wall cabinet. C kalah pada panjang meja kiri, tapi menang pada keselamatan, wap, rupa dan ruang potong utama.</p></div>'
def alir():
    v=plan(); d=lambda u,w:tuple(map(float,v.q([(u,w)]).split(',')))
    v.R(620,1295,T,DW,fill='#bfe6cb',cls='n'); v.R(T,620,T,HW0-15,fill='#bfe6cb',cls='n'); v.R(T,DU,HW1+20,WE-5,fill='#fff0b8',cls='n'); v.R(*TW,T,TWd,fill=OAK,cls='n')
    v.R(3012,3322,45,515,fill='#4a4a4a',cls='n'); v.R(2341,2901,95,415,fill='#4a4a4a',cls='n')
    v.R(415,1065,T,WDp,fill='none',cls='h'); v.R(0,WDp,30,3208,fill='none',cls='h')
    v.R(0,TF,*T2,fill=OAK,cls='n'); v.R(0,TF+32,TP0,TP1,fill=OAK,cls='n')
    def tx(u,w,t,fs=20,c='#222'):
        x,y=d(u,w); v.o.append(f'<text class="it hl" font-size="{fs}" font-weight="bold" fill="{c}" text-anchor="middle" x="{x}" y="{y}">{t}</text>')
    tx(2805,800,'MENARA ALAT'); tx(820,330,'POTONG',22,'#0d5c26'); tx(330,2450,'HIDANG',22,'#7a5b00')
    P=[(1050,3700),(1000,2750),(1650,900),(1000,860),(900,1300),(1000,2300)]
    v.o.append('<defs><marker id="an" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0 0L9 4.5L0 9z" fill="#0b5cad"/></marker></defs>')
    for a,b in zip(P,P[1:]):
        (x0,y0),(x1,y1)=d(*a),d(*b); L=math.hypot(x1-x0,y1-y0); k=22/L; v.o.append(f'<path d="M{x0+(x1-x0)*k:.1f} {y0+(y1-y0)*k:.1f}L{x1-(x1-x0)*k:.1f} {y1-(y1-y0)*k:.1f}" stroke="#0b5cad" stroke-width="4" marker-end="url(#an)" fill="none"/>')
    for i,q in enumerate(P):
        x,y=d(*q); v.o.append(f'<circle cx="{x}" cy="{y}" r="19" fill="#0b5cad"/><text class="tg" x="{x}" y="{y+6}" text-anchor="middle">{i+1}</text>')
    t=(('1','Peti sejuk','Ambil bahan.'),('2','Meja hidang','Letak dulu bahan dari peti.'),('3','Sinki','Basuh. Sampah di B3.'),('4','Ruang potong','Kosong. Pisau di rel, papan di dinding.'),('5','Dapur gas','Selangkah dari tempat potong. Rempah di B7.'),('6','Meja hidang','Hidang, terus ke meja makan.'))
    return '<div class="pg nt2"><h1>4. Aliran kerja</h1><div class="col2"><div style="flex:0 0 178mm"><svg viewBox="0 0 1500 1480" width="178mm" height="175.6mm">'+''.join(v.o)+'</svg></div><div>'+tb(('','Tempat','Buat apa'),t)+'<h2>Jarak berjalan (lebih kurang)</h2>'+tb(('Dari','Jarak'),(('Sinki ke dapur gas','1.2 m '+'<span class="ok">Baik</span>'),('Dapur gas ke peti','2.6 m '+'<span class="ok">Baik</span>'),('Peti ke sinki','3.3 m '+'<span class="bad">Jauh sikit</span>')))+'<p><b>Peti ke sinki jauh</b>, sebab peti tak boleh pindah: itu saja ruang lantai yang muat. Penyelesaian: ambil semua bahan sekali jalan, letak di meja hidang dulu.</p><p><b>Dua orang boleh guna serentak.</b> Orang ambil air atau nasi di menara alat tak lalu depan orang memasak.</p><p>Meja makan jangan rapat ke kabinet. Cuba tinggalkan 1000 mm, supaya laci boleh ditarik dan orang boleh lalu.</p></div></div></div>'
def masalah():
    R=(('Wap rice cooker rosakkan rak oven','Dulang tarik keluar masa memasak. Bawah rak oven dilapik aluminium atau laminate tahan wap.'),
       ('Penutup rice cooker tak boleh buka dalam ruang 330','Memang kena tarik dulu. Dulang guna rel penuh 400, tahan sekurang-kurangnya 25 kg.'),
       ('Haba oven','Ruang 73 kiri kanan, 92 atas, 70 belakang. Ruang terbuka, tiada pintu. Semak manual oven, sesetengah model minta lebih.'),
       ('Oven tergelincir bila pintu ditarik','Bidai 10 mm di tepi depan rak, atau getah anti gelincir.'),
       ('Tiga alat, soket kiri cuma dua lubang','Tambah satu soket berkembar di belakang oven. Wireman semak beban. Jangan guna semua serentak pada satu soket.'),
       ('Dispenser terkeluar 90 dari menara','Alat 470 dalam, menara 400. Sengaja, supaya cawan senang masuk dan menara tak makan meja. Masih 94 dari tepi meja.'),
       ('Isi air dispenser','Ada 230 di atasnya. Kalau tangki perlu diangkat lebih tinggi, tarik dispenser ke depan. Cuba dulu sebelum potong.'),
       ('Meja kiri sinki tinggal 245','Pinggan kotor di kiri, bersih terus ke W3 di kanan. Rak pinggan atas meja dibuang.'),
       ('Rak W3 menitis ke ruang potong','Dulang titis boleh tanggal. Lap pinggan basah dulu.'),
       ('Bucu B4 susah capai','Simpan barang jarang guna sahaja. Rak pusing boleh ditambah kemudian.'),
       ('Tong gas dekat dengan haba','Pasang kepingan logam di bawah badan dapur gas, ada celah udara. Hos jangan lalu atau sentuh bawah badan dapur. Tukar hos dan kepala ikut tempoh pengeluar.'),
       ('Gas bocor terkumpul dalam kabinet','LPG berat dan turun ke bawah. Gril bawah mesti terbuka, jangan tutup dengan barang. Tiada soket atau wayar dalam B6. Tutup kepala gas lepas masak. Pengesan gas digalakkan.'),
       ('Atas kabinet berhabuk','Tutup atas dengan panel rata. Loft sampai siling (850) boleh ditambah bila perlu.'))
    return '<div class="pg nt2"><h1>7. Masalah yang mungkin timbul dan penyelesaian</h1>'+tb(('Masalah','Penyelesaian'),R,(33,67))+'<h2 class="bad">Sahkan sebelum potong</h2><ul><li>Tingkap dapur gas ke dinding: 1172 masih kiraan. &nbsp; Tong gas: tinggi dengan kepala kurang dari 640, garis pusat kurang dari 400. Orang gas bertauliah semak pemasangan. &nbsp; Badan dapur gas turun tak lebih 130.</li><li>Tinggi bahu orang yang paling kerap memasak. Rak oven patut di bawah paras tu. &nbsp; Saluran hood ke luar atau penapis karbon.</li></ul></div>'
CSS+='''@page{size:A4 landscape}.pg{width:297mm;height:209.5mm}.wd{stroke:#b9935e;stroke-width:.6}.led{stroke:#ffd34d;stroke-width:4}.pg2{stroke:#fff;stroke-width:1.6;stroke-dasharray:5 3}
.tg{fill:#fff;font:bold 17px Arial,"Liberation Sans",sans-serif}.kt{font:bold 20px Arial,"Liberation Sans",sans-serif;fill:#0b3d73}.ki{font:20px Arial,"Liberation Sans",sans-serif;fill:#222}.it{font-family:Arial,"Liberation Sans",sans-serif}.ldr{stroke:#0b5cad;stroke-width:1.4;fill:none}
.tt{width:285mm}.nt2{justify-content:flex-start;align-items:stretch;padding:8mm 9mm;font:8.6pt/1.35 Arial,"Liberation Sans",sans-serif}.nt2 h1{font-size:13pt;margin:0 0 2mm}.nt2 h2{font-size:10.5pt;margin:0 0 1.2mm}.col2{display:flex;gap:7mm}.col2>div{flex:1}.nt2 table{border-collapse:collapse;width:100%;margin-bottom:3.5mm}.nt2 td,.nt2 th{border:.25mm solid #999;padding:1mm 1.6mm;text-align:left;vertical-align:top}.nt2 th{background:#f3e4cc}.nt2 ul,.nt2 p{font-size:10pt}.bahu{stroke:#d4002a;stroke-width:1.6;stroke-dasharray:7 4}.hl{paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}.nt2 ul{margin:0 0 2.5mm;padding-left:4.5mm}'''
def pg(o,x,y,w,h,title,kiri=''): return f'<div class="pg"><div class="tt">{title}<span>{kiri}</span></div><svg viewBox="{x} {y} {w} {h}" width="285mm" height="{285*h/w:.1f}mm">{"".join(o)}</svg></div>'
def persp(v):
    # gambar dipotong pada bingkai, komen di luar
    i=next(k for k,s in enumerate(v.o) if '<path class="ldr"' in s)
    return ['<clipPath id="bk"><rect x="-60" y="400" width="1560" height="1385"/></clipPath><g clip-path="url(#bk)">']+v.o[:i]+['</g><rect x="-60" y="400" width="1560" height="1385" fill="none" stroke="#111" stroke-width="2"/>']+v.o[i:]
if __name__=='__main__':
    html=f'<meta charset=utf-8><style>{CSS}</style>'+analisis()+pg(persp(kA()),-440,392,2320,1400,'2. Cadangan baru: dinding sinki','B = base &nbsp; W = wall &nbsp; T = tall &nbsp; Rujuk muka 8 untuk saiz')+pg(persp(kB()).__class__(s.replace('"bk"','"bk2"').replace('#bk)','#bk2)') for s in persp(kB())),-440,392,2320,1400,'3. Cadangan baru: dinding dapur gas','B = base &nbsp; W = wall &nbsp; T = tall &nbsp; Rujuk muka 8 untuk saiz')
    ket='Unit: mm &nbsp; Biru = saiz cadangan &nbsp; Merah = ukuran site'
    html+=alir()+pg(eA().o,0,0,1500,985,'5. Isi dalam kabinet: dinding sinki',ket)+pg(eB().o,0,0,1500,985,'6. Isi dalam kabinet: dinding dapur gas',ket)+masalah()+jadual1()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None); g=b.new_page(); g.set_content(html)
        g.pdf(path=f'{OUT}/dapur-2-proposal-v2.pdf',prefer_css_page_size=True,print_background=True); b.close()
