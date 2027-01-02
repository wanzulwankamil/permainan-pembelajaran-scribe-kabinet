"""Rev B: bentuk klasik, rim nipis, motif kecil"""
import math,json,numpy as np
import geom as G
from geom import *
C={}
def thin(h0,h1,tip,drop=.6):
    return temple([(0,h0/2),(35,h0/2*.9),(70,h1/2*1.08),(95,h1/2),(122,tip/2-.1),(145,tip/2)],[(0,-h0/2),(35,-h0/2*.9),(70,-h1/2*1.08),(95,-h1/2),(122,-tip/2-drop*.6),(145,-tip/2-drop)],min(h1/2-.1,2.2))
C['rebung']=dict(no='TRG-01',name='Rebung',A=48,B=39,DBL=23,W=139,rim=3.1,brow=4.5,browx=.5,gd=.8,ye=13.6,zy=13.6,he=8.6,eup=.5,er=24,t=4.4,tt=3.8,mat='acetate',cr=3.6,
 lens=superl(2.75,2.3,lambda x,y:(x*(1+.07*y),y+.05*x*(y>-.5)*(y+.5)/1.5)),bridges=[((10.6,13.0),(5.6,3.4),13)],T=thin(9.0,5.4,6.6))
C['ukir']=dict(no='TRG-02',name='Ukir',A=51,B=43,DBL=19,W=141,rim=2.3,brow=3.0,gd=.8,ye=13.4,zy=13.4,he=7.4,er=26,t=4.0,tt=3.8,mat='acetate',cr=3.4,
 lens=superl(2.7,2.2,lambda x,y:(x*(1+.05*y),y)),bridges=[((9.6,11.6),(5.8,4.0),12)],T=thin(8.4,5.2,6.2))
C['bangau']=dict(no='TRG-03',name='Bangau',A=50,B=36,DBL=21,W=136,rim=1.15,brow=1.35,gd=.45,ye=8.4,zy=8.4,he=3.6,er=14,el=3,t=1.9,tt=1.3,mat='titanium',cr=1.6,**{'or':.45},
 lens=superl(2.2,2.1,lambda x,y:(x*(1+.03*y),y+.03*x*(y>0)*y)),bridges=[((8.0,6.6),(6.0,4.4),13)],
 T=temple([(0,1.7),(4.5,1.15),(8.5,2.2),(12,3.6),(15.5,3.6),(20.5,2.1),(30,1.45),(60,1.2),(145,1.2)],[(0,-1.7),(4.5,-2.2),(8.5,-1.8),(13,-.9),(20,-1.05),(30,-1.1),(60,-1.2),(145,-1.2)],1.0))
C['penyu']=dict(no='TRG-04',name='Penyu',A=47,B=42,DBL=22,W=137,rim=2.8,brow=3.6,gd=.8,ye=12.4,zy=12.4,he=8.0,er=26,t=4.4,tt=3.8,mat='acetate',cr=3.4,
 lens=superl(2.3,2.05,lambda x,y:(x*(1+.03*y-.05*max(0,-y)**2),y)),bridges=[((9.8,11.6),(5.2,3.6),13)],T=thin(8.8,5.2,5.6,.3))
C['batu']=dict(no='TRG-05',name='Batu',A=51,B=38,DBL=19,W=141,rim=3.0,brow=4.8,browx=.5,gd=.8,ye=14.0,zy=14.0,he=9.2,eup=.3,er=20,t=4.8,tt=4.0,mat='acetate',cr=2.6,
 lens=superl(3.5,3.0,lambda x,y:(x*(1+.07*y),y+.035*x*(y>-.5)*(y+.5))),bridges=[((10.4,13.4),(5.2,2.8),12)],T=thin(9.6,5.8,6.6))
def tri(u,b,w,h): return Polygon([(u-w/2,b),(u+w/2,b),(u,b+h)])
def sulur(u0,u1,amp,lam):
    us=np.linspace(u0,u1,500); en=lambda u:np.clip((u-u0)/5,0,1)*np.clip((u1-u)/16,.0,1)**.6
    y=amp*en(us)*np.sin(2*np.pi*(us-u0)/lam); g=[taper_stroke(np.c_[us,y],.62,.5)]
    k=0
    while u0+(k+.25)*lam/1<u1-4 and k<40:
        for q,s in ((.25,1),(.75,-1)):
            u=u0+(k+q)*lam; 
            if u>u1-4: break
            e=float(en(u)); a=amp*e
            # sulur kecil berpusar ke dalam lengkung
            th=np.linspace(0,1.45*math.pi,40); rr=a*.78*(1-.62*th/th[-1]); cx,cy=u+.1*lam,-s*a*.28
            sp=np.c_[cx+rr*np.cos(math.pi*s*.5+s*.9-s*th),cy+rr*np.sin(math.pi*s*.5+s*.9-s*th)]
            j=u-.13*lam; st=(j,amp*e*math.sin(2*math.pi*(j-u0)/lam))
            g.append(taper_stroke(np.r_[[st],sp],.46,.34)); g.append(Point(sp[-1]).buffer(.30*a*.8,Q))
            g.append(leaf(u+.02*lam,s*a*.9,1.5*a,.72*a,(28 if s>0 else -28),curl=s*-.2))
        k+=1
    return unary_union(g)
def build():
    R={}
    for k,c in C.items():
        f=front(c);tp,ft,fb=c['T'];eng=Polygon();prc=Polygon();rid=Polygon();fe=Polygon();emb=Polygon();engR=None
        if k=='rebung':
            g=[];u=9.0
            for h in (4.6,4.0,3.5,3.05,2.65):
                w=.70*h; T=tri(u+w/2,-h/2+.0-(4.6-h)*.0-.1,w,h); T=A.translate(T,0,-(4.6-h)/2*.55)
                r=T.difference(T.buffer(-.42,join_style=2)); core=T.buffer(-.80,join_style=2); g+= [r]+([core] if core.area>.1 else []); u+=w+.55
            eng=unary_union(g)
        if k=='ukir': emb=Polygon()
        if k=='ukir': eng=sulur(8,41,1.75,8.6)
        if k=='bangau':
            prc=Point(13.3,1.9).buffer(.5,Q)
            eng=opn(Polygon([(17.5,.35),(22,.35),(30,.15),(42,-.2),(42,-.45),(30,-.35),(22,-.3),(17.5,-.25)]).buffer(.05),.1)
        if k=='penyu':
            r=[]
            for s in (.52,0,-.52):
                us=np.linspace(8,112,160); m=[(ft(u)+fb(u))/2+s*(ft(u)-fb(u))/2*(1-.35*(u-8)/104) for u in us]; w=.1+.75*np.sin(np.pi*np.linspace(0,1,160))**.4
                r.append(Polygon([(u,y+q/2) for u,y,q in zip(us,m,w)]+[(u,y-q/2) for u,y,q in list(zip(us,m,w))[::-1]]))
            rid=unary_union(r); us=np.linspace(-7,7,60); w=.1+.8*np.sin(np.pi*np.linspace(0,1,60))**.5; yb=7.1+.008*us**2
            fe=Polygon([(u,y+q/2) for u,y,q in zip(us,yb,w)]+[(u,y-q/2) for u,y,q in list(zip(us,yb,w))[::-1]])
        if k=='batu':
            eng=m_jawi('\u062a\u0631\u06a0\u0762\u0627\u0646\u0648',9,24,0,4.9); bx=eng.bounds; engR=A.scale(eng,-1,1,origin=((bx[0]+bx[2])/2,0))
        R[k]=dict(c=c,f=f,temple=tp,eng=eng,engR=engR if engR is not None else eng,prc=prc,rid=rid,fe=fe,emb=emb)
    return R
if __name__=='__main__':
    R=build()
    def d(g): return ''.join('M'+'L'.join(f'{x:.2f},{-y:.2f}' for x,y in r.coords)+'Z' for p in polys(g) for r in [p.exterior,*p.interiors])
    o=[];y=30
    for k,r in R.items():
        f=r['f'];H=unary_union([f['ap'],mirror(f['ap'])]+f['bridge_holes'])
        o.append(f'<g transform="translate(78,{y})"><path d="{d(f["outer"].difference(H))}" fill="#433" fill-rule="evenodd"/><path d="{d(r["fe"])}" fill="#fb0"/></g><g transform="translate(160,{y-8})"><path fill-rule="evenodd" d="{d(r["temple"].difference(r["prc"]))}" fill="#433"/><path d="{d(r["eng"])}{d(r["emb"])}" fill="#fb0" fill-rule="evenodd"/><path d="{d(r["rid"])}" fill="#8cf"/></g>'); y+=52
    open('work/p.html','w').write(f'<body style="margin:0"><svg width="1600" viewBox="0 0 310 262">{"".join(o)}</svg>')
    # data untuk render
    src=open('work/dump.py').read().replace('import geom\n','import geomb as geom\n').replace("geo.json","geob.json").replace("O[k]=dict(","O[k]=dict(emb=g(r['emb']),"); exec(compile(src,'dumpb','exec'),{'__name__':'x'})
