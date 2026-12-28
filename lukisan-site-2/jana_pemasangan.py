"""Lukisan pemasangan dapur 2: plan base + wall, keratan, tiang batu, filler, keadaan terbuka."""
import subprocess, jana_ukuran as J
from jana_proposal_v2 import *
class P2(Plan):
    K=1500/3950
    def q(s,ps): return ' '.join('%.1f,%.1f'%((3640-u)*s.K,(w+400)*s.K) for u,w in ps)
J.Plan=P2; J.FW=FRG; J.FU=60
FIL='#ff9d85'; KOT='#f3e4cc'; PIN='#c39a62'; VH=round(4980*P2.K)
def teks(v,u,w,t,fs=19,c='#222',b=True):
    x,y=map(float,v.q([(u,w)]).split(',')); v.o.append(''.join(f'<text class="it hl" font-size="{fs}" {"font-weight=bold" if b else ""} fill="{c}" text-anchor="middle" x="{x:.1f}" y="{y+6+i*fs*1.15:.1f}">{l}</text>' for i,l in enumerate(t.split('|'))))
def bul(v,u,w,k,c='#0b5cad'):
    x,y=map(float,v.q([(u,w)]).split(',')); v.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="{c}" stroke="#fff" stroke-width="2"/><text class="tg" x="{x:.1f}" y="{y+6:.1f}" text-anchor="middle">{k}</text>')
def fl(v,u0,u1,w0,w1): v.R(u0,u1,w0,w1,fill=FIL,cls='n')
def kotS(v,a,b,d0,d1,buka=False,f=KOT):
    v.R(a,b,d0,d1,fill=f,cls='m'); v.R(a+18,b-18,d0+6,d1,fill='#fffaf0' if f==KOT else '#fff',cls='j')
    if not buka: v.R(a+1,b-1,d1,d1+18,fill=PIN,cls='n')
def kotK(v,a,b,d0,d1,buka=False,f=KOT):
    v.R(d0,d1,a,b,fill=f,cls='m'); v.R(d0+6,d1,a+18,b-18,fill='#fffaf0' if f==KOT else '#fff',cls='j')
    if not buka: v.R(d1,d1+18,a+1,b-1,fill=PIN,cls='n')
def base_plan(buka=False):
    v=plan(True); B='#a9a9a9'
    kotS(v,10,980,10,550,True); v.R(28,962,16,550,fill='#fffaf0',cls='j')
    for k,a,b in SB_[:3]: kotS(v,a,b,10,550,buka)
    if not buka: v.R(618,983,550,568,fill=PIN,cls='n')
    for k,a,b in HB_:
        if k!='B6': kotK(v,a,b,10,550,buka)
    v.R(100,550,1587,1605,fill=KOT,cls='n'); 
    if not buka: v.R(550,568,1156,1604,fill=PIN,cls='n')
    for r,f in ((160,'#8fc4b1'),(60,'#cfe6dd')): v.circ(300,1375,r,fill=f,cls='n')
    v.R(PSU0,PSU,0,PSW,fill=B); v.R(0,PKU,PKW0,PKW,fill=B); v.R(UE-LEG,UE,0,DW,fill=B); v.R(0,DU,WE-LEGK,WE,fill=B)
    fl(v,3241,3258,550,568); fl(v,983,1111,550,568); fl(v,568,618,550,568); fl(v,550,568,550,705); fl(v,550,568,1605,1733); fl(v,550,568,3083,3124)
    for a in (992,1062): v.R(a,a+24,482,550,fill='#e8c98f',cls='n')
    for a in (1620,1688): v.R(483,550,a,a+24,fill='#e8c98f',cls='n')
    v.poly([(UE,DW),(DU,DW),(DU,WE)],'none','h') if 0 else v.line((UE,DW),(DU,DW),(DU,WE),cls='h')
    tall_plan(v,buka,False); return v
def tall_plan(v,buka,atas):
    v.R(0,TF+32,TP0,TP1,fill=PIN,cls='n')
    if atas:
        v.R(0,600,*T1,fill=KOT,cls='m'); m=sum(T1)/2
        if not buka: v.R(600,618,T1[0],m,fill=PIN,cls='n'); v.R(600,618,m,T1[1],fill=PIN,cls='n')
    v.R(12,600,*T2,fill=KOT,cls='m'); v.R(18,600,T2[0]+18,T2[1]-18,fill='#fffaf0',cls='j')
    if not buka: v.R(600,618,*T2,fill=PIN,cls='n')
    fl(v,600,618,T2[1],WR)
def wall_plan(buka=False):
    v=plan(False); L='#f1ecdf'; m=lambda a,b:(a+b)/2
    kotS(v,*TW,25,425,buka,L); v.line((C1[0]-9,25),(C1[0]-9,425),cls='h'); v.R(3012,3322,45,515,fill='none',cls='h')
    kotS(v,415,1065,25,345,buka,L)
    for k,a,b in HW_: kotK(v,a,b,25,345,True,L)
    if not buka:
        for k,a,b in HW_[1:]: v.R(345,363,a+1,b-1,fill=PIN,cls='n')
        v.R(345,363,383,699,fill=PIN,cls='n')
    v.R(345,500,704,1604,fill='none',cls='h'); fl(v,345,363,363,383); fl(v,363,415,345,363); fl(v,345,363,3208,3234); fl(v,0,25,1740,3232) if 0 else None
    v.line((UE,DW),(DU,DW),(DU,WE),cls='h'); tall_plan(v,buka,True); return v
def hal(o,h,title,ket,extra=''): return f'<div class="pg pt"><div class="tt" style="width:196mm">{title}<span>{ket}</span></div><svg viewBox="0 0 1500 {h}" width="196mm" height="{196*h/1500:.1f}mm">{"".join(o)}</svg>{extra}</div>'
def rt(d,ax,pos,pts,labs={}):
    for a,b in zip(pts,pts[1:]):
        k={}
        if (a,b) in labs: k['lab']=labs[(a,b)]
        A,B=((a,pos),(b,pos)) if ax=='u' else ((pos,a),(pos,b)); d(A,B,str(abs(b-a)),fs=19,calc=True,**k)
KET='Unit: mm &nbsp; <b style="color:#0b5cad">Biru</b> = kabinet &nbsp; <b style="color:#d4002a">Merah</b> = ukuran site &nbsp; <b style="background:#ff9d85">&nbsp;Oren&nbsp;</b> = filler'
def m1():
    v=base_plan(); d=D2(v)
    for k,a,b in SB_[:3]: bul(v,(a+b)/2,300,k)
    bul(v,500,300,'B4')
    for k,a,b in HB_: bul(v,300,(a+b)/2,k)
    rt(d,'u',680,(3258,3241,2641,2041,1111,983,618,568),{(3258,3241):(3330,810),(618,568):(690,765)}); d((350,568),(350,705),'137',fs=19,calc=True)
    d((3258,860),(1093,860),'2165'); d((1093,860),(985,860),'108',lab=(1040,960))
    rt(d,'w',800,(705,1155,1605,1733,2183,2633,3083,3124),{(3083,3124):(960,3103)})
    d((1080,1611),(1080,1721),'110',lab=(1230,1666)); d((1080,1721),(1080,3124),'1403')
    d((2200,10),(2200,550),'540',calc=True,t=.75); d((2450,0),(2450,568),'568',calc=True,t=.8); d((2900,0),(2900,DW),'609',calc=True,t=.78); d((1140,0),(1140,482),'482',t=.3)
    d((10,2050),(550,2050),'540',calc=True); d((0,2320),(568,2320),'568',calc=True); d((0,2780),(DU,2780),'620',calc=True); d((0,1760),(483,1760),'483',side=-1)
    d((0,3170+100),(TF+32,3170+100),'650',calc=True) ; d((12,4277),(618,4277),'606',calc=True)
    teks(v,760,3780,'Peti|sejuk',20); teks(v,2100,1700,'Lantai',20,'#888')
    teks(v,2350,2300,'Garisan putus-putus = tepi meja batu di atas.|Muka pintu duduk 41 (sinki) dan 52 (dapur gas)|ke dalam dari tepi meja.|||Belakang kotak 10 dari plaster,|untuk paip dan dinding tak rata.',20,'#333',False)
    return v
def m2():
    v=wall_plan(); d=D2(v)
    for k,a,b in (('T3',*TW),('W3',415,1065)): bul(v,(a+b)/2,190,k)
    for k,a,b in HW_: bul(v,185,(a+b)/2 if k!='W4' else 540,k)
    bul(v,300,3727,'T1'); bul(v,300,4277,'T2')
    rt(d,'u',760,(3360,2250)); rt(d,'u',560,(1065,415,363),{(415,363):(480,680)})
    rt(d,'w',90,(383,700)); d((760,704),(760,1604),'900',fs=19,calc=True); rt(d,'w',760,(1608,2408,3208,3234),{(3208,3234):(930,3221)}); rt(d,'w',820,(3252,4202,4352),{})
    d((2400,T),(2400,425),'400',calc=True); d((2650,0),(2650,443),'443',calc=True); d((3420,0),(3420,515),'515',calc=True,lab=(3520,640))
    d((950,T),(950,345),'320',calc=True,t=.6); d((1110,0),(1110,363),'363',calc=True,side=-1)
    d((25,900),(345,900),'320',calc=True); d((0,1300),(363,1300),'363',calc=True); d((0,1500),(500,1500),'500',calc=True); d((0,2650),(DU,2650),'620',calc=True,t=.8); d((0,2150),(363,2150),'363',calc=True); d((0,3950),(618,3950),'618',calc=True)
    teks(v,2350,1900,'Garisan putus-putus = tepi meja batu di bawah.||W3–W7: kotak 320 + pintu 18 = 338.|Tambah jubin 25, muka pintu 363 dari plaster.||T3: kotak 400 + pintu 18, muka 443.|Dispenser terkeluar ke 515.|Hood 500.||Oleh itu masih ada 94 hingga 257|meja kosong di depan kabinet atas.',20,'#333',False)
    return v
# ---------- keratan ----------
class Ker:
    K=.56
    def __init__(s,ox): s.o=[]; s.ox=ox
    def q(s,ps): return ' '.join('%.1f,%.1f'%(s.ox+d*s.K,30+(2560-h)*s.K) for d,h in ps)
    R=Elev.R; line=Elev.line
def ker():
    B='#bdbdbd'; o=[]
    def asas(ox,t,top,plat):
        e=Ker(ox); e.R(-110,0,0,2540,fill=B); e.R(0,T,TOP,TILE,fill='#fff',cls='n'); e.line((-110,0),(790,0),cls='m'); e.R(0,plat,0,PL,fill=B); e.R(0,top,SB,TOP,fill=B)
        e.R(10,550,PL,PL+690,fill=KOT); e.R(550,568,BH0,BH1,fill=PIN,cls='n'); e.o.append(f'<text class="it" font-weight="bold" font-size="21" x="{ox-60}" y="20">{t}</text>'); return e
    def rak(e,d0,d1,h0,h1,n):
        e.R(d0,d1,h0,h1,fill='#f1ecdf')
        for i in range(1,n): h=h0+(h1-h0)*i/n; e.R(d0,d1-15,h-9,h+9,fill='#ddd2ba',cls='j')
    e=asas(70,'1. Menara alat + B2',DW,576); d=D2(e); lp=lambda:e.R(0,T,TILE,WT,fill='#ff9d85',cls='n'); lp()
    rak(e,25,425,WB,WT,3); e.R(425,443,WB,WT,fill=PIN,cls='n'); e.R(25,425,TOP,WB,fill='#efe0c8'); e.R(25,425,SHF,SHF+18,fill=OAK2,cls='n'); alat(e,95,415,SHF+18,SHF+298,'Oven'); alat(e,40,420,TOP+22,TOP+262,'Rice cooker'); e.R(28,424,TOP+4,TOP+22,fill=OAK2,cls='n')
    for h in (620,420): e.line((550,h),(568,h),cls='n')
    d((25,2440),(425,2440),'400',calc=True); d((0,2500),(443,2500),'443',calc=True); d((510,WB),(510,WT),'800',calc=True); d((510,TOP),(510,WB),'720',calc=True); d((10,300),(550,300),'540',calc=True); d((0,960),(DW,960),'609',calc=True,t=.86); d((568,150),(DW,150),'41',calc=True,lab=(690,150)); d((690,0),(690,TOP),'860'); d((690,TOP),(690,WT),'1520',calc=True)
    d((640,0),(640,SHF+18),'1208',calc=True,t=.92,side=-1); o+=e.o
    e=asas(590,'2. Hood + B5',DU,587); d=D2(e); e.R(0,T,TILE,WT,fill='#ff9d85',cls='n'); rak(e,25,345,WB+45,WT,2); e.R(345,363,WB+45,WT,fill=PIN,cls='n'); e.R(25,500,WB,WB+45,fill='#3a3a3a'); e.R(HU0,HU1,TOP,TOP+12,fill='#333',cls='n'); e.R(HU0+30,HU1-30,SB-30,TOP,fill='#777',cls='n')
    for h in (620,420): e.line((550,h),(568,h),cls='n')
    d((25,2440),(345,2440),'320',calc=True); d((0,2500),(363,2500),'363',calc=True); d((0,1500),(500,1500),'500',calc=True); d((300,TOP+12),(300,WB),'720',calc=True); d((0,1000),(DU,1000),'620',calc=True,t=.8); d((10,300),(550,300),'540',calc=True); d((568,150),(DU,150),'52',calc=True,lab=(700,150)); d((690,PL),(690,SB),'700'); o+=e.o
    e=Ker(1095); d=D2(e); e.R(-110,0,0,2540,fill=B); e.line((-110,0),(790,0),cls='m'); e.R(0,650,0,WT,fill='#ead2ab'); rak(e,0,600,TB,WT,2); e.R(600,618,TB,WT,fill=PIN,cls='n'); alat(e,60,700,20,1800,'Peti sejuk'); e.R(0,55,1090,1178,fill='#fff',cls='n')
    e.o.append('<text class="it" font-weight="bold" font-size="21" x="1050" y="20">3. Rumah peti</text>'); d((0,2440),(600,2440),'600',calc=True); d((0,2500),(650,2500),'650',calc=True); d((0,1500),(60,1500),'60',calc=True,lab=(200,1560)); d((60,650),(700,650),'640'); d((300,1800),(300,TB),'60',calc=True,lab=(430,1830)) ; o+=e.o
    x='<div class="nt3"><ul><li><b>Base:</b> plaster, ruang 10, kotak 540, pintu 18 = muka 568. Meja batu terkeluar lagi 41–52, jadi air tak menitis ke pintu.</li><li><b>Wall:</b> jubin 25, kotak 320, pintu 18 = muka 363.</li><li><b>Oren = kayu lapik 25.</b> Jubin habis di 1753, plaster di atasnya 25 ke dalam. Tanpa lapik, kabinet condong ke belakang.</li><li><b>Tinggi base:</b> bukaan 700, kotak 690. Sisa 9–10 untuk lapik dan masukkan kotak.</li><li><b>B5 tiada papan atas.</b> Badan dapur gas turun masuk lebih kurang 35 ke dalam kotak. Guna kayu palang depan dan belakang sahaja.</li></ul></div>'
    return hal(o,1490,'3. Keratan sisi: kedalaman','Unit: mm',x)
# ---------- tiang batu ----------
def det(ox,oy,K,mode):
    e=type('Dt',(Ker,),{'q':lambda s,ps:' '.join('%.1f,%.1f'%(ox+(1200-u)*K,oy+(w-360)*K) for u,w in ps)})(0); B='#bdbdbd'
    P=lambda u0,u1,w0,w1,f,c='n':e.R(u0,u1,w0,w1,fill=f,cls=c)
    P(985,1093,360,482,B,'m'); P(962,980,360,550,KOT); P(1111,1129,360,550,KOT)
    if mode=='C': P(890,1046,550,568,PIN); P(1049,1200,550,568,PIN)
    else: P(890,982,550,568,PIN); P(1112,1200,550,568,PIN)
    if mode in 'AD':
        for a in (992,1062): P(a,a+24,482,550,'#e8c98f')
        P(983.5,1110.5,550,568,FIL,'m')
    if mode=='B':
        P(987,1109,486,546,'#fffaf0'); P(984,1110,550,568,PIN)
        for u in (1015,1048,1081): e.o.append('<circle cx="%s" cy="%s" r="%.1f" fill="#cfe6dd" class="n"/>'%(*e.q([(u,516)]).split(','),14*K))
    e.line((890,576),(1200,576),cls='j'); e.line((890,609),(1200,609),cls='h'); return e
def tiang():
    o=[]; e=det(120,70,3.6,'D'); d=D2(e)
    d((1093,400),(985,400),'108 (tiang dapur gas 110)',fs=22); d((997,360),(997,482),'482',t=.72,fs=20); d((1016,482),(1016,550),'68',calc=True,fs=20,lab=(1039,517)); d((940,550),(940,568),'18',calc=True,fs=20,lab=(905,530)); d((1110.5,592),(983.5,592),'128',calc=True,fs=22,side=-1); d((985,440),(980,440),'5',calc=True,fs=20,lab=(935,440)); d((1111,440),(1093,440),'18',calc=True,fs=20,lab=(1160,440)); o+=e.o
    tx=lambda x,y,t,fs=22,c='#222',a='start':o.append(f'<text class="it hl" font-weight="bold" font-size="{fs}" fill="{c}" text-anchor="{a}" x="{x}" y="{y}">{t}</text>')
    tx(120,45,'Butiran pilihan A (dipandang dari atas, tiang sinki)',24); tx(140,120,'B3'); tx(1180,120,'B4'); tx(625,250,'TIANG BATU',22,'#444','middle')
    for i,(k,t) in enumerate((('A','A. Panel rata (dipilih)'),('B','B. Rak botol nipis'),('C','C. Pintu tindih tiang'))):
        o+=det(60+i*490,1130,1.35,k).o; tx(60+i*490,1105,t,22,'#167a35' if k=='A' else '#222')
    # nota di tengah
    for i,t in enumerate(('1. Skru dua batang kayu lapik 68 pada muka tiang batu (plug + skru).','2. Kabinet kiri dan kanan masuk dulu, muka sama rata di 568.','3. Pasang panel 128 di atas lapik. Guna klip atau magnet, supaya boleh dibuka.','4. Bahagian atas panel ada jalur hitam yang sama, jadi garis handle bersambung.')): tx(120,985+i*27-0,t,20) if 0 else None
    ex='<div class="nt3">'+'<p><b>Cara pasang A:</b> skru dua batang lapik 68 pada muka tiang. Masukkan kabinet kiri kanan sampai muka rata di 568. Akhir sekali pasang panel 128 dengan klip atau magnet, supaya boleh dibuka semula.</p>'+tb(('Pilihan','Baik','Masalah'),(('<b>A. Panel rata</b>','Paling kemas, nampak macam satu barisan pintu. Murah. Dua panel sama saiz 128 untuk dua tiang.','Ruang 68 di belakangnya tak diguna.'),('B. Rak botol nipis','Dapat simpan satu baris botol rempah.','Dalam cuma lebih kurang 60. Pintu 128 kecil dan leceh, sudut dekat lantai susah dicapai.'),('C. Pintu tindih tiang','Tiada panel.','Pintu terkeluar 65 dari kotak. Perlu engsel khas, laci tak boleh buat, pintu senang jatuh.'),('D. Pecahkan tiang','Ruang jadi luas.','<span class="bad">Jangan.</span> Tiang ni tanggung meja batu. Meja boleh retak atau runtuh.')),(22,39,39))+'</div>'
    return hal(o,1480,'4. Penyelesaian tiang batu di tengah',KET,ex)
# ---------- keadaan terbuka ----------
def pintu(v,ax,h,f,L,arah,merah=False,t=18,warna=None):
    """Pintu dibuka 90 darjah. ax 'S': engsel di u=h, muka w=f. arah: +1/-1 = sisi tebal pintu."""
    col='#ff6b6b' if merah else warna or PIN; a,b=sorted((h,h+arah*t)); c='h' if merah else 'n'
    arc=[]; 
    for i in range(13):
        x=i*math.pi/24; q=(h+arah*L*math.cos(x),f+L*math.sin(x)); arc.append(q if ax=='S' else q[::-1])
    v.line(*arc,cls='c'); (v.R(a,b,f,f+L,fill=col,cls=c) if ax=='S' else v.R(f,f+L,a,b,fill=col,cls=c))
def laciP(v,ax,a,b,f,e=500,merah=False):
    c='h' if merah else 'n'; fi='#ffd0c8' if merah else '#fff3dc'; R=(lambda a,b,c0,c1,**k:v.R(a,b,c0,c1,**k)) if ax=='S' else (lambda a,b,c0,c1,**k:v.R(c0,c1,a,b,**k))
    R(a+20,b-20,f-18,f-18+e,fill=fi,cls=c); R(a+1,b-1,f-18+e,f+e,fill='#ff6b6b' if merah else PIN,cls=c)
def m5():
    v=base_plan(True); d=D2(v); laciP(v,'S',2641,3241,568); laciP(v,'S',2041,2641,568)
    laciP(v,'K',705,1155,568,merah=True)
    pintu(v,'S',2041,568,465,-1); pintu(v,'S',1111,568,465,1); pintu(v,'S',983,568,365,-1)
    pintu(v,'K',1605,568,450,-1)
    for k,a,b in HB_[2:]: laciP(v,'K',a,b,568)
    pintu(v,'K',FRG,700,405,1,t=60,warna='#888'); pintu(v,'K',FRG+920,700,515,-1,t=60,warna='#888'); pintu(v,'K',4352,618,150,-1)
    for k,a,b in SB_[:3]: bul(v,(a+b)/2,300,k)
    bul(v,500,300,'B4')
    for k,a,b in HB_: bul(v,300,(a+b)/2,k,'#d4002a' if k=='B5' else '#0b5cad')
    d((3320,568),(3320,1068),'500',calc=True); d((568,3040+130),(1068,3040+130),'500',calc=True) if 0 else None
    d((1850,DW),(1850,1068),'459',calc=True,t=.7) if 0 else None
    teks(v,1330,1240,'B4 dan B5 berlanggar kalau|dibuka serentak. Buka satu-satu.',20,'#d4002a')
    teks(v,2500,1900,'Laci penuh terkeluar 500 dari muka pintu,|iaitu lebih kurang 450 dari tepi meja.|Tinggalkan sekurang-kurangnya 1000|dari tepi meja ke meja makan.||Pintu tong gas: engsel di sebelah tiang.|Tong keluar terus ke depan.||Pintu peti kiri lepas dari laci B9 (184).|T2: engsel di sebelah dinding.',20,'#333',False)
    return v
def m6():
    v=wall_plan(True); f=443
    pintu(v,'S',3360,f,370,-1); pintu(v,'S',2990,f,370,-1); pintu(v,'S',2250,f,370,1)
    pintu(v,'S',1065,363,325,-1); pintu(v,'S',415,363,325,1); pintu(v,'K',700,363,317,-1,merah=True)
    for k,a,b in HW_[1:]: L=(b-a)/2; pintu(v,'K',a,363,L,1); pintu(v,'K',b,363,L,-1)
    pintu(v,'K',T1[0],618,475,1); pintu(v,'K',T1[1],618,475,-1); pintu(v,'K',4352,618,150,-1)
    v.R(2300,2940,425,825,fill='none',cls='h'); teks(v,2620,900,'Dulang rice cooker 400',18,'#444')
    for k,a,b in (('T3',*TW),('W3',415,1065)): bul(v,(a+b)/2,190,k)
    for k,a,b in HW_: bul(v,185,(a+b)/2 if k!='W4' else 540,k,'#d4002a' if k=='W4' else '#0b5cad')
    bul(v,300,3727,'T1'); bul(v,300,4277,'T2')
    teks(v,1420,930,'W4 dan pintu kanan W3|tak boleh dibuka serentak.',20,'#d4002a')
    teks(v,2400,1750,'Pintu T3 dan W5 terkeluar lebih kurang 200|dari tepi meja, pada aras 1580–2380.|Boleh terhantuk kepala. Guna engsel|soft-close dan tutup selepas ambil.||W6 dan W7 mula di 1800, jadi kurang risiko.||Filler 26 di sebelah W7 beri ruang|pintu buka penuh di tepi panel peti.',20,'#333',False)
    return v
# ---------- perspektif terbuka ----------
def pt3(pl): return (lambda a,d,h:(a,d,h)) if pl=='S' else (lambda a,d,h:(d,a,h))
def cama(v,pl): return {'A':(1680,2720),'B':(2985,2357)}[v.n][0 if pl=='S' else 1]
def dalam(v,pl,a0,a1,d0,d1,h0,h1,rak=(),f='#fbf6ea',g='#e6dcc6',isi=None):
    """Kotak terbuka: nampak bahagian dalam."""
    p=pt3(pl); c=cama(v,pl); op=[p(a0,d1,h0),p(a1,d1,h0),p(a1,d1,h1),p(a0,d1,h1)]
    v.poly(op,g,'n'); v.clip(op); v.poly([p(a0,d0,h0),p(a1,d0,h0),p(a1,d0,h1),p(a0,d0,h1)],f,'n')
    if c<a1: v.poly([p(a1,d0,h0),p(a1,d1,h0),p(a1,d1,h1),p(a1,d0,h1)],g,'n')
    if c>a0: v.poly([p(a0,d0,h0),p(a0,d1,h0),p(a0,d1,h1),p(a0,d0,h1)],g,'n')
    h=h0 if EYE>h0 else h1; v.poly([p(a0,d0,h),p(a1,d0,h),p(a1,d1,h),p(a0,d1,h)],'#eee3cb','n')
    if isi: isi()
    for r in rak: v.poly([p(a0,d0,r),p(a1,d0,r),p(a1,d1-12,r),p(a0,d1-12,r)],'#efe5cf','n'); v.poly([p(a0,d1-12,r-9),p(a1,d1-12,r-9),p(a1,d1-12,r+9),p(a0,d1-12,r+9)],'#d9caa8','n')
    v.end(); v.poly(op,'none')
def laci3(v,pl,a0,a1,h0,h1,e,f=BF):
    p=pt3(pl); c=cama(v,pl); d0,d1=f-18,f-18+e; b0,b1=a0+20,a1-20; H1=h1-35
    v.poly([p(b0,d0,h0+20),p(b1,d0,h0+20),p(b1,d1,h0+20),p(b0,d1,h0+20)],'#fff7e6','n')
    S=[(b0,'#efe0c2'),(b1,'#efe0c2')]; S.sort(key=lambda s:-abs(s[0]-c))
    for a,col in S: v.poly([p(a,d0,h0+20),p(a,d1,h0+20),p(a,d1,H1),p(a,d0,H1)],col,'n')
    # tepi muka laci + muka
    for a in (a0+1.5,a1-1.5):
        if (a<(a0+a1)/2)==(c<a0) and not a0<c<a1: v.poly([p(a,d1,h0),p(a,d1+18,h0),p(a,d1+18,h1),p(a,d1,h1)],OAK2,'n')
    v.poly([p(a0+1.5,d1,h1),p(a1-1.5,d1,h1),p(a1-1.5,d1+18,h1),p(a0+1.5,d1+18,h1)],BLK,'n'); pan(v,pl,d1+18,a0,a1,h0,h1)
def pintu3(v,pl,h,f,L,arah,h0,h1,col=OAK,g=OAK2):
    p=pt3(pl); c=cama(v,pl); a,b=sorted((h,h+arah*18)); s=b if c>b else a
    v.poly([p(s,f,h0),p(s,f+L,h0),p(s,f+L,h1),p(s,f,h1)],'#fbf8f1' if col==WHT else '#ead0a4','n'); v.poly([p(a,f+L,h0),p(b,f+L,h0),p(b,f+L,h1),p(a,f+L,h1)],g,'n')
def unitlaci(v,pl,a,b,palsu=False):
    dalam(v,pl,a,b,30,550,PL,BH1+10,f='#8a7a62',g='#8a7a62'); hs=[(80,420,500),(420,620,330),(620,750,170)]
    for h0,h1,e in hs: laci3(v,pl,a,b,h0,h1,e)
def buka_base(v):
    A=v.n=='A'
    def sinki():
        v.W(SK[3],SK[0],SK[1],605,SB,fill='#cfcfcf',cls='n'); v.tube([(1650,300,605),(1650,300,540),(1650,372,512),(1650,378,PL)],26,'#ddd')
        for u in (1500,1240): box(v,u,u+215,200,520,PL+5,PL+400,'#7f8f86','#66756d',cls='n')
        box(v,1800,1990,250,480,PL+5,PL+250,'#e9d36a','#cdb84f',cls='n')
    dalam(v,'S',618,983,30,550,PL,BH1+10,(PL+400,)); dalam(v,'S',1111,2041,30,550,PL,BH1+10,isi=sinki)
    v.W(BF,568,618,BH0,SB-6,fill=OAK2,cls='n')
    if A:
        v.W(BF,3241,3258,BH0,SB-6,fill=OAK2,cls='n')
        for k,a,b in SB_[:2]: unitlaci(v,'S',a,b)
    v.W(BF,983,1111,BH0,SB-6,fill=OAK2,cls='n')
    pintu3(v,'S',2041,BF,465,-1,BH0,BH1); pintu3(v,'S',983,BF,365,-1,BH0,BH1); pintu3(v,'S',1111,BF,465,1,BH0,BH1)
    v.U(BF,568,705,BH0,SB-6,fill=OAK2,cls='n'); laci(v,'K',705,1155,LC)
    def gas():
        for r,h0,h1,f in ((155,PL+5,PL+430,'#2f9e84'),(105,PL+430,PL+500,'#2f9e84'),(40,PL+500,PL+555,'#bbb')):
            q=[v.scr(v.cam((300+(0 if A else r*s_[0]),1375+r*s_[1],h))) for s_ in ((0,-1),(0,1)) for h in (h0,h1)]
            v.poly([(300,1375-r,h0),(300,1375+r,h0),(300,1375+r,h1),(300,1375-r,h1)],f,'n')
    dalam(v,'K',1155,1605,10,550,PL,BH1+20,isi=gas,f='#cfcfcf',g='#c2b08f')
    v.U(BF,1605,1733,BH0,SB-6,fill=OAK2,cls='n'); pintu3(v,'K',1605,BF,450,-1,BH0,BH1); v.U(BF,3083,3124,BH0,SB-6,fill=OAK2,cls='n')
    ks=HB_[2:]; ks=ks if A else sorted(ks,key=lambda k:-abs((k[1]+k[2])/2-2357))
    for k,a,b in ks: unitlaci(v,'K',a,b)
def rakw(h0,n): return tuple(h0+(WT-h0)*i/n for i in range(1,n))
def buka_wall(v):
    A=v.n=='A'
    if A or 1:
        a,b=415,1065; box(v,a,b,T,345,WB,WT,WHT,WHT2); dalam(v,'S',a+16,b-16,T+5,345,WB+16,WT-16,rakw(WB,3)); v.W(WDp,363,415,WB,WT,fill=WHT2,cls='n')
        pintu3(v,'S',415,WDp,325,1,WB,WT,WHT,WHT2); pintu3(v,'S',1065,WDp,325,-1,WB,WT,WHT,WHT2)
    for k,a,b in (HW_ if A else sorted(HW_,key=lambda k:-abs((k[1]+k[2])/2-2357))):
        h0=1800 if k in('W6','W7') else (WB+45 if k=='W5' else WB); L=(b-a)/2
        if k=='W4': box(v,0,WDp,a,b,h0,WT,WHT,WHT2); v.U(WDp,a,383,h0,WT,fill=WHT2,cls='n'); pan(v,'K',WDp,383,b,h0,WT,WHT,'bot'); continue
        box(v,0,345,a,b,h0,WT,WHT,WHT2); dalam(v,'K',a+16,b-16,T+5,345,h0+16,WT-16,rakw(h0,2))
        if k=='W5': box(v,0,500,a,b,WB,WB+45,'#3a3a3a','#555')
        D=[(a,1),(b,-1)]; 
        for h,ar in sorted(D,key=lambda q:-abs(q[0]-cama(v,'K'))): pintu3(v,'K',h,WDp,L,ar,h0,WT,WHT,WHT2)
def buka_T3(v):
    menara(v); dalam(v,'S',TW[0]+16,TW[1]-16,T+5,443,WB+16,WT-16,rakw(WB,3))
    v.W(430,2980,3000,WB,WT,fill=WHT2,cls='n')
    for h,ar in ((3360,-1),(2990,-1),(2250,1)): pintu3(v,'S',h,443,370,ar,WB,WT,WHT,WHT2)
def bukaA():
    v=V('A'); lantai(v); lampu(v); v.U(UL,0,2650,0,H); v.U(UL,0,2650,0,100,cls='n'); dinding_sinki(v)
    v.U(DU1-50,0,730,8,DH-60,fill='#dcdcdc'); dinding_gas(v); v.line((0,0,TILE),(0,0,H),cls='m'); rel_dinding(v); buka_wall(v); bawah(v); buka_base(v); meja(v); buka_T3(v)
    komen(v,'L',412,[('T3','3 pintu 370','Buka 90 darjah, keluar 204 dari tepi meja. Guna soft-close, elak terhantuk.',(2990,800,2000)),
      ('B1 B2','Laci tarik penuh','Terkeluar 500. Lukisan ditunjuk bertingkat supaya nampak semua isi.',(2641,1000,300))])
    komen(v,'R',412,[('W3','Rak pengering','Pintu kanan dan W4 jangan dibuka serentak. W4 ditunjuk tertutup.',(700,200,1950)),
      ('B3','Bawah sinki','Dua tong sampah di sebelah paip. Paip tak ubah.',(1400,520,300)),
      ('B4','Engsel di sebelah tiang','Jadi tangan boleh masuk ke bucu.',(975,900,420)),
      ('B5','Tertutup bila B4 buka','Dua ni berlanggar kalau serentak.',(BF,930,300))])
    return v
def bukaB():
    v=V('B'); lantai(v); lampu(v); dinding_gas(v); dinding_sinki(v); v.line((T,T,TOP),(T,T,TILE),cls='m')
    v.W(WR,0,2900,0,H); v.W(WR-12,TF,2900,0,100,cls='n'); v.W(WR-50,0,2900,HB,HB+80)
    # T2, rumah peti
    box(v,0,600,*T2,PL,WT,OAK,OAK2); dalam(v,'K',T2[0]+14,T2[1]-14,30,600,PL+20,WT-16); pintu3(v,'K',4352,TF,150,-1,80,WT)
    v.W(T2[0],0,TF,0,TB,fill=OAK2,cls='n'); L,P,Q=PETI; f0,f1=FRG,FRG+L; v.W(f0,60,650,25,Q,fill='#3b3b3b')
    dalam(v,'K',f0+20,f0+400,120,650,60,Q-30,(400,750,1100,1450),f='#f4f8fa',g='#dfe8ec'); dalam(v,'K',f0+420,f1-20,120,650,60,Q-30,(300,600,900,1200,1500),f='#f4f8fa',g='#dfe8ec')
    v.P(TB,0,TF,*T1,fill=OAK2,cls='n'); dalam(v,'K',T1[0]+10,T1[1]-10,20,600,TB+16,WT-14,(2120,)); v.W(TP0,0,TF+32,0,WT,fill=OAK); v.U(TF+32,TP0,TP1,0,WT,fill=OAK2)
    for h,ar,Lp in ((f1,-1,515),(f0,1,405)): pintu3(v,'K',h,700,Lp,ar,40,Q,'#444','#2f2f2f')
    for h,ar in ((T1[1],-1),(T1[0],1)): pintu3(v,'K',h,TF,475,ar,TB,WT)
    rel_dinding(v); buka_wall(v); bawah(v); buka_base(v); meja(v)
    komen(v,'L',412,[('W5','Hood dan soket','Buka pintu, terus capai soket dan saluran hood.',(300,1150,2050)),
      ('W4','Ditunjuk tertutup','Pintu kanan W3 menghalang kalau serentak.',(WDp,540,1750)),
      ('B6','Tong gas','Pintu buka 90 darjah, engsel di tiang. Tong ditarik terus ke depan.',(300,1300,300))])
    komen(v,'R',412,[('W6 W7','Buka di atas kepala','Bawah pintu di 1800, kurang risiko terhantuk.',(500,2408,2100)),
      ('T1','Kabinet atas peti','Dalam 600, untuk kotak besar.',(500,3900,2250)),
      ('T2','Engsel di dinding','Pintu tak menghalang pintu peti.',(700,4345,1500)),
      ('B7 B8 B9','Tiga unit sama','450 setiap satu. Senarai potong yang sama.',(1000,2400,350))])
    return v
# ---------- jadual ----------
def jad():
    F=(('F1','Kaki batu kiri, tepi B1','17','Scribe ikut batu'),('F2','Tiang batu sinki, antara B3 dan B4','128','Panel klip atas lapik 68'),('F3','Bucu base (bentuk L)','50 + 137','Beri ruang laci B5 dan pintu B4'),('F4','Tiang batu dapur gas, antara B6 dan B7','128','Sama saiz F2'),('F5','Kaki batu kanan, tepi B9','41','Scribe ikut batu'),('F6','Bucu wall, antara W3 dan W4','52 + 20','Pintu boleh buka 90 darjah'),('F7','Antara W7 dan panel peti','26','Pintu W7 buka penuh'),('F8','T2 ke dinding kanan','10','Scribe. Takik di skirting 100 tinggi'),('F9','Belakang semua wall, atas 1753','25 tebal','Kayu lapik, sebab jubin timbul'),('F10','T3 ke tepi tingkap / tepi jubin','10 / 5','Silikon sahaja'))
    U=('Tanda satu garis aras keliling dapur di 2380. Semua kabinet atas gantung dari garis ni. Periksa siku bucu.','Wireman siapkan soket baru: belakang oven dan bawah tingkap. Tandakan saluran hood.','Pasang kayu lapik 25 di atas aras jubin, dan lapik 68 pada dua tiang batu.','Wall: W4 dulu (bucu), kemudian W3, W5, W6, W7, akhir sekali kotak atas T3.','Base: masukkan kotak B4 dari bukaan dapur gas, tolak ke bucu. Lepas ni baru B3, B2, B1.','B5, panel engsel B6, kemudian B7, B8, B9. Rapatkan muka semua di 568.','Letak kotak bawah T3 atas meja, skru ke kotak atas.','Panel peti, T2, kotak atas peti. Baru tolak peti masuk.','Pasang laci dan pintu, laras celah 3 mm.','Filler paling akhir: scribe ikut batu dan jubin. Lepas tu silikon.','Orang gas sambung dan uji bocor.')
    return '<div class="pg pt nt2" style="padding:10mm 8mm"><h1>5. Filler dan turutan pemasangan</h1><h2>Senarai filler</h2>'+tb(('Kod','Tempat','Lebar (mm)','Cara'),F,(8,42,16,34))+'<h2>Turutan pasang</h2><ol>'+''.join(f'<li>{u}</li>' for u in U)+'</ol><h2>Saiz yang saya ubah supaya muat</h2>'+tb(('Modul','Dulu','Sekarang','Sebab'),(('B3','950','930','Bukaan 2165 dulu tinggal 15 sahaja. Sekarang 35.'),('W3','690','650','Dulu 12 dari W4, terlalu rapat di bucu. Sekarang 52.'),('B7–B9','Mula 1747','Mula 1733','Supaya panel dua tiang sama saiz 128.')),(14,16,16,54))+'<h2 class="bad">Ukur sebelum potong</h2><ul><li>Tinggi bukaan batu di kiri, tengah dan kanan. Kotak 690 perlu sekurang-kurangnya 697.</li><li>Pepenjuru setiap bukaan batu, untuk tahu serong atau tidak.</li><li>Dalam tiang 482 dan 483, dan tegak atau tidak.</li></ul></div>'
CSS_P=CSS+'''@page{size:A4 portrait}.pg{width:210mm;height:296.5mm}.pt .tt{display:flex}.nt3{width:196mm;font:10pt/1.35 Arial,"Liberation Sans",sans-serif;margin-top:3mm}.nt3 ul{margin:0;padding-left:5mm}.nt3 p{margin:0 0 2mm}.nt3 table{border-collapse:collapse;width:100%}.nt3 td,.nt3 th{border:.25mm solid #999;padding:1mm 1.6mm;text-align:left;vertical-align:top;font-size:10pt}.nt3 th{background:#f3e4cc}.nt2 ol{margin:0 0 3mm;padding-left:6mm;font-size:10pt}'''
if __name__=='__main__':
    pot=''.join((hal(m1().o,VH,'1. Plan base: susunan, filler dan kedalaman',KET),hal(m2().o,VH,'2. Plan wall: susunan dan kedalaman',KET),ker(),tiang(),jad(),hal(m5().o,VH,'6. Plan base: semua terbuka','Merah = berlanggar'),hal(m6().o,VH,'7. Plan wall: semua terbuka','Merah = berlanggar')))
    A=persp(bukaA()); B=[s.replace('"bk"','"bk2"').replace('#bk)','#bk2)') for s in persp(bukaB())]
    lan=pg(A,-440,392,2320,1400,'8. Semua terbuka: dinding sinki')+pg(B,-440,392,2320,1400,'9. Semua terbuka: dinding dapur gas')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
        for n,c,h in (('a',CSS_P,pot),('b',CSS,lan)):
            g=b.new_page(); g.set_content(f'<meta charset=utf-8><style>{c}</style>'+h); g.pdf(path=f'/tmp/pasang_{n}.pdf',prefer_css_page_size=True,print_background=True)
        b.close()
    subprocess.run(['pdfunite','/tmp/pasang_a.pdf','/tmp/pasang_b.pdf',f'{OUT}/dapur-2-pemasangan.pdf'],check=True)
    for n in 'ab': os.remove(f'/tmp/pasang_{n}.pdf')
