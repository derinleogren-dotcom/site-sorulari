KOD="F.8.4.4.7"; AD="Asit yağmurlarının önlenmesine yönelik çözüm önerileri sunar."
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
CIZ["P01"]=kartlar([("K","Gazlar havadaki su buharıyla birleşerek asit oluşturur."),("L","Kömür ve petrol gibi fosil yakıtlar yakılır."),
                     ("M","Asitli su damlaları yağmur ya da kar olarak yere düşer."),("N","Bacalardan ve egzozlardan kükürt ve azot oksit gazları havaya karışır.")],sut=2,gen=(6.2,2.5),w=27)
q("surec_siralama","görselli","kolay",
"Çevre kulübü üyesi Eylül, asit yağmurunun nasıl oluştuğunu anlatmak için dört kart hazırlıyor ancak kartları panoya karışık asıyor.\n\n**Kartlardaki olaylar oluşum sırasına göre nasıl dizilmelidir?**",
["L, N, K, M","N, L, K, M","L, K, N, M","K, L, N, M"],
[None,"Gazların havaya karışması için önce yakıtların yakılması gerekir; N, L'den önce gelemez.",
 "Asit, gazlar havaya karıştıktan sonra su buharıyla birleşerek oluşur; K, N'den önce gelemez.",
 "Asidin oluşması için önce yakıt yakılmalı ve gazlar havaya karışmalıdır; süreç K ile başlamaz."],
"Asit yağmuru fosil yakıtların yakılmasıyla başlar (L). Yanma sonucu oluşan kükürt dioksit ve azot oksit gazları bacalardan ve egzozlardan havaya karışır (N). Bu gazlar atmosferdeki su buharıyla birleşerek asit oluşturur (K) ve asitli damlalar yağışla yere iner (M). C seçeneği, asidin gazlar havaya çıkmadan oluştuğunu sanan öğrenciyi yakalar.","P01")
# 2
def _istasyon(ad,de,yl,cizgi=5.6,et="kirlenmemiş yağmur (pH 5,6)",gen=(5.2,3.0),renk="#4fc3f7",ylim=(3,6.4)):
    def f(ax):
        ax.bar(ad,de,color=renk,ec="k"); ax.set_ylim(*ylim); ax.set_ylabel(yl,fontsize=9.5)
        for i,v in enumerate(de): ax.text(i,v-.08,_vir(f"{v:.1f}"),ha="center",va="top",fontsize=9.5,weight="bold",zorder=5,bbox=dict(boxstyle="round,pad=.15",fc="white",ec="none",alpha=.9))
        ax.axhline(cizgi,ls="--",c="#c62828",lw=1.1,zorder=3); ax.text(len(ad)-.5,ylim[1]-.05,"- - -  "+et,ha="right",va="top",fontsize=8.8,color="#c62828")
        ax.tick_params(labelsize=9.5); ax.spines[["top","right"]].set_visible(False)
        ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)
CIZ["P02"]=_istasyon(["K","L","M","N"],[5.5,4.3,5.2,5.6],"Yağmur suyunun pH değeri")
q("veri_yorumlama","grafikli","kolay",
"Meteoroloji uzmanı Ferda Hanım, bir ildeki dört ölçüm istasyonunda aynı gün toplanan yağmur sularının pH değerlerini karşılaştırıyor. İstasyonlardan biri kömürle çalışan bir termik santralin hemen yakınındadır.\n\n**Grafiğe göre termik santrale en yakın istasyon büyük olasılıkla hangisidir?**",
["K","L","M","N"],
["K'deki yağmurun pH'ı 5,5'tir; kirlenmemiş yağmura çok yakındır.",
 None,
 "M'deki yağmur biraz asidiktir (pH 5,2) ama en asidik yağmur L'dedir.",
 "N'deki yağmurun pH'ı 5,6'dır; kirlenmemiş yağmur değerindedir, santralin etkisi görülmez."],
"Termik santralde kömürün yanmasıyla oluşan kükürt dioksit, yağmuru asitleştirir; santrale en yakın yerde yağmurun en asidik, yani pH'ının en düşük olması beklenir. Grafikte en düşük pH 4,3 ile L istasyonundadır. N'deki değer kırmızı çizgiyle gösterilen kirlenmemiş yağmur değeridir.","P02",sira=True,dogru="L")
# 3
GEM["P03"]=("""Two panels side by side showing the same white marble statue of a standing robed woman on a stone pedestal in a city square, same viewpoint. Panel 1 (an old photograph-like scene, but still flat colour): the statue is crisp and new; facial features, fingers and folds of the robe are sharp and detailed; the city behind has only low houses. Panel 2 (today): the same statue is badly worn: the face is blurred and almost featureless, fingers are rounded stumps, robe folds are smoothed, and there are dark grey streaks running down from the shoulders; behind it the city now has several tall factory chimneys releasing grey smoke and many cars. No text, no numbers, no people other than the statue.""",["Yüz yıl önce","Bugün"])
q("neden_sonuc","görselli","kolay",
"Bir şehir müzesi, meydandaki mermer heykelin yüz yıl önceki ve bugünkü görünümünü yan yana sergiliyor. Ziyaretçi rehberi Yusuf Bey, heykeldeki değişimin en önemli nedenini açıklıyor.\n\n**Resimlere göre heykeldeki değişimin en önemli nedeni aşağıdakilerden hangisidir?**",
["Fabrika ve araçlardan çıkan gazların oluşturduğu asit yağmurları mermeri aşındırmıştır.",
 "Heykeli ziyaret eden insanların dokunmaları mermeri zamanla aşındırmıştır.",
 "Mermer, yalnız yaz aylarındaki yüksek sıcaklık nedeniyle erimiştir.",
 "Bacalardan çıkan duman, heykelin yüzeyine yapışarak onu büyütmüştür."],
[None,"Dokunma bazı yerleri parlatabilir ama heykelin baştan aşağı her yerinin aşınmasını açıklamaz; resimde şehrin sanayileştiği görülmektedir.",
 "Mermer hava sıcaklığında erimez; yüzeydeki aşınma kimyasal bir tepkimeyle oluşur.",
 "Heykel büyümemiş, ayrıntılarını kaybederek küçülmüştür; koyu izler asitli suyun aktığı yollardır."],
"İkinci resimde şehirde fabrika bacaları ve çok sayıda araç vardır; heykelin yüzü, parmakları ve giysi kıvrımları aşınmış, omuzlarından aşağı koyu izler oluşmuştur. Fosil yakıtların yanmasıyla oluşan gazlar yağmuru asitleştirir ve asitli yağmur mermerle tepkimeye girerek onu aşındırır. B seçeneği yerel bir etkiyi açıklar ama heykelin her yerindeki aşınmayı açıklamaz.","P03")
# 4
def _tebesir4():
    def f(ax):
        ax.set_xlim(0,10.4); ax.set_ylim(-1.0,3.3); ax.set_aspect("equal"); ax.axis("off")
        for i,(ph,c) in enumerate((("7","#e3f2fd"),("5","#fff8e1"),("4","#ffe0b2"),("3","#ffccbc"))):
            x=.4+i*2.55; beher(ax,x,0,1.8,2.2,.6,c)
            ax.add_patch(Rectangle((x+.6,.05),.6,.4,fc="#fafafa",ec="#616161",lw=1.1,zorder=2))
            ax.text(x+.9,2.45,f"pH {ph}",ha="center",fontsize=10,weight="bold")
            ax.text(x+.9,-.12,"5 g tebeşir\n200 mL çözelti",ha="center",va="top",fontsize=8.5)
    return (f,(6.2,2.6))
CIZ["P04"]=_tebesir4()
q("deney_tasarimi","görselli","orta",
"Fen öğretmeni Ömer Bey, asit yağmurlarının mermer yapılara etkisini incelemek için tebeşir (mermerle aynı ana madde) parçalarını farklı pH değerlerindeki çözeltilere koyuyor. Bir hafta sonra parçaları kurutup tartacak.\n\n**Ömer Bey'in kurduğu düzenekte bağımsız değişken ve kontrol değişkeni hangi seçenekte doğru verilmiştir?**",
["Bağımsız: çözeltinin pH değeri — Kontrol: tebeşirin başlangıç kütlesi",
 "Bağımsız: tebeşirin kütlesindeki azalma — Kontrol: çözeltinin pH değeri",
 "Bağımsız: tebeşirin başlangıç kütlesi — Kontrol: çözeltinin hacmi",
 "Bağımsız: çözeltinin pH değeri — Kontrol: tebeşirin kütlesindeki azalma"],
[None,"Kütledeki azalma deneyin sonunda ölçülen sonuçtur (bağımlı değişken); pH ise kaptan kaba değiştirilmiştir.",
 "Her kapta 5 g tebeşir kullanılmıştır; başlangıç kütlesi değiştirilmemiş, sabit tutulmuştur.",
 "Kütle azalması sabit tutulan değil, ölçülen değişkendir."],
"Düzenekte dört kabın pH değerleri 7, 5, 4 ve 3'tür; değiştirilen değişken çözeltinin pH değeridir. Her kaba 5 g tebeşir ve 200 mL çözelti konmuştur; bunlar kontrol değişkenleridir. Bir hafta sonra ölçülecek kütle azalması bağımlı değişkendir; D seçeneği ölçülen değişkeni sabit tutulan değişkenle karıştırır.","P04")
# 5
CIZ["P05"]=tabw(["Çözeltinin pH'ı","Başta (g)","1 hafta sonra (g)","Kütle azalması (g)"],[["7","5,0","5,0","0"],["5","5,0","4,8","0,2"],["4","5,0","4,4","0,6"],["3","5,0","3,6","1,4"]],gen=(5.8,2.2),gw=[1.2,1,1.3,1.3])
q("deney_yorumlama","tablolu","orta",
"Kimya kulübündeki öğrenciler, eşit kütleli tebeşir parçalarını farklı pH değerlerindeki çözeltilerde bir hafta bekletip sonuçları tabloya yazıyor. Kulüp danışmanı Mehtap Hanım, sonuçlardan asit yağmurlarıyla ilgili bir çıkarım yapmalarını istiyor.\n\n**Tablodaki sonuçlardan yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?**",
["Yağmur ne kadar asidik olursa mermer yapılar o kadar hızlı aşınır.",
 "Yağmurun pH'ı arttıkça mermer yapılar daha hızlı aşınır.",
 "Asitli yağmur mermer yapıları aşındırmaz, yalnız rengini değiştirir.",
 "Yağmur pH'ı 5'in altına inmedikçe mermer hiç aşınmaz."],
[None,"İlişki ters kurulmuştur: pH arttıkça (asitlik azaldıkça) kütle azalması küçülmüş, pH 7'de hiç olmamıştır.",
 "Tabloda tebeşirlerin kütlesi azalmıştır; bu, maddenin aşınıp kaybolduğunu gösterir.",
 "pH 5'teki tebeşir de 0,2 g kütle kaybetmiştir; aşınma pH 5'te de vardır."],
"Tabloda pH 7'deki tebeşirin kütlesi değişmemiş; pH 5, 4 ve 3'te kütle azalması sırasıyla 0,2 g, 0,6 g ve 1,4 g olmuştur. pH küçüldükçe, yani asitlik arttıkça aşınma artmıştır. Bu sonuç, asidik yağmurların mermer heykel ve yapıları aşındırdığını, yağmur asitleştikçe zararın büyüdüğünü gösterir. B seçeneği pH ile asitlik arasındaki ilişkiyi ters bilen öğrenciyi yakalar.","P05")
# 6
q("karar_tercih","uzun şıklı","kolay",
"Okulda asit yağmurları konusunu öğrenen Kaan, bu soruna kendi günlük yaşamında katkı vermek istiyor.\n\n**Kaan'ın yapabileceği en uygun davranış aşağıdakilerden hangisidir?**",
["Yakın mesafelere yürüyerek ya da bisikletle gitmek, kullanılmayan elektrikli aletleri kapatmak",
 "Yağmurlu günlerde dışarı çıkmamak ve evdeki bitkileri yalnız musluk suyuyla sulamak",
 "Evdeki çöpleri ayırmadan atmak ama çöp kutusunun kapağını her zaman kapalı tutmak",
 "Okula her gün ailesinin arabasıyla gitmek ama arabayı her hafta yıkatmak"],
[None,"Bu davranış Kaan'ı ve bitkileri asitli yağmurdan korumaya yöneliktir; asit yağmuruna yol açan gazları azaltmaz.",
 "Çöp kutusunu kapalı tutmak kokuyu önler ama fosil yakıt kullanımını ve gaz salımını azaltmaz.",
 "Arabayı yıkatmak egzozdan çıkan gazları azaltmaz; her gün araba kullanmak salımı artırır."],
"Asit yağmurlarının nedeni, fosil yakıtların yakılmasıyla havaya karışan kükürt ve azot oksit gazlarıdır. Yürümek ve bisiklet kullanmak egzoz gazlarını, elektriği tasarruflu kullanmak ise elektrik üretmek için yakılan kömür ve doğalgazı azaltır. B seçeneği sonuçtan korunmaya yöneliktir; sorunun nedenini azaltmaz.")
# 7
q("varsayim","bağlam","zor",
"Bir kömür santralinin çevresindeki köylerde asit yağmurlarından şikâyet edilmektedir. Santral yönetimi, baca gazını arıtmak yerine bacayı iki kat yükseltmeyi düşünüyor.\n\n**Baca yükseltilseydi asit yağmuru sorunuyla ilgili ne olması beklenirdi?**",
["Gazlar daha uzaklara taşınır; asit yağmuru yakın köylerde azalır ama uzak bölgelere kayar.",
 "Gazlar yükseklerde yok olur; asit yağmuru tamamen ortadan kalkar.",
 "Gazlar yükseldikçe soğuyup katılaşır; asit yağmuru yerine asitli kar yağar.",
 "Baca yüksekliği gazların miktarını artırır; asit yağmuru yakın köylerde iki katına çıkar."],
[None,"Gazlar yükseklerde yok olmaz; rüzgârla taşınıp bulutlardaki su damlalarında çözünmeye devam eder.",
 "Baca yüksekliği gazların hâlini değiştirmez; asitli kar soğuk havaya bağlıdır, bacanın boyuna değil.",
 "Baca yüksekliği yakılan kömür miktarını değiştirmez; havaya verilen gaz miktarı aynı kalır."],
"Bacayı yükseltmek havaya verilen kükürt dioksit miktarını değiştirmez; yalnız gazların daha yüksekten çıkıp rüzgârla daha uzaklara taşınmasını sağlar. Bu durumda yakın köylerde yağmurun asitliği azalabilir ama gazlar başka bölgelerde asit yağmuruna yol açar. Gerçek çözüm baca gazının arıtılması ya da kömür yerine temiz enerji kullanılmasıdır; B seçeneği gazların kendiliğinden yok olacağını sanan öğrenciyi yakalar.")
# 8
def _kibrit():
    def f(ax):
        ax.set_xlim(0,10.2); ax.set_ylim(-1.1,4.6); ax.set_aspect("equal"); ax.axis("off")
        for x0,ad,yan in ((.5,"1. adım",True),(5.6,"2. adım",False)):
            ax.add_patch(FancyBboxPatch((x0,0),3.6,3.4,boxstyle="round,pad=0,rounding_size=.25",fc="#f1f8e9" if not yan else "#fafafa",ec="#37474f",lw=1.6))
            ax.add_patch(Rectangle((x0+.9,3.4),1.8,.35,fc="#90a4ae",ec="#37474f"))
            ax.add_patch(Rectangle((x0,0),3.6,.7,fc="#bbdefb",ec="none")); ax.plot([x0,x0+3.6],[.7,.7],c="#1565c0",lw=1)
            if yan:
                for dx in (1.4,1.8,2.2):
                    ax.plot([x0+dx,x0+dx],[1.0,2.3],c="#8d6e63",lw=2.5); ax.add_patch(Circle((x0+dx,2.4),.12,fc="#212121"))
                ax.add_patch(Rectangle((x0+1.2,.7),1.2,.3,fc="#bdbdbd",ec="#555"))
                for k in range(9): ax.add_patch(Circle((x0+.6+.3*k,2.9+.15*np.sin(k)),.13,fc="#9e9e9e",ec="none",alpha=.5))
                ax.text(x0+1.8,-.15,"Yanmış kibritler kapalı\nkavanozda; dumanı içerde",ha="center",va="top",fontsize=8.8)
            else:
                ax.add_patch(Rectangle((x0+1.5,.2),.5,1.9,fc="#e57373",ec="#b71c1c"))
                ax.text(x0+1.8,-.15,"Kavanoz çalkalandı; sudaki mavi\nturnusol kâğıdı kızardı",ha="center",va="top",fontsize=8.8)
            ax.text(x0+1.8,4.0,ad,ha="center",fontsize=10,weight="bold")
    return (f,(6.0,2.9))
CIZ["P06"]=_kibrit()
q("model_benzetme","görselli","orta",
"Fen öğretmeni Zafer Bey, dibinde biraz su bulunan bir kavanozun içinde başı kükürtlü üç kibrit yakıp kavanozun kapağını kapatıyor. Bir süre sonra kavanozu çalkalayıp suya mavi turnusol kâğıdı batırıyor.\n\n**Bu modelde kibritlerin yanması, kavanozdaki hava ve su sırasıyla neyi temsil eder?**",
["Fosil yakıtların yanması — atmosfer — bulut ve yağmur damlaları",
 "Orman yangınları — toprak — yeraltı suları",
 "Fosil yakıtların yanması — bulut ve yağmur damlaları — atmosfer",
 "Volkan patlamaları — okyanuslar — atmosfer"],
[None,"Kavanozdaki su toprağın altındaki suyu değil, gazların içinde çözündüğü yağmur damlalarını temsil eder.",
 "Hava ile suyun rolleri yer değiştirmiştir; gazlar havaya yayılır, sonra suda çözünür.",
 "Kükürtlü kibrit, kükürt içeren yakıtları temsil eder; okyanus ve atmosferin rolleri de ters verilmiştir."],
"Kibritin kükürtlü başı yanınca kükürt dioksit oluşur; bu, kömür gibi kükürt içeren fosil yakıtların yanmasını temsil eder. Gaz önce kavanozdaki havaya (atmosfer) yayılır, çalkalanınca suda (bulut ve yağmur damlaları) çözünür ve suyu asitleştirir; turnusol kâğıdının kızarması bunu gösterir. C seçeneği hava ile suyun rollerini karıştıran öğrenciyi yakalar.","P06")
# 9
q("olumsuz_kok","bağlam","kolay",
"Bir il çevre müdürlüğü, asit yağmurlarıyla mücadele için dört uygulama başlatıyor. Müdürlükteki stajyer Reyhan, uygulamalardan birinin asit yağmurunu önlemeye değil, oluştuktan sonraki zararını azaltmaya yönelik olduğunu fark ediyor.\n\n**Reyhan'ın fark ettiği uygulama aşağıdakilerden hangisidir?**",
["Asitlenen göllere kireç ekleyerek suyun pH'ını yükseltmek",
 "Termik santral bacalarına kükürt dioksit tutan filtreler taktırmak",
 "Şehir içinde toplu taşımayı yaygınlaştırıp araç sayısını azaltmak",
 "Evlerde kömür yerine daha az kükürt salan yakıtlara geçişi desteklemek"],
[None,"Baca filtreleri asit yağmuruna yol açan gazın havaya karışmasını engeller; önleyici bir uygulamadır.",
 "Araç sayısının azalması egzozdan çıkan azot oksitleri azaltır; asit yağmurunu önlemeye yöneliktir.",
 "Kükürdü az yakıtlar havaya daha az kükürt dioksit verir; sorunun kaynağına yöneliktir."],
"Asit yağmurunu önlemek, ona yol açan kükürt ve azot oksit gazlarının havaya karışmasını azaltmakla olur; B, C ve D bunu sağlar. Göllere kireç eklemek, asit yağmuru düştükten sonra suyun asitliğini gidermeye yarar; gazların oluşmasını ve yağmurun asitli yağmasını engellemez. Bu uygulama sonucu hafifletir ama nedeni ortadan kaldırmaz.")
# 10
GEM["P07"]=("""Two panels side by side. Panel 1: a wide landscape seen from far away: on the left edge, a large industrial area with several tall chimneys emitting grey smoke that drifts to the right with the wind (shown by the bending smoke plume and bending tree tops); on the far right, beyond rolling hills and a long distance, a dark green spruce forest on a mountain slope under grey rain clouds. Panel 2: a close-up of that same mountain spruce forest: many spruce trees have bare, leafless, brownish tops and thinning yellowed needles, some fallen dead trunks lie on the ground, while a few trees are still green. No people, no text, no numbers.""",["1","2"])
q("gorus_degerlendirme","görselli","orta",
"Bir belgeselde, sanayi bölgesinden yüzlerce kilometre uzaktaki bir dağ ormanında ağaçların kurumaya başladığı gösteriliyor. Belgeseli izleyen öğrenciler görüş bildiriyor.\nTuna: \"Orman fabrikalardan çok uzakta olduğu için kurumanın nedeni asit yağmuru olamaz.\"\nSude: \"Bacalardan çıkan gazlar rüzgârla taşınıp uzaktaki ormana asit yağmuru olarak düşmüş olabilir.\"\nBerra: \"Gazların taşınmasını engellemek için fabrikaların gazı arıtması gerekir.\"\n\n**Resimlerdeki durum göz önüne alındığında hangi öğrencilerin görüşü doğrudur?**",
["Sude ve Berra","Yalnız Sude","Tuna ve Berra","Yalnız Tuna"],
[None,"Berra'nın önerisi de doğrudur; gazlar kaynağında arıtılırsa rüzgâr onları uzağa taşıyamaz.",
 "Resimde duman rüzgârla ormana doğru sürüklenmektedir; asit yağmuru kaynağından çok uzaklarda da görülebilir.",
 "Gazlar rüzgârla yüzlerce kilometre taşınabilir; uzaklık asit yağmurunu engellemez."],
"1. resimde fabrika bacalarından çıkan duman rüzgârla sağa, ormanın bulunduğu dağa doğru sürüklenmektedir; 2. resimde ağaçların tepeleri kurumuş, iğne yaprakları sararmıştır. Asit yağmuruna yol açan gazlar rüzgârla yüzlerce kilometre taşınabildiği için Sude haklıdır; Berra'nın önerdiği gibi gazların kaynağında arıtılması da sorunu önler. Tuna, asit yağmurunun yalnız kaynağın yakınında etkili olduğu yanılgısına düşmüştür.","P07")
# 11
q("onculu","öncüllü","orta",
"Selim, asit yağmurlarının oluşumuyla ilgili araştırma yaparken şu notları alıyor:\n\nI. Volkan patlamalarında havaya karışan kükürt dioksit de asit yağmuruna yol açabilir.\nII. Güneş ve rüzgâr santralleri elektrik üretirken asit yağmuruna yol açan gaz yaymaz.\nIII. Asit yağmurlarının temel nedeni, havadaki oksijen miktarının artmasıdır.\n\n**Selim'in notlarından hangileri doğrudur?**",
["I ve II","Yalnız I","I ve III","II ve III"],
[None,"II de doğrudur; güneş ve rüzgâr santrallerinde yakıt yakılmadığı için kükürt ve azot oksit oluşmaz.",
 "III yanlıştır; oksijen asit yağmuruna yol açmaz, neden kükürt ve azot oksit gazlarıdır.",
 "III yanlıştır; ayrıca I'deki doğal kaynağın da asit yağmurunu oluşturabildiği gözden kaçmıştır."],
"Volkanlar havaya kükürt dioksit verdiği için asit yağmurunun doğal bir kaynağıdır; I doğrudur. Güneş ve rüzgâr santrallerinde yakıt yakılmaz, bu yüzden kükürt ve azot oksit gazları oluşmaz; II doğrudur. Asit yağmuruna oksijen değil, fosil yakıtların yanmasıyla oluşan kükürt ve azot oksitleri yol açar; III yanlıştır.")
# 12
def _ikiz():
    def f(ax):
        ax.axis("off"); yil=[2012,2014,2016,2018,2020,2022]
        a=ax.inset_axes([.07,.2,.38,.68]); b=ax.inset_axes([.6,.2,.38,.68])
        a.plot(yil,[120,118,70,52,45,40],"-o",c="#6d4c41",lw=1.6,ms=4); a.set_ylim(0,135); a.set_title("Kükürt dioksit salımı (bin ton)",fontsize=9)
        b.plot(yil,[4.4,4.4,4.8,5.0,5.1,5.2],"-s",c="#1e88e5",lw=1.6,ms=4); b.set_ylim(4,5.6); b.set_title("Yağmur suyunun ortalama pH'ı",fontsize=9)
        for z in (a,b):
            z.set_xticks(yil); z.tick_params(labelsize=8.5); z.axvline(2015,ls=":",c="#c62828"); z.grid(alpha=.3); z.spines[["top","right"]].set_visible(False)
            z.set_xticklabels([str(y) for y in yil],rotation=45)
            z.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        a.text(2015.2,10,"filtre\ntakıldı",fontsize=8.5,color="#c62828")
        ax.text(.5,.0,"Yıl",ha="center",fontsize=9.5,transform=ax.transAxes)
    return (f,(6.2,2.9))
CIZ["P08"]=_ikiz()
q("hipotez_sinama","grafikli","orta",
"Bir sanayi kentindeki termik santrallere 2015 yılında kükürt dioksit tutan baca filtreleri takılıyor. Çevre mühendisi Batu, \"Baca filtreleri kentteki asit yağmurlarını azaltır.\" hipotezini sınamak için kentin yıllara göre verilerini inceliyor.\n\n**Grafikler Batu'nun hipotezi hakkında ne gösterir?**",
["Destekler; filtrelerden sonra salım azalmış ve yağmurun pH'ı yükselerek asitliği azalmıştır.",
 "Desteklemez; filtrelerden sonra yağmurun pH'ı yükselmiş, yani yağmur daha asidik olmuştur.",
 "Desteklemez; salım azalmasına rağmen yağmurun pH'ı hiç değişmemiştir.",
 "Destekler; filtrelerden sonra salım ve pH birlikte azalmıştır."],
[None,"pH değeri yükseldikçe asitlik azalır; pH'ın 4,4'ten 5,2'ye çıkması yağmurun daha az asidik olduğunu gösterir.",
 "Yağmurun pH'ı 2014'te 4,4 iken 2022'de 5,2'ye çıkmıştır; değişmemiş değildir.",
 "Salım azalmıştır ama pH azalmamış, artmıştır; ikinci grafik yanlış okunmuştur."],
"Grafiklerde 2015'te filtreler takıldıktan sonra kükürt dioksit salımı 118 bin tondan 40 bin tona inmiştir. Aynı dönemde yağmurun pH'ı 4,4'ten 5,2'ye yükselmiştir; pH yükseldikçe asitlik azalır. Bu veriler hipotezi destekler. B seçeneği pH değeri ile asitlik arasındaki ters ilişkiyi bilmeyen öğrenciyi yakalar.","P08")
# 13
CIZ["P09"]=tabw(["Bölge","Elektriğin üretildiği santral","Evlerde ısınma","Yağmurun pH'ı"],[["K","Kömür santrali","Kömür sobası","4,3"],["L","Doğalgaz santrali","Doğalgaz","5,1"],["M","Rüzgâr ve güneş santrali","Güneş enerjili ısıtıcı","5,6"],["N","Kömür santrali","Doğalgaz","4,8"]],gen=(6,2.2),gw=[.7,2,1.6,1.2])
q("karsilastirma","tablolu","zor",
"Bir çevre raporunda nüfusları ve araç sayıları birbirine yakın dört bölgenin enerji kaynakları ve yağmur ölçümleri tabloyla karşılaştırılmıştır.\n\n**Tablodaki K ve N bölgelerinin karşılaştırılması hangi etkenin yağmurun asitliğine etkisini gösterir?**",
["Evlerin ısıtılmasında kullanılan yakıtın","Elektriğin üretildiği santral türünün","Bölgelerdeki araç sayısının","Güneş ve rüzgâr enerjisi kullanımının"],
[None,"K ve N'de elektrik aynı tür santralde (kömür) üretilir; bu etken iki bölgede aynıdır.",
 "Araç sayıları tüm bölgelerde birbirine yakındır; K ile N arasındaki farkı açıklamaz.",
 "K ve N'de güneş ya da rüzgâr enerjisi kullanılmaz; bu etken karşılaştırmada yer almaz."],
"K ile N'de elektrik kömür santralinde üretilir; iki bölge arasındaki tek fark evlerin ısıtılmasıdır (K'de kömür, N'de doğalgaz). Bu fark nedeniyle yağmurun pH'ı K'de 4,3, N'de 4,8'dir; kömürle ısınma yağmuru daha asidik yapmıştır. B seçeneği en güçlü çeldiricidir: santral türünün etkisini görmek için K ile L ya da M karşılaştırılmalıdır.","P09")
# 14
q("hata_bulma","bağlam","orta",
"Sekizinci sınıf öğrencisi Nisa, okul gazetesi için asit yağmurlarıyla ilgili bir yazı hazırlıyor:\n(1) Asit yağmurları, fosil yakıtların yanmasıyla oluşan kükürt ve azot oksitlerden kaynaklanır.\n(2) Asit yağmurları göllerdeki balıkların ölmesine yol açabilir.\n(3) Asit yağmurlarının asıl nedeni karbondioksit olduğu için her öğrencinin bir ağaç dikmesi sorunu tamamen çözer.\n(4) Toplu taşıma kullanmak asit yağmurlarının azalmasına katkı sağlar.\n\n**Nisa'nın yazısındaki bilimsel hata hangi cümlededir?**",
["(1)","(2)","(3)","(4)"],
["(1) doğrudur; asit yağmurunun temel nedeni kükürt ve azot oksit gazlarıdır.",
 "(2) doğrudur; asitlenen göllerde pH düşer ve birçok balık türü yaşayamaz.",None,
 "(4) doğrudur; toplu taşıma egzozdan çıkan azot oksitlerini azaltır."],
"Asit yağmurlarının temel nedeni karbondioksit değil, fosil yakıtların yanmasıyla oluşan kükürt dioksit ve azot oksitlerdir. Ağaç dikmek çevre için yararlıdır ama bu gazların havaya karışmasını engellemez; sorunu tek başına çözmez. Gerçek çözüm fosil yakıt kullanımını azaltmak, baca gazını arıtmak ve temiz enerjiye geçmektir.",
sira=True,dogru="(3)")
# 15
CIZ["P10"]=tabw(["","İfade","Duru'nun cevabı"],[["1","Asit yağmurları yalnız fabrikaların yakınında görülür.","Y"],["2","Mermer heykeller asit yağmurlarından etkilenir.","D"],
  ["3","Rüzgâr ve güneş enerjisi kullanımı asit yağmurlarını azaltır.","Y"],["4","Asitlenen göllerde bazı balık türleri yaşayamaz.","D"],["5","Arabaların egzoz gazları asit yağmuruna katkı yapmaz.","D"]],gen=(6,2.7),gw=[.35,4,1.1],wr=[3,50,9])
q("dy_dizisi","görselli","kolay",
"Çevre kulübünün düzenlediği bilgi yarışmasında her doğru cevap 4 puandır; yanlış cevap puan götürmez. Duru'nun beş ifadeye verdiği doğru (D) ve yanlış (Y) cevapları tabloda gösterilmiştir.\n\n**Duru bu yarışmadan kaç puan alır?**",
["8","12","16","20"],
["Yalnız 2 ve 4. cevaplar doğru sayılmış; 1. ifadeye verilen Y cevabının doğru olduğu gözden kaçmıştır.",
 None,
 "5. ifadeye verilen D doğru sanılmıştır; egzoz gazlarındaki azot oksitleri asit yağmuruna katkı yapar.",
 "Tüm cevaplar doğru kabul edilmiştir; 3 ve 5. cevaplar yanlıştır."],
"İfadelerin doğru cevapları sırasıyla Y, D, D, D, Y'dir: gazlar rüzgârla uzaklara taşındığı için 1. ifade yanlış, egzozdaki azot oksitleri asit yağmuruna katkı yaptığı için 5. ifade yanlıştır. Duru 1, 2 ve 4. ifadeleri doğru, 3 ve 5. ifadeleri yanlış cevaplamıştır. Üç doğru cevap 3 × 4 = 12 puan eder.","P10",sira=True,dogru="12")
# 16
CIZ["P11"]=agac(["Asit yağmurlarına kükürt ve azot oksit gazları yol açar.","Asit yağmurları yalnız gazın çıktığı yerde etkilidir.",
 "Asit yağmurlarına oksijen gazı yol açar.","Asit yağmurları ormanlara zarar vermez.","Baca filtreleri asit yağmurlarını azaltır.",
 "Mermer yapılar asit yağmurundan etkilenir.","Toplu taşıma asit yağmurlarını artırır."])
q("tanilayici_agac","görselli","zor",
"Fen öğretmeni İlker Bey, asit yağmurları konusunu tekrar ettirmek için bir tanılayıcı dallanmış ağaç hazırlıyor. Öğrenciler 1. ifadeden başlayıp ifadeyi doğru buldukları zaman D, yanlış buldukları zaman Y okunu izleyecek.\n\n**Bütün ifadeleri doğru değerlendiren öğrenci hangi çıkışa ulaşır?**",
["1","3","4","8"],
["2. ifadeye D diyen 4. ifadeye geçer; ardından 4. ifadeyi de doğru sanan öğrenci 1. çıkışa ulaşır.",
 None,
 "5. ifade doğrudur; baca filtreleri gazların havaya karışmasını azaltır. Buna Y diyen 4. çıkışa ulaşır.",
 "1. ifadeye Y diyen öğrenci alt kola geçer; 3. ve 7. ifadeleri doğru değerlendirse bile 8. çıkışa ulaşır."],
"1. ifade doğrudur; D okuyla 2. ifadeye geçilir. Gazlar rüzgârla uzaklara taşındığı için 2. ifade yanlıştır; Y okuyla 5. ifadeye ulaşılır. Baca filtreleri gaz salımını azalttığı için 5. ifade doğrudur ve D okuyla 3. çıkışa varılır. 4. çıkış, son ifadede hata yapan öğrencinin ulaştığı en güçlü çeldiricidir.","P11",sira=True,dogru="3")
# 17
GEM["P12"]=("""Two panels side by side showing the same small mountain lake surrounded by spruce forest, same viewpoint. Panel 1 (thirty years ago): the water is greenish with water plants and lily pads near the shore; several fish swim visibly under the surface, a frog sits on a lily pad, a heron stands in the shallows. Panel 2 (today): the water has become unnaturally crystal clear and bluish, the bottom stones are clearly visible, there are no water plants, no frog and no heron; three dead fish float belly-up near the shore; far away on the horizon, thin grey smoke rises from distant factory chimneys. No text, no numbers, no people.""",["30 yıl önce","Bugün"])
q("neden_sonuc","görselli","orta",
"Bir doğa fotoğrafçısı, aynı dağ gölünü otuz yıl arayla fotoğraflamıştır. Göle hiçbir atık su karışmadığı hâlde gölde yaşamın büyük ölçüde azaldığı görülmektedir.\n\n**Fotoğraflardaki değişimin en olası nedeni aşağıdakilerden hangisidir?**",
["Uzaktaki bacalardan çıkan gazların oluşturduğu asit yağmurları göl suyunun pH'ını düşürmüştür.",
 "Göl suyu çok berraklaştığı için güneş ışığı canlıları yakmıştır.",
 "Göldeki su bitkileri çoğaldığı için balıklar oksijensiz kalmıştır.",
 "Gölün pH'ı yükselerek su bazik olmuş ve canlılar ölmüştür."],
[None,"Berraklık nedendir değil sonuçtur; asitlenen göllerde su bitkileri ve küçük canlılar azaldığı için su berraklaşır.",
 "Fotoğrafta su bitkileri çoğalmamış, tamamen yok olmuştur.",
 "Asit yağmurları gölün pH'ını yükseltmez, düşürür; su asidik olur."],
"Göle atık su karışmamasına rağmen balıklar ölmüş, su bitkileri ve kurbağalar kaybolmuştur; uzakta ise fabrika bacaları görülmektedir. Bacalardan çıkan gazlar rüzgârla taşınıp asit yağmuru olarak göle düşer ve suyun pH'ını düşürür; birçok canlı asidik suda yaşayamaz. Suyun berraklaşması da asitlenen göllerde canlıların azalmasının bir sonucudur; B seçeneği bu sonucu neden sanmıştır.","P12")
# 18
CIZ["P13"]=tabw(["Canlı","Yaşayabildiği en düşük pH"],[["Salyangoz","6,0"],["Alabalık","5,0"],["Levrek","4,5"],["Kurbağa","4,0"]],gen=(4.4,2.2),gw=[1.2,1.8])
q("veri_yorumlama","tablolu","orta",
"Bir göl araştırma istasyonunda çalışan Kemal Bey, gölde yaşayan bazı canlıların hangi pH değerine kadar yaşayabildiğini tabloya yazıyor. Asit yağmurları nedeniyle gölün pH'ı birkaç yılda 6,5'ten 4,8'e düşmüştür.\n\n**Tabloya göre pH'taki bu düşüş sonucunda gölde yaşayamaz hâle gelen canlılar hangileridir?**",
["Salyangoz ve alabalık","Yalnız salyangoz","Levrek ve kurbağa","Salyangoz, alabalık ve levrek"],
[None,"Alabalık en az pH 5,0'da yaşayabilir; göl 4,8'e indiği için alabalık da yaşayamaz.",
 "Levrek (4,5) ve kurbağa (4,0) pH 4,8'de hâlâ yaşayabilir; tablo ters okunmuştur.",
 "Levreğin yaşayabildiği en düşük pH 4,5'tir; 4,8 bu değerin üstünde olduğu için levrek yaşar."],
"Bir canlı, gölün pH'ı onun yaşayabildiği en düşük değerin altına inerse yaşayamaz. Gölün pH'ı 4,8'dir; bu değer salyangozun (6,0) ve alabalığın (5,0) sınırının altında, levreğin (4,5) ve kurbağanın (4,0) sınırının üstündedir. Bu nedenle salyangoz ve alabalık yaşayamaz. D seçeneği 4,8 ile 4,5'i karşılaştırırken hata yapan öğrenciyi yakalar.","P13")
# 19
q("deney_tasarimi","uzun şıklı","zor",
"Ceren, \"Asitli yağmur suyu bitkilerin büyümesini yavaşlatır.\" hipotezini sınamak istiyor. Elinde özdeş fasulye fideleri, saksılar, aynı topraktan, saf su ve sirkeyle hazırlanmış pH'ı 4 olan su vardır.\n\n**Ceren'in hipotezini sınamak için kuracağı en uygun deney aşağıdakilerden hangisidir?**",
["Özdeş iki fideyi aynı toprakla aynı ortama koyup birini saf suyla, ötekini eşit miktarda pH 4 suyla sular ve boylarını üç hafta ölçer.",
 "Bir fideyi saf suyla sulayıp güneşte, ötekini pH 4 suyla sulayıp gölgede tutar ve boylarını üç hafta ölçer.",
 "İki fideyi de pH 4 suyla sular; birine az, ötekine çok su verir ve boylarını üç hafta ölçer.",
 "Tek bir fideyi üç hafta pH 4 suyla sular ve boyunun ne kadar uzadığını not eder."],
[None,"Hem suyun pH'ı hem ışık değişmiştir; büyüme farkı hangisinden kaynaklandı anlaşılamaz.",
 "Bu deneyde değiştirilen suyun miktarıdır; pH'ın etkisi sınanmaz.",
 "Karşılaştırma yapılacak, saf suyla sulanan bir fide yoktur; büyümenin yavaşlayıp yavaşlamadığı anlaşılamaz."],
"Hipotezde bağımsız değişken sulama suyunun pH'ı, bağımlı değişken fidenin büyümesidir. Doğru deneyde yalnız suyun pH'ı değiştirilmeli; fide, toprak, ışık, su miktarı gibi diğer değişkenler aynı tutulmalıdır. A seçeneği bu koşulları sağlar ve saf suyla sulanan fide karşılaştırma (kontrol) grubunu oluşturur. B seçeneğinde iki değişken birlikte değiştiği için sonuç yorumlanamaz.")
# 20
def _harita():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Rectangle((0,0),10,6,fc="#f1f8e9",ec="#558b2f",lw=1.2))
        fx,fy=3.0,2.6
        ax.add_patch(Rectangle((fx-.3,fy-.3),.6,.45,fc="#8d6e63",ec="#3e2723")); ax.add_patch(Rectangle((fx+.05,fy+.15),.15,.6,fc="#6d4c41",ec="#3e2723"))
        for k in range(5): ax.add_patch(Circle((fx+.3+.35*k,fy+.95+.08*k),.18+.04*k,fc="#9e9e9e",ec="none",alpha=.6))
        ax.text(fx,fy-.55,"Santral",ha="center",va="top",fontsize=9,weight="bold")
        for y in (5.3,4.6): ax.annotate("",(8.9,y),(6.9,y),arrowprops=dict(arrowstyle="-|>",lw=1.8,color="#1e88e5"))
        ax.text(7.9,5.55,"rüzgâr yönü",ha="center",fontsize=9,color="#1e88e5")
        for et,(x,y),u in (("A",(1.1,2.6),"30 km"),("B",(4.4,2.2),"40 km"),("C",(8.8,2.2),"300 km"),("D",(3.0,5.1),"50 km")):
            ax.add_patch(Circle((x,y),.28,fc="#ffe082",ec="#555")); ax.text(x,y,et,ha="center",va="center",fontsize=10,weight="bold")
            ax.text(x,y-.38,u,ha="center",va="top",fontsize=8.5)
        ax.text(.15,.15,"Ölçek yok; km değerleri santrale uzaklıktır.",fontsize=8.5)
        cx,cy=6.3,.55; ax.annotate("",(cx,cy+.6),(cx,cy-.1),arrowprops=dict(arrowstyle="-|>",lw=1.2)); ax.text(cx,cy+.65,"Kuzey",ha="center",va="bottom",fontsize=8.5)
        ax.text(cx-.25,cy-.1,"Batı",ha="right",va="center",fontsize=8.5); ax.text(cx+.25,cy-.1,"Doğu",ha="left",va="center",fontsize=8.5)
    return (f,(5.6,3.5))
CIZ["P14"]=_harita()
q("varsayim","görselli","zor",
"Bir bölgede kömürle çalışan bir santral ve dört yerleşim yeri vardır. Bölgede rüzgâr yıl boyunca çoğunlukla haritada gösterilen yönde eser ve şu anda asit yağmurlarından en çok B ve C yerleşimleri etkilenmektedir.\n\n**Rüzgâr yıl boyunca ters yönde esseydi, şu an asit yağmurundan pek etkilenmeyen hangi yerleşim en çok etkilenmeye başlardı?**",
["A","B","C","D"],
[None,"B şu anda zaten etkilenen bir yerleşimdir; rüzgâr ters dönünce gazlar B'den uzaklaşır.",
 "C de şu anda etkilenen yerleşimlerdendir; rüzgâr ters dönerse gazlar C'ye ulaşmaz.",
 "D santralin kuzeyindedir; rüzgâr doğu-batı doğrultusunda estiği için D iki durumda da yolun dışında kalır."],
"Haritada rüzgâr batıdan doğuya eser; bu yüzden santralden çıkan gazlar doğudaki B ve C'ye taşınır, batıdaki A ile kuzeydeki D pek etkilenmez. Rüzgâr ters yönde, doğudan batıya eserse gazlar santralin batısındaki A'ya taşınır. D ise rüzgâr doğrultusunun dışında kaldığı için iki durumda da en az etkilenen yerleşimdir.","P14",sira=True,dogru="A")
# 21
q("model_benzetme","bağlam","orta",
"Biyoloji öğretmeni Ebru Hanım, asit yağmurlarının bitkilere etkisini göstermek için okul bahçesindeki iki özdeş fesleğen fidesinden birini musluk suyuyla, ötekini suya biraz sirke eklenerek hazırlanan pH'ı 4 olan suyla sulatıyor.\n\n**Bu modelde sirkeli suyun neyi temsil ettiği ve modelin bir sınırlılığı hangi seçenekte doğru verilmiştir?**",
["Asit yağmurunu temsil eder; gerçek asit yağmurundaki asitler kükürt ve azot oksitlerden oluşur, sirkedeki asit farklıdır.",
 "Asit yağmurunu temsil eder; model asidin bitkiye zarar vermediğini kesin olarak kanıtlar.",
 "Temiz yağmuru temsil eder; musluk suyu ise asit yağmurunu temsil eder.",
 "Göl suyunu temsil eder; modelde bitkilerin kullanılması deneyi geçersiz kılar."],
[None,"Model bir sonucu kanıtlamaz, yalnız gözlem sağlar; ayrıca zarar olmadığını öne süren bir yargı modelin amacıyla çelişir.",
 "Roller ters verilmiştir; asitliği artırılan su asit yağmurunu, musluk suyu karşılaştırma için kullanılan normal suyu temsil eder.",
 "Fideler toprağa düşen yağmurla sulanmaktadır; sirkeli su göl suyunu değil yağmuru temsil eder."],
"Modelde pH'ı düşürülmüş sirkeli su asit yağmurunu, musluk suyuyla sulanan fide ise karşılaştırma grubunu temsil eder. Her model gibi bu modelin de sınırlılıkları vardır: gerçek asit yağmurundaki sülfürik ve nitrik asitler sirkedeki asitten farklıdır ve yağmur uzun süre boyunca düşer. B seçeneği modelin verebileceğinden fazlasını, üstelik yanlış bir sonucu öne sürmektedir.")
# 22
GEM["P15"]=("""Four panels side by side, each showing a different everyday action, simple bright scenes, same scale. Panel 1: a girl riding a bicycle with a school backpack along a bicycle lane. Panel 2: a man installing solar panels on the sloped roof of a house. Panel 3: a woman feeding lumps of black coal into an old cast-iron home stove; thick black smoke pours out of the house chimney visible through the window. Panel 4: a boy switching off the lights and unplugging a computer in an empty room before leaving. No text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Bir çevre derneği, \"Asit yağmurunu birlikte azaltalım\" adlı afişi için dört resim hazırlıyor. Derneğin başkanı Toprak Bey, resimlerden birinin afişin amacına uymadığını söylüyor.\n\n**Toprak Bey'in afişe uygun bulmadığı resim hangisidir?**",
["1","2","3","4"],
["Bisiklet kullanmak egzoz gazlarını azaltır; asit yağmurunu azaltan bir davranıştır.",
 "Güneş panelleri yakıt yakmadan elektrik üretir; asit yağmuruna yol açan gaz salımını azaltır.",
 None,
 "Elektrik tasarrufu, santrallerde yakılan yakıt miktarını azaltır; afişin amacına uygundur."],
"1. resimde bisiklet kullanımı, 2. resimde güneş paneli kurulumu, 4. resimde elektrik tasarrufu gösterilmektedir; bunların hepsi fosil yakıt kullanımını ve gaz salımını azaltır. 3. resimde sobada kömür yakılmakta ve bacadan yoğun duman çıkmaktadır. Kömürün yanmasıyla kükürt dioksit oluşur; bu davranış asit yağmurunu azaltmaz, artırır.","P15",sira=True,dogru="3")
# 23
CIZ["P16"]=tabw(["Proje","Yıllık kükürt dioksit azalması (ton)","Maliyet (milyon TL)"],[["1. Termik santrale baca filtresi","900","40"],["2. Belediye otobüslerinin elektrikliye dönüşümü","60","35"],["3. Evlerde kömürden doğalgaza geçiş","400","25"],["4. Şehir içi bisiklet yolları","20","10"]],gen=(6,2.4),gw=[2.6,1.6,1.1])
q("karar_tercih","tablolu","zor",
"Bir valilik, asit yağmurlarını azaltmak için toplam 50 milyon TL'lik bir bütçe ayırıyor. Bütçe aşılmamak koşuluyla kükürt dioksit salımını en çok azaltacak projeler seçilecek. Projelerin bilgileri tabloda verilmiştir.\n\n**Valiliğin seçmesi gereken projeler hangileridir?**",
["1 ve 4","Yalnız 1","3 ve 4","1 ve 3"],
[None,"Yalnız 1. proje 40 milyon TL harcar ve 900 ton azaltır; kalan 10 milyonla 4. proje de yapılırsa azalma 920 tona çıkar.",
 "3 ve 4 bütçeye uyar (35 milyon) ama toplam azalma yalnız 420 tondur.",
 "1 ve 3 en çok azaltan iki projedir ama toplam maliyetleri 65 milyon TL'dir; bütçe aşılır."],
"Bütçe 50 milyon TL'dir. 1. proje tek başına 40 milyon TL ile 900 ton azaltma sağlar; kalan 10 milyon TL yalnız 4. projeye yeter ve toplam azalma 920 tona çıkar. 1 ile 3 birlikte daha fazla azaltır ama 65 milyon TL tutar, bütçeyi aşar. 3 ve 4 bütçeye uysa da azalma 420 tonda kalır.","P16")
# 24
q("gorus_degerlendirme","bağlam","orta",
"Elektrikli araçlarla ilgili bir sınıf tartışmasında öğrenciler şu görüşleri bildiriyor:\nAsya: \"Elektrikli araçların egzozu olmadığı için şehir içinde azot oksit salımını azaltır.\"\nBulut: \"Araçların şarj edildiği elektrik kömür santralinde üretiliyorsa santralde yine kükürt dioksit oluşur.\"\nCan: \"Elektrikli araçlar, elektrik nasıl üretilirse üretilsin asit yağmurunu tamamen bitirir.\"\n\n**Hangi öğrencilerin görüşü doğrudur?**",
["Asya ve Bulut","Yalnız Asya","Bulut ve Can","Asya ve Can"],
[None,"Bulut'un görüşü de doğrudur; elektriğin kaynağı kömürse gaz salımı egzozdan santral bacasına kaymış olur.",
 "Can'ın görüşü yanlıştır; elektriğin üretildiği yere bakılmadan bir aracın sorunu tamamen çözeceği söylenemez.",
 "Can'ın görüşü elektriğin kaynağını gözden kaçırır; kömürle üretilen elektrik kükürt dioksit salımına yol açar."],
"Elektrikli araçlar egzoz gazı çıkarmadığı için şehirlerde azot oksit salımını azaltır; Asya haklıdır. Ancak araçlar elektrikle şarj edilir ve bu elektrik kömür santralinde üretiliyorsa santralde kükürt dioksit oluşmaya devam eder; Bulut da haklıdır. Elektrikli araçların yararının büyümesi için elektriğin güneş, rüzgâr gibi temiz kaynaklardan üretilmesi gerekir; Can'ın \"her koşulda tamamen bitirir\" yargısı yanlıştır.")
# 25
CIZ["P17"]=cizgiG(list(range(1,13)),[[4.5,4.6,4.8,5.1,5.3,5.4,5.4,5.4,5.3,5.0,4.7,4.5]],["Yağmurun ortalama pH'ı"],"Ay (1: Ocak ... 12: Aralık)","pH",ylim=(4,5.8),gen=(5.4,3.0),stil=("-o",))
q("neden_sonuc","grafikli","zor",
"Evlerin çoğunun kömür sobasıyla ısıtıldığı bir kentte, bir yıl boyunca her ay yağmur suyunun ortalama pH'ı ölçülüyor. Kentte sanayi tesisi yoktur ve araç sayısı yıl boyunca değişmemektedir.\n\n**Grafikteki değişimin en olası nedeni aşağıdakilerden hangisidir?**",
["Kış aylarında kömürle ısınma arttığı için havaya daha çok kükürt dioksit karışır ve yağmur daha asidik olur.",
 "Yaz aylarında havalar ısındığı için yağmur suyu daha asidik olur.",
 "Kış aylarında yağış miktarı arttığı için yağmurun pH'ı yükselir.",
 "Yaz aylarında araç trafiği arttığı için yağmurun pH'ı düşer."],
[None,"Grafikte yaz aylarında pH en yüksektir (5,4); yaz yağmurları daha az asidiktir.",
 "Kış aylarında pH yükselmemiş, düşmüştür (Ocak ve Aralık'ta 4,5).",
 "Araç sayısının yıl boyunca değişmediği verilmiştir; ayrıca yaz aylarında pH düşmemiş, yükselmiştir."],
"Grafikte yağmurun pH'ı kış aylarında (Aralık-Ocak) 4,5'e kadar düşerken yaz aylarında 5,4'e çıkmaktadır; yani kışın yağmur daha asidiktir. Kentte sanayi yoktur ve araç sayısı değişmemektedir; mevsime göre değişen etken evlerde kömür yakılmasıdır. Kömürün yanmasıyla oluşan kükürt dioksit kışın artar ve yağmuru asitleştirir. B seçeneği pH ile asitlik arasındaki ilişkiyi ters bilen öğrenciyi yakalar.","P17")
# 26
GEM["P18"]=("""Three panels side by side showing three identical clay pots with the same soil on the same sunny windowsill, each holding one bean plant that was planted on the same day, front view, same scale; behind each pot stands a small watering can. Panel 1: a tall healthy bean plant with many large dark-green leaves. Panel 2: a slightly shorter plant with green leaves, a few leaf edges slightly yellow. Panel 3: a clearly short, stunted plant with few small leaves that are yellowed with brown spots and curled edges. No text, no numbers, no labels on pots.""",["pH 7 su","pH 5 su","pH 3 su"])
q("deney_yorumlama","görselli","orta",
"Yağmur suyunun asitliğinin bitkilere etkisini araştıran Damla, üç özdeş fasulye fidesini üç hafta boyunca farklı pH'taki eşit miktar suyla suluyor. Fidelerin üç hafta sonraki görünümünü fotoğraflıyor.\n\n**Fotoğraflara dayanarak Damla'nın varabileceği en uygun sonuç aşağıdakilerden hangisidir?**",
["Sulama suyunun asitliği arttıkça fasulye fidesinin büyümesi yavaşlar ve yaprakları zarar görür.",
 "Sulama suyunun pH'ı arttıkça fasulye fidesi daha yavaş büyür.",
 "Asitli su yalnız fasulyenin yapraklarının rengini değiştirir, boyunu etkilemez.",
 "Asitli suyla sulanan bütün bitki türleri üç hafta içinde kurur."],
[None,"İlişki ters kurulmuştur; pH 7 ile sulanan fide en uzun ve en sağlıklı olandır.",
 "pH 3 ile sulanan fide hem sararmış hem de belirgin biçimde kısa kalmıştır; boy da etkilenmiştir.",
 "Deneyde yalnız fasulye kullanılmıştır ve hiçbir fide kurumamıştır; bu genelleme verilerle desteklenmez."],
"Fotoğraflarda pH 7 suyla sulanan fide uzun ve yeşil, pH 5 suyla sulanan biraz kısa, pH 3 suyla sulanan ise cılız kalmış ve yaprakları sararıp lekelenmiştir. pH küçüldükçe, yani asitlik arttıkça büyüme yavaşlamış ve yapraklar zarar görmüştür. D seçeneği tek bir türle yapılan deneyden bütün bitkilere ve deneyde görülmeyen bir sonuca (kuruma) genelleme yapar.","P18")
# 27
CIZ["P19"]=tabw(["Sulama suyunun pH'ı","7","6","5","4","3"],[["Çimlenen tohum (20 tohumda)","19","18","15","9","3"]],gen=(6,1.2),gw=[2.4,.7,.7,.7,.7,.7])
q("hipotez_sinama","tablolu","zor",
"Ziraat fakültesi öğrencisi Oya, \"Asitli suyla sulanan buğday tohumları hiç çimlenmez.\" hipotezini sınıyor. Her biri 20 tohumluk beş grubu farklı pH'taki sularla sulayıp bir hafta sonra çimlenen tohumları sayıyor.\n\n**Tablodaki sonuçlar Oya'nın hipotezi hakkında ne gösterir?**",
["Desteklemez; asitlik arttıkça çimlenme azalmış ama en asidik suda bile bazı tohumlar çimlenmiştir.",
 "Destekler; pH 3 ile sulanan grupta çimlenen tohum sayısı en azdır.",
 "Desteklemez; çimlenen tohum sayısı sulama suyunun pH'ından etkilenmemiştir.",
 "Destekler; pH azaldıkça çimlenen tohum sayısı düzenli olarak artmıştır."],
[None,"En az çimlenmenin pH 3'te olması hipotezi doğrulamaz; hipotez \"hiç çimlenmez\" der, oysa 3 tohum çimlenmiştir.",
 "Çimlenen tohum sayısı pH 7'de 19'dan pH 3'te 3'e düşmüştür; pH'tan açıkça etkilenmiştir.",
 "pH azaldıkça çimlenen tohum sayısı artmamış, azalmıştır."],
"Tabloda pH 7'de 19 tohum çimlenmişken pH 3'te yalnız 3 tohum çimlenmiştir; asitlik arttıkça çimlenme belirgin biçimde azalmıştır. Ancak Oya'nın hipotezi \"hiç çimlenmez\" demektedir ve en asidik suda bile 3 tohum çimlendiği için hipotez desteklenmez. Veriler daha dikkatli kurulmuş bir hipotezi, \"Asitlik arttıkça çimlenen tohum sayısı azalır.\" yargısını destekler.","P19")
# 28
CIZ["P20"]=kartlar([("K","Temizlenmiş gaz bacadan havaya verilir."),("L","Kükürt dioksit kireç taşıyla tepkimeye girerek katı bir maddeye dönüşür."),
                     ("M","Kömürün yanmasıyla oluşan baca gazı arıtma kulesine girer."),("N","Kulede gazın üzerine kireç taşı tozu karıştırılmış su püskürtülür.")],sut=2,gen=(6.2,2.6),w=27,renk="#ede7f6",
                    baslik="Baca gazı arıtma sistemi")
q("surec_siralama","görselli","orta",
"Bir termik santrali gezen öğrencilere mühendis Tülin Hanım, bacadan çıkmadan önce gazdaki kükürt dioksidin nasıl tutulduğunu kartlarla anlatıyor. Kartlar karışık sırayla verilmiştir.\n\n**Baca gazı arıtma sisteminin çalışma sırası aşağıdakilerden hangisidir?**",
["M, N, L, K","N, M, L, K","M, L, N, K","M, N, K, L"],
[None,"Kireç taşlı su, gaz kuleye girdikten sonra püskürtülür; süreç gazın kuleye girmesiyle başlar.",
 "Kükürt dioksidin kireç taşıyla tepkimeye girebilmesi için önce kireç taşlı suyun püskürtülmesi gerekir.",
 "Gaz, kükürt dioksit tutulmadan bacadan çıkarsa arıtma işe yaramaz; temiz gaz en son çıkar."],
"Önce kömürün yanmasıyla oluşan baca gazı arıtma kulesine girer (M). Kulede gazın üzerine kireç taşı tozu karışık su püskürtülür (N); gazdaki kükürt dioksit kireç taşıyla tepkimeye girip katı bir maddeye dönüşür (L). Kükürt dioksidi tutulmuş temiz gaz en son bacadan havaya verilir (K); D seçeneği arıtma tamamlanmadan gazın dışarı çıktığını varsayar.","P20")
# 29
GEM["P21"]=("""Two panels side by side showing two cities of similar size at the same time of day in winter, wide street-level views. Panel 1: a busy street jammed with many private cars, visible grey exhaust from tailpipes; behind the buildings, a coal-fired power plant with tall chimneys releasing thick grey smoke; many houses have small chimneys releasing dark smoke. Panel 2: a calm street with a modern tram, people on bicycles and pedestrians, only a few cars; houses with solar panels on the roofs; wind turbines on the hills behind the city; no smoke from any chimney. No text, no numbers, no logos.""",["1. şehir","2. şehir"])
q("karsilastirma","görselli","kolay",
"Bir çevre dergisi, nüfusları birbirine yakın iki şehrin kış aylarındaki görünümünü yan yana yayımlıyor. Okuyuculara iki şehrin yağmur ölçümleriyle ilgili bir soru soruluyor.\n\n**Resimlere göre hangi şehirde yağmur suyunun pH'ının daha düşük olması beklenir ve neden?**",
["1. şehirde; kömür santrali, sobalar ve çok sayıdaki araç havaya kükürt ve azot oksitleri verir.",
 "2. şehirde; rüzgâr türbinleri havadaki gazları şehrin üzerine toplar.",
 "1. şehirde; araç sayısı fazla olduğu için havadaki oksijen miktarı artar.",
 "2. şehirde; güneş panelleri yağmur suyunu ısıtarak asitleştirir."],
[None,"Rüzgâr türbinleri havayı kirletmez ve gazları toplamaz; yakıt yakmadan elektrik üretir.",
 "Şehir doğru seçilmiştir ama gerekçe yanlıştır; asitliğe oksijen değil, kükürt ve azot oksit gazları yol açar.",
 "Güneş panelleri yağmuru asitleştirmez; yakıt yakmadan elektrik ürettikleri için gaz salımını azaltır."],
"1. şehirde kömür santrali, kömür yakılan evler ve yoğun araç trafiği vardır; bunlar havaya kükürt dioksit ve azot oksitleri verir. Bu gazlar yağmuru asitleştirdiği için 1. şehirde yağmurun pH'ının daha düşük olması beklenir. 2. şehirde tramvay, bisiklet, güneş paneli ve rüzgâr türbinleri kullanıldığı için gaz salımı azdır; C seçeneği doğru şehri seçse de yanlış gaza dayanır.","P21")
# 30
q("onculu","öncüllü","orta",
"Asit yağmurlarının sonuçlarını araştıran Arda, bir sunum için şu maddeleri yazıyor:\n\nI. Toprak asitlenince bitkilerin ihtiyaç duyduğu bazı mineraller yağmurla yıkanıp uzaklaşır.\nII. Metal köprü, demir korkuluk ve araçlarda paslanma ve aşınma hızlanır.\nIII. Asit yağmuru altında yürüyen biri, yağmur damlaları cildine değer değmez ağır yanıklar yaşar.\n\n**Arda'nın maddelerinden hangileri asit yağmurlarının sonuçlarını doğru yansıtır?**",
["Yalnız I","I ve II","I ve III","II ve III"],
["II de doğrudur; asitli yağmur metallerle tepkimeye girerek paslanma ve aşınmayı hızlandırır.",None,
 "III abartılı bir yargıdır; asit yağmurlarının pH'ı genellikle 4-5 arasındadır ve cilde değince yanık oluşturmaz.",
 "III yanlıştır; asit yağmurunun zararı canlılarda ve yapılarda uzun sürede ortaya çıkar."],
"Asit yağmurları toprağın pH'ını düşürür; bitkilerin ihtiyaç duyduğu bazı mineraller çözünüp yağmurla yıkanır, bitkiler zayıflar (I). Asitli su metallerle tepkimeye girerek köprü, korkuluk ve araçlardaki aşınmayı hızlandırır (II). Asit yağmurlarının asitliği, laboratuvardaki kuvvetli asitler kadar yüksek değildir; damlaların cildi hemen yaktığı düşüncesi yanlıştır (III).",None,sira=True,dogru="I ve II")
# 31
q("varsayim","bağlam","kolay",
"Bir ülke, kömür ve petrolle çalışan bütün elektrik santrallerini kapatıp elektriğin tamamını rüzgâr, güneş ve su santrallerinden üretmeye karar veriyor.\n\n**Bu karar uygulansaydı ülkedeki asit yağmurlarıyla ilgili ne olması beklenirdi?**",
["Santrallerden çıkan kükürt ve azot oksitleri azalacağı için asit yağmurları azalırdı.",
 "Rüzgâr türbinleri bulutları dağıtacağı için hiç yağmur yağmazdı.",
 "Su santrallerindeki barajlar suyun asitliğini artıracağı için asit yağmurları çoğalırdı.",
 "Santrallerin türü asit yağmurlarını etkilemediği için hiçbir değişiklik olmazdı."],
[None,"Rüzgâr türbinleri yağışı engellemez; yalnız rüzgârın hareket enerjisinden elektrik üretir.",
 "Barajlar yağmur suyunu asitleştirmez; su santralleri yakıt yakmadığı için gaz salımına yol açmaz.",
 "Kömür ve petrol santralleri asit yağmuruna yol açan gazların en büyük kaynaklarındandır; bu santrallerin kapanması büyük fark yaratır."],
"Asit yağmurlarına yol açan kükürt dioksit ve azot oksitler büyük ölçüde fosil yakıtların yakıldığı santrallerden çıkar. Rüzgâr, güneş ve su santrallerinde yakıt yakılmadığı için bu gazlar oluşmaz. Bu nedenle santrallerin değiştirilmesi asit yağmurlarını azaltırdı; araçlar ve evlerde ısınma gibi diğer kaynaklar olduğu için tamamen bitirmesi beklenmez.")
# 32
q("olumsuz_kok","bağlam","kolay",
"Çevre sorunları ünitesinin sonunda Eren, asit yağmurlarının sonuçlarını bir listede topluyor. Öğretmeni listedeki maddelerden birinin asit yağmuruyla değil, başka bir çevre sorunuyla ilgili olduğunu söylüyor.\n\n**Eren'in listesine yanlışlıkla yazdığı madde aşağıdakilerden hangisidir?**",
["Ozon tabakasının incelmesi","Göllerdeki balıkların ölmesi","Mermer heykellerin aşınması","Orman ağaçlarının kuruması"],
[None,"Asitlenen göllerde pH düşer ve birçok balık türü yaşayamaz; bu asit yağmurunun bir sonucudur.",
 "Asitli yağmur mermerle tepkimeye girerek heykelleri aşındırır.",
 "Asit yağmurları ağaçların yapraklarına ve köklerine zarar verir, toprağı asitleştirir."],
"Göllerdeki balık ölümleri, mermer yapıların aşınması ve ormanların zarar görmesi asit yağmurlarının sonuçlarıdır. Ozon tabakasının incelmesi ise bazı soğutucu ve sprey gazlarının üst atmosferdeki ozonu bozmasıyla ilgilidir; asit yağmurundan kaynaklanmaz. İki sorun da hava kirliliğiyle ilgili olduğu için sıkça karıştırılır.")
# 33
CIZ["P22"]=kartlar([("1","Asit yağmurlarına fosil yakıtların yanmasıyla oluşan gazlar yol açar."),("2","Asitli yağmur mermer ve kireç taşından yapılmış eserleri aşındırır."),
                     ("3","Asit yağmuruna yol açan gazlar yalnız fabrikanın hemen yanında yağışa karışır."),("4","Toplu taşıma kullanmak bu gazların azalmasına katkı sağlar.")],sut=2,gen=(6.2,2.6),w=27,renk="#fff3e0",
                    baslik="Afiş: Asit yağmurunu tanıyalım")
q("hata_bulma","görselli","orta",
"Ayten Hanım'ın sınıfındaki bir grup, okul koridoruna asmak için asit yağmurlarıyla ilgili dört kartlık bir afiş hazırlıyor. Öğretmen afişi asmadan önce bir kartın düzeltilmesini istiyor.\n\n**Düzeltilmesi gereken kart hangisidir ve nasıl düzeltilmelidir?**",
["3; gazlar rüzgârla yüzlerce kilometre taşınıp uzak bölgelerde de yağışa karışır.",
 "1; asit yağmurlarına yalnız volkan patlamalarından çıkan gazlar yol açar.",
 "2; asitli yağmur yalnız metal yapıları aşındırır, taş eserlere zarar vermez.",
 "4; toplu taşıma asit yağmurlarını etkilemez, yalnız trafiği azaltır."],
[None,"1. kart doğrudur; önerilen düzeltme ise doğru bir bilgiyi yanlışla değiştirir.",
 "2. kart doğrudur; mermer ve kireç taşı asitle tepkimeye girerek aşınır.",
 "4. kart doğrudur; toplu taşıma, kişi başına düşen egzoz gazını azaltır."],
"1, 2 ve 4. kartlardaki bilgiler doğrudur. 3. karttaki bilgi yanlıştır: asit yağmuruna yol açan kükürt ve azot oksitleri rüzgârla yüzlerce kilometre taşınabilir, bu yüzden asit yağmuru kaynağından uzak bölgelerde ve başka ülkelerde de görülür. Diğer seçenekler doğru kartları yanlış bilgilerle değiştirmeyi önermektedir.","P22")
# 34
CIZ["P23"]=_istasyon(["1. istasyon\n(X, santral yanı)","2. istasyon\n(X, 150 km doğu)","3. istasyon\n(Y, 400 km doğu)","4. istasyon\n(X, 200 km batı)"],[5.0,4.6,4.5,5.5],"Yağmur suyunun ortalama pH'ı",gen=(6.0,3.1),renk="#9fa8da")
q("gorus_degerlendirme","görselli","zor",
"X ülkesindeki büyük bir kömür santralinin çevresinde ve komşu Y ülkesinde dört istasyonda yağmur ölçülüyor. Bölgede rüzgâr yıl boyunca batıdan doğuya esmektedir ve Y ülkesinde hiç kömür santrali yoktur.\nAlp: \"Y ülkesindeki asit yağmurunun kaynağı X ülkesindeki santral olabilir.\"\nMira: \"Santralden uzaklaştıkça yağmur her yönde daha az asidik olur.\"\nCemre: \"Asit yağmuru sınır tanımadığı için önlemler ülkelerin birlikte çalışmasını gerektirir.\"\n\n**Grafikteki ölçümler dikkate alındığında hangi öğrencilerin görüşü doğrudur?**",
["Alp ve Cemre","Yalnız Alp","Alp ve Mira","Mira ve Cemre"],
[None,"Cemre'nin görüşü de doğrudur; gazlar başka ülkelere taşındığı için tek ülkenin önlemi yetmez.",
 "Mira'nın görüşü grafikle çelişir: doğudaki 2 ve 3. istasyonlar santralden uzak olduğu hâlde santral yanındakinden daha asidiktir.",
 "Mira'nın görüşü yanlıştır; uzaklıkla birlikte rüzgâr yönü de önemlidir."],
"Grafikte rüzgârın estiği doğu yönündeki 2. ve 3. istasyonlarda pH 4,6 ve 4,5'tir; santralden uzak olsalar da santral yanındaki 1. istasyondan (5,0) daha asidiktir. Batıdaki 4. istasyonda ise pH 5,5'tir. Bu nedenle Y ülkesindeki asit yağmurunun kaynağı X'teki santral olabilir (Alp) ve sorun ülkelerin ortak çalışmasını gerektirir (Cemre). Mira, rüzgâr yönünü hesaba katmadan yalnız uzaklığa bakmıştır.","P23")
# 35
def _trafik():
    def f(ax):
        ax.axis("off"); s=[0,3,6,9,12,15,18,21]
        a=ax.inset_axes([.08,.2,.38,.68]); b=ax.inset_axes([.6,.2,.38,.68])
        a.bar(s,[.5,.2,2.5,4.5,2.8,3.0,5.0,1.8],width=2,color="#ffcc80",ec="k"); a.set_title("Bir saatte geçen araç (bin)",fontsize=9); a.set_ylim(0,5.8)
        b.plot(s,[20,15,45,80,50,55,90,40],"-o",c="#6a1b9a",lw=1.6,ms=4); b.set_title("Havadaki azot dioksit (birim)",fontsize=9); b.set_ylim(0,100)
        for z in (a,b):
            z.set_xticks(s); z.tick_params(labelsize=8.5); z.grid(alpha=.3,axis="y"); z.spines[["top","right"]].set_visible(False)
            z.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        ax.text(.5,.02,"Günün saati",ha="center",fontsize=9.5,transform=ax.transAxes)
    return (f,(6.2,2.9))
CIZ["P24"]=_trafik()
q("veri_yorumlama","grafikli","zor",
"Bir büyükşehir belediyesi, ana caddelerden birinde gün boyunca geçen araç sayısını ve havadaki azot dioksit miktarını ölçüyor. Azot dioksit, asit yağmuruna yol açan gazlardan biridir.\n\n**Grafiklere dayanarak belediyenin alacağı en uygun önlem aşağıdakilerden hangisidir?**",
["İşe gidiş-dönüş saatlerinde toplu taşıma seferlerini artırıp özel araç kullanımını azaltmak",
 "Gece saatlerinde caddeyi araç trafiğine tamamen kapatmak",
 "Öğle saatlerinde caddeye giren araç sayısını sınırlamak",
 "Caddenin aydınlatmasını artırarak gece trafiğini hızlandırmak"],
[None,"Gece (00.00-03.00) araç sayısı ve azot dioksit en düşük düzeydedir; bu saatlerde önlem almak etkili olmaz.",
 "Öğle saatinde (12.00) değerler orta düzeydedir; en yüksek değerler 09.00 ve 18.00'de ölçülmüştür.",
 "Aydınlatma gaz salımını azaltmaz; gece trafiği zaten çok azdır."],
"Grafiklerde araç sayısı 09.00 ve 18.00'de en yüksektir (4,5 ve 5 bin); azot dioksit de aynı saatlerde 80 ve 90 birimle en yüksek değerlerine ulaşır. Araç sayısı ile azot dioksit birlikte artıp azaldığı için gazın kaynağı büyük ölçüde egzozlardır. En etkili önlem, işe gidiş-dönüş saatlerinde özel araç sayısını azaltacak toplu taşıma düzenlemeleridir.","P24")
# 36
def _civi():
    def f(ax):
        ax.set_xlim(0,10.4); ax.set_ylim(-1.2,3.2); ax.set_aspect("equal"); ax.axis("off")
        for i,(et,sv,c,metal,yag) in enumerate((("1","Saf su (pH 7)","#e3f2fd","demir çivi",False),("2","Sirkeli su (pH 4)","#ffe0b2","demir çivi",False),
                                               ("3","Sirkeli su (pH 4)","#ffe0b2","bakır tel",False),("4","Sirkeli su (pH 4)","#ffe0b2","demir çivi",True))):
            x=.3+i*2.55; beher(ax,x,0,1.9,2.2,.6,c)
            if yag: ax.add_patch(Rectangle((x,1.32),1.9,.22,fc="#fff176",ec="none")); ax.text(x+.95,1.43,"yağ",ha="center",va="center",fontsize=8)
            col="#616161" if "demir" in metal else "#d84315"
            ax.plot([x+.95,x+.95],[.15,1.9],c=col,lw=3.2)
            ax.text(x+.95,2.45,et,ha="center",fontsize=11,weight="bold")
            ax.text(x+.95,-.12,sv+"\n"+metal,ha="center",va="top",fontsize=8.6)
    return (f,(6.2,2.6))
CIZ["P25"]=_civi()
q("deney_tasarimi","görselli","zor",
"Bilim fuarı için çalışan Görkem, \"Asitli yağmur suyu demirin aşınmasını hızlandırır.\" hipotezini sınamak istiyor. Dört bardaklık bir düzenek hazırlıyor ve bardakları bir hafta aynı ortamda bekletecek.\n\n**Görkem hipotezini sınamak için hangi iki bardağı karşılaştırmalıdır?**",
["1 ve 2","2 ve 3","2 ve 4","1 ve 3"],
[None,"2 ve 3'te sıvı aynıdır, değişen metalin cinsidir; bu çift asidin değil metal türünün etkisini gösterir.",
 "2 ve 4'te sıvı ve metal aynıdır; 4'teki yağ tabakası havayla teması değiştirir, asidin etkisi sınanmaz.",
 "1 ve 3'te hem sıvı hem metal farklıdır; iki değişken birlikte değiştiği için sonuç yorumlanamaz."],
"Hipotezde bağımsız değişken suyun asitliği, bağımlı değişken demirin aşınmasıdır; metalin cinsi ve havayla teması gibi diğer değişkenler aynı tutulmalıdır. 1. bardakta demir çivi saf suda, 2. bardakta aynı demir çivi pH 4 sirkeli sudadır ve iki bardakta yağ tabakası yoktur; yalnız asitlik değişmiştir. Bu yüzden 1 ve 2 karşılaştırılmalıdır.","P25")
# 37
CIZ["P26"]=cizgiG([0,2,4,6,8,10],[[0,2,4,6,8,10],[0,6,12,18,24,30],[0,12,24,36,48,60]],["Saf su (pH 7)","Sirkeli su (pH 4)","Sirkeli su (pH 3)"],"Geçen süre (gün)","Çivinin kütle kaybı (mg)",ylim=(0,66),gen=(5.4,3.1))
q("deney_yorumlama","grafikli","zor",
"Malzeme mühendisi Kaya Bey, özdeş demir çivileri farklı sıvılarda on gün bekletip iki günde bir kütle kayıplarını ölçüyor. Kaya Bey sonuçları asit yağmurlarının demir köprüler üzerindeki etkisiyle ilişkilendirmek istiyor.\n\n**Grafikteki sonuçlarla ilgili aşağıdaki yorumlardan hangisi doğrudur?**",
["Aynı sürede pH 3'teki çivi, pH 4'tekinin iki katı kütle kaybetmiştir; yağmur asitleştikçe demir yapılar daha hızlı aşınır.",
 "Saf sudaki çivi hiç kütle kaybetmediği için su demiri aşındırmaz.",
 "Bütün çivilerin kütle kaybı aynı hızla artmıştır; sıvının pH'ı aşınmayı etkilemez.",
 "Kütle kaybı zamanla azaldığı için aşınma birkaç gün sonra durur."],
[None,"Saf sudaki çivi de 10 günde 10 mg kaybetmiştir; su demiri yavaş da olsa aşındırır.",
 "Doğruların eğimleri farklıdır; 10. günde kayıplar 10, 30 ve 60 mg'dır.",
 "Kütle kaybı zamanla azalmamış, düzenli biçimde artmıştır."],
"Grafikte 10. günde kütle kaybı saf suda 10 mg, pH 4'te 30 mg, pH 3'te 60 mg'dır; her ölçüm gününde pH 3'teki kayıp pH 4'tekinin iki katıdır. Sıvı asitleştikçe demirin aşınması hızlanmıştır; bu da asit yağmurlarının demir köprü ve korkulukların ömrünü kısalttığını gösterir. B seçeneği, en yavaş artan çizgiyi hiç artmıyor sanan öğrenciyi yakalar.","P26")
# 38
q("neden_sonuc","bağlam","orta",
"Asit yağmurlarının sık görüldüğü bir bölgede orman mühendisi Harun Bey, ağaçların yapraklarında sararma olduğunu ve topraktaki bazı minerallerin azaldığını belirliyor.\n\n**Harun Bey'in gözlemlediği sararmanın en olası nedeni aşağıdakilerden hangisidir?**",
["Asitlenen topraktan bitkilerin ihtiyaç duyduğu mineraller yıkanıp uzaklaştığı için ağaçlar yeterli besin alamamıştır.",
 "Asit yağmuru toprağın pH'ını yükselttiği için kökler suyu fazla emmiştir.",
 "Asit yağmurları havadaki oksijeni azalttığı için yapraklar fotosentez yapamamıştır.",
 "Yağmur suyu asitli olduğu için ağaçların kökleri hızla büyüyerek gövdeyi kurutmuştur."],
[None,"Asit yağmurları toprağın pH'ını yükseltmez, düşürür.",
 "Asit yağmurları havadaki oksijen miktarını azaltmaz; sararma topraktaki mineral eksikliğiyle ilgilidir.",
 "Asitli su köklerin büyümesini hızlandırmaz; tersine köklere zarar verir."],
"Asit yağmurları toprağın pH'ını düşürür; bu durumda bitkilerin ihtiyaç duyduğu bazı mineraller çözünerek yağmur suyuyla yıkanır ve topraktan uzaklaşır. Yeterli mineral alamayan ağaçların yaprakları sararır, ağaçlar zayıflar ve hastalıklara dayanıksız hâle gelir. B seçeneği asidin pH'a etkisini ters bilen öğrenciyi yakalar.")
# 39
GEM["P27"]=("""Three panels side by side showing the same small family house in winter from the outside, same viewpoint, each with a different heating system visible through a cut-away wall. Panel 1: inside, an old cast-iron stove burning black coal lumps; thick dark smoke pours from the house chimney. Panel 2: inside, a white wall-mounted natural-gas combi boiler with radiators; only a thin wisp of white vapour comes from a small flue pipe. Panel 3: inside, radiators connected to a small outdoor heat-pump unit beside the house; the roof is covered with solar panels; no chimney smoke at all, thick insulation layer visible in the cut-away wall. No text, no numbers, no logos.""",["1","2","3"])
q("karar_tercih","görselli","kolay",
"Yeni bir eve taşınacak olan Vildan Hanım'ın ailesi, ısınma sistemi seçerken asit yağmurlarına en az katkı yapacak seçeneği tercih etmek istiyor. Müteahhit onlara üç seçeneği resimlerle gösteriyor.\n\n**Ailenin seçmesi gereken ısınma sistemi hangisidir ve neden?**",
["3; yakıt yakılmadığı ve elektrik güneşten üretildiği için kükürt ve azot oksit salımı olmaz.",
 "1; kömür ucuz olduğu için daha az yakıt harcanır ve daha az gaz çıkar.",
 "2; doğalgaz hiç gaz çıkarmadığı için asit yağmuruna katkı yapmaz.",
 "1; bacadan çıkan duman koyu renkli olduğu için yağmurla birleşmez."],
[None,"Kömürün ucuz olması salımı azaltmaz; resimde bacadan yoğun koyu duman çıkmaktadır.",
 "Doğalgaz kömürden çok daha az kükürt dioksit salar ama yanınca azot oksitler oluşur; tamamen salımsız değildir.",
 "Dumanın rengi gazların yağmurla birleşmesini engellemez; koyu duman daha fazla kirlilik demektir."],
"1. resimde kömür sobası bacadan yoğun duman çıkarmaktadır; kömür yanınca kükürt dioksit oluşur. 2. resimdeki doğalgaz kombisi daha az kirletir ama yakıt yaktığı için az da olsa azot oksit salar. 3. resimde ısı pompası çatıdaki güneş panellerinin ürettiği elektrikle çalışır ve yalıtım ısı kaybını azaltır; yakıt yakılmadığı için asit yağmuruna yol açan gazlar oluşmaz. C seçeneği doğalgazın hiç salım yapmadığı yanılgısına dayanır.","P27")
# 40
def _mum():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(-2.2,3.0); ax.set_aspect("equal"); ax.axis("off")
        for x0,ad,mum in ((.6,"1. mermer levha\n(kaplamasız)",False),(5.6,"2. mermer levha\n(ince mum kaplı)",True)):
            ax.add_patch(Rectangle((x0,0),3.4,.6,fc="#f5f5f5",ec="#616161",lw=1.2,hatch=".."))
            if mum: ax.add_patch(Rectangle((x0-.05,.6),3.5,.14,fc="#fff59d",ec="#f9a825",lw=1))
            ax.add_patch(Polygon([(x0+2.6,2.4),(x0+3.2,2.4),(x0+3.2,1.6),(x0+2.6,1.6)],fc="#90caf9",ec="#1565c0"))
            ax.add_patch(Polygon([(x0+2.6,2.1),(x0+2.1,2.0),(x0+2.1,2.2)],fc="#90caf9",ec="#1565c0"))
            for k in range(5): ax.add_patch(Circle((x0+1.9-.3*k,1.75-.18*k),.06,fc="#64b5f6",ec="none"))
            ax.text(x0+1.7,-.15,ad,ha="center",va="top",fontsize=9.2,weight="bold")
        ax.text(5,2.75,"Her gün aynı miktarda sirke püskürtülüyor",ha="center",fontsize=9)
        ax.text(5,-1.35,"İki hafta sonraki kütle kaybı:  1. levha 1,2 g     2. levha 0,1 g",ha="center",fontsize=9.5,bbox=dict(fc="#e8f5e9",ec="#66bb6a"))
    return (f,(6.0,3.0))
CIZ["P28"]=_mum()
q("model_benzetme","görselli","zor",
"Restorasyon uzmanı Sarp Bey, tarihî mermer eserlerin üzerine şeffaf koruyucu bir kaplama sürülmesini öneriyor. Önerisini bir modelle sınamak için özdeş iki mermer levha kullanıyor.\n\n**Bu modelin sonucu ve asit yağmurlarıyla mücadele açısından değerlendirmesi hangi seçenekte doğru verilmiştir?**",
["Kaplama mermeri asitten korur; ancak asit yağmurunun oluşmasını engellemediği için kalıcı çözüm gaz salımını azaltmaktır.",
 "Kaplama mermeri asitten korur; bu yüzden asit yağmurlarına karşı başka bir önleme gerek kalmaz.",
 "Kaplama mermerin aşınmasını artırır; bu yüzden tarihî eserlere kaplama sürülmemelidir.",
 "İki levhanın kütle kaybı birbirine yakın olduğu için kaplamanın bir etkisi yoktur."],
[None,"Kaplama yalnız kaplanan eseri korur; göller, ormanlar ve diğer yapılar asit yağmurundan etkilenmeye devam eder.",
 "Kaplamalı levhanın kütle kaybı 0,1 g, kaplamasızınki 1,2 g'dır; kaplama aşınmayı azaltmıştır.",
 "1,2 g ile 0,1 g arasında 12 kat fark vardır; değerler birbirine yakın değildir."],
"Modelde sirke asit yağmurunu, mermer levhalar tarihî eserleri temsil eder. Kaplamasız levha iki haftada 1,2 g, mum kaplı levha yalnız 0,1 g kaybetmiştir; kaplama eseri korumuştur. Ancak kaplama asit yağmurunun sonucunu hafifletir, nedenini ortadan kaldırmaz; ormanlar, göller ve diğer yapılar etkilenmeye devam eder. Bu yüzden asıl çözüm kükürt ve azot oksit salımını azaltmaktır; B seçeneği bu ayrımı gözden kaçırır.","P28")
# 41
CIZ["P29"]=cubukG(["Termik santraller","Sanayi tesisleri","Evlerde ısınma","Karayolu ulaşımı","Diğer"],[55,25,12,5,3],"Kükürt dioksit salımındaki payı (%)",yatay=True,birim="%",gen=(5.6,2.6),renk="#a1887f")
q("olumsuz_kok","grafikli","zor",
"Bir ülkenin çevre bakanlığı, kükürt dioksit salımının kaynaklara göre dağılımını grafikte gösteriyor. Bakanlık her kaynak için bir önlem önerecek ve önlemlerin her biri kendi kaynağındaki salımı yarıya indirecektir.\n\n**Grafiğe göre aşağıdaki önlemlerden hangisi ülkenin toplam kükürt dioksit salımını <u>en az</u> azaltır?**",
["Araçlarda kükürdü azaltılmış yakıt kullanmak","Termik santrallere baca filtresi takmak","Fabrikalarda kükürdü az yakıtlara geçmek","Evlerde kömür yerine doğalgaz kullanmak"],
[None,"Termik santraller salımın %55'ini oluşturur; yarıya inmesi toplamı %27,5 azaltır, en büyük etkidir.",
 "Sanayi tesislerinin payı %25'tir; yarıya inmesi toplamı %12,5 azaltır.",
 "Evlerde ısınmanın payı %12'dir; yarıya inmesi toplamı %6 azaltır, ulaşımdan fazladır."],
"Her önlem kendi kaynağındaki salımı yarıya indirdiğine göre toplamdaki azalma, kaynağın payının yarısı kadardır. Grafikte karayolu ulaşımının kükürt dioksit salımındaki payı yalnız %5'tir; önlem toplamı %2,5 azaltır ve en küçük etki budur. Bu, ulaşımın önemsiz olduğu anlamına gelmez; araçlar asıl olarak azot oksit salımına katkı yapar.","P29")
# 42
CIZ["P30"]=tabw(["Eser","Malzeme","Bulunduğu yer","50 yıldaki aşınma"],[["1","Mermer","Sanayi şehri","2,4 mm"],["2","Mermer","Kırsal kasaba","0,4 mm"],["3","Granit","Sanayi şehri","0,1 mm"],["4","Bronz","Sanayi şehri","yeşil pas tabakası"]],gen=(5.8,2.2),gw=[.6,1,1.4,1.7])
q("onculu","öncüllü","zor",
"Kültür varlıkları müdürlüğü, dört açık hava eserinin 50 yıllık durumunu tabloda karşılaştırıyor. Rapordaki tabloyu inceleyen Ufuk şu yorumları yapıyor:\n\nI. Aynı malzemeden yapılmış eserlerde sanayi şehrindeki daha çok aşınmıştır.\nII. Aynı şehirde mermer eser, granit eserden daha çok etkilenmiştir.\nIII. Asit yağmuru yalnız taş eserleri etkiler, metal eserlerde değişiklik yapmaz.\n\n**Ufuk'un yorumlarından hangileri tablodaki verilerle desteklenir?**",
["Yalnız I","I ve II","I ve III","II ve III"],
["II de desteklenir; aynı şehirdeki mermer eser, granit eserden 24 kat fazla aşınmıştır.",None,"III verilerle çelişir; sanayi şehrindeki bronz eserde yeşil pas tabakası oluşmuştur.",
 "III desteklenmez; ayrıca I'deki karşılaştırma (1 ve 2. eserler) verilerle açıkça desteklenir."],
"I için aynı malzemeden (mermer) yapılmış 1 ve 2. eserlere bakılır: sanayi şehrindeki 2,4 mm, kırsaldaki 0,4 mm aşınmıştır. II için aynı şehirdeki 1 ve 3. eserlere bakılır: mermer 2,4 mm, granit 0,1 mm aşınmıştır. III ise 4. eserle çelişir; bronz heykelde asitli yağmurun etkisiyle yeşil pas tabakası oluşmuştur.","P30",sira=True,dogru="I ve II")
# 43
CIZ["P31"]=ciftG(["Kasım","Aralık","Ocak","Şubat","Mart"],[4.7,4.5,4.4,4.5,4.8],[5.2,5.1,5.1,5.2,5.3],"2012 (kömürle ısınma)","2020 (doğalgaza geçildi)","Yağmurun ortalama pH'ı",gen=(5.8,3.1),ust=1.35)
q("hipotez_sinama","grafikli","kolay",
"Bir ilçede 2015 yılında evlerin çoğu kömürden doğalgaza geçmiştir. Belediye çevre birimi, \"Doğalgaza geçiş kış aylarındaki yağmurların asitliğini azaltır.\" hipotezini sınamak için iki yılın kış aylarındaki ölçümlerini karşılaştırıyor.\n\n**Grafikteki ölçümler hipotezi destekler mi?**",
["Destekler; doğalgaza geçişten sonra her ay yağmurun pH'ı yükselmiş, asitliği azalmıştır.",
 "Desteklemez; doğalgaza geçişten sonra yağmurun pH'ı yükselmiş, yağmur daha asidik olmuştur.",
 "Desteklemez; iki yılın ölçümleri arasında hiçbir fark yoktur.",
 "Destekler; doğalgaza geçişten sonra yağmurun pH'ı düşmüştür."],
[None,"pH yükseldikçe asitlik azalır; yağmur daha asidik olmamış, daha az asidik olmuştur.",
 "Her ayda 2020 değerleri 2012 değerlerinden 0,5-0,7 kadar yüksektir; fark açıktır.",
 "pH düşmemiş, yükselmiştir; sonuç doğru ama gerekçe grafikle çelişir."],
"Grafikte her ay için 2020 yılındaki pH değeri 2012'dekinden yüksektir; örneğin Ocak'ta pH 4,4'ten 5,1'e çıkmıştır. pH'ın yükselmesi yağmurun daha az asidik olduğunu gösterir. Kömür yerine daha az kükürt salan doğalgaz kullanılması bu değişimi açıklar; veriler hipotezi destekler.","P31")
# 44
GEM["P32"]=("""One panel, a wide landscape view: a small industrial town lies at the bottom of a deep, narrow valley completely surrounded by high, steep mountains. Several factory chimneys and many house chimneys in the town release grey smoke, but the smoke cannot rise above the valley: it spreads as a flat, thick grey-brown haze layer trapped low over the town, well below the mountain tops; above the haze, the mountain tops are in clear blue sky. No wind is shown (smoke rises straight then spreads flat). No text, no numbers.""",[])
q("varsayim","görselli","zor",
"Dağlarla çevrili bir vadide kurulmuş sanayi kasabasında rüzgâr çok az eser ve kış aylarında bacalardan çıkan gazlar resimdeki gibi kasabanın üzerinde birikir. Kasabada yağan yağmurlar çok asidiktir.\n\n**Bu kasaba aynı fabrikalarla, rüzgârın sürekli estiği geniş bir ovada kurulmuş olsaydı asit yağmuru sorunu için ne söylenebilirdi?**",
["Gazlar rüzgârla dağılıp uzaklara taşınacağı için kasabadaki yağmurların asitliği azalır ama sorun başka bölgelere kayardı.",
 "Gazlar ovada birikemeyeceği için hiçbir bölgede asit yağmuru oluşmazdı.",
 "Rüzgâr gazların miktarını artıracağı için kasabadaki yağmurlar daha asidik olurdu.",
 "Ovada bulut oluşmayacağı için kasabada hiç yağmur yağmazdı."],
[None,"Rüzgâr gazları yok etmez, yalnız taşır; gazlar gittikleri yerde yağışla birleşip asit yağmuruna yol açar.",
 "Rüzgâr fabrikaların gaz salımını artırmaz; yalnız gazları seyreltip uzaklaştırır.",
 "Ovalarda da bulut oluşur ve yağış olur; yağışın oluşması vadiye bağlı değildir."],
"Resimde dağlar ve rüzgârsız hava, bacalardan çıkan gazların kasabanın üzerinde birikmesine yol açmıştır; bu yüzden kasabadaki yağmurlar çok asidiktir. Rüzgârlı bir ovada gazlar dağılıp uzaklara taşınacağı için kasabadaki asitlik azalırdı. Ancak havaya verilen gaz miktarı değişmediği için gazlar rüzgârın götürdüğü yerlerde asit yağmuruna yol açmaya devam ederdi; B seçeneği gazların dağılınca yok olduğunu sanır.","P32")
# 45
q("surec_siralama","bağlam","kolay",
"Bir göle uzun yıllar asit yağmuru düşmesinin sonuçları, bir doğa belgeselinde karışık sırayla anlatılıyor:\nI. Gölde balıkların besini olan küçük canlılar azalır.\nII. Göl suyunun pH'ı yavaş yavaş düşer.\nIII. Balıklar hem asitten hem besin azlığından zarar görüp azalır.\nIV. Balıkla beslenen kuşlar bu gölü terk eder.\n\n**Belgeseldeki olayların doğru sırası aşağıdakilerden hangisidir?**",
["II, I, III, IV","I, II, III, IV","II, III, IV, I","II, I, IV, III"],
[None,"Küçük canlıların azalması göl suyunun asitlenmesinin sonucudur; pH'ın düşmesi önce gelir.",
 "Balıkların azalmasına küçük canlıların azalması da katkı yapar; I, III'ten önce gelmelidir.",
 "Kuşlar balık azaldığı için gölü terk eder; IV, III'ten sonra gelmelidir."],
"Süreç asit yağmurlarının göl suyunun pH'ını düşürmesiyle başlar (II). Asidik suda önce balıkların besini olan küçük canlılar azalır (I); balıklar hem asitten hem besin azlığından etkilenip azalır (III). Balıkla beslenen kuşlar da besin bulamayınca gölü terk eder (IV). Bu sıralama, asit yağmurunun besin zinciri boyunca etkisini gösterir.")
# 46
q("gorus_degerlendirme","bağlam","kolay",
"Çevre sorunları üzerine yapılan sınıf tartışmasında öğrenciler şu görüşleri bildiriyor:\nErdem: \"Asit yağmuru yalnız sanayisi gelişmiş ülkelerin sorunudur; bizim köyümüzü ilgilendirmez.\"\nMeltem: \"Asit yağmurlarını azaltmak için hem devletlerin hem de her bireyin yapabileceği şeyler vardır.\"\nHarun: \"Enerjiyi tasarruflu kullanmak, santrallerde daha az yakıt yakılmasını sağlar.\"\n\n**Hangi öğrencilerin görüşü doğrudur?**",
["Meltem ve Harun","Yalnız Meltem","Erdem ve Harun","Erdem ve Meltem"],
[None,"Harun'un görüşü de doğrudur; daha az elektrik tüketmek santrallerde yakılan yakıtı ve gaz salımını azaltır.",
 "Erdem yanılmaktadır; gazlar rüzgârla taşındığı için asit yağmuru sanayiden uzak köylerde de görülebilir.",
 "Erdem'in görüşü yanlıştır; asit yağmuru sınır tanımaz."],
"Asit yağmuruna yol açan gazlar rüzgârla yüzlerce kilometre taşınır; sanayiden uzak köyler ve ülkeler de etkilenebilir, bu yüzden Erdem yanılmaktadır. Devletler baca filtresi, temiz enerji gibi önlemler alırken bireyler de toplu taşıma kullanarak ve enerji tasarrufu yaparak katkı sağlayabilir; Meltem haklıdır. Harun'un belirttiği gibi elektrik tasarrufu santrallerde yakılan yakıtı azaltır.")
# 47
CIZ["P33"]=akisG(["Fosil yakıtlar yakılır","Havaya oksijen gazı karışır","Gaz, su buharıyla birleşip asit oluşturur","Asit yağmuru yağar"],gen=(6.2,1.6),w=13)
q("hata_bulma","görselli","kolay",
"Yiğit, asit yağmurunun oluşumunu anlatan bir akış şeması çiziyor. Öğretmeni şemada bir kutunun yanlış olduğunu söylüyor.\n\n**Yiğit'in şemasındaki hata ve doğrusu hangi seçenekte verilmiştir?**",
["İkinci kutu; havaya kükürt dioksit ve azot oksit gazları karışır.",
 "Birinci kutu; asit yağmuru fosil yakıtlar yakılmadan oluşur.",
 "Üçüncü kutu; gazlar su buharıyla birleşince baz oluşur.",
 "Dördüncü kutu; oluşan asit yağmur yerine yalnız dolu olarak yağar."],
[None,"Asit yağmurunun ana nedeni fosil yakıtların yakılmasıdır; birinci kutu doğrudur.",
 "Gazlar su buharıyla birleşince asit oluşur, baz değil; üçüncü kutu doğrudur.",
 "Asitli damlalar yağmur, kar ya da sis olarak yere iner; dördüncü kutu doğrudur."],
"Şemada fosil yakıtların yakılması, gazların su buharıyla birleşip asit oluşturması ve asit yağmurunun yağması doğru gösterilmiştir. Hata ikinci kutudadır: yakıtların yanmasıyla asit yağmuruna yol açan gazlar oksijen değil, kükürt dioksit ve azot oksitlerdir. Oksijen yanma için harcanan bir gazdır; asit oluşturmaz.","P33")
# 48
CIZ["P34"]=_istasyon(["1. yağış","2. yağış","3. yağış","4. yağış","5. yağış","6. yağış"],[5.8,4.9,5.5,6.0,4.6,5.3],"Yağmur suyunun pH'ı",et="sınır (pH 5,6)",gen=(5.6,3.0),renk="#80deea",ylim=(3,6.6))
q("veri_yorumlama","grafikli","kolay",
"Okulun bilim kulübü, sonbaharda yağan altı yağmurdan su toplayıp pH'ını ölçüyor. Kulüp danışmanı Nihat Bey, pH'ı 5,6'dan küçük olan yağmurların asit yağmuru sayıldığını hatırlatıyor.\n\n**Grafiğe göre ölçülen yağışlardan kaçı asit yağmurudur?**",
["2","3","4","6"],
["Yalnız pH'ı 5'in altında olanlar sayılmıştır; 5,5 ve 5,3 de 5,6'dan küçüktür.",
 "5,5 değeri 5,6'ya çok yakın olduğu için sayılmamıştır; oysa sınırın altındadır.",
 None,
 "pH'ı 5,8 ve 6,0 olan yağışlar 5,6'dan büyüktür; asit yağmuru değildir."],
"Grafikte pH değerleri 5,8; 4,9; 5,5; 6,0; 4,6 ve 5,3'tür. Bunlardan 4,9; 5,5; 4,6 ve 5,3 değerleri 5,6'dan küçüktür; yani 2, 3, 5 ve 6. yağışlar asit yağmurudur. 1. ve 4. yağışların pH'ı sınırın üstündedir.","P34",sira=True,dogru="4")
# 49
q("deney_tasarimi","öncüllü","orta",
"Yaren, asit yağmurlarının buğday tohumlarının çimlenmesine etkisini araştıran bir deney planlıyor ve planına şu maddeleri yazıyor:\n\nI. Her gruba aynı türden, eşit sayıda tohum koymak\nII. Grupları farklı pH değerlerindeki sularla sulamak\nIII. Grupların bazılarını güneşte, bazılarını karanlıkta bekletmek\n\n**Yaren'in deneyinin güvenilir olması için planında hangi maddeler bulunmalıdır?**",
["I ve II","Yalnız II","I ve III","I, II ve III"],
[None,"Yalnız II yetmez; tohum türü ve sayısı gruplar arasında farklı olursa sonuç güvenilir olmaz.",
 "III yeni bir değişken ekler; ışık farkı çimlenmeyi etkileyip pH'ın etkisini gizleyebilir.",
 "III deneye pH dışında ikinci bir bağımsız değişken ekler; madde plandan çıkarılmalıdır."],
"Deneyde bağımsız değişken sulama suyunun pH'ıdır; II bunu sağlar. Tohum türü ve sayısı kontrol değişkenidir ve I ile sabit tutulur. III ise grupların ışık koşullarını değiştirerek ikinci bir değişken ekler; çimlenmedeki fark pH'tan mı ışıktan mı kaynaklandı anlaşılamaz.")
# 50
GEM["P35"]=("""Two panels side by side, close-up front views of two old gravestones standing next to each other in the same old cemetery, both erected in the same year, same size and shape. Panel 1: a white marble gravestone whose carved decorative border and engraved lines are badly worn and blurred, the surface rough and sugary, with dark streaks running down. Panel 2: a grey speckled granite gravestone whose carved decorative border and engraved lines are still sharp and crisp, the surface smooth. The engraved lines must be abstract decorative lines only, no letters or numbers. No text, no people.""",["1. taş","2. taş"])
q("karsilastirma","görselli","kolay",
"Kırk yıl önce aynı gün dikilen iki mezar taşı bir sanayi şehrinin mezarlığında yan yana durmaktadır. Taşlardan biri mermerden, öteki granitten yapılmıştır.\n\n**Fotoğraflara göre taşlardan hangisinin mermer olduğu ve daha çok aşınmasının nedeni hangi seçenekte doğru verilmiştir?**",
["1. taş; mermer asit yağmuruyla tepkimeye girerek kolayca aşınır.",
 "2. taş; mermer asitten etkilenmediği için yüzeyi düzgün kalmıştır.",
 "1. taş; mermer güneş ışığında eridiği için aşınmıştır.",
 "2. taş; granit asit yağmuruyla tepkimeye girip pürüzlü hâle gelir."],
[None,"Mermer asitten etkilenir; yüzeyi düzgün kalan taş asitle tepkimeye girmeyen granittir.",
 "Mermer güneş ışığında erimez; aşınma asitli yağmurla girdiği kimyasal tepkimeden kaynaklanır.",
 "2. taşın yüzeyi düzgün ve oymaları keskindir; aşınmış görünen 1. taştır."],
"İki taş aynı yerde ve aynı süre boyunca aynı yağmurlara maruz kalmıştır; 1. taşın oymaları silikleşmiş ve yüzeyi pürüzlenmiş, 2. taş ise keskin kalmıştır. Mermer, asitle tepkimeye giren kalsiyum karbonattan oluştuğu için asit yağmurlarında hızla aşınır; granit bu tepkimeyi vermez. Bu nedenle aşınmış 1. taş mermerdir.","P35")
# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P36"]=("""One panel: school laboratory materials laid out neatly on a white table, seen from slightly above, all clearly separated. Six equal-sized white chalk pieces in a row; four identical empty glass beakers; a bottle of white vinegar; a jug of tap water; a graduated measuring cylinder; a small digital kitchen scale; a strip pack of pH indicator paper with its colour chart card (colour squares only, no numbers); a pair of safety goggles. No people, no text, no numbers, no readable labels.""",[])
o("deney_tasarimi","orta",
"Laboratuvarda çalışan İrem'e, yağmurun asitliğinin tarihî yapılardaki aşınmaya etkisini araştırması için fotoğraftaki malzemeler veriliyor. Tebeşirin mermerle aynı ana maddeden oluştuğu biliniyor.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Örnek: Sirke oranı artırılarak pH'ı düşürülen çözeltilerde bekletilen tebeşir parçaları daha fazla kütle kaybeder.",2,
  "Asitlik (pH) ile aşınma arasında ilişki kurup ilişkinin yönünü belirtmeyen cevap 1 puan."),
 ("Malzemeleri kullanarak deneyin adımlarını yazınız.","1) Su ve sirkeyi farklı oranlarda karıştırıp dört beherde farklı pH'ta eşit hacimli çözeltiler hazırlamak ve pH kâğıdıyla pH'larını belirlemek (birinde yalnız su). 2) Eşit kütleli tebeşirleri tartıp her behere birer tane koymak. 3) Aynı süre bekletip tebeşirleri çıkarmak, kurutup yeniden tartmak. 4) Kütle kayıplarını tabloya yazıp karşılaştırmak.",4,
  "Farklı pH'ta çözelti hazırlama, eşit tebeşir kullanma, ilk ve son kütleyi tartma ve karşılaştırma adımlarından üçünü içeren cevap 3 puan, ikisini içeren 2 puan, yalnız birini içeren 1 puan."),
 ("Deneyde yalnız musluk suyu bulunan beherin görevi nedir?","Kontrol (karşılaştırma) grubudur; tebeşirdeki kütle kaybının yalnız suda bekletmekten değil, çözeltinin asitliğinden kaynaklandığını göstermeye yarar.",1,
  "Bu madde tam puan ya da sıfır puanla değerlendirilir; \"karşılaştırma\" ya da \"kontrol\" görevini açıklayan cevap tam puan alır.")],"P36")
# O2
CIZ["P37"]=cizgiG([1990,1995,2000,2005,2010,2015,2020],[[210,230,240,150,120,70,55]],["Kükürt dioksit salımı"],"Yıl","Salım (bin ton)",ylim=(0,260),gen=(5.4,3.0),stil=("-o",))
o("veri_yorumlama","orta",
"Bir ülkenin çevre raporunda kükürt dioksit salımının yıllara göre değişimi grafikle verilmiştir. Raporda 2002 yılında termik santrallere filtre takılmasının zorunlu hâle geldiği, 2012'de ise kentlerin çoğunda doğalgaza geçildiği yazmaktadır.",
[("Grafiğe göre salım hangi yıllar arasında artmış, hangi yıllar arasında azalmıştır? Değerlerle yazınız.","1990-2000 arasında 210 bin tondan 240 bin tona artmış; 2000-2020 arasında 240 bin tondan 55 bin tona azalmıştır.",2,
  "Artış ve azalış dönemlerini doğru belirleyip değer kullanmayan cevap 1 puan."),
 ("Raporda verilen iki gelişmeyi grafikteki değişimle ilişkilendiriniz.","2002'deki filtre zorunluluğundan sonra salım 2005'te 150 bin tona düşmüştür; filtreler santrallerden çıkan kükürt dioksidi tutar. 2012'den sonra doğalgaza geçişle evlerde kömür yakılması azaldığı için salım 2015'te 70, 2020'de 55 bin tona inmiştir.",3,
  "İki gelişmeden birini grafikteki düşüşle doğru ilişkilendiren cevap 2 puan; iki gelişmeyi de yalnız \"salımı azaltmıştır\" diye genel geçen cevap 1 puan."),
 ("Bu ülkenin yağmur suyunun pH'ı 2000 ile 2020 yılları arasında nasıl değişmiş olabilir? Gerekçesiyle yazınız.","Yükselmiş olabilir (yağmur daha az asidik olmuştur); asit yağmuruna yol açan kükürt dioksit salımı azaldığı için yağmurdaki asit miktarı da azalır.",2,
  "\"pH yükselir\" deyip gerekçe yazmayan ya da gerekçeyi doğru açıklayıp pH'ın düşeceğini söyleyen cevap 1 puan.")],"P37")
# O3
GEM["P38"]=("""Three panels side by side, each a different scene in the same industrial region, same flat style. Panel 1: a spruce forest on a hill where many trees have bare, brown tops and thin yellowed needles. Panel 2: an old steel footbridge over a small river whose railings and beams are heavily rusted, with orange-brown rust streaks and flaking paint. Panel 3: a limestone church facade whose carved stone decorations and the face of a small statue in a niche are worn smooth and blackened with dark crusts. In the far background of all three panels, distant factory chimneys release grey smoke. No people, no text, no numbers.""",["1","2","3"])
o("neden_sonuc","kolay",
"Bir sanayi bölgesinde çalışan çevre mühendisi Seda Hanım, aynı bölgede çektiği üç fotoğrafı bir raporda kullanıyor.",
[("Üç fotoğraftaki zararların ortak nedeni nedir? Bu nedenin nasıl oluştuğunu kısaca açıklayınız.","Ortak neden asit yağmurlarıdır. Fabrika bacalarından çıkan kükürt ve azot oksit gazları havadaki su buharıyla birleşip asit oluşturur ve yağışla yere düşer.",3,
  "\"Asit yağmuru\" deyip oluşumunu açıklamayan cevap 1 puan; oluşumu gazlardan söz etmeden yalnız \"kirli hava\" diye açıklayan cevap 2 puan."),
 ("Fotoğraflardaki her bir zararın asit yağmuruyla nasıl oluştuğunu yazınız.","1: Asitlenen toprakta mineraller yıkanır, yapraklar zarar görür; ağaçlar sararıp kurur. 2: Asitli su metallerle tepkimeye girerek paslanmayı ve aşınmayı hızlandırır. 3: Asitli yağmur kireç taşı ve mermerle tepkimeye girip oymaları aşındırır.",3,
  "Her fotoğraf için doğru açıklama 1 puandır; açıklamada asit ile ilgili tepkime ya da etki belirtilmelidir."),
 ("Bu zararların sürmemesi için bölgedeki fabrikalara yönelik bir çözüm önerisi yazınız.","Fabrikaların bacalarına kükürt dioksit tutan filtre takılması ya da fabrikaların kükürdü az yakıtlara veya temiz enerjiye geçmesi.",1,
  "Bu madde tam puan ya da sıfır puanla değerlendirilir; yalnız \"bacaları yükseltmek\" cevabı puan almaz.")],"P38")
# O4 — çözüm tasarlatan
def _sehir():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6.2); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Rectangle((0,0),10,6.2,fc="#f1f8e9",ec="#558b2f",lw=1.2))
        ax.add_patch(Rectangle((.3,3.4),2.6,2.4,fc="#d7ccc8",ec="#5d4037")); ax.text(1.6,4.6,"Sanayi\nbölgesi",ha="center",va="center",fontsize=9.5,weight="bold")
        ax.add_patch(Rectangle((.4,.4),2.2,2.2,fc="#bcaaa4",ec="#3e2723")); ax.text(1.5,1.5,"Kömürlü\ntermik\nsantral",ha="center",va="center",fontsize=9,weight="bold")
        ax.add_patch(Rectangle((4.4,1.2),4.8,4.2,fc="#ffe0b2",ec="#e65100")); ax.text(6.8,4.7,"Konut alanı",ha="center",fontsize=9.5,weight="bold")
        ax.text(6.8,4.15,"(evlerin %70'i kömür sobalı)",ha="center",fontsize=8.6)
        ax.plot([3.6,3.6],[0,6.2],c="#616161",lw=5); ax.plot([3.6,9.6],[.75,.75],c="#616161",lw=5)
        ax.text(3.85,5.9,"Ana cadde",fontsize=8.5,rotation=-90,va="top"); ax.text(6.8,.45,"Çevre yolu (yoğun kamyon trafiği)",ha="center",va="top",fontsize=8.5)
        for y in (1.9,2.9): ax.annotate("",(4.3,y),(2.75,y),arrowprops=dict(arrowstyle="-|>",lw=1.6,color="#1e88e5"),zorder=5)
        ax.text(3.0,3.25,"rüzgâr",ha="center",fontsize=8.8,color="#1e88e5",zorder=6,bbox=dict(fc="#f1f8e9",ec="none",pad=.5))
    return (f,(5.8,3.6))
CIZ["P39"]=_sehir()
o("cozum_tasarimi","zor",
"Bir belediye, sık sık asit yağmuru görülen şehrinin haritasını hazırlamıştır. Şehrin yöneticileri, asit yağmurlarını azaltmak için kaynaklara yönelik bir eylem planı istiyor.",
[("Haritada asit yağmuruna yol açan gazların üç kaynağını belirleyiniz ve her birinden hangi gazların çıktığını yazınız.","Kömürlü termik santral (kükürt dioksit, azot oksitler), sanayi bölgesi (kükürt dioksit, azot oksitler), kömür sobalı evler (kükürt dioksit), ana cadde ve çevre yolundaki araçlar (azot oksitler). (Herhangi üçü)",3,
  "Üç kaynağı doğru belirleyip gazları yazmayan cevap 2 puan; iki kaynağı belirleyen cevap 1 puan."),
 ("Belirlediğiniz her kaynak için bir çözüm önerisi içeren üç maddelik bir eylem planı yazınız.","Örnek: 1) Santrale baca gazı arıtma filtresi takmak ya da santrali yenilenebilir enerjiye dönüştürmek. 2) Konut alanında kömür sobaları yerine doğalgaz ya da yalıtım ve ısı pompası kullanımını desteklemek. 3) Ana caddede toplu taşıma ve bisiklet yolu oluşturmak, kamyonlarda daha temiz yakıt kullanımını zorunlu kılmak. (Sanayi için filtre ve temiz yakıt önerisi de kabul edilir.)",3,
  "Her uygun öneri 1 puandır; bacayı yükseltmek ya da göllere kireç eklemek gibi nedeni ortadan kaldırmayan öneriler puan almaz."),
 ("Harita ve rüzgâr yönü dikkate alındığında konut alanının bu kaynaklardan neden çok etkilendiğini açıklayınız.","Rüzgâr batıdan doğuya, yani santral ve sanayi bölgesinden konut alanına doğru eser; gazlar konut alanının üzerine taşınır. Ayrıca konut alanındaki kömür sobaları da gazı doğrudan bu bölgeye verir.",2,
  "Yalnız rüzgâr yönünü ya da yalnız konutlardaki kömür kullanımını açıklayan cevap 1 puan.")],"P39")
# O5
CIZ["P40"]=tabw(["","X ülkesi","Y ülkesi"],[["Elektrik üretiminde kömürün payı","%70","%15"],["Elektrik üretiminde güneş ve rüzgârın payı","%5","%55"],["Toplu taşıma kullananların oranı","%20","%60"],["Yağmur suyunun ortalama pH'ı","4,4","5,4"]],gen=(5.8,2.4),gw=[3,1,1])
o("karsilastirma","orta",
"Nüfusları ve yüz ölçümleri birbirine yakın iki komşu ülkenin enerji ve ulaşım verileri ile yağmur ölçümleri bir tabloda karşılaştırılmıştır.",
[("Hangi ülkede asit yağmuru sorunu daha büyüktür? Tablodaki bir veriyle gerekçelendiriniz.","X ülkesinde; yağmur suyunun ortalama pH'ı 4,4'tür ve Y'deki 5,4'ten daha düşüktür, yani daha asidiktir.",2,
  "Ülkeyi doğru seçip pH değerini gerekçe olarak kullanmayan cevap 1 puan."),
 ("Tablodaki verilerden yararlanarak iki ülke arasındaki farkın iki nedenini açıklayınız.","X'te elektriğin %70'i kömürden üretilir; kömür yanınca kükürt dioksit oluşur. X'te toplu taşıma kullananlar az (%20) olduğu için özel araç sayısı fazladır ve egzozdan daha çok azot oksit çıkar. Y'de ise elektriğin büyük kısmı güneş ve rüzgârdan üretilir.",3,
  "İki nedeni tablodaki değerlerle açıklayan cevap 3 puan; iki nedeni değersiz yazan cevap 2 puan; bir nedeni yazan cevap 1 puan."),
 ("Y ülkesinin asit yağmuru sorunu tamamen bitmemiştir. Bunun bir nedenini ve Y ülkesinin alabileceği bir önlemi yazınız.","Elektriğin %15'i hâlâ kömürden üretilir ve %40 kadar insan özel araç kullanır; ayrıca komşu X ülkesinden gelen gazlar rüzgârla Y'ye taşınabilir. Önlem: kalan kömür santrallerine filtre takmak ya da kapatmak, toplu taşımayı artırmak, X ile ortak çevre anlaşması yapmak.",2,
  "Neden ya da önlemden yalnız birini doğru yazan cevap 1 puan.")],"P40")
# O6 — deney tasarlatan
GEM["P41"]=("""One panel: materials for a seed germination experiment laid out neatly on a white table, seen from slightly above, clearly separated. Five identical empty glass petri dishes in a row; a stack of white cotton pads; a small paper bag with wheat seeds spilling a few seeds; a bottle of white vinegar; a jug of tap water; a graduated measuring cylinder; a dropper; a strip pack of pH indicator paper with its colour chart card (colour squares only); a roll of masking tape and a marker pen. No people, no text, no numbers, no readable labels.""",[])
o("deney_tasarimi","zor",
"Ziraat mühendisi olmak isteyen Talha, asit yağmurlarının tarım ürünlerine etkisini araştırmak için fotoğraftaki malzemelerle bir çimlenme deneyi tasarlayacaktır.",
[("Talha'nın araştırma sorusunu ve bu soruya uygun bir hipotez yazınız.","Soru: Sulama suyunun asitliği buğday tohumlarının çimlenmesini nasıl etkiler? Hipotez: Sulama suyunun pH'ı düştükçe çimlenen tohum sayısı azalır.",2,
  "Soruyu ya da hipotezi doğru yazıp diğerini yazmayan ya da hipotezi yönsüz yazan cevap 1 puan."),
 ("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: sulama suyunun pH'ı. Bağımlı: bir hafta sonra çimlenen tohum sayısı. Kontrol: tohumun türü ve sayısı, pamuğun miktarı, verilen su miktarı, ışık ve sıcaklık.",3,
  "Bağımsız ve bağımlı değişkeni doğru yazıp tek kontrol değişkeni yazan cevap 2 puan; değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Malzemeleri kullanarak deneyin nasıl kurulacağını adım adım yazınız.","1) Su ile sirkeyi farklı oranlarda karıştırıp pH kâğıdıyla pH'ları 7, 6, 5, 4 ve 3 olan çözeltiler hazırlamak. 2) Petri kaplarına eşit miktarda pamuk ve eşit sayıda (örneğin 20) tohum koyup kapları bantla etiketlemek. 3) Her kabı her gün kendi çözeltisinden ölçü kabıyla eşit miktarda sulamak; kapları aynı yerde tutmak. 4) Bir hafta sonra çimlenen tohumları sayıp karşılaştırmak.",3,
  "Çözelti hazırlama, eşit tohum ve pamuk kullanma, eşit sulama ve sayma adımlarından üçünü içeren cevap 2 puan; ikisini içeren 1 puan.")],"P41")
# O7
o("gorus_degerlendirme","orta",
"Bir kasabadaki kömür santralinin yönetim toplantısında iki öneri tartışılıyor.\nYönetici Okan Bey: \"Bacayı 50 metre yükseltelim; böylece duman kasabaya düşmez, sorun çözülür.\"\nÇevre mühendisi Defne Hanım: \"Bacaya kükürt dioksit tutan bir arıtma sistemi kuralım; böylece gaz havaya hiç karışmaz.\"",
[("Okan Bey'in önerisi uygulanırsa asit yağmuru sorununda ne değişir? Açıklayınız.","Havaya verilen gaz miktarı değişmez; gazlar daha yüksekten çıkıp rüzgârla daha uzaklara taşınır. Kasabadaki asit yağmuru azalabilir ama uzaktaki yerleşimlerde, ormanlarda ve göllerde asit yağmuru görülür; sorun çözülmez, yer değiştirir.",3,
  "\"Gazlar uzağa gider\" deyip sorunun başka yerlere kaydığını açıklamayan cevap 2 puan; yalnız \"işe yaramaz\" diyen cevap 1 puan."),
 ("Hangi öneri asit yağmurunun nedenine yöneliktir? Gerekçesiyle yazınız.","Defne Hanım'ın önerisi; arıtma sistemi asit yağmuruna yol açan kükürt dioksidi kaynağında tutar, gazın havaya karışmasını önler.",2,
  "Öneriyi doğru seçip gerekçe yazmayan cevap 1 puan."),
 ("Santralin uzun vadede asit yağmuruna katkısını tamamen bitirmek için bir öneri daha yazınız.","Santralin kömür yerine güneş, rüzgâr gibi yakıt yakılmayan enerji kaynaklarına dönüştürülmesi.",2,
  "Yalnız \"daha az kömür yakmak\" gibi katkıyı azaltan ama bitirmeyen öneri 1 puan.")])
# O8
CIZ["P42"]=dongu(["Su buharlaşır","Bulut oluşur","Bacadan çıkan\ngazlar bulut\ndamlalarında\nçözünür","Asitli yağış","Asitli su göl\nve toprağa\nulaşır"],renk="#e1f5fe")
CIZ["P42"]=(CIZ["P42"][0],(5.4,4.4))
o("model_benzetme","orta",
"Fen öğretmeni Yasemin Hanım, asit yağmurunun su döngüsünün bir parçası olduğunu göstermek için tahtaya bir döngü şeması çiziyor.",
[("Şemaya göre asit, döngünün hangi aşamasında oluşur? Bu aşamada hangi gazların rol aldığını yazınız.","Bacadan çıkan gazların bulut damlalarında çözündüğü aşamada oluşur; kükürt dioksit ve azot oksitler su damlalarında çözünerek asit oluşturur.",2,
  "Aşamayı doğru belirleyip gazları yazmayan ya da gazları yazıp aşamayı yanlış belirleyen cevap 1 puan."),
 ("Bir öğrenci, \"Göldeki asitli su buharlaşınca asit de buharla birlikte havaya geri döner, bu yüzden göl kendiliğinden temizlenir.\" diyor. Bu düşünce doğru mudur? Açıklayınız.","Doğru değildir. Göl suyu buharlaşırken asitler büyük ölçüde gölde kalır; yeni asitli yağışlarla göl daha da asitlenir. Göl kendiliğinden temizlenmez.",3,
  "\"Doğru değildir\" deyip asidin gölde kaldığını açıklamayan cevap 1 puan; asidin gölde kaldığını açıklayıp yeni yağışlarla birikmeyi belirtmeyen cevap 2 puan."),
 ("Şemanın hangi aşamasına müdahale edilirse asit yağmuru önlenmiş olur? Bir örnekle açıklayınız.","Gazların havaya karışıp bulut damlalarında çözünmesinden önce, yani bacadan çıkan gazlara müdahale edilmelidir; örneğin baca filtresi takmak ya da fosil yakıt yerine güneş enerjisi kullanmak.",2,
  "Doğru aşamayı belirtip örnek vermeyen cevap 1 puan.")],"P42")
# O9
GEM["P43"]=("""One panel, a large coal-fired power plant seen from the side in flat textbook style. On the left, a conveyor belt carries black coal into the boiler building. In the middle, a tall cylindrical gas-cleaning tower (scrubber) is connected by a large duct to the boiler; inside the tower, shown as a cut-away, nozzles spray a milky white liquid downward onto rising grey gas. On the right, the tall chimney releases only a thin, white, clean-looking plume of water vapour. At the bottom of the scrubber, a conveyor belt carries a white powder to a big white pile beside the plant. No people, no text, no numbers.""",[])
o("cozum_degerlendirme","zor",
"Bir enerji şirketi, kömürle çalışan santraline resimdeki baca gazı arıtma kulesini kurduğunu duyuruyor. Kuledeki püskürtücülerden kireç taşı tozu karıştırılmış su püskürtülmekte ve kulenin dibinden beyaz bir toz çıkmaktadır.",
[("Arıtma kulesinin asit yağmurlarını nasıl azalttığını açıklayınız.","Baca gazındaki kükürt dioksit, püskürtülen kireç taşlı suyla tepkimeye girerek katı bir maddeye (beyaz toz) dönüşür ve tutulur; bacadan havaya çok daha az kükürt dioksit çıkar.",3,
  "Kükürt dioksidin tutulduğunu yazıp kireç taşıyla tepkimeye değinmeyen cevap 2 puan; yalnız \"gazı temizler\" diyen cevap 1 puan."),
 ("Bacadan çıkan beyaz dumanın asit yağmuruna yol açmadığı söylenebilir mi? Gerekçesiyle yazınız.","Büyük ölçüde evet; beyaz duman çoğunlukla su buharıdır ve kükürt dioksit tutulmuştur. Ancak kömür yanarken oluşan azot oksitler bu kulede tam tutulmayabilir; bu nedenle santral asit yağmuruna az da olsa katkı yapmaya devam edebilir.",2,
  "Beyaz dumanın su buharı olduğunu belirtip azot oksitlere değinmeyen ya da yalnız \"evet\" diyen cevap 1 puan."),
 ("Arıtma kulesinin yanı sıra şirketin asit yağmurlarına katkısını azaltmak için yapabileceği iki uygulama yazınız.","Kükürt oranı düşük kömür kullanmak; santralin bir kısmını güneş ya da rüzgâr enerjisine dönüştürmek; enerji verimliliğini artırıp daha az kömür yakmak. (Herhangi ikisi)",2,
  "Tek uygulama yazan cevap 1 puan.")],"P43")
# O10
CIZ["P44"]=tabw(["Ölçüm zamanı","Göl suyunun pH'ı","Gölde yaşayan balık türü sayısı"],[["Kireç eklenmeden önce","4,6","2"],["Kireç eklendikten 1 ay sonra","6,2","2"],["Kireç eklendikten 1 yıl sonra","5,6","5"],["Kireç eklendikten 2 yıl sonra","5,0","3"]],gen=(5.8,2.3),gw=[2.2,1.3,1.8])
o("veri_yorumlama","zor",
"Asit yağmurları nedeniyle asitlenen bir göle, suyun asitliğini azaltmak için bir kez kireç taşı tozu ekleniyor. Göldeki ölçümler tablodadır; bölgedeki santrallerde bu süre içinde hiçbir değişiklik yapılmamıştır.",
[("Kireç eklenmesi göl suyunun pH'ını nasıl etkilemiştir? Tablodaki değerlerle açıklayınız.","Kireç bazik özellik gösterdiği için asidi nötrleştirmiş ve pH 4,6'dan bir ayda 6,2'ye yükselmiştir; ancak pH zamanla yeniden düşmüş, 1 yıl sonra 5,6, 2 yıl sonra 5,0 olmuştur.",3,
  "pH'ın önce yükseldiğini ve sonra düştüğünü değerlerle yazan ama kirecin asidi nötrleştirdiğini açıklamayan cevap 2 puan; yalnız yükselmeyi yazan cevap 1 puan."),
 ("Kireç eklendikten iki yıl sonra pH'ın yeniden düşmesinin nedenini açıklayınız.","Bölgedeki santrallerde değişiklik yapılmadığı için asit yağmurları yağmaya devam etmiştir; göle sürekli yeni asit gelmiş ve eklenen kireç tükendikçe göl yeniden asitlenmiştir.",2,
  "Asit yağmurunun sürdüğünü belirtip kirecin tükenmesine değinmeyen cevap 1 puan."),
 ("Bu göl için kalıcı bir çözüm öneriniz ve önerinizin kireç eklemekten farkını yazınız.","Bölgedeki santrallere baca filtresi takmak ya da temiz enerjiye geçmek; bu öneri asit yağmurunun nedenini ortadan kaldırır, kireç eklemek ise yalnız sonucu geçici olarak hafifletir.",2,
  "Kalıcı bir çözüm yazıp farkı açıklamayan cevap 1 puan.")],"P44")
# O11
GEM["P45"]=("""Three panels side by side showing three ways the same father and his 13-year-old daughter can travel 4 kilometres to school and work on the same city street, same scale. Panel 1: the two of them sit alone in a large private car in traffic, grey exhaust visible from the tailpipe. Panel 2: the two of them stand inside a crowded city bus together with many other passengers. Panel 3: the two of them ride bicycles side by side on a separated bicycle lane, wearing helmets. No text, no numbers, no logos.""",["1","2","3"])
o("karar_tercih","kolay",
"Volkan Bey ve kızı Eylül, ev ile okul ve iş yeri arasındaki 4 kilometrelik yolu her gün birlikte gidiyor. Ailenin ulaşım için düşündüğü üç seçenek resimlerde gösterilmiştir.",
[("Asit yağmurlarına katkısı en az olan seçenek hangisidir? Nedenini açıklayınız.","3. seçenek (bisiklet); bisiklet yakıt kullanmadığı için egzozdan azot oksit gibi gazlar çıkmaz.",2,
  "Doğru seçeneği yazıp nedeni açıklamayan cevap 1 puan."),
 ("Otobüs de egzoz gazı çıkardığı hâlde 2. seçenek neden 1. seçenekten daha uygundur?","Otobüste çok sayıda yolcu aynı araçla taşınır; kişi başına düşen egzoz gazı, iki kişinin tek başına bir arabayla gitmesine göre çok daha azdır.",3,
  "Yalnız \"otobüs daha az kirletir\" deyip kişi başına düşen salımı açıklamayan cevap 1 puan; çok yolcu taşındığını belirtip egzozla ilişkilendirmeyen cevap 2 puan."),
 ("Yağmurlu günlerde bisiklet kullanamayan aile için asit yağmurlarına katkısı az olan bir seçenek öneriniz.","Toplu taşıma (otobüs, tramvay, metro) kullanmak ya da mümkünse elektrikli toplu taşıma araçlarını tercih etmek.",2,
  "Yalnız \"yürümek\" cevabı 4 km için uygun bir öneri olsa da gerekçesiz verildiğinde 1 puan alır.")],"P45")
# O12
CIZ["P46"]=kartlar([("1","Asit yağmurunun nedeni\nkarbonmonoksit gazıdır."),("2","Asit yağmuru göllerde pH'ı\nyükseltir."),("3","Bacayı yükseltmek asit\nyağmurunu önler."),("4","Doğalgaza geçiş kükürt\ndioksit salımını azaltır.")],sut=2,gen=(6.2,2.5),w=30,renk="#e8eaf6",
                    baslik="Batu'nun kavram kartları")
o("hata_bulma","orta",
"Batu, asit yağmurları konusunu çalışırken dört kavram kartı hazırlıyor. Kartlardan yalnız biri doğrudur.",
[("Doğru olan kart hangisidir? Nedenini açıklayınız.","4. kart doğrudur; doğalgaz kömüre göre çok daha az kükürt içerir, bu yüzden yakıldığında daha az kükürt dioksit oluşur.",2,
  "Doğru kartı seçip nedenini açıklamayan cevap 1 puan."),
 ("1 ve 2 numaralı kartları düzelterek yeniden yazınız.","1: Asit yağmurunun nedeni kükürt dioksit ve azot oksit gazlarıdır. 2: Asit yağmuru göllerde pH'ı düşürür.",2,
  "Kartlardan yalnız birini doğru düzelten cevap 1 puan."),
 ("3 numaralı karttaki düşünce neden yanlıştır? Açıklayınız.","Baca yükseltilince havaya verilen gaz miktarı değişmez; gazlar yalnız daha uzaklara taşınır ve asit yağmuru başka bölgelerde görülür.",3,
  "\"Gaz miktarı değişmez\" ya da \"gaz uzağa gider\" fikirlerinden yalnız birini yazan cevap 2 puan; gerekçesiz \"yanlıştır\" diyen cevap puan almaz; \"gaz yine çıkar\" düzeyinde kalan cevap 1 puan.")],"P46")
# O13
CIZ["P47"]=tabw(["Bardak","İçindeki sıvı","Çivi","10 gün sonraki gözlem"],[["1","Saf su (pH 7)","Demir","Az pas"],["2","Sirkeli su (pH 4)","Demir","Çok pas, sıvı turuncu"],["3","Sirkeli su (pH 4)","Paslanmaz çelik","Değişim yok"],["4","Sirkeli su (pH 3)","Demir","Çok fazla pas, çivi incelmiş"]],gen=(6,2.4),gw=[.7,1.5,1.3,2.2])
o("deney_yorumlama","orta",
"Bir köprünün bakımından sorumlu mühendis Ferhat Bey, asit yağmurlarının köprü malzemelerine etkisini anlamak için dört bardakla bir deney yapıyor ve gözlemlerini tabloya yazıyor.",
[("Hangi iki bardak karşılaştırılarak asitliğin demire etkisi anlaşılabilir? Bu karşılaştırmadan hangi sonuca ulaşılır?","1 ile 2 (ya da 2 ile 4) karşılaştırılır; sıvının asitliği arttıkça demir daha çok paslanır.",3,
  "Doğru bardak çiftini seçip sonucu yazmayan ya da sonucu yazıp yanlış çift seçen cevap 1 puan; 1-2-4 üçlüsünü kullanıp sonucu yazan cevap tam puan alır."),
 ("2 ve 3 numaralı bardakların karşılaştırılması köprü yapımı için ne önerir?","Aynı asitli sıvıda demir paslanırken paslanmaz çelik değişmemiştir; asit yağmuru görülen bölgelerde köprüde paslanmaz çelik gibi dayanıklı malzemeler ya da koruyucu kaplamalar kullanılabilir.",2,
  "Karşılaştırmayı doğru yorumlayıp öneri yazmayan cevap 1 puan."),
 ("Malzeme değiştirmek asit yağmuru sorununu çözer mi? Açıklayınız.","Çözmez; yalnız köprüyü asit yağmurunun etkisinden korur. Asit yağmuru göller, ormanlar ve diğer yapılara zarar vermeye devam eder; sorunun çözümü kükürt ve azot oksit salımını azaltmaktır.",2,
  "\"Çözmez\" deyip yalnız \"başka yerler etkilenir\" ya da yalnız \"salım azaltılmalı\" diyen cevap 1 puan.")],"P47")
# O14 — çözüm tasarlatan
o("cozum_tasarimi","orta",
"Okulunuzda \"Asit Yağmurlarına Dur De\" adlı bir hafta düzenlenecek ve öğrenci meclisi her sınıftan bir kampanya önerisi bekliyor. Kampanyanın hem okulda hem evlerde uygulanabilir olması isteniyor.",
[("Okulda uygulanabilecek ve asit yağmuruna yol açan gaz salımını azaltacak iki öneri yazınız. Her önerinin hangi gazı nasıl azalttığını belirtiniz.","Örnek: 1) Okula servis yerine yürüyerek ya da bisikletle gelmeyi özendirmek; araç egzozundan çıkan azot oksitler azalır. 2) Sınıflarda boşken ışıkları ve cihazları kapatmak; santrallerde daha az kömür yakılır, kükürt dioksit azalır. (Okulun ısıtma sisteminin doğalgaz ya da güneş enerjisine dönüştürülmesi de kabul edilir.)",4,
  "Her uygun öneri 1 puan, önerinin hangi gazı nasıl azalttığını doğru açıklamak 1 puandır."),
 ("Ailelere dağıtılacak bilgilendirme kartına yazılacak, evde uygulanabilir iki önlem yazınız.","Kömür sobası yerine doğalgaz ya da elektrikli ısıtma kullanmak, evi yalıtıp daha az yakıt harcamak, kısa yolculuklarda araba yerine toplu taşıma kullanmak, elektrik tasarrufu yapmak. (Herhangi ikisi)",2,
  "Tek önlem yazan cevap 1 puan."),
 ("Kampanyanın başarılı olup olmadığını anlamak için nasıl bir ölçüm yapılabilir?","Örnek: Kampanyadan önce ve sonra okula araçla gelen öğrenci sayısı ya da okulun elektrik tüketimi ölçülüp karşılaştırılabilir.",1,
  "Bu madde tam puan ya da sıfır puanla değerlendirilir; önce-sonra karşılaştırması içeren ölçülebilir bir öneri tam puan alır.")])
# O15
CIZ["P48"]=cubukG(["Termik santral","Evlerde\nkömürle ısınma","Sanayi","Araçlar"],[48,30,14,8],"Kükürt dioksit salımındaki pay (%)",birim="%",gen=(5.4,3.0),renk="#bcaaa4")
o("veri_yorumlama","kolay",
"Bir ilin valiliği, ildeki kükürt dioksit salımının kaynaklara göre dağılımını grafikle açıklıyor. Valilik, önce en büyük iki kaynağa yönelik önlem alacaktır.",
[("Grafiğe göre valiliğin önlem alacağı iki kaynak hangileridir? Bu iki kaynağın toplam payı nedir?","Termik santral (%48) ve evlerde kömürle ısınma (%30); toplam pay %78'dir.",2,
  "İki kaynağı doğru belirleyip toplamı yanlış hesaplayan cevap 1 puan."),
 ("Bu iki kaynak için birer önlem yazınız.","Termik santral: baca gazı arıtma filtresi takmak ya da yenilenebilir enerjiye geçmek. Evlerde ısınma: kömür yerine doğalgaz kullanımını desteklemek, evleri yalıtmak.",2,
  "Tek kaynak için önlem yazan cevap 1 puan."),
 ("Araçların kükürt dioksit salımındaki payı küçüktür. Bu durum araçların asit yağmuruna katkısının önemsiz olduğu anlamına gelir mi? Açıklayınız.","Gelmez; araçların egzozundan asıl olarak azot oksitler çıkar ve azot oksitler de su buharıyla birleşerek asit yağmuruna yol açar. Grafik yalnız kükürt dioksidi göstermektedir.",3,
  "\"Gelmez\" deyip azot oksitlere değinmeyen cevap 1 puan; azot oksitleri belirtip grafiğin yalnız kükürt dioksidi gösterdiğini açıklamayan cevap 2 puan.")],"P48")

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
