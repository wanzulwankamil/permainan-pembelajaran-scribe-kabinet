"""Rev D: garis kening terus ke engsel tinggi, sisi menyerong, motif kecil"""
import math,json,numpy as np
import geom as G
from geom import *
C={}
def thin(h0,h1,tip,drop=.6):
    return temple([(0,h0/2),(35,h0/2*.9),(70,h1/2*1.08),(95,h1/2),(122,tip/2-.1),(145,tip/2)],[(0,-h0/2),(35,-h0/2*.9),(70,-h1/2*1.08),(95,-h1/2),(122,-tip/2-drop*.6),(145,-tip/2-drop)],min(h1/2-.1,2.2))

KOTAK=[(-.80,.70),(-.42,.925),(.15,1.0),(.66,.915),(.95,.66),(.98,.15),(.88,-.45),(.60,-.85),(.05,-1.0),(-.48,-.905),(-.80,-.60),(-.94,0),(-.95,.38)]
RENDAH=[(-.84,.66),(-.48,.91),(.10,1.0),(.66,.90),(.96,.60),(.97,.08),(.84,-.50),(.54,-.87),(.0,-1.0),(-.50,-.90),(-.82,-.56),(-.97,0),(-.96,.36)]
BUJUR=[(-.97,.12),(-.80,.60),(-.36,.93),(.14,1.0),(.62,.82),(.93,.42),(.95,.02),(.74,-.50),(.30,-.90),(-.18,-.99),(-.64,-.72),(-.92,-.28)]
BUJUR2=[(-.96,.14),(-.82,.62),(-.40,.95),(.16,1.0),(.66,.86),(.95,.48),(.95,.0),(.76,-.54),(.32,-.93),(-.20,-.99),(-.66,-.74),(-.91,-.30)]
def front(c):
    a,b,d=c['A'],c['B'],c['DBL']; cx=(a+d)/2; W=c['W']/2
    L=A.translate(fit(fourier(smooth_closed([(x*a,y*b) for x,y in c['pts']],900),c['K']),a,b),cx,0)
    rb,rt=c['rim'],c['brow']; B0=L.buffer(rb,Q)
    R=unary_union([B0]+[A.translate(B0,.3*k/12,(rt-rb)*k/12) for k in range(1,13)])
    ye,h=c['ye'],c['he']/2
    ep=Polygon([(W-7,ye+h),(W,ye+h),(W-.7,ye-h),(W-7,ye-h)])
    hull=unary_union([R,ep]).convex_hull
    U=unary_union([R,ep]); xc,yc=max(R.exterior.coords,key=lambda p:p[1]); ss=np.linspace(0,1,60); up=Polygon([(xc,ye)]+[(xc+(W-xc)*q,yc-(yc-ye-h)*q**2.1) for q in ss]+[(W,ye)])          # garis atas: lurus dari kening ke engsel
    lo=(hull if c['er']>200 else close(unary_union([U,up]),c['er'])).intersection(box(cx+5,-60,200,ye+.1)) # sisi: serong lembut
    half=unary_union([U,up,lo]).buffer(.01)
    S=unary_union([half,mirror(half)]); (top,bot,hw)=c['bridge']
    t=curve([(-hw,top[1]),(0,top[0]),(hw,top[1])]); bb=curve([(-hw,bot[1]),(0,bot[0]),(hw,bot[1])])
    S=S.union(Polygon(list(map(tuple,t))+list(map(tuple,bb[::-1]))).buffer(0)).buffer(.01)
    S=unary_union([S,close(S,c['crt']).intersection(box(-d,top[0]-1,d,99))]); S=close(S,c['crb'])
    S=opn(S,1.5); outer=big(S); r=outer.intersection(box(0,-99,200,99)); outer=big(unary_union([r.buffer(1e-4),mirror(r).buffer(1e-4)]))
    return dict(outer=Polygon(outer.exterior),bridge_holes=[Polygon(q) for q in outer.interiors if Polygon(q).area>1],lens=L,ap=L.buffer(-.8,Q),cx=cx)
def M(no,name,A,B,DBL,W,pts,rim,brow,ye,he,er,bridge,T,K=8,crt=15,crb=6.3,t=4.4,tt=3.6): return dict(no=no,name=name,A=A,B=B,DBL=DBL,W=W,pts=pts,rim=rim,brow=brow,ye=ye,he=he,er=er,bridge=bridge,T=T,K=K,crt=crt,crb=crb,t=t,tt=tt,mat='acetate')
RENDAH=[(-.88,.73),(-.52,.94),(.10,1.0),(.70,.93),(.98,.67),(.97,.08),(.85,-.52),(.56,-.86),(.0,-1.0),(-.52,-.885),(-.83,-.58),(-.96,0),(-.96,.38)]
BUJUR=[(-.97,.10),(-.82,.58),(-.38,.92),(.14,1.0),(.62,.83),(.94,.43),(.96,.02),(.78,-.50),(.36,-.90),(-.14,-1.0),(-.62,-.78),(-.91,-.32)]
C['songket']=M('TRG-W1','Songket',51,33,20,141,BUJUR,2.7,3.4,9.6,8.2,300,((8.4,10.0),(3.0,.8),11),thin(9.4,5.0,5.4,.4),K=5,t=4.4,tt=3.8)
C['batu']=M('TRG-M1','Batu Bersurat',53,37,19,147,RENDAH,2.8,3.7,15.6,8.4,40,((11.4,12.8),(5.4,3.0),10.5),thin(9.6,5.2,5.6,.4),K=9,t=4.6,tt=4.0)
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
def pucuk(u,b,w,h,lw=.46,gap=.42):
    """pucuk rebung berlapis: garis luar + teras penuh"""
    T=Polygon([(u-w/2,b),(u+w/2,b),(u,b+h)]); r=[T.difference(T.buffer(-lw,join_style=2))]; c=T.buffer(-lw-gap,join_style=2)
    if c.area>.12: r.append(c)
    return unary_union(r)
def wajik(u,v,a,b): return Polygon([(u-a,v),(u,v+b),(u+a,v),(u,v-b)])
def build():
    R={}
    for k,c in C.items():
        f=front(c);tp,ft,fb=c['T'];E=Polygon();engR=None; W=c['W']/2; px=W-4.9; py=c['ye']
        two=lambda g: unary_union([g,mirror(g)])
        if k=='songket':
            g=[];u=6.2; lo=lambda u:fb(u)+1.05; hi=lambda u:ft(u)-1.05; U1=66
            n=0
            while u<U1-4:
                h=(hi(u)-lo(u)-1.5)*(1-.18*(u-6)/60); w=.74*h; g.append(pucuk(u+w/2,lo(u+w/2)+.85,w,h)); um=u+w+.25
                s=.155*h; 
                if u+w<U1-5: g.append(wajik(um,hi(um)-.75-s*1.25,s,s*1.3))
                u+=w+.5; n+=1
            ue=u-.5
            for F,s in ((lo,1),(hi,-1)):
                us=np.linspace(6.2,ue,60); g.append(Polygon([(x,F(x)) for x in us]+[(x,F(x)+s*.36) for x in us[::-1]]))
            x=ue+2.0
            for s in (1.0,.8,.6): g.append(wajik(x,(lo(x)+hi(x))/2,.9*s,1.25*s)); x+=2.9
            E=unary_union(g); print('pucuk',n,'tamat',round(x,1)); fe=two(pucuk(px,py-2.1,3.1,4.3,.42,.36))
        else:
            E=m_jawi('\u062a\u0631\u06a0\u0762'+'\u0640'*18+'\u0627\u0646\u0648',7,24,0,6.6); bx=E.bounds
            s=6.3/(bx[3]-bx[1]); E=A.scale(E,s,s,origin=(0,0)); bx=E.bounds; E=A.translate(E,7.5-bx[0],-(bx[1]+bx[3])/2-.1); bx=E.bounds
            print('jawi',[round(v,2) for v in bx]); engR=A.scale(E,-1,1,origin=((bx[0]+bx[2])/2,0))
            x=bx[2]+3.2; ek=[]
            for s in (1.0,.8,.6): ek.append(wajik(x,(ft(x)+fb(x))/2,.95*s,1.3*s)); x+=3.1
            E=unary_union([E]+ek); engR=unary_union([engR]+ek)
            fe=two(unary_union([wajik(px+u,py+v,.85,.85) for u,v in ((-1.1,-.8),(1.1,-.8),(0,.95))]))
        assert E.within(tp.buffer(-.3)),k
        R[k]=dict(c=c,f=f,temple=tp,eng=E,engR=engR if engR is not None else E,prc=Polygon(),rid=Polygon(),fe=fe,emb=Polygon())
    return R
if __name__=='__main__':
    R=build()
    def d(g): return ''.join('M'+'L'.join(f'{x:.2f},{-y:.2f}' for x,y in r.coords)+'Z' for p in polys(g) for r in [p.exterior,*p.interiors])
    o=[];y=30
    for k,r in R.items():
        f=r['f'];H=unary_union([f['ap'],mirror(f['ap'])]+f['bridge_holes'])
        o.append(f'<g transform="translate(78,{y})"><path d="{d(f["outer"].difference(H))}" fill="#433" fill-rule="evenodd"/><path d="{d(r["fe"])}" fill="#fb0"/></g><g transform="translate(160,{y-8})"><path fill-rule="evenodd" d="{d(r["temple"].difference(r["prc"]))}" fill="#433"/><path d="{d(r["eng"])}{d(r["emb"])}" fill="#fb0" fill-rule="evenodd"/><path d="{d(r["rid"])}" fill="#8cf"/></g>'); y+=52
    open('work/pd.html','w').write(f'<body style="margin:0"><svg width="1600" viewBox="0 0 310 110">{"".join(o)}</svg>')
    # data untuk render
    src=open('work/dump.py').read().replace('import geom\n','import geomd as geom\n').replace("geo.json","geod.json").replace("O[k]=dict(","O[k]=dict(emb=g(r['emb']),"); exec(compile(src,'dumpb','exec'),{'__name__':'x'})
