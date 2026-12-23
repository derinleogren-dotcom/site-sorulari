KOD="FB.7.3.8"; AD="Boşaltım sistemini oluşturan yapı ve organları model üzerinde bilimsel olarak gözlemleyebilme"
from ciz import *
import textwrap
import matplotlib.patches as mp

# ---------------------------------------------------------------- ortak yardımcılar (yalnız bu kazanım)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",**kw):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3,**kw)
def _ok(ax,a,b,et=None,fs=8,c="#444",dy=0,cs="arc3,rad=0"):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c,connectionstyle=cs),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

def agac(ifade,gen=(6.4,4.6)):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.1,12.6); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.55,5.15,8.75]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=19,fs=7.6,stil="round,pad=.3"); k+=1
                hed=[(X[lv+1]-1.5,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.3,y+.42),(11.3,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.5,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.0,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.22 if et=="D" else -.22),et,ha="center",va="center",fontsize=8,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.22",fc="#fff9c4",ec="#555"))
        ax.text(11.75,7.7,"Çıkış",ha="center",fontsize=8.5,weight="bold")
    return (f,gen)

def kartlar(kart,sutun=2,gen=(6,2.6),fc="#fffde7",ec="#f9a825",w=34,fs=9):
    """kart: [(etiket, metin)] ızgara hâlinde numaralı kartlar"""
    def f(ax):
        n=len(kart); sat=(n+sutun-1)//sutun; ax.set_xlim(0,sutun); ax.set_ylim(0,sat); ax.axis("off")
        for i,(e,m) in enumerate(kart):
            r,c=divmod(i,sutun); x=c+.5; y=sat-r-.5
            ax.add_patch(mp.FancyBboxPatch((c+.04,sat-r-.92),.92,.84,boxstyle="round,pad=0,rounding_size=.06",fc=fc,ec=ec,lw=1.3))
            ax.text(c+.1,y,e,ha="left",va="center",fontsize=fs+1.5,weight="bold")
            ax.text(c+.56,y,textwrap.fill(m,w),ha="center",va="center",fontsize=fs)
    return (f,gen)

def yilan(adim,sutun=3,gen=(6,2.6),fc="#e3f2fd",ec="#1565c0",fs=9,w=16):
    """Akış: kutular satır satır, oklar sırayı izler (satır sonunda aşağı iner)."""
    def f(ax):
        n=len(adim); sat=(n+sutun-1)//sutun; ax.set_xlim(-.1,sutun*2-.2); ax.set_ylim(-.15,sat*1.2-.25); ax.axis("off")
        P=[]
        for i,a in enumerate(adim):
            r,c=divmod(i,sutun); c=c if r%2==0 else sutun-1-c; x=c*2+.85; y=(sat-1-r)*1.2+.45; P.append((x,y))
            _kutu(ax,x,y,a,fc=fc,ec=ec,fs=fs,w=w)
        for (x1,y1),(x2,y2) in zip(P,P[1:]):
            if y1==y2: s=1 if x2>x1 else -1; _ok(ax,(x1+s*.72,y1),(x2-s*.72,y2))
            else: _ok(ax,(x1,y1-.3),(x2,y2+.3))
    return (f,gen)

def grafik(x,seriler,xl,yl,gen=(5.6,3.0),ylim=None,xt=None,deger=False,leg=True,isaret=None):
    """seriler: [(y, ad, stil, renk)]"""
    def f(ax):
        for y,ad,st,rk in seriler:
            ax.plot(x,y,st,label=ad,color=rk,ms=4.5)
            if deger:
                for a,b in zip(x,y): ax.text(a,b+(ylim[1]-ylim[0])*.035 if ylim else b,f"{b:g}".replace(".",","),ha="center",fontsize=8.5,color=rk)
        if ylim: ax.set_ylim(*ylim)
        if xt is not None: ax.set_xticks(xt)
        if isaret:
            for xx,t in isaret: ax.axvline(xx,ls="--",c="#999",lw=.9); ax.text(xx,ax.get_ylim()[1],t,ha="center",va="bottom",fontsize=8.5)
        ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
        if leg and len(seriler)>1: ax.legend(fontsize=8.5)
    return (f,gen)

def harita(dugum,bag,gen=(6,3.4),xlim=(0,10),ylim=(0,6)):
    """dugum: {ad: (x, y, metin, harf_mi)}, bag: [(a, b, etiket)]"""
    def f(ax):
        ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off")
        for a,b,et in bag:
            (x1,y1),(x2,y2)=dugum[a][:2],dugum[b][:2]; d=np.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/d,(y2-y1)/d
            _ok(ax,(x1+ux*.75,y1+uy*.45),(x2-ux*.75,y2-uy*.45),et,fs=7.8,dy=.3)
        for k,(x,y,t,h) in dugum.items():
            ax.text(x,y,t,ha="center",va="center",fontsize=12 if h else 9,weight="bold",
                    bbox=dict(boxstyle="circle,pad=.35" if h else "round4,pad=.35",fc="#fff59d" if h else "#e1f5fe",ec="#555",lw=1.2),zorder=3)
    return (f,gen)

def tb(baslik,satir,gen=(6,None),fs=9,sar=None):
    """Genişliğe sığan tablo: uzun sütunlar sarılır, sütun genişliği içerikle orantılı, yükseklik satır sayısından."""
    butce=int(gen[0]*72/(fs*.62))-3*len(baslik)
    K=[[str(b)]+[str(r[j]) for r in satir] for j,b in enumerate(baslik)]
    gw=[None]*len(K)
    def uzun(j):
        return max(max(len(l)*(1.2 if i==0 else 1) for l in (textwrap.fill(x,gw[j]) if gw[j] else x).split("\n")) for i,x in enumerate(K[j]))
    for _ in range(200):
        uz=[uzun(j) for j in range(len(K))]
        if sum(uz)<=butce: break
        j=uz.index(max(uz)); ham=max(len(l) for x in K[j] for l in (textwrap.fill(x,gw[j]) if gw[j] else x).split("\n")); gw[j]=max(5,ham-2)
        if gw[j]==5 and ham<=5: break
    C=[[textwrap.fill(x,gw[j]) if gw[j] else x for x in K[j]] for j in range(len(K))]
    uz=[uzun(j)+2 for j in range(len(K))]; W=[u/sum(uz) for u in uz]
    B=[c[0] for c in C]; S=[[C[j][i] for j in range(len(C))] for i in range(1,len(C[0]))]
    sat=[max(x.count("\n")+1 for x in r) for r in [B]+S]; H=sum(sat)+.45*len(sat)
    def f(ax):
        ax.axis("off")
        t=ax.table(cellText=S,colLabels=B,colWidths=W,cellLoc="center",bbox=[0,0,1,1])
        t.auto_set_font_size(False); t.set_fontsize(fs)
        for (i,j),c in t.get_celld().items():
            c.set_height((sat[i]+.45)/H)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,(gen[0],0.21*H+.1))

# ---------------------------------------------------------------- bu kazanıma özgü çizimler
def kese_grafik(gen=(5.8,3.0),t=(7,8,9,10,11,12,13,14,15,16,17),v=(300,60,110,160,210,260,60,110,160,210,260)):
    t=list(t); v=list(v)
    def f(ax):
        ax.plot(t,v,"-o",c="#f9a825",ms=4.5,lw=2)
        ax.set_xticks(t); ax.set_xticklabels([f"{h%24:02d}.00" for h in t],fontsize=8,rotation=35)
        ax.set_ylim(0,340); ax.set_ylabel("İdrar kesesindeki\nidrar (mL)",fontsize=9.5); ax.set_xlabel("Saat",fontsize=9.5)
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

def su_idrar():
    g=["1. gün","2. gün","3. gün","4. gün","5. gün"]; su=[1.0,1.5,2.0,2.5,3.0]; idr=[0.7,1.1,1.5,1.9,2.4]
    def f(ax):
        x=np.arange(5); w=.38
        ax.bar(x-w/2,su,w,color="#81d4fa",ec="k",label="İçilen su (L)"); ax.bar(x+w/2,idr,w,color="#fff176",ec="k",label="İdrar (L)")
        for i,(a,b) in enumerate(zip(su,idr)):
            ax.text(i-w/2,a+.05,f"{a:g}".replace(".",","),ha="center",fontsize=8.5); ax.text(i+w/2,b+.05,f"{b:g}".replace(".",","),ha="center",fontsize=8.5)
        ax.set_xticks(x); ax.set_xticklabels(g); ax.set_ylim(0,3.6); ax.set_ylabel("Miktar (L)",fontsize=9.5)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        ax.legend(fontsize=8.5,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,3.0))

def damar_cubuk():
    kat=["Üre","Oksijen","Karbondioksit","Glikoz"]; s1=[30,100,40,90]; s2=[8,70,50,88]
    def f(ax):
        x=np.arange(4); w=.38
        ax.bar(x-w/2,s1,w,color="#ef5350",ec="k",label="Böbreğe gelen kan"); ax.bar(x+w/2,s2,w,color="#5c6bc0",ec="k",label="Böbrekten ayrılan kan")
        for i,(a,b) in enumerate(zip(s1,s2)): ax.text(i-w/2,a+2,str(a),ha="center",fontsize=8.5); ax.text(i+w/2,b+2,str(b),ha="center",fontsize=8.5)
        ax.set_xticks(x); ax.set_xticklabels(kat); ax.set_ylim(0,125); ax.set_ylabel("Kandaki miktar (temsilî birim)",fontsize=9.5)
        ax.legend(fontsize=8.5,loc="upper right"); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,3.0))

def ter_idrar_grafik():
    s=[15,20,25,30,35]; ter=[0.3,0.5,0.9,1.5,2.2]; idr=[1.7,1.5,1.2,0.9,0.6]
    def f(ax):
        ax.plot(s,ter,"-o",c="#00897b",label="Ter",ms=4.5); ax.plot(s,idr,"-s",c="#f9a825",label="İdrar",ms=4.5)
        ax.set_xticks(s); ax.set_ylim(0,2.6); ax.set_xlabel("Günlük ortalama hava sıcaklığı (°C)",fontsize=9.5); ax.set_ylabel("Günlük miktar (L)",fontsize=9.5)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        ax.legend(fontsize=8.5); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,3.0))

def karaciger_cubuk():
    kat=["Zararlı azotlu atık","Üre"]; s1=[40,10]; s2=[5,40]
    def f(ax):
        x=np.arange(2); w=.36
        ax.bar(x-w/2,s1,w,color="#8d6e63",ec="k",label="Karaciğere giren kan"); ax.bar(x+w/2,s2,w,color="#ffca28",ec="k",label="Karaciğerden çıkan kan")
        for i,(a,b) in enumerate(zip(s1,s2)): ax.text(i-w/2,a+1,str(a),ha="center",fontsize=9); ax.text(i+w/2,b+1,str(b),ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9.5); ax.set_ylim(0,52); ax.set_ylabel("Kandaki miktar (temsilî birim)",fontsize=9.5)
        ax.legend(fontsize=8.5); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.0,3.0))

CIZ={
 "P02":kese_grafik(),
 "P04":yilan(["Böbrek","İdrar kesesi","Üreter (idrar borusu)","Üretra (idrar kanalı)","Vücut dışı"],sutun=5,gen=(6.2,1.2),w=10,fs=8.6),
 "P05":agac(["İdrar kesesi idrarı üretir.","Böbrekler bel bölgesinde, omurganın iki yanında bulunur.","Üreter, idrarı böbrekten idrar kesesine taşır.",
             "Deri, ter yoluyla su ve tuz atar.","Akciğerler vücuttan üre atar.","Karaciğer, zararlı azotlu atıkları daha az zararlı üreye dönüştürür.",
             "Kalın bağırsak idrarı depolar."]),
 
 "P09":su_idrar(),
 "P10":tb(["Yapı","Benzetme","Gerekçe"],
          [["Böbrek","Arıtma tesisi","Kanı süzerek atıkları ayırır."],["Üreter","Boru hattı","İdrarı böbrekten keseye taşır."],
           ["İdrar kesesi","Su deposu","İdrarı bir süre biriktirir."],["Üretra","Fabrika","İdrarı üretir."]]),
 
 "P13":tb(["Gün","Hava","İçilen su (L)","Ter (L)","İdrar (L)"],
          [["1. gün","Serin","2,0","0,2","1,5"],["2. gün","Sıcak","2,0","1,0","0,8"],["3. gün","Serin","3,0","0,2","2,4"]]),
 "P15":kartlar([("1","Üre, kanla böbreklere taşınır."),("2","Hücrelerde proteinlerin kullanılmasıyla zararlı azotlu atık oluşur."),
                ("3","Zararlı azotlu atık, karaciğerde daha az zararlı üreye dönüştürülür."),("4","Üre böbreklerde kandan süzülür ve idrarla atılır.")],gen=(6.0,2.3),w=28),
 "P17":damar_cubuk(),
 
 
 "P23":tb(["Suyun vücuttan çıkış yolu","Bir günde atılan su (mL)"],[["İdrar","1500"],["Ter","500"],["Verilen soluk","400"],["Dışkı","100"]]),
 "P24":tb(["No","İfade","Ahmet'in cevabı"],
          [["1","Böbrekler kanı süzerek idrar oluşturur.","D"],["2","Üretra, idrarı böbrekten idrar kesesine taşır.","D"],
           ["3","Ter yoluyla vücuttan su ve tuz atılır.","D"],["4","Karaciğer, üreyi idrarla birlikte depolar.","Y"],
           ["5","İdrar kesesi, idrar doldukça genişleyebilir.","Y"]]),
 "P26":harita({"hu":(1.2,5.2,"Hücreler",False),"K":(4.6,5.2,"K",True),"ka":(8.4,5.2,"Karaciğer",False),"L":(8.4,2.9,"L",True),
               "bo":(4.6,2.9,"Böbrek",False),"M":(1.2,2.9,"M",True),"de":(4.6,.8,"Deri",False),"te":(8.4,.8,"Ter",False)},
              [("hu","K","oluşur"),("K","ka","taşınır"),("ka","L","dönüştürür"),("L","bo","kanla gelir"),("bo","M","süzerek oluşturur"),("de","te","salgılar")],
              gen=(6.0,3.4),xlim=(-.2,10.2),ylim=(.1,6)),
 "P29":ter_idrar_grafik(),
 
 
 
 "P36":karaciger_cubuk(),
 # OYSS
 "P38":tb(["Madde","Böbreğe giren kan","Böbrekten çıkan kan","Üreterdeki idrar"],
          [["Üre (birim)","30","8","Çok"],["Tuz (birim)","9","7","Var"],["Kan hücreleri","Var","Var","Yok"]]),
 "P40":cubuk(["İdrar","Ter","Verilen\nsoluk","Dışkı"],[1300,1100,450,100],"Bir günde atılan su (mL)",renk="#80deea",ylim=(0,1500)),
 
 "P44":kese_grafik((5.8,3.0),t=(22,23,24,25,26,27,28,29,30,31,32),v=(30,55,80,105,130,155,180,205,230,255,40)),
 
}

# ---------------------------------------------------------------- Gemini istemleri
_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed outside the object with a thin dark-grey leader line whose end touches the part; use each symbol only once."
_BS="a simple front-view textbook schematic of the human urinary system shown as isolated organs (no body outline): two brown bean-shaped kidneys at the top left and top right, each with a red artery and a blue vein connecting it to a large red main artery and a large blue main vein running vertically in the middle; from the inner side of each kidney a thin yellow tube (ureter) runs down to a single rounded yellow bladder at the bottom centre; one short tube (urethra) leaves the bottom of the bladder"
GEM={
 "P01":("Single scene on a plain white school table, front view: a classroom model of the human urinary system made from waste materials, laid flat. Two brown kitchen sponges cut into bean shapes are placed at the upper left and upper right. From each sponge a bendable drinking straw runs down and inward to one small yellow balloon at the bottom centre. A short piece of clear plastic hose leaves the bottom of the balloon and points straight down. No people, no hands. "+_ISARET+" Place a star pointing at the LEFT sponge, a triangle pointing at the middle of the RIGHT straw, a circle pointing at the balloon, and a square pointing at the short hose at the bottom. No text, letters or numbers.",[]),
 "P03":("Four equal square panels in one row, thin grey borders, simple textbook diagram style, each showing ONE isolated organ of the urinary system at about the same display size (not to scale). Panel 1: a rounded hollow muscular sac (bladder), pale yellow, with two thin tubes entering at its upper sides and one short tube leaving at its bottom. Panel 2: a brown bean-shaped kidney with a red and a blue blood vessel attached at its inner notch. Panel 3: a single short straight tube with an opening at its lower end (urethra), pale pink. Panel 4: a long thin pale yellow tube with a slight S-curve (ureter). No text, letters or numbers; leave an empty band under the panels.",["K","L","M","N"]),
 "P06":("Single textbook schematic of ONE brown bean-shaped kidney shown large, isolated, front view. At its inner notch a red blood vessel (artery) enters, coming from a large red main artery on the right; a blue blood vessel (vein) leaves from the notch and joins a large blue main vein on the right; a thin yellow ureter leaves from the notch and goes downward. Small arrows show blood flowing INTO the kidney through the red vessel and OUT through the blue vessel. "+_ISARET+" Place a star pointing at the red vessel entering the kidney and a triangle pointing at the blue vessel leaving the kidney. No text, letters or numbers.",[]),
 "P08":("Single scene on a plain white table, front view: a classroom urinary-system model made from waste materials: two bean-shaped brown sponges at the upper left and upper right, each connected by a clear plastic straw to one small yellow balloon at the bottom centre, a short clear hose leaving the bottom of the balloon. The LEFT straw is firmly pinched shut in its middle by a large red clothes peg. The right straw is free and open. No people, no hands. No text, letters or numbers.",[]),
 "P12":("Single scene on a school lab bench, side view, no people: a glass funnel lined with white filter paper sits in the neck of a clear glass flask. Above the funnel a beaker is tipped, pouring a cloudy mixture of water, fine sand and small coloured plastic beads into the funnel. The filter paper in the funnel holds the sand and the beads. A clear, slightly salty-looking liquid drips into the flask below. A small salt shaker and a spoon lie on the bench. No text, letters or numbers.",[]),
 "P14":("Two equal panels side by side showing the same middle-school girl football player in a dark blue plain sports shirt, front view. Panel 1: before the match, the shirt is dry and plain dark blue. Panel 2: after a long match on a hot sunny day, her face is shiny with sweat drops and her dried shirt shows clearly visible white crusty salt stains around the collar and under the arms. No text, letters, numbers or logos; leave an empty band under the panels.",["Maçtan önce","Maçtan sonra"]),
 "P16":("Single textbook back-view schematic of a human torso shown as a light-grey outline seen from BEHIND, with some internal organs drawn inside as flat shapes: the backbone running vertically in the middle, two pink lungs in the upper part, a large brown liver in the upper right of the abdomen, the stomach in the upper left, and two brown bean-shaped kidneys low on the back at waist level, one on each side of the backbone. "+_ISARET+" Place a star pointing at the LEFT kidney, a triangle pointing at the RIGHT lung, a circle pointing at the liver, and a square pointing at the stomach. No text, letters or numbers.",[]),
 "P19":("Two equal panels side by side showing the same middle-school boy in plain clothes. Panel 1: outdoors on a freezing winter morning with snow, wearing a coat and hat, a clearly visible white cloud of breath coming out of his mouth and nose. Panel 2: outdoors on a hot summer afternoon after running, in a t-shirt, with clearly visible sweat drops on his forehead, arms and neck. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum"]),
 "P21":("Single bird's-eye flat illustration of a small city water treatment plant beside a river: a large pipe brings dark, dirty water from the city into a row of settling and filtering tanks; a separate pipe carries clean clear water from the last tank back into the river; a third outlet carries dark sludge into a closed waste container. "+_ISARET+" Place a circle pointing at the incoming dirty-water pipe, a star pointing at the clean-water outlet pipe going to the river, and a triangle pointing at the sludge waste container. No text, letters, numbers or logos.",[]),
 "P22":("Two equal panels side by side, each a textbook cross-section schematic of the human bladder, isolated, front view, with the two ureters entering at its upper sides and the urethra leaving at the bottom. Panel 1: the bladder is nearly empty, small, with a thick folded wrinkled muscular wall and only a little yellow urine at the bottom. Panel 2: the bladder is full, about three times larger, round, filled with yellow urine, and its wall is stretched smooth and much thinner. Same scale in both panels. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum"]),
 "P25":("Single textbook schematic, isolated organs, front view: a large brown liver on the left; a red blood vessel coming from the body tissues brings many small dark-purple TRIANGLE-shaped particles into the liver; another blood vessel leaves the liver toward a brown bean-shaped kidney on the right and carries small yellow ROUND particles instead of triangles; a thin yellow ureter leaves the kidney downward. Arrows show the direction of blood flow: into the liver, from the liver to the kidney. No text, letters or numbers.",[]),
 "P27":("Single image: a simple front-view textbook schematic of a human torso shown as a light-grey clothed outline with internal organs drawn as flat shapes: a large brown liver in the upper right of the abdomen, two brown bean-shaped kidneys at waist level on either side of the backbone, two thin yellow ureters running down to a rounded yellow bladder in the lower pelvis, and a short urethra below the bladder. "+_ISARET+" Place a star pointing at the liver, a triangle pointing at the RIGHT kidney, a circle pointing at the bladder, and a square pointing at the middle of the RIGHT ureter. No text, letters or numbers.",[]),
 "P28":("Single school poster pinned on a corridor wall (only the poster), simple flat textbook style, showing four separate organ drawings arranged in a 2 x 2 grid, each with a small picture of what it removes from the body next to it: top left, a pair of pink lungs with a small grey cloud coming out of a tube above them; top right, a square patch of skin with tiny water droplets on its surface; bottom left, a pair of brown bean-shaped kidneys with a small yellow drop below them; bottom right, a pink large intestine shaped like an upside-down U with a small brown lump at its lower end. No text, letters, numbers or logos anywhere on the poster.",[]),
 "P31":("Single flat illustration of a village water tower on a hill: a tall round storage tank on legs; TWO separate pipes come up from the left and from the right and enter the tank near its top, each carrying water from a different spring; ONE single pipe leaves the bottom of the tank and goes down to a tap at a fountain in the village square, where the tap is closed. The tank is shown partly cut away so the stored water inside is visible. No text, letters or numbers.",[]),
 "P33":("Two equal panels side by side on a plain white table, a demonstration with water and no people. Panel 1: a stretchy yellow balloon that has been filled with water through a funnel; it has expanded smoothly to a large round size without leaking. Panel 2: a small brown paper bag that has been filled with the same amount of water through a funnel; it has not expanded, its bottom has torn open and water is spilling onto the table. No text, letters or numbers; leave an empty band under the panels.",["1. kap","2. kap"]),
 "P34":("Three equal panels side by side, each a photo-like flat illustration of a different student group's urinary system model made from waste materials, laid on a white table, top view. Model 1: two brown bean-shaped sponges, each connected by its own straw to ONE small yellow balloon, and one short hose leaving the bottom of the balloon. Model 2: two brown bean-shaped sponges whose straws go straight down and join directly into one hose at the bottom; there is NO balloon at all. Model 3: only ONE brown bean-shaped sponge, connected by one straw to a small yellow balloon, with one short hose leaving the balloon. No text, letters or numbers; leave an empty band under the panels.",["1. grup","2. grup","3. grup"]),
 # OYSS
 "P37":("Single image: "+_BS+". "+_ISARET+" Place a star pointing at the LEFT kidney, a triangle pointing at the middle of the LEFT ureter, a circle pointing at the bladder, and a square pointing at the urethra. No text, letters or numbers.",[]),
 "P39":("Single scene on a classroom table, top view: a student group's urinary system model made from waste materials glued onto a large piece of cardboard: two kidney shapes cut from a brown egg carton at the upper left and right; two transparent drinking straws running down from them to one small yellow plastic water bottle laid on its side at the bottom centre; a short piece of red cable tube leaving the bottom of the bottle; red and blue wool threads attached to each kidney shape. No text, letters, numbers or logos.",[]),
 
 
 "P45":("Single school poster pinned on a wall (only the poster), flat textbook style: a light-grey outline of a standing human body with four organs drawn inside as flat shapes: two pink lungs in the chest, a large brown liver below the right lung, two brown bean-shaped kidneys at waist level, and a pink U-shaped large intestine in the lower abdomen; a patch of skin on the forearm is shown with tiny sweat droplets. "+_ISARET+" Place a star pointing at the lungs, a triangle pointing at the patch of sweating skin, a circle pointing at the large intestine, and a square pointing at the liver. No text, letters, numbers or logos.",[]),
 "P47":("Two equal panels side by side, front-view textbook schematic of the human urinary system shown as isolated organs. Panel 1: two brown bean-shaped kidneys, each with a red and a blue blood vessel and a yellow ureter running down to one bladder, with a urethra below. Panel 2: the same drawing but with ONLY the RIGHT kidney and its ureter present; on the left side there is no kidney, only the short clipped ends of the blood vessels; the remaining right kidney is drawn noticeably larger than in panel 1. No text, letters or numbers; leave an empty band under the panels.",["1. kişi","2. kişi"]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P01",
  k="Fen kulübünde Elif, atık malzemelerden bir boşaltım sistemi modeli yaptı ve modelin bazı parçalarını işaretledi.\n\n**Modelde idrarın vücuttan atılmadan önce bir süre biriktiği yapıyı temsil eden parça hangi işaretle gösterilmiştir?**",
  s=["Daire","Yıldız","Üçgen","Kare"],
  cel=[None,"Yıldızla gösterilen sünger böbreği temsil eder; böbrek idrarı oluşturur ama biriktirmez.",
       "Üçgenle gösterilen pipet üreteri temsil eder; üreter idrarı yalnız taşır.",
       "Karenin gösterdiği kısa hortum üretrayı temsil eder; üretra idrarı vücut dışına atar."],
  coz="Modelde süngerler böbrekleri, pipetler üreterleri, balon idrar kesesini, alttaki kısa hortum da üretrayı temsil eder. İdrar, vücuttan atılmadan önce idrar kesesinde birikir; bu yüzden doğru cevap daireyle gösterilen balondur. 'Yıldız' çeldiricisi, idrarın oluştuğu yer ile biriktiği yeri karıştıran öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P02",
  k="Okul hemşiresi, sağlıklı bir yetişkinin idrar kesesindeki idrar miktarının gün içinde nasıl değiştiğini anlatmak için bir çizgi grafiği hazırladı.\n\n**Hemşirenin hazırladığı çizgi grafiğine göre aşağıdaki çıkarımlardan hangisi doğrudur?**",
  s=["İdrar gün boyunca sürekli oluşmakta, idrar kesesi ise belirli aralıklarla boşaltılmaktadır.",
     "İdrar yalnız sabah saatlerinde oluşmakta, gün boyunca idrar kesesinde bekletilmektedir.",
     "İdrar kesesi gün boyunca her saat başında boşaltılmaktadır.",
     "İdrar kesesi boşaltıldıktan sonra bir süre hiç idrar oluşmamaktadır."],
  cel=[None,"Kesedeki idrar miktarı öğleden sonra da her saat artmıştır; idrar yalnız sabah oluşmaz.",
       "Grafikte yalnız iki ani düşüş vardır (07.00-08.00 ve 12.00-13.00); diğer saatlerde miktar artmıştır.",
       "Kese boşaltıldıktan bir saat sonra bile içinde 60 mL idrar vardır; idrar oluşumu durmamıştır."],
  coz="Grafikte idrar kesesindeki idrar miktarı saatte yaklaşık 50 mL düzenli olarak artmış, yalnız iki kez aniden düşmüştür. Düzenli artış böbreklerin gün boyu kesintisiz idrar oluşturduğunu, ani düşüşler ise kesenin dolunca boşaltıldığını gösterir. 'Her saat başı boşaltılır' çeldiricisi, grafikteki noktaları tek tek okuyup genel eğilimi göremeyen öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P03",
  k="Biyoloji sergisi için organ kartları hazırlayan Kerem, boşaltım sistemindeki dört yapıyı ayrı ayrı çizdi ve harflerle adlandırdı.\n\n**Kerem'in çizimlerine göre idrarın oluştuğu yerden vücut dışına çıkana kadar geçtiği yapılar hangi seçenekte doğru sıralanmıştır?**",
  s=["L – N – K – M","L – K – N – M","N – L – K – M","L – N – M – K"],
  cel=[None,"Bu sırada idrar, böbrekten doğrudan keseye gidip üreter yoluyla dışarı atılıyormuş gibi gösterilmiştir.",
       "İdrar üreterde oluşmaz; idrarın oluştuğu yer böbrektir (L).",
       "Bu sıra, idrarın üretradan sonra keseye girdiğini söyler; oysa üretra idrarı keseden dışarı atar."],
  coz="L böbrek, N üreter, K idrar kesesi, M üretradır. İdrar böbrekte (L) oluşur, üreterle (N) idrar kesesine (K) taşınır, kesede biriktikten sonra üretra (M) ile vücut dışına atılır. Bu yüzden doğru sıra L – N – K – M'dir. 'L – K – N – M' çeldiricisi, adları birbirine benzeyen üreter ile üretrayı karıştıran öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",
  k="Temmuz ayında bütün gün güneş altında bahçe işleriyle uğraşan Hakan Bey, akşama doğru idrarının hem az hem de koyu renkli olduğunu fark etti. Gün boyunca çok terlemiş ama yeterince su içmemişti.\n\n**Hakan Bey'in idrarının az ve koyu renkli olmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Vücuttan terle çok su kaybedildiği için böbrekler daha az su içeren idrar oluşturmuştur.",
     "Sıcak havada böbrekler kanı süzmeyi tamamen durdurmuş, idrar oluşmamıştır.",
     "İdrar kesesi sıcakta büzüldüğü için daha az idrar depolayabilmiştir.",
     "Ter ile idrar aynı yoldan atıldığı için idrarın bir kısmı terle çıkmıştır."],
  cel=[None,"Böbrekler sıcakta da çalışır; Hakan Bey'in az da olsa idrarı oluşmuştur.",
       "İdrar kesesinin sıcakta büzülmesi söz konusu değildir; idrar miktarını böbreklerde oluşan idrar belirler.",
       "Ter deriden, idrar ise böbrek, üreter, kese ve üretra yoluyla atılır; ikisinin yolu ayrıdır."],
  coz="Hakan Bey gün boyunca terle çok su kaybetmiş ve kaybettiği suyu yerine koymamıştır. Bu durumda böbrekler vücuttaki suyu korumak için daha az su içeren idrar oluşturur; atık maddeler daha az suyla atıldığından idrar koyulaşır. 'Böbrekler çalışmayı durdurmuştur' çeldiricisi, idrarın azalmasını idrarın hiç oluşmamasıyla karıştıran öğrenciyi yakalar.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P04",
  k="Ödevinde idrarın vücuttaki yolunu akış şeması olarak gösteren Zeynep, şemayı çizerken bir hata yaptı.\n\n**Zeynep'in akış şemasındaki hata nasıl düzeltilmelidir?**",
  s=["İdrar kesesi ile üreterin yerleri değiştirilmelidir.",
     "Böbrek ile üretranın yerleri değiştirilmelidir.",
     "Üreter şemadan çıkarılmalıdır.",
     "Böbrekten önce idrar kesesi yazılmalıdır."],
  cel=[None,"Böbrek ilk basamakta doğru yerdedir; idrar böbrekte oluşur ve yol buradan başlar.",
       "Üreter çıkarılırsa böbrekte oluşan idrarı keseye taşıyan yapı şemada yer almaz.",
       "İdrar kesesi idrarı oluşturmaz; böbrekte oluşan idrarı depolar, bu yüzden böbrekten sonra gelir."],
  coz="Doğru yol böbrek → üreter → idrar kesesi → üretra → vücut dışıdır. Zeynep idrar kesesini üreterden önce yazmıştır; üreter böbrekte oluşan idrarı keseye taşıdığı için kesenin önünde yer almalıdır. Bu iki yapının yerleri değiştirildiğinde şema düzelir.")

T.append(dict(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P05",kurgu="KG5",
 k="Yaylada içtiği üç bardak ayranın ardından tuvalete giden Kuzey, \"İçtiğim sıvı bir borudan doğruca keseme indi, idrarı kesem yaptı.\" diye düşünüyor. Böbreklerin yerini ve derinin görevini ise doğru biliyor.\n\n**Kuzey ağacın ilk ifadesinden başlarsa hangi çıkışa ulaşır?**",
 s=["1",
 "5",
 "6",
 "8"],
 cel=[None,
 "Kuzey'in düşüncesi dikkate alınmamış, ilk ifade doğru bilgiyle Y sayılmıştır.",
 "Kuzey'in ilk ifadeye Y diyeceği sanılmış, karaciğer ifadesinde de yanıldığı düşünülmüştür.",
 "Kuzey'in düşüncesi üreter kutusuna uygulanmıştır; oysa ilk ifadeye D dediği için o kutuya hiç gelmez."],
 coz="Kuzey idrarı kesenin yaptığını düşündüğü için \"İdrar kesesi idrarı üretir.\" ifadesine D der. Üst dalda böbreklerin yerini soran ifadeyi ve derinin terle su ve tuz attığını bildiren ifadeyi de doğru bulur; D, D, D yolu 1. çıkışa gider. Gerçekte idrar böbreklerde oluşur, kesede yalnız depolanır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="1"))

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P06",
  k="Bir sağlık meslek lisesini ziyaret eden 7. sınıf öğrencilerine, böbreğe bağlı kan damarlarını gösteren bir şema verildi; şemada kanın akış yönü oklarla belirtilmişti.\n\n**Şemadaki damarlarda bulunan kanla ilgili aşağıdaki karşılaştırmalardan hangisi doğrudur?**",
  s=["Üçgenle gösterilen damardaki kanda üre, yıldızla gösterilen damardakinden daha azdır.",
     "Yıldızla gösterilen damardaki kanda üre, üçgenle gösterilen damardakinden daha azdır.",
     "İki damardaki kanda üre miktarı aynıdır; çünkü böbrek kandaki üreyi değiştirmez.",
     "Üçgenle gösterilen damar, böbrekte oluşan idrarı idrar kesesine taşır."],
  cel=[None,"Yıldızla gösterilen damar böbreğe kan getirir; bu kan henüz süzülmediği için üre bakımından daha zengindir.",
       "Böbrek kandaki üreyi süzerek idrara geçirir; böbrekten çıkan kanda üre azalır.",
       "İdrarı keseye üreter taşır; üçgenle gösterilen yapı kan taşıyan bir toplardamardır."],
  coz="Yıldızla gösterilen atardamar böbreğe süzülmemiş kanı getirir. Böbrek bu kandaki üreyi, fazla su ve tuzu süzerek idrar oluşturur. Üçgenle gösterilen toplardamardan ayrılan kanda bu yüzden üre daha azdır. Üreter ise kan damarı değildir; böbrekte oluşan idrarı taşır.",kurgu="KG12",islev="Öğrenci damarlardaki kanın akış yönü bilgisini yalnız görselden alır.")

CIZ["P70"]=tb(["Numune","Kan hücresi","Üre (birim)","Numunenin rengi"],
              [["K","Var","30","Kırmızı"],["L","Var","24","Kırmızı"],["M","Yok","1800","Sarı"],["N","Yok","25","Renksiz"]],gen=(5.6,1.9))
t(tip="karşılaştırma",kalip="görselli",z="orta",g="P70",kurgu="KG15",islev="Öğrenci numunelerdeki kan hücresi ve üre bilgisini yalnız görselden alır.",
  k="Araştırma laboratuvarında dört numunenin etiketi düştü. Numunelerin aynı kişinin böbreğine kan getiren atardamardan, böbrekten kan götüren toplardamardan, üreterinden ve terinden alındığı biliniyor. Laborant Sevim Hanım, numuneleri yeniden etiketlemek için ölçüm sonuçlarını tabloya yazdı.\n\n**Sevim Hanım \"böbrekten kan götüren toplardamar\" etiketini hangi numuneye yapıştırmalıdır?**",
  sira=True,dogru="L",s=["K","L","M","N"],
  cel=["Kan hücresi bulunan iki numuneden üresi fazla olanı seçer; oysa kan böbrekten çıkarken üresinin bir kısmını bırakmıştır.",None,
       "Böbreğin üreyi topladığını düşünüp en çok üre içeren numuneye gider; kan hücresi bulunmadığını gözden kaçırır.",
       "Üre miktarını L numunesininkine yakın bulup kan hücresi sütununa bakmaz; bu numune terdir."],
  coz="Damarlardan alınan numunelerde kan hücresi bulunur; bu yüzden aranan numune K ya da L'dir. Böbrek, kendisine gelen kandaki ürenin bir kısmını süzerek idrara geçirir. Bu nedenle böbrekten çıkan kanda üre, giren kandakinden az olmalıdır. 24 < 30 olduğu için toplardamardan alınan numune L'dir. M, ürenin çok yoğun olduğu idrar; N ise terdir.")


t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="I ve III",
  k="Doğa yürüyüşünde rehberlik yapan Murat Bey, mola sırasında öğrencilere boşaltımla ilgili şu bilgileri verdi:\nI. Böbrekler kandaki üre, fazla su ve tuzu süzerek idrar oluşturur.\nII. Üretra, idrarı böbreklerden idrar kesesine taşır.\nIII. Terleme sırasında vücuttan su ve tuz atılır.\n\n**Murat Bey'in verdiği bilgilerden hangileri doğrudur?**",
  s=ONC,
  cel=["III de doğrudur; ter, vücuttan su ve tuz atar.",
       "II yanlıştır; idrarı böbreklerden idrar kesesine üreterler taşır.",None,
       "II yanlıştır; ayrıca I doğru olduğu hâlde bu seçenekte yer almaz."],
  coz="Böbrekler kanı süzer; kandaki üre, fazla su ve tuz idrara geçer (I). Terleme sırasında deriden su ve tuz atılır (III). İdrarı böbrekten idrar kesesine taşıyan yapı üreterdir; üretra ise idrarı keseden vücut dışına atar, bu yüzden II yanlıştır. 'I ve II' çeldiricisi, üreter ile üretrayı karıştıran öğrenciyi yakalar.")

t(tip="varsayım",kalip="görselli",z="zor",g="P08",
  k="Fen öğretmeni Deniz Hanım, sınıftaki boşaltım sistemi modelinin sol pipetine bir mandal takarak pipeti kapattı. Ardından öğrencilerine \"Gerçek bir vücutta bu durum yaşansaydı ne olurdu?\" diye sordu. (Modelin solu ve sağı, resme bakan kişiye göredir.)\n\n**Mandal takılmış modelin temsil ettiği durum gerçek vücutta yaşansaydı aşağıdakilerden hangisi beklenirdi?**",
  s=["Sol böbrekte oluşan idrar keseye ulaşamaz, sağ böbrekten keseye idrar akışı sürerdi.",
     "İki böbrekten de idrar kesesine idrar akışı tamamen dururdu.",
     "Sol böbrekte oluşan idrar, sağ üreter yoluyla idrar kesesine ulaşırdı.",
     "İdrar kesesi idrar depolayamaz, idrar doğrudan üretraya geçerdi."],
  cel=[None,"Mandal yalnız sol pipeti kapatmıştır; sağ pipet açıktır ve sağ böbrekten keseye idrar akar.",
       "İki üreter birbirine bağlı değildir; her biri yalnız kendi böbreğinin idrarını taşır.",
       "Kapanan yapı üreterdir; idrar kesesinin depolama özelliği değişmez."],
  coz="Modelde pipetler üreterleri temsil eder; mandal sol üreterin kapandığı bir durumu gösterir. Her böbreğin idrarı kendi üreteriyle keseye taşındığı için sol böbrekteki idrar keseye ulaşamaz, sağ taraftaki akış ise sürer. 'İki böbrekten de akış durur' çeldiricisi, iki üreterin ayrı ayrı çalıştığını fark etmeyen öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P09",
  k="Beş gün boyunca her gün farklı miktarda su içen Yusuf, gün sonunda attığı idrar miktarını da kaydetti ve sonuçları bir sütun grafiğine aktardı.\n\n**Yusuf'un sütun grafiğine göre aşağıdaki yorumlardan hangisi doğrudur?**",
  s=["İçilen su miktarı arttıkça günlük idrar miktarı da artmıştır.",
     "Her gün içilen suyun tamamı idrarla vücuttan atılmıştır.",
     "İçilen su miktarı arttıkça günlük idrar miktarı azalmıştır.",
     "Günlük idrar miktarı, içilen sudan bağımsız olarak hep aynı kalmıştır."],
  cel=[None,"Her gün idrar miktarı içilen sudan azdır; suyun bir kısmı ter, verilen soluk ve dışkıyla da atılır.",
       "Grafikte içilen su 1,0 L'den 3,0 L'ye çıkarken idrar 0,7 L'den 2,4 L'ye çıkmıştır; azalma yoktur.",
       "İdrar miktarı beş gün boyunca 0,7 L ile 2,4 L arasında değişmiştir."],
  coz="Grafikte içilen su her gün 0,5 L artarken idrar miktarı da 0,7 L'den 2,4 L'ye düzenli olarak artmıştır. Vücuda fazla su girdiğinde böbrekler bu fazlalığı idrarla uzaklaştırır. İdrar her gün içilen sudan az olduğu için 'suyun tamamı idrarla atılır' yorumu yanlıştır; suyun bir kısmı deri, akciğer ve kalın bağırsak yoluyla da atılır.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P10",
  k="Kavramları gündelik hayattan örneklerle eşleştirmeyi seven İpek, boşaltım sistemindeki yapıları bazı yerlere benzetti ve gerekçelerini bir tabloya yazdı.\n\n**İpek'in tablosundaki benzetmelerden hangisi yanlıştır?**",
  s=["Üretra – Fabrika","Böbrek – Arıtma tesisi","Üreter – Boru hattı","İdrar kesesi – Su deposu"],
  cel=[None,"Arıtma tesisi kirli suyu süzerek temizler; böbrek de kanı süzerek atıkları ayırır.",
       "Boru hattı bir maddeyi bir yerden başka bir yere taşır; üreter de idrarı böbrekten keseye taşır.",
       "Su deposu suyu bir süre biriktirir; idrar kesesi de idrarı biriktirir."],
  coz="Üretra idrar üretmez; idrar böbreklerde oluşur. Üretranın görevi idrar kesesinde biriken idrarı vücut dışına atmaktır; bu nedenle 'fabrika' benzetmesi ve gerekçesi yanlıştır. Üretra için 'deponun boşaltma musluğu' gibi bir benzetme daha uygundur. Diğer üç benzetme, yapıların görevleriyle uyumludur.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",kurgu="KG10",
  k="Kitap kulübünde Görkem, \"Vücudumuzda oluşan atıkların hepsi dışarıya idrarla çıkar.\" dedi. Kulüp arkadaşı Nil, bu genellemenin yanlış olduğunu günlük hayattan bir örnekle göstermek istiyor.\n\n**Nil'in vereceği örneklerden hangisi Görkem'in genellemesini çürütür?**",
  s=["Soğuk cama üflenen soluğun camda buğu oluşturması","Az su içilen günlerde idrar renginin koyulaşması","Çok sıvı içilen günlerde tuvalete daha sık gidilmesi","Sabah uyanınca tuvalet ihtiyacının fazla olması"],
  cel=[None,"İdrarın yoğunluğundaki değişmeyi başka bir atılma yolu sanır; bu örnekte atıklar yine idrarla çıkmaktadır.",
       "İdrar miktarının artmasını genellemeye aykırı görür; örnek yalnız böbreklerin çalışmasıyla ilgilidir.",
       "Gece boyunca kesede biriken idrarı farklı bir atık türü sayar; atılma yolu değişmemiştir."],
  coz="Bir genellemeyi çürütmek için ona uymayan tek bir örnek yeterlidir. Görkem'in sözüne göre atıklar yalnız idrarla çıkmalıdır. Camdaki buğu, akciğerlerden verilen soluktaki su buharının yoğuşmasıyla oluşur; yani su, idrar dışında bir yolla da vücuttan uzaklaşmaktadır. Diğer üç örnekte atıkların çıktığı yol yine idrardır, bu yüzden genellemeyi çürütmezler.")


t(tip="karar-tercih",kalip="bağlam",z="zor",kurgu="KG9",
  k="Bir bisiklet takımının doktoru, sporcu Mert'in idrar miktarının bir hafta boyunca azaldığını ölçtü. Doktor bu azalmanın su kaybının başka bir yolla artmasından mı, yoksa Mert'in az su içmesinden mi kaynaklandığını ayırt etmek istiyor.\n\n**Doktorun bu ayrımı yapabilmesi için her gün kaydedilmesini istemesi gereken bilgiler hangileridir?**",
  s=["İçtiği su miktarı ile terle kaybettiği su miktarı","İdrar yaptığı saatler ile idrarının rengi","Antrenman süresi ile kalp atış sayısı","İçtiği su miktarı ile yediği tuz miktarı"],
  cel=[None,"İdrarla ilgili ek ayrıntı toplar; bunlar azalmayı yeniden gösterir ama hangi nedenden kaynaklandığını ayırmaz.",
       "Çok antrenman yapanın çok terlediğini varsayar; ter miktarını ölçmediği gibi içilen suyu da bilmez.",
       "İçilen suyu doğru seçer ama ikinci bilgiyi yanlış alır; terle kaybedilen su bilinmeden ilk olasılık sınanamaz."],
  coz="Doktorun sınadığı iki olasılık vardır: vücuttan terle daha çok su çıkması ya da vücuda daha az su girmesi. Birinci olasılık için terle kaybedilen su, ikinci olasılık için içilen su bilinmelidir. Bu iki değer yan yana yazıldığında idrardaki azalmanın hangisiyle birlikte ortaya çıktığı görülür. Yalnız birini bilmek öteki olasılığı dışarıda bırakmaya yetmez.")


t(tip="model-benzetme",kalip="görselli",z="zor",g="P12",
  k="Fen laboratuvarında Nehir, tuzlu suya ince kum ve küçük boncuklar ekledi. Hazırladığı karışımı süzgeç kâğıdı yerleştirilmiş huniden süzdü ve düzeneğini böbreğin kanı süzmesine benzetti.\n\n**Nehir'in benzetmesine göre süzgeç kâğıdı ile süzgeç kâğıdında kalan kum ve boncuklar sırasıyla neyi temsil eder?**",
  s=["Böbreği – Kanda kalan kan hücrelerini",
     "İdrar kesesini – İdrardaki üreyi",
     "Böbreği – İdrarla atılan tuzu",
     "Üreteri – Kandaki fazla suyu"],
  cel=[None,"Süzme işlemi idrar kesesinde değil böbrekte olur; ayrıca üre idrara geçer, süzgeçte kalmaz.",
       "Tuz suda çözündüğü için süzgeç kâğıdından geçer; kaba damlayan sıvıdadır.",
       "Üreter süzme yapmaz, idrarı taşır; fazla su da süzgeçten geçen sıvıdadır."],
  coz="Süzgeç kâğıdı, kanı süzen böbreği temsil eder. Su ve suda çözünmüş tuz kâğıttan geçerek kaba damlar; bu sıvı, kandan ayrılan su, tuz ve üreyi içeren idrara benzer. Kâğıtta kalan büyük kum ve boncuklar ise süzülmeyip kanda kalan kan hücrelerine benzer. 'Böbreği – İdrarla atılan tuzu' çeldiricisi, süzgeçten geçen ile süzgeçte kalanı karıştıran öğrenciyi yakalar.")

t(tip="hipotez sınama",kalip="görselli",z="zor",g="P13",
  k="Ece, \"Terleme arttıkça idrar miktarı azalır.\" hipotezini sınamak için üç gün boyunca içtiği suyu, terle kaybettiği yaklaşık suyu ve attığı idrar miktarını tabloya kaydetti.\n\n**Ece hipotezini sınamak için tablodaki hangi iki günün verilerini karşılaştırmalıdır?**",
  s=["1. ve 2. günler","1. ve 3. günler","2. ve 3. günler","Yalnız 2. gün"],
  cel=[None,"1. ve 3. günlerde ter miktarı aynıdır (0,2 L); bu günler terlemenin değil içilen suyun etkisini gösterir.",
       "2. ve 3. günlerde hem ter hem içilen su farklıdır; idrardaki değişimin nedeni ayırt edilemez.",
       "Hipotezi sınamak için terlemenin farklı olduğu en az iki günün karşılaştırılması gerekir."],
  coz="Hipotezdeki bağımsız değişken terleme, bağımlı değişken idrar miktarıdır; içilen su ise sabit tutulmalıdır. 1. ve 2. günlerde içilen su aynıdır (2,0 L) ama ter 0,2 L'den 1,0 L'ye çıkmış, idrar 1,5 L'den 0,8 L'ye inmiştir. Bu iki gün hipotezi destekler. '2. ve 3. günler' çeldiricisi, iki değişkenin birlikte değiştiğini fark etmeyen öğrenciyi yakalar.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Boşaltım konusunu işledikten sonra öğrenciler, sıcak bir günde vücudun suyu nasıl dengelediğini tartıştı.\nArda: \"Terleyince vücuttan yalnız su atılır, tuz atılmaz.\"\nBerk: \"Sıcak günde böbrekler, vücuttaki suyu korumak için daha az su içeren idrar oluşturur.\"\nCeren: \"Çok terlediğimizde böbrekler çalışmayı bırakır, atıkları yalnız deri uzaklaştırır.\"\nDoğa: \"Sıcak günde idrar kesesi büyüdüğü için tuvalete daha seyrek gideriz.\"\n\n**Tartışmadaki öğrencilerden hangisinin görüşü bilimsel açıdan doğrudur?**",
  s=["Berk","Arda","Ceren","Doğa"],
  cel=[None,"Terle su ile birlikte tuz ve az miktarda üre de atılır; kuruyan terin bıraktığı beyaz lekeler bunu gösterir.",
       "Böbrekler sıcakta da kanı süzmeyi sürdürür; yalnız daha az su içeren idrar oluşturur.",
       "Tuvalete daha seyrek gidilmesinin nedeni kesenin büyümesi değil, daha az idrar oluşmasıdır."],
  coz="Sıcak bir günde terle çok su kaybedilir. Böbrekler vücuttaki suyu korumak için daha az su içeren, daha koyu idrar oluşturur; bu nedenle Berk'in görüşü doğrudur. Ceren'in görüşü en güçlü çeldiricidir: böbrekler hiçbir zaman çalışmayı bırakmaz, deri ise üre gibi atıkların yalnız çok küçük bir kısmını atabilir.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P14",
  k="Sıcak bir yaz günü uzun bir maça çıkan Irmak'ın formasının maçtan önceki ve sonraki hâli resimlendi.\n\n**Resimde Irmak'ın formasında maçtan sonra beyaz lekeler oluşmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Terle atılan tuzun, ter kuruduktan sonra formada kalması",
     "Terle vücuttan karbondioksit atılması",
     "Deri yoluyla idrarın bir kısmının atılması",
     "Formanın terle ıslanınca renginin açılması"],
  cel=[None,"Karbondioksit gaz hâlindedir ve akciğerlerden verilen solukla atılır; kumaşta leke bırakmaz.",
       "Ter ile idrar farklı organlarda oluşur ve farklı yollardan atılır; deri idrar atmaz.",
       "Lekeler kumaşın her yerinde değil, en çok terlenen yaka ve koltuk altlarında, kabuk gibi oluşmuştur."],
  coz="Ter, deriden atılan su, tuz ve az miktarda üre içerir. Maç boyunca formayı ıslatan terin suyu buharlaşınca içindeki tuz kumaşın üzerinde kalır ve beyaz lekeler oluşturur. Lekelerin en çok terlenen bölgelerde görülmesi de bu açıklamayı destekler.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P15",
  k="Ders notlarını bilgi kartlarına yazan Umut, üre ile ilgili dört kartın sırasını karıştırdı.\n\n**Kartlar, ürenin oluşumundan vücuttan atılmasına kadar olan süreci gösterecek biçimde hangi sırayla dizilmelidir?**",
  s=["2 – 3 – 1 – 4","3 – 2 – 1 – 4","2 – 1 – 3 – 4","1 – 2 – 3 – 4"],
  cel=[None,"Üreye dönüşecek zararlı azotlu atık önce hücrelerde oluşmalıdır; süreç 3. kartla başlayamaz.",
       "Kanla böbreklere taşınan madde üredir; üre karaciğerde oluştuğu için 1. kart 3. karttan sonra gelir.",
       "Ürenin böbreklere taşınması, ürenin oluşmasından önce gerçekleşemez."],
  coz="Hücrelerde proteinlerin kullanılmasıyla zararlı azotlu atık oluşur (2). Bu atık karaciğerde daha az zararlı üreye dönüştürülür (3). Üre kanla böbreklere taşınır (1) ve böbreklerde kandan süzülerek idrarla atılır (4). '2 – 1 – 3 – 4' çeldiricisi, ürenin karaciğerde oluştuğunu bilmeyen öğrenciyi yakalar.")

t(tip="yapı-görev eşleştirme",kalip="görselli",z="kolay",g="P16",
  k="Fizyoterapist annesinin çalıştığı klinikte Vildan, duvarda insan vücudunu sırttan gösteren bir şema gördü.\n\n**Sırttan çizilmiş şemada böbreklerden birini gösteren işaret hangisidir?**",
  s=["Yıldız","Üçgen","Daire","Kare"],
  cel=[None,"Üçgen göğüs boşluğundaki akciğeri gösterir.",
       "Daire karın boşluğunun üst kısmındaki büyük organı, karaciğeri gösterir.",
       "Kare karın boşluğunun üst kısmındaki mideyi gösterir."],
  coz="Böbrekler bel bölgesinde, omurganın iki yanında, sırta yakın yerde bulunan fasulye biçimli organlardır. Şemada bel hizasında, omurganın yanında gösterilen yapı yıldızla işaretlenmiştir. Karaciğer ve mide daha yukarıda, akciğerler ise göğüs boşluğundadır.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P17",
  k="Bir sağlık bilimleri dergisinde, böbreğe gelen kan ile böbrekten ayrılan kandaki bazı maddelerin miktarları karşılaştırmalı bir sütun grafiğinde verildi.\n\n**Sütun grafiğindeki verilerden yola çıkılarak hangi sonuca ulaşılabilir?**",
  s=["Böbrek, kandaki üreyi büyük ölçüde uzaklaştırırken glikozun kanda kalmasını sağlamıştır.",
     "Böbrek, kandaki bütün maddelerin miktarını aynı oranda azaltmıştır.",
     "Böbrekten ayrılan kan, böbreğe gelen kandan daha fazla oksijen taşır.",
     "Böbrek, kandaki karbondioksiti süzerek idrarla vücuttan atmıştır."],
  cel=[None,"Karbondioksit 40'tan 50'ye artmış, glikoz ise 90'dan 88'e inerek neredeyse aynı kalmıştır.",
       "Oksijen 100'den 70'e inmiştir; böbrekten ayrılan kanda oksijen daha azdır.",
       "Karbondioksit böbrekten ayrılan kanda artmıştır; karbondioksit akciğerlerden atılır."],
  coz="Grafikte üre 30 birimden 8 birime inmiştir; böbrek üreyi kandan ayırıp idrara geçirmiştir. Glikoz neredeyse aynı kaldığı için vücudun ihtiyaç duyduğu bu madde kanda tutulmuştur. Oksijenin azalıp karbondioksitin artması böbrek hücrelerinin de oksijen kullandığını gösterir; karbondioksiti vücuttan akciğerler atar.")

t(tip="sıralama-süreç",kalip="uzun şıklı",z="orta",kurgu="KG17",
  k="Türkçe ödevi için \"Bir Su Damlasının Günlüğü\" adlı öykü yazan Yağmur, kahramanı Damla'yı vücutta gezdiriyor. Öyküde Damla önce kanla bir organa gelip orada süzülüyor. Sonra kendini duvarları gerilebilen bir odada bulup saatlerce bekliyor. Sonunda kısa bir kanaldan geçip gün ışığına çıkıyor. Öğretmeni, öyküde bir durağın unutulduğunu söylüyor.\n\n**Yağmur'un öyküye eklemesi gereken bölüm aşağıdakilerden hangisidir?**",
  s=["Süzüldükten sonra ince ve uzun bir borudan aşağı inmesi","Odadan çıkınca yeniden kana karışıp süzülmesi","Süzülmeden önce karaciğerde üreye dönüşmesi","Kısa kanaldan sonra ikinci bir odada bekletilmesi"],
  cel=[None,"Kesedeki idrarın yeniden kana verildiğini düşünür; idrar keseden yalnız dışarıya boşaltılır.",
       "Karaciğerde üreye dönüşen maddeyi su sanır; üreye dönüşen, zararlı azotlu atıktır.",
       "Üretradan sonra da bir depo bulunduğunu düşünür; üretra doğrudan vücut dışına açılır."],
  coz="Öyküdeki ilk organ, kanı süzen böbrektir. Duvarları gerilebilen oda idrar kesesini, kısa kanal ise üretrayı anlatır. İdrar böbrekten keseye kendiliğinden geçmez; üreter adı verilen ince ve uzun borularla taşınır. Bu yüzden öyküde eksik olan durak üreterdir ve süzülme ile bekleme arasına yazılmalıdır.")


t(tip="karşılaştırma",kalip="görselli",z="orta",g="P19",
  k="Kış ve yaz tatillerinde çekilen fotoğraflarına bakan Emir, iki fotoğrafta da vücudundan farklı yollarla madde atıldığını fark etti.\n\n**Fotoğraflardaki durumlarda vücuttan atılan maddeler ve bu maddeleri atan organlar için aşağıdakilerden hangisi doğrudur?**",
  s=["1. durumda akciğerler su buharı ve karbondioksit, 2. durumda deri su ve tuz atmıştır.",
     "1. durumda deri su buharı ve tuz, 2. durumda akciğerler su ve karbondioksit atmıştır.",
     "1. durumda akciğerler üre ve tuz, 2. durumda deri karbondioksit ve su atmıştır.",
     "1. durumda böbrekler su buharı, 2. durumda deri üre ve karbondioksit atmıştır."],
  cel=[None,"Soğukta görünen buhar ağızdan ve burundan çıkan solukla atılır; ter ise deriden çıkar.",
       "Üre ve tuz verilen solukla atılmaz; karbondioksit de ter yoluyla atılmaz.",
       "Böbrekler su buharı atmaz, idrar oluşturur; ter de karbondioksit içermez."],
  coz="1. durumda soğuk havada görünen beyaz bulut, verilen soluktaki su buharının yoğuşmasıdır; akciğerler soluk verirken su buharı ve karbondioksit atar. 2. durumda deri ter yoluyla su ve tuz atar. İki durum da vücuttan atık uzaklaştıran organların yalnız böbrekler olmadığını gösterir.")

CIZ["P72"]=grafik([0,1,2,3,4,5,6,7,8],[([40,30,21,15,10,7,5,4,3],"Kanda kalan fazla vitamin","-o","#c62828"),([0,9,17,23,28,31,33,34,35],"İdrarla atılan toplam vitamin","-s","#1565c0")],
                  "Geçen süre (saat)","Miktar (birim)",gen=(5.8,3.3),ylim=(0,50),deger=True)
t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P72",kurgu="KG3",islev="Öğrenci vitaminin kandaki ve idrardaki miktarının zamanla değişimini yalnız görselden alır.",
  k="Suda çözünen bir vitaminin fazlası vücutta depolanmadığında kandan uzaklaştırılır. Diyetisyen Ayla Hanım, bir gönüllünün kanındaki 40 birimlik fazla vitaminin sekiz saatlik değişimini izleyip grafiğe aktardı ve grafikten üç yorum çıkardı.\n\nI. Böbrekler, üreden başka maddelerin fazlasını da idrara geçirebilir.\nII. İlk iki saatte idrara geçen vitamin, son iki saatte geçenden fazladır.\nIII. Sekizinci saatte fazla vitaminin tamamı idrarla atılmıştır.\n\n**Grafikteki verilere göre bu yorumlardan hangileri doğrudur?**",
  sira=True,dogru="I ve II",s=["Yalnız I","I ve II","II ve III","I, II ve III"],
  cel=["Böbreğin görevini bilir ama iki aralığı hesaplamaz: ilk iki saatte 17, son iki saatte 35 − 33 = 2 birim atılmıştır.",None,
       "Aralıkları doğru karşılaştırır ama idrar eğrisinin 40'a ulaştığını sanır; ayrıca I. yorumu eler.",
       "Eğrinin yataya yaklaşmasını işlemin bittiği biçiminde okur; idrarda 35 birim vardır, kanda 3 birim kalmıştır."],
  coz="Kandaki vitamin azalırken idrardaki vitamin artmaktadır; demek ki böbrekler üre dışındaki fazla maddeleri de idrara geçirebilir (I doğru). İlk iki saatte idrara 17 birim, altıncı ile sekizinci saat arasında 35 − 33 = 2 birim vitamin geçmiştir (II doğru). Sekizinci saatte idrardaki miktar 35 birimdir ve kanda hâlâ 3 birim bulunmaktadır; 40 birimin tamamı atılmamıştır (III yanlış).")


t(tip="bilgi doğrulama",kalip="uzun şıklı",z="kolay",
  k="İnternette karaciğer hakkında okuduğu bilgileri ders kitabıyla karşılaştıran Taylan, boşaltımla ilgili doğru bilgiyi defterine not etmek istiyor.\n\n**Taylan'ın defterine yazması gereken doğru bilgi aşağıdakilerden hangisidir?**",
  s=["Karaciğer, proteinlerin kullanılmasıyla oluşan zararlı azotlu atığı daha az zararlı olan üreye dönüştürür; üre kanla böbreklere taşınır.",
     "Karaciğer, kandaki üreyi süzerek idrar oluşturur ve oluşan idrarı üreter yoluyla idrar kesesine gönderir.",
     "Karaciğer, vücutta oluşan karbondioksiti toplar ve bu atığı ter yoluyla deriden vücut dışına atar.",
     "Karaciğer, idrar kesesinden gelen idrarı depolar ve idrar dolunca bu idrarı vücut dışına atar."],
  cel=[None,"Kanı süzüp idrar oluşturan organ böbrektir; üreter de böbreğe bağlıdır, karaciğere değil.",
       "Karbondioksit akciğerlerden verilen solukla atılır; ter karbondioksit içermez.",
       "İdrarı depolayan yapı idrar kesesidir; karaciğer idrarla ilgili bir görev yapmaz."],
  coz="Hücrelerde proteinler kullanıldığında zararlı azotlu bir atık (amonyak) oluşur. Karaciğer bu atığı daha az zararlı olan üreye dönüştürür; üre kanla böbreklere taşınır ve idrarla atılır. Karaciğer böylece boşaltıma yardımcı olur ama idrar oluşturmaz, depolamaz ya da atmaz.")

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P21",
  k="Belediyenin atık su arıtma tesisini gezen Pelin, tesisin işleyişini böbreklerin görevine benzetti.\n\n**Pelin'in benzetmesine göre tesiste üçgenle gösterilen bölüm, boşaltım sisteminde neyi temsil eder?**",
  s=["İdrarı","Böbreğe gelen kanı","Böbrekten ayrılan kanı","Böbreği"],
  cel=[None,"Böbreğe gelen kan, tesise giren kirli suya benzer; bu da daireyle gösterilmiştir.",
       "Atıkları ayrılmış, böbrekten ayrılan kan; tesisten nehre dönen temiz suya, yani yıldızla gösterilen bölüme benzer.",
       "Böbrek, süzme işleminin yapıldığı tankların tamamına benzer; üçgen yalnız ayrılan atığı gösterir."],
  coz="Tesise giren kirli su böbreğe gelen kana, süzme tankları böbreğe, nehre dönen temiz su ise böbrekten ayrılan kana benzer. Sudan ayrılıp atık kabında toplanan çamur, kandan ayrılıp vücut dışına atılan idrarı temsil eder. Bu yüzden üçgenle gösterilen bölüm idrara karşılık gelir.")

t(tip="hipotez sınama",kalip="bağlam",z="orta",
  k="Kahvaltıda iki bardak çay ve bir bardak su içtiği günlerde Onur, ilk derste tuvalete gitme ihtiyacının arttığını fark etti. Az sıvı içtiği günlerde ise bu ihtiyacı daha geç hissediyordu.\n\n**Onur'un gözlemini açıklayabilecek en uygun hipotez aşağıdakilerden hangisidir?**",
  s=["İçilen sıvı miktarı arttıkça böbreklerde oluşan idrar miktarı da artar.",
     "İçilen sıvı, mideden doğrudan idrar kesesine geçer.",
     "Kahvaltıda yenilen besinler idrar kesesini büyütür.",
     "İdrar yalnız sabah saatlerinde oluşur."],
  cel=[None,"Sıvılar kana geçer, kan böbreklerde süzülür; mide ile idrar kesesi arasında doğrudan bir yol yoktur.",
       "İdrar kesesinin büyüklüğü besinlerle değişmez; kese, içine dolan idrar arttıkça genişler.",
       "Onur az sıvı içtiği günlerde de tuvalete gitmiştir; idrar gün boyunca oluşur."],
  coz="Onur'un gözleminde değişen şey içtiği sıvının miktarıdır. Fazla sıvı içildiğinde kandaki fazla su böbreklerde süzülür ve idrar miktarı artar; kese daha erken dolar. 'Mideden doğrudan keseye geçer' çeldiricisi, sindirim ile boşaltımın bağlantısını kan yoluyla kuramayan öğrencinin yaygın yanılgısıdır.")

t(tip="gözlem yorumlama",kalip="görselli",z="zor",g="P22",
  k="Bir tıp fakültesi öğrencisi, ortaokul öğrencilerine idrar kesesinin iki farklı anını gösteren kesit şemasını tanıttı.\n\n**Kesit şemasındaki iki durum karşılaştırıldığında aşağıdaki çıkarımlardan hangisine ulaşılabilir?**",
  s=["İdrar kesesinin esnek ve kaslı duvarı, idrar biriktikçe gerilerek kesenin genişlemesini sağlar.",
     "İdrar kesesinin duvarı kalınlaştıkça kesenin içindeki idrar miktarı da artar.",
     "2. durumda idrar kesesi kendi içinde daha hızlı idrar üretmeye başlamıştır.",
     "Kese dolduğunda üreterlerden gelen idrar keseye girmeden doğrudan üretraya geçer."],
  cel=[None,"Şemada idrar arttıkça duvar kalınlaşmamış, gerilerek incelmiştir.",
       "İdrar kesesi idrar üretmez; idrar böbreklerde oluşur ve üreterlerle keseye gelir.",
       "Şemada üreterler her iki durumda da keseye açılmaktadır; idrar keseye girmeden üretraya geçmez."],
  coz="1. durumda kese küçük, duvarı kalın ve kıvrımlıdır. 2. durumda içi idrarla dolmuş, kese büyümüş ve duvarı gerilerek incelmiştir. Bu karşılaştırma, kesenin esnek ve kaslı duvarı sayesinde idrar biriktikçe genişleyebildiğini gösterir. 'Duvar kalınlaştıkça idrar artar' çeldiricisi, şemadaki duvar kalınlığını tersine okuyan öğrenciyi yakalar.")

t(tip="varsayım",kalip="bağlam",z="zor",
  k="Fen öğretmeni Barış Bey, sınıfa şu soruyu yöneltti: \"Derimiz hiç ter üretemeseydi, aynı miktarda su içen iki kişiden terleyemeyen kişinin boşaltımı sıcak bir günde nasıl farklı olurdu?\"\n\n**Barış Bey'in sorusuna verilebilecek en uygun cevap aşağıdakilerden hangisidir?**",
  s=["Fazla su ve tuzun atılmasında böbreklerin payı artar, idrar miktarı terleyen kişiye göre fazla olur.",
     "Böbrekler de çalışmayı bırakır, vücuttan hiçbir atık uzaklaştırılamaz.",
     "Üre ve tuz, akciğerlerden verilen solukla atılmaya başlar.",
     "Fazla su deri altında depolanır, idrar miktarı terleyen kişiye göre az olur."],
  cel=[None,"Böbreklerin çalışması terlemeye bağlı değildir; böbrekler kanı süzmeyi sürdürür.",
       "Akciğerler karbondioksit ve su buharı atar; üre ve tuz verilen solukla atılmaz.",
       "Vücuttaki fazla su deri altında depolanmaz; böbreklerde süzülerek idrarla atılır."],
  coz="Terleyen kişi suyun ve tuzun bir kısmını deriden atar. Terleyemeyen kişide bu su ve tuz kanda kalır ve böbreklerde süzülerek idrarla atılır; bu yüzden idrar miktarı artar. Bu varsayım, boşaltım organlarının birbirini tamamlayarak vücuttaki su ve tuz dengesini koruduğunu gösterir.")

t(tip="veri yorumlama",kalip="görselli",z="kolay",g="P23",
  k="Beden eğitimi öğretmeni Duru Hanım, ılık bir günde sağlıklı bir yetişkinin vücudundan atılan suyun yollarını gösteren tabloyu panoya astı.\n\n**Panodaki tabloya göre aşağıdaki ifadelerden hangisi doğrudur?**",
  s=["Vücuttan atılan suyun yarısından fazlası böbreklerce idrarla atılmıştır.",
     "Akciğerlerden atılan su, deriden atılan sudan fazladır.",
     "Deri, vücuttan en çok su atan organdır.",
     "Kalın bağırsaktan atılan su, verilen solukla atılan sudan fazladır."],
  cel=[None,"Verilen solukla 400 mL, terle 500 mL su atılmıştır; akciğerlerden atılan su daha azdır.",
       "Terle atılan su 500 mL, idrarla atılan su 1500 mL'dir; en çok su atan organ böbrektir.",
       "Dışkıyla 100 mL, verilen solukla 400 mL su atılmıştır."],
  coz="Tabloda bir günde atılan toplam su 1500 + 500 + 400 + 100 = 2500 mL'dir. Bunun 1500 mL'si idrarla atılmıştır; bu miktar toplamın yarısından (1250 mL) fazladır. Deri, akciğerler ve kalın bağırsak da su atar ama vücuttaki suyun dengelenmesinde en büyük pay böbreklerindir.")

t(tip="D-Y değerlendirme",kalip="görselli",z="orta",g="P24",
  k="Sınıf içi kısa sınavda Ahmet, tablodaki ifadeleri doğru (D) ya da yanlış (Y) olarak değerlendirdi.\n\n**Ahmet kaç ifadeyi doğru değerlendirmiştir?**",
  s=["3","2","4","5"],
  cel=[None,"1., 3. ve 4. ifadeler doğru değerlendirilmiştir; yalnız iki doğru sayan öğrenci 4. ifadedeki Y'yi gözden kaçırmıştır.",
       "2. ifade yanlış olduğu hâlde Ahmet 'D' yazmıştır; bu ifade de doğru sayılırsa sonuç 4 bulunur.",
       "2. ve 5. ifadelerde Ahmet'in cevabı hatalıdır."],
  coz="1. ve 3. ifadeler doğrudur, Ahmet 'D' yazmıştır. 2. ifade yanlıştır (idrarı böbrekten keseye üreter taşır) ama Ahmet 'D' yazmıştır. 4. ifade yanlıştır (karaciğer üre depolamaz), Ahmet 'Y' yazarak doğru değerlendirmiştir. 5. ifade doğrudur ama Ahmet 'Y' yazmıştır. Ahmet 1, 3 ve 4. ifadeleri doğru değerlendirmiştir.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P25",
  k="Biyoloji öğretmeni Melis Hanım, karaciğer ile böbrek arasındaki ilişkiyi açıklamak için kan damarlarındaki maddeleri farklı biçimli taneciklerle gösteren bir şema çizdi.\n\n**Şemada karaciğere üçgen biçimli taneciklerle giren kanın, karaciğerden yuvarlak taneciklerle çıkmasının nedeni aşağıdakilerden hangisidir?**",
  s=["Karaciğerin zararlı azotlu atığı daha az zararlı olan üreye dönüştürmesi",
     "Karaciğerin kandaki üreyi süzerek idrar oluşturması",
     "Karaciğerin kandaki bütün atıkları depolayıp kandan uzaklaştırması",
     "Böbreklerin süzdüğü üreyi karaciğere geri göndermesi"],
  cel=[None,"İdrarı karaciğer değil böbrek oluşturur; şemada idrar böbrekten çıkan üreterle gösterilmiştir.",
       "Tanecikler karaciğerde depolanmamış, biçim değiştirerek kanla böbreğe taşınmıştır.",
       "Şemadaki oklar kanın karaciğerden böbreğe aktığını gösterir; böbrekten karaciğere üre gönderilmez."],
  coz="Hücrelerde oluşan zararlı azotlu atık (üçgenler) kanla karaciğere gelir. Karaciğer bu atığı daha az zararlı olan üreye (yuvarlaklar) dönüştürür. Üre kanla böbreğe taşınır ve böbrekte süzülerek idrarla atılır. Şemadaki tanecik biçiminin değişmesi bu dönüşümü temsil eder.")

t(tip="kavram ilişkilendirme",kalip="görselli",z="zor",g="P26",
  k="Konuyu kavram haritasıyla özetleyen Sena, haritadaki bazı kavramların yerine harf yazdı.\n\n**Kavram haritasındaki K, L ve M harflerinin yerine sırasıyla hangi kavramlar yazılmalıdır?**",
  s=["Zararlı azotlu atık – Üre – İdrar","Üre – Zararlı azotlu atık – İdrar","Zararlı azotlu atık – İdrar – Üre","Karbondioksit – Üre – Ter"],
  cel=[None,"Karaciğer üreyi zararlı atığa dönüştürmez; tersine, zararlı azotlu atığı üreye dönüştürür.",
       "Karaciğer idrar oluşturmaz; böbreğin süzerek oluşturduğu şey idrardır.",
       "Karbondioksit karaciğere taşınıp dönüştürülmez; ter ise deriyle ilişkili ayrı bir dalda yer alır."],
  coz="Hücrelerde zararlı azotlu atık oluşur (K) ve karaciğere taşınır. Karaciğer bu atığı üreye dönüştürür (L); üre kanla böbreğe gelir. Böbrek kanı süzerek idrar (M) oluşturur. Haritadaki oklar ve bağlantı sözcükleri birlikte okunduğunda yalnız bu sıralama anlamlı cümleler kurar.")

t(tip="sıralama-süreç",kalip="görselli",z="zor",g="P27",
  k="Sağlık fuarındaki bir standı gezen Alp, vücut şemasında bazı organların işaretlendiğini gördü. Görevli, Alp'e karaciğerde oluşan ürenin vücuttan atılana kadar izlediği yolu sordu.\n\n**Ürenin oluştuğu yerden itibaren uğradığı yapılar, şemadaki işaretlerle hangi seçenekte doğru sıralanmıştır?**",
  s=["Yıldız – Üçgen – Kare – Daire","Üçgen – Yıldız – Kare – Daire","Yıldız – Kare – Üçgen – Daire","Yıldız – Üçgen – Daire – Kare"],
  cel=[None,"Üre böbrekte değil karaciğerde oluşur; yol yıldızla gösterilen karaciğerden başlar.",
       "Üreter (kare) böbrekten sonra gelir; üre önce kanla böbreğe ulaşıp idrara geçmelidir.",
       "İdrar, kese (daire) dolmadan önce üreter (kare) yoluyla keseye taşınır; kese üreterden sonra gelir."],
  coz="Üre karaciğerde (yıldız) oluşur ve kanla böbreğe (üçgen) taşınır. Böbrekte idrara geçen üre üreterle (kare) idrar kesesine (daire) ulaşır, ardından üretrayla atılır. Bu yüzden doğru sıra yıldız, üçgen, kare, dairedir. Soru, ürenin hem oluştuğu hem de atıldığı yeri bilmeyi ve yapıları vücut şemasında tanımayı gerektirir.")

t(tip="olumsuz kök",kalip="görselli",z="orta",g="P28",
  k="Okul koridorundaki \"Vücudumuzun atık yönetimi\" posterine bakan Efe, posterdeki organları ve uzaklaştırdıkları atıkları not etti.\n\n**Efe'nin aldığı notlardan hangisi posterdeki organlardan biri için yanlıştır?**",
  s=["Kalın bağırsak, kandaki üreyi süzerek idrar oluşturur.",
     "Akciğerler, karbondioksit ve su buharını verilen solukla atar.",
     "Deri, su ve tuzu ter yoluyla vücuttan atar.",
     "Böbrekler, üre, fazla su ve tuzu idrarla atar."],
  cel=[None,"Bu not doğrudur; posterde akciğerlerin yanında solukla çıkan gaz gösterilmiştir.",
       "Bu not doğrudur; posterde derinin üzerinde ter damlaları gösterilmiştir.",
       "Bu not doğrudur; posterde böbreklerin altında idrar damlası gösterilmiştir."],
  coz="Posterde akciğerler, deri, böbrekler ve kalın bağırsak birlikte gösterilmiştir. Kalın bağırsak sindirilmemiş besin artıklarını dışkı olarak vücuttan uzaklaştırır; kanı süzüp idrar oluşturmaz. İdrarı oluşturan organ böbrektir. Diğer üç not, posterde her organın yanında gösterilen atıklarla uyumludur.")

t(tip="görüş değerlendirme",kalip="grafikli",z="zor",g="P29",
  k="Bir araştırma grubunun yaz boyunca topladığı verilere dayanan çizgi grafiği sınıfta tartışıldı.\nHira: \"Sıcaklık 15 °C'den 35 °C'ye çıktığında terle atılan su artarken idrarla atılan su azalmış, ikisinin toplamı ise artmıştır.\"\nNil: \"35 °C'de ter ve idrarla atılan su toplamı, 15 °C'dekine eşittir.\"\nRüzgâr: \"Her sıcaklıkta idrarla atılan su, terle atılan sudan fazladır.\"\nBatu: \"Sıcakta idrar azaldığına göre böbrekler kanı süzmeyi bırakmıştır.\"\n\n**Hangi öğrencinin yorumu çizgi grafiğindeki verilerle desteklenir?**",
  s=["Hira","Nil","Rüzgâr","Batu"],
  cel=[None,"15 °C'de toplam 0,3 + 1,7 = 2,0 L, 35 °C'de 2,2 + 0,6 = 2,8 L'dir; toplamlar eşit değildir.",
       "30 °C'de ter 1,5 L, idrar 0,9 L'dir; bu sıcaklıkta terle atılan su daha fazladır.",
       "35 °C'de bile 0,6 L idrar oluşmuştur; böbrekler çalışmayı sürdürmüştür."],
  coz="Grafikte sıcaklık arttıkça ter 0,3 L'den 2,2 L'ye çıkmış, idrar 1,7 L'den 0,6 L'ye inmiştir. Toplam ise 2,0 L'den 2,8 L'ye yükselmiştir; sıcakta vücut daha çok su kaybeder. Böbrekler, deriden kaybedilen suyu dengelemek için daha az su içeren idrar oluşturur. Nil'in yorumu, iki çizginin ters yönde değişmesini toplamın sabit kalması sanan öğrenciyi yakalar.")

t(tip="karşılaştırma",kalip="uzun şıklı",z="orta",
  k="Adları birbirine çok benzeyen üreter ile üretrayı sürekli karıştıran arkadaşına yardım etmek isteyen Lale, iki yapıyı kısa bir açıklamayla karşılaştırmaya karar verdi.\n\n**Lale'nin iki yapı arasındaki farkı anlatırken kullanabileceği en doğru açıklama hangisidir?**",
  s=["Üreter, böbrekte oluşan idrarı idrar kesesine taşır; üretra ise idrar kesesindeki idrarı vücut dışına atar.",
     "Üreter, idrar kesesindeki idrarı vücut dışına atar; üretra ise böbrekte oluşan idrarı idrar kesesine taşır.",
     "Üreter, böbreğe kan getiren bir damardır; üretra ise böbrekten idrar kesesine idrar taşıyan bir borudur.",
     "Üreter ile üretra aynı yapının iki farklı adıdır; ikisi de idrarı böbrekten idrar kesesine taşır."],
  cel=[None,"Bu açıklamada iki yapının görevleri yer değiştirmiştir.",
       "Üreter kan damarı değildir; idrar taşır. Böbrekten keseye idrar taşıyan yapı da üretra değil üreterdir.",
       "Üreter ve üretra farklı yerlerde bulunan farklı yapılardır; her böbrekten bir üreter çıkar, üretra ise tektir."],
  coz="Her böbrekten bir üreter çıkar ve böbrekte oluşan idrarı idrar kesesine taşır. Üretra ise idrar kesesinden çıkan tek kanaldır; kesede biriken idrarı vücut dışına atar. Bu iki yapının görevlerini yer değiştirmek, adlarının benzemesinden kaynaklanan en sık hatadır.",kurgu="KG1")

t(tip="deney tasarımı",kalip="bağlam",z="orta",
  k="Zehra, \"Ortam sıcaklığı arttıkça terleme artar ve idrar miktarı azalır.\" hipotezini sınamak için ailesinin yardımıyla iki hafta sürecek bir çalışma planlıyor.\n\n**Zehra'nın planında sabit tutması gereken değişken aşağıdakilerden hangisidir?**",
  s=["Gün boyunca içilen su miktarı","Ortam sıcaklığı","Gün sonunda ölçülen idrar miktarı","Terle kaybedilen su miktarı"],
  cel=[None,"Ortam sıcaklığı, Zehra'nın etkisini araştırdığı bağımsız değişkendir; değiştirilmelidir.",
       "İdrar miktarı, sıcaklığa bağlı olarak değişmesi beklenen bağımlı değişkendir.",
       "Terle kaybedilen su da sıcaklıkla değişmesi beklenen ve ölçülen bir değişkendir."],
  coz="Zehra'nın bağımsız değişkeni ortam sıcaklığıdır; terleme ve idrar miktarı ise ölçeceği bağımlı değişkenlerdir. İçilen su miktarı da idrar miktarını etkilediği için her gün aynı tutulmalıdır. Aksi hâlde idrardaki değişimin sıcaklıktan mı, içilen sudan mı kaynaklandığı anlaşılamaz.")

CIZ["P73"]=cubuk(["1. menü\n(40 g protein)","2. menü\n(60 g protein)","3. menü\n(80 g protein)","4. menü\n(100 g protein)"],[13,20,27,33],"İdrarla atılan üre (g)",renk="#b39ddb",ylim=(0,40))
t(tip="neden-sonuç",kalip="grafikli",z="orta",g="P73",kurgu="KG17",islev="Öğrenci menülerdeki protein miktarı ile atılan üre arasındaki ilişkiyi yalnız görselden alır.",
  k="Beslenme bilimi öğrencisi Taner, aynı kişinin farklı haftalarda uyguladığı dört menüyü inceliyor. Menülerde içilen su ve toplam enerji aynı, protein miktarı farklıdır. Taner her menü için bir günde idrarla atılan üreyi ölçüp sütun grafiğini hazırlıyor.\n\n**Taner'in grafiğindeki değişimin nedeni aşağıdakilerden hangisidir?**",
  s=["Proteinler kullanıldıkça karaciğerde daha çok üre oluşması","Proteinlerin fazlasının böbreklerde üreye dönüştürülmesi","Proteinlerin sindirilmeden doğrudan idrara geçmesi","Protein arttıkça böbreklerin daha çok su süzmesi"],
  cel=[None,"Ürenin atıldığı yer ile oluştuğu yeri karıştırır; böbrek üreyi üretmez, kandan süzer.",
       "Üreyi sindirilmemiş besin sanır; proteinler sindirilip hücrelerde kullanıldıktan sonra azotlu atık oluşur.",
       "Grafikte ölçülmeyen su miktarını neden sayar; menülerde içilen suyun aynı olduğunu gözden kaçırır."],
  coz="Menüdeki protein 40 gramdan 100 grama çıktıkça idrardaki üre 13 gramdan 33 grama yükselmiştir. Proteinler hücrelerde kullanılınca zararlı azotlu atık oluşur; karaciğer bu atığı daha az zararlı olan üreye dönüştürür. Üre kanla böbreklere taşınıp süzülür. Kullanılan protein arttığında oluşan üre de, idrarla atılan üre de artar.")


t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",kurgu="KG15",
  k="Bekleme salonundaki sağlık dergisini okuyan Kemal Bey, boşaltıma yardımcı organlarla ilgili şu bilgileri not aldı:\n\nI. Karaciğer, oluşturduğu üreyi doğrudan idrar kesesine boşaltır.\nII. Deri, ter yoluyla vücuttan su, tuz ve az miktarda üre atar.\nIII. Akciğerler, verilen solukla karbondioksit ve su buharı atar.\n\n**Kemal Bey'in notlarından hangileri doğrudur?**",
  sira=True,dogru="II ve III",s=["Yalnız II","I ve III","II ve III","I, II ve III"],
  cel=["Su buharını atık saymayıp III. notu eler; akciğerler verilen solukla su buharını da uzaklaştırır.",
       "Ürenin karaciğerde oluştuğunu bilir ama kana verilip böbreklerde süzüldüğünü atlar; terdeki üreyi de yanlış sayar.",None,
       "Karaciğerin üre oluşturduğunu okuyunca I. notun kalanına bakmaz; üre keseye doğrudan geçmez."],
  coz="Karaciğer üreyi oluşturur ama bu üre önce kanla böbreklere taşınır; idrar kesesine ancak böbrekte süzülüp idrarın içinde ulaşır (I yanlış). Deri ter yoluyla su, tuz ve az miktarda üre atar (II doğru). Akciğerler verilen solukla karbondioksit ve su buharını uzaklaştırır (III doğru). Doğru notlar II ve III'tür.")


t(tip="hata bulma",kalip="uzun şıklı",z="zor",
  k="Okul gazetesine \"Böbreklerimiz\" başlıklı bir yazı hazırlayan Defne'nin yazısındaki cümlelerden biri bilimsel olarak hatalıdır:\n(1) Böbrekler bel bölgesinde, omurganın iki yanında bulunur. (2) Böbreklere atardamarla getirilen kan süzülür ve atıklar kandan ayrılır. (3) Böbrekten ayrılan toplardamardaki kanda üre, böbreğe gelen kandakinden fazladır. (4) Oluşan idrar, üreterlerle idrar kesesine taşınır.\n\n**Defne'nin yazısındaki hatalı cümle ve doğru düzeltmesi hangi seçenekte verilmiştir?**",
  s=["3. cümle; böbrekten ayrılan toplardamardaki kanda üre, böbreğe gelen kandakinden azdır.",
     "1. cümle; böbrekler karın boşluğunun ön tarafında, göğüs kafesinin içinde bulunur.",
     "2. cümle; böbreklere kan toplardamarla getirilir ve süzülmeden geri gönderilir.",
     "4. cümle; oluşan idrar, üretralarla böbreklerden idrar kesesine taşınır."],
  cel=[None,"Böbrekler bel bölgesinde, omurganın iki yanında, sırta yakın bulunur; 1. cümle doğrudur.",
       "Böbreğe kan atardamarla gelir ve böbrekte süzülür; 2. cümle doğrudur, önerilen düzeltme hatalıdır.",
       "İdrarı böbrekten keseye üreterler taşır; 4. cümle doğrudur, önerilen düzeltme yeni bir hata ekler."],
  coz="Böbrek kanı süzerek üreyi idrara geçirir; bu yüzden böbrekten ayrılan toplardamardaki kanda üre, böbreğe gelen atardamardaki kandan azdır. Defne'nin 3. cümlesi bu ilişkiyi tersine kurmuştur. Diğer cümleler doğrudur; onlar için önerilen 'düzeltmeler' ise doğru bilgiyi bozmaktadır.")

t(tip="model-benzetme",kalip="görselli",z="zor",g="P31",
  k="Köyündeki su deposunu inceleyen Tuna, deponun boşaltım sistemindeki bir yapıya ve ona bağlı borulara çok benzediğini düşündü.\n\n**Tuna'nın benzetmesinde su deposu, depoya giren iki boru ve depodan çıkan tek boru sırasıyla hangi yapılara karşılık gelir?**",
  s=["İdrar kesesi – Üreterler – Üretra","Böbrek – Atardamarlar – Üreter","İdrar kesesi – Üretralar – Üreter","Böbrek – Üreterler – Üretra"],
  cel=[None,"Böbrek sıvıyı depolamaz, süzer; ayrıca böbreğe bağlı atardamar iki değil tektir.",
       "Keseye giren iki yapı üreterdir; üretra tektir ve keseden çıkar.",
       "Depo görevini böbrek değil idrar kesesi yapar; üreterler de böbreğe değil keseye idrar getirir."],
  coz="Su deposu suyu bir süre biriktirdiği için idrar kesesine benzer. Depoya iki ayrı kaynaktan su getiren borular, iki böbrekten keseye idrar getiren iki üretere karşılık gelir. Depodan çıkan ve musluğa giden tek boru ise idrarı keseden vücut dışına atan üretraya benzer. Kapalı musluk da kesenin idrarı istendiğinde boşaltmasını temsil eder.")

GEM["P71"]=("Single clear side-view cutaway illustration of a glass home aquarium with two small orange fish and a few green plants. Attached to the outside wall is a transparent box filter shown in cross-section: a tube takes cloudy greenish water from the tank into the filter box, the water passes through a thick yellow sponge that is visibly full of trapped brown dirt, and clear water flows back into the tank through a small spout. Small plain arrows show the direction of water. The dirt stays in the sponge; do NOT show any drain, waste pipe or waste container leaving the filter. No people. No text, letters or numbers.",[])
t(tip="model-benzetme",kalip="görselli",z="zor",g="P71",kurgu="KG12",islev="Öğrenci filtrede ayrılan kirlerin nereye gittiği bilgisini yalnız görselden alır.",
  k="Akvaryumunun filtresini temizleyen Doğa, filtrenin çalışmasını böbreğe benzetti: \"Kirli su kanı, sünger böbreği, akvaryuma dönen su da böbrekten çıkan kanı temsil eder.\" Ağabeyi, benzetmenin işe yaradığını ama bir yönden eksik kaldığını söyledi.\n\n**Akvaryum filtresi, böbreğin çalışmasıyla ilgili aşağıdakilerden hangisini gösterememektedir?**",
  s=["Ayrılan atıkların bir kanalla dışarı taşınmasını","Sıvının süzülmek üzere sürekli içeri alınmasını","Atıkların sıvıdan ayrılarak azaltılmasını","Süzülen sıvının geldiği yere geri dönmesini"],
  cel=[None,"Filtreye su girişini atlar; kirli suyun tüpten alınması, kanın böbreğe gelmesini gösterir.",
       "Süngerdeki kirleri görmez; filtre suyu kirden arındırdığı için bu yönü temsil eder.",
       "Akvaryuma dönen temiz suyu fark etmez; bu akış, süzülen kanın dolaşıma dönmesine karşılık gelir."],
  coz="Filtre suyu içeri alır, kirleri süngerde ayırır ve suyu akvaryuma geri verir; bu üç yön kanın böbreğe gelmesine, süzülmesine ve dolaşıma dönmesine benzer. Ancak filtrede kirler süngerde birikip kalır. Böbrekte ise kandan ayrılan maddeler idrarı oluşturur ve idrar üreterle böbrekten uzaklaştırılır. Model bu taşınmayı gösteremez.")


t(tip="deney tasarımı",kalip="görselli",z="orta",g="P33",
  k="Yiğit, iki farklı kaba huni yardımıyla eşit miktarda su doldurarak sınıfta bir gösteri yaptı ve sonuçları resimledi.\n\n**Yiğit bu gösteriyle kapların hangi özelliğini idrar kesesine benzerlik açısından sınamıştır?**",
  s=["İçine sıvı doldukça yırtılmadan genişleyebilme","Sıvıyı süzerek içindeki atıkları ayırabilme","Sıvıyı bir yerden başka bir yere taşıyabilme","Sıvının rengini ve kokusunu değiştirebilme"],
  cel=[None,"Süzme böbreğin özelliğidir; gösteride kaplara saf su doldurulmuş, süzme yapılmamıştır.",
       "Sıvıyı taşımak üreter ve üretranın özelliğidir; gösteride kaplar sıvıyı taşımamış, tutmuştur.",
       "Gösteride sıvının rengi ya da kokusu karşılaştırılmamıştır."],
  coz="Gösteride iki kaba aynı miktarda su doldurulmuş, balon genişleyerek suyu tutmuş, kâğıt torba ise genişleyemeyip yırtılmıştır. Bu düzenek, kapların doldukça genişleyebilme özelliğini sınar. İdrar kesesi de esnek, kaslı duvarı sayesinde idrar biriktikçe genişler; bu yüzden modelde balon kullanılması daha uygundur.")

t(tip="karar-tercih",kalip="bağlam",z="kolay",kurgu="KG8",
  k="Kart oyunu oynayan kardeşler Mina ile Kuzey, ipuçlarından organı bulmaya çalışıyor. Mina'nın okuduğu kartta şunlar yazıyor: \"Vücuttan su uzaklaştırırım. Attığım maddeler arasında karbondioksit vardır. İdrar oluşturmam.\"\n\n**Kuzey'in bu üç ipucuna uyan organ olarak söylemesi gereken cevap hangisidir?**",
  s=["Akciğer","Böbrek","Deri","Karaciğer"],
  cel=[None,"Yalnız su uzaklaştırma ipucuna bakar; böbrek idrar oluşturduğu için üçüncü ipucuna uymaz.",
       "Terle su atıldığını hatırlar ama ikinci ipucunu atlar; terle su, tuz ve az miktarda üre atılır.",
       "Üre oluşturmayı atık uzaklaştırma sayar; karaciğer zararlı atığı dönüştürür, vücuttan su atmaz."],
  coz="Vücuttan su uzaklaştıran organlar böbrek, deri ve akciğerdir; karaciğer bu nedenle elenir. Attığı maddeler arasında karbondioksit bulunan organ akciğerdir, çünkü verilen solukta karbondioksit ve su buharı vardır. İdrar oluşturmama ipucu da böbreği eler. Üç ipucuna birden uyan tek organ akciğerdir.")


t(tip="karar-tercih",kalip="görselli",z="kolay",g="P34",
  k="Üç grubun atık malzemelerle hazırladığı boşaltım sistemi modelleri sınıfta sergilendi. Öğretmen, yapı sayısı ve bağlantıları doğru olan modeli ödüllendirecek.\n\n**Öğretmenin ödüllendirmesi gereken model hangi gruba aittir?**",
  s=["1. grup","2. grup","3. grup","2. ve 3. gruplar"],
  cel=[None,"2. grubun modelinde idrar kesesi yoktur; idrarın biriktiği yer gösterilmemiştir.",
       "3. grubun modelinde yalnız bir böbrek ve bir üreter vardır; vücutta iki böbrek bulunur.",
       "İki modelde de eksik yapı vardır: 2. grupta idrar kesesi, 3. grupta bir böbrek ve üreter eksiktir."],
  coz="Boşaltım sisteminde iki böbrek, her böbrekten çıkan birer üreter, bir idrar kesesi ve bir üretra bulunur. 1. grubun modelinde iki sünger, iki pipet, bir balon ve bir hortum vardır; yapıların sayısı ve bağlantıları doğrudur. 2. grupta idrar kesesi, 3. grupta ise bir böbrek ile bir üreter eksiktir.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",
  k="Küçük kardeşi Aras, ablası Ada'ya \"Böbrekler sürekli idrar oluşturuyorsa neden sürekli tuvalete gitmiyoruz?\" diye sordu.\n\n**Ada'nın kardeşine vereceği en doğru açıklama aşağıdakilerden hangisidir?**",
  s=["Oluşan idrar idrar kesesinde biriktirilir, kese dolunca boşaltılır.",
     "Böbrekler yalnız tuvalete gitmeden hemen önce idrar oluşturur.",
     "Oluşan idrarın büyük kısmı terle deriden atılır.",
     "Üreterler idrarı tuvalete gidene kadar böbreğe geri gönderir."],
  cel=[None,"Böbrekler gün boyunca kesintisiz idrar oluşturur; idrar oluşumu tuvalet ihtiyacına göre başlamaz.",
       "Ter ve idrar ayrı yapılarda oluşur; idrar deriden atılmaz.",
       "Üreterler idrarı böbrekten keseye taşır; idrarı böbreğe geri göndermez."],
  coz="Böbrekler kanı sürekli süzer ve idrar da sürekli oluşur. Oluşan idrar üreterlerle idrar kesesine taşınır ve kesede birikir. Kese dolunca tuvalete gitme ihtiyacı duyulur ve idrar üretrayla atılır; idrar kesesi sayesinde sürekli tuvalete gitmek gerekmez.")

GEM["P74"]=("Single full-body illustration of a motorcyclist standing next to a parked motorcycle, seen from BEHIND at a slight angle, wearing four clearly separate protective items over plain light-grey clothes: a red helmet on the head, a blue shoulder-and-upper-back protector, a wide black padded elastic belt around the waist at the lower back, and green knee-and-shin guards. "+_ISARET+" Place a star pointing at the upper-back protector, a triangle pointing at the wide waist belt, a circle pointing at the helmet, and a square pointing at one knee guard. Do NOT draw any internal organs. No text, letters, numbers or logos.",[])
t(tip="yapı-görev eşleştirme",kalip="görselli",z="orta",g="P74",kurgu="KG15",islev="Öğrenci koruyucu ekipmanların vücuttaki yerini yalnız görselden alır.",
  k="Uzun yola çıkacak motosikletçi Ilgın, dört koruyucu ekipmanını giydi. Satıcı ekipmanlardan birinin, kanı süzerek idrar oluşturan organların bulunduğu bölgeyi darbelerden ve sarsıntıdan koruduğunu söylemişti.\n\n**Satıcının sözünü ettiği ekipman hangi işaretle gösterilmiştir?**",
  s=["Üçgen","Yıldız","Daire","Kare"],
  cel=[None,"Böbreklerin göğüs hizasında, akciğerlerin arkasında olduğunu düşünür; böbrekler daha aşağıda, bel bölgesindedir.",
       "En önemli organı koruyan ekipmanı seçer; kask beyni korur, idrar oluşturan organlar başta değildir.",
       "Dizlikleri vücudun alt bölümünü koruyan ekipman sayıp seçer; böbrekler bacaklarda değil bel hizasındadır."],
  coz="Kanı süzerek idrar oluşturan organlar böbreklerdir. Böbrekler bel bölgesinde, omurganın iki yanında yer alır. Dört ekipmandan bel bölgesini saran, üçgenle gösterilen kalın kuşaktır; bu yüzden böbrekleri darbeden koruyan ekipman odur. Yıldızla gösterilen parça sırtın üst bölümünü, daire başı, kare ise dizleri korur.")


t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P36",
  k="Bir araştırmacı, karaciğere giren ve karaciğerden çıkan kandaki iki maddenin miktarını ölçerek sonuçları sütun grafiğinde gösterdi.\n\n**Sütun grafiğindeki değişimin nedeni ve sonucu birlikte hangi seçenekte doğru açıklanmıştır?**",
  s=["Karaciğer zararlı azotlu atığı üreye dönüştürmüştür; bu üre kanla böbreklere taşınıp idrarla atılır.",
     "Karaciğer üreyi zararlı azotlu atığa dönüştürmüştür; bu atık terle deriden atılır.",
     "Karaciğer kandaki üreyi süzmüştür; süzülen üre idrar kesesinde depolanır.",
     "Karaciğer zararlı azotlu atığı kandan süzmüştür; bu atık akciğerlerden verilen solukla atılır."],
  cel=[None,"Grafikte zararlı azotlu atık azalmış, üre artmıştır; dönüşüm tersine değil, atıktan üreye doğrudur.",
       "Karaciğerden çıkan kanda üre azalmamış, 10'dan 40'a artmıştır; karaciğer üreyi süzmez.",
       "Azalan zararlı atığın yerine üre artmıştır; atık süzülmemiş, üreye dönüştürülmüştür. Akciğerler üre atmaz."],
  coz="Karaciğerden çıkan kanda zararlı azotlu atık 40 birimden 5 birime inmiş, üre ise 10 birimden 40 birime çıkmıştır. Bu, karaciğerin zararlı azotlu atığı daha az zararlı olan üreye dönüştürdüğünü gösterir. Oluşan üre kanla böbreklere taşınır ve süzülerek idrarla atılır. Soru, grafikteki iki değişimi birlikte yorumlamayı gerektirir.")

t(tip="görüş değerlendirme",kalip="uzun şıklı",z="zor",
  k="Sınıf panosundaki \"Böbreklerimiz olmasaydı ne olurdu?\" sorusuna öğrenciler farklı cevaplar yazdı.\n\n**Panoya yazılan cevaplardan hangisi bilimsel olarak en doğrusudur?**",
  s=["Kanda üre, fazla su ve tuz birikirdi; deri bu maddelerin bir kısmını atsa da tek başına yeterli olmazdı.",
     "Hiçbir şey değişmezdi; çünkü üre, fazla su ve tuzun tamamı terle deriden kolayca atılabilirdi.",
     "Yalnız idrar kesesi boş kalırdı; atıklar karaciğerde depolanarak zararsız hâle getirilirdi.",
     "Akciğerler böbreklerin görevini üstlenir, üreyi ve tuzu verilen solukla vücut dışına atardı."],
  cel=[None,"Ter yoluyla yalnız az miktarda üre atılabilir; deri böbreklerin görevini tek başına üstlenemez.",
       "Karaciğer atıkları depolamaz; zararlı azotlu atığı üreye dönüştürür ve üreyi atacak olan böbreklerdir.",
       "Akciğerler karbondioksit ve su buharı atar; üre ve tuz verilen solukla atılamaz."],
  coz="Böbrekler kandaki üre, fazla su ve tuzu süzerek vücuttan uzaklaştıran temel organlardır. Böbrekler olmasaydı bu maddeler kanda birikirdi. Deri ter yoluyla su, tuz ve az miktarda üre atsa da bu, böbreklerin işini karşılamaya yetmez. Diğer seçenekler, başka organlara böbreklerin görevini yükleyen yaygın yanılgılardır.")

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

o(tip="yapı-görev",z="kolay",g="P37",
  k="Bilim şenliğindeki bir standda boşaltım sistemini gösteren bir şema sergilendi. Şemadaki bazı yapılar işaretlerle gösterildi ve ziyaretçilerden bu yapıları tanımaları istendi.",
  p=[("Yıldız, üçgen, daire ve kare ile gösterilen yapıların adlarını yazınız.",
      "Yıldız: böbrek; üçgen: üreter; daire: idrar kesesi; kare: üretra.",4,
      "Her doğru adlandırma 1 puandır; üreter ile üretranın yerini karıştıran öğrenci diğer ikisini doğru yazdıysa 2 puan alır."),
     ("Daireyle gösterilen yapının görevini ve bu görevi yapabilmesini sağlayan özelliğini açıklayınız.",
      "İdrar kesesi, üreterlerle gelen idrarı bir süre depolar. Duvarı esnek ve kaslı olduğu için idrar biriktikçe genişler, boşaldığında küçülür.",3,
      "Yalnız 'idrarı depolar' yazıp esneklik ya da kaslı yapıdan söz etmeyen öğrenciye 2 puan; görevi 'idrar üretir' diye yazana puan verilmez."),
     ("Üçgenle gösterilen yapı tıkanırsa, yıldızla gösterilen yapıda oluşan idrar nasıl etkilenir? Açıklayınız.",
      "Bir üreter tıkanırsa o taraftaki böbrekte oluşan idrar, idrar kesesine ulaşamaz; öteki böbrekte oluşan idrar ise kendi üreteriyle keseye taşınmaya devam eder.",3,
      "O taraftaki idrarın keseye ulaşamayacağını yazıp öteki tarafın çalışmayı sürdürdüğünü belirtmeyen öğrenciye 2 puan; 'bütün idrar durur' yazana 1 puan verilir.")])

o(tip="veri analizi",z="orta",g="P38",
  k="Bir hastane laboratuvarının eğitim amaçlı hazırladığı tabloda; böbreğe atardamarla giren kandan, böbrekten toplardamarla çıkan kandan ve üreterdeki idrardan alınan örneklerdeki bazı maddeler karşılaştırıldı.",
  p=[("Böbreğe giren kan ile böbrekten çıkan kanı üre miktarı bakımından karşılaştırınız. Farkın nedenini açıklayınız.",
      "Böbreğe giren kanda üre 30 birim, böbrekten çıkan kanda 8 birimdir. Böbrek kanı süzerek üreyi kandan ayırıp idrara geçirdiği için böbrekten ayrılan kanda üre azalmıştır.",4,
      "Değerleri doğru karşılaştırıp nedeni yazmayan öğrenciye 2 puan; nedeni doğru yazıp değerlere değinmeyen öğrenciye 2 puan verilir."),
     ("Üreterdeki idrarda kan hücrelerinin bulunmamasından yararlanarak böbreğin süzme işlevi hakkında bir çıkarım yazınız.",
      "Böbrek, kandaki üre, su ve tuz gibi maddeleri idrara geçirirken kan hücreleri gibi büyük yapıları süzmez ve kanda tutar. Böbrek seçici bir süzgeç gibi çalışır.",3,
      "Kan hücrelerinin kanda kaldığını yazıp böbreğin seçici süzme yaptığı sonucunu çıkarmayan öğrenciye 2 puan verilir."),
     ("Üreterdeki idrarın vücut dışına atılana kadar izleyeceği yolu yazınız.",
      "Üreter → idrar kesesi (idrar burada bir süre depolanır) → üretra → vücut dışı.",3,
      "Yapıları doğru sırayla yazıp kesenin depolama görevini belirtmeyen öğrenciye 2 puan; üreter ile üretrayı karıştırana 1 puan verilir.")],kurgu="KG3",islev="Öğrenci kan ve idrardaki maddelerin miktarı bilgisini yalnız görselden alır.")

o(tip="model değerlendirme",z="orta",g="P39",
  k="Bir grup öğrenci, atık malzemelerden yaptığı boşaltım sistemi modelini fen bilimleri dersinde sundu. Modelde yumurta kolisinden kesilmiş parçalar, pipetler, yan yatırılmış küçük bir plastik şişe, kırmızı bir kablo borusu ile kırmızı ve mavi yün ipler kullanıldı.",
  p=[("Modeldeki yumurta kolisi parçalarını, pipetleri, plastik şişeyi ve kablo borusunu boşaltım sisteminde temsil ettikleri yapılarla eşleştiriniz.",
      "Yumurta kolisi parçaları: böbrekler; pipetler: üreterler; plastik şişe: idrar kesesi; kablo borusu: üretra.",4,
      "Her doğru eşleştirme 1 puandır; pipetleri ve kablo borusunu yer değiştirerek eşleştiren öğrenci diğer iki eşleştirme doğruysa 2 puan alır."),
     ("Kırmızı ve mavi yün ipler hangi yapıları temsil ediyor olabilir? Bu yapıların böbrekle ilişkisini açıklayınız.",
      "Kırmızı ip böbreğe kan getiren atardamarı, mavi ip böbrekten kan götüren toplardamarı temsil eder. Atardamar süzülecek kanı böbreğe getirir, toplardamar ise atıkları azalmış kanı böbrekten uzaklaştırır.",3,
      "Damarları doğru belirtip kanın akış yönünü ya da süzme ilişkisini açıklamayan öğrenciye 2 puan verilir."),
     ("Modeldeki plastik şişenin, temsil ettiği yapının gösteremediği bir özelliğini belirtiniz. Bu eksikliği giderecek bir malzeme öneriniz.",
      "Plastik şişe sert olduğu için idrar biriktikçe genişleme ve boşalınca küçülme özelliğini gösteremez. Bunun yerine balon gibi esnek bir malzeme kullanılabilir.",3,
      "Eksikliği doğru belirtip uygun bir malzeme önermeyen öğrenciye 2 puan; esnek olmayan bir malzeme (kavanoz, kutu) önerene 1 puan verilir.")],kurgu="KG12",islev="Öğrenci modelde parçaların nasıl bağlandığı bilgisini yalnız görselden alır.")

o(tip="deney tasarımı",z="zor",
  k="Fen kulübündeki öğrenciler, böbreklerin kanı süzerken bazı maddeleri idrara geçirip bazılarını kanda tuttuğunu bir düzenekle göstermek istiyor. Kulüp dolabında huni, süzgeç kâğıdı, beherglas, su, tuz, ince kum, mercimek ve kaşık bulunuyor.",
  p=[("Bu malzemelerle böbreğin süzme işlevini gösterecek bir deney düzeneği tasarlayınız. Deneyin basamaklarını sırasıyla yazınız.",
      "Beherglasa su koyup içinde bir kaşık tuz çözülür, ardından ince kum ve mercimek eklenip karıştırılır. Huniye süzgeç kâğıdı yerleştirilip huni boş bir beherglasın ağzına konur. Karışım yavaşça huniden süzülür. Süzgeç kâğıdında kalanlar ve beherglasa geçen sıvı incelenir; sıvının tuzlu olup olmadığı tadına bakmadan, buharlaştırılarak kontrol edilir.",4,
      "Karışımı hazırlayıp süzme basamağını doğru yazan ama sonuçların nasıl inceleneceğini belirtmeyen öğrenciye 2 puan; yalnız malzemeleri sıralayan öğrenciye 1 puan verilir."),
     ("Süzgeç kâğıdının, süzgeçten geçen sıvının ve süzgeçte kalan maddelerin boşaltımda neyi temsil ettiğini yazınız.",
      "Süzgeç kâğıdı böbreği; süzgeçten geçen tuzlu su idrarı (kandan ayrılan su, tuz ve üre); süzgeçte kalan kum ve mercimek ise kanda tutulan kan hücreleri gibi büyük yapıları temsil eder.",3,
      "Üç eşleştirmeden ikisini doğru yapan öğrenciye 2 puan; süzgeçten geçen ile süzgeçte kalanı ters eşleştiren öğrenciye 1 puan verilir."),
     ("Bu modelin gerçek böbrekten farklı olan bir yönünü yazınız.",
      "Örnek: Gerçek böbrek, kanın akışı sırasında sürekli süzme yapar; model ise bir kez süzer. Böbrek, vücudun ihtiyacına göre idrardaki su miktarını ayarlayabilir; süzgeç kâğıdı bunu yapamaz.",3,
      "Modelle böbrek arasında bilimsel olarak doğru bir fark yazıp açıklamayan öğrenciye 2 puan; 'model daha küçüktür' gibi yüzeysel bir fark yazana 1 puan verilir.")],kurgu="KG11")

o(tip="veri analizi",z="orta",g="P40",
  k="Yaz kampındaki bir futbolcunun antrenman yaptığı sıcak bir günde vücudundan attığı su miktarları sütun grafiğinde gösterildi. Aynı futbolcu, serin ve dinlenme günlerinde idrarla yaklaşık 1500 mL, terle yaklaşık 500 mL su atmaktadır.",
  p=[("Grafikteki verileri futbolcunun serin günlerdeki değerleriyle karşılaştırınız. İdrar ve ter miktarındaki değişimleri yazınız.",
      "Sıcak antrenman gününde terle atılan su 500 mL'den 1100 mL'ye çıkmış, idrarla atılan su ise 1500 mL'den 1300 mL'ye inmiştir.",3,
      "Yalnız bir değişimi değerleriyle doğru yazan öğrenciye 2 puan; değişimlerin yönünü doğru yazıp değerlere değinmeyen öğrenciye 2 puan verilir."),
     ("Terle atılan su arttığında idrar miktarının ve renginin nasıl değiştiğini nedeniyle açıklayınız.",
      "Terle çok su kaybedildiğinde böbrekler vücuttaki suyu korumak için daha az su içeren idrar oluşturur. Bu yüzden idrar miktarı azalır, idrar daha koyu renkli olur.",3,
      "Miktarın azaldığını doğru açıklayıp renk değişimini yazmayan öğrenciye 2 puan; nedeni 'böbrekler çalışmaz' diye açıklayana puan verilmez."),
     ("Futbolcunun bir antrenmanda terle kaybettiği suyu yaklaşık olarak ölçmek için basit bir yöntem tasarlayınız.",
      "Futbolcu antrenmandan hemen önce ve hemen sonra, aynı kıyafetlerle ve tuvalete gitmeden tartılır. Antrenman sırasında içtiği su da ölçülür. Kilo farkına içilen su eklendiğinde terle (ve solukla) kaybedilen su yaklaşık olarak bulunur.",4,
      "Önce ve sonra tartılmayı önerip içilen suyu ya da sabit tutulacak koşulları hesaba katmayan öğrenciye 2 puan; ölçülebilir olmayan bir yöntem (gözle bakmak) önerene 1 puan verilir.")])

o(tip="hata bulma",z="kolay",kurgu="KG4",
  k="Çizgi roman yazarı Kaya, \"Vücut Şehri\" adlı kitabının taslağını hazırladı. Taslakta üre, küçük bir yolcu olarak anlatılıyor:\n1. sahne: Karaciğer fabrikasında zararlı azotlu atık, daha az zararlı olan üreye dönüşür.\n2. sahne: Üre, üreter borusuna binip karaciğerden böbreğe gelir.\n3. sahne: Böbrekte kan süzülür, üre idrarın içine geçer.\n4. sahne: İdrar, üretra borusundan aşağı inip idrar kesesine ulaşır.",
  p=[("Taslaktaki bilimsel hata içeren iki sahnenin numarasını yazınız. Bu sahneleri düzeltiniz.",
      "2. sahne hatalıdır: üre karaciğerden böbreğe üreterle değil, kan yoluyla taşınır. 4. sahne hatalıdır: idrar böbrekten idrar kesesine üretrayla değil, üreterle iner.",4,
      "Her hatalı sahneyi bulmak 1, doğru düzeltmek 1 puandır; 4. sahneyi bulup üretra yerine 'damar' yazan öğrenci o sahneden 1 puan alır."),
     ("3. sahnede böbreğe giren kan ile böbrekten çıkan kanı üre miktarı bakımından karşılaştırınız.",
      "Böbreğe giren kanda üre daha fazladır. Böbrek ürenin bir kısmını süzüp idrara geçirdiği için çıkan kandaki üre azalır.",3,
      "Miktarları doğru karşılaştırıp azalmanın süzülmeden kaynaklandığını yazmayan öğrenciye 2 puan verilir."),
     ("Üre yolcusunun vücuttan ayrılışını anlatan 5. sahneyi bir ya da iki cümleyle yazınız.",
      "İdrar, idrar kesesinde bir süre birikir. Kese dolunca üre, idrarla birlikte üretradan geçerek vücut dışına çıkar.",3,
      "Üretradan çıkışı yazıp kesede birikmeyi belirtmeyen öğrenciye 2 puan; üretra yerine üreter yazana 1 puan verilir.")])


o(tip="görüş değerlendirme",z="orta",
  k="Fen dersinde karaciğerin boşaltımdaki rolü tartışıldı.\nEge: \"Karaciğer de böbrek gibi kanı süzer ve idrar oluşturur.\"\nSude: \"Karaciğer, hücrelerde oluşan zararlı azotlu atığı daha az zararlı olan üreye dönüştürür; üreyi vücuttan atan ise böbreklerdir.\"",
  p=[("Hangi öğrencinin görüşü bilimsel olarak doğrudur? Gerekçenizi yazınız.",
      "Sude'nin görüşü doğrudur. Karaciğer proteinlerin kullanılmasıyla oluşan zararlı azotlu atığı daha az zararlı olan üreye dönüştürür; üreyi kandan süzüp idrarla atan organ böbrektir.",3,
      "Doğru öğrenciyi seçip gerekçe yazmayan öğrenciye 1 puan; gerekçede karaciğerin dönüştürme görevini açıklayıp böbreğin rolünü belirtmeyen öğrenciye 2 puan verilir."),
     ("Ege'nin görüşündeki hatayı düzeltiniz.",
      "İdrarı karaciğer değil böbrekler oluşturur. Karaciğer kanı süzmez; atığı üreye dönüştürerek boşaltıma yardımcı olur.",3,
      "Yalnız 'idrarı böbrek oluşturur' yazıp karaciğerin gerçek görevini belirtmeyen öğrenciye 2 puan verilir."),
     ("Hücrelerde oluşan zararlı azotlu atığın üre olarak vücut dışına atılana kadar izlediği yolu yazınız.",
      "Hücrelerde zararlı azotlu atık oluşur → kanla karaciğere taşınır → karaciğerde üreye dönüştürülür → üre kanla böbreklere taşınır → böbreklerde süzülüp idrara geçer → üreter → idrar kesesi → üretra → vücut dışı.",4,
      "Karaciğer ve böbrek basamaklarını doğru yazıp idrarın böbrekten sonraki yolunu eksik yazan öğrenciye 2 puan; karaciğer ile böbreğin sırasını ters yazana 1 puan verilir.")])

GEM["P75"]=("Single cutaway illustration of a small space station cabin. An astronaut in plain clothes floats while running on a treadmill, with visible sweat drops on the forehead and a faint cloud of breath. A ceiling vent sucks in the moist air and a transparent tube carries small water droplets from the vent to a machine on the wall. A second tube comes from a closed small toilet cabin door and carries yellow liquid to the same machine. Inside the machine a cylindrical filter is visible; on one side a closed grey waste container is attached to it, and on the other side a clear tube fills a transparent bag with clean water. "+_ISARET+" Place a star pointing at the cylindrical filter, a triangle pointing at the ceiling vent, and a circle pointing at the grey waste container. No text, letters, numbers, flags or logos.",[])
o(tip="model değerlendirme",z="orta",g="P75",kurgu="KG12",islev="Öğrenci suyun hangi yollarla toplandığını ve ayrılan atıkların yerini yalnız görselden alır.",
  k="Uzay istasyonuna su taşımak çok pahalı olduğu için astronotların vücudundan atılan su toplanır, temizlenir ve yeniden içme suyu yapılır. Fen dersinde Asya, istasyondaki su geri kazanım düzenini anlatan bir çizim hazırladı.",
  p=[("Üçgenle gösterilen yerden toplanan suyun astronotun hangi iki organından atıldığını yazınız. Bu suyun hangi yollarla atıldığını belirtiniz.",
      "Su, akciğerlerden verilen soluktaki su buharıyla ve deriden terle atılmıştır; havaya karışan bu nem üçgenle gösterilen havalandırmadan toplanır.",4,
      "Her organ 1, her atılma yolu 1 puandır; böbreği yazan öğrenci o organ için puan alamaz, çünkü idrar ayrı bir boruyla toplanmaktadır."),
     ("Yıldızla ve daireyle gösterilen parçaları boşaltım sistemindeki birer yapı ya da maddeyle eşleştirip gerekçenizi yazınız.",
      "Yıldız: böbrek, çünkü sıvıyı süzerek istenmeyen maddeleri ayırır. Daire: idrar (ya da idrarın biriktiği idrar kesesi), çünkü ayrılan atıklar burada toplanır.",3,
      "Yalnız yıldızı gerekçesiyle doğru eşleştiren öğrenciye 2 puan; iki eşleştirmeyi gerekçesiz yazana 1 puan verilir."),
     ("Astronot egzersizi artırıp aynı miktarda su içerse iki boruda toplanan su miktarlarının nasıl değişeceğini açıklayınız.",
      "Terleme artacağı için havalandırmadan toplanan su artar. Vücutta kalan su azalacağından böbreklerde daha az idrar oluşur ve tuvalet borusundan gelen sıvı azalır.",3,
      "Yalnız ter artışını yazıp idrarın azalacağını belirtmeyen öğrenciye 1 puan; iki değişimi nedensiz yazana 2 puan verilir.")])


GEM["P76"]=("Single wide colourful illustration of an indoor inflatable play park that children crawl through, shown as a cutaway from the side. From left to right: a red round tunnel entrance leads children into a large brown bean-shaped inflatable room hung with soft sponge curtains; from this room a blue round tunnel leads some children back out to the left; from the bottom of the same room a long narrow yellow slide goes down to a big round yellow inflatable hall whose soft walls bulge outward, where many children sit and wait; at the bottom of the hall there is one short narrow exit tunnel with a curtain. There is only ONE bean-shaped room and only ONE slide. No text, letters, numbers, logos or labels.",[])
o(tip="model değerlendirme",z="orta",g="P76",kurgu="KG12",islev="Öğrenci parktaki bölümlerin birbirine nasıl bağlandığını yalnız görselden alır.",
  k="Bilim merkezinde çocuklar için içinde gezilebilen şişme bir \"Boşaltım Parkuru\" kuruldu. Kırmızı tünelden giren çocuklar süngerli odada görevlinin verdiği karta göre ayrılıyor: Bir bölümü mavi tünele, bir bölümü uzun kaydırağa yöneliyor. Can, gezi sonrası parkuru sınıfına anlatacak.",
  p=[("Süngerli odayı, uzun kaydırağı, yuvarlak salonu ve kısa çıkış tünelini boşaltım sisteminde karşılık geldikleri yapılarla eşleştiriniz.",
      "Süngerli oda böbreği, uzun kaydırak üreteri, yuvarlak salon idrar kesesini, kısa çıkış tüneli üretrayı temsil eder.",4,
      "Her doğru eşleştirme 1 puandır; kaydırak ile çıkış tünelini yer değiştiren öğrenci öteki ikisi doğruysa 2 puan alır."),
     ("\"Üre\" kartı alan çocuk ile \"kan hücresi\" kartı alan çocuğun süngerli odadan sonra girmesi gereken yolları gerekçesiyle yazınız.",
      "Üre kartı alan çocuk kaydırağa yönelir, çünkü böbrek üreyi kandan süzüp idrara geçirir. Kan hücresi kartı alan çocuk mavi tünele girer, çünkü kan hücreleri süzülmez, toplardamarla dolaşıma döner.",3,
      "İki yolu doğru yazıp gerekçe belirtmeyen öğrenciye 2 puan; yalnız bir çocuğun yolunu gerekçesiyle açıklayana 1 puan verilir."),
     ("Parkurun gerçek boşaltım sistemine göre eksik bir yönünü belirtiniz. Bu eksikliği gidermek için parkura eklenmesi gerekeni yazınız.",
      "Parkurda yalnız bir böbrek ve bir üreter vardır; gerçekte ikişer tanedir. İkinci bir süngerli oda ile onu salona bağlayan ikinci bir kaydırak eklenmelidir.",3,
      "Böbreğin tek olduğunu yazıp ikinci üreteri (kaydırağı) eklemeyi unutan öğrenciye 2 puan verilir. Bilimsel olarak doğru başka bir eksik de kabul edilir.")])


o(tip="veri analizi",z="zor",g="P44",
  k="Bir uyku araştırmasında, sağlıklı bir gencin akşam 22.00'den sabah 08.00'e kadar idrar kesesindeki idrar miktarı tahmin edilerek çizgi grafiğinde gösterildi. Genç gece boyunca uyudu ve hiç sıvı içmedi; gündüzleri ise kesesinde saatte yaklaşık 50 mL idrar birikmektedir.",
  p=[("Grafikte 22.00 ile 07.00 arasında idrar miktarı nasıl değişmiştir? Kişi uyurken bile bu değişimin olmasını açıklayınız.",
      "İdrar miktarı 30 mL'den 255 mL'ye, saatte yaklaşık 25 mL düzenli olarak artmıştır. Böbrekler uyku sırasında da kanı süzmeyi sürdürür; oluşan idrar üreterlerle keseye taşınır ve birikir.",4,
      "Artışı değerleriyle doğru yazıp nedenini açıklamayan öğrenciye 2 puan; nedeni doğru yazıp değerlere değinmeyen öğrenciye 2 puan verilir."),
     ("Gece kesede biriken idrar miktarının saatlik artışını gündüzle karşılaştırınız. Farkın olası bir nedenini yazınız.",
      "Gece saatte yaklaşık 25 mL, gündüz yaklaşık 50 mL idrar birikmektedir. Gece sıvı içilmediği için vücuda giren su azdır; böbrekler suyu korumak için daha az idrar oluşturur.",3,
      "Saatlik değerleri karşılaştırıp neden yazmayan öğrenciye 1 puan; nedeni sıvı alımıyla ilişkilendirip değerleri karşılaştırmayan öğrenciye 2 puan verilir."),
     ("Grafikte 07.00 ile 08.00 arasında ne olmuştur? Kesede 08.00'de bulunan idrarın nereden geldiğini açıklayınız.",
      "Genç uyanıp tuvalete gitmiş, kese üretrayla boşaltılmıştır. 08.00'deki 40 mL idrar, kese boşaltıldıktan sonra böbreklerde oluşmaya devam eden ve üreterlerle keseye gelen yeni idrardır.",3,
      "Kesenin boşaltıldığını yazıp 08.00'deki idrarın kaynağını açıklamayan öğrenciye 2 puan verilir.")])

o(tip="model tasarımı",z="zor",
  k="Sınıfta \"Atıktan model\" yarışması düzenlenecek. Eylül'ün elinde bir balon, dört pipet, iki bulaşık süngeri, kısa bir hortum parçası, kırmızı ve mavi ip, bant ve büyük bir karton var. Eylül bu malzemelerle boşaltım sistemini gösteren bir model yapmak istiyor.",
  p=[("Eylül'ün modelinde hangi malzemenin hangi yapıyı temsil edeceğini ve kaç tane kullanılacağını gerekçeleriyle yazınız.",
      "İki sünger iki böbreği (kanı süzer); iki pipet iki üreteri (idrarı böbrekten keseye taşır); balon idrar kesesini (genişleyerek idrarı depolar); hortum parçası üretrayı (idrarı dışarı atar); kırmızı ve mavi ipler böbreğe bağlı atardamar ve toplardamarı temsil eder. Fazla iki pipet kullanılmaz.",4,
      "Yapıların sayısını doğru belirtip gerekçe yazmayan öğrenciye 2 puan; dört pipetin dördünü de üreter olarak kullanan öğrenciye 2 puan verilir."),
     ("Modelin idrarın yolunu doğru göstermesi için parçaların kartona nasıl yerleştirilip bağlanacağını sırasıyla anlatınız.",
      "Süngerler kartonun üst kısmına, bel hizasında iki yana yerleştirilir. Her süngerden bir pipet aşağıya, ortadaki balona bağlanır. Hortum balonun alt ucuna takılır ve dışarı doğru uzatılır.",3,
      "Bağlantı sırasını doğru yazıp yerleşimi (üstte böbrekler, altta kese) belirtmeyen öğrenciye 2 puan verilir."),
     ("Model tamamlandıktan sonra idrarın yolunu göstermek için yapılabilecek bir deneme öneriniz ve modelin bu denemede gösteremeyeceği bir özelliği yazınız.",
      "Süngerlere renkli su damlatılıp pipetlerden balona ve hortumdan dışarı aktığı gösterilebilir. Model, böbreklerin kanı süzerek idrar oluşturmasını ya da vücudun ihtiyacına göre idrar miktarını ayarlamasını gösteremez.",3,
      "Uygun bir deneme önerip modelin sınırlılığını yazmayan öğrenciye 2 puan verilir.")],kurgu="KG12")

o(tip="görüş değerlendirme",z="orta",g="P45",
  k="Okul hemşiresinin hazırladığı bir posterde vücuttan atık uzaklaştırılmasında görev alan dört organ işaretlendi. Posteri inceleyen Kuzey, \"Vücudumuzda boşaltımı yalnız böbrekler yapar.\" dedi.",
  p=[("Yıldız, üçgen ve daire ile gösterilen organların vücuttan uzaklaştırdığı atıkları yazınız.",
      "Yıldız (akciğerler): karbondioksit ve su buharı. Üçgen (deri): ter yoluyla su, tuz ve az miktarda üre. Daire (kalın bağırsak): sindirilmemiş besin artıkları (dışkı).",3,
      "İki organı doğru açıklayan öğrenciye 2 puan; deriden karbondioksit atıldığını yazana deri için puan verilmez."),
     ("Kareyle gösterilen organın boşaltıma nasıl yardımcı olduğunu açıklayınız.",
      "Kare karaciğeri gösterir. Karaciğer hücrelerde oluşan zararlı azotlu atığı daha az zararlı olan üreye dönüştürür; üre kanla böbreklere taşınıp idrarla atılır.",3,
      "Karaciğeri tanıyıp görevini 'atık atar' gibi genel bir ifadeyle yazan öğrenciye 1 puan; görevini doğru yazıp ürenin böbreklere taşındığını belirtmeyene 2 puan verilir."),
     ("Kuzey'in görüşünü posterdeki bilgilerden yararlanarak değerlendiriniz.",
      "Kuzey'in görüşü eksiktir. Böbrekler idrarla üre, fazla su ve tuzu atan temel organlardır; ancak akciğerler karbondioksit ve su buharını, deri su ve tuzu, kalın bağırsak da sindirilmemiş artıkları vücuttan uzaklaştırır.",4,
      "Görüşün yanlış olduğunu yazıp yalnız bir organı örnek gösteren öğrenciye 2 puan; posterden en az iki organla gerekçelendiren ama böbreklerin temel rolünü belirtmeyene 3 puan verilir.")])

o(tip="deney tasarımı",z="zor",kurgu="KG11",
  k="Melek, antrenmandan sonra dudağına gelen terin tuzlu olduğunu fark etti ve \"Terde suda çözünmüş maddeler bulunur.\" hipotezini tadına bakmadan sınamaya karar verdi. Elinde üç özdeş siyah cam tabak, damlalık, saf su, tuzlu su, temiz bir kapta toplanmış ter ve bir masa lambası var.",
  p=[("Melek'in hipotezini sınayacağı deneyin basamaklarını yazınız. Deneyde sabit tutulması gereken iki değişkeni belirtiniz.",
      "Üç cam tabağa ayrı ayrı eşit sayıda saf su, tuzlu su ve ter damlatılır; tabaklar lambanın altında sular tamamen buharlaşana kadar bekletilir ve tabaklarda iz kalıp kalmadığına bakılır. Damla sayısı, tabakların özdeş olması, lambaya uzaklık ve bekleme süresi sabit tutulur.",4,
      "Basamakları doğru yazıp yalnız bir sabit değişken belirten öğrenciye 3 puan; yalnız ter damlatıp karşılaştırma yapmayan öğrenciye 1 puan verilir."),
     ("Hipotezi destekleyecek sonucu, üç tabakta görülmesi beklenen izleri karşılaştırarak yazınız.",
      "Saf su tabağında iz kalmaz, tuzlu su tabağında beyaz iz kalır. Ter tabağında da iz kalırsa su buharlaştıktan sonra geride çözünmüş maddeler kaldığı anlaşılır ve hipotez desteklenir.",3,
      "Ter tabağında iz kalacağını yazıp saf su tabağıyla karşılaştırmayan öğrenciye 2 puan verilir."),
     ("Bu deneyin terde üre bulunup bulunmadığını göstermeye yetip yetmeyeceğini gerekçesiyle açıklayınız.",
      "Yetmez. Kalan iz, suyun içinde çözünmüş bir maddenin bulunduğunu gösterir ama izin tuz mu üre mi olduğunu ayırt ettirmez; bunun için üreye özgü ayrı bir inceleme gerekir.",3,
      "Yetmeyeceğini yazıp izin hangi maddeye ait olduğunun anlaşılamayacağını belirtmeyen öğrenciye 1 puan verilir.")])


o(tip="örnek olay",z="orta",g="P47",
  k="Ali Bey, böbreklerinden birini kardeşine bağışladı. Doktoru, bağıştan bir yıl sonra yapılan kontrolde Ali Bey'in sağlığının yerinde olduğunu söyledi. Doktor, ameliyatın sonucunu anlatmak için Ali Bey'in boşaltım sistemini hiç ameliyat geçirmemiş bir kişininkiyle yan yana çizdi.",
  p=[("Şemadaki iki kişiyi böbrek ve üreter sayısı bakımından karşılaştırınız. Ali Bey hangi şemayla gösterilmiştir?",
      "1. kişide iki böbrek ve iki üreter, 2. kişide bir böbrek ve bir üreter vardır. Ali Bey, böbreğinin birini bağışladığı için 2. kişi olarak gösterilmiştir.",3,
      "Sayıları doğru karşılaştırıp Ali Bey'i belirlemeyen öğrenciye 2 puan verilir."),
     ("Ali Bey tek böbrekle nasıl sağlıklı yaşayabilmektedir? Şemadaki ipucunu kullanarak açıklayınız.",
      "Kalan tek böbrek, iki böbreğin yaptığı süzme işini üstlenir. Şemada kalan böbreğin büyümüş olması, bu böbreğin daha fazla iş yapacak biçimde uyum sağladığını gösterir. Böylece kandaki üre, fazla su ve tuz yine idrarla atılabilir.",4,
      "Tek böbreğin işi üstlendiğini yazıp şemadaki büyümeye değinmeyen öğrenciye 2 puan; 'deri böbreğin işini yapar' diye açıklayana puan verilmez."),
     ("Ali Bey'in tek böbreğinde oluşan idrarın vücut dışına atılana kadar izlediği yolu yazınız.",
      "Böbrek → üreter → idrar kesesi → üretra → vücut dışı.",3,
      "Yolu doğru yazıp üreterin tek olduğunu belirtmeyen öğrenciye de tam puan verilir; üreter ile üretrayı karıştırana 1 puan verilir.")],kurgu="KG2",islev="Öğrenci iki kişinin böbrek ve üreter sayısı bilgisini yalnız görselden alır.")

o(tip="varsayım",z="zor",
  k="Fen bilimleri öğretmeni Gül Hanım, derste \"Vücudumuzda idrar kesesi olmasaydı ne olurdu?\" sorusunu tartışmaya açtı. Öğrencilerden boşaltım sisteminin yapılarını ve görevlerini kullanarak düşünmelerini istedi.",
  p=[("İdrar kesesi olmasaydı, böbreklerde oluşan idrarın vücuttan atılması nasıl değişirdi? Açıklayınız.",
      "Böbrekler idrarı sürekli oluşturduğu için idrar biriktirilemez; üreterlerle gelen idrar damla damla, sürekli olarak vücut dışına atılırdı.",4,
      "İdrarın biriktirilemeyeceğini yazıp atılmanın sürekli olacağını açıklamayan öğrenciye 2 puan; 'idrar oluşmazdı' yazan öğrenciye puan verilmez."),
     ("Bu durum günlük yaşamı nasıl etkilerdi? İdrar kesesinin bize sağladığı bir yararı yazınız.",
      "Kişi idrarın atılmasını kontrol edemez, okulda, yolculukta ya da uykuda sürekli zorlanırdı. İdrar kesesi idrarı biriktirerek idrarın uygun zamanda, belirli aralıklarla atılmasını sağlar.",3,
      "Yararı doğru yazıp günlük yaşamdan örnek vermeyen öğrenciye 2 puan verilir."),
     ("İdrar kesesi yerinde olduğu hâlde iki üreterin de tıkandığını düşününüz. Bu durumda ortaya çıkacak sorunu, idrar kesesinin olmaması durumuyla karşılaştırınız.",
      "Üreterler tıkansaydı böbreklerde oluşan idrar keseye ulaşamaz ve vücuttan atılamazdı; kese olmadığında ise idrar atılır ama biriktirilemez. Birinde idrar dışarı çıkamaz, diğerinde depolanamaz.",3,
      "İki durumdan yalnız birini doğru açıklayan öğrenciye 2 puan; iki durumu karşılaştırmadan aynı sonucu yazan öğrenciye 1 puan verilir.")],kurgu="KG5")
