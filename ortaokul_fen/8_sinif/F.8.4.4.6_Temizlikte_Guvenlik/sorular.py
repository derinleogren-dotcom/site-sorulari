KOD="F.8.4.4.6"; AD="Asit ve bazların temizlik malzemesi olarak kullanılması esnasında oluşabilecek tehlikelerle ilgili gerekli tedbirleri alır."
from ciz import *
# ---- bu kazanıma özgü çizim yardımcıları (tablo, kart, grafik, ağaç, kap/düzenek)
import textwrap, re as _re, numpy as np
import matplotlib.ticker as _mt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, Ellipse
def _w(t,n): return "\n".join(textwrap.fill(s,n,break_long_words=False) if s else "" for s in str(t).split("\n"))
def _vir(s): return _re.sub(r"(\d)\.(\d)",r"\1,\2",str(s))
def _et(v,b): return ("%"+_vir(f"{v:g}")) if b=="%" else _vir(f"{v:g}")+b
def tabw(bas,sat,gen=(6,2.4),gw=None,fs=9,wr=None,baslik="",vurgu=None):
    """Elle çizilen tablo: hücre metinleri sarılır, satır yükseklikleri kendiliğinden ayarlanır."""
    n=len(bas); gw=gw or [1]*n; wr=wr or [max(4,int(gen[0]*12.5*9/fs*g/sum(gw))-2) for g in gw]
    def f(ax):
        ax.axis("off"); X=np.cumsum([0]+[g/sum(gw) for g in gw])
        rows=[[_w(c,wr[j]) for j,c in enumerate(bas)]]+[[_w(_vir(c),wr[j]) for j,c in enumerate(r)] for r in sat]
        hs=[max(c.count("\n")+1 for c in r)+.7 for r in rows]; H=sum(hs); y=1
        for i,r in enumerate(rows):
            h=hs[i]/H*(.9 if baslik else 1)
            for j,c in enumerate(r):
                fc="#dbe8f5" if i==0 else ("#fff9c4" if vurgu and (i-1) in vurgu else "white")
                ax.add_patch(Rectangle((X[j],y-h),X[j+1]-X[j],h,fc=fc,ec="#555",lw=.9,transform=ax.transAxes))
                ax.text((X[j]+X[j+1])/2,y-h/2,c,ha="center",va="center",fontsize=fs,weight="bold" if i==0 else "normal",transform=ax.transAxes)
            y-=h
        if baslik: ax.text(.5,1.0,baslik,ha="center",va="bottom",fontsize=fs+.5,weight="bold",transform=ax.transAxes)
    return (f,gen)
def kartlar(liste,sut=2,gen=(6,3),w=30,baslik="",renk="#e3f2fd",fs=9):
    n=len(liste); sat=(n+sut-1)//sut
    def f(ax):
        ax.set_xlim(0,sut*10); ax.set_ylim(0,sat*4+(1 if baslik else 0)); ax.axis("off")
        for i,(et,t) in enumerate(liste):
            r,c=divmod(i,sut); x=c*10+.3; y=(sat-1-r)*4+.3
            ax.add_patch(FancyBboxPatch((x,y),9.4,3.4,boxstyle="round,pad=0,rounding_size=.4",fc=renk,ec="#455a64",lw=1.2))
            ax.text(x+.85,y+1.7,et,ha="center",va="center",fontsize=10.5,weight="bold",bbox=dict(boxstyle="circle,pad=.3",fc="#fff9c4",ec="#555"))
            ax.text(x+1.8,y+1.7,_w(t,w),ha="left",va="center",fontsize=fs)
        if baslik: ax.text(sut*5,sat*4+.5,baslik,ha="center",va="center",fontsize=10,weight="bold")
    return (f,gen)
def cizgiG(x,ys,etik,xl,yl,baslik="",stil=("-o","-s","-^","-D"),ylim=None,gen=(5.4,3.1),yatay=None,yatay_et="",xt=None):
    def f(ax):
        for y,e,s_ in zip(ys,etik,stil): ax.plot(x,y,s_,label=e,lw=1.6,ms=5)
        ax.set_xticks(xt if xt is not None else x); ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.35)
        ax.tick_params(labelsize=9)
        if ylim: ax.set_ylim(*ylim)
        if yatay is not None:
            ax.axhline(yatay,ls="--",c="#c62828",lw=1.1)
            if yatay_et: ax.text(x[0],yatay,yatay_et,ha="left",va="bottom",fontsize=9,color="#c62828")
        if len(ys)>1: ax.legend(fontsize=9)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False)
        ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        ax.xaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)
def cubukG(kat,deg,yl,baslik="",renk="#5c9bd5",gen=(5.4,3.0),yatay=False,birim="",ylim=None,xl=""):
    def f(ax):
        if yatay:
            ax.barh(kat,deg,color=renk,ec="k"); ax.invert_yaxis(); ax.set_xlabel(yl,fontsize=9.5)
            for i,v in enumerate(deg): ax.text(v+max(deg)*.015,i,_et(v,birim),va="center",fontsize=9)
            ax.set_xlim(0,max(deg)*1.15)
        else:
            ax.bar(kat,deg,color=renk,ec="k"); ax.set_ylabel(yl,fontsize=9.5)
            for i,v in enumerate(deg): ax.text(i,v+max(deg)*.02,_et(v,birim),ha="center",fontsize=9)
            ax.set_ylim(*(ylim or (0,max(deg)*1.18)))
            if xl: ax.set_xlabel(xl,fontsize=9.5)
        ax.tick_params(labelsize=9); ax.spines[["top","right"]].set_visible(False)
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen)
def ciftG(kat,s1,s2,e1,e2,yl,baslik="",gen=(5.6,3.1),renk=("#64b5f6","#ffb74d"),birim="",ust=1.22):
    def f(ax):
        x=np.arange(len(kat)); w=.38; m=max(max(s1),max(s2))
        ax.bar(x-w/2,s1,w,color=renk[0],ec="k",label=e1); ax.bar(x+w/2,s2,w,color=renk[1],ec="k",label=e2)
        for i,(a,b) in enumerate(zip(s1,s2)):
            ax.text(i-w/2,a+m*.02,_et(a,birim),ha="center",fontsize=8.5); ax.text(i+w/2,b+m*.02,_et(b,birim),ha="center",fontsize=8.5)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9); ax.set_ylabel(yl,fontsize=9.5); ax.legend(fontsize=9,loc="upper center",ncol=2)
        ax.set_ylim(0,m*ust); ax.spines[["top","right"]].set_visible(False)
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen)
def agac(ifade,gen=(6.2,5.4)):
    """Tanılayıcı dallanmış ağaç: 7 ifade (1 | 2,3 | 4-7), 8 çıkış."""
    def f(ax):
        ax.set_xlim(0,12.6); ax.set_ylim(.1,8.2); ax.axis("off")
        X=[1.75,5.55,9.35]; ys=[[4.1],[6.1,2.1],[7.1,5.1,3.1,1.1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                ax.text(X[lv],y,_w(ifade[k],19),ha="center",va="center",fontsize=8.6,zorder=3,
                        bbox=dict(boxstyle="round,pad=.35",fc="#e3f2fd",ec="#1565c0",lw=1.1))
                ax.text(X[lv]-1.62,y+.62,str(k+1),fontsize=8,weight="bold",color="#1565c0",zorder=4)
                k+=1
                hed=[(X[lv+1]-1.62,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.55,y+.45),(11.55,y-.45)]
                for n_,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.62,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.0,color="#555"),zorder=1)
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.17 if et=="D" else -.17),et,ha="center",va="center",fontsize=8.5,weight="bold",color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.42,ty,str(2*j+n_+1),ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="circle,pad=.22",fc="#fff9c4",ec="#555"))
        ax.text(12.0,8.0,"Çıkış",ha="center",fontsize=8.5,weight="bold")
    return (f,gen)
def akisG(adim,gen=(6,1.9),w=14,fs=9,renk="#e3f2fd"):
    n=len(adim)
    def f(ax):
        W=10/n; ax.set_xlim(0,10); ax.set_ylim(0,1); ax.axis("off")
        for i,a in enumerate(adim):
            x=i*W
            ax.add_patch(FancyBboxPatch((x+.08,.12),W-.55,.76,boxstyle="round,pad=0,rounding_size=.08",fc=renk,ec="#333",lw=1.1))
            ax.text(x+.08+(W-.55)/2,.5,_w(a,w),ha="center",va="center",fontsize=fs)
            if i<n-1: ax.annotate("",(x+W+.06,.5),(x+W-.45,.5),arrowprops=dict(arrowstyle="-|>",lw=1.4))
    return (f,gen)
def beher(ax,x,y,w=1.2,h=1.5,sivi=.6,renk="#bbdefb",et=None,fs=9,kapak=False):
    """Basit cam kap: sol-alt köşe (x,y)."""
    ax.add_patch(Rectangle((x,y),w,h*sivi,fc=renk,ec="none",zorder=1))
    ax.plot([x,x,x+w,x+w],[y+h,y,y,y+h],c="#37474f",lw=1.6,zorder=3)
    if kapak: ax.add_patch(Rectangle((x-.06,y+h),w+.12,.1,fc="#78909c",ec="#37474f",lw=1,zorder=3))
    if et: ax.text(x+w/2,y-.12,et,ha="center",va="top",fontsize=fs)
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
GEM["P01"]=("""Three panels side by side, each showing one possible storage place for household cleaning bottles in the same bright kitchen, straight front view, same scale in all panels. Panel 1: a low cabinet under the kitchen sink at floor level with its door wide open and no lock; four plastic cleaning bottles (a white bleach bottle, a blue spray bottle, a green bottle, a small orange bottle) stand on the cabinet floor; a toddler of about two years sits on the floor right next to the open door, reaching a hand toward the bottles. Panel 2: an open wooden shelf at adult waist height on the kitchen wall; the same cleaning bottles stand directly next to a loaf of bread, a bowl of apples and two drinking glasses. Panel 3: a closed wall cabinet mounted high above the refrigerator, far above the reach of the same toddler who stands on the floor below; the cabinet door has a visible small plastic child-safety latch; the cabinet is drawn as a cut-away so that the same cleaning bottles are visible standing inside with their caps closed, and no food is inside. No text, no numbers, no letters on bottles.""",["1","2","3"])
q("karar_tercih","görselli","kolay",
"İki yaşında bir çocuğu olan Aslı Hanım yeni bir eve taşınmıştır. Temizlik ürünlerini koyabileceği üç yeri mutfakta belirleyip fotoğraflamıştır.\n\n**Aslı Hanım'ın fotoğrafladığı yerlerden hangisini seçmesi en güvenlisidir?**",
["3; ürünler çocuğun ulaşamayacağı yükseklikte, kilidi olan kapalı bir dolaptadır.",
 "1; ürünler yere yakın durduğu için düşüp kırılma ve dökülme tehlikesi yoktur.",
 "2; ürünler göz önünde durduğu için ne zaman biteceği kolayca görülür.",
 "1; dolap lavabonun altında olduğu için dökülen ürün hemen yıkanabilir."],
[None,"Yere yakın ve kapağı açık dolap, iki yaşındaki çocuğun en kolay ulaştığı yerdir; kırılma tehlikesinin az olması zehirlenme tehlikesini ortadan kaldırmaz.",
 "2. fotoğrafta ürünler ekmek ve bardakların yanındadır; yiyeceğe bulaşma ve yanlışlıkla kullanılma tehlikesi vardır.",
 "Lavabonun yakınlığı bir kolaylık sağlar ama 1. fotoğraftaki çocuk ürünlere elini uzatmaktadır; asıl tehlike çocuğun ürüne ulaşmasıdır."],
"Fotoğraflar karşılaştırıldığında 1'de ürünler kapağı açık alt dolapta çocuğun hemen yanında, 2'de yiyeceklerle aynı raftadır. 3'te ürünler buzdolabının üstündeki, çocuk kilidi takılı kapalı dolapta ve yiyeceklerden ayrıdır; çocuk bu yüksekliğe ulaşamaz. B ve D seçenekleri 1. yerin bir kolaylığını öne çıkarır ama küçük çocuğun ürünü ağzına alma tehlikesini gözden kaçırır.","P01")
# 2
q("neden_sonuc","bağlam","kolay",
"Banyodaki inatçı lekeleri çıkarmak isteyen Berk, \"İki güçlü ürünü birleştirirsem daha iyi temizler.\" diyerek çamaşır suyunu tuz ruhuyla aynı kovaya dökmek istiyor. Annesi onu hemen durduruyor.\n\n**Annesinin Berk'i durdurmasının bilimsel nedeni aşağıdakilerden hangisidir?**",
["İki ürün tepkimeye girerek solunduğunda zehirleyen bir gaz oluşturur.",
 "İki ürün birbirinin etkisini yok eder ve karışım hiç temizlemez.",
 "Karışım hızla ısınarak plastik kovanın erimesine yol açar.",
 "Karışımın kokusu kalıcı olduğu için banyo günlerce kullanılamaz."],
[None,"Asıl tehlike ürünlerin boşa gitmesi değildir; karışımdan zehirli bir gaz çıkar ve bu gaz solunum yollarına zarar verir.",
 "Bu karışımın en önemli tehlikesi kovanın erimesi değil, açığa çıkan zehirli gazdır.",
 "Sorun kokunun kalıcılığı değildir; açığa çıkan gaz kısa sürede bile solunduğunda öksürük, nefes darlığı ve zehirlenmeye yol açar."],
"Çamaşır suyu ile tuz ruhu gibi asidik bir ürün karıştırıldığında tepkime sonucunda klor gazı açığa çıkar. Bu gaz solunduğunda göz, burun ve akciğerleri tahriş eder; kapalı bir banyoda ciddi zehirlenmeye yol açabilir. B seçeneği güçlü bir çeldiricidir; karışımın işe yaramayacağını düşünen öğrenci asıl tehlikeyi, yani zehirli gazı gözden kaçırır.")
# 3
CIZ["P02"]=cizgiG([0,5,10,15,20,25,30],[[100,93,87,82,78,75,72],[100,72,50,34,23,15,10],[100,52,27,14,7,4,2]],
  ["Pencere kapalı","Pencere açık","Pencere açık + aspiratör"],"Temizlik bittikten sonra geçen süre (dk)","Havadaki buhar miktarı (birim)",ylim=(0,108),yatay=20,yatay_et="güvenli sınır",gen=(5.6,3.3))
q("veri_yorumlama","grafikli","orta",
"Bir temizlik firmasında çalışan Doruk, güçlü bir banyo temizleyicisi kullandıktan sonra havadaki buhar miktarını bir sensörle ölçüyor. Ölçümü üç farklı havalandırma koşulunda tekrarlıyor. Firma, buhar miktarı 20 birimin altına inmeden banyoya girilmemesini istiyor.\n\n**Grafiğe göre aspiratörün de çalıştırılması, banyoya güvenle girme zamanını kaç dakika öne alır?**",
["5","10","15","25"],
["Grafikte iki çizgi arasındaki fark yanlış aralıkta okunmuştur; pencere açıkken buhar 25. dakikada, aspiratörle 15. dakikada sınırın altına iner.",
 None,
 "15. dakika, aspiratör çalışırken banyoya girilebilecek zamandır; sorulan iki zaman arasındaki farktır.",
 "25. dakika, yalnız pencere açıkken girilebilecek zamandır; fark değil, zamanın kendisidir."],
"Grafikte kesikli çizgi 20 birimlik güvenli sınırı gösterir. Yalnız pencere açıkken buhar 20. dakikada 23 birim, 25. dakikada 15 birimdir; sınırın altına ilk kez 25. dakikada iner. Aspiratör de çalışırken 15. dakikada 14 birime inmiştir; bu nedenle güvenli giriş 25 − 15 = 10 dakika öne alınır. 15 ve 25 seçenekleri, farkı değil zamanlardan birini okuyan öğrenciyi yakalar.","P02",sira=True,dogru="10")
# 4
GEM["P03"]=("""Three panels side by side showing the same adult man (short dark hair, blue T-shirt) doing three steps of bathroom cleaning in order. Panel 1: in a bathroom he wears yellow rubber gloves and clear safety goggles and holds a tall blue plastic descaler bottle, reading the small printed area on its back. Panel 2: in the kitchen he pours the blue liquid from the descaler bottle into an empty, transparent, standard 0.5-litre drinking-water bottle with a typical water-bottle shape and a white cap; a glass of water and a jug stand next to it on the counter, so the filled water bottle clearly looks like a drinking bottle. Panel 3: back in the bathroom, still wearing gloves and goggles, he scrubs the bathtub with a sponge while the bathroom window is wide open. No text, no numbers, no labels or logos on any bottle.""",["1","2","3"])
q("hata_bulma","görselli","orta",
"Levent Bey hafta sonu banyosunu temizlerken yaptıklarını sırasıyla fotoğraflıyor ve fotoğrafları sağlık ocağının \"Güvenli Temizlik\" yarışmasına gönderiyor. Jüri, fotoğraflardan birinde ciddi bir güvenlik hatası buluyor.\n\n**Jürinin hata bulduğu fotoğraf ve bu hatanın yol açabileceği tehlike hangi seçenekte doğru verilmiştir?**",
["2; ürün su sanılarak içilebilir.",
 "1; eldiven ürünün etkisini azaltır.",
 "3; açık pencere buharı içeri çeker.",
 "2; ürün şişeyi eritip dökülür."],
[None,"Eldiven ve gözlük kullanmak doğru bir önlemdir; ürünün temizleme gücünü değil, cildin zarar görmesini azaltır.",
 "Açık pencere buharın dışarı çıkmasını sağlar; havalandırma temizlik sırasında alınması gereken bir önlemdir.",
 "Hatanın yapıldığı fotoğraf doğru seçilmiştir ama tehlike yanlıştır; asıl tehlike ürünün içme suyu sanılmasıdır."],
"1. fotoğrafta Levent Bey eldiven ve gözlük takıp etiketi okumakta, 3. fotoğrafta pencereyi açık tutarak temizlik yapmaktadır; bunlar doğru davranışlardır. 2. fotoğrafta kireç çözücüyü bir su şişesine aktarmıştır ve şişe, su bardağı ile sürahinin yanındadır. Temizlik ürünü orijinal kabından ayrılınca etiketsiz kalır ve su sanılarak içilebilir; D seçeneği doğru fotoğrafı gösterse de tehlikeyi yanlış belirtir.","P03")
# 5
q("olumsuz_kok","bağlam","kolay",
"Bir apartman yöneticisi, merdiven boşluğundaki tuvaletleri kireç çözücüyle temizleyecek olan görevli için bir yönerge hazırlıyor. Yönergeyi okuyan bir komşu, maddelerden birinin güvenlik açısından yanlış olduğunu fark ediyor.\n\n**Yönergede yer alması <u>uygun olmayan</u> madde aşağıdakilerden hangisidir?**",
["Ürün daha iyi etki etsin diye kapıyı kapatıp kapalı alanda uzun süre çalış.",
 "Çalışmaya başlamadan önce lastik eldiven ve koruyucu gözlük tak.",
 "Kullanacağın miktarı ürünün etiketindeki talimata göre belirle.",
 "Temizlik sırasında pencereyi aç ya da aspiratörü çalıştır."],
[None,"Eldiven ve gözlük, aşındırıcı ürünün cilde ve göze sıçramasına karşı alınan doğru bir önlemdir.",
 "Etiketteki miktara uymak gereksiz buhar oluşumunu ve ürünün boşa harcanmasını önler; doğru bir maddedir.",
 "Havalandırma, ürünün buharının ortamda birikmesini önler; yönergede bulunması gerekir."],
"Kireç çözücü asidik bir üründür ve kullanılırken keskin, tahriş edici bir buhar çıkarır. Kapalı bir alanda uzun süre kalmak bu buharın solunmasına, göz ve solunum yollarının zarar görmesine yol açar. Diğer üç madde eldiven-gözlük, doğru miktar ve havalandırma gibi alınması gereken tedbirlerdir; A ise tehlikeyi artırır.")
# 6
CIZ["P04"]=tabw(["Ürün","pH","Kullanıldığı yer"],[["Kireç çözücü","1","Musluk, lavabo"],["Bulaşık deterjanı","7","Tabak, bardak"],["Cam temizleyici","10","Cam, ayna"],["Çamaşır suyu","12","Fayans, beyaz çamaşır"],["Lavabo açıcı","14","Tıkalı gider"]],gen=(5.2,2.5),gw=[1.4,.6,1.6])
q("karsilastirma","tablolu","orta",
"Bir temizlik şirketi, yeni çalışanlarına verdiği eğitimde beş ürünün pH değerlerini tabloyla gösteriyor. Eğitmen, cildi en çok aşındıran iki ürün için kalın lastik eldiven ve gözlük kullanmayı zorunlu tutuyor.\n\n**Tablodaki değerlere göre bu kural hangi iki ürün için konmuştur?**",
["Kireç çözücü ve lavabo açıcı","Çamaşır suyu ve lavabo açıcı","Kireç çözücü ve çamaşır suyu","Bulaşık deterjanı ve cam temizleyici"],
[None,"İkisi de baziktir; yalnız bazların cildi aşındırdığı sanılmıştır. pH'ı 1 olan kireç çözücü de kuvvetli bir asittir.",
 "Çamaşır suyu (pH 12) güçlü bir bazdır ama pH'ı 14 olan lavabo açıcı daha kuvvetlidir.",
 "Bu ürünlerin pH'ı 7'ye en yakın olanlardır; cilde en az zarar verenlerdir."],
"Asit ve bazların aşındırıcılığı pH değeri 7'den uzaklaştıkça artar. Tabloda 7'den en uzak değerler kireç çözücünün pH 1 değeri (kuvvetli asit) ile lavabo açıcının pH 14 değeridir (kuvvetli baz). B seçeneğini işaretleyen öğrenci yalnız bazları tehlikeli sanmış, kuvvetli asidin de cildi yakabileceğini gözden kaçırmıştır.","P04")
# 7
def _eldiven_duzenek():
    def f(ax):
        ax.set_xlim(0,10.2); ax.set_ylim(-1.0,4.4); ax.set_aspect("equal"); ax.axis("off")
        for i,(ad,c,h) in enumerate([("Lateks","#fff1b8",None),("Nitril","#90caf9",None),("Pamuklu kumaş","#ffffff","///")]):
            x=.4+i*3.5
            ax.add_patch(Rectangle((x,0),2.4,.35,fc="#eceff1",ec="#37474f",lw=1.2))          # petri
            ax.add_patch(Rectangle((x+.2,.35),2.0,.08,fc="#64b5f6",ec="#1565c0",lw=.8))      # mavi turnusol
            ax.add_patch(Rectangle((x+.05,.43),2.3,.14,fc=c,ec="#555",lw=1,hatch=h))         # malzeme
            ax.add_patch(Polygon([(x+1.05,2.9),(x+1.35,2.9),(x+1.27,1.6),(x+1.13,1.6)],fc="#e0e0e0",ec="#37474f"))
            ax.add_patch(Rectangle((x+.98,2.9),.44,.55,fc="#ef9a9a",ec="#37474f"))
            for d in (1.25,.95): ax.add_patch(Circle((x+1.2,d),.07,fc="#bbdefb",ec="#1565c0"))
            ax.text(x+1.2,-.25,ad,ha="center",va="top",fontsize=10,weight="bold")
            ax.text(x+1.6,2.3,"3 damla\nkireç çözücü",fontsize=8.5,va="center")
        ax.text(.4,4.3,"Her kapta malzeme parçasının altında mavi turnusol kâğıdı vardır.\nKâğıt kızarana kadar geçen süre ölçülür.",fontsize=9,va="top")
    return (f,(6.2,2.9))
CIZ["P05"]=_eldiven_duzenek()
q("deney_tasarimi","görselli","orta",
"Eldiven üreten bir fabrikada staj yapan Selin, farklı malzemelerin asidik temizlik ürünlerine karşı ne kadar koruyucu olduğunu araştırmak için bir düzenek hazırlıyor ve her kapta kronometreyi aynı anda başlatıyor.\n\n**Selin'in düzeneğindeki değişkenler hangi seçenekte doğru eşleştirilmiştir?**",
["Bağımsız: malzemenin cinsi — Kontrol: damlatılan ürünün miktarı",
 "Bağımsız: damlatılan ürünün miktarı — Kontrol: malzemenin cinsi",
 "Bağımsız: kâğıdın kızarma süresi — Kontrol: malzemenin cinsi",
 "Bağımsız: malzemenin cinsi — Kontrol: kâğıdın kızarma süresi"],
[None,"Düzenekte her kaba 3 damla ürün damlatılmıştır; ürün miktarı değiştirilmemiş, sabit tutulmuştur.",
 "Kâğıdın kızarma süresi deneyin sonucudur, yani bağımlı değişkendir; Selin'in değiştirdiği bir şey değildir.",
 "Bağımsız değişken doğru seçilmiştir ama kızarma süresi sabit tutulan değil, ölçülen değişkendir."],
"Düzenekte üç kapta lateks, nitril ve pamuklu kumaş olmak üzere farklı malzemeler vardır; Selin'in değiştirdiği değişken malzemenin cinsidir. Her kaba aynı miktarda (3 damla) kireç çözücü damlatılmıştır, bu kontrol değişkenidir; turnusol kâğıdının kızarma süresi ise ölçülen bağımlı değişkendir. D seçeneği en güçlü çeldiricidir: kontrol değişkeni ile ölçülen değişkeni karıştıran öğrenci bu seçeneği işaretler.","P05")
# 8
q("gorus_degerlendirme","bağlam","orta",
"Sağlık bilgisi dersinde öğretmen şu durumu tartışmaya açıyor: \"Üç yaşındaki bir çocuk, lavabo açıcı şişesinin kapağını açıp içindekinden bir yudum içmiştir.\" Öğrenciler ilk yapılması gerekenler hakkında görüş bildiriyor.\nNehir: \"Ürün mideden çıksın diye çocuk hemen kusturulmalı.\"\nOnur: \"Ürünün kutusu yanımıza alınıp hemen 114 Ulusal Zehir Danışma Merkezi aranmalı.\"\nPelin: \"Lavabo açıcı bazik olduğu için çocuğa bol limon suyu içirip ürünü nötrleştirmeliyiz.\"\n\n**Hangi öğrencinin görüşü doğrudur?**",
["Yalnız Onur","Nehir ve Onur","Onur ve Pelin","Yalnız Nehir"],
[None,"Aşındırıcı bir ürün yutulduğunda kusturmak yemek borusunun ve ağzın ikinci kez yanmasına yol açar; Nehir'in görüşü yanlıştır.",
 "Evde nötrleştirme denemek yeni bir tepkimeye ve zarara yol açabilir; uzman önerisi olmadan çocuğa bir şey içirilmez.",
 "Kusturmak, aşındırıcı ürünün yemek borusundan geri gelirken dokuları yeniden yakmasına yol açar."],
"Lavabo açıcı kuvvetli bir bazdır ve geçtiği dokuları yakar. Bu ürün yutulduğunda kusturulursa ağız, yutak ve yemek borusu ikinci kez zarar görür; bu nedenle Nehir'in önerisi yanlıştır. Pelin'in önerisi de evde tepkime oluşturmaya çalışmak olduğu için tehlikelidir. Doğru davranış, ürünün kutusu ve etiketiyle birlikte 114'ü aramak ve uzmanların yönlendirmesine uymaktır.")
# 9
def _tebesir():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(-2.6,3.0); ax.set_aspect("equal"); ax.axis("off")
        for x,ad,kab in ((1.0,"1. kap: Sirke",True),(5.6,"2. kap: Su",False)):
            beher(ax,x,0,2.4,2.4,.62,"#fff3e0" if kab else "#e3f2fd")
            ax.add_patch(Rectangle((x+.85,.05),.7,.45,fc="#fafafa",ec="#616161",lw=1.1,zorder=2))
            if kab:
                for (dx,dy,r) in ((.9,.8,.08),(1.3,1.1,.06),(1.05,1.35,.07),(1.5,.7,.05),(1.2,.6,.05),(.8,1.15,.05)):
                    ax.add_patch(Circle((x+dx,dy),r,fc="white",ec="#8d6e63",lw=.8,zorder=2))
            ax.text(x+1.2,2.65,ad,ha="center",fontsize=10,weight="bold")
        ax.text(5,-.35,"Tebeşir parçalarının kütlesi",ha="center",va="top",fontsize=9.5,weight="bold")
        for i,(a,b,c) in enumerate((("","Başta","10 dk sonra"),("1. kap","5,0 g","4,1 g"),("2. kap","5,0 g","5,0 g"))):
            y=-.95-i*.5
            for j,(t,xx) in enumerate(((a,2.6),(b,5.0),(c,7.4))): ax.text(xx,y,t,ha="center",va="center",fontsize=9.5,weight="bold" if i==0 or j==0 else "normal")
        ax.plot([1.6,8.4],[-1.2,-1.2],c="#555",lw=.8)
    return (f,(5.0,3.1))
CIZ["P06"]=_tebesir()
q("model_benzetme","görselli","zor",
"Fen öğretmeni Gökhan Bey, mutfak tezgâhlarının çoğunun mermerden yapıldığını, mermer ile tebeşirin ise aynı ana maddeden (kalsiyum karbonat) oluştuğunu hatırlatıyor. Ardından sirke ve su ile bir model kurup sonuçları tahtaya yazıyor.\n\n**Gökhan Bey'in bu modelle vermek istediği güvenlik uyarısı aşağıdakilerden hangisidir?**",
["Kireç çözücü gibi asidik ürünler mermer tezgâhı aşındıracağından bu yüzeylerde kullanılmamalıdır.",
 "Su da mermeri zamanla aşındırdığından mermer tezgâhlar ıslak bezle silinmemelidir.",
 "Asidik ürünler yalnız metal yüzeylere zarar verdiğinden mermer tezgâhta güvenle kullanılabilir.",
 "Sirke tebeşiri çözdüğüne göre mermer tezgâh sirkeyle temizlendiğinde daha parlak hâle gelir."],
[None,"Modelde suya konan tebeşirin kütlesi 5,0 g'da kalmıştır; su tebeşiri aşındırmamıştır.",
 "Modelde asidik sirke, mermerle aynı maddeden yapılmış tebeşiri köpürterek aşındırmıştır; asitlerin mermere zararı açıktır.",
 "Kütle azalması yüzeyin parlamadığını, aşınıp madde kaybettiğini gösterir."],
"Modelde tebeşir mermeri, sirke ise asidik kireç çözücüyü temsil eder. Sirkedeki tebeşirin çevresinde gaz kabarcıkları oluşmuş ve kütlesi 5,0 g'dan 4,1 g'a inmiştir; sudaki tebeşirin kütlesi değişmemiştir. Buna göre asidik ürünler mermerle tepkimeye girerek onu aşındırır; mermer yüzeylerde kireç çözücü kullanılmamalıdır. B seçeneği su kabındaki sonucu yanlış okuyan öğrenciyi yakalar.","P06")
# 10
CIZ["P07"]=kartlar([("K","Ürünün kutusu alınır ve 114 Ulusal Zehir Danışma Merkezi aranır."),("L","Göz kapakları parmaklarla açık tutulur."),
                     ("M","Göz ovuşturulmadan hemen akan temiz suyun altına gidilir."),("N","Göz en az 15 dakika boyunca bol suyla yıkanır.")],sut=2,gen=(6.2,2.6),w=27,
                    baslik="Göze temizlik ürünü sıçrarsa ne yapılır?")
q("surec_siralama","görselli","orta",
"Okulun sağlık kulübü, temizlik ürünü göze sıçradığında yapılacakları anlatan bir pano hazırlıyor. Kartlar panoya karışık sırayla asılmıştır.\n\n**Kulüp kartlardaki adımları hangi sırayla dizmelidir?**",
["M, L, N, K","K, M, L, N","M, N, L, K","L, M, K, N"],
[None,"Zehir danışma hattını aramak önemlidir ama ilk dakikalarda gözün yıkanmaya başlanması gecikmemelidir; yıkama önce gelir.",
 "Gözü yıkamadan önce kapakların açık tutulması gerekir; kapaklar kapalıyken yıkanan gözde ürün kalır.",
 "Akan suyun altına gitmeden göz kapaklarını açmak tek başına işe yaramaz ve yıkama tamamlanmadan arama yapılmıştır."],
"Göze aşındırıcı bir ürün sıçradığında zaman kaybetmeden ve gözü ovuşturmadan akan suyun altına gidilir (M). Su gözün her yerine ulaşsın diye kapaklar açık tutulur (L) ve göz en az 15 dakika yıkanır (N); ardından ürünün kutusuyla 114 aranır (K). B seçeneğini işaretleyen öğrenci aramayı öne almış, yıkamanın her saniyesinin önemli olduğunu gözden kaçırmıştır.","P07")
# 11
q("onculu","öncüllü","orta",
"Lavabo açıcı bir ürünün etiketinde şu bilgiler yazmaktadır: \"İçerik: sodyum hidroksit. Ürünü tıkalı gidere dökün, üzerine bir bardak soğuk su ekleyin. Başka temizlik ürünleriyle karıştırmayın. Kullanırken lastik eldiven ve koruyucu gözlük takın.\" Hakan bu etiketle ilgili şu çıkarımları yapıyor:\n\nI. Eldiven ve gözlük uyarısı, ürünün cildi ve gözü aşındırabilmesinden kaynaklanır.\nII. Giderde başka bir üründen kalıntı varsa ürün dökülmeden önce gider bol suyla akıtılmalıdır.\nIII. Ürün bazik olduğu için cilde değmesi zararsızdır; yalnız asitler cildi yakar.\n\n**Hakan'ın çıkarımlarından hangileri doğrudur?**",
ONC,["II'deki önlem de doğrudur; etiket ürünün başka ürünlerle karışmamasını istemektedir.",None,
 "III yanlıştır; sodyum hidroksit kuvvetli bir bazdır ve cildi asitler kadar yakabilir.",
 "I de doğrudur; III ise bazların zararsız olduğu yanılgısına dayanır."],
"Sodyum hidroksit kuvvetli bir bazdır; cilde ve göze değdiğinde yanık oluşturur, bu yüzden etikette eldiven ve gözlük istenir (I). Etiket ürünün başka ürünlerle karıştırılmamasını söyler; giderde kalmış bir ürün de karışmaya yol açacağı için önce bol suyla akıtılmalıdır (II). III, \"yalnız asitler yakar\" yanılgısına dayanır; kuvvetli bazlar da aşındırıcıdır.",None,sira=True,dogru="I ve II")
# 12
CIZ["P08"]=agac(["Çamaşır suyu ile tuz ruhu karıştırılırsa zehirli bir gaz oluşur.",
 "Biten temizlik ürününün kabı yıkanıp su şişesi olarak kullanılabilir.","Temizlik ürünleri yiyeceklerle aynı rafta saklanabilir.",
 "Lavabo açıcı kullanılırken eldiven takmaya gerek yoktur.","Göze sıçrayan temizlik ürünü bol suyla yıkanır.",
 "Temizlikten sonra ortam havalandırılmalıdır.","Kireç çözücü mermer tezgâhta güvenle kullanılabilir."])
q("tanilayici_agac","görselli","zor",
"Kübra, kardeşi için temizlik güvenliğiyle ilgili bir tanılayıcı dallanmış ağaç hazırlıyor. Kardeşi 1. ifadeden başlayacak; ifadeyi doğru bulursa D okunu, yanlış bulursa Y okunu izleyerek bir çıkışa ulaşacak.\n\n**Bütün ifadeleri doğru değerlendiren kardeş hangi çıkışa ulaşır?**",
["2","3","4","8"],
["2. ifadeye D diyen 4. ifadeye geçer; temizlik ürünü kabının su şişesi olarak kullanılabileceğini düşünen bu yolla 2. çıkışa ulaşır.",
 None,
 "5. ifade doğrudur; göze sıçrayan ürün bol suyla yıkanır. Bu ifadeye Y diyen 4. çıkışa ulaşır.",
 "1. ifadeye Y diyen öğrenci ağacın alt koluna geçer; çamaşır suyu ile tuz ruhunun zehirli gaz oluşturduğunu bilmeyen bu yolla 8. çıkışa ulaşır."],
"1. ifade doğrudur (zehirli klor gazı oluşur), D okuyla 2. ifadeye geçilir. 2. ifade yanlıştır; temizlik ürünü kabı içme suyu için kullanılmaz, Y okuyla 5. ifadeye ulaşılır. 5. ifade doğrudur; D okuyla 3. çıkışa varılır. 4. çıkış, son ifadeyi yanlış bulan öğrencinin ulaştığı en güçlü çeldiricidir.","P08",sira=True,dogru="3")
# 13
CIZ["P09"]=tabw(["Ev","Kazanın nasıl olduğu"],[["1","Üç yaşındaki çocuk, lavabo altındaki kapaksız dolaptan aldığı çamaşır suyunu ağzına götürdü."],
  ["2","Su şişesine aktarılan kireç çözücü, su sanılarak bir yudum içildi."],["3","Kapalı banyoda iki ürün karıştırılınca öksürük ve nefes darlığı başladı."],
  ["4","Eldivensiz kullanılan lavabo açıcı, elde kızarıklık ve yanık yaptı."]],gen=(6,2.6),gw=[.5,4],wr=[6,62])
q("varsayim","tablolu","zor",
"Bir ilçe sağlık müdürlüğü, bir ay içinde evlerde yaşanan dört temizlik kazasını tabloda özetliyor. Müdürlüğe göre bu evlerde \"Temizlik ürünleri yalnız kendi kabında ve kilitli bir dolapta saklanır.\" kuralı uygulanıyor olsaydı bazı kazalar hiç yaşanmayacaktı.\n\n**Tablodaki kazalardan hangileri bu kuralla önlenebilirdi?**",
["1 ve 2","Yalnız 1","1, 2 ve 3","2 ve 4"],
[None,"2. evdeki kaza da ürünün kendi kabından başka bir kaba aktarılmasından kaynaklanmıştır; kural bunu da önler.",
 "3. evdeki kaza ürünlerin karıştırılmasıyla olmuştur; ürünlerin nerede saklandığı bu kazayı önlemez.",
 "4. evdeki kaza eldiven kullanılmamasından kaynaklanmıştır; saklama kuralı kullanım sırasındaki bu hatayı önlemez."],
"Kural iki şey ister: ürünün kendi kabında kalması ve kilitli dolapta saklanması. 1. evde çocuk ürüne açık dolaptan ulaşmış, 2. evde ürün su şişesine aktarıldığı için su sanılmıştır; iki kaza da kuralla önlenirdi. 3. ve 4. evlerdeki kazalar ise ürün kullanılırken yapılan hatalardan (karıştırma, eldivensiz çalışma) kaynaklanır. C seçeneğini işaretleyen öğrenci her kazayı saklama hatası sanmıştır.","P09")
# 14
CIZ["P10"]=tabw(["","İfade","Ece'nin cevabı"],[["1","Temizlik ürünleri orijinal kaplarında saklanmalıdır.","D"],
 ["2","Kireç çözücü ile çamaşır suyu karıştırılırsa yalnız temizleme gücü artar.","D"],["3","Aşındırıcı bir ürün yutulduğunda kişi kusturulmamalıdır.","Y"],
 ["4","Cilde sıçrayan ürün bol suyla yıkanmalıdır.","D"],["5","Etikette önerilenden fazla ürün kullanmak daha güvenli temizlik sağlar.","Y"]],gen=(6,2.9),gw=[.35,4,1.1],wr=[3,52,9])
q("dy_dizisi","görselli","orta",
"Bir fen yarışmasının ilk turunda öğrenciler beş ifadeyi doğru (D) ya da yanlış (Y) olarak işaretliyor. Her doğru cevap 5 puandır; yanlış cevap puan götürmez. Ece'nin cevap kâğıdı tabloda gösterilmiştir.\n\n**Ece bu turdan kaç puan alır?**",
["10","15","20","25"],
["Yalnız 1 ve 4. cevaplar doğru sayılmış; 5. ifadeye verilen Y cevabının da doğru olduğu gözden kaçmıştır.",
 None,
 "3. ifadeye verilen Y doğru sanılmıştır; oysa aşındırıcı ürün yutulduğunda kusturmak yemek borusunu ikinci kez yakar, ifade doğrudur.",
 "Tüm cevaplar doğru kabul edilmiştir; 2. ve 3. ifadelerde hata vardır."],
"İfadelerin doğru cevapları sırasıyla D, Y, D, D, Y'dir: 2. ifade yanlıştır çünkü bu karışımdan zehirli gaz çıkar; 5. ifade de yanlıştır çünkü fazla ürün yalnız buharı ve tehlikeyi artırır. Ece 1, 4 ve 5. ifadeleri doğru, 2 ve 3. ifadeleri yanlış cevaplamıştır. Üç doğru cevap 3 × 5 = 15 puan eder.","P10",sira=True,dogru="15")
# 15
GEM["P11"]=("""Four panels side by side, each showing a different person doing household cleaning, simple bright home interiors, side view, same scale. Panel 1: a woman wearing yellow rubber gloves scrubs bathroom wall tiles with a sponge while the small bathroom window beside her is wide open. Panel 2: a man stands in a kitchen holding a closed cleaning bottle at arm's length and attentively reads the small printed area on its back (no readable text). Panel 3: a teenage boy holds an opened white cleaning bottle with its cap removed right under his nose, eyes closed, deliberately sniffing deeply straight from the bottle mouth; nothing else is happening. Panel 4: an elderly woman, standing on a small step stool, places a capped cleaning bottle into a high wall cabinet with a child-safety latch. No text, no numbers, no letters on bottles.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Mahalle muhtarlığı, \"Evde Güvenli Temizlik\" broşürü için komşulardan temizlik yaparken çekilmiş fotoğraflar topluyor. Broşürü hazırlayan Hilal, gelen fotoğraflardan birini broşüre koymamaya karar veriyor.\n\n**Hilal'in broşüre koymadığı, güvenli olmayan davranışı gösteren fotoğraf hangisidir?**",
["1","2","3","4"],
["Eldivenle çalışmak ve pencereyi açık tutmak, temizlik sırasında alınması gereken doğru önlemlerdir.",
 "Etiketi okumak, ürünün nasıl ve ne kadar kullanılacağını öğrenmenin ilk adımıdır; güvenli bir davranıştır.",
 None,
 "Ürünü kapağı kapalı olarak yüksek ve kilitli dolaba kaldırmak doğru bir saklama yöntemidir."],
"1. fotoğrafta eldivenle ve açık pencere önünde çalışılmakta, 2. fotoğrafta ürün kullanılmadan önce etiketi okunmakta, 4. fotoğrafta ürün kapağı kapalı olarak çocuk kilitli üst dolaba kaldırılmaktadır. 3. fotoğraftaki genç, açık şişenin ağzını burnuna dayayıp derin nefes almaktadır. Temizlik ürünlerinin buharı doğrudan koklanırsa burun ve solunum yolları tahriş olur; bu nedenle ürünler koklanarak tanınmaya çalışılmaz.","P11",sira=True,dogru="3")
# 16
GEM["P12"]=("""Five separate items laid out in a row on a plain white background, each item in its own equal-width panel, front view, same scale. Panel 1: a pair of thick, long-cuffed yellow rubber household gloves reaching up to the mid-forearm. Panel 2: a pair of knitted grey woolen winter gloves. Panel 3: a pair of clear plastic safety goggles that fully wrap around the eyes, with side shields and an elastic head strap. Panel 4: a pair of ordinary dark sunglasses with thin frames and open sides. Panel 5: a long, waterproof, light-blue plastic apron with neck strap and waist ties. No people, no text, no numbers.""",["1","2","3","4","5"])
q("karar_tercih","görselli","orta",
"Tolga'nın evindeki mutfak gideri tıkanmıştır. Babası, kuvvetli baz içeren bir lavabo açıcı kullanmadan önce Tolga'dan dolaptaki eşyalar arasından uygun koruyucu donanımı getirmesini istiyor.\n\n**Tolga, gösterilen eşyalardan hangilerini götürmelidir?**",
["1, 3 ve 5","2, 3 ve 5","1, 4 ve 5","2, 4 ve 5"],
[None,"Yün eldiven sıvıyı emer; ürün eldivenin içine işleyip cildi daha uzun süre yakar.",
 "Güneş gözlüğünün yanları açıktır ve sıçrayan sıvıyı tutmaz; göz için kapalı koruyucu gözlük gerekir.",
 "Hem eldiven hem gözlük seçimi yanlıştır; ikisi de sıvının cilde ve göze ulaşmasını engellemez."],
"Lavabo açıcı kuvvetli bir baz olduğundan ellerin, gözlerin ve giysilerin sıvıyla temasını kesen donanım seçilmelidir. 1'deki uzun konçlu lastik eldiven sıvıyı geçirmez; 3'teki yanları kapalı koruyucu gözlük sıçramayı tutar; 5'teki plastik önlük giysiyi ve bedeni korur. Yün eldiven (2) sıvıyı emerek cilde taşır, güneş gözlüğü (4) ise yandan gelen sıçramaya karşı korumaz.","P12")
# 17
GEM["P13"]=("""Four standard hazard warning pictograms side by side, each a white square diamond (rotated square) with a thick red border, equal size, flat vector. Pictogram 1 (corrosive): two test tubes at the top pouring drops of liquid; the left drops fall on a flat metal bar that is visibly eaten away, the right drops fall on a human hand that is visibly eaten away. Pictogram 2 (flammable): a single black flame on a horizontal line. Pictogram 3 (acute toxicity): a black skull with two crossed bones beneath. Pictogram 4 (environmental hazard): a dead fish lying on its back and a leafless dead tree beside it. Black symbols only inside the diamonds. No text, no numbers.""",["1","2","3","4"])
q("simge_yorumlama","görselli","kolay",
"Market rafındaki temizlik ürünlerini inceleyen Uğur, ürünlerin ambalajlarında kırmızı çerçeveli uyarı simgeleri görüyor. Simgelerin anlamını öğrenmek için bunları bir karta çiziyor.\n\n**Bir ürünün cildi ve metal yüzeyleri aşındırdığını, bu yüzden eldivenle kullanılması gerektiğini anlatan simge hangisidir?**",
["1","2","3","4"],
[None,
 "Alev simgesi ürünün kolay tutuşabileceğini, ateşten uzak tutulması gerektiğini anlatır.",
 "Kuru kafa simgesi ürünün yutulduğunda ya da solunduğunda ciddi zehirlenmeye yol açabileceğini anlatır.",
 "Ölü balık ve ağaç simgesi ürünün doğaya ve suda yaşayan canlılara zarar verdiğini anlatır."],
"1. simgede iki tüpten damlayan sıvı hem bir metal parçayı hem de bir eli aşındırmaktadır; bu, aşındırıcı (korozif) ürün simgesidir. Böyle bir ürün cilde değdiğinde yanık oluşturur; bu yüzden eldiven ve gözlükle kullanılır. 3. simge de tehlikeli bir ürünü gösterir ama yutma ve solumayla oluşan zehirlenmeyi anlatır, aşındırmayı değil.","P13",sira=True,dogru="1")
# 18
GEM["P14"]=("""Two panels side by side showing the same close-up area of a white polished marble kitchen countertop, top-down view, identical framing. Panel 1 (before): the marble is glossy and shiny with soft reflections; there are three whitish chalky limescale rings around the base of the kitchen tap; an adult hand holds a blue spray bottle and sprays a fine mist onto the rings. Panel 2 (after, no hand, no bottle): the limescale rings are gone, but exactly in the sprayed areas the marble surface has become dull, rough and pitted, with clearly visible matte etched patches with sharp edges, while the surrounding unsprayed marble is still glossy. No text, no numbers.""",["Önce","Sonra"])
q("neden_sonuc","görselli","orta",
"Gizem Hanım, mutfaktaki musluğun çevresinde oluşan kireç lekelerini çıkarmak için evdeki kireç çözücüyü kullanıyor. Temizlikten önce ve sonra tezgâhın fotoğrafını çekiyor.\n\n**İkinci fotoğrafta tezgâhta görülen değişikliğin nedeni aşağıdakilerden hangisidir?**",
["Kireç çözücüdeki asit, mermerdeki maddeyle tepkimeye girip yüzeyi aşındırmıştır.",
 "Kireç çözücü bazik olduğundan mermerle tepkimeye girip yüzeyi yakmıştır.",
 "Ürün yeterince durulanmadığı için yüzeyde kuruyup mat bir tabaka bırakmıştır.",
 "Kireç çözücü yalnız kireci çözmüş; matlık tezgâhın eskimesinden kaynaklanmıştır."],
[None,"Kireç çözücüler asidiktir; kireci de mermeri de çözen özellikleri asit olmalarından gelir.",
 "Fotoğrafta yüzeyde biriken bir tabaka değil, çukurlaşmış ve pürüzlü bir yüzey vardır; bu madde kaybını gösterir.",
 "Matlık yalnız ürünün püskürtüldüğü yerlerde ve keskin sınırlarla oluşmuştur; eskime tüm yüzeyi etkilerdi."],
"İkinci fotoğrafta kireç lekeleri kaybolmuş ama ürünün püskürtüldüğü yerlerde mermer matlaşıp pürüzlenmiştir; püskürtülmeyen kısımlar hâlâ parlaktır. Kireç çözücüler asidik ürünlerdir; mermer de kireç gibi kalsiyum karbonattan oluştuğu için asitle tepkimeye girip aşınır. Bu nedenle mermer yüzeylerde kireç çözücü kullanılmaz; B seçeneği ürünü baz sanan öğrencinin yanılgısıdır.","P14")
# 19
CIZ["P15"]=tabw(["Malzeme","1. deneme","2. deneme","3. deneme"],[["Lateks","95 s","100 s","98 s"],["Nitril","600 s'de değişmedi","600 s'de değişmedi","600 s'de değişmedi"],
  ["Pamuklu kumaş","4 s","5 s","3 s"],["İnce poşet","160 s","150 s","170 s"]],gen=(6,2.4),gw=[1.2,1.3,1.3,1.3],wr=[13,11,11,11],baslik="Turnusol kâğıdının kızarma süresi")
q("karsilastirma","tablolu","orta",
"Bir eldiven fabrikasının kalite laboratuvarında dört malzeme sınanıyor. Her malzeme parçasının altına mavi turnusol kâğıdı konup üzerine aynı miktarda asit damlatılıyor ve deney üç kez tekrarlanıyor.\n\n**Tablodaki sonuçlara göre asidik temizlik ürünleriyle çalışırken hangi malzemeden yapılmış eldiven seçilmelidir ve neden?**",
["Nitril; üç denemede de kâğıt 600 saniye boyunca renk değiştirmemiştir.",
 "Lateks; üç denemedeki sürelerin birbirine en yakın olduğu malzemedir.",
 "İnce poşet; bir denemede kâğıdın en geç kızardığı malzeme olmuştur.",
 "Pamuklu kumaş; asidi hızla emdiği için ürün ele yapışmadan uzaklaşır."],
[None,"Sürelerin birbirine yakın olması ölçümün güvenilir olduğunu gösterir, malzemenin koruyucu olduğunu değil; lateks yaklaşık 100 saniyede geçirmiştir.",
 "İnce poşet en fazla 170 saniye korumuştur; nitril üç denemede de 600 saniyenin üzerinde korumuştur.",
 "Kâğıdın 3-5 saniyede kızarması asidin kumaştan hemen geçtiğini gösterir; bu, eldivenin ele asit taşıyacağı anlamına gelir."],
"Kızarma süresi ne kadar uzunsa asit malzemeden o kadar geç geçmiş, yani malzeme o kadar koruyucudur. Tabloda pamuklu kumaş 3-5 saniyede, lateks yaklaşık 100 saniyede, ince poşet 150-170 saniyede asidi geçirmiştir; nitrilde ise 600 saniye boyunca hiç renk değişimi olmamıştır. B seçeneği, ölçümlerin tutarlı olmasını koruyuculukla karıştıran öğrenciyi yakalar.","P15")
# 20
CIZ["P16"]=cubukG(["0-5","6-12","13-18","19-64","65 ve üzeri"],[46,14,8,24,8],"Kazaların yüzdesi (%)",xl="Yaş grubu",birim="%",gen=(5.4,3.0),renk="#ef9a9a")
q("karar_tercih","grafikli","kolay",
"Bir ilçe sağlık müdürlüğü, bir yıl içinde evlerde temizlik ürünleriyle yaşanan kazaların yaş gruplarına dağılımını inceliyor. Müdürlük, sınırlı bütçesiyle kazaları en çok azaltacak tek bir bilgilendirme kampanyası düzenleyecek.\n\n**Grafiğe göre müdürlüğün düzenleyeceği kampanya en uygun biçimde hangi seçenekte verilmiştir?**",
["Küçük çocuğu olan ailelere ürünleri kilitli ve yüksek dolaplarda saklamalarını anlatmak",
 "Yetişkinlere temizlik sırasında eldiven ve gözlük takmalarını anlatmak",
 "Yaşlılara ürün etiketlerini büyüteçle dikkatle okumalarını anlatmak",
 "Ortaokul öğrencilerine ürünleri karıştırmamalarını okul afişleriyle anlatmak"],
[None,"19-64 yaş grubu kazaların %24'ünü oluşturur; en büyük pay 0-5 yaş grubundadır.",
 "65 yaş ve üzeri grubun payı yalnız %8'dir; kampanya en büyük grubu hedeflemelidir.",
 "13-18 yaş grubunun payı %8, 6-12 yaş grubununki %14'tür; bu kampanya kazaların küçük bir bölümünü hedefler."],
"Grafikte kazaların %46'sı 0-5 yaş grubunda, yani neredeyse yarısı küçük çocuklarda yaşanmaktadır. Bu yaştaki çocuklar ürünü tanıyamaz ve ağızlarına götürür; önlem, ürünleri çocukların ulaşamayacağı kilitli ve yüksek dolaplarda saklamaktır. B seçeneği ikinci büyük grubu (%24) hedeflediği için güçlü ama daha az etkili bir çeldiricidir.","P16")
# 21
def _etiket():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6.2); ax.axis("off")
        ax.add_patch(FancyBboxPatch((.2,.2),9.6,5.8,boxstyle="round,pad=0,rounding_size=.3",fc="#fffde7",ec="#5d4037",lw=1.6))
        ax.text(5,5.45,"ÇAMAŞIR SUYU",ha="center",fontsize=13,weight="bold",color="#1565c0")
        ax.text(.6,4.7,"Kullanım:",fontsize=10,weight="bold")
        ax.text(.6,4.25,"Yer ve fayans için 5 litre suya 1 kapak ürün ekleyiniz.",fontsize=9.5)
        ax.text(.6,3.55,"Uyarılar:",fontsize=10,weight="bold",color="#c62828")
        for i,t in enumerate(["Asitli ürünlerle (kireç çözücü, tuz ruhu) karıştırmayınız;\n   zehirli gaz çıkar.",
                              "Kapalı alanda kullanmayınız; ortamı havalandırınız.","Çocukların ulaşamayacağı yerde saklayınız.",
                              "Göze temasında bol suyla yıkayınız."]):
            ax.text(.8,3.05-i*.62-(.25 if i else 0),"• "+t,fontsize=9.3,va="center")
    return (f,(6,3.7))
CIZ["P17"]=_etiket()
q("hata_bulma","görselli","orta",
"Yasemin, banyo temizliğinde kullanacağı ürünün etiketini okuduktan sonra şunları yapıyor:\nI. Kovaya 5 litre su koyup 3 kapak çamaşır suyu ekliyor.\nII. Banyonun penceresini açıp kapıyı aralık bırakıyor.\nIII. Fayanslardaki kireç lekeleri için kovadaki karışıma biraz kireç çözücü ekliyor.\nIV. İş bitince ürünü kapağını kapatıp yüksek ve kilitli dolaba kaldırıyor.\n\n**Yasemin'in yaptıklarından hangileri ürünün etiketindeki bilgilere aykırıdır?**",
["I ve III","Yalnız III","I, II ve III","III ve IV"],
[None,"III doğru bulunmuştur ama I'de etikette yazandan üç kat fazla ürün kullanılmıştır; bu da etikete aykırıdır.",
 "II'de ortam havalandırılmıştır; etiket bunu istemektedir.",
 "IV'te ürün çocukların ulaşamayacağı yere kaldırılmıştır; bu etikete uygundur."],
"Etikette 5 litre suya 1 kapak ürün eklenmesi istenir; Yasemin 3 kapak eklediği için I etikete aykırıdır. Etiket asitli ürünlerle karıştırmayı yasaklar; kireç çözücü asitli olduğundan III hem etikete aykırıdır hem de zehirli gaz oluşturur. II'deki havalandırma ve IV'teki saklama etiketteki uyarılara uygundur. B seçeneğini işaretleyen öğrenci, fazla ürün kullanmanın da bir kural ihlali olduğunu gözden kaçırmıştır.","P17")
# 22
q("deney_tasarimi","uzun şıklı","zor",
"Koray, \"Temizlikten sonra pencere açık tutulursa odadaki ürün kokusu daha kısa sürede kaybolur.\" hipotezini sınamak istiyor.\n\n**Koray'ın bu hipotezi sınamak için yapacağı en uygun deney aşağıdakilerden hangisidir?**",
["Özdeş iki odanın zeminine aynı üründen aynı miktar sürülür; birinin penceresi açık, ötekininki kapalı tutulur ve kokunun kaybolma süreleri ölçülür.",
 "Aynı odanın zeminine önce az, ertesi gün çok ürün sürülür; pencere iki gün de açık tutulur ve kokunun kaybolma süreleri karşılaştırılır.",
 "Özdeş iki odadan birine çamaşır suyu, ötekine kireç çözücü sürülür; birinin penceresi açık bırakılır ve kokunun kaybolma süreleri ölçülür.",
 "Bir odanın zeminine ürün sürülüp pencere açılır ve koku kaybolunca geçen süre not edilerek sonuç tek ölçümle değerlendirilir."],
[None,"Bu deneyde değiştirilen değişken ürün miktarıdır; pencerenin durumu iki günde de aynıdır, hipotez sınanmaz.",
 "Hem ürünün cinsi hem pencerenin durumu değişmiştir; kokunun kaybolma süresindeki fark hangisinden kaynaklandı anlaşılamaz.",
 "Karşılaştırma yapılacak pencereli kapalı bir oda yoktur; tek ölçüm açık pencerenin etkisini göstermez."],
"Hipotezde bağımsız değişken pencerenin açık ya da kapalı olması, bağımlı değişken kokunun kaybolma süresidir. Doğru deneyde yalnız pencere durumu değişmeli; odanın büyüklüğü, ürünün cinsi ve miktarı aynı tutulmalıdır. A seçeneği bu koşulları sağlar. C seçeneğinde iki değişken birlikte değiştiği için sonuç yorumlanamaz.")
# 23
def _duman():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(-.9,4.1); ax.set_aspect("equal"); ax.axis("off")
        rng=np.random.RandomState(4)
        for x0,ad,acik,yog in ((.4,"1. kutu",False,.75),(5.4,"2. kutu",True,.12)):
            ax.add_patch(Rectangle((x0,0),4.2,3,fc="#f5f5f5",ec="#37474f",lw=1.6))
            for _ in range(int(140*yog)):
                ax.add_patch(Circle((x0+rng.uniform(.2,4.0),rng.uniform(.6,2.8)),rng.uniform(.12,.25),fc="#9e9e9e",ec="none",alpha=.35))
            ax.add_patch(Rectangle((x0+1.9,0),.4,.15,fc="#795548",ec="#3e2723")); ax.plot([x0+2.1,x0+2.1],[.15,.6],c="#5d4037",lw=2)
            if acik:
                for yy in (2.2,1.0):
                    ax.add_patch(Rectangle((x0-.05,yy),.12,.5,fc="white",ec="none")); ax.add_patch(Rectangle((x0+4.13,yy),.12,.5,fc="white",ec="none"))
                ax.annotate("",(x0+3.9,1.25),(x0+.3,1.25),arrowprops=dict(arrowstyle="-|>",lw=1.6,color="#1e88e5"))
                ax.text(x0+2.1,1.0,"hava akımı",ha="center",va="top",fontsize=8.5,color="#1e88e5")
                ax.text(x0+2.1,3.25,"iki yanında delikler var",ha="center",fontsize=9)
            else: ax.text(x0+2.1,3.25,"her yeri kapalı",ha="center",fontsize=9)
            ax.text(x0+2.1,-.2,ad+" (5 dakika sonra)",ha="center",va="top",fontsize=9.5,weight="bold")
    return (f,(5.6,2.9))
CIZ["P18"]=_duman()
q("model_benzetme","görselli","orta",
"Okul fen kulübü, temizlikten sonra odayı havalandırmanın önemini göstermek için iki özdeş cam kutunun içinde aynı anda birer tütsü yakıyor. Beş dakika sonra kutuların görünümü çiziliyor.\n\n**Bu modelde kutuların, tütsü dumanının ve deliklerin gerçek durumda neyi temsil ettiği hangi seçenekte doğru verilmiştir?**",
["Kutular: temizlik yapılan oda — Duman: ürünün buharı — Delikler: açık pencere ve kapı",
 "Kutular: temizlik ürününün şişesi — Duman: ürünün buharı — Delikler: şişenin kapağı",
 "Kutular: temizlik yapılan oda — Duman: odadaki temiz hava — Delikler: açık pencere ve kapı",
 "Kutular: temizlik yapan kişinin akciğeri — Duman: ürünün buharı — Delikler: burun ve ağız"],
[None,"Model, buharın odadan nasıl uzaklaştığını göstermektedir; kutular şişeyi değil, içinde buharın biriktiği kapalı ortamı temsil eder.",
 "Kutularda biriken duman zararlı maddeyi temsil eder; temiz hava deliklerden giren havadır.",
 "Kutuların içinde duman birikip birikmemesi odanın havalandırılmasıyla ilgilidir; akciğer modeli bu düzeneğe uymaz."],
"Modelde tütsü dumanı, temizlik ürününden çıkan buharı; kutular buharın içinde biriktiği odayı temsil eder. Her yeri kapalı 1. kutuda duman birikmiş, iki yanında delikler olan 2. kutuda hava akımı dumanı dışarı taşıyarak kutuyu temizlemiştir. Delikler, odadaki hava akımını sağlayan açık pencere ve kapıyı temsil eder; C seçeneği duman ile temiz havanın rolünü ters çevirmiştir.","P18")
# 24
q("hipotez_sinama","tablolu","zor",
"Hande, \"Bir lekeyi çıkarmak için ne kadar çok çamaşır suyu kullanılırsa o kadar iyi temizlenir.\" görüşünü sınamak istiyor. Aynı lekeli özdeş fayansları 5 litre suya farklı miktarda çamaşır suyu eklenmiş karışımlarla siliyor; lekenin çıkma oranını ve banyo havasındaki buhar miktarını ölçüyor.\n\n**Tablodaki sonuçlar Hande'nin sınadığı görüş hakkında ne gösterir?**",
["Görüşü desteklemez; 1 kapaktan sonra temizlik çok az artarken buhar belirgin biçimde artmıştır.",
 "Görüşü destekler; çamaşır suyu miktarı her arttığında lekenin çıkma oranı da artmıştır.",
 "Görüşü desteklemez; çamaşır suyu miktarı arttıkça lekenin çıkma oranı azalmıştır.",
 "Görüşü destekler; buhar miktarının artması ürünün daha güçlü etki ettiğini gösterir."],
[None,"Oran gerçekten artmıştır ama 1 kapaktan 4 kapağa çıkınca yalnız 90'dan 94'e yükselmiştir; buna karşılık buhar 4 katına yakın artmıştır.",
 "Tabloda lekenin çıkma oranı azalmamış, çok az da olsa artmıştır; yargı verilerle çelişir.",
 "Buhar miktarının artması temizliğin değil, solunacak zararlı maddenin arttığını gösterir."],
"Tabloda 1 kapakla lekenin %90'ı çıkmış, 2, 3 ve 4 kapakla bu oran ancak %92, %93 ve %94 olmuştur. Aynı sırada havadaki buhar 10 birimden 18, 27 ve 38 birime çıkmıştır. Yani fazla ürün temizliği neredeyse artırmazken solunan buharı ve tehlikeyi artırır; görüş desteklenmez. B seçeneği oranın küçük artışını büyük sanan öğrenciyi yakalar.","P19")
CIZ["P19"]=tabw(["5 L suya eklenen ürün","Lekenin çıkma oranı","Havadaki buhar (birim)"],[["1 kapak","%90","10"],["2 kapak","%92","18"],["3 kapak","%93","27"],["4 kapak","%94","38"]],gen=(5.4,2.3),gw=[1.4,1.3,1.4])
# 25
GEM["P20"]=("""Two panels side by side, close-up, plain light background, same white plastic cleaning bottle with a child-resistant push-and-turn cap in both panels. Panel 1: the small hands of a toddler grip the cap and try to twist it; the cap does not open, the child's face shows frustration, a small curved arrow-free motion is implied only by hand position. Panel 2: an adult's hand presses the cap firmly straight down with the palm and turns it at the same time; the cap is lifted slightly open. The ridged cap edge and the pressing palm are clearly visible. No text, no numbers, no arrows, no symbols on the bottle.""",["1","2"])
q("neden_sonuc","görselli","kolay",
"Barış, evdeki çamaşır suyu şişesinin kapağının su şişesi kapağından farklı açıldığını fark ediyor. Kapağın küçük kardeşi ve babası tarafından açılmaya çalışıldığı anları fotoğraflıyor.\n\n**Fotoğraflara göre üreticinin kapağı bu biçimde tasarlamasının nedeni aşağıdakilerden hangisidir?**",
["Bastırıp aynı anda çevirme gerektiği için küçük çocukların açmasını zorlaştırmak",
 "Kapağın sıkı kapanmasıyla ürünün daha hızlı etki etmesini sağlamak",
 "Ürünü kullanan yetişkinin kapağı tek eliyle hızla açabilmesini sağlamak",
 "Kapağın sertliğiyle ürünün dışarı püskürerek kolay dökülmesini sağlamak"],
[None,"Kapağın biçimi ürünün temizleme gücünü değiştirmez; ürünün içeriği aynı kalır.",
 "2. fotoğrafta yetişkin bile kapağı avucuyla bastırıp çevirerek açabilmektedir; tasarım hızlı açmayı değil, zor açmayı amaçlar.",
 "Kapağın amacı ürünü püskürtmek değil, kapalı tutmaktır; dökülmeyi kolaylaştırmak tehlikeyi artırır."],
"1. fotoğrafta küçük çocuk kapağı yalnız çevirmeye çalışmakta ama açamamaktadır; 2. fotoğrafta yetişkin kapağı avucuyla bastırıp aynı anda çevirerek açmaktadır. Bu çocuk kilitli kapak, iki hareketin birlikte yapılmasını gerektirdiği için küçük çocukların ürünü açıp yutmasını zorlaştırır. C seçeneği, tasarımı yalnız kullanım kolaylığı sanan öğrenciyi yakalar.","P20")
# 26
CIZ["P21"]=ciftG(["Etiketi\nokur","Eldiven\ntakar","Ürünleri\nkarıştırır","Ürünü başka\nkaba aktarır"],[14,12,9,11],[33,30,2,3],"Eğitimden önce","Eğitimden sonra","Aile sayısı",gen=(5.8,3.2))
q("veri_yorumlama","grafikli","kolay",
"Bir okul aile birliği, 40 aileye temizlik güvenliği eğitimi veriyor. Eğitimden önce ve sonra ailelerin dört davranışı yapıp yapmadığını anketle belirliyor.\n\n**Grafiğe göre eğitim, hangi tehlikeli davranışı yapan aile sayısını en çok azaltmıştır?**",
["Ürünü başka kaba aktarma","Ürünleri karıştırma","Etiketi okuma","Eldiven takma"],
[None,"Ürünleri karıştıran aile sayısı 9'dan 2'ye, yani 7 azalmıştır; başka kaba aktaranlarda azalma 8'dir.",
 "Etiketi okumak tehlikeli değil, güvenli bir davranıştır; üstelik bu davranışı yapan aile sayısı artmıştır.",
 "Eldiven takmak güvenli bir davranıştır ve sayısı azalmamış, artmıştır."],
"Grafikte tehlikeli davranışlar \"ürünleri karıştırma\" ve \"ürünü başka kaba aktarma\"dır. Karıştıran aile sayısı 9'dan 2'ye (7 azalma), başka kaba aktaran aile sayısı 11'den 3'e (8 azalma) inmiştir. En çok azalma ürünü başka kaba aktarma davranışındadır; B seçeneği yakın değerleri dikkatsiz karşılaştıran öğrenciyi yakalar.","P21")
# 27
q("olumsuz_kok","uzun şıklı","kolay",
"Altıncı sınıftaki kardeşi Mine'ye çamaşır suyunun güvenli kullanımını anlatan Kerem, dört bilgi veriyor. Ablaları, bilgilerden birinin yanlış olduğunu söylüyor.\n\n**Kerem'in verdiği bilgilerden hangisi <u>yanlıştır</u>?**",
["Çamaşır suyu kireç çözücüyle karıştırılırsa hem kireci hem lekeyi daha güvenli biçimde temizler.",
 "Çamaşır suyu kullanılırken ortam havalandırılmalı, ürünün buharı doğrudan solunmamalıdır.",
 "Çamaşır suyu cilde değerse o bölge hemen bol suyla yıkanmalıdır.",
 "Çamaşır suyu, kapağı sıkıca kapalı olarak çocukların ulaşamayacağı bir yerde saklanmalıdır."],
[None,"Havalandırma, çamaşır suyunun keskin buharının ortamda birikmesini önler; doğru bir bilgidir.",
 "Cilde değen çamaşır suyunu bol suyla uzaklaştırmak tahrişi azaltır; doğru bir ilk yardım bilgisidir.",
 "Kapağı kapalı ve çocukların ulaşamayacağı yerde saklamak, yutma kazalarını önleyen doğru bir bilgidir."],
"Çamaşır suyu, kireç çözücü gibi asidik ürünlerle karıştırıldığında zehirli klor gazı açığa çıkar; bu karışım daha güvenli değil, çok daha tehlikelidir. Diğer üç bilgi havalandırma, ilk yardım ve saklama ile ilgili doğru tedbirlerdir. Bu soruyu yanlış cevaplayan öğrenci genellikle \"iki güçlü ürün birlikte daha iyi temizler\" yanılgısına sahiptir.")
# 28
def _dort_grafik():
    def f(ax):
        ax.axis("off")
        t=np.linspace(0,30,61)
        egri={"1":np.where(t<=10,100-.9*t,91*np.exp(-(t-10)/7)),"2":100*np.exp(-t/9),"3":np.where(t<=10,100-.9*t,91+1.2*(t-10)),"4":np.where(t<10,100-.9*t,2)}
        for i,(et,y) in enumerate(egri.items()):
            a=ax.inset_axes([.03+i*.25,.2,.2,.68]); a.plot(t,y,c="#1565c0",lw=1.8); a.set_ylim(0,120); a.set_xlim(0,30)
            a.axvline(10,ls=":",c="#888",lw=1); a.set_xticks([0,10,20,30]); a.set_yticks([0,50,100]); a.tick_params(labelsize=7.5)
            a.spines[["top","right"]].set_visible(False); a.set_title(et,fontsize=11,weight="bold")
        ax.text(.5,.04,"Yatay eksen: süre (dk)     Dikey eksen: havadaki buhar (birim)     Noktalı çizgi: 10. dakika",ha="center",fontsize=8.5,transform=ax.transAxes)
    return (f,(6.2,2.4))
CIZ["P22"]=_dort_grafik()
q("varsayim","grafikli","zor",
"Penceresi kapalı bir banyoda temizlik bitince havadaki buhar miktarı 30 dakika boyunca ölçülüyor ve çok yavaş azaldığı görülüyor. Necla Hanım, aynı ölçümü bir başka gün tekrarlıyor ama bu kez 10. dakikada banyonun penceresini açıyor.\n\n**Necla Hanım'ın ikinci gün elde edeceği ölçümler büyük olasılıkla hangi grafikteki gibi olur?**",
["1","2","3","4"],
[None,"2. grafikte buhar en baştan hızla azalmaktadır; bu, pencerenin baştan açık olduğu duruma uyar, ilk 10 dakika pencere kapalıdır.",
 "Pencere açılınca dışarıdan temiz hava girer; buhar miktarı artmaz, azalır.",
 "Pencere açılınca buhar bir anda yok olmaz; hava akımıyla birkaç dakika içinde giderek azalır."],
"İlk 10 dakika pencere kapalı olduğundan buhar miktarı birinci gündeki gibi çok yavaş azalmalıdır. 10. dakikada pencere açılınca hava akımı buharı dışarı taşır ve miktar giderek daha hızlı düşer; bu durum 1. grafikte görülür. 4. grafik en güçlü çeldiricidir: pencere açılınca buharın bir anda yok olduğunu sanan öğrenci bu grafiği seçer.","P22",sira=True,dogru="1")
# 29
GEM["P23"]=("""One panel, a home kitchen, side view. An adult man in a short-sleeved T-shirt bends deeply over a kitchen sink so that his face is only a few centimetres above the drain hole, looking straight down into it; with his bare hands (no gloves) he pours white granules from a squat plastic container into the drain; he wears no glasses or goggles. A few small droplets splash up from the drain toward his face. On the counter right next to the sink stands a second, tall blue plastic bottle with its cap removed and lying beside it. Dirty standing water is visible in the sink. No text, no numbers, no labels on the containers.""",[])
q("gorus_degerlendirme","görselli","zor",
"Ev kazalarıyla ilgili bir derste öğretmen, lavabo açıcı ile tıkalı gideri açmaya çalışan bir kişinin fotoğrafını gösteriyor. Masadaki ikinci şişenin kireç çözücü olduğunu söyleyip öğrencilerin yorumlarını alıyor.\nArda: \"Yüzünü gidere bu kadar yaklaştırmamalı; sıçrayan ürün gözüne gelebilir.\"\nCeren: \"Lavabo açıcı bazik olduğu için eldivensiz çalışması sorun değildir.\"\nFurkan: \"Gider açılmazsa yanındaki kireç çözücüyü de dökebilir; iki ürün birbirinin etkisini artırır.\"\n\n**Fotoğraftaki durumla ilgili hangi öğrencinin yorumu doğrudur?**",
["Yalnız Arda","Arda ve Ceren","Arda ve Furkan","Ceren ve Furkan"],
[None,"Lavabo açıcı kuvvetli bir bazdır ve çıplak ele değdiğinde yanık oluşturur; Ceren'in yorumu yanlıştır.",
 "Kuvvetli bir bazın üzerine asidik kireç çözücü dökmek sıçramaya, ısınmaya ve tehlikeli tepkimelere yol açar; ürünler karıştırılmaz.",
 "İki yorum da yanlıştır: bazlar da aşındırıcıdır ve temizlik ürünleri birbirine karıştırılmaz."],
"Fotoğrafta kişi yüzünü giderin birkaç santimetre üstüne eğmiş, gözlük ve eldiven takmadan ürünü dökmektedir; giderden yüzüne doğru damlalar sıçramaktadır. Arda bu tehlikeyi doğru görmüştür. Ceren bazların zararsız olduğu yanılgısına düşmüştür; Furkan ise kuvvetli bir baz ile asidik kireç çözücünün karıştırılmasını önermektedir, bu da sıçrama ve ısınmayla sonuçlanan tehlikeli bir davranıştır.","P23")
# 30
q("onculu","öncüllü","orta",
"Çağla'nın evindeki üç temizlik ürününün pH değerleri şöyledir: X ürünü 2, Y ürünü 13, Z ürünü 7. Çağla bu ürünlerle ilgili şu yargılara varıyor:\n\nI. X ve Y ile çalışırken eldiven takılmalıdır.\nII. Z ürünü, X ürününden daha aşındırıcıdır.\nIII. Y ürünü bazik olduğu için göze kaçması tehlikeli değildir.\n\n**Çağla'nın yargılarından hangileri doğrudur?**",
["Yalnız I","I ve II","I ve III","I, II ve III"],
[None,"Z'nin pH'ı 7'dir, yani nötrdür; pH'ı 2 olan X çok daha aşındırıcıdır. II yanlıştır.",
 "pH'ı 13 olan Y kuvvetli bir bazdır; göze kaçması kalıcı hasara yol açabilir. III yanlıştır.",
 "II ve III yanlıştır: nötr ürün asitten daha aşındırıcı olamaz, kuvvetli baz da göze zarar verir."],
"pH değeri 7'den ne kadar uzaksa ürün o kadar aşındırıcıdır. X (pH 2) kuvvetli asidik, Y (pH 13) kuvvetli bazik olduğundan ikisiyle de eldivenle çalışılmalıdır; I doğrudur. Z (pH 7) nötr olduğu için X'ten daha az aşındırıcıdır; II yanlıştır. Kuvvetli bazlar göz dokusuna asitler kadar zarar verir; III yanlıştır.",None,sira=True,dogru="Yalnız I")
# 31
CIZ["P24"]=kartlar([("1","Ürünün kapağını kapatıp kilitli dolaba kaldır."),("2","Ürünün etiketindeki kullanım ve uyarıları oku."),
                     ("3","Eldiven ve gözlük tak, pencereyi aç."),("4","Ürünü tek başına ve etikette yazan miktarda kullan.")],sut=2,gen=(6.2,2.4),w=27,renk="#e8f5e9")
q("surec_siralama","görselli","kolay",
"Kreşte çalışan temizlik görevlisi Derya Hanım için dolabın kapağına adım kartları yapıştırılmıştır. Kartlar karışık sırayla yapıştırılmıştır.\n\n**Derya Hanım kartlardaki adımları hangi sırayla uygulamalıdır?**",
["2, 3, 4, 1","3, 2, 4, 1","2, 4, 3, 1","4, 3, 2, 1"],
[None,"Eldiven ve gözlüğün hangi ürün için gerektiği etiketten öğrenilir; etiket okunmadan önlem seçilemez.",
 "Koruyucu donanım ürün kullanılmadan önce takılmalıdır; ürünü kullandıktan sonra eldiven takmak işe yaramaz.",
 "Ürün etiket okunmadan ve donanım takılmadan kullanılmaya başlanmıştır; sıra tersine çevrilmiştir."],
"Güvenli temizlik etiketi okumakla başlar (2); etiketteki uyarılara göre eldiven, gözlük takılır ve ortam havalandırılır (3). Ürün başka bir ürünle karıştırılmadan, etiketteki miktarda kullanılır (4); iş bitince kapağı kapatılıp kilitli dolaba kaldırılır (1). C seçeneğini işaretleyen öğrenci koruyucu donanımı ürünü kullandıktan sonra takmanın da yeterli olacağını sanmıştır.","P24")
# 32
def _mermer():
    def f(ax):
        ax.set_xlim(0,10.4); ax.set_ylim(-.9,3.4); ax.set_aspect("equal"); ax.axis("off")
        for i,(ad,kab,c) in enumerate((("Kireç çözücü",True,"#bbdefb"),("Sirke",True,"#fff3e0"),("Bulaşık\ndeterjanı",False,"#c8e6c9"),("Saf su",False,"#e3f2fd"))):
            x=.3+i*2.55
            ax.add_patch(Rectangle((x,0),2.1,.5,fc="#f5f5f5",ec="#616161",lw=1.2,hatch=".."))
            ax.add_patch(Ellipse((x+1.05,.62),.9,.25,fc=c,ec="#1565c0",lw=1))
            if kab:
                for (dx,dy) in ((.8,.85),(1.05,.95),(1.3,.82),(.95,1.12),(1.2,1.15)): ax.add_patch(Circle((x+dx,dy),.07,fc="white",ec="#455a64",lw=.8))
            ax.add_patch(Polygon([(x+.92,2.75),(x+1.18,2.75),(x+1.1,1.55),(x+1.0,1.55)],fc="#e0e0e0",ec="#37474f"))
            ax.add_patch(Rectangle((x+.86,2.75),.38,.45,fc="#ef9a9a",ec="#37474f"))
            ax.text(x+1.05,-.12,ad,ha="center",va="top",fontsize=9)
            ax.text(x+1.05,1.35,"5 damla",ha="center",fontsize=8.5)
    return (f,(6.2,2.6))
CIZ["P25"]=_mermer()
q("deney_tasarimi","görselli","orta",
"Mermer atölyesinde çalışan Sinan Usta, hangi temizlik ürünlerinin mermere zarar verdiğini müşterilerine göstermek istiyor. Özdeş mermer parçalarına farklı sıvılar damlatıyor ve kabarcık oluşup oluşmadığını gözlüyor.\n\n**Sinan Usta'nın deneyinde saf su damlatılan parçanın bulunmasının amacı aşağıdakilerden hangisidir?**",
["Mermerdeki değişimin sıvının kendisinden değil, içindeki maddeden kaynaklandığını gösterecek bir karşılaştırma sağlamak",
 "Mermer parçalarını deneyden önce temizleyerek kabarcıkların daha iyi görülmesini sağlamak",
 "Saf suyun da mermeri aşındırdığını göstererek bütün sıvıların zararlı olduğunu kanıtlamak",
 "Diğer ürünlerin etkisini azaltmak için mermer yüzeyine koruyucu bir tabaka oluşturmak"],
[None,"Saf su yalnız bir parçaya damlatılmıştır; diğer parçaları temizleme gibi bir görevi yoktur.",
 "Saf su damlatılan parçada kabarcık oluşmamıştır; düzenek suyun mermeri aşındırmadığını gösterir.",
 "Su diğer parçalara değmez; her parça yalnız kendi sıvısıyla karşılaşır."],
"Düzenekte kireç çözücü ve sirke damlatılan parçalarda kabarcık oluşmuş, bulaşık deterjanı ve saf su damlatılan parçalarda oluşmamıştır. Saf su parçası, kontrol (karşılaştırma) grubudur: yalnız ıslanmanın mermerde değişim yapmadığını gösterir, böylece kabarcıkların sıvıdaki asitten kaynaklandığı anlaşılır. C seçeneği, kontrol grubunun sonucunu düzenekte görülenin tersine yorumlar.","P25")
# 33
CIZ["P26"]=tabw(["Ürün","Yutma","Buharını soluma","Cilde/göze temas"],[["Çamaşır suyu","40","35","10"],["Kireç çözücü","15","20","25"],["Lavabo açıcı","10","2","30"]],gen=(5.8,1.9),gw=[1.4,1,1.4,1.5],baslik="Zehir danışma hattına gelen çağrı sayısı (temsilî)")
q("veri_yorumlama","tablolu","zor",
"Bir sağlık kanalı, temizlik ürünleriyle ilgili kısa uyarı videoları hazırlayacak. Her ürün için yalnız bir uyarı verilecek ve bu uyarı, o ürünle en sık yaşanan kaza türünü önlemeye yönelik olacak.\n\n**Tablodaki çağrı sayılarına göre ürünler için hazırlanacak uyarılar hangi seçenekte doğru eşleştirilmiştir?**",
["Çamaşır suyu: çocuklardan uzak sakla — Kireç çözücü: eldiven ve gözlük tak — Lavabo açıcı: eldiven ve gözlük tak",
 "Çamaşır suyu: ortamı havalandır — Kireç çözücü: ortamı havalandır — Lavabo açıcı: eldiven ve gözlük tak",
 "Çamaşır suyu: çocuklardan uzak sakla — Kireç çözücü: ortamı havalandır — Lavabo açıcı: çocuklardan uzak sakla",
 "Çamaşır suyu: eldiven ve gözlük tak — Kireç çözücü: çocuklardan uzak sakla — Lavabo açıcı: ortamı havalandır"],
[None,"Çamaşır suyunda soluma çağrısı (35) yüksektir ama yutma çağrısı (40) daha fazladır; kireç çözücüde de en sık tür temas (25) değil soluma sanılmıştır.",
 "Kireç çözücüde en çok çağrı cilde/göze temas (25) sütunundadır; lavabo açıcıda ise yutma değil, temas (30) en sıktır.",
 "Her üründe en büyük sayı yanlış sütundan okunmuştur; satır ve sütunlar karıştırılmıştır."],
"Her satırda en büyük sayı bulunur: çamaşır suyunda yutma (40), kireç çözücüde cilde/göze temas (25), lavabo açıcıda cilde/göze temas (30) en sık kaza türüdür. Yutmayı önlemek için ürün çocuklardan uzak saklanmalı, temas kazalarını önlemek için eldiven ve gözlük takılmalıdır. B seçeneği en güçlü çeldiricidir; birbirine yakın sayıları (40 ve 35, 25 ve 20) karıştıran öğrenciyi yakalar.","P26")
# 34
CIZ["P27"]=cizgiG([20,40,60,80],[[12,20,33,51]],["Koku sensörü"],"Seyreltmede kullanılan suyun sıcaklığı (°C)","Sensörün ölçtüğü koku (birim)",ylim=(0,58),gen=(5.0,3.0),stil=("-o",))
q("hipotez_sinama","grafikli","orta",
"Gonca, \"Çamaşır suyu sıcak suyla seyreltilirse havaya daha çok keskin koku yayılır.\" hipotezini sınıyor. Kapalı ve özdeş kaplarda aynı miktar çamaşır suyunu farklı sıcaklıktaki eşit miktar suya ekleyip bir koku sensörüyle ölçüm yapıyor.\n\n**Grafikteki ölçümler Gonca'nın hipotezi ve günlük yaşam için hangi sonucu destekler?**",
["Hipotez desteklenir; çamaşır suyu soğuk ya da ılık suyla seyreltilmelidir.",
 "Hipotez desteklenir; çamaşır suyu sıcak suyla seyreltilirse daha güvenli olur.",
 "Hipotez desteklenmez; suyun sıcaklığı arttıkça koku azalmıştır.",
 "Hipotez desteklenmez; sıcaklığın etkisini görmek için ölçüm sayısı yetersizdir."],
[None,"Sonuç doğru, uygulama yanlıştır: koku arttıkça solunan zararlı buhar da artar; sıcak su güvenliği azaltır.",
 "Grafik artan bir çizgidir; 20 °C'de 12 birim olan koku 80 °C'de 51 birime çıkmıştır.",
 "Dört farklı sıcaklıkta düzenli bir artış görülmüştür; bu veriler hipotezi desteklemek için yeterlidir."],
"Grafikte suyun sıcaklığı 20 °C'den 80 °C'ye çıktıkça sensörün ölçtüğü koku 12 birimden 51 birime düzenli biçimde artmıştır; hipotez desteklenir. Koku, havaya yayılan ve solunan buharın göstergesidir; bu yüzden çamaşır suyu sıcak suyla değil, soğuk ya da ılık suyla seyreltilmelidir. B seçeneği sonucu doğru okuyup günlük yaşama ters uygulayan öğrenciyi yakalar.","P27")
# 35
GEM["P28"]=("""Four panels side by side, each showing how cleaning products are stored in a different home, front view, same scale. Panel 1: a closed high wall cabinet in a utility room drawn as a cut-away, with a child-safety latch on the door; inside, three original cleaning bottles with caps closed, no food. Panel 2: a tall locked broom closet in a hallway drawn as a cut-away; on its top shelf original cleaning bottles stand upright with caps closed next to a mop and bucket, no food. Panel 3: a high shelf in a laundry room above the washing machine, out of a child's reach, holding original capped detergent and bleach bottles, no food nearby. Panel 4: an open refrigerator; on its middle shelf, between a milk carton and a bowl of fruit, stands a glass jam jar with a screw lid filled with a cloudy bluish cleaning liquid. No text, no numbers, no labels on containers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Bir belediyenin sağlık birimi, \"Evinizde temizlik ürünlerini nerede saklıyorsunuz?\" yarışmasına gelen fotoğrafları değerlendiriyor. Jüri, fotoğraflardan birini güvenlik açısından uygun bulmuyor.\n\n**Jürinin uygun bulmadığı saklama biçimi hangi fotoğraftadır?**",
["1","2","3","4"],
["Ürünler kendi kaplarında, kapakları kapalı olarak çocuk kilitli yüksek dolaptadır; güvenli bir saklama biçimidir.",
 "Kilitli dolabın üst rafında, yiyeceklerden uzak ve kendi kaplarında duran ürünler güvenli saklanmıştır.",
 "Çamaşır makinesinin üstündeki yüksek raf çocukların ulaşamayacağı, yiyecek bulunmayan bir yerdir.",
 None],
"1, 2 ve 3. fotoğraflarda ürünler kendi kaplarında, kapakları kapalı, yüksekte ya da kilitli bir yerde ve yiyeceklerden ayrı saklanmıştır. 4. fotoğrafta temizlik sıvısı etiketsiz bir reçel kavanozuna aktarılmış ve buzdolabında süt ile meyvenin arasına konmuştur. Bu durumda ürün yiyecek sanılabilir ve yiyeceklere bulaşabilir; güvenli saklamanın iki temel kuralı birden çiğnenmiştir.","P28",sira=True,dogru="4")
# 36
q("varsayim","bağlam","zor",
"Kimya öğretmeni Tarık Bey, çamaşır suyu ile tuz ruhunun karıştırılmasının zehirli gaz oluşturduğunu anlatıyor. Talha, \"Tuz ruhu yerine mutfaktaki sirkeyi kullansaydık tehlike olmazdı, çünkü sirkeyi yemeklerde kullanıyoruz.\" diyor.\n\n**Talha'nın düşüncesiyle ilgili aşağıdakilerden hangisi doğrudur?**",
["Yanlıştır; sirke de asidik olduğundan çamaşır suyuyla karışınca zehirli gaz oluşabilir.",
 "Doğrudur; sirke yenebilen bir madde olduğu için hiçbir ürünle tehlikeli tepkime vermez.",
 "Doğrudur; sirke bazik olduğu için çamaşır suyuyla karışınca yalnız tuz ve su oluşur.",
 "Yanlıştır; sirke çamaşır suyunun etkisini yok ettiği için karışım lekeleri temizlemez."],
[None,"Bir maddenin yenebilir olması başka maddelerle tehlikeli tepkime vermeyeceği anlamına gelmez.",
 "Sirke asidiktir, bazik değildir; tepkimede zehirli gaz oluşabilir.",
 "Karar doğru, gerekçe yanlıştır; asıl tehlike temizliğin azalması değil, zehirli gaz oluşmasıdır."],
"Çamaşır suyundan zehirli gaz çıkmasına yol açan şey, ürünün asidik bir maddeyle karışmasıdır. Sirke de asidik bir maddedir; tuz ruhundan daha zayıf olsa da çamaşır suyuyla karıştırıldığında zehirli gaz açığa çıkabilir. Bu nedenle çamaşır suyu hiçbir ürünle, sirkeyle bile karıştırılmamalıdır. B seçeneği \"yenebilen madde her zaman zararsızdır\" yanılgısına dayanır.")
# 37
CIZ["P29"]=tabw(["Görevli","Kullandığı ürün","Eldiven","Gözlük","Havalandırma","Şikâyet"],
  [["K","Kireç çözücü","var","yok","var","gözde yanma"],["L","Çamaşır suyu","var","var","yok","öksürük, baş ağrısı"],["M","Lavabo açıcı","yok","var","var","elde kızarıklık"]],
  gen=(6.2,1.8),gw=[.9,1.4,.9,.9,1.3,1.4],wr=[8,12,7,7,12,11],fs=8.8)
q("karsilastirma","tablolu","zor",
"Bir hastanenin iş güvenliği uzmanı, aynı gün şikâyetle başvuran üç temizlik görevlisinin çalışma kayıtlarını tabloda karşılaştırıyor. Uzman her görevli için yalnız bir eksik önlemi tamamlatacak.\n\n**Kayıtlara göre görevlilerin şikâyetlerini önleyecek önlemler hangi seçenekte doğru eşleştirilmiştir?**",
["K: gözlük takmak — L: ortamı havalandırmak — M: eldiven takmak",
 "K: ortamı havalandırmak — L: gözlük takmak — M: eldiven takmak",
 "K: gözlük takmak — L: eldiven takmak — M: ortamı havalandırmak",
 "K: eldiven takmak — L: ortamı havalandırmak — M: gözlük takmak"],
[None,"K ortamı havalandırmıştır; onun eksiği gözlüktür. L'nin gözlüğü zaten vardır.",
 "L'nin eldiveni vardır, eksiği havalandırmadır; M de ortamı havalandırmıştır.",
 "K'nin eldiveni, M'nin gözlüğü vardır; önlemler eksik olanlarla değil, var olanlarla eşleştirilmiştir."],
"Tabloda K gözlük takmamış ve gözde yanma yaşamıştır; L ortamı havalandırmamış ve öksürük, baş ağrısı yaşamıştır; M eldiven takmamış ve elinde kızarıklık oluşmuştur. Her şikâyet, eksik önlemin koruduğu organla ilgilidir: gözlük gözü, havalandırma solunum yollarını, eldiven cildi korur. B seçeneği, şikâyeti tablodaki satırla değil yalnız ürün adıyla ilişkilendiren öğrenciyi yakalar.","P29")
# 38
GEM["P30"]=("""Three panels side by side showing the same woman (ponytail, green T-shirt, no gloves) in the same small bathroom whose only window is closed, in time order. Panel 1: she pours a thick white liquid from a white bleach bottle into a plastic bucket half full of water on the floor. Panel 2: she squeezes a stream of liquid from a tall blue bottle into the same bucket, and a pale yellow-green cloud starts to rise from the bucket. Panel 3: the yellow-green cloud has spread around her head; she is bent over coughing, one hand over her mouth, eyes squeezed and watering; the window is still closed. No text, no numbers, no labels on the bottles.""",["1","2","3"])
q("onculu","öncüllü","zor",
"Bir sağlık broşüründeki resimli öyküde, beyaz şişenin çamaşır suyu, mavi şişenin kireç çözücü olduğu belirtilmiştir. Öyküyü okuyan Serkan şu yorumları yapıyor:\n\nI. 3. resimde kadının öksürmesinin nedeni, 2. resimde ürünlerin karışmasıyla oluşan gazdır.\nII. Pencere açık olsaydı iki ürünü aynı kovada karıştırmak güvenli olurdu.\nIII. Kireç çözücü ayrı bir zamanda, kova iyice durulandıktan sonra kullanılmalıydı.\n\n**Serkan'ın yorumlarından hangileri doğrudur?**",
["I ve III","Yalnız I","I ve II","II ve III"],
[None,"III de doğrudur; ürünler aynı kapta ya da arka arkaya aynı yüzeyde buluşmamalıdır.",
 "Havalandırma gazın birikmesini azaltır ama gazın oluşmasını engellemez; II yanlıştır.",
 "II yanlıştır; ayrıca I'deki neden-sonuç ilişkisi resimlerde açıkça görülmektedir."],
"2. resimde kireç çözücü çamaşır suyunun bulunduğu kovaya eklenince sarımsı yeşil bir gaz yükselmeye başlamış, 3. resimde kadın bu gazı soluyarak öksürmüştür; I doğrudur. Pencereyi açmak zehirli gazın oluşmasını engellemez, yalnız birikmesini azaltır; II yanlıştır. İki ürün gerekiyorsa ayrı zamanlarda, kaplar ve yüzey iyice durulanarak kullanılmalıdır; III doğrudur.","P30")
# 39
q("gorus_degerlendirme","bağlam","kolay",
"Biten temizlik ürünlerinin boş kaplarıyla ne yapılacağı sınıfta tartışılıyor.\nOzan: \"Boş şişe iyice yıkanırsa evde su şişesi olarak kullanılabilir.\"\nİpek: \"Boş temizlik ürünü kaplarına yiyecek ya da içecek konmamalıdır.\"\nZehra: \"Boş kaplar kapağı kapatılarak geri dönüşüm kutusuna atılabilir.\"\n\n**Hangi öğrencilerin görüşü doğrudur?**",
["İpek ve Zehra","Yalnız İpek","Ozan ve Zehra","Ozan ve İpek"],
[None,"Zehra'nın görüşü de doğrudur; plastik ve cam ürün kapları geri dönüşüme gönderilebilir.",
 "Yıkanan kapta ürün kalıntısı kalabilir ve kap başkaları tarafından hâlâ temizlik ürünü sanılabilir ya da tersi olabilir; Ozan yanılmaktadır.",
 "Ozan'ın görüşü yanlıştır; temizlik ürünü kapları içecek kabı olarak kullanılmaz."],
"Temizlik ürünü kaplarının iç yüzeyinde yıkansa bile kalıntı kalabilir; ayrıca bu kaplara su konması karışıklığa ve kazalara yol açar. Bu nedenle İpek'in dediği gibi bu kaplara yiyecek ya da içecek konmaz. Boş kapların kapağı kapatılarak geri dönüşüme atılması doğru bir davranıştır; Zehra da haklıdır. Ozan'ın önerisi ise yanlışlıkla ürün içme kazalarının en sık nedenlerinden biridir.")
# 40
q("surec_siralama","bağlam","zor",
"Derişik bir tuz ruhu ürününün etiketinde \"Kullanmadan önce suyla seyreltiniz.\" yazmaktadır. Okul temizlik görevlisi Halil Bey'in yapacağı işler karışık olarak verilmiştir:\nI. Eldiven ve gözlüğünü takıp pencereyi açar.\nII. Ürünü yavaşça kovadaki suyun üzerine ekler.\nIII. Kovaya etikette yazan miktarda soğuk su koyar.\nIV. Karışımı kullanıp kovayı bol suyla durular.\n\n**Halil Bey'in bu işleri güvenli biçimde yapma sırası aşağıdakilerden hangisidir?**",
["I, III, II, IV","I, II, III, IV","III, II, I, IV","II, III, I, IV"],
[None,"Derişik ürün boş kovaya konup üzerine su eklenirse ürün sıçrayabilir; önce su, sonra ürün konmalıdır.",
 "Koruyucu donanım ürünle çalışmaya başlamadan önce takılmalıdır; burada ürün eldivensiz seyreltilmiştir.",
 "Hem ürün suyun önüne alınmış hem de donanım ürünle çalışıldıktan sonra takılmıştır."],
"Önce eldiven, gözlük takılır ve ortam havalandırılır (I). Derişik ürünlerde kovaya önce su konur (III), ürün suyun üzerine yavaşça eklenir (II); böylece ürün sıçramaz ve karışım aniden ısınmaz. Kullanımdan sonra kova bol suyla durulanır (IV). B seçeneğini işaretleyen öğrenci ürünle suyun eklenme sırasının önemini gözden kaçırmıştır.")
# 41
CIZ["P31"]=cizgiG([0,1,2,3,4,5,6],[[20,38,52,61,65,63,60]],["Karışımın sıcaklığı"],"Ürün suya eklendikten sonra geçen süre (dk)","Sıcaklık (°C)",ylim=(0,75),gen=(5.0,3.0),stil=("-o",))
q("neden_sonuc","grafikli","zor",
"Bir lavabo açıcının etiketinde \"Ürünün üzerine sıcak su dökmeyiniz; kabı çıplak elle tutmayınız.\" uyarısı vardır. Kimya laboratuvarında teknisyen Filiz Hanım, ürünün tanecikli kısmından bir miktarı 20 °C'deki suya ekleyip karışımın sıcaklığını ölçüyor.\n\n**Grafikteki sonuca göre etiketteki uyarının nedeni aşağıdakilerden hangisidir?**",
["Ürün suda çözünürken ısı açığa çıkar; karışım ısınıp sıçrayarak yakabilir.",
 "Ürün suda çözünürken ısı alır; karışım soğuyup kabın çatlamasına yol açar.",
 "Ürün suda çözünmez; tanecikler kabın dibinde birikip gideri yeniden tıkar.",
 "Ürün suyun sıcaklığını değiştirmez; uyarı yalnız ürünün kokusu nedeniyle konmuştur."],
[None,"Grafikte sıcaklık düşmemiş, 20 °C'den 65 °C'ye yükselmiştir; ürün ısı almamış, vermiştir.",
 "Sıcaklığın bu kadar yükselmesi ürünün suyla etkileştiğini gösterir; çözünmeyen bir madde suyu ısıtmaz.",
 "Grafik sıcaklığın 45 °C kadar arttığını gösterir; uyarının nedeni koku değil, ısınmadır."],
"Grafikte ürün suya eklendikten sonra karışımın sıcaklığı 4 dakikada 20 °C'den 65 °C'ye çıkmıştır. Bu, ürünün suda çözünürken çevresine ısı verdiğini gösterir; üzerine bir de sıcak su dökülürse karışım kaynayarak sıçrayabilir ve hem kabı hem cildi yakabilir. B seçeneği, sıcaklık değişimini ters yönde okuyan öğrenciyi yakalar.","P31")
# 42
q("karar_tercih","uzun şıklı","zor",
"Bir kreşin mermer lavabolarında musluk çevresinde kireç lekeleri oluşmuştur. Kreş müdürü Polat Bey, hem çocukların hem de lavaboların zarar görmeyeceği bir temizlik planı seçecektir.\n\n**Polat Bey'in seçmesi gereken en uygun plan aşağıdakilerden hangisidir?**",
["Çocuklar kreşte yokken mermere zarar vermeyen nötr bir temizleyiciyle, pencereler açık tutularak temizlik yaptırmak",
 "Çocuklar sınıftayken kireç çözücüyü suyla seyreltip mermer lavabolarda kısa süre kullandırmak",
 "Kireç çözücüyle çamaşır suyunu karıştırıp kireci ve mikropları tek seferde temizletmek",
 "Kireç çözücüyü lavabolara sürüp etki etsin diye kapı ve pencereler kapalıyken bir gece bekletmek"],
[None,"Seyreltilen kireç çözücü yine asidiktir ve mermeri aşındırır; ayrıca çocuklar kreşteyken temizlik yapılmaktadır.",
 "Çamaşır suyu ile asidik kireç çözücü karıştırılırsa zehirli gaz oluşur; bu plan en tehlikeli olanıdır.",
 "Uzun süre bekleyen asit mermeri daha çok aşındırır; kapalı ortamda biriken buhar da sabah gelen çocuklara zarar verir."],
"Kireç çözücüler asidik olduğu için mermeri aşındırır; mermer lavabolarda nötr bir temizleyici seçilmelidir. Temizliğin çocuklar yokken ve ortam havalandırılarak yapılması, ürün buharının çocuklara ulaşmasını önler. B seçeneği çocukları ve mermeri koruduğunu sansa da asidik ürünü seyreltmek mermere zararı ortadan kaldırmaz.")
# 43
CIZ["P32"]=tabw(["İfade","Rana","Sevgi","Tuba"],[["Temizlik ürünleri yiyeceklerden ayrı saklanır.","D","D","D"],
  ["Kireç çözücü mermer yüzeylerde kullanılabilir.","Y","D","Y"],["Çamaşır suyunun buharı solunmamalıdır.","D","D","Y"],
  ["Ürün göze kaçarsa göz ovuşturulmalıdır.","Y","Y","Y"]],gen=(6,2.3),gw=[4,.75,.75,.75],wr=[46,6,6,6])
q("dy_dizisi","görselli","kolay",
"Fen öğretmeni Vedat Bey, temizlik güvenliğiyle ilgili dört ifadeyi tahtaya yazıyor. Rana, Sevgi ve Tuba her ifadeyi doğru (D) ya da yanlış (Y) olarak işaretliyor; cevapları tabloda gösterilmiştir.\n\n**Tablodaki cevaplara göre bütün ifadeleri doğru değerlendiren öğrenci kimdir?**",
["Rana","Sevgi","Tuba","Hiçbiri"],
[None,"Sevgi, asidik kireç çözücünün mermerde kullanılabileceğini söyleyerek 2. ifadede hata yapmıştır.",
 "Tuba, çamaşır suyunun buharının solunmaması gerektiğini söyleyen doğru ifadeye Y demiştir.",
 "Rana'nın dört cevabı da doğrudur; tablo dikkatle okunmamıştır."],
"İfadelerin doğru değerlendirmesi sırasıyla D, Y, D, Y'dir: kireç çözücü mermeri aşındırır, göze kaçan ürün ise ovuşturulmadan bol suyla yıkanır. Tabloda bu sırayı yalnız Rana işaretlemiştir. Sevgi 2. ifadede, Tuba 3. ifadede hata yapmıştır.","P32",sira=True,dogru="Rana")
# 44
GEM["P33"]=("""One panel, a home bathroom, side view, bright and simple. On the tiled floor stands an open plastic mop bucket half full of cloudy water, a white bleach bottle lying beside it with its cap off. A mop leans against the wall. A toddler of about one and a half years in a diaper and T-shirt sits on the floor right next to the bucket, leaning over it with one hand dipped into the water and the other hand near the mouth. No adult is in the room; the bathroom door is open. No text, no numbers, no labels.""",[])
q("varsayim","görselli","kolay",
"Bir annenin sağlık ocağında anlattığı olay, aile hekiminin bilgilendirme sunumunda bir resimle gösteriliyor. Hekim, \"Temizliği yapan kişi işi biter bitmez tek bir şey yapsaydı bu tehlikeli durum hiç oluşmazdı.\" diyor.\n\n**Hekimin sözünü ettiği davranış aşağıdakilerden hangisidir?**",
["Kovadaki karışımı boşaltıp kovayı durulamak ve şişenin kapağını kapatıp kaldırmak",
 "Kovanın yanına bir havlu koyarak dökülen suyun kaymaya yol açmasını önlemek",
 "Banyonun penceresini açarak kovadaki karışımın kokusunun gitmesini sağlamak",
 "Kovaya biraz daha su ekleyerek karışımın rengini açmak"],
[None,"Kayma da bir ev kazasıdır ama resimdeki asıl tehlike çocuğun çamaşır suyu karışımına dokunup elini ağzına götürmesidir.",
 "Havalandırma kokuyu azaltır ama kovada kalan karışım çocuğun ulaşabileceği yerde durmaya devam eder.",
 "Seyreltmek karışımı zararsız yapmaz; çocuk yine karışıma dokunabilir ve yutabilir."],
"Resimde kapağı açık çamaşır suyu şişesi ve içinde karışım bulunan kova, yerde ve küçük çocuğun yanındadır; çocuk bir elini karışıma sokmuş, öbür elini ağzına götürmektedir. İş biter bitmez karışım boşaltılıp kova durulansaydı ve şişe kapatılıp kaldırılsaydı çocuk ürüne hiç ulaşamazdı. C seçeneği bir önlem gibi görünse de ürünü çocuğun önünden kaldırmadığı için tehlikeyi ortadan kaldırmaz.","P33")
# 45
CIZ["P34"]=cizgiG([0,2,4,6,8],[[5,4.9,4.8,4.7,4.6],[5,4.1,3.2,2.4,1.7]],["Kapağı kapalı şişe","Kapağı açık şişe"],"Geçen süre (hafta)","Etken madde oranı (%)",ylim=(0,5.8),gen=(5.0,3.0))
q("hipotez_sinama","grafikli","kolay",
"Bir temizlik ürünü fabrikasının laboratuvarında çalışan Melek Hanım, \"Kapağı açık bırakılan çamaşır suyu zamanla etkisini kaybeder.\" hipotezini sınamak için aynı üründen iki şişeyi aynı rafta saklıyor ve iki haftada bir ölçüm yapıyor.\n\n**Grafiğe göre Melek Hanım'ın hipotezi ve ulaşılacak öneri hangi seçenekte doğru verilmiştir?**",
["Desteklenir; çamaşır suyu kapağı sıkıca kapalı saklanmalıdır.",
 "Desteklenir; çamaşır suyu kapağı açık saklanırsa daha güçlü olur.",
 "Desteklenmez; iki şişedeki etken madde oranı eşit kalmıştır.",
 "Desteklenmez; kapağı kapalı şişedeki etken madde daha hızlı azalmıştır."],
[None,"Grafikte kapağı açık şişedeki etken madde oranı %5'ten %1,7'ye düşmüştür; ürün güçlenmemiş, zayıflamıştır.",
 "Kapalı şişede oran %4,6'da kalırken açık şişede %1,7'ye inmiştir; değerler eşit değildir.",
 "Çizgiler karıştırılmıştır; daha hızlı azalan, kapağı açık şişedir."],
"Grafikte iki şişe de %5 etken maddeyle başlamıştır. 8 hafta sonunda kapağı kapalı şişede oran %4,6'ya, kapağı açık şişede %1,7'ye inmiştir; hipotez desteklenir. Kapağın kapalı tutulması hem ürünün etkisini korur hem de buharın ortama yayılmasını ve çocukların ürüne kolayca ulaşmasını önler.","P34")
# 46
q("model_benzetme","bağlam","kolay",
"Fen öğretmeni Kadir Bey, temizlik ürünlerinin ambalajındaki kırmızı çerçeveli uyarı simgelerini trafik levhalarına benzetiyor.\n\n**Bu benzetmede uyarı simgeleri ile trafik levhalarının ortak yönü aşağıdakilerden hangisidir?**",
["İkisi de okuma bilmeyenlerin bile anlayabileceği resimlerle tehlikeye karşı uyarır.",
 "İkisi de yalnız yetişkinlerin uyması gereken kuralları gösterir.",
 "İkisi de ürünün ya da yolun ne kadar süre kullanılabileceğini bildirir.",
 "İkisi de tehlikeyi tamamen ortadan kaldırdığı için başka önleme gerek bırakmaz."],
[None,"Uyarılar herkesi korumak içindir; simgeler özellikle okuma bilmeyenlerin de anlayabileceği biçimde tasarlanır.",
 "Uyarı simgeleri kullanım süresini değil, ürünün tehlike türünü gösterir.",
 "Simgeler tehlikeyi haber verir, ortadan kaldırmaz; eldiven, havalandırma gibi önlemler yine gerekir."],
"Trafik levhaları ve ürün üzerindeki uyarı simgeleri, uzun yazılar okumaya gerek kalmadan tehlikeyi bir bakışta anlatan evrensel resimlerdir. Aşındırıcı, zehirli ya da yanıcı ürün simgeleri, ürünü kullanacak kişiye hangi önlemi alması gerektiğini hatırlatır. D seçeneği güçlü bir yanılgıyı yansıtır: simge yalnız uyarır, tedbiri kişinin kendisi almalıdır.")
# 47
CIZ["P35"]=cubukG(["Mutfak","Banyo","Çamaşır odası\nve balkon","Diğer"],[38,34,16,12],"Kazaların yüzdesi (%)",yatay=True,birim="%",gen=(5.4,2.6),renk="#80cbc4")
q("veri_yorumlama","grafikli","kolay",
"Ortaokul öğrencisi Yeşim, sağlık bilgisi dersi için evde yaşanan temizlik ürünü kazalarının evin hangi bölümünde olduğunu gösteren bir grafik buluyor. Öğretmeni, \"Uyarı çıkartmalarını kazaların yarısından fazlasının yaşandığı iki yere asın.\" diyor.\n\n**Grafiğe göre Yeşim uyarı çıkartmalarını hangi iki yere asmalıdır?**",
["Mutfak ve banyo","Banyo ve çamaşır odası","Mutfak ve çamaşır odası","Çamaşır odası ve diğer yerler"],
[None,"Banyo (%34) ile çamaşır odası (%16) toplamı %50'dir; yarıdan fazla değildir ve en büyük iki pay değildir.",
 "Mutfak (%38) ile çamaşır odası (%16) toplamı %54'tür ama en çok kazanın yaşandığı ikinci yer olan banyo atlanmıştır.",
 "Bu iki yerin toplamı yalnız %28'dir; en az kazanın yaşandığı yerlerdir."],
"Grafikte kazaların %38'i mutfakta, %34'ü banyoda yaşanmıştır; bu iki yerin toplamı %72'dir. Kazaların yarısından fazlası bu iki yerde olduğu için çıkartmalar mutfak ve banyoya asılmalıdır. C seçeneği de %50'yi aşar ama öğretmenin amacına en uygun olan, en çok kazanın yaşandığı iki yeri seçmektir.","P35")
# 48
q("deney_tasarimi","öncüllü","zor",
"Emre, \"Çamaşır suyu renkli kumaşların rengini açar mı?\" sorusunu araştırmak için bir deney planlıyor. Planına şu maddeleri yazıyor:\n\nI. Aynı renkteki aynı kumaştan eşit büyüklükte parçalar kesmek\nII. Parçaların yarısını seyreltik çamaşır suyuna, yarısını yalnız suya aynı süre koymak\nIII. Deney sırasında eldiven takmak ve ortamı havalandırmak\n\n**Emre'nin deneyinin hem güvenilir hem güvenli olması için hangi maddeler planda yer almalıdır?**",
["Yalnız II","I ve II","II ve III","I, II ve III"],
["Yalnız II yeterli değildir; kumaşlar aynı olmazsa renk farkı kumaş farkından kaynaklanabilir.",
 "Deney güvenilir olur ama çamaşır suyuyla çalışılırken eldiven ve havalandırma da gereklidir; soru güvenliği de sormaktadır.",
 "Kumaşların aynı olması (I) kontrol değişkenidir; bu madde olmadan sonuç güvenilir olmaz.",None],
"I, kumaşın cinsi, rengi ve büyüklüğü gibi kontrol değişkenlerini sabit tutar. II, yalnız çamaşır suyunun etkisini görmek için suyla karşılaştırma (kontrol grubu) oluşturur. III ise çamaşır suyuyla çalışırken cildi ve solunum yollarını koruyan güvenlik tedbiridir. \"I ve II\" seçeneği güvenilirliği sağlar ama deneyi yapan kişinin güvenliğini gözden kaçırır.",None,sira=True,dogru="I, II ve III")
# 49
q("hata_bulma","bağlam","zor",
"Zeynep, asit ve bazların temizlikte kullanımıyla ilgili defterine dört not yazıyor:\n(1) Kireç çözücüler asidik, lavabo açıcılar bazik ürünlerdir.\n(2) Kuvvetli asitler de kuvvetli bazlar da cildi aşındırabilir.\n(3) Asidik ve bazik ürünler karıştırılırsa birbirini nötrleştirir; bu yüzden karıştırmak tehlike oluşturmaz.\n(4) Ürün cilde değerse bölge bol suyla yıkanmalıdır.\n\n**Zeynep'in notlarından hangisi yanlıştır ve neden?**",
["(3); karıştırma sırasında ısı açığa çıkabilir, sıçrama ve zehirli gaz oluşabilir.",
 "(2); bazlar cildi aşındırmaz, yalnız asitler yakar.",
 "(1); kireç çözücüler bazik, lavabo açıcılar asidik ürünlerdir.",
 "(4); cilde değen ürün suyla yayılacağı için kuru bezle silinmelidir."],
[None,"Kuvvetli bazlar da cilde yanık oluşturur; lavabo açıcıların eldivenle kullanılmasının nedeni budur.",
 "Ürün türleri doğru yazılmıştır; kireç çözücü kireci çözen asidik, lavabo açıcı bazik bir üründür.",
 "Kuru bezle silmek ürünü cilde yayar ve ovalar; doğru ilk yardım bol suyla yıkamaktır."],
"Zeynep'in (1), (2) ve (4) numaralı notları doğrudur. (3) numaralı not yanlıştır: kuvvetli asidik ve bazik ürünler karıştırıldığında tepkimede ısı açığa çıkar ve karışım sıçrayabilir; çamaşır suyu gibi bazı ürünler asitle karıştığında zehirli gaz da oluşur. \"Nötrleşir, öyleyse zararsızdır\" düşüncesi bu konudaki en yaygın yanılgıdır.")
# 50
GEM["P36"]=("""Four panels side by side showing the same young woman (short curly hair, orange T-shirt) doing four things right after finishing a bathroom cleaning, in the same bathroom, same scale. Panel 1: she empties a plastic bucket into the toilet and rinses the bucket under the bathtub tap. Panel 2: she washes her hands with soap at the sink; her used rubber gloves hang on the edge of the sink. Panel 3: she walks out of the bathroom door, leaving a white cleaning bottle open with its cap lying beside it on the low edge of the bathtub, at the height of a small child. Panel 4: she opens the bathroom window wide. No text, no numbers, no labels on the bottle.""",["1","2","3","4"])
q("hata_bulma","görselli","orta",
"Bir ev ekonomisi kitabında, banyo temizliği bittikten hemen sonra yapılanlar dört resimle anlatılıyor. Kitabın editörü, resimlerden birinde okuru yanlış yönlendirecek bir davranış olduğunu fark ediyor.\n\n**Editörün fark ettiği hatalı davranış hangi resimdedir ve bu davranış neye yol açabilir?**",
["3; ürün buhar yaymayı sürdürür ve küçük çocuklar ürüne kolayca ulaşabilir.",
 "1; kovadaki karışım tuvalete dökülürse borular tıkanır.",
 "2; eldiven çıkarıldıktan sonra eller sabunla yıkanırsa cilt tahriş olur.",
 "4; pencere açılırsa ürünün buharı komşu evlere ulaşır."],
[None,"Kullanılmış seyreltik karışımı tuvalete dökmek ve kovayı durulamak, karışımın ortada kalmasını önleyen doğru bir davranıştır.",
 "Temizlikten sonra elleri sabunla yıkamak, cilde bulaşmış ürün kalıntılarını uzaklaştırır.",
 "Pencereyi açmak ortamda kalan buharı dışarı atar; dışarıda hızla seyrelen buhar bir tehlike oluşturmaz."],
"1. resimde karışım boşaltılıp kova durulanmakta, 2. resimde eller sabunla yıkanmakta, 4. resimde pencere açılarak ortam havalandırılmaktadır. 3. resimde ise kapağı açık temizlik ürünü küvetin alçak kenarında, küçük bir çocuğun boyuna uygun yükseklikte bırakılmıştır. Açık şişe buhar yaymayı sürdürür, devrilebilir ve çocuk tarafından ağza götürülebilir; ürün kapatılıp kilitli dolaba kaldırılmalıdır.","P36")
# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P37"]=("""One panel: school laboratory materials laid out neatly on a white table, seen from slightly above. From left to right: four small square pieces of different glove materials in a row (a thin cream-coloured latex piece, a blue nitrile piece, a white woven cotton fabric piece, a thin transparent plastic-bag piece); four empty glass petri dishes; a small pack of blue litmus paper strips; a small brown dropper bottle (vinegar); a digital stopwatch; a pair of clear safety goggles. Everything clearly separated, nothing overlapping. No people, no text, no numbers, no readable labels.""",[])
o("deney_tasarimi","orta",
"Okul laboratuvarında Nazlı'ya, temizlikte kullanılan eldivenlerin asidik ürünlere karşı koruyuculuğunu araştırması için fotoğraftaki malzemeler veriliyor. Öğretmen, deneyde kireç çözücü yerine sirke kullanılmasını istiyor.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Örnek: Nitril parçasının altındaki turnusol kâğıdı, pamuklu kumaşın altındakine göre çok daha geç kızarır; yani nitril asidi daha uzun süre geçirmez.",2,
  "Malzemeler arasında bir karşılaştırma kurup ölçülecek sonucu (kâğıdın kızarma süresi ya da asidin geçmesi) belirtmeyen, yalnız \"eldivenler korur\" diyen cevap 1 puan."),
 ("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: eldiven malzemesinin cinsi. Bağımlı: turnusol kâğıdının kızarmasına kadar geçen süre. Kontrol: damlatılan sirkenin miktarı, malzeme parçalarının büyüklüğü, turnusol kâğıdının türü ve ortam sıcaklığı.",3,
  "Bağımsız ve bağımlı değişkeni doğru yazıp kontrol değişkeni olarak yalnız \"sirke\" yazan (miktarını belirtmeyen) cevap 2 puan; değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Öğretmenin kireç çözücü yerine sirke kullanılmasını istemesinin nedenini açıklayınız.","Sirke de asidik olduğu için turnusol kâğıdını kızartır ve deneyin amacına hizmet eder; ancak kireç çözücüden çok daha zayıf bir asittir, cilde ya da göze sıçradığında ciddi zarar vermez ve buharı tahriş edici değildir.",2,
  "Sirkenin asidik olduğunu belirtip daha güvenli olduğunu söylemeyen ya da yalnız \"daha güvenli\" deyip asit olduğu için deneye uygun olduğunu belirtmeyen cevap 1 puan.")],"P37")
# O2
CIZ["P38"]=cubukG(["Çocuğun ürüne\nulaşması","Ürünün başka\nkaba aktarılması","Ürünlerin\nkarıştırılması","Eldivensiz\nkullanım"],[41,26,18,15],"Kazaların yüzdesi (%)",birim="%",gen=(5.6,3.0),renk="#ffab91")
o("veri_yorumlama","orta",
"Bir hastanenin acil servisi, bir yıl içinde gelen temizlik ürünü kazalarını nedenlerine göre sınıflandırıp çubuk grafikle gösteriyor. Hastane, kazaları azaltmak için bir bilgilendirme kartı hazırlayacak.",
[("Grafiğe göre kazaların en sık nedeni nedir? Bu nedene yönelik alınabilecek iki önlem yazınız.","En sık neden çocuğun ürüne ulaşmasıdır (%41). Önlemler: ürünleri yüksekte ve kilitli dolapta saklamak; kullanım sırasında ve sonrasında ürünü çocuğun bulunduğu yerde açık bırakmamak (çocuk kilitli kapak kullanmak da kabul edilir).",3,
  "Nedeni doğru okuyup tek önlem yazan cevap 2 puan; nedeni yanlış okuyup bu nedene uygun önlemler yazan ya da yalnız nedeni yazan cevap 1 puan."),
 ("\"Ürünün başka kaba aktarılması\" neden kazaya yol açar? Açıklayınız.","Ürün su şişesi, bardak ya da kavanoz gibi yiyecek-içecek kaplarına aktarılınca etiketini ve uyarı simgelerini kaybeder; su ya da içecek sanılarak içilebilir.",2,
  "Yalnız \"etiketsiz kalır\" ya da yalnız \"su sanılır\" diyen, iki fikri birleştirmeyen cevap 1 puan."),
 ("Grafikteki en az görülen iki neden birlikte kaç kazanın yüzdesini oluşturur? Bu iki nedeni önlemek için karta yazılacak tek bir cümle öneriniz.","%33 (ürünlerin karıştırılması %18 + eldivensiz kullanım %15). Örnek cümle: \"Temizlik ürününü tek başına kullan, mutlaka eldiven tak.\"",2,
  "Toplamı doğru bulup iki nedeni birlikte kapsamayan bir cümle yazan ya da cümle uygun olup toplamı yanlış bulan cevap 1 puan.")],"P38")
# O3
GEM["P39"]=("""One panel, a home kitchen in straight front view, bright and simple. Several unsafe situations are visible at once and each must be clearly recognisable: (a) on the kitchen counter, a transparent drinking-water bottle filled with a bright blue liquid stands right beside two empty drinking glasses and a jug of water; (b) the cabinet under the sink stands wide open at floor level, with three cleaning bottles inside, one of them lying on its side with its cap off; (c) a woman without gloves sprays a cleaning spray into an open oven, holding the spray close to her face; (d) a toddler stands right next to her legs looking up; (e) the kitchen window behind is clearly closed. No text, no numbers, no labels on bottles.""",[])
o("hata_bulma","kolay",
"Bir aile hekimi, ev ziyaretinde gördüğü durumu hastalarını uyarmak için bir çizimle anlatıyor. Çizimde aynı anda birkaç güvenlik hatası bulunmaktadır.",
[("Çizimdeki üç güvenlik hatasını yazınız.","Temizlik ürünü su şişesine aktarılıp bardakların yanına konmuştur; lavabo altındaki dolap açık, içindeki bir şişe devrilmiş ve kapağı açıktır; kadın eldivensiz ve yüzüne yakın sprey kullanmaktadır; çocuk temizlik yapılan yerdedir; pencere kapalıdır. (Herhangi üçü)",3,
  "Üç hatadan ikisini doğru yazan cevap 2 puan, yalnız birini yazan cevap 1 puan."),
 ("Yazdığınız hatalardan ikisinin yol açabileceği tehlikeyi yazınız.","Su şişesindeki ürün su sanılarak içilebilir (zehirlenme, iç organlarda yanık); açık dolaptaki ürüne çocuk ulaşıp yutabilir; eldivensiz kullanım ciltte yanık yapar; kapalı pencere buharın birikip solunmasına yol açar.",2,
  "Yalnız bir hatanın tehlikesini doğru açıklayan cevap 1 puan; tehlikeyi \"zararlı olur\" gibi genel bir ifadeyle veren cevap puan almaz."),
 ("Bu mutfağın güvenli hâle gelmesi için yapılması gereken iki düzenlemeyi yazınız.","Ürünü kendi kabına geri koyup kilitli ve yüksek bir dolaba kaldırmak; lavabo altındaki dolaba çocuk kilidi takmak ya da ürünleri oradan kaldırmak; temizliği çocuk odadan çıkarıldıktan sonra eldivenle ve pencere açıkken yapmak. (Herhangi ikisi)",2,
  "Tek düzenleme yazan cevap 1 puan.")],"P39")
# O4
def _etiket2():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6.4); ax.axis("off")
        ax.add_patch(FancyBboxPatch((.2,.2),9.6,6.0,boxstyle="round,pad=0,rounding_size=.3",fc="#f3e5f5",ec="#4a148c",lw=1.6))
        ax.text(5,5.65,"LAVABO AÇICI (granül)",ha="center",fontsize=12.5,weight="bold",color="#4a148c")
        ax.text(.6,5.0,"İçerik: sodyum hidroksit (pH 14)",fontsize=9.5)
        ax.text(.6,4.25,"Kullanım: 2 kaşık ürünü gidere dökün, üzerine 1 bardak soğuk su\nekleyin, 15 dk bekleyin.",fontsize=9.3,va="center")
        ax.text(.6,3.45,"Uyarılar:",fontsize=10,weight="bold",color="#c62828")
        for i,t in enumerate(["Sıcak su kullanmayınız; ürün suyla ısınır ve sıçrayabilir.","Başka temizlik ürünleriyle karıştırmayınız.",
                              "Lastik eldiven ve koruyucu gözlük takınız.","Alüminyum ve boyalı yüzeylere dökmeyiniz."]):
            ax.text(.8,2.95-i*.6,"• "+t,fontsize=9.3)
    return (f,(6,3.8))
CIZ["P40"]=_etiket2()
o("etiket_okuma","orta",
"Mutfaktaki gider tıkanınca Gamze, marketten bir lavabo açıcı alıyor. Ürünü kullanmadan önce ambalajındaki etiketi dikkatle okuyor.",
[("Etiketteki bilgilere göre ürün asidik mi baziktir? Bu bilgiden hareketle ürünün cilde değmesi durumunda ne olacağını açıklayınız.","Baziktir (pH 14, kuvvetli baz). Kuvvetli bazlar cildi aşındırır; ürün cilde değerse yanık oluşturur, bu yüzden eldiven gereklidir.",2,
  "Ürünün bazik olduğunu yazıp cilde etkisini açıklamayan ya da etkiyi açıklayıp asit/baz belirlemesini yanlış yapan cevap 1 puan."),
 ("Gamze giderde biriken suyun sıcak olduğunu fark ediyor. Etikete göre ürünü hemen dökmeli midir? Gerekçesiyle yazınız.","Dökmemelidir. Etikette ürünün suyla ısındığı ve sıcak suyla sıçrayabileceği yazılıdır; önce giderdeki sıcak suyun soğuması ya da akması beklenmeli, ürün soğuk suyla kullanılmalıdır.",3,
  "\"Dökmemeli\" deyip gerekçeyi etiketteki ısınma-sıçrama uyarısına dayandırmayan cevap 1 puan; gerekçeyi doğru açıklayıp ne yapılması gerektiğini yazmayan cevap 2 puan."),
 ("Gider açılmadıysa Gamze'nin evdeki kireç çözücüyü de gidere dökmesi doğru olur mu? Açıklayınız.","Doğru olmaz. Etiket başka ürünlerle karıştırmayı yasaklar; kuvvetli baz ile asidik kireç çözücü karışınca ısı açığa çıkar, karışım sıçrayabilir ve tehlikeli gazlar oluşabilir.",2,
  "\"Doğru olmaz\" deyip yalnız \"etikette yazıyor\" gerekçesini veren cevap 1 puan.")],"P40")
# O5
GEM["P41"]=("""Two panels side by side. Panel 1: a teenage girl cleaning a bathroom sink with a blue spray bottle, wearing no gloves; a few droplets of liquid splash onto the back of her bare left hand, where a small reddened patch is appearing; she looks surprised. Panel 2: the same girl holding the back of her left hand under a running cold-water tap at the sink, water clearly flowing over the reddened area; she is looking at a wall clock above the mirror. No text, no numbers on the clock face (just hands), no labels on the bottle.""",["1","2"])
o("ilk_yardim","kolay",
"Lavaboyu kireç çözücüyle temizleyen Dilan'ın başına gelen olay ve sonrasında yaptığı iki resimle anlatılmıştır.",
[("1. resimde Dilan'ın elindeki kızarıklığın nedeni nedir? Bu durumu önleyecek önlemi yazınız.","Kireç çözücü asidik ve aşındırıcıdır; eldivensiz eline sıçrayan ürün cildi tahriş edip kızarıklık oluşturmuştur. Önlem: lastik eldiven takmak.",2,
  "Nedeni doğru açıklayıp önlem yazmayan ya da yalnız önlemi yazan cevap 1 puan."),
 ("2. resimdeki uygulama doğru mudur? Dilan'ın elini ne kadar süre bu şekilde tutması gerektiğini ve nedenini yazınız.","Doğrudur. Eli en az 15 dakika boyunca bol akan suyun altında tutmalıdır; böylece ciltteki ürün tamamen uzaklaşır ve seyrelir, yanığın derinleşmesi önlenir.",3,
  "Uygulamanın doğru olduğunu ve süreyi yazıp nedeni açıklamayan cevap 2 puan; yalnız \"doğrudur\" diyen cevap 1 puan."),
 ("Kızarıklık geçmez ya da ürün gözüne de sıçramış olsaydı Dilan ne yapmalıydı?","Gözü ovuşturmadan, göz kapakları açık tutularak bol suyla yıkamalı; ürünün kutusunu alıp 114 Ulusal Zehir Danışma Merkezi'ni aramalı ya da bir sağlık kuruluşuna başvurmalıdır.",2,
  "Göz yıkamayı ya da sağlık desteği almayı yalnız birini yazan cevap 1 puan.")],"P41")
# O6
GEM["P42"]=("""Two panels side by side showing two identical small bathrooms of the same size and layout, straight front view. Panel 1: the bathroom window is wide open and a ceiling exhaust fan is visibly running (small motion lines only); a man wearing yellow rubber gloves and clear safety goggles scrubs the bathtub with a long-handled brush, keeping his face away from the tub. Panel 2: the bathroom window is closed and the exhaust fan is off; a man without gloves or goggles leans over the bathtub and sprays a cleaning spray close to his face; a faint haze fills the room. No text, no numbers, no labels.""",["1","2"])
o("karsilastirma","orta",
"İki apartman görevlisinin aynı ürünle banyo temizliği yaparken çekilmiş fotoğrafları bir iş güvenliği eğitiminde karşılaştırılıyor.",
[("İki fotoğraf arasındaki güvenlikle ilgili üç farkı yazınız.","1. fotoğrafta pencere açık ve aspiratör çalışıyor, 2.'de pencere kapalı ve aspiratör kapalı; 1.'de eldiven ve gözlük var, 2.'de yok; 1.'de yüz temizlenen yüzeyden uzakta ve uzun saplı fırça kullanılıyor, 2.'de sprey yüzüne yakın tutuluyor.",3,
  "İki farkı doğru yazan cevap 2 puan, bir farkı yazan cevap 1 puan."),
 ("2. fotoğraftaki görevlinin temizlikten sonra yaşayabileceği iki sağlık sorununu, nedenleriyle birlikte yazınız.","Buharın kapalı ortamda birikmesi nedeniyle öksürük, nefes darlığı, baş ağrısı; eldivensiz çalıştığı için ellerde kızarıklık veya yanık; gözlük takmadığı ve spreyi yüzüne yakın tuttuğu için gözde yanma.",2,
  "Sağlık sorunlarından yalnız birini nedeniyle yazan ya da ikisini nedensiz yazan cevap 1 puan."),
 ("Aspiratör ile açık pencerenin birlikte kullanılması neden yalnız birinin kullanılmasından daha etkilidir?","Açık pencere dışarıdan temiz hava girmesini, aspiratör ise içerideki buharlı havanın dışarı atılmasını sağlar; birlikte kullanıldığında hava akımı hızlanır ve buhar daha kısa sürede uzaklaşır.",2,
  "Yalnız \"hava daha hızlı değişir\" diyen, temiz havanın girişi ile buharlı havanın çıkışını ilişkilendirmeyen cevap 1 puan.")],"P42")
# O7
o("gorus_degerlendirme","zor",
"Bir sosyal medya videosunda \"Mucize temizlik karışımı\" önerilmektedir: Bir kovaya çamaşır suyu, kireç çözücü ve biraz da amonyaklı cam temizleyici konmakta, karışımla banyo temizlenmektedir. Sınıfta bu video tartışılıyor.\nLeyla: \"Her ürün farklı bir kiri temizlediği için hepsi birlikte daha iyi sonuç verir.\"\nUmut: \"Bu ürünler karıştırılırsa zehirli gazlar oluşur; video çok tehlikeli bir şey öneriyor.\"",
[("Hangi öğrencinin görüşü doğrudur? Bilimsel gerekçesiyle açıklayınız.","Umut'un görüşü doğrudur. Çamaşır suyu asidik kireç çözücüyle karışınca klor gazı, amonyaklı temizleyiciyle karışınca da zehirli gazlar açığa çıkar; bu gazlar solunum yollarına ciddi zarar verir.",3,
  "Umut'u seçip yalnız \"karıştırmak tehlikelidir\" diyen, gazın oluşumunu belirtmeyen cevap 1 puan; çamaşır suyunun en az bir ürünle karışımından zehirli gaz çıktığını belirten cevap 2 puan."),
 ("Banyoda hem kireç hem küf lekesi varsa iki ürün güvenli biçimde nasıl kullanılmalıdır? Adımlarıyla yazınız.","Önce ürünlerden biri (örneğin kireç çözücü) tek başına, havalandırma ve eldivenle kullanılır; yüzey ve kova bol suyla iyice durulanır; ortam havalandırıldıktan sonra öteki ürün (çamaşır suyu) ayrı olarak kullanılır.",3,
  "Ürünlerin ayrı ayrı kullanılacağını yazıp aradaki durulamayı ya da havalandırmayı belirtmeyen cevap 2 puan; yalnız \"karıştırmadan kullanılır\" diyen cevap 1 puan."),
 ("Videoyu izleyen birine yazacağınız bir cümlelik uyarı yorumu yazınız.","Örnek: \"Temizlik ürünlerini asla karıştırmayın; karışımdan çıkan gaz zehirlenmeye yol açar.\"",1,
  "Bu madde tam puan ya da sıfır puanla değerlendirilir; karıştırmama uyarısını ve nedenini birlikte içermeyen cümle puan almaz.")])
# O8 — çözüm tasarlatan
def _dolap():
    def f(ax):
        ax.set_xlim(-1.2,9.4); ax.set_ylim(-.3,22.5); ax.axis("off")
        ax.add_patch(Rectangle((0,0),5,21,fc="#efebe9",ec="#5d4037",lw=1.6))
        for r,(h,ad) in enumerate(((3,"1. raf"),(7,"2. raf"),(11,"3. raf"),(15,"4. raf"),(19,"5. raf"))):
            ax.plot([0,5],[h,h],c="#5d4037",lw=2); ax.text(2.5,h+.5,ad,ha="center",fontsize=9,zorder=5,bbox=dict(fc="#efebe9",ec="none",pad=1))
            ax.text(-.2,h,f"{h*10} cm",ha="right",va="center",fontsize=8.8)
        ax.add_patch(Rectangle((0,15),5,6,fc="none",ec="#2e7d32",lw=1.4,ls="--")); ax.text(5.15,20.4,"kilitli\nkapaklı bölüm",fontsize=8.8,color="#2e7d32",va="top")
        ax.plot([-1.1,9.3],[12,12],ls="--",c="#c62828",lw=1.2); ax.text(9.3,12.25,"4 yaşındaki çocuğun\nuzanabildiği en yüksek nokta (120 cm)",ha="right",va="bottom",fontsize=8.6,color="#c62828")
        x0=7.2; ax.add_patch(Ellipse((x0,9.85),.75,1.4,fc="#ffe0b2",ec="#555")); ax.plot([x0,x0],[9.15,4.5],c="#555",lw=3)
        ax.plot([x0,x0-.9],[4.5,0],c="#555",lw=3); ax.plot([x0,x0+.9],[4.5,0],c="#555",lw=3); ax.plot([x0,x0+.5,x0+.65],[8.4,8.9,12],c="#555",lw=3); ax.plot([x0,x0-.8],[8.4,6.4],c="#555",lw=3)
    return (f,(4.6,4.2))
CIZ["P43"]=_dolap()
o("cozum_tasarimi","orta",
"Kerem'in ailesi yeni aldığı beş raflı dolabı mutfağın köşesine yerleştiriyor. Dolaba konacak eşyalar şunlardır: çamaşır suyu, lavabo açıcı, bulaşık deterjanı, makarna ve bakliyat, kahvaltılık kavanozları. Evde 4 yaşında bir çocuk vardır.",
[("Çamaşır suyu ile lavabo açıcıyı dolabın hangi rafına ya da raflarına koymak en güvenlidir? Çizimdeki bilgileri kullanarak gerekçelendiriniz.","4. ve 5. raflar. Bu raflar 150 ve 190 cm yüksekliktedir; çocuğun uzanabildiği 120 cm'nin üstünde kalır ve kilitli kapaklı bölümün içindedir.",3,
  "Doğru rafı seçip yalnız yükseklik ya da yalnız kilit gerekçesini veren cevap 2 puan; 3. rafı (110 cm) seçip yüksekliği gerekçe gösteren cevap 1 puan."),
 ("Yiyecekleri temizlik ürünleriyle aynı rafa koymak neden doğru değildir? İki neden yazınız.","Ürün dökülür ya da sızarsa yiyeceklere bulaşabilir; yiyecek almak isteyen kişi yanlışlıkla temizlik ürününü alabilir; buhar yiyeceklere sinebilir.",2,
  "Tek neden yazan cevap 1 puan."),
 ("Ürünleri rafa koyarken uyulması gereken iki kuralı daha yazınız.","Ürünler kendi orijinal kaplarında ve etiketleriyle saklanmalı; kapakları sıkıca kapatılmalı; asidik ve bazik ürünler yan yana, devrilip karışabilecek biçimde konmamalıdır. (Herhangi ikisi)",2,
  "Tek kural yazan cevap 1 puan.")],"P43")
# O9
CIZ["P44"]=tabw(["Ürün","pH","Ambalajdaki not"],[["Kireç çözücü","2","Mermer ve doğal taşta kullanmayınız."],["Nötr yüzey temizleyici","7","Tüm yüzeylerde kullanılabilir."],
  ["Çamaşır suyu","12","Asitli ürünlerle karıştırmayınız."],["Lavabo açıcı","14","Yalnız gider için; eldiven ve gözlük takınız."]],gen=(6,2.4),gw=[1.5,.5,3],wr=[13,4,40])
o("karar_tercih","orta",
"Bir otelin kat görevlisi Ferhat Bey'in gün içinde yapacağı üç iş vardır: mermer resepsiyon tezgâhındaki çay lekesini silmek, banyo musluklarındaki kireci çıkarmak ve tıkanan bir gideri açmak. Elindeki ürünlerin bilgileri tablodadır.",
[("Her iş için tablodan hangi ürünün kullanılması uygundur? Mermer tezgâh için yaptığınız seçimi gerekçelendiriniz.","Mermer tezgâh: nötr yüzey temizleyici; musluk kireci: kireç çözücü; tıkalı gider: lavabo açıcı. Kireç çözücü asidik olduğu için mermeri aşındırır; nötr temizleyici (pH 7) mermere zarar vermez.",3,
  "Üç eşleştirmeyi doğru yapıp mermer gerekçesini yazmayan cevap 2 puan; iki eşleştirmeyi doğru yapan cevap 1 puan."),
 ("Ferhat Bey kireç çözücü ile lavabo açıcıyı kullanırken hangi koruyucu donanımları kullanmalıdır? Tablodaki pH değerleriyle ilişkilendiriniz.","Lastik eldiven ve koruyucu gözlük (ayrıca havalandırma). Kireç çözücünün pH'ı 2, lavabo açıcınınki 14'tür; pH 7'den bu kadar uzak olan kuvvetli asit ve bazlar cildi ve gözü aşındırır.",2,
  "Donanımları doğru yazıp pH ile ilişkilendirmeyen cevap 1 puan."),
 ("Ferhat Bey, musluklardaki kireci çıkardıktan hemen sonra aynı lavaboyu çamaşır suyuyla dezenfekte etmek istiyor. Ne yapmalıdır?","Lavaboyu ve musluğu bol suyla iyice durulamalı, ortamı havalandırmalı, ardından çamaşır suyunu tek başına kullanmalıdır; yüzeyde kalan kireç çözücü çamaşır suyuyla karışırsa zehirli gaz oluşur.",2,
  "Durulamayı yazıp nedenini (zehirli gaz oluşabilmesi) açıklamayan cevap 1 puan.")],"P44")
# O10
CIZ["P45"]=ciftG(["Ürünleri\nkarıştırmama","Etiket\nokuma","Göze sıçrayınca\nne yapılır?","Yutunca\nne yapılır?"],[35,48,30,22],[88,90,84,41],"Eğitimden önce","Eğitimden sonra","Doğru cevap oranı (%)",gen=(5.8,3.2),birim="")
o("veri_yorumlama","zor",
"Bir ortaokulda \"Güvenli Temizlik Haftası\" öncesinde ve sonrasında öğrencilere dört konuda soru soruluyor. Her konudaki doğru cevap oranları grafikte gösterilmiştir.",
[("Eğitimden sonra doğru cevap oranı hangi konuda en çok artmıştır? Artış miktarıyla birlikte yazınız.","Ürünleri karıştırmama konusunda; oran %35'ten %88'e çıkmış, 53 puanlık artış olmuştur.",2,
  "Konuyu doğru belirleyip artışı yanlış hesaplayan cevap 1 puan."),
 ("Okul yönetimi gelecek yıl yalnız bir konuya ek etkinlik yapacaktır. Grafiğe göre hangi konu seçilmelidir? Gerekçesiyle yazınız.","\"Yutunca ne yapılır?\" konusu seçilmelidir; eğitimden sonra bile doğru cevap oranı %41'de kalmıştır, öğrencilerin yarısından fazlası hâlâ yanlış bilmektedir.",3,
  "Konuyu doğru seçip gerekçede grafikteki değeri kullanmayan cevap 2 puan; konuyu yalnız \"en düşük\" diye gerekçelendiren ama değeri yanlış okuyan cevap 1 puan."),
 ("Bu konuda öğrencilerin en sık yaptığı yanlışlardan biri \"kusturmak\"tır. Aşındırıcı bir ürün yutulduğunda kusturmanın neden yanlış olduğunu ve doğru davranışı yazınız.","Kusturulursa aşındırıcı ürün yemek borusundan ve ağızdan geri geçerken dokuları ikinci kez yakar. Doğru davranış ürünün kutusunu alıp 114 Ulusal Zehir Danışma Merkezi'ni aramak ve uzmanın yönlendirmesine uymaktır.",2,
  "Kusturmanın neden yanlış olduğunu açıklayıp doğru davranışı yazmayan ya da yalnız doğru davranışı yazan cevap 1 puan.")],"P45")
# O11 — deney tasarlatan
GEM["P46"]=("""One panel: materials for a classroom model experiment laid out on a white table, seen from slightly above, clearly separated. Two identical closed cardboard shoeboxes with lids; a pair of scissors; a small battery-powered handheld fan; a few white cotton balls in a small dish; a small brown glass dropper bottle (lemon essence); a digital stopwatch; a roll of transparent tape. No people, no text, no numbers, no readable labels.""",[])
o("deney_tasarimi","zor",
"Fen kulübündeki Hasan ile İrem, temizlikten sonra odayı havalandırmanın kokunun kaybolma süresine etkisini bir modelle araştırmak istiyor. Danışman öğretmenleri onlara yalnız fotoğraftaki malzemeleri veriyor ve gerçek temizlik ürünü kullanmalarına izin vermiyor.",
[("Malzemeleri kullanarak kuracakları iki düzeneği açıklayınız. Ayakkabı kutuları, pamuk ve makas neyi temsil edecektir?","Kutulardan biri tamamen kapalı bırakılır; ötekinin karşılıklı iki yan yüzüne makasla pencere ve kapı yerine delikler açılır (isteğe bağlı olarak deliklerden birinin önüne fan konur). Kutular odayı, limon esansı damlatılmış pamuk temizlik ürününü ve buharını, açılan delikler pencere ve kapıyı temsil eder.",3,
  "İki düzeneği doğru kurup temsil ilişkilerinden yalnız birini yazmayan cevap 2 puan; yalnız bir kutuya delik açılacağını yazıp modeli açıklamayan cevap 1 puan."),
 ("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: kutunun havalandırılıp havalandırılmaması (delik/fan). Bağımlı: kutu açıldığında kokunun artık hissedilmediği süre. Kontrol: kutuların büyüklüğü, damlatılan esans miktarı, pamuğun yeri, bekleme süresi ve ortam sıcaklığı.",3,
  "Bağımsız ve bağımlı değişkeni doğru yazıp tek kontrol değişkeni yazan cevap 2 puan; yalnız bağımsız değişkeni doğru yazan cevap 1 puan."),
 ("Danışman öğretmen gerçek temizlik ürünü kullanılmasına neden izin vermemiştir?","Gerçek temizlik ürünlerinin buharı göz ve solunum yollarını tahriş eder; deneyde kokuyu sık sık koklamak gerekeceği için öğrenciler zararlı buharı solumuş olur. Limon esansı aynı amaçla kullanılabilen zararsız bir kokudur.",1,
  "Bu madde tam puan ya da sıfır puanla değerlendirilir; buharın zararlı olduğu ve koklamanın gerektiği birlikte belirtilmelidir.")],"P46")
# O12
GEM["P47"]=("""Four standard hazard warning pictograms side by side, each a white diamond (square rotated 45 degrees) with a thick red border, equal size, flat vector. Pictogram 1 (environmental hazard): a dead fish lying on its back and a dead leafless tree. Pictogram 2 (corrosive): two test tubes pouring drops onto a metal bar and onto a human hand, both visibly eaten away. Pictogram 3 (health hazard, irritant): a single large black exclamation mark. Pictogram 4 (acute toxicity): a black skull with crossed bones. Black symbols only. No text, no numbers.""",["1","2","3","4"])
o("simge_yorumlama","kolay",
"Bir market zincirinin çalışanlara verdiği eğitim kitapçığında, temizlik ürünlerinin ambalajlarında sık görülen dört uyarı simgesi numaralandırılarak verilmiştir.",
[("Lavabo açıcı ambalajında hangi numaralı simgenin bulunması beklenir? Simgenin anlamını açıklayınız.","2 numaralı simge. Aşındırıcı ürün anlamına gelir; ürün cilde, göze ve metal gibi yüzeylere değdiğinde onları aşındırır ve yanık oluşturur.",2,
  "Simgeyi doğru seçip anlamını açıklamayan ya da anlamı doğru açıklayıp yanlış simge seçen cevap 1 puan."),
 ("1 numaralı simgeyi taşıyan bir ürün kullanıldıktan sonra artan kısmı lavaboya dökülebilir mi? Simgenin anlamıyla açıklayınız.","Dökülmemelidir. 1 numaralı simge ürünün çevreye, özellikle sudaki canlılara zararlı olduğunu gösterir; büyük miktarda ürün kanalizasyonla akarsu ve denizlere ulaşıp canlılara zarar verir. Ürün yalnız etiketteki miktarda kullanılmalıdır.",3,
  "\"Dökülmemeli\" deyip simgeyi doğru yorumlayan ama sudaki canlılarla ilişki kurmayan cevap 2 puan; yalnız \"dökülmemeli\" diyen cevap 1 puan."),
 ("3 numaralı simgeyi taşıyan bir ürünü kullanırken alınması gereken iki önlemi yazınız.","Simge ürünün tahriş edici, zararlı olduğunu gösterir. Önlemler: eldiven takmak, ortamı havalandırmak, buharını solumamak, göz ve ciltle temasından kaçınmak. (Herhangi ikisi)",2,
  "Tek önlem yazan cevap 1 puan.")],"P47")
# O13
o("varsayim","orta",
"Bir temizlik ürünü üreticisi, maliyeti düşürmek için çamaşır suyu şişelerinin çocuk kilitli kapağını normal vidalı kapakla değiştirmeyi ve şişelerin üzerindeki uyarı simgelerini kaldırmayı düşünüyor. Firmanın güvenlik uzmanı Okan Bey bu karara karşı çıkıyor.",
[("Çocuk kilitli kapak kaldırılsaydı hangi kaza türü artardı? Kapağın bu kazayı nasıl önlediğini açıklayınız.","Küçük çocukların ürünü açıp yutması (zehirlenme) artardı. Çocuk kilitli kapak, bastırıp aynı anda çevirme gibi iki hareket gerektirdiği için küçük çocukların açmasını zorlaştırır.",3,
  "Kaza türünü doğru yazıp kapağın çalışma biçimini açıklamayan cevap 2 puan; yalnız \"çocuklar açar\" diyen cevap 1 puan."),
 ("Uyarı simgeleri kaldırılsaydı ürünü kullanan yetişkinler için hangi tehlike oluşurdu? Bir örnekle açıklayınız.","Kullanıcı ürünün tehlike türünü (aşındırıcı, zehirli, çevreye zararlı) bilemez ve gerekli önlemi almaz. Örneğin aşındırıcı olduğunu bilmeyen kişi eldivensiz çalışıp elini yakabilir ya da ürünü başka bir ürünle karıştırabilir.",2,
  "Genel bir tehlike yazıp örnek vermeyen cevap 1 puan."),
 ("Okan Bey'in yönetime sunacağı, maliyeti artırmadan güvenliği koruyan bir öneri yazınız.","Örnek: Kapak ve simgeler korunup ambalaj inceltilerek ya da daha büyük boy şişe üretilerek maliyet düşürülebilir; çocuk kilitli kapak kaldırılmaz. (Güvenlik önlemlerini koruyan her makul öneri kabul edilir.)",2,
  "Öneri güvenlik önlemlerinden birini kaldırıyorsa puan verilmez; güvenliği koruyan ama maliyete değinmeyen öneri 1 puan.")])
# O14 — çözüm tasarlatan
GEM["P48"]=("""One panel, a small school cleaning-supply room, straight front view. Several problems are visible: (a) cleaning bottles stand on a low open shelf at the height of a 10-year-old child, right next to the open door to a school corridor where a student walks by; (b) on the same low shelf, next to the bottles, there are two students' plastic drinking-water bottles; (c) a mop bucket in the middle of the floor has a white bleach bottle and a blue descaler bottle both lying open beside it, a pale haze rising from the bucket; (d) the room has no window and the wall ventilation grille is covered with a cardboard sheet; (e) a pair of rubber gloves lies dropped on the floor. No people inside the room except the passing student in the corridor. No text, no numbers, no labels.""",[])
o("cozum_tasarimi","zor",
"Okul müdür yardımcısı Kemal Bey, okulun temizlik malzemesi odasını denetlerken bu fotoğrafı çekiyor. Okulun sağlık kulübünden odanın düzenlenmesi için bir plan hazırlamasını istiyor.",
[("Fotoğraftaki dört güvenlik sorununu yazınız.","Temizlik ürünleri koridora açılan kapının yanında, çocukların ulaşabileceği alçak ve açık raftadır; öğrencilerin su şişeleri temizlik ürünleriyle aynı raftadır; çamaşır suyu ile kireç çözücü kovanın yanında açık bırakılmış, kovadan buhar yükselmektedir (karıştırılmış olabilir); odanın penceresi yoktur ve havalandırma ızgarası kapatılmıştır; eldivenler yere atılmıştır.",4,
  "Üç sorunu doğru yazan cevap 3 puan, iki sorunu yazan 2 puan, bir sorunu yazan 1 puan; sorunları gerekçelendirmesi beklenmez."),
 ("Odanın güvenli hâle getirilmesi için dört adımlık bir düzenleme planı hazırlayınız.","Örnek plan: 1) Kovadaki karışımı boşaltıp kovayı durula, şişelerin kapağını kapat. 2) Ürünleri kendi kaplarında, kilitli ve yüksek bir dolaba yerleştir; oda kapısını kilitli tut. 3) Öğrenci su şişelerini ve yiyecekleri odadan çıkar. 4) Havalandırma ızgarasını aç, eldiven ve gözlüğü dolabın yanında askıda tut. (Sorunlara yönelik her uygun adım kabul edilir.)",4,
  "Fotoğraftaki sorunlara karşılık gelen dört uygun adım 4 puandır; adımlardan biri yeni bir tehlike oluşturuyorsa (örneğin ürünleri karıştırmak) o adım puan almaz; üç uygun adım 3, iki uygun adım 2, bir uygun adım 1 puan alır."),
 ("Kapının üzerine asılacak kısa bir uyarı yazısı öneriniz.","Örnek: \"Temizlik ürünleri deposu — Görevli dışında girilmez. Ürünleri karıştırmayın, eldiven takın.\"",1,
  "Bu madde tam puan ya da sıfır puanla değerlendirilir; yazı en az bir güvenlik kuralı içermelidir.")],"P48")
# O15
CIZ["P49"]=kartlar([("1","Kireç çözücüyü sirkeyle karıştır, kireci iki kat hızlı çözer."),("2","Çamaşır suyunu her zaman soğuk suyla seyrelt."),
                     ("3","Lavabo açıcı dökerken gidere iyice yaklaş ki işe yarayıp yaramadığını gör."),("4","Ürünü küçük bir şişeye aktarıp çantanda taşı, her yerde kullan.")],sut=2,gen=(6.2,2.6),w=26,renk="#fce4ec",
                    baslik="\"Pratik temizlik ipuçları\" paylaşımı")
o("hata_bulma","orta",
"Ahu, bir sosyal medya hesabında paylaşılan dört temizlik ipucunu ekran görüntüsü olarak alıp fen öğretmenine soruyor.",
[("İpuçlarından hangisi güvenli ve doğrudur? Nedenini açıklayınız.","2 numaralı ipucu doğrudur. Çamaşır suyu sıcak suyla seyreltilirse havaya daha çok buhar yayılır; soğuk suyla seyreltmek solunan buharı azaltır.",2,
  "Doğru ipucunu seçip nedenini açıklamayan cevap 1 puan."),
 ("3 ve 4 numaralı ipuçlarındaki tehlikeleri yazınız ve her birini güvenli hâle getirecek biçimde düzeltiniz.","3: Yüz gidere yaklaşırsa sıçrayan aşındırıcı ürün göze ve yüze gelir; düzeltme: \"Lavabo açıcıyı dökerken yüzünü uzak tut, eldiven ve gözlük tak.\" 4: Ürün başka kaba aktarılınca etiketsiz kalır ve başka bir şey sanılabilir; düzeltme: \"Ürünü yalnız kendi kabında kullan ve sakla.\"",4,
  "Her ipucu için tehlike ve düzeltmenin ikisini de doğru yazan cevap o ipucu için 2 puan alır; yalnız tehlikeyi ya da yalnız düzeltmeyi yazan cevap o ipucu için 1 puan alır."),
 ("1 numaralı ipucu kireç çözücünün zehirli gaz oluşturmasına yol açmasa da neden önerilmez?","İki asidik ürünü karıştırmak gereksizdir ve ürünlerin etkisi etiketteki gibi denetlenemez; karışım beklenmedik tepkimeler, sıçrama ve daha güçlü buhar oluşturabilir. Kural, temizlik ürünlerinin hiçbir ürünle karıştırılmamasıdır.",1,
  "Bu madde tam puan ya da sıfır puanla değerlendirilir; \"ürünler hiçbir ürünle karıştırılmaz\" kuralını gerekçesiyle veren cevap tam puan alır.")],"P49")

# ---- çözümlerdeki seçenek harflerini kurucunun dağıttığı son harflere çevir (kur2.py harfler() ile aynı tohum)
def _harf_duzelt():
    import random as _rnd, re as _rx
    L="ABCD"
    def _harfler(n, seed, sabit):
        r=_rnd.Random(seed)
        while True:
            h=list("ABCD"*(n//4+1))[:n]
            for v in sabit.values(): h.remove(v)
            r.shuffle(h)
            for i in sorted(sabit): h.insert(i, sabit[i])
            if all(not (h[i]==h[i-1]==h[i-2]) for i in range(2,n)): return h
    H=_harfler(len(T),KOD,{i:L[x["s"].index(x["dogru"])] for i,x in enumerate(T) if x.get("sira")})
    for x,h in zip(T,H):
        if x.get("sira"): continue
        s=x["s"]; sec=[None]*4; sec[L.index(h)]=s[0]; kal=iter(s[1:])
        for j in range(4):
            if sec[j] is None: sec[j]=next(kal)
        m={L[s.index(t)]:L[j] for j,t in enumerate(sec)}
        x["coz"]=_rx.sub(r"\b([A-D])\b(?=(?: ve [A-D])? (?:seçene|plan))",lambda g:m[g.group(1)],x["coz"])
_harf_duzelt()
