"""Dapur 2: dua petak dengan panel pemisah, dispenser + rice cooker. Guna: THREE_JS=... CHROMIUM=... python3 jana_dua_petak.py"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__))
kp=open(D+'/jana_kepit.py').read(); exec(compile(kp[:kp.index('\nCV=scene(')].replace("__file__","sys.argv[0]"),'jana_kepit','exec'))
t0=kp.index("def tolok("); exec(compile(kp[t0:kp.index("with sync_playwright")],'kepit2','exec'))
PEM='''def pemisah(s,a,b,dl):
    ext(s,'Panel pemisah','u',a,b,[(T,TOP),(560,TOP),(560,1380)]+[(560-(560-dl)*(1-math.cos(math.pi/2*i/12)),1380+(LO-1380)*math.sin(math.pi/2*i/12)) for i in range(1,13)]+[(T,LO)],[],'Greige')
'''
# R: curve rendah pada petak dispenser, W1 dan W2 kekal
RND=PEM+'''s=grp('Dua petak',C2); O='Oak jalur'; m=3092; r=255; sp=1555-r
lk=[(m+r*math.cos(math.pi*i/28),sp+r*math.sin(math.pi*i/28)) for i in range(29)]
box(s,'Tepi kiri',3347,3365,T,WF,TOP,LO,'Greige'); box(s,'Tepi kanan',2465,2483,T,WF+20,TOP,LO,'Greige'); pemisah(s,2819,2837,WF+20); box(s,'Belakang',2837,3347,T,31,TOP,LO,'Oak belakang')
for i in range(15): box(s,'Jalur kayu',2846+i*33,2867+i*33,31,41,TOP,LO,O)
ext(s,'Muka curve','w',WF,WF+20,[(3365,TOP),(3365,LO),(2837,LO)]+lk[::-1]+[(m+r,TOP)],[],'Greige')
box(s,'Kepingan aluminium',2300,2800,60,350,LO-2,LO,'Aksesori chrome')
'''
r1=alat(src[:a]+RND+src[b:],2937,"nasi('S',2521); oven('K',2680,TOP)").replace("k,a,a+260,100,480","k,a,a+260,210,590").replace("k,a+10,a+250,110,470","k,a+10,a+250,220,580")
r1=ganti(r1,"kotak(s,'W1 700 atas alat','S',2665,3365,T,425,LO,CE,rak=(1980,)); ","kotak(s,'W1 546','S',2819,3365,T,WF,LO,CE,rak=(1980,)); ")
r1=ganti(ganti(r1,"X('W1 pintu',3365,3015,LO,CE,425,'B'); ","X('W1 pintu',3365,3092,LO,CE,WF,'B'); "),"X('W1 pintu',2665,3015,LO,CE,425,'B'); ","X('W1 pintu',2819,3092,LO,CE,WF,'B'); ")
WB="kotak(s,'W2 554','S',2265,2819,T,WF,LO,CE,rak=(1980,)); "; PB="X('W2 pintu',2819,2542,LO,CE,WF,'B'); X('W2 pintu',2265,2542,LO,CE,WF,'B'); "
r1=ganti(ganti(r1,W2,WB),P2,PB); r1=ganti(r1,"('LED W1',2700,3330,1580)","('LED W1',2860,3330,1580)"); r1=ganti(r1,L2,"('LED W2',2290,2460,1580)")
# G: gerbang penuh pada petak dispenser
g1=ganti(p1,"nasi('S',2465)","nasi('S',2521)"); k0=g1.index("s=grp('Gerbang',C2)")
g1=g1[:k0]+PEM+"s=grp('Panel petak nasi',C2); box(s,'Tepi kanan',2465,2483,T,WF+20,TOP,LO,'Greige'); ext(s,'Panel pemisah depan','u',2819,2837,[(445,TOP),(560,TOP),(560,1380)]+[(560-115*(1-math.cos(math.pi/2*i/12)),1380+200*math.sin(math.pi/2*i/12)) for i in range(1,13)],[],'Greige'); box(s,'Kepingan aluminium',2300,2800,60,350,LO-2,LO,'Aksesori chrome')\n"+g1[k0:]
g1=g1.replace("('LED W2',2280,2800,1580)","('LED W2',2290,2460,1580)")
CV=scene('V7 Dinding sinki',(2350,3600,1620),(2350,0,1420),46); V['s1']=scene('V7 Dinding sinki',(2550,3300,1650),(2600,0,1350),44)
def rajah():
    s=tolok(2465,[('Dispenser',2937,3247,490,dk,'#fff'),('Nasi 260',2521,2781,240,'#fff','#222')],[(3247,3347,1400,0),(2837,2937,1400,0),(2781,2819,1160,1),(2483,2521,1160,1),(2005,2465,1220,0)],'')
    pn='<rect x="563" y="60" width="18" height="720" fill="#cdbfae" stroke="#5b5148" stroke-width="3"/><path d="M53 780V340A255 255 0 0 1 563 340V780" fill="none" stroke="#8a6420" stroke-width="5" stroke-dasharray="16 8"/>'
    return s.replace('</svg>',pn+'</svg>').replace('width:100%','width:175mm;margin:auto')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    g=br.new_page(viewport=dict(width=W*2,height=H*2)); g.add_script_tag(path=os.environ['THREE_JS'])
    def foto(o,v): g.evaluate('([D,w,h])=>go(D,0,w,h)',[dict(o=o,t=[],s=[v]),W*2,H*2]); return 'data:image/jpeg;base64,'+base64.b64encode(g.screenshot(type='jpeg',quality=90)).decode()
    o1=model(r1,'_p1'); fr,fg,f1=foto(o1,CV),foto(model(g1,'_p2'),CV),foto(o1,V['s1'])
    h=page('1. Dua petak: jarak paling optimum','Lebar luar 900, supaya kiri sinki tepat 460. Garis putus = curve rendah. Unit mm.',rajah()+'<table style="font-size:10pt;margin-top:1mm"><tr><th>Cara bahagi 276 yang tinggal<th>Tepi dispenser<th>Tepi rice cooker<th>Keputusan</tr>'+''.join(map(nl,[('<b>Utamakan dispenser</b>','b 100 dan 100','s 38 dan 38','b Pilih. Dispenser hidup sepanjang hari dan perlu servis. Rice cooker boleh ditarik keluar.'),('Sama rata','s 69 dan 69','s 69 dan 69','s Dispenser kurang dari panduan, rice cooker pun masih jauh dari 300'),('Utamakan rice cooker','x 38 dan 38','s 100 dan 100','x Dispenser susah buang haba dan susah diservis')]))+'</table><p style="font-size:8.8pt;color:#6b6058">Panduan: 100 untuk dispenser (manual LG), 300 untuk rice cooker (manual Tiger dan Midea). 300 tak boleh dicapai dalam petak, jadi rice cooker mesti ditarik ke depan masa memasak.</p>')
    h+=page('2. Curve rendah atau gerbang penuh','Kedudukan alat dan panel sama dalam kedua-dua cara.','<div class=g><div><img src="'+fr+'" style="width:100%"><h2>R. Curve rendah (cadangan)</h2></div><div><img src="'+fg+'" style="width:100%"><h2>G. Gerbang penuh</h2></div></div><table style="font-size:10pt;margin-top:1mm"><tr><th>Perkara<th>R. Curve rendah<th>G. Gerbang penuh</tr>'+''.join(map(nl,[('Bentuk','Separuh bulatan jejari 255, puncak 1555','Separuh bulatan jejari 255, puncak 2355'),('Simpanan tertutup','b W1 546 + W2 554','s W2 554 sahaja, dua rak terbuka'),('Buat dan pasang','b dua kotak wall hampir sama, satu panel curve','s satu panel tinggi 1520, rak dan LED tambahan'),('Rupa ikut gambar client','s sederhana','b paling dekat'),('Atas dispenser','s 205 ke puncak curve','s 230 ke rak pertama')]))+'</table>')
    h+=gambar('3. Cadangan R','Dua petak dengan panel pemisah. Semua kabinet atas kekal.','s1',f1,[
    ('L',(3092,601,1240),'Petak dispenser','510 dalam. 100 kosong kiri dan kanan.'),('L',(3092,385,1568),'Curve rendah','Jejari 255. Dispenser di tengah, jadi bucunya tak kena curve.'),('L',(3092,385,1950),'W1 546','Cawan, kopi dan teh. Kekal tertutup.'),
    ('R',(2828,560,1200),'Panel pemisah','Keluar 560 dari dinding, lebih dalam dari panel lain, supaya wap tak sampai ke dispenser.'),('R',(2650,590,960),'Petak rice cooker','336 dalam, belakang jubin. Tarik ke depan masa memasak.'),('R',(2620,200,1578),'Bawah W2','Kepingan aluminium.'),('R',(2474,385,1300),'Panel kanan','Laminate kalis air di muka dalam.'),('R',(2400,385,1950),'W2 554','Hampir sama saiz dengan W1.'),('R',(2235,420,861),'460','Minimum kiri sinki, dikekalkan.')])
    g=br.new_page(); g.set_content(f'<meta charset=utf-8><style>{CSS}</style>'+h); g.pdf(path=D+'/dapur-2-dua-petak.pdf',prefer_css_page_size=True,print_background=True); br.close()
