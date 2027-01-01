import math, json, os, sys
import numpy as np
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity as A
from scipy.interpolate import CubicSpline, PchipInterpolator
Q=32
def smooth_closed(pts,n=400):
    p=np.array(pts+[pts[0]],float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    return Polygon(CubicSpline(t,p,bc_type='periodic')(np.linspace(0,t[-1],n,endpoint=False)))
def curve(pts,n=120):
    p=np.array(pts,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    return CubicSpline(t,p)(np.linspace(0,t[-1],n))
def fit(poly,a,b):
    x0,y0,x1,y1=poly.bounds
    poly=A.translate(poly,-(x0+x1)/2,-(y0+y1)/2)
    return A.scale(poly,a/(x1-x0),b/(y1-y0),origin=(0,0))
def superl(n_top,n_bot,f,N=720):
    P=[]
    for i in range(N):
        t=2*math.pi*i/N; c,s=math.cos(t),math.sin(t); n=n_top if s>0 else n_bot
        x=math.copysign(abs(c)**(2/n),c); y=math.copysign(abs(s)**(2/n),s); P.append(f(x,y))
    return Polygon(P).buffer(.12,Q).buffer(-.24,Q).buffer(.12,Q)
def fourier(poly,K=7,N=1024):
    c=poly.exterior; z=np.array([complex(*c.interpolate(i/N,normalized=True).coords[0]) for i in range(N)])
    F=np.fft.fft(z); k=np.fft.fftfreq(N,1/N); F[abs(k)>K]=0; z=np.fft.ifft(F); return Polygon(np.c_[z.real,z.imag])
def mirror(p): return A.scale(p,-1,1,origin=(0,0))
def close(p,r): return p.buffer(r,Q).buffer(-r,Q)
def opn(p,r): return p.buffer(-r,Q).buffer(r,Q)
def big(p): return max(p.geoms,key=lambda g:g.area) if p.geom_type=='MultiPolygon' else p
def polys(g):
    if g.is_empty: return []
    return [x for x in (g.geoms if hasattr(g,'geoms') else [g]) if x.geom_type=='Polygon' and x.area>.05]

def front(c):
    a,b,d=c['A'],c['B'],c['DBL']; cx=(a+d)/2
    L=c['lens'] if c['no']=='TRG-05' else fourier(c['lens'])
    L=A.translate(fit(L,a,b),cx,0)
    rb,rt=c['rim'],c['brow']
    R=unary_union([L.buffer(rb,Q)]+[A.translate(L.buffer(rb,Q),c.get('browx',0)*k/12,(rt-rb)*k/12) for k in range(1,13)])
    W=c['W']/2; ye=c['ye']; he=c['he']/2; xo=cx+a/2
    ep=Polygon([(xo-9,ye+he+c.get('eup',0)*-.6),(W,ye+he+c.get('eup',0)),(W,ye-he+c.get('eup',0)),(xo-5,ye-he-2)])
    half=unary_union([R,ep])
    S=unary_union([half,mirror(half)])
    for (top,bot,hw) in c['bridges']:
        t=curve([(-hw,top[1]),(0,top[0]),(hw,top[1])]); bb=curve([(-hw,bot[1]),(0,bot[0]),(hw,bot[1])])
        S=S.union(Polygon(list(map(tuple,t))+list(map(tuple,bb[::-1]))).buffer(0))
    S=S.buffer(.01)
    S=close(S,c.get('cr',3))
    # engsel: lengkung besar di luar pusat kanta supaya hujung bingkai mengalir dari kening
    wide=close(S,c.get('er',8)); zy=c.get('zy',-2); zone=unary_union([box(cx+4,zy,300,99),box(-300,zy,-cx-4,99)])
    S=unary_union([S,wide.intersection(zone)]).buffer(.01)
    if 'zy' in c:
        lo=close(S,c.get('el',5)); S=unary_union([S,lo.intersection(unary_union([box(cx+6,-15,300,zy),box(-300,-15,-cx-6,zy)]))]).buffer(.01)
    if c['no']=='TRG-03': S=unary_union([S,close(S,9).intersection(box(-20,9,20,99))]).buffer(.01)
    S=opn(close(S,.8),c.get('or',1.2))
    if c.get('key'):
        ky,kr=c['key']; S=opn(S.difference(Point(0,ky).buffer(kr,Q)),1.15)
    outer=big(S)
    # paksa simetri tepat
    r=outer.intersection(box(0,-99,200,99)); outer=big(unary_union([r.buffer(1e-4),mirror(r).buffer(1e-4)]))
    hol=[Polygon(h) for h in outer.interiors if Polygon(h).area>1]
    ap=L.buffer(-c['gd'],Q)
    return dict(outer=Polygon(outer.exterior),bridge_holes=hol,lens=L,ap=ap,cx=cx)

def temple(top,bot,tip=None,r=1.0):
    us=np.linspace(0,145,300)
    ft=PchipInterpolator(*zip(*top)); fb=PchipInterpolator(*zip(*bot))
    p=Polygon([(u,ft(u)) for u in us]+[(u,fb(u)) for u in us[::-1]])
    sq=p.intersection(box(-1,-50,20,50)); body=opn(p,tip or 2.5)
    return big(unary_union([body,sq]).buffer(.01).buffer(-.01)),ft,fb

# ---------- motif ----------
def m_rebung(ft,fb):
    """Jalur pucuk rebung: segi tiga berlapis mengecil mengikut tirus gagang"""
    g=[];u=9.0
    while u<80:
        h0=ft(u)-fb(u)-3.2; w=max(3.2,.64*h0); um=u+w/2
        b=fb(um)+1.6; t=ft(um)-1.6; h=t-b
        T=Polygon([(u,b),(u+w,b),(um,t)])
        ring=T.difference(T.buffer(-.55,join_style=2)); g.append(ring)
        iw=w*.40; ih=h*.34
        if iw>1.1: g.append(Polygon([(um-iw/2,b+1.15),(um+iw/2,b+1.15),(um,b+1.15+ih)]))
        # bunga tabur (wajik) antara dua pucuk
        if h>5:
            s=.13*h; y=t-s-.1; x=u+w+.25
            g.append(Polygon([(x-s*.75,y),(x,y+s),(x+s*.75,y),(x,y-s)]))
        u+=w+.5
    return unary_union(g)
def taper_stroke(P,w0,w1):
    P=np.array(P); n=len(P)
    return unary_union([LineString(P[i:i+2]).buffer((w0+(w1-w0)*i/n)/2,8) for i in range(n-1)])
def leaf(x,y,L,W,ang,curl=0.35):
    t=np.linspace(0,1,40); ax=t*L; ay=curl*L*t*t
    w=W*np.sin(np.pi*t**.75)**1.1
    p=np.r_[np.c_[ax,ay+w/2],np.c_[ax,ay-w/2][::-1]]
    return A.translate(A.rotate(Polygon(p).buffer(.01),ang,origin=(0,0)),x,y)
def m_awanlarat(ft,fb,u0=13,u1=66):
    """Awan larat tebuk tembus: latar dibuang, sulur & daun tinggal dan bersambung ke bingkai"""
    us=np.linspace(u0,u1,80); H=lambda u:(ft(u)-fb(u))/2-2.1; M=lambda u:(ft(u)+fb(u))/2
    win=opn(Polygon([(u,M(u)+H(u)) for u in us]+[(u,M(u)-H(u)) for u in us[::-1]]),2)
    # Motif ialah lubang itu sendiri: sulur berkepala + dua daun, silih berganti atas-bawah
    out=Polygon(); u=u0+5.6; s=1
    def add(out,p):
        p=p.intersection(win).difference(out.buffer(1.15,Q)); p=opn(p,.42)
        return out.union(unary_union([q for q in polys(p) if q.area>1.6])) if polys(p) else out
    mods=[]
    while u<u1-1.5:
        h=H(u); mods.append((u,h,s)); u+=2.25*h; s=-s
    def P(u,s,x,y): return (u+s*x, M(u+s*x)+s*y)
    for u,h,s in mods:
        th=np.linspace(0,1.30*math.pi,70); q=th/th[-1]; rr=h*(.30+.62*q**.9); a=math.radians(165)-th
        S=[P(u,s,-.10*h+r*math.cos(t),-.02*h+r*math.sin(t)*.92) for r,t in zip(rr,a)]
        w=h*(.62*(1-q)**1.1+.17)
        out=add(out,unary_union([LineString(S[n:n+2]).buffer(w[n]/2,12) for n in range(69)]+[Point(S[0]).buffer(.34*h,Q)]))
    for n,(u,h,s) in enumerate(mods):
        # dua daun menyilang ruang antara dua sulur
        x0=u+1.14*h; hh=H(x0)
        for (dx,y,L,W,ang,c) in [(-.42,.98*s,1.25,.44,-58*s,.18*s),(.42,-.98*s,1.25,.44,180-58*s,.18*s)]:
            l=leaf(0,0,L*hh,W*hh,ang,curl=c); out=add(out,A.translate(l,x0+dx*hh,M(x0)+y*hh))
    return MultiPolygon([p for p in polys(out) if p.area>2.2])
def m_jawi(text,x0,x1,yc,h):
    import uharfbuzz as hb
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    import io
    f=TTFont('dl/package/files/amiri-arabic-700-normal.woff2'); f.flavor=None; bio=io.BytesIO(); f.save(bio)
    face=hb.Face(bio.getvalue()); font=hb.Font(face); buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font,buf); gs=f.getGlyphSet(); order=f.getGlyphOrder(); px=0; out=None
    assert all(i.codepoint for i in buf.glyph_infos),'glif tiada'
    for i,p in zip(buf.glyph_infos,buf.glyph_positions):
        pen=DecomposingRecordingPen(gs); gs[order[i.codepoint]].draw(pen); cur=None; rings=[]
        for op,a in pen.value:
            if op=='moveTo': r=[a[0]]; cur=a[0]
            elif op=='lineTo': r.append(a[0]); cur=a[0]
            elif op=='curveTo':
                for t in np.linspace(0,1,13)[1:]:
                    r.append(tuple((1-t)**3*np.array(cur)+3*(1-t)**2*t*np.array(a[0])+3*(1-t)*t*t*np.array(a[1])+t**3*np.array(a[2])))
                cur=a[2]
            elif op=='qCurveTo':
                pts=[np.array(q,float) for q in a]
                for n in range(len(pts)-1):
                    e=pts[n+1] if n==len(pts)-2 else (pts[n]+pts[n+1])/2
                    for t in np.linspace(0,1,9)[1:]: r.append(tuple((1-t)**2*np.array(cur)+2*(1-t)*t*pts[n]+t*t*e))
                    cur=tuple(e)
            elif op in('closePath','endPath'): rings.append(r)
        for r in rings:
            pg=Polygon(r).buffer(0); pg=A.translate(pg,px+p.x_offset,p.y_offset)
            out=pg if out is None else out.symmetric_difference(pg) if out.contains(pg.representative_point()) else out.union(pg)
        px+=p.x_advance
    a,b,c,d=out.bounds; s=min((x1-x0)/(c-a),h/(d-b))
    return A.translate(A.scale(out,s,s,origin=((a+c)/2,(b+d)/2)),(x0+x1)/2-(a+c)/2,yc-(b+d)/2)

C={}
# 1 REBUNG
C['rebung']=dict(no='TRG-01',name='Rebung',A=52,B=40,DBL=18,W=145,rim=4.1,brow=6.2,browx=.8,gd=1.0,ye=14.6,he=12.5,eup=1.6,er=9,t=5,tt=4.2,mat='acetate',
 lens=superl(3.6,2.5,lambda x,y:(x*(1+.09*y),y+.07*x*(y>-.5)*(y+.5)/1.5)),bridges=[((13.0,17.0),(6.0,2.0),12)],cr=3.5)
C['rebung']['T']=temple([(0,7),(30,6.0),(60,4.3),(95,3.0),(120,3.4),(145,3.6)],[(0,-7),(30,-5.2),(60,-3.7),(95,-3.0),(120,-3.9),(145,-4.6)],2.7)
# 2 UKIR
C['ukir']=dict(no='TRG-02',name='Ukir',A=49,B=43,DBL=20,W=143,rim=3.9,brow=5.4,gd=1.0,ye=12.5,he=12,er=10,t=5,tt=4.2,mat='acetate',
 lens=superl(2.7,2.1,lambda x,y:(x*(1+.05*y),y-.10*max(0,abs(x)-.45)*(y>0)*1.2)),bridges=[((11.5,13.5),(4.6,3.2),13)],cr=2.6)
C['ukir']['T']=temple([(0,6.5),(14,8.6),(40,7.7),(68,4.6),(95,3.0),(120,3.5),(145,3.6)],[(0,-6.5),(14,-8.6),(40,-7.1),(68,-4.0),(95,-3.0),(120,-3.9),(145,-4.6)],2.7)
# 3 BANGAU (titanium)
def cat(x,y):
    w=max(0,y+.6)/1.6
    return (x*(1+.06*y), y+.30*max(-.8,x)*w-.05*x*x*(y<0))
C['bangau']=dict(no='TRG-03',name='Bangau',A=54,B=40,DBL=17,W=142,rim=2.3,brow=3.2,browx=.6,gd=.7,ye=15.2,he=6.5,eup=2.6,er=12,t=2.6,tt=1.6,mat='titanium',
 lens=superl(2.7,2.2,cat),bridges=[((10.6,12.2),(8.0,10.0),11.5),((3.6,2.0),(1.3,-1.0),11.5)],cr=1.6,**{'or':.6})
def bangau_T():
    # leher berlekuk S -> kepala -> paruh panjang yang menjadi gagang; jambul (okok) melengkung ke depan
    top=[(0,2.6),(5,2.1),(10,2.0),(15,4.2),(20,7.2),(25,7.6),(31,5.6),(38,3.5),(50,2.5),(70,1.9),(100,1.7),(145,1.7)]
    bot=[(0,-2.6),(5,-3.6),(11,-4.3),(17,-3.4),(23,-1.6),(30,-1.1),(38,-1.3),(50,-1.5),(70,-1.7),(100,-1.7),(145,-1.7)]
    p,ft,fb=temple(top,bot,1.5)
    # jambul dijadikan gelung tertutup: tiada hujung terbuka yang boleh tersangkut pada rambut/kulit
    K=curve([(22.5,6.4),(21.0,9.4),(16.6,10.5),(11.4,9.0),(8.2,5.6),(7.0,1.0)],90)
    crest=taper_stroke(K,2.9,1.5)
    p=big(close(unary_union([p,crest]),.5)); return big(opn(p,.45)),ft,fb
C['bangau']['T']=bangau_T()
# 4 PENYU
C['penyu']=dict(no='TRG-04',name='Penyu',A=48,B=44,DBL=21,W=142,rim=4.0,brow=5.0,gd=1.0,ye=10.5,he=11,er=9,t=5,tt=4.8,mat='acetate',
 lens=superl(2.15,2.0,lambda x,y:(x*(1-.16*max(0,-y)**2),y)),bridges=[((10.5,11.5),(3.6,2.4),13)],cr=3.2)
C['penyu']['T']=temple([(0,5.8),(18,7.2),(45,6.4),(80,4.4),(110,3.6),(135,2.4),(145,1.2)],[(0,-5.8),(18,-6.8),(45,-6.0),(80,-4.2),(110,-3.8),(135,-2.9),(145,-1.6)],1.4)
# 5 BATU
octo=Polygon([(-.55,1),(.62,1),(1.0,.52),(.98,-.22),(.52,-1),(-.46,-1),(-.96,-.28),(-1,.5)])
C['batu']=dict(no='TRG-05',name='Batu',A=50,B=41,DBL=20,W=146,rim=4.8,brow=6.4,gd=1.0,ye=12.2,he=14,er=5,t=6,tt=4.6,mat='acetate',
 lens=fit(octo,50,41).buffer(-3,Q).buffer(3,Q),bridges=[((12.5,15.5),(5.2,3.2),13)],cr=1.5,**{'or':.9})
C['batu']['T']=temple([(0,7.5),(66,7.0),(92,3.6),(120,3.8),(145,3.8)],[(0,-7.5),(66,-6.4),(92,-3.4),(120,-4.4),(145,-4.8)],1.6)

def build():
    R={}
    for k,c in C.items():
        f=front(c); tp,ft,fb=c['T']; eng=Polygon();prc=Polygon();rid=Polygon();fe=Polygon()
        engR=None
        if k=='rebung':
            eng=m_rebung(ft,fb)
            W=c['W']/2
            g=[]
            for i,(x,h) in enumerate([(W-3.2,8.0),(W-7.3,6.2),(W-10.6,4.6)]):   # tiga pucuk di hujung bingkai
                w=.5*h; y0=c['ye']+c['eup']-3.6
                T=Polygon([(x-w/2,y0),(x+w/2,y0),(x,y0+h)]); g.append(T.difference(T.buffer(-.5,join_style=2)))
            fe=unary_union(g); fe=unary_union([fe,mirror(fe)])
        if k=='ukir': prc=m_awanlarat(ft,fb)
        if k=='bangau':
            prc=Point(23.2,3.9).buffer(1.1,Q)
            e=[opn(Polygon([(30,1.9),(36,2.0),(44,1.55),(54,.75),(64,.25),(64,-.2),(54,-.05),(44,.45),(36,.9),(30,1.4)]).buffer(1.2,Q).buffer(-1.2,Q),.2)]                 # garis paruh
            for n,u in enumerate((3.4,6.6,9.8)):                             # jalur cat pada leher
                e.append(opn(Polygon([(u,-1.9-n*.2),(u+1.7,-1.9-n*.2),(u+3.0,1.0),(u+1.3,1.0)]),.3))
            eng=unary_union(e).intersection(tp.buffer(-.7))
        if k=='penyu':
            r=[]
            for s in (.62,0,-.62):
                us=np.linspace(6,128,160); m=[(ft(u)+fb(u))/2+s*(ft(u)-fb(u))/2 for u in us]
                w=.15+1.25*np.sin(np.pi*np.linspace(0,1,160))**.45
                r.append(Polygon([(u,y+q/2) for u,y,q in zip(us,m,w)]+[(u,y-q/2) for u,y,q in list(zip(us,m,w))[::-1]]))
            rid=unary_union(r)
            us=np.linspace(-9.5,9.5,60); w=.15+1.3*np.sin(np.pi*np.linspace(0,1,60))**.5
            yb=7.3+.006*us**2
            fe=Polygon([(u,y+q/2) for u,y,q in zip(us,yb,w)]+[(u,y-q/2) for u,y,q in list(zip(us,yb,w))[::-1]])
        if k=='batu':
            jw=m_jawi('\u062a\u0631\u06a0\u0762\u0627\u0646\u0648',9,42,.3,10.6)
            rows=unary_union([LineString([(44,y),(44+l,y)]).buffer(.35,cap_style=2) for y,l in ((3.6,22),(1.2,22),(-1.2,22),(-3.6,14))])  # empat muka batu
            eng=jw
            bx=eng.bounds; engR=A.scale(eng,-1,1,origin=((bx[0]+bx[2])/2,0)).union(rows); eng=eng.union(rows)
        R[k]=dict(c=c,f=f,temple=tp,eng=eng,engR=engR if engR is not None else eng,prc=prc,rid=rid,fe=fe)
    return R
if __name__=='__main__':
    R=build()
    def d(g): return ''.join('M'+'L'.join(f'{x:.2f},{-y:.2f}' for x,y in r.coords)+'Z' for p in polys(g) for r in [p.exterior,*p.interiors])
    o=[];y=32
    for k,r in R.items():
        f=r['f'];c=r['c']
        H=unary_union([f['ap'],mirror(f['ap'])]+f['bridge_holes'])
        o.append(f'<g transform="translate(80,{y})"><path d="{d(f["outer"].difference(H))}" fill="#456" fill-rule="evenodd"/><path d="{d(r["fe"])}" fill="#fb0"/></g><g transform="translate(165,{y-10})"><path fill-rule="evenodd" d="{d(r["temple"].difference(r["prc"]))}" fill="#456"/><path d="{d(r["eng"])}" fill="#fb0" fill-rule="evenodd"/><path d="{d(r["rid"])}" fill="#8cf"/><text y="25" font-size="5">{c["no"]} {c["name"]}</text></g>'); y+=60
    open('work/p.html','w').write(f'<body style="margin:0"><svg width="1600" viewBox="0 0 320 305">{"".join(o)}</svg>')
