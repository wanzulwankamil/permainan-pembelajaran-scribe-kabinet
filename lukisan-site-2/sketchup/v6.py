UL=4380;WR=4362;T=25;TOP=860;SB=774;PL=75
C1='Kabinet base';C2='Kabinet wall dan tall';AR='Ruang hood (belum beli)';LD='Lampu LED';AL='Alat elektrik'
TS,BS,TK,BK='Pintu sinki tutup','Pintu sinki buka','Pintu dapur gas tutup','Pintu dapur gas buka'
Ls={l.get_name():l for l in model.get_layers()}
for n in [C1,C2,AR,LD,AL,TS,BS,TK,BK,]:
    if n not in Ls:
        l=Layer(); l.set_name(n); model.add_layers([l]); Ls[n]=l
M={k:get_or_create_material(k,*c) for k,c in {'Greige':(207,195,181),'Dalam kabinet':(243,238,229),'Oak jalur':(214,166,104),'Oak belakang':(176,128,74),'Emas':(201,158,72),'LED':(255,226,160),'Aksesori kelabu':(92,94,98),'Aksesori chrome':(190,196,202),'Pinggan':(250,250,248),'Tong gas':(238,178,34),'Hitam':(32,32,35),'Botol':(120,72,40),'Botol hijau':(84,112,86),'Putih alat':(240,240,240),'Kuali':(48,48,52),'Ruang hood':(70,130,200,90),'Ukuran dikira':(11,92,173)}.items()}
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
H0,H1=PL,PL+690; BF=530; WF=345; LO,CE=1580,2380
def cyl(par,n,u,w,z0,z1,R,m,k=20):
    c=Group(); par.get_entities().add_group(c); c.get_entities().fill(build_lofted_solid([(mm(z0),mm(R)),(mm(z1),mm(R))],n=k),weld_vertices=True); c.set_name(n); c.set_transform(translation(mm(UL-u),mm(WR-w),0)); apply_material(c,M[m]); c.set_material(M[m])
# --- base ---
s=grp('Base dinding sinki',C1)
kotak(s,'B1 500 laci','S',2698,3198,10,BF,H0,H1); kotak(s,'B2 600 rak pinggan bawah','S',2098,2698,10,BF,H0,H1); kotak(s,'B3 1000 bawah sinki','S',1098,2098,10,BF,H0,H1,atas=False)
g=grp('B4 800 bucu',None,s); I='Dalam kabinet'
for n,a,b,c,d,e,f in (('Tepi',185,203,10,BF,H0,H1),('Atas',203,985,16,BF,H1-18,H1),('Belakang',203,985,10,16,H0,H1),('Tiang engsel',985,1003,484,BF,H0,H1)): box(g,n,a,b,c,d,e,f,I)
for n,a,b in (('Filler 60',3198,3258),('Panel tiang 95',1003,1098)): bx(s,n,'S',a,b,BF,BF+20,H0,H1,'Greige')
s=grp('Base dinding dapur gas',C1)
kotak(s,'B5 900 bawah dapur gas','K',711,1611,10,BF,H0,H1,atas=False); kotak(s,'B6 200 rak botol','K',1751,1951,10,BF,H0,H1); kotak(s,'B7 600 kuali','K',1951,2551,10,BF,H0,H1); kotak(s,'B8 500 laci','K',2551,3051,10,BF,H0,H1)
for n,a,b in (('Panel tiang 140',1611,1751),('Filler 73',3051,3124)): bx(s,n,'K',a,b,BF,BF+20,H0,H1,'Greige')
# --- wall ---
for n in ('Bucu A: bakul AK180',):
    if n not in Ls: l=Layer(); l.set_name(n); model.add_layers([l]); Ls[n]=l
s=grp('Bucu A panel','Bucu A: bakul AK180'); bx(s,'Panel bucu 141','K',570,711,BF,BF+20,H0,H1,'Greige'); box(s,'Panel buta',203,550,512,BF,H0+18,H1-18,'Dalam kabinet'); box(s,'Bawah',203,985,16,BF,H0,H0+18,'Dalam kabinet')
s=grp('Wall dinding sinki',C2)
kotak(s,'W1 700 atas alat','S',2665,3365,T,425,LO,CE,rak=(1980,)); kotak(s,'W2 400','S',2265,2665,T,WF,LO,CE,rak=(1980,)); kotak(s,'W3 600 rak pinggan atas','S',465,1065,T,WF,LO,CE,rak=(2110,))
bx(s,'Filler bucu 100','S',365,465,WF,WF+20,LO,CE,'Greige')
g=grp('Rak pinggan atas 304-600',None,s); m='Aksesori chrome'
for h in (1625,1840):
    for w in (60,170,285): box(g,'Rod',483,1047,w,w+8,h,h+8,m)
    for a in (483,1041): box(g,'Tepi',a,a+6,50,300,h-10,h+20,m)
box(g,'Dulang air',489,1041,55,295,1602,1608,m)
for k in range(12): box(g,'Pinggan',520+k*40,526+k*40,75,275,1850,2050,'Pinggan')
for k in range(4): cyl(g,'Mangkuk',555+k*140,175,1633,1700,58,'Pinggan')
s=grp('Stesen alat 700',C2); O='Oak jalur'
box(s,'Tepi kiri',3347,3365,T,445,TOP,LO,O); box(s,'Tepi kanan',2665,2683,T,445,TOP,LO,O); box(s,'Rak oven',2683,3347,T,445,1200,1218,O); box(s,'Belakang',2683,3347,T,31,TOP,1200,'Oak belakang'); box(s,'Belakang',2683,3347,T,31,1218,LO,'Oak belakang')
for i in range(20): box(s,'Jalur kayu',2690+i*33,2711+i*33,31,41,TOP,1200,O)
s=grp('Wall dinding dapur gas',C2)
kotak(s,'W4 679 bucu','K',T,704,T,WF,LO,CE,rak=(1840,2110)); kotak(s,'W5 900 atas hood','K',704,1604,T,WF,1980,CE)
kotak(s,'W6 800 atas tingkap','K',1604,2404,T,WF,1800,CE,rak=(2090,)); kotak(s,'W7 800 atas tingkap','K',2404,3204,T,WF,1800,CE,rak=(2090,))
bx(s,'Filler 20','K',365,385,WF,WF+20,LO,CE,'Greige'); bx(s,'Filler 30','K',3204,3234,WF,WF+20,1800,CE,'Greige')
s=grp('Rumah peti sejuk',C2)
bx(s,'Panel kiri','K',3234,3252,2,620,0,CE,'Greige'); bx(s,'Panel kanan','K',4202,4220,2,620,0,CE,'Greige'); kotak(s,'T1 950 atas peti','K',3252,4202,10,600,1860,CE)
s=grp('Ruang hood 900x400',AR); box(s,'Ruang hood',T,500,706,1602,1580,1978,'Ruang hood')
# --- LED ---
s=grp('LED atas',LD); L='LED'
for n,a,b,h in (('LED oven',2700,3330,1580),('LED rice cooker',2700,3330,1200),('LED W2',2280,2650,1580),('LED W3',480,1050,1580)): bx(s,n,'S',a,b,60,72,h-8,h,L)
bx(s,'LED W4','K',90,690,60,72,1572,1580,L); bx(s,'LED W6 W7','K',1625,3190,60,72,1792,1800,L)
s=grp('LED bawah',LD); bx(s,'LED bibir meja sinki','S',640,3250,575,585,SB-8,SB,L); bx(s,'LED bibir meja dapur gas','K',640,3118,580,590,SB-8,SB,L)
# --- alat ---
s=grp('Dispenser 310x470x490',AL); box(s,'Badan',2310,2620,60,300,TOP,TOP+490,'Putih alat'); box(s,'Kepala',2310,2620,300,530,TOP+270,TOP+490,'Hitam'); box(s,'Tapak',2310,2620,300,530,TOP,TOP+40,'Putih alat')
s=grp('Oven 560x320x280',AL); box(s,'Badan',2735,3295,60,380,1228,1508,'Hitam'); box(s,'Kaca',2880,3285,380,386,1258,1478,'Kuali'); box(s,'Tombol',2745,2860,380,388,1258,1478,'Aksesori kelabu')
s=grp('Rice cooker 260x380x240',AL); box(s,'Badan',2990,3250,100,480,TOP,TOP+200,'Putih alat'); box(s,'Penutup',3000,3240,110,470,TOP+200,TOP+240,'Aksesori kelabu')
s=grp('Soket baru',AL); box(s,'Soket stesen alat',2720,2866,41,50,1040,1126,'Aksesori chrome'); box(s,'Soket meja dapur gas',T,T+9,2560,2706,1100,1186,'Aksesori chrome')
# --- pintu ---
DR=((H1-180,H1),(H1-435,H1-180),(H0,H0+255)); MID=(H0+H1)/2
def d3(g,w,a,b): [muka(g,'Muka laci',w,a,b,p,q,BF,hd='H',fr=42 if q-p<200 else 52) for p,q in DR]
def bakul(g,wall,a0,a1,d0,d1,h,t,m):
    bx(g,'Tapak',wall,a0,a1,d0,d1,h,h+6,m)
    for z in (h+t*.45,h+t-12):
        bx(g,'Rel',wall,a0,a0+8,d0,d1,z,z+8,m); bx(g,'Rel',wall,a1-8,a1,d0,d1,z,z+8,m); bx(g,'Rel',wall,a0+8,a1-8,d0,d0+8,z,z+8,m); bx(g,'Rel',wall,a0+8,a1-8,d1-8,d1,z,z+8,m)
def laci(g,wall,a0,a1,tray=False):
    for (p,q),k,hh in zip(DR,(260,350,450),(84,167,167)):
        muka(g,'Muka laci',wall,a0,a1,p,q,BF,hd='H',fr=42 if q-p<200 else 52,geser=k); x=grp('RN-690-'+str(hh),None,g); f=BF+k; m='Aksesori kelabu'; b=p+28
        bx(x,'Tapak',wall,a0+40,a1-40,f-476,f,b,b+16,'Aksesori chrome'); bx(x,'Tepi',wall,a0+27,a0+40,f-490,f,b,b+hh,m); bx(x,'Tepi',wall,a1-40,a1-27,f-490,f,b,b+hh,m); bx(x,'Belakang',wall,a0+40,a1-40,f-490,f-476,b,b+hh,m)
        if tray and hh==84:
            for j in range(1,5): bx(x,'Tray C450K',wall,a0+40+j*84-3,a0+40+j*84+3,f-470,f-6,b+16,b+66,'Putih alat')
def sinki(buka):
    g=grp('Pintu dinding sinki '+('buka' if buka else 'tutup'),BS if buka else TS); X=lambda n,a,b,h,k,f,p:muka(g,n,'S',a,b,h,k,f,buka,p)
    X('B3 pintu',2098,1598,H0,H1,BF,'A'); X('B3 pintu',1098,1598,H0,H1,BF,'A'); X('B4 pintu bucu',1003,553,H0,H1,BF,'A')
    X('W1 pintu',3365,3015,LO,CE,425,'B'); X('W1 pintu',2665,3015,LO,CE,425,'B'); X('W2 pintu',2665,2265,LO,CE,WF,'B'); X('W3 pintu',1065,765,LO,CE,WF,'B'); X('W3 pintu',465,765,LO,CE,WF,'B')
    if not buka:
        for p,q in ((H0,MID),(MID,H1)): muka(g,'B2 muka','S',2098,2698,p,q,BF,hd='H')
        d3(g,'S',2698,3198); return
    for i,(p,q,gs) in enumerate(((H0,MID,450),(MID,H1,300))):
        muka(g,'B2 muka','S',2098,2698,p,q,BF,hd='H',geser=gs); x=grp('RE30160+31160',None,g); y=BF+gs
        bakul(x,'S',2116,2680,y-455,y-2,p+40,175,'Aksesori kelabu')
        if i: [box(x,'Pinggan',2150,2390,y-420+k*42,y-412+k*42,p+50,p+230,'Pinggan') for k in range(9)]
        else: [cyl(x,'Mangkuk',2220+k*170,y-310+j*180,p+48,p+118,72,'Pinggan') for k in range(3) for j in range(2)]
    laci(g,'S',2698,3198,True)
    x=grp('AK180/01 bakul pusing',None,g); hd=lambda R,o:[(625+o+R*math.cos(math.pi*(i/20-.5)),455+R*math.sin(math.pi*(i/20-.5))) for i in range(21)]
    cyl(x,'Tiang bakul',625,455,H0+18,H1-18,14,'Aksesori chrome')
    for h in (H0+60,H0+360):
        ext(x,'Bakul','h',h,h+6,[(660,455-353)]+hd(355,0)[1:-1]+[(660,455+353)],[],'Aksesori chrome'); ext(x,'Rel','h',h+45,h+51,[(660,102)]+hd(355,0)[1:-1]+[(660,808)],[[(668,115)]+hd(346,0)[2:-2]+[(668,795)]],'Aksesori chrome')
        cyl(x,'Periuk',800,640,h+6,h+146,110,'Aksesori kelabu'); cyl(x,'Periuk',790,350,h+6,h+126,95,'Pinggan')
def dapur(buka):
    g=grp('Pintu dinding dapur gas '+('buka' if buka else 'tutup'),BK if buka else TK); X=lambda n,a,b,h,k,f,p,**z:muka(g,n,'K',a,b,h,k,f,buka,p,**z)
    X('B5 pintu',711,1161,H0,H1,BF,'A',gril=True); X('B5 pintu',1611,1161,H0,H1,BF,'A',gril=True); X('B7 pintu',1951,2251,H0,H1,BF,'A'); X('B7 pintu',2551,2251,H0,H1,BF,'A')
    X('W4 pintu',704,385,LO,CE,WF,'B'); X('W5 pintu',704,1154,1980,CE,WF,'B'); X('W5 pintu',1604,1154,1980,CE,WF,'B')
    for a in (1604,2404): X('W6 W7 pintu',a,a+400,1800,CE,WF,'B'); X('W6 W7 pintu',a+800,a+400,1800,CE,WF,'B')
    X('T1 pintu',3252,3727,1860,CE,600,'B'); X('T1 pintu',4202,3727,1860,CE,600,'B'); X('T2 pintu penyapu',4352,4220,H0,2370,600,None,fr=32)
    if not buka: muka(g,'B6 muka','K',1751,1951,H0,H1,BF,hd='H',fr=45); d3(g,'K',2551,3051); return
    k=450; f=BF+k; muka(g,'B6 muka','K',1751,1951,H0,H1,BF,hd='H',fr=45,geser=k); x=grp('RENO 200 rak botol',None,g)
    for h in (H0+50,H0+350):
        bakul(x,'K',1771,1931,f-470,f-4,h,110,'Aksesori kelabu')
        for j in range(5): cyl(x,'Botol',f-420+j*88,1851,h+6,h+(250 if h<300 else 170)-j%2*30,33,('Botol','Botol hijau','Putih alat')[j%3],12)
    laci(g,'K',2551,3051)
    x=grp('AR-14GC tarik gas',None,g); bx(x,'Dulang gas','K',1200,1530,250,720,H0+18,H0+63,'Aksesori kelabu'); cyl(x,'Tong gas',520,1365,H0+63,H0+488,150,'Tong gas',24); cyl(x,'Kepala tong',520,1365,H0+488,H0+570,80,'Tong gas',16)
    x=grp('Periuk besar',None,g); cyl(x,'Periuk',330,900,H0+18,H0+260,130,'Aksesori chrome',24); cyl(x,'Penutup',330,900,H0+260,H0+285,135,'Aksesori kelabu',24)
    x=grp('TS02 RN-6 tarik kuali',None,g); bx(x,'Rel','K',2181,2321,300,760,H1-58,H1-18,'Hitam')
    for j,R in enumerate((170,150,130)):
        u=690-j*130; ext(x,'Kuali','u',u,u+45,[(2251+R*math.cos(math.pi*i/14),H1-330+R*math.sin(math.pi*i/14)) for i in range(28)],[],'Kuali'); bx(x,'Tangkai','K',2243,2259,u+10,u+24,H1-330+R,H1-58,'Oak belakang')
for q in (False,True): sinki(q); dapur(q)
# --- pilihan B bucu: folding door + rak tetap ---
A_,B_='Bucu A: bakul AK180','Bucu B: folding door'
for n in (A_,B_):
    if n not in Ls: l=Layer(); l.set_name(n); model.add_layers([l]); Ls[n]=l
s=grp('Bucu B folding door',B_); I='Dalam kabinet'
muka(s,'Daun 1 450','S',1003,553,H0,H1,BF,True,'A'); g=grp('Daun 2 141 lipat',None,s); box(g,'Panel',961,981,840,979,H0+2,H1-2,'Greige')
for h,m in ((H0,'Lantai L'),(H0+330,'Rak L')): ext(s,m,'h',h,h+18,[(204,17),(984,17),(984,483),(528,483),(528,709),(12,709),(12,533),(204,533)],[],I)
cyl(s,'Multi cooker',760,300,H0+18,H0+288,140,'Aksesori kelabu',24); cyl(s,'Periuk',330,520,H0+18,H0+248,150,'Aksesori chrome',24); cyl(s,'Periuk',740,300,H0+348,H0+508,130,'Aksesori chrome',24); cyl(s,'Bekas',340,560,H0+348,H0+548,110,'Pinggan',24)
# --- scene ---
def cam(e,t,fov=None,oh=None,up=(0,0,1)):
    c=Camera(); c.set_orientation(P(*e),P(*t),SUVector3D(*up))
    if oh: c.set_orthographic_frustum_height(mm(oh))
    else: c.enable_perspective(); c.set_perspective_frustum_fov(fov)
    return c
UK=['Ukuran dinding sinki','Ukuran dinding dapur gas','Ukuran plan','Ukuran bawah meja']; KR='Dinding kanan dan kiri'; FT='Peti sejuk (rujukan)'
CS=((1900,4900,1600),(1900,0,1600),45); CK=((4260,2230,1600),(0,2230,1600),52); C0=((3150,6300,1600),(1660,900,1500),47); PL0=(1900,2181,9000),(1900,2181,0)
S=[('V6 Keseluruhan',cam(*C0),UK+[BS,BK,KR]),('V6 Dinding sinki',cam(*CS),UK+[BS,BK,KR,FT]),('V6 Dinding dapur gas',cam(*CK),UK+[BS,BK]),('V6 Sinki buka',cam(*CS),UK+[TS,BK,KR,FT]),('V6 Dapur gas buka',cam(*CK),UK+[BS,TK]),
('V6 Semua buka',cam(*C0),UK+[TS,TK,KR]),('V6 Bucu B folding',cam((1500,2600,1500),(650,350,420),48),UK+[TS,BS,BK,A_]),('V6 Bucu A bakul',cam((1500,2600,1500),(650,350,420),48),UK+[TS,BK]),('V6 Plan base',cam(*PL0,oh=5200,up=(0,1,0)),UK+[BS,BK,TS,TK,'Siling',C2,AR,LD,AL,'Meja batu','Sinki, paip, dapur gas','Jubin'])]
S=[(n,c,h if B_ in h or A_ in h else h+[B_]) for n,c,h in S]
sc=[]
for n,_,_ in S:
    x=Scene(); x.set_name(n); sc.append(x)
model.add_scenes(sc)
for x,(n,c,hid) in zip(sc,S):
    x.set_use_camera(True); x.set_camera(c); x.set_use_hidden_layers(True)
    for l in hid: x.add_layer(Ls[l])
for x in model.get_scenes():
    if x.get_name()[:2]!='V6':
        for l in [C1,C2,AR,LD,AL,TS,BS,TK,BK,A_,B_]: x.add_layer(Ls[l])
for l in Ls: Ls[l].set_visibility(l not in S[0][2])
model.set_active_scene(sc[0]); model.set_camera(cam(*C0))
v=validate_model_solids()
result={'n':len(v),'bad':[z['path'] for z in v if not z['solid']][:20],'scenes':[x.get_name() for x in model.get_scenes()]}
