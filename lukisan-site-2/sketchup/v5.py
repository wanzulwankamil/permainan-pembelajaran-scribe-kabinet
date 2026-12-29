UL=4380;WR=4362;T=25;TOP=860;SB=774;PL=75
C1='Kabinet base';C2='Kabinet wall dan tall';AR='Almari gerbang';LD='Lampu LED';AL='Alat elektrik'
TS,BS,TK,BK='Pintu sinki tutup','Pintu sinki buka','Pintu dapur gas tutup','Pintu dapur gas buka'
DM='Ukuran kabinet'
Ls={l.get_name():l for l in model.get_layers()}
for n in [C1,C2,AR,LD,AL,TS,BS,TK,BK,DM]:
    if n not in Ls:
        l=Layer(); l.set_name(n); model.add_layers([l]); Ls[n]=l
M={k:get_or_create_material(k,*c) for k,c in {'Greige':(207,195,181),'Dalam kabinet':(243,238,229),'Oak jalur':(214,166,104),'Oak belakang':(176,128,74),'Emas':(201,158,72),'LED':(255,226,160),'Aksesori kelabu':(92,94,98),'Aksesori chrome':(190,196,202),'Pinggan':(250,250,248),'Tong gas':(238,178,34),'Hitam':(32,32,35),'Botol':(120,72,40),'Botol hijau':(84,112,86),'Putih alat':(240,240,240),'Kuali':(48,48,52),'Ukuran dikira':(11,92,173)}.items()}
def P(u,w,h): return SUPoint3D(mm(UL-u),mm(WR-w),mm(h))
def grp(n,layer,par=None):
    g=Group(); (par.get_entities() if par else model.get_entities()).add_group(g); g.set_name(n)
    if layer: g.set_layer(Ls[layer])
    return g
def box(par,n,u0,u1,w0,w1,h0,h1,m):
    u0,u1=min(u0,u1),max(u0,u1);w0,w1=min(w0,w1),max(w0,w1)
    g=place_box(n,mm(UL-u1),mm(WR-w1),mm(h0),mm(u1-u0),mm(w1-w0),mm(h1-h0),M[m],par.get_entities()); g.set_material(M[m]); return g
def ext(par,n,ax,c0,c1,outer,holes,m):
    c0,c1=min(c0,c1),max(c0,c1)
    f={'u':lambda a,b,c:P(c,a,b),'w':lambda a,b,c:P(a,c,b),'h':lambda a,b,c:P(a,b,c)}[ax]
    def area(l): return sum(l[i][0]*l[(i+1)%len(l)][1]-l[(i+1)%len(l)][0]*l[i][1] for i in range(len(l)))
    if area(outer)<0: outer=outer[::-1]
    holes=[h[::-1] if area(h)>0 else h for h in holes]
    neg={'u':False,'w':True,'h':False}[ax]
    V=[];loops=[outer]+holes;st=[];N=[len(l) for l in loops]
    for l in loops:
        st.append(len(V)); V+=[f(p[0],p[1],c1) for p in l]+[f(p[0],p[1],c0) for p in l]
    G=GeometryInput(); G.set_vertices(V)
    def lp(ix,rev):
        q=LoopInput()
        for i in (ix[::-1] if rev else ix): q.add_vertex_index(i)
        return q
    top,G=G.add_face(lp(list(range(N[0])),neg)); bot,G=G.add_face(lp([N[0]+i for i in range(N[0])],not neg))
    for k in range(1,len(loops)):
        s=st[k];z=N[k]; G=G.face_add_inner_loop(top,lp([s+i for i in range(z)],neg)); G=G.face_add_inner_loop(bot,lp([s+z+i for i in range(z)],not neg))
    for k in range(len(loops)):
        s=st[k];z=N[k]
        for i in range(z):
            j=(i+1)%z; _,G=G.add_face(lp([s+z+i,s+z+j,s+j,s+i],neg))
    g=Group(); par.get_entities().add_group(g); g.get_entities().fill(G,weld_vertices=True); g.set_name(n); apply_material(g,M[m]); g.set_material(M[m]); return g
def rc(a,b,c,d): return [(a,c),(b,c),(b,d),(a,d)]
def bx(par,n,wall,a0,a1,d0,d1,h0,h1,m):
    """Kotak ikut dinding: a = sepanjang dinding, d = keluar dari dinding."""
    return box(par,n,a0,a1,d0,d1,h0,h1,m) if wall=='S' else box(par,n,d0,d1,a0,a1,h0,h1,m)
def kotak(par,n,wall,a0,a1,d0,d1,h0,h1,rak=(),atas=True,bawah=True,rd=None):
    g=grp(n,None,par); t=18; I='Dalam kabinet'
    bx(g,'Tepi 1',wall,a0,a0+t,d0,d1,h0,h1,I); bx(g,'Tepi 2',wall,a1-t,a1,d0,d1,h0,h1,I)
    if bawah: bx(g,'Bawah',wall,a0+t,a1-t,d0,d1,h0,h0+t,I)
    if atas: bx(g,'Atas',wall,a0+t,a1-t,d0,d1,h1-t,h1,I)
    lo=h0+(t if bawah else 0); hi=h1-(t if atas else 0)
    bx(g,'Belakang',wall,a0+t,a1-t,d0,d0+6,lo,hi,I)
    for h in rak: bx(g,'Rak',wall,a0+t,a1-t,d0+6,rd or d1-20,h,h+t,I)
    return g
def muka(par,n,wall,ah,az,h0,h1,f,buka=False,hd=None,fr=58,gril=False,geser=0):
    """Pintu/muka shaker. ah = tepi engsel, az = tepi bebas, f = muka kotak. geser = ditarik keluar."""
    g=grp(n,None,par); s=1 if az>ah else -1; W=abs(az-ah)-3; ah=ah+1.5*s; h0+=1.5;h1-=1.5; k=20
    def B(nm,s0,s1,z0,z1,t0,t1,m):
        if buka: bx(g,nm,wall,ah+s*(k-t0),ah+s*(k-t1),f+4+s0,f+4+s1,z0,z1,m)
        else: bx(g,nm,wall,ah+s*s0,ah+s*s1,f+geser+t0,f+geser+t1,z0,z1,m)
    B('Panel',0,W,h0,h1,0,13,'Greige')
    pl=lambda s0,s1:rc(s0,s1,0,0)
    if buka: a=lambda x:f+4+x; c0,c1=ah+s*(k-13),ah; ax='u' if wall=='S' else 'w'
    else: a=lambda x:ah+s*x; c0,c1=f+geser+13,f+geser+20; ax='w' if wall=='S' else 'u'
    lo=h0+(fr if not gril else 130)
    ext(g,'Bingkai shaker',ax,c0,c1,rc(a(0),a(W),h0,h1),[rc(a(fr),a(W-fr),lo,h1-fr)],'Greige')
    if gril:
        for i in range(5): B('Gril angin',fr,W-fr,h0+30+i*18,h0+38+i*18,20,21,'Hitam')
    if hd=='H':
        c=W/2; z=(h0+h1)/2 if h1-h0<200 else h1-90; L=min(80,W*.3)
        B('Pemegang',c-L,c+L,z-5,z+5,28,38,'Emas')
        for q in (c-L+8,c+L-18): B('Kaki pemegang',q,q+10,z-5,z+5,20,28,'Emas')
    elif hd:
        x=W-fr/2; z0=h1-60-170 if hd=='A' else h0+60
        B('Pemegang',x-5,x+5,z0,z0+170,28,38,'Emas')
        for q in (z0+10,z0+150): B('Kaki pemegang',x-5,x+5,q,q+10,20,28,'Emas')
    return g
H0,H1=PL,PL+690; BF=550; WF=345; LO,CE=1580,3180; H=3230
# ================= BASE: kotak =================
s=grp('Base dinding sinki',C1)
kotak(s,'B1 600 rak','S',2641,3241,10,BF,H0,H1,rak=(410,),rd=450)
kotak(s,'B2 600 rak pinggan bawah','S',2041,2641,10,BF,H0,H1)
kotak(s,'B3 930 bawah sinki','S',1111,2041,10,BF,H0,H1,atas=False)
kotak(s,'B4 350 laci','S',633,983,10,BF,H0,H1)
for n,a,b in (('Filler 17',3241,3258),('Panel tiang 128',983,1111),('Filler bucu 63',570,633)): bx(s,n,'S',a,b,BF,BF+20,H0,H1,'Greige')
s=grp('Base dinding dapur gas',C1)
kotak(s,'B5 920 magic corner','K',235,1155,10,BF,H0,H1,atas=False)
bx(s,'B5 panel engsel','K',1587,1605,10,BF,H0,H1,'Dalam kabinet')
kotak(s,'B6 200 rak botol','K',1733,1933,10,BF,H0,H1)
kotak(s,'B7 650 kuali','K',1933,2583,10,BF,H0,H1,rak=())
kotak(s,'B8 500 laci','K',2583,3083,10,BF,H0,H1)
for n,a,b in (('Filler bucu 135',570,705),('Panel tiang 128',1605,1733),('Filler 41',3083,3124)): bx(s,n,'K',a,b,BF,BF+20,H0,H1,'Greige')
# ================= WALL: kotak =================
s=grp('Wall dinding sinki',C2)
kotak(s,'W1 470','S',2255,2725,T,WF,LO,CE,rak=(1960,2380,2780))
kotak(s,'W2 1190 atas tingkap','S',1065,2255,T,WF,2400,CE,rak=(2780,))
kotak(s,'W3 600 rak pinggan atas','S',465,1065,T,WF,LO,CE,rak=(2380,2780))
bx(s,'Filler bucu 100','S',365,465,WF,WF+20,LO,CE,'Greige')
bx(s,'Filler siling','S',365,3365,WF,WF+20,CE,H,'Greige')
s=grp('Wall dinding dapur gas',C2)
kotak(s,'W4 679 bucu','K',T,704,T,WF,LO,CE,rak=(1960,2380,2780))
kotak(s,'W5 900 hood','K',704,1604,T,WF,1625,CE,rak=(2380,2780))
bx(s,'Hood slim 900','K',704,1604,T,WF+60,1580,1622,'Hitam')
kotak(s,'W6 800','K',1604,2404,T,WF,1800,CE,rak=(2160,2480,2820)); kotak(s,'W7 800','K',2404,3204,T,WF,1800,CE,rak=(2160,2480,2820))
bx(s,'Filler 20','K',365,385,WF,WF+20,LO,CE,'Greige'); bx(s,'Filler 30','K',3204,3234,WF,WF+20,1800,CE,'Greige')
bx(s,'Filler siling','K',365,3234,WF,WF+20,CE,H,'Greige')
s=grp('Rumah peti sejuk',C2)
bx(s,'Panel kiri','K',3234,3252,2,620,0,H,'Greige'); bx(s,'Panel kanan','K',4202,4220,2,620,0,H,'Greige')
kotak(s,'T1 950 atas peti','K',3252,4202,10,600,1860,CE,rak=(2320,2760))
bx(s,'Filler siling','K',3252,4202,600,620,CE,H,'Greige')
ext(s,'Filler atas T2','u',600,620,[(4220,2372),(4362,2372),(4362,2378),(4310,2378),(4310,2462),(4362,2462),(4362,H),(4220,H)],[],'Greige')
# ================= GERBANG =================
s=grp('Almari gerbang 640',AR); a0,a1=2725,3365; o0,o1=2785,3305; sp=2440; r=260; m=(o0+o1)/2
arc=lambda R:[(m+R*math.cos(math.pi*i/28),sp+R*math.sin(math.pi*i/28)) for i in range(29)]
ext(s,'Muka gerbang','w',WF,WF+20,[(a1,TOP),(a1,H),(a0,H),(a0,TOP),(o0,TOP)]+arc(r)[::-1]+[(o1,TOP)],[],'Greige')
ext(s,'Pelapik gerbang','w',45,WF,[(o1+12,TOP)]+arc(r+12)+[(o0-12,TOP),(o0,TOP)]+arc(r)[::-1]+[(o1,TOP)],[],'Greige')
bx(s,'Tepi kiri','S',a1-18,a1,45,WF,TOP,H,'Greige'); bx(s,'Tepi kanan','S',a0,a0+18,45,WF,TOP,H,'Dalam kabinet')
bx(s,'Papan belakang','S',a0+18,a1-18,33,45,TOP,H,'Oak belakang')
for i in range(16):
    c=o0+20+i*32; 
    tp=sp+math.sqrt(max(0,r*r-max(abs(c-11-m),abs(c+11-m))**2)); bx(s,'Jalur kayu','S',c-11,c+11,45,57,TOP,tp-2,'Oak jalur')
for h in (1230,1640,2060): bx(s,'Rak gerbang','S',o0,o1,57,325,h,h+30,'Greige')
# ================= LED =================
s=grp('LED atas',LD)
for h in (1230,1640,2060): bx(s,'LED rak','S',o0+15,o1-15,62,72,h-8,h,'LED')
ext(s,'LED keliling gerbang','w',WF-22,WF-12,[(o1-1,TOP+2)]+arc(r-1)+[(o0+1,TOP+2),(o0+7,TOP+2)]+arc(r-7)[::-1]+[(o1-7,TOP+2)],[],'LED')
bx(s,'LED W1','S',2270,2710,60,72,LO-8,LO,'LED'); bx(s,'LED W3','S',480,1050,60,72,LO-8,LO,'LED'); bx(s,'LED W4','K',90,690,60,72,LO-8,LO,'LED'); bx(s,'LED W6 W7','K',1625,3190,60,72,1792,1800,'LED')
s=grp('LED bawah',LD); bx(s,'LED bibir meja sinki','S',640,3250,585,595,SB-8,SB,'LED'); bx(s,'LED bibir meja dapur gas','K',640,3118,590,600,SB-8,SB,'LED')
# ================= ALAT =================
s=grp('Dispenser 310x470x490',AL); box(s,'Badan',2335,2645,60,300,TOP,TOP+490,'Putih alat'); box(s,'Kepala',2335,2645,300,530,TOP+270,TOP+490,'Hitam'); box(s,'Tapak',2335,2645,300,530,TOP,TOP+40,'Putih alat')
s=grp('Oven 560x320x280',AL); box(s,'Badan',45,350,2650,3170,TOP+10,TOP+290,'Hitam'); box(s,'Kaca',350,356,2660,3020,TOP+40,TOP+260,'Kuali'); box(s,'Tombol',350,358,3050,3155,TOP+40,TOP+260,'Aksesori kelabu')
s=grp('Rice cooker 260x380x240',AL); box(s,'Badan',60,440,2330,2590,TOP,TOP+200,'Putih alat'); box(s,'Penutup',70,430,2340,2580,TOP+200,TOP+240,'Aksesori kelabu')
s=grp('Soket baru dan rel',AL); box(s,'Soket berkembar baru',T,T+9,2560,2706,TOP+300,TOP+386,'Soket') if 'Soket' in M else box(s,'Soket berkembar baru',T,T+9,2560,2706,TOP+300,TOP+386,'Aksesori chrome')
box(s,'Soket baru dispenser',2290,2376,T,T+9,1400,1486,'Aksesori chrome')
# ================= PINTU TUTUP =================
DR=((H1-180,H1),(H1-180-255,H1-180),(H0,H0+255)); d3=lambda g,w,a,b,gs=0:[muka(g,'Muka laci',w,a,b,p,q,BF,hd='H',fr=42 if q-p<200 else 52,geser=gs) for p,q in DR]
MID=(H0+H1)/2
def sinki(buka):
    g=grp('Pintu dinding sinki '+('buka' if buka else 'tutup'),BS if buka else TS)
    muka(g,'B1 pintu','S',3241,2941,H0,H1,BF,buka,'A'); muka(g,'B1 pintu','S',2641,2941,H0,H1,BF,buka,'A')
    muka(g,'B3 pintu','S',2041,1576,H0,H1,BF,buka,'A'); muka(g,'B3 pintu','S',1111,1576,H0,H1,BF,buka,'A')
    muka(g,'W1 pintu','S',2725,2255,LO,CE,WF,buka,'B')
    muka(g,'W2 pintu','S',2255,1660,2400,CE,WF,buka,'B'); muka(g,'W2 pintu','S',1065,1660,2400,CE,WF,buka,'B')
    muka(g,'W3 pintu','S',1065,765,LO,CE,WF,buka,'B'); muka(g,'W3 pintu','S',465,765,LO,CE,WF,buka,'B')
    if not buka:
        muka(g,'B2 muka','S',2041,2641,H0,MID,BF,hd='H'); muka(g,'B2 muka','S',2041,2641,MID,H1,BF,hd='H'); d3(g,'S',633,983); return
    for i,(p,q,gs) in enumerate(((H0,MID,450),(MID,H1,300))):
        muka(g,'B2 muka','S',2041,2641,p,q,BF,hd='H',geser=gs); x=grp('RE30160+31160 bakul pinggan',None,g)
        bakul(x,'S',2059,2623,BF+gs-455,BF+gs-2,p+40,175,'Aksesori kelabu')
        if i: [box(x,'Pinggan',2085,2325,BF+gs-420+k*42,BF+gs-412+k*42,p+50,p+230,'Pinggan') for k in range(9)]
        else: [box(x,'Mangkuk',2090+k*170,2230+k*170,BF+gs-380+j*180,BF+gs-240+j*180,p+48,p+118,'Pinggan') for k in range(3) for j in range(2)]
    laci(g,'S',633,983,(260,350,450))
def bakul(g,wall,a0,a1,d0,d1,h,t,m):
    bx(g,'Tapak',wall,a0,a1,d0,d1,h,h+6,m)
    for z in (h+t*.45,h+t-12):
        bx(g,'Rel',wall,a0,a0+8,d0,d1,z,z+8,m); bx(g,'Rel',wall,a1-8,a1,d0,d1,z,z+8,m); bx(g,'Rel',wall,a0+8,a1-8,d0,d0+8,z,z+8,m); bx(g,'Rel',wall,a0+8,a1-8,d1-8,d1,z,z+8,m)
def laci(g,wall,a0,a1,gs,tray=False):
    for (p,q),k,hh in zip(DR,gs,(84,167,167)):
        muka(g,'Muka laci',wall,a0,a1,p,q,BF,hd='H',fr=42 if q-p<200 else 52,geser=k); x=grp('Slimline H'+str(hh),None,g); f=BF+k; m='Aksesori kelabu'; b=p+28
        bx(x,'Tapak',wall,a0+40,a1-40,f-476,f,b,b+16,'Aksesori chrome'); bx(x,'Tepi',wall,a0+27,a0+40,f-490,f,b,b+hh,m); bx(x,'Tepi',wall,a1-40,a1-27,f-490,f,b,b+hh,m); bx(x,'Belakang',wall,a0+40,a1-40,f-490,f-476,b,b+hh,m)
        if tray and hh==84:
            for j in range(1,5): bx(x,'Tray sudu garfu C450K',wall,a0+40+j*(a1-a0-80)/5-3,a0+40+j*(a1-a0-80)/5+3,f-470,f-6,b+16,b+66,'Putih alat')
sinki(False)
def dapur(buka):
    g=grp('Pintu dinding dapur gas '+('buka' if buka else 'tutup'),BK if buka else TK)
    muka(g,'B5 pintu magic corner','K',1155,705,H0,H1,BF,buka,'A',gril=True) if not buka else muka(g,'B5 pintu magic corner','K',1155,705,H0,H1,BF,True,'A',gril=True)
    muka(g,'B5 pintu gas','K',1605,1155,H0,H1,BF,buka,'A',gril=True)
    muka(g,'B7 pintu','K',1933,2258,H0,H1,BF,buka,'A'); muka(g,'B7 pintu','K',2583,2258,H0,H1,BF,buka,'A')
    muka(g,'W4 pintu','K',704,385,LO,CE,WF,buka,'B')
    muka(g,'W5 pintu','K',704,1154,1625,CE,WF,buka,'B'); muka(g,'W5 pintu','K',1604,1154,1625,CE,WF,buka,'B')
    for a in (1604,2404): muka(g,'W6 W7 pintu','K',a,a+400,1800,CE,WF,buka,'B'); muka(g,'W6 W7 pintu','K',a+800,a+400,1800,CE,WF,buka,'B')
    muka(g,'T1 pintu','K',3252,3727,1860,CE,600,buka,'B'); muka(g,'T1 pintu','K',4202,3727,1860,CE,600,buka,'B')
    muka(g,'T2 pintu penyapu','K',4352,4220,H0,2370,600,buka,None,fr=32)
    if not buka:
        muka(g,'B6 muka','K',1733,1933,H0,H1,BF,hd='H',fr=45); d3(g,'K',2583,3083); return
    k=450; f=BF+k; muka(g,'B6 muka','K',1733,1933,H0,H1,BF,hd='H',fr=45,geser=k); x=grp('RENO 200 rak botol',None,g)
    for h in (H0+50,H0+350):
        bakul(x,'K',1753,1913,f-470,f-4,h,110,'Aksesori kelabu')
        for j in range(5): bx(x,'Botol','K',1795,1865,f-450+j*88,f-385+j*88,h+6,h+(250 if h<300 else 170)-j%2*30,('Botol','Botol hijau','Putih alat')[j%3])
    laci(g,'K',2583,3083,(260,350,450),True)
    x=grp('AG900/02 magic corner',None,g)
    for h in (H0+50,H0+340):
        bakul(x,'K',735,1115,BF+30,BF+420,h,110,'Aksesori kelabu'); bakul(x,'K',735,1115,60,500,h,110,'Aksesori kelabu')
        bx(x,'Periuk','K',790,1010,BF+90,BF+330,h+6,h+136,'Aksesori chrome')
    x=grp('AR-14GC tarik gas',None,g); bx(x,'Dulang gas','K',1215,1545,250,720,PL,PL+45,'Aksesori kelabu')
    c=Group(); x.get_entities().add_group(c); c.get_entities().fill(build_lofted_solid([(mm(PL+45),mm(150)),(mm(PL+470),mm(150))],n=24),weld_vertices=True); c.set_name('Tong gas'); c.set_transform(translation(mm(UL-530),mm(WR-1380),0)); apply_material(c,M['Tong gas']); c.set_material(M['Tong gas'])
    c=Group(); x.get_entities().add_group(c); c.get_entities().fill(build_lofted_solid([(mm(PL+470),mm(80)),(mm(PL+560),mm(80))],n=16),weld_vertices=True); c.set_name('Kepala tong'); c.set_transform(translation(mm(UL-530),mm(WR-1380),0)); apply_material(c,M['Tong gas']); c.set_material(M['Tong gas'])
    x=grp('TS02 RN-6 tarik kuali',None,g); bx(x,'Rel','K',2188,2328,300,760,H1-58,H1-18,'Hitam')
    for j,R in enumerate((170,150,130)):
        u=690-j*130; ext(x,'Kuali','u',u,u+45,[(2258+R*math.cos(math.pi*i/14),H1-330+R*math.sin(math.pi*i/14)) for i in range(28)],[],'Kuali'); bx(x,'Tangkai','K',2250,2266,u+10,u+24,H1-330+R,H1-58,'Oak belakang')
dapur(False); sinki(True); dapur(True)
# ================= SCENE =================
def cam(e,t,fov=None,oh=None,up=(0,0,1)):
    c=Camera(); c.set_orientation(P(*e),P(*t),SUVector3D(*up))
    if oh: c.set_orthographic_frustum_height(mm(oh))
    else: c.enable_perspective(); c.set_perspective_frustum_fov(fov)
    return c
UK=['Ukuran dinding sinki','Ukuran dinding dapur gas','Ukuran plan','Ukuran bawah meja']; KR='Dinding kanan dan kiri'; SI='Siling'
CS=((1900,4900,1600),(1900,0,1600),50); CK=((4100,2181,1600),(0,2181,1600),52); FT='Peti sejuk (rujukan)'
S=[('V5 Macam gambar client',cam((3150,6300,1600),(1600,900,1560),50),UK+[BS,BK,KR]),
('V5 Dinding sinki',cam(*CS),UK+[BS,BK,KR,FT]),('V5 Dinding dapur gas',cam(*CK),UK+[BS,BK]),
('V5 Sinki buka',cam(*CS),UK+[TS,BK,KR,FT]),('V5 Dapur gas buka',cam(*CK),UK+[BS,TK]),
('V5 Plan base',cam((1900,2181,9000),(1900,2181,0),oh=5200,up=(0,1,0)),UK+[BS,BK,TS,TK,SI,C2,AR,LD,AL,'Meja batu','Sinki, paip, dapur gas','Jubin'])]
sc=[]
for n,_,_ in S:
    x=Scene(); x.set_name(n); sc.append(x)
model.add_scenes(sc)
NEW=[C1,C2,AR,LD,AL,TS,BS,TK,BK]
for x,(n,c,hid) in zip(sc,S):
    x.set_use_camera(True); x.set_camera(c); x.set_use_hidden_layers(True)
    for l in hid: x.add_layer(Ls[l])
for x in model.get_scenes():
    if x.get_name()[:2]!='V5':
        for l in NEW: x.add_layer(Ls[l])
for l in Ls: Ls[l].set_visibility(l not in S[0][2])
model.set_active_scene(sc[0]); model.set_camera(cam((3150,6300,1600),(1600,900,1560),50))
v=validate_model_solids()
result={'n':len(v),'bad':[z['path'] for z in v if not z['solid']][:20],'scenes':[x.get_name() for x in model.get_scenes()]}
