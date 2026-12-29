# Struktur sedia ada (kod build_model SketchUp, 4 blok)
set_display_units('mm',0)
T=25;TOP=860;SB=774;PL=75;UE=3365;WE=3232;DU=UE-2745;DW=WE-2623;LEG=107;LEGK=108;SET=33
SK=(DU+675,DU+1385,DW-505,DW-105)
PSU=UE-LEG-2165;PSU0=PSU-108;PSW=482;PKW=WE-LEGK-1403;PKW0=PKW-110;PKU=483
HW1=WE-1698;HW0=HW1-760;HU1=DU-87;HU0=HU1-440
KW0,KW1,KH0,KH1=1740,3190,1272,1784
WR,HB=4362,2380;TR=13;H=3230;TILE=1753
WU1=UE-1125;WU0=WU1-1160;WH0=960;WH1=2390
UL=4380;DU0,DU1,DH=3410,4230,2075;Q=150
SL=(UE-333,UE-163,1455,1543);SR=(WU0+TR-397,WU0+TR-225,1457,1543);SOK=(WR-3378,WR-3291,1800,1888)
def P(u,w,h): return SUPoint3D(mm(UL-u),mm(WR-w),mm(h))
L={}
for n in ['Dinding','Dinding kanan dan kiri','Lantai','Siling','Jubin','Tingkap dan pintu','Meja batu','Tapak dan tiang','Sinki, paip, dapur gas','Soket','Peti sejuk (rujukan)','Ukuran dinding sinki','Ukuran dinding dapur gas','Ukuran plan']:
    l=Layer(); l.set_name(n); L[n]=l
model.add_layers(list(L.values()))
M={k:get_or_create_material(k,*c) for k,c in {'Plaster':(242,240,234),'Lantai':(205,203,198),'Jubin dinding':(250,250,250),'Batu meja':(225,226,228),'Batu tapak':(188,190,193),'Bingkai hitam':(60,62,65),'Kaca':(190,215,225,110),'Stainless':(170,175,180),'Dapur gas':(35,35,38),'Soket':(160,165,170),'Daun pintu':(205,190,165),'Peti':(110,115,120),'Siling':(250,250,250)}.items()}
R={}
def grp(n,layer):
    g=Group(); model.get_entities().add_group(g); g.set_name(n); g.set_layer(L[layer]); R[n]=g; return g
def fin(g,m): apply_material(g,M[m]); g.set_material(M[m])
def box(par,n,u0,u1,w0,w1,h0,h1,m):
    g=place_box(n,mm(UL-u1),mm(WR-w1),mm(h0),mm(u1-u0),mm(w1-w0),mm(h1-h0),M[m],par.get_entities()); g.set_material(M[m]); return g
def ext(par,n,ax,c0,c1,outer,holes,m):
    """Extrude 2D polygon berlubang sepanjang paksi 'u','w' atau 'h'."""
    f={'u':lambda a,b,c:P(c,a,b),'w':lambda a,b,c:P(a,c,b),'h':lambda a,b,c:P(a,b,c)}[ax]
    def area(l): return sum(l[i][0]*l[(i+1)%len(l)][1]-l[(i+1)%len(l)][0]*l[i][1] for i in range(len(l)))
    if area(outer)<0: outer=outer[::-1]
    holes=[h[::-1] if area(h)>0 else h for h in holes]
    # arah normal muka c1 bila outer ikut urutan asal
    a,b,c=f(0,0,0),f(1,0,0),f(0,1,0); e=f(0,0,1)
    v1=(b.x-a.x,b.y-a.y,b.z-a.z);v2=(c.x-a.x,c.y-a.y,c.z-a.z);v3=(e.x-a.x,e.y-a.y,e.z-a.z)
    det=(v1[1]*v2[2]-v1[2]*v2[1])*v3[0]+(v1[2]*v2[0]-v1[0]*v2[2])*v3[1]+(v1[0]*v2[1]-v1[1]*v2[0])*v3[2]
    V=[];loops=[outer]+holes;st=[]
    for l in loops:
        st.append(len(V)); V+=[f(p[0],p[1],c1) for p in l]+[f(p[0],p[1],c0) for p in l]
    G=GeometryInput(); G.set_vertices(V)
    def lp(ix,rev):
        q=LoopInput()
        for i in (ix[::-1] if rev else ix): q.add_vertex_index(i)
        return q
    neg=det<0
    N=[len(l) for l in loops]
    top,G=G.add_face(lp(list(range(N[0])),neg)); bot,G=G.add_face(lp([N[0]+i for i in range(N[0])],not neg))
    for k in range(1,len(loops)):
        s=st[k];z=N[k]; G=G.face_add_inner_loop(top,lp([s+i for i in range(z)],neg)); G=G.face_add_inner_loop(bot,lp([s+z+i for i in range(z)],not neg))
    for k in range(len(loops)):
        s=st[k];z=N[k]
        for i in range(z):
            j=(i+1)%z; _,G=G.add_face(lp([s+z+i,s+z+j,s+j,s+i],neg))
    g=Group(); par.get_entities().add_group(g); g.get_entities().fill(G,weld_vertices=True); g.set_name(n); fin(g,m); return g
def rc(a,b,c,d): return [(a,c),(b,c),(b,d),(a,d)]
# --- struktur
s=grp('Dinding','Dinding')
ext(s,'Dinding sinki','w',-Q,0,[(-Q,0),(DU0,0),(DU0,DH),(DU1,DH),(DU1,0),(UL+Q,0),(UL+Q,H),(-Q,H)],[rc(WU0,WU1,WH0,WH1)],'Plaster')
ext(s,'Dinding dapur gas','u',-Q,0,rc(0,WR,0,H),[rc(KW0,KW1,KH0,KH1)],'Plaster')
s=grp('Dinding kanan dan kiri','Dinding kanan dan kiri')
box(s,'Dinding kanan',-Q,3300,WR,WR+Q,0,H,'Plaster'); box(s,'Kotak timbul 50x80',0,3300,WR-50,WR,HB,HB+80,'Plaster')
box(s,'Skirting kanan (anggaran)',0,3300,WR-12,WR,0,100,'Batu tapak'); box(s,'Dinding kiri (panjang anggaran)',UL,UL+Q,0,1500,0,H,'Plaster')
s=grp('Lantai','Lantai'); box(s,'Lantai',-Q,UL+Q,-Q,WR+Q,-100,0,'Lantai')
s=grp('Siling','Siling'); box(s,'Siling 3230',-Q,UL+Q,-Q,WR+Q,H,H+50,'Siling')
# --- jubin
s=grp('Jubin','Jubin')
ext(s,'Jubin dinding sinki 25','w',0,T,[(0,TOP),(UE,TOP),(UE,TILE),(WU1-TR,TILE),(WU1-TR,WH0),(WU0+TR,WH0),(WU0+TR,TILE),(0,TILE)],[],'Jubin dinding')
ext(s,'Jubin dinding dapur gas 25','u',0,T,[(T,TOP),(WE,TOP),(WE,KH0),(KW0,KH0),(KW0,TILE),(T,TILE)],[],'Jubin dinding')
box(s,'Jubin lekuk tingkap kiri 13',WU1-TR,WU1,-130,0,WH0,TILE,'Jubin dinding'); box(s,'Jubin lekuk tingkap kanan 13',WU0,WU0+TR,-130,0,WH0,TILE,'Jubin dinding')
# --- tingkap, pintu
s=grp('Tingkap sinki','Tingkap dan pintu'); m=(WU0+WU1)/2; hs=[]
for x0,x1 in ((WU0+35,m-28),(m+28,WU1-35)):
    hs.append(rc(x0,x1,WH1-300,WH1-35)); x0+=40;x1-=40;c=(x0+x1)/2
    for p,q in ((x0,c-15),(c+15,x1)):
        for r,t in ((75,355),(387,680),(712,1030)): hs.append(rc(p,q,WH0+r,WH0+t))
ext(s,'Bingkai tingkap sinki','w',-145,-130,rc(WU0,WU1,WH0,WH1),hs,'Bingkai hitam'); box(s,'Kaca',WU0,WU1,-150,-145,WH0,WH1,'Kaca')
s=grp('Tingkap dapur gas','Tingkap dan pintu'); m=(KW0+KW1)/2
ext(s,'Bingkai tingkap dapur gas','u',-140,-120,rc(KW0,KW1,KH0,KH1),[rc(KW0+40,m-22,KH0+45,KH1-40),rc(m+22,KW1-40,KH0+45,KH1-40)],'Bingkai hitam'); box(s,'Kaca',-145,-140,KW0,KW1,KH0,KH1,'Kaca')
s=grp('Pintu (anggaran)','Tingkap dan pintu')
ext(s,'Bingkai pintu','w',-Q,0,[(DU0,0),(DU0+55,0),(DU0+55,DH-55),(DU1-55,DH-55),(DU1-55,0),(DU1,0),(DU1,DH),(DU0,DH)],[],'Bingkai hitam')
box(s,'Daun pintu, terbuka ke dalam',DU1-50,DU1-10,0,730,8,DH-60,'Daun pintu')
# --- meja, tapak
s=grp('Meja batu','Meja batu')
ext(s,'Meja batu 86','h',SB,TOP,[(0,0),(UE,0),(UE,DW),(DU,DW),(DU,WE),(0,WE)],[rc(*SK)],'Batu meja')
s=grp('Tapak dan tiang','Tapak dan tiang')
ext(s,'Tapak 75','h',0,PL,[(0,0),(UE-LEG,0),(UE-LEG,DW-SET),(DU-SET,DW-SET),(DU-SET,WE-LEGK),(0,WE-LEGK)],[],'Batu tapak')
box(s,'Kaki hujung meja sinki 107',UE-LEG,UE,0,DW,0,SB,'Batu meja'); box(s,'Kaki hujung meja dapur gas 108',0,DU,WE-LEGK,WE,0,SB,'Batu meja')
box(s,'Tiang tengah sinki 108',PSU0,PSU,0,PSW,PL,SB,'Batu tapak'); box(s,'Tiang tengah dapur gas 110',0,PKU,PKW0,PKW,PL,SB,'Batu tapak')
# --- sinki, paip, dapur gas
F='Sinki, paip, dapur gas'
s=grp('Sinki 710x400',F); a,b,c,d=SK; k=8
box(s,'Dasar (dalam anggaran)',a-k,b+k,c-k,d+k,605,605+k,'Stainless')
ext(s,'Dinding mangkuk','h',605+k,SB,rc(a-k,b+k,c-k,d+k),[rc(a,b,c,d)],'Stainless')
s=grp('Paip sinki (anggaran)',F); x=(a+b)/2; w=68
pts=[(x,w,TOP)]+[(x,w+105-105*math.cos(t*math.pi/10),1160+105*math.sin(t*math.pi/10)) for t in range(11)]+[(x,w+210,1080)]
g=Group(); s.get_entities().add_group(g); G,cap=build_swept_path([(mm(UL-p[0]),mm(WR-p[1]),mm(p[2])) for p in pts],mm(14),10); g.get_entities().fill(G,weld_vertices=True); g.set_name('Paip'); soften_preserve_caps(g,cap); fin(g,'Stainless')
s=grp('Paip buang (anggaran)',F); g=Group(); s.get_entities().add_group(g); G,cap=build_swept_path([(mm(UL-x),mm(WR-378),mm(z)) for z in (PL,605)],mm(25),12); g.get_entities().fill(G,weld_vertices=True); g.set_name('Paip buang'); soften_preserve_caps(g,cap); fin(g,'Stainless')
s=grp('Dapur gas 760x440',F); box(s,'Permukaan',HU0,HU1,HW0,HW1,TOP,TOP+8,'Dapur gas')
for i,w in enumerate((HW0+185,HW1-185)):
    g=Group(); s.get_entities().add_group(g); g.get_entities().fill(build_lofted_solid([(mm(TOP+8),mm(92)),(mm(TOP+30),mm(92))],n=24),weld_vertices=True); g.set_name(f'Penunu {i+1}'); g.set_transform(translation(mm(UL-HU0-165),mm(WR-w),0)); fin(g,'Stainless')
# --- soket
s=grp('Soket','Soket')
box(s,'Soket kiri 170x88',SL[0],SL[1],T,T+8,SL[2],SL[3],'Soket'); box(s,'Soket kanan 172x86',SR[0],SR[1],T,T+8,SR[2],SR[3],'Soket')
box(s,'Suis kecil bucu (anggaran)',52,116,T,T+8,1440,1505,'Soket'); box(s,'Soket atas dapur gas 87x88',0,8,SOK[0],SOK[1],SOK[2],SOK[3],'Soket')
box(s,'Plug peti 1090 lantai 160 dinding (saiz anggaran)',0,8,WR-247,WR-160,1090,1178,'Soket')
s=grp('Peti sejuk 920x640x1800','Peti sejuk (rujukan)'); f=WE+90
box(s,'Badan',70,650,f,f+920,0,1800,'Peti'); box(s,'Pintu kiri',655,710,f,f+418,40,1800,'Peti'); box(s,'Pintu kanan',655,710,f+422,f+920,40,1800,'Peti')
v=validate_model_solids()
result={'bad':[z for z in v if not z['solid'] or z['unfixable']],'n':len(v),'cam':[z for z in dir(Camera) if z[0]!='_'],'ov':find_overlapping_groups(),'vol':[(z['path'],round((z['volume'] or 0)*16387.064/1e9,4)) for z in v]}
#---BLOK---
T=25;TOP=860;SB=774;PL=75;UE=3365;WE=3232;DU=UE-2745;DW=WE-2623;LEG=107;LEGK=108;SET=33
SK=(DU+675,DU+1385,DW-505,DW-105)
PSU=UE-LEG-2165;PSU0=PSU-108;PSW=482;PKW=WE-LEGK-1403;PKW0=PKW-110;PKU=483
HW1=WE-1698;HW0=HW1-760;HU1=DU-87;HU0=HU1-440
KW0,KW1,KH0,KH1=1740,3190,1272,1784
WR,HB=4362,2380;TR=13;H=3230;TILE=1753
WU1=UE-1125;WU0=WU1-1160;WH0=960;WH1=2390;UL=4380
AL0,AL1=SK[0]-210,SK[1]+240
SL=(UE-333,UE-163,1455,1543);SR=(WU0+TR-397,WU0+TR-225,1457,1543);SOK=(WR-3378,WR-3291,1800,1888)
Ls={l.get_name():l for l in model.get_layers()}
if 'Ukuran bawah meja' not in Ls:
    l=Layer(); l.set_name('Ukuran bawah meja'); model.add_layers([l]); Ls['Ukuran bawah meja']=l
red=get_or_create_material('Ukuran site',212,0,42); blue=get_or_create_material('Ukuran dikira',11,92,173)
cnt=[0]
def seg(par,n,a,b,mat,t=2.5):
    lo=[min(a[i],b[i])-t for i in range(3)];hi=[max(a[i],b[i])+t for i in range(3)]
    g=place_box(n,mm(UL-hi[0]),mm(WR-hi[1]),mm(lo[2]),mm(hi[0]-lo[0]),mm(hi[1]-lo[1]),mm(hi[2]-lo[2]),mat,par.get_entities()); g.set_material(mat); g.set_casts_shadows(False)
def D(par,a,b,txt,tk,t=.5,calc=False):
    m=blue if calc else red; g=Group(); par.get_entities().add_group(g); g.set_name(f'Ukuran {txt}'); g.set_layer(par.get_layer())
    seg(g,'Garis',a,b,m)
    for p in (a,b):
        q=list(p);r=list(p);q[tk]-=35;r[tk]+=35; seg(g,'Hujung',tuple(q),tuple(r),m)
    c=[a[i]+(b[i]-a[i])*t for i in range(3)]
    x=add_text(txt,(mm(UL-c[0]),mm(WR-c[1]),mm(c[2])),leader=(0,0,0),parent_entities=g.get_entities())
    try: x.set_color(SUColor(11,92,173,255) if calc else SUColor(212,0,42,255))
    except Exception as e: session_state['e']=str(e)
    cnt[0]+=1
def mk(n):
    g=Group(); model.get_entities().add_group(g); g.set_name(n); g.set_layer(Ls[n]); return g
# dinding sinki
s=mk('Ukuran dinding sinki'); y=40; f=DW+10
def U(u1,u0,h,txt,w=y,**k): D(s,(u1,w,h),(u0,w,h),txt,2,**k)
def V(u,h0,h1,txt,w=y,**k): D(s,(u,w,h0),(u,w,h1),txt,0,**k)
U(UE,T,1130,'3340',t=.12); U(UE,WU1,2010,'1125'); U(WU1,WU0,2010,'1160'); U(UE,WU1-TR,1330,'1137',t=.6); U(WU1-TR,WU0+TR,1330,'1135',t=.3); U(WU0+TR,T,1330,'(1068)',calc=True,t=.75)
V(3300,TOP,H,'2370',t=.72); V(2500,TOP,TILE,'893',t=.75); V(1250,WH0,WH1,'1430',t=.75); V(1500,TOP,WH0,'100'); V((WU0+WU1)/2,WH1,H,'(840)',calc=True)
U(UE,SL[1],1600,'163'); U(SL[1],SL[0],1600,'170 x 88'); V(SL[0]+30,TOP,SL[2],'595',t=.3)
U(WU0+TR,SR[1],1600,'225'); U(SR[1],SR[0],1600,'172 x 86'); V(SR[0]+30,TOP,SR[2],'597',t=.3)
U(UE,DU,817,'2745',w=f,t=.4); U(UE,SK[1],895,'1360',w=f-40,t=.35); U(SK[1],SK[0],895,'710',w=f-40); U(SK[0],DU,895,'675',w=f-40)
V(UE+60,0,TOP,'860',w=f); V(2560,PL,SB,'700',w=f-30); V(1900,0,PL,'75',w=f-20); V(2300,SB,TOP,'86',w=f+5)
# dinding dapur gas
s=mk('Ukuran dinding dapur gas'); x=40; f=DU+10
def W(a,b,h,txt,u=x,**k): D(s,(u,a,h),(u,b,h),txt,2,**k)
def V2(w,h0,h1,txt,u=x,**k): D(s,(u,w,h0),(u,w,h1),txt,1,**k)
W(0,WR,2650,'4362'); W(SOK[1],WR,2120,'3291'); W(0,KW0,2000,'1740',t=.3); W(T,KW0,1640,'1710',t=.35); W(KW0,KW1,1420,'1450',t=.35); W(KW1,WR,1900,'(1172)',calc=True); W(T,WE,1080,'3207',t=.75); W(WE,WR,600,'1135')
V2(2900,KH0,KH1,'512'); V2(1860,TOP,KH0,'412'); V2(SOK[0]+43,TOP,SOK[2],'940',t=.45); W(SOK[0],SOK[1],SOK[3]+45,'87 x 88'); V2(2500,TOP,H,'2370',t=.85)
W(WR-160,WR,1220,'160'); V2(WR-203,0,1090,'1090',t=.75); V2(WR-80,0,HB,'2380',u=900,t=.8); V2(WR-55,HB,HB+80,'50 x 80',u=900)
W(DW,WE,817,'2623',u=f,t=.4); W(HW1,WE,895,'1698',u=f-40); W(HW0,HW1,895,'760',u=f-40); W(DW,HW0,895,'(165)',u=f-40,calc=True)
V2(900,PL,SB,'705 / 707',u=f-20); V2(2600,0,PL,'75',u=f-20); V2(2350,SB,TOP,'84 - 86',u=f+5)
# plan atas meja
s=mk('Ukuran plan'); h=TOP+45; hh=H+20
def PU(u1,u0,w,txt,z=h,**k): D(s,(u1,w,z),(u0,w,z),txt,1,**k)
def PW(u,w0,w1,txt,z=h,**k): D(s,(u,w0,z),(u,w1,z),txt,0,**k)
PU(UE,T,-330,'3340',z=hh); PU(UE,WU1,-220,'1125',z=hh); PU(WU1,WU0,-220,'1160',z=hh)
PW(-420,0,WR,'4362',z=hh); PW(-310,T,WE,'3207',z=hh,t=.35); PW(-310,WE,WR,'1135',z=hh); PW(-210,0,KW0,'1740',z=hh); PW(-210,KW0,KW1,'1450',z=hh); PW(-210,KW1,WR,'(1172)',z=hh,calc=True)
PU(UE,DU,860,'2745'); PU(UE,SK[1],740,'1360'); PU(SK[1],SK[0],740,'710'); PU(SK[0],DU,740,'675'); PU(AL1,SK[1],200,'240'); PU(SK[0],AL0,200,'210')
PW(1500,SK[2],SK[3],'400'); PW(1500,SK[3],DW,'105'); PW(3200,T,DW,'590'); PW(2900,T,DW,'585'); PW(2600,T,DW,'583')
PW(860,DW,WE,'2623'); PW(740,HW1,WE,'1698'); PW(740,HW0,HW1,'760'); PW(740,DW,HW0,'(165)',calc=True); PU(HU1,HU0,HW1+70,'440'); PU(DU,HU1,HW1+140,'87'); PU(DU,T,2300,'591')
# bawah meja
s=mk('Ukuran bawah meja'); h=SB+15; f=DW+90
PU(UE,UE-LEG,300,'107'); PU(UE-LEG,PSU,430,'2165'); PU(PSU,PSU0,540,'108'); PU(PSU0,DU,300,'(365)',calc=True); PU(UE-LEG,DU-SET,f,'2668')
PW(2700,0,DW-SET,'575',t=.3); PW(2350,0,DW-SET,'573',t=.3); PW(PSU+60,0,PSW,'482',t=.35); PW(3000,DW-SET,DW,'33')
f=DU+90; PW(300,WE-LEGK,WE,'108'); PW(400,PKW,WE-LEGK,'1403'); PW(540,PKW0,PKW,'110'); PW(f,DW,PKW0,'(1002)',calc=True)
PU(DU-SET,PKU,PKW0-60,'101'); PU(DU-SET,0,1000,'586'); PU(DU-SET,0,1350,'593'); PU(PKU,0,PKW+80,'483')
# peti sejuk
s=[g for g in model.get_entities().get_groups() if g.get_name().startswith('Peti')][0]
result={'n':cnt[0],'err':session_state.get('e'),'layers':list(Ls.keys())}
#---BLOK---
Ls={l.get_name():l for l in model.get_layers()}
for g in model.get_entities().get_groups():
    if g.get_name()=='Ukuran bawah meja': g.set_transform(translation(0,0,mm(-116)))
apply_preset(model,style_preset('INTERIOR_ROOM'))
si=model.get_shadow_info(); si[ShadowInfoKey['DISPLAY_SHADOWS']]=TypedValue(bool_value=False)
UL=4380;WR=4362
def cam(e,t,fov=None,oh=None,up=(0,0,1)):
    c=Camera(); c.set_orientation(SUPoint3D(mm(UL-e[0]),mm(WR-e[1]),mm(e[2])),SUPoint3D(mm(UL-t[0]),mm(WR-t[1]),mm(t[2])),SUVector3D(*up))
    if oh: c.set_orthographic_frustum_height(mm(oh))
    else: c.enable_perspective(); c.set_perspective_frustum_fov(fov)
    return c
US,UK,UP,UB='Ukuran dinding sinki','Ukuran dinding dapur gas','Ukuran plan','Ukuran bawah meja'
W2,C,FR='Dinding kanan dan kiri','Siling','Peti sejuk (rujukan)'
over=lambda:cam((7600,8600,5200),(2050,1750,1100),35)
S=[('1 Keseluruhan',over(),[US,UK,UP,UB,W2,C,FR]),
('2 Dinding sinki',cam((1900,4900,1600),(1900,0,1600),50),[US,UK,UP,UB,W2,C,FR]),
('3 Dinding sinki + ukuran',cam((1900,4900,1600),(1900,0,1600),50),[UK,UP,UB,W2,C,FR]),
('4 Dinding dapur gas',cam((4100,2181,1600),(0,2181,1600),52),[US,UK,UP,UB,C,FR]),
('5 Dinding dapur gas + ukuran',cam((4100,2181,1600),(0,2181,1600),52),[US,UP,UB,C,FR]),
('6 Plan + ukuran',cam((2000,2080,9000),(2000,2080,0),oh=5500,up=(0,1,0)),[US,UK,UB,C,FR]),
('7 Plan bawah meja + ukuran',cam((2000,1750,9000),(2000,1750,0),oh=4000,up=(0,1,0)),[US,UK,UP,C,FR,'Meja batu','Sinki, paip, dapur gas','Jubin','Soket']),
('8 Dengan peti sejuk',over(),[US,UK,UP,UB,W2,C])]
sc=[]
for n,_,_ in S:
    x=Scene(); x.set_name(n); sc.append(x)
model.add_scenes(sc)
for x,(n,c,hid) in zip(sc,S):
    x.set_use_camera(True); x.set_camera(c); x.set_use_hidden_layers(True)
    for l in hid: x.add_layer(Ls[l])
for l in S[0][2]: Ls[l].set_visibility(False)
model.set_active_scene(sc[0]); model.set_camera(over())
result=[{'s':x.get_name(),'p':x.get_camera().is_perspective(),'n':x.get_num_layers()} for x in model.get_scenes()]
#---BLOK---
UL=4380;WR=4362;TOP=860;SB=774;T=25;UE=3365;WU1=2240;WU0=1080;DU=620;DW=609;WE=3232;KW1=3190
red=get_or_create_material('Ukuran site',212,0,42); blue=get_or_create_material('Ukuran dikira',11,92,173)
G={g.get_name():g for g in model.get_entities().get_groups()}
def seg(par,n,a,b,mat,t=2.5):
    lo=[min(a[i],b[i])-t for i in range(3)];hi=[max(a[i],b[i])+t for i in range(3)]
    g=place_box(n,mm(UL-hi[0]),mm(WR-hi[1]),mm(lo[2]),mm(hi[0]-lo[0]),mm(hi[1]-lo[1]),mm(hi[2]-lo[2]),mat,par.get_entities()); g.set_material(mat); g.set_casts_shadows(False)
def D(par,a,b,txt,tk,t=.5,calc=False):
    p0=G[par]
    for g in p0.get_entities().get_groups():
        if g.get_name()==f'Ukuran {txt}': p0.get_entities().erase_entities([g]); break
    m=blue if calc else red; g=Group(); p0.get_entities().add_group(g); g.set_name(f'Ukuran {txt}'); g.set_layer(p0.get_layer())
    seg(g,'Garis',a,b,m)
    for p in (a,b):
        q=list(p);r=list(p);q[tk]-=35;r[tk]+=35; seg(g,'Hujung',tuple(q),tuple(r),m)
    c=[a[i]+(b[i]-a[i])*t for i in range(3)]
    x=add_text(txt,(mm(UL-c[0]),mm(WR-c[1]),mm(c[2])),leader=(0,0,0),parent_entities=g.get_entities()); x.set_color(SUColor(11,92,173,255) if calc else SUColor(212,0,42,255))
s='Ukuran dinding sinki'; y=40; f=DW+10
D(s,(UE,y,2480),(WU1,y,2480),'1125',2); D(s,(WU1,y,2480),(WU0,y,2480),'1160',2,t=.2)
D(s,(WU0-70,y,960),(WU0-70,y,2390),'1430',0,t=.72); D(s,(WU1-13,y,1330),(WU0+13,y,1330),'1135',2,t=.12)
D(s,(3250,f+5,SB),(3250,f+5,TOP),'86',0); D(s,(UE,f,817),(DU,f,817),'2745',2,t=.55)
D('Ukuran dinding dapur gas',(DU+15,3000,SB),(DU+15,3000,TOP),'84 - 86',1); 
D('Ukuran plan',(-310,WE,3250),(-310,WR,3250),'1135',0,t=.2); D('Ukuran plan',(-210,KW1,3250),(-210,WR,3250),'(1172)',0,t=.75,calc=True)
def cam():
    e,t=(8700,9700,5900),(2250,1950,1150)
    c=Camera(); c.set_orientation(SUPoint3D(mm(UL-e[0]),mm(WR-e[1]),mm(e[2])),SUPoint3D(mm(UL-t[0]),mm(WR-t[1]),mm(t[2])),SUVector3D(0,0,1)); c.enable_perspective(); c.set_perspective_frustum_fov(35); return c
for x in model.get_scenes():
    if x.get_name()[0] in '18': x.set_camera(cam())
model.set_camera(cam())
result={'bad':[z['path'] for z in validate_model_solids() if not z['solid']],'n':[len(G[k].get_entities().get_groups()) for k in G if k.startswith('Ukuran')]}
