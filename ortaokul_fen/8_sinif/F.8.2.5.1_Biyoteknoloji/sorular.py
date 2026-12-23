KOD="F.8.2.5.1"; AD="Genetik mühendisliğini ve biyoteknolojiyi ilişkilendirir."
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
GEM["P01"]=("""Four panels side by side, flat textbook illustration. Panel 1: a home kitchen: a pot of warm milk on a counter, a hand adding one spoonful of white yogurt into it, a folded blanket beside the pot for keeping it warm. Panel 2: a bakery table: a lump of bread dough in a bowl rising, next to a small block of baker's yeast and a bag of flour. Panel 3: a modern laboratory: a large stainless-steel bioreactor tank with pipes; in a circular zoom inset, rod-shaped bacteria with a small highlighted circular DNA ring; a row of small glass medicine vials on the bench in front. Panel 4: a laboratory aquarium seen in dim blue light containing small zebrafish that glow bright green, beside a normal-looking striped zebrafish in a second small tank. No people's faces needed, no text, no numbers.""",["1","2","3","4"])
q("siniflandirma","görselli","kolay",
"Bir bilim fuarında \"Canlılardan yararlanma yolları\" başlıklı standa dört fotoğraf asılmıştır. 3. fotoğraftaki bakterilere insan insülin geni, 4. fotoğraftaki balıklara bir denizanası türünün ışıma geni aktarılmıştır.\n\n**Fotoğraflardaki uygulamalardan hangileri genetik mühendisliği uygulamasıdır?**",
["3 ve 4","1 ve 2","1, 2 ve 3","Yalnız 4"],
[None,"Yoğurt ve ekmek yapımında canlılar kullanılır ama genleri değiştirilmez; bunlar geleneksel biyoteknoloji uygulamalarıdır.",
 "1 ve 2'de mikroorganizmaların genlerine müdahale edilmez; yalnız 3 bu üçlüde genetik mühendisliğidir.",
 "3'te de bakteriye başka bir canlının geni aktarılmıştır; o da genetik mühendisliğidir."],
"1. fotoğrafta yoğurt, 2. fotoğrafta ekmek mayası kullanılmaktadır; bu uygulamalarda canlılardan yararlanılır ama genleri değiştirilmez, bunlar geleneksel biyoteknolojidir. 3. fotoğraftaki bakterilere insan insülin geni, 4. fotoğraftaki balıklara denizanasının ışıma geni aktarılmıştır. Canlının genetik yapısının değiştirildiği bu iki uygulama genetik mühendisliğine örnektir. Her biyoteknoloji uygulaması genetik mühendisliği değildir.","P01")
# 2
CIZ["P02"]=kartlar([("1","Bakteriler çoğalırken insülin geni de yeni bakterilere aktarılır."),("2","İnsan hücresinden insülin üretimini sağlayan gen çıkarılır."),
                    ("3","Üretilen insülin saflaştırılıp diyabet hastalarına ilaç olarak verilir."),("4","İnsülin geni bir bakterinin DNA'sına eklenir."),
                    ("5","Geni taşıyan bakteriler insan insülini üretir.")],ncol=3,w=22)
q("surec_siralama","görselli","kolay",
"Bir ilaç firmasının tanıtım broşüründe, diyabet hastalarının kullandığı insülinin bakterilerle nasıl üretildiği beş kartla anlatılmıştır; ancak kartlar karışık basılmıştır.\n\n**Kartlardaki adımların doğru sıralaması aşağıdakilerden hangisidir?**",
["2 - 4 - 1 - 5 - 3","4 - 2 - 1 - 5 - 3","2 - 4 - 5 - 3 - 1","2 - 1 - 4 - 5 - 3"],
[None,"Gen bakteriye eklenmeden önce insan hücresinden çıkarılmalıdır; 2, 4'ten önce gelir.",
 "İnsülin saflaştırılıp hastalara verilmesi sürecin son adımıdır; 1 numaralı çoğalma adımı bundan sonra gelemez.",
 "Gen bakteriye eklenmeden bakteriler çoğalırken gen aktarılamaz; 4, 1'den önce gelir."],
"Önce insan hücresinden insülin geni çıkarılır (2) ve bir bakterinin DNA'sına eklenir (4). Bakteriler çoğalırken gen de yeni bakterilere aktarılır (1); geni taşıyan çok sayıda bakteri insan insülini üretir (5). Üretilen insülin saflaştırılıp hastalara verilir (3). Bu uygulama, genetik mühendisliğinin biyoteknolojide ilaç üretimi için nasıl kullanıldığını gösterir.","P02")
# 3
GEM["P03"]=("""Four panels side by side, each showing one adult sheep (or lamb) in plain side view standing on a grass ground strip, same drawing style. Panel 1: a sheep with an all-white face and white legs (Finn Dorset type); a small circular zoom inset shows a single udder (body) cell with its nucleus highlighted. Panel 2: a sheep with a distinctly black face and black legs (Scottish Blackface type); a small inset shows an egg cell with its nucleus being removed by a thin glass needle. Panel 3: another black-faced sheep, slightly larger, standing calmly (surrogate mother), with a small inset showing an early embryo. Panel 4: a young lamb with an all-white face and white legs, clearly resembling panel 1. No text, no numbers, no arrows.""",["A","B","C","Dolly"])
q("neden_sonuc","görselli","kolay",
"Bilim insanları 1996'da A koyununun meme hücresinden aldıkları çekirdeği, çekirdeği çıkarılmış B koyununa ait yumurta hücresine yerleştirdi. Gelişmeye başlayan embriyo C koyununun rahmine yerleştirildi ve Dolly adlı kuzu doğdu.\n\n**Fotoğraflara göre Dolly'nin görünüşünün A koyununa benzemesinin nedeni hangisidir?**",
["Kalıtsal bilgiyi taşıyan çekirdek A koyunundan alınmıştır.","Dolly'yi C koyunu doğurmuş ve beslemiştir.",
 "Yumurta hücresi B koyunundan alınmıştır.","Dolly, A ile B koyunlarının çiftleşmesiyle oluşmuştur."],
[None,"C koyunu taşıyıcı annedir; Dolly'ye kalıtsal bilgi aktarmamıştır, üstelik C siyah yüzlüdür.",
 "B'nin yumurtasının çekirdeği çıkarılmıştır; B siyah yüzlüdür ve Dolly ona benzemez.",
 "Klonlamada çiftleşme yoktur; Dolly tek bir koyunun çekirdeğinden gelişmiştir."],
"Fotoğraflarda A koyunu beyaz yüzlü, B ve C koyunları siyah yüzlüdür; Dolly ise beyaz yüzlüdür. Kalıtsal bilgiyi taşıyan DNA hücrenin çekirdeğindedir ve çekirdek A koyununun meme hücresinden alınmıştır. B koyunundan yalnız çekirdeği çıkarılmış yumurta, C koyunundan ise rahim kullanılmıştır. Bu nedenle Dolly, A koyununun genetik kopyası (klonu) olarak ona benzer.","P03")
# 4
q("karsilastirma","uzun şıklı","orta",
"Bir çiçek firmasında iki ekip mavi gül elde etmeye çalışıyor. Birinci ekip yirmi yıl boyunca bütün gül çeşitlerini birbiriyle çaprazlıyor ama hiç mavi çiçek alamıyor. İkinci ekip, menekşede mavi renk maddesi ürettiren geni gül hücrelerine yerleştiriyor ve birkaç yılda mavimsi güller elde ediyor.\n\n**Birinci ekibin sonuç alamamasının nedeni aşağıdakilerden hangisi olabilir?**",
["Çaprazlanan gül çeşitlerinin hiçbirinde mavi renk maddesi ürettiren gen bulunmuyordu.",
 "Çaprazlama yoluyla ebeveynlerin çiçek rengi yavru güllere aktarılamıyordu.",
 "Yirmi yıl, çaprazlamadan çıkan güllerin çiçek açması için yeterli değildi.",
 "Çaprazlanan güllerin yavruları, ana bitkinin genetik kopyası olarak gelişiyordu."],
[None,"Çiçek rengi genlerle yavrulara geçer; ıslahta yeni renkler zaten bu yolla elde edilir.",
 "Güller birkaç yılda çiçek açar; yirmi yılda birçok kuşak yetiştirilip seçilebilir.",
 "Genetik kopya klonlamayla oluşur; çaprazlamada yavru iki ebeveynden de gen alır."],
"Islahta yalnız birbiriyle çaprazlanabilen canlılarda zaten bulunan genler yeni birleşimlerle bir araya gelir. Hiçbir gülde mavi renk maddesi ürettiren gen yoksa kaç kuşak geçerse geçsin mavi gül elde edilemez. İkinci ekip bu geni başka bir türden, menekşeden aktardığı için sonuca ulaşmıştır. C seçeneği başarısızlığı yanlış biçimde zamana bağlar.",kurgu="KG1")
# 5
CIZ["P05"]=cizgi2([0,2,4,6,8,10],[[6.4,5.6,4.7,4.1,3.7,3.5],[6.4,6.4,6.3,6.3,6.3,6.2]],["1. kavanoz","2. kavanoz"],"Geçen süre (gün)","Kavanozdaki suyun pH değeri",ylim=(0,7.5),gen=(5.4,3))
q("veri_yorumlama","grafikli","kolay",
"Lahana yapraklarında doğal olarak bulunan bazı bakteriler, turşu kurulurken şekeri aside dönüştürür. Nuray Hanım iki kavanoza eşit miktarda lahana, su ve tuz koyuyor; 2. kavanoza koyacağı lahanayı önce uzun süre kaynatıyor. pH değeri küçüldükçe suyun asitliği artmaktadır.\n\n**Kavanozlardaki pH değişimi hangi çıkarımı destekler?**",
["Turşunun ekşimesi için lahanadaki bakterilerin canlı olması gerekir.",
 "Kaynatma, lahanadaki bakterilerin daha hızlı asit üretmesini sağlar.",
 "Kavanozların asitliğini artıran etken, suya eklenen tuzdur.",
 "On günün sonunda iki kavanozdaki su aynı ölçüde asitli olmuştur."],
[None,"2. kavanozda pH neredeyse hiç düşmemiştir; kaynatma asit üretimini hızlandırmamış, durdurmuştur.",
 "İki kavanozda da eşit tuz vardır; asitlik tuzdan artsaydı pH ikisinde de düşerdi.",
 "10. günde 1. kavanozun pH'ı yaklaşık 3,5, 2. kavanozunki yaklaşık 6,2'dir; asitlikleri eşit değildir."],
"1. kavanozda pH 6,4'ten 3,5'e düşmüş, yani su asitlenmiştir. 2. kavanozda pH 6,4'ten yalnız 6,2'ye inmiştir. İki kavanozun tek farkı lahananın kaynatılmasıdır; kaynatma bakterileri öldürdüğü için asit oluşmamıştır. Demek ki turşu yapımı canlı bakterilere dayanan bir biyoteknoloji uygulamasıdır. B seçeneği grafikteki eğrileri birbiriyle karıştırır.","P05",
kurgu="KG18",islev="Öğrenci iki kavanozdaki pH değişimi bilgisini yalnız görselden alır.")
# 6
GEM["P06"]=("""Three panels side by side showing the steps of cleft grafting on a young apple tree, textbook illustration, side view. Panel 1: on the left, a wild apple rootstock tree cut off flat at knee height, with strong healthy roots visible in a cut-away of the soil; small sour green wild apples shown in a small circle beside it to indicate its own fruit; on the right, a short scion twig with two buds taken from a cultivated tree bearing large red apples (a small red apple shown in a circle beside the twig). Panel 2: the scion twig inserted into a split in the cut rootstock and tightly wrapped with grafting tape. Panel 3: a few years later: the same tree with the wild rootstock trunk at the bottom and new branches growing from the scion, bearing large red apples. No text, no numbers, no arrows.""",["1","2","3"])
q("neden_sonuc","görselli","kolay",
"Ziraat mühendisi Okan Bey, bahçesindeki yabani elma fidanını kesip üzerine kırmızı elma veren bir ağaçtan aldığı dalı aşılıyor. Aşılama adımları ve birkaç yıl sonraki ağaç fotoğraflardaki gibidir.\n\n**Aşılanan daldan gelişen dalların verdiği meyvelerin kırmızı elma olmasının nedeni hangisidir?**",
["Bu dalların hücreleri, kalemin alındığı kırmızı elma ağacının genlerini taşır.",
 "Yabani elma anacının genleri kaleme geçerek meyveyi değiştirmiştir.",
 "Aşılama bandı, dalın genlerini değiştirerek kırmızı elma oluşturmuştur.",
 "Anacın kökleri kırmızı elma yapımı için gerekli genleri üretmiştir."],
[None,"Fotoğrafta anacın kendi meyvesi küçük, yeşil ve ekşidir; aşılanan dallar ona benzemez. Anaç ile kalem arasında gen aktarımı olmaz.",
 "Bant yalnız kalemle anacın kaynaşmasını sağlar; genleri değiştirmez.",
 "Kökler su ve mineral sağlar; gen üretmez ve meyvenin özelliklerini belirlemez."],
"Aşılamada bir ağaçtan alınan dal (kalem), başka bir bitkinin gövdesine (anaç) yerleştirilir ve iki doku kaynaşır. Kalemden gelişen dalların hücreleri kalemin alındığı kırmızı elma ağacının genlerini taşıdığı için bu dallar kırmızı elma verir. Anaç ise kök sistemiyle su ve mineral sağlar; fotoğraftaki küçük, yeşil yabani elma özelliklerini dallara aktarmaz.","P06")
# 7
q("hata_bulma","bağlam","zor",
"Kalıtsal bir kan hastalığı olan bir hastaya gen tedavisi uygulanıyor. Hastanın kemik iliğinden alınan kök hücrelere hastalığa yol açan genin sağlam kopyası aktarılıyor ve hücreler yeniden hastaya veriliyor. Bir gazetede bu haberle ilgili şu cümle yer alıyor: \"Tedavi başarılı olursa hastanın gelecekte doğacak bütün çocukları da sağlam geni taşıyacak.\"\n\n**Gazetedeki cümlenin hatası nedir?**",
["Sağlam gen üreme hücrelerine değil, kemik iliği hücrelerine aktarıldığı için çocuklara geçmesi beklenmez.",
 "Gen tedavisinde hatalı gen sağlam genle değiştirilemez; yalnız ilaç verilir.",
 "Gen tedavisi yalnız bitkilerde uygulanabilen bir yöntemdir.",
 "Sağlam gen hastanın bütün hücrelerine birden aktarıldığı için yalnız erkek çocuklara geçer."],
[None,"Gen tedavisinin amacı tam da hatalı genin işlevini sağlam bir kopyayla karşılamaktır.",
 "Gen tedavisi insanlarda bazı kalıtsal hastalıklar için uygulanan bir yöntemdir.",
 "Sağlam gen yalnız kemik iliği hücrelerine aktarılmıştır; çocukların cinsiyetiyle ilgisi yoktur."],
"Haberde sağlam gen hastanın kemik iliği kök hücrelerine aktarılmıştır; bunlar vücut hücreleridir. Yavrulara aktarılan genler üreme hücrelerindeki genlerdir; hastanın üreme hücrelerinde hatalı gen değişmeden kalır. Bu nedenle tedavi hastayı iyileştirse bile sağlam genin çocuklara geçmesi beklenmez. Gen tedavisi, hastalığa yol açan hatalı genin yerine sağlam genin hedef hücrelere aktarılmasıdır.")
# 8
CIZ["P08"]=kartlar([("1","Bir yemek kitabına, başka bir kitaptan alınan tek bir tarif sayfası eklemek"),("2","En lezzetli kekleri seçip tariflerini yıllar boyunca birleştirerek yeni tarifler geliştirmek"),
                    ("3","Bir tarif kitabının tıpatıp aynısını fotokopiyle çoğaltmak"),("4","Kitaptaki hatalı yazılmış bir tarif sayfasını çıkarıp yerine doğrusunu koymak")],ncol=2,w=32,kw=2.85)
q("model_benzetme","görselli","orta",
"Biyoloji öğretmeni Saadet Hanım, bir canlının genetik yapısını bir yemek kitabına benzetiyor ve biyoteknoloji yöntemlerini dört benzetmeyle anlatıyor.\n\n**Saadet Hanım'ın benzetmelerinden hangisi gen tedavisine karşılık gelir?**",
["4","1","2","3"],
[None,"Başka kitaptan bir sayfa eklemek, başka bir canlıdan gen aktarılmasına (gen aktarımı) karşılık gelir.",
 "En iyileri seçip yıllar boyunca birleştirmek ıslaha karşılık gelir.",
 "Kitabın tıpatıp aynısını çoğaltmak klonlamaya karşılık gelir."],
"Modelde yemek kitabı canlının genetik yapısını, sayfalar genleri temsil eder. Gen tedavisinde hastalığa yol açan hatalı genin işlevi sağlam bir genle karşılanır; bu, hatalı tarif sayfasının çıkarılıp yerine doğrusunun konmasına benzer (4). 1. benzetme gen aktarımını, 2. benzetme ıslahı, 3. benzetme klonlamayı temsil eder.","P08")
# 9
CIZ["P09"]=agac(["Genetik mühendisliği, genlere doğrudan müdahale eder.",
 "Islahta farklı türler arasında gen aktarılır.",
 "Yoğurt yapımı bir genetik mühendisliği uygulamasıdır.",
 "DNA parmak izi, kişilerin belirlenmesinde kullanılır.",
 "     ?     ",
 "Peynir yapımı biyoteknolojidir.",
 "Klonlanan canlı yumurtayı veren canlıya benzer."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P09",kurgu="KG9",
 k="Gen bankasının ziyaretçi defterinde yarım kalmış bir ağaç etkinliği var; bir kutusu silinmiş. Defterin son sayfasındaki notta, hiç yanılmayan ziyaretçinin 4. çıkışa vardığı yazıyor.\n\n**Silinen kutuda aşağıdaki ifadelerden hangisi yazıyor olabilir?**",
 s=["İnsülin üreten bakteri geliştirmek bir ıslah çalışmasıdır.",
 "Gen aktarımıyla böceklere dayanıklı mısır elde edilebilir.",
 "Gen tedavisi, hatalı genin etkisini gidermeyi amaçlar.",
 "Klon canlı, çekirdeği veren canlıyla aynı genleri taşır."],
 cel=[None,
 "Gen aktarımıyla böceklere dayanıklı bitkiler geliştirilmiştir; ifade doğru olduğundan yol 3. çıkışa gider.",
 "Gen tedavisinin amacı doğru anlatılmıştır; hiç yanılmayan ziyaretçi D okunu izlerdi.",
 "Kalıtsal bilgiyi çekirdek taşır; doğru olan bu ifade ziyaretçiyi 4. çıkışa götürmez."],
 coz="4. çıkışa D, Y, Y yoluyla varılır. Genetik mühendisliği genlere doğrudan müdahale eder (D); ıslahta farklı türler arasında gen aktarılmaz (Y). Silinen kutuda da Y denmiştir, yani ifade yanlıştır. Bakteriye insülin geni aktarmak ıslah değil gen aktarımıdır; yanlış olan ifade budur.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))
# 10
CIZ["P10"]=dy_tablo(["Biyoteknoloji, canlılardan yararlanarak insanlar için ürün ve hizmet üretilmesidir.","Islahta istenen sonuç genellikle tek bir kuşakta elde edilir.",
                     "Aşılamada kalemden gelişen dallar, kalemin alındığı bitkinin meyvesini verir.","Gen aktarımıyla bakterilere insan proteinleri ürettirilebilir.","Klonlamada iki canlının genleri karıştırılır."])
q("dy_dizisi","tablolu","orta",
"Konu tekrarı yapan Pınar, biyoteknolojiyle ilgili beş ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendirecektir.\n\n**İfadeleri doğru değerlendiren Pınar'ın yukarıdan aşağıya yazacağı sıra hangisidir?**",
["D - Y - D - D - Y","D - D - D - D - Y","D - Y - Y - D - Y","D - Y - D - Y - D"],
[None,"Islahta istenen özellikler kuşaklar boyunca seçilip çaprazlanarak elde edilir; 2. ifade yanlıştır.",
 "Kalemden gelişen dallar kalemin alındığı bitkinin genlerini taşır; 3. ifade doğrudur.",
 "Gen aktarımıyla bakterilere insülin gibi insan proteinleri ürettirilir; klonlamada ise genler karıştırılmaz."],
"1. ifade biyoteknolojinin tanımıdır (D). 2. ifade yanlıştır; ıslah birçok kuşak sürer (Y). 3. ifade doğrudur; meyvenin özelliklerini kalem belirler (D). 4. ifade doğrudur; insülin bu yolla üretilir (D). 5. ifade yanlıştır; klonlamada tek bir canlının genetik kopyası elde edilir, genler karıştırılmaz (Y). Sıra D - Y - D - D - Y olur.","P10")
# 11
q("olumsuz_kok","bağlam","kolay",
"Bir tarım müzesinde \"Genlere dokunmadan\" adlı bir köşe hazırlanıyor. Bu köşede, insanların canlılardan genlerini doğrudan değiştirmeden yararlandığı uygulamalar tanıtılacaktır. Görevliye dört ürünün bilgi kartı veriliyor.\n\n**Hangi ürünün bu köşede tanıtılması uygun <u>değildir</u>?**",
["Bir toprak bakterisinin böcek öldürücü maddesini kendi yapraklarında üretebilen patlıcan","En iri taneli başakları her yıl tohumluğa ayrılarak taneleri irileştirilen buğday","Beğenilen bir asmanın kesilen dalları köklendirilerek çoğaltılan üzüm fidanları","Önceki yoğurttan alınan bir kaşık maya süte katılarak hazırlanan yoğurt"],
[None,"Burada yalnız istenen özellikteki bitkiler seçilmiştir; bu ıslahtır, genlere doğrudan dokunulmamıştır.",
 "Dalla çoğaltmada yeni bitki ana bitkinin genetik kopyasıdır; hiçbir gen eklenmemiş ya da değiştirilmemiştir.",
 "Mayadaki bakteriler sütü olduğu gibi yoğurda dönüştürür; bakterinin de sütün de genleri değiştirilmemiştir."],
"Bir bitki, bakteriye özgü bir maddeyi ancak o maddeyi ürettiren gen kendisine aktarılırsa üretebilir. Bu nedenle patlıcan bir gen aktarımı, yani genetik mühendisliği ürünüdür ve köşenin konusuna uymaz. Tohumluk seçme, dal köklendirme ve mayalama ise genlere doğrudan müdahale edilmeyen uygulamalardır. B seçeneğini işaretleyen öğrenci, ıslahı gen aktarımıyla karıştırır.",kurgu="KG3")
# 12
CIZ["P12"]=diyalog([("Ali","Her biyoteknoloji uygulaması aynı zamanda bir genetik mühendisliği uygulamasıdır."),
                    ("Ceyda","Genetik mühendisliği, biyoteknolojinin kullandığı yöntemlerden biridir."),
                    ("Doruk","Peynir yapımında canlılar kullanıldığı için peynir yapımı da bir biyoteknoloji uygulamasıdır.")])
q("gorus_degerlendirme","görselli","orta",
"Fen kulübünde \"Biyoteknoloji ile genetik mühendisliği arasındaki ilişki\" tartışılıyor. Üç öğrencinin görüşü panoya not edilmiştir.\n\n**Hangi öğrencilerin görüşleri doğrudur?**",
["Ceyda ve Doruk","Yalnız Ceyda","Ali ve Doruk","Ali ve Ceyda"],
[None,"Doruk da haklıdır; peynir yapımında bakterilerden yararlanılır, bu geleneksel biyoteknolojidir.",
 "Ali'nin görüşü yanlıştır; yoğurt, peynir gibi uygulamalar biyoteknolojidir ama genetik mühendisliği değildir.",
 "Ali, biyoteknoloji ile genetik mühendisliğini aynı şey sanmıştır; genetik mühendisliği biyoteknolojinin bir parçasıdır."],
"Biyoteknoloji, canlılardan yararlanarak ürün ve hizmet üretmektir; genetik mühendisliği ise canlıların genlerine doğrudan müdahale eden ve biyoteknolojinin kullandığı yöntemlerden biridir (Ceyda doğru). Peynir yapımında bakterilerden yararlanıldığı için bu bir biyoteknoloji uygulamasıdır (Doruk doğru). Ali'nin görüşü yanlıştır; her genetik mühendisliği uygulaması biyoteknolojidir ama her biyoteknoloji uygulaması genetik mühendisliği değildir.","P12")
# 13
CIZ["P13"]=tab(["Tarla","Mısır","Böcek ilacı","Zararlı böceklerin verdiği hasar (%)","Verim (kg/dekar)"],
   [["1","Normal mısır","Kullanılmadı","40","500"],["2","Normal mısır","Kullanıldı","10","800"],["3","Böceklere dayanıklılık geni aktarılmış mısır","Kullanılmadı","8","820"]],w=[6,22,11,14,10])
q("veri_yorumlama","tablolu","zor",
"Bir tarım enstitüsü, bir bakteriden alınan ve zararlı böceklere karşı koruma sağlayan bir geni mısıra aktarıyor. Ardından aynı toprak ve sulama koşullarındaki üç tarlada deneme yapıyor.\n\n**Tablodaki verilere göre hangisi söylenebilir?**",
["Gen aktarılmış mısır, böcek ilacı kullanılmadan da ilaçlanan normal mısıra yakın verim vermiştir.",
 "Gen aktarılmış mısırda verim, ilaç kullanılmadığı için en düşük düzeydedir.",
 "Normal mısıra böcek ilacı uygulamak verimi değiştirmemiştir.",
 "Aktarılan gen mısırın verimini düşürüp böcek hasarını artırmıştır."],
[None,"3. tarlanın verimi 820 kg/dekarla en yüksektir.",
 "İlaç uygulanan normal mısırda (2) verim 500'den 800 kg/dekara çıkmıştır.",
 "Gen aktarılmış mısırda böcek hasarı en düşük (%8), verim en yüksektir."],
"Tabloda ilaçsız normal mısırda (1) böcek hasarı %40, verim 500 kg/dekardır; ilaç kullanılınca (2) hasar %10'a iner, verim 800 kg/dekara çıkar. Gen aktarılmış mısırda (3) ilaç kullanılmadığı hâlde hasar %8, verim 820 kg/dekardır. Buna göre aktarılan gen, mısırı böceklere karşı korumuş ve ilaçlanan normal mısıra yakın verim sağlamıştır.","P13")
# 14
CIZ["P14"]=kartlar([("K","Gen aktarılmış ve aktarılmamış pirinçleri aynı tuzlu toprakta, aynı sulama ve ışıkla yetiştirip verimleri karşılaştırmak"),
                    ("L","Yalnız gen aktarılmış pirinçleri tuzlu toprakta yetiştirip verimini ölçmek"),
                    ("M","Gen aktarılmış pirinçleri tuzlu, aktarılmamışları normal toprakta yetiştirip verimleri karşılaştırmak"),
                    ("N","Gen aktarılmış ve aktarılmamış pirinçleri tuzlu toprakta, ancak birini sık, ötekini seyrek sulayarak yetiştirmek")],ncol=2,w=34,kw=2.85)
q("deney_tasarimi","görselli","zor",
"Bir araştırma ekibi, tuzlu topraklarda yetişebilen bir bitkiden aldığı bir geni pirince aktarıyor. Ekip, bu genin pirince tuzlu toprakta yetişebilme özelliği kazandırıp kazandırmadığını sınamak için dört plan tartışıyor.\n\n**Ekibin sorusunu yanıtlamaya en uygun plan hangisidir?**",
["K","L","M","N"],
[None,"Karşılaştırma yapılacak bir grup olmadığı için verimin genden kaynaklanıp kaynaklanmadığı anlaşılamaz.",
 "Toprak da değiştiği için verim farkının genden mi topraktan mı kaynaklandığı ayırt edilemez.",
 "Sulama da farklı olduğu için iki değişken birlikte değişmiştir."],
"Genin etkisini sınamak için gen aktarılmış ve aktarılmamış bitkiler aynı tuzlu koşullarda yetiştirilmeli, diğer koşullar sabit tutulmalıdır. K planında tek fark genin aktarılıp aktarılmamasıdır; tuzlu toprak, sulama ve ışık aynıdır. Gen aktarılmış pirinçlerin verimi belirgin biçimde yüksek çıkarsa gen işe yaramış demektir. M planı iki grubu karşılaştırsa da toprağı da değiştirdiği için en güçlü çeldiricidir.","P14")
# 15
q("karar_tasarim","uzun şıklı","orta",
"Bir çocuk hastanesinde, tek bir gendeki hatadan kaynaklanan kalıtsal bir bağışıklık hastalığı tanısı konmuş bir hasta için tedavi seçenekleri değerlendiriliyor. Doktorlar hastalığın nedenini ortadan kaldırmaya yönelik bir yöntem arıyor.\n\n**Doktorların amacına en uygun biyoteknolojik yöntem hangisidir?**",
["Gen tedavisi; çünkü hatalı genin işlevini hasta hücrelere aktarılan sağlam bir genle karşılamayı amaçlar.",
 "Klonlama; çünkü hastanın genetik kopyası oluşturularak hastalık ortadan kaldırılır.",
 "Islah; çünkü hastanın ailesindeki sağlıklı bireyler seçilerek hastalık tedavi edilir.",
 "Aşılama; çünkü hastanın dokusuna sağlıklı bir kişiden doku eklenerek genleri değiştirilir."],
[None,"Hastanın klonu aynı hatalı geni taşır; klonlama hastalığı ortadan kaldırmaz.",
 "Islah istenen bireylerin seçilip çaprazlanmasıdır; hasta bir kişiyi tedavi eden bir yöntem değildir.",
 "Aşılama bitkilerde dal ile gövdenin birleştirilmesidir; insan hastalıklarının tedavisinde kullanılan bir gen yöntemi değildir."],
"Hastalık tek bir gendeki hatadan kaynaklandığı için, nedeni ortadan kaldırmaya yönelik yöntem hatalı genin işlevini sağlam bir genle karşılamaktır. Gen tedavisinde sağlam gen, hastanın ilgili hücrelerine aktarılır ve hücreler eksik olan maddeyi üretmeye başlar. Klonlama, ıslah ve aşılama bir hastanın hatalı genini düzeltmeye yönelik yöntemler değildir.")
# 16
GEM["P16"]=("""Two panels side by side showing the same small laboratory aquarium photographed under two lighting conditions. Each aquarium contains two small striped zebrafish swimming side by side: the LEFT fish of each pair is an ordinary zebrafish with silver and dark blue stripes; the RIGHT fish of each pair is a genetically modified zebrafish. Panel 1 (normal white room light): both fish look similar, the right fish only slightly greenish. Panel 2 (dark room, aquarium lit with a blue lamp): the left ordinary fish is barely visible and dark, while the right fish glows bright fluorescent green all over its body. A small jellyfish is drawn in a circular inset in the corner of panel 2, also glowing green. No text, no numbers.""",["Normal ışık","Mavi ışık"])
q("neden_sonuc","görselli","orta",
"Bir araştırma laboratuvarında, ışık saçabilen bir denizanası türünden alınan bir gen, zebra balığı yumurtalarına aktarılıyor. Bu yumurtalardan gelişen balıklar, normal bir balıkla birlikte farklı ışıklarda fotoğraflanıyor.\n\n**Fotoğraflardaki parlamaya ilişkin hangi açıklama doğrudur?**",
["Parlama gen aktarımıyla kazandırılmıştır; gen balığın DNA'sına yerleştiği için yavrularına da geçebilir.",
 "Parlama ıslahla kazandırılmıştır; balıklar parlak olanlar seçilerek çiftleştirilmiştir.",
 "Parlama mavi ışığın balığın derisinde oluşturduğu geçici bir değişikliktir.",
 "Parlama gen aktarımıyla kazandırılmıştır ama yapay olduğu için yavrulara asla geçmez."],
[None,"Balıklarda doğal olarak parlama özelliği yoktur; denizanasından gen aktarılmıştır, bu ıslah değildir.",
 "Aynı mavi ışıkta normal balık parlamamaktadır; parlama ışıktan değil, aktarılan genden kaynaklanır.",
 "Gen döllenmiş yumurtaya aktarıldığı için balığın üreme hücreleri de geni taşır; yavrulara geçebilir."],
"İkinci fotoğrafta mavi ışık altında yalnız gen aktarılmış balık yeşil parlamakta, normal balık parlamamaktadır; parlamanın nedeni ışık değil, denizanasından aktarılan gendir. Gen yumurta aşamasında aktarıldığı için balığın bütün hücreleri, üreme hücreleri de dahil, bu geni taşır ve gen yavrulara geçebilir. Bu uygulama, farklı türler arasında gen aktarımına bir örnektir.","P16")
# 17
GEM["P17"]=("""Four panels side by side, textbook illustration of vegetables on a plain light background, drawn at similar size. Panel 1: a wild cabbage plant growing on a rocky sea cliff: a loose, small plant with scattered bluish-green leaves and a few small yellow flowers. Panel 2: a round, tightly packed head of green cabbage with large overlapping leaves. Panel 3: a broccoli head with a thick stalk and many dense green flower buds. Panel 4: a cauliflower head with a dense white curd surrounded by green leaves. No text, no numbers, no arrows.""",["Yabani lahana","Lahana","Brokoli","Karnabahar"])
q("karsilastirma","görselli","kolay",
"Bir tarım müzesindeki panoda dört bitki yan yana sergilenmiştir. Rehber, sağdaki üç sebzenin yüzyıllar boyunca soldaki yabani bitkiden elde edildiğini; bir grup çiftçinin yaprakları iri olanları, diğerlerinin çiçek tomurcukları sık olanları seçerek çoğalttığını anlatıyor.\n\n**Panodaki sebzelerin elde edilmesinde kullanılan yöntem ve bu yöntemin özelliği hangi seçenekte doğru verilmiştir?**",
["Islah; istenen özellikleri taşıyan bitkiler kuşaklar boyunca seçilip çoğaltılmıştır.",
 "Gen aktarımı; yabani bitkiye başka türlerden genler aktarılmıştır.",
 "Klonlama; yabani bitkinin tıpatıp aynısı olan bitkiler üretilmiştir.",
 "Aşılama; yabani bitkinin gövdesine farklı sebzelerin dalları eklenmiştir."],
[None,"Yüzyıllar önce gen aktarımı yapılamıyordu; rehber bitkilerin seçilerek çoğaltıldığını söylemektedir.",
 "Panodaki sebzeler yabani bitkiden ve birbirinden çok farklıdır; klonlar atalarının aynısı olurdu.",
 "Sebzeler ayrı bitkilerdir; bir gövdeye dal eklenerek elde edilmemiştir."],
"Fotoğraflarda yabani lahananın küçük ve seyrek yapraklı olduğu, lahananın sık ve iri yapraklı, brokoli ile karnabaharın ise iri çiçek tomurcuklu olduğu görülür. Bu farklı sebzeler, çiftçilerin farklı özellikleri taşıyan bitkileri kuşaklar boyunca seçip çoğaltmasıyla elde edilmiştir; bu yönteme ıslah denir. Islahta genlere doğrudan müdahale edilmez ve sonuç uzun sürede alınır.","P17")
# 18
q("neden_sonuc","bağlam","kolay",
"Hepatit B aşısı üretilirken virüsün dış yüzündeki tek bir proteini ürettiren gen, ekmek mayasına benzer bir maya hücresine aktarılır. Mayalar tanklarda çoğaltılır, ürettikleri protein ayrılıp saflaştırılır ve aşı olarak kullanılır. Vücut bu proteini tanıyarak virüse karşı hazırlanır.\n\n**Bu aşının kişiyi hepatit B hastası yapmamasının nedeni hangisidir?**",
["Aşıda virüsün kendisi değil, yalnız bir parçası bulunur.",
 "Aşıdaki maya hücreleri vücuda giren virüsleri yok eder.",
 "Aşıdaki virüsler tanklarda çoğalırken zayıflamıştır.",
 "Aşıdaki gen, kişinin bütün hücrelerine yerleşir."],
[None,"Aşıda maya hücresi yoktur, protein saflaştırılmıştır; virüse karşı savunmayı vücudun kendisi yapar.",
 "Tanklarda virüs değil maya çoğaltılır; mayaya virüsün yalnız bir geni aktarılmıştır.",
 "Gen kişiye değil maya hücresine aktarılmıştır; kişiye verilen yalnız saflaştırılmış proteindir."],
"Mayaya virüsün bütün genleri değil, yalnız bir proteinini ürettiren gen aktarılmıştır. Bu nedenle tankta virüs oluşmaz, yalnız o protein üretilir. Protein tek başına çoğalamaz ve hastalık yapamaz; ama vücudun virüsü tanımasını sağlar. C seçeneği, tankta virüsün çoğaltıldığını sanan öğrencinin çeldiricisidir. Bu yöntem bir gen aktarımı uygulamasıdır.",kurgu="KG17")
# 19
CIZ["P19"]=tab(["Ağaç","Anaç","Kalemin alındığı ağaç","Ağacın boyu (m)","Meyve"],
   [["1","Yabani elma (ekşi, yeşil)","Kırmızı tatlı elma","5","Kırmızı, tatlı"],["2","Yabani elma (ekşi, yeşil)","Sarı mayhoş elma","5","Sarı, mayhoş"],["3","Bodur elma (ekşi, yeşil)","Kırmızı tatlı elma","2","Kırmızı, tatlı"]],w=[5,17,15,8,11])
q("hipotez_sinama","öncüllü","zor",
"Bir fidanlıkta farklı anaçlara farklı kalemler aşılanarak yetiştirilen elma ağaçları birkaç yıl sonra incelenmiş ve sonuçlar tabloya yazılmıştır. Stajyer öğrenciler üç hipotez kuruyor:\n\nI. Aşılı ağacın meyvesinin özelliklerini kalemin alındığı ağaç belirler.\nII. Anaç, aşılı ağacın boyunu etkileyebilir.\nIII. Aşılı ağacın meyve rengini anaç belirler.\n\n**Tablodaki veriler bu hipotezlerden hangilerini destekler?**",
ONC,["II de desteklenir; aynı kalemle farklı anaçlarda (1 ve 3) ağaç boyları farklıdır.",None,"III çürütülür; aynı anaçta (1 ve 2) farklı renkte meyveler oluşmuştur.",
     "III'ü destekleyen bir veri yoktur; ayrıca I de desteklenir."],
"I için 1 ve 2. ağaçlara bakılır: anaç aynı, kalem farklıdır ve meyveler kalemin alındığı ağacın meyvesine benzer; 1 ve 3. ağaçlarda anaç farklı, kalem aynıdır ve meyveler aynıdır (I desteklenir). II için 1 ve 3. ağaçlar karşılaştırılır: aynı kalemle bodur anaçtaki ağaç 2 m, yabani anaçtaki 5 m'dir (II desteklenir). Anaçların kendi meyveleri ekşi ve yeşildir ama aşılı ağaçlarda bu renk görülmemiştir; III çürütülür.","P19",sira=True,dogru="I ve II")
# 20
CIZ["P20"]=cubuk2(["2000","2002","2004","2006","2008","2010"],[[12,9,6,4,3.5,3]],[""],"Böcek ilacı kullanımı (kg/hektar)",ylim=(0,14),gen=(5.4,3),xl="Yıl (2002'den sonra gen aktarılmış pamuk ekiliyor)")
q("veri_yorumlama","grafikli","orta",
"Bir ülkede 2002 yılından itibaren, zararlı tırtıllara karşı koruma sağlayan bir gen aktarılmış pamuk çeşidi ekilmeye başlanıyor. Tarım bakanlığı, pamuk tarlalarında hektar başına kullanılan böcek ilacı miktarını temsilî verilerle grafikteki gibi yayımlıyor.\n\n**Grafiğe göre hangi çıkarım yapılabilir?**",
["Gen aktarılmış çeşidin ekildiği yıllarda ilaç kullanımı azalmış ama sona ermemiştir.",
 "Gen aktarılmış çeşit ekilince tarlalarda böcek ilacı kullanmaya gerek kalmamıştır.",
 "İlaç kullanımı 2002'den sonra her iki yılda eşit miktarda azalmıştır.",
 "Aktarılan gen, tırtılların yanında pamuktaki bütün böcekleri de yok etmiştir."],
[None,"2010'da hâlâ hektar başına 3 kg ilaç kullanılmıştır; kullanım azalmış ama bitmemiştir.",
 "Azalma önce iki yılda 3 kg iken son yıllarda yarım kiloya inmiştir; miktarlar eşit değildir.",
 "Gen yalnız tırtıllara karşı koruma sağlar; grafikte böcek sayılarıyla ilgili bir veri de yoktur."],
"Grafikte böcek ilacı kullanımı 2000'de 12 kg/hektar iken gen aktarılmış pamuğun ekilmeye başlandığı 2002'den sonra azalarak 2010'da 3 kg/hektara inmiştir. Aktarılan gen pamuğu zararlı tırtıllara karşı koruduğu için çiftçilerin ilaç kullanma ihtiyacı azalmıştır. Bu, genetik mühendisliğinin tarımda kullanılmasının bir örneğidir.","P20")
# 21
q("gorus_degerlendirme","bağlam","zor",
"Bir bilim söyleşisinde klonlamayla ilgili soru-cevap bölümünde üç öğrenci şu görüşleri ileri sürüyor:\nEce: \"Klonlanan bir hayvan, kopyalandığı hayvanla aynı yaşta doğar.\"\nFırat: \"Klonlanan hayvanın genleri, çekirdeğini veren hayvanın genleriyle aynıdır.\"\nGül: \"Bir menekşenin yaprağından yeni bir menekşe yetiştirmek de bir tür klonlamadır.\"\n\n**Hangi öğrencilerin görüşleri doğrudur?**",
["Fırat ve Gül","Yalnız Fırat","Ece ve Fırat","Ece ve Gül"],
[None,"Gül de haklıdır; yapraktan gelişen menekşe ana bitkinin genetik kopyasıdır.",
 "Ece'nin görüşü yanlıştır; klon yeni doğan bir bireydir, Dolly çekirdeği veren koyundan yıllarca gençti.",
 "Ece yanılmaktadır; ayrıca Fırat'ın görüşü doğrudur."],
"Klonlamada kalıtsal bilgiyi taşıyan çekirdek tek bir canlıdan alındığı için klonun genleri çekirdeği veren canlınınkiyle aynıdır (Fırat doğru). Yapraktan, çelikten ya da doku parçasından yetiştirilen bitkiler de ana bitkinin genetik kopyasıdır; bu doğal ya da bahçecilikte kullanılan bir klonlamadır (Gül doğru). Klon yeni bir birey olarak doğar ve kopyalandığı canlıdan gençtir; Ece'nin görüşü yanlıştır.")
# 22
CIZ["P22"]=tab(["Örnek","Yöntem"],
   [["Hastalığa dayanıklı buğday çeşitlerinin kuşaklar boyunca çaprazlanması","Islah"],["Armut kaleminin ayva anacına eklenmesi","Aşılama"],
    ["Dolly koyununun elde edilmesi","Gen aktarımı"],["İnsülin üreten bakterilerin elde edilmesi","Gen aktarımı"]],w=[42,14])
q("hata_bulma","tablolu","kolay",
"Burak, biyoteknoloji yöntemlerini örneklerle eşleştirdiği bir tablo hazırlıyor. Öğretmeni tablonun bir satırında hata olduğunu söylüyor.\n\n**Burak'ın tablosunun hangi satırında hata vardır?**",
["Dolly koyununun elde edilmesi","İnsülin üreten bakterilerin elde edilmesi","Armut kaleminin ayva anacına eklenmesi","Buğday çeşitlerinin çaprazlanması"],
[None,"İnsan insülin geni bakteriye aktarıldığı için bu satır doğrudur.",
 "Bir kalemin anaca eklenmesi aşılamadır; satır doğrudur.",
 "İstenen özellikteki bitkilerin çaprazlanması ıslahtır; satır doğrudur."],
"Dolly koyununun elde edilmesinde başka bir canlıdan gen aktarılmamış, bir koyunun vücut hücresinin çekirdeği çekirdeği çıkarılmış bir yumurtaya yerleştirilmiştir; bu bir klonlamadır. Tablodaki diğer satırlar doğrudur: buğday çeşitlerinin çaprazlanması ıslah, armut kaleminin ayva anacına eklenmesi aşılama, insülin üreten bakteriler ise gen aktarımı örneğidir.","P22")
# 23
GEM["P23"]=("""One panel: a plant tissue-culture laboratory shelf under white lamps, side view. On three shelves stand about 18 identical small glass jars with clear jelly-like growth medium at the bottom; in each jar grows one small orchid plantlet, all of the same size and shape with the same leaf form. On the left end of the top shelf stands one large mature orchid plant in a pot with pink-and-white striped flowers (the mother plant), and on a small tray in front of it lie a few tiny tissue pieces cut from its leaf with a scalpel and forceps beside them. A few of the bigger plantlets in the bottom-right jars already show small pink-and-white striped flower buds. No people, no text, no numbers.""",[])
q("deney_yorumlama","görselli","orta",
"Bir süs bitkisi üreticisi, çok beğenilen pembe-beyaz çizgili orkidesinin yaprağından küçük doku parçaları alıyor. Bu parçaları besin içeren kavanozlarda laboratuvar koşullarında yetiştiriyor. Birkaç ay sonra rafların görünüşü fotoğraftaki gibidir.\n\n**Kavanozlardaki orkideler için hangisi söylenebilir?**",
["Hepsi aynı bitkinin hücrelerinden geliştiği için genetik olarak ana bitkinin aynısıdır.",
 "Hepsi farklı bitkilerin çaprazlanmasıyla elde edildiği için farklı renkte çiçek açacaktır.",
 "Kavanozdaki besin, orkidelere ana bitkide olmayan yeni genler kazandırmıştır.",
 "Orkideler başka bir türden gen aktarılarak elde edilmiştir."],
[None,"Doku parçaları tek bir bitkiden alınmıştır; çaprazlama yapılmamıştır. Tomurcuklar da ana bitkiyle aynı desendedir.",
 "Besin, bitkinin büyümesini sağlar; genlerini değiştirmez.",
 "Bu yöntemde başka türden gen aktarılmaz; yalnız ana bitkinin dokusu çoğaltılır."],
"Fotoğrafta kavanozlardaki bütün orkideler aynı büyüklük ve biçimdedir; çiçek tomurcuğu veren birkaç bitkinin tomurcukları da ana bitki gibi pembe-beyaz çizgilidir. Bütün bitkiler tek bir ana bitkinin doku parçalarından geliştiği için genetik olarak onun aynısıdır; bu bir klonlama uygulamasıdır. Bu yöntemle kısa sürede, istenen özellikleri taşıyan çok sayıda bitki elde edilebilir.","P23")
# 24
CIZ["P24"]=tab(["Yöntem","Farklı türden gen kullanılır mı?","Elde edilen birey atasının genetik kopyası mı?","Sonuç alma süresi"],
   [["Islah","Hayır","Hayır (iki atanın özelliklerini taşır)","Uzun (birçok kuşak)"],["Gen aktarımı","Kullanılabilir","Hayır (yeni bir gen eklenir)","Kısa"],["Klonlama","Hayır","Evet","Kısa"]],w=[11,13,22,13])
q("karar_tasarim","tablolu","kolay",
"Bir hayvancılık çiftliğinin sahibi, çiftliğindeki en yüksek süt veren ineğin genetik olarak tıpatıp aynısı olan bir buzağı elde etmek istiyor. Veteriner hekim, üç yöntemin özelliklerini tabloyla anlatıyor.\n\n**Tablodaki bilgilere göre çiftlik sahibinin amacına uygun yöntem hangisidir?**",
["Klonlama","Islah","Gen aktarımı","Islah ve gen aktarımı birlikte"],
[None,"Islahta iki ata çaprazlanır; yavru, ineğin tıpatıp aynısı olmaz ve sonuç uzun sürer.",
 "Gen aktarımında bireye yeni bir gen eklenir; amaç bir kopya elde etmek değildir.",
 "İki yöntem de atanın genetik kopyasını vermez."],
"Çiftlik sahibinin amacı belirli bir ineğin genetik olarak aynısı olan bir buzağıdır. Tabloda elde edilen bireyin atasının genetik kopyası olduğu tek yöntem klonlamadır; sonuç da kısa sürede alınır. Islahta yavrular iki atanın özelliklerini taşır, gen aktarımında ise bireye yeni bir gen eklenir.","P24")
# 25
GEM["P25"]=("""Four panels side by side, flat textbook illustration. Panel 1: a cheese dairy: a large steel vat of milk being stirred, with fresh white cheese blocks on a table beside it. Panel 2: wooden barrels in a cellar with grape bunches on top and a bottle being filled with vinegar from a tap. Panel 3: a house roof covered with dark blue solar panels under a bright sun, with a cable going into the house. Panel 4: a wastewater treatment plant: round open tanks with bubbling brown water; in a circular zoom inset, many tiny bacteria. No people's faces needed, no text, no numbers.""",["1. Peynir","2. Üzüm sirkesi","3. Güneş paneli","4. Atık su arıtma"])
q("olumsuz_kok","görselli","kolay",
"Bir belediyenin \"Bilim ve şehir\" sergisinde dört fotoğraf yer alıyor. Rehber, fotoğraflardan üçünün canlılardan yararlanılarak yapılan biyoteknoloji uygulamalarını gösterdiğini söylüyor.\n\n**Hangi fotoğraftaki uygulama biyoteknolojiye örnek <u>değildir</u>?**",
["3","1","2","4"],
[None,"Peynir yapımında bakteri ve mayalardan yararlanılır; geleneksel biyoteknolojidir.",
 "Sirke, mikroorganizmaların etkisiyle elde edilir; biyoteknoloji uygulamasıdır.",
 "Atık suyun bakterilerle temizlenmesi canlılardan yararlanan bir biyoteknoloji uygulamasıdır."],
"Biyoteknoloji, canlılardan ya da canlıların parçalarından yararlanarak ürün ve hizmet üretilmesidir. 1. fotoğrafta peynir yapımında mikroorganizmalar, 2. fotoğrafta sirke üretiminde mikroorganizmalar, 4. fotoğrafta atık suyun temizlenmesinde bakteriler kullanılmaktadır. 3. fotoğraftaki güneş panelleri ise güneş ışığını elektriğe dönüştürür; bu uygulamada hiçbir canlı kullanılmadığı için biyoteknoloji değildir.","P25")
# 26
CIZ["P26"]=kartlar([("1","Sağlam gen, zararsız hâle getirilmiş bir taşıyıcıyla hastanın hücrelerine aktarılır."),("2","Hastalığa yol açan hatalı gen belirlenir."),
                    ("3","Hastanın hücreleri eksik maddeyi üretmeye başlar."),("4","Hatalı genin sağlam kopyası laboratuvarda hazırlanır."),("5","Hastanın hastalık belirtileri azalır.")],ncol=3,w=22)
q("surec_siralama","görselli","orta",
"Tek bir gendeki hata yüzünden önemli bir maddeyi üretemeyen bir çocuğun ailesi, uygulanacak gen tedavisini bir sağlık dergisinden öğrenmek istiyor. Dergide tedavinin adımları karışık sırada verilmiş beş kartla anlatılmıştır.\n\n**Kartlardaki adımların doğru sıralaması hangisidir?**",
["2 - 4 - 1 - 3 - 5","4 - 2 - 1 - 3 - 5","2 - 1 - 4 - 3 - 5","2 - 4 - 3 - 1 - 5"],
[None,"Hangi genin sağlam kopyasının hazırlanacağı, önce hatalı gen belirlenince anlaşılır.",
 "Gen hastaya aktarılmadan önce laboratuvarda hazırlanmalıdır; 4, 1'den önce gelir.",
 "Hücreler eksik maddeyi ancak sağlam gen kendilerine aktarıldıktan sonra üretebilir."],
"Gen tedavisinde önce hastalığa yol açan hatalı gen belirlenir (2), ardından bu genin sağlam kopyası laboratuvarda hazırlanır (4). Sağlam gen zararsız bir taşıyıcıyla hastanın hücrelerine aktarılır (1); hücreler eksik maddeyi üretmeye başlar (3) ve hastanın belirtileri azalır (5). Gen tedavisi, hastalığın belirtilerini değil nedenini hedef alır.","P26")
# 27
CIZ["P27"]=cizgi2([0,4,8,12,16,20,24],[[1,4,16,60,200,400,420],[0,3,12,45,160,330,350]],["Bakteri sayısı (milyon/mL)","İnsülin miktarı (mg/L)"],"Süre (saat)","Değer",ylim=(0,460),gen=(5.4,3),leg="upper left")
q("veri_yorumlama","grafikli","zor",
"Bir ilaç fabrikasındaki üretim tankına, insan insülin geni aktarılmış az sayıda bakteri konuluyor. Mühendis Gizem Hanım, 24 saat boyunca tanktaki bakteri sayısını ve üretilen insülin miktarını ölçüyor.\n\n**Grafikteki iki eğrinin birlikte artması en iyi hangi bilgiyle açıklanır?**",
["Bakteriler çoğalırken insülin geni de yeni bakterilere aktarıldığından insülin üreten bakteri sayısı artmıştır.",
 "Bakteriler çoğaldıkça insülin genini kaybetmiş, ancak insülin üretimi kendiliğinden artmıştır.",
 "Tanka her saat yeni insülin geni eklendiği için üretim artmıştır.",
 "İnsülin miktarı arttıkça bakterilerin çoğalması yavaşlayıp durmuştur."],
[None,"Gen kaybolsaydı yeni bakteriler insülin üretemez, insülin miktarı bakteri sayısıyla birlikte artmazdı.",
 "Gen başlangıçta bakterilere bir kez aktarılmıştır; çoğalmayla kendiliğinden yeni bakterilere geçer.",
 "Grafiğin son saatlerinde iki eğri de yavaşlar; bu, insülinin çoğalmayı durdurduğunu göstermez, iki eğri birlikte değişmektedir."],
"Grafikte bakteri sayısı 1 milyon/mL'den 420 milyon/mL'ye, insülin miktarı 0'dan 350 mg/L'ye çıkmış ve iki eğri birbirine paralel biçimde artmıştır. İnsülin geni bakterinin DNA'sına yerleştirildiği için bakteri her bölündüğünde gen de yeni bakteriye aktarılır; insülin üreten bakteri sayısı arttıkça üretilen insülin miktarı da artar. 20. saatten sonra iki eğrinin birlikte yavaşlaması tanktaki besinin azalmasıyla açıklanabilir.","P27")
# 28
q("varsayim","bağlam","orta",
"Bir araştırma enstitüsü, bir domates bitkisine soğuğa dayanıklılık sağlayan bir gen aktarıyor. Bu bitkiden alınan dal parçalarını (çelik) toprağa dikerek yeni domates bitkileri yetiştiriyor.\n\n**Gen aktarılmış bitkinin çelikleriyle yetiştirilen yeni bitkiler için aşağıdakilerden hangisi beklenir?**",
["Gen aktarılmış bitkinin genetik kopyası oldukları için soğuğa dayanıklılık genini taşırlar.",
 "Çelikle çoğaltmada genler karıştığı için yeni bitkilerin yarısı geni taşır.",
 "Çelikle çoğaltılan bitkiler aktarılan geni kaybeder ve normal domates olur.",
 "Yeni bitkiler, çeliğin dikildiği toprağın genlerini alır."],
[None,"Çelikle çoğaltmada iki bitkinin genleri karışmaz; yeni bitki ana bitkinin aynısıdır.",
 "Çeliğin hücreleri ana bitkinin hücreleridir; aktarılan gen bu hücrelerde de bulunur.",
 "Topraktan gen alınmaz; toprak yalnız su ve mineral sağlar."],
"Çelikle çoğaltma, bir bitkinin vücut parçasından yeni bir bitki yetiştirmektir; bu yolla elde edilen bitkiler ana bitkinin genetik kopyasıdır, yani klonudur. Gen aktarılmış domatesin hücrelerinde soğuğa dayanıklılık geni bulunduğu için çeliklerden gelişen bütün bitkiler de bu geni taşır. Böylece gen aktarımı ile klonlama birlikte kullanılarak istenen özellikteki bitki kısa sürede çoğaltılabilir.")
# 29
GEM["P29"]=("""Three panels side by side, each showing one identical clear plastic bottle standing in a glass bowl of water; each bottle contains the same amount of light brown liquid (sugar water with dissolved yeast) and has an identical deflated balloon stretched over its mouth at the start. The pictures show the result after 30 minutes. Panel 1: the bowl contains water with ice cubes floating; the balloon on the bottle is still almost flat. Panel 2: the bowl contains lukewarm water (show a few gentle wavy lines only); the balloon is clearly inflated to the size of a large orange, and a thick layer of foam is visible on the liquid. Panel 3: the bowl contains very hot steaming water (show steam rising); the balloon is flat and no foam is visible. No thermometers with numbers, no text.""",["Buzlu su","Ilık su","Çok sıcak su"])
q("deney_yorumlama","görselli","orta",
"Ekmek yapımında kullanılan maya canlı bir mantardır ve şekerle beslenirken karbondioksit gazı üretir. Mehmet, özdeş üç şişeye eşit miktarda şekerli su ve maya koyup ağızlarına balon geçiriyor ve şişeleri farklı sıcaklıktaki sulara bırakıyor. 30 dakika sonraki görünüş görseldeki gibidir.\n\n**Mehmet'in gözlemine göre hangisi söylenebilir?**",
["Maya en çok ılık suda gaz üretmiştir; çok sıcak su mayayı öldürmüş olabilir.",
 "Maya en çok çok sıcak suda gaz üretmiştir; sıcaklık arttıkça gaz da artar.",
 "Mayanın gaz üretimi sıcaklıktan etkilenmez.",
 "Buzlu sudaki maya en çok gazı üretmiş, balon sonra sönmüştür."],
[None,"Çok sıcak sudaki balon sönüktür ve köpük yoktur; gaz üretimi olmamıştır.",
 "Üç şişedeki balonlar çok farklı şişmiştir; sıcaklık gaz üretimini etkilemiştir.",
 "Buzlu sudaki şişede köpük oluşmamış ve balon şişmemiştir; gaz üretildiğine dair kanıt yoktur."],
"Görselde yalnız ılık sudaki şişenin balonu belirgin biçimde şişmiş ve sıvının üstünde köpük oluşmuştur; maya en çok bu sıcaklıkta gaz üretmiştir. Buzlu suda maya çok yavaş çalıştığı için balon şişmemiştir. Çok sıcak suda ise köpük de gaz da yoktur; yüksek sıcaklık canlı olan mayayı öldürmüş olabilir. Fırıncıların hamuru ılık ortamda bekletmesi, bu geleneksel biyoteknoloji uygulamasının bilgisine dayanır.","P29")
# 30
q("hata_bulma","bağlam","zor",
"Arda, performans ödevinde şu sonuca varıyor: \"Yoğurt yapımında bakteriler kullanılır. Genetik mühendisliği de canlıları kullanan bir bilim dalıdır. Öyleyse yoğurt yapımı bir genetik mühendisliği uygulamasıdır.\"\n\n**Arda'nın akıl yürütmesindeki hata hangisidir?**",
["Genetik mühendisliğinde canlının genlerinin değiştirildiğini, canlı kullanmanın yetmediğini gözden kaçırmıştır.",
 "Yoğurt yapımında bakterilerin kullanılmadığını, yalnız sütün ısıtıldığını bilmemektedir.",
 "Genetik mühendisliğinin canlılarla hiçbir ilgisi olmadığını gözden kaçırmıştır.",
 "Yoğurt yapımının biyoteknoloji olmadığını, yalnız bir yemek tarifi olduğunu gözden kaçırmıştır."],
[None,"Yoğurt yapımında bakteriler gerçekten kullanılır; Arda'nın ilk öncülü doğrudur.",
 "Genetik mühendisliği canlıların genleriyle çalışır; canlılarla doğrudan ilgilidir.",
 "Yoğurt yapımı canlılardan yararlandığı için geleneksel bir biyoteknoloji uygulamasıdır."],
"Arda'nın öncülleri doğrudur ama sonuç bunlardan çıkmaz. Canlılardan yararlanılan her uygulama biyoteknolojidir; genetik mühendisliği ise bunların içinde canlının genlerine doğrudan müdahale eden uygulamalardır. Yoğurt yapımında bakterilerin genleri değiştirilmez; bu nedenle yoğurt yapımı geleneksel bir biyoteknoloji uygulamasıdır, genetik mühendisliği değildir.")
# 31
CIZ["P31"]=tab(["Özellik","Tek yumurta ikizleri","Klonlama ile elde edilen birey"],
   [["Genetik yapı","Birbirinin aynısı","Çekirdeği veren bireyin aynısı"],["Nasıl oluşur?","Bir zigotun bölünüp ikiye ayrılmasıyla, doğal yolla","Laboratuvarda çekirdek aktarımıyla"],
    ["Yaş farkı","Yok, aynı anda doğarlar","Var; çekirdeği veren bireyden gençtir"]],w=[12,22,24])
q("karsilastirma","tablolu","zor",
"Süt çiftliği işleten Kamile Hanım'ın 8 yaşındaki ineği Benekli'nin, aynı gün doğduğu bir tek yumurta ikizi vardır. Kamile Hanım, Benekli'nin vücut hücresinden klon bir buzağı elde ettiriyor ve buzağı bugün doğuyor. Veteriner, durumu tablodaki bilgilerle açıklıyor.\n\n**Benekli, ikizi ve klonu için bugün hangi karşılaştırma doğrudur?**",
["Üçünün genetik yapısı aynıdır; ikizi 8 yaşında, klonu ise yeni doğmuş bir buzağıdır.",
 "Üçünün genetik yapısı aynıdır; bu nedenle üçü de 8 yaşında sayılır.",
 "Benekli'nin genetik yapısı yalnız klonununkiyle aynıdır; ikizi 8 yaşındadır.",
 "Benekli'nin genetik yapısı yalnız ikizininkiyle aynıdır; klonu yeni doğmuştur."],
[None,"Genetik yapının aynı olması yaşların aynı olması demek değildir; klon, çekirdeği verenden sonra doğar.",
 "Tek yumurta ikizleri bir zigottan oluştuğu için onların genetik yapısı da birbirinin aynısıdır.",
 "Klon, çekirdeği Benekli'den aldığı için onun genetik kopyasıdır; genetik yapıları farklı değildir."],
"Tabloya göre tek yumurta ikizleri bir zigottan oluşur, genetik yapıları aynıdır ve aynı anda doğarlar; ikiz de 8 yaşındadır. Klonun genetik yapısı çekirdeği veren Benekli ile aynıdır, ama klon daha sonra doğduğu için ondan gençtir. Böylece üçü genetik olarak aynı, yaşça farklıdır. B seçeneği genetik kopya ile yaşı karıştırır.","P31",
kurgu="KG15",islev="Öğrenci ikizlerin ve klonun genetik yapı ile yaş ilişkisini yalnız görselden alır.")
# 32
q("siniflandirma","öncüllü","orta",
"Biyoloji öğretmeni Füsun Hanım tahtaya üç uygulama yazıyor:\n\nI. Bir ayva fidanının gövdesine armut kalemi eklenmesi\nII. İnsan büyüme hormonu geninin bakteriye aktarılması\nIII. Süt verimi yüksek ineklerin seçilerek kuşaklar boyunca çiftleştirilmesi\n\n**Bu uygulamalardan hangileri genetik mühendisliği uygulamasıdır?**",
ONC2,[None,"I aşılama, III ıslahtır; bu uygulamalarda genlere doğrudan müdahale edilmez.","II doğrudur ama III ıslahtır; genler doğrudan değiştirilmez.",
      "Üç uygulama da biyoteknolojidir ama yalnız II'de genlere doğrudan müdahale edilir."],
"I'de bir bitkinin kalemi başka bir bitkinin gövdesine eklenmiştir; bu aşılamadır ve genler değiştirilmez. III'te istenen özellikteki bireyler seçilip çiftleştirilmiştir; bu ıslahtır ve genlere doğrudan müdahale edilmez. II'de insan büyüme hormonu geni bakteriye aktarılmıştır; canlının genetik yapısı doğrudan değiştirildiği için yalnız bu uygulama genetik mühendisliğidir. Üç uygulama da biyoteknolojinin kapsamındadır.",sira=True,dogru="Yalnız II")
# 33
GEM["P33"]=("""Two panels side by side showing toy building-brick towers on a table (generic bricks, no brand marks). Panel 1: on the left, a tall tower A built of blue bricks with one single yellow brick in its middle; on the right, a tall tower B built entirely of green bricks; a child's hand is pulling the single yellow brick out of tower A. Panel 2: tower A now has a small gap where the yellow brick was, and tower B is unchanged except that the yellow brick has been inserted into the middle of tower B, between its green bricks. The towers are the same size in both panels. No text, no numbers.""",["1. aşama","2. aşama"])
q("model_benzetme","görselli","kolay",
"Fen öğretmeni Rabia Hanım, oyuncak tuğlalarla bir model kuruyor. Tuğla kulelerinin her biri bir canlının genetik yapısını, tuğlalar ise genleri temsil ediyor. Modelin aşamaları görsellerdeki gibidir.\n\n**Rabia Hanım'ın modeli hangi biyoteknoloji uygulamasını en iyi temsil eder?**",
["Gen aktarımı","Klonlama","Islah","Aşılama"],
[None,"Klonlamada bir kulenin tıpatıp aynısı yapılırdı; modelde yalnız tek bir tuğla taşınmıştır.",
 "Islahta en iyi kuleler seçilip birleştirilirdi; modelde seçim ve çaprazlama yoktur.",
 "Aşılamada bir kulenin üst kısmı başka bir kulenin alt kısmına eklenirdi; modelde tek tuğla bir kulenin içine yerleştirilmiştir."],
"Modelde A kulesinden tek bir sarı tuğla alınıp B kulesinin içine yerleştirilmiştir. Kuleler canlıların genetik yapısını, tuğlalar genleri temsil ettiğine göre bu, bir canlıdan alınan tek bir genin başka bir canlının DNA'sına eklenmesine, yani gen aktarımına karşılık gelir. Aşılama güçlü bir çeldiricidir; ancak aşılamada genler değil, bitkinin doku parçaları birleştirilir.","P33")
# 34
GEM["P34"]=("""Two panels side by side, orchard scene, side view with the soil drawn as a cut-away so the roots are visible. Panel 1: a cultivated apple tree bearing large, shiny red apples, but its leaves are wilting and yellowing, and in the cut-away soil its roots are dark, blackened and rotting. Panel 2: a wild apple tree in the same soil bearing small, sour-looking green apples; its leaves are healthy and green and its roots in the cut-away are white, healthy and spread wide. Same soil colour in both panels. No people, no text, no numbers.""",["Tatlı elma ağacı","Yabani elma ağacı"])
q("karar_tasarim","görselli","zor",
"Isparta'da elma bahçesi olan Halime Hanım'ın toprağında kökleri çürüten bir hastalık yayılmıştır. Halime Hanım, aynı toprakta yetişen kendi tatlı elma ağacıyla yabani bir elma ağacını fotoğraflıyor ve ziraat mühendisinden öneri istiyor.\n\n**Halime Hanım'ın hem tatlı elma alması hem de ağaçlarının bu hastalıktan korunması için en uygun öneri hangisidir?**",
["Tatlı elma ağacından aldığı kalemleri, yabani elma anaçlarına aşılamak",
 "Yabani elmanın tohumlarını ekip ağaçların tatlı elma vermesini beklemek",
 "Tatlı elma ağacının klonlarını aynı toprağa dikmek",
 "Tatlı elma ağacının dallarını keserek kökü güçlendirmek"],
[None,"Yabani elmanın tohumlarından gelişen ağaçlar yabani elmanın küçük, ekşi meyvelerini verir.",
 "Klonlar tatlı elma ağacının aynısıdır; kökleri de aynı biçimde hastalığa yakalanır.",
 "Dalları kesmek köklerin hastalığa karşı dayanıksızlığını değiştirmez."],
"Fotoğraflarda tatlı elma ağacının kökleri çürümüş, yabani elmanın kökleri ise sağlıklıdır. Aşılamada kökü ve gövdeyi anaç, meyveyi ise kalem belirler. Tatlı elma kalemleri yabani elma anaçlarına aşılanırsa ağaçlar hastalığa dayanıklı köklere sahip olur ve tatlı elma verir. Klonlama güçlü bir çeldiricidir; ancak klonlar tatlı elma ağacının dayanıksız köklerini de taşır.","P34")
# 35
CIZ["P35"]=tab(["Ay","Gen tedavisi alan hasta (yalnız 0. ayda tek uygulama)","İğne tedavisi alan hasta (her ay iğne, 6. aydan sonra kesildi)"],
   [["0","5","5"],["3","55","45"],["6","60","45"],["12","60","6"]],w=[5,26,28])
q("deney_yorumlama","tablolu","zor",
"Bir enzimi üretmesini sağlayan gendeki hata nedeniyle hasta olan iki çocuktan birine gen tedavisi, diğerine her ay eksik enzimin iğneyle verilmesi tedavisi uygulanıyor. Doktorlar, hastaların kanındaki enzim düzeyini normal düzeyin yüzdesi olarak tabloya kaydediyor.\n\n**Tablodaki verilere göre hangisi söylenebilir?**",
["Tek gen tedavisi uygulamasından sonra hastanın hücreleri enzimi kendisi üretmeye başlamıştır.",
 "İğne tedavisi, hastanın hatalı genini düzelttiği için iğneler kesildikten sonra da etkisini sürdürmüştür.",
 "Gen tedavisi alan hastanın enzim düzeyi 12. ayda yeniden başlangıç düzeyine inmiştir.",
 "İki tedavi de hatalı geni düzelterek hastalığın nedenini ortadan kaldırmıştır."],
[None,"İğneler 6. aydan sonra kesilince enzim düzeyi %45'ten %6'ya düşmüştür; iğne geni düzeltmemiştir.",
 "Gen tedavisi alan hastada enzim düzeyi 12. ayda da %60'tır.",
 "İğne tedavisi yalnız eksik enzimi dışarıdan verir; nedeni ortadan kaldırmaz."],
"Gen tedavisi alan hastaya yalnız bir kez uygulama yapılmış, enzim düzeyi %5'ten %60'a çıkmış ve 12. ayda da bu düzeyde kalmıştır; aktarılan sağlam gen sayesinde hücreler enzimi kendileri üretmektedir. İğne tedavisi alan hastada enzim düzeyi iğneler sürdükçe %45'te kalmış, iğneler kesilince %6'ya düşmüştür. İğne tedavisi eksik maddeyi dışarıdan verir; gen tedavisi ise hastalığın nedenine yöneliktir.","P35")
# 36
GEM["P36"]=("""Four panels side by side, each showing one adult laboratory mouse in plain side view on a white lab bench strip, same size and pose. Panel 1: a brown mouse; a small circular inset shows a skin cell with its nucleus highlighted being taken from it. Panel 2: a pure white mouse; a small inset shows an egg cell from it with its nucleus being removed by a thin glass needle. Panel 3: a black mouse (surrogate mother) with a slightly rounded belly; small inset showing an early embryo. Panel 4: a newborn-to-young mouse pup with brown fur, clearly resembling panel 1. No text, no numbers, no arrows.""",["1","2","3","4"])
q("hipotez_sinama","görselli","orta",
"Bir laboratuvarda kahverengi bir farenin deri hücresinden alınan çekirdek, beyaz bir fareden alınıp çekirdeği çıkarılan yumurtaya yerleştiriliyor. Oluşan embriyo siyah bir farenin rahmine yerleştiriliyor ve doğan yavru fotoğraftaki gibi oluyor. Stajyer Melike, deneyden önce \"Klonlanan yavrunun kürk rengini, onu doğuran fare belirler.\" hipotezini kurmuştur.\n\n**Deneyin sonucu Melike'nin hipotezi için ne gösterir?**",
["Hipotezi çürütür; yavru, çekirdeği veren kahverengi fareye benzemektedir.",
 "Hipotezi destekler; yavru, onu doğuran siyah fareye benzemektedir.",
 "Hipotezi çürütür; yavru, yumurtayı veren beyaz fareye benzemektedir.",
 "Hipotez sınanamaz; çünkü deneyde yalnız bir yavru elde edilmiştir."],
[None,"Fotoğrafta yavru kahverengidir; siyah fareye benzemez.",
 "Sonuç doğru, gerekçe yanlıştır; yavru beyaz değil kahverengidir.",
 "Tek bir yavruyla kesin genelleme yapılamasa da bu sonuç hipotezle açıkça çelişir; hipotez sınanmıştır."],
"Fotoğrafta 1. fare kahverengi, 2. fare beyaz, 3. fare (yavruyu doğuran) siyahtır; doğan yavru ise kahverengidir. Hipotez doğru olsaydı yavrunun siyah olması gerekirdi; sonuç hipotezi çürütür. Yavru, kalıtsal bilgiyi taşıyan çekirdeği veren kahverengi fareye benzemektedir; çünkü DNA çekirdekte bulunur. Bu deney Dolly koyununun elde edilmesine benzer bir klonlama uygulamasıdır.","P36")
# 37
q("gorus_degerlendirme","bağlam","orta",
"Bir televizyon programında biyoteknolojinin yöntemleri tartışılıyor. Konuklardan üçü şunları söylüyor:\nHakan: \"Islah binlerce yıldır yapılan bir yöntemdir; ilk çiftçiler de en verimli bitkilerin tohumlarını seçerek bunu yapmıştır.\"\nİnci: \"Islahla bir bakteriden bitkiye gen aktarılabilir.\"\nKoray: \"Gen aktarımıyla farklı türler arasında gen taşınabilir.\"\n\n**Hangi konukların söyledikleri doğrudur?**",
["Hakan ve Koray","Yalnız Koray","Hakan ve İnci","İnci ve Koray"],
[None,"Hakan da haklıdır; tohum seçerek ekim yapmak ıslahın en eski biçimidir.",
 "İnci'nin söylediği yanlıştır; ıslahta bakteri ile bitki gibi çaprazlanamayan türler arasında gen taşınamaz.",
 "İnci yanılmaktadır; türler arasında gen taşımak ıslahın değil, gen aktarımının özelliğidir."],
"İnsanlar tarımın başlangıcından beri istedikleri özellikleri taşıyan bitki ve hayvanları seçip çoğaltmıştır; bu ıslahtır (Hakan doğru). Islahta yalnız birbiriyle çaprazlanabilen bireylerin genleri bir araya gelebilir; bakteriden bitkiye gen taşınamaz (İnci yanlış). Gen aktarımında ise bir canlıdan alınan gen, bakteri ile bitki gibi çok farklı türlere bile aktarılabilir (Koray doğru).")
# 38
CIZ["P38"]=tab(["Ürün","Üretim biçimi"],
   [["İnsan insülini","İnsan insülin geni bakterilere aktarılarak üretilir."],["Böceklere dayanıklı mısır","Bir bakteriden alınan koruyucu gen mısıra aktarılır."],
    ["Yeni lale renkleri","Farklı renkteki laleler kuşaklar boyunca çaprazlanır."],["Sarı pirinç","A vitamini öncülünü üreten genler pirince aktarılır."]],w=[18,42])
q("olumsuz_kok","tablolu","zor",
"Bir gazetenin bilim ekinde dört ürünün nasıl üretildiği tabloyla anlatılmıştır.\n\n**Tablodaki ürünlerden hangisinin üretiminde gen aktarımı <u>yapılmamıştır</u>?**",
["Yeni lale renkleri","İnsan insülini","Böceklere dayanıklı mısır","Sarı pirinç"],
[None,"İnsülin geni bakteriye aktarıldığı için bu bir gen aktarımıdır.",
 "Bakteriden alınan gen mısıra aktarılmıştır; gen aktarımı yapılmıştır.",
 "Pirince başka canlılardan alınan genler aktarılmıştır."],
"Tabloda insülin, böceklere dayanıklı mısır ve sarı pirinç üretiminde bir canlıdan alınan gen başka bir canlıya aktarılmıştır; bunlar gen aktarımı uygulamalarıdır. Yeni lale renkleri ise farklı renkteki lalelerin kuşaklar boyunca çaprazlanmasıyla elde edilmiştir; bu ıslahtır ve genlere doğrudan müdahale edilmez.","P38")
# 39
q("deney_tasarimi","bağlam","kolay",
"Zehra, evde yoğurt mayalarken sütün sıcaklığının yoğurdun kesilme süresine etkisini araştırmak istiyor. Üç kaba farklı sıcaklıkta süt koyup her birine maya ekleyecek ve yoğurdun kaç saatte kesildiğini ölçecektir.\n\n**Zehra'nın deneyinde sabit tutması gereken değişken hangisidir?**",
["Her kaba konan süt ve maya miktarı","Sütün sıcaklığı","Yoğurdun kesilme süresi","Kapların konduğu yerlerin farklı olması"],
[None,"Sütün sıcaklığı Zehra'nın değiştirdiği bağımsız değişkendir.",
 "Kesilme süresi ölçülen bağımlı değişkendir.",
 "Kapların farklı yerlere konması yeni bir değişken ekler; kaplar aynı ortamda tutulmalıdır."],
"Deneyde bağımsız değişken sütün sıcaklığı, bağımlı değişken yoğurdun kesilme süresidir. Sonucun yalnız sıcaklığa bağlanabilmesi için diğer koşullar aynı tutulmalıdır; bunların başında her kaba konan süt ve maya miktarı gelir. Kapların aynı ortamda bekletilmesi de gerekir. Yoğurt yapımı, bakterilerden yararlanılan geleneksel bir biyoteknoloji uygulamasıdır.")
# 40
CIZ["P40"]=kartlar([("1","Dolly koyununun elde edilmesi"),("2","Bir menekşe yaprağının toprağa dikilerek yeni menekşe yetiştirilmesi"),("3","İnsülin üreten bakterilerin elde edilmesi"),
                    ("4","Bir orkidenin doku parçalarından laboratuvarda çok sayıda orkide üretilmesi"),("5","Süt verimi yüksek ineklerin seçilerek çiftleştirilmesi"),("6","Hastaya sağlam gen aktarılması")],ncol=3,w=22)
q("siniflandirma","görselli","kolay",
"Biyoteknoloji haftasında sınıf panosuna altı örnek kartı asılmıştır. Öğretmen, öğrencilerden klonlama örneklerini bulmalarını istiyor.\n\n**Kartlardaki örneklerden hangileri klonlamaya örnektir?**",
["1, 2 ve 4","Yalnız 1","1, 3 ve 6","2, 4 ve 5"],
[None,"Bitkilerde yapraktan ya da doku parçasından genetik kopya üretmek de klonlamadır; 2 ve 4 de klonlamadır.",
 "3 ve 6 gen aktarımı ve gen tedavisi örnekleridir; yeni bir gen eklenir, kopya elde edilmez.",
 "5 ıslahtır; çiftleştirmeyle elde edilen buzağılar annelerinin genetik kopyası değildir."],
"Klonlama, bir canlının genetik olarak aynısı olan bireyler elde edilmesidir. Dolly (1) çekirdeği veren koyunun, yapraktan yetişen menekşe (2) ana bitkinin, doku parçalarından üretilen orkideler (4) ana bitkinin genetik kopyasıdır. 3 gen aktarımı, 5 ıslah, 6 ise gen tedavisi örneğidir.","P40")
# 41
GEM["P41"]=("""Two panels side by side, each showing one identical white ceramic bowl filled with cooked rice on a plain table, side view from slightly above. Panel 1: ordinary white rice grains. Panel 2: rice grains with a distinct golden-yellow colour. Above the bowls, a small circular inset over panel 2 shows a ripe yellow daffodil flower and a soil bacterium, drawn tiny, suggesting the source of the transferred genes. Plain background. No text, no numbers, no arrows.""",["Normal pirinç","Sarı pirinç"])
q("neden_sonuc","görselli","zor",
"Pirincin temel besin olduğu bazı bölgelerde çocuklarda A vitamini eksikliğine bağlı görme sorunları sık görülmektedir. Normal pirinç tanesi A vitamininin öncülü olan maddeyi üretemez. Bilim insanları nergis bitkisinden ve bir toprak bakterisinden aldıkları genleri pirince aktarıyor ve görseldeki pirinci elde ediyor.\n\n**Görseldeki pirincin sarı renkte olmasının nedeni ve bu pirincin amacı hangi seçenekte doğru verilmiştir?**",
["Aktarılan genler sayesinde pirinç tanesi A vitamini öncülünü üretir; amaç A vitamini eksikliğini azaltmaktır.",
 "Pirinç pişirilirken sarı boya eklenmiştir; amaç pirinci daha iştah açıcı yapmaktır.",
 "Nergis ve bakteri genleri pirincin verimini artırmıştır; amaç daha çok pirinç üretmektir.",
 "Pirinç kuşaklar boyunca seçilerek ıslah edilmiştir; amaç pirincin daha uzun saklanmasıdır."],
[None,"Rengin kaynağı boya değil, tanede üretilen A vitamini öncülü maddedir.",
 "Aktarılan genler verimi değil, tanede yeni bir besin maddesi üretilmesini sağlamıştır.",
 "Normal pirinçte bu madde hiç üretilmediği için ıslahla elde edilemez; başka canlılardan gen aktarılmıştır."],
"Normal pirinç tanesi A vitamini öncülü maddeyi üretemez. Nergisten ve bir toprak bakterisinden alınan genler pirince aktarılınca tane bu maddeyi üretmeye başlar; madde sarı-turuncu renkli olduğu için pirinç sarı görünür. Bu pirincin geliştirilme amacı, pirinçle beslenen bölgelerde A vitamini eksikliğini ve buna bağlı görme sorunlarını azaltmaktır. Bu, genetik mühendisliğinin beslenme sorunlarına çözüm için kullanılmasına bir örnektir.","P41")
# 42
GEM["P42"]=("""Two panels side by side. Panel 1: a wheat breeding field: a farmer-scientist in a sun hat uses a small brush to transfer pollen from one wheat ear to another; around her are rows of wheat plants of slightly different heights, and small paper bags cover some ears; in the background a calendar-like row of three small wheat field icons suggests many seasons passing (no numbers). Panel 2: a modern laboratory: a scientist in a white coat and gloves uses a micropipette over a small petri dish containing tiny green plant tissue pieces on gel; a laptop and a small DNA double-helix model stand on the bench. No text, no numbers, no readable labels.""",["1. çalışma","2. çalışma"])
q("karsilastirma","görselli","zor",
"Bir belgeselde, buğdaya hastalıklara dayanıklılık kazandırmak için yapılan iki farklı çalışma tanıtılıyor. Birinci çalışmada bilim insanı dayanıklı bitkilerin polenlerini seçtiği bitkilere taşıyıp bunu yıllarca tekrarlıyor; ikinci çalışmada dayanıklılık geni laboratuvarda buğday hücrelerine aktarılıyor.\n\n**Fotoğraflardaki iki çalışmanın karşılaştırılmasıyla ilgili hangisi doğrudur?**",
["İkisinin de amacı aynıdır; ikincisinde gen doğrudan aktarıldığı için sonuç daha kısa sürede alınır.",
 "İkisi de genlere doğrudan müdahale eder; birincisi daha kısa sürede sonuç verir.",
 "Birincisi canlılardan yararlanmadığı için biyoteknoloji değildir; yalnız ikincisi biyoteknolojidir.",
 "İkisinde de ata buğdayın tıpatıp aynısı olan, yani klon bitkiler elde edilir."],
[None,"Birinci çalışma ıslahtır; genlere doğrudan müdahale etmez ve yıllarca sürer.",
 "Islah da canlılardan yararlanan bir biyoteknoloji yöntemidir.",
 "İki çalışmada da amaç kopya bitki değil, yeni bir özellik kazandırmaktır."],
"1. fotoğrafta bilim insanı polenleri seçtiği bitkilere taşıyarak çaprazlama yapmaktadır; bu ıslahtır ve birçok kuşak sürer. 2. fotoğrafta ise dayanıklılık geni laboratuvarda doğrudan buğday hücrelerine aktarılmaktadır; bu bir genetik mühendisliği uygulamasıdır ve sonuç daha kısa sürede alınır. İki çalışmanın amacı da buğdaya hastalıklara dayanıklılık kazandırmaktır ve ikisi de biyoteknolojinin kapsamındadır.","P42")
# 43
CIZ["P43"]=akis(["1. Çok yumurtlayan tavuklar ile anneleri çok yumurtlamış horozlar seçildi.","2. Seçilen tavuk ve horozlar çiftleştirildi, yavruları büyütüldü.","3. Yavruların hepsine aynı yem verildi, her birinin yumurtası sayıldı.","4. Az yumurtlayan yavrular bol yemle beslendi, yumurtası artanlar da anne olarak ayrıldı.","5. Anne olarak ayrılan bütün tavuklar yeniden çiftleştirildi."],w=52)
q("hata_bulma","görselli","orta",
"Bir tavuk çiftliğinin sahibi Sabri Bey, her kuşakta daha çok yumurtlayan bir tavuk soyu elde etmek için ıslah çalışması yapıyor ve adımları şemaya yazıyor. Birkaç kuşak sonra soyun yumurta sayısında bekleneni göremeyince bir ziraat mühendisine danışıyor.\n\n**Mühendis, ıslahın amacına uymayan ilk adımın hangisi olduğunu söylemelidir?**",
["4. adım","1. adım","3. adım","5. adım"],
[None,"Horoz yumurtlamaz ama annesinin çok yumurtlaması, bu özelliğin genlerini taşıyabileceğini gösterir; seçim uygundur.",
 "Yavrulara aynı yemin verilmesi doğrudur; böylece farkın yemden değil kalıtsal yapıdan geldiği anlaşılır.",
 "Yeniden çiftleştirme ıslahın gereğidir; bu adım, hatalı seçim önceki adımda yapıldığı için sonucu bozar."],
"Islahta istenen özelliği kalıtsal olarak taşıyan bireyler seçilir. 4. adımda bazı tavukların yumurtası bol yem yüzünden artmıştır; bu bir modifikasyondur ve yavrulara geçmez. Bu tavuklar da anne olarak ayrılınca seçim boşa gider. D seçeneğindeki adım kendi başına doğrudur; yalnız kendisinden önceki hatanın sonucunu taşır.","P43",
kurgu="KG4",islev="Öğrenci ıslah çalışmasının adımlarını yalnız görselden alır.")
# 44
q("neden_sonuc","bağlam","orta",
"Konya'daki bir araştırma merkezi, hem verimli hem de kuraklığa dayanıklı bir nohut çeşidi geliştirmek için ıslah çalışması başlatıyor. Merkezin müdürü, yeni çeşidin çiftçilere ancak on yıl kadar sonra ulaşabileceğini söylüyor.\n\n**Islahla yeni bir çeşit geliştirmenin uzun sürmesinin temel nedeni hangisidir?**",
["Seçme ve çaprazlama işleminin birçok kuşak boyunca tekrarlanması gerekmesi",
 "Islahta bitkilere başka türlerden gen aktarılmasının uzun sürmesi",
 "Islahla elde edilen bitkilerin atalarının klonu olması",
 "Nohut bitkisinin tohum yerine yalnız çelikle üremesi"],
[None,"Islahta başka türlerden gen aktarılmaz; bu gen aktarımının özelliğidir.",
 "Islahla elde edilen bitkiler iki atanın özelliklerini taşır; klon değildir.",
 "Nohut tohum verir; ıslah tohumla elde edilen yeni kuşaklar üzerinden yürür."],
"Islahta istenen özellikleri taşıyan bireyler seçilip çaprazlanır; yavrular arasından yine en iyiler seçilir ve bu işlem birçok kuşak boyunca tekrarlanır. Nohut gibi bitkilerde her kuşak bir yetişme dönemi sürdüğü için istenen özellikler ancak yıllar içinde bir araya getirilebilir. Gen aktarımında ise gen doğrudan aktarıldığı için sonuç daha kısa sürede alınabilir.")
# 45
CIZ["P45"]=tab(["Kişi","Durum"],[["1","Pankreası insülin üretemeyen bir diyabet hastası"],["2","Tek bir gendeki hatadan kaynaklanan kalıtsal bir kas hastalığı olan çocuk"],
   ["3","Kuraklık yaşanan bir bölgede mısır yetiştiren çiftçi"]],w=[5,52])
q("karar_tasarim","tablolu","zor",
"Bir biyoteknoloji şirketinin danışmanı, kendisine başvuran üç kişinin durumunu tabloya yazmış ve her biri için uygun bir biyoteknoloji ürünü ya da yöntemi önerecektir.\n\n**Danışmanın önerileri hangi seçenekte doğru eşleştirilmiştir?**",
["1: Gen aktarılmış bakterilerle üretilen insülin - 2: Gen tedavisi - 3: Kuraklığa dayanıklı mısır çeşidi",
 "1: Gen tedavisi - 2: Gen aktarılmış bakterilerle üretilen insülin - 3: Kuraklığa dayanıklı mısır çeşidi",
 "1: Gen aktarılmış bakterilerle üretilen insülin - 2: Aşılama - 3: Klonlanmış mısır",
 "1: Klonlama - 2: Gen tedavisi - 3: Aşılanmış mısır fideleri"],
[None,"Gen tedavisi kas hastalığına yol açan hatalı gene yöneliktir; insülin ise diyabet hastasının ihtiyacıdır.",
 "Aşılama bitkilerde uygulanır; kas hastalığını tedavi etmez. Klonlanmış mısır da kuraklığa dayanıklılık kazandırmaz.",
 "Klonlama diyabet hastasının insülin ihtiyacını karşılamaz; aşılama da mısıra kuraklık dayanıklılığı kazandırmak için kullanılmaz."],
"Diyabet hastasının ihtiyacı insülindir; bugün insülin büyük ölçüde insan insülin geni aktarılmış bakterilerle üretilir. Tek bir gendeki hatadan kaynaklanan kas hastalığında hastalığın nedenine yönelik yöntem gen tedavisidir. Kurak bölgedeki çiftçi için ıslah ya da gen aktarımıyla geliştirilmiş kuraklığa dayanıklı bir mısır çeşidi uygundur.","P45")
# 46
GEM["P46"]=("""Three panels side by side, each showing a small plot of wheat plants in an experimental field, side view, same ground strip. Panel 1 (parent A): tall wheat plants with long heavy ears, but many leaves show orange-brown rust disease spots. Panel 2 (parent B): short wheat plants with smaller ears, leaves completely healthy and green with no spots. Panel 3 (after several generations of selection): tall wheat plants with long heavy ears like panel 1, and completely healthy green leaves with no spots like panel 2. Same sunlight and soil in all panels. No people, no text, no numbers.""",["A çeşidi","B çeşidi","Yeni çeşit"])
q("deney_yorumlama","görselli","kolay",
"Ziraat mühendisi Nurcan Hanım, A ve B buğday çeşitlerini çaprazlayıp yavrular arasından istediği özellikleri taşıyanları yıllarca seçerek yeni bir çeşit elde ediyor. Üç çeşidin deneme tarlasındaki görünüşü fotoğraftaki gibidir.\n\n**Yeni çeşit, hangi özelliğini hangi atadan almıştır?**",
["Boyu ve başakları A'dan, dayanıklılığı B'den","Boyu ve başakları B'den, dayanıklılığı A'dan",
 "Boyu, başakları ve dayanıklılığı A'dan","Boyu, başakları ve dayanıklılığı B'den"],
[None,"Fotoğrafta B kısa boylu ve sağlıklı, A uzun boylu ama lekeli yapraklıdır; ilişki ters kurulmuştur.",
 "A'nın yaprakları hastalık lekeli olduğu hâlde yeni çeşidin yaprakları sağlıklıdır; dayanıklılık A'dan gelmemiştir.",
 "B kısa boylu ve küçük başaklıdır; yeni çeşit uzun boylu ve iri başaklıdır."],
"Fotoğrafta A çeşidi uzun boylu ve iri başaklı ama yaprakları hastalık lekelidir; B çeşidi kısa boylu ama yaprakları sağlıklıdır. Yeni çeşit hem uzun boylu ve iri başaklı hem de sağlıklı yapraklıdır; yani boy ve başak özelliklerini A'dan, hastalığa dayanıklılığı B'den almıştır. Islahta iki atanın istenen özellikleri çaprazlama ve seçimle aynı bireyde bir araya getirilir.","P46")
# 47
CIZ["P47"]=cizgi2([3,6,9,12],[[0,20,40,50],[100,800,2500,5000]],["Tohumla çoğaltma","Doku kültürüyle çoğaltma"],"Ay","Elde edilen bitki sayısı",ylim=(0,5500),gen=(5.2,3),leg="upper left")
q("veri_yorumlama","grafikli","orta",
"Bir süs bitkisi firması, nadir bulunan bir bitkiyi tohumla ve doku kültürüyle çoğaltmayı deniyor. Tohumdan gelişen bitkilerin çiçek renkleri birbirinden farklı çıkarken doku kültürüyle elde edilenlerin hepsi ana bitkiyle aynı renkte çiçek açıyor.\n\n**Grafik ve bilgiler birlikte değerlendirildiğinde firmanın doku kültürünü tercih etmesinin nedeni hangisidir?**",
["Kısa sürede çok sayıda ve ana bitkinin genetik kopyası olan bitki elde etmek",
 "Farklı renklerde çiçek açan yeni bitki çeşitleri elde etmek",
 "Tohumla çoğaltmadan daha az bitki elde etmek",
 "Bitkilere başka türlerden gen aktarmak"],
[None,"Farklı renkte çiçekler tohumla çoğaltmada ortaya çıkmıştır; doku kültüründe bütün bitkiler aynı renktedir.",
 "Grafikte doku kültürüyle 12 ayda 5000, tohumla 50 bitki elde edilmiştir.",
 "Doku kültüründe gen aktarılmaz; ana bitkinin hücreleri çoğaltılır."],
"Grafikte 12 ayın sonunda tohumla 50, doku kültürüyle 5000 bitki elde edilmiştir. Ayrıca doku kültürüyle elde edilen bitkilerin hepsi ana bitkiyle aynı renkte çiçek açmıştır; çünkü bu bitkiler ana bitkinin genetik kopyasıdır (klon). Firma, beğenilen bir bitkinin aynısından kısa sürede çok sayıda üretmek için doku kültürünü tercih eder.","P47")
# 48
CIZ["P48"]=diyalog([("Pelin","Klonlamada yeni bireyin bütün kalıtsal bilgisi tek bir bireyden gelir."),
                    ("Rıfat","Aşılamada kalem ile anacın genleri birbirine karışır ve yeni bir tür oluşur."),
                    ("Sinem","Gen tedavisinde amaç, hastalığa yol açan hatalı genin işlevini sağlam bir genle karşılamaktır.")])
q("gorus_degerlendirme","görselli","kolay",
"Biyoloji kulübünün haftalık toplantısında üç öğrencinin biyoteknoloji yöntemleriyle ilgili söyledikleri tutanağa geçirilmiştir.\n\n**Tutanaktaki ifadelere göre hangi öğrencilerin söyledikleri doğrudur?**",
["Pelin ve Sinem","Yalnız Pelin","Pelin ve Rıfat","Rıfat ve Sinem"],
[None,"Sinem de haklıdır; gen tedavisi hatalı genin işlevini sağlam bir genle karşılamayı amaçlar.",
 "Rıfat'ın ifadesi yanlıştır; aşılamada kalem ile anaç kaynaşır ama genleri karışmaz.",
 "Rıfat yanılmaktadır; aşılanan dallar kalemin genlerini korur."],
"Klonlamada yeni birey, çekirdeği veren tek bir bireyin genetik kopyasıdır (Pelin doğru). Gen tedavisinde hastalığa yol açan hatalı genin işlevi, hastanın hücrelerine aktarılan sağlam bir genle karşılanır (Sinem doğru). Aşılamada kalem ile anacın dokuları kaynaşır ama genleri karışmaz; kalemden gelişen dallar kalemin genlerini, anaç ise kendi genlerini taşımaya devam eder (Rıfat yanlış).","P48")
# 49
GEM["P49"]=("""One panel: a rocky sea coast after a small oil spill: dark black oil patches on the rocks and on the sand at the water's edge. Two workers in white protective overalls, gloves and boots (faces neutral) spray a light-coloured liquid from backpack sprayers onto the oily rocks. In a large circular zoom inset in the upper corner, many tiny rod-shaped bacteria are shown surrounding and breaking apart small droplets of black oil. Calm blue sea and seagulls in the background. No text, no numbers, no logos.""",[])
q("neden_sonuc","görselli","kolay",
"Bir tanker kazasından sonra kıyıya ulaşan petrolü temizlemek için çevre mühendisleri, petrolü parçalayabilen bakteriler içeren bir sıvıyı kayalara püskürtüyor. Uygulama fotoğraftaki gibidir.\n\n**Bu uygulamanın biyoteknoloji uygulaması sayılmasının nedeni hangisidir?**",
["Bir çevre sorununun çözümünde canlılardan (bakterilerden) yararlanılması",
 "Püskürtülen sıvının kimyasal bir temizlik maddesi olması",
 "Petrolün kıyıdan makinelerle toplanması",
 "Bakterilere mutlaka başka bir canlının geninin aktarılmış olması"],
[None,"Fotoğraftaki büyütülmüş bölümde sıvının içindeki bakteriler görülür; temizliği canlılar yapmaktadır.",
 "Fotoğrafta makine kullanılmamaktadır; ayrıca makineyle toplama biyoteknoloji değildir.",
 "Bir uygulamanın biyoteknoloji sayılması için gen aktarımı gerekmez; canlılardan yararlanmak yeterlidir."],
"Biyoteknoloji, canlılardan yararlanarak insanlar için ürün ve hizmet üretilmesidir. Fotoğrafta püskürtülen sıvıdaki bakteriler, büyütülmüş bölümde görüldüğü gibi petrol damlacıklarını parçalamaktadır; yani çevre temizliği canlılar aracılığıyla yapılmaktadır. D seçeneği, biyoteknolojiyi yalnız genetik mühendisliği sanan öğrencinin çeldiricisidir.","P49")
# 50
CIZ["P50"]=cizgi2([2002,2004,2006,2008,2010,2012,2014],[[1,2,4,9,20,38,60]],[""],"Yıl","Dayanıklı tırtıl oranı (%)",ylim=(0,70),gen=(5.4,3))
q("varsayim","grafikli","zor",
"Bir ülkede 2002 yılından beri her yıl yalnız tırtıllara karşı koruyucu gen aktarılmış tek bir pamuk çeşidi ekiliyor. Araştırmacılar, tarlalardaki tırtıllar arasında bu pamuğun koruyucu maddesinden etkilenmeyen tırtılların oranını grafikteki gibi izliyor.\n\n**Çiftçiler hiçbir önlem almadan aynı pamuğu ekmeyi sürdürseydi sonraki yıllarda ne beklenirdi?**",
["Dayanıklı tırtılların oranı artmaya devam eder ve aktarılan genin koruyuculuğu giderek azalırdı.",
 "Tırtılların hepsi kısa sürede yok olur ve pamuk zararlısı kalmazdı.",
 "Pamuk bitkileri tırtıllara karşı yeni genleri kendiliğinden üretirdi.",
 "Dayanıklı tırtılların oranı kendiliğinden azalarak 2002'deki düzeye dönerdi."],
[None,"Grafikte dayanıklı tırtılların oranı artmaktadır; tırtıllar yok olmamış, dayanıklı olanlar çoğalmıştır.",
 "Bitkiler yeni genleri kendiliğinden oluşturamaz; aktarılan gen aynı kalır.",
 "Aynı pamuk ekilmeyi sürdükçe dayanıklı tırtılların avantajı sürer; oranın azalması beklenmez."],
"Grafikte dayanıklı tırtılların oranı 2002'de %1 iken 2014'te %60'a çıkmıştır. Aynı pamuk her yıl ekildikçe koruyucu maddeden etkilenen tırtıllar ölür, dayanıklı olanlar hayatta kalıp ürer; bu bir doğal seçilimdir. Önlem alınmazsa dayanıklı tırtılların oranı artmayı sürdürür ve aktarılan genin pamuğu koruma etkisi giderek azalır. Bu nedenle tarımda farklı çeşitlerin ve yöntemlerin birlikte kullanılması önerilir.","P50")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: kitchen-lab materials laid out neatly on a white table, seen from slightly above. From left to right: four identical small clear plastic bottles; four identical uninflated party balloons; a packet of dry baker's yeast; a bag of white sugar with a teaspoon; a measuring jug of lukewarm water; a funnel; a flexible tape measure; a kitchen timer with blank display. Nothing else. No people, no text, no numbers, no labels readable.""",[])
o("deney_tasarimi","orta",
"Ekmek yapımında kullanılan maya, şekerle beslenirken karbondioksit gazı üretir ve hamuru kabartır. Bir öğrenci, hamura konan şeker miktarının mayanın gaz üretimini nasıl etkilediğini araştırmak istiyor. Kullanabileceği malzemeler görseldeki gibidir.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Şişelere konan şeker miktarı arttıkça maya daha çok gaz üretir ve balonlar daha çok şişer.",2,
  "Şeker ile gaz üretimi arasında ilişki kurup yönünü ya da ölçülecek sonucu belirtmeyen hipotez 1 puan."),
 ("Malzemeleri kullanarak deneyin adımlarını yazınız; neyi nasıl ölçeceğinizi belirtiniz.","1) Dört şişeye aynı miktarda ılık su ve aynı miktarda maya konur. 2) Şişelere sırasıyla 0, 1, 2 ve 3 çay kaşığı şeker eklenir. 3) Ağızlarına balon geçirilir. 4) Şişeler aynı yerde 30 dakika bekletilir. 5) Balonların çevresi mezurayla ölçülüp karşılaştırılır.",3,
  "Şeker miktarını değiştirip balonu ölçmeyi içeren ama su ve maya miktarının eşit olacağını belirtmeyen cevap 2 puan; yalnız \"şeker koyup balona bakarım\" diyen cevap 1 puan."),
 ("Bu deney neden bir biyoteknoloji uygulamasıyla ilişkilidir? Açıklayınız.","Maya canlı bir mantardır; ekmek yapımında canlı bir organizmadan yararlanıldığı için geleneksel bir biyoteknoloji uygulamasıdır.",2,
  "Mayanın canlı olduğunu yazıp biyoteknoloji tanımıyla ilişkilendirmeyen cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=akis(["A koyununun (beyaz yüzlü) meme hücresinden çekirdek alınır","B koyununun (siyah yüzlü) yumurta hücresinin çekirdeği çıkarılır",
                 "A'nın çekirdeği, B'nin çekirdeksiz yumurtasına yerleştirilir","Bölünmeye başlayan embriyo C koyununun (siyah yüzlü) rahmine yerleştirilir","Dolly doğar"],w=48)
o("surec_siralama","orta",
"Bir bilim müzesinde Dolly koyununun nasıl klonlandığı akış şemasıyla anlatılmıştır.",
[("Dolly'nin yüz rengi ne olur? Şemadan yararlanarak gerekçelendiriniz.","Beyaz olur; kalıtsal bilgiyi taşıyan çekirdek beyaz yüzlü A koyunundan alınmıştır.",2,
  "\"Beyaz\" deyip çekirdeğin A'dan alındığını gerekçe göstermeyen cevap 1 puan."),
 ("Şemadaki B ve C koyunlarının işlevlerini açıklayınız. Bu koyunlar Dolly'ye kalıtsal bilgi aktarmış mıdır?","B koyunu çekirdeği çıkarılmış yumurta hücresini, C koyunu embriyonun geliştiği rahmi sağlamıştır. İkisi de Dolly'ye çekirdekteki kalıtsal bilgiyi aktarmamıştır.",3,
  "İki koyunun işlevini doğru yazıp kalıtsal bilgi aktarmadıklarını belirtmeyen cevap 2 puan; yalnız birinin işlevini doğru yazan cevap 1 puan."),
 ("Dolly'nin elde edilmesi ile tek yumurta ikizlerinin oluşumu arasında bir benzerlik ve bir fark yazınız.","Benzerlik: İkisinde de genetik olarak aynı bireyler oluşur. Fark: İkizler doğal yolla ve aynı anda oluşur; Dolly laboratuvarda elde edilmiştir ve çekirdeği veren koyundan yıllarca gençtir.",2,
  "Yalnız benzerliği ya da yalnız farkı doğru yazan cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=kartlar([("1","Hastalığa dayanıklı ve verimli patates çeşitlerinin yıllarca çaprazlanması"),("2","Kayısı kaleminin erik anacına eklenmesi"),
                    ("3","İnsan büyüme hormonu geninin bakteriye aktarılması"),("4","Değerli bir yarış atının vücut hücresinden genetik kopyasının elde edilmesi"),
                    ("5","Kalıtsal bir göz hastalığında hatalı genin işlevinin sağlam genle karşılanması")],ncol=3,w=22)
o("karsilastirma","kolay",
"Fen öğretmeni Murat Bey, biyoteknoloji yöntemlerini tekrar etmek için beş örnek kart hazırlıyor.",
[("Kartlardaki örneklerin her birinin hangi yönteme (ıslah, aşılama, gen aktarımı, klonlama, gen tedavisi) örnek olduğunu yazınız.","1: Islah. 2: Aşılama. 3: Gen aktarımı. 4: Klonlama. 5: Gen tedavisi.",3,
  "Beş eşleştirmeden dördünü doğru yapan cevap 2 puan; üçünü doğru yapan cevap 1 puan."),
 ("1 ve 3 numaralı örnekleri genlere müdahale ve sonuç alma süresi bakımından karşılaştırınız.","1'de (ıslah) genlere doğrudan müdahale edilmez, istenen bireyler seçilip çaprazlanır ve sonuç birçok kuşak sürer. 3'te (gen aktarımı) gen doğrudan aktarılır ve sonuç daha kısa sürede alınır.",2,
  "İki ölçütten yalnız biriyle karşılaştırma yapan cevap 1 puan."),
 ("Kartlardaki örneklerden hangileri genetik mühendisliği uygulamasıdır? Ölçütünüzü yazınız.","3 ve 5; bu uygulamalarda canlının genlerine doğrudan müdahale edilmektedir (gen eklenmekte ya da işlevi karşılanmaktadır).",2,
  "Doğru kartları seçip ölçütü yazmayan ya da ölçütü yazıp kartlardan yalnız birini seçen cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=cizgi2([1970,1980,1990,2000,2010,2020],[[3000,4200,5500,6800,8000,9100]],[""],"Yıl","İnek başına yıllık süt verimi (L)",ylim=(0,10000),gen=(5.4,3))
o("veri_yorumlama","orta",
"Bir ülkede süt sığırcılığı yapan çiftlikler, 1970'ten beri her kuşakta en çok süt veren inekleri seçip boğaları da süt verimi yüksek soylardan seçerek yavru elde ediyor. İnek başına yıllık süt verimi grafikte gösterilmiştir.",
[("Grafiğe göre 1970-2020 arasında süt verimi nasıl değişmiştir? Değerlerle açıklayınız.","Süt verimi sürekli artmıştır; 1970'te yaklaşık 3000 L iken 2020'de 9100 L'ye çıkmıştır, yani üç katına yaklaşmıştır.",2,
  "Artışı belirtip grafikten değer kullanmayan cevap 1 puan."),
 ("Çiftliklerin kullandığı yöntemin adını yazınız ve verimin neden bir anda değil yıllar içinde arttığını açıklayınız.","Islah. İstenen özellikteki bireyler her kuşakta seçilip çiftleştirildiği için özellikler kuşaklar boyunca adım adım birikir; her kuşak yıllar sürdüğünden artış da yıllara yayılır.",3,
  "Yöntemi doğru adlandırıp artışın kuşaklar boyunca birikmesini açıklamayan cevap 1 puan; kuşak kavramını kullanıp yöntemi adlandırmayan cevap 2 puan."),
 ("Verimdeki artışın tamamının ıslahtan kaynaklandığı kesin olarak söylenebilir mi? Bir gerekçe yazınız.","Söylenemez; bu yıllarda beslenme, barınak koşulları ve veteriner bakımı da iyileşmiş olabilir. Bu çevre etkileri de verimi artırmış olabilir.",2,
  "\"Söylenemez\" deyip başka bir etken örneği vermeyen cevap 1 puan.")],"P54")
# O5
CIZ["P55"]=diyalog([("Tarık","Klonlanan bir köpek, kopyalandığı köpeğin anılarını ve öğrendiği davranışları da taşır."),
                    ("Umay","Klonlanan köpeğin genleri kopyalandığı köpeğinkiyle aynıdır ama beslenme ve eğitim farklıysa görünüş ve davranışları bazı yönlerden farklı olabilir."),
                    ("Volkan","Klonlanan köpek, kopyalandığı köpekle aynı yaştadır.")])
o("gorus_degerlendirme","orta",
"Bir televizyon haberinde, ölen bir evcil köpeğin hücrelerinden klonlanan yavru köpek tanıtılıyor. Haberi izleyen öğrenciler şu yorumları yapıyor.",
[("Hangi öğrencinin yorumu bilimsel bilgiyle uyumludur? Gerekçesiyle açıklayınız.","Umay'ın; klonun genleri aynıdır ama görünüş ve davranış genlerle birlikte çevre koşullarından da etkilenir.",2,
  "Umay'ı seçip gerekçede çevrenin etkisini belirtmeyen cevap 1 puan."),
 ("Tarık'ın yorumundaki yanlışı açıklayınız.","Anılar ve öğrenilmiş davranışlar genlerde yazılı değildir; köpeğin yaşamı boyunca öğrenilir. Klonlamada yalnız genler kopyalanır, anılar aktarılmaz.",2,
  "\"Anılar aktarılmaz\" deyip öğrenmenin yaşam boyunca gerçekleştiğini belirtmeyen cevap 1 puan."),
 ("Volkan'ın yorumunu Dolly örneğinden yararlanarak değerlendiriniz.","Yanlıştır; klon yeni bir embriyodan gelişerek doğar. Dolly de doğduğunda çekirdeğini veren A koyunundan yıllarca gençti.",3,
  "\"Yanlış\" deyip klonun yeni doğduğunu açıklayan ama Dolly örneğini kullanmayan cevap 2 puan; yalnız \"yanlış\" diyen cevap 1 puan.")],"P55")
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Bir araştırma ekibi, domates bitkilerine soğuğa dayanıklılık sağladığı düşünülen bir gen aktarmıştır. Ekipte gen aktarılmış domates fideleri, gen aktarılmamış aynı çeşit fideler, ısısı ayarlanabilen iki iklim dolabı ve gerekli toprak, saksı ve su bulunmaktadır.",
[("Ekibin sınayacağı bir hipotez yazınız.","Gen aktarılmış domates fideleri, soğukta gen aktarılmamış fidelere göre daha az zarar görür (daha çok hayatta kalır).",2,
  "Gen ile soğuğa dayanıklılık arasında ilişki kurup karşılaştırma yapılacak grubu belirtmeyen hipotez 1 puan."),
 ("Deneyin düzeneğini kurunuz: grupları, bağımsız ve bağımlı değişkenleri ve sabit tutulacak üç değişkeni yazınız.","Gruplar: gen aktarılmış fideler ve gen aktarılmamış fideler (kontrol), ikisi de aynı soğuk iklim dolabında. Bağımsız değişken: genin aktarılmış olup olmaması. Bağımlı değişken: belirli süre sonunda hayatta kalan fide sayısı ya da yaprak hasarı. Sabit: sıcaklık, saksı ve toprak, sulama, ışık, fidelerin yaşı ve sayısı.",3,
  "Grupları ve değişkenleri doğru verip yalnız bir ya da iki sabit değişken yazan cevap 2 puan; yalnız grupları belirten cevap 1 puan."),
 ("Deneyin sonuçlarının güvenilir olması için ne yapılmalıdır? İki öneri yazınız.","Her grupta çok sayıda fide kullanılmalı; deney birkaç kez tekrarlanmalı; fidelerin yerleri dolap içinde karıştırılmalı.",2,
  "Tek bir uygun öneri yazan cevap 1 puan.")])
# O7
GEM["P57"]=("""Four panels side by side showing the steps of bud (chip) grafting on a young tree in a nursery, textbook illustration, close-up side view. Panel 1: a hand with a small grafting knife cutting a single bud with a thin shield of bark from a branch of a cultivated apricot tree (a few ripe orange apricots on that branch). Panel 2: a T-shaped cut made in the bark of a young wild plum seedling stem (the rootstock), with its roots in the soil visible. Panel 3: the apricot bud slipped into the T-cut and tightly wrapped with grafting tape, the bud itself left uncovered. Panel 4: one year later: a new shoot growing from the inserted bud, the plum stem above it cut away; the young tree's roots are those of the plum seedling. No text, no numbers, no arrows.""",["1","2","3","4"])
o("neden_sonuc","kolay",
"Bir fidanlıkta çalışan Ahmet Usta, yabani erik fidanlarına kayısı gözü aşılıyor. Aşılamanın adımları fotoğraflardaki gibidir.",
[("Fotoğraflarda anaç ve kalemin (gözün) hangi bitkilerden alındığını yazınız.","Anaç yabani erik fidanıdır; kalem (göz) kayısı ağacından alınmıştır.",2,
  "Yalnız birini doğru belirten cevap 1 puan."),
 ("Aşılanan gözden gelişen ağaç hangi meyveyi verir? Nedenini açıklayınız.","Kayısı verir; gözden gelişen dalların hücreleri kayısı ağacının genlerini taşır, anacın genleri kaleme geçmez.",3,
  "\"Kayısı\" deyip genlerin kalemden geldiğini açıklamayan cevap 1 puan; genleri belirtip anaçtan gen geçmediğini söylemeyen cevap 2 puan."),
 ("Bahçıvanların kayısı tohumu ekmek yerine aşılamayı tercih etmesinin bir nedenini yazınız.","Aşılamayla elde edilen ağaç, kalemin alındığı ağacın meyvesinin aynısını verir ve daha kısa sürede meyveye durur; tohumdan gelişen ağacın meyvesi ana ağaçtan farklı olabilir. Ayrıca anaç dayanıklı kök sağlar.",2,
  "Yalnız \"daha kolay\" gibi gerekçesiz bir neden yazan cevap 0 puan; geçerli bir nedeni açıklamadan belirten cevap 1 puan.")],"P57")
# O8
GEM["P58"]=("""One panel, top view of a school desk with a paper model activity. On the left, a long horizontal paper strip with a repeating coloured block pattern representing a bacterium's DNA, formed into a circle (ring) and taped closed. In the middle, a second long straight paper strip of a different colour pattern representing human DNA, with one short segment in bright yellow marked off by two small scissors cut lines. A pair of scissors and a roll of transparent tape lie beside the strips. On the right, the same bacterial paper ring has been cut open and the bright yellow segment has been taped into it, forming a slightly larger ring. No letters, no numbers, no text.""",["İnsan DNA'sı ve bakteri halkası","Yeni halka"])
o("model_benzetme","orta",
"Biyoloji öğretmeni Selin Hanım, renkli kâğıt şeritler, makas ve bantla bir model etkinliği yapıyor. Modelin başlangıcı ve sonu görselde gösterilmiştir. Kâğıt halka bir bakterinin DNA'sını, düz şerit insan DNA'sını, sarı bölüm ise insülin genini temsil etmektedir.",
[("Bu model hangi biyoteknoloji uygulamasını temsil etmektedir? Modeldeki adımları gerçek uygulamadaki adımlarla eşleştiriniz.","Gen aktarımını (insülin üreten bakteri elde edilmesini) temsil eder. Sarı bölümün kesilmesi insan DNA'sından insülin geninin çıkarılması, halkanın açılıp sarı bölümün eklenmesi genin bakteri DNA'sına yerleştirilmesidir.",3,
  "Uygulamayı doğru adlandırıp adımlardan yalnız birini eşleştiren cevap 2 puan; yalnız uygulamayı adlandıran cevap 1 puan."),
 ("Yeni halkayı taşıyan bakteri çoğaldığında ne olur? Açıklayınız.","Bakteri bölündükçe insülin geni de yeni bakterilere aktarılır; geni taşıyan bütün bakteriler insan insülini üretir.",2,
  "Bakterilerin insülin ürettiğini yazıp genin yeni bakterilere aktarıldığını belirtmeyen cevap 1 puan."),
 ("Bu modelin gerçek uygulamayı temsil etmede eksik kaldığı bir yönü yazınız.","Gerçekte gen ve DNA gözle görülmez, makas ve bant yerine özel enzimler kullanılır; ayrıca kâğıt halka çoğalamaz ve insülin üretemez.",2,
  "Model ile gerçek arasında bir fark yazıp açıklamayan cevap 1 puan.")],"P58")
# O9
CIZ["P59"]=kartlar([("1","Biyoteknoloji ile genetik mühendisliği aynı anlama gelir."),("2","Aşılamada kalemden gelişen dallar, kalemin alındığı bitkinin meyvesini verir."),
                    ("3","Klonlanan bir canlı, yumurtasını veren canlıya benzer."),("4","Gen aktarımıyla bakterilere insan proteinleri ürettirilebilir.")],ncol=2,w=32,kw=2.85)
o("hata_bulma","orta",
"Ebru, biyoteknoloji konusunun özetini dört kartla hazırlıyor. Öğretmeni kartlardan ikisinde hata olduğunu söylüyor.",
[("Hatalı kartları belirleyiniz.","1 ve 3 numaralı kartlar.",2,
  "Hatalı kartlardan yalnız birini doğru belirleyen cevap 1 puan."),
 ("Hatalı kartların her birini doğru biçimde yeniden yazınız.","1: Genetik mühendisliği, biyoteknolojinin canlıların genlerine doğrudan müdahale eden bir alanıdır; her biyoteknoloji uygulaması genetik mühendisliği değildir. 3: Klonlanan canlı, kalıtsal bilgiyi taşıyan çekirdeği veren canlıya benzer.",3,
  "İki kartı da düzeltip yalnız birinde doğru gerekçe veren cevap 2 puan; yalnız bir kartı doğru düzelten cevap 1 puan."),
 ("4 numaralı karttaki bilgiye günlük yaşamdan bir örnek veriniz ve insanlara yararını yazınız.","İnsülin geni aktarılmış bakterilerle insan insülini üretilir; diyabet hastaları için bol ve insanınkiyle aynı insülin elde edilir.",2,
  "Örnek verip yararını yazmayan cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=tab(["Kavanoz","İçerik","Sıcaklık","1. gün kalan petrol (%)","7. gün kalan petrol (%)"],
   [["1","Deniz suyu + petrol","25 °C","100","96"],["2","Deniz suyu + petrol + petrol parçalayan bakteri","25 °C","100","35"],
    ["3","Deniz suyu + petrol + petrol parçalayan bakteri","5 °C","100","80"]],w=[8,24,8,11,11])
o("veri_yorumlama","zor",
"Bir çevre laboratuvarında, deniz kirliliğini temizlemek için kullanılabilecek bakteriler inceleniyor. Araştırmacılar üç kavanozda kalan petrol miktarını bir hafta boyunca izliyor.",
[("1 ve 2 numaralı kavanozların karşılaştırılmasından hangi sonuca ulaşılır? Verilerle açıklayınız.","Bakteriler petrolü parçalamıştır; bakteri bulunmayan 1. kavanozda petrolün %96'sı kalırken bakterili 2. kavanozda %35'i kalmıştır.",2,
  "Sonucu doğru yazıp tablodan değer kullanmayan cevap 1 puan."),
 ("2 ve 3 numaralı kavanozların karşılaştırılmasından çıkan sonucu ve bu sonucun, bakterilerin kullanılacağı denizi seçerken nasıl işe yarayacağını açıklayınız.","Bakterilerin petrolü parçalama hızı sıcaklıktan etkilenir; soğukta (5 °C) petrolün %80'i kalmıştır. Bu bakteriler ılık denizlerde daha etkilidir; soğuk denizler için başka bakteriler ya da yöntemler düşünülmelidir.",3,
  "Sıcaklığın etkisini belirtip karar vermeyle ilişkilendirmeyen cevap 2 puan; yalnız \"soğukta az parçaladı\" diyen cevap 1 puan."),
 ("Bu uygulamanın biyoteknoloji sayılmasının nedenini yazınız.","Çevre kirliliği sorununun çözümünde canlılardan (bakterilerden) yararlanılmaktadır.",2,
  "\"Bakteri kullanılıyor\" deyip bir soruna çözüm üretildiğini belirtmeyen cevap 1 puan.")],"P60")
# O11
CIZ["P61"]=tab(["Seçenek","Yöntem","Süre","Beklenen sonuç"],
   [["K","Hastalığa dayanıklı yabani papayalarla çaprazlayıp yıllarca seçim yapmak (ıslah)","10-15 yıl","Dayanıklılık kazandırılabilir ama meyve kalitesi düşebilir"],
    ["L","Virüse karşı koruma sağlayan geni papayaya aktarmak (gen aktarımı)","3-4 yıl","Meyve kalitesi korunarak dayanıklılık kazandırılabilir"],
    ["M","En güzel meyveli papayanın klonlarını üretmek (klonlama)","1-2 yıl","Meyve kalitesi korunur ama dayanıklılık kazandırılmaz"]],w=[8,30,8,24])
o("karar_tasarim","orta",
"Bir adada papaya bahçelerinin çoğu yeni bir virüs hastalığı nedeniyle kurumaya başlamıştır. Çiftçiler kooperatifi, adanın ekonomisi için hızlı bir çözüm arıyor ve uzmanların sunduğu üç seçeneği tabloda inceliyor.",
[("Kooperatifin hem hızlı hem de meyve kalitesini koruyan bir çözüm istediği düşünüldüğünde hangi seçenek en uygundur? Tablodan iki bilgiyle gerekçelendiriniz.","L seçeneği; sonuç 3-4 yılda alınır ve meyve kalitesi korunarak dayanıklılık kazandırılabilir.",3,
  "L'yi seçip yalnız bir bilgiyle gerekçelendiren cevap 2 puan; M'yi hızlı olduğu için seçen cevap 1 puan."),
 ("M seçeneğinin en hızlı yöntem olduğu hâlde sorunu neden çözmeyeceğini açıklayınız.","Klonlar ana bitkinin genetik kopyasıdır; ana bitki virüse dayanıksızsa klonları da dayanıksız olur.",2,
  "Klonların dayanıklılık kazanmayacağını yazıp ana bitkinin genetik kopyası olmalarıyla ilişkilendirmeyen cevap 1 puan."),
 ("K seçeneğinin L'ye göre neden daha uzun sürdüğünü açıklayınız.","Islahta istenen özellik kuşaklar boyunca çaprazlama ve seçimle bir araya getirilir; her kuşak zaman alır. Gen aktarımında gen doğrudan aktarıldığı için bu süreç kısalır.",2,
  "Kuşaklar boyunca seçimden söz edip gen aktarımıyla karşılaştırmayan cevap 1 puan.")],"P61")
# O12
GEM["P62"]=("""Four panels side by side, textbook illustration of a famous frog cloning experiment. Panel 1: a tadpole of a dark-green, normally pigmented frog strain, with a small circular inset showing a single intestinal cell with its nucleus being sucked into a thin glass pipette. Panel 2: an egg of an albino frog strain (pale cream colour) under a microscope needle; a small ultraviolet beam is destroying the egg's own nucleus. Panel 3: the dark nucleus being injected into the pale enucleated egg with the thin pipette. Panel 4: the adult frog that developed from this egg: clearly dark green and normally pigmented, like the strain in panel 1, not albino. No text, no numbers, no arrows.""",["1","2","3","4"])
o("hipotez_sinama","zor",
"1960'larda bir bilim insanı, \"Bir vücut hücresinin çekirdeği, tam bir canlıyı oluşturacak kalıtsal bilginin tamamını taşır.\" hipotezini kurbağalarla sınadı. Deneyin adımları görselde gösterilmiştir.",
[("Deneyde çekirdek alınan kurbağa ile yumurtası kullanılan kurbağanın farklı renkli soylardan seçilmesinin amacını açıklayınız.","Gelişen kurbağanın kalıtsal bilgisinin hangi hücreden geldiğini rengine bakarak anlayabilmek; yavru, çekirdeği veren soyun rengine benzerse kalıtsal bilgi çekirdekten gelmiştir.",3,
  "Amacın ayırt etmek olduğunu yazıp nasıl ayırt edileceğini açıklamayan cevap 2 puan; yalnız \"farklı olsun diye\" diyen cevap 0 puan, renkle ilgili belirsiz bir açıklama 1 puan."),
 ("Deneyin sonucu hipotezi destekler mi? Görseldeki bilgiyle açıklayınız.","Destekler; yumurtanın kendi çekirdeği yok edilmiş, yalnız bağırsak hücresinin çekirdeği kullanılmıştır ve bu yumurtadan çekirdeği veren soy gibi koyu yeşil, tam bir kurbağa gelişmiştir.",2,
  "\"Destekler\" deyip kurbağanın çekirdeği veren soya benzediğini belirtmeyen cevap 1 puan."),
 ("Bu deney ile Dolly'nin elde edilmesi arasındaki bir benzerliği yazınız.","İkisinde de bir vücut hücresinin çekirdeği, çekirdeği çıkarılmış ya da yok edilmiş bir yumurtaya aktarılmış ve çekirdeği veren canlının genetik kopyası elde edilmiştir.",2,
  "Benzerliği yazıp çekirdek aktarımından söz etmeyen cevap 1 puan.")],"P62")
# O13 — çözüm tasarlatan
GEM["P63"]=("""One panel: a coastal agricultural plain in a dry region, side view. In the foreground, a farm field with patchy, stunted, yellowing wheat; the soil surface shows white salt crusts in many places. A farmer stands at the field edge looking worried. In the middle distance, a small area of the same field where a few wheat plants are noticeably taller and greener among the stunted ones. In the background, the sea and a small irrigation canal. No text, no numbers.""",[])
o("cozum_tasarimi","zor",
"Kıyıya yakın bir ovada sulama sonucu toprakta tuz birikmiş ve buğday verimi çok düşmüştür. Bir tarım müdürlüğü, çiftçilere biyoteknoloji yöntemleriyle uzun vadeli bir çözüm sunmak istiyor. Tarladaki durum görselde gösterilmiştir.",
[("Görselde çözüm için umut veren gözlemi yazınız ve bu gözlemin ıslahta nasıl kullanılabileceğini açıklayınız.","Tuzlu tarlada bazı buğday bitkileri diğerlerinden daha uzun ve yeşildir; bunlar tuza daha dayanıklı olabilir. Bu bitkilerin tohumları toplanıp verimli çeşitlerle çaprazlanabilir ve kuşaklar boyunca en dayanıklılar seçilerek tuza dayanıklı bir çeşit geliştirilebilir.",3,
  "Dayanıklı görünen bitkileri fark edip ıslah adımlarını (seçme ve çaprazlama) açıklamayan cevap 1 puan; adımları açıklayıp kuşaklar boyunca tekrarı belirtmeyen cevap 2 puan."),
 ("Islaha ek olarak kullanılabilecek bir genetik mühendisliği yöntemini öneriniz ve bu yöntemin ıslaha göre bir üstünlüğünü yazınız.","Tuzlu ortamda yaşayabilen başka bir bitkiden tuza dayanıklılık geni buğdaya aktarılabilir (gen aktarımı). Sonuç daha kısa sürede alınır ve buğdayla çaprazlanamayan türlerin genleri de kullanılabilir.",2,
  "Yöntemi önerip üstünlüğünü yazmayan cevap 1 puan."),
 ("Geliştirilen yeni çeşidin gerçekten tuza dayanıklı olup olmadığı nasıl sınanabilir? Kısaca açıklayınız.","Yeni çeşit ile eski çeşit aynı tuzlu tarlada, aynı sulama ve gübreyle yetiştirilir; hasatta verimleri karşılaştırılır.",2,
  "Karşılaştırma önerip koşulların aynı tutulacağını belirtmeyen cevap 1 puan.")],"P63")
# O14
GEM["P64"]=("""Six panels in one row, each showing one product on a plain light background, flat textbook illustration, no packaging text or logos. Panel 1: a bowl of white yogurt with a spoon. Panel 2: a slice of white cheese on a small plate. Panel 3: a jar of pickled cucumbers and peppers. Panel 4: a medical insulin pen with a small vial beside it. Panel 5: a corn cob with healthy kernels next to a small green caterpillar lying dead on a leaf (suggesting insect resistance). Panel 6: a bowl of golden-yellow cooked rice. No text, no numbers, no labels.""",["1","2","3","4","5","6"])
o("siniflandirma","kolay",
"Bir market rafında biyoteknoloji yöntemleriyle üretilmiş altı ürün yan yana dizilmiştir. 4. üründeki insülin gen aktarılmış bakterilerle, 5. üründeki mısır böceklere dayanıklılık geni aktarılmış bitkilerden, 6. üründeki pirinç A vitamini öncülü genleri aktarılmış bitkilerden elde edilmiştir.",
[("Ürünleri geleneksel biyoteknoloji ve modern biyoteknoloji (genetik mühendisliği) ürünleri olarak iki gruba ayırınız.","Geleneksel: 1 (yoğurt), 2 (peynir), 3 (turşu). Modern: 4 (insülin), 5 (böceklere dayanıklı mısır), 6 (sarı pirinç).",3,
  "Altı üründen beşini doğru gruba yerleştiren cevap 2 puan; dördünü doğru yerleştiren cevap 1 puan."),
 ("Gruplandırmada kullandığınız ölçütü açıklayınız.","Geleneksel ürünlerde mikroorganizmalardan yararlanılır ama genleri değiştirilmez; modern ürünlerde canlıların genlerine doğrudan müdahale edilir (gen aktarılır).",2,
  "Ölçütü yalnız \"eski-yeni\" gibi zaman üzerinden açıklayan cevap 1 puan."),
 ("Geleneksel ürünlerden birinin yapımında hangi canlılardan yararlanıldığını yazınız.","Yoğurt ve peynir yapımında bakterilerden (ve peynirde mayalardan), turşu yapımında bakterilerden yararlanılır.",2,
  "Canlı türünü belirtmeden yalnız \"mikrop\" gibi belirsiz bir ifade kullanan cevap 1 puan.")],"P64")
# O15 — deney tasarlatan
GEM["P65"]=("""One panel: gardening materials laid out neatly on a white table, seen from slightly above. From left to right: one healthy African violet plant in a pot with purple flowers and many fleshy, hairy leaves; a small pair of clean scissors; four identical small glasses of water; four identical small pots; a bag of potting soil; a small watering can. Nothing else on the table. No people, no text, no numbers, no labels readable.""",[])
o("deney_tasarimi","orta",
"Bir öğrenci, menekşe bitkisinin yapraklarından yeni bitkiler yetiştirmenin bir klonlama yöntemi olduğunu göstermek istiyor. Kullanabileceği malzemeler görseldeki gibidir.",
[("Malzemeleri kullanarak yapraklardan yeni menekşeler yetiştirme adımlarını yazınız.","1) Ana menekşeden dört sağlıklı yaprak, saplarıyla birlikte makasla kesilir. 2) Yaprak sapları su dolu bardaklara konur ve kökler çıkana kadar aydınlık bir yerde bekletilir. 3) Köklenen yapraklar toprak dolu saksılara dikilir. 4) Düzenli sulanarak yeni bitkilerin gelişmesi beklenir.",3,
  "Yaprakların kesilip köklendirilmesini ve dikilmesini yazıp sıralamayı ya da köklenme aşamasını eksik bırakan cevap 2 puan; yalnız \"yaprağı toprağa dikerim\" diyen cevap 1 puan."),
 ("Yeni menekşelerin ana bitkinin klonu olduğunu nasıl gösterirsiniz? Bir gözlem önerisi yazınız.","Yeni bitkiler çiçek açtığında çiçek renklerini, yaprak biçimlerini ve tüylülüklerini ana bitkininkilerle karşılaştırırım; hepsi aynıysa ana bitkinin kopyası oldukları desteklenir.",2,
  "Karşılaştırmayı önerip hangi özelliklere bakılacağını belirtmeyen cevap 1 puan."),
 ("Bu çoğaltma yöntemi ile tohumla çoğaltma arasındaki temel farkı açıklayınız.","Yapraktan çoğaltmada yeni bitkiler tek bir ana bitkinin genetik kopyasıdır; tohum ise iki ebeveynin üreme hücrelerinden oluştuğu için ondan gelişen bitkiler farklı özellikler taşıyabilir.",2,
  "Farkı yazıp genetik kopya kavramını kullanmayan cevap 1 puan.")],"P65")
