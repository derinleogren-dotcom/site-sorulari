KOD="FB.6.3.6"; AD="Sinir sisteminin görevlerini model üzerinde bilimsel olarak gözlemleyebilme"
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
GEM["P01"]=("One full-length front view of a transparent, glass-like human museum mannequin standing with arms slightly away from the body, neutral figure without anatomical body details. Inside it only the nervous system is visible: a pink brain inside the head, one thick cream-coloured cord running down the middle of the back from the brain to the waist, and many thin yellow nerve threads branching from this cord into both arms, the trunk and both legs. Four small solid black markers are placed exactly on the structures: a STAR on the brain, a TRIANGLE on the thick cord at chest height, a CIRCLE on a thin nerve in the left forearm, a SQUARE on a thin nerve in the right thigh. No other organs, no bones, no text.",[])
q("model_benzetme","görselli","KG12","kolay","Bir sağlık müzesinde, içi görünen insan modelinin dört yerine ışıklı düğme konmuştur. Rehber, “Yalnız **merkezî** sinir sistemine ait yapıların düğmelerine basın.” diyor.\n\n**Ziyaretçiler modeldeki hangi iki işarete basmalıdır?**".replace("**merkezî** ","merkezî "),
["Yıldız ve üçgen","Daire ve kare","Yıldız ve daire","Üçgen ve kare"],
[None,"Koldaki ve bacaktaki ince sinirleri merkez sanır; bunlar çevresel sinir sistemindendir.","Beyni doğru seçer ama koldaki siniri de merkezî sinir sistemine katar.","Omuriliği doğru seçer ama bacaktaki siniri de merkezî sinir sistemine katar."],
"Merkezî sinir sistemi beyin, beyincik, omurilik soğanı ve omurilikten oluşur. Modelde yıldız beynin, üçgen sırttaki kalın omuriliğin üzerindedir. Daire ile kare ise kola ve bacağa dağılan ince sinirleri gösterir; bunlar çevresel sinir sistemine aittir.","P01","Öğrenci işaretlerin hangi yapının üzerinde olduğunu yalnız görselden alır.")

GEM["P02"]=("One large side-view cutaway (profile facing left) of a human head and neck, textbook style, face softly simplified. Clearly separated structures: the big wrinkled cerebrum filling the upper skull (light pink), the small striped cerebellum at the lower back of the head (light orange), the short stalk-like medulla just in front of and below the cerebellum (light green), and the spinal cord continuing down inside the neck (cream). Four solid black markers: STAR on the cerebrum, CIRCLE on the cerebellum, TRIANGLE on the medulla, SQUARE on the spinal cord in the neck. Each marker sits fully inside its structure. No arrows, no text, no other markers.",[])
q("yapi_gorev","görselli","KG15","kolay","Arda, denge tahtasının üzerinde düşmeden durmaya çalışıyor. Bacak ve gövde kasları birbirine uyumlu biçimde kasılıp gevşiyor. Öğretmeni bu işi yöneten yapıyı baş kesitinden göstermesini istiyor.\n\n**Arda, baş kesitindeki hangi işareti göstermelidir?**",
["Daire","Yıldız","Üçgen","Kare"],
[None,"Her işi beynin yaptığını düşünür; yıldız düşünme ve karar vermeyi yöneten beyindedir.","Omurilik soğanını dengeyle ilişkilendirir; bu yapı solunum gibi olayları denetler.","Boyundaki omuriliği seçer; omurilik beyin ile vücut arasında ileti taşır."],
"Kasların uyumlu çalışmasını ve vücudun dengesini beyincik sağlar. Kesitte beyincik, başın arka alt kısmındaki küçük ve çizgili yapıdır; üzerinde daire vardır. Yıldız beyni, üçgen omurilik soğanını, kare omuriliği gösterir.","P02","Öğrenci beyinciğin yerini ve üzerindeki işareti yalnız kesitten bulur.")

@ciz_("P03",5.6,2.9)
def _(ax):
    ad=["Kelime\nhatırlama","Tek ayakta\ndurma","Düzenli\nnefes alma","Soruya\ncevap verme"]; x=np.arange(4)
    ax.bar(x-.19,[20,40,16,10],.36,color="#cfd8dc",ec="#333",label="Kazadan önce"); ax.bar(x+.19,[19,9,16,10],.36,color="#607d8b",ec="#333",label="Kazadan sonra")
    for i,(a,b) in enumerate(zip([20,40,16,10],[19,9,16,10])): ax.text(i-.19,a+.7,a,ha="center",fontsize=9); ax.text(i+.19,b+.7,b,ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(ad); ax.set_ylim(0,48); sade(ax,None,"Ölçülen değer"); ax.legend(fontsize=9,loc="upper right",frameon=False)
q("veri_yorumlama","grafikli","KG3","orta","Kaykaydan düşen bir gence hastanede dört ölçüm yapılıyor: hatırladığı kelime sayısı, tek ayakta durduğu saniye, dakikadaki nefes sayısı ve doğru cevapladığı soru sayısı. Sonuçlar, gencin eski ölçümleriyle karşılaştırılıyor.\n\n**Ölçümlerdeki değişime göre bu gençte hangi yapı etkilenmiş olabilir?**",
["Beyincik","Beyin","Omurilik soğanı","Omurilik"],
[None,"Kelime sayısındaki 1 azalmayı büyük değişim sayar; hatırlama ve cevap verme neredeyse aynıdır.","Kaza sonrası nefesin bozulduğunu düşünür; nefes sayısı iki ölçümde de 16'dır.","Ayakta duramamayı bacağa ileti gitmemesine bağlar; genç kısa da olsa tek ayakta durabilmektedir."],
"Grafikte belirgin değişen tek ölçüm tek ayakta durma süresidir: 40 saniyeden 9 saniyeye inmiştir. Hatırlama, cevap verme ve nefes sayısı hemen hemen aynıdır. Denge bozulmuşsa etkilenen yapı büyük olasılıkla beyinciktir.","P03","Öğrenci hangi ölçümün değiştiğini yalnız grafikten okur.")

@ciz_("P04",5.8,2.1)
def _(ax):
    alan(ax,10,3.6); ax.set_xlim(-.3,10.3); okk(ax,(0,1.5),(10.2,1.5),lw=2)
    for x,s,t,yy in [(.6,"0","Raptiyeye\nbasıyor",2.5),(2.6,"0,1","Ayağını\nkaldırıyor",2.5),(6.2,"0,5","Acıyı\nhissediyor",2.5),(8.8,"0,9","“Ayy!”\ndiyor",2.5)]:
        ax.plot([x,x],[1.3,1.95],c="#333",lw=1.6); ax.text(x,.95,s,ha="center",fontsize=10,weight="bold"); ax.text(x,yy,t,ha="center",va="center",fontsize=9.5)
    ax.text(5,.25,"Geçen süre (saniye)",ha="center",fontsize=9.5)
q("surec_siralama","uzun şıklı","KG17","orta","Evde yalın ayak yürüyen Pelin yerdeki raptiyeye basıyor. Olay yavaşlatılmış videodan izleniyor ve anlar bir zaman çizgisine yerleştiriliyor.\n\n**Zaman çizgisindeki sırayı en iyi açıklayan ifade hangisidir?**",
["Ayak omuriliğin yönettiği refleksle kalkmış, ileti beyne ulaşınca acı hissedilmiştir.","Beyin önce acıyı hissetmiş, ardından düşünerek ayağın kaldırılmasına karar vermiştir.","Beyincik ayağı dengelemek için kaldırmış, acıyı da beyinden önce hissetmiştir.","Omurilik soğanı ayağı kaldırmış, omurilik ise acının hissedilmesini sağlamıştır."],
[None,"Olay sırasını ters kurar; çizgide ayağın kalkması acıdan 0,4 saniye öncedir.","Ayağın kalkmasını dengeye bağlar; acı beyincikte değil beyinde hissedilir.","İki yapının görevini karıştırır; bu refleksi omurilik yönetir, acı beyinde hissedilir."],
"Zaman çizgisinde ayak 0,1. saniyede kalkmış, acı 0,5. saniyede hissedilmiştir. Demek ki ayak, acı hissedilmeden kalkmıştır. Bu ani hareket omuriliğin yönettiği bir reflekstir; ileti beyne ulaştığında ise acı hissedilir.","P04","Öğrenci olayların sırasını ve sürelerini yalnız zaman çizgisinden alır.")

GEM["P05"]=("One schematic medical illustration on a white background. Lower right: a hand whose index fingertip is touching the spine of a small potted cactus. Left: a segment of the spinal cord drawn as a thick cream column with a cut top surface; above it, connected by the same column, a small pink brain. Three clearly different lines: (1) a solid BLUE line from the fingertip along the forearm to the spinal cord; (2) a solid RED line from the spinal cord back to the biceps muscle of the same arm; (3) a DOTTED PURPLE line going from the spinal cord straight up to the brain. Small arrowheads show direction: blue toward the cord, red toward the muscle, purple toward the brain. The arm is slightly bent, starting to pull away. No text, no other lines.",[])
q("varsayim","görselli","KG5","zor","Serada çalışan Hakan'ın parmağına kaktüs dikeni batıyor ve eli hemen geri çekiliyor. İletilerin izlediği yollar düz mavi, düz kırmızı ve noktalı mor çizgilerle gösterilmiştir.\n\n**Yalnız noktalı mor yoldan ileti geçmeseydi ne olurdu?**",
["El yine çekilir, dikenin battığı hissedilmezdi.","El çekilmez, dikenin battığı yine hissedilirdi.","El çekilmez, dikenin battığı da hissedilmezdi.","El yine çekilir, dikenin battığı da hissedilirdi."],
[None,"Mor yolun kasa gittiğini sanır; kasa giden yol düz kırmızı çizgidir.","Bütün tepkilerin beyne bağlı olduğunu düşünür; mavi ve kırmızı yol çalışmaktadır.","Hissetmenin omurilikte olduğunu sanır; ileti beyne ulaşmadan batma hissedilmez."],
"Mavi yol iletiyi parmaktan omuriliğe, kırmızı yol omurilikten kol kasına taşır. Bu iki yol çalıştığı için refleks gerçekleşir ve el çekilir. Noktalı mor yol omurilikten beyne gider; bu yoldan ileti geçmezse dikenin battığı beyinde hissedilemez.","P05","Öğrenci hangi yolun nereye gittiğini yalnız görselden izler.")

tab("P06",["Deneme","Uyarı","Kullanılan el","Odadaki ses"],[["1","Yeşil ışık","Sağ","Sessiz"],["2","Yeşil ışık","Sol","Yüksek müzik"],["3","Zil sesi","Sağ","Sessiz"],["4","Yeşil ışık","Sağ","Yüksek müzik"]],[1.2,1.6,1.7,1.9],5.4)
q("deney_tasarimi","tablolu","KG11","orta","Bilim kulübü, yüksek müziğin uyarıya tepki verme süresini etkileyip etkilemediğini araştırıyor. Öğrenci uyarıyı alınca önündeki düğmeye basıyor. Kulüp dört deneme planlıyor.\n\n**Bu araştırma için planlanan hangi iki deneme karşılaştırılmalıdır?**",
["1 ve 4","1 ve 2","2 ve 4","1 ve 3"],
[None,"Müzikle birlikte kullanılan eli de değiştirir; fark elden de kaynaklanabilir.","İki denemede de müzik açıktır; yalnız elin etkisi görülür.","İki denemede de oda sessizdir; yalnız uyarının türü değişmiştir."],
"Adil bir deneyde yalnız araştırılan değişken farklı olmalıdır. 1 ve 4. denemelerde uyarı yeşil ışık, kullanılan el sağdır; yalnız odadaki ses farklıdır. Öteki çiftlerde ya el ya da uyarı değişmiştir.","P06","Öğrenci denemelerin koşullarını yalnız tablodan karşılaştırır.")

@ciz_("P07",5.8,3.3)
def _(ax):
    alan(ax,11.6,6.6)
    kut(ax,4,5.2,3.6,1.2,"Komuta merkezi\n(karar verir)","#ffe0b2",9.5,True)
    ax.add_patch(Rectangle((5.6,1.5),.4,3.7,fc="#90a4ae",ec="#333")); ax.text(6.2,4.65,"Ana hat",fontsize=9.5,weight="bold",va="center")
    for y,sx in [(3.6,-1),(2.1,-1),(3.6,1),(2.1,1)]: ax.plot([5.8+.2*sx,5.8+2.2*sx],[y,y],c="#1565c0",lw=1.8)
    kut(ax,.5,3.1,3.1,1,"Duman\ndedektörü","#e3f2fd"); kut(ax,.5,1.6,3.1,1,"Duman\ndedektörü","#e3f2fd"); kut(ax,8,3.1,3.1,1,"İtfaiye\naracı","#ffcdd2"); kut(ax,8,1.6,3.1,1,"İtfaiye\naracı","#ffcdd2")
    ax.text(5.8,.7,"İnce çizgiler: mahalle hatları",ha="center",fontsize=9.5,color="#1565c0",weight="bold")
q("model_benzetme","görselli","KG12","kolay","Nehir, sinir sistemini bir şehrin yangın haberleşme ağına benzetiyor. Bu ağda duman bilgisi hatlardan merkeze gidiyor, merkezin kararı da aynı ağdan araçlara ulaşıyor.\n\n**Nehir'in ağındaki parçalar için hangi eşleştirme doğrudur?**",
["Mahalle hatları: Çevresel sinirler","Ana hat: Duyu organı","Duman dedektörü: Omurilik","İtfaiye aracı: Beyin"],
[None,"Merkezden inen kalın hattın yerini gözden kaçırır; bu hat omuriliğe benzer.","Bilgiyi toplayan parçayı taşıyıcı sanır; dedektör duyu organına benzer.","İşi yapan parçayı karar veren parça sanır; araçlar kaslara benzer."],
"Ağda karar veren komuta merkezi beyne, merkezden inen ana hat omuriliğe benzer. Ana hattan ayrılıp dedektörlere ve araçlara giden ince mahalle hatları ise çevresel sinirler gibidir. Dedektör duyu organına, araç kasa karşılık gelir.","P07","Öğrenci hatların nereye bağlandığını yalnız şemadan görür.")

q("oncullu","öncüllü","KG17","kolay","Trende uyuyakalan Yiğit, yolculuk boyunca düzenli nefes alıyor ve kalbi atmaya devam ediyor. Görevli “Son durak!” diye seslenince uyanıyor. Nerede olduğunu hatırlayıp çantasını almaya karar veriyor.\n\n**Bu yolculukla ilgili**\nI. Uyurken nefes alması omurilik soğanının denetimindedir.\nII. Nerede olduğunu hatırlaması beynin görevidir.\nIII. Çantasını almaya omurilik soğanı karar vermiştir.\n\n**yargılarından hangileri doğrudur?**",
["Yalnız I","I ve II","I ve III","I, II ve III"],
["Hatırlamanın beynin görevi olduğunu gözden kaçırır; II de doğrudur.",None,"Karar vermeyi omurilik soğanına bağlar; karar beyinde verilir.","Karar verme ile nefes almayı aynı yapının yönettiğini sanır."],
"I doğrudur; solunum ve kalp atışı uykuda da omurilik soğanının denetiminde sürer. II doğrudur; hatırlama beynin görevidir. III yanlıştır; çantayı almak düşünülerek yapılan istemli bir harekettir ve kararı beyin verir.",dogru="I ve II")

@ciz_("P09",5.9,3.2)
def _(ax):
    alan(ax,12,6.6)
    kut(ax,3.2,5.2,5.6,1.2,"Beyincik, kasların uyumlu\nçalışmasını sağlar.","#e8f5e9"); kut(ax,.1,2.6,5.6,1.2,"Omurilik, çevresel sinir\nsisteminin bir parçasıdır.","#e8f5e9"); kut(ax,6.3,2.6,5.6,1.2,"Refleksler vücudu\ntehlikelere karşı korur.","#e8f5e9")
    okk(ax,(4.6,5.2),(3,3.85)); okk(ax,(7.4,5.2),(9,3.85)); ax.text(3.3,4.55,"D",fontsize=11,weight="bold"); ax.text(8.5,4.55,"Y",fontsize=11,weight="bold")
    for x,a,t,s in [(1.4,1.8,"D","1. çıkış"),(4.4,4,"Y","2. çıkış"),(7.6,8,"D","3. çıkış"),(10.6,10.2,"Y","4. çıkış")]:
        okk(ax,(a,2.6),(x,1.1)); ax.text(min(a,x)-.35,1.8,t,fontsize=11,weight="bold"); kut(ax,x-1.1,.15,2.2,.9,s,"#fff9c4",9.5,True)
q("dallanmis_agac","görselli","KG8","zor","Mina, dallanmış ağaçtaki ifadelere doğru (D) ya da yanlış (Y) diyerek ilerliyor. İlk ifadede hatalı karar veriyor, karşısına çıkan ikinci ifadede ise doğru karar veriyor.\n\n**Mina ağacın hangi çıkışına ulaşmıştır?**",
["1. çıkış","2. çıkış","3. çıkış","4. çıkış"],
["İki ifadeye de D diyerek ilerler; Mina'nın ilk kararının hatalı olduğunu unutur.","İki ifadeyi de doğru cevaplayan birinin yolunu izler; Mina ilk ifadede yanılmıştır.",None,"İkinci ifadede de yanıldığını düşünür; refleksler için verdiği karar doğrudur."],
"Beyincik ile ilgili ilk ifade doğrudur; Mina hata yaptığına göre Y demiş ve sağ kola geçmiştir. Sağdaki ifade reflekslerin koruyucu olduğunu söyler, bu da doğrudur. Mina burada doğru karar verip D demiş ve 3. çıkışa ulaşmıştır.","P09","Öğrenci ifadeleri ve dalların sırasını yalnız ağaçtan izler.",dogru="3. çıkış")

@ciz_("P10",5.2,3.9)
def _(ax):
    alan(ax,10,8.4)
    ax.add_patch(Circle((5,7.5),.65,fc="#f8bbd0",ec="#333")); ax.text(5.9,7.6,"Beyin",fontsize=9.5,va="center")
    ax.plot([5,5],[6.85,2.7],c="#8d6e63",lw=7,solid_capstyle="butt")
    for y,l,r in [(5.6,"Kollar",1),(4.2,"Karın",1),(2.8,"Bacaklar",0)]:
        yy=y-.55 if y>3 else 1.4
        for sx in (-1,1): ax.plot([5,5+2.1*sx],[y,yy],c="#1565c0",lw=2)
        for sx in (-1,1): ax.text(5+2.15*sx,yy,(l+(" ✓" if r else " ✗")),ha="left" if sx>0 else "right",va="center",fontsize=10,weight="bold")
    for y,t in [(6.3,"K"),(4.9,"L"),(3.5,"M")]: ax.add_patch(Circle((5,y),.27,fc="#fff176",ec="#333",zorder=6)); ax.text(5,y,t,ha="center",va="center",fontsize=9.5,weight="bold",zorder=7)
    ax.add_patch(Circle((6.05,2.1),.27,fc="#fff176",ec="#333",zorder=6)); ax.text(6.05,2.1,"N",ha="center",va="center",fontsize=9.5,weight="bold",zorder=7)
    ax.text(5,.45,"✓ dokunmayı hissediyor     ✗ hissetmiyor",ha="center",fontsize=9.5)
q("cikarim","görselli","KG6","zor","Doktor, sırtını inciten bir hastanın gözleri kapalıyken kollarına, karnına ve bacaklarına dokunuyor. Hasta dokunmayı hissedip hissetmediğini söylüyor. Sonuçlar, omuriliğin ve ondan ayrılan sinirlerin basit şemasına işlenmiştir.\n\n**Tek bir noktada sorun olduğuna göre ileti şemanın neresinde kesilmiştir?**",
["K","L","M","N"],
["Kolların üstündeki noktayı seçer; ileti burada kesilseydi kollar da hissetmezdi.","Karnın üstündeki noktayı seçer; ileti burada kesilseydi karın da hissetmezdi.",None,"Tek bacağa giden siniri seçer; bu durumda yalnız bir bacak hissetmezdi."],
"Kollardan ve karından gelen iletiler beyne ulaşmaktadır; bu yüzden K ve L noktaları sağlamdır. İki bacaktan gelen ileti ulaşmamaktadır. İki bacağın ortak yolu M'dir; N ise yalnız bir bacağın siniridir ve iki bacağı birden etkilemez.","P10","Öğrenci hissedilen bölgeleri ve noktaların yerini yalnız şemadan okur.",dogru="M")

GEM["P11"]=("Four equal square panels in a 2 by 2 grid, separated by thin white gaps, each with one different child and a plain pastel background. Top left: a girl sitting at a desk with a chess board, chin on hand, thinking about her move. Top right: a boy walking heel-to-toe along a low narrow balance beam in a gym, arms stretched sideways. Bottom left: a sleeping toddler in a bed, chest gently rising, small curved air lines near the nose. Bottom right: a boy whose fingertip has just touched a steaming metal pot, the arm snapping back with small motion lines, face still surprised but not crying. No text, no numbers, no thought bubbles.",["üst: 1 – 2","alt: 3 – 4"])
q("siniflama","görselli","KG15","kolay","Rehber öğretmen dört fotoğrafı duvara asıyor. Öğrenciler her fotoğrafın altına o anda **en belirgin** görev yapan sinir sistemi yapısını yazacak. Üst sırada 1 ve 2, alt sırada 3 ve 4 numaralı fotoğraflar vardır.\n\n**Fotoğraf ve yapı eşleştirmelerinden hangisi doğrudur?**".replace("**en belirgin**","en belirgin"),
["2: Beyincik","1: Omurilik soğanı","3: Omurilik","4: Beyincik"],
[None,"Satranç hamlesi düşünmeyi solunum denetimiyle karıştırır; düşünme beynin görevidir.","Uykudaki solunumu omuriliğe bağlar; solunumu omurilik soğanı denetler.","Elin aniden çekilmesini dengeyle açıklar; bu refleksi omurilik yönetir."],
"2 numaralı fotoğraftaki çocuk dar kiriş üzerinde yürümektedir; dengesini beyincik sağlar. 1'de satranç hamlesini düşünen çocukta beyin, 3'te uyurken nefes alan çocukta omurilik soğanı, 4'te elini sıcaktan çeken çocukta omurilik öne çıkar.","P11","Öğrenci fotoğraflarda hangi olayın olduğunu yalnız görselden anlar.")

@ciz_("P12",5.8,2.9)
def _(ax):
    x=[0,1,2,3,4]; s=["22.00","24.00","02.00","04.00","07.00"]
    ax.plot(x,[17,14,13,14,17],"-o",c="#1565c0",label="Dakikadaki nefes sayısı"); ax.plot(x,[10,0,0,0,9],"--s",c="#bf360c",label="10 seslenmede verilen cevap sayısı")
    for a,b in zip(x,[17,14,13,14,17]): ax.text(a,b+.9,b,ha="center",fontsize=9)
    for a,b in zip(x,[10,0,0,0,9]): ax.text(a,b+.9,b,ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(s); ax.set_ylim(-1,27); sade(ax,"Saat",None); ax.legend(fontsize=9,loc="upper center",ncol=1,frameon=False)
q("kanit_secme","grafikli","KG10","zor","Uyku laboratuvarında gönüllü bir kişi gece boyunca izleniyor. Baran sonuçlara bakmadan “Uyuyunca merkezî sinir sisteminin bütün yapıları çalışmayı bırakır.” diyor.\n\n**Baran'ın genellemesini çürüten ölçüm hangisidir?**",
["02.00'de dakikada 13 nefes alınması","24.00'te seslenmelere cevap verilmemesi","22.00'de 10 seslenmenin 10'una cevap verilmesi","07.00'de dakikada 17 nefes alınması"],
[None,"Baran'ın düşüncesine uyan ölçümü seçer; cevap verilmemesi genellemeyi çürütmez.","Kişinin uyanık olduğu saate bakar; genelleme uyku anıyla ilgilidir.","Nefes alma verisine bakar ama kişi bu saatte uyanıktır."],
"Genellemeyi çürütmek için kişinin uyuduğu bir anda çalışan bir yapı gösterilmelidir. 02.00'de seslenmelere cevap yoktur, yani kişi uyumaktadır; ama dakikada 13 nefes almaktadır. Solunumu omurilik soğanı denetlediğine göre bu yapı uykuda da çalışır.","P12","Öğrenci kişinin uyuduğu saatleri ve nefes sayısını yalnız grafikten bulur.")

GEM["P13"]=("A handmade school model photographed from above, on a light wooden board. A flat human outline (head, trunk, two arms, two legs) is cut from beige cardboard. A walnut half is glued in the head, one thick white rope runs down the middle of the trunk from the walnut to the hips. Thin red strings leave the rope and reach BOTH arms down to the hands, and a few reach the chest and belly. The two cardboard legs are completely EMPTY: no string at all enters the legs. No glue bottles, no tools, no text, nothing else on the board.",[])
q("varsayim","görselli","KG12","orta","Sude, sinir sistemi modelinde ceviz, kalın ip ve ince kırmızı ipler kullanıyor. Arkadaşı modele bakıp “İnsan gerçekten böyle olsaydı bazı şeyleri yapamazdı.” diyor.\n\n**Sinirleri Sude'nin modelindeki gibi olan bir insan hangisini yapamazdı?**",
["Ayağına değen suyun soğukluğunu hissetmeyi","Eline aldığı kalemin sertliğini hissetmeyi","Bir şarkının sözlerini hatırlamayı","Karnına dokunulduğunu fark etmeyi"],
[None,"Kollarda sinir olmadığını sanır; modelde kırmızı ipler ellere kadar uzanır.","Ayaklara sinir gitmemesinin hafızayı bozacağını düşünür; modelde beyin vardır.","Gövdeye giden ipleri gözden kaçırır; karın bölgesinde ince ipler vardır."],
"Modelde ceviz beyni, kalın ip omuriliği, ince kırmızı ipler çevresel sinirleri gösterir. İnce ipler kollara ve gövdeye ulaşmış, bacaklara hiç ulaşmamıştır. Bu durumda ayaktan gelen soğukluk iletisi beyne taşınamaz.","P13","Öğrenci hangi bölgede ip bulunmadığını yalnız görselden fark eder.")

q("gorus_degerlendirme","bağlam","KG18","orta","Okul takımının kalecisi Emre, rakibin koşusuna bakıp köşeyi tahmin ediyor ve penaltıyı kurtarıyor. Arkadaşları bu kurtarışı tartışıyor.\nAslı: “Çok hızlı oldu, o hâlde reflekstir.”\nMert: “Rakibi izleyip karar verdi; bu hareketi beyin yönetti.”\nCeren: “Atlarken dengesini omurilik soğanı sağladı.”\n\n**Emre'nin kurtarışını hangi arkadaşları doğru yorumlamıştır?**",
["Yalnız Mert","Yalnız Aslı","Mert ve Ceren","Aslı ve Ceren"],
[None,"Hızlı olan her hareketi refleks sayar; Emre köşeyi düşünerek seçmiştir.","Mert'i doğru seçer ama dengeyi omurilik soğanına bağlayan yorumu da doğru sayar.","Hızı refleks için yeterli görür ve dengenin beyincikle ilgisini gözden kaçırır."],
"Emre rakibini izlemiş, tahmin yürütmüş ve bir köşe seçmiştir. Düşünüp karar verilen hareket ne kadar hızlı olursa olsun istemlidir ve beyin yönetir; Mert haklıdır. Atlayış sırasında dengeyi omurilik soğanı değil beyincik sağlar.")

@ciz_("P15",5.8,2.9)
def _(ax):
    alan(ax,12,6)
    for x,y,h,t in [(0,3.1,"K","Bacak kasları\nkasılır."),(4,3.1,"L","Kulak düdük\nsesini algılar."),(8,3.1,"M","Beyin iletiyi\ndeğerlendirir ve\nkarar verir."),(2,.1,"N","Sinirler iletiyi\nbeyne taşır."),(6,.1,"P","Karar, omurilik ve\nsinirlerle bacağa\ntaşınır.")]:
        kut(ax,x,y,4,2.7,"","#fffde7"); ax.text(x+2,y+2.2,h,ha="center",va="center",fontsize=11,weight="bold",zorder=6); ax.text(x+2,y+1.05,t,ha="center",va="center",fontsize=9.5,zorder=6)
q("surec_siralama","görselli","KG17","kolay","Koşu yarışında hakem düdüğü çalıyor, Tuna çıkış çizgisinden fırlıyor. Sınıf, bu sırada olanları beş karta yazmış ama kartlar karışmıştır.\n\n**Kartların olayın başından sonuna doğru sırası hangisidir?**",
["L - N - M - P - K","L - M - N - P - K","K - P - M - N - L","L - N - P - M - K"],
[None,"Kararı, ileti beyne taşınmadan önceye koyar; beyin ulaşmayan iletiyi değerlendiremez.","Sıralamayı sondan başa kurar; kaslar kasıldıktan sonra düdük duyulmaz.","Kararın taşınmasını karar verilmeden önceye koyar."],
"Önce kulak düdük sesini algılar (L). Sinirler iletiyi beyne taşır (N), beyin değerlendirip karar verir (M). Karar omurilik ve sinirlerle bacağa iletilir (P), en son bacak kasları kasılır (K).","P15","Öğrenci hangi harfin hangi olayı anlattığını yalnız kartlardan okur.")

q("kanit_secme","bağlam","KG18","zor","Fen dersinde İdil şu görüşü savunuyor: “Bazı hareketlerimiz kendiliğinden sürer ama kısa bir süre isteyerek de değiştirilebilir.” Öğretmeni, görüşünü günlük hayattan bir gözlemle desteklemesini istiyor.\n\n**İdil'in görüşünü destekleyen gözlem hangisidir?**",
["Uyurken nefes alan birinin suya dalarken nefesini tutması","Dişçide ağzını açan birinin sonra ağzını kapatması","Diz kapağının altına vurulunca bacağın öne atılması","Kalbin hem koşarken hem uyurken atmayı sürdürmesi"],
[None,"İki hareket de isteyerek yapılır; kendiliğinden süren bir olay içermez.","Yalnız kendiliğinden olan bir refleks anlatır; isteyerek değiştirme yoktur.","Kalbin kendiliğinden attığını gösterir ama isteyerek değiştirildiğini göstermez."],
"Görüşün iki parçası vardır: hareket kendiliğinden sürmeli ve isteyerek kısa süre değiştirilebilmelidir. Nefes alma uykuda kendiliğinden sürer, dalarken ise bir süre tutulabilir. Öteki gözlemlerde bu iki parçadan yalnız biri bulunur.")

GEM["P17"]=("One wide picnic scene under a tree with FOUR people clearly separated from left to right on a blanket, each with one solid black marker floating just above the head. Person 1 (STAR above): a grandfather sneezing into his bent elbow, eyes shut, small droplets. Person 2 (TRIANGLE above): a girl drinking from a glass of water, a small gulp line visible at her throat as she swallows. Person 3 (CIRCLE above): a boy writing in a notebook with a pencil, looking at the page. Person 4 (SQUARE above): a woman lying asleep on her back, mouth slightly open, soft curved air lines at her nose. Trees and a basket in the background. No text on the notebook, no other people.",[])
q("olumsuz_kok","görselli","KG8","kolay","Pikniğe giden bir ailede herkes farklı bir iş yapıyor. Kişilerin başlarının üstünde yıldız, üçgen, daire ve kare işaretleri vardır.\n\n**Omurilik soğanının denetlediği bir olay hangi işaretli kişide <u>görülmemektedir</u>?**".replace("**Omurilik soğanının denetlediği bir olay hangi işaretli kişide <u>görülmemektedir</u>?**","**Hangi işaretli kişinin yaptığı iş, omurilik soğanının denetlediği bir olay <u>değildir</u>?**"),
["Daire","Yıldız","Üçgen","Kare"],
[None,"Hapşırmanın isteyerek yapıldığını düşünür; hapşırmayı omurilik soğanı denetler.","Su içmenin yutma bölümünü gözden kaçırır; yutmayı omurilik soğanı denetler.","Uyuyan kişide hiçbir olay sürmediğini sanır; solunum devam etmektedir."],
"Omurilik soğanı hapşırma, yutma ve solunum gibi olayları denetler. Yıldızlı kişi hapşırmakta, üçgenli kişi suyu yutmakta, kareli kişi uyurken nefes almaktadır. Daireli çocuk ise yazı yazmaktadır; bu istemli hareketi beyin yönetir.","P17","Öğrenci hangi kişinin ne yaptığını yalnız görselden anlar.")

tab("P18",["Bilgisayar parçası","Yaptığı iş","Benzettiği yapı"],[["Klavye","Dışarıdan bilgi alır.","Duyu organı"],["Kablolar","Bilgiyi taşır.","Beyincik"],["İşlemci","Bilgiyi değerlendirir,\nkomut verir.","Beyin"],["Yazıcı","Komuta uyup iş yapar.","Kas"]],[1.8,2.4,1.7],5.4)
q("hata_bulma","tablolu","KG4","orta","Koray, bilişim dersinde öğrendiği bilgisayar parçalarını sinir sistemiyle eşleştirip bir tablo hazırlıyor. Öğretmeni tabloda tek bir hata olduğunu söylüyor.\n\n**Koray hatasını düzeltmek için ne yapmalıdır?**",
["Kabloları sinirlere benzetmelidir.","Klavyeyi kaslara benzetmelidir.","İşlemciyi omurilik soğanına benzetmelidir.","Yazıcıyı duyu organına benzetmelidir."],
[None,"Doğru olan satırı bozar; klavye bilgi aldığı için duyu organına benzer.","Karar veren parçayı solunumu denetleyen yapıya bağlar; bu satır zaten doğrudur.","İş yapan parçayı bilgi alan parça sanır; yazıcı kas gibi komuta uyar."],
"Tabloda kabloların işi bilgi taşımaktır. Vücutta iletileri taşıyan yapılar sinirlerdir; beyincik ise denge ve kasların uyumundan sorumludur. Klavye, işlemci ve yazıcının yaptığı iş, yanlarında yazan yapılara uymaktadır.","P18","Öğrenci hatalı eşleştirmeyi yalnız tablodan bulur.")

@ciz_("P19",5.4,2.9)
def _(ax):
    x=[0,1,3,7]; ax.plot(x,[20,18,17,16],"-o",c="#2e7d32",label="Her gün tekrar eden grup"); ax.plot(x,[20,13,9,5],"--s",c="#6d4c41",label="Hiç tekrar etmeyen grup")
    for a,b,c in zip(x,[20,18,17,16],[20,13,9,5]): ax.text(a,b+1,b,ha="center",fontsize=9); a and ax.text(a,c+1,c,ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_ylim(0,28); sade(ax,"Öğrenmeden sonra geçen gün","Hatırlanan kelime sayısı"); ax.legend(fontsize=9,frameon=False,loc="upper right")
q("veri_yorumlama","grafikli","KG3","orta","İki gruba aynı gün 20 İngilizce kelime öğretiliyor. Bir grup kelimeleri her gün tekrar ediyor, öteki grup etmiyor. Kelimeler sonraki günlerde yeniden soruluyor.\n\n**Bu verilerden sinir sistemiyle ilgili hangi sonuç çıkarılabilir?**",
["Tekrar etmek, bilginin beyinde daha uzun süre saklanmasına yardım eder.","Tekrar edilmeyen bilgilerin tamamı beyinden bir haftada silinir.","Tekrar etmek, beynin bir günde öğrendiği kelime sayısını artırır.","Kelimeleri hatırlamak için beyin yerine beyincik çalışmaktadır."],
[None,"Azalmayı tamamen yok olma sanır; tekrar etmeyen grup 7. günde 5 kelime hatırlamıştır.","Başlangıç değerlerine bakmaz; iki grup da ilk gün 20 kelime öğrenmiştir.","Hatırlama görevini yanlış yapıya verir; hafızanın merkezi beyindir."],
"İki grup da 20 kelimeyle başlamıştır. 7. günde tekrar eden grup 16, etmeyen grup 5 kelime hatırlamıştır. Hafıza beynin görevidir; veriler tekrarın bilginin beyinde saklanmasına yardım ettiğini gösterir.","P19","Öğrenci grupların hatırladığı kelime sayısını yalnız grafikten okur.")

GEM["P20"]=("A small puppet theatre stage seen from the front with the top open. Above the stage a puppeteer (upper body and both hands visible) looks down and holds a wooden control cross. From the cross, six thin strings go down to one wooden marionette: strings attach to its two hands, two knees, head and back. One hand of the marionette is raised because its string is pulled tight; the other strings hang loosely. Red curtains on both sides. The strings must be clearly visible. No audience, no text, no second puppet.",[])
q("model_benzetme","öncüllü","KG12","zor","Kukla gösterisi izleyen Lara, sahnedeki düzeni sinir sistemine benzetiyor: Kuklacı ellerini oynattıkça ipler geriliyor ve kukla hareket ediyor. Kukla hiçbir şey hissetmiyor.\n\n**Lara'nın benzetmesi için**\nI. İplerin yaptığı iş, kaslara ileti götüren sinirlerin işine benzer.\nII. Kuklacı, hareketlere karar veren beyne benzer.\nIII. Benzetme, duyu organından beyne ileti gidişini de gösterir.\n\n**ifadelerinden hangileri söylenebilir?**",
["Yalnız II","I ve II","II ve III","I, II ve III"],
["İplerin kuklacıdan kuklaya hareketi taşıdığını gözden kaçırır; I de doğrudur.",None,"İletinin yalnız kuklacıdan kuklaya gittiğini fark etmez; III yanlıştır.","Benzetmenin sinir sistemini eksiksiz gösterdiğini sanır; kukla bilgi göndermez."],
"I doğrudur; ipler kuklacının hareketini kuklanın kol ve bacaklarına taşır. II doğrudur; ne yapılacağına kuklacı karar verir. III yanlıştır; kukla hissetmediği için kukladan kuklacıya bilgi gitmez, benzetme duyu iletilerini gösteremez.","P20","Öğrenci iplerin nereye bağlı olduğunu ve hareketi başlatanı görselden görür.",dogru="I ve II")

@ciz_("P21",5.6,2.8)
def _(ax):
    alan(ax,12,6); ax.add_patch(Ellipse((4.4,2.7),6.6,4.6,fc="#bbdefb",ec="#1565c0",alpha=.6,lw=1.5)); ax.add_patch(Ellipse((7.6,2.7),6.6,4.6,fc="#ffe0b2",ec="#e65100",alpha=.6,lw=1.5))
    ax.text(3,5.4,"Merkezî sinir sistemi",ha="center",fontsize=10,weight="bold"); ax.text(9,5.4,"Çevresel sinir sistemi",ha="center",fontsize=10,weight="bold")
    ax.text(2.6,2.7,"K\n\nBeyin ve\nomurilikte\nbulunur",ha="center",va="center",fontsize=9.5); ax.text(6,2.7,"L",ha="center",va="center",fontsize=12,weight="bold"); ax.text(9.4,2.7,"M\n\nKol ve bacaklara\ndağılır",ha="center",va="center",fontsize=9.5)
q("karsilastirma","görselli","KG8","orta","Yağız, merkezî ve çevresel sinir sistemini kesişen iki kümeyle karşılaştırıyor. K ve M bölümlerine birer özellik yazmış, ortak bölüm olan L'yi boş bırakmıştır.\n\n**Yağız kümelerin L bölümüne hangi özelliği yazmalıdır?**",
["İletilerin taşınmasında görev alır.","Kafatası ve omurga ile korunur.","Düşünme ve öğrenmeyi sağlar.","Beyin ve omurilikten çıkan sinirlerden oluşur."],
[None,"Yalnız merkezî sinir sisteminin özelliğini ortak sanır; bu özellik K bölümüne yazılır.","Beynin görevini iki sisteme birden verir; bu özellik K bölümüne yazılır.","Çevresel sinir sisteminin tanımını ortak sanır; bu özellik M bölümüne yazılır."],
"L bölümü iki kümenin kesişimidir; buraya ikisinde de bulunan özellik yazılır. Omurilik de sinirler de ileti taşır, bu yüzden iletilerin taşınması ortaktır. Kemiklerle korunma ve düşünme yalnız merkezî, sinirlerden oluşma yalnız çevresel bölüme aittir.","P21","Öğrenci L bölümünün iki kümenin ortağı olduğunu yalnız görselden görür.")

GEM["P22"]=("Two panels side by side. Panel 1 (left): a doctor's office; a boy sits on the edge of an examination table with legs hanging freely; the doctor taps just below his kneecap with a small rubber reflex hammer; the boy's lower leg swings slightly forward with small motion lines; the boy is looking away at a poster-free wall, relaxed. Panel 2 (right): a grass football pitch; the same boy in sports clothes looks carefully at a small goal, his leg swinging forward to kick a ball toward it. Same leg in both panels. No text, no numbers, no scoreboard.",["1","2"])
q("karsilastirma","uzun şıklı","KG2","kolay","Deniz'in bacağı bir gün içinde iki kez öne doğru sallanıyor. Birincisi doktor muayenesinde, ikincisi futbol sahasında oluyor.\n\n**Deniz'in iki bacak hareketi arasındaki fark hangisinde doğru açıklanmıştır?**",
["1'de hareketi omurilik düşünmeden yönetir, 2'de vuruş kararını beyin verir.","1'de hareketi beyin düşünerek yönetir, 2'de vuruş kararını omurilik verir.","1'de hareketi beyincik düşünerek yönetir, 2'de kararı omurilik soğanı verir.","1'de hareketi kas kendi başına yapar, 2'de vuruş kararını omurilik verir."],
[None,"İki durumu yer değiştirir; çekiçle vurulunca oluşan hareket düşünülmeden olur.","Denge ve solunum merkezlerini bu hareketlerle karıştırır.","Refleks sırasında sinir sisteminin görev almadığını sanır; ileti omuriliğe gider."],
"1. karede doktor diz kapağının altına vurmakta, bacak kendiliğinden kalkmaktadır; bu, omuriliğin yönettiği bir reflekstir. 2. karede Deniz kaleye bakıp topa vurmaktadır; bu istemli hareketin kararını beyin verir.","P22","Öğrenci iki hareketin hangi durumda olduğunu yalnız görselden anlar.")

@ciz_("P23",5.4,2.8)
def _(ax):
    ax.bar(["Sessiz\noda","Konuşma\nsesi","Konuşma sesi\nve telefon"],[18,13,7],color=["#c5e1a5","#fff59d","#ef9a9a"],ec="#333",width=.55)
    for i,v in enumerate([18,13,7]): ax.text(i,v+.4,v,ha="center",fontsize=9.5)
    ax.set_ylim(0,21); sade(ax,"Çalışma ortamı","Bulunan fark sayısı")
q("deney_tasarimi","grafikli","KG7","orta","Aynı öğrenciler, farklı ortamlarda iki resim arasındaki farkları arıyor. Süre her ortamda 5 dakikadır, resimlerin zorluğu eşittir. Ortalama sonuçlar çubuklarla gösterilmiştir.\n\n**Öğrenciler bu çalışmayla hangi sorunun cevabını aramıştır?**",
["Dikkat dağıtan uyarılar beynin bir işi yapmasını nasıl etkiler?","Resimlerin zorluğu beynin bir işi yapmasını nasıl etkiler?","Çalışma süresi uzadıkça bulunan fark sayısı nasıl değişir?","Öğrencilerin yaşı bulunan fark sayısını nasıl etkiler?"],
[None,"Sabit tutulan bir koşulu araştırılan değişken sanır; resimler eşit zorluktadır.","Süreyi değişken sanır; her ortamda 5 dakika verilmiştir.","Verilmeyen bir bilgiyi soruya katar; aynı öğrenciler yarışmıştır."],
"Yatay eksende değişen özellik çalışma ortamıdır; sessiz odadan telefonlu ortama gidildikçe dikkat dağıtan uyarılar artar. Ölçülen, bulunan fark sayısıdır. Süre, zorluk ve öğrenciler aynı tutulduğundan onlarla ilgili soru araştırılmamıştır.","P23","Öğrenci değiştirilen ve ölçülen özelliği yalnız grafiğin eksenlerinden bulur.")

GEM["P24"]=("One large child's head and shoulders in profile facing right at a bakery counter; the head is semi-transparent so the pink brain is visible. A fresh loaf with steam is in front of the nose, a small ringing hand bell is near the ear, a red apple is in front of the eye at a distance. Three clear yellow dashed lines with arrowheads run INSIDE the head: from the eye to the brain, from the ear to the brain, and from the nose to the brain. All three arrowheads point toward the brain and end in it. No line leaves the brain. No text, no letters, no thought bubble.",[])
q("temsil_degistirme","görselli","KG7","kolay","Fırına giren Umay elmayı görüyor, zilin sesini duyuyor, ekmeğin kokusunu alıyor. Ressam ağabeyi bu anı çizip oklarla iletilerin yönünü de ekliyor.\n\n**Ağabeyinin çizimine en uygun başlık hangisidir?**",
["Duyulardan gelen iletiler beyinde anlam kazanır","Beynin kararları göz, kulak ve buruna gönderilir","Göz, kulak ve burun iletileri birbirine gönderir","Koku ve sesler omurilikte anlam kazanır"],
[None,"Okların yönünü ters okur; oklar beyinden çıkmaz, beyne gider.","Okların başladığı ve bittiği yeri karıştırır; her ok ayrı ayrı beyne ulaşır.","İletilerin ulaştığı yeri yanlış belirler; oklar başın içindeki beyinde biter."],
"Çizimde üç ok gözden, kulaktan ve burundan başlayıp beyinde bitmektedir. Duyu organları uyarıyı alır, sinirler iletiyi beyne taşır; elma, zil ve ekmek kokusu beyinde anlamlandırılır. Beyinden çıkan ok bulunmadığı için kararların gönderilmesi gösterilmemiştir.","P24","Öğrenci okların nereden başlayıp nerede bittiğini yalnız çizimden görür.")

q("hata_bulma","bağlam","KG4","zor","Selin, su birikintisine basmamak için kenara sıçrayan kardeşini gözleyip bir açıklama yazıyor:\n1. Kardeşimin gözü birikintiyi algıladı.\n2. Sinirler iletiyi beynine taşıdı.\n3. Beyni yolu değiştirmeye karar verdi.\n4. Karar, omurilikten geçmeden yalnız beyincikle bacak kaslarına ulaştı.\n5. Bacak kasları kasıldı ve kardeşim sıçradı.\n\n**Selin'in açıklamasındaki ilk bilimsel hata kaçıncı cümlededir?**",
["2","3","4","5"],
["Gözden gelen iletinin önce omuriliğe gitmesi gerektiğini düşünür; bu cümle doğrudur.","Sıçramayı refleks sanır; birikinti görülüp yol bilinçli olarak değiştirilmiştir.",None,"Kasların emir almadan çalıştığını düşünür; bu cümle kendi başına doğrudur."],
"Göz uyarıyı alır, sinirler iletiyi beyne taşır ve beyin karar verir; ilk üç cümle doğrudur. Bacaklara giden kararlar beyinden omuriliğe, oradan sinirlerle kaslara ulaşır. 4. cümle omuriliğin bu taşıma görevini yok saydığı için ilk hatadır; 5. cümle ise doğrudur.",dogru="4")
# ===================== TEST 26-50 =====================
@ciz_("P26",5.8,3.2)
def _(ax):
    alan(ax,12,6.8)
    for i,(h,ys) in enumerate([("K",["Göz","Omurilik","Kol kası"]),("L",["Göz","Beyin","Omurilik","Kol kası"]),("M",["Kol kası","Omurilik","Beyin","Göz"]),("N",["Göz","Omurilik\nsoğanı","Beyincik","Göz"])]):
        y=5.2-i*1.7; ax.text(.35,y+.65,h,fontsize=12,weight="bold",ha="center",va="center")
        for j,t in enumerate(ys):
            kut(ax,.9+j*2.85,y,2.2,1.3,t,"#e1f5fe",9.5)
            if j: okk(ax,(.9+j*2.85-.62,y+.65),(.9+j*2.85+.03,y+.65))
q("temsil_degistirme","görselli","KG7","orta","Otobüs camından bakan Kuzey, kaldırımda arkadaşını görüp tanıyor ve ona el sallıyor. Öğretmeni bu olayı anlatan yolu dört şema arasından seçmesini istiyor.\n\n**Kuzey'in seçmesi gereken şema hangisidir?**",["K","L","M","N"],
["Tanıma ve karar verme basamağını atlar; bu yolda beyin bulunmaz.",None,"Yolu tersten kurar; olay kol kasında değil gözde başlar.","İletinin kola hiç ulaşmadığını fark etmez; bu yol yine gözde biter."],
"Olay gözün arkadaşını görmesiyle başlar. Tanıma ve el sallama kararı beyinde gerçekleşir. Karar omurilik üzerinden kol kasına ulaşır. Göz, beyin, omurilik ve kol kası sırasını yalnız L şeması verir.","P26","Öğrenci iletinin uğradığı yapıları yalnız şemalardan karşılaştırır.",dogru="L")

GEM["P27"]=("One adult human skeleton standing in a museum glass case, full front view turned slightly to the side so that the skull, the rib cage, the backbone below the ribs and the pelvis are all clearly visible. Four small solid black markers placed exactly on the bones: STAR on the skull, TRIANGLE on the front of the rib cage (breastbone), CIRCLE on the lower backbone between the ribs and the pelvis, SQUARE on the pelvis. Soft museum light, plain wall. No nerves, no organs, no text, no information plate.",[])
q("cikarim","görselli","KG5","kolay","Müzedeki iskeletin önünde duran rehber, “Bu kemiklerden biri olmasaydı omurilik darbelere karşı korunamazdı.” diyor. Kemikler dört işaretle gösterilmiştir.\n\n**Rehberin sözünü ettiği kemik yapı hangi işaretin bulunduğu yerdir?**",
["Daire","Yıldız","Üçgen","Kare"],
[None,"Beyni koruyan kafatasını seçer; omurilik sırt boyunca uzanır.","Kalp ve akciğerleri koruyan göğüs kafesini omuriliği koruyan yapı sanır.","Omurganın alt ucundaki kalça kemiğini omurga ile karıştırır."],
"Omurilik, omurganın içinde sırt boyunca uzanır ve omurga tarafından korunur. İskelette daire omurganın üzerindedir. Yıldızın bulunduğu kafatası beyni, üçgenin bulunduğu göğüs kafesi kalp ile akciğerleri korur.","P27","Öğrenci işaretlerin hangi kemikte olduğunu yalnız görselden bulur.")

tab("P28",["Hareket","Önceden\nkarar verildi mi?","İsterse\nyapmayabilir miydi?","Süre\n(saniye)"],[["K","Hayır","Hayır","0,05"],["L","Evet","Evet","0,30"],["M","Hayır","Hayır","0,10"],["N","Evet","Evet","0,09"]],[1.2,1.9,2.1,1.2],5.4)
q("siniflama","tablolu","KG8","zor","Bir spor bilimci, sporcuların antrenmanda yaptığı dört hareketi videodan inceliyor. Her sporcuyla konuşup hareketin nasıl yapıldığını soruyor ve süreyi ölçüyor.\n\n**Bu kayıtlara göre hangi hareketler reflekstir?**",
["K ve M","K, M ve N","K ve N","Yalnız K"],
[None,"Yalnız süreye bakar; N kısa sürse de önceden karar verilmiş bir harekettir.","En kısa iki süreyi seçer; N'yi sporcu isteyerek yapmıştır.","Yalnız en hızlı hareketi refleks sayar; M'de de karar verilmemiştir."],
"Refleks, düşünmeden ve istem dışı yapılan harekettir. K ve M'de önceden karar verilmemiştir ve sporcu hareketi engelleyememiştir. N, 0,09 saniye sürse de sporcu ona önceden karar vermiştir; hızlı olması tek başına refleks olduğunu göstermez.","P28","Öğrenci hareketlerin özelliklerini yalnız tablodan alır.")

q("oncullu","öncüllü","KG15","orta","Kalabalık bir lokantada çalışan garson Oya, dört masanın siparişini aklında tutuyor. Bir elindeki dolu tepsiyi devirmeden masaların arasından geçiyor. Bu sırada nefes alıp vermeyi hiç düşünmüyor.\n\n**Oya çalışırken**\nI. siparişleri hatırlamada beyin,\nII. tepsiyi devirmeden yürümede beyincik,\nIII. solunumun sürmesinde omurilik soğanı\n\n**yapılarından hangileri görev almaktadır?**",
["Yalnız I","I ve II","II ve III","I, II ve III"],
["Bir anda yalnız beynin çalıştığını sanır; denge ve solunum da sürmektedir.","Düşünülmeyen olayın sinir sistemiyle ilgisi olmadığını sanır; III de doğrudur.","Aklında tutmanın bir beyin görevi olduğunu gözden kaçırır.",None],
"Siparişleri akılda tutmak hafızayla ilgilidir ve beynin görevidir. Yürürken tepsinin devrilmemesi için kasların uyumunu ve dengeyi beyincik sağlar. Solunum, Oya düşünmese de omurilik soğanının denetiminde sürer. Üç yapı da aynı anda çalışmaktadır.",dogru="I, II ve III")

@ciz_("P30",5.8,3.0)
def _(ax):
    x=np.arange(2); ax.bar(x-.19,[60,46],.36,color="#fff59d",ec="#333",label="Gözler açık"); ax.bar(x+.19,[34,9],.36,color="#78909c",ec="#333",label="Gözler kapalı")
    for a,v in zip([-.19,.81,.19,1.19],[60,46,34,9]): ax.text(a,v+1.2,v,ha="center",fontsize=9.5)
    ax.set_xticks(x); ax.set_xticklabels(["Sert zemin","Yumuşak minder"]); ax.set_ylim(0,82); sade(ax,None,"Dengede kalma (saniye)"); ax.legend(fontsize=9,frameon=False,ncol=2,loc="upper center")
q("veri_yorumlama","uzun şıklı","KG3","zor","Jimnastik antrenörü, sporcusunun tek ayak üzerinde kaç saniye dengede kaldığını dört ayrı durumda ölçüyor. Beyinciğin dengeyi nasıl sağladığını bu ölçümlerle açıklamak istiyor.\n\n**Antrenörün ölçümlerinden hangi sonuç çıkarılabilir?**",
["Beyincik dengeyi sağlarken gözlerden ve ayaklardan gelen bilgilerden yararlanır.","Beyincik yalnız gözler açıkken çalışır, gözler kapanınca görevini tamamen bırakır.","Beyincik yalnız ayaklardan bilgi alır, gözlerin açık olması dengeyi etkilemez.","Yumuşak zemin, gözlerin kapanmasına göre dengeyi her durumda daha çok bozar."],
[None,"Süre azalınca denge tümüyle yok oldu sanır; gözler kapalıyken 34 saniye durulmuştur.","Aynı zemindeki sütunları karşılaştırmaz; sert zeminde 60 saniye 34'e düşmüştür.","İki etkiyi karşılaştırmaz; sert zeminde göz kapatmak 26, minder ise 14 saniye azaltmıştır."],
"Aynı zeminde gözler kapanınca süre kısalmaktadır: 60'tan 34'e ve 46'dan 9'a. Gözler aynı durumdayken yumuşak mindere geçmek de süreyi kısaltır: 60'tan 46'ya ve 34'ten 9'a. Demek ki hem gözlerden hem ayaklardan gelen bilgi dengede işe yaramaktadır.","P30","Öğrenci dört durumdaki süreleri yalnız grafikten karşılaştırır.")

GEM["P31"]=("Two panels side by side showing the same girl (green helmet, knee pads) on the same ice rink. Panel 1 (left): her first day; she is about to fall, knees bent inward, arms waving, one skate off the ice, holding the barrier with one hand. Panel 2 (right): one month later; she glides smoothly on one foot with the other leg stretched back, arms open, calm face, no barrier near her. A small plain wall calendar without any writing hangs behind in both panels: in panel 1 only one square is coloured, in panel 2 all squares are coloured. No text, no numbers, no other skaters.",["1","2"])
q("cikarim","görselli","KG3","orta","Lale buz pateni kursuna başlıyor. Annesi kursun başında ve bir ay sonra birer fotoğraf çekiyor. Bu sürede Lale hareketleri her gün tekrar etmiştir.\n\n**İki fotoğraf arasındaki değişim en iyi nasıl açıklanır?**",
["Beyin hareketleri öğrenmiş, beyincik kasların uyumunu daha iyi sağlamıştır.","Omurilik soğanı hareketleri öğrenmiş, beyin dengeyi tek başına sağlamıştır.","Hareketler reflekse dönüşmüş, beyin ve beyincik artık çalışmaz olmuştur.","Kaslar güçlenmiş, sinir sisteminin bu değişimde bir görevi olmamıştır."],
[None,"Yapıların görevlerini karıştırır; öğrenme beynin, denge beyinciğin işidir.","Alışılan hareketi refleks sanır; Lale isteyerek kaymakta ve dengesini korumaktadır.","Değişimi yalnız kas gücüne bağlar; denge ve öğrenme sinir sisteminin işidir."],
"İlk fotoğrafta Lale düşmek üzeredir, bir ay sonra tek ayak üzerinde dengeli kaymaktadır. Tekrarla öğrenme beynin görevidir. Kol, bacak ve gövde kaslarının uyumu ile dengeyi ise beyincik sağlar; iki yapı birlikte çalışmıştır.","P31","Öğrenci denge ve becerideki değişimi yalnız iki fotoğraftan görür.")

@ciz_("P32",5.8,2.9)
def _(ax):
    alan(ax,12,6); du={"Parmak":(1.2,3),"Omurilik":(5.4,3),"Beyin":(10.2,4.7),"Kol kası":(10.2,3),"Bacak kası":(10.2,1.3)}
    def hat(p,c,ls,h,tx):
        p=np.array(p); ax.plot(p[:,0],p[:,1],c=c,lw=3.2,ls=ls,zorder=1); ax.text(*tx,h,fontsize=11,weight="bold",color=c,ha="center",va="center")
    hat([(1.2,3.18),(5.4,3.18),(9,3.18)],"#c62828","-","K",(7.6,2.72)); okk(ax,(8.2,3.18),(9.15,3.18),"#c62828",lw=2.5)
    hat([(1.2,3.5),(6.2,3.5),(8.2,4.9),(9,4.9)],"#1565c0","--","L",(7,4.7)); okk(ax,(8.3,4.9),(9.15,4.9),"#1565c0",lw=2.5)
    hat([(9.2,4.45),(8.6,4.45),(6.6,2.1),(6.6,1.3),(9,1.3)],"#2e7d32",":","M",(6.1,1.3)); okk(ax,(8.2,1.3),(9.15,1.3),"#2e7d32",lw=2.5)
    for a,(x,y) in du.items(): kut(ax,x-1.1,y-.5,2.2,1,a,"#ffffff",9.5,True)
    ax.text(6,.25,"Oklar trenlerin gidiş yönünü gösterir.",ha="center",fontsize=9.5)
q("temsil_degistirme","görselli","KG7","zor","Poyraz, vücuttaki iletileri K, L ve M trenleriyle anlatan bir “sinir metrosu” haritası çiziyor. Sonra bir olay düşünüyor: Karanlıkta çantasına elini sokup **bakmadan** anahtarını tanıyor.\n\n**Poyraz'ın düşündüğü olayda “bu bir anahtar” bilgisi hangi trenle ulaşır?**".replace("**bakmadan**","bakmadan"),
["Yalnız L","Yalnız K","Yalnız M","K ve M"],
[None,"Tanımanın omurilikten kasa giden iletiyle olduğunu sanır; bu yol refleks yoludur.","İletinin yönünü ters düşünür; M treni beyinden bacak kasına gitmektedir.","Parmakla ilgili ve beyinle ilgili hatları birleştirir; ikisi de beyinde bitmez."],
"Dokunarak tanımak için parmaktan gelen iletinin beyne ulaşması gerekir; tanıma beyinde olur. Haritada parmaktan başlayıp omurilikten geçerek beyinde biten tek hat L'dir. K hattı kol kasında, M hattı bacak kasında bitmektedir.","P32","Öğrenci hatların başladığı ve bittiği durakları yalnız haritadan izler.")

q("kanit_secme","uzun şıklı","KG9","zor","Yoga dersinde Nil'in ayağı birden minderden kalkıyor. Eğitmen bunun bir refleks olup olmadığını merak ediyor ama yalnız **bir** soru sorabilecek.\n\n**Eğitmenin hareketin refleks olup olmadığını anlaması için en uygun soru hangisidir?**".replace("**bir**","bir"),
["“Ayağını kaldırmayı düşündün mü, yoksa kendiliğinden mi oldu?”","“Ayağını kaldırırken nefes alıp vermeyi sürdürdün mü?”","“Ayağını ne kadar yükseğe kaldırdığını hatırlıyor musun?”","“Ayağını kaldırırken bacağındaki kaslar kasıldı mı?”"],
[None,"Solunumun her durumda sürdüğünü gözden kaçırır; cevap iki durumda da aynıdır.","Hareketin büyüklüğünü ölçüt sayar; refleks de istemli hareket de küçük ya da büyük olabilir.","Kasılmanın yalnız reflekste olduğunu sanır; istemli harekette de kaslar kasılır."],
"Refleksi istemli hareketten ayıran özellik, düşünülmeden ve kendiliğinden olmasıdır. Bu yüzden Nil'in hareketi düşünüp düşünmediği sorulmalıdır. Kasların kasılması ve nefes alma iki tür harekette de görülür; bunlar ayırt etmeye yaramaz.")

GEM["P34"]=("One scene in a dim forest at dusk, a single wide panel. On the left, a hiker boy with a backpack has stopped, one step back, looking down at the path ahead. On the right part of the path lies a coiled brown ROPE, clearly a rope with twisted fibres and a frayed end. Above the boy's head a cloud-shaped thought bubble shows a coiled brown SNAKE with a head and tongue. No real snake anywhere on the ground. No text, no other people or animals.",[])
q("cikarim","görselli","KG3","orta","Akşamüstü ormanda yürüyen Alp aniden duruyor. Yerdeki nesne ile Alp'in aklından geçen aynı değildir. Gözleri sağlamdır, bir adım yaklaşınca yanıldığını anlayacaktır.\n\n**Alp'in yaşadığı bu durum neyi gösterir?**",
["Gözün aldığı uyarıyı beyin yorumlar ve yorum bazen yanlış olabilir.","Gözün aldığı uyarıyı göz kendisi yorumlar ve beyne sonucu bildirir.","Göz uyarıyı alamadığında beyincik onun yerine görme işini yapar.","Göz ile beyin arasındaki sinirler karanlıkta ileti taşımayı bırakır."],
[None,"Anlamlandırmanın gözde olduğunu sanır; göz yalnız uyarıyı alır.","Beyinciğe görme görevi verir; beyincik denge ve kasların uyumundan sorumludur.","Loş ışıkta iletinin tümüyle kesildiğini düşünür; Alp yerdeki nesneyi görmüştür."],
"Yerde kıvrılmış bir ip vardır, Alp'in düşünce balonunda ise yılan görülmektedir. Göz ipin görüntüsünü almış, sinirler iletiyi beyne taşımıştır. Loş ışıkta beyin bu görüntüyü yılan olarak yorumlamıştır; yani görmenin anlam kazandığı yer beyindir.","P34","Öğrenci yerdeki nesne ile düşünülen nesnenin farkını yalnız görselden anlar.")

@ciz_("P35",5.4,2.7)
def _(ax):
    x=[0,5,10,15,20,25,30]; y=[18,18,36,40,28,20,18]
    ax.axvspan(5,15,color="#ffe0b2",alpha=.7); ax.text(10,46,"Koşuyor",ha="center",fontsize=9.5,weight="bold"); ax.plot(x,y,"-o",c="#00695c")
    for a,b in zip(x,y): ax.text(a,b+1.6,b,ha="center",fontsize=9)
    ax.set_ylim(0,52); ax.set_xticks(x); sade(ax,"Süre (dakika)","Dakikadaki nefes sayısı")
q("veri_yorumlama","grafikli","KG15","kolay","Beden eğitimi dersinde İlker bir süre oturuyor, sonra koşuyor, sonra yeniden oturuyor. Nefes sayısını hiç düşünmüyor; arkadaşı onun yerine sayıp grafiğe işliyor.\n\n**İlker'in nefes sayısındaki değişimi hangi yapı denetlemiştir?**",
["Omurilik soğanı","Beyincik","Omurilik","Kol ve bacak sinirleri"],
[None,"Koşarken dengeyi sağlayan yapıyı solunumu denetleyen yapı sanır.","İleti taşıma ve reflekslerden sorumlu yapıyı solunumun merkezi sanır.","Nefesi hareket eden organların sinirlerinin ayarladığını düşünür."],
"Grafikte nefes sayısı koşarken 18'den 40'a çıkmış, dinlenirken yeniden 18'e inmiştir. İlker bunu düşünerek yapmamıştır. Solunumun vücudun ihtiyacına göre hızlanıp yavaşlamasını omurilik soğanı denetler.","P35","Öğrenci nefes sayısının nasıl değiştiğini yalnız grafikten görür.")

@ciz_("P36",5.9,3.5)
def _(ax):
    alan(ax,12,7.2); kut(ax,3.8,6,4.4,1.05,"SİNİR SİSTEMİ","#b3e5fc",10,True)
    kut(ax,.6,4.1,5.6,1.05,"Merkezî sinir sistemi","#e1f5fe"); kut(ax,8.3,4.1,3.5,1.05,"M","#fff176",11,True)
    okk(ax,(5,6),(3.6,5.2)); okk(ax,(7,6),(9.8,5.2))
    for i,(t,g,c) in enumerate([("Beyin","düşünme","#e1f5fe"),("K","denge","#fff176"),("Omurilik\nsoğanı","solunum","#e1f5fe"),("L","diz\nrefleksi","#fff176")]):
        x=i*2; kut(ax,x,2.2,1.95,1.15,t,c,9.5 if len(t)>1 else 11,len(t)==1); okk(ax,(3.4,4.1),(x+1,3.4)); okk(ax,(x+1,2.2),(x+1,1.35)); kut(ax,x,.2,1.95,1.1,g,"#ffffff",9.5)
    okk(ax,(10,4.1),(10,3.4)); kut(ax,8.3,1.7,3.5,1.65,"beyin ve\nomurilikten\nçıkan sinirler","#ffffff",9.5)
q("oncullu","öncüllü","KG8","zor","Ünite sonunda Beril bir kavram haritası hazırlıyor. Arkadaşlarının tamamlaması için K, L ve M kutularını boş bırakıyor, öteki kutulara yapıları ve görevleri yazıyor.\n\n**Beril'in haritasında**\nI. K yerine beyincik,\nII. L yerine omurilik,\nIII. M yerine istemli hareket\n\n**yazılabilir mi; hangileri uygundur?**".replace("**yazılabilir mi; hangileri uygundur?**","**ifadelerinden hangileri yazılabilir?**"),
["Yalnız I","I ve II","II ve III","I, II ve III"],
["Diz refleksini yöneten yapının omurilik olduğunu gözden kaçırır.",None,"Denge görevini beyincikle ilişkilendiremez; M'yi de sistem adı yerine olayla doldurur.","M'nin altındaki tanımı okumaz; orada çevresel sinir sistemi anlatılmaktadır."],
"K kutusunun altında denge yazar; dengeyi beyincik sağlar, I uygundur. L'nin altında diz refleksi vardır; bu refleksi omurilik yönetir, II uygundur. M ise beyin ve omurilikten çıkan sinirlere bağlıdır; buraya çevresel sinir sistemi yazılmalıdır, III uygun değildir.","P36","Öğrenci boş kutuların neye bağlı olduğunu yalnız haritadan görür.",dogru="I ve II")

q("cikarim","uzun şıklı","KG17","orta","Diş hekimi, dolgu yapmadan önce Kerem'in diş etine uyuşturucu iğne yapıyor. İşlem sırasında Kerem hekimin aletini görüyor, sesini duyuyor ama dişinde acı hissetmiyor. Akşam dişi yeniden hissediliyor.\n\n**Kerem'in işlem sırasında acı hissetmemesinin nedeni ne olabilir?**",
["Dişten gelen iletinin sinirlerle beyne taşınması bir süre engellenmiştir.","Beynin bütün görevleri iğnenin etkisiyle bir süre durmuştur.","Dişteki sinirler iğnenin etkisiyle kalıcı olarak yok olmuştur.","Acı iletisi beyin yerine omurilik soğanında hissedilmiştir."],
[None,"Etkiyi bütün beyne yayar; Kerem işlem sırasında görmekte ve duymaktadır.","Geçici etkiyi kalıcı sanır; akşam diş yeniden hissedilmiştir.","Acının omurilik soğanında hissedildiğini düşünür; acı beyinde hissedilir."],
"Acının hissedilmesi için dişten gelen iletinin sinirlerle beyne ulaşması gerekir. Kerem görüp duyduğuna göre beyni çalışmaktadır; yalnız dişten gelen ileti ulaşmamıştır. Akşam his geri döndüğü için engel geçicidir.")

@ciz_("P38",5.6,2.7)
def _(ax):
    alan(ax,12,5.6)
    for x,h,c,ss in [(.1,"K grubu","#dcedc8",["Hapşırma","Yutma","Uykuda nefes alma"]),(6.1,"L grubu","#ffe0b2",["Şiir ezberleme","Tanıdık bir yüzü hatırlama","Soru çözme"])]:
        kut(ax,x,.1,5.8,5.3,"",c); ax.text(x+2.9,4.7,h,ha="center",va="center",fontsize=11,weight="bold",zorder=6)
        for i,s in enumerate(ss): kut(ax,x+.35,3.05-i*1.25,5.1,1.05,s,"#ffffff",9.5)
q("siniflama","görselli","KG14","orta","Melis, olayları kendi bulduğu bir kurala göre iki gruba ayırıyor. Kuralını söylemiyor, arkadaşlarından yeni bir olay çifti eklemelerini istiyor.\n\n**Melis'in kuralına göre gruplara hangi olaylar eklenmelidir?**",
["K: Kalbin atması — L: Ne giyeceğine karar verme","K: Bir masal anlatma — L: Öksürme","K: Kalbin atması — L: Öksürme","K: Bir masal anlatma — L: Ne giyeceğine karar verme"],
[None,"İki olayı ters gruba koyar; masal anlatmayı beyin, öksürmeyi omurilik soğanı yönetir.","K'yi doğru doldurur ama öksürmenin de omurilik soğanıyla ilgili olduğunu gözden kaçırır.","L'yi doğru doldurur ama masal anlatmanın düşünme gerektirdiğini gözden kaçırır."],
"K grubundaki hapşırma, yutma ve solunum omurilik soğanının denetlediği olaylardır. L grubundakiler ise beynin görevleridir: ezberleme, hatırlama ve düşünme. Kalbin atması K'ye, ne giyeceğine karar verme L'ye uyar.","P38","Öğrenci grupların ortak özelliğini yalnız kartlardaki örneklerden çıkarır.")

GEM["P39"]=("One large 3D-printed plastic brain model on a small stand, seen from BEHIND and slightly from the left. The big wrinkled upper part (two halves, pink) is complete. The short stalk leading down from the middle (green) and the beginning of the spinal cord (cream) are complete. But the place at the lower back, just under the pink part and behind the green stalk, is an EMPTY rounded hollow with two small connection pins visible: that one piece is missing. No loose piece lies on the table. Plain light grey background. No text, no markers.",[])
q("model_benzetme","görselli","KG16","zor","Üç boyutlu yazıcıyla basılan beyin modelinin bir parçası kargoda kaybolmuş. Modele arkadan bakan öğrenciler eksik parçayı yeniden basmak istiyor.\n\n**Gerçek bir insanda, modeldeki eksik parçanın yaptığı iş nedir?**",
["Yürürken kasların birbiriyle uyumlu çalışmasını sağlamak","Uykuda kalp atışının ve solunumun sürmesini sağlamak","Okunan bir hikâyeyi hatırlamayı ve anlatmayı sağlamak","Beyinden gelen iletileri kol ve bacak sinirlerine aktarmak"],
[None,"Boş yeri omurilik soğanının yeri sanır; ortadaki kısa yeşil parça modelde durmaktadır.","Boş yerin beyne ait olduğunu düşünür; üstteki kıvrımlı büyük parça tamdır.","Eksik parçayı omurilik sanır; aşağı uzanan parça modelde bulunmaktadır."],
"Modelde üstteki kıvrımlı büyük parça beyin, ortadan aşağı inen parçalar omurilik soğanı ve omuriliktir; bunlar tamdır. Başın arka alt kısmındaki boşluk beyinciğin yeridir. Beyincik kasların uyumlu çalışmasını ve dengeyi sağlar.","P39","Öğrenci hangi parçanın eksik olduğunu yalnız modelin görünüşünden bulur.")

q("olumsuz_kok","bağlam","KG2","orta","At binerken düşen Rüya'nın omuriliği bel hizasında zarar görmüştür. Başında ve kollarında bir yaralanma yoktur. Ailesi, günlük yaşamında nelerin değişebileceğini doktora soruyor.\n\n**Doktorun sayacağı güçlükler arasında hangisi <u>bulunmaz</u>?**",
["Okuduğu bir kitabı hatırlayamama","Ayak parmaklarını oynatamama","Ayağına değen soğuk suyu hissedememe","Merdiveni yürüyerek çıkamama"],
[None,"Bacağa giden kararın bel hizasından geçtiğini gözden kaçırır.","Ayaktan gelen iletinin beyne bel hizasından geçerek çıktığını gözden kaçırır.","Bacak kaslarına ileti ulaşmasının merdiven çıkmak için gerektiğini unutur."],
"Bel hizasındaki zarar, beyin ile bacaklar arasındaki ileti yolunu etkiler. Bu yüzden ayak parmaklarını oynatmak, ayaktaki soğuğu hissetmek ve merdiven çıkmak güçleşebilir. Okunanı hatırlamak beynin görevidir; Rüya'nın beyni zarar görmemiştir.")

tab("P41",["Cümle","Efe","Ada","Can","Su"],[["Beyincik dengeyi sağlar.","D","D","Y","D"],["Omurilik soğanı, öğrenme\nmerkezidir.","D","Y","Y","Y"],["Omurilik, bazı refleksleri\nyönetir.","D","Y","D","D"]],[3.2,.75,.75,.75,.75],5.7)
q("siniflama","tablolu","KG8","kolay","Bilgi yarışmasında dört öğrenci üç cümleye doğru (D) ya da yanlış (Y) kartı kaldırıyor. Hakem cevapları bir çizelgeye işliyor.\n\n**Hakemin çizelgesine göre üç cümleyi de doğru değerlendiren kimdir?**",
["Su","Ada","Can","Efe"],
[None,"Omuriliğin refleks yönetmediğini sanır; elin sıcaktan çekilmesi omurilikle olur.","Dengenin beyincikle ilgisini gözden kaçırır; ilk cümle doğrudur.","Bütün cümleleri doğru kabul eder; öğrenme omurilik soğanının görevi değildir."],
"Birinci cümle doğrudur (D). İkinci cümle yanlıştır (Y), çünkü öğrenme merkezi beyindir. Üçüncü cümle doğrudur (D). D-Y-D sırası çizelgede yalnız Su'nun sütununda vardır.","P41","Öğrenci cümleleri ve verilen cevapları yalnız çizelgeden okur.")

GEM["P42"]=("A three-panel comic strip, panels side by side, same boy with a blue cap in a park. Panel 1: he stands in front of a park map board (map shows only coloured shapes, no writing) and points at a path with his finger. Panel 2: a small leaf blown by the wind comes very close to his face and both his eyes are tightly shut, his arms still down. Panel 3: he bends down, picks up a plastic bottle from the grass and drops it into a green bin. No text, no speech bubbles, no numbers.",["1","2","3"])
q("siniflama","görselli","KG3","kolay","Çizgi romanın üç karesinde Bora parkta gezerken farklı hareketler yapıyor. Öğretmen, düşünülmeden yapılan hareketin bulunduğu kareyi soruyor.\n\n**Bora'nın hangi karedeki hareketi bir reflekstir?**",
["Yalnız 2. kare","Yalnız 1. kare","1 ve 3. kareler","2 ve 3. kareler"],
[None,"Haritada yer göstermeyi düşünülmeden yapılan hareket sanır; Bora yolunu seçmektedir.","İstemli hareketlerle refleksi ters anlar; bu karelerde Bora karar vererek davranır.","Şişeyi çöpe atmayı da alışkanlık diye refleks sayar; bu karar verilerek yapılır."],
"2. karede yaprak yüzüne yaklaşınca Bora'nın gözleri kendiliğinden kapanmıştır; bu, gözü koruyan bir reflekstir. 1. karede haritadan yol göstermesi, 3. karede şişeyi alıp çöpe atması düşünülerek yapılan istemli hareketlerdir.","P42","Öğrenci hangi karede hangi hareketin yapıldığını yalnız görselden anlar.")

@ciz_("P43",5.8,2.7)
def _(ax):
    ad=["Uyarının alınması","İletinin taşınması","Merkezde değerlendirme","Kasın kasılması"]; r=["#bbdefb","#ffffff","#ffcc80","#cfd8dc"]; ha_=["","///","","..."]
    for y,v in [(1,[3,4,15,5]),(0,[3,4,38,5])]:
        x=0
        for i,a in enumerate(v):
            ax.barh(y,a,left=x,color=r[i],ec="#333",hatch=ha_[i],height=.5,label=ad[i] if y else None); ax.text(x+a/2,y+.33,a,ha="center",fontsize=9); x+=a
    ax.set_yticks([1,0]); ax.set_yticklabels(["1. oyun","2. oyun"],fontsize=9.5); ax.set_ylim(-.45,2.5); ax.set_xlim(0,54); sade(ax,"Süre (saniyenin yüzde biri)",None,False); ax.legend(fontsize=9,ncol=2,loc="upper center",frameon=False)
q("karsilastirma","grafikli","KG2","zor","Bilgisayarda iki oyun oynanıyor. 1. oyunda ışık yanınca düğmeye basılıyor. 2. oyunda ışık yeşilse sağdaki, kırmızıysa soldaki düğmeye basılıyor. Tepki süresinin bölümleri grafikte gösterilmiştir.\n\n**2. oyunda tepkinin gecikmesinin nedeni nedir?**",
["Beynin ışığın rengine göre karar vermek için daha çok süre harcaması","Gözün renkli ışığı beyaz ışığa göre daha geç algılaması","Kararı kola taşıyan sinirlerin 2. oyunda yavaş çalışması","Kol kaslarının iki düğme arasında daha yavaş kasılması"],
[None,"Uyarının alınma süresini farklı sanır; bu süre iki oyunda da 3'tür.","İleti taşıma süresinin uzadığını düşünür; bu süre iki oyunda da 4'tür.","Kasılma süresinin arttığını düşünür; bu süre iki oyunda da 5'tir."],
"İki oyunda uyarının alınması (3), iletinin taşınması (4) ve kasın kasılması (5) aynıdır. Değişen tek bölüm merkezde değerlendirmedir: 15'ten 38'e çıkmıştır. 2. oyunda renge göre seçim yapmak gerektiğinden beyin karar vermek için daha çok süre harcamıştır.","P43","Öğrenci hangi bölümün uzadığını yalnız grafikten bulur.")

@ciz_("P44",5.6,2.9)
def _(ax):
    alan(ax,12,6.2)
    for x,y,b,g,c in [(.1,3.2,"Beyin","Öğrenme ve\nhatırlama","#f8bbd0"),(6.1,3.2,"Beyincik","Denge ve kasların\nuyumu","#ffe0b2"),(.1,.1,"Omurilik soğanı","Konuşma ve\nkarar verme","#dcedc8"),(6.1,.1,"Omurilik","Beyin ile vücut arasında\nileti taşıma","#d7ccc8")]:
        kut(ax,x,y,5.8,2.9,"",c); ax.text(x+2.9,y+2.2,b,ha="center",va="center",fontsize=10.5,weight="bold",zorder=6); ax.text(x+2.9,y+1,g,ha="center",va="center",fontsize=9.5,zorder=6)
q("hata_bulma","görselli","KG4","kolay","Koridora asılacak sinir sistemi posterinde dört yapı ve görevleri yazılıdır. Posteri inceleyen nöbetçi öğretmen, asılmadan önce bir yerin düzeltilmesini istiyor.\n\n**Posterde yapılması gereken düzeltme hangisidir?**",
["Omurilik soğanına “Solunum ve yutma” yazılmalıdır.","Beyinciğe “Solunum ve yutma” yazılmalıdır.","Omuriliğe “Denge ve kasların uyumu” yazılmalıdır.","Beyne “İleti taşıma ve refleks” yazılmalıdır."],
[None,"Doğru olan kutuyu değiştirir; denge ve kas uyumu beyinciğin görevidir.","Doğru olan kutuyu değiştirir; omurilik beyin ile vücut arasında ileti taşır.","Doğru olan kutuyu değiştirir; öğrenme ve hatırlama beynin görevidir."],
"Posterde omurilik soğanının altında konuşma ve karar verme yazmaktadır; bunlar beynin görevidir. Omurilik soğanı solunum, kalp atışı ve yutma gibi olayları denetler. Öteki üç kutudaki bilgiler doğrudur.","P44","Öğrenci hatalı kutuyu yalnız posterden bulur.")

GEM["P45"]=("One four-legged robot dog seen from the side, body casing transparent so the inside is visible. A round camera lens in the head; one yellow cable runs from the camera to a blue square computer box in the chest; from the box, four separate grey cables run, one to a small motor in each of the four legs. The cable going to the BACK RIGHT leg motor (nearest to the viewer) is clearly CUT in the middle, with two separated ends; a solid black STAR marker is beside the cut. The other cables are intact. The robot tries to walk, the affected leg drags behind. No text, no numbers, no logos.",[])
q("model_benzetme","görselli","KG12","zor","Robotik kulübünün robot köpeği aksamaya başlıyor. Kulüp üyeleri gövdeyi açınca yıldızla gösterilen yerde bir arıza buluyor. Robotun kamerası, bilgisayarı ve motorları sağlamdır.\n\n**Robottaki arıza, insanda en çok hangi duruma benzer?**",
["Bacağa giden bir sinirin zarar görmesine","Beynin karar verme bölümünün zarar görmesine","Gözden beyne giden sinirin zarar görmesine","Bacaktaki kasın yırtılıp kasılamamasına"],
[None,"Arızayı bilgisayarda sanır; karar veren mavi kutu sağlamdır.","Kameradan gelen kabloyu kopuk sanır; o kablo bütündür.","Arızayı motorda sanır; motor kasa benzer ve sağlamdır."],
"Robotta kamera göze, bilgisayar beyne, kablolar sinirlere, motorlar kaslara benzer. Yıldız, bilgisayardan arka bacağın motoruna giden kablonun koptuğu yerdedir. Karar verilir ama motora ulaşmaz; bu, bacağa giden sinirin zarar görmesine benzer.","P45","Öğrenci hangi kablonun nereye gittiğini ve koptuğunu yalnız görselden bulur.")

GEM["P46"]=("Three separate square cards lying in a row, each a drawing of the same woman with short hair at a breakfast table. Card A (left): she blows on her finger with a pained face, the tea glass standing untouched in front of her. Card B (middle): her fingertip just touches a steaming tulip-shaped tea glass, face calm. Card C (right): her hand has jumped back in the air with motion lines, the glass still on the table, her face surprised but NOT in pain yet. The order on the table is deliberately mixed. No text, no letters, no numbers.",["K","L","M"])
q("surec_siralama","görselli","KG17","kolay","Bir animasyon öğrencisi, sıcak çay bardağına dokunan bir kadını üç kartta çizmiş ama kartları karıştırmıştır. Animasyonda elin çekilmesi acının hissedilmesinden önce gösterilecektir.\n\n**Animasyonda kartlar hangi sırayla kullanılmalıdır?**",
["L - M - K","L - K - M","M - L - K","K - M - L"],
[None,"Acıyı elin çekilmesinden önceye koyar; refleks acı hissedilmeden gerçekleşir.","Eli bardağa dokunmadan önce çektirir; uyarı olmadan refleks oluşmaz.","Olayı sondan başa sıralar; acı dokunmadan önce hissedilemez."],
"L kartında parmak sıcak bardağa dokunmaktadır; uyarı budur. M kartında el aniden geri çekilmiştir; bu, omuriliğin yönettiği reflekstir. K kartında kadın acıyla parmağına üflemektedir; ileti beyne ulaşmış ve acı hissedilmiştir.","P46","Öğrenci hangi kartta hangi anın çizildiğini yalnız görselden anlar.")

@ciz_("P47",5.4,2.7)
def _(ax):
    alan(ax,12,6)
    for i,t in enumerate(["1\nHafıza","2\nDenge","3\nYutma","4\nKarar verme","5\nDiz refleksi","6\nSolunum","7\nKonuşma","8\nKas uyumu","9\nHapşırma"]):
        kut(ax,(i%3)*4,4-(i//3)*2,4,2,t,"#fafafa",10)
q("siniflama","görselli","KG8","kolay","“Boya ve Bul” oyununda dokuz kutu vardır. Oyuncular yalnız beynin yönettiği işlerin bulunduğu kutuları boyayınca gizli çizgi ortaya çıkıyor.\n\n**Oyunu doğru oynayan biri hangi kutuları boyar?**",
["1, 4 ve 7","2, 5 ve 8","3, 6 ve 9","1, 5 ve 9"],
[None,"Beyincik ve omuriliğin görevlerini beynin görevi sayar.","Omurilik soğanının denetlediği olayları beynin yönettiğini sanır.","Hafızayı doğru seçer ama refleks ve hapşırmayı da beyne bağlar."],
"Hafıza (1), karar verme (4) ve konuşma (7) beynin yönettiği işlerdir. Denge ve kas uyumu beyinciğin, diz refleksi omuriliğin görevidir. Yutma, solunum ve hapşırma ise omurilik soğanının denetimindedir.","P47","Öğrenci hangi görevin hangi kutuda olduğunu yalnız oyun kâğıdından okur.")

q("kanit_secme","bağlam","KG10","kolay","Sınıfça oynanan “Çürüt Bakalım” oyununda Ozan şu cümleyi söylüyor: “Vücudumuzdaki **bütün** hareketler, beynimiz karar verince olur.” Rakip takım bu cümleyi çürüten bir örnek bulmalıdır.\n\n**Rakip takım hangi örneği vermelidir?**".replace("**bütün**","bütün"),
["Çiviye basan birinin ayağını düşünmeden çekmesi","Sıkılan birinin pencereyi açmak için kalkması","Bir ressamın fırçasını kırmızı boyaya batırması","Acıkan birinin buzdolabının kapağını açması"],
[None,"Beynin karar verdiği bir hareketi örnek verir; pencereyi açmak istemli harekettir.","El becerisi isteyen hareketi istem dışı sanır; renk seçimi beynin kararıdır.","Açlığa bağlı davranışı refleks sanır; dolabı açmaya kişi karar verir."],
"Cümleyi çürütmek için beynin karar vermediği bir hareket gerekir. Çiviye basınca ayağın çekilmesi omuriliğin yönettiği bir reflekstir ve düşünülmeden olur. Öteki örneklerde kişi ne yapacağına karar vermektedir.")

@ciz_("P49",5.4,2.9)
def _(ax):
    x=[15,85,160]; y=[20,22,24]
    ax.plot(x,y,"--",c="#90a4ae"); ax.scatter(x,y,s=60,c="#6a1b9a",zorder=5)
    for a,b,t in zip(x,y,["Alın","El","Ayak"]): ax.text(a,b+.45,t,ha="center",fontsize=10,weight="bold")
    ax.set_xlim(0,180); ax.set_ylim(18,26); ax.set_xticks(range(0,181,20)); ax.set_yticks(range(18,27,2)); ax.grid(alpha=.35); sade(ax,"Dokunulan yerin beyne uzaklığı (cm)","Tepki süresi\n(saniyenin yüzde biri)",False)
q("veri_yorumlama","grafikli","KG3","orta","Gözleri kapalı bir gönüllünün alnına, eline ve ayağına hafifçe dokunuluyor. Gönüllü dokunmayı hissedince **her seferinde aynı sözü** söylüyor. Ölçümler noktalarla gösterilmiştir.\n\n**Noktaların dizilişi hangi açıklamayı destekler?**".replace("**her seferinde aynı sözü**","her seferinde aynı sözü"),
["İletinin beyne kadar izlediği yol uzadıkça tepki gecikmektedir.","Ayaktan gelen ileti beyne uğramadan ağza iletilmektedir.","Dokunulan yer beyne yaklaştıkça tepki gecikmektedir.","Üç yerden gelen iletiler beyne aynı anda ulaşmaktadır."],
[None,"Refleks yolunu düşünür; hissedip söz söylemek için iletinin beyne ulaşması gerekir.","Grafiği ters okur; en yakın yer olan alında tepki en kısa sürede gelmiştir.","Süreler arasındaki küçük farkı yok sayar; süreler 20, 22 ve 24'tür."],
"Alın beyne en yakındır ve tepki en kısa sürede gelmiştir; ayak en uzaktır ve tepki en geç gelmiştir. Uzaklık 15, 85, 160 cm olurken süre 20, 22, 24 olmuştur. Bu, iletinin sinirlerde yol aldığını ve yol uzadıkça sürenin arttığını düşündürür.","P49","Öğrenci uzaklık ile süre arasındaki ilişkiyi yalnız grafikteki noktalardan çıkarır.")

q("yapi_gorev","bağlam","KG15","zor","Gece susayan Selim'in günlüğünden:\n(I) Duyduğum sesin buzdolabından geldiğini anladım. (II) Karanlıkta sendelemeden mutfağa yürüdüm. (III) Ağzıma aldığım suyu yuttum. (IV) Yerdeki diken ayağıma batınca ayağım birden havaya kalktı.\n\n**Selim'in numaralı cümlelerinde öne çıkan yapılar sırasıyla hangileridir?**",
["Beyin, beyincik, omurilik soğanı, omurilik","Beyin, omurilik soğanı, beyincik, omurilik","Beyincik, beyin, omurilik, omurilik soğanı","Beyin, beyincik, omurilik, omurilik soğanı"],
[None,"Denge ile yutmanın merkezlerini yer değiştirir; sendelemeden yürümeyi beyincik sağlar.","Sesin tanınmasını beyinciğe verir; duyulan ses beyinde anlam kazanır.","Yutma ile refleksin merkezlerini karıştırır; yutmayı omurilik soğanı denetler."],
"I'de ses tanınmıştır; bu beynin görevidir. II'de sendelemeden yürünmüştür; dengeyi beyincik sağlar. III'te yutma vardır; omurilik soğanı denetler. IV'te ayak düşünülmeden kalkmıştır; bu refleksi omurilik yönetir.")
# ===================== OYSS =====================
cub("P51",["Sağ el","Sol el","Sağ ayak"],[24,28,33],"Tepki süresi\n(saniyenin yüzde biri)","#80cbc4",5.2,2.7,40)
oy("veri_yorumlama","orta","Oyun salonunda bir öğrenci, ışık yanınca önündeki tuşa basıyor. Tuşa önce sağ eliyle, sonra sol eliyle, sonra sağ ayağıyla basıyor. Her durumda on deneme yapılıp ortalama alınıyor.",[
("**Öğrencinin en kısa ve en uzun sürede tepki verdiği durumları grafikten belirleyiniz.**","En kısa süre sağ elde (24), en uzun süre sağ ayaktadır (33).",2,"Sağ el ve sağ ayak için birer puan verilir; yalnız “el hızlı” yazıp hangi el olduğunu belirtmeyen cevap 0 puandır."),
("**Işığın görülmesinden sağ elin tuşa basmasına kadar iletinin izlediği yolu sırasıyla yazınız.**","Göz ışığı algılar → sinirler iletiyi beyne taşır → beyin değerlendirip karar verir → karar omurilik ve sinirlerle kola/ele taşınır → el kasları kasılır ve tuşa basılır.",4,"Göz, beyin, omurilik/sinirler ve kas basamaklarının her biri doğru sıradaysa 1 puan; dört basamağı yazıp beyin ile omuriliğin yerini değiştiren cevap 2 puandır.")],"P51")

GEM["P52"]=("One wide bird's-eye illustrated map of a small toy town. In the centre a large cargo sorting centre building with an orange roof and people sorting boxes. From it ONE wide main road goes straight down the middle of the town. Many narrow streets branch from the main road to small houses on both sides. Small vans travel both ways: some carry boxes from houses toward the centre, others carry boxes from the centre to houses. One narrow street on the right is blocked by a fallen tree, and a van waits before it. No text, no numbers, no signs with writing.",[])
oy("model_benzetme","orta","Bir grup öğrenci, sinir sistemini kargo dağıtım ağıyla anlatan bir maket planlıyor. Ağda bütün paketler dağıtım merkezinde ayrılıyor, evlerden merkeze ve merkezden evlere araçlar gidiyor.",[
("**Dağıtım merkezinin, geniş ana yolun ve dar sokakların sinir sisteminde hangi yapılara benzediğini belirleyiniz.**","Dağıtım merkezi beyne, geniş ana yol omuriliğe, dar sokaklar çevresel sinirlere benzer.",3,"Beyin, omurilik ve çevresel sinirler eşleştirmelerinin her biri 1 puandır; ana yol ile dar sokakların ikisine de yalnız “sinir” yazan cevap bu iki eşleştirmeden toplam 1 puan alır."),
("**Devrilen ağacın kapattığı sokağın insanda hangi duruma benzediğini, sonucuyla birlikte açıklayınız.**","Kola ya da bacağa giden bir sinirin zarar görmesine benzer. O bölgeden beyne ileti gidemez ya da beyinden o bölgeye ulaşamaz; kişi orayı hissetmeyebilir veya hareket ettiremeyebilir. Beyin ve öteki sinirler çalışmaya devam eder.",3,"Sinirin zarar görmesi 1 puan, hissetme ya da hareket sonucunun yazılması 2 puandır; “beyin çalışmaz” sonucunu yazan cevap yalnız ilk puanı alır.")],"P52")

@ciz_("P53",5.8,3.0)
def _(ax):
    alan(ax,12,6.4); kut(ax,.05,.05,11.9,6.3,"","#fffde7"); ax.text(6,5.65,"Kaan'ın özeti",ha="center",fontsize=11,weight="bold",zorder=6)
    for i,t in enumerate(["1. Merkezî sinir sistemi beyin, beyincik, omurilik soğanı ve\n    omurilikten oluşur.","2. Beyincik, kalbin atışını ve solunumu denetler.","3. Omurilik, omurga tarafından korunur.","4. Refleksler, düşünülüp karar verildikten sonra yapılır."]): ax.text(.5,[4.5,3.35,2.3,1.2][i],t,fontsize=9.8,va="center",zorder=6)
oy("hata_bulma","kolay","Kaan, sınavdan önce sinir sistemi konusunu dört cümleyle özetliyor. Özetini sıra arkadaşına vererek hatalı cümleleri bulmasını istiyor.",[
("**Kaan'ın özetindeki iki hatalı cümlenin numarasını yazınız.**","2 ve 4 numaralı cümleler hatalıdır.",2,"Her doğru numara 1 puandır; doğru cümlelerden birini de hatalı gösteren cevaptan 1 puan düşülür."),
("**Bu iki cümleyi bilimsel olarak doğru biçimde yeniden yazınız.**","2: Kalbin atışını ve solunumu omurilik soğanı denetler (ya da: Beyincik dengeyi ve kasların uyumunu sağlar). 4: Refleksler düşünülmeden, istem dışı ve aniden yapılır.",4,"Her düzeltme 2 puandır. Cümleyi yalnız “denetlemez” ya da “yapılmaz” diye olumsuza çeviren ama doğru bilgiyi yazmayan düzeltme 1 puan alır.")],"P53")

oy("gorus_degerlendirme","zor","İki arkadaş nefes alma üzerine tartışıyor.\nDoruk: “Nefesimi isteyince tutabiliyorum. Demek ki nefes almayı yalnız beynim yönetiyor.”\nEylül: “Uyurken hiçbir şeye karar vermiyorum ama nefes alıyorum. Demek ki başka bir yapı da görev yapıyor.”",[
("**Eylül'ün sözünü ettiği yapının adını yazınız.**","Omurilik soğanı.",1,"Yalnız “omurilik” yazılırsa puan verilmez, çünkü ikisi farklı yapılardır; bu soruda kısmi puan yoktur."),
("**Doruk'un görüşünün yeterli olup olmadığını, Eylül'ün verdiği örneği kullanarak değerlendiriniz.**","Yeterli değildir. Beyin nefesi kısa süre tutmamızı sağlayabilir ama uykuda karar vermediğimiz hâlde nefes alırız. Solunumun kendiliğinden sürmesini omurilik soğanı sağlar; Doruk yalnız istemli kısmı görmüştür.",3,"“Yeterli değil” kararı 1 puan, uykuda nefesin sürdüğünün kanıt olarak kullanılması 1 puan, solunumun omurilik soğanıyla sürdüğünün belirtilmesi 1 puandır."),
("**Omurilik soğanının denetlediği, uykuda da süren başka bir olayı yazınız.**","Kalbin atması. (Uykuda tükürüğün yutulması da kabul edilir.)",1,"Hapşırma gibi uykuda süreklilik göstermeyen bir olay yazan cevap puan almaz; kısmi puan yoktur.")])

tab("P55",["Hasta","Yakınması","Doktorun gözlemi"],[["1. hasta","Eşyaların adını\nunutuyorum.","Düz çizgide yürüyor,\nayağını hissediyor."],["2. hasta","Bardağı alırken\nelim hedefi şaşırıyor.","Soruları doğru cevaplıyor,\nelini hissediyor."],["3. hasta","İki bacağımı da\nhissetmiyorum.","Kolları normal, soruları\ndoğru cevaplıyor."]],[1.2,2.3,2.7],5.8)
oy("yapi_gorev","orta","Bir sinir hastalıkları kliniğinde üç hastanın yakınmaları ve doktorun ilk gözlemleri kaydediliyor. Stajyer hekim, her hastada hangi yapının inceleneceğine karar verecektir.",[
("**Her hastada öncelikle incelenmesi gereken yapıyı belirleyiniz.**","1. hasta: beyin. 2. hasta: beyincik. 3. hasta: omurilik.",3,"Her hasta için doğru yapı 1 puandır; 3. hasta için “bacak sinirleri” yazan cevap, iki bacağın birlikte etkilendiğini belirtirse kabul edilir."),
("**2. hasta için yaptığınız seçimin nedenini, tablodaki iki bilgiyi kullanarak açıklayınız.**","Eli hedefi şaşırmaktadır; kasların uyumlu çalışması bozulmuştur ve bunu beyincik sağlar. Soruları doğru cevaplaması beynin düşünme görevinin, elini hissetmesi ise ileti yolunun çalıştığını gösterir.",3,"Hareketin uyumunun bozulmasını beyincikle ilişkilendirmek 2 puan, soruları cevaplama ya da elini hissetme bilgisini öteki yapıları elemek için kullanmak 1 puandır.")],"P55")

GEM["P56"]=("One scene in a classroom at a table. A girl standing on the left holds a long plain wooden ruler vertically by its upper end between two fingers (no marks or digits on it, just blank wood). A seated boy on the right has his forearm resting on the table edge, his open thumb and index finger placed around the LOWER end of the ruler without touching it, eyes on the ruler. Dotted outline of the same ruler slightly lower to suggest it will fall. A pair of headphones and a stopwatch-free empty table beside them. No text, no numbers.",[])
oy("deney_tasarimi","zor","Fen laboratuvarında öğrenciler düşen cetveli yakalayarak tepki süresini karşılaştırıyor. Cetvel ne kadar az düşerken yakalanırsa tepki o kadar hızlıdır. Öğrenciler “Kulaklıktan gelen müzik tepkiyi yavaşlatır mı?” sorusunu araştıracaktır.",[
("**Bu araştırma için bağımsız ve bağımlı değişkeni yazınız.**","Bağımsız değişken: müzik dinlenip dinlenmemesi. Bağımlı değişken: cetvelin yakalanana kadar düştüğü uzunluk (tepki hızı).",2,"Her değişken 1 puandır; iki değişkeni ters yazan cevap 0 puan, yalnız “cetvel” yazan cevap bağımlı değişken için puan almaz."),
("**Deneyin nasıl yapılacağını, sabit tutulacak iki koşulu da belirterek açıklayınız.**","Aynı öğrenci cetveli önce müziksiz, sonra müzik dinlerken yakalar. Her durumda en az üç-beş deneme yapılıp ortalamalar karşılaştırılır. Aynı kişi, aynı el, aynı cetvel, parmakların aynı yerde başlaması gibi koşullardan ikisi sabit tutulur.",4,"Müzikli ve müziksiz iki durumun karşılaştırılması 2 puan, sabit tutulan her uygun koşul 1 puandır; müziğin sesini ve kişiyi birlikte değiştiren plan ilk 2 puanı alamaz.")],"P56")

tab("P57",["İstenen hareket","Deneyen","İsteyince yapabilen"],[["Kolunu kaldırmak","24","24"],["Kalbini 5 saniye durdurmak","24","0"],["Bir cümle söylemek","24","24"],["Diz refleksini, çekiç vurulunca\nengellemek","24","1"]],[3.2,1.2,2],5.6)
oy("siniflama","kolay","6/B sınıfındaki 24 öğrenci, bazı hareketleri isteyerek yapıp yapamadığını deniyor. Öğretmen, kaç kişinin başardığını tabloya yazıyor.",[
("**Tablodaki dört hareketi istemli ve istemsiz olarak iki gruba ayırınız.**","İstemli: kolunu kaldırmak, bir cümle söylemek. İstemsiz: kalbin atışı, diz refleksi.",2,"Dört hareketin dördü doğruysa 2 puan, üçü doğruysa 1 puandır; tablodaki sayıları gruplamadan aktaran cevap puan almaz."),
("**Kalp atışını istediğimizde durduramamamızın yaşam için önemini açıklayınız.**","Kalp atışını omurilik soğanı kendiliğinden sürdürür. Bu sayede uyurken ya da başka bir işle uğraşırken kalp durmaz, kan vücutta dolaşmaya devam eder ve yaşam sürer.",3,"Kalp atışının omurilik soğanının denetiminde kendiliğinden sürdüğünü yazmak 2 puan, bunun uykuda ya da dalgınken yaşamı koruduğunu yazmak 1 puandır.")],"P57")

GEM["P58"]=("Two identical front-view grey human silhouettes side by side, no body details, only the nervous system drawn inside each: pink brain, thick cream cord down the middle of the back, thin yellow nerves to arms, trunk and legs. In the LEFT figure a red lightning-shaped damage mark is on the thick cord at WAIST level, below the arm nerves and above the leg nerves. In the RIGHT figure an identical red damage mark is on the thin nerve of ONE ARM only, near the elbow (the arm on the viewer's left). Nothing else differs. No text, no other marks.",["1. kişi","2. kişi"])
oy("karsilastirma","zor","İki kişi farklı kazalar geçirmiştir. Doktor, sinir sisteminde zarar gören yerleri kırmızı işaretle göstermiştir.",[
("**İki kişide duyma ve hareket güçlüğünün vücudun hangi bölümlerinde görülebileceğini karşılaştırınız.**".replace("duyma ve hareket","hissetme ve hareket"),"1. kişide omurilik bel hizasında zarar görmüştür; iki bacakta hissetme ve hareket güçlüğü görülebilir, kollar etkilenmez. 2. kişide yalnız bir kolun siniri zarar görmüştür; dirsekten aşağısı, yani önkol ve el etkilenebilir, bacaklar etkilenmez.",4,"1. kişide iki bacağın, 2. kişide tek kolun yazılması 2'şer puandır; 1. kişide yalnız bir bacak yazan cevap bu bölümden 1 puan alır."),
("**1. kişinin sevdiği bir filmi hatırlayıp hatırlayamayacağını gerekçesiyle belirleyiniz.**","Hatırlayabilir. Hatırlama beynin görevidir; işaret omuriliktedir, beyin zarar görmemiştir.",2,"Yalnız “hatırlar” yazan cevap 1 puan; hatırlamanın beyinde olduğunu ve beynin sağlam olduğunu ekleyen cevap 2 puandır.")],"P58")

oy("model_benzetme","orta","Okul gazetesindeki köşe yazısından: “Bir futbol takımında teknik direktör oyunu izler, karar verir. Yardımcısı kenardan oyunculara haber taşır. Oyuncular da sahada gördüklerini ona bildirir. Kimse görevini yapmazsa takım dağılır.” Yazar, okurlardan sinir sistemi için **yeni** bir benzetme bekliyor.".replace("**yeni**","yeni"),[
("**Yazıdaki teknik direktörün ve oyuncuların vücutta neye karşılık geldiğini belirleyiniz.**","Teknik direktör beyne; oyuncular hem kaslara (kararı uygular) hem duyu organlarına (bilgi bildirir) karşılık gelir.",2,"Beyin 1 puan, oyuncular için kas ya da duyu organlarından en az biri 1 puandır."),
("**Futbol takımından farklı bir benzetme tasarlayarak beyin, omurilik ve sinirlerin karşılıklarını gösteriniz.**","Örnek: Havalimanı. Kontrol kulesi beyin (karar verir), kuleden çıkan ana haberleşme hattı omurilik (iletileri taşır), hattan uçaklara ve piste giden bağlantılar sinirlerdir. Üç yapının görevi benzetmedeki parçanın işiyle uyumlu olmalıdır.",4,"Beyin, omurilik ve sinirler için uygun parça 1'er puan, en az bir parçanın neden seçildiğini göreviyle açıklamak 1 puandır; yazıdaki takımı ya da ders kitabındaki örneği adını değiştirerek yazan cevap en çok 2 puan alır.")])

GEM["P60"]=("A two-panel comic, panels side by side, same girl with a ponytail in a gym playing dodgeball. Panel 1: a soft red ball flies very close to her face; her eyes are squeezed shut and her head jerks back slightly, her arms still hanging down. Panel 2: she has her eyes open, is looking at another player across the court, and is throwing the ball with her right arm toward that player. Other player small in the background. No text, no speech bubbles, no numbers on shirts.",["1","2"])
oy("siniflama","orta","Yakan top oynayan Derin'in iki anı art arda çizilmiştir. Derin birinci anda ne yapacağını düşünmeye fırsat bulamamış, ikinci anda ise topu kime atacağını seçmiştir.",[
("**Derin'in iki hareketini refleks ve istemli hareket olarak sınıflandırınız.**","1'de gözlerini kapatması reflekstir. 2'de topu rakibine atması istemli harekettir.",2,"Her doğru sınıflandırma 1 puandır; hareketi adıyla yazmadan yalnız “1 refleks” diyen cevap da puanını alır."),
("**İki hareketin farkını, karar verme ve hız bakımından açıklayınız.**","Reflekste karar verilmez, hareket kendiliğinden ve çok kısa sürede olur. İstemli harekette beyin iletiyi değerlendirip karar verir; bu yüzden hareket daha uzun sürer.",4,"Karar verme farkı 2 puan, hız farkı 2 puandır; yalnız bir hareketi anlatıp ötekiyle karşılaştırmayan cevap her ölçütten 1 puan alır.")],"P60")

@ciz_("P61",5.8,2.3)
def _(ax):
    alan(ax,12,4.6)
    for i,t in enumerate(["Burun, yanık\nkokusunu algılar.","1","Beyin “Yemek\nyanıyor!” diye\nyorumlar.","2","El, ocağı\nkapatır."]):
        b=t in "12"; x=[0,3.35,4.7,8.05,9.4][i]; kut(ax,x,1.2,1.1 if b else 2.6,2.4,t,"#fff176" if b else "#e8eaf6",12 if b else 9.5,b)
        if i: okk(ax,([0,2.55,4.4,7.25,9.1][i],2.4),(x+.05,2.4))
oy("surec_siralama","orta","Hafta sonu yemek pişiren Tolga başka odadayken yanık kokusu alıyor, mutfağa koşup ocağı kapatıyor. Olay bir akış şemasına çevrilmiş, iki basamak boş bırakılmıştır.",[
("**1 ve 2 numaralı basamaklara gelecek olayları birer cümleyle yazınız.**","1: Sinirler, burundan gelen iletiyi beyne taşır. 2: Beynin kararı omurilik ve sinirlerle kol (el) kaslarına taşınır.",4,"Her basamak 2 puandır; yalnız “sinirler” yazıp iletinin yönünü belirtmeyen basamak 1 puan alır."),
("**Burnu tıkalı olduğu için koku alamasaydı bu akışın nerede kesileceğini gerekçesiyle belirleyiniz.**","İlk basamakta kesilirdi. Duyu organı uyarıyı alamadığı için beyne ileti gitmez; beyin yorum yapamaz ve ocağı kapatma kararı oluşmaz.",2,"İlk basamağın belirlenmesi 1 puan, uyarı alınmayınca beyne ileti gitmeyeceğinin yazılması 1 puandır.")],"P61")

GEM["P62"]=("A simple student-made model standing on a white desk. A large plain polystyrene foam ball on a small wooden stick stands for the head, with one round pink sponge glued on top as the brain. From the pink sponge, four long blue wool threads go DIRECTLY to four separate paper cut-outs lying around: two paper hands and two paper feet. There is NO cord in the middle, NO backbone, NO second smaller part under or behind the pink sponge. Nothing else on the desk. No text.",[])
oy("model_tasarimi","zor","Bilim şenliği için sinir sistemi modeli hazırlayan Alya, beyni pembe süngerle, sinirleri mavi yün iplerle gösteriyor. Jüri, “Merkezî sinir sisteminin bütün yapıları modelde yok.” diyor.",[
("**Alya'nın modelinde bulunmayan iki merkezî sinir sistemi yapısını yazınız.**","Beyincik, omurilik soğanı ve omurilikten herhangi ikisi.",2,"Her doğru yapı 1 puandır; “kafatası” ya da “kemik” gibi koruyucu yapılar merkezî sinir sistemi yapısı sayılmaz."),
("**Bu iki yapıyı modele ekleyecek bir çözümü, her yapının malzemesini ve yerini belirterek tasarlayınız.**","Örnek: Omurilik için kalın bir halat pembe süngerin altından aşağı doğru uzatılır; mavi ipler bu halattan ayrılır. Beyincik için küçük turuncu bir ponpon, süngerin arka altına yapıştırılır. (Omurilik soğanı: beyni omuriliğe bağlayan kısa bir boru.)",4,"Her yapı için uygun malzeme 1 puan, doğru yer 1 puandır; omuriliği ekleyip ipleri yine doğrudan süngere bağlı bırakan tasarım omuriliğin yeri için puan alamaz.")],"P62")

oy("iddia_sinama","orta","Bir öğrenci sınıf panosuna şu notu asıyor: “Beyincik, beyinden çok küçüktür. Bu yüzden zarar görse bile günlük yaşamımız değişmez.”",[
("**Bu iddianın doğru olup olmadığını, günlük yaşamdan bir örnekle değerlendiriniz.**","Doğru değildir. Yapının küçük olması görevinin önemsiz olduğunu göstermez. Beyincik zarar görürse kişi yürürken dengesini koruyamayabilir, bisiklete binemeyebilir ya da bardağı ağzına düzgün götüremeyebilir.",3,"“Doğru değildir” kararı 1 puan, beyinciğin denge ya da kas uyumu göreviyle ilişkili örnek 2 puandır; unutkanlık gibi beyinle ilgili örnek veren cevap yalnız ilk puanı alır."),
("**İddiayı bilimsel olarak doğru bir cümleye dönüştürünüz.**","Örnek: Beyincik beyinden küçüktür ama dengeyi ve kasların uyumunu sağladığı için zarar görmesi günlük yaşamı etkiler.",2,"Beyinciğin görevini içeren düzeltme 2 puan, yalnız “yaşamımız değişir” diyen ve görevi belirtmeyen düzeltme 1 puandır.")])

@ciz_("P64",5.4,2.9)
def _(ax):
    x=[0,1,2,3,4]; ax.plot(x,[12,18,23,27,30],"-o",c="#1565c0",label="Denge çalışması yapan grup"); ax.plot(x,[12,12,13,12,13],"--s",c="#6d4c41",label="Çalışma yapmayan grup")
    for a,b in zip(x,[12,18,23,27,30]): a and ax.text(a,b+1.3,b,ha="center",fontsize=9)
    for a,b in zip(x,[12,12,13,12,13]): ax.text(a,b-3.3,b,ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_ylim(0,42); sade(ax,"Geçen süre (hafta)","Dengede kalma (saniye)"); ax.legend(fontsize=9,frameon=False,loc="upper left")
oy("veri_yorumlama","orta","Halk oyunları ekibi iki gruba ayrılıyor. Bir grup her gün 10 dakika tek ayak üzerinde durma çalışması yapıyor, öteki grup yapmıyor. Her hafta dengede kalma süreleri ölçülüyor.",[
("**Dört haftada iki gruptaki değişimi, grafikteki verileri kullanarak karşılaştırınız.**","Çalışma yapan grubun süresi 12 saniyeden 30 saniyeye çıkmış, 18 saniye artmıştır. Çalışma yapmayan grubun süresi 12-13 saniye dolayında kalmış, hemen hemen değişmemiştir.",2,"Her grubun değişimini sayıyla yazmak 1 puandır; “biri arttı” deyip hiç veri kullanmayan cevap toplam 1 puan alır."),
("**Çalışan grubun gelişmesinde görev alan sinir sistemi yapısını yazarak bu yapının görevini açıklayınız.**","Beyincik. Dengeyi sağlar; kol, bacak ve gövde kaslarının uyumlu çalışmasını düzenler. Çalışma yapıldıkça bu uyum gelişmiştir.",3,"Yapının adı 1 puan, denge görevi 1 puan, kasların uyumlu çalışması 1 puandır; yalnız “beyin” yazan cevap ad puanını alamaz.")],"P64")

GEM["P65"]=("Two identical clear plastic jars with screw lids side by side on a table, seen from the front. Left jar: a raw white egg lies at the bottom, the jar is otherwise EMPTY (air). Right jar: an identical egg is surrounded by clear light-blue water that fills the jar completely. Curved motion arrows on both sides of each jar show that both are being shaken equally. In the left jar the egg shell is cracked with a visible crack and some yolk leaking; in the right jar the egg is whole. No text, no hands, no numbers.",["1. kap","2. kap"])
oy("deney_tasarimi","zor","Öğrenciler, beynin başımızın içinde nasıl korunduğunu yumurta modeliyle inceliyor. İki kap eşit sayıda ve eşit sertlikte sallanıyor. Modelde yumurta beyni, kap ise başın bir parçasını gösteriyor.",[
("**Modeldeki kabın hangi yapıyı gösterdiğini yazınız.**","Kafatasını gösterir.",1,"“Baş” ya da “kemik” yazan cevap, kafatasını belirtmediği için puan almaz; kısmi puan yoktur."),
("**İki kaptaki sonucu karşılaştırarak suyun işlevini açıklayınız.**","Su bulunmayan 1. kapta yumurta kaba çarpıp çatlamış, suyla dolu 2. kapta sağlam kalmıştır. Su sarsıntının etkisini azaltır; beynin çevresindeki sıvı da beyni benzer biçimde korur.",2,"İki kabın sonucunu karşılaştırmak 1 puan, suyun sarsıntıyı azalttığını yazmak 1 puandır."),
("**Omuriliğin nasıl korunduğunu gösteren bir model tasarlayarak kullanacağınız iki malzemeyi belirtiniz.**","Örnek: Yumuşak bir ip ya da jöleli şeker (omurilik), art arda dizilmiş makaraların veya kalın halkaların (omurga) içinden geçirilir. Dışarıdan bastırılınca ipin ezilmediği gösterilir.",3,"Omuriliği gösteren malzeme 1 puan, omurgayı gösteren sert malzeme 1 puan, omuriliğin omurganın içinde yer alması 1 puandır.")],"P65")
