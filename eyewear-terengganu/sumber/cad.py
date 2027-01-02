import sys,json,math,numpy as np; sys.path.insert(0,'work')
import cadquery as cq, geom
from cadquery import exporters
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union
from shapely import affinity as A
V=cq.Vector
def runs(ring):
    P=np.array(ring.coords)[:-1]; keep=[0]
    for i in range(1,len(P)):
        if np.hypot(*(P[i]-P[keep[-1]]))>1e-3: keep.append(i)
    P=P[keep]; 
    if np.hypot(*(P[0]-P[-1]))<1e-3: P=P[:-1]
    n=len(P); d=np.roll(P,-1,0)-P; a=np.arctan2(d[:,1],d[:,0]); t=np.abs((a-np.roll(a,1)+math.pi)%(2*math.pi)-math.pi)
    c=[i for i in range(n) if t[i]>math.radians(21)]
    if not c: return [(np.r_[P,P[:1]],True)]
    return [(P[[j%n for j in range(c[k],(c[k+1] if k+1<len(c) else c[0]+n)+1)]],False) for k in range(len(c))]
_W={}
def wire(ring):
    global MINL,TOL,CH
    key=ring.wkb
    if key in _W: return _W[key]
    for MINL,TOL,CH in ((.06,.01,12),(.12,.012,9),(.2,.015,14),(.1,.015,7),(.3,.02,10),(.15,.02,5),(.05,.02,16)):
        try:
            w=wire_(ring)
            if w.isValid() and w.IsClosed() and cq.Solid.extrudeLinear(w,[],V(0,0,1)).isValid(): _W[key]=w; return w
        except Exception: pass
    raise ValueError('kontur')
def wire_(ring):
    """spline bersambung G1, setiap satu <= ~12 mm, sisihan maks 0.01 mm daripada kontur induk"""
    E=[]
    for P,closed in runs(ring):
        L=LineString(P); ln=L.length
        if not closed and (len(P)==2 or L.hausdorff_distance(LineString([P[0],P[-1]]))<.004): E.append(cq.Edge.makeLine(V(*P[0]),V(*P[-1]))); continue
        at=lambda s: np.array(L.interpolate(s%ln if closed and not 0<=s<=ln else min(max(s,0),ln)).coords[0])
        N=max(2 if closed else 1,math.ceil(ln/CH)); h=min(.04,ln/40)
        def tan(s):
            d=(at(s+h)-at(s-h)) if closed or h<=s<=ln-h else (at(min(ln,max(s,0)+h))-at(max(0,min(s,ln)-h)))
            return V(*(d/np.hypot(*d)))
        ends=[at(ln*c/N) for c in range(N+1)]; 
        if closed: ends[-1]=ends[0]
        tg=[tan(ln*c/N) for c in range(N+1)]
        if closed: tg[-1]=tg[0]
        def piece(a,b,pa,pb,ta,tb,depth=0):
            if b-a<MINL : DEV.append(0); return [cq.Edge.makeLine(V(*pa),V(*pb))]
            for m in (2,3,5,8,12):
                S=[pa]+[at(a+(b-a)*q/m) for q in range(1,m)]+[pb]
                e=cq.Edge.makeSpline([V(*q) for q in S],tangents=[ta,tb])
                dev=max(L.distance(geom.Point(p.x,p.y)) for p in e.positions(np.linspace(0,1,5*m+4)))
                if dev<TOL: DEV.append(dev); return [e]
            c=(a+b)/2; pc=at(c); tc=tan(c); return piece(a,c,pa,pc,ta,tc)+piece(c,b,pc,pb,tc,tb)
        for c in range(N): E+=piece(ln*c/N,ln*(c+1)/N,ends[c],ends[c+1],tg[c],tg[c+1])
    return cq.Wire.assembleEdges(E)
DEV=[]; MINL=.06; TOL=.01; CH=12
def tvol(s):
    v,t=s.tessellate(.01,.1); X=np.array([p.toTuple() for p in v]); T=np.array(t); return abs(np.einsum('ij,ij->i',X[T[:,0]],np.cross(X[T[:,1]],X[T[:,2]])).sum()/6)
def solid(poly,h,z0=0): return cq.Solid.extrudeLinear(wire(poly.exterior),[wire(r) for r in poly.interiors],V(0,0,h)).translate(V(0,0,z0))
def minweb(p,lo=.3,hi=3):
    "lebar bahan paling nipis (bukaan morfologi)"
    while hi-lo>.02:
        m=(lo+hi)/2; r=p.difference(p.buffer(-m/2,16).buffer(m/2+.01,16)); bad=max([g.area for g in geom.polys(r)]+[0])
        lo,hi=(lo,m) if bad>.12*m*m+.06 else (m,hi)
    return lo
def dxf(path,layers):
    d=exporters.DxfDocument(doc_units=4)
    for n,(col,g) in layers.items():
        gs=geom.polys(g)
        if not gs: continue
        d.add_layer(n,color=col)
        for p in gs: d.add_shape(cq.Workplane().newObject([wire(r) for r in [p.exterior,*p.interiors]]),layer=n)
    d.document.saveas(path)
def attempt(fn,ex,nm):
    global MINL,TOL,CH
    global TRY
    for cfg in ((180,0),(150,.13),(200,.31),(120,.4),(240,.55),(160,.77),(100,.2),(90,.6)):
        TRY=cfg
        try:
            b=fn(); v=tvol(b)
            exporters.export(cq.Workplane(obj=b),f'work/rt_{nm.replace(" ","_")}.step'); rt=cq.importers.importStep(f'work/rt_{nm.replace(" ","_")}.step').val().isValid()
            if not rt: print(nm,'gagal pusingan STEP',cfg,flush=True); continue
            if b.isValid() and abs(v/ex-1)<.01 and len(b.Solids())==1: print(nm,'OK',cfg,round(v),round(ex),flush=True); return b
            print(nm,'cuba lagi',cfg,b.isValid(),round(v),round(ex),flush=True)
        except Exception as e: print(nm,'ralat',cfg,type(e).__name__,flush=True)
    raise SystemExit('GAGAL '+nm)
def main(k):
    r=geom.build()[k]; c=r['c'];f=r['f']; M=geom.mirror; rep={}
    ap=[f['ap'],M(f['ap'])]; ln=[f['lens'],M(f['lens'])]; t=c['t']
    dep=.35
    fr=f['outer'].difference(unary_union(ap+f['bridge_holes'])); tw=r['temple'].difference(r['prc'])
    EXF=fr.area*t-c['gd']**2*f['lens'].length*2+(r['fe'].area*.6 if k=='penyu' else -r['fe'].area*.35); EXT=tw.area*c['tt']-r['eng'].area*.35+r['rid'].area*.6
    def carve(b,g,z):
        for p in geom.polys(g): b=b.cut(solid(p,dep+1,z-dep))
        return b
    def raiseb(b,g,z):
        for p in geom.polys(g): b=b.fuse(solid(p,.9,z-.3))
        return b
    def front_bersegi():
        """kanta bersegi: garis lurus + arka tepat, alur V 90 darjah sebagai satah dan kon"""
        sec=lambda p,o,z: cq.Workplane(origin=(0,0,z)).polyline([tuple(q) for q in p.buffer(-2.9999,join_style=2).simplify(.03).exterior.coords[:-1]]).close().offset2D(3-o,'arc')
        zc=t-2.0; o=c['gd']+.25; b=solid(f['outer'],t)
        for p in ln: b=b.cut(sec(p,c['gd'],-1).extrude(t+2).val())
        for p in ln:
            for z2 in (zc-o,zc+o): b=b.cut(cq.Solid.makeLoft([sec(p,o,z2).val(),sec(p,0,zc).val()],True))
        return b
    def front():
     body=solid(Polygon(f['outer'].exterior,[q.exterior.coords for q in ap+f['bridge_holes']]),t)
     gd=c['gd']; zc=t-2.0 if t>4 else t/2       # puncak alur V dari muka depan (z=t ialah muka depan)
     for a,l in zip(ap,ln):
         # alur V 90 darjah: gelung bersepadan titik-ke-titik (ofset normal kontur kanta)
         ext=l.exterior; n=TRY[0]; pts=[];nr=[]; sg=1 if ext.is_ccw else -1
         for q in range(n):
             d=ext.length*((q/n+TRY[1])%1); p0=np.array(ext.interpolate(d).coords[0]); p1=np.array(ext.interpolate((d+.15)%ext.length).coords[0]); p2=np.array(ext.interpolate((d-.15)%ext.length).coords[0])
             v=p1-p2; v/=np.hypot(*v); pts.append(p0); nr.append(np.array([v[1],-v[0]])*sg)
         ring=lambda o,z: cq.Wire.assembleEdges([cq.Edge.makeSpline([V(*(p-m*o),z) for p,m in zip(pts,nr)],periodic=True)])
         o=gd+.25
         if k=='batu':      # kontur bersegi: alur sebagai muka satah
             Z=np.array(l.exterior.simplify((.012,.02,.03,.008,.05)[TRY[0]%5 if TRY[0]!=180 else 0]).coords)[:-1]; A0=np.roll(Z,1,0); B0=np.roll(Z,-1,0)
             u=(Z-A0)/np.hypot(*(Z-A0).T)[:,None]; w=(B0-Z)/np.hypot(*(B0-Z).T)[:,None]; bis=u+w; bl=np.hypot(*bis.T)[:,None]; bis/=bl; sec=2/bl
             nrm=np.c_[bis[:,1],-bis[:,0]]*sg*sec
             ring=lambda o,z: cq.Wire.makePolygon([V(*(p-m*o),z) for p,m in zip(Z,nrm)],close=True)
         body=body.cut(cq.Solid.makeLoft([ring(o,zc-o),ring(0,zc)],True)).cut(cq.Solid.makeLoft([ring(0,zc),ring(o,zc+o)],True))
     if geom.polys(r['fe']): body=(raiseb if k=='penyu' else carve)(body,r['fe'],t)
     return body
    body=attempt(front_bersegi if k=='batu' else front,EXF,k+' front')
    exporters.export(cq.Workplane(obj=body),f'out/cad/{c["no"]}_{c["name"]}_front.step')
    vol=[tvol(body)]; occ=[body.Volume()]; ok=[body.isValid()]
    L={}
    for side in 'LR':
        fl=(lambda g:g) if side=='L' else (lambda g:A.scale(g,-1,1,origin=(0,0)))
        e=r['eng'] if side=='L' else r['engR']
        
        def tem():
            b0=fl(r['temple']); T=solid(Polygon(b0.exterior,[q.coords for q in b0.interiors]+[q.exterior.coords for q in geom.polys(fl(r['prc']))]),c['tt'])
            return raiseb(carve(T,fl(e),c['tt']),fl(r['rid']),c['tt'])
        T=attempt(tem,EXT,k+' temple '+side)
        exporters.export(cq.Workplane(obj=T),f'out/cad/{c["no"]}_{c["name"]}_temple_{side}.step'); vol.append(tvol(T)); occ.append(T.Volume()); ok.append(T.isValid())
        off=(lambda g:A.translate(fl(g),0 if side=='L' else 145,-55 if side=='L' else -90))
        L.update({f'TEMPLE_{side}_OUTLINE':(7,off(r['temple'])),f'TEMPLE_{side}_PIERCE':(1,off(r['prc'])),f'TEMPLE_{side}_ENGRAVE':(30,off(e)),f'TEMPLE_{side}_RIDGE':(4,off(r['rid']))})
    F={'FRONT_OUTLINE':(7,unary_union([f['outer']])),'BRIDGE_PIERCE':(1,unary_union(f['bridge_holes'])),'LENS_APERTURE':(3,unary_union(ap)),'LENS_SHAPE':(5,unary_union(ln)),('FRONT_RIDGE' if k=='penyu' else 'FRONT_ENGRAVE'):(30,r['fe'])}
    dxf(f'out/cad/{c["no"]}_{c["name"]}_1to1.dxf',{**F,**L})
    rho={'acetate':1.30,'titanium':4.5}[c['mat']]
    fr=f['outer'].difference(unary_union(ap+f['bridge_holes'])); b=f['outer'].bounds; lb=f['lens'].bounds
    tw=r['temple'].difference(r['prc'])
    ex=fr.area*t-c['gd']**2*f['lens'].length*2+(r['fe'].area*.6 if k=='penyu' else -r['fe'].area*.35); et=tw.area*c['tt']-r['eng'].area*.35+r['rid'].area*.6
    print(k,'vol tess',[round(v) for v in vol],'occ',[round(v) for v in occ],'jangka',round(ex),round(et),'dev maks',round(max(DEV),3))
    json.dump(dict(no=c['no'],name=c['name'],mat=c['mat'],A=round(lb[2]-lb[0],2),B=round(lb[3]-lb[1],2),DBL=round(2*lb[0],2),W=round(b[2]-b[0],2),H=round(b[3]-b[1],2),t=t,tt=c['tt'],th=round(r['temple'].bounds[3]-r['temple'].bounds[1],1),
      valid=ok,mass=[round(v*rho/1000,1) for v in vol],mass_total=round(sum(vol)*rho/1000,1),web_front=round(minweb(fr),2),web_temple=round(minweb(tw.buffer(0)),2) if k!='x' else 0,
      ED=round(2*max(math.hypot(x-f['lens'].centroid.x,y-f['lens'].centroid.y) for x,y in f['lens'].exterior.coords),1)),open(f'work/rep_{k}.json','w'))
    print(open(f'work/rep_{k}.json').read())
if __name__=="__main__": main(sys.argv[1])
