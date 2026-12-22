KOD="F.8.2.5.2"; AD="Biyoteknolojik uygulamalar kapsamında oluşturulan ikilemlerle bu uygulamaların insanlık için yararlı ve zararlı yönlerini tartışır."
from ciz import *
# ---- bu kazanıma özgü çizim yardımcıları (kart, tablo, akış, D-Y ağacı, Venn, grafikler, baz dizisi)
import textwrap, matplotlib.patches as mp, matplotlib.ticker as _mt, re as _re
def _w(t,n): return "\n".join(textwrap.fill(p,n,break_long_words=False) if p else "" for p in str(t).split("\n"))
def vir(c):
    fn,gen=c
    def f(ax):
        fn(ax); ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        for t in ax.texts:
            if _re.fullmatch(r"-?\d+\.\d+",t.get_text()): t.set_text(t.get_text().replace(".",","))
    return (f,gen)
def tab(baslik,satir,gen=None,w=None,fs=9,vurgu=None):
    """Tablo: hücre metinleri w (sütun başına karakter) ile sarılır; satır yükseklikleri satır sayısına göre ayarlanır."""
    n=len(baslik); w=w or [max(8,min(28,max(len(str(r[j])) for r in [baslik]+satir))) for j in range(n)]
    B=[_w(b,w[j]) for j,b in enumerate(baslik)]; S=[[_w(c,w[j]) for j,c in enumerate(r)] for r in satir]
    sat=[max(x.count("\n")+1 for x in r) for r in [B]+S]
    H=sum(.26*k+.1 for k in sat)+.15; Wd=sum(.085*x+.25 for x in w)
    gen=gen or (min(6,Wd),H)
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=S,colLabels=B,loc="center",cellLoc="center",colWidths=[x/sum(w) for x in w])
        t.auto_set_font_size(False); t.set_fontsize(fs)
        tot=sum(.26*k+.1 for k in sat)
        for (i,j),c in t.get_celld().items():
            c.set_height((.26*sat[i]+.1)/tot*.98)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
            if vurgu and (i,j) in vurgu: c.set_facecolor("#fff3c4")
    return (f,gen)
def kartlar(liste,ncol=3,w=24,renk="#e3f2fd",ec="#1565c0",fs=9,baslik="",kw=None):
    """liste: (etiket, metin). Numaralı/harfli kartlar ızgarası."""
    n=len(liste); nr=(n+ncol-1)//ncol; kw=kw or min(1.95,5.9/ncol-.12)
    T=[_w(m,w) for _,m in liste]; L=[t.count("\n")+1 for t in T]
    kh=max(L)*.19+.42
    W=ncol*(kw+.12); H=nr*(kh+.14)+(.35 if baslik else .05)
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
        if baslik: ax.text(W/2,H-.17,baslik,ha="center",va="center",fontsize=fs+.5,weight="bold")
        for i,((et,_),t) in enumerate(zip(liste,T)):
            r,c=divmod(i,ncol); x=c*(kw+.12)+.06; y=H-(.35 if baslik else .05)-(r+1)*(kh+.14)+.07
            ax.add_patch(mp.FancyBboxPatch((x,y),kw,kh,boxstyle="round,pad=0,rounding_size=.08",fc=renk,ec=ec,lw=1.2))
            ax.text(x+.1,y+kh-.15,et,ha="left",va="center",fontsize=fs+.5,weight="bold",color=ec)
            ax.text(x+kw/2,y+(kh-.25)/2,t,ha="center",va="center",fontsize=fs)
    return (f,(W,H))
def akis(adim,w=16,renk="#e3f2fd",ec="#1565c0",fs=9,ok_et=None):
    """Yatay akış (en çok 4 adım) ya da 5+ adımda dikey akış."""
    n=len(adim); T=[_w(a,w) for a in adim]; L=max(t.count("\n")+1 for t in T)
    if n<=4 and w<=20:
        bw=min(1.3,(5.9-.38*(n-1))/n); bh=L*.19+.3; W=n*bw+(n-1)*.38; H=bh+.5
        def f(ax):
            ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
            for i,t in enumerate(T):
                x=i*(bw+.38); ax.add_patch(mp.FancyBboxPatch((x,.25),bw,bh,boxstyle="round,pad=0,rounding_size=.07",fc=renk,ec=ec,lw=1.2))
                ax.text(x+bw/2,.25+bh/2,t,ha="center",va="center",fontsize=fs)
                if i<n-1:
                    ax.annotate("",(x+bw+.36,.25+bh/2),(x+bw+.02,.25+bh/2),arrowprops=dict(arrowstyle="-|>",lw=1.4,color="#444"))
                    if ok_et: ax.text(x+bw+.19,.25+bh/2+.17,ok_et[i],ha="center",fontsize=8.5,weight="bold")
        return (f,(W,H))
    bw=4.2; bh=L*.19+.22; H=n*bh+(n-1)*.3+.1; W=bw+.2
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
        for i,t in enumerate(T):
            y=H-.05-(i+1)*bh-i*.3; ax.add_patch(mp.FancyBboxPatch((.1,y),bw,bh,boxstyle="round,pad=0,rounding_size=.07",fc=renk,ec=ec,lw=1.2))
            ax.text(.1+bw/2,y+bh/2,t,ha="center",va="center",fontsize=fs)
            if i<n-1: ax.annotate("",(.1+bw/2,y-.28),(.1+bw/2,y-.02),arrowprops=dict(arrowstyle="-|>",lw=1.4,color="#444"))
    return (f,(W,H))
def agac(ifade,w=19):
    """Tanılayıcı dallanmış ağaç: 7 ifade (1 + 2 + 4), D/Y dalları, 8 çıkış."""
    def f(ax):
        ax.set_xlim(0,6.0); ax.set_ylim(.1,8.0); ax.axis("off")
        X=[.85,2.75,4.65]; ys=[[4],[6,2],[7,5,3,1]]; k=0; bw=1.6
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                ax.text(X[lv],y,_w(ifade[k],w),ha="center",va="center",fontsize=9,bbox=dict(boxstyle="round,pad=.3",fc="#e3f2fd",ec="#1565c0")); k+=1
                hed=[(X[lv+1]-bw/2-.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(5.62,y+.45),(5.62,y-.45)]
                for nn,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+bw/2+.02,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.22 if et=="D" else -.22),et,ha="center",va="center",fontsize=9,weight="bold",color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.2,ty,str(2*j+nn+1),ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
        ax.text(5.8,7.85,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6.0,5.6))
def venn(sol,orta,sag,b1,b2,w=16):
    def f(ax):
        ax.set_xlim(-3.6,3.6); ax.set_ylim(-2.3,2.6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-1.0,0),2.05,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((1.0,0),2.05,fc="#f8bbd0",ec="#ad1457",alpha=.55,lw=1.5))
        ax.text(-1.6,2.3,b1,ha="center",fontsize=10,weight="bold"); ax.text(1.6,2.3,b2,ha="center",fontsize=10,weight="bold")
        for xs,L,ww in ((-2.0,sol,w),(0,orta,11),(2.0,sag,w)):
            y=.95
            for t in L:
                tt=_w(t,ww if xs else 14); ax.text(xs,y,tt,ha="center",va="top",fontsize=9); y-=.32*(tt.count("\n")+1)+.25
    return (f,(5.8,4.0))
def cizgi2(x,ys,etik,xl,yl,stil=("-o","-s","-^","-D"),ylim=None,gen=(5.2,3),xt=None,leg="best"):
    def f(ax):
        for y,e,s_ in zip(ys,etik,stil): ax.plot(x,y,s_,label=e)
        ax.set_xticks(xt if xt is not None else x); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.35)
        if ylim: ax.set_ylim(*ylim)
        if len(ys)>1: ax.legend(fontsize=9,loc=leg)
        ax.spines[["top","right"]].set_visible(False)
    return vir((f,gen))
def cubuk2(gruplar,seriler,etik,yl,renk=("#4a90d9","#f39c4a","#6abf69","#b07cc6"),ylim=None,gen=(5.4,3),deger=True,xl=None,leg="best"):
    def f(ax):
        n=len(seriler); bw=.8/n; X=np.arange(len(gruplar))
        for i,(s,e) in enumerate(zip(seriler,etik)):
            xs=X-.4+bw*(i+.5); ax.bar(xs,s,bw,label=e,color=renk[i],ec="#333")
            if deger:
                for a,b in zip(xs,s): ax.text(a,b+(ylim[1] if ylim else max(max(z) for z in seriler))*.015,f"{b:g}",ha="center",va="bottom",fontsize=8.5)
        ax.set_xticks(X); ax.set_xticklabels(gruplar,fontsize=9); ax.set_ylabel(yl)
        if xl: ax.set_xlabel(xl)
        if ylim: ax.set_ylim(*ylim)
        if n>1 or etik[0]: ax.legend(fontsize=9,loc=leg)
        ax.spines[["top","right"]].set_visible(False)
    return vir((f,gen))
BZ={"A":"#ef9a9a","T":"#90caf9","G":"#a5d6a7","C":"#ffe082","-":"#eeeeee"}
def dizi(satirlar,vurgu=(),baslik=""):
    """satirlar: (ad, 'ATGC...'); vurgu: (satır, sütun) kalın kırmızı çerçeve."""
    n=max(len(s) for _,s in satirlar); kb=.27
    W=1.05+n*kb+.1; H=len(satirlar)*.55+(.35 if baslik else .1)
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
        if baslik: ax.text(W/2,H-.17,baslik,ha="center",va="center",fontsize=9.5,weight="bold")
        for r,(ad,s) in enumerate(satirlar):
            y=H-(.35 if baslik else .1)-(r+1)*.55+.12
            ax.text(.98,y+kb/2,ad,ha="right",va="center",fontsize=9,weight="bold")
            for c,b in enumerate(s):
                x=1.05+c*kb; v=(r,c) in vurgu
                ax.add_patch(mp.Rectangle((x,y),kb-.03,kb,fc=BZ.get(b,"#fff"),ec="#c62828" if v else "#555",lw=2.2 if v else .8))
                ax.text(x+kb/2-.015,y+kb/2,b if b!="-" else "",ha="center",va="center",fontsize=9,weight="bold")
    return (f,(min(6,W),H))
def diyalog(liste,w=46,fs=9):
    """liste: (ad, söz). Konuşma balonları."""
    T=[_w(s,w) for _,s in liste]; hs=[t.count("\n")*.19+.42 for t in T]; H=sum(hs)+.12*len(T)+.05; W=5.9
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off"); y=H-.05
        for (ad,_),t,h in zip(liste,T,hs):
            y-=h; ax.add_patch(mp.Circle((.42,y+h/2),.3,fc="#fff3e0",ec="#e65100",lw=1.2))
            ax.text(.42,y+h/2,ad[:2] if len(ad)>6 else ad,ha="center",va="center",fontsize=8.5,weight="bold")
            ax.add_patch(mp.FancyBboxPatch((.9,y),W-1.0,h,boxstyle="round,pad=0,rounding_size=.1",fc="#f5f5f5",ec="#777",lw=1))
            ax.text(1.0,y+h/2,t,ha="left",va="center",fontsize=fs); y-=.12
    return (f,(W,H))
def dy_tablo(ifade,cevap=None,baslik=("No","İfade","D / Y")):
    sat=[[str(i+1),s,(cevap[i] if cevap else "")] for i,s in enumerate(ifade)]
    return tab(list(baslik),sat,w=[3,52,6])
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
CIZ["P01"]=kartlar([("1","Böceklere dayanıklı bitkilerde daha az tarım ilacı kullanılır."),("2","Aktarılan gen, polenle yabani akraba bitkilere geçebilir."),
                    ("3","A vitamini öncülü üreten pirinç, vitamin eksikliğini azaltabilir."),("4","Tek bir çeşidin geniş alanlara ekilmesi yerel çeşitleri azaltabilir."),
                    ("5","Kuraklığa dayanıklı bitkiler daha az suyla yetişebilir."),("6","Bitkide üretilen yeni bir protein bazı kişilerde alerjiye yol açabilir.")],ncol=3,w=22)
q("siniflandirma","görselli","kolay",
"Okulun fen kulübü, gen aktarılmış bitkilerle ilgili bir sergi panosu hazırlıyor. Öğrenciler altı bilgi kartını önce \"Yararlar\" ve \"Olası zararlar\" başlıkları altında gruplayacak, sonra panoya asacaktır.\n\n**Hangi kartlar \"Olası zararlar\" başlığı altına yerleştirilmelidir?**",
["2, 4 ve 6","1, 2 ve 4","2, 3 ve 6","4, 5 ve 6"],
[None,"1. kartta ilaç kullanımının azalması anlatılmaktadır; bu, çevre için bir yarardır.",
 "3. kartta vitamin eksikliğinin azalması anlatılmaktadır; bu, sağlık için bir yarardır.",
 "5. kartta bitkinin az suyla yetişmesi anlatılmaktadır; bu, kurak bölgeler için bir yarardır."],
"1, 3 ve 5. kartlar ilaç kullanımının azalması, vitamin eksikliğiyle mücadele ve su tasarrufu gibi yararları anlatır. 2. kart genin yabani bitkilere yayılma olasılığını, 4. kart yerel çeşitlerin azalarak biyolojik çeşitliliğin düşmesini, 6. kart alerji olasılığını anlatır. Bu nedenle 2, 4 ve 6. kartlar \"Olası zararlar\" başlığı altına yerleştirilmelidir.","P01")
# 2
GEM["P02"]=("""Wide landscape photograph-style illustration of a rural field edge in spring. Left two thirds: a large uniform field of flowering canola (oilseed rape) plants with bright yellow flowers, all the same height. Right third, separated only by a narrow dirt path: a strip of wild weedy mustard plants (wild relatives of canola) with smaller, scattered yellow flowers, growing unevenly. Several honeybees fly between the canola flowers and the wild plants; a few bees are shown close-up with yellow pollen on their legs. A light wind is suggested by bending grass. No people, no text, no numbers, no arrows.""",["Gen aktarılmış kolza","Yabani akraba otlar"])
q("neden_sonuc","görselli","orta",
"Trakya'daki bir tarlaya, yabani otları öldüren bir ilaçtan etkilenmeyecek şekilde gen aktarılmış kolza ekilmiştir. Böylece çiftçi ilaç attığında yalnız yabani otlar ölecektir. Tarlanın hemen yanında kolzanın yabani akrabası olan otlar yetişmektedir.\n\n**Fotoğraftaki durum, tarım uzmanlarının hangi kaygısının nedenini açıklar?**",
["Aktarılan gen, polenle yabani akraba otlara geçerse bu otlar da ilaçtan etkilenmeyebilir.",
 "Arılar kolza poleniyle beslendiği için arılar da ilaca dayanıklı hâle gelebilir.",
 "Yabani otlar, kolzaya değdiklerinde onun genlerini yapraklarıyla alabilir.",
 "Gen aktarılmış kolza, yanındaki yabani otları zehirleyerek kurutabilir."],
[None,"Arıların besinle aldığı DNA sindirilir; arıların genleri değişmez. Polen yalnız akraba bitkileri dölleyebilir.",
 "Bitkiler arasında gen aktarımı dokunmayla değil, polenin akraba bitkinin çiçeğini döllemesiyle olur.",
 "Aktarılan gen kolzayı ilaçtan korur; yanındaki otları zehirleyen bir madde ürettirmez."],
"Fotoğrafta arıların kolza çiçekleri ile hemen yandaki yabani akraba otlar arasında dolaştığı görülmektedir. Arılar ve rüzgâr kolza polenini akraba otlara taşırsa aktarılan gen bu otların yavrularına geçebilir. Bu durumda yabani otlar da ilaçtan etkilenmez ve onlarla mücadele zorlaşır; bu, gen aktarımının olası zararlarından biridir.","P02")
# 3
CIZ["P03"]=cubuk2(["2018","2019","2020"],[[12,11,12],[4,4,5]],["Normal pamuk tarlaları","Gen aktarılmış pamuk tarlaları"],"Böcek ilacı kullanımı (kg/hektar)",ylim=(0,20),gen=(5.4,3),xl="Yıl",leg="upper center")
q("veri_yorumlama","grafikli","kolay",
"Çukurova'da pamuk üreten bir kooperatif, üyelerinin bir kısmının pamuk kurduna karşı koruyucu gen aktarılmış pamuk, bir kısmının normal pamuk ektiği tarlalarda kullanılan böcek ilacı miktarını üç yıl boyunca kaydetmiştir (temsilî veriler).\n\n**Grafiğe göre aşağıdaki yargılardan hangisine ulaşılabilir?**",
["Gen aktarılmış pamuk tarlalarında üç yılda da normal pamuğa göre daha az böcek ilacı kullanılmıştır.",
 "Gen aktarılmış pamuk tarlalarında hiç böcek ilacı kullanılmamıştır.",
 "Gen aktarılmış pamuğun insan sağlığına hiçbir zararı olmadığı kanıtlanmıştır.",
 "Normal pamuk tarlalarında böcek ilacı kullanımı her yıl düzenli olarak artmıştır."],
[None,"Grafikte gen aktarılmış pamuk tarlalarında her yıl 4-5 kg/hektar ilaç kullanıldığı görülmektedir; kullanım sıfır değildir.",
 "Grafikte yalnız ilaç kullanımı ölçülmüştür; sağlık etkisiyle ilgili bir veri yoktur.",
 "Normal pamukta kullanım 12, 11 ve 12 kg/hektardır; düzenli bir artış yoktur."],
"Grafikte normal pamuk tarlalarında her yıl yaklaşık 11-12 kg/hektar, gen aktarılmış pamuk tarlalarında ise 4-5 kg/hektar böcek ilacı kullanıldığı görülmektedir. İlaç kullanımının azalması toprağa, suya ve yararlı böceklere ulaşan ilacı azalttığı için bir yarar olarak değerlendirilir. Ancak grafik, ürünün sağlık üzerindeki etkisi hakkında bilgi vermez.","P03")
# 4
CIZ["P04"]=diyalog([("Ece","Klonlama tamamen zararlıdır; hangi amaçla olursa olsun hiç yapılmamalıdır."),
                    ("Kaan","Klonlamayla nesli tükenmekte olan bir türün birey sayısı artırılabilir; ancak klonlar genetik olarak aynı olduğundan bir hastalık hepsini birden etkileyebilir."),
                    ("Zeynep","Klonlama, kopyalanan hayvanı her zaman daha güçlü ve daha akıllı yapar.")])
q("gorus_degerlendirme","görselli","orta",
"Sosyal bilgiler ve fen öğretmenlerinin ortak düzenlediği bir tartışma saatinde \"Hayvan klonlama yapılmalı mı?\" sorusu konuşuluyor. Öğretmenler, bir ikilemi tartışırken uygulamanın hem yararlı hem de olası zararlı yönlerinin gerekçeleriyle birlikte ele alınması gerektiğini hatırlatıyor.\n\n**Konuşma balonlarındaki görüşlerden hangisi öğretmenlerin hatırlattığı ölçüte uygundur?**",
["Yalnız Kaan'ın görüşü","Yalnız Ece'nin görüşü","Kaan ve Zeynep'in görüşleri","Ece ve Kaan'ın görüşleri"],
[None,"Ece yalnız olumsuz bir yargı bildirmiş, bir yarar ya da gerekçe belirtmemiştir.",
 "Zeynep'in görüşü bilimsel olarak yanlıştır; klon, kopyalandığı hayvanın genetik olarak aynısıdır, daha güçlü ya da akıllı olmaz.",
 "Ece'nin görüşü tek yönlüdür; yarar ve zararı birlikte ele almamıştır."],
"Kaan, klonlamanın bir yararını (nesli tükenmekte olan türlerin birey sayısının artırılması) ve bir olası zararını (genetik çeşitlilik olmadığı için bir hastalığın bütün klonları etkileyebilmesi) gerekçeleriyle belirtmiştir. Ece yalnız olumsuz bir yargı bildirmiştir. Zeynep'in görüşü ise bilimsel bir yanılgı içerir; klon, kopyalandığı hayvandan üstün değil, genetik olarak onun aynısıdır.","P04")
# 5
q("karar_tasarim","uzun şıklı","kolay",
"Bir ülkede yapılan ankette tüketicilerin büyük çoğunluğu, satın aldıkları gıdanın gen aktarılmış bir bileşen içerip içermediğini bilmek istediğini söylemiştir. Ülkenin gıda kurumu, bu isteği karşılayacak bir düzenleme yapmak istiyor.\n\n**Tüketicilerin bilgi sahibi olarak seçim yapabilmesi için en uygun düzenleme hangisidir?**",
["Gen aktarılmış bileşen içeren ürünlerin ambalajında bu durumun açıkça yazılması",
 "Gen aktarılmış bileşen içeren ürünlerin fiyatının yasal olarak düşürülmesi",
 "Gen aktarılmış ürünlerin yalnız büyük marketlerde satılmasına izin verilmesi",
 "Bütün gıdaların ambalajına \"sağlığa zararsızdır\" yazısı eklenmesi"],
[None,"Fiyatın düşürülmesi tüketiciye ürünün içeriği hakkında bilgi vermez.",
 "Satış yerinin sınırlanması, tüketicinin hangi ürünün gen aktarılmış bileşen içerdiğini öğrenmesini sağlamaz.",
 "Bütün ürünlere aynı yazının eklenmesi ürünleri birbirinden ayırt etmeyi sağlamaz."],
"Tüketicinin isteği, ürünün içeriği hakkında bilgi sahibi olmaktır. Ambalaj üzerindeki açık bir etiket, tüketicinin gen aktarılmış bileşen içeren ürünü tanıyıp kendi kararını vermesini sağlar. Bu tür etiketleme, biyoteknoloji ürünleriyle ilgili tartışmalarda tüketicinin bilgi edinme ve seçim yapma hakkını korumak için kullanılır.")
# 6
CIZ["P06"]=tab(["Özellik","Domuz pankreasından elde edilen insülin","Gen aktarılmış bakterilerle üretilen insülin"],
   [["Yapısı","İnsan insülininden biraz farklı","İnsan insülininin aynısı"],["Bazı hastalarda alerjik tepki","Görülebilir","Çok daha az görülür"],
    ["Üretim için hayvan kullanımı","Gerekir","Gerekmez"],["Üretilebilecek miktar","Kesilen hayvan sayısıyla sınırlı","Bakteriler hızla çoğaldığı için çok fazla"]],w=[16,20,22])
q("karsilastirma","tablolu","kolay",
"Diyabet hastalarının kullandığı insülin 1980'lere kadar büyük ölçüde domuzların pankreasından elde ediliyordu. Günümüzde ise çoğunlukla insan insülin geni aktarılmış bakterilerle üretilmektedir. İki yöntem tabloda karşılaştırılmıştır.\n\n**Tablodaki bilgilere göre bakterilerle üretimin yararları için hangisi <u>söylenemez</u>?**",
["Bakterilerle üretilen insülin hastalarda hiçbir yan etki oluşturmaz.",
 "Bakterilerle üretilen insülin, insan insülininin aynısıdır.",
 "Bakterilerle üretimde insülin elde etmek için hayvan kullanılmaz.",
 "Bakterilerle çok daha fazla miktarda insülin üretilebilir."],
[None,"Tabloda bakterilerle üretilen insülinin yapısının insan insülininin aynısı olduğu yazmaktadır.",
 "Tabloda bakterilerle üretimde hayvan kullanımının gerekmediği yazmaktadır.",
 "Tabloda bakterilerin hızla çoğaldığı ve çok fazla insülin üretilebildiği yazmaktadır."],
"Tabloya göre bakterilerle üretilen insülin insan insülininin aynısıdır, hayvan kullanımı gerektirmez ve çok daha fazla miktarda üretilebilir. Alerjik tepkiler için ise \"çok daha az görülür\" denmiştir; bu, hiç görülmediği anlamına gelmez. Tabloda yan etkilerin tamamen ortadan kalktığını gösteren bir bilgi olmadığı için \"hiçbir yan etki oluşturmaz\" yargısına ulaşılamaz.","P06")
# 7
CIZ["P07"]=tab(["Uygulama","Yararı","Olası zararı"],
   [["Böceklere dayanıklı mısır","Daha az böcek ilacı kullanılır.","Zamanla mısırdan etkilenmeyen böcekler çoğalabilir."],
    ["Değerli bir ineğin klonlanması","Yüksek süt verimli inek kopyalanabilir.","Sürüde genetik çeşitlilik azalabilir."],
    ["Gen tedavisi","Kalıtsal bir hastalığın nedenine yönelik tedavi yapılabilir.","Geni taşıyan zararsızlaştırılmış virüse karşı bağışıklık tepkisi gelişebilir."],
    ["A vitamini öncülü üreten pirinç","A vitamini eksikliği azalabilir.","Bu pirinci yiyen insanların genleri değişebilir."]],w=[16,20,24])
q("hata_bulma","tablolu","zor",
"Murat, biyoteknoloji uygulamalarının yararlarını ve olası zararlarını bir tabloda özetlemiştir. Fen öğretmeni Gizem Hanım, tablonun yalnız bir hücresinde bilimsel bir hata olduğunu söylüyor.\n\n**Murat'ın hatası hangi uygulamanın satırındadır ve hata nedir?**",
["Pirinç satırı; besinle alınan genler sindirilir, insanın genlerine eklenmez.",
 "Mısır satırı; böcekler gen aktarılmış bitkilere hiçbir zaman uyum sağlayamaz.",
 "İnek satırı; klonlama sürüdeki genetik çeşitliliği artırır.",
 "Gen tedavisi satırı; gen tedavisinin bilinen hiçbir riski yoktur."],
[None,"Aynı bitki yıllarca ekildikçe ondan etkilenmeyen böceklerin çoğalabildiği bilinmektedir; bu hücre doğrudur.",
 "Klonlar genetik olarak birbirinin aynısıdır; sürüde klonlar arttıkça çeşitlilik azalır, bu hücre doğrudur.",
 "Gen tedavisinde taşıyıcıya karşı bağışıklık tepkisi bilinen risklerden biridir; bu hücre doğrudur."],
"Yediğimiz bütün besinlerde (bitki ve hayvan hücrelerinde) DNA bulunur ve bu DNA sindirim sisteminde parçalanır; insan hücrelerinin genlerine eklenmez. Bu nedenle \"pirinci yiyen insanların genleri değişebilir\" ifadesi bilimsel bir yanılgıdır. Tablodaki diğer olası zararlar (dayanıklı böceklerin çoğalması, genetik çeşitliliğin azalması, bağışıklık tepkisi) gerçek tartışma konularıdır.","P07")
# 8
GEM["P08"]=("""Educational illustration of a field-side science scene. In the foreground: a large milkweed-like plant with broad green leaves growing at the edge of a maize (corn) field; maize tassels at the top of the corn plants are releasing fine yellow pollen that drifts down onto the leaves. On one leaf, several black-yellow-white striped butterfly caterpillars are feeding; a dusting of yellow pollen is visible on the leaf surface. In the upper corner, a circular inset shows an adult orange-and-black butterfly. A young researcher in a sun hat holds a small notebook and a magnifying glass, looking at the caterpillars. No text, no numbers, no labels.""",[])
q("deney_tasarimi","görselli","zor",
"Mısır tarlalarının kenarında yetişen bazı bitkilerin yapraklarıyla kelebek tırtılları beslenmektedir. Araştırmacı Selin Hanım, tırtıllara karşı koruyucu madde üreten gen aktarılmış mısırın yapraklara düşen poleninin bu tırtılları etkileyip etkilemediğini araştırmak istiyor.\n\n**Fotoğraftaki soruyu araştırmak için en uygun deney düzeneği hangisidir?**",
["Eş büyüklükteki tırtılları üç gruba ayırmak; aynı tür yaprakları birinde gen aktarılmış mısır poleniyle, birinde normal mısır poleniyle tozlamak, birinde tozlamamak; aynı sıcaklıkta tutup hayatta kalan tırtılları saymak",
 "Bütün tırtılları gen aktarılmış mısır poleniyle tozlanmış yapraklarla beslemek ve kaç tırtılın kelebeğe dönüştüğünü saymak",
 "Bir grup tırtılı gen aktarılmış mısır poleniyle tozlanmış yapraklarla serin bir odada, diğer grubu normal mısır poleniyle tozlanmış yapraklarla sıcak bir odada beslemek",
 "Gen aktarılmış mısır tarlasının yanındaki tırtıllarla bir orman kenarındaki tırtılların sayısını bir kez karşılaştırmak"],
[None,"Karşılaştırma yapılacak bir kontrol grubu yoktur; tırtılların ölümü polenden mi başka bir nedenden mi, anlaşılamaz.",
 "Polen türünün yanında sıcaklık da değiştirilmiştir; sonuç hangi değişkene bağlanacağı belirsiz kalır.",
 "İki ortamda besin, sıcaklık ve diğer canlılar gibi pek çok koşul farklıdır; sonuç yalnız polene bağlanamaz."],
"Araştırılan değişken yapraktaki polenin türüdür; bu nedenle yalnız o değiştirilmeli, tırtılların büyüklüğü, yaprak türü ve sıcaklık gibi koşullar aynı tutulmalıdır. Normal mısır poleni ve polensiz yaprak grupları kontrol görevi görür; böylece etkinin polenin kendisinden mi, aktarılan genin ürettiği maddeden mi kaynaklandığı ayırt edilir. Hayatta kalan tırtılların sayılması bağımlı değişkenin ölçülmesidir.","P08")
# 9
CIZ["P09"]=agac(["Gen aktarılmış bir bitkinin poleni, akraba yabani bitkileri dölleyebilir.","Besinlerle alınan genler, insanın vücut hücrelerinin genlerine eklenir.",
                 "Gen tedavisinin riskleri tamamen ortadan kalkmıştır.","Klonlanmış hayvanlardan oluşan bir sürüde genetik çeşitlilik azdır.",
                 "Biyoteknoloji ürünlerinin uzun süreli etkileri araştırılmaya devam etmektedir.","Klonlanan bir kişi, kopyalandığı kişinin anılarını taşır.",
                 "Yerel tohumların saklanması biyolojik çeşitliliği korur."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P09",kurgu="KG8",
 k="Televizyondaki \"Bilim Masası\" programında izleyiciler, biyoteknolojiyle ilgili bir şemayı telefonlarından dolduruyor. Her ifadede doğruya D, yanlışa Y ile yanıt veriliyor; çekiliş hakkı yalnız hatasız yolun sonunda kazanılıyor.\n\n**Çekiliş hakkı kazanan izleyiciler hangi çıkıştadır?**",
 s=["3",
 "4",
 "1",
 "7"],
 cel=[None,
 "Uzun süreli etkilerin araştırıldığını belirten ifade yanlış sayılmıştır; bu ifade doğrudur.",
 "Besinlerle alınan genlerin insanın genlerine eklendiği sanılmıştır; besinlerdeki DNA sindirilir, bu ifade yanlıştır.",
 "İlk ifade yanlış sayılmıştır; polen akraba yabani bitkileri dölleyebilir, bu yüzden ilk ifade doğrudur."],
 coz="İlk ifade doğrudur (D): Polen akraba yabani bitkileri dölleyebilir. Öğrenci \"Besinlerle alınan genler, insanın vücut hücrelerinin genlerine eklenir.\" ifadesine gider; bu yanlıştır (Y), çünkü besinlerdeki DNA sindirilir. Ardından \"Biyoteknoloji ürünlerinin uzun süreli etkileri araştırılmaya devam etmektedir.\" ifadesine ulaşır; bu doğrudur (D) ve öğrenci 3. çıkışa varır. 1. çıkışa ulaşan öğrenci, besinlerle alınan genlerin insanın genlerine eklendiği yanılgısını taşıyor olabilir.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 10
CIZ["P10"]=dy_tablo(["Biyoteknoloji uygulamalarının yararları ve olası zararları birlikte değerlendirilmelidir.","Bir ürünün doğal olmaması, onun zararlı olduğunu tek başına kanıtlar.",
                     "Gen aktarılmış ürünlerin etiketlenmesi tüketicinin seçim hakkıyla ilgilidir.","Kişilerin genetik test sonuçlarının gizli tutulması tartışılan konulardandır.",
                     "Anket sonuçları, bir ürünün sağlığa zararlı olup olmadığını kanıtlar."])
q("dy_dizisi","tablolu","kolay",
"Biyoteknolojik ikilemler konusunun sonunda Defne'ye beş ifadelik bir değerlendirme tablosu veriliyor.\n\n**İfadeleri doğru (D) ya da yanlış (Y) olarak doğru değerlendiren Defne, yukarıdan aşağıya hangi sırayı yazar?**",
["D - Y - D - D - Y","D - D - D - D - Y","D - Y - D - Y - Y","D - Y - Y - D - D"],
[None,"Bir şeyin doğal olmaması tek başına zararlı olduğunu göstermez; 2. ifade yanlıştır.",
 "Genetik bilgilerin gizliliği biyoteknolojinin önemli tartışma konularındandır; 4. ifade doğrudur.",
 "Etiketleme tüketicinin bilgi alma hakkıyla ilgilidir (3. ifade doğru); anketler ise görüşleri ölçer, zararı kanıtlamaz (5. ifade yanlış)."],
"1. ifade doğrudur; ikilemler tartışılırken yarar ve zarar birlikte ele alınır. 2. ifade yanlıştır; doğal olmayan pek çok ilaç yararlıdır, doğal bazı mantarlar ise zehirlidir. 3. ve 4. ifadeler doğrudur; etiketleme ve genetik bilgilerin gizliliği güncel tartışma konularıdır. 5. ifade yanlıştır; anket insanların görüşlerini ölçer, bir ürünün zararlı olup olmadığı bilimsel araştırmalarla belirlenir. Sıra D - Y - D - D - Y olur.","P10")
# 11
q("olumsuz_kok","bağlam","kolay",
"Gen tedavisinde, hastalığa yol açan hatalı genin işlevini karşılayacak sağlam gen, zararsız hâle getirilmiş bir virüs gibi bir taşıyıcıyla hastanın hücrelerine aktarılır. Bu yöntem bazı kalıtsal hastalıklarda umut verici sonuçlar vermiştir; ancak bazı riskleri de tartışılmaktadır.\n\n**Aşağıdakilerden hangisi gen tedavisinin olası risklerinden biri <u>değildir</u>?**",
["Hastalığa yol açan hatalı genin işlevinin sağlam genle karşılanması",
 "Taşıyıcı olarak kullanılan virüse karşı vücutta bağışıklık tepkisi gelişmesi",
 "Aktarılan genin DNA'da yanlış bir bölgeye yerleşerek yeni bir soruna yol açması",
 "Tedavinin çok pahalı olması nedeniyle hastaların çoğunun ona ulaşamaması"],
[None,"Vücudun taşıyıcı virüsü yabancı olarak tanıyıp tepki vermesi bilinen bir risktir.",
 "Genin yanlış bölgeye yerleşmesi, gen tedavisi denemelerinde görülmüş bir risktir.",
 "Yüksek maliyet, tedaviye erişimde eşitsizlik yaratabileceği için tartışılan bir sorundur."],
"Gen tedavisinin amacı, hastalığa yol açan hatalı genin işlevini sağlam bir genle karşılamaktır; bu bir risk değil, yöntemin yararıdır. Taşıyıcıya karşı bağışıklık tepkisi, genin yanlış bölgeye yerleşmesi ve yüksek maliyetin yol açtığı erişim eşitsizliği ise gen tedavisiyle ilgili tartışılan risklerdir.")
# 12
CIZ["P12"]=cubuk2(["Atölyeden önce","Atölyeden sonra"],[[40,70],[60,55],[100,75]],["Yararlı buluyorum","Zararlı buluyorum","Kararsızım"],"Öğrenci sayısı",ylim=(0,120),gen=(5.4,3),leg="upper right")
q("veri_yorumlama","grafikli","kolay",
"Bir ortaokulda 200 öğrenciye \"Gen aktarılmış ürünler hakkında ne düşünüyorsunuz?\" sorusu soruluyor. Ardından öğrencilere biyoteknoloji atölyesi düzenleniyor ve aynı soru aynı öğrencilere yeniden soruluyor.\n\n**Grafikteki anket sonuçlarına göre hangi yargıya ulaşılabilir?**",
["Atölyeden sonra kararsızlar azalmış, ürünleri yararlı bulanlar artmıştır.",
 "Atölyeden sonra bütün öğrencilerin görüşü değişmiştir.",
 "Atölyeden sonra öğrencilerin çoğu ürünleri zararlı bulmuştur.",
 "Anket, gen aktarılmış ürünlerin zararsız olduğunu kanıtlamıştır."],
[None,"Her iki ankette de her görüşte öğrenci vardır; kimin görüşünün değiştiği grafikten bilinemez, hepsinin değiştiği söylenemez.",
 "Atölyeden sonra zararlı bulanlar 55 kişidir; 200 öğrencinin çoğu değildir.",
 "Anket öğrencilerin görüşlerini ölçer; bir ürünün zararlı olup olmadığı bilimsel araştırmalarla belirlenir."],
"Grafikte kararsız öğrenci sayısı 100'den 75'e inmiş, ürünleri yararlı bulan öğrenci sayısı 40'tan 70'e çıkmıştır. Zararlı bulanların sayısı ise 60'tan 55'e inmiştir. Anket sonuçları öğrencilerin görüşlerindeki değişimi gösterir; ürünlerin sağlığa etkisi hakkında bilimsel bir kanıt sunmaz.","P12")
# 13
GEM["P13"]=("""Two panels side by side, realistic illustration. Panel 1: a huge banana plantation stretching to the horizon, every banana plant identical in height and shape, planted in perfectly straight rows; many plants in the middle have yellow-brown wilted, drooping leaves, and the wilting spreads across the rows. Panel 2: a small traditional village garden where several clearly different banana varieties grow mixed together with other crops (some short plants, some tall, some with reddish stems, some with green, different bunch shapes); only one plant has a few wilted leaves, the rest are healthy and green. Same sky in both panels. No people, no text, no numbers.""",["1. bahçe","2. bahçe"])
q("neden_sonuc","görselli","orta",
"Muz bitkileri tohumla değil, gövdeden ayrılan sürgünlerle çoğaltılır; bu yüzden aynı çeşidin bütün bitkileri genetik olarak birbirinin aynısıdır. Bir bölgede toprakta yaşayan bir mantarın yol açtığı hastalık yayılmaya başlamıştır.\n\n**Fotoğraflarda hastalığın 1. bahçede çok daha hızlı yayılmasının nedeni hangisidir?**",
["Bütün bitkiler genetik olarak aynı olduğundan hastalığa karşı hiçbirinde farklı bir dayanıklılık bulunmaması",
 "1. bahçedeki bitkilerin sayısının fazla olması nedeniyle mantarın daha çok besin bulması",
 "2. bahçedeki bitkilerin hepsinin mantara karşı gen aktarılarak korunmuş olması",
 "Hastalığın yalnız düz sıralar hâlinde dikilmiş bitkilerde görülebilmesi"],
[None,"Bitki sayısı tek başına açıklama değildir; 2. bahçedeki farklı çeşitlerin çoğu sağlıklıdır, çünkü bazılarında dayanıklılık vardır.",
 "Köy bahçesinde gen aktarıldığına dair bir bilgi yoktur; bitkiler farklı yerel çeşitlerdir.",
 "Hastalığın dikim düzeniyle değil, bitkilerin genetik yapısıyla ilişkisi vardır; 2. bahçede de bir bitki hastalanmıştır."],
"1. bahçedeki muzların hepsi aynı çeşittir ve sürgünle çoğaltıldıkları için genetik olarak aynıdır. Bir hastalık bu bitkilerden birini etkileyebiliyorsa hepsini etkileyebilir; bu yüzden hastalık bütün bahçeye yayılmıştır. 2. bahçede farklı çeşitler bulunduğundan bazı bitkiler hastalığa dayanıklıdır. Bu durum, tek tip ve klon bireylerle yapılan üretimin olası zararlarından biridir.","P13")
# 14
CIZ["P14"]=tab(["Verilen besin","Brezilya cevizine alerjisi olan kişilerde tepki","Alerjisi olmayan kişilerde tepki"],
   [["Normal soya","Görülmedi","Görülmedi"],["Brezilya cevizi geni aktarılmış soya","Görüldü","Görülmedi"],["Brezilya cevizi","Görüldü","Görülmedi"]],w=[20,20,18])
q("hipotez_sinama","öncüllü","zor",
"1990'larda soyanın besin değerini artırmak için soyaya Brezilya cevizinden bir gen aktarıldı. Ürün satışa çıkmadan önce yapılan testlerde kişilerden alınan kan örneklerinin bu besinlere tepkisi incelendi. Sonuçlar tabloda özetlenmiştir.\n\nI. Aktarılan gen, alerjiye yol açan bir proteinin soyada üretilmesini sağlamıştır.\nII. Normal soya, Brezilya cevizine alerjisi olan kişilerde alerjiye yol açar.\nIII. Gen aktarılmış bütün besinler alerjiye yol açar.\n\n**Tablodaki sonuçlar bu hipotezlerden hangilerini destekler?**",
ONC,[None,"II desteklenmez; normal soyada alerjik tepki görülmemiştir.","III desteklenmez; deney yalnız bir ürünü incelemiştir, bütün ürünler için genelleme yapılamaz.",
     "II ve III desteklenmez; normal soyada tepki görülmemiştir ve deney tek bir ürünle yapılmıştır."],
"Normal soyada alerjik tepki görülmezken Brezilya cevizi geni aktarılmış soyada, Brezilya cevizine alerjisi olan kişilerde tepki görülmüştür; bu, aktarılan genin alerjiye yol açan proteini ürettirdiğini destekler (I). Normal soyada tepki görülmediği için II desteklenmez. Tek bir ürünle yapılan deney bütün gen aktarılmış besinler için genellenemez (III). Bu nedenle ürünün satışı durdurulmuştur; örnek, satış öncesi testlerin önemini gösterir.","P14",sira=True,dogru="Yalnız I")
# 15
q("siniflandirma","öncüllü","orta",
"Biyoteknolojiyle ilgili bazı sorular bilimsel araştırmayla cevaplanabilir; bazıları ise toplumun değerlerine ve etik ilkelere göre tartışılarak karara bağlanır. Fen öğretmeni şu soruları tahtaya yazıyor:\n\nI. Gen aktarılmış mısırın poleni kelebek tırtıllarının yaşama oranını düşürür mü?\nII. İnsan klonlama yasal olmalı mı?\nIII. Klonlanan koyunlar normal koyunlar kadar uzun yaşar mı?\n\n**Tahtadaki sorulardan hangileri deney ve gözlemle cevaplanabilir?**",
ONC,["III de deneyle cevaplanabilir; klonlanan ve normal koyunların yaşam süreleri gözlemlenip karşılaştırılabilir.",
     "II etik bir sorudur; \"olmalı mı\" sorusuna deneyle cevap verilemez. III ise gözlemle cevaplanabilir.",None,
     "II bir değer sorusudur, deneyle cevaplanamaz; I ise tırtılların yaşama oranı ölçülerek cevaplanabilir."],
"I. soruda tırtılların yaşama oranı ölçülebilir; II. soruda ise \"olmalı mı\" diye sorulmaktadır ve cevap kişilerin ve toplumun değerlerine bağlıdır. III. soruda klonlanan ve normal koyunların yaşam süreleri gözlemlenip karşılaştırılabilir. Bu nedenle I ve III bilimsel yollarla cevaplanabilir; II ise etik bir tartışma konusudur.",sira=True,dogru="I ve III")
# 16
GEM["P16"]=("""Illustration of a small tropical town street in the early morning. A municipal worker in a uniform opens a large white plastic box on the back of a small truck, releasing a cloud of tiny mosquitoes into the air. Nearby, residents watch from doorways: a mother holding a child, an elderly man. In the background, houses with water barrels, a puddle in the street, palm trees, and a few birds and a bat silhouette at the edge of the trees. A circular inset in the corner shows a close-up of a single male mosquito with feathery antennae. No text, no numbers, no logos.""",[])
q("karar_tasarim","görselli","orta",
"Sivrisineklerle bulaşan bir hastalığın sık görüldüğü bir kasabada, yavruları erişkin olamayacak şekilde gen aktarılmış erkek sivrisineklerin doğaya bırakılması öneriliyor. Bu erkeklerle çiftleşen dişilerin yavruları erişkin olamayacağı için sivrisinek sayısının azalması bekleniyor. Belediye meclisi uygulamaya izin vermeden önce bilgi toplamak istiyor.\n\n**Meclisin hem yararı hem olası zararı değerlendirebilmesi için öncelikle edinmesi gereken bilgiler hangisidir?**",
["Daha önce uygulama yapılan bölgelerde hastalık vakalarının ne kadar azaldığı ve sivrisineklerle beslenen canlıların nasıl etkilendiği",
 "Sivrisineklerin hangi şehirdeki laboratuvarda üretildiği ve kaç kutuyla taşınacağı",
 "Kasabadaki halkın sivrisineklerden ne kadar rahatsız olduğu ve kaç kişinin cibinlik kullandığı",
 "Erkek sivrisineklerin dişilerden kaç gün daha kısa yaşadığı ve kanatlarının kaç kez çırptığı"],
[None,"Üretim yeri ve taşıma biçimi uygulamanın yararını ya da ekosisteme etkisini göstermez.",
 "Halkın rahatsızlığı sorunun varlığını gösterir; uygulamanın işe yarayıp yaramadığını ya da risklerini göstermez.",
 "Bu bilgiler sivrisineklerin biyolojisiyle ilgilidir ama uygulamanın sonuçlarını değerlendirmeye yetmez."],
"Meclisin karar verebilmesi için uygulamanın yararına (hastalık vakalarının azalması) ve olası zararına (sivrisineklerle beslenen kuş, yarasa gibi canlıların ve besin zincirinin etkilenmesi) ilişkin kanıt toplaması gerekir. Daha önce uygulama yapılan yerlerden elde edilen veriler bu iki yönü birlikte değerlendirmeyi sağlar. Diğer seçeneklerdeki bilgiler kararın dayanağı olamaz.","P16")
# 17
GEM["P17"]=("""Simple, clean illustration: a row of five identical brass padlocks hanging side by side on a metal bar, all the same shape, size and keyhole. In front of them, a single brass key is shown inserted into the first padlock, which is open; the other four padlocks are also drawn open (shackles lifted), suggesting the same key opens all of them. Below, separated by a thin gap, a second row of five padlocks of clearly different shapes, colours and keyhole designs; the same key is held next to them but only one of them is open, the other four remain locked. Plain light background. No text, no numbers, no people.""",["1. sıra","2. sıra"])
q("model_benzetme","görselli","kolay",
"Biyoloji öğretmeni Saadet Hanım, klonlanmış ineklerden oluşan bir sürüyü 1. sıradaki asma kilitlere, bir hastalık etkenini de anahtara benzetiyor. Çiftçi, sürüyü bu hastalığa karşı daha güvenli kılmak için klonlardan bazılarını satıp yerine farklı ana babadan doğmuş inekler almayı düşünüyor.\n\n**Çiftçinin düşüncesi kilit modelinde hangi değişiklikle gösterilir?**",
["1. sıradaki bazı kilitlerin yerine farklı kilitler asılmasıyla",
 "1. sıraya aynı kilitten beş tane daha asılmasıyla",
 "Aynı kilitleri açan anahtarlardan daha çok yapılmasıyla",
 "1. sıradaki kilitlerin birbirinden uzağa asılmasıyla"],
[None,"Aynı kilitten eklemek sürüyü yine klonlarla büyütür; aynı anahtar yeni kilitlerin hepsini de açar.",
 "Anahtar hastalık etkenini temsil eder; anahtar sayısı artarsa hastalık etkeni çoğalır, sürü değişmez.",
 "Kilitlerin uzaklaşması genetik yapıyı değiştirmez; kilitler aynı kaldıkça tek anahtar hepsini açar."],
"Görselde aynı kilitlerin hepsini tek anahtar açmış, farklı kilitlerin bulunduğu sırada ise yalnız biri açılmıştır. Farklı ana babadan doğan inekler genetik olarak farklıdır; modelde bunlar farklı kilitlerdir. Sürüde çeşitlilik artınca bir hastalık etkeni bütün inekleri birden etkileyemez. B seçeneği sürüyü büyütür ama genetik çeşitliliği artırmaz.","P17",
kurgu="KG7",islev="Öğrenci bir anahtarın aynı ve farklı kilitlerden kaçını açtığı bilgisini yalnız görselden alır.")
# 18
q("neden_sonuc","bağlam","kolay",
"Günümüzde pek çok bölgede yalnız birkaç yüksek verimli buğday çeşidi ekilmekte, eskiden yetiştirilen yerel çeşitler tarlalardan kaybolmaktadır. Türkiye'de bu yerel çeşitlerin tohumları, özel sıcaklık ve nem koşullarındaki tohum gen bankalarında saklanıyor.\n\n**Yerel çeşitlerin tohumlarının saklanmasının en önemli nedeni hangisidir?**",
["Gelecekte ortaya çıkabilecek bir hastalığa karşı dayanıklılık genleri bu çeşitlerde bulunabilir.",
 "Yerel çeşitler yüksek verimli çeşitlerden her zaman daha fazla ürün verir.",
 "Saklanan tohumlar, gen aktarılmış çeşitlerin üretilmesini tamamen gereksiz kılar.",
 "Tohumlar uzun süre saklanınca kendiliğinden daha verimli hâle gelir."],
[None,"Metinde yerel çeşitlerin tarlalardan kaybolduğu, yüksek verimli çeşitlerin tercih edildiği belirtilmiştir.",
 "Saklanan tohumlar genetik çeşitliliği korur; diğer yöntemleri gereksiz kılmaz, onlar için de kaynak olabilir.",
 "Saklama tohumların özelliklerini korumak içindir; tohumlar saklanırken daha verimli hâle gelmez."],
"Yerel çeşitler, yüzyıllar boyunca farklı iklim ve hastalıklara uyum sağlamış genler taşıyabilir. Tarlalarda yalnız birkaç çeşit ekildiğinde bu genetik çeşitlilik kaybolma tehlikesiyle karşılaşır. Tohum gen bankaları bu çeşitliliği koruyarak gelecekte ortaya çıkabilecek hastalık ya da kuraklık gibi sorunlara karşı ıslah ve biyoteknoloji çalışmaları için kaynak sağlar.")
# 19
q("hata_bulma","bağlam","zor",
"Gazeteci Barış Bey, biyoteknoloji tartışmalarıyla ilgili bir yazı hazırlamış ve yazıyı bir bilim danışmanına göndermiştir:\n\n(I) Gen tedavisi, bazı kalıtsal hastalıkların nedenine yönelik bir tedavi yolu sunmaktadır.\n(II) Klonlanan bir insan, kopyalandığı kişinin anılarına ve kişiliğine sahip olarak doğar.\n(III) Gen aktarılmış bitkilerin polenleri akraba yabani bitkilere ulaşabilir.\n(IV) Kişilerin genetik bilgilerinin izinsiz kullanılması, biyoteknolojinin tartışılan konularındandır.\n\n**Danışmanın bilimsel olarak düzeltilmesini isteyeceği cümle ve düzeltme gerekçesi hangisidir?**",
["II; anılar ve kişilik genlerle aktarılmaz, yaşantıyla şekillenir.",
 "I; gen tedavisi hiçbir kalıtsal hastalıkta denenmemiştir.",
 "III; polen yalnız aynı tarladaki bitkilere ulaşabilir.",
 "IV; genetik bilgiler hiçbir şekilde başkalarının eline geçemez."],
[None,"Gen tedavisi bazı kalıtsal göz ve bağışıklık hastalıklarında uygulanmıştır; I doğrudur.",
 "Polen rüzgâr ve böceklerle taşınarak tarlanın dışındaki akraba bitkilere ulaşabilir; III doğrudur.",
 "Genetik test sonuçları kayıtlarda saklandığı için izinsiz kullanılabilir; IV gerçek bir tartışma konusudur."],
"Klonlama, bir bireyin genetik kopyasını oluşturur; ancak anılar, öğrenilen davranışlar ve kişilik büyük ölçüde yaşantı ve çevreyle şekillenir. Üstelik klon bebek olarak doğar ve kopyalandığı kişiden yaşça küçüktür. Bu nedenle II. cümle bilimsel bir yanılgı içerir. Diğer cümleler biyoteknolojinin yararlı yönleri ve tartışılan konularıyla ilgili doğru bilgiler verir.")
# 20
CIZ["P20"]=cubuk2(["Normal mısır\npoleni","Gen aktarılmış\nmısır poleni","Polensiz\nşeker şurubu","Şurup +\nböcek ilacı"],[[92,91,93,35]],[""],"10 gün sonra yaşayan arı (%)",ylim=(0,110),gen=(5.6,3.1))
q("deney_yorumlama","grafikli","orta",
"Bir üniversitede eşit sayıda ve aynı yaştaki bal arıları dört kafese ayrılmıştır. Arılar 10 gün boyunca kafeslere göre farklı besinlerle beslenmiş, diğer bütün koşullar aynı tutulmuştur. 10. günün sonunda yaşayan arıların oranı grafikte gösterilmiştir (temsilî veriler).\n\n**Grafiğe göre bu deneyle ilgili hangi yorum yapılabilir?**",
["Bu deneyde gen aktarılmış polen, arıların yaşama oranını belirgin düşürmemiştir.",
 "Gen aktarılmış mısırın arılar dâhil hiçbir canlıya zararı yoktur.",
 "Böcek ilacı, arılar için gen aktarılmış polenden daha az zararlıdır.",
 "Arılar gen aktarılmış mısır polenini yemeyi reddetmiştir."],
[None,"Deney yalnız arılarla ve 10 günlük bir süreyle yapılmıştır; bütün canlılar için genelleme yapılamaz.",
 "Böcek ilacı verilen kafeste yaşayan arı oranı %35'e düşmüştür; ilaç daha zararlı görünmektedir.",
 "Grafikte arıların besini yiyip yemediğine ilişkin bir veri yoktur; ölçülen yalnız yaşama oranıdır."],
"Normal polen (%92), gen aktarılmış polen (%91) ve şeker şurubu (%93) verilen kafeslerde yaşayan arı oranları birbirine çok yakındır; böcek ilacı verilen kafeste ise oran %35'e düşmüştür. Buna göre bu deneyde gen aktarılmış polen arıların yaşamasını belirgin biçimde etkilememiştir. Ancak deney tek bir canlı türüyle ve kısa sürede yapıldığı için sonuç bütün canlılar ve uzun süreli etkiler için genellenemez.","P20")
# 21
q("varsayim","bağlam","zor",
"Gen aktarılmış yeni bir patates çeşidi geliştiren bir şirket, şu açıklamayı yapmıştır: \"Ürünümüz üç ay boyunca bir grup fareye yedirildi ve farelerde hiçbir sağlık sorunu görülmedi. Bu nedenle insanlar bu patatesi ömür boyu güvenle tüketebilir.\"\n\n**Şirketin vardığı sonuç, aşağıdaki varsayımlardan hangisine dayanmaktadır?**",
["Farelerde kısa sürede görülmeyen bir etkinin insanlarda uzun sürede de görülmeyeceği",
 "Farelerin patatesi yemeyi sevdiği ve her gün yediği",
 "Gen aktarılmış patatesin normal patatesten daha lezzetli olduğu",
 "Farelerin üç ayda insanlardan daha fazla patates tükettiği"],
[None,"Farelerin patatesi sevip sevmemesi, insanlar için ömür boyu güvenli olduğu sonucunu desteklemez.",
 "Lezzet, güvenlikle ilgili bir sonuca dayanak olamaz.",
 "Tüketilen miktar karşılaştırılmamıştır; sonuç bu bilgiye dayanmamaktadır."],
"Şirket, fareler üzerinde üç aylık bir çalışmadan insanlar ve ömür boyu tüketim için sonuç çıkarmıştır. Bu sonuca varabilmek için farelerde kısa sürede görülmeyen bir etkinin insanlarda ve uzun sürede de görülmeyeceğini kabul etmek gerekir. Bilim insanları bu nedenle farklı canlılarda ve daha uzun süreli çalışmalar yapılmasını önerir.")
# 22
CIZ["P22"]=diyalog([("Nazlı","Genetik test, kişinin kalıtsal bir hastalığa yatkın olup olmadığını erkenden gösterebilir; kişi buna göre önlem alabilir."),
                    ("Cem","Test sonuçları işverenlerin eline geçerse kişi, henüz hasta bile değilken işe alınmayabilir."),
                    ("Oya","Genetik test yaptıran kişinin genleri test sırasında değişir.")])
q("gorus_degerlendirme","görselli","orta",
"Bir televizyon programında \"Genetik testler yaygınlaşmalı mı?\" sorusu tartışılıyor. Doktor Nazlı Hanım, hukukçu Cem Bey ve bir izleyici olan Oya Hanım'ın görüşleri ekrana yansıtılmıştır.\n\n**Hangi seçenekte görüşler, sırasıyla genetik testin bir yararını, bir olası zararını ve bir bilimsel yanılgıyı içeren kişilerle eşleştirilmiştir?**",
["Nazlı - Cem - Oya","Cem - Nazlı - Oya","Nazlı - Oya - Cem","Oya - Cem - Nazlı"],
[None,"Cem test sonuçlarının kötüye kullanılabileceğini söylemektedir; bu bir yarar değil, olası bir zarardır.",
 "Oya'nın görüşü bir zarar değil, bilimsel yanılgıdır; Cem ise olası bir zarardan söz etmektedir.",
 "Oya'nın görüşü yarar değildir; Nazlı ise testin bir yararını belirtmektedir."],
"Nazlı, testin hastalığa yatkınlığı erkenden göstererek önlem alınmasını sağlayabileceğini söylemiştir; bu bir yarardır. Cem, genetik bilgilerin izinsiz kullanılmasıyla oluşabilecek ayrımcılıktan söz etmiştir; bu, genetik bilgilerin gizliliğiyle ilgili olası bir zarardır. Oya'nın görüşü yanlıştır; genetik test DNA'yı inceler, kişinin genlerini değiştirmez.","P22")
# 23
CIZ["P23"]=tab(["Hayvan","Çekirdek aktarılan yumurta sayısı","Rahme yerleştirilen embriyo sayısı","Sağlıklı doğan yavru sayısı"],
   [["Koyun","277","29","1"],["Sığır","500","60","8"],["Keçi","300","35","3"]],w=[8,16,16,14])
q("veri_yorumlama","tablolu","zor",
"Bir bilim dergisi, ilk klonlama çalışmalarındaki başarı durumunu tabloyla özetlemiştir (koyun satırı Dolly'nin elde edildiği çalışmadan, diğer satırlar temsilî verilerdir).\n\n**Tablodaki veriler, klonlamayla ilgili hangi tartışmayı destekler?**",
["Çok sayıda deneme gerektiği ve çoğu başarısız olduğu için klonlama, hayvanların refahı açısından tartışılmaktadır.",
 "Klonlama denemelerinin çoğu başarılı olduğu için klonlama hayvancılıkta kolayca kullanılabilir.",
 "Klonlanarak doğan yavruların hepsi uzun ve sağlıklı bir ömür sürmüştür.",
 "Klonlama yalnız koyunlarda başarılı olmuş, diğer hayvanlarda başarısız olmuştur."],
[None,"Koyunda 277 yumurtadan yalnız 1 sağlıklı yavru doğmuştur; denemelerin çoğu başarısızdır.",
 "Tabloda yalnız doğum sayıları vardır; yavruların ne kadar yaşadığına ilişkin veri yoktur.",
 "Tabloya göre sığırda 8, keçide 3 sağlıklı yavru doğmuştur; klonlama bu hayvanlarda da başarılı olmuştur."],
"Tabloda koyunda 277, sığırda 500, keçide 300 yumurtaya çekirdek aktarılmış; sağlıklı doğan yavru sayıları ise yalnız 1, 8 ve 3'tür. Denemelerin çok küçük bir kısmının başarılı olması, çok sayıda hayvandan yumurta alınmasını ve pek çok taşıyıcı annenin kullanılmasını gerektirir. Bu durum, klonlamanın hayvan refahı açısından tartışılmasının nedenlerinden biridir.","P23")
# 24
CIZ["P24"]=tab(["Seçenek","Yıllık maliyet","Her yıl dışarıdan yardım gerekir mi?","Köylülerin her gün yediği besin mi?"],
   [["Vitamin hapı dağıtmak","Yüksek","Evet","Hayır"],["Havuç ve ıspanak bahçeleri kurmak","Orta","Hayır","Hayır"],
    ["A vitamini öncülü üreten pirinç çeşidini ekmek","Düşük (tohum ücretsiz verilecek)","Hayır","Evet"]],w=[22,14,14,14])
q("karar_tasarim","tablolu","orta",
"Temel besini pirinç olan bir köyde çocuklarda A vitamini eksikliği sık görülmektedir. Bir yardım kuruluşu üç çözüm seçeneğini tabloda karşılaştırmıştır. Köy meclisi, çözümün ucuz olmasını, her yıl dışarıdan yardım gerektirmemesini ve köylülerin alışkın olduğu bir besinle uygulanmasını istiyor.\n\n**Köy meclisinin üç ölçütünü de karşılayan seçenek ve bu seçenekte tartışılması gereken olası bir konu hangisidir?**",
["Pirinç çeşidi; geniş alanda tek bir çeşit ekilirse yerel pirinç çeşitleri azalabilir.",
 "Vitamin hapı; haplar her yıl satın alınmak zorundadır.",
 "Sebze bahçeleri; bahçeler her yıl dışarıdan yardım gerektirir.",
 "Pirinç çeşidi; bu pirinci yiyen çocukların genleri değişebilir."],
[None,"Vitamin hapı yüksek maliyetlidir ve her yıl yardım gerektirir; meclisin ölçütlerini karşılamaz.",
 "Tabloda sebze bahçelerinin her yıl yardım gerektirmediği yazmaktadır; ancak köylülerin her gün yediği besin değildir.",
 "Seçilen çeşit doğrudur ama gerekçe yanlıştır; besinlerdeki genler sindirilir, insanın genlerini değiştirmez."],
"Tabloda yalnız A vitamini öncülü üreten pirinç çeşidi düşük maliyetli, her yıl dışarıdan yardım gerektirmeyen ve köylülerin her gün yediği bir besindir. Ancak bu seçenekte de tartışılması gereken konular vardır; örneğin bütün köy tek bir çeşide geçerse yerel pirinç çeşitleri ve genetik çeşitlilik azalabilir. Besinle alınan genlerin insan genlerini değiştirdiği düşüncesi ise bilimsel bir yanılgıdır.","P24")
# 25
GEM["P25"]=("""Two fish shown side by side in profile on a plain light-blue background, scientific illustration style, same age indicated by a small identical calendar icon above each (no numbers). Left: an ordinary Atlantic salmon of normal size. Right: a genetically modified salmon of the same age that is about twice as long and much heavier-bodied, otherwise identical colouring (silver with small dark spots). Below them, a thin horizontal background strip shows an outdoor sea cage farm in a fjord, with a small torn hole in one net and two fish swimming out of it into open water. No text, no numbers, no people.""",["Normal somon","Gen aktarılmış somon"])
q("olumsuz_kok","görselli","orta",
"Büyüme hormonu geni aktarılan bir somon türü, aynı yaştaki normal somonlardan çok daha hızlı büyümektedir. Bazı ülkeler bu balığın yetiştirilmesine izin vermiş, bazıları ise vermemiştir.\n\n**Fotoğraflar ve bilgiler dikkate alındığında aşağıdakilerden hangisi bu balıkla ilgili tartışılan olası zararlardan biri <u>değildir</u>?**",
["Aynı sürede daha fazla balık eti üretilebilmesi",
 "Kafesten kaçan balıkların yabani somonlarla besin için yarışması",
 "Aktarılan genin, çiftleşme yoluyla yabani somonlara geçmesi",
 "Uzun süreli tüketimin etkileri hakkındaki çalışmaların henüz az olması"],
[None,"Fotoğrafta ağdaki yırtıktan kaçan balıklar görülmektedir; hızlı büyüyen balıklar besin için yabani balıklarla yarışabilir.",
 "Kaçan balıklar yabani somonlarla çiftleşirse aktarılan gen yabani topluluğa geçebilir.",
 "Yeni bir ürün olduğu için uzun süreli etkileri araştırılmaktadır; bu da tartışılan konulardandır."],
"Aynı sürede daha fazla balık eti üretilmesi, bu balığın yetiştirilmesinin yararıdır; zarar değildir. Fotoğrafta görülen ağdaki yırtık, kaçan balıkların yabani somonlarla besin için yarışabileceği ya da onlarla çiftleşerek genin yayılabileceği kaygısını gösterir. Uzun süreli etkilerle ilgili verilerin azlığı da tartışılan konulardandır.","P25")
# 26
CIZ["P26"]=kartlar([("1","Ürün, kapalı bir serada küçük gruplar hâlinde yetiştirilip incelenir."),("2","Uzmanlardan oluşan kurul, bütün sonuçları değerlendirip karar verir."),
                    ("3","Aktarılan genin bitki hücrelerinde nasıl çalıştığı laboratuvarda araştırılır."),("4","Ürün, etiketlenerek satışa sunulur ve etkileri izlenmeye devam eder."),
                    ("5","Ürün, çevresi koruma altına alınmış bir deneme tarlasında yetiştirilir.")],ncol=3,w=22)
q("surec_siralama","görselli","orta",
"Gen aktarılmış yeni bir bitkinin satışına izin verilmeden önce olası yararları ve zararları adım adım incelenir. Tarım Bakanlığının hazırladığı bilgilendirme broşüründeki kartlar karışık basılmıştır.\n\n**Kartlardaki adımların, en kontrollü ortamdan en açık ortama doğru sıralanışı hangisidir?**",
["3 - 1 - 5 - 2 - 4","1 - 3 - 5 - 2 - 4","3 - 5 - 1 - 2 - 4","3 - 1 - 2 - 5 - 4"],
[None,"Serada bitki yetiştirmek için önce genin hücrelerde nasıl çalıştığı laboratuvarda araştırılmalıdır; 3, 1'den önce gelir.",
 "Açık tarlaya geçmeden önce kapalı serada denenmelidir; 1, 5'ten önce gelir.",
 "Kurul kararını bütün deneme sonuçlarına göre verir; tarla denemesi (5) karardan (2) önce gelir."],
"İnceleme en kontrollü ortamdan başlar: Önce genin bitki hücrelerinde nasıl çalıştığı laboratuvarda araştırılır (3). Ardından bitki kapalı serada (1), sonra çevresi koruma altına alınmış deneme tarlasında (5) yetiştirilir. Kurul bütün sonuçları değerlendirip karar verir (2); izin verilirse ürün etiketlenerek satışa sunulur ve etkileri izlenmeye devam eder (4). Bu adımlar olası zararların erkenden fark edilmesini sağlar.","P26")
# 27
CIZ["P27"]=cizgi2([2010,2012,2014,2016,2018,2020],[[2,6,15,30,48,62],[2,3,4,5,7,8]],["Her yıl aynı ilacın kullanıldığı tarlalar","İlaçların dönüşümlü kullanıldığı tarlalar"],"Yıl","İlaçtan etkilenmeyen\nyabani ot oranı (%)",ylim=(0,75),gen=(5.6,3.2),leg="upper left")
q("hipotez_sinama","grafikli","zor",
"İlaçtan etkilenmeyen gen aktarılmış soyanın ekildiği bir bölgede, bazı çiftçiler her yıl aynı yabani ot ilacını kullanmış; bazıları ise yıllara göre farklı ilaçlar kullanmıştır. Tarım müdürlüğü, tarlalardaki yabani otların ne kadarının ilaçtan etkilenmediğini ölçmüştür (temsilî veriler).\n\n**Grafikteki veriler aşağıdaki hipotezlerden hangisini destekler?**",
["Aynı ilacın her yıl kullanılması, ilaçtan etkilenmeyen yabani otların çoğalmasını hızlandırır.",
 "Gen aktarılmış soya, yabani otlara gen aktararak onları ilaca dayanıklı yapar.",
 "İlaç kullanılmayan tarlalarda yabani otlar hiç çoğalmaz.",
 "İlaçtan etkilenmeyen yabani otlar ilk yıldan itibaren tarlalarda çoğunluktadır."],
[None,"Grafikte gen aktarımına ilişkin bir ölçüm yoktur; iki tarla grubu arasındaki fark ilacın kullanılış biçimidir.",
 "Grafikte ilaç kullanılmayan tarla verisi yoktur; bu hipotez sınanmamıştır.",
 "2010'da dayanıklı otların oranı iki grupta da %2'dir; çoğunluk değildir."],
"Her yıl aynı ilacın kullanıldığı tarlalarda dayanıklı yabani ot oranı %2'den %62'ye çıkmış, ilaçların dönüşümlü kullanıldığı tarlalarda ise yalnız %8'e çıkmıştır. Aynı ilaç sürekli kullanıldığında ondan etkilenen otlar ölür, etkilenmeyenler hayatta kalıp çoğalır. Bu veriler, gen aktarılmış ürünlerle birlikte uygulanan tarım yöntemlerinin de olası zararları etkileyebileceğini gösterir.","P27")
# 28
GEM["P28"]=("""Two-panel illustration connected left to right. Panel 1: a large maize (corn) field being harvested by a combine harvester; a truck loaded with yellow corn cobs drives toward a modern industrial bioethanol plant with tall silver tanks and a chimney. Panel 2: a small neighbourhood market stall where a worried mother and her child look at a shelf of corn flour bags and corn tortillas; a shopkeeper stands behind the stall. Price tags are blank coloured shapes only. No text, no numbers, no logos.""",[])
q("neden_sonuc","görselli","orta",
"Bazı ülkelerde mısırdan, mayalar gibi mikroorganizmalar kullanılarak araç yakıtı olarak kullanılan biyoetanol üretilmektedir. Biyoetanol, petrolden elde edilen yakıtlara göre yenilenebilir bir kaynak olarak görülmektedir. Ancak bu ülkelerde mısır ununun fiyatı artmış, yoksul ailelerin besine ulaşması zorlaşmıştır.\n\n**Fotoğraflarda anlatılan sorunun en olası nedeni hangisidir?**",
["Besin olarak kullanılabilecek mısırın ve tarım alanlarının bir kısmının yakıt üretimine ayrılması",
 "Biyoetanol üretiminde kullanılan mayaların mısır tarlalarına zarar vermesi",
 "Mısırın yakıt yapımında kullanılınca besin değerini kaybetmesi",
 "Biyoetanolün petrol yakıtlarından daha pahalı olması"],
[None,"Mayalar fabrikadaki tanklarda kullanılır; tarlalara zarar verdiğine ilişkin bir bilgi yoktur.",
 "Yakıta dönüştürülen mısır zaten besin olarak kullanılmaz; sorun, besine ayrılan mısır miktarının azalmasıdır.",
 "Yakıtın fiyatı, mısır ununun fiyatının neden arttığını açıklamaz."],
"Fotoğrafta tarladan hasat edilen mısırın biyoetanol fabrikasına taşındığı, markette ise ailelerin mısır ununa ulaşmakta zorlandığı görülmektedir. Mısırın ve tarım alanlarının bir kısmı yakıt üretimine ayrıldığında besin için kalan mısır azalır ve fiyatı artabilir. Biyoyakıt çevre açısından bir yarar sağlarken besine erişim açısından bir ikilem oluşturur.","P28")
# 29
CIZ["P29"]=tab(["No","Kaygı"],[["1","Bitkide üretilen yeni bir proteinin bazı kişilerde alerjiye yol açabilmesi"],["2","Aktarılan genin polenle yabani akraba bitkilere geçebilmesi"],
   ["3","Patentli tohumların çiftçiler tarafından her yıl yeniden satın alınmak zorunda olması"],["4","İnsan klonlamanın, kişinin benzersizliğine ve haklarına saygıyla bağdaşmaması"]],w=[4,56])
q("siniflandirma","tablolu","kolay",
"Bir sınıfta biyoteknolojiyle ilgili kaygılar dört grupta toplanacaktır: sağlık, çevre, ekonomi ve etik. Öğrencilerin tahtaya yazdığı dört kaygı tabloda verilmiştir.\n\n**Kaygıların bu gruplara göre sınıflandırılması hangi seçenekte doğrudur?**",
["1: Sağlık - 2: Çevre - 3: Ekonomi - 4: Etik","1: Çevre - 2: Sağlık - 3: Ekonomi - 4: Etik",
 "1: Sağlık - 2: Ekonomi - 3: Çevre - 4: Etik","1: Sağlık - 2: Çevre - 3: Etik - 4: Ekonomi"],
[None,"Alerji, insan sağlığıyla ilgili bir kaygıdır; genin yabani bitkilere geçmesi ise çevreyle ilgilidir.",
 "Genin yabani bitkilere geçmesi doğadaki canlılarla, yani çevreyle ilgilidir; tohum satın alma ise ekonomiktir.",
 "Tohumların her yıl satın alınması çiftçinin geliriyle ilgilidir (ekonomi); kişinin haklarına saygı ise etik bir konudur."],
"Alerji olasılığı insan sağlığıyla (1), genin yabani akraba bitkilere geçmesi doğal ortam ve canlılarla (2) ilgilidir. Tohumların her yıl satın alınması çiftçinin gelir ve giderleriyle, yani ekonomiyle (3) ilgilidir. İnsan klonlamanın kişinin benzersizliği ve haklarıyla bağdaşmaması ise doğru ve yanlışla ilgili değer yargılarına dayandığı için etik bir kaygıdır (4).","P29")
# 30
GEM["P30"]=("""Two panels side by side, clean medical illustration. Panel 1: a hospital eye clinic; a doctor gently gives an injection into the eye of a 10-year-old child lying on a treatment bed; a nurse holds the child's hand; a small inset shows the retina cells of the eye with tiny particles entering them. Panel 2: a fertility laboratory; through a microscope view (large circular inset) a very early human embryo of a few cells is held by a pipette while a thin glass needle injects into one cell; a scientist in gloves sits at the microscope. No text, no numbers, no labels.""",["1. uygulama","2. uygulama"])
q("karsilastirma","görselli","zor",
"Kalıtsal bir görme hastalığına yol açan hatalı genin işlevini karşılamak için iki farklı uygulama düşünülmektedir. Birinci uygulamada sağlam gen hasta çocuğun göz hücrelerine aktarılmaktadır. İkinci uygulamada ise aynı değişiklik, birkaç hücreli bir embriyonun hücrelerine yapılmaktadır.\n\n**Fotoğraflardaki iki uygulamanın tartışılmasında öne çıkan önemli fark hangisidir?**",
["İkinci uygulamadaki değişiklik bireyin üreme hücrelerine de geçebileceği için gelecek kuşaklara aktarılabilir.",
 "Birinci uygulamadaki değişiklik çocuğun ileride doğacak bütün çocuklarına aktarılır.",
 "İkinci uygulamada kalıtsal bilgiye müdahale edilmez, birincisinde edilir.",
 "İki uygulamada da değişiklik yalnız uygulama yapılan kişinin göz hücrelerinde kalır."],
[None,"Birinci uygulamada yalnız göz hücreleri değiştirilmektedir; üreme hücreleri değişmediği için çocuklara aktarılmaz.",
 "İki uygulamada da hücrelere gen aktarıldığı için kalıtsal bilgiye müdahale edilmektedir.",
 "Embriyonun hücreleri vücudun bütün hücrelerini, üreme hücrelerini de oluşturur; değişiklik yalnız gözde kalmaz."],
"Birinci uygulamada yalnız göz hücreleri değiştirilir; üreme hücreleri etkilenmediği için değişiklik çocuğun ileride doğacak çocuklarına geçmez. İkinci uygulamada ise değişiklik birkaç hücreli embriyoya yapıldığından bütün vücut hücrelerine, üreme hücreleri de dâhil, aktarılır ve gelecek kuşaklara geçebilir. Bu nedenle embriyoya yapılan değişiklikler, kararı veremeyecek gelecek kuşakları da etkilediği için daha çok tartışılır.","P30")
# 31
CIZ["P31"]=tab(["Tarla","Ekilen mısır","Böcek ilacı","Bitki başına uğur böceği sayısı"],
   [["1","Normal mısır","Kullanılmadı","12"],["2","Normal mısır","Kullanıldı","3"],["3","Tırtıllara karşı koruyucu gen aktarılmış mısır","Kullanılmadı","11"]],w=[6,22,12,14])
q("deney_yorumlama","tablolu","zor",
"Uğur böcekleri, bitki zararlısı yaprak bitleriyle beslendikleri için tarımda yararlı canlılardır. Bir araştırma ekibi, aynı bölgedeki üç mısır tarlasında uğur böceklerini saymıştır (temsilî veriler).\n\n**Tablodaki sonuçlarla ilgili hangi yorum doğrudur?**",
["Gen aktarılmış mısır tarlasında uğur böceği sayısı, ilaçlanan tarladan çok fazla ve ilaçlanmayan normal tarlaya yakındır.",
 "Gen aktarılmış mısır, uğur böceklerinin sayısını normal mısırdan daha çok artırmıştır.",
 "Uğur böcekleri en çok ilaçlanan normal mısır tarlasında bulunmuştur.",
 "Bu sonuçlar gen aktarılmış mısırın hiçbir böceği etkilemediğini kanıtlar."],
[None,"Gen aktarılmış mısır tarlasında 11, ilaçlanmayan normal tarlada 12 uğur böceği vardır; artış değil, yakın bir değer söz konusudur.",
 "İlaçlanan tarlada bitki başına yalnız 3 uğur böceği vardır; en az bu tarladadır.",
 "Gen aktarılmış mısır tırtıllara karşı koruyucudur; ayrıca araştırma yalnız uğur böceklerini saymıştır."],
"Tabloda ilaçlanan normal tarlada bitki başına 3, ilaçlanmayan normal tarlada 12, gen aktarılmış mısır tarlasında 11 uğur böceği vardır. Böcek ilacı yararlı uğur böceklerini de azaltmıştır; gen aktarılmış mısır tarlasında ise sayı ilaçlanmayan tarlaya yakındır. Bu sonuç, ilaç kullanımının azalmasının yararlı böcekler açısından bir yarar olabileceğini gösterir; ancak yalnız bir canlı türü sayıldığı için bütün canlılar için genelleme yapılamaz.","P31")
# 32
q("olumsuz_kok","bağlam","kolay",
"Çok sevdiği yaşlı köpeği Karabaş'ı kaybetmek üzere olan Sinem, onu klonlatmayı düşünüyor. Ailesi, karar vermeden önce klonlamanın sağlayabileceklerini ve sorunlarını bir veteriner hekimle konuşmasını istiyor. Sinem görüşmeye giderken beklentilerini bir kâğıda yazıyor.\n\n**Sinem'in beklentilerinden hangisi gerçekçi <u>değildir</u>?**",
["Doğacak yavrunun Karabaş'ın öğrendiği komutları bilmesi","Doğacak yavrunun tüy renginin Karabaş'ınkine çok benzemesi","Yavru doğana kadar birçok denemenin başarısız olabilmesi","Yavruyu karnında taşıyacak başka bir köpeğe gerek duyulması"],
[None,"Klon, Karabaş'ın genetik kopyasıdır; tüy rengi genlerle ilgili olduğu için büyük benzerlik beklenir.",
 "Klonlamada embriyoların çoğu gelişemez; başarısız denemeler klonlamanın tartışılan bir sorunudur.",
 "Klon embriyo, bir taşıyıcı annenin rahminde gelişir; bu beklenti yöntemin gereğidir."],
"Klonlama yalnız genetik yapıyı kopyalar. Komutlar yaşam boyunca öğrenilir, genlerle aktarılmaz; bu yüzden yavru onları bilmez, yeniden eğitilmesi gerekir. Benzer tüy rengi, başarısız denemeler ve taşıyıcı anne ise klonlamanın gerçekleriyle uyumludur. Bu bilgi, evcil hayvan klonlamanın beklenen yararı sağlayıp sağlamayacağı tartışmasında önemlidir.",kurgu="KG3")
# 33
GEM["P33"]=("""A television debate studio, front view. Four panelists sit behind a long curved desk, each with a microphone and an identical blank name plate (no writing); behind them a large screen shows an image of a corn cob next to a DNA double helix. A moderator stands at the side holding cue cards. Panelists from left to right: an older farmer in a cap, a young woman scientist in a lab coat, a middle-aged man in a suit, and an elderly woman with glasses. All faces neutral and attentive. Studio lights, soft blue background. No text, no numbers, no logos.""",["Sunucu","K","L","M","N"])
q("gorus_degerlendirme","görselli","kolay",
"Gen aktarılmış mısırla ilgili bir televizyon tartışmasında dört konuşmacı şunları söylüyor:\n\nK: \"Bu mısır bana doğal gelmiyor, o yüzden kesinlikle zararlıdır.\"\nL: \"On yıllık bir çalışmada bu mısırla beslenen hayvanlarda sağlık sorunu gözlenmedi; ancak insanlar için daha uzun süreli çalışmalar gerekiyor.\"\nM: \"Komşum bu mısırdan yaptığı ekmeği yedikten sonra hastalandı.\"\nN: \"Bu konuda araştırma yapan bütün bilim insanları yanılıyor.\"\n\n**Fotoğraftaki konuşmacılardan hangisinin görüşü bilimsel bir kanıta dayanmaktadır?**",
["L","K","M","N"],
[None,"K'nin görüşü kişisel bir duyguya dayanır; \"doğal gelmemesi\" bir ürünün zararlı olduğunu kanıtlamaz.",
 "Tek bir kişinin hastalanması, hastalığın nedeninin mısır olduğunu göstermez; başka pek çok neden olabilir.",
 "N, bir kanıt sunmadan bütün araştırmaları reddetmektedir."],
"L, sistemli yapılmış uzun süreli bir çalışmanın sonucuna dayanmakta ve bu sonucun sınırını da (insanlar için daha uzun çalışmalar gerektiğini) belirtmektedir. K kişisel duygusuna, M tek bir olaya, N ise kanıtsız bir genellemeye dayanmaktadır. Biyoteknolojik ikilemler tartışılırken görüşlerin bilimsel kanıtlara dayanması gerekir.","P33")
# 34
CIZ["P34"]=venn(["Genin polenle yabani akraba bitkilere geçebilmesi","Yeni bir proteinin alerji yapabilmesi"],
                ["Tek tip bireylerin hastalıktan birlikte etkilenebilmesi","Uzun süreli etkilerin araştırılması"],
                ["Çok sayıda başarısız deneme yapılması","Bitkiye böceklere karşı dayanıklılık kazandırılması"],"Gen aktarılmış bitkiler","Hayvan klonlama")
q("hata_bulma","görselli","orta",
"Biyoteknoloji projesi hazırlayan Tuana, gen aktarılmış bitkilerle hayvan klonlamaya ilişkin tartışılan konuları bir Venn şemasında gruplamıştır. Her daireye yalnız o uygulamaya, kesişime ise iki uygulamaya ortak olan kaygılar yazılacaktır. Tuana yalnız bir ifadeyi yanlış yere yerleştirmiştir.\n\n**Şemadaki hata ve doğrusu hangi seçenekte verilmiştir?**",
["\"Bitkiye böceklere karşı dayanıklılık kazandırılması\" bir kaygı değil, gen aktarılmış bitkilerin yararıdır; şemaya yazılmamalıdır.",
 "\"Çok sayıda başarısız deneme yapılması\" kesişime yazılmalıdır; çünkü gen aktarımı hiç başarısız olmaz.",
 "\"Uzun süreli etkilerin araştırılması\" yalnız gen aktarılmış bitkiler dairesine yazılmalıdır.",
 "\"Tek tip bireylerin hastalıktan birlikte etkilenebilmesi\" yalnız hayvan klonlama dairesine yazılmalıdır."],
[None,"Başarısız denemelerin hayvan refahı açısından tartışılması klonlamayla ilgilidir; ifade doğru yerdedir.",
 "İki uygulamanın da uzun süreli etkileri araştırılmaktadır; kesişimde olması doğrudur.",
 "Aynı çeşidin geniş alanda ekilmesi de bitkilerde tek tipliğe yol açar; bu kaygı iki uygulamaya da ortaktır."],
"Gen aktarılmış bitkiler dairesindeki ifadeler (polenle gen geçişi, alerji) yalnız bu uygulamaya özgü kaygılardır. Kesişimdeki tek tiplik ve uzun süreli etkiler iki uygulama için de tartışılır; çok sayıda başarısız deneme ise klonlamaya özgüdür. \"Bitkiye böceklere karşı dayanıklılık kazandırılması\" ise klonlama dairesine yazılmıştır; oysa bu bir kaygı değil, gen aktarımının amacı ve yararıdır. Bu yüzden iki daireye de yazılmamalıdır.","P34")
# 35
GEM["P35"]=("""Close-up illustration of a cotton plant in a field with open white cotton bolls and green bolls. On different parts of the plant, several different small pests are clearly visible and drawn large enough to distinguish: a pinkish caterpillar boring into a green boll; a dense cluster of tiny green aphids on the underside of a leaf; several tiny white flies (whiteflies) on another leaf; a small brown plant bug on a stem. In the background, a farmer with a backpack sprayer stands at the field edge, sprayer lowered, looking at the plants. No text, no numbers, no labels.""",[])
q("varsayim","görselli","orta",
"Çiftçi Rıza Bey, tırtıllara karşı koruyucu madde üreten gen aktarılmış pamuk ekmiştir. Komşusuna \"Bu pamuğu ektiğim için artık tarlama hiç ilaç atmama gerek kalmayacak.\" diyor. Rıza Bey'in tarlasındaki bir pamuk bitkisi fotoğraftaki gibidir.\n\n**Rıza Bey'in düşüncesi, fotoğrafta da görülen durum göz önüne alındığında hangi varsayıma dayanmaktadır?**",
["Pamuğa zarar veren bütün canlıların aktarılan genden etkilendiği",
 "Gen aktarılmış pamuğun normal pamuktan daha çok su istediği",
 "Tırtılların pamuk bitkisine hiçbir zarar vermediği",
 "Aktarılan genin yalnız pamuğun çiçeklerinde çalıştığı"],
[None,"Su ihtiyacı, ilaç kullanımına gerek kalıp kalmayacağıyla ilgili değildir.",
 "Rıza Bey'in gen aktarılmış pamuğu ekme nedeni tırtılların pamuğa zarar vermesidir.",
 "Bu varsayım Rıza Bey'in düşüncesini desteklemez; tersine, bitkinin diğer bölümlerinin korunmadığını düşündürür."],
"Fotoğrafta pamuk bitkisinde tırtılın yanında yaprak bitleri, beyaz sinekler ve bir böcek de görülmektedir. Aktarılan gen yalnız tırtıllara karşı koruyucu bir madde ürettirir. Rıza Bey hiç ilaç gerekmeyeceğini düşündüğüne göre, pamuğa zarar veren bütün canlıların bu maddeden etkilendiğini varsaymaktadır. Oysa diğer zararlılarla mücadele gerekebilir.","P35")
# 36
q("deney_tasarimi","bağlam","kolay",
"Bir şirket, gen aktarılarak geliştirdiği domates çeşidinin normal domateslerden daha geç yumuşadığını, böylece daha az domatesin çöpe gittiğini iddia ediyor. Gıda mühendisliği öğrencisi Duygu, bu iddiayı sınamak için iki çeşidin oda sıcaklığında kaç günde yumuşadığını karşılaştıracaktır.\n\n**Duygu'nun deneyinde aşağıdakilerden hangisinin iki çeşit için de aynı tutulması <u>gerekmez</u>?**",
["Domateslerin yumuşadığı gün sayısı","Domateslerin toplandığı olgunluk düzeyi",
 "Domateslerin bekletildiği ortamın sıcaklığı","Her çeşitten kullanılan domates sayısı"],
[None,"Farklı olgunlukta toplanan domatesler farklı sürede yumuşar; olgunluk aynı tutulmalıdır.",
 "Sıcaklık yumuşama süresini etkiler; iki çeşit aynı sıcaklıkta bekletilmelidir.",
 "Her çeşitten eşit ve yeterli sayıda domates kullanılması sonucun güvenilirliğini artırır."],
"Deneyde değiştirilen değişken domatesin çeşidi, ölçülen (bağımlı) değişken ise domatesin kaç günde yumuşadığıdır. Bağımlı değişken deneyin sonucudur; aynı tutulmaz, ölçülür. Domateslerin olgunluk düzeyi, bekletildiği ortamın sıcaklığı ve kullanılan domates sayısı ise sonucu etkileyebileceği için iki çeşitte aynı tutulmalıdır.")
# 37
CIZ["P37"]=tab(["Saksı","Buğday çeşidi","Haftalık su (mL)","Toprak türü","Işık (saat/gün)"],
   [["K","Normal","100","Killi","12"],["L","Kuraklığa dayanıklı (gen aktarılmış)","100","Killi","12"],
    ["M","Kuraklığa dayanıklı (gen aktarılmış)","400","Kumlu","12"],["N","Normal","400","Kumlu","8"]],w=[6,24,10,10,10])
q("deney_tasarimi","tablolu","zor",
"Bir şirket, buğdaya kuraklığa dayanıklılık geni aktararak geliştirdiği çeşidin az suyla normal buğdaydan daha çok ürün verdiğini iddia ediyor. Tarım öğretmeni Halil Bey, bu iddiayı sınamak için dört saksı hazırlamıştır.\n\n**Şirketin iddiasını sınamak için hangi iki saksının ürünü karşılaştırılmalıdır?**",
["K ve L","L ve M","K ve N","M ve N"],
[None,"L ve M'de buğday çeşidi aynıdır; su miktarı ve toprak türü farklıdır.",
 "K ve N'de buğday çeşidi aynıdır; iddia iki çeşidin karşılaştırılmasını gerektirir.",
 "M ve N'de çeşit farklıdır ama ışık süresi de farklıdır ve su bol verilmiştir; iddia az suyla ilgilidir."],
"İddiada, az su koşulunda iki buğday çeşidinin ürün miktarı karşılaştırılmaktadır. Bu nedenle yalnız buğday çeşidi farklı olan, su miktarı az ve diğer koşulları (toprak türü, ışık süresi) aynı olan saksılar seçilmelidir. K ve L saksılarında yalnız buğday çeşidi farklıdır ve ikisine de haftada 100 mL su verilmektedir.","P37")
# 38
CIZ["P38"]=cizgi2([1998,2000,2002,2004,2006,2008],[[100,85,50,30,20,15],[10,12,25,45,70,90]],["Pamuk kurdu","Pamuk tahtakurusu"],"Yıl","Zararlı yoğunluğu\n(1998 = 100 kabul edilerek)",ylim=(0,130),gen=(5.6,3.2),leg="upper center")
q("neden_sonuc","grafikli","zor",
"Bir bölgede 1998'den itibaren tırtıllara karşı koruyucu gen aktarılmış pamuk ekilmeye başlanmış ve çiftçiler pamuk kurduna karşı ilaçlamayı büyük ölçüde bırakmıştır. Aktarılan genin ürettiği madde, pamuk tahtakurusu adlı başka bir zararlıyı etkilememektedir. İki zararlının tarlalardaki yoğunluğu grafikte gösterilmiştir (temsilî veriler).\n\n**Grafikteki pamuk tahtakurusu yoğunluğundaki değişimin en olası nedeni hangisidir?**",
["Önceden pamuk kurduna atılan ilaçlar tahtakurularını da öldürüyordu; ilaçlama azalınca tahtakuruları çoğalmıştır.",
 "Aktarılan gen, pamuk tahtakurularının daha hızlı ürmesine yol açmıştır.",
 "Pamuk kurtları tahtakurularıyla beslendiği için kurtlar azalınca tahtakuruları çoğalmıştır.",
 "Tahtakuruları gen aktarılmış pamuğu yiyerek ilaca dayanıklı hâle gelmiştir."],
[None,"Metinde aktarılan genin ürettiği maddenin tahtakurularını etkilemediği belirtilmiştir; üremelerini hızlandırdığına ilişkin bilgi yoktur.",
 "Pamuk kurtları bitkiyle beslenen tırtıllardır; tahtakurularıyla beslenmezler.",
 "Besinle alınan genler canlının genlerini değiştirmez; ayrıca ilaçlama azalmıştır."],
"Grafikte pamuk kurdu yoğunluğu 100'den 15'e düşerken pamuk tahtakurusu yoğunluğu 10'dan 90'a çıkmıştır. Çiftçiler pamuk kurduna karşı ilaçlamayı bıraktığında, aynı ilaçlardan etkilenen tahtakuruları da artık ölmemiş ve çoğalmıştır. Bu örnek, bir biyoteknoloji uygulamasının bir sorunu azaltırken başka bir sorunu ortaya çıkarabileceğini; bu nedenle etkilerin uzun süre izlenmesi gerektiğini gösterir.","P38")
# 39
CIZ["P39"]=tab(["Uygulama","Kimin kararıyla uygulanır?","Uygulamanın etkileri kimlere ulaşabilir?"],
   [["Bir hastaya gen tedavisi uygulanması","Hasta ya da velisinin onayıyla","Çoğunlukla yalnız hastaya"],
    ["Açık tarlaya gen aktarılmış bitki ekilmesi","Tarla sahibinin kararıyla","Komşu tarlalara, arılara, yabani bitkilere ve tüketicilere"]],w=[20,18,24])
q("karsilastirma","tablolu","orta",
"Bir bilim söyleşisinde konuşmacı Leman Hanım, iki biyoteknoloji uygulamasını tabloyla karşılaştırıyor. Ardından dinleyicilerden, etkilerin kararı veren kişiyle sınırlı kalıp kalmadığına bakarak yeni bir uygulamayı tablodaki örneklerden birine benzetmelerini istiyor.\n\n**Bu ölçüte göre hangi uygulama, tablodaki açık tarla örneğine daha çok benzer?**",
["Genleri değiştirilmiş sivrisineklerin bir gölün çevresine bırakılması","Bir hastanın akciğer hücrelerine sağlam gen aktarılması","Yetişkin bir kişinin kendi isteğiyle genetik test yaptırması","Yanık bir hastaya kendi hücrelerinden üretilen derinin nakledilmesi"],
[None,"Bu bir gen tedavisidir; tablodaki öteki örnekte olduğu gibi etkiler çoğunlukla hastayla sınırlı kalır.",
 "Testi kişi kendisi için yaptırır; çevredeki öteki canlılara yayılan bir etkisi yoktur.",
 "Nakledilen deri yalnız hastanın vücudunda kalır; komşulara ya da yabani canlılara ulaşmaz."],
"Tabloda gen tedavisinin etkileri çoğunlukla hastada kalırken açık tarladaki bitkinin etkileri komşu tarlalara, arılara ve yabani bitkilere ulaşabilir. Doğaya bırakılan sivrisinekler de çoğalıp yayılabilir ve kararı vermeyen insanları, öteki canlıları etkileyebilir. Bu tür uygulamalarda kararın toplumla birlikte tartışılması gerekir. Diğer seçeneklerde etki kararı veren kişiyle sınırlıdır.","P39",
kurgu="KG14",islev="Öğrenci iki uygulamanın etkilerinin kimlere ulaştığı bilgisini yalnız görselden alır.")
# 40
GEM["P40"]=("""Four square photo-style panels in a 2x2 grid, each clearly different. Panel 1: a hospital pharmacy shelf with small glass vials of clear medicine and an insulin pen, a stainless steel fermentation tank visible through a window behind. Panel 2: a rocky coastline after an oil spill with black oil on stones, and a worker spraying a liquid onto the rocks. Panel 3: a laundry room with a washing machine and a box of laundry detergent powder next to a pile of stained clothes. Panel 4: a farm field with tall green maize plants and healthy cobs, no visible pest damage. No text, no numbers, no logos, no labels on products.""",["1","2","3","4"])
q("siniflandirma","görselli","kolay",
"Fotoğraflarda biyoteknolojinin dört farklı uygulaması görülmektedir: (1) gen aktarılmış bakterilerle ilaç üretimi, (2) petrolü parçalayan bakterilerle kıyı temizliği, (3) mikroorganizmalardan elde edilen enzimlerle leke çıkaran deterjan üretimi, (4) böceklere dayanıklı mısır yetiştirilmesi.\n\n**Fotoğraflardaki uygulamalar, sağladıkları yararın alanına göre hangi seçenekte doğru eşleştirilmiştir?**",
["1: Sağlık - 2: Çevre - 3: Sanayi - 4: Tarım","1: Sağlık - 2: Tarım - 3: Sanayi - 4: Çevre",
 "1: Sanayi - 2: Çevre - 3: Sağlık - 4: Tarım","1: Çevre - 2: Sağlık - 3: Tarım - 4: Sanayi"],
[None,"Petrol temizliği doğal ortamın korunmasıyla, yani çevreyle ilgilidir; mısır yetiştirmek ise tarımdır.",
 "İlaç üretimi sağlıkla, deterjan üretimi sanayiyle ilgilidir.",
 "İlaç üretimi sağlıkla, petrol temizliği çevreyle ilgilidir; eşleştirmeler karışmıştır."],
"Gen aktarılmış bakterilerle ilaç üretimi hastalıkların tedavisine yöneliktir (sağlık). Petrolü parçalayan bakteriler kirlenen doğal ortamın temizlenmesini sağlar (çevre). Enzimli deterjan, fabrikalarda üretilen bir üründür (sanayi); böceklere dayanıklı mısır ise ürün verimini korur (tarım). Biyoteknoloji bu farklı alanlarda insanlara yarar sağlar.","P40")
# 41
GEM["P41"]=("""Two-panel illustration. Panel 1: in a rural Asian village, a small child sits at a low wooden table eating a bowl of plain white rice; the child's mother sits nearby; through the doorway, terraced rice paddies are visible. A small inset shows a child rubbing tired eyes in dim evening light. Panel 2: a scientist in a greenhouse holds two small bowls side by side: one of ordinary white rice grains and one of golden-yellow rice grains; young rice plants grow in trays behind. No text, no numbers, no labels.""",["Beyaz pirinç","Sarı pirinç"])
q("deney_tasarimi","görselli","kolay",
"A vitamini eksikliği gece görmeyi zorlaştırır. Temel besini pirinç olan bir köyde, A vitamini öncülü üreten gen aktarılmış pirincin çocuklara gerçekten yarar sağlayıp sağlamadığı araştırılacaktır. Araştırma ekibi, köydeki çocukları benzer özellikte iki gruba ayırıyor ve her gruba görseldeki pirinçlerden yalnız birini yedirecektir.\n\n**Ekip, pirincin yararı hakkında karar vermek için hangi veriyi toplamalıdır?**",
["İki gruptaki çocukların altı ay sonraki kan A vitamini düzeyini","Yalnız sarı pirinç yiyen gruptaki çocukların boy uzunluğunu","İki gruptaki çocukların hangi pirincin rengini beğendiğini","Beyaz ve sarı pirinç tarlalarından alınan ürün miktarını"],
[None,"Boy uzunluğu A vitamini eksikliğini göstermez; ayrıca beyaz pirinç yiyen grupla karşılaştırma yapılmamıştır.",
 "Renk beğenisi pirincin yenip yenmeyeceğini etkileyebilir ama vitamin eksikliğinin azaldığını göstermez.",
 "Ürün miktarı çiftçinin kazancıyla ilgilidir; çocukların sağlığındaki değişim hakkında bilgi vermez."],
"Beklenen yarar, çocuklarda A vitamini eksikliğinin azalmasıdır. Bunu görmek için sarı pirinç yiyen grupla beyaz pirinç yiyen grubun kanındaki A vitamini düzeyi karşılaştırılmalıdır. Sarı pirinç yiyen grupta düzey belirgin biçimde yükselirse yarar verilerle desteklenmiş olur. B seçeneği hem yanlış özelliği ölçer hem de karşılaştırma grubunu dışarıda bırakır.","P41",
kurgu="KG9",islev="Öğrenci gruplara verilecek iki pirinç türü bilgisini yalnız görselden alır.")
# 42
q("gorus_degerlendirme","bağlam","zor",
"Bir öğrenci münazarada şu akıl yürütmeyi kullanıyor: \"Doğal olmayan her şey zararlıdır. Gen aktarılmış ürünler doğal değildir. Öyleyse gen aktarılmış ürünler zararlıdır.\"\n\n**Aşağıdakilerden hangisi bu akıl yürütmenin ilk cümlesinin yanlış olduğunu gösteren bir örnektir?**",
["Laboratuvarda üretilen pek çok ilacın hastaların hayatını kurtarması",
 "Gen aktarılmış bazı ürünlerin uzun süreli etkilerinin hâlâ araştırılıyor olması",
 "Bazı tüketicilerin gen aktarılmış ürünleri satın almak istememesi",
 "Gen aktarılmış ürünlerin bazı ülkelerde satışının yasak olması"],
[None,"Etkilerin araştırılıyor olması, doğal olmayan her şeyin zararlı olduğu fikrini çürütmez.",
 "Tüketici tercihleri bir görüştür; ilk cümlenin doğru ya da yanlış olduğunu göstermez.",
 "Yasaklar ülkelerin kararlarıdır; doğal olmayan her şeyin zararlı olduğunu ne kanıtlar ne de çürütür."],
"Akıl yürütmenin ilk cümlesi \"doğal olmayan her şeyin zararlı\" olduğunu ileri sürmektedir. Bu genellemeyi çürütmek için doğal olmayan ama zararlı da olmayan bir örnek yeterlidir. Laboratuvarda üretilen ilaçlar doğal değildir ama hastalara yarar sağlar. Bu nedenle bir ürünün güvenli olup olmadığı \"doğal\" olup olmadığına göre değil, bilimsel araştırmalarla belirlenmelidir.")
# 43
CIZ["P43"]=cizgi2([2012,2014,2016,2018,2020,2022],[[0.5,1.5,4,12,26,40]],[""],"Yıl","Genetik test yaptıran kişi\nsayısı (milyon)",ylim=(0,45),gen=(5.6,3.1))
q("veri_yorumlama","grafikli","orta",
"Kişilerin DNA'sını inceleyerek bazı hastalıklara yatkınlıklarını gösteren genetik testlerin fiyatı yıllar içinde düşmüştür. Dünya genelinde bu testleri yaptıran kişilerin sayısı grafikte gösterilmiştir (temsilî veriler).\n\n**Grafikteki değişim göz önüne alındığında aşağıdaki tartışma konularından hangisinin öneminin arttığı söylenebilir?**",
["Kişilerin genetik bilgilerinin gizliliğinin korunması",
 "Gen aktarılmış bitkilerin polenlerinin yayılması",
 "Klonlanan hayvanların yaşam süreleri",
 "Biyoyakıt üretiminin besin fiyatlarına etkisi"],
[None,"Grafik genetik testlerle ilgilidir; bitki polenleriyle ilgili bir veri içermez.",
 "Grafik insanların genetik testleriyle ilgilidir; klonlamayla ilişkisi yoktur.",
 "Grafikte biyoyakıt ya da besin fiyatlarına ilişkin bir veri yoktur."],
"Grafikte genetik test yaptıran kişi sayısı 2012'de yaklaşık 0,5 milyon iken 2022'de 40 milyona çıkmıştır. Ne kadar çok kişinin genetik bilgisi kayıtlara geçerse bu bilgilerin izinsiz kullanılması, örneğin sigorta şirketleri ya da işverenler tarafından ayrımcılık yapılması olasılığı o kadar çok tartışılır. Bu nedenle genetik bilgilerin gizliliğinin korunması giderek daha önemli hâle gelmektedir.","P43")
# 44
q("varsayim","bağlam","zor",
"Kalıtsal bir kan hastalığı olan Efe'nin ailesine doktor, iki tedavi seçeneğini anlatıyor: Birincisi ömür boyu her ay hastanede kan nakli yapılması, ikincisi ise çok pahalı ama tek bir kez uygulanan gen tedavisidir. Efe'nin babası \"Gen tedavisi ilk başta pahalı olsa da uzun vadede daha ucuza gelir.\" diyor.\n\n**Babanın bu sonuca varabilmesi için hangi varsayımı kabul etmesi gerekir?**",
["Tek bir gen tedavisi uygulamasının etkisinin yıllarca sürecek olması",
 "Kan naklinin hiçbir yan etkisinin olmaması",
 "Gen tedavisinin bütün hastalıkları iyileştirebilmesi",
 "Kan nakli için hastaneye gitmenin zaman almaması"],
[None,"Kan naklinin yan etkisi olup olmaması, maliyetle ilgili bu sonuca dayanak değildir.",
 "Baba yalnız Efe'nin hastalığı için bir sonuca varmaktadır; bütün hastalıklar için genelleme yapmasına gerek yoktur.",
 "Bu varsayım, sonucu desteklemez; tersine kan naklini daha uygun gösterir."],
"Baba, tek seferlik yüksek maliyeti ömür boyu sürecek aylık kan nakli masraflarıyla karşılaştırmaktadır. Gen tedavisinin uzun vadede daha ucuz olabilmesi için tek uygulamanın etkisinin uzun yıllar sürmesi gerekir; etkisi kısa sürerse tedavi tekrarlanmak zorunda kalınabilir. Gen tedavilerinin etkisinin ne kadar sürdüğü hâlâ izlenmektedir; bu da tartışılan konulardandır.")
# 45
CIZ["P45"]=tab(["Tarla","Yabani akraba bitkilere uzaklık","Organik tarım yapılan tarlalara uzaklık"],
   [["1","500 m","3 km"],["2","4 km","800 m"],["3","3 km","5 km"],["4","200 m","200 m"]],w=[6,20,20])
q("karar_tasarim","tablolu","zor",
"Bir araştırma enstitüsü, gen aktarılmış bir kolza çeşidini açık bir tarlada denemek istiyor. Biyogüvenlik kurulu, polen yoluyla genin yayılma riskini azaltmak için deneme tarlasının hem kolzanın yabani akraba bitkilerinden hem de organik tarım yapılan tarlalardan en az 2 km uzakta olmasını şart koşuyor.\n\n**Kurulun şartını karşılayan tarla ve bu şartın gerekçesi hangi seçenekte doğru verilmiştir?**",
["3. tarla; polen uzak mesafeye daha az ulaştığı için genin yabani bitkilere ve organik ürünlere geçme olasılığı azalır.",
 "1. tarla; organik tarlalara uzak olduğu için yabani bitkilere yakın olması sorun oluşturmaz.",
 "2. tarla; yabani bitkilere uzak olduğu için organik tarlalara yakın olması sorun oluşturmaz.",
 "4. tarla; iki alana da yakın olduğu için etkiler daha kolay gözlemlenebilir."],
[None,"1. tarla yabani akraba bitkilere yalnız 500 m uzaktadır; şartın ilk bölümünü karşılamaz.",
 "2. tarla organik tarlalara 800 m uzaktadır; şart iki uzaklığın da en az 2 km olmasını ister.",
 "Kurulun amacı yayılma riskini azaltmaktır; iki alana da 200 m uzaklık bu riski artırır."],
"Kurulun şartı, iki uzaklığın da en az 2 km olmasıdır. 1. tarla yabani bitkilere (500 m), 2. tarla organik tarlalara (800 m), 4. tarla ise iki alana da (200 m) çok yakındır. Yalnız 3. tarla yabani bitkilere 3 km, organik tarlalara 5 km uzaktadır. Polen rüzgâr ve böceklerle taşınır ama uzaklık arttıkça ulaşan polen miktarı azalır; böylece genin yayılma olasılığı düşer.","P45")
# 46
q("model_benzetme","uzun şıklı","kolay",
"Fen öğretmeni Ayten Hanım, biyoteknoloji ünitesinin son dersinde şu benzetmeyi yapıyor: \"Biyoteknoloji bir bıçağa benzer. Bıçakla ekmek de kesilebilir, birisi de yaralanabilir. Önemli olan, onu kimin, nasıl ve hangi amaçla kullandığıdır.\"\n\n**Öğretmenin benzetmesiyle anlatmak istediği düşünce en iyi hangi seçenekte ifade edilmiştir?**",
["Bir biyoteknoloji uygulamasının yararlı ya da zararlı olması, nasıl ve hangi amaçla kullanıldığına bağlı olabilir.",
 "Biyoteknoloji uygulamaları bıçak gibi tehlikeli olduğu için tamamen yasaklanmalıdır.",
 "Biyoteknoloji uygulamalarının hepsi, bıçakla ekmek kesmek gibi her zaman yararlıdır.",
 "Biyoteknoloji uygulamalarını yalnız mutfakta çalışan kişiler kullanabilir."],
[None,"Benzetmede bıçağın yararlı kullanımından da söz edilmektedir; tamamen yasaklama önerilmemektedir.",
 "Benzetmede bıçakla birinin yaralanabileceği de belirtilmiştir; her zaman yararlı olduğu söylenmemektedir.",
 "Benzetmedeki mutfak örneği yalnız bir örnektir; uygulamayı kimlerin kullanacağını belirtmez."],
"Öğretmen, bıçağın hem yararlı hem zararlı amaçlarla kullanılabileceğini hatırlatarak biyoteknolojinin de iki yönü olduğunu anlatmaktadır. Bir uygulamanın sonuçları, onu kimin, nasıl ve hangi amaçla kullandığına göre değişebilir. Bu nedenle biyoteknolojik ikilemlerde uygulamaların tamamen kabul edilmesi ya da reddedilmesi yerine yarar ve zararları birlikte değerlendirilerek kurallar belirlenir.")
# 47
CIZ["P47"]=tab(["Grup","Etiketleme olmalı (%)","Etiketleme gerekmez (%)","Fikrim yok (%)"],
   [["Çiftçiler (200 kişi)","70","20","10"],["Doktorlar (100 kişi)","85","10","5"],["Öğrenciler (300 kişi)","60","15","25"]],w=[18,12,12,10])
q("veri_yorumlama","tablolu","orta",
"Bir araştırma şirketi, \"Gen aktarılmış bileşen içeren gıdaların ambalajında bu durum belirtilmeli mi?\" sorusunu üç gruba sormuştur. Sonuçlar tabloda yüzde olarak verilmiştir (temsilî veriler).\n\n**Tablodaki verilere göre aşağıdakilerden hangisi söylenebilir?**",
["Üç grupta da katılımcıların yarısından fazlası etiketlemeyi istemektedir.",
 "Etiketleme olmalı diyen kişi sayısı en fazla doktorlardadır.",
 "Öğrencilerin çoğunun bu konuda herhangi bir fikri yoktur.",
 "Çiftçilerin çoğu etiketlemenin gerekmediğini düşünmektedir."],
[None,"Doktorların %85'i 85 kişidir; öğrencilerin %60'ı 180, çiftçilerin %70'i 140 kişidir. Kişi sayısı en fazla öğrencilerdedir.",
 "Öğrencilerin yalnız %25'inin fikri yoktur; çoğunluk değildir.",
 "Çiftçilerin %70'i etiketleme olmalı demiştir; gerekmez diyenler %20'dir."],
"Etiketleme olmalı diyenler çiftçilerde %70, doktorlarda %85, öğrencilerde %60'tır; üç grupta da yarıdan fazladır. Yüzde en yüksek doktorlarda olsa da kişi sayısı en fazla öğrencilerdedir (300 kişinin %60'ı 180 kişi). Bu tür anketler toplumun görüşünü gösterir ve etiketleme gibi düzenlemelere yön verebilir; ancak ürünlerin güvenliği hakkında bilgi vermez.","P47")
# 48
CIZ["P48"]=diyalog([("Bora","İnsan klonlama birçok ülkede yasaklanmıştır; çünkü kişinin benzersizliği ve hakları konusunda etik sorunlar doğurur."),
                    ("Melis","Bir insanın klonu, kopyalandığı kişiyle aynı yaşta, yetişkin olarak doğar."),
                    ("Arda","Hayvan klonlamada denemelerin çoğu başarısız olur; bu durum hayvan refahı açısından tartışılır.")])
q("gorus_degerlendirme","görselli","kolay",
"Okul gazetesi klonlama konusunda bir dosya hazırlıyor ve üç öğrencinin görüşüne yer veriyor. Gazetenin danışman öğretmeni, baskıdan önce görüşleri bilimsel doğruluk bakımından denetliyor.\n\n**Konuşma balonlarındaki görüşlerden hangisi bilimsel bir yanılgı içermektedir?**",
["Melis'in görüşü","Bora'nın görüşü","Arda'nın görüşü","Bora ve Arda'nın görüşleri"],
[None,"Bora, insan klonlamanın yasaklanma gerekçesini doğru biçimde açıklamaktadır.",
 "Klonlama denemelerinin çoğunun başarısız olduğu bilinmektedir; Arda'nın görüşü doğrudur.",
 "Bora ve Arda'nın görüşleri bilimsel bilgilerle ve gerçek tartışmalarla uyumludur."],
"Klonlama, kopyalanan bireyin genetik kopyasını oluşturur; ancak klon bir embriyodan gelişir ve bebek olarak doğar. Bu nedenle klon, kopyalandığı kişiden yaşça küçüktür; Melis'in görüşü bilimsel bir yanılgıdır. Bora insan klonlamanın etik boyutunu, Arda ise hayvan klonlamanın hayvan refahıyla ilgili tartışmasını doğru biçimde belirtmiştir.","P48")
# 49
GEM["P49"]=("""Laboratory bench illustration showing three identical clear glass jars side by side, each half-filled with seawater and sand, shown at two moments: the top row is the starting state and the bottom row is the state two weeks later (a small sun-and-moon cycle icon between the rows suggests time passing). Top row: all three jars have an equally thick black oil layer floating on the water. Bottom row: jar 1 still has a thick black oil layer; jar 2 has a thinner oil layer; jar 3 is almost clear with only a few small oil droplets. A pipette and a petri dish with bacterial colonies lie on the bench. No text, no numbers, no labels.""",["1","2","3"])
q("deney_yorumlama","görselli","orta",
"Bir laboratuvarda üç kavanoza eşit miktarda deniz suyu ve petrol konmuştur. 1. kavanoza bakteri eklenmemiş; 2. kavanoza petrolü parçalayabilen doğal bakteriler, 3. kavanoza ise petrolü daha hızlı parçalaması için gen aktarılmış bakteriler eklenmiştir. Kavanozların başlangıçta ve iki hafta sonraki görünüşü görseldeki gibidir.\n\n**Bu sonuçlar ve gen aktarılmış bakterilerin denizde kullanılması hakkında hangi değerlendirme en uygundur?**",
["Petrolü en hızlı gen aktarılmış bakteriler parçalamıştır; ama denizdeki canlılara etkileri de araştırılmalıdır.",
 "Petrolü en hızlı gen aktarılmış bakteriler parçaladığına göre bakteriler hemen denize bırakılmalıdır.",
 "Petrolü doğal bakteriler, gen aktarılmış bakterilerden daha hızlı ve daha tam parçalamıştır.",
 "Bakteri eklenmeyen kavanozda da petrol iki hafta içinde tamamen kaybolmuştur."],
[None,"Laboratuvar sonucu deniz ortamındaki diğer canlılar üzerindeki etkileri göstermez; araştırma yapılmadan karar verilmemelidir.",
 "Görselde 3. kavanozdaki petrol 2. kavanozdakinden çok daha azdır; gen aktarılmış bakteriler daha hızlıdır.",
 "1. kavanozdaki petrol tabakası iki hafta sonra da kalındır."],
"Görselde iki hafta sonra 1. kavanozda petrol tabakası hâlâ kalın, 2. kavanozda incelmiş, 3. kavanozda ise neredeyse yok olmuştur. Bu, gen aktarılmış bakterilerin laboratuvarda petrolü en hızlı parçaladığını gösterir. Ancak denizde başka canlılar ve farklı koşullar bulunur; bakterilerin bu canlılarla etkileşimi ve kontrolsüz çoğalıp çoğalmayacağı araştırılmadan doğaya bırakılmaları risk oluşturabilir.","P49")
# 50
CIZ["P50"]=tab(["Özellik","Yerel tohum","Gen aktarılmış tohum"],
   [["Dekar başına ortalama verim","300 kg","420 kg"],["Sezon başına böcek ilacı gideri","Yüksek","Düşük"],
    ["Tohum gideri","Çiftçi kendi tohumunu saklar, her yıl satın almaz","Her yıl şirketten yeniden satın alınmalıdır"],
    ["Yetiştirilen çeşit sayısı","Bölgede çok sayıda çeşit","Bölgede tek bir çeşit"]],w=[20,20,22])
q("karsilastirma","tablolu","zor",
"Mardin'de pamuk yetiştiren Sevgül Hanım, gelecek yıl yerel tohum mu yoksa gen aktarılmış tohum mu ekeceğine karar vermek için ziraat odasından aldığı bilgileri tabloya yazmıştır.\n\n**Tablodaki bilgilere göre hangi değerlendirme iki seçeneğin yararlarını ve olası zararlarını birlikte yansıtmaktadır?**",
["Gen aktarılmış tohum daha verimlidir ve daha az ilaç gerektirir; ancak her yıl satın alma zorunluluğu ve çeşit azlığı dezavantaj olabilir.",
 "Yerel tohumun hiçbir dezavantajı yoktur; gen aktarılmış tohum bütün yönlerden daha kötüdür.",
 "Gen aktarılmış tohum, verim dışındaki bütün özelliklerde de yerel tohumdan daha avantajlıdır.",
 "İki tohum arasında yalnız verim bakımından fark vardır; diğer özellikler aynıdır."],
[None,"Tabloya göre yerel tohumun verimi daha düşük, ilaç gideri daha yüksektir; bunlar dezavantajdır.",
 "Gen aktarılmış tohumun her yıl satın alınması ve bölgede tek çeşit olması dezavantajdır.",
 "Tabloda iki tohum ilaç gideri, tohum gideri ve çeşit sayısı bakımından da farklıdır."],
"Tabloya göre gen aktarılmış tohumun verimi (420 kg) yerel tohumdan (300 kg) yüksek, ilaç gideri ise düşüktür; bunlar yararlarıdır. Buna karşılık her yıl yeniden satın alınması gerekir ve bölgede tek bir çeşidin yetiştirilmesi genetik çeşitliliği azaltabilir. Sevgül Hanım'ın kararı, bu yarar ve zararları kendi koşullarına göre birlikte değerlendirmesini gerektirir.","P50")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P51"]=("""Classroom science setup on a wooden table: six identical clear plastic plant pots filled with dark moist soil, arranged in two rows of three. In each pot, a few young chickpea seedlings grow; on the soil surface of each pot, small pieces of dried plant leaves and stems are scattered (crop residue). Several pink earthworms are visible through the transparent sides of the pots, burrowing in the soil. Next to the pots: a measuring cylinder with water, a small digital scale, a ruler, and a pair of gloves. No text, no numbers, no labels.""",[])
o("deney_tasarimi","zor",
"Kuraklığa dayanıklılık geni aktarılmış bir nohut çeşidinin hasattan sonra tarlada kalan sap ve yaprakları toprağa karışmaktadır. Bir çevre kulübü, bu bitki artıklarının toprağın verimliliği için önemli olan solucanları etkileyip etkilemediğini araştırmak istiyor. Kulüp, görseldeki malzemeleri hazırlamıştır. Görsel, saksıların genel görünüşünü gösterir; toprağa karıştırılacak artığın türünü ve miktarını siz belirleyeceksiniz.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Gen aktarılmış nohut artıkları karıştırılan topraktaki solucanların sayısı ve kütlesi, normal nohut artıkları karıştırılan topraktakinden farklı (daha az) olur.",2,
  "Bitki artığı ile solucanlar arasında ilişki kurup ölçülecek sonucu (sayı, kütle ya da hayatta kalma) belirtmeyen hipotez 1 puan."),
 ("Deneyin bağımsız değişkenini, bağımlı değişkenini ve en az iki kontrol edilen değişkenini yazınız.","Bağımsız: Toprağa karıştırılan bitki artığının türü (gen aktarılmış nohut / normal nohut / artık yok). Bağımlı: Belirli süre sonra yaşayan solucan sayısı ya da solucanların toplam kütlesi. Kontrol edilen: Toprak türü ve miktarı, su miktarı, sıcaklık, başlangıçtaki solucan sayısı ve büyüklüğü, artık miktarı.",3,
  "Üç değişken türünden ikisini doğru yazan cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
 ("Deneyin adımlarını yazınız ve neden üç grup kullanılması gerektiğini açıklayınız.","1) Altı saksıya aynı toprak konur; ikişer saksı üç gruba ayrılır. 2) Birinci gruba gen aktarılmış nohut artığı, ikinciye aynı miktarda normal nohut artığı karıştırılır, üçüncüye artık konmaz. 3) Her saksıya aynı büyüklükte 10 solucan bırakılır, aynı miktarda sulanır ve aynı sıcaklıkta tutulur. 4) Dört hafta sonra solucanlar sayılıp tartılır. Normal nohut grubu, etkinin genel olarak bitki artığından mı, aktarılan genden mi kaynaklandığını ayırt etmeyi; artıksız grup ise ortamın kendi etkisini görmeyi sağlar.",3,
  "Adımları kontrol grubuyla doğru yazıp üç grubun gerekçesini açıklamayan cevap 2 puan; kontrol grubu olmadan yalnız gen aktarılmış artıkla deney kuran cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=diyalog([("Aslı","Klonlamayla nesli tükenmiş türleri geri getirmek, insanların yok ettiği canlılar için bir sorumluluktur."),
                    ("Tolga","Yaşayacağı doğal ortam ve aynı türden eşleri olmadan doğan tek bir hayvan uzun yaşayamaz; bu para ve emek önce nesli tükenmekte olan türlerin ortamlarını korumaya harcanmalı."),
                    ("İrem","Dondurulmuş hücrelerden klon elde edilebiliyorsa, hiç olmazsa bilimsel bilgi kazanmak için denenmelidir.")])
o("gorus_degerlendirme","orta",
"Pireneler'de yaşayan bir dağ keçisi türünün son bireyi 2000 yılında öldü. Bilim insanları bu keçiden önceden dondurdukları hücrelerle 2003'te bir klon elde etti; ancak yavru doğumdan birkaç dakika sonra akciğer sorunu nedeniyle öldü. Bu olay, \"Nesli tükenmiş türler klonlamayla geri getirilmeli mi?\" tartışmasını başlattı. Bir sınıfta üç öğrencinin görüşü konuşma balonlarında verilmiştir.",
[("Öğrencilerin görüşlerinden klonlamanın yararlı yönünü vurgulayanları ve olası sorunlarına dikkat çekeni belirtiniz.","Yararlı yönünü Aslı (sorumluluk, türü geri getirme) ve İrem (bilimsel bilgi kazanma) vurgulamaktadır. Olası sorunlara Tolga dikkat çekmektedir (doğal ortam ve eş yokluğu, kaynakların başka korumadan alınması).",2,
  "Üç öğrenciden ikisini doğru sınıflandıran cevap 1 puan."),
 ("Metindeki dağ keçisi örneği, Tolga'nın görüşünü hangi yönüyle destekler? Açıklayınız.","Klonlanan yavru yalnız birkaç dakika yaşamıştır; klonlama denemelerinin çoğu başarısız olur. Ayrıca tek bir birey doğsa bile türün devam edebilmesi için eşlere ve uygun bir yaşam alanına ihtiyaç vardır.",2,
  "Yalnız yavrunun kısa yaşadığını yazıp bunu Tolga'nın görüşüyle ilişkilendirmeyen cevap 1 puan."),
 ("Bu tartışmada yakın olduğunuz görüşü, en az bir yararı ve bir olası zararı birlikte değerlendirerek gerekçelendiriniz.","Örnek: Klonlama çalışmalarının bilimsel bilgi için sürdürülmesini ama nesli tükenmekte olan türlerin yaşam alanlarını korumanın öncelikli olmasını savunurum; çünkü klonlama bilgi sağlar ama başarı oranı düşüktür ve yaşam alanı yoksa klonlanan hayvan yaşayamaz.",3,
  "Herhangi bir tarafı seçen ve hem bir yarar hem bir olası zarar belirterek gerekçelendiren cevap 3 puan; yalnız bir yönü (yalnız yarar ya da yalnız zarar) gerekçe gösteren cevap 2 puan; gerekçesiz taraf seçen cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=cizgi2([2002,2004,2006,2008,2010],[[5,25,55,80,90],[40,32,20,12,10]],["Gen aktarılmış pamuk ekilen alan (%)","Böcek ilacından zehirlenen çiftçi sayısı (bin kişi)"],"Yıl","Değer",ylim=(0,115),gen=(5.6,3.2),leg="upper left")
o("veri_yorumlama","orta",
"Bir ülkede tırtıllara karşı koruyucu gen aktarılmış pamuğun yaygınlaşması ile böcek ilacından zehirlenen çiftçi sayısı yıllara göre grafikte gösterilmiştir (temsilî veriler).",
[("Grafikteki iki değişkenin 2002-2010 arasında nasıl değiştiğini değerlendiriniz.","Gen aktarılmış pamuk ekilen alan %5'ten %90'a çıkmış, böcek ilacından zehirlenen çiftçi sayısı 40 binden 10 bine düşmüştür. Biri artarken diğeri azalmıştır.",2,
  "İki değişkenin değişim yönünü doğru yazıp grafikteki değerleri kullanmayan cevap 1 puan."),
 ("Zehirlenmelerdeki azalmanın gen aktarılmış pamukla ilişkisi ne olabilir? Bu ilişkiyi biyoteknolojinin bir yararı olarak açıklayınız.","Gen aktarılmış pamuk tırtıllara karşı kendini koruduğu için çiftçiler daha az böcek ilacı kullanmıştır. İlaçla daha az temas eden çiftçilerde zehirlenmeler azalmıştır; bu, insan sağlığı açısından bir yarardır.",2,
  "Daha az ilaç kullanıldığını belirtip zehirlenmeyle bağlantıyı kurmayan cevap 1 puan."),
 ("Bu grafiğe bakarak \"Zehirlenmelerin azalmasının tek nedeni gen aktarılmış pamuktur.\" denilebilir mi? Gerekçenizi ve bu sonucu güçlendirmek için hangi ek veriye ihtiyaç olduğunu yazınız.","Denilemez; aynı yıllarda çiftçilere koruyucu eldiven ve maske kullanımı öğretilmiş ya da daha az zararlı ilaçlar çıkmış olabilir. Normal pamuk eken ve gen aktarılmış pamuk eken çiftçilerin aynı yıllardaki zehirlenme oranlarının karşılaştırılması gerekir.",3,
  "\"Denilemez\" deyip başka bir etken örneği veren ama ek veri önermeyen cevap 2 puan; yalnız \"denilemez\" yazan cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=tab(["Uygulama","Canlının bulunduğu yer","Doğaya yayılma olasılığı"],
   [["1. Gen aktarılmış bakterilerle insülin üretimi","Kapalı çelik üretim tankları",""],
    ["2. Gen aktarılmış mısırın tarlada yetiştirilmesi","Açık tarla",""],
    ["3. Gen aktarılmış sivrisineklerin doğaya bırakılması","Doğal ortam",""]],w=[24,18,14])
o("karsilastirma","kolay",
"Biyogüvenlik dersinde öğretmen, üç biyoteknoloji uygulamasını gen aktarılmış canlının bulunduğu yer bakımından karşılaştıran bir tablo hazırlamış ve son sütunu boş bırakmıştır.",
[("Tablonun son sütununu \"düşük\", \"orta\" ve \"yüksek\" ifadeleriyle doldurunuz.","1: Düşük. 2: Orta. 3: Yüksek.",2,
  "İki uygulamayı doğru eşleştiren cevap 1 puan."),
 ("Yaptığınız sıralamanın gerekçesini canlının bulunduğu yerle ilişkilendirerek açıklayınız.","Bakteriler kapalı tanklarda tutulduğu için dışarıya çıkmaları zordur. Mısır açık tarladadır; bitki yerinden hareket etmez ama poleni rüzgâr ve böceklerle taşınabilir. Sivrisinekler doğrudan doğaya bırakılır ve uçarak yayılır.",3,
  "Üç uygulamadan ikisinin gerekçesini doğru açıklayan cevap 2 puan; birini açıklayan cevap 1 puan."),
 ("Doğaya yayılma olasılığı yüksek olan bir uygulama için alınabilecek bir biyogüvenlik önlemi öneriniz.","Örnek: Sivrisinekler önce kapalı ve küçük bir alanda denenir; bırakıldıktan sonra bölgedeki diğer canlılar düzenli olarak izlenir. Bırakılan sivrisineklerin yavrularının erişkin olamaması sağlanarak yayılma sınırlanır.",2,
  "Uygulamayla ilgili ama genel bir öneri (\"dikkat edilmeli\" gibi) yazan cevap 1 puan.")],"P54")
# O5
GEM["P55"]=("""Historical-style illustration set in mid-19th-century rural Ireland. Left half: a potato field where all the potato plants have blackened, wilted, collapsed leaves; a worried farming family in period clothing (shawl, cap) kneels and digs up potatoes that are dark and rotten. Right half: a close-up still life of a basket of potatoes that are all identical in shape, size and colour, beside one potato cut in half showing brown rotten flesh. Muted earthy colours, overcast sky. No text, no numbers.""",[])
o("neden_sonuc","orta",
"1845-1849 yılları arasında İrlanda'da patates bitkilerinin yapraklarını ve yumrularını çürüten bir hastalık yayıldı. O dönemde halkın temel besini olan patatesin büyük kısmı, yumrularından çoğaltılan tek bir çeşitti. Hastalık birkaç yıl içinde ülkedeki patates üretiminin büyük bölümünü yok etti ve büyük bir kıtlık yaşandı.",
[("Patateslerin yumrularından çoğaltılmasının, bitkilerin genetik yapısı bakımından nasıl bir sonuç doğurduğunu yazınız.","Yumrularla çoğaltılan bitkiler, ana bitkinin genetik kopyasıdır; yani aynı çeşidin bütün patatesleri genetik olarak birbirinin aynısıdır.",2,
  "\"Aynı olur\" deyip bunun genetik yapıyla ilişkisini kurmayan cevap 1 puan."),
 ("Hastalığın bu kadar hızlı ve geniş bir alanda etkili olmasının nedenini açıklayınız.","Bütün bitkiler genetik olarak aynı olduğu için hastalığa karşı hiçbirinde farklı bir dayanıklılık yoktu. Hastalık bir bitkiyi etkileyebildiğine göre hepsini etkileyebildi.",3,
  "Genetik çeşitliliğin azlığından söz edip hastalığın bütün bitkileri etkileyebilmesiyle ilişkilendirmeyen cevap 2 puan; yalnız \"hastalık bulaşıcıydı\" diyen cevap 1 puan."),
 ("Bu tarihî olaydan, günümüzde geniş alanlara tek bir gen aktarılmış ya da klonlanmış çeşit yetiştirilmesi için çıkarılabilecek bir dersi, bir önlemle birlikte yazınız.","Geniş alanlarda tek bir çeşit yetiştirmek genetik çeşitliliği azaltır ve yeni bir hastalık karşısında bütün üretimi tehlikeye atabilir. Bu nedenle farklı çeşitler birlikte yetiştirilmeli ve yerel çeşitler korunmalıdır.",2,
  "Tek çeşidin riskini belirtip bir önlem önermeyen cevap 1 puan.")],"P55")
# O6 — çözüm tasarımı
CIZ["P56"]=tab(["No","Olası sorun"],[["1","Kafeslerdeki ağ yırtılırsa balıklar denize kaçabilir."],["2","Kaçan balıklar yabani balıklarla çiftleşirse aktarılan gen yabani topluluğa geçebilir."],
   ["3","Tüketiciler satın aldıkları balığın gen aktarılmış olup olmadığını bilemeyebilir."],["4","Balıkların uzun süreli tüketiminin etkileri hakkında yeterli veri yoktur."]],w=[4,56])
o("cozum_tasarimi","zor",
"Bir kıyı kasabasında, normalden hızlı büyüyen gen aktarılmış bir balık türünün yetiştirilmesi için çiftlik kurulması planlanıyor. Çiftlik kasabaya iş ve gelir sağlayacaktır; ancak kasaba halkının tabloda yazılı kaygıları vardır. Belediye, senden bu kaygıları azaltacak bir plan hazırlamanı istiyor.",
[("1 ve 2 numaralı sorunları birlikte azaltacak iki önlem öneriniz ve her önlemin hangi sorunu nasıl azalttığını açıklayınız.","Örnek: Balıklar denizdeki ağ kafesler yerine karada kapalı havuzlarda yetiştirilir; kaçma olasılığı ortadan kalkar (1). Yalnız kısır (üreyemeyen) balıklar yetiştirilir; kaçsalar bile yabani balıklarla çiftleşip geni aktaramazlar (2).",4,
  "İki önlemi doğru yazıp yalnız birinin gerekçesini açıklayan cevap 3 puan; tek bir uygun önlemi gerekçesiyle yazan cevap 2 puan; gerekçesiz tek önlem yazan cevap 1 puan."),
 ("3 numaralı sorun için bir düzenleme öneriniz ve bu düzenlemenin tüketicinin hangi hakkını koruduğunu yazınız.","Gen aktarılmış balıkların ambalajında ve satış yerinde bunun açıkça belirtilmesi (etiketleme). Bu düzenleme tüketicinin bilgi edinme ve seçim yapma hakkını korur.",2,
  "Etiketlemeyi önerip korunan hakkı yazmayan cevap 1 puan."),
 ("4 numaralı sorun için çiftliğin açılmasından sonra yapılması gereken bir izleme çalışması tasarlayınız.","Örnek: Balığın satışa çıkmasından sonra bu balığı tüketenlerle tüketmeyenlerin sağlık verileri yıllarca karşılaştırılır; ayrıca balık etinin besin değeri ve içeriği düzenli aralıklarla laboratuvarda incelenir. Sonuçlar bağımsız bir kurul tarafından değerlendirilip kamuoyuyla paylaşılır.",3,
  "Uzun süreli izlemeyi önerip karşılaştırma grubunu ya da neyin ölçüleceğini belirtmeyen cevap 2 puan; yalnız \"araştırılmalı\" yazan cevap 1 puan.")],"P56")
# O7
GEM["P57"]=("""Two-panel farm illustration. Panel 1: a group of black-and-white dairy cows eating from a feeding trough filled with chopped green-yellow maize silage; a farmer pours more feed. Panel 2: a small farm laboratory: a technician in gloves holds a test tube of fresh milk next to a compact DNA analysis machine; a laptop shows a simple abstract bar pattern (no text). Milk cans stand nearby. No text, no numbers, no logos.""",[])
o("hipotez_sinama","zor",
"Bazı tüketiciler, gen aktarılmış mısırla beslenen ineklerin sütüne aktarılan genin geçtiğini ve bu sütü içenlerin genlerinin değişeceğini düşünmektedir. Bir araştırmada 20 inek gen aktarılmış mısırla, 20 inek ise normal mısırla altı ay beslenmiştir. Her iki gruptan alınan süt örneklerinde, aktarılan genin DNA'sı aranmış ve hiçbir örnekte bulunamamıştır.",
[("Bu araştırmada sınanan hipotezi yazınız. Araştırmanın sonucu bu hipotezi destekliyor mu?","Hipotez: Gen aktarılmış mısırla beslenen ineklerin sütünde aktarılan genin DNA'sı bulunur. Sonuç bu hipotezi desteklemiyor; çünkü hiçbir süt örneğinde aktarılan gen bulunamamıştır.",3,
  "Hipotezi doğru yazıp sonucun desteklemediğini belirtmeyen ya da yalnız sonucu yorumlayan cevap 2 puan; hipotezi eksik yazan cevap 1 puan."),
 ("Aktarılan genin sütte bulunamamasını, besinlerle alınan DNA'nın vücutta ne olduğu bilgisiyle açıklayınız.","Mısırla alınan DNA, ineğin sindirim sisteminde diğer besinler gibi küçük parçalara ayrılır (sindirilir). Bu nedenle genin bütün hâlde süte ya da ineğin hücrelerine geçmesi beklenmez.",2,
  "\"Sindirilir\" deyip sütte bulunmama sonucuyla ilişkilendirmeyen cevap 1 puan."),
 ("Tüketicilerin \"sütü içenlerin genleri değişir\" kaygısını bu araştırmanın sonuçlarıyla değerlendiriniz ve araştırmanın bir sınırlılığını yazınız.","Sütte aktarılan gen bulunmadığına ve insanlar da aldıkları DNA'yı sindirdiğine göre sütü içenlerin genlerinin değişmesi beklenmez; bu kaygı bilimsel bir yanılgıdır. Sınırlılık: Araştırma 40 inekle ve altı ay sürmüştür; daha çok hayvanla ve daha uzun süreli çalışmalar sonuçları güçlendirir.",2,
  "Kaygıyı değerlendirip sınırlılık yazmayan ya da yalnız sınırlılık yazan cevap 1 puan.")],"P57")
# O8
CIZ["P58"]=kartlar([("1","Gen aktarılmış ürünleri yiyen insanların genleri zamanla değişir."),("2","Klonlanmış hayvanlardan oluşan sürüler hastalıklara karşı daha dayanıklıdır."),
                    ("3","Biyoteknoloji ürünlerinin bazılarının uzun süreli etkileri araştırılmaktadır."),("4","Gen tedavisinin bilinen hiçbir riski yoktur.")],ncol=2,w=30,kw=2.8)
o("hata_bulma","kolay",
"Ahmet, \"Biyoteknoloji: Yararlar ve Riskler\" başlıklı bir poster hazırlamıştır. Fen öğretmeni postere bakıp \"Kartlardan yalnız biri bilimsel olarak doğru, diğerleri düzeltilmeli.\" diyor.",
[("Hangi kart bilimsel olarak doğrudur? Neden doğru olduğunu açıklayınız.","3. kart. Bazı biyoteknoloji ürünleri görece yenidir; insan sağlığı ve çevre üzerindeki uzun süreli etkileri bilim insanlarınca araştırılmaya devam etmektedir.",2,
  "Kartı doğru seçip gerekçe yazmayan cevap 1 puan."),
 ("1 ve 2 numaralı kartlardaki hataları açıklayıp her birinin doğru biçimini yazınız.","1. kart: Besinlerdeki DNA sindirilir; insanın genlerine eklenmez. Doğrusu: \"Gen aktarılmış ürünleri yiyen insanların genleri değişmez.\" 2. kart: Klonlar genetik olarak aynı olduğu için bir hastalık hepsini etkileyebilir. Doğrusu: \"Klonlanmış hayvanlardan oluşan sürüler hastalıklara karşı daha savunmasız olabilir.\"",4,
  "İki kartın hatasını açıklayıp doğru biçimlerini yazmayan cevap 2 puan; yalnız bir kartı doğru düzelten cevap 2 puan; yalnız bir kartın hatasını açıklayan cevap 1 puan."),
 ("4 numaralı kartı bilimsel olarak doğru olacak biçimde yeniden yazınız ve bir risk örneği veriniz.","\"Gen tedavisinin bazı riskleri vardır.\" Örnek: Geni taşıyan zararsızlaştırılmış virüse karşı bağışıklık tepkisi gelişebilir ya da gen DNA'da yanlış bir bölgeye yerleşebilir.",2,
  "Kartı doğru yazıp risk örneği vermeyen cevap 1 puan.")],"P58")
# O9
CIZ["P59"]=kartlar([("A","Gen aktarılmış bakterilerle ucuz ve bol insülin üretilmesi"),("B","Patentli tohumların her yıl satın alınma zorunluluğu"),
                    ("C","Petrolü parçalayan bakterilerle kıyıların temizlenmesi"),("D","Genetik test sonuçlarıyla işe alımda ayrımcılık yapılması"),
                    ("E","Böceklere dayanıklı bitkilerle ilaç kullanımının azalması"),("F","Genin polenle yabani akraba bitkilere geçmesi")],ncol=3,w=22)
o("siniflandirma","kolay",
"Bir öğrenci kulübü, biyoteknolojiyle ilgili altı durumu kartlara yazmıştır. Kartlar hem \"yarar / olası zarar\" hem de \"sağlık, çevre, ekonomi, etik\" alanlarına göre sınıflandırılacaktır.",
[("Kartları \"yarar\" ve \"olası zarar\" olarak iki gruba ayırınız.","Yarar: A, C, E. Olası zarar: B, D, F.",2,
  "Altı karttan dördünü ya da beşini doğru gruplayan cevap 1 puan."),
 ("Her kartın hangi alanla (sağlık, çevre, ekonomi, etik) ilgili olduğunu yazınız.","A: Sağlık. B: Ekonomi. C: Çevre. D: Etik. E: Çevre (ilacın azalması insan sağlığıyla da ilişkilendirilebilir). F: Çevre.",3,
  "Altı karttan dördünü ya da beşini doğru eşleştiren cevap 2 puan; ikisini ya da üçünü doğru eşleştiren cevap 1 puan."),
 ("D kartındaki durumun neden \"etik\" bir sorun olarak görüldüğünü açıklayınız.","Bir kişinin henüz hasta olmadığı hâlde yalnız genlerindeki yatkınlık nedeniyle işe alınmaması adil değildir; kişinin özel bilgilerine ve eşit haklarına saygıyla bağdaşmaz.",2,
  "Adaletsizlik ya da gizlilik vurgusu yapıp kişinin haklarıyla ilişkilendirmeyen cevap 1 puan.")],"P59")
# O10
GEM["P60"]=("""Exterior view of a modern seed vault built into a snowy mountainside in the Arctic: a narrow concrete entrance wedge protruding from the snow under a pale blue polar sky. A large cut-away inset shows the inside of the vault: a long cold corridor with metal shelves holding hundreds of identical sealed black boxes; one box is opened, showing many small labelled-looking (but blank) foil packets of seeds of different colours and shapes (wheat, rice, beans, maize). Frost on the shelves. No text, no numbers, no logos.""",[])
o("model_benzetme","orta",
"Kuzey Kutbu'na yakın bir adada, dünyanın dört bir yanından toplanan bir milyondan fazla tohum örneği dağın içine oyulmuş, sürekli soğuk tutulan bir depoda saklanmaktadır. Bir gazeteci bu depoyu \"insanlığın tarım için yedek hard diski\" olarak tanımlamıştır.",
[("Gazetecinin benzetmesindeki \"yedek hard disk\" ile tohum deposu arasındaki benzerliği açıklayınız.","Yedek hard disk, bilgisayardaki bilgiler kaybolursa geri yüklemek için saklanır. Tohum deposu da tarlalardaki bitki çeşitleri ve onların genleri kaybolursa yeniden ekmek için çeşitleri saklar.",2,
  "Yalnız \"saklar\" deyip kaybolan bilginin ya da çeşidin geri kazanılmasıyla ilişkilendirmeyen cevap 1 puan."),
 ("Tarlalarda tek tip yüksek verimli ya da gen aktarılmış çeşitlerin yaygınlaşması, bu deponun önemini neden artırdığını açıklayınız.","Tek tip çeşitler yayıldıkça yerel çeşitler ekilmez olur ve kaybolabilir. Bu çeşitlerin taşıdığı hastalığa, kuraklığa dayanıklılık gibi genler ancak depoda saklanırsa korunur.",3,
  "Yerel çeşitlerin kaybolduğunu belirtip taşıdıkları genlerin değerini açıklamayan cevap 2 puan; yalnız \"çeşitlilik azalır\" diyen cevap 1 puan."),
 ("Benzetmenin tohum deposunu tam olarak anlatamadığı bir yön yazınız.","Hard diskteki bilgi değişmeden kalır; tohumlar ise canlıdır, zamanla çimlenme yeteneklerini kaybedebilir ve belirli aralıklarla ekilip yenilenmeleri gerekir.",2,
  "Bir fark yazıp bunun tohumun canlı olmasıyla ilişkisini kurmayan cevap 1 puan.")],"P60")
# O11
GEM["P61"]=("""Calm medical consultation room. A genetic counsellor (woman in a cardigan, with a tablet showing a simple abstract DNA double-helix graphic) sits across a small round table from a young adult man and his mother. A closed paper folder lies on the table. Through a glass door in the background, the silhouette of a man in a business suit waits in the corridor. Warm lighting, neutral expressions. No text, no numbers, no logos.""",[])
o("karar_tasarim","zor",
"Kerem'in ailesinde kalıtsal bir kalp hastalığı görülmektedir. Kerem genetik test yaptırmış ve bu hastalığa yatkınlık taşıdığını öğrenmiştir; ancak şu an sağlıklıdır. Kerem'in başvurduğu bir şirketin yöneticisi ve bir sigorta şirketi, test sonucunu öğrenmek istemektedir.",
[("Kerem'in genetik test yaptırmasının ona sağlayabileceği bir yararı yazınız.","Hastalığa yatkın olduğunu erkenden öğrendiği için düzenli kontrol yaptırabilir, beslenme ve egzersiz gibi önlemler alabilir; böylece hastalık ortaya çıkarsa erken fark edilir.",2,
  "Yalnız \"hastalığını öğrenir\" yazıp bunun bir önleme ya da erken tanıya yol açtığını belirtmeyen cevap 1 puan."),
 ("Test sonucunun şirket yöneticisi ve sigorta şirketiyle paylaşılmasının Kerem için doğurabileceği iki olası zararı yazınız.","Şirket, ileride hastalanabileceği düşüncesiyle Kerem'i işe almayabilir. Sigorta şirketi ondan daha yüksek ücret isteyebilir ya da onu sigortalamayabilir. Bu durumlar ayrımcılığa ve özel bilgilerin kötüye kullanılmasına yol açar.",2,
  "Yalnız bir kurumla ilgili olası zararı yazan cevap 1 puan."),
 ("Genetik test sonuçlarının kimlerle paylaşılabileceğine ilişkin bir kural öneriniz ve önerinizi yarar ve zarar dengesine göre gerekçelendiriniz.","Örnek: Test sonuçları yalnız kişinin kendisi ve onun izin verdiği doktorlarla paylaşılmalı; işverenlerin ve sigorta şirketlerinin bu sonuçları istemesi yasaklanmalıdır. Böylece kişi testin sağlık yararından faydalanır, sonuçların ayrımcılık için kullanılması ise engellenir.",3,
  "Uygun bir kural önerip yalnız bir yönü (yalnız yarar ya da yalnız zarar) gerekçe gösteren cevap 2 puan; gerekçesiz kural yazan cevap 1 puan.")],"P61")
# O12 — deney tasarlatan
GEM["P62"]=("""Laboratory bench illustration: several identical small glass beakers filled with clear seawater, arranged in a row. In each beaker, many tiny water fleas (Daphnia, small transparent crustaceans) swim; a large circular magnified inset shows one water flea in detail with its transparent body and beating heart. Next to the beakers: a dropper bottle of oily liquid, a small flask with a cloudy bacterial culture, a magnifying glass, a stopwatch and a notebook. No text, no numbers, no labels.""",[])
o("deney_tasarimi","orta",
"Bir çevre şirketi, petrolü daha hızlı parçalaması için gen aktarılmış bir bakteri geliştirmiştir. Şirket bakteriyi denize bırakmadan önce, deniz besin zincirinin temelinde yer alan su pirelerinin bu bakteriden etkilenip etkilenmediğini araştırmak istiyor. Laboratuvarda görseldeki malzemeler bulunmaktadır.",
[("Bu araştırmanın problem cümlesini ve hipotezini yazınız.","Problem: Gen aktarılmış bakteri su pirelerinin yaşama oranını etkiler mi? Hipotez: Gen aktarılmış bakteri eklenen deniz suyundaki su pirelerinin yaşama oranı, bakteri eklenmeyen sudakilerden düşük olur.",2,
  "Problem cümlesini ya da hipotezi doğru yazan, diğerini eksik bırakan cevap 1 puan."),
 ("Deney gruplarını ve kontrol grubunu tasarlayınız; her grupta neyin bulunacağını yazınız.","1. grup (kontrol): Deniz suyu + petrol + su pireleri. 2. grup: Deniz suyu + petrol + doğal (gen aktarılmamış) petrol parçalayan bakteri + su pireleri. 3. grup: Deniz suyu + petrol + gen aktarılmış bakteri + su pireleri. Her grupta su miktarı, petrol miktarı, su piresi sayısı ve sıcaklık aynıdır.",3,
  "Kontrol grubunu ve gen aktarılmış bakteri grubunu doğru kurup sabit tutulacakları yazmayan cevap 2 puan; kontrol grubu olmayan tasarım 1 puan."),
 ("Neyi, nasıl ölçeceğinizi yazınız ve sonuçlar hangi durumda bakterinin denize bırakılmasına karşı bir kanıt olur, açıklayınız.","Belirli sürelerde (örneğin 1, 3 ve 7. günlerde) büyüteçle her beherdeki yaşayan su piresi sayısı sayılır. Gen aktarılmış bakteri grubundaki yaşama oranı, kontrol ve doğal bakteri gruplarına göre belirgin biçimde düşükse bakteri su pirelerine zarar veriyor olabilir; bu, denize bırakılmasına karşı bir kanıttır.",2,
  "Ölçümü doğru yazıp sonucun nasıl yorumlanacağını açıklamayan cevap 1 puan.")],"P62")
# O13 — çözüm tasarımı
o("cozum_tasarimi","zor",
"Bir belediyenin laboratuvarında, plastiği besin olarak kullanıp parçalayabilen bir bakterinin genleri değiştirilerek daha hızlı çalışması sağlanıyor. Belediye başkanı bakterinin açık çöp alanına serpilmesini, laboratuvar sorumlusu ise yalnız kapalı tanklarda kullanılmasını öneriyor. Kentte su boruları, elektrik kablolarının kaplaması ve birçok araç parçası da plastikten yapılmıştır.",
[("Açık alana serpme ile kapalı tankta kullanma önerilerini birer yarar ve birer olası sorun bakımından karşılaştırınız.","Açık alan: Çok çöpe kolayca ulaşır, tesis gerektirmez; ama bakteri yayılıp kullanılan boru ve kabloları da parçalayabilir, geri toplanamaz. Kapalı tank: Bakteri denetim altında kalır; ama çöpün taşınması ve tank kurulması masraflıdır, daha az çöp işlenir.",3,
  "İki önerinin yarar ve sorunlarından üçünü yazan cevap 2 puan; ikisini yazan ya da yalnız bir öneriyi değerlendiren cevap 1 puan."),
 ("Bakteri tanktan sızsa bile çevreye zarar vermemesi için iki önlem tasarlayınız.","Örnek: 1) Bakteri, yalnız tankta verilen özel bir besin olmadan yaşayamayacak biçimde geliştirilir. 2) Tanktan çıkan su ısıtılarak ya da süzülerek bakteriler yok edildikten sonra bırakılır.",3,
  "İki önlem yazıp yalnız birinin zararı nasıl azaltacağını açıklayan cevap 2 puan; açıklamasız ya da tek önlem yazan cevap 1 puan."),
 ("Tasarladığınız önlemlerden birinin işe yaradığını laboratuvarda nasıl sınayacağınızı yazınız.","Örnek: Bakteriler özel besin bulunan ve bulunmayan iki kaba konur, öteki koşullar aynı tutulur; birkaç gün sonra canlı bakteri sayıları karşılaştırılır. Özel besin bulunmayan kapta bakteri kalmazsa önlem işe yarıyordur.",2,
  "Bir deneme önerip karşılaştırma yapılacak kabı ya da ölçülecek sonucu belirtmeyen cevap 1 puan.")])
# O14
CIZ["P64"]=cubuk2(["13-17 yaş","18-40 yaş","41 yaş ve üstü"],[[82,78,70],[22,15,8]],["Ciddi kalıtsal bir hastalığı tedavi etmek için","Göz rengi, boy gibi özellikleri seçmek için"],"Destekleyenlerin oranı (%)",ylim=(0,125),gen=(5.6,3.1),leg="upper right")
o("veri_yorumlama","kolay",
"Bir ankette farklı yaş gruplarındaki kişilere \"Gen tedavisi gibi genetik müdahaleleri hangi amaçla kullanmayı desteklersiniz?\" diye sorulmuştur. Destekleyenlerin oranı grafikte gösterilmiştir (temsilî veriler).",
[("Grafiğe göre hangi amaç bütün yaş gruplarında daha çok desteklenmektedir? Değerlerle açıklayınız.","Ciddi kalıtsal bir hastalığı tedavi etmek. Bu amacı destekleyenler 13-17 yaşta %82, 18-40 yaşta %78, 41 yaş ve üstünde %70'tir; özellik seçimini destekleyenler ise %22, %15 ve %8'dir.",2,
  "Amacı doğru belirleyip grafikteki değerleri kullanmayan cevap 1 puan."),
 ("İki amaç için destek oranları arasındaki büyük farkın nedeni ne olabilir? Biyoteknolojinin yarar ve olası zararlarıyla ilişkilendirerek açıklayınız.","Hastalık tedavisi kişinin sağlığına ve yaşam kalitesine doğrudan yarar sağlar. Göz rengi ya da boy seçimi ise bir ihtiyaç değildir; insanlar arasında eşitsizlik, belirli özelliklerin \"daha değerli\" görülmesi gibi etik sorunlar doğurabilir ve riskleri gereksiz yere göze almak anlamına gelir.",3,
  "Tedavinin yararını açıklayıp özellik seçiminin etik sorununa değinmeyen cevap 2 puan; yalnız \"hastalık daha önemli\" diyen cevap 1 puan."),
 ("Grafikteki verilere dayanarak \"Gençler genetik müdahalelere daha açıktır.\" denilebilir mi? Gerekçelendiriniz.","Denilebilir; iki amaç için de destek oranı en yüksek 13-17 yaş grubunda, en düşük 41 yaş ve üstü grubundadır. Ancak bu yalnız bu ankete katılanlar için geçerlidir; daha geniş ve farklı örneklemlerle desteklenmelidir.",2,
  "Doğru yargıya varıp örneklem sınırlılığına değinmeyen ya da yalnız sınırlılığı yazan cevap 1 puan.")],"P64")
# O15
CIZ["P65"]=cubuk2(["K köyü","L köyü"],[[40,38],[12,35]],["Birinci yıl (iki köyde de normal pamuk)","Beşinci yıl (K köyünde gen aktarılmış pamuk)"],"İlaç zehirlenmesi başvurusu (kişi)",ylim=(0,62),gen=(5.6,3.1),leg="upper center")
o("deney_yorumlama","orta",
"Pamuk tarlalarında böcek ilacı püskürten işçilerde zehirlenme görülebilmektedir. K köyü, tırtıllara karşı koruyucu gen aktarılmış pamuğa geçiyor; aynı bölgedeki L köyü normal pamuk ekmeyi sürdürüyor. Köylerin sağlık ocağında görevli Dr. Aylin Hanım, ilaç zehirlenmesi başvurularını sayıyor (temsilî veriler).",
[("İki köydeki başvuru sayısının birinci yıldan beşinci yıla nasıl değiştiğini grafikteki değerlerle karşılaştırınız.","K köyünde başvuru 40'tan 12'ye inmiş, 28 kişi azalmıştır; L köyünde 38'den 35'e inmiş, yalnız 3 kişi azalmıştır.",2,
  "Yalnız bir köydeki değişimi değerlerle yazan ya da iki köyü değer kullanmadan karşılaştıran cevap 1 puan."),
 ("Dr. Aylin Hanım yalnız K köyünü izleseydi ulaşacağı sonucun neden zayıf kalacağını açıklayınız.","Azalma, ilaçların değişmesi, işçilere verilen eğitim ya da hava koşulları gibi başka bir nedenden de kaynaklanabilirdi. L köyünde benzer bir azalma olmaması, K köyündeki azalmanın büyük olasılıkla gen aktarılmış pamukla daha az ilaç kullanılmasından kaynaklandığını gösterir.",3,
  "L köyünün karşılaştırma için gerekli olduğunu yazıp başka bir olası neden belirtmeyen cevap 2 puan; yalnız \"daha çok veri gerekir\" diyen cevap 1 puan."),
 ("Bir gazeteci bu grafiğe bakarak \"Gen aktarılmış pamuk her bakımdan yararlıdır.\" diye yazıyor. Grafiğin bilgi vermediği iki konuyu yazarak bu sözü değerlendiriniz.","Söz desteklenmez; grafik yalnız zehirlenme başvurularını gösterir. Tohumun çiftçiye maliyeti, yararlı böceklere etkisi, genin yabani akrabalara geçmesi ya da tırtılların zamanla direnç kazanması hakkında bilgi vermez.",2,
  "Sözün desteklenmediğini yazıp yalnız bir konu belirten cevap 1 puan.")],"P65")
