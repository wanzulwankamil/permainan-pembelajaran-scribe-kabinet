"""Proposal kabinet dapur 2 (base, wall, tall). Guna model dan ukuran site dari jana_ukuran.py."""
import textwrap
from jana_ukuran import *
OAK,OAK2,WHT,WHT2,BLK='#dcbd92','#c7a677','#f6f2e9','#e2dccf','#2b2b2b'
WB,WT,WDp=1580,2380,363          # bawah/atas wall cabinet, muka depan dari plaster (25 jubin + 320 + 18)
BF,BH0,BH1=568,80,750            # muka depan base dari plaster, bawah/atas pintu
# --- modul: (kod, mula, tamat) ---
SB_=[('B1',2655,3255),('B2',2055,2655),('B3',1105,2055),('B4',618,983)]
HB_=[('B5',705,1605),('B6',1747,2197),('B7',2197,2647),('B8',2647,3097)]
SW_=[('W1',2800,3350),('W2',2250,2800),('W3',375,1065)]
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
    for (k,a,b),hs in zip(SB_[:2],((130,200,340),(160,250,260))): laci(v,'S',a,b,hs)
    k,a,b=SB_[2]; m=(a+b)/2; pan(v,'S',BF,a,m,BH0,BH1); pan(v,'S',BF,m,b,BH0,BH1)
    k,a,b=SB_[3]; pan(v,'S',BF,a,b,BH0,BH1)
    v.W(BF,983,1105,BH0,SB-6,fill=OAK2,cls='n')
def base_gas(v):
    v.U(BF-2,568,WE-LEGK,PL,SB-8,fill='#4a4036',cls='n')
    v.U(BF,568,705,BH0,SB-6,fill=OAK2,cls='n'); v.U(BF,1605,1747,BH0,SB-6,fill=OAK2,cls='n'); v.U(BF,3097,3124,BH0,SB-6,fill=OAK2,cls='n')
    laci(v,'K',705,1605,(130,270,270))
    pan(v,'K',BF,1747,2197,BH0,BH1)
    for h0 in (130,560):
        for i in range(6): v.U(BF,1840,2104,h0+i*18,h0+i*18+8,fill='#6b5636',cls='x')
    laci(v,'K',2197,2647,(130,200,340)); laci(v,'K',2647,3097,(330,340))
def wall_sinki(v):
    for k,a,b in SW_:
        box(v,a,b,T,WDp,WB,WT,WHT,WHT2); m=(a+b)/2
        pan(v,'S',WDp,a,m,WB,WT,WHT,'bot'); pan(v,'S',WDp,m,b,WB,WT,WHT,'bot')
def wall_gas(v):
    order=HW_ if v.n=='A' else HW_[::-1]
    for k,a,b in order:
        h0=1800 if k in('W6','W7') else (WB+45 if k=='W5' else WB)
        box(v,0,WDp,a,b,h0,WT,WHT,WHT2)
        if k=='W4': v.U(WDp,a,378,h0,WT,fill=WHT2,cls='n'); pan(v,'K',WDp,378,b,h0,WT,WHT,'bot')
        else: m=(a+b)/2; pan(v,'K',WDp,a,m,h0,WT,WHT,'bot'); pan(v,'K',WDp,m,b,h0,WT,WHT,'bot')
        if k=='W5': box(v,0,500,a,b,WB,WB+45,'#3a3a3a','#555')
def oven(v):
    box(v,2360,2920,60,380,TOP+8,TOP+280,'#333','#555'); v.W(380,2500,2895,TOP+40,TOP+250,fill='#666',cls='n')
    for h in (930,1000,1070): v.circ((2430,380,h),20,1,fill='#999',cls='n')
def disp(v):
    box(v,3010,3320,60,530,TOP+5,TOP+490,'#333','#555'); v.W(530,3035,3295,TOP+60,TOP+280,fill='#777',cls='n')
    for u in (3085,3165,3245): v.W(531,u-15,u+15,TOP+240,TOP+290,fill='#eee',cls='n')
def rice(v): box(v,720,980,205,585,TOP+5,TOP+240,'#fff','#e9e9e9'); v.W(586,790,910,TOP+60,TOP+130,fill='#555',cls='n') if v.n=='A' else v.U(980,300,480,TOP+60,TOP+130,fill='#555',cls='n')
def tall(v):
    if v.n=='A': return
    box(v,0,TF,*T2,PL,WT,OAK,OAK2); pan(v,'K',TF,*T2,80,WT-2,OAK,'l'); v.U(TF-20,*T2,0,75,fill='#4a4036',cls='n')
    v.U(4,*T1,0,TB,fill='#cfc8bb',cls='n'); v.W(T2[0],0,TF,0,TB,fill=OAK2,cls='n')
    L,P,Q=PETI; f0,f1=FRG,FRG+L; v.W(f0,60,650,25,Q,fill='#3b3b3b'); v.U(700,f0,f1,40,Q,fill='#2f2f2f'); v.P(Q,60,700,f0,f1,fill='#444',cls='n') if Q<EYE else None
    v.U(701,f0+405,f0+420,40,Q,fill='#888',cls='n'); v.U(690,f0+20,f1-20,0,40,fill='#777',cls='n')
    v.P(TB,0,TF,*T1,fill=OAK2,cls='n'); m=sum(T1)/2; pan(v,'K',TF,T1[0],m,TB,WT,OAK,'bot'); pan(v,'K',TF,m,T1[1],TB,WT,OAK,'bot')
    v.W(TP0,0,TF+32,0,WT,fill=OAK); v.U(TF+32,TP0,TP1,0,WT,fill=OAK2)
def led(v):
    v.line((2255,T+4,WB-6),(3345,T+4,WB-6),cls='led'); v.line((380,T+4,WB-6),(1060,T+4,WB-6),cls='led'); v.line((T+4,30,WB-6),(T+4,700,WB-6),cls='led')
def propA():
    v=V('A'); lantai(v); lampu(v); v.U(UL,0,2650,0,H); v.U(UL,0,2650,0,100,cls='n'); dinding_sinki(v)
    v.U(DU1-50,0,730,8,DH-60,fill='#dcdcdc'); v.poly([(DU1-50,730,8),(DU1-10,730,8),(DU1-10,730,DH-60),(DU1-50,730,DH-60)],'#bbb','n')
    dinding_gas(v); v.line((0,0,TILE),(0,0,H),cls='m'); led(v)
    wall_sinki(v); wall_gas(v); bawah(v); base_sinki(v); base_gas(v); meja(v); rice(v); oven(v); disp(v); return v
def propB():
    v=V('B'); lantai(v); lampu(v); dinding_gas(v); dinding_sinki(v); v.line((T,T,TOP),(T,T,TILE),cls='m')
    v.W(WR,0,2900,0,H); v.W(WR-12,TF,2900,0,100,cls='n'); v.W(WR-50,0,2900,HB,HB+80); v.poly([(0,WR-50,HB),(0,WR,HB),(2900,WR,HB),(2900,WR-50,HB)],'#ccc')
    led(v); tall(v); wall_sinki(v); wall_gas(v); bawah(v); base_sinki(v); base_gas(v); meja(v); rice(v)
    for w,h,f in ((1665,250,'#d9a441'),(1735,210,'#5b7f3a'),(1800,180,'#8a3b2a')): v.tube([(130,w,TOP),(130,w,TOP+h)],27,f)
    v.P(TOP+4,150,480,2250,2700,fill='#cfa36a',cls='n')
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
     ('W1 W2','Cawan, kopi, snek','Terus di atas dispenser dan oven. Ambil cawan, tekan air, tak perlu berjalan.',(3230,WDp,2150)),
     ('','Garis atas 2380','Hampir sama aras kepala tingkap (2390), hood dan peti. Satu garis lurus, nampak kemas dan tinggi pintu sama.',(2300,WDp,2378)),
     ('','Dispenser + oven','Bawah soket sedia ada. Wayar pendek, tangki air senang diangkat. Kiri kanan oven tinggal 90 mm untuk haba.',(3165,531,1180)),
     ('B1','Laci minuman','Sudu, kopi, teh, tumbler di bawah dispenser.',(2955,BF,500)),
     ('B2','Laci pinggan + beras','Laci atas kutleri, tengah pinggan mangkuk, bawah tong beras 10 kg. Berat duduk di bawah.',(2355,BF,300)),
     ('','Tapak batu kekal','Tapak 75 mm sedia ada jadi kaki kabinet. Tak perlu kaki plastik atau papan kaki.',(2600,DW-SET,40))])
    komen(v,'R',412,[
     ('','Tingkap dibiar kosong','Cahaya dan angin untuk sinki. Tiada kabinet tutup tingkap.',(1200,0,2150)),
     ('W3','Rak pengering pinggan','Sebelah sinki. Basuh, angkat, simpan. Rak plastik atas meja boleh dibuang.',(720,WDp,1950)),
     ('W4','Korner atas','Barang ringan yang jarang guna: bakul, bekas kuih.',(WDp,540,2150)),
     ('','Rice cooker','Bawah soket kanan, dekat sinki untuk basuh beras. Duduk di depan supaya wap tak kena kabinet.',(850,586,1060)),
     ('B3','Sinki + tong sampah','Lebar 950, dua pintu, belakang terbuka untuk paip. Tapak kalis air.',(1330,BF,400)),
     ('B4','Korner bawah','Multi cooker, periuk kenduri, besen. Barang besar yang jarang keluar.',(800,BF,450)),
     ('B5','Lihat muka 2','Laci periuk di bawah dapur gas.',(BF,1000,560))])
    for r,h in ((SW_,1700),): 
        for k,a,b in r: tag(v,(m(a,b),WDp,h),k)
    tag(v,(WDp,540,1700),'W4')
    for k,a,b in SB_: tag(v,(m(a,b),BF,680 if k in('B1','B2') else 600),k)
    return v
def kB():
    v=propB(); m=lambda a,b:(a+b)/2
    komen(v,'L',412,[
     ('W5','Hood 900 + kabinet','Tengah hood sama tengah dapur gas. Soket sedia ada tersorok dalam kabinet. Hood 720 mm atas dapur.',(WDp,1250,2150)),
     ('W4','Korner atas','Pintu sebelah kanan sahaja, bahagian bucu tak berlanggar dengan W3.',(WDp,500,2000)),
     ('','LED bawah kabinet','Meja kerja terang, tiada bayang badan sendiri.',(T,400,WB-6)),
     ('B5','Laci periuk 900','Bawah dapur gas. Dua laci dalam untuk periuk dan kuali. Muka atas palsu, sebab badan dapur di situ.',(BF,900,480)),
     ('','Panel tiang','Tutup tiang batu 110 mm. Panel boleh buka, hos gas lalu di belakangnya.',(BF,1676,300)),
     ('B6','Tong gas','Pintu berbilah angin atas dan bawah. Tong tak lagi betul-betul bawah api, kepala gas senang dicapai.',(BF,1972,330))])
    komen(v,'R',412,[
     ('W6 W7','Atas tingkap','Barang kering ringan: bijirin, tisu, stok. Bekas berlabel, satu lapis.',(WDp,2900,2200)),
     ('T1','Rumah peti sejuk','Lebar 950, peti 920. Panel sampai 2380. Atas peti: kotak dan barang musim. Plug kekal di belakang.',(TF,3900,2150)),
     ('T2','Tall slim 150','Penyapu, mop, papan, dulang. Jadi ruang supaya pintu peti buka penuh di tepi dinding.',(TF,4277,1500)),
     ('','Meja kerja 1.7 m','Dikosongkan. Dekat dapur, peti dan cahaya tingkap. Hanya botol harian dan papan pemotong.',(300,2480,TOP+6)),
     ('B7','Laci rempah','Laci atas rempah, tengah tin, bawah minyak dan sos berdiri. Nampak semua dari atas.',(BF,2422,500)),
     ('B8','Laci dalam','Atas: blender, food processor. Bawah: Tupperware disusun berdiri, penutup asing.',(BF,2872,300))])
    for k,a,b in HW_: tag(v,(WDp,m(a,b) if k!='W4' else 540,1930 if k in('W6','W7') else 1750),k)
    for k,a,b in HB_: tag(v,(BF,m(a,b),690 if k!='B6' else 480),k)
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
    modul(e,'W1',2800,3350,WB,WT,((1,'Stok kopi, teh'),(1,'Snek, bekas kecil'),(1,'Cawan, gelas')),L2)
    modul(e,'W2',2250,2800,WB,WT,((1,'Mangkuk tamu'),(1,'Biskut, bijirin'),(1,'Tumbler, botol air')),L2)
    modul(e,'W3',375,1065,WB,WT,((1,'Pinggan tamu'),(2,'Rak pengering 2 tingkat|Pinggan, gelas, mangkuk|Dulang titis di bawah')),L2)
    e.R(0,WDp,WB,WT,fill='#e8e2d4'); isi(e,0,WDp,WB,WT,'W4 (muka 4)')
    modul(e,'B1',2655,3255,BH0,BH1,((130,'Sudu, uncang, kopi'),(200,'Mug, cawan harian'),(340,'Botol air, tumbler, jag')),L1)
    modul(e,'B2',2055,2655,BH0,BH1,((160,'Kutleri, pisau'),(250,'Pinggan, mangkuk harian'),(260,'Tong beras 10 kg')),L1)
    modul(e,'B3',1105,2055,BH0,BH1,((200,'Mangkuk sinki + paip'),(470,'Tong sampah 2 × 15 L   |   Pencuci, span, plastik sampah')),L1)
    modul(e,'B4',618,983,BH0,BH1,((270,'Besen, kuali besar'),(400,'Multi cooker, periuk kenduri')),L1)
    e.R(983,1105,BH0,SB-6,fill='#cfae80',cls='n')
    for q in (SL,SR): e.R(*q,fill='#999',cls='n')
    alat(e,3010,3320,TOP,TOP+490,'Dispenser 310 × 470 × 490'); alat(e,2360,2920,TOP,TOP+280,'Oven 560 × 320 × 280'); alat(e,720,980,TOP,TOP+240,'Rice cooker 260 × 380 × 240')
    rantai(d,2440,(3350,2800,2250)); rantai(d,2440,(1065,375)); rantai(d,-85,(3255,2655,2055,1105,983,618))
    d((-70,WB),(-70,WT),'800',fs=17,calc=True); d((-70,TOP),(-70,WB),'720',fs=17,calc=True); d((-70,0),(-70,TOP),'860',fs=17)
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
    modul(e,'W6',1608,2408,1800,WT,((1,'Stok tisu, plastik'),(1,'Bijirin, mi, pasta')),L2); modul(e,'W7',2408,3208,1800,WT,((1,'Bekas balang kosong'),(1,'Tepung, gula, stok kering')),L2)
    modul(e,'B5',705,1605,BH0,BH1,((130,'Muka palsu (badan dapur gas)'),(270,'Periuk harian, penutup'),(270,'Kuali, periuk besar')),L1)
    modul(e,'B6',1747,2197,BH0,BH1,((1,'Tong gas|Bilah angin atas + bawah'),),L1)
    modul(e,'B7',2197,2647,BH0,BH1,((130,'Rempah berlabel'),(200,'Tin, balang rendah'),(340,'Minyak, sos, kicap (berdiri)')),L1)
    modul(e,'B8',2647,3097,BH0,BH1,((330,'Blender, food processor'),(340,'Tupperware, penutup')),L1)
    e.R(1605,1747,BH0,SB-6,fill='#cfae80',cls='n'); e.R(HW0,HW1,TOP,TOP+10,fill='#555',cls='n')
    e.R(TP0,TP1,0,WT,fill='#cfae80',cls='n'); modul(e,'T1',*T1,TB,WT,((1,'Kotak barang, polistirena'),(1,'Barang musim, tong ais')),L1)
    alat(e,FRG,FRG+920,20,1800,'Peti sejuk 920 × 640 × 1800'); a=WR-160-87; e.R(a,a+87,1090,1178,fill='none',cls='pg2')
    e.R(*T2,0,WT,fill=L1); 
    x,y=map(float,e.q([(sum(T2)/2,1100)]).split(',')); e.o.append(f'<text class="it" font-size="15" text-anchor="middle" transform="translate({x+5},{y}) rotate(-90)">Penyapu, mop, dulang, papan</text>')
    isi(e,1720,3150,900,1200,'Meja kerja kosong. Tambah 1 soket berkembar di sini untuk blender',fs=17)
    rantai(d,2440,(30,700)); rantai(d,2440,(704,1604)); rantai(d,2440,(1608,2408,3208)); rantai(d,2440,(3234,T1[0],T1[1],T2[1])); rantai(d,-85,(705,1605,1747,2197,2647,3097)); rantai(d,-85,(T1[0],T1[1],T2[1]))
    d((1154,TOP+10),(1154,WB),'720',fs=17,calc=True); d((3110,1800),(3110,WT),'580',fs=17,calc=True); d((3300,1800),(3300,TB),'60',fs=15,calc=True,lab=(3420,1830)) if 0 else None
    for k,a,b in HW_: kod(e,k,a,b,WT)
    for k,a,b in HB_: kod(e,k,a,b,BH1+8)
    kod(e,'T1',*T1,WT); kod(e,'T2',*T2,WT)
    return e

# ================= JADUAL =================
def tb(head,rows,w=None): return '<table><tr>'+''.join(f'<th{f" style=width:{w[i]}%" if w else ""}>{h}</th>' for i,h in enumerate(head))+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
def jadual1():
    B=(('B1','600 × 690 × 540','3 laci','Bawah dispenser. Barang minuman duduk satu tempat.'),
       ('B2','600 × 690 × 540','3 laci','Antara oven dan sinki. Pinggan sekali capai selepas basuh. Beras di laci paling bawah, sebab berat.'),
       ('B3','950 × 690 × 540','2 pintu, tiada belakang','Sinki 710 duduk penuh dalam 950, paip tak perlu ubah.'),
       ('B4','365 bukaan, kotak ke bucu','1 pintu, 1 rak','Bukaan sebenar kecil, jadi untuk barang besar yang jarang guna. Rak pusing boleh ditambah.'),
       ('B5','900 × 690 × 540','1 muka palsu, 2 laci','Tengah sama dengan dapur gas dan hood. Periuk ditarik keluar, tak perlu mencangkung.'),
       ('B6','450 × 690 × 540','1 pintu berbilah angin, tiada belakang','Asingkan tong gas dari bawah api. Gas LPG lebih berat dari udara, jadi angin bawah wajib.'),
       ('B7','450 × 690 × 540','3 laci','Sebelah tempat memasak. Ganti berpuluh balang atas meja.'),
       ('B8','450 × 690 × 540','2 laci dalam','Blender disimpan rendah sebab berat. Jag ditanggalkan, sebab laci 330.'))
    W=(('W1, W2','550 × 800 × 320','2 pintu setiap satu','Atas stesen minuman. Dua kotak sama saiz.'),
       ('W3','690 × 800 × 320','2 pintu + rak pengering','Sebelah sinki, air menitis ke dulang.'),
       ('W4','670 × 800 × 320','1 pintu + panel bucu','Guna bucu tanpa engsel khas.'),
       ('W5','900 × 755 × 320','2 pintu + hood slim 900','Sorok saluran dan soket hood (940 dari meja).'),
       ('W6, W7','800 × 580 × 320','2 pintu setiap satu','Guna dinding kosong atas tingkap tanpa tutup cahaya.'))
    Tt=(('T1','950 dalam × 2380','2 pintu atas (520 tinggi)','Peti nampak built-in. Ada 15 mm kiri kanan, 60 mm atas untuk haba.'),
       ('T2','150 × 2305 × 600','1 pintu tinggi','Guna baki ruang 1130. Tanpanya jadi lubang habuk.'))
    h=('Kod','L × T × D (mm)','Bukaan','Sebab'); w=(7,20,24,49)
    return '<div class="pg nt2"><h1>5. Senarai modul dan justifikasi</h1><div class="col2"><div><h2>Base (bawah meja batu sedia ada)</h2>'+tb(h,B,w)+'</div><div><h2>Wall</h2>'+tb(h,W,w)+'<h2>Tall</h2>'+tb(h,Tt,w)+'<p><b>Kenapa tall hanya di peti?</b> Meja batu dan dua tingkap penuhkan kedua-dua dinding. Baki lantai kosong cuma 1130 mm, dan peti perlu 950. Tall di atas meja pula akan makan tempat dispenser atau meja kerja. Kalau nak tall pantri penuh 600, dinding sebelah kanan peti boleh diukur kemudian.</p></div></div></div>'
def jadual2():
    A=(('Dispenser','Atas meja, bawah W1','Soket kiri'),('Oven','Atas meja, bawah W2','Soket kiri'),('Rice cooker','Atas meja, kanan sinki','Soket kanan'),('Peti sejuk','T1','Plug sedia ada, 1090'),('Hood (baru)','Bawah W5','Soket sedia ada, 1800'),('Blender, food processor','Simpan B8, guna di meja kerja','Soket baru'),('Multi cooker','Simpan B4 bawah','Soket kanan'))
    S=(('Balang, rempah, sos atas meja','B7, W7'),('Minyak masak, kicap','B7 bawah'),('Beras','B2 bawah'),('Kotak bijirin, makanan kering','W6'),('Tupperware bertimbun','B8 bawah'),('Kuali, periuk, besen','B5, B4'),('Pinggan, rak plastik','W3'),('Botol air, tumbler','W2, B1'),('Pencuci, semburan','B3'),('Kotak barang kosong','Buang, atau lipat ke T1'),('Tong ais, kotak polistirena, tong besar','T1 atau stor belakang'))
    return '<div class="pg nt2"><h1>6. Alat elektrik, barang dan nota produksi</h1><div class="col2"><div><h2>Alat elektrik</h2>'+tb(('Alat','Tempat','Kuasa'),A)+'<h2>Barang dalam gambar</h2>'+tb(('Barang','Simpan di'),S)+'</div><div><h2>Senang dibuat</h2><ul><li>Semua kotak kiri-kanan lurus, tiada bentuk serong. B1 = B2, B6 = B7 = B8, W1 = W2, W6 = W7.</li><li>Kotak base semua 690 tinggi, 540 dalam. Bukaan batu 700, tinggal 10 untuk masuk dan lapik.</li><li>Pasang B4 dulu, sebelum B3 dan B5 tutup laluan ke bucu.</li><li>Tepi wall 800 × 320: dapat 9 keping dari satu papan 2440 × 1220.</li><li>Sisa ukuran ditutup panel scribe: tiang sinki 122, tiang dapur gas 142, bucu 137, hujung 27.</li><li>Jubin timbul 25 dan habis di 1753. Pasang kayu lapik 25 di atas aras tu, supaya belakang wall duduk rata.</li><li>Ambil ukuran dari jubin paling timbul, sebab permukaannya tak rata.</li></ul><h2>Rupa</h2><ul><li>Base dan tall: warna oak cerah. Wall: putih hangat, supaya dapur nampak luas.</li><li>Handle profil hitam, padan dengan bingkai tingkap, peti dan oven.</li><li>Satu garis atas 2380. Hood, B5 dan dapur gas satu tengah.</li></ul><h2>Ergonomik</h2><ul><li>Peti → meja kerja → dapur gas → sinki berturutan dalam bentuk L.</li><li>Wall mula 720 atas meja. Tinggi sikit dari biasa, supaya soket 595/597 tak tertutup.</li><li>Rak kedua W1–W4 lebih kurang 1850: masih capai. Rak atas untuk barang jarang guna.</li></ul><h2 class="bad">Sahkan sebelum potong</h2><ul><li>Tingkap dapur gas ke dinding: 1172 masih kiraan, bukan ukuran.</li><li>Dispenser + oven satu soket berkembar: minta wireman semak beban dan soket baru.</li><li>Tong gas dan hos: minta orang gas sahkan ruang angin. Lebih selamat kalau tong boleh diletak di luar.</li><li>Tinggi tong gas dengan kepala mesti kurang dari 670.</li><li>Dapur gas: berapa badannya turun bawah slab (muka palsu B5 = 130).</li><li>Hood: buang angin ke luar atau guna penapis karbon.</li><li>Kekuatan dinding untuk W3 (pinggan berat).</li></ul></div></div></div>'
CSS+='''@page{size:A4 landscape}.pg{width:297mm;height:209.5mm}.wd{stroke:#b9935e;stroke-width:.6}.led{stroke:#ffd34d;stroke-width:4}.pg2{stroke:#fff;stroke-width:1.6;stroke-dasharray:5 3}
.tg{fill:#fff;font:bold 17px Arial,"Liberation Sans",sans-serif}.kt{font:bold 20px Arial,"Liberation Sans",sans-serif;fill:#0b3d73}.ki{font:20px Arial,"Liberation Sans",sans-serif;fill:#222}.it{font-family:Arial,"Liberation Sans",sans-serif}.ldr{stroke:#0b5cad;stroke-width:1.4;fill:none}
.tt{width:285mm}.nt2{justify-content:flex-start;align-items:stretch;padding:8mm 9mm;font:8.6pt/1.35 Arial,"Liberation Sans",sans-serif}.nt2 h1{font-size:13pt;margin:0 0 2mm}.nt2 h2{font-size:10.5pt;margin:0 0 1.2mm}.col2{display:flex;gap:7mm}.col2>div{flex:1}.nt2 table{border-collapse:collapse;width:100%;margin-bottom:3.5mm}.nt2 td,.nt2 th{border:.25mm solid #999;padding:1mm 1.6mm;text-align:left;vertical-align:top}.nt2 th{background:#f3e4cc}.nt2 ul,.nt2 p{font-size:10pt}.nt2 ul{margin:0 0 2.5mm;padding-left:4.5mm}'''
def pg(o,x,y,w,h,title,kiri=''): return f'<div class="pg"><div class="tt">{title}<span>{kiri}</span></div><svg viewBox="{x} {y} {w} {h}" width="285mm" height="{285*h/w:.1f}mm">{"".join(o)}</svg></div>'
def persp(v):
    # gambar dipotong pada bingkai, komen di luar
    i=next(k for k,s in enumerate(v.o) if '<path class="ldr"' in s)
    return ['<clipPath id="bk"><rect x="-60" y="400" width="1560" height="1385"/></clipPath><g clip-path="url(#bk)">']+v.o[:i]+['</g><rect x="-60" y="400" width="1560" height="1385" fill="none" stroke="#111" stroke-width="2"/>']+v.o[i:]
if __name__=='__main__':
    html=f'<meta charset=utf-8><style>{CSS}</style>'+pg(persp(kA()),-440,392,2320,1400,'1. Cadangan kabinet: dinding sinki','B = base &nbsp; W = wall &nbsp; T = tall &nbsp; Rujuk muka 5 untuk saiz')+pg(persp(kB()).__class__(s.replace('"bk"','"bk2"').replace('#bk)','#bk2)') for s in persp(kB())),-440,392,2320,1400,'2. Cadangan kabinet: dinding dapur gas','B = base &nbsp; W = wall &nbsp; T = tall &nbsp; Rujuk muka 5 untuk saiz')
    ket='Unit: mm &nbsp; Biru = saiz cadangan &nbsp; Merah = ukuran site'
    html+=pg(eA().o,0,0,1500,985,'3. Isi dalam kabinet: dinding sinki',ket)+pg(eB().o,0,0,1500,985,'4. Isi dalam kabinet: dinding dapur gas',ket)+jadual1()+jadual2()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None); g=b.new_page(); g.set_content(html)
        g.pdf(path=f'{OUT}/dapur-2-proposal-kabinet.pdf',prefer_css_page_size=True,print_background=True); b.close()
