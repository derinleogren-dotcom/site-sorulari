KOD="FB.7.3.6"; AD="Solunum sistemini oluşturan yapı ve organların görevlerini model üzerinde bilimsel olarak gözlemleyebilme"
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
            ax.text(x+.07,y,textwrap.fill(m,w),ha="center",va="center",fontsize=fs)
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
def gaz_cubuk():
    kat=["Oksijen","Karbondioksit","Azot"]; s1=[21,0.04,78]; s2=[16,4,78]
    def f(ax):
        x=np.arange(3); w=.38
        ax.bar(x-w/2,s1,w,color="#64b5f6",ec="k",label="Soluk alınan hava"); ax.bar(x+w/2,s2,w,color="#ffb74d",ec="k",label="Soluk verilen hava")
        for i,(a,b) in enumerate(zip(s1,s2)):
            ax.text(i-w/2,a+1.5,f"{a:g}".replace(".",","),ha="center",fontsize=9); ax.text(i+w/2,b+1.5,f"{b:g}".replace(".",","),ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9.5); ax.set_ylabel("Havadaki oranı (yaklaşık %)",fontsize=9.5)
        ax.set_ylim(0,95); ax.legend(fontsize=8.5,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,3.0))

def kosu_grafik():
    x=list(range(0,25,2)); y=[14,14,15,30,38,40,40,39,28,20,16,15,14]
    def f(ax):
        ax.axvspan(5,15,color="#e0e0e0",zorder=0); ax.text(10,44.5,"Koşu",ha="center",fontsize=9.5,weight="bold")
        ax.plot(x,y,"-o",c="#c62828",ms=4.5)
        ax.set_xticks(x); ax.set_ylim(0,48); ax.set_xlabel("Zaman (dakika)",fontsize=9.5); ax.set_ylabel("Bir dakikadaki soluk sayısı",fontsize=9.5)
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,3.0))

def hacim_grafik():
    t=np.linspace(0,20,400); v=2.75-0.25*np.cos(2*np.pi*t/5)
    def f(ax):
        ax.plot(t,v,c="#1565c0",lw=2); ax.set_xticks(range(0,21,2)); ax.set_yticks([2.4,2.5,2.6,2.7,2.8,2.9,3.0,3.1])
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda a,_: f"{a:.1f}".replace(".",",")))
        ax.set_ylim(2.4,3.1); ax.set_xlabel("Zaman (saniye)",fontsize=9.5); ax.set_ylabel("Akciğerlerdeki hava (L)",fontsize=9.5)
        ax.grid(alpha=.35); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,2.9))

def basinc_grafik():
    t=np.linspace(0,5,300); p=np.where(t<=2,-np.sin(np.pi*t/2),np.sin(np.pi*(t-2)/3))
    def f(ax):
        ax.plot(t,p,c="#6a1b9a",lw=2); ax.axhline(0,c="k",lw=.9)
        ax.set_xticks(range(0,6)); ax.set_yticks([-1,0,1]); ax.set_ylim(-1.35,1.35)
        ax.set_xlabel("Zaman (saniye)",fontsize=9.5); ax.set_ylabel("Basınç farkı (birim)",fontsize=9.5)
        ax.text(.05,.75,"Akciğer içi basınç\ndış ortamdan yüksek",fontsize=8,va="center",ha="left",color="#555")
        ax.text(5.05,-.75,"Akciğer içi basınç\ndış ortamdan düşük",fontsize=8,va="center",ha="right",color="#555")
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,2.9))

def kilcal_grafik():
    x=[0,1,2,3,4,5]; o2=[40,80,95,100,100,100]; co2=[46,42,40,40,40,40]
    def f(ax):
        ax.plot(x,o2,"-o",c="#c62828",label="Oksijen",ms=4.5); ax.plot(x,co2,"-s",c="#1565c0",label="Karbondioksit",ms=4.5)
        ax.set_xticks(x); ax.set_xticklabels(["Başı","","","","","Sonu"],fontsize=9.5); ax.set_ylim(0,115)
        ax.set_xlabel("Kılcal damar boyunca konum (kan soldan sağa akar)",fontsize=9.5); ax.set_ylabel("Kandaki miktar (temsilî birim)",fontsize=9.5)
        ax.legend(fontsize=8.5,loc="center right"); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,3.0))

def derin_grafik():
    t=np.linspace(0,24,600)
    v=np.where(t<12,2.75-0.25*np.cos(2*np.pi*t/4),0)
    d=(t>=12)&(t<16); v=np.where(d,2.5+2.0*np.sin(np.pi*(t-12)/4)**1,v)
    e=(t>=16)&(t<20); v=np.where(e,2.5-1.2*np.sin(np.pi*(t-16)/4),v)
    g=t>=20; v=np.where(g,2.75-0.25*np.cos(2*np.pi*(t-20)/4),v)
    def f(ax):
        ax.plot(t,v,c="#2e7d32",lw=2); ax.set_xticks(range(0,25,2)); ax.set_yticks(range(1,6))
        ax.set_ylim(0.8,5); ax.set_xlabel("Zaman (saniye)",fontsize=9.5); ax.set_ylabel("Akciğerlerdeki hava (L)",fontsize=9.5)
        ax.grid(alpha=.35); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.8,3.0))

CIZ={
 "P02":gaz_cubuk(),
 
 "P05":agac(["Gaz değişimi bronşlarda gerçekleşir.","Yutak, hem havanın hem besinin geçtiği yoldur.","Ses telleri gırtlakta bulunur.",
             "Alveol duvarı tek kat hücreden oluşur.","Soluk borusunda kıkırdak halkalar vardır.","Soluk alırken diyafram gevşeyip kubbeleşir.",
             "Burun, alınan havayı ısıtır ve nemlendirir."]),
 
 "P09":kosu_grafik(),
 "P10":tb(["Yapı","Benzetme","Gerekçe"],
             [["Burun","Klima filtresi","Havayı süzer, ısıtır ve nemlendirir."],["Soluk borusu","Halkalı süpürge hortumu","Halkalar yolun kapanmasını önler."],
              ["Alveol","Liman","Gazlar burada kan ile hava arasında yer değiştirir."],["Diyafram","Kapı","Yutkunurken soluk borusunun girişini kapatır."]],gen=(6.2,2.0)),
 
 
 "P15":kartlar([("1","Hava burun ve ağızdan akciğerlere dolar."),("2","Diyafram kasılıp düzleşir ve aşağı iner."),
                ("3","Akciğerlerdeki basınç dış ortamın basıncından düşük olur."),("4","Göğüs boşluğunun hacmi artar.")],gen=(6.0,2.2),w=30),
 
 "P18":solunum_sema({"yutak":"K","girtlak":"L","soluk_borusu":"M","bronscuk":"N","diyafram":"P"}),
 "P20":tb(["Kan örneği","Oksijen (birim)","Karbondioksit (birim)"],
             [["Akciğere gelen kan (dinlenme)","15","52"],["Akciğerden ayrılan kan (dinlenme)","20","48"],
              ["Koşan bir kişinin bacak kasından dönen kan","12","56"]],gen=(5.6,1.6)),
 "P23":tb(["Öğrenci","Normal (cm)","Derin soluk aldıktan sonra (cm)","Derin soluk verdikten sonra (cm)"],
             [["Ali","72","77","70"],["Berk","75","79","73"],["Can","70","76","67"],["Duru","68","72","66"]],gen=(6.0,1.9)),
 
 "P26":tb(["Teknik","Dakikadaki soluk sayısı","Bir solukta alınan hava (L)","Omuz hareketi"],
             [["Göğüsten hızlı nefes","20","0,4","Belirgin"],["Diyafram nefesi","8","0,9","Çok az"],["Ağızdan kesik nefes","24","0,3","Belirgin"]],gen=(6.0,1.6)),
 "P29":basinc_grafik(),
 "P30":cubuk(["Dış ortam","Yutak","Soluk borusu","Alveol"],[-5,25,32,37],"Havanın sıcaklığı (°C)",renk="#ef9a9a",ylim=(-10,42),yatay=0),
 
 "P36":kilcal_grafik(),
 "P37":harita({"bu":(1.0,5.2,"Burun",False),"K":(4.0,5.2,"K",True),"be":(4.0,3.1,"Besin",False),"L":(7.0,5.2,"L",True),
               "sb":(9.0,3.6,"Soluk\nborusu",False),"br":(6.6,2.0,"Bronşçuk",False),"M":(3.4,1.0,"M",True),"kd":(0.8,1.0,"Kılcal\ndamar",False)},
              [("bu","K","ısıtılmış hava"),("be","K","lokma"),("K","L","yalnız hava"),("L","sb",""),("sb","br","dallanır"),("br","M","ucunda"),("M","kd","O₂ verir")],
              gen=(6.0,3.4),xlim=(-.2,10.2),ylim=(.2,6)),
 # OYSS
 "P39":tb(["Kişi","Kireç suyuna gönderilen hava","Bulanıklaşma süresi"],
             [["Pompa","Oda havası","10 dakikada değişmedi"],["Selin","Dinlenirken verilen soluk","90 saniye"],
              ["Selin","20 kez çömelip kalktıktan sonra verilen soluk","45 saniye"]],gen=(5.8,1.6)),
 "P41":derin_grafik(),
 "P42":tb(["Yapı","Kıkırdak var","Gaz değişimi olur","Hava ile besinin ortak yolu","Ses telleri bulunur"],
             [["Yutak","✗","✗","✓","✗"],["Gırtlak","✓","✗","✗","✗"],["Soluk borusu","✓","✓","✗","✗"],["Alveol","✗","✓","✗","✗"]],gen=(6.0,1.9)),
 "P43":yilan(["Burun: havayı ısıtır ve nemlendirir","Gırtlak: hava ile besinin ortak yolu","Yutak: ses tellerini taşır",
               "Soluk borusu: kıkırdak halkalarla desteklenir","Alveol: gaz değişimi burada olur","Bronş: soluk borusundan ayrılıp akciğere girer"],
              sutun=3,gen=(6.2,2.4),w=17,fs=8.6,fc="#fff8e1",ec="#f57f17"),
 "P47":cubuk(["İnsan derisi","Sınıf tabanı","Alveollerin\ntoplam yüzeyi","Voleybol sahası"],[2,60,70,162],"Yüzey alanı (m²)",renk="#a5d6a7",ylim=(0,185)),
}

# ---------------------------------------------------------------- Gemini istemleri
_MOD="a classroom lung model made from a clear plastic bottle with its bottom cut off: a Y-shaped plastic straw goes down through a rubber stopper in the bottle's neck, the single stem sticks out above the stopper, and each of the two lower arms ends inside the bottle in one small pink balloon; a stretchy rubber sheet (cut from a glove) is tied tightly over the open bottom of the bottle, with a small knob of rubber in its centre to pull or push it"
_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed outside the object with a thin dark-grey leader line whose end touches the part; use each symbol only once."
_GOVDE="a simple front-view textbook schematic of the human respiratory system inside a light-grey clothed upper-body outline (head in side-profile is not needed; head shown from the front as a plain outline): nasal cavity, mouth, pharynx behind them, larynx at the top of the neck, trachea with visible horizontal cartilage rings going down the middle, splitting into two bronchi entering two pink lungs, thin branching bronchioles drawn inside the lungs, and a dome-shaped diaphragm muscle under the lungs"
GEM={
 "P01":("Single scene on a plain white table, front view: "+_MOD+". The rubber sheet is flat (neutral). No hands, no people. "+_ISARET+" Place a star on the upper left pointing at the single straw stem above the stopper; a triangle on the right pointing at the RIGHT balloon; a circle at the lower left pointing at the rubber sheet stretched over the bottom; a square on the left pointing at the middle of the bottle's side wall. No text, letters or numbers.",[]),
 "P03":("Four equal square panels in one row, thin grey borders, same simple textbook diagram style, all four structures drawn at about the same display size (not to scale). Panel 1: the inside of a lung shown as a pale pink outline with a branching tree of tubes inside: two medium tubes dividing into many thinner and thinner tubes. Panel 2: a front view of the larynx: a short wide tube made of light cartilage plates, with a leaf-shaped flap on top, and a small round window cut in the front showing two pale vocal folds inside. Panel 3: a tiny cluster of round air sacs like a bunch of grapes at the end of one thin tube, each sac wrapped in a fine red-and-blue net of capillaries. Panel 4: a side-view cross-section of the nose: the nasal cavity with curled shelves on its side wall, many tiny hairs at the nostril entrance, a thin moist lining. No text, letters or numbers; leave an empty band under the panels.",["K","L","M","N"]),
 "P06":("Single magnified textbook schematic: one round alveolus (thin-walled pink air sac) attached at its top to the end of a thin air tube. A single capillary wraps around the lower half of the alveolus like a U-shaped band. Blood enters the capillary at its LEFT end and leaves at its RIGHT end: draw one short thick dark arrow beside the left end pointing INTO the capillary and one beside the right end pointing OUT of it. The left half of the capillary is filled with dark purplish-red colour, the right half with bright red colour (two flat colours, no gradient), with a few tiny round red blood cells inside. "+_ISARET+" Place a star at the far left end of the capillary and a triangle at the far right end of the capillary. No text, letters, numbers or gas symbols.",[]),
 "P08":("Single scene on a plain white table, front view: "+_MOD+". The rubber sheet is flat (neutral). On the side wall of the bottle, halfway between the stopper and the rubber sheet, there is one clearly visible round hole about the size of a fingertip, open to the outside air, with nothing covering it; the balloons themselves are whole and undamaged. No hands, no people. No text, letters or numbers.",[]),
 "P12":("Single scene on a lab bench, front view. Two identical clear test tubes stand side by side in a wooden rack; both are filled to exactly the SAME height with clear colourless liquid. Left tube: a thin rubber hose from a small hand-squeezed rubber air pump bulb lying on the bench dips to the bottom of the liquid, small bubbles rise. Right tube: a middle-school boy in a plain school shirt, seen from the side, blows gently through a long straw that dips to the bottom of the liquid; small bubbles of the same size rise. A simple stopwatch lies on the bench between the tubes. No text, letters or numbers; leave an empty band under the image.",["1. tüp","2. tüp"]),
 "P14":("Two equal panels side by side, same scene in both: a middle-school girl in a plain long-sleeved school tracksuit lies on her back on a blue gym mat, side view, eyes closed, one closed hardback book resting flat on her belly. A thin dashed horizontal reference line runs across BOTH panels at exactly the same height. Panel 1: her belly is clearly raised and the book sits ABOVE the dashed line; her chest and shoulders are relaxed. Panel 2: her belly is flat and the book sits clearly BELOW the dashed line. Everything else identical. No arrows. No text, letters or numbers; leave an empty band under the panels.",["1. an","2. an"]),
 "P16":("Single magnified textbook schematic of a short vertical piece of the trachea cut lengthwise so its inner surface is visible. At the TOP end, draw a small simple larynx shape (the throat side); at the BOTTOM end, the tube splits into two short bronchi (the lung side). The inner wall is lined with many tiny hair-like cilia. On top of the cilia lies a thin, sticky, pale-yellow mucus layer in which several small dark dust and soot particles are trapped. Along the mucus layer, draw five small dark arrows, ALL pointing UPWARD toward the larynx end. No text, letters or numbers.",[]),
 "P19":("Two equal panels side by side, textbook side-view schematic of the human chest shown isolated (no skin, no face): the rib cage drawn as curved rib bars attached to the backbone, two pink lungs inside, and the diaphragm drawn as a thick reddish-brown muscle band under the lungs. Panel 1: the ribs are raised upward and outward, the diaphragm is flattened and LOW, the lungs are large. Panel 2: the ribs are lowered downward and inward, the diaphragm is a high dome, the lungs are smaller. Same scale in both panels. No arrows of any kind. No text, letters or numbers; leave an empty band under the panels.",["1. an","2. an"]),
 "P21":("Two equal panels side by side. Left panel: a bunch of green grapes hanging from a main stalk, with clearly visible thin branching stalks ending in round grapes. Right panel: a magnified textbook schematic of the end of a thin air tube inside the lung that branches into thinner tubes, each ending in a cluster of tiny round air sacs. "+_ISARET+" Only in the LEFT panel: place a star pointing at ONE single grape and a triangle pointing at ONE thin branching stalk. No markers in the right panel. No text, letters or numbers.",[]),
 "P22":("Single textbook schematic of a horizontal cross-section of the human neck seen from above, isolated organs only (no skin details): in the FRONT, the trachea as a round open air tube surrounded by a C-shaped light-blue cartilage ring whose OPEN gap faces BACKWARD, the gap closed by a thin soft pink muscle band; directly BEHIND it, the oesophagus as a soft pink tube containing one round brown food bolus that bulges the oesophagus slightly forward against the soft gap of the trachea; the backbone further behind. "+_ISARET+" Place a star pointing at the C-shaped cartilage ring and a triangle pointing at the oesophagus. No text, letters or numbers.",[]),
 "P25":("Single textbook side-view midline schematic of the head and neck, isolated (simple outline, no realistic skin): nasal cavity, mouth with tongue, pharynx behind them, the entrance of the larynx in front at the top of the neck, and the oesophagus behind the trachea. A small flap at the larynx entrance is folded DOWN and covers the opening of the larynx. A round brown food bolus is shown passing down the pharynx into the oesophagus, behind the closed flap. "+_ISARET+" Place a star pointing at the folded flap. No text, letters or numbers.",[]),
 "P27":("Single image: "+_GOVDE+". On the right side add a magnified circle showing a cluster of alveoli wrapped in capillaries, connected by a thin line to the end of a bronchiole in the right lung. "+_ISARET+" Place a star pointing at the alveoli cluster inside the magnified circle, a triangle pointing at the larynx, a circle pointing at the RIGHT main bronchus, and a square pointing at the nasal cavity. No text, letters or numbers.",[]),
 "P28":("Two equal panels side by side on a plain white background, each showing the same "+_MOD+". Panel 1: the rubber sheet is pushed UP into the bottle by a finger and both balloons are small and wrinkled. Panel 2: the rubber sheet is pulled DOWN by a hand holding its knob and both balloons are clearly inflated and round. Only hands, no other body parts. No arrows. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum"]),
 "P31":("Two equal panels side by side, each showing the same traditional hand bellows (two wooden boards with handles joined by a pleated leather side, a metal nozzle at the front) held by two hands. Panel 1: the handles are pulled APART, the leather pleats are stretched and the bellows is wide open. Panel 2: the handles are pressed TOGETHER and the bellows is flat; a few short curved lines at the nozzle tip show air leaving. No people other than hands. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum"]),
 "P33":("Two equal panels side by side on a plain white table. Panel 1: a grey ribbed (spiral-reinforced) vacuum-cleaner hose bent into a U shape; at the bend its round cross-section stays fully open; a small cross-section view of the bend is shown as a round open ring. Panel 2: a soft thin transparent plastic tube of the same diameter bent into the same U shape; at the bend it is pinched and collapsed flat; its small cross-section view at the bend is a flat closed slit. No people. No text, letters or numbers; leave an empty band under the panels.",["1. hortum","2. hortum"]),
 "P34":("Three equal panels side by side, each showing one middle-school student in plain school clothes sitting on a classroom chair at a desk, side view, during a breathing exercise. Panel 1 (a girl): sits upright with a straight back, feet flat on the floor, mouth closed, one hand resting on her belly, belly slightly rounded, shoulders relaxed and low. Panel 2 (a boy): hunched forward over the desk, back curved, mouth wide open, shoulders clearly raised up toward the ears. Panel 3 (a girl): slumped back in the chair, head bent down looking at a phone in her lap, mouth open. No text, letters or numbers; leave an empty band under the panels.",["Lale","Okan","Pınar"]),
 "P35":("Three equal circular microscope-style fields of view side by side, each with a thin black ring edge and a very light background, schematic textbook style. Field 1: cross-section of a WIDE tube with a thick wall that contains a C-shaped light-blue cartilage piece, and an inner lining covered with tiny hair-like cilia. Field 2: cross-section of a NARROW tube with a thin muscular pink wall, no cartilage at all, no cilia. Field 3: one tiny round air sac whose wall is a single very thin layer of flat cells, tightly surrounded by several small capillaries containing red blood cells. No text, letters or numbers; leave an empty band under the fields.",["K","L","M"]),
 # OYSS
 
 
 "P44":("Two equal panels side by side, side view of the same standing middle-school boy in a plain t-shirt, singing in a school choir pose with hands relaxed. Panel 1: his shoulders are raised high toward his ears and his upper chest is puffed up, while his belly is flat and pulled in. Panel 2: his shoulders are low and relaxed, his chest is calm, and his belly is visibly expanded forward. A faint dashed outline of the dome-shaped diaphragm is NOT shown. No arrows. No text, letters or numbers; leave an empty band under the panels.",["1. duruş","2. duruş"]),
 "P45":("Single magnified textbook side-view cross-section of the human nasal cavity, isolated (simple outline of the nose and face profile only): many short hairs at the nostril entrance; a moist pale-yellow mucus lining along the inner walls with a few dark dust particles stuck to it; a dense network of thin red blood vessels drawn just under the lining of the curled shelves on the side wall; a wavy arrow of incoming air entering from the nostril. "+_ISARET+" Place a star pointing at the hairs at the nostril entrance, a triangle pointing at the mucus lining with trapped dust, and a circle pointing at the network of blood vessels under the lining. No text, letters or numbers.",[]),
 "P46":("Single magnified textbook schematic: one round thin-walled alveolus attached at the top to a thin air tube, with a capillary wrapped closely around its lower half, red blood cells inside. Two kinds of small coloured balls show gas movement across the thin wall: a group of small ORANGE balls with short arrows moving from the air inside the alveolus INTO the capillary, and a group of small GREY balls with short arrows moving from the capillary INTO the alveolus. "+_ISARET+" Place a star pointing at the orange balls and a triangle pointing at the grey balls. No text, letters, numbers or chemical symbols.",[]),
 "P48":("Two equal panels side by side, each a textbook schematic top view looking down into the larynx: a round opening framed by light cartilage, with two pale vocal folds running from front to back. Panel 1: the two vocal folds are spread wide apart in a V shape, leaving a large triangular dark opening between them. Panel 2: the two vocal folds are pressed close together, leaving only a very thin slit, and a few short wavy vibration lines are drawn along their edges. No text, letters or numbers; leave an empty band under the panels.",["1. görünüm","2. görünüm"]),
}

# ---------------------------------------------------------------- TEST
# ---------------------------------------------------------------- v3 denetiminde eklenen görseller (22.12.2026)
def _hat(ad,gen=(6.8,1.3)):
    def f(ax):
        n=len(ad); ax.set_xlim(0,n*2.4); ax.set_ylim(0,1.6); ax.axis("off")
        for i,t in enumerate(ad):
            x=i*2.4+.1
            ax.add_patch(mp.Rectangle((x,.1),1.8,1.4,fc="#e3f2fd",ec="#37474f",lw=1.2))
            ax.text(x+.9,.8,textwrap.fill(t,13),ha="center",va="center",fontsize=9)
            if i<n-1: ax.annotate("",xy=(x+2.38,.8),xytext=(x+1.84,.8),arrowprops=dict(arrowstyle="-|>",lw=1.5,color="#333"))
    return (f,gen)
def _domino(taslar,gen=(6.6,2.9)):
    """İki yarılı taşlar; numara taşın konumudur"""
    def f(ax):
        ax.set_xlim(0,10.8); ax.set_ylim(0,4.6); ax.axis("off")
        for i,(a,b) in enumerate(taslar):
            r,c=divmod(i,3); x=.1+c*3.6; y=2.4 if r==0 else .1
            ax.add_patch(mp.Rectangle((x,y),3.4,1.6,fc="#fafafa",ec="#37474f",lw=1.5)); ax.plot([x+1.8,x+1.8],[y,y+1.6],color="#37474f",lw=1.2)
            ax.text(x+.9,y+.8,textwrap.fill(a,12),ha="center",va="center",fontsize=8.5)
            ax.text(x+2.6,y+.8,textwrap.fill(b,10),ha="center",va="center",fontsize=8.5,weight="bold")
            ax.text(x+1.7,y+1.82,str(i+1),ha="center",va="center",fontsize=10,weight="bold")
    return (f,gen)
CIZ.update({
 "P70":tablo(["Kayıt süresi (saniye)","Kameranın önünden geçenler"],[["5","Kıllar ve nemli, kıvrımlı duvar"],["15","Yemek yolu ile hava yolunun ortak bölümü"],["25","Aralarında açıklık bulunan iki ses teli"],["35-50","Duvarında kıkırdak halkalar bulunan tek boru"],["55","Borunun iki kola ayrıldığı yer"]]),
 "P71":_hat(["Dış hava girişi","Filtre, ısıtıcı ve nemlendirici","Ana boru","Yan borular","Odalar"]),
 "P72":tablo(["Program","Soluk alma yolu","Alma süresi (s)","Verme süresi (s)"],[["K","Burun","2","3"],["L","Ağız","4","6"],["M","Burun","4","6"],["N","Burun","6","4"]]),
 "P73":tablo(["Öğrenci","Yaş","Boy (cm)","Yüzme (saat/hafta)","Üflenen hava (L)"],[["K","12","150","0","2,7"],["L","12","150","4","3,0"],["M","12","160","0","3,2"],["N","13","160","4","3,6"]]),
 "P74":cubuk(["1 yaş","5 yaş","12 yaş","35 yaş"],[30,24,18,14],"Dinlenirken dakikadaki soluk sayısı","#90caf9",(0,35)),
 "P75":_domino([("BAŞLA","Burun"),("Havayı ısıtıp nemlendirir","Yutak"),("Kan ile hava arasında gaz değişimi olur","Diyafram"),("Ses tellerini taşır","Alveol"),("Hava ile besinin ortak yoludur","Gırtlak"),("Kasılınca düzleşir","BİTİR")]),
})
GEM.update({
 "P78":("Two equal panels side by side, close-up top view of two identical glass microscope slides lying on the same wooden window sill. Panel 1: a clean dry glass slide with only four or five tiny dark dust specks on it. Panel 2: an identical slide coated with a thin shiny transparent sticky gel, with about forty tiny dark dust specks stuck in the gel. Same lighting and scale. No people. No text, letters or numbers; leave an empty band under the panels.",["1. cam","2. cam"]),
 "P79":("Three equal panels in one row showing children visiting three rooms of a giant walk-through science museum exhibit, clean illustration style. Panel K: children push through an entrance hung with many thick dark ropes, behind it wet shiny pink walls with fat glowing red pipes running just under the surface. Panel L: children walk inside a long round pink tunnel whose wall is supported by many large pale-blue C-shaped rings. Panel M: children stand in a hall filled with dozens of large round translucent pink bubbles, each bubble wrapped in a net of thin red and blue tubes. No signs, no text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P80":("Two equal panels side by side on a plain white background, each showing the same large transparent plastic syringe without a needle, lying horizontally, its narrow tip firmly closed by a fingertip, and one very small knotted blue balloon lying loose inside the barrel. Panel 1: the plunger is pushed in close to the balloon and the balloon is small. Panel 2: the plunger is pulled far back by a hand and the same knotted balloon is clearly larger. The balloon is tied shut and not connected to anything. Only hands, no other body parts. No arrows. No text, letters, numbers or scale marks; leave an empty band under the panels.",["1. durum","2. durum"]),
})

T=[]
def t(**k): T.append(k)

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P01",
  k="Okulun bilim şenliği için Ahmet; altı kesik bir pet şişe, Y biçimli bir pipet, iki küçük balon ve şişenin altına gerdiği eldiven lastiğiyle bir solunum modeli yaptı. Ahmet modelin dört parçasını farklı işaretlerle gösterdi.\n\n**Ahmet'in modelinde diyaframı temsil eden parça hangi işaretle gösterilmiştir?**",
  s=["Daire","Yıldız","Üçgen","Kare"],
  cel=[None,"Yıldız, pipetin şişe dışında kalan tek borulu kısmını gösterir; bu kısım soluk borusunu temsil eder.",
       "Üçgen balonlardan birini gösterir; balonlar akciğerleri temsil eder, diyaframı değil.",
       "Kare şişenin yan duvarını gösterir; şişe göğüs kafesini ve göğüs boşluğunu temsil eder."],
  coz="Modelde şişenin altına gerilen lastik, aşağı çekilip yukarı itilerek şişenin iç hacmini değiştirir; bu görev, göğüs boşluğunun tabanındaki diyaframın görevidir. Daire bu lastiği göstermektedir. Üçgenle gösterilen balon en sık seçilen çeldiricidir; balonlar hacmi değişen akciğerleri temsil eder, hacmi değiştiren kası değil.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P02",
  k="Fen bilimleri öğretmeni Selma Hanım, soluk alınan ve soluk verilen havadaki bazı gazların yaklaşık oranlarını sütun grafiğiyle tahtaya yansıttı.\n\n**Sütun grafiğine göre aşağıdaki yorumlardan hangisi doğrudur?**",
  s=["Verilen havada oksijen azalmış, karbondioksit artmış, azotun oranı değişmemiştir.",
     "Verilen havada hiç oksijen kalmamış, oksijenin tamamı karbondioksite dönüşmüştür.",
     "Azot vücutta kullanıldığı için verilen havadaki oranı azalmıştır.",
     "Soluk alınan havanın en büyük bölümünü oksijen oluşturmaktadır."],
  cel=[None,"Grafikte verilen havada da yaklaşık %16 oksijen vardır; alınan oksijenin yalnız bir kısmı kana geçer.",
       "Azot sütunları iki havada da 78'dir; azot solunumda kullanılmaz.",
       "Alınan havada en yüksek sütun azota (78) aittir; oksijen yaklaşık %21'dir."],
  coz="Grafikte oksijen alınan havada 21, verilen havada 16; karbondioksit ise 0,04'ten 4'e çıkmıştır. Bu fark, akciğerlerde oksijenin kana geçtiğini, karbondioksitin de kandan havaya verildiğini gösterir. Azot sütunları eşit olduğundan azot vücutta kullanılmaz. 'Hiç oksijen kalmamıştır' çeldiricisi, verilen havadaki %16'lık oksijen sütununu gözden kaçıran öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P03",
  k="Bir fen bilimleri ders kitabında solunum sistemine ait dört yapı ayrı ayrı çizilmiş ve K, L, M, N harfleriyle adlandırılmıştır.\n\n**Dışarıdan alınan hava bu yapılardan hangi sırayla geçer?**",
  s=["N - L - K - M","L - N - K - M","N - K - L - M","N - L - M - K"],
  cel=[None,"L, ses tellerini taşıyan gırtlaktır; hava gırtlağa ancak burundan (N) ve yutaktan geçtikten sonra ulaşır.",
       "K'deki dallanmış borular akciğer içindeki bronş ve bronşçuklardır; hava bunlara gırtlaktan (L) ve soluk borusundan geçtikten sonra ulaşır.",
       "M'deki hava keseleri bronşçukların ucundadır; hava önce K'deki dallanmış borulardan geçer."],
  coz="N, kıllı girişi ve kıvrımlı duvarıyla burun boşluğudur; hava önce buraya girer. L, kapağı ve ses telleriyle gırtlaktır. K, akciğer içinde gittikçe incelen borulardan, yani bronş ve bronşçuklardan oluşur; M ise bronşçukların ucundaki, kılcal damarlarla sarılı alveollerdir. Bu yüzden sıra N - L - K - M'dir. 'N - L - M - K' çeldiricisi, alveollerin dallanan boruların ucunda bulunduğunu gözden kaçıran öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",
  k="Erzurum'da sıcaklığın −15 °C olduğu bir sabah, okula yürüyen Burak burnu tıkalı olduğu için ağzından soluk alıyor. Kısa süre sonra boğazı kuruyor ve yanmaya başlıyor.\n\n**Burak'ın yaşadığı durumun en uygun açıklaması hangisidir?**",
  s=["Hava burundan geçmediği için ısıtılıp nemlendirilmeden soluk yollarına ulaşmıştır.",
     "Ağızdan alınan soğuk havanın oksijeni azaldığı için boğaz kurumuştur.",
     "Ağızdan alınan hava gırtlağa uğramadan doğrudan akciğerlere gitmiştir.",
     "Burun tıkanınca diyafram çalışmamış, soluk alma ağız kaslarıyla yapılmıştır."],
  cel=[None,"Havanın oksijen oranı ağızdan ya da burundan alınmasına göre değişmez.",
       "Ağızdan alınan hava da yutaktan sonra gırtlak ve soluk borusundan geçer.",
       "Soluk almayı burun tıkalı olsa da diyafram ve kaburga kasları sağlar."],
  coz="Burnun iç yüzeyindeki mukus havayı nemlendirir, yüzeye yakın kılcal damarlar da havayı ısıtır. Burak ağzından soluk aldığı için dondurucu ve kuru hava bu işlemlerden geçmeden boğazına ulaşmış, boğazı kurumuştur. 'Gırtlağa uğramaz' çeldiricisi yanlıştır; ağızdan alınan hava da yutak, gırtlak ve soluk borusu yolunu izler.")

t(tip='konum belirleme',kalip='görselli',z='kolay',kurgu='KG9',g='P70',
  islev='Öğrenci kameranın hangi saniyede hangi yapıdan geçtiğini yalnız görselden alır.',
  k='Oyun sırasında küçük bir boncuğu soluk yoluna kaçıran çocuğa, hekim burundan ince bir kamera gönderiyor. Kayıt incelendiğinde boncuğun 42. saniyede göründüğü anlaşılıyor.\n\n**Boncuk hangi yapıda takılı kalmıştır?**',
  s=['Soluk borusu',
     'Gırtlak',
     'Yutak',
     'Bronş'],
  cel=[None,
       'Ses telleri 25. saniyede görülmüştür; kamera 42. saniyede gırtlağı geçmiştir.',
       'Yemek ve hava yolunun ortak bölümü 15. saniyede geçilmiştir.',
       'Boru iki kola 55. saniyede ayrılmaktadır; kamera bronşlara henüz ulaşmamıştır.'],
  coz='Kamera 25. saniyede ses tellerinin bulunduğu gırtlaktan geçmiştir. 35-50. saniyeler arasında duvarında kıkırdak halkalar olan tek bir boruda ilerlemiştir; bu yapı soluk borusudur. Yol, bronşlara 55. saniyede ayrılır. Boncuk 42. saniyede göründüğüne göre soluk borusundadır.')

T.append(dict(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P05",kurgu="KG5",
 k="Müzik öğretmeni nefes çalışması yaptırırken Bade şöyle düşünüyor: \"Soluk alınca göğsüm kabarıyor; demek ki diyaframım gevşeyip yukarı doğru kubbeleşiyor.\" Bade solunum sistemiyle ilgili öteki bilgileri doğru biliyor.\n\n**Bade, düşündüğü gibi yanıt verirse dallanmış ağaçta hangi çıkışa ulaşır?**",
 s=["1",
 "5",
 "6",
 "8"],
 cel=["İlk ifadenin de diyaframla ilgili olduğu sanılıp D denmiştir; Bade gaz değişiminin alveollerde olduğunu bilir.",
 None,
 "Bade'nin düşüncesi hesaba katılmamış, diyafram ifadesi bilimsel doğruya göre Y sayılmıştır.",
 "Bade'nin gırtlak ve burun ifadelerinde de yanıldığı varsayılmıştır; oysa yalnız diyafram hakkında yanılmaktadır."],
 coz="Gaz değişimi alveollerde olduğundan Bade ilk ifadeye Y, ses tellerinin yerini bildiği için ikinci basamakta D der. Son kutudaki \"Soluk alırken diyafram gevşeyip kubbeleşir.\" ifadesi onun düşüncesinin aynısıdır; D der ve 5. çıkışa ulaşır. Gerçekte soluk alırken diyafram kasılıp düzleşir; doğru yol 6. çıkıştır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="5"))

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P06",
  k="Akciğerin büyütülmüş bir bölümünü gösteren çizimde bir alveol ve onu saran kılcal damar yer alıyor. Kanın akış yönü oklarla belirtilmiş, kılcal damarın iki ucu yıldız ve üçgenle işaretlenmiştir.\n\n**Üçgenle gösterilen uçtaki kan, yıldızla gösterilen uçtaki kanla karşılaştırıldığında hangisi doğrudur?**",
  s=["Oksijeni daha fazla, karbondioksiti daha azdır.","Oksijeni daha az, karbondioksiti daha fazladır.",
     "İki uçtaki kanın oksijen ve karbondioksit miktarları aynıdır.","Hem oksijeni hem karbondioksiti daha fazladır."],
  cel=[None,"Bu durum, kanın akış yönü ters okunduğunda ortaya çıkar; kan yıldızlı uçtan girip üçgenli uçtan çıkmaktadır.",
       "Kan alveolün yanından geçerken gaz değişimi olur; iki uçtaki kan aynı olamaz.",
       "Alveolde kan karbondioksit verir; çıkış ucunda karbondioksit artmaz."],
  coz="Çizimdeki oklar kanın yıldızlı uçtan girip üçgenli uçtan çıktığını gösterir. Kan alveolün çevresinden geçerken alveoldeki havadan oksijen alır, karbondioksiti alveole bırakır; bu yüzden üçgenli uçta oksijen fazla, karbondioksit azdır. Koyu renkli kanın girişte, açık kırmızı kanın çıkışta çizilmesi de bunu destekler. Ters karşılaştırma yapan seçenek, okların yönüne bakmayan öğrenciyi yakalar.")

t(tip='model-benzetme',kalip='görselli',z='kolay',kurgu='KG7',g='P71',
  islev='Öğrenci binanın hava hattındaki bölümleri ve sıralarını yalnız görselden alır.',
  k='Bir kütüphanenin havalandırma hattını inceleyen Zeynep, bölümleri solunum sistemindeki yapılara benzetiyor. Soğuk bir günde hattın ikinci bölümü bozuluyor, öteki bölümler çalışmayı sürdürüyor.\n\n**Bu arıza, solunum sistemindeki hangi duruma benzer?**',
  s=['Burnu tıkalı birinin ağzından soluk alması',
     'Lokmanın yanlışlıkla soluk borusuna kaçması',
     'Diyaframın gevşeyip kubbe biçimini alması',
     'Alveollerin çevresindeki kan akışının durması'],
  cel=[None,
       'Bu durumda hava yolu tıkanır; binada ise hava borulardan odalara ulaşmayı sürdürmektedir.',
       'Diyaframın gevşemesi soluk vermeyi sağlar; havanın hazırlanmasıyla ilgili değildir.',
       'Bu durum gaz değişiminin olduğu bölümü, yani hattın sonundaki odaları ilgilendirir.'],
  coz='Hattın ikinci bölümü havayı süzer, ısıtır ve nemlendirir; solunum sisteminde bu işleri burun yapar. Bölüm bozulunca hava odalara yine ulaşır ama soğuk, kuru ve tozludur. Burnu tıkalı birinin ağzından soluk almasında da hava akciğerlere gider, ancak burundaki gibi süzülmez, ısınmaz ve nemlenmez.')

t(tip='gözlemden çıkarım',kalip='öncüllü',z='kolay',kurgu='KG15',sira=True,dogru='Yalnız I',
  k="Melike parmaklarını boynunun ön tarafına koyup üç deneme yapıyor. Ağzı açıkken 'aaa' dediğinde ve ağzı kapalıyken mırıldandığında titreşim hissediyor. Sessizce soluk alıp verirken titreşim hissetmiyor. Sonra şu çıkarımları yazıyor:\nI. Sesi oluşturan titreşim boyundaki bir yapıda ortaya çıkar.\nII. Ses oluşması için ağzın açık olması gerekir.\nIII. Sessiz dururken boyundaki yoldan hava geçmez.\n\n**Melike'nin denemeleri hangi çıkarımları destekler?**",
  s=['Yalnız I',
     'I ve II',
     'I ve III',
     'II ve III'],
  cel=[None,
       'II desteklenmez; ağzı kapalıyken mırıldandığında da titreşim ve ses oluşmuştur.',
       'III desteklenmez; Melike sessizken de soluk alıp vermiş, hava bu yoldan geçmiştir.',
       'İki çıkarım da denemelerle çelişir; ayrıca I doğru olduğu hâlde seçilmemiştir.'],
  coz="Titreşim boynun ön tarafında hissedilmiştir; burada ses tellerini taşıyan gırtlak bulunur (I desteklenir). Ağız kapalıyken mırıldanınca da ses çıkması II'yi çürütür. Sessizce soluk alıp verirken hava yine gırtlaktan geçer ama ses telleri titreşmez; bu yüzden III de desteklenmez.")

t(tip="varsayım",kalip="görselli",z="zor",g="P08",
  k="Doğa bilimleri atölyesinde Kerem, arkadaşının hazırladığı solunum modelini inceledi ve modelin şişe kısmında bir sorun fark etti.\n\n**Bu modelde lastik zar aşağı çekilirse ne gözlenmesi beklenir?**",
  s=["Hava şişeye delikten girdiği için balonlar belirgin biçimde şişmez.",
     "Balonlar her zamankinden daha hızlı ve daha çok şişer.",
     "Balonlar şişer, bu sırada şişedeki hava delikten dışarı çıkar.",
     "Şişenin içi hava dolu olduğu için lastik zar hiç çekilemez."],
  cel=[None,"Delik şişenin iç basıncının düşmesini engeller; balonların daha çok şişmesi için bir neden yoktur.",
       "Lastik çekilince şişenin hacmi artar; hava delikten dışarı değil, içeri girer.",
       "Lastik zar esnektir ve çekilebilir; sorun çekmede değil, basınç farkının oluşmamasındadır."],
  coz="Çizimde balonlar sağlamdır ama şişenin yan duvarında açık bir delik vardır. Lastik aşağı çekilince şişenin hacmi artar; delik olmasaydı şişedeki basınç düşer ve hava pipetten balonlara dolardı. Delik olduğu için hava şişeye doğrudan delikten girer, basınç farkı oluşmaz ve balonlar belirgin biçimde şişmez. Bu durum, göğüs boşluğunun kapalı bir boşluk olmasının soluk alma için önemini gösterir. 'Hava delikten dışarı çıkar' çeldiricisi hava akışının yönünü ters kuran öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P09",
  k="Beden eğitimi dersinde Arda dinlenme, koşu ve yeniden dinlenme sırasında iki dakikada bir, bir dakikadaki soluk sayısını ölçtü; koşu, grafikte gri bantla gösterilen sürede yapıldı.\n\n**Arda'nın çizgi grafiğine göre hangi yorum yapılabilir?**",
  s=["Koşu başlayınca soluk sayısı artmış, koşu bitince birkaç dakikada dinlenme değerine yaklaşmıştır.",
     "Soluk sayısı en yüksek değerine koşu bittikten sonra ulaşmıştır.",
     "Koşu biter bitmez soluk sayısı dinlenme değerine inmiştir.",
     "Soluk sayısı yalnız koşunun son dakikalarında artmaya başlamıştır."],
  cel=[None,"En yüksek değer (40) koşunun 10. ve 12. dakikalarında ölçülmüştür; koşudan sonra değer düşmüştür.",
       "Koşu 15. dakikada bitmiştir; 16. dakikada değer 28'dir ve dinlenme değerine (14) ancak 24. dakikada inmiştir.",
       "Koşu başladıktan hemen sonra, 6. dakikada soluk sayısı 30'a çıkmıştır."],
  coz="Grafikte dinlenmede 14-15 olan soluk sayısı, koşu başladıktan sonra 6. dakikada 30'a, 10-12. dakikalarda 40'a çıkmıştır. Koşu 15. dakikada bitince değer hemen değil, 16. dakikada 28, 20. dakikada 16 olacak biçimde azalarak 24. dakikada 14'e dönmüştür. Koşuda kasların oksijen ihtiyacı ve ürettiği karbondioksit arttığı için soluk sayısı artar. 'Koşu biter bitmez dinlenme değerine iner' çeldiricisi, 16-22. dakikalardaki düşüşü gözden kaçıran öğrenciyi yakalar.")

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P10",
  k="Sınıfta \"benzetme panosu\" hazırlayan öğrenciler, solunum yapılarını günlük hayattan nesnelere benzetip gerekçelerini tabloya yazdılar.\n\n**Panodaki benzetmelerden hangisi gerekçesiyle birlikte hatalıdır?**",
  s=["Diyafram - Kapı","Burun - Klima filtresi","Soluk borusu - Halkalı süpürge hortumu","Alveol - Liman"],
  cel=[None,"Burun gerçekten havayı süzer, ısıtır ve nemlendirir; filtre benzetmesi gerekçesiyle uyumludur.",
       "Soluk borusundaki kıkırdak halkalar borunun kapanmasını önler; halkalı hortum benzetmesi uygundur.",
       "Alveolde oksijen kana, karbondioksit havaya geçer; yük alıp verilen liman benzetmesi uygundur."],
  coz="Bir benzetmenin uygun olması için nesnenin görevi ile yapının görevi örtüşmelidir. Tabloda diyafram için yazılan gerekçe ('yutkunurken soluk borusunun girişini kapatır') gırtlak kapağının görevidir; diyafram ise göğüs boşluğunun tabanındaki kastır ve kasılıp gevşeyerek soluk alıp vermeyi sağlar. Diğer üç satırda gerekçeler yapının gerçek göreviyle uyumludur.")

t(tip='olumsuz kök',kalip='bağlam',z='kolay',kurgu='KG12',
  k="Bazı hastalar hastanede bir süre havayı burnundan değil, doğrudan soluk borusuna yerleştirilen bir tüpten alır. Mühendis Sude, bu tüpe takılacak ve burnun yerini tutacak küçük bir cihaz tasarlıyor.\n\n**Sude'nin cihazının yapması GEREKMEYEN iş hangisidir?**",
  s=['Oksijeni havadan kana geçirmek',
     'Havadaki toz ve mikropları tutmak',
     'Havaya su buharı kazandırmak',
     'Havayı vücut sıcaklığına yaklaştırmak'],
  cel=[None,
       'Burundaki kıllar ve mukus tozları tutar; cihaz bu işi üstlenmelidir.',
       'Mukus havayı nemlendirir; tüpten giren kuru hava için bu iş gereklidir.',
       'Burundaki kılcal damarlar havayı ısıtır; cihaz da havayı ısıtmalıdır.'],
  coz='Hava tüple doğrudan soluk borusuna girdiği için burnun yaptığı süzme, nemlendirme ve ısıtma işleri atlanır; cihaz bunları yapmalıdır. Oksijenin kana geçmesi ise burnun değil alveollerin görevidir. Hastanın alveolleri çalıştığı için cihazın bu işi yapması gerekmez.')

t(tip='koşullara uygun karar',kalip='görselli',z='orta',kurgu='KG13',g='P72',sira=True,dogru='M',
  islev='Öğrenci programların soluk yolunu ve sürelerini yalnız görselden alır.',
  k='Berra, okul tiyatrosunda sahneye çıkmadan önce yapacağı nefes egzersizini seçiyor. Rehber öğretmeni üç koşul söylüyor: Hava burundan alınmalı, soluk verme alma süresinden uzun olmalı, dakikada en çok 6 soluk alınmalı. Programlarda solukların arasında bekleme yoktur.\n\n**Berra hangi programı seçmelidir?**',
  s=['K',
     'L',
     'M',
     'N'],
  cel=['Bir soluk 2 + 3 = 5 saniye sürer; dakikada 12 soluk alınır ve 6 sınırı aşılır.',
       'Süreler uygundur ama hava ağızdan alınır; süzülüp ısınma koşulu sağlanmaz.',
       None,
       'Dakikada 6 soluk alınır ama verme süresi (4 s) alma süresinden (6 s) kısadır.'],
  coz="Bir dakikadaki soluk sayısı 60'ın bir soluğun toplam süresine bölünmesiyle bulunur. M programında 4 + 6 = 10 saniye sürdüğü için dakikada 6 soluk alınır, hava burundan girer ve verme süresi alma süresinden uzundur. K'de soluk sayısı 12'dir, L'de hava ağızdan alınır, N'de ise verme süresi kısadır.")

t(tip='deney tasarımı',kalip='görselli',z='zor',g='P12',
  k="Kireç suyunun karbondioksitle bulanıklaştığını bilen Nehir, verdiği soluktaki karbondioksiti oda havasındakiyle karşılaştırmak için bir düzenek kurdu.\n\n**Nehir'in düzeneğinde bağımsız değişken ve sabit tutulan değişken hangi seçenekte doğru verilmiştir?**",
  s=['Bağımsız: tüpe gönderilen havanın türü; sabit: tüplerdeki kireç suyu miktarı',
     'Bağımsız: kireç suyunun bulanıklaşması; sabit: tüpe gönderilen havanın türü',
     'Bağımsız: tüplerdeki kireç suyu miktarı; sabit: kireç suyunun bulanıklaşması',
     'Bağımsız: tüpe gönderilen havanın türü; sabit: kireç suyunun bulanıklaşması'],
  cel=[None,
       'Bulanıklaşma deneyde gözlenen sonuçtur, yani bağımlı değişkendir; havanın türü ise iki tüpte farklıdır.',
       'Kireç suyu miktarı iki tüpte de aynı yüksekliktedir; değiştirilen değil, sabit tutulan değişkendir.',
       'Bulanıklaşma sabit tutulamaz; deneyde ölçülen sonuçtur.'],
  coz='Düzenekte 1. tüpe pompayla oda havası, 2. tüpe pipetle verilen soluk gönderilmektedir; deneyde bilerek değiştirilen bu olduğu için bağımsız değişken havanın türüdür. İki tüpteki kireç suyu aynı yüksekliktedir, yani miktar sabit tutulmuştur; kronometre de sürenin eşit tutulacağını gösterir. Kireç suyunun bulanıklaşması ölçülen sonuçtur (bağımlı değişken). Bulanıklaşma sabit tutulan bir koşul değil, deneyin sonunda ortaya çıkan sonuçtur.')

t(tip='değişken kontrolü',kalip='görselli',z='zor',kurgu='KG5',g='P73',
  islev='Öğrenci karşılaştıracağı öğrencilerin özelliklerini yalnız görselden alır.',
  k="Bir araştırma grubu, dört öğrencinin tek solukta üfleyebildiği havayı ölçüyor. 'Düzenli yüzmek, tek solukta üflenebilen hava miktarını artırır.' hipotezini bu ölçümlerle sınamak istiyor. Bunun için yalnız iki öğrencinin ölçümünü karşılaştıracak.\n\n**Grup hangi iki öğrenciyi karşılaştırmalıdır?**",
  s=['K ile L',
     'K ile M',
     'L ile N',
     'K ile N'],
  cel=[None,
       'İkisi de yüzmemektedir; bu karşılaştırma boyun etkisini gösterir.',
       'İkisi de haftada 4 saat yüzmektedir; yüzmenin etkisi görülemez.',
       'Yaş, boy ve yüzme süresi birlikte değişmiştir; farkın nedeni anlaşılamaz.'],
  coz="Bir hipotez sınanırken yalnız incelenen değişken farklı olmalıdır. K ile L'nin yaşı ve boyu aynıdır, yalnız haftalık yüzme süreleri farklıdır; L'nin 0,3 L daha fazla hava üflemesi yüzmeyle ilişkilendirilebilir. K ile N arasındaki fark daha büyüktür ama yaş ve boy da değiştiği için nedeni bilinemez.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Fen kulübünde öğrenciler, derin bir soluk alırken vücutta neler olduğunu tartışıyor.\nAyşe: \"Akciğerler kendiliğinden şişer, kaburgaları ve diyaframı iter.\"\nMert: \"Diyafram kasılıp aşağı iner, göğüs boşluğu büyür; hava bu yüzden içeri dolar.\"\nSena: \"Diyafram gevşeyip yukarı çıkınca hava akciğerlere dolar.\"\nUmut: \"Kaburgalar aşağı ve içe doğru hareket ederek akciğerlere yer açar.\"\n\n**Hangi öğrencinin açıklaması bilimsel olarak doğrudur?**",
  s=["Mert","Ayşe","Sena","Umut"],
  cel=[None,"Akciğerlerde kas yoktur, kendiliğinden genişleyemez; göğüs boşluğu genişledikçe akciğerler de genişler.",
       "Diyaframın gevşeyip yukarı çıkması soluk vermede olur; bu sırada hava dışarı çıkar.",
       "Soluk alırken kaburgalar yukarı ve dışa doğru hareket eder; aşağı ve içe hareket soluk vermede olur."],
  coz="Soluk alırken diyafram kasılıp düzleşerek aşağı iner, kaburgalar yukarı ve dışa doğru hareket eder; göğüs boşluğunun hacmi artar, akciğerlerdeki basınç düşer ve hava içeri dolar. Mert bu süreci doğru açıklamıştır. Ayşe'nin görüşü en yaygın yanılgıdır; akciğerler havayı kendisi çekmez, göğüs boşluğunu genişleten kaslar sayesinde genişler.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P14",
  k="Yoga kulübünde eğitmen, doğru nefes alma tekniğini göstermek için öğrencilerin sırt üstü uzanıp karınlarına bir kitap koymalarını istedi. Gülsüm'ün iki farklı andaki durumu çizildi.\n\n**1. anda Gülsüm'ün diyaframının durumu ve yaptığı solunum olayı hangisidir?**",
  s=["Diyafram kasılıp aşağı inmiştir; soluk almaktadır.","Diyafram gevşeyip yukarı çıkmıştır; soluk almaktadır.",
     "Diyafram gevşeyip kubbeleşmiştir; soluk vermektedir.","Diyafram kasılıp yukarı çıkmıştır; soluk vermektedir."],
  cel=[None,"Diyafram yukarı çıktığında karın içe çekilir; çizimde 1. anda kitap yükselmiştir.",
       "Bu durum 2. andaki görüntüye uyar; 1. anda karın ve kitap yükselmiştir.",
       "Diyafram kasılınca düzleşip aşağı iner, yukarı çıkmaz."],
  coz="1. anda kitap kesikli çizginin üstüne çıkmış, yani karın şişmiştir. Diyafram nefesinde soluk alırken diyafram kasılıp aşağı iner, karın organlarını aşağı ve öne iter; bu yüzden karın ve üzerindeki kitap yükselir. 2. anda kitap çizginin altındadır; diyafram gevşeyip kubbeleşmiş, soluk verilmiştir. 'Diyafram gevşeyip kubbeleşmiştir' çeldiricisi iki anı karıştıran öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="zor",g="P15",
  k="Fen bilimleri öğretmeni, soluk alma sırasında gerçekleşen olayları dört karta yazıp karışık biçimde dağıttı. Aybüke kartları doğru sıraya dizmeye çalışıyor.\n\n**Kartlar hangi sırayla dizilirse soluk alma doğru anlatılmış olur?**",
  s=["2 - 4 - 3 - 1","1 - 2 - 4 - 3","2 - 3 - 4 - 1","4 - 2 - 1 - 3"],
  cel=[None,"Hava akciğerlere kendiliğinden dolmaz; havanın dolması kasların hareketinin sonucudur, ilk olay olamaz.",
       "Basınç, hacim arttığı için düşer; hacmin artması (4) basıncın düşmesinden (3) önce gelir.",
       "Göğüs boşluğunun hacmini artıran, diyaframın kasılmasıdır; 2. kart 4. karttan önce gelmelidir."],
  coz="Soluk alma, diyaframın kasılıp düzleşerek aşağı inmesiyle başlar (2). Bunun sonucunda göğüs boşluğunun hacmi artar (4), akciğerlerdeki basınç dış ortamın basıncından düşük olur (3) ve hava burun ve ağızdan akciğerlere dolar (1). '2 - 3 - 4 - 1' çeldiricisi, basıncın neden düştüğünü (hacim artışı) gözden kaçıran öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P16",
  k="Bir sağlık belgeselinde soluk borusunun iç yüzeyi büyütülerek çizilmiş; yüzeydeki tüy benzeri yapılar, üzerlerindeki yapışkan sıvı tabakası ve tabakanın hareket yönü oklarla gösterilmiştir.\n\n**Belgeseldeki çizime göre bu yapıların birlikte yaptığı görev aşağıdakilerden hangisidir?**",
  s=["Tozları yapışkan sıvıda tutup gırtlağa doğru taşıyarak akciğerlerden uzaklaştırmak",
     "Tozları akciğerlere taşıyıp alveollerde kana geçirmek",
     "Havadaki oksijeni tutup soluk borusunun duvarından kana geçirmek",
     "Soluk borusunun kapanmasını önleyerek havanın sürekli geçmesini sağlamak"],
  cel=[None,"Çizimdeki oklar akciğerlere doğru değil, gırtlağa doğru yukarıyı göstermektedir.",
       "Soluk borusunda gaz değişimi olmaz; oksijen alveollerde kana geçer.",
       "Borunun açık kalmasını kıkırdak halkalar sağlar; çizimdeki tüyler ve sıvı tabakası bu görevi yapmaz."],
  coz="Çizimde toz parçacıkları yapışkan sıvı tabakasına yapışmış, oklar da bu tabakanın gırtlağa doğru yukarı taşındığını göstermektedir. Tüy benzeri yapılar sürekli hareket ederek tozlu sıvıyı akciğerlerden uzaklaştırır; böylece akciğerlere temiz hava ulaşır. 'Borunun kapanmasını önlemek' çeldiricisi, soluk borusunun iki farklı yapısını (kıkırdak halkalar ve iç yüzeydeki tüyler) karıştıran öğrenciyi yakalar.")

t(tip='veri yorumlama',kalip='grafikli',z='zor',kurgu='KG3',g='P74',
  islev='Öğrenci yaşlara göre soluk sayılarını yalnız görselden alır.',
  k="Dilan, dinlenen üç kuzeninin soluklarını 20'şer saniye sayıyor ve sırasıyla 10, 8 ve 6 buluyor. Yaşlarını bilmediği kuzenlerin hangi yaş grubunda olduğunu bir sağlık dergisindeki ortalama değerlerden tahmin ediyor.\n\n**Dilan'ın saydığı kuzenler sırasıyla hangi yaşlarda olabilir?**",
  s=['1 - 5 - 12',
     '5 - 12 - 35',
     '12 - 5 - 1',
     '1 - 12 - 35'],
  cel=[None,
       'Bu yaşlar dakikada 24, 18 ve 14 soluğa karşılık gelir; ilk kuzen dakikada 30 soluk almaktadır.',
       'Yaş küçüldükçe soluk sayısı artar; sıralama ters kurulmuştur.',
       'İkinci kuzen dakikada 8 × 3 = 24 soluk alır; bu değer 12 yaşa değil 5 yaşa uyar.'],
  coz='20 saniye bir dakikanın üçte biridir; sayılar 3 ile çarpılınca dakikada 30, 24 ve 18 soluk bulunur. Grafikte bu değerler sırasıyla 1, 5 ve 12 yaşa karşılık gelir. Karşılaştırma yapabilmek için bütün ölçümlerin aynı süreye, yani bir dakikaya çevrilmesi gerekir.')

t(tip='yapı-görev eşleştirme',kalip='görselli',z='orta',g='P18',
  k='Solunum sistemi ünitesine çalışan Nazlı, ders kitabındaki şemada harflerle gösterilen beş yapının görevini arkadaşına anlatıyor; arkadaşı da söylenenleri şemaya bakarak denetliyor.\n\n**Harflerle gösterilen yapılardan hangisinin görevi doğru verilmiştir?**',
  s=['L: Ses tellerini taşır, kapağı yutkunurken soluk borusunu kapatır.',
     'K: Kanla hava arasında gaz alışverişini sağlar.',
     'P: Havayı ısıtıp nemlendirerek akciğerlere iletir.',
     'N: Halka biçimli kıkırdaklarıyla boyundaki hava yolunu açık tutar.'],
  cel=[None,
       'K, burun ve ağız boşluğunun arkasındaki yutaktır; gaz alışverişi alveollerde olur.',
       'P, akciğerlerin altındaki diyaframdır; havayı ısıtıp nemlendiren yapı burundur.',
       'N, akciğerin içindeki ince bronşçuktur; boyundaki kıkırdak halkalı yol soluk borusudur (M).'],
  coz='Şemada K yutağı, L boyundaki gırtlağı, M kıkırdak halkalı soluk borusunu, N akciğer içindeki bronşçukları, P de akciğerlerin altındaki diyaframı göstermektedir. Gırtlakta ses telleri bulunur ve gırtlak kapağı yutkunurken soluk borusunun girişini kapatır; bu yüzden L için verilen görev doğrudur. N seçeneği en güçlü çeldiricidir; verilen görev doğrudur ama M ile gösterilen soluk borusuna aittir.')

t(tip="karşılaştırma",kalip="görselli",z="zor",g="P19",
  k="Bir animasyondan alınan iki karede, solunumun iki farklı anında göğüs kafesi, akciğerler ve diyaframın durumu görülüyor.\n\n**İki kare karşılaştırıldığında aşağıdakilerden hangisi doğrudur?**",
  s=["1. an soluk alma anıdır; göğüs boşluğu genişlediği için hava akciğerlere dolar.",
     "2. anda diyafram kasılmış, hava akciğerlere dolmaktadır.",
     "1. anda kaburgalar aşağı inmiş, hava dışarı çıkmaktadır.",
     "2. anda göğüs boşluğunun hacmi artmış, hava akciğerlere dolmaktadır."],
  cel=[None,"2. anda diyafram kubbe biçimindedir, yani gevşemiştir; bu soluk verme anıdır.",
       "1. anda kaburgalar yukarı ve dışa kalkmıştır; bu soluk alma anıdır.",
       "2. anda kaburgalar inmiş, diyafram yükselmiştir; göğüs boşluğunun hacmi azalmıştır."],
  coz="1. karede kaburgalar yukarı ve dışa kalkmış, diyafram düzleşerek aşağı inmiş, akciğerler büyümüştür; göğüs boşluğu genişlediği için akciğerlerdeki basınç düşer ve hava içeri dolar. 2. karede kaburgalar inmiş, diyafram kubbeleşmiş, akciğerler küçülmüştür; bu soluk verme anıdır. '2. anda diyafram kasılmıştır' çeldiricisi, kubbe biçimli diyaframı kasılmış sanan öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",g="P20",sira=True,dogru="I ve II",
  k="Bir laboratuvar çalışmasında kandaki oksijen ve karbondioksit miktarları temsilî birimlerle ölçülüp tabloya yazıldı. Çalışmayı inceleyen öğrenciler şu çıkarımları yaptı:\nI. Akciğerden ayrılan kanda oksijen miktarı artmıştır.\nII. Karbondioksit, akciğerde kandan havaya geçmiştir.\nIII. Koşan kişinin bacak kasından dönen kanda oksijen, dinlenmede akciğere gelen kandakinden fazladır.\n\n**Tablodaki ölçümler bu çıkarımlardan hangilerini destekler?**",
  s=ONC,
  cel=["II de desteklenir; akciğerden ayrılan kanda karbondioksit 52'den 48'e düşmüştür.",None,
       "III desteklenmez; bacak kasından dönen kanda oksijen 12, akciğere gelen kanda 15'tir.",
       "III desteklenmez; ayrıca I desteklendiği hâlde bu seçenekte yer almaz."],
  coz="Akciğere gelen kanda oksijen 15, akciğerden ayrılan kanda 20'dir; oksijen artmıştır (I). Karbondioksit 52'den 48'e düştüğüne göre kandan alveoldeki havaya geçmiştir (II). Koşan kişinin bacak kasından dönen kanda oksijen 12'dir ve 15'ten azdır; çalışan kas oksijeni daha çok kullandığı için III desteklenmez. 'I ve III' çeldiricisi, tablonun son satırını yanlış karşılaştıran öğrenciyi yakalar.")

t(tip='model kurma',kalip='uzun şıklı',z='orta',kurgu='KG7',
  k='Drama kulübü, bir alveoldeki gaz değişimini canlandıracak. Yere iple iki bölge çiziliyor: alveolün içi ve onu saran kılcal damar. Kırmızı top taşıyanlar oksijeni, mavi top taşıyanlar karbondioksiti temsil ediyor.\n\n**Oyunculara hangi hareket kuralı verilmelidir?**',
  s=['Kırmızı toplular alveolden kılcal damara, mavi toplular kılcal damardan alveole geçsin.',
     'Kırmızı toplular kılcal damardan alveole, mavi toplular alveolden kılcal damara geçsin.',
     'Kırmızı ve mavi toplular birlikte alveolden kılcal damara geçip orada kalsın.',
     'Kırmızı toplular alveolden kılcal damara geçsin, mavi toplular yerinden ayrılmasın.'],
  cel=[None,
       'Yönler terstir; bu kurala göre kan oksijen kaybeder, karbondioksit kazanırdı.',
       'Karbondioksit kanda birikmez; alveole geçerek verilen solukla dışarı atılır.',
       'Gaz değişimi iki yönlüdür; mavi topluların durması karbondioksitin atılmadığını gösterir.'],
  coz='Alveoldeki havada bulunan oksijen kana, kandaki karbondioksit de alveoldeki havaya geçer. Bu yüzden kırmızı toplular alveolden kılcal damara, mavi toplular kılcal damardan alveole ilerlemelidir. İki geçiş aynı anda olur; adına bu nedenle gaz değişimi denir.')

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P21",
  k="Kübra, akciğerin içini anlatmak için bir üzüm salkımı ile akciğerin büyütülmüş bir bölümünü yan yana çizdi ve salkımın iki kısmını işaretledi.\n\n**Yıldız ve üçgenle gösterilen kısımlar akciğerdeki hangi yapılara karşılık gelir?**",
  s=["Yıldız: alveol; üçgen: bronşçuk","Yıldız: bronşçuk; üçgen: alveol","Yıldız: alveol; üçgen: soluk borusu","Yıldız: bronş; üçgen: gırtlak"],
  cel=[None,"Eşleştirme ters kurulmuştur; yuvarlak taneler hava keselerine, ince saplar bu keselere giden borulara karşılık gelir.",
       "Üçgen, salkımın ince ve dallanmış sapını gösterir; soluk borusu tek ve kalın bir borudur.",
       "Tek bir üzüm tanesi bronşa, sap da gırtlağa benzemez; gırtlak boyundadır, akciğerin içinde değildir."],
  coz="Çizimde akciğer bölümünde ince borular dallanıp uçlarında küçük yuvarlak keselerle bitmektedir. Salkımdaki ince saplar bu dallanan bronşçuklara, saplara bağlı yuvarlak taneler de bronşçukların ucundaki alveollere benzer. Ters eşleştirme yapan seçenek en güçlü çeldiricidir; alveoller dallanmanın sonundaki keselerdir.")

t(tip='hipotez sınama',kalip='uzun şıklı',z='orta',
  k='Ecrin, "Spor yaptıktan sonra bir dakikadaki soluk sayısı artar." hipotezini sınamak istiyor.\n\n**Ecrin\'in bu hipotezi sınamak için yapacağı en uygun çalışma hangisidir?**',
  s=['Aynı kişinin dinlenirken ve 3 dakika ip atladıktan hemen sonra bir dakikadaki soluk sayısını sayıp karşılaştırmak',
     'Farklı kişilerin dinlenirken bir dakikadaki soluk sayılarını sayıp en yüksek olanı belirlemek',
     'Spor yapan bir kişinin ip atladıktan sonra bir dakikadaki soluk sayısını bir kez sayıp kaydetmek',
     'İp atlayan arkadaşlarına spordan sonra kendilerini nasıl hissettiklerini sorup yanıtları not etmek'],
  cel=[None,
       'Bu çalışmada spor yapılmamaktadır; spor öncesi ve sonrası karşılaştırılamaz.',
       'Karşılaştırma yapılacak dinlenme değeri ölçülmediği için artış olup olmadığı anlaşılamaz.',
       'Duygular ölçülebilir bir veri değildir; soluk sayısı sayılmadan hipotez sınanamaz.'],
  coz='Bir hipotezi sınamak için yalnız incelenen değişken (spor yapıp yapmamak) değiştirilmeli, sonuç (soluk sayısı) ölçülüp karşılaştırılmalıdır. Aynı kişinin dinlenmede ve ip atladıktan hemen sonra soluk sayısını sayması, kişi farkını ortadan kaldırarak bu koşulu sağlar. Yalnız ip atladıktan sonra yapılan tek ölçüm yetmez; karşılaştırılacak dinlenme değeri yoktur.')

t(tip="gözlem yorumlama",kalip="görselli",z="zor",g="P22",
  k="Anatomi atlasında boynun yatay kesiti çizilmiş; soluk borusunun kıkırdağı yıldızla, hemen arkasındaki yemek borusu üçgenle gösterilmiştir.\n\n**Kesitte kıkırdağın açık tarafının yemek borusuna bakmasının yararı aşağıdakilerden hangisidir?**",
  s=["Lokma geçerken yemek borusunun genişleyebilmesine izin vermesi, soluk borusunu da açık tutması",
     "Lokmanın soluk borusuna geçip akciğerlere ulaşmasını kolaylaştırması",
     "Soluk borusunun yutkunma sırasında tamamen kapanmasını sağlaması",
     "Kıkırdağın açık kısmından oksijenin yemek borusuna geçmesini sağlaması"],
  cel=[None,"Lokmanın soluk borusuna kaçması istenmeyen bir durumdur; yumuşak bölge lokmanın geçişine değil, yemek borusunun genişlemesine yer açar.",
       "Soluk borusunu yutkunmada gırtlak kapağı korur; kıkırdağın biçimi borunun kapanmasını değil açık kalmasını sağlar.",
       "Soluk borusunda gaz değişimi olmaz; oksijen alveollerde kana geçer."],
  coz="Kesitte kıkırdak C biçimindedir: ön ve yanlarda sert halka soluk borusunu açık tutar, arka taraf ise yumuşak bir bantla kapanır. Çizimde yemek borusundaki lokma bu yumuşak bölgeye doğru hafifçe şişmiştir; arka tarafın sert olmaması, lokma geçerken yemek borusunun genişleyebilmesine olanak verir. 'Soluk borusunun tamamen kapanması' çeldiricisi, kıkırdağın görevini gırtlak kapağının göreviyle karıştıran öğrenciyi yakalar.")

t(tip="varsayım",kalip="bağlam",z="zor",
  k="Alveollerin duvarı tek kat hücreden oluşur ve her alveol sık bir kılcal damar ağıyla sarılıdır. Fen kulübündeki Doruk, \"Alveol duvarı kalın ve çok katlı olsaydı ne olurdu?\" diye soruyor.\n\n**Doruk'un sorusuna verilebilecek en uygun cevap hangisidir?**",
  s=["Oksijenin havadan kana, karbondioksitin kandan havaya geçişi zorlaşırdı.",
     "Alveollere giren hava miktarı artar, gaz değişimi hızlanırdı.",
     "Gaz değişimi alveoller yerine soluk borusunda gerçekleşirdi.",
     "Kan, karbondioksiti alveollere daha kolay bırakırdı."],
  cel=[None,"Duvar kalınlığı alveole giren hava miktarını artırmaz; kalın duvar gazların geçişini yavaşlatır.",
       "Soluk borusunun duvarı da kalındır ve kılcal damar ağıyla sarılı değildir; gaz değişimi oraya kaymaz.",
       "Kalın duvar gazların iki yöndeki geçişini de zorlaştırır."],
  coz="Gazlar alveol ile kılcal damar arasındaki ince duvardan geçer; duvar ne kadar inceyse geçiş o kadar kolay ve hızlıdır. Duvar kalın ve çok katlı olsaydı oksijenin kana, karbondioksitin havaya geçişi zorlaşır, vücut hücrelerine yeterli oksijen ulaşamazdı. 'Gaz değişimi soluk borusunda olurdu' çeldiricisi, gaz değişiminin yerini belirleyen özelliğin ince duvar ve kılcal ağ olduğunu bilmeyen öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="görselli",z="kolay",g="P23",
  k="Mezurayla göğüs çevresi ölçümü yapan dört öğrenci, sonuçları bir ölçüm tablosuna yazdı.\n\n**Ölçüm tablosuna göre derin soluk alma ile derin soluk verme arasında göğüs kafesi en çok genişleyip daralan öğrenci kimdir?**",
  s=["Can","Ali","Berk","Duru"],
  cel=[None,"Ali'de fark 77 − 70 = 7 cm'dir; Can'daki 9 cm'lik farktan azdır.",
       "Berk'in göğüs çevresi en büyüktür ama farkı 79 − 73 = 6 cm'dir.",
       "Duru'da fark 72 − 66 = 6 cm'dir."],
  coz="Göğüs kafesinin genişleyip daralma miktarı, derin soluk aldıktan sonraki değer ile derin soluk verdikten sonraki değer arasındaki farktır. Farklar Ali 7, Berk 6, Can 9, Duru 6 cm'dir; en büyük fark Can'a aittir. Berk en güçlü çeldiricidir; göğüs çevresi en büyük olan öğrenci, göğsü en çok genişleyen öğrenci değildir.")

t(tip='hata düzeltme',kalip='görselli',z='orta',kurgu='KG4',g='P75',
  islev='Öğrenci taşların dizilişini ve üzerindeki yazıları yalnız görselden alır.',
  k='Kaan, solunum sistemi için bir domino oyunu hazırlıyor. Oyunda her taşın sağındaki yapının görevi, bir sonraki taşın soluna yazılmış olmalıdır. Kardeşi iki taşın yerini değiştirince zincir bozuluyor.\n\n**Zincirin düzelmesi için kaçıncı sıradaki taşlar yer değiştirmelidir?**',
  s=['3 ve 5',
     '3 ve 4',
     '2 ve 4',
     '4 ve 5'],
  cel=[None,
       'Bu değişiklikte yutağın yanına ses tellerini taşıma görevi gelir; zincir yine bozuk kalır.',
       'Bu değişiklikte burnun yanına ses tellerini taşıma görevi gelir.',
       '3. taş yerinde kaldığı için yutağın yanında gaz değişimi yazmayı sürdürür.'],
  coz="2. taşın sağında yutak vardır; ardından 'hava ile besinin ortak yolu' yazan taş gelmelidir, bu taş 5. sıradadır. Onun sağındaki gırtlaktan sonra ses telleri, alveolden sonra gaz değişimi, diyaframdan sonra 'kasılınca düzleşir' gelir. 3. ve 5. taşlar yer değiştirince bütün eşleşmeler doğru olur.")

t(tip="neden-sonuç",kalip="görselli",z="kolay",g="P25",
  k="Yutkunmayı anlatan bir şemada lokmanın yolu çizilmiş ve bir yapı yıldızla işaretlenmiştir.\n\n**Yemek yerken gülüp konuşmak lokmanın yanlış yola kaçmasına yol açabilir; bunun nedeni yıldızlı yapıyla ilgili hangi durumdur?**",
  s=["Konuşurken açık kaldığı için lokmanın soluk borusuna geçmesini önleyememesi",
     "Konuşurken kasılarak lokmayı mideye iten hareketleri durdurması",
     "Konuşurken burun boşluğunu kapatarak havanın girişini engellemesi",
     "Lokmayı sindirip küçük parçalara ayırma görevini yapamaması"],
  cel=[None,"Yıldızlı yapı gırtlak kapağıdır; lokmayı mideye iten kasılmalar yemek borusunda olur.",
       "Gırtlak kapağı burun boşluğunu kapatmaz; gırtlağın girişini örter.",
       "Gırtlak kapağı sindirim yapmaz; yalnız soluk yolunun girişini kapatır."],
  coz="Yıldız, gırtlağın girişini örten gırtlak kapağını göstermektedir; şemada yutkunma sırasında kapak kapanmış, lokma arkadaki yemek borusuna geçmektedir. Konuşurken ve gülerken hava gırtlaktan geçtiği için kapak açık kalır; bu sırada yutkunulursa lokma soluk borusuna kaçabilir. 'Mideye iten hareketleri durdurması' çeldiricisi, gırtlak kapağını yemek borusuyla karıştıran öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P26",
  k="Bir nefes çalıştırıcısı, üç farklı nefes alma tekniğini aynı kişiye uygulatıp ölçümlerini tabloya yazdı.\n\n**Ölçümlere göre önerilmesi gereken teknik ve gerekçesi hangisidir?**",
  s=["Diyafram nefesi; daha seyrek soluk alınmasına rağmen her solukta daha fazla hava alınmaktadır.",
     "Ağızdan kesik nefes; dakikadaki soluk sayısı en fazla olduğu için en çok hava bu teknikte alınır.",
     "Göğüsten hızlı nefes; omuzlar belirgin hareket ettiği için akciğerler daha çok genişler.",
     "Diyafram nefesi; dakikadaki soluk sayısı en fazla olan teknik budur."],
  cel=[None,"Bu teknikte bir solukta yalnız 0,3 L hava alınır; soluk sayısının fazla olması derin soluk alındığını göstermez.",
       "Omuz hareketi akciğerin derin bölümlerine hava ulaştırmaz; bir solukta alınan hava 0,4 L'de kalmıştır.",
       "Diyafram nefesinde dakikadaki soluk sayısı (8) en azdır; gerekçe tabloyla çelişir."],
  coz="Tabloda diyafram nefesinde dakikada 8 soluk alınırken her solukta 0,9 L hava alınmıştır; diğer tekniklerde soluk sayısı 20-24'e çıkmasına rağmen bir solukta yalnız 0,3-0,4 L hava alınmıştır. Daha az ve derin soluk, kişiyi daha az yorar ve akciğerlerin derin bölümlerine hava ulaştırır. Ağızdan kesik nefes en güçlü çeldiricidir; sık soluk almak her solukta az hava alındığını gizleyebilir.")

t(tip="sıralama-süreç",kalip="görselli",z="zor",g="P27",
  k="Vücut hücrelerinde oluşan bir karbondioksit molekülü kanla akciğere ulaşıyor ve verilen solukla dışarı atılıyor. Solunum sistemi şemasında bazı yapılar işaretlenmiştir.\n\n**Bu molekül akciğere ulaştıktan sonra işaretli yapılardan hangi sırayla geçer?**",
  s=["Yıldız - Daire - Üçgen - Kare","Kare - Üçgen - Daire - Yıldız","Yıldız - Üçgen - Daire - Kare","Daire - Yıldız - Üçgen - Kare"],
  cel=[None,"Bu sıra, dışarıdan alınan havanın izlediği yoldur; karbondioksit ters yönde ilerler.",
       "Bronş (daire) akciğerin içindedir; molekül gırtlağa (üçgen) bronştan geçtikten sonra ulaşır.",
       "Karbondioksit kandan önce alveole (yıldız) geçer; bronşa ancak alveolden sonra ulaşır."],
  coz="Kanla akciğere gelen karbondioksit önce kılcal damardan alveole (yıldız) geçer. Verilen solukla alveolden bronşçuklara, oradan sağ ana bronşa (daire), soluk borusundan gırtlağa (üçgen), yutaktan sonra da burun boşluğuna (kare) ulaşıp dışarı atılır. 'Kare - Üçgen - Daire - Yıldız' çeldiricisi, alınan havanın yolunu verilen havanınkiyle karıştıran öğrenciyi yakalar.")

t(tip="olumsuz kök",kalip="görselli",z="orta",g="P28",
  k="Sınıfta pet şişe, balon ve lastik zarla yapılan solunum modeli iki farklı durumda gösterildi.\n\n**İki duruma ait aşağıdaki yorumlardan hangisi yanlıştır?**",
  s=["1. durumda lastik zar yukarı itildiği için balonlar şişmiştir.",
     "2. durumda lastik zarın aşağı çekilmesi diyaframın kasılmasını temsil eder.",
     "Balonlar akciğerleri, Y biçimli pipet soluk borusu ile bronşları temsil eder.",
     "1. durumda şişenin iç hacmi azaldığı için balonlardaki hava dışarı çıkmıştır."],
  cel=[None,"Bu yorum doğrudur; 2. durumda lastik aşağı çekilmiş ve balonlar şişmiştir, bu da kasılıp aşağı inen diyaframa karşılık gelir.",
       "Bu yorum doğrudur; balonlar havayla dolup boşalan akciğerleri, tek borudan ikiye ayrılan pipet de soluk borusu ve bronşları gösterir.",
       "Bu yorum doğrudur; lastik itilince şişenin hacmi azalır, basınç artar ve balonlar söner."],
  coz="Çizimde 1. durumda lastik yukarı itilmiş ve balonlar buruşmuştur; 2. durumda lastik aşağı çekilmiş ve balonlar şişmiştir. Bu nedenle '1. durumda balonlar şişmiştir' yorumu yanlıştır. Lastiğin itilmesi diyaframın gevşeyip kubbeleşmesini, çekilmesi kasılıp aşağı inmesini temsil eder; hacim azalınca hava dışarı çıkar, artınca içeri dolar.")

t(tip="görüş değerlendirme",kalip="grafikli",z="zor",g="P29",
  k="Bir soluk alıp verme sırasında akciğer içindeki basıncın dış ortam basıncından farkı ölçülüp grafiğe aktarıldı. Grafiği inceleyen öğrenciler şunları söyledi:\nBora: \"0-2. saniyeler arasında hava akciğerlere girmektedir.\"\nNil: \"2-5. saniyeler arasında diyafram kasılmış durumdadır.\"\nTuna: \"Basınç farkının sıfır olduğu anlarda hava akışı durur.\"\n\n**Grafiğe göre hangi öğrencilerin söyledikleri doğrudur?**",
  s=["Bora ve Tuna","Yalnız Bora","Bora ve Nil","Nil ve Tuna"],
  cel=[None,"Tuna da haklıdır; basınçlar eşitken hava ne içeri ne dışarı akar.",
       "2-5. saniyelerde akciğer içi basınç dış ortamdan yüksektir, yani soluk verilmektedir; bu sırada diyafram gevşer.",
       "Nil'in söylediği yanlıştır; soluk vermede diyafram gevşeyerek kubbeleşir."],
  coz="0-2. saniyeler arasında grafik sıfırın altındadır; akciğer içi basınç dış ortamdan düşük olduğu için hava içeri girer (Bora doğru). 2-5. saniyeler arasında grafik sıfırın üstündedir; hava dışarı çıkar, yani soluk verilmektedir ve bu sırada diyafram gevşemiş durumdadır (Nil yanlış). Hava, basınç yüksek yerden düşük yere aktığı için basınçların eşit olduğu anlarda akış durur (Tuna doğru).")

t(tip='karşılaştırma',kalip='uzun şıklı',z='kolay',kurgu='KG1',
  k='Elma yiyen Tolga, lokmayı yuttuktan hemen sonra burnundan soluk alıyor. Ablası, lokma ile havanın vücuttaki yollarının bir bölümde ortak olduğunu, sonra ayrıldığını söylüyor.\n\n**Lokma ile havanın yolunu doğru anlatan açıklama hangisidir?**',
  s=['Yutakta aynı yoldan geçerler; sonra hava gırtlağa, lokma yemek borusuna yönelir.',
     'Gırtlakta aynı yoldan geçerler; sonra hava soluk borusuna, lokma mideye yönelir.',
     'Burunda aynı yoldan geçerler; sonra hava yutağa, lokma yemek borusuna yönelir.',
     'Soluk borusunda aynı yoldan geçerler; sonra hava bronşlara, lokma mideye yönelir.'],
  cel=[None,
       'Gırtlaktan yalnız hava geçer; yutkunurken gırtlak kapağı girişi kapatır.',
       'Lokma ağızdan girer; burun boşluğundan geçmez.',
       'Soluk borusundan yalnız hava geçer; lokmanın buraya kaçması istenmez.'],
  coz='Yutak, burun ve ağız boşluğunun arkasındaki ortak yoldur; hem hava hem lokma buradan geçer. Yutaktan sonra yollar ayrılır: Hava gırtlak ve soluk borusuna, lokma yemek borusuna gider. Yutkunurken gırtlak kapağı kapandığı için lokma hava yoluna girmez.')

t(tip="deney tasarımı",kalip="bağlam",z="orta",
  k="Mehmet, verilen solukta su buharı bulunduğunu göstermek için buzdolabından çıkardığı soğuk bir aynaya birkaç kez nefes verdi ve aynanın buğulandığını gördü.\n\n**Mehmet'in sonucunun güvenilir olması için ayrıca ne yapması gerekir?**",
  s=["Aynı sıcaklıktaki ikinci bir aynayı nefes vermeden aynı süre oda havasında bekletmek",
     "Aynı aynaya bu kez ağzını kapatıp burnundan nefes vermek",
     "Aynayı ısıttıktan sonra üzerine yeniden nefes vermek",
     "Deneyi farklı bir gün, başka büyüklükte bir aynayla tekrarlamak"],
  cel=[None,"Burundan ya da ağızdan verilen soluk aynı türden havadır; bu deneme buğunun kaynağını ayırt etmez.",
       "Aynayı ısıtmak sıcaklığı değiştirir; iki deneme arasında birden fazla değişken farklı olur.",
       "Ayna büyüklüğü ve gün değiştiğinde iki deneme arasında birden fazla koşul farklılaşır."],
  coz="Soğuk ayna oda havasındaki nem nedeniyle de buğulanabilir; bu yüzden buğunun verilen soluktan geldiğini göstermek için bir kontrol gerekir. Aynı sıcaklıktaki ikinci ayna nefes verilmeden aynı süre bekletilirse ve buğulanmazsa, buğunun verilen soluktaki su buharından kaynaklandığı anlaşılır. 'Aynayı ısıtıp yeniden nefes vermek' çeldiricisi, sıcaklığı da değiştirdiği için sonucu belirsizleştirir.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P30",
  k="Kış günü −5 °C'lik havada yürüyen bir kişinin soluk yolunun farklı yerlerinde havanın sıcaklığı ölçülmüş ve sütun grafiğinde gösterilmiştir.\n\n**Bu sütun grafiği hangi yapının görevini en açık biçimde destekler?**",
  s=["Burnun, alınan havayı ısıtması","Alveolün, oksijeni kana geçirmesi","Gırtlağın, ses oluşturması","Diyaframın, kasılarak göğüs boşluğunu genişletmesi"],
  cel=[None,"Grafik sıcaklık değişimini gösterir; oksijenin kana geçişiyle ilgili veri içermez.",
       "Grafikte ses ya da ses telleriyle ilgili bir ölçüm yoktur.",
       "Grafik göğüs boşluğunun hacmini değil, havanın sıcaklığını göstermektedir."],
  coz="Grafikte dış ortamda −5 °C olan hava, burundan geçip yutağa ulaştığında 25 °C'ye çıkmıştır; sonraki yapılarda ise artış daha azdır (32 ve 37 °C). En büyük ısınmanın havanın burundan geçtiği bölümde olması, burnun alınan havayı ısıttığını destekler. Diğer seçenekler doğru bilgiler içerse de grafikteki sıcaklık verisiyle desteklenmez.")

t(tip='öncüllü çıkarım',kalip='öncüllü',z='zor',kurgu='KG15',sira=True,dogru='I ve II',
  k="Elçin aynanın karşısında göğsünün çevresine bir mezura sarıyor ve elini karnına koyuyor. Bir an sonra mezura 71 cm'den 78 cm'ye çıkıyor, karnı da öne doğru şişiyor. Bu an için üç yorum yapıyor:\nI. Diyafram kasılıp aşağı inmiştir.\nII. Kaburgalar yukarı ve dışa doğru hareket etmiştir.\nIII. Akciğerlerdeki basınç dış ortamdan yüksek olduğu için hava dışarı çıkmıştır.\n\n**Elçin'in yorumlarından hangileri doğrudur?**",
  s=['Yalnız II',
     'I ve II',
     'II ve III',
     'I, II ve III'],
  cel=['I de doğrudur; karnın öne şişmesi diyaframın aşağı indiğini gösterir.',
       None,
       'III yanlıştır; göğüs boşluğu genişleyince basınç düşer ve hava içeri girer.',
       'III yanlıştır; hacim arttığında akciğerlerdeki basınç yükselmez, düşer.'],
  coz='Mezuranın 7 cm artması kaburgaların yukarı ve dışa kalktığını (II), karnın şişmesi diyaframın kasılıp aşağı indiğini (I) gösterir. Göğüs boşluğu genişlediği için akciğerlerdeki basınç dış ortamınkinden düşük olur ve hava içeri dolar. Bu bir soluk alma anıdır; III soluk vermeyi anlatır.')

t(tip="hata bulma",kalip="uzun şıklı",z="orta",
  k="Fen dersinde \"Solunum sistemim\" başlıklı paragraf yazan Irmak'ın metninde bir bilimsel hata bulunuyor:\n(1) Soluk aldığımda hava burnumda ısınıp nemlenir. (2) Hava yutak ve gırtlaktan geçerek soluk borusuna ulaşır. (3) Soluk borusu ikiye ayrılarak bronşları oluşturur. (4) Oksijen, bronşların duvarından kana geçer.\n\n**Irmak'ın metnindeki hatalı cümle ve doğru düzeltmesi hangi seçenekte verilmiştir?**",
  s=["4. cümle; oksijen, bronşçukların ucundaki alveollerin duvarından kana geçer.",
     "1. cümle; hava burunda soğutulup kurutulur, böylece akciğerler korunur.",
     "2. cümle; hava önce gırtlaktan sonra yutaktan geçerek soluk borusuna ulaşır.",
     "3. cümle; soluk borusu ikiye ayrılarak doğrudan alveolleri oluşturur."],
  cel=[None,"Burun havayı soğutmaz ve kurutmaz; tersine ısıtır ve nemlendirir, 1. cümle doğrudur.",
       "Hava önce yutaktan sonra gırtlaktan geçer; 2. cümledeki sıra doğrudur.",
       "Soluk borusu bronşlara ayrılır; alveoller bronşçukların ucundadır, 3. cümle doğrudur."],
  coz="Irmak'ın ilk üç cümlesi solunum yolunu doğru anlatmaktadır. 4. cümlede oksijenin bronş duvarından kana geçtiği yazılmıştır; oysa bronşların duvarı kalındır ve gaz değişimi bronşçukların ucundaki, duvarı tek kat hücreden oluşan alveollerde gerçekleşir. 3. cümleyi hatalı sanıp 'doğrudan alveolleri oluşturur' diye düzelten seçenek, yeni bir hata eklediği için en güçlü çeldiricidir.")

t(tip="model-benzetme",kalip="görselli",z="zor",g="P31",
  k="Demirci ocağında kullanılan bir körüğün iki durumu çizilmiştir. Öğretmen, körüğün akciğerlere benzetilebileceğini ama benzetmenin dikkatle kurulması gerektiğini söyledi.\n\n**Körük ile akciğerler arasındaki benzetmeyi en doğru kuran açıklama hangisidir?**",
  s=["Körüğü eller açıp kapatır; akciğerleri de kendileri değil, diyafram ve kaburgalar arasındaki kaslar genişletip daraltır.",
     "Körük kendi kendine açılıp kapanır; akciğerler de kendi kaslarıyla kasılarak havayı içeri çeker.",
     "Körük açılınca hava dışarı çıkar; akciğerler de genişleyince içlerindeki hava dışarı atılır.",
     "Körüğün içinde havanın oksijeni tutulur; akciğerler de havayı uzun süre depolar."],
  cel=[None,"Çizimde körüğü eller açıp kapatmaktadır; akciğerlerde de kas yoktur.",
       "1. durumda körük açılmış ve içine hava dolmaktadır; hava 2. durumda, körük kapanınca çıkar.",
       "Körük havayı depolamaz, iter; akciğerler de havayı depolamaz, sürekli alıp verir."],
  coz="Çizimde körüğün kolları ayrılınca körük genişlemekte, kollar birleştirilince havanın uçtan çıktığı görülmektedir. Akciğerlerde de kas yoktur; diyafram ve kaburgalar arasındaki kaslar göğüs boşluğunu genişletince akciğerler genişleyip hava alır, daralınca hava verir. 'Akciğerler kendi kaslarıyla kasılır' çeldiricisi, en yaygın kavram yanılgısını temsil eder.")

t(tip='hipotez sınama',kalip='görselli',z='kolay',kurgu='KG5',g='P78',
  islev='Öğrenci iki cam yüzeyde biriken toz miktarını yalnız görselden alır.',
  k="Ufuk, burundaki mukusun işini modellemek için iki özdeş camdan ikincisinin yüzeyine yapışkan bir jel sürüyor. Camları aynı pencerenin önünde bir gün bekletiyor ve yüzeylerini karşılaştırıyor.\n\n**Ufuk'un gözlemi hangi hipotezi destekler?**",
  s=['Yapışkan yüzey, havadaki tozu daha çok tutar.',
     'Yapışkan yüzey, üzerinden geçen havayı ısıtır.',
     'Bekleme süresi uzadıkça camda biriken toz artar.',
     'Kuru yüzey, havadaki tozu daha çok tutar.'],
  cel=[None,
       'Çalışmada sıcaklık ölçülmemiştir; bu hipotez sınanmamıştır.',
       'İki cam da bir gün bekletilmiştir; sürenin etkisi sınanmamıştır.',
       'Kuru olan 1. camda daha az toz birikmiştir; gözlem bu hipotezle çelişir.'],
  coz='Camlar aynı yerde ve aynı süre bekletilmiş, yalnız yüzeyleri farklı tutulmuştur. Jelli camda çok daha fazla toz birikmesi, yapışkan yüzeyin tozu daha çok tuttuğunu destekler. Burnun içindeki mukus da yapışkan olduğu için alınan havadaki tozları tutar ve akciğerlere daha temiz hava gitmesini sağlar.')

t(tip="varsayım",kalip="görselli",z="orta",g="P33",
  k="Bir mühendislik kulübünde öğrenciler, iki hortumu aynı biçimde bükerek içinden hava geçip geçmediğini denedi.\n\n**Soluk borusundaki kıkırdak halkalar olmasaydı soluk borusu hangi hortuma benzerdi ve bunun sonucu ne olurdu?**",
  s=["2. hortuma; soluk borusu kolayca kapanır, hava akciğerlere ulaşamazdı.",
     "1. hortuma; soluk borusu hiç kapanmaz, hava geçişi kolaylaşırdı.",
     "2. hortuma; hava geçişi değişmez, yalnız ses çıkarmak zorlaşırdı.",
     "1. hortuma; soluk borusu bükülemez, boyun hareket edemezdi."],
  cel=[None,"1. hortum halkalı olduğu için açık kalmıştır; halkalar olmasaydı soluk borusu bu hortuma değil 2. hortuma benzerdi.",
       "Çizimde 2. hortum büküldüğünde yassılaşıp kapanmıştır; hava geçişi değişmez denemez.",
       "Halkalı hortum bükülebilmektedir; halkalar bükülmeyi değil kapanmayı engeller."],
  coz="Çizimde halkalı 1. hortum büküldüğünde kesiti yuvarlak ve açık kalmış, halkasız 2. hortum ise bükülme yerinde yassılaşıp kapanmıştır. Soluk borusundaki kıkırdak halkalar da borunun kapanmasını önler. Halkalar olmasaydı soluk borusu 2. hortum gibi kolayca kapanır, hava akciğerlere ulaşamazdı. '1. hortuma' çeldiricisi, görseldeki iki hortumu karıştıran öğrenciyi yakalar.")

t(tip="olumsuz kök",kalip="bağlam",z="zor",
  k="Sağlık sınıfına konuk olan hemşire, akciğerlerin gaz değişimine uygun yapısını anlatırken bazı özellikleri saydı.\n\n**Aşağıdakilerden hangisi alveollerde gaz değişimini kolaylaştıran bir özellik değildir?**",
  s=["Duvarlarının kıkırdak halkalarla desteklenmesi","Sayılarının çok fazla olması ve geniş bir yüzey oluşturması",
     "Duvarlarının tek kat hücreden oluşması","Her birinin sık bir kılcal damar ağıyla sarılı olması"],
  cel=[None,"Bu özellik gaz değişimini kolaylaştırır; çok sayıda alveol gazların geçtiği yüzeyi büyütür.",
       "Bu özellik gaz değişimini kolaylaştırır; ince duvardan gazlar kolay geçer.",
       "Bu özellik gaz değişimini kolaylaştırır; kılcal damarlar kanı alveolün hemen yanına getirir."],
  coz="Alveollerin sayısının çok olması geniş bir yüzey, duvarlarının tek kat hücre olması kısa bir geçiş yolu, kılcal damar ağıyla sarılı olmaları da kanla yakın temas sağlar; bunların hepsi gaz değişimini kolaylaştırır. Kıkırdak halkalar ise alveollerde değil soluk borusu ve bronşlarda bulunur; görevleri borunun kapanmasını önlemektir. Bu soruda en sık yapılan hata, soluk borusunun özelliğini alveole yüklemektir.")

t(tip='karar-tercih',kalip='görselli',z='kolay',g='P34',
  k='Rehber öğretmen, sınav kaygısını azaltmak için sınıfa bir nefes egzersizi yaptırdı; egzersiz sırasında üç öğrencinin oturuşu çizildi.\n\n**Çizime göre doğru nefes alma tekniğini uygulayan öğrenci ve gerekçesi hangisidir?**',
  s=['Lale; dik oturup ağzı kapalıyken diyaframını kullanarak soluk almaktadır.',
     'Okan; öne eğilip omuzlarını kaldırdığı için akciğerleri daha çok genişler.',
     'Pınar; geriye yaslanıp ağzından soluk aldığı için hava daha hızlı girer.',
     'Okan; ağzından soluk aldığı için hava ısıtılmadan hızlıca akciğerlere ulaşır.'],
  cel=[None,
       'Öne eğilmek göğüs boşluğunu daraltır; omuzları kaldırarak alınan nefes yüzeyseldir.',
       'Çökük oturuş göğüs boşluğunu daraltır; ağızdan alınan hava süzülmeden ve ısıtılmadan girer.',
       'Havanın ısıtılmadan girmesi bir üstünlük değildir; burun havayı süzer, ısıtır ve nemlendirir.'],
  coz="Çizimde Lale dik oturmakta, ağzı kapalıdır; eli karnındadır ve karnı hafifçe şişmiştir, omuzları rahattır. Bu, burundan alınan ve diyaframın kasılıp aşağı indiği doğru nefes alma tekniğidir. Okan'ın omuzları kalkmış ve öne eğilmiştir, Pınar ise çökük oturup ağzından soluk almaktadır; iki durumda da göğüs boşluğu yeterince genişleyemez. Omuzların kalkması derin nefes alındığını göstermez.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",
  k="Kahkahalarla gülen Yiğit'i birden hıçkırık tuttu. Hıçkırık, diyaframın istemsiz ve ani biçimde kasılmasıyla oluşur.\n\n**Diyaframın ani kasılması sırasında göğüs boşluğunda ne olur?**",
  s=["Göğüs boşluğunun hacmi aniden artar ve hava hızla içeri çekilir.",
     "Göğüs boşluğunun hacmi aniden azalır ve hava hızla dışarı atılır.",
     "Göğüs boşluğunun hacmi değişmez, yalnız ses telleri titreşir.",
     "Akciğerler kendiliğinden büzülür ve diyaframı yukarı çeker."],
  cel=[None,"Hacmin azalması diyaframın gevşeyip kubbeleştiği soluk vermede olur.",
       "Diyafram kasılınca aşağı iner; göğüs boşluğunun hacmi değişir.",
       "Akciğerlerde kas yoktur; diyaframı yukarı çekemez."],
  coz="Diyafram kasıldığında düzleşip aşağı iner ve göğüs boşluğunun hacmi artar; bu, soluk almadaki olaydır. Hıçkırıkta kasılma ani olduğu için hava da hızla içeri çekilir. 'Hacim azalır' çeldiricisi, diyaframın kasılması ile gevşemesinin sonuçlarını karıştıran öğrenciyi yakalar.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P35",
  k="Mikroskop görüntülerinden çizilen üç kesitte, solunum sistemine ait üç farklı yapının duvarı görülüyor.\n\n**Kesitler için yapılan eşleştirmelerden hangisi doğrudur?**",
  s=["K: soluk borusu, L: bronşçuk, M: alveol","K: alveol, L: bronşçuk, M: soluk borusu",
     "K: bronşçuk, L: soluk borusu, M: alveol","K: soluk borusu, L: alveol, M: bronşçuk"],
  cel=[None,"K'nin duvarı kalın ve kıkırdaklıdır; alveolün duvarı ise tek kat hücreden oluşur.",
       "L'de kıkırdak yoktur ve boru dardır; kıkırdaklı geniş boru K'dir.",
       "L bir borudur; çevresi kılcal damarlarla sarılı ince duvarlı kese M'dir."],
  coz="K'de geniş bir borunun kalın duvarında C biçimli kıkırdak ve iç yüzeyde tüy benzeri yapılar vardır; bu soluk borusudur. L'de kıkırdaksız, ince ve dar bir boru görülür; bu bronşçuktur. M'de tek kat hücreden oluşan ince duvarlı bir kese, sık kılcal damarlarla sarılmıştır; bu alveoldür. K ile L'nin yerini değiştiren seçenek, kıkırdak desteğinin kalın borulara özgü olduğunu bilmeyen öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P36",
  k="Bir alveolün çevresindeki kılcal damar boyunca kandaki oksijen ve karbondioksit miktarları ölçülerek çizgi grafikte gösterilmiştir.\n\n**Kılcal damar grafiğine dayanarak yapılan yorumlardan hangisi doğrudur?**",
  s=["Gaz değişiminin büyük bölümü kan kılcal damarın ilk kısmındayken gerçekleşir.",
     "Kandaki oksijen miktarı kılcal damar boyunca sürekli azalır.",
     "Karbondioksit miktarı kılcal damarın sonunda başlangıçtakinden fazladır.",
     "Oksijen ve karbondioksit miktarları kılcal damar boyunca aynı hızla artar."],
  cel=[None,"Grafikte oksijen 40'tan 100'e artmıştır; azalma yoktur.",
       "Karbondioksit 46'dan 40'a düşmüştür; sonundaki miktar başlangıçtakinden azdır.",
       "Oksijen artarken karbondioksit azalmıştır; ikisi aynı yönde değişmez."],
  coz="Grafikte kandaki oksijen kılcal damarın başında 40 iken ilk iki bölümde 95'e çıkmış, sonra 100'de sabitlenmiştir; karbondioksit de 46'dan 40'a ilk bölümlerde inip sabit kalmıştır. Değişimin ilk kısımda tamamlanması, gaz değişiminin büyük bölümünün kan alveolün yanına gelir gelmez gerçekleştiğini gösterir. 'Aynı hızla artar' çeldiricisi, iki çizginin zıt yönde değiştiğini gözden kaçıran öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P37",sira=True,dogru="I ve III",
  k="Kavram haritası hazırlayan Damla, bazı yapıların adlarını K, L ve M harfleriyle gizledi ve arkadaşına şu ifadeleri değerlendirmesini söyledi:\nI. K, hem havanın hem lokmanın geçtiği ortak yoldur.\nII. L, yutkunurken açık kalarak lokmanın geçmesini sağlar.\nIII. M'nin duvarından oksijen kana geçer.\n\n**Damla'nın kavram haritasına göre bu ifadelerden hangileri doğrudur?**",
  s=ONC,
  cel=["III de doğrudur; M bronşçuğun ucundaki alveoldür ve oksijeni kılcal damara verir.",
       "II yanlıştır; L gırtlaktır ve yutkunurken kapağı kapanarak lokmanın soluk yoluna girmesini önler.",None,
       "II yanlıştır; ayrıca I doğru olduğu hâlde bu seçenekte yer almaz."],
  coz="Haritada K'ye hem burundan ısıtılmış hava hem de lokma gelmektedir; K yutaktır ve ortak yoldur (I doğru). K'den L'ye yalnız hava geçer ve L'den soluk borusuna gidilir; L gırtlaktır, yutkunurken kapağı kapanır, lokmanın geçmesini sağlamaz (II yanlış). M bronşçuğun ucundadır ve kılcal damara oksijen verir; M alveoldür (III doğru).")

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

o(tip='model yorumlama',z='orta',kurgu='KG7',g='P79',
  islev='Öğrenci odaların hangi yapıyı canlandırdığını yalnız görseldeki ayrıntılardan çıkarır.',
  k='Bir bilim müzesinde ziyaretçiler, havanın yolunu izleyerek dev bir solunum sisteminin içinde yürüyor. Rehber, girişten sona doğru gezilen odalardan üçünün adını söylemiyor ve öğrencilerden tahmin etmelerini istiyor.',
  p=[('K, L ve M odalarının canlandırdığı yapıları, her biri için bir ipucu göstererek yazınız.',
      'K: burun (halatlar kılları, ıslak duvar mukusu, kırmızı borular kılcal damarları gösterir). L: soluk borusu (C biçimli halkalar kıkırdaktır). M: alveoller (damar ağıyla sarılı kesecikler).',
      3,
      'İpucuyla birlikte doğru yazılan her yapı 1 puandır; ipucusuz üç doğru ad toplam 1 puan alır.'),
     ('K odası ile L odası arasında gezilmesi gereken iki yapıyı görevleriyle yazınız.',
      'Yutak: hava ile besinin ortak yoludur. Gırtlak: ses tellerini taşır, kapağı yutkunurken soluk borusunun girişini kapatır.',
      4,
      'Her yapının adı 1, görevi 1 puandır.'),
     ('M odasındaki kesecikleri saran ağın gerçek akciğerdeki görevini açıklayınız.',
      'Bu ağ kılcal damarları gösterir. Alveoldeki oksijen ince duvardan bu damarlardaki kana, kandaki karbondioksit de alveole geçer.',
      3,
      'Kılcal damarı söyleyip gazlardan yalnız birinin geçişini yazan cevap 2 puan alır.')])

o(tip="deney tasarımı",z="zor",g="P39",
  k="Selin, verdiği soluktaki karbondioksiti incelemek için kireç suyuyla bir çalışma yaptı. Her seferinde 20 mL kireç suyu kullanıp havayı bir pipetle aynı hızda gönderdi ve kireç suyunun bulanıklaşma süresini ölçtü. Kireç suyu, karbondioksit ne kadar fazlaysa o kadar çabuk bulanıklaşır.",
  p=[("Selin'in çalışmasındaki bağımsız değişkeni ve bağımlı değişkeni yazınız.",
      "Bağımsız değişken: kireç suyuna gönderilen havanın türü (oda havası, dinlenirken verilen soluk, egzersizden sonra verilen soluk). Bağımlı değişken: kireç suyunun bulanıklaşma süresi.",3,
      "İki değişkeni yer değiştirerek yazan öğrenciye 1 puan; yalnız birini doğru yazana 2 puan verilir."),
     ("Tablodaki sonuçları karşılaştırarak soluk verilen havadaki karbondioksit miktarı hakkında iki sonuç çıkarınız.",
      "1) Verilen soluk, kireç suyunu oda havasından çok daha çabuk bulanıklaştırmıştır; verilen solukta oda havasından daha fazla karbondioksit vardır. 2) 20 kez çömelip kalktıktan sonra bulanıklaşma süresi 90 saniyeden 45 saniyeye inmiştir; hareketten sonra verilen solukta karbondioksit daha fazladır.",4,
      "İki sonuçtan yalnız birini tablo verisiyle doğru açıklayan öğrenciye 2 puan; iki sonucu yazıp tablodaki sürelere değinmeyen öğrenciye 3 puan verilir."),
     ("Selin sonuçlarının güvenilirliğini artırmak için çalışmasını nasıl geliştirebilir? İki öneri yazınız.",
      "Örnek öneriler: Her ölçümü birkaç kez tekrarlayıp ortalama almak; aynı ölçümleri başka öğrencilerle de yapmak; tüpleri aynı sıcaklıkta tutmak; havayı pompa ya da aynı pipetle aynı sürede göndermek; bulanıklaşmayı arkasına konulan aynı işaretli kâğıdın görünmez olduğu anla belirlemek.",3,
      "Uygun tek bir öneri yazan öğrenciye 2 puan; değişkenleri değiştiren (ör. her seferde farklı miktarda kireç suyu kullanmak) bir öneri o kısım için puan almaz.")])

o(tip='model yorumlama',z='orta',kurgu='KG7',g='P80',
  islev='Öğrenci pistonun konumunu ve balonun büyüklüğünü yalnız görselden alır.',
  k='Fen öğretmeni, iğnesiz büyük bir şırınganın içine ağzı bağlı küçük bir balon koyuyor. Şırınganın ucunu parmağıyla kapatıp pistonu hareket ettiriyor ve düzeneği soluk almaya benzetiyor.',
  p=[('Piston çekilince balonun büyümesinin nedenini hacim ve basınç kavramlarını kullanarak açıklayınız.',
      'Piston çekilince şırınganın içindeki hacim artar, balonun çevresindeki havanın basıncı düşer. Balonun içindeki havanın basıncı daha yüksek kaldığı için balon genişler.',
      4,
      'Yalnız hacmin arttığını ya da yalnız basıncın düştüğünü yazan cevap 2 puan alır.'),
     ('Pistonun solunum sisteminde temsil ettiği yapıyı ve bu yapının 2. duruma karşılık gelen hareketini yazınız.',
      'Piston diyaframı temsil eder. Pistonun çekilmesi, diyaframın kasılıp düzleşerek aşağı inmesine karşılık gelir.',
      3,
      'Yalnız diyaframı yazan cevap 1 puan alır.'),
     ('Balonun büyümesi ile akciğerlerin soluk alırken büyümesi arasındaki önemli bir farkı açıklayınız.',
      'Balonun ağzı bağlıdır; içine yeni hava girmez, içindeki aynı hava genişler. Akciğerler genişlerken ise dış ortamdan soluk yoluyla içlerine hava dolar.',
      3,
      'Yalnız balonun ağzının bağlı olduğunu söyleyip hava girişini karşılaştırmayan cevap 1 puan alır.')])

o(tip='veri yorumlama',z='zor',g='P41',
  k='Bir spor hekimi, dinlenen bir öğrencinin akciğerlerindeki hava miktarını 24 saniye boyunca ölçtü. Öğrenci önce normal soluk alıp verdi, sonra hekimin isteğiyle bir kez olabildiğince derin soluk aldı ve ardından olabildiğince çok soluk verdi.',
  p=[('Normal bir soluk alışta akciğerlere giren hava miktarını ve öğrencinin bir dakikadaki soluk sayısını grafikten hesaplayınız.',
      'Normal soluklarda hava miktarı 2,5 L ile 3,0 L arasında değiştiği için bir solukta yaklaşık 0,5 L hava girer. Her soluk 4 saniye sürdüğünden bir dakikada 60 / 4 = 15 kez soluk alır.',
      4,
      'İki değerden yalnız birini doğru bulan öğrenciye 2 puan; soluk sayısını yalnız 12 saniyelik bölümdeki soluk sayısı (3) olarak yazan öğrenciye o kısım için puan verilmez.'),
     ('Grafikteki 12-14. saniyeler arasında diyafram ve kaburgaların durumunu açıklayınız.',
      'Bu aralıkta derin soluk alınmaktadır; diyafram güçlü biçimde kasılıp aşağı iner, kaburgalar yukarı ve dışa doğru kalkar; göğüs boşluğu en çok genişler.',
      3,
      'Diyafram ya da kaburgalardan yalnız birinin hareketini doğru yazan öğrenciye 2 puan verilir.'),
     ('Öğrenci olabildiğince çok soluk verdiği hâlde akciğerlerindeki hava miktarı sıfıra inmemiştir. Grafikte bunu gösteren değeri yazınız ve bu durumun solunum için önemini bir cümleyle açıklayınız.',
      "En düşük değer yaklaşık 1,3 L'dir. Akciğerlerde her zaman bir miktar hava kaldığı için alveoller tamamen sönmez ve soluk verirken de gaz değişimi sürebilir.",
      3,
      'Değeri doğru okuyup önemi açıklamayan öğrenciye 1 puan; önemi doğru açıklayıp değeri yanlış okuyan öğrenciye 2 puan verilir.')])

o(tip='hata bulma',z='orta',g='P42',
  k='Bir öğrenci, solunum yapılarının özelliklerini bir anlam çözümleme tablosunda ✓ (var) ve ✗ (yok) işaretleriyle gösterdi. Öğretmen tabloda iki hata olduğunu söyledi.',
  p=[('Tablodaki iki hatalı işareti bulunuz; her birinin doğrusunu gerekçesiyle yazınız.',
      '1) Soluk borusunda gaz değişimi olmaz; işaret ✗ olmalıdır, çünkü duvarı kalındır ve gaz değişimi yalnız alveollerde olur. 2) Gırtlakta ses telleri bulunur; işaret ✓ olmalıdır.',
      4,
      'Bir hatayı gerekçesiyle doğru bulan öğrenciye 2 puan; iki hatayı bulup gerekçe yazmayan öğrenciye 3 puan verilir.'),
     ("'Hava ile besinin ortak yolu' sütununda yalnız yutağın işaretli olmasının nedenini açıklayınız.",
      'Yutak, burun ve ağız boşluğunun arkasında bulunur; buradan hem hava hem besin geçer. Gırtlak, soluk borusu ve alveol yalnız hava yoludur; besin yutaktan yemek borusuna geçer.',
      3,
      "Yalnız 'yutaktan hem hava hem besin geçer' yazıp diğer yapıların neden işaretsiz olduğuna değinmeyen öğrenciye 2 puan verilir."),
     ("Tabloya eklenecek 'Burun' satırının dört sütununa konması gereken işaretleri yazınız.",
      'Kıkırdak var: ✓ (burunun ön kısmında kıkırdak bulunur), Gaz değişimi olur: ✗, Hava ile besinin ortak yolu: ✗, Ses telleri bulunur: ✗.',
      3,
      'Dört işaretten üçünü doğru koyan öğrenciye 2 puan; gaz değişimi ve ses telleri sütunlarını doğru, kıkırdak sütununu yanlış işaretleyen öğrenciye 2 puan verilir.')])

o(tip="hata bulma",z="orta",g="P43",
  k="Ümran, soluk alırken havanın izlediği yolu ve yapıların görevlerini bir akış şemasıyla gösterdi. Öğretmeni şemada iki sıralama hatası olduğunu söyledi; kutulardaki görev açıklamaları ise bulundukları sıraya göre doğrudur.",
  p=[("Şemadaki iki hatayı bulunuz ve nasıl düzeltilmesi gerektiğini yazınız.",
      "1) İkinci ve üçüncü kutuların adları yer değiştirmiştir: 'Hava ile besinin ortak yolu' yutak, 'Ses tellerini taşır' gırtlaktır; sıra burun, yutak, gırtlak olmalıdır. 2) Alveol ile bronşun yeri değişmelidir: soluk borusundan sonra bronş, en sonda alveol gelmelidir.",4,
      "Hatalardan birini bulup doğru düzelten öğrenciye 2 puan; iki hatayı bulup düzeltmeyi yalnız biri için doğru yazan öğrenciye 3 puan verilir."),
     ("Düzeltilmiş şemaya bronş ile alveol arasına eklenmesi gereken yapının adını ve özelliğini yazınız.",
      "Bronşçuk; bronşların akciğer içinde dallanarak oluşturduğu ince borulardır, uçlarında alveoller bulunur.",3,
      "Yalnız adı doğru yazan öğrenciye 2 puan verilir."),
     ("Şemanın son kutusuna 'gaz değişimi burada olur' yazılmıştır. Bu kutudaki yapıda gaz değişiminin nasıl gerçekleştiğini açıklayınız.",
      "Alveoldeki havadaki oksijen, alveolün tek kat hücreden oluşan ince duvarından geçerek çevresindeki kılcal damarlardaki kana geçer; kandaki karbondioksit ise alveoldeki havaya geçer ve verilen solukla dışarı atılır.",3,
      "Yalnız oksijenin kana geçtiğini ya da yalnız karbondioksitin havaya geçtiğini yazan öğrenciye 2 puan verilir.")])

o(tip='karşılaştırma',z='kolay',g='P44',
  k='Okul korosunun öğretmeni, şarkı söylerken nefesin nasıl alınması gerektiğini göstermek için bir öğrencinin iki farklı duruşunu çizdi.',
  p=[('Hangi duruşta diyafram nefesi yapılmaktadır? Çizimdeki iki ipucunu yazınız.',
      '2. duruşta; omuzlar aşağıda ve rahattır, karın öne doğru şişmiştir.',
      3,
      'Duruşu doğru seçip tek bir ipucu yazan öğrenciye 2 puan; gerekçesiz doğru seçime 1 puan verilir.'),
     ('Diyafram nefesinde soluk alırken diyaframın hareketini ve bu hareketin karnın şişmesiyle ilişkisini açıklayınız.',
      'Diyafram kasılıp düzleşerek aşağı iner; karın organlarını aşağı ve öne ittiği için karın şişer. Bu sırada göğüs boşluğu genişler ve akciğerler derinlemesine dolar.',
      4,
      'Diyaframın kasılıp aşağı indiğini yazıp karnın neden şiştiğini açıklamayan öğrenciye 2 puan verilir.'),
     ('Koro öğretmeninin 1. duruştaki gibi nefes alınmasını istememesinin nedenini açıklayınız.',
      '1. duruşta omuzlar ve göğsün üst kısmı kalkarak yüzeysel nefes alınır; akciğerlerin alt bölümleri yeterince dolmaz, alınan hava azalır ve kişi çabuk yorulur, sesi kesik kesik çıkar.',
      3,
      "Yalnız 'yanlış nefestir' deyip nedenini açıklamayan öğrenciye puan verilmez; akciğerin yeterince dolmadığını yazan öğrenciye 2 puan verilir.")])

o(tip='deney tasarımı',z='zor',kurgu='KG5',
  k="Fen kulübündeki Batuhan, 'Dik oturan kişi, tek solukta öne eğik oturana göre daha uzun süre ses çıkarabilir.' hipotezini sınayacak. Elinde bir sandalye ve bir kronometre var; gönüllü arkadaşları tek solukta kesintisiz 'sss' sesi çıkaracak.",
  p=[("Batuhan'ın uygulayacağı deneyin basamaklarını sırasıyla yazınız.",
      "1) Aynı kişi dik oturur, derin soluk alıp tek solukta 'sss' sesi çıkarır; süre ölçülür. 2) Kişi dinlenir. 3) Aynı kişi öne eğik oturup aynı işi yapar; süre ölçülür. 4) Ölçümler üçer kez ve birkaç kişiyle tekrarlanır. 5) Ortalama süreler karşılaştırılır.",
      5,
      'İki oturuşta da ölçüm 2, aynı kişiyle karşılaştırma 1, tekrar 1, ortalamaların karşılaştırılması 1 puandır.'),
     ('Deneyde sabit tutulması gereken iki koşulu yazınız.',
      'Örnek: Aynı kişi, aynı ses ve ses yüksekliği, ölçümden önce aynı dinlenme süresi, aynı sandalye.',
      2,
      'Her uygun koşul 1 puandır; oturuş biçimini yazan cevap puan almaz.'),
     ('Hipotez desteklenirse bu sonucun nedenini göğüs boşluğu ve diyaframla açıklayınız.',
      'Dik oturunca diyafram rahatça aşağı iner ve göğüs boşluğu daha çok genişler; akciğerlere daha çok hava dolar. Öne eğilince hareket alanı daralır, daha az hava alınır ve ses daha çabuk biter.',
      3,
      'Daha çok hava alındığını yazıp göğüs boşluğunun genişlemesine değinmeyen cevap 1 puan alır.')])

o(tip="model tasarımı",z="orta",
  k="Ayaz, performans görevi için atık malzemelerden bir solunum sistemi maketi yapacak. Elinde büyük bir pet şişe, halkalı spiral bir hortum parçası, iki pipet, üç balon, bir paket kabarcıklı ambalaj naylonu, bir eldiven ve bant bulunuyor.",
  p=[("Ayaz'ın soluk borusu, bronşlar ve akciğerler için hangi malzemeleri seçmesi uygun olur? Her seçimi bir gerekçeyle yazınız.",
      "Soluk borusu: halkalı spiral hortum (halkaları soluk borusunun kıkırdak halkaları gibidir, bükülse de kapanmaz). Bronşlar: iki pipet (soluk borusundan ayrılan iki ince boru gibidir). Akciğerler: iki balon (hava dolunca genişler, boşalınca küçülür).",4,
      "Üç eşleştirmeyi doğru yapıp gerekçe yazmayan öğrenciye 2 puan; iki eşleştirmeyi gerekçesiyle doğru yapan öğrenciye 3 puan verilir."),
     ("Alveolleri göstermek için hangi malzemeyi kullanabilir? Bu malzemenin alveollere benzeyen yönünü açıklayınız.",
      "Kabarcıklı ambalaj naylonu; çok sayıda küçük, içi hava dolu kabarcıktan oluşur. Alveoller de çok sayıda küçük hava kesesidir ve birlikte geniş bir yüzey oluşturur.",3,
      "Malzemeyi doğru seçip benzerliği açıklamayan öğrenciye 1 puan verilir."),
     ("Maketin soluk alıp vermeyi gösterebilmesi için diyaframı hangi malzemeyle nasıl temsil etmesi gerektiğini yazınız.",
      "Pet şişenin alt kısmı kesilip eldivenden kesilen lastik bu açıklığa gerilmeli ve bantla sabitlenmelidir; lastik aşağı çekilince balonlar şişer (soluk alma), yukarı itilince söner (soluk verme).",3,
      "Lastiği diyafram olarak seçip nasıl yerleştirileceğini ya da nasıl çalıştırılacağını yazmayan öğrenciye 1 puan verilir.")])

o(tip="yapı-görev",z="kolay",g="P45",
  k="Bir sağlık broşüründe burun boşluğunun kesiti çizilmiş ve üç yapı işaretlenmiştir.",
  p=[("Yıldız, üçgen ve daire ile gösterilen yapıların alınan hava üzerindeki etkilerini yazınız.",
      "Yıldız (kıllar): havadaki iri toz ve parçacıkları tutar. Üçgen (mukus tabakası): havayı nemlendirir, küçük toz ve mikropları yapıştırarak tutar. Daire (kılcal damarlar): içlerindeki sıcak kanla havayı ısıtır.",6,
      "Her doğru açıklanan yapı için 2 puan verilir; üçgen için yalnız 'tozları tutar' yazıp nemlendirmeden söz etmeyen öğrenciye o yapı için 1 puan verilir."),
     ("Çizimdeki yapılara dayanarak burundan soluk almanın ağızdan soluk almaktan neden daha sağlıklı olduğunu açıklayınız.",
      "Ağızda bu yapılar bulunmadığından ağızdan alınan hava süzülmeden, ısıtılmadan ve nemlendirilmeden soluk yollarına ulaşır; burundan alınan hava ise temizlenmiş, ısınmış ve nemlenmiş olarak akciğerlere gider.",4,
      "Burnun üç işlevinden yalnız birini gerekçe olarak yazan öğrenciye 2 puan; ikisini yazana 3 puan verilir.")])

o(tip='gözlem yorumlama',z='orta',g='P46',
  k='Akciğerdeki bir alveolün büyütülmüş çiziminde iki farklı gaz turuncu ve gri toplarla gösterilmiş; toplar ince alveol duvarından okların yönünde geçmektedir.',
  p=[('Turuncu ve gri toplar hangi gazları temsil eder? Gerekçenizi çizimdeki okların yönüyle açıklayınız.',
      'Turuncu toplar oksijendir; alveoldeki havadan kana geçmektedir. Gri toplar karbondioksittir; kandan alveoldeki havaya geçmekte ve verilen solukla dışarı atılacaktır.',
      4,
      'İki gazı doğru adlandırıp gerekçe yazmayan öğrenciye 2 puan; gazları ters adlandırıp yönleri doğru açıklayan öğrenciye 1 puan verilir.'),
     ('Alveol duvarının ince olmasının ve çevresinin kılcal damarlarla sarılı olmasının gaz değişimine etkisini açıklayınız.',
      'İnce duvar gazların geçmesi gereken yolu kısaltır, gazlar hızlı geçer. Kılcal damarlar kanı alveolün hemen yanına getirir; böylece oksijen kana, karbondioksit havaya kolayca geçer.',
      3,
      'İki özellikten yalnız birinin etkisini açıklayan öğrenciye 2 puan verilir.'),
     ('Koşu sırasında turuncu ve gri topların geçiş miktarındaki değişimi nedeniyle birlikte yazınız.',
      'İkisinin geçişi de artar. Koşuda kaslar daha çok oksijen kullanır ve daha çok karbondioksit üretir; soluk sayısı da artar, bu yüzden alveolde daha çok oksijen kana, daha çok karbondioksit havaya geçer.',
      3,
      'Artışı yalnız bir gaz için belirten ya da nedeni açıklamayan öğrenciye 1 puan verilir.')])

o(tip='görüş değerlendirme',z='zor',
  k='Fen bilimleri dersinde iki öğrenci soluk verme hakkında şunları söyledi:\nYasin: "Soluk verdiğimizde akciğerlerimizdeki havanın tamamı dışarı çıkar, akciğerlerimiz bomboş kalır."\nŞevval: "Soluk verdiğimiz havada hiç oksijen yoktur; aldığımız oksijenin hepsi kana geçer."',
  p=[("Yasin'in görüşünü değerlendiriniz; hatalıysa düzelterek yazınız.",
      'Yanlıştır. En çok soluk verildiğinde bile akciğerlerde bir miktar hava kalır; alveoller tamamen sönmez ve gaz değişimi soluk verme sırasında da sürer.',
      3,
      "'Yanlış' deyip akciğerlerde hava kaldığını belirtmeyen öğrenciye 1 puan verilir."),
     ("Şevval'in görüşünü değerlendiriniz; verilen havadaki oksijen hakkında bildiklerinizle açıklayınız.",
      'Yanlıştır. Alınan havadaki oksijenin yalnız bir kısmı kana geçer; verilen havada da yaklaşık %16 oksijen bulunur. Verilen havada oksijen azalmış, karbondioksit artmıştır.',
      4,
      "'Yanlış' deyip verilen havada oksijen bulunduğunu belirten ama oksijenin azaldığına ya da karbondioksitin arttığına değinmeyen öğrenciye 2 puan verilir."),
     ("Şevval'in kendi görüşünü sınamak için yapabileceği bir ölçümü ya da araştırabileceği bir bilgiyi yazınız.",
      'Soluk alınan ve verilen havadaki oksijen oranlarını gösteren güvenilir bir kaynağa (ders kitabı, bilimsel kaynak) bakmalı ya da oksijen ölçer gibi bir cihazla iki havadaki oksijen oranını ölçüp karşılaştırmalıdır.',
      3,
      "Yalnız 'araştırmalı' deyip neyi karşılaştıracağını belirtmeyen öğrenciye 1 puan verilir.")])

o(tip='veri yorumlama',z='orta',g='P47',
  k='Bir yetişkinin akciğerlerinde yaklaşık 300 milyon alveol bulunur. Bir bilim dergisinde bu alveollerin toplam yüzeyi, bazı yüzeylerle karşılaştırılarak sütun grafiğiyle gösterilmiştir.',
  p=[('Alveollerin toplam yüzeyinden küçük olan yüzeyleri ve alveol yüzeyinin insan derisinin kaç katı olduğunu yazınız.',
      'İnsan derisinden ve sınıf tabanından büyüktür (voleybol sahasından küçüktür). 70 / 2 = 35 katıdır.',
      3,
      'Karşılaştırmayı doğru yapıp katını hesaplamayan ya da yanlış hesaplayan öğrenciye 2 puan verilir.'),
     ('Akciğerlerin çok sayıda küçük alveolden oluşmasının gaz değişimi için önemini açıklayınız.',
      'Çok sayıda küçük alveol, akciğerlerin hacmi küçük olduğu hâlde çok geniş bir yüzey oluşturur. Yüzey genişledikçe aynı anda kandan havaya ve havadan kana geçen gaz miktarı artar; vücudun oksijen ihtiyacı karşılanır.',
      4,
      'Geniş yüzeyden söz edip bunun gaz geçişini artırdığına değinmeyen öğrenciye 2 puan verilir.'),
     ('Bir kişinin alveollerinin bir kısmı birleşip daha az sayıda büyük keseye dönüşürse gaz değişiminin nasıl etkileneceğini açıklayınız.',
      'Toplam yüzey küçülürdü; aynı sürede kana geçen oksijen ve havaya verilen karbondioksit azalırdı. Kişi daha çabuk yorulur, daha sık soluk almak zorunda kalırdı.',
      3,
      'Gaz değişiminin azalacağını yazıp yüzeyin küçülmesine değinmeyen öğrenciye 1 puan verilir.')])

o(tip='gözlem yorumlama',z='kolay',g='P48',
  k='Bir kulak burun boğaz hekiminin kamerasıyla yukarıdan gırtlağın içine bakıldığında ses tellerinin iki farklı görünümü kaydedilmiş ve çizilmiştir.',
  p=[('Hangi görünüm konuşma anına aittir? Çizimdeki ipucuyla açıklayınız.',
      '2. görünüm; ses telleri birbirine yaklaşmış ve kenarlarında titreşim çizgileri vardır. Konuşurken ses telleri yaklaşır ve aralarından geçen hava onları titreştirir.',
      3,
      'Görünümü doğru seçip ipucu yazmayan öğrenciye 1 puan verilir.'),
     ('1. görünümde ses telleri arasındaki açıklığın geniş olmasının solunum için önemini açıklayınız.',
      'Soluk alıp verirken hava ses tellerinin arasındaki açıklıktan geçerek soluk borusuna ve akciğerlere ulaşır; açıklığın geniş olması havanın rahatça geçmesini sağlar.',
      3,
      "Yalnız 'hava geçer' yazıp açıklığın genişliğinin önemine değinmeyen öğrenciye 1 puan verilir."),
     ('Ses tellerinin bulunduğu yapının adını yazınız ve bu yapının yutkunma sırasındaki görevini açıklayınız.',
      'Gırtlak. Yutkunma sırasında gırtlak kapağı kapanarak lokmanın soluk borusuna kaçmasını önler; lokma yemek borusuna yönelir.',
      4,
      "Yalnız 'gırtlak' adını yazan öğrenciye 2 puan; adı yazmadan kapağın görevini doğru açıklayan öğrenciye 2 puan verilir.")])

o(tip='varsayım',z='zor',
  k='Fen öğretmeni solunum sistemiyle ilgili iki varsayım kartı hazırladı.\n1. kart: Bir kişinin gırtlak kapağı yutkunurken kapanmıyor.\n2. kart: Bir kişinin diyaframı kasılamıyor, yalnız kaburgalar arasındaki kaslar çalışıyor.',
  p=[('1. karttaki kişi yemek yerken hangi sorunla karşılaşabilir? Nedenini açıklayınız.',
      'Lokma ya da sıvı soluk borusuna kaçabilir; kişi öksürür ve soluk alıp vermesi güçleşir. Çünkü yutkunurken soluk borusunun girişini kapatan gırtlak kapağı görevini yapamamaktadır.',
      4,
      'Sorunu doğru yazıp gırtlak kapağının görevine değinmeyen öğrenciye 2 puan verilir.'),
     ('2. karttaki kişide soluk alma nasıl etkilenir? Göğüs boşluğunun hacmindeki değişimi kullanarak açıklayınız.',
      'Soluk alma zayıflar; kaburgalar kalkıp göğüs boşluğunu biraz genişletse de diyafram aşağı inemediği için hacim yeterince artmaz, akciğerlere daha az hava dolar. Kişi daha sık ve yüzeysel soluk alır.',
      4,
      'Soluk almanın zayıflayacağını yazıp hacmin yeterince artmamasıyla ilişkilendirmeyen öğrenciye 2 puan verilir.'),
     ('Her karttaki durumun, solunum yolunun korunmasıyla mı yoksa soluk alıp verme hareketleriyle mi ilgili olduğunu yazınız.',
      '1. kart solunum yolunun korunmasıyla (lokmanın soluk yoluna kaçmasının önlenmesi), 2. kart soluk alıp verme hareketleriyle ilgilidir.',
      2,
      'Yalnız birini doğru eşleştiren öğrenciye 1 puan verilir.')])
