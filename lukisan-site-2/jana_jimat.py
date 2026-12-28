"""Dapur 2, versi 3 (jimat kos): satu laci sahaja, base lain pintu + rak. Bina atas v2 dan set pemasangan."""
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
    for a,b in ps:
        assert s.count(a)==1,(n,s.count(a),a); s=s.replace(a,b)
    ns={}; exec(s,M.__dict__,ns); pasang(n,ns[n])
pasang('SB_',[('B1',2441,3241),('B2',2041,2441),('B3',1111,2041),('B4',618,983)])
pasang('HB_',[('B5',705,1605),('B6',1733,2183),('B7',2183,3083)])
LH=570        # bawah muka laci tunggal (muka 180)
RAK=410       # aras rak dalam base
pasang('LH',LH); pasang('RAK',RAK)
m_=lambda a,b:(a+b)/2
# ---------- perspektif tertutup ----------
def base_sinki(v):
    v.W(BF-2,568,618,PL,SB-6,fill=OAK2,cls='n'); v.W(BF-2,618,UE-LEG,PL,SB-8,fill='#4a4036',cls='n')
    for a,b in ((2841,3241),(2441,2841),(2041,2441),(1576,2041),(1111,1576),(618,983)): pan(v,'S',BF,a,b,BH0,BH1)
    v.W(BF,983,1111,BH0,SB-6,fill=OAK2,cls='n'); v.W(BF,3241,3258,BH0,SB-6,fill=OAK2,cls='n')
def gril(v,a,b):
    v.U(BF,a+8,b-8,95,150,fill=BLK,cls='x')
    for i in range(1,12): v.line((BF,a+8+i*36,97),(BF,a+8+i*36,148),cls='j')
def base_gas(v):
    v.U(BF-2,568,WE-LEGK,PL,SB-8,fill='#4a4036',cls='n')
    for a,b in ((568,705),(1605,1733),(3083,3124)): v.U(BF,a,b,BH0,SB-6,fill=OAK2,cls='n')
    for a,b in ((705,1155),(1155,1605),(2183,2633),(2633,3083)): pan(v,'K',BF,a,b,BH0,BH1)
    gril(v,705,1155); gril(v,1155,1605); pan(v,'K',BF,1733,2183,BH0,LH); pan(v,'K',BF,1733,2183,LH,BH1)
pasang('base_sinki',base_sinki); pasang('base_gas',base_gas); pasang('led',lambda v:None)
ubah(Q,'menara',("v.W(T+3,2300,2470,1500,1575,fill='#ddd',cls='n')","None"),
 ("v.W(420,C2[0]+8,C2[1]-8,TOP+4,TOP+22,fill=OAK2,cls='n'); box(v,2491,2751,40,420,TOP+22,TOP+262,'#fff','#e9e9e9'); v.W(421,2565,2680,TOP+80,TOP+150,fill='#555',cls='n')",
  "[box(v,a,a+w,150,330,TOP+2,TOP+h,f,g,cls='n') for a,w,h,f,g in ((2310,120,190,'#8a5a3a','#6b4329'),(2450,120,190,'#e8dcc2','#cbbd9e'),(2590,120,150,'#7f8f86','#66756d'),(2760,170,100,'#fff','#ddd'))]"),
 ("v.line((C2[0]+10,F-20,WB-5),(C2[1]-10,F-20,WB-5),cls='led'); v.line((C1[0]+10,F-20,WB-5),(C1[1]-10,F-20,WB-5),cls='led')","pass"))
def nasi(v):
    v.U(T+3,2560,2730,1090,1175,fill='#ddd',cls='n'); v.circ((T+4,2605,1132),9,0,fill='#777',cls='n'); v.circ((T+4,2685,1132),9,0,fill='#777',cls='n')
    box(v,60,440,2860,3120,TOP+2,TOP+242,'#fff','#e4e4e4'); v.U(441,2930,3050,TOP+70,TOP+145,fill='#555',cls='n')
pasang('nasi',nasi)
ubah(Q,'propB',("    return v","    nasi(v); return v"),("(2330,2620)","(2230,2480)"))
def kA():
    v=propA()
    komen(v,'L',412,[('T3','Menara alat','Oven dan dispenser dalam satu bingkai. Guna soket sedia ada.',(2800,443,2150)),
     ('','Oven','Tapak 1208 dari lantai, bawah paras bahu.',(2640,415,1330)),
     ('','Bancuh minuman','Kopi, teh, gula di bawah oven. Sebelah dispenser.',(2510,330,960)),
     ('B1','2 pintu + rak','Mug dan pinggan di atas. Botol air dan jag di bawah.',(2841,BF,420)),
     ('B2','1 pintu, 1 rak','Tong beras, dekat sinki untuk basuh beras.',(2241,BF,250))])
    komen(v,'R',412,[('W3','Rak pinggan','Sebelah sinki. Basuh, angkat, simpan.',(720,WDp,1950)),
     ('','Rel hitam','Pisau dan gunting di dinding, jadi tak perlu laci di sini.',(870,66,1330)),
     ('','RUANG PENYEDIAAN','Antara sinki dan dapur gas, kosong.',(900,400,TOP+15)),
     ('B4','1 pintu, 1 rak','Multi cooker, periuk kenduri.',(800,BF,520)),
     ('B3','2 pintu, tiada rak','Paip dan tong sampah.',(1330,BF,330)),
     ('B5','2 pintu bawah dapur gas','Lihat muka 3.',(BF,1000,420))])
    tag(v,(720,WDp,1700),'W3'); tag(v,(WDp,540,1700),'W4'); tag(v,(2805,443,1960),'T3')
    for k,a,b in SB_: tag(v,(m_(a,b),BF,650),k)
    return v
def kB():
    v=propB()
    komen(v,'L',412,[('W5','Hood 900','Sama lebar dan sama tengah dengan 2 pintu B5.',(WDp,1250,2150)),
     ('W4','Korner atas','Barang ringan yang jarang guna.',(WDp,500,2000)),
     ('','RUANG PENYEDIAAN','Bucu kosong untuk potong.',(700,330,TOP+15)),
     ('B5','2 pintu bawah dapur gas','Kiri rak periuk dan kuali. Kanan tong gas. Gril angin di kedua-dua pintu, jadi nampak seimbang.',(BF,1290,330))])
    komen(v,'R',412,[('W6 W7','Atas tingkap','Tupperware dan makanan kering.',(WDp,2900,2200)),
     ('T1','Rumah peti sejuk','Kabinet atas untuk barang besar.',(TF,3900,2150)),
     ('T2','Pintu 150 sahaja','Tiada kotak. Tempat penyapu dan mop.',(TF,4277,1500)),
     ('','Rice cooker','Wap naik bebas, dekat tingkap dan meja makan. 1 soket baru.',(441,2990,TOP+190)),
     ('B6','SATU-SATUNYA LACI','Sudu, senduk, sudip. Tangan kanan tukang masak, dekat meja hidang.',(BF,2050,650)),
     ('B6','Pintu bawah laci','Minyak, sos, rempah dalam bakul.',(BF,2050,400)),
     ('B7','2 pintu + rak','Balang, tin, blender, periuk besar.',(BF,2720,330))])
    for k,a,b in HW_: tag(v,(WDp,m_(a,b) if k!='W4' else 540,1930 if k in('W6','W7') else 1750),k)
    for k,a,b in HB_: tag(v,(BF,m_(a,b) if k!='B6' else 1880,660),k)
    tag(v,(TF,m_(*T1),2000),'T1'); tag(v,(TF,m_(*T2),1900),'T2'); return v
# ---------- isi dalam ----------
ubah(Q,'eA',("'W4 (muka 6)'","'W4 (muka 5)'"),("    modul(e,'B1',2641,3241,BH0,BH1,((130,'Sudu, uncang, kopi'),(200,'Mug, cawan harian'),(340,'Botol air, tumbler, jag')),L1)\n","    modul(e,'B1',2841,3241,BH0,BH1,((1,'Mug, cawan harian'),(1,'Botol air, tumbler, jag')),L1); modul(e,'B1',2441,2841,BH0,BH1,((1,'Pinggan harian'),(1,'Bekas besar, dulang')),L1)\n"),
 ("    modul(e,'B2',2041,2641,BH0,BH1,((130,'Kutleri'),(200,'Pinggan, mangkuk harian'),(340,'Tong beras 10 kg')),L1)\n","    modul(e,'B2',2041,2441,BH0,BH1,((1,'Besen, ayak, tapis'),(1,'Tong beras 10 kg')),L1)\n"),
 ("; alat(e,2491,2751,TOP+22,TOP+262,'Rice cooker 260×380×240'); e.R(2300,2470,1500,1575,fill='#fff',cls='h')","; isi(e,*C2,TOP,SHF,'Kopi, teh, gula, uncang')"),
 ("rantai(d,-85,(3241,2641,2041,1111,983,618))","rantai(d,-85,(3241,2441,2041,1111,983,618))"),("'1208',fs=15,calc=True,t=.93","'1208',fs=15,calc=True,t=.93"),
 ("'Rak pengering 2 tingkat|Pinggan, gelas, mangkuk|Dulang titis di bawah'","'Rak pinggan stainless|Pinggan, gelas, mangkuk|Dulang titis di bawah'") if "'Rak pengering 2 tingkat|" in inspect.getsource(Q.eA) and False else ("'Rak pengering 2 tingkat|","'Rak pinggan stainless|"))
s=inspect.getsource(Q.eB); i=s.index("    modul(e,'B5'"); j=s.index("    e.R(1605,1733",i); lama=s[i:j]
ubah(Q,'eB',(lama,"""    modul(e,'B5',705,1155,BH0,BH1,((1,'Kuali, periuk harian'),(1,'Periuk sederhana, penutup')),L1)
    modul(e,'B5',1155,1605,BH0,BH1,((1,'TONG GAS|Terus atas tapak batu|Gril bawah, celah atas'),),'#e3efe9')
    modul(e,'B6',1733,2183,BH0,BH1,((180,'LACI: sudu, garpu, senduk, sudip'),(210,'Rempah, bakul'),(280,'Minyak, sos, kicap (berdiri)')),L1); e.R(1733,2183,LH,BH1,fill='none',cls='m')
    modul(e,'B7',2183,2633,BH0,BH1,((1,'Balang, tin, tepung'),(1,'Blender, food processor')),L1); modul(e,'B7',2633,3083,BH0,BH1,((1,'Mangkuk adunan, plastik'),(1,'Periuk besar')),L1)
"""),("isi(e,1720,3150,900,1200,'Meja hidang. Tambah 1 soket berkembar di sini untuk blender',fs=17)","isi(e,1760,2520,900,1200,'Meja hidang kosong',fs=17); alat(e,2860,3120,TOP,TOP+240,'Rice cooker 260 × 380 × 240'); e.R(2560,2730,1090,1175,fill='#fff',cls='h'); isi(e,2520,2800,930,1070,'Soket baru',fs=15)"),
 ("(705,1155,1605,1733,2183,2633,3083)","(705,1605,1733,2183,3083)"),("'Penyapu, mop, dulang, papan'","'Penyapu, mop, dulang, papan'") if False else ("Penyapu, mop, dulang, papan","Penyapu, mop, dulang"))
eA,eB=Q.eA,Q.eB
# ---------- perspektif terbuka ----------
def rak(v,pl,a0,a1,h,d1=430):
    p=pt3(pl); v.poly([p(a0,30,h),p(a1,30,h),p(a1,d1,h),p(a0,d1,h)],'#f3ead6','n'); v.poly([p(a0,d1,h-18),p(a1,d1,h-18),p(a1,d1,h),p(a0,d1,h)],'#d2bd95','n')
def brg(v,pl,rows):
    for a,w,d0,d1,h0,h,f,g in rows:
        if pl=='S': box(v,a,a+w,d0,d1,h0,h0+h,f,g,cls='n')
        else: box(v,d0,d1,a,a+w,h0,h0+h,f if v.n=='B' else g,g if v.n=='B' else f,cls='n')
BK=('#e9e4d8','#cfc8b6'); HJ=('#7f8f86','#66756d'); KN=('#e9d36a','#cdb84f'); BS=('#c9ccce','#a8acaf')
def buka_base(v):
    A=v.n=='A'
    def isi1():
        v.W(500,2832,2850,PL,BH1+10,fill='#d9c6a0',cls='n')
        brg(v,'S',((2490,130,150,400,PL,200,*BK),(2650,150,150,400,PL,240,*KN),(2880,100,200,380,PL,290,*HJ),(3000,100,200,380,PL,270,*BS),(3110,90,200,380,PL,290,*HJ)))
        rak(v,'S',2441,2832,RAK); rak(v,'S',2850,3241,RAK); brg(v,'S',((2480,150,150,390,RAK,120,'#fff','#ddd'),(2660,150,150,390,RAK,150,'#fff','#ddd'),(2880,310,150,390,RAK,130,*BK)))
    def isi2():
        brg(v,'S',((2110,260,150,430,PL,280,*BS),)); rak(v,'S',2041,2441,RAK); brg(v,'S',((2100,270,130,390,RAK,150,*HJ),))
    def sinki():
        v.W(SK[3],SK[0],SK[1],605,SB,fill='#cfcfcf',cls='n'); v.tube([(1650,300,605),(1650,300,540),(1650,372,512),(1650,378,PL)],26,'#ddd')
        for u in (1500,1240): box(v,u,u+215,200,520,PL+5,PL+400,*HJ,cls='n')
        box(v,1800,1990,250,480,PL+5,PL+250,*KN,cls='n')
    def isi4(): brg(v,'S',((650,290,120,430,PL,270,*BS),)); rak(v,'S',618,983,RAK)
    v.W(BF,568,618,BH0,SB-6,fill=OAK2,cls='n')
    if A: dalam(v,'S',618,983,30,550,PL,BH1+10,isi=isi4)
    else: pan(v,'S',BF,618,983,BH0,BH1)
    if A: dalam(v,'S',2441,3241,30,550,PL,BH1+10,isi=isi1); v.W(BF,3241,3258,BH0,SB-6,fill=OAK2,cls='n')
    dalam(v,'S',2041,2441,30,550,PL,BH1+10,isi=isi2); dalam(v,'S',1111,2041,30,550,PL,BH1+10,isi=sinki); v.W(BF,983,1111,BH0,SB-6,fill=OAK2,cls='n')
    D=[(2441,-1,400),(2041,-1,465),(1111,1,465)]+([(3241,-1,400),(2441,1,400),(983,-1,365)] if A else [])
    for h,ar,L in sorted(D,key=lambda q:-abs(q[0]+q[1]-cama(v,'S'))): pintu3(v,'S',h,BF,L,ar,BH0,BH1)
    def periuk():
        brg(v,'K',((770,300,130,430,PL,200,*BS),)); rak(v,'K',723,1146,RAK); brg(v,'K',((760,150,130,390,RAK,150,*BS),(940,170,130,390,RAK,120,'#555','#3d3d3d')))
    def gas():
        for r,h0,h1,f in ((155,PL+5,PL+430,'#2f9e84'),(105,PL+430,PL+500,'#2f9e84'),(40,PL+500,PL+555,'#bbb')): v.poly([(300,1375-r,h0),(300,1375+r,h0),(300,1375+r,h1),(300,1375-r,h1)],f,'n')
    v.U(BF,568,705,BH0,SB-6,fill=OAK2,cls='n')
    if A: pan(v,'K',BF,705,1155,BH0,BH1); gril(v,705,1155)
    else: dalam(v,'K',705,1155,30,550,PL,BH1+20,isi=periuk)
    dalam(v,'K',1155,1605,10,550,PL,BH1+20,isi=gas,f='#cfcfcf',g='#c2b08f'); v.U(BF,1605,1733,BH0,SB-6,fill=OAK2,cls='n')
    if not A: pintu3(v,'K',705,BF,450,1,BH0,BH1)
    pintu3(v,'K',1605,BF,450,-1,BH0,BH1); v.U(BF,3083,3124,BH0,SB-6,fill=OAK2,cls='n')
    def isi6(): brg(v,'K',tuple((1790+i*85,60,250,330,PL,250,*c) for i,c in enumerate((KN,HJ,('#8a3b2a','#6b2c1f'),KN)))); rak(v,'K',1733,2183,365); brg(v,'K',((1780,360,130,400,365,110,*BK),))
    def isi7():
        brg(v,'K',((2240,150,150,350,PL,290,*BS),(2430,140,150,350,PL,260,'#fff','#ddd'),(2690,320,120,430,PL,250,*BS))); rak(v,'K',2183,2624,RAK); rak(v,'K',2642,3083,RAK)
        brg(v,'K',tuple((2215+i*130,105,150,300,RAK,170,*c) for i,c in enumerate((BK,KN,HJ)))+((2700,320,130,400,RAK,130,*BK),)); v.U(500,2624,2642,PL,BH1+10,fill='#d9c6a0',cls='n')
    dalam(v,'K',1733,2183,30,550,PL,BH1+10,isi=isi6); pintu3(v,'K',1733,BF,450,1,BH0,LH); laci3(v,'K',1733,2183,LH,BH1,450)
    dalam(v,'K',2183,3083,30,550,PL,BH1+10,isi=isi7); pintu3(v,'K',2183,BF,450,1,BH0,BH1); pintu3(v,'K',3083,BF,450,-1,BH0,BH1)
pasang('buka_base',buka_base)
def bk(n): 
    s=inspect.getsource(getattr(P,n)); return s[s.index("    komen("):s.index("    return v")]
ubah(P,'bukaA',(bk('bukaA'),"""    komen(v,'L',412,[('T3','3 pintu 370','Rak dalam. Guna soft-close, elak terhantuk.',(2990,800,2000)),
      ('B1','Rak setiap sebelah','Papan tengah tahan rak, jadi rak tak melendut.',(3000,390,470)),('B2','Tong beras di bawah','Engsel di kiri, pintu tak halang sinki.',(2200,430,200))])
    komen(v,'R',412,[('W3','Rak pinggan','Pintu kanan dan W4 jangan dibuka serentak.',(700,200,1950)),('B3','Bawah sinki','Tiada rak, sebab paip dan tong sampah.',(1400,520,300)),
      ('B4','Bucu','Engsel di sebelah tiang, tangan boleh masuk ke bucu.',(975,900,420)),('B5','Pintu kiri ditunjuk tertutup','Berlanggar dengan B4 kalau serentak. Buka satu-satu.',(BF,930,300))])
"""))
ubah(P,'bukaB',(bk('bukaB'),"""    nasi(v)
    komen(v,'L',412,[('W5','Hood dan soket','Buka pintu, terus capai soket dan saluran hood.',(300,1150,2050)),('W4','Ditunjuk tertutup','Pintu kanan W3 menghalang kalau serentak.',(WDp,540,1750)),
      ('B5','Kiri: periuk dan kuali','1 rak. Ada papan pemisah dari tong gas.',(400,900,480)),('B5','Kanan: tong gas','Tiada kotak. Tong terus atas tapak batu, ditarik lurus ke depan.',(300,1330,250))])
    komen(v,'R',412,[('W6 W7','Atas kepala','Bawah pintu di 1800, kurang risiko terhantuk.',(500,2408,2100)),('T1','Kabinet atas peti','Dalam 600, untuk kotak besar.',(500,3900,2250)),
      ('T2','Pintu sahaja','Engsel pada kayu di dinding. Tiada kotak.',(700,4345,1500)),('B6','Laci tunggal','Kutleri di depan, senduk panjang di belakang.',(1000,1960,650)),
      ('B7','Rak dan papan tengah','Bakul di atas rak ganti laci. Tarik bakul, barang belakang keluar sekali.',(400,2860,470))])
"""),("dalam(v,'K',T2[0]+14,T2[1]-14,30,600,PL+20,WT-16)","dalam(v,'K',T2[0]+14,T2[1]-14,30,600,10,WT-16)"))
# ---------- plan dan set pemasangan ----------
ubah(P,'base_plan',("        if k!='B6': kotK","        if k!='B5': kotK"),("v.R(100,550,1587,1605,fill=KOT,cls='n')","[v.R(20,550,a,a+18,fill=KOT,cls='n') for a in (705,1146,1587)]; v.R(30,430,723,1146,fill='none',cls='h')"),
 ("v.R(550,568,1156,1604,fill=PIN,cls='n')","v.R(550,568,706,1154,fill=PIN,cls='n'); v.R(550,568,1156,1604,fill=PIN,cls='n'); v.line((550,2633),(568,2633)); v.line((2841,550),(2841,568)); v.line((1576,550),(1576,568))"))
ubah(P,'tall_plan',("v.R(12,600,*T2,fill=KOT,cls='m'); v.R(18,600,T2[0]+18,T2[1]-18,fill='#fffaf0',cls='j')","v.R(0,600,T2[0]-18,T2[0],fill=KOT,cls='n'); v.R(550,600,T2[1]-24,T2[1],fill='#e8c98f',cls='n')"))
ubah(P,'m1',("(3258,3241,2641,2041,1111,983,618,568)","(3258,3241,2441,2041,1111,983,618,568)"),("(705,1155,1605,1733,2183,2633,3083,3124)","(705,1605,1733,2183,3083,3124)"),("d((12,4277),(618,4277),'606',calc=True)","d((0,4277),(618,4277),'618',calc=True)"),("for k,a,b in HB_: bul(v,300,(a+b)/2,k)","for k,a,b in HB_: bul(v,300,(a+b)/2 if k!='B5' else 930,k)\n    teks(v,300,1375,'GAS',18)"))
ubah(P,'m6',("v.R(2300,2940,425,825,fill='none',cls='h'); teks(v,2620,900,'Dulang rice cooker 400',18,'#444')","v.R(60,440,2860,3120,fill='none',cls='h')"))
def m5():
    v=base_plan(True); d=D2(v)
    for h,L,ar in ((3241,400,-1),(2441,400,1),(2441,400,-1),(2041,465,-1),(1111,465,1),(983,365,-1)): pintu(v,'S',h,568,L,ar)
    pintu(v,'K',705,568,450,1,merah=True)
    for h,ar in ((1605,-1),(1733,1),(2183,1),(3083,-1)): pintu(v,'K',h,568,450,ar)
    laciP(v,'K',1733,2183,568,450)
    pintu(v,'K',FRG,700,405,1,t=60,warna='#888'); pintu(v,'K',FRG+920,700,515,-1,t=60,warna='#888'); pintu(v,'K',4352,618,150,-1)
    for k,a,b in SB_[:3]: bul(v,(a+b)/2,300,k)
    bul(v,500,300,'B4'); bul(v,300,930,'B5','#d4002a'); teks(v,300,1375,'GAS',18)
    for k,a,b in HB_[1:]: bul(v,300,(a+b)/2,k)
    teks(v,790,1960,'LACI',20,'#7a5b00'); d((2250,DW),(2250,1033),'424',calc=True) if 0 else None
    teks(v,1450,1240,'Pintu B4 dan pintu kiri B5 berlanggar|kalau dibuka serentak. Buka satu-satu.',20,'#d4002a')
    teks(v,2500,1900,'Pintu dan laci terkeluar 400 hingga 425|dari tepi meja. Tinggalkan 1000|ke meja makan.||Pintu kiri kanan tiang batu buka|membelakangi tiang, jadi tak berlanggar.||Pintu peti kiri lepas dari pintu B7.',20,'#333',False)
    return v
ubah(P,'ker',("'1. Menara alat + B2'","'1. Menara alat + B1'"),("alat(e,40,420,TOP+22,TOP+262,'Rice cooker'); e.R(28,424,TOP+4,TOP+22,fill=OAK2,cls='n')\n    for h in (620,420): e.line((550,h),(568,h),cls='n')","alat(e,150,330,TOP,TOP+190,'Kopi'); e.R(12,412,RAK-18,RAK,fill='#ddd2ba',cls='n'); d((12,460),(412,460),'400',calc=True)"),
 ("e.R(HU0+30,HU1-30,SB-30,TOP,fill='#777',cls='n')\n    for h in (620,420): e.line((550,h),(568,h),cls='n')","e.R(HU0+30,HU1-30,SB-30,TOP,fill='#777',cls='n'); e.R(12,412,RAK-18,RAK,fill='#ddd2ba',cls='n')"),
 ("<li><b>B5 tiada papan atas.</b>","<li><b>Rak base 400 dalam</b>, bukan penuh 540. Barang bawah nampak dan senang dicapai.</li><li><b>B5 tiada papan atas dan bawah.</b>"))
ubah(P,'jad',("antara B6 dan B7","antara B5 dan B6"),("Kaki batu kanan, tepi B9","Kaki batu kanan, tepi B7"),("Beri ruang laci B5 dan pintu B4","Beri ruang pintu B4 dan B5"),("belakang oven dan bawah tingkap","satu sahaja, bawah tingkap dapur gas"),
 ("Lepas ni baru B3, B2, B1.","Lepas ni baru B3, B2, B1."),("B5, panel engsel B6, kemudian B7, B8, B9.","B5: pasang 3 panel tegak atas tapak batu, kemudian rak. Lepas tu B6 dan B7."),("Panel peti, T2, kotak atas peti. Baru tolak peti masuk.","Panel peti, kotak atas peti, kayu engsel T2 di dinding. Baru tolak peti masuk."),
 ("Pasang laci dan pintu, laras celah 3 mm.","Pasang semua pintu dan satu laci, laras celah 3 mm."),("'<ol>'","'<ol>'") if False else ("Saiz yang saya ubah supaya muat","Susunan base: dulu dan sekarang"),
 ("(('B3','950','930','Bukaan 2165 dulu tinggal 15 sahaja. Sekarang 35.'),('W3','690','650','Dulu 12 dari W4, terlalu rapat di bucu. Sekarang 52.'),('B7–B9','Mula 1747','Mula 1733','Supaya panel dua tiang sama saiz 128.'))","(('B1, B2','600 + 600, 6 laci','800 + 400, pintu','Semua pintu 400, sama lebar.'),('B5, B6','450 + 450','B5 900, 2 pintu','Bawah dapur gas. Tiada kotak.'),('B7–B9','3 × 450, 9 laci','B6 450 + B7 900','Satu laci di B6 sahaja.'))"))
# ---------- halaman teks ----------
def ringkas():
    b=lambda t:f'<span class="ok">{t}</span>'; x=lambda t:f'<span class="bad">{t}</span>'
    A=(('Laci','17 laci + 1 dulang tarik',b('1 laci')),('Kotak base','8',b('6. B5 cuma 3 panel tegak dan rak')),('Pintu base','4','11 (tambah engsel, tapi lebih murah dari laci)'),('Soket baru','2',b('1')),('Lampu LED','Ada',b('Buang')),('Kabinet T2','Kotak penuh',b('Pintu sahaja')))
    B=(('B1 / B2, kiri sinki','Dekat tempat pinggan.',x('Jauh dari dapur gas dan meja hidang.')),('B5, bawah dapur gas','Dekat periuk.',x('Badan dapur gas turun, laci atas tak muat. Tong gas pun di sini.')),
       ('<b>B6, kanan dapur gas</b>',b('Capai senduk sambil memasak. Terus ke meja hidang dan meja makan.'),'Lebar 450. Cukup untuk kutleri dan senduk.'),('B7, dekat peti','Lebih lebar.',x('Jauh sikit dari dapur gas. Laci 900 perlu rel lebih kuat.')))
    C=(('Barang belakang rak susah dicapai','Rak 400 dalam, bukan 540. Guna bakul plastik atas rak, tarik macam laci.'),('Rak panjang melendut','Papan tengah dalam B1 dan B7. Tiada rak lebih 450.'),
       ('Rice cooker perlu dulang tarik','Pindah ke meja hidang, sebelah peti. Tiada kabinet rapat di atasnya. Wap keluar ikut tingkap.'),('Tong gas sebelah periuk','Papan pemisah penuh. Gril bawah dan celah atas di kedua-dua pintu. Tiada soket dalam B5.'),
       ('Oven dan dispenser kongsi satu soket','Wireman semak beban dulu. Kalau tak lepas, jangan guna serentak atau tambah soket.'),('Pisau tiada laci di tempat potong','Rel hitam di dinding, terus depan mata.'))
    return '<div class="pg nt2"><h1>1. Versi jimat: satu laci, yang lain pintu dan rak</h1><div class="col2"><div><h2>Apa yang dikurangkan</h2>'+tb(('Perkara','Sebelum','Sekarang'),A,(24,30,46))+'</div><div><h2>Di mana laci tunggal paling berguna?</h2>'+tb(('Tempat','Baik','Masalah'),B,(24,36,40))+'</div></div><h2>Masalah bila guna pintu dan rak, dan penyelesaian</h2>'+tb(('Masalah','Penyelesaian'),C,(32,68))+'<p style="margin:0"><b>Kalau nak jimat lagi:</b> tangguhkan W6, W7 dan T2 dulu. Boleh dipasang kemudian tanpa ubah yang lain.</p></div>'
def modulan():
    B=(('B1','800 × 690 × 540','2 pintu 400','2 rak + papan tengah'),('B2','400 × 690 × 540','1 pintu 400','1 rak'),('B3','930 × 690 × 540','2 pintu 465','Tiada rak, tiada belakang'),('B4','365 bukaan, kotak ke bucu','1 pintu 365','1 rak'),
       ('B5','900 bukaan, tiada kotak','2 pintu 450 + gril','3 panel tegak, 1 rak di kiri. Tong gas di kanan.'),('<b>B6</b>','450 × 690 × 540','<b>1 laci (muka 180)</b> + 1 pintu','1 rak'),('B7','900 × 690 × 540','2 pintu 450','2 rak + papan tengah'))
    W=(('W3','650 × 800 × 320','2 pintu 325','1 rak + rak pinggan stainless'),('W4','670 × 800 × 320','1 pintu 317 + panel','2 rak'),('W5','900 × 755 × 320','2 pintu 450','Hood slim 900 di bawah'),('W6, W7','800 × 580 × 320','2 pintu 400 setiap satu','1 rak setiap satu'))
    Tt=(('T1','950 dalam × 2380','2 pintu 475','1 rak atas peti'),('T2','150 bukaan','1 pintu','Tiada kotak'),('T3 bawah','1110 × 720 × 400','Terbuka','1 papan tegak, 1 rak oven'),('T3 atas','1110 × 800 × 400','3 pintu 370','Rak'))
    h=('Kod','L × T × D (mm)','Bukaan','Dalam'); w=(12,26,28,34)
    return '<div class="pg nt2"><h1>8. Senarai modul</h1><div class="col2"><div><h2>Base</h2>'+tb(h,B,w)+'<h2>Senang dibuat</h2><ul><li>Pintu base hampir sama lebar, 400 hingga 465. Tinggi semua 670, kecuali pintu B6 490.</li><li>Rak B5 dan B7 lebih kurang sama lebar. Rak semua 400 dalam.</li><li>Satu set rel laci sahaja, 450 panjang.</li></ul></div><div><h2>Wall</h2>'+tb(h,W,w)+'<h2>Tall</h2>'+tb(h,Tt,w)+'</div></div><h2 class="bad">Sahkan sebelum potong</h2><ul><li>Tong gas: tinggi dengan kepala kurang dari 640, garis pusat kurang dari 400. Orang gas bertauliah semak pemasangan.</li><li>Badan dapur gas turun tak lebih 130 dari atas meja. Pasang kepingan logam di bawahnya.</li><li>Tinggi bukaan batu sekurang-kurangnya 697 di semua tempat. Tingkap dapur gas ke dinding 1172 masih kiraan.</li></ul></div>'
if __name__=='__main__':
    ket='Unit: mm &nbsp; Biru = saiz cadangan &nbsp; Merah = ukuran site'; bt='B = base &nbsp; W = wall &nbsp; T = tall &nbsp; Rujuk muka 8 untuk saiz'; n=[0]
    def pp(v,t,k=''):
        n[0]+=1; return pg([re.sub(r'url\(#([^)]+)\)',rf'url(#\1_{n[0]})',re.sub(r'id="([^"]+)"',rf'id="\1_{n[0]}"',s)) for s in persp(v)],-440,392,2320,1400,t,k)
    lan=ringkas()+pp(kA(),'2. Dinding sinki: tertutup',bt)+pp(kB(),'3. Dinding dapur gas: tertutup',bt)+pg(eA().o,0,0,1500,985,'4. Isi dalam: dinding sinki',ket)+pg(eB().o,0,0,1500,985,'5. Isi dalam: dinding dapur gas',ket)+pp(P.bukaA(),'6. Dinding sinki: terbuka')+pp(P.bukaB(),'7. Dinding dapur gas: terbuka')+modulan()
    pot=''.join((hal(P.m1().o,VH,'1. Plan base: susunan, filler dan kedalaman',KET),hal(P.m2().o,VH,'2. Plan wall: susunan dan kedalaman',KET),P.ker(),tiang(),P.jad(),hal(m5().o,VH,'6. Plan base: semua terbuka','Merah = berlanggar'),hal(P.m6().o,VH,'7. Plan wall: semua terbuka','Merah = berlanggar')))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
        for f,c,h in (('dapur-2-proposal-v3-jimat',CSS,lan),('dapur-2-pemasangan-v3-jimat',CSS_P,pot)):
            g=b.new_page(); g.set_content(f'<meta charset=utf-8><style>{c}</style>'+h); g.pdf(path=f'{OUT}/{f}.pdf',prefer_css_page_size=True,print_background=True)
        b.close()
