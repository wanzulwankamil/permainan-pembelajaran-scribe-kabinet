"""Pembantu lukisan borang ukur: garis ukuran, kotak isi, kad poin, perspektif 1 titik.

Pemanggil: mula(fail, tajuk, bil_langkah), kemudian langkah(...) ... done() bagi setiap muka.
Koordinat dinding dalam mm: u = sepanjang dinding, v = tinggi, dep = jarak keluar dari dinding ke arah kita.
"""
import math, os
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as X, white
from reportlab.lib.utils import simpleSplit
W_,Hh=842,595
INK,SOFT,RED,BLUE,YEL,GRN,PINK=map(X,('#131a2b','#5a6478','#d9260f','#1b46c2','#ffd52e','#0a7a43','#ffc9c0'))
F0,F1,F2,F3,DK,GL=map(X,('#ffffff','#f1f3f7','#dfe3eb','#b9c0ce','#6d7689','#e2edfb'))
items=[]; pageitems=[]; later=[]; R={}; S=dict(pno=0,n=0,title=''); c=None
def mula(out,tajuk,n):
    global c; c=canvas.Canvas(out,pagesize=(W_,Hh)); c.setTitle(tajuk); S['n']=n; return c
def txt(s,x,y,z=8,b=0,col=INK,al='l'):
    c.setFillColor(col); c.setFont('Helvetica-Bold' if b else 'Helvetica',z); {'l':c.drawString,'c':c.drawCentredString,'r':c.drawRightString}[al](x,y,s)
def perenggan(s,x,y,w,z=7.8,col=INK,b=0,lh=1.28):
    for l in simpleSplit(s,'Helvetica-Bold' if b else 'Helvetica',z,w): txt(l,x,y,z,b,col); y-=z*lh
    return y
def tegak(s,x,y,z=7,b=0,col=INK):
    c.saveState(); c.translate(x+z*.35,y); c.rotate(90); txt(s,0,0,z,b,col,'c'); c.restoreState()
def line(a,b,w=.8,col=INK,dash=None):
    c.setStrokeColor(col); c.setLineWidth(w); c.setLineCap(1); c.setDash(*(dash or [[],0])); c.line(*a,*b); c.setDash([],0)
def poly(ps,fill=None,w=.8,col=INK,close=1,dash=None):
    p=c.beginPath(); p.moveTo(*ps[0]); [p.lineTo(*q) for q in ps[1:]]
    if close: p.close()
    c.setStrokeColor(col); c.setLineWidth(w); c.setLineJoin(1); c.setDash(*(dash or [[],0]))
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p,stroke=1 if w else 0,fill=fill is not None); c.setDash([],0)
def bulat(x,y,r,fill=F0,w=.8,col=INK,dash=None):
    c.setFillColor(fill); c.setStrokeColor(col); c.setLineWidth(w); c.setDash(*(dash or [[],0])); c.circle(x,y,r,fill=1); c.setDash([],0)
def langkah(t,buat):
    """muka baru: jalur langkah di atas, arahan ringkas di kanan. Pulangkan y untuk legend"""
    S['pno']+=1; S['title']=t; pageitems.clear(); p,n=S['pno'],S['n']
    c.setFillColor(BLUE); c.rect(0,Hh-32,W_,32,stroke=0,fill=1); txt(f'Langkah {p}: {t}',20,Hh-21,14,1,white)
    for k in range(1,n+1):
        x=W_-20-(n-k)*19-7; kini=k==p
        if k<n: line((x+7,Hh-16),(x+12,Hh-16),1,white)
        c.setStrokeColor(white); c.setLineWidth(1); c.setFillColor(YEL if kini else (white if k<p else BLUE)); c.circle(x,Hh-16,7,fill=1); txt(str(k),x,Hh-18.8,8 if k<10 else 7,1,INK if kini else (BLUE if k<p else white),'c')
    return perenggan(buat,628,Hh-46,194,7.8,BLUE,1)-7
def bubble(n,x,y,crit=1,r=7.5,ref=0):
    c.setStrokeColor(SOFT if ref else INK); c.setLineWidth(.8); c.setFillColor(white if ref or not crit else YEL); c.circle(x,y,r,fill=1); txt(str(n),x,y-2.9,8.2 if len(str(n))<3 else 6.5,1,SOFT if ref else INK,'c')
def field(n,k,x,y,w=40,h=15,cap=''):
    c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(.8); c.rect(x,y,w,h,fill=1)
    c.acroForm.textfield(name=f'u{n}_{k+1}',x=x+1,y=y+1,width=w-2,height=h-2,borderWidth=0,fillColor=white,textColor=INK,fontSize=9,fontName='Helvetica',forceBorder=False,maxlen=12)
    if cap: txt(cap,x+w/2,y+h+1.6,5.6,0,SOFT,'c')
def teks(nama,x,y,w): c.acroForm.textfield(name=nama,x=x,y=y,width=w,height=15,borderWidth=.6,fillColor=white,fontSize=8)
def kotak(nama,x,y): c.acroForm.checkbox(name=nama,x=x,y=y,size=10,borderWidth=.8,fillColor=white,buttonStyle='check')
def item(name,parts=None,crit=1,code=None,key=None):
    it=dict(n=code or sum(isinstance(i['n'],int) for i in items)+1,name=name,parts=parts or [''],crit=crit,page=S['pno']); items.append(it); pageitems.append(it)
    if key: R[key]=it
    return it
def dim(a,b,name=None,parts=None,crit=1,t=.5,s=(0,0),ref=None,ext=None,key=None):
    """garis ukuran a-b. t = kedudukan kotak pada garis, s = anjakan kotak, ref = kunci ukuran di muka lain, ext = titik asal"""
    if ext:
        for p,q in zip(ext,(a,b)): line(p,q,.35,RED)
    garis(a,b); m=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t); q=(m[0]+s[0],m[1]+s[1])
    later.append((R[ref] if ref else item(name,parts,crit,key=key),q,m if s!=(0,0) else None,bool(ref)))
def garis(a,b,w=1.1):
    L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/L*3.5,(b[0]-a[0])/L*3.5
    for w2,col in((w+2,white),(w,RED)): line(a,b,w2,col); [line((p[0]-nx,p[1]-ny),(p[0]+nx,p[1]+ny),w2,col) for p in(a,b)]
def flush():
    for it,q,m,ref in later:
        if m: line(m,q,.7,RED,([2,2],0))
    for it,q,m,ref in later:
        if ref: bubble(it['n'],*q,ref=1); continue
        P=it['parts']; w=38 if len(P)==1 else 34; tot=15+w*len(P); x=q[0]-tot/2+7.5
        for k,cap in enumerate(P): field(it['n'],k,x+6.5+k*w,q[1]-7.5,w,15,cap)
        bubble(it['n'],x,q[1],it['crit'])
    later.clear()
def legend(y,refs=(),x=628,had=172):
    w=W_-20-x; txt('Isi mengikut turutan (mm)',x,y,10,1); y-=15
    for it in pageitems:
        ls=simpleSplit(it['name']+(' ('+', '.join(it['parts'])+')' if 1<len(it['parts'])<5 else ''),'Helvetica',7.8,w-20); bubble(it['n'],x+7,y+1,it['crit'],6.5)
        for l in ls: txt(l,x+20,y-1.5,7.8); y-=9.4
        y-=5.4
    if refs:
        y-=1; txt('Sudah diukur di langkah lain',x,y,7.6,1,SOFT); y-=10
        for r in refs:
            r=R[r]
            for l in simpleSplit(f"{r['n']}. {r['name']} (langkah {r['page']})",'Helvetica',7,w): txt(l,x,y,7,0,SOFT); y-=8.6
    assert y>had,(S['title'],y); return y
def done(nota='Bentuk dianggar daripada gambar, bukan ikut skala. Kuning = kritikal. Bulatan kelabu = nombor yang sama di langkah lain.'):
    flush(); txt(f"Langkah {S['pno']} / {S['n']}",W_-20,10,7.5,0,SOFT,'r'); txt(nota,20,10,7.5,0,SOFT); c.showPage()
def rc(M,a,b,d,e,fill=None,w=.8,col=INK,**k): poly([M(a,d),M(b,d),M(b,e),M(a,e)],fill,w,col,**k)
def tag(code,x,y):
    w=8+len(code)*5; c.setFillColor(BLUE); c.setStrokeColor(white); c.setLineWidth(.8); c.roundRect(x-w/2,y-6,w,12,3,fill=1); txt(code,x,y-2.8,7.8,1,white,'c')
def foto(fail,x=732,y=30,w=90,h=120,cap='Gambar tapak'):
    if not (fail and os.path.exists(fail)): return
    c.drawImage(fail,x,y,w,h); c.setStrokeColor(INK); c.setLineWidth(.6); c.rect(x,y,w,h,fill=0); txt(cap,x,y+h+4,7,1,SOFT)
# ---------- perspektif 1 titik ----------
def cam1(ox,oy,fx,uc,s,DE=5000,EY=1400):
    def m(u,v,dep=0): k=DE/(DE-dep); return (ox+fx*(uc+(u-uc)*k)*s, oy+(EY+(v-EY)*k)*s)
    m.uc,m.ey=uc,EY; return m
def Q(M,ps,f=None,w=.8,col=INK,**k): poly([M(*p) for p in ps],f,w,col,**k)
def B1(M,u0,u1,e0,e1,z0,z1,fr=F0,sd=F2,tp=F1,w=.8):
    if z1<M.ey: Q(M,[(u0,z1,e0),(u1,z1,e0),(u1,z1,e1),(u0,z1,e1)],tp,w)
    if z0>M.ey: Q(M,[(u0,z0,e0),(u1,z0,e0),(u1,z0,e1),(u0,z0,e1)],sd,w)
    if u1<M.uc: Q(M,[(u1,z0,e0),(u1,z1,e0),(u1,z1,e1),(u1,z0,e1)],sd,w)
    if u0>M.uc: Q(M,[(u0,z0,e0),(u0,z1,e0),(u0,z1,e1),(u0,z0,e1)],sd,w)
    Q(M,[(u0,z0,e1),(u1,z0,e1),(u1,z1,e1),(u0,z1,e1)],fr,w)
def potong(M,ps):
    """muka potongan, berlorek"""
    pp=[M(*p) for p in ps]; poly(pp,F3,1.2); c.saveState(); p=c.beginPath(); p.moveTo(*pp[0]); [p.lineTo(*a) for a in pp[1:]]; p.close(); c.clipPath(p,stroke=0)
    xs,ys=[a[0] for a in pp],[a[1] for a in pp]; x=min(xs)-(max(ys)-min(ys))
    while x<max(xs): line((x,min(ys)),(x+max(ys)-min(ys),max(ys)),.4,INK); x+=4
    c.restoreState()
# ---------- kad poin ----------
KW,KH=196,170
def rujuk(x,y,w,h,s,tg=0):
    c.setFillColor(GRN); c.rect(x,y,w,h,stroke=0,fill=1); tegak(s,x+w/2,y+h/2,7.2,1,white) if tg else txt(s,x+w/2,y+h/2-2.6,7.2,1,white,'c')
def kepala(k,code,name,crit):
    x=20+k[0]*(KW+6); y=Hh-40-k[1]*(KH+4); c.setStrokeColor(F3); c.setLineWidth(.7); c.setFillColor(white); c.roundRect(x,y-KH,KW,KH,4,fill=1)
    if crit: c.setFillColor(YEL); c.rect(x+1,y-19,3,15,stroke=0,fill=1)
    tag(code,x+18,y-11.5); txt(name,x+33,y-14,8,1); return x,y
def saiz(n,k0,caps,x,y):
    txt('Saiz',x+8,y-KH+10,7.5,1,SOFT)
    for k,cp in enumerate(caps): field(n,k0+k,x+32+k*53,y-KH+5,50,15,cp)
def kad(k,code,name,bentuk,hs,hl,vs,vl,caps,crit=1,jauh=0,nota='',lebar=34,tinggi=30):
    """rujukan tegak di hs ('l'/'r'), datar di vs ('t'/'b'); ukur ke sisi poin. jauh=1: hingga hujung yang jauh"""
    x,y=kepala(k,code,name,crit); n=item(name,['Sisi','Aras']+caps,crit,code)['n']; B=11; top,bot=y-22,y-KH+31; xa,xb=x+7,x+KW-7
    rujuk(xa if hs=='l' else xb-B,bot,B,top-bot,hl,1); rujuk(xa+B+1 if hs=='l' else xa,top-B if vs=='t' else bot,xb-xa-B-1,B,vl)
    ox=xa+128 if hs=='l' else xb-128; oy=bot+B+66 if vs=='b' else top-B-66; a,b,d,e=ox-lebar/2,ox+lebar/2,oy-tinggi/2,oy+tinggi/2
    if bentuk=='bulat': r=min(lebar,tinggi)/2; bulat(ox,oy,r,F2,1.1); a,b,d,e=ox-r,ox+r,oy-r,oy+r
    else: poly([(a,d),(b,d),(b,e),(a,e)],F2 if bentuk=='paip' else white,1.1)
    p=(xa+B,oy) if hs=='l' else (xb-B,oy); q=(a if hs=='l' else b,oy); garis(p,q); field(n,0,(p[0]+q[0])/2-20,oy-7.5,40,15)
    ry=bot+B if vs=='b' else top-B; near=d if vs=='b' else e
    if jauh: g=1 if hs=='l' else -1; fy=d if vs=='t' else e; gx=ox+(lebar/2+13)*g; line((ox,fy),(gx+4*g,fy),.4,RED); garis((gx,ry),(gx,fy)); field(n,1,gx-20,(ry+near)/2-7.5,40,15)
    else: garis((ox,ry),(ox,near)); field(n,1,ox-20,(ry+near)/2-7.5,40,15)
    if nota: txt(nota,xa+B+5 if hs=='l' else xa+3,top-B-9 if vs=='b' else bot+3,6.5,0,SOFT)
    saiz(n,2,caps,x,y)
def kosong(k,code,name,crit=0,nota='',namakan=0):
    """poin yang tak nampak: rujukan ditulis sendiri di tapak"""
    x,y=kepala(k,code,name,crit); n=item(name,['Sisi','Aras','L / Dia','T'],crit,code)['n']; yy=y-34
    if namakan: txt('Nama poin',x+8,yy-9,7.5,0,SOFT); teks(f'nama_{n}',x+58,yy-14,130); yy-=26
    elif nota: yy=perenggan(nota,x+8,yy-3,KW-18,7.5,SOFT)-3
    for q,(a,b) in enumerate((('Kiri / kanan, dari:','sisi'),('Atas / bawah, dari:','aras'))):
        txt(a,x+8,yy-3,7.5,0,GRN); teks(f'ruj_{n}_{b}',x+8,yy-22,122); field(n,q,x+140,yy-22,48,15,'Jarak'); yy-=36
    saiz(n,2,['L / Dia','T'],x,y)
def semakan(nota):
    for i,l in enumerate(('Projek','Tarikh ukur','Diukur oleh')): x=20+i*200; txt(l,x,Hh-48,8,0,SOFT); teks('maklumat_%d'%i,x+52,Hh-54,130)
    chk=[i for i in items if str(i['n'])[0]!='X']; pp=sorted({i['page'] for i in chk}); baris=len(chk)+len(pp); rows=math.ceil(baris/3)+1; rh=min(15,(Hh-76-20-14*len(nota)-8)/rows); col=row=0
    for p in pp:
        g=[i for i in chk if i['page']==p]
        if rows-row<3: col+=1; row=0
        for k in range(len(g)+1):
            if row>=rows: col+=1; row=0
            x,y=20+col*268,Hh-76-row*rh; row+=1
            if k==0: txt(f'Langkah {p}',x,y,8.5,1,BLUE); continue
            it=g[k-1]; kotak(f'siap_{it["n"]}',x,y-2); txt(str(it['n']),x+14,y,8.3,1); ls=simpleSplit(it['name'],'Helvetica',7.8,222); txt(ls[0]+('…' if len(ls)>1 else ''),x+32,y,7.8)
    assert col<3,(col,row); y=Hh-76-rows*rh-4
    for l in nota: txt('•  '+l,20,y,8.3); y-=13
    return chk
