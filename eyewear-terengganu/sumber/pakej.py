"""Kotak hadiah + diorama. guna: pakej.py <model[,model]> <buka|tutup|dekat> out RX RY SPP"""
import sys,os,json,math,random
src=open('work/rend.py').read(); i=src.index("ps={k:build(k)"); j=src.index("def area("); jj=src.index("cd=bpy.data.cameras"); q=src.index("S.render.engine=")
exec(src[:i])
import bmesh
CL={'songket':('#4a1020','#3a0b18'),'batu':('#25272a','#1b1d20')}; SAND='#d8bf97'
X0,Y0,Y1=95,-20,165; HB,HL,WT=40,55,3; TR=34
def tex(n,rough=.6):
    m=mat('t_'+n,'#808080',rough); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    a=nt.nodes.new('ShaderNodeTexImage'); a.image=bpy.data.images.load(os.path.abspath(f'pk/{n}.png'))
    k=nt.nodes.new('ShaderNodeTexImage'); k.image=bpy.data.images.load(os.path.abspath(f'pk/{n}_m.png')); k.image.colorspace_settings.name='Non-Color'
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=lin('#e0a63a'); L=nt.links.new
    L(k.outputs[0],mx.inputs[0]); L(a.outputs[0],mx.inputs[6]); L(mx.outputs[2],b.inputs['Base Color'])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=rough; mr.inputs[4].default_value=.3; L(k.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness'])
    ml=nt.nodes.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=.75; L(k.outputs[0],ml.inputs[0]); L(ml.outputs[0],b.inputs['Metallic']); return m
def plane(pts,uv,m,par=None):
    me=bpy.data.meshes.new('p'); me.from_pydata(pts,[],[(0,1,2,3)]); l=me.uv_layers.new()
    for n,u in enumerate(uv): l.data[n].uv=u
    me.materials.append(m); o=bpy.data.objects.new('p',me); S.collection.objects.link(o); o.parent=par; return o
UV=[(0,0),(1,0),(1,1),(0,1)]
def slab(x0,x1,y0,y1,z0,z1,m,par=None,bv=.6):
    me=bpy.data.meshes.new('b'); me.from_pydata([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(m)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('b',me); S.collection.objects.link(o); o.parent=par; md=o.modifiers.new('v','BEVEL'); md.width=bv; md.segments=3; return o
def fabric(n,c,r=.75,sc=3,st=.25):
    m=mat(n,c,r); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=6; g=nt.nodes.new('ShaderNodeTexCoord'); b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=.3
    nt.links.new(g.outputs['Object'],t.inputs['Vector']); nt.links.new(t.outputs[0],b.inputs['Height']); nt.links.new(b.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal']); return m
# ---- bentuk diorama: x -92..92, y 0..179 ----
def wave(y,a,lam,ph): 
    p=[(-92,0)]+[(x,y+a*abs(math.sin(math.pi*(x+ph)/lam))**.8*(1 if True else 0)) for x in [(-92+184*n/260) for n in range(261)]]+[(92,0)]; return [[p]]
def hill(y0,L):
    f=lambda x:max([y0]+[y0+h*math.exp(-((x-c)/w)**2) for c,w,h in L]); return [[[(-92,0)]+[(-92+184*n/200,f(-92+184*n/200)) for n in range(201)]+[(92,0)]]]
def box2(x0,x1,y0,y1): return [[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]]
def bridge():
    P=[]
    for s in(-1,1):
        for dx in(-7,7):
            c=s*30+dx; P.append([[(c-3.2,46),(c+3.2,46),(c+2.3,104),(c-2.3,104)]])
        c=s*30; arc=[(c+11*math.cos(t),104+9*math.sin(t)) for t in [math.pi*n/24 for n in range(25)]]; inn=[(c+6*math.cos(t),104+4.5*math.sin(t)) for t in [math.pi*n/24 for n in range(25)]]
        P.append([arc+inn[::-1]]); P.append(box2(c-10,c+10,84,87.5))
    P.append(box2(-24,24,97,101.5)); P+= [box2(-112,-9,61,64.2),box2(9,72,61,64.2)]
    for s in(-1,1): P.append([[(s*9,61),(s*9,64.2),(s*1.2,70.5),(s*1.2,67.3)]][:1])
    for x in(-100,-82,-64,-46,46,62): P.append(box2(x-1.3,x+1.3,40,62))
    return P
def boat(cx,y,s):
    T=lambda p:[(cx+s*a,y+s*b) for a,b in p]
    N=30; top=[(-26+52*n/N, 4+9*abs(-1+2*n/N)**3) for n in range(N+1)]; bot=[(-26+52*n/N, -5+18*abs(-1+2*n/N)**2.6) for n in range(N+1)]
    hull=top+bot[::-1]
    nk=[(-25,11),(-28,15),(-28.5,19),(-26,22.5),(-23.5,24.5),(-24,27.5),(-27,28.4),(-36,25.6),(-28,30.6),(-23.6,30.3),(-20.8,27.2),(-21.4,23.6),(-24.4,20.6),(-24.6,17.5),(-22.5,14.5),(-20.5,8)]
    sail=[(2,11),(21,14),(13,34),(3,52),(-1,34)]
    fine=lambda a,b,c:[((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [n/16 for n in range(17)]]
    sail=fine((2.2,11),(6,32),(2.2,54))+fine((2.2,54),(20,36),(24,13))+[(2.2,11)][:0]
    return [[T(hull)]],[[T(nk)]],[[T(sail)]],[box2(cx+s*.2,cx+s*1.6,y+s*3,y+s*57)]
def turtle(cx,cy,s,rot):
    def T(p): c,d=math.cos(rot),math.sin(rot); return [(cx+s*(a*c-b*d),cy+s*(a*d+b*c)) for a,b in p]
    E=lambda x,y,a,b,r:[(x+a*math.cos(t)*math.cos(r)-b*math.sin(t)*math.sin(r),y+a*math.cos(t)*math.sin(r)+b*math.sin(t)*math.cos(r)) for t in [2*math.pi*n/40 for n in range(40)]]
    sh=[(16*math.cos(t)*(1-.0*math.cos(t)),10.5*math.sin(t)*(1+.22*math.cos(t))) for t in [2*math.pi*n/60 for n in range(60)]]
    body=[[T(sh)],[T(E(19.5,0,4.6,3.3,0))]]+[[T(E(8,s_*14.5,3.1,11,s_*.55))] for s_ in(1,-1)]+[[T(E(-13,s_*9.5,2.1,5.5,-s_*.7))] for s_ in(1,-1)]
    rid=[]
    for n in range(-3,4):
        v=n*2.75; u=14*math.sqrt(max(0,1-(v/10.6)**2)); rid.append([T([(-u,v*.75),(0,v*1.02+.3),(u*.96,v*.8),(0,v*1.02-.3)])])
    return body,rid
def palm(x,y,h,lean):
    P=[[[(x-.9,y),(x+.9,y),(x+lean+.5,y+h),(x+lean-.5,y+h)]]]
    for a in(-.5,.25,1.0,2.1,2.9,3.6):
        L=11; c=[]; 
        for t in [n/12 for n in range(13)]: c.append((x+lean+L*t*math.cos(a),y+h+L*t*math.sin(a)-5.5*t*t))
        up=[(px,py+1.4*math.sin(math.pi*min(1,t_/12+.05))) for t_,(px,py) in enumerate(c)]; P.append([up+c[::-1]])
    return P
def diorama(k,lid,base):
    """lapisan kertas dalam tudung; z tertutup: HB+HL ialah muka atas"""
    top=HB+HL-WT
    def put(P,d,c,th=1.6,rough=.7,metal=False):
        m=gold() if metal else fabric('krt',c,.8,2,.1)
        for p in P:
            o=solid('dio',[p],th,.15,m); 
            # (x,y,z)->(x, Y0+WT.. , top-d) : atas gambar di tepi depan tudung
            H=Y1-WT
            o.data.transform(Matrix(((1,0,0,0),(0,-1,0,H),(0,0,-1,top-d+th),(0,0,0,1)))); o.parent=lid
    a,b=-92,92; y0,y1=Y0+WT,Y1-WT
    plane([(a,y1,top-.3),(b,y1,top-.3),(b,y0,top-.3),(a,y0,top-.3)],UV,tex(k+'_langit',.8),lid)
    if k=='songket':
        put(hill(58,[(-70,26,22),(-34,16,12),(66,30,17)]),8,'#a83a4c')
        put([[[(x+20,y) for x,y in q] for q in P_] for P_ in bridge()],17,'#571229',2.2)
        put(wave(44,3.2,15,0),25,'#2e7f86'); h,n,s_,ms=boat(-52,47,.8); put(s_,30,'#f3dfb8'); put(ms,31,'#8a5a2a'); put(h,32,'#c9402f',2.4); put(n,33,'',1.6,metal=True)
        put(wave(33,3.2,15,7.5),38,'#1f626c'); put(wave(22,3.2,15,0),46,'#123f4a'); tc=gold(); td=46
    else:
        put(hill(60,[(-58,30,30),(-20,20,16),(74,26,26)]),8,'#2c6472')
        put(hill(54,[(58,34,24),(20,18,9)])+palm(46,70,24,5)+palm(66,74,30,-4),17,'#153c48',2)
        put(wave(46,3.2,15,0),25,'#3f9496'); h,n,s_,ms=boat(-26,50,.8); put(s_,30,'#f3e6cc'); put(ms,31,'#8a5a2a'); put(h,32,'#d08a2c',2.4); put(n,33,'',1.6,metal=True)
        put(wave(36,3.2,15,7.5),36,'#2a7379')
        sand=[[[(-92,0)]+[(-92+184*n/80,30+4*math.sin(n/80*5.2)) for n in range(81)]+[(92,0)]]]; put(sand,46,SAND); B_,R_=turtle(50,20,.8,2.6); put(B_,49,'#25272a',2.2); put(R_,50,'',1.5,metal=True); tc=mat('tx','#25272a',.5); td=46
    cu=bpy.data.curves.new('tx','FONT'); cu.body='Terengganu'; cu.font=bpy.data.fonts.load(os.path.abspath('pk/ys.ttf')); cu.size=21 if k=='songket' else 17; cu.extrude=.35; cu.align_x='CENTER'; cu.materials.append(tc)
    o=bpy.data.objects.new('tx',cu); S.collection.objects.link(o); o.parent=lid; o.matrix_basis=Matrix(((1,0,0,0 if k=='songket' else -38),(0,-1,0,Y1-WT-(6.5 if k=='songket' else 9)),(0,0,-1,top-td-.3),(0,0,0,1)))
    # bingkai emas nipis pada bibir tudung
    g=gold(); z=HB
    for r in((-X0+WT,X0-WT,Y0+WT,Y0+WT+1),(-X0+WT,X0-WT,Y1-WT-1,Y1-WT),(-X0+WT,-X0+WT+1,Y0+WT,Y1-WT),(X0-WT-1,X0-WT,Y0+WT,Y1-WT)): slab(*r,z+.4,z+2,g,lid,.15)
def kotak(k,terbuka):
    root=bpy.data.objects.new('k'+k,None); S.collection.objects.link(root); c,ci=CL[k]; m=fabric('kotak',c,.55,2.2 if k=='songket' else 1.0,.22 if k=='songket' else .5)
    def shell(z0,z1,par,atas):
        for a in((-X0,-X0+WT,Y0,Y1),(X0-WT,X0,Y0,Y1),(-X0,X0,Y0,Y0+WT),(-X0,X0,Y1-WT,Y1)): slab(*a,z0,z1,m,par)
        slab(-X0,X0,Y0,Y1,(z1-WT) if atas else z0,z1 if atas else z0+WT,m,par)
    shell(0,HB,root,False); sand=fabric('baldu',SAND,.95,1.6,.5); slab(-X0+WT,X0-WT,Y0+WT,Y1-WT,WT,TR,sand,root)
    plane([(-X0+1,Y0-.06,1),(X0-1,Y0-.06,1),(X0-1,Y0-.06,HB-1),(-X0+1,Y0-.06,HB-1)],UV,tex(k+'_depan',.55),root)
    lid=bpy.data.objects.new('lid',None); S.collection.objects.link(lid); lid.parent=root; shell(HB,HB+HL,lid,True)
    zt=HB+HL+.06; plane([(-X0+1,Y0+1,zt),(X0-1,Y0+1,zt),(X0-1,Y1-1,zt),(-X0+1,Y1-1,zt)],UV,tex(k+'_atas',.5),lid)
    if terbuka:
        diorama(k,lid,root); piv=Vector((0,Y1,HB)); lid.matrix_basis=Matrix.Translation(piv)@Matrix.Rotation(math.radians(-96),4,'X')@Matrix.Translation(-piv)
        g=build(k); g.parent=root; g.location.z+=TR; g.location.y+=4
    return root
def kad(n,w,h,x,y,r,z=0,th=.9):
    e=bpy.data.objects.new('kad',None); S.collection.objects.link(e); slab(-w/2,w/2,-h/2,h/2,0,th,mat('tepi','#f6efe2' if 'sijil' in n else '#8a7a6a',.7),e,.1)
    plane([(-w/2,-h/2,th+.05),(w/2,-h/2,th+.05),(w/2,h/2,th+.05),(-w/2,h/2,th+.05)],UV,tex(n,.6),e); e.location=(x,y,z); e.rotation_euler.z=r; return e
BG=dict(BG); bgc='#d9cfc0'; ps=[]
exec(src[src.index("# lantai tanpa sempadan"):j]); exec(src[j:jj])
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); S.collection.objects.link(cam); S.camera=cam; cd.clip_end=5000
if view=='buka':
    k=ks[0]; r=kotak(k,True); r.rotation_euler.z=-.40
    kad(k+'_sijil',105,65,-96,-116,-.10); e=kad(k+'_kain',90,90,128,-122,.36,0,1.6); [setattr(o.material_slots[0],'material',mat('kn','#6b1c30' if k=='songket' else '#4a4d50',.9)) for o in e.children if len(o.data.polygons)==6]
    area((-120,-420,330),(0,60,110),200,120,.5*E0,(1,.95,.88))
    cam.location=(40,-760,345); cd.lens=64; look(cam,(14,20,84))
if view=='dekat':
    k=ks[0]; r=kotak(k,True); r.rotation_euler.z=-.22; area((-120,-420,330),(0,60,110),200,120,.5*E0,(1,.95,.88)); cam.location=(20,-620,210); cd.lens=84; look(cam,(22,40,122))
if view=='tutup':
    for n,k in enumerate(ks): r=kotak(k,False); r.location=[(-118,40,0),(118,-10,0)][n]; r.rotation_euler.z=[.22,-.26][n]
    cam.location=(0,-620,620); cd.lens=66; look(cam,(0,34,26))
cy=None; exec(src[q:])
