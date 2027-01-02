import bpy,json,math,sys,os
from mathutils import Vector,Matrix
a=sys.argv[1:]; ks=a[0].split(','); view=a[1]; out=a[2]; RX,RY,SPP=int(a[3]),int(a[4]),int(a[5])
G=json.load(open('work/geob.json'))
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def lin(h): 
    h=h.lstrip('#'); return tuple(((v/12.92) if v<=.04045 else ((v+.055)/1.055)**2.4) for v in (int(h[i:i+2],16)/255 for i in (0,2,4)))+(1,)
def mat(n,col,rough=.2,metal=0,coat=0,trans=0,ior=1.5,sss=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for k,v in {'Base Color':lin(col),'Roughness':rough,'Metallic':metal,'Coat Weight':coat,'Coat Roughness':.05,'Transmission Weight':trans,'IOR':ior}.items(): b.inputs[k].default_value=v
    return m
def noisecol(m,kind,c1,c2,scale,lo,hi,stretch=(1,1,1)):
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeAttribute'); tc.attribute_name='flat'; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch
    t=nt.nodes.new('ShaderNodeTexNoise' if kind=='noise' else 'ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value=scale
    if kind=='noise': t.inputs['Detail'].default_value=8; t.inputs['Roughness'].default_value=.65
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=lo; r.color_ramp.elements[1].position=hi; r.color_ramp.elements[0].color=lin(c1); r.color_ramp.elements[1].color=lin(c2)
    nt.links.new(tc.outputs['Vector'],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs['Vector']); nt.links.new(t.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
gold=lambda:mat('gold','#f0c25a',.22,1)
def mats(k):
    """asetat gilap: lut cahaya sebahagian, kedalaman warna daripada corak lembut"""
    if k=='rebung': m=mat('ac','#3a0a14',.06,0,.5,.25,1.49); noisecol(m,'noise','#1a050a','#6e0f24',.055,.36,.66,(1,1.6,1)); return m,gold(),'#fbfbfa'
    if k=='ukir': m=mat('ac','#6a3a18',.05,0,.5,.3,1.49); noisecol(m,'noise','#1d0d06','#9a5522',.06,.40,.62,(1,1.7,1)); return m,gold(),'#fbfbfa'
    if k=='bangau': return mat('ti','#dcbf8e',.2,1),None,'#fbfbfa'
    if k=='penyu': m=mat('ac','#0f3a3a',.06,0,.5,.12,1.49); noisecol(m,'noise','#071a18','#2a5a48',.06,.36,.66,(1,1.5,1)); return m,m,'#fbfbfa'
    m=mat('ac','#77767a',.06,0,.5,.3,1.49); noisecol(m,'noise','#1c1d21','#6f7077',.04,.33,.68,(1,2.2,1)); return m,gold(),'#fbfbfa'
BG={k:'#e6ddd0' for k in ('rebung','ukir','bangau','penyu','batu')}
def solid(name,polys,th,bev,m,z0=0):
    """ekstrud poligon; muka luar pada z=z0+th"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    for p in polys:
        for r in p:
            s=cu.splines.new('POLY'); s.points.add(len(r)-1); s.use_cyclic_u=True
            for q,(x,y) in zip(s.points,r): q.co=(x,y,0,1)
    cu.extrude=max(0,th/2-bev); cu.bevel_depth=bev; cu.bevel_resolution=3; cu.offset=-bev
    o=bpy.data.objects.new(name,cu); S.collection.objects.link(o)
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    o=bpy.data.objects.new(name,me); S.collection.objects.link(o); me.transform(Matrix.Translation((0,0,z0+th/2))); me.materials.clear(); me.materials.append(m)
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return o
def cut(o,c):
    md=o.modifiers.new('b','BOOLEAN'); md.operation='DIFFERENCE'; md.solver='EXACT'; md.object=c
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=me; bpy.data.objects.remove(c)
def finish(o,fn,parent):
    me=o.data
    if o.name.split('.')[0] in('temple','rid','front','en') :
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); xs=[v.co.x for v in bm.verts]; x=math.floor(min(xs))
        while x<max(xs):
            x+=(1.5 if x>98 and o.name[0]!='f' else 3.0)
            bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(x+.013,0,0),plane_no=(1,0,0),dist=1e-4)
        bm.to_mesh(me); bm.free()
    me=o.data; at=me.attributes.new('flat','FLOAT_VECTOR','POINT')
    for i,v in enumerate(me.vertices): at.data[i].vector=v.co[:]
    for v in me.vertices: v.co=fn(v.co)
    me.update(); 
    for p in me.polygons: p.use_smooth=True
    me.set_sharp_from_angle(angle=math.radians(32)); o.parent=parent
def build(k):
    g=G[k];c=g['c'];m,fill,lt=mats(k); par=bpy.data.objects.new(k,None); S.collection.objects.link(par)
    t=c['t'];tt=c['tt'];ti=c['mat']=='titanium'; bend=lambda x:x*x/650
    F=lambda p:Vector((p[0],p[2]-t-bend(p[0]),p[1]))      # z tempatan->hadapan; Blender: -Y depan
    F=lambda p:Vector((p[0],-(p[2]-t-bend(p[0])),p[1]))
    objs=[]
    fr=solid('front',g['front'],t,{'batu':.6,'bangau':.4,'rebung':.9,'ukir':1.1,'penyu':1.2}[k],m)
    if k=='batu': pass
    if k=='rebung':
        cut(fr,solid('c',g['fe'],2,0,m,t-.3)); q=solid('f',g['fe'],.3,0,fill,t-.4); finish(q,F,par); objs.append(q)
    if k=='penyu': q=solid('f',g['fe'],.9,.2,m,t-.55); finish(q,F,par); objs.append(q)
    finish(fr,F,par); objs.append(fr)
    # kanta
    pts,tri=g['lens']; lm=bpy.data.materials.new('lens'); lm.use_nodes=True; nt=lm.node_tree; nt.nodes.clear(); ot=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.985,.99,.985,1); gl=nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.0; mx.inputs[0].default_value=.018; nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],ot.inputs[0])
    
    for sx in (1,-1):
        V=[];N=len(pts); zc=t-1.9 if t>4 else t/2
        for z in (zc+.5,zc-.5): V+=[(sx*x,y,z) for x,y in pts]
        fc=[tuple(q) for q in tri]+[tuple(i+N for i in q[::-1]) for q in tri]+[(i,(i+1)%260,(i+1)%260+N,i+N) for i in range(260)]
        me=bpy.data.meshes.new('lens'); me.from_pydata(V,[],fc); me.materials.append(lm); o=bpy.data.objects.new('lens',me); S.collection.objects.link(o)
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); finish(o,F,par)
    W=c['W']/2; yh=c['ye']+c.get('eup',0)*.5-(0 if not ti else 0); z0=-t-bend(W)
    def tmap(sx):
        R=26;T=math.radians(42);u0=100
        def fn(p):
            u,v,w=p
            if u<=u0: U,Vv=u,v
            else:
                s=u-u0; 
                if s<R*T: th=s/R; U=u0+R*math.sin(th); Vv=-R*(1-math.cos(th)); 
                else: th=T; U=u0+R*math.sin(T)+(s-R*T)*math.cos(T); Vv=-R*(1-math.cos(T))-(s-R*T)*math.sin(T)
                U+=v*math.sin(th); Vv+=v*math.cos(th)
            inn=max(0,u-20)**1.6*.006       # kelengkungan ke dalam
            pt=math.radians(8); U2=U*math.cos(pt)+Vv*math.sin(pt); V2=Vv*math.cos(pt)-U*math.sin(pt)
            return Vector((sx*(W-tt-.2+w-inn),-(z0-U2),yh+V2))
        return fn
    for sx,e in ((1,g['eng']),(-1,g['engR'])):
        fn=tmap(sx); 
        T=solid('temple',g['temple'],tt,{'batu':.7,'bangau':.35,'rebung':.9,'ukir':1.0,'penyu':1.1}[k],m)
        if g['prc']: cut(T,solid('c',g['prc'],tt+2,0,m,-1))
        if g['eng']:
            cut(T,solid('c',e,2,0,m,tt-(.12 if k=='bangau' else .2)))
            if k=='bangau':
                cols=['#d21f2b','#f4b81c','#0d6e63','#d21f2b']; es=sorted(e,key=lambda p:min(q[0] for q in p[0]))
                for i,p in enumerate(es): q=solid('en',[p],.11,0,mat('en','#0d5f5a',.12,0,.5),tt-.125); finish(q,fn,par)
            else: q=solid('en',e,.19,0,fill,tt-.205); finish(q,fn,par)
        if g['rid']: q=solid('rid',g['rid'],.9,.2,m,tt-.55); finish(q,fn,par)
        if g['emb']: q=solid('en',g['emb'],.5,.06,gold(),tt-1.75); finish(q,fn,par)
        finish(T,fn,par)
        hm=mat('hinge','#cfcfcf',.25,1)
        def blk(x0,x1,y0,y1,z0_,z1,mm):
            me=bpy.data.meshes.new('b'); me.from_pydata([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0_,z1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(mm); o=bpy.data.objects.new('b',me); S.collection.objects.link(o); o.parent=par
            md=o.modifiers.new('v','BEVEL'); md.width=.4; md.segments=3
        xi=W-tt-.2; yy=-z0
        if ti: blk(*sorted((sx*(xi-2.0),sx*(xi+.2))),yy-1.5,yy+7,yh-1.3,yh+1.3,m)
        else: blk(*sorted((sx*(xi-2.2),sx*(xi+.3))),yy-.5,yy+8,yh-1.8,yh+1.8,hm)
        # alas hidung
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16); o=bpy.context.object; d=c['DBL']/2
        o.scale=(1.1,2.2,5.6) if ti else (1.3,2.4,5.0); o.rotation_euler=(math.radians(12),math.radians(-20*sx),math.radians(28*sx)); o.location=(sx*(d+(-.3 if ti else .1)),t+(4.0 if ti else 1.0),-4.5)
        o.data.materials.append(mat('pad','#e9e4da',.25,0,0,.7) if ti else m); bpy.ops.object.shade_smooth(); 
        at=o.data.attributes.new('flat','FLOAT_VECTOR','POINT')
        for i,v in enumerate(o.data.vertices): at.data[i].vector=(v.co.x*3,v.co.y*6,v.co.z*6)
        o.parent=par
        if ti: blk(*sorted((sx*(d+.3),sx*(d+1.0))),t-.3,t+4,-3.1,-2.4,m)
    bpy.context.view_layer.update()
    # letak atas permukaan
    P=[o.matrix_world@v.co for o in par.children_recursive if o.type=='MESH' for v in o.data.vertices]
    best=None
    lo,hi=-.1,.3
    for _ in range(40):
        a_=(lo+hi)/2; rot=Matrix.Rotation(a_,3,'X'); f=min((rot@p).z for p in P if p.y<30); b=min((rot@p).z for p in P if p.y>90)
        if b>f: hi=a_
        else: lo=a_
    par.rotation_euler.x=a_; par.location.z=-f; return par
def look(cam,tgt): cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler()
ps={k:build(k) for k in ks}
bgc=a[6] if len(a)>6 else BG[ks[0]]
# lantai tanpa sempadan
fm=mat('floor',bgc,.62); 
pr=[(-400,0),(330,0)]+[(330+140*math.sin(t/12*math.pi/2),140-140*math.cos(t/12*math.pi/2)) for t in range(1,13)]+[(470,1500)]
pr=[(-900,0)]+pr[1:]
me=bpy.data.meshes.new('fl'); me.from_pydata([(x,y,z) for y,z in pr for x in(-2500,2500)],[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pr)-1)]); me.materials.append(fm); o=bpy.data.objects.new('fl',me); S.collection.objects.link(o); [setattr(p,'use_smooth',True) for p in me.polygons]
def area(loc,tgt,sx,sy,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=col; o=bpy.data.objects.new('a',l); S.collection.objects.link(o); o.location=loc; look(o,tgt)
E0=1.0e6
area((-260,-160,420),(0,40,0),260,160,1.5*E0,(1,.96,.9)); area((380,-60,260),(0,40,10),60,320,.7*E0,(.92,.97,1)); area((0,420,380),(0,40,0),420,90,.5*E0); area((60,-520,160),(0,0,10),420,60,.35*E0)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.22
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); S.collection.objects.link(cam); S.camera=cam; cd.clip_end=5000
if view=='hero': cam.location=(255,-345,165); cd.lens=93; look(cam,(8,38,14))
if view=='front': cam.location=(0,-620,60); cd.lens=132; look(cam,(0,0,21))
if view=='side': cam.location=(560,30,70); cd.lens=100; look(cam,(70,62,14))
if view=='detail': cam.location=(215,-60,62); cd.lens=118; look(cam,(64,26,29))
if view=='group':
    for i,k in enumerate(ks):
        p=ps[k]; x,y,r=[(-190,40,.42),(-20,118,.30),(165,70,.18),(-85,-95,.38),(95,-80,.24)][i]; 
        p.location.x=x;p.location.y=y; p.rotation_euler=(Matrix.Rotation(r,4,'Z')@Matrix.Rotation(p.rotation_euler.x,4,'X')).to_euler()
    cam.location=(40,-760,500); cd.lens=60; look(cam,(0,28,8)); cd.shift_y=.10
S.render.engine='CYCLES'; cy=S.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; cy.max_bounces=16; cy.transmission_bounces=16; cy.transparent_max_bounces=24; cy.caustics_refractive=False; cy.caustics_reflective=False
S.render.resolution_x=RX;S.render.resolution_y=RY; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('TH','4'))
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=.45
S.render.image_settings.file_format='JPEG' if out.endswith('jpg') else 'PNG'; S.render.image_settings.quality=90; S.render.filepath=os.path.abspath(out); bpy.ops.render.render(write_still=True)
