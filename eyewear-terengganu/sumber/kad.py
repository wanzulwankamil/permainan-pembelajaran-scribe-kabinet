import json
G=json.load(open('work/geod.json'))
def P(ps): return ''.join('M'+'L'.join(f'{x:.2f},{-y:.2f}' for x,y in r)+'Z' for p in ps for r in p)
def motif(k,x1):
    x0=min(x for q in G[k]['eng'] for x,y in q[0]); return f'<svg viewBox="{x0} -5 {x1-x0} 10"><path d="{P(G[k]["eng"])}" fill="#dfae4d" fill-rule="evenodd"/></svg>'
def depan(k):
    W=G[k]['c']['W']/2+2
    return f'<svg class="d" viewBox="{-W} -26 {2*W} 50"><path d="{P(G[k]["front"])}" fill="#f6efe2" fill-rule="evenodd"/><path d="{P(G[k]["fe"])}" fill="#8a5a0c" fill-rule="evenodd"/></svg>'
K=[('songket','Perempuan_Songket','Songket','Bingkai perempuan','#4a1020',77,
 'Pucuk rebung ialah motif utama songket Terengganu, kain tenunan benang emas yang masih dibuat dengan tangan.',
 'Barisan pucuk emas pada gagang mengecil ke belakang, diselangi bunga wajik. Satu pucuk menanda setiap hujung depan.'),
('batu','Lelaki_BatuBersurat','Batu Bersurat','Bingkai lelaki','#25272a',50,
 'Batu Bersurat Terengganu bertarikh 702 Hijrah (1303 Masihi) dan membawa antara tulisan Jawi terawal yang diketahui.',
 'Nama Terengganu ditulis dalam Jawi dengan huruf yang dipanjangkan. Tiga wajik di depan diambil daripada tiga titik huruf nga (ڠ).')]
for k,f,t,s,bg,x1,a,b in K:
    open(f'work/kad_{k}.html','w').write(f'''<!DOCTYPE html><html lang="ms"><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Figtree:wght@400;600&family=Young+Serif&display=block">
<style>*{{box-sizing:border-box;margin:0}}body{{width:1480px;height:1050px;background:{bg};color:#f6efe2;font:27px/1.45 Figtree,Amiri;display:grid;grid-template-rows:470px 1fr;overflow:hidden}}
.g{{width:1480px;height:470px;object-fit:cover;object-position:50% 38%;display:block}}.b{{padding:30px 64px 44px;display:flex;flex-direction:column;justify-content:space-between}}
.m svg{{height:186px;display:block;margin-left:0}}.r{{display:grid;grid-template-columns:420px 1fr 1fr;gap:48px;align-items:start}}h1{{font:400 58px/1.02 "Young Serif"}}.s{{margin-top:14px;font-weight:600}}.d{{width:270px;display:block;margin-top:26px}}</style>
<img class="g" src="../outd/{f}_motif.png"><div class="b"><div class="m">{motif(k,x1)}</div><div class="r"><div><h1>{t}</h1><p class="s">{s}</p>{depan(k)}</div><p>{a}</p><p>{b}</p></div></div></html>''')
