"""Jana lukisan 1 point perspective dapur (anggaran dari foto, bukan ukuran sebenar)."""
import os, math
from playwright.sync_api import sync_playwright
OUT=os.path.dirname(os.path.abspath(__file__)); F=775; NEAR=60
H,TILE,TOP,SL,PL=3200,1800,900,100,100      # siling, jubin, meja, tebal slab, tapak
W,PI,PO,CD,LEN,LEG=4360,3370,3920,550,2315,120
class V:
    def __init__(s,n,box): s.n=n; s.box=box; s.o=[]
    def cam(s,p):
        x,h,d=p
        return (x-1737,1570-h,2850-d) if s.n==1 else (1090-d,1450-h,5525-x)
    def scr(s,c):
        cx,cy=(677,979) if s.n==1 else (709,987)
        return cx+F*c[0]/c[2],cy+F*c[1]/c[2]
    def p(s,*p): return s.scr(s.cam(p))
    def clip(s,pts,closed):
        c=[s.cam(p) for p in pts]; r=[]
        for i in range(len(c) if closed else len(c)-1):
            a,b=c[i],c[(i+1)%len(c)]
            if a[2]>=NEAR: r.append(a)
            if (a[2]>=NEAR)!=(b[2]>=NEAR):
                t=(NEAR-a[2])/(b[2]-a[2]); r.append(tuple(a[k]+t*(b[k]-a[k]) for k in range(3)))
        if not closed and c[-1][2]>=NEAR: r.append(c[-1])
        return ' '.join('%.1f,%.1f'%s.scr(q) for q in r)
    def poly(s,pts,fill='#fff',cls='m'): s.o.append(f'<polygon points="{s.clip(pts,1)}" fill="{fill}" class="{cls}"/>')
    def line(s,*pts,cls='m'): s.o.append(f'<polyline points="{s.clip(pts,0)}" fill="none" class="{cls}"/>')
    def text(s,x,y,t,a='middle',cls='t'): s.o.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" class="{cls}">{t}</text>')
    def dim(s,k,a,b,at=None):
        (x1,y1),(x2,y2)=s.p(*a),s.p(*b); mx,my=(x1+x2)/2,(y1+y2)/2
        L=math.hypot(x2-x1,y2-y1); nx,ny=-(y2-y1)/L*9,(x2-x1)/L*9
        s.o.append(f'<path d="M{x1} {y1}L{x2} {y2}M{x1-nx} {y1-ny}L{x1+nx} {y1+ny}M{x2-nx} {y2-ny}L{x2+nx} {y2+ny}" class="d"/>')
        bx,by=at or (mx,my)
        if at: s.o.append(f'<path d="M{mx} {my}L{bx} {by}" class="l"/><circle cx="{mx}" cy="{my}" r="4" fill="#0b5cad"/>')
        s.o.append(f'<rect x="{bx-72}" y="{by-23}" width="144" height="46" rx="4" fill="#fff" class="b"/><rect x="{bx-72}" y="{by-23}" width="36" height="46" rx="4" fill="#0b5cad"/><text x="{bx-54}" y="{by+9}" text-anchor="middle" class="k">{k}</text>')

def ring(d0,d1,x0,x1): return [(x0,H,d0),(x1,H,d0),(x1,H,d1),(x0,H,d1)]
TOPL=[(0,TOP,0),(PO,TOP,0),(PO,TOP,LEN),(PI,TOP,LEN),(PI,TOP,CD),(0,TOP,CD)]
def under(v):
    v.poly([(0,0,CD),(PI,0,CD),(PI,PL,CD),(0,PL,CD)])
    v.poly([(x,PL,d) for x,_,d in TOPL],'#f3f3f3','g')
    if v.n==1: v.poly([(PI,0,CD),(PI,0,LEN),(PI,PL,LEN),(PI,PL,CD)])
    v.line((3150,TOP-SL,300),(3150,PL,300),cls='pipe'); v.line((3150,TOP-SL,300),(3150,PL,300),cls='pipei')
def top(v):
    v.poly([(0,TOP-SL,CD),(PI,TOP-SL,CD),(PI,TOP,CD),(0,TOP,CD)])
    v.poly(TOPL)
    v.poly([(2700,TOP,120),(3200,TOP,120),(3200,TOP,470),(2700,TOP,470)],'#ddd')
    f=[(2950,TOP,60),(2950,TOP+330,60),(2950,TOP+370,100),(2950,TOP+370,220),(2950,TOP+290,250)]
    v.line(*f,cls='pipe'); v.line(*f,cls='pipei')
def mark(v,x,h):
    a,b=v.p(x,h,0); v.o.append(f'<circle cx="{a}" cy="{b}" r="10" fill="#fff" class="m"/><path d="M{a-15} {b}h30M{a} {b-15}v30" class="g"/>'); return a,b
def cornice(v):
    for e in (0,45): v.poly(ring(790+e,3425-e,600+e,4400-e),'none','g')
    for e in (0,30): v.poly(ring(1250+e,3000-e,1315+e,3745-e),'none','g')
def v1(dims):
    v=V(1,(-250,360,2000,1200))
    v.line((0,0,2800),(0,0,0),(W,0,0),(W,H,0),(0,H,0),(0,0,0)); v.line((0,H,0),(0,H,2800))
    v.line((W,H,0),(W,H,2800),cls='g')
    v.line((0,TILE,2800),(0,TILE,0),(W,TILE,0)); cornice(v)
    v.line((PO,0,0),(PO,TOP,0),cls='g'); under(v); top(v)
    v.poly([(PI,TOP-SL,CD),(PI,TOP-SL,LEN),(PI,TOP,LEN),(PI,TOP,CD)])
    a,b=mark(v,1020,2340); 
    if not dims: v.text(a+25,b-18,'Titik paip','start')
    a,b=mark(v,1660,1720); v.text(a+22,b+8,'Titik wayar','start')
    a,b=v.p(2950,TOP,CD); v.text(a-5,b+75,'Paip buang sinki','end')
    v.text(1580,800,'Ke ruang tamu')
    if dims:
        v.dim('A',(0,2950,0),(W,2950,0))
        v.dim('B',(0,0,650),(0,H,650),(-110,1010))
        v.dim('C',(3500,TOP,0),(3500,H,0))
        v.dim('D',(4100,TOP,0),(4100,TILE,0),(1480,1010))
        v.dim('E',(500,0,CD),(500,TOP,CD))
        v.dim('F',(0,1330,0),(2950,1330,0))
        v.dim('G',(0,0,620),(PI,0,620))
        v.dim('H',(0,2340,0),(1020,2340,0),(320,690))
        v.dim('J',(1020,TILE,0),(1020,2340,0),(610,840))
        v.dim('K',(0,1720,0),(1660,1720,0),(300,970))
        v.dim('L',(PI,PL,680),(PI,TOP-SL,680),(1560,1480))
    return v
def v2(dims):
    v=V(2,(-250,570,2000,1200))
    # dinding hujung + koridor
    v.line((-7000,0,5790),(1335,0,5790),cls='g'); v.line((-7000,H,5790),(1335,H,5790),cls='g')
    v.poly([(0,0,0),(0,0,4030),(0,H,4030),(0,H,0)])
    # poket peti sejuk
    v.poly([(1335,0,3910),(1500,0,3910),(1500,H,3910),(1335,H,3910)])
    v.poly([(1500,0,3910),(1500,0,4530),(1500,H,4530),(1500,H,3910)])
    v.poly([(1500,0,4530),(5400,0,4530),(5400,H,4530),(1500,H,4530)])
    v.poly([(1700,0,3670),(2520,0,3670),(2520,1855,3670),(1700,1855,3670)],'#fff','dash')
    v.poly([(2520,0,3670),(2520,0,4430),(2520,1855,4430),(2520,1855,3670)],'#fff','dash')
    a,b=v.p(2520,1855,4000); v.text(a,b-14,'Peti sejuk')
    # pintu
    v.poly([(0,0,2320),(0,0,3870),(0,2550,3870),(0,2550,2320)])
    v.poly([(0,0,2390),(0,0,3800),(0,2480,3800),(0,2480,2390)],'#f3f3f3','g')
    # dinding sinki dan bucu
    v.line((0,0,0),(W,0,0),(W,H,0),(0,H,0)); v.line((0,TILE,2320),(0,TILE,0),(W,TILE,0),(W,TILE,-3000)); v.line((W,0,0),(W,0,-3000))
    cornice(v); under(v)
    v.poly([(PI,PL,LEN-LEG),(PO,PL,LEN-LEG),(PO,TOP-SL,LEN-LEG),(PI,TOP-SL,LEN-LEG)],'#e9e9e9')
    top(v)
    v.line((PO,PL,0),(PO,TOP-SL,0),cls='g')
    v.poly([(PO,TOP-SL,0),(PO,TOP-SL,LEN),(PO,TOP,LEN),(PO,TOP,0)])
    v.poly([(PO,0,LEN-LEG),(PO,0,LEN),(PO,TOP-SL,LEN),(PO,TOP-SL,LEN-LEG)])
    v.poly([(PO,0,0),(PO,0,LEN-LEG),(PO,PL,LEN-LEG),(PO,PL,0)])
    a,b=mark(v,1020,2340); v.text(a+22,b-12,'Titik paip','start')
    a,b=mark(v,1660,1720); v.text(a+22,b+22,'Titik wayar','start')
    a,b=v.p(0,1250,3095); v.text(a,b,'Pintu')
    if dims:
        v.dim('M',(PO,TOP-SL/2,0),(PO,TOP-SL/2,LEN),(620,1265))
        v.dim('N',(PI,TOP,1900),(PO,TOP,1900),(60,1200))
        v.dim('P',(PO,0,LEN+90),(PO,TOP,LEN+90),(-80,1480))
        v.dim('Q',(PO,320,0),(PO,320,LEN-LEG))
        v.dim('R',(PO,PL,650),(PO,TOP-SL,650),(740,1400))
        v.dim('S',(PO,0,1300),(PO,PL,1300),(620,1728))
        v.dim('T',(0,2700,2320),(0,2700,0),(700,680))
        v.dim('U',(0,2700,3870),(0,2700,2320),(420,680))
        v.dim('V',(0,0,2200),(0,2550,2200),(660,890))
        v.dim('W',(PO,1250,0),(W,1250,0),(1560,1100))
        v.dim('X',(1660,TOP,0),(1660,TOP,CD),(660,1100))
        v.dim('Y',(0,1990,0),(W,1990,0))
    return v
CSS='''@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Arial,"Liberation Sans",sans-serif;color:#111}
.pg{width:297mm;height:209.5mm;padding:7mm 9mm;break-after:page;overflow:hidden;background:#fff}.h{display:flex;justify-content:space-between;align-items:end;height:10mm;font-size:9.5pt}.h b{font-size:14pt}
svg{display:block;border:.3mm solid #111}.m{stroke:#111;stroke-width:3;stroke-linejoin:round}.g{stroke:#999;stroke-width:1.6}.dash{stroke:#888;stroke-width:2;stroke-dasharray:10 7}
.pipe{stroke:#111;stroke-width:15}.pipei{stroke:#fff;stroke-width:10}.t{font-size:21px;fill:#444;paint-order:stroke;stroke:#fff;stroke-width:5}
.d{stroke:#0b5cad;stroke-width:2.6;fill:none}.l{stroke:#0b5cad;stroke-width:1.4;stroke-dasharray:5 4}.b{stroke:#0b5cad;stroke-width:2}.k{font-size:27px;font-weight:bold;fill:#fff}
.lg{margin-top:2mm;font-size:8pt;line-height:1.45;columns:3;column-gap:6mm}.lg b{color:#0b5cad}'''
L1=dict(A='Lebar dinding: atas _______ tengah _______ bawah _______',B='Lantai ke siling: kiri _______ tengah _______ kanan _______',C='Atas meja ke siling',D='Atas meja ke atas jubin',E='Lantai ke atas meja',F='Dinding kiri ke tengah sinki',G='Dinding kiri ke tepi dalam meja L',H='Dinding kiri ke titik paip',J='Atas jubin ke titik paip',K='Dinding kiri ke titik wayar',L='Tinggi ruang bawah meja (tapak ke bawah slab)')
L2=dict(M='Panjang meja L',N='Lebar (dalam) meja L',P='Lantai ke atas meja L',Q='Lebar bukaan bawah meja L',R='Tinggi bukaan bawah meja L',S='Tinggi tapak',T='Dinding sinki ke bingkai pintu',U='Lebar pintu luar bingkai',V='Tinggi pintu luar bingkai',W='Meja L ke bucu dinding',X='Dalam meja sinki',Y='Panjang dinding sinki (semak dengan A)')
def page(fn,dims,title,lg):
    v=fn(dims); x,y,w,h=v.box
    leg='<div class="lg">'+''.join(f'<div><b>{k}</b> {t}</div>' for k,t in lg.items())+'</div>' if dims else ''
    wd=279; ht=wd*h/w
    return f'<div class="pg"><div class="h"><b>{title}</b><span>Tarikh: ____________ &nbsp; Diukur oleh: __________________ &nbsp; Unit: mm &nbsp; <b style="font-size:9.5pt">BUKAN IKUT SKALA</b></span></div><svg style="margin-top:1.5mm" viewBox="{x} {y} {w} {h}" width="{wd}mm" height="{ht:.1f}mm">{"".join(v.o)}</svg>{leg}</div>'
S='VIEW 1: Dinding sinki'; T='VIEW 2: Meja L dari ruang tamu'
# ruang petunjuk: potong sedikit tinggi lukisan bertanda
html=f'<meta charset=utf-8><style>{CSS}</style>'+page(v1,1,S,L1)+page(v2,1,T,L2)+page(v1,0,S,{})+page(v2,0,T,{})
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None); g=b.new_page(viewport=dict(width=1123,height=794),device_scale_factor=2.5); g.set_content(html)
    g.pdf(path=f'{OUT}/dapur-1-point-perspective.pdf',prefer_css_page_size=True,print_background=True)
    for e,n in zip(g.query_selector_all('.pg'),['view-1-ukuran','view-2-ukuran','view-1-kosong','view-2-kosong']): e.screenshot(path=f'{OUT}/{n}.png')
    b.close()
