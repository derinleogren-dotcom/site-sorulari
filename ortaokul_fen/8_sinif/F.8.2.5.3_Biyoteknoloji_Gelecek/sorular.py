KOD="F.8.2.5.3"; AD="Gelecekteki genetik mühendisliği ve biyoteknoloji uygulamalarının neler olabileceği hakkında tahminde bulunur."
from ciz import *
# ---- ortak çizim yardımcıları (kartlar, zaman çizelgesi, dallanmış ağaç, akış, grafikler)
import textwrap as _tw, re as _re, matplotlib.ticker as _mt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon
def _s(t,n): return "\n".join("\n".join(_tw.wrap(p,n)) for p in t.split("\n"))
def vir(c):
    fn,gen=c
    def f(ax):
        fn(ax)
        if ax.axison: ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        for t in ax.texts:
            if _re.fullmatch(r"-?\d+\.\d+",t.get_text()): t.set_text(t.get_text().replace(".",","))
    return (f,gen)
def kartlar(liste,sutun=2,gen=None,n=30,renk=("#e3f2fd","#1565c0"),fs=9,baslik=""):
    """liste: (başlık, metin); kutular ızgara."""
    sat=(len(liste)+sutun-1)//sutun
    sar=[_s(m,n) for _,m in liste]; hmax=max(s.count("\n")+1 for s in sar)
    H=.55+hmax*.36
    def f(ax):
        for i,((b,_),m) in enumerate(zip(liste,sar)):
            r,c=divmod(i,sutun); x=c*(n*.13+.4); y=-r*(H+.35)
            w=n*.13
            ax.add_patch(FancyBboxPatch((x,y-H),w,H,boxstyle="round,pad=0.02,rounding_size=0.12",fc="white",ec=renk[1],lw=1.4))
            ax.add_patch(Rectangle((x,y-.42),w,.42,fc=renk[0],ec=renk[1],lw=1.2))
            ax.text(x+w/2,y-.21,b,ha="center",va="center",fontsize=fs+.5,weight="bold",color="#222")
            ax.text(x+.12,y-.55,m,ha="left",va="top",fontsize=fs,color="#222",linespacing=1.35)
        W=sutun*(n*.13+.4)-.4
        if baslik: ax.text(W/2,.35,baslik,ha="center",va="center",fontsize=fs+1,weight="bold")
        ax.set_xlim(-.1,W+.1); ax.set_ylim(-sat*(H+.35)+.2,.7 if baslik else .1); ax.set_aspect("equal"); ax.axis("off")
    W=sutun*(n*.13+.4); Hh=sat*(H+.35)+(.6 if baslik else 0)
    s=min(6/W,1.0) if gen is None else None
    return (f,gen or (min(6,W*.62),max(1.4,Hh*.62)))
def zaman(olaylar,gen=(6,2.0),n=11,fs=8.5,renk="#6a1b9a"):
    """olaylar: (üst yazı, alt yazı); yatay çizelge."""
    def f(ax):
        k=len(olaylar); ax.annotate("",(k-.35,0),(-.65,0),arrowprops=dict(arrowstyle="-|>",lw=2,color="#555"))
        for i,(u,a) in enumerate(olaylar):
            ax.plot(i,0,"o",ms=9,mfc=renk,mec="white",zorder=3)
            ax.text(i,.22,u,ha="center",va="bottom",fontsize=fs+.5,weight="bold")
            ax.text(i,-.25,_s(a,n),ha="center",va="top",fontsize=fs,bbox=dict(boxstyle="round,pad=.3",fc="#f3e5f5",ec=renk,lw=.8))
        ax.set_xlim(-.7,k-.3); ax.set_ylim(-1.75,.65); ax.axis("off")
    return (f,gen)
def agac(I,II,III,gen=(6,3.2),fs=8.5,n=22):
    """Tanılayıcı dallanmış ağaç: I -> (D) II, (Y) III -> çıkışlar 1-4."""
    def f(ax):
        def kutu(x,y,t,c="#fff8e1",e="#f9a825"):
            ax.text(x,y,_s(t,n),ha="center",va="center",fontsize=fs,bbox=dict(boxstyle="round,pad=.35",fc=c,ec=e,lw=1.2))
        kutu(0,0,I); kutu(3.6,1.25,II); kutu(3.6,-1.25,III)
        for yy,et in ((1.25,"D"),(-1.25,"Y")):
            ax.annotate("",(2.25,yy),(1.4,0),arrowprops=dict(arrowstyle="-|>",lw=1.3,color="#555"))
            ax.text(1.65,yy*.45,et,fontsize=fs+1,weight="bold",color="#c62828" if et=="Y" else "#2e7d32")
        no=1
        for yy in (1.25,-1.25):
            for d,et in ((.55,"D"),(-.55,"Y")):
                ax.annotate("",(5.95,yy+d),(4.95,yy),arrowprops=dict(arrowstyle="-|>",lw=1.3,color="#555"))
                ax.text(5.3,yy+d*.8,et,fontsize=fs,weight="bold",color="#c62828" if et=="Y" else "#2e7d32")
                ax.text(6.05,yy+d,f"{no}. çıkış",va="center",fontsize=fs+.5,weight="bold"); no+=1
        ax.set_xlim(-1.6,7.5); ax.set_ylim(-2.1,2.1); ax.axis("off")
    return (f,gen)
def akis2(adim,gen=None,n=14,fs=8.5,renk="#e8f5e9",ec="#2e7d32",dikey=False):
    k=len(adim)
    def f(ax):
        for i,a in enumerate(adim):
            x,y=(0,-i*1.25) if dikey else (i*2.3,0)
            ax.text(x,y,_s(a,n),ha="center",va="center",fontsize=fs,bbox=dict(boxstyle="round,pad=.4",fc=renk if a!="?" else "#fff9c4",ec=ec,lw=1.2))
            if i<k-1:
                if dikey: ax.annotate("",(0,y-.8),(0,y-.45),arrowprops=dict(arrowstyle="-|>",lw=1.5))
                else: ax.annotate("",(x+1.5,0),(x+.82,0),arrowprops=dict(arrowstyle="-|>",lw=1.5))
        if dikey: ax.set_xlim(-1.4,1.4); ax.set_ylim(-(k-1)*1.25-.6,.6)
        else: ax.set_xlim(-1.1,(k-1)*2.3+1.1); ax.set_ylim(-.9,.9)
        ax.axis("off")
    return (f,gen or ((2.8,1.1*k) if dikey else (min(6,1.45*k),1.6)))
def cizgiG(x,ys,etik,xl,yl,ylim=None,stil=("-o","-s","-^","-d"),gen=(5.2,3),baslik="",xt=None,deger=(),deger_alt=False):
    def f(ax):
        for j,(y,e,s_) in enumerate(zip(ys,etik,stil)):
            ax.plot(x,y,s_,label=e,lw=1.8,ms=5)
            if j in deger:
                for a,b in zip(x,y): ax.annotate(f"{b:g}".replace(".",","),(a,b),textcoords="offset points",xytext=(0,-14 if deger_alt else 6),ha="center",fontsize=8.5)
        ax.set_xticks(xt if xt is not None else x); ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.35)
        if ylim: ax.set_ylim(*ylim)
        if len(ys)>1 or etik[0]: ax.legend(fontsize=8.5)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
    return vir((f,gen))
def cubukG(ad,de,yl,renk="#4a90d9",ylim=None,gen=(5,3),baslik="",xl="",deger=True,yatay=False):
    def f(ax):
        if yatay:
            ax.barh(ad,de,color=renk,ec="k"); ax.set_xlabel(yl,fontsize=9.5); ax.invert_yaxis()
            if deger:
                for i,v in enumerate(de): ax.text(v+max(de)*.02,i,f"{v:g}".replace(".",","),va="center",fontsize=9)
            if ylim: ax.set_xlim(*ylim)
        else:
            ax.bar(ad,de,color=renk,ec="k"); ax.set_ylabel(yl,fontsize=9.5)
            if deger:
                for i,v in enumerate(de): ax.text(i,v+max(de)*.02,f"{v:g}".replace(".",","),ha="center",fontsize=9)
            if ylim: ax.set_ylim(*ylim)
            if xl: ax.set_xlabel(xl,fontsize=9.5)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
    return vir((f,gen)) if not yatay else (f,gen)
def cift_cubukG(kat,seriler,etik,yl,renk=("#64b5f6","#ffb74d","#81c784"),ylim=None,gen=(5.4,3),baslik="",xl=""):
    import numpy as _np
    def f(ax):
        x=_np.arange(len(kat)); k=len(seriler); w=.8/k
        for j,(s_,e) in enumerate(zip(seriler,etik)):
            ax.bar(x-.4+w/2+j*w,s_,w,color=renk[j],ec="k",label=e)
            for i,v in enumerate(s_): ax.text(i-.4+w/2+j*w,v+max(map(max,seriler))*.02,f"{v:g}".replace(".",","),ha="center",fontsize=8)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9); ax.set_ylabel(yl,fontsize=9.5); ax.legend(fontsize=8.5,ncol=k,loc="upper center",frameon=False)
        if xl: ax.set_xlabel(xl,fontsize=9.5)
        ax.set_ylim(*(ylim or (0,max(map(max,seriler))*1.3)))
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False)
    return vir((f,gen))
def tabloG(baslik,satir,gen=(5.6,2.2),fs=9.5,n=None,genis=None):
    """Tablo; n verilirse hücre yazıları n karakterde satır kaydırılır, satır yükseklikleri satır sayısına göre ayarlanır."""
    B=[_s(str(b),n or 18) for b in baslik]; R=[[_s(str(c),n) if n else str(c) for c in r] for r in satir]
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=R,colLabels=B,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs)
        if genis:
            for (i,j),c in t.get_celld().items(): c.set_width(genis[j])
        else: t.auto_set_column_width(list(range(len(B))))
        sat=[max(x.count("\n")+1 for x in B)]+[max(x.count("\n")+1 for x in r) for r in R]
        top=sum(sat)+.6*len(sat)
        for (i,j),c in t.get_celld().items():
            c.set_height(.96*(sat[i]+.6)/top)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)

# ===================== TEST =====================
# 1
CIZ["P01"]=tabloG(["Kap","Plastik (g)","Kaba eklenen","Sıcaklık (°C)","Süre (gün)"],
 [["1","50","yalnız su","30","60"],["2","50","su + bakteri","30","60"],["3","50","su + bakteri","30","60"]],gen=(5.8,1.8))
q("deney_tasarimi","tablolu","kolay",
"Bir üniversitede staj yapan Elif, çöplük toprağından ayrılan bir bakterinin plastik poşet parçalarını parçalayıp parçalayamadığını araştırıyor. Elif'in deney planı tabloda verilmiştir; 2 ve 3. kaplar sonucun tekrarlanabilirliğini görmek için aynı hazırlanmıştır.\n\n**Elif'in planındaki 1. kabın deneydeki görevi aşağıdakilerden hangisidir?**",
["Bakteri olmadığında plastiğin azalıp azalmadığını göstererek karşılaştırma yapılmasını sağlamak",
 "Sıcaklığın plastiğin parçalanmasını nasıl etkilediğini göstermek",
 "Bakterinin suda hangi hızla çoğaldığını ölçmek",
 "Deneyde kullanılan plastiğin toplam miktarını artırmak"],
[None,"Tablodaki üç kabın sıcaklığı da 30 °C'tir; sıcaklık değiştirilmediği için onun etkisi incelenemez.",
 "1. kaba hiç bakteri eklenmemiştir; bu kapta bakteri çoğalması ölçülemez.",
 "Her kaptaki plastik ayrı ayrı izlenir; 1. kap toplam miktarı artırmak için değil kıyaslama için vardır."],
"Tabloya göre üç kapta plastik miktarı, sıcaklık ve süre aynıdır; 1. kabı diğerlerinden ayıran tek fark bakteri eklenmemiş olmasıdır. Bu kap kontrol grubudur: 60 gün sonra 2 ve 3. kaplarda plastik azalır, 1. kapta azalmazsa azalma bakteriye bağlanabilir. Sıcaklık seçeneği en güçlü çeldiricidir; ancak tabloda sıcaklık bütün kaplarda 30 °C olduğu için bu düzenek onun etkisini göstermez.","P01")
# 2
CIZ["P02"]=cizgiG([0,20,40,60],[[50,50,49,49],[50,44,37,30]],["Bakterisiz kap","Bakterili kap"],"Geçen süre (gün)","Kalan plastik (g)",ylim=(0,55))
q("deney_yorumlama","grafikli","orta",
"Bir geri dönüşüm firmasının laboratuvarında, plastik parçalayan bir bakterinin etkisi 60 gün boyunca izleniyor. İki kaba 50'şer gram plastik konuyor, yalnızca birine bakteri ekleniyor ve kalan plastik miktarı düzenli aralıklarla tartılıyor.\n\n**Grafikteki sonuçlarla en iyi desteklenen tahmin hangisidir?**",
["Bu bakteri ileride plastik atıkları azaltmada kullanılabilir; ancak yöntemin hızlandırılması gerekir.",
 "Bu bakteri sayesinde plastik atık sorunu birkaç ay içinde bütünüyle ortadan kalkacaktır.",
 "Bu bakteri plastiği parçalayamaz; çünkü 60 gün sonunda kapta hâlâ plastik bulunmaktadır.",
 "Bakterisiz kaptaki plastik de aynı hızla azaldığı için azalma bakteriye bağlanamaz."],
[None,"60 günde 50 g plastiğin yalnız 20 g'ı azalmıştır; \"birkaç ayda bütünüyle\" demek verilerin ötesine geçen aşırı genellemedir.",
 "Bakterili kapta plastik 50 g'dan 30 g'a inmiştir; plastiğin bitmemesi parçalanmanın olmadığını göstermez.",
 "Grafikte bakterisiz kaptaki plastik 50 g'dan yalnızca 49 g'a inmiştir; iki çizgi aynı hızla azalmamaktadır."],
"Grafikte bakterili kaptaki plastik 60 günde 50 g'dan 30 g'a inmiş, bakterisiz kapta ise neredeyse değişmemiştir (49 g). Bu fark bakterinin plastiği parçaladığını gösterir; ama hız düşüktür, bu yüzden en makul tahmin yöntemin geliştirilerek kullanılabileceğidir. B seçeneği konuya uygun görünse de bilimsel tahmin verinin izin verdiği ölçüde yapılır; \"bütünüyle ortadan kalkacak\" ifadesi bu verilerle desteklenmez.","P02")
# 3
CIZ["P03"]=cift_cubukG(["5 °C","15 °C","25 °C"],[[10,35,70],[66,68,70]],["X bakterisi","Y bakterisi"],"7 günde parçalanan petrol (%)",xl="Deniz suyunun sıcaklığı",ylim=(0,95))
q("hipotez_sinama","grafikli","zor",
"Kuzey denizlerinde yaşanan petrol sızıntıları için çözüm arayan bir araştırma ekibi şu hipotezi kuruyor: \"Bu bakteri soğuk deniz suyunda da ılık deniz suyundaki kadar petrol parçalar.\" Ekip, X bakterisi ile genleri değiştirilmiş Y bakterisini aynı miktarda petrol içeren deniz suyu örneklerinde deniyor.\n\n**Grafikteki sonuçlar hipotezi hangi bakteri için destekler?**",
["Yalnız Y bakterisi için","Yalnız X bakterisi için","Hem X hem Y bakterisi için","Hiçbir bakteri için"],
[None,"X bakterisi 5 °C'ta petrolün yalnızca %10'unu, 25 °C'ta %70'ini parçalamıştır; soğukta etkisi çok düşer.",
 "Y için hipotez desteklenir ama X için desteklenmez; ikisini birlikte seçmek X'in soğuktaki düşüşünü gözden kaçırmaktır.",
 "Y bakterisinin üç sıcaklıktaki değerleri (%66, %68, %70) birbirine çok yakındır; Y için hipotez desteklenir."],
"Hipotezi sınamak için her bakterinin soğuk (5 °C) ve ılık (25 °C) sudaki değerleri karşılaştırılır. Grafikte Y bakterisi 5 °C'ta %66, 25 °C'ta %70 petrol parçalamıştır; değerler hemen hemen aynıdır. X bakterisi ise 5 °C'ta %10'a düşmüştür. Bu nedenle hipotez yalnız Y için desteklenir; \"her ikisi\" seçeneği, 25 °C'taki eşit görünen değerlere bakıp soğuk sudaki farkı atlayan öğrencinin seçimidir.","P03")
# 4
GEM["P04"]=("""Two panels side by side, the same flat farm field on a very hot, dry summer day, side view at eye level, cracked dry brown soil visible in a cut-away strip at the bottom of each panel. Panel 1: a plot of wheat plants of variety one: the plants are short, wilted, bent over, with dry yellow-brown leaves and small, thin, mostly empty ears; many bare spots of soil between plants. Panel 2: a plot of wheat plants of variety two in the identical dry cracked soil: the plants stand upright, leaves still green, ears full and golden, plants dense with no bare spots. Same sun, same sky, same irrigation pipe lying unused and dry at the edge of both plots. No people, no text, no numbers.""",["1. çeşit","2. çeşit"])
q("neden_sonuc","görselli","kolay",
"Konya'daki bir tarım araştırma istasyonunda iki buğday çeşidi, sulama yapılmadan aynı kurak yaz koşullarında yetiştiriliyor. Çeşitlerden birinin genlerine kuraklığa dayanıklılık kazandıran bir gen aktarılmıştır. Yaz sonunda deneme tarlaları çizimdeki gibi görünüyor.\n\n**Çizimdeki gözleme göre hangi çeşide gen aktarıldığı ve bu çeşidin gelecekte neden önem kazanabileceği hangi seçenekte doğru verilmiştir?**",
["2. çeşit; kuraklığın arttığı bölgelerde az suyla ürün alınmasını sağlayabilir.",
 "1. çeşit; kuraklıkta kuruduğu için tarlada daha az yer kaplar.",
 "2. çeşit; hiç sulama gerektirmediği için barajlara gerek kalmayacaktır.",
 "1. çeşit; ürünü az olduğu için hasadı daha kolay olacaktır."],
[None,"Çizimde 1. çeşit solmuş ve başakları boştur; kurakta dayanıklı olan bu çeşit değildir.",
 "Çeşit doğru seçilmiş, gerekçe abartılmıştır: tek bir kurak yaz gözlemi, hiç suya gerek kalmayacağını göstermez.",
 "Az ürün bir yarar değil sorundur; gen aktarmanın amacı ürünü korumaktır."],
"Çizimde iki çeşit aynı kurak toprakta yetişmiştir; 1. çeşit solmuş ve başakları boş kalmışken 2. çeşit dik ve dolu başaklıdır. Kuraklığa dayanıklılık geni 2. çeşide aktarılmıştır. İklim değişikliğiyle kurak bölgelerin artabileceği düşünülürse bu çeşidin önemi artabilir. C seçeneği doğru çeşidi seçse de \"barajlara gerek kalmayacak\" gibi verinin desteklemediği kesin bir yargı içerir.","P04")
# 5
CIZ["P05"]=kartlar([("1. Çalışma","Ateş böceğinden alınan gen tütün bitkisine aktarıldı; bitki karanlıkta zayıf bir ışık yaydı."),
 ("2. Çalışma","Örümceğin ipek geni bakteriye aktarıldı; bakteriler az miktarda ipek proteini üretti."),
 ("3. Çalışma","Genleri düzenlenen domuzun böbreği bir maymunda aylarca çalıştı."),
 ("4. Çalışma","Yanan ormandan toplanan tohumlar laboratuvarda doku kültürüyle çoğaltıldı.")],n=29)
q("olumsuz_kok","görselli","kolay",
"Bilim şenliğinde \"Biyoteknoloji 2050\" köşesini hazırlayan Eylül, bugün yapılan dört çalışmayı panoya asıyor. Ziyaretçiler, bu çalışmaların sonuçlarından yararlanarak geleceğe ilişkin birer tahmin yazıyor.\n\n**Ziyaretçilerin tahminlerinden hangisinin dayanağı panodaki çalışmalar arasında <u>yoktur</u>?**",
["Mısır bitkisinin ileride deniz suyuyla sulanabilmesi","İleride hafif ve sağlam ipliklerin tanklarda üretilebilmesi","Süs bitkilerinin ileride geceleri hafifçe ışık verebilmesi","Hayvan organlarının ileride hastalara nakledilebilmesi"],
[None,"2. çalışmada bakteriler ipek proteini üretmiştir; bakteriler tanklarda çoğaltılabildiği için tahminin dayanağı vardır.",
 "1. çalışmada gen aktarılan tütün bitkisi ışık yaymıştır; aynı yol süs bitkileri için de düşünülebilir.",
 "3. çalışmada domuz böbreği başka bir canlıda aylarca çalışmıştır; bu sonuç tahmine dayanak olur."],
"Bilimsel tahmin, bugünkü araştırma sonuçlarına dayanmalıdır. Panodaki ışık yayan bitki, ipek üreten bakteri ve başka canlıda çalışan böbrek üç tahmine dayanak oluşturur. Tuzlu suya dayanıklılıkla ilgili bir çalışma ise panoda yoktur; bu tahmin için başka araştırma verilerine gerek vardır. 4. çalışma tohum çoğaltmayla ilgilidir, deniz suyuyla sulamayı desteklemez.","P05",
kurgu="KG18",islev="Öğrenci bugün yapılan çalışmaların sonuçlarını yalnız görselden alır.")
# 6
GEM["P06"]=("""One scene in a modern, bright hospital research laboratory, three-quarter view. In the centre stands a desktop 3D bioprinter: a transparent box-shaped machine with a single thin nozzle above a small round glass dish. Inside the dish a small, soft, pale-pink half-printed kidney-shaped tissue piece is being built up layer by layer; the nozzle is touching the top layer. On the bench to the left: a rack of small tubes with pale-pink liquid (cells) and a closed incubator with a glass door containing several more glass dishes with small pink tissue pieces. On the right a female scientist in a white lab coat, safety glasses and blue gloves watches a computer screen showing only a simple grey 3D outline of a kidney shape (no writing). No text, no letters, no numbers anywhere.""",[])
q("karar_tercih","görselli","orta",
"Bir sağlık bakanlığı raporunda, organ nakli bekleyen hasta sayısının bağışlanan organ sayısından çok fazla olduğu belirtiliyor. Rapor ekinde, bir araştırma hastanesinin laboratuvarında yürütülen çalışmanın çizimi yer alıyor.\n\n**Çizimdeki çalışmaya dayanarak yapılabilecek en uygun tahmin hangisidir?**",
["İleride hastanın kendi hücrelerinden yazıcıyla organ dokuları üretilip nakil bekleme süresi kısaltılabilir.",
 "Yakın gelecekte organ bağışına hiç gerek kalmayacak, bütün hastalar aynı gün organ alacaktır.",
 "Bu yöntemle üretilen organlar, vücudun bütün organlarının yerini tutacak yapay robotlara dönüşecektir.",
 "Bu çalışma, organ nakli bekleyen hasta sayısının gelecekte artacağını gösterir."],
[None,"Çizimde yalnızca küçük, yarım kalmış bir doku parçası üretilmektedir; \"hiç gerek kalmayacak\" kesin ve abartılı bir yargıdır.",
 "Çizimde canlı hücrelerle doku üretilmektedir; robot ya da yapay makine organı söz konusu değildir.",
 "Çalışma bekleyen hasta sayısı hakkında veri vermez; amacı organ eksikliğine çözüm aramaktır."],
"Çizimde hücre içeren tüplerden alınan malzemeyle yazıcının küçük bir böbrek dokusunu katman katman ürettiği görülür. Bu, bugün sürmekte olan bir çalışmadır ve organ eksikliği sorununa ileride çözüm olabileceği tahminini destekler. B seçeneği doğru yönde ama aşırıdır: henüz küçük doku parçaları üretilirken bağışa hiç gerek kalmayacağını söylemek verinin ötesine geçer.","P06")
# 7
CIZ["P07"]=akis2(["Gen belirlenir","Gen bitkiye aktarılır","Laboratuvar denemesi","Sera denemesi","Tarla denemesi"],n=12)
q("surec_siralama","görselli","kolay",
"Tarım bakanlığına bağlı bir enstitü, zararlı böceklere dayanıklı yeni bir domates çeşidi geliştirmek için şemadaki aşamaları izliyor. Bir gazeteci, çeşidin henüz sera denemesi aşamasında olduğunu öğreniyor.\n\n**Şemaya göre gazetecinin haberine yazabileceği en uygun cümle hangisidir?**",
["Çeşidin tarla koşullarında nasıl sonuç vereceği henüz bilinmemektedir.",
 "Çeşit bütün denemelerden geçmiş ve çiftçilere dağıtılmaya hazırdır.",
 "Dayanıklılık geninin hangisi olduğu henüz belirlenmemiştir.",
 "Gen henüz bitkiye aktarılmamıştır; çalışma laboratuvarda sürmektedir."],
[None,"Sera denemesinden sonra tarla denemesi gelir; çeşit bütün denemelerden geçmemiştir.",
 "Gen belirleme şemadaki ilk aşamadır; sera aşamasına gelinmişse bu aşama çoktan tamamlanmıştır.",
 "Gen aktarma ve laboratuvar denemesi sera denemesinden önce gelir; bu aşamalar geride kalmıştır."],
"Şemada aşamalar gen belirleme, gen aktarma, laboratuvar, sera ve tarla denemesi sırasıyla ilerler. Çeşit sera denemesindeyse ondan önceki üç aşama tamamlanmış, tarla denemesi ise henüz yapılmamıştır. Bu yüzden tarlada nasıl sonuç vereceği bilinmemektedir. B seçeneği çalışmayı bitmiş sanan, gelecekteki bir uygulamayı bugünkü gerçek gibi sunan bir yanılgıdır.","P07")
# 8
q("gorus_degerlendirme","bağlam","orta",
"Fen dersinde \"Gelecekte nesli tükenmekte olan hayvanlar biyoteknolojiyle korunabilir mi?\" sorusu tartışılıyor.\nKerem: \"Klonlama çalışmaları sürdüğüne göre ileride bazı türlerin birey sayısını artırmak için kullanılabilir.\"\nZeynep: \"Klonlanan bireyler birbirinin genetik kopyası olacağı için türün genetik çeşitliliği artmaz; bu yöntem tek başına yeterli olmayabilir.\"\nArda: \"Klonlama sayesinde gelecekte hiçbir türün nesli tükenmeyecek.\"\n\n**Öğrencilerden hangilerinin görüşü bilimsel bir tahmin ya da değerlendirmeyle uyumludur?**",
["Kerem ve Zeynep","Yalnız Kerem","Zeynep ve Arda","Kerem ve Arda"],
[None,"Zeynep'in görüşü de bilgiye dayanır: klonlar aynı genlere sahip olduğu için çeşitlilik artmaz; bu önemli bir sınırlılıktır.",
 "Arda'nın görüşü kesin ve aşırı genellemedir; yaşam alanı kaybı gibi nedenler klonlamayla çözülemez.",
 "Arda'nın \"hiçbir türün nesli tükenmeyecek\" yargısı bilimsel tahminin ölçülü dilinden uzaktır."],
"Kerem, bugün süren klonlama çalışmalarından yola çıkıp \"kullanılabilir\" diyerek ölçülü bir tahmin yapar. Zeynep, klonların genetik olarak aynı olmasından hareketle yöntemin sınırını doğru biçimde belirtir. Arda ise bir yöntemin bütün türleri kurtaracağını kesin dille söyler; türlerin yok olmasının yaşam alanı kaybı gibi başka nedenleri de olduğu için bu yargı bilimsel değildir.")
# 9
CIZ["P09"]=cizgiG([2000,2005,2010,2015,2020],[[2,6,14,30,62],[1,1,2,2,3]],["Gen tedavisi klinik denemesi (sayı)","Onaylanan gen tedavisi ilacı (sayı)"],"Yıl","Sayı (temsilî)",ylim=(-7,72),gen=(5.4,3.1),deger=(1,),deger_alt=True)
q("grafik_yorumlama","grafikli","orta",
"Bir bilim dergisi, bir ülkede kalıtsal hastalıklar için başlatılan gen tedavisi denemeleriyle onaylanıp hastalara sunulan gen tedavisi ilaçlarının yıllara göre sayılarını temsilî verilerle grafikte gösteriyor.\n\n**Grafikteki eğilim sürerse yapılabilecek en uygun tahmin hangisidir?**",
["Önümüzdeki yıllarda onaylanan gen tedavisi ilacı sayısı artabilir; ancak denemelerin çoğu kısa sürede ilaca dönüşmeyebilir.",
 "Denemelerin hepsi birkaç yıl içinde ilaca dönüşecek ve kalıtsal hastalıklar ortadan kalkacaktır.",
 "Onaylanan ilaç sayısı az olduğu için gen tedavisi çalışmaları gelecekte sona erecektir.",
 "Deneme sayısı arttıkça onaylanan ilaç sayısı aynı hızla artacaktır."],
[None,"2020'de 62 denemeye karşılık 3 onaylı ilaç vardır; denemelerin hepsinin kısa sürede ilaca dönüşeceğini gösteren bir veri yoktur.",
 "Deneme sayısı hızla artmaktadır; çalışmaların sona ereceğini gösteren bir eğilim yoktur.",
 "İki çizginin artış hızları çok farklıdır; ilaç sayısı 20 yılda yalnızca 1'den 3'e çıkmıştır."],
"Grafikte deneme sayısı 2000'de 2 iken 2020'de 62'ye çıkmıştır; onaylanan ilaç sayısı ise yavaşça 1'den 3'e yükselmiştir. Çok sayıda deneme sürdüğü için onaylı ilaç sayısının artması beklenebilir, ama denemelerin yalnızca küçük bir bölümü ilaca dönüşmüştür. D seçeneği iki çizginin aynı hızla değiştiğini sanan öğrencinin seçimidir; grafikteki eğimler bunu desteklemez.","P09")
# 10
GEM["P10"]=("""Two panels side by side, each showing a glass beaker of the same size filled with the same murky light-brown polluted river water containing several small floating dark oil droplets and greyish particles, on a white laboratory bench. Panel 1 (labelled later as the first beaker): nothing added; after two weeks the water is still murky brown with many dark droplets and particles. Panel 2: a small mesh bag containing tiny green aquatic plants (duckweed-like) floats on top; after the same two weeks the water is clearly much clearer and pale, with only a few dark droplets left, and some of the small plants have dark spots inside their leaves showing absorbed pollutants. No people, no text, no numbers.""",["1. beher (bitki yok)","2. beher (bitki var)"])
q("deney_yorumlama","görselli","kolay",
"Bir çevre mühendisliği öğrencisi, kirli dere suyunu temizleyebilen bitkiler üzerine çalışıyor. Aynı kirli sudan iki behere koyuyor, yalnızca birine geliştirdiği küçük su bitkilerini ekliyor ve iki hafta sonra beherleri çizimdeki gibi gözlüyor.\n\n**Çizimdeki gözleme göre bu çalışma hangi tahmini destekler?**",
["Bu tür bitkiler ileride kirlenmiş suların temizlenmesine yardımcı olabilir.",
 "Bu bitkiler ileride içme suyu üretmek için tek başına yeterli olacaktır.",
 "Kirli suya bitki eklemek suyu daha da kirletir.",
 "Su kendiliğinden temizlendiği için bitkilere gerek yoktur."],
[None,"Beher suyu daha berrak görünse de içilebilir olduğunu gösteren bir ölçüm yoktur; tahmin verinin ötesine geçer.",
 "Çizimde bitkili beherdeki su daha berraktır; bitkiler kirliliği artırmamıştır.",
 "Bitkisiz beherde su iki hafta sonra da bulanık kalmıştır; kendiliğinden temizlenme görülmemiştir."],
"Çizimde bitki eklenmeyen beher iki hafta sonra da bulanık ve yağ damlalı kalmıştır; bitkili beherdeki su ise belirgin biçimde berraklaşmıştır ve bitkilerin yapraklarında kirleticilerin biriktiği koyu lekeler görülür. Bu karşılaştırma bitkilerin suyu temizlemeye yardım ettiğini gösterir. B seçeneği doğru yönde ama aşırıdır; suyun içilebilirliği ayrıca ölçülmeden bu sonuca varılamaz.","P10")
# 11
q("model_benzetme","bağlam","kolay",
"Fen öğretmeni Selin Hanım, bilimsel tahmini telefondaki yol tarifi uygulamasına benzetiyor: \"Uygulama, o anki trafik bilgisine bakarak varış süresini tahmin eder. Yolda bir kaza olduğu bilgisi gelince tahmini hemen değiştirir.\"\n\n**Bu benzetme bilimsel tahminin hangi iki özelliğini en iyi anlatır?**",
["Verilere dayanması ve yeni bilgilerle güncellenebilmesi",
 "Kesin sonuç bildirmesi ve hiç değişmemesi",
 "Kişisel isteklere dayanması ve herkesçe kabul edilmesi",
 "Yalnızca geçmişi anlatması ve geleceğe yönelik olmaması"],
[None,"Uygulama yeni bilgi gelince süreyi değiştirmektedir; benzetme tahminin değişmez olduğunu değil, değişebildiğini anlatır.",
 "Uygulama tahmini isteğe göre değil trafik verisine göre yapar.",
 "Varış süresi geleceğe yönelik bir tahmindir; benzetme geçmişi anlatmaz."],
"Benzetmede uygulama varış süresini o anki trafik verisine dayanarak hesaplar ve kaza bilgisi gelince tahmini değiştirir. Bilimsel tahmin de bugünkü araştırma verilerine dayanır; yeni bulgular elde edildikçe güncellenir. B seçeneği, tahmini kesin bir bilgi sanan yaygın yanılgıyı yansıtır; benzetmedeki uygulamanın süreyi değiştirmesi bunun tersini gösterir.")
# 12
CIZ["P12"]=tabloG(["Uygulama","Bugünkü aşama","Beklenen yarar"],
 [["Laboratuvarda et üretimi","Küçük ölçekli denemeler","Hayvancılığın çevre etkisini azaltma"],
  ["Algden biyoyakıt","Birkaç deneme tesisi","Fosil yakıt kullanımını azaltma"],
  ["Mısır nişastasından biyoplastik","Bazı ambalajlarda kullanılıyor","Plastik kirliliğini azaltma"]],gen=(6,2.4),fs=9,n=20)
q("karsilastirma","tablolu","orta",
"Çevre kulübü, bülteninde gelecekte yaygınlaşabilecek üç biyoteknoloji uygulamasını tanıtmak için bir çizelge hazırlıyor. Kulüp üyeleri, çizelgenin altına yazılacak tahmin cümlesini seçecektir.\n\n**Çizelgedeki bilgilerle uyumlu olan tahmin cümlesi hangisidir?**",
["Plastik kirliliğini azaltmaya yönelik uygulama ötekilerden önce yaygınlaşabilir.",
 "Fosil yakıt kullanımını azaltmaya yönelik uygulama ötekilerden önce yaygınlaşabilir.",
 "Laboratuvarda et üretimi ileride plastik kirliliğini azaltmaya katkı sağlayabilir.",
 "Üç uygulama da aynı aşamada olduğu için aynı yıllarda yaygınlaşabilir."],
[None,"Bu yarar algden biyoyakıtın karşısındadır; o ise yalnız birkaç deneme tesisinde üretilmektedir, kullanıma daha uzaktır.",
 "Laboratuvarda et için beklenen yarar hayvancılığın çevre etkisini azaltmaktır; satırlar karıştırılmıştır.",
 "Çizelgede uygulamaların bugünkü aşamaları farklıdır; yalnız biyoplastik bazı ambalajlarda kullanılmaktadır."],
"Önce \"Bugünkü aşama\" sütunundan kullanıma en yakın uygulama bulunur: mısır nişastasından biyoplastik bazı ambalajlarda şimdiden kullanılmaktadır, ötekiler deneme aşamasındadır. Ardından bu uygulamanın yararına bakılır: plastik kirliliğini azaltmak. Bu nedenle bu uygulamanın daha önce yaygınlaşacağı tahmin edilebilir. B seçeneği yararı doğru uygulamayla eşleştirir ama aşama sütununu dikkate almaz.","P12",
kurgu="KG15",islev="Öğrenci uygulamaların aşaması ve yararı bilgisini yalnız görselden alır.")
# 13
CIZ["P13"]=tabloG(["Koşul","Türkiye'de bir tarla","Mars'ta planlanan sera"],
 [["Ortalama sıcaklık (°C)","20","5"],["Bitki başına günlük su (L)","2","0,5"],["Işık miktarı (tarla = 100)","100","45"],["Toprağın tuzluluğu","düşük","yüksek"]],gen=(5.8,2.1))
q("varsayim","tablolu","orta",
"Bir uzay ajansı, gelecekte Mars'ta kurulacak bir serada besin yetiştirmeyi planlıyor. Mühendisler seradaki koşulları Türkiye'deki bir tarlayla karşılaştıran bir çizelge hazırlıyor.\n\n**Seraya uygun bir bitki genetik mühendisliğiyle geliştirilecek olsaydı bu bitkiye kazandırılması gereken özellikler hangi seçenekte birlikte verilmiştir?**",
["Soğuğa, az suya ve tuzlu toprağa dayanıklılık; az ışıkta büyüyebilme",
 "Sıcağa dayanıklılık; çok su isteme; tuzsuz toprakta büyüyebilme",
 "Soğuğa dayanıklılık; çok ışık isteme; tuzlu toprağa dayanıksızlık",
 "Az suya dayanıklılık; yüksek sıcaklık isteme; az ışıkta büyüyebilme"],
[None,"Seranın sıcaklığı tarladan düşüktür ve su azdır; sıcağa dayanıklılık ve çok su isteme seraya uymaz.",
 "Serada ışık tarlanın yarısından azdır ve toprak tuzludur; çok ışık isteyen, tuza dayanıksız bitki gelişemez.",
 "Seranın ortalama sıcaklığı 5 °C'tur; yüksek sıcaklık isteyen bitki bu ortamda büyüyemez."],
"Çizelgeye göre serada sıcaklık 5 °C, su bitki başına 0,5 L, ışık tarladakinin %45'i ve toprak tuzludur. Bu dört koşulun hepsine uyum sağlayacak bitki soğuğa, az suya ve tuza dayanıklı olmalı, az ışıkta da büyüyebilmelidir. D seçeneği iki koşulu doğru karşılar ama sıcaklık satırını ters okuduğu için hatalıdır.","P13")
# 14
CIZ["P14"]=tabloG(["Adım","Nehir'in yazdıkları"],
 [["1","Maliyet 2015'te 90, 2018'de 60, 2021'de 45 TL'dir."],
  ["2","Maliyet her üç yılda 30 TL azalmıştır."],
  ["3","Azalma böyle sürerse maliyet 2024'te 15 TL olabilir."],
  ["4","Yeni veriler gelince bu tahmin değiştirilebilir."]],gen=(6,2.2),fs=9)
q("hata_bulma","tablolu","orta",
"Nehir, bakterilere ürettirilen bir enzimin maliyetini araştırıyor. Bir kutu enzimin maliyeti 2015'te 90 TL, 2018'de 60 TL, 2021'de 45 TL'dir. Nehir 2024 için bir tahmin yapıyor ve düşünme adımlarını çizelgeye yazıyor. Öğretmeni, 2024 tahmininin verilere uymadığını söylüyor.\n\n**Nehir ilk hatayı hangi adımda yapmıştır?**",
["2. adımda","1. adımda","3. adımda","4. adımda"],
[None,"1. adımdaki yıllar ve maliyetler, araştırmada verilen değerlerle aynıdır; veriler doğru aktarılmıştır.",
 "15 TL sonucu hatalıdır ama 45'ten 30 çıkarılarak bulunmuştur; hata bir önceki adımdan gelmektedir.",
 "Tahminin yeni verilerle değişebileceği düşüncesi doğrudur; bilimsel tahminler güncellenebilir."],
"2015'ten 2018'e azalma 90 − 60 = 30 TL, 2018'den 2021'e azalma 60 − 45 = 15 TL'dir. Nehir yalnız ilk azalmaya bakıp her üç yılda 30 TL azaldığını yazmıştır; ilk hata 2. adımdadır. 3. adım bu yanlış bilgiyi kullandığı için sonuç da hatalı olmuştur. Azalma yavaşladığından 2024 maliyetinin 15 TL'nin üstünde kalması beklenir.","P14",
kurgu="KG4",islev="Öğrenci Nehir'in düşünme adımlarını yalnız görselden alır.")
# 15
CIZ["P15"]=tabloG(["Alg türü","Yağ oranı (%)","Hasat süresi (gün)","Uygun su sıcaklığı (°C)"],
 [["K","20","10","20-30"],["L","45","21","20-30"],["M","25","6","25-35"]],gen=(6,1.8))
q("oncullu_cikarim","öncüllü","orta",
"Bir enerji şirketi, gelecekte uçak yakıtı olarak kullanılabilecek biyoyakıtı alglerden üretmeyi planlıyor. Laboratuvarda incelenen üç alg türünün özellikleri çizelgede verilmiştir.\n\nI. Birim kütleden en fazla yağ L türünden elde edilir.\nII. En kısa sürede hasat edilebilen tür M'dir.\nIII. Gelecekte genleri değiştirilecek bir algde, L'nin yağ oranı ile M'nin hızlı büyümesinin birleştirilmesi hedeflenebilir.\n\n**Çizelgeye göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC2,["I ve III de doğrudur: L'nin yağ oranı en yüksektir ve III bu iki veriye dayanır.","II de doğrudur; M 6 günde hasat edilir ve en kısa süre budur.","I de doğrudur; L'nin yağ oranı %45 ile en yüksektir.",None],
"Çizelgede yağ oranı en yüksek tür L'dir (%45), I doğrudur. Hasat süresi en kısa olan M'dir (6 gün), II doğrudur. L çok yağ verir ama yavaş, M hızlı büyür ama az yağ verir; iki özelliğin bir türde birleştirilmesi verilere dayanan makul bir gelecek hedefidir, III de doğrudur. III'ü dışarıda bırakan öğrenci tahmini \"kanıtlanmamış\" diye eler; oysa bu yargı çizelgedeki iki veriye dayanmaktadır.","P15",sira=True,dogru="I, II ve III")
# 16
CIZ["P16"]=cift_cubukG(["Arazi kullanımı","Su kullanımı","Sera gazı salımı"],[[100,100,100],[5,25,20]],["Hayvancılıkla et","Laboratuvarda et"],"Göreli değer (hayvancılık = 100)",ylim=(0,128),gen=(5.6,3))
q("dy_dizisi","grafikli","orta",
"Bir gıda bilimi dergisi, 1 kg et üretmek için gereken kaynakları hayvancılık ve laboratuvarda hücre üretimi için temsilî olarak karşılaştırıyor. Dergiyi okuyan Emir, grafikle ilgili üç yargı yazıyor:\nI. Laboratuvarda et üretimi daha az arazi gerektirir.\nII. Laboratuvarda et üretiminde hiç su kullanılmaz.\nIII. Grafiğe göre laboratuvarda et üretimi yaygınlaşırsa bütün çevre sorunları çözülür.\n\n**Emir'in yargıları doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde sıralama hangisi olur?**",
["D, Y, Y","D, D, Y","Y, Y, D","D, Y, D"],
[None,"Su kullanımı çubuğu 25'tir; azalmıştır ama sıfır değildir, II yanlıştır.",
 "Arazi çubuğu 100'den 5'e inmiştir, I doğrudur; III ise aşırı genellemedir.",
 "Grafik yalnız üç kaynağı karşılaştırır; \"bütün çevre sorunları\" bu verilerle değerlendirilemez."],
"Grafikte laboratuvarda et için arazi kullanımı 5'tir; hayvancılığa göre çok azdır, I doğrudur. Su kullanımı 25'tir; azalmıştır ama sıfır değildir, II yanlıştır. Grafik yalnız arazi, su ve sera gazını karşılaştırır; bütün çevre sorunlarının çözüleceğini söylemek verinin ötesine geçer, III yanlıştır. D, Y, D seçeneği III'teki aşırı genellemeyi fark etmeyen öğrencinin seçimidir.","P16",sira=True,dogru="D, Y, Y")
# 17
CIZ["P17"]=agac("     ?     ",
 "Yalnız akciğer hücrelerine yapılan gen tedavisi, hastanın çocuklarına da aktarılır.",
 "Gen tedavisi bugün yalnızca bitkilerde uygulanmaktadır.")
T.append(dict(tip="dallanmis_agac",kalip="görselli",z="zor",g="P17",kurgu="KG9",
 k="Tıp fakültesinin tanıtım gününde görevli Ayça, gen tedavisiyle ilgili ağacın ilk kutusunu yazmayı unutmuş. Hatasız ilerleyen konukların 4. çıkıştaki masadan ödül alması gerekiyor.\n\n**Ayça ilk kutuya hangi ifadeyi yazarsa konuklar doğru masaya yönelir?**",
 s=["Gen tedavisinde hastanın bütün hücreleri yenileriyle değiştirilir.",
 "Gen tedavisi, bazı kalıtsal hastalıklar için umut vermektedir.",
 "Gen tedavisinin uzun süreli etkileri izlenmelidir.",
 "Gen tedavisinde hatalı genin etkisi giderilmeye çalışılır."],
 cel=[None,
 "Bu ifade doğrudur; konuklar D okuyla üst kola geçer ve 4. çıkışa ulaşamaz.",
 "Yeni bir tedavinin uzun süreli etkilerinin izlenmesi gerekir; ifade doğru olduğu için konuklar üst kola gider.",
 "Gen tedavisinin amacı doğru anlatılmıştır; doğru ifade konukları 1 ya da 2. çıkışa yöneltir."],
 coz="4. çıkışa Y, Y yoluyla gidilir. Gen tedavisi insanlarda da denendiği için alttaki \"yalnızca bitkilerde\" ifadesi yanlıştır ve orada Y denir. İlk kutuda da Y denmesi için yanlış bir ifade gerekir. Gen tedavisinde bütün hücreler değiştirilmez, hatalı genin etkisi giderilmeye çalışılır; yanlış olan ifade ilk kutuya yazılmalıdır.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))
# 18
GEM["P18"]=("""One scene on a long white laboratory bench by a sunny window, side view. Four identical clear glass bottles of the same size stand in a row, each filled to the same level with bright green algae culture water. Bottle caps: bottles 1 and 3 have RED caps, bottles 2 and 4 have GREEN caps. Bottles 1, 2 and 3 stand directly in front of the window in bright sunlight, close together. Bottle 4 stands far away at the dark end of the bench, in shadow, clearly away from the window. Each bottle has a thin transparent air tube going into the water from a small white aquarium air pump, EXCEPT bottle 3, which has no air tube and no pump at all. The algae water colour is the same light green in all four bottles (start of experiment). No people, no text, no numbers.""",["1","2","3","4"])
q("deney_tasarimi","görselli","orta",
"Defne, \"Genleri değiştirilmiş alg, normal algden daha hızlı çoğalır.\" hipotezini sınamak için bir düzenek kuruyor. Kırmızı kapaklı şişelerde genleri değiştirilmiş alg, yeşil kapaklı şişelerde normal alg vardır. Alg çoğaldıkça suyun rengi koyulaşmaktadır.\n\n**Defne hipotezini sınamak için çizimdeki hangi iki şişeyi karşılaştırmalıdır?**",
["1 ve 2","1 ve 3","2 ve 4","3 ve 4"],
[None,"İki şişede de genleri değiştirilmiş alg vardır; ayrıca 3'te hava pompası yoktur, alg türü değişmemiştir.",
 "İki şişede de normal alg vardır; üstelik 4. şişe pencereden uzakta, karanlıkta durmaktadır.",
 "Alg türü farklıdır ama ışık ve hava pompası da farklıdır; sonuç hangi değişkene bağlı anlaşılamaz."],
"Hipotezde değişen tek etken alg türü olmalıdır; ışık ve hava koşulları aynı tutulmalıdır. Çizimde 1 (kırmızı kapak) ve 2 (yeşil kapak) pencerenin önünde, ikisi de hava pompasına bağlıdır; aralarındaki tek fark alg türüdür. 3 ve 4 çifti alg türünü değiştirse de 3'te pompa yok, 4 ise karanlıktadır; bu çiftte üç değişken birlikte değişir.","P18")
# 19
q("neden_sonuc","uzun şıklı","zor",
"Bir araştırma ekibi, sıtma hastalığına yol açan mikroorganizmayı taşıyamayan sivrisinekleri gen düzenlemeyle laboratuvarda üretiyor. Ekip, bu sivrisinekleri büyük bir bölgeye bırakmadan önce yıllarca yalnızca küçük, kapalı alanlarda denemeler yapmayı planlıyor.\n\n**Ekibin bu kararının en uygun gerekçesi aşağıdakilerden hangisidir?**",
["Değiştirilmiş sivrisineklerin besin zincirindeki diğer canlılara olası etkilerini geniş alana yayılmadan önce görebilmek",
 "Sivrisineklerin genlerinin laboratuvarda değiştirilemeyeceğinin anlaşılmış olması",
 "Küçük alanlarda sivrisinek sayısının daha kolay sayılabilmesi nedeniyle deneyin çabuk bitmesi",
 "Sıtma hastalığının artık hiçbir bölgede görülmediğinin kanıtlanmış olması"],
[None,"Kökte sivrisineklerin gen düzenlemeyle zaten üretildiği belirtilmiştir.",
 "Sayım kolaylığı yan bir yarardır; yıllarca beklemenin asıl nedeni doğaya geri alınamayacak etkileri önlemektir.",
 "Sıtma bugün de görülen bir hastalıktır; çalışmanın amacı zaten bu hastalığı azaltmaktır."],
"Doğaya bırakılan canlılar çoğalıp yayılabilir ve sonradan geri toplanamaz. Sivrisinekler kuşlar, balıklar ve böcekler için besin olduğundan, değiştirilmiş bireylerin besin zincirine etkileri önceden görülmelidir; bu yüzden denemeler önce küçük ve kapalı alanlarda yapılır. C seçeneği akla yatkın görünse de yıllarca beklemeyi açıklamaz; kararın nedeni olası zararları sınırlamaktır.")
# 20
CIZ["P20"]=cizgiG([0,4,8,12],[[100,100,99,99],[100,70,40,10],[100,90,80,70]],["Petrol kökenli plastik","Biyoplastik A","Biyoplastik B"],"Toprakta geçen süre (hafta)","Kalan kütle (%)",ylim=(0,110),stil=("-o","-s","-^"))
q("karsilastirma","grafikli","orta",
"Bir fidancılık firması, fideyle birlikte toprağa dikilecek saksılar için üç malzemeyi bahçe toprağına gömüp kalan kütleyi ölçüyor. Seçilecek malzeme, fide tutunana kadar geçen ilk 4 haftada kütlesinin en az %85'ini korumalı; 12. haftanın sonunda ise en az %25'i parçalanmış olmalıdır.\n\n**Firmanın iki koşulunu da sağlayan malzemeler hangileridir?**",
["Yalnız biyoplastik B","Yalnız biyoplastik A","Biyoplastik A ve biyoplastik B","Yalnız petrol kökenli plastik"],
[None,"A, 12 haftada en çok parçalanan malzemedir; ama 4. haftada %70'e indiği için ilk koşulu sağlamaz.",
 "İkisi de 12 haftada yeterince parçalanır; ancak A'nın 4. haftadaki %70'lik değeri gözden kaçmıştır.",
 "Petrol kökenli plastik ilk koşulu sağlar; ama 12 haftada yalnız %1'i parçalanmıştır."],
"4. haftada A'nın %70'i, B'nin %90'ı, petrol kökenli plastiğin %100'ü kalmıştır; ilk koşul A'yı eler. 12. haftada B'nin %70'i kaldığına göre %30'u parçalanmıştır, petrol kökenli plastiğin ise yalnız %1'i parçalanmıştır; ikinci koşul onu eler. İki koşulu birden sağlayan B'dir. En hızlı parçalanan malzemeyi en iyi sanan öğrenci A'yı seçer.","P20",
kurgu="KG8",islev="Öğrenci malzemelerin haftalara göre kalan kütlesini yalnız görselden alır.")
# 21
GEM["P21"]=("""One scene split into two halves by a vertical window frame. Left half, outside the window: a healthy adult brown-and-white cow grazing calmly on green grass in a sunny meadow; a veterinarian in a green coat kneels beside it holding a tiny syringe after taking a very small sample from the cow's shoulder (a small plaster on the shoulder, the cow is clearly unharmed and eating). Right half, inside a clean laboratory: two tall stainless steel cylindrical bioreactor tanks with small round glass windows showing pale-pink liquid inside; on the bench in front a glass petri dish with a small pink piece of meat tissue and a white plate with a small round pink meat patty. A scientist in a white coat and gloves checks one tank. No text, no numbers, no logos.""",[])
q("gorus_degerlendirme","görselli","zor",
"Bir belgeselde laboratuvarda et üretimi anlatılırken çizimdeki sahne gösteriliyor. Belgeseli izleyen öğrenciler şu yorumları yapıyor:\nEla: \"Bu yöntemde et elde etmek için hayvanın kesilmesine gerek kalmayabilir.\"\nCan: \"Bu yöntemde et üretimi için hayvandan hiç hücre alınmaz.\"\nDuru: \"Bu yöntem yaygınlaşırsa ileride hayvancılık için gereken otlak alanı azalabilir.\"\n\n**Çizime göre hangi öğrencilerin yorumu desteklenir?**",
["Ela ve Duru","Yalnız Ela","Can ve Duru","Ela ve Can"],
[None,"Duru'nun yorumu da verilere dayanan ölçülü bir tahmindir; çizimde et hayvan yetiştirmeden üretilmektedir.",
 "Çizimde veteriner inekten küçük bir örnek almaktadır; Can'ın yorumu çizimle çelişir.",
 "Can'ın yorumu yanlıştır; üretim, hayvandan alınan az sayıda hücreyle başlar."],
"Çizimde veteriner, otlamaya devam eden sağlıklı inekten küçük bir hücre örneği almakta; laboratuvarda bu hücreler tanklarda çoğaltılarak et dokusu üretilmektedir. Hayvan kesilmeden et elde edilebildiği için Ela'nın yorumu desteklenir. Et üretimi için çok sayıda hayvanın otlakta beslenmesi gerekmeyeceğinden Duru'nun tahmini de makuldür. Can, çizimdeki örnek alma işlemini gözden kaçırmıştır.","P21")
# 22
CIZ["P22"]=cizgiG([1975,1985,1995,2005],[[10,8,3,1],[0,6,20,40]],["Hayvan pankreasından","Gen aktarılmış bakteriden"],"Yıl","Üretilen insülin (temsilî birim)",ylim=(0,45))
q("grafik_yorumlama","grafikli","zor",
"Bir ilaç tarihi sergisinde, şeker hastalarının kullandığı insülinin üretim yollarına ait temsilî bir grafik yer alıyor. Sergideki bilgi kartında, bugün yalnızca hayvan dokularından az miktarda elde edilen bir başka ilacın genini bakteriye aktarma çalışmalarının başladığı yazıyor.\n\n**Grafikteki insülin örneğine dayanarak bu ilaç için yapılabilecek en uygun tahmin hangisidir?**",
["Çalışmalar başarılı olursa zamanla ilacın üretim miktarı artabilir ve hayvan dokusuna bağımlılık azalabilir.",
 "Bakteriden üretime geçilir geçilmez hayvan dokusundan üretim aynı yıl tamamen sona erer.",
 "Bakteriden üretim başlasa bile toplam ilaç miktarı hiç değişmez.",
 "Bakteriden üretilen ilaç miktarı hiçbir zaman hayvan dokusundan üretilen miktarı geçemez."],
[None,"Bakteriden üretim başladıktan sonra hayvan pankreasından üretim yavaş yavaş azalmış, 2005'te bile bitmemiştir.",
 "Grafikte bakteriden üretim başladıktan sonra toplam üretim 10 birimden 41 birime çıkmıştır.",
 "1995'te bakteriden üretim (20) hayvan pankreasından üretimi (3) çoktan geçmiştir."],
"Grafikte bakteriden insülin üretimi 1975'ten sonra başlamış, 1985'te 6 birime, 2005'te 40 birime çıkmıştır; hayvan pankreasından üretim ise 10 birimden 1 birime inmiştir. Bu örnek, gen aktarımıyla üretime geçilen bir ilacın zamanla daha bol üretilebileceğini ve hayvan dokusuna bağımlılığın azalabileceğini düşündürür. B seçeneği eğilimi doğru sezse de grafikteki yavaş geçişi göz ardı eder.","P22")
# 23
GEM["P23"]=("""Four identical terracotta flower pots in a row on a greenhouse table, front view, each with one young plant of the same species and the same size (about 20 cm tall, six broad leaves). Pot 1: dark moist clean soil; the plant's leaves are fully green. Pot 2: soil of the same dark colour but with small grey metallic flakes mixed visibly into the surface (polluted soil), moist; the plant's leaves are clearly bright red. Pot 3: clean dark soil but completely dry and cracked, no water; the plant's leaves are also turning red and slightly drooping. Pot 4: soil with the same grey metallic flakes, moist; leaves bright red. A watering can stands next to pots 1, 2 and 4 but not next to pot 3. No people, no text, no numbers.""",["1","2","3","4"])
q("hipotez_sinama","görselli","orta",
"Bir maden bölgesindeki topraklarda kirlilik olup olmadığını ucuz yoldan anlamak isteyen araştırmacılar, kirli toprakta yaprakları kızaran bir bitki geliştiriyor. Araştırmacılar \"Bu bitkinin yapraklarının kızarması yalnızca topraktaki kirleticiden kaynaklanır.\" hipotezini sınıyor. 2 ve 4. saksılarda kirli toprak, 1 ve 3. saksılarda temiz toprak vardır.\n\n**Çizimdeki hangi saksıda yapılan gözlem araştırmacıların hipotezini zayıflatır?**",
["3. saksı","1. saksı","2. saksı","4. saksı"],
[None,"1. saksıda toprak temiz, yapraklar yeşildir; bu gözlem hipotezle uyumludur.",
 "2. saksıda kirli toprakta yapraklar kızarmıştır; hipotezle uyumludur.",
 "4. saksıda da kirli toprakta yapraklar kızarmıştır; hipotezi zayıflatmaz, destekler."],
"Hipotez kızarmanın yalnızca kirleticiden kaynaklandığını söyler. Çizimde 3. saksıdaki toprak temizdir ama sulanmamış ve kurumuştur; bu bitkinin yaprakları da kızarmıştır. Kirletici olmadan da kızarma görülmesi, susuzluğun da aynı belirtiye yol açtığını gösterir ve hipotezi zayıflatır. Bu bulgu, bitkinin gelecekte kirlilik göstergesi olarak kullanılması için önce susuzluk etkisinin ayırt edilmesi gerektiğini düşündürür.","P23")
# 24
CIZ["P24"]=kartlar([("K","Hastalığa yol açan hatalı gen belirlenir."),("L","Küçük gönüllü hasta gruplarında klinik deneme yapılır."),
 ("M","Hücre kültürü ve hayvan deneyleri yapılır."),("N","Tedavi onaylanır ve hastanelerde kullanılır.")],n=26,renk=("#fff3e0","#ef6c00"))
q("surec_siralama","görselli","kolay",
"Bir sağlık haberinde, kalıtsal bir göz hastalığı için geliştirilen yeni bir gen tedavisinin aşamaları karışık sırayla kartlara yazılmıştır.\n\n**Kartlardaki aşamaların doğru sıralaması hangisidir?**",
["K, M, L, N","K, L, M, N","M, K, L, N","K, M, N, L"],
[None,"İnsanlarla klinik deneme, güvenliği görmek için yapılan hücre ve hayvan deneylerinden önce yapılmaz.","Neyin deneneceğini bilmek için önce hastalığa yol açan hatalı gen belirlenmelidir.","Tedavi, gönüllülerle yapılan klinik denemeler başarıyla bitmeden onaylanamaz."],
"Tedavi geliştirme, hastalığa yol açan hatalı genin bulunmasıyla başlar (K). Güvenliği görmek için önce hücre kültürü ve hayvan deneyleri yapılır (M), ardından küçük gönüllü gruplarında klinik deneme gelir (L). Ancak bu denemeler başarılı olursa tedavi onaylanıp hastanelerde kullanılır (N). K, L, M, N sıralaması, insanlarla denemeyi hayvan deneylerinden önce yapan hatalı bir düşünceyi yansıtır.","P24",sira=True,dogru="K, M, L, N")
# 25
q("olumsuz_kok","uzun şıklı","kolay",
"Bir ülkenin bilim kurulu, genleri değiştirilmiş bir balık türünün gelecekte açık deniz çiftliklerinde yetiştirilmesine izin verip vermeyeceğini tartışıyor.\n\n**Aşağıdakilerden hangisi kurulun karar verirken dikkate alması gereken bir soru <u>değildir</u>?**",
["Balıkla ilgili haberin sosyal medyada kaç kez paylaşıldığı",
 "Çiftlikten kaçan balıkların doğal balıklarla çiftleşip çiftleşemeyeceği",
 "Bu balığın uzun süre tüketilmesinin insan sağlığına etkileri",
 "Balığın denizdeki besin zincirine ve diğer canlılara etkileri"],
[None,"Kaçan balıkların doğal türlerle çiftleşmesi doğadaki gen havuzunu etkileyebilir; önemli bir sorudur.",
 "Besin olarak tüketilecek bir canlının sağlık etkileri mutlaka araştırılmalıdır.",
 "Açık denizde yetiştirilen balığın ekosisteme etkisi kararın temel sorularındandır."],
"Gelecekteki bir biyoteknoloji uygulamasına karar verilirken insan sağlığı, doğadaki canlılar ve ekosistem üzerindeki etkiler bilimsel verilerle değerlendirilir. Kaçan balıkların doğal türlerle çiftleşmesi, sağlık etkileri ve besin zincirine etkiler bu nedenle sorulmalıdır. Bir haberin kaç kez paylaşıldığı ise uygulamanın güvenli ya da yararlı olup olmadığı hakkında bilgi vermez.")
# 26
CIZ["P26"]=tabloG(["Bakteri","8 °C'ta parçalanan petrol (%)","25 °C'ta parçalanan petrol (%)","Diğer deniz canlılarına etkisi"],
 [["K","20","80","zararsız"],["L","75","78","balık yumurtalarına zararlı"],["M","70","72","zararsız"]],gen=(6,2.4),fs=9,n=16)
q("karar_tercih","tablolu","zor",
"Karadeniz'de kış aylarında deniz suyu sıcaklığı yaklaşık 8 °C'a düşüyor. Bir liman yönetimi, gelecekte olabilecek petrol sızıntılarına karşı kullanılmak üzere laboratuvarda denenen üç bakteriden birini seçecek.\n\n**Çizelgedeki verilere göre liman yönetimi için en uygun seçim ve gerekçesi hangisidir?**",
["M; soğuk suda yüksek oranda petrol parçalar ve diğer canlılara zarar vermez.",
 "L; soğuk suda en çok petrolü parçalayan bakteri odur.",
 "K; 25 °C'ta en çok petrolü parçalayan bakteri odur.",
 "K ve M; ikisi de diğer canlılara zarar vermez."],
[None,"L soğuk suda en yüksek değere sahiptir ama balık yumurtalarına zarar verir; yeni bir sorun yaratır.",
 "Kış sıcaklığı 8 °C'tır; K bu sıcaklıkta petrolün yalnızca %20'sini parçalar.",
 "İkisi de zararsızdır ama K soğuk suda etkisizdir; liman koşullarına uymaz."],
"Seçim limanın koşullarına göre yapılmalıdır: su 8 °C'tır ve deniz canlılarına zarar verilmemelidir. Çizelgede 8 °C'ta K %20, L %75, M %70 petrol parçalamaktadır; L ise balık yumurtalarına zararlıdır. Hem soğukta etkili hem zararsız olan tek bakteri M'dir. L'yi seçen öğrenci yalnız bir sütuna bakıp ekosisteme etkiyi gözden kaçırmıştır.","P26")
# 27
q("varsayim","bağlam","zor",
"Doktorlar, aynı ilacın aynı dozunun bazı hastaları iyileştirirken bazılarında yan etki yaptığını gözlüyor. Araştırmalar bu farkın bir bölümünün kişilerin genlerindeki farklılıklardan kaynaklandığını gösteriyor. Bu nedenle gelecekte her hastanın genlerine göre \"kişiye özel ilaç\" seçilebileceği tahmin ediliyor.\n\n**Bütün insanların genleri birbirinin tıpatıp aynısı olsaydı kişiye özel ilaç çalışmaları için ne söylenebilirdi?**",
["Genlere dayalı ilaç seçimine gerek kalmazdı; çünkü bu çalışmaların dayanağı genlerdeki kişisel farklılıklardır.",
 "Bu çalışmalar daha da önemli olurdu; çünkü herkes ilaca farklı tepki verirdi.",
 "İlaçlar hiçbir hastada işe yaramazdı; çünkü genler ilaçların etkisini yok ederdi.",
 "Her hastaya farklı ilaç verilmesi gerekirdi; çünkü genler aynı olunca hastalıklar artar."],
[None,"Genler aynı olsaydı ilaca verilen tepkideki genetik farklar da ortadan kalkardı; çalışmalar daha önemli olmazdı.",
 "Kökte ilaçların birçok hastayı iyileştirdiği belirtilmiştir; genlerin ilacı yok ettiğine dair bir bilgi yoktur.",
 "Genler aynı olduğunda kişiye göre farklı ilaç seçme gerekçesi ortadan kalkar; gerekçe kendi içinde çelişkilidir."],
"Kişiye özel ilaç fikri, ilaca verilen tepkinin kişiden kişiye genlerdeki farklılıklar nedeniyle değişmesine dayanır. Herkesin genleri aynı olsaydı bu genetik farklar ortadan kalkar, genlere bakarak ilaç seçmenin bir anlamı kalmazdı. B seçeneği varsayımı ters okur: genetik farklılık yok sayıldığında farklı tepkilerin genetik nedeni de kalmaz.")
# 28
GEM["P28"]=("""Three horizontal strings of round plastic beads, shown one under the other on a plain white table, top view, each string exactly the same length with exactly ten beads of the same size, threaded on a thin black cord. Bead colours from left to right: String 1: blue, yellow, red, green, blue, blue, yellow, red, green, yellow. String 2: identical to string 1 EXCEPT the sixth bead, which is a purple bead instead of blue (all other beads identical in colour and position). String 3: exactly identical to string 1 (the sixth bead is blue again); a pair of small tweezers lies next to string 3 holding the removed purple bead. Colours must be clearly distinguishable. No hands, no text, no numbers.""",["1. dizi","2. dizi","3. dizi"])
q("model_benzetme","görselli","orta",
"Biyoloji öğretmeni Hakan Bey, gelecekte yaygınlaşması beklenen gen düzenleme yöntemini renkli boncuk dizileriyle modelliyor. Boncuk dizileri bir genin bölümlerini temsil ediyor; 1. dizi sağlıklı bir kişideki geni gösteriyor.\n\n**Modelde 2. diziden 3. diziye geçiş neyi temsil eder?**",
["Hatalı gen bölümünün düzeltilmesini","Canlının klonlanarak kopyasının üretilmesini","Genin hücreden bütünüyle çıkarılmasını","Hücredeki gen sayısının artırılmasını"],
[None,"Klonlamada canlının tamamının genetik kopyası elde edilir; modelde yalnızca tek bir boncuk değişmiştir.",
 "3. dizide boncukların hepsi yerindedir; gen çıkarılmamış, yalnızca bir bölümü düzeltilmiştir.",
 "Boncuk sayısı üç dizide de ondur; gen sayısı ya da uzunluğu artmamıştır."],
"Çizimde 2. dizi 1. diziden yalnızca altıncı boncukta ayrılır: mavi yerine mor boncuk vardır. Bu, gendeki hatalı bölümü temsil eder. 3. dizide mor boncuk cımbızla çıkarılmış, yerine mavi boncuk konmuş ve dizi 1. diziyle aynı olmuştur; bu gen düzenlemedeki düzeltme işlemidir. B seçeneği gen düzenleme ile klonlamayı karıştıran öğrencinin seçimidir.","P28")
# 29
CIZ["P29"]=tabloG(["Besin ortamı","1. hafta (mm²)","2. hafta (mm²)","3. hafta (mm²)"],
 [["A","10","20","40"],["B","10","15","18"],["C","10","10","9"]],gen=(5.4,1.8))
q("deney_yorumlama","tablolu","zor",
"Yanık tedavisinde kullanılacak deri dokusunu gelecekte laboratuvarda büyük ölçekte üretmeyi hedefleyen bir ekip, aynı büyüklükteki deri hücresi örneklerini üç farklı besin ortamında büyütüyor ve doku alanını haftalık ölçüyor.\n\n**Çizelgedeki sonuçlardan yapılabilecek en uygun çıkarım hangisidir?**",
["Dokuyu en hızlı A ortamı büyütmüştür; büyük üretim için bu ortam geliştirilebilir.",
 "C ortamındaki hücrelerin hepsi ilk haftada ölmüştür.",
 "B ortamı kullanılırsa doku 4. haftada kesinlikle 40 mm²'ye ulaşır.",
 "Besin ortamının türü dokunun büyümesini etkilememektedir."],
[None,"C'de doku alanı 10'dan 9 mm²'ye inmiştir; alanın ölçülmesi dokunun hâlâ bulunduğunu gösterir, hücrelerin hepsinin öldüğü söylenemez.",
 "B'de artış giderek yavaşlamaktadır (5, sonra 3 mm²); 4. hafta için kesin ve büyük bir değer verilemez.",
 "Üç ortamda başlangıç alanı aynıyken 3. haftadaki alanlar çok farklıdır; ortam büyümeyi etkilemiştir."],
"Çizelgede üç örnek de 10 mm² ile başlamıştır. 3. haftada A'daki doku 40 mm²'ye ulaşmış, B'de 18 mm²'de kalmış, C'de 9 mm²'ye inmiştir. Başlangıç eşit olduğuna göre fark besin ortamından kaynaklanır ve en hızlı büyüme A'dadır. C seçeneği B'deki artışı aynı hızla süreceğini varsayar; oysa B'deki artış her hafta azalmaktadır.","P29")
# 30
CIZ["P30"]=cubukG(["2000","2005","2010","2015","2020"],[120,150,190,240,300],"Tuzlanmış tarım arazisi (bin hektar)",renk="#e0a96d",xl="Yıl",ylim=(0,340))
q("grafik_yorumlama","grafikli","kolay",
"Bir ziraat odası, bölgedeki yanlış sulama ve deniz suyu karışması nedeniyle tuzlanan tarım arazilerinin yıllara göre değişimini temsilî verilerle grafikte gösteriyor.\n\n**Grafikteki değişim, aşağıdaki biyoteknoloji çalışmalarından hangisinin bölgede gelecekte önem kazanacağını düşündürür?**",
["Tuzlu toprakta yetişebilen bitki çeşitlerinin geliştirilmesi",
 "Petrolü parçalayan bakterilerin üretilmesi",
 "Laboratuvarda deri dokusu üretilmesi",
 "Kalıtsal hastalıklar için gen tedavisi geliştirilmesi"],
[None,"Grafik deniz kirliliğiyle değil, tarım topraklarının tuzlanmasıyla ilgilidir.",
 "Doku üretimi sağlık alanındadır; tuzlanan tarım arazileri sorununa çözüm getirmez.",
 "Gen tedavisi insan hastalıklarına yöneliktir; grafikteki tarım sorunuyla ilgili değildir."],
"Grafikte tuzlanmış tarım arazisi 2000'de 120 bin hektar iken 2020'de 300 bin hektara çıkmıştır. Bu artış sürerse tuzlu toprakta ürün verebilen bitki çeşitlerine ihtiyaç artacaktır. Diğer seçenekler önemli biyoteknoloji çalışmalarıdır ama grafikteki tarım sorunuyla ilgili değildir.","P30")
# 31
q("hata_bulma","bağlam","zor",
"Asya'nın bilim şenliği raporu şöyle bitiyor: \"Petrolü parçalayan bakteriyi 25 °C'taki deniz suyuyla dolu tek bir kavanozda denedim. Bir hafta sonunda petrolün %70'i parçalandı. Bu nedenle bu bakteri gelecekte dünyadaki bütün denizlerde petrol sızıntılarını kesinlikle temizleyecektir.\"\n\n**Asya'nın vardığı sonuçtaki temel hata hangisidir?**",
["Tek sıcaklıkta yapılan tek bir denemeden bütün denizler için kesin bir genelleme yapması",
 "Bakterinin parçaladığı petrol miktarını yüzde olarak ifade etmesi",
 "Denemesini deniz suyu yerine musluk suyuyla yapmaması",
 "Bakterinin etkisini bir hafta sonunda ölçmesi"],
[None,"Yüzde, sonucu karşılaştırılabilir kılan uygun bir ifade biçimidir; hata değildir.",
 "Deniz kirliliğini incelerken deniz suyu kullanmak doğrudur; hata burada değildir.",
 "Bir haftalık süre deney için seçilmiş bir koşuldur; sorun süre değil, sonucun genellenmesidir."],
"Asya bakteriyi yalnızca bir kavanozda ve yalnızca 25 °C'ta denemiştir. Denizlerin sıcaklığı, tuzluluğu ve dalgaları çok farklıdır; tek bir denemeden \"bütün denizlerde kesinlikle\" sonucuna varmak aşırı genellemedir. Bilimsel tahmin, farklı koşullarda tekrarlanan denemelere dayanmalı ve olasılık diliyle ifade edilmelidir. Diğer seçenekler denemenin doğru yapılmış bölümlerini hata sanır.")
# 32
CIZ["P32"]=zaman([("1920'ler","Melez mısır tohumu"),("1982","Bakteride insan insülini"),("1996","Klon koyun Dolly"),("2000'ler","Böceğe dayanıklı pamuk"),("2020","Gen temelli aşılar")])
q("oncullu_cikarim","öncüllü","kolay",
"Müze rehberi, ziyaretçilere biyoteknolojinin geçmişinden bugüne bazı gelişmeleri gösteren bir zaman çizelgesi anlatıyor.\n\nI. Biyoteknoloji uygulamaları zaman içinde tarım ve tıp gibi farklı alanlarda görülmüştür.\nII. Çizelgedeki gelişmelerin süreklilik göstermesi, gelecekte yeni uygulamaların ortaya çıkabileceği tahminini destekler.\nIII. Çizelgede tıp alanında hiçbir uygulama yer almamaktadır.\n\n**Zaman çizelgesine göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; çizelgede 100 yıla yakın bir sürede kesintisiz gelişmeler vardır.",None,"III yanlıştır; insülin ve gen temelli aşılar tıp alanındadır.","I doğrudur; çizelgede tarım (mısır, pamuk) ve tıp (insülin, aşı) uygulamaları vardır."],
"Çizelgede melez mısır ve böceğe dayanıklı pamuk tarım, bakteride insülin ve gen temelli aşılar tıp alanındadır; I doğrudur. 1920'lerden 2020'ye kadar yeni uygulamalar ortaya çıkmaya devam etmiştir; bu süreklilik gelecekte de yeni uygulamalar beklenebileceğini düşündürür, II doğrudur. İnsülin ve aşılar tıp uygulaması olduğundan III yanlıştır.","P32",sira=True,dogru="I ve II")
# 33
CIZ["P33"]=cift_cubukG(["Beta-karoten\n(temsilî birim)","Su ihtiyacı\n(temsilî birim)"],[[0,50],[35,50]],["Normal pirinç","Altın pirinç"],"Değer",ylim=(0,62),renk=("#e0e0e0","#ffca28"),gen=(5,3))
q("dy_dizisi","grafikli","kolay",
"A vitamini eksikliğinin yaygın olduğu bölgeler için geliştirilen \"altın pirinç\", vücutta A vitaminine dönüşen beta-karotenin üretilmesini sağlayan genler aktarılmış bir çeşittir. Bir öğrenci grafikle ilgili üç yargı yazıyor:\nI. Altın pirinç beta-karoten bakımından normal pirinçten zengindir.\nII. Altın pirinç normal pirinçten daha az suyla yetişir.\nIII. Altın pirincin ileride A vitamini eksikliğinin azaltılmasına katkı sağlayabileceği tahmin edilebilir.\n\n**Yargılar doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?**",
["D, Y, D","D, D, D","Y, Y, D","D, Y, Y"],
[None,"Grafikte iki çeşidin su ihtiyacı aynıdır (50); II yanlıştır.",
 "Beta-karoten çubuğu normal pirinçte 0, altın pirinçte 35'tir; I doğrudur.",
 "III, grafikteki beta-karoten farkına dayanan ölçülü bir tahmindir; yanlış sayılamaz."],
"Grafikte normal pirinçte beta-karoten yokken altın pirinçte 35 birimdir; I doğrudur. Su ihtiyacı iki çeşitte de 50 birimdir, altın pirinç daha az su istemez; II yanlıştır. Beta-karoten vücutta A vitaminine dönüştüğü için bu çeşidin A vitamini eksikliğini azaltmaya katkı sağlayabileceğini söylemek veriye dayanan bir tahmindir; III doğrudur.","P33",sira=True,dogru="D, Y, D")
# 34
CIZ["P34"]=sm_anahtar([("Bugünkü bir gözleme ya da veriye dayanıyor mu?","Hayır","1. kutu"),("Kesin olacakmış gibi mi söyleniyor?","Evet","2. kutu"),("Yeni verilerle sınanabilir mi?","Hayır","3. kutu")],"4. kutu",gen=(6,4.2),basla="Gelecekle ilgili cümle")
T.append(dict(tip="karar_semasi",kalip="görselli",z="zor",g="P34",kurgu="KG14",
 k="Bilim dergisinin editörü İnci Hanım, okurlardan gelen gelecek öngörülerini bir karar şemasıyla ayırıyor. 2. kutuya düşen cümleleri \"verisi var ama dili düzeltilmeli\" notuyla yazarına geri gönderiyor.\n\n**İnci Hanım aşağıdaki cümlelerden hangisini yazarına geri gönderir?**",
 s=["Denemelerde 10 hastanın 8'i iyileşti; bu tedavi 2040'ta her hastalığı bitirecek.",
 "Denemelerde 10 hastanın 8'i iyileşti; bu tedavi ileride yaygınlaşabilir.",
 "Rüyamda gördüm; gen tedavisi 2040'ta her hastalığı bitirecek.",
 "Belki bir gün insanlar istedikleri an genlerini değiştirir."],
 cel=[None,
 "Cümle veriye dayanır, ama \"yaygınlaşabilir\" diyerek olasılık bildirir; 2. kutuya değil 4. kutuya gider.",
 "Kesin bir dil kullanılmıştır, ama rüya bir gözlem verisi değildir; cümle ilk soruda 1. kutuya ayrılır.",
 "Cümle herhangi bir veriye dayanmaz; kesinlik sorusuna gelmeden 1. kutuya düşer."],
 coz="2. kutuya düşmek için cümle bir veriye dayanmalı (Evet) ve kesin olacakmış gibi yazılmalıdır (Evet). On hastadan sekizinin iyileşmesi bir veridir; \"her hastalığı bitirecek\" sözü ise kesin bir dildir. Bilimsel tahminler \"olabilir, beklenebilir\" gibi olasılık bildiren ifadelerle yazılır.",
 islev="Öğrenci sorguların sırasını ve hangi yanıtın hangi kutuya gittiğini yalnız şemadan alır."))
# 35
GEM["P35"]=("""Two panels side by side, two banana plantations on the same tropical hillside, side view, same weather. Panel 1: a plantation where every banana plant is exactly identical in height, leaf shape and colour (all copies of one variety), planted in neat rows; most of these plants are clearly sick: their large leaves are yellow, with brown-black dried edges, wilted and hanging down, and several plants have collapsed. Panel 2: a plantation with banana plants of clearly different heights, leaf widths and slightly different leaf colours (several different varieties mixed); only one or two plants have a few yellow leaves, the rest are healthy and green with hanging bunches of bananas. No people, no text, no numbers.""",["1. bahçe","2. bahçe"])
q("neden_sonuc","görselli","zor",
"Bir muz üretim bölgesine aynı mantar hastalığı yayılıyor. Bölgedeki iki bahçeden birinde tek bir çeşidin birbirinin genetik kopyası olan bitkileri, diğerinde birkaç farklı çeşit yetiştiriliyor. Hastalıktan birkaç ay sonra bahçeler çizimdeki gibi görünüyor.\n\n**Çizimdeki farkın en olası nedeni hangisidir?**",
["1. bahçedeki bitkilerin genetik olarak aynı olması nedeniyle hastalığa karşı hepsinin aynı biçimde savunmasız kalması",
 "2. bahçedeki bitkilerin daha uzun olması nedeniyle mantarın yapraklara ulaşamaması",
 "1. bahçeye daha fazla mantar sporu ulaşması nedeniyle bitkilerin hastalanması",
 "2. bahçedeki bitkilerin hiç hastalanmayacak biçimde genlerinin değiştirilmiş olması"],
[None,"2. bahçede bitki boyları farklıdır; kısa bitkilerin de çoğu sağlıklıdır, boy farkı nedeni açıklamaz.",
 "Kökte aynı hastalığın bölgeye yayıldığı belirtilmiştir; spor miktarının farklı olduğuna dair bir bilgi yoktur.",
 "Kökte 2. bahçede birkaç farklı çeşit olduğu söylenmiştir; gen değiştirmeden söz edilmez, üstelik orada da hasta bitki vardır."],
"1. bahçedeki bitkilerin hepsi aynı genlere sahip olduğundan hastalığa karşı hepsi aynı ölçüde dayanıksızdır; mantar birine bulaşabiliyorsa hepsine bulaşabilir. 2. bahçede farklı çeşitler bulunduğu için bazı bitkiler hastalığa daha dayanıklıdır ve hastalık yalnız birkaç bitkiyi etkilemiştir. Bu durum, gelecekte tek bir genetiği değiştirilmiş çeşide dayanan tarımın da benzer bir risk taşıyabileceğini düşündürür.","P35")
# 36
GEM["P36"]=("""Two panels side by side showing two ways of producing insulin medicine, simple textbook style. Panel 1 (old method): a large pile of animal pancreas organs (pinkish, simple organ shapes, no animals shown) in big metal trays on a factory table; a worker in white coat and mask processes them; at the end of the table only ONE small glass medicine vial stands. Panel 2 (modern method): one large shiny stainless steel fermentation tank with a round glass window showing cloudy liquid with tiny rod-shaped bacteria drawn inside a circular magnified inset; a pipe leads from the tank to a conveyor belt carrying MANY (about twenty) identical small glass medicine vials. No text, no numbers, no logos, no blood.""",["1. yöntem","2. yöntem"])
q("karsilastirma","görselli","kolay",
"Diyabet derneğinin hazırladığı bir broşürde, insülin ilacının geçmişte ve bugün nasıl üretildiği çizimle karşılaştırılıyor.\n\n**Çizime göre 2. yöntemin 1. yönteme göre üstünlüğü hangisidir?**",
["Hayvan organlarına bağlı kalmadan çok miktarda insülin üretilebilmesi",
 "Üretimde hiçbir canlının kullanılmaması",
 "İnsülinin her hastaya farklı biçimde üretilmesi",
 "Üretimin hiç makine kullanılmadan yapılması"],
[None,"2. yöntemde insülini tank içindeki bakteriler üretir; üretim yine canlılarla yapılır.",
 "Çizimde tüm şişeler aynı insülini içerir; kişiye özel üretim gösterilmemiştir.",
 "2. yöntemde büyük bir paslanmaz çelik tank ve taşıma bandı kullanılmaktadır."],
"Çizimde 1. yöntemde çok sayıda hayvan organından yalnızca bir şişe insülin elde edilmektedir. 2. yöntemde ise insülin genini taşıyan bakteriler tankta çoğaltılır ve çok sayıda şişe üretilir. B seçeneği güçlü bir çeldiricidir; oysa 2. yöntemde de canlı (bakteri) kullanılır, fark hayvan organına bağımlılığın ortadan kalkmasıdır.","P36")
# 37
CIZ["P37"]=cizgiG([0,1,2,3,4],[[100,110,105,115,112],[100,70,40,20,15]],["Kontrol bölgesi","Kısır erkek bırakılan bölge"],"Geçen süre (ay)","Sivrisinek sayısı (bin, temsilî)",ylim=(0,130))
q("gorus_degerlendirme","grafikli","orta",
"Bir belediye, gelecekte sivrisinek kaynaklı hastalıkları azaltmak için genleri değiştirilmiş kısır erkek sivrisinekleri bir bölgeye bırakıyor; yakındaki benzer bir bölgeye hiç sivrisinek bırakılmıyor. Grafiği inceleyen öğrenciler şu yorumları yapıyor:\nMelis: \"Kısır erkekler bırakılan bölgedeki sivrisinek sayısını azaltmıştır.\"\nKaan: \"Kontrol bölgesinde de sayı aynı oranda azaldığı için azalmanın nedeni mevsimdir.\"\nİpek: \"Bu yöntem ileride sivrisineklerin taşıdığı hastalıkların azaltılmasında kullanılabilir.\"\n\n**Hangi öğrencilerin yorumu grafikle uyumludur?**",
["Melis ve İpek","Yalnız Melis","Kaan ve İpek","Melis, Kaan ve İpek"],
[None,"İpek'in yorumu da grafikteki belirgin azalmaya dayanan ölçülü bir tahmindir.",
 "Kontrol bölgesinde sayı 100 binden 112 bine çıkmıştır; Kaan grafiği yanlış okumuştur.",
 "Kaan'ın yorumu grafikle çelişir; kontrol bölgesinde azalma yoktur."],
"Grafikte kısır erkek bırakılan bölgede sivrisinek sayısı 4 ayda 100 binden 15 bine inmiş, kontrol bölgesinde ise 100 bin ile 115 bin arasında kalmıştır. Mevsim iki bölgeyi aynı biçimde etkileyeceğinden, yalnızca bir bölgedeki azalma bırakılan sivrisineklere bağlanır; Melis haklı, Kaan haksızdır. İpek'in yorumu bu sonuca dayanan, olasılık diliyle yapılmış bir tahmindir.","P37")
# 38
q("deney_tasarimi","uzun şıklı","zor",
"Bir tohum şirketi, genleri değiştirilerek tuzlu toprağa dayanıklı hâle getirildiği düşünülen yeni bir domates çeşidini, gelecekte kıyı bölgelerindeki tuzlu tarlalarda kullanmak istiyor. Şirketin araştırmacısı Berk, bu çeşidin gerçekten tuza dayanıklı olup olmadığını sınayacak.\n\n**Berk'in yapması gereken en uygun deney hangisidir?**",
["Normal ve yeni çeşitten eşit sayıda fideyi aynı tuzlulukta topraklara dikip aynı ışık ve su koşullarında yetiştirerek ürün miktarlarını karşılaştırmak",
 "Yalnızca yeni çeşitten fideleri tuzlu toprağa dikip bir yıl boyunca ürün miktarını ölçmek",
 "Yeni çeşidi tuzlu toprağa, normal çeşidi tuzsuz toprağa dikip aynı koşullarda ürün miktarlarını karşılaştırmak",
 "Normal ve yeni çeşitten fideleri aynı tuzlulukta topraklara dikip yeni çeşidi daha sık sulayarak ürün miktarlarını karşılaştırmak"],
[None,"Karşılaştırma yapılacak normal çeşit yoktur; yeni çeşidin \"daha dayanıklı\" olup olmadığı anlaşılamaz.",
 "Çeşitlerle birlikte toprağın tuzluluğu da değişir; fark hangi etkene bağlı anlaşılamaz.",
 "Sulama farklı tutulduğu için ürün farkı çeşitten mi sudan mı kaynaklandı ayırt edilemez."],
"Bu deneyde değiştirilecek tek değişken domates çeşidi, ölçülecek değişken ürün miktarıdır. Tuzluluk, ışık, su ve fide sayısı iki çeşit için aynı tutulmalıdır; ancak o zaman ürün farkı çeşide bağlanabilir. C seçeneği karşılaştırma içerdiği için güçlü görünür, ama iki çeşidi farklı topraklara diktiği için tuzun etkisini çeşidin etkisinden ayıramaz.")
# 39
CIZ["P39"]=cubukG(["Soya","Kanola","Ayçiçeği","Alg"],[450,1200,950,9000],"Bir hektardan yıllık yağ (L, temsilî)",renk=["#a5d6a7","#fff176","#ffcc80","#4db6ac"],ylim=(0,10200))
q("grafik_yorumlama","grafikli","orta",
"Bir enerji dergisi, biyoyakıt üretiminde kullanılabilecek bitkilerle alglerin bir hektarlık alandan bir yılda verdiği yağ miktarlarını temsilî verilerle karşılaştırıyor. Dergide, biyoyakıt için tarım arazisi kullanmanın besin üretimini azaltabileceği de belirtiliyor.\n\n**Grafiğe göre gelecekte biyoyakıtın alglerden üretilmesi hangi soruna çözüm olabilir?**",
["Besin tarımına ayrılan alanın azalması sorununa; aynı yağ daha küçük alandan elde edilir.",
 "Alglerin hiç su gerektirmemesi sayesinde kuraklık sorununa",
 "Algden elde edilen yağın besin olarak tüketilmesi sayesinde açlık sorununa",
 "Kanolanın en çok yağ veren bitki olması sayesinde enerji sorununa"],
[None,"Algler suda yetişir; grafik su ihtiyacıyla ilgili bir bilgi vermez.",
 "Dergide algden yakıt üretimi anlatılmaktadır; yağın besin olarak kullanımı söz konusu değildir.",
 "Grafikte en çok yağı alg verir (9000 L); kanola 1200 L'de kalmıştır."],
"Grafikte bir hektardan soya 450 L, kanola 1200 L, ayçiçeği 950 L, alg ise 9000 L yağ vermektedir. Aynı miktar yağ için alglerde çok daha küçük bir alan yeter; bu da besin üretimi için kullanılan tarım arazisinin yakıt üretimine ayrılması sorununu azaltabilir. D seçeneği grafiği yanlış okuyan öğrencinin seçimidir.","P39")
# 40
GEM["P40"]=("""Four panels in a 2x2 grid, each a simple scene. Panel 1 (top left): a coastal rice paddy with a thin white salt crust on the soil edges, rice plants green and healthy with full grain heads. Panel 2 (top right): a dry, cracked field where tall corn plants stand green and healthy while the soil is visibly parched. Panel 3 (bottom left): a hospital room where a doctor gives an injection into the arm of a seated adult patient; a small cooler box with medicine stands on a tray beside them. Panel 4 (bottom right): a greenhouse with tomato plants growing in salty, whitish soil, plants green with many red tomatoes. No text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Bir tarım fuarındaki sunumda, gelecekte kurak ve tuzlu topraklarda besin üretimini artırmayı hedefleyen biyoteknoloji uygulamaları anlatılıyor. Sunumda yanlışlıkla konuyla ilgisi olmayan bir görsel de kullanılmış.\n\n**Çizimdeki görsellerden hangisi sunumun konusuyla ilgili <u>değildir</u>?**",
["3","1","2","4"],
[None,"1. görselde tuz kabuğu bağlamış toprakta sağlıklı pirinç yetişmektedir; sunumun konusudur.",
 "2. görselde kurak, çatlamış toprakta sağlıklı mısır yetişmektedir; kuraklığa dayanıklılık konuyla ilgilidir.",
 "4. görselde tuzlu toprakta domates yetiştirilmektedir; tuza dayanıklılık sunumun konusudur."],
"Sunumun konusu kurak ve tuzlu topraklarda besin üretimidir. 1, 2 ve 4. görsellerde tuzlu ya da kurak toprakta sağlıklı yetişen pirinç, mısır ve domates vardır. 3. görselde ise hastanede bir hastaya ilaç enjekte edilmektedir; bu sahne gen tedavisi gibi sağlık uygulamalarına aittir, tarımsal üretimle ilgili değildir.","P40")
# 41
CIZ["P41"]=dongu(["1. Veri\ntoplama","2. Tahmin\nyapma","3. Tahmini\nsınama","4. Tahmini\ngüncelleme"],renk="#e8f5e9")
q("surec_siralama","görselli","orta",
"Bir araştırma ekibi, plastik parçalayan bakterilerin gelecekte atık tesislerinde kullanılabileceğini tahmin ediyor ve şemadaki döngüye göre çalışıyor. Ekip, 3. aşamada yaptığı denemede bakterinin tesis koşullarında beklenenden çok daha yavaş çalıştığını görüyor.\n\n**Şemadaki döngüye göre ekibin bundan sonra yapması gereken hangisidir?**",
["Tahmini yeni sonuçlara göre düzenleyip yeniden veri toplamak",
 "Beklenmedik sonucu yok sayıp tahmini olduğu gibi duyurmak",
 "Döngüyü bırakıp başka bir konuda çalışmaya başlamak",
 "Tahmini sınamadan doğrudan atık tesislerinde kullanmaya başlamak"],
[None,"Döngüde sınama sonucu tahmini güncellemek için kullanılır; sonucu yok saymak bilimsel değildir.",
 "Döngü, beklenmeyen sonuçların tahmini geliştirmek için kullanıldığını gösterir; çalışmayı bırakmak gerekmez.",
 "Sınama aşaması zaten yapılmış ve beklenmedik sonuç vermiştir; tahmin bu hâliyle uygulamaya geçirilemez."],
"Şemadaki döngüde tahmin sınandıktan sonra 4. aşamada güncellenir ve döngü yeniden veri toplamaya döner. Ekip, bakterinin yavaş çalıştığını gördüğüne göre tahminini bu sonuca göre düzenlemeli (örneğin \"daha uzun sürede kullanılabilir\" demeli) ve yeni veriler toplamalıdır. B seçeneği, tahmini kesin bilgi sanıp beklenmedik sonucu görmezden gelen bir tutumdur.","P41")
# 42
q("hipotez_sinama","bağlam","kolay",
"Kesilen mantarlar havayla temas edince kararır ve çoğu çöpe atılır. Gıda mühendisi Ömer, \"Genleri düzenlenmiş mantar, kesildikten sonra normal mantardan daha geç kararır.\" hipotezini kuruyor. İki mantarı aynı kalınlıkta dilimleyip aynı ortamda bekletiyor.\n\n**Hangi gözlem Ömer'in hipotezini çürütür?**",
["İki mantarın dilimlerinin de ikinci günde kararması","Düzenlenmiş mantarın altıncı, normal mantarın ikinci günde kararması","Düzenlenmiş mantarın da on gün sonunda kararmış olması","Düzenlenmiş mantarın tadının normal mantara benzemesi"],
[None,"Düzenlenmiş mantarın dört gün daha geç kararması hipotezin öngördüğü sonuçtur; onu destekler.",
 "Hipotez hiç kararmayacağını değil, daha geç kararacağını söyler; sonunda kararması onu çürütmez.",
 "Tat, kararma süresi hakkında bilgi vermez; hipotezi ne destekler ne de çürütür."],
"Hipotez, düzenlenmiş mantarın normal mantardan daha geç kararacağını öngörür. Koşullar aynıyken iki mantar aynı günde kararırsa arada süre farkı yoktur ve hipotez çürür. Düzenlenmiş mantarın geç kararması ise hipotezi destekler. C seçeneğini işaretleyen öğrenci, \"daha geç\" ifadesini \"hiçbir zaman\" diye yorumlamıştır.",kurgu="KG10")
# 43
GEM["P43"]=("""Three panels side by side, three different towns, simple scenes. Panel 1: a farming village next to the sea where the fields close to the shore have a white salt crust and the wheat plants there are small and yellow; a farmer stands looking at the field. Panel 2: a fishing harbour where a large black oil slick covers the water and the beach, with oil-covered rocks and a worried fisherman on the pier. Panel 3: a small town hospital corridor where several adult patients wait on chairs beside a door, one of them carrying a medical folder showing a simple kidney drawing (no writing); a nurse stands nearby. No text, no numbers.""",["1. kasaba","2. kasaba","3. kasaba"])
q("karar_tercih","görselli","kolay",
"Bir bakanlık, gelecekte desteklemeyi planladığı biyoteknoloji projelerini üç kasabanın sorunlarına göre seçecek. Kasabaların yaşadığı sorunlar çizimde gösterilmiştir.\n\n**Kasabalara önerilecek projeler hangi seçenekte doğru eşleştirilmiştir?**",
["1: tuza dayanıklı buğday — 2: petrolü parçalayan bakteri — 3: laboratuvarda böbrek dokusu üretimi",
 "1: petrolü parçalayan bakteri — 2: tuza dayanıklı buğday — 3: laboratuvarda böbrek dokusu üretimi",
 "1: laboratuvarda böbrek dokusu üretimi — 2: petrolü parçalayan bakteri — 3: tuza dayanıklı buğday",
 "1: tuza dayanıklı buğday — 2: laboratuvarda böbrek dokusu üretimi — 3: petrolü parçalayan bakteri"],
[None,"1. kasabanın sorunu tarlaların tuzlanmasıdır; petrol sızıntısı 2. kasabadadır.",
 "1. kasabada tarım, 3. kasabada sağlık sorunu vardır; bu iki eşleştirme yer değiştirmiştir.",
 "2. kasabadaki petrol sızıntısına doku üretimi, 3. kasabadaki hastalara bakteri önerilmiştir; ikisi de uygun değildir."],
"Çizimde 1. kasabada deniz kenarındaki tarlalar tuzlanmış ve buğdaylar sararmıştır; tuza dayanıklı buğday çeşidi önerilir. 2. kasabada limanı petrol kaplamıştır; petrolü parçalayan bakteriler uygundur. 3. kasabada böbrek nakli bekleyen hastalar vardır; laboratuvarda böbrek dokusu üretimi bu soruna yöneliktir. Diğer seçeneklerde en az iki eşleştirme sorunla uyuşmaz.","P43")
# 44
q("model_benzetme","bağlam","zor",
"Biyoloji öğretmeni İnci Hanım, insülin üreten bakterileri \"minik ilaç fabrikaları\"na benzetiyor: \"Fabrikaya yeni bir üretim talimatı verilirse fabrika o ürünü üretmeye başlar. Gelecekte aynı yolla bakterilere başka ilaçların talimatları da verilebilir.\"\n\n**Bu benzetmede fabrikaya verilen \"üretim talimatı\" bakteride neye karşılık gelir?**",
["Bakteriye aktarılan ve üretilecek maddeyi belirleyen gen",
 "Bakterinin çoğalması için kullandığı besin",
 "Bakterinin içinde yaşadığı üretim tankı",
 "Bakterinin talimata göre ürettiği ilaç molekülü"],
[None,"Besin fabrikadaki ham maddeye benzer; ne üretileceğini belirleyen talimat değildir.",
 "Tank fabrika binasına benzer; üretilecek ürünü belirlemez.",
 "İlaç fabrikanın ürünüdür; talimatın sonucudur, talimatın kendisi değildir."],
"Benzetmede talimat, fabrikanın ne üreteceğini belirleyen bilgidir. Bakteride bu görevi, insanlardan alınıp bakteriye aktarılan insülin geni yapar; bakteri bu genin bilgisini kullanarak insülin üretir. Besin ham maddeye, tank fabrika binasına, ilaç da ürüne karşılık gelir. Gelecekte bakterilere başka genler aktarılarak farklı ilaçların üretilebileceği tahmini de bu benzetmeye dayanır.")
# 45
CIZ["P45"]=tabloG(["Yıl","Dünya nüfusu (milyar)","Kişi başına tarım arazisi (dekar)"],
 [["2000","6,1","3,6"],["2010","6,9","3,2"],["2020","7,8","2,9"],["2030 (tahmin)","8,5","2,6"],["2050 (tahmin)","9,7","2,2"]],gen=(5.6,2.4))
q("varsayim","tablolu","zor",
"Bir gıda güvenliği raporunda dünya nüfusu ile kişi başına düşen tarım arazisinin değişimi temsilî verilerle verilmiştir. Raporda, bir dekardan alınan ürün miktarını artıracak bitki çeşitleri geliştirmenin gelecekte önem kazanacağı tahmin ediliyor.\n\n**Çizelgedeki eğilim sürerken bir dekardan alınan ürün miktarı hiç artırılamasaydı ne olurdu?**",
["Kişi başına düşen besin miktarı azalırdı.",
 "Kişi başına düşen tarım arazisi artmaya başlardı.",
 "Nüfus artışı kendiliğinden dururdu.",
 "Kişi başına düşen besin miktarı değişmezdi."],
[None,"Çizelgede kişi başına arazi her dönemde azalmaktadır; verimin artmaması bu eğilimi tersine çevirmez.",
 "Çizelgede nüfusun 2050'ye kadar artacağı tahmin edilmektedir; verim nüfusu doğrudan durdurmaz.",
 "Kişi başına arazi azalırken dekar başına ürün aynı kalırsa kişi başına düşen ürün de azalır."],
"Çizelgede nüfus 6,1 milyardan 9,7 milyara çıkarken kişi başına tarım arazisi 3,6 dekardan 2,2 dekara inmektedir. Bir dekardan alınan ürün aynı kalırsa, kişi başına düşen arazi azaldığı için kişi başına düşen besin de azalır. Bu yüzden verimi artıran çeşitlerin önemi artacaktır. D seçeneği, arazinin azalmasının besin miktarına etkisini gözden kaçıran öğrencinin seçimidir.","P45")
# 46
GEM["P46"]=("""Three round glass petri dishes in a row on a black background, top view, each containing the same pale agar layer with the same number (about twelve) of small round bacterial colonies. Dish 1: the colonies do not glow at all, they are plain cream-coloured. Dish 2: the colonies glow with a faint, weak green light. Dish 3: the colonies glow with a very bright, strong green light, clearly the brightest of the three. Next to each dish stands a small identical capped glass vial of clear water sample. No text, no numbers, no labels on vials.""",["1. örnek","2. örnek","3. örnek"])
q("deney_yorumlama","görselli","orta",
"Bir halk sağlığı laboratuvarı, içme sularında zehirli arsenik olup olmadığını hızla anlamak için genleri değiştirilmiş bir bakteri kullanıyor. Bu bakteri arsenikle karşılaşınca yeşil ışık saçıyor; arsenik ne kadar fazlaysa ışık o kadar parlak oluyor. Üç köyden alınan su örnekleri ayrı kaplardaki bakterilere ekleniyor.\n\n**Çizimdeki sonuçlara göre hangi yorum doğrudur?**",
["3. örnekte en fazla arsenik vardır; bu tür bakteriler ileride suların hızlı taranmasında kullanılabilir.",
 "1. örnekte en fazla arsenik vardır; bakteriler arseniği yok ettiği için ışık saçmamıştır.",
 "Üç örnekte de arsenik miktarı aynıdır; ışık farkı bakteri sayısının farklı olmasından kaynaklanır.",
 "2. örnekte hiç arsenik yoktur; çünkü ışık çok zayıftır."],
[None,"Kökte bakterinin arsenikle karşılaşınca ışık saçtığı belirtilmiştir; ışık yoksa arsenik de saptanmamıştır.",
 "Çizimde üç kaptaki koloni sayısı aynıdır; ışık farkı arsenik miktarındaki farka bağlıdır.",
 "Zayıf da olsa ışık saçılması az miktarda arsenik bulunduğunu gösterir."],
"Çizimde üç kapta da aynı sayıda koloni vardır; 1. kapta ışık yok, 2. kapta zayıf, 3. kapta çok parlak ışık vardır. Işık arsenik arttıkça parladığına göre en fazla arsenik 3. örnektedir; 1. örnekte arsenik saptanmamıştır. Bu tür bakteriler pahalı cihazlar olmadan suların hızla taranmasında kullanılabilir. D seçeneği zayıf ışığı ışığın hiç olmaması gibi değerlendirmiştir.","P46")
# 47
CIZ["P47"]=kartlar([("1. Tahmin","Tuza dayanıklı bitkiler yaygınlaşabilir.\nDayanak: Tuzlanan tarım arazileri artıyor."),
 ("2. Tahmin","Plastik parçalayan bakteriler atık tesislerinde kullanılabilir.\nDayanak: Laboratuvarda plastiği parçalayan bakteriler bulundu."),
 ("3. Tahmin","Gen tedavisi yaygınlaşabilir.\nDayanak: Kalıtsal hastalıkların hiçbiri genlerle ilgili değildir."),
 ("4. Tahmin","Algden yakıt üretimi artabilir.\nDayanak: Algler küçük alanda çok yağ üretebiliyor.")],n=31,renk=("#ede7f6","#5e35b1"))
q("hata_bulma","görselli","kolay",
"Yusuf, proje ödevinde gelecekteki biyoteknoloji uygulamalarıyla ilgili tahminlerini ve bu tahminlerin dayanaklarını kartlara yazıyor. Öğretmeni kartlardan birinde dayanağın hem yanlış olduğunu hem de tahminle çeliştiğini söylüyor.\n\n**Öğretmenin sözünü ettiği kart hangisidir?**",
["3. tahmin","1. tahmin","2. tahmin","4. tahmin"],
[None,"Tuzlanan arazilerin artması, tuza dayanıklı bitkilere ihtiyacı artırır; dayanak tahmini destekler.",
 "Laboratuvarda bulunan bakteriler, tesislerde kullanım tahminine uygun bir dayanaktır.",
 "Alglerin küçük alanda çok yağ üretmesi, algden yakıt üretiminin artabileceği tahminini destekler."],
"Bir tahminin dayanağı doğru bir bilgi olmalı ve tahmini desteklemelidir. 3. kartta kalıtsal hastalıkların genlerle ilgili olmadığı yazılmıştır; bu yanlıştır, çünkü kalıtsal hastalıklar genlerdeki değişikliklerden kaynaklanır. Üstelik gen tedavisi hastalıkların genlerle ilgili olmasına dayandığı için bu dayanak tahminle de çelişir. Diğer kartlardaki dayanaklar doğru bilgilerdir ve tahminleri destekler.","P47")
# 48
CIZ["P48"]=cubukG(["Kızamık\n(1950'ler)","Kabakulak\n(1960'lar)","Ebola\n(2010'lar)","Gen temelli\nCOVID-19 aşısı\n(2020)"],[9,4,5,1],"Aşı geliştirme süresi (yıl, yaklaşık)",renk=["#90a4ae","#90a4ae","#90a4ae","#26a69a"],ylim=(0,10.5),gen=(5.6,3.2))
q("oncullu_cikarim","öncüllü","zor",
"Bir sağlık bilimleri sergisinde, bazı aşıların hastalık etkeninin tanınmasından kullanıma sunulmasına kadar geçen yaklaşık süreleri gösteren bir grafik yer alıyor. Son çubuktaki aşı, hastalık etkeninin gen bilgisi kullanılarak geliştirilmiştir.\n\nI. Gen bilgisine dayanan yöntem, grafikteki aşılar arasında geliştirme süresi en kısa olanı sağlamıştır.\nII. Gelecekte ortaya çıkabilecek yeni salgınlara karşı aşıların daha kısa sürede geliştirilebileceği tahmin edilebilir.\nIII. Gen temelli aşılar diğer aşılardan daha az koruyucudur.\n\n**Grafiğe dayanarak yukarıdaki yargılardan hangileri söylenebilir?**",
ONC,["II de söylenebilir; grafikteki kısa süre gelecek için veriye dayalı bir tahmine dayanak olur.",None,"III söylenemez; grafik yalnızca geliştirme süresini gösterir, koruyuculuk hakkında bilgi vermez.","I söylenebilir; gen temelli aşının süresi yaklaşık 1 yıl ile en kısadır."],
"Grafikte kızamık aşısı yaklaşık 9, kabakulak 4, Ebola 5 yılda geliştirilmişken gen bilgisiyle geliştirilen aşı yaklaşık 1 yılda geliştirilmiştir; I söylenebilir. Bu yöntem geliştikçe yeni salgınlarda da aşıların kısa sürede hazırlanabileceği tahmin edilebilir; II söylenebilir. Grafikte koruyuculuk hakkında hiçbir veri yoktur; III söylenemez.","P48",sira=True,dogru="I ve II")
# 49
q("dy_dizisi","bağlam","kolay",
"Bir haberde şunlar yazıyor: \"Genleri düzenlenmiş 40 inekle bir çiftlikte yapılan bir yıllık denemede, ineklerin çıkardığı metan gazı %15 azaldı. Araştırmacılar gelecek yıl 1000 inekle, farklı bölgelerde deneme yapacak.\" Haberi okuyan Defne üç yargı yazıyor:\nI. Bu yöntemin ülkedeki bütün ineklerde metanı %15 azaltacağı kanıtlanmıştır.\nII. Deneme, metan salımının ileride azaltılabileceği tahminine dayanak olur.\nIII. 1000 inekle farklı bir sonuç çıkarsa bugünkü tahmin değiştirilebilir.\n\n**Defne'nin yargıları doğru (D) ya da yanlış (Y) olarak sırayla nasıl değerlendirilir?**",
["Y, D, D","D, D, D","Y, D, Y","Y, Y, D"],
[None,"I yanlıştır; tek çiftlikteki 40 ineğin sonucu ülkedeki bütün inekler için kanıt sayılamaz.",
 "III doğrudur; bilimsel tahminler değişmez değildir, yeni araştırma sonuçlarına göre güncellenir.",
 "II doğrudur; deneme küçük olsa da ölçülmüş bir azalma gösterir ve ölçülü bir tahmine dayanak olur."],
"40 inekle tek çiftlikte yapılan deneme bütün inekler için kanıt değildir; I yanlıştır. Yine de ölçülen %15'lik azalma, metan salımının ileride azaltılabileceği tahminine dayanak olur; II doğrudur. Daha büyük deneme farklı sonuç verirse tahmin güncellenir; III doğrudur. D, D, D seçeneği küçük bir denemenin sonucunu genelleyen öğrencinin seçimidir.",kurgu="KG18")
# 50
GEM["P50"]=("""One scene in a school laboratory, side view. A long wooden bench runs from a bright sunny window on the left to a dark corner on the right. Four identical rectangular seedling trays stand on the bench, each with twelve young rice seedlings of the same size. Trays 1 and 4 are BLUE plastic trays; trays 2 and 3 are ORANGE plastic trays. Trays 1, 2 and 3 stand side by side directly in front of the sunny window. Tray 4 stands far to the right in the dark corner, in shadow, clearly away from the light. Trays 2 and 4 have a visible thin white salt crust on the soil surface; trays 1 and 3 have dark moist soil with no salt. A watering can stands on the floor. No people, no text, no numbers.""",["1","2","3","4"])
q("deney_tasarimi","görselli","zor",
"Bir tarım lisesindeki öğrenciler, \"Genleri değiştirilmiş pirinç, tuzlu toprakta normal pirinçten daha iyi büyür.\" hipotezini sınamak istiyor. Turuncu tepsilerde genleri değiştirilmiş pirinç, mavi tepsilerde normal pirinç fideleri vardır. Öğrenciler 2 ve 4. tepsileri karşılaştırmayı planlıyor; ancak düzenekte bir hata var.\n\n**Çizimdeki düzenekte hangi tepsi nasıl değiştirilirse hipotez doğru biçimde sınanabilir?**",
["4. tepsi pencerenin önüne, diğerlerinin yanına alınmalıdır.",
 "2. tepsideki tuzlu toprak tuzsuz toprakla değiştirilmelidir.",
 "4. tepsideki normal pirinç yerine genleri değiştirilmiş pirinç ekilmelidir.",
 "1. tepsi karanlık köşeye, 4. tepsinin yanına taşınmalıdır."],
[None,"2. tepsi tuzsuz toprağa alınırsa hipotezdeki tuzlu toprak koşulu ortadan kalkar.",
 "4. tepsiye de değiştirilmiş pirinç ekilirse iki tepside aynı çeşit olur; çeşitlerin farkı sınanamaz.",
 "1. tepsi karşılaştırmada kullanılmaz; onu taşımak 2 ile 4 arasındaki ışık farkını gidermez."],
"Hipotezde karşılaştırılacak değişken pirinç çeşidi, sabit tutulacak koşul tuzlu topraktır. Çizimde 2 (turuncu) ve 4 (mavi) tepsilerinde tuzlu toprak vardır, çeşitler farklıdır; bu doğru bir seçimdir. Ancak 2. tepsi pencere önünde, 4. tepsi karanlık köşededir; ışık da farklı olduğu için büyüme farkı çeşide bağlanamaz. 4. tepsi ışık alan yere taşınınca tek fark çeşit olur.","P50")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: laboratory materials laid out neatly on a white bench, seen from slightly above. Left: six identical clear glass jars with lids in a row. Next to them: a small pile of cut pieces of a thin plastic shopping bag and a small digital kitchen scale. Middle: one capped glass bottle of cloudy pale-yellow liquid (bacteria culture) and a plastic dropper/pipette. Right: two small laboratory incubator cabinets with glass doors, side by side (one could be set warm, one cool), a glass laboratory thermometer and a bottle of distilled water. Nothing else on the bench. No people, no text, no numbers, no readable scale markings.""",[])
o("deney_tasarimi","orta",
"Bir biyoteknoloji şirketi, plastik parçalayan bir bakterinin gelecekte soğuk iklimdeki atık tesislerinde de kullanılıp kullanılamayacağını merak ediyor. Şirketin genç araştırmacısı Tuğba, laboratuvardaki malzemelerle (çizim) bir deney planlayacak.",
[("Tuğba'nın araştırmasına uygun, sınanabilir bir hipotez yazınız.","Örnek: \"Sıcaklık düştükçe bakterinin belli bir sürede parçaladığı plastik miktarı azalır.\" ya da \"Bakteri 10 °C'ta da 30 °C'taki kadar plastik parçalar.\"",2,
  "Sıcaklık ile parçalanan plastik miktarı arasında bir ilişki kurup ilişkinin yönünü belirtmeyen cevap (\"sıcaklık bakteriyi etkiler\") 1 puan; sıcaklığı hiç içermeyen cevap 0 puan."),
 ("Çizimdeki malzemeleri kullanarak deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: kavanozların bekletildiği sıcaklık (iki etüvün farklı sıcaklığa ayarlanması). Bağımlı: belli süre sonunda tartılarak bulunan kalan plastik kütlesi. Kontrol: her kavanozdaki plastik kütlesi, eklenen bakteri miktarı, su miktarı, bekleme süresi.",3,
  "Bağımsız değişkeni sıcaklık olarak yazan 1 puan; bağımlı değişkeni tartıyla ölçülen kalan plastik olarak yazan 1 puan; kontrol değişkenlerinden en az ikisini (plastik kütlesi, bakteri miktarı, su, süre) yazan 1 puan alır. Yalnızca \"bakteri\" yazıp miktarını belirtmeyen kontrol cevabına bu puan verilmez."),
 ("Altı kavanozu nasıl gruplandıracağınızı ve sonuçların güvenilir olması için neden bakteri eklenmeyen kavanozlar da kullanmanız gerektiğini açıklayınız.","Her etüve üç kavanoz: ikisine eşit miktarda plastik + su + bakteri, birine yalnız plastik + su. Bakterisiz kavanoz kontrol grubudur; plastiğin azalmasının bakteriden mi yoksa sıcaklıktan ya da sudan mı kaynaklandığını ayırt etmeyi sağlar.",3,
  "Kavanozları iki sıcaklığa ayırıp bakterisiz kontrol kavanozu kullanan ama kontrolün neden gerekli olduğunu açıklamayan cevap 2 puan; yalnızca kavanozları iki sıcaklığa eşit dağıtan, kontrol kavanozundan söz etmeyen cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=cizgiG([2014,2016,2018,2020,2022],[[18,20,22,25,28],[6,6.5,7,7.2,7.5]],["Nakil bekleyen hasta","Yapılan organ nakli"],"Yıl","Kişi sayısı (bin, temsilî)",ylim=(0,32),deger=(0,1))
o("grafik_yorumlama","orta",
"Bir sağlık raporunda bir ülkede organ nakli bekleyen hasta sayısı ile yapılan organ nakli sayısının yıllara göre değişimi temsilî verilerle grafikte gösterilmiştir.",
[("2014 ve 2022 yıllarında bekleyen hasta sayısı ile yapılan nakil sayısı arasındaki farkı grafikten okuyarak hesaplayınız ve farkın nasıl değiştiğini yazınız.","2014: 18 − 6 = 12 bin; 2022: 28 − 7,5 = 20,5 bin. Fark artmaktadır.",2,
  "İki farktan yalnız birini doğru hesaplayan ya da farkları doğru bulup değişimin yönünü yazmayan cevap 1 puan."),
 ("Grafikteki eğilim sürerse gelecekte bu soruna çözüm olabilecek bir biyoteknoloji uygulaması öneriniz ve önerinizi bugünkü bir çalışmaya dayandırınız.","Hastanın kendi hücrelerinden laboratuvarda doku ve organ üretimi; bugün laboratuvarda deri gibi dokular ve küçük organ parçaları üretilebilmektedir.",2,
  "Uygun bir uygulama yazıp dayanağını belirtmeyen cevap 1 puan; organ eksikliğiyle ilgisi olmayan bir uygulama (ör. tuza dayanıklı bitki) 0 puan."),
 ("Önerdiğiniz uygulamanın yaygınlaşmadan önce hangi bakımdan araştırılması gerektiğini bir gerekçeyle yazınız.","Üretilen dokunun vücutta uzun süre güvenli çalışıp çalışmadığı, vücudun onu reddedip reddetmediği araştırılmalıdır; çünkü organlar ömür boyu kullanılacaktır ve olası zararlar sonradan ortaya çıkabilir.",2,
  "Araştırılması gereken bir konu yazıp gerekçesini belirtmeyen cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=kartlar([("A","Gelecekte bütün hastalıklar gen tedavisiyle kesinlikle yok olacak."),
 ("B","Kuraklığa dayanıklı buğday tarla denemelerinde başarılı oldu; ileride kurak bölgelerde ekilebilir."),
 ("C","Bakteriler 2030 yılında dünyadaki bütün plastikleri yok edecek.")],sutun=3,n=20,renk=("#fce4ec","#ad1457"))
o("hata_bulma","kolay",
"Gülce, okul panosu için \"Biyoteknolojinin Geleceği\" başlıklı bir köşe hazırlıyor ve üç tahmin kartı yazıyor. Öğretmeni, kartlardan yalnızca birinin bilimsel tahmin özelliği taşıdığını söylüyor.",
[("Hangi kart bilimsel tahmin özelliği taşır? İki gerekçe yazınız.","B kartı. Gerekçeler: bugünkü bir araştırmaya (tarla denemesi) dayanır; sonucu \"ekilebilir\" diyerek olasılık diliyle ifade eder.",2,
  "B kartını seçip yalnız bir gerekçe yazan cevap 1 puan."),
 ("A ve C kartlarındaki ortak hatayı yazınız.","İkisi de bir dayanak göstermeden kesin ve aşırı genelleyici ifadeler (\"kesinlikle\", \"bütün\") kullanır.",2,
  "Kesin dil ya da dayanaksızlık hatalarından yalnız birini belirten cevap 1 puan."),
 ("C kartını bilimsel bir tahmine dönüştürerek yeniden yazınız.","Örnek: \"Laboratuvarda plastiği parçalayan bakteriler bulunduğu için ileride bu bakteriler atık tesislerinde plastik miktarını azaltmak için kullanılabilir.\"",2,
  "Kesin dili olasılık diliyle değiştirip bir dayanak eklemeyen ya da dayanak ekleyip yine kesin dil kullanan cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=tabloG(["Haftalık sulama (L/m²)","Normal mısır (kg/dekar)","Kuraklığa dayanıklı mısır (kg/dekar)"],
 [["30","1000","980"],["20","700","900"],["10","300","750"],["5","100","500"]],gen=(5.8,2.1))
o("deney_yorumlama","zor",
"Bir tarım enstitüsü, gen aktarımıyla geliştirilmiş kuraklığa dayanıklı bir mısır çeşidini normal mısırla aynı tarlada, farklı sulama miktarlarında deniyor ve verimleri çizelgedeki gibi ölçüyor.",
[("Sulama azaldıkça iki çeşidin veriminin nasıl değiştiğini çizelgeden örnek vererek karşılaştırınız.","İkisinin de verimi azalır; ama normal mısır 1000'den 100 kg'a (onda birine) inerken dayanıklı mısır 980'den 500 kg'a (yarısına) iner. Dayanıklı mısırın verimi çok daha az düşer.",3,
  "İki çeşidin de azaldığını yazıp azalma miktarlarını karşılaştırmayan cevap 1 puan; karşılaştırmayı doğru yapıp çizelgeden sayı kullanmayan cevap 2 puan."),
 ("Bol suyun olduğu bir bölgede (30 L/m²) çiftçinin dayanıklı çeşide geçmesi için güçlü bir neden var mıdır? Çizelgeye dayanarak açıklayınız.","Yoktur; 30 L/m²'de iki çeşidin verimi hemen hemen aynıdır (1000 ve 980 kg). Dayanıklı çeşidin üstünlüğü su azaldıkça ortaya çıkar.",2,
  "\"Yoktur\" deyip çizelgedeki değerlere dayanmayan cevap 1 puan."),
 ("Bölgede gelecekte yağışların azalacağı tahmin ediliyorsa bu çeşidin önemi hakkında bir tahmin yazınız.","Yağışlar azaldıkça normal mısırın verimi çok düşeceği için kuraklığa dayanıklı çeşidin önemi artabilir ve daha çok ekilebilir.",2,
  "Önemin artacağını yazıp gerekçeyi yağışın azalmasıyla ilişkilendirmeyen cevap 1 puan.")],"P54")
# O5
o("gorus_degerlendirme","orta",
"Okulun münazara kulübü \"Laboratuvarda üretilen et gelecekte yaygınlaşmalı mı?\" konusunu tartışıyor.\nLale: \"Bu yöntem otlak ve su ihtiyacını azaltabilir, bu yüzden desteklenmeli.\"\nUmut: \"Bu etin uzun süre tüketilmesinin sağlığa etkileri henüz yeterince bilinmiyor.\"\nRüya: \"Laboratuvar eti yaygınlaşırsa hayvancılıkla geçinen ailelerin işleri etkilenebilir.\"",
[("Lale'nin görüşü bilimsel bir tahmin olarak kabul edilebilir mi? Gerekçesiyle yazınız.","Kabul edilebilir; laboratuvar etinin daha az arazi ve su kullandığını gösteren karşılaştırmalara dayanır ve \"azaltabilir\" diyerek olasılık dili kullanır.",2,
  "\"Edilebilir\" deyip yalnız veriye dayanmayı ya da yalnız olasılık dilini gerekçe gösteren cevap 1 puan."),
 ("Umut ve Rüya'nın dikkat çektiği konular hangi bakımdan farklıdır? Açıklayınız.","Umut insan sağlığına olası etkilere (bilimsel olarak araştırılması gereken bir konu), Rüya ise toplumsal ve ekonomik etkilere (iş ve geçim) dikkat çekmiştir.",2,
  "Konulardan yalnız birini doğru adlandıran cevap 1 puan."),
 ("Umut'un kaygısını gidermek için bilim insanlarının neler yapabileceğini bir örnekle yazınız.","Bu eti uzun süre tüketen gönüllüler ya da deney hayvanları üzerinde kontrollü ve uzun süreli araştırmalar yapılabilir; sonuçlar bağımsız kurumlarca incelenebilir.",2,
  "Araştırma yapılması gerektiğini yazıp nasıl bir araştırma olacağını (uzun süreli, kontrollü) belirtmeyen cevap 1 puan.")])
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Köprülerde betonda oluşan ince çatlaklardan su sızar ve içteki demir paslanır. Bir araştırma ekibi, suyla temas edince çoğalan ve kireç üreten bir bakteriyi betona karıştırarak çatlakların kendiliğinden kapanmasını hedefliyor. Ekibin elinde aynı büyüklükte ve aynı genişlikte çatlağı olan sekiz beton blok vardır; blokların dördüne bakteri karıştırılmıştır.",
[("Çatlakların kapanmasının bakteriden kaynaklanıp kaynaklanmadığını gösterecek deneyi, grupları ve ölçülecek değişkeni belirterek yazınız.","Bakterili dört blok ile bakterisiz dört blok aynı sıcaklıkta, eşit miktarda suyla aynı süre ıslatılır. Başlangıçta ve süre sonunda çatlak genişliği ölçülür; iki grubun ortalamaları karşılaştırılır.",3,
  "Grupları ve ölçülecek değişkeni yazıp eşit tutulacak koşulları belirtmeyen cevap 2 puan; yalnız bakterili blokları gözlemeyi öneren cevap 1 puan."),
 ("Deney sonunda çatlaklar iki grupta da aynı ölçüde daralırsa ulaşılacak sonucu gerekçesiyle yazınız.","Daralma bakteriye bağlanamaz; bakterisiz bloklar da aynı ölçüde daraldığına göre suyla temas gibi ortak bir etken yeterli olmuştur.",2,
  "Bakterinin etkisi olmadığını yazıp bakterisiz grubu gerekçe göstermeyen cevap 1 puan."),
 ("Bakterili çatlaklar iki ayda kapanırsa bu betonun köprülerde kullanımı için bilimsel bir tahmin ve önce araştırılması gereken bir konu yazınız.","Örnek: \"Bu beton ileride köprülerin bakım giderini azaltabilir.\" Önce bakterinin betonun içinde yıllarca canlı kalıp kalmadığı ya da betonun dayanıklılığının değişip değişmediği araştırılmalıdır.",2,
  "Yalnız tahmini ya da yalnız araştırılacak konuyu yazan cevap 1 puan; \"köprüler artık hiç yıkılmayacak\" gibi kesin yargıya puan verilmez.")])
# O7
CIZ["P57"]=akis2(["Hastanın kemik iliğinden kan yapıcı hücreler alınır.","Hücrelere laboratuvarda sağlam gen aktarılır.","Sağlam geni taşıyan hücreler çoğaltılır.","Hücreler hastanın kanına geri verilir."],dikey=True,n=34,gen=(3.6,4.2))
o("surec_siralama","orta",
"Bir kan hastalığının tedavisinde kullanılan gen tedavisinin aşamaları şemada verilmiştir. Bu yöntemin gelecekte başka kalıtsal hastalıklarda da kullanılabileceği tahmin ediliyor.",
[("Şemadaki 2. aşama yapılmadan hücreler hastaya geri verilseydi tedavi başarılı olur muydu? Açıklayınız.","Olmazdı; hücreler hâlâ hastalığa yol açan hatalı geni taşırdı ve sağlam gen bulunmadığı için hastalık devam ederdi.",2,
  "\"Olmazdı\" deyip hücrelerin hâlâ hatalı gen taşıyacağını belirtmeyen cevap 1 puan."),
 ("Bu tedaviyi alan bir hastanın ileride doğacak çocuklarına sağlam gen aktarılır mı? Gerekçesiyle yazınız.","Aktarılmaz; tedavi yalnızca kan yapıcı vücut hücrelerine uygulanır, üreme hücrelerindeki genler değişmez.",2,
  "\"Aktarılmaz\" deyip gerekçe olarak vücut hücresi-üreme hücresi ayrımını kullanmayan cevap 1 puan."),
 ("Bu yöntemin gelecekte başka hastalıklarda kullanılabilmesi için hangi bilginin bilinmesi gerektiğini yazınız.","Hastalığa yol açan hatalı genin hangisi olduğu ve hangi hücrelerde çalıştığı bilinmelidir.",2,
  "Hatalı genin bilinmesi gerektiğini yazıp hangi hücreye uygulanacağını belirtmeyen (ya da tersini yapan) cevap 1 puan.")],"P57")
# O8
GEM["P58"]=("""One scene: a small research greenhouse at a polar research station, side view cut-away. Outside the greenhouse: snow, ice and a grey sky, a thermometer-like frost on the glass, no sun visible. Inside: rows of small leafy green plants growing in shallow trays of water (hydroponics) under long purple-pink LED lamps; a small water tank with a pump in the corner, nearly empty; a researcher in a warm jacket checks a plant. Some plants in one tray are pale and small. No text, no numbers.""",[])
o("varsayim","zor",
"Antarktika'daki bir araştırma istasyonunda, çizimdeki küçük serada taze sebze yetiştiriliyor. Serada ısıtma ve aydınlatma için çok enerji harcanıyor, su da buzların eritilmesiyle sınırlı miktarda elde ediliyor.",
[("Sebzelere genetik mühendisliğiyle kazandırılacak iki özellik öneriniz ve her birini serada gözlenen bir koşulla ilişkilendiriniz.","Düşük sıcaklıkta büyüyebilme (ısıtma için harcanan enerjiyi azaltır); az ışıkta büyüyebilme (aydınlatma enerjisini azaltır); az suyla yetişebilme (su sınırlıdır).",2,
  "Uygun iki özellik yazıp yalnız birini serada gözlenen koşulla ilişkilendiren cevap 1 puan."),
 ("Seradaki ışıklar bir hafta boyunca tamamen kapatılsaydı bitkilerde ne gözlenirdi? Nedeniyle yazınız.","Bitkiler zayıflar, sararır ve büyümeleri durur; çünkü ışık olmadan fotosentez yapamaz, besin üretemezler.",2,
  "Bitkilerin zarar göreceğini yazıp nedeni fotosentezle ilişkilendirmeyen cevap 1 puan."),
 ("Önerdiğiniz bitkinin istasyonda kullanılmadan önce hangi koşullarda denenmesi gerektiğini yazınız.","Önce laboratuvarda istasyondakine benzer düşük sıcaklık, az ışık ve az su koşullarında normal çeşitle karşılaştırmalı olarak denenmelidir.",2,
  "Deneme yapılması gerektiğini yazıp istasyon koşullarının taklit edilmesini ya da normal çeşitle karşılaştırmayı belirtmeyen cevap 1 puan.")],"P58")
# O9
GEM["P59"]=("""One coastal scene in a cold northern sea, side view with a cut-away of the water. Floating ice pieces near the shore; a large black oil slick spreads on the water surface from a damaged small tanker ship in the background. On the rocky beach, a cleanup worker in a yellow protective suit sprays a liquid from a tank on his back onto the oily water near the shore. Under the water surface (cut-away): small fish swimming and clusters of fish eggs attached to seaweed close to where the liquid is sprayed. No text, no numbers.""",[])
o("karar_tercih","zor",
"Soğuk bir kuzey denizinde yaşanan petrol sızıntısında, petrolü parçalayan bakteri içeren bir sıvı kıyıya püskürtülüyor (çizim). Laboratuvar denemelerinde bu bakterinin 25 °C'ta petrolün %80'ini, 5 °C'ta %15'ini bir haftada parçaladığı biliniyor.",
[("Çizimdeki ortam koşullarına bakarak bu bakterinin burada beklenen etkiyi gösterip göstermeyeceğini tahmin ediniz ve gerekçenizi yazınız.","Göstermeyebilir; çizimde su buzlu ve soğuktur, bakteri 5 °C'ta petrolün yalnızca %15'ini parçalamaktadır.",2,
  "Etkinin az olacağını yazıp gerekçe olarak suyun soğukluğunu ve verilen yüzdeleri kullanmayan cevap 1 puan."),
 ("Çizimde suyun altında görülen canlılar düşünülerek bu uygulamadan önce yapılması gereken bir araştırma öneriniz.","Bakterinin ya da sıvının balıklara ve balık yumurtalarına zarar verip vermediği araştırılmalıdır.",2,
  "Canlılara etki araştırılmalı deyip balık/yumurtayı ya da çizimdeki canlıları belirtmeyen genel cevap 1 puan."),
 ("Bu bölgede gelecekte kullanılmak üzere nasıl bir bakteri geliştirilmesini önerirsiniz? İki özellik yazınız.","Soğuk suda (ör. 5 °C) da yüksek oranda petrol parçalayabilen ve diğer deniz canlılarına zarar vermeyen bir bakteri.",2,
  "İki özellikten yalnız birini yazan cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=cizgiG([2008,2012,2016,2020,2024],[[100,40,12,6,3]],["Bir kişinin genlerini okuma maliyeti"],"Yıl","Maliyet (bin TL, temsilî)",ylim=(0,115),gen=(5.4,3.1),deger=(0,))
o("grafik_yorumlama","orta",
"Bir insanın bütün genlerinin okunması, hangi hastalıklara yatkın olduğunu göstermeye yardım eder. Bir şehir hastanesinin yöneticisi Cengiz Bey, bu incelemeyi ileride herkese sunup sunamayacaklarını düşünürken maliyetin yıllara göre değişimini inceliyor.",
[("Maliyetin 2008-2012 ve 2020-2024 yılları arasında ne kadar azaldığını hesaplayarak azalmanın hızını karşılaştırınız.","2008-2012: 100 − 40 = 60 bin TL; 2020-2024: 6 − 3 = 3 bin TL. Maliyet iki dönemde de azalmış, ama azalma miktarı çok küçülmüştür.",3,
  "İki azalmayı doğru hesaplayıp karşılaştırma yapmayan cevap 2 puan; yalnız bir dönemi doğru hesaplayan cevap 1 puan."),
 ("Grafikteki eğilime dayanarak 2028 yılı maliyeti için bir tahmin yazınız ve tahmininizi gerekçelendiriniz.","Örnek: 2028'de maliyet 3 bin TL'nin biraz altına, 1-2 bin TL'ye inebilir; çünkü maliyet hâlâ azalmaktadır ama azalma yavaşlamıştır, sıfırlanması beklenmez.",2,
  "3 bin TL'nin altında bir değer yazıp azalmanın yavaşladığını belirtmeyen cevap 1 puan; sıfır ya da artış yazan cevap 0 puan."),
 ("Bu incelemenin ucuzlayıp yaygınlaşmasının doğurabileceği bir yararı ve bir sorunu yazınız.","Yarar: Hastalıklara yatkınlık erken öğrenilip önlem alınabilir. Sorun: Kişilerin genetik bilgileri izinsiz paylaşılabilir ya da ayrımcılık için kullanılabilir.",2,
  "Yalnız yararı ya da yalnız sorunu açıklayan cevap 1 puan.")],"P60")
# O11
GEM["P61"]=("""Three panels side by side showing the same garden compost bin cut open in side view at three times. In each panel two cups are buried in the dark compost at the same depth: on the left a white bioplastic cup made from corn starch, on the right a transparent ordinary petroleum plastic cup. Panel 1 (start): both cups are whole and complete. Panel 2 (later): the white bioplastic cup is cracked, thinner and has several holes, about half of it missing; the transparent plastic cup is unchanged. Panel 3 (end): only a few small white fragments remain of the bioplastic cup; the transparent plastic cup is still whole and unchanged. Small earthworms visible in the compost. No text, no numbers.""",["Başlangıç","6. hafta","12. hafta"])
o("deney_yorumlama","kolay",
"Bir belediyenin geri dönüşüm biriminde, mısır nişastasından yapılmış biyoplastik bardak ile petrol kökenli plastik bardak aynı kompost kutusuna gömülerek 12 hafta izleniyor. Gözlemler çizimde verilmiştir.",
[("Çizime göre iki bardağın kompostta parçalanmasını karşılaştırınız.","Biyoplastik bardak 6. haftada çatlayıp delinmiş, 12. haftada neredeyse tamamen parçalanmıştır; petrol kökenli plastik bardak 12 haftada hiç değişmemiştir.",2,
  "Yalnız bir bardağın değişimini yazan ya da zaman bilgisini kullanmadan \"biri parçalandı\" diyen cevap 1 puan."),
 ("Bu gözleme dayanarak gelecekteki ambalaj kullanımıyla ilgili bilimsel bir tahmin yazınız.","Biyoplastik ambalajların kullanımı arttıkça çöp alanlarında uzun süre kalan plastik miktarı azalabilir.",2,
  "Tahmin yazıp gözleme dayandırmayan ya da kesin dil (\"plastik sorunu bitecek\") kullanan cevap 1 puan."),
 ("Sonuçların güvenilirliğini artırmak için deneyde yapılabilecek iki iyileştirme yazınız.","Her bardaktan birden fazla örnek kullanmak (tekrar); bardakların kütlesini başlangıçta ve sonunda tartmak; deneyi farklı kompost kutularında tekrarlamak.",2,
  "Yalnız bir iyileştirme yazan cevap 1 puan.")],"P61")
# O12
CIZ["P62"]=zaman([("1982","Bakteride insan insülini üretildi."),("2000'ler","Tuza ve kuraklığa dayanıklı bitki denemeleri başladı."),("2010'lar","Laboratuvarda deri dokusu üretildi."),("2020'ler","3B yazıcıyla küçük organ dokuları üretiliyor."),("2040","?")],n=13,gen=(6,2.3))
o("oncullu_cikarim","orta",
"Bilim tarihi sergisindeki zaman çizelgesinde biyoteknolojinin bazı gelişmeleri sıralanmış, 2040 yılı ziyaretçilerin tahmin yazması için boş bırakılmıştır.",
[("Çizelgedeki gelişmelerden en az ikisine dayanarak 2040 kutusuna yazılabilecek bilimsel bir tahmin yazınız.","Örnek: \"Laboratuvarda deri dokusu ve küçük organ dokuları üretilebildiği için 2040'ta bazı organların hastanın kendi hücrelerinden üretilip nakilde kullanılması mümkün olabilir.\"",3,
  "Çizelgedeki yalnız bir gelişmeye dayanan tahmin 2 puan; dayanak göstermeyen ama olasılık diliyle yazılmış tahmin 1 puan; kesin dille yazılmış dayanaksız tahmin 0 puan."),
 ("Tahmininizin gerçekleşip gerçekleşmeyeceğini 2040'tan önce anlamak için hangi gelişmeleri izlemek gerektiğini yazınız.","Laboratuvarda üretilen organ dokularının büyüklüğündeki artış, hayvan deneyleri ve klinik denemelerin sonuçları izlenmelidir.",2,
  "İzlenecek bir gelişme yazıp bunun tahminle ilişkisini kurmayan cevap 1 puan.")],"P62")
# O13
CIZ["P63"]=tabloG(["Fasulye çeşidi","100 g'daki demir (mg)","Dekar başına verim (kg)","Pişme süresi (dk)"],
 [["Normal","6","250","90"],["Demirce zengin X","10","240","95"],["Demirce zengin Y","11","150","90"]],gen=(6,1.8),fs=9)
o("karsilastirma","zor",
"Demir eksikliğine bağlı kansızlığın yaygın olduğu bir bölge için, ıslah ve gen teknolojileriyle demir bakımından zenginleştirilmiş iki fasulye çeşidi geliştiriliyor. Çeşitlerin özellikleri çizelgede verilmiştir.",
[("X ve Y çeşitlerini normal çeşitle iki yönden karşılaştırınız.","İkisinde de demir normal çeşitten fazladır (10 ve 11 mg'a karşı 6 mg). X'in verimi normal çeşide yakındır (240 kg), Y'nin verimi çok düşüktür (150 kg).",2,
  "Yalnız demir miktarını ya da yalnız verimi karşılaştıran cevap 1 puan."),
 ("Bölge çiftçilerine hangi çeşidin önerilmesi daha uygundur? Çizelgeden iki veriyle gerekçelendiriniz.","X çeşidi; demiri normal çeşitten belirgin biçimde fazladır (10 mg) ve verimi neredeyse aynıdır (240 kg). Y'nin demiri biraz daha fazla olsa da verimi çok düşüktür.",3,
  "X'i seçip tek veriyle gerekçelendiren cevap 2 puan; Y'yi yalnız demirinin en yüksek olduğu için seçen cevap 1 puan."),
 ("Bu çeşidin gelecekte bölgedeki kansızlık vakalarına etkisi hakkında bir tahmin yazınız ve bu tahmini sınamak için hangi verinin toplanacağını belirtiniz.","Çeşit yaygınlaşırsa kansızlık vakaları azalabilir; bunu sınamak için bölgedeki kansızlık vakalarının sayısı çeşit kullanılmadan önce ve sonra karşılaştırılmalıdır.",2,
  "Tahmini doğru yazıp sınanacak veriyi belirtmeyen cevap 1 puan.")],"P63")
# O14
GEM["P64"]=("""Two panels side by side. Panel 1: a rocky mountain nature reserve with only three wild mountain goats (Anatolian wild goat, curved long horns) standing on rocks; empty grassy slopes around them; a ranger with binoculars watches from far away. Panel 2: a clean genetic bank laboratory: a large metal liquid-nitrogen storage tank with its lid open releasing white cold vapour, small labelled-free tubes in a rack, and a scientist in protective gloves placing a small tube into the tank. No text, no numbers.""",["Koruma alanı","Gen bankası"])
o("neden_sonuc","orta",
"Nesli tükenme tehlikesindeki bir dağ keçisi türünün koruma alanında yalnızca birkaç bireyi kalmıştır. Bilim insanları bu bireylerden alınan hücreleri gen bankasında saklıyor ve gelecekte klonlamayla birey sayısını artırmayı düşünüyor (çizim).",
[("Hücrelerin gen bankasında saklanmasının gelecekteki olası yararını yazınız.","Türün son bireyleri ölse bile saklanan hücrelerden ileride klonlama gibi yöntemlerle yeni bireyler elde edilebilir.",2,
  "Hücrelerin saklandığını tekrar edip gelecekteki kullanımını (yeni birey elde etme) belirtmeyen cevap 1 puan."),
 ("Klonlamayla elde edilen bireylerin türün genetik çeşitliliğini neden artıramayacağını açıklayınız.","Klonlar hücresi alınan bireyin genetik kopyasıdır; yeni gen çeşitleri oluşmaz, yalnızca var olan genler çoğaltılır.",2,
  "Klonların aynı genlere sahip olduğunu yazıp bunu çeşitlilikle ilişkilendirmeyen cevap 1 puan."),
 ("Türün korunması için klonlamanın yanında yapılması gereken bir önlem yazınız ve gerekçesini belirtiniz.","Yaşam alanının korunması ve avlanmanın yasaklanması; klonlanan bireyler de yaşayacak uygun bir ortama ihtiyaç duyar, tehlikenin nedeni ortadan kalkmazsa birey sayısı yine azalır.",2,
  "Uygun bir önlem yazıp gerekçesini belirtmeyen cevap 1 puan.")],"P64")
# O15 — çözüm tasarlatan
o("deney_tasarimi","zor",
"Bir kasabanın içinden geçen dere, eski bir fabrikadan sızan ağır metallerle kirlenmiştir. Belediye, gelecekte bu sorunu biyoteknolojiyle çözmek için öğrencilerden öneri istiyor.",
[("Bu soruna çözüm olabilecek bir biyoteknoloji uygulaması tasarlayınız; kullanılacak canlıyı ve kazandırılacak özelliği yazınız.","Örnek: Ağır metalleri suda tutup köklerinde biriktirebilen bir su bitkisi ya da ağır metalleri zararsız hâle getirebilen bir bakteri geliştirilmesi.",2,
  "Uygun bir canlı yazıp kazandırılacak özelliği belirtmeyen (ya da tersi) cevap 1 puan."),
 ("Tasarımınızın işe yarayıp yaramadığını laboratuvarda nasıl sınayacağınızı kontrol grubu da içerecek biçimde yazınız.","Aynı miktarda kirli dere suyu içeren kaplardan birine canlı eklenir, diğerine eklenmez; belli süre sonra iki kaptaki ağır metal miktarı ölçülüp karşılaştırılır. Sıcaklık, ışık ve süre aynı tutulur.",3,
  "Canlılı ve canlısız kapları karşılaştırıp ölçülecek değişkeni (ağır metal miktarı) belirten ama sabit koşullardan söz etmeyen cevap 2 puan; yalnız \"canlıyı suya koyup bakarım\" düzeyinde kalan cevap 1 puan."),
 ("Uygulama dereye taşınmadan önce dikkate alınması gereken bir olası riski ve bunu azaltmak için bir önlemi yazınız.","Ağır metal biriktiren bitkilerin hayvanlarca yenmesiyle metallerin besin zincirine geçmesi; bitkiler belli aralıklarla toplanıp güvenli biçimde bertaraf edilebilir.",2,
  "Riski yazıp önlem önermeyen ya da önlem yazıp riski belirtmeyen cevap 1 puan.")])
