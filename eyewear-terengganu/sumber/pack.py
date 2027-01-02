import sys,json,math,os,base64,numpy as np; sys.path.insert(0,'work'); import geom
from shapely.geometry import box,Polygon,LineString
from shapely.ops import unary_union
from shapely import affinity as A
R=geom.build(); REP={k:json.load(open(f'work/rep_{k}.json')) for k in R}
def d(g,nd=3): return ''.join('M'+'L'.join(f'{x:.{nd}f},{-y:.{nd}f}' for x,y in r.coords[:-1])+'Z' for p in geom.polys(g) for r in [p.exterior,*p.interiors])
def path(g,st): return f'<path fill-rule="evenodd" d="{d(g)}" style="{st}"/>'
K='fill:none;stroke:#111;stroke-width:.25'; TH='fill:none;stroke:#111;stroke-width:.13'; DSH='fill:none;stroke:#1b4fd0;stroke-width:.18;stroke-dasharray:1.6 .8'; CL='stroke:#c22;stroke-width:.1;stroke-dasharray:4 1 .6 1;fill:none'; HF='fill:#d99a1c;stroke:none'
def T(x,y,s,sz=2.6,an='middle',ex=''): return f'<text x="{x:.2f}" y="{y:.2f}" font-size="{sz}" text-anchor="{an}" {ex}>{s}</text>'
def arr(x,y,a): return f'<path transform="translate({x:.2f},{y:.2f}) rotate({a})" d="M0,0L-1.8,.45L-1.8,-.45Z" fill="#111"/>'
def engr(g,k,win=None):
    ps=sorted(geom.polys(g),key=lambda p:p.bounds[0])
    if k!='bangau': return path(g,HF)
    return ''.join(path(p,f'fill:{f}') for p,f in zip(ps,('#d21f2b','#f4b81c','#0d6e63','#d21f2b')))
def A_engr(e,k,fl):
    if k!='bangau': return path(fl(e),HF)
    return ''.join(path(fl(p),f'fill:{f}') for p,f in zip(sorted(geom.polys(e),key=lambda p:p.bounds[0]),('#d21f2b','#f4b81c','#0d6e63','#d21f2b')))
def dh(x0,x1,y,y0,y1,s):  # ukuran mendatar (koordinat SVG)
    o=f'<path style="{TH}" d="M{x0},{y0}V{y+(1 if y>y0 else -1)}M{x1},{y1}V{y+(1 if y>y1 else -1)}M{x0},{y}H{x1}"/>'
    if x1-x0>7: o+=arr(x0,y,180)+arr(x1,y,0)+T((x0+x1)/2,y-.9,s)
    else: o+=T(x1+1.5,y+.9,s,an='start')
    return o
def dv(y0,y1,x,x0,x1,s):
    sg=1 if x>x0 else -1
    return f'<path style="{TH}" d="M{x0},{y0}H{x+sg}M{x1},{y1}H{x+sg}M{x},{y0}V{y1}"/>'+arr(x,y0,-90)+arr(x,y1,90)+f'<text transform="translate({x-.9},{(y0+y1)/2}) rotate(-90)" font-size="2.6" text-anchor="middle">{s}</text>'
def front_svg(k,dim=True):
    r=R[k];f=r['f'];c=r['c'];p=REP[k]; M=geom.mirror; o=''
    o+=path(f['outer'],K)
    for h in f['bridge_holes']: o+=path(h,K)
    for a,l in ((f['ap'],f['lens']),(M(f['ap']),M(f['lens']))): o+=path(a,K)+path(l,DSH)
    if geom.polys(r['fe']): o+=path(r['fe'],HF if k!='penyu' else 'fill:#9cc4d8;stroke:#111;stroke-width:.1')
    x0,y0,x1,y1=f['outer'].bounds; lx0,ly0,lx1,ly1=f['lens'].bounds
    o+=f'<path style="{CL}" d="M0,{-y1-4}V{-y0+4}M{-x1-4},0H{x1+4}"/>'
    if dim:
        o+=dh(x0,x1,-y0+13,-c['ye'],-c['ye'],f'{p["W"]:.0f} ±0.5')+dh(lx0,lx1,-y0+6,0,0,f'A {c["A"]}')+dh(-lx1,-lx0,-y0+6,0,0,f'A {c["A"]}')+dh(-lx0,lx0,-y1-5,0,0,f'DBL {c["DBL"]}')
        o+=dv(-ly1,-ly0,x1+7,f['cx'],f['cx'],f'B {c["B"]}')+dv(-y1,-y0,-x1-7,-f['cx'],-f['cx'],f'{p["H"]:.1f}')
        o+=dv(-c['ye']-c.get('eup',0)-c['he']/2,-c['ye']-c.get('eup',0)+c['he']/2,x1+15,x1,x1,f'{c["he"]}')
    return o
def temple_svg(k,side='L',dim=True):
    r=R[k];c=r['c'];tp=r['temple']; fl=(lambda g:g) if side=='L' else (lambda g:A.translate(A.scale(g,-1,1,origin=(0,0)),145,0)); e=r['eng'] if side=='L' else r['engR']
    o=path(fl(tp),K)
    if geom.polys(r['prc']): o+=path(fl(r['prc']),'fill:#fff;stroke:#111;stroke-width:.25')
    if geom.polys(e): o+=A_engr(e,k,fl)
    if geom.polys(r['rid']): o+=path(fl(r['rid']),'fill:#9cc4d8;stroke:#111;stroke-width:.1')
    if dim:
        X=lambda u:u if side=='L' else 145-u
        x0,y0,x1,y1=tp.bounds
        o+=f'<path style="{CL}" d="M{X(100)},{-y1-2}V{-y0+3}"/>'+(T(X(100),-y1-2.8,'bend line / garis lentur u=100',2.1) if side=='L' else '')
        if side=='L':
            o+=dh(0,145,-y0+9,0,0,'145 ±1.0 (developed / leper)')+dv(-y1,-y0,-6,(r['prc'].centroid.x if 0 else 15),15,f'{y1-y0:.1f}')
            w=tp.intersection(box(94.9,-20,95.1,20)).bounds; o+=f'<path style="{TH}" d="M95,{-w[1]}L98,{-w[1]+4}H99"/>'+T(99.6,-w[1]+4.9,f'{w[3]-w[1]:.1f} high at u=95',2.2,'start')
    return o
def side_svg(k):
    """pandangan sisi terpasang: panto 8, lentur 42"""
    r=R[k];c=r['c'];f=r['f'];t=c['t']; RR=26;TT=math.radians(42);u0=100;pt=math.radians(8); yh=c['ye']+c.get('eup',0)*.5
    def fn(u,v):
        if u<=u0: U,V=u,v
        else:
            s=u-u0
            if s<RR*TT: th=s/RR;U=u0+RR*math.sin(th);V=-RR*(1-math.cos(th))
            else: th=TT;U=u0+RR*math.sin(TT)+(s-RR*TT)*math.cos(TT);V=-RR*(1-math.cos(TT))-(s-RR*TT)*math.sin(TT)
            U+=v*math.sin(th);V+=v*math.cos(th)
        return (t+U*math.cos(pt)+V*math.sin(pt), yh+V*math.cos(pt)-U*math.sin(pt))
    def mp(g): return unary_union([Polygon([fn(*q) for q in p.segmentize(1).exterior.coords],[[fn(*q) for q in i.coords] for i in p.segmentize(1).interiors]) for p in geom.polys(g)])
    y0,y1=f['outer'].bounds[1],f['outer'].bounds[3]; g=mp(r['temple'])
    o=path(box(0,y0,t,y1),K)+path(g,K)
    for q,s in ((r['prc'],K),(r['eng'],HF),(r['rid'],'fill:#9cc4d8')):
        if geom.polys(q): o+=path(mp(q),s)
    b=g.bounds; ex=fn(145,0)
    o+=f'<path style="{TH}" d="M{t},{-yh}H70"/>'+T(66,-yh-1.2,'8° ±1° pantoscopic',2.4)
    o+=dh(t,b[2],-min(y0,b[1])+6,-yh,-ex[1],f'{b[2]-t:.0f}')
    o+=dv(-yh,-b[1],b[2]+6,t,b[2]-6,f'drop {yh-b[1]:.0f}')
    return o,(0,min(y0,b[1]),b[2],max(y1,b[3]))
def groove_svg(k):
    c=R[k]['c'];t=c['t'];g=c['gd'];zc=2.0 if t>4 else t/2;s=5; w=5
    P=[(0,0),(w,0),(w,zc-g),(w-g,zc),(w,zc+g),(w,t),(0,t)]
    o=f'<path d="M{"L".join(f"{x*s},{y*s}" for x,y in P)}Z" fill="#eee" stroke="#111" stroke-width=".25"/>'
    o+=dv(0,t*s,-4,0,0,f'{t}')+dv(0,zc*s,w*s+5,w*s,(w-g)*s,f'{zc:.1f}')+T(w*s+8,t*s-1,f'V 90°, depth {g}',2.4,'start')+T(0,-3,'FRONT face / muka depan',2.2,'start')
    return o
CMF={
'rebung':dict(fin='High gloss, tumble-polished / kilat penuh',dec='Laser/CNC engrave 0.35 mm, 18K-tone gold paint fill, wiped flush + clear coat on fill',core='1.3 mm nickel-silver or stainless core wire, centred (clear of 0.35 mm engraving)',hinge='5-barrel riveted or heat-sunk, 180°, width 4.5 mm',sheet='6 mm cellulose acetate sheet → 5.0 mm front; 4.2 mm temple',col=[('C1','Merah manggis + emas','#7b0a37','#d9a63a'),('C2','Hitam malam + emas','#16130f','#d9a63a'),('C3','Hijau zamrud + emas','#0c4a3c','#d9a63a')],note='Smallest gold line 0.55 mm. Keep triangles sharp: R ≤0.1 mm.'),
'ukir':dict(fin='Satin 60 %, brushed along the grain / satin ikut ira',dec='Through-cut (tebuk tembus): CNC or laser, then hand-deburr + tumble. Min web 1.1 mm, min inside R 0.4 mm',core='NO core wire through the pierced zone (u 12–68). Coreless temple, or core inserted from tip and ending at u ≥ 72',hinge='5-barrel riveted, 180°, width 4.5 mm',sheet='6 mm wood-effect laminated acetate, grain horizontal; 4.2 mm temple',col=[('C1','Cengal','#8a4b22','#4a210c'),('C2','Madu','#c98a3e','#7c4a18'),('C3','Arang','#2b2521','#57483d')],note='Check edge comfort of openings on skin side: break edges R0.3 mm.'),
'bangau':dict(fin='IP champagne gold, satin; edges polished',dec='Enamel cells 0.35 mm deep, cold enamel filled flush: 3 neck bars + beak line. Eye is a through hole Ø2.2 mm',core='Temple is 1.6 mm β-titanium sheet; acetate/silicone tip sleeve u 103–145',hinge='Screwed titanium hinge, laser-welded, silicone nose pads on arms',sheet='Front CNC-milled from 2.6 mm pure titanium plate; temple laser/wire-cut',col=[('C1','Emas champagne; enamel merah, kuning, hijau laut','#dcc08a','#d21f2b'),('C2','Gunmetal; enamel putih, merah, biru','#55585c','#1e5fa8'),('C3','Perak satin; enamel hijau, kuning, merah','#c9ccce','#0d6e63')],note='Crest is a CLOSED loop, meant to reduce snagging on hair and skin; verify in wear trial. All edges R ≥0.3 mm.'),
'penyu':dict(fin='Matte, fine bead-blast / mat halus',dec='Raised keels 0.6 mm, CNC ball-mill: 3 per temple + 1 on bridge = 7, as on the leatherback carapace',core='1.3 mm core wire, centred',hinge='5-barrel heat-sunk, 180°, width 4.5 mm',sheet='8 mm white-fleck acetate → 5.0 mm front + 0.6 mm keel; temple 4.8 + 0.6 mm',col=[('C1','Laut dalam, tompok putih','#16222c','#dfe6e2'),('C2','Pasir pantai','#cdb98d','#f4ead0'),('C3','Hijau agar-agar lut cahaya','#35594a','#cfe0cf')],note='Keels fade out to zero at both ends; no step at the temple tip.'),
'batu':dict(fin='Matte stone; 0.9 mm × 45° facet on all outer edges',dec='Laser engrave 0.35 mm, dark ink fill: Jawi “ترڠݢانو” (Terengganu) + 4 rows for the four faces of the stone',core='1.3 mm core wire, centred',hinge='7-barrel or 5-barrel riveted, 180°, width 5 mm',sheet='8 mm granite-pattern acetate → 6.0 mm front; 4.6 mm temple',col=[('C1','Granit kelabu','#8d8b86','#1d1a18'),('C2','Granit gelap + perak','#3a3a3b','#c9ccce'),('C3','Laterit','#9c4a30','#f0e0c8')],note='DO NOT MIRROR THE JAWI TEXT. L and R temples have separate artwork layers.')}
NAME={'rebung':'Pucuk rebung songket','ukir':'Awan larat, ukiran tebuk tembus','bangau':'Bangau perahu','penyu':'Penyu belimbing','batu':'Batu Bersurat Terengganu'}
if __name__=='__main__':
    def img(p): return 'file://'+os.path.abspath(p)
    S=[]
    S.append(f'''<section class="cov"><img src="{img('out/render/koleksi.jpg')}"><div class="ct"><h1>Koleksi Terengganu</h1><p>Factory technical pack · Pek teknikal kilang<br>5 concepts · TRG-01 to TRG-05 · Rev A, concept for sampling</p></div>
<table><tr><th>Model</th><th>Motif</th><th>Size A□DBL-side</th><th>B</th><th>Width</th><th>Material</th><th>Calc. mass, no lenses or hardware</th></tr>{''.join(f"<tr><td>{r['c']['no']} {r['c']['name']}</td><td>{NAME[k]}</td><td>{r['c']['A']}□{r['c']['DBL']}-145</td><td>{r['c']['B']}</td><td>{REP[k]['W']:.0f}</td><td>{'Cellulose acetate' if r['c']['mat']=='acetate' else 'Titanium'}</td><td>{REP[k]['mass_total']:.0f} g</td></tr>" for k,r in R.items())}</table></section>''')
    for k,r in R.items():
        c=r['c'];m=CMF[k];sv,sb=side_svg(k); zoom=2.6
        mot=unary_union([g for g in (r['prc'],r['eng']) if geom.polys(g)]) if k!='penyu' else r['rid']
        mx0,my0,mx1,my1=mot.bounds
        if k in('penyu',): mx1=62
        if k=='bangau': mx0,my0,mx1,my1=0,-5,66,11
        if k=='rebung': mx1=66
        win=box(mx0-2,-10,mx1+2,12); z=min(3,175/(mx1-mx0+4))
        det=path(r['temple'].intersection(win),'fill:none;stroke:#111;stroke-width:.1')
        if geom.polys(r['prc']): det+=path(r['prc'].intersection(win),'fill:#fff;stroke:#111;stroke-width:.12')
        if geom.polys(r['eng']): det+=engr(r['eng'].intersection(win),k)
        if geom.polys(r['rid']): det+=path(r['rid'].intersection(win),'fill:#9cc4d8;stroke:#111;stroke-width:.1')
        sw=''.join(f'<div class="sw"><i style="background:linear-gradient(90deg,{a} 70%,{b} 70%)"></i><b>{n}</b> {t}<br><small>{a} / {b}</small></div>' for n,t,a,b in m['col'])
        S.append(f'''<section><header><b>{c['no']} {c['name'].upper()}</b><span>{NAME[k]}</span><span>{c['A']}□{c['DBL']}-145</span><span>Scale 1:1 on A3 · mm · Rev A</span></header>
<svg class="dr" viewBox="0 0 420 262" style="width:420mm;height:262mm">
<g transform="translate(98,50)">{front_svg(k)}</g>{T(12,10,'FRONT, outside view / depan 1:1',3,'start')}
<g transform="translate(22,128)">{temple_svg(k,'L')}</g>{T(12,111,'TEMPLE L (wearer’s left), outside / gagang kiri 1:1',3,'start')}
<g transform="translate(22,166)">{temple_svg(k,'R')}</g>{T(12,151,'TEMPLE R (wearer’s right), outside / gagang kanan 1:1',3,'start')}
<g transform="translate(212,{24+sb[3]:.1f})">{sv}</g>{T(206,10,'SIDE, assembled / sisi terpasang 1:1',3,'start')}
<g transform="translate({206+2*z-mx0*z:.1f},{150 if k=='bangau' else 140}) scale({z})">{det}</g>{T(206,111,f'MOTIF DETAIL {z:.1f}:1 / butiran motif',3,'start')}
<g transform="translate(25,205)">{groove_svg(k)}</g>{T(12,191,'LENS GROOVE SECTION 5:1 / keratan alur kanta',3,'start')}
</svg>
<div class="spec"><table><tr><td>Base curve / wrap</td><td>Base 4 lens; face-form ~6° per side, set on mould after milling flat</td></tr><tr><td>Material</td><td>{m['sheet']}</td></tr><tr><td>Motif process</td><td>{m['dec']}</td></tr><tr><td>Core / temple</td><td>{m['core']}</td></tr><tr><td>Hinge</td><td>{m['hinge']}</td></tr><tr><td>Finish</td><td>{m['fin']}</td></tr><tr><td>Attention</td><td><b>{m['note']}</b></td></tr></table></div>
<div class="sws">{sw}<small>Hex values guide visual matching only. Approve on physical chips.</small></div>
<img class="th" src="{img(f'out/render/{k}_hero.jpg')}">
<footer>Lines: black = cut edge · blue dashed = lens shape at groove bottom · gold = engraved/filled · pale blue = raised · red = centre/bend · u = mm from hinge end. CAD: {c['no']}_{c['name']}_1to1.dxf + 3 STEP (flat, before forming; hinge pockets and nose pads not modelled)</footer></section>''')
    proc=[('1','DFM review','Factory checks DXF/STEP, confirms hinge, sheet stock, minimum web and engraving width. Return marked-up comments.'),('2','Flat shape mock-up','Front + temple cut from scrap sheet. Check size on 5+ faces.'),('3','Milling','Acetate: cure sheet, CNC aperture and V-groove, then outline. Titanium: CNC front, laser/wire-cut temples.'),('4','Motif','Engrave, pierce or mill keels while parts are flat. Left and right artwork differ on TRG-05.'),('5','Forming','Insert core wire, set base curve and bridge on mould, fit nose pads and hinges, mitre.'),('6','Finishing','Tumble, hand polish or blast; fill gold/enamel/ink; IP coat for TRG-03.'),('7','Assembly','Demo lens, temple bend 42°, pantoscopic 8°, four-point level check.'),('8','Golden sample','Two signed samples per colour: one with brand, one with factory. Mass production only after sign-off.')]
    qc=[('Boxed lens size A, B','±0.5 mm'),('Bridge DBL','±0.5 mm'),('Temple length','±1.0 mm (target, tighter than typical)'),('Outline and motif position','±0.2 mm'),('Engraving depth','0.35 ±0.05 mm'),('Left/right height difference','≤0.5 mm'),('Hinge endurance, bridge deformation, lens retention, sweat resistance, nickel release, ignition','Test to ISO 12870:2024; factory to supply report')]
    S.append(f'''<section class="pr"><header><b>PROCESS, QC AND OPEN POINTS</b><span>All models</span><span></span><span>Rev A</span></header><div class="two"><div><h2>Production route / Aliran pengeluaran</h2>{''.join(f'<p><b>{a}. {b}.</b> {t}</p>' for a,b,t in proc)}</div>
<div><h2>Tolerances and tests</h2><table>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in qc)}</table><p>Tolerances are design targets. Confirm against the purchased text of ISO 12870:2024 and ISO 8624:2020. If sold as sunglasses, lenses also fall under ISO 12312-1.</p>
<h2>Factory please confirm</h2><p>MOQ per model and colour · sample fee and lead time · unit price at 100 / 300 / 1000 pcs · acetate sheet supplier and sheet code · hinge code · custom fleck or wood laminate minimum · packaging · export test reports.</p>
<h2>Status of this pack</h2><p>Concept geometry, checked digitally: STEP solids valid, volume compared with drawings. No physical sample, stress test or wear trial has been done. Have a qualified eyewear engineer review before tooling.</p>
<h2>Marking, inside temple</h2><p>L: model, colour, size code such as 52□18-145 · R: brand, country of origin, CE/other marks only where the importer is entitled to use them.</p></div></div></section>''')
    css='''@page{size:420mm 297mm;margin:0}*{box-sizing:border-box}body{margin:0;font:3.1mm/1.4 Inter,Helvetica,Arial,sans-serif;color:#111}section{width:420mm;height:296.8mm;position:relative;overflow:hidden;break-after:page}svg text{font-family:Inter,Helvetica,Arial,sans-serif;fill:#111}header{display:flex;gap:10mm;align-items:baseline;padding:5mm 12mm 3mm;border-bottom:.4mm solid #111}header b{font-size:6mm}header span:last-child{margin-left:auto}.dr{position:absolute;left:0;top:18mm}.spec{position:absolute;left:84mm;top:203mm;width:150mm}.spec td{padding:.9mm 2mm;border-bottom:.15mm solid #999;vertical-align:top;font-size:2.8mm}.spec td:first-child{width:30mm;color:#555}table{border-collapse:collapse;width:100%}.sws{position:absolute;left:241mm;top:203mm;width:66mm}.sw{margin-bottom:3.5mm;padding-left:19mm;position:relative;min-height:10mm;font-size:2.9mm}.sw i{position:absolute;left:0;top:0;width:16mm;height:10mm}.th{position:absolute;right:12mm;top:203mm;width:97mm}footer{position:absolute;left:12mm;right:12mm;bottom:5mm;font-size:2.6mm;border-top:.2mm solid #111;padding-top:1.5mm}.cov img{width:420mm;height:212mm;object-fit:cover;object-position:50% 60%}.ct{position:absolute;left:12mm;top:10mm}.ct h1{font-size:15mm;line-height:1;margin:0 0 3mm}.ct p{font-size:4mm;margin:0}.cov table{width:396mm;margin:6mm 12mm}.cov td,.cov th,.pr td{text-align:left;padding:1.8mm 2mm;border-bottom:.2mm solid #999;font-size:3.6mm}.two{display:grid;grid-template-columns:1fr 1fr;gap:16mm;padding:8mm 12mm;font-size:4mm}.two h2{font-size:5.5mm;margin:0 0 3mm}.two h2:not(:first-child){margin-top:7mm}'''
    open('work/pack.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>{"".join(S)}')
