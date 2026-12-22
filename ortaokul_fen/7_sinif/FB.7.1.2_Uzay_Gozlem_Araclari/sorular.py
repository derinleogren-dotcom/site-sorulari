KOD="FB.7.1.2"; AD="Uzay gözlem araçları ile ilgili bilimsel model oluşturabilme"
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

# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",**kw):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3,**kw)
def _ok(ax,a,b,et=None,fs=8,c="#444",dy=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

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
    """Harfli/numaralı kartlar ızgarası; metin: ['K. ...', ...]"""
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
            ax.text(c+.08,2-r+.88,str(i+1),fontsize=9,weight="bold",va="top",
                    bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
            ax.text(c+.5,2-r+.42,textwrap.fill(t,w),ha="center",va="center",fontsize=8.8)
    return (f,gen)

def venn(sol,orta,sag,b1,b2,gen=(5.8,3.7)):
    def f(ax):
        ax.set_xlim(-3.7,3.7); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.95,0),1.95,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((.95,0),1.95,fc="#ffe0b2",ec="#e65100",alpha=.55,lw=1.5))
        ax.text(-1.7,2.15,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.15,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L in ((-1.95,sol),(0,orta),(1.95,sag)):
            for i,t in enumerate(L): ax.text(xs,.85-.6*i,t,ha="center",va="center",fontsize=8.3)
    return (f,gen)

# ---- bu kazanıma özgü şemalar
def aynali_isin(eksik=None):
    """Aynalı teleskopta ışın yolu: K çukur ayna, L düz ayna, M göz merceği."""
    def f(ax):
        ax.set_xlim(-.3,10.4); ax.set_ylim(-2.4,3.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Rectangle((1.2,-1.6),8.0,3.2,fc="#eceff1",ec="none"))
        for yb in (-1.6,1.6): ax.plot([1.2,9.2],[yb,yb],c="#37474f",lw=1.6)
        ax.plot([9.2,9.2],[-1.6,1.6],c="#37474f",lw=1.6)
        yy=np.linspace(-1.45,1.45,40); ax.plot(9.0-.12*(yy/1.45)**2*1.6,yy,c="#37474f",lw=4.5)
        for y0 in (1.1,-1.1):
            ax.annotate("",(1.6,y0),(.0,y0),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=1.6))
            ax.plot([1.6,8.85],[y0,y0],c="#f9a825",lw=1.4)
            if eksik!="L":
                ax.plot([8.85,3.3],[y0,0.0+y0*.05],c="#f9a825",lw=1.4)
            else:
                ax.plot([8.85,1.2],[y0,-y0*1.05],c="#f9a825",lw=1.4)
        if eksik!="L":
            ax.plot([2.9,3.7],[-.4,.4],c="#37474f",lw=4)
            ax.annotate("",(3.3,2.3),(3.3,0),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=1.6))
        ax.add_patch(mp.Rectangle((2.95,1.6),.7,.6,fc="#cfd8dc",ec="#37474f",lw=1.2))
        ax.add_patch(mp.Ellipse((3.3,2.25),.75,.22,fc="#81d4fa",ec="#01579b",lw=1.2))
        ax.text(-.1,1.55,"Gök cisminden\ngelen ışık",fontsize=8.5,va="bottom")
        for t,(x,y),(tx,ty) in (("K",(9.0,-1.2),(9.9,-2.1)),("L",(3.5,.25),(5.0,-.9)) if eksik!="L" else ("",(0,0),(0,0)),("M",(3.65,2.25),(4.8,2.9))):
            if t: ax.annotate(t,(x,y),(tx,ty),fontsize=12,weight="bold",ha="center",va="center",arrowprops=dict(arrowstyle="-",lw=1))
        ax.text(3.3,3.05,"Göz",fontsize=9,ha="center")
    return (f,(5.6,3.3))

def uydu_anten():
    def f(ax):
        bos(ax,(-2.6,2.6),(-2.4,2.4)); dunya(ax,0,0,.6)
        t=np.linspace(0,2*np.pi,200); ax.plot(1.7*np.cos(t),1.7*np.sin(t),"--",c="#999",lw=1)
        yon={1:np.pi/2+np.pi, 2:0, 3:np.pi/2+np.pi, 4:np.pi/2}   # anten doğrultusu
        konum={1:np.pi/2, 2:0, 3:np.pi, 4:-np.pi/2}
        # 1: Dünya'ya bakar (aşağı); 2: yörüngeye teğet (sağa değil yukarı); 3: dışa; 4: teğet
        anten={1:-np.pi/2, 2:np.pi/4, 3:np.pi, 4:-3*np.pi/4}
        for k in (1,2,3,4):
            a=konum[k]; x,y=1.7*np.cos(a),1.7*np.sin(a)
            ax.add_patch(mp.Rectangle((x-.13,y-.13),.26,.26,fc="#cfd8dc",ec="k",lw=.9,zorder=5))
            dx,dy=np.cos(a+np.pi/2),np.sin(a+np.pi/2)
            for s in (-1,1): ax.add_patch(mp.Polygon([(x+s*dx*.15-dy*.07,y+s*dy*.15+dx*.07),(x+s*dx*.55-dy*.07,y+s*dy*.55+dx*.07),
                                                      (x+s*dx*.55+dy*.07,y+s*dy*.55-dx*.07),(x+s*dx*.15+dy*.07,y+s*dy*.15-dx*.07)],fc="#3f6fb5",ec="k",lw=.6,zorder=5))
            b=anten[k]; ux,uy=np.cos(b),np.sin(b)
            ax.plot([x+ux*.13,x+ux*.36],[y+uy*.13,y+uy*.36],c="k",lw=1.4,zorder=6)
            ax.add_patch(mp.Wedge((x+ux*.42,y+uy*.42),.16,np.degrees(b)-70,np.degrees(b)+70,fc="#ffcc80",ec="k",lw=.8,zorder=6))
            ax.text(x+np.cos(a)*.75+(.0)+(-.45 if k==1 else 0),y+np.sin(a)*.75+(-.0),str(k),fontsize=12,weight="bold",ha="center",va="center",
                    bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
        ax.text(0,-.85,"Dünya",ha="center",fontsize=9)
        ax.add_patch(mp.Wedge((-2.15,2.05),.16,-70,70,fc="#ffcc80",ec="k",lw=.8)); ax.text(-1.9,2.05,"= çanak anten",fontsize=8.5,va="center")
    return (f,(4.2,4.0))

def kalkan_panelleri():
    """Güneş kalkanı yerleşimi: 4 maket (üstten görünüm)."""
    def f(ax):
        ax.set_xlim(0,12.4); ax.set_ylim(-.9,3.0); ax.set_aspect("equal"); ax.axis("off")
        duz=[("G","K","A"),("G","A","K"),("A","G","K"),("G","A",None)]
        for i,d in enumerate(duz):
            x0=i*3.15
            ax.add_patch(mp.Rectangle((x0,-.45),2.9,2.75,fc="none",ec="#9e9e9e",lw=1))
            xs=[x0+.45,x0+1.45,x0+2.4]
            for k,o in enumerate(d):
                if o is None: continue
                x=xs[k]
                if o=="G": ax.add_patch(mp.Circle((x,1.0),.32,fc="#ffd54f",ec="#f57f17",lw=1.2))
                if o=="K":
                    for j in range(5): ax.plot([x-.12+j*.06,x-.12+j*.06],[.15,1.85],c="#8e24aa",lw=1.6)
                if o=="A":
                    yy=np.linspace(.45,1.55,20); ax.plot(x+.12*((yy-1)/.55)**2*2-.05,yy,c="#b8860b",lw=4)
            ax.text(x0+1.45,-.72,f"{i+1}. maket",ha="center",fontsize=9.5,weight="bold")
        ax.add_patch(mp.Circle((.35,2.7),.12,fc="#ffd54f",ec="#f57f17")); ax.text(.55,2.7,"Güneş",fontsize=9,va="center")
        for j in range(4): ax.plot([3.0+j*.05,3.0+j*.05],[2.58,2.82],c="#8e24aa",lw=1.4)
        ax.text(3.3,2.7,"Güneş kalkanı",fontsize=9,va="center")
        ax.plot([6.6,6.6],[2.58,2.82],c="#b8860b",lw=4); ax.text(6.8,2.7,"Ana ayna",fontsize=9,va="center")
    return (f,(6.4,2.4))

def roket_kesit():
    from matplotlib.patches import RegularPolygon
    def f(ax):
        ax.set_xlim(-4.4,9.0); ax.set_ylim(-1.5,7.0); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Rectangle((-4.0,0),5.0,4.2,fc="#eceff1",ec="#37474f",lw=1.6))
        ax.add_patch(mp.Polygon([(-4.0,4.2),(-1.5,6.4),(1.0,4.2)],fc="#eceff1",ec="#37474f",lw=1.6))
        ax.annotate("",(1.0,-.45),(-4.0,-.45),arrowprops=dict(arrowstyle="<->",lw=1.2))
        ax.text(-1.5,-.95,"5 m",ha="center",fontsize=10)
        ax.text(-1.5,2.1,"Roketin\nyük bölmesi\n(kesit)",ha="center",va="center",fontsize=9)
        r=1.3; cx=5.25; cy=3.1
        for (q,t) in [(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]:
            x=cx+r*1.5*q; y=cy+r*np.sqrt(3)*(t+q/2)
            ax.add_patch(RegularPolygon((x,y),6,radius=r*.97,orientation=np.pi/6,fc="#ffd54f",ec="#8d6e00",lw=1))
        ax.annotate("",(cx+2.5*r,-.45),(cx-2.5*r,-.45),arrowprops=dict(arrowstyle="<->",lw=1.2))
        ax.text(cx,-.95,"6,5 m",ha="center",fontsize=10)
        ax.text(cx,6.75,"Planlanan ana ayna (önden)",ha="center",fontsize=9)
        ax.text(-4.3,6.75,"İki çizim aynı ölçektedir.",fontsize=8.5,color="#555")
    return (f,(5.8,3.8))

def gozlemevi_harita():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6.4); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
        ax.set_facecolor("#f1f8e9")
        for r,a in ((2.4,.10),(1.6,.18),(.9,.30)): ax.add_patch(mp.Circle((2.2,3.2),r,fc="#ffb300",ec="none",alpha=a))
        ax.add_patch(mp.Rectangle((1.8,2.8),.8,.8,fc="#757575",ec="k")); ax.text(2.2,2.55,"Şehir",ha="center",va="top",fontsize=9,weight="bold")
        def dag(x,y,s,c="#a1887f"): ax.add_patch(mp.Polygon([(x-s,y),(x,y+s*1.2),(x+s,y)],fc=c,ec="#5d4037",lw=1))
        P={"K":(3.3,3.9,.45,"300 m"),"L":(7.8,4.6,.8,"2500 m"),"M":(4.0,1.4,.8,"2400 m"),"N":(8.3,1.1,.5,"1100 m")}
        for k,(x,y,s,h) in P.items():
            dag(x,y-.3,s); ax.text(x,y+s*1.2-.15,k,fontsize=12,weight="bold",ha="center",va="bottom")
            ax.text(x,y-.45,h,fontsize=8.5,ha="center",va="top")
        ax.add_patch(mp.Rectangle((6.2,.2),1.2,.6,fc="#90caf9",ec="#1565c0")); ax.text(6.8,.5,"Göl",ha="center",va="center",fontsize=8)
        ax.text(9.35,.5,"Sık\nsis",fontsize=8,ha="center",va="center",style="italic",color="#1565c0")
        ax.plot([.3,2.3],[.35,.35],c="k",lw=2); ax.text(1.3,.5,"10 km",ha="center",fontsize=8)
        ax.add_patch(mp.Circle((.6,5.8),.18,fc="#ffb300",alpha=.4,ec="none")); ax.text(.9,5.8,"Şehir ışığının yayıldığı alan",fontsize=8,va="center")
    return (f,(5.2,3.4))

# ---------------------------------------------------------------- kodla çizilen veri görselleri
CIZ={
 "P02":tablo(["Modeldeki malzeme","Temsil ettiği parça","Melis'in yazdığı görev"],
             [["Folyo kaplı karton","Güneş paneli","Elektrik enerjisi sağlar."],["Pipet ve ataş","Anten","Dünya ile haberleşir."],
              ["Kibrit kutusu","Gövde","Aletleri taşır ve korur."],["Oyuncak tekerlek","Tekerlek","Uyduyu yörüngede ilerletir."]],gen=(6.2,2.3)),
 "P03":cizgi([5,10,15,20],[[40,160,360,640]],["Görülen yıldız sayısı"],"Ayna çapı (cm)","Aynı bölgede görülen yıldız sayısı",stil=("-o",)),
 "P07":kartlar(["K. Malzeme seçip ilk gezici modelini yapmak","L. Gezici aracın Ay'daki görevini kaynaklardan araştırmak",
                "M. Modeli kumlu bir tepside denemek","N. Deneme sonucuna göre tekerlekleri değiştirmek"],gen=(6.4,2.2)),
 "P08":tablo(["Özellik","Hubble","James Webb"],
             [["Ana ayna çapı","2,4 m","6,5 m"],["Dünya'ya uzaklık","Yaklaşık 540 km","Yaklaşık 1,5 milyon km"],
              ["Ağırlıklı gözlediği ışık","Görünür ışık","Kızılötesi ışık"],["Astronotlarca onarım","5 kez yapıldı","Uzaklık nedeniyle yapılamaz"]],gen=(6.0,2.3)),
 "P10":aynali_isin(),
 "P11":tablo(["Deneme","Borunun iç yüzeyi","Kullanılan aynalar","Ortalama netlik puanı (1-5)"],
             [["1","Parlak beyaz","Aynı aynalar","2,1"],["2","Mat gri","Aynı aynalar","3,0"],["3","Mat siyah","Aynı aynalar","4,4"]],gen=(6.4,1.8)),
 "P13":uydu_anten(),
 "P14":cizgi([0,20,40,60,80,100],[[140,118,96,135,112,90]],["Panellerin ürettiği güç"],"Görev günü","Güç (W)",stil=("-o",)),
 "P15":tablo(["Düzenek","Şemsiyenin iç yüzeyi","Termometrenin yeri","5 dakikadaki sıcaklık artışı"],
             [["1","Folyo kaplı","Şemsiyenin odağında","9 °C"],["2","Folyo kaplı","Şemsiyenin kenarında","2 °C"],
              ["3","Kaplamasız kumaş","Şemsiyenin odağında","1 °C"]],gen=(6.6,1.8)),
 "P16":roket_kesit(),
 "P17":kalkan_panelleri(),
 "P19":cizgi([0,1,2,3,4],[[42,30,17,8,3]],["Görülen yıldız"],"Odadaki lambanın parlaklık kademesi","Görülen fosforlu yıldız sayısı",stil=("-s",)),
 "P21":grid9(["Çanak anten","Objektif büyüteç","Güneş paneli","Göz merceği","Tırtıklı tekerlek","Kamera",
              "Robot kol","Çukur ayna","İtici motor"]),
 "P22":agac(["Aynalı teleskopta ışığı toplayan parça çukur aynadır.","Model, gerçek aracın her özelliğini aynen göstermelidir.",
             "Yeni bir kanıt modelin yenilenmesini gerektirebilir.","Uydu modelinde tekerlek olmalıdır.",
             "Modeller deneme yapmaya yaramaz.","Gezici araç modeli Ay yüzeyindeki görevlere göre tasarlanır.","Dürbün tek gözle bakılan bir araçtır."]),
 "P23":tablo(["Borunun boyu","Uzaktaki tabelanın görüntüsü"],
             [["20 cm","Bulanık, harfler seçilemiyor"],["30 cm","Biraz bulanık"],["40 cm","Net, harfler okunuyor"],["50 cm","Bulanık"]],gen=(5.0,2.2)),
 "P28":cizgi([0,3,6,9,12,15,18,21,24,27],[[-150,40,105,120,100,30,-130,-170,-175,-160]],["Yüzey sıcaklığı"],"Gün","Ay yüzeyi sıcaklığı (°C)",stil=("-o",)),
 "P44":tablo(["No","İfade","Defne'nin işareti"],
             [["1","Yer teleskopları bulutlu havada gözlem yapamaz.","D"],["2","Dürbün tek borulu bir araçtır.","D"],
              ["3","Gezici araçlar yüzeyden örnek toplayabilir.","D"],["4","Uzay teleskoplarına ışık kirliliği etki etmez.","Y"],
              ["5","Yapay uydular enerjiyi Güneş panellerinden sağlar.","D"]],gen=(6.0,2.5)),
 "P32":tablo(["Tekerlek türü","Düz zemin (cm)","Kumlu zemin (cm)","Taşlı zemin (cm)"],
             [["İnce, düz plastik","120","25","40"],["Geniş, düz plastik","115","70","55"],["Geniş, tırtıklı lastik","110","95","90"]],gen=(6.4,1.9)),
 "P34":cizgi([0,15,30,45,60,75,90],[[0.2,0.6,1.1,1.5,1.8,2.0,2.1]],["Panelin gerilimi"],"Işık ile panel yüzeyi arasındaki açı (derece)","Gerilim (V)",stil=("-o",)),
 "P36":gozlemevi_harita(),
 "P40":tablo(["Kanıt kartı","Bilgi"],
             [["1","Gözlem uydularının kamerası Dünya yüzeyine bakar."],["2","Uydular yıllarca çalışır, piller tek başına yetmez."],
              ["3","Uydu ile yer istasyonu arasında veri, anten aracılığıyla aktarılır."],["4","Uzayda Güneş'e bakan yüzey çok ısınır, gölgedeki yüzey çok soğur."]],gen=(6.4,2.3)),
 }

# ---------------------------------------------------------------- Gemini istemleri
_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed outside the object with a thin dark-grey leader line whose end touches the indicated part; use each symbol only once."
GEM={
 "P01":("Single scene, side view, on a plain classroom table: a student-made refracting telescope model. A long brown cardboard tube lies horizontally on a small wooden tripod. At the RIGHT end of the tube (the end pointing toward the sky) a LARGE round magnifying-glass lens (about the same diameter as the tube) is taped into the opening. At the LEFT end a much SMALLER magnifying lens is fixed in a short narrower cardboard sleeve where the eye would look. No person. "+_ISARET+" Place a star pointing at the large lens at the right end, a triangle pointing at the small lens at the left end, a circle pointing at the middle of the cardboard tube, and a square pointing at one leg of the tripod. No text, letters or numbers.",[]),
 "P04":("Three equal panels in one row, each showing the same shallow rectangular tray filled with fine sand, side view, and one small toy rover model standing on the sand. All three rovers have the same shoebox-sized cardboard body, the same small solar panel made of foil on top and the same height. Panel 1: the rover has four NARROW thin wheels (like bottle caps seen edge-on), body empty and light. Panel 2: the rover has four WIDE wheels (about three times wider), and three heavy metal weights are stacked on top of its body. Panel 3: the rover has four WIDE wheels identical to panel 2, with NO weights on top. Wheel width differences must be clearly visible. No text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P06":("Two equal panels side by side, same classroom table and same objects. In each panel: a desk lamp on the left shining toward the right; on the right a small satellite model made of a box with one flat dark-blue solar panel mounted on a stick, wired to a small red LED on the table. Panel 1: the flat face of the solar panel faces the lamp directly; the LED is glowing brightly (draw short light rays around it). Panel 2: the solar panel is rotated so that only its thin edge points toward the lamp; the LED is dark and not glowing. Everything else identical. No people. No text, letters or numbers; leave an empty band under the panels.",["1. deneme","2. deneme"]),
 "P09":("Single scene, side cut-away view: a student-made reflecting telescope model built inside a long rectangular cardboard box lying on a table, the top of the box drawn transparent so the inside is visible. The LEFT end of the box is open toward the sky. At the RIGHT inner end stands a round concave make-up mirror facing left. Near the LEFT end, inside the box on a thin wooden stick, a small flat mirror is tilted at 45 degrees. Directly above that small flat mirror, a small magnifying lens is set into a hole in the top of the box. A small cardboard stand holds the box. No person. "+_ISARET+" Place a star pointing at the concave mirror, a triangle pointing at the small tilted flat mirror, a circle pointing at the small lens in the top hole, and a square pointing at the cardboard stand. No light rays drawn. No text, letters or numbers.",[]),
 "P18":("Single scene in a school lab, side view: on the left a girl student looks through a small toy telescope placed on a table. On the right side of the room, about three metres away, a poster with a simple black-and-white checkerboard pattern hangs on the wall. Between the telescope and the poster, on a low stand, sits an electric hot plate that is switched on (glowing red coil); wavy, shimmering transparent air lines rise above the hot plate exactly in the line of sight between telescope and poster. A small inset circle in the upper right shows what the girl sees: the checkerboard looks wavy and blurred. No text, letters or numbers.",[]),
 "P24":("Three equal panels side by side, each showing one student-made binocular model lying on a plain table, top view. Panel 1: TWO equal toilet-paper cardboard tubes taped side by side; each tube has a large magnifying lens at its front end and a small lens at its back end (four lenses in total). Panel 2: ONE single long cardboard tube with a large lens at the front and a small lens at the back. Panel 3: TWO equal cardboard tubes taped side by side, both completely empty with NO lenses at all (you can see through the empty tubes). No people. No text, letters or numbers; leave an empty band under the panels.",["Lina","Toprak","Aras"]),
 "P25":("Single scene, side view, on a grey sand tray representing the lunar surface: a student-made Moon rover model. The body is a small cardboard box; on top of the body a flat foil-covered rectangle tilted slightly upward acts as a solar panel; at the front a thin vertical stick (mast) carries a small round black bottle cap like a camera; at the front-bottom a bent wire arm ends in a small spoon touching the sand; six wide ridged bottle-cap wheels. No person. "+_ISARET+" Place a star pointing at the solar panel, a triangle pointing at the camera on the mast, a circle pointing at the spoon at the end of the wire arm, and a square pointing at one wheel. No text, letters or numbers.",[]),
 "P27":("Three equal panels side by side, each a close-up side view of ONE wheel design for a Mars rover model resting on loose reddish sand with some sharp small rocks. Panel 1: a thin, smooth, narrow plastic wheel that has sunk deeply into the sand. Panel 2: a wide aluminium wheel with deep zig-zag ridges (treads) sitting on top of the sand, sunk only slightly. Panel 3: an inflated rubber tyre like a bicycle tyre, wide, with one sharp rock pressing into it and a visible small puncture with air escaping lines. Same wheel diameter in all panels. No text, letters or numbers; leave an empty band under the panels.",["1. tasarım","2. tasarım","3. tasarım"]),
 "P29":("Single scene: a modern astronomical observatory building with a white dome on top of a high rocky mountain at night, flat vector style, dark navy sky band at top with many stars. The dome has a long narrow vertical opening (slit) that is open, and a telescope tube is visible pointing out of the slit toward the sky. Next to it, drawn smaller, a second identical dome turned so its CLOSED side faces the viewer. No city lights anywhere. No text, letters or numbers.",[]),
 "P30":("Two equal panels side by side, each showing the same student pointing a homemade cardboard telescope model at the full Moon low above a rooftop at night, side view, simple flat style. Panel 1: the student is standing on a balcony of a building in a brightly lit city street with many street lamps and lit shop signs below (signs without any writing). Panel 2: the same student with the same model stands in a dark open field far from any buildings, only a small red flashlight on the ground. Same Moon in both panels. No text, letters or numbers; leave an empty band under the panels.",["1. gözlem","2. gözlem"]),
 "P46":("Two equal panels side by side, flat textbook style, both with a black space band at top and the grey cratered Moon. Panel 1: a small box-shaped satellite with solar panels and a camera lens pointing down orbits high above the Moon along a dashed circular path; a wide pale cone from the camera covers a large area of the Moon surface. Panel 2: a six-wheeled rover stands on the grey cratered Moon surface; its robotic arm with a small scoop touches the ground in front of it and a small pile of soil is in the scoop; a narrow cone from its mast camera covers only a small nearby area. No text, letters or numbers; leave an empty band under the panels.",["Rana'nın modeli","Sinan'ın modeli"]),
 # OYSS
 "P31":("Single scene, side view, on a plain table: a student-made refracting telescope model with a problem. A cardboard tube lies on two books. At the RIGHT end there is a large magnifying lens. At the LEFT end there is a small lens fixed in a SLIDING inner tube (a narrower tube that fits inside the main tube and can be pushed in or out). The inner tube is pulled out about halfway. Next to the model on the table lie: a roll of black paper, a ruler and a small torch. No person. "+_ISARET+" Place a star pointing at the large lens, a triangle pointing at the small lens, a circle pointing at the sliding inner tube, and a square pointing at the roll of black paper. No text, letters or numbers.",[]),
 "P33":("Single scene, flat textbook style: a classroom science fair table holding a student-made model of the James Webb Space Telescope. The model has a large golden mirror made of 18 hexagonal pieces of gold-coloured cardboard arranged in a honeycomb, two side wings of the mirror folded back on small hinges, and below the mirror a large kite-shaped sunshield made of five thin purple plastic sheets stacked with small gaps between them. A small yellow lamp representing the Sun is placed on the side of the sunshield opposite the mirror. No people. "+_ISARET+" Place a star pointing at the folded side wing of the mirror, a triangle pointing at the stacked sunshield layers, a circle pointing at the yellow lamp, and a square pointing at the centre of the honeycomb mirror. No text, letters or numbers.",[]),
 "P35":("Three equal panels side by side, each showing a satellite model made by a different student hanging by a thin string above a small globe on a classroom table. Panel 1: box-shaped body, two long flat solar panels on both sides, a dish antenna pointing DOWN toward the globe, a small camera lens on the bottom also facing the globe. Panel 2: box-shaped body, NO solar panels, a dish antenna pointing down toward the globe, a camera facing the globe. Panel 3: box-shaped body, two solar panels, a dish antenna pointing UP away from the globe, a camera facing UP away from the globe. No people. No text, letters or numbers; leave an empty band under the panels.",["Kuzey","Irmak","Batu"]),
 "P37":("Single scene, side view: a student-made Moon rover model with six wide wheels standing at the bottom of a wooden ramp covered with sandpaper. The ramp is supported on one end by a stack of books so that it is tilted; a protractor-shaped plastic angle gauge (without any visible numbers) stands beside the ramp. A ruler lies beside the ramp. A small toy weight lies next to the rover. No person. No text, letters or numbers.",[]),
 "P39":("Single scene, flat textbook style: two classmates (a boy and a girl in plain school clothes) stand at a science fair table and present a cardboard radio telescope model: a large open umbrella turned upside down on a stand, its inner surface covered with shiny aluminium foil, with a thin stick holding a small round receiver (a small cup) at the centre in front of the umbrella's inner surface. Beside the umbrella stands a desk lamp pointing into the umbrella and a small digital thermometer probe is attached to the cup. A teacher stands at the right listening. No text, letters or numbers on posters or devices.",[]),
 "P41":("Two equal panels side by side, each showing a desk under a table lamp in a dark room, top-front view. On each desk lies the same simple star-chart sheet with about twenty small glow-in-the-dark stars stuck on black card. Panel 1: the room ceiling lamp is OFF, only the glow-in-the-dark stars are glowing clearly in green-yellow. Panel 2: the room ceiling lamp is ON and bright; the card looks grey and only three or four of the glowing stars are still visible faintly. No people. No text, letters or numbers; leave an empty band under the panels.",["Lamba kapalı","Lamba açık"]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

# ---- v3 denetim (22.12.2026): yeni görseller
def vir(c):
    """Eksen sayılarını ondalık virgülle yazar."""
    fn,gen=c
    def f(ax):
        import matplotlib.ticker as mt
        fn(ax); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",").replace("-","\u2212")))
    return (f,gen)
CIZ["P34"]=vir(CIZ["P34"])
CIZ["P28"]=vir(CIZ["P28"])
CIZ["P44"]=tablo(["No","İfade","Defne'nin işareti"],
    [["1","Bulutlar, görünür ışıkla gözlem yapan yer teleskoplarını engeller.","D"],["2","Dürbün tek borulu bir araçtır.","D"],["3","Gezici araçlar yüzeyden örnek toplayabilir.","D"],
     ["4","Şehir ışıkları, uzay teleskoplarının görüntüsünü bozmaz.","Y"],["5","Yapay uydular enerjilerini Güneş panellerinden sağlar.","D"]],gen=(6.0,2.8))
CIZ["P70"]=cizgi([0,15,30,45,60,75,90],[[60,75,90,100,100,80,60]],["Pilin doluluk oranı"],"Yörüngede geçen süre (dakika)","Pilin doluluğu (%)",stil=("-o",))
CIZ["P71"]=tablo(["Dürbün","Büyütme","Ön merceğin çapı","Kütle"],
    [["K","8 kat","25 mm","300 g"],["L","7 kat","50 mm","900 g"],["M","15 kat","70 mm","1400 g"],["N","12 kat","42 mm","750 g"]],gen=(5.4,2.2))
CIZ["P72"]=tablo(["Araç","Dünya yüzeyinden yüksekliği"],
    [["Hubble Uzay Teleskobu","540 km"],["Navigasyon uydusu","20 000 km"],["Haberleşme uydusu","36 000 km"],["Ay çevresindeki uydu","384 000 km"]],w=30,gen=(5.4,2.1))
def _venn_bos():
    def f(ax):
        ax.set_xlim(-3.9,3.9); ax.set_ylim(-4.3,2.4); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.95,0),1.75,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((.95,0),1.75,fc="#ffe0b2",ec="#e65100",alpha=.55,lw=1.5))
        ax.text(-1.9,1.95,"Yer teleskobu",ha="center",fontsize=9.5,weight="bold"); ax.text(1.9,1.95,"Uzay teleskobu",ha="center",fontsize=9.5,weight="bold")
        for x,h in ((-1.75,"K"),(0,"L"),(1.75,"M")): ax.text(x,0,h,ha="center",va="center",fontsize=15,weight="bold")
        for (x,y),s in zip(((-1.95,-2.35),(1.95,-2.35),(-1.95,-3.55),(1.95,-3.55)),
            ("1. Ana aynasıyla ışık toplar.","2. Enerjisini Güneş panellerinden alır.","3. Görüntüsü bulutlardan etkilenir.","4. Verilerini Dünya'ya antenle yollar.")):
            _kutu(ax,x,y,s,w=22,fs=8.5,fc="#fff8e1",ec="#8d6e63")
    return (f,(5.4,4.4))
CIZ["P73"]=_venn_bos()
CIZ["P74"]=tablo(["Deneme","Paraşütün çapı","Taşıdığı yük","3 m'den iniş süresi"],
    [["K","30 cm","100 g","2,0 s"],["L","50 cm","100 g","3,1 s"],["M","50 cm","300 g","1,7 s"],["N","70 cm","100 g","4,0 s"]],gen=(5.6,2.2))
CIZ["P75"]=tablo(["No","Denemede elde edilen kanıt","Modelde yapılan değişiklik"],
    [["1","Alçaktaki kamera, taşın arkasını göremedi.","Kamera yüksek bir direğe takıldı."],["2","Işık kapatılınca panel elektrik üretmedi, araç durdu.","Panel sayısı iki katına çıkarıldı."],
     ["3","Kum, tekerlek bağlantılarına doldu ve dönüşü zorlaştırdı.","Bağlantıların üstü kapakla örtüldü."],["4","Kol öne uzanıp taşı kaldırınca araç öne devrildi.","Kol daha uzun yapıldı."]],w=26,gen=(6.4,3.2))
CIZ["P76"]=tablo(["Borular arası uzaklık","Ilgaz'ın gördüğü","Kardeşinin gördüğü"],
    [["4 cm","İki ayrı daire","İki ayrı daire"],["5 cm","Kısmen üst üste iki daire","Tek daire"],["6 cm","Tek daire","Kısmen üst üste iki daire"],["7 cm","Kısmen üst üste iki daire","İki ayrı daire"]],gen=(6.0,2.5))
GEM["P77"]=("Three equal panels side by side, each showing what an observer sees of the same nearly half-lit Moon against a dark navy night sky, inside a circular field of view on a plain white background. Panel 1: a strongly magnified close-up of a small part of the Moon surface filling the whole circle; crater rims, central peaks and long shadows inside the craters are sharply visible. Panel 2: the whole Moon very small in the middle of a wide sky with a few stars; only two or three soft grey patches on its bright side, no craters at all. Panel 3: the whole Moon clearly larger, about half of the circle's width; dark plains are distinct and a few large craters appear only as tiny dots. Same phase in all panels. Do not draw any instrument or person. No text, letters or numbers; leave an empty band under the panels.",["1","2","3"])

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P01",
  k="Astronomi kulübüne yeni katılan Kerem, karton boru ve iki büyüteçle bir teleskop modeli yaptı. Kulüp danışmanı modelin parçalarının yanına birer işaret koydu.\n\n**Kerem'in modelinde gök cisminden gelen ışığı ilk karşılayıp toplayan parça hangi işaretle gösterilmiştir?**",
  s=["Yıldız","Üçgen","Daire","Kare"],
  cel=[None,"Üçgen, göze yakın küçük büyüteci gösterir; bu parça toplanan ışıkla oluşan görüntüyü büyüterek göze iletir, ışığı ilk karşılamaz.",
       "Daire karton boruyu gösterir; boru parçaları bir arada tutar ve dışarıdan gelen ışığı engeller, ışık toplamaz.",
       "Kare sehpanın ayağını gösterir; ayak modeli sabit tutar, gözlemin optik kısmında görevi yoktur."],
  coz="Mercekli teleskopta gökyüzüne bakan uçtaki büyük mercek (objektif) ışığı ilk karşılar ve toplar; Kerem'in modelinde bu parça borunun gökyüzüne dönük ucundaki büyük büyüteçtir ve yıldızla gösterilmiştir. Göze yakın küçük büyüteç ise göz merceğini temsil eder ve görüntüyü büyütür. Üçgen en güçlü çeldiricidir; iki büyüteç de 'mercek' olduğu için görevleri karıştırılabilir.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P02",
  k="Melis, gözlem uydusu modelini sınıfa tanıtmak için kullandığı malzemeleri ve bu malzemelerin temsil ettiği parçaları tabloya yazdı.\n\n**Melis'in tablosundaki satırlardan hangisi gerçek bir yapay uyduyla uyuşmamaktadır?**",
  s=["Oyuncak tekerlek satırı","Pipet ve ataş satırı","Folyo kaplı karton satırı","Kibrit kutusu satırı"],
  cel=[None,"Pipet ve ataştan yapılan anten, uydunun Dünya'daki yer istasyonuyla veri alışverişini temsil eder; bu eşleştirme doğrudur.",
       "Folyo kaplı karton Güneş panelini temsil eder; uydular elektrik enerjisini Güneş panellerinden sağlar.",
       "Kibrit kutusu uydunun aletleri taşıyan gövdesini temsil eder; bu eşleştirme gerçek uyduyla uyumludur."],
  coz="Yapay uydu yörüngede yüzeye değmeden Dünya'nın çevresinde dolanır; ilerlemek için tekerleğe ihtiyacı yoktur. Bu nedenle 'Oyuncak tekerlek - Uyduyu yörüngede ilerletir' satırı gerçek uyduyla uyuşmaz; tekerlek, yüzeyde dolaşan gezici araçlara özgüdür. Folyo kaplı karton satırı en güçlü çeldiricidir: folyo gerçekte elektrik üretmez, ancak modelde Güneş panelini temsil etmesi uygundur.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P03",
  k="Bir bilim merkezindeki gözlem atölyesinde, ana aynasının çapı farklı dört aynalı teleskopla gökyüzünün aynı küçük bölgesine bakıldı ve görülen yıldızlar sayıldı.\n\n**Çizgi grafiğindeki sonuçlara göre aşağıdakilerden hangisi söylenebilir?**",
  s=["Ayna çapı 10 cm'den 20 cm'ye çıkınca görülen yıldız sayısı 4 katına çıkmıştır.",
     "Ayna çapı iki katına çıkınca görülen yıldız sayısı da yalnızca iki katına çıkmıştır.",
     "Ayna çapı 15 cm'yi geçince görülen yıldız sayısı artmayı bırakmıştır.",
     "Ayna çapı büyüdükçe teleskop yıldızlara daha yakın konuma gelmiştir."],
  cel=[None,"Grafikte 10 cm'de 160, 20 cm'de 640 yıldız vardır; artış iki kat değil dört kattır.",
       "Grafikte 15 cm'den 20 cm'ye geçerken sayı 360'tan 640'a çıkmıştır; artış sürmektedir.",
       "Ayna büyüdükçe teleskobun yeri değişmez; daha çok ışık toplandığı için daha sönük yıldızlar da görülür."],
  coz="Grafikte 10 cm'lik aynayla 160, 20 cm'lik aynayla 640 yıldız görülmüştür; 640, 160'ın 4 katıdır. Büyük ayna daha çok ışık topladığı için sönük yıldızlar da görülebilir hâle gelir. En güçlü çeldirici 'yalnızca iki katına çıkmıştır' seçeneğidir; çap ile görülen yıldız sayısının aynı oranda arttığını sanan öğrenci grafiği okumadan bu seçeneği işaretler.")

t(tip="deney tasarımı",kalip="görselli",z="orta",g="P04",
  k="Ay'daki gevşek toz katmanını kum tepsisiyle canlandıran Arda, gezici aracının tekerlek genişliğinin kuma batmayı etkileyip etkilemediğini sınamak istiyor. Elinde üç gezici modeli vardır.\n\n**Arda bu soruyu yanıtlamak için hangi iki modeli karşılaştırmalıdır?**",
  s=["K ve M","K ve L","L ve M","K, L ve M"],
  cel=[None,"K ile L arasında hem tekerlek genişliği hem de üstteki ağırlıklar farklıdır; batmadaki fark hangisinden kaynaklandığı anlaşılamaz.",
       "L ile M'nin tekerlekleri aynı genişliktedir; bu ikisi yalnız ağırlığın etkisini sınar.",
       "Üç modelin birlikte kullanılması, iki değişkeni (genişlik ve ağırlık) aynı anda karıştırır; soruya tek başına yanıt vermez."],
  coz="Bir değişkenin etkisini sınamak için yalnız o değişken farklı, diğer her şey aynı olmalıdır. K'nin tekerlekleri ince, M'nin tekerlekleri geniştir; ikisinde de üstte ağırlık yoktur ve gövdeler aynıdır. K ve L seçeneği en güçlü çeldiricidir: tekerlek genişliği farklı olsa da L'nin üstünde ağırlık bulunduğu için batma farkının nedeni ayırt edilemez.")

T.append({'tip': 'veri yorumlama',
 'kalip': 'grafikli',
 'z': 'kolay',
 'g': 'P70',
 'kurgu': 'KG3',
 'islev': 'Öğrenci pilin ne zaman dolduğu ve boşaldığı bilgisini yalnız görselden alır.',
 'k': 'Uydu modeli hazırlayan bir kulüp, gerçek bir uydunun Dünya çevresindeki 90 dakikalık bir turunda pilinin doluluk oranını grafiğe aktardı. Uydunun aletleri tur '
      'boyunca aralıksız çalışmakta, pili Güneş panelleri doldurmaktadır. Kulüp, modeldeki yörünge çemberinin bir bölümüne "Dünya\'nın gölgesi" etiketi '
      'yapıştıracaktır.\n'
      '\n'
      '**Bu etiket hangi zaman aralığına karşılık gelen bölüme yapıştırılmalıdır?**',
 's': ['60 - 90. dakikalar', '0 - 45. dakikalar', '45 - 60. dakikalar', '0 - 90. dakikalar'],
 'cel': [None,
         'Pil turun başında tam dolu olmadığı için uydunun gölgede olduğunu düşünür; oysa bu aralıkta pil dolmaktadır, paneller ışık alır.',
         'Doluluk artmadığı için panelin durduğunu sanır; pil %100 dolduğundan artmaz, azalmaması panellerin aletleri beslediğini gösterir.',
         "Bütün turu gölgede sayar; o zaman pil hiç dolamaz, oysa grafikte %60'tan %100'e çıkmaktadır."],
 'coz': "Gölgede paneller ışık almaz, aletler enerjisini pilden alır ve doluluk azalır. Grafikte doluluk yalnız 60 - 90. dakikalar arasında %100'den %60'a düşmektedir. "
        '0 - 45. dakikalar arasında pil dolmakta, 45 - 60. dakikalar arasında dolu kalmaktadır; bu sürelerde paneller ışık alır.'})

t(tip="varsayım",kalip="görselli",z="orta",g="P06",
  k="Uydu modeliyle çalışan Deniz, modelin Güneş panelini lambaya iki farklı konumda tutarak paneldeki ışığın küçük bir LED'i yakıp yakmadığını gözledi.\n\n**Gerçek bir uydunun panelleri yörüngede sürekli 2. denemedeki konumda kalsaydı ne olurdu?**",
  s=["Uydu yeterli elektrik enerjisi üretemez, aletleri çalışamaz hâle gelirdi.",
     "Uydu Güneş'e daha yakın bir yörüngeye kendiliğinden geçerdi.",
     "Paneller daha az ısınacağı için daha fazla enerji üretirdi.",
     "Uydu, enerjisini anteninden alarak çalışmayı sürdürürdü."],
  cel=[None,"Panellerin konumu uydunun yörüngesini değiştirmez; yörünge, uydunun hızına ve yüksekliğine bağlıdır.",
       "2. denemede LED hiç yanmamıştır; panele yandan ışık gelince üretilen elektrik azalır, artmaz.",
       "Anten veri alıp göndermeye yarar; uyduya enerji sağlamaz."],
  coz="1. denemede panelin yüzü lambaya dönükken LED parlak yanmış, 2. denemede panel lambaya yan döndüğünde LED sönmüştür. Gerçek uydunun panelleri de Güneş ışığını yüzleriyle alamazsa yeterli elektrik üretemez ve aletler çalışmaz. 'Paneller daha az ısınır, daha fazla enerji üretir' çeldiricisi, gözlemle çelişir; düzenekte ışık alamayan panel LED'i yakamamıştır.")

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P07",
  k="Yedinci sınıf öğrencileri, Ay gezici aracı modeli hazırlarken izledikleri adımları kartlara yazdılar; ancak kartlar karıştı.\n\n**Kartlar bilimsel model oluşturma sürecine uygun sıraya konursa doğru dizilim hangisi olur?**",
  s=["L - K - M - N","K - L - M - N","L - M - K - N","K - M - L - N"],
  cel=[None,"Model yapılmadan önce aracın görevinin araştırılması gerekir; malzeme seçimi görev bilinmeden yapılamaz.",
       "Model yapılmadan (K) denenemez (M); deneme, modelden sonra gelir.",
       "Görev araştırması (L) en sona bırakılamaz; model önerisi bu araştırmaya dayanır."],
  coz="Önce gezici aracın Ay'daki görevi araştırılır (L), bu bilgiye göre malzeme seçilip ilk model yapılır (K). Model kumlu tepside denenir (M) ve elde edilen kanıta göre tekerlekler değiştirilerek model yenilenir (N). 'K - L - M - N' en güçlü çeldiricidir; görev bilinmeden yapılan model, araştırmaya değil tahmine dayanır.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Teknoloji ve tasarım dersinde dürbün modelleri sergilenirken öğrenciler modellerle ilgili görüşlerini paylaştı.\nEylül: Bir model, gerçek aracın bütün özelliklerini aynen göstermiyorsa işe yaramaz.\nUmut: Arkadaşlarımızın modelleriyle karşılaştırma yapınca modelimizi geliştirebiliriz.\nBerk: Model bir kez yapıldıktan sonra değiştirilirse bilimsel olmaktan çıkar.\nAsya: Modelin büyüklüğü gerçek dürbünle aynı olmak zorundadır.\n\n**Öğrencilerden hangisinin görüşü bilimsel modellerin özelliğine uygundur?**",
  s=["Umut","Eylül","Berk","Asya"],
  cel=[None,"Modeller gerçeğin basitleştirilmiş temsilleridir; her özelliği göstermemeleri sınırlılıklarıdır, işe yaramadıkları anlamına gelmez.",
       "Bilimsel modeller yeni kanıtlarla yenilenir; değiştirilmesi bilimsel olmanın gereğidir.",
       "Modeller gerçek araçtan büyük ya da küçük olabilir; önemli olan parçaları ve işleyişi doğru temsil etmesidir."],
  coz="Bilimsel modeller, başka modeller ve kaynaklarla karşılaştırılarak geliştirilir ve yenilenir; bu nedenle Umut'un görüşü doğrudur. Berk'in görüşü en güçlü çeldiricidir; modelin değiştirilmesini kusur sanar, oysa yeni kanıtlara göre modeli yenilemek bilimsel sürecin bir parçasıdır.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P08",
  k="İki grup, Hubble ve James Webb uzay teleskoplarının maketlerini aynı ölçekle hazırlayacak. Gruplar önce iki teleskobun bazı özelliklerini tabloya aktardı.\n\n**Tablodaki bilgilere göre iki maket arasında hangi fark gösterilmelidir?**",
  s=["James Webb maketinin ana aynası, Hubble maketinin aynasının yaklaşık 2,7 katı çapta olmalıdır.",
     "Hubble maketi, James Webb maketinden Dünya modeline daha uzak yerleştirilmelidir.",
     "İki maketin ana aynaları aynı çapta yapılmalıdır.",
     "James Webb maketine astronotların onarım için tutunacağı tutamaklar eklenmelidir."],
  cel=[None,"Tabloya göre Hubble yaklaşık 540 km, James Webb yaklaşık 1,5 milyon km uzaktadır; Hubble daha yakına konmalıdır.",
       "Ayna çapları 2,4 m ve 6,5 m'dir; aynı ölçekle yapılan maketlerde aynalar farklı büyüklükte olmalıdır.",
       "Tabloda James Webb'in uzaklık nedeniyle onarılamadığı yazılıdır; onarım tutamakları Hubble'a uygundur."],
  coz="Tabloda Hubble'ın ayna çapı 2,4 m, James Webb'inki 6,5 m'dir; 6,5 ÷ 2,4 yaklaşık 2,7 eder. Aynı ölçekle yapılan maketlerde bu oran korunmalıdır. Onarım tutamağı seçeneği en güçlü çeldiricidir; tablodaki son satır onarımın Hubble'da yapıldığını, Webb'de yapılamadığını gösterir.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P09",
  k="Duru, ayakkabı kutusunun içine bir makyaj aynası, çubuğa tutturulmuş küçük bir düz ayna ve kutunun üstündeki deliğe bir büyüteç yerleştirerek aynalı teleskop modeli yaptı.\n\n**Duru'nun modelinde toplanan ışığın yönünü değiştirip göz merceğine gönderen parça hangi işaretle gösterilmiştir?**",
  s=["Üçgen","Yıldız","Daire","Kare"],
  cel=[None,"Yıldız çukur makyaj aynasını gösterir; bu ayna gelen ışığı yansıtarak toplar, ışığı göz merceğine yönlendiren parça değildir.",
       "Daire büyüteci, yani göz merceğini gösterir; ışık bu parçaya gönderilir, yönü burada değiştirilmez.",
       "Kare karton desteği gösterir; destek modeli taşır, ışığın yoluyla ilgisi yoktur."],
  coz="Aynalı teleskopta ışık önce çukur aynada yansıyarak toplanır; ardından eğik duran küçük düz ayna bu ışığı yansıtarak yana, göz merceğine gönderir. Duru'nun modelinde 45° eğik duran küçük düz ayna üçgenle gösterilmiştir. Yıldız en güçlü çeldiricidir; çukur ayna da ışığı yansıtır, ancak görevi ışığı toplamaktır.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P10",
  k="Fen öğretmeni, aynalı teleskopta ışığın izlediği yolu şema üzerinde anlatıyor ve öğrencilere şemadaki bir parça çıkarılırsa ne olacağını soruyor.\n\n**Şemadaki L parçası çıkarılırsa ışınlarla ilgili hangisi gerçekleşir?**",
  s=["K'de yansıyan ışınlar göz merceğine yönlenmez, teleskobun açık ağzına doğru ilerler.",
     "Işınlar K parçasında yansımaz, borunun içinden doğrudan M'ye geçer.",
     "Işınlar K'ye hiç ulaşamaz, borunun girişinde geri döner.",
     "M parçası ışığı kendisi toplayarak görüntüyü oluşturur."],
  cel=[None,"K çukur aynadır ve ışığı yansıtmaya devam eder; L'nin olmaması K'nin yansıtma özelliğini değiştirmez.",
       "Işınların K'ye ulaşmasını L değil borunun açık ağzı sağlar; L, K'de yansıyan ışığın yolunda durur.",
       "M göz merceğidir; ışığı toplayan parça K'dir, M yalnız kendisine gelen görüntüyü büyütür."],
  coz="Şemada gök cisminden gelen ışınlar K çukur aynasına ulaşır ve yansıyarak toplanır; toplanan ışınlar L düz aynasında yeniden yansıyarak yukarıdaki M göz merceğine gider. L çıkarılırsa K'de yansıyan ışınlar yön değiştirmeden teleskobun ağzına doğru ilerler ve göze ulaşmaz. 'Işınlar K'de yansımaz' çeldiricisi, iki aynanın görevlerini birbirine bağlı sanan öğrenciyi yakalar.")

t(tip="hipotez sınama",kalip="görselli",z="zor",g="P11",
  k="Ali, \"Teleskop modelinin borusu içten mat siyaha boyanırsa uzaktaki cisimler daha net görülür.\" hipotezini kurdu. Aynı aynalarla yaptığı üç boruyu beş arkadaşına denetti ve verdikleri netlik puanlarının ortalamasını hesapladı.\n\n**Ali'nin tablosundaki sonuçlar hipotez için ne gösterir?**",
  s=["Hipotezi destekler; yalnız borunun iç yüzeyi değişmiş ve en yüksek netlik mat siyah boruda elde edilmiştir.",
     "Hipotezi desteklemez; çünkü üç denemede farklı aynalar kullanılmıştır.",
     "Hipotezi desteklemez; çünkü en düşük puan mat gri boruda alınmıştır.",
     "Hipotez hakkında bilgi vermez; çünkü borunun iç rengi ışığın yoluyla ilgili değildir."],
  cel=[None,"Tabloda üç denemede de 'Aynı aynalar' yazılıdır; değiştirilen tek değişken borunun iç yüzeyidir.",
       "Tablodaki en düşük ortalama (2,1) parlak beyaz boruya aittir; mat gri boru 3,0 almıştır.",
       "Parlak iç yüzey, boruya giren ışığın bir kısmını gelişigüzel yansıtarak görüntüyü bulanıklaştırabilir; iç renk ışığın yolunu etkiler."],
  coz="Tabloya göre aynalar her denemede aynıdır, yalnız borunun iç yüzeyi değişmiştir. Netlik puanı parlak beyazda 2,1, mat griye 3,0, mat siyahta 4,4'tür; sonuçlar hipotezi destekler. 'İç renk ışığın yoluyla ilgili değildir' çeldiricisi yanlıştır: parlak iç yüzey boruya yandan giren ışığı yansıtıp göze gönderir, mat siyah yüzey ise bu ışığı yansıtmaz.")

T.append({'tip': 'karar',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P71',
 'kurgu': 'KG8',
 'islev': 'Öğrenci dürbünlerin mercek çapı ve kütle bilgisini yalnız görselden alır.',
 'k': 'Doğa yürüyüşünde gece gökyüzüne bakacak bir izci grubu, boyunda taşınacak dürbünün en çok 1000 g olmasını istiyor. Grup, bu koşula uyan dürbünler arasından sönük '
      'yıldızları göstermeye en uygun olanı, yani en çok ışık toplayanı seçecektir.\n'
      '\n'
      '**İzci grubu hangi dürbünü seçmelidir?**',
 's': ['L', 'K', 'M', 'N'],
 'cel': [None,
         "En hafif dürbünü en uygun sanır; K'nin 25 mm'lik ön merceği dört dürbün içinde en az ışığı toplar.",
         "Yalnız mercek çapına bakar; 70 mm'lik M en çok ışığı toplar ama 1400 g'lık kütlesiyle 1000 g sınırını aşar.",
         "Işık toplamayı büyütme sayısıyla karıştırır; N daha çok büyütür fakat 42 mm'lik merceği L'ninkinden az ışık toplar."],
 'coz': 'Toplanan ışık, öndeki merceğin büyüklüğüne bağlıdır; büyütme sayısı bunu göstermez. M 1400 g olduğu için elenir. Kalan K (25 mm), N (42 mm) ve L (50 mm) içinde '
        "en büyük ön mercek L'dedir ve L'nin kütlesi 900 g'dır; iki koşulu birlikte L sağlar."})

t(tip="hata bulma",kalip="görselli",z="kolay",g="P13",
  k="Doruk, haberleşme uydusu modellerinin Dünya çevresindeki dört konumunu çizdi. Her uydunun çanak anteninin yönünü ayrı ayrı belirledi.\n\n**Doruk'un çiziminde hangi uydunun anteni yer istasyonlarıyla haberleşmeye uygun yönde çizilmiştir?**",
  s=["1","2","3","4"],
  cel=[None,"2 numaralı uydunun anteni çapraz olarak yukarıya, uzaya doğru bakar; Dünya'ya yönelmediği için yer istasyonuyla bağlantı kuramaz.",
       "3 numaralı uydunun anteni Dünya'nın ters yönüne, uzaya bakar.",
       "4 numaralı uydunun anteni aşağıya ve yana, yani Dünya'nın dışına doğru bakar; Dünya'yı göstermez."],
  coz="Haberleşme uydusunun anteni, yer istasyonlarıyla veri alışverişi yapabilmek için Dünya'ya yönelmiş olmalıdır. Çizimde yalnız 1 numaralı uydunun çanağı Dünya'nın merkezine doğru bakmaktadır. 3 numaralı uydu en güçlü çeldiricidir; uydu Dünya'nın yanında olduğu için antenin de doğru baktığı sanılabilir, ancak çanak uzaya dönüktür.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P14",
  k="Bir uzay ajansı, Mars'taki bir gezici aracın Güneş panellerinin ürettiği gücü 100 gün boyunca izledi. Araçta panelleri temizleyen bir düzenek bulunmamaktadır.\n\n**Çizgi grafiğindeki 40. gün ile 60. gün arasındaki değişimin en olası nedeni hangisidir?**",
  s=["Rüzgârın panellerin üzerindeki tozu süpürmesi","Panellerin tozla kaplanmaya başlaması",
     "Gezici aracın daha hızlı hareket etmesi","Panellerin üretiminin gün geçtikçe kendiliğinden artması"],
  cel=[None,"Toz birikmesi gücü azaltır; grafikte 40. günden 60. güne güç 96 W'tan 135 W'a artmıştır.",
       "Aracın hızı panellerin ışıktan ürettiği gücü artırmaz; güç panele düşen ışığa bağlıdır.",
       "Grafikte güç 0-40. ve 60-100. günler arasında düzenli olarak azalmıştır; kendiliğinden bir artış eğilimi yoktur."],
  coz="Grafikte güç önce 140 W'tan 96 W'a düşmüş, 40. ile 60. gün arasında 135 W'a çıkmış, sonra yeniden azalmıştır. Panelleri temizleyen bir düzenek olmadığına göre bu ani artış, Mars'taki rüzgârın panellerdeki tozu süpürmesiyle açıklanır. 'Panellerin tozla kaplanmaya başlaması' en güçlü çeldiricidir; tozlanma gücü düşürür, oysa bu aralıkta güç artmıştır.")

t(tip="deney yorumlama",kalip="görselli",z="zor",g="P15",
  k="Radyo teleskobu çanağının çalışma biçimini canlandırmak isteyen Nil, ters çevrilmiş bir şemsiyeyi çanak olarak kullandı. Lambayı şemsiyeye tutup termometrenin 5 dakikadaki sıcaklık artışını ölçtü.\n\n**Nil'in tablosundaki sonuçlara göre aşağıdaki yargılardan hangisine ulaşılır?**",
  s=["Yansıtıcı yüzeyli çanak, gelen ışığı odak noktasında toplar.",
     "Termometrenin yerinin sıcaklık artışına etkisi yoktur.",
     "Kumaş yüzey, ışığı folyodan daha iyi yansıtır.",
     "Çanağın iç yüzeyi ne olursa olsun ışık odakta toplanır."],
  cel=[None,"Folyo kaplı şemsiyede termometre odaktayken 9 °C, kenardayken 2 °C artış ölçülmüştür; yer sonucu değiştirmiştir.",
       "Kumaş yüzeyli şemsiyede odaktaki artış yalnız 1 °C'dir; folyo yüzey çok daha iyi yansıtmıştır.",
       "Kaplamasız kumaşta odakta 1 °C, folyoda 9 °C artış olmuştur; iç yüzey belirleyicidir."],
  coz="1. ve 2. düzenekte yalnız termometrenin yeri değişmiştir: odakta 9 °C, kenarda 2 °C artış ölçülmüştür. 1. ve 3. düzenekte yalnız iç yüzey değişmiştir: folyoda 9 °C, kumaşta 1 °C. Bu sonuçlar yansıtıcı çanağın ışığı odakta topladığını gösterir. 'İç yüzey ne olursa olsun toplanır' çeldiricisi, 3. düzeneği gözden kaçıran öğrenciyi yakalar.")

t(tip="karar",kalip="görselli",z="zor",g="P16",
  k="Bir öğrenci ekibi, ana aynası 6,5 m çapında olan bir uzay teleskobu tasarlıyor. Fırlatmada kullanılacak roketin yük bölmesinin ölçekli kesiti ve planlanan ayna yan yana çizildi. Ekip, sönük gök cisimlerini görebilmek için ayna çapını küçültmek istemiyor.\n\n**Ölçekli çizime göre ekibin modelinde yapması gereken en uygun değişiklik hangisidir?**",
  s=["Aynayı, fırlatmada katlanıp uzayda açılan parçalardan oluşturmak",
     "Aynayı yük bölmesine sığacak şekilde 4 m çapında tek parça yapmak",
     "Aynayı roketin dış yüzeyine açık hâlde bağlamak",
     "Aynayı daha ince bir malzemeden aynı çapta tek parça yapmak"],
  cel=[None,"4 m'lik ayna bölmeye sığar, ancak daha az ışık toplar; ekip ayna çapını küçültmek istemediğini belirtmiştir.",
       "Roketin dışına açık bağlanan ayna, fırlatma sırasında hava sürtünmesi ve titreşimle zarar görür.",
       "Malzemenin inceltilmesi çapı değiştirmez; 6,5 m'lik tek parça ayna 5 m'lik bölmeye yine sığmaz."],
  coz="Çizimde yük bölmesinin iç genişliği 5 m, planlanan aynanın genişliği 6,5 m'dir; tek parça ayna bölmeye sığmaz. Çapı korumak için ayna parçalı ve katlanır yapılmalı, uzaya ulaşınca açılmalıdır (James Webb'de de bu yol izlenmiştir). En güçlü çeldirici 4 m'lik tek parça aynadır; sığma sorununu çözer ama ekibin 'çap küçülmesin' koşulunu bozar.")

t(tip="model-benzetme",kalip="görselli",z="zor",g="P17",
  k="Kızılötesi gözlem yapan bir uzay teleskobunun aynası, Güneş'in ısıtmasından korunmazsa kendi ısısı gözlemi bozar. Bu kanıtı öğrenen dört grup, teleskop maketlerine bir Güneş kalkanı ekledi. Maketler üstten çizilmiştir.\n\n**Hangi grubun maketi bu kanıta uygun biçimde yenilenmiştir?**",
  s=["1. maket","2. maket","3. maket","4. maket"],
  cel=[None,"2. maketin kalkanı aynanın arkasındadır; Güneş ışığı aynaya doğrudan ulaşır ve onu ısıtır.",
       "3. maket Güneş'i ayna ile kalkanın arasına koymuştur; kalkan aynayı Güneş'ten korumaz.",
       "4. maketin kalkanı yoktur; ayna Güneş'e açıkta kalmaktadır."],
  coz="Kalkanın aynayı koruyabilmesi için Güneş ile ayna arasında durması gerekir. 1. makette sıralama Güneş - kalkan - ayna biçimindedir ve ayna kalkanın gölgesinde kalır. 2. maket en güçlü çeldiricidir; kalkan maket üzerinde vardır, ancak aynanın Güneş'e bakmayan tarafına konduğu için işe yaramaz.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P18",
  k="Uzay teleskoplarının neden atmosfer dışına gönderildiğini anlatmak isteyen fen kulübü, laboratuvarda bir düzenek kurdu. Teleskopla bakan öğrenci, ocağın üzerinden görülen damalı afişi dalgalı ve bulanık görüyor.\n\n**Bu düzenekteki ocağın üzerinde yükselen sıcak hava, gerçek gözlemde neyi temsil eder?**",
  s=["Yer teleskobu ile yıldız arasındaki hareketli atmosfer katmanlarını",
     "Yıldızın kendi yüzeyinden çıkan ısıyı",
     "Teleskobun içindeki aynaların oluşturduğu görüntüyü",
     "Uzay teleskobunun bulunduğu boşluğu"],
  cel=[None,"Bozulma, ışığın göze ulaşmadan önce geçtiği yolda oluşmaktadır; ocak yıldızı değil, aradaki ortamı temsil eder.",
       "Ocak teleskobun dışında, afiş ile teleskop arasındadır; teleskobun iç parçalarını temsil etmez.",
       "Uzayda hareketli hava katmanı yoktur; düzenekteki dalgalanmayı oluşturan sıcak havadır."],
  coz="Düzenekte afiş yıldızı, teleskop yer teleskobunu, ikisi arasında dalgalanan sıcak hava da atmosferdeki hareketli hava katmanlarını temsil eder. Işık bu katmanlardan geçerken görüntü titrer ve bulanıklaşır; uzay teleskopları bu katmanların dışında olduğundan etkilenmez. 'Yıldızın yüzeyinden çıkan ısı' çeldiricisi, bozulmanın kaynakta değil yolda oluştuğunu gözden kaçırır.")

t(tip="deney yorumlama",kalip="grafikli",z="kolay",g="P19",
  k="Işık kirliliğini canlandırmak isteyen Yağmur, karanlık odada siyah kartona fosforlu yıldızlar yapıştırdı. Odadaki ayarlı lambanın parlaklığını kademe kademe artırarak her kademede görebildiği yıldızları saydı.\n\n**Çizgi grafiğindeki sonuçlara göre Yağmur'un modeli hangi durumu doğru temsil eder?**",
  s=["Yerleşim yerlerindeki yapay ışık arttıkça gökyüzünde görülen yıldız sayısı azalır.",
     "Lamba parlaklığı arttıkça yıldızların kendi ışığı da artar.",
     "Lambanın parlaklığı görülen yıldız sayısını etkilemez.",
     "Yapay ışık arttıkça daha sönük yıldızlar da görülür."],
  cel=[None,"Fosforlu yıldızların ışığı lambaya bağlı olarak değişmemiştir; değişen, yıldızların ne kadar seçilebildiğidir.",
       "Grafikte kademe 0'da 42, kademe 4'te 3 yıldız görülmüştür; etki çok belirgindir.",
       "Grafikteki eğilim tersidir: parlaklık arttıkça görülen yıldız sayısı düşmüştür."],
  coz="Grafikte lamba kapalıyken (0. kademe) 42 yıldız, en parlak kademede yalnızca 3 yıldız görülmüştür. Modelde lamba şehirlerdeki yapay ışığı, fosforlu yıldızlar gökyüzündeki yıldızları temsil eder; yapay ışık arttıkça sönük yıldızlar seçilemez. Bu nedenle gözlemevleri ışık kirliliğinin az olduğu yerlere kurulur. 'Yıldızların kendi ışığı artar' çeldiricisi, model ile temsil ettiği durumu karıştırır.")

T.append({'tip': 'ölçek kurma',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P72',
 'kurgu': 'KG13',
 'islev': 'Öğrenci araçların yüksekliklerini yalnız görselden alır.',
 'k': "Bilim şenliği için Dünya'yı bir küreyle temsil eden grup, uzay araçlarını kürenin yüzeyinden doğru uzaklığa yerleştirecek. Modelde 1 cm, gerçekte 200 km'yi "
      "göstermektedir. Masada kürenin yüzeyinden başlayarak yalnız 2 m'lik boş yer vardır.\n"
      '\n'
      '**Grup, bu ölçeği bozmadan hangi araçları masaya yerleştirebilir?**',
 's': ['Yalnız Hubble', 'Yalnız Hubble ve navigasyon uydusu', 'Ay çevresindeki uydu dışındaki üç araç', 'Tablodaki dört aracın tümü'],
 'sira': True,
 'dogru': 'Ay çevresindeki uydu dışındaki üç araç',
 'cel': ["Navigasyon uydusu için 20 000 : 200 = 100 cm bulur ama bunu 10 m sanır; 100 cm, 1 m'dir ve masaya sığar.",
         "Haberleşme uydusu için 36 000 : 200 = 180 cm bulur ama bunu 18 m sanır; 180 cm, 1,8 m'dir ve masaya sığar.",
         None,
         "Ay çevresindeki uydu için 384 000 : 200 = 1920 cm bulur ama bunu 1,92 m sanır; doğrusu 19,2 m'dir."],
 'coz': "Her yükseklik 200'e bölünür: Hubble 540 : 200 = 2,7 cm; navigasyon uydusu 20 000 : 200 = 100 cm = 1 m; haberleşme uydusu 36 000 : 200 = 180 cm = 1,8 m; Ay "
        'çevresindeki uydu 384 000 : 200 = 1920 cm = 19,2 m. Masada 2 m yer olduğundan ilk üçü sığar, dördüncüsü sığmaz.'})

T.append({'tip': 'sınıflandırma',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P21',
 'kurgu': 'KG8',
 'islev': 'Öğrenci kutulardaki parçaların adını ve numarasını yalnız görselden alır.',
 'k': "Yapılandırılmış grid etkinliğinde öğrenciler, bir Ay gezici aracı modeli ile Dünya'yı izleyen bir gözlem uydusu modelinin parçalarını ayıracak.\n"
      '\n'
      '**Hangi kutulardaki parçalar Ay gezici aracı modelinde bulunur, gözlem uydusu modelinde <u>bulunmaz</u>?**',
 's': ['5 ve 7', '3 ve 6', '1 ve 5', '2 ve 8'],
 'cel': [None,
         'Güneş paneli ve kamerayı yalnız geziciye özgü sanır; gözlem uydusu da panelle enerji üretir ve kamerayla görüntü alır.',
         "Tekerleği doğru seçer ancak çanak anteni uyduda yok sayar; uydu verilerini anteniyle Dünya'ya gönderir.",
         'Teleskop parçalarını seçer; objektif büyüteç ve çukur ayna gezici modelinin yüzeyde ilerleme ya da örnek alma görevinde yer almaz.'],
 'coz': 'Gezici araç yüzeyde ilerlemek için tırtıklı tekerleğe (5), örnek almak için robot kola (7) gereksinim duyar; uydu yüzeye değmediği için bunlar onda bulunmaz. '
        'Çanak anten (1), Güneş paneli (3) ve kamera (6) iki araçta da vardır. 2, 4 ve 8 teleskop parçaları, 9 ise roket parçasıdır.'})

t(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P22",
  k="Ünite sonunda fen öğretmeni bir tanılayıcı dallanmış ağaç hazırladı. Öğrenci ilk ifadeden başlıyor; ifadeyi doğru bulursa D, yanlış bulursa Y okunu izleyerek bir çıkışa ulaşıyor.\n\n**Tüm ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?**",
  s=["4","2","3","6"],
  cel=[None,"Modelin gerçek aracın aynısı olması gerektiğini düşünen öğrenci ikinci ifadeye D der; uyduda tekerlek olmadığını bilip Y okunu izlerse 2. çıkışa ulaşır.",
       "İkinci ifadeyi doğru biçimde Y ile geçen, ancak 'Modeller deneme yapmaya yaramaz.' ifadesine D diyen öğrenci 3. çıkışa ulaşır.",
       "İlk ifadeyi yanlış sayan öğrenci alt dala geçer; çukur aynanın görevini bilmeyen öğrenci 6. çıkışa ulaşabilir."],
  coz="'Aynalı teleskopta ışığı toplayan parça çukur aynadır.' doğrudur; D okuyla 'Model, gerçek aracın her özelliğini aynen göstermelidir.' ifadesine geçilir. Bu yanlıştır; Y okuyla 'Modeller deneme yapmaya yaramaz.' ifadesine ulaşılır. O da yanlıştır (modeller denenerek geliştirilir); Y okuyla 4. çıkışa varılır. 3. çıkış en güçlü çeldiricidir; modellerin yalnız gösterim için yapıldığını, denenerek geliştirilmediğini düşünen öğrenci son adımda o yola sapar.")

t(tip="deney yorumlama",kalip="görselli",z="orta",g="P23",
  k="İki büyüteçle teleskop modeli yapan Efe, iç içe geçen karton borular sayesinde modelin boyunu değiştirebiliyor. Her boyda okulun bahçesindeki uzak bir tabelaya bakıp gördüklerini not etti.\n\n**Efe'nin tablosuna göre modelini nasıl yenilemesi en uygundur?**",
  s=["Boruları 40 cm civarında sabitlemeli ya da bu boyu kolayca bulacak bir işaret koymalıdır.",
     "Boruyu olabildiğince uzun yapmalıdır; boru uzadıkça görüntü her zaman netleşir.",
     "Boru boyunun netliği etkilemediğini düşünerek 20 cm'de bırakmalıdır.",
     "Büyüteçleri çıkarıp yalnız karton boru ile bakmalıdır."],
  cel=[None,"50 cm'de görüntü yeniden bulanıklaşmıştır; uzunluk arttıkça netlik sürekli artmaz.",
       "Tabloda 20 cm'de harfler seçilemezken 40 cm'de okunmaktadır; boy netliği etkiler.",
       "Büyüteçler olmadan model teleskop olarak çalışmaz; uzak cisim büyütülmez."],
  coz="Tabloda görüntü 20 ve 30 cm'de bulanık, 40 cm'de net, 50 cm'de yeniden bulanıktır. Demek ki netlik belirli bir boyda en iyidir; model bu boya göre ayarlanmalıdır. 'Boru uzadıkça her zaman netleşir' en güçlü çeldiricidir; 20-40 cm arasındaki artışa bakıp 50 cm satırını gözden kaçıran öğrenciyi yakalar.")

T.append({'tip': 'hata bulma',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P24',
 'k': 'Sınıftaki model yarışmasına üç öğrenci, karton rulolar ve büyüteçler kullanarak yaptıkları gözlem aracı modellerini getirdi. Yarışmanın konusu, iki gözle bakılıp '
      'uzaktaki cisimleri yakındaymış gibi gösteren dürbündü.\n'
      '\n'
      '**Hangi öğrencinin modeli dürbünü doğru temsil etmektedir?**',
 's': ['Lina', 'Toprak', 'Aras', 'Toprak ve Aras'],
 'cel': [None,
         "Toprak'ın modeli tek borulu ve iki mercekli olduğu için tek gözle bakılan teleskobu temsil eder.",
         "Aras'ın modelinde iki boru vardır, ancak mercek yoktur; uzaktaki cisimler büyütülmez.",
         "Her iki modelde de dürbünün temel özelliklerinden biri eksiktir: Toprak'ta ikinci boru, Aras'ta mercekler."],
 'coz': "Dürbün iki gözle bakılan, yan yana iki borudan oluşan ve her borusunda büyüten mercekler bulunan bir araçtır. Lina'nın modelinde iki borunun her birinde öndeki "
        "büyük ve arkadaki küçük mercek vardır. Aras'ın modeli en güçlü çeldiricidir; dış görünüşü dürbüne benzese de mercek olmadığı için gözlem aracı işlevini temsil "
        'etmez.'})

T.append({'tip': 'neden-sonuç',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P25',
 'k': 'Poyraz\'ın Ay gezici aracı modeli kum tepsisi üzerinde sergileniyor. Jüri bir görev öyküsü anlattı: "Gerçek araç bir kayaya kadar ilerledi, kayanın fotoğrafını '
      'çekti ve pilini doldurdu. Ancak kayanın dibindeki topraktan örnek alamadı."\n'
      '\n'
      '**Bu öyküde arızalanan parçayı modelde hangi işaret göstermektedir?**',
 's': ['Daire', 'Yıldız', 'Üçgen', 'Kare'],
 'cel': [None,
         'Yıldız Güneş panelini gösterir; öyküde araç pilini doldurabildiğine göre bu parça çalışmaktadır.',
         'Üçgen direğin ucundaki kamerayı gösterir; öyküde araç kayanın fotoğrafını çekebilmiştir.',
         'Kare tekerleği gösterir; öyküde araç kayaya kadar ilerleyebilmiştir.'],
 'coz': 'Öyküde araç ilerlemiş (tekerlek çalışıyor), fotoğraf çekmiş (kamera çalışıyor) ve pilini doldurmuştur (Güneş paneli çalışıyor). Yapılamayan iş örnek almadır; '
        'bunu ucunda kepçe bulunan kol yapar. Modelde telin ucundaki kaşık bu kolu temsil eder ve daireyle gösterilmiştir.',
 'kurgu': 'KG17',
 'islev': 'Öğrenci işaretlerin hangi parçayı gösterdiği bilgisini yalnız görselden alır.'})

T.append({'tip': 'karşılaştırma',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P73',
 'kurgu': 'KG12',
 'islev': 'Öğrenci bölgelerin hangi teleskoba ait olduğu ve kartlardaki özellikler bilgisini yalnız görselden alır.',
 'k': 'Sena, yerdeki aynalı bir teleskop ile uzaydaki bir teleskobun modellerini karşılaştırmak için boş bir Venn şeması hazırladı. Numaralı dört özellik kartını '
      'şemadaki K, L ve M bölgelerine yerleştirecek.\n'
      '\n'
      '**Kartların doğru yerleşimi hangisidir?**',
 's': ['K: 3, L: 1, M: 2 ve 4', 'K: 1, L: 3, M: 2 ve 4', 'K: 3, L: 1 ve 4, M: 2', 'K: 1 ve 3, L: 2, M: 4'],
 'cel': [None,
         "1 ile 3'ün yerini değiştirir; ana ayna iki teleskopta da vardır, bulut ise yalnız atmosferin altındaki teleskobu etkiler.",
         "Verilerin antenle yollanmasını ortak sayar; yerdeki teleskobun verisi Dünya'ya gönderilmez, zaten Dünya'dadır.",
         'Işık toplamayı yalnız yer teleskobuna verir ve Güneş panelini ortak sayar; uzay teleskobu da ışığı ana aynasıyla toplar.'],
 'coz': "İki teleskop da ışığı ana aynasıyla toplar, bu yüzden 1 ortak bölge L'dedir. Bulutlar atmosferin içinde olduğu için yalnız yer teleskobunu etkiler; 3, K'dedir. "
        "Güneş panelinden enerji almak ve verileri antenle Dünya'ya yollamak uzayda çalışmanın gereğidir; 2 ve 4, M'dedir."})

t(tip="karar",kalip="görselli",z="zor",g="P27",
  k="Bir araştırma ekibi Mars gezici modeli için üç tekerlek tasarımını kum ve keskin taşlarla dolu bir test alanında denedi. Kaynaklar, Mars yüzeyinin gevşek kum ve sivri kayalarla kaplı olduğunu belirtiyor.\n\n**Test görüntülerine göre ekibin modelinde kullanması gereken tasarım ve gerekçesi hangisidir?**",
  s=["2. tasarım; geniş ve tırtıklı olduğu için kuma az batar ve havası olmadığı için taşlarda patlamaz.",
     "3. tasarım; şişirilmiş lastik olduğu için taşlı zeminde en güvenli tekerlektir.",
     "1. tasarım; ince ve düz olduğu için kumun içinde en kolay ilerleyen tekerlektir.",
     "1. tasarım; kuma gömüldüğü için aracın devrilmesini önler."],
  cel=[None,"3. tasarımda sivri taş lastiğe batmış ve hava kaçmaktadır; şişirilmiş lastik keskin kayalarda patlayabilir.",
       "1. tasarım kuma derin gömülmüştür; ince tekerlek gevşek kumda saplanır.",
       "Tekerleğin kuma gömülmesi aracın ilerlemesini engeller; devrilmeyi önlemek için tasarlanmış bir özellik değildir."],
  coz="Test görüntülerinde ince tekerlek kuma derin gömülmüş, şişirilmiş lastik keskin taşla delinmiş, geniş tırtıklı metal tekerlek ise kumun üstünde kalmıştır. Mars'ın gevşek kum ve sivri kayalı yüzeyi için hem az batan hem delinmeyen 2. tasarım uygundur. 3. tasarım en güçlü çeldiricidir; Dünya'daki araçlarda yaygın olduğu için güvenli sanılır.")

T.append({'tip': 'neden-sonuç',
 'kalip': 'grafikli',
 'z': 'zor',
 'g': 'P28',
 'k': 'Ay gezici modeli geliştiren bir ekip, Ay yüzeyinin bir bölgesinde 27 gün boyunca ölçülen sıcaklık değerlerini çizgi grafiğine aktardı. Ekibin ilk modelinde araç '
      'yalnız Güneş paneliyle çalışıyor.\n'
      '\n'
      '**Grafiğe göre ekibin modelini neden yenilemesi gerekir?**',
 's': ["Yaklaşık iki hafta süren gecede panel çalışmaz ve sıcaklık -170 °C'nin altına iner; araca enerji deposu ve ısıtıcı gerekir.",
       "Gündüz sıcaklığı 0 °C'nin altına indiği için panellerin buz tutması beklenir.",
       "Ay'da gece ile gündüz birkaç saat sürdüğü için panelin kısa süre çalışmaması sorun oluşturmaz.",
       'Sıcaklık gün boyunca hiç değişmediği için yalnız panelin büyütülmesi yeterlidir.'],
 'cel': [None,
         'Grafikte gündüz değerleri 40-120 °C arasındadır; düşük sıcaklıklar gece dönemine aittir.',
         'Grafikte düşük sıcaklıklar 18. ile 27. gün arasında sürmektedir; gece birkaç saat değil, günlerce sürer.',
         'Sıcaklık 120 °C ile -175 °C arasında büyük ölçüde değişmiştir.'],
 'coz': "Grafikte sıcaklık yaklaşık 3. ile 15. gün arasında sıfırın üstünde (gündüz), 18. günden sonra -130 °C ile -175 °C arasındadır (gece). Ay'da gece yaklaşık iki "
        "hafta sürer; bu sürede panel elektrik üretmez ve araç donma tehlikesiyle karşılaşır. Bu kanıt, modele pil ve ısıtıcı eklenmesini gerektirir. 'Gece birkaç saat "
        "sürer' çeldiricisi, Dünya'daki gün uzunluğunu Ay'a taşıyan öğrenciyi yakalar."})

T.append({'tip': 'neden-sonuç',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P29',
 'k': 'Bir yaz okulunda gözlemevi maketi hazırlayan öğrenciler, gerçek bir gözlemevini gezerken teleskop her çevrildiğinde kubbenin de döndürüldüğünü gördü. Maket için '
      'gözlemevinin iki farklı duruşunu çizdiler.\n'
      '\n'
      '**Gözlemevi kubbesi hangi nedenle döndürülmektedir?**',
 's': ['Açıklığı teleskobun çevrildiği yöne getirmek için',
       'Teleskobun aynasının topladığı ışığı artırmak için',
       'Çevredeki şehir ışıklarının etkisini yok etmek için',
       'Teleskobun içindeki mercekleri soğutmak için'],
 'cel': [None,
         'Toplanan ışık miktarını kubbenin hareketine bağlar; ışık miktarı ana aynanın ya da merceğin büyüklüğüne bağlıdır.',
         'Işık kirliliğinin kubbe döndürülerek önlenebileceğini sanır; bunun için gözlemevi yerleşimden uzağa kurulur.',
         'Kubbenin dönmesini bir vantilatör gibi düşünür; kubbe yavaşça yön değiştirmek için döner, soğutma görevi yoktur.'],
 'coz': 'Çizimde kubbenin her yanı kapalıdır, yalnız dar ve uzun bir açıklığı vardır. Teleskop gökyüzünü ancak bu açıklıktan görebilir. Teleskop başka bir gök cismine '
        'çevrildiğinde kubbe de döndürülerek açıklık o yöne getirilir; kapalı yüz öne geldiğinde gözlem yapılamaz.',
 'kurgu': 'KG17',
 'islev': 'Öğrenci kubbede tek ve dar bir açıklık bulunduğu bilgisini yalnız görselden alır.'})

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P30",
  k="Elif, karton teleskop modeliyle aynı gece iki farklı yerden Ay'ın yakınındaki yıldızları gözledi.\n\n**İki gözlem karşılaştırıldığında hangi sonuca ulaşılır?**",
  s=["2. gözlemde ışık kirliliği az olduğu için daha çok yıldız görülür.",
     "1. gözlemde sokak lambaları yıldızları daha parlak gösterir.",
     "İki gözlemde de aynı sayıda yıldız görülür; çünkü model aynıdır.",
     "2. gözlemde Ay daha büyük görünür; çünkü bina yoktur."],
  cel=[None,"Yapay ışık gökyüzünü aydınlatır ve sönük yıldızları gizler; yıldızları parlak göstermez.",
       "Model aynı olsa da çevredeki yapay ışık gökyüzünün görünümünü değiştirir.",
       "Ay'ın görünen büyüklüğü gözlem yerindeki binalara bağlı değildir."],
  coz="1. gözlem çok sayıda sokak lambası ve aydınlık tabelanın olduğu şehir merkezinde, 2. gözlem ise yapı olmayan karanlık bir arazide yapılmıştır. Yapay ışık gökyüzünü aydınlatarak sönük yıldızları gizler; bu yüzden ışık kirliliğinin az olduğu 2. gözlemde daha çok yıldız görülür. 'Model aynı olduğu için sonuç aynıdır' çeldiricisi, gözlemi yalnız araca bağlayan öğrenciyi yakalar.")

# ---- görselsiz sorular
t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="I ve III",
  k="Yapay uydu modeli hazırlayacak olan Kaan, modelinde bulunması gereken parçaları belirlemek için şu notları aldı:\nI. Uydu, elektrik enerjisini Güneş panellerinden sağlar.\nII. Uydu, Dünya'nın çevresinde tekerlekleri yardımıyla ilerler.\nIII. Uydu, topladığı verileri anteni aracılığıyla Dünya'ya gönderir.\n\n**Kaan'ın notlarından hangileri gerçek uydularla uyumludur?**",
  s=ONC,
  cel=["III de doğrudur; uydular verileri antenle iletir.","II yanlıştır; uydular yörüngede tekerleksiz dolanır.",None,
       "I doğrudur; uyduların enerji kaynağı Güneş panelleridir."],
  coz="Uydular elektrik enerjisini Güneş panellerinden sağlar (I doğru) ve topladıkları verileri antenleri aracılığıyla yer istasyonlarına gönderir (III doğru). Uydular yörüngede yüzeye değmeden dolandığı için tekerlekleri yoktur; II yanlıştır. 'I ve II' çeldiricisi, uyduları gezici araçlarla karıştıran öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",sira=True,dogru="II ve III",
  k="Teleskop modelini sınıfa sunan Ece'ye arkadaşları şu yorumları yaptı:\nI. Modelin karton borusu gerçek teleskobun ışığı toplayan parçasıdır.\nII. Büyük büyüteç, gerçek teleskobun objektif merceğini temsil eder.\nIII. Model, gerçek teleskoptan küçük olsa da parçaların görevlerini gösterebilir.\n\n**Yapılan yorumlardan hangileri doğrudur?**",
  s=ONC,
  cel=["II ve III de doğrudur; ayrıca I yanlıştır.","I yanlıştır; karton boru gövdeyi temsil eder, ışık toplamaz.",
       "I yanlıştır; II ise doğrudur.",None],
  coz="Mercekli teleskopta ışığı toplayan parça objektif mercektir; modelde bunu büyük büyüteç temsil eder (II doğru). Karton boru gövdeyi temsil eder ve dışarıdan gelen ışığı keser; ışık toplamaz (I yanlış). Modeller gerçek araçtan farklı büyüklükte olabilir, önemli olan parçaların görevlerini doğru temsil etmeleridir (III doğru). 'I ve II' çeldiricisi, gövde ile objektifin görevlerini karıştıran öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",sira=True,dogru="I ve III",
  k="Mars'a gönderilecek bir gezici aracın modelini yenileyen ekip, kaynaklardan şu kanıtları topladı:\nI. Mars'ta toz fırtınaları panelleri tozla kaplayabilir.\nII. Mars'ta atmosfer olmadığı için gezici araca hiç toz ulaşmaz.\nIII. Mars'a gönderilen bir komutun araca ulaşması dakikalar sürebilir.\n\n**Bu kanıtlardan hangileri, modele \"panel temizleme düzeneği\" ve \"kendi kararını verebilen engel algılayıcı\" eklenmesini destekler?**",
  s=ONC,
  cel=["III de desteklemektedir; komut gecikmesi aracın engellere kendi tepki vermesini gerektirir.",
       "II yanlıştır; Mars'ın ince bir atmosferi ve toz fırtınaları vardır.",None,
       "II, I ile çelişir ve yanlıştır; Mars'ta toz fırtınaları olur."],
  coz="Toz fırtınalarının panelleri kaplaması (I) panel temizleme düzeneğini, komutların araca dakikalar içinde ulaşması (III) ise aracın engelleri kendisi algılayıp karar vermesini gerektirir. Mars'ın ince bir atmosferi vardır ve toz fırtınaları görülür; II yanlış bir kanıttır. 'II ve III' çeldiricisi, Mars'ı Ay gibi atmosfersiz sanan öğrenciyi yakalar.")

t(tip="görüş değerlendirme",kalip="bağlam",z="kolay",
  k="Uzay teleskoplarıyla ilgili bir söyleşide iki öğrenci şöyle konuştu:\nCan: Uzay teleskopları yıldızlara daha yakın olduğu için daha net görüntü alır.\nSu: Uzay teleskopları atmosferin bozucu etkisinin dışında olduğu için daha net görüntü alır.\n\n**Bu öğrencilerin görüşleri için hangisi doğrudur?**",
  s=["Su'nun görüşü doğru, Can'ınki yanlıştır.","Can'ın görüşü doğru, Su'nunki yanlıştır.",
     "İki öğrencinin görüşü de doğrudur.","İki öğrencinin görüşü de yanlıştır."],
  cel=[None,"Uzay teleskoplarının birkaç yüz km ya da 1,5 milyon km yükselmesi, ışık yılı uzaklıktaki yıldızlara olan uzaklığı neredeyse hiç değiştirmez.",
       "Can'ın gerekçesi yanlıştır; yakınlaşma ihmal edilecek kadar küçüktür.",
       "Su'nun görüşü doğrudur; netliği artıran asıl etken atmosferin dışında olmaktır."],
  coz="Yıldızlar ışık yılı gibi çok büyük uzaklıklardadır; teleskobun uzaya çıkması bu uzaklığı yok denecek kadar az değiştirir. Uzay teleskoplarının net görüntü almasının nedeni, atmosferdeki hava hareketlerinin, bulutların ve ışık kirliliğinin etkisinden uzak olmalarıdır; Su'nun görüşü doğrudur. 'İkisi de doğru' çeldiricisi, iki gerekçenin de mantıklı göründüğünü düşünen öğrenciyi yakalar.")

t(tip="karar",kalip="uzun şıklı",z="orta",
  k="TÜBİTAK destekli bir proje yarışmasında öğrencilerden, Ay'ın kutup bölgesindeki hiç Güneş almayan bir kraterin içini inceleyecek gezici araç modeli önermeleri istendi.\n\n**Bu görev için en uygun model önerisi hangisidir?**",
  s=["Pil ile çalışan, aydınlatma lambası ve kamerası olan, geniş tekerlekli bir gezici modeli",
     "Yalnız Güneş paneliyle çalışan, kamerası ve geniş tekerlekleri olan bir gezici modeli",
     "Kraterin üzerinde yörüngede dolanan ve tekerlekli gövdesiyle krater tabanına inen bir uydu modeli",
     "İnce tekerlekli, lambasız, kraterin kenarından dürbünle bakan bir gezici modeli"],
  cel=[None,"Kraterin içi hiç Güneş almadığı için Güneş paneli orada elektrik üretemez.",
       "Uydular yörüngede dolanır, tekerlekle yüzeye inmez; bu öneri iki aracı karıştırmaktadır.",
       "Lambasız bir araç karanlık kraterde görüntü alamaz, dürbünle krater tabanı incelenemez."],
  coz="Krater hiç Güneş almadığından enerji paneller yerine pilden sağlanmalı, karanlıkta görüntü almak için lamba ve kamera bulunmalıdır. Geniş tekerlekler gevşek tozda ilerlemeyi kolaylaştırır. 'Yalnız Güneş paneliyle çalışan' model en güçlü çeldiricidir; gezicilerde yaygın olsa da görevin geçtiği karanlık ortama uymaz.")

t(tip="neden-sonuç",kalip="uzun şıklı",z="zor",
  k="Hubble Uzay Teleskobu 1990'da fırlatıldıktan sonra görüntülerinin bulanık olduğu anlaşıldı. Ana aynanın kenarlarının çok az hatalı biçimlendirildiği belirlendi ve 1993'te astronotlar teleskoba düzeltici bir parça taktı.\n\n**Bu olay, bilimsel modellerle ilgili hangi düşünceyi en iyi destekler?**",
  s=["Yeni kanıtlar ortaya çıktığında tasarım gözden geçirilip yenilenebilir; ilk tasarım son tasarım olmak zorunda değildir.",
     "Uzaya gönderilen araçlar bir kez fırlatıldıktan sonra hiçbir şekilde değiştirilemez.",
     "Bulanık görüntünün nedeni Hubble'ın atmosferin içinde kalmasıdır; düzeltme atmosferin etkisini kaldırmıştır.",
     "Aynalı teleskoplar her zaman bulanık görüntü verir; bu nedenle mercekli teleskoplar tercih edilmelidir."],
  cel=[None,"Olayda Hubble'a astronotlar tarafından düzeltici parça takılmıştır; değişiklik yapılabilmiştir.",
       "Hubble atmosferin dışındadır; sorun atmosferden değil aynanın biçiminden kaynaklanmıştır.",
       "Bulanıklık tek bir aynanın üretim hatasından doğmuştur; aynalı teleskopların genel bir özelliği değildir."],
  coz="Hubble'ın görüntüleri (kanıt) aynada bir hata olduğunu göstermiş, bu kanıta göre teleskoba düzeltici parça takılarak sistem yenilenmiştir. Bu, bilimsel modellerin ve tasarımların yeni kanıtlara göre yenilenebileceğini gösterir. 'Bulanıklığın nedeni atmosferdir' çeldiricisi, metinde aynanın biçim hatasının açıkça belirtildiğini gözden kaçıran öğrenciyi yakalar.")

T.append({'tip': 'varsayım',
 'kalip': 'bağlam',
 'z': 'kolay',
 'kurgu': 'KG5',
 'k': "Dünya'yı izleyen bir gözlem uydusunun modelini yapan Mira, bir arızayı canlandırmak istiyor. Bu arızada uydunun panelleri ve kamerası çalışmakta, ancak anteni "
      'yer istasyonuna yönelememektedir.\n'
      '\n'
      '**Gerçek bir uyduda bu arıza olursa ne beklenir?**',
 's': ["Uydu görüntü almayı sürdürür ama görüntüler Dünya'ya ulaşmaz.",
       'Uydu elektrik üretemediği için kamerası da kısa sürede durur.',
       "Uydu yörüngesinde kalamaz ve hemen Dünya'ya düşmeye başlar.",
       "Uydu görüntüleri Güneş panelleri aracılığıyla Dünya'ya gönderir."],
 'cel': [None,
         'Antenin enerji sağladığını düşünür; elektriği Güneş panelleri üretir ve panellerin çalıştığı belirtilmiştir.',
         'Uyduyu yörüngede antenin tuttuğunu sanır; antenin durması uydunun hareketini değiştirmez.',
         'Panellere haberleşme görevi yükler; paneller yalnız ışıktan elektrik üretir, veri göndermez.'],
 'coz': 'Uydunun her parçasının ayrı bir görevi vardır: paneller elektrik üretir, kamera görüntü alır, anten veriyi yer istasyonuna iletir. Yalnız anten bozulduğunda '
        "uydu görüntü almaya devam eder; ancak bu görüntüler Dünya'ya gönderilemez."})

T.append({'tip': 'görüş değerlendirme',
 'kalip': 'bağlam',
 'z': 'zor',
 'kurgu': 'KG18',
 'k': "Ay'ı gözleyen bir grup şu kayıtları tuttu: 10 kat büyüten dürbün elde tutulunca görüntü az, 20 kat büyüten dürbün elde tutulunca çok titredi. İki dürbün de "
      'duvarın üzerine konunca titreme kalmadı. 20 kat büyütende daha çok ayrıntı görüldü.\n'
      'Zehra: 20 kat büyüten dürbün için bir üçayak yaparsak ayrıntıyı kaybetmeden titremeyi önleriz.\n'
      'Oğuz: 10 kat büyüten dürbünü elde kullanırsak titreme azalır ama gördüğümüz ayrıntı da azalır.\n'
      'Begüm: Titremenin nedeni atmosferdir; dürbünü sabitlemek sonucu değiştirmez.\n'
      '\n'
      '**Hangi öğrencilerin sözleri gözlem kayıtlarıyla uyumludur?**',
 's': ['Zehra ve Oğuz', 'Yalnız Zehra', 'Yalnız Oğuz', 'Oğuz ve Begüm'],
 'cel': [None,
         "Oğuz'un sözünü bir çözüm olmadığı için eler; oysa kayıtlarda 10 kat büyütende hem titreme hem ayrıntı daha azdır.",
         "Üçayağın denenmediğini düşünüp Zehra'yı eler; duvara konan dürbün üçayaktaki gibi sabittir ve titreme kalmamıştır.",
         'Titremeyi atmosfere bağlar; neden atmosfer olsaydı dürbün duvara konunca titreme sürerdi.'],
 'coz': 'Dürbün duvara konunca titremenin kalmaması, nedenin elin titremesi olduğunu gösterir; sabitleme işe yarar, Zehra haklı çıkar. 10 kat büyütende titreme ve '
        "ayrıntı daha azdır; Oğuz'un sözü de kayıtlara uyar. Begüm'ün açıklaması, sabitlenince titremenin bitmesiyle çelişir."})

T.append({'tip': 'deney tasarımı',
 'kalip': 'bağlam',
 'z': 'kolay',
 'kurgu': 'KG11',
 'k': 'Furkan üç özdeş kutudan birini folyoyla, birini siyah kâğıtla, birini beyaz kumaşla kaplayarak uydu gövdesi modelleri yaptı. Kutuları aynı lambanın altına, eşit '
      'uzaklığa koydu ve on dakika sonra içlerindeki sıcaklığı ölçtü.\n'
      '\n'
      "**Furkan'ın deneyi hangi soruyu yanıtlar?**",
 's': ['Uydu gövdesinin kaplaması içinin ısınmasını etkiler mi?',
       'Uydu gövdesinin büyüklüğü içinin ısınmasını etkiler mi?',
       'Uydunun ışık kaynağına uzaklığı ısınmasını etkiler mi?',
       'Uydunun ışık altında kaldığı süre ısınmasını etkiler mi?'],
 'cel': [None,
         'Gövde büyüklüğünün değiştirildiğini sanır; üç kutu özdeştir, büyüklükleri aynıdır.',
         'Uzaklığın değiştirildiğini sanır; kutular lambadan eşit uzaklığa konmuştur.',
         'Sürenin değiştirildiğini sanır; üç kutu da on dakika bekletilmiştir.'],
 'coz': 'Bir deney, yalnız değiştirilen değişkenle ilgili soruyu yanıtlar. Furkan kutuların büyüklüğünü, lambaya uzaklığını ve süreyi aynı tutmuş, yalnız kaplama '
        'malzemesini değiştirmiştir. Ölçtüğü değer iç sıcaklıktır; öyleyse kaplamanın ısınmaya etkisini araştırmaktadır.'})

t(tip="deney tasarımı",kalip="uzun şıklı",z="zor",
  k="Gözde, uydu modelindeki Güneş panelinin eğim açısının ürettiği elektriği nasıl etkilediğini araştıracak. Elinde bir lamba, bir panel, bir voltmetre ve bir açıölçer var.\n\n**Gözde'nin deneyi için en uygun plan hangisidir?**",
  s=["Lambayı panelden aynı uzaklıkta tutup paneli farklı açılara getirmek ve her açıda voltmetredeki değeri kaydetmek",
     "Paneli aynı açıda tutup lambayı panele yaklaştırıp uzaklaştırarak voltmetredeki değeri kaydetmek",
     "Hem lambanın uzaklığını hem de panelin açısını her denemede birlikte değiştirip voltmetredeki değeri kaydetmek",
     "Paneli farklı açılara getirip her açıda farklı güçte bir lamba kullanarak voltmetredeki değeri kaydetmek"],
  cel=[None,"Bu planda açı hiç değişmemektedir; uzaklığın etkisi sınanır, araştırma sorusu yanıtlanmaz.",
       "İki değişken birlikte değiştirilirse değerdeki farkın açıdan mı uzaklıktan mı kaynaklandığı ayırt edilemez.",
       "Lambanın gücü de değiştiği için iki değişken aynı anda değişmektedir."],
  coz="Araştırılan etki panelin açısı olduğundan yalnız açı değiştirilmeli; lambanın uzaklığı ve gücü sabit tutulmalıdır. Her açıda voltmetre değeri kaydedilerek açının etkisi ortaya konur. 'Hem uzaklık hem açı birlikte değişsin' çeldiricisi, daha çok değişkenin daha iyi deney olduğunu sanan öğrenciyi yakalar.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P46",
  k="Rana ve Sinan, Ay yüzeyini inceleyecek iki farklı model önerdi ve önerilerini birer çizimle sundu.\n\n**İki model karşılaştırıldığında hangisi doğru olur?**",
  s=["Rana'nın modeli geniş bir alanı uzaktan görüntüler; Sinan'ın modeli küçük bir alanda yüzeye dokunarak örnek alır.",
     "Rana'nın modeli yüzeyden örnek toplar; Sinan'ın modeli Ay'ın tamamını kısa sürede görüntüler.",
     "İki model de yüzeye inerek örnek alır; yalnız büyüklükleri farklıdır.",
     "İki model de yalnız yörüngede dolanır; aralarındaki fark kamera sayısıdır."],
  cel=[None,"Yörüngedeki uydu yüzeye dokunmaz; örnek toplayan, robot kollu gezicidir.",
       "Uydu yüzeye inmez; yalnız gezici araç yüzeyde örnek alabilir.",
       "Gezici araç yörüngede değil yüzeyde dolaşır."],
  coz="Yörüngedeki uydu yüksekten bakarak geniş bir alanı görüntüleyebilir ama yüzeye dokunamaz. Gezici araç ise yüzeyde dolaşarak dar bir alanı yakından inceler ve robot koluyla örnek alabilir. Görevleri ters veren B seçeneği en güçlü çeldiricidir; iki aracın çalıştığı yeri karıştıran öğrenciyi yakalar.")

T.append({'tip': 'hipotez sınama',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P74',
 'kurgu': 'KG10',
 'islev': 'Öğrenci çap, yük ve iniş süresi bilgisini yalnız görselden alır.',
 'k': 'Mars\'a inişi canlandıran Göktuğ, gezici modelini farklı paraşütlerle 3 m yükseklikten bıraktı. Hipotezi şöyleydi: "Çapı büyük olan paraşüt, taşıdığı yük ne '
      'olursa olsun daha uzun sürede iner."\n'
      '\n'
      '**Hangi iki denemenin karşılaştırılması bu hipotezi çürütür?**',
 's': ['K ve M', 'K ve L', 'L ve N', 'K ve N'],
 'cel': [None,
         'Yükleri eşit iki denemeyi seçer; burada büyük çaplı L daha uzun sürede indiği için hipotez desteklenir.',
         "İki büyük paraşütü karşılaştırır; 70 cm'lik N, 50 cm'lik L'den uzun sürede inmiş, yani hipoteze uymuştur.",
         'Süre farkı en büyük olan çifti çürütücü sanır; büyük çaplı N daha uzun sürede indiği için hipoteze uyar.'],
 'coz': "Hipotezi çürütmek için çapı büyük olduğu hâlde daha kısa sürede inen bir paraşüt gerekir. M'nin çapı 50 cm, K'ninki 30 cm'dir; ancak M 1,7 saniyede, K 2,0 "
        'saniyede inmiştir. Öyleyse yük de iniş süresini etkiler ve "yük ne olursa olsun" ifadesi yanlıştır. Öteki çiftlerde büyük çaplı paraşüt daha yavaş inmiştir.'})

T.append({'tip': 'neden-sonuç',
 'kalip': 'bağlam',
 'z': 'kolay',
 'k': "İzmir'de yaşayan Barış, Türkiye'nin en büyük teleskobunun Erzurum'da yaklaşık 3170 m yükseklikteki bir tepeye kurulduğunu öğrendi.\n"
      '\n'
      '**Gözlemevlerinin yüksek tepelere kurulmasının nedeni hangisidir?**',
 's': ['Işığın geçtiği atmosfer katmanı incelir, ayrıca şehir ışıklarından ve bulutlardan uzaklaşılır.',
       'Tepeye çıkınca yıldızlara olan uzaklık belirgin biçimde azalır.',
       'Yüksek yerlerde hava daha sıcak olduğu için teleskoplar daha iyi çalışır.',
       'Teleskopların büyüklüğü yalnız yüksek yerlerde artırılabilir.'],
 'cel': [None,
         'Birkaç kilometrelik yükselme, yıldızlara olan çok büyük uzaklık yanında önemsizdir.',
         'Yükseldikçe hava genellikle soğur; sıcaklık artışı gözlemevi seçiminin nedeni değildir.',
         'Teleskobun büyüklüğü kurulduğu yerin yüksekliğine bağlı değildir.'],
 'coz': 'Yükseğe çıkıldıkça ışığın geçmesi gereken hava katmanı incelir; atmosferin bozucu etkisi azalır. Ayrıca yüksek ve ıssız tepeler şehir ışıklarından ve çoğu '
        "zaman bulut katmanından uzaktır. 'Yıldızlara uzaklık azalır' çeldiricisi, yükseklik ile yıldız uzaklığını aynı ölçekte düşünen öğrenciyi yakalar."})

T.append({'tip': 'hata bulma',
 'kalip': 'bağlam',
 'z': 'zor',
 'k': 'Lina\'nın grubu uydu modelini yenilemek için bir plan yazdı: "Kanıt: Uydu Dünya\'nın gölgesine girdiğinde panelleri ışık almaz. Bu yüzden modelimizden Güneş '
      'panellerini çıkaracak, uyduyu yalnız pille çalıştıracağız."\n'
      '\n'
      '**Grubun planındaki akıl yürütme hatası hangisidir?**',
 's': ['Panel aydınlıkta işe yaradığı hâlde tümüyle kaldırılmıştır.',
       'Uydunun gölgeye hiç girmediği gözden kaçırılmıştır.',
       'Panelin gölgede de elektrik ürettiği unutulmuştur.',
       'Uydunun enerji kaynağına gerek duymadığı bilinmemektedir.'],
 'cel': [None,
         "Pek çok uydu yörüngesinin bir bölümünde Dünya'nın gölgesine girer; kanıt doğrudur.",
         'Panel elektriği ışıktan üretir; tam gölgede elektrik üretmez.',
         'Uydunun aletleri ve anteni elektrik enerjisiyle çalışır; enerji kaynağı gereklidir.'],
 'coz': 'Kanıt doğrudur, ancak yalnız gölgede geçen süre için bir sorun olduğunu gösterir. Paneller kaldırılırsa aydınlıkta enerji üretilemez ve pil bir daha dolmaz. '
        'Doğru yenileme, panelleri tutup gölgede kullanılmak üzere panellerle doldurulan bir pil eklemektir.',
 'kurgu': 'KG4'})

T.append({'tip': 'veri yorumlama',
 'kalip': 'görselli',
 'z': 'kolay',
 'g': 'P77',
 'kurgu': 'KG7',
 'islev': "Öğrenci her gözlemde Ay'ın ne kadar büyük ve ayrıntılı göründüğü bilgisini yalnız görselden alır.",
 'k': "Bir gözlem şenliğinde aynı gece Ay'a önce çıplak gözle, sonra dürbünle, en son teleskopla bakan ziyaretçiler gördüklerini çizdi. Çizimler panoya karışık sırayla "
      'asıldı.\n'
      '\n'
      '**Çizimler "çıplak göz - dürbün - teleskop" sırasına konursa hangi dizilim elde edilir?**',
 's': ['2 - 3 - 1', '1 - 3 - 2', '3 - 2 - 1', '2 - 1 - 3'],
 'cel': [None,
         'Ayrıntının çıplak gözde en çok olduğunu sanıp sıralamayı tersinden kurar.',
         "Ay'ın küçük göründüğü çizimi dürbüne verir; dürbün Ay'ı çıplak göze göre daha büyük gösterir.",
         'Dürbün ile teleskobu karıştırır; krater kenarlarını ve gölgeleri en ayrıntılı gösteren araç teleskoptur.'],
 'coz': 'Büyütme arttıkça Ay daha büyük ve ayrıntılı görünür. 2. çizimde Ay küçüktür, kraterler seçilmez: çıplak göz. 3. çizimde Ay büyümüş, büyük kraterler nokta gibi '
        'belirmiştir: dürbün. 1. çizimde kraterlerin kenarları ve gölgeleri görülür: teleskop.'})

t(tip="olumsuz kök",kalip="uzun şıklı",z="zor",
  k="Bir öğretmen, öğrencilerin hazırladığı gözlem aracı modellerini değerlendirirken \"yeni kanıta göre yenileme\" ölçütünü kullanıyor.\n\n**Aşağıdaki çalışmalardan hangisi bu ölçüte örnek <u>değildir</u>?**",
  s=["Modelini daha parlak bir renge boyayarak sergide dikkat çekmesini sağlamak",
     "Kum tepsisinde saplanan gezici modelinin tekerleklerini genişletmek",
     "Uydunun gölgede enerji alamadığını öğrenince modele pil bölmesi eklemek",
     "Boru içindeki yansımaların görüntüyü bozduğunu görünce boruyu içten siyaha boyamak"],
  cel=[None,"Saplanma bir deneme sonucudur (kanıt); tekerleğin genişletilmesi bu kanıta dayalı yenilemedir.",
       "Gölgede enerji alınamaması bir kanıttır; pil eklenmesi bu kanıta dayanır.",
       "Görüntünün bozulması bir gözlem sonucudur; iç yüzeyin siyaha boyanması bu kanıta dayalı bir değişikliktir."],
  coz="Kanıta göre yenilemede model, bir deneme, gözlem ya da kaynaktan elde edilen bilgiye dayanarak değiştirilir. Tekerlek genişletme, pil ekleme ve iç yüzeyi siyaha boyama birer kanıta dayanır. Modeli dikkat çeksin diye boyamak ise görünüşle ilgili bir değişikliktir; hiçbir bilimsel kanıta dayanmaz. Boruyu siyaha boyama seçeneği en güçlü çeldiricidir, çünkü iki seçenekte de boyama vardır; fark, birinin kanıta dayanmasıdır.")

T.append({'tip': 'D-Y değerlendirme',
 'kalip': 'görselli',
 'z': 'orta',
 'g': 'P44',
 'k': 'Defne, uzay gözlem araçlarıyla ilgili beş ifadeyi doğru (D) ya da yanlış (Y) olarak işaretleyip bir çalışma kâğıdına yazdı.\n'
      '\n'
      "**Defne'nin çalışma kâğıdında yanlış işaretlediği ifadeler hangileridir?**",
 's': ['2 ve 4', '1 ve 2', '3 ve 4', '4 ve 5'],
 'cel': [None,
         '1. ifade doğrudur; bulutlar yer teleskoplarının görüşünü engeller ve Defne bunu doğru işaretlemiştir.',
         '3. ifade doğrudur; gezici araçların robot kolları örnek toplar.',
         '5. ifade doğrudur; yapay uydular enerjiyi Güneş panellerinden sağlar.'],
 'coz': 'Dürbün iki borulu ve iki gözle bakılan bir araçtır; 2. ifade yanlış olduğu hâlde D işaretlenmiştir. Uzay teleskopları atmosferin dışında olduğu için şehir '
        "ışıklarının oluşturduğu ışık kirliliğinden etkilenmez; 4. ifade doğru olduğu hâlde Y işaretlenmiştir. Diğer ifadeler doğru işaretlenmiştir. '1 ve 2' "
        'çeldiricisi, bulutların yer teleskoplarını etkilemediğini sanan öğrenciyi yakalar.'})

t(tip="görüş değerlendirme",kalip="uzun şıklı",z="kolay",
  k="Mete ile Nehir, okul bahçesinden gökyüzü gözlemi için dürbün mü teleskop mu kullanacaklarını tartışıyor. Amaçları Jüpiter'in uydularını ayırt etmek.\n\n**Hangi görüş bu amaca en uygundur?**",
  s=["Teleskop daha çok büyütüp daha çok ışık topladığı için uyduları ayırt etmede daha uygundur.",
     "Dürbün iki gözle bakıldığı için her zaman teleskoptan daha ayrıntılı gösterir.",
     "Çıplak gözle bakmak, araçların bozucu etkisi olmadığı için en iyisidir.",
     "Jüpiter'in uydularını görmek için yalnız uzay teleskopları kullanılabilir."],
  cel=[None,"İki gözle bakmak rahatlık sağlar, ancak ayrıntı büyütmeye ve toplanan ışığa bağlıdır.",
       "Çıplak gözle Jüpiter'in uyduları gezegenden ayrı seçilemez.",
       "Jüpiter'in büyük uyduları küçük yer teleskoplarıyla bile görülebilir."],
  coz="Jüpiter'in uyduları gezegene çok yakın ve sönük göründüğü için ayırt edilebilmeleri için daha çok büyütme ve ışık toplama gerekir; teleskop bu iki yönden dürbünden üstündür. 'Dürbün her zaman daha ayrıntılı gösterir' çeldiricisi, iki gözle bakmanın sağladığı rahatlığı ayrıntıyla karıştıran öğrenciyi yakalar.")

T.append({'tip': 'karşılaştırma',
 'kalip': 'bağlam',
 'z': 'orta',
 'k': 'Ömer iki teleskop modeli yaptı. Mercekli modelde karton boru, büyük büyüteç ve küçük büyüteç; aynalı modelde karton kutu, çukur makyaj aynası, küçük düz ayna ve '
      'yine küçük büyüteç kullandı. Şimdi iki modelde aynı optik görevi yapan, ancak farklı malzemeyle temsil edilen parçaları arıyor.\n'
      '\n'
      "**Ömer'in aradığı ortak görev hangisidir?**",
 's': ['Gök cisminden gelen ışığı toplamak', 'Oluşan görüntüyü göze büyüterek iletmek', 'Toplanan ışığın yönünü yana çevirmek', 'Boruya yandan sızan ışığı engellemek'],
 'cel': [None,
         'Görev iki modelde de vardır; ancak ikisinde de aynı malzeme, küçük büyüteç kullanılmıştır.',
         'Bu görevi yalnız aynalı modeldeki küçük düz ayna yapar; mercekli modelde karşılığı yoktur.',
         'Bu işi gövde (boru ya da kutu) yapar; gövde ışığın toplanmasında ya da görüntünün oluşmasında görev alan optik bir parça değildir.'],
 'coz': 'Işığı mercekli modelde büyük büyüteç, aynalı modelde çukur makyaj aynası toplar: görev aynı, malzeme farklıdır. Görüntüyü büyütme görevini iki modelde de küçük '
        'büyüteç yaptığı için malzeme aynıdır. Işığın yönünü çevirme yalnız aynalı modelde vardır.',
 'kurgu': 'KG1'})

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

O.append({'tip': 'model değerlendirme',
 'z': 'orta',
 'g': 'P31',
 'k': "Tuna'nın masasındaki teleskop modelinde parçalar işaretlerle gösterilmiştir. Tuna, modelle uzaktaki bir saat kulesine baktığında görüntünün bulanık olduğunu ve "
      'boruya yandan ışık sızdığını fark etti.',
 'p': [('Yıldız ve üçgenle gösterilen parçaların gerçek teleskopta neyi temsil ettiğini ve görevlerini yazınız.',
        'Yıldız: objektif mercek; gök cisminden gelen ışığı toplar. Üçgen: göz merceği; oluşan görüntüyü büyüterek göze iletir.',
        4,
        'İki parçayı adlandırıp görevlerden yalnız birini doğru yazan öğrenciye 3 puan; yalnız adları doğru yazana 2 puan; görevleri ters eşleştirene 1 puan verilir.'),
       ('Görüntünün bulanıklığını gidermek için daire ile gösterilen parçanın nasıl kullanılması gerektiğini nedeniyle açıklayınız.',
        'İç boruyu ileri geri kaydırarak iki mercek arasındaki uzaklığı değiştirmeli ve görüntünün net olduğu konumu bulmalıdır.',
        3,
        "Kaydırma yapılacağını yazıp amacın mercekler arası uzaklığı ayarlamak olduğunu belirtmeyen öğrenciye 2 puan; yalnız 'boruyu ayarlar' yazana 1 puan verilir."),
       ('Kare ile gösterilen malzemeyle modelde yapılabilecek bir yenilemeyi, dayandığı kanıtı belirterek açıklayınız.',
        'Siyah kâğıdı borunun içine ve ek yerlerine kaplayarak yandan sızan ışığı ve iç yansımaları önler; kanıt, boruya yandan ışık sızdığının gözlenmesidir.',
        3,
        "Siyah kâğıdın boruya kaplanacağını yazıp dayandığı kanıtı belirtmeyen öğrenciye 2 puan; yalnız 'boyanır' yazana 1 puan verilir.")]})

O.append({'tip': 'deney yorumlama',
 'z': 'orta',
 'g': 'P32',
 'k': 'Bir ekip, Ay gezici modeli için üç tekerlek türünü düz, kumlu ve taşlı zeminlerde denedi. Her denemede model aynı pil ve aynı sürede çalıştırıldı, gidilen yol '
      'ölçüldü.',
 'p': [('Tablodaki verilere göre düz zeminde ve kumlu zeminde en uzun yolu giden tekerlekleri belirleyiniz.',
        'Düz zeminde ince, düz plastik tekerlek (120 cm); kumlu zeminde geniş, tırtıklı lastik tekerlek (95 cm).',
        2,
        'İki zeminden yalnız biri için doğru tekerleği yazan öğrenciye 1 puan verilir.'),
       ('Ay yüzeyi gevşek toz ve taşlarla kaplıdır. Ekibin seçmesi gereken tekerleği tablodaki iki veriyle gerekçelendirerek belirleyiniz.',
        'Geniş, tırtıklı lastik tekerlek seçilmelidir; kumlu zeminde 95 cm ve taşlı zeminde 90 cm ile en uzun yolu bu tekerlek gitmiştir.',
        4,
        'Doğru tekerleği seçip yalnız bir zeminin verisini gerekçe gösteren öğrenciye 3 puan; doğru tekerleği gerekçesiz seçene 1 puan verilir. Düz zemin verisine '
        'dayanarak ince tekerleği seçen öğrenciye puan verilmez.'),
       ('Bu deneyde sabit tutulan iki değişkeni yazınız ve neden sabit tutulduklarını açıklayınız.',
        'Pil (enerji kaynağı) ve çalışma süresi sabit tutulmuştur; böylece gidilen yoldaki farkın yalnız tekerlek türünden ve zeminden kaynaklandığı söylenebilir.',
        4,
        'İki değişkeni doğru yazıp nedenini açıklamayan öğrenciye 2 puan; bir değişkeni gerekçesiyle yazana 2 puan; yalnız bir değişkeni yazana 1 puan verilir.')]})

O.append({'tip': 'deney tasarlama',
 'z': 'zor',
 'k': "Ay'a inecek bir aracın modelini yapan Sarp, iniş sırasında içteki hassas aletleri en iyi koruyacak dış kaplamayı bulmak istiyor. Elinde birbirine eş çiğ "
      'yumurtalar, eş büyüklükte kutular, pamuk, balonlu naylon, köpük ve metre var. Kutunun içine konan yumurtayı kaplama malzemesiyle saracaktır.',
 'p': [("Sarp'ın deneyindeki bağımsız değişkeni, bağımlı değişkeni ve sabit tutulması gereken bir değişkeni yazınız.",
        'Bağımsız değişken: yumurtayı saran kaplama malzemesinin türü. Bağımlı değişken: yumurtanın çatlayıp çatlamaması ya da çatlamadan bırakılabildiği en büyük '
        'yükseklik. Sabit tutulan: bırakma yüksekliği, kutunun büyüklüğü, kaplamanın kalınlığı ya da zemin.',
        3,
        'Her doğru değişken 1 puandır. Kaplama türünü bağımlı, yumurtanın durumunu bağımsız değişken diye yazan ve bir sabit değişken veren cevap 2 puan alır.'),
       ('Kaplamaları karşılaştıracak deneyin adımlarını sırasıyla yazınız.',
        'Her yumurta aynı kalınlıkta farklı bir malzemeyle sarılıp eş kutulara konur. Kutular aynı yükseklikten aynı zemine bırakılır. Yumurtalar incelenir; sağlam '
        'kalanlar için yükseklik eşit aralıklarla artırılır. Her yükseklikte sonuç tabloya yazılır ve deneme tekrarlanır.',
        4,
        'Eş yumurta ve aynı yükseklikle karşılaştırma yapan ancak kayıt ya da tekrar belirtmeyen plan 3 puan; kaplamaları farklı yüksekliklerden bırakan plan 1 puan; '
        'yalnız "yumurtayı atar, bakar" yazan cevap 1 puan alır.'),
       ('Bu modelde yumurtanın ve kaplamanın gerçek iniş aracında neyi temsil ettiğini açıklayınız.',
        'Yumurta, aracın içindeki kırılabilecek hassas aletleri (kamera, bilgisayar gibi) temsil eder. Kaplama, çarpmanın etkisini azaltan iniş koruma sistemini (iniş '
        'takımı, hava yastığı gibi) temsil eder.',
        3,
        'Yumurta için doğru karşılık 1 puan, kaplama için doğru karşılık 1 puan, kaplamanın çarpma etkisini azalttığını belirtmek 1 puandır.')]})

O.append({'tip': 'veri yorumlama',
 'z': 'orta',
 'g': 'P34',
 'k': 'Asya, uydu modelinin Güneş panelini sabit bir lambanın karşısında farklı açılara getirerek paneldeki gerilimi ölçtü. Grafikte 0°, lamba ışığının panel yüzeyini '
      'yalayıp geçtiği (panelin ışığa yan döndüğü) durumu; 90° ise ışığın panel yüzeyine dik geldiği durumu gösterir.',
 'p': [('Grafiğe göre en yüksek gerilimin elde edildiği açıyı ve bu gerilimin değerini belirleyiniz.',
        "90°'de; yaklaşık 2,1 V.",
        2,
        'Açıyı doğru okuyup gerilimi yanlış okuyan ya da gerilimi doğru okuyup açıyı yazmayan öğrenciye 1 puan verilir.'),
       ("Açı 0°'den 45°'ye çıkarken gerilimin nasıl değiştiğini grafikteki değerleri kullanarak açıklayınız.",
        "Gerilim artmıştır: 0°'de 0,2 V, 15°'de 0,6 V, 30°'de 1,1 V, 45°'de 1,5 V ölçülmüştür. Işık panele dike yaklaştıkça panel daha çok ışık alır.",
        3,
        "'Artar' deyip grafikten değer vermeyen öğrenciye 1 puan; yalnız iki değer vererek artışı gösteren öğrenciye 2 puan verilir."),
       ("Asya, gerçek uydularda panellerin motorlarla Güneş'e doğru döndürüldüğünü öğrendi. Bu kanıta göre modelde yapılması gereken yenilemeyi grafikten bir gerekçeyle "
        'yazınız.',
        'Paneli döndürülebilir bir eksene (ör. çubuk ve dönen kapak) bağlamalı, böylece panel ışığı her zaman dik alacak konuma getirilebilir; grafik, açının gerilimi '
        '0,2 V ile 2,1 V arasında değiştirdiğini göstermektedir.',
        4,
        "Döndürülebilir bağlantı önerip gerekçe yazmayan öğrenciye 2 puan; gerekçeyi yazıp yenilemeyi belirsiz bırakan ('paneli düzeltir' gibi) öğrenciye 1 puan "
        'verilir.')]})

O.append({'tip': 'model açıklama',
 'z': 'zor',
 'g': 'P33',
 'k': 'Bilim şenliğinde sergilenen James Webb Uzay Teleskobu maketinin bazı parçaları işaretlerle gösterilmiştir. Maketi hazırlayan grup, "Webb kızılötesi gözlem yapar '
      've roketle tek parça hâlinde fırlatılamayacak kadar büyüktür." bilgisini kullanmıştır.',
 'p': [('Yıldızla gösterilen katlanmış kanat parçasının maketin tasarımına hangi kanıta göre eklendiğini açıklayınız.',
        "Webb'in aynası roketin yük bölmesine tek parça sığmayacak kadar büyüktür; ayna fırlatmada katlanır, uzayda açılır. Kanat bu katlanmayı temsil eder.",
        4,
        "Katlanmanın amacını (sığma) yazıp uzayda açılmayı belirtmeyen öğrenciye 3 puan; yalnız 'ayna büyüktür' yazan öğrenciye 1 puan verilir."),
       ('Üçgenle gösterilen katmanların, daireyle gösterilen lamba ile ayna arasında durmasının nedenini açıklayınız.',
        "Üçgendeki katmanlar Güneş kalkanıdır; lamba Güneş'i temsil eder. Kalkan Güneş ile ayna arasında durmalıdır ki ayna gölgede kalsın ve kızılötesi gözlem için "
        'soğuk kalsın.',
        4,
        "Kalkanın görevini yazıp konum ilişkisini açıklamayan öğrenciye 2 puan; yalnız 'lamba Güneş'tir' yazana 1 puan verilir."),
       ('Bu maketin gerçek teleskoba göre bir sınırlılığını yazınız.',
        'Örneğin: Maket ışık toplayıp görüntü oluşturamaz; ayna gerçek yansıtıcı değildir; ölçüleri ve malzemesi gerçek teleskoptan çok farklıdır.',
        2,
        "Sınırlılık yerine maketin bir özelliğini (ör. 'altıgen parçalardan oluşur') yazan öğrenciye puan verilmez; sınırlılığı belirsiz yazan ('gerçek değildir') "
        'öğrenciye 1 puan verilir.')]})

O.append({'tip': 'karar verme',
 'z': 'orta',
 'g': 'P36',
 'k': 'Gençlik ve Spor İl Müdürlüğü, öğrenciler için kurulacak bir gözlemevine dört aday yer belirledi. Aday yerler, yükseklikleri ve çevreleriyle birlikte haritada '
      'gösterilmiştir.',
 'p': [('Haritaya göre K yerinin gözlemevi için uygun olup olmadığını iki gerekçeyle değerlendiriniz.',
        "K uygun değildir. Şehre çok yakındır ve şehir ışığının yayıldığı alanın içindedir (ışık kirliliği); ayrıca yüksekliği yalnız 300 m'dir.",
        3,
        'Uygun olmadığını yazıp bir gerekçe gösteren öğrenciye 2 puan; gerekçesiz "uygun değildir" yazan öğrenciye 1 puan verilir.'),
       ('L ve M yerlerinden hangisinin daha uygun olduğunu haritadaki bilgilere dayanarak açıklayınız.',
        "L daha uygundur. L ile M'nin yüksekliği birbirine yakındır (2500 m ve 2400 m); ancak L şehir ışıklarından uzaktayken M, ışığın yayıldığı alanın kenarına "
        'yakındır.',
        4,
        "L'yi seçip yalnız yükseklikten söz eden öğrenciye 2 puan; L'yi gerekçesiz seçene 1 puan verilir."),
       ('"Şehirden uzak olan her yer gözlemevi için uygundur." görüşünü N yerinin özelliklerini kullanarak değerlendiriniz.',
        "Görüş yanlıştır. N şehirden uzaktır, ancak yanında göl vardır ve sık sis oluşur; sis gökyüzünü kapatır. Ayrıca N'nin yüksekliği 1100 m ile L'den azdır.",
        3,
        'Görüşün yanlış olduğunu yalnız sisle ya da yalnız yükseklikle açıklayan öğrenciye 2 puan; gerekçesiz "yanlıştır" yazan öğrenciye 1 puan verilir.')]})

O.append({'tip': 'hata bulma',
 'z': 'zor',
 'g': 'P75',
 'k': 'Bir grup, Ay gezici aracı modelini denedi ve her denemeden sonra modelde bir değişiklik yaptı. Grubun yenileme raporu tabloda verilmiştir. Öğretmen, bazı '
      'değişikliklerin elde edilen kanıta uymadığını söyledi.',
 'p': [('Raporda kanıta uygun olan iki değişikliği nedenleriyle yazınız.',
        '1 ve 3 uygundur. Yüksek direk kameranın engellerin arkasını görmesini sağlar. Kapak, kumun tekerlek bağlantılarına girmesini önler.',
        3,
        'Yalnız numaraları doğru yazan cevap 1 puan; iki numarayla birlikte bir neden yazan ya da tek değişikliği nedeniyle yazan cevap 2 puan alır.'),
       ('Kanıta uymayan iki değişikliği, yerlerine yapılması gerekeni yazarak düzeltiniz.',
        '2: Panel sayısını artırmak karanlıkta işe yaramaz; aydınlıkta panellerle doldurulan bir pil eklenmelidir. 4: Kolu uzatmak devrilmeyi artırır; kol kısaltılmalı, '
        'gövdenin arkasına ağırlık konmalı ya da tekerlek aralığı genişletilmelidir.',
        4,
        'Her satır için hatayı belirtmek 1 puan, uygun düzeltmeyi yazmak 1 puandır. Pil önerip bunun panellerle doldurulacağını yazmayan cevap 2. satırdan yine 2 puan '
        'alır.'),
       ('Düzelttiğiniz 4. değişikliğin işe yarayıp yaramadığını gösterecek bir deneme planlayınız.',
        'Yenilenen model aynı zemine konur, kola aynı taş kaldırtılır ve aracın devrilip devrilmediğine bakılır; sonuç ilk denemeyle karşılaştırılır.',
        3,
        'Aynı taşla yeniden denemeyi yazıp ilk denemeyle karşılaştırmayan cevap 2 puan; taşı ya da zemini değiştiren, yalnız "yine dener" diyen cevap 1 puan alır.')]})

O.append({'tip': 'görüş değerlendirme',
 'z': 'orta',
 'g': 'P35',
 'k': 'Fen dersinde üç öğrenci, haberleşme ve gözlem görevi yapacak birer uydu modelini küçük bir Dünya küresinin üzerine astı.',
 'p': [('Hangi modelin gerçek bir gözlem ve haberleşme uydusunu en iyi temsil ettiğini iki özelliğine dayanarak açıklayınız.',
        "Kuzey'in modeli; Güneş panelleri vardır, anteni ve kamerası Dünya'ya dönüktür.",
        3,
        "Kuzey'i seçip gerekçede yalnız bir özelliği yazan öğrenciye 2 puan; gerekçesiz seçene 1 puan verilir."),
       ("Irmak ve Batu'nun modellerindeki eksik ya da hatalı yönleri yazınız.",
        "Irmak'ın modelinde Güneş paneli yoktur; uydu enerji sağlayamaz. Batu'nun modelinde anten ve kamera Dünya'nın ters yönüne bakar; Dünya'yı gözleyemez ve yer "
        'istasyonuyla haberleşemez.',
        4,
        'İki modelden yalnız birinin hatasını doğru açıklayan öğrenciye 2 puan; Batu için yalnız anteni ya da yalnız kamerayı belirten öğrenciye o kısım için 1 puan '
        'verilir.'),
       ('Irmak, "Modelime pil koydum, panele gerek yok." diyor. Bu görüşü değerlendiriniz.',
        'Görüş eksiktir. Uydular yıllarca çalışır; pil tek başına bu süre boyunca yetmez. Pil, panellerle doldurularak özellikle gölgede kalınan süreler için '
        'kullanılır.',
        3,
        "Görüşün yanlış olduğunu söyleyip yalnız 'pil biter' yazan öğrenciye 2 puan; gerekçesiz itiraz edene 1 puan verilir.")]})

o(tip="deney tasarlama",z="zor",g="P37",
  k="Ay'daki kraterlerin kenarları eğimlidir. Eylem'in grubu, gezici modelinin tırmanabildiği en büyük eğimi bulmak ve modelini buna göre geliştirmek istiyor. Grubun kullanabileceği malzemeler düzenekte görülmektedir.",
  p=[("Grubun bu araştırmadaki bağımsız ve bağımlı değişkenini yazınız.",
      "Bağımsız değişken: rampanın eğimi (açısı). Bağımlı değişken: modelin rampayı tırmanıp tırmanamadığı ya da tırmanabildiği yol.",3,
      "Değişkenlerden yalnız birini doğru yazan öğrenciye 1 puan; değişkenleri doğru adlandırıp bağımsız-bağımlı sırasını ters veren öğrenciye 2 puan verilir."),
     ("Deneyin nasıl yapılacağını adım adım yazınız.",
      "Rampa önce az eğimle kurulur, model en alttan çalıştırılır ve tırmanıp tırmanamadığı not edilir. Kitap eklenerek eğim azar azar artırılır ve her eğimde açıölçerle açı okunup deneme tekrarlanır. Modelin tırmanamadığı ilk açıdan önceki açı kaydedilir. Zemin (zımpara) ve pil her denemede aynı tutulur.",4,
      "Eğimi artırarak deneme yapmayı içeren ama sabit tutulacakları belirtmeyen plana 3 puan; yalnız 'rampaya koyar, bakar' biçimindeki plana 1 puan verilir."),
     ("Model belirli bir eğimde kaymaya başlıyorsa, tekerleklerde yapılabilecek bir yenilemeyi gerekçesiyle öneriniz.",
      "Tekerleklere tırtıklı ya da kauçuk kaplama eklenebilir; tırtıklar zeminle tutunmayı artırarak kaymayı azaltır.",3,
      "Yenilemeyi yazıp gerekçeyi açıklamayan öğrenciye 2 puan; yalnız 'tekerlek değiştirilir' yazana 1 puan verilir.")])

O.append({'tip': 'model açıklama',
 'z': 'orta',
 'g': 'P39',
 'k': 'Bilim şenliğinde iki öğrenci, ters çevrilmiş ve içi folyo kaplı bir şemsiyeden yaptıkları radyo teleskobu modelini sunuyor. Lamba çanağın içine tutuluyor, '
      'şemsiyenin önündeki küçük kaba bir termometre bağlı.',
 'p': [('Modelde şemsiyenin, lambanın ve küçük kabın gerçekte neyi temsil ettiğini yazınız.',
        'Şemsiye: radyo teleskobunun çanağı; lamba: gök cisminden gelen dalgalar; küçük kap: çanağın odağındaki alıcı.',
        3,
        'Üç eşleştirmeden ikisini doğru yapan öğrenciye 2 puan, birini doğru yapana 1 puan verilir.'),
       ('Şemsiyenin içinin folyo ile kaplanmasının nedenini, gerçek çanakla ilişki kurarak açıklayınız.',
        'Folyo parlak, yansıtıcı bir yüzeydir; gelen ışığı yansıtarak odaktaki alıcıda toplar. Gerçek çanak da gelen dalgaları yansıtıp alıcıda toplar.',
        3,
        'Folyonun yansıttığını yazıp odakta toplanmaya değinmeyen öğrenciye 2 puan verilir.'),
       ('Öğretmen, "Büyük çanak, küçük çanaktan daha çok enerji toplar mı?" diye sordu. Bu soruyu modelle sınayacak, tek değişkenli bir deney tasarlayınız.',
        'Aynı lamba aynı uzaklıktan, farklı büyüklükte iki folyo kaplı şemsiyeye tutulur; termometre her şemsiyenin odağına konur. Aynı sürede ölçülen sıcaklık '
        'artışları karşılaştırılır; daha büyük çanakta artış fazlaysa daha çok enerji toplandığı söylenir.',
        4,
        "Farklı büyüklükte çanak kullanıp ölçmeyi öneren ama lamba uzaklığı ya da sürenin sabit tutulmasını belirtmeyen öğrenciye 3 puan; yalnız 'büyük şemsiye "
        "kullanılır' yazana 1 puan verilir.")]})

O.append({'tip': 'görüş değerlendirme',
 'z': 'kolay',
 'k': 'Bir şehir, gençler için yeni bir teleskop yaptıracaktır. Proje toplantısında iki öğrenci şöyle konuştu:\n'
      'Cemre: "Uzay teleskopları her bakımdan üstündür; artık yere teleskop kurmaya gerek yok."\n'
      'Alp: "İkisinin üstünlükleri farklıdır. Yerdeki teleskoba parça takmak kolaydır, uzaydaki ise atmosferden etkilenmez."',
 'p': [('Hangi öğrencinin görüşünün daha iyi desteklendiğini gerekçesiyle açıklayınız.',
        'Alp\'in görüşü daha iyi desteklenir; iki teleskop türünün de üstün ve zayıf yönleri vardır. Cemre "her bakımdan" diyerek bakım, maliyet ve büyüklük gibi '
        'yönleri göz ardı eder.',
        3,
        "Alp'i seçip gerekçede yalnız tek bir teleskop türünün üstünlüğünü yazan cevap 2 puan; gerekçesiz Alp'i seçen cevap 1 puan alır."),
       ('Yer ve uzay teleskoplarının, konuşmalarda geçmeyen birer üstünlüğünü yazınız.',
        'Yer teleskobu: Daha büyük aynayla yapılabilir, daha ucuzdur, roketle taşınması gerekmez. Uzay teleskobu: Bulut, gece-gündüz ve şehir ışığı gözlemini '
        'engellemez.',
        3,
        'Teleskoplardan yalnız biri için doğru üstünlük yazan cevap 2 puan alır. Konuşmadaki bakım kolaylığını ya da atmosferden etkilenmemeyi yineleyen bölüm puan '
        'almaz.'),
       ('Öğrencilerin her yıl yeni bir kamera takıp deneyeceği bir teleskobun yere mi uzaya mı kurulması gerektiğine karar vererek nedenini yazınız.',
        'Yere kurulmalıdır; her yıl parça değiştirmek için teleskoba kolayca ulaşılabilmelidir. Uzaya her seferinde roketle gitmek gerekir.',
        2,
        'Yer teleskobunu seçip nedenini parça değiştirme gereğiyle ilişkilendirmeyen cevap 1 puan alır.')]})

O.append({'tip': 'veri yorumlama',
 'z': 'orta',
 'g': 'P40',
 'k': 'Bir grup, uydu modelini geliştirmek için öğretmenlerinden dört kanıt kartı aldı. Grubun ilk modelinde yalnız kutu biçiminde bir gövde ve gövdenin bir yüzüne '
      'yapıştırılmış kamera vardı.',
 'p': [('1. ve 3. kanıt kartlarına göre modelde yapılması gereken değişiklikleri yazınız.',
        "1. kart: Kamera, Dünya modeline bakan yüze yerleştirilmelidir. 3. kart: Modele anten eklenmeli ve anten de Dünya'ya yöneltilmelidir.",
        4,
        'İki karttan yalnız birine göre doğru değişikliği yazan öğrenciye 2 puan; anteni ekleyip yönünü belirtmeyen öğrenciye o kısım için 1 puan verilir.'),
       ('2. kanıt kartına göre modele eklenmesi gereken parçaları nedeniyle açıklayınız.',
        "Güneş panelleri eklenmelidir; ayrıca gölgede kalınan süre için panellerle doldurulan bir pil bulunmalıdır. Uydu yıllarca çalıştığından enerji Güneş'ten "
        'sağlanmalıdır.',
        3,
        'Yalnız Güneş paneli ekleyen öğrenciye 2 puan; yalnız pil ekleyene 1 puan verilir.'),
       ('4. kanıt kartının modelin gövdesi için malzeme seçimini nasıl etkileyeceğini açıklayınız.',
        'Gövde, ısıyı yansıtan ya da yalıtan bir malzemeyle (ör. folyo) kaplanmalıdır; böylece gerçek uydunun aşırı ısınma ve soğumaya karşı korunması temsil edilir.',
        3,
        "Kaplama önerip amacını açıklamayan öğrenciye 2 puan; yalnız 'dayanıklı malzeme' yazana 1 puan verilir.")]})

O.append({'tip': 'model yenileme',
 'z': 'kolay',
 'g': 'P76',
 'k': 'Ilgaz, iki karton boruyu yan yana takarak bir dürbün modeli yaptı. Boruların arasındaki uzaklığı değiştirerek modele önce kendisi, sonra kardeşi baktı. İyi '
      'ayarlanmış bir dürbünde iki göz tek bir daire görür. Ilgaz gözlemlerini tabloya yazdı.',
 'p': [('Ilgaz ve kardeşi için en uygun boru aralıklarını tablodan belirleyiniz.',
        'Ilgaz için 6 cm, kardeşi için 5 cm uygundur; bu aralıklarda tek daire görmüşlerdir.',
        2,
        'Yalnız bir kişi için doğru aralığı yazan cevap 1 puan alır.'),
       ('Aynı dürbünü ikisinin de kullanabilmesi için modelde yapılması gereken yenilemeyi kanıta dayanarak açıklayınız.',
        'Borular birbirine sabit yapıştırılmamalı, araları menteşe ya da kayan bir bağlantıyla 5 cm ile 6 cm arasında ayarlanabilmelidir; çünkü iki kardeş tek daireyi '
        'farklı aralıklarda görmektedir.',
        4,
        'Ayarlanabilir bağlantı önerip tablodaki farkı kanıt göstermeyen cevap 2 puan; iki aralığın farklı olduğunu yazıp yenileme önermeyen cevap 2 puan; aralığı 5,5 '
        "cm'de sabitlemeyi öneren cevap 1 puan alır."),
       ('Yenilenen modelin işe yarayıp yaramadığını sınayacak bir deneme yazınız.',
        "Model önce 6 cm'ye ayarlanıp Ilgaz, sonra 5 cm'ye ayarlanıp kardeşi bakar; ikisi de tek daire görüyorsa yenileme başarılıdır. Göz aralığı farklı başka "
        'kişilerle de denenebilir.',
        3,
        'İki kişiye baktırıp başarı ölçütünü (tek daire görme) yazmayan cevap 2 puan; yalnız "bir daha bakar" yazan cevap 1 puan alır.')]})

o(tip="deney tasarlama",z="zor",g="P41",
  k="Melek, ışık kirliliği modelini iki durumda fotoğrafladı: oda lambası kapalıyken ve açıkken. İki fotoğraf aynı karttan, aynı uzaklıktan çekilmiştir.",
  p=[("İki fotoğrafı karşılaştırarak bir gözlem ve bu gözleme dayanan bir sonuç yazınız.",
      "Gözlem: Lamba kapalıyken kartondaki yıldızların neredeyse tamamı, açıkken yalnız birkaçı görülmektedir. Sonuç: Ortamdaki yapay ışık arttıkça görülebilen yıldız sayısı azalır.",3,
      "Gözlemi doğru yazıp sonucu yazmayan ya da yalnız sonucu yazan öğrenciye 1 puan verilir."),
     ("Melek, deneyini \"ışığın rengi\" değişkenini de inceleyecek şekilde genişletmek istiyor. Yeni deneyin planını yazınız.",
      "Aynı parlaklıkta beyaz, sarı ve kırmızı ışık veren lambalar sırayla açılır; kart aynı uzaklıkta tutulur ve her renkte görülen yıldız sayısı sayılıp kaydedilir. Parlaklık, uzaklık ve kart sabit tutulur.",4,
      "Farklı renkleri deneyip parlaklığın sabit tutulacağını belirtmeyen plana 2 puan; yalnız 'renkli lamba kullanır' yazana 1 puan verilir."),
     ("Bu modelin gerçek gökyüzüne göre bir sınırlılığını yazınız.",
      "Örneğin: Gerçek yıldızlar çok uzaktadır ve ışığı atmosferden geçer, modelde bu yoktur; fosforlu yıldızların parlaklığı zamanla azalır, gerçek yıldızlarınki değişmez.",3,
      "Sınırlılığı yazıp gerçek durumla karşılaştırmayan öğrenciye 2 puan; yalnız 'model gerçek değildir' yazana 1 puan verilir.")])

O.append({'tip': 'model önerme',
 'z': 'orta',
 'k': 'Bir yarışmada öğrencilerden, okyanus yüzeyindeki sıcaklığı ve büyük gemilerin konumunu sürekli izleyecek bir uzay gözlem aracının modelini önermeleri isteniyor.',
 'p': [('Bu görev için seçilmesi gereken uzay gözlem aracını gerekçesiyle yazınız.',
        "Yapay (gözlem) uydu seçilmelidir; Dünya'nın çevresinde dolanarak geniş okyanus alanlarını sürekli izleyebilir ve verileri Dünya'ya gönderebilir.",
        3,
        "Uyduyu seçip gerekçede yalnız 'uzaydan bakar' yazan öğrenciye 2 puan; gezici ya da teleskop seçen öğrenciye puan verilmez."),
       ('Önerdiğiniz modelde bulunması gereken üç parçayı ve her birinin görevini yazınız.',
        'Kamera/algılayıcı: Okyanus yüzeyini ve gemileri görüntüler, sıcaklığı ölçer. Anten: Verileri yer istasyonuna gönderir. Güneş paneli: Uydunun elektrik '
        'enerjisini sağlar.',
        4,
        'Üç parçadan ikisini görevleriyle yazan öğrenciye 3 puan; parçaları görevsiz sıralayan öğrenciye 1 puan verilir.'),
       ('Modelinizde kullanacağınız iki malzemeyi, temsil ettikleri parçalarla eşleştirerek yazınız.',
        'Örneğin: Folyo kaplı karton - Güneş paneli; pipet ve ataş - anten; şişe kapağı - kamera; küçük kutu - gövde.',
        3,
        'Bir malzemeyi doğru parçayla eşleştiren öğrenciye 1 puan verilir; malzemeyi parçayla eşleştirmeden sıralayan öğrenciye puan verilmez.')]})
