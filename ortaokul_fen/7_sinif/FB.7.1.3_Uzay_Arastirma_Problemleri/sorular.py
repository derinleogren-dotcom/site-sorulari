KOD="FB.7.1.3"; AD="Uzay araştırmalarının yol açabileceği problemleri çözebilme"
from ciz import *
import textwrap
import matplotlib.patches as mp

def tablo(baslik,satir,gen=(6,2.2),w=18,fs=9,renk=None):
    """Başlıkları ve hücreleri satıra bölen tablo (taşmayı önler)."""
    def f(ax):
        ax.axis("off")
        B=[textwrap.fill(str(b),w) for b in baslik]; S=[[textwrap.fill(str(c),w+8) for c in r] for r in satir]
        rows=[B]+S; L=[max(x.count("\n")+1 for x in r)+.7 for r in rows]; h=.98/sum(L)
        t=ax.table(cellText=S,colLabels=B,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs); t.auto_set_column_width(list(range(len(B))))
        for (i,j),c in t.get_celld().items():
            c.set_height(L[i]*h)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)

# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",**kw):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3,**kw)

def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.2,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.5,5.0,8.5]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=19,fs=8); k+=1
                hed=[(X[lv+1]-1.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.05,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if et=="D" else -.2),et,ha="center",va="center",fontsize=8.5,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.65,"Çıkış",ha="center",fontsize=8,weight="bold")
    return (f,(6.4,4.6))

def kartlar(metin,sutun=2,gen=(6.4,2.6),w=30,fs=9,renk="#fff8e1",ec="#8d6e63"):
    def f(ax):
        n=len(metin); sat=(n+sutun-1)//sutun; ax.set_xlim(0,sutun); ax.set_ylim(0,sat); ax.axis("off")
        for i,t in enumerate(metin):
            r,c=divmod(i,sutun)
            _kutu(ax,c+.5,sat-r-.5,t,w=w,fs=fs,fc=renk,ec=ec,stil="round,pad=.5")
    return (f,gen)

def grid9(hucre,gen=(6.2,3.2),w=16):
    def f(ax):
        ax.set_xlim(0,3); ax.set_ylim(0,3); ax.axis("off")
        for i,t in enumerate(hucre):
            r,c=divmod(i,3)
            ax.add_patch(mp.Rectangle((c,2-r),1,1,fc="#f5f9ff",ec="#37474f",lw=1.4))
            ax.text(c+.08,2-r+.88,str(i+1),fontsize=9,weight="bold",va="top",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
            ax.text(c+.5,2-r+.42,textwrap.fill(t,w),ha="center",va="center",fontsize=8.6)
    return (f,gen)

def onerme_zinciri(kutular,gen=(6.4,1.9)):
    def f(ax):
        n=len(kutular); ax.set_xlim(0,n*3.2-.6); ax.set_ylim(0,2); ax.axis("off")
        for i,t in enumerate(kutular):
            _kutu(ax,i*3.2+1.3,1,t,w=20,fs=8.6,fc="#ede7f6",ec="#5e35b1")
            if i<n-1: ax.annotate("",(i*3.2+2.95,1),(i*3.2+2.6,1),arrowprops=dict(arrowstyle="-|>",lw=1.5))
    return (f,gen)

def yorunge_kat():
    """Alçak yörünge, yer eşlemeli yörünge, mezarlık yörüngesi (ölçeksiz)."""
    def f(ax):
        bos(ax,(-3.3,3.3),(-4.1,3.1)); dunya(ax,0,0,.75)
        for r,c,ls,et,a in ((1.1,"#43a047","--","K",40),(2.35,"#1e88e5","-","L",120),(2.75,"#8e24aa",":","M",200)):
            t=np.linspace(0,2*np.pi,300); ax.plot(r*np.cos(t),r*np.sin(t),ls,c=c,lw=1.6)
            x,y=r*np.cos(np.radians(a)),r*np.sin(np.radians(a))
            ax.text(x*1.1+(.12 if et=="K" else 0),y*1.1,et,fontsize=12,weight="bold",ha="center",va="center",bbox=dict(boxstyle="circle,pad=.2",fc="white",ec=c))
        for a in (10,70,150,250,310): ax.add_patch(mp.Rectangle((2.35*np.cos(np.radians(a))-.08,2.35*np.sin(np.radians(a))-.08),.16,.16,fc="#90caf9",ec="k",lw=.7))
        ax.add_patch(mp.Rectangle((2.75*np.cos(np.radians(300))-.08,2.75*np.sin(np.radians(300))-.08),.16,.16,fc="#9e9e9e",ec="k",lw=.7))
        ax.text(0,-1.0,"Dünya",ha="center",fontsize=9)
        ax.text(-3.2,-4.05,"K: yaklaşık 400 km\nL: yaklaşık 36 000 km (çalışan haberleşme uyduları)\nM: L'nin yaklaşık 300 km üstü",fontsize=8,va="bottom")
        ax.text(3.2,2.9,"Ölçeksiz çizim",fontsize=8,ha="right",color="#555")
    return (f,(4.4,5.0))

def kalkan_duzenek(paneller):
    """Folyo katmanlı kalkan modeli: (et, kat sayısı, aralık cm, bırakma yüksekliği cm)"""
    def f(ax):
        ax.set_xlim(-.3,len(paneller)*2.6); ax.set_ylim(-1.1,5.6); ax.axis("off")
        for i,(et,n,ara,h) in enumerate(paneller):
            x0=i*2.6
            ax.plot([x0+.1,x0+2.1],[0,0],c="#5d4037",lw=3)
            for k in range(n):
                y=.35+k*(ara*.35 if ara>0 else .07)
                ax.plot([x0+.4,x0+1.8],[y,y],c="#90a4ae",lw=2.2)
            ax.add_patch(mp.Polygon([(x0+1.1,1.0+h*.035+.0),(x0+1.0,1.0+h*.035+.35),(x0+1.2,1.0+h*.035+.35)],fc="#c62828",ec="k"))
            ax.plot([x0+1.1,x0+1.1],[1.0+h*.035+.35,1.0+h*.035+.65],c="k",lw=2)
            ust=.35+(n-1)*(ara*.35 if ara>0 else .07)
            ax.annotate("",(x0+1.1,ust+.15),(x0+1.1,1.0+h*.035-.05),arrowprops=dict(arrowstyle="->",ls="--",color="#777"))
            ax.text(x0+1.95,1.0+h*.035+.3,f"{h} cm",fontsize=8.5,va="center")
            ax.text(x0+1.1,-.35,f"{n} kat, " + ("bitişik" if ara==0 else f"{ara} cm arayla"),ha="center",va="top",fontsize=8.5)
            ax.text(x0+1.1,-.85,et,ha="center",va="top",fontsize=11,weight="bold")
    return (f,(6.2,3.2))

def nemo_harita():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.set_facecolor("#bbdefb")
        ax.add_patch(mp.Polygon([(8.6,6),(10,6),(10,0),(8.9,0),(8.4,1.6),(8.8,3.5)],fc="#c5e1a5",ec="#558b2f"))
        ax.add_patch(mp.Polygon([(0,0),(2.4,0),(2.0,.9),(0,1.3)],fc="#c5e1a5",ec="#558b2f"))
        ax.add_patch(mp.Polygon([(0,6),(2.2,6),(1.6,5.2),(0,5.0)],fc="#c5e1a5",ec="#558b2f"))
        ax.add_patch(mp.Circle((5.0,4.9),.1,fc="#8d6e63",ec="k")); ax.text(5.15,5.05,"Ada",fontsize=8)
        P={"K":(5.2,4.4),"L":(4.9,2.6),"M":(7.9,2.4),"N":(2.1,1.6)}
        for k,(x,y) in P.items():
            ax.plot(x,y,"X",ms=10,c="#c62828"); ax.text(x+.2,y+.15,k,fontsize=12,weight="bold")
        ax.plot([.4,2.4],[2.9,2.9],c="k",lw=2); ax.text(1.4,3.05,"1000 km",ha="center",fontsize=8)
        ax.text(5.0,.4,"Pasifik Okyanusu (güney bölümü)",ha="center",fontsize=9,style="italic")
        ax.text(9.3,3.0,"Kara",fontsize=9,ha="center",rotation=90); ax.text(.9,.45,"Kara",fontsize=9,ha="center"); ax.text(.8,5.5,"Kara",fontsize=9,ha="center")
    return (f,(5.2,3.2))

# ---------------------------------------------------------------- kodla çizilen veri görselleri
CIZ={
 "P01":cizgi([1980,1990,2000,2010,2020],[[5000,7500,9000,16000,25000]],["İzlenen cisim sayısı"],"Yıl","İzlenen cisim sayısı\n(10 cm'den büyük)",stil=("-o",)),
 "P02":tablo(["Parça boyutu","Yaklaşık sayı","Yerden izlenip kaçınılabilir mi?","Araç kalkanı durdurabilir mi?"],
             [["10 cm'den büyük","36 500","Evet","Hayır"],["1-10 cm","1 milyon","Hayır","Hayır"],["1 mm-1 cm","130 milyon","Hayır","Çoğunlukla evet"]],gen=(6.6,1.8)),
 "P03":tablo(["Görevi biten aracın yüksekliği","Kendiliğinden atmosfere girip yanması için geçen süre (yaklaşık)"],
             [["300 km","Birkaç ay"],["500 km","10-25 yıl"],["800 km","Yüzlerce yıl"],["1200 km","Binlerce yıl"]],gen=(6.0,2.2)),
 "P04":kartlar(["K. Parçalar başka uydulara çarpar.","L. İki uydu yörüngede çarpışır.",
                "M. Yörüngedeki parça sayısı hızla artar.","N. Binlerce küçük parça oluşur."],gen=(6.0,2.0)),
 "P05":tablo(["Düzenek","Folyo katmanı","Delinen katman","Arkadaki karton"],
             [["1","4 kat, bitişik","4 katın tamamı","Delindi"],["2","4 kat, 1 cm arayla","Yalnız ilk 2 kat","Sağlam"],
              ["3","2 kat, 1 cm arayla","2 katın tamamı","Çizildi, delinmedi"]],gen=(6.2,1.8)),
 "P06":kalkan_duzenek([("K",2,1,60),("L",4,1,60),("M",4,0,60),("N",2,0,90)]),
 "P07":tablo(["Yöntem","Yeni parça oluşturma riski","Hızla dönen cisimde kullanılabilir mi?","Yakalayabildiği cisimler"],
             [["Ağ","Düşük","Evet","Her tür cisim"],["Zıpkın","Yüksek","Evet","Her tür cisim"],
              ["Robot kol","Düşük","Hayır","Her tür cisim"],["Mıknatıs","Düşük","Evet","Yalnız mıknatısın çektiği"]],gen=(6.6,2.2)),
 "P10":yorunge_kat(),
 "P11":grid9(["Görevi biten uyduların yörüngede kalması","Roket parçalarının yerleşim yerlerine düşmesi","Ay'ın evreleri",
              "Uydu izlerinin gözlem fotoğraflarını bozması","Parçaların çalışan uydulara çarpması","Güneş tutulması",
              "Yörüngelerin kalabalıklaşması","Fırlatmada kullanılan yakıtın atıkları","Astronotların uzay yürüyüşünde düşürdüğü eşyalar"]),
 "P12":agac(["Uzay çöpleri yalnız görevi biten uydulardan oluşur.","Küçük bir boya parçası yörüngede hasar verebilir.",
             "Alçak yörüngedeki çöpler zamanla atmosfere girer.","Çöp sayısı arttıkça çarpışma olasılığı artar.",
             "Bütün uzay çöpleri yerden izlenebilir.","Uyduyu füzeyle parçalamak çöpü azaltır.","Yüksek yörüngeler kendiliğinden temizlenir."]),
 "P13":cubuk(["400 km","600 km","800 km","1000 km","1200 km"],[15,40,100,55,30],"Çöp yoğunluğu (göreli)",renk="#ef9a9a"),
 "P16":tablo(["Toplama yöntemi","Toplanan metal ataş","Toplanan plastik parça","Masada kalan parça"],
             [["Mıknatıslı kol","18","0","44"],["Ağ","15","14","33"],["Yapışkan bant","9","8","45"]],gen=(6.2,1.8)),
 "P17":cizgi([2025,2035,2045,2055,2065,2075],[[34000,38000,43000,49000,56000,64000],[34000,35000,35500,36000,36200,36500]],
             ["Hiçbir önlem alınmazsa","Her yıl 5 büyük ölü uydu toplanırsa"],"Yıl","Tahmini cisim sayısı"),
 "P19":tablo(["Problem","Neden","Öğrencinin çözüm önerisi"],
             [["Çalışan uydulara çarpma","Yörüngede çöp birikmesi","Büyük çöpleri ağla toplamak"],
              ["Gözlem fotoğraflarında uydu izleri","Uydulardan yansıyan Güneş ışığı","Uyduların yüzeyini koyu, az yansıtan boyayla kaplamak"],
              ["Roket parçalarının yerleşime düşmesi","Kontrolsüz dönüş","Uydulara daha güçlü kamera takmak"],
              ["Yörüngelerin kalabalıklaşması","Görevi biten uydular","Görev sonunda uyduyu yörüngeden çıkarmak"]],gen=(6.6,2.4)),
 "P20":iz_foto(n_iz=6,tohum=4),
 "P21":tablo(["Yıl","Yörüngedeki uydu sayısı (yaklaşık)","Uydu izi bulunan fotoğrafların oranı"],
             [["2018","2000","%3"],["2020","3400","%9"],["2022","6800","%18"],["2024","10 000","%27"]],gen=(5.8,2.2)),
 "P22":nemo_harita(),
 "P24":onerme_zinciri(["Görevi biten uydu yörüngeden çıkarılmazsa uzay çöpüne dönüşür.","Uzay çöpü sayısı artarsa çarpışma olasılığı artar.",
                       "Çarpışma olursa yeni parçalar oluşur."]),
 "P25":kartlar(["K. Önerilen çözümleri maliyet ve yeni çöp riski bakımından değerlendirmek","L. Problemi tanımlayıp nedenlerini ve sonuçlarını yapılandırmak",
                "M. Kaynaklardan veri toplayıp çöp sayısının nasıl değişeceğini tahmin etmek","N. Verilere dayanarak çözüm önerileri geliştirmek"],gen=(6.4,2.3),w=34),
 "P28":(cubuk(["Parçalanma\nparçaları","Ölü\nuydular","Roket\ngövdeleri","Görevden\nkalan\nparçalar","Çalışan\nuydular"],[56,17,9,10,8],"Cisimlerin payı (%)",renk="#a1887f",ylim=(0,65))[0],(6,3.3)),
 "P29":tablo(["Uydu","Yükseklik","Özel donanım","Görev bittikten sonra yörüngede kalma süresi"],
             [["A","350 km","Yok","1 yıl"],["B","450 km","Yok","5 yıl"],["C","550 km","Yok","20 yıl"],["D","600 km","Sürüklenme yelkeni","2 yıl"]],gen=(6.4,2.2)),
 "P30":tablo(["Yaklaşan cisim","En yakın geçiş uzaklığı","Çarpışma olasılığı"],
             [["X","5 km","1 / 1 000 000"],["Y","300 m","1 / 5 000"],["Z","2 km","1 / 100 000"]],gen=(5.2,1.8)),
 "P32":cizgi([2015,2016,2017,2018,2019,2020,2021],[[1,2,1,2,3,3,4]],["Kaçınma manevrası"],"Yıl","Yıllık kaçınma manevrası sayısı",stil=("-o",)),
 "P36":cizgi([1980,1990,2000,2010,2020],[[1,2,2,3,5],[4,6,7,13,20]],["Çalışan uydular (bin)","Çöpler (bin)"],"Yıl","Sayı (bin)"),
 "P38":tablo(["Öneri","Maliyet","Yeni çöp oluşturma riski","Çöpü azaltma düzeyi"],
             [["Ölü uyduyu füzeyle parçalamak","Orta","Çok yüksek","Azaltmaz, artırır"],["Ölü uyduyu ağla yakalayıp atmosfere çekmek","Yüksek","Düşük","Yüksek"],
              ["Yeni uydulara görev sonu yakıtı koymak","Düşük","Yok","Gelecekte yüksek"]],gen=(6.6,1.9)),
 "P42":cubuk(["2020","2021","2022","2023","2024"],[2,5,9,14,20],"Yıllık uydu fırlatma sayısı (bir şirket)",renk="#4db6ac"),
 }
CIZ={k:v for k,v in CIZ.items() if v is not None}

def venn(sol,orta,sag,b1,b2,gen=(5.8,3.7)):
    def f(ax):
        ax.set_xlim(-3.7,3.7); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.95,0),1.95,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((.95,0),1.95,fc="#ffe0b2",ec="#e65100",alpha=.55,lw=1.5))
        ax.text(-1.7,2.15,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.15,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L in ((-1.95,sol),(0,orta),(1.95,sag)):
            for i,t in enumerate(L): ax.text(xs,.95-.7*i,t,ha="center",va="center",fontsize=8.3)
    return (f,gen)


# ---------------------------------------------------------------- Gemini istemleri
_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed outside the object with a thin dark-grey leader line whose end touches the indicated object; use each symbol only once."
GEM={
 "P45":("Single scene, flat textbook style, classroom table: a school globe on a stand; around the globe a thin wire ring is held horizontally on two thin rods. Dozens of paper clips hang from the ring very close to each other, so that the ring is almost completely full; a teacher's hand (only hand and sleeve visible) is trying to hang one more paper clip but there is no free space. A few paper clips have fallen and tangled together on the table. No text, letters or numbers.",[]),
 "P46":("Single scene, flat textbook style: high in Earth's atmosphere at dusk, an old satellite is breaking apart during re-entry. Most of its pieces are glowing orange and burning into small bright streaks that fade out. One large, round, grey metal fuel tank among the pieces is only slightly glowing, stays whole and continues falling toward the ground with a short trail. Below, far away, the curved surface of Earth with clouds and ocean. No text, letters or numbers.",[]),
 "P47":("Single scene, flat textbook style: a dark room. Two equal-size small balls hang side by side on thin threads from a horizontal stick: the LEFT ball is wrapped in shiny aluminium foil, the RIGHT ball is covered with matte black paper. A torch on a stand on the left shines on both balls from the same distance. In front of the balls, a phone camera stands on a small tripod pointing at them. A ruler lies on the table under the balls. No people. No text, letters or numbers.",[]),
 "P08":("Single scene, flat textbook style: a black space band with the curved blue edge of Earth at the bottom. In orbit, four objects are spread out with space between them: (a) a working communication satellite with shiny blue solar panels fully open and a dish antenna, with small green signal arcs going toward Earth; (b) an old, broken satellite with one solar panel snapped off and drifting next to it, greyish faded colours, slowly tumbling (curved motion lines); (c) a long empty cylindrical upper rocket stage with an open nozzle, tumbling; (d) a tiny fleck of white paint drawn small but clearly visible with a magnifying circle around it. "+_ISARET+" Place a star pointing at the working satellite, a triangle pointing at the broken satellite, a circle pointing at the rocket stage, and a square pointing at the paint fleck. No text, letters or numbers.",[]),
 "P14":("Single close-up image, flat textbook style: a thick round window of a space station seen from inside, with the dark sky and the blue Earth visible through it. On the glass there is one small round crater-like chip (about the size of a coin relative to the window), with fine radial cracks around it, clearly visible. A small inset circle in the corner shows a magnified tiny flat white paint fleck next to a speed-line trail, indicating it hit the glass. No astronaut. No text, letters or numbers.",[]),
 "P15":("Single scene, flat textbook style, classroom table top view from slightly above: a branching layout of standing dominoes. One domino at the left is being pushed by a student's finger; it hits two dominoes, each of which hits two more, and so on, forming a widening tree pattern toward the right; the left part has already fallen, the right part is still standing. Next to the dominoes, a sheet showing a simple drawing of Earth with tiny satellites around it. No text, letters or numbers.",[]),
 "P23":("Single scene, flat textbook style: a calm green farm field with a small farmhouse and a tractor in the far background. In the foreground lies a large, scorched, dented metal cylindrical tank (a fallen rocket part), partly buried in the soil with a shallow crater around it and a few broken pieces scattered nearby. Two farmers in work clothes stand at a safe distance looking at it, one holding a phone. No text, letters or numbers, no flags or logos.",[]),
 "P26":("Two equal panels side by side, flat textbook style. Panel 1: a launched rocket high in the sky; its used first stage has separated and is falling down, broken, into the sea far below with a splash and floating debris pieces. Panel 2: a launched rocket high in the sky; its used first stage is coming back down upright with small landing legs open and a short engine flame, about to land gently on a flat floating landing platform on the sea. No text, letters or numbers, no logos; leave an empty band under the panels.",["1. roket","2. roket"]),
 "P27":("Single scene, flat textbook style: a black space band with Earth's curved horizon below and a thin bright atmosphere line. An old satellite that has finished its mission has opened a very large, thin, square silvery sail behind it, four times larger than the satellite body, attached by thin booms. The satellite is heading slightly downward toward the atmosphere along a dashed curved path. No text, letters or numbers.",[]),
 "P33":("Four equal panels in one row, flat textbook style, each showing one space-debris removal method in black space above a bit of Earth's edge. Panel 1: a small spacecraft has shot out a large net that is wrapping around a tumbling dead satellite. Panel 2: a small spacecraft has fired a harpoon on a tether into the body of a dead satellite. Panel 3: a small spacecraft grips a slowly drifting rocket stage with a jointed robotic arm. Panel 4: a small spacecraft with a round magnet plate holds onto a plate on a dead satellite. Same style and scale. No text, letters or numbers; leave an empty band under the panels.",["1","2","3","4"]),
 # OYSS
 "P35":("Single scene, flat textbook style: black space with Earth's curved edge below. An explosion has just happened in orbit: at the centre an expanding cloud of hundreds of small metal fragments flies outward in all directions from where a satellite was. At the lower left, a small missile trail rises from Earth toward the explosion point. At the upper right, two other intact working satellites are shown in the path of some of the flying fragments. No text, letters or numbers, no flags.",[]),
 "P37":("Single scene, flat textbook style, school science lab: on a table there is a model for testing debris shields. A transparent plastic tube stands vertically on a stand; at the bottom of the tube, several thin aluminium foil sheets are held in a frame with equal small gaps between them, and under them lies a piece of cardboard. At the top of the tube, a pair of hands (only hands and sleeves visible) holds a pointed metal dart ready to drop it. A ruler stands next to the tube. No text, letters or numbers.",[]),
 "P39":("Two equal panels side by side, flat textbook style. Panel 1: a night sky photograph through a telescope eyepiece circle: many stars as dots, and five long straight bright lines crossing the field (satellite trails). Panel 2: the same night sky, same stars, but with no lines at all. Under panel 1 draw a small row of many tiny identical satellites in a line in the sky; under panel 2 draw only a few satellites far apart. No text, letters or numbers; leave an empty band under the panels.",["2024","2015"]),
 "P41":("Single scene, flat textbook style: a large research ship on a calm, empty ocean far from any land, with only water to the horizon in every direction. In the sky above, a few glowing burning pieces of a spacecraft with bright tails are falling toward the ocean far away from the ship. A small inset circle in the upper left shows a simple globe with a dot in the southern Pacific Ocean far from all coasts. No text, letters or numbers.",[]),
 "P43":("Single scene, flat textbook style: inside a mission control room, three flight engineers (two women, one man, plain clothes) look at a large screen showing a simple drawing of Earth, the orbit of a space station as a solid line, and a red dashed line of an approaching debris piece crossing the orbit, with a red warning circle at the crossing point. No readable text, letters or numbers on any screen.",[]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

# ---- v3 denetim (22.12.2026): yeni görseller
CIZ["P70"]=venn(["Çalışan\nuydulara\nçarpma","Gözlemevi\nfotoğraflarında\nuydu izleri"],["Görevi biten\nroket gövdeleri"],["Yerleşime\ndüşen\nparçalar","Fırlatma\natıkları"],"Sorun uzayda yaşanır","Sorun yeryüzünde yaşanır")
CIZ["P71"]=cizgi([0,5,10,15,20],[[25,10,5,4,3]],["Görev sonrası yörüngede kalma süresi"],"Uyduya eklenen yelkenin alanı (m²)","Süre (yıl)",stil=("-o",))
CIZ["P72"]=tablo(["Konuşan","Söylediği"],
    [["Köy öğretmeni","Köyümüze kablo gelmiyor. Öğrencilerim derslere uydu internetiyle bağlanıyor."],["Gök bilimci","Bu ay çektiğimiz 100 fotoğrafın 30'unda uydu izi vardı, yeniden çektik."],
     ["Uzay istasyonu görevlisi","Eski uydu parçalarından kaçınmak için bu yıl üç kez yakıt harcadık."]],w=34,gen=(6.4,2.6))

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P01",
  k="Uzay çöpü konulu proje ödevi hazırlayan Zeynep, bir uzay kurumunun yayımladığı verileri çizgi grafiğine aktardı.\n\n**Zeynep'in grafiğine göre izlenen cisim sayısındaki en büyük artış hangi on yılda olmuştur?**",
  s=["2010-2020","1980-1990","1990-2000","2000-2010"],
  cel=[None,"1980-1990 arasında artış 2500'dür; en küçük artışlardan biridir.",
       "1990-2000 arasında artış yalnız 1500'dür.",
       "2000-2010 arasında artış 7000'dir; 2010-2020 arasındaki 9000'lik artıştan azdır."],
  coz="Grafikte cisim sayısı 2000'de 9000, 2010'da 16 000, 2020'de 25 000'dir. 2000-2010 arasında artış 7000, 2010-2020 arasında 9000 olduğundan en büyük artış 2010-2020 döneminde olmuştur. 2000-2010 en güçlü çeldiricidir; grafikte bu aralıktaki çizgi de diktir, ancak değerler hesaplanınca son on yılın daha büyük olduğu görülür.")

t(tip="karar",kalip="görselli",z="orta",g="P02",
  k="Uzay istasyonlarını koruma yöntemlerini araştıran Kerem, uzay çöplerini boyutlarına göre gruplandıran bir tablo buldu.\n\n**Tablodaki bilgilere göre istasyon için en zor önlem alınabilen parça grubu hangisidir?**",
  s=["1-10 cm boyutundaki parçalar","10 cm'den büyük parçalar","1 mm-1 cm boyutundaki parçalar","Üç grup için de önlem alınması aynı zorluktadır."],
  cel=[None,"Bu parçalar yerden izlenebildiği için istasyon önceden kaçınma manevrası yapabilir.",
       "Bu parçalar izlenemese de araç kalkanı çoğunu durdurabilir.",
       "Tabloda gruplar izlenebilirlik ve kalkanla durdurulabilme bakımından farklıdır."],
  coz="Tabloya göre 10 cm'den büyük parçalar izlenip kaçınılabilir; 1 mm-1 cm parçaların çoğunu kalkan durdurabilir. 1-10 cm'lik parçalar ise hem izlenemez hem kalkanla durdurulamaz; üstelik sayıları yaklaşık 1 milyondur. 'Büyük parçalar' çeldiricisi, en tehlikeli parçanın en büyük parça olduğunu düşünen öğrenciyi yakalar.")

T.append({'tip': 'veriye dayalı tahmin',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P03',
 'k': 'Bir uydu şirketi, görevini tamamlayan iki uydusunu yörüngede bırakmayı planlıyor: biri 400 km, diğeri 900 km yükseklikte dolanıyor. Şirketin danışmanı, araçların '
      'kendiliğinden atmosfere girme sürelerini gösteren bir tablo sundu.\n'
      '\n'
      '**Tablodaki bilgilere göre bu iki uydu için hangi tahmin yapılabilir?**',
 's': ["900 km'deki uydu yüzlerce yıl yörüngede kalır.",
       'İki uydu da birkaç ay içinde atmosfere girip yanar.',
       "400 km'deki uydu binlerce yıl yörüngede kalır.",
       "900 km'deki uydu 400 km'dekinden önce atmosfere girer."],
 'cel': [None,
         "Birkaç ay yalnız 300 km civarı için geçerlidir; 900 km'deki uydu yüzlerce yıl kalır.",
         "Binlerce yıl 1200 km civarı için verilmiştir; 400 km'deki uydu 300 km ile 500 km arasındadır, birkaç ay ile birkaç on yıl arasında düşer.",
         'Yükseklik arttıkça sürenin kısaldığını düşünür; tabloda yükseklik arttıkça yörüngede kalma süresi uzamaktadır.'],
 'coz': "Tabloda 800 km'de kalma süresi yüzlerce yıl, 1200 km'de binlerce yıldır; 900 km bu ikisinin arasında olduğundan uydu en az yüzlerce yıl yörüngede kalır. 400 "
        "km'deki uydu ise 300-500 km aralığındadır ve birkaç ay ile birkaç on yıl içinde atmosfere girer. 'Yükseklik arttıkça daha çabuk düşer' çeldiricisi, tablodaki "
        'eğilimi ters okuyan öğrenciyi yakalar.',
 'kurgu': 'KG3'})

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P04",
  k="Bilim insanlarının \"zincirleme çarpışma\" olarak adlandırdığı olayı anlatmak isteyen Defne, olayın aşamalarını kartlara yazdı; ancak kartların sırası karıştı.\n\n**Defne'nin kartları olayın gerçekleşme sırasına göre dizilirse hangisi elde edilir?**",
  s=["L - N - K - M","N - L - K - M","L - K - N - M","K - L - N - M"],
  cel=[None,"Küçük parçalar (N) bir çarpışmanın (L) sonucudur; çarpışmadan önce oluşamaz.",
       "Parçaların başka uydulara çarpması (K), önce parçaların oluşmasını (N) gerektirir.",
       "Olay ilk çarpışmayla (L) başlar; parçalar oluşmadan başka uydulara çarpamaz."],
  coz="Zincirleme çarpışma iki uydunun çarpışmasıyla başlar (L); çarpışmada binlerce küçük parça oluşur (N). Bu parçalar başka uydulara çarpar (K) ve her yeni çarpışma daha çok parça üreterek yörüngedeki parça sayısını hızla artırır (M). 'L - K - N - M' en güçlü çeldiricisidir; parçalar oluşmadan diğer uydulara çarpamaz.")

t(tip="deney yorumlama",kalip="görselli",z="zor",g="P05",
  k="Uzay araçlarını küçük çöplerden koruyan kalkanları modellemek isteyen Emre, alüminyum folyo katmanlarının üstüne aynı yükseklikten sivri uçlu ağır bir dart bıraktı. Folyoların altına bir karton koydu.\n\n**Emre'nin tablosundaki sonuçlara göre hangi yargıya ulaşılır?**",
  s=["Aynı kat sayısında katmanlar arasında boşluk bırakmak, arkadaki yüzeyi daha iyi korur.",
     "Katmanların bitişik ya da aralıklı olması sonucu değiştirmez.",
     "Kat sayısı azaldıkça arkadaki karton daha iyi korunur.",
     "Dartın bırakıldığı yükseklik arttıkça folyolar daha az delinir."],
  cel=[None,"1. düzenekte (bitişik) karton delinmiş, 2. düzenekte (aralıklı) sağlam kalmıştır; kat sayısı aynıdır.",
       "2 katlı aralıklı düzenekte karton çizilmiş, 4 katlı aralıklı düzenekte sağlam kalmıştır; kat azalınca koruma azalmıştır.",
       "Deneyde yükseklik değiştirilmemiştir; bu konuda yargıya varılamaz."],
  coz="1. ve 2. düzenekte kat sayısı aynıdır (4), yalnız katmanların bitişik ya da aralıklı olması değişmiştir; bitişikte karton delinmiş, aralıklıda sağlam kalmıştır. Bu sonuç, gerçek araçlarda kullanılan aralıklı katmanlı kalkanların mantığını modeller. 'Bitişik ya da aralıklı olması sonucu değiştirmez' çeldiricisi, 1. ve 2. düzenekleri karşılaştırmayan öğrenciyi yakalar.")

t(tip="deney tasarımı",kalip="görselli",z="orta",g="P06",
  k="Kalkan modelini geliştiren Selin, katmanlar arasındaki boşluğun etkisini araştırmak istiyor. Dört düzenek hazırladı.\n\n**Selin bu araştırma için hangi iki düzeneği karşılaştırmalıdır?**",
  s=["L ve M","K ve N","K ve L","M ve N"],
  cel=[None,"K ile N'de boşlukla birlikte dartın bırakıldığı yükseklik de farklıdır (60 cm ve 90 cm).",
       "K ile L'de katmanlar aynı arayla dizilmiştir; bu ikisi yalnız kat sayısının etkisini sınar.",
       "M ile N'de hem kat sayısı hem bırakma yüksekliği farklıdır; ikisi de bitişiktir."],
  coz="Boşluğun etkisini sınamak için yalnız katmanların aralıklı ya da bitişik olması değişmeli; kat sayısı ve dartın bırakıldığı yükseklik aynı kalmalıdır. L ve M'nin ikisi de 4 katlıdır ve dart 60 cm'den bırakılmaktadır; L aralıklı, M bitişiktir. K ve N en güçlü çeldiricidir; kat sayısı aynı olsa da yükseklikler farklıdır.")

t(tip="karar",kalip="görselli",z="zor",g="P07",
  k="Uzay ajansı, hızla takla atarak dönen ve kırılgan Güneş panelleri plastik ve camdan oluşan büyük bir ölü uyduyu yörüngeden temizlemek istiyor. Ajans, yeni parça oluşmamasını en önemli koşul olarak belirledi.\n\n**Tablodaki yöntemlerden hangisi bu görev için en uygundur?**",
  s=["Ağ","Zıpkın","Robot kol","Mıknatıs"],
  cel=[None,"Zıpkın dönen cisimde kullanılabilir, ancak yeni parça oluşturma riski yüksektir; ajansın temel koşulunu karşılamaz.",
       "Robot kolun yeni parça riski düşüktür, ancak hızla dönen cisimlerde kullanılamaz.",
       "Mıknatıs yalnız mıknatısın çektiği cisimleri yakalar; plastik ve cam paneller tutulamaz."],
  coz="Görevin üç koşulu vardır: yeni parça oluşmamalı, dönen cisim yakalanabilmeli ve plastik-cam gibi her tür malzeme tutulabilmeli. Tabloda bu üç koşulu birlikte sağlayan tek yöntem ağdır. Robot kol en güçlü çeldiricidir; düşük riskli olduğu için seçilebilir, ama hızla dönen cisimlerde kullanılamaz.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P08",
  k="Bir bilim dergisinde Dünya yörüngesindeki dört cisim çizilmiş ve işaretlerle gösterilmiştir.\n\n**Dergideki çizimde uzay çöpü sayılmayan cisim hangi işaretle gösterilmiştir?**",
  s=["Yıldız","Üçgen","Daire","Kare"],
  cel=[None,"Üçgen, paneli kopmuş ve takla atan eski uyduyu gösterir; görevini yitirmiş uydu uzay çöpüdür.",
       "Daire, yörüngede kalmış boş roket gövdesini gösterir; bu da uzay çöpüdür.",
       "Kare, küçük bir boya parçasını gösterir; boyutu küçük olsa da insan yapımı ve işlevsiz olduğu için uzay çöpüdür."],
  coz="Uzay çöpü, yörüngede kalan, işlevini yitirmiş insan yapımı cisimlerdir. Yıldızla gösterilen uydunun panelleri açıktır ve Dünya'ya sinyal göndermektedir; çalışan bir uydudur. Kare en güçlü çeldiricidir; boya parçası çok küçük olduğu için çöp sayılmayacağı düşünülebilir, ancak boyutu ne olursa olsun işlevsiz insan yapımı cisimdir.")

T.append({'tip': 'neden-sonuç',
 'kalip': 'görselli',
 'z': 'zor',
 'g': 'P10',
 'k': 'Görevi biten bazı haberleşme uyduları, atmosfere indirilmek yerine çizimde M ile gösterilen "mezarlık yörüngesi"ne taşınır. Fen öğretmeni öğrencilerden bu '
      'uygulamanın nedenini açıklamalarını istedi.\n'
      '\n'
      "**Yörünge çizimine göre L'deki uyduların görev sonunda M'ye taşınmasının nedeni hangisidir?**",
 's': ["Az yakıtla L'deki çalışan uyduların yolundan çekilmek",
       "M'de birkaç ay içinde atmosfere girip yanmak",
       "K'ye göre Dünya'ya daha yakın bir yörüngeye inmek",
       "M'de Güneş'ten daha çok enerji alıp yeniden çalışmak"],
 'cel': [None,
         "M yaklaşık 36 000 km'nin üstündedir; bu yükseklikte araçlar atmosfere kendiliğinden girmez.",
         "Çizimde M, K'den çok daha uzaktadır.",
         'Taşımayı uyduyu yenileme sanır; mezarlık yörüngesine gönderilen uydular görevini tamamlamıştır, orada çalışmazlar.'],
 'coz': "Çizimde L, çalışan haberleşme uydularının bulunduğu yaklaşık 36 000 km'lik yörüngedir; M ise bunun yaklaşık 300 km üstündedir. Bu kadar yüksekteki bir uyduyu "
        "Dünya'ya indirmek çok fazla yakıt gerektirir; biraz yükseltmek ise az yakıtla yapılır ve L'deki çalışan uydulara çarpma riskini ortadan kaldırır. 'M'deki "
        "uydular birkaç ayda yanar' çeldiricisi, yüksek yörüngelerin de alçak yörüngeler gibi kendiliğinden temizlendiğini sanan öğrenciyi yakalar."})

t(tip="olumsuz kök",kalip="görselli",z="kolay",g="P11",
  k="Bir yapılandırılmış grid etkinliğinde öğrencilerden, uzay araştırmalarının yol açtığı problemleri belirlemeleri istendi.\n\n**Griddeki numaralardan hangileri uzay araştırmalarının yol açtığı bir problem <u>değildir</u>?**",
  s=["3 ve 6","1 ve 5","2 ve 8","4 ve 7"],
  cel=[None,"Görevi biten uydular ve çarpışmalar uzay araştırmalarından kaynaklanan problemlerdir.",
       "Düşen roket parçaları ve fırlatma atıkları uzay araştırmalarının yeryüzündeki sonuçlarıdır.",
       "Uydu izleri ve yörünge kalabalığı, artan uydu sayısının yol açtığı problemlerdir."],
  coz="Ay'ın evreleri (3) ve Güneş tutulması (6), Güneş-Dünya-Ay sisteminde kendiliğinden gerçekleşen doğa olaylarıdır; insanların uzay çalışmalarıyla ilgisi yoktur. Diğer kutucuklardaki durumların hepsi uydu, roket ya da uzay yürüyüşü gibi çalışmaların sonucudur. '4 ve 7' çeldiricisi, uydu izlerini ve yörünge kalabalığını doğal olay sanan öğrenciyi yakalar.")

T.append(dict(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P12",kurgu="KG4",
 k="Uydu yer istasyonunu gezen Selin ile Tarık, girişteki dallanmış ağaçta aynı kutudan başlıyor; Selin 5. çıkışta, Tarık 7. çıkışta kendini buluyor. Rehber, \"Önce yollarınızın ayrıldığı kutuyu bulun.\" diyor.\n\n**Selin ile Tarık'ın yolları hangi ifadede ayrılmıştır ve o ifadeyi doğru değerlendiren kimdir?**",
 s=["Alçak yörüngedeki çöpler ifadesi – Selin",
 "Alçak yörüngedeki çöpler ifadesi – Tarık",
 "Uyduyu füzeyle parçalama ifadesi – Tarık",
 "Uzay çöplerinin oluşumu ifadesi – Selin"],
 cel=[None,
 "Ayrılma yeri doğru bulunmuş, ama alçak yörüngedeki çöplerin atmosfere girmediği sanılmıştır.",
 "Selin'in son kutudaki hatası ayrılma yeri sanılmıştır; Tarık bu kutuya hiç uğramamıştır.",
 "İlk ifadede ikisi de Y demiştir; yolları burada ayrılmaz, 5 ve 7 numaralı çıkışlar aynı alt koldadır."],
 coz="5. çıkışın yolu Y, D, D; 7. çıkışın yolu Y, Y, D'dir. İkisi ilk ifadeye Y deyip \"Alçak yörüngedeki çöpler zamanla atmosfere girer.\" kutusuna gelmiş ve burada ayrılmıştır. Alçak yörüngede çöpler zamanla alçalıp atmosfere girer; ifadeyi doğru değerlendiren Selin'dir. Selin sonraki kutuda yanılmıştır, ama bu durum ayrıldıkları ifadeyi değiştirmez.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))

t(tip="karar",kalip="grafikli",z="orta",g="P13",
  k="Bir üniversite ekibi, bir yıl çalışacak küçük bir araştırma uydusu için yörünge yüksekliği seçecek. Ekip hem görev sırasında çarpışma riskinin az olmasını hem de uydunun görev sonunda kısa sürede atmosfere girmesini istiyor.\n\n**Sütun grafiğindeki verilere göre ekibin seçmesi gereken yükseklik hangisidir?**",
  s=["400 km","800 km","1000 km","1200 km"],
  cel=[None,"800 km'de çöp yoğunluğu en yüksektir (100); çarpışma riski en büyük olan yüksekliktir.",
       "1000 km'de yoğunluk 55'tir; ayrıca bu yükseklikteki uydu görev sonunda yüzlerce yıl yörüngede kalır.",
       "1200 km'de yoğunluk görece azdır (30), ancak uydu binlerce yıl yörüngede kalarak çöpe dönüşür."],
  coz="Grafikte çöp yoğunluğu 400 km'de 15 ile en düşüktür. Ayrıca alçak yörüngedeki araçlar havanın sürtünmesiyle birkaç yıl içinde atmosfere girer; uydu çöpe dönüşmez. 1200 km en güçlü çeldiricidir: yoğunluk düşüktür, ancak ekibin ikinci koşulunu (görev sonunda kısa sürede atmosfere girme) sağlamaz.")

t(tip="neden-sonuç",kalip="görselli",z="kolay",g="P14",
  k="Uluslararası Uzay İstasyonu'ndaki bir astronot, pencere camında küçük ve yuvarlak bir çukur fark etti. İnceleme sonunda çukuru açan cismin büyütülmüş görüntüsü fotoğrafın köşesine eklendi.\n\n**Fotoğraftaki kadar küçük bir parçanın camda çukur açabilmesinin nedeni hangisidir?**",
  s=["Parçanın yörüngede çok yüksek bir hızla hareket etmesi","Boya parçasının camdan daha ağır olması",
     "Uzayda camın kendiliğinden yumuşaması","Parçanın Dünya'nın çekim kuvvetinden etkilenmemesi"],
  cel=[None,"Birkaç milimetrelik boya parçası camdan çok daha hafiftir; hasarın nedeni kütle değil hızdır.",
       "Pencere camı uzayda yumuşamaz; çatlakların oluşması camın sert kaldığını gösterir.",
       "Yörüngedeki her cisim Dünya'nın çekim kuvvetinden etkilenir; bu nedenle Dünya'nın çevresinde dolanır."],
  coz="Yörüngedeki parçalar saniyede yaklaşık 7-8 km gibi çok yüksek hızlarla hareket eder. Bu hızda birkaç milimetrelik bir boya parçası bile çarptığı yüzeyde çukur ve çatlaklar oluşturacak kadar etkilidir. 'Parça camdan ağırdır' çeldiricisi, hasarı yalnız kütleye bağlayan öğrenciyi yakalar.")

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P15",
  k="Ozan, zincirleme çarpışma olayını sınıfa anlatmak için dominoları dallanan bir düzende dizdi. İlk dominoyu ittiğinde devrilen domino sayısı her sırada ikiye katlandı.\n\n**Ozan'ın modelindeki dominoların dallanarak devrilmesi, uzayda hangi durumu temsil eder?**",
  s=["Her çarpışmada oluşan parçaların yeni çarpışmalara yol açarak çöp sayısını hızla artırmasını",
     "Uzay çöplerinin atmosfere girerek yanmasını",
     "Görevi biten uyduların mezarlık yörüngesine taşınmasını",
     "Uydulardan yansıyan ışığın gözlem fotoğraflarında iz bırakmasını"],
  cel=[None,"Atmosfere giriş, çöp sayısını azaltan bir olaydır; modeldeki artış bunu temsil etmez.",
       "Mezarlık yörüngesine taşıma, çöpü kontrollü biçimde uzaklaştırma yöntemidir; zincirleme bir artış değildir.",
       "Uydu izleri bir gözlem sorunudur; dominoların birbirini devirmesiyle ilgisi yoktur."],
  coz="Modelde her domino iki dominoyu deviriyor; uzayda da bir çarpışmada oluşan parçalar başka cisimlere çarparak daha çok parça oluşturur. Böylece çarpışmalar zincirleme biçimde artar. 'Atmosfere girerek yanması' çeldiricisi, dominoların 'yere düşmesini' çöpün Dünya'ya düşmesiyle karıştıran öğrenciyi yakalar.")

T.append({'tip': 'deney yorumlama',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P16',
 'k': 'Uzay çöpü toplama yöntemlerini canlandıran Elif, masaya 40 metal ataş ve 22 plastik parça karıştırarak koydu. Her yöntemle bir dakika toplama yaptı ve sonuçları '
      'tabloya yazdı.\n'
      '\n'
      "**Elif'in tablosundaki sonuçlardan hangi yargıya ulaşılır?**",
 's': ['Mıknatıslı kol plastik parçaları toplayamaz; ağ hem metal hem plastik parça toplayabilir.',
       'Mıknatıslı kol, her tür parçayı en iyi toplayan yöntemdir.',
       'Yapışkan bant, masada en az parça bırakan yöntemdir.',
       'Üç yöntem de plastik parçaları metal parçalardan daha fazla toplamıştır.'],
 'cel': [None,
         'Mıknatıslı kol 18 metal ataş toplamış, ancak hiç plastik parça toplayamamıştır.',
         'Masada en az parça ağdan sonra kalmıştır (33); yapışkan banttan sonra 45 parça kalmıştır.',
         'Metal ve plastik sütunlarını ters okur; ağ 15 metale karşı 14, bant 9 metale karşı 8, mıknatıs ise 0 plastik toplamıştır.'],
 'coz': 'Tabloda mıknatıslı kol 18 metal ataş ama 0 plastik parça toplamıştır; mıknatıs yalnız çektiği metalleri tutabilir. Ağ 15 metal ve 14 plastik parça toplayarak '
        "masada en az parçayı (33) bırakmıştır. 'Mıknatıslı kol her tür parçayı en iyi toplar' çeldiricisi, yalnız metal sütununa bakan öğrenciyi yakalar."})

t(tip="veriye dayalı tahmin",kalip="grafikli",z="zor",g="P17",
  k="Uzay çöpü üzerine çalışan bilim insanları, iki farklı durum için yörüngedeki cisim sayısının 2075'e kadar nasıl değişebileceğini hesapladı ve sonuçları çizgi grafiğinde gösterdi.\n\n**Grafiğe dayanarak yapılabilecek en uygun yorum hangisidir?**",
  s=["Her yıl yalnız 5 büyük ölü uydunun toplanması bile 2075'e kadar yaklaşık 27 500 cismin eklenmesini önleyebilir.",
     "Hiçbir önlem alınmazsa cisim sayısı 2075'te 2025'tekinin iki katından fazla olur.",
     "Her yıl 5 büyük ölü uydu toplanırsa cisim sayısı 2025'tekinden daha aza iner.",
     "İki durumda da 2075'teki cisim sayısı birbirine eşit olur."],
  cel=[None,"2025'te 34 000 olan sayı önlem alınmazsa 64 000'e çıkar; bu, iki katından (68 000) azdır.",
       "Önlem alınan durumda sayı 34 000'den 36 500'e çıkmıştır; azalmamış, çok yavaş artmıştır.",
       "2075'te önlemsiz durumda 64 000, önlemli durumda 36 500 cisim vardır."],
  coz="Grafikte 2075 yılında önlem alınmazsa 64 000, her yıl 5 büyük ölü uydu toplanırsa 36 500 cisim tahmin edilmiştir; aradaki fark 27 500'dür. Büyük cisimlerin toplanması, onların ileride çarpışıp binlerce parçaya bölünmesini önlediği için etkisi büyüktür. 'Önlemli durumda sayı azalır' çeldiricisi, artışın yavaşlamasını azalma sanan öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="orta",g="P19",
  k="Problem çözme raporu hazırlayan Mert, uzay araştırmalarının yol açtığı bazı problemleri, nedenlerini ve kendi çözüm önerilerini tabloya yazdı.\n\n**Mert'in tablosunda hangi problem için yazılan çözüm önerisi problemle ilişkili değildir?**",
  s=["Roket parçalarının yerleşime düşmesi","Çalışan uydulara çarpma","Gözlem fotoğraflarında uydu izleri","Yörüngelerin kalabalıklaşması"],
  cel=[None,"Çöplerin ağla toplanması yörüngedeki çöp sayısını azaltır ve çarpma riskini düşürür.",
       "Uydu yüzeyinin az yansıtan boyayla kaplanması, uydudan yansıyan ışığı azaltarak izleri sönükleştirir.",
       "Görevi biten uydunun yörüngeden çıkarılması, yörüngede biriken uydu sayısını azaltır."],
  coz="Roket parçalarının yerleşim yerlerine düşmesinin nedeni kontrolsüz dönüştür; buna uygun çözüm, parçaların ıssız okyanus bölgelerine kontrollü düşürülmesidir. Uydulara daha güçlü kamera takmak bu problemle ilişkili değildir. Uydu izleri satırı en güçlü çeldiricidir; boyamanın izlerle ilgisi ilk bakışta anlaşılmasa da yansıyan ışığı azaltarak sorunu hafifletir.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P20",
  k="Bir gözlemevinde yıldızların fotoğrafı, objektif iki dakika açık bırakılarak çekildi. Fotoğrafta yıldızlar nokta gibi görünürken gökyüzünü boydan boya kesen düz, parlak çizgiler de oluştu.\n\n**Gözlemevi fotoğrafındaki düz çizgiler için hangisi söylenebilir?**",
  s=["Yörüngedeki uyduların yansıttığı Güneş ışığının izidir ve gözlem verisini bozar.",
     "Yıldızların patlayarak saçtığı ışınlardır ve yıldızların ölümünü gösterir.",
     "Teleskobun aynasındaki çiziklerdir ve gökyüzüyle ilgisi yoktur.",
     "Gezegenlerin yörüngeleridir ve gözlemde her zaman görülür."],
  cel=[None,"Yıldız patlamaları düz çizgiler biçiminde görülmez; ayrıca fotoğrafta çok sayıda çizgi vardır.",
       "Ayna çizikleri fotoğrafın her yerinde aynı biçimde kalır; çizgiler gökyüzünü boydan boya kesen hareketli cisimlerin izidir.",
       "Gezegenlerin yörüngeleri görünmez çizgilerdir; fotoğrafta iz bırakmaz."],
  coz="Objektif iki dakika açık kalırken yörüngede hızla ilerleyen uydular, Güneş ışığını yansıttıkları için fotoğrafta düz ve parlak birer çizgi bırakır. Bu çizgiler yıldızların ve gök cisimlerinin ölçümünü bozar; uydu sayısı arttıkça sorun büyür. 'Aynadaki çizikler' çeldiricisi, çizgilerin gökyüzündeki hareketli cisimlerden kaynaklandığını fark etmeyen öğrenciyi yakalar.")

T.append({'tip': 'veriye dayalı tahmin',
 'kalip': 'görselli',
 'z': 'zor',
 'g': 'P21',
 'k': 'Bir gözlemevi, yörüngedeki uydu sayısı ile uydu izi bulunan fotoğrafların oranını yıllara göre kaydetti.\n'
      '\n'
      "**Gözlemevinin tablosundaki eğilim sürerse, yörüngedeki uydu sayısı yaklaşık 13 000'e ulaştığında uydu izi bulunan fotoğrafların oranı için en uygun tahmin "
      'hangisidir?**',
 's': ['Yaklaşık %35', 'Yaklaşık %27', 'Yaklaşık %54', 'Yaklaşık %18'],
 'cel': [None,
         'Son ölçülen oranı üst sınır sanır; uydu sayısı arttıkça oran her ölçümde yükselmiştir.',
         "3400'den 6800'e geçerken oranın iki katına çıkmasına bakıp yine iki katını alır; oysa sayı bu kez iki katına değil 10 000'den 13 000'e çıkmaktadır.",
         'Oranın en yüksek değerden sonra eskiye döneceğini düşünür; uydu sayısı azalmadığı için bunu gösteren bir veri yoktur.'],
 'coz': "2020'den 2024'e uydu sayısı 3400'den 10 000'e çıkarken oran %9'dan %27'ye çıkmıştır; her 3200-3400 uydu için oran yaklaşık 9 puan artmaktadır. 10 000'den 13 "
        "000'e çıkışta 3000 uydu eklenir, bu da yaklaşık 8 puanlık artış demektir: 27 + 8 = 35.",
 'kurgu': 'KG3'})

t(tip="karar",kalip="görselli",z="kolay",g="P22",
  k="Görevini bitiren bir uzay aracı, kontrollü biçimde Dünya'ya düşürülecek. Uzay ajansı, haritada işaretlenen dört bölgeden birini seçecek.\n\n**Haritaya göre uzay aracının düşürülmesi için en uygun bölge hangisidir?**",
  s=["L","K","M","N"],
  cel=[None,"K küçük bir adaya çok yakındır; düşen parçalar adada yaşayanlara zarar verebilir.",
       "M karaya çok yakındır.","N kara parçalarına çok yakındır."],
  coz="Düşen parçaların insanlara ve yerleşim yerlerine zarar vermemesi için karadan ve adalardan en uzak okyanus bölgesi seçilir. Haritada L, tüm kara parçalarından ve adadan uzak, okyanusun ortasındadır. K en güçlü çeldiricidir; okyanusta olduğu için güvenli sanılabilir, ancak hemen yakınında bir ada vardır.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P23",
  k="Bir haber sitesi, tarlaya düşen ve yanmış bir roket yakıt deposunun fotoğrafını yayımladı. Habere göre bu depo, fırlatıldıktan sonra kontrolsüz biçimde Dünya'ya geri dönmüştü.\n\n**Fotoğraftaki olayın ortaya koyduğu problemi en iyi özetleyen cümle hangisidir?**",
  s=["Kontrolsüz geri dönen roket parçaları can ve mal güvenliğini tehdit edebilir.",
     "Roket parçaları atmosfere girdiğinde her zaman tamamen yanar.",
     "Uzay araştırmaları yalnız uzaydaki uyduları etkileyen sorunlara yol açar.",
     "Tarlalara düşen parçalar uzaydaki çöp sayısını artırır."],
  cel=[None,"Fotoğraftaki depo yanmış olsa da yere ulaşmıştır; büyük parçalar tamamen yanmayabilir.",
       "Olay yeryüzünde, bir tarlada gerçekleşmiştir; problemler yalnız uzayda görülmez.",
       "Yere düşen parça yörüngeden çıkmıştır; uzaydaki çöp sayısını artırmaz."],
  coz="Fotoğrafta büyük bir yakıt deposu tarlaya düşmüş ve çevresinde çukur oluşturmuştur; yakında bir ev ve çiftçiler vardır. Bu, kontrolsüz geri dönen parçaların insanlara ve mülklere zarar verebileceğini gösterir. 'Her zaman tamamen yanar' çeldiricisi, fotoğraftaki deponun yere ulaştığını göz ardı eden öğrenciyi yakalar.")

t(tip="önermeli akıl yürütme",kalip="görselli",z="zor",g="P24",
  k="Ders sonunda tahtaya üç önerme yazıldı ve öğrencilerden bu önermelerden mantıklı bir sonuç çıkarmaları istendi.\n\n**Tahtadaki önermelerden hangi sonuç kesin olarak çıkarılır?**",
  s=["Görevi biten uydular yörüngeden çıkarılmazsa çarpışma olasılığı artar.",
     "Çarpışma olasılığı artıyorsa bir uydu kesinlikle yörüngeden çıkarılmamıştır.",
     "Yeni parçalar oluşmuyorsa yörüngede hiç uzay çöpü yoktur.",
     "Görevi biten uydular yörüngeden çıkarılırsa çarpışma olasılığı sıfıra iner."],
  cel=[None,"Çarpışma olasılığı başka nedenlerle (ör. yeni fırlatmalar, parçalanmalar) de artabilir; önermeler bu ters yönlü sonucu vermez.",
       "Önermeler 'çarpışma olursa yeni parça oluşur' der; parça oluşmaması çöp olmadığını göstermez.",
       "Önermeler yörüngeden çıkarma durumunda ne olacağını söylemez; ayrıca başka çöpler de vardır."],
  coz="İlk önermeye göre çıkarılmayan uydu çöpe dönüşür, ikinci önermeye göre çöp artınca çarpışma olasılığı artar; ikisi birleştirilince 'çıkarılmazsa çarpışma olasılığı artar' sonucu kesin olarak çıkar. Önermeleri ters çevirmek geçerli değildir. B seçeneği en güçlü çeldiricidir; 'A ise B' önermesinden 'B ise A' sonucunu çıkaran öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P25",
  k="Altıncı ve yedinci sınıf öğrencileri, uzay çöpü problemine yönelik rapor hazırlarken izleyecekleri adımları kartlara yazdılar.\n\n**Problem çözme sürecine göre kartlar hangi sırayla izlenmelidir?**",
  s=["L - M - N - K","M - L - N - K","L - N - M - K","L - M - K - N"],
  cel=[None,"Veri toplamadan önce problemin ne olduğu tanımlanmalıdır; hangi verinin gerektiği ancak böyle belirlenir.",
       "Çözüm önerileri veriye dayanmalıdır; veri toplama ve tahmin (M), öneriden (N) önce gelir.",
       "Değerlendirme (K) yapılabilmesi için önce çözüm önerileri (N) geliştirilmiş olmalıdır."],
  coz="Önce problem tanımlanıp nedenleri ve sonuçlarıyla yapılandırılır (L). Ardından kaynaklardan veri toplanıp tahmin yapılır (M), bu verilere dayanarak çözüm önerileri geliştirilir (N) ve son olarak öneriler değerlendirilir (K). 'L - N - M - K' en güçlü çeldiricidir; veri toplamadan çözüm önermek, önerinin dayanaksız kalmasına yol açar.")

T.append({'tip': 'karşılaştırma',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P26',
 'k': 'Ayşe, iki farklı roketin fırlatıldıktan sonra birinci kademesine ne olduğunu gösteren çizimleri karşılaştırıyor.\n'
      '\n'
      '**İki roket karşılaştırıldığında 2. roketin tasarımı hangi problemi azaltır?**',
 's': ['Kullanılmış roket kademesinin denizde atık olması',
       'Yörüngedeki çalışan uydu sayısının hızla artması',
       'Gözlem fotoğraflarında uydu izlerinin oluşması',
       'Yörüngedeki ölü uyduların birbirine çarpması'],
 'cel': [None,
         'Roketin geri dönmesi yörüngedeki uydu sayısını etkilemez; bu sayı fırlatılan uydulara bağlıdır.',
         'Uydu izleri yörüngedeki uydulardan yansıyan ışıktan oluşur; roket kademesinin geri dönmesiyle ilgisi yoktur.',
         'Roket kademesini ölü uyduyla karıştırır; çizimlerdeki kademe yörüngeye ulaşmadan ayrılıp aşağı dönmektedir.'],
 'coz': '1. roketin birinci kademesi denize düşüp parçalanarak atık oluşturur ve bir daha kullanılamaz. 2. roketin kademesi ise platforma dikey iniş yapar; yeniden '
        "kullanılabildiği için hem denize düşen atık hem de her fırlatmada yeni kademe üretme maliyeti azalır. 'Çalışan uyduların sayısı' çeldiricisi, roket ile uydu "
        'sorunlarını karıştıran öğrenciyi yakalar.'})

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P27",
  k="Mühendisler, alçak yörüngedeki bazı uydulara görev sonunda açılan büyük ve çok ince bir yelken ekliyor. Bu yükseklikte çok seyrek de olsa hava bulunuyor.\n\n**Uydunun görev sonunda bu yelkeni açmasının amacı hangisidir?**",
  s=["Seyrek havayla sürtünmeyi artırıp uydunun daha kısa sürede atmosfere girip yanmasını sağlamak",
     "Uydunun Güneş ışığından daha çok enerji üreterek çalışmayı sürdürmesini sağlamak",
     "Uydunun daha yüksek bir yörüngeye çıkarak orada kalmasını sağlamak",
     "Yelkenin, çevredeki küçük çöpleri toplayarak yörüngeyi temizlemesini sağlamak"],
  cel=[None,"Yelken görev sonunda açılmaktadır; amaç çalışmayı sürdürmek değil, uyduyu yörüngeden çıkarmaktır.",
       "Çizimde uydu kesikli yolla aşağıya, atmosfere doğru ilerlemektedir; yukarı çıkmaz.",
       "Yelken çöp toplamak için değil, uydunun kendisini yavaşlatmak için tasarlanmıştır."],
  coz="Alçak yörüngede çok seyrek de olsa hava vardır. Büyük yüzeyli yelken bu havayla sürtünmeyi artırarak uyduyu yavaşlatır; yavaşlayan uydu alçalır, atmosfere girip yanar. Böylece uydunun yıllarca çöp olarak kalması önlenir. 'Daha çok enerji üretir' çeldiricisi, yelkeni Güneş paneliyle karıştıran öğrenciyi yakalar.")

T.append({'tip': 'veri yorumlama',
 'kalip': 'grafikli',
 'z': 'orta',
 'g': 'P28',
 'k': 'Bir uzay kurumunun raporunda, yörüngedeki izlenen cisimlerin türlerine göre yaklaşık payları sütun grafiğiyle verilmiştir.\n'
      '\n'
      '**Grafiğe göre yörüngedeki en büyük grubun büyümesini hangi önlem durdurur?**',
 's': ['Çarpışma ve patlamaların önlenmesi', 'Çalışan uydu sayısının azaltılması', 'Roket gövdelerinin toplanması', 'Ölü uyduların toplanması'],
 'cel': [None,
         "Yörüngede en çok çalışan uydu bulunduğunu sanır; çalışan uyduların payı yalnız %8'dir.",
         "Roket gövdelerini büyük oldukları için en kalabalık grup sanır; bu grubun payı %9'dur.",
         "Çöpü yalnız ölü uydulardan oluşuyor sayar; ölü uyduların payı %17'dir, parçalanma parçalarınınki ise %56'dır."],
 'coz': 'Grafikte parçalanma parçaları %56 ile en büyük gruptur. Bu parçalar uyduların çarpışması ve patlaması sonucunda oluşur; öyleyse bu grubun büyümesini durduracak '
        "önlem çarpışma ve patlamaların önlenmesidir. Ölü uyduları toplamak da yararlıdır ama doğrudan %17'lik grubu azaltır."})

t(tip="hipotez sınama",kalip="görselli",z="zor",g="P29",
  k="Can, \"Görevi biten uydunun yüksekliği azaldıkça yörüngede kalma süresi kısalır.\" hipotezini sınamak için dört uydunun verilerini tabloya aldı.\n\n**Tablodaki uydulardan hangisinin verisi bu hipotezi sınamak için kullanılmamalıdır?**",
  s=["D","A","B","C"],
  cel=[None,"A'da özel donanım yoktur; yükseklik ile kalma süresi arasındaki ilişkiyi göstermek için kullanılabilir.",
       "B'de özel donanım yoktur; diğerleriyle aynı koşulda karşılaştırılabilir.",
       "C'de özel donanım yoktur; en yüksek ve en uzun süre kalan örnek olarak karşılaştırmaya katılabilir."],
  coz="Hipotezde yalnız yüksekliğin etkisi sınanmaktadır; bu nedenle karşılaştırılan uydularda başka bir farklılık olmamalıdır. D'de sürüklenme yelkeni vardır; 600 km'de olmasına rağmen 2 yılda düşmesi yelkenin etkisinden kaynaklanabilir. D dahil edilirse hipotez yanlışmış gibi görünebilir. A, B ve C aynı koşullardadır ve yükseklik arttıkça kalma süresinin uzadığını gösterir.")

t(tip="karar",kalip="görselli",z="orta",g="P30",
  k="Uzay istasyonunun görev merkezine üç cismin yaklaşmakta olduğu bildirildi. Görev merkezinin kuralına göre, çarpışma olasılığı 1/10 000'den büyükse istasyon kaçınma manevrası yapar.\n\n**Tablodaki uyarılara göre istasyon hangi cisim için manevra yapmalıdır?**",
  s=["Yalnız Y","Yalnız X","Y ve Z","X, Y ve Z"],
  cel=[None,"X'in olasılığı 1/1 000 000'dur; 1/10 000'den çok küçüktür.",
       "Z'nin olasılığı 1/100 000'dir; 1/10 000'den küçüktür.",
       "X ve Z için olasılık sınırın altındadır; gereksiz manevra yakıt harcatır."],
  coz="1/5000, 1/10 000'den büyüktür (beş binde bir, on binde birden iki kat daha olasıdır). 1/100 000 ve 1/1 000 000 ise sınırdan küçüktür. Bu nedenle yalnız Y için manevra yapılır. 'Y ve Z' çeldiricisi, payda büyüdükçe olasılığın da büyüdüğünü sanan öğrenciyi yakalar.")

t(tip="model-benzetme",kalip="bağlam",z="orta",
  k="Bir sınıfta uzay çöpü problemi \"altı ayakkabı\" tekniğiyle tartışılıyor. Her öğrenci, problemi hangi bakış açısıyla ele alacağını gösteren bir ayakkabı seçti. Pembe terlik insanlara duyarlılığı, turuncu lastik çizme tehlike ve acil durumu temsil ediyor.\n\n**Sınıftaki tartışmada pembe terliği seçen öğrencinin söylemesi en uygun olan cümle hangisidir?**",
  s=["\"Düşen bir roket parçası yüzünden evini kaybeden bir ailenin yaşadıklarını düşünmeliyiz.\"",
     "\"Yörüngede 25 000'den fazla izlenen cisim bulunduğunu kaynaklardan öğrendim.\"",
     "\"Bir çarpışma uyarısı gelirse istasyondaki astronotlar hemen güvenli bölmeye geçmelidir.\"",
     "\"En ucuz ve hemen uygulanabilecek çözüm, yeni uydulara görev sonu yakıtı koymaktır.\""],
  cel=[None,"Bu cümle veri ve bilgi toplamaya yöneliktir; gri spor ayakkabının bakış açısıdır.",
       "Bu cümle acil durumda ne yapılacağını anlatır; turuncu lastik çizmenin bakış açısıdır.",
       "Bu cümle pratik ve uygulanabilir bir çözüme odaklanır; pembe terliğin insanlara duyarlılık bakış açısını yansıtmaz."],
  coz="Pembe terlik, problemi insanların duyguları ve yaşadıklarıyla, yani insana duyarlılık bakış açısıyla ele alır. Evini kaybeden bir ailenin yaşadıklarını düşünmek bu bakış açısına uygundur. Astronotların güvenliğiyle ilgili cümle en güçlü çeldiricidir; insanlarla ilgili olsa da acil durumda yapılacakları anlattığı için turuncu çizmeye karşılık gelir.")

t(tip="karşılaştırma",kalip="görselli",z="zor",g="P33",
  k="Uzay çöpü temizleme yöntemlerini gösteren bir afişte dört yöntem numaralandırılmıştır. Afişi inceleyen Barış, yakaladığı cismin yüzeyini delerek ona tutunan yöntemi belirlemek istiyor.\n\n**Barış'ın aradığı yöntem afişte hangi numarayla gösterilmiştir ve bu yöntemin en büyük sakıncası nedir?**",
  s=["2; delme sırasında cisimden yeni parçalar kopabilir.","1; ağ, dönen cisimleri yakalayamaz.",
     "3; robot kol yalnız metal cisimleri tutabilir.","4; mıknatıs her tür cismi tutabildiği için kontrol edilemez."],
  cel=[None,"Ağ cismi sararak yakalar, yüzeyini delmez; ayrıca dönen cisimlerde de kullanılabilir.",
       "Robot kol cismi kavrayarak tutar, delmez; her tür malzemeyi kavrayabilir.",
       "Mıknatıs cismi delmeden tutar ve yalnız mıknatısın çektiği malzemeler için kullanılabilir."],
  coz="Afişte 2 numaralı panelde araç, ipe bağlı bir zıpkını ölü uydunun gövdesine saplamaktadır; bu yöntem cismin yüzeyini delerek ona tutunur. Delme sırasında cisimden yeni parçaların kopma riski bu yöntemin en büyük sakıncasıdır. 3 numaralı seçenek en güçlü çeldiricidir; robot kol da cisme tutunur, ancak delmez ve her malzemeyi kavrayabilir.")

# ---- görselsiz sorular
t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="\"Uzay çöpü bizi ilgilendirir mi?\" konulu sınıf tartışmasında öğrenciler şunları söyledi:\nAhmet: Uzay çöpü yalnız uzaydaki araçları etkiler; yeryüzündeki yaşamımızı hiç etkilemez.\nNisa: Çöpler haberleşme ve konum uydularına zarar verirse telefon, harita ve hava tahmini hizmetleri aksayabilir.\nUmut: Uzay çöpü çok küçük olduğu için hiçbir araca zarar veremez.\n\n**Öğrencilerden hangisinin görüşü bilimsel kanıtlarla uyumludur?**",
  s=["Yalnız Nisa","Yalnız Ahmet","Ahmet ve Umut","Nisa ve Umut"],
  cel=[None,"Uydulara zarar gelmesi yeryüzündeki pek çok hizmeti etkiler; ayrıca düşen parçalar yerleşim yerlerine zarar verebilir.",
       "İki görüş de yanlıştır; küçük parçalar bile yüksek hız nedeniyle araçlara zarar verir.",
       "Umut'un görüşü yanlıştır; birkaç milimetrelik parçalar bile pencerelerde çukur açabilir."],
  coz="Telefon, internet, konum bulma ve hava tahmini gibi hizmetler uydulara dayanır; çöplerin bu uydulara zarar vermesi yeryüzündeki yaşamı doğrudan etkiler. Nisa'nın görüşü bu nedenle doğrudur. Umut'un görüşü en güçlü çeldiricidir; parçalar küçük olsa da çok yüksek hızla hareket ettikleri için araçlara zarar verebilir.")

T.append({'tip': 'görüş değerlendirme',
 'kalip': 'bağlam',
 'z': 'zor',
 'kurgu': 'KG18',
 'k': 'Uzay kurumları, "Görevi biten uydu en geç beş yıl içinde yörüngeden çıkarılacak." kuralını getirdi. Üç yıl sonra Işıl, "Bu kural amacına ulaşıyor; şirketler '
      'kurala uyuyor." iddiasında bulundu.\n'
      '\n'
      "**Işıl'ın iddiasını hangi veri en iyi destekler?**",
 's': ["Süresinde yörüngeden çıkarılan uyduların oranı %30'dan %85'e yükselmiştir.",
       'Kuraldan sonra yörüngeye gönderilen uydu sayısı iki katına çıkmıştır.',
       "Kuralı yararlı bulduğunu söyleyen şirketlerin oranı %90'a yükselmiştir.",
       'Yörüngede izlenen cisimlerin toplam sayısı üç yılda 4000 artmıştır.'],
 'cel': [None,
         'Uydu sayısının artmasını kuralın başarısı sanır; bu veri görevi biten uyduların çıkarılıp çıkarılmadığını söylemez.',
         'Görüşü davranışın yerine koyar; kuralı beğenmek, uydunun gerçekten yörüngeden çıkarıldığını göstermez.',
         'Cisim sayısındaki değişimi kuralın sonucu sayar; bu artış kurala uyulduğunu desteklemez, çarpışma ve yeni fırlatmalardan da doğabilir.'],
 'coz': "İddia, şirketlerin görevi biten uyduları süresinde yörüngeden çıkardığıdır. Bunu ancak çıkarılan uyduların oranı doğrudan ölçer: oran %30'dan %85'e çıkmışsa "
        'kurala uyma artmıştır. Fırlatma sayısı, şirketlerin görüşü ve toplam cisim sayısı iddiadaki davranışı ölçmez.'})

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="I ve III",
  k="Uzay çöplerinin oluşumuyla ilgili bir ödev hazırlayan Ece, defterine şu bilgileri yazdı:\nI. Görevini tamamlayıp yörüngede bırakılan uydular uzay çöpüne dönüşür.\nII. Uzay çöpleri yalnız 10 cm'den büyük cisimlerden oluşur.\nIII. Astronotların uzay yürüyüşünde düşürdüğü eşyalar uzay çöpü olabilir.\n\n**Ece'nin yazdığı bilgilerden hangileri doğrudur?**",
  s=ONC,
  cel=["III de doğrudur; düşürülen eşyalar yörüngede kalarak çöpe dönüşür.","II yanlıştır; milimetrelik boya parçaları da uzay çöpüdür.",None,
       "II yanlıştır; I ise doğrudur."],
  coz="Görevi biten ve yörüngede bırakılan uydular (I) ile astronotların düşürdüğü eşyalar (III), işlevsiz insan yapımı cisimler oldukları için uzay çöpüdür. Uzay çöpleri yalnız büyük cisimlerden oluşmaz; milimetrelik boya parçaları da çöptür (II yanlış). 'I ve II' çeldiricisi, yalnız izlenebilen cisimleri çöp sayan öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",sira=True,dogru="II ve III",
  k="Mühendisler yeni bir uydu tasarlarken uzay çöpü oluşmasını azaltmak istiyor. Bunun için şu önlemler öneriliyor:\nI. Uyduyu daha uzun süre yörüngede kalması için daha yüksek bir yörüngeye yerleştirmek\nII. Uydunun yakıtının bir bölümünü görev sonunda yörüngeden çıkmak için ayırmak\nIII. Uydunun parçalarını yörüngede kopmayacak biçimde sağlam bağlamak\n\n**Önerilen önlemlerden hangileri uzay çöpünü azaltmaya yöneliktir?**",
  s=ONC,
  cel=["I yanlıştır; II ve III doğrudur.","I yanlıştır; yüksek yörünge uydunun görev sonunda daha uzun süre çöp olarak kalmasına yol açar.",
       "I yanlıştır; II de doğrudur.",None],
  coz="Görev sonu için ayrılan yakıt, uydunun yörüngeden çıkarılmasını sağlar (II). Parçaların sağlam bağlanması yörüngede kopan parçaları azaltır (III). Uyduyu daha yüksek yörüngeye yerleştirmek ise görev bittikten sonra yüzyıllarca yörüngede kalmasına neden olur; I çöpü artırır. 'I ve II' çeldiricisi, uzun süre yörüngede kalmayı uydu için avantaj sanıp çöp boyutunu düşünmeyen öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",sira=True,dogru="Yalnız I",
  k="Okul gazetesinde \"Uzay çöpleri\" başlıklı bir yazı için şu çıkarımlar önerildi:\nI. Uydu sayısı arttıkça, görev sonu önlemleri alınmazsa yörüngedeki çarpışma riski artar.\nII. Alçak yörüngedeki çöpler atmosfere girdiğine göre, yüksek yörüngelerde de çöp sorunu kendiliğinden çözülür.\nIII. Çöp sorunu yalnız uydu üreten ülkeleri ilgilendirir.\n\n**Önerilen çıkarımlardan hangileri bilimsel olarak geçerlidir?**",
  s=ONC,
  cel=[None,"II geçersizdir; yüksek yörüngelerde hava neredeyse yoktur ve çöpler yüzyıllarca kalır.",
       "III geçersizdir; uydu hizmetleri ve düşen parçalar bütün ülkeleri etkiler.",
       "II ve III geçersizdir; ayrıca I geçerli olduğu hâlde bu seçenekte yer almaz."],
  coz="Uydu sayısı arttıkça ve görev sonunda uydular yörüngeden çıkarılmadıkça yörüngedeki cisim sayısı ve çarpışma riski artar (I geçerli). Alçak yörüngedeki seyrek hava çöpleri yavaşlatır, ancak yüksek yörüngelerde bu etki yok denecek kadar azdır (II geçersiz). Uydu hizmetleri ve düşen parçalar bütün dünyayı etkiler (III geçersiz). 'I ve II' çeldiricisi, alçak yörünge bilgisini bütün yörüngelere genelleyen öğrenciyi yakalar.")

T.append({'tip': 'varsayım',
 'kalip': 'bağlam',
 'z': 'kolay',
 'k': 'Bir haberleşme uydusunun görev süresi doldu; ancak uydunun yakıtı tamamen bitmiş ve kontrol edilemiyor. Uydu yaklaşık 36 000 km yükseklikte dolanıyor.\n'
      '\n'
      '**Bu uyduya hiçbir şey yapılmazsa ne olması beklenir?**',
 's': ['Yörüngede çok uzun süre kalıp çarpışma tehlikesi oluşturur.',
       'Birkaç gün içinde atmosfere girip tamamen yanar.',
       'Kendi kendine mezarlık yörüngesine geçer.',
       'Görevini kaldığı yerden sürdürmeye başlar.'],
 'cel': [None,
         'Bu yükseklikte atmosfer yok denecek kadar seyrektir; uydu kendiliğinden düşmez.',
         'Mezarlık yörüngesine geçiş, yakıtla yapılan kontrollü bir manevradır; yakıtı biten uydu bunu yapamaz.',
         'Görev süresi dolmuş ve kontrolü kaybedilmiş uydu yeniden çalışmaz.'],
 'coz': '36 000 km yükseklikte araçları yavaşlatacak hava neredeyse yoktur; yakıtı biten uydu yörüngede yüzyıllarca kalır. Kontrol edilemediği için çalışan uydulardan '
        "uzaklaştırılamaz ve onlar için çarpışma tehlikesi oluşturur. 'Kendi kendine mezarlık yörüngesine geçer' çeldiricisi, bu geçişin yakıt gerektirdiğini unutan "
        'öğrenciyi yakalar.'})

T.append({'tip': 'varsayım',
 'kalip': 'uzun şıklı',
 'z': 'zor',
 'k': 'Bir araştırmacı, "Bütün ülkeler bugünden itibaren hiç yeni uydu fırlatmasa bile yörüngedeki parça sayısı bazı yüksekliklerde artmaya devam edebilir." diyor.\n'
      '\n'
      '**Araştırmacının bu öngörüsünün en uygun açıklaması hangisidir?**',
 's': ['Yörüngedeki cisimler birbirine çarpıp yeni parçalar oluşturabilir.',
       'Atmosfere giren parçalar soğuyup yeniden yörüngeye çıkabilir.',
       'Yeryüzünden savrulan uçak parçaları yörüngeye ulaşabilir.',
       'Yeni uydu olmayınca eski uydular daha hızlı dolanıp çoğalabilir.'],
 'cel': [None,
         'Atmosfere girişi geri dönüşlü sanır; giren parçalar yanar ya da yere düşer, yörüngeye çıkamaz.',
         'Yörüngeye ulaşmanın kolay olduğunu düşünür; yörüngeye çıkmak için bir roketin kazandırdığı çok yüksek hız gerekir.',
         'Uyduların hızının yeni fırlatmalara bağlı olduğunu sanır; fırlatma yapılmaması yörüngedeki uyduların hareketini değiştirmez.'],
 'coz': 'Yörüngede zaten çok sayıda ölü uydu, roket gövdesi ve parça bulunmaktadır. Bu cisimlerin birbirine çarpması yeni parçalar oluşturur ve her çarpışma yeni '
        'çarpışmalara zemin hazırlar; bu nedenle yeni fırlatma olmasa da parça sayısı artabilir.'})

t(tip="karar",kalip="uzun şıklı",z="kolay",
  k="Yeni bir gözlem uydusu tasarlayan mühendislik ekibi, uydunun görevi bittiğinde uzay çöpüne dönüşmemesi için bir önlem seçecek.\n\n**Ekibin seçeceği en uygun önlem hangisidir?**",
  s=["Görev sonunda uyduyu kontrollü biçimde atmosfere indirecek yakıtı baştan ayırmak",
     "Uyduyu daha parlak renge boyayarak yerden daha kolay görülmesini sağlamak",
     "Uyduya daha büyük bir kamera takarak görev süresini uzatmak",
     "Görev bitince uyduyu kendi hâline bırakıp yörüngede dolanmasını beklemek"],
  cel=[None,"Uydunun parlak görülmesi onu yörüngeden çıkarmaz; ayrıca gözlem fotoğraflarında iz sorununu artırabilir.",
       "Görev süresini uzatmak uyduyu sonunda yine yörüngede bırakır; çöpe dönüşmeyi önlemez.",
       "Kendi hâline bırakılan uydu çöpe dönüşür; önlem değildir."],
  coz="Uydunun görev sonunda çöpe dönüşmemesi için yörüngeden çıkarılması gerekir; bunun en güvenilir yolu, baştan ayrılan yakıtla uyduyu kontrollü biçimde atmosfere indirmektir. 'Görev süresini uzatmak' çeldiricisi, sorunu ertelemeyi çözmek sanan öğrenciyi yakalar.")

t(tip="olumsuz kök",kalip="bağlam",z="orta",
  k="Okul bilim kulübü, \"uzay araştırmalarının yeryüzünde yol açabileceği problemler\" konulu bir pano hazırlıyor.\n\n**Aşağıdakilerden hangisi bu panoya <u>yazılmamalıdır</u>?**",
  s=["Yörüngedeki iki çalışan uydunun birbirine çarpması",
     "Kontrolsüz düşen roket parçalarının yerleşim yerlerine zarar vermesi",
     "Fırlatma alanlarında yakıt atıklarının çevreyi kirletmesi",
     "Uydu izlerinin yerdeki gözlemevlerinin fotoğraflarını bozması"],
  cel=[None,"Roket parçaları yeryüzüne düşerek insanlara ve yapılara zarar verebilir; pano konusuna uygundur.",
       "Fırlatma alanı yeryüzündedir; yakıt atıkları çevreyi etkiler.",
       "Gözlemevleri yeryüzündedir; uydu izleri buradaki gözlemleri etkiler."],
  coz="Panonun konusu, problemin yeryüzünde ortaya çıkmasıdır. İki uydunun çarpışması uzayda, yörüngede gerçekleşir; bu nedenle bu panoya uygun değildir. Uydu izleri seçeneği en güçlü çeldiricidir; izlere uzaydaki uydular yol açar, ancak sorunu yaşayan yerdeki gözlemevleridir.")

T.append({'tip': 'neden-sonuç',
 'kalip': 'bağlam',
 'z': 'orta',
 'kurgu': 'KG17',
 'k': 'Bir gazeteci, uzay çöpünün günlük yaşama etkisini üç basamaklı bir olay zinciriyle anlatmak istiyor:\n'
      '1. Bir çöp parçası, hava gözlem uydusunun kamerasını bozdu.\n'
      '2. ...\n'
      '3. Denizdeki balıkçılar yaklaşan fırtınaya hazırlıksız yakalandı.\n'
      '\n'
      '**Zincirin ikinci basamağına hangi cümle yazılmalıdır?**',
 's': ['Bulut görüntüleri alınamadı ve fırtına uyarısı gecikti.',
       'Uydunun parçaları bulutlara çarparak fırtınayı başlattı.',
       'Uydudan enerji alamayan teknelerin motorları durdu.',
       'Uydu yavaşlayınca dalgaların yönü birden değişti.'],
 'cel': [None,
         'Uydunun havayı oluşturduğunu düşünür; uydu fırtınaya yol açmaz, yalnız bulutları gözler.',
         'Uyduların araçlara enerji gönderdiğini sanır; tekneler motorlarında kendi yakıtlarını kullanır.',
         'Dalgaları uydunun hareketine bağlar; dalgalar rüzgârla oluşur, uydu yalnız veri toplar.'],
 'coz': 'Hava gözlem uydusunun görevi bulutları görüntüleyip veri göndermektir. Kamera bozulunca görüntü gelmez, tahmin ve uyarı gecikir; uyarı almayan balıkçılar '
        'hazırlıksız yakalanır. Aradaki halka, uydunun yaptığı işin aksamasıdır.'})

T.append({'tip': 'karar',
 'kalip': 'bağlam',
 'z': 'kolay',
 'kurgu': 'KG9',
 'k': 'Nisan, görevi biten bir uydunun kendiliğinden atmosfere girip girmeyeceğini ve bunun yaklaşık ne kadar süreceğini tahmin etmek istiyor. Uzay kurumuna yalnız bir '
      'soru sorabilecektir.\n'
      '\n'
      '**Nisan hangi bilgiyi istemelidir?**',
 's': ['Uydunun yörüngesinin yüksekliği', 'Uydunun görevde kaldığı süre', 'Uydunun gönderdiği veri miktarı', 'Uydunun fırlatıldığı ülke'],
 'cel': [None,
         'Eski uydunun daha çabuk düşeceğini sanır; süreyi uydunun yaşı değil, dolandığı yerdeki havanın yoğunluğu belirler.',
         'Çok çalışan uydunun daha çabuk düşeceğini düşünür; veri göndermek uydunun yörüngesini alçaltmaz.',
         'Fırlatma yerinin düşüş süresini etkilediğini sanır; yörüngeye yerleşen uydu için belirleyici olan yüksekliktir.'],
 'coz': 'Alçak yörüngelerde çok seyrek de olsa hava vardır; bu hava uyduyu yavaşlatır ve birkaç yılda atmosfere girmesine yol açar. Yükseldikçe hava daha da '
        'seyrekleşir, uydu yüzlerce yıl yörüngede kalabilir. Bu nedenle tahmin için gereken bilgi yörüngenin yüksekliğidir.'})

T.append({'tip': 'karşılaştırma',
 'kalip': 'uzun şıklı',
 'z': 'zor',
 'k': 'İki çözüm önerisi tartışılıyor. 1. öneri: Yörüngedeki büyük ölü uyduları her yıl birkaç tane toplamak. 2. öneri: Bundan sonra fırlatılan bütün uydulara görev '
      'sonunda kendini yörüngeden çıkarma zorunluluğu getirmek.\n'
      '\n'
      '**İki öneri karşılaştırıldığında hangisi doğrudur?**',
 's': ['1. öneri var olan çöpü azaltır, 2. öneri gelecekte yeni çöp eklenmesini önler.',
       '1. öneri gelecekteki çöpü önler, 2. öneri var olan çöpü temizler.',
       'İki öneri de yalnız var olan çöpü azaltır; gelecekte oluşacak çöpü etkilemez.',
       '2. öneri uygulandığında yörüngedeki bütün çöpler hemen temizlenir.'],
 'cel': [None,
         'Öneriler ters eşleştirilmiştir; toplama var olan çöpe, zorunluluk ise gelecekteki uydulara yöneliktir.',
         '2. öneri, gelecekte fırlatılacak uyduların çöpe dönüşmesini engeller.',
         '2. öneri yalnız yeni uyduları kapsar; yörüngede zaten bulunan çöplere etki etmez.'],
 'coz': '1. öneri yörüngede zaten bulunan büyük cisimleri toplayarak var olan çöpü azaltır; 2. öneri ise yeni uyduların görev sonunda yörüngeden çıkmasını zorunlu '
        "tutarak gelecekte çöp eklenmesini önler. İki öneri farklı yönlerden etki ettiği için birlikte daha etkilidir. 'Bütün çöpler hemen temizlenir' çeldiricisi, "
        'kuralın yalnız yeni uyduları kapsadığını gözden kaçıran öğrenciyi yakalar.'})

T.append({'tip': 'hata bulma',
 'kalip': 'uzun şıklı',
 'z': 'zor',
 'k': 'Çağan, uzay çöpü sorununa yönelik raporunda şu akıl yürütmeyi yaptı: "Uzay çöplerinin çoğu küçük parçalardır. Küçük parçalar teker teker toplanamaz. Bu nedenle '
      'uzay çöpü sorunu için hiçbir şey yapılamaz."\n'
      '\n'
      "**Çağan'ın akıl yürütmesindeki hata hangisidir?**",
 's': ['Büyük cisimleri toplama ve yeni çöpü önleme yollarını yok saymıştır.',
       'Uzay çöplerinin çoğunun büyük parçalar olduğunu bilmemektedir.',
       'Küçük parçaların tek tek kolayca toplanabileceğini unutmuştur.',
       'Küçük parçaların hiçbir araca zarar veremeyeceğini unutmuştur.'],
 'cel': [None,
         "Uzay çöplerinin çoğu gerçekten küçük parçalardır; Çağan'ın ilk önermesi doğrudur.",
         "Milyonlarca küçük parçanın tek tek toplanması gerçekten mümkün değildir; Çağan'ın ikinci önermesi doğrudur.",
         'Küçük parçayı zararsız sanır; milimetrelik parçalar bile çok yüksek hızları nedeniyle araçlara zarar verebilir.'],
 'coz': "Çağan'ın ilk iki önermesi doğrudur, ancak sonucu bu önermelerden çıkmaz. Küçük parçalar toplanamasa da büyük ölü uydular toplanabilir, yeni uydulara görev sonu "
        "önlemleri getirilebilir ve kalkanlarla araçlar korunabilir. Bu nedenle 'hiçbir şey yapılamaz' sonucu hatalıdır. 'Küçük parçalar kolayca toplanabilir' "
        'çeldiricisi, hatayı doğru bir önermede arayan öğrenciyi yakalar.'})

T.append({'tip': 'veri yorumlama',
 'kalip': 'bağlam',
 'z': 'orta',
 'kurgu': 'KG1',
 'k': "Bir dergi, iki uydu şirketini karşılaştırdı. X şirketinin görevi biten 60 uydusundan 48'i, Y şirketinin görevi biten 20 uydusundan 18'i yörüngeden "
      'çıkarılmıştır.\n'
      '\n'
      '**Bu verilerden hangi sonuç çıkar?**',
 's': ['Y, hem daha az ölü uydu bırakmış hem de uydularının daha büyük bölümünü çıkarmıştır.',
       'X, daha çok uydu çıkardığı için yörüngede daha az ölü uydu bırakmıştır.',
       'Y, daha az uydu çıkardığı için yörüngede daha çok ölü uydu bırakmıştır.',
       'X ve Y, görevi biten uydularının eşit bölümünü yörüngeden çıkarmıştır.'],
 'cel': [None,
         'Yalnız çıkarılan uydu sayısına bakar (48 > 18); X yörüngede 60 - 48 = 12, Y ise 2 ölü uydu bırakmıştır.',
         "Çıkarılan sayının azlığını geride kalanın çokluğu sanır; Y'nin geride bıraktığı uydu 20 - 18 = 2'dir.",
         "İki şirketin de çoğunu çıkardığına bakıp oranları eşit sayar; X %80'ini, Y %90'ını çıkarmıştır."],
 'coz': 'Geride kalan ölü uydular: X için 60 - 48 = 12, Y için 20 - 18 = 2. Çıkarılan bölüm: X için 48/60 = %80, Y için 18/20 = %90. İki ölçüte göre de Y daha iyi '
        'durumdadır; yalnız çıkarılan uydu sayısına bakmak yanıltır.'})

T.append({'tip': 'deney tasarımı',
 'kalip': 'bağlam',
 'z': 'kolay',
 'kurgu': 'KG11',
 'k': 'İrem, çöp toplama ağının göz büyüklüğünün toplanan parça sayısına etkisini araştırıyor. Kum havuzuna her denemede aynı 50 küçük parçayı saçıyor. İlk denemede '
      'gözleri 1 cm olan ağı 1 dakika, ikinci denemede gözleri 3 cm olan ağı 2 dakika kullanıyor.\n'
      '\n'
      '**İrem, güvenilir bir karşılaştırma için neyi düzeltmelidir?**',
 's': ['Ağları eşit sürelerle kullanmalıdır.',
       'İki denemede de aynı ağı kullanmalıdır.',
       'İkinci denemede parça sayısını artırmalıdır.',
       'Yalnız ikinci denemenin sonucunu almalıdır.'],
 'cel': [None,
         'Göz büyüklüğünü de sabitler; araştırılan değişken bu olduğu için iki farklı ağ gereklidir.',
         'Süre farkını parça sayısıyla dengelemeye çalışır; böylece bir değişken daha farklılaşır.',
         'Daha uzun süren denemeyi daha doğru sayar; tek denemeyle ağlar karşılaştırılamaz.'],
 'coz': 'Göz büyüklüğünün etkisi araştırıldığına göre yalnız bu değişken farklı olmalıdır. Parçaların sayısı aynı tutulmuş, ancak süre 1 ve 2 dakika olmuştur. İkinci ağ '
        'daha çok parça toplasa bile bunun nedeni süre olabilir; süreler eşitlenmelidir.'})

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P32",
  k="Uluslararası Uzay İstasyonu'nun bir yıl içinde uzay çöplerinden kaçınmak için kaç kez yörüngesini değiştirdiği kaydediliyor. Hazal, yıllara göre bu sayıları çizgi grafiğine aktardı.\n\n**Hazal'ın grafiğindeki genel artışın en olası nedeni hangisidir?**",
  s=["Yörüngedeki uzay çöpü sayısının artması","İstasyonun yakıtının her yıl azalması","İstasyondaki astronot sayısının azalması","İstasyonun her yıl Dünya'dan uzaklaşması"],
  cel=[None,"Yakıtın azalması manevra yapmayı zorlaştırır; manevra sayısını artırmaz.",
       "Astronot sayısı istasyonun çöplerle karşılaşma sıklığını değiştirmez.",
       "Kaçınma manevrası çöpün yaklaşmasıyla ilgilidir; istasyonun uzaklaşması grafikte verilmemiştir ve artışı açıklamaz."],
  coz="Grafikte yıllık kaçınma manevrası sayısı 2015'te 1 iken 2021'de 4'e çıkmıştır. İstasyon, ancak bir çöp parçası tehlikeli biçimde yaklaştığında manevra yapar; bu sayının artması, istasyonun yörüngesindeki çöp sayısının arttığını gösterir. 'Yakıtın azalması' çeldiricisi, neden ile sonucu ters kuran öğrenciyi yakalar.")

T.append({'tip': 'hata bulma',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P70',
 'kurgu': 'KG4',
 'islev': 'Öğrenci her problemin şemada hangi bölgeye yazıldığı bilgisini yalnız görselden alır.',
 'k': 'Arda, uzay araştırmalarının yol açtığı problemleri, sorunun yaşandığı yere göre bir Venn şemasına yerleştirdi. Öğretmeni, problemlerden birinin yanlış bölgede '
      'olduğunu söyledi.\n'
      '\n'
      '**Arda hangi problemin yerini değiştirmelidir?**',
 's': ['Gözlemevi fotoğraflarında uydu izleri', 'Çalışan uydulara çarpma', 'Görevi biten roket gövdeleri', 'Fırlatma atıkları'],
 'cel': [None,
         'Uyduların yeryüzündeki yaşamı etkilemesine bakıp çarpışmayı yanlış yerde sanır; çarpışmanın kendisi yörüngede gerçekleşir.',
         'Roket gövdelerinin yalnız uzayda kaldığını düşünür; bu gövdeler yörüngede çöp olabildiği gibi yeryüzüne de düşebilir, kesişim doğrudur.',
         'Fırlatmayı bir uzay olayı sayar; yakıt atıkları fırlatma alanında, yani yeryüzünde çevreyi kirletir.'],
 'coz': 'Uydu izine uzaydaki uydular yol açar, ancak sorun yeryüzündeki gözlemevinin fotoğraflarında yaşanır; bu problem "yeryüzünde yaşanır" bölümüne yazılmalıdır. '
        'Çarpma yörüngede gerçekleşir. Roket gövdeleri hem yörüngede kalıp hem yere düşebilir. Düşen parçalar ve fırlatma atıkları yeryüzündedir.'})

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P45",
  k="Fen öğretmeni, küre çevresine yerleştirdiği tel çembere her gün birkaç ataş asıyor, ancak hiçbir ataşı çıkarmıyor. Bir süre sonra çemberde yeni bir ataş için yer kalmıyor.\n\n**Öğretmenin modelinde ataşların çemberden hiç çıkarılmaması gerçekte hangi durumu temsil eder?**",
  s=["Görevi biten uyduların yörüngeden çıkarılmamasını","Uyduların Güneş panellerinden enerji almasını",
     "Uyduların Dünya'ya veri göndermesini","Roketlerin fırlatma alanından kalkmasını"],
  cel=[None,"Enerji alma uydunun çalışmasıyla ilgilidir; modelde yer sorunu canlandırılmaktadır.",
       "Veri gönderme, uyduların görevidir; ataşların birikmesiyle temsil edilmez.",
       "Fırlatma ataşın çembere asılmasına benzetilebilir; hiç çıkarılmaması ise görev sonrasını temsil eder."],
  coz="Modelde tel çember bir yörüngeyi, ataşlar uyduları temsil eder. Her gün yeni ataş eklenip hiçbiri çıkarılmayınca çember dolmuş; gerçekte de görevi biten uydular yörüngeden çıkarılmazsa yörüngeler kalabalıklaşır ve yeni uydulara yer kalmaz. 'Roketlerin kalkması' çeldiricisi, ataşın asılmasını çıkarılmamasıyla karıştıran öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P46",
  k="Görevi biten bir uydu atmosfere girerken parçalanıyor. Gökyüzündeki çizimde parçaların çoğu parlayarak sönüyor, büyük ve yuvarlak bir yakıt deposu ise bütün olarak düşmeye devam ediyor.\n\n**Çizimdeki yakıt deposunun yere ulaşabilmesinin en olası nedeni hangisidir?**",
  s=["Yüksek sıcaklığa dayanıklı bir malzemeden yapılmış büyük bir parça olması",
     "Deponun içindeki yakıtın onu yukarı doğru itmesi",
     "Atmosferin deponun çevresinde hiç bulunmaması",
     "Deponun uydunun en küçük ve en hafif parçası olması"],
  cel=[None,"Görevi biten uydunun yakıtı genellikle tükenmiştir; ayrıca yakıt depoyu düşüşten korumaz.",
       "Depo da diğer parçalarla aynı atmosfer katmanından geçmektedir.",
       "Çizimde depo, parçaların en büyüklerinden biridir; küçük parçalar daha kolay yanar."],
  coz="Atmosfere giren parçalar havayla sürtünme nedeniyle çok ısınır; küçük ve dayanıksız parçalar bu sırada yanıp yok olur. Yakıt depoları gibi büyük ve yüksek sıcaklığa dayanıklı malzemeden yapılmış parçalar ise tamamen yanmadan yere ulaşabilir. Bu nedenle büyük uyduların kontrollü biçimde ıssız okyanus bölgelerine düşürülmesi gerekir. 'En küçük parça olması' çeldiricisi, çizimdeki boyut farkını gözden kaçıran öğrenciyi yakalar.")

t(tip="görüş değerlendirme",kalip="bağlam",z="zor",
  k="\"Uzay araştırmaları yol açtığı problemler nedeniyle ne yapılmalı?\" konulu münazarada öğrenciler şunları söyledi:\nLale: Problemler olduğuna göre uzay araştırmaları tamamen durdurulmalıdır.\nOnur: Problemler çözülene kadar hiçbir ülke yeni uydu fırlatmamalıdır.\nPelin: Uzay araştırmalarının faydaları korunarak problemlere veriye dayalı çözümler üretilmelidir.\n\n**Problem çözme sürecine en uygun görüş hangi öğrenciye aittir?**",
  s=["Pelin","Lale","Onur","Lale ve Onur"],
  cel=[None,"Haberleşme, hava tahmini ve afet takibi gibi faydalar uzay araştırmalarına dayanır; tamamen durdurmak bu faydaları da ortadan kaldırır.",
       "Yeni uydu fırlatılmaması bugünkü hizmetleri aksatır; ayrıca yörüngedeki mevcut çöpler çarpışmayı sürdürebileceği için sorun bu yolla tek başına çözülmez.",
       "İki görüş de problemi çözmek yerine faaliyeti durdurmayı önerir."],
  coz="Problem çözme sürecinde problemin nedenleri belirlenir, veriler toplanır ve faydaları koruyan çözümler geliştirilip değerlendirilir. Pelin'in görüşü bu sürece uygundur. Onur'un görüşü en güçlü çeldiricidir: geçici bir önlem gibi görünse de günlük yaşamın dayandığı uydu hizmetlerini aksatır ve yörüngede zaten bulunan çöpün oluşturduğu tehlikeyi gidermez.")

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

O.append({'tip': 'problemi yapılandırma',
 'z': 'orta',
 'g': 'P36',
 'k': 'Uzay çöpü konulu raporuna veri toplayan Yusuf, bir kurumun yayımladığı çalışan uydu ve çöp sayılarını aynı grafiğe aktardı.',
 'p': [('Grafiğe göre 2020 yılında çöp sayısının çalışan uydu sayısının kaç katı olduğunu hesaplayınız.',
        "2020'de 20 bin çöp ve 5 bin çalışan uydu vardır; çöp sayısı uydu sayısının 4 katıdır.",
        2,
        'Değerleri doğru okuyup oranı hesaplamayan öğrenciye 1 puan verilir.'),
       ('1980-2020 arasında çöp sayısının artışı ile çalışan uydu sayısının artışını karşılaştırınız.',
        'Çalışan uydu sayısı 1 binden 5 bine (4 bin artış), çöp sayısı 4 binden 20 bine (16 bin artış) çıkmıştır; çöp sayısı çok daha hızlı artmıştır.',
        3,
        "Artışları sayıyla vermeden 'çöp daha çok artmış' yazan öğrenciye 1 puan; yalnız bir grubun artışını doğru hesaplayana 2 puan verilir."),
       ("Grafikteki eğilim sürerse 2030'da çalışan uydular için nasıl bir sorun beklenir? Veriye dayanarak tahmin ediniz.",
        "2010-2020 arasında çöp 7 bin arttığına göre 2030'da 27 binin üzerinde çöp beklenir; çöp sayısı arttıkça çalışan uydulara çarpma olasılığı ve kaçınma manevrası "
        'gereksinimi artar.',
        4,
        'Çarpışma riskinin artacağını yazıp tahmini sayıya dayandırmayan öğrenciye 2 puan; yalnız sayısal tahmin yapıp sorunu belirtmeyene 2 puan verilir.')]})

o(tip="problemi yapılandırma",z="zor",g="P35",
  k="Bir haber programında, bir ülkenin kendi eski uydusunu yerden fırlattığı bir füzeyle vurduğu anın çizimi gösterildi.",
  p=[("Çizimdeki olayın uzayda yol açtığı problemi açıklayınız.",
      "Uydu yok olmamış, yüzlerce ya da binlerce küçük parçaya bölünmüştür. Bu parçalar yüksek hızla yörüngede dolanır ve çoğu izlenemeyecek kadar küçüktür.",3,
      "Parçalanmayı yazıp parçaların yörüngede kalmayı sürdürdüğünü belirtmeyen öğrenciye 2 puan verilir."),
     ("Çizimin sağ üst köşesindeki çalışan uydular bu olaydan nasıl etkilenebilir? Yeryüzündeki yaşama olası bir etkisini de yazınız.",
      "Parçalar çalışan uydulara çarparak onları bozabilir ya da yok edebilir. Bu uydular haberleşme, konum ya da hava tahmini uydusuysa yeryüzünde telefon, harita veya hava tahmini hizmetleri aksayabilir.",4,
      "Uydulara etkiyi yazıp yeryüzündeki etkiyi yazmayan öğrenciye 2 puan; yalnız yeryüzü etkisini yazana 2 puan verilir."),
     ("Ülkenin amacına (eski uyduyu ortadan kaldırmak) ulaşmak için daha uygun bir çözüm öneriniz.",
      "Uydu bir temizlik aracıyla ağ ya da robot kol kullanılarak yakalanıp atmosfere çekilebilir ya da uydunun yakıtı varsa kontrollü biçimde atmosfere indirilip okyanusun ıssız bir bölgesine düşürülebilir.",3,
      "Uygun bir yöntemi adlandırıp nasıl uygulanacağını açıklamayan öğrenciye 2 puan verilir.")])

O.append({'tip': 'çözüm tasarlama',
 'z': 'zor',
 'g': 'P37',
 'k': 'Okulun bilim kulübü, uzay araçlarını küçük çöplere karşı koruyan kalkanları modellemek için düzenekte görülen malzemeleri kullanacak.',
 'p': [('"Katmanlar arasındaki boşluk büyüdükçe arkadaki karton daha iyi korunur." hipotezini sınamak için bir deney planı yazınız.',
        'Aynı sayıda folyo katı (ör. 3 kat) farklı aralıklarla (0, 0,5, 1 ve 2 cm) dizilir. Dart her denemede aynı yükseklikten bırakılır. Her düzenekte arkadaki '
        'kartonda delik ya da çukur olup olmadığı ve derinliği ölçülür.',
        5,
        "Boşluğu değiştirip sonucu ölçen ama kat sayısı ve yüksekliğin sabit tutulduğunu belirtmeyen plana 3 puan; yalnız 'farklı aralıklarla dener' yazan öğrenciye 2 "
        'puan verilir.'),
       ('Deneydeki bağımlı değişkeni ve bu değişkenin nasıl ölçüleceğini yazınız.',
        'Arkadaki kartonun gördüğü hasardır; kartonda oluşan çukurun derinliği cetvelle ölçülür ya da delinip delinmediği kaydedilir.',
        2,
        'Bağımlı değişkeni doğru yazıp ölçme yolunu belirtmeyen öğrenciye 1 puan verilir.'),
       ('Model ile gerçek uzay ortamı arasındaki bir farkı yazınız ve bu farkın sonuçları nasıl etkileyebileceğini açıklayınız.',
        'Gerçek çöpler saniyede kilometrelerle ölçülen hızlarda çarpar, düşen dart ise çok daha yavaştır. Bu nedenle modelde katmanlar daha az zarar görür; gerçek '
        'kalkanlar daha dayanıklı ve kalın malzemelerden yapılmalıdır.',
        3,
        'Farkı yazıp sonuçlara etkisini açıklamayan öğrenciye 2 puan verilir.')]})

o(tip="çözüm değerlendirme",z="orta",g="P38",
  k="Bir sınıf, uzay çöpü sorununa yönelik üç öneriyi maliyet, yeni çöp oluşturma riski ve çöpü azaltma düzeyine göre karşılaştırdı.",
  p=[("Tablodaki önerilerden hangisi kesinlikle uygulanmamalıdır? Tablodaki iki bilgiyle gerekçelendiriniz.",
      "Ölü uyduyu füzeyle parçalamak; yeni çöp oluşturma riski çok yüksektir ve çöpü azaltmayıp artırır.",3,
      "Doğru öneriyi seçip tek bilgiyle gerekçelendiren öğrenciye 2 puan; gerekçesiz seçene 1 puan verilir."),
     ("Ağla yakalama ile görev sonu yakıtı önerilerini maliyet ve etkinin ortaya çıkma zamanı bakımından karşılaştırınız.",
      "Ağla yakalama yüksek maliyetlidir ama var olan çöpü hemen azaltır. Görev sonu yakıtı düşük maliyetlidir, etkisi ise gelecekte, yeni uydular görevini bitirdikçe ortaya çıkar.",4,
      "Yalnız maliyet ya da yalnız zaman bakımından doğru karşılaştırma yapan öğrenciye 2 puan verilir."),
     ("Sınırlı bütçesi olan bir ülkeye hangi öneriyi tavsiye edersiniz? Nedenini açıklayınız.",
      "Görev sonu yakıtı önerisi tavsiye edilir; maliyeti düşüktür, yeni çöp riski yoktur ve gelecekte çöp oluşmasını büyük ölçüde önler.",3,
      "Doğru öneriyi seçip yalnız maliyet gerekçesini yazan öğrenciye 2 puan; ağla yakalamayı yüksek etkisi nedeniyle seçip bütçe sınırını tartışan öğrenciye 1 puan verilir.")])

o(tip="veriye dayalı tahmin",z="zor",g="P39",
  k="Bir amatör gök bilimci, aynı gökyüzü bölgesini aynı teleskopla 2015 ve 2024 yıllarında fotoğrafladı. Fotoğrafların altına o yıllarda gökyüzünde gördüğü uyduları da çizdi.",
  p=[("İki fotoğraf arasındaki farkı ve bu farkın nedenini yazınız.",
      "2024 fotoğrafında yıldızların arasında düz, parlak çizgiler vardır, 2015 fotoğrafında yoktur. 2024'te yörüngede çok daha fazla uydu bulunduğu için uyduların yansıttığı Güneş ışığı fotoğrafta iz bırakmıştır.",4,
      "Farkı doğru yazıp nedeni uydulara bağlamayan öğrenciye 2 puan; yalnız 'uydu sayısı artmış' yazan, farkı belirtmeyen öğrenciye 2 puan verilir."),
     ("Uydu sayısı artmaya devam ederse gök bilimcilerin çalışmalarında nasıl bir sorun ortaya çıkar? Tahmininizi yazınız.",
      "Fotoğraflardaki iz sayısı artar; sönük gök cisimlerinin ölçümleri bozulur, bazı fotoğraflar kullanılamaz hâle gelir ve gözlemler tekrarlanmak zorunda kalır.",3,
      "Sorunu belirtip gözlem verisine etkisini açıklamayan öğrenciye 2 puan verilir."),
     ("Bu problemi azaltmak için uydu şirketlerine bir öneri yazınız.",
      "Uyduların Güneş'e bakan yüzeyleri koyu, az yansıtan malzemeyle kaplanabilir ya da ışık yansıtmayı azaltan güneşlikler eklenebilir.",3,
      "Öneriyi yazıp nasıl etki edeceğini açıklamayan öğrenciye 2 puan verilir.")])

O.append({'tip': 'çözüm tasarlama',
 'z': 'orta',
 'g': 'P71',
 'k': '600 km yükseklikte dolanacak bir uydunun mühendisi olan Ahsen, görev sonunda açılacak yelkenin alanını seçecek. Yelken, bu yükseklikteki çok seyrek havanın '
      'uyduyu yavaşlatmasını kolaylaştırıyor. Ahsen, yelken alanına göre uydunun yörüngede kalma süresini gösteren grafikten yararlanıyor.',
 'p': [('Yelkenin alanı ile yörüngede kalma süresi arasındaki ilişkiyi grafikteki iki değeri kullanarak açıklayınız.',
        "Yelkenin alanı büyüdükçe uydu yörüngede daha kısa süre kalır: yelkensiz 25 yıl, 5 m²'de 10 yıl, 10 m²'de 5 yıl, 20 m²'de 3 yıl.",
        3,
        'İlişkiyi doğru yazıp yalnız bir değer veren cevap 2 puan; değer vermeden "süre azalır" yazan cevap 1 puan alır.'),
       ("Kurallar uydunun en geç 5 yılda yörüngeden çıkmasını istemektedir. Ahsen'in seçmesi gereken en küçük yelkeni, 20 m²'lik yelkeni seçmemesi için bir nedenle "
        'birlikte yazınız.',
        "En küçük uygun yelken 10 m²'dir. Daha büyük yelken uydunun kütlesini ve kapladığı yeri artırır, fırlatmada daha çok yakıt gerektirir; kazancı ise yalnız 2 "
        'yıldır.',
        3,
        '10 m² değerini bulmak 1 puan, büyük yelkenin kütle, yer ya da yakıt sakıncasını yazmak 2 puandır.'),
       ('Ahsen\'in arkadaşı, "Aynı yelken 1200 km yükseklikteki uyduyu da 5 yılda indirir." diyor. Bu görüşün doğru olup olmadığını gerekçesiyle değerlendiriniz.',
        "Görüş doğru değildir. Yelken havanın yavaşlatma etkisiyle çalışır; 1200 km'de hava 600 km'dekinden çok daha seyrektir. Uydu çok daha uzun süre yörüngede kalır, "
        'orada yakıtla indirme gibi başka bir yol gerekir.',
        4,
        'Görüşün yanlış olduğunu yazıp havanın seyrekleştiğini belirtmeyen cevap 1 puan; havanın seyrekleştiğini yazıp yelkenin çalışmasıyla ilişkilendirmeyen cevap 2 '
        'puan; ilişkiyi eksiksiz kurup sürenin uzayacağını söylemeyen cevap 3 puan alır.')]})

o(tip="çözüm değerlendirme",z="orta",g="P41",
  k="Görevini tamamlayan bir uzay istasyonu, yakıtı kullanılarak kontrollü biçimde Dünya'ya düşürüldü. Parçalar, haritada işaretlenen okyanus bölgesinde, araştırma gemisinin çok uzağında suya düştü.",
  p=[("İstasyonun bu bölgeye düşürülmesinin nedenini açıklayınız.",
      "Bu bölge karaya ve yerleşim yerlerine en uzak okyanus bölgesidir; yanmayan büyük parçalar düştüğünde insanlara ve yapılara zarar verme olasılığı en azdır.",3,
      "Yalnız 'okyanus olduğu için' yazan, karaya uzaklığı belirtmeyen öğrenciye 1 puan verilir."),
     ("Kontrollü düşürme ile kontrolsüz düşüşü can güvenliği bakımından karşılaştırınız.",
      "Kontrollü düşürmede düşüş yeri ve zamanı önceden seçilir, bölge boşaltılır; kontrolsüz düşüşte parçaların nereye düşeceği bilinmez ve yerleşim yerlerine düşebilir.",4,
      "Yalnız kontrollü düşürmeyi açıklayıp karşılaştırma yapmayan öğrenciye 2 puan verilir."),
     ("Bu çözümün bir sakıncasını yazınız.",
      "Örneğin: Parçalar okyanusta kirliliğe yol açabilir; düşürme için yakıt ayrılması gerekir ve yakıtı biten araçlara uygulanamaz.",3,
      "Sakıncayı yazıp gerekçelendirmeyen öğrenciye 2 puan verilir.")])

O.append({'tip': 'veriye dayalı tahmin',
 'z': 'kolay',
 'g': 'P42',
 'k': 'Bir uydu şirketinin beş yılda yaptığı yıllık fırlatma sayıları sütun grafiğinde verilmiştir. Şirketin uyduları görev sonunda yörüngeden çıkarılmamaktadır.',
 'p': [('Grafikteki değerleri kullanarak şirketin 2020-2024 arasında yaptığı toplam fırlatma sayısını hesaplayınız.',
        '2 + 5 + 9 + 14 + 20 = 50 fırlatma.',
        2,
        'Toplamayı doğru kurup tek bir işlem hatası yapan öğrenciye 1 puan verilir.'),
       ('Fırlatma sayısındaki artış sürerse 2025 yılı için bir tahmin yapınız ve tahmininizi grafikteki değerlerle gerekçelendiriniz.',
        "Yıllık artışlar 3, 4, 5, 6 biçimindedir; bir sonraki artışın 7 olması beklenir. 2025'te yaklaşık 27 fırlatma tahmin edilir.",
        4,
        'Artış eğilimini fark edip yaklaşık bir değer (25-30 arası) veren, ancak artış farklarını göstermeyen öğrenciye 2 puan verilir.'),
       ('Uydular görev sonunda yörüngeden çıkarılmazsa bu artışın uzun vadede yol açacağı problemi yazınız.',
        'Görevi biten uydular yörüngede çöpe dönüşür; yörüngeler kalabalıklaşır ve çarpışma riski artar.',
        3,
        "Yalnız 'çöp artar' yazıp çarpışma riskine ya da yörünge kalabalığına değinmeyen öğrenciye 2 puan verilir.")]})

O.append({'tip': 'çözüm tasarlama',
 'z': 'zor',
 'g': 'P43',
 'k': 'Uzay istasyonunun görev merkezinde mühendisler, istasyonun yörüngesini kesecek bir çöp parçasını ekranda izliyor. Parçanın istasyona yaklaşmasına birkaç saat '
      'var.',
 'p': [('Mühendislerin bu durumda istasyonu korumak için yapabilecekleri iki şeyi yazınız.',
        'İstasyonun motorlarını çalıştırıp yörüngesini biraz değiştirerek (kaçınma manevrası) parçanın yolundan çekilebilirler; zaman yetmezse astronotları güvenli '
        'bölmeye ya da dönüş aracına alabilirler.',
        4,
        'İki önlemden birini doğru yazan öğrenciye 2 puan verilir.'),
       ('Kaçınma manevrasının bir maliyetini yazarak neden her uyarıda manevra yapılmadığını açıklayınız.',
        'Her manevra yakıt harcar; istasyonun yakıtı sınırlıdır ve ikmal gerektirir. Bu yüzden yalnız çarpışma olasılığı belirli bir sınırın üstündeyse manevra yapılır.',
        3,
        'Yakıtı yazıp sınırlı olmasıyla ilişkilendirmeyen öğrenciye 2 puan verilir.'),
       ('Bu tür tehlikelerin gelecekte azalması için uzun vadeli bir çözüm öneriniz.',
        'Büyük ölü uyduların toplanması, yeni uydulara görev sonu kuralı getirilmesi ve izleme sistemlerinin geliştirilmesi gibi.',
        3,
        'Bir çözüm yazıp tehlikeyi nasıl azaltacağını açıklamayan öğrenciye 2 puan verilir.')]})

O.append({'tip': 'bakış açısı geliştirme',
 'z': 'orta',
 'g': 'P72',
 'k': 'Bir radyo programında, binlerce uydudan oluşan yeni bir internet uydusu ağının yörüngeye yerleştirilmesi tartışıldı. Programa katılan üç kişinin sözleri tabloda '
      'verilmiştir.',
 'p': [('Uydu sayısının artmasından olumsuz etkilenen iki kişiyi, yaşadıkları problemle birlikte yazınız.',
        'Gök bilimci: Fotoğraflardaki uydu izleri verileri bozuyor, gözlem yineleniyor. İstasyon görevlisi: Parçalardan kaçınmak için manevra yapılıyor, yakıt '
        'harcanıyor.',
        3,
        'Yalnız bir kişiyi problemiyle yazan cevap 2 puan; iki kişiyi problemlerini yazmadan belirten cevap 1 puan alır.'),
       ('Bir dinleyici, "Öyleyse bütün internet uyduları kaldırılsın." diyor. Bu öneriyi köy öğretmeninin sözlerini kullanarak değerlendiriniz.',
        'Öneri uygun değildir. Kablo ulaşmayan köylerde öğrenciler derslere bu uydularla bağlanmaktadır; uydular kaldırılırsa eğitim aksar. Yarar korunurken problemler '
        'azaltılmalıdır.',
        3,
        'Öneriye karşı çıkıp öğretmenin sözünden kanıt göstermeyen cevap 1 puan; kanıtı yazıp öneri hakkında yargıya varmayan cevap 2 puan alır.'),
       ('Üç kişinin de gereksinimini gözeten iki önlem önererek her önlemin kime yarar sağladığını açıklayınız.',
        'Örneğin: Uyduların az yansıtan malzemeyle kaplanması gök bilimcinin fotoğraflarındaki izleri azaltır. Görevi biten uyduların yörüngeden çıkarılması istasyonun '
        'manevra gereksinimini azaltır. İki önlemde de internet hizmeti sürdüğü için öğretmenin öğrencileri derslerine devam eder.',
        4,
        'Her önlem 1 puan, önlemin kime nasıl yarar sağladığını açıklamak 1 puandır. İnternet hizmetini kesen bir önlem puan almaz.')]})

O.append({'tip': 'çözüm tasarlama',
 'z': 'orta',
 'k': 'Bir temizlik aracı 12 birim yakıtla fırlatılacak ve ölü cisimleri toplayacaktır. K: 800 km yükseklikte, 8 ton kütleli, toplanması 3 birim yakıt ister. L: 800 km '
      'yükseklikte, 3 ton kütleli, toplanması 5 birim yakıt ister. M: 350 km yükseklikte, 9 ton kütleli, toplanması 10 birim yakıt ister ve parçaları yaklaşık bir yıl '
      'içinde kendiliğinden atmosfere girecektir.',
 'p': [('Aracın yakıtıyla toplayabileceği iki cismi hesaplayarak belirleyiniz.',
        'K ve L toplanabilir: 3 + 5 = 8 birim. K ve M 13 birim, L ve M 15 birim gerektirir; ikisi de 12 birimi aşar.',
        2,
        "K ve L'yi yazıp yakıt toplamını göstermeyen cevap 1 puan alır."),
       ('Bir mühendis, "En büyük cisim M olduğu için önce M toplanmalı." diyor. Bu görüşü yörünge yüksekliği ve yakıt bakımından değerlendiriniz.',
        "Görüş uygun değildir. M alçak yörüngededir, yaklaşık bir yılda kendiliğinden atmosfere girer; K ve L ise 800 km'de yüzlerce yıl kalır ve çarpışma tehlikesi "
        'oluşturur. M için 10 birim harcanırsa kalan 2 birimle başka cisim toplanamaz.',
        5,
        'Yalnız yükseklik gerekçesini kuran cevap 3 puan; yalnız yakıt gerekçesini kuran cevap 2 puan; gerekçesiz "yanlıştır" yazan cevap 1 puan alır.'),
       ("M'nin denetimsiz düşmesine izin verilirse yeryüzünde doğabilecek problemi ve bu problemi azaltacak bir önlemi yazınız.",
        '9 tonluk cismin dayanıklı parçaları tam yanmadan yerleşim yerlerine düşebilir. Düşüş izlenip halk uyarılmalı ya da cisim ıssız bir okyanus bölgesine '
        'yönlendirilmelidir.',
        3,
        'Problemi yazıp önlem önermeyen cevap 2 puan; yalnız önlem yazan cevap 1 puan alır.')]})

O.append({'tip': 'problemi özetleme',
 'z': 'kolay',
 'k': 'Bir gazete haberi: "Dağıtım şirketinin 40 uydusundan 12\'si artık çalışmıyor, ama hepsi yörüngede. Geçen ay bu uydulardan biri başka bir uydunun 200 metre '
      "yakınından geçti. Aynı hafta, fırlatılan bir roketin yakıt deposu bir köyün yakınındaki tarlaya düştü. Kasabadaki gözlemevi ise son 100 fotoğrafından 30'unu uydu "
      'izleri yüzünden kullanamadı."',
 'p': [('Haberde sözü edilen, uzayda yaşanan problemi sayısal bir kanıtla yazınız.',
        "Görevi biten uyduların yörüngede kalması çarpışma tehlikesi yaratmaktadır; 40 uydunun 12'si çalışmıyor ve biri başka bir uyduya 200 m kadar yaklaşmıştır.",
        2,
        'Problemi haberdeki bir sayıyla desteklemeyen cevap 1 puan alır.'),
       ('Haberde sözü edilen, yeryüzünde yaşanan iki problemi yazınız.',
        "Roketin yakıt deposunun köyün yakınına düşmesi (can ve mal güvenliği) ve gözlemevinin 100 fotoğrafından 30'unun uydu izleri yüzünden kullanılamaması.",
        2,
        'Problemlerden yalnız birini yazan cevap 1 puan alır.'),
       ('Haberi, problemlerin ortak nedenini ve sonuçlarını içeren iki cümleyle özetleyiniz.',
        'Örneğin: "Görevi biten uydu ve roket parçalarının denetlenmemesi, yörüngede çarpışma tehlikesi oluşturuyor. Aynı araçlar yeryüzünde de düşen parçalarla '
        'köylüleri, uydu izleriyle gözlemevini olumsuz etkiliyor."',
        4,
        'Nedeni ve yalnız bir sonucu içeren özet 3 puan; nedeni belirtmeden sonuçları sıralayan özet 2 puan; haberdeki cümleleri aynen kopyalayan cevap 1 puan alır.')]})

O.append({'tip': 'önermeli akıl yürütme',
 'z': 'zor',
 'k': 'Bir tartışmada şu iki önerme kabul edildi:\n'
      '1. Bir yükseklikteki çöp sayısı belirli bir sınırı aşarsa çarpışmalar zincirleme olarak birbirini izler.\n'
      '2. Zincirleme çarpışmalar başlarsa o yükseklikteki yörünge uzun süre kullanılamaz hâle gelir.',
 'p': [('Bu iki önermeden çıkarılabilecek sonucu tek cümleyle yazınız.',
        'Bir yükseklikteki çöp sayısı belirli bir sınırı aşarsa o yükseklikteki yörünge uzun süre kullanılamaz hâle gelir.',
        3,
        'Sonucu yalnız önermelerden birini tekrar ederek yazan öğrenciye 1 puan verilir.'),
       ('Bir öğrenci, "Bir yörünge kullanılamaz hâle geldiyse orada kesinlikle zincirleme çarpışma olmuştur." diyor. Bu çıkarımın geçerli olup olmadığını gerekçesiyle '
        'değerlendiriniz.',
        'Geçerli değildir. Önermeler zincirleme çarpışmanın yörüngeyi kullanılamaz hâle getireceğini söyler, ancak yörüngenin başka nedenlerle de (ör. aşırı kalabalık, '
        'çok sayıda ölü uydu) kullanılamaz hâle gelebileceğini dışlamaz.',
        4,
        "'Geçerli değil' deyip gerekçe yazmayan öğrenciye 1 puan; gerekçeyi kısmen (yalnız 'başka nedenler olabilir') yazana 2 puan verilir."),
       ('Önermelere dayanarak zincirleme çarpışmayı önlemeye yönelik bir çözüm öneriniz.',
        'Çöp sayısını sınırın altında tutmak gerekir: büyük ölü uydular toplanmalı ve yeni uydular görev sonunda yörüngeden çıkarılmalıdır.',
        3,
        'Bir çözüm yazıp sınırın altında tutma amacıyla ilişkilendirmeyen öğrenciye 2 puan verilir.')]})

o(tip="çözüm değerlendirme",z="orta",
  k="Belediye meclisinde \"Okulumuzun yakınına bir roket fırlatma alanı kurulsun mu?\" konusu tartışılıyor. Bir öğrenci grubu bu öneriyi değerlendiren bir rapor hazırlayacak.",
  p=[("Fırlatma alanının yakınındaki yerleşim yerleri için yol açabileceği iki problemi yazınız.",
      "Fırlatma sırasında oluşan yüksek ses ve titreşim; yakıt atıklarının havayı ve toprağı kirletmesi; kopan kademelerin ya da başarısız fırlatmalarda parçaların yerleşim yerlerine düşme tehlikesi.",4,
      "Bir problemi doğru yazan öğrenciye 2 puan verilir."),
     ("Fırlatma alanlarının genellikle nerelere kurulduğunu ve nedenini açıklayınız.",
      "Genellikle deniz kıyısına ve yerleşim yerlerinden uzak yerlere kurulur; böylece kopan kademeler denize düşer ve insanlar tehlikeden uzak tutulur.",3,
      "Yeri doğru yazıp nedenini açıklamayan öğrenciye 1 puan verilir."),
     ("Grubunuz bu öneriye ilişkin nasıl bir karar verir? Kararınızı bir gerekçeyle yazınız.",
      "Örneğin: Öneri kabul edilmemelidir; çünkü okul ve yerleşim yerine yakın bir fırlatma alanı, düşebilecek parçalar ve gürültü nedeniyle öğrencilerin güvenliğini tehlikeye atar.",3,
      "Karar verip gerekçeyi problemlerle ilişkilendirmeyen öğrenciye 1 puan verilir; karşı karar verip güvenlik önlemleri öneren tutarlı gerekçeye tam puan verilir.")])

O.append({'tip': 'çözüm tasarlama',
 'z': 'zor',
 'g': 'P47',
 'k': 'Gözlemevlerindeki fotoğraflarda uydu izlerinin azaltılması için uyduların yüzeyini koyu renkle kaplamak öneriliyor. Oya, bu öneriyi sınamak için düzenekteki '
      'malzemelerle bir model deney hazırlıyor.',
 'p': [("Oya'nın deneyindeki bağımsız ve bağımlı değişkenleri yazınız.",
        'Bağımsız değişken: topun yüzey kaplaması (parlak folyo ya da mat siyah kâğıt). Bağımlı değişken: topun fotoğrafta görünen parlaklığı (yansıttığı ışık).',
        3,
        'Değişkenlerden yalnız birini doğru yazan öğrenciye 1 puan; adlandırmayı ters yapan öğrenciye 2 puan verilir.'),
       ('Deneyde sabit tutulması gereken iki değişkeni yazınız ve deneyin nasıl yapılacağını kısaca açıklayınız.',
        'Fenerin parlaklığı, fenerin toplara uzaklığı, topların büyüklüğü ve kameranın konumu sabit tutulur (düzenekte siyah top fenere daha uzaktır, eşit uzaklığa getirilmelidir). Oda karartılır, fener yakılır ve iki top aynı fotoğrafta çekilir; '
        'fotoğraftaki parlaklıkları karşılaştırılır.',
        4,
        'İki sabit değişkeni doğru yazıp deney adımlarını yazmayan öğrenciye 2 puan; adımları yazıp yalnız bir sabit değişken belirten öğrenciye 3 puan verilir.'),
       ('Siyah top fotoğrafta çok daha sönük görünürse bu sonucun uydu izleri problemi için ne anlama geldiğini, modelin bir sınırlılığıyla birlikte yazınız.',
        'Koyu kaplamalı uydular daha az ışık yansıtacağı için fotoğraflarda daha sönük iz bırakır; öneri desteklenir. Sınırlılık: Gerçek uydular çok uzaktadır ve '
        'hareket eder; ayrıca koyu kaplama uydunun ısınmasını değiştirebilir, model bunu göstermez.',
        3,
        'Yorumu doğru yapıp sınırlılık yazmayan öğrenciye 2 puan verilir.')]})
