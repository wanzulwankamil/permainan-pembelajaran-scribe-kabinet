"""Seni cetak pakej: setiap muka = PNG warna + PNG topeng foil emas"""
import sys,json; sys.path.insert(0,'work')
B,K='#4a1020','#25272a'; CR='#f6efe2'
def tri(x,b,w,h,lw,gap):
    import math
    L=math.hypot(w/2,h); r=w*h/(w+2*L)       # jejari dalam
    def ins(d): s=max(0,1-d/r); cy=b-r; return [(x-w/2*s,cy+r*s),(x+w/2*s,cy+r*s),(x,cy-(h-r)*s)]
    P=lambda q:'M'+'L'.join(f'{a:.2f},{c:.2f}' for a,c in q)+'Z'
    return P(ins(0))+P(ins(lw))+(P(ins(lw+gap)) if lw+gap<r*.92 else '')
def waj(x,y,a,b): return f'M{x-a:.2f},{y:.2f}L{x:.2f},{y-b:.2f}L{x+a:.2f},{y:.2f}L{x:.2f},{y+b:.2f}Z'
def jalur(x0,x1,b,h,n,up=1):
    """jalur pucuk rebung sepanjang x0..x1, tapak pada b"""
    p=(x1-x0)/n; d=''
    for i in range(n):
        x=x0+p*(i+.5); d+=tri(x,b,p*.9,h,h*.085,h*.075)
        if i<n-1: d+=waj(x+p/2,b-h*.86,h*.10,h*.14)
    return d
def rect(x,y,w,h): return f'M{x},{y}h{w}v{h}h{-w}Z'
def tabur(x0,x1,y0,y1,nx,ny,s):
    d=''
    for j in range(ny):
        for i in range(nx-(j%2)):
            x=x0+(x1-x0)*(i+.5*(j%2)+.5)/nx; y=y0+(y1-y0)*(j+.5)/ny
            for dx,dy in((-1,0),(1,0),(0,-1.25),(0,1.25)): d+=waj(x+dx*s*1.15,y+dy*s*1.15,s*.72,s*.95)
    return d
def svg(w,h,d,x=''): return f'<svg style="position:absolute;inset:0" width="100%" height="100%" viewBox="0 0 {w} {h}"><path class="gold" d="{d}" fill-rule="evenodd"/>{x}</svg>'
JW='<span dir="rtl">ترڠݢانو</span>'
faces={}
def face(n,w,h,bg,body): faces[n]=(w,h,bg,body)
# atas kotak 190 x 185
d=tabur(8,182,8,112,7,6,1.9)+rect(0,122,190,.9)+rect(0,124.2,190,.45)+jalur(0,190,168,40,9)+rect(0,171,190,.45)+rect(0,172.6,190,.9)
face('songket_atas',190,185,B,svg(190,185,d))
d=rect(0,122,190,.9)+rect(0,172.6,190,.9)+waj(95,158,3.6,3.6)+waj(89.5,165.5,3.6,3.6)+waj(100.5,165.5,3.6,3.6)
d=''.join(waj(95+u,150+v,4,4) for u,v in((0,-5.6),(-5.6,3.4),(5.6,3.4)))
face('batu_atas',190,185,K,svg(190,185,d)+f'<div class="gold" style="position:absolute;left:0;right:0;top:34mm;text-align:center;font:700 50mm/1.5 Amiri">{JW}</div>')
# kad bingkai 150 x 150
T={'songket':('Songket','Pucuk rebung ialah motif utama songket Terengganu. Barisan pucuk emas pada gagang mengecil ke belakang, seperti pada kain yang ditenun dengan benang emas.'),
'batu':('Batu Bersurat','Batu Bersurat Terengganu bertarikh 702 Hijrah (1303 Masihi), antara tulisan Jawi terawal yang diketahui. Nama negeri itu kini ditulis pada gagang, dalam tulisan yang sama.')}
for k,bg in(('songket',B),('batu',K)):
    t,p=T[k]
    if k=='songket':
        d=rect(12,13,126,.7)+jalur(12,138,46,30,8)+rect(12,48,126,.45)
        # baris bertentangan (kepala kain)
        import re
        fl=re.sub(r'([ML])([-\d.]+),([-\d.]+)',lambda m:f'{m[1]}{m[2]},{97.0-float(m[3]):.2f}',jalur(12,138,46,30,8)); d+=fl+rect(12,83,126,.7)
        art=svg(150,150,d)
    else: art=f'<div class="gold" style="position:absolute;left:0;right:0;top:3mm;text-align:center;font:700 42mm/1.75 Amiri">{JW}</div>'+svg(150,150,''.join(waj(75+u,80+v,2.3,2.3) for u,v in((-9,0),(0,0),(9,0))))
    face(k+'_kad',150,150,bg,art+f'<div style="position:absolute;left:12mm;right:12mm;top:94mm"><h1>{t}</h1><p style="margin-top:4mm">{p}</p></div>')
    # kad lawatan 105 x 65
    jen='Bingkai perempuan' if k=='songket' else 'Bingkai lelaki'
    ln=lambda t:f'<div style="display:flex;gap:2mm;align-items:end;font-size:3.6mm;margin-top:3.6mm"><span>{t}</span><i style="flex:1;border-bottom:.25mm solid {bg}"></i></div>'
    d=rect(0,61.6,105,.4)+(jalur(0,105,60.6,7.5,15) if k=='songket' else ''.join(waj(4.5+8*q+u,57+v,1.1,1.1) for q in range(13) for u,v in((0,-1.5),(-1.5,.9),(1.5,.9))))
    face(k+'_sijil',105,65,CR,f'<div style="position:absolute;left:8mm;right:8mm;top:6mm;color:{bg}"><div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font:400 7mm/1.1 Young Serif">Saya ke Terengganu</b></div><div style="display:flex;gap:9mm;margin-top:4mm"><div style="white-space:nowrap"><div style="font:400 12.5mm/1 Young Serif">001</div><div style="font-size:3.6mm;margin-top:1.5mm">daripada 300<br>{t}</div></div><div style="flex:1">{ln("Nama")}{ln("Tarikh")}{ln("Tempat")}</div></div></div>'+svg(105,65,d))
    # kain lap dilipat 90 x 90
    d=tabur(4,86,4,86,5,7,1.7) if k=='songket' else ''.join(waj(12+22*i+(11 if j%2 else 0)+u,12+13.2*j+v,1.15,1.15) for j in range(6) for i in range(4-(j%2)) for u,v in((0,-1.6),(-1.6,1),(1.6,1)))
    face(k+'_kain',90,90,'#6b1c30' if k=='songket' else '#4a4d50',svg(90,90,d))
    face(k+'_depan',190,40,bg,f'<div class="gold" style="position:absolute;inset:0;display:grid;place-items:center;font:400 6.2mm/1 Young Serif">Edisi Terengganu</div>')
import random
random.seed(4)
for k,g,disk in (('songket','linear-gradient(#35102e 0%,#7c1f45 28%,#d8543f 52%,#f59a4e 66%,#ffd28a 76%)',(106,88,29)),('batu','linear-gradient(#0c1a27 0%,#14324a 35%,#2a6377 62%,#6fa7a5 78%)',(54,46,17))):
    st=''
    for _ in range(300):
        x,y=random.uniform(6,178),random.uniform(6,72 if k=='songket' else 84)
        if not hasattr(random,'L'+k): setattr(random,'L'+k,[])
        L=getattr(random,'L'+k)
        if (x-disk[0])**2+(y-disk[1])**2<(disk[2]+7)**2 or any((x-a)**2+(y-b)**2<150 for a,b in L): continue
        L.append((x,y)); q=random.uniform(.55,1.0)
        st+=''.join(waj(x+u*q,y+v*q,.95*q,1.2*q) for u,v in(((-1.5,0),(1.5,0),(0,-1.9),(0,1.9)) if k=='songket' else ((0,-1.6),(-1.6,1),(1.6,1))))
    face(k+'_langit',184,179,g,svg(184,179,st,f'<circle cx="{disk[0]}" cy="{disk[1]}" r="{disk[2]}" '+('fill="#ffe3a1"' if k=='songket' else 'fill="#f6efe2"')+'/>'))
css='''*{box-sizing:border-box;margin:0}body{position:relative;overflow:hidden;color:#f6efe2;font:400 5mm/1.45 Figtree}h1{font:400 11mm/1 "Young Serif"}.gold{fill:#dfae4d;color:#dfae4d}
.mask,.mask *{background:#000!important;color:#000!important;fill:#000!important}.mask .gold,.mask .gold *{color:#fff!important;fill:#fff!important}'''
for n,(w,h,bg,b) in faces.items():
    open(f'pk/{n}.html','w').write(f'<!DOCTYPE html><html lang="ms"><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Figtree:wght@400;600&family=Young+Serif&display=block"><style>{css}body{{width:{w}mm;height:{h}mm;background:{bg}}}</style><body>{b}</body></html>')
json.dump({n:f[:2] for n,f in faces.items()},open('pk/faces.json','w'))
