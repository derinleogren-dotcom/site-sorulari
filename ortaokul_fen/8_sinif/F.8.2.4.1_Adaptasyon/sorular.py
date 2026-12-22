KOD="F.8.2.4.1"; AD="Canlıların yaşadıkları çevreye uyumlarını gözlem yaparak açıklar."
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

def iki_eksen(x,bar,line,bl,ll,xl,gen=(5.6,3.1)):
    def f(ax):
        ax.bar(x,bar,color="#90caf9",ec="#333",label=bl); ax.set_ylabel(bl,color="#1565c0"); ax.set_xlabel(xl)
        a2=ax.twinx(); a2.plot(x,line,"-o",c="#c62828",label=ll); a2.set_ylabel(ll,color="#c62828")
        a2.set_ylim(0,max(line)*1.25); ax.set_ylim(0,max(bar)*1.25)
        h1,l1=ax.get_legend_handles_labels(); h2,l2=a2.get_legend_handles_labels(); ax.legend(h1+h2,l1+l2,fontsize=9,loc="upper center")
        ax.spines[["top"]].set_visible(False); a2.spines[["top"]].set_visible(False)
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
GEM["P01"]=("""Three panels side by side, each showing one adult fox in plain side view standing on a ground strip typical of its habitat; all three foxes drawn at the same scale so ear size can be compared directly. Panel 1: an Arctic fox on snow with a few ice blocks: thick, dense, fluffy white winter fur, very small, short, rounded ears, short muzzle, short legs, bushy tail. Panel 2: a red fox on a temperate forest floor with fallen leaves and a tree trunk: orange-red fur, medium-sized pointed ears, medium muzzle. Panel 3: a fennec fox on pale desert sand with a small dune: thin pale sandy-cream fur, extremely large, tall ears (each ear almost as long as the head and neck together), slender legs. No text, no numbers, no thermometers.""",["K","L","M"])
q("karsilastirma","görselli","kolay",
"Bir doğa belgeselinde üç farklı bölgede yaşayan K, L ve M tilkileri tanıtılıyor. Belgeselin yapımcısı izleyicilerden tilkilerin kulaklarına dikkat etmelerini istiyor.\n\n**Fotoğraflardaki tilkilerin kulak büyüklüğü ile yaşadıkları ortam arasındaki ilişki hangi seçenekte doğru açıklanmıştır?**",
["Ortam sıcaklaştıkça kulaklar büyür; büyük kulak vücut ısısının dışarı atılmasını kolaylaştırır.",
 "Ortam soğudukça kulaklar büyür; büyük kulak vücut ısısının korunmasını kolaylaştırır.",
 "Ortam sıcaklaştıkça kulaklar küçülür; küçük kulak serinlemeyi kolaylaştırır.",
 "Kulak büyüklüğü ortamla ilişkili değildir; her tilki kulağını ihtiyacına göre büyütür."],
[None,"Fotoğraflarda en küçük kulaklar karlı ortamdaki K'de görülür; ilişki ters kurulmuştur.",
 "En küçük kulaklar soğuk ortamda, en büyük kulaklar çölde görülmektedir; küçük kulak ısı kaybını azaltır.",
 "Kulak büyüklüğü ortam sıcaklığıyla düzenli bir ilişki gösterir; ayrıca canlılar ihtiyaçlarına göre vücut parçalarını büyütemez."],
"Fotoğraflarda karlı ortamdaki K'nin kulakları en küçük, ormandaki L'ninki orta büyüklükte, çöldeki M'ninki çok büyüktür. Kulaklar ince ve damarlı olduğu için vücut ısısının bir kısmı buradan atılır; büyük kulak sıcak çölde serinlemeyi, küçük kulak soğukta ısı kaybının azalmasını sağlar. D seçeneği, canlıların ihtiyaç duydukları özelliği kendilerinin geliştirdiği yanılgısına dayanır; adaptasyonlar kalıtsaldır.","P01")
# 2
GEM["P02"]=("""Four close-up panels side by side, each showing one body part of the same dromedary camel, textbook illustration, plain light background. Panel 1: the camel's eye in side view with two rows of very long, thick eyelashes curving over it. Panel 2: the camel's nose seen from the front with the nostrils pinched shut into narrow slits while fine sand blows past. Panel 3: the camel's foot seen from the side standing on loose sand: a very broad, flat, two-toed foot with a thick leathery pad, sinking only slightly into the sand. Panel 4: the camel's single hump seen from the side, with a cut-away window showing that it is filled with pale yellow fat tissue (no water). No text, no numbers, no arrows.""",["1","2","3","4"])
q("neden_sonuc","görselli","kolay",
"Sahra Çölü'nde rehberlik yapan Musa, deveyle yolculuk yapacak turistlere devenin bazı vücut bölümlerini yakın çekim fotoğraflarla tanıtıyor. Yolculuğun ikinci günü şiddetli bir kum fırtınası çıkıyor.\n\n**Fırtına sırasında devenin solunum yoluna kum girmesini engelleyen özellik hangi fotoğrafta görülmektedir?**",
["2","1","3","4"],
[None,"Uzun kirpikler gözleri kumdan korur; solunum yoluyla ilgili değildir.",
 "Geniş ve yastıklı ayak tabanı yumuşak kumda batmadan yürümeyi sağlar.",
 "Hörgüç yağ depolar; solunum yolunu korumakla ilgisi yoktur."],
"2. fotoğrafta devenin burun delikleri dar yarıklar biçiminde kapanmıştır; bu özellik kum fırtınasında solunum yoluna kum girmesini engeller. 1. fotoğraftaki uzun kirpikler gözleri, 3. fotoğraftaki geniş taban yumuşak kumda yürümeyi, 4. fotoğraftaki hörgüç ise besin bulunamadığında kullanılacak yağı depolamayı sağlar. Bu özelliklerin hepsi çöl ortamına uyumu sağlayan kalıtsal özelliklerdir.","P02")
# 3
CIZ["P03"]=cizgi2([1850,1870,1890,1910,1930,1950,1970,1990,2010],[[2,15,50,80,92,95,80,40,10]],[""],"Yıl","Koyu renkli güvelerin oranı (%)",ylim=(0,105),gen=(5.6,3),xt=[1850,1890,1930,1970,2010])
q("veri_yorumlama","grafikli","orta",
"İngiltere'de bir sanayi kentinin çevresindeki ormanlarda, fabrika bacalarından çıkan kurum 1850'lerden sonra ağaç gövdelerini kararttı. 1960'lardan sonra çıkarılan temiz hava yasalarıyla ağaç gövdeleri yeniden açık renge döndü. Bu ormanlarda yaşayan bir güve türünde açık ve koyu renkli bireyler bulunur ve güveler gündüz ağaç gövdelerinde dinlenirken kuşlar tarafından avlanır.\n\n**Grafiğe göre 1850-1950 yılları arasındaki değişim en iyi nasıl açıklanır?**",
["Kararmış gövdelerde koyu güveler kuşlarca daha az fark edildiği için daha çok hayatta kalıp üremiştir.",
 "Güveler kararmış gövdelerde gizlenebilmek için kendi renklerini koyulaştırmıştır.",
 "Kurum, açık renkli güvelerin renk genlerini değiştirerek onları koyulaştırmıştır.",
 "Açık renkli güveler yaşamları boyunca kuruma alışarak koyu renkli güvelere dönüşmüştür."],
[None,"Güveler istedikleri için renk değiştiremez; renk kalıtsal bir özelliktir ve toplulukta zaten iki renk de vardı.",
 "Kurum ağaç gövdelerini karartır ama güvelerin genlerini hedefli olarak değiştirmez.",
 "Bir bireyin yaşamı boyunca kazandığı \"alışkanlık\" rengini değiştirmez ve yavrulara geçmez."],
"Grafikte koyu güvelerin oranı 1850'de %2 iken 1950'de %95'e çıkmıştır. Topluluğun başından beri açık ve koyu renkli bireyler vardı (varyasyon); gövdeler kararınca açık renkli güveler kuşlarca daha kolay görülüp avlanmış, koyu renkliler daha çok hayatta kalıp üreyerek rengini yavrularına aktarmıştır. Bu doğal seçilimdir. 1970'ten sonraki düşüş de gövdelerin yeniden açılmasıyla aynı biçimde açıklanır.","P03")
# 4
q("varsayim","bağlam","orta",
"Kutup ayılarının deri altında kalın bir yağ tabakası ve çok yoğun bir kürkü vardır; bu özellikler buzlu kutup ortamında vücut ısısının korunmasını sağlar.\n\n**Bir kutup ayısı sıcak ve kuru bir çöl ortamına götürülseydi bu özellikler ayıyı nasıl etkilerdi?**",
["Vücut ısısını atmakta zorlanacağı için bu özellikler ayının aleyhine olurdu.",
 "Ayı birkaç hafta içinde yağ tabakasını incelterek çöle uyum sağlar ve bunu yavrularına aktarırdı.",
 "Kalın kürk çölde de ayıyı sıcaktan koruyacağı için bu özellikler yarar sağlamayı sürdürürdü.",
 "Adaptasyonlar her ortamda aynı yararı sağladığı için ayı çölde de rahatça yaşardı."],
[None,"Canlı kısa sürede ihtiyacına göre kalıtsal özelliğini değiştiremez; vücut değişse bile bu yavruya geçmez.",
 "Kalın kürk ve yağ ısıyı içeride tutar; sıcak ortamda vücudun serinlemesini zorlaştırır.",
 "Bir adaptasyon, canlının yaşadığı ortama uygundur; başka ortamda yarar yerine zarar verebilir."],
"Yağ tabakası ve yoğun kürk, ısının vücuttan dışarı çıkmasını engelleyen özelliklerdir. Soğuk kutup ortamında yaşamsal olan bu özellikler, sıcak çölde vücut ısısının atılmasını zorlaştırarak ayının aşırı ısınmasına yol açardı. Adaptasyonlar canlının yaşadığı ortama uyumdur; başka bir ortamda yarar sağlamayabilir. B seçeneği, canlının ihtiyacına göre kısa sürede kalıtsal özellik kazanacağı yanılgısını taşır.")
# 5
GEM["P05"]=("""One panel: a school lawn seen from slightly above at an angle. On the green grass, many small wooden toothpicks of three colours are scattered: bright green toothpicks that are hard to see among the grass blades, brown toothpicks that are moderately visible, and bright red toothpicks that stand out clearly. In the background, three students (two girls and one boy, normal proportions, plain school clothes, seen from the side) bend over the grass picking up toothpicks one by one with their fingers, each holding a small paper cup. A teacher with a stopwatch stands at the edge. No text, no numbers on the stopwatch.""",[])
q("varsayim","görselli","kolay",
"Fen öğretmeni Selma Hanım, yaz başında yemyeşil çimenliğe üç renk kürdandan ellişer tane saçıyor; üç öğrenci bir dakika boyunca gözüne çarpan kürdanları topluyor. Selma Hanım, aynı etkinliği çimlerin kuruyup kahverengiye döndüğü ağustos ayında aynı renklerle yineleyecektir.\n\n**Ağustostaki etkinlikte görseldeki kürdanlardan hangisinin en az toplanması beklenir?**",
["Zeminin yeni rengine uyan kahverengi kürdanların","Yaz başında çimlerde zor görülen yeşil kürdanların","Yaz başında da ağustosta da göze çarpan kırmızı kürdanların","Sayıları eşit olduğu için üç renk de aynı sayıda toplanır."],
[None,"Yeşil renk ilk etkinlikte zemine uyuyordu; çimler kahverengiye dönünce yeşil kürdanlar göze çarpar.",
 "Kırmızı kürdanlar kahverengi zeminde de kolay fark edilir; bu yüzden az değil çok toplanır.",
 "Başlangıçtaki sayılar eşit olsa da zemine uymayan renkler daha kolay görüldüğü için daha çok toplanır."],
"Görselde çimler yeşil olduğu için en zor fark edilen kürdanlar yeşillerdir. Çimler kuruyunca zemin kahverengi olur; bu kez kahverengi kürdanlar zemine karışır ve en az toplanır, yeşiller ise göze çarpar. Buna göre bir rengin sağladığı yarar rengin kendisine değil, yaşanan ortama uygunluğuna bağlıdır. B seçeneği, ilk ortamdaki üstünlüğün her ortamda süreceği yanılgısıdır.","P05",
kurgu="KG5",islev="Öğrenci kürdan renklerinin zemine uyumu bilgisini yalnız görselden alır.")
# 6
CIZ["P06"]=tab(["Kürdan rengi","Çimenliğe bırakılan","Bir dakikada toplanan","Çimenlikte kalan"],[["Yeşil","50","12","38"],["Kahverengi","50","31","19"],["Kırmızı","50","47","3"]],w=[11,11,11,11])
q("deney_yorumlama","tablolu","orta",
"Kürdan avı etkinliğini tekrarlayan bir öğrenci grubu, sonuçlarını tabloya yazıyor. Grup, kürdanları çimenlikte yaşayan farklı renkteki böceklere benzetiyor.\n\n**Tablodaki sonuçlar çimenlikte yaşayan böcekler için hangi çıkarımı destekler?**",
["Çimenlikte yeşil böceklerin hayatta kalıp üreme şansı diğerlerinden fazladır.",
 "Çimenlikte kırmızı böcekler yırtıcılardan en iyi korunan böceklerdir.",
 "Böceklerin rengi, yırtıcılardan korunmalarını etkilemez.",
 "Kahverengi böcekler, avlanmamak için yeşile dönüşür."],
[None,"Kırmızı kürdanların 50'sinden 47'si toplanmıştır; en çok yakalanan renktir.",
 "Renklere göre toplanan kürdan sayıları 12, 31 ve 47 olarak çok farklıdır; renk etkilidir.",
 "Etkinlikte hiçbir kürdan renk değiştirmemiştir; ayrıca böcekler istedikleri renge dönüşemez."],
"Tabloda her renkten 50 kürdan bırakılmış; yeşillerden 12, kahverengilerden 31, kırmızılardan 47 tanesi toplanmıştır. Çimenlikte kalan, yani \"hayatta kalan\" en çok yeşil kürdandır (38). Bu sonuç, ortama uyan renkteki böceklerin yırtıcılarca daha az fark edildiğini ve hayatta kalıp üreme şanslarının daha yüksek olduğunu destekler. B seçeneği tablodaki sayıları ters okuyan öğrencinin çeldiricisidir.","P06")
# 7
q("hata_bulma","bağlam","zor",
"Ödevinde zürafaların boynunun nasıl uzadığını açıklayan Batuhan şunu yazıyor: \"Ataları kısa boyunlu olan zürafalar, yüksek dallardaki yapraklara ulaşmak için her gün boyunlarını uzatmaya çalıştı. Böylece boyunları biraz uzadı ve bu uzun boyunlar yavrularına geçti.\"\n\n**Batuhan'ın açıklamasındaki temel hata hangisidir?**",
["Bireyin yaşamı boyunca kazandığı bir özelliğin yavrularına geçtiğini varsaymıştır.",
 "Zürafaların yüksek dallardaki yapraklarla beslendiğini yanlış belirtmiştir.",
 "Zürafaların boyun uzunluğunun ortamla hiçbir ilişkisi olmadığını gözden kaçırmıştır.",
 "Uzun boynun zürafalar için yararlı bir özellik olduğunu yanlış ileri sürmüştür."],
[None,"Zürafalar gerçekten yüksek dallardaki yapraklarla beslenir; bu bilgi doğrudur.",
 "Boyun uzunluğu ile beslenme ortamı arasında ilişki vardır; Batuhan'ın hatası bu ilişkiyi kurması değildir.",
 "Uzun boyun zürafaya gerçekten yarar sağlar; hata, bu özelliğin nasıl yaygınlaştığının açıklanmasındadır."],
"Batuhan, bir zürafanın uzanmaya çalışarak boynunu uzattığını ve bu kazanılmış özelliğin yavrulara geçtiğini düşünmüştür. Oysa yaşam boyunca kazanılan özellikler DNA'yı değiştirmez ve yavrulara aktarılmaz. Bilimsel açıklamaya göre atalar arasında boyun uzunluğu bakımından kalıtsal farklılıklar (varyasyon) vardı; uzun boyunlu bireyler daha çok beslenip hayatta kaldı, üreyerek bu özelliği yavrularına aktardı.")
# 8
q("oncullu_yargi","öncüllü","orta",
"Botanik bahçesinin çöl serasında bir kaktüsü inceleyen öğrenciler, bitkinin özellikleriyle ilgili şu yargıları ileri sürüyor:\n\nI. Yapraklarının diken biçiminde olması, terleme ile su kaybını azaltır.\nII. Etli ve kalın gövdesi, yağışlı dönemde aldığı suyu depolar.\nIII. Köklerinin toprak yüzeyine yakın ve geniş alana yayılması, derindeki yeraltı suyuna ulaşmasını sağlar.\n\n**Öğrencilerin yargılarından hangileri doğrudur?**",
ONC,["II de doğrudur; kaktüsün gövdesi su depolar.",None,"III yanlıştır; yüzeye yakın kökler derin suya değil, seyrek yağmurun suyuna ulaşır.",
     "I de doğrudur; III ise kökün işlevini yanlış açıklar."],
"I doğrudur: yaprakların dikene dönüşmesi buharlaşan yüzeyi küçültür ve su kaybını azaltır. II doğrudur: kalın ve etli gövde suyu depolayarak kurak dönemde kullanılmasını sağlar. III yanlıştır: kaktüsün yüzeye yakın ve geniş alana yayılan kökleri, seyrek yağan yağmurun suyunu toprağın derinlerine sızmadan hızla emmeye yarar; derindeki yeraltı suyuna ulaşmak bu kök yapısının işlevi değildir.",sira=True,dogru="I ve II")
# 9
GEM["P09"]=("""Four panels side by side, each a close-up side view of one bird's head, textbook illustration, plain background, heads drawn at similar size. Panel 1: a golden eagle with a strong, sharply hooked, pointed beak. Panel 2: a hummingbird with a very long, thin, straight needle-like beak, hovering in front of a tubular red flower. Panel 3: a mallard duck with a broad, flat, spoon-like beak whose edges show fine comb-like plates (lamellae), dabbling at the water surface. Panel 4: a hawfinch-like seed-eating finch with a short, very thick, conical, powerful beak, holding a hard seed. No text, no numbers, no arrows.""",["1","2","3","4"])
q("karsilastirma","görselli","orta",
"Kuş gözlemcisi Cemile Hanım, farklı kuşların baş bölgelerini fotoğraflayıp gaga yapılarını karşılaştırıyor.\n\n**Fotoğraflardaki gagalara göre kuşların beslenme biçimleri hangi seçenekte doğru eşleştirilmiştir?**",
["1: Eti parçalar - 2: Çiçek özü emer - 3: Sudan süzerek besin alır - 4: Sert tohum kırar",
 "1: Sert tohum kırar - 2: Çiçek özü emer - 3: Sudan süzerek besin alır - 4: Eti parçalar",
 "1: Eti parçalar - 2: Sudan süzerek besin alır - 3: Çiçek özü emer - 4: Sert tohum kırar",
 "1: Eti parçalar - 2: Sert tohum kırar - 3: Sudan süzerek besin alır - 4: Çiçek özü emer"],
[None,"Kancalı ve sivri gaga (1) eti koparmaya, kısa ve kalın gaga (4) tohum kırmaya uygundur; ikisi yer değiştirmiştir.",
 "Uzun ince gaga (2) tüp biçimli çiçeklerin içine uzanmaya, yassı süzgeçli gaga (3) suyu süzmeye uygundur; ikisi yer değiştirmiştir.",
 "İnce ve uzun gaga sert tohum kıracak güçte değildir; kısa kalın gaga da çiçeğin derinine uzanamaz."],
"1. fotoğraftaki kartalın kancalı, sivri gagası avının etini koparıp parçalamaya; 2. fotoğraftaki sinekkuşunun uzun ve ince gagası tüp biçimli çiçeklerin özüne ulaşmaya uygundur. 3. fotoğraftaki ördeğin yassı ve kenarları tarak gibi dişli gagası suyu süzerek küçük canlıları tutmaya, 4. fotoğraftaki kuşun kısa ve kalın gagası sert tohumları kırmaya yarar. Gaga yapısı, kuşların beslenme ortamlarına uyumunu gösteren kalıtsal bir özelliktir.","P09")
# 10
CIZ["P10"]=tab(["Bitki","Yaprak","Gövde","Kök"],
   [["K","Diken biçiminde","Kalın, etli, mumsu tabakalı","Yüzeye yakın, geniş alana yayılmış"],["L","Çok geniş, ince, su üstünde yüzen","Uzun, esnek, hava boşluklu","Göl tabanındaki çamurda"],
    ["M","İğne biçiminde, mumsu tabakalı","Odunsu, koni biçimli taç","Derine ve yanlara uzanan"],["N","Çok geniş, ucu sivri ve damla akıtan","İnce, başka ağaçlara tırmanan","Yüzeysel"]],w=[5,17,17,17])
q("veri_yorumlama","tablolu","kolay",
"Botanik bahçesinin rehberi, farklı ortamlardan getirilmiş dört bitkinin yaprak, gövde ve kök özelliklerini bir bilgi panosuna yazmış; ancak bitkilerin geldiği bölgeleri yazmayı unutmuştur.\n\n**Panodaki bilgilere göre hangi bitki sıcak ve kurak çöl ortamına uyumludur?**",
["K","L","M","N"],
[None,"Yüzen geniş yapraklar ve hava boşluklu gövde suda yaşamaya uyumdur.",
 "İğne yapraklı, koni biçimli ağaçlar soğuk ve karlı bölgelere uyumludur.",
 "Damla akıtan geniş yapraklar ve tırmanıcı gövde bol yağışlı tropik ormanlara uyumdur."],
"Çöl ortamında su az olduğu için bitkinin su kaybını azaltması, suyu depolaması ve seyrek yağmuru hızla alması gerekir. Tabloda K'nin yaprakları diken biçiminde (su kaybını azaltır), gövdesi etli ve mumsu (su depolar, buharlaşmayı azaltır), kökleri yüzeye yakın ve geniş alana yayılmıştır (yağmur suyunu hızla emer). L suda, M soğuk bölgelerde, N tropik ormanda yaşamaya uyumludur.","P10")
# 11
GEM["P11"]=("""One panel: a textbook cut-away side view of a still freshwater pond about one metre deep. A water lily plant is rooted in the muddy bottom with a thick rhizome. Several very long, flexible leaf stalks rise from the rhizome to the surface; one stalk is shown cut open in a circular zoom inset on the right, revealing many large air channels (holes) running through it. At the surface, broad, round, flat, waxy leaves float, and one pink-white flower opens above the water. Fish and pebbles at the bottom. No text, no numbers, no arrows.""",[])
q("neden_sonuc","görselli","kolay",
"Bir göl kenarında inceleme yapan Hilal, nilüfer bitkisinin kesit çizimini rehber kitapta buluyor. Hilal, çizimdeki yaprak sapının kesitinde gördüğü yapıyı merak ediyor.\n\n**Çizimde büyütülerek gösterilen yaprak sapı yapısının nilüfere sağladığı yarar hangisidir?**",
["Sapın hafif kalmasını ve köklere hava taşınmasını sağlayarak yaprakların su yüzeyinde kalmasına yardım eder.",
 "Sapın içinde suyu depolayarak bitkinin kurak dönemlerde yaşamasını sağlar.",
 "Sapı sertleştirerek bitkinin dalgalara karşı dik durmasını sağlar.",
 "Yaprakların su altında kalmasını sağlayarak güneş ışığından korur."],
[None,"Nilüfer suyun içinde yaşar; su depolamaya ihtiyacı yoktur. Kesitteki boşluklar havayla doludur.",
 "Sap esnek ve hava boşlukludur; sert değildir, su hareketine göre eğilebilir.",
 "Nilüferin yaprakları su yüzeyinde yüzer; ışığı alabilmek için yüzeyde kalması gerekir."],
"Çizimdeki büyütülmüş kesitte nilüferin uzun ve esnek yaprak sapının içinde çok sayıda hava kanalı görülmektedir. Bu kanallar sapı hafifletir, yaprakların su yüzeyinde yüzmesine yardım eder ve havanın çamurdaki köklere ulaşmasını sağlar. Su yüzeyindeki geniş yapraklar da ışığı en iyi biçimde alır. B seçeneği çöl bitkilerinin adaptasyonunu su bitkisine aktaran öğrencinin çeldiricisidir.","P11")
# 12
CIZ["P12"]=diyalog([("Nisa","Adaptasyonlar kalıtsaldır; bir canlının yaşamı boyunca sonradan kazandığı bir özellik adaptasyon sayılmaz."),
                    ("Oğuz","Bir canlı yeni bir ortama taşınırsa ihtiyaç duyduğu adaptasyonu birkaç hafta içinde geliştirir."),
                    ("Rüya","Bir türün bireyleri arasındaki farklılıklar, ortam değiştiğinde bazı bireylerin hayatta kalmasını sağlayabilir.")])
q("gorus_degerlendirme","görselli","zor",
"Fen kulübündeki bir tartışmada üç öğrencinin adaptasyonla ilgili görüşleri kulüp panosuna not edilmiştir.\n\n**Panodaki görüşlerden hangileri bilimsel bilgilerle uyumludur?**",
["Nisa ve Rüya","Yalnız Nisa","Nisa ve Oğuz","Oğuz ve Rüya"],
[None,"Rüya da haklıdır; varyasyon olmasaydı ortam değiştiğinde hayatta kalabilecek birey bulunmayabilirdi.",
 "Oğuz'un görüşü yanlıştır; canlılar ihtiyaç duydukları kalıtsal özelliği birkaç haftada geliştiremez.",
 "Oğuz yanılmaktadır; adaptasyonlar kuşaklar boyunca doğal seçilimle oluşur."],
"Adaptasyonlar, canlının yaşadığı ortamda hayatta kalmasını ve üremesini kolaylaştıran kalıtsal özelliklerdir; sonradan kazanılan özellikler adaptasyon değildir (Nisa doğru). Bir türün bireyleri arasındaki kalıtsal farklılıklar (varyasyon) sayesinde ortam değiştiğinde bazı bireyler hayatta kalıp üreyebilir (Rüya doğru). Oğuz'un görüşü, canlının ihtiyacına göre kısa sürede adaptasyon geliştirdiği yanılgısıdır.","P12")
# 13
CIZ["P13"]=tab(["Arpa çeşidi","Tuzlu toprağa dayanıklılık","Su ihtiyacı","Kök derinliği"],[["K","Düşük","Az","Derin"],["L","Yüksek","Az","Derin"],["M","Yüksek","Çok","Yüzeysel"],["N","Düşük","Çok","Yüzeysel"]],w=[11,13,10,10])
q("karar_tasarim","tablolu","orta",
"Konya'da tarlası olan Zafer Bey'in toprağı tuzludur, bölgeye yılda az yağış düşer ve yeraltı suyu derindedir. Zafer Bey, tohum bayisinin dört arpa çeşidiyle ilgili hazırladığı tabloyu inceliyor.\n\n**Zafer Bey'in tarlasının koşullarına en uygun arpa çeşidi hangisidir?**",
["L","K","M","N"],
[None,"K az su ister ve derine kök salar ama tuzlu toprağa dayanıklılığı düşüktür.",
 "M tuza dayanıklıdır ama çok su ister ve kökleri derindeki suya ulaşamaz.",
 "N'nin özelliklerinden hiçbiri bu tarlanın koşullarına uygun değildir."],
"Tarlanın üç koşulu vardır: toprak tuzlu, yağış az, yeraltı suyu derinde. Bu nedenle tuza dayanıklılığı yüksek, su ihtiyacı az ve kökleri derine inen bir çeşit gerekir. Tabloda bu üç özelliği birlikte taşıyan tek çeşit L'dir. K ve M, üç koşuldan ikisine uyduğu için en güçlü çeldiricilerdir; birer özellikleri tarlanın koşullarına uymaz.","P13")
# 14
CIZ["P14"]=agac(["Adaptasyonlar kalıtsaldır.",
 "Varyasyon, aynı türün bireyleri arasındaki farklılıklardır.",
 "Bronzlaşma bir adaptasyondur.",
 "     ?     ",
 "Canlılar ihtiyaç duyunca adaptasyon geliştirir.",
 "Kaktüsün dikenleri su kaybını artırır.",
 "Penguenin yağ tabakası ısı kaybını azaltır."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P14",kurgu="KG9",
 k="Hayvanat bahçesinin eğitim birimi, ziyaretçiler için hazırladığı ağacın son basamağındaki bir kutuyu yenilemek üzere boşaltmış. Yanıt levhasında hatasız yolun 2. çıkışta bittiği yazılı ve levha değiştirilmeyecek.\n\n**Levhanın doğru kalması için boş kutuya hangisi yazılmalıdır?**",
 s=["Develer hörgüçlerinde su depolar.",
 "Çöl tilkisinin büyük kulakları ısı kaybını artırır.",
 "Benzer ortamlardaki farklı türler benzer adaptasyonlar gösterebilir.",
 "Varyasyon, türün değişen çevrede yaşama şansını artırır."],
 cel=[None,
 "Büyük kulaklar vücut ısısının dışarı verilmesini kolaylaştırır; ifade doğru olduğu için yol 1. çıkışta biter.",
 "Kutup tilkisi ile kutup ayısının beyaz kürkü buna örnektir; doğru ifade ziyaretçiyi 1. çıkışa götürür.",
 "Farklı özellikteki bireylerden bazıları yeni koşullara uyabilir; ifade doğrudur ve 2. çıkışa götürmez."],
 coz="2. çıkışın yolu D, D, Y'dir. Adaptasyonlar kalıtsaldır ve varyasyon aynı türün bireyleri arasındaki farklılıktır; ilk iki karar doğrudur. Boş kutuda Y denmesi için yanlış bir ifade gerekir. Develerin hörgücünde su değil yağ depolanır; yanlış olan ifade budur. Öteki üç ifade doğru olduğundan yolu 1. çıkışa götürür.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))
# 15
CIZ["P15"]=dy_tablo(["Adaptasyon, canlının yaşadığı ortamda hayatta kalma ve üreme şansını artıran kalıtsal özelliktir.","Kutup ayısının beyaz kürkü, karda avına fark edilmeden yaklaşmasını kolaylaştırır.",
                     "Bir türün bütün bireyleri birbirinin tıpatıp aynısıdır.","Spor yaparak gelişen kaslar bir adaptasyondur.","Çöl tilkisinin büyük kulakları vücut ısısının atılmasına yardım eder."])
q("dy_dizisi","tablolu","orta",
"Ünite sonu tekrarında Gökhan Bey, öğrencilerine beş ifadeden oluşan bir doğru-yanlış etkinliği dağıtıyor.\n\n**Etkinlikteki ifadeleri doğru değerlendiren bir öğrencinin yukarıdan aşağıya yazacağı sıra hangisidir?**",
["D - D - Y - Y - D","D - D - Y - D - D","D - Y - Y - Y - D","D - D - D - Y - D"],
[None,"Spor yaparak gelişen kaslar sonradan kazanılmıştır ve yavrulara geçmez; adaptasyon değildir.",
 "Kutup ayısının beyaz kürkü karda kamuflaj sağlar; 2. ifade doğrudur.",
 "Bir türün bireyleri arasında farklılıklar (varyasyon) vardır; 3. ifade yanlıştır."],
"1. ifade adaptasyonun tanımıdır (D). 2. ifade doğrudur; beyaz kürk karda kamuflaj sağlar (D). 3. ifade yanlıştır; aynı türün bireyleri arasında varyasyon vardır (Y). 4. ifade yanlıştır; spor yapmakla gelişen kaslar sonradan kazanılır, kalıtsal değildir (Y). 5. ifade doğrudur; büyük kulaklar ısı atımını kolaylaştırır (D). Sıra D - D - Y - Y - D olur.","P15")
# 16
GEM["P16"]=("""One panel, side view on a classroom table: two identical clear glass bowls filled with ice cubes and cold water. A student's two hands (only forearms and hands visible, normal skin, sleeves rolled up) are each inside a transparent zip-lock plastic bag and dipped into the bowls at the same depth. The LEFT bag is a double bag whose space between the two layers is filled with a thick, even layer (about 2 cm) of white solid vegetable shortening (fat) surrounding the hand. The RIGHT bag is an identical double bag with nothing between the layers, the hand only inside thin plastic. A stopwatch lies on the table between the bowls. No text, no numbers.""",["Sol el","Sağ el"])
q("deney_tasarimi","görselli","orta",
"Kutup hayvanlarındaki yağ tabakasının işlevini anlamak isteyen Burcu, iki elini de çift katlı birer plastik poşete sokuyor. Sol eldeki poşetin katları arasını katı bitkisel yağla dolduruyor, sağ eldekini boş bırakıyor. Sonra iki elini aynı anda buzlu suya daldırıp hangi elin önce üşüdüğünü not ediyor.\n\n**Burcu'nun sağ elinde de çift katlı poşet kullanmasının amacı hangisidir?**",
["İki el arasındaki tek farkın yağ tabakası olmasını sağlamak","Sağ elin buzlu suyla doğrudan temas etmesini sağlamak",
 "Deneyin bağımlı değişkenini oluşturmak","Sol eldeki yağın suya karışmasını önlemek"],
[None,"Sağ el de poşet içindedir; poşetin amacı eli suya değdirmek değil, iki eli aynı koşulda tutmaktır.",
 "Bağımlı değişken ellerin üşüme süresidir; poşet kullanmak bir kontrol koşuludur.",
 "Yağın suya karışmasını sol eldeki poşet önler; sağ eldeki poşetin bununla ilgisi yoktur."],
"Deneyde bağımsız değişken yağ tabakasının bulunup bulunmamasıdır. Sağ el de aynı çift katlı poşete sokulduğu için iki el arasında poşetin, su sıcaklığının ve daldırma derinliğinin etkisi eşitlenir; tek fark yağ tabakası olur. Böylece sol elin daha geç üşümesi yalnız yağ tabakasına bağlanabilir. Bu deney, foklarda ve kutup ayılarında deri altındaki kalın yağ tabakasının ısı kaybını azalttığını modeller.","P16")
# 17
q("karar_tasarim","uzun şıklı","orta",
"Bir hayvanat bahçesi, Sahra Çölü'nden getirilen çöl tilkileri (fennek) için yeni bir bölüm yapacak. Mimar dört farklı tasarım öneriyor.\n\n**Çöl tilkisinin yaşadığı ortama uyumlu özellikleri düşünüldüğünde en uygun tasarım hangisidir?**",
["Kumlu zeminli, gündüz sıcak ve kuru, tilkilerin kazarak yuva yapabileceği derin kum katmanı bulunan bölüm",
 "Karlı zeminli, serin ve nemli, tilkilerin saklanabileceği kaya kovukları bulunan bölüm",
 "Çimenlik zeminli, sürekli fıskiyeyle nemlendirilen, gölgelik ağaçlarla kaplı bölüm",
 "Beton zeminli, klimayla serin tutulan, tilkilerin dinlenebileceği yükseltilmiş platformlu bölüm"],
[None,"Kalın kürkü olmayan, büyük kulaklarıyla ısı atan çöl tilkisi soğuk ve karlı ortama uyumlu değildir.",
 "Çöl tilkisi kuru ortama uyumludur; sürekli nemli ve çimenlik zemin onun ortamını yansıtmaz.",
 "Beton zemin tilkinin kum kazma davranışına uygun değildir; serin tutmak da çöl koşullarından uzaktır."],
"Çöl tilkisi sıcak ve kuru çöle uyumludur: büyük kulakları ısı atmasını, açık kum rengi kürkü kamuflajı, kalın tüylü ayak tabanları sıcak kumda yürümeyi sağlar; gündüzün sıcağından korunmak için kumda yuva kazar. Kumlu, sıcak ve kuru, kazılabilir derin kum katmanı olan tasarım bu özelliklerin hepsine uygundur. B seçeneği kutup tilkisinin ortamını tarif ettiği için güçlü bir çeldiricidir.")
# 18
q("olumsuz_kok","bağlam","orta",
"Kuzey Kutbu'nda yaşayan kutup ayısının bazı özellikleri şunlardır: yoğun ve kalın kürk, deri altında kalın yağ tabakası, küçük kulaklar ve beyaz renkli tüyler.\n\n**Bu özelliklerden hangisinin asıl işlevi vücut ısısının kaybını azaltmak <u>değildir</u>?**",
["Tüylerinin beyaz renkte olması","Kürkünün yoğun ve kalın olması","Deri altında kalın yağ tabakası bulunması","Kulaklarının küçük olması"],
[None,"Yoğun kürk vücut ile soğuk hava arasında yalıtım sağlar; ısı kaybını azaltır.",
 "Kalın yağ tabakası hem karada hem buzlu suda ısı kaybını azaltır.",
 "Küçük kulaklar, ısının kaybedildiği yüzeyi küçülterek ısı kaybını azaltır."],
"Yoğun kürk, kalın yağ tabakası ve küçük kulaklar, soğuk ortamda vücut ısısının dışarı kaybını azaltan adaptasyonlardır. Tüylerin beyaz rengi ise ayının karlı ve buzlu ortamda fark edilmeden avına yaklaşmasını sağlar; bu bir kamuflaj adaptasyonudur. Bu nedenle renk özelliğinin asıl işlevi ısı korumak değil, gizlenmektir.")
# 19
GEM["P19"]=("""Two panels side by side showing the same Arctic tundra landscape in late spring. Panel 1 (normal year): the ground is still covered with white snow; an Arctic fox with white winter fur sits on the snow and is hard to see; a snowy owl flies high in the sky. Panel 2 (warm year, early snowmelt): the snow has already melted, the ground is brown soil with low brown-green shrubs and grey rocks; an Arctic fox with the same white winter fur sits on the brown ground and stands out very clearly; the same snowy owl is flying overhead, looking down toward it. Same fox size and pose in both panels. No text, no numbers.""",["Normal yıl","Karın erken eridiği yıl"])
q("varsayim","görselli","zor",
"Kutup tilkileri kışın beyaz, yazın kahverengi kürke sahiptir ve kürk değişiminin zamanı bireyden bireye biraz farklıdır. Bir ekolog, son yıllarda karın ilkbaharda giderek erken eridiğini gözlemliyor ve iki farklı yıldan fotoğraflar çekiyor.\n\n**Karın erken erimesi birçok yıl boyunca sürseydi, birçok kuşak sonra tilki topluluğunda hangisi beklenirdi?**",
["Kürkünü ilkbaharda daha erken kahverengiye çeviren bireylerin oranı artardı.",
 "Bütün tilkiler aynı yıl içinde kürklerini istedikleri zaman değiştirmeyi öğrenirdi.",
 "Beyaz kürkün daha uzun süre kalması tilkilerin hayatta kalmasını kolaylaştırırdı.",
 "Tilkilerin kürk rengi ortam değişikliğinden hiç etkilenmezdi."],
[None,"Kürk değişiminin zamanı kalıtsaldır; tilkiler bunu isteyerek ya da öğrenerek değiştiremez.",
 "Fotoğrafta karsız zeminde beyaz tilki çok belirgindir; uzun süren beyazlık avcılara ve avına karşı dezavantajdır.",
 "Ortama uymayan renkteki bireyler daha çok fark edildiği için topluluk zamanla etkilenir."],
"İkinci fotoğrafta kar erimiş, zemin kahverengiye dönmüştür; beyaz kürklü tilki bu zeminde kolayca fark edilir ve hem avcılardan korunması hem de avına sezdirmeden yaklaşması zorlaşır. Toplulukta kürk değiştirme zamanı bakımından kalıtsal farklılıklar (varyasyon) bulunduğundan, kürkünü daha erken değiştiren bireyler daha çok hayatta kalıp ürer. Böylece doğal seçilimle bu bireylerin oranı kuşaklar içinde artar.","P19")
# 20
CIZ["P20"]=cizgi2([0,2,4,6,8,10,12],[[1000,300,40,0,0,0,0],[5,5,6,8,60,400,900]],["Antibiyotiğe duyarlı bakteriler","Antibiyotiğe dirençli bakteriler"],"Gün","Bakteri sayısı (bin)",ylim=(-30,1450),gen=(5.6,3.1),leg="upper center")
q("veri_yorumlama","grafikli","zor",
"Bir hastanın vücudundaki bakteri topluluğunda antibiyotiğe duyarlı ve dirençli bakteriler bulunmaktadır. Hasta ilk altı gün antibiyotik kullanıyor; doktorun önerisine uymayıp ilacı erken bırakıyor. Laboratuvar sonuçları grafikte temsilî verilerle gösterilmiştir.\n\n**Grafiğe göre 6. günden sonra bakteri topluluğunda görülen değişim nasıl açıklanır?**",
["Antibiyotik duyarlı bakterileri yok etmiş, hayatta kalan dirençli bakteriler çoğalmıştır.",
 "Duyarlı bakteriler antibiyotiğe alışarak dirençli bakterilere dönüşmüştür.",
 "Antibiyotik, dirençli bakterilerin sayısını doğrudan artırmıştır.",
 "İlaç bırakılınca duyarlı bakteriler yeniden çoğalmaya başlamıştır."],
[None,"Duyarlı bakteriler 6. günde sıfıra inmiştir; dönüşüm değil, ayıklanma olmuştur.",
 "Dirençli bakteriler ilk günlerde neredeyse hiç artmamıştır; artış rakipleri ortadan kalkınca başlamıştır.",
 "Grafikte duyarlı bakteri sayısı 6. günden sonra sıfırda kalmıştır."],
"Grafikte duyarlı bakteri sayısı antibiyotik kullanılan ilk günlerde hızla düşüp 6. günde sıfıra inmiş, dirençli bakteri sayısı ise başta çok az iken 6. günden sonra hızla artmıştır. Topluluktaki kalıtsal farklılıklar nedeniyle antibiyotik duyarlı bakterileri ayıklamış, dirençli olanlar hayatta kalıp çoğalmıştır; bu bir doğal seçilim örneğidir. B seçeneği, bakterilerin ilaca \"alışarak\" direnç kazandığı yanılgısıdır.","P20")
# 21
CIZ["P21"]=tab(["Bitki türü","Yaşadığı bölgenin yıllık yağışı (mm)","Ortalama yaprak alanı (cm²)","Yaprak yüzeyi"],
   [["Muz","2500","15 000","İnce, mumsuz"],["Ihlamur","700","60","İnce, az mumlu"],["Zeytin","400","6","Kalın, mumsu, alt yüzü tüylü"],["Kekik","250","0,5","Küçük, tüylü, kokulu yağlı"]],w=[9,14,13,16])
q("karsilastirma","tablolu","orta",
"Bir lise öğrencisi, yağışı farklı bölgelerde yaşayan dört bitkinin yapraklarını inceleyip ölçümlerini tabloya yazıyor.\n\n**Tablodaki verilere dayanarak yapılabilecek en uygun genelleme hangisidir?**",
["Yağışı az olan bölgelerdeki bitkilerin yaprakları küçüktür ve su kaybını azaltan örtülere sahiptir.",
 "Yağışı az olan bölgelerdeki bitkiler, daha çok su toplamak için geniş yapraklıdır.",
 "Yaprak alanı ile bölgenin yağışı arasında herhangi bir ilişki yoktur.",
 "Bütün bitkilerin yaprakları, yağış miktarı arttıkça kalınlaşır ve mumlanır."],
[None,"Tabloda yağış azaldıkça yaprak alanı 15 000 cm²'den 0,5 cm²'ye küçülmüştür; ilişki terstir.",
 "Yağış azaldıkça yaprak alanı düzenli olarak küçülmektedir; açık bir ilişki vardır.",
 "Kalın ve mumsu yapraklar en az yağış alan zeytinde görülür; ilişki ters kurulmuştur."],
"Tabloda yağış 2500 mm'den 250 mm'ye azaldıkça ortalama yaprak alanı 15 000 cm²'den 0,5 cm²'ye küçülmektedir; kurak bölge bitkilerinin yaprakları da kalın, mumsu ya da tüylüdür. Küçük yaprak yüzeyi ve mumsu, tüylü örtüler terleme yoluyla su kaybını azaltır; bu özellikler kurak ortama uyumdur. B seçeneği, \"geniş yaprak daha çok su toplar\" yanılgısına dayanır.","P21")
# 22
GEM["P22"]=("""Two panels side by side. Panel 1: a group of emperor penguins huddled tightly together on Antarctic ice during a snowstorm, side view, their thick black-and-white feathers visible. Panel 2: underwater view of a single emperor penguin swimming fast through clear blue water chasing small silver fish; its streamlined torpedo-shaped body is stretched out and its short, stiff, paddle-like flippers (wings) are clearly visible mid-stroke, feet trailing behind like a rudder. No text, no numbers, no arrows.""",["Buz üstünde","Su altında"])
q("neden_sonuc","görselli","kolay",
"Antarktika'da çalışan bir araştırmacı, imparator penguenlerini hem buzun üstünde hem de su altında fotoğraflıyor.\n\n**Su altındaki fotoğrafta görülen kanat yapısının penguene sağladığı yarar hangisidir?**",
["Suyun içinde kürek gibi çekerek hızlı yüzmesini ve avlanmasını sağlar.","Havada uzun mesafeler uçmasını sağlar.",
 "Buz üstünde dengesini koruyarak hızlı koşmasını sağlar.","Soğukta vücut ısısını korumak için yağ depolamasını sağlar."],
[None,"Penguenlerin kısa, sert, kürek biçimli kanatları uçmaya uygun değildir.",
 "Su altındaki fotoğraf kanadın yüzerken kullanıldığını gösterir; buz üstünde dengede ayaklar ve kuyruk rol oynar.",
 "Yağ depolayan yapı deri altındaki yağ tabakasıdır; kanadın işlevi bu değildir."],
"Su altındaki fotoğrafta penguenin akış biçimli gövdesi ve kısa, sert, kürek biçimli kanatları görülmektedir. Bu kanatlar suyu güçlü biçimde iterek penguenin hızlı yüzmesini ve balık avlamasını sağlar. Buz üstündeki fotoğraf ise penguenlerin soğukta birbirine sokularak ısı kaybını azalttığını gösterir. Penguenler uçamaz; B seçeneği kanadı olan her kuşun uçtuğu yanılgısına dayanır.","P22")
# 23
CIZ["P23"]=tab(["Canlı","Özellik","İşlevi"],
   [["Bukalemun","Renk değiştirebilme","Bulunduğu ortama uyup düşmanlarından gizlenme"],["Kirpi","Sırtındaki dikenler","Düşmanlarına karşı korunma"],
    ["Ördek","Perdeli ayaklar","Suda kürek gibi iterek yüzme"],["Deve","Hörgüç","Uzun yolculuklar için su depolama"]],w=[10,16,30])
q("hata_bulma","tablolu","kolay",
"Kaya, \"Hayvanlarda adaptasyon\" sunumu için bazı hayvanların özelliklerini ve bu özelliklerin işlevlerini tabloya yazıyor. Öğretmeni tabloda bir hata olduğunu söylüyor.\n\n**Kaya'nın tablosunda hangi canlının satırında hata yapılmıştır?**",
["Deve","Bukalemun","Kirpi","Ördek"],
[None,"Bukalemun renk değiştirerek ortama uyar ve gizlenir; satır doğrudur.",
 "Kirpinin dikenleri düşmanlara karşı korunma sağlar; satır doğrudur.",
 "Ördeğin perdeli ayakları yüzmeyi kolaylaştırır; satır doğrudur."],
"Tablodaki deve satırında hörgücün su depoladığı yazılmıştır; bu yaygın bir kavram yanılgısıdır. Devenin hörgücü yağ depolar; deve besin bulamadığında bu yağı kullanır. Bukalemunun renk değiştirmesi, kirpinin dikenleri ve ördeğin perdeli ayakları ise yazılan işlevleriyle doğru eşleştirilmiştir. Bu özelliklerin hepsi canlıların yaşadıkları ortama uyumlarını sağlayan kalıtsal özelliklerdir.","P23")
# 24
CIZ["P24"]=tab(["Dönem","Adadaki küçük, yumuşak tohumlar","Adadaki büyük, sert tohumlar","Ortalama gaga kalınlığı (mm)"],
   [["Kuraklıktan önce","Bol","Az","9,2"],["Kuraklık yılı","Çok az","Bol (kuraklığa dayanıklı)","Ölçülmedi"],["Kuraklıktan sonra doğan yavrular","Az","Bol","9,7"]],w=[16,15,15,12])
q("veri_yorumlama","tablolu","zor",
"Bir adadaki ispinoz türünde bireylerin gaga kalınlıkları birbirinden biraz farklıdır. Kalın gagalı bireyler sert tohumları kırabilir; ince gagalılar yalnız küçük, yumuşak tohumlarla beslenebilir. Araştırmacılar, adada yaşanan şiddetli bir kuraklık öncesinde ve sonrasında topladıkları verileri tabloya yazıyor.\n\n**Tablodaki verilere göre kuraklıktan sonra doğan yavruların gagalarının daha kalın olması en iyi nasıl açıklanır?**",
["Kuraklıkta kalın gagalı bireyler sert tohumları kırabildiği için daha çok hayatta kalıp üremiş, gaga özelliklerini yavrularına aktarmıştır.",
 "Kuraklıkta ispinozlar sert tohumları kırabilmek için gagalarını kalınlaştırmış, bu değişikliği yavrularına aktarmıştır.",
 "Kuraklık, ispinozların gaga kalınlığını belirleyen genleri hedefli olarak değiştirmiştir.",
 "Sert tohumlarla beslenen ispinozların gagaları yıpranarak kalınlaşmıştır."],
[None,"Bir kuş yaşamı boyunca gagasını isteyerek kalınlaştıramaz; kazanılmış özellikler yavrulara geçmez.",
 "Kuraklık genleri hedefli olarak değiştirmez; toplulukta zaten var olan farklılıklar arasından seçim yapar.",
 "Kullanımla oluşan değişiklikler yavrulara aktarılmaz; ayrıca gaga yıpranmakla kalınlaşmaz."],
"Tabloda kuraklık yılında küçük, yumuşak tohumlar çok azalmış, büyük ve sert tohumlar bol kalmıştır. Toplulukta gaga kalınlığı bakımından kalıtsal farklılıklar bulunduğundan, sert tohumları kırabilen kalın gagalı bireyler daha çok beslenip hayatta kalmış ve üremiştir. Bu nedenle sonraki kuşakta ortalama gaga kalınlığı 9,2 mm'den 9,7 mm'ye çıkmıştır; bu bir doğal seçilim örneğidir. B seçeneği kazanılmış özelliklerin yavrulara geçtiği yanılgısını yansıtır.","P24")
# 25
GEM["P25"]=("""Two panels side by side showing the same adult hiker standing still on deep fresh snow, side view; the snow is drawn as a cut-away cross-section so the sinking depth is visible. Panel 1: the hiker wears ordinary narrow winter boots and has sunk into the snow up to the knees. Panel 2: the same hiker wears large, wide, oval snowshoes (frame with webbing) strapped to the boots and has sunk only a few centimetres. The undisturbed snow surface is at the same height in both panels. No animals, no text, no numbers.""",["Botla","Kar ayakkabısıyla"])
q("model_benzetme","görselli","kolay",
"Dağcılık kulübü eğitmeni Tamer Bey, kar ayakkabısının nasıl çalıştığını gösteren fotoğrafları paylaşıyor ve öğrencilerden bu buluşun doğada bir benzerini bulmalarını istiyor.\n\n**Kar ayakkabısının fotoğraflarda görülen işlevine benzeyen adaptasyon aşağıdakilerden hangisidir?**",
["Kar tavşanının arka ayaklarının çok geniş ve tüylü olması","Kutup ayısının deri altında kalın yağ tabakası bulunması",
 "Ördeğin parmakları arasında perde bulunması","Penguenlerin soğukta birbirine sokulması"],
[None,"Yağ tabakası ısı kaybını azaltır; karda batmayı önlemekle ilgili değildir.",
 "Perdeli ayak suda yüzmeyi kolaylaştırır; karın üstünde batmadan yürümekle ilgili değildir.",
 "Bu davranış ısı kaybını azaltır; ağırlığın geniş yüzeye dağıtılmasıyla ilgisi yoktur."],
"Fotoğraflarda kar ayakkabısı giyen kişi, aynı ağırlıkta olmasına rağmen karda çok daha az batmıştır; çünkü kar ayakkabısı ağırlığı geniş bir yüzeye dağıtır. Kar tavşanının çok geniş ve tüylü arka ayakları da aynı biçimde çalışır ve tavşanın yumuşak karda batmadan hızla kaçmasını sağlar. Bu, ortama uyumu sağlayan kalıtsal bir özelliktir. Diğer seçeneklerdeki adaptasyonlar ısı korunması ya da yüzmeyle ilgilidir.","P25")
# 26
q("karar_tasarim","uzun şıklı","zor",
"Bir tekstil firması, Kuzey Kutbu'ndaki araştırma istasyonunda çalışacak bilim insanları için hafif ve çok sıcak tutan bir mont tasarlamak istiyor. Tasarımcılar doğadaki canlılardan esinlenmeye karar veriyor.\n\n**Tasarımcıların esinlenmesi en uygun olan canlı ve özellik hangi seçenekte verilmiştir?**",
["Kutup ayısının yoğun kürkü ve tüylerinin arasında hava tutan yapısı",
 "Çöl tilkisinin büyük kulakları ve açık renkli ince kürkü",
 "Devenin uzun kirpikleri ve kapanabilen burun delikleri",
 "Bukalemunun bulunduğu ortama göre renk değiştirebilmesi"],
[None,"Büyük kulaklar ve ince kürk ısıyı atmaya yarar; soğukta sıcak tutan bir mont için ters bir örnektir.",
 "Bu özellikler deveyi kum fırtınasından korur; ısı yalıtımıyla ilgili değildir.",
 "Renk değiştirme gizlenmeye yarar; ısı korunmasıyla ilgili değildir."],
"Firmanın ihtiyacı soğukta vücut ısısını koruyan hafif bir malzemedir. Kutup ayısının yoğun kürkü ve tüylerin arasında tutulan hava, ısının vücuttan dışarı çıkmasını engelleyen etkili bir yalıtım sağlar; hafif ve sıcak bir mont için en uygun örnek budur. Çöl tilkisinin özellikleri ise sıcak ortamda ısıyı dışarı atmaya yöneliktir. Canlılardaki adaptasyonları örnek alan bu tür tasarımlar günlük yaşamda pek çok üründe kullanılır.")
# 27
q("varsayim","bağlam","zor",
"Bir ülkede yalnız tek bir mısır çeşidi ekiliyor ve bütün tarlalardaki bitkiler kalıtsal özellikleri bakımından birbirinin neredeyse aynısıdır. Bir yıl, daha önce görülmemiş bir mantar hastalığı ülkeye giriyor.\n\n**Bu durumda tarlalarda aşağıdakilerden hangisinin yaşanması en olasıdır?**",
["Bitkilerden biri hastalığa yakalanıyorsa çoğunun yakalanması ve verimin büyük ölçüde düşmesi",
 "Bitkilerin hastalığı görünce kısa sürede direnç geliştirip bunu tohumlarına aktarması",
 "Bitkilerin yarısının hastalanması, diğer yarısının ise dirençli olduğu için sağlam kalması",
 "Bitkiler birbirine çok benzediği için hastalığın bir tarladan ötekine geçememesi"],
[None,"Bitkiler ihtiyaç duyunca direnç geliştiremez; direnç ancak toplulukta zaten var olan kalıtsal farklılıklarla ortaya çıkabilir.",
 "Bitkiler kalıtsal olarak neredeyse aynı olduğundan dirençli bir grubun bulunması beklenmez.",
 "Bitkilerin benzer olması hastalığın yayılmasını engellemez, aksine kolaylaştırır."],
"Bir toplulukta varyasyon, yani bireyler arasında kalıtsal farklılık olması, ortam değiştiğinde bazı bireylerin hayatta kalmasını sağlar. Bütün mısır bitkileri kalıtsal olarak neredeyse aynı olduğundan, hastalığa karşı savunmasız olan bir bitki ile ötekiler de savunmasızdır ve hastalık bütün tarlalara yayılabilir. B seçeneği, canlıların ihtiyaç anında kalıtsal özellik geliştirdiği yanılgısını taşır.")
# 28
GEM["P28"]=("""Four panels side by side, each showing one animal in its natural setting, textbook illustration. Panel 1: a green chameleon on a green leafy branch, its body colour closely matching the leaves. Panel 2: a long thin brown stick insect resting along a brown twig, almost impossible to distinguish from the twig. Panel 3: a snowshoe hare with pure white winter fur crouching on white snow, nearly invisible. Panel 4: a male peacock standing on a lawn with its huge, brightly coloured, eye-spotted tail feathers fully fanned out, very conspicuous, a plain brown peahen nearby watching it. No text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Doğa tarihi müzesindeki \"Gizlenme ustaları\" bölümüne konacak fotoğrafları seçen küratör, dört fotoğraftan birinin bu bölüme uygun olmadığını fark ediyor.\n\n**Hangi fotoğraftaki özellik kamuflaja örnek <u>değildir</u>?**",
["4","1","2","3"],
[None,"Bukalemun yaprakların rengine uyarak gizlenmektedir; bu bir kamuflajdır.",
 "Çubuk böceği bulunduğu dala benzeyerek gizlenmektedir.",
 "Beyaz kürklü tavşan karda zor fark edilmektedir; bu bir kamuflajdır."],
"1, 2 ve 3. fotoğraflardaki canlılar bulundukları ortamın rengine ya da biçimine benzeyerek fark edilmeyi zorlaştırır; bunlar kamuflaj örnekleridir. 4. fotoğraftaki erkek tavus kuşu ise parlak renkli, büyük kuyruğuyla çok dikkat çekmektedir; bu özellik gizlenmeye değil, dişiyi etkileyerek eş bulmaya yarar. Tavus kuşunun kuyruğu da üremeyi kolaylaştıran kalıtsal bir özelliktir ama kamuflaj değildir.","P28")
# 29
CIZ["P29"]=cizgi2([6,8,10,12,14,16,18,20,22,24],[[34.5,35,36.5,38,39.5,40.5,40,38.5,37,35.5],[37,37,37,37,37,37,37,37,37,37]],["Deve","İnsan"],"Saat","Vücut sıcaklığı (°C)",ylim=(33,42),gen=(5.6,3),leg="lower right")
q("neden_sonuc","grafikli","zor",
"Çölde suya ulaşamayan bir devenin ve aynı ortamda gölgede dinlenen bir insanın vücut sıcaklıkları bir gün boyunca ölçülüyor. İnsan vücudu fazla ısıyı terleyerek atar ve terlemek su kaybına yol açar.\n\n**Grafikteki ölçümlere göre devenin vücut sıcaklığının gün içinde değişebilmesi deveye nasıl bir yarar sağlar?**",
["Gündüz ısıyı terlemeden vücudunda biriktirip geceleyin serin havada attığı için su kaybını azaltır.",
 "Vücut sıcaklığını gün boyunca sabit tuttuğu için çölün sıcağından etkilenmez.",
 "Gündüz vücut sıcaklığını düşürerek çöl sıcağından korunur.",
 "Geceleyin vücut sıcaklığını yükselterek soğuktan korunur."],
[None,"Grafikte sıcaklığı sabit kalan insandır; devenin sıcaklığı gün içinde yaklaşık 34,5 °C ile 40,5 °C arasında değişir.",
 "Devenin vücut sıcaklığı gündüz düşmemiş, öğleden sonra en yüksek değerine çıkmıştır.",
 "Gece devenin vücut sıcaklığı düşmektedir; grafik bu yargıyla çelişir."],
"Grafikte insanın vücut sıcaklığı gün boyunca 37 °C'de sabit kalırken devenin sıcaklığı sabah 34,5 °C'den öğleden sonra 40,5 °C'ye çıkmış, gece yeniden düşmüştür. İnsan sıcaklığını sabit tutmak için terler ve su kaybeder. Deve ise gündüz ısıyı terlemeden vücudunda biriktirir, serin gecede bu ısıyı atar; böylece su kaybını azaltır. Bu, susuz çöl ortamına uyumu sağlayan kalıtsal bir özelliktir.","P29")
# 30
q("deney_tasarimi","bağlam","kolay",
"Bazı kelebeklerin kanatlarında iri göze benzeyen lekeler vardır. Araştırmacı Pelin Hanım, bu lekelerin böcekçil kuşları ürküterek kelebeği koruduğunu düşünüyor. Aynı türden kelebeklerin yarısının lekelerini zararsız bir boyayla kapatıyor, öteki yarısına aynı boyayı lekelerin yanına sürüyor ve kelebekleri kuşların bulunduğu geniş bir kafese bırakıyor.\n\n**Pelin Hanım'ın düşüncesini sınamak için iki grupta neyi ölçüp karşılaştırması gerekir?**",
["Kuşlara yakalanan kelebek sayısını","Kelebeklerin kanat genişliğini","Kelebeklerin emdiği nektar miktarını","Kafesteki kuşların tür sayısını"],
[None,"Kanat genişliği boyamayla değişmez; lekelerin kuşları ürkütüp ürkütmediği hakkında bilgi vermez.",
 "Nektar miktarı beslenmeyle ilgilidir; araştırılan konu kuşlardan korunmadır.",
 "Kuş türü sayısı iki grup için de aynıdır; gruplar arasında bir farkı göstermez."],
"Sınanan düşünce, göz lekelerinin kelebeği kuşlardan koruduğudur. Lekeler gerçekten koruyorsa lekesi kapatılan kelebeklerin daha çoğu yakalanmalıdır; bu yüzden iki grupta yakalanan kelebek sayısı karşılaştırılır. İkinci gruba da boya sürülmesi, sonucun boyanın kendisinden değil lekelerin kapatılmasından kaynaklandığını görmeyi sağlar. Öteki ölçümler korunmayla ilgili değildir.",kurgu="KG9")
# 31
GEM["P31"]=("""Two panels side by side, each a close-up side view of one bird's lower leg and foot, textbook illustration. Panel 1: a duck's orange foot pushing backwards through water under the surface, the three front toes joined by a broad, spread-out web of skin forming a paddle; small bubbles behind it. Panel 2: a chicken's yellow foot standing on dry farmyard soil, the toes long, thin and completely separate with no webbing, with sturdy claws, scratching a small groove in the soil where a seed and a small worm are exposed. Feet drawn at similar size. No text, no numbers.""",["1","2"])
q("karsilastirma","görselli","kolay",
"Bir çiftlikte yaşayan Fikret Amca, göldeki ördeklerle kümesteki tavukların ayaklarını yakın çekimle fotoğraflıyor ve torununa gösteriyor.\n\n**Fotoğraflardaki ayak yapıları ile kuşların yaşam biçimleri karşılaştırıldığında hangisi söylenebilir?**",
["1. kuşun perdeli ayakları suda kürek gibi itmeyi, 2. kuşun ayrık parmakları toprağı eşelemeyi kolaylaştırır.",
 "1. kuşun perdeli ayakları toprağı eşelemeyi, 2. kuşun ayrık parmakları yüzmeyi kolaylaştırır.",
 "İki kuş da aynı ortamda yaşadığı için ayak yapılarının yaşam biçimleriyle ilişkisi yoktur.",
 "1. kuş suda çok yüzdüğü için zamanla parmakları arasında perde oluşmuştur."],
[None,"İşlevler ters eşleştirilmiştir; geniş perde suyu itmeye, ayrık ve tırnaklı parmaklar toprağı kazımaya uygundur.",
 "Ördek suda, tavuk karada beslenir; ayak yapıları bu farklı yaşam biçimlerine uyumludur.",
 "Perdeli ayak kullanımla sonradan oluşmaz; kalıtsal bir özelliktir."],
"1. fotoğraftaki ördeğin parmakları arasındaki geniş deri perdesi, ayağı suda bir kürek gibi kullanarak güçlü itme kuvveti oluşturmasını sağlar. 2. fotoğraftaki tavuğun ayrık, uzun ve tırnaklı parmakları ise toprağı eşeleyerek tohum ve solucan bulmasına uygundur. Bu ayak yapıları kuşların yaşam biçimlerine uyumu sağlayan kalıtsal özelliklerdir. D seçeneği, bir organın kullanıldıkça oluştuğu yanılgısını taşır.","P31")
# 32
CIZ["P32"]=tab(["Yaşam alanı","Zeminin görünüşü","Koyu kahverengi kabuklu (%)","Açık sarı kabuklu (%)"],
   [["Kayın ormanı","Koyu renkli yaprak çürüntüsü","72","28"],["Çalılık","Karışık renkli","51","49"],["Çayır","Açık renkli kuru otlar","24","76"]],w=[11,16,14,13])
q("deney_yorumlama","tablolu","orta",
"Bir salyangoz türünde kabuk rengi koyu kahverengi ya da açık sarı olabilir ve bu özellik kalıtsaldır. Ardıç kuşları salyangozları gözleriyle bulup avlar. Bir ekolog, üç farklı yaşam alanındaki salyangozların kabuk renklerini sayıp oranları tabloya yazıyor.\n\n**Tablodaki dağılım en iyi hangi açıklamayla uyumludur?**",
["Her alanda zemine uyan renkteki salyangozlar kuşlarca daha az fark edildiği için daha çok bulunur.",
 "Salyangozlar bulundukları zeminin rengine göre kabuk rengini değiştirmiştir.",
 "Kabuk rengi zeminle ilişkili değildir; oranlar rastgele dağılmıştır.",
 "Ardıç kuşları her alanda en çok açık renkli salyangozları avlamaktadır."],
[None,"Kabuk rengi kalıtsaldır; salyangozlar yaşamları boyunca kabuk rengini zemine göre değiştiremez.",
 "Koyu zeminde koyu, açık zeminde açık renk çoğunluktadır; düzenli bir ilişki vardır.",
 "Kayın ormanında açık renkli salyangozların az olması bununla uyumlu olsa da çayırda açık renkliler çoğunluktadır."],
"Tabloda koyu zeminli kayın ormanında koyu kabuklu salyangozlar (%72), açık renkli çayırda açık kabuklular (%76) çoğunluktadır; karışık renkli çalılıkta iki renk yaklaşık eşittir. Kuşlar salyangozları görerek avladığı için zemine uyan renkteki bireyler daha az yakalanır, daha çok hayatta kalıp ürer. Bu durum doğal seçilimin ortama uyumlu kalıtsal özellikleri yaygınlaştırdığını gösterir.","P32")
# 33
CIZ["P33"]=tab(["Zemin","Model fare rengi","Bırakılan model","Yırtıcı saldırı izi taşıyan model"],
   [["Açık renkli kum","Açık","100","12"],["Açık renkli kum","Koyu","100","45"],["Koyu renkli lav","Açık","100","50"],["Koyu renkli lav","Koyu","100","10"]],w=[14,11,10,15])
q("hipotez_sinama","öncüllü","zor",
"Araştırmacılar, kilden yapılmış ve kokusu olmayan açık ve koyu renkli fare modellerini bir çöldeki açık renkli kum ve koyu renkli lav alanlarına bırakıyor. Üç gün sonra baykuş ve şahinlerin gagasıyla ya da pençesiyle oluşmuş izleri sayıyor. Araştırmacıların üç hipotezi vardır:\n\nI. Zemine uymayan renk, yırtıcıların saldırı olasılığını artırır.\nII. Koyu renkli modeller her zeminde daha çok saldırıya uğrar.\nIII. Bu yırtıcılar avlarını büyük ölçüde görerek bulur.\n\n**Tablodaki sonuçlar bu hipotezlerden hangilerini destekler?**",
["I ve III","Yalnız I","I ve II","II ve III"],
[None,"III de desteklenir; modeller kokusuz olduğu hâlde saldırı sayısı yalnız renge ve zemine göre değişmiştir.",
 "Koyu modeller lav zemininde yalnız 10 saldırı almıştır; II çürütülür.",
 "II tablodaki lav zemini verileriyle çelişir."],
"Açık kumda koyu modeller (45), açık modellerden (12); koyu lavda açık modeller (50), koyu modellerden (10) çok daha fazla saldırı izi taşımaktadır; zemine uymayan renk saldırıyı artırır (I desteklenir). Koyu modeller lavda en az saldırıya uğradığı için II çürütülür. Modellerin kokusu olmadığı ve saldırı sayısı yalnız görünürlüğe göre değiştiği için yırtıcıların avlarını görerek bulduğu sonucu da desteklenir (III).","P33",sira=True,dogru="I ve III")
# 34
GEM["P34"]=("""One panel: a Venus flytrap plant growing in a wet, waterlogged peat bog, side view, with sphagnum moss and shallow standing water around it; the soil looks dark, soggy and poor. The plant has a rosette of green leaves ending in hinged reddish traps with long tooth-like bristles on the edges. One trap in the centre is snapping shut on a fly that has landed inside; another trap is wide open; a third trap is closed and slightly swollen (digesting). Small detail: the inside of the open trap shows a few short trigger hairs. No text, no numbers, no arrows.""",[])
q("neden_sonuc","görselli","orta",
"Bir botanik gezisinde Levent, azot gibi bazı minerallerin çok az bulunduğu bir bataklıkta yetişen sinekkapan bitkisini fotoğraflıyor. Fotoğrafta bitkinin yapraklarının ucundaki kapanların bir sineği yakaladığı görülüyor.\n\n**Sinekkapanın böcek yakalamasının bu bataklıkta bitkiye sağladığı yarar hangisidir?**",
["Topraktan yeterince alamadığı bazı mineralleri yakaladığı böceklerden karşılar.",
 "Fotosentez yapamadığı için besinini tamamen böceklerden sağlar.",
 "Yakaladığı böceklerle su ihtiyacını karşılar.",
 "Yapraklarını zararlı böceklere karşı korumak için onları yakalar."],
[None,"Fotoğrafta bitkinin yaprakları yeşildir; sinekkapan fotosentez yapar, böcekler yalnız eksik mineralleri sağlar.",
 "Bitki ıslak bir bataklıkta yaşar; suya ihtiyacı böceklerle karşılanmaz.",
 "Kapanlar zararlıları uzaklaştırmak için değil, yakalayıp sindirmek için kapanır."],
"Bataklık toprağı ıslak ama azot gibi bazı mineraller bakımından çok fakirdir. Sinekkapanın kapan biçimli yaprakları böcekleri yakalayıp sindirerek bu eksik mineralleri karşılamasını sağlar. Fotoğrafta bitkinin yaprakları yeşildir; yani bitki besinini fotosentezle üretir. B seçeneği, böcek yakalayan bitkilerin fotosentez yapmadığı yanılgısına dayanır.","P34")
# 35
GEM["P35"]=("""One panel, top view of a rectangular transparent plastic box (choice chamber) on a lab table, divided by a low partition with a gap into two equal halves. Left half: dry white sand, the box lid above this half is clear so the area is brightly lit. Right half: dark brown damp soil with a few wet leaves, the lid above this half is covered with black cardboard so the area is shaded. Inside the box are 20 woodlice (pill bugs): 18 of them are gathered in the right, damp, dark half and only 2 are on the left, dry, bright half. A small desk lamp shines on the box from above. No text, no numbers.""",["Kuru ve aydınlık bölme","Nemli ve karanlık bölme"])
q("deney_yorumlama","görselli","kolay",
"Biyoloji öğretmeni Yeşim Hanım, bahçeden topladığı 20 tespih böceğini iki bölmeli bir kutunun ortasına bırakıyor. On dakika sonraki dağılıma bakan Umut, \"Böcekler bu bölmeye yalnız nem için gitti.\" diyor. Öğretmen, bu düzeneğin Umut'un sözünü kanıtlamaya yetmediğini belirtiyor.\n\n**Umut'un sözünü sınamak için düzenekte hangi değişiklik yapılmalıdır?**",
["İki bölmenin de üstü siyah kartonla örtülmelidir.","İki bölmeye de aynı nemli toprak konmalıdır.","Kutuya bırakılan böcek sayısı 40'a çıkarılmalıdır.","Karton, kuru kumlu bölmenin üstüne taşınmalıdır."],
[None,"İki bölme de nemli olursa nemin etkisi incelenemez; bu değişiklik ışığın etkisini sınar.",
 "Böcek sayısının artması sonucu güvenilir kılar ama iki bölme arasındaki ışık farkını gidermez.",
 "Bu durumda nemli bölme aydınlık, kuru bölme karanlık olur; nem ve ışık yine birlikte değişir."],
"Görselde böceklerin toplandığı bölme hem nemli hem karanlık, öteki bölme hem kuru hem aydınlıktır; iki etken birlikte değiştiği için tercihin nedeni bilinemez. Yalnız nemin etkisini görmek için ışık iki bölmede de aynı olmalıdır. İki bölme de örtülürse geriye tek fark olarak nem kalır. B seçeneği nemi eşitlediği için nemi değil ışığı sınar.","P35",
kurgu="KG11",islev="Öğrenci iki bölmenin nem ve ışık bakımından farkı bilgisini yalnız görselden alır.")
# 36
q("hata_bulma","bağlam","zor",
"Ödev hazırlayan Serkan şunu yazıyor: \"Bukalemun ortamın rengine göre renk değiştirir. Ortama göre değişen her özellik modifikasyondur. Bu nedenle bukalemunun renk değiştirmesi bir adaptasyon değildir.\"\n\n**Serkan'ın akıl yürütmesindeki hata hangisidir?**",
["Renk değiştirebilme yeteneğinin kendisinin kalıtsal olduğunu ve bu yeteneğin bir adaptasyon olduğunu gözden kaçırmıştır.",
 "Bukalemunun renk değiştiremediğini, yalnız tek renkte doğduğunu bilmemektedir.",
 "Bukalemunun renginin yalnız beslenmesine bağlı olarak değiştiğini gözden kaçırmıştır.",
 "Renk değiştirmenin bukalemunun yavrularında görülmeyen bir özellik olduğunu bilmemektedir."],
[None,"Bukalemunlar gerçekten renk değiştirebilir; Serkan'ın ilk cümlesi doğrudur.",
 "Bukalemunun renk değişimi beslenmeye bağlı değildir; ortam, ışık ve sıcaklık gibi etkenlere bağlıdır.",
 "Bukalemunun yavruları da renk değiştirebilir; bu yetenek kalıtsaldır."],
"Bukalemunun anlık renk değişimi ortama bağlıdır; ancak renk değiştirebilme yeteneği bütün bukalemunlarda bulunan ve yavrulara aktarılan kalıtsal bir özelliktir. Bu yetenek bukalemunun ortamda gizlenip hayatta kalmasını kolaylaştırdığı için bir adaptasyondur. Serkan'ın hatası, ortama göre değişen bir görünümü, o değişimi sağlayan kalıtsal yetenekle karıştırmasıdır.")
# 37
GEM["P37"]=("""Two panels side by side. Panel 1: a polar bear walking on sea ice in the Arctic, white fur, small rounded ears, large broad paws, approaching a seal resting at a breathing hole in the ice; white snow everywhere, the bear blends in with the background. Panel 2: a brown bear standing in a green temperate forest beside a river catching a salmon, brown fur blending with tree trunks and soil. Both bears drawn at a similar size, side view. No text, no numbers.""",["Kutup ayısı","Boz ayı"])
q("gorus_degerlendirme","görselli","orta",
"Doğa tarihi dersinde iki ayı türünün yaşadıkları ortamlardaki fotoğrafları gösteriliyor. Öğrenciler şu yorumları yapıyor:\nUğur: \"Kutup ayısının beyaz kürkü, buz üstünde avına fark edilmeden yaklaşmasını kolaylaştırır.\"\nVildan: \"Bir boz ayı kutba götürülürse birkaç ay içinde beyazlaşır ve yavruları beyaz doğar.\"\nYasin: \"İki ayının farklı özellikleri, yaşadıkları ortamlara uzun süreçte oluşmuş uyumlardır ve kalıtsaldır.\"\n\n**Hangi öğrencilerin yorumları doğrudur?**",
["Uğur ve Yasin","Yalnız Uğur","Uğur ve Vildan","Vildan ve Yasin"],
[None,"Yasin de haklıdır; kürk rengi gibi özellikler kalıtsaldır ve uzun süreçte doğal seçilimle oluşur.",
 "Vildan'ın yorumu yanlıştır; boz ayı kutba götürülünce beyazlaşmaz, kazanılmış özellikler yavruya geçmez.",
 "Vildan, adaptasyonların bireyin yaşamı içinde oluşup yavrulara geçtiği yanılgısına düşmüştür."],
"Fotoğraflarda kutup ayısının beyaz kürkü karla, boz ayının kahverengi kürkü orman zeminiyle uyumludur; bu renkler avlanırken fark edilmemeyi kolaylaştırır (Uğur doğru). Bu özellikler ayıların yaşadığı ortamlara uzun süreçte doğal seçilimle oluşmuş kalıtsal uyumlardır (Yasin doğru). Vildan'ın yorumu yanlıştır; bir birey yeni ortama götürülünce kalıtsal özelliklerini değiştiremez.","P37")
# 38
CIZ["P38"]=kartlar([("1","Hayatta kalan zürafalar üreyip uzun boyun özelliğini yavrularına aktardı."),("2","Ata zürafalar arasında boyun uzunluğu bakımından kalıtsal farklılıklar vardı."),
                    ("3","Kuşaklar boyunca toplulukta uzun boyunlu bireylerin oranı arttı."),("4","Kurak dönemlerde alçak dallardaki yapraklar tükendi."),
                    ("5","Uzun boyunlu bireyler yüksek dallara ulaşıp daha çok beslendi ve hayatta kaldı.")],ncol=3,w=22)
q("surec_siralama","görselli","orta",
"Biyoloji öğretmeni Ayten Hanım, zürafaların uzun boyunlarının doğal seçilimle nasıl yaygınlaştığını anlatmak için beş kart hazırlıyor; ancak kartlar karışmıştır.\n\n**Kartlardaki olayların doğru sıralaması hangisidir?**",
["2 - 4 - 5 - 1 - 3","4 - 2 - 5 - 1 - 3","2 - 4 - 1 - 5 - 3","2 - 5 - 4 - 3 - 1"],
[None,"Doğal seçilimin işleyebilmesi için farklılıklar (varyasyon) ortam değişmeden önce de toplulukta bulunmalıdır; 2 başta yer alır.",
 "Bireyler önce hayatta kalmalı, sonra üreyip özelliklerini aktarmalıdır; 5, 1'den önce gelir.",
 "Seçilim, alçak dallardaki yaprakların tükenmesiyle başlar; ayrıca oranın artması (3) aktarımdan (1) sonra gelir."],
"Doğal seçilim, toplulukta kalıtsal farklılıkların bulunmasıyla başlar (2). Ortam değişip alçak dallardaki yapraklar tükenince (4) uzun boyunlu bireyler yüksek dallara ulaşarak daha çok hayatta kalır (5). Hayatta kalanlar üreyip özelliklerini yavrularına aktarır (1) ve kuşaklar boyunca toplulukta uzun boyunlu bireylerin oranı artar (3). Bu açıklamada bireylerin boyunlarını \"uzatması\" yer almaz.","P38")
# 39
def _p39(ax):
    ad=["K","L","M","N"]; a=[5,10,10,15]; b=[20,30,45,80]
    ax.bar(ad,a,.55,color="#90caf9",ec="#333",label="Yumurta dönemi"); ax.bar(ad,b,.55,bottom=a,color="#a5d6a7",ec="#333",label="Larva (iribaş) dönemi")
    for i,(p,r) in enumerate(zip(a,b)):
        ax.text(i,p/2,str(p),ha="center",va="center",fontsize=7 if p<8 else 9); ax.text(i,p+r/2,str(r),ha="center",va="center",fontsize=9)
    ax.set_ylim(0,110); ax.set_ylabel("Süre (gün)"); ax.set_xlabel("Kurbağa türü"); ax.legend(fontsize=9,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
CIZ["P39"]=(_p39,(5.2,3.8))
q("veri_yorumlama","grafikli","orta",
"Kurak bir bölgedeki küçük göletler yağmurla dolar ve kısa sürede kurur. Göletler yağışlı yıllarda 60 gün, kurak yıllarda 35 gün su tutar. Kurbağa yavruları, suda geçen yumurta ve larva dönemlerini tamamlayınca karada yaşayabilir. Araştırmacı Burçin Hanım, dört türün bu dönemlerini ölçüyor.\n\n**Kurak yıllarda da göletlerde soyunu sürdürebilecek türler hangileridir?**",
["Yalnız K","K ve L","K, L ve M","Yalnız N"],
[None,"L'nin yalnız larva süresi (30 gün) dikkate alınmıştır; yumurta dönemiyle birlikte 40 gün eder ve gölet daha önce kurur.",
 "Bu türler yağışlı yılın 60 günlük süresine uyar; soruda kurak yıldaki 35 gün sorulmuştur.",
 "En uzun gelişen türün en dayanıklı olduğu sanılmıştır; N'nin 95 günlük gelişimi gölet kurumadan bitmez."],
"Suda geçen toplam süre iki dönemin toplamıdır: K 5 + 20 = 25, L 10 + 30 = 40, M 10 + 45 = 55, N 15 + 80 = 95 gün. Kurak yılda gölet 35 gün su tuttuğundan yalnız K gelişimini tamamlayabilir. Hızlı gelişme, çabuk kuruyan göletlere bir uyumdur. B seçeneğine ulaşan öğrenci yumurta dönemini hesaba katmamıştır.","P39",
kurgu="KG15",islev="Öğrenci türlerin yumurta ve larva sürelerini yalnız görselden alır.")
# 40
CIZ["P40"]=tab(["No","Canlı","Özellik"],[["1","Ördek","Perdeli ayaklar"],["2","Balık","Solungaçlar"],["3","Kaktüs","Diken biçiminde yapraklar"],
   ["4","Yunus","Akış biçimli vücut"],["5","Deve","Geniş ve yastıklı ayak tabanı"],["6","Nilüfer","Su üstünde yüzen geniş yapraklar"]],w=[4,10,28])
q("siniflandirma","tablolu","kolay",
"Ders kitabındaki bir etkinlikte altı canlının birer özelliği tabloda verilmiş ve öğrencilerden bu özellikleri yaşanan ortama göre gruplandırmaları istenmiştir.\n\n**Tablodaki özelliklerden hangileri canlının suda yaşamasına uyum sağlar?**",
["1, 2, 4 ve 6","1, 2 ve 4","2, 3 ve 4","1, 4, 5 ve 6"],
[None,"Nilüferin su üstünde yüzen geniş yaprakları da suda yaşamaya uyumdur.",
 "Kaktüsün diken yaprakları kurak çöl ortamına uyumdur; suda yaşamayla ilgili değildir.",
 "Devenin geniş taban yapısı kumda yürümeye uyumdur; balığın solungaçları ise suda solunum sağlar."],
"Ördeğin perdeli ayakları (1) yüzmeyi, balığın solungaçları (2) suda çözünmüş oksijenle solunumu, yunusun akış biçimli vücudu (4) suda kolay hareketi, nilüferin yüzen geniş yaprakları (6) su yüzeyinde ışık almayı sağlar; bunlar sucul yaşama uyumdur. Kaktüsün diken yaprakları (3) ve devenin geniş ayak tabanı (5) ise çöl ortamına uyumdur.","P40")
# 41
CIZ["P41"]=tab(["Bitki","Yaşadığı yer","Yaprağın üst yüzündeki gözenek sayısı","Yaprağın alt yüzündeki gözenek sayısı"],
   [["Nilüfer","Yaprakları su yüzeyinde yüzer","460","0"],["Su mercimeği","Yaprakları su yüzeyinde yüzer","300","10"],["Fasulye","Karada, toprakta","40","250"],["Zakkum","Kurak dere yatakları","0","200"]],w=[11,16,15,15])
q("hipotez_sinama","tablolu","orta",
"Botanik öğrencisi Emel, \"Yaprakları su yüzeyinde yüzen bitkilerde gözenekler çoğunlukla yaprağın üst yüzündedir.\" hipotezini sınamak için dört bitkinin yapraklarında 1 mm²'deki gözenekleri sayıyor.\n\n**Tablodaki bitkilerden hangilerinin verileri Emel'in hipotezini doğrudan destekler?**",
["Nilüfer ve su mercimeği","Fasulye ve zakkum","Yalnız zakkum","Nilüfer ve fasulye"],
[None,"Fasulye ve zakkum su yüzeyinde yaşamaz; hipotezin konusu olan bitkiler değildir.",
 "Zakkum karada yaşar ve gözenekleri alt yüzdedir; hipotezi doğrudan sınamaz.",
 "Fasulye su yüzeyinde yaşamadığı ve gözenekleri alt yüzde olduğu için hipotezi desteklemez."],
"Hipotez, yaprakları su yüzeyinde yüzen bitkilerle ilgilidir. Tabloda bu tür bitkiler nilüfer ve su mercimeğidir; ikisinde de gözeneklerin büyük çoğunluğu üst yüzdedir (460-0 ve 300-10). Yaprağın alt yüzü suya değdiği için gözeneklerin üst yüzde olması gaz alışverişini mümkün kılar. Fasulye ve zakkumun verileri karada yaşayan bitkilerde durumun farklı olduğunu gösterir ama hipotezi doğrudan desteklemez.","P41")
# 42
CIZ["P42"]=kartlar([("K","Özdeş iki kutuya aynı sıcaklıkta ve miktarda su doldurup birini kalın, diğerini ince yün kumaşla sarmak; 20 dakika sonra suların sıcaklığını ölçmek"),
                    ("L","Bir kutuya sıcak, diğerine ılık su doldurup ikisini de kalın yün kumaşla sarmak; 20 dakika sonra sıcaklıkları ölçmek"),
                    ("M","Büyük bir kutuyu kalın, küçük bir kutuyu ince yün kumaşla sarıp ikisine de sıcak su doldurmak; 20 dakika sonra sıcaklıkları ölçmek"),
                    ("N","Tek bir kutuya sıcak su doldurup kalın yün kumaşla sarmak; 20 dakika sonra suyun sıcaklığını ölçmek")],ncol=2,w=34,kw=2.85)
q("deney_tasarimi","görselli","zor",
"Fen kulübü, \"Kutup hayvanlarındaki kalın kürk, vücut ısısının kaybını azaltır mı?\" sorusunu teneke kutular ve yün kumaşla modellemek istiyor. Öğrenciler dört plan öneriyor.\n\n**Kulübün sorusunu yanıtlamaya en uygun plan hangisidir?**",
["K","L","M","N"],
[None,"Başlangıç sıcaklıkları farklıdır ve kumaş kalınlığı değiştirilmemiştir; kürk kalınlığının etkisi sınanmaz.",
 "Kutu büyüklüğü ve kumaş kalınlığı birlikte değiştiği için sıcaklık farkının nedeni ayırt edilemez.",
 "Karşılaştırma yapılacak ikinci bir kutu olmadığından kumaş kalınlığının etkisi anlaşılamaz."],
"Bağımsız değişken kürkü temsil eden kumaşın kalınlığıdır; bu nedenle iki düzenekte yalnız kumaş kalınlığı farklı olmalıdır. K planında kutular özdeş, su miktarı ve başlangıç sıcaklığı aynıdır, yalnız kumaş kalınlığı değişmektedir; 20 dakika sonraki sıcaklık bağımlı değişkendir. Kalın kumaşla sarılan kutudaki su daha az soğursa kalın kürkün ısı kaybını azalttığı sonucuna varılır. M planı, iki değişkeni birlikte değiştirdiği için en güçlü çeldiricidir.","P42")
# 43
q("neden_sonuc","bağlam","kolay",
"Ağaçkakanların sert ve sivri bir gagası, uzun ve yapışkan bir dili vardır. Ağaçkakanlar bu özellikleri sayesinde ağaç kabuğunu delip kabuğun altındaki böcek larvalarına ulaşabilir. Bu özellikler ağaçkakan yavrularında da görülür.\n\n**Ağaçkakanın bu özelliklerinin bir adaptasyon sayılmasının nedeni hangisidir?**",
["Kalıtsal olmaları ve ağaçkakanın yaşadığı ortamda beslenip hayatta kalmasını kolaylaştırmaları",
 "Ağaçkakanın yaşamı boyunca ağaç oydukça gagasını güçlendirerek kazanması",
 "Yalnız yetişkin ağaçkakanlarda görülmeleri ve yavrulara aktarılmamaları",
 "Ağaçkakanın ortamına göre birkaç gün içinde değişebilmeleri"],
[None,"Kullanımla güçlenen gaga sonradan kazanılmış bir özellik olurdu; adaptasyonlar kalıtsaldır.",
 "Soruda bu özelliklerin yavrularda da görüldüğü belirtilmiştir; ayrıca adaptasyonlar kalıtsaldır.",
 "Birkaç günde değişen özellikler modifikasyondur; adaptasyonlar kalıtsal ve kalıcıdır."],
"Adaptasyon, canlının yaşadığı ortamda hayatta kalma ve üreme şansını artıran kalıtsal özelliktir. Ağaçkakanın sert, sivri gagası ve uzun, yapışkan dili ağaç kabuğunun altındaki larvalara ulaşmasını sağlar ve bu özellikler yavrularda da görülür, yani kalıtsaldır. B seçeneği, adaptasyonların kullanımla kazanıldığı yanılgısına dayanır.")
# 44
CIZ["P44"]=kartlar([("K","Kaktüsün etli ve su depolayan gövdesi"),("L","Kutup ayısının deri altındaki kalın yağ tabakası"),
                    ("M","Bir sporcunun düzenli antrenmanla akciğer kapasitesinin artması"),("N","Penguenin kürek biçimli kanatları")],ncol=2,w=30,kw=2.85)
q("olumsuz_kok","görselli","kolay",
"Ders kitabının \"Canlılar ve yaşadıkları ortam\" bölümü için dört kart hazırlanmıştır. Editör, kartlardan birinin adaptasyon örneği olmadığını fark ediyor.\n\n**Kartlardaki örneklerden hangisi adaptasyon <u>değildir</u>?**",
["M","K","L","N"],
[None,"Etli gövde kaktüsün kurak ortamda su depolamasını sağlayan kalıtsal bir özelliktir.",
 "Yağ tabakası kutup ayısının soğukta ısı kaybını azaltan kalıtsal bir özelliktir.",
 "Kürek biçimli kanatlar penguenin suda yüzmesini sağlayan kalıtsal bir özelliktir."],
"K, L ve N kartlarındaki özellikler canlının türüne özgüdür, yavrulara aktarılır ve canlının yaşadığı ortamda hayatta kalmasını kolaylaştırır; bunlar adaptasyondur. M kartındaki akciğer kapasitesi artışı ise sporcunun yaşamı boyunca antrenmanla kazandığı bir değişikliktir; kalıtsal olmadığı için yavrularına geçmez ve adaptasyon sayılmaz.","P44")
# 45
q("gorus_degerlendirme","bağlam","zor",
"Bir tavşan türünün bazı bireyleri kalın tüylü, bazıları ince tüylüdür ve bu özellik kalıtsaldır. Bu tavşanların yaşadığı bölgede iklim birkaç on yıl boyunca giderek soğuyor. Öğrenciler şu tahminleri yapıyor:\nZeynep: \"Kalın tüylü tavşanlar soğukta daha çok hayatta kalıp üreyeceği için zamanla toplulukta çoğalırlar.\"\nAlper: \"İnce tüylü tavşanlar üşüdükçe tüylerini kalınlaştırır ve bu özellik yavrularına geçer.\"\nMerve: \"Toplulukta tüy kalınlığı bakımından farklılıklar olmasaydı, soğuma topluluğun tamamen yok olmasına yol açabilirdi.\"\n\n**Hangi öğrencilerin tahminleri bilimsel bilgilerle uyumludur?**",
["Zeynep ve Merve","Yalnız Zeynep","Zeynep ve Alper","Alper ve Merve"],
[None,"Merve de haklıdır; varyasyon, değişen ortamda hayatta kalabilecek bireylerin bulunmasını sağlar.",
 "Alper'in tahmini yanlıştır; birey üşüdükçe kalıtsal özelliğini değiştiremez, kazanılmış özellikler yavruya geçmez.",
 "Alper, adaptasyonun bireyin isteği ya da ihtiyacıyla oluştuğu yanılgısına düşmüştür."],
"Toplulukta kalıtsal tüy kalınlığı farklılıkları bulunduğundan, iklim soğudukça kalın tüylü bireyler daha çok hayatta kalıp üreyecek ve kuşaklar içinde çoğalacaktır (Zeynep doğru). Varyasyon olmasaydı, örneğin bütün bireyler ince tüylü olsaydı, soğumaya dayanabilecek birey bulunmayabilir ve topluluk yok olabilirdi (Merve doğru). Alper'in tahmini, kazanılmış özelliklerin yavrulara geçtiği yanılgısına dayanır.")
# 46
CIZ["P46"]=tab(["Özellik","Yüzey sularında yaşayan balık","Aynı türün karanlık mağara sularında yaşayan topluluğu"],
   [["Gözler","Gelişmiş","Çok küçük ya da hiç yok"],["Deri rengi","Gri-gümüş","Renksiz (pembemsi beyaz)"],["Basınç ve titreşim algılayan duyu hücreleri","Az sayıda","Çok sayıda"],["Yağ depolama","Az","Fazla (besin seyrek)"]],w=[18,16,22])
q("karsilastirma","tablolu","zor",
"Meksika'daki bir balık türünün bir kısmı yüzey sularında, bir kısmı hiç ışık almayan mağara göllerinde yaşar. Bir araştırma ekibi iki topluluğu karşılaştırıp bulgularını tabloya yazıyor.\n\n**Tablodaki özelliklerden hangisi mağara topluluğunda karanlıkta besin bulmayı kolaylaştıran bir uyum olarak yorumlanabilir?**",
["Duyu hücrelerinin çok sayıda olması","Deri renginin renksiz olması",
 "Gözlerinin çok küçük olması","Daha fazla yağ depolaması"],
[None,"Karanlıkta rengin görülmesi önemli değildir; renksizlik besin bulmaya yardım etmez.",
 "Gözlerin küçülmesi karanlıkta besin bulmayı kolaylaştırmaz; bu özellik karanlıkta işe yaramayan bir yapıdır.",
 "Yağ depolamak besinin seyrek olduğu dönemlerde yaşamayı kolaylaştırır; besin bulmakla ilgili değildir."],
"Mağarada ışık olmadığı için balıklar avlarını görerek bulamaz. Tabloda mağara topluluğunda basınç ve titreşim algılayan duyu hücrelerinin çok sayıda olduğu görülmektedir; bu hücreler suda hareket eden küçük canlıları sezmeyi sağlayarak karanlıkta besin bulmayı kolaylaştırır. Yağ depolama da bir uyumdur ama besin bulmaya değil, besinin az olduğu dönemlere dayanmaya yöneliktir.","P46")
# 47
GEM["P47"]=("""A school wall poster drawn as a flat illustration: a large rectangular board with a sandy-yellow desert background (sand dunes, a few cacti, a bright sun). Pinned on the board are four separate rectangular photo cards in one row, each showing one animal: card 1 a dromedary camel standing on sand; card 2 a fennec fox with huge ears sitting on sand; card 3 a polar bear standing on snow and ice (white background inside the card); card 4 a desert horned lizard on a sandy rock. Leave a blank band above the cards where a title would be. No text, no numbers, no letters on the poster.""",["1","2","3","4"])
q("karar_tasarim","görselli","kolay",
"\"Çölde yaşayan canlılar\" konulu afişe dört hayvan fotoğrafı asılmıştır. Afişi hazırlayan Ceylin, fotoğraflardan birinin konuya uymadığını fark ediyor ve onu çıkarıp yerine çöl koşullarına uyumlu başka bir canlı koymak istiyor.\n\n**Ceylin hangi değişikliği yapmalıdır?**",
["3. fotoğraf yerine, suyunu yediği tohumlardan sağlayan ve çok az idrar çıkaran bir kemirgen","3. fotoğraf yerine, derisi hep nemli kalması gereken ve derisiyle solunum yapan bir kurbağa","1. fotoğraf yerine, suyunu yediği tohumlardan sağlayan ve çok az idrar çıkaran bir kemirgen","2. fotoğraf yerine, derisinin altında kalın bir yağ tabakası bulunan ve buzda dinlenen bir fok"],
[None,"Çıkarılan fotoğraf doğrudur; ancak nemli derisinden su kaybeden bir kurbağa kurak çölde yaşamakta zorlanır.",
 "Eklenen canlı çöle uygundur ama 1. fotoğraftaki deve de çöle uyumludur; kutup ayısı afişte kalmış olur.",
 "Büyük kulaklı çöl tilkisi çöle uyumludur; kalın yağ tabakalı fok ise soğuk ortama uyumlu bir canlıdır."],
"Afişte deve, büyük kulaklı çöl tilkisi ve kum renkli kertenkele çöle uyumludur. 3. fotoğraftaki kutup ayısı kalın kürkü ve yağ tabakasıyla soğuk ortama uyumlu olduğu için çıkarılmalıdır. Yerine su kaybını azaltan bir canlı gelmelidir; suyunu tohumdan sağlayan ve az idrar çıkaran kemirgen buna uygundur. B seçeneğinde yeni canlı kurak ortama uymaz.","P47",
kurgu="KG8",islev="Öğrenci afişteki canlıların hangileri olduğu bilgisini yalnız görselden alır.")
# 48
CIZ["P48"]=cizgi2([0,4,8,12,16,20],[[10,22,41,60,74,82]],[""],"Lav akıntısından sonra geçen yıl","Koyu renkli farelerin oranı (%)",ylim=(0,100),gen=(5.2,3))
q("varsayim","grafikli","zor",
"Açık renkli kumlu bir arazide yaşayan bir fare türünde açık ve koyu renkli bireyler bulunur; kürk rengi kalıtsaldır ve fareler baykuşlarca görülerek avlanır. Bir yanardağ patlamasından sonra arazinin büyük bölümü koyu renkli lavla kaplanmıştır. Araştırmacılar sonraki yıllarda topluluktaki koyu renkli farelerin oranını grafikteki gibi kaydediyor.\n\n**20. yıldan sonra lav alanı açık renkli volkanik küllerle tamamen örtülseydi, sonraki kuşaklarda ne beklenirdi?**",
["Açık renkli farelerin oranı yeniden artardı.","Koyu renkli farelerin oranı artmaya devam ederdi.",
 "Koyu renkli fareler kürklerini açık renge çevirirdi.","Fare topluluğundaki renk oranları artık değişmezdi."],
[None,"Koyu renk lav zemininde avantajlıydı; açık zeminde koyu fareler daha kolay fark edilir.",
 "Fareler kürk rengini isteyerek değiştiremez; renk kalıtsaldır.",
 "Ortam değiştiğinde avantajlı renk de değişir; doğal seçilim sürer."],
"Grafikte lav akıntısından sonra koyu renkli farelerin oranı %10'dan %82'ye çıkmıştır; koyu zeminde koyu fareler baykuşlarca daha az fark edildiği için daha çok hayatta kalıp üremiştir. Zemin açık renkli küllerle örtülürse bu kez açık renkli fareler avantajlı olur; toplulukta açık renkli bireyler hâlâ bulunduğu için doğal seçilimle oranları yeniden artar. C seçeneği, bireylerin ihtiyaca göre renk değiştirdiği yanılgısını taşır.","P48")
# 49
GEM["P49"]=("""One panel, top view of a school lab table. On the left side, four tools in a row: a pair of pliers, a pair of tweezers, a metal tablespoon, and a wooden clothes peg. On the right side, four small food stations: a pile of hard sunflower seeds in their shells, a few rubber gummy worms partially buried in a tray of sand, a narrow tall glass test tube with small beads at the bottom, and a shallow bowl of water with tiny floating beads on the surface. A paper cup ("stomach") in front of the tools. No people, no text, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Fen öğretmeni İlker Bey, gaga biçimlerinin beslenmeye uyumunu modellemek için masaya dört araç ve dört besin istasyonu yerleştiriyor. Öğrenciler her aracı bir kuş gagası gibi kullanacaktır.\n\n**Masadaki araçlardan cımbız, hangi kuşun gagasını modellemek için en uygundur?**",
["Dar deliklerden böcek çıkaran ince gagalı kuş","Sert tohumları kıran kısa ve kalın gagalı kuş",
 "Su yüzeyini süzerek beslenen yassı gagalı kuş","Avının etini koparan kancalı gagalı kuş"],
[None,"Sert tohumları kırmak güçlü bir sıkıştırma gerektirir; bu gagayı pense daha iyi modeller.",
 "Suyu süzerek beslenmeyi geniş ve çukur kaşık daha iyi modeller.",
 "Cımbızın ince uçları et koparmaya uygun değildir; kancalı gaga sivri ve güçlüdür."],
"Cımbızın uçları ince ve uzundur; dar bir tüpün dibindeki boncuğa ya da kumun içindeki solucana uzanabilir. Bu yüzden ağaç kabuğu çatlaklarından ya da dar deliklerden böcek çıkaran ince ve sivri gagalı kuşları modellemeye en uygun araçtır. Masadaki pense sert tohum kıran kalın gagayı, kaşık ise suyu süzerek beslenen yassı gagayı daha iyi modeller.","P49")
# 50
GEM["P50"]=("""One panel: a shared experimental garden plot seen from the side, one uniform brown soil strip, the same sunlight on all plants, a watering hose running along the front. Two rows of the same plant species grown side by side, 4 plants per row, all the same age. LEFT row (seeds from a dry, hot region): plants are compact, with small, thick, narrow, silvery-grey hairy leaves. RIGHT row (seeds from a humid, rainy region): plants are taller, with large, broad, thin, bright green smooth leaves. Make it clear both rows are in exactly the same garden conditions. No people, no text, no numbers.""",["Kurak bölgeden gelen tohumlar","Nemli bölgeden gelen tohumlar"])
q("deney_yorumlama","görselli","zor",
"Bir bitki türü hem kurak hem nemli bölgelerde yetişmektedir; kurak bölgedekilerin yaprakları küçük ve tüylü, nemli bölgedekilerinki büyük ve düzdür. Araştırmacı Selçuk Bey, iki bölgeden topladığı tohumları aynı bahçede, aynı toprak, ışık ve sulamayla yetiştiriyor. Bitkiler büyüdüğünde görünüşleri fotoğraftaki gibidir.\n\n**Bu gözleme göre iki bölgedeki bitkilerin yaprak farkı için hangisi söylenebilir?**",
["Aynı koşullarda da sürdüğü için kalıtsaldır; kurak ortama uyumu sağlayan bir adaptasyondur.",
 "Aynı bahçede yetiştirildiği için ortadan kalkmıştır; yalnız ortam koşullarından kaynaklanır.",
 "Bahçenin toprağı tohumların genlerini değiştirdiği için oluşmuştur.",
 "Yalnız kurak bölgede yetişen ata bitkilerde görülür; yavrulara geçmez."],
[None,"Fotoğrafta aynı bahçede yetişen iki sıra arasında yaprak farkı açıkça sürmektedir.",
 "Toprak genleri değiştirmez; iki sıra aynı toprakta olduğu hâlde farklıdır.",
 "Fotoğraftaki bitkiler kurak bölgeden gelen tohumların yavrularıdır ve yaprakları yine küçük ve tüylüdür."],
"Fotoğrafta iki bölgenin tohumlarından gelişen bitkiler aynı bahçede, aynı koşullarda yetiştiği hâlde yaprak farkı sürmektedir: kurak bölge tohumlarından gelişenler küçük, kalın ve tüylü yapraklı, nemli bölgedekilerinki büyük ve düz yapraklıdır. Fark ortam aynıyken de görüldüğü için kalıtsaldır. Küçük ve tüylü yapraklar su kaybını azalttığından bu özellik kurak ortama uyumu sağlayan bir adaptasyondur. B seçeneği gözlemle çelişir.","P50")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: laboratory materials laid out neatly on a white table, seen from slightly above. From left to right: three identical rectangular yellow kitchen sponges; a roll of waxed paper; a small pair of scissors; a box of round toothpicks; a measuring jug of water; a digital kitchen scale (blank display); three identical white saucers. Nothing else on the table. No people, no text, no numbers, no labels readable.""",[])
o("deney_tasarimi","orta",
"Kaktüslerin yapraklarının diken biçiminde olması ve gövdelerinin mumsu bir tabakayla kaplı olması, su kaybını azaltan adaptasyonlardır. Bir öğrenci, bu adaptasyonların etkisini laboratuvardaki malzemelerle modellemek istiyor. Süngerler bitkiyi, yağlı kâğıt mumsu tabakayı temsil edecektir.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Yağlı kâğıtla sarılan ıslak sünger, açıkta bırakılan ıslak süngere göre bir günde daha az su kaybeder (daha az kütle kaybeder).",2,
  "Mumsu tabaka ile su kaybı arasında ilişki kurup karşılaştırma ya da ölçülebilir sonuç belirtmeyen hipotez 1 puan."),
 ("Malzemeleri kullanarak deneyin adımlarını ve ölçümü nasıl yapacağınızı yazınız.","1) Üç süngere eşit miktarda su emdirip teraziyle tartmak. 2) Birini açık bırakmak, birini yağlı kâğıtla tamamen sarmak, birini yağlı kâğıtla sarıp kürdanla birkaç küçük delik açmak. 3) Üçünü aynı ortamda tabaklara koyup bir gün beklemek. 4) Yeniden tartıp kütle kayıplarını karşılaştırmak.",3,
  "Süngerleri eşit ıslatıp tartmayı ve aynı ortamda bekletmeyi içeren ama başlangıç ve son tartımı birlikte belirtmeyen cevap 2 puan; yalnız \"birini sarıp birini açık bırakırım\" diyen cevap 1 puan."),
 ("Deneyde sabit tutulması gereken iki değişken yazınız.","Süngerlerin büyüklüğü ve türü, emdirilen su miktarı, ortamın sıcaklığı ve ışığı, bekleme süresi.",2,
  "Tek bir uygun kontrol değişkeni yazan cevap 1 puan; yağlı kâğıdın kullanılıp kullanılmamasını sabit tutulacak değişken olarak yazan cevaba puan verilmez.")],"P51")
# O2
CIZ["P52"]=cizgi2([2015,2016,2017,2018,2019,2020,2021],[[5,12,30,52,70,83,90]],[""],"Yıl","İlaca dirençli sivrisineklerin oranı (%)",ylim=(0,100),gen=(5.2,3))
o("veri_yorumlama","zor",
"Bir belediye, 2015 yılından itibaren her yaz bataklık bölgesine aynı böcek ilacını püskürtüyor. Halk sağlığı uzmanları, bölgedeki sivrisineklerden alınan örneklerde ilaca dirençli bireylerin oranını grafikteki gibi kaydediyor.",
[("Grafiğe göre ilaca dirençli sivrisineklerin oranı nasıl değişmiştir? İki değerle açıklayınız.","Oran yıllar içinde sürekli artmıştır; 2015'te %5 iken 2021'de %90'a çıkmıştır.",2,
  "Artışı belirtip grafikten değer okumayan cevap 1 puan."),
 ("Bu değişimi doğal seçilim ve varyasyon kavramlarını kullanarak açıklayınız.","Topluluğun başında ilaca dirençli az sayıda birey vardı (varyasyon). İlaç her yıl duyarlı sivrisinekleri öldürdü, dirençliler hayatta kalıp üredi ve direnç özelliğini yavrularına aktardı; böylece dirençlilerin oranı arttı.",3,
  "Duyarlıların ölüp dirençlilerin üremesini açıklayıp başlangıçta dirençli bireylerin bulunduğunu (varyasyon) belirtmeyen cevap 2 puan; yalnız \"sivrisinekler ilaca alıştı\" diyen cevap 0 puan, yalnız \"dirençliler hayatta kaldı\" diyen cevap 1 puan."),
 ("Belediyenin aynı ilacı kullanmayı sürdürmesi uygun mudur? Grafiğe dayanarak gerekçelendiriniz.","Uygun değildir; sivrisineklerin %90'ı artık bu ilaca dirençlidir, ilaç etkisini büyük ölçüde yitirmiştir. Farklı yöntemler (durgun suların kurutulması, farklı ilaçlar, biyolojik mücadele) kullanılmalıdır.",2,
  "\"Uygun değildir\" deyip grafikteki yüksek direnç oranını gerekçe göstermeyen cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=tab(["Canlı","Yaşadığı ortam","Gözlenen özellik"],
   [["Kutup ayısı","Buzlu kutup bölgesi","Deri altında kalın yağ tabakası"],["Çöl tilkisi","Sıcak ve kurak çöl","Çok büyük kulaklar"],
    ["Ördek","Göl ve sulak alanlar","Perdeli ayaklar"],["Yarasa","Karanlık mağaralar","Ses dalgalarının yansımasıyla yön bulma"]],w=[11,16,26])
o("karsilastirma","kolay",
"Bir doğa müzesinin rehberi, farklı ortamlarda yaşayan dört canlının birer özelliğini ziyaretçi kartına yazmıştır.",
[("Tablodaki canlılardan ikisini seçerek her birinin özelliğinin, yaşadığı ortamda canlıya nasıl bir yarar sağladığını açıklayınız.","Örnek: Kutup ayısının yağ tabakası soğukta ısı kaybını azaltır. Çöl tilkisinin büyük kulakları vücut ısısının atılmasını kolaylaştırır. Ördeğin perdeli ayakları suda kürek gibi iterek yüzmeyi sağlar. Yarasa, ses yansımasıyla karanlıkta yön bulur ve avını yakalar.",2,
  "Yalnız bir canlının özelliğini doğru açıklayan cevap 1 puan."),
 ("Kutup ayısı ile çöl tilkisinin ortamları yer değiştirseydi tablodaki özelliklerinin onları nasıl etkileyeceğini nedenleriyle yazınız.","Kutup ayısı çölde yağ tabakası yüzünden ısısını atamaz ve aşırı ısınır. Çöl tilkisi kutupta büyük kulaklarından çok ısı kaybeder ve üşür. Özellikler yeni ortamda yarar yerine zarar verir.",3,
  "İki canlı için de sonucu yazıp nedenini yalnız birinde açıklayan cevap 2 puan; yalnız bir canlı için doğru açıklama yapan cevap 1 puan."),
 ("Tablodaki özelliklerin adaptasyon sayılabilmesi için taşıması gereken koşulu yazınız.","Kalıtsal olmaları, yani yavrulara aktarılmaları gerekir; canlının sonradan kazandığı özellikler adaptasyon sayılmaz.",2,
  "\"Yararlı olmalı\" deyip kalıtsallıktan söz etmeyen cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=diyalog([("Sude","Mağara balıklarının ataları karanlıkta gözlerini kullanmadığı için gözleri körelmiş ve bu körelmiş gözler yavrularına geçmiş."),
                    ("Barkın","Mağara balıklarında gözü küçük olan bireyler de vardı; karanlıkta gözün yararı olmadığı için bu bireyler dezavantajlı olmadı ve kuşaklar boyunca çoğaldı."),
                    ("Lale","Bir mağara balığı aydınlık bir akvaryuma konursa birkaç ay içinde gözleri büyür.")])
o("gorus_degerlendirme","orta",
"Biyoloji kulübünde, karanlık mağara göllerinde yaşayan ve gözleri çok küçülmüş balıklar tartışılıyor. Üç öğrencinin görüşü panoya not edilmiştir.",
[("Sude'nin açıklamasındaki yanlışlık nedir? Açıklayınız.","Sude, bireyin yaşamı boyunca kullanmadığı için değişen bir organın yavrulara geçtiğini düşünmektedir; oysa kazanılmış özellikler DNA'yı değiştirmez ve kalıtsal değildir.",2,
  "\"Yanlış\" deyip kazanılmış özelliklerin yavrulara geçmediğini belirtmeyen cevap 1 puan."),
 ("Barkın'ın açıklaması hangi kavramlara dayanmaktadır? Bu kavramları açıklamasından örnekle gösteriniz.","Varyasyon (toplulukta gözü küçük ve büyük bireylerin bulunması) ve doğal seçilim (ortamda dezavantajlı olmayan küçük gözlü bireylerin kuşaklar boyunca çoğalması) kavramlarına dayanır.",3,
  "İki kavramı adlandırıp yalnız birini açıklamadan örneklendiren cevap 2 puan; yalnız bir kavramı doğru adlandıran cevap 1 puan."),
 ("Lale'nin tahminini değerlendiriniz.","Yanlıştır; gözlerin küçük olması kalıtsal bir özelliktir, balık aydınlık ortama konunca birkaç ayda gözleri büyümez.",2,
  "\"Yanlış\" deyip kalıtsallıkla gerekçelendirmeyen cevap 1 puan.")],"P54")
# O5
CIZ["P55"]=akis(["Kumul adasında kertenkelelerin bir kısmı açık, bir kısmı koyu renklidir; renk kalıtsaldır","Yırtıcı kuşlar açık renkli kumda koyu kertenkeleleri daha kolay fark eder",
                 "Açık renkli kertenkeleler daha çok hayatta kalıp ürer","Birçok kuşak sonra topluluktaki kertenkelelerin büyük çoğunluğu açık renklidir"],w=50)
o("surec_siralama","orta",
"Bir ekoloji kitabında, beyaz kumullarla kaplı bir adada kertenkele topluluğunun kuşaklar içinde nasıl değiştiği akış şemasıyla özetlenmiştir.",
[("Şemanın ilk adımının örneklediği kavramı ve bu adım olmasaydı sürecin nasıl etkileneceğini yazınız.","Varyasyonu örnekler. Toplulukta renk farklılığı olmasaydı seçilim yapılacak farklı bireyler bulunmaz, topluluğun rengi değişmezdi.",2,
  "\"Varyasyon\" deyip bu adımın yokluğunda sürecin nasıl etkileneceğini açıklamayan cevap 1 puan."),
 ("Şemadaki sürecin doğal seçilim olarak adlandırılmasının nedenini açıklayınız.","Ortam koşulları (yırtıcı kuşlar ve açık renkli kum) ortama uyan açık renkli bireylerin daha çok hayatta kalıp üremesini sağlamış, onların kalıtsal özellikleri yavrulara aktarılarak toplulukta yaygınlaşmıştır.",3,
  "Hayatta kalma ve üremeyi açıklayıp özelliğin kalıtsal aktarımını belirtmeyen cevap 2 puan; yalnız \"açık renkliler kaldı\" diyen cevap 1 puan."),
 ("Adada yırtıcı kuş hiç olmasaydı kertenkele renklerinin oranında benzer bir değişim beklenir miydi? Gerekçesiyle yazınız.","Beklenmezdi; renk farkı hayatta kalmayı etkilemeyeceği için açık renkli bireylerin üstünlüğü olmazdı ve oranlar önemli ölçüde değişmezdi.",2,
  "\"Beklenmezdi\" deyip seçici etkenin ortadan kalkmasıyla ilişkilendirmeyen cevap 1 puan.")],"P55")
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Toprak solucanlarının toprağın içinde yaşaması, ışıktan ve kuruluktan kaçınmalarıyla ilişkilendirilir. Bir öğrenci, solucanların ışıktan kaçıp kaçmadığını sınamak istiyor. Elinde bir ayakkabı kutusu, siyah karton, nemli toprak, el feneri ve 10 solucan vardır.",
[("Bu deney için bir hipotez yazınız.","Solucanlar kutunun aydınlık yarısı yerine karanlık yarısında toplanır.",2,
  "Işık ile solucanların davranışı arasında ilişki kurup yönünü belirtmeyen hipotez 1 puan."),
 ("Deneyi nasıl kuracağınızı ve hangi değişkeni sabit tutacağınızı açıklayınız.","Kutunun tabanına her yere aynı nemde, aynı kalınlıkta toprak serilir. Kutunun yarısının üstü siyah kartonla kapatılır, diğer yarısına el feneriyle ışık verilir. Solucanlar ortaya bırakılır; 10 dakika sonra iki bölmedeki solucanlar sayılır. Toprağın nemi ve sıcaklığı iki bölmede aynı tutulur.",3,
  "Kutunun yarısını karartıp diğer yarısını aydınlatmayı açıklayıp toprak neminin iki bölmede aynı olması gerektiğini belirtmeyen cevap 2 puan; yalnız \"ışığa koyup bakarım\" diyen cevap 1 puan."),
 ("Deneyin güvenilirliğini artırmak için neler yapılabilir? Bir öneri yazınız.","Deney birkaç kez tekrarlanmalı ve her tekrarda karanlık bölme kutunun farklı ucuna alınmalıdır; ayrıca daha fazla solucanla çalışılabilir.",2,
  "\"Tekrar edilmeli\" deyip nasıl tekrar edileceğini ya da neden gerektiğini açıklamayan cevap 1 puan.")])
# O7
GEM["P57"]=("""One panel: a barn owl at night swooping down silently over a moonlit meadow toward a small mouse in the grass. The owl is shown in side view with wings spread: large forward-facing eyes in a flat heart-shaped facial disc; the leading edge of the outer wing feathers has a visible soft comb-like fringe (draw one wing feather enlarged in a circular zoom inset); long legs with sharp curved talons extended toward the mouse. Dark blue night sky with a moon; grass silhouettes. No text, no numbers.""",[])
o("neden_sonuc","kolay",
"Bir belgeselde, gece avlanan peçeli baykuşun bir fareyi yakalamak üzere süzüldüğü an fotoğraflanmıştır. Fotoğrafın köşesinde baykuşun kanat tüylerinden biri büyütülerek gösterilmiştir.",
[("Baykuşun büyük ve öne bakan gözlerinin gece avlanmasına katkısını açıklayınız.","Büyük gözler az ışıkta daha çok ışık toplayarak karanlıkta görmeyi kolaylaştırır; öne bakan gözler avın uzaklığını doğru tahmin etmeyi sağlar.",2,
  "Gözlerin karanlıkta görmeyi kolaylaştırdığını yazıp nedenini (çok ışık toplama) açıklamayan cevap 1 puan."),
 ("Büyütülen tüydeki tarak gibi saçaklı kenarın işlevi ne olabilir? Fotoğraftaki durumla ilişkilendiriniz.","Saçaklı kenar uçarken oluşan sesi azaltır; baykuş fareye sessizce yaklaştığı için fare onu duymadan yakalanır.",3,
  "Sesi azalttığını yazıp av ile ilişkilendirmeyen cevap 2 puan; yalnız \"uçmayı kolaylaştırır\" diyen cevap 0 puan, \"sessiz uçar\" deyip işlevi açıklamayan cevap 1 puan."),
 ("Baykuşun bu özelliklerinin adaptasyon sayılmasının iki nedenini yazınız.","Bu özellikler baykuşun yaşadığı ortamda (gece) avlanıp hayatta kalmasını kolaylaştırır ve kalıtsaldır; yavru baykuşlarda da görülür.",2,
  "Hayatta kalmaya yararını ya da kalıtsallığı belirten, ikisini birlikte belirtmeyen cevap 1 puan.")],"P57")
# O8
CIZ["P58"]=cubuk2(["İmparator\n(-20 °C)","Kral\n(3 °C)","Afrika\n(18 °C)","Galapagos\n(23 °C)"],[[30,13,3,2.5]],[""],"Ortalama kütle (kg)",ylim=(0,35),gen=(5.4,3),xl="Penguen türü (yaşadığı bölgenin yıllık ortalama sıcaklığı)")
o("veri_yorumlama","orta",
"Bir kutup araştırmacısı, farklı bölgelerde yaşayan dört penguen türünün ortalama kütlelerini ve yaşadıkları bölgenin yıllık ortalama sıcaklığını grafikte göstermiştir.",
[("Grafiğe göre penguenlerin kütlesi ile yaşadıkları bölgenin sıcaklığı arasında nasıl bir ilişki vardır? Değerlerle açıklayınız.","Sıcaklık azaldıkça kütle artmaktadır; -20 °C'de yaşayan imparator pengueni 30 kg, 23 °C'de yaşayan Galapagos pengueni 2,5 kg'dır.",2,
  "İlişkiyi doğru yazıp grafikten değer kullanmayan cevap 1 puan."),
 ("İri bir vücudun soğuk ortamda penguene nasıl bir yarar sağlayabileceğini açıklayınız.","İri vücut, kütlesine göre daha küçük bir yüzeyden ısı kaybettiği için vücut ısısını daha iyi korur; ayrıca daha kalın yağ tabakası taşıyabilir.",3,
  "Isıyı daha iyi koruduğunu yazıp nedenini (yüzey-kütle ilişkisi ya da yağ tabakası) açıklamayan cevap 1 puan; yalnız yağ tabakasından söz eden cevap 2 puan."),
 ("Bir Galapagos pengueni Antarktika'ya götürülürse orada yıllarca kalınca imparator pengueni kadar iri olur mu? Açıklayınız.","Olmaz; vücut büyüklüğü türe özgü kalıtsal bir özelliktir, birey yeni ortamda yaşadığı için bu özelliği değişmez.",2,
  "\"Olmaz\" deyip kalıtsallıkla gerekçelendirmeyen cevap 1 puan.")],"P58")
# O9
CIZ["P59"]=tab(["Koyun ırkı","Yapağı (yün) kalınlığı","Soğuğa dayanıklılık","Kuraklıkta su ihtiyacı","Yavru başına süt verimi"],
   [["K","Çok kalın","Yüksek","Orta","Orta"],["L","İnce","Düşük","Az","Yüksek"],["M","Kalın","Yüksek","Az","Orta"],["N","Orta","Orta","Çok","Yüksek"]],w=[7,11,11,11,11])
o("karar_tasarim","orta",
"Erzurum'un yüksek bir yaylasında kışlar çok soğuk ve uzun, yazlar ise kısa ve kuraktır. Bir hayvancılık kooperatifi, bu yayla için koyun ırkı seçecektir. Uzmanların hazırladığı tabloda dört ırkın özellikleri verilmiştir.",
[("Yayla koşullarına en uygun ırk hangisidir? Tablodaki en az iki özellikle gerekçelendiriniz.","M ırkı; kalın yapağısı ve yüksek soğuk dayanıklılığı uzun ve soğuk kışa, az su ihtiyacı kurak yaza uygundur.",3,
  "M'yi seçip yalnız bir özellikle gerekçelendiren cevap 2 puan; K'yi seçip soğuğa dayanıklılığını gerekçe gösteren cevap 1 puan."),
 ("L ırkı süt verimi yüksek olduğu hâlde bu yayla için neden uygun olmadığını açıklayınız.","İnce yapağısı ve düşük soğuk dayanıklılığı nedeniyle uzun ve soğuk kışa uyumlu değildir; hayvanlar hastalanabilir ya da ölebilir.",2,
  "Soğuğa dayanıksızlığı yazıp ince yapağıyla ilişkilendirmeyen cevap 1 puan."),
 ("Irkların bu özelliklerinin yavrularda da görülmesi seçim için neden önemli olduğunu açıklayınız.","Özellikler kalıtsal olduğu için seçilen ırkın yavruları da yaylanın koşullarına uyumlu olur; kooperatif her yıl yeni hayvan almak zorunda kalmaz.",2,
  "Kalıtsallığı belirtip seçimin uzun vadeli yararıyla ilişkilendirmeyen cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=kartlar([("1","Adaptasyonlar, canlının yaşadığı ortamda hayatta kalma ve üreme şansını artıran kalıtsal özelliklerdir."),
                    ("2","Kutup tavşanı soğuğa uyum sağlamak istediği için kulaklarını küçültmüştür."),
                    ("3","Bir türün bireyleri arasındaki kalıtsal farklılıklara varyasyon denir."),
                    ("4","Antrenmanla hızlanan bir koşucunun bu hızı, çocuklarına adaptasyon olarak geçer.")],ncol=2,w=32,kw=2.85)
o("hata_bulma","orta",
"Gülsüm, adaptasyon konusunu özetlemek için dört cümleyi kartlara yazıyor. Öğretmeni kartlardan ikisinde bilimsel hata olduğunu söylüyor.",
[("Hatalı kartları belirleyiniz.","2 ve 4 numaralı kartlar.",2,
  "Hatalı kartlardan yalnız birini doğru belirleyen cevap 1 puan."),
 ("Hatalı kartların her birini doğru biçimde yeniden yazınız.","2: Kutup tavşanlarının kulaklarının küçük olması, soğukta ısı kaybını azaltan ve kuşaklar boyunca doğal seçilimle yaygınlaşan kalıtsal bir özelliktir. 4: Antrenmanla kazanılan hız kalıtsal değildir; çocuklara geçmez ve adaptasyon sayılmaz.",3,
  "İki kartı da düzeltip yalnız birinde doğru gerekçe veren cevap 2 puan; yalnız bir kartı doğru düzelten cevap 1 puan."),
 ("3 numaralı karttaki kavramın doğal seçilim için neden gerekli olduğunu açıklayınız.","Doğal seçilim, bireyler arasındaki farklılıklar üzerinden işler; ortama daha uyumlu olan bireyler daha çok hayatta kalıp ürer. Farklılık olmasaydı seçilecek bir özellik bulunmazdı.",2,
  "Farklılıkların gerekliliğini belirtip seçilimle ilişkilendirmeyen cevap 1 puan.")],"P60")
# O11
CIZ["P61"]=tab(["Tohumların toplandığı yükseklik","Doğal ortamındaki ortalama boy (cm)","Deniz seviyesindeki ortak bahçede ortalama boy (cm)"],
   [["100 m","80","78"],["1400 m","50","52"],["3000 m","20","22"]],w=[16,16,20])
o("hipotez_sinama","zor",
"Bir civanperçemi türü, deniz seviyesinden yüksek dağlara kadar farklı yüksekliklerde yetişmektedir. Bir botanikçi, üç farklı yükseklikten topladığı tohumları deniz seviyesindeki bir bahçede aynı koşullarda yetiştirip boyları ölçüyor.",
[("\"Yüksek dağlardaki civanperçemlerinin kısa olması yalnız dağdaki soğuk ve rüzgârdan kaynaklanır, kalıtsal değildir.\" hipotezi bu verilerle desteklenir mi? Açıklayınız.","Desteklenmez; 3000 m'den toplanan tohumlar deniz seviyesindeki bahçede de yaklaşık 22 cm boyunda kalmıştır. Ortam aynıyken boy farkının sürmesi kısalığın kalıtsal olduğunu gösterir.",3,
  "\"Desteklenmez\" deyip ortak bahçe verisini kullanmayan cevap 1 puan; veriyi kullanıp kalıtsallık sonucunu açıkça yazmayan cevap 2 puan."),
 ("Ortak bahçede yetiştirmenin bu araştırmadaki önemini açıklayınız.","Bütün tohumlar aynı koşullarda yetiştiği için ortamın etkisi eşitlenir; kalan farklar kalıtsal farklılıklara bağlanabilir.",2,
  "Ortamın aynı olduğunu belirtip kalıtsal farkla ilişkilendirmeyen cevap 1 puan."),
 ("Yüksek dağlarda kısa boylu olmanın bitkiye nasıl bir yarar sağlayabileceğini yazınız.","Kısa boy, güçlü rüzgârdan ve soğuktan daha az etkilenmeyi, karın altında korunmayı sağlar; bitki kısa yaz mevsiminde daha hızlı çiçeklenebilir.",2,
  "Yalnız bir genel yarar yazıp dağ koşullarıyla ilişkilendirmeyen cevap 1 puan.")],"P61")
# O12
GEM["P62"]=("""One panel, top view of a large rectangular piece of fabric laid flat on a classroom floor. The fabric has a busy pattern of small grey and black irregular stripes and blotches (like tree bark, no letters or symbols). On it are scattered 60 small paper circles of three kinds in equal numbers: plain white circles (very easy to see), plain red circles (very easy to see), and circles printed with the same grey-black striped pattern as the fabric (very hard to see). Two student hands reach in from the edge picking up circles. No text, no numbers.""",[])
o("model_benzetme","orta",
"Bir öğretmen, ağaç kabuğuna benzeyen desenli bir kumaşın üzerine üç türde kâğıt daire saçıyor: beyaz, kırmızı ve kumaşla aynı desende olanlar. Öğrenciler sırayla 15 saniye boyunca gördükleri daireleri topluyor.",
[("Bu modelde kumaş, kâğıt daireler ve öğrencilerin doğada neyi temsil ettiğini yazınız.","Kumaş ağaç kabuğunu (yaşam ortamını), kâğıt daireler farklı renkteki güveleri (avları), öğrenciler ise avlarını görerek bulan kuşları (yırtıcıları) temsil eder.",3,
  "Üç öğeden ikisini doğru eşleştiren cevap 2 puan; yalnız birini doğru eşleştiren cevap 1 puan."),
 ("Etkinliğin sonunda kumaşta en çok hangi dairelerin kalması beklenir? Nedeniyle yazınız.","Kumaşla aynı desendeki daireler; zemine uydukları için zor fark edilir ve daha az toplanırlar.",2,
  "Doğru daireleri belirtip zemine uyumla gerekçelendirmeyen cevap 1 puan."),
 ("Bu modelin doğal seçilimi açıklamada eksik kaldığı bir yönü yazınız.","Modelde kumaşta kalan daireler üreyip yavru oluşturmaz; doğal seçilimde hayatta kalanların üreyip özelliklerini yavrularına aktarması gerekir.",2,
  "Model ile gerçek arasında bir fark yazıp bunu doğal seçilimle ilişkilendirmeyen cevap 1 puan.")],"P62")
# O13 — çözüm tasarlatan
GEM["P63"]=("""One panel: a hot desert landscape at midday, side view, pale sand and a strong sun. In the foreground, a cut-away view of the sand shows a fennec fox resting in a cool underground burrow beneath the surface. In the middle, a dromedary camel stands with its pale, light-coloured fur. On the right, a large barrel cactus with a thick, ribbed, waxy-looking surface and a pale colour. In the background, a traditional mud-brick village with thick light-coloured walls and very small windows, and narrow shaded alleys. No people, no text, no numbers.""",[])
o("cozum_tasarimi","zor",
"Sıcak ve kurak bir bölgede kurulacak yeni bir okul binası için mimarlar, enerji harcayan klimalara daha az ihtiyaç duyulmasını istiyor. Bunun için çölde yaşayan canlıların adaptasyonlarından esinlenmeye karar veriyorlar.",
[("Görseldeki canlılardan ikisinin birer adaptasyonunu yazınız ve bu adaptasyonların sıcağa karşı nasıl koruma sağladığını açıklayınız.","Çöl tilkisi gündüz serin olan yer altı yuvasında dinlenir; toprak, sıcağı yüzeyde tutar. Devenin açık renkli kürkü güneş ışığını daha az soğurur. Kaktüsün kalın, mumsu yüzeyi su kaybını azaltır.",2,
  "Yalnız bir canlının adaptasyonunu işleviyle açıklayan cevap 1 puan."),
 ("Bu adaptasyonlardan esinlenerek okul binası için üç tasarım önerisi yazınız ve her birinin hangi adaptasyona dayandığını belirtiniz.","1) Binanın dış cephesi açık renge boyanır (devenin açık renkli kürkü). 2) Binanın bir bölümü yarı gömülü yapılır ya da bodrum katında serin sınıflar olur (çöl tilkisinin yuvası). 3) Duvarlar kalın, pencereler küçük ve gölgelikli yapılır; çatıya yalıtım konur (kaktüsün kalın yüzeyi).",3,
  "Üç öneriden ikisini adaptasyonla ilişkilendiren ya da üç öneri yazıp yalnız birini ilişkilendiren cevap 2 puan; yalnız bir uygun öneri yazan cevap 1 puan."),
 ("Önerilerinizden birinin işe yarayıp yaramadığını sınamak için basit bir model deneyi açıklayınız.","Aynı büyüklükteki iki karton kutudan biri beyaza, diğeri siyaha boyanır; içlerine termometre konur ve güneşte aynı süre bekletilir. İçerideki sıcaklıklar karşılaştırılır.",2,
  "Karşılaştırma yapılacak iki düzenek kurup ölçülecek değişkeni belirtmeyen cevap 1 puan.")],"P63")
# O14
GEM["P64"]=("""Four panels side by side, each a close-up textbook illustration of one plant seed or fruit, drawn at a similar size, plain light background. Panel 1: a dandelion seed with a long thin stalk and a white feathery parachute (pappus) on top, drifting in the air. Panel 2: a burdock burr: a round seed head covered in many tiny hooked spines, stuck onto the fur of a dog's leg. Panel 3: a maple seed pair with two long papery wings, spinning as it falls. Panel 4: a coconut floating on sea water, its thick fibrous husk visible in a cut-away showing the air-filled fibres. No text, no numbers, no arrows.""",["1","2","3","4"])
o("karsilastirma","orta",
"Bir botanik bahçesinin \"Tohumların yolculuğu\" sergisinde dört bitkinin tohum ya da meyvesi büyütülmüş çizimlerle tanıtılmıştır. Bitkiler hareket edemediği için tohumlarının ana bitkiden uzaklara taşınması yeni yerlerde yetişmelerini sağlar.",
[("Çizimlerdeki tohum ve meyvelerin her birinin nasıl taşındığını yapısıyla ilişkilendirerek yazınız.","1: Paraşüt gibi tüyleri sayesinde rüzgârla. 2: Kancalı dikenleriyle hayvanların tüylerine tutunarak. 3: Kanatları sayesinde dönerek rüzgârla. 4: Hava dolu lifli kabuğu sayesinde suda yüzerek.",3,
  "Dört taşıma yolundan üçünü yapıyla ilişkilendiren cevap 2 puan; yalnız ikisini doğru yazan cevap 1 puan."),
 ("1 ve 3 numaralı tohumların yapılarını karşılaştırınız; ortak işlevleri nedir?","İkisi de hafif ve rüzgârın taşıyabileceği geniş yüzeylere (tüy, kanat) sahiptir; düşüşü yavaşlatarak rüzgârla uzaklara gitmelerini sağlar.",2,
  "Ortak işlevi (rüzgârla taşınma) yazıp yapısal benzerliği belirtmeyen cevap 1 puan."),
 ("4 numaralı meyvenin yapısı, bu bitkinin hangi ortamda yaygın olabileceğini gösterir? Nedeniyle yazınız.","Deniz kıyılarında ve adalarda yaygın olmasını açıklar; meyvesi denizde yüzerek başka kıyılara ulaşıp orada çimlenebilir.",2,
  "\"Kıyı\" ya da \"su kenarı\" deyip yüzerek taşınmayla ilişkilendirmeyen cevap 1 puan.")],"P64")
# O15 — deney tasarlatan
GEM["P65"]=("""One panel: laboratory materials laid out neatly on a white table, seen from slightly above. From left to right: two identical small empty metal tin cans; a roll of aluminium foil; a pair of scissors; a roll of adhesive tape; two identical glass laboratory thermometers; a kettle; a measuring jug; a stopwatch with blank display. Nothing else on the table. No people, no text, no numbers, no labels readable.""",[])
o("deney_tasarimi","orta",
"Çöl tilkisinin büyük kulaklarının vücut ısısını atmaya yardım ettiği düşünülmektedir. Bir öğrenci, teneke kutuları tilkinin vücudu, alüminyum folyodan kesilip kutulara yapıştırılacak parçaları kulaklar olarak kullanarak bu düşünceyi modellemek istiyor.",
[("Bu deneyin bağımsız ve bağımlı değişkenlerini yazınız.","Bağımsız değişken: kutulara yapıştırılan folyo \"kulakların\" büyüklüğü (yüzey alanı). Bağımlı değişken: belirli bir süre sonra kutudaki suyun sıcaklığı (soğuma miktarı).",2,
  "Değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Görseldeki malzemeleri kullanarak deneyin adımlarını yazınız.","1) Folyodan iki büyük ve iki küçük kulak kesilir. 2) Büyük kulaklar bir kutuya, küçükler öteki kutuya bantla yapıştırılır. 3) İki kutuya aynı sıcaklıkta ve eşit miktarda sıcak su konur. 4) Termometreler yerleştirilir, aynı ortamda 20 dakika beklenir. 5) Son sıcaklıklar karşılaştırılır.",3,
  "Kulak büyüklüğünü değiştirip sıcaklığı ölçmeyi içeren ama su miktarı ve başlangıç sıcaklığının eşit olacağını belirtmeyen cevap 2 puan; yalnız \"kulak takıp ölçerim\" diyen cevap 1 puan."),
 ("Büyük kulaklı kutudaki su daha çok soğursa bu sonucun çöl tilkisi hakkında hangi düşünceyi desteklediğini açıklayınız.","Büyük kulakların ısıyı dışarı atmayı kolaylaştırdığı düşüncesini destekler; büyük kulaklar sıcak çölde tilkinin serinlemesine yardım eder.",2,
  "Sonucu yazıp çöl ortamıyla ilişkilendirmeyen cevap 1 puan.")],"P65")
