KOD="FB.6.3.7"; AD="İç salgı bezlerinin vücut için önemini yapılandırabilme"
from ciz import *
from matplotlib.patches import FancyBboxPatch, Polygon, Ellipse
import textwrap
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,kurgu,z,k,s,cel,coz,g=None,islev=None,dogru=None,baglam=True):
    d=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k,s=s,cel=cel,coz=coz)
    if g: d["g"]=g; d["islev"]=islev
    if dogru: d["sira"]=True; d["dogru"]=dogru
    if not baglam: d["baglam"]=False
    T.append(d)
def oy(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
def ciz_(ad,w,h):
    def dek(fn): CIZ[ad]=(fn,(w,h)); return fn
    return dek
def alan(ax,X,Y): ax.set_xlim(0,X); ax.set_ylim(0,Y); ax.axis("off")
def kut(ax,x,y,w,h,t="",fc="#ffffff",fs=9.5,bold=False,ec="#37474f",ls="-"):
    ax.add_patch(FancyBboxPatch((x+.06,y+.06),w-.12,h-.12,boxstyle="round,pad=0.05",fc=fc,ec=ec,lw=1.2,ls=ls,zorder=3))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs,weight="bold" if bold else "normal",zorder=5,linespacing=1.25)
def okk(ax,a,b,c="#333",ls="-",rad=0,lw=1.7):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=14,color=c,linestyle=ls,connectionstyle=f"arc3,rad={rad}",lw=lw,zorder=4))
def tab(ad,bas,satir,gen,w=5.8,sh=.42,fs=9.5,renk="#dbe8f5"):
    """gen: sütun genişlikleri (oran). Hücre metninde \\n kullanılabilir."""
    def yk(r): return max(str(c).count("\n")+1 for c in r)
    yuk=[.17*yk(r)+sh-.17 for r in [bas]+satir]
    def f(ax):
        W=sum(gen); H=sum(yuk); alan(ax,W,H); ax.set_xlim(-.02*W,1.02*W); ax.set_ylim(-.02*H,1.02*H); y=H
        for i,r in enumerate([bas]+satir):
            y-=yuk[i]; x=0
            for j,c in enumerate(r):
                ax.add_patch(Rectangle((x,y),gen[j],yuk[i],fc=renk if i==0 else ("#f6f8fa" if j==0 else "white"),ec="#607d8b",lw=1))
                ax.text(x+gen[j]/2,y+yuk[i]/2,str(c),ha="center",va="center",fontsize=fs,weight="bold" if i==0 or j==0 else "normal",linespacing=1.2)
                x+=gen[j]
    CIZ[ad]=(f,(w,sum(yuk)+.15))
def sade(ax,xl=None,yl=None,iz=True):
    ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
    if xl: ax.set_xlabel(xl,fontsize=9.5)
    if yl: ax.set_ylabel(yl,fontsize=9.5)
    if iz: ax.grid(axis="y",alpha=.35); ax.set_axisbelow(True)
def vg(v): return f"{v:g}".replace(".",",")
def cub(ad,adlar,deg,yl,renk="#6fa8dc",w=5.4,h=2.9,ust=None,xl=None):
    def f(ax):
        ax.bar(adlar,deg,color=renk,ec="#333",width=.6); m=max(deg)
        for i,v in enumerate(deg): ax.text(i,v+m*.02,vg(v),ha="center",va="bottom",fontsize=9.5)
        ax.set_ylim(0,ust or m*1.18); sade(ax,xl,yl)
        import matplotlib.ticker as mt; ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_:vg(round(v,3))))
    CIZ[ad]=(f,(w,h))
# ===================== TEST 1-25 =====================
GEM["P01"]=("One front view of a simple light-grey human outline from head to hips (torso cut at the hips, no body details), like an audio-guide wall panel. Inside it only four glands are drawn in realistic position and size: a tiny pea-shaped gland at the base of the brain in the middle of the head; a butterfly-shaped gland at the front of the neck; a long leaf-shaped pancreas lying horizontally in the upper belly; two small cap-shaped glands sitting on top of two kidneys. Four solid black markers next to the glands with a short thin line touching each: STAR to the pea-shaped gland, TRIANGLE to the butterfly-shaped gland, CIRCLE to the pancreas, SQUARE to the cap-shaped gland on the left kidney. No other organs, no text.",[])
q("model_benzetme","görselli","KG12","kolay","Sesli rehber cihazı, bir bezin yanındaki düğmeye basılınca o bezi konuşturuyor: “Boynun ön tarafındayım. Salgıladığım tiroksin, vücudun çalışma hızını ayarlar.”\n\n**Bu sözleri duymak isteyen ziyaretçi hangi işarete basmalıdır?**",
["Üçgen","Yıldız","Daire","Kare"],
[None,"Beynin altındaki hipofizi seçer; bu bez büyüme hormonu salgılar.","Karın boşluğundaki pankreası seçer; bu bez kan şekerini düzenler.","Böbreklerin üstündeki bezi seçer; bu bez adrenalin salgılar."],
"Tiroksin salgılayan bez tiroittir ve boynun ön tarafında bulunur. Panelde boyundaki kelebek biçimli bezin yanında üçgen vardır. Yıldız hipofizi, daire pankreası, kare böbrek üstü bezini gösterir.","P01","Öğrenci işaretin hangi bezde olduğunu yalnız görselden bulur.")

@ciz_("P02",5.8,3.0)
def _(ax):
    x=[7,8,9,10,11,13,15,16,17]; y=[85,140,120,100,92,82,70,78,86]
    ax.plot(x,y,"-o",c="#4527a0",ms=4)
    for a,b,h in [(7,8,"K"),(8,11,"L"),(11,15,"M"),(15,17,"N")]: ax.text((a+b)/2,156,h,ha="center",fontsize=12,weight="bold")
    for v in (7,8,11,15,17): ax.axvline(v,c="#90a4ae",ls=":",lw=1)
    ax.annotate("Kahvaltı",(7,85),(7.15,62),fontsize=9.5,ha="left"); ax.annotate("Uzun süre bir şey yemiyor",(11.1,56),fontsize=9.5)
    ax.set_ylim(50,168); ax.set_xlim(6.7,17.3); ax.set_xticks(range(7,18)); sade(ax,"Saat","Kan şekeri (mg/dL)")
q("veri_yorumlama","grafikli","KG3","zor","Dağ yürüyüşüne katılan sağlıklı bir gönüllü saat 7'de kahvaltı yapıyor, sonra gün boyu hiçbir şey yemiyor. Kan şekeri kolundaki algılayıcıyla ölçülüyor.\n\n**Pankreasın salgıladığı glukagonun etkisi en açık hangi aralıkta görülür?**",
["N","M","L","K"],
[None,"Azalmayı glukagona bağlar; glukagon kan şekerini düşürmez, yükseltir.","İnsülinin etkisini glukagona verir; bu aralıkta yemekten sonra şeker düşmektedir.","Yükselmeyi hormona bağlar; bu aralıkta şeker, yenen besinlerden dolayı artmıştır."],
"Glukagon, kan şekeri düştüğünde onu yükselten hormondur. K'de de şeker artmıştır ama nedeni kahvaltıdır. N aralığında gönüllü hiçbir şey yemediği hâlde kan şekeri 70'ten 86'ya çıkmıştır; bu artış glukagonun etkisidir.","P02","Öğrenci kan şekerinin hangi aralıkta nasıl değiştiğini yalnız grafikten okur.")

@ciz_("P03",5.6,2.8)
def _(ax):
    ad=["Kahvaltıda","Okula\nyürürken","Kulis\nkapısında","Oyundan\n1 saat sonra"]; v=[76,92,128,78]
    ax.plot(range(4),v,"-D",c="#c62828")
    for i,b in enumerate(v): ax.text(i,b+4,b,ha="center",fontsize=9.5)
    ax.set_xticks(range(4)); ax.set_xticklabels(ad); ax.set_ylim(60,145); ax.set_xlim(-.4,3.4); sade(ax,None,"Dakikadaki nabız")
q("veri_yorumlama","grafikli","KG15","kolay","Okul tiyatrosunda ilk kez sahneye çıkacak Azra'nın akıllı saati gün boyunca nabzını kaydediyor. Azra kulis kapısında hareketsiz durup sırasını beklemiştir.\n\n**Nabzın en yüksek olduğu anda etkisi artan hormon ve onu salgılayan bez hangisidir?**",
["Adrenalin — böbrek üstü bezi","Tiroksin — tiroit bezi","İnsülin — pankreas","Büyüme hormonu — hipofiz"],
[None,"Vücudun genel çalışma hızını ayarlayan hormonu ani heyecanın hormonu sanır.","Kan şekerini düşüren hormonu nabzı artıran hormon sanır.","Büyümeyi sağlayan hormonu heyecan anıyla ilişkilendirir."],
"Nabız en yüksek değerine, 128'e, kulis kapısında ulaşmıştır. Azra bu sırada hareketsizdir; artış heyecandan kaynaklanır. Heyecan ve korku anında böbrek üstü bezleri adrenalin salgılar, bu hormon kalp atışını hızlandırır.","P03","Öğrenci nabzın hangi anda en yüksek olduğunu yalnız grafikten bulur.")

GEM["P04"]=("One warm family scene in a living room and open kitchen on a Saturday morning, four family members. LEFT, by a wall board with small plain coloured cards: a grandmother stands and hands a coloured card to each family member, clearly giving out the tasks; a STAR above her head. MIDDLE: a father at the stove cooking, a card in his apron pocket; a TRIANGLE above. RIGHT: a girl watering plants, a card sticking out of her pocket; a CIRCLE above. FAR RIGHT: a boy sweeping the floor, a card in his pocket; a SQUARE above. The cards are blank coloured rectangles. No text, no other people.",[])
q("model_benzetme","görselli","KG12","orta","Öğretmen, iç salgı bezlerini anlatmak için bir ailenin cumartesi sabahını örnek veriyor. Ailede herkesin ayrı bir işi vardır ama işler birlikte yürür.\n\n**Bu ailede işaretli kişilerden hangisinin yaptığı iş hipofizinkine en çok benzer?**",
["Yıldız","Üçgen","Daire","Kare"],
[None,"Yemek yapan kişiyi seçer; o kendisine verilen tek bir işi yapmaktadır.","Bitkileri sulayan kişiyi seçer; büyütme işine bakıp görev dağıtanı gözden kaçırır.","Yerleri süpüren kişiyi seçer; o da kendisine verilen görevi yapmaktadır."],
"Hipofiz, salgıladığı hormonlarla öteki bazı iç salgı bezlerinin çalışmasını düzenler. Sahnede yıldızlı kişi görev kartlarını dağıtmakta, ötekiler ceplerindeki karta göre çalışmaktadır. Bu yüzden hipofize en çok yıldızlı kişinin işi benzer.","P04","Öğrenci görevleri kimin dağıttığını yalnız sahneden görür.")

@ciz_("P05",5.4,3.0)
def _(ax):
    x=[2,4,6,8,10,12]; ax.plot(x,[87,102,115,127,138,150],"-o",c="#2e7d32",label="Aras"); ax.plot(x,[86,101,114,118,121,124],"--s",c="#6d4c41",label="Bartu")
    for a,b,c in [(6,115,114),(12,150,124)]: ax.text(a,b+4,b,ha="center",fontsize=9); ax.text(a,c-9,c,ha="center",fontsize=9)
    ax.set_ylim(70,165); ax.set_xticks(x); sade(ax,"Yaş (yıl)","Boy (cm)"); ax.legend(fontsize=9,frameon=False,loc="upper left")
q("veri_yorumlama","uzun şıklı","KG3","orta","Aile hekimi, aynı yaştaki Aras ile Bartu'nun boylarını yıllardır ölçüyor. İki çocuğun da beslenmesi yeterlidir ve başka bir hastalıkları yoktur.\n\n**Boy ölçümlerine bakan hekim hangi durumdan şüphelenir?**",
["Bartu'nun hipofizi 6 yaşından sonra yetersiz büyüme hormonu salgılıyor olabilir.","Bartu'nun hipofizi doğumdan beri hiç büyüme hormonu salgılamıyor olabilir.","Aras'ın hipofizi 6 yaşından sonra yetersiz büyüme hormonu salgılıyor olabilir.","Bartu'nun pankreası 6 yaşından sonra yetersiz insülin salgılıyor olabilir."],
[None,"İlk yılları gözden kaçırır; Bartu 6 yaşına kadar Aras gibi uzamıştır.","Çizgileri karıştırır; 6 yaşından sonra uzaması yavaşlayan Aras değildir.","Büyümeyi insüline bağlar; insülin kan şekerini düşüren hormondur."],
"İki çocuk 6 yaşına kadar birlikte uzamıştır: 115 ve 114 cm. Sonraki altı yılda Aras 35 cm, Bartu yalnız 10 cm uzamıştır. Boy uzamasını hipofizin salgıladığı büyüme hormonu sağlar; hekim bu hormonun 6 yaşından sonra yetersiz kaldığından şüphelenir.","P05","Öğrenci uzamanın hangi yaşta yavaşladığını yalnız grafikten okur.")

q("oncullu","öncüllü","KG12","zor","Bir radyo istasyonunun yayını şehrin her yerine ulaşır ama yayını yalnız o kanala ayarlı radyolar çalar. Kerim, hormonların etkisini bu yayına benzetiyor.\n\n**Kerim'in benzetmesine göre**\nI. Radyo istasyonu, hormonu salgılayan beze karşılık gelir.\nII. Yayının ulaştığı bütün evler, hormonun etkilediği organlardır.\nIII. O kanala ayarlı radyolar, hormonun hedef organları gibidir.\n\n**eşleştirmelerinden hangileri doğrudur?**",
["Yalnız I","I ve III","II ve III","I, II ve III"],
["Ayarlı radyoların yayını çalmasını hedef organla ilişkilendiremez; III de doğrudur.",None,"Yayının ulaşması ile etkilemesini aynı sanır; ayarsız radyo yayını çalmaz.","Kanın ulaştığı her organın etkilendiğini sanır; hormon yalnız hedefini etkiler."],
"Yayın istasyondan çıktığı gibi hormon da bezden salgılanır; I doğrudur. Hormon kanla her yere gider ama her organı etkilemez; yayının ulaştığı evler yalnız kanın ulaştığı yerlere benzer, II yanlıştır. Kanala ayarlı radyolar ise hormona cevap veren hedef organlardır; III doğrudur.",dogru="I ve III")

@ciz_("P07",5.6,3.4)
def _(ax):
    alan(ax,12,7.2); kut(ax,4.1,3.05,3.8,1.1,"Kan şekeri normal","#c8e6c9",9.5,True)
    kut(ax,.2,5.6,4,1.2,"Yemek yenir,\nkan şekeri yükselir"); kut(ax,7.8,5.6,4,1.2,"K hormonu\nsalgılanır","#fff176",10,True)
    kut(ax,7.8,.4,4,1.2,"Uzun süre aç kalınır,\nkan şekeri düşer"); kut(ax,.2,.4,4,1.2,"L hormonu\nsalgılanır","#fff176",10,True)
    okk(ax,(4.3,6.2),(7.75,6.2)); okk(ax,(9.8,5.6),(7.95,3.9),rad=-.15); okk(ax,(7.7,1),(4.25,1)); okk(ax,(2.2,1.65),(4.05,3.3),rad=-.15)
    okk(ax,(4.6,4.2),(2.6,5.5),"#78909c","--"); okk(ax,(7.4,3),(9.4,1.7),"#78909c","--")
q("surec_siralama","görselli","KG17","kolay","Sağlıklı bir insanda kan şekeri gün içinde yükselip alçalır ama normal aralığa geri döner. Hemşire Sevda bu döngüyü öğrencilere bir şemayla anlatıyor.\n\n**Hemşirenin şemasında K ve L ile gösterilen hormonlar hangileridir?**",
["K: insülin, L: glukagon","K: glukagon, L: insülin","K: insülin, L: tiroksin","K: adrenalin, L: glukagon"],
[None,"İki hormonun etkisini ters bilir; glukagon kan şekerini yükseltir.","K'yi doğru bulur ama açlıkta şekeri yükselten hormonu tiroksin sanır.","L'yi doğru bulur ama şekeri düşüren hormonu adrenalin sanır."],
"K, kan şekeri yükselince salgılanmakta ve onu normale indirmektedir; bu insülindir. L ise kan şekeri düşünce salgılanmakta ve onu normale çıkarmaktadır; bu glukagondur. İki hormonu da pankreas salgılar.","P07","Öğrenci hormonların ne zaman salgılandığını ve neye yol açtığını yalnız şemadan izler.")

GEM["P08"]=("One isometric illustration of a small neighbourhood. In the lower left a small workshop with an open door, from which identical orange round parcels come out on a ramp. One wide red-coloured road loops past SIX houses. Many small orange parcels travel along the whole road and pass in front of every house. Only ONE house (upper right, blue roof) has an orange round mailbox whose shape matches the parcels, and only this house has its lights on and its garden fountain running. The other five houses have square grey mailboxes, dark windows, and no parcel. No text, no numbers, no people.",[])
q("model_benzetme","görselli","KG12","kolay","Mahalledeki atölyeden çıkan turuncu paketler kırmızı yol boyunca bütün evlerin önünden geçiyor. Öğretmen bu resmi hormonların çalışmasını anlatmak için kullanıyor.\n\n**Resimdeki ışıkları yanan ev neyi temsil eder?**",
["Hormonun etkilediği hedef organı","Hormonu salgılayan iç salgı bezini","Hormonun taşındığı kan damarını","Kana karışan hormonun kendisini"],
[None,"Paketlerin çıktığı yerle ulaştığı yeri karıştırır; bez, atölyeye benzer.","Paketlerin üzerinde ilerlediği yolu ev sanır; kan, kırmızı yola benzer.","Taşınan şey ile onu alan yeri karıştırır; hormon, turuncu paketlere benzer."],
"Paketler atölyeden çıkıp kırmızı yolla her evin önünden geçer; hormonlar da bezden çıkıp kanla bütün vücuda yayılır. Posta kutusu pakete uyan tek ev etkilenmiş, ışıkları yanmıştır. Hormonlar da yalnız hedef organlarını etkiler.","P08","Öğrenci evin paketlerle ilişkisini yalnız resimden görür.")

@ciz_("P09",5.8,2.7)
def _(ax):
    ad=["Tiroksin","İnsülin","Büyüme hormonu","Adrenalin"]; v=[18,55,62,44]
    ax.axvspan(35,70,color="#c8e6c9"); ax.text(52.5,3.75,"Normal aralık",ha="center",fontsize=9.5,weight="bold")
    for i,b in enumerate(v): ax.plot([0,100],[3-i]*2,c="#90a4ae",lw=1); ax.plot(b,3-i,"D",c="#263238",ms=9)
    ax.set_yticks([3,2,1,0]); ax.set_yticklabels(ad,fontsize=9.5); ax.set_xticks([10,90]); ax.set_xticklabels(["Az","Çok"]); ax.set_xlim(0,100); ax.set_ylim(-.5,4.3); sade(ax,None,None,False)
q("veri_yorumlama","görselli","KG7","orta","Tahlil laboratuvarı, bir hastanın dört hormonunun kandaki miktarını sayı yerine baklava işaretleriyle gösteriyor. Hastanın yakınması bu sonuçla uyumludur.\n\n**Tahlil sonucuna uyan yakınma hangisidir?**",
["“Çabuk yoruluyorum, hep üşüyorum.”","“Çok terliyorum, hızla zayıflıyorum.”","“Boyum yaşıtlarımdan çok uzun.”","“Yemekten sonra kan şekerim çok yükseliyor.”"],
[None,"Tiroksinin fazlalığında görülen belirtileri azlığına bağlar; işaret “az” tarafındadır.","Büyüme hormonunu fazla okur; bu hormonun işareti normal aralıktadır.","İnsülini yetersiz okur; bu hormonun işareti normal aralıktadır."],
"Normal aralığın dışında kalan tek hormon tiroksindir ve azdır. Tiroksin vücudun çalışma ve enerji harcama hızını ayarlar. Azaldığında bu olaylar yavaşlar; kişi çabuk yorulur ve üşür. İnsülin, büyüme hormonu ve adrenalin normaldir.","P09","Öğrenci hangi hormonun aralık dışında olduğunu yalnız çizimden okur.")

q("gorus_degerlendirme","bağlam","KG18","orta","Pastaneden çıkan üç arkadaş, yedikleri baklavadan sonra vücutlarında olanları tartışıyor.\nHalil: “Şimdi glukagon salgımız artar, şekerimizi düşürür.”\nİpek: “Pankreasımız insülin salgısını artırır.”\nTarık: “İnsülin şekerimizi sıfıra indirene kadar çalışır.”\n\n**Tartışmada bilimsel olarak doğru konuşan kimdir?**",
["Yalnız İpek","Yalnız Halil","İpek ve Tarık","Halil ve Tarık"],
[None,"Glukagonun etkisini ters bilir; yemekten sonra artan hormon insülindir.","İnsülinin şekeri normale indirdiğini gözden kaçırır; kan şekeri sıfırlanmaz.","İki yanlış cümleyi doğru sayar; glukagon şekeri yükseltir, insülin sıfırlamaz."],
"Baklava yendikten sonra kan şekeri yükselir. Pankreas daha çok insülin salgılar ve kan şekeri normale döner; İpek haklıdır. Glukagon kan şekerini yükselten hormondur. İnsülin de şekeri sıfıra değil, normal aralığa indirir; hücreler şekere her zaman ihtiyaç duyar.")

@ciz_("P11",5.4,2.9)
def _(ax):
    alan(ax,12,6.2); s=["Hipofiz","Tiroit","Böbrek üstü bezi","Pankreas"]; h=["Büyüme hormonu","Tiroksin","Adrenalin","İnsülin"]
    for i in range(4): kut(ax,.1,4.65-i*1.5,4,1.25,s[i],"#e1bee7",9.5,True); kut(ax,7.9,4.65-i*1.5,4,1.25,h[i],"#fff9c4",9.5,True)
    for a,b in [(0,0),(1,2),(2,1),(3,3)]: ax.plot([4.15,7.85],[5.27-a*1.5,5.27-b*1.5],"-o",c="#37474f",lw=2,ms=5)
q("hata_bulma","görselli","KG4","kolay","Zeka oyunları köşesinde bezler ile salgıladıkları hormonlar kablolarla birbirine bağlanıyor. Kabloların hepsi doğru takılınca lamba yanacaktır ama lamba yanmıyor.\n\n**Lambayı yakmak için hangi iki bezin kabloları yer değiştirmelidir?**",
["Tiroit ile böbrek üstü bezi","Hipofiz ile tiroit","Böbrek üstü bezi ile pankreas","Hipofiz ile pankreas"],
[None,"Hipofizin büyüme hormonuna doğru bağlandığını gözden kaçırır.","Pankreasın insüline doğru bağlandığını gözden kaçırır.","Doğru takılmış iki kabloyu bozar; hatalı kablolar ortadaki ikisidir."],
"Hipofiz büyüme hormonuna, pankreas insüline doğru bağlanmıştır. Tiroit adrenaline, böbrek üstü bezi tiroksine bağlanmıştır; oysa tiroit tiroksin, böbrek üstü bezi adrenalin salgılar. Bu iki kablo yer değiştirince lamba yanar.","P11","Öğrenci kabloların hangi bezi hangi hormona bağladığını yalnız çizimden izler.")

q("varsayim","uzun şıklı","KG5","orta","Mağarada mahsur kalan bir araştırmacı, kurtarılana kadar uzun süre yemek yiyemiyor. Buna rağmen kan şekeri çok fazla düşmüyor.\n\n**Araştırmacının pankreası bu sürede glukagon salgılayamasaydı ne olurdu?**",
["Kan şekeri yükseltilemez, giderek düşer ve kişi hâlsizleşirdi.","Kan şekeri düşürülemez, giderek yükselir ve kişi hâlsizleşirdi.","Kan şekeri değişmez, yalnız kişinin boy uzaması dururdu.","Kan şekeri değişmez, yalnız kişinin kalp atışı hızlanırdı."],
[None,"Glukagonun görevini insülininkiyle karıştırır; şekeri düşüren hormon insülindir.","Glukagonu büyüme hormonu sanır; büyümeyi hipofizin hormonu sağlar.","Glukagonu adrenalin sanır; kan şekerini yükseltme görevini gözden kaçırır."],
"Uzun süre yemek yenmeyince kan şekeri düşmeye başlar. Pankreas glukagon salgılayarak kan şekerini yükseltir. Glukagon salgılanamasaydı bu düşüş dengelenemez, vücuda yeterli enerji sağlanamadığı için kişi hâlsizleşirdi.")

@ciz_("P13",5.8,3.0)
def _(ax):
    x=[0,1,2,3,4,6,8,10]; ax.plot(x,[5,30,48,40,30,16,8,5],"-o",c="#e65100",label="Kandaki adrenalin"); ax.plot(x,[75,92,124,120,108,92,80,75],"--s",c="#1565c0",label="Dakikadaki nabız")
    ax.set_ylim(0,165); ax.set_xticks(range(0,11)); ax.annotate("Vagon düşüşe\ngeçiyor",(1,96),(1,128),fontsize=9,ha="center",arrowprops=dict(arrowstyle="-|>",lw=1)); sade(ax,"Süre (dakika)","Ölçülen değer"); ax.legend(fontsize=9,frameon=False,loc="upper right")
q("veri_yorumlama","grafikli","KG3","orta","Lunaparkta hız trenine binen gönüllülerin kanındaki adrenalin miktarı ve nabzı on dakika boyunca ölçülüyor. Gönüllüler trenden 3. dakikada iniyor.\n\n**İki eğri birlikte incelendiğinde hangi yargıya varılır?**",
["Kandaki adrenalin azaldıkça nabız da eski değerine yaklaşmıştır.","Kandaki adrenalin arttıkça nabız eski değerinin altına inmiştir.","Trenden inildiği anda adrenalinin etkisi tamamen sona ermiştir.","Nabız, kandaki adrenalin en az olduğunda en yüksek olmuştur."],
[None,"Eğrilerin birlikte yükseldiğini görmez; ilk 2 dakikada ikisi de artmıştır.","Hormonun etkisini bir anda biter sanır; nabız 3. dakikadan sonra yavaş yavaş inmiştir.","Tepe noktalarını karıştırır; iki eğri de en yüksek değerine 2. dakikada ulaşmıştır."],
"İlk iki dakikada adrenalin ve nabız birlikte yükselmiş, sonra birlikte azalmıştır. 10. dakikada ikisi de başlangıç değerindedir. 3. dakikada trenden inilmesine karşın değerler hemen düşmemiştir; hormon kanda azaldıkça etkisi de azalmıştır.","P13","Öğrenci adrenalin ile nabzın birlikte nasıl değiştiğini yalnız grafikten görür.")

GEM["P14"]=("One calm scene in a clinic. A woman lies on an examination bed with her head slightly tilted back, wearing a T-shirt. A doctor sits beside her and gently presses a small ultrasound probe on the FRONT OF HER NECK, just below the larynx. On the monitor beside them, a grey ultrasound picture shows a soft butterfly-shaped form. The probe is clearly on the neck and nowhere else. No text or numbers on the monitor, no posters, no labels.",[])
q("cikarim","görselli","KG15","kolay","Nermin Hanım son aylarda dinlense bile çabuk yoruluyor. Doktor önce ultrason cihazıyla bir bezi inceliyor, ardından o bezin salgıladığı hormon için kan tahlili istiyor.\n\n**Doktorun kanda ölçtürmek istediği hormon hangisidir?**",
["Tiroksin","İnsülin","Adrenalin","Büyüme hormonu"],
[None,"Yorgunluğu yalnız kan şekerine bağlar; incelenen yer pankreasın yeri değildir.","İncelenen bezi böbrek üstü bezi sanır; o bez karın bölgesinde, böbreklerin üstündedir.","İncelenen bezi hipofiz sanır; hipofiz başın içinde, beynin altındadır."],
"Cihaz boynun ön tarafına tutulmuştur ve ekranda kelebek biçimli bir yapı görünmektedir. Burada tiroit bezi bulunur. Tiroit, vücudun çalışma hızını ayarlayan tiroksini salgılar; yakınma da bununla uyumludur.","P14","Öğrenci hangi bölgenin incelendiğini yalnız görselden görür.")

q("olumsuz_kok","bağlam","KG8","kolay","Belgesel seslendiren Volkan'ın metninde şu cümle geçiyor: “Ergenlikte üreme ile ilgili özelliklerin gelişmesini eşeysel hormonlar sağlar.” Volkan metne örnek ekleyecektir.\n\n**Hangisi Volkan'ın metnine örnek olarak <u>eklenemez</u>?**",
["Glukagonun kan şekerini yükseltmesi","Testislerin testosteron salgılaması","Yumurtalıkların östrojen salgılaması","Testosteronun erkeklerde ses kalınlaşmasını sağlaması"],
[None,"Testosteronun bir eşeysel hormon olduğunu gözden kaçırır.","Östrojenin bir eşeysel hormon olduğunu gözden kaçırır.","Ses kalınlaşmasının ergenlikte testosteronun etkisiyle olduğunu gözden kaçırır."],
"Testosteron testislerden, östrojen yumurtalıklardan salgılanan eşeysel hormonlardır. Ergenlikte sesin kalınlaşması da testosteronun etkisidir. Glukagon ise pankreastan salgılanır ve kan şekerini yükseltir; üreme ile ilgili değildir.")

@ciz_("P16",5.8,3.1)
def _(ax):
    alan(ax,12,6.6); kut(ax,3.9,5.1,4.2,1.2,"Hipofiz","#d1c4e9",11,True)
    for x,t,g in [(.1,"Tiroit","Tiroksin\nsalgılar"),(4.2,"Eşeysel bezler","Eşeysel hormon\nsalgılar"),(8.3,"Kemikler","Boy uzar")]:
        kut(ax,x,2.6,3.6,1.1,t,"#e1f5fe",10,True); okk(ax,(6+(x-4.2)*.35,5.1),(x+1.8,3.75)); okk(ax,(x+1.8,2.6),(x+1.8,1.5)); kut(ax,x,.2,3.6,1.25,g)
    ax.plot([2.9,3.7],[4.0,4.8],c="#c62828",lw=4,zorder=8); ax.plot([2.9,3.7],[4.8,4.0],c="#c62828",lw=4,zorder=8)
q("varsayim","görselli","KG5","zor","Hipofiz, salgıladığı hormonlarla vücuttaki başka yapıları da uyarır. Tıp öğrencisi Ferda bu ilişkiyi çiziyor ve oklardan birinin üzerine çarpı koyup “Bu uyarı kesilirse ne olur?” diye soruyor.\n\n**Ferda'nın sorusunun doğru cevabı hangisidir?**",
["Tiroksin azalır, vücudun çalışma hızı yavaşlar.","Eşeysel hormonlar azalır, ergenlik gecikir.","Büyüme hormonu azalır, boy uzaması yavaşlar.","Tiroksin artar, vücudun çalışma hızı yükselir."],
[None,"Çarpının ortadaki okta olduğunu sanır; eşeysel bezlere giden uyarı sürmektedir.","Çarpının sağdaki okta olduğunu sanır; kemiklere giden uyarı sürmektedir.","Uyarı kesilince bezin serbestçe çalışacağını sanır; uyarılmayan tiroit az salgı yapar."],
"Çarpı, hipofizden tiroide giden okun üzerindedir. Uyarı gelmeyince tiroit yeterince tiroksin salgılayamaz. Tiroksin vücudun çalışma hızını ayarladığı için bu hız yavaşlar. Eşeysel bezlere ve kemiklere giden oklar kesilmemiştir.","P16","Öğrenci hangi uyarının kesildiğini yalnız çizimden bulur.")

GEM["P17"]=("One wide stage scene seen from the audience. A small orchestra of six musicians: two violins, a cello, a flute, a trumpet and one big drum. The drummer on the right swings the drumsticks wildly and the drum sends out very large bold shock waves. The other five musicians have stopped or are confused, covering an ear, looking at the drummer. In the front row, the backs of a few audience members covering their ears. The conductor in the middle tries to calm the drummer with raised hands. No text, no music notes with letters.",[])
q("cikarim","uzun şıklı","KG3","orta","Müzik öğretmeni bir konser anının resmini açıp “Vücudumuzdaki iç salgı bezleri de bir orkestra gibidir.” diyor. Öğrencilerden bu konserden bir sonuç çıkarmalarını istiyor.\n\n**Konserdeki durum iç salgı bezleriyle ilgili hangi sonucu destekler?**",
["Bir bezin gereğinden fazla salgı yapması bütün vücudun uyumunu bozabilir.","Bir bezin gereğinden fazla salgı yapması öteki bezleri hiç etkilemez.","Bezlerden birinin salgısı ne kadar çok olursa vücut o kadar iyi çalışır.","Bezler birbirinin işini yaptığı için birinin bozulması sorun oluşturmaz."],
[None,"Öteki çalgıcıların durumunu gözden kaçırır; hepsi davuldan etkilenmiştir.","Çok salgıyı yararlı sanır; sahnede çok yüksek ses konseri bozmuştur.","Bezlerin görevlerini aynı sanır; keman davulun yerine geçemez."],
"Sahnede yalnız davulcu aşırı yüksek çalmaktadır ama öteki çalgıcılar durmuş, dinleyiciler kulaklarını kapatmıştır. Tek bir aşırılık bütün konseri bozmuştur. İç salgı bezleri de uyum içinde çalışır; birinin fazla salgı yapması vücudun dengesini etkiler.","P17","Öğrenci uyumu neyin bozduğunu ve sonucunu yalnız sahneden görür.")

tab("P18",["Akvaryum","İribaş\nsayısı","Su sıcaklığı\n(°C)","Suya eklenen","Kurbağaya\ndönüşme (gün)"],[["1","20","22","Yok","70"],["2","20","27","Tiroksin","25"],["3","20","22","Tiroksin","32"],["4","10","27","Yok","60"]],[1.3,1.1,1.6,1.5,1.8],5.8)
q("deney_tasarimi","tablolu","KG11","zor","Kurbağa yavruları olan iribaşlar da tiroksin salgılar. Bir araştırmacı, tiroksinin iribaşın kurbağaya dönüşmesine etkisini dört akvaryumda inceliyor.\n\n**Araştırmacı yalnız tiroksinin etkisini görmek için hangi akvaryumları karşılaştırmalıdır?**",
["1 ve 3","2 ve 3","1 ve 2","2 ve 4"],
[None,"İki akvaryumda da tiroksin vardır; yalnız sıcaklığın etkisi görülür.","Tiroksinle birlikte sıcaklığı da değiştirir; farkın nedeni belirlenemez.","Tiroksinle birlikte iribaş sayısını da değiştirir; koşullar eşit değildir."],
"Yalnız tiroksinin etkisini görmek için öteki koşullar aynı olmalıdır. 1 ve 3. akvaryumlarda iribaş sayısı 20, sıcaklık 22 °C'tur; yalnız tiroksin farklıdır. Dönüşme süresi 70 günden 32 güne inmiştir. Öteki çiftlerde başka bir koşul da değişmiş ya da tiroksin değişmemiştir.","P18","Öğrenci akvaryumların koşullarını yalnız tablodan karşılaştırır.")

q("surec_siralama","bağlam","KG17","kolay","Bayram ziyaretinde iki dilim baklava yiyen Hamza'nın vücudunda şu olaylar gerçekleşiyor:\nI. Pankreas insülin salgısını artırır.\nII. Besinlerden gelen şeker kana geçer.\nIII. Kan şekeri normale döner.\nIV. Kan şekeri yükselir.\n\n**Hamza'nın vücudundaki olayların oluş sırası nasıldır?**",
["II - IV - I - III","I - II - IV - III","II - I - III - IV","IV - II - III - I"],
[None,"İnsülin salgısının şeker kana geçmeden arttığını düşünür.","Kan şekerinin insülin etkisinden sonra yükseldiğini düşünür; insülin şekeri düşürür.","Şekerin kana geçmeden kan şekerinin yükseldiğini düşünür."],
"Önce baklavadaki şeker sindirilip kana geçer (II) ve kan şekeri yükselir (IV). Bu yükselme pankreası uyarır, insülin salgısı artar (I). İnsülinin etkisiyle kan şekeri normale döner (III).")

@ciz_("P20",5.8,3.0)
def _(ax):
    x=np.arange(4); a=[85,94,142,97]; b=[118,152,238,126]
    ax.bar(x-.2,a,.38,color="#fff",ec="#333",hatch="//",label="Aç iken"); ax.bar(x+.2,b,.38,color="#8d6e63",ec="#333",label="Yemekten 2 saat sonra")
    for i in range(4): ax.text(i-.2,a[i]+4,a[i],ha="center",fontsize=9); ax.text(i+.2,b[i]+4,b[i],ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(["Yavuz","Gönül","Sinan","Hülya"],fontsize=9.5); ax.set_ylim(0,320); sade(ax,None,"Kan şekeri (mg/dL)"); ax.legend(fontsize=9,frameon=False,ncol=2,loc="upper center")
q("karsilastirma","grafikli","KG8","orta","Mahalledeki sağlık taramasında dört kişinin kan şekeri ölçülüyor. Hemşire, yalnız iki ölçümü de sınırı aşanları (açken 100'ün, yemekten 2 saat sonra 140'ın üzerinde olanları) insülin testi için hastaneye yönlendirecektir.\n\n**Hemşire kimi hastaneye yönlendirmelidir?**".replace("**ve**","ve"),
["Yalnız Sinan","Gönül ve Sinan","Yalnız Gönül","Hülya ve Sinan"],
[None,"Tek ölçütü yeterli sayar; Gönül'ün açlık değeri 94'tür ve sınırın altındadır.","Sınıra en yakın yükselişi seçer; Gönül ölçütlerden yalnız birini aşmaktadır.","Hülya'nın değerlerini sınırla karşılaştırmaz; 97 ve 126 sınırların altındadır."],
"İki ölçüt birlikte sağlanmalıdır. Sinan'ın değerleri 142 ve 238'dir; ikisi de sınırın üzerindedir. Gönül'ün yemek sonrası değeri 152 olsa da açlık değeri 94'tür. Yavuz ile Hülya iki ölçümde de sınırın altındadır.","P20","Öğrenci kişilerin iki ölçümünü yalnız grafikten okur.")

q("kanit_secme","uzun şıklı","KG9","zor","Çağrı, sınıfın en kısa boylu öğrencisidir. Komşusu “Hipofizi iyi çalışmıyor olmalı.” diyor. Doktor ise boy kısalığının beslenme, aile yapısı gibi başka nedenleri de olabileceğini söylüyor.\n\n**Komşunun düşüncesini sınamak için en gerekli bilgi hangisidir?**",
["Çağrı'nın kanındaki büyüme hormonu miktarının ölçüm sonucu","Çağrı'nın kanındaki insülin miktarının ölçüm sonucu","Çağrı'nın sınıfındaki öğrencilerin boylarının ortalaması","Çağrı'nın son bir ayda yediği yemeklerin listesi"],
[None,"Ölçümü yanlış hormonda arar; insülin hipofizden değil pankreastan salgılanır.","Kısa olduğunu bir kez daha gösterir ama kısalığın nedenini açıklamaz.","Başka bir olası nedeni araştırır; hipofizin çalışması hakkında bilgi vermez."],
"Komşunun düşüncesi hipofizle ilgilidir. Hipofizin boy uzamasını sağlayan salgısı büyüme hormonudur. Bu hormonun kandaki miktarı ölçülmeden hipofizin yetersiz çalıştığı söylenemez. Sınıf ortalaması yalnız kısalığı gösterir, nedenini göstermez.")

@ciz_("P22",5.4,2.9)
def _(ax):
    ax.scatter([20,30,45,55,70,85],[1300,1450,1700,1850,2150,2500],s=60,c="#00796b",zorder=5); ax.set_xlim(0,100); ax.set_ylim(1000,2800); ax.grid(alpha=.35); sade(ax,"Kandaki tiroksin miktarı (birim)","Dinlenirken bir günde\nharcanan enerji (kcal)",False)
q("veri_yorumlama","grafikli","KG7","orta","Yaşı, boyu ve kütlesi benzer altı kişinin kanındaki tiroksin miktarı ile dinlenirken harcadıkları enerji ölçülüyor. Her nokta bir kişiyi gösteriyor.\n\n**Noktaların dağılımını en iyi anlatan cümle hangisidir?**",
["Tiroksin miktarı arttıkça harcanan enerji de artmaktadır.","Tiroksin miktarı arttıkça harcanan enerji azalmaktadır.","Harcanan enerji, tiroksin miktarına bağlı olarak değişmemektedir.","Harcanan enerji önce artmakta, sonra azalmaktadır."],
[None,"Yatay ekseni ters okur; sağdaki noktalar daha yukarıdadır.","Noktaların aynı yükseklikte olduğunu sanır; değerler 1300'den 2500'e çıkmaktadır.","Son noktaları gözden kaçırır; en sağdaki nokta en yukarıdadır."],
"Noktalar soldan sağa gidildikçe yükselmektedir. Tiroksini az olan kişi günde 1300 kcal, çok olan kişi 2500 kcal harcamıştır. Bu, tiroksinin vücudun enerji harcama hızını artırdığını düşündürür.","P22","Öğrenci iki nicelik arasındaki ilişkiyi yalnız noktaların dizilişinden çıkarır.")

tab("P23",["Hormon","Gereğinden az olursa","Gereğinden çok olursa"],[["Tiroksin","Vücut yavaş çalışır.","Vücut çok hızlı çalışır."],["Büyüme\nhormonu","Boy çok kısa kalır.","Boy aşırı uzar."],["İnsülin","Kan şekeri yüksek kalır.","Kan şekeri çok düşer."]],[1.4,2.4,2.4],5.8)
q("siniflama","tablolu","KG14","orta","Tıp müzesindeki panoda üç hormonun gereğinden az ve çok salgılanmasının sonuçları yazıyor. Rehber, ziyaretçilerden üç örneğin hepsine uyan bir kural bulmalarını istiyor.\n\n**Rehberin beklediği kural hangisidir?**",
["Hormonların azı da çoğu da vücudun düzenini bozar.","Hormonların azı zararlıdır, çoğu ise yararlıdır.","Hormonların hepsi vücudun daha hızlı çalışmasını sağlar.","Hormonların çoğu zararlıdır, azı ise etkisizdir."],
[None,"Son sütunu gözden kaçırır; çok salgılanma da üç örnekte sorun oluşturmuştur.","Yalnız tiroksin satırından genelleme yapar; insülinin görevi kan şekeriyle ilgilidir.","Orta sütunu gözden kaçırır; az salgılanma da üç örnekte sorun oluşturmuştur."],
"Panodaki her satırda hem az hem çok salgılanmanın bir sorunu vardır. Örneğin insülin azsa kan şekeri yüksek kalır, çoksa fazla düşer. Üç örneğe birden uyan kural, hormonların yeterli miktarda salgılanması gerektiğini anlatır.","P23","Öğrenci örneklerin ortak yanını yalnız panodaki tablodan çıkarır.")

GEM["P24"]=("One close-up of a bathroom sink with a single wide spout and TWO separate round taps. The left tap has a blue ring and a solid black STAR marker above it (cold water); the right tap has a red ring and a solid black TRIANGLE marker above it (hot water). Strong steam rises from the water in the basin, and a simple thermometer without numbers standing in the water shows a red column rising far ABOVE a green zone. A child's hand hesitates between the two taps, touching neither. No text, no letters, no digits.",[])
q("model_benzetme","görselli","KG12","orta","Lavabodaki suyun sıcaklığını yeşil bölgede tutmaya çalışan Mavi, bunu kan şekerinin ayarlanmasına benzetiyor. Suyun sıcaklığı kan şekerini, musluklar pankreasın iki hormonunu temsil ediyor.\n\n**Mavi'nin şimdi açması gereken musluk hangisidir ve hangi hormona benzer?**",
["Yıldızlı musluk — insülin","Yıldızlı musluk — glukagon","Üçgenli musluk — insülin","Üçgenli musluk — glukagon"],
[None,"Musluğu doğru seçer ama değeri düşüren hormonun insülin olduğunu gözden kaçırır.","Hormonu doğru seçer ama sıcak suyu açarak sıcaklığı daha da yükseltir.","Yükselen değeri daha da yükselten musluğu ve hormonu seçer."],
"Termometre yeşil bölgenin çok üstündedir; su fazla sıcaktır, yani modelde kan şekeri yüksektir. Sıcaklığı düşürmek için yıldızlı soğuk su musluğu açılmalıdır. Vücutta yükselen kan şekerini düşüren hormon insülindir.","P24","Öğrenci sıcaklığın durumunu ve muslukların türünü yalnız görselden görür.")

q("hata_bulma","bağlam","KG4","zor","Bekçi köpeğinden korkan Rıza, eve dönünce olanları fen bilgisiyle yazıyor:\n1. Korkunca böbrek üstü bezlerim adrenalin salgıladı.\n2. Adrenalin sinirlerimin içinden geçerek kalbime ulaştı.\n3. Kalbim daha hızlı attı.\n4. Tehlike geçince adrenalin azaldı, kalbim yavaşladı.\n\n**Rıza'nın yazısında düzeltilmesi gereken cümle hangisidir?**",
["1","2","3","4"],
["Adrenalini başka bir bezin salgıladığını sanır; bu cümle doğrudur.",None,"Adrenalinin kalbi yavaşlattığını sanır; bu cümle doğrudur.","Hormonun etkisinin hiç bitmediğini sanır; bu cümle doğrudur."],
"Adrenalin böbrek üstü bezlerinden salgılanır ve kalp atışını hızlandırır; tehlike geçince azalır. Hormonlar sinirlerin içinden değil, kan yoluyla taşınır. Bu yüzden 2. cümle “Adrenalin kanla kalbime ulaştı.” olmalıdır.",dogru="2")
# ===================== TEST 26-50 =====================
@ciz_("P26",5.8,4.0)
def _(ax):
    ax.axis("off"); X=[0,1,2,3]
    for i,(h,y) in enumerate([("K",[90,92,91,90]),("L",[90,150,190,215]),("M",[90,150,110,91]),("N",[90,60,42,30])]):
        a=ax.inset_axes([.1+(i%2)*.5,.62-(i//2)*.52,.37,.34]); a.plot(X,y,"-o",c="#283593",ms=4); a.set_ylim(0,240); a.set_yticks([0,90,180]); a.set_xticks(X); a.tick_params(labelsize=9); a.grid(alpha=.3); a.spines[["top","right"]].set_visible(False); a.text(.06,.85,h,transform=a.transAxes,fontsize=12,weight="bold")
    ax.text(.5,-.08,"Yatay eksen: yemekten sonra geçen süre (saat)",ha="center",fontsize=9.5,transform=ax.transAxes); ax.text(-.03,.45,"Kan şekeri (mg/dL)",rotation=90,va="center",ha="center",fontsize=9.5,transform=ax.transAxes)
q("temsil_degistirme","grafikli","KG7","orta","Öğle yemeğinde makarna yiyen sağlıklı bir kişinin kan şekeri üç saat boyunca ölçülüyor. Yemekten hemen önceki değer 90 mg/dL'dir. Pankreası yeterli insülin salgılamaktadır.\n\n**Bu kişinin ölçümlerine hangi grafik uygundur?**",["K","L","M","N"],
["Yemekten sonra şekerin hiç değişmediğini düşünür; makarnadan gelen şeker kana geçer.","İnsülinin etkisini hesaba katmaz; bu grafikte şeker düşmeden yükselmektedir.",None,"Yemekten hemen sonra şekerin düştüğünü ve normale dönmediğini düşünür."],
"Yemekten sonra şeker kana geçer ve değer yükselir. Yeterli insülin salgılandığı için bir süre sonra düşer ve başlangıç değerine yaklaşır. Önce 150'ye çıkıp sonra 91'e inen grafik M'dir.","P26","Öğrenci kan şekerinin dört farklı değişimini yalnız grafiklerden karşılaştırır.",dogru="M")

q("oncullu","öncüllü","KG8","orta","Ela ile ikiz kardeşi Eren on üç yaşındadır. Sağlık kitabında, iç salgı bezlerinin çoğunun kız ve erkeklerde ortak olduğunu, birinin ise farklı olduğunu okuyorlar.\n\n**İkizlerin iç salgı bezleriyle ilgili**\nI. İkisinde de hipofiz ve tiroit bulunur.\nII. Yalnız Ela'nın vücudunda yumurtalıklar bulunur.\nIII. Pankreas yalnız Eren'de insülin salgılar.\n\n**cümlelerinden hangileri doğrudur?**",
["Yalnız I","I ve II","II ve III","I, II ve III"],
["Eşeysel bezlerin kız ve erkekte farklı olduğunu gözden kaçırır; II de doğrudur.",None,"Pankreası eşeysel bez gibi düşünür; bu bez ikisinde de insülin salgılar.","Bütün bezlerin cinsiyete göre değiştiğini sanır; III yanlıştır."],
"Hipofiz, tiroit, böbrek üstü bezleri ve pankreas kızlarda da erkeklerde de bulunur; I doğrudur, III yanlıştır. Farklı olan eşeysel bezlerdir: kızlarda yumurtalıklar, erkeklerde testisler bulunur. Bu yüzden II doğrudur.",dogru="I ve II")

@ciz_("P28",5.8,2.8)
def _(ax):
    ad=["Karaciğer","Kalp","Kemik","Deri"]; x=np.arange(4)
    ax.bar(x-.2,[10,10,10,10],.38,color="#ef9a9a",ec="#333",label="Organa gelen kandaki hormon"); ax.bar(x+.2,[0,0,9,0],.38,color="#5c6bc0",ec="#333",hatch="..",label="Organda görülen etki")
    for i,v in enumerate([0,0,9,0]): ax.text(i-.2,10.3,"10",ha="center",fontsize=9); ax.text(i+.2,v+.3,v,ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(ad,fontsize=9.5); ax.set_ylim(0,17); sade(ax,None,"Miktar (birim)"); ax.legend(fontsize=9,frameon=False,loc="upper center",ncol=1)
q("cikarim","grafikli","KG2","zor","Araştırmacılar X adlı bir hormonun vücuttaki etkisini inceliyor. Dört organa gelen kandaki hormon miktarını ve o organda görülen etkiyi ölçüyorlar.\n\n**Araştırmacıların ölçümleri hormonlarla ilgili hangi bilgiyi destekler?**",
["Hormon kanla her organa gider ama yalnız belirli organları etkiler.","Hormon yalnız etkilediği organa giden kana karışır, ötekilere gitmez.","Hormon, kanla ulaştığı bütün organlarda aynı büyüklükte etki yapar.","Hormonun etkisi, organa gelen hormon miktarı arttıkça azalır."],
[None,"Açık renkli sütunlara bakmaz; dört organa da eşit hormon gelmiştir.","Ulaşmayı etkilemekle aynı sanır; üç organda etki sıfırdır.","Değişmeyen bir niceliği değişiyor sanır; hormon miktarı bütün organlarda 10'dur."],
"Dört organa gelen kanda hormon miktarı aynıdır: 10 birim. Buna karşın etki yalnız kemikte görülmüş, ötekilerde sıfır çıkmıştır. Demek ki hormon kanla her yere taşınır ama yalnız kendisine duyarlı hedef organı etkiler.","P28","Öğrenci hormonun nereye ulaşıp nerede etki ettiğini yalnız grafikten okur.")

q("kanit_secme","bağlam","KG10","kolay","Defterine “Her iç salgı bezi yalnız bir hormon salgılar.” yazan Cansu, bu cümlenin her bez için geçerli olduğunu düşünüyor. Ablası, tek bir örnekle bunun yanlış olduğunu gösteriyor.\n\n**Cansu'nun ablası hangi örneği vermiştir?**",
["Pankreas hem insülin hem glukagon salgılar.","Böbrek üstü bezi heyecanlanınca adrenalin salgılar.","Tiroit boyunda bulunur ve tiroksin salgılar.","Testosteron testislerden, östrojen yumurtalıklardan salgılanır."],
[None,"Tek bir hormondan söz eder; bu örnek Cansu'nun cümlesine ters düşmez.","Bezin yerini ikinci bir hormon sanır; örnekte tek hormon vardır.","İki farklı bezin birer hormonunu tek bezin iki hormonu gibi okur."],
"“Her bez yalnız bir hormon salgılar.” cümlesini çürütmek için birden çok hormon salgılayan bir bez gösterilmelidir. Pankreas kan şekerini düşüren insülini ve yükselten glukagonu salgılar. Öteki örneklerde her bez için tek hormon verilmiştir.")

GEM["P30"]=("One bright school infirmary. A girl about twelve sits at a small table; in front of her a lunch tray with rice, chicken, bread and an apple, not yet touched. She holds a pen-shaped injector (like a thick marker with a tiny covered needle) against her own upper arm, sleeve rolled up, calm face. A school nurse stands beside her with a small box of cotton. Nothing is written on the pen, no numbers, no text, no posters, no other medical devices.",[])
q("cikarim","görselli","KG17","orta","Şeker hastası olan Tuğçe'nin pankreası, kan şekerini düşüren hormonu yeterince salgılayamıyor. Okulda her öğlen revire uğruyor ve doktorunun önerdiği işlemi yapıyor.\n\n**Tuğçe'nin revirde yaptığı işlemin amacı nedir?**",
["Yemekten önce insülin alarak şekerin fazla yükselmesini önlemek","Yemekten önce glukagon alarak şekerin fazla yükselmesini önlemek","Yemekten sonra insülin alarak düşen şekeri yükseltmek","Yemekten önce tiroksin alarak iştahını azaltmak"],
[None,"Hormonların etkisini karıştırır; glukagon kan şekerini yükseltir.","Hem zamanı hem etkiyi yanlış belirler; tepsideki yemeğe dokunulmamıştır.","İşlemi yanlış beze bağlar; eksik olan tiroidin hormonu değildir."],
"Tepsideki yemeğe henüz dokunulmamıştır; Tuğçe kalem biçimli iğneyi yemekten önce uygulamaktadır. Yemek yenince kan şekeri yükselir. Pankreası yeterince insülin salgılayamadığı için dışarıdan aldığı insülin bu yükselmeyi sınırlar.","P30","Öğrenci işlemin ne olduğunu ve yemekten önce yapıldığını yalnız görselden anlar.")

tab("P31",["Bez","Bulunduğu yer","Az çalıştığında görülen"],[["K","Beynin altında","Boy uzaması yavaşlar."],["L","Midenin arkasında","Kan şekeri yüksek kalır."],["M","Boynun ön tarafında","Vücut yavaş çalışır, kişi üşür."]],[.8,2.2,3],5.7)
q("yapi_gorev","tablolu","KG15","kolay","Hastanede çalışan Orhan Bey, üç hastanın ilaç dolabını düzenliyor. Her hastada farklı bir bez az çalışmaktadır ve hastaya o bezin hormonu verilecektir.\n\n**Orhan Bey K, L ve M için sırasıyla hangi hormonları hazırlamalıdır?**",
["Büyüme hormonu, insülin, tiroksin","Büyüme hormonu, tiroksin, insülin","Tiroksin, insülin, büyüme hormonu","İnsülin, büyüme hormonu, tiroksin"],
[None,"L ile M'nin hormonlarını yer değiştirir; boyundaki bez tiroittir.","K ile M'nin hormonlarını yer değiştirir; beynin altındaki bez hipofizdir.","K ile L'nin hormonlarını yer değiştirir; midenin arkasındaki bez pankreastır."],
"K beynin altındadır ve boy uzamasıyla ilgilidir; hipofizdir, büyüme hormonu gerekir. L midenin arkasındadır ve kan şekerini etkiler; pankreastır, insülin gerekir. M boyundadır ve vücudun çalışma hızını ayarlar; tiroittir, tiroksin gerekir.","P31","Öğrenci bezlerin yerini ve belirtisini yalnız tablodan okur.")

@ciz_("P32",5.6,3.0)
def _(ax):
    x=[1,2,3,4,5,6,7,8]; ax.plot(x,[50,50,40,25,15,10,10,10],"-o",c="#6a1b9a",label="Hipofizin tiroide gönderdiği hormon"); ax.plot(x,[60,60,58,48,36,25,18,15],"--s",c="#00796b",label="Tiroksin")
    ax.set_ylim(0,92); ax.set_xticks(x); sade(ax,"Gün","Kandaki miktar (birim)"); ax.legend(fontsize=9,frameon=False,loc="upper right")
q("cikarim","grafikli","KG17","zor","Hipofizi tedavi edilen bir hastanın kanında sekiz gün boyunca iki hormon ölçülüyor. Hastanın tiroit bezinde hiçbir hastalık yoktur.\n\n**İki hormondaki değişimin en uygun açıklaması hangisidir?**",
["Hipofizin gönderdiği hormon azalınca tiroit daha az uyarılmış ve tiroksin azalmıştır.","Tiroksin önce azalmış, bu yüzden hipofizin gönderdiği hormon sonradan azalmıştır.","Hipofiz ile tiroit ayrı çalışır; iki hormon birbirinden bağımsız olarak azalmıştır.","Hipofizin gönderdiği hormon azalınca tiroit daha çok tiroksin salgılamıştır."],
[None,"Sırayı ters okur; 3. günde önce hipofizin hormonu belirgin azalmıştır.","İki bezin ilişkisini yok sayar; bir hormon azaldıkça öteki de ardından azalmıştır.","Tiroksin çizgisini yükseliyor sanır; miktar 60'tan 15'e inmiştir."],
"Hipofizin hormonu 3. günden başlayarak hızla azalmış, tiroksin ise biraz sonra azalmaya başlamıştır. Tiroit sağlıklı olduğuna göre azalmanın nedeni bezin kendisi değildir. Hipofizden gelen uyarı azalınca tiroit de daha az tiroksin salgılamıştır.","P32","Öğrenci hangi hormonun önce azaldığını yalnız grafikten görür.")

GEM["P33"]=("One simplified cutaway illustration, no full body. At the bottom a brown kidney with a small yellow cap-shaped gland on top of it. A transparent red blood vessel starts at the gland and rises in a smooth curve to a red heart at the top. Inside the vessel, among pale red round blood cells, many small bright YELLOW droplets move upward with small direction arrows; near the gland the droplets are entering the vessel. The heart has curved motion lines showing strong beating. No nerves, no other organs, no text.",[])
q("cikarim","görselli","KG12","kolay","Bir animasyon stüdyosu, korku filminin en heyecanlı yerinde izleyicinin vücudunda olanları çiziyor. Çizimde sarı damlacıklar bir yerden çıkıp kırmızı borunun içinde ilerliyor.\n\n**Stüdyonun çizimindeki sarı damlacıklar neyi gösterir?**",
["Böbrek üstü bezinden kana karışan adrenalini","Kalpten çıkıp beze giden besin parçalarını","Böbrekten süzülüp dışarı atılan idrarı","Beyinden gelip kalbe giden sinir iletisini"],
[None,"Okların yönünü ters okur; damlacıklar bezden kalbe doğru ilerlemektedir.","Bezi böbreğin parçası sanır; damlacıklar böbrekten değil üstündeki bezden çıkar.","Taşıma yolunu sinir sanır; damlacıklar kan damarının içindedir."],
"Damlacıklar böbreğin üstündeki şapka biçimli bezden çıkıp kan damarına girmekte ve kalbe ulaşmaktadır. Korku ve heyecan anında böbrek üstü bezleri adrenalin salgılar. Adrenalin kanla taşınır ve kalbin hızlı atmasını sağlar.","P33","Öğrenci damlacıkların nereden çıkıp nasıl taşındığını yalnız çizimden görür.")

GEM["P34"]=("Two panels side by side with the same young man wearing a green jacket on the same mountain path. Panel 1 (left): he sits relaxed on a rock, eyes half open, mouth closed, breathing calmly, pale normal face; a small heart icon on his chest with ONE thin curved line around it. Panel 2 (right): a wild boar runs toward him from the bushes; he is already jumping up to run, eyes wide open, mouth open breathing fast, face red and sweating; the heart icon on his chest is larger with FOUR bold curved lines. No text, no numbers.",["1. an","2. an"])
q("varsayim","uzun şıklı","KG5","zor","Dağ yolunda dinlenen Kaya'nın karşısına aniden bir yaban domuzu çıkıyor. Kaya'nın vücudunda birkaç saniye içinde değişiklikler oluyor.\n\n**Kaya'nın böbrek üstü bezleri adrenalin salgılamasaydı 2. an için ne beklenirdi?**",
["Kalbi ve solunumu yeterince hızlanmaz, kaçması daha güç olurdu.","Kalbi ve solunumu daha çok hızlanır, kaçması daha kolay olurdu.","Kalbi hızlanır ama gözleri görmez, domuzu fark edemezdi.","Kan şekeri hızla düşer, boyunun uzaması bir süre dururdu."],
[None,"Adrenalinin etkisini ters bilir; hızlanmayı sağlayan bu hormondur.","Görmeyi adrenaline bağlar; görme göz ve beyinle ilgilidir.","Adrenalini insülin ve büyüme hormonuyla karıştırır; tehlike anının hormonu adrenalindir."],
"2. anda kalp çok daha güçlü çarpmakta, Kaya hızlı nefes almakta ve terlemektedir. Bu değişiklikler adrenalinin etkisidir ve kaslara daha çok kan gitmesini sağlayarak kaçmayı kolaylaştırır. Hormon salgılanmasaydı bu hızlanma yetersiz kalırdı.","P34","Öğrenci iki an arasındaki bedensel farkları yalnız görselden bulur.")

@ciz_("P35",5.8,2.0)
def _(ax):
    alan(ax,12,4.2); s=[("Başla","Hipofiz"),("Büyüme\nhormonu","Tiroit"),("Tiroksin","Pankreas"),("Östrojen","Böbrek\nüstü bezi"),("Adrenalin","Bitir")]
    for i,(a,b) in enumerate(s):
        x=.05+i*2.4; ax.add_patch(Rectangle((x,.9),2.3,2.9,fc="#fffde7",ec="#333",lw=1.5)); ax.plot([x,x+2.3],[2.35,2.35],c="#333",lw=1.2)
        ax.text(x+1.15,3.08,a,ha="center",va="center",fontsize=9.5); ax.text(x+1.15,1.62,b,ha="center",va="center",fontsize=9.5,weight="bold"); ax.text(x+1.15,.4,f"{i+1}. taş",ha="center",va="center",fontsize=9.5)
q("hata_bulma","görselli","KG4","kolay","Bez-hormon dominosunda her taşın üstünde bir hormon, altında bir bez yazıyor. Bir taşın altındaki bezin hormonu, **sonraki** taşın üstünde bulunmalıdır. Oyunda bir yerde bu kural bozulmuştur.\n\n**Üstündeki hormon, bir önceki taşta yazan bezden salgılanmayan taş kaçıncı taştır?**".replace("**sonraki**","sonraki"),
["2","3","4","5"],
["Hipofiz ile büyüme hormonunun uyduğunu gözden kaçırır.","Tiroit ile tiroksinin uyduğunu gözden kaçırır.",None,"Böbrek üstü bezi ile adrenalinin uyduğunu gözden kaçırır."],
"1. taşın altındaki hipofizden sonra büyüme hormonu, 2. taşın altındaki tiroitten sonra tiroksin gelmiştir; bunlar doğrudur. 3. taşın altında pankreas vardır ama 4. taşın üstünde östrojen yazar. Pankreas insülin ve glukagon salgılar; östrojen yumurtalıklardan salgılanır.","P35","Öğrenci taşların üst ve altındaki sözcükleri yalnız görselden okur.",dogru="4")

@ciz_("P36",5.4,3.0)
def _(ax):
    x=[50,70,90,110,130,150]; ax.plot(x,[5,10,20,45,70,85],"-o",c="#1565c0",label="P hormonu"); ax.plot(x,[80,60,30,18,10,6],"--s",c="#e65100",label="R hormonu"); ax.set_xticks(x); ax.set_ylim(0,110); sade(ax,"Kan şekeri (mg/dL)","Kandaki hormon miktarı\n(birim)"); ax.legend(fontsize=9,frameon=False,loc="upper center",ncol=2)
q("oncullu","öncüllü","KG3","zor","Pankreasın salgıladığı iki hormon, P ve R harfleriyle adlandırılıyor. Sağlıklı gönüllülerin kan şekeri değiştikçe bu hormonların miktarı da ölçülüyor.\n\n**Ölçümlerden yararlanılarak**\nI. P hormonu insülindir.\nII. R hormonu, kan şekeri düştüğünde daha çok salgılanır.\nIII. Kan şekeri 90 mg/dL iken iki hormon da hiç salgılanmaz.\n\n**yorumlarından hangilerine ulaşılabilir?**",
["Yalnız II","I ve II","I ve III","I, II ve III"],
["P'nin şeker yükseldikçe arttığını ve bunun insüline uyduğunu gözden kaçırır.",None,"R'nin düşük şekerde arttığını görmez; ayrıca 90'da iki hormon da vardır.","90 mg/dL'deki değerleri okumaz; P 20, R 30 birimdir."],
"P hormonu kan şekeri yükseldikçe artmaktadır; şekeri düşüren insülin böyle davranır, I doğrudur. R hormonu kan şekeri azaldıkça artmaktadır; bu glukagondur, II doğrudur. 90 mg/dL'de P 20, R 30 birimdir; ikisi de salgılanmaktadır, III yanlıştır.","P36","Öğrenci iki hormonun kan şekerine göre değişimini yalnız grafikten okur.",dogru="I ve II")

q("cikarim","bağlam","KG6","kolay","Rekorlar kitabında boyu 2 metre 72 santimetreye ulaşan bir adamın yaşamı anlatılıyor. Yazıya göre adam çocukluğunda yaşıtlarından çok daha hızlı uzamış ve bunun nedeni bir bezinin aşırı çalışmasıymış.\n\n**Yazıda sözü edilen bez ve aşırı salgılanan hormon hangisidir?**",
["Hipofiz — büyüme hormonu","Tiroit — tiroksin","Pankreas — glukagon","Böbrek üstü bezi — adrenalin"],
[None,"Vücudun çalışma hızını ayarlayan hormonu boyu uzatan hormon sanır.","Kan şekerini yükselten hormonu boyu uzatan hormon sanır.","Heyecan anında salgılanan hormonu boyu uzatan hormon sanır."],
"Sonuç, aşırı boy uzamasıdır. Boy uzamasını sağlayan hormon büyüme hormonudur ve hipofizden salgılanır. Çocuklukta bu hormon gereğinden fazla salgılanırsa boy aşırı uzar. Tiroksin, glukagon ve adrenalinin asıl görevleri farklıdır.")

GEM["P38"]=("Four separate puzzle pieces laid out in one row on a plain wooden surface, each piece showing one drawn organ on white. Piece 1: a side view of the lower part of a brain with a tiny pink pea-shaped gland hanging under it, the gland coloured strongly. Piece 2: a windpipe with a butterfly-shaped reddish gland wrapped around its front. Piece 3: a stomach outlined faintly in grey, and behind and below it a long yellow leaf-shaped organ, coloured strongly. Piece 4: two brown kidneys, each with a small orange cap-shaped gland on top, the caps coloured strongly. No text, no numbers, no arrows.",["1","2","3","4"])
q("yapi_gorev","görselli","KG8","kolay","Bez yapbozunda her oyuncu bir ipucu kartı çekiyor. Serhat'ın kartında şu yazıyor: “Kan şekerini hem düşürebilen hem yükseltebilen bezin parçasını al.”\n\n**Serhat hangi parçayı almalıdır?**",
["3. parça","1. parça","2. parça","4. parça"],
[None,"Beynin altındaki hipofizi seçer; bu bez büyüme hormonu salgılar.","Soluk borusunun önündeki tiroidi seçer; bu bez tiroksin salgılar.","Böbreklerin üstündeki bezleri seçer; bunlar adrenalin salgılar, şekeri düşürmez."],
"Kan şekerini insülinle düşüren, glukagonla yükselten bez pankreastır. Pankreas midenin arkasında ve altında duran, yaprak biçimli uzun organdır; 3. parçada gösterilmiştir. Öteki parçalarda hipofiz, tiroit ve böbrek üstü bezleri vardır.","P38","Öğrenci hangi parçada pankreasın olduğunu yalnız görselden tanır.")

@ciz_("P39",5.8,3.7)
def _(ax):
    alan(ax,12,7.8); 
    for y,s,c in [(6.4,"Kafatasının içinde mi bulunur?","K"),(4.4,"Kan şekerini düşüren\nhormon salgılar mı?","L"),(2.4,"Tehlike anında salgısı\nbirden artar mı?","M")]:
        kut(ax,.2,y-.1,6.2,1.3,s,"#e3f2fd"); okk(ax,(6.4,y+.55),(9.4,y+.55)); ax.text(7.9,y+.75,"Evet",ha="center",fontsize=9.5,weight="bold"); kut(ax,9.4,y-.1,1.6,1.3,c,"#fff176",12,True); okk(ax,(3.3,y-.1),(3.3,y-.65)); ax.text(3.6,y-.4,"Hayır",fontsize=9.5,weight="bold",va="center")
    kut(ax,2.5,.4,1.6,1.3,"N","#fff176",12,True)
q("dallanmis_agac","görselli","KG8","orta","Hipofiz, tiroit, pankreas ve böbrek üstü bezi için bir ayırma anahtarı hazırlanıyor. Her bez, sorulara verilen “evet” ya da “hayır” cevabına göre bir kutuya yerleşecektir.\n\n**Tiroit bu anahtarda hangi kutuya yerleşir?**",
["N","K","L","M"],
[None,"Tiroidin kafatasının içinde olduğunu sanır; tiroit boyundadır.","Tiroksinin kan şekerini düşürdüğünü sanır; bunu insülin yapar.","Tiroksinin tehlike anında birden arttığını sanır; bu adrenalinin özelliğidir."],
"Tiroit boyundadır, kafatasının içinde değildir: hayır. Kan şekerini düşüren insülini pankreas salgılar: hayır. Tehlike anında birden artan adrenalini böbrek üstü bezi salgılar: hayır. Üç soruya da “hayır” cevabı alan tiroit N kutusuna yerleşir.","P39","Öğrenci soruları ve kutulara giden yolları yalnız anahtardan izler.")

q("deney_tasarimi","bağlam","KG11","orta","Bir balık çiftliğinde aynı yaşta 200 alabalık iki eşit havuza ayrılıyor. Yem, su sıcaklığı ve havuz büyüklüğü aynıdır. Yalnız bir havuzdaki balıklara büyüme hormonu veriliyor ve altı ay sonra bütün balıkların boyu ölçülüyor.\n\n**Çiftlikte yapılan deneyin bağımsız ve bağımlı değişkeni hangisinde doğru verilmiştir?**",
["Bağımsız: hormon verilmesi — Bağımlı: balıkların boyu","Bağımsız: balıkların boyu — Bağımlı: hormon verilmesi","Bağımsız: verilen yem — Bağımlı: balıkların boyu","Bağımsız: hormon verilmesi — Bağımlı: su sıcaklığı"],
[None,"Değiştirilen ile ölçüleni ters yazar; balıkların boyu deneyin sonucudur.","Sabit tutulan koşulu değiştirilen sanır; yem iki havuzda da aynıdır.","Sabit tutulan koşulu ölçülen sonuç sanır; sıcaklık iki havuzda aynıdır."],
"Araştırmacının bilerek değiştirdiği tek koşul hormon verilmesidir; bu bağımsız değişkendir. Bundan etkilenip etkilenmediğine bakılan ve ölçülen balıkların boyudur; bu bağımlı değişkendir. Yem, sıcaklık ve havuz büyüklüğü sabit tutulmuştur.")

@ciz_("P41",5.4,2.8)
def _(ax):
    x=[4,6,8,10,12,14,16]; y=[3,3,4,8,28,55,70]; ax.plot(x,y,"-o",c="#ad1457"); ax.set_ylim(0,80); ax.set_xticks(x); sade(ax,"Yaş (yıl)","Kandaki eşeysel hormon\nmiktarı (birim)")
    for a,b in zip(x,y): ax.text(a-.15,b+3,b,ha="right" if b>20 else "center",fontsize=9)
q("veri_yorumlama","grafikli","KG15","kolay","Ergenlikte vücutta görülen değişikliklerde eşeysel hormonlar etkilidir. Doktor Meltem, bir çocuğun kanındaki eşeysel hormon miktarını yıllar boyunca izlemiştir.\n\n**Ergenlikle ilgili değişikliklerin bu çocukta hangi yaşlar arasında başlamış olması beklenir?**",
["10 - 12","4 - 6","6 - 8","14 - 16"],
[None,"Çizginin başladığı yeri seçer; bu yaşlarda hormon miktarı hiç değişmemiştir.","Bir birimlik artışı başlangıç sayar; miktar bu yaşlarda hemen hemen sabittir.","En yüksek değere bakar; artış bu yaşlardan çok önce başlamıştır."],
"Hormon miktarı 10 yaşına kadar düşük ve hemen hemen sabittir. 10 ile 12 yaş arasında 8'den 28'e çıkarak ilk belirgin artışını yapmıştır. Ergenlik değişiklikleri bu hormonlarla başladığından bu yaşlarda görülmeye başlaması beklenir.","P41","Öğrenci belirgin artışın hangi yaşlarda başladığını yalnız grafikten bulur.")

GEM["P42"]=("Two horizontal blood vessel segments stacked one above the other, each cut open so the inside is visible. Upper vessel: crowded with many (about 25) small white sugar cubes among a few pale red blood cells. Lower vessel: the same vessel with only a few (about 8) sugar cubes among the same number of red blood cells. Between the two vessels one large vertical arrow pointing DOWN on the left side marked with a solid black STAR, and one large vertical arrow pointing UP on the right side marked with a solid black TRIANGLE. No text, no other objects.",[])
q("oncullu","öncüllü","KG16","zor","Aynı kan damarının iki farklı andaki hâli üst üste çizilmiştir. Oklar, damarın bir durumdan ötekine geçişini; küp şekerler kandaki şekeri gösteriyor.\n\n**Çizimdeki oklarla ilgili**\nI. Yıldızlı ok, insülinin etkisini gösterebilir.\nII. Üçgenli ok, uzun süren açlıkta glukagonun etkisini gösterebilir.\nIII. İki geçişte de etkili olan hormonları farklı bezler salgılar.\n\n**söylenenlerden hangileri doğrudur?**",
["Yalnız I","Yalnız III","I ve II","I, II ve III"],
["Üçgenli okun şekeri artırdığını fark etmez; glukagon kan şekerini yükseltir.","Hormonların etkilerini karıştırır ve ikisinin de pankreastan salgılandığını unutur.",None,"İki zıt etkiyi iki ayrı beze bağlar; insülin de glukagon da pankreastan salgılanır."],
"Yıldızlı ok çok şekerli damardan az şekerli damara gider; kan şekerini düşüren hormon insülindir, I doğrudur. Üçgenli ok az şekerliden çok şekerliye gider; açlıkta bunu glukagon sağlar, II doğrudur. İki hormonu da pankreas salgılar; III yanlıştır.","P42","Öğrenci okların hangi durumdan hangisine gittiğini yalnız çizimden görür.",dogru="I ve II")

q("kanit_secme","uzun şıklı","KG18","zor","Bilim söyleşisinde Prof. Aksoy “İç salgı bezleri birbirinden habersiz çalışmaz.” diyor. Dinleyiciler bu görüşü destekleyen bir araştırma sonucu arıyor.\n\n**Hangi araştırma sonucu Prof. Aksoy'un görüşünü destekler?**",
["Hipofizi zarar gören hayvanlarda tiroit bezi de daha az tiroksin salgılamıştır.","Heyecanlanan kişilerde böbrek üstü bezleri daha çok adrenalin salgılamıştır.","Yemek yiyen kişilerde pankreas daha çok insülin salgılamaya başlamıştır.","Boyu kısa olan çocuklarda büyüme hormonunun az salgılandığı görülmüştür."],
[None,"Bir bezin dış uyarıyla çalıştığını gösterir; ikinci bir bezden söz etmez.","Bir bezin kan şekerine göre çalıştığını gösterir; bezler arasında ilişki kurmaz.","Bir hormonun azlığının sonucunu gösterir; başka bir bezi içermez."],
"Görüşü desteklemek için bir bezdeki değişikliğin başka bir bezi etkilediği gösterilmelidir. Hipofiz zarar görünce tiroidin de az çalışması tam olarak budur; hipofiz tiroidi uyarır. Öteki sonuçlarda yalnız tek bir bezin çalışması anlatılmıştır.")

@ciz_("P44",5.8,3.5)
def _(ax):
    alan(ax,12,7.2)
    for i,(h,v) in enumerate([("Tiroksin",[90,165,95]),("Büyüme\nhormonu",[95,85,160]),("İnsülin",[160,90,85])]):
        y=4.35-i*1.95; ax.text(1.3,y+.45,h,ha="center",va="center",fontsize=9.5,weight="bold")
        for j,a in enumerate(v):
            x=4+j*3; ax.add_patch(Wedge((x,y),1.15,120,180,fc="#fff",ec="#333",hatch="//")); ax.add_patch(Wedge((x,y),1.15,60,120,fc="#c8e6c9",ec="#333")); ax.add_patch(Wedge((x,y),1.15,0,60,fc="#ffcc80",ec="#333"))
            r=np.radians(a); ax.plot([x,x+1.0*np.cos(r)],[y,y+1.0*np.sin(r)],c="#b71c1c",lw=3,zorder=6); ax.add_patch(Circle((x,y),.12,fc="#333",zorder=7))
    for j in range(3): ax.text(4+j*3,6.2,f"{j+1}. rapor",ha="center",fontsize=10,weight="bold")
    ax.text(6.3,6.85,"Çizgili: az      Yeşil: normal      Turuncu: çok",ha="center",fontsize=9.5)
q("temsil_degistirme","görselli","KG15","zor","Hastanede üç hastanın raporlarındaki adlar silinmiştir. Hastaların yakınmaları bilinmektedir:\n• Şule: Kan şekeri sürekli yüksek.\n• Metin: Yaşıtlarına göre çok az uzuyor.\n• Zerrin: Çok üşüyor, hareketleri yavaşladı.\n\n**1, 2 ve 3. raporlar sırasıyla kimlere aittir?**",
["Şule, Zerrin, Metin","Zerrin, Şule, Metin","Metin, Zerrin, Şule","Şule, Metin, Zerrin"],
[None,"Yüksek şekeri tiroksine bağlar; 1. raporda az olan hormon insülindir.","Uzamayı insüline bağlar; insülinin azlığı kan şekerini yükseltir.","Tiroksin ile büyüme hormonunun görevlerini yer değiştirir."],
"1. raporda ibre yalnız insülinde “az” bölgesindedir; insülin azsa kan şekeri yüksek kalır, rapor Şule'nindir. 2. raporda tiroksin azdır; vücut yavaş çalışır ve kişi üşür, rapor Zerrin'indir. 3. raporda büyüme hormonu azdır; rapor Metin'indir.","P44","Öğrenci her raporda hangi hormonun az olduğunu yalnız göstergelerden okur.")

q("cikarim","bağlam","KG2","zor","Tiroit bezi ameliyatla tamamen alınan Vildan Hanım, doktorunun önerisiyle her sabah tiroksin içeren bir ilaç kullanıyor. Kontrolde bütün hormonlarının normal olduğu görülüyor.\n\n**Vildan Hanım'ın vücudunda ameliyattan sonra değişen durum hangisidir?**",
["Tiroksinin geldiği kaynak","İnsülinin salgılandığı bez","Tiroksinin vücuttaki görevi","Hormonların taşınma yolu"],
[None,"Ameliyatın pankreası da etkilediğini sanır; insülin yine pankreastan salgılanır.","İlaçla alınan tiroksinin başka iş yaptığını sanır; görevi yine aynıdır.","İlaçla alınan hormonun kanla taşınmadığını sanır; taşınma yine kanla olur."],
"Ameliyattan önce tiroksini tiroit bezi salgılıyordu, şimdi ilaçla dışarıdan alınmaktadır; değişen, hormonun kaynağıdır. Tiroksin yine kanla taşınır ve vücudun çalışma hızını ayarlar. Pankreas gibi öteki bezler de çalışmalarını sürdürür.")

@ciz_("P46",5.4,2.8)
def _(ax):
    ax.axvspan(1,10,color="#cfd8dc",alpha=.8); ax.text(5.5,22.6,"Uyuyor",ha="center",fontsize=10,weight="bold")
    x=[0,1,2,3,4,6,8,10,12]; ax.plot(x,[2,3,18,20,12,8,5,3,2],"-o",c="#311b92",ms=5); ax.set_ylim(0,25.5); ax.set_xticks(range(0,13,2)); ax.set_xticklabels(["21.00","23.00","01.00","03.00","05.00","07.00","09.00"]); sade(ax,"Saat","Kandaki büyüme\nhormonu (birim)")
q("veri_yorumlama","grafikli","KG18","kolay","Dedesi Yaman'a “Uyusun da büyüsün” ninnisinin boşuna söylenmediğini anlatıyor. Bir çocuğun kanındaki büyüme hormonu gece boyunca ölçülerek grafiğe aktarılmıştır.\n\n**Dedenin sözünü destekleyen bulgu hangisidir?**",
["Büyüme hormonunun uykunun ilk saatlerinde en yüksek değere çıkması","Büyüme hormonunun uyku boyunca hiç değişmeden kalması","Büyüme hormonunun uyandıktan sonra en yüksek değere çıkması","Büyüme hormonunun uykuya dalınca hızla sıfıra inmesi"],
[None,"Çizginin yükselip alçaldığını görmez; miktar uykuda 20 birime kadar çıkmıştır.","Sabah değerini en yüksek sanır; 07.00'den sonra miktar 3 ve 2 birimdir.","Uykunun hormonu durdurduğunu sanır; miktar uykuya dalınca artmıştır."],
"Çocuk 22.00'de uykuya dalmış, büyüme hormonu 24.00'te 20 birimle en yüksek değerine ulaşmıştır. Uyanık olduğu saatlerde miktar 2-3 birimdir. Büyüme hormonu boy uzamasını sağladığı için bu bulgu uykunun büyümeye katkısını destekler.","P46","Öğrenci hormonun ne zaman en yüksek olduğunu yalnız grafikten okur.")

q("siniflama","bağlam","KG8","kolay","**Aşağıdakilerden hangisi hormonların ortak özelliklerinden biridir?**",
["İç salgı bezlerinden salgılanıp kanla taşınmaları","Yalnız ergenlik döneminde salgılanmaları","Salgılandıkları bezin dışına çıkmamaları","Vücudun bütün organlarını aynı biçimde etkilemeleri"],
[None,"Eşeysel hormonlardaki artışı bütün hormonlara geneller.","Hormonların kanla uzak organlara ulaştığını gözden kaçırır.","Hormonların yalnız hedef organlarını etkilediğini gözden kaçırır."],
"Hormonlar iç salgı bezlerinde üretilir, doğrudan kana verilir ve kanla taşınır. Yaşamın her döneminde salgılanırlar; örneğin insülin bebeklikte de vardır. Her hormon, vücudun tamamını değil, kendi hedef organlarını etkiler.",baglam=False)

q("oncullu","öncüllü","KG17","orta","Sağlık dersinde öğrenciler torbadan olay kartları çekip ilgili hormonu söylüyor. Nalan'ın çektiği üç kartta şunlar yazıyor.\n\nI. Sınavı başlayan öğrencinin avuçlarının terlemesi — adrenalin\nII. On dört yaşındaki erkekte sakal çıkmaya başlaması — testosteron\nIII. Öğün atlayan birinde düşen kan şekerinin yükseltilmesi — insülin\n\n**Nalan'ın kartlarındaki eşleştirmelerden hangileri doğrudur?**",
["Yalnız II","I ve II","I ve III","II ve III"],
["Heyecanla terlemenin adrenalinin etkisi olduğunu gözden kaçırır; I de doğrudur.",None,"Kan şekerini yükselten hormonu insülin sanır; bu görev glukagonundur.","Heyecanla ilgili kartı eler ve insülinin etkisini ters bilir."],
"Heyecanlanınca adrenalin artar; terleme ve kalp atışının hızlanması görülür, I doğrudur. Erkeklerde sakal çıkması eşeysel hormon olan testosteronun etkisidir, II doğrudur. Düşen kan şekerini insülin değil glukagon yükseltir, III yanlıştır.",dogru="I ve II")

GEM["P49"]=("One classroom felt board with a simple dark-blue human torso and head cut from felt, no body details. Four felt organs in bright colours are stuck on it, two of them in WRONG places. Correct: a tiny pink pea shape under the brain inside the head; two small orange caps on two brown kidneys in the lower back area. Wrong: the YELLOW leaf-shaped organ (pancreas) is stuck on the front of the NECK, and the RED butterfly-shaped organ (thyroid) is stuck in the upper BELLY where the stomach would be. The shapes must be clearly recognisable by form and colour. No text, no arrows, no markers.",[])
q("hata_bulma","görselli","KG16","zor","Keçeden vücut panosu hazırlayan Pınar, dört bezi yapıştırıyor. Öğretmeni “Bezlerin biçimi doğru ama ikisinin yeri karışmış.” diyor.\n\n**Pınar'ın panosunda yerleri karışan bezlerin salgıladığı hormonlar hangileridir?**",
["Tiroksin ve insülin","Büyüme hormonu ve tiroksin","Adrenalin ve insülin","Büyüme hormonu ve adrenalin"],
[None,"Hipofizin yanlış yerde olduğunu sanır; bezelye biçimli bez beynin altındadır.","Böbrek üstü bezlerinin yanlış yerde olduğunu sanır; bunlar böbreklerin üstündedir.","Doğru yerdeki iki bezi seçer; bu bezlerin yerleri değişmemiştir."],
"Panoda kelebek biçimli tiroit karına, yaprak biçimli pankreas boyna yapıştırılmıştır; bu ikisinin yeri karışmıştır. Tiroit tiroksin, pankreas insülin (ve glukagon) salgılar. Beynin altındaki hipofiz ile böbreklerin üstündeki bezler doğru yerdedir.","P49","Öğrenci hangi bezlerin yanlış yerde olduğunu yalnız panodan görür.")

q("yapi_gorev","bağlam","KG13","zor","Yazar adayı Fikret'in öyküsünden: “Çığ sesini duyunca kalbim küt küt attı. Kulübeye sığındık, iki gün aç kaldık ama kan şekerimiz çok düşmedi. Bir yıl sonra döndüğümde çocukluğumun ceketi bana olmuyordu; boyum bir karış uzamıştı.” Editör, bu üç olayı sağlayan bezleri dipnotta yazacaktır.\n\n**Editör dipnotta en az hangi bezlere yer vermelidir?**",
["Böbrek üstü bezi, pankreas, hipofiz","Böbrek üstü bezi, tiroit, pankreas","Pankreas, hipofiz, eşeysel bezler","Böbrek üstü bezi, hipofiz"],
[None,"Boy uzamasını tiroide bağlar ve büyüme hormonunu salgılayan bezi dışarıda bırakır.","Korku anındaki kalp atışını sağlayan bezi atlar, yerine eşeysel bezi yazar.","Açlıkta kan şekerini koruyan glukagonun pankreastan salgılandığını atlar."],
"Çığ sesiyle kalbin hızlanması adrenalinin etkisidir; böbrek üstü bezi yazılmalıdır. Açlıkta kan şekerinin çok düşmemesini glukagon sağlar; pankreas yazılmalıdır. Boyun uzaması büyüme hormonuyla olur; hipofiz yazılmalıdır. Üç olay için en az üç bez gerekir.")
# ===================== OYSS =====================
@ciz_("P51",5.6,2.8)
def _(ax):
    x=[0,1,2,3,4,5]; ax.plot(x,[95,90,86,84,85,84],"-o",c="#00695c",label="Kan şekeri (mg/dL)"); ax.plot(x,[20,28,38,48,56,60],"--s",c="#e65100",label="Glukagon (birim)")
    for a,b,c in zip(x,[95,90,86,84,85,84],[20,28,38,48,56,60]): ax.text(a,b+4,b,ha="center",fontsize=9); ax.text(a,c-13,c,ha="center",fontsize=9)
    ax.set_ylim(0,140); sade(ax,"Yüzmeye başladıktan sonra geçen süre (saat)","Ölçülen değer"); ax.legend(fontsize=9,frameon=False,ncol=2,loc="upper center")
oy("veri_yorumlama","orta","Boğazı geçmeye hazırlanan bir uzun mesafe yüzücüsü, beş saatlik antrenmanda hiçbir şey yemiyor. Antrenörü her saat kan örneği alıp sonuçları grafiğe işliyor.",[
("**Beş saatte kan şekerinin ve glukagonun nasıl değiştiğini, grafikteki verilerle belirleyiniz.**","Kan şekeri 95'ten 84'e inmiş, özellikle 2. saatten sonra hemen hemen aynı kalmıştır. Glukagon 20 birimden 60 birime çıkmıştır.",2,"Kan şekeri ve glukagondaki değişimin her biri veriyle yazılırsa 1'er puandır; “ikisi de değişti” diyen cevap puan almaz."),
("**Yüzücü yemek yemediği hâlde kan şekerinin fazla düşmemesinin nedenini açıklayınız.**","Kan şekeri düşmeye başlayınca pankreas daha çok glukagon salgılar. Glukagon kan şekerini yükselttiği için harcanan şekerin yerine konması sağlanır ve değer fazla düşmez.",3,"Glukagonun arttığını yazmak 1 puan, kan şekerini yükselttiğini yazmak 1 puan, bezin pankreas olduğunu yazmak 1 puandır; nedeni insüline bağlayan cevap 0 puandır.")],"P51")

GEM["P52"]=("One cutaway side view of a wooden sailing ship at sea with five crew members in separate places. On the bridge a captain looks through a telescope and signals to all others with a raised arm. Below deck: a cook ladling food from a pot into bowls; on the mast a sailor pulling a rope to turn a sail; at the bow a lookout ringing a big alarm bell and pointing at a rock ahead; in the engine corner a stoker feeding a stove that sets the ship's working speed. Every person is clearly visible and busy. No text, no flags with symbols, no numbers.",[])
oy("model_benzetme","orta","Bir öğrenci, iç salgı bezlerini yelkenli geminin mürettebatına benzetiyor. Kaptan herkese işaret veriyor, aşçı yiyecek dağıtıyor, gözcü tehlike anında çanı çalıyor, ateşçi geminin çalışma hızını ayarlıyor.",[
("**Kaptan, aşçı, gözcü ve ateşçinin hangi iç salgı bezlerine benzetilebileceğini belirleyiniz.**","Kaptan hipofize, aşçı pankreasa, gözcü böbrek üstü bezine, ateşçi tiroide benzer.",4,"Her doğru eşleştirme 1 puandır; bez yerine hormon adı yazan cevap (gözcü-adrenalin gibi) o eşleştirmeden puan almaz."),
("**Gemidekilerden biri görevini yapmazsa ne olacağını düşünerek bezler hakkında bir genelleme yazınız.**","Örnek: Biri görevini yapmazsa bütün gemi etkilenir. Bezlerin de görevleri farklıdır ama birlikte çalışırlar; birinin az ya da çok çalışması bütün vücudun düzenini bozar.",2,"Bir bezin bozulmasının bütün vücudu etkilediğini yazmak 2 puan; yalnız gemiyi anlatıp bezlere bağlamayan cevap 1 puandır.")],"P52")

tab("P53",["Hormon","Salgılandığı bez","Görevi"],[["Büyüme hormonu","Hipofiz","Boy uzamasını sağlar."],["Tiroksin","Tiroit","Kan şekerini düşürür."],["Glukagon","Böbrek üstü bezi","Kan şekerini yükseltir."],["Adrenalin","Böbrek üstü bezi","Heyecanda kalp atışını\nhızlandırır."]],[1.8,1.9,2.4],5.8)
oy("hata_bulma","kolay","Gökhan, sınıf dergisi için bir hormon tablosu hazırlıyor. Derginin editörü, tabloda iki kutunun hatalı olduğunu söyleyerek yazıyı geri gönderiyor.",[
("**Tablodaki iki hatalı bilgiyi belirleyiniz.**","Tiroksinin görevi (kan şekerini düşürür) ve glukagonun salgılandığı bez (böbrek üstü bezi) hatalıdır.",2,"Her hatalı kutu 1 puandır; satırı söyleyip hangi bilginin hatalı olduğunu yazmayan cevap o satırdan puan almaz."),
("**Hatalı iki kutuya yazılması gereken doğru bilgileri yazınız.**","Tiroksin: Vücudun çalışma (enerji harcama) hızını ayarlar. Glukagon: Pankreastan salgılanır.",4,"Her doğru düzeltme 2 puandır; tiroksin için yalnız “büyümeye yardım eder” yazan cevap 1 puan alır.")],"P53")

oy("gorus_degerlendirme","zor","Kuzenler büyüme hormonunu tartışıyor.\nAtakan: “Bu hormon boyu uzatıyorsa herkes bol bol almalı, çoğu zarar vermez.”\nFeride: “Hormonun azı da çoğu da sorun çıkarır. Yalnız gerekiyorsa ve doktor verirse kullanılmalı.”",[
("**Hangi görüşün bilimsel olduğunu, büyüme hormonunun az ve çok salgılanmasının sonuçlarını kullanarak değerlendiriniz.**","Feride'nin görüşü bilimseldir. Büyüme hormonu çocuklukta az salgılanırsa boy çok kısa kalır, çok salgılanırsa boy aşırı uzar. Bu yüzden hormonun yeterli miktarda olması gerekir.",3,"Feride'nin seçilmesi 1 puan, az salgılanmanın sonucu 1 puan, çok salgılanmanın sonucu 1 puandır; yalnız “doktora danışılmalı” gerekçesi seçim puanından fazlasını almaz."),
("**Feride'nin genellemesinin başka bir hormon için de geçerli olduğunu bir örnekle gösteriniz.**","Örnek: İnsülin azsa kan şekeri yüksek kalır, çoksa kan şekeri aşırı düşer. (Tiroksin azsa vücut yavaş, çoksa çok hızlı çalışır.)",2,"Seçilen hormonun azlığının sonucu 1 puan, çokluğunun sonucu 1 puandır; büyüme hormonunu yeniden örnek veren cevap puan almaz.")])

GEM["P55"]=("One outdoor adventure park scene. A girl with a red helmet and a safety harness clipped to a cable stands on a high wooden platform among trees, about to step onto a swinging rope bridge. Close-up details visible: her pupils are wide, small sweat drops on her forehead, her cheeks are flushed, one hand is pressed on her chest with curved lines showing a fast heartbeat, her mouth is open taking a quick breath. Her brother on the ground below, sitting calmly on a bench, looks up relaxed. No text, no numbers, no signs.",[])
oy("cikarim","kolay","Macera parkında ipli köprüden geçmek üzere olan Damla'nın vücudunda bazı değişiklikler görülüyor. Kardeşi ise aşağıdaki bankta sakince oturuyor.",[
("**Damla'nın vücudunda heyecanla ortaya çıkan üç değişikliği görselden yararlanarak yazınız.**","Kalbinin hızlı çarpması, hızlı nefes alması, terlemesi, yüzünün kızarması ya da göz bebeklerinin büyümesinden üçü.",3,"Görselde görülen her bedensel değişiklik 1 puandır; “korkuyor” gibi duygular bedensel değişiklik sayılmaz."),
("**Bu değişikliklere yol açan hormonun adını ve nereden salgılandığını yazınız.**","Adrenalin; böbrek üstü bezlerinden salgılanır.",2,"Hormon 1 puan, bez 1 puandır; bez için yalnız “böbrek” yazan cevap bez puanını almaz.")],"P55")

tab("P56",["Balık grubu","Balık\nsayısı","Verilen hormon\n(birim/gün)","Günlük yem\n(gram)","3 ayda boy\nartışı (cm)"],[["1. grup","50","0","100","4"],["2. grup","50","2","100","7"],["3. grup","50","4","160","12"]],[1.4,1,1.7,1.4,1.5],5.8)
oy("deney_tasarimi","zor","Bir su ürünleri fakültesinde, büyüme hormonunun balıkların boy artışına etkisi araştırılıyor. Asistan, denemenin sonuçlarını hocasına teslim ediyor.",[
("**3. gruptaki artışın yalnız hormondan kaynaklandığının söylenip söylenemeyeceğini gerekçesiyle belirleyiniz.**","Söylenemez. 3. grupta hormonla birlikte yem de artırılmıştır (100 gramdan 160 grama). Boy artışı hormondan da yemden de kaynaklanabilir.",3,"“Söylenemez” kararı 1 puan, yem miktarının da değiştiğini tablodan göstermek 2 puandır; yalnız “deney hatalı” yazan cevap 1 puan alır."),
("**Hormon miktarının etkisini gösterecek düzeltilmiş bir deneyi, grupları ve sabit tutulan iki koşulu belirterek tasarlayınız.**","Üç gruba da 50'şer balık konur ve her gruba günde 100 gram yem verilir. Gruplara sırasıyla 0, 2 ve 4 birim hormon verilir. Balık sayısı, yem, su sıcaklığı, balıkların yaşı ve türü gibi koşullar aynı tutulur; 3 ay sonra boy artışları karşılaştırılır.",4,"Yalnız hormon miktarı farklı grupların kurulması 2 puan, sabit tutulan her uygun koşul 1 puandır; yem miktarını yine farklı bırakan tasarım ilk 2 puanı alamaz.")],"P56")

oy("kanit_yorumlama","zor","Bilim tarihinden: 1889'da iki bilim insanı, sindirimi incelemek için bir köpeğin pankreasını almıştır. Bir süre sonra köpeğin idrarında bol şeker bulunduğunu fark etmişlerdir. Yıllar sonra, 1921-1922'de başka araştırmacılar pankreastan elde ettikleri maddeyi şeker hastalarına vermiş ve hastaların kan şekeri düşmüştür.",[
("**1889'daki gözlemden pankreasın görevi hakkında çıkarılabilecek sonucu yazınız.**","Pankreas, vücuttaki şekerin (kan şekerinin) düzenlenmesinde görev alır; alınınca şeker düzeni bozulmuştur.",2,"Pankreasın şeker düzeniyle ilgisi 2 puandır; yalnız “köpek şeker hastası oldu” yazıp pankreasın görevine bağlamayan cevap 1 puan alır."),
("**1921-1922'de kullanılan maddenin hangi hormon olduğunu, metinden bir kanıt göstererek belirleyiniz.**","İnsülin. Çünkü madde pankreastan elde edilmiş ve verildiğinde hastaların kan şekeri düşmüştür; glukagon olsaydı kan şekeri yükselirdi.",3,"İnsülin 1 puan, pankreastan elde edilmesi 1 puan, kan şekerinin düşmesi 1 puandır.")])

GEM["P58"]=("Two panels side by side, each a family standing in front of the same plain garden wall with three horizontal brick rows as a height guide (no numbers). Panel 1: a mother and a father who are both clearly SHORT (their heads reach just above the second brick row) and their ten-year-old daughter, short for her age, reaching the first row. Panel 2: a mother and a father who are both clearly TALL (their heads far above the third brick row) and their ten-year-old daughter who is exactly as short as the girl in panel 1, reaching the first row. Both girls look healthy and happy. No text.",["1. aile","2. aile"])
oy("iddia_sinama","orta","On yaşındaki iki kız, yaşıtlarından kısadır ve boyları birbirine eşittir. Beslenmeleri yeterlidir. Bir komşu “İkisinin de hipofizi yetersiz çalışıyor.” diyor.",[
("**Komşunun iddiasının iki kız için de kesin olup olmadığını, aileleri karşılaştırarak değerlendiriniz.**","Kesin değildir. 1. ailede anne ve baba da kısadır; kızın kısa boyu aile özelliğinden kaynaklanabilir. 2. ailede anne baba uzun olduğu için hormon yetersizliği daha çok düşünülebilir ama bu da ölçüm yapılmadan kesinleşmez.",3,"“Kesin değildir” kararı 1 puan, 1. ailede anne babanın kısa olduğunun kullanılması 1 puan, 2. ailedeki farkın kullanılması 1 puandır."),
("**İddiayı sınamak için yapılması gereken ölçümü yazınız.**","Kandaki büyüme hormonu miktarı ölçülmeli ve normal değerle karşılaştırılmalıdır.",2,"Büyüme hormonunun ölçülmesi 2 puandır; yalnız “kan tahlili” yazan cevap 1 puan, “boyları yeniden ölçülmeli” yazan cevap 0 puandır.")],"P58")

@ciz_("P59",5.8,2.2)
def _(ax):
    alan(ax,12,4.4)
    for i,t in enumerate(["Hipofiz uyarıcı\nhormon salgılar","Tiroit\nuyarılır","1","2"]):
        kut(ax,i*3.1,1.3,2.5,1.8,t,"#fff176" if len(t)==1 else "#ede7f6",12 if len(t)==1 else 9.5,len(t)==1)
        if i: okk(ax,(i*3.1-.62,2.2),(i*3.1+.03,2.2))
oy("surec_siralama","orta","Hipofizin tiroit üzerindeki etkisi bir olay zinciri olarak yazılacaktır. Zincirin ilk iki halkası dolu, son iki halkası boştur.",[
("**1 ve 2 numaralı halkalara gelecek olayları birer cümleyle yazınız.**","1: Tiroit tiroksin salgılar (salgısı artar). 2: Tiroksin kanla vücuda yayılır ve vücudun çalışma/enerji harcama hızını artırır.",4,"Her halka 2 puandır; 2. halkaya yalnız “vücudu etkiler” yazıp etkinin ne olduğunu belirtmeyen cevap o halkadan 1 puan alır."),
("**Hipofiz bu hormonu gereğinden az salgılarsa zincirin sonunda ne olacağını tahmin ediniz.**","Tiroit az uyarılır, tiroksin azalır; vücudun çalışma hızı yavaşlar. Kişi çabuk yorulabilir, üşüyebilir.",2,"Tiroksinin azalması 1 puan, vücudun yavaşlaması ya da yorulma, üşüme gibi sonucu 1 puandır.")],"P59")

GEM["P60"]=("One tabletop classroom experiment kit seen from the front. A transparent plastic tank half filled with blue-tinted water has a horizontal green band around its middle marking the desired level. On the LEFT edge, a small jug on a stand with a closed tap can pour water INTO the tank. At the bottom RIGHT side, a drain tube with a closed clamp can let water OUT into a bucket. The water level is now clearly ABOVE the green band. No people, no text, no numbers, no scale lines.",[])
oy("model_tasarimi","zor","Fen kulübü, su dolu bir depoyla kan şekerinin ayarlanmasını anlatmak istiyor. Depodaki su düzeyi kan şekerini, yeşil şerit normal aralığı gösteriyor. Sürahi depoya su ekliyor, alttaki boru su boşaltıyor.",[
("**Deponun şu anki durumunda sürahi ve borudan hangisinin açılacağını, hangi hormona benzediğiyle birlikte yazınız.**","Su düzeyi yeşil şeridin üstündedir. Alttaki boşaltma borusu açılmalıdır; bu, kan şekerini düşüren insüline benzer.",2,"Borunun seçilmesi 1 puan, insülin 1 puandır; sürahiyi seçip glukagon yazan cevap, su düzeyini yanlış okuduğu için puan almaz."),
("**Bu depoyla “uzun süre aç kalma” durumunu gösterecek bir gösteriyi basamaklarıyla tasarlayınız.**","Örnek: 1) Borudan su boşaltılarak düzey yeşil şeridin altına indirilir; bu, açlıkta şekerin azalmasını gösterir. 2) Boru kapatılır. 3) Sürahinin musluğu açılır; bu, glukagonun kan şekerini yükseltmesini gösterir. 4) Düzey yeşil şeride gelince musluk kapatılır.",4,"Düzeyin şeridin altına indirilmesi 1 puan, sürahinin açılması 1 puan, bunun glukagona bağlanması 1 puan, normal düzeyde durdurulması 1 puandır.")],"P60")

cub("P61",["Kişi 1","Kişi 2","Kişi 3"],[32,58,96],"Dinlenirken bir saatte\nharcanan enerji (kcal)","#ffcc80",5.2,2.7,118)
oy("veri_yorumlama","orta","Yaşları, boyları ve kütleleri birbirine yakın üç yetişkin aynı odada dinlenirken harcadıkları enerji ölçülüyor. Bu kişilerden birinin tiroidi az, birinin normal, birinin çok çalışmaktadır. Sağlıklı değer 50-70 kcal arasındadır.",[
("**Üç kişinin tiroidinin az, normal ya da çok çalıştığını grafikten yararlanarak belirleyiniz.**","Kişi 1: az (32 kcal). Kişi 2: normal (58 kcal). Kişi 3: çok (96 kcal).",3,"Her kişi için doğru belirleme 1 puandır; kişi 1 ile kişi 3'ü yer değiştiren cevap yalnız kişi 2 için puan alır."),
("**Kişi 3'ün zamanla zayıflamasının nedenini tiroksinin göreviyle açıklayınız.**","Tiroksin vücudun enerji harcama hızını artırır. Kişi 3'te tiroksin fazla olduğundan dinlenirken bile çok enerji harcanır; aldığı enerji yetmezse vücudundaki depolar kullanılır ve zayıflar.",3,"Tiroksinin enerji harcama hızını artırdığı 2 puan, harcanan enerjinin alınandan fazla olduğu 1 puandır.")],"P61")

GEM["P62"]=("Four illustrated game cards laid in a slight fan on a green table, each with only a picture and a plain coloured border. Card 1 (left): a boy startled by lightning striking near a tree at night, hair standing up. Card 2: a family eating a big plate of rice, bread and grapes. Card 3: a tired hiker with an empty lunch box sitting on a rock at sunset. Card 4: the same small jacket shown on a child, too short at the arms, beside an old photo of the child when the jacket fitted. A fifth card lies face up completely BLANK. No text, no numbers, no letters.",["1","2","3","4","boş kart"])
oy("urun_tasarimi","orta","“Hangi hormon iş başında?” adlı kart oyununda oyuncular, karttaki duruma bakıp o anda etkili olan hormonu söylüyor. Beşinci kart henüz çizilmemiştir.",[
("**1, 2, 3 ve 4 numaralı kartların cevabı olan hormonları yazınız.**","1: adrenalin. 2: insülin. 3: glukagon. 4: büyüme hormonu.",4,"Her doğru hormon 1 puandır; 2 ile 3'ü yer değiştiren cevap yalnız 1 ve 4 için puan alır."),
("**Boş kart için cevabı tiroksin ya da bir eşeysel hormon olan yeni bir durum tasarlayınız.**","Örnek (tiroksin): Kalın giysilerle bile üşüyen, çabuk yorulan bir kadın; tiroksini az salgılanmaktadır. Örnek (testosteron): Sesi kalınlaşmaya başlayan bir erkek öğrenci.",3,"Hormona uygun ve kartta çizilebilir bir durum 2 puan, durumun hormonla ilişkisinin yazılması 1 puandır; öteki kartlardaki durumlardan birini yineleyen cevap puan almaz.")],"P62")

oy("iddia_sinama","kolay","Spor sayfasındaki bir köşe yazarı şöyle diyor: “Adrenalin yalnız korkunca salgılanır ve vücuda zararlıdır. Keşke hiç salgılanmasaydı!” Yazıyı okuyan bir sporcu bu cümlelere katılmıyor.",[
("**Yazarın “yalnız korkunca salgılanır” sözünü çürüten bir günlük yaşam örneği yazınız.**","Örnek: Yarışın başlamasını bekleyen sporcunun, sahneye çıkacak müzisyenin ya da gol atınca sevinen birinin kalbinin hızlı atması; bunlarda heyecan ve sevinç vardır.",2,"Korku dışında bir heyecan durumu ve bedendeki etkisi birlikte yazılırsa 2 puan, yalnız durum yazılırsa 1 puandır."),
("**Adrenalinin hiç salgılanmamasının iyi olup olmayacağını gerekçesiyle değerlendiriniz.**","İyi olmazdı. Adrenalin tehlike anında kalp atışını ve solunumu hızlandırır, kaslara daha çok kan gitmesini sağlar. Böylece kişi hızla kaçabilir ya da kendini koruyabilir.",3,"“İyi olmazdı” kararı 1 puan, bedendeki etkisi 1 puan, bunun tehlikede sağladığı yarar 1 puandır.")])

GEM["P64"]=("One front view of a cheerful teenage boy in shorts and T-shirt standing beside his bicycle. On the back of his upper arm there is a small round white sensor patch. On his belt a small rectangular device (insulin pump, blank screen) from which a thin transparent tube goes under his T-shirt at the waist. Thin curved wireless lines go from the arm sensor to the belt device. In his hand a half-eaten apple. No text, no numbers on the screen, no logos.",[])
oy("model_benzetme","orta","Şeker hastası olan Onur'un kolundaki algılayıcı kan şekerini sürekli ölçüyor ve belindeki cihaza bildiriyor. Cihaz, gerektiği kadar insülini ince bir boruyla vücuda veriyor.",[
("**Cihazın vücutta hangi bezin görevini üstlendiğini nedeniyle açıklayınız.**","Pankreasın. Sağlıklı insanda kan şekeri yükselince insülini pankreas salgılar; Onur'da bu görevi cihaz yapmaktadır.",2,"Pankreas 1 puan, insülin verip kan şekerini düzenlemesi 1 puandır."),
("**Onur elmasını yedikten sonra algılayıcı ile cihazda sırasıyla neler olacağını yazınız.**","Elmadaki şeker kana geçer, kan şekeri yükselir. Algılayıcı yükselmeyi ölçüp cihaza bildirir. Cihaz insülin verir ve kan şekeri normale yaklaşır.",3,"Kan şekerinin yükselmesi ve algılanması 1 puan, cihazın insülin vermesi 1 puan, kan şekerinin düşmesi 1 puandır; insülini kan şekeri yükselmeden önce verdiren sıralama en çok 2 puan alır."),
("**Cihazın pankreastan farklı olarak yapamadığı bir işi yazınız.**","Bu cihaz glukagon veremez; kan şekeri düştüğünde onu yükseltemez. (Bu cihaz yalnız insülin vermektedir.)",1,"Glukagon ya da kan şekerini yükseltme belirtilmelidir; “pil gerektirir” gibi hormonla ilgisiz farklar puan almaz, kısmi puan yoktur.")],"P64")

GEM["P65"]=("One mechanical illustration on a light background: six interlocking gears of different colours arranged in a ring, all teeth meshing. FIVE gears are intact. ONE gear, the yellow one at the lower right, has three broken teeth, with the broken pieces lying beside it. Small curved motion arrows on the five other gears are drawn as short, shaky dashed lines to show they turn irregularly. In the centre of the ring a small wooden toy carousel connected to the gears is tilted. No text, no numbers, no letters.",[])
oy("model_degerlendirme","zor","Bir oyuncak atlıkarınca, birbirine geçmiş altı çarkla dönüyor. Çarklardan birinin dişleri kırılınca oyuncak düzgün dönmemeye başlıyor. Öğretmen, çarkları iç salgı bezlerine benzetiyor.",[
("**Bu benzetmenin iç salgı bezleriyle ilgili anlattığı düşünceyi açıklayınız.**","İç salgı bezleri uyumlu bir bütün olarak çalışır. Bir bezin görevini yapamaması öteki bezleri ve bütün vücudu etkileyebilir.",2,"Birlikte, uyumlu çalışma 1 puan, birinin bozulmasının bütünü etkilemesi 1 puandır."),
("**Sarı çarkın pankreas olduğunu düşünerek vücutta görülebilecek bir sonucu yazınız.**","Yeterli insülin salgılanamaz ve kan şekeri yüksek kalır. (Glukagon yetersizliğinde açlıkta kan şekerinin fazla düşmesi de kabul edilir.)",2,"Eksik hormon 1 puan, kan şekerindeki uygun sonuç 1 puandır; insülin eksikliğinde şekerin düşeceğini yazan cevap yalnız hormon puanını alır."),
("**Çark modelinin gerçek bezleri anlatmakta yetersiz kaldığı bir yönü belirtiniz.**","Örnek: Çarklar birbirine değerek hareket iletir; bezler birbirine değmez, hormonları kanla taşınır. Çarkların hepsi aynı işi yapar, bezlerin görevleri farklıdır.",2,"Model ile gerçek arasındaki farkın iki yönü de (çarkta nasıl, bezde nasıl) yazılırsa 2 puan, yalnız biri yazılırsa 1 puandır.")],"P65")
