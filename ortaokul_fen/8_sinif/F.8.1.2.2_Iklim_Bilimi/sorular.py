KOD="F.8.1.2.2"; AD="İklim biliminin (klimatoloji) bir bilim dalı olduğunu ve bu alanda çalışan uzmanlara iklim bilimci (klimatolog) adı verildiğini söyler."
from ciz import *
import math, textwrap
from matplotlib.patches import Polygon, Rectangle, Circle, Ellipse, FancyBboxPatch

# ---------------------------------------------------------------- bu kazanıma özgü çizim yardımcıları
AYLAR=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]
def _ok(ax,a,b,c="#333",lw=1.6,rad=0): ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=lw,color=c,connectionstyle=f"arc3,rad={rad}"))
def kartlar(kart,sutun=3,gen=(6,2.6),gen_k=2.0,yuk=1.0,fs=8.6,sar=24,renk="#e3f2fd",kenar="#1565c0"):
    """kart: [(etiket, metin)]"""
    def f(ax):
        n=len(kart); sat=math.ceil(n/sutun)
        for i,(e,t) in enumerate(kart):
            r,c=divmod(i,sutun); x=c*(gen_k+.25); y=-(r*(yuk+.3))
            ax.add_patch(FancyBboxPatch((x,y-yuk),gen_k,yuk,boxstyle="round,pad=.03",fc=renk,ec=kenar,lw=1.2))
            ax.text(x+.02,y+.02,e,fontsize=9.5,weight="bold",ha="center",va="center",bbox=dict(boxstyle="circle,pad=.18",fc="#fff9c4",ec="#555"),zorder=4)
            ax.text(x+gen_k/2+.05,y-yuk/2,textwrap.fill(t,sar),ha="center",va="center",fontsize=fs)
        ax.set_xlim(-.25,sutun*(gen_k+.25)); ax.set_ylim(-(sat*(yuk+.3)),.25); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def agac(ifade):
    def kutu(ax,x,y,t): ax.text(x,y,textwrap.fill(t,18),ha="center",va="center",fontsize=8.3,bbox=dict(boxstyle="round,pad=.35",fc="#e3f2fd",ec="#1565c0",lw=1.2),zorder=3)
    def f(ax):
        ax.set_xlim(-.4,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.3,5.0,8.7]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                kutu(ax,X[lv],y,ifade[k]); k+=1
                hed=[(X[lv+1]-1.3,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for nn,((tx,ty),e) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.3,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if e=="D" else -.2),e,ha="center",va="center",fontsize=9,weight="bold",color="#2e7d32" if e=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+nn+1),ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.7,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6,4.6))
def vir(c):
    import matplotlib.ticker as mt
    fn,gen=c
    def f(ax): fn(ax); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)
def halka_kesit(gen_list,isaret=None,gen=(3.8,3.4),tohum=4):
    """gen_list: içten dışa halka genişlikleri; isaret: {dıştan sıra (1=en dış): etiket}"""
    def f(ax):
        t=np.linspace(0,2*np.pi,360); bz=lambda r: r*(1+.04*np.sin(2*t+.6))
        r_list=np.cumsum(gen_list); R=r_list[-1]; n=len(r_list)
        ax.fill(bz(R+.3)*np.cos(t),bz(R+.3)*np.sin(t),fc="#6d4c41",ec="#3e2723",lw=1.2)
        for i in range(n-1,-1,-1):
            ax.fill(bz(r_list[i])*np.cos(t),bz(r_list[i])*np.sin(t),fc="#ffe0b2" if i%2==0 else "#ffd59a",ec="#6d4c41",lw=1.8)
        ax.add_patch(Circle((0,0),.06,fc="#6d4c41",ec="none"))
        hed=[(R+1.0,-R*.55),(R+1.0,-R*.95),(R+1.0,-R*.15)]
        for k,(sira,et) in enumerate(sorted((isaret or {}).items())):
            i=n-sira; r_in=r_list[i-1] if i>0 else 0; r_mid=(r_in+r_list[i])/2
            aci=np.radians(-20-12*k); fac=1+.04*np.sin(2*aci+.6)
            px,py=r_mid*fac*np.cos(aci),r_mid*fac*np.sin(aci)
            ax.plot(px,py,"o",ms=3.5,c="#b71c1c",zorder=5)
            ax.annotate(et,(px,py),hed[k],fontsize=12,weight="bold",color="#b71c1c",va="center",arrowprops=dict(arrowstyle="-",lw=1.1,color="#b71c1c"))
        ax.text(0,R+.55,"Kabuk",ha="center",fontsize=9,color="#3e2723")
        ax.set_xlim(-R-.5,R+1.6); ax.set_ylim(-R-.6,R+.9); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
q("kavram_tanima","bağlam","kolay",
"Bir bilim insanı, Akdeniz kıyısındaki şehirlerin son 70 yıllık sıcaklık ve yağış kayıtlarını inceliyor; bu kayıtları geçmiş yüzyıllara ait doğal kanıtlarla karşılaştırarak bölgenin ikliminin nasıl değiştiğini araştırıyor.\n\n**Bu bilim insanının çalıştığı bilim dalı ve mesleğinin adı hangi seçenekte doğru verilmiştir?**",
["İklim bilimi (klimatoloji), iklim bilimci (klimatolog)","Hava bilimi (meteoroloji), hava bilimci (meteorolog)","Yer bilimi (jeoloji), yer bilimci (jeolog)","Gök bilimi (astronomi), gök bilimci (astronom)"],
[None,"Meteorolog kısa süreli hava olaylarını inceler ve yakın günler için tahmin yapar; 70 yıllık iklim değişimi iklim bilimcinin çalışma alanıdır.",
 "Jeolog yer kabuğunu, kayaçları ve yer şekillerini inceler; uzun yıllık sıcaklık ve yağış kayıtları onun temel konusu değildir.",
 "Astronom gök cisimlerini inceler; bir bölgenin iklimini araştırmaz."],
"Uzun yıllar boyunca görülen hava olaylarının ortalamalarını ve bu ortalamalardaki değişimleri inceleyen bilim dalı iklim bilimidir (klimatoloji). Bu alanda çalışan uzmana iklim bilimci (klimatolog) denir. Meteorolog ise kısa süreli hava olaylarıyla ilgilenir.",kurgu="KG3")
# 2
GEM["P01"]=("""Four panels in a row, each showing a different scientific activity outdoors, natural colours, realistic. Panel 1: scientists in red polar suits on a vast white ice sheet pulling a long cylindrical ice core (clear ice with faint horizontal layers) out of a drilling rig. Panel 2: a researcher in a forest holding a freshly cut round tree trunk cross-section showing many clear concentric growth rings. Panel 3: a yellow ocean buoy with small instruments and a solar panel floating on a blue sea. Panel 4: two people on a grassy field releasing a large white weather balloon with a small instrument box hanging below. No text, no numbers.""",["1","2","3","4"])
q("esleştirme","görselli","orta",
"Bir bilim dergisi, iklim araştırmalarında kullanılan dört çalışmanın fotoğrafını yayımlıyor. Dergi, \"Yüz binlerce yıl önceki iklim koşullarını öğrenmemizi sağlayan çalışma hangisi?\" diye soruyor.\n\n**Derginin sorusunun cevabı olan çalışma hangi fotoğrafta gösterilmiştir?**",
["1","2","3","4"],
[None,"Ağaç halkaları yıl yıl bilgi verir ama en yaşlı ağaçlarla bile yalnız birkaç bin yıl geriye gidilebilir.",
 "Deniz şamandırası günümüzdeki deniz suyu ve hava ölçümlerini yapar; geçmiş binlerce yıl hakkında bilgi vermez.",
 "Hava balonu atmosferin bugünkü durumunu ölçer; geçmiş iklim hakkında kayıt taşımaz."],
"1 numaralı fotoğrafta kutup buzulundan çıkarılan buz karotu görülmektedir. Buzul katmanları yüz binlerce yıl boyunca biriktiği ve içlerinde o dönemin havası kabarcıklar hâlinde saklandığı için buz karotları çok eski iklim koşulları hakkında bilgi verir. Ağaç halkaları ise ancak birkaç bin yıl geriye gider.","P01",sira=True,dogru="1")
# 3
def _p02(ax):
    y=list(range(2012,2024)); v=[2.4,2.1,2.6,1.9,2.2,1.7,0.8,2.0,2.3,1.4,2.5,2.2]
    ax.bar([str(i) for i in y],v,color="#bcaaa4",ec="#5d4037",width=.65)
    for i,x in enumerate(v): ax.text(i,x+.05,f"{x:g}".replace(".",","),ha="center",fontsize=8)
    ax.set_ylabel("Halka genişliği (mm)"); ax.set_xlabel("Halkanın oluştuğu yıl"); ax.set_ylim(0,3); ax.tick_params(axis="x",labelrotation=45,labelsize=8.5)
    ax.spines[["top","right"]].set_visible(False)
CIZ["P02"]=vir((_p02,(5.2,2.8)))
q("grafik_yorumlama","grafikli","kolay",
"Konya Ovası'nın kenarındaki bir ormanda çalışan iklim bilimci, yaşlı bir karaçam ağacından aldığı örnekteki halkaların genişliğini ölçüyor. Bu bölgede halka genişliğini en çok o yılın yağış miktarı belirler; yağış azaldıkça halka incelir.\n\n**İklim bilimcinin grafiğine göre en kurak geçen yıl hangisidir?**",
["2018","2021","2015","2022"],
[None,"2021'de halka incelmiştir (1,4 mm) ama 2018'deki halkadan (0,8 mm) daha geniştir.",
 "2015'te halka 1,9 mm'dir; ortalamanın biraz altında olsa da en ince halka değildir.",
 "2022'deki halka 2,5 mm ile en geniş halkalardan biridir; bu yıl yağışlı geçmiştir."],
"Bu bölgede yağış azaldıkça halka inceldiği için en kurak yıl, halkanın en ince olduğu yıldır. Grafikte en ince halka 0,8 mm ile 2018 yılına aittir. İklim bilimciler bu yöntemle ölçüm aletlerinin olmadığı yüzyıllar için de kurak ve yağışlı yılları belirleyebilir.","P02")
# 4
CIZ["P03"]=halka_kesit([.6,.55,.5,.45,.42,.15,.4,.4,.38],isaret={4:"K"})
q("cizim_yorumlama","görselli","orta",
"2024 yılının sonbaharında kesilen bir ağacın gövde kesiti bir müzede sergileniyor. Ağacın her yıl bir halka oluşturduğu ve en dıştaki tam halkanın 2024 yılına ait olduğu biliniyor. Kesitteki K halkası diğerlerinden belirgin biçimde incedir.\n\n**Kesitteki K halkası hangi yılda oluşmuştur?**",
["2021","2020","2022","2019"],
[None,"Kabuk bir halka gibi sayılırsa K halkası bir yıl daha eski bulunur; kabuk yıllık halka değildir.",
 "En dıştaki halka 2024 olarak sayılmadan başlanırsa bir yıl eksik sayılır.",
 "Sayıma en içteki halkaya 2024 diyerek başlar; K içten 6. halka olduğu için 2024 − 5 = 2019 bulur. En yeni halka ise en dıştadır."],
"Halkalar içten dışa doğru her yıl bir tane oluşur; en dıştaki tam halka 2024'e aittir. Dıştan içe doğru sayıldığında 1. halka 2024, 2. halka 2023, 3. halka 2022, 4. halka 2021'dir. K halkası dıştan 4. halka olduğu için 2021'de oluşmuştur; incelmesi o yılın kurak geçtiğini düşündürür.","P03",sira=True,dogru="2021",kurgu="KG6",islev="Öğrenci K halkasının dıştan kaçıncı halka olduğu bilgisini yalnız görselden alır.")
# 5
q("neden_sonuc","bağlam","kolay",
"Dünya Meteoroloji Örgütü, ülkelerin iklim bilgilerini hazırlarken en az 30 yıllık ölçümlerin ortalamasını kullanmalarını önermektedir. Türkiye'de de şu anda 1991-2020 dönemine ait ortalamalar kullanılmaktadır.\n\n**İklim bilimcilerin en az 30 yıllık verilerle çalışmasının nedeni aşağıdakilerden hangisidir?**",
["Tek tek yıllardaki olağan dışı sıcak, soğuk ya da yağışlı dönemlerin ortalamayı yanıltmasını önlemek","Hava tahmini yapan bilgisayarların yalnız 30 yıllık veriyi işleyebilmesi","Meteoroloji istasyonlarının 30 yılda bir yenilenmesi","Bir yerin ikliminin her 30 yılda bir mutlaka tamamen değişmesi"],
[None,"Bilgisayarların işleyebileceği veri miktarıyla ilgili böyle bir sınır yoktur; 30 yıl kuralının nedeni bilimseldir.",
 "İstasyonların yenilenme süresi iklimin tanımını belirlemez.",
 "İklim her 30 yılda bir tamamen değişmez; 30 yıl, güvenilir bir ortalama elde etmek için seçilmiş bir süredir."],
"Bir yıl ya da birkaç yıl olağan dışı sıcak, soğuk veya yağışlı geçebilir. Uzun bir süre boyunca ortalama alındığında bu sapmaların etkisi azalır ve bölgenin gerçek iklimi ortaya çıkar. Bu yüzden iklim bilimciler en az 30 yıllık verilerle çalışır.")
# 6
def _p04(ax):
    ax.add_patch(Ellipse((-1.1,0),3.4,2.5,fc="#bbdefb",ec="#1565c0",alpha=.6,lw=1.4)); ax.add_patch(Ellipse((1.1,0),3.4,2.5,fc="#c8e6c9",ec="#2e7d32",alpha=.6,lw=1.4))
    ax.text(-1.6,1.45,"Meteorolog",ha="center",fontsize=10,weight="bold",color="#0d47a1"); ax.text(1.6,1.45,"İklim bilimci",ha="center",fontsize=10,weight="bold",color="#1b5e20")
    for x,y,t in [(-1.75,.45,"1. Günlük hava\ntahmini yapar."),(-1.75,-.5,"2. Fırtına\nuyarısı\nyayımlar."),(0,0,"3. İstasyon\nölçümlerini\nkullanır."),
                  (1.75,.45,"4. Ağaç\nhalkalarını\ninceler."),(1.75,-.5,"5. Yarınki sis\nolasılığını\nhesaplar.")]:
        ax.text(x,y,t,ha="center",va="center",fontsize=8.2)
    ax.set_xlim(-3,3); ax.set_ylim(-1.4,1.7); ax.set_aspect("equal"); ax.axis("off")
CIZ["P04"]=(_p04,(5.2,2.8))
q("hata_bulma","görselli","orta",
"Bir öğrenci, meteorolog ile iklim bilimcinin yaptığı işleri karşılaştırmak için bir Venn şeması hazırlıyor. Kesişim bölgesine iki meslekte de ortak olan işi yazıyor.\n\n**Şemada yanlış bölgeye yazılmış ifade hangisidir?**",
["5","3","1","4"],
[None,"İstasyon ölçümleri hem güncel tahminlerde hem de uzun yıllık ortalamaların hesaplanmasında kullanılır; kesişimde olması doğrudur.",
 "Günlük hava tahmini meteoroloğun işidir; doğru bölgededir.",
 "Ağaç halkalarından geçmiş iklimi araştırmak iklim bilimcinin işidir; doğru bölgededir."],
"Yarınki sis olasılığını hesaplamak, kısa süreli bir hava olayının tahminidir ve meteoroloğun işidir; bu ifade iklim bilimci bölgesine yanlış yazılmıştır. Günlük tahmin ve fırtına uyarısı meteoroloğa, ağaç halkalarını incelemek iklim bilimciye aittir. İstasyon ölçümlerini ise iki meslek de kullanır.","P04",sira=True,dogru="5")
# 7
CIZ["P72"]=tablo(["Kayıt","Ne ölçülmüş?","Hangi dönemde?"],[["K","Gölün buzla kaplı kaldığı gün sayısı","1975-2024, her kış"],["L","Göl kıyısında kış ortalama sıcaklığı","1975-2024, her kış"],["M","Göl kıyısında kış ortalama sıcaklığı","2022-2024, her kış"],["N","Gölde avlanan balık miktarı","1975-2024, her yıl"]],gen=(5.6,2.1))
q("veri_yorumlama","tablolu","orta",
"Çıldır Gölü her kış buz tutar. Göl kıyısındaki köyde büyüyen klimatolog Aras, \"Kışlar ılıdıkça gölün buzla kaplı kaldığı süre uzun dönemde kısalıyor.\" düşüncesini sınamak istiyor. Köydeki arşivde dört ayrı kayıt buluyor.\n\n**Aras'ın düşüncesini sınayabilmek için hangi iki kaydı birlikte kullanması gerekir?**",
["K ve L","K ve M","L ve N","M ve N"],
[None,"Sıcaklığın gerektiğini görür ama M'nin yalnız üç kışı kapsadığını atlar; üç kışla uzun dönemli bir değişim sınanamaz.",
 "İki uzun kaydı seçer ama N balık avını gösterir; gölün buzla kaplı kaldığı süre hakkında bilgi vermez.",
 "Hem süresi kısa olan M'yi hem de buzla ilgisi olmayan N'yi seçer; düşüncenin iki parçası da sınanamaz."],
"Düşüncede iki değişken vardır: kış sıcaklığı ve gölün buzla kaplı kaldığı süre. İkisi de uzun dönem için bilinmelidir. K buzlu gün sayısını, L kış sıcaklığını 1975-2024 arasındaki her kış için verir. M aynı sıcaklığı yalnız üç kış için, N ise konuyla ilgisi olmayan balık avını gösterir.","P72",kurgu="KG9",islev="Öğrenci kayıtların neyi ve hangi dönemi kapsadığı bilgisini yalnız görselden alır.")
# 8
q("olumsuz_kok","bağlam","kolay",
"Bir üniversitenin iklim araştırmaları merkezinde çalışan klimatologlar, öğrencilere merkezin yaptığı çalışmaları tanıtıyor.\n\n**Aşağıdakilerden hangisi bu merkezdeki klimatologların çalışma alanına girmez?**",
["Yarın sabah yağacak yağmurun başlama saatini halka duyurmak","Son 60 yılda bölgedeki ortalama sıcaklığın nasıl değiştiğini incelemek","Buz karotlarından geçmiş binlerce yılın iklimini araştırmak","Gelecek 50 yılda bölgenin yağış miktarının nasıl değişebileceğini hesaplamak"],
[None,"Uzun yıllık sıcaklık değişimini incelemek iklim biliminin temel konularındandır.",
 "Buz karotları geçmiş iklimi araştırmak için klimatologların kullandığı önemli kanıtlardır.",
 "Uzun vadeli iklim tahminleri, iklim modelleri kullanılarak klimatologlar tarafından yapılır."],
"Klimatologlar uzun yıllara ait verileri inceler; geçmiş iklimi araştırır ve gelecekteki iklim için uzun vadeli tahminler yapar. Yarın sabah yağmurun başlama saatini duyurmak ise kısa süreli bir hava tahminidir; bu iş meteorologlara aittir.")
# 9
GEM["P06"]=("""Two panels side by side showing the same mountain glacier valley from exactly the same viewpoint, natural colours, realistic. Panel 1 (an older-looking photograph with slightly faded colours, summer): a long, thick white glacier fills the valley and reaches down almost to a small rocky hill at the bottom of the picture. Panel 2 (a modern sharp photograph, summer, the same day of year): the same valley, but the glacier is much shorter and thinner, ending high up the valley; the lower valley is bare grey rock and gravel with a small meltwater lake. Same mountain peaks in both panels. No text, no numbers.""",["1980","2020"])
q("gozlem_yorumlama","görselli","kolay",
"Bir iklim bilimci, aynı dağ vadisinden aynı noktadan ve yılın aynı gününde çekilmiş iki fotoğrafı karşılaştırıyor. Birinci fotoğraf 1980'de, ikinci fotoğraf 2020'de çekilmiştir.\n\n**İki fotoğrafı inceleyen iklim bilimcinin ulaşabileceği en uygun sonuç hangisidir?**",
["Buzul 40 yılda geri çekilmiştir; nedeni uzun yıllık verilerle araştırılmalıdır.","Buzul, ikinci fotoğrafın çekildiği gün yağan yağmur yüzünden erimiştir.","İki fotoğraf farklı mevsimlerde çekildiği için karşılaştırılamaz.","Buzulun küçülmesi bölgede bir hafta boyunca süren sıcak havanın sonucudur."],
[None,"Buzulun bu kadar küçülmesi tek günlük bir hava olayıyla açıklanamaz; onlarca yıl süren bir değişimdir.",
 "Fotoğraflar yılın aynı gününde çekilmiştir; mevsim farkı yoktur.",
 "Bir haftalık sıcak hava bir buzulu yüzlerce metre kısaltmaz; değişim uzun yıllar içinde olmuştur."],
"Aynı yerden ve yılın aynı gününde çekilen fotoğraflar, buzulun 40 yılda belirgin biçimde küçüldüğünü gösterir. Bu kadar büyük bir değişim kısa süreli hava olaylarıyla değil, uzun dönemli koşullarla ilgilidir. İklim bilimci bu gözlemi bölgenin uzun yıllık sıcaklık ve kar yağışı verileriyle birlikte değerlendirir.","P06",kurgu="KG3",islev="Öğrenci buzulun iki tarihteki uzunluğu bilgisini yalnız görselden alır.")
# 10
CIZ["P07"]=kartlar([("K","Uzun yıllara ait sıcaklık ve yağış verilerini toplar."),("L","Araştırma sorusunu belirler."),("M","Verilerin ortalamalarını ve değişimlerini hesaplar."),
                    ("N","Sonuçlarını bilimsel bir makaleyle paylaşır."),("P","Bulgularını diğer araştırmaların sonuçlarıyla karşılaştırır.")],sutun=3,gen=(6,2.4),sar=20,fs=8.3)
q("surec_siralama","görselli","zor",
"Bir iklim bilimci, \"Ege kıyılarında yaz kuraklıkları son 50 yılda uzadı mı?\" sorusunu araştıracak. Araştırmanın aşamaları karışık sırada kartlara yazılmıştır.\n\n**Kartlardaki aşamaların bilimsel araştırmadaki doğru sırası aşağıdakilerden hangisidir?**",
["L, K, M, P, N","K, L, M, P, N","L, M, K, P, N","L, K, M, N, P"],
[None,"Veri toplamaya başlamadan önce hangi verinin gerektiğini belirleyen araştırma sorusu yazılmalıdır.",
 "Ortalama ve değişimler ancak veriler toplandıktan sonra hesaplanabilir.",
 "Sonuçlar paylaşılmadan önce diğer araştırmalarla karşılaştırılarak sınanmalıdır."],
"Araştırma önce soruyla başlar (L). Ardından soruya uygun uzun yıllık veriler toplanır (K), ortalamalar ve değişimler hesaplanır (M). Bulgular diğer araştırmaların sonuçlarıyla karşılaştırılır (P) ve en son bilimsel bir makaleyle paylaşılır (N).","P07")
# 11
def _p08(ax):
    y=np.arange(1950,2021); rng=np.random.default_rng(3); g=.012*(y-1950)+.00012*(y-1950)**2+rng.normal(0,.09,len(y))
    ax.plot(y,g,c="#424242",lw=1.4,label="Ölçülen")
    f=np.arange(2020,2101); b=g[-1]
    for kat,c,ad in [(.004,"#2e7d32","Düşük salım senaryosu"),(.018,"#ef6c00","Orta salım senaryosu"),(.034,"#c62828","Yüksek salım senaryosu")]:
        yy=b+kat*(f-2020)+ (.00008 if kat>.02 else 0)*(f-2020)**2 - (.00003*(f-2020)**2 if kat<.01 else 0)
        ax.plot(f,yy,c=c,lw=1.8,ls="--",label=ad)
    ax.axvline(2020,c="#9e9e9e",lw=.8,ls=":"); ax.text(2018,-.25,"Günümüz",ha="right",fontsize=8,color="#616161")
    ax.set_xlabel("Yıl"); ax.set_ylabel("1950'ye göre sıcaklık\nartışı (°C)",fontsize=8.5); ax.legend(fontsize=7.5,loc="upper left"); ax.grid(alpha=.25)
CIZ["P08"]=vir((_p08,(5.4,3.0)))
q("model_benzetme","grafikli","zor",
"İklim bilimciler süper bilgisayarlarda çalıştırdıkları iklim modelleriyle gelecekteki iklimi tahmin etmeye çalışır. Bir rapordaki grafikte 1950-2020 arasında ölçülen sıcaklık artışı ile modelin üç farklı sera gazı salımı senaryosu için 2100'e kadar hesapladığı değerler gösterilmiştir.\n\n**Grafik ve iklim modelleriyle ilgili hangi yorum doğrudur?**",
["Gelecekteki sıcaklık artışı, insanların salacağı sera gazı miktarına bağlı olarak farklı olabilir.","Model, 2100 yılındaki bir günün hava durumunu kesin olarak gösterir.","Üç senaryoda da 2100 yılına kadar sıcaklık azalacaktır.","İklim modelleri geçmişte ölçülen verilere ihtiyaç duymaz."],
[None,"İklim modelleri tek tek günlerin hava durumunu değil, uzun dönemli ortalama eğilimleri hesaplar.",
 "Üç senaryo çizgisi de günümüzdeki değerin üstünde kalır; düşük salım senaryosunda bile sıcaklık azalmaz.",
 "Grafikte modelin başlangıç noktası 1950-2020 arasında ölçülen verilerdir; modeller geçmiş verilerle kurulur ve sınanır."],
"Üç senaryo çizgisi aynı noktadan başlar ama 2100'e doğru birbirinden uzaklaşır; yüksek salım senaryosunda artış en fazla, düşük salım senaryosunda en azdır. Bu, gelecekteki iklimin insanların sera gazı salımına bağlı olduğunu gösterir. Modeller tek bir günün havasını değil, uzun dönemli eğilimi hesaplar.","P08")
# 12
q("dy_dizisi","D-Y","orta",
"Fen dersinde öğrencilerden iklim bilimiyle ilgili aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak değerlendirmeleri isteniyor.\n\n1. İklim bilimi (klimatoloji) bir bilim dalıdır.\n2. İklim bilimciler yalnız kendi ülkelerinin verilerini kullanır.\n3. Buz karotlarındaki hava kabarcıkları geçmişteki atmosfer hakkında bilgi verir.\n4. İklim bilimci, bir sonraki günün hava tahminini yapan uzmandır.\n5. İklim bilimciler iklim modellerini bilgisayarlarla çalıştırır.\n\n**İfadeleri doğru değerlendiren öğrencinin cevapları sırasıyla hangisidir?**",
["D, Y, D, Y, D","D, D, D, Y, D","D, Y, D, D, D","D, Y, Y, Y, D"],
[None,"İklim bilimciler dünyanın farklı yerlerinden gelen verileri paylaşarak çalışır; 2. ifade yanlıştır.",
 "Ertesi günün hava tahmini meteoroloğun işidir; 4. ifade yanlıştır.",
 "Buz karotlarındaki kabarcıklar buzun oluştuğu dönemin havasını saklar; 3. ifade doğrudur."],
"İklim bilimi bir bilim dalıdır (D). İklim küresel bir konu olduğu için iklim bilimciler farklı ülkelerin verilerini birlikte kullanır (Y). Buz karotlarındaki kabarcıklar geçmiş atmosferin örnekleridir (D). Ertesi günün hava tahmini meteoroloğun işidir (Y). İklim modelleri süper bilgisayarlarla çalıştırılır (D).")
# 13
CIZ["P09"]=sm_tablo(["Aday","Geçen yıl yaptığı iş","Kullandığı kayıt"],[["K","Kıyı kentleri için fırtına uyarısı yayımladı.","Son 6 saatin radar görüntüleri"],["L","Göl çevresinde yağışın yüzyıllar içindeki değişimini inceledi.","60 yıllık yağış ölçümleri ve göl tabanı çamuru"],["M","Bölgedeki depremlerin sıklığını araştırdı.","60 yıllık sarsıntı kayıtları"],["N","Havaalanı için iniş saatlerindeki sisi tahmin etti.","Bugünkü nem ve sıcaklık ölçümleri"]],[1,3.6,3.2],gen=(6.4,3.2))
T.append(dict(tip="karar_tercih",kalip="tablolu",z="zor",g="P09",kurgu="KG8",
 k="Bir araştırma enstitüsü iş ilanı veriyor: \"Bölgemizin yağış düzeninin uzun dönemde nasıl değiştiğini ortaya çıkaracak, ölçüm yapılmayan eski dönemleri de doğadaki izlerden inceleyecek bir uzman aranıyor.\" İlana dört kişi başvuruyor.\n\n**İlandaki işe en uygun aday hangisidir?**",
 s=["K",
 "L",
 "M",
 "N"],
 cel=["Fırtına uyarısı kısa süreli hava olaylarıyla ilgilidir; bu iş meteorologların görevidir.",
 None,
 "Kayıtların 60 yıllık olması yeterli görülmüştür; oysa sarsıntılar iklimin değil deprem biliminin konusudur.",
 "Sis tahmini bugünkü ölçümlerle yapılır; uzun dönemdeki yağış düzeni hakkında bilgi vermez."],
 coz="İlandaki iş uzun dönemli yağış düzenini ve ölçüm öncesi dönemleri incelemeyi gerektirir; bu, iklim bilimcinin (klimatoloğun) işidir. L adayı hem 60 yıllık yağış ölçümlerini hem de göl tabanındaki çamurda kalan izleri kullanmıştır. K ve N kısa süreli hava olaylarıyla, M ise depremlerle çalışmıştır.",
 islev="Öğrenci adayların işlerini ve kullandıkları kayıtları yalnız tablodan alır.",
 sira=True,dogru="L"))
# 14
q("onculu","öncüllü","kolay",
"Selin'in evindeki duvar takviminde \"21 Mart'ta kar yağacak.\" gibi, neye dayandığı yazılmayan sözler var. Selin, klimatolojinin bu sözlerden farklı olarak bir bilim dalı sayılmasını sağlayan özellikleri araştırıp not alıyor.\n\nI. Sonuçlarını ölçümlere ve doğal kanıtlara dayandırması\nII. Yeni kanıtlar bulunduğunda açıklamalarını gözden geçirmesi\nIII. Gelecekteki her günün havasını önceden kesin olarak bildirmesi\n\n**Selin'in notlarından hangileri klimatolojinin bir bilim dalı olduğunu gösterir?**",
["Yalnız I","I ve II","I ve III","I, II ve III"],
["Kanıta dayanmayı doğru seçer ama bilimde açıklamaların yeni kanıtla değişebildiğini bilmez; II de bilimin özelliğidir.",None,
 "Kesin konuşmayı bilimsellik sanır; hiçbir bilim dalı gelecekteki her günün havasını kesin olarak bildiremez.",
 "Üç notu da kabul eder; III klimatolojinin konusu değildir, çünkü bu bilim dalı tek tek günleri değil uzun dönemi inceler."],
"Bir çalışmayı bilim yapan, sonuçların kanıta dayanması (I) ve yeni kanıtla gözden geçirilebilmesidir (II). Klimatoloji de ölçümlerle, ağaç halkası ve buz karotu gibi kanıtlarla çalışır; yeni bulgularla açıklamalarını düzeltir. III yanlıştır: klimatoloji uzun dönemi inceler ve tek tek günlerin havasını kesin olarak bildiremez.",sira=True,dogru="I ve II",kurgu="KG8")
# 15
q("varsayim","bağlam","zor",
"Toroslardaki 600 yaşında bir sedir ağacının halkalarını inceleyen iklim bilimci, 1400'lü yıllardan bu yana yaşanan kurak dönemleri belirliyor. Bunun için önce son 80 yılda hem ağaç halkalarının hem de meteoroloji istasyonunda ölçülen yağışın birlikte değiştiğini gösteriyor.\n\n**İklim bilimcinin geçmiş yüzyıllara ait sonuçlarının güvenilir olması için yaptığı varsayım aşağıdakilerden hangisidir?**",
["Halka genişliği ile yağış arasındaki ilişki geçmiş yüzyıllarda da bugünkü gibiydi.","Ağaç her yıl aynı genişlikte halka oluşturmuştur.","Bölgede 1400'lü yıllardan beri hiç kurak yıl yaşanmamıştır.","Halkaların sayısı ağacın bulunduğu yerin yüksekliğini gösterir."],
[None,"Halkalar her yıl aynı genişlikte olsaydı kurak ve yağışlı yıllar ayırt edilemezdi; yöntem halka genişliğinin değişmesine dayanır.",
 "Araştırmanın amacı kurak dönemleri bulmaktır; kurak yıl yaşanmadığını varsaymak araştırmayla çelişir.",
 "Halka sayısı ağacın yaşını gösterir; yükseklikle ilgili bir bilgi vermez."],
"İklim bilimci, son 80 yılda halka genişliği ile ölçülen yağışın birlikte değiştiğini göstermiştir. Ölçüm olmayan yüzyıllar için bu ilişkiyi kullanabilmesi, ilişkinin geçmişte de aynı biçimde geçerli olduğunu varsaymasını gerektirir. Bu varsayım olmadan dar halkaları kurak yıl olarak yorumlayamaz.")
# 16
def _p10(ax):
    y=np.arange(1970,2021); rng=np.random.default_rng(11)
    kir=12.0+.012*(y-1970)+rng.normal(0,.18,len(y)); seh=kir+.3+np.where(y>1990,.035*(y-1990),0)+rng.normal(0,.08,len(y))
    ax.plot(y,seh,c="#c62828",lw=1.5,label="Şehir merkezindeki istasyon"); ax.plot(y,kir,c="#2e7d32",lw=1.5,label="Kırsal alandaki istasyon")
    ax.axvline(1990,c="#757575",ls=":",lw=1); ax.text(1990.5,14.7,"Şehrin hızla\nbüyümeye başladığı yıl",fontsize=7.5,color="#616161",va="top")
    ax.set_ylim(11.3,15); ax.set_xlabel("Yıl"); ax.set_ylabel("Yıllık ortalama sıcaklık (°C)",fontsize=8.5); ax.legend(fontsize=7.5,loc="lower right"); ax.grid(alpha=.25)
CIZ["P10"]=vir((_p10,(5.4,3.0)))
q("hipotez_sinama","grafikli","zor",
"Şehirleşmenin etkilerini araştıran bir klimatolog, \"Şehirleşme, şehir merkezindeki hava sıcaklığını çevresindeki kırsal alana göre artırır.\" hipotezini sınamak istiyor. Bunun için birbirine 25 km uzaklıktaki iki istasyonun 1970-2020 arasındaki yıllık ortalama sıcaklıklarını karşılaştırıyor.\n\n**İki istasyonun verileri bu hipotez hakkında ne söyler?**",
["Hipotezi destekler; şehir büyümeye başladıktan sonra iki istasyon arasındaki sıcaklık farkı giderek artmıştır.","Hipotezi çürütür; kırsal alandaki sıcaklık da yıllar içinde artmıştır.","Hipotezi destekler; şehir merkezindeki sıcaklık her yıl bir önceki yıldan yüksektir.","Hipotez hakkında bilgi vermez; çünkü iki istasyonun sıcaklıkları 1970'te eşittir."],
[None,"Kırsaldaki hafif artış hipotezi çürütmez; hipotez şehrin kırsala göre daha çok ısındığını söyler ve iki eğri arasındaki fark büyümüştür.",
 "Grafikte şehir merkezinin sıcaklığı bazı yıllarda bir önceki yıldan düşüktür; destek yıllık artıştan değil, farkın büyümesinden gelir.",
 "İki istasyonun 1970'te birbirine yakın olması karşılaştırmayı engellemez; tersine sonraki farkın şehirleşmeyle ilişkisini gösterir."],
"1990'a kadar iki istasyonun sıcaklıkları birbirine yakındır. Şehir hızla büyümeye başladıktan sonra şehir merkezindeki sıcaklık kırsala göre giderek daha fazla artmış, iki eğri arasındaki fark büyümüştür. Bu, hipotezi destekleyen bir kanıttır; iklim bilimciler bu durumu kentsel ısı adası olarak adlandırır.","P10")
# 17
def _p11(ax):
    t=np.linspace(400,0,801); rng=np.random.default_rng(2)
    s=np.zeros_like(t)
    for p in (410,325,240,128,2):
        s=np.maximum(s,np.where(t>=p,np.exp(-(t-p)/4.5),np.exp(-(p-t)/30)))
    s=np.clip(s+.06*np.sin(t/6.5),0,1.05)
    ts=-8.5+9*s+np.convolve(rng.normal(0,.35,len(t)),np.ones(5)/5,"same"); c=182+100*s+np.convolve(rng.normal(0,4,len(t)),np.ones(5)/5,"same")
    ax2=ax.twinx(); ax2.plot(t,c,c="#1565c0",lw=1.1); ax2.set_ylabel("Karbondioksit miktarı\n(ppm)",color="#1565c0",fontsize=8.5); ax2.set_ylim(150,330); ax2.tick_params(axis="y",colors="#1565c0",labelsize=8)
    ax.plot(t,ts,c="#c62828",lw=1.1); ax.set_ylabel("Bugüne göre sıcaklık\nfarkı (°C)",color="#c62828",fontsize=8.5); ax.set_ylim(-11,5); ax.tick_params(axis="y",colors="#c62828",labelsize=8)
    ax.set_xlim(400,0); ax.set_xlabel("Günümüzden önce (bin yıl)"); ax.axhline(0,c="#9e9e9e",lw=.6)
CIZ["P11"]=(_p11,(5.6,3.0))
q("grafik_yorumlama","grafikli","orta",
"Antarktika'da çıkarılan bir buz karotu üzerinde çalışan iklim bilimciler, son 400 bin yıla ait sıcaklık değişimlerini ve buzdaki hava kabarcıklarından ölçtükleri karbondioksit miktarını aynı grafikte gösteriyor. Grafiğin sağ ucu günümüze, sol ucu 400 bin yıl öncesine karşılık gelir.\n\n**Grafikten çıkarılabilecek en uygun sonuç hangisidir?**",
["Karbondioksit miktarının yüksek olduğu dönemlerde sıcaklık da yüksektir.","Son 400 bin yılda sıcaklık hiç değişmemiştir.","Karbondioksit miktarı en yüksek değerine buzul dönemlerinin en soğuk zamanlarında ulaşmıştır.","Sıcaklık değişimleri her on yılda bir tekrarlanmıştır."],
[None,"Sıcaklık eğrisi bugüne göre yaklaşık −9 °C ile +1 °C arasında defalarca inip çıkmıştır.",
 "İki eğri birlikte hareket eder; karbondioksit en düşük değerlerini en soğuk dönemlerde alır.",
 "Grafikteki yatay eksen bin yıl cinsindendir; sıcak dönemler yaklaşık 100 bin yılda bir tekrarlanmıştır."],
"Kırmızı (sıcaklık) ve mavi (karbondioksit) eğriler birlikte inip çıkar: karbondioksitin yüksek olduğu dönemler sıcak, düşük olduğu dönemler soğuktur. Bu bilgiye, buzun içinde yüz binlerce yıl saklanan hava kabarcıkları sayesinde ulaşılmıştır. Grafikteki sıcak dönemler yaklaşık 100 bin yılda bir tekrarlanır.","P11")
# 18
q("karar_tercih","uzun şıklı","orta",
"Bir belediye, en az 50 yıl kullanılacak bir içme suyu barajı yapmayı planlıyor. Barajın büyüklüğüne karar verebilmek için bölgeye gelecekte ne kadar yağış düşebileceğini bilmek gerekiyor.\n\n**Belediyenin izlemesi gereken en uygun yol aşağıdakilerden hangisidir?**",
["Bir iklim bilimciden bölgenin uzun yıllık yağış verilerini ve gelecekteki yağış değişimine ilişkin iklim modeli sonuçlarını istemek",
 "Bir meteorologdan gelecek haftanın yağış tahminini istemek ve barajın büyüklüğünü bu tahmine göre belirlemek",
 "Geçen yılın en yağışlı ayındaki yağış miktarını temel alarak barajın büyüklüğünü belirlemek",
 "Bölgede yaşayan birkaç kişiye geçen kışın ne kadar yağışlı geçtiğini sormak ve cevaplara göre karar vermek"],
[None,"Bir haftalık yağış tahmini 50 yıl kullanılacak bir yapının planlanmasında yol gösterici değildir; kısa süreli hava olaylarını yansıtır.",
 "Tek bir ayın yağışı olağan dışı olabilir; uzun yılların ortalaması ve olası değişimler dikkate alınmalıdır.",
 "Kişisel hatıralar ölçülmüş veri değildir ve yalnız kısa bir dönemi yansıtır."],
"Baraj uzun yıllar kullanılacağı için kararın, bölgenin iklimine yani uzun yıllık yağış ortalamalarına dayanması gerekir. İklim bilimciler bu ortalamaları ve iklim modelleriyle gelecekte yağışın nasıl değişebileceğini hesaplar. Haftalık tahminler ve tek bir yılın verisi bu karar için yetersizdir.")
# 19
q("gorus_degerlendirme","bağlam","orta",
"Bir belgesel izleyen üç arkadaş iklim bilimi hakkında konuşuyor.\n\nAyşe: \"İklim bilimi yalnız geçmişteki iklimle ilgilenir; geleceği incelemez.\"\nCan: \"İklim bilimciler geçmiş ve günümüz verilerini kullanarak gelecekteki iklimi de tahmin etmeye çalışır.\"\nMina: \"İklim bilimci olmak için yalnız coğrafya bilgisi yeterlidir.\"\n\n**Arkadaşların görüşleriyle ilgili hangi değerlendirme doğrudur?**",
["Can'ın görüşü doğrudur; iklim bilimi geçmiş, günümüz ve gelecek iklimi birlikte inceler.","Ayşe'nin görüşü doğrudur; gelecekteki iklimi meteorologlar inceler.","Mina'nın görüşü doğrudur; iklim bilimi yalnız coğrafyanın konusudur.","Üç görüş de doğrudur; her biri iklim biliminin farklı bir yönünü anlatır."],
[None,"Meteorologlar birkaç günlük hava tahmini yapar; gelecek onlarca yılın iklimini iklim bilimciler modellerle inceler.",
 "İklim bilimi fizik, kimya, biyoloji, matematik ve bilgisayar bilimleri gibi birçok alandan yararlanır.",
 "Ayşe ve Mina'nın görüşleri yanlıştır; yalnız Can'ın görüşü bilimsel olarak doğrudur."],
"İklim bilimciler geçmiş iklimi doğal kanıtlarla, günümüz iklimini ölçümlerle inceler ve iklim modelleriyle gelecekteki iklimi tahmin etmeye çalışır; Can haklıdır. İklim bilimi tek bir alanla sınırlı değildir; fizik, kimya, biyoloji, coğrafya, matematik ve bilgisayar bilimlerinden yararlanır.")
# 20
GEM["P12"]=("""One panel: extreme close-up photograph of a polished slice of clear glacier ice lit from behind on a light table in a cold laboratory, showing many tiny round air bubbles trapped inside the ice, some bubbles in faint horizontal layers. A gloved hand holds the edge of the slice. Blue-white tones, realistic, scientific. No text, no numbers.""",[])
q("neden_sonuc","görselli","orta",
"Bir iklim araştırma laboratuvarında, kutup buzulundan çıkarılmış bir buz karotundan kesilen ince dilim ışıklı bir masada inceleniyor. Dilimin içinde çok sayıda küçük hava kabarcığı görülüyor.\n\n**İklim bilimcilerin bu kabarcıkları çok değerli bulmasının nedeni aşağıdakilerden hangisidir?**",
["Kabarcıklar, karın buza dönüştüğü dönemin havasını içinde sakladığı için geçmiş atmosferin bileşimini gösterir.","Kabarcıklar, buzun laboratuvarda eridiğini ve örneğin bozulduğunu gösterir.","Kabarcıklar, buzulun bulunduğu yerde bugün esen rüzgârın hızını gösterir.","Kabarcıklar, yarın kutup bölgesinde kar yağıp yağmayacağını gösterir."],
[None,"Kabarcıklar buzun oluşumu sırasında hapsolmuştur; erimenin değil, kar katmanlarının sıkışmasının sonucudur.",
 "Kabarcıklar geçmişteki havayı saklar; bugünkü rüzgâr hızı hakkında bilgi vermez.",
 "Kabarcıklar geçmişe ait bir kayıttır; kısa süreli hava tahmini için kullanılmaz."],
"Kar katmanları yıllar içinde sıkışıp buza dönüşürken aralarındaki hava küçük kabarcıklar hâlinde hapsolur. Bu kabarcıklar, o dönemin atmosferinden alınmış küçük örneklerdir. İklim bilimciler kabarcıklardaki gazları ölçerek örneğin geçmişteki karbondioksit miktarını belirler.","P12")
# 21
CIZ["P13"]=kartlar([("1","Yarın İzmir'de rüzgâr kaç km/sa hızla esecek?"),("2","Son 60 yılda Konya'da yıllık yağış nasıl değişti?"),("3","Bu akşam Ankara'da sis oluşacak mı?"),
                    ("4","Bin yıl önce Anadolu'da uzun kuraklık dönemleri yaşandı mı?"),("5","2050 yılında Akdeniz'de yaz sıcaklıkları nasıl olabilir?"),("6","Hafta sonu Uludağ'a kar yağacak mı?")],sutun=3,gen=(6,2.5),sar=22,fs=8.3)
q("siniflandirma","görselli","kolay",
"Bir bilim şenliğinde ziyaretçilerin sorduğu altı soru kartlara yazılıyor. Kartlar, soruyu cevaplayabilecek uzmanın masasına götürülecek.\n\n**İklim bilimcinin masasına götürülmesi gereken kartlar hangileridir?**",
["2, 4 ve 5","1, 3 ve 6","2 ve 4","4, 5 ve 6"],
[None,"Bu kartlar yarın, bu akşam ve hafta sonu gibi kısa süreli hava olaylarıyla ilgilidir; meteoroloğun masasına gitmelidir.",
 "5. kart da iklim bilimcinin konusudur; gelecek onlarca yılın iklimi iklim modelleriyle tahmin edilir.",
 "6. kart hafta sonuna ait kısa süreli bir hava tahmini sorusudur; meteoroloğun konusudur."],
"Son 60 yılın yağış değişimi (2), bin yıl önceki kuraklıklar (4) ve 2050'deki yaz sıcaklıkları (5) uzun dönemli iklim sorularıdır ve iklim bilimcinin çalışma alanına girer. Yarın, bu akşam ve hafta sonu ile ilgili sorular (1, 3, 6) kısa süreli hava olaylarıdır; bunları meteorolog cevaplar.","P13",sira=True,dogru="2, 4 ve 5")
# 22
q("deney_tasarimi","bağlam","zor",
"Tuna, \"Yaşadığım ilçenin iklimi son yıllarda ısındı mı?\" sorusuna bilimsel bir cevap bulmak istiyor. İlçesindeki meteoroloji istasyonu 1961'den beri düzenli ölçüm yapmaktadır.\n\n**Tuna'nın sorusunu cevaplamak için en uygun araştırma planı hangisidir?**",
["İstasyonun 1961-1990 ve 1991-2020 dönemlerine ait yıllık ortalama sıcaklıklarını karşılaştırmak","Bu haftanın sıcaklıklarını ölçüp geçen haftanınkilerle karşılaştırmak","Bu yaz evinin balkonunda her gün sıcaklık ölçüp ortalamasını almak","Büyükanne ve büyükbabasına eskiden kışların nasıl geçtiğini sormak"],
[None,"İki haftanın karşılaştırılması kısa süreli hava değişimlerini gösterir; iklimin ısınıp ısınmadığını göstermez.",
 "Tek bir yazın ölçümleri, karşılaştırılacak uzun yıllık bir veri olmadan iklim hakkında bilgi vermez.",
 "Anılar ölçülmüş veri değildir; bilimsel bir karşılaştırma için güvenilir değildir."],
"İklimdeki değişimi görmek için iki uzun dönemin ortalamalarını karşılaştırmak gerekir. Aynı istasyonun 30'ar yıllık iki dönemine ait ortalamaları karşılaştırıldığında, ikinci dönemin ortalaması belirgin biçimde yüksekse ilçenin iklimi ısınmış demektir. Haftalık ya da tek yazlık ölçümler hava olaylarını yansıtır.")
# 23
def _p14(ax):
    d=["1961-\n1970","1971-\n1980","1981-\n1990","1991-\n2000","2001-\n2010","2011-\n2020"]; v=[18,20,21,29,36,44]
    ax.bar(d,v,color="#ffab91",ec="#bf360c",width=.6)
    for i,x in enumerate(v): ax.text(i,x+.8,str(x),ha="center",fontsize=9)
    ax.set_ylabel("Yılda ortalama sıcak gün sayısı",fontsize=8.5); ax.set_ylim(0,52); ax.tick_params(axis="x",labelsize=8.5); ax.spines[["top","right"]].set_visible(False)
CIZ["P14"]=(_p14,(5.2,2.9))
q("veri_yorumlama","grafikli","orta",
"Adana'daki istasyonun kayıtlarını inceleyen bir iklim bilimci, en yüksek sıcaklığın 35 °C'yi aştığı \"sıcak günleri\" sayıyor. Her on yıllık dönem için yılda ortalama kaç sıcak gün yaşandığını bir grafikte gösteriyor.\n\n**Grafikle ilgili hangi yorum doğrudur?**",
["1991'den sonraki her on yıllık dönemde yılda ortalama sıcak gün sayısı bir önceki döneme göre artmıştır.","2015 yılında Adana'da tam 44 sıcak gün yaşanmıştır.","1961-1990 arasında sıcak gün sayısı her on yılda yarıya inmiştir.","Grafik, gelecek yaz Adana'da kaç sıcak gün yaşanacağını kesin olarak gösterir."],
[None,"44, 2011-2020 dönemindeki yıllık ortalamadır; tek tek yılların değerleri bundan farklı olabilir.",
 "1961-1990 arasında sıcak gün sayısı azalmamış, 18'den 21'e yavaşça artmıştır.",
 "Grafik geçmiş dönemlerin ortalamalarını gösterir; gelecek bir yazın hava olaylarını kesin olarak göstermez."],
"Yılda ortalama sıcak gün sayısı 1991-2000'de 29, 2001-2010'da 36, 2011-2020'de 44'tür; her dönemde bir öncekine göre artmıştır. Bu değerler on yıllık ortalamalar olduğu için tek bir yılın değeri olarak okunamaz. İklim bilimciler bu tür uzun dönemli değişimleri iklim değişiminin göstergesi olarak inceler.","P14")
# 24
def _p15(ax):
    ax.add_patch(Rectangle((0,0),1.2,8,fc="#e3f2fd",ec="#455a64",lw=1.4))
    for i in range(8):
        ax.add_patch(Rectangle((0,i+.55),1.2,.45,fc="#90a4ae",ec="none"))
    for yy,t in ((8,"10,0 m"),(0,"11,0 m")): ax.plot([-.25,0],[yy,yy],c="#333",lw=1); ax.text(-.32,yy,t,ha="right",va="center",fontsize=9)
    _ok(ax,(1.75,4.6),(1.75,7.6),c="#333",lw=1.3); ax.text(1.95,6.1,"Yüzeye\ndoğru",fontsize=8.5,va="center")
    ax.add_patch(Rectangle((2.6,2.6),.35,.3,fc="#e3f2fd",ec="#455a64")); ax.text(3.05,2.75,"Açık renkli katman",fontsize=8,va="center")
    ax.add_patch(Rectangle((2.6,1.9),.35,.3,fc="#90a4ae",ec="#455a64")); ax.text(3.05,2.05,"Koyu renkli katman",fontsize=8,va="center")
    ax.set_xlim(-1.6,5.6); ax.set_ylim(-.4,8.8); ax.set_aspect("equal"); ax.axis("off")
CIZ["P15"]=(_p15,(4.4,3.6))
q("cizim_yorumlama","görselli","zor",
"Grönland'da çıkarılan bir buz karotunun 10,0 m ile 11,0 m derinlikleri arasındaki parçası çiziliyor. Bu derinliklerde her yıl biriken kar, bir açık renkli ve bir koyu renkli katmandan oluşan bir katman çifti oluşturuyor.\n\n**Çizimdeki karot parçası yaklaşık kaç yıllık kar birikimini temsil eder?**",
["8","16","4","1"],
[None,"Her yıl bir açık ve bir koyu katmandan oluşan bir çift oluşur; katmanlar tek tek sayılırsa yıl sayısı iki kat bulunur.",
 "Karottaki koyu katmanların hepsi sayılmamış ya da iki çift bir yıl sanılmıştır.",
 "1, karot parçasının metre cinsinden uzunluğudur; yıl sayısı katman çiftleri sayılarak bulunur."],
"Çizimde 8 koyu renkli katman ve bunlarla çift oluşturan 8 açık renkli katman vardır. Her açık-koyu katman çifti bir yıllık kar birikimini gösterdiği için bu 1 metrelik parça yaklaşık 8 yılı temsil eder. İklim bilimciler katman çiftlerini sayarak karotun her derinliğinin yaşını belirler.","P15",sira=True,dogru="8")
# 25
GEM["P16"]=("""One panel: a female scientist in a forest, wearing outdoor clothes, using a T-shaped hand tool (increment borer) to drill horizontally into the trunk of a large old pine tree at chest height; in her other hand she holds a long thin pencil-like wooden core sample with visible fine stripes (growth rings). A small notebook and a labelled tube box at the foot of the tree. Natural colours, realistic. No readable text, no numbers.""",[])
q("kavram_tanima","görselli","kolay",
"Bir ormanda çalışan araştırmacı, özel bir burgu ile yaşlı bir çam ağacının gövdesinden kurşun kalem inceliğinde bir örnek çıkarıyor. Bu yöntemde ağaç kesilmiyor ve yaşamaya devam ediyor.\n\n**Bu örneği alan iklim bilimcinin amacı aşağıdakilerden hangisidir?**",
["Örnekteki halkaları sayıp genişliklerini ölçerek bölgenin geçmiş iklimi hakkında bilgi edinmek","Ağacın yarın kaç litre su kullanacağını hesaplamak","Ormanda bir hafta sonra yağmur yağıp yağmayacağını tahmin etmek","Ağacın gövdesindeki böcek türlerini sınıflandırmak"],
[None,"Ağacın günlük su kullanımı iklim bilimcinin bu örnekle araştırdığı bir konu değildir.",
 "Yakın günlerin yağış tahmini meteoroloğun işidir; ağaç halkaları geçmişi gösterir.",
 "Böcek türlerini sınıflandırmak biyologların çalışma alanıdır; örnek halkaları incelemek için alınmıştır."],
"Ağacın gövdesinden alınan ince örnekte ağacın her yıl oluşturduğu halkalar görülür. Halkaların sayısı ağacın yaşını, genişlikleri ise her yılın koşullarının ağacın büyümesine ne kadar uygun olduğunu gösterir. İklim bilimciler bu bilgiyi geçmiş yüzyılların iklimini araştırmak için kullanır.","P16")
# 26
CIZ["P17"]=tablo(["Veri kaynağı","Geriye doğru kapsadığı yaklaşık süre"],[["Meteoroloji istasyonu kayıtları","150 yıl"],["Uydu ölçümleri","50 yıl"],["Ağaç halkaları","Birkaç bin yıl"],["Buz karotları","800 bin yıl"]],gen=(6.4,2.0))
q("olumsuz_kok","tablolu","orta",
"Bilim haftasındaki sunumunda bir klimatolog, iklim araştırmalarında kullanılan veri kaynaklarının geçmişe doğru yaklaşık ne kadar uzandığını bir tabloyla gösteriyor.\n\n**Tablodaki bilgilere göre aşağıdakilerden hangisi söylenemez?**",
["Uydu ölçümleri, buz karotlarından daha eski dönemler hakkında bilgi verir.","Geçmişe en uzun süre uzanan veri kaynağı buz karotlarıdır.","Ağaç halkaları, istasyon kayıtlarının başlamasından önceki dönemler hakkında bilgi verebilir.","Ölçüm aletlerinin bulunmadığı dönemlerin iklimi doğal kanıtlarla araştırılır."],
[None,"Tabloda en uzun süre buz karotlarına aittir (800 bin yıl); bu yargı söylenebilir.",
 "Ağaç halkaları birkaç bin yıla, istasyon kayıtları 150 yıla uzanır; bu yargı söylenebilir.",
 "İstasyon ve uydu ölçümleri yakın geçmişi kapsar; daha eski dönemler için ağaç halkası ve buz karotu gibi doğal kanıtlar kullanılır."],
"Tabloya göre uydu ölçümleri yalnız yaklaşık 50 yıl geriye uzanır; buz karotları ise 800 bin yıl öncesine kadar bilgi verir. Bu nedenle uydu ölçümlerinin buz karotlarından daha eski dönemleri kapsadığı söylenemez. Ölçüm aletlerinden önceki dönemler için ağaç halkaları ve buz karotları gibi doğal kanıtlar kullanılır.","P17")
# 27
def _p18(ax):
    sol=["Ağaç halkaları","Buz karotundaki hava kabarcıkları","Göl tabanı çamurundaki polenler","Meteoroloji istasyonu kayıtları"]
    sag=["a. Geçmişte havadaki gazların miktarı","b. Geçmiş yüzyıllarda yıldan yıla yağış koşulları","c. Geçmişte bölgede yetişen bitki örtüsü","d. Son yüz yılda ölçülen sıcaklık ve yağış"]
    for i,(a,b) in enumerate(zip(sol,sag)):
        y=3-i
        ax.text(0,y,f"{i+1}. {a}",fontsize=8.8,va="center",bbox=dict(boxstyle="round,pad=.3",fc="#e8f5e9",ec="#2e7d32"))
        ax.text(5.2,y,b,fontsize=8.8,va="center",bbox=dict(boxstyle="round,pad=.3",fc="#fff3e0",ec="#ef6c00"))
    ax.text(1.5,3.75,"Kanıt / kaynak",ha="center",fontsize=9.5,weight="bold"); ax.text(7.4,3.75,"Verdiği bilgi",ha="center",fontsize=9.5,weight="bold")
    ax.set_xlim(-.1,10.4); ax.set_ylim(-.5,4.1); ax.axis("off")
CIZ["P18"]=(_p18,(6.2,2.5))
q("esleştirme","görselli","zor",
"Bir müzenin \"İklimin Dedektifleri\" bölümünde, iklim bilimcilerin kullandığı dört kanıt ile bu kanıtların verdiği bilgiler karışık olarak iki sütunda sıralanmıştır.\n\n**Kanıtlar ile verdikleri bilgiler hangi seçenekte doğru eşleştirilmiştir?**",
["1-b, 2-a, 3-c, 4-d","1-a, 2-b, 3-c, 4-d","1-b, 2-a, 3-d, 4-c","1-c, 2-a, 3-b, 4-d"],
[None,"Ağaç halkaları gaz miktarını değil, yıldan yıla büyümeyi etkileyen yağış gibi koşulları gösterir; havadaki gazları buzdaki kabarcıklar saklar.",
 "Polenler ölçülmüş sıcaklık vermez; geçmişteki bitki örtüsünü gösterir. Ölçülmüş değerler istasyon kayıtlarından gelir.",
 "Polenler bitki örtüsünü, ağaç halkaları yıllık koşulları gösterir; bu iki eşleştirme yer değiştirmiştir."],
"Ağaç halkaları yıldan yıla değişen yağış gibi koşulları (1-b), buzdaki hava kabarcıkları geçmiş atmosferdeki gaz miktarlarını (2-a), göl çamurundaki polenler geçmişte yetişen bitki örtüsünü (3-c), istasyon kayıtları ise son yüz yılda ölçülen sıcaklık ve yağışı (4-d) gösterir.","P18")
# 28
def _p19(ax):
    fig=ax.figure; ax.remove()
    a=fig.add_subplot(1,2,1); g=np.arange(1,32); rng=np.random.default_rng(5); v=17+3*np.sin(g/4)+rng.normal(0,1.8,31)
    a.plot(g,v,"-o",ms=2.5,c="#e53935"); a.set_title("A: 2024 Ekim ayı, günlük ortalama sıcaklık",fontsize=8.5); a.set_xlabel("Gün",fontsize=8.5); a.set_ylabel("°C",fontsize=8.5); a.set_ylim(0,30); a.grid(alpha=.25); a.tick_params(labelsize=8)
    b=fig.add_subplot(1,2,2); m=[6,7,10,14,19,24,27,27,22,17,12,8]
    b.bar(range(12),m,color="#90caf9",ec="#1565c0"); b.set_xticks([0,3,6,9]); b.set_xticklabels(["Oca","Nis","Tem","Eki"],fontsize=8)
    b.set_title("B: 1991-2020 aylık ortalama sıcaklık",fontsize=8.5); b.set_ylim(0,30); b.tick_params(labelsize=8)
CIZ["P19"]=(_p19,(6.2,2.6))
q("karsilastirma","grafikli","kolay",
"Bir meteoroloji müdürlüğünde çalışan iki uzman, aynı şehre ait iki grafiği inceliyor. Uzmanlardan biri meteorolog, diğeri iklim bilimcidir.\n\n**Uzmanların çalışmalarında temel alacakları grafikler hangi seçenekte doğru eşleştirilmiştir?**",
["Meteorolog A grafiğini, iklim bilimci B grafiğini","Meteorolog B grafiğini, iklim bilimci A grafiğini","İki uzman da yalnız A grafiğini","İki uzman da yalnız B grafiğini"],
[None,"Eşleştirme ters yapılmıştır; tek bir ayın günlük değerleri hava olaylarını, 30 yıllık ortalamalar iklimi gösterir.",
 "A grafiği tek bir aya aittir; iklim bilimcinin ihtiyaç duyduğu uzun yıllık ortalamaları içermez.",
 "B grafiği 30 yıllık ortalamaları gösterir; meteoroloğun incelediği günlük hava değişimlerini göstermez."],
"A grafiği 2024 Ekim ayındaki günlük sıcaklıkları gösterir; kısa süreli hava olaylarını inceleyen meteoroloğun temel aldığı türden bir veridir. B grafiği 1991-2020 dönemine ait aylık ortalamaları gösterir; bu, şehrin iklimini anlatır ve iklim bilimcinin çalışma alanına girer.","P19")
# 29
q("hata_bulma","bağlam","kolay",
"Yerel bir gazetede şu haber yayımlanıyor: \"Bölgemizdeki üniversitede çalışan klimatolog, yarın öğleden sonra şehir merkezinde kuvvetli sağanak yağış beklendiğini açıkladı ve vatandaşları şemsiyelerini yanlarına almaları konusunda uyardı.\"\n\n**Haberdeki bilimsel hata aşağıdakilerden hangisidir?**",
["Yarınki yağışı tahmin eden uzman klimatolog değil, meteorolog olmalıdır.","Sağanak yağış bir hava olayı değil, bir iklim türüdür.","Klimatologlar üniversitelerde çalışamaz.","Yağış tahmini yalnız yağış durduktan sonra yapılabilir."],
[None,"Sağanak yağış kısa süreli bir hava olayıdır; iklim türü değildir.",
 "Klimatologlar üniversitelerde, araştırma merkezlerinde ve meteoroloji kurumlarında çalışabilir; hata bu değildir.",
 "Yağış tahmini, yağış başlamadan önce yapılır; tahminin amacı budur."],
"Yarın öğleden sonraki yağışı tahmin etmek kısa süreli bir hava tahminidir ve meteorologların işidir. Klimatologlar ise uzun yıllara ait verilerle iklimi ve iklimdeki değişimleri inceler. Haberde iki meslek karıştırılmıştır.")
# 30
q("neden_sonuc","bağlam","kolay",
"Uluslararası bir iklim projesinin ekibinde fizikçi, kimyager, biyolog, coğrafyacı, matematikçi ve bilgisayar mühendisi birlikte çalışıyor.\n\n**Bu ekibin farklı alanlardan uzmanlardan oluşmasının nedeni aşağıdakilerden hangisidir?**",
["İklimin atmosfer, okyanus, canlılar ve yeryüzüyle birlikte incelenmesi","Her uzmanın kendi ülkesinin iklimini tek başına araştırması","İklim biliminin bağımsız bir bilim dalı olmaması","Ekipteki uzmanların her birinin farklı bir ülkenin havasını tahmin etmesi"],
[None,"Ekip ortak bir proje yürütür; iş ülkelere göre değil, uzmanların bilgi alanlarına göre paylaşılır.",
 "İklim bilimi (klimatoloji) bağımsız bir bilim dalıdır; birçok alandan yararlanması bunu değiştirmez.",
 "Ekip kısa süreli hava tahmini yapmaz; iklimi farklı yönleriyle birlikte inceler."],
"İklim; atmosfer, okyanuslar, buzullar, canlılar ve yeryüzü arasındaki etkileşimlerle belirlenir. Bu nedenle iklim bilimi fizik, kimya, biyoloji, coğrafya, matematik ve bilgisayar bilimlerinden yararlanan bir bilim dalıdır. Ekip, iklimi bütün yönleriyle incelemek için farklı uzmanlardan oluşur.",kurgu="KG17")
# 31
CIZ["P20"]=tablo(["İstasyon","Ölçüm yılları","Notlar"],[["K","1950-2020","Hep aynı yerde, kesintisiz"],["L","1950-2020","1985'te şehir merkezinden havaalanına taşınmış"],["M","1995-2020","Yeni kurulmuş"],["N","1950-1980","1980'de kapatılmış"]],gen=(5.6,2.0))
q("karar_tercih","tablolu","zor",
"Son 70 yılda bir bölgede ortalama sıcaklığın nasıl değiştiğini araştıracak olan iklim bilimci, uygun bir istasyon seçmek istiyor. Bölgedeki dört istasyonun bilgileri bir tabloda verilmiştir.\n\n**İklim bilimcinin araştırması için en uygun istasyon hangisidir?**",
["K","L","M","N"],
[None,"L de 70 yılı kapsar ama 1985'te taşındığı için sonraki ölçümlerdeki değişim konum farkından da kaynaklanabilir.",
 "M yalnız 25 yıllık veri sunar; 70 yıllık değişimi göstermez.",
 "N 1980'de kapatılmıştır; son 40 yılın verisi yoktur."],
"Uzun dönemli bir değişimi doğru belirlemek için verilerin hem bütün dönemi kapsaması hem de aynı koşullarda toplanmış olması gerekir. K istasyonu 1950-2020 arasında hep aynı yerde kesintisiz ölçüm yapmıştır. L'nin taşınması, M'nin kısa süresi ve N'nin kapanması bu araştırma için sorun oluşturur.","P20",sira=True,dogru="K")
# 32
def _p21(ax):
    s=["1. sınav","2. sınav","3. sınav","4. sınav","5. sınav","6. sınav","7. sınav","8. sınav"]; v=[72,85,64,90,78,70,88,77]
    ax.bar(range(8),v,color="#ce93d8",ec="#6a1b9a",width=.6); ax.axhline(np.mean(v),c="#333",ls="--",lw=1.2)
    ax.text(-.4,101,f"- - -  Yıl sonu ortalaması: {np.mean(v):g}",ha="left",fontsize=8.5)
    for i,x in enumerate(v): ax.text(i,x+1.8,str(x),ha="center",va="bottom",fontsize=8.5,zorder=5,bbox=dict(fc="white",ec="none",pad=.2))
    ax.set_xticks(range(8)); ax.set_xticklabels(s,fontsize=7.5,rotation=30); ax.set_ylim(0,108); ax.set_ylabel("Not",fontsize=9); ax.spines[["top","right"]].set_visible(False)
CIZ["P21"]=(_p21,(5.2,2.8))
q("model_benzetme","görselli","orta",
"Fen öğretmeni, iklim bilimini anlatmak için bir öğrencinin yıl içindeki sınav notlarını ve yıl sonu ortalamasını gösteren bir grafik kullanıyor. Her sınav notunu bir günün hava durumuna, yıl sonu ortalamasını ise iklime benzetiyor.\n\n**Bu benzetmede iklim bilimcinin çalışmasına en çok benzeyen iş hangisidir?**",
["Öğrencinin yıllar boyunca aldığı bütün notları inceleyip genel başarısının nasıl değiştiğini belirlemek","Öğrencinin yarınki sınavdan kaç alacağını tahmin etmek","Yalnız 4. sınavın kâğıdını inceleyip öğrencinin başarısı hakkında karar vermek","Sınav sorularını hazırlamak"],
[None,"Yarınki sınav notunu tahmin etmek, yarınki havayı tahmin etmeye benzer; bu meteoroloğun işidir.",
 "Tek bir sınav notu tek bir günün havası gibidir; genel durum hakkında karar vermek için yeterli değildir.",
 "Sınav sorularını hazırlamak benzetmede iklim bilimcinin işine karşılık gelmez."],
"Benzetmede tek tek sınav notları günlük hava olaylarına, uzun süreli ortalama ise iklime karşılık gelir. İklim bilimci uzun yıllara ait verileri inceleyerek ortalamaları ve bu ortalamalardaki değişimleri araştırır. Bu, bir öğrencinin yıllar boyunca aldığı notlardan genel başarısının nasıl değiştiğini belirlemeye benzer.","P21")
# 33
q("surec_siralama","öncüllü","zor",
"Antarktika'da çalışan bir iklim bilimi ekibinin buz karotu çalışmasındaki aşamalar karışık olarak verilmiştir.\n\nI. Karot, erimemesi için dondurucu kaplarda laboratuvara taşınır.\nII. Buzul üzerinde derin bir sondaj yapılarak silindir biçiminde buz örneği çıkarılır.\nIII. Katman çiftleri sayılarak karotun her derinliğinin yaşı belirlenir.\nIV. Katmanlardaki hava kabarcıkları incelenerek geçmişteki karbondioksit miktarı bulunur.\n\n**Aşamaların doğru sıralaması aşağıdakilerden hangisidir?**",
["II, I, III, IV","I, II, III, IV","II, III, I, IV","II, I, IV, III"],
[None,"Karot laboratuvara taşınmadan önce buzuldan çıkarılmalıdır; taşıma sondajdan sonra gelir.",
 "Katman sayımı laboratuvardaki dikkatli inceleme gerektirir; önce karot bozulmadan laboratuvara taşınır.",
 "Kabarcıklardaki gaz miktarının hangi döneme ait olduğunu söyleyebilmek için önce katmanların yaşı belirlenmelidir."],
"Önce buzuldan karot çıkarılır (II) ve erimeden laboratuvara taşınır (I). Laboratuvarda katman çiftleri sayılarak her derinliğin yaşı bulunur (III). Ardından kabarcıklardaki gaz miktarı ölçülür ve bu değerler belirlenen yaşlarla eşleştirilir (IV).")
# 34
def _p22(ax):
    kat=["1. katman\n(en üst)","2. katman","3. katman","4. katman\n(en alt)"]; cam=[30,55,20,60]; mese=[55,25,65,15]; ot=[15,20,15,25]
    y=np.arange(4)[::-1]
    ax.barh(y,cam,color="#81c784",ec="#2e7d32",label="Çam poleni"); ax.barh(y,mese,left=cam,color="#ffb74d",ec="#e65100",label="Meşe poleni")
    ax.barh(y,ot,left=np.add(cam,mese),color="#fff176",ec="#f9a825",label="Çayır otu poleni")
    ax.set_yticks(y); ax.set_yticklabels(kat,fontsize=8.5); ax.set_xlim(0,100); ax.set_xlabel("Polenlerin yüzdesi (%)",fontsize=9)
    ax.legend(fontsize=7.5,ncol=3,loc="upper center",bbox_to_anchor=(.5,1.2)); ax.spines[["top","right"]].set_visible(False)
CIZ["P22"]=(_p22,(5.4,2.8))
q("varsayim","grafikli","zor",
"Göl tabanından alınan bir çamur örneğiyle çalışan iklim bilimci, örneğin katmanlarındaki polenleri inceliyor. Bugün bu bölgede meşe ağaçları ılık ve nemli, çam ağaçları ise daha serin dönemlerde yaygındır. İklim bilimci, 3. katmanın oluştuğu dönemde bölgenin ılık ve nemli olduğu sonucuna varıyor.\n\n**İklim bilimcinin bu sonuca varırken kullandığı varsayım aşağıdakilerden hangisidir?**",
["Bitkiler geçmişte de bugün yetiştikleri iklim koşullarına benzer koşullarda yetişiyordu.","Göl tabanındaki üst katmanlar alt katmanlardan daha eskidir.","Polenler yalnız kış aylarında üretilir.","Göl çevresindeki bitki örtüsü geçmişten bu yana hiç değişmemiştir."],
[None,"Göl tabanında katmanlar üst üste biriktiği için üst katmanlar alt katmanlardan daha gençtir.",
 "Polenlerin hangi mevsimde üretildiği, katmandaki bitki türlerinden iklimi yorumlamak için yapılan varsayım değildir.",
 "Grafikte katmanlar arasında polen oranları değişmektedir; bitki örtüsü değişmemiş olsaydı bu farklar görülmezdi."],
"3. katmanda meşe poleni %65 ile en yüksek orandadır. Bugün meşeler ılık ve nemli koşullarda yaygın olduğuna göre, iklim bilimci geçmişte de meşelerin benzer koşullarda yetiştiğini varsayarak o dönemin ılık ve nemli olduğu sonucuna varır. Bu varsayım olmadan polenlerden geçmiş iklim hakkında yorum yapılamaz.","P22")
# 35
CIZ["P23"]=tablo(["Yıl","Ölçülen yıllık yağış (mm)","Halka genişliği (mm)"],[["2015","410","2,1"],["2016","280","1,2"],["2017","520","2,8"],["2018","350","1,6"],["2019","600","3,1"],["2020","300","1,3"]],gen=(4.8,2.3))
q("hipotez_sinama","tablolu","orta",
"Karaçam ormanında çalışan bir iklim bilimci, \"Bu bölgedeki karaçam ağaçlarında yıllık yağış arttıkça halka genişliği de artar.\" hipotezini sınamak istiyor. Ormanın yanındaki istasyonda ölçülen yağışları aynı yıllarda oluşan halkaların genişlikleriyle karşılaştırıyor.\n\n**Tablodaki veriler hipotez hakkında ne gösterir?**",
["Hipotezi destekler; yağışın arttığı yıllarda halkalar daha geniştir.","Hipotezi çürütür; yağış en az olan yılda halka en geniştir.","Hipotezi destekler; halka genişliği her yıl bir önceki yıldan büyüktür.","Hipotez hakkında bilgi vermez; çünkü yağış ölçümleri halkalarla karşılaştırılamaz."],
[None,"Yağışın en az olduğu yıl 2016'dır (280 mm) ve halka en dar olanlardandır (1,2 mm); veriler hipotezle çelişmez.",
 "Halka genişliği her yıl artmaz; 2016, 2018 ve 2020'de bir önceki yıla göre azalmıştır. Destek, yağışla birlikte değişmesinden gelir.",
 "Aynı yıllara ait yağış ve halka verileri karşılaştırılabilir; iklim bilimciler bu yöntemi sıkça kullanır."],
"Yağışların sıralaması 2016 < 2020 < 2018 < 2015 < 2017 < 2019, halka genişliklerinin sıralaması da 1,2 < 1,3 < 1,6 < 2,1 < 2,8 < 3,1'dir. Yağış arttıkça halka genişliği de artmaktadır; veriler hipotezi destekler. Bu ilişki, ölçüm olmayan yıllarda yağışı halkalardan tahmin etmeyi sağlar.","P23")
# 36
def _p24(ax):
    renk=["#efebe9","#ffcc80","#a5d6a7","#90caf9","#ce93d8"]
    ax.plot([0,0,2.4,2.4],[5.3,0,0,5.3],c="#455a64",lw=2)
    for i,c in enumerate(renk):
        ax.add_patch(Rectangle((.03,i*.95+.03),2.34,.92,fc=c,ec="#795548",lw=.6))
        ax.text(1.2,i*.95+.5,f"{i+1}. hafta",ha="center",va="center",fontsize=9)
    ax.set_xlim(-.6,3.0); ax.set_ylim(-.3,5.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P24"]=(_p24,(2.6,3.4))
q("deney_yorumlama","görselli","kolay",
"Bora, beş hafta boyunca her hafta şeffaf bir kavanoza farklı renkte bir kat kum döküyor ve her katmanın yanına döküldüğü haftayı yazıyor. Bu etkinlikle göl tabanında ve buzullarda yıllar içinde biriken katmanları modelliyor.\n\n**Bora'nın modeli, iklim bilimcilerin kullandığı hangi bilgiyi açıklamaya en çok yardımcı olur?**",
["Göl ve buzul katmanlarında derine inildikçe daha eski dönemlere ait bilgilere ulaşılır.","Buzullardaki her katman bir günlük kar yağışını gösterir.","En üstteki katmanlar en eski dönemlere aittir.","Katmanların rengi o yılın hava sıcaklığını kesin olarak gösterir."],
[None,"Buzullarda katman çiftleri genellikle bir yıllık birikimi gösterir; modelde de her katman bir haftayı temsil eder, tek bir günü değil.",
 "Modelde en son dökülen 5. hafta katmanı en üsttedir; üst katmanlar en genç katmanlardır.",
 "Modelde renkler yalnız katmanları ayırt etmek için seçilmiştir; renk ile sıcaklık arasında bir ilişki kurulmamıştır."],
"Kavanozda ilk dökülen kum en altta, son dökülen kum en üsttedir. Aynı biçimde göl tabanında ve buzullarda da her yıl yeni bir katman eskisinin üstüne birikir. Bu yüzden iklim bilimciler derine indikçe daha eski dönemlerin iklimine ait bilgilere ulaşır.","P24")
# 37
GEM["P25"]=("""Three panels side by side, each showing a different modern instrument that collects weather and climate data, natural colours, realistic. Panel 1: an automatic weather station in a fenced grassy field: white louvered instrument box, a mast with a wind vane and cup anemometer, a rain gauge and a small solar panel. Panel 2: a yellow-and-orange ocean data buoy with instruments and a small mast floating on a wide open blue sea far from land. Panel 3: a weather satellite with large solar panels orbiting high above the Earth, with clouds and the curved blue planet below. No text, no numbers.""",["1","2","3"])
q("onculu","görselli","orta",
"Uluslararası bir toplantıda konuşan klimatolog, dünyanın dört bir yanından gelen verileri kullandığını anlatmak için sunumunda üç veri toplama aracının fotoğrafını gösteriyor.\n\nI. Üç araç da iklim bilimcilerin kullandığı verilerin toplanmasına katkı sağlar.\nII. Uydu, Dünya'nın geniş bir bölümünü aynı anda gözleyebilir.\nIII. Deniz şamandırası yalnız karadaki hava sıcaklığını ölçer.\n\n**Sunumdaki araçlarla ilgili yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; uydular yüksekten geniş alanları gözler.",None,
 "III yanlıştır; şamandıralar açık denizlerde deniz suyu ve hava ölçümleri yapar.",
 "I de doğrudur; ayrıca şamandıra karada değil denizde ölçüm yapar."],
"Otomatik istasyonlar, deniz şamandıraları ve uydular iklim araştırmalarında kullanılan verileri toplar (I). Uydular yüksekten Dünya'nın geniş bir bölümünü aynı anda gözleyebilir (II). Şamandıralar ise karada değil, açık denizlerde ölçüm yapar; III yanlıştır.","P25",sira=True,dogru="I ve II")
# 38
q("kanit_secme","uzun şıklı","zor",
"İç Anadolu'da kazı yapan arkeologlar, bir köyün yaklaşık 900 yıl önce birkaç yıl içinde terk edildiğini buluyor. Köyün uzun süren bir kuraklık yüzünden terk edildiğini düşünüyor ve kazı ekibine bir klimatolog çağırıyorlar.\n\n**Klimatoloğun bulacağı kanıtlardan hangisi bu düşünceyi en çok güçlendirir?**",
["Köyün terk edildiği yıllarda oluşan ağaç halkalarının art arda dar olması; çünkü dar halkalar o yıllarda yağışın az olduğunu gösterir.",
 "Bölgedeki istasyonun geçen yaz hiç yağış ölçmemesi; çünkü bir yerin bugünkü havası geçmişteki iklimini de olduğu gibi gösterir.",
 "Köyün çevresinde 900 yaşından büyük ağaçların bulunması; çünkü ağaçlar yalnız kurak geçen yüzyıllarda uzun yaşayabilir.",
 "Yakındaki gölün çamurunda bugün oluşan katmanın ince olması; çünkü ince katman köyün terk edildiği dönemi anlatır."],
[None,"Tek bir yazın havasını 900 yıl önceki iklimin kanıtı sayar; bir mevsimlik ölçüm geçmiş yüzyılları göstermez.",
 "Ağacın yaşını kuraklık kanıtı sanır; bilgiyi veren ağacın yaşı değil, o yıllarda oluşan halkaların genişliğidir.",
 "Doğru kaynağa bakar ama yanlış katmanı okur; en üstteki katman bugüne aittir, köyün dönemi daha derindeki katmandadır."],
"Düşünceyi güçlendirecek kanıt hem aynı döneme ait olmalı hem de yağış hakkında bilgi vermelidir. Terk edilme yıllarında oluşan ağaç halkaları iki koşulu da sağlar: art arda dar halkalar birkaç yıl süren kuraklığı gösterir. Geçen yazın ölçümü ve gölün bugünkü katmanı başka bir döneme aittir; ağacın yalnız yaşlı olması ise yağış bilgisi vermez.",kurgu="KG18")
# 39
def _p26(ax):
    y=np.arange(1880,2021); rng=np.random.default_rng(21)
    tr=np.where(y<1910,-.25,np.where(y<1945,-.25+(y-1910)*.009,np.where(y<1975,.06,.06+(y-1975)*.019)))
    v=tr+rng.normal(0,.1,len(y))
    ax.bar(y,v,color=np.where(v>=0,"#ef9a9a","#90caf9"),width=.9)
    ort=np.convolve(v,np.ones(30)/30,mode="valid"); ax.plot(y[29:],ort,c="#212121",lw=2,label="Son 30 yılın ortalaması")
    ax.axhline(0,c="#616161",lw=.7); ax.set_xlabel("Yıl"); ax.set_ylabel("1951-1980 ortalamasına\ngöre fark (°C)",fontsize=8.5); ax.legend(fontsize=8,loc="upper left"); ax.set_xlim(1878,2022)
CIZ["P26"]=vir((_p26,(5.6,3.0)))
q("grafik_yorumlama","grafikli","zor",
"Küresel sıcaklık kayıtlarını inceleyen bir araştırma grubu, Dünya'nın 1880-2020 yılları arasındaki yıllık ortalama sıcaklıklarını 1951-1980 ortalamasıyla karşılaştıran bir grafik hazırlıyor. Grafikteki kalın çizgi, her yıl için kendisinden önceki 30 yılın ortalamasını gösteriyor.\n\n**Grafikle ilgili hangi yorum doğrudur?**",
["Bazı yıllar bir önceki yıldan daha soğuk geçse de uzun dönemde sıcaklıkta bir artış eğilimi vardır.","1880'den bu yana her yıl bir önceki yıldan daha sıcak geçmiştir.","1975'ten sonra yıllık sıcaklıklar hiç değişmemiştir.","2000'den sonra soğuk geçen bir yıl, artış eğiliminin sona erdiğini gösterir."],
[None,"Grafikte birçok yıl bir önceki yıldan daha soğuktur; sütunlar yıldan yıla inip çıkmaktadır.",
 "1975'ten sonra sütunlar ve kalın çizgi belirgin biçimde yükselmiştir.",
 "Tek bir yılın soğuk geçmesi kısa süreli bir sapmadır; uzun dönemli eğilimi 30 yıllık ortalama çizgisi gösterir."],
"Yıllık değerler (sütunlar) yıldan yıla inip çıkar; bazı yıllar bir önceki yıldan soğuktur. Ancak 30 yıllık ortalamayı gösteren kalın çizgi özellikle 1975'ten sonra sürekli yükselmektedir. İklim bilimciler tek tek yıllara değil, bu uzun dönemli eğilime bakarak iklimdeki değişimi değerlendirir.","P26")
# 40
def _p27(ax):
    kol=[((-3.0,1.35),"İnceler:","Uzun yıllar boyunca görülen\nhava olaylarının ortalaması"),((3.0,1.35),"Uzmanına denir:","X"),
         ((-3.0,-1.35),"Kullandığı kanıtlar:","Ağaç halkaları, buz karotları,\nistasyon kayıtları"),((3.0,-1.35),"Yararlandığı bilimler:","Fizik, kimya, biyoloji,\ncoğrafya, matematik")]
    for (x,y),bas,t in kol:
        ax.plot([0,x*.75],[0,y*.75],c="#757575",lw=1.2,zorder=1)
        ax.text(x,y,bas+"\n"+t,ha="center",va="center",fontsize=8.6 if t!="X" else 11,weight="bold" if t=="X" else "normal",bbox=dict(boxstyle="round,pad=.45",fc="#e3f2fd",ec="#1565c0"),zorder=3)
    ax.text(0,0,"İklim bilimi\n(klimatoloji)",ha="center",va="center",fontsize=11,weight="bold",bbox=dict(boxstyle="round,pad=.5",fc="#fff59d",ec="#f9a825",lw=1.5),zorder=4)
    ax.set_xlim(-5,5); ax.set_ylim(-2.1,2.1); ax.axis("off")
GEM["P70"]=("""One panel: the empty work desk of a scientist seen from slightly above, natural colours, realistic, bright office. On the desk, clearly separated from each other: a clear cylindrical piece of glacier ice with faint horizontal layers lying in an insulated foam box; a flat round tree trunk slice with many visible growth rings; a tall glass jar holding a column of lake mud with distinct coloured layers; a magnifying glass; a small globe; a computer screen showing one single long wavy line that rises slowly from left to right on a plain background. No people, no name plate, no rock samples, no telescopes, no umbrellas, no sun or cloud icons, no readable text, no numbers, no letters.""",[])
q("kavram_tanima","görselli","kolay",
"Bilim merkezini gezen öğrenciler, \"Bu masada kim çalışıyor?\" adlı bir köşede boş bir çalışma masası görüyor. Masadaki eşyaların ortak yönünden yola çıkarak uzmanın kim olduğunu bulmaya çalışıyorlar.\n\n**Bu masada çalışan uzmanın unvanı aşağıdakilerden hangisidir?**",
["Klimatolog","Meteorolog","Jeolog","Arkeolog"],
[None,"İklim araştırmasını hava tahminiyle karıştırır; meteorolog buz ve ağaç örnekleriyle değil, o günlerin ölçümleriyle çalışır.",
 "Katmanlı örnekleri kayaç katmanı sanır; masada kayaç değil, buz, ağaç halkası ve göl çamuru vardır.",
 "Geçmişi araştıran her uzmanı arkeolog sanır; masada insanların yaptığı eşyalar değil, doğal iklim kanıtları vardır."],
"Masadaki buz karotu, ağaç halkaları ve göl çamuru geçmişteki yağış ve sıcaklık koşullarını saklayan doğal kanıtlardır; ekrandaki uzun çizgi de uzun dönemli bir değişimi gösterir. Eşyaların ortak yönü iklimin uzun dönemde incelenmesidir. Bu alanda çalışan uzmana klimatolog (iklim bilimci) denir.","P70",kurgu="KG3",islev="Öğrenci uzmanın hangi kanıtlarla çalıştığı bilgisini yalnız görselden alır.")
# 41
GEM["P28"]=("""Two panels side by side, natural colours, realistic. Panel 1: an old, yellowed, hand-written weather logbook lying open on a wooden desk in an archive, with neat columns of faded ink handwriting (illegible, no readable words or numbers), a magnifying glass and a pair of cotton gloves next to it. Panel 2: a young researcher at a computer in a bright modern office typing values from a similar old logbook into a spreadsheet on the screen (the screen shows a grid of cells and a line chart, no readable text). No readable text, no numbers.""",[])
q("neden_sonuc","görselli","orta",
"Bir meteoroloji arşivinde, 1900'lü yılların başında elle tutulmuş hava gözlem defterleri bulunuyor. İklim bilimciler bu defterlerdeki ölçümleri tek tek bilgisayara aktarıyor.\n\n**İklim bilimcilerin bu zahmetli işi yapmalarının temel nedeni aşağıdakilerden hangisidir?**",
["Kayıtların süresini uzatıp uzun dönemli değişimleri inceleyebilmek","Yarınki hava tahminini daha hızlı yapabilmek","Günümüzdeki istasyonların ölçüm yapmasına gerek bırakmamak","Defterlerin tutulduğu yıllarda yapılan hava tahminlerini düzeltmek"],
[None,"Yüz yıl önceki ölçümler yarının hava tahmininde kullanılmaz; uzun dönemli karşılaştırmalar için değerlidir.",
 "Eski kayıtlar bugünü kapsamaz; değişimi görmek için eski ve yeni ölçümler birlikte gerekir.",
 "Geçmiş günler için yeniden tahmin yapılmaz; defterlerdeki ölçümler uzun dönemli karşılaştırma için aktarılır."],
"İklimdeki değişimleri görmek için olabildiğince uzun süreyi kapsayan ölçüm kayıtlarına ihtiyaç vardır. Eski defterlerdeki ölçümler bilgisayara aktarıldığında veri dizileri yüz yıldan daha geriye uzar. Böylece iklim bilimciler bugünkü ortalamaları çok daha eski dönemlerle karşılaştırabilir.","P28",kurgu="KG17")
# 42
def _p29(ax):
    v=[4,6,11,15,19,24,28,27,22,16,10,6]
    ax.bar(AYLAR,v,color="#ffcc80",ec="#e65100",width=.6); ax.set_ylim(0,32); ax.set_ylabel("Ortalama sıcaklık (°C)",fontsize=8.5)
    ax.set_title("İLÇEMİZİN İKLİMİ\n(2023 yılı aylık ortalama sıcaklıkları)",fontsize=9.5,weight="bold"); ax.tick_params(axis="x",labelsize=8); ax.spines[["top","right"]].set_visible(False)
CIZ["P29"]=(_p29,(5,2.9))
q("hata_bulma","görselli","orta",
"Irmak, fen şenliği için \"İlçemizin İklimi\" başlıklı bir poster hazırlıyor. Posterdeki grafiği, ilçedeki istasyonun 2023 yılına ait aylık ortalama sıcaklıklarıyla çiziyor.\n\n**Öğretmenin Irmak'a önereceği en uygun düzeltme aşağıdakilerden hangisidir?**",
["Grafik iklimi göstermesi için en az 30 yıllık aylık ortalamalarla yeniden çizilmelidir.","Grafik yalnız Temmuz ayının değerini gösterecek biçimde sadeleştirilmelidir.","Grafik 2023 yerine yalnız 2024 yılının verileriyle çizilmelidir.","Grafikteki aylık ortalamalar yerine bir günün saatlik sıcaklıkları kullanılmalıdır."],
[None,"Tek bir ayın değeri iklimi göstermez; ayrıca sorun ayların sayısında değil, verinin tek bir yıla ait olmasındadır.",
 "2024 de tek bir yıldır; bir yılı başka bir yılla değiştirmek sorunu çözmez.",
 "Bir günün saatlik değerleri hava durumunu gösterir; iklimden daha da uzaklaşılır."],
"Posterin başlığı iklimden söz ederken grafik yalnız 2023 yılına aittir; tek bir yılın değerleri o yılın hava koşullarını yansıtır ve olağan dışı olabilir. İklimi göstermek için en az 30 yıllık aylık ortalamalar kullanılmalıdır; bu ortalamaları iklim bilimciler meteoroloji kayıtlarından hesaplar.","P29")
# 43
CIZ["P73"]=tablo(["Kaynak","Kapsadığı dönem","Ayırt edilebilen\nen kısa süre"],[["1. İstasyon defterleri","1930-2024","1 gün"],["2. Göl tabanı çamuru","Son 8000 yıl","Yaklaşık 100 yıl"],["3. Yaşlı ardıç ağacının halkaları","1650-2024","1 yıl"],["4. Arşivdeki hasat defterleri","1790-1840","1 yıl"],["5. Uydu görüntüleri","1979-2024","1 gün"]],gen=(6.6,2.7))
q("siniflandirma","tablolu","orta",
"Endonezya'daki Tambora Yanardağı 1815'te patladı; ertesi yıl birçok ülkede \"yazsız yıl\" olarak anıldı. İklim bilimci Defne, Anadolu'da 1816 yılının önceki yıllardan farklı geçip geçmediğini araştırmak için elindeki kaynakları bir tabloda topluyor.\n\n**Defne, 1816 yılını tek başına incelemek için tablodaki kaynaklardan hangilerini kullanabilir?**",
["3 ve 4","2, 3 ve 4","1 ve 5","Yalnız 3"],
[None,"1816'yı kapsayan bütün kaynakları seçer; göl çamurunda yaklaşık 100 yıl birbirinden ayrılamadığı için tek bir yıl incelenemez.",
 "En ayrıntılı ölçümleri seçer; bu kaynaklar 1930 ve 1979'da başladığı için 1816 hakkında bilgi vermez.",
 "Yalnız doğal kanıtları geçerli sayar; 1790-1840 arasındaki yıllık hasat defterleri de 1816'yı tek başına gösterir."],
"Kaynağın iki koşulu birden sağlaması gerekir: 1816'yı kapsamalı ve yılları tek tek ayırt edebilmelidir. Ardıç halkaları (1650-2024) ve hasat defterleri (1790-1840) iki koşulu da sağlar. Göl çamuru dönemi kapsar ama ancak yaklaşık 100 yıllık dilimleri ayırır; istasyon ve uydu kayıtları ise 1816'dan çok sonra başlar.","P73",kurgu="KG8",islev="Öğrenci kaynakların kapsadığı dönem ve ayrıntı bilgisini yalnız görselden alır.")
# 44
GEM["P31"]=("""One panel: a school garden on a clear day with a small fenced automatic weather station: a white louvered instrument box on legs, a mast with a wind vane and cup anemometer, a cylindrical rain gauge and a small solar panel. Three middle-school students in casual clothes stand next to it; one reads the box, one writes in a notebook, one holds a tablet. School building in the background. Natural colours, realistic. No readable text, no numbers.""",[])
q("deney_tasarimi","görselli","kolay",
"Bir ortaokulun bahçesine otomatik bir hava istasyonu kuruluyor. Fen kulübü, topladığı verilerin yıllar sonra iklim bilimcilerin araştırmalarında kullanılabilmesini istiyor.\n\n**Kulübün izlemesi gereken en uygun veri toplama planı hangisidir?**",
["Her gün aynı saatte, istasyonu taşımadan ölçüm yapıp kayıtları yıllarca saklamak","İstasyonu her ay bahçenin farklı bir köşesine taşıyıp ölçüm yapmak","Yalnız hava güneşli olduğunda ölçüm yapıp yağmurlu günleri kaydetmemek","Bir hafta boyunca saat başı ölçüm yapıp sonra ölçümleri bırakmak"],
[None,"İstasyonun yerinin değişmesi ölçümleri etkiler; farklar iklimden değil konumdan kaynaklanabilir.",
 "Yalnız güneşli günlerin kaydedilmesi ortalamaları yanıltır; bütün günler kaydedilmelidir.",
 "Bir haftalık yoğun ölçüm yalnız o haftanın havasını gösterir; iklim araştırmaları için uzun süreli kayıt gerekir."],
"İklim araştırmalarında kullanılabilecek verilerin uzun yıllar boyunca, aynı yerde, aynı aletlerle ve aynı saatlerde düzenli olarak toplanması gerekir. Böylece zamanla görülen farkların ölçüm yönteminden değil, iklimdeki değişimden kaynaklandığından emin olunabilir.","P31",kurgu="KG11")
# 45
q("varsayim","bağlam","zor",
"İklim bilimciler bir iklim modelini gelecek için kullanmadan önce sınar: Modeli 1900 yılının koşullarıyla başlatır ve 1900-2020 arasında ölçülen sıcaklıkları ne kadar doğru hesapladığına bakarlar. Geçmişi doğru hesaplayan modelin gelecek tahminlerine daha çok güvenirler.\n\n**İklim bilimcilerin bu yaklaşımı aşağıdaki varsayımlardan hangisine dayanır?**",
["İklimi yöneten fiziksel süreçler gelecekte de geçmişte olduğu gibi işleyecektir.","Gelecekte hiçbir yıl geçmişteki yıllardan sıcak olmayacaktır.","1900 yılından önce Dünya'nın iklimi yoktu.","Bir model geçmişi doğru hesaplıyorsa yarınki hava durumunu da kesin olarak bilir."],
[None,"Model geleceğin geçmişle aynı olacağını varsaymaz; yalnız aynı fiziksel süreçlerin işleyeceğini varsayar.",
 "İklim 1900'den çok önce de vardı; 1900 yalnız modelin başlangıç yılı olarak seçilmiştir.",
 "İklim modelleri uzun dönemli ortalamaları hesaplar; tek bir günün havasını kesin olarak tahmin etmez."],
"Model, ısınma, buharlaşma, rüzgârlar gibi süreçleri fizik yasalarıyla hesaplar. Geçmişi doğru hesaplayan bir model, bu süreçleri iyi temsil ediyor demektir. Bu modelin gelecek tahminlerine güvenmek, aynı fiziksel süreçlerin gelecekte de işleyeceği varsayımına dayanır.")
# 46
q("karsilastirma","uzun şıklı","kolay",
"Bir ansiklopedi, meteoroloji ile iklim bilimini aynı sayfada tanıtacak. Editör, iki bilim dalını karşılaştıran tek bir cümle yazılmasını istiyor.\n\n**Editörün kullanabileceği bilimsel olarak doğru cümle aşağıdakilerden hangisidir?**",
["İkisi de atmosferi inceler; meteoroloji kısa süreli hava olaylarıyla, iklim bilimi ise uzun yılların ortalamaları ve bu ortalamalardaki değişimlerle ilgilenir.",
 "Meteoroloji uzun yılların ortalamalarını, iklim bilimi ise yalnız yarının hava durumunu inceler.",
 "İklim bilimi ve meteoroloji aynı bilim dalının iki farklı adıdır; ikisi de yalnız günlük hava tahmini yapar.",
 "Meteoroloji atmosferi, iklim bilimi ise yalnız okyanusları inceler; bu yüzden iki dal arasında hiçbir ilişki yoktur."],
[None,"Kavramlar ters eşleştirilmiştir; kısa süreli hava olaylarını meteoroloji, uzun yıllık ortalamaları iklim bilimi inceler.",
 "İki dal farklıdır; iklim bilimi günlük tahmin değil, uzun dönemli iklim araştırması yapar.",
 "İklim bilimi atmosferi de inceler ve meteorolojinin ölçümlerinden yararlanır; iki dal yakından ilişkilidir."],
"Meteoroloji ve iklim bilimi atmosferi inceleyen, birbirine yakın iki bilim dalıdır. Meteoroloji kısa süreli hava olaylarını inceler ve hava tahmini yapar; iklim bilimi ise uzun yıllara ait ortalamaları, geçmiş iklimleri ve iklimdeki değişimleri araştırır.")
# 47
def _p32(ax):
    y=[str(i) for i in range(2015,2025)]; v=[380,520,410,470,300,560,440,390,500,430]
    ax.bar(y,v,color="#90caf9",ec="#1565c0",width=.6); ax.axhline(450,c="#c62828",ls="--",lw=1.4); ax.text(-.4,650,"- - -  30 yıllık ortalama: 450 mm",ha="left",fontsize=8.5,color="#c62828")
    for i,x in enumerate(v): ax.text(i,x+12,str(x),ha="center",va="bottom",fontsize=8,zorder=5,bbox=dict(fc="white",ec="none",pad=.2))
    ax.set_ylim(0,690); ax.set_ylabel("Yıllık toplam yağış (mm)",fontsize=8.5); ax.tick_params(axis="x",labelsize=8.5); ax.spines[["top","right"]].set_visible(False)
CIZ["P32"]=(_p32,(5.4,2.8))
q("veri_yorumlama","grafikli","kolay",
"Eskişehir'deki istasyonun 2015-2024 yıllarına ait yıllık toplam yağışları, aynı istasyonun 30 yıllık ortalamasıyla birlikte bir grafikte gösterilmiştir.\n\n**Grafikteki on yılın kaçında yıllık yağış 30 yıllık ortalamanın altında kalmıştır?**",
["6","4","5","7"],
[None,"Ortalamanın üstünde kalan yıllar (2016, 2018, 2020, 2023) sayılmıştır; soru altında kalan yılları sormaktadır.",
 "440 ve 430 mm gibi ortalamaya yakın değerlerden biri gözden kaçmıştır; bu yıllar da 450 mm'nin altındadır.",
 "470 mm ortalamanın üstündedir; 2018 yılı altında kalan yıllara eklenmemelidir."],
"Ortalamanın (450 mm) altında kalan yıllar 2015 (380), 2017 (410), 2019 (300), 2021 (440), 2022 (390) ve 2024'tür (430); toplam 6 yıl. 2016, 2018, 2020 ve 2023'te yağış ortalamanın üstündedir. Tek tek yılların ortalamadan sapması olağandır; iklim bilimciler değişimi uzun dönemli ortalamalarla değerlendirir.","P32",sira=True,dogru="6")
# 48
def _p33(ax):
    y=np.arange(1960,2021,5); L=[2400,2390,2370,2350,2300,2240,2170,2090,2000,1900,1800,1690,1580]; Tm=[8.1,8.0,8.2,8.3,8.5,8.7,9.0,9.2,9.5,9.8,10.0,10.3,10.6]
    ax.plot(y,L,"-o",ms=3.5,c="#1565c0"); ax.set_ylabel("Buzulun uzunluğu (m)",color="#1565c0",fontsize=8.5); ax.tick_params(axis="y",colors="#1565c0",labelsize=8); ax.set_ylim(1400,2500)
    a2=ax.twinx(); a2.plot(y,Tm,"-s",ms=3.5,c="#c62828"); a2.set_ylabel("Yaz ortalama sıcaklığı (°C)",color="#c62828",fontsize=8.5); a2.tick_params(axis="y",colors="#c62828",labelsize=8); a2.set_ylim(7.5,11)
    import matplotlib.ticker as mt; a2.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    ax.set_xlabel("Yıl"); ax.grid(alpha=.25)
CIZ["P33"]=(_p33,(5.4,3.0))
q("hipotez_sinama","grafikli","zor",
"Dağ buzullarını izleyen bir klimatolog, \"Bu dağ buzulunun kısalmasının başlıca nedeni yaz sıcaklıklarının artmasıdır.\" hipotezini sınamak için buzulun uzunluğunu ve buzulun yakınındaki istasyonun yaz ortalama sıcaklıklarını aynı grafikte gösteriyor.\n\n**Grafik bu hipotez hakkında ne söyler?**",
["Hipotezi destekler; yaz sıcaklıkları arttıkça buzul kısalmıştır, ancak kar yağışı gibi başka etkenler de incelenmelidir.","Hipotezi çürütür; buzul yıllar içinde uzamıştır.","Hipotezi kesin olarak kanıtlar; başka hiçbir etkenin incelenmesine gerek yoktur.","Hipotez hakkında bilgi vermez; çünkü grafikte sıcaklık verisi yoktur."],
[None,"Grafikte buzulun uzunluğu 2400 m'den 1580 m'ye düşmüştür; buzul kısalmıştır.",
 "İki değişkenin birlikte değişmesi güçlü bir destek sağlar; ancak buzulun beslendiği kar yağışı gibi başka etkenler de incelenmeden kesin hüküm verilmez.",
 "Grafiğin sağ ekseninde yaz ortalama sıcaklığı verilmiştir."],
"1960-2020 arasında yaz ortalama sıcaklığı yaklaşık 8 °C'den 10,6 °C'ye yükselmiş, buzulun uzunluğu ise 2400 m'den 1580 m'ye düşmüştür. Sıcaklık artışının hızlandığı 1980'lerden sonra buzul da daha hızlı kısalmıştır. Bu, hipotezi destekler; ancak iklim bilimci kar yağışındaki değişimler gibi diğer etkenleri de inceleyerek sonucunu güçlendirmelidir.","P33")
# 49
def _p34(ax):
    k=[("Ece","Klimatolog, yarın yağmur yağıp\nyağmayacağını söyleyen uzmandır."),("Onur","Klimatolog, uzun yıllara ait verileri\ninceleyerek iklimi araştıran uzmandır."),("Selin","Klimatoloji yalnız sıcaklıkla ilgilenir;\nyağışı ve rüzgârı incelemez.")]
    for i,(ad,t) in enumerate(k):
        y=2-i
        ax.add_patch(Circle((.35,y),.28,fc="#ffe0b2",ec="#8d6e63")); ax.text(.35,y-.48,ad,ha="center",fontsize=9,weight="bold")
        ax.text(1.0,y,t,fontsize=8.8,va="center",bbox=dict(boxstyle="round,pad=.45",fc="#f3e5f5",ec="#6a1b9a"))
    ax.set_xlim(0,6.2); ax.set_ylim(-.8,2.5); ax.set_aspect("equal"); ax.axis("off")
GEM["P71"]=("""Three panels side by side, natural colours, realistic, the same type of small automatic weather station (white louvered box on a pole) placed in three different spots of the same town on the same sunny day. Panel 1: the station stands on a dark asphalt rooftop right next to several air-conditioner outdoor units blowing toward it. Panel 2: the station stands in the middle of a wide open flat grassy field, with a low fence around it and no buildings or trees nearby. Panel 3: the station stands under the dense branches of a large tree, pressed close to a stone wall, in deep shade. No people, no thermometers with visible readings, no readable text, no numbers, no letters.""",["1","2","3"])
q("gorus_degerlendirme","görselli","kolay",
"Bir ilçede uzun yıllar iklim verisi toplamak için üç ayrı yere aynı model istasyon kurulmuş. Üç öğrenci istasyonların yerlerini inceleyip görüşünü söylüyor.\n\nEce: \"1. istasyon çevresindeki cihazlar yüzünden havayı olduğundan sıcak gösterebilir.\"\nOnur: \"2. istasyonun ölçümleri çevresindeki ısı kaynaklarından ve gölgeden daha az etkilenir.\"\nSelin: \"Üçü de aynı ilçede olduğu için kayıtları birbirinin yerine kullanılabilir.\"\n\n**Bir iklim bilimci hangi öğrencilerin görüşüne katılır?**",
["Ece ve Onur","Yalnız Onur","Onur ve Selin","Ece ve Selin"],
[None,"Açık alanı doğru değerlendirir ama klima cihazlarının ve koyu zeminin 1. istasyonu ısıttığını gözden kaçırır.",
 "Aynı ilçede ölçülen sıcaklıkların her yerde eşit çıkacağını sanır; istasyonun çevresi ölçümü değiştirir.",
 "1. istasyonun yanıltacağını kabul eder ama yine de kayıtların birbirinin yerine geçeceğini söyleyen Selin'e katılır; iki görüş çelişir."],
"1. istasyon koyu zeminli bir çatıda, sıcak hava üfleyen cihazların yanındadır; sıcaklığı yüksek gösterebilir (Ece doğru). 2. istasyon açık bir çimenliktedir ve çevresinde ısı kaynağı ya da gölge yoktur (Onur doğru). 3. istasyon ağaç gölgesindedir. Yerleri farklı olduğu için ölçümleri birbirinin yerine kullanılamaz (Selin yanlış). İklim araştırmasında istasyonun yeri sonucu etkilememelidir.","P71",kurgu="KG11",islev="Öğrenci istasyonların çevresindeki koşullar bilgisini yalnız görselden alır.")
# 50
def _p35(ax):
    y=np.arange(1700,2001); rng=np.random.default_rng(8)
    base=480+40*np.sin((y-1700)/23)+25*np.sin((y-1700)/7.3)+rng.normal(0,30,len(y))
    base[(y>=1870)&(y<=1880)]-=120
    ax.plot(y,base,c="#8d6e63",lw=1,label="Ağaç halkalarından hesaplanan yağış")
    m=(y>=1930); olc=base[m]+rng.normal(0,12,m.sum()); ax.plot(y[m],olc,c="#1565c0",lw=1,label="İstasyonda ölçülen yağış")
    ax.set_ylim(250,650); ax.set_xlabel("Yıl"); ax.set_ylabel("Yıllık yağış (mm)",fontsize=8.5); ax.legend(fontsize=7.5,loc="upper left"); ax.grid(alpha=.25)
CIZ["P35"]=(_p35,(5.6,2.9))
q("grafik_yorumlama","grafikli","zor",
"Ağaç halkalarıyla çalışan bir iklim bilimci, bir bölgenin 1700-2000 yılları arasındaki yıllık yağışlarını hesaplıyor. Bölgedeki istasyon 1930'da kurulduğu için 1930-2000 arasında ölçülen yağışları da aynı grafikte gösteriyor.\n\n**İki çizginin 1930-2000 arasında birbirine çok yakın olması iklim bilimciye ne gösterir?**",
["Halkalardan yapılan hesaplara 1930 öncesi için de güvenilebileceğini","1930'dan önce bölgede hiç yağış düşmediğini","İstasyonun 1930'dan önce de ölçüm yaptığını","Ağaç halkalarının yalnız 1930'dan sonra oluştuğunu"],
[None,"Grafikte 1700-1930 arasında da yağış değerleri vardır; bu değerler ağaç halkalarından hesaplanmıştır.",
 "İstasyon 1930'da kurulmuştur; daha önceki değerler ölçüm değil, ağaç halkalarından yapılan hesaplamadır.",
 "Ağaçlar her yıl halka oluşturur; halkalar 1700'lerden beri vardır ve grafik bu halkalardan hesaplanmıştır."],
"İki çizginin ölçüm yapılan dönemde (1930-2000) birbirine çok yakın olması, ağaç halkalarından yapılan hesapların gerçek ölçümlerle uyuştuğunu gösterir. Böylece iklim bilimci, istasyonun bulunmadığı 1700-1930 dönemi için de ağaç halkalarına güvenerek kurak ve yağışlı dönemleri, örneğin 1870'lerdeki kuraklığı belirleyebilir.","P35",kurgu="KG3",islev="Öğrenci iki yağış çizgisinin uyumu bilgisini yalnız görselden alır.")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
CIZ["P36"]=halka_kesit([.45,.42,.4,.38,.13,.36,.35,.34,.33,.12,.32,.31,.3,.3,.11,.3],isaret={2:"Z",7:"Y",12:"X"},tohum=9,gen=(4.4,3.8))
o("deney_tasarimi","orta",
"Bir köyde 2024 sonbaharında fırtınada devrilen yaşlı bir ceviz ağacının gövde kesiti okula getiriliyor. Fen kulübü, kesitteki X, Y ve Z ile gösterilen ince halkalardan yararlanarak köyün geçmişteki kurak yıllarını araştırmak istiyor. Köyün yakınındaki meteoroloji istasyonu 1990'dan beri yağış ölçmektedir.",
[("X, Y ve Z halkalarının hangi yıllarda oluştuğunu nasıl belirleyeceklerini adım adım yazınız.","Ağaç 2024 sonbaharında devrildiği için en dıştaki tam halka 2024'e aittir. Kabuktan içe doğru halkalar tek tek sayılır: dıştan 2. halka (Z) 2023, 7. halka (Y) 2018, 12. halka (X) 2013 yılına aittir.",3,
  "Sayımın dıştan ve 2024'ten başlayacağını yazıp yıllardan en az ikisini doğru bulan cevap 2 puan; yalnız yöntemi doğru tarif eden cevap 1 puan."),
 ("İnce halkaların kurak yılları gösterip göstermediğini sınamak için hangi verinin nasıl kullanılacağını açıklayınız.","1990'dan sonraki halka genişlikleri, istasyonda aynı yıllarda ölçülen yıllık yağışlarla karşılaştırılır. İnce halkaların oluştuğu yıllarda (2013, 2018, 2023) yağışın da az olduğu görülürse halka genişliği ile yağış arasındaki ilişki doğrulanmış olur.",2,
  "İstasyon verisini kullanacağını yazıp aynı yıllarla nasıl karşılaştıracağını açıklamayan cevap 1 puan."),
 ("Araştırmayı daha güvenilir yapmak için incelenen ağaç sayısının nasıl değiştirilmesi gerektiğini nedeniyle yazınız.","Aynı bölgeden çok sayıda ağacın halkaları incelenmelidir. Tek bir ağacın halkası hastalık, böcek ya da gölgede kalma gibi ağaca özgü nedenlerle de incelebilir; birçok ağaçta aynı yılın halkası inceyse bunun nedeni büyük olasılıkla bölgesel bir kuraklıktır.",2,
  "Daha çok ağaç incelenmesi gerektiğini yazıp nedenini açıklamayan cevap 1 puan.")],"P36")
# O2
CIZ["P37"]=tablo(["Ay","1961-1990 ortalaması (°C)","1991-2020 ortalaması (°C)"],[["Ocak","−0,4","0,3"],["Nisan","10,9","11,4"],["Temmuz","23,0","24,3"],["Ekim","12,7","13,1"]],gen=(6.4,1.9))
o("veri_yorumlama","orta",
"Ankara'daki bir istasyonun kayıtlarını inceleyen iklim bilimci, dört ayın iki farklı 30 yıllık dönemdeki ortalama sıcaklıklarını bir tabloda karşılaştırıyor.",
[("İki dönem arasındaki artışın en fazla olduğu ayı belirleyip artış değerini hesaplayınız.","Temmuz ayında; artış 24,3 − 23,0 = 1,3 °C'dir.",2,
  "Ayı doğru bulup artışı hesaplamayan ya da yanlış hesaplayan cevap 1 puan."),
 ("Bir öğrenci \"2023 Temmuz'u çok serin geçti, demek ki tablo yanlış.\" diyor. Bu düşünceyi değerlendiriniz.","Düşünce doğru değildir. Tek bir Temmuz ayının serin geçmesi kısa süreli bir hava durumudur; tablo ise 30'ar yıllık ortalamaları karşılaştırır. Tek bir ay 30 yıllık ortalamayı belirgin biçimde değiştirmez.",2,
  "Düşüncenin yanlış olduğunu yazıp gerekçede tek ay ile 30 yıllık ortalama farkını açıklamayan cevap 1 puan."),
 ("Bu tabloyu hazırlamanın neden meteoroloğun değil, iklim bilimcinin işi olduğunu açıklayınız.","Çünkü tablo uzun yıllara ait ortalamaları ve bu ortalamalardaki değişimi gösterir; bu iklim biliminin konusudur. Meteorolog ise kısa süreli hava olaylarını inceleyip hava tahmini yapar.",3,
  "İklim bilimcinin uzun yıllık ortalamalarla çalıştığını yazıp meteorologla farkı belirtmeyen cevap 2 puan; yalnız \"iklimle ilgili\" diyen cevap 1 puan.")],"P37")
# O3
def _p38(ax):
    d=[0,500,1000,1500,2000,2500,3000]; a=[0,20,60,120,200,350,700]
    ax.plot(d,a,"-o",c="#1565c0",ms=4); ax.set_xlabel("Buz karotundaki derinlik (m)"); ax.set_ylabel("Buzun yaşı (bin yıl)"); ax.grid(alpha=.3)
    for x,yv in zip(d,a): ax.text(x+40,yv+15,str(yv),fontsize=8)
    ax.set_xlim(-100,3300); ax.set_ylim(-20,780)
CIZ["P38"]=(_p38,(5,2.9))
o("grafik_yorumlama","zor",
"Antarktika'da çalışan uluslararası bir iklim bilimi ekibi, 3000 m derinliğe kadar çıkardığı buz karotunun farklı derinliklerdeki yaşını katman sayımı ve başka yöntemlerle belirleyip bir grafikte gösteriyor.",
[("2000 m derinlikteki buzun yaklaşık kaç yıl önce oluştuğunu grafikten belirleyiniz.","Yaklaşık 200 bin yıl önce; grafikte 2000 m derinlik 200 bin yıla karşılık gelir.",2,
  "Değeri doğru okuyup birimini (bin yıl) yazmayan ya da \"200 yıl\" yazan cevap 1 puan."),
 ("Karotun ilk 500 metresi yaklaşık 20 bin yılı, son 500 metresi (2500-3000 m) ise yaklaşık 350 bin yılı kapsar. Bu farkın nedenini açıklayınız.","Derindeki eski katmanlar, üstlerinde biriken kalın buzun ağırlığıyla sıkışıp incelmiştir. Bu yüzden derinlerde aynı kalınlıktaki bir buz parçası çok daha fazla yıla ait katman içerir.",3,
  "Sıkışmadan söz edip katmanların incelmesiyle yıl sayısı arasındaki ilişkiyi kurmayan cevap 2 puan; yalnız \"derin buz daha eskidir\" diyen cevap 1 puan."),
 ("Bu karot, iklim bilimcilerin hangi sorularına cevap aramasına yardımcı olabilir? İki örnek yazınız.","Örneğin: Son 700 bin yılda buzul dönemleri ne sıklıkla yaşandı? Geçmişte havadaki karbondioksit miktarı nasıl değişti ve bu değişim sıcaklıkla nasıl ilişkiliydi?",3,
  "Geçmiş iklimle ilgili geçerli tek bir soru yazan cevap 2 puan; günlük hava tahminiyle ilgili sorular puan almaz.")],"P38")
# O4
CIZ["P39"]=kartlar([("A","Saat 07.00: Gece boyunca gelen uydu görüntülerini ve istasyon ölçümlerini inceler. Saat 10.00: Öğleden sonra için sağanak yağış uyarısı hazırlar."),
                    ("B","Pazartesi: Bölgenin 1950'den bu yana sıcaklık kayıtlarını düzenler. Çarşamba: Ağaç halkası verileriyle geçmiş kuraklıkları karşılaştırır. Cuma: İklim modeli sonuçlarını raporlar.")],sutun=2,gen=(6.2,2.3),gen_k=3.2,yuk=1.8,sar=34,fs=9)
o("karsilastirma","kolay",
"Aynı kurumda çalışan iki uzmanın bir haftalık çalışma notları kartlara yazılmıştır. Uzmanlardan biri meteorolog, diğeri iklim bilimcidir.",
[("A ve B kartlarındaki uzmanların mesleklerini yazınız.","A meteorolog, B iklim bilimcidir (klimatolog).",2,
  "Yalnız birini doğru yazan cevap 1 puan."),
 ("İki uzmanın çalışmalarını \"inceledikleri süre\" ve \"amaç\" bakımından karşılaştırınız.","Meteorolog birkaç saat ile birkaç günlük süreyi inceler ve yakın gelecekteki hava olaylarını tahmin etmeyi amaçlar. İklim bilimci onlarca, yüzlerce yılı inceler; bölgenin iklimini, geçmişteki ve gelecekteki iklim değişimlerini anlamayı amaçlar.",3,
  "Süre ve amaç ölçütlerinden yalnız birini iki uzman için doğru karşılaştıran cevap 2 puan; yalnız bir uzman için yazan cevap 1 puan."),
 ("İki uzmanın da kullanabileceği ortak bir veri kaynağı yazınız.","Meteoroloji istasyonlarının ölçümleri (ya da uydu ölçümleri); meteorolog güncel ölçümleri, iklim bilimci aynı ölçümlerin uzun yıllık kayıtlarını kullanır.",2,
  "Ortak kaynağı doğru yazıp nasıl farklı kullanıldığını belirtmeyen cevap 1 puan.")],"P39")
# O5
def _p40(ax):
    ax.add_patch(FancyBboxPatch((0,0),10,5.3,boxstyle="round,pad=.1",fc="#fffde7",ec="#f9a825",lw=1.6))
    ax.text(5,4.9,"KLİMATOLOJİ NEDİR?",ha="center",fontsize=11,weight="bold",color="#e65100")
    sat=["1. Klimatoloji, kısa süreli hava olaylarını inceleyen bilim dalıdır.","2. Klimatoloji alanında çalışan uzmana meteorolog denir.",
         "3. Klimatologlar geçmiş iklimi ağaç halkaları ve buz karotlarıyla araştırır.","4. Klimatologlar gelecekteki iklimi tahmin etmek için iklim modelleri kullanır.",
         "5. Klimatologlar yalnız son 10 yılın verileriyle çalışır."]
    for i,t in enumerate(sat): ax.text(.35,4.1-i*.85,t,fontsize=8.6,va="center")
    ax.set_xlim(-.2,10.2); ax.set_ylim(-.2,5.5); ax.axis("off")
CIZ["P40"]=(_p40,(6,3.1))
o("hata_bulma","orta",
"Okulun bilim panosu için klimatolojiyi tanıtan bir bilgi kartı hazırlanıyor. Kartı kontrol eden fen öğretmeni bazı cümlelerde bilimsel hata olduğunu fark ediyor.",
[("Karttaki hatalı cümlelerin numaralarını yazınız.","1, 2 ve 5 numaralı cümleler hatalıdır.",3,
  "Hatalı cümlelerden ikisini doğru bulan cevap 2 puan, birini doğru bulan cevap 1 puan; doğru bir cümleyi hatalı sayan cevaptan 1 puan düşülür."),
 ("Hatalı cümleleri bilimsel olarak doğru hâle getirerek yeniden yazınız.","1. Klimatoloji, uzun yıllar boyunca görülen hava olaylarının ortalamasını yani iklimi inceleyen bilim dalıdır. 2. Klimatoloji alanında çalışan uzmana klimatolog (iklim bilimci) denir. 5. Klimatologlar en az 30 yıllık verilerle, hatta yüzlerce ve binlerce yıllık doğal kanıtlarla çalışır.",4,
  "Üç cümlenin tamamını doğru düzelten cevap 4 puan; ikisini doğru düzelten cevap 3 puan; birini doğru düzelten cevap 1 puan.")],"P40")
# O6
def _p41(ax):
    y=np.arange(1900,2021); rng=np.random.default_rng(4)
    olc=np.where(y<1970,-.2+.003*(y-1900),-.0+.02*(y-1970))+rng.normal(0,.07,len(y))
    m1=np.where(y<1970,-.2+.003*(y-1900),.0+.019*(y-1970))+rng.normal(0,.03,len(y))
    m2=np.where(y<1970,-.2+.003*(y-1900),.0+.001*(y-1970))+rng.normal(0,.03,len(y))
    ax.plot(y,olc,c="#212121",lw=1.4,label="Ölçülen")
    ax.plot(y,m1,c="#c62828",lw=1.6,ls="--",label="Model 1: doğal etkenler ve insan etkinlikleri")
    ax.plot(y,m2,c="#1565c0",lw=1.6,ls="--",label="Model 2: yalnız doğal etkenler")
    ax.set_xlabel("Yıl"); ax.set_ylabel("Sıcaklık farkı (°C)",fontsize=8.5); ax.legend(fontsize=7.5,loc="upper left"); ax.grid(alpha=.25)
CIZ["P41"]=vir((_p41,(5.6,3.0)))
o("model_benzetme","zor",
"İklim bilimciler, iklim modellerini geçmişe uygulayarak sınar. Bir çalışmada 1900-2020 arasında ölçülen küresel sıcaklık değişimi, iki farklı modelin hesapladığı değerlerle karşılaştırılmıştır. Model 1 güneş etkinliği ve volkan patlamaları gibi doğal etkenlerin yanında insan etkinliklerinden kaynaklanan sera gazlarını da hesaba katmış, Model 2 yalnız doğal etkenleri kullanmıştır.",
[("Hangi model ölçülen değişimi daha iyi canlandırmaktadır? Grafikten bir kanıtla açıklayınız.","Model 1. Özellikle 1970'ten sonra ölçülen sıcaklık artarken Model 1 de aynı artışı gösterir; Model 2 ise 1970'ten sonra neredeyse yatay kalır.",2,
  "Modeli doğru seçip grafikten kanıt göstermeyen cevap 1 puan."),
 ("İki model arasındaki farktan yararlanarak 1970'ten sonraki ısınmanın nedeni hakkında varılabilecek sonucu açıklayınız.","Yalnız doğal etkenlerle 1970 sonrası ısınma açıklanamamaktadır. İnsan etkinlikleriyle artan sera gazları eklendiğinde ölçümler canlandırılabildiği için bu ısınmada insan etkinliklerinin önemli bir payı olduğu düşünülür.",3,
  "Doğal etkenlerin yetmediğini yazıp insan etkinliklerinin payını belirtmeyen cevap 2 puan; yalnız \"modeller farklı\" diyen cevap 1 puan."),
 ("Gelecek tahminlerinde hangi modele daha çok güvenileceğini nedeniyle yazınız.","Model 1 geçmişte ölçülen değişimi doğru canlandırmıştır; iklimi etkileyen süreçleri daha iyi temsil ettiği düşünüldüğü için gelecek tahminlerine de daha çok güvenilir.",2,
  "Geçmişi doğru canlandırmasını gerekçe olarak yazıp bunu süreçleri iyi temsil etmesiyle ilişkilendirmeyen cevap 1 puan.")],"P41")
# O7
GEM["P42"]=("""Two panels side by side, each a satellite-style view from directly above of the same inland lake in a dry, brownish plain, same scale and framing. Panel 1 (older, year 1990): a large lake with deep blue water filling most of the picture, a small town at its edge, a few green fields. Panel 2 (recent, year 2020): the same lake shrunk to less than half of its area, with wide white salty dried shores where water used to be, and many more bright green circular and rectangular irrigated farm fields around it. Realistic colours. No text, no numbers, no labels.""",["1990","2020"])
o("gozlem_yorumlama","orta",
"Bir iç bölgedeki gölün 1990 ve 2020 yıllarında aynı mevsimde çekilmiş uydu görüntüleri karşılaştırılıyor. İki görüntü aynı ölçektedir.",
[("İki görüntü arasında göl ve çevresindeki değişimleri yazınız.","Gölün yüzölçümü yarıdan fazla küçülmüş, eski kıyılarda tuzlu kuru alanlar oluşmuştur. Gölün çevresindeki sulanan tarım alanları ise belirgin biçimde artmıştır.",2,
  "Değişimlerden yalnız birini yazan cevap 1 puan."),
 ("Bir öğrenci \"Göl yalnız iklim değiştiği için küçüldü.\" diyor. Bu yargının görüntülerle kanıtlanıp kanıtlanmadığını, görüntüdeki bir ayrıntıyı kullanarak değerlendiriniz.","Görüntüde göl çevresindeki sulanan tarlalar çoğalmıştır; gölden ya da onu besleyen kaynaklardan sulama için su çekilmesi de gölü küçültebilir. Bu yüzden küçülmenin nedeni yalnız iklim olarak kabul edilemez; farklı etkenler birlikte incelenmelidir.",3,
  "Başka bir etkenin de olabileceğini yazıp görüntüdeki tarım alanlarını kanıt olarak kullanmayan cevap 2 puan; yalnız \"emin olamayız\" diyen cevap 1 puan."),
 ("İklimin göldeki küçülmeye etkisini araştırmak için gereken en az iki veriyi yazınız.","Bölgenin 1990-2020 dönemindeki yıllık yağış ve sıcaklık kayıtlarına (buharlaşmayı etkileyen sıcaklık artışı dâhil), bunların daha önceki 30 yıllık ortalamalarla karşılaştırılmasına ve tarımda kullanılan su miktarına ilişkin verilere ihtiyaç duyar.",2,
  "Uzun yıllık yağış ya da sıcaklık verisinden yalnız birini yazan cevap 1 puan.")],"P42")
# O8 — deney tasarlatan
o("deney_tasarimi","zor",
"Fen kulübü, buzullarda her yıl biriken kar katmanlarının bir \"iklim arşivi\" oluşturduğunu modellemek istiyor. Elinde şeffaf uzun bir bardak, un, kakao, bir kaşık, bir pipet ve bir cetvel var. Kulüp, \"yağışlı\" yıllarda daha kalın, \"kurak\" yıllarda daha ince katman dökecek.",
[("Un ve kakao katmanlarının neyi temsil ettiğini ve bir \"yıl\"ın modelde nasıl gösterileceğini yazınız.","Un ve kakao katmanları buzulda biriken kar katmanlarını temsil eder. Bir yıl, bir un ve bir kakao katmanından oluşan bir çiftle gösterilir (buz karotlarındaki açık-koyu yıllık katman çiftleri gibi).",2,
  "Katmanların karı temsil ettiğini yazıp bir yılın katman çiftiyle gösterileceğini belirtmeyen cevap 1 puan."),
 ("Öğrenciler pipeti bardağa dikey olarak batırıp çıkarıyor. Bu işlemin neyi temsil ettiğini ve pipetteki örnekten kurak yılın nasıl bulunacağını açıklayınız.","Pipet, buzuldan karot çıkarılmasını temsil eder. Pipetteki katman çiftleri üstten (en genç yıl) aşağıya doğru sayılır; diğerlerinden belirgin biçimde ince olan çift kurak yılı gösterir.",3,
  "Pipetin karotu temsil ettiğini yazıp okuma yönünü ya da ince katmanın anlamını açıklamayan cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
 ("Modelin gerçek buzullardan farklı olduğu bir yönü yazınız.","Örneğin: Gerçek buzullarda katmanlar üstteki buzun ağırlığıyla zamanla sıkışıp incelir ve buza dönüşür; modelde bu sıkışma olmaz. Ya da gerçek buzda geçmiş havayı saklayan kabarcıklar vardır, modelde yoktur.",2,
  "Geçerli bir farkı yazıp açıklamayan cevap 1 puan.")])
# O9
GEM["P43"]=("""One panel: a remote polar research station on a vast flat white ice sheet under a pale blue sky: several connected modules on stilts, flags of several different countries (generic, no readable symbols) on poles outside, a drilling tent, snow vehicles, and a group of scientists in colourful polar suits working together carrying long boxes. Natural colours, realistic. No text, no numbers.""",[])
o("neden_sonuc","orta",
"Antarktika'daki bir araştırma istasyonunda farklı ülkelerden gelen iklim bilimciler birlikte buz karotu çıkarıyor. İstasyonda kış sıcaklıkları −60 °C'ye kadar düşüyor ve ulaşım yalnız yılın birkaç ayında mümkün oluyor.",
[("İklim bilimcilerin bu zor koşullarda çalışmayı göze almalarının nedenini açıklayınız.","Antarktika'daki buzullar yüz binlerce yıl boyunca kesintisiz biriken kar katmanlarından oluşur ve geçmiş havayı kabarcıklar içinde saklar. Bu kadar eski iklim kayıtlarına ulaşılabilecek yerler çok azdır.",3,
  "Buzulların çok eski iklim kaydı sakladığını yazıp kabarcıklardan ya da kesintisiz katmanlardan söz etmeyen cevap 2 puan; yalnız \"bilgi edinmek için\" diyen cevap 1 puan."),
 ("Bu çalışmalarda farklı ülkelerden iklim bilimcilerin birlikte çalışmasının iki yararını yazınız.","İklim bütün Dünya'yı ilgilendirdiği için veriler paylaşılarak küresel bir resim elde edilir. Çok pahalı ve zor olan sondaj çalışmalarının maliyeti ve iş yükü paylaşılır; farklı uzmanlıklar bir araya gelir.",2,
  "Geçerli tek bir yarar yazan cevap 1 puan."),
 ("Bu istasyonda yapılan buz karotu çalışmasıyla aynı istasyonda her gün yapılan hava gözlemlerinin amaçlarını karşılaştırınız.","Buz karotu çalışması geçmiş yüz binlerce yılın iklimini araştırır; uzun dönemli bir iklim çalışmasıdır. Günlük hava gözlemleri ise o günkü hava koşullarını kaydeder ve kısa süreli tahminlerde (ör. uçuşların güvenliği) kullanılır; uzun yıllar biriktiğinde iklim çalışmalarına da veri sağlar.",2,
  "Yalnız bir çalışmanın amacını doğru yazan ya da iki amacı karşılaştırmadan sıralayan cevap 1 puan.")],"P43")
# O10
def _p44(ax):
    lab=["1991-2020\n(ölçülen)","2041-2070\n(düşük salım)","2041-2070\n(yüksek salım)"]; v=[12,22,35]; c=["#90a4ae","#ffb74d","#e53935"]
    ax.bar(lab,v,color=c,ec="#333",width=.55)
    for i,x in enumerate(v): ax.text(i,x+.8,str(x),ha="center",fontsize=9.5)
    ax.set_ylabel("Yılda ortalama aşırı sıcak gün\n(en yüksek sıcaklık > 35 °C)",fontsize=8.3); ax.set_ylim(0,42); ax.tick_params(axis="x",labelsize=8.5); ax.spines[["top","right"]].set_visible(False)
CIZ["P44"]=(_p44,(4.8,2.9))
o("gunluk_yasam","orta",
"Bir büyükşehir belediyesi, 2050'li yıllara hazırlık için bir iklim bilimciden rapor istiyor. Raporda şehirde yılda ortalama kaç aşırı sıcak gün yaşandığı ve iklim modellerine göre gelecekte kaç gün yaşanabileceği gösterilmiştir.",
[("Raporu bir meteorolog değil de iklim bilimci hazırlamıştır. Bunun nedenini açıklayınız.","Rapor 30 yıllık ortalamaları ve onlarca yıl sonrasına ait iklim modeli tahminlerini içerir; bunlar iklim bilimcinin çalışma alanıdır. Meteorolog ise birkaç günlük hava tahminleri yapar.",2,
  "İklim bilimcinin uzun dönemle çalıştığını yazıp meteorologla farkı belirtmeyen cevap 1 puan."),
 ("Grafikte gelecek için iki ayrı değer verilmesinin nedenini açıklayınız.","Gelecekteki aşırı sıcak gün sayısı, insanların ne kadar sera gazı salacağına bağlıdır. İklim bilimciler bu yüzden farklı salım senaryoları için ayrı hesaplar yapar; salım düşük olursa artış daha az olur.",2,
  "Senaryolardan söz edip sera gazı salımıyla ilişkilendirmeyen cevap 1 puan."),
 ("Belediyenin bu rapora dayanarak alabileceği iki önlem öneriniz ve önerilerinizi raporla ilişkilendiriniz.","Örneğin: Aşırı sıcak gün sayısı 12'den 22-35'e çıkabileceği için parklara ve sokaklara daha çok ağaç dikilerek gölgelik alanlar oluşturulabilir; yaşlılar için serinleme merkezleri açılabilir; su kaynakları ve elektrik altyapısı artan talebe göre planlanabilir.",3,
  "İki geçerli önlemden birini raporla ilişkilendiren cevap 2 puan; ilişkilendirme olmadan iki önlem yazan cevap 1 puan.")],"P44")
# O11
o("belge_yorumlama","kolay",
"Bir okul gazetesinde, deniz tabanından alınan çamurla çalışan Aslı Demir ile yapılan röportaj yayımlanıyor: \"Çamurdaki çok küçük kabuklu canlıları türlerine göre sayıyorum. Bir tür soğuk suda, başka bir tür ılık suda çoğalır. İlk sonuçlarım, 4000 yıl önce denizin bugünkünden ılık olduğunu gösterdi. Başka bir ekip çalışmamı tekrarladı ve tarih hesabımda bir hata buldu; ben de makalemi düzelttim.\"",
[("Aslı Demir'in çalıştığı bilim dalını ve unvanını röportajdan bir kanıt göstererek yazınız.","İklim bilimi (klimatoloji) alanında çalışır; unvanı iklim bilimcidir (klimatolog). 4000 yıl önceki deniz sıcaklığını, yani geçmişteki iklim koşullarını araştırması bunun kanıtıdır.",2,
 "Bilim dalını ve unvanı doğru yazıp röportajdan kanıt göstermeyen cevap 1 puan; \"meteorolog\" yazan cevap puan almaz."),
 ("Kabuklu canlı türlerini sayarak geçmişteki deniz sıcaklığına nasıl ulaşıldığını açıklayınız.","Bir tür soğuk suda, öteki ılık suda çoğalır. Eski bir çamur katmanında ılık suda yaşayan türün kabukları daha çoksa o katman oluşurken deniz daha ılıktı.",2,
 "Türlerin farklı sıcaklıkları sevdiğini yazıp bunu katmandaki sayılarla ilişkilendirmeyen cevap 1 puan."),
 ("Röportajda yapılan işin bilimsel olduğunu gösteren iki durumu belirleyiniz.","Sonuçlar sayım yapılarak elde edilen kanıta dayanır; çalışma başka bir ekip tarafından tekrarlanıp denetlenmiştir; hata bulununca sonuç düzeltilmiştir. (Bunlardan ikisi yeterlidir.)",2,
 "Kanıta dayanma, tekrarlanma ve düzeltilme durumlarından yalnız birini yazan cevap 1 puan.")])
# O12
o("surec_siralama","orta",
"Meteoroloji kurumundaki bir iklim bilimci, bir ilin \"1991-2020 iklim normallerini\" hesaplarken izlediği aşamaları anlatıyor. Aşamalar karışık olarak verilmiştir.\n\nK. Her ay için 30 yılın ortalaması hesaplanır.\nL. İlin istasyonlarında 1991-2020 arasında yapılan günlük ölçümler arşivden toplanır.\nM. Ortalamalar tablo ve grafiklerle yayımlanır.\nN. Hatalı ya da eksik ölçümler ayıklanır ve düzeltilir.",
[("Aşamaları doğru sıraya koyunuz.","L, N, K, M.",2,
  "Yalnız iki aşamanın yerini karıştıran cevap 1 puan."),
 ("N aşaması atlanırsa hesaplanan iklim normalleri nasıl etkilenir? Bir örnekle açıklayınız.","Hatalı ölçümler ortalamaları yanıltır. Örneğin bozuk bir termometrenin bir ay boyunca 10 °C yüksek göstermesi o ayın 30 yıllık ortalamasını gerçekte olduğundan yüksek çıkarır.",3,
  "Ortalamanın yanılacağını yazıp örnek vermeyen cevap 2 puan; yalnız \"sonuç yanlış olur\" diyen cevap 1 puan."),
 ("Bir meteoroloğun yayımlanan bu normalleri nasıl kullanabileceğini bir örnekle açıklayınız.","Meteorolog, örneğin \"Bugünkü sıcaklık mevsim normallerinin 5 °C üzerinde\" diyerek günlük hava durumunu iklim normalleriyle karşılaştırır.",2,
  "Kullanım alanını doğru yazıp karşılaştırma örneği vermeyen cevap 1 puan.")])
# O13
o("gorus_degerlendirme","orta",
"Ocak ayında İstanbul'a yoğun kar yağıyor ve hava sıcaklığı −5 °C'ye düşüyor. İki arkadaş konuşuyor.\n\nEmir: \"Bu kadar soğuk olduğuna göre iklim bilimcilerin Dünya ısınıyor demesi yanlış.\"\nLina: \"Bir haftalık soğuk hava, iklim bilimcilerin uzun yıllara dayanan sonuçlarını çürütmez. Küresel ısınma, Dünya genelinde onlarca yıllık ortalamalarla ilgilidir.\"",
[("Hangi arkadaşın görüşü bilimsel olarak doğrudur? Gerekçesiyle yazınız.","Lina'nın görüşü doğrudur. Bir haftalık kar ve soğuk bir hava olayıdır; küresel ısınma ise Dünya genelinde onlarca yıllık ortalama sıcaklığın artmasıdır.",2,
  "Lina'yı seçip gerekçe yazmayan cevap 1 puan."),
 ("Emir'in görüşündeki hatayı \"süre\" ve \"alan\" kavramlarını kullanarak açıklayınız.","Emir kısa bir süreye (bir hafta) ve dar bir alana (İstanbul) ait bir gözlemden, uzun bir süreyi (onlarca yıl) ve geniş bir alanı (bütün Dünya) kapsayan bir sonuç çıkarmaya çalışmıştır.",3,
  "Süre ya da alan kavramlarından yalnız birini doğru kullanan cevap 2 puan; yalnız \"kısa süre\" diyen cevap 1 puan."),
 ("Emir'in iddiasını bilimsel olarak sınamak için incelenmesi gereken verileri yazınız.","Dünyanın farklı yerlerindeki istasyonların, uyduların ve okyanus ölçümlerinin onlarca yıllık sıcaklık kayıtlarını inceleyip küresel ortalama sıcaklığın uzun dönemde nasıl değiştiğine bakmalıdır.",2,
  "Uzun yıllık veriyi önerip küresel ölçeği belirtmeyen ya da küresel ölçeği önerip süreyi belirtmeyen cevap 1 puan.")])
# O14
CIZ["P46"]=tablo(["Dönem","Ortalama ilk çiçeklenme tarihi","Şubat-Mart sıcaklığı (°C)"],
    [["1971-1980","15 Mart","7,8"],["1981-1990","12 Mart","8,1"],["1991-2000","8 Mart","8,6"],["2001-2010","3 Mart","9,2"],["2011-2020","26 Şubat","9,7"]],gen=(5.6,2.2))
o("veri_yorumlama","zor",
"Bir köyde çiftçilerin 50 yıldır tuttuğu badem çiçeklenme kayıtları, bir iklim bilimci tarafından köyün yakınındaki istasyonun sıcaklık ölçümleriyle karşılaştırılıyor. Her on yıllık dönemin ortalamaları bir tabloda verilmiştir.",
[("Tablodaki iki değişken arasındaki ilişkiyi tablodan sayılar kullanarak açıklayınız.","Şubat-Mart ortalama sıcaklığı arttıkça badem ağaçları daha erken çiçek açmıştır; 1971-1980'den 2011-2020'ye ortalama sıcaklık yaklaşık 1,9 °C artmış, çiçeklenme yaklaşık 17 gün öne çekilmiştir.",3,
  "İlişkiyi doğru yazıp tablodan sayısal destek vermeyen cevap 2 puan; yalnız \"çiçeklenme erkene kaydı\" diyen cevap 1 puan."),
 ("Çiftçilerin tuttuğu bu kayıtların iklim bilimci için neden değerli olduğunu açıklayınız.","Canlıların yaşam olayları (çiçeklenme gibi) iklim koşullarından etkilenir; uzun yıllar boyunca düzenli tutulmuş bu kayıtlar, iklimdeki değişimin canlılara etkisini gösteren ve ölçümleri destekleyen bağımsız bir kanıttır.",2,
  "Çiçeklenmenin iklimden etkilendiğini yazıp kayıtların uzun süreli olmasının önemini belirtmeyen cevap 1 puan."),
 ("Çiçeklenmeyi erkene kaydırabilecek, sıcaklık dışında bir etken yazıp bu etkenin nasıl kontrol edileceğini açıklayınız.","Olabilir; örneğin zaman içinde daha erken çiçek açan yeni badem çeşitlerinin dikilmesi. Bunu kontrol etmek için 50 yıl boyunca aynı ağaçların ya da aynı çeşidin kayıtları ayrıca incelenebilir.",2,
  "Geçerli başka bir etken yazıp nasıl kontrol edileceğini belirtmeyen cevap 1 puan.")],"P46")
# O15 — çözüm/araştırma tasarlatan
o("deney_tasarimi","zor",
"Orta Anadolu'da 300 yıl önce yaşanmış olabilecek büyük kuraklıklar bir iklim bilimci tarafından araştırılacak. Bölgede ölçüm yapan en eski meteoroloji istasyonu 1930'da kurulmuştur. Bölgede 400 yaşını aşmış ardıç ağaçları, dibinde kalın çamur katmanları biriken bir göl ve eski dönemlere ait kıtlık kayıtlarının bulunduğu arşivler vardır.",
[("İklim bilimcinin bu araştırmada kullanabileceği üç kanıt kaynağını ve her birinden hangi bilgiyi elde edeceğini yazınız.","Ağaç halkaları: Yıldan yıla yağış koşulları; ince halkalar kurak yılları gösterir. Göl çamuru katmanları ve polenler: Bitki örtüsünün ve göl düzeyinin değişimi; kurak dönemlerde kuraklığa dayanıklı bitkilerin polenleri artar. Arşiv kayıtları: Kıtlık, kuraklık ve kötü hasat yıllarına ilişkin yazılı tanıklıklar.",3,
  "İki kaynağı bilgisiyle doğru yazan cevap 2 puan; bir kaynağı bilgisiyle yazan cevap 1 puan."),
 ("Ağaç halkalarından elde edilen sonuçların güvenilirliğinin nasıl sınanacağını açıklayınız.","1930'dan sonraki halka genişliklerini istasyonda ölçülen yağışlarla karşılaştırmalıdır. İkisi birlikte değişiyorsa, halkalardan yapılan yağış tahminlerine istasyon öncesi dönem için de güvenilebilir.",2,
  "İstasyon verisiyle karşılaştırmayı önerip hangi dönemde ve nasıl yapılacağını belirtmeyen cevap 1 puan."),
 ("Farklı kanıtlardan aynı sonuca ulaşmanın araştırmaya ne kazandırdığını açıklayınız.","Bir kuraklık hem ince halkalarda, hem göl çamurundaki değişimlerde, hem de arşivdeki kıtlık kayıtlarında aynı yıllara denk geliyorsa sonuç çok daha güvenilir olur; tek bir kanıttaki hatanın yanıltma olasılığı azalır.",2,
  "Güvenilirliğin arttığını yazıp nedenini açıklamayan cevap 1 puan.")])
