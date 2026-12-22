KOD="FB.5.2.1"; AD="Kuvveti büyüklüğü ile operasyonel tanımlayabilme"
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../_arac"))
from ciz import *
from matplotlib.patches import FancyBboxPatch, Ellipse, Polygon, Arc
_SIRA=["Yalnız I","Yalnız II","Yalnız III","I ve II","I ve III","II ve III","I, II ve III"]
def _anahtar(v):
    if v in _SIRA: return _SIRA.index(v)
    m=re.search(r"\d[\d ]*(?:,\d+)?",v)
    return float(m.group(0).replace(" ","").replace(",",".")) if m else v
def Q(tip,kalip,kurgu,z,k,dogru,cel,coz,g=None,islev=None,sira=False,baglam=True):
    """dogru: doğru şık; cel: [(çeldirici, gerekçe) x3]; sira=True: şıklar küçükten büyüğe / öncül sırasıyla sabit"""
    c=[(dogru,None)]+list(cel)
    if sira: c.sort(key=lambda t:_anahtar(t[0]))
    d=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k.strip(),s=[a for a,_ in c],cel=[b for _,b in c],coz=coz,baglam=baglam)
    if sira: d["sira"]=True; d["dogru"]=dogru
    if g: d["g"]=g; d["islev"]=islev
    return d
def A(tip,z,k,p,g=None,islev=None):
    d=dict(tip=tip,z=z,k=k.strip(),p=p)
    if g: d["g"]=g; d["islev"]=islev
    return d
def tab(baslik,satir,gen=(5.4,2.2),fs=10.5,y=1.7,sol=False):
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs); t.auto_set_column_width(list(range(len(baslik)))); t.scale(1,y)
        for (i,j),c in t.get_celld().items():
            if i==0 and any("\n" in str(b) for b in baslik): c.set_height(c.get_height()*1.55)
            c.PAD=.06; c.set_edgecolor("#7a8a99")
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
            elif j==0: c.set_text_props(weight="bold")
    return (f,gen)
def agac(kok,ust,alt,gen=(5.8,3.3)):
    """Tanılayıcı dallanmış ağaç: kök D ise üst dal, Y ise alt dal; çıkışlar 1-4"""
    def f(ax):
        ax.set_xlim(0,11.6); ax.set_ylim(0,6.6); ax.axis("off")
        def kt(x,y,t,w=3.7,h=1.5): ax.add_patch(FancyBboxPatch((x,y-h/2),w,h,boxstyle="round,pad=.05",fc="#eef5fb",ec="#35618e",lw=1.3)); ax.text(x+w/2,y,t,ha="center",va="center",fontsize=9.5)
        kt(.1,3.3,kok); kt(5,5.0,ust); kt(5,1.6,alt)
        for (x1,y1,x2,y2,h) in [(3.9,3.6,4.9,4.8,"D"),(3.9,3.0,4.9,1.8,"Y"),(8.8,5.2,9.9,5.8,"D"),(8.8,4.8,9.9,4.2,"Y"),(8.8,1.8,9.9,2.4,"D"),(8.8,1.4,9.9,.8,"Y")]:
            ok(ax,(x1,y1),(x2,y2),c="#555"); ax.text((x1+x2)/2-.05,(y1+y2)/2+(.38 if y2>y1 else -.42),h,fontsize=10,weight="bold",ha="center",va="center")
        for i,y in enumerate((5.8,4.2,2.4,.8)): ax.text(10,y,f"{i+1}. çıkış",fontsize=10,weight="bold",va="center")
    return (f,gen)
def _n(v): return f"{v:g}".replace(".",",")
def _yaycik(ax,x,y0,y1,w=.16,n=9,lw=1.5,c="#444"):
    t=np.linspace(0,1,n*2+1); xs=[x+(0 if i in(0,n*2) else w*(1 if i%2 else -1)) for i in range(n*2+1)]; ax.plot(xs,y0+(y1-y0)*t,c=c,lw=lw,solid_joinstyle="round")
def dyn(ax,x,deger,maks,adim,yazi,yuk=None,ust="",H=5.0,fs=10,yukr="#e0a35c"):
    """Dikey dinamometre: 0 üstte; adim: bir bölme, yazi: sayı yazılan aralık; yuk: asılan cismin harfi (None: boş)"""
    ax.add_patch(FancyBboxPatch((x-.55,0),1.1,H+.9,boxstyle="round,pad=.05",fc="#f3f8fc",ec="#335",lw=1.4)); ax.plot([x,x],[H+.95,H+1.35],c="#335",lw=2); ax.add_patch(Circle((x,H+1.5),.16,fc="none",ec="#335",lw=2))
    top=H+.1; y=lambda v: top-(H-.35)*v/maks
    k=int(round(maks/adim)); m=int(round(yazi/adim))
    for i in range(k+1):
        b=i%m==0; ax.plot([x+.55-(.34 if b else .2),x+.55],[y(i*adim)]*2,c="k",lw=1.3 if b else .9)
        if b: ax.text(x+.68,y(i*adim),_n(i*adim),fontsize=fs,va="center")
    _yaycik(ax,x-.25,H+.75,y(deger),w=.13); ax.plot([x-.42,x+.42],[y(deger)]*2,c="#d11",lw=2.6,zorder=5)
    ax.plot([x,x],[-.05,-.5],c="#335",lw=1.8); ax.text(x-.3,.12,"N",fontsize=fs,ha="center",weight="bold")
    w=.42 if not yuk or len(yuk)<4 else .7
    if yuk is not None: ax.add_patch(FancyBboxPatch((x-w,-1.4),2*w,.85,boxstyle="round,pad=.04",fc=yukr,ec="#333")); ax.text(x,-.98,yuk,ha="center",va="center",fontsize=fs+1,weight="bold")
    else: ax.add_patch(Arc((x,-.62),.24,.24,theta1=180,theta2=90,ec="#335",lw=1.8))
    if ust: ax.text(x+.1,H+1.95,ust,ha="center",fontsize=fs+1,weight="bold")
def dynler(l,gen,ara=2.4,**kw):
    def f(ax):
        bos(ax,(-1.0,(len(l)-1)*ara+1.5),(-1.6,7.6 if any(len(d)>5 and d[5] for d in l) else 6.8))
        for i,d in enumerate(l): dyn(ax,i*ara,*d,**kw)
    return (f,gen)
def yatay_dyn(deger=14):
    def f(ax):
        bos(ax,(-3.0,11.6),(-1.5,2.0)); ax.plot([-3,11.6],[-1.05,-1.05],c="#89a",lw=2)
        ax.add_patch(Rectangle((-2.8,-1.0),2.2,1.7,fc="#c98d5a",ec="k")); ax.text(-1.7,-.15,"Sandık",ha="center",va="center",fontsize=10.5)
        ax.plot([-.6,.3],[0,0],c="#555",lw=2); ax.add_patch(FancyBboxPatch((.4,-.5),9.4,1.0,boxstyle="round,pad=.05",fc="#f3f8fc",ec="#335",lw=1.4))
        X=lambda v: 9.2-8.4*v/20
        for i in range(21):
            b=i%5==0; ax.plot([X(i)]*2,[.5,.5-(.4 if b else .22)],c="k",lw=1.2 if b else .8)
            if b: ax.text(X(i),.75,_n(i),ha="center",fontsize=10.5)
        ax.text(5,1.45,"N",ha="center",fontsize=10.5,weight="bold"); t=np.linspace(9.7,X(deger),25); ax.plot(t,-.25+.13*np.array([0]+[(-1)**i for i in range(23)]+[0]),c="#444",lw=1.4); ax.plot([X(deger)]*2,[-.42,.42],c="#d11",lw=2.6)
        ok(ax,(9.95,0),(11.5,0),c="#1f4f9f")
    return (f,(6,1.7))
def olcek_yakin():
    def f(ax):
        bos(ax,(0,10.6),(-1.1,1.6)); ax.add_patch(Rectangle((.3,-.4),10,1.2,fc="#fbfbf3",ec="#335",lw=1.4)); X=lambda v:.8+(v-4)*2.25
        for i in range(21):
            v=4+i*.2; b=i%5==0; ax.plot([X(v)]*2,[.8,.8-(.55 if b else .3)],c="k",lw=1.4 if b else .9)
            if b: ax.text(X(v),1.12,_n(v),ha="center",fontsize=12)
        ax.add_patch(Polygon([(X(6.6),.35),(X(6.6)-.16,-.4),(X(6.6)+.16,-.4)],fc="#d11",ec="#900")); ax.text(5.3,-.85,"Kuvvet (N)",ha="center",fontsize=11)
    return (f,(5.6,1.6))
def _izgara(ax,w,h):
    for i in range(w+1): ax.plot([i,i],[0,h],c="#d3dbe0",lw=.8,zorder=0)
    for j in range(h+1): ax.plot([0,w],[j,j],c="#d3dbe0",lw=.8,zorder=0)
def _okf(ax,a,b,t,c,dx=0,dy=.35): ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=17,color=c,lw=2.6,shrinkA=0,shrinkB=0,zorder=4)); ax.text((a[0]+b[0])/2+dx,(a[1]+b[1])/2+dy,t,fontsize=12,weight="bold",color=c,ha="center",va="center")
def dort_ok():
    def f(ax):
        bos(ax,(-.2,12.2),(-1.2,6.2)); _izgara(ax,12,6)
        _okf(ax,(4,5),(1,5),"K","#1f4f9f"); _okf(ax,(6,5),(9,5),"L","#b03a2e"); _okf(ax,(10,4),(10,1),"M","#1e7d4f",dx=.45,dy=0); _okf(ax,(7,2),(2,2),"N","#7d3c98")
        ax.add_patch(FancyArrowPatch((.0,-.55),(1,-.55),arrowstyle="<->",mutation_scale=9,color="k",shrinkA=0,shrinkB=0)); ax.text(1.3,-.55,"1 kare kenarı 5 N'yi gösterir.",fontsize=10.5,va="center")
    return (f,(5.2,3.2))
def kapak_grafik():
    def f(ax):
        ax.plot([0,1,2,3,4,5,6],[0,6,12,18,4,4,4],"-o",c="#b03a2e"); ax.set_xticks(range(7)); ax.set_yticks(range(0,21,2)); ax.grid(alpha=.35); ax.set_ylim(0,20)
        ax.set_xlabel("Zaman (s)",fontsize=10.5); ax.set_ylabel("Uygulanan kuvvet (N)",fontsize=10.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(4.8,3.1))
def iki_yay():
    def f(ax):
        ax.plot([0,10],[0,20],"-o",c="#1f4f9f",label="K yayı"); ax.plot([0,50],[0,20],"-s",c="#b03a2e",label="L yayı")
        ax.axhline(20,c="#777",ls="--",lw=1); ax.text(51,20.6,"Güvenle uzayabileceği en büyük değer",fontsize=9,ha="right"); ax.set_xticks(range(0,51,5)); ax.set_yticks(range(0,21,4)); ax.set_ylim(0,23.5); ax.grid(alpha=.35)
        ax.set_xlabel("Uygulanan kuvvet (N)",fontsize=10.5); ax.set_ylabel("Yayın uzaması (cm)",fontsize=10.5); ax.legend(fontsize=10,loc="lower right"); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,3.2))
def canta():
    def f(ax):
        x=["0","1","2","3"]; v=[4,7,10,13]; ax.bar(x,v,color="#e3a857",ec="#333",width=.5)
        for i,q in enumerate(v): ax.text(i,q+.3,str(q),ha="center",fontsize=11,weight="bold")
        ax.set_ylim(0,16); ax.set_yticks(range(0,17,2)); ax.set_xlabel("Çantadaki özdeş kitap sayısı",fontsize=10.5); ax.set_ylabel("Ölçülen kuvvet (N)",fontsize=10.5); ax.tick_params(labelsize=10.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(4.6,2.9))
def cekmece():
    def f(ax):
        ad=["Ahşap","Metal","Plastik","Cam"]; v=[14,9,4,11]; ax.barh(ad[::-1],v[::-1],color=["#a3c6c4","#c9b458","#9fb4d0","#b98a63"],ec="#333",height=.55)
        for i,q in enumerate(v[::-1]): ax.text(q+.25,i,f"{q} N",va="center",fontsize=11,weight="bold")
        ax.set_xlim(0,17); ax.set_xlabel("Çekmeceyi açmak için gereken kuvvet (N)",fontsize=10.5); ax.tick_params(labelsize=10.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(5,2.5))
def kadran(v=36):
    def f(ax):
        bos(ax,(-1.5,1.5),(-2.15,1.6)); ax.add_patch(Circle((0,0),1.35,fc="#fbfbf3",ec="#335",lw=2.5)); A=lambda q: np.radians(220-260*q/60)
        for i in range(31):
            q=i*2; b=q%10==0; a=A(q); ax.plot([1.25*np.cos(a),(1.05 if b else 1.15)*np.cos(a)],[1.25*np.sin(a),(1.05 if b else 1.15)*np.sin(a)],c="k",lw=1.6 if b else .9)
            if b: ax.text(.86*np.cos(a),.86*np.sin(a),str(q),ha="center",va="center",fontsize=11)
        a=A(v); ax.plot([0,1.08*np.cos(a)],[0,1.08*np.sin(a)],c="#d11",lw=2.6); ax.add_patch(Circle((0,0),.08,fc="#333")); ax.text(0,-.62,"N",ha="center",fontsize=12,weight="bold")
        ax.plot([0,0],[-1.35,-1.6],c="#335",lw=2.5); ax.add_patch(Arc((0,-1.78),.36,.36,theta1=170,theta2=90,ec="#335",lw=2.5))
    return (f,(2.9,3.3))
def notlar():
    def f(ax):
        bos(ax,(0,16),(-.1,5.0))
        for i,(m,t,rk,yy) in enumerate([("P","Gösterge\ndurunca göz\nhizasından\noku.","#fff3a8",.2),("R","Uygun\ndinamometreyi\nseç.","#cdeac0",.0),("S","Cismi\nkancaya\nyavaşça as.","#ffd6d6",.25),("T","Boşken sıfırı\ngösterdiğini\ndenetle.","#cfe4fa",.05)]):
            x=.1+i*4; ax.add_patch(Rectangle((x+.1,yy),3.7,4.3,fc=rk,ec="#777")); ax.add_patch(Circle((x+1.95,yy+4.15),.22,fc="#c0392b",ec="#711")); ax.text(x+1.95,yy+3.35,m,fontsize=13,weight="bold",ha="center",va="center"); ax.text(x+1.95,yy+1.55,t,fontsize=9.5,ha="center",va="center",linespacing=1.35)
    return (f,(6,2.1))
def labirent(kok,sol,sag):
    def f(ax):
        ax.set_xlim(0,12); ax.set_ylim(0,7.6); ax.axis("off")
        def kt(x,y,t): ax.add_patch(Rectangle((x-2.55,y-.65),5.1,1.3,fc="#fdf3e3",ec="#8a5a2b",lw=1.6)); ax.text(x,y,t,ha="center",va="center",fontsize=9.5)
        kt(6,6.8,kok); kt(3,4.0,sol); kt(9,4.0,sag)
        for a,b,h,s in [((5,6.1),(3.2,4.75),"D",-1),((7,6.1),(8.8,4.75),"Y",1),((2.3,3.3),(1.5,1.35),"D",-1),((3.7,3.3),(4.5,1.35),"Y",1),((8.3,3.3),(7.5,1.35),"D",-1),((9.7,3.3),(10.5,1.35),"Y",1)]:
            ok(ax,a,b,c="#8a5a2b"); ax.text((a[0]+b[0])/2+.38*s,(a[1]+b[1])/2+.1,h,fontsize=10.5,weight="bold",ha="center",va="center")
        for i,x in enumerate((1.5,4.5,7.5,10.5)): ax.add_patch(Wedge((x,.45),.75,0,180,fc="#d9e7d0",ec="#4b7a3a")); ax.text(x,.05,f"{i+1}. çıkış",fontsize=10,weight="bold",ha="center")
    return (f,(5,3.5))
def oranli_ok():
    def f(ax):
        bos(ax,(-.2,13.2),(-.2,4.7)); _izgara(ax,13,4)
        ax.add_patch(Rectangle((5,1),2,2,fc="#d9a45b",ec="k",zorder=3)); ax.text(6,2,"Dolap",ha="center",va="center",fontsize=11,zorder=5)
        _okf(ax,(5,2),(3,2),"P","#1f4f9f"); _okf(ax,(7,1.0+.5),(10,1.5),"R","#b03a2e",dy=-.45); _okf(ax,(7,2.5),(13,2.5),"S","#1e7d4f")
    return (f,(5.6,2.2))
def tek_olcek():
    def f(ax):
        bos(ax,(-.7,10.9),(-1.0,1.7)); ax.add_patch(Rectangle((-.45,-.35),10.9,.8,fc="#fbfbf3",ec="#335",lw=1.3))
        for i in range(11): ax.plot([i,i],[.45,.05],c="k",lw=1.2); ax.text(i,-.17,str(i),ha="center",va="center",fontsize=11)
        for v,h,c in [(2,"K","#1f4f9f"),(5,"L","#b03a2e"),(6,"M","#1e7d4f"),(10,"P","#7d3c98")]: ax.add_patch(FancyArrowPatch((v,1.25),(v,.48),arrowstyle="-|>",mutation_scale=15,color=c,lw=2.2)); ax.text(v,1.45,h,ha="center",va="center",fontsize=12,weight="bold",color=c)
        ax.text(5,-.75,"Kuvvet (N)",ha="center",fontsize=10.5)
    return (f,(5.6,1.5))
def yanlis_ok():
    def f(ax):
        bos(ax,(-.2,9.2),(-1.1,4.2)); _izgara(ax,9,4)
        ax.add_patch(Rectangle((5,1),2,2,fc="#9fc3e6",ec="k",zorder=3)); ax.text(6,2,"Masa",ha="center",va="center",fontsize=11,zorder=5); _okf(ax,(5,2),(3,2),"F","#b03a2e")
        ax.add_patch(FancyArrowPatch((0,-.55),(1,-.55),arrowstyle="<->",mutation_scale=9,color="k",shrinkA=0,shrinkB=0)); ax.text(1.3,-.55,"1 kare kenarı: 10 N",fontsize=10.5,va="center"); ax.text(8.6,-.55,"Doğu",fontsize=10.5,ha="right",va="center"); ax.add_patch(FancyArrowPatch((6.6,-.95),(8.8,-.95),arrowstyle="-|>",mutation_scale=11,color="k"))
    return (f,(4.8,2.8))
def kademe():
    def f(ax):
        x=[0,2,4,6,8]; ax.plot(x,[0,1.5,3,4.5,6],"-o",c="#1e7d4f"); ax.set_xticks(range(0,13,2)); ax.set_yticks(np.arange(0,9.1,1.5)); ax.set_yticklabels([_n(v) for v in np.arange(0,9.1,1.5)]); ax.set_xlim(0,12.5); ax.set_ylim(0,9.4); ax.grid(alpha=.35)
        ax.set_xlabel("Asılan cismin uyguladığı kuvvet (N)",fontsize=10.5); ax.set_ylabel("Yayın uzaması (cm)",fontsize=10.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(4.8,3.1))
def bos_ok():
    def f(ax):
        bos(ax,(-.2,14.2),(-1.2,5.2)); _izgara(ax,14,5)
        ax.add_patch(Rectangle((6,1),2,2,fc="#c98d5a",ec="k",zorder=3)); ax.text(7,2,"Kızak",ha="center",va="center",fontsize=11,zorder=5); _okf(ax,(8,2),(12,2),"Bora","#1f4f9f")
        ax.text(.1,-.65,"Bora'nın kuvveti 60 N'dir.",fontsize=10.5,va="center")
    return (f,(5.4,2.6))
CIZ={
"P02":yatay_dyn(14),"P04":olcek_yakin(),"P05":dort_ok(),
"P06":tab(["Öğrenci","Deftere yazdığı kayıt"],[["Pelin","Uyguladığım kuvvet 8"],["Rıza","Uyguladığım kuvvet 8 g"],["Oya","Uyguladığım kuvvet 8 N"],["Sarp","Oya’dan fazla kuvvet uyguladım"]],gen=(4.8,2.2)),
"P07":kapak_grafik(),
"P09":dynler([(4,5,.5,1,"K"),(6,10,1,2,"L"),(10,50,5,10,"M")],(4.8,4.6)),
"P10":dynler([(1,10,1,2,None,"Boş"),(6,10,1,2,"Kol","Takılı")],(3.6,4.8),ara=2.9),
"P11":iki_yay(),
"P12":tab(["Eşya","1. grup","2. grup","3. grup"],[["Kalemlik","2 N","2,5 N","2 N"],["Matara","6 N","9 N","6 N"],["Makas","1 N","1 N","1,5 N"],["Sözlük","12 N","12 N","12,5 N"]],gen=(4.4,2.2)),
"P14":labirent("Dinamometre, sıcaklığı\nölçen bir araçtır.","Kuvvetin birimi\nmetredir.","Aynı ölçekte uzun ok,\ndaha büyük kuvveti gösterir."),
"P15":canta(),
"P17":dynler([(6,10,1,2,"Tahta"),(6,20,1,5,"Tahta")],(3.9,4.4),ara=2.9),
"P18":tab(["Dinamometre","Ölçüm sınırı","Bir bölmenin değeri"],[["K","5 N","0,1 N"],["L","10 N","0,5 N"],["M","20 N","1 N"],["N","100 N","5 N"]],gen=(4.8,2.2)),
"P20":cekmece(),"P21":kadran(36),"P23":notlar(),
"P24":tab(["Yay","5 N uygulanınca\nuzama","20 N kaldırılınca\neski boyuna döndü mü?"],[["İnce","10 cm","Hayır"],["Orta","4 cm","Evet"],["Kalın","1 cm","Evet"]],gen=(5,2.2)),
"P25":oranli_ok(),
"P27":tab(["Meyve","Düşmemesi için\nen az kuvvet","Ezilmemesi için\nen çok kuvvet"],[["Çilek","1 N","4 N"],["Domates","3 N","8 N"],["Limon","2 N","20 N"]],gen=(4.8,2.2)),
"P29":tek_olcek(),
"P31":tab(["Cisim","Uzunluğu (cm)","Uyguladığı kuvvet (N)"],[["Kaşık","15","0,5"],["Çekiç","30","7"],["Strafor levha","60","1"],["Tahta kalas","90","25"]],gen=(4.9,2.2)),
"P32":yanlis_ok(),
"P34":tab(["Kapı","1. ölçüm","2. ölçüm","3. ölçüm"],[["Sınıf kapısı","12 N","12 N","13 N"],["Spor salonu kapısı","27 N","26 N","27 N"],["Kantin kapısı","8 N","15 N","8 N"]],gen=(5,1.9)),
"P36":kademe(),"P39":bos_ok(),
"P41":dynler([(3.5,5,.5,1,"Terlik")],(2.3,4.4),fs=10),
}
GEM={
"P01":("""Four people moving house, in four equal panels in one row, each panel with one simple symbol in the upper left corner. Panel 1 (yellow STAR): a woman stands behind an armchair with both palms on its back and pushes it away from herself across the floor, body leaning forward. Panel 2 (green TRIANGLE): a man stands in front of a chest of drawers and pulls an open drawer towards his own body by its handle, body leaning slightly back. Panel 3 (red CIRCLE): a teenager walks away and drags a wheeled suitcase behind him by its long handle. Panel 4 (blue SQUARE): a girl stands behind a large cardboard box and slides it forward away from her with both hands on its rear side. Direction of movement is clear from the body posture. No arrows, no other people.""",[]),
"P03":("""Three identical-size spring scales (tube-shaped force meters with a ring on top and a hook at the bottom) hanging side by side in front view, with the front of the tube cut away so that the coil spring inside is fully visible. All three springs have the same length, the same number of coils and the same steel colour, but the thickness of the spring wire is very different: LEFT one, with a yellow STAR on the ring, has a very THIN wire; MIDDLE one, with a red CIRCLE on the ring, has a MEDIUM wire; RIGHT one, with a green TRIANGLE on the ring, has a very THICK wire, about four times thicker than the left one. Nothing hangs on the hooks. The scale area is left completely blank without marks. No suitcase, no hands.""",[]),
"P08":("""Four sports-magazine style photos in one row, each with one simple symbol in the upper left corner. Photo 1 (yellow STAR): a foot has just kicked a football that was resting on the grass; the ball starts moving, one arrow pointing away from the foot. Photo 2 (green TRIANGLE): a goalkeeper holds a ball firmly in both hands against the chest; an arrow in front of the hands points towards the goalkeeper, no arrow after the catch. Photo 3 (red CIRCLE): a tennis ball meets a racket; one arrow shows the ball coming towards the racket and another arrow shows it leaving in a different direction; the ball stays round. Photo 4 (blue SQUARE): a hand presses down on a ball of modelling clay on a table; beside it a faint outline shows its former round shape and now it is clearly flattened. All balls in photos 1-3 stay perfectly round.""",[]),
"P13":("""Two panels showing the same small spring scale from the front, with the front of the tube cut away so that the coil spring is visible. LEFT panel (yellow STAR in the corner): the thin spring is tightly coiled and short, the red pointer attached to the lower end of the spring is at the very top of the blank scale area, the hook is empty. RIGHT panel (green TRIANGLE in the corner): the hook is also empty, but the same spring is permanently stretched, its coils are widely and unevenly open, and the red pointer stays far down near the bottom of the scale area. The scale body, ring and hook have identical size in both panels. In the background a blurred fish market. No fish and no crate on the hook, no numbers.""",[]),
"P16":("""Straight top-down view of a village square. A square wooden crate in the exact centre with four ropes tied to the middle of its four sides. Four children each pull one rope away from the crate: one child on the LEFT side of the picture with a yellow STAR on the T-shirt, one at the TOP with a green TRIANGLE, one on the RIGHT with a red CIRCLE, one at the BOTTOM with a blue SQUARE. Every rope is tight and straight and exactly horizontal or vertical in the picture; every child leans back away from the crate. The crate does not move. No arrows, no other people.""",[]),
"P19":("""Three close-up photos one below the other of two hands stretching the same flat red rubber band horizontally above a plain desk; the left hand is always at the same position. Photo with a yellow STAR: the band is stretched to a MEDIUM length, about twice its natural length. Photo with a green TRIANGLE: the band is hardly stretched, it is the SHORTEST. Photo with a red CIRCLE: the band is stretched very long, about four times its natural length, thin and tight, it is the LONGEST. Order from top to bottom: star, triangle, circle. The hands are correct with five fingers each. No ruler, no arrows.""",[]),
"P22":("""Two panels side by side in a kitchen. In both panels an identical spring scale hangs from the same hook at the same height, upright, ring on top and hook at the bottom, and an identical red apple hangs from the scale by its stem. LEFT panel (yellow STAR in the corner): an older girl stands next to it, her hands are away from the apple, the apple hangs completely free; the red pointer is in the middle of the blank scale area. RIGHT panel (green TRIANGLE in the corner): a small boy holds his open palm under the apple and touches and supports it from below; the red pointer is clearly higher, near the top of the blank scale area. The scales have no numbers. No arrows.""",[]),
"P26":("""A tidy scientific comparison chart with four rows and three columns, drawn without any text. Each row begins with a symbol and shows one strip of material hanging from a clamp in three moments: first column before the force, second column while a small metal weight pulls it down, third column after the weight has been removed. Row 1 (yellow STAR): a grey strip; it becomes longer with the weight and STAYS long after the weight is removed. Row 2 (green TRIANGLE): a coiled metal spring; it becomes clearly longer with the weight and RETURNS exactly to its first length. Row 3 (red CIRCLE): a brown wooden stick; its length is the same in all three moments. Row 4 (blue SQUARE): a paper strip; it is torn into two pieces with the weight and stays torn. All first-column lengths are equal. Thin horizontal guide lines help to compare lengths.""",[]),
"P28":("""Side view of three identical round trampolines in a row in a gym, drawn at eye level so that the sagging of the elastic sheet below the frame is clearly visible. On each trampoline one athlete stands perfectly still in the middle. In front of each trampoline there is one symbol on the floor. First trampoline (yellow STAR): the sheet sags a MEDIUM amount. Second trampoline (green TRIANGLE): the sheet sags the MOST, almost touching the floor. Third trampoline (red CIRCLE): the sheet sags only a LITTLE. The three athletes have the same height and similar clothes, so their size does not give the answer. No arrows, no jumping, no numbers.""",[]),
"P30":("""Two panels one above the other, both seen straight from above on a table. In each panel an identical yellow toy truck moves to the right, shown by a thin arrow in front of it, and a tube-shaped spring scale is hooked to its front bumper with a short string, held by a hand at the other end. UPPER panel (yellow STAR in the corner): the scale lies exactly in one straight line with the string and the direction of movement. LOWER panel (green TRIANGLE in the corner): the string goes straight to the right but the body of the scale is held turned at an angle of about 45 degrees to the string, so the metal rod with the hook is bent against the edge of the tube opening and rubs on it. The scale area is blank, without numbers. Correct hands with five fingers.""",[]),
"P33":("""One large spring scale in front view, half cut away like a textbook diagram, hanging from a ring. Four parts are clearly visible and each has one coloured symbol next to it connected by a thin line: a yellow STAR points to the coil spring inside the tube, a green TRIANGLE points to the red pointer fixed to the lower end of the spring, a red CIRCLE points to the row of evenly spaced scale lines on the edge of the tube, a blue SQUARE points to the hook at the bottom. The scale lines have no numbers. Nothing hangs on the hook. Plain white background, no hands.""",[]),
"P35":("""A boy measures a glass jar with a spring scale in a school laboratory, seen from the side. He holds the spring scale by its ring in his raised hand; the jar hangs from the hook on a string, but the bottom of the jar still rests on the table top, so the string is not tight. The boy's head is far below the pointer: he looks steeply upwards from below at the scale instead of at eye level, shown clearly by the position of his head. On the table there is also an open notebook with blank pages. The scale area has lines but no numbers. No arrows, no other people, correct hands.""",[]),
"P37":("""A school corridor with a light glass door that opens by pulling. A girl holds a tube-shaped spring scale horizontally; its hook is attached to the door handle and she pulls the scale straight towards herself; the door is opened only a little. The door has THREE identical handles at the same height: one close to the hinges with a red CIRCLE beside it, one in the middle of the door with a green TRIANGLE beside it, one at the edge far from the hinges with a yellow STAR beside it. The hook is on the STAR handle. The hinges on the other side are clearly visible. The scale has no numbers. No other people, no arrows.""",[]),
"P38":("""Upper row: three spring scales of the same body size with the tube cut away, showing the coil spring: the first with a yellow STAR has a very THICK spring wire, the second with a green TRIANGLE has a very THIN spring wire, the third with a red CIRCLE has a MEDIUM spring wire. Lower row, separate from the scales with a clear gap: three objects with their realistic sizes: a single pencil sharpener, a full school backpack, a large sack of potatoes. The order in the lower row is: backpack, potato sack, pencil sharpener. Nothing is connected, there are no lines between the scales and the objects. The scale areas are blank, no numbers.""",[]),
"P40":("""A comic strip with four panels without speech bubbles, showing scenes from an ice hockey match with a black puck on ice, each panel with one symbol in the corner. Panel 1 (yellow STAR): the puck lies still, a player's stick touches it and it starts to slide, short motion lines behind the puck. Panel 2 (green TRIANGLE): the sliding puck hits a second player's stick and goes on in a clearly different direction, the bent path is shown by a dashed line. Panel 3 (red CIRCLE): the goalkeeper's big glove presses on the puck and it stands still, the dashed path ends under the glove. Panel 4 (blue SQUARE): after the match a coach squeezes an empty aluminium drink can in his hand and the can is crushed. No arrows, no numbers on the shirts.""",[]),
"P42":("""A kitchen scene in front view: a white fridge door with two different round fridge magnets on it, side by side at the same height: a small magnet with a yellow STAR on it and a large magnet with a green TRIANGLE on it. Each magnet has a tiny metal ring on its front. A child pulls the STAR magnet straight away from the door with a tube-shaped spring scale hooked into its ring; the scale is horizontal and at right angles to the door, the magnet is still touching the door. The TRIANGLE magnet has nothing attached. The scale area is blank, without numbers. Correct hands with five fingers, no arrows.""",[]),
"P43":("""A playground with two spring riders (animal seats on one big vertical coil spring each) in side view, both without riders. The left one, a yellow duck with a STAR sign on the ground, stands on a coil spring made of THIN wire. The right one, a green dinosaur with a TRIANGLE sign on the ground, stands on a coil spring of the same height made of very THICK wire. The two springs are clearly visible and their difference in wire thickness is obvious. The two seats have the same size. No people, no arrows, no other playground equipment.""",[]),
}
T=[
Q("siniflandirma","görselli","KG8","kolay","""Bir taşınma günü evdekiler farklı işler yapıyor. Komşuları Hale, kimin itme, kimin çekme kuvveti uyguladığını anlamaya çalışıyor. Her kişinin üstünde bir işaret bulunuyor ve hepsi eşyaya elleriyle dokunuyor.

**Çekme kuvveti uygulayan iki kişinin işaretleri hangileridir?**""",
"Üçgen ve daire",[
("Yıldız ve kare","İtme ile çekmeyi karıştırır; bu iki kişi eşyayı kendinden uzaklaştırmaktadır."),
("Yıldız ve üçgen","Yalnız elin eşyaya değmesine bakar; yıldızlı kişi koltuğu önüne katıp itmektedir."),
("Daire ve kare","Bavul çekmeyi doğru bulur ama kutuyu gövdesinden ileri süren kişiyi de çekiyor sanır.")],
"Çekmede eşya, kuvveti uygulayan kişiye doğru gelir. Üçgenli kişi çekmeceyi kendine doğru açmakta, daireli kişi bavulu arkasından getirmektedir. Yıldızlı ve kareli kişiler ise eşyanın arkasında durup onu ileri itmektedir.",
"P01","Kişilerin eşyaya göre duruşu ve hareketi yalnız görselde görülür."),

Q("olcum_okuma","görselli","KG9","kolay","""Bir depo görevlisi, sandığı çekerken ne kadar kuvvet uyguladığını merak ediyor. Dinamometrenin kancasını sandığa takıp öteki ucundan tutuyor ve sandığı sabit bir hızla sağa doğru çekiyor.

**Görevlinin uyguladığı kuvvetin büyüklüğü kaç N'dir?**""",
"14",[
("6","Bölmeleri sıfırdan değil 20'den geriye doğru sayar; 20 − 14 = 6 bulur."),
("10","Göstergeye en yakın yazılı sayılardan küçüğünü yazar, aradaki dört bölmeyi saymaz."),
("16","15'ten geriye bir bölme gitmek yerine ileriye bir bölme gider.")],
"Ölçekte 10 ile 15 arasında 5 eşit bölme vardır; her bölme 1 N'dir. Kırmızı gösterge 10'dan 4 bölme sonradadır: 10 + 4 = 14. Kuvvetin büyüklüğü 14 N'dir; ölçek yatay dursa da okuma sıfırdan başlar.",
"P02","Göstergenin yeri ve bölmeler yalnız dinamometrenin çiziminde görülür.",sira=True),

Q("arac_secimi","görselli","KG8","orta","""Havaalanında görevli Selim, dolu bavulların tutamağına uygulanan kuvveti ölçecek. Önünde, içindeki yayı görünen üç dinamometre var. Yayların boyu ve cinsi aynı, yalnız kalınlıkları farklıdır.

**Selim'in hangi dinamometreyi seçmesi uygundur ve bunun nedeni nedir?**""",
"Üçgenli; kalın yay, büyük kuvvetle çekilince esnekliğini kolay kaybetmez.",[
("Yıldızlı; ince yay, büyük kuvvetle çekilince daha az uzar ve bozulmaz.","İnce yayın zor uzadığını sanır; ince yay aynı kuvvetle daha çok uzar ve büyük kuvvette bozulabilir."),
("Daireli; orta kalınlıktaki yay, her büyüklükteki kuvveti ölçmeye uygundur.","Tek dinamometrenin her kuvveti ölçeceğini sanır; yay, ölçülecek kuvvete göre seçilir."),
("Yıldızlı; ince yay, bavulun uyguladığı kuvveti azaltıp ölçümü kolaylaştırır.","Yayın kuvveti azalttığını sanır; dinamometre kuvveti değiştirmez, yalnız ölçer.")],
"Dolu bavul büyük bir kuvvet uygular. Büyük kuvvetler kalın yaylı dinamometreyle ölçülür; görselde en kalın yay üçgenli dinamometrededir. İnce yay büyük kuvvetle çok fazla uzar ve eski boyuna dönemeyebilir.",
"P03","Yayların kalınlığı yalnız görselde görülür."),

Q("olcum_okuma","görselli","KG9","orta","""Bir spor bilimci, sporcunun parmağıyla uyguladığı kuvveti ölçüyor. Dinamometrenin ölçeği uzun olduğu için yalnız göstergenin bulunduğu bölümün yakından fotoğrafını çekiyor.

**Fotoğraftaki ölçeğe göre ölçülen kuvvet kaç N'dir?**""",
"6,6",[
("6,3","Her bölmeyi 0,1 N sanır; 6 ile 7 arası 10 değil 5 bölmeye ayrılmıştır."),
("6,5","Göstergeyi iki sayının tam ortasında sanır; ortada bölme çizgisi yoktur."),
("7,4","Bölmeleri 7'den geriye sayar ama bulduğu 0,4'ü 7'ye ekler.")],
"6 ile 7 arasında 5 eşit bölme vardır; bir bölme 1 : 5 = 0,2 N'dir. Gösterge 6'dan sonraki 3. çizgidedir: 3 · 0,2 = 0,6. Ölçülen kuvvet 6 + 0,6 = 6,6 N'dir.",
"P04","Bölme sayısı ve göstergenin yeri yalnız fotoğraftaki ölçekten okunur.",sira=True),

Q("temsil","görselli","KG7","kolay","""Animasyon stüdyosunda bir çizer, bir geminin halatına uygulanan kuvveti okla gösterecek. Senaryoda kuvvetin 15 N büyüklüğünde ve sola doğru olduğu yazıyor. Çizer dört ok deniyor.

**Senaryoya uyan ok hangisidir?**""",
"K",[
("L","Yalnız büyüklüğü denetler; L oku da 3 kare uzunluğundadır ama sağa doğrudur."),
("M","Yalnız uzunluğa bakar; M oku 3 kare uzunluğunda ama aşağı doğrudur."),
("N","Yalnız yönü denetler; N oku sola doğrudur ama 5 kare, yani 25 N'dir.")],
"Bir kare kenarı 5 N'yi gösterdiğine göre 15 N'lik ok 15 : 5 = 3 kare uzunluğunda olmalıdır. Aynı zamanda sola bakmalıdır. İki koşulu birlikte sağlayan ok K'dir. L ve M'nin yönü, N'nin büyüklüğü uygun değildir.",
"P05","Okların yönü, uzunluğu ve ölçeği yalnız çizimdedir.",sira=True),

Q("kayit_denetleme","tablolu","KG9","kolay","""Dört öğrenci aynı dolabın kapağını dinamometreyle çekerek açıyor. Her öğrenci kapağı açarken uyguladığı kuvveti deftere farklı biçimde yazıyor. Öğretmen, kuvvetin büyüklüğünü birimiyle birlikte veren kaydı arıyor.

**Öğretmenin aradığı kayıt kimindir?**""",
"Oya",[
("Pelin","Kuvvetin sayısını yeterli sayar; birim yazılmadığı için kayıt eksiktir."),
("Rıza","Ölçümde gram kullanıldığını sanır; gram kuvvet birimi değildir."),
("Sarp","Karşılaştırma yapan sözü ölçüm sanır; bu kayıtta sayı da birim de yoktur.")],
"Kuvvetin büyüklüğü bir sayı ve Newton (N) birimiyle yazılır. Tabloda bu iki parçayı taşıyan kayıt Oya'nın \"8 N\" kaydıdır. Pelin birimi unutmuş, Rıza kuvvet birimi olmayan gramı kullanmış, Sarp ise ölçüm yerine yorum yazmıştır.",
"P06","Öğrencilerin kayıtları yalnız tabloda yazılıdır."),

Q("veri_yorumlama","grafikli","KG3","orta","""Bir mutfak aletleri şirketi, kavanoz açacağını deniyor. Açacağın kolunu çeken kuvvet her saniye ölçülüyor. Kapak açıldığı anda kolu çekmek birden kolaylaşıyor.

**Grafiğe göre kapak hangi zaman aralığında ve en çok kaç N'lik kuvvet uygulandıktan sonra açılmıştır?**""",
"3-4. saniyeler arasında, 18 N",[
("0-1. saniyeler arasında, 6 N","İlk ölçümü açılma anı sanır; bu sırada kuvvet hâlâ artmaktadır."),
("2-3. saniyeler arasında, 18 N","En büyük kuvveti doğru okur ama kolaylaşmanın 3. saniyeden sonra başladığını gözden kaçırır."),
("4-5. saniyeler arasında, 4 N","Kuvvetin sabit kaldığı bölüme bakar; kapak o sırada çoktan açılmıştır.")],
"Kuvvet 0'dan 3. saniyeye kadar artıp 18 N olur, sonra 4. saniyede 4 N'ye iner. Kolaylaşma 3. ve 4. saniyeler arasındadır; kapak bu aralıkta açılmıştır. Açılmadan önce uygulanan en büyük kuvvet 18 N'dir.",
"P07","Kuvvetin zamanla nasıl değiştiği yalnız grafikte görülür."),

Q("siniflandirma","görselli","KG12","kolay","""Bir spor dergisi, "Kuvvet neyi değiştirir?" başlıklı sayfaya dört fotoğraf koyacak. Fotoğraflardaki oklar, kuvvet uygulanmadan önceki ve uygulandıktan sonraki hareketi gösteriyor.

**Hangi işaretli fotoğraf, kuvvetin cismin şeklini değiştirdiğini anlatmaktadır?**""",
"Kare",[
("Yıldız","Topun harekete geçmesini şekil değişimi sanır; topun biçimi aynı kalmıştır."),
("Üçgen","Topun durdurulmasını şekil değişimi sanır; burada değişen yalnız harekettir."),
("Daire","Topun yön değiştirmesini şekil değişimi sanır; topun biçimi bozulmamıştır.")],
"Kare işaretli fotoğrafta elin sıktığı hamur yassılmıştır; kuvvet cismin şeklini değiştirmiştir. Yıldızlı fotoğrafta duran top harekete geçer, üçgenlide gelen top durur, dairelide topun yönü değişir.",
"P08","Cisimlerin önceki ve sonraki durumu yalnız fotoğraflardadır."),

Q("karsilastirma","görselli","KG1","zor","""Bir hayvan barınağında K, L ve M mama torbaları farklı dinamometrelere asılıyor. Gönüllü Ferhat, göstergesi en aşağıda duran dinamometredeki torbanın en büyük kuvveti uyguladığını düşünüyor.

**Ölçeklere göre torbaların uyguladığı kuvvetler büyükten küçüğe nasıl sıralanır?**""",
"M - L - K",[
("K - L - M","Ferhat gibi yalnız göstergenin yüksekliğine bakar; ölçeklerdeki sayılar farklıdır."),
("L - K - M","K ile L'yi doğru sıralar ama M'nin göstergesi yukarıda durduğu için onu en küçük sanır."),
("M - K - L","M'nin en büyük olduğunu bulur ama K'nin göstergesi daha aşağıda diye K'yi L'den büyük sanır.")],
"Her dinamometrenin kendi ölçeği okunur: K 4 N, L 6 N, M 10 N. Büyükten küçüğe sıra M, L, K'dir. Göstergenin aşağıda durması tek başına büyük kuvvet demek değildir, çünkü dinamometrelerin ölçüm sınırları farklıdır.",
"P09","Ölçeklerin sınırları ve göstergelerin yeri yalnız çizimdedir."),

Q("hata_bulma","görselli","KG6","zor","""Bir bisiklet tamircisi, fren kolunu çeken kuvveti ölçtükten sonra dinamometrenin boşken de sıfırı göstermediğini fark ediyor. Dinamometreyi boş durumda ve kola takılıyken gösteren iki çizim yapıyor.

**Fren kolu gerçekte dinamometreye kaç N'lik kuvvet uygulamıştır?**""",
"5",[
("1","Boş dinamometrenin gösterdiği değeri yazar; bu değer ölçümdeki hatadır."),
("6","İkinci çizimde okunan değeri doğru sayar, başlangıçtaki kaymayı hesaba katmaz."),
("7","Kaymayı çıkarmak yerine ekler: 6 + 1 = 7.")],
"Dinamometre boşken 1 N göstermektedir; bu yüzden her ölçümde değeri 1 N fazla gösterir. Kola takılıyken 6 N okunmuştur. Gerçek kuvvet 6 − 1 = 5 N'dir. Doğru ölçüm için önce sıfır ayarı yapılmalıydı.",
"P10","Boş ve takılı durumda okunan değerler yalnız çizimlerdedir.",sira=True),

Q("dy_dizisi","bağlam","KG10","orta","""Okul radyosunda "Fende bir dakika" bölümü için dört cümle hazırlanıyor: "Kuvvet, cisimleri itme ya da çekmedir." "Dinamometrenin içinde esnek bir yay bulunur." "Kuvvetin büyüklüğü gram ile yazılır." "Bir dinamometre her büyüklükteki kuvveti ölçebilir."

**Cümleler sırayla doğru (D) ya da yanlış (Y) olarak işaretlenirse hangi dizi oluşur?**""",
"D - D - Y - Y",[
("D - Y - Y - D","Yayın esnek olması gerektiğini bilmez ve tek dinamometrenin yeteceğini sanır."),
("D - D - D - Y","Gramı kuvvet birimi sanır; kuvvetin birimi Newton'dur (N)."),
("Y - D - Y - D","Kuvveti yalnız çekme sanır ve dinamometrenin ölçüm sınırı olduğunu unutur.")],
"İlk iki cümle doğrudur; itme ve çekme kuvvettir, dinamometre esnek yayla çalışır. Üçüncü cümle yanlıştır, birim Newton'dur (N). Dördüncü cümle de yanlıştır; her dinamometrenin bir ölçüm sınırı vardır."),

Q("arac_secimi","grafikli","KG15","zor","""Bir atölye, uygulanan küçük kuvvet farklarını kolayca gösterecek bir dinamometre istiyor. Bu dinamometreyle en çok 8 N'lik kuvvetler ölçülecek. Atölyenin elinde K ve L yayları var.

**Grafiğe göre hangi yay seçilmelidir ve bunun nedeni nedir?**""",
"K; 8 N'de sınırı aşmaz ve her 1 N'de daha çok uzar.",[
("K; 8 N'de sınırı aşmaz ve her 1 N'de daha az uzar.","Doğru yayı seçer ama gerekçesi terstir; K her 1 N'de 2 cm uzar, bu L'den çoktur."),
("L; 8 N'de sınırı aşmaz ve her 1 N'de daha çok uzar.","Çizginin sağa doğru uzamasını çok uzama sanır; L 50 N'de ancak 20 cm uzar."),
("L; 50 N'ye dayandığı için küçük farkları daha iyi gösterir.","Ölçüm sınırının büyük olmasını duyarlı ölçüm sanır; L'nin göstergesi küçük farklarda az oynar.")],
"K yayı 10 N'de 20 cm uzar; her 1 N'de 2 cm eder. L yayı 50 N'de 20 cm uzar; her 1 N'de yarım santimetreden azdır. İki yay da 8 N'ye dayanır ama küçük kuvvet farkları K'de daha büyük uzama olarak görülür.",
"P11","Yayların uzama miktarları ve sınırları yalnız grafiktedir."),

Q("hata_bulma","tablolu","KG4","orta","""Üç grup aynı dört eşyayı, sınırları yeterli olan özdeş dinamometrelerle ölçüyor. Öğretmen, sonuçlardan birinin ötekilerle uyuşmadığını görüyor ve o ölçümün yinelenmesini istiyor.

**Tabloya göre hangi ölçüm yinelenmelidir?**""",
"2. grubun matara ölçümü",[
("1. grubun kalemlik ölçümü","En küçük değerlerden birini hatalı sanır; kalemlik için üç grup da 2-2,5 N bulmuştur."),
("3. grubun sözlük ölçümü","En büyük değeri hatalı sanır; sözlük için üç grup da 12 N'ye yakın değer bulmuştur."),
("2. grubun makas ölçümü","Aynı sütundaki hatayı öteki satıra taşır; makas için üç değer birbirine yakındır.")],
"Aynı eşyanın üç ölçümü birbirine yakın olmalıdır. Kalemlik 2 - 2,5 - 2, makas 1 - 1 - 1,5, sözlük 12 - 12 - 12,5 N'dir. Matarada iki grup 6 N bulmuşken 2. grup 9 N yazmıştır; bu ölçüm yinelenmelidir.",
"P12","Grupların ölçüm sonuçları yalnız tabloda verilir."),

Q("neden_sonuc","görselli","KG17","orta","""Balık halinde çalışan Cahit, ince yaylı küçük dinamometresine çok büyük bir balık kasası asıyor. Kasayı çıkardıktan sonra dinamometrenin boş hâline bakıyor. Yıldızlı görsel kasa asılmadan önceki, üçgenli görsel kasa çıkarıldıktan sonraki durumu gösteriyor.

**Üçgenli görseldeki duruma yol açan olay aşağıdakilerden hangisidir?**""",
"Kasanın uyguladığı kuvvet yayın sınırını aşmış, yay esnekliğini kaybetmiştir.",[
("Kasanın uyguladığı kuvvet çok küçük kalmış, yay hiç uzamamıştır.","Yayın boyunun değiştiğini gözden kaçırır; yay, kasa çıkarıldıktan sonra bile uzundur."),
("Kasa çıkarılınca yaya uygulanan kuvvet artmış, yay biraz daha uzamıştır.","Kasa yokken de kuvvetin sürdüğünü sanır; kasa çıkarılınca bu kuvvet ortadan kalkar."),
("Yay eski boyuna dönmüş, yalnız göstergenin rengi değişmiştir.","İki görseli karşılaştırmaz; üçgenli görselde yayın sarımları açılmış, gösterge aşağıda kalmıştır.")],
"Yıldızlı görselde yay sık sarımlıdır ve gösterge en üsttedir. Üçgenli görselde kasa olmadığı hâlde sarımlar açık, gösterge aşağıdadır. Yay esnek bir cisimdir ama sınırından büyük bir kuvvetle çekilirse eski boyuna dönemez. Bu dinamometre artık doğru ölçüm yapmaz.",
"P13","Yayın önceki ve sonraki durumu yalnız iki görsel karşılaştırılarak anlaşılır."),

Q("dallanmis_agac","görselli","KG8","orta","""Bir bilim merkezinin labirentinde ziyaretçiler, duvardaki ifade doğruysa "D", yanlışsa "Y" yolundan gidiyor. Ziyaretçi Leman her ifadede doğru kararı veriyor.

**Leman labirentten hangi çıkışla ayrılır?**""",
"3. çıkış",[
("1. çıkış","Dinamometrenin sıcaklık ölçtüğünü doğru sayar; dinamometre kuvveti ölçer."),
("2. çıkış","İlk ifadede yanılıp soldaki yola girer; ilk ifade yanlış olduğundan sağdaki yol izlenmelidir."),
("4. çıkış","Sağdaki yolu doğru seçer ama ok uzunluğunun büyüklüğü gösterdiğini bilmediği için Y yoluna sapar.")],
"İlk ifade yanlıştır; dinamometre sıcaklığı değil kuvvetin büyüklüğünü ölçer, Y yolu izlenir. Sağ kutudaki ifade doğrudur; aynı ölçekte çizilen oklardan uzun olanı daha büyük kuvveti gösterir. D yolu 3. çıkışa götürür.",
"P14","Karar verilecek ifadeler yalnız labirent şemasında yazılıdır.",sira=True),

Q("oruntu_tahmin","grafikli","KG14","zor","""Kütüphane kulübü, bir çantaya birer birer özdeş kitap koyuyor ve çantanın dinamometreye uyguladığı kuvveti her seferinde ölçüyor. Sonuçları grafikte gösteriyor. Kulüp, çantaya 6 kitap konunca da ölçüm yapmak istiyor.

**6 kitap için beklenen kuvvet ve seçilmesi gereken dinamometre hangisidir?**""",
"22 N; ölçüm sınırı 50 N olan",[
("18 N; ölçüm sınırı 20 N olan","Yalnız kitapları hesaplar (6 · 3 = 18), boş çantanın uyguladığı 4 N'yi unutur."),
("22 N; ölçüm sınırı 20 N olan","Kuvveti doğru bulur ama 22 N'nin 20 N sınırını aştığını denetlemez."),
("26 N; ölçüm sınırı 50 N olan","3 kitaptaki 13 N'yi ikiye katlar; boş çantanın uyguladığı kuvveti iki kez saymış olur.")],
"Grafikte boş çanta 4 N, her yeni kitap 3 N daha uygular: 4, 7, 10, 13. 6 kitap için 4 + 6 · 3 = 22 N beklenir. Bu değer 20 N sınırını aşar; ölçüm sınırı 50 N olan dinamometre seçilmelidir.",
"P15","Boş çantanın ve her kitabın uyguladığı kuvvet yalnız grafikten bulunur."),

Q("karsilastirma","görselli","KG2","kolay","""Bir köy şenliğinde dört çocuk, ortadaki sandığa bağlı halatları çekiyor. Yukarıdan çekilen fotoğrafta her çocuğun yanında bir işaret bulunuyor. Çocuklar halatı kendilerine doğru çekiyor.

**Yıldızlı çocuğun uyguladığı kuvvetle zıt yönlü kuvveti hangi çocuk uygular?**""",
"Daireli çocuk",[
("Üçgenli çocuk","Yandaki çocuğu seçer; üçgenli çocuk sandığı yukarı doğru çekmektedir."),
("Kareli çocuk","Zıt yönü yalnız farklı yön sanır; kareli çocuk aşağı doğru çekmektedir."),
("Üçgenli ve kareli çocuklar","Birbirine zıt olan öteki iki çocuğu seçer; onlar yıldızlı çocuğa göre zıt yönde değildir.")],
"Kuvvetin büyüklüğü gibi yönü de vardır. Yıldızlı çocuk sandığın solunda durup sola doğru çeker. Sandığın tam karşı tarafında, sağda duran daireli çocuk sağa doğru çeker; bu iki yön birbirine zıttır.",
"P16","Çocukların sandığa göre yeri yalnız fotoğrafta görülür."),

Q("gorus_degerlendirme","görselli","KG18","zor","""Bir marangoz, aynı tahtayı iki farklı dinamometreye asıyor. Çırağı, "Göstergeler farklı yükseklikte durduğuna göre tahta iki dinamometreye farklı kuvvet uyguluyor." diyor. Marangoz çırağına katılmıyor.

**Marangozun görüşünü destekleyen açıklama hangisidir?**""",
"İki gösterge de 6 N'yi gösteriyor; yükseklik farkı ölçeklerin farklı olmasındandır.",[
("Göstergesi aşağıda duran dinamometre daha büyük ölçer; tahta ona 8 N uygulamıştır.","Ölçekteki sayıya bakmadan yüksekliği okur; gösterge iki ölçekte de 6 çizgisindedir."),
("Ölçüm sınırı büyük olan dinamometre daha doğrudur; ötekinin sonucu sayılmaz.","Sınırı büyük olanın her zaman daha doğru ölçtüğünü sanır; 6 N iki dinamometrenin de sınırı içindedir."),
("İki göstergenin ortası alınmalıdır; tahtanın uyguladığı kuvvet 15 N'dir.","Ölçüm sınırları olan 10 ile 20'nin ortasını alır; göstergelerin okunan değerini kullanmaz.")],
"Sol ölçek 0-10 N, sağ ölçek 0-20 N arasındadır ve ikisinde de gösterge 6 N'dedir. Tahta aynı olduğundan uyguladığı kuvvet değişmez. Sınırı büyük olan ölçekte 6 çizgisi daha yukarıda olduğu için göstergeler farklı yükseklikte durur.",
"P17","İki ölçeğin sınırı ve gösterdiği değer yalnız çizimde okunur."),

Q("arac_secimi","tablolu","KG13","zor","""Bir oyuncak fabrikasında, tetiği çekmek için gereken kuvvetin 7,5 N olup olmadığı denetlenecek. Mühendis, bu kuvveti ölçüm sınırını aşmadan ve ölçekte tam bir çizgiye denk gelecek biçimde okumak istiyor.

**Tablodaki dinamometrelerden hangisi bu iş için uygundur?**""",
"L",[
("K","En küçük bölmeli olanı seçer ama 7,5 N'nin 5 N sınırını aştığını gözden kaçırır."),
("M","Sınırı yeterli bulur ama 1 N'lik bölmelerde 7,5 değerinin çizgiye denk gelmediğini atlar."),
("N","Sınırı en büyük olanı en iyi sanır; 5 N'lik bölmelerde 7,5 iki çizginin arasında kalır.")],
"K'nin ölçüm sınırı 5 N'dir, 7,5 N'yi ölçemez. M'nin çizgileri 7 ve 8'e, N'nin çizgileri 5 ve 10'a denk gelir; 7,5 arada kalır. L'nin sınırı 10 N, bir bölmesi 0,5 N'dir; 7,5 : 0,5 = 15. çizgiye tam denk gelir.",
"P18","Dinamometrelerin sınırları ve bölme değerleri yalnız tabloda verilir.",sira=True),

Q("karsilastirma","görselli","KG3","kolay","""Gökçe aynı paket lastiğini üç kez farklı kuvvetlerle çekiyor. Her çekişte lastiğin bir fotoğrafı alınıyor ve fotoğraflar işaretleniyor. Lastik kopmuyor ve bırakılınca eski boyuna dönüyor.

**Fotoğraflara göre uygulanan kuvvetler büyükten küçüğe nasıl sıralanır?**""",
"Daire - yıldız - üçgen",[
("Yıldız - üçgen - daire","Fotoğrafların soldan sağa sırasını yazar, lastiğin boylarını karşılaştırmaz."),
("Üçgen - yıldız - daire","Kısa kalan lastiğe daha büyük kuvvet uygulandığını sanır; ilişki terstir."),
("Daire - üçgen - yıldız","En çok uzayanı doğru bulur ama kalan iki fotoğraftaki boyları karıştırır.")],
"Esnek bir cisim, daha büyük kuvvetle çekilince daha çok uzar. Lastik en uzun daireli, en kısa üçgenli fotoğraftadır; yıldızlı fotoğrafta ikisinin arasındadır. Kuvvetler de büyükten küçüğe daire, yıldız, üçgen diye sıralanır.",
"P19","Lastiğin üç durumdaki boyu yalnız fotoğraflarda görülür."),

Q("karar_verme","grafikli","KG8","kolay","""Bir anaokulu, çocuklar için dolap alacak. Çekmeceler 10 N'den küçük bir kuvvetle açılabilmeli, ama kendiliğinden açılmaması için bu kuvvet 5 N'den büyük olmalıdır.

**Grafiğe göre okul hangi dolabı almalıdır?**""",
"Metal dolabı",[
("Plastik dolabı","En kolay açılanı seçer; 4 N, istenen 5 N'den küçüktür ve çekmece kendiliğinden açılabilir."),
("Cam dolabı","10 N'ye yakın değeri uygun sayar; 11 N, istenen sınırdan büyüktür."),
("Ahşap dolabı","En büyük kuvveti en güvenli sanır; 14 N çocukların açması için fazladır.")],
"Aranan değer 5 N'den büyük, 10 N'den küçük olmalıdır. Ahşap 14 N, cam 11 N ile üst sınırı aşar; plastik 4 N ile alt sınırın altındadır. Metal dolabın çekmecesi 9 N ile açılır ve iki koşulu da sağlar.",
"P20","Çekmeceleri açan kuvvetler yalnız grafikte verilir."),

Q("olcum_okuma","görselli","KG9","orta","""Bir tırmanış salonunda, ipi çeken sporcunun uyguladığı kuvvet, ibreli yuvarlak bir dinamometreyle ölçülüyor. Antrenör, ibrenin gösterdiği değeri çalışma defterine yazacak.

**Antrenör deftere hangi değeri yazmalıdır?**""",
"36 N",[
("33 N","30'dan sonraki 3 çizgiyi 1'er N sayar; bir bölme 2 N'dir."),
("34 N","30'dan sonra yalnız 2 bölme sayar; ibre üçüncü çizgidedir."),
("44 N","Bölmeleri 40'tan geriye sayar ama bulduğu 4'ü çıkarmak yerine ekler.")],
"30 ile 40 arasında 5 eşit bölme vardır; bir bölme 10 : 5 = 2 N'dir. İbre 30'dan sonraki 3. çizgidedir: 30 + 3 · 2 = 36 N. Her çizgiyi 1 N saymak yanlış sonuca götürür.",
"P21","İbrenin yeri ve bölme sayısı yalnız çizimdeki kadranda görülür.",sira=True),

Q("hata_bulma","görselli","KG11","orta","""İki kardeş, aynı elmanın dinamometreye uyguladığı kuvveti ölçüyor. Yıldızlı fotoğrafta ablanın, üçgenli fotoğrafta küçük kardeşin ölçümü görülüyor. Dinamometreler özdeş olduğu hâlde küçük kardeş daha küçük bir değer okuyor.

**Küçük kardeşin daha küçük değer okumasının nedeni nedir?**""",
"Elmayı ölçüm sırasında alttan eliyle desteklemesi",[
("Dinamometreyi ölçüm sırasında ters çevirip tutması","Dinamometrelerin duruşuna bakmaz; iki fotoğrafta da kanca aşağıdadır."),
("Elmayı kancaya sapından takıp serbest bırakması","Ablanın doğru yöntemini hata sanır; küçük kardeş elmayı serbest bırakmamıştır."),
("Dinamometreyi ablasından daha yükseğe kaldırması","Yüksekliğin ölçümü değiştirdiğini sanır; fotoğraflarda yükseklikler aynıdır.")],
"İki fotoğraf arasındaki tek fark, üçgenli fotoğrafta elmanın altında duran eldir. El elmayı yukarı doğru ittiğinden elma dinamometreyi daha az çeker ve daha küçük değer okunur. Doğru ölçümde cisim kancada serbest durmalıdır.",
"P22","İki ölçümün farkı yalnız fotoğraflar karşılaştırılarak bulunur."),

Q("surec_siralama","görselli","KG17","kolay","""Öğretmen, dinamometreyle ölçüm yapmanın dört adımını not kâğıtlarına yazıp mantar panoya karışık olarak tutturuyor. Sınıftan, notları doğru ölçüm sırasına koymasını istiyor.

**Panodaki notların doğru sırası hangisidir?**""",
"R - T - S - P",[
("T - S - R - P","Cismi astıktan sonra dinamometre seçer; seçim, ölçülecek kuvvete göre en başta yapılır."),
("R - S - T - P","Sıfırı cisim asılıyken denetler; sıfır denetimi dinamometre boşken yapılır."),
("R - T - P - S","Cismi asmadan değer okur; gösterge ancak cisim asılınca hareket eder.")],
"Önce ölçülecek kuvvete uygun dinamometre seçilir (R). Dinamometre boşken sıfırı gösterdiği denetlenir (T). Sonra cisim kancaya yavaşça asılır (S). Gösterge durunca göz hizasından değer okunur (P).",
"P23","Adımların ne olduğu yalnız panodaki notlarda yazılıdır."),

Q("oncullu","öncüllü","KG3","orta","""Bir yay fabrikası, aynı boyda ve aynı telden sarılmış ince, orta ve kalın üç yayı sınıyor. Her yaya önce 5 N, sonra 20 N kuvvet uygulanıyor. Ölçümler tabloya yazılıyor.

**Tablodaki sonuçlara göre**
I. 5 N'lik kuvvet en çok ince yayı uzatmıştır.
II. Kalın yay, 20 N'lik kuvvette esnekliğini korumuştur.
III. 20 N'lik kuvvetleri ölçmek için ince yay uygundur.

**ifadelerinden hangileri doğrudur?**""",
"I ve II",[
("Yalnız I","Kalın yayın eski boyuna döndüğünü gösteren satırı okumaz; II de doğrudur."),
("I ve III","Çok uzayan yayın her kuvvete uygun olduğunu sanır; ince yay 20 N'den sonra eski boyuna dönmemiştir."),
("II ve III","5 N'deki uzamaları karşılaştırmaz; en büyük uzama 10 cm ile ince yaydadır.")],
"I doğrudur; 5 N'de ince yay 10 cm, orta yay 4 cm, kalın yay 1 cm uzamıştır. II doğrudur; kalın yay 20 N kaldırılınca eski boyuna dönmüştür. III yanlıştır; ince yay 20 N'den sonra eski boyuna dönmediği için bu kuvveti ölçmeye uygun değildir.",
"P24","Yayların uzaması ve eski boyuna dönüp dönmediği yalnız tabloda verilir.",sira=True),
]
T+=[
Q("temsil","görselli","KG14","zor","""Bir ev eşyası firması, dolabı iten üç işçinin kuvvetlerini aynı ölçekle çizilen oklarla gösteriyor. Dinamometreyle yapılan ölçümde P kuvvetinin büyüklüğü 8 N bulunuyor.

**Aynı ölçeğe göre R ve S kuvvetlerinin büyüklükleri hangisidir?**""",
"R: 12 N, S: 24 N",[
("R: 9 N, S: 12 N","Fazla olan her kareyi 1 N sayar: 8 + 1 = 9 ve 8 + 4 = 12 bulur."),
("R: 3 N, S: 6 N","Okların kare sayısını doğrudan kuvvet olarak yazar; bir kare 1 N değildir."),
("R: 16 N, S: 24 N","R okunu P'nin iki katı sanır; R oku 4 değil 3 kare uzunluğundadır.")],
"P oku 2 kare uzunluğundadır ve 8 N'yi gösterir; bir kare 8 : 2 = 4 N'dir. R oku 3 kare olduğundan 3 · 4 = 12 N, S oku 6 kare olduğundan 6 · 4 = 24 N'dir.",
"P25","Okların kaç kare uzunluğunda olduğu yalnız çizimden sayılır."),

Q("model_benzetme","görselli","KG12","orta","""Kurtuluş, kuvveti ölçen bir alet için uygun malzeme arıyor. Dört malzemeye aynı süre kuvvet uyguluyor, sonra kuvveti kaldırıyor. Her satırda malzemenin önceki, kuvvet altındaki ve kuvvet kaldırıldıktan sonraki hâli görülüyor.

**Kurtuluş, ölçme aletinde hangi işaretli malzemeyi kullanmalıdır?**""",
"Üçgen; kuvvetle uzamış, kuvvet kalkınca eski boyuna dönmüştür.",[
("Yıldız; kuvvetle uzamış, kuvvet kalkınca uzun hâlde kalmıştır.","Yalnız uzamayı yeterli sayar; eski hâline dönmeyen malzemeyle ikinci bir ölçüm yapılamaz."),
("Daire; kuvvet altında da kuvvet kalkınca da boyu değişmemiştir.","Değişmeyen malzemeyi sağlam diye seçer; uzamayan malzeme kuvveti göstermez."),
("Kare; kuvvet altında ikiye ayrılmış, kuvvet kalkınca ayrı kalmıştır.","Kopmayı uzama sanır; kopan malzeme ölçmede kullanılamaz.")],
"Kuvvet ölçen alette malzeme, kuvvet uygulanınca belirgin biçimde uzamalı ve kuvvet kalkınca eski boyuna dönmelidir. Bu özellik esnekliktir ve üçgenli satırda görülür. Yıldızlı malzeme uzun kalmış, daireli hiç uzamamış, kareli kopmuştur.",
"P26","Malzemelerin kuvvet kalkınca nasıl göründüğü yalnız görselde vardır."),

Q("karar_verme","tablolu","KG13","zor","""Bir çiftlikte meyve toplayan robotun parmakları, tuttuğu meyveye ayarlanan büyüklükte kuvvet uyguluyor. Kuvvet küçük kalırsa meyve düşüyor, fazla olursa eziliyor. Çiftçi, tablodaki üç meyve için ayarı hiç değiştirmeden aynı kuvveti kullanmak istiyor.

**Robotun ayarlanması gereken kuvvet kaç N olabilir?**""",
"4",[
("2","Yalnız limonun ve çileğin alt sınırına bakar; 2 N'de domates düşer."),
("6","Domates ile limona uyar; 6 N, çileğin en çok 4 N olan sınırını aşar ve çilek ezilir."),
("9","Yalnız limona uygun bir değer seçer; 9 N'de çilek de domates de ezilir.")],
"Çilek için 1-4 N, domates için 3-8 N, limon için 2-20 N uygundur. Üçüne birden uyan kuvvet en az 3 N, en çok 4 N olmalıdır. Seçeneklerdeki değerlerden yalnız 4 N bu aralıktadır.",
"P27","Meyvelerin alt ve üst kuvvet sınırları yalnız tabloda verilir.",sira=True),

Q("karsilastirma","görselli","KG3","kolay","""Bir jimnastik salonunda üç sporcu, birbirinin aynısı üç trambolinin ortasında kımıldamadan duruyor. Trambolinlerin esnek örtüleri farklı miktarda çöküyor.

**Örtüsüne en küçük kuvveti uygulayan sporcu hangi işaretli trambolindedir?**""",
"Daireli trambolinde",[
("Yıldızlı trambolinde","Soldaki ilk sporcuyu seçer; onun örtüsü daireli trambolindekinden daha çok çökmüştür."),
("Üçgenli trambolinde","En çok çöken örtüye en küçük kuvvetin uygulandığını sanır; ilişki terstir."),
("Yıldızlı ve daireli trambolinlerde","Yalnız üçgenli trambolinin farkını görür; kalan iki örtünün çökmesi eşit değildir.")],
"Örtüler özdeş olduğu için daha büyük kuvvet örtüyü daha çok çökertir. Görselde en az çöken örtü daireli trambolindedir; oradaki sporcu en küçük kuvveti uygular. En büyük kuvvet ise üçgenli trambolindedir.",
"P28","Örtülerin ne kadar çöktüğü yalnız görselde görülür."),

Q("karsilastirma","görselli","KG1","orta","""Bir halı mağazasında dört rulonun dinamometreye uyguladığı kuvvet ölçülüyor. Görevli, dört sonucu aynı ölçeğin üzerine harflerle işaretliyor. Müşteri, uyguladıkları kuvvetlerin farkı 3 N olan iki ruloyu istiyor.

**Müşterinin istediği iki rulo hangileridir?**""",
"K ve L",[
("L ve M","Yan yana duran işaretleri seçer; 6 − 5 = 1 N'dir."),
("M ve P","İki işaret arasındaki boş çizgileri sayar ve 3 bulur; fark 10 − 6 = 4 N'dir."),
("K ve M","2 ile 6'nın arasında kalan üç sayıyı sayar; oysa fark 6 − 2 = 4 N'dir.")],
"Ölçekten K 2 N, L 5 N, M 6 N, P 10 N okunur. K ile L'nin farkı 5 − 2 = 3 N'dir. L ile M arasında 1 N, K ile M ve M ile P arasında 4 N fark vardır.",
"P29","Ruloların kuvvet değerleri yalnız ölçekteki işaretlerden okunur."),

Q("deney_tasarimi","görselli","KG11","orta","""İki öğrenci grubu, aynı oyuncak kamyonu masanın üzerinde çekerek uyguladıkları kuvveti ölçüyor. Kamyonlar okların gösterdiği yönde ilerliyor. Yıldızlı grubun göstergesi rahatça hareket ederken üçgenli grubun göstergesi gövdeye sürtünüp takılıyor.

**Üçgenli grubun düzgün bir ölçüm yapması için neyi değiştirmesi gerekir?**""",
"Dinamometreyi, kamyonu çektiği doğrultuda düz tutmalıdır.",[
("Dinamometreyi, kamyonun yanına koyup kancasını boş bırakmalıdır.","Dinamometrenin kuvveti kendiliğinden ölçtüğünü sanır; kanca kamyona takılı olmalıdır."),
("Dinamometrenin kancasını, kamyon yerine masaya takmalıdır.","Kuvvetin hangi cisme uygulandığını karıştırır; ölçülen, kamyonu çeken kuvvettir."),
("Dinamometreyi, ölçüm sürerken sağa sola hızla sallamalıdır.","Sallamanın takılmayı çözeceğini sanır; gösterge sallanırken değer okunamaz.")],
"Yıldızlı grubun dinamometresi kamyonun çekildiği doğrultudadır; yay düzgün uzar. Üçgenli grubun dinamometresi çekme yönüne göre eğri durduğundan yay gövdeye sürtünür ve gösterge takılır. Dinamometre, uygulanan kuvvetin doğrultusunda düz tutulmalıdır.",
"P30","Dinamometrelerin çekme yönüne göre duruşu yalnız görselde görülür."),

Q("hipotez_sinama","tablolu","KG10","zor","""Bir araştırma kulübünde Nehir, "Boyutu büyük olan cisim dinamometreye her zaman daha büyük kuvvet uygular." diyor. Kulüp dört cismin uzunluğunu ve dinamometreye uyguladığı kuvveti ölçüyor.

**Hangi iki cismin karşılaştırılması Nehir'in görüşünü çürütür?**""",
"Strafor levha ile çekiç",[
("Kaşık ile çekiç","Uzun olan çekiç daha büyük kuvvet uygular; bu çift görüşle uyuşur, onu çürütmez."),
("Strafor levha ile tahta kalas","Uzun olan kalas daha büyük kuvvet uygular; bu çift de görüşle uyuşur."),
("Kaşık ile tahta kalas","En küçükle en büyüğü seçer; uzun olan kalas yine daha büyük kuvvet uygulamıştır.")],
"\"Her zaman\" diyen bir görüşü tek bir ters örnek çürütür. Strafor levha 60 cm, çekiç 30 cm'dir; ama levha 1 N, çekiç 7 N uygular. Büyük olan cisim daha küçük kuvvet uyguladığı için görüş yanlıştır. Öteki çiftlerde uzun olan daha büyük kuvvet uygular.",
"P31","Cisimlerin boyu ve uyguladıkları kuvvetler yalnız tabloda verilir."),

Q("hata_bulma","görselli","KG4","orta","""Defterine "Masa, 30 N büyüklüğünde bir kuvvetle doğuya itiliyor." yazan Yonca, bu kuvveti kareli kâğıtta bir okla gösteriyor. Sıra arkadaşı, çizimin cümleye uymadığını söylüyor.

**Yonca çizimini nasıl düzeltmelidir?**""",
"Oku sağa çevirip 3 kare uzunluğunda çizmelidir.",[
("Oku sağa çevirip 2 kare uzunluğunda çizmelidir.","Yalnız yönü düzeltir; 2 kare 20 N'yi gösterir."),
("Okun yönünü koruyup 3 kare uzunluğunda çizmelidir.","Yalnız büyüklüğü düzeltir; ok hâlâ batıyı gösterir."),
("Okun yönünü koruyup 30 kare uzunluğunda çizmelidir.","Bir kareyi 1 N sanır; çizimde bir kare kenarı 10 N'yi gösterir.")],
"Ölçekte bir kare kenarı 10 N'dir; 30 N için ok 3 kare uzunluğunda olmalıdır. Doğu sağ taraftadır, ok ise sola doğru çizilmiştir. Yonca hem yönü sağa çevirmeli hem uzunluğu 2 kareden 3 kareye çıkarmalıdır.",
"P32","Okun yönü, uzunluğu ve ölçek yalnız çizimde verilir."),

Q("olcum_okuma","bağlam","KG6","zor","""Bir kuyumcunun eski dinamometresinde yalnız 0 ve 30 sayıları okunuyor, aradakiler silinmiş. İki sayı arasında 15 eşit bölme var. Kuyumcu bir kasa asınca gösterge 0'dan sonraki 9. çizgide duruyor.

**Kasanın dinamometreye uyguladığı kuvvet kaç N'dir?**""",
"18",[
("4,5","Bir bölmeyi 15 : 30 = 0,5 N bulur; bölme işlemini ters kurar."),
("9","Çizgi sayısını doğrudan kuvvet olarak yazar; bir bölme 1 N değildir."),
("12","Göstergeden 30'a kadar kalan 6 bölmeyi sayar: 6 · 2 = 12; bunu 30'dan çıkarmayı unutur.")],
"0 ile 30 N arası 15 eşit bölmedir; bir bölme 30 : 15 = 2 N'dir. Gösterge 9. çizgide olduğundan kuvvet 9 · 2 = 18 N'dir. 30'dan geriye 6 bölme gidilirse de 30 − 12 = 18 N bulunur.",sira=True),

Q("tanim","bağlam","KG8","kolay","""Kuvvet, büyüklüğü ölçülebilen bir niceliktir.

**Kuvvetin ölçüldüğü araç ve kuvvetin birimi hangisinde birlikte doğru verilmiştir?**""",
"Dinamometre - Newton (N)",[
("Dinamometre - kilogram (kg)","Aracı doğru bulur ama kütle birimini kuvvet birimi sanır."),
("Eşit kollu terazi - Newton (N)","Birimi doğru bulur ama kütle ölçen aracı seçer."),
("Termometre - derece (°C)","Sıcaklığın aracını ve birimini kuvvetinkiyle karıştırır.")],
"Kuvvetin büyüklüğü dinamometreyle ölçülür ve Newton (N) birimiyle yazılır. Eşit kollu terazi kütleyi ölçer, kütlenin birimi kilogramdır. Termometre ise sıcaklığı ölçer.",baglam=False),

Q("gorus_degerlendirme","uzun şıklı","KG9","orta","""Yeni gelen bir öğrenci, "Kuvvet gözle görülmüyor; o zaman büyüklüğünü kimse bilemez." diyor. Sınıf arkadaşları, kuvvetin büyüklüğünün nasıl belirlendiğini anlatarak ona yanıt vermek istiyor.

**Öğrenciye verilecek en uygun yanıt hangisidir?**""",
"Kuvvetin dinamometredeki yayı ne kadar uzattığına bakılır ve büyüklüğü N ile yazılır.",[
("Kuvveti uygulayan kişiye ne kadar yorulduğu sorulur ve büyüklüğü çok ya da az diye yazılır.","Kişiden kişiye değişen duyguyu ölçüm sanır; ölçüm için araç ve birim gerekir."),
("Kuvvetin uygulandığı cismin boyuna bakılır ve büyüklüğü cm ile yazılır.","Cismin uzunluğunu kuvvet sanır; cm uzunluk birimidir."),
("Kuvvetin uygulandığı süreye bakılır ve büyüklüğü saniye ile yazılır.","Kuvvetin süresini büyüklüğü sanır; saniye zaman birimidir.")],
"Kuvvetin kendisi görülmez ama etkisi görülür. Dinamometrede kuvvet yayı uzatır; gösterge bu uzamayı N cinsinden bir sayıya çevirir. Böylece kuvvet, dinamometreyle ölçülen ve Newton ile yazılan bir büyüklük olarak tanımlanır."),

Q("olumsuz_kok","bağlam","KG8","kolay","""Bir ailenin pazar günü şöyle geçiyor: Anne salıncağı ileri doğru sallıyor, dede kuyudan ipe bağlı kovayı yukarı alıyor, çocuk uçurtmasının ipine asılıyor, baba halının ucundan tutup onu kendine doğru sürüklüyor.

**Aile üyelerinden hangisinin uyguladığı kuvvet çekme <u>değildir</u>?**""",
"Annenin salıncağa uyguladığı",[
("Dedenin kovanın ipine uyguladığı","Yukarı doğru uygulanan kuvveti itme sanır; ip, dedeye doğru çekilmektedir."),
("Çocuğun uçurtmanın ipine uyguladığı","İpin havada olmasına bakar; çocuk ipi kendine doğru çekmektedir."),
("Babanın halıya uyguladığı","Halının yerde kaymasını itme sanır; halı babaya doğru gelmektedir.")],
"İtmede cisim, kuvveti uygulayandan uzaklaştırılır; çekmede ona doğru getirilir. Anne salıncağı kendinden uzağa, ileri doğru ittiği için onun kuvveti çekme değil itmedir. Kova, uçurtma ipi ve halı ise kuvveti uygulayan kişiye doğru çekilir."),

Q("varsayim","bağlam","KG5","orta","""Merakı bitmeyen Batu, bozuk bir dinamometrenin yayını çıkarıp yerine aynı boyda, uzamayan bir demir çubuk takıyor. Sonra kancaya önce bir anahtarlık, ardından dolu bir su şişesi asıyor.

**Batu'nun ölçümlerinde gösterge nasıl davranır?**""",
"İki ölçümde de sıfırın yanında kalır.",[
("İki ölçümde de en alt çizgiye iner.","Demirin sert olmasını büyük kuvvet sanır; uzamayan çubuk göstergeyi aşağı taşımaz."),
("Anahtarlıkta şişedekinden daha aşağı iner.","Küçük kuvvetin çubuğu daha çok uzatacağını sanır; çubuk ikisinde de uzamaz."),
("Şişede anahtarlıktakinden daha aşağı iner.","Yaylı dinamometredeki davranışı bekler; burada uzayacak esnek parça yoktur.")],
"Dinamometrede göstergeyi hareket ettiren, yayın uzamasıdır. Demir çubuk bu kuvvetlerle gözle görülür biçimde uzamadığı için gösterge iki ölçümde de yerinde kalır. Bu yüzden dinamometrede esnek bir yay kullanılır."),

Q("oncullu","öncüllü","KG18","kolay","""Trafik müzesindeki bir panoda, bozulan arabayı iten iki kişinin fotoğrafı ve altında kuvvetle ilgili üç bilgi bulunuyor.

**Panoda yazan**
I. Kuvvetin bir büyüklüğü vardır.
II. Kuvvetin bir yönü vardır.
III. Kuvvet yalnızca hareket eden cisimlere uygulanabilir.

**bilgilerinden hangileri doğrudur?**""",
"I ve II",[
("Yalnız II","Kuvvetin ölçülebilen bir büyüklüğü olduğunu unutur; I de doğrudur."),
("I ve III","Duran cisme kuvvet uygulanamayacağını sanır; duran araba da itilebilir."),
("I, II ve III","Üçüncü bilgiyi denetlemeden kabul eder; duran bir duvara da kuvvet uygulanabilir.")],
"I doğrudur; kuvvetin büyüklüğü dinamometreyle ölçülür. II doğrudur; kuvvet sağa, sola, yukarı ya da başka bir yöne doğru uygulanır. III yanlıştır; duran bir araba ya da duvar da itilebilir.",sira=True),

Q("oncullu","öncüllü","KG11","zor","""Bir turizm firması, sınırı 20 N olan bir dinamometreyle çantaları denetliyor. Bir çanta asılınca gösterge en alt çizgiye dayanıyor. Görevli kayda "Çantanın uyguladığı kuvvet tam 20 N'dir." yazıyor.

**Bu ölçümle ilgili**
I. Çantanın uyguladığı kuvvet 20 N'den büyük olabilir.
II. Ölçüm, sınırı daha büyük bir dinamometreyle yinelenmelidir.
III. Çanta çıkarılınca göstergenin sıfıra dönüp dönmediğine bakılmalıdır.

**değerlendirmelerinden hangileri uygundur?**""",
"I, II ve III",[
("Yalnız I","Kuşkuyu görür ama ne yapılacağını düşünmez; ölçüm yinelenmeli ve yay denetlenmelidir."),
("I ve II","Yayın zarar görmüş olabileceğini unutur; sınırı aşılan yay eski boyuna dönmeyebilir."),
("II ve III","Göstergenin dayandığı değeri kesin sonuç sanır; gösterge daha aşağı inemediği için kuvvet daha büyük olabilir.")],
"I uygundur; gösterge en alttan öteye gidemediğinden kuvvet 20 N'den büyük olabilir. II uygundur; sınırı büyük bir dinamometre gerçek değeri gösterir. III uygundur; sınırı aşılan yay esnekliğini kaybetmiş olabilir, bu durumda boşken sıfırı göstermez.",sira=True),

Q("karsilastirma","bağlam","KG6","zor","""Bir akvaryumcu, içinde su bulunan kovayı dinamometreye asınca 9 N okuyor. Kovaya birbirinin aynısı 4 süs taşı bırakıyor ve kovadan su taşmıyor. Gösterge bu kez 17 N'yi gösteriyor.

**Bir süs taşı, dinamometrenin gösterdiği değeri kaç N artırmıştır?**""",
"2",[
("4","Taş sayısını kuvvet sanır; 4, kovaya bırakılan taşların sayısıdır."),
("4,25","Kovanın ilk değerini çıkarmadan böler: 17 : 4 = 4,25."),
("8","Dört taşın birlikte yaptığı artışı yazar, bir taş için bölmeyi unutur.")],
"Taşlar konunca değer 9 N'den 17 N'ye çıkmıştır; artış 17 − 9 = 8 N'dir. Taşlar özdeş olduğundan bir taşın payı 8 : 4 = 2 N'dir. 17'yi doğrudan 4'e bölmek, kova ile suyun uyguladığı kuvveti de taşlara vermek olur.",sira=True),

Q("deney_tasarimi","bağlam","KG11","zor","""Bir öğrenci, "Yayın kalınlığı, uzama miktarını etkiler mi?" sorusunu araştırıyor. Elinde aynı cins telden, farklı boy ve kalınlıkta yaylar ile 2 N ve 5 N'lik kuvvet uygulayan cisimler var. Adil bir deney için yalnız bir özelliği farklı iki düzenek kuracak.

**Öğrenci hangi iki düzeneği karşılaştırmalıdır?**""",
"10 cm'lik ince yay ve 10 cm'lik kalın yay; ikisinde de 2 N",[
("10 cm'lik ince yay ve 20 cm'lik kalın yay; ikisinde de 2 N","Kalınlıkla birlikte yayın boyunu da değiştirir; uzama farkının nedeni anlaşılmaz."),
("10 cm'lik ince yayda 2 N, 10 cm'lik kalın yayda 5 N","Kalınlıkla birlikte kuvveti de değiştirir; fark kuvvetten de gelebilir."),
("10 cm'lik iki ince yay; birinde 2 N, ötekinde 5 N","Kuvvetin etkisini araştırır; yayların kalınlığı aynı olduğundan sorusuna yanıt alamaz.")],
"Araştırılan özellik kalınlık olduğu için yalnız kalınlık farklı olmalı, yayın boyu ve uygulanan kuvvet aynı kalmalıdır. Bu koşulu, aynı boydaki ince ve kalın yaya 2 N uygulanan çift sağlar. Öteki çiftlerde ya başka bir özellik de değişir ya da kalınlık hiç değişmez."),

Q("neden_sonuc","uzun şıklı","KG17","zor","""Eski bir köyde halat çekme yarışını izleyen iki kişi, kazanan takımın kuvvetini farklı anlatıyor. Biri "On boğa kadar güçlü çektiler.", öteki "Rüzgâr gibi çektiler." diyor. Köyün öğretmeni, kuvvetlerin her yerde aynı birimle yazılması gerektiğini söylüyor.

**Öğretmenin bu görüşünün en güçlü gerekçesi hangisidir?**""",
"Ortak birim kullanılırsa farklı yerlerde ölçülen kuvvetler karşılaştırılabilir.",[
("Ortak birim kullanılırsa uygulanan kuvvetin büyüklüğü kendiliğinden artar.","Birimin kuvveti değiştirdiğini sanır; birim yalnız ölçümün nasıl yazılacağını belirler."),
("Ortak birim kullanılırsa kuvveti ölçmek için araca gerek kalmaz.","Birim ile aracı karıştırır; Newton cinsinden değer yine dinamometreyle bulunur."),
("Ortak birim kullanılırsa bütün takımlar eşit kuvvet uygulamış sayılır.","Aynı birimin aynı değer demek olduğunu sanır; sayılar farklı olabilir.")],
"\"Boğa kadar\" ya da \"rüzgâr gibi\" sözleri herkese göre değişir; bunlarla iki yarış karşılaştırılamaz. Kuvvetler dinamometreyle ölçülüp Newton (N) ile yazılırsa başka yerdeki ölçümlerle karşılaştırılabilir. Birim, kuvvetin büyüklüğünü değiştirmez."),

Q("hipotez_sinama","bağlam","KG10","zor","""Bir tartışmada Gamze, "Bir cisme kuvvet uygulanırsa o cisim mutlaka harekete geçer." diyor. Arkadaşları, yanıldığını göstermek için günlük yaşamdan bir örnek arıyor.

**Hangi örnek Gamze'nin düşüncesini çürütür?**""",
"Çocuk duvarı bütün gücüyle iter, duvar yerinde durur.",[
("Kaleci, topa vurur ve top sahanın ortasına gider.","Kuvvetin harekete geçirdiği bir örnek verir; bu durum düşünceyle uyuşur."),
("Rüzgâr, duran yaprağı iter ve yaprak sürüklenir.","Yine harekete geçen bir cisim seçer; bu örnek düşünceyi destekler."),
("Market arabası, kimse dokunmadığı için yerinde durur.","Kuvvet uygulanmayan bir cismi seçer; düşünce, kuvvet uygulanan cisimlerle ilgilidir.")],
"Gamze'nin düşüncesini çürütmek için kuvvet uygulandığı hâlde hareket etmeyen bir cisim gerekir. Çocuk duvara kuvvet uygular ama duvar yerinden oynamaz. Top ve yaprak örnekleri düşünceye uyar; market arabası örneğinde ise itme ya da çekme yoktur."),

Q("eksik_bilgi","bağlam","KG9","kolay","""Bir film setinde sahne sorumlusu, yardımcısına telsizle sesleniyor: "Dekordaki kapıya 25 N'lik kuvvet uygula!" Yardımcı, kapıyı itecek mi çekecek mi, hangi tarafa hareket ettirecek, bilemiyor.

**Yardımcının işi doğru yapması için kuvvetle ilgili hangi bilgi eksiktir?**""",
"Kuvvetin yönü",[
("Kuvvetin birimi","Cümlede N yazıldığını gözden kaçırır; birim verilmiştir."),
("Kuvvetin büyüklüğü","25 sayısının büyüklüğü bildirdiğini gözden kaçırır; büyüklük verilmiştir."),
("Kuvveti ölçen araç","Ölçme aracını, kuvvetin özelliği sanır; araç yazılsa da kapının ne tarafa gideceği bilinmez.")],
"Sahne sorumlusu kuvvetin büyüklüğünü (25) ve birimini (N) söylemiştir. Yardımcı ise kapıyı hangi tarafa hareket ettireceğini bilmemektedir. Kuvveti tam anlatmak için büyüklüğün yanında yönü de belirtilmelidir."),

Q("karar_verme","bağlam","KG13","zor","""Bir gezi grubu, ölçüm sınırı 20 N olan dinamometreye bir file asıyor. Boş file 2 N'lik kuvvet uyguluyor. Fileye konacak her portakal paketi, okunan değeri 5 N artırıyor.

**Dinamometrenin sınırı aşılmadan fileye en çok kaç paket konabilir?**""",
"3",[
("2","İki pakette 12 N bulup durur; bir paket daha konunca 17 N olur ve sınır aşılmaz."),
("4","Boş filenin 2 N'sini unutur: 20 : 5 = 4 bulur, oysa toplam 22 N olur."),
("10","Paketin yerine filenin değerini kullanır: 20 : 2 = 10 bulur.")],
"File 2 N uygular; paketler için 20 − 2 = 18 N kalır. 3 paket 3 · 5 = 15 N ekler, toplam 17 N olur ve sınır aşılmaz. 4 pakette toplam 22 N olur ve 20 N'lik sınır aşılır.",sira=True),

Q("tanim","bağlam","KG12","kolay","""Edebiyat ve fen öğretmenleri aynı sözcüğün iki ayrı anlamını konuşuyor. "Kuvvet" sözcüğü günlük dilde başka, fen dersinde başka anlamda kullanılabiliyor.

**Hangi cümlede "kuvvet" fen dersindeki anlamıyla kullanılmıştır?**""",
"Kapıyı açmak için kola küçük bir kuvvet uyguladı.",[
("Dedemin hafızası bu yaşta bile çok kuvvetli.","İyi hatırlamayı kuvvet sanır; burada itme ya da çekme yoktur."),
("Bu ilacın kuvveti ağrıyı hemen dindirdi.","İlacın etkisini kuvvet sanır; bir cisim itilip çekilmemektedir."),
("Yazarın kalemi çok kuvvetli, herkes onu okuyor.","Yazma becerisini kuvvet sanır; sözcük mecaz anlamdadır.")],
"Fen dersinde kuvvet, bir cismi itme ya da çekmedir. Kapının kolu itilir ya da çekilir; bu etki dinamometreyle ölçülebilir. Hafıza, ilaç ve yazarlıkla ilgili cümlelerde ise \"güçlü, etkili\" anlamı vardır."),

Q("surec_siralama","bağlam","KG15","orta","""Bir balıkçı teknesinde Tarık, ağa uygulanan kuvveti ölçüyor. Tekne sallandığı için gösterge sürekli oynuyor. Tarık arka arkaya üç değer okuyor: 24 N, 31 N ve 25 N. Hava durgunlaşınca iki ölçüm daha yapıyor ve ikisinde de 25 N okuyor.

**Tarık defterine ne yazarsa ölçümünü en güvenilir biçimde bildirmiş olur?**""",
"25 N; gösterge durgunken yapılan ölçümler birbirini tutmuştur.",[
("31 N; en büyük değer, kuvvetin en doğru ölçülen değeridir.","Büyük sayıyı doğru sayar; bu değer tekne sallanırken okunmuştur ve ötekilere uymaz."),
("24 N; ilk okunan değer, sonrakilerden daha güvenilirdir.","İlk ölçümü üstün tutar; o sırada gösterge oynamaktaydı."),
("80 N; üç değerin toplamı, ağa uygulanan bütün kuvveti verir.","Aynı kuvvetin yinelenen ölçümlerini toplar; ölçümü yinelemek kuvveti artırmaz.")],
"Değer, gösterge durduktan sonra okunmalıdır. Hava durgunken yapılan iki ölçüm de 25 N'dir ve birbirini tutar. 31 N, göstergenin oynadığı anda okunmuştur. Aynı kuvvet yinelenerek ölçüldüğü için değerler toplanmaz."),

Q("arac_secimi","uzun şıklı","KG17","orta","""Bir fuarda iki dinamometre tanıtılıyor. Birincisi eczanelerde küçük kutuları, ikincisi limanlarda dolu çuvalları ölçmek için üretilmiş. Ziyaretçi, iki dinamometrenin içindeki yayların neden aynı olmadığını soruyor.

**Firma görevlisinin vereceği doğru yanıt hangisidir?**""",
"Çuvallar büyük kuvvet uygular; limandakinin yayı daha kalın yapılmıştır.",[
("Çuvallar büyük kuvvet uygular; limandakinin yayı daha ince yapılmıştır.","İnce yayın daha dayanıklı olduğunu sanır; ince yay büyük kuvvette esnekliğini kaybedebilir."),
("Kutular küçük kuvvet uygular; eczanedekinin yayı daha kalın yapılmıştır.","Kalın yayın küçük kuvvetle de kolay uzadığını sanır; gösterge neredeyse hiç oynamaz."),
("Kutular küçük yer kaplar; eczanedekinin yayı uzamayacak biçimde yapılmıştır.","Yayın uzamasını gereksiz sanır; uzamayan yayla hiçbir kuvvet ölçülemez.")],
"Dinamometrenin yayı, ölçülecek kuvvete göre seçilir. Dolu çuvalın uyguladığı büyük kuvvet için kalın, zor uzayan bir yay gerekir. Küçük kutular için ise küçük kuvvetle de belirgin uzayan ince bir yay uygundur."),

Q("temsil","bağlam","KG7","kolay","""Telefonda konuşan Defne, bahçedeki ölçümünü şöyle anlatıyor: "Kovayı, on iki Newton büyüklüğünde bir kuvvetle yukarı doğru çektim." Arkadaşı bu ölçümü defterine en kısa biçimde yazmak istiyor.

**Arkadaşının yazması gereken doğru not hangisidir?**""",
"12 N, yukarı",[
("12 kg, yukarı","Newton yerine kütle birimini yazar; Newton'un kısaltması N'dir."),
("12 N, aşağı","Kovanın aşağıda durmasına bakar; kuvvet yukarı doğru uygulanmıştır."),
("12 m, yukarı","Kovanın çıktığı yolu düşünüp uzunluk birimi yazar; ölçülen, kuvvettir.")],
"Defne kuvvetin büyüklüğünü on iki Newton, yönünü yukarı olarak bildirmiştir. Newton'un kısaltması N olduğundan kısa not \"12 N, yukarı\" olmalıdır. kg kütlenin, m uzunluğun birimidir."),
]
O=[
A("belirle","kolay","""Bir fen öğretmeni, eskiyen bir dinamometrenin önünü keserek içini görünür duruma getiriyor. Dört parçanın yanına renkli işaretler koyuyor.""",[
("**Yıldız ve üçgen işaretli parçaların adlarını belirleyiniz.**","Yıldız: yay. Üçgen: gösterge (ibre).",2,"Her doğru ad 1 puandır. Yay için \"yaylı tel\" kabul edilir; göstergeye \"ölçek\" diyen cevap almaz."),
("**Kancaya bir cisim asıldığında bu iki parçada neler olacağını sırasıyla açıklayınız.**","Cisim kancayı çeker; esnek yay uzar. Yayın ucuna bağlı gösterge de aşağı iner ve ölçekte kuvvetin büyüklüğünü gösteren çizgide durur.",4,"Yayın uzadığını yazmak 2 puan, göstergenin yayla birlikte hareket edip ölçekte bir değer gösterdiğini yazmak 2 puandır. Yalnız \"değer artar\" diyen cevap 1 puan alır.")],
"P33","Hangi işaretin hangi parçayı gösterdiği yalnız görselde görülür."),
A("veriyi yorumla","orta","""Okulda tekerlekli sandalye kullanan bir öğrenci için kapıların kolay açılması isteniyor. Öğrenci meclisi, üç kapıyı açmak için gereken kuvveti dinamometreyle üçer kez ölçüyor.""",[
("**En kolay ve en zor açılan kapıyı tablodaki değerleri kullanarak belirleyiniz.**","En kolay açılan kantin kapısı (iki ölçümde 8 N), en zor açılan spor salonu kapısıdır (yaklaşık 27 N).",3,"Her doğru kapı 1 puan, en az bir kapı için tablodan değer yazmak 1 puandır."),
("**Yinelenmesi gereken ölçümü bulup nedenini açıklayınız.**","Kantin kapısının 2. ölçümü (15 N) yinelenmelidir. Aynı kapının öteki iki ölçümü 8 N'dir; 15 N bunlardan çok farklıdır.",4,"Ölçümü doğru bulmak 2 puan, aynı kapının öteki ölçümleriyle karşılaştırmak 2 puandır. Spor salonu kapısını yalnız en büyük değer olduğu için seçen cevap puan almaz.")],
"P34","Kapıların ölçüm sonuçları yalnız tabloda verilir."),
A("hatayı düzelt","orta","""Laboratuvarda çalışan bir öğrenci, cam kavanozun dinamometreye uyguladığı kuvveti ölçmeye çalışıyor. Öğretmeni, bu ölçümün doğru sonuç vermeyeceğini söylüyor.""",[
("**Öğrencinin ölçüm sırasında yaptığı iki hatayı belirleyiniz.**","1) Kavanozun altı masaya değiyor, kavanoz serbest asılı değil. 2) Öğrenci ölçeğe göz hizasından değil, aşağıdan bakıyor.",4,"Her hata 2 puandır. Yalnız \"yanlış tutuyor\" ya da \"yanlış bakıyor\" gibi yeri belirtilmeyen cevap 1 puan alır."),
("**Bu hatalardan birinin okunan değeri nasıl etkilediğini açıklayınız.**","Kavanoz masaya değdiği için masa kavanozu taşır, kavanoz dinamometreyi daha az çeker ve olduğundan küçük değer okunur. (Ya da: Aşağıdan bakınca gösterge yanlış çizginin karşısında görünür, yanlış değer okunur.)",3,"Nedeni yazıp değerin nasıl değiştiğini belirtmeyen cevap 2 puan; yalnız \"değer yanlış çıkar\" diyen cevap 1 puan alır.")],
"P35","Kavanozun masaya değmesi ve bakış yönü yalnız görselde görülür."),
A("tahmin et","orta","""Bir yay üreticisi, dinamometrelerde kullanacağı yaya farklı cisimler asıyor ve yayın uzamasını grafiğe işliyor. Yay, 12 N'ye kadar aynı düzenle uzamayı sürdürüyor.""",[
("**4 N'lik kuvvetin yayı kaç santimetre uzattığını grafikten belirleyiniz.**","4 N'lik kuvvet yayı 3 cm uzatır.",1,"Kısmi puan yoktur; birimi yazılmayan \"3\" cevabı kabul edilir."),
("**10 N'lik kuvvette yayın kaç santimetre uzayacağını, grafikteki düzeni göstererek tahmin ediniz.**","Her 2 N'de uzama 1,5 cm artmaktadır. 8 N'de 6 cm olduğuna göre 10 N'de 6 + 1,5 = 7,5 cm uzar.",4,"Her 2 N'de 1,5 cm artışı yazan cevap 2 puan; düzeni doğru kullanıp toplamada hata yapan cevap 3 puan alır. İşlemsiz \"7,5 cm\" cevabı 2 puandır."),
("**Bu yaya 40 N'lik bir cisim asılmasının neden uygun olmayacağını açıklayınız.**","40 N, yayın 12 N olan sınırından çok büyüktür. Yay aşırı uzar, esnekliğini kaybeder ve eski boyuna dönmeyebilir; bundan sonraki ölçümler yanlış olur.",3,"Sınırın aşıldığını yazmak 1 puan, yayın eski boyuna dönemeyeceğini ya da bozulacağını yazmak 2 puandır.")],
"P36","Kuvvet ile uzama arasındaki düzen yalnız grafikten okunur."),
A("deney kur","zor","""İpek, okuldaki cam kapıyı aynı yükseklikteki üç tutamaktan da çekebileceğini görüyor. "Kapıyı hangi tutamaktan açmak için daha küçük kuvvet gerekir?" sorusunu dinamometreyle araştırmak istiyor.""",[
("**İpek'in araştırma sorusuna yanıt verecek bir deneyi adım adım yazınız.**","Dinamometrenin sıfırı gösterdiği denetlenir. Kanca yıldızlı tutamağa takılır, dinamometre kapıya dik çekilir ve kapı hareket etmeye başladığı andaki değer yazılır. Aynı işlem üçgenli ve daireli tutamakta yinelenir. Değerler karşılaştırılır.",5,"Üç tutamakta da ölçüm yapılması 2 puan, kapının açılmaya başladığı değerin okunması 1 puan, sıfır denetimi 1 puan, sonuçların karşılaştırılması 1 puandır."),
("**Ölçümlerin adil olması için aynı tutulması gereken iki özelliği yazınız.**","Aynı kapı kullanılmalı, dinamometre hep aynı yönde (kapıya dik) çekilmeli, kapı aynı kapalı konumdan başlamalı, aynı dinamometre kullanılmalıdır. (İkisi yeterlidir.)",2,"Her uygun özellik 1 puandır. \"Tutamak aynı kalmalı\" yazan cevap puan almaz, çünkü değiştirilen özellik tutamağın yeridir.")],
"P37","Tutamakların menteşeye göre yeri yalnız görselde görülür."),
A("iddiayı sına","orta","""Bir spor salonunda iki arkadaş konuşuyor.
Çağan: "Ben ipi çekerken daha çok yoruldum, demek ki uyguladığım kuvvet seninkinden büyüktü."
Beste: "Yorulmak ölçü olmaz. Kuvvetlerimizi karşılaştırmanın başka bir yolu var."
Dinamometreyle ölçüm yapınca Çağan'ın 45 N, Beste'nin 60 N kuvvet uyguladığı görülüyor.""",[
("**Çağan'ın düşüncesinin doğru olup olmadığını ölçüm sonuçlarını kullanarak değerlendiriniz.**","Doğru değildir. Beste 60 N, Çağan 45 N uygulamıştır; Beste'nin kuvveti 15 N daha büyüktür. Daha çok yorulmak daha büyük kuvvet uygulandığını göstermez.",4,"İki değeri karşılaştırıp Beste'nin kuvvetinin büyük olduğunu yazan cevap 2 puan; bunu \"yorulmak ölçü değildir\" düşüncesine bağlayan cevap 4 puan alır."),
("**Kuvveti ölçerek belirtmenin yorgunlukla anlatmaya göre iki üstünlüğünü yazınız.**","Sonuç sayı ve birimle (N) yazılır, kişiden kişiye değişmez. Farklı kişilerin ya da farklı yerlerin ölçümleri karşılaştırılabilir, ölçüm yinelenip denetlenebilir. (İkisi yeterlidir.)",2,"Her üstünlük 1 puandır. \"Daha iyidir\", \"daha bilimseldir\" gibi açıklaması olmayan sözler puan almaz.")]),
A("eşleştir ve gerekçelendir","orta","""Bir okulun fen odasında dış görünüşü aynı ama yayları farklı üç dinamometre var. Öğrenciler; okul çantası, patates çuvalı ve kalemtıraşın uyguladığı kuvvetleri ölçecek.""",[
("**Her cisim için kullanılması gereken dinamometreyi işaretiyle belirleyiniz.**","Patates çuvalı: yıldızlı (en kalın yay). Okul çantası: daireli (orta kalınlıkta yay). Kalemtıraş: üçgenli (en ince yay).",3,"Her doğru eşleştirme 1 puandır."),
("**Kalemtıraş yıldızlı dinamometreye asılsaydı ölçümde yaşanacak sorunu açıklayınız.**","Yıldızlı dinamometrenin yayı çok kalındır, küçük kuvvetle neredeyse hiç uzamaz. Gösterge sıfırın yanında kalır ve kalemtıraşın uyguladığı kuvvet okunamaz.",3,"Yayın uzamayacağını yazmak 2 puan, bu yüzden değerin okunamayacağını yazmak 1 puandır. \"Yay bozulur\" diyen cevap puan almaz.")],
"P38","Yayların kalınlığı yalnız görselde görülür."),
A("çizerek göster","zor","""Kar şenliğinde Bora ile Rana bir kızağı çekiyor. Bora'nın sağa doğru uyguladığı kuvvet, kareli kâğıtta bir okla gösterilmiştir. Rana kızağı ters yönde, 45 N'lik kuvvetle çekiyor.""",[
("**Çizimde bir kare kenarının kaç N'yi gösterdiğini hesaplayınız.**","Bora'nın oku 4 kare uzunluğundadır ve 60 N'yi gösterir: 60 : 4 = 15 N.",2,"Okun 4 kare olduğunu yazan cevap 1 puan alır; bölmede hata yapan cevap 1 puandır."),
("**Rana'nın kuvvetini gösteren okun uzunluğunu ve yönünü nedenleriyle belirtip kareli kâğıda çiziniz.**","45 : 15 = 3 olduğu için ok 3 kare uzunluğundadır. Rana ters yönde çektiği için ok sola doğrudur; kızağın sol kenarından başlayıp sola doğru 3 kare çizilir.",5,"Uzunluğu işlemle bulmak 2 puan, yönü sola olarak belirtmek 1 puan, oku kızaktan başlatıp doğru çizmek 2 puandır. Uzunluğu doğru, yönü sağa olan çizim 1 puan alır.")],
"P39","Bora'nın okunun kaç kare olduğu yalnız çizimden sayılır."),
A("tanımla","kolay","""Üçüncü sınıfa giden kardeşi, Esila'ya "Kuvvet ne demek, büyüklüğü nasıl anlaşılır?" diye soruyor. Esila, onun anlayacağı biçimde günlük yaşamdan örneklerle yanıt vermek istiyor.""",[
("**Esila'nın yerine geçerek kuvvetin ne olduğunu bir itme, bir çekme örneğiyle açıklayınız.**","Kuvvet, bir cismi itme ya da çekmedir. Örneğin market arabasını ileri sürmek itme, çekmeceyi kendine doğru açmak çekmedir. (Başka uygun örnekler kabul edilir.)",4,"Tanım 2 puan, her uygun örnek 1 puandır. İki örneği de itme olan cevap örneklerden 1 puan alır."),
("**Kuvvetin büyüklüğünün nasıl ölçülüp yazıldığını bir sayı örneği vererek anlatınız.**","Kuvvetin büyüklüğü dinamometreyle ölçülür ve Newton (N) birimiyle yazılır. Örneğin \"Çekmeceyi 6 N'lik kuvvetle açtım.\"",3,"Aracın adı 1 puan, birimin adı 1 puan, sayı ile birimi birlikte yazan örnek 1 puandır. Örnekte kg ya da g kullanan cevap örnek puanı alamaz.")]),
A("sınıflandır","kolay","""Bir çizgi roman yarışmasına katılan Ayaz, buz hokeyi maçını dört karede anlatıyor. Her karede bir cisme kuvvet uygulanıyor ve cisim bundan farklı biçimde etkileniyor.""",[
("**Yıldız, üçgen ve daire işaretli karelerde kuvvetin hokey diskini nasıl etkilediğini belirleyiniz.**","Yıldız: Duran disk harekete geçmiştir. Üçgen: Diskin hareket yönü değişmiştir. Daire: Hareket eden disk durmuştur.",3,"Her doğru etki 1 puandır. \"Kuvvet uygulanmış\" gibi etkisi yazılmayan cevap puan almaz."),
("**Kare işaretli karedeki etkinin öteki üçünden farkını açıklayınız.**","Kare işaretli karede kuvvet kutuyu ezmiş, yani cismin şeklini değiştirmiştir. Öteki karelerde diskin şekli aynı kalmış, hareketi değişmiştir.",3,"Şekil değişimini yazmak 2 puan, öteki karelerde hareketin değiştiğini belirtmek 1 puandır.")],
"P40","Cisimlerin her karede nasıl etkilendiği yalnız çizgi romanda görülür."),
A("ölç ve hesapla","orta","""Bir ayakkabı mağazasında çalışan Ozan, bir terliği dinamometreye asıyor ve gösterge durunca ölçeğe bakıyor. Sonra aynı terlikten bir tane daha asmayı düşünüyor.""",[
("**Dinamometrenin bir bölmesinin değerini ve terliğin uyguladığı kuvveti belirleyiniz.**","1 N'lik aralık 2 bölmeye ayrılmıştır; bir bölme 0,5 N'dir. Gösterge 3 ile 4'ün ortasındaki çizgidedir: 3,5 N.",4,"Bölme değeri 2 puan, okunan kuvvet 2 puandır. 3 N ya da 4 N yazan cevap okuma için 1 puan alır."),
("**İkinci terliğin de aynı kancaya asılmasının uygun olup olmadığını işlem yaparak değerlendiriniz.**","Uygun değildir. İki terlik 3,5 + 3,5 = 7 N kuvvet uygular; dinamometrenin sınırı 5 N'dir. Sınırı aşılan yay bozulabilir.",4,"7 N'yi bulmak 2 puan, 5 N sınırıyla karşılaştırıp karar yazmak 2 puandır. Önceki alt soruda bulduğu değeri doğru toplayıp karar veren cevap tam puan alır.")],
"P41","Ölçeğin bölmeleri, sınırı ve göstergenin yeri yalnız çizimdedir."),
A("notu düzelt","kolay","""Doğa kampındaki bir öğrencinin günlüğünde şu not var: "Bugün dinamometreyle sırt çantamı ölçtüm. Dinamometre boşken 2 N gösteriyordu ama önemsemedim. Çantayı asınca 37 N okudum. Sonuç: Çantamın dinamometreye uyguladığı kuvvet 37 kg'dır." """,[
("**Nottaki birim hatasını bulup düzeltiniz.**","Kuvvet kilogramla (kg) değil Newton ile (N) yazılır; sonuçta \"kg\" yerine \"N\" yazılmalıdır.",2,"Hatalı birimi göstermek 1 puan, yerine N yazmak 1 puandır."),
("**Çantanın gerçekte uyguladığı kuvveti hesaplayıp ölçümden önce yapılması gereken işi yazınız.**","Dinamometre 2 N fazla göstermektedir: 37 − 2 = 35 N. Ölçümden önce dinamometrenin boşken sıfırı göstermesi sağlanmalı, yani sıfır ayarı yapılmalıdır.",4,"35 N sonucu 2 puan (39 N bulan cevap, kaymayı fark ettiği için 1 puan), sıfır ayarını yazmak 2 puandır.")]),
A("deney tasarla","zor","""Buzdolabının kapısında biri küçük, biri büyük iki mıknatıs duruyor. Kuzenler "Büyük mıknatısı kapıdan ayırmak için daha büyük kuvvet gerekir." diyor ama bundan emin değiller.""",[
("**Bu düşünceyi dinamometreyle sınayacak bir deneyi, yapılacak ölçümleri sırasıyla yazarak tasarlayınız.**","Dinamometrenin kancası yıldızlı mıknatısın halkasına takılır, dinamometre kapıya dik biçimde yavaşça çekilir ve mıknatıs ayrıldığı anda okunan en büyük değer yazılır. Üçgenli mıknatısla aynı işlem yapılır. Her ölçüm birkaç kez yinelenir.",5,"İki mıknatısın da aynı yolla çekilmesi 2 puan, ayrılma anındaki değerin okunması 2 puan, ölçümlerin yinelenmesi 1 puandır."),
("**Kuzenlerin düşüncesinin yanlış olduğunu gösterecek bir ölçüm sonucu örneği veriniz.**","Örneğin yıldızlı (küçük) mıknatıs 9 N'de, üçgenli (büyük) mıknatıs 6 N'de ayrılırsa düşünce yanlıştır. (Küçük mıknatısın değerinin büyük ya da eşit olduğu her örnek kabul edilir.)",3,"Küçük mıknatıs için daha büyük değer yazıp birim kullanmayan cevap 2 puan; değer vermeden \"küçük mıknatıs daha zor ayrılırsa\" diyen cevap 2 puan alır.")],
"P42","Mıknatısların büyüklüğü ve ölçümün nasıl yapıldığı yalnız görselde görülür."),
A("yeni duruma uygula","zor","""Bir kargo merkezinin yönergesinde şunlar yazıyor: "Ölçülecek kuvveti bilmiyorsanız önce sınırı en büyük olan dinamometreyi kullanın. İlk sonucu gördükten sonra ölçümü, sınırı bu sonuca en yakın ama ondan büyük olan dinamometreyle yineleyin." Merkezde sınırları 10 N, 50 N ve 200 N olan üç dinamometre var.""",[
("**Yönergenin ilk cümlesinin nedenini yayın esnekliğini düşünerek açıklayınız.**","Kuvvet bilinmediği için küçük sınırlı dinamometrenin sınırını aşabilir. Sınırı aşılan yay çok uzar, esnekliğini kaybeder ve eski boyuna dönmez. Sınırı en büyük olanla başlanırsa yay korunur.",3,"Sınırın aşılabileceğini yazmak 1 puan, yayın eski boyuna dönemeyeceğini yazmak 2 puandır."),
("**İlk ölçümde yaklaşık 40 N okunan bir koli için ikinci ölçümde hangi dinamometrenin kullanılacağını gerekçesiyle belirleyiniz.**","Sınırı 50 N olan kullanılır. 10 N'lik dinamometrenin sınırı 40 N'den küçüktür. 200 N'lik olan ölçebilir ama 50 N'lik olan 40 N'ye en yakın ve daha büyük sınırlıdır; değer daha kolay okunur.",4,"50 N'yi seçmek 2 puan, 10 N'liğin neden uygun olmadığını yazmak 1 puan, 200 N'liğin neden seçilmediğini yazmak 1 puandır.")]),
A("karar ver","orta","""Bir belediye, çocuk parkına yaylı iki oyuncak koyuyor. Oyuncaklardan biri küçük çocuklar, öteki yetişkinler için ayrılacak. Oyuncakların yayları aynı uzunlukta, tellerinin kalınlığı farklıdır.""",[
("**Hangi oyuncağın yetişkinlere ayrılması gerektiğini, yayları karşılaştırarak belirleyiniz.**","Üçgenli oyuncak yetişkinlere ayrılmalıdır. Yayı daha kalındır; yetişkinin uyguladığı büyük kuvvette esnekliğini koruyabilir.",4,"Üçgenli oyuncağı seçmek 1 puan, yayının kalın olduğunu yazmak 1 puan, kalın yayın büyük kuvvete dayandığını açıklamak 2 puandır."),
("**Küçük bir çocuğun kalın yaylı oyuncakta neden iyi sallanamayacağını açıklayınız.**","Küçük çocuk küçük bir kuvvet uygular. Kalın yay küçük kuvvetle çok az esnediği için oyuncak neredeyse hiç sallanmaz.",3,"Çocuğun uyguladığı kuvvetin küçük olduğunu yazmak 1 puan, kalın yayın az esneyeceğini yazmak 2 puandır.")],
"P43","İki oyuncağın yay kalınlığı yalnız görselde görülür."),
]
