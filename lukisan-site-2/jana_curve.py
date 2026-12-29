"""Dapur 2: dua cara masukkan curve (gerbang) dalam versi 7. Guna: THREE_JS=... CHROMIUM=... python3 jana_curve.py"""
import os,sys,json,subprocess,tempfile,base64
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); SK=D+'/sketchup/'
j=open(D+'/jana_v7.py').read(); exec(compile(j[:j.index('def plan():')].replace("__file__","sys.argv[0]"),'jana_v7','exec'))
src=open(SK+'v7.py').read()
a=src.index("s=grp('Sudut air dan nasi 700',C2)"); b=src.index("dispenser(3015); nasi(")
def ganti(t,x,y=''):
    assert t.count(x)==1,x; return t.replace(x,y)
PENUH='''s=grp('Gerbang 700',C2); O='Oak jalur'; AT=2355; r=320; sp=AT-r; m=3015
arc=[(m+r*math.cos(math.pi*i/24),sp+r*math.sin(math.pi*i/24)) for i in range(25)]
box(s,'Tepi kiri',3347,3365,T,425,TOP,CE,'Greige'); box(s,'Tepi kanan',2665,2683,T,425,TOP,CE,'Greige'); box(s,'Atas',2683,3347,T,425,CE-18,CE,'Greige'); box(s,'Belakang',2683,3347,T,31,TOP,CE-18,'Oak belakang')
for i in range(20): box(s,'Jalur kayu',2690+i*33,2711+i*33,31,41,TOP,CE-18,O)
ext(s,'Muka gerbang','w',425,445,[(3365,TOP),(3365,CE),(2665,CE),(2665,TOP),(m-r,TOP)]+arc[::-1]+[(m+r,TOP)],[],'Greige')
for h in (1580,1930): box(s,'Rak oak',2683,3347,41,330,h,h+25,O); box(s,'LED rak',2700,3330,300,312,h-6,h,'LED')
for k in range(3): cyl(s,'Cawan',2860+k*150,190,1605,1690,42,'Pinggan')
cyl(s,'Teko',2900,190,1955,2095,70,'Pinggan'); cyl(s,'Balang',3120,190,1955,2135,55,'Botol')
'''
RENDAH='''s=grp('Curve rendah 700',C2); O='Oak jalur'; r=200; sp=LO-30-r; A,B=2695,3335
arc=[(B-r+r*math.cos(math.pi*i/24),sp+r*math.sin(math.pi*i/24)) for i in range(13)]+[(A+r+r*math.cos(math.pi*i/24),sp+r*math.sin(math.pi*i/24)) for i in range(12,25)]
box(s,'Tepi kiri',3347,3365,T,425,TOP,LO,'Greige'); box(s,'Tepi kanan',2665,2683,T,425,TOP,LO,'Greige'); box(s,'Belakang',2683,3347,T,31,TOP,LO,'Oak belakang')
for i in range(20): box(s,'Jalur kayu',2690+i*33,2711+i*33,31,41,TOP,LO,O)
ext(s,'Muka curve','w',425,445,[(3365,TOP),(3365,LO),(2665,LO),(2665,TOP),(A,TOP)]+arc[::-1]+[(B,TOP)],[],'Greige')
'''
tp=ganti(src[:a]+PENUH+src[b:],"kotak(s,'W1 700 atas alat','S',2665,3365,T,425,LO,CE,rak=(1980,)); ")
tp=ganti(ganti(tp,"X('W1 pintu',3365,3015,LO,CE,425,'B'); "),"X('W1 pintu',2665,3015,LO,CE,425,'B'); "); tp=ganti(tp,"('LED W1',2700,3330,1580),")
def model(t,n):
    open(SK+n+'.py','w').write(t); J=tempfile.mktemp('.json')
    try: subprocess.run([sys.executable,SK+'shim.py',J,n],check=True); return json.load(open(J))['o']
    finally: os.remove(SK+n+'.py'); os.path.exists(J) and os.remove(J)
CV=scene('V7 Dinding sinki',(2150,3700,1620),(2150,0,1420),46)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    g=br.new_page(viewport=dict(width=W*2,height=H*2)); g.add_script_tag(path=os.environ['THREE_JS']); im=[]
    for t,n in ((tp,'_c1'),(src[:a]+RENDAH+src[b:],'_c2')):
        g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=model(t,n),t=[],s=[CV]),W*2,H*2]); im.append('data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=90)).decode())
    k=lambda t,i,l:f'<div><h2>{t}</h2><img src="{i}" style="width:100%;display:block"><ul style="font-size:9.6pt;margin-top:2mm">{l}</ul></div>'
    h=page('Curve dalam versi 7: dua cara','Dispenser dan rice cooker kekal di tempat yang sama. Unit mm.','<div class=g>'
    +k('1. Gerbang penuh, atas pada 2380 (cadangan)',im[0],'<li>Paling dekat dengan gambar client, tapi bawahnya berguna.<li>Bukaan 640. Dispenser dan rice cooker perlukan 570.<li>Dua rak oak untuk cawan dan teko, dengan LED.<li>Kabinet W1 700 hilang dan diganti rak terbuka. Simpanan tertutup di sini tinggal W2 400.<li>Rak terbuka perlu dilap lebih kerap.')
    +k('2. Curve rendah, W1 kekal',im[1],'<li>Simpanan W1 700 tak berubah.<li>Bucu atas bulat jejari 200. Gerbang separuh bulatan tak boleh, sebab terkena dispenser.<li>Rupa lebih ringkas, kurang macam gambar client.<li>Kos tambah cuma satu panel muka.')+'</div>')
    g=br.new_page(); g.set_content(f'<meta charset=utf-8><style>{CSS}</style>'+h); g.pdf(path=D+'/dapur-2-pilihan-curve.pdf',prefer_css_page_size=True,print_background=True); br.close()
