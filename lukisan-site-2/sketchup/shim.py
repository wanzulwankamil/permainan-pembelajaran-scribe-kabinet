"""Jalankan kod SketchUp secara tempatan dan simpan geometri sebagai JSON untuk render."""
import json,math,glob,sys
HERE=__import__('os').path.dirname(__import__('os').path.abspath(__file__))
code=open(HERE+'/existing.py').read().split('#---BLOK---')+[open(HERE+'/'+n+'.py').read() for n in (sys.argv[2] if len(sys.argv)>2 else 'v5').split('+')]
class P3:
    def __init__(s,x,y,z): s.x,s.y,s.z=x,y,z
class LoopInput:
    def __init__(s): s.i=[]
    def add_vertex_index(s,i): s.i.append(i)
class GeometryInput:
    def __init__(s): s.v=[];s.f=[]
    def set_vertices(s,v): s.v=v
    def add_face(s,l): s.f.append([l.i]); return len(s.f)-1,s
    def face_add_inner_loop(s,k,l): s.f[k].append(l.i); return s
class Ents:
    def __init__(s): s.g=[];s.geo=[];s.t=[]
    def add_group(s,g): s.g.append(g)
    def fill(s,G,**k): s.geo.append(G)
    def get_groups(s): return list(s.g)
    def erase_entities(s,l):
        for x in l: s.g.remove(x)
class Mat:
    def __init__(s,n,c): s.n=n;s.c=c
class Group:
    def __init__(s): s.e=Ents();s.n='';s.l=None;s.m=None;s.tr=(0,0,0)
    def get_entities(s): return s.e
    def set_name(s,n): s.n=n
    def get_name(s): return s.n
    def set_layer(s,l): s.l=l
    def get_layer(s): return s.l
    def set_material(s,m): s.m=m
    def set_casts_shadows(s,b): pass
    def set_transform(s,t): s.tr=t
class Layer:
    vis=True
    def set_name(s,n): s.n=n
    def get_name(s): return s.n
    def set_visibility(s,b): s.vis=b
class Model:
    def __init__(s): s.e=Ents();s.L=[];s.S=[];s.cam=None
    def get_entities(s): return s.e
    def add_layers(s,l): s.L+=l
    def get_layers(s): return s.L
    def add_scenes(s,x): s.S+=x
    def get_scenes(s): return s.S
    def get_shadow_info(s): return {}
    def set_active_scene(s,x): pass
    def set_camera(s,c): s.cam=c
class Camera:
    p=False
    def set_orientation(s,e,t,u): s.e,s.t,s.u=e,t,u
    def enable_perspective(s): s.p=True
    def set_perspective_frustum_fov(s,f): s.f=f
    def set_orthographic_frustum_height(s,h): s.f=h
    def is_perspective(s): return s.p
class Scene:
    def __init__(s): s.h=[]
    def set_name(s,n): s.n=n
    def get_name(s): return s.n
    def set_use_camera(s,b): pass
    set_use_hidden_layers=set_use_camera
    def set_camera(s,c): s.c=c
    def get_camera(s): return s.c
    def add_layer(s,l): s.h.append(l.n)
    def get_num_layers(s): return len(s.h)
class KD(dict):
    def __missing__(s,k): return k
def boxG(w,d,h):
    G=GeometryInput(); G.v=[P3(*p) for p in ((0,0,0),(w,0,0),(w,d,0),(0,d,0),(0,0,h),(w,0,h),(w,d,h),(0,d,h))]; G.f=[[q] for q in ([0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7])]; return G
mm=lambda x:x/25.4
model=Model(); mats={}
def place_box(n,x,y,z,w,d,h,material=None,parent_entities=None):
    g=Group(); g.n=n; g.tr=(x,y,z); g.m=material; g.e.fill(boxG(w,d,h)); (parent_entities or model.e).add_group(g); return g
def sweep(pts,r,n):
    G=GeometryInput(); 
    for a,b in zip(pts,pts[1:]):
        lo=[min(p,q)-r*.7 for p,q in zip(a,b)];hi=[max(p,q)+r*.7 for p,q in zip(a,b)]; B=boxG(*[h-l for l,h in zip(lo,hi)]); k=len(G.v); G.v+=[P3(v.x+lo[0],v.y+lo[1],v.z+lo[2]) for v in B.v]; G.f+=[[[i+k for i in f[0]]] for f in B.f]
    return G,[]
def loft(pr,n):
    r=pr[0][1]; G=GeometryInput(); G.v=[P3(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for z,_ in pr for i in range(n)]; G.f=[[list(range(n))[::-1]],[[n+i for i in range(n)]]]+[[[i,(i+1)%n,n+(i+1)%n,n+i]] for i in range(n)]; return G
def add_text(t,p,leader=None,parent_entities=None):
    class X:
        def set_color(s,c): s.c=c
    x=X(); x.t=t;x.p=p; parent_entities.t.append(x); return x
E=dict(math=math,mm=mm,model=model,session_state={},Group=Group,Layer=Layer,Scene=Scene,Camera=Camera,GeometryInput=GeometryInput,LoopInput=LoopInput,SUPoint3D=P3,SUVector3D=P3,SUColor=lambda *c:c,set_display_units=lambda *a:0,get_or_create_material=lambda n,*c:mats.setdefault(n,Mat(n,c)),apply_material=lambda g,m:0,place_box=place_box,build_swept_path=sweep,soften_preserve_caps=lambda *a:0,build_lofted_solid=loft,translation=lambda *a:a,validate_model_solids=lambda:[],find_overlapping_groups=lambda:[],add_text=add_text,apply_preset=lambda *a:0,style_preset=lambda *a:0,ShadowInfoKey=KD(),TypedValue=lambda **k:0)
for c in code: exec(c,dict(E))
out=[];txt=[]
def walk(g,o,l,m,A=()):
    o=[a+b for a,b in zip(o,g.tr)]; A=A+((g.l.n,) if g.l else ()); l=g.l.n if g.l else l; m=g.m or m
    for G in g.e.geo: out.append(dict(l=l,A=A,c=m.c,f=[[[[G.v[i].x+o[0],G.v[i].y+o[1],G.v[i].z+o[2]] for i in lp] for lp in f] for f in G.f]))
    for t in g.e.t: txt.append(dict(l=l,t=t.t,c=t.c,p=[a+b for a,b in zip(t.p,o)]))
    for h in g.e.g: walk(h,o,l,m,A)
for g in model.e.g: walk(g,[0,0,0],'',None)
v=lambda p:[p.x,p.y,p.z]
json.dump(dict(o=out,t=txt,s=[dict(n=s.n,h=s.h,p=s.c.p,f=s.c.f,e=v(s.c.e),q=v(s.c.t),u=v(s.c.u)) for s in model.S]),open(sys.argv[1],'w')); print(len(out),len(txt),len(model.S))
