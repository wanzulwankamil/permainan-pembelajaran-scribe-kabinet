import sys,json; sys.path.insert(0,'work'); import geom
from shapely.ops import unary_union
import numpy as np
from shapely.geometry import Point
def g(x): return [[[ [round(a,4),round(b,4)] for a,b in r.coords[:-1]] for r in [p.simplify(.004).exterior,*p.simplify(.004).interiors]] for p in geom.polys(x)]
def seg(x,m=1.2): return x.segmentize(m)
O={}
for k,r in geom.build().items():
    f=r['f'];c=r['c'];M=geom.mirror
    fr=f['outer'].difference(unary_union([f['ap'],M(f['ap'])]+f['bridge_holes']))
    L=f['lens'].buffer(-.25); bd=[L.exterior.interpolate(i/260,normalized=True).coords[0] for i in range(260)]
    x0,y0,x1,y1=L.bounds; inn=L.buffer(-1); G=[(x,y) for x in np.arange(x0,x1,2.) for y in np.arange(y0,y1,2.) if inn.contains(Point(x,y))]
    from scipy.spatial import Delaunay
    pts=np.array(bd+G); tri=[list(map(int,t)) for t in Delaunay(pts).simplices if L.buffer(.01).contains(Point(pts[t].mean(0)))]
    O[k]=dict(c={a:b for a,b in c.items() if isinstance(b,(int,float,str))},front=g(seg(fr)),fe=g(r['fe']),temple=g(seg(r['temple'])),prc=g(r['prc']),eng=g(r['eng']),engR=g(r['engR']),rid=g(seg(r['rid'])),lens=[pts.tolist(),tri])
json.dump(O,open('work/geo.json','w'))
