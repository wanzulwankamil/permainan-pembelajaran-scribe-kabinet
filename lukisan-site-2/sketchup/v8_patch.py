UL=4380;WR=4362;T=25;TOP=860;LO=1580;CE=2380;WF=345
E=model.get_entities(); Ls={l.get_name():l for l in model.get_layers()}
K1,K2,N1,N2='Curve 1: penuh sampai atas','Curve 2: bawah + wall berpintu','Rice cooker: kiri sinki','Rice cooker: sebelah oven'
for n in (K1,K2,N1,N2):
    l=Layer(); l.set_name(n); model.add_layers([l]); Ls[n]=l
M={k:get_or_create_material(k,*c) for k,c in {'Greige':(207,195,181),'Dalam kabinet':(243,238,229),'Oak jalur':(214,166,104),'Oak belakang':(176,128,74),'Emas':(201,158,72),'LED':(255,226,160),'Aksesori kelabu':(92,94,98),'Aksesori chrome':(190,196,202),'Pinggan':(250,250,248),'Hitam':(32,32,35),'Botol':(120,72,40),'Putih alat':(240,240,240)}.items()}
def P(u,w,h): return SUPoint3D(mm(UL-u),mm(WR-w),mm(h))
def grp(n,layer,par=None):
    g=Group(); (par or model).get_entities().add_group(g); g.set_name(n)
    if layer: g.set_layer(Ls[layer])
    return g
def box(par,n,u0,u1,w0,w1,h0,h1,m):
    g=place_box(n,mm(UL-u1),mm(WR-w1),mm(h0),mm(u1-u0),mm(w1-w0),mm(h1-h0),M[m],par.get_entities()); g.set_material(M[m])
def ext(par,n,ax,c0,c1,outer,m,hole=None):
    f={'u':lambda a,b,c:P(c,a,b),'w':lambda a,b,c:P(a,c,b)}[ax]; neg=ax=='w'
    def area(l): return sum(l[i][0]*l[(i+1)%len(l)][1]-l[(i+1)%len(l)][0]*l[i][1] for i in range(len(l)))
    if area(outer)<0: outer=outer[::-1]
    loops=[outer]
    if hole: loops.append(hole[::-1] if area(hole)>0 else hole)
    V=[];st=[]
    for l in loops: st.append(len(V)); V+=[f(p[0],p[1],c1) for p in l]+[f(p[0],p[1],c0) for p in l]
    G=GeometryInput(); G.set_vertices(V)
    def lp(ix,rev):
        q=LoopInput()
        for i in (ix[::-1] if rev else ix): q.add_vertex_index(i)
        return q
    N=len(outer); top,G=G.add_face(lp(list(range(N)),neg)); bot,G=G.add_face(lp([N+i for i in range(N)],not neg))
    if hole: s=st[1];z=len(hole); G=G.face_add_inner_loop(top,lp([s+i for i in range(z)],neg)); G=G.face_add_inner_loop(bot,lp([s+z+i for i in range(z)],not neg))
    for s,l in zip(st,loops):
        z=len(l)
        for i in range(z): j=(i+1)%z; _,G=G.add_face(lp([s+z+i,s+z+j,s+j,s+i],neg))
    g=Group(); par.get_entities().add_group(g); g.get_entities().fill(G,weld_vertices=True); g.set_name(n); apply_material(g,M[m]); g.set_material(M[m])
def cyl(par,n,u,w,z0,z1,R,m):
    c=Group(); par.get_entities().add_group(c); c.get_entities().fill(build_lofted_solid([(mm(z0),mm(R)),(mm(z1),mm(R))],n=20),weld_vertices=True); c.set_name(n); c.set_transform(translation(mm(UL-u),mm(WR-w),0)); apply_material(c,M[m]); c.set_material(M[m])
def wall(par,n,a,b,layer=None):
    g=grp(n,layer,par); I='Dalam kabinet'
    box(g,'Tepi 1',a,a+18,T,WF,LO,CE,I); box(g,'Tepi 2',b-18,b,T,WF,LO,CE,I); box(g,'Bawah',a+18,b-18,T,WF,LO,LO+18,I); box(g,'Atas',a+18,b-18,T,WF,CE-18,CE,I); box(g,'Belakang',a+18,b-18,T,31,LO+18,CE-18,I); box(g,'Rak',a+18,b-18,31,WF-20,1980,1998,I)
def pintu(par,n,ah,az,buka,layer=None):
    g=grp(n,layer,par); s=1 if az>ah else -1; W=abs(az-ah)-3; ah+=1.5*s; z0,z1=LO+1.5,CE-1.5; f=WF
    def B(nm,s0,s1,a,b,t0,t1,m):
        if buka: x=sorted((ah+s*(20-t0),ah+s*(20-t1))); box(g,nm,x[0],x[1],f+4+s0,f+4+s1,a,b,m)
        else: x=sorted((ah+s*s0,ah+s*s1)); box(g,nm,x[0],x[1],f+t0,f+t1,a,b,m)
    R=lambda a,b,c,d:[(a,c),(b,c),(b,d),(a,d)]
    B('Panel',0,W,z0,z1,0,13,'Greige')
    if buka: c=sorted((ah+s*7,ah)); ext(g,'Bingkai shaker','u',c[0],c[1],R(f+4,f+4+W,z0,z1),'Greige',R(f+62,f+W-54,z0+58,z1-58))
    else: ext(g,'Bingkai shaker','w',f+13,f+20,R(ah,ah+s*W,z0,z1),'Greige',R(ah+s*58,ah+s*(W-58),z0+58,z1-58))
    x=W-29; B('Pemegang',x-5,x+5,z0+60,z0+230,28,38,'Emas')
    for q in (z0+70,z0+210): B('Kaki pemegang',x-5,x+5,q,q+10,20,28,'Emas')
def buang(e,names):
    k=[g for g in e.get_groups() if g.get_name() in names]; e.erase_entities(k); return len(k)
nb=buang(E,('Sudut air dan nasi 700','Dispenser 310x470x490','Rice cooker 260x380x240','Soket alat'))
for g in E.get_groups():
    n=g.get_name()
    if n=='LED atas': nb+=buang(g.get_entities(),('LED W1','LED W2')); box(g,'LED W2',2460,2800,60,72,LO-8,LO,'LED')
    if n=='Wall dinding sinki': nb+=buang(g.get_entities(),('W1 700 atas alat','W2 400')); wall(g,'W2 554',2265,2819); wall(g,'W1 546',2819,3365,K2)
    if n in ('Pintu dinding sinki tutup','Pintu dinding sinki buka'):
        nb+=buang(g.get_entities(),('W1 pintu','W2 pintu')); b=n.endswith('buka')
        for a in (2819,2265): pintu(g,'W2 pintu',a,2542,b)
        for a in (3365,2819): pintu(g,'W1 pintu',a,3092,b,K2)
O='Oak jalur'; GR='Greige'; m=3092; r=255
def lk(sp): return [(m+r*math.cos(math.pi*i/28),sp+r*math.sin(math.pi*i/28)) for i in range(29)]
def petak(s,d,hi):
    box(s,'Tepi kiri',3347,3365,T,d,TOP,hi,GR); box(s,'Tepi kanan',2819,2837,T,d,TOP,hi,GR)
    z=hi-18 if hi==CE else hi
    box(s,'Belakang',2837,3347,T,31,TOP,z,'Oak belakang')
    for i in range(15): box(s,'Jalur kayu',2846+i*33,2867+i*33,31,41,TOP,z,O)
    ext(s,'Muka curve','w',d,d+20,[(3365,TOP),(3365,hi),(2819,hi),(2819,TOP),(2837,TOP)]+lk(hi-25-r)[::-1]+[(3347,TOP)],GR)
s=grp('Curve 1 penuh',K1); petak(s,425,CE); box(s,'Atas',2837,3347,T,425,CE-18,CE,GR)
for h in (1580,1930): box(s,'Rak oak',2837,3347,41,330,h,h+25,O); box(s,'LED rak',2857,3327,300,312,h-6,h,'LED')
for u in (2960,3090,3220): cyl(s,'Cawan',u,190,1605,1690,42,'Pinggan')
cyl(s,'Teko',3000,190,1955,2095,70,'Pinggan'); cyl(s,'Balang',3180,190,1955,2135,55,'Botol')
s=grp('Curve 2 bawah',K2); petak(s,WF,LO); box(s,'LED W1',2860,3330,60,72,LO-8,LO,'LED')
AL='Alat elektrik'
s=grp('Dispenser 310x470x490',AL); a=2937; box(s,'Badan',a,a+310,131,340,TOP,TOP+490,'Putih alat'); box(s,'Kepala',a,a+310,340,601,TOP+270,TOP+490,'Hitam'); box(s,'Tapak',a,a+310,340,601,TOP,TOP+40,'Putih alat')
s=grp('Rice cooker kiri sinki',N1); box(s,'Badan',2465,2725,210,590,TOP,TOP+200,'Putih alat'); box(s,'Penutup',2475,2715,220,580,TOP+200,TOP+240,'Aksesori kelabu')
s=grp('Rice cooker sebelah oven',N2); box(s,'Badan',100,480,2120,2380,TOP,TOP+200,'Putih alat'); box(s,'Penutup',110,470,2130,2370,TOP+200,TOP+240,'Aksesori kelabu')
s=grp('Plug bawah W2 (siap)',AL); ext(s,'Kotak plug','u',2275,2435,[(T,LO),(T,LO-75),(50,LO-75),(105,LO)],'Aksesori chrome')
for a in (2283,2360): ext(s,'Soket 13A','u',a,a+67,[(58,LO-64),(97,LO-11),(101,LO-14),(62,LO-67)],'Putih alat')
box(s,'Kepingan aluminium',2445,2810,120,340,LO-2,LO,'Aksesori chrome')
s=grp('Soket dinding',AL); box(s,'Soket sedia ada, ke muka panel',3032,3202,41,50,1455,1543,'Aksesori chrome'); box(s,'Soket berkembar oven dan rice cooker',T,T+9,2500,2646,1100,1186,'Aksesori chrome')
# --- scene ---
def cam(e,t,fov):
    c=Camera(); c.set_orientation(P(*e),P(*t),SUVector3D(0,0,1)); c.enable_perspective(); c.set_perspective_frustum_fov(fov); return c
NM={'Keseluruhan':'Curve 1 keseluruhan','Dinding sinki':'Curve 1 dinding sinki','Sinki buka':'Curve 1 sinki buka'}
for x in model.get_scenes():
    n=x.get_name(); v7=n[:3]=='V7 '
    if v7: x.set_name('V8 '+NM.get(n[3:],n[3:]))
    for l in ((K2,N1) if v7 and n!='V7 Plan base' else (K1,K2,N1,N2)): x.add_layer(Ls[l])
UK=['Ukuran dinding sinki','Ukuran dinding dapur gas','Ukuran plan','Ukuran bawah meja']; KR='Dinding kanan dan kiri'; FT='Peti sejuk (rujukan)'; B_='Bucu B: folding door'
TS,BS,BK='Pintu sinki tutup','Pintu sinki buka','Pintu dapur gas buka'
C0=((3150,6300,1600),(1660,900,1500),47); CS=((1900,4900,1600),(1900,0,1600),45); CN=((2550,3300,1650),(2600,0,1500),46); CP=((2250,1500,1330),(2480,0,1430),40)
tk=UK+[BS,BK,KR,FT,B_]
Q=[('V8 Curve 2 keseluruhan',C0,UK+[BS,BK,KR,B_,K1,N1]),('V8 Curve 2 dinding sinki',CS,tk+[K1,N1]),('V8 Curve 2 sinki buka',CS,UK+[TS,BK,KR,FT,B_,K1,N1]),('V8 Curve 1 nasi kiri sinki',CN,tk+[K2,N2]),('V8 Curve 2 nasi kiri sinki',CN,tk+[K1,N2]),('V8 Plug bawah wall',CP,tk+[K1,N1,N2])]
sc=[]
for q in Q: x=Scene(); x.set_name(q[0]); sc.append(x)
model.add_scenes(sc)
for x,q in zip(sc,Q):
    x.set_use_camera(True); x.set_camera(cam(*q[1])); x.set_use_hidden_layers(True)
    for l in q[2]: x.add_layer(Ls[l])
for l in (K2,N1): Ls[l].set_visibility(False)
v=validate_model_solids()
result={'buang':nb,'n':len(v),'bad':[z['path'] for z in v if not z['solid']][:20],'sc':[(x.get_name(),x.get_num_layers()) for x in model.get_scenes()][8:],'grp':[g.get_name() for g in E.get_groups()][18:]}
