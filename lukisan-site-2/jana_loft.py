"""Dapur 2, versi 4: dua set laci (B2, B6), kabinet atas sampai siling, LED kekal. Bina atas v2 dan set pemasangan."""
import inspect, re
import jana_proposal_v2 as Q, jana_pemasangan as P
from jana_pemasangan import *
from jana_proposal_v2 import CSS
def pasang(n,f):
    for M in (Q,P): setattr(M,n,f)
    globals()[n]=f
def ubah(M,n,*ps):
    """Tukar sebahagian kod satu fungsi versi lama."""
    s=inspect.getsource(getattr(M,n))
    for a,b,*k in ps:
        assert s.count(a)==(k[0] if k else 1),(n,s.count(a),a); s=s.replace(a,b)
    ns={}; exec(s,M.__dict__,ns); pasang(n,ns[n])
pasang('SB_',[('B1',2491,3241),('B2',2041,2491),('B3',1111,2041),('B4',633,983)])
pasang('HB_',[('B5',705,1605),('B6',1733,2183),('B7',2183,3083)])
LT=3180       # atas kotak loft, 50 filler ke siling
RAK=410       # aras rak dalam base
pasang('LT',LT); pasang('RAK',RAK)
m_=lambda a,b:(a+b)/2
# ---------- perspektif tertutup ----------
def base_sinki(v):
    v.W(BF-2,568,633,PL,SB-6,fill=OAK2,cls='n'); v.W(BF-2,618,UE-LEG,PL,SB-8,fill='#4a4036',cls='n')
    for a,b in ((2866,3241),(2491,2866),(1576,2041),(1111,1576),(633,983)): pan(v,'S',BF,a,b,BH0,BH1)
    laci(v,'S',2041,2491,LC)
    v.W(BF,983,1111,BH0,SB-6,fill=OAK2,cls='n'); v.W(BF,3241,3258,BH0,SB-6,fill=OAK2,cls='n')
def gril(v,a,b):
    v.U(BF,a+8,b-8,95,150,fill=BLK,cls='x')
    for i in range(1,12): v.line((BF,a+8+i*36,97),(BF,a+8+i*36,148),cls='j')
def base_gas(v):
    v.U(BF-2,568,WE-LEGK,PL,SB-8,fill='#4a4036',cls='n')
    for a,b in ((568,705),(1605,1733),(3083,3124)): v.U(BF,a,b,BH0,SB-6,fill=OAK2,cls='n')
    for a,b in ((705,1155),(1155,1605),(2183,2633),(2633,3083)): pan(v,'K',BF,a,b,BH0,BH1)
    gril(v,705,1155); gril(v,1155,1605); laci(v,'K',1733,2183,LC)
pasang('base_sinki',base_sinki); pasang('base_gas',base_gas)
ubah(Q,'menara',("v.W(T+3,2300,2470,1500,1575,fill='#ddd',cls='n')","None"),
 ("v.W(420,C2[0]+8,C2[1]-8,TOP+4,TOP+22,fill=OAK2,cls='n'); box(v,2491,2751,40,420,TOP+22,TOP+262,'#fff','#e9e9e9'); v.W(421,2565,2680,TOP+80,TOP+150,fill='#555',cls='n')",
  "[box(v,a,a+w,150,330,TOP+2,TOP+h,f,g,cls='n') for a,w,h,f,g in ((2310,120,190,'#8a5a3a','#6b4329'),(2450,120,190,'#e8dcc2','#cbbd9e'),(2590,120,150,'#7f8f86','#66756d'),(2760,170,100,'#fff','#ddd'))]"))
# ---------- loft sampai siling ----------
# kod: (dinding, mula, tamat, muka pintu, pintu [(engsel, arah, lebar)])
LOF={'L1':('S',2250,3360,443,((3360,-1,370),(2990,-1,370),(2250,1,370))),'L2':('S',1065,2250,363,((1065,1,395),(1855,-1,395),(1855,1,395))),'L3':('S',415,1065,363,((415,1,325),(1065,-1,325))),
 'L4':('K',30,700,363,((700,-1,317),)),'L5':('K',704,1604,363,((704,1,450),(1604,-1,450))),'L6':('K',1608,2408,363,((1608,1,400),(2408,-1,400))),'L7':('K',2408,3208,363,((2408,1,400),(3208,-1,400))),'L8':('K',3252,4202,618,((3252,1,475),(4202,-1,475)))}
def kotakL(v,u0,u1,w0,w1,h0,h1,f,g):
    """Kotak loft tanpa muka bawah, sebab kabinet lain ada di bawahnya."""
    if v.n=='A':
        if u1<1680: v.U(u1,w0,w1,h0,h1,fill=g,cls='m')
        if u0>1680: v.U(u0,w0,w1,h0,h1,fill=g,cls='m')
        v.W(w1,u0,u1,h0,h1,fill=f,cls='m')
    else:
        if w1<2357: v.W(w1,u0,u1,h0,h1,fill=g,cls='m')
        if w0>2357: v.W(w0,u0,u1,h0,h1,fill=g,cls='m')
        v.U(u1,w0,w1,h0,h1,fill=f,cls='m')
def loft1(v,k,buka=False):
    pl,a,b,F,D=LOF[k]; c,g=(OAK,OAK2) if k=='L8' else (WHT,WHT2); q=(lambda d,h0,h1,f,g_:kotakL(v,a,b,0,d,h0,h1,f,g_)) if pl=='S' else (lambda d,h0,h1,f,g_:kotakL(v,0,d,a,b,h0,h1,f,g_))
    if k=='L2': v.P(WT,a,b,0,F,fill='#d5cfc0',cls='n')
    q(F-6,LT,H,g,g); q(F-18 if buka else F,WT,LT,c,g)
    if buka:
        P.dalam(v,pl,a+16,b-16,T+5,F-18,WT+16,LT-16,(2790,))
        for x in {'L1':(2990,),'L2':(1855,)}.get(k,()): v.W(F-20,x-9,x+9,WT,LT,fill=g,cls='n')
        for h,ar,L in sorted(D,key=lambda z:-abs(z[0]+z[1]-P.cama(v,pl))): P.pintu3(v,pl,h,F,L,ar,WT,LT,c,g)
    else:
        if k=='L4': v.U(F,30,383,WT,LT,fill=WHT2,cls='n')
        for h,ar,L in D: pan(v,pl,F,min(h,h+ar*L),max(h,h+ar*L),WT,LT,c,'bot')
pasang('LOF',LOF); pasang('loft1',loft1)
ubah(Q,'wall_sinki',("    for k,a,b in SW_:","    v.W(WDp,363,415,WB,H,fill=WHT2,cls='n')\n    for k,a,b in SW_:"),("pan(v,'S',WDp,m,b,WB,WT,WHT,'bot')","pan(v,'S',WDp,m,b,WB,WT,WHT,'bot')\n    loft1(v,'L3'); loft1(v,'L2')"))
ubah(Q,'wall_gas',("        if k=='W5': box(v,0,500,a,b,WB,WB+45,'#3a3a3a','#555')","        if k=='W5': box(v,0,500,a,b,WB,WB+45,'#3a3a3a','#555')\n        loft1(v,'L'+k[1])"))
ubah(Q,'propA',("menara(v); return v","menara(v); loft1(v,'L1'); return v"))
def atasT2(v): v.U(TF,4202,4312,WT,H,fill=OAK2,cls='n'); v.U(TF,4312,WR,HB+80,H,fill=OAK2,cls='n')
pasang('atasT2',atasT2)
ubah(Q,'tall',("v.W(TP0,0,TF+32,0,WT,fill=OAK); v.U(TF+32,TP0,TP1,0,WT,fill=OAK2)","atasT2(v); loft1(v,'L8'); v.W(TP0,0,TF+32,0,H,fill=OAK); v.U(TF+32,TP0,TP1,0,H,fill=OAK2)"))
ubah(P,'buka_wall',("pintu3(v,'S',1065,WDp,325,-1,WB,WT,WHT,WHT2)","pintu3(v,'S',1065,WDp,325,-1,WB,WT,WHT,WHT2); loft1(v,'L3',True); loft1(v,'L2',True)"),("v.W(WDp,363,415,WB,WT,","v.W(WDp,363,415,WB,H,"),("h0,WT,WHT,'bot'); continue","h0,WT,WHT,'bot'); loft1(v,'L4'); continue"),("pintu3(v,'K',h,WDp,L,ar,h0,WT,WHT,WHT2)","pintu3(v,'K',h,WDp,L,ar,h0,WT,WHT,WHT2)\n        loft1(v,'L'+k[1],True)"))
ubah(P,'buka_T3',("pintu3(v,'S',h,443,370,ar,WB,WT,WHT,WHT2)","pintu3(v,'S',h,443,370,ar,WB,WT,WHT,WHT2)\n    loft1(v,'L1',True)"))
def nasi(v):
    v.U(T+3,2560,2730,1090,1175,fill='#ddd',cls='n'); v.circ((T+4,2605,1132),9,0,fill='#777',cls='n'); v.circ((T+4,2685,1132),9,0,fill='#777',cls='n')
    box(v,60,440,2860,3120,TOP+2,TOP+242,'#fff','#e4e4e4'); v.U(441,2930,3050,TOP+70,TOP+145,fill='#555',cls='n')
pasang('nasi',nasi)
ubah(Q,'propB',("    return v","    nasi(v); return v"),("(2330,2620)","(2230,2480)"))
def kA():
    v=propA()
    komen(v,'L',412,[('L1','Loft sampai siling','Kotak berasingan atas kabinet biasa. Barang jarang guna.',(2800,443,2800)),
     ('T3','Menara alat','Oven dan dispenser dalam satu bingkai. LED di bawah.',(2990,443,2100)),
     ('','Oven','Tapak 1208 dari lantai, bawah paras bahu.',(2640,415,1330)),
     ('','Bancuh minuman','Kopi, teh, gula di bawah oven.',(2510,330,960)),
     ('B1','1 kotak, 2 pintu','Mug, botol air, jag.',(2866,BF,420)),
     ('B2','SET LACI 1','Kutleri, pinggan harian, beras. Sebelah sinki.',(2266,BF,250))])
    komen(v,'R',412,[('L2','Loft atas tingkap','Sambung kiri dan kanan, jadi satu garis penuh.',(1300,WDp,2800)),
     ('W3','Rak pinggan','Sebelah sinki. Basuh, angkat, simpan.',(720,WDp,1950)),
     ('','Rel hitam','Pisau dan gunting di dinding, tepat di tempat potong.',(870,66,1330)),
     ('','RUANG PENYEDIAAN','Antara sinki dan dapur gas, kosong. Ada LED di atas.',(900,400,TOP+15)),
     ('B4','PULL-OUT REMPAH 350','Tarik terus: rempah, minyak, sos. Tepat di tempat potong.',(808,BF,520)),
     ('B3','1 kotak, 2 pintu','Paip dan tong sampah.',(1330,BF,330)),
     ('B5','Pintu magic corner','Bucu dicapai dari sini. Lihat muka 8.',(BF,1000,420))])
    tag(v,(720,WDp,1700),'W3'); tag(v,(WDp,540,1700),'W4'); tag(v,(2805,443,1960),'T3')
    for k,a,b in SB_: tag(v,(m_(a,b),BF,650),k)
    return v
def kB():
    v=propB()
    komen(v,'L',412,[('L5','Loft sampai siling','Saluran hood naik di sini.',(WDp,1250,2800)),
     ('W5','Hood 900','Sama lebar dan sama tengah dengan 2 pintu B5.',(WDp,1250,2150)),
     ('W4','Korner atas','Barang ringan yang jarang guna.',(WDp,500,2000)),
     ('','RUANG PENYEDIAAN','Bucu kosong untuk potong.',(700,330,TOP+15)),
     ('B5','2 pintu','Kiri magic corner untuk periuk dan kuali. Kanan tong gas. Gril angin di kedua-dua pintu.',(BF,1290,330))])
    komen(v,'R',412,[('L6 L7','Loft','Barisan pintu sama lebar dengan bawah.',(WDp,2850,2850)),
     ('W6 W7','Atas tingkap','Tupperware dan makanan kering.',(WDp,2900,2200)),
     ('T1','Rumah peti sejuk','Panel dan loft oak naik sampai siling.',(TF,3900,2700)),
     ('T2','Pintu 150 sahaja','Tiada kotak. Tempat penyapu dan mop.',(TF,4277,1500)),
     ('','Rice cooker','Wap naik bebas, dekat tingkap dan meja makan. 1 soket baru.',(441,2990,TOP+190)),
     ('B6','SET LACI 2','Senduk, bekas plastik, bahan kering. Sebelah kanan dapur gas.',(BF,2050,520)),
     ('B7','1 kotak, 2 pintu','Balang, blender, multi cooker.',(BF,2720,330))])
    for k,a,b in HW_: tag(v,(WDp,m_(a,b) if k!='W4' else 540,1930 if k in('W6','W7') else 1750),k)
    for k,a,b in HB_: tag(v,(BF,m_(a,b) if k!='B6' else 1880,660),k)
    tag(v,(TF,m_(*T1),2000),'T1'); tag(v,(TF,m_(*T2),1900),'T2'); return v
# ---------- isi dalam ----------
Q.E2.HT=3400
def loftE(e,k,L):
    _,a,b,F,D=LOF[k]; t={'L1':('Set hidang raya','Stok plastik'),'L2':('Bekas kenduri','Tikar, alas meja'),'L3':('Pinggan tamu',),'L4':('Jarang guna',),'L5':('Saluran hood','Kotak kosong'),'L6':('Balang raya','Bekas kuih'),'L7':('Stok tisu','Stok kertas'),'L8':('Tong ais, khemah','Barang musim')}[k]
    modul(e,k,a,b,WT,LT,tuple((1,x) for x in t),L)
    for x in {'L1':(2990,),'L2':(1855,)}.get(k,()): e.line((x,WT),(x,LT),cls='n')
    e.R(a,b,LT,H,fill='#ff9d85',cls='n'); kod(e,k,a,b,LT)
pasang('loftE',loftE)
ubah(Q,'eA',("'W4 (muka 6)'","'W4 (muka 5)'"),("(0,2540)","(0,H)"),("    kod(e,'T3',*TW,WT)","    [loftE(e,k,L2) for k in ('L1','L2','L3')]; e.R(0,WDp,WT,LT,fill='#e8e2d4'); isi(e,0,WDp,WT,LT,'L4 (muka 5)'); d((-70,WT),(-70,LT),'800',fs=17,calc=True); d((-70,LT),(-70,H),'50',fs=15,calc=True,lab=(-70,3320))\n    rantai(d,3300,(2250,1065)); kod(e,'T3',*TW,WT)"),
 ("2440","3300",2),("modul(e,'B1',2641,3241,BH0,BH1,((130,'Sudu, uncang, kopi'),(200,'Mug, cawan harian'),(340,'Botol air, tumbler, jag')),L1)","modul(e,'B1',2491,3241,BH0,BH1,((1,'Mug, cawan, bekas makanan'),(1,'Botol air, tumbler, jag, dulang')),L1)"),
 ("modul(e,'B2',2041,2641","modul(e,'B2',2041,2491"),("; alat(e,2491,2751,TOP+22,TOP+262,'Rice cooker 260×380×240'); e.R(2300,2470,1500,1575,fill='#fff',cls='h')","; isi(e,*C2,TOP,SHF,'Kopi, teh, gula, uncang')"),
 ("(3241,2641,2041,","(3241,2491,2041,"),("983,618))","983,633))"),("modul(e,'B4',618,983,BH0,BH1,((270,'Besen, kuali besar'),(400,'Multi cooker, periuk kenduri')),L1)","modul(e,'B4',633,983,BH0,BH1,((1,'PULL-OUT Rempah, balang'),(1,'Minyak, sos, kicap')),'#e6eef8')"),("'Rak pengering 2 tingkat|","'Rak pinggan stainless|"))
s=inspect.getsource(Q.eB); i=s.index("    modul(e,'B5'"); j=s.index("    e.R(1605,1733",i); lama=s[i:j]
ubah(Q,'eB',(lama,"""    modul(e,'B5',705,1155,BH0,BH1,((1,'MAGIC CORNER|Kuali, penutup'),(1,'Periuk')),'#e6eef8')
    modul(e,'B5',1155,1605,BH0,BH1,((1,'TONG GAS|Terus atas tapak batu|Gril bawah, celah atas'),),'#e3efe9')
    modul(e,'B6',1733,2183,BH0,BH1,((130,'Senduk, sudip'),(200,'Bekas plastik, plastik'),(340,'Tepung, bahan kering')),L1)
    modul(e,'B7',2183,2633,BH0,BH1,((1,'Balang, tin, tepung'),(1,'Blender, food processor')),L1); modul(e,'B7',2633,3083,BH0,BH1,((1,'Besen, mangkuk adunan'),(1,'Multi cooker, periuk besar')),L1)
"""),("isi(e,1720,3150,900,1200,'Meja hidang. Tambah 1 soket berkembar di sini untuk blender',fs=17)","isi(e,1760,2520,900,1200,'Meja hidang kosong',fs=17); alat(e,2860,3120,TOP,TOP+240,'Rice cooker 260 × 380 × 240'); e.R(2560,2730,1090,1175,fill='#fff',cls='h'); isi(e,2520,2800,930,1070,'Soket baru',fs=15)"),
 ("(705,1155,1605,1733,2183,2633,3083)","(705,1605,1733,2183,3083)"),("2540","H",2),("2440","3300",4),("    for k,a,b in HW_: kod(e,k,a,b,WT)","    [loftE(e,k,L2) for k in ('L4','L5','L6','L7')]; loftE(e,'L8',L1); e.R(4202,4312,WT,H,fill='#ff9d85',cls='n'); e.R(4312,WR,HB+80,H,fill='#ff9d85',cls='n'); e.R(TP0,TP1,WT,H,fill='#cfae80',cls='n'); d((4400,WT),(4400,LT),'800',fs=17,calc=True); d((4400,LT),(4400,H),'50',fs=15,calc=True,lab=(4400,3320))\n    for k,a,b in HW_: kod(e,k,a,b,WT)"),("'Penyapu, mop, dulang, papan'","'Penyapu, mop, dulang, papan'") if False else ("Penyapu, mop, dulang, papan","Penyapu, mop, dulang"))
eA,eB=Q.eA,Q.eB
# ---------- perspektif terbuka ----------
def rak(v,pl,a0,a1,h,d1=430):
    p=pt3(pl); v.poly([p(a0,30,h),p(a1,30,h),p(a1,d1,h),p(a0,d1,h)],'#f3ead6','n'); v.poly([p(a0,d1,h-18),p(a1,d1,h-18),p(a1,d1,h),p(a0,d1,h)],'#d2bd95','n')
def brg(v,pl,rows):
    for a,w,d0,d1,h0,h,f,g in rows:
        if pl=='S': box(v,a,a+w,d0,d1,h0,h0+h,f,g,cls='n')
        else: box(v,d0,d1,a,a+w,h0,h0+h,f if v.n=='B' else g,g if v.n=='B' else f,cls='n')
BK=('#e9e4d8','#cfc8b6'); HJ=('#7f8f86','#66756d'); KN=('#e9d36a','#cdb84f'); BS=('#c9ccce','#a8acaf')
def dulangT(v,pl,a0,a1,d0,d1,h,isi_,t=70):
    """Bakul tarik: tapak, barang, kemudian rel depan dan sisi dekat."""
    p=pt3(pl); c=cama(v,pl); v.poly([p(a0,d0,h),p(a1,d0,h),p(a1,d1,h),p(a0,d1,h)],'#eef1f3','n'); far,near=(a0,a1) if abs(a1-c)<abs(a0-c) else (a1,a0)
    v.poly([p(far,d0,h),p(far,d1,h),p(far,d1,h+t),p(far,d0,h+t)],'#cfd5d9','n'); brg(v,pl,tuple((a,w,x,y,h+4,z,*k) for a,w,x,y,z,k in isi_))
    v.poly([p(a0,d1,h),p(a1,d1,h),p(a1,d1,h+t),p(a0,d1,h+t)],'#aeb7bd','n')
    if not a0<c<a1: v.poly([p(near,d0,h),p(near,d1,h),p(near,d1,h+t),p(near,d0,h+t)],'#bfc7cc','n')
def tarik(v):
    """Pull-out rempah B4, keluar 450."""
    f=BF+430; RD=('#8a3b2a','#6b2c1f')
    for h,H_ in ((PL+30,((660,60,600,680,260,KN),(740,60,600,680,260,RD),(820,60,600,680,240,HJ),(900,50,600,680,260,KN),(660,60,800,880,260,HJ),(740,60,800,880,250,KN),(820,60,800,880,260,RD),(900,50,800,880,240,HJ))),(PL+370,((660,60,600,680,140,RD),(740,60,600,680,140,BK),(820,60,600,680,130,KN),(900,50,600,680,140,HJ),(660,60,800,880,140,BK),(740,60,800,880,130,HJ),(820,60,800,880,140,RD),(900,50,800,880,130,BK)))):
        dulangT(v,'S',651,965,BF-40,f,h,H_)
    v.U(983,f,f+18,BH0,BH1,fill=OAK2,cls='n'); pan(v,'S',f+18,633,983,BH0,BH1)
    v.poly([(633,f,BH1),(983,f,BH1),(983,f+18,BH1),(633,f+18,BH1)],BLK,'n')
def ajaib(v):
    """Magic corner: bakul depan keluar, bakul belakang beralih ke bukaan. Pintu lutsinar supaya isi nampak."""
    for h in (PL+40,PL+340): dulangT(v,'K',735,1125,60,500,h,((770,150,180,400,150,BS),(950,140,180,400,120,('#555','#3d3d3d'))))
    for h in (PL+40,PL+340): dulangT(v,'K',735,1105,BF+20,BF+450,h,((760,150,BF+80,BF+330,150,BS),(935,150,BF+80,BF+330,130,HJ)))
    for w in (735,1105): v.tube([(BF+450,w,PL+40),(BF+450,w,PL+520)],9,'#999')
    v.poly([(BF,1137,BH0),(BF+450,1137,BH0),(BF+450,1137,BH1),(BF,1137,BH1)],'rgba(220,189,146,.28)','h')
def buka_base(v):
    A=v.n=='A'
    def isi1():
        brg(v,'S',((2560,150,150,400,PL,240,*KN),(2740,150,150,400,PL,200,*BK),(2930,90,200,380,PL,290,*HJ),(3040,90,200,380,PL,270,*BS),(3140,80,200,380,PL,290,*HJ)))
        rak(v,'S',2491,3241,RAK); brg(v,'S',((2540,150,150,390,RAK,120,'#fff','#ddd'),(2710,150,150,390,RAK,150,'#fff','#ddd'),(2890,310,150,390,RAK,130,*BK)))
    def sinki():
        v.W(SK[3],SK[0],SK[1],605,SB,fill='#cfcfcf',cls='n'); v.tube([(1650,300,605),(1650,300,540),(1650,372,512),(1650,378,PL)],26,'#ddd')
        for u in (1500,1240): box(v,u,u+215,200,520,PL+5,PL+400,*HJ,cls='n')
        box(v,1800,1990,250,480,PL+5,PL+250,*KN,cls='n')
    v.W(BF,568,633,BH0,SB-6,fill=OAK2,cls='n')
    if A: dalam(v,'S',633,983,30,550,PL,BH1+10)
    else: pan(v,'S',BF,633,983,BH0,BH1)
    if A: dalam(v,'S',2491,3241,30,550,PL,BH1+10,isi=isi1); v.W(BF,3241,3258,BH0,SB-6,fill=OAK2,cls='n')
    dalam(v,'S',1111,2041,30,550,PL,BH1+10,isi=sinki); v.W(BF,983,1111,BH0,SB-6,fill=OAK2,cls='n')
    if A:
        for h,ar,L in ((3241,-1,375),(2491,1,375)): pintu3(v,'S',h,BF,L,ar,BH0,BH1)
        unitlaci(v,'S',2041,2491)
    for h,ar,L in ((2041,-1,465),(1111,1,465)) if A else ((1111,1,465),(2041,-1,465)): pintu3(v,'S',h,BF,L,ar,BH0,BH1)
    if not A: unitlaci(v,'S',2041,2491)
    if A: tarik(v)
    def gas():
        for r,h0,h1,f in ((155,PL+5,PL+430,'#2f9e84'),(105,PL+430,PL+500,'#2f9e84'),(40,PL+500,PL+555,'#bbb')): v.poly([(300,1375-r,h0),(300,1375+r,h0),(300,1375+r,h1),(300,1375-r,h1)],f,'n')
    v.U(BF,568,705,BH0,SB-6,fill=OAK2,cls='n')
    if A: pan(v,'K',BF,705,1155,BH0,BH1); gril(v,705,1155)
    else: dalam(v,'K',705,1155,30,550,PL,BH1+20,isi=None)
    dalam(v,'K',1155,1605,10,550,PL,BH1+20,isi=gas,f='#cfcfcf',g='#c2b08f'); v.U(BF,1605,1733,BH0,SB-6,fill=OAK2,cls='n')
    if not A: ajaib(v)
    pintu3(v,'K',1605,BF,450,-1,BH0,BH1); v.U(BF,3083,3124,BH0,SB-6,fill=OAK2,cls='n')
    def isi7():
        brg(v,'K',((2240,150,150,350,PL,290,*BS),(2430,140,150,350,PL,260,'#fff','#ddd'),(2690,320,120,430,PL,250,*BS))); rak(v,'K',2183,2624,RAK); rak(v,'K',2642,3083,RAK)
        brg(v,'K',tuple((2215+i*130,105,150,300,RAK,170,*c) for i,c in enumerate((BK,KN,HJ)))+((2700,320,130,400,RAK,130,*BK),)); v.U(500,2624,2642,PL,BH1+10,fill='#d9c6a0',cls='n')
    unitlaci(v,'K',1733,2183)
    dalam(v,'K',2183,3083,30,550,PL,BH1+10,isi=isi7); pintu3(v,'K',2183,BF,450,1,BH0,BH1); pintu3(v,'K',3083,BF,450,-1,BH0,BH1)
pasang('buka_base',buka_base)
def bk(n): 
    s=inspect.getsource(getattr(P,n)); return s[s.index("    komen("):s.index("    return v")]
ubah(P,'bukaA',("buka_wall(v)","led(v); buka_wall(v)"),(bk('bukaA'),"""    komen(v,'L',412,[('L1','Loft','1 rak setiap kotak. Guna tangga kecil.',(2700,400,2900)),('T3','3 pintu 370','1 kotak 2 pintu, 1 kotak 1 pintu.',(2990,800,2000)),
      ('B1','1 rak panjang','Tiada papan tengah, senang letak dulang.',(3000,390,470)),('B2','Set laci 1','Atas kutleri, tengah pinggan, bawah beras.',(2200,1050,300))])
    komen(v,'R',412,[('L2','Loft atas tingkap','Kotak mula 10 di atas bingkai tingkap.',(1500,340,2950)),('W3','Rak pinggan','Pintu kanan dan W4 jangan dibuka serentak.',(700,200,1950)),('B3','Bawah sinki','Tiada rak, sebab paip dan tong sampah.',(1400,520,300)),
      ('B4','Pull-out rempah','2 tingkat. Botol tinggi di bawah, rempah di atas.',(808,1016,350)),('B5','Magic corner, ditunjuk tertutup','Jangan tarik serentak dengan B4.',(BF,930,300))])
"""))
ubah(P,'bukaB',(bk('bukaB'),"""    nasi(v)
    komen(v,'L',412,[('L5','Loft','Saluran hood lalu di sini.',(300,1150,2900)),('W5','Hood dan soket','Buka pintu, terus capai soket dan saluran hood.',(300,1150,2050)),('W4','Ditunjuk tertutup','Pintu kanan W3 menghalang kalau serentak.',(WDp,540,1750)),
      ('B5','Kiri: magic corner','Bakul depan keluar, bakul belakang ikut ke bukaan. Pintu dilukis lutsinar.',(BF+450,850,480)),('B5','Kanan: tong gas','Tiada kotak. Tong terus atas tapak batu, ditarik lurus ke depan.',(300,1330,250))])
    komen(v,'R',412,[('L8','Loft atas peti','Dalam 600, simpan barang paling besar.',(500,3900,2900)),('W6 W7','Atas kepala','Bawah pintu di 1800, kurang risiko terhantuk.',(500,2408,2100)),('T1','Kabinet atas peti','Dalam 600, untuk kotak besar.',(500,3900,2250)),
      ('T2','Pintu sahaja','Engsel pada kayu di dinding. Tiada kotak.',(700,4345,1500)),('B6','Set laci 2','Atas senduk, tengah plastik, bawah bahan kering.',(1068,1960,250)),
      ('B7','Rak dan papan tengah','Bakul di atas rak ganti laci. Tarik bakul, barang belakang keluar sekali.',(400,2860,470))])
"""),("buka_wall(v)","led(v); buka_wall(v)"),("v.W(TP0,0,TF+32,0,WT,fill=OAK); v.U(TF+32,TP0,TP1,0,WT,fill=OAK2)","atasT2(v); loft1(v,'L8',True); v.W(TP0,0,TF+32,0,H,fill=OAK); v.U(TF+32,TP0,TP1,0,H,fill=OAK2)"),("dalam(v,'K',T2[0]+14,T2[1]-14,30,600,PL+20,WT-16)","dalam(v,'K',T2[0]+14,T2[1]-14,30,600,10,WT-16)"))
# ---------- plan dan set pemasangan ----------
def bakul(v,buka):
    c='#cfdcea'
    kt=lambda a,b,w0,w1:(v.R(a,b,w0,w1,fill=c,cls='n'),[v.line((x,w0),(x,w1),cls='j') for x in range(a+60,b,60)])
    if buka==2: kt(40,520,735,1125); kt(590,1018,735,1105); kt(655,961,40,530); v.R(633,983,550,568,fill=PIN,cls='n')
    elif buka: kt(40,520,735,1125); kt(590,1018,735,1105); kt(655,961,540,1000); v.R(633,983,1000,1018,fill=PIN,cls='n')
    else: kt(40,520,265,680); kt(40,520,725,1125); kt(655,961,40,530)
pasang('bakul',bakul)
ubah(P,'base_plan',("kotS(v,10,980,10,550,True); v.R(28,962,16,550,fill='#fffaf0',cls='j')","kotS(v,633,983,10,550,True)"),("v.R(618,983,550,568,fill=PIN,cls='n')","v.R(633,983,550,568,fill=PIN,cls='n')"),("fl(v,568,618,550,568)","fl(v,568,633,550,568)"),("        if k!='B6': kotK","        if k!='B5': kotK"),("v.R(100,550,1587,1605,fill=KOT,cls='n')","kotK(v,235,1155,10,550,True); v.R(20,550,1587,1605,fill=KOT,cls='n'); bakul(v,buka)"),
 ("v.R(550,568,1156,1604,fill=PIN,cls='n')","v.R(550,568,706,1154,fill=PIN,cls='n'); v.R(550,568,1156,1604,fill=PIN,cls='n'); v.line((550,2633),(568,2633)); v.line((2866,550),(2866,568)); v.line((1576,550),(1576,568))"))
ubah(P,'tall_plan',("v.R(12,600,*T2,fill=KOT,cls='m'); v.R(18,600,T2[0]+18,T2[1]-18,fill='#fffaf0',cls='j')","v.R(0,600,T2[0]-18,T2[0],fill=KOT,cls='n'); v.R(550,600,T2[1]-24,T2[1],fill='#e8c98f',cls='n')"))
ubah(P,'m1',("(3258,3241,2641,2041,1111,983,618,568)","(3258,3241,2491,2041,1111,983,633,568)"),("(618,568):","(633,568):"),("bul(v,500,300,'B4')","bul(v,808,300,'B4')"),("(705,1155,1605,1733,2183,2633,3083,3124)","(705,1605,1733,2183,3083,3124)"),("d((12,4277),(618,4277),'606',calc=True)","d((0,4277),(618,4277),'618',calc=True)"),("for k,a,b in HB_: bul(v,300,(a+b)/2,k)","for k,a,b in HB_: bul(v,300,(a+b)/2 if k!='B5' else 930,k)\n    teks(v,300,1375,'GAS',18)"))
ubah(P,'m6',("v.R(2300,2940,425,825,fill='none',cls='h'); teks(v,2620,900,'Dulang rice cooker 400',18,'#444')","v.R(60,440,2860,3120,fill='none',cls='h')"))
def m5():
    v=base_plan(True); d=D2(v)
    for h,L,ar in ((3241,375,-1),(2491,375,1),(2041,465,-1),(1111,465,1)): pintu(v,'S',h,568,L,ar)
    pintu(v,'K',1155,568,450,-1)
    for h,ar in ((1605,-1),(2183,1),(3083,-1)): pintu(v,'K',h,568,450,ar)
    laciP(v,'K',1733,2183,568); laciP(v,'S',2041,2491,568)
    pintu(v,'K',FRG,700,405,1,t=60,warna='#888'); pintu(v,'K',FRG+920,700,515,-1,t=60,warna='#888'); pintu(v,'K',4352,618,150,-1)
    for k,a,b in SB_[:3]: bul(v,(a+b)/2,300,k)
    bul(v,808,300,'B4'); bul(v,300,930,'B5'); teks(v,300,1375,'GAS',18)
    for k,a,b in HB_[1:]: bul(v,300,(a+b)/2,k)
    teks(v,800,1960,'LACI 2',20,'#7a5b00'); teks(v,2266,840,'LACI 1',20,'#7a5b00'); d((2250,DW),(2250,1033),'424',calc=True) if 0 else None
    teks(v,1450,1240,'Pull-out B4 dan magic corner B5|berlanggar kalau ditarik serentak.|Tarik satu-satu.',20,'#d4002a')
    teks(v,2500,1900,'Laci terkeluar 500 dari muka pintu,|lebih kurang 450 dari tepi meja. Tinggalkan 1000|ke meja makan.||Pintu peti kiri lepas dari pintu B7.',20,'#333',False)
    return v
P.Ker.K=.5; P.Ker.q=lambda s,ps:' '.join('%.1f,%.1f'%(s.ox+d*s.K,30+(3270-h)*s.K) for d,h in ps)
def m2b():
    v=plan(False); d=D2(v); L='#f1ecdf'
    for a,b in ((2990,3360),(2250,2990)): P.kotS(v,a,b,25,425,False,L)
    for a,b in ((1855,2250),(1065,1855),(415,1065)): P.kotS(v,a,b,25,345,False,L)
    for k in ('L4','L5','L6','L7'): _,a,b,F,_D=LOF[k]; P.kotK(v,a,b,25,345,False,L)
    P.kotK(v,3252,4202,10,600); v.R(0,TF+32,TP0,TP1,fill=PIN,cls='n'); fl(v,345,363,363,383); fl(v,363,415,345,363); fl(v,600,618,4202,WR); fl(v,345,363,3208,3234)
    for k in LOF:
        w,a,b,F,_D=LOF[k]; bul(v,*(((a+b)/2+(60 if k=='L1' else 0),190) if w=='S' else (185,(a+b)/2 if k!='L4' else 540)),k)
    rt(d,'u',700,(3360,2990,2250)); rt(d,'u',700,(2250,1855,1065)); rt(d,'u',560,(1065,415)); rt(d,'w',90,(383,700)); rt(d,'w',760,(704,1604)); rt(d,'w',760,(1608,2408,3208)); rt(d,'w',760,(3252,4202,WR))
    d((2500,0),(2500,443),'443',calc=True); d((1500,0),(1500,363),'363',calc=True); d((0,2650),(363,2650),'363',calc=True); d((0,3950),(618,3950),'618',calc=True)
    teks(v,2350,1900,'Loft: aras 2380 hingga 3180.|Filler 50 dari 3180 ke siling 3230.||Setiap kotak 1 atau 2 pintu.|L1 = 740 + 370. L2 = 790 + 395.||Muka loft sama rata dengan|kabinet di bawahnya.||L8: filler atas T2 ditakik|ikut kotak 50 × 80 di dinding.',20,'#333',False); return v
ubah(P,'ker',("0,2540,fill=B)","0,H,fill=B)",2),("e.R(0,T,TILE,WT,","e.R(0,T,TILE,LT,",2),("'1. Menara alat + B2'","'1. Menara alat + B1'"),("alat(e,40,420,TOP+22,TOP+262,'Rice cooker'); e.R(28,424,TOP+4,TOP+22,fill=OAK2,cls='n')\n    for h in (620,420): e.line((550,h),(568,h),cls='n')","alat(e,150,330,TOP,TOP+190,'Kopi'); e.R(12,412,RAK-18,RAK,fill='#ddd2ba',cls='n'); d((12,460),(412,460),'400',calc=True); rak(e,25,425,WT,LT,2); e.R(425,443,WT,LT,fill=PIN,cls='n'); e.R(25,440,LT,H,fill='#ff9d85',cls='n'); d((510,WT),(510,LT),'800',calc=True); d((510,LT),(510,H),'50',calc=True,lab=(600,3205)); d((690,WT),(690,H),'850',calc=True)"),
 ("e.R(HU0+30,HU1-30,SB-30,TOP,fill='#777',cls='n')\n    for h in (620,420): e.line((550,h),(568,h),cls='n')","e.R(HU0+30,HU1-30,SB-30,TOP,fill='#777',cls='n'); e.R(12,412,RAK-18,RAK,fill='#ddd2ba',cls='n'); rak(e,25,345,WT,LT,2); e.R(345,363,WT,LT,fill=PIN,cls='n'); e.R(25,360,LT,H,fill='#ff9d85',cls='n')"),
 ("e.R(600,618,TB,WT,fill=PIN,cls='n')","e.R(600,618,TB,WT,fill=PIN,cls='n'); e.R(0,650,WT,H,fill='#ead2ab'); rak(e,0,600,WT,LT,2); e.R(600,618,WT,LT,fill=PIN,cls='n'); e.R(0,615,LT,H,fill='#ff9d85',cls='n')"),
 ("hal(o,1490,","hal(o,1700,"),("<li><b>Base:</b>","<li><b>Loft:</b> kotak 800, filler 50 ke siling. Ruang 50 tu perlu untuk angkat masuk kotak dan ikut siling tak rata.</li><li><b>Base:</b>"),("<li><b>B5 tiada papan atas.</b>","<li><b>B5 tiada papan atas.</b>"))
ubah(P,'jad',("antara B6 dan B7","antara B5 dan B6"),("Kaki batu kanan, tepi B9","Kaki batu kanan, tepi B7"),("'50 + 137'","'65 + 137'"),("masukkan kotak B4 dari bukaan dapur gas, tolak ke bucu. Lepas ni baru B3, B2, B1.","masukkan kotak magic corner 920 dari bukaan dapur gas, tolak ke dalam dan ke kiri. Lepas ni baru B4, B3, B2, B1."),("Beri ruang laci B5 dan pintu B4","Beri ruang pintu B4 dan B5"),("belakang oven dan bawah tingkap","bawah tingkap dapur gas, dan titik LED"),
 ("('F10','T3 ke tepi tingkap / tepi jubin','10 / 5','Silikon sahaja')","('F10','T3 ke tepi tingkap / tepi jubin','10 / 5','Silikon sahaja'),('F11','Atas semua loft ke siling','50','Scribe ikut siling, pasang paling akhir'),('F12','Atas T2, sebelah L8','160','Takik ikut kotak 50 × 80')"),
 ("B5, panel engsel B6, kemudian B7, B8, B9.","Panel engsel tong gas, B6, B7. Pasang rangka magic corner sebelum dapur gas diletak."),("akhir sekali kotak atas T3.","akhir sekali kotak atas T3. Loft lepas tu, ikut turutan yang sama. L2 paling akhir."),("Panel peti, T2, kotak atas peti. Baru tolak peti masuk.","Panel peti, kotak atas peti, L8, kayu engsel T2. Baru tolak peti masuk."),
 ("Pasang kayu lapik 25 di atas aras jubin","Pasang kayu lapik 25 di atas aras jubin sampai 3180"),("Saiz yang saya ubah supaya muat","Susunan base: dulu dan sekarang"),
 ("(('B3','950','930','Bukaan 2165 dulu tinggal 15 sahaja. Sekarang 35.'),('W3','690','650','Dulu 12 dari W4, terlalu rapat di bucu. Sekarang 52.'),('B7–B9','Mula 1747','Mula 1733','Supaya panel dua tiang sama saiz 128.'))","(('B1','800','750','2 pintu 375.'),('B2','400, pintu','450, 3 laci','Sama saiz dengan B6, satu senarai potong.'),('B4','970, pintu 365','350, pull-out','Bukaan terlalu kecil untuk magic corner.'),('B5 kiri','Rak','Kotak 920, magic corner','Pintu 450, sampai ke bucu.'),('B6','1 laci + pintu','3 laci','Set laci dinding dapur gas.'))"),
 ("<li>Tinggi bukaan batu","<li><b>Tinggi siling di setiap hujung dan bucu.</b> Loft perlu sekurang-kurangnya 3190. Kalau siling rendah dari tu, kotak loft dipendekkan.</li><li>Tinggi bukaan batu"))
# ---------- halaman teks ----------
def ringkas():
    b=lambda t:f'<span class="ok">{t}</span>'
    A=(('Laci','1 laci',b('2 set, 6 laci: B2 dan B6')),('Kabinet atas','Berhenti di 2380',b('Sampai siling, 8 loft')),('LED','Dibuang',b('Kekal: bawah T3, W3 dan W4')),('Bucu','Pintu dan rak',b('Magic corner di B5 kiri')),('Rempah','Dalam laci',b('Pull-out 350 di B4')),('Base lain','Pintu','Pintu, 1 kotak 1 atau 2 pintu'),('Rice cooker','Meja hidang','Sama. Tiada kabinet rapat di atasnya'))
    B=(('<b>B2, dinding sinki</b>','Sebelah kiri sinki. Basuh pinggan, terus simpan.','Kutleri / pinggan harian / beras'),('<b>B6, dinding dapur gas</b>','Tangan kanan tukang masak, dekat meja hidang.','Senduk / plastik / bahan kering'))
    C=(('Loft tinggi, mula 2380','Simpan barang jarang guna sahaja. Perlu tangga kecil. Barang harian duduk bawah 2380.'),('Pintu panjang sampai siling boleh melengkung','Loft kotak dan pintu berasingan, tinggi 800. Pintu bawah pun 800, jadi dua barisan seimbang.'),
       ('Siling tak rata','Filler 50 di atas loft, scribe ikut siling. Tutup habuk sekali.'),('Pull-out B4 dan magic corner B5 bertembung','Tarik satu-satu. Bila satu tertutup, yang lain keluar penuh.'),
       ('Loft berat','Skru setiap kotak ke dinding melalui lapik 25. Jangan tumpang berat pada kabinet bawah sahaja.'),
       ('Tingkap sinki dekat dengan loft L2','Bawah kotak 2400, bingkai tingkap 2390. Pastikan daun tingkap tak buka ke dalam.'),('Saluran hood','Lalu dalam W5 dan L5. Tebuk lubang sebelum pasang loft.'),
       ('Wayar LED','Driver dalam W3 dan T3, tarik wayar sebelum kotak dipasang.'),('Oven dan dispenser kongsi satu soket','Wireman semak beban dulu. Kalau tak lepas, tambah soket di belakang oven.'))
    return '<div class="pg nt2"><h1>1. Versi 4: dua set laci, kabinet sampai siling</h1><div class="col2"><div><h2>Apa yang berubah</h2>'+tb(('Perkara','Versi 3','Sekarang'),A,(22,30,48))+'</div><div><h2>Dua set laci, saiz sama (450, muka 130 / 200 / 340)</h2>'+tb(('Tempat','Sebab','Isi atas / tengah / bawah'),B,(26,40,34))+'<p>Kos laci terkawal: dua kotak yang sama, satu senarai potong, satu jenis rel.</p></div></div><h2>Masalah yang mungkin timbul dan penyelesaian</h2>'+tb(('Masalah','Penyelesaian'),C,(32,68))+'</div>'
def bucu():
    o=[]
    for buka,t in ((False,'Tertutup'),(2,'Magic corner ditarik keluar')):
        v=P.base_plan(buka); d=D2(v)
        if not buka:
            f=dict(fs=13); d((1080,235),(1080,1155),'920',calc=True,**f); d((720,705),(720,1155),'pintu 450',calc=True,**f); d((983,740),(633,740),'350',calc=True,**f); d((300,10),(300,235),'225 ruang mati',calc=True,lab=(450,120),**f); d((10,1230),(550,1230),'540',calc=True,**f)
            teks(v,280,470,'Bakul|belakang',13); teks(v,280,925,'Bakul|depan',13); teks(v,808,300,'Pull-out|rempah',13); teks(v,300,1400,'GAS',13)
        else:
            teks(v,810,890,'Bakul|depan',13); teks(v,280,930,'Bakul belakang|beralih ke bukaan',13); teks(v,808,300,'B4|mesti tutup',13); teks(v,300,1400,'GAS',13)
            v.o=[x for x in v.o]; pintu(v,'K',1155,568,450,-1); teks(v,900,1300,'B4 dan bakul depan|guna ruang yang sama.|Tarik satu-satu.',12,'#d4002a')
        o.append(f'<div style="flex:0 0 84mm"><h2>{t}</h2><svg viewBox="905 95 535 590" width="84mm" height="92.6mm">{"".join(v.o)}</svg></div>')
    ok=lambda t:f'<span class="ok">{t}</span>'; a=lambda u,t:f'<a href="{u}">{t}</a>'
    T=(('Lebar kotak','900',ok('920')),('Lebar dalam','860 bakul',ok('884')),('Pintu','min 450',ok('450')),('Dalam (depth)','500 hingga 520',ok('lebih kurang 525')),('Tinggi dalam','530 hingga 620',ok('637 bawah badan dapur gas')))
    L=(('<b>Magic corner, pilihan 1</b>',a('https://www.gogges.com/products/magic-corner-basket-with-soft-closing-slide','Gogges: Magic Corner Basket With Soft Closing Slide'),'Kotak 900. Bakul 860 × 500 × 530. Ada bukaan kiri atau kanan.'),
       ('Magic corner, pilihan 2',a('https://www.buildexsmart.com.my/showproducts/productid/5439760/cid/567933/ag-magic-corner-basket-900mm/','Buildex Smart: AG Magic Corner Basket 900mm'),'Kotak 900, pintu min 450.'),
       ('<b>Pull-out rempah</b>',a('https://www.tenconhardware.com/showproducts/productid/3014879/cid/306475/multifunction-three-layers-pull-out-basket-300mm-350mm/','Tencon: Three Layers Pull Out Basket 350mm, IF-PTJS025A-CH'),'Kotak 350, soft close. Minta helaian saiz: dalam dan tinggi tak ditulis.'))
    return '<div class="pg nt2"><h1>8. Magic corner dan pull-out rempah</h1><div style="display:flex;gap:6mm">'+''.join(o)+'<div style="flex:1"><h2>Muat atau tidak?</h2>'+tb(('Perkara (mm)','Produk perlu','Kabinet kita'),T,(32,32,36))+'<p style="margin:0"><b>Kenapa bukan dari B4?</b> Bukaan B4 di antara tiang batu dan bucu cuma 365. Magic corner perlu pintu 450. Pintu kiri B5 ada 450, dan kotaknya boleh masuk ke belakang bucu.</p></div></div><h2 style="margin-top:3mm">Produk cadangan</h2>'+tb(('Barang','Link','Saiz yang ditulis penjual'),L,(20,42,38))+'<h2 class="bad">Beli dulu, baru potong kotak</h2><ul><li>Beritahu penjual: bila berdiri di depan pintu, ruang mati di sebelah <b>KIRI</b>, pintu di kanan, engsel di kanan. Minta mereka sahkan kod kiri atau kanan.</li><li>Had berat sesetengah model cuma 5 hingga 7 kg setiap bakul. Jangan letak batu lesung atau periuk besi berat.</li><li>Pastikan badan dapur gas dan kepingan logam tak turun lebih 130 dari atas meja.</li></ul></div>'
def modulan():
    B=(('B1','750 × 690 × 540','2 pintu 375','1 rak'),('<b>B2</b>','450 × 690 × 540','<b>3 laci</b>','130 / 200 / 340'),('B3','930 × 690 × 540','2 pintu 465','Tiada rak dan belakang'),('<b>B4</b>','350 × 690 × 540','1 muka 350','<b>Pull-out rempah</b> 2 atau 3 tingkat'),
       ('<b>B5 kiri</b>','920 × 690 × 540','1 pintu 450 + gril','<b>Magic corner 900</b>'),('B5 kanan','450 bukaan, tiada kotak','1 pintu 450 + gril','Tong gas'),('<b>B6</b>','450 × 690 × 540','<b>3 laci</b>','130 / 200 / 340'),('B7','900 × 690 × 540','2 pintu 450','2 rak + papan tengah'))
    Tt=(('T1','950 dalam × 520','2 pintu 475','1 rak atas peti'),('T2','150 bukaan','1 pintu','Tiada kotak'),('T3 bawah','1110 × 720 × 400','Terbuka','1 papan tegak, 1 rak oven'),('T3 atas','740 + 370 × 800 × 400','2 pintu + 1 pintu','2 rak'))
    W=(('W3','650 × 800 × 320','2 pintu 325','Rak pinggan stainless'),('W4','670 × 800 × 320','1 pintu 317 + panel','2 rak'),('W5','900 × 755 × 320','2 pintu 450','Hood slim 900 di bawah'),('W6, W7','800 × 580 × 320','2 pintu 400','1 rak'))
    L=(('L1','740 + 370 × 800 × 400','2 pintu + 1 pintu','1 rak'),('L2','790 + 395 × 780 × 320','2 pintu + 1 pintu','1 rak'),('L3','650 × 800 × 320','2 pintu 325','1 rak'),('L4','670 × 800 × 320','1 pintu 317 + panel','1 rak'),('L5','900 × 800 × 320','2 pintu 450','Saluran hood'),('L6, L7','800 × 800 × 320','2 pintu 400','1 rak'),('L8','950 × 800 × 600','2 pintu 475','1 rak'))
    h=('Kod','L × T × D (mm)','Bukaan','Dalam'); w=(12,32,26,30)
    return '<div class="pg nt2" style="font-size:8pt"><h1>9. Senarai modul</h1><div class="col2"><div><h2>Base</h2>'+tb(h,B,w)+'<h2>Tall</h2>'+tb(h,Tt,w)+'</div><div><h2>Wall</h2>'+tb(h,W,w)+'<h2>Loft (atas 2380 sampai siling)</h2>'+tb(h,L,w)+'</div></div><h2 class="bad">Sahkan sebelum potong</h2><ul><li>Tinggi siling di setiap bucu. Ukuran sekarang 3230, dari satu tempat sahaja.</li><li>Tong gas: tinggi dengan kepala kurang dari 640, garis pusat kurang dari 400. Badan dapur gas turun tak lebih 130.</li><li>Tinggi bukaan batu sekurang-kurangnya 697. Tingkap dapur gas ke dinding 1172 masih kiraan.</li></ul></div>'
if __name__=='__main__':
    ket='Unit: mm &nbsp; Biru = saiz cadangan &nbsp; Merah = ukuran site'; bt='B = base &nbsp; W = wall &nbsp; T = tall &nbsp; Rujuk muka 9 untuk saiz'; n=[0]
    def pp(v,t,k=''):
        n[0]+=1; return pg([re.sub(r'url\(#([^)]+)\)',rf'url(#\1_{n[0]})',re.sub(r'id="([^"]+)"',rf'id="\1_{n[0]}"',s)) for s in persp(v)],-440,392,2320,1400,t,k)
    lan=ringkas()+pp(kA(),'2. Dinding sinki: tertutup',bt)+pp(kB(),'3. Dinding dapur gas: tertutup',bt)+pg(eA().o,-160,0,1800,1190,'4. Isi dalam: dinding sinki',ket)+pg(eB().o,-160,0,1800,1190,'5. Isi dalam: dinding dapur gas',ket)+pp(P.bukaA(),'6. Dinding sinki: terbuka')+pp(P.bukaB(),'7. Dinding dapur gas: terbuka')+bucu()+modulan()
    pot=''.join((hal(P.m1().o,VH,'1. Plan base: susunan, filler dan kedalaman',KET),hal(P.m2().o,VH,'2. Plan wall: susunan dan kedalaman',KET),hal(m2b().o,VH,'2B. Plan loft: atas 2380 sampai siling',KET),P.ker(),tiang(),P.jad(),hal(m5().o,VH,'6. Plan base: semua terbuka','Merah = berlanggar'),hal(P.m6().o,VH,'7. Plan wall: semua terbuka','Merah = berlanggar')))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
        for f,c,h in (('dapur-2-proposal-v4',CSS,lan),('dapur-2-pemasangan-v4',CSS_P,pot)):
            g=b.new_page(); g.set_content(f'<meta charset=utf-8><style>{c}</style>'+h); g.pdf(path=f'{OUT}/{f}.pdf',prefer_css_page_size=True,print_background=True)
        b.close()
