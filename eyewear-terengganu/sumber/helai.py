S=3.6
def X(y): return 20+(y+20)*S
def Z(z): return 400-z*S
def R(y0,y1,z0,z1,f,x=''): return f'<rect x="{X(y0):.1f}" y="{Z(z1):.1f}" width="{(y1-y0)*S:.1f}" height="{(z1-z0)*S:.1f}" fill="{f}" {x}/>'
lay=[(8,1.6,86,'#a83a4c','Bukit'),(17,2.2,113,'#571229','Jambatan'),(25,1.6,48,'#2e7f86','Ombak 1'),(30,4.4,90,'#c9402f','Perahu'),(38,1.6,37,'#1f626c','Ombak 2'),(46,1.6,26,'#123f4a','Ombak depan')]
FG=(-12,35,34,79)   # cermin mata dilipat: 47 dalam x 45 tinggi
s=''.join([R(-20,165,0,3,'#4a1020'),R(-20,-17,0,40,'#4a1020'),R(162,165,0,40,'#4a1020'),R(-17,162,3,34,'#d8bf97'),R(-20,165,92,95,'#4a1020'),R(-20,-17,40.6,95,'#4a1020'),R(162,165,40.6,95,'#4a1020')])
hit=[]
for d,t,h,c,n in lay:
    z1=92-d+.0; z0=z1-t; s+=R(162-h,162,z0,z1,c)
    if 162-h<FG[1] and z0<FG[3]: hit.append(n)
assert not hit,hit
s+=R(*FG,'none','stroke="#1e130c" stroke-width="2" stroke-dasharray="7 5"')+f'<text x="{X(11.5)}" y="{Z(59)}" text-anchor="middle">Cermin mata</text><text x="{X(11.5)}" y="{Z(53)}" text-anchor="middle">dilipat</text>'
def dim(a,b,t,v=False):
    (x1,y1),(x2,y2)=a,b; mx,my=(x1+x2)/2,(y1+y2)/2
    return f'<path d="M{x1},{y1}L{x2},{y2}" stroke="#1e130c" stroke-width="1.5"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#1e130c"/>' for x,y in(a,b))+(f'<text x="{x1+12}" y="{my+6}">{t}</text>' if v else f'<text x="{mx}" y="{my+24}" text-anchor="middle">{t}</text>')
xr=X(165)+18
s+=dim((X(-20),Z(0)+18),(X(165),Z(0)+18),'185 mm')+dim((xr,Z(0)),(xr,Z(40)),'Tapak 40',1)+dim((xr,Z(40)),(xr,Z(95)),'Tudung 55',1)
rows=''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a,b in [('Saiz luar','190 × 185 × 95 mm'),('Badan','Kotak keras, papan 3 mm, dibalut kertas bertekstur. Songket: merah manggis. Batu Bersurat: kelabu batu.'),('Cetakan','Foil emas panas pada atas dan depan kotak'),('Tudung','Engsel belakang, magnet depan. Perlu penahan supaya tegak pada 96°.'),('Diorama','Langit bercetak dan enam lapisan kertas tebal potong laser, dengan nama Terengganu'),('Dulang','Busa berbalut suede warna pasir, 31 mm. Alur lipatan di depan, ruang kad dan kain di bawah.'),('Kad lawatan','105 × 65 mm, nombor siri, nama, tarikh dan tempat'),('Kain lap','Mikrofiber bercorak, 90 × 90 mm selepas dilipat'),('Ukiran bingkai','Nombor siri pada bahagian dalam gagang')])
open('work/helai.html','w').write(f'''<!DOCTYPE html><html lang="ms"><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600&family=Young+Serif&display=block"><style>*{{box-sizing:border-box;margin:0}}body{{width:1600px;height:830px;background:#f6efe2;color:#1e130c;font:20px/1.4 Figtree;padding:48px 56px}}h1{{font:400 46px/1.1 "Young Serif"}}.g{{display:grid;grid-template-columns:840px 1fr;gap:44px;margin-top:30px}}text{{font:600 18px Figtree;fill:#1e130c}}th{{text-align:left;font-weight:600;width:140px}}th,td{{vertical-align:top;padding:9px 0;border-bottom:1px solid #cdbfa8}}table{{border-collapse:collapse}}h2{{font-size:22px;margin:0 0 10px}}ul{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px 20px;padding:0;list-style:none;margin-top:14px}}li{{display:flex;gap:10px;align-items:center}}i{{width:22px;height:22px;flex:none}}p{{margin-top:22px;max-width:60ch}}</style>
<h1>Kotak hadiah Edisi Terengganu</h1><div class="g"><div><h2>Keratan sisi edisi Songket, tudung tertutup</h2><svg width="840" height="450" viewBox="0 30 840 450">{s}</svg><ul>{''.join(f'<li><i style="background:{c}"></i>{n}</li>' for d,t,h,c,n in lay)}</ul><p>Lipat cermin mata sebelum menutup tudung. Gagang yang terbuka akan menyentuh lapisan ombak. Selepas dibuka, buka lipatan dan letak di atas dulang untuk pameran.</p></div><table>{rows}</table></div></html>''')
