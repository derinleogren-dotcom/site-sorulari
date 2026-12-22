KOD="FB.5.1.4"; AD="Güneş, Dünya ve Ay’ın birbirlerine göre hareketlerini ve hacimsel büyüklüklerini temsil eden bilimsel model oluşturabilme"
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
GU="#f5c518"; DU="#4a90d9"; AYR="#bdbdbd"
def _top(ax,x,y,r,c,ec="#444",lw=1): ax.add_patch(Circle((x,y),r,fc=c,ec=ec,lw=lw,zorder=3))
def _yol(ax,x,y,r): t=np.linspace(0,2*np.pi,200); ax.plot(x+r*np.cos(t),y+r*np.sin(t),"--",c="#999",lw=1,zorder=1)
def _yay(ax,x,y,r,a,b,c="#c0392b",lw=1.8):
    """a'dan b dereceye yay ve ucunda ok (b>a: saat yönünün tersi)"""
    t=np.radians(np.linspace(a,b,40)); X=x+r*np.cos(t); Y=y+r*np.sin(t); ax.plot(X[:-3],Y[:-3],c=c,lw=lw,zorder=2)
    ax.add_patch(FancyArrowPatch((X[-6],Y[-6]),(X[-1],Y[-1]),arrowstyle="-|>",mutation_scale=13,color=c,lw=lw,zorder=2))
def _acik(ax,y=.5):
    pass
def yonler():
    def f(ax):
        bos(ax,(-1.9,5.9),(-5.0,1.7))
        for i,(ad,d,a) in enumerate([("K",-1,-1),("L",1,-1),("M",1,1),("N",-1,1)]):
            x=(i%2)*4.0; y0=-(i//2)*3.25; _top(ax,x,y0,.32,GU); _yol(ax,x,y0,1.0); ex,ey=x+1.0*np.cos(np.radians(45)),y0+1.0*np.sin(np.radians(45))
            _top(ax,ex,ey,.17,DU); _yol(ax,ex,ey,.42); _top(ax,ex+.42,ey,.09,AYR)
            _yay(ax,x,y0,1.0,*((170,250) if d>0 else (250,170)),c="#1f4f9f"); _yay(ax,ex,ey,.55,*((20,150) if a>0 else (150,20)))
            ax.text(x-1.5,y0+.8,ad,ha="center",fontsize=13,weight="bold")
    return (f,(4.4,3.7))
def animasyon():
    def f(ax):
        b=ax.barh(["M","L","K"],[365,27,1],color=["#8db4d8","#e3a857","#9cc48b"],ec="#333")
        for i,v in enumerate([365,27,1]): ax.text(v+6,i,f"{v} s",va="center",fontsize=11,weight="bold")
        ax.set_xlim(0,420); ax.set_xlabel("Bir turun ekrandaki süresi (s)",fontsize=10.5); ax.set_ylabel("Hareket",fontsize=10.5); ax.tick_params(labelsize=10.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.2,2.4))
def hacim_cubuk():
    def f(ax):
        ad=["K","L","M","N"]; v=[100,50,25,2]
        ax.bar(ad,v,color="#c9a0c9",ec="#333",width=.55)
        for i,q in enumerate(v): ax.text(i,q+2.5,str(q),ha="center",fontsize=11,weight="bold")
        ax.set_ylim(0,118); ax.set_ylabel("Kürenin hacmi (cm³)",fontsize=10.5); ax.set_xlabel("Basılan küre",fontsize=10.5); ax.tick_params(labelsize=10.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(4.6,2.9))
def kareler():
    def f(ax):
        bos(ax,(-1.35,9.3),(-1.9,1.6)); 
        for i,(t,a) in enumerate([("0. gün",0),("7. gün",90),("14. gün",180)]):
            x=i*3.6; _yol(ax,x,0,.9); dunya(ax,x,0,.33)
            for h,q in zip("KLMN",(0,90,180,270)):
                r=np.radians(q); px,py=x+.9*np.cos(r),.9*np.sin(r)
                _top(ax,px,py,.15,AYR if q==a else "white",ec="#444" if q==a else "#aaa"); ax.text(x+1.23*np.cos(r),1.25*np.sin(r),h,ha="center",va="center",fontsize=10,weight="bold")
            ax.text(x,-1.8,t,ha="center",fontsize=11)
    return (f,(6,2))
def poster_hata():
    def f(ax):
        bos(ax,(-3.1,3.1),(-2.35,2.3)); _yol(ax,0,0,1.35); _yol(ax,0,0,2.1)
        _top(ax,0,0,.3,GU); dunya(ax,1.35*np.cos(.5),1.35*np.sin(.5),.42); _top(ax,2.1*np.cos(2.5),2.1*np.sin(2.5),.2,AYR)
        ax.text(0,-.6,"Güneş",ha="center",fontsize=10.5,weight="bold"); ax.text(1.35*np.cos(.5)+.05,1.35*np.sin(.5)-.72,"Dünya",ha="center",fontsize=10.5,weight="bold"); ax.text(2.1*np.cos(2.5)-.55,2.1*np.sin(2.5)+.2,"Ay",ha="center",fontsize=10.5,weight="bold")
    return (f,(3.8,2.9))
def tur_grafik():
    def f(ax):
        g=np.array([0,27,54,81,108]); ax.plot(g,[0,1,2,3,4],"-o",c="#c0392b",label="Ay’ın Dünya çevresindeki turu"); ax.plot([0,108],[0,108/365],"-s",c="#1f4f9f",label="Dünya’nın Güneş çevresindeki turu")
        ax.set_xticks(g); ax.set_yticks(range(5)); ax.set_ylim(0,5.6); ax.set_xlabel("Geçen süre (gün)",fontsize=10.5); ax.set_ylabel("Tur sayısı",fontsize=10.5); ax.grid(alpha=.35); ax.legend(fontsize=9.5,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.2,3.1))
def kareli():
    def f(ax):
        ax.set_aspect("equal"); ax.set_xlim(0,29); ax.set_ylim(-1.8,9.2); ax.axis("off")
        for i in range(30): ax.plot([i,i],[0,9],c="#cfd8dc",lw=.7,zorder=0)
        for j in range(10): ax.plot([0,29],[j,j],c="#cfd8dc",lw=.7,zorder=0)
        for x,r,c,ad in [(5,4,DU,"Dünya"),(11,1,AYR,"K"),(14,.5,AYR,"L"),(17,2,AYR,"M"),(24,4,AYR,"N")]:
            _top(ax,x,1+r if r<4 else 5,r,c); ax.text(x,-1.4,ad,ha="center",fontsize=11,weight="bold")
    return (f,(6,2.5))
def harita():
    def f(ax):
        bos(ax,(-.6,11.2),(-1.7,1.9)); ax.plot([0,10.8],[0,0],c="#777",lw=5,solid_capstyle="round")
        for x,ad,m,c in [(0,"Okul","0 m","#4a90d9"),(2.6,"Fırın","195 m","#d9a45b"),(4.0,"Park","218 m","#6fae5e"),(6.8,"Müze","390 m","#a58bc4"),(10.6,"Stadyum","780 m","#c96b5c")]:
            ax.add_patch(Rectangle((x-.4,.2),.8,.65,fc=c,ec="k")); ax.add_patch(Polygon([(x-.5,.85),(x+.5,.85),(x,1.25)],fc="#eee",ec="k"))
            ax.text(x,1.45,ad,ha="center",fontsize=10.5,weight="bold"); ax.text(x,-.75,m,ha="center",fontsize=10.5)
        ax.text(5.4,-1.5,"Okula olan uzaklık (ölçeksiz kroki)",ha="center",fontsize=9.5)
    return (f,(6,2))
def kavanoz():
    def f(ax):
        bos(ax,(-.2,10),(-1.3,3.1))
        for i,(ad,n) in enumerate([("K",4),("L",27),("M",50),("N",109)]):
            x=i*2.5+.2; ax.add_patch(FancyBboxPatch((x,0),1.7,2.2,boxstyle="round,pad=.08",fc="#eef7fb",ec="#456",lw=1.5)); ax.add_patch(Rectangle((x+.1,2.3),1.5,.3,fc="#b77",ec="#456"))
            r=np.random.RandomState(i+2); k=int(np.ceil(n/11)); s=0
            for y in range(k):
                for q in range(min(11,n-s)): ax.add_patch(Circle((x+.1+q*.15,.08+y*.17),.07,fc=AYR,ec="#666",lw=.5)); s+=1
            ax.text(x+.85,-.5,f"{n} bilye",ha="center",fontsize=10.5); ax.text(x+.85,-1.15,ad,ha="center",fontsize=12,weight="bold")
    return (f,(5.8,2.6))
def kartlar():
    def f(ax):
        bos(ax,(0,12),(0,5.2))
        for (x,y),m,t in [((.1,2.8),"K","Modelimizi bilimsel\nkaynaktaki bilgilerle\nkarşılaştırdık."),((6.1,2.8),"L","Güneş, Dünya ve Ay’ın\nhareketlerini ve\nbüyüklüklerini araştırdık."),((.1,.1),"M","Ay topunu daha küçük\nbir topla değiştirip\nyeniden sunduk."),((6.1,.1),"N","Topları ve telleri seçip\nilk modelimizi kurduk.")]:
            ax.add_patch(FancyBboxPatch((x+.1,y+.1),5.5,2.1,boxstyle="round,pad=.05",fc="#fff8e6",ec="#b08a3c",lw=1.3)); ax.text(x+.55,y+1.15,m,fontsize=14,weight="bold",ha="center",va="center",color="#8a5a00"); ax.text(x+3.3,y+1.15,t,fontsize=10,ha="center",va="center")
    return (f,(5.9,2.7))
def yil_yol():
    def f(ax):
        bos(ax,(-2.5,2.5),(-1.75,1.75)); _yol(ax,0,0,1.25); _top(ax,0,0,.36,GU)
        for h,a in zip("KLMN",(0,90,180,270)):
            r=np.radians(a); dunya(ax,1.25*np.cos(r),1.25*np.sin(r),.17); ax.text(1.6*np.cos(r),1.57*np.sin(r),h,ha="center",va="center",fontsize=12,weight="bold")
        _yay(ax,0,0,1.25,25,62,c="#1f4f9f")
    return (f,(3.8,2.8))
def bloklar():
    def f(ax):
        bos(ax,(0,12),(0,5.6))
        for i,(c,t) in enumerate([("#f2c14e","1   Güneş: ekranın ortasında dur, ışık yay"),("#7fb0e0","2   Dünya: Güneş’in çevresinde 365 saniyede 1 tur at"),("#7fb0e0","3   Dünya: kendi çevresinde 1 saniyede 1 kez dön"),("#cfcfcf","4   Ay: Güneş’in çevresinde 27 saniyede 1 tur at")]):
            y=4.25-i*1.37; ax.add_patch(FancyBboxPatch((.2,y),11.5,1.0,boxstyle="round,pad=.06",fc=c,ec="#444")); ax.text(.5,y+.5,t,fontsize=10.5,va="center")
    return (f,(5.8,2.7))
def eksen():
    def f(ax):
        ax.set_xlim(-.6,15.4); ax.set_ylim(-1.7,1.6); ax.axis("off"); ax.plot([0,15],[0,0],c="k",lw=1.6)
        for i in range(16):
            ax.plot([i,i],[-.14,.14],c="k",lw=1)
            if i%2==0: ax.text(i,-.55,f"{i*1000:,}".replace(","," ") if i else "0",ha="center",fontsize=9)
        for x,c,h in [(3.5,"#888","Ay"),(12.8,DU,"Dünya")]: ax.plot([x],[0],"o",c=c,ms=10,mec="k"); ax.text(x,.45,h,ha="center",fontsize=11,weight="bold")
        ax.annotate("",xy=(6,1.15),xytext=(5,1.15),arrowprops=dict(arrowstyle="<->",lw=1.2,shrinkA=0,shrinkB=0)); ax.plot([5,5],[.14,1.3],c="#888",lw=.7,ls=":"); ax.plot([6,6],[.14,1.3],c="#888",lw=.7,ls=":"); ax.text(6.2,1.15,"kâğıtta 1 cm",fontsize=10,va="center"); ax.text(7.5,-1.35,"Çap (km)",ha="center",fontsize=10.5)
    return (f,(6,1.8))
def tur_tur():
    def f(ax):
        x=[0,1,2,3,4]; ax.plot(x,[13*i for i in x],"-o",c="#8e44ad"); ax.set_xticks(x); ax.set_yticks([0,13,26,39,52]); ax.grid(alpha=.35)
        ax.set_xlabel("Dünya’nın Güneş çevresindeki tur sayısı",fontsize=10.5); ax.set_ylabel("Ay’ın Dünya\nçevresindeki tur sayısı",fontsize=10.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(4.8,3))
def ay_ilerleme():
    def f(ax):
        x=[0,7,14,21,28]; ax.plot(x,[0,1,2,3,4],"-o",c="#2c7a5b"); ax.set_xticks(x); ax.set_yticks(range(5)); ax.set_yticklabels(["Başlangıç","Çeyrek tur","Yarım tur","Üç çeyrek tur","Tam tur"]); ax.grid(alpha=.35); ax.tick_params(labelsize=10)
        ax.set_xlabel("Geçen süre (gün)",fontsize=10.5); ax.set_title("Ay’ın Dünya çevresindeki ilerleyişi",fontsize=10.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(5,2.9))
def oniki():
    def f(ax):
        bos(ax,(-2.3,2.3),(-2.1,2.1)); _yol(ax,0,0,1.4); _top(ax,0,0,.4,GU)
        for i in range(12):
            r=np.radians(30*i); ax.plot([1.3*np.cos(r),1.5*np.cos(r)],[1.3*np.sin(r),1.5*np.sin(r)],c="k",lw=1.3)
            ax.text(1.8*np.cos(r),1.78*np.sin(r),str(i),ha="center",va="center",fontsize=10.5,weight="bold")
        dunya(ax,1.4,0,.15); _yay(ax,0,0,.95,-15,45,c="#1f4f9f")
    return (f,(3.4,3.1))
CIZ={
"P02":tab(["Meyve","Çapı (cm)"],[["Erik","4"],["Kavun","20"],["Yaban mersini","1"],["Elma","8"],["Kiraz","2"]],gen=(3.8,2.5)),
"P03":animasyon(),"P04":yonler(),"P07":hacim_cubuk(),"P08":kareler(),"P09":poster_hata(),"P10":tur_grafik(),"P12":kareli(),
"P13":agac("Dünya, Güneş’in\nçevresinde dolanır.","Ay’ın hacmi, Dünya’nın\nhacminden büyüktür.","Dünya, kendi çevresinde\nbir yılda bir kez döner."),
"P14":harita(),
"P16":tab(["Modelin parçası","1. sürüm","2. sürüm"],[["Güneş topunun çapı","40 cm","40 cm"],["Dünya topunun çapı","8 cm","8 cm"],["Ay topunun çapı","8 cm","2 cm"],["Ay’ın dolandığı cisim","Dünya","Dünya"]],gen=(5.2,2.2)),
"P18":tab(["Düzenek","Dünya’nın Güneş\nçevresindeki turu","Ay’ın Dünya\nçevresindeki turu"],[["K","1 dakika","13 dakika"],["L","26 dakika","2 dakika"],["M","13 dakika","13 dakika"],["N","39 dakika","13 dakika"]],gen=(5.8,2.7),y=1.75),
"P19":kavanoz(),"P21":kartlar(),
"P22":tab(["Grup","Dünya’nın çapı (cm)","Güneş’in çapı (cm)"],[["1","1","109"],["2","2","109"],["3","0,5","54,5"],["4","4","436"]],gen=(5,2.1)),
"P24":tab(["Kart","Çevresinde dolandığı cisim","Kendi çevresinde bir dönüşü"],[["K","L","Yaklaşık 27 gün"],["L","M","Yaklaşık 1 gün"],["M","K ve L’nin çevresinde dolanmaz","Yaklaşık 25 gün"]],gen=(5.9,1.9),fs=10),
"P25":yil_yol(),
"P27":tab(["Öğrenci","Kayıt"],[["Berat","6 cm"],["Aylin","170 g"],["Cenk","200 dakika"],["Dilek","113 cm³"]],gen=(3.4,2.1)),
"P28":bloklar(),"P30":eksen(),"P32":tur_tur(),
"P34":tab(["Gök cismi","Yaklaşık çapı (km)","Dünya’nın çapına göre"],[["Güneş","1 400 000","109 katı"],["Dünya","12 800","1"],["Ay","3 500","Dörtte biri"]],gen=(5.2,1.9)),
"P36":ay_ilerleme(),
"P39":tab(["Modelde aranan özellik","Var","Yok"],[["Güneş en büyük cisimdir.","✓",""],["Ay, Dünya’dan küçüktür.","","✓"],["Dünya, Güneş’in çevresinde dolanır.","✓",""],["Dünya, kendi çevresinde döner.","","✓"],["Ay, Dünya’nın çevresinde dolanır.","✓",""]],gen=(5.2,2.6)),
"P41":oniki(),
}
GEM={
"P01":("""Straight top-down (bird's-eye) view of a flat square area of a school yard evenly dusted with white flour. Three children seen from above, each wearing a round flat hat with one large simple symbol on top. Child A wears a hat with a yellow STAR and stands exactly in the centre; there are no footprints at all around this child except directly under the feet. Child B wears a hat with a blue TRIANGLE and stands on a large circular track of dark footprints whose centre is the star child; the track is one complete circle. Child C wears a hat with a grey CIRCLE and stands on a much smaller circular loop of footprints whose centre is the triangle child; this small loop goes only around the triangle child and does not go around the star child. The three children have the same height and similar clothes. The large circle is about five times wider than the small loop. Do not show the Sun, Earth or Moon, no lamp, no ball, no arrows.""",[]),
"P05":("""Four equal panels in one horizontal row, each showing one wooden toy on a plain light background, with one simple symbol in the upper left corner of each panel and one thick red motion arrow. Panel 1 (yellow STAR symbol): a wooden spinning top standing upright on its tip in the middle of the panel, a circular arrow wrapped around its own vertical axis, showing it spins on the spot. Panel 2 (green TRIANGLE symbol): a small toy train on a circular railway track that goes completely around a toy tree in the centre, seen from slightly above, with an arrow following the circular track. Panel 3 (blue SQUARE symbol): a toy swing with a small doll, a double-headed curved arrow showing it moves back and forth. Panel 4 (orange CIRCLE symbol): a toy car on a straight road with a straight arrow pointing to the right. The four toys are about the same size. Do not show any planet, Sun or Moon.""",[]),
"P06":("""Close, straight-on view of three plain modelling clay balls resting side by side on a white board, evenly spaced. Left: a YELLOW clay ball. Middle: a BLUE clay ball. Right: a GREY clay ball. The blue and the grey balls have exactly the same diameter. The yellow ball has exactly twice the diameter of the blue ball. The balls are smooth spheres with light fingerprints, soft shadows, no faces. Nothing else on the board: no ruler, no tools, no other objects, no arrows.""",["sarı","mavi","gri"]),
"P11":("""Side view of a classroom demonstration on a long table in a dim room. On the left a small glowing desk bulb on a short stand, the bulb is clearly SMALL, with a yellow STAR sticker on its base; soft light rays spread from it. In the middle a school globe-like plain blue-green sphere on a stand with a TRIANGLE sticker on its base; the diameter of this sphere is about four times the diameter of the bulb. On the right of the sphere a small grey ball on a thin stick with a CIRCLE sticker on its base; its diameter is about one quarter of the blue-green sphere, about the same as the bulb. The side of the sphere facing the lamp is bright. No people, no other tools, no arrows.""",[]),
"P15":("""Straight top-down view of a round park plaza. In the exact centre a round stone fountain. A man walks on a circular path around the fountain; a thick BLUE curved arrow on this path shows that he walks COUNTER-CLOCKWISE as seen from above (from the right side of the fountain towards the top of the picture). A small brown dog runs on a small circle around the man; a thin RED curved arrow along this small circle shows that the dog runs CLOCKWISE as seen from above. The man is on the right side of the fountain. The small circle of the dog is centred on the man and does not reach the fountain. The two arrow directions must be clearly opposite. No other people or animals, no benches on the path.""",[]),
"P17":("""Three identical set-ups side by side in side view on a white shelf. Each set-up is one opaque metal bucket with a spout near the rim, filled to the brim with water, and one identical transparent glass standing under its spout, collecting the water that has overflowed. The buckets are fully opaque, so nothing inside can be seen. On the front of the buckets there is one symbol: left bucket a yellow STAR, middle bucket a green TRIANGLE, right bucket a red CIRCLE. Water level in the glasses: under the STAR bucket the glass is about one third full, under the TRIANGLE bucket the glass is almost completely full, under the CIRCLE bucket there is only a very thin layer of water at the bottom. The three glasses have the same size and shape. Do not show any ball or any object in the water, no hands, no measuring scale.""",[]),
"P20":("""Two panels side by side, each a straight top-down view of a lawn with one round tree in the centre. In each panel the same child is drawn four times around the tree at equal distance: to the right, at the top, to the left and at the bottom of the tree, connected by a thin dashed circle. The child wears a cap whose long visor clearly shows which way the face points. LEFT panel (yellow STAR symbol in the corner): in all four positions the visor points towards the tree in the centre, so at the right position it points left, at the top position it points down, at the left position it points right, at the bottom position it points up. RIGHT panel (green TRIANGLE symbol in the corner): in all four positions the visor points in the same direction, always towards the right edge of the picture. No arrows, no other people.""",[]),
"P23":("""View from just behind and beside the head of a girl at a fairground. She holds a small metal coin between two fingers close in front of her eye with a stretched thumb. Far away over the fields there is one huge striped hot-air balloon with a basket and tiny people beside it, so its real size is clearly enormous. In the girl's line of sight the coin and the distant balloon appear almost the same size in the picture and the coin is just about to cover the balloon, leaving a thin edge of the balloon visible. The coin is plain, with no face or number on it. Correct hand with five fingers. Do not show the Sun or the Moon in the sky.""",[]),
"P26":("""Four identical white plates in one horizontal row, seen straight from above, each holding three flat round iced cookies placed side by side: one YELLOW, one BLUE and one GREY. In front of each plate there is one small card with a symbol. Plate 1 (STAR card): the blue cookie is the largest, the yellow one is medium, the grey one is the smallest. Plate 2 (TRIANGLE card): the yellow cookie is the largest, the blue one is medium, the grey one is the smallest. Plate 3 (CIRCLE card): the yellow cookie is the largest, the grey one is medium, the blue one is the smallest. Plate 4 (SQUARE card): the three cookies have exactly the same size. The size differences must be obvious at a glance. No faces or decorations on the cookies.""",[]),
"P29":("""An antique brass mechanical model with a hand crank on a wooden base, seen from slightly above. In the centre a vertical pole with a round glowing lamp on top. Two horizontal rods are attached to THIS SAME central pole at two different heights: a long rod carrying a blue sphere at its end, on the right, and a shorter rod carrying a small grey sphere at its end, on the left side, far away from the blue sphere. The joints of both rods on the central pole are clearly visible. The grey sphere is not connected to the blue sphere in any way. The lamp is the largest sphere, the blue sphere is medium, the grey sphere is the smallest. No arrows, no people.""",[]),
"P31":("""Two panels side by side showing a hanging ceiling decoration in a library, seen from slightly below. LEFT panel (yellow STAR symbol in the corner): a medium BLUE sphere hangs in the centre on the main cord; a large YELLOW sphere hangs at the end of a long horizontal arm and a curved arrow shows that it moves around the blue sphere; a small GREY sphere hangs on a short arm attached to the blue sphere with a small curved arrow around the blue sphere. RIGHT panel (green TRIANGLE symbol in the corner): the same large YELLOW sphere hangs in the centre on the main cord; the medium BLUE sphere hangs at the end of the long arm and a curved arrow shows that it moves around the yellow sphere; the small GREY sphere is still on the short arm attached to the blue sphere with a small curved arrow around it. Sphere sizes and colours are identical in the two panels. Bookshelves softly blurred behind.""",[]),
"P33":("""Straight top-down view of a shallow wooden tray filled with smooth fine sand. In the centre lies one large round yellowish stone. A wide circular groove is drawn in the sand around this large stone. On this groove, at the upper right, lies one medium round blue-painted stone. Around the blue stone a small circular groove is drawn, and on this small groove lies one tiny round grey pebble. The three stones differ clearly in size: large, medium, tiny. Nothing else in the tray: no arrows, no fingers, no rake, no shells.""",[]),
"P35":("""Front view of a child's shoebox diorama of space: an open cardboard box with a dark blue painted inside and small white dots. Three painted balls hang on threads from the top. In the CENTRE hangs a yellow ball that is SMALL. To its left hangs a blue-green ball of MEDIUM size, clearly larger than the yellow ball. To the right, next to the box wall and far from the blue-green ball, hangs a grey ball that is the LARGEST of the three. Exactly two separate dashed white circles painted on the back wall are both centred on the yellow ball: the inner one passes behind the blue-green ball and the outer one passes behind the grey ball; there is no circle around the blue-green ball. No arrows, no rockets, no other planets.""",[]),
"P37":("""Side view of a long empty school sports hall. At the far left a boy sits on a chair at eye level and looks to the right. Two identical thin stands are placed on the floor line in front of him. On the first stand, about two metres from the boy, there is a small orange tennis-size ball. On the second stand, near the far right wall about ten metres from the boy, there is a very large blue exercise ball. Both balls are at the height of the boy's eyes. The floor has evenly spaced plain white marks without any numbers. No lines of sight, no arrows, no other people.""",[]),
"P38":("""A playground in a park with three smooth concrete spheres standing on the grass in one row, seen from the front at a distance, with one child standing upright next to them as a size reference. BLUE sphere: its diameter is exactly two times the height of the child. GREY sphere: its diameter is exactly half of the height of the child. YELLOW sphere: its diameter is exactly the same as the blue sphere. Order from left to right: yellow sphere, blue sphere, child, grey sphere. All stand on the same flat ground line, no overlapping. No climbing holds, no other people, no arrows.""",[]),
"P40":("""An open craft box and its contents spread on a plain floor mat, seen from above, every object separate and easy to recognise: one large yellow beach ball, one table tennis ball painted blue, one small grey pea-size bead, one basketball, one long stiff wire, one short stiff wire, one wooden base plate with a hole in the centre, one straight wooden stick, one roll of tape. Exactly one of each. Relative sizes are realistic: the beach ball is the largest, the bead is the smallest and its diameter is about one quarter of the table tennis ball. No scissors, no people, no drawing of planets.""",[]),
"P42":("""Three panels in one row, all showing the same desk from the front: a blue school globe on a stand in the middle, always at exactly the same place on the desk, and a glowing lamp at the left edge that does not move. One bright red round sticker is on the equator of the globe. Panel 1: the sticker is near the left edge of the visible side of the globe. Panel 2: the sticker is in the middle of the visible side. Panel 3: the sticker is near the right edge of the visible side. The globe, the stand, the lamp and the desk have identical size and position in all three panels. No arrows, no hands, no country names, no other ball.""",[]),
"P43":("""Two panels side by side in a school corridor. LEFT panel (yellow STAR symbol in the corner): a flat paper poster on the wall with three painted circles side by side, a very large yellow one, a small blue one and a tiny grey one; the poster has no moving parts and no lines between the circles. RIGHT panel (green TRIANGLE symbol in the corner): a table-top model with a central lamp, a rotating arm carrying a blue ball, and a second short rotating arm fixed under the blue ball carrying a grey ball; the lamp, the blue ball and the grey ball all have THE SAME size; two curved arrows show that the arms can turn. No people, no writing on the poster.""",[]),
}
T=[
Q("model_benzetme","görselli","KG12","kolay","""Bir okulun drama kulübü Güneş, Dünya ve Ay'ın hareketlerini bahçede canlandırıyor. Üç öğrenci, un serpilmiş zeminde bir süre yürüyor. Yukarıdan çekilen fotoğrafta öğrencilerin başlarında yıldız, üçgen ve daire işaretli şapkalar, yerde de ayak izleri görülüyor.

**Fotoğraftaki izlere göre şapkalar hangi gök cisimlerini temsil etmektedir?**""",
"Yıldız: Güneş, üçgen: Dünya, daire: Ay",[
("Yıldız: Dünya, üçgen: Güneş, daire: Ay","Ortada duran cismi Dünya sanır; Dünya merkezde değildir, Güneş'in çevresinde dolanır."),
("Yıldız: Güneş, üçgen: Ay, daire: Dünya","Dünya ile Ay'ın yerini değiştirir; öteki öğrencinin çevresinde küçük halkalar çizen daire Ay'dır."),
("Yıldız: Ay, üçgen: Dünya, daire: Güneş","Kısa yoldan dönen öğrenciyi Güneş sanır; Güneş hiçbir cismin çevresinde halka çizerek yürümez.")],
"Yıldız şapkalı öğrencinin çevresinde iz yoktur, yani yerinden ayrılmamıştır; Güneş'i canlandırır. Üçgen şapkalının izi yıldızın çevresinde büyük bir halkadır; bu Dünya'nın yoludur. Daire şapkalının izi üçgen şapkalının çevresindeki küçük halkadır; Ay, Dünya'nın çevresinde dolanır.",
"P01","Kimin kimin çevresinde yürüdüğü yalnız ayak izlerinden anlaşılır."),

Q("karar_verme","tablolu","KG8","orta","""Doğa kampındaki çocuklar Güneş, Dünya ve Ay modelini meyvelerle kuracak. Modelde Güneş en büyük meyveyle gösterilecek, Dünya'nın çapı da Ay'ın çapının 4 katı olacak. Çocuklar beş meyvenin çapını ölçüp tabloya yazıyor.

**Tablodaki ölçümlere göre hangi seçim bu iki koşulu birlikte sağlar?**""",
"Güneş: kavun, Dünya: erik, Ay: yaban mersini",[
("Güneş: kavun, Dünya: elma, Ay: erik","Yalnız büyükten küçüğe sıralamaya bakar; elmanın çapı eriğin 4 katı değil 2 katıdır."),
("Güneş: elma, Dünya: erik, Ay: yaban mersini","Dünya-Ay oranını doğru kurar ama en büyük meyvenin kavun olduğunu gözden kaçırır."),
("Güneş: kavun, Dünya: elma, Ay: yaban mersini","Elma ile yaban mersinini karşılaştırırken bölme yapmaz; 8 : 1 = 8 kat çıkar, 4 kat çıkmaz.")],
"Tablodaki en büyük meyve 20 cm ile kavundur, Güneş kavunla gösterilir. Dünya ile Ay için çapları arasında 4 kat olan iki meyve aranır: erik 4 cm, yaban mersini 1 cm ve 4 : 1 = 4'tür. Elma ile erik arasında 2 kat, elma ile yaban mersini arasında 8 kat fark vardır.",
"P02","Meyvelerin çapları yalnız tabloda verilir."),

Q("veri_yorumlama","grafikli","KG7","kolay","""Mira, Güneş, Dünya ve Ay'ın hareketlerini gösteren bir animasyon hazırlıyor. Animasyonda gerçek hayattaki 1 gün, ekranda 1 saniye sürüyor. Mira üç hareketin bir turunun ekranda kaç saniye sürdüğünü grafikte K, L ve M ile gösteriyor.

**Grafikteki K, L ve M hangi hareketlerdir?**""",
"K: Dünya'nın dönmesi, L: Ay'ın dolanması, M: Dünya'nın dolanması",[
("K: Ay'ın dolanması, L: Dünya'nın dönmesi, M: Dünya'nın dolanması","Ay'ın dolanmasını 1 gün sanır; Ay, Dünya'nın çevresindeki turunu yaklaşık 27 günde bitirir."),
("K: Dünya'nın dolanması, L: Ay'ın dolanması, M: Dünya'nın dönmesi","Dönme ile dolanmayı karıştırır; Dünya kendi çevresinde 1 günde, Güneş'in çevresinde yaklaşık 365 günde tur atar."),
("K: Dünya'nın dönmesi, L: Dünya'nın dolanması, M: Ay'ın dolanması","En uzun süreyi Ay'a verir; oysa Dünya'nın Güneş çevresindeki yolu yaklaşık 365 gün sürer.")],
"Ekrandaki 1 saniye 1 gün demektir; K 1 gün, L 27 gün, M 365 gün sürer. Dünya kendi çevresinde 1 günde döner, Ay Dünya'nın çevresinde yaklaşık 27 günde, Dünya da Güneş'in çevresinde yaklaşık 365 günde dolanır.",
"P03","Hareketlerin ekrandaki süreleri yalnız grafikten okunur."),

Q("hata_bulma","görselli","KG8","orta","""Bir çizim atölyesinde dört öğrenci, Güneş, Dünya ve Ay'ı kuzeyden bakılıyormuş gibi çiziyor. Mavi ok Dünya'nın Güneş çevresindeki, kırmızı ok Ay'ın Dünya çevresindeki dolanma yönünü gösteriyor. Çizimler ölçeksizdir.

**Hangi çizimde iki ok da gerçek hareket yönünü göstermektedir?**""",
"M",[
("K","İki okun aynı yöne bakmasını yeterli sayar; K'de iki ok da saat yönündedir, gerçekte ikisi de tersidir."),
("L","Yalnız Dünya'nın okunu denetler; L'de Ay'ın oku saat yönünde çizilmiştir."),
("N","Yalnız Ay'ın okunu denetler; N'de Dünya'nın oku saat yönünde çizilmiştir.")],
"Kuzeyden bakıldığında hem Dünya'nın Güneş çevresindeki hem Ay'ın Dünya çevresindeki dolanması saat yönünün tersinedir. Mavi ve kırmızı okun ikisi de yalnız M çiziminde saat yönünün tersini gösterir. K'de iki ok, L'de Ay'ın oku, N'de Dünya'nın oku yanlıştır.",
"P04","Dolanma yönleri yalnız çizimlerdeki oklarla verilir.",sira=True),

Q("model_benzetme","görselli","KG12","kolay","""Oyuncak müzesini gezen Tolga, vitrindeki dört oyuncağın nasıl hareket ettiğini inceliyor. Oyuncakların yanındaki oklar hareketlerini gösteriyor. Tolga bu oyuncaklardan ikisini Dünya'nın hareketlerini anlatmak için kullanacak.

**Dünya'nın yaklaşık 1 günde ve 1 yılda tamamladığı hareketler hangi oyuncaklarla anlatılabilir?**""",
"1 günde: yıldızlı, 1 yılda: üçgenli",[
("1 günde: üçgenli, 1 yılda: yıldızlı","Dönme ile dolanmayı ters eşler; bir cismin çevresindeki büyük tur 1 yıl sürer."),
("1 günde: yıldızlı, 1 yılda: kareli","İleri geri sallanmayı dolanma sanır; sallanan oyuncak bir cismin çevresinde tur atmaz."),
("1 günde: daireli, 1 yılda: üçgenli","Düz yolda ilerlemeyi dönme sanır; Dünya'nın günlük hareketi kendi ekseni çevresindedir.")],
"Dünya yaklaşık 1 günde kendi ekseni çevresinde bir kez döner; bunu olduğu yerde dönen yıldızlı topaç anlatır. Dünya yaklaşık 1 yılda Güneş'in çevresinde dolanır; bunu ağacın çevresinde tur atan üçgenli tren anlatır. Salıncak sallanır, araba düz yolda gider; ikisi de tur atmaz.",
"P05","Oyuncakların hareket biçimi yalnız görseldeki oklardan anlaşılır."),

Q("model_yenileme","görselli","KG5","orta","""Ceren oyun hamurundan sarı Güneş, mavi Dünya ve gri Ay yapıyor. Sonra bir bilim dergisinde şu bilgiyi okuyor: "Dünya'nın çapı Ay'ın çapının yaklaşık 4 katı, Güneş'in çapı Dünya'nın çapının yaklaşık 109 katıdır." Ceren mavi topu hiç değiştirmeden modelini bu bilgiye yaklaştırmak istiyor.

**Ceren görseldeki toplarda hangi değişikliği yapmalıdır?**""",
"Gri topu küçültmeli, sarı topu çok daha büyük yapmalıdır.",[
("Gri topu büyütmeli, sarı topu olduğu gibi bırakmalıdır.","Mavi ve gri top zaten eşittir; gri top büyürse Ay, Dünya'dan büyük görünür."),
("Gri topu olduğu gibi bırakmalı, sarı topu büyütmelidir.","Yalnız Güneş'i düzeltir; gri top hâlâ mavi topla aynı büyüklükte kalır."),
("Gri topu küçültmeli, sarı topu olduğu gibi bırakmalıdır.","Yalnız Ay'ı düzeltir; sarı top mavi topun yalnız 2 katı kadardır, 109 katı değildir.")],
"Hamurlarda gri top mavi topla aynı büyüklüktedir, sarı top da mavi topun yalnızca iki katı genişliktedir. Dergiye göre Ay, Dünya'dan küçük olmalı; bu yüzden gri top küçültülür. Güneş ise Dünya'dan çok daha büyük olmalı; bu yüzden sarı top iyice büyütülür.",
"P06","Topların şu anki büyüklükleri yalnız görselde görülür."),

Q("karar_verme","grafikli","KG15","orta","""Bir okulun üç boyutlu yazıcı atölyesinde dört küre basılıyor. Bir kürenin hacmi, boşlukta kapladığı yerdir ve cm³ ile yazılır. Öğrenciler bu kürelerden ikisiyle Dünya ve Ay modeli yapacak. Kitaplarında "Dünya'nın hacmi Ay'ın hacminin yaklaşık 50 katıdır." yazıyor.

**Grafikteki hacimlere göre hangi iki küre seçilmelidir?**""",
"Dünya: K, Ay: N",[
("Dünya: K, Ay: M","100 : 25 = 4 bulur; 4 kat, hacimlerin değil çapların oranıdır."),
("Dünya: L, Ay: N","En küçük küreyi doğru seçer ama 50 : 2 = 25 kat eder, 50 kat etmez."),
("Dünya: L, Ay: M","50 sayısını hacim olarak okur ve L'yi seçer; oysa aranan iki hacmin 50 kat farklı olmasıdır.")],
"Grafikte K 100 cm³, L 50 cm³, M 25 cm³, N 2 cm³'tür. Hacimleri arasında 50 kat olan çift aranır: 100 : 2 = 50 olduğu için K Dünya'yı, N Ay'ı temsil eder. K ile M arasındaki 4 kat, Dünya ile Ay'ın çaplarının oranına benzer; soruda hacim istenmektedir.",
"P07","Kürelerin hacimleri yalnız grafikte verilir."),

Q("veri_yorumlama","görselli","KG14","zor","""Bir gözlemevinin internet sayfasında Ay'ın Dünya çevresindeki yeri bir hafta arayla çizilmiştir. K, L, M ve N yörüngedeki dört yeri gösterir; gri daire Ay'ın o günkü yeridir. Ay'ın bir turu yaklaşık 28 gün kabul edilmiştir.

**Çizimlerdeki sıra böyle sürerse Ay 21. gün ve 35. gün nerede olur?**""",
"21. gün: N, 35. gün: L",[
("21. gün: N, 35. gün: K","28. günde K'ye döndüğünü bulur ama 35. güne kadar bir hafta daha ilerlemeyi unutur."),
("21. gün: L, 35. gün: N","Ay'ın M'den sonra geri döndüğünü sanır; Ay hep aynı yönde ilerler."),
("21. gün: K, 35. gün: M","Turu üç haftada bitmiş sayar; 14. günde M'de olan Ay önce N'ye uğrar.")],
"Ay her 7 günde bir sonraki yere geçer: 0. gün K, 7. gün L, 14. gün M. Aynı yönde sürerse 21. gün N'de, 28. gün yeniden K'de olur. 35. gün, 28. günden bir hafta sonradır; Ay L'ye geçer.",
"P08","Ay'ın haftalık yerleri ve ilerleme yönü yalnız çizimlerdedir."),

Q("oncullu","öncüllü","KG4","orta","""Kaan, sınıf panosu için Güneş, Dünya ve Ay'ın bir çizimini hazırlıyor. Kesikli çizgiler, gök cisimlerinin izlediği yolları gösteriyor. Öğretmeni çizimi bilimsel bilgilerle karşılaştırmasını istiyor.

**Kaan'ın çizimiyle ilgili**
I. Güneş, en büyük gök cismi olarak gösterilmiştir.
II. Dünya, Güneş'in çevresinde dolanan bir cisim olarak gösterilmiştir.
III. Ay, Dünya'nın çevresinde dolanan bir cisim olarak gösterilmiştir.

**yargılarından hangileri doğrudur?**""",
"Yalnız II",[
("Yalnız I","Gerçek bilgiyi yazar, çizime bakmaz; çizimde Güneş, Dünya'dan küçük bir dairedir."),
("I ve II","Güneş'in ortada olmasını en büyük olması sanır; ortadaki daire Dünya'nınkinden küçüktür."),
("II ve III","Ay'ın Dünya'nın çevresinde dolandığını bildiği için çizimde de öyle sanır; oysa Ay'ın yolu Güneş'i çevreler.")],
"I yanlıştır, çizimde Güneş Dünya'dan küçüktür. II doğrudur, Dünya'nın yolu Güneş'in çevresindedir. III yanlıştır, Ay ayrı bir yol üzerinde Güneş'in çevresinde gösterilmiştir. Kaan modelini düzeltmek için Güneş'i büyütmeli, Ay'ın yolunu Dünya'nın çevresine çizmelidir.",
"P09","Büyüklükler ve yolların merkezi yalnız çizimde görülür.",sira=True),

Q("gorus_degerlendirme","uzun şıklı","KG18","kolay","""Yayla evinde gökyüzünü izleyen Elvan, "Ay yalnız Dünya'nın çevresinde dolanır, Güneş'in çevresinde hiç yol almaz." diyor. Ablası, bu görüşün eksik olduğunu söylüyor ve bir gerekçe gösteriyor.

**Ablasının gerekçesi aşağıdakilerden hangisi olabilir?**""",
"Ay, Dünya'nın çevresinde dolanırken onunla birlikte Güneş'in çevresinde de yol alır.",[
("Ay, Güneş'ten ışık aldığı için Dünya'dan ayrılıp Güneş'in çevresinde dolanır.","Işık almayı dolanmayla karıştırır; Ay, Dünya'dan ayrılmaz."),
("Ay, Dünya'dan küçük olduğu için Güneş'in çevresini tek başına ve daha hızlı dolaşır.","Küçük cismin ayrı bir yolu olduğunu sanır; Ay, Dünya'nın uydusu olarak onunla birlikte ilerler."),
("Ay, kendi çevresinde de döndüğü için her dönüşünde Güneş'in çevresini dolaşmış olur.","Dönme ile dolanmayı aynı sayar; kendi çevresinde dönmek Güneş'in çevresinde yol almak değildir.")],
"Ay, Dünya'nın uydusudur ve onun çevresinde dolanır. Dünya da Güneş'in çevresinde dolandığından Ay, Dünya ile birlikte Güneş'in çevresini de dolaşır. Elvan, Ay'ın Dünya çevresindeki hareketini doğru söylemiş, bu birlikte ilerlemeyi gözden kaçırmıştır."),

Q("veri_yorumlama","grafikli","KG3","zor","""Bir bilim dergisi, Ay'ın Dünya çevresindeki ve Dünya'nın Güneş çevresindeki tur sayısının günlere göre değişimini aynı grafikte veriyor. Grafiği inceleyen Yağız, Ay'ın ikinci turunu bitirdiği güne bakıyor.

**Grafiğe göre o gün Dünya, Güneş çevresindeki turunun ne kadarını tamamlamıştır?**""",
"Çeyreğinden azını",[
("Yarısını","54 günü 108 günün yarısı olduğu için turun yarısı sanır; Dünya'nın turu 108 günde bitmez."),
("Tamamını","Kırmızı çizgideki 2 sayısına bakıp Dünya'nın da turunu bitirdiğini sanır."),
("İki katını","İki hareketin aynı hızda ilerlediğini düşünür; mavi çizgi 2 değerine hiç ulaşmaz.")],
"Ay ikinci turunu 54. günde bitirir. Dünya'nın Güneş çevresindeki turu yaklaşık 365 gün sürer; bunun dörtte biri 91 gün kadardır. 54 gün 91 günden azdır, mavi çizgi de o gün 0,25'in altındadır; Dünya turunun çeyreğini bile tamamlamamıştır.",
"P10","Ay'ın ikinci turu bitirdiği gün ve Dünya'nın o günkü ilerlemesi yalnız grafiktedir."),

Q("model_benzetme","görselli","KG12","kolay","""Fen laboratuvarında yıldız işaretli lamba Güneş'i, üçgen işaretli küre Dünya'yı, daire işaretli top Ay'ı temsil ediyor. Lamba yakılıyor ve küreler lambanın önüne görseldeki gibi yerleştiriliyor.

**Bu düzenekte gerçeğe uygun <u>gösterilmeyen</u> özellik hangisidir?**""",
"Güneş'in Dünya'dan büyük olması",[
("Güneş'in çevresine ışık yayması","Lambanın yandığını gözden kaçırır; ışık yayma özelliği doğru gösterilmiştir."),
("Ay'ın Dünya'dan küçük olması","Daire işaretli topun küreden küçük olduğuna bakmaz; bu özellik doğru gösterilmiştir."),
("Dünya'nın küreye benzemesi","Üçgen işaretli cismin zaten küre olduğunu atlar; şekil doğru gösterilmiştir.")],
"Düzenekte lamba, Dünya'yı temsil eden küreden küçüktür; oysa Güneş, Dünya'dan çok daha büyüktür. Lamba ışık yaydığı, top küreden küçük olduğu ve Dünya küre biçiminde gösterildiği için öteki özellikler modele uygundur.",
"P11","Lamba, küre ve topun büyüklükleri yalnız görselde görülür."),

Q("karsilastirma","bağlam","KG13","zor","""Bir seramik ustası, Ay modeli için 2 cm³ kil kullanıyor. Aynı ölçekle Dünya modeli de yapacak. Dünya'nın hacmi Ay'ın hacminin yaklaşık 50 katıdır. Dünya modeli için açılmamış kil paketleri kullanılacak ve her pakette 30 cm³ kil var.

**Usta, Dünya modeli için en az kaç paket kil açmalıdır?**""",
"4",[
("1","Hacim yerine çapların 4 kat ilişkisini kullanır: 2 · 4 = 8 cm³ bulup tek paketin yeteceğini sanır."),
("3","100 : 30 bölümünün kalanını atar; 3 pakette 90 cm³ kil vardır, 10 cm³ eksik kalır."),
("50","50 katı doğrudan paket sayısı olarak yazar; önce gereken kil hacmi bulunmalıdır.")],
"Dünya modelinin hacmi 2 · 50 = 100 cm³ olmalıdır. 3 paket 3 · 30 = 90 cm³ kil verir ve yetmez. 4 paket 120 cm³ verir ve yeter; bu yüzden en az 4 paket açılır.",sira=True),

Q("karsilastirma","görselli","KG1","kolay","""Poyraz, kareli kâğıda Dünya'yı temsil eden mavi bir daire çiziyor. Ay için de K, L, M ve N dairelerini deniyor. Dünya'nın çapının Ay'ın çapının yaklaşık 4 katı olduğunu biliyor.

**Poyraz'ın çizdiği dairelerden hangisi Ay için uygundur?**""",
"K; çünkü çapı 2 kare, Dünya'nınki 8 karedir.",[
("L; çünkü çapı 1 kare, Dünya'nınki 8 karedir.","En küçük daireyi seçer; 8 : 1 = 8 kat eder, 4 kat olmalıdır."),
("M; çünkü çapı 4 kare, Dünya'nınki 8 karedir.","4 katı '4 kare' diye okur; 8 : 4 = 2 kat eder."),
("N; çünkü çapı 8 kare, Dünya'nınki 8 karedir.","Ay'ı Dünya ile eşit büyüklükte sanır; 8 : 8 = 1 kat eder.")],
"Dünya dairesi yan yana 8 kare kaplar. Ay'ın çapı bunun dörtte biri olmalıdır: 8 : 4 = 2 kare. Çapı 2 kare olan daire K'dir; L 1 kare, M 4 kare, N ise 8 kare genişliğindedir.",
"P12","Dairelerin çapları yalnız kareler sayılarak bulunur."),

Q("dallanmis_agac","görselli","KG8","orta","""Bilim kulübünün yarışmasında oyuncular, kutulardaki ifadeleri okuyup doğruysa "D", yanlışsa "Y" okunu izliyor. Yarışmacı Lina her kararını doğru vererek bir çıkışa ulaşıyor.

**Lina yarışmayı hangi çıkışta bitirmiştir?**""",
"2. çıkış",[
("1. çıkış","Ay'ın hacmini Dünya'nınkinden büyük sanır; bu ifade yanlış olduğu için Y oku izlenir."),
("3. çıkış","Dünya'nın Güneş çevresinde dolandığını yanlış sayar, sonra dönme süresini de 1 yıl sanır."),
("4. çıkış","İlk ifadeyi yanlış sayıp alt kutuya geçer; ilk ifade doğru olduğundan üst kutuya gidilmelidir.")],
"İlk ifade doğrudur: Dünya, Güneş'in çevresinde dolanır; D okuyla üst kutuya geçilir. Üst kutudaki ifade yanlıştır, çünkü Ay'ın hacmi Dünya'nınkinden küçüktür; Y okuyla 2. çıkışa ulaşılır. Alt kutudaki dönme ifadesine hiç gelinmez.",
"P13","Karar verilecek ifadeler yalnız şemadaki kutularda yazılıdır.",sira=True),

Q("dy_dizisi","bağlam","KG10","orta","""Radyo programı hazırlayan öğrenciler, yayından önce metinlerindeki bilgileri denetliyor. Metinde sırasıyla şu cümleler geçiyor: "Güneş, Dünya'nın çevresinde bir yılda dolanır." "Ay, Dünya'nın uydusudur." "Dünya, Ay'dan büyüktür." "Ay, kendi çevresinde dönmez."

**Cümleler sırayla doğru (D) ya da yanlış (Y) diye işaretlenirse hangi dizi elde edilir?**""",
"Y - D - D - Y",[
("D - D - D - Y","Bir yıllık süreyi görünce ilk cümleyi doğru sanır; dolanan Güneş değil Dünya'dır."),
("Y - D - D - D","Ay'ın hep aynı yüzünü gördüğümüz için dönmediğini sanır; Ay kendi çevresinde de döner."),
("Y - D - Y - Y","Ay ile Dünya'nın büyüklük sırasını ters kurar; Dünya, Ay'dan büyüktür.")],
"Birinci cümle yanlıştır; Dünya, Güneş'in çevresinde dolanır. İkinci ve üçüncü cümle doğrudur; Ay, Dünya'nın uydusudur ve ondan küçüktür. Dördüncü cümle yanlıştır; Ay, Dünya'nın çevresinde dolanırken kendi çevresinde de döner."),

Q("karsilastirma","görselli","KG15","zor","""Bir ilçede "Gerçek Ölçekli Gökyüzü" yürüyüşü düzenleniyor. Dünya modeli okula, Ay modeli okuldan 2 m uzağa konuyor. Gerçekte Güneş'in Dünya'ya uzaklığı, Ay'ın Dünya'ya uzaklığının yaklaşık 390 katı, Güneş'in çapı da Dünya'nın çapının 109 katıdır.

**Krokiye göre Güneş modeli nereye konmalıdır?**""",
"Stadyuma",[
("Fırına","390'ı 2 ile çarpmak yerine 2'ye böler ve 195 m bulur."),
("Parka","Uzaklık yerine çap oranını kullanır: 109 · 2 = 218 m."),
("Müzeye","390 katı 390 m diye okur; Ay modelinin 1 m değil 2 m uzakta olduğunu unutur.")],
"Ay modeli 2 m uzaktadır. Güneş bunun 390 katı uzağa konur: 2 · 390 = 780 m. Krokide okuldan 780 m uzakta olan yer stadyumdur. 109 kat çaplar arasındaki ilişkidir, uzaklık hesabında kullanılmaz.",
"P14","Yapıların okula uzaklıkları yalnız krokide yazılıdır."),

Q("hata_bulma","görselli","KG12","zor","""Parkta dolaşan Nil, yukarıdan çekilmiş bir fotoğrafa bakınca aklına Güneş, Dünya ve Ay geliyor. Fıskiyeyi Güneş'e, yürüyen adamı Dünya'ya, köpeği Ay'a benzetiyor. Oklar adamın ve köpeğin ilerleme yönünü gösteriyor. Nil, benzetmesini kuzeyden bakılan gerçek hareketlerle karşılaştırıyor.

**Nil'in benzetmesinde gerçek harekete <u>uymayan</u> durum hangisidir?**""",
"Köpeğin, adamın çevresinde dolandığı yön",[
("Adamın, fıskiyenin çevresinde dolandığı yön","Saat yönünün tersini saat yönü ile karıştırır; adamın yönü gerçekteki gibi saat yönünün tersidir."),
("Köpeğin, fıskiye yerine adamın çevresinde dolanması","Ay'ın doğrudan Güneş'in çevresinde dolandığını sanır; köpeğin adamı çevrelemesi gerçeğe uygundur."),
("Fıskiyenin, adamın yürüdüğü yolun ortasında bulunması","Merkezde Dünya'nın olduğunu düşünür; ortada Güneş'in bulunması gerçeğe uygundur.")],
"Kuzeyden bakıldığında Dünya da Ay da saat yönünün tersine dolanır. Adamın oku saat yönünün tersini, köpeğin oku ise saat yönünü gösterir; uymayan durum köpeğin yönüdür. Fıskiyenin ortada olması ve köpeğin adamı çevrelemesi gerçek sisteme uyar.",
"P15","İki dolanma yönü yalnız görseldeki oklardan anlaşılır."),

Q("model_yenileme","tablolu","KG6","orta","""Bir grup öğrenci modelini proje defterine kaydediyor. Bir kaynağı okuduktan sonra modelini yeniliyor ve ikinci sürümü de aynı tabloya yazıyor. Kaynakta okudukları cümleyi ise yazmayı unutuyorlar.

**Tablodaki değişikliğe göre öğrenciler hangi bilgiyi okumuş olabilir?**""",
"Dünya'nın çapı, Ay'ın çapının yaklaşık 4 katıdır.",[
("Güneş'in çapı, Dünya'nın çapının yaklaşık 109 katıdır.","Güneş topu iki sürümde de 40 cm'dir; bu bilgi okunsaydı Güneş topu değişirdi."),
("Ay, Dünya'nın çevresindeki turunu yaklaşık 27 günde bitirir.","Süre bilgisi hareketle ilgilidir; tabloda değişen yalnız bir topun çapıdır."),
("Ay, Güneş'in değil Dünya'nın çevresinde dolanan bir uydudur.","Ay'ın yolu iki sürümde de Dünya'nın çevresidir; bu satırda değişiklik yoktur.")],
"İki sürüm karşılaştırılınca yalnız Ay topunun çapı değişmiştir: 8 cm'den 2 cm'ye inmiştir. Dünya topu 8 cm olduğundan yeni oran 8 : 2 = 4'tür. Öğrenciler Dünya'nın çapının Ay'ın çapının yaklaşık 4 katı olduğunu okumuş olmalıdır.",
"P16","Modelde neyin değiştiği yalnız tablodan anlaşılır."),

Q("oncullu","öncüllü","KG8","kolay","""Bir çocuk müzesi, Güneş, Dünya ve Ay'ı gösteren hareketli bir sergi hazırlatacak. Sergiyi yapacak ustaya verilmek üzere şu maddeler yazılıyor.

**Sergi için yazılan**
I. Dünya küresi, Güneş küresinin çevresinde dolanmalıdır.
II. Ay küresi, Dünya küresinden küçük yapılmalıdır.
III. Dünya küresi, kendi çevresinde de dönmelidir.

**maddelerinden hangileri gerçeğe uygundur?**""",
"I, II ve III",[
("Yalnız II","Yalnız büyüklüğe bakar; dolanma ve dönme maddeleri de gerçeğe uygundur."),
("I ve II","Güneş'in çevresinde dolanan Dünya'nın ayrıca dönmediğini sanır; Dünya iki hareketi birlikte yapar."),
("I ve III","Ay'ı Dünya kadar büyük sanır; Ay, Dünya'dan küçüktür.")],
"I doğrudur, Dünya yaklaşık bir yılda Güneş'in çevresinde dolanır. II doğrudur, Ay'ın hacmi Dünya'nınkinden küçüktür. III doğrudur, Dünya dolanırken kendi çevresinde de yaklaşık 1 günde bir döner. Üç madde de sergide gösterilmelidir.",sira=True),

Q("deney_yorumlama","görselli","KG15","orta","""Bir öğrenci grubu, hamurdan yaptığı Güneş, Dünya ve Ay modellerinin hacmini suyla karşılaştırıyor. Ağzına kadar dolu özdeş kovalara modelleri tek tek batırıyor. Taşan suyu, her kovanın yanındaki özdeş bardakta topluyor. Kovalar saydam olmadığı için modeller görünmüyor.

**Bardaklardaki su miktarına göre hangi model hangi kovaya batırılmıştır?**""",
"Yıldız: Dünya, üçgen: Güneş, daire: Ay",[
("Yıldız: Güneş, üçgen: Dünya, daire: Ay","Kovaların soldan sağa sırasını büyüklük sırası sanır; en çok su üçgenli kovadan taşmıştır."),
("Yıldız: Dünya, üçgen: Ay, daire: Güneş","Çok su taşıran modeli en küçük sanır; büyük hacimli model daha çok su taşırır."),
("Yıldız: Ay, üçgen: Güneş, daire: Dünya","Güneş'i doğru bulur ama Ay ile Dünya'nın hacim sırasını ters kurar.")],
"Dolu kovaya batan cisim, kendi hacmi kadar su taşırır. En çok su üçgenli kovanın bardağındadır; burada en büyük model olan Güneş vardır. En az su daireli kovadan taşmıştır; burada Ay vardır. Ortadaki miktar Dünya'yı gösterir.",
"P17","Taşan su miktarları yalnız görseldeki bardaklarda görülür."),

Q("karar_verme","tablolu","KG9","zor","""Bir mucit, motorlarla çalışan dört Güneş, Dünya ve Ay düzeneği yapıyor. Her düzenekte Dünya'nın ve Ay'ın bir turunu tamamlama süresini ölçüyor. Gerçekte Dünya Güneş'in çevresinde 1 tur atarken Ay, Dünya'nın çevresinde yaklaşık 13 tur atar.

**Tablodaki sürelere göre hangi düzenek bu ilişkiyi doğru göstermektedir?**""",
"L düzeneği",[
("K düzeneği","Tabloda 13 sayısını görünce seçer; burada Ay 13 dakikada, Dünya 1 dakikada tur atar, ilişki terstir."),
("M düzeneği","İki süreyi de 13 dakika görür; Dünya 1 tur atarken Ay da yalnız 1 tur atar."),
("N düzeneği","Süresi 13 olan tek cisme bakar; 39 : 13 = 3, Ay yalnız 3 tur atar.")],
"Dünya'nın bir tur süresi Ay'ın bir tur süresine bölünür. L'de 26 : 2 = 13'tür; Dünya bir tur atarken Ay 13 tur atar. K'de Dünya, Ay'dan daha çabuk tur atar; M'de tur sayıları eşittir; N'de Ay yalnız 3 tur atar.",
"P18","Düzeneklerin tur süreleri yalnız tabloda verilir.",sira=True),

Q("karsilastirma","bağlam","KG2","kolay","""Dünya'nın iki hareketi vardır: kendi ekseni çevresinde dönme ve Güneş'in çevresinde dolanma.

**Dünya, Güneş'in çevresinde bir tur atarken kendi çevresinde yaklaşık kaç kez döner?**""",
"365",[
("1","İki hareketin birlikte başlayıp birlikte bittiğini sanır; dönme 1 gün, dolanma yaklaşık 365 gün sürer."),
("27","Ay'ın Dünya çevresindeki tur süresini gün olarak yazar."),
("109","Güneş'in çapının Dünya'nın çapının kaç katı olduğunu gösteren sayıyı yazar.")],
"Dünya kendi çevresinde yaklaşık 1 günde bir kez döner. Güneş'in çevresindeki bir turu ise yaklaşık 365 gün sürer. Bu süre içinde yaklaşık 365 kez döner; 27 gün Ay'ın dolanma süresidir.",sira=True,baglam=False),

Q("karsilastirma","görselli","KG8","orta","""Matematik ve fen öğretmenleri ortak bir etkinlik hazırlıyor. Her kavanozdaki bir bilye 1 Ay'ın hacmini, kavanozdaki bütün bilyeler ise Dünya'nın hacmini gösterecek. Dört kavanozdan yalnız biri Dünya ile Ay'ın hacimlerini gerçeğe yakın karşılaştırıyor.

**Öğretmenler hangi kavanozu kullanmalıdır?**""",
"M kavanozu",[
("K kavanozu","Çaplar arasındaki 4 katı hacim için de geçerli sayar; 4 Ay, Dünya'nın hacmini doldurmaz."),
("L kavanozu","Ay'ın dolanma süresi olan 27 günü hacim ilişkisi sanır."),
("N kavanozu","Güneş'in çapının Dünya'nın çapının 109 katı olmasını Dünya-Ay hacmiyle karıştırır.")],
"Dünya'nın hacmi Ay'ın hacminin yaklaşık 50 katıdır; bu yüzden 50 bilyeli M kavanozu uygundur. Dünya'nın çapı Ay'ınkinin yaklaşık 4 katıdır ama hacim en, boy ve yükseklikle birlikte arttığından 4 bilye yetmez. 27 gün Ay'ın tur süresi, 109 ise Güneş ile Dünya'nın çap ilişkisidir.",
"P19","Kavanozlardaki bilye sayıları yalnız görseldedir.",sira=True),

Q("varsayim","bağlam","KG5","orta","""Barış'ın modelinde lamba Güneş'i, mavi top Dünya'yı, gri top Ay'ı temsil ediyor. Barış mavi topu lambanın çevresinde, gri topu da mavi topun çevresinde yürütüyor. Mavi topu kendi çevresinde ise hiç döndürmüyor.

**Barış mavi topu kendi çevresinde de döndürseydi modeli hangi durumu ek olarak gösterebilirdi?**""",
"Dünya'nın yaklaşık 1 günde tamamladığı hareketi",[
("Dünya'nın yaklaşık 365 günde tamamladığı hareketi","Dolanmayı dönme sanır; mavi top lambanın çevresinde yürüdüğü için bu hareket zaten gösterilmiştir."),
("Ay'ın yaklaşık 27 günde tamamladığı hareketi","Gri top mavi topun çevresinde yürütüldüğünden bu hareket zaten gösterilmiştir."),
("Dünya'nın Güneş'ten daha küçük bir cisim olmasını","Büyüklük ilişkisi topun dönmesiyle değil topların boyutuyla gösterilir.")],
"Mavi topun lambanın çevresinde yürütülmesi Dünya'nın dolanmasını, gri topun yürütülmesi Ay'ın dolanmasını gösterir. Eksik olan, Dünya'nın kendi ekseni çevresindeki dönmesidir; bu hareket yaklaşık 1 gün sürer. Topu döndürmek büyüklükler hakkında yeni bilgi vermez."),
]
T+=[
Q("model_benzetme","uzun şıklı","KG3","zor","""İki öğrenci Ay'ı, bahçedeki ağaç ise Dünya'yı temsil ediyor. Öğrenciler ağacın çevresinde birer tur atarken dört ayrı yerde yukarıdan fotoğrafları çekiliyor. Şapkalarının siperi, yüzlerinin baktığı yönü gösteriyor. Dünya'dan bakıldığında Ay'ın hep aynı yüzü görülür.

**Ay'ın hareketini hangi öğrenci doğru canlandırmıştır ve bunun gerekçesi nedir?**""",
"Yıldızlı; ağaca hep yüzünü döndüğü için bir turda kendi çevresinde de bir kez dönmüştür.",[
("Yıldızlı; ağaca hep yüzünü döndüğü için tur boyunca kendi çevresinde hiç dönmemiştir.","Doğru öğrenciyi seçer ama gerekçesi yanlıştır; siper tur boyunca dört ayrı yöne bakmıştır."),
("Üçgenli; siperi hep aynı yöne baktığı için ağaçtan onun hep aynı yüzü görülmüştür.","Aynı yöne bakmayı aynı yüzü göstermek sanır; ağaçtan bazen yüzü bazen sırtı görülür."),
("Üçgenli; siperi hep aynı yöne baktığı için bir turda kendi çevresinde bir kez dönmüştür.","Yönü hiç değişmeyen öğrencinin döndüğünü sanır; bu öğrenci kendi çevresinde dönmemiştir.")],
"Yıldızlı öğrencinin siperi dört yerde de ağaca dönüktür; ağaçtan hep yüzü görülür. Bunun için siperi sırayla dört ayrı yöne çevrilmiş, yani öğrenci kendi çevresinde bir kez dönmüştür. Üçgenli öğrencinin siperi hep aynı yöne baktığından ağaçtan bazen yüzü, bazen sırtı görülür. Ay da bir turunda kendi çevresinde bir kez döner.",
"P20","Öğrencilerin baktığı yönler yalnız fotoğraflarda görülür."),

Q("surec_siralama","görselli","KG17","kolay","""Bir grup öğrenci, proje günlüğündeki dört kartı yere düşürünce kartların sırası bozuluyor. Kartlar, Güneş, Dünya ve Ay modelini yaparken izledikleri adımları anlatıyor.

**Kartlar yapılış sırasına göre nasıl dizilmelidir?**""",
"L - N - K - M",[
("N - L - M - K","Araştırmadan önce model kurar, karşılaştırmadan önce de değişiklik yapar; değişikliğin dayanağı kalmaz."),
("L - K - N - M","Model kurulmadan karşılaştırma yapar; ortada karşılaştırılacak bir model yoktur."),
("L - N - M - K","Ay topunu nedenini bilmeden değiştirir; değişiklik, kaynakla karşılaştırmadan sonra gelir.")],
"Önce bilgi toplanır (L), sonra bu bilgiyle ilk model kurulur (N). Model bilimsel kaynakla karşılaştırılınca (K) Ay topunun büyük olduğu fark edilir. Son adımda top değiştirilir ve model yeniden sunulur (M).",
"P21","Adımların ne olduğu yalnız kartlarda yazılıdır."),

Q("hata_bulma","tablolu","KG4","orta","""Dört grup, Güneş ve Dünya için balon ve boncuk seçiyor. Bütün grupların amacı, Güneş'in çapını Dünya'nın çapının 109 katı yapmak. Öğretmen, grupların tabloya yazdığı çapları denetleyince bir grubun hata yaptığını görüyor.

**Tabloya göre hata yapan grup ve yapması gereken düzeltme hangisidir?**""",
"2. grup; Güneş balonunun çapı 218 cm olmalıdır.",[
("1. grup; Güneş balonunun çapı 110 cm olmalıdır.","Katı toplama sanır; 1 · 109 = 109 olduğundan 1. grup doğrudur."),
("3. grup; Güneş balonunun çapı 109 cm olmalıdır.","Bütün balonları 109 cm bekler; 0,5 · 109 = 54,5 olduğundan 3. grup doğrudur."),
("4. grup; Güneş balonunun çapı 113 cm olmalıdır.","4 ile 109'u toplar; 4 · 109 = 436 olduğundan 4. grup doğrudur.")],
"Her satırda Dünya'nın çapı 109 ile çarpılır: 1 · 109 = 109, 2 · 109 = 218, 0,5 · 109 = 54,5 ve 4 · 109 = 436. Tabloda 2. grup Güneş için 109 cm yazmıştır; bu, Dünya'sının 109 katı değildir. Doğru değer 218 cm'dir.",
"P22","Grupların seçtiği çaplar yalnız tabloda verilir."),

Q("neden_sonuc","görselli","KG17","orta","""Panayırda gezen Asya, elindeki madeni parayı bir gözünün önüne tutuyor ve uzaktaki kocaman balonu görseldeki gibi görüyor. Bu durum ona, Ay ile Güneş'in gökyüzünde neredeyse aynı büyüklükte görünmesini hatırlatıyor.

**Asya'nın gördüğü durum, Ay ile Güneş hakkında neyi açıklamaya yardım eder?**""",
"Küçük olan Ay, bize çok daha yakın olduğu için Güneş kadar büyük görünür.",[
("Güneş ile Ay'ın hacimleri eşit olduğu için ikisi de aynı büyüklükte görünür.","Görünen büyüklüğü gerçek büyüklük sanır; para da balonla aynı büyüklükte değildir."),
("Küçük olan Güneş, bize daha yakın olduğu için Ay kadar büyük görünür.","Güneş ile Ay'ın yerini değiştirir; büyük ve uzak olan Güneş'tir."),
("Büyük olan Ay, bize daha uzak olduğu için Güneş kadar küçük görünür.","Parayı Güneş'e benzetir; oysa uzaktaki büyük balonun karşılığı Güneş'tir.")],
"Görselde küçük para göze yakın olduğundan, uzaktaki çok büyük balonu neredeyse örtmektedir. Ay da Güneş'ten çok küçüktür ama Dünya'ya çok daha yakındır; bu yüzden ikisi gökyüzünde yakın büyüklükte görünür. Görünüş, gerçek büyüklüklerin eşit olduğunu göstermez.",
"P23","Küçük paranın büyük balonu örttüğü yalnız görselde görülür."),

Q("gorus_degerlendirme","bağlam","KG18","zor","""Bir münazarada Umut, "Güneş ile Ay aynı büyüklüktedir, çünkü gökyüzünde aynı büyüklükte görünürler." diyor. Karşı takım, Umut'un görüşünü ölçülmüş bilgilerle çürütmek istiyor.

**Karşı takım hangi iki bilgiyi birlikte kullanmalıdır?**""",
"Güneş'in çapı Ay'ınkinin yaklaşık 400 katıdır; Güneş, Ay'dan çok daha uzaktadır.",[
("Güneş kendi ışığını yayar; Ay, Güneş'ten aldığı ışığı yansıtır.","Işık bilgisi doğrudur ama iki cismin büyüklüğünü karşılaştırmaz."),
("Ay, Dünya'nın çevresinde dolanır; Dünya, Güneş'in çevresinde dolanır.","Hareket bilgisi doğrudur ama büyüklüklerin eşit olup olmadığını göstermez."),
("Ay'ın bir turu yaklaşık 27 gün, Dünya'nın bir turu yaklaşık 365 gün sürer.","Süreler doğrudur ama görünüşün neden yanılttığını açıklamaz.")],
"Umut, görünen büyüklüğü gerçek büyüklük sanmaktadır. Bunu çürütmek için önce gerçek çapların farklı olduğu, sonra da büyük olanın neden küçük göründüğü gösterilmelidir. Çap ve uzaklık bilgisi birlikte bu işi yapar; ışık, yön ve süre bilgileri doğru olsa da büyüklükle ilgili değildir."),

Q("karsilastirma","tablolu","KG15","kolay","""Uzay kampında öğrencilere üç kimlik kartı dağıtılıyor. Kartlar Güneş, Dünya ve Ay'a ait ama üzerlerinde ad yerine K, L ve M yazıyor. Kamp görevlisi kartlardaki bilgileri bir tabloda topluyor.

**Tablodaki bilgilere göre K, L ve M hangi gök cisimleridir?**""",
"K: Ay, L: Dünya, M: Güneş",[
("K: Dünya, L: Ay, M: Güneş","K'nin L çevresinde dolandığını ters okur; uydu olan, öteki cismin çevresinde dolanandır."),
("K: Ay, L: Güneş, M: Dünya","L'nin de M'nin çevresinde dolandığını gözden kaçırır; Güneş, Dünya'nın çevresinde dolanmaz."),
("K: Güneş, L: Dünya, M: Ay","Kartların sırasını büyükten küçüğe sanır; M hiçbirinin çevresinde dolanmadığı için Ay olamaz.")],
"K, L'nin çevresinde dolanır ve kendi çevresindeki dönüşü 27 gün sürer; bu Ay'dır. L, M'nin çevresinde dolanır ve 1 günde döner; bu Dünya'dır. M bu cisimlerin hiçbirinin çevresinde dolanmaz; Güneş'tir.",
"P24","Cisimlerin hareket bilgileri yalnız tabloda verilir."),

Q("veri_yorumlama","görselli","KG6","zor","""Bir takvim ressamı, Dünya'nın Güneş çevresindeki yolunu kuzeyden bakılıyormuş gibi çiziyor ve dört yeri harfle işaretliyor. Dünya bir harften ötekine yaklaşık 3 ayda geçiyor. Ressamın doğum gününde Dünya M'de bulunuyor.

**Ressamın doğum gününden 9 ay önce Dünya hangi harfteydi?**""",
"N",[
("K","9 ayı iki aralık sayar; 9 : 3 = 3 aralık geriye gidilmelidir."),
("L","9 ay önce yerine 9 ay sonraki yeri bulur; M'den ileri üç adımda L'ye gelinir."),
("M","9 ayda Dünya'nın turunu tamamladığını sanır; tam tur yaklaşık 12 ay sürer.")],
"Ok, Dünya'nın K → L → M → N sırasıyla ilerlediğini gösterir. 9 ay 3 aralıktır; M'den geriye doğru 3 adım gidilir: L, K, N. Dünya doğum gününden 9 ay önce N'dedir; oradan 9 ayda K, L ve M'ye ulaşır.",
"P25","Harflerin yeri ve dolanma yönü yalnız çizimdedir.",sira=True),

Q("karar_verme","görselli","KG8","kolay","""Bir pastacı, bilim şenliği için kurabiye tabakları hazırlıyor. Her tabakta sarı kurabiye Güneş'i, mavi kurabiye Dünya'yı, gri kurabiye Ay'ı temsil ediyor. Şenlik görevlisi, büyüklük sırası doğru olan tabağı seçecek.

**Görevli hangi işaretli tabağı seçmelidir?**""",
"Üçgen",[
("Yıldız","Mavinin en büyük olduğu tabağı seçer; Dünya, Güneş'ten büyük sanılmıştır."),
("Daire","Sarının büyük olmasına bakar ama gri kurabiyenin maviden büyük olduğunu gözden kaçırır."),
("Kare","Üç kurabiyenin eşit olduğu tabağı seçer; gök cisimlerinin aynı büyüklükte olduğunu sanır.")],
"Büyüklük sırası Güneş, Dünya, Ay'dır; yani sarı en büyük, mavi ortanca, gri en küçük olmalıdır. Bu sıra yalnız üçgen işaretli tabakta vardır. Daire işaretli tabakta sarı en büyüktür ama gri maviden büyüktür.",
"P26","Kurabiyelerin büyüklük sırası yalnız görselde görülür."),

Q("oncullu","öncüllü","KG11","zor","""Sude ve grubu, bir yıl boyunca aynı kişinin kullanacağı kollu bir Güneş, Dünya ve Ay modeli yapıyor. Kol çevrilince Dünya topu Güneş'in çevresinde bir tur atıyor. Grup, Ay topunun hareketini de gerçeğe uygun kurmak istiyor.

**Buna göre Ay topu için yapılan**
I. Dünya topuna bağlanmalı ve onun çevresinde dolanmalıdır.
II. Dünya topu bir tur atarken yalnızca bir tur atmalıdır.
III. Dünya topuyla birlikte Güneş'in çevresinde de yol almalıdır.

**önerilerinden hangileri uygulanmalıdır?**""",
"I ve III",[
("Yalnız I","Ay'ın Güneş çevresinde yol almadığını sanır; Dünya ilerledikçe Ay da onunla ilerler."),
("I ve II","Ay'ın turunun da bir yıl sürdüğünü düşünür; Ay bir yılda yaklaşık 13 tur atar."),
("II ve III","Ay'ı Dünya'dan bağımsız düşünür; Ay topu Dünya topuna bağlanmazsa uydu gibi davranmaz.")],
"I uygundur, Ay Dünya'nın uydusudur ve onun çevresinde dolanır. II uygun değildir; Dünya'nın bir turu yaklaşık 365 gün, Ay'ınki yaklaşık 27 gün sürdüğünden Ay birden çok tur atmalıdır. III uygundur; Ay, Dünya ile birlikte Güneş'in çevresini de dolaşır.",sira=True),

Q("veri_yorumlama","tablolu","KG9","kolay","""Atölyedeki dört öğrenci, Dünya modeli için yaptıkları hamur topun boşlukta ne kadar yer kapladığını yazmak istiyor. Her öğrenci topla ilgili bir ölçüm yapıp sonucu tabloya kaydediyor.

**Hangi öğrencinin kaydı topun hacmini bildirmektedir?**""",
"Dilek'in kaydı",[
("Berat'ın kaydı","Topun genişliğini hacim sanır; cm uzunluk birimidir."),
("Aylin'in kaydı","Topun kütlesini hacim sanır; gram maddenin miktarını bildirir."),
("Cenk'in kaydı","En büyük sayıya bakar; dakika süre birimidir, yer kaplamayı göstermez.")],
"Bir maddenin boşlukta kapladığı yere hacim denir; birimi cm³ ya da m³'tür. Tabloda birimi cm³ olan tek kayıt Dilek'inkidir. Berat uzunluk, Aylin kütle, Cenk ise süre ölçmüştür.",
"P27","Ölçüm sonuçları ve birimleri yalnız tabloda yazılıdır."),

Q("hata_bulma","görselli","KG4","zor","""Kodlama kulübündeki Ekin, bir animasyon için dört komut yazıyor. Animasyonda 1 saniye 1 günü gösteriyor. Program çalışınca Ay topu ekranda Dünya'dan ayrılıp tek başına gidiyor.

**Ekin'in animasyonunu düzeltmek için hangi komutta nasıl bir değişiklik yapılmalıdır?**""",
"4. komutta \"Güneş'in çevresinde\" yerine \"Dünya'nın çevresinde\" yazılmalıdır.",[
("4. komutta \"27 saniyede\" yerine \"365 saniyede\" yazılmalıdır.","Sorunu sürede arar; 27 saniye doğrudur, Ay yanlış cismin çevresinde dolandırılmıştır."),
("2. komutta \"Güneş'in çevresinde\" yerine \"Ay'ın çevresinde\" yazılmalıdır.","Dünya'yı Ay'ın çevresinde dolandırır; doğru olan komutu bozar."),
("3. komutta \"1 saniyede\" yerine \"27 saniyede\" yazılmalıdır.","Dünya'nın dönme süresini Ay'ınkiyle karıştırır; Dünya 1 günde bir kez döner.")],
"1, 2 ve 3. komutlar gerçeğe uygundur: Güneş ortadadır, Dünya 365 günde dolanır ve 1 günde döner. 4. komut Ay'ı Güneş'in çevresinde dolandırdığından Ay, Dünya'dan ayrılır. Süre doğru olduğu için yalnız dolanılan cisim değiştirilmelidir.",
"P28","Komutların içeriği yalnız ekrandaki bloklarda yazılıdır."),

Q("karsilastirma","bağlam","KG13","zor","""Bir belediye, parka Güneş, Dünya ve Ay heykelleri yaptıracak. Yer dar olduğu için Güneş heykelinin çapı en çok 220 cm olabilir. Güneş'in çapı Dünya'nın çapının 109 katı alınacak ve Dünya heykelinin çapı santimetre olarak tam sayı seçilecek.

**Dünya heykelinin çapı en çok kaç santimetre olabilir?**""",
"2",[
("1","Koşulu sağlayan ilk değeri bulunca durur; 2 cm için de 218 cm çıkar ve sınır aşılmaz."),
("3","220 : 109 işleminin sonucunu yukarı yuvarlar; 3 · 109 = 327 cm sınırı aşar."),
("4","Dünya-Ay arasındaki 4 kat ilişkisini kullanır; 4 · 109 = 436 cm sınırı aşar.")],
"Dünya 1 cm olursa Güneş 109 cm, 2 cm olursa 218 cm, 3 cm olursa 327 cm olur. Güneş heykeli en çok 220 cm olabildiğinden 218 cm uygundur, 327 cm uygun değildir. En büyük değer 2 cm'dir.",sira=True),

Q("olumsuz_kok","bağlam","KG10","kolay","""Okul gazetesinin "Biliyor musunuz?" köşesine Güneş, Dünya ve Ay ile ilgili dört cümle geliyor. Yayın kurulu, bilimsel olmayan cümleyi basmayacak.

**Yayın kurulu hangi cümleyi <u>basmamalıdır</u>?**""",
"Dünya, bir günde Güneş'in çevresini dolaşır.",[
("Ay, Dünya'nın çevresinde dolanan bir uydudur.","Uydu kavramını bilmediği için yanlış sanır; bu cümle doğrudur."),
("Güneş, Dünya'dan ve Ay'dan daha büyüktür.","Gökyüzünde küçük göründüğü için yanlış sanır; bu cümle doğrudur."),
("Dünya, kendi ekseni çevresinde de döner.","Dünya'nın yalnız dolandığını sanır; dönme hareketi de vardır.")],
"Dünya'nın bir günde tamamladığı hareket, kendi ekseni çevresindeki dönmesidir. Güneş'in çevresindeki dolanması yaklaşık 365 gün sürer; bu yüzden bir günlük dolanma cümlesi basılmamalıdır. Öteki üç cümle bilimsel bilgilere uygundur."),

Q("model_yenileme","görselli","KG5","zor","""Müze deposunda, kolu çevrilince çalışan eski bir model bulunuyor. Lamba Güneş'i, mavi küre Dünya'yı, gri küre Ay'ı temsil ediyor. Müze görevlisi, her kürenin hangi çubuğa bağlı olduğunu inceliyor ve modeli gerçeğe uygun duruma getirmek istiyor.

**Görevlinin modelde yapması gereken değişiklik hangisidir?**""",
"Gri kürenin çubuğunu lambadan söküp mavi küreye bağlamak",[
("Mavi kürenin çubuğunu lambadan söküp gri küreye bağlamak","Dünya'yı Ay'ın çevresinde dolandırır; Dünya, Güneş'in çevresinde dolanmalıdır."),
("Gri kürenin çubuğunu mavi kürenin çubuğu kadar uzatmak","Yalnız uzaklığı değiştirir; gri küre hâlâ lambanın çevresinde dolanır."),
("Mavi küre ile gri kürenin yerlerini birbiriyle değiştirmek","Yer değişse de iki küre lambaya bağlı kalır; Ay yine Dünya'nın çevresinde dolanmaz.")],
"Modelde iki çubuk da lambanın direğine bağlıdır; kol çevrilince gri küre lambanın çevresinde dolanır. Oysa Ay, Dünya'nın çevresinde dolanır. Gri kürenin çubuğu mavi küreye bağlanırsa Ay, Dünya'nın çevresinde dolanırken onunla birlikte Güneş'in çevresinde de ilerler.",
"P29","Gri kürenin hangi parçaya bağlı olduğu yalnız görselde görülür."),

Q("karsilastirma","görselli","KG7","zor","""Bir ders kitabı çizeri, gök cisimlerinin çaplarını aynı doğru üzerinde göstermek istiyor. Ay ile Dünya'yı yerleştiriyor ama Güneş kâğıda sığmıyor. Güneş'in çapı yaklaşık 1 400 000 km'dir.

**Çizer aynı ölçeği kullanırsa Güneş'in noktası sıfırdan ne kadar uzağa gelir?**""",
"14 m",[
("14 cm","1 cm'yi 100 000 km sanır; doğru üzerinde her 1 cm 1000 km'dir."),
("140 cm","1 400 000'i 10 000'e böler; oysa 1 cm 1000 km'yi gösterir."),
("140 m","1400 cm'yi metreye çevirirken 100 yerine 10'a böler.")],
"Doğruda 1 cm, 1000 km'yi göstermektedir. 1 400 000 : 1000 = 1400 cm eder; bu da 14 m'dir. Dünya sıfırdan yaklaşık 13 cm uzaktayken Güneş'in 14 m uzağa gelmesi, Güneş'in ne kadar büyük olduğunu gösterir.",
"P30","1 cm'nin kaç kilometreyi gösterdiği yalnız çizilen doğrudan okunur."),

Q("neden_sonuc","bağlam","KG17","kolay","""Bir çocuk dergisinde Ay'ın ağzından yazılmış bir mektup yayımlanıyor: "Dünya'nın çevresinde dolanıyorum. Dünya nereye giderse ben de onunla giderim. Bir yılın sonunda ben de …"

**Mektubun son cümlesi hangi ifadeyle tamamlanırsa bilimsel olur?**""",
"Dünya'yla birlikte Güneş'in çevresini dolaşmış olurum.",[
("Dünya'nın çevresinde yalnızca bir tur atmış olurum.","Ay'ın turunu da bir yıl sanır; Ay bir turunu yaklaşık 27 günde bitirir."),
("Dünya'dan ayrılıp Güneş'e biraz daha yaklaşmış olurum.","Dolanmayı uzaklaşma sanır; Ay, Dünya'nın çevresinde kalır."),
("Dünya'yı kendi çevremde bir kez dolaştırmış olurum.","Uydu ile gezegenin görevini ters çevirir; Ay, Dünya'nın çevresinde dolanır.")],
"Dünya bir yılda Güneş'in çevresini dolaşır. Ay da Dünya'nın çevresinde dolanırken onunla birlikte ilerlediği için aynı sürede Güneş'in çevresini dolaşmış olur. Bu sırada Dünya'nın çevresinde bir değil, yaklaşık 13 tur atar."),

Q("model_yenileme","görselli","KG6","orta","""Bir kütüphanenin tavanına Güneş, Dünya ve Ay süsü asılıyor. Süs, açılıştan sonra yenileniyor. Yıldızlı görsel süsün ilk hâlini, üçgenli görsel yenilenmiş hâlini gösteriyor. Oklar, kürelerin döndüğü yolu belirtiyor.

**Bu yenileme hangi yanlış düşünceyi düzeltmiştir?**""",
"Güneş'in, Dünya'nın çevresinde dolandığı düşüncesini",[
("Ay'ın, Dünya'nın çevresinde dolandığı düşüncesini","Doğru bir bilgiyi yanlış sanır; gri küre iki süste de mavi kürenin çevresindedir."),
("Dünya'nın, Ay'dan daha büyük olduğu düşüncesini","Doğru bir bilgiyi yanlış sanır; mavi küre iki süste de griden büyüktür."),
("Güneş'in, Dünya'dan daha küçük olduğu düşüncesini","İki süste de sarı kürenin en büyük olduğunu gözden kaçırır; büyüklükler değişmemiştir.")],
"İlk süste mavi küre ortadadır ve sarı küre onun çevresinde dolanır. Yenilenen süste sarı küre ortaya alınmış, mavi küre onun çevresine geçirilmiştir. Kürelerin büyüklükleri ve gri kürenin mavi küreye bağlı olması değişmediği için düzeltilen düşünce, Güneş'in Dünya'nın çevresinde dolandığıdır.",
"P31","Süsün yenilenmeden önceki ve sonraki düzeni yalnız görseldedir."),

Q("veri_yorumlama","grafikli","KG15","zor","""Bir gezegen evinde gösterim yapan makine, Dünya ile Ay'ın turlarını sayıyor. Görevli, bu sayılarla bir grafik hazırlıyor. Dünya'nın her turu 365 gün kabul ediliyor.

**Makine Ay'ın 39 turunu gösterdiğinde Dünya kendi çevresinde yaklaşık kaç kez dönmüş olur?**""",
"1095",[
("3","Dünya'nın Güneş çevresindeki tur sayısını yazar; sorulan kendi çevresindeki dönüştür."),
("365","Bir yıldaki dönüşü yazar; Ay 39 tur attığında 3 yıl geçmiştir."),
("1460","Grafikteki son değer olan 4 turu kullanır: 4 · 365 = 1460.")],
"Grafikte Ay'ın 39 turu, Dünya'nın Güneş çevresindeki 3 turuna karşılık gelir. Dünya her turda yaklaşık 365 kez kendi çevresinde döner: 3 · 365 = 1095. Yalnız 3 yazmak dolanma ile dönmeyi karıştırmak olur.",
"P32","Ay'ın 39 turunun Dünya'nın kaç turuna denk geldiği yalnız grafikten okunur.",sira=True),

Q("neden_sonuc","uzun şıklı","KG12","kolay","""Bir minibüs, köy meydanındaki çeşmenin çevresinde dolanıyor. Minibüsün içindeki oyuncak pervane de hiç durmadan kendi çevresinde dönüyor. Öğretmen, "Minibüsle birlikte ilerleyen pervane bana Dünya'yı hatırlatıyor." diyor.

**Öğretmenin bu benzetmeyi kurmasının nedeni hangisidir?**""",
"Dünya da Güneş'in çevresinde dolanırken kendi çevresinde döner.",[
("Dünya da kendi çevresinde dönerken bir yerde sabit kalır.","Pervanenin minibüsle ilerlediğini gözden kaçırır; Dünya da yer değiştirir."),
("Dünya da Ay'ın çevresinde dolanırken kendi çevresinde döner.","Çeşmeyi Ay sanır; Dünya, Ay'ın değil Güneş'in çevresinde dolanır."),
("Dünya da Güneş'in çevresinde dolanırken kendi çevresinde dönmez.","Pervanenin hiç durmadan döndüğünü atlar; Dünya'nın dönme hareketi vardır.")],
"Pervane aynı anda iki hareket yapar: minibüsle birlikte çeşmenin çevresinde dolanır ve kendi çevresinde döner. Dünya da Güneş'in çevresinde yaklaşık 365 günde dolanırken kendi çevresinde 1 günde bir döner. Benzetmenin nedeni iki hareketin birlikte olmasıdır."),

Q("gorus_degerlendirme","uzun şıklı","KG18","zor","""Işıl, bir A4 kâğıdına Dünya'yı 1 cm çaplı bir daireyle çiziyor. Aynı ölçekle Güneş'i ve Ay'ı da aynı kâğıda çizmek istiyor. Kâğıdın uzun kenarı yaklaşık 30 cm'dir. Güneş'in çapı Dünya'nın çapının yaklaşık 109 katı, Dünya'nın çapı Ay'ın çapının yaklaşık 4 katıdır.

**Işıl'ın planı ile ilgili hangi değerlendirme doğrudur?**""",
"Ay kâğıda sığar ama Güneş'in çapı 109 cm olacağı için kâğıda sığmaz.",[
("İkisi de sığar; Güneş 27 cm, Ay 4 cm çaplı çizilirse ölçek bozulmaz.","Güneş için 109'u 4'e böler, Ay için 4 ile çarpar; iki ilişki de yanlış kullanılmıştır."),
("Güneş sığar ama Ay'ın çapı 4 cm olacağı için kâğıtta yer kalmaz.","Ay'ı Dünya'dan büyük sanır; Ay'ın çapı 1 cm'nin dörtte biri kadardır."),
("İkisi de sığmaz; Ay ile Güneş, Dünya'dan çok daha büyük çizilmelidir.","Ay'ın Dünya'dan küçük olduğunu gözden kaçırır; Ay kâğıtta kolayca yer bulur.")],
"Aynı ölçekte Güneş'in çapı 1 · 109 = 109 cm olur; 30 cm'lik kâğıda sığmaz. Ay'ın çapı ise 1 : 4 = 0,25 cm, yani 2,5 mm'dir ve kolayca sığar. Bu yüzden kitaplardaki Güneş, Dünya ve Ay çizimleri çoğunlukla ölçeksizdir."),

Q("model_yenileme","bağlam","KG2","orta","""Bir köy okulunda öğrenciler Güneş için balkabağı, Dünya için nohut, Ay için mercimek kullanıyor. Balkabağını ortaya koyup nohudu onun, mercimeği de nohudun çevresinde dolaştırıyorlar. Nohut kaybolunca yerine aynı büyüklükte mavi bir boncuk koyuyorlar.

**Boncuk kullanılınca modelde ne değişir?**""",
"Yalnız malzeme değişir; büyüklük sırası ve hareketler aynı kalır.",[
("Büyüklük sırası bozulur; Dünya artık Ay'dan küçük görünür.","Farklı malzemenin büyüklüğü değiştirdiğini sanır; boncuk nohutla aynı büyüklüktedir."),
("Hareketler bozulur; Ay artık Dünya'nın çevresinde dolanamaz.","Hareketin malzemeye bağlı olduğunu sanır; mercimek boncuğun çevresinde de dolaştırılabilir."),
("Model bozulur; Dünya yalnızca yuvarlak bir besinle gösterilebilir.","Modeli gerçeğin aynısı sanır; model, gösterilecek özelliği taşıyan her cisimle kurulabilir.")],
"Boncuk nohutla aynı büyüklükte olduğu için hâlâ balkabağından küçük, mercimekten büyüktür. Dolaştırma biçimi de aynı kalır. Modelde önemli olan, büyüklük sırası ve hareketin doğru gösterilmesidir; malzemenin cinsi bunları değiştirmez."),

Q("olumsuz_kok","bağlam","KG12","kolay","""Kardeşine Dünya ile Ay'ı anlatan Rüzgâr, bir portakalın çevresinde bir fındığı dolaştırıyor. Portakal ile fındık tabağın üzerinde duruyor ve yanlarında başka bir cisim bulunmuyor.

**Rüzgâr bu modelle hangi bilgiyi <u>gösteremez</u>?**""",
"Dünya'nın Güneş'in çevresinde dolandığını",[
("Ay'ın Dünya'nın çevresinde dolandığını","Fındığın portakalın çevresinde dolaştırıldığını atlar; bu hareket gösterilmiştir."),
("Dünya'nın Ay'dan daha büyük olduğunu","Portakalın fındıktan büyük olduğunu atlar; büyüklük ilişkisi gösterilmiştir."),
("Ay'ın ve Dünya'nın küreye benzediğini","İki cismin de yuvarlak olduğunu atlar; biçimleri gösterilmiştir.")],
"Modelde portakal Dünya'yı, fındık Ay'ı temsil eder; Güneş'i temsil eden bir cisim yoktur. Bu yüzden Dünya'nın Güneş çevresindeki dolanması gösterilemez. Ay'ın dolanması, büyüklük ilişkisi ve yuvarlak biçim ise bu iki meyveyle anlatılabilir."),

Q("deney_tasarimi","bağlam","KG11","orta","""Tuana, dolu bir kaba batırılan cismin hacmi kadar su taşırdığını biliyor. Hamurdan yaptığı Dünya ve Ay modellerinin hacmini bu yolla karşılaştıracak. Ay modelini dolu bir kaba tümüyle batırıp taşan suyu ölçüyor.

**Tuana'nın doğru bir karşılaştırma yapması için Dünya modelini nasıl ölçmesi gerekir?**""",
"Aynı kabı yeniden ağzına kadar doldurup modeli tümüyle batırmalıdır.",[
("Aynı kabı yarısına kadar doldurup modeli tümüyle batırmalıdır.","Kabın dolu olmasının önemini atlar; yarım kapta su yükselir ama taşmayabilir."),
("Aynı kabı yeniden ağzına kadar doldurup modelin yarısını batırmalıdır.","Yalnız batan bölüm su taşırır; Dünya modelinin hacmi olduğundan küçük çıkar."),
("Kabı doldurmadan, Ay modelini çıkardıktan sonra modeli batırmalıdır.","Su ilk ölçümde eksilmiştir; ikinci model önce eksilen boşluğu doldurur.")],
"İki ölçümde yalnız modeller farklı olmalı, geri kalan her şey aynı kalmalıdır. Ay modeli dolu kaba tümüyle batırıldığı için Dünya modeli de yeniden doldurulmuş aynı kaba tümüyle batırılmalıdır. Kap eksik doldurulursa ya da model yarım batırılırsa taşan su hacmi göstermez."),

Q("surec_siralama","bağlam","KG17","orta","""Bir belgesel ekibi, küçükten büyüğe giden bir çekim planı yapıyor. Önce en küçük gök cismini, sonra onun çevresinde dolandığı cismi, en son da bu cismin çevresinde dolandığı gök cismini gösterecek.

**Ekibin çekim sırası hangisi olmalıdır?**""",
"Ay - Dünya - Güneş",[
("Ay - Güneş - Dünya","Ay'ın doğrudan Güneş'in çevresinde dolandığını sanır; Ay, Dünya'nın çevresinde dolanır."),
("Dünya - Ay - Güneş","Dünya'yı en küçük cisim sanır; Ay, Dünya'dan küçüktür."),
("Güneş - Dünya - Ay","Planı büyükten küçüğe uygular; çekim en küçük cisimden başlar.")],
"En küçük cisim Ay'dır. Ay, Dünya'nın çevresinde dolanır; ikinci sırada Dünya vardır. Dünya da Güneş'in çevresinde dolanır; son sırada Güneş gösterilir. Bu sıra hem büyüklüğe hem hareket ilişkisine uyar."),

Q("gorus_degerlendirme","bağlam","KG18","kolay","""Dede, torununa eskiden insanların "Güneş, Dünya'nın çevresinde dolanır." diye düşündüğünü anlatıyor. Torunu, bugün bilinen doğru modeli bir oyunla göstermek istiyor. Dede sandalyede oturacak, torunu da hareket edecek.

**Torunun doğru modeli göstermesi için roller nasıl paylaşılmalıdır?**""",
"Dede Güneş olmalı, torunu dönerek onun çevresinde yürümelidir.",[
("Dede Dünya olmalı, torunu Güneş olup onun çevresinde yürümelidir.","Eski düşünceyi canlandırır; ortadaki cisim Dünya değil Güneş'tir."),
("Dede Güneş olmalı, torunu onun karşısında hiç kımıldamadan durmalıdır.","Dünya'nın dolanmadığını sanır; Dünya hem döner hem dolanır."),
("Dede Ay olmalı, torunu Dünya olup onun çevresinde yürümelidir.","Dünya'yı Ay'ın çevresinde dolandırır; dolanan Ay'dır.")],
"Bugünkü modele göre Dünya, Güneş'in çevresinde dolanır ve bu sırada kendi çevresinde döner. Oturan dede Güneş'i, onun çevresinde dönerek yürüyen torun Dünya'yı temsil eder. Dedenin Dünya olduğu oyun, eskiden inanılan yanlış modeli gösterir."),
]
O=[
A("belirle","kolay","""Bir sanat atölyesinde Lara, kum tepsisine üç taş koyup taşların izlediği yolları kuma çiziyor. Amacı Güneş, Dünya ve Ay'ı göstermek.""",[
("**Büyük, orta ve küçük taşın hangi gök cisimlerini temsil ettiğini belirleyiniz.**","Büyük taş Güneş'i, orta taş Dünya'yı, küçük taş Ay'ı temsil eder.",3,"Her doğru eşleştirme 1 puandır. Dünya ile Ay'ın yerini değiştiren, Güneş'i doğru yazan cevap 1 puan alır."),
("**Tepside gösterilemeyen bir Dünya hareketini yazıp bu hareketin orta taşla nasıl gösterileceğini açıklayınız.**","Dünya'nın kendi ekseni çevresindeki dönmesi gösterilmemiştir. Orta taş, büyük taşın çevresindeki yolda ilerletilirken olduğu yerde de döndürülür. (\"Topaç gibi çevrilir\" gibi anlatımlar kabul edilir.)",4,"\"Kendi çevresinde dönme\" yazıp taşla nasıl gösterileceğini anlatmayan cevap 2 puan; taşı döndürmeyi anlatıp hareketin adını yazmayan cevap 2 puan alır. Dolanmayı yazan cevap puan almaz, çünkü yol tepside çizilidir.")],
"P33","Taşların büyüklüğü ve yolları yalnız tepsinin fotoğrafında görülür."),
A("hesapla","orta","""Planetaryumda çalışan Mert, sergiye koyacağı küreler için gök cisimlerinin çaplarını araştırıyor. Dünya'yı çapı 20 cm olan bir küreyle göstermeye karar veriyor.""",[
("**Tablodaki karşılaştırmayı kullanarak Ay küresinin çapını hesaplayınız.**","Ay'ın çapı Dünya'nın çapının dörtte biridir: 20 : 4 = 5 cm.",3,"20 : 4 işlemini kurup sonucu yanlış yazan cevap 2 puan; dörtte biri ifadesini yazıp işlem yapmayan cevap 1 puan alır."),
("**Aynı ölçekte Güneş küresinin çapını hesaplayıp bu kürenin 3 m yüksekliğindeki sergi salonuna sığıp sığmayacağını belirleyiniz.**","Güneş'in çapı 20 · 109 = 2180 cm, yani 21,8 m olur. 21,8 m, 3 m'den çok büyük olduğu için küre salona sığmaz.",5,"20 · 109 = 2180 cm sonucu 3 puandır (işlemi kurup sonucu yanlış bulan 2 puan). Bulduğu değeri 3 m ile karşılaştırıp karar yazmak 2 puandır. Hesap yapmadan \"sığmaz\" diyen cevap 1 puan alır.")],
"P34","Çap karşılaştırmaları yalnız tabloda verilir."),
A("hatayı düzelt","orta","""Bir öğrenci, ayakkabı kutusuyla Güneş, Dünya ve Ay modeli yapıyor. Sarı top Güneş'i, mavi-yeşil top Dünya'yı, gri top Ay'ı temsil ediyor. Beyaz kesikli çizgiler gök cisimlerinin yollarını gösteriyor.""",[
("**Kutudaki modelin büyüklüklerle ilgili hatasını bulup düzeltiniz.**","Gri top en büyük, sarı top en küçük yapılmıştır. Doğrusu: Sarı top (Güneş) en büyük, mavi-yeşil top (Dünya) daha küçük, gri top (Ay) en küçük olmalıdır.",4,"Güneş'in en büyük olması gerektiğini yazmak 2 puan, Ay'ın Dünya'dan küçük olması gerektiğini yazmak 2 puandır. Yalnız \"büyüklükler yanlış\" diyen cevap 1 puan alır."),
("**Modelin Ay'ın hareketiyle ilgili hatasını, gri topun yolunun nereye çizilmesi gerektiğini belirterek düzeltiniz.**","Gri topun yolu sarı topun çevresine çizilmiştir. Ay, Dünya'nın çevresinde dolandığı için gri topun yolu mavi-yeşil topu çevreleyen küçük bir halka olmalıdır.",3,"\"Ay, Dünya'nın çevresinde dolanmalı\" deyip yolun yerini belirtmeyen cevap 2 puan; yalnız \"gri top Dünya'ya yakın olmalı\" yazan cevap 1 puan alır.")],
"P35","Topların büyüklüğü ve yolların merkezi yalnız kutunun görselinde görülür."),
A("tahmin et","orta","""Rasathanede görevli bir araştırmacı, Ay'ın Dünya çevresindeki ilerleyişini haftalık olarak işaretliyor ve bir grafik çiziyor. Bir tur yaklaşık 28 gün kabul edilmiştir.""",[
("**Ay'ın yarım turu ve üç çeyrek turu kaçıncı günlerde tamamladığını grafikten belirleyiniz.**","Yarım turu 14. günde, üç çeyrek turu 21. günde tamamlamıştır.",2,"Her doğru gün 1 puandır. Günlerin yerini karıştıran cevap puan almaz."),
("**Aynı ilerleyiş sürerse Ay'ın 42. günde kaç tur atmış olacağını, bulduğunuz sonucun gerekçesiyle tahmin ediniz.**","28. günde 1 tur biter. Kalan 42 − 28 = 14 günde yarım tur daha atar. Ay 1 tam 1 bölü 2 (1,5) tur atmış olur.",4,"28. günde bir turun bittiğini yazan cevap 1 puan, kalan 14 günü bulan cevap 2 puan alır. Sonucu 1,5 yazıp gerekçe göstermeyen cevap 2 puan alır."),],
"P36","Ay'ın hangi günde ne kadar yol aldığı yalnız grafikten okunur."),
A("deney kur","zor","""Eymen, spor salonunda oturup iki topa bakıyor. Küçük topun gözüne neredeyse büyük top kadar göründüğünü fark ediyor. Bu gözlemi, Ay ile Güneş'in gökyüzünde benzer büyüklükte görünmesine benzetiyor.""",[
("**Küçük topun büyük top kadar görünmesinin nedenini, düzenekteki uzaklıkları kullanarak açıklayınız.**","Küçük top Eymen'e yakın, büyük top ise uzaktır. Uzaktaki cisim olduğundan küçük göründüğü için iki top benzer büyüklükte görünür.",3,"Yalnız \"biri yakın, biri uzak\" diyen cevap 2 puan; yalnız \"büyük top küçük görünür\" diyen cevap 1 puan alır."),
("**Uzaklığın görünen büyüklüğü etkilediğini gösterecek bir deneyi, değişen ve aynı kalan birer özelliği belirterek tasarlayınız.**","Aynı top önce 2 m, sonra 5 m, sonra 10 m uzağa konur; her seferinde aynı yerden bakılıp ne kadar büyük göründüğü (örneğin kolu uzatarak tutulan cetvelle) kaydedilir. Değiştirilen: topun uzaklığı. Aynı tutulan: topun kendisi (büyüklüğü) ya da bakan kişinin yeri.",5,"Yalnız uzaklığın değiştirildiği bir düzen 2 puan, aynı tutulan özelliğin yazılması 1 puan, görünen büyüklüğün nasıl karşılaştırılacağının yazılması 2 puandır. Hem topu hem uzaklığı değiştiren düzen en çok 2 puan alır.")],
"P37","Topların büyüklüğü ve gözlemciye uzaklığı yalnız görselde verilir."),
A("iddiayı sına","orta","""Bir forum sayfasında iki kişi tartışıyor.
Kuzey: "Ay bir yılda Dünya'nın çevresinde yalnızca bir tur atar, çünkü Dünya'yla birlikte hareket eder."
Arya: "Ay bir yılda Dünya'nın çevresinde 10'dan çok tur atar."
Dünya'nın Güneş çevresindeki turu yaklaşık 365 gün, Ay'ın Dünya çevresindeki turu yaklaşık 27 gün sürer.""",[
("**Kimin haklı olduğunu, verilen iki süreyi kullanarak gerekçesiyle belirleyiniz.**","Arya haklıdır. 365 : 27 işlemi yaklaşık 13 eder; Ay bir yılda Dünya'nın çevresinde yaklaşık 13 tur atar.",4,"Arya'yı seçip \"27 gün 365 günden çok kısadır\" diyen cevap 2 puan; bölme işlemini kurup sonucu yanlış bulan cevap 3 puan alır. Yalnız adı yazan cevap 1 puandır."),
("**Kuzey'in cümlesinde doğru olan bölümü yazıp bu bölümün neden 'bir tur' sonucuna götürmediğini açıklayınız.**","Ay'ın Dünya ile birlikte hareket ettiği doğrudur. Bu birlikte hareket, Ay'ın bir yılda Güneş'in çevresini dolaştığını gösterir; Dünya'nın çevresindeki turu ise ayrı bir harekettir ve yalnızca 27 gün sürer.",4,"Doğru bölümü yazmak 2 puandır. İki hareketin (Güneş çevresi ve Dünya çevresi) ayrı olduğunu yazmak 2 puandır; yalnız \"farklı hareketlerdir\" diyen cevap bu bölümden 1 puan alır.")]),
A("karşılaştır","zor","""Bir parka Güneş, Dünya ve Ay'ı temsil eden beton küreler yerleştiriliyor. Mavi küre Dünya'yı, gri küre Ay'ı, sarı küre Güneş'i gösteriyor. Kürelerin yanında duran çocuğun boyu 1 metredir.""",[
("**Çocuğun boyunu ölçü alarak mavi ve gri kürenin çaplarını belirleyiniz.**","Mavi küre çocuğun boyunun 2 katıdır: 2 m. Gri küre çocuğun boyunun yarısıdır: yarım metre (0,5 m ya da 50 cm).",2,"Her doğru çap 1 puandır. Birim yazmayan ama sayıları doğru olan cevap 1 puan alır."),
("**Dünya'nın çapının Ay'ın çapının yaklaşık 4 katı olduğu bilgisine göre bu iki kürenin uygun olup olmadığını değerlendiriniz.**","200 cm : 50 cm = 4 olduğu için mavi ve gri küre bu bilgiye uygundur.",3,"Çapları bölüp 4 bulan ama karar yazmayan cevap 2 puan; işlem yapmadan \"uygundur\" diyen cevap 1 puan alır. Bir önceki alt soruda bulduğu yanlış değerlerle doğru işlem yapan cevap 2 puan alır."),
("**Sarı kürenin neden gerçeğe uygun olmadığını yazıp park için bir çözüm öneriniz.**","Sarı küre mavi küreyle aynı büyüklüktedir; oysa Güneş'in çapı Dünya'nın çapının yaklaşık 109 katıdır. Böyle bir küre (yaklaşık 218 m) parka sığmaz. Çözüm: Güneş'in yalnız bir parçası büyük bir yay olarak yere çizilebilir ya da bütün küreler çok küçültülebilir. (Uygulanabilir başka öneriler kabul edilir.)",4,"Güneş'in çok daha büyük olması gerektiğini yazmak 2 puan, uygulanabilir bir öneri yazmak 2 puandır. \"Büyük küre yapılsın\" önerisi parka sığmayacağı için öneri puanı almaz.")],
"P38","Kürelerin çocuğun boyuna göre büyüklüğü yalnız görselden bulunur."),
A("modeli yenile","orta","""Bir okulda gruplar birbirinin Güneş, Dünya ve Ay modelini kontrol listesiyle değerlendiriyor. Kelebekler grubunun modeli için doldurulan liste aşağıdadır.""",[
("**Kelebekler grubunun modelinde eksik olan iki özelliği listeden belirleyiniz.**","Ay'ın Dünya'dan küçük olması ve Dünya'nın kendi çevresinde dönmesi eksiktir.",2,"Her doğru özellik 1 puandır. \"Var\" sütununda işaretli bir özelliği yazmak puan getirmez."),
("**Bu iki eksiği gidermek için modelde yapılacak birer değişiklik öneriniz.**","Ay için, çapı Dünya topunun yaklaşık dörtte biri olan daha küçük bir top kullanılır. Dünya topu bir çubuğa ya da mile takılarak kendi çevresinde de dönebilecek duruma getirilir.",4,"Her eksik için uygulanabilir bir değişiklik 2 puandır. \"Ay küçültülür\", \"Dünya döndürülür\" gibi nasıl yapılacağı yazılmayan öneriler 1'er puan alır.")],
"P39","Modelin hangi özellikleri taşıdığı yalnız kontrol listesinde görülür."),
A("canlandırma tasarla","orta","""Beden eğitimi dersinde üç öğrenci Güneş, Dünya ve Ay'ın hareketlerini oyunla gösterecek. Oyunun yönergesini sınıf yazacak. Salonun ortasında yere çizilmiş büyük bir çember var.""",[
("**Üç öğrencinin nerede duracağını ve nasıl hareket edeceğini anlatan bir oyun yönergesi yazınız.**","Güneş olan öğrenci çemberin ortasında durur. Dünya olan öğrenci kendi çevresinde dönerek çember üzerinde yürür. Ay olan öğrenci, Dünya olan öğrencinin çevresinde küçük halkalar çizerek onunla birlikte ilerler.",6,"Her öğrencinin yeri ve hareketi 2 puandır. Dünya için yalnız yürümeyi ya da yalnız dönmeyi yazan cevap bu bölümden 1 puan; Ay'ı Güneş'in çevresinde yürüten cevap Ay bölümünden 0 puan alır."),
("**Bu oyunun gök cisimlerinin büyüklüğünü neden doğru gösteremediğini açıklayınız.**","Öğrencilerin boyları birbirine yakındır. Gerçekte Güneş, Dünya'dan çok daha büyük, Ay ise Dünya'dan küçüktür.",2,"Yalnız \"öğrenciler aynı boydadır\" diyen cevap 1 puan; gerçek büyüklük sırasıyla karşılaştıran cevap 2 puan alır.")]),
A("model tasarla","zor","""Zehra'nın elinde bir kutu malzeme var. Bu malzemelerden bazılarını seçerek Güneş, Dünya ve Ay'ın hem büyüklük sırasını hem de hareketlerini gösteren bir model yapacak.""",[
("**Güneş, Dünya ve Ay için kutudan birer cisim seçip seçiminizin gerekçesini büyüklükleri kullanarak yazınız.**","Güneş: sarı deniz topu, Dünya: mavi masa tenisi topu, Ay: gri boncuk. Deniz topu en büyük, boncuk en küçüktür; boncuğun çapı masa tenisi topunun yaklaşık dörtte biridir. (Güneş için basketbol topu seçilip yanında deniz topu kullanılmazsa kabul edilir.)",4,"Üç doğru seçim 2 puandır (iki doğru seçim 1 puan). Büyüklük sırasını gerekçe göstermek 2 puandır; yalnız renge dayanan gerekçe 0 puan alır."),
("**Seçtiğiniz cisimleri kutudaki tel ve çubuklarla nasıl birleştireceğinizi, hareketleri de gösterecek biçimde açıklayınız.**","Deniz topu, ortası delik tabana takılan çubuğun üstüne konur. Mavi top uzun telle bu çubuğa bağlanır; tel çevrilince mavi top Güneş'in çevresinde dolanır. Boncuk kısa telle mavi topa bağlanır; böylece Ay, Dünya'nın çevresinde dolanır.",5,"Güneş'in ortaya yerleştirilmesi 1 puan, mavi topun uzun telle ortadaki çubuğa bağlanması 2 puan, boncuğun kısa telle mavi topa bağlanması 2 puandır. Boncuğu ortadaki çubuğa bağlayan cevap son 2 puanı alamaz.")],
"P40","Kullanılabilecek cisimler ve büyüklükleri yalnız görseldedir."),
A("temsil dönüştür","zor","""Bir duvar takviminde Dünya'nın Güneş çevresindeki yolu 12 eşit parçaya bölünmüştür. Her parça yaklaşık 1 ayı gösteriyor. Yılbaşında Dünya 0 numaralı çizgidedir ve ok yönünde ilerlemektedir.""",[
("**Nisan ayının başında Dünya'nın hangi numaralı çizgide olacağını belirleyiniz.**","Ocak, şubat ve mart biter; 3 ay geçer. Dünya 3 numaralı çizgidedir.",2,"3 ay geçtiğini yazıp çizgiyi yanlış belirleyen cevap 1 puan; 4 numarayı yazan (nisanı dördüncü ay olarak sayan) cevap 1 puan alır."),
("**Dünya 0'dan 6 numaralı çizgiye gelene kadar Ay'ın Dünya çevresinde yaklaşık kaç tur atacağını hesaplayınız (Ay'ın bir turunu 27 gün, bir ayı 30 gün alınız).**","6 parça 6 aydır: 6 · 30 = 180 gün. 180 : 27 işleminde bölüm 6'dır, 18 gün artar. Ay yaklaşık 6-7 tur atar.",4,"180 günü bulan cevap 2 puan; 180 : 27 işlemini kurup sonucu yanlış yazan cevap 3 puan alır. Gerekçesiz \"6 tur\" cevabı 1 puandır.")],
"P41","Yolun bölümleri ve ilerleme yönü yalnız takvimdeki çizimdedir."),
A("ölçümü değerlendir","kolay","""Atlas, hamurdan yaptığı Dünya ve Ay modellerinin hacmini karşılaştırmak istiyor. Defterine şunları yazıyor: "Dünya modelimin hacmi 12 cm, Ay modelimin hacmi 3 cm. Demek ki Dünya modelimin hacmi Ay modelimin hacminin 4 katıdır." Atlas bu sayıları, topların genişliğini cetvelle ölçerek bulmuştur.""",[
("**Atlas'ın ölçtüğü şeyin gerçekte ne olduğunu, kullandığı birimden yararlanarak belirleyiniz.**","Atlas topların çapını (genişliğini) ölçmüştür. cm uzunluk birimidir; hacim cm³ ya da m³ gibi birimlerle yazılır.",3,"\"Çap\" ya da \"uzunluk\" yazmak 2 puan, hacmin biriminin cm³ olduğunu belirtmek 1 puandır."),
("**İki modelin hacmini suyla karşılaştırmak için izleyeceği yolu yazınız.**","Bir kap ağzına kadar suyla doldurulur. Önce bir model tümüyle batırılıp taşan su toplanır ve ölçülür. Kap yeniden doldurulup öteki modelle aynı işlem yapılır. Daha çok su taşıran modelin hacmi büyüktür.",4,"Dolu kaba batırıp taşan suyu toplamak 2 puan, kabı yeniden doldurup aynı işi öteki modelle yapmak 1 puan, taşan suları karşılaştırmak 1 puandır. (Dereceli kapta su yükselmesini ölçen yol da aynı biçimde puanlanır.)")]),
A("gözlemden çıkarım yap","kolay","""Tolunay, masadaki küreye kırmızı bir etiket yapıştırıyor. Bir süre sonra aynı yerden iki fotoğraf daha çekiyor. Küre Dünya'yı, lamba Güneş'i temsil ediyor.""",[
("**Kürenin yaptığı hareketi, etiketin ve kürenin üç fotoğraftaki yerini karşılaştırarak belirleyiniz.**","Küre masada aynı yerde kalmış, yalnız etiketin yeri değişmiştir. Küre kendi çevresinde dönmüştür (dönme hareketi).",3,"Hareketin adını yazmak 2 puan, kürenin yerinin değişmediğini ya da etiketin yer değiştirdiğini yazmak 1 puandır. \"Dolanma\" yazan cevap ad puanını alamaz."),
("**Tolunay'ın Dünya'nın bir yıl süren hareketini de göstermesi için ne yapması gerektiğini açıklayınız.**","Küreyi, kendi çevresinde döndürmeyi sürdürerek lambanın çevresinde bir tur dolaştırmalıdır.",3,"\"Lambanın çevresinde dolaştırmalı\" yazan cevap 3 puan alır. Yalnız \"kürenin yerini değiştirmeli\" yazan cevap 1 puandır.")],
"P42","Etiketin ve kürenin yeri yalnız üç fotoğraf karşılaştırılarak görülür."),
A("yeni duruma uygula","zor","""Bir ansiklopedide şunlar yazıyor: "Mars, Güneş'in çevresinde dolanan bir gezegendir. Phobos, Mars'ın çevresinde dolanan küçük bir uydudur. Mars, Güneş'in çevresinde ilerlerken Phobos da onunla birlikte yol alır." Alya, Güneş, Dünya ve Ay modelini bu bilgiyi anlatmak için kullanmak istiyor.""",[
("**Alya'nın modelinde Dünya topunun ve Ay topunun yerine hangi cisimlerin geçeceğini, benzer olan hareketi yazarak belirleyiniz.**","Dünya topunun yerine Mars geçer; ikisi de Güneş'in çevresinde dolanır. Ay topunun yerine Phobos geçer; ikisi de bir gezegenin çevresinde dolanan uydudur.",4,"Her doğru eşleştirme 1 puan, her eşleştirmedeki benzer hareket 1 puandır. Cisimleri ters eşleştiren cevap puan almaz."),
("**Ansiklopedideki bilgiyle Phobos'un Güneş'in çevresinde yol alıp almadığını gerekçesiyle açıklayınız.**","Yol alır. Phobos, Mars'ın çevresinde dolanırken Mars'la birlikte ilerler; Mars, Güneş'in çevresinde dolandığı için Phobos da Güneş'in çevresini dolaşmış olur.",3,"\"Yol alır\" deyip gerekçe yazmayan cevap 1 puan; yalnız ansiklopedi cümlesini aynen aktaran cevap 2 puan alır.")]),
A("karar ver","orta","""Bilim şenliğine iki proje aday gösteriliyor. Yıldızlı proje bir duvar afişi, üçgenli proje kolları dönebilen bir masa modeli. Seçici kurul, Güneş, Dünya ve Ay'ı hem hareketleri hem büyüklükleriyle anlatan bir proje istiyor.""",[
("**Yıldızlı ve üçgenli projenin birer üstün, birer eksik yanını belirleyiniz.**","Yıldızlı afiş büyüklük farkını gösterir ama hareketleri göstermez. Üçgenli model hareketleri gösterir ama lamba, mavi top ve gri top aynı büyüklükte olduğu için büyüklükleri doğru göstermez.",4,"Her projenin üstün yanı 1 puan, eksik yanı 1 puandır. Renk ya da güzellikle ilgili yorumlar puan almaz."),
("**İki projenin üstün yanlarını birleştiren tek bir model öneriniz.**","Kolları dönebilen masa modeli kullanılır; ortadaki lamba çok daha büyük, gri top da mavi topun yaklaşık dörtte biri çapında yapılır. Böylece hem hareketler hem büyüklük sırası gösterilir.",3,"Hareketli modeli seçip yalnız bir cismin büyüklüğünü düzelten cevap 2 puan; \"ikisi birlikte sergilensin\" diyen cevap 1 puan alır.")],
"P43","İki projenin neyi gösterip neyi göstermediği yalnız görselden anlaşılır."),
]
