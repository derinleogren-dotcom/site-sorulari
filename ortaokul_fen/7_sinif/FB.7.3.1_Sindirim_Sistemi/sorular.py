KOD="FB.7.3.1"; AD="Sindirim sistemini oluşturan yapı ve organların görevlerini model üzerinde bilimsel olarak gözlemleyebilme"
from ciz import *
import textwrap
import matplotlib.patches as mp
# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35"):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3)
def _ok(ax,a,b,et=None,fs=9,c="#444",dy=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

def tbl(baslik,satir,gen=(6.0,2.0),gw=None,fs=9):
    """Sarmalı tablo: hücre metni sütun genişliğine göre satıra bölünür, taşma olmaz."""
    W=gen[0]-.25; n=len(baslik); R=[list(map(str,baslik))]+[list(map(str,r)) for r in satir]
    if gw is None: gw=[min(max(max(len(r[j]) for r in R),5),34) for j in range(n)]
    cw=[W*g/sum(gw) for g in gw]; cpi=72/(fs*.62)
    rows=[["\n".join(textwrap.wrap(c,max(4,int((cw[j]-.12)*cpi)))) or "" for j,c in enumerate(r)] for r in R]
    lh=fs*1.22/72; rh=[max(c.count("\n")+1 for c in r)*lh+.13 for r in rows]; H=sum(rh)
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(-H,0); ax.axis("off"); y=0
        for i,r in enumerate(rows):
            x=0
            for j,c in enumerate(r):
                ax.add_patch(Rectangle((x,y-rh[i]),cw[j],rh[i],fc="#dbe8f5" if i==0 else "white",ec="#333",lw=.9))
                ax.text(x+cw[j]/2,y-rh[i]/2,c,ha="center",va="center",fontsize=fs,weight="bold" if i==0 else "normal",linespacing=1.1)
                x+=cw[j]
            y-=rh[i]
    return (f,(W+.25,H+.25))

def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.2,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.5,5.0,8.5]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=14,fs=9); k+=1
                hed=[(X[lv+1]-1.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.05,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if et=="D" else -.2),et,ha="center",va="center",fontsize=9,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.65,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6.0,4.6))

def cizgi_kirik(x,y,xl,yl,etiket=True,gen=(5.4,3.0)):
    def f(ax):
        ax.plot(x,y,"-o",c="#1565c0")
        if etiket:
            for a,b in zip(x,y): ax.text(a,b+max(y)*.04,f"{b:g}",ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_ylim(0,max(y)*1.18); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
_KUL=set()
def _yeni(g):
    # soru, kendinden hemen önce tanımlanan (henüz kullanılmamış) görseli alır
    if g is None:
        y=[a for a in list(CIZ)+list(GEM) if a not in _KUL]
        assert len(y)<=1, y
        g=y[0] if y else None
    if g: _KUL.add(g)
    return g
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    g=_yeni(g)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    g=_yeni(g)
    if g: d["g"]=g
    O.append(d)


def kartlar(liste,gen=(6.0,2.6),sutun=2,w=26):
    def f(ax):
        n=len(liste); sat=(n-1)//sutun+1
        for i,(et,t) in enumerate(liste):
            x=(i%sutun)*5.2; y=-(i//sutun)*1.5
            ax.add_patch(mp.FancyBboxPatch((x,y-.55),4.8,1.1,boxstyle="round,pad=.05",fc="#fffde7",ec="#f9a825",lw=1.3))
            ax.text(x+.35,y,et,ha="center",va="center",fontsize=11,weight="bold",color="#e65100")
            ax.text(x+.7,y,textwrap.fill(t,w),va="center",fontsize=9)
        ax.set_xlim(-.2,sutun*5.2-.2); ax.set_ylim(-(sat-1)*1.5-.75,.75); ax.axis("off")
    return (f,gen)


def g2(c,gen): return (c[0],gen)

def tupler(liste,gen=(6.0,2.9)):
    """liste: (etiket, içerik metni, sıvı rengi)"""
    def f(ax):
        n=len(liste)
        for i,(et,ic,rk) in enumerate(liste):
            x=i*2.3
            ax.add_patch(mp.FancyBboxPatch((x-.32,.35),.64,2.5,boxstyle="round,pad=0.02,rounding_size=.3",fc="white",ec="#455a64",lw=1.4))
            ax.add_patch(mp.FancyBboxPatch((x-.3,.37),.6,1.4,boxstyle="round,pad=0.0,rounding_size=.28",fc=rk,ec="none",alpha=.85))
            ax.text(x,3.1,et,ha="center",fontsize=11,weight="bold")
            ax.text(x,.15,textwrap.fill(ic,17),ha="center",va="top",fontsize=9,linespacing=1.1)
        ax.set_xlim(-1.15,(n-1)*2.3+1.15); ax.set_ylim(-1.7,3.5); ax.axis("off")
    return (f,gen)

def kanal(adim,yan=None,gen=(6.0,3.0),w=11):
    """Sindirim yolu akış şeması: adim iki satıra yılan biçiminde dizilir; yan={indeks: metin} kanala kesik okla bağlanan kutular"""
    yan=yan or {}
    def f(ax):
        n=len(adim); k=(n+1)//2
        P=[(i*2.4,2.2) if i<k else ((k-1-(i-k))*2.4,0) for i in range(n)]
        for i,(x,y) in enumerate(P):
            _kutu(ax,x,y,adim[i],w=w,fs=9)
            if i<n-1:
                x2,y2=P[i+1]
                if y==y2: _ok(ax,(x+.75 if x2>x else x-.75,y),(x2-.75 if x2>x else x2+.75,y))
                else: _ok(ax,(x,y-.42),(x2,y2+.42))
        for i,t in yan.items():
            x,y=P[i]; yy=y+1.55 if y>1 else y-1.55
            _kutu(ax,x+(.0),yy,t,fc="#fff3e0",ec="#ef6c00",w=w,fs=9)
            ax.annotate("",(x,y+(.38 if y>1 else -.38)),(x,yy-(.36 if y>1 else -.36)),arrowprops=dict(arrowstyle="-|>",lw=1.2,ls="--",color="#ef6c00"))
        xs=[p[0] for p in P]; ax.set_xlim(min(xs)-1.2,max(xs)+1.2)
        lo=-1.9 if any(P[i][1]<1 for i in yan) else -.6; hi=3.75 if any(P[i][1]>1 for i in yan) else 2.8
        ax.set_ylim(lo,hi); ax.axis("off")
    return (f,gen)

def iki_kutu(b1,l1,b2,l2,gen=(6.0,2.8)):
    def f(ax):
        for x0,b,L,fc,ec_ in ((0,b1,l1,"#e3f2fd","#1565c0"),(5.2,b2,l2,"#fce4ec","#ad1457")):
            ax.add_patch(mp.FancyBboxPatch((x0,0),4.8,len(L)*1.0+.2,boxstyle="round,pad=.1",fc=fc,ec=ec_,lw=1.4))
            ax.text(x0+2.4,len(L)*1.0+.55,b,ha="center",fontsize=10.5,weight="bold",color=ec_)
            for j,t in enumerate(L):
                ax.text(x0+.2,len(L)*1.0-.4-j*1.0,"• "+textwrap.fill(t,34).replace("\n","\n   "),va="center",fontsize=9,linespacing=1.1)
        m=max(len(l1),len(l2)); ax.set_xlim(-.2,10.2); ax.set_ylim(-.2,m+.9); ax.axis("off")
    return (f,gen)

def grid(h,sutun=3,w=16):
    sat=(len(h)-1)//sutun+1
    def f(ax):
        for i,t in enumerate(h):
            x=i%sutun; y=-(i//sutun)
            ax.add_patch(Rectangle((x*2,y*1.0),2,1.0,fc="white",ec="#333",lw=1.1))
            ax.text(x*2+.12,y*1.0+.9,str(i+1),fontsize=9,weight="bold",color="#c62828",va="top")
            ax.text(x*2+1,y*1.0+.47,textwrap.fill(t,w),ha="center",va="center",fontsize=9.5)
        ax.set_xlim(-.05,sutun*2+.05); ax.set_ylim(-(sat-1)*1.0-.05,1.05); ax.axis("off")
    W=min(sutun*1.9+.2,6.0); return (f,(W,sat*0.95*W/(sutun*1.9+.2)+.25))

def gbar(kat,seri,adlar,yl,renk=("#1565c0","#ef6c00","#43a047"),gen=(5.6,3.0),ust=100):
    def f(ax):
        x=np.arange(len(kat)); n=len(seri); w=.8/n
        for i,(s,a) in enumerate(zip(seri,adlar)):
            ax.bar(x-.4+w/2+i*w,s,w,color=renk[i],ec="k",label=a)
            for j,v in enumerate(s): ax.text(x[j]-.4+w/2+i*w,v+ust*.02,f"{v:g}",ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(kat); ax.set_ylabel(yl); ax.set_ylim(0,ust*1.15)
        ax.legend(fontsize=9,loc="upper center",ncol=n,bbox_to_anchor=(.5,1.18),frameon=False); ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

def cubuk2(ad,de,yl,gen=(5.2,3.0),renk="#4a90d9",birim=""):
    def f(ax):
        ax.bar(ad,de,color=renk,ec="k",width=.55)
        for i,v in enumerate(de): ax.text(i,v+max(de)*.03,f"{v:g}{birim}",ha="center",fontsize=9)
        ax.set_ylabel(yl); ax.set_ylim(0,max(de)*1.18); ax.spines[["top","right"]].set_visible(False)
        ax.set_xticks(range(len(ad))); ax.set_xticklabels([textwrap.fill(a,14) for a in ad],fontsize=9)
    return (f,gen)

def coklu(x,ys,etik,xl,yl,gen=(5.6,3.1),stil=("-o","-s","-^"),renk=("#1565c0","#ef6c00","#43a047")):
    def f(ax):
        for y,e,s,c in zip(ys,etik,stil,renk): ax.plot(range(len(x)),y,s,c=c,label=e,lw=1.8)
        ax.set_xticks(range(len(x))); ax.set_xticklabels([textwrap.fill(a,12) for a in x],fontsize=9)
        ax.set_ylim(0,112); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3); ax.legend(fontsize=9,loc="lower left")
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

def esles(sol,sag,gen=(6.0,2.6)):
    def f(ax):
        n=max(len(sol),len(sag))
        for i,t in enumerate(sol): _kutu(ax,1.6,n-1-i,t,w=20,fs=9.5)
        for i,t in enumerate(sag): _kutu(ax,7.4,n-1-i,t,fc="#f1f8e9",ec="#558b2f",w=36,fs=9)
        ax.set_xlim(0,10.6); ax.set_ylim(-.6,n-.4); ax.axis("off")
    return (f,gen)

# ================================================================ TEST
# 1
GEM["P01"]=("""A school science-fair model of the human digestive system built from reusable household materials, lying on a large sheet of cardboard on a classroom table, top-down view. A short straight transparent plastic tube runs down from a paper-plate mouth at the top to a pink inflated balloon (the stomach). From the balloon, a long, thin, light-coloured garden hose is coiled many times in the middle of the board (small intestine), and a shorter, much thicker corrugated grey tube frames the coils on three sides like an upside-down U (large intestine), ending at the bottom edge. A brown felt piece sits on the upper left above the balloon (liver). Four small solid dark-grey geometric markers with thin leader lines: a star on the pink balloon, a triangle on the thin coiled hose, a circle on the thick corrugated tube, a square on the straight transparent tube between the mouth and the balloon. No text, letters or numbers.""",[])
q("model-benzetme","görselli","kolay",
"Fen kulübü, sindirim sistemini tanıtmak için hortum, balon ve keçe gibi yeniden kullanılabilir malzemelerle bir maket hazırladı. Maketteki bazı yapılar geometrik işaretlerle gösterilmiştir.\n\n**Maketteki hangi işaret, kimyasal sindirimin tamamlandığı ve sindirilmiş besinlerin kana geçtiği organı temsil etmektedir?**",
["Üçgen","Yıldız","Daire","Kare"],
[None,"Yıldızla gösterilen balon mideyi temsil eder; midede proteinlerin sindirimi başlar ama sindirim tamamlanmaz.",
 "Daireyle gösterilen kalın hortum kalın bağırsaktır; burada su ve mineraller emilir, sindirim gerçekleşmez.",
 "Kareyle gösterilen boru yemek borusudur; lokmayı mideye iletir."],
"İnce, uzun ve çok kıvrımlı hortum ince bağırsağı temsil eder. Besinlerin kimyasal sindirimi ince bağırsakta tamamlanır ve sindirilmiş besinler ince bağırsağın çeperinden kana geçer. 'Daire' çeldiricisi, adı 'kalın' olduğu için kalın bağırsağı daha önemli ya da daha uzun sanan öğrenciyi yakalar.")

# 2
CIZ["P02"]=sindirim_sema({"mide":"K","karaciger":"L","ince":"M","kalin":"N"})
q("sınıflandırma","görselli","kolay",
"Sağlık bilgisi dersinde Kerem, sindirim sistemi şemasında dört yapıyı harflerle işaretledi.\n\n**Şemadaki yapılardan hangisi ürettiği salgıyla yağların fiziksel sindirimine yardım eder?**",
["L","K","M","N"],
[None,"K mide; mide öz suyu proteinlerin kimyasal sindirimini başlatır, yağlara etki eden salgıyı üretmez.",
 "M ince bağırsak; safra burada etki eder ama ince bağırsakta üretilmez.","N kalın bağırsak; su ve mineralleri emer."],
"L ile gösterilen karaciğer safra üretir. Safra ince bağırsağa dökülür ve yağları küçük damlacıklara ayırır; yağların yapısı değişmediği için bu fiziksel sindirimdir. 'M' çeldiricisi, safranın etki ettiği yer ile üretildiği yeri karıştıran öğrenciyi yakalar.")

# 3
CIZ["P03"]=tbl(["Organ","Fiziksel sindirim","Kimyasal sindirim","Emilim"],
 [["Ağız","Var","Var","Yok"],["Yemek borusu","Yok","Yok","Yok"],["Mide","Var","Var","Yok denecek kadar az"],
  ["İnce bağırsak","Var","Var","Var (sindirilmiş besinler, su)"],["Kalın bağırsak","Yok","Yok","Var (su, mineraller)"]],gen=(6.0,2.5),gw=[14,12,12,22])
q("veri yorumlama","görselli","orta",
"Ece, ders kitabındaki bilgileri kullanarak sindirim kanalındaki organlarda gerçekleşen olayları tabloya işledi.\n\n**Ece'nin tablosundan hangi çıkarım yapılabilir?**",
["Kimyasal sindirimin gerçekleştiği her organda fiziksel sindirim de gerçekleşir.",
 "Emilimin gerçekleştiği her organda kimyasal sindirim de gerçekleşir.",
 "Kimyasal sindirim ilk olarak midede başlar.",
 "Sindirim kanalındaki her organda en az bir sindirim türü gerçekleşir."],
[None,"Kalın bağırsakta emilim vardır ama kimyasal sindirim yoktur.","Tabloya göre kimyasal sindirim ağızda başlar.",
 "Yemek borusu ve kalın bağırsakta sindirim gerçekleşmez."],
"Tabloda kimyasal sindirimin gerçekleştiği organlar ağız, mide ve ince bağırsaktır; bu üç organda fiziksel sindirim de 'Var' olarak işaretlenmiştir. Kalın bağırsakta emilim olduğu hâlde sindirim olmadığı için 'emilim olan her organda kimyasal sindirim olur' çıkarımı yanlıştır. Son çeldirici, yemek borusunun lokmayı yalnızca ilettiğini gözden kaçıran öğrenciyi yakalar.")

# 4
CIZ["P04"]=tupler([("1","Nişasta çözeltisi + tükürük","#e3f2fd"),("2","Nişasta çözeltisi + saf su","#e3f2fd"),("3","Saf su + saf su","#f5f5f5"),("4","Saf su + tükürük","#f5f5f5")])
q("deney tasarımı","görselli","orta",
"Defne, tükürüğün nişastayı kimyasal olarak sindirip sindirmediğini araştırıyor. Dört tüpü hazırladı; hepsini aynı sıcaklıkta 20 dakika bekletip ardından iyot çözeltisi ekleyecek. İyot, nişasta varsa koyu mavi renk verir.\n\n**Defne, tüplerden hangi ikisinin sonuçlarını karşılaştırmalıdır?**",
["1 ve 2","1 ve 4","2 ve 3","3 ve 4"],
[None,"4. tüpte nişasta yoktur; iki tüp arasında tükürükten başka nişasta da farklıdır.",
 "Bu iki tüpte de tükürük yoktur; tükürüğün etkisi görülemez.","Bu tüplerde nişasta yoktur; nişastanın sindirimi gözlenemez."],
"Tükürüğün etkisini görmek için iki tüp arasında yalnız tükürüğün bulunup bulunmaması farklı olmalıdır. 1. ve 2. tüplerde aynı nişasta çözeltisi vardır; birine tükürük, diğerine aynı miktarda saf su eklenmiştir. 2. tüp kontrol tüpüdür. '1 ve 4' çeldiricisi, iki değişkeni birden değiştiren öğrenciyi yakalar.")

# 5
# 5
GEM["P05"]=("""A clean white plastic dental model of a human lower jaw with a full set of teeth, seen from above at a slight angle, on a plain light background, like a school anatomy model. Three small solid dark-grey geometric markers, each connected with a thin leader line to one tooth: a star on a flat, thin front tooth with a sharp straight cutting edge (incisor); a triangle on a single pointed cone-shaped tooth beside the front teeth (canine); a circle on a large, broad back tooth with a wide, bumpy grinding surface (molar). No text, letters or numbers.""",[])
q("neden-sonuç","görselli","kolay",
"Diş hekimine giden Yusuf, muayenehanedeki alt çene modelini inceledi. Hekim, modelde üç dişi geometrik işaretlerle gösterdi.\n\n**Modelde daireyle gösterilen geniş yüzeyli dişin sindirime katkısı hangisidir?**",
["Besinleri ezip öğüterek küçük parçalara ayırır; bu fiziksel sindirimdir.",
 "Besinleri ezerken yapılarını değiştirerek kimyasal sindirim yapar.",
 "Besinleri ısırıp koparır ama parçalara ayırmaz.",
 "Besinlerin ağızda kana geçmesini sağlar."],
[None,"Dişler besinin yapısını değiştirmez; yalnız parçalara ayırır.","Isırıp koparma, yıldızla gösterilen ön dişlerin görevidir.",
 "Ağızda besin emilimi gerçekleşmez."],
"Daireyle gösterilen azı dişinin geniş ve tümsekli bir yüzeyi vardır; besinleri ezip öğütür. Besin küçük parçalara ayrılır ama yapısı değişmez; bu nedenle bu olay fiziksel sindirimdir. 'Kimyasal sindirim yapar' çeldiricisi, besinin parçalanmasını yapısının değişmesiyle karıştıran öğrenciyi yakalar.")

# 6
CIZ["P06"]=kanal(["Ağız","Yutak","Yemek borusu","Mide","Kalın bağırsak","İnce bağırsak","Anüs"],gen=(6.0,2.2))
q("hata bulma","görselli","kolay",
"Elif, bir lokma ekmeğin vücutta izlediği yolu akış şemasıyla gösterdi. Öğretmeni şemada bir hata olduğunu söyledi.\n\n**Elif'in akış şemasındaki hata hangisidir?**",
["İnce bağırsak ile kalın bağırsağın sırası yer değiştirmiştir.",
 "Yemek borusu mideden sonra gelmelidir.",
 "Yutak, ağız ile yemek borusu arasında yer almamalıdır.",
 "Karaciğer, mide ile bağırsaklar arasına eklenmelidir."],
[None,"Lokma yemek borusundan geçerek mideye ulaşır; yemek borusu mideden önce gelir.",
 "Yutak, ağız ile yemek borusu arasındaki ortak geçittir; yeri doğrudur.","Karaciğer yardımcı organdır; besinler karaciğerin içinden geçmez."],
"Besin midede bulamaç hâline geldikten sonra önce ince bağırsağa, ardından kalın bağırsağa geçer ve artıklar anüsten atılır. Elif'in şemasında bu iki organın sırası ters yazılmıştır. 'Karaciğer eklenmelidir' çeldiricisi, yardımcı organları sindirim kanalının parçası sanan öğrenciyi yakalar.")

# 7
q("görüş değerlendirme","bağlam","orta",
"Akşam yemeğinden birkaç saat sonra midedeki besin bulamaç hâline gelir. Öğrenciler bunun nasıl gerçekleştiğini tartıştı:\nKaan: Bulamaç yalnızca mide öz suyunun besinleri kimyasal olarak parçalamasıyla oluşur.\nZeynep: Mide kasları kasılıp gevşeyerek besini karıştırır; mide öz suyu da proteinleri kimyasal olarak sindirir. İki sindirim türü birlikte gerçekleşir.\nEmir: Midede yalnız fiziksel sindirim olur; kimyasal sindirim ilk kez ince bağırsakta başlar.\nAzra: Besinler midede kana emildiği için bulamaç kıvamına gelir.\n\n**Hangi öğrencinin açıklaması bilimsel olarak doğrudur?**",
["Zeynep","Kaan","Emir","Azra"],
[None,"Mide kaslarının karıştırma hareketini, yani fiziksel sindirimi gözden kaçırır.",
 "Proteinlerin kimyasal sindirimi midede başlar; kimyasal sindirim ağızda da gerçekleşir.","Midede emilim yok denecek kadar azdır; emilim büyük ölçüde ince bağırsakta olur."],
"Mide kaslı bir organdır; kasılıp gevşeyerek besini parçalar ve mide öz suyuyla karıştırır. Bu fiziksel sindirimdir. Aynı sırada mide öz suyu proteinlerin kimyasal sindirimini başlatır. Bulamaç, iki sindirim türünün birlikte gerçekleşmesiyle oluşur. Emir'in görüşü, kimyasal sindirimin yalnız bağırsakta olduğunu sanan öğrenciyi yakalar.")

# 8
CIZ["P07"]=tbl(["Organ","Besinin kaldığı yaklaşık süre"],[["Ağız","5-30 saniye"],["Yemek borusu","yaklaşık 10 saniye"],["Mide","2-4 saat"],["İnce bağırsak","3-5 saat"],["Kalın bağırsak","10-30 saat"]],gen=(4.4,2.2))
q("veri yorumlama","görselli","orta",
"Yağmur, bir öğün yemeğin sindirim kanalındaki organlarda ne kadar süre kaldığını bir sağlık sitesinden bulup tabloya yazdı.\n\n**Tabloya göre besinin en uzun süre kaldığı organda hangi olay gerçekleşir?**",
["Artıklardaki suyun ve minerallerin emilmesi","Proteinlerin kimyasal sindiriminin başlaması",
 "Nişastanın kimyasal sindiriminin başlaması","Besinlerin kimyasal sindiriminin tamamlanması"],
[None,"Proteinlerin sindirimi midede başlar; mide en uzun süreli organ değildir.","Nişastanın sindirimi ağızda başlar; besin ağızda yalnız birkaç saniye kalır.",
 "Kimyasal sindirim ince bağırsakta tamamlanır; besin orada 3-5 saat kalır."],
"Tabloya göre besin en uzun süre (10-30 saat) kalın bağırsakta kalır. Kalın bağırsakta kimyasal sindirim olmaz; sindirilemeyen artıklardaki su ve mineraller emilir, artıklar katılaşır. 'Kimyasal sindirimin tamamlanması' çeldiricisi, en uzun sürenin en önemli sindirim olayına ait olduğunu sanan öğrenciyi yakalar.")

# 9
CIZ["P08"]=tbl(["Bekleme süresi","İyot eklenince görülen renk"],[["0. dakika","Koyu mavi"],["5. dakika","Mavi"],["10. dakika","Açık mavi"],["15. dakika","Renk değişmedi (iyodun sarımsı kahverengisi)"]],gen=(4.8,2.0),gw=[10,24])
q("deney yorumlama","görselli","orta",
"Alper, nişasta çözeltisine tükürük ekledi ve karışımdan beşer dakika arayla birkaç damla alıp iyot çözeltisiyle test etti. İyot, nişasta varsa koyu mavi renk verir.\n\n**Alper'in tablosundaki sonuçlara göre hangisi söylenebilir?**",
["Tükürük nişastayı zamanla daha küçük birimlere ayırmış; 15. dakikada iyotla saptanacak nişasta kalmamıştır.",
 "Tükürük nişastanın tamamını ilk anda sindirmiştir.",
 "Nişasta miktarı zaman geçtikçe artmıştır.",
 "Renk değişimine nişastayı parçalayan iyot yol açmıştır."],
[None,"0. dakikada renk koyu mavidir; nişastanın hepsi başlangıçta karışımdadır.","Mavi renk zamanla açılmıştır; bu nişastanın azaldığını gösterir.",
 "İyot yalnız nişastayı saptamak için kullanılır; nişastayı parçalamaz."],
"Mavi renk 0. dakikadan 15. dakikaya doğru giderek açılmış, sonunda iyodun kendi rengi görülmüştür. Bu, karışımdaki nişastanın zamanla azaldığını gösterir. Tükürük nişastayı daha küçük birimlere ayırarak kimyasal sindirimini gerçekleştirmiştir. 'İlk anda sindirmiştir' çeldiricisi, kimyasal sindirimin zaman aldığını göz ardı eden öğrenciyi yakalar.")

# 10
GEM["P09"]=("""Two side-by-side magnified, textbook-style cross-section diagrams of a piece of the inner wall of the small intestine, same scale and colours (soft pink tissue, thin red and blue blood vessels). Panel 1: the inner surface is covered with many tall, thin, finger-like projections (villi) standing close together, each with tiny red and blue blood vessels inside. Panel 2: the same piece of wall, but the finger-like projections are short, flattened and worn down, so the inner surface looks almost smooth; the blood vessels are still visible underneath. Plain white background. No text, letters or numbers; leave an empty band under the panels.""",["1. kesit (sağlıklı)","2. kesit"])
q("varsayım","görselli","zor",
"Biyoloji meraklısı Nehir, bir kaynakta ince bağırsak çeperinin iki farklı kişiden alınmış büyütülmüş kesitlerini inceledi. 2. kesitteki kişinin bağırsak çeperinde bir rahatsızlık vardı.\n\n**Bağırsak çeperi kesitlerden ikincisi gibi olan birinde hangi sorun gözlenmesi beklenir?**",
["Sindirilmiş besinlerin kana geçişi azalır.","Besinlerin midede kalma süresi kısalır.",
 "Nişastanın ağızdaki kimyasal sindirimi durur.","Safranın karaciğerde üretimi durur."],
[None,"Kesitlerdeki fark mideye değil, ince bağırsağa aittir.","Ağızdaki sindirim tükürükle olur; bağırsak çeperiyle ilgisi yoktur.",
 "Safra karaciğerde üretilir; bağırsak çeperindeki çıkıntılar safra üretmez."],
"1. kesitte ince bağırsağın iç yüzeyi parmak biçimli çok sayıda çıkıntıyla kaplıdır; bu çıkıntılar emilim yüzeyini büyütür ve içlerindeki kılcal damarlar sindirilmiş besinleri kana alır. 2. kesitte çıkıntılar düzleşmiştir; emilim yüzeyi küçülür ve sindirilmiş besinlerin kana geçişi azalır. 'Midede kalma süresi kısalır' çeldiricisi, ince bağırsağın görevini mideyle karıştıran öğrenciyi yakalar.")

# 11
q("öncüllü çıkarım","öncüllü","kolay",
"Fen öğretmeni Leyla Hanım, sindirime yardımcı organları anlatırken tahtaya üç bilgi yazdı ve öğrencilerden doğru olanları bulmalarını istedi:\nI. Karaciğer, yağların fiziksel sindirimine yardım eden safrayı üretir.\nII. Besinler sindirilirken pankreasın içinden geçer.\nIII. Pankreasın ürettiği öz su, ince bağırsağa dökülür.\n\n**Tahtadaki bilgilerden hangileri doğrudur?**",
ONC,
["III de doğrudur; pankreas öz suyu ince bağırsağa dökülür.","II yanlıştır; pankreas besinlerin geçtiği yolun üzerinde değildir.",None,"II yanlıştır; karaciğerin safra ürettiği bilgisi (I) doğrudur."],
"Karaciğer safra üretir; safra ince bağırsağa dökülerek yağları küçük damlacıklara ayırır (I doğru). Pankreas sindirim kanalının bir parçası değildir; besinler içinden geçmez (II yanlış). Pankreasın ürettiği öz su bir kanalla ince bağırsağa dökülür ve kimyasal sindirime katılır (III doğru). 'II ve III' çeldiricisi, yardımcı organları sindirim kanalı sanan öğrenciyi yakalar.",sira=True,dogru="I ve III")

# 12
CIZ["P10"]=iki_kutu("Fiziksel sindirim",["Azı dişlerinin cevizi öğütmesi","Mide kaslarının besini karıştırması","Safranın yağları küçük damlacıklara ayırması"],
                    "Kimyasal sindirim",["Tükürüğün nişastayı daha küçük birimlere ayırması","Mide öz suyunun proteinleri parçalaması","Dilin lokmayı tükürükle karıştırması"])
q("sınıflandırma","görselli","zor",
"Ayşe, sindirim kanalında gerçekleşen altı olayı fiziksel ve kimyasal sindirim olarak iki gruba ayırdı. Öğretmeni, olaylardan birinin yanlış gruba yazıldığını söyledi.\n\n**Ayşe'nin gruplandırmasında yanlış gruba yazılan olay hangisidir?**",
["Dilin lokmayı tükürükle karıştırması","Safranın yağları küçük damlacıklara ayırması",
 "Mide öz suyunun proteinleri parçalaması","Mide kaslarının besini karıştırması"],
[None,"Safra yağların yapısını değiştirmez, yalnız küçük damlacıklara ayırır; bu fiziksel sindirimdir.",
 "Proteinlerin daha küçük birimlere ayrılması yapının değiştiği kimyasal sindirimdir.","Kasların karıştırması besinin yapısını değiştirmez; fiziksel sindirimdir."],
"Kimyasal sindirimde besinler sindirim sıvılarındaki enzimlerle daha küçük yapı birimlerine ayrılır ve yapıları değişir. Dilin lokmayı tükürükle karıştırması besinin yapısını değiştirmez; bu bir fiziksel sindirim olayıdır. 'Safra' çeldiricisi, safrayı yağları kimyasal olarak sindiren bir enzim sanan öğrenciyi yakalar.")

# 13
GEM["P11"]=("""Three equal panels in one row, side view, on a plain table. A long, soft, light-coloured fabric tube (like a thin stocking leg) lies horizontally, and a small orange ball is inside it, visible as a bulge. Two hands squeeze the tube tightly just behind the ball. Panel 1: the ball is near the left end of the tube, hands squeezing just to the left of the ball. Panel 2: the ball is in the middle of the tube, hands squeezing just to the left of it. Panel 3: the ball is near the right end of the tube, hands squeezing just to the left of it. The tube is otherwise relaxed. A thin arrow above each panel points to the right. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3"])
q("model-benzetme","görselli","orta",
"Fen dersinde Ömer, içine top yerleştirdiği kumaş bir boruyu topun hemen arkasından sıkarak topu ileri itti. Modelin üç aşaması fotoğraflandı.\n\n**Fotoğraflardaki model, sindirim sisteminde hangi olayı açıklamak için kullanılmıştır?**",
["Yemek borusu kaslarının sırayla kasılıp gevşeyerek lokmayı mideye doğru itmesi",
 "Lokmanın yalnızca yer çekimi etkisiyle mideye düşmesi",
 "Tükürüğün nişastayı daha küçük birimlere ayırması",
 "Sindirilmiş besinlerin ince bağırsak çeperinden kana geçmesi"],
[None,"Modelde top yatay borudadır; ilerlemeyi yer çekimi değil, sıkıştırma sağlar.","Modelde bir sıvının besine etkisi yoktur; yalnız itme hareketi vardır.",
 "Modelde top borunun içinden çıkmaz; emilim gösterilmez."],
"Modelde eller topun hemen arkasını sıkarak topu ileri iter; sıkılan bölge her aşamada topla birlikte ilerler. Yemek borusunun kasları da lokmanın arkasında sırayla kasılıp önünde gevşer ve lokmayı mideye iletir. Borunun yatay olması, ilerlemenin yer çekimine bağlı olmadığını vurgular. 'Yer çekimi' çeldiricisi, lokmanın mideye kendiliğinden düştüğünü sanan öğrenciyi yakalar.")

# 14
CIZ["P12"]=cubuk2(["Bütün kesme şeker","4 parçaya kırılmış şeker","Toz hâline getirilmiş şeker"],[180,95,30],"Çözünme süresi (s)",birim=" s",gen=(5.2,3.0))
q("hipotez sınama","grafikli","orta",
"Selin, 'Dişlerin besinleri küçük parçalara ayırması, sindirim sıvılarının besinlere etkisini hızlandırır.' hipotezini bir modelle sınadı. Eşit kütlede üç şeker örneğini, aynı sıcaklıktaki eşit miktarda suya koyup karıştırmadan çözünme sürelerini ölçtü.\n\n**Selin'in grafiği hipotez için ne göstermektedir?**",
["Hipotezi destekler; şeker küçük parçalara ayrıldıkça suyla temas eden yüzey artmış ve çözünme süresi kısalmıştır.",
 "Hipotezi desteklemez; toz şeker en uzun sürede çözünmüştür.",
 "Hipotezi destekler; şekerin kütlesi parçalandıkça artmıştır.",
 "Hipotezi desteklemez; üç örneğin çözünme süresi birbirine eşittir."],
[None,"Grafikte toz şeker 30 s ile en kısa sürede çözünmüştür.","Örneklerin kütlesi eşittir; parçalamak kütleyi değiştirmez.",
 "Süreler 180 s, 95 s ve 30 s'dir; eşit değildir."],
"Grafikte bütün şeker 180 s, dört parçaya kırılmış şeker 95 s, toz şeker 30 s'de çözünmüştür. Şeker parçalandıkça suyla temas eden yüzey artmış ve çözünme hızlanmıştır. Benzer biçimde dişlerin ve mide kaslarının besini parçalaması, sindirim sıvılarının etki edeceği yüzeyi artırır; bu sonuç Selin'in hipotezini destekler. 'Kütle artmıştır' çeldiricisi, parçalanmayı madde miktarının artması sanan öğrenciyi yakalar.")

# 15
CIZ["P13"]=kartlar([("K","Lokma, yemek borusu kaslarının itmesiyle ilerler."),("L","Besin ağızda çiğnenir ve tükürükle karışır."),
                    ("M","Sindirilmiş besinler ince bağırsak çeperinden kana geçer."),("N","Besin midede mide öz suyuyla karışıp bulamaç olur.")])
q("süreç sıralama","görselli","kolay",
"Sindirim sistemi sunumu hazırlayan Tuna, bir öğle yemeğinin vücuttaki yolculuğunu dört karta yazdı ama kartlar karıştı.\n\n**Tuna'nın kartları olayların gerçekleşme sırasına göre nasıl dizilmelidir?**",
["L - K - N - M","K - L - N - M","L - N - K - M","L - K - M - N"],
[None,"Lokma, besin ağızda çiğnendikten sonra oluşur ve yemek borusuna geçer.","Besin mideye yemek borusundan geçerek ulaşır.",
 "Sindirilmiş besinlerin kana geçmesi ince bağırsakta, midedeki olaylardan sonra gerçekleşir."],
"Besin önce ağızda çiğnenip tükürükle karışır (L). Oluşan lokma yemek borusunun kas hareketleriyle mideye iletilir (K). Midede mide öz suyuyla karışıp bulamaç hâline gelir (N). Bulamaç ince bağırsağa geçer; kimyasal sindirimi tamamlanan besinler buradan kana geçer (M). 'L - K - M - N' çeldiricisi, emilimin midede başladığını sanan öğrenciyi yakalar.")

# 16
GEM["P14"]=("""Clean textbook-style anatomical diagram of the human digestive system, front view, inside a simple light-grey outline of a torso wearing a plain t-shirt (organs drawn as if seen through the shirt, schematic and colour-coded, not realistic). Show the esophagus as a narrow tube going down the chest, a pink J-shaped stomach on the left side of the body, a brown liver on the right side above, a long coiled pink small intestine in the centre of the abdomen, a wider large intestine framing it, and a slim yellowish pancreas lying behind and below the stomach. Four small solid dark-grey geometric markers with thin leader lines: a star on the esophagus, a triangle on the stomach, a circle on the pancreas, a square on the coiled small intestine. The liver has no marker. No text, letters or numbers.""",[])
q("olumsuz kök","görselli","kolay",
"Okul kütüphanesindeki ansiklopedide sindirim sistemi şeması bulunuyor. Şemada dört yapı geometrik işaretlerle gösterilmiştir.\n\n**İşaretli yapılardan hangisi besinlerin geçtiği sindirim kanalının bir parçası <u>değildir</u>?**",
["Daire","Yıldız","Üçgen","Kare"],
[None,"Yıldızla gösterilen yemek borusu, lokmanın mideye iletildiği kanal bölümüdür.","Üçgenle gösterilen mide, besinlerin bulamaç hâline geldiği kanal bölümüdür.",
 "Kareyle gösterilen ince bağırsak, besinlerin geçtiği ve emildiği kanal bölümüdür."],
"Sindirim kanalı ağız, yutak, yemek borusu, mide, ince bağırsak, kalın bağırsak ve anüsten oluşur. Daireyle gösterilen pankreas ise yardımcı bir organdır; besinler içinden geçmez, ürettiği öz su bir kanalla ince bağırsağa dökülür. 'Kare' çeldiricisi, ince bağırsağın kıvrımlı görünümünü bir bez sanan öğrenciyi yakalar.")

# 17
CIZ["P15"]=tbl(["Kap","İçindekiler","Uygulama"],[["1","Su + 5 damla zeytinyağı","10 kez çalkalanır"],["2","Su + 5 damla zeytinyağı + 3 damla bulaşık deterjanı","10 kez çalkalanır"],
 ["3","Su + 3 damla bulaşık deterjanı","10 kez çalkalanır"],["4","Su + 5 damla zeytinyağı + 3 damla bulaşık deterjanı","Çalkalanmaz"]],gen=(6.0,2.3),gw=[5,30,14])
q("deney tasarımı","görselli","zor",
"Fen kulübünden Göktuğ, safranın yağlar üzerindeki etkisini modellemek istiyor. Modelde bulaşık deterjanı safranın yerine kullanılacak; dört kap hazırladı.\n\n**Safranın yağlara etkisini göstermek için hangi iki kap karşılaştırılmalı ve ne gözlenmesi beklenir?**",
["1 ve 2; 2. kapta yağın çok sayıda küçük damlacığa ayrıldığı gözlenir.",
 "1 ve 3; 3. kapta yağın küçük damlacıklara ayrıldığı gözlenir.",
 "2 ve 4; 4. kapta yağın yeni maddelere dönüştüğü gözlenir.",
 "1 ve 2; 2. kapta yağın yapısının değişip yok olduğu gözlenir."],
[None,"3. kapta yağ yoktur; deterjanın yağa etkisi görülemez.","2. ve 4. kaplar çalkalanma bakımından farklıdır; deterjanın etkisi ayrılamaz, ayrıca yağ yeni maddeye dönüşmez.",
 "Doğru kaplar seçilmiş ama beklenen gözlem hatalıdır; safra ve deterjan yağın yapısını değiştirmez."],
"Deterjanın etkisini görmek için iki kap arasında yalnız deterjan farklı olmalıdır; 1. ve 2. kaplarda su, yağ miktarı ve çalkalama aynıdır. 2. kapta yağın çok sayıda küçük damlacığa ayrılması beklenir. Safra da yağları küçük damlacıklara ayırır; yağın yapısı değişmediği için bu fiziksel sindirimdir. Son çeldirici, doğru kapları seçip safrayı kimyasal sindirim yapan bir enzim sanan öğrenciyi yakalar.")

# 18
CIZ["P16"]=tbl(["No","İfade","Batuhan'ın cevabı"],
 [["1","Yemek borusunda kimyasal sindirim gerçekleşir.","Y"],["2","Proteinlerin kimyasal sindirimi midede başlar.","D"],
  ["3","Safra, yağları kimyasal olarak sindiren bir enzimdir.","D"],["4","Kalın bağırsakta su ve mineraller emilir.","D"],
  ["5","Pankreas öz suyu ince bağırsağa dökülür.","Y"]],gen=(6.0,2.4),gw=[4,36,12])
q("D-Y değerlendirme","görselli","zor",
"Batuhan, sindirim sistemiyle ilgili beş ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendirdi.\n\n**Batuhan'ın tablosunda hangi ifadeler yanlış değerlendirilmiştir?**",
["3 ve 5","Yalnız 3","Yalnız 5","1 ve 3"],
[None,"5. ifade doğrudur; Batuhan'ın Y demesi de hatalıdır.","3. ifade yanlıştır; Batuhan'ın D demesi de hatalıdır.",
 "1. ifade yanlıştır ve Batuhan Y demiştir; bu değerlendirme doğrudur."],
"1. ifade yanlıştır (yemek borusunda sindirim olmaz) ve Batuhan Y demiştir. 2. ve 4. ifadeler doğrudur ve D denmiştir. 3. ifade yanlıştır: safra enzim değildir, yağları yalnız küçük damlacıklara ayırır; Batuhan D demiştir. 5. ifade doğrudur: pankreas öz suyu ince bağırsağa dökülür; Batuhan Y demiştir. 'Yalnız 5' çeldiricisi, safrayı enzim sanan öğrenciyi yakalar.")

# 19
q("neden-sonuç","uzun şıklı","zor",
"Mustafa Bey'in safra kesesi ameliyatla alındı. Karaciğeri safra üretmeye devam ediyor ama safra artık depolanamıyor, az miktarda ve sürekli olarak ince bağırsağa akıyor. Doktoru, ilk aylarda çok yağlı yemeklerden kaçınmasını önerdi.\n\n**Doktorun önerisinin bilimsel gerekçesi hangisidir?**",
["Yağlı bir öğünden sonra ince bağırsağa bir anda yeterli safra gönderilemez; yağların küçük damlacıklara ayrılması, yani fiziksel sindirimi zorlaşır.",
 "Safra kesesi yağları kimyasal olarak sindiren enzimi ürettiği için kese alınınca yağlar hiç sindirilemez.",
 "Safra kesesi alınınca besinler mideden ince bağırsağa geçemez; yağlı yemekler midede birikir.",
 "Safra proteinleri sindirdiği için yağlı yemek yemek proteinlerin sindirimini engeller."],
[None,"Safra kesesi enzim üretmez; karaciğerin ürettiği safrayı depolar.","Safra kesesi sindirim kanalının üzerinde değildir; besinlerin geçişini etkilemez.",
 "Safra proteinlere değil, yağlara etki eder."],
"Safra karaciğerde üretilir, safra kesesinde depolanır ve yağlı bir yemekten sonra ince bağırsağa daha fazla miktarda boşaltılır. Kese alınınca bu depo kalmaz; safra az ve sürekli aktığı için çok yağlı bir öğünde yağları küçük damlacıklara ayıracak kadar safra bir anda sağlanamaz. Bu da yağların sindirimini zorlaştırır. İkinci seçenek, safra kesesini enzim üreten bir organ sanan öğrenciyi yakalar.")

# 20
CIZ["P17"]=cubuk2(["Pürüzsüz plastik şerit","Düz pamuklu bez","İlmekli havlu"],[1,12,35],"Tutulan su (mL)",birim=" mL",renk="#26a69a",gen=(5.2,3.0))
q("model-benzetme","grafikli","orta",
"Cansu, ince bağırsak maketi için malzeme seçiyor. Aynı boyuttaki üç malzemeyi birer dakika suda bekletip çıkardı ve tuttukları su miktarını ölçtü.\n\n**Grafiğe göre ilmekli havlu, ince bağırsağın hangi özelliğini modellemek için en uygundur?**",
["İç yüzeyindeki çok sayıda çıkıntının emilim yüzeyini artırması",
 "Kaslarının kasılıp gevşeyerek besini ileri itmesi",
 "Pankreas öz suyunu ve safrayı üretmesi",
 "Sindirilemeyen artıklardaki suyu emerek artıkları katılaştırması"],
[None,"Grafik malzemelerin hareketini değil, tuttukları su miktarını karşılaştırır.","İnce bağırsak bu salgıları üretmez; pankreas ve karaciğer üretir.",
 "Artıkların katılaşması kalın bağırsağın görevidir."],
"Aynı boyuttaki malzemelerden ilmekli havlu 35 mL ile en çok suyu tutmuştur; çünkü yüzeyindeki çok sayıda ilmek, suyla temas eden yüzeyi büyütür. İnce bağırsağın iç yüzeyindeki parmak biçimli çıkıntılar da emilim yüzeyini artırarak sindirilmiş besinlerin kana geçişini kolaylaştırır. Son çeldirici, ince ve kalın bağırsağın emilimdeki görevlerini karıştıran öğrenciyi yakalar.")

# 21
GEM["P18"]=("""Clean textbook-style schematic diagram of the organs that help digestion, front view, simple flat colours on a white background. A large brown liver at the top; a small green pear-shaped gallbladder tucked under the liver; a slim yellowish pancreas lying horizontally below; and the first C-shaped section of the pink small intestine (duodenum) curving around the head of the pancreas. A thin green duct runs from the liver and gallbladder down to the duodenum, and a thin yellow duct runs through the pancreas and joins the duodenum at the same point. Four small solid dark-grey geometric markers with thin leader lines: a star on the liver, a triangle on the gallbladder, a circle on the pancreas, a square on the C-shaped duodenum. No text, letters or numbers.""",[])
q("görüş değerlendirme","görselli","zor",
"Fen dersinde sindirime yardımcı organların şeması incelendi. Öğrenciler, şemada geometrik işaretlerle gösterilen yapılar hakkında görüşlerini söyledi:\nOkan: Yıldızla gösterilen organın salgısı enzim içerir ve yağları kimyasal olarak sindirir.\nMelis: Üçgenle gösterilen yapı safrayı üretir.\nBaran: Daireyle gösterilen organın öz suyu bir kanalla kareyle gösterilen bölüme ulaşır ve kimyasal sindirime katılır.\nBeren: Besinler daireyle gösterilen organın içinden geçerek sindirilir.\n\n**Hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
["Baran","Okan","Melis","Beren"],
[None,"Yıldızla gösterilen karaciğerin ürettiği safra enzim içermez; yağları yalnız küçük damlacıklara ayırır.",
 "Üçgenle gösterilen safra kesesi safrayı üretmez, depolar.","Pankreas sindirim kanalının parçası değildir; besinler içinden geçmez."],
"Şemada yıldız karaciğeri, üçgen safra kesesini, daire pankreası, kare ince bağırsağın ilk bölümünü gösterir. Pankreas öz suyu kanalla ince bağırsağa dökülür ve içerdiği enzimlerle besinlerin kimyasal sindirimine katılır. Melis'in görüşü, safranın üretildiği yer ile depolandığı yeri karıştıran öğrenciyi yakalar.")

# 22
CIZ["P19"]=tbl(["Malzeme","Uzunluk","İç yüzey","Esneklik"],[["A: Düz plastik boru","50 cm","Pürüzsüz","Sert, bükülmez"],["B: İnce hortum","3 m","Pürüzsüz","Kıvrılabilir"],
 ["C: İçi havlu kumaşla kaplı ince hortum","3 m","İlmekli, pürüzlü","Kıvrılabilir"],["D: Kalın karton rulo","30 cm","Pürüzsüz","Sert, bükülmez"]],gen=(6.0,2.3),gw=[22,8,12,12])
q("karar-tercih","görselli","orta",
"Özge, sindirim sistemi maketinde ince bağırsağı gösterecek malzemeyi seçecek. Maketin, ince bağırsağın uzun ve kıvrımlı olmasını ve iç yüzeyinde emilimi artıran çok sayıda çıkıntı bulunmasını yansıtmasını istiyor.\n\n**Tablodaki malzemelerden hangisi Özge'nin amacına en uygundur?**",
["C","B","A","D"],
[None,"B uzun ve kıvrılabilir ama iç yüzeyi pürüzsüzdür; çıkıntıları temsil etmez.","A kısa, sert ve iç yüzeyi pürüzsüzdür.",
 "D kısa, kalın ve serttir; kalın bağırsağa daha çok benzer."],
"Özge'nin aradığı üç özellik vardır: uzunluk, kıvrılabilme ve iç yüzeyde çıkıntılar. C malzemesi 3 m uzunluğunda, kıvrılabilir ve içi ilmekli havluyla kaplıdır; üç özelliği birden karşılar. B iki özelliği karşılar ama iç yüzeyi pürüzsüzdür. 'B' çeldiricisi, yalnız uzunluğa ve kıvrımlara bakıp emilim yüzeyini gözden kaçıran öğrenciyi yakalar.")

# 23
q("olumsuz kök","uzun şıklı","kolay",
"Asya, midenin görevlerini anlatan bir sunum hazırladı ve dört cümleyi slaytına yazdı. Öğretmeni cümlelerden birinin bilimsel olarak hatalı olduğunu söyledi.\n\n**Asya'nın cümlelerinden hangisi <u>yanlıştır</u>?**",
["Sindirilmiş besinlerin büyük kısmı mide çeperinden kana geçer.",
 "Mide kasları kasılıp gevşeyerek besini mide öz suyuyla karıştırır.",
 "Proteinlerin kimyasal sindirimi mide öz suyuyla başlar.",
 "Besin midede birkaç saat kalarak bulamaç hâline gelir."],
[None,"Bu cümle doğrudur; mide kaslıdır ve besini karıştırarak fiziksel sindirim yapar.","Bu cümle doğrudur; proteinlerin kimyasal sindirimi midede başlar.",
 "Bu cümle doğrudur; besin midede 2-4 saat kalır."],
"Midede besinler kasların hareketiyle karıştırılır, proteinlerin kimyasal sindirimi başlar ve besin bulamaç hâline gelir. Sindirilmiş besinlerin kana geçişi ise büyük ölçüde ince bağırsakta, iç yüzeydeki çıkıntılar sayesinde gerçekleşir. Doğru cevap, sindirim ile emilimin aynı organda olduğunu sanan öğrencinin cümlesidir.")

# 24
GEM["P20"]=("""A school lunch tray seen from above on a cafeteria table. On the tray: a slice of white bread, a piece of grilled chicken breast, and a small square pat of butter on a tiny plate. Nothing else on the tray. Three small solid dark-grey geometric markers with thin leader lines: a star on the bread, a triangle on the grilled chicken, a circle on the butter. No text, letters or numbers.""",[])
q("karşılaştırma","görselli","kolay",
"Okul yemekhanesinde İlayda'nın tepsisinde ekmek, ızgara tavuk ve tereyağı var. Tepsideki besinler geometrik işaretlerle gösterilmiştir.\n\n**Tepsideki besinlerden hangisinin kimyasal sindirimi ilk olarak midede başlar?**",
["Üçgen","Yıldız","Daire","Üçünün de kimyasal sindirimi ağızda başlar."],
[None,"Yıldızla gösterilen ekmekteki nişastanın kimyasal sindirimi ağızda, tükürükle başlar.",
 "Daireyle gösterilen tereyağı bir yağdır; yağların kimyasal sindirimi ince bağırsakta başlar.",
 "Ağızda yalnız nişastanın kimyasal sindirimi başlar."],
"Üçgenle gösterilen ızgara tavuk protein bakımından zengindir; proteinlerin kimyasal sindirimi midede, mide öz suyuyla başlar. Ekmekteki nişastanın kimyasal sindirimi ağızda, tereyağı gibi yağlarınki ise ince bağırsakta başlar. Son çeldirici, ağızdaki kimyasal sindirimin bütün besinler için geçerli olduğunu sanan öğrenciyi yakalar.")

# 25
GEM["P21"]=("""Clean textbook-style side-view schematic diagram of a human head and neck, cut in half to show the inside (simple flat colours, not realistic, no skin texture). Show the mouth with the tongue and teeth, and three pinkish-beige salivary glands with thin ducts leading into the mouth: one large gland in front of and below the ear, one under the lower jaw, one under the tongue. Three small solid dark-grey geometric markers with thin leader lines: a star on the gland in front of the ear, a triangle on the gland under the jaw, a circle on the gland under the tongue. No text, letters or numbers.""",[])
q("varsayım","görselli","kolay",
"Sağlık kitabındaki şemada, salgısını ağza boşaltan üç bez geometrik işaretlerle gösterilmiştir. Kitapta bu bezlerin salgısının tükürük olduğu yazıyor.\n\n**İşaretli bezlerin hiçbiri salgı üretmeseydi ağızda hangi olay gerçekleşmezdi?**",
["Nişastanın kimyasal sindiriminin başlaması","Dişlerin besinleri parçalaması",
 "Proteinlerin kimyasal sindiriminin başlaması","Yağların küçük damlacıklara ayrılması"],
[None,"Dişlerin besinleri parçalaması fiziksel sindirimdir; tükürüğe bağlı değildir.","Proteinlerin kimyasal sindirimi ağızda değil, midede başlar.",
 "Yağları küçük damlacıklara ayıran safradır; safra ince bağırsakta etki eder."],
"Şemadaki bezler tükürük bezleridir. Tükürükte bulunan enzim, nişastayı daha küçük birimlere ayırarak kimyasal sindirimini ağızda başlatır. Tükürük üretilmeseydi dişler besinleri yine parçalar ama nişastanın kimyasal sindirimi ağızda başlamazdı. 'Proteinler' çeldiricisi, ağızda başlayan kimyasal sindirimi proteinlere de genelleyen öğrenciyi yakalar.")

# 26
GEM["P22"]=("""Two equal panels side by side on a kitchen table, close-up. Panel 1: a transparent sealed zip-lock plastic bag lying flat, containing several whole bite-sized pieces of white bread and a small amount of clear liquid at the bottom; two hands rest beside the bag, not touching it. Panel 2: the same bag held between two hands that are squeezing and kneading it; inside, the bread has become a soft, smooth, mushy paste mixed with the liquid, with no whole pieces left. No text, letters or numbers; leave an empty band under the panels.""",["Başlangıç","5 dakika yoğurduktan sonra"])
q("görüş değerlendirme","görselli","orta",
"Fen dersinde Doruk'un grubu, mideyi modellemek için kilitli bir poşete ekmek parçaları ve biraz sıvı koydu, ardından poşeti elleriyle yoğurdu. Grup üyeleri modeli şöyle yorumladı:\nDoruk: Ellerin poşeti yoğurması, mide kaslarının besini karıştırarak yaptığı fiziksel sindirimi temsil eder.\nLara: Ekmeğin hamurlaşması, poşetteki sıvının ekmeğin yapısını değiştirdiğini kanıtlar.\nEymen: Poşet, besinlerin emildiği ince bağırsağı temsil eder.\nSude: Yoğurma işlemi, tükürüğün nişastayı sindirmesini temsil eder.\n\n**Hangi grup üyesinin yorumu modele uygundur?**",
["Doruk","Lara","Eymen","Sude"],
[None,"Modelde yalnız ekmeğin parçalanıp karıştığı gözlenir; yapısının değiştiği bu gözlemle kanıtlanamaz.",
 "Modelde poşetten dışarı bir şey geçmez; emilim gösterilmez.","Yoğurma bir sıvının etkisi değil, kas hareketine benzeyen bir itme ve sıkıştırmadır."],
"Modelde poşet mideyi, ellerin yoğurması mide kaslarının kasılıp gevşemesini temsil eder. Ekmek parçalanıp sıvıyla karışarak bulamaca dönüşür; bu, besinin yapısı değişmeden küçük parçalara ayrıldığı fiziksel sindirime benzer. Lara'nın yorumu, gözlemden ötesini kanıtlanmış sayan, fiziksel değişimi kimyasal değişim sanan öğrenciyi yakalar.")

# 27
GEM["P23"]=("""A school laboratory bench seen from the front. On the bench: a wooden rack holding four empty clean glass test tubes; a glass beaker half-filled with a cloudy milky-white liquid; a small clean empty plastic cup; an empty glass dropper (pipette) lying on a paper towel; a small digital stopwatch; a pair of safety goggles. There is no coloured liquid and no brown bottle anywhere on the bench. No text, letters or numbers on any object.""",[])
q("deney tasarımı","görselli","kolay",
"Kuzey, tükürüğün nişastayı sindirip sindirmediğini araştıracak. Beherdeki sıvı nişasta çözeltisi, boş bardak ise tükürük toplamak için hazırlandı. Kuzey, tüplerde nişasta kalıp kalmadığını renk değişimiyle anlamak istiyor.\n\n**Kuzey'in deneyi yapabilmesi için malzemelere hangisini eklemesi gerekir?**",
["İyot çözeltisi","Safra","Mide öz suyu","Zeytinyağı"],
[None,"Safra yağları küçük damlacıklara ayırır; nişastanın varlığını göstermez.","Mide öz suyu nişastayı sindirmez ve renk değişimiyle nişastayı göstermez.",
 "Zeytinyağı bir besindir; nişastayı saptamaya yaramaz."],
"Deneyde nişastanın sindirilip sindirilmediği, karışımda nişasta kalıp kalmadığına bakılarak anlaşılır. İyot çözeltisi nişastayla koyu mavi renk verir; bu yüzden nişastayı saptamak için gereklidir. Fotoğraftaki tezgâhta renkli bir çözelti yoktur. 'Mide öz suyu' çeldiricisi, sindirim sıvısıyla saptama maddesini karıştıran öğrenciyi yakalar.")

# 28
GEM["P24"]=("""Two identical glass test tubes standing side by side in a rack, front view, on a lab bench. Both tubes contain the same amount of the same clear, slightly cloudy liquid, filled to the same height. Tube 1 (left): one single whole cube of white bread is floating in the liquid. Tube 2 (right): the same amount of the same white bread, crumbled into many tiny crumbs, is spread through the liquid. A small digital thermometer stands in each tube showing a blank display. No text, letters or numbers; leave an empty band under the tubes.""",["1. tüp","2. tüp"])
q("deney tasarımı","görselli","orta",
"Melek, iki tüpe aynı sıcaklıkta eşit miktarda tükürük karışımı koydu. Birine bütün bir ekmek küpü, diğerine aynı miktarda ekmeğin ufalanmış hâlini ekledi. Belirli aralıklarla tüplerden örnek alıp nişastanın ne kadar sürede kaybolduğunu ölçecek.\n\n**Melek'in düzeneğinde bağımsız değişken hangisidir?**",
["Ekmeğin parçalara ayrılma durumu","Tüplerdeki sıvının miktarı","Nişastanın kaybolma süresi","Tüplerin sıcaklığı"],
[None,"Sıvı miktarı iki tüpte eşit tutulmuştur; kontrol edilen değişkendir.","Nişastanın kaybolma süresi ölçülecek olan sonuçtur; bağımlı değişkendir.",
 "Sıcaklık iki tüpte aynıdır; kontrol edilen değişkendir."],
"Bağımsız değişken, araştırmacının bilerek değiştirdiği değişkendir. Melek iki tüpte yalnız ekmeğin bütün ya da ufalanmış olmasını değiştirmiştir. Nişastanın kaybolma süresi bu değişikliğe bağlı olarak ölçülen bağımlı değişkendir; sıvı miktarı ve sıcaklık sabit tutulan değişkenlerdir. 'Nişastanın kaybolma süresi' çeldiricisi, bağımlı ve bağımsız değişkeni karıştıran öğrenciyi yakalar.")

# 29
GEM["P25"]=("""A colourful school poster about the digestive system, hanging on a classroom wall, made from reusable materials: the organs are cut from fabric scraps and coloured paper and glued onto a large sheet of cardboard. A long narrow red ribbon runs from a paper mouth down to a pink felt stomach pouch; a long thin yellow cord is coiled in the centre (small intestine); a thick brown fabric strip frames the coils (large intestine); a brown felt liver sits at the upper left. Three small solid dark-grey geometric markers with thin leader lines: a star on the red ribbon, a triangle on the pink felt stomach, a circle on the thick brown fabric strip. No text, letters or numbers anywhere on the poster.""",[])
q("öncüllü çıkarım","öncüllü","orta",
"Duru'nun kumaş ve kâğıt artıklarından hazırladığı sindirim sistemi posteri sınıf panosuna asıldı. Posterdeki bazı yapılar geometrik işaretlerle gösterilmiştir. Duru, posterin yanına şu bilgileri yazdı:\nI. Yıldızla gösterilen yapıda kimyasal sindirim gerçekleşmez.\nII. Üçgenle gösterilen organda proteinlerin kimyasal sindirimi başlar.\nIII. Daireyle gösterilen organda sindirilmiş besinlerin büyük kısmı emilir.\n\n**Duru'nun yazdığı bilgilerden hangileri doğrudur?**",
ONC,
["II de doğrudur; mide öz suyu proteinlerin kimyasal sindirimini başlatır.",None,"III yanlıştır; daireyle gösterilen kalın bağırsakta su ve mineraller emilir.","I doğrudur; yemek borusunda sindirim olmaz."],
"Yıldızla gösterilen kırmızı şerit yemek borusudur; burada sindirim olmaz, lokma yalnız mideye iletilir (I doğru). Üçgenle gösterilen keçe mide proteinlerin kimyasal sindiriminin başladığı yerdir (II doğru). Daireyle gösterilen kalın şerit kalın bağırsaktır; sindirilmiş besinlerin büyük kısmı ince bağırsakta emilir, kalın bağırsakta ise su ve mineraller emilir (III yanlış). 'I ve III' çeldiricisi, iki bağırsağın görevlerini karıştıran öğrenciyi yakalar.",sira=True,dogru="I ve II")

# 30
GEM["P26"]=("""Two equal panels side by side, a simple classroom model on a table. Panel 1: a thin cotton stocking filled with a wet, soupy brown mash (like soaked bread crumbs) is held above an empty clear glass bowl; nothing is dripping yet. Panel 2: two hands gently squeeze the same stocking; clear water drips out through the fabric into the glass bowl, which now holds some clear water, and the mash inside the stocking looks thicker and drier. No text, letters or numbers; leave an empty band under the panels.""",["Başlangıç","Sıkıldıktan sonra"])
q("model-benzetme","görselli","kolay",
"Fen kulübü, sindirim kanalının son bölümlerinden birini modellemek için ince bir çorabın içine sulu bir ekmek karışımı koydu ve çorabı yavaşça sıktı.\n\n**Modelde çoraptan süzülerek kaba damlayan su, hangi organın hangi görevini temsil etmektedir?**",
["Kalın bağırsağın, sindirilemeyen artıklardaki suyu emmesi","İnce bağırsağın, besinlerin kimyasal sindirimini tamamlaması",
 "Midenin, proteinlerin kimyasal sindirimini başlatması","Yemek borusunun, lokmayı mideye iletmesi"],
[None,"Modelde çoraptaki karışımın yapısı değişmez; yalnız suyu azalır.","Midede emilim yok denecek kadar azdır ve modelde kimyasal bir değişim yoktur.",
 "Modelde karışım bir yerden bir yere iletilmez; yalnız suyu süzülür."],
"Modelde çoraptan süzülen su, karışımı terk ederek kaba geçer; karışım koyulaşır. Kalın bağırsak da sindirilemeyen artıklardaki suyu ve mineralleri emer, artıklar katılaşır. Model kimyasal sindirimi değil, su emilimini gösterir. 'İnce bağırsak' çeldiricisi, bağırsaklardaki emilimin hep aynı türden olduğunu sanan öğrenciyi yakalar.")

# 31
q("kavram tanımlama","uzun şıklı","orta",
"Fen öğretmeni, kavram haritası etkinliğinde 'enzim' kavramının tanımını sordu. Dört öğrenci tanımlarını kartlara yazdı.\n\n**Kartlardaki tanımlardan hangisi bilimsel olarak doğrudur?**",
["Sindirim sıvılarında bulunan ve büyük besin moleküllerinin daha küçük yapı birimlerine ayrılmasını sağlayan maddelerdir.",
 "Besinleri dişler gibi ezip küçük parçalara ayıran ve böylece sindirimi hızlandıran yapılardır.",
 "Karaciğerde üretilen ve yağları küçük damlacıklara ayıran salgıdır.",
 "Sindirilmiş besinleri ince bağırsaktan kana taşıyan kılcal damarlardır."],
[None,"Besinleri parçalara ayırmak fiziksel sindirimdir; enzimler kimyasal sindirimde görev alır.",
 "Bu, safranın tanımıdır; safra enzim içermez.","Kılcal damarlar emilimde görev alır; enzim değildir."],
"Enzimler tükürük, mide öz suyu ve pankreas öz suyu gibi sindirim sıvılarında bulunur. Büyük besin moleküllerini daha küçük yapı birimlerine ayırarak kimyasal sindirimi gerçekleştirirler. İkinci tanım fiziksel sindirimi, üçüncü tanım ise safrayı anlatır. Safrayı enzim sanmak bu konudaki en yaygın kavram yanılgısıdır.")

# 32
CIZ["P27"]=grid(["Ağız","Karaciğer","Yemek borusu","Pankreas","Mide","Yutak","İnce bağırsak","Kalın bağırsak","Anüs"])
q("sınıflandırma","görselli","orta",
"Sınıf panosundaki yapılandırılmış gridin hücrelerine sindirim sistemiyle ilgili yapılar yazılmıştır.\n\n**Griddeki yapılardan hangileri kimyasal sindirimin gerçekleştiği organlardır?**",
["1, 5 ve 7","5 ve 7","1, 3, 5 ve 7","2, 4, 5 ve 7"],
[None,"Nişastanın kimyasal sindirimi ağızda (1) başlar; ağız da bu gruptadır.","Yemek borusunda (3) sindirim gerçekleşmez.",
 "Karaciğer (2) ve pankreas (4) salgılarını ince bağırsağa gönderir; sindirim kendi içlerinde gerçekleşmez."],
"Kimyasal sindirim ağızda (1) tükürükle başlar, midede (5) mide öz suyuyla sürer ve ince bağırsakta (7) pankreas öz suyu ile bağırsak öz suyuyla tamamlanır. Karaciğer ve pankreas yardımcı organlardır; ürettikleri salgılar ince bağırsakta etki eder. Son çeldirici, salgıyı üreten organ ile sindirimin gerçekleştiği organı karıştıran öğrenciyi yakalar.")

# 33
CIZ["P28"]=agac(["Nişastanın kimyasal sindirimi ağızda başlar.","Yemek borusunda kimyasal sindirim gerçekleşir.","Safra, yağları kimyasal olarak sindirir.",
                 "Besinler karaciğerin içinden geçer.","Pankreas öz suyu ince bağırsağa dökülür.","Kalın bağırsakta su emilir.","Proteinlerin kimyasal sindirimi midede başlar."])
q("dallanmış ağaç","görselli","zor",
"Tanılayıcı dallanmış ağaç testinde öğrenci, ilk ifadeden başlayarak her ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendirip oku izliyor.\n\n**Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?**",
["3","4","1","7"],
[None,"Pankreas öz suyunun ince bağırsağa döküldüğü ifadesini yanlış sayan öğrenci 4. çıkışa ulaşır.",
 "Yemek borusunda kimyasal sindirim olduğunu düşünen ve karaciğerden besin geçtiğini sanan öğrenci 1. çıkışa ulaşır.",
 "Nişastanın sindiriminin ağızda başladığını bilmeyen öğrenci alt kola geçer."],
"İlk ifade doğrudur (D): nişastanın kimyasal sindirimi ağızda başlar. İkinci ifade yanlıştır (Y): yemek borusunda sindirim olmaz. Bu koldan gelinen 'Pankreas öz suyu ince bağırsağa dökülür.' ifadesi doğrudur (D) ve öğrenci 3. çıkışa ulaşır. '4' çeldiricisi, pankreasın salgısını nereye gönderdiğini bilmeyen öğrenciyi yakalar.")

# 34
CIZ["P29"]=cizgi_kirik([0,1,2,3,4],[100,80,50,20,5],"Yemekten sonra geçen süre (saat)","Midedeki besin miktarı (%)",gen=(5.2,3.0))
q("neden-sonuç","grafikli","orta",
"Bir sağlık belgeselinde, yemekten sonra midedeki besin miktarının zamanla nasıl değiştiğini gösteren temsilî bir grafik yer aldı.\n\n**Grafikte midedeki besin miktarının azalmasının nedeni nedir?**",
["Bulamaç hâline gelen besin, kısım kısım ince bağırsağa geçmektedir.",
 "Besinlerin büyük kısmı mide çeperinden kana emilmektedir.",
 "Besin, yemek borusu aracılığıyla ağza geri dönmektedir.",
 "Besinler midede kimyasal sindirimle yok olmaktadır."],
[None,"Midede emilim yok denecek kadar azdır; besinlerin emilimi ince bağırsakta gerçekleşir.","Sağlıklı sindirimde besin ağza geri dönmez; yemek borusu besini mideye iletir.",
 "Kimyasal sindirimde madde yok olmaz, daha küçük birimlere ayrılır."],
"Grafikte midedeki besin miktarı 4 saatte %100'den %5'e inmiştir. Midede bulamaç hâline gelen besin, mide çıkışından kısım kısım ince bağırsağa geçer; miktar bu yüzden azalır. Kimyasal sindirim maddeyi yok etmez, yapısını değiştirir. 'Mide çeperinden emilir' çeldiricisi, emilimin ince bağırsakta olduğunu bilmeyen öğrenciyi yakalar.")

# 35
CIZ["P30"]=tbl(["Sindirim kanalı bölümü","Emilen başlıca maddeler"],[["Ağız","Emilim yok"],["Yemek borusu","Emilim yok"],["Mide","Yok denecek kadar az"],
 ["İnce bağırsak","Sindirilmiş besinler, su, mineraller, vitaminler"],["Kalın bağırsak","Su, mineraller, bazı vitaminler"]],gen=(5.4,2.3),gw=[16,30])
q("hipotez sınama","görselli","zor",
"Onur, 'Sindirim kanalında emilim yalnızca ince bağırsakta gerçekleşir.' hipotezini ileri sürdü. Hipotezini sınamak için ders kitabından bilgileri tabloya aktardı.\n\n**Tablodaki bilgiler Onur'un hipotezi için ne göstermektedir?**",
["Hipotezi desteklemez; kalın bağırsakta da su ve mineraller emilmektedir.",
 "Hipotezi destekler; sindirilmiş besinler yalnız ince bağırsakta emilmektedir.",
 "Hipotezi desteklemez; ağızda da sindirilmiş besinler emilmektedir.",
 "Hipotezi destekler; kalın bağırsakta emilen su ve mineraller emilim sayılmaz."],
[None,"Hipotez yalnız besinlerden değil, bütün emilimden söz etmektedir; kalın bağırsaktaki emilim hipotezi çürütür.",
 "Tabloya göre ağızda emilim yoktur.","Su ve minerallerin kana geçmesi de emilimdir."],
"Onur'un hipotezi, emilimin ince bağırsak dışında hiçbir yerde gerçekleşmediğini öne sürer. Tabloda kalın bağırsakta su, mineraller ve bazı vitaminlerin emildiği görülmektedir. Bu bilgi hipotezle çeliştiği için hipotezi desteklemez. 'Sindirilmiş besinler yalnız ince bağırsakta emilir' çeldiricisi doğru bir bilgiye dayanır ama hipotezin kapsamını gözden kaçırır.")

# 36
CIZ["P31"]=tbl(["Organ","Görevi"],[["Ağız","Besinleri parçalar; nişastanın kimyasal sindirimini başlatır."],["Yemek borusu","Lokmayı mideye iletirken proteinlerin kimyasal sindirimini başlatır."],
 ["Mide","Besini karıştırır; proteinlerin kimyasal sindirimini başlatır."],["Karaciğer","Yağların fiziksel sindirimine yardım eden safrayı üretir."],["Kalın bağırsak","Su ve mineralleri emer."]],gen=(6.0,2.4),gw=[12,40])
q("hata bulma","görselli","orta",
"İpek, performans görevi posteri için organların görevlerini bir tabloya yazdı. Arkadaşı Sarp, tablodaki bir satırın hatalı olduğunu fark etti.\n\n**İpek'in tablosunda hangi organın görevi hatalı yazılmıştır?**",
["Yemek borusu","Karaciğer","Mide","Ağız"],
[None,"Karaciğer safra üretir ve safra yağların fiziksel sindirimine yardım eder; satır doğrudur.",
 "Mide besini karıştırır ve proteinlerin kimyasal sindirimini başlatır; satır doğrudur.","Ağızda hem fiziksel sindirim hem de nişastanın kimyasal sindirimi başlar; satır doğrudur."],
"Yemek borusu lokmayı kas hareketleriyle mideye iletir; yemek borusunda sindirim gerçekleşmez. Proteinlerin kimyasal sindirimi midede başlar. İpek, midenin görevini yemek borusuna da yazmıştır. 'Karaciğer' çeldiricisi, safranın kimyasal sindirim yaptığını düşünüp doğru satırı hatalı sanan öğrenciyi yakalar.")

# 37
CIZ["P32"]=tbl(["Özellik","İnce bağırsak","Kalın bağırsak"],[["Uzunluk","yaklaşık 6-7 m","yaklaşık 1,5 m"],["Çap","yaklaşık 2,5 cm","yaklaşık 6 cm"],
 ["İç yüzeydeki parmak biçimli çıkıntılar","Çok sayıda","Yok"],["Kimyasal sindirim","Tamamlanır","Gerçekleşmez"],["Emilen başlıca maddeler","Sindirilmiş besinler, su","Su, mineraller"]],gen=(6.0,2.5),gw=[22,18,18])
q("karşılaştırma","görselli","kolay",
"Damla, iki bağırsağı karşılaştırmak için ansiklopediden bulduğu bilgileri tabloya yazdı.\n\n**Tabloya göre iki organla ilgili hangi karşılaştırma doğrudur?**",
["İnce bağırsak kalın bağırsaktan daha uzundur ama çapı daha küçüktür.",
 "Kalın bağırsak, adından da anlaşılacağı gibi daha uzun olan bağırsaktır.",
 "İki bağırsakta da kimyasal sindirim tamamlanır.",
 "Sindirilmiş besinlerin emilimi daha çok kalın bağırsakta gerçekleşir."],
[None,"'Kalın' adı uzunluğu değil çapı anlatır; kalın bağırsak yaklaşık 1,5 m'dir.","Kalın bağırsakta kimyasal sindirim gerçekleşmez.",
 "Sindirilmiş besinler ince bağırsakta emilir; kalın bağırsakta su ve mineraller emilir."],
"Tabloda ince bağırsağın uzunluğu yaklaşık 6-7 m, çapı yaklaşık 2,5 cm; kalın bağırsağın uzunluğu yaklaşık 1,5 m, çapı yaklaşık 6 cm'dir. Bağırsaklar adlarını uzunluklarından değil çaplarından alır. 'Kalın bağırsak daha uzundur' çeldiricisi, organın adını uzunluğuyla ilişkilendiren öğrenciyi yakalar.")

# 38
q("karar-tercih","uzun şıklı","kolay",
"Can, sindirim sistemi maketinde karaciğeri temsil eden keçe parçasından çıkan bir pipeti, safranın döküldüğü yere bağlayacak. Pipetin nereye bağlanacağına ve bunun gerekçesine karar vermesi gerekiyor.\n\n**Can'ın vereceği en uygun karar hangisidir?**",
["Pipeti ince bağırsağın başlangıcına bağlamalıdır; safra burada yağları küçük damlacıklara ayırır.",
 "Pipeti mideye bağlamalıdır; safra midede proteinlerin kimyasal sindirimini başlatır.",
 "Pipeti kalın bağırsağa bağlamalıdır; safra kalın bağırsakta suyun emilmesini sağlar.",
 "Pipeti yemek borusuna bağlamalıdır; safra lokmanın mideye kaymasını kolaylaştırır."],
[None,"Proteinlerin kimyasal sindirimini mide öz suyu başlatır; safra mideye dökülmez.","Kalın bağırsakta su emilir ama bunu safra sağlamaz.",
 "Safra yemek borusuna dökülmez; lokmayı ileten yemek borusu kaslarıdır."],
"Karaciğerin ürettiği safra, bir kanalla ince bağırsağın başlangıç bölümüne dökülür. Burada yağları küçük damlacıklara ayırarak fiziksel sindirimlerine yardım eder ve pankreas öz suyunun yağlara etki etmesini kolaylaştırır. Bu nedenle pipet ince bağırsağın başlangıcına bağlanmalıdır. 'Mideye bağlamalıdır' çeldiricisi, safrayı midede etki eden bir sindirim sıvısı sanan öğrenciyi yakalar.")

# 39
CIZ["P33"]=gbar(["Ağız","Mide","İnce bağırsak"],[[20,0,80],[0,15,85],[0,0,100]],["Karbonhidrat","Protein","Yağ"],"Kimyasal sindirimin gerçekleştiği pay (%)")
q("veri yorumlama","grafikli","zor",
"Bir fen dergisinde, üç besin türünün kimyasal sindiriminin sindirim kanalındaki organlara göre dağılımını gösteren temsilî bir grafik yayımlandı.\n\n**Grafiğe göre hangi yargıya ulaşılır?**",
["Üç besin türünün de kimyasal sindiriminin büyük kısmı ince bağırsakta gerçekleşir.",
 "Yağların kimyasal sindirimi midede başlar.",
 "Proteinlerin kimyasal sindirimi ağızda başlar.",
 "Karbonhidratların kimyasal sindirimi midede tamamlanır."],
[None,"Grafikte yağların midedeki payı 0'dır; yağların kimyasal sindirimi ince bağırsakta gerçekleşir.",
 "Proteinlerin ağızdaki payı 0'dır; proteinlerin kimyasal sindirimi midede başlar.","Karbonhidratların midedeki payı 0, ince bağırsaktaki payı %80'dir."],
"Grafikte ince bağırsaktaki paylar karbonhidratlar için %80, proteinler için %85, yağlar için %100'dür; üç besin türünün de kimyasal sindiriminin büyük kısmı ince bağırsakta gerçekleşir. Karbonhidratların sindirimi ağızda, proteinlerinki midede, yağlarınki ince bağırsakta başlar. 'Yağların sindirimi midede başlar' çeldiricisi, grafikteki 0 değerini gözden kaçıran öğrenciyi yakalar.")

# 40
GEM["P34"]=("""An astronaut in a blue flight suit floating weightlessly inside the cabin of a space station, upside down relative to the camera, eating from a small food pouch with a straw. Loose small objects (a pen, a spoon) float in the air nearby, showing there is no felt gravity. Cabin walls are covered with handrails and equipment panels without any readable writing. No text, letters or numbers.""",[])
q("hipotez sınama","görselli","zor",
"Barış, 'Lokma, yemek borusunda yalnızca yer çekiminin etkisiyle mideye iner.' hipotezini ileri sürdü. Arkadaşı Rüya, uzay istasyonunda yemek yiyen bir astronotun fotoğrafını getirdi; astronot yemeğini sorunsuz yutup sindirebiliyor.\n\n**Fotoğraftaki durum Barış'ın hipotezi için ne göstermektedir?**",
["Hipotezi çürütür; yer çekiminin hissedilmediği ortamda da lokma mideye ulaşmaktadır.",
 "Hipotezi destekler; astronot ters durduğu için lokma daha hızlı ilerler.",
 "Hipotezi destekler; uzayda besinler mideye ulaşmaz, doğrudan kana geçer.",
 "Hipotezi sınamaz; uzayda sindirim sistemi hiç çalışmaz."],
[None,"Astronotun duruşu yer çekimi etkisi yaratmaz; ortam ağırlıksızdır.","Besinler kana ancak sindirildikten sonra, ince bağırsaktan geçer.",
 "Kökte astronotun yemeğini sindirebildiği belirtilmiştir."],
"Astronot, yer çekiminin hissedilmediği bir ortamda, ters konumda bile yemeğini yutup sindirebilmektedir. Lokma yalnız yer çekimiyle insaydı bu ortamda mideye ulaşamazdı. Lokmayı ileten, yemek borusu kaslarının sırayla kasılıp gevşemesidir; bu gözlem Barış'ın hipotezini çürütür. 'Ters durduğu için hızlı ilerler' çeldiricisi, ağırlıksız ortamı Dünya'daki ters duruşla karıştıran öğrenciyi yakalar.")

# 41
q("hipotez sınama","bağlam","zor",
"Hira, 20 gönüllü arkadaşının yarısından bir parça ekmeği 10 saniye, diğer yarısından 2 dakika çiğnemesini istedi. 10 saniye çiğneyenlerin hiçbiri tatlılık hissetmezken 2 dakika çiğneyenlerin çoğu ekmeğin tatlandığını söyledi.\n\n**Hira'nın sonuçları hangi hipotezi destekler?**",
["Tükürük, ekmekteki nişastayı zamanla tatlı tadı olan daha küçük birimlere ayırır.",
 "Dişler ekmeği parçaladıkça ekmeğe yeni şeker eklenir.",
 "Ekmeğin tatlanması yalnız fiziksel sindirimin sonucudur; ekmeğin yapısı değişmez.",
 "Ekmek ağızda emilmeye başladığı için tatlı hissedilir."],
[None,"Çiğneme ekmeğe dışarıdan madde eklemez; var olan nişasta değişir.","Tadın değişmesi yapının değiştiğini gösterir; bu kimyasal sindirimdir.",
 "Ağızda besin emilimi gerçekleşmez."],
"Ekmek ağızda uzun süre kaldığında tükürükteki enzim nişastayı daha küçük birimlere ayırmaya başlar; bu birimler tatlı tat verir. Kısa sürede bu değişim fark edilecek kadar gerçekleşmez. Tat değişimi besinin yapısının değiştiğini gösterdiği için bu olay kimyasal sindirimdir. 'Yalnız fiziksel sindirim' çeldiricisi, çiğneme ile tükürüğün etkisini birbirinden ayıramayan öğrenciyi yakalar.")

# 42
CIZ["P35"]=esles(["1. Ağız","2. Mide","3. İnce bağırsak","4. Kalın bağırsak"],
 ["a. Su ve minerallerin emilmesi","b. Nişastanın kimyasal sindiriminin başlaması","c. Proteinlerin kimyasal sindiriminin başlaması","d. Kimyasal sindirimin tamamlanması ve besin emilimi"])
q("eşleştirme","görselli","kolay",
"Çalışma kâğıdındaki eşleştirme etkinliğinde, sol sütundaki organların sağ sütundaki görevlerle eşleştirilmesi isteniyor.\n\n**Eşleştirmenin doğru yapılmış hâli hangisidir?**",
["1-b, 2-c, 3-d, 4-a","1-c, 2-b, 3-d, 4-a","1-b, 2-c, 3-a, 4-d","1-b, 2-d, 3-c, 4-a"],
[None,"Nişastanın sindirimi ağızda, proteinlerinki midede başlar; ikisi yer değiştirmiştir.",
 "Sindirilmiş besinler ince bağırsakta emilir; kalın bağırsak su ve mineralleri emer.","Kimyasal sindirim midede tamamlanmaz; ince bağırsakta tamamlanır."],
"Ağızda tükürükle nişastanın kimyasal sindirimi başlar (1-b). Midede mide öz suyuyla proteinlerin kimyasal sindirimi başlar (2-c). İnce bağırsakta kimyasal sindirim tamamlanır ve sindirilmiş besinler emilir (3-d). Kalın bağırsakta su ve mineraller emilir (4-a). Üçüncü seçenek, iki bağırsağın emilimdeki görevlerini karıştıran öğrenciyi yakalar.")

# 43
CIZ["P36"]=coklu(["Ağız","Yemek borusu","Mide","İnce bağırsak"],[[100,80,80,0],[100,100,85,0],[100,100,100,0]],["X besini","Y besini","Z besini"],"Sindirim kanalı bölümü","Sindirilmeden kalan miktar (%)")
q("veri yorumlama","grafikli","zor",
"Bir öğrenci kitabındaki temsilî grafik, üç besin türünün sindirim kanalı boyunca sindirilmeden kalan miktarını göstermektedir. Besinlerin adları X, Y ve Z harfleriyle gizlenmiştir.\n\n**X, Y ve Z besinleri hangi seçenekte doğru eşleştirilmiştir?**",
["X: karbonhidrat, Y: protein, Z: yağ","X: protein, Y: karbonhidrat, Z: yağ",
 "X: karbonhidrat, Y: yağ, Z: protein","X: yağ, Y: protein, Z: karbonhidrat"],
[None,"X'in sindirimi ağızda başlamıştır; ağızda proteinler değil, karbonhidratlar sindirilmeye başlar.",
 "Y'nin sindirimi midede başlamıştır; yağların sindirimi midede değil, ince bağırsakta başlar.","Z'nin sindirimi yalnız ince bağırsakta gerçekleşmiştir; bu yağlara özgüdür."],
"X'in miktarı ağızda azalmaya başlamıştır; ağızda kimyasal sindirimi başlayan besin karbonhidrattır (nişasta). Y'nin miktarı ilk kez midede azalmıştır; midede proteinlerin kimyasal sindirimi başlar. Z'nin miktarı yalnız ince bağırsakta azalmıştır; yağların kimyasal sindirimi ince bağırsakta başlar. Grafikte yemek borusunda hiçbir besinin azalmadığına da dikkat edilmelidir.")

# 44
q("hata bulma","bağlam","zor",
"Arda, ders notlarına safra ile ilgili şu paragrafı yazdı: 'Karaciğerde üretilen safra (I) bir enzimdir ve (II) yağları daha küçük yapı birimlerine ayırarak kimyasal olarak sindirir. Safra (III) ince bağırsağa dökülür ve yağların (IV) küçük damlacıklara ayrılmasını sağlar.' Öğretmeni paragrafta bilimsel hatalar olduğunu söyledi.\n\n**Arda'nın paragrafındaki numaralı ifadelerden hangileri hatalıdır?**",
["I ve II","Yalnız I","II ve IV","III ve IV"],
[None,"II de hatalıdır; safra yağların yapısını değiştirmez.","IV doğrudur; safra yağları küçük damlacıklara ayırır.",
 "III ve IV doğrudur; safra ince bağırsağa dökülür ve yağları damlacıklara ayırır."],
"Safra enzim içermez (I hatalı) ve yağları yapı birimlerine ayırarak kimyasal sindirim yapmaz (II hatalı). Safra ince bağırsağa dökülür (III doğru) ve yağları küçük damlacıklara ayırır (IV doğru); yağın yapısı değişmediği için bu fiziksel sindirimdir. Yağların kimyasal sindirimini pankreas öz suyundaki enzimler yapar. 'Yalnız I' çeldiricisi, safranın kimyasal sindirim yaptığını düşünen öğrenciyi yakalar.")

# 45
GEM["P37"]=("""Two side-by-side magnified textbook-style cross-section diagrams of organ walls, same scale, simple flat colours on a white background. Panel 1 (stomach wall): a very thick wall made of three clearly visible layers of reddish muscle fibres running in different directions, with a few broad, low, soft folds on the inner surface; no finger-like projections. Panel 2 (small intestine wall): a thinner muscle layer, and the inner surface densely covered with many tall, thin finger-like projections (villi), each containing tiny red and blue blood vessels. No text, letters or numbers; leave an empty band under the panels.""",["1. kesit","2. kesit"])
q("karşılaştırma","görselli","zor",
"Fen kitabında iki organın çeperinden alınmış büyütülmüş kesitler yer alıyor. Kitapta 1. kesitin midenin, 2. kesitin ince bağırsağın çeperine ait olduğu belirtilmiş.\n\n**Kesitlerdeki yapısal farklar, iki organın görevleriyle nasıl ilişkilendirilir?**",
["1. kesitteki kalın kas katmanları besini karıştırmaya, 2. kesitteki çok sayıda çıkıntı besin emilimine uygundur.",
 "1. kesitteki kas katmanları besin emilimine, 2. kesitteki çıkıntılar besini karıştırmaya uygundur.",
 "İki kesitteki yapılar da yalnız besinlerin kimyasal sindirimine uygundur.",
 "2. kesitteki çıkıntılar yağları küçük damlacıklara ayıran safrayı üretmeye uygundur."],
[None,"Kas katmanları hareket sağlar, emilim yüzeyini artırmaz; görevler ters eşleştirilmiştir.",
 "Kas katmanları fiziksel sindirime, çıkıntılar emilime katkı sağlar.","Safra karaciğerde üretilir; bağırsak çıkıntıları safra üretmez."],
"Mide çeperinde farklı yönlerde uzanan kalın kas katmanları vardır; bu kaslar kasılıp gevşeyerek besini karıştırır ve fiziksel sindirime katkı sağlar. İnce bağırsak çeperindeki çok sayıda parmak biçimli çıkıntı emilim yüzeyini artırır ve içlerindeki kılcal damarlar sindirilmiş besinleri kana alır. İkinci seçenek, yapı ile görevi ters eşleştiren öğrenciyi yakalar.")

# 46
CIZ["P38"]=cizgi_kirik([1,2,3,4],[90,82,74,68],"Kalın bağırsaktaki ölçüm noktası (başlangıçtan sona)","Artıklardaki su oranı (%)",gen=(5.2,3.0))
q("varsayım","grafikli","orta",
"Bir tıp kitabındaki temsilî grafik, sindirilemeyen artıkların kalın bağırsak boyunca ilerlerken içerdiği su oranını göstermektedir.\n\n**Kalın bağırsak grafikte görülen görevini yapamasaydı hangi durum gözlenirdi?**",
["Artıklar sulu kalır ve vücut fazla su kaybeder.","Proteinlerin kimyasal sindirimi başlamaz.",
 "Nişastanın ağızdaki sindirimi durur.","Sindirilmiş besinler ince bağırsakta emilemez."],
[None,"Proteinlerin sindirimi midede başlar; kalın bağırsakla ilgisi yoktur.","Nişastanın sindirimi ağızda tükürükle başlar.",
 "Besin emilimi ince bağırsakta gerçekleşir; kalın bağırsağın görevi bunu etkilemez."],
"Grafikte artıklardaki su oranı kalın bağırsağın başından sonuna %90'dan %68'e inmiştir; kalın bağırsak artıklardaki suyu emmektedir. Bu görev yapılamasaydı su emilemez, artıklar sulu kalır ve vücut gereğinden fazla su kaybederdi. Son çeldirici, ince ve kalın bağırsaktaki emilimi aynı olay sanan öğrenciyi yakalar.")

# 47
GEM["P39"]=("""Clean textbook-style schematic diagram, front view, simple flat colours on a white background: a slim yellowish pancreas lying horizontally, its main duct drawn as a thin yellow tube running through its length and joining the first C-shaped section of the pink small intestine (duodenum). Near the point where the duct joins the intestine, the duct is completely blocked by a small dark-grey round plug; the duct before the plug looks swollen. One small solid dark-grey star marker with a thin leader line points to the plug. No liver or stomach. No text, letters or numbers.""",[])
q("varsayım","görselli","zor",
"Doktor, Ceren Hanım'ın sindirim şikâyetlerinin nedenini bir şemayla açıkladı. Şemada yıldızla gösterilen yerde pankreasın kanalı tıkanmıştır.\n\n**Bu tıkanıklık giderilmezse en çok hangi olay etkilenir?**",
["İnce bağırsakta besinlerin kimyasal sindiriminin tamamlanması","Ağızda nişastanın kimyasal sindiriminin başlaması",
 "Midede proteinlerin kimyasal sindiriminin başlaması","Kalın bağırsakta suyun emilmesi"],
[None,"Ağızdaki kimyasal sindirimi tükürük sağlar; pankreasla ilgisi yoktur.","Proteinlerin sindirimini mide öz suyu başlatır; pankreas öz suyu mideye dökülmez.",
 "Su emilimi kalın bağırsağın görevidir; pankreas öz suyuna bağlı değildir."],
"Pankreas öz suyu, kanalla ince bağırsağa dökülür ve içerdiği enzimlerle karbonhidratların, proteinlerin ve yağların kimyasal sindiriminin ince bağırsakta tamamlanmasını sağlar. Kanal tıkanınca öz su ince bağırsağa ulaşamaz ve besinler tam sindirilemez. 'Midede proteinlerin sindirimi' çeldiricisi, pankreas öz suyunun mideye döküldüğünü sanan öğrenciyi yakalar.")

# 48
q("varsayım","bağlam","kolay",
"Bir hastalık nedeniyle ince bağırsağının bir bölümü ameliyatla alınan Gizem Hanım'a, doktoru beslenmesine özellikle dikkat etmesini söyledi.\n\n**İnce bağırsağın bir bölümü alındığı için Gizem Hanım'ın hangi sorunla karşılaşması beklenir?**",
["Besinlerin emileceği yüzey azaldığından besinlerden yeterince yararlanamama",
 "Nişastanın ağızda sindirilememesi",
 "Midede proteinlerin sindiriminin başlamaması",
 "Karaciğerin safra üretememesi"],
[None,"Nişastanın sindirimi ağızda tükürükle başlar; ince bağırsaktan önce gerçekleşir.",
 "Proteinlerin sindirimi midede başlar; ameliyat mideyi etkilememiştir.","Safrayı karaciğer üretir; ince bağırsağın kısalması bunu etkilemez."],
"Sindirilmiş besinlerin emilimi büyük ölçüde ince bağırsakta gerçekleşir. Bağırsağın bir bölümü alınınca emilim yüzeyi küçülür; besinlerin bir kısmı kana geçemeden kalın bağırsağa ulaşır ve vücut besinlerden yeterince yararlanamaz. Diğer seçeneklerdeki olaylar ince bağırsaktan önce ya da başka organlarda gerçekleşir.")

# 49
CIZ["P40"]=tbl(["Tüp","Besin","Eklenen sıvı","1 saat sonraki gözlem"],
 [["1","Haşlanmış yumurta akı küpü","Mide öz suyu","Küp küçülmüş, sıvı bulanıklaşmış"],["2","Haşlanmış yumurta akı küpü","Tükürük","Küp değişmemiş"],
  ["3","Nişasta çözeltisi","Tükürük","İyotla koyu mavi renk vermedi"],["4","Nişasta çözeltisi","Mide öz suyu","İyotla koyu mavi renk verdi"]],gen=(6.0,2.4),gw=[4,18,12,24])
q("deney yorumlama","görselli","zor",
"Fen kulübünden Irmak, iki besin ile iki sindirim sıvısını farklı tüplerde birleştirdi ve tüpleri vücut sıcaklığında bir saat bekletti. Yumurta akı proteince, nişasta karbonhidratça zengin bir besindir.\n\n**Irmak'ın tablosundaki sonuçlardan hangisi çıkarılabilir?**",
["Her sindirim sıvısı yalnız belirli besinlerin kimyasal sindirimini gerçekleştirmiştir.",
 "Tükürük hem nişastayı hem de proteini kimyasal olarak sindirmiştir.",
 "Mide öz suyu nişastayı tükürükten daha iyi sindirmiştir.",
 "Yumurta akı küpünün küçülmesi, yapısı değişmeyen fiziksel sindirimdir."],
[None,"2. tüpte yumurta akı küpü değişmemiştir; tükürük proteini sindirmemiştir.","4. tüpte iyot koyu mavi renk vermiştir; mide öz suyu nişastayı sindirmemiştir.",
 "Tüpte kas hareketi ya da çalkalama yoktur; küçülme mide öz suyunun proteini sindirmesiyle olmuştur."],
"Mide öz suyu yumurta akını sindirmiş (1) ama nişastayı sindirmemiştir (4). Tükürük nişastayı sindirmiş (3) ama yumurta akını sindirmemiştir (2). Her sıvı yalnız belirli bir besin türüne etki etmiştir. Son çeldirici, küçülmeyi parçalanmayla açıklayıp kimyasal değişimi gözden kaçıran öğrenciyi yakalar.")

# 50
CIZ["P41"]=kartlar([("K","Yapıştırılan her organın yanına görevini anlatan etiketi yazmak"),("L","Taslağa göre kumaş ve kâğıt artıklarından organları kesip yapıştırmak"),
                    ("M","Posteri sınıfa sunup arkadaşlarının sorularını yanıtlamak"),("N","Maket üzerinde organların şekil ve konumlarını inceleyip taslak çizmek")])
q("süreç sıralama","görselli","kolay",
"Esra, sindirim sistemi posteri performans görevi için yapacaklarını dört karta yazdı.\n\n**Esra'nın kartları hangi sırayla uygulaması gerekir?**",
["N - L - K - M","L - N - K - M","N - K - L - M","N - L - M - K"],
[None,"Organlar, maket incelenip taslak çizilmeden kesilip yapıştırılamaz.","Etiket, yapıştırılan organın yanına yazılır; organ önce yapıştırılmalıdır.",
 "Sunum, poster tamamlandıktan, etiketler yazıldıktan sonra yapılır."],
"Esra önce maketi inceleyip organların şekil ve konumlarını taslağa aktarmalıdır (N). Ardından taslağa göre organları kumaş ve kâğıt artıklarından kesip yapıştırmalı (L), her organın yanına görevini yazmalıdır (K). En son posteri sınıfa sunmalıdır (M). 'N - K - L - M' çeldiricisi, kartlardaki 'yapıştırılan her organın' ifadesini gözden kaçıran öğrenciyi yakalar.")

# ================================================================ OYSS
# O1
GEM["P42"]=("""A school laboratory bench seen from the front, neatly arranged: a rack with six clean empty glass test tubes; a glass beaker with a cloudy milky-white liquid; a small clean plastic cup; a small brown glass dropper bottle with a dropper cap; a warm-water bath (a clear plastic container of water) with a simple glass thermometer standing in it; a plastic measuring cylinder; an empty glass dropper; a stopwatch; a marker pen. No text, letters or numbers on any object.""",[])
o("deney tasarımı","orta",
"Fen kulübünden Volkan, 'Tükürük nişastayı kimyasal olarak sindirir mi?' sorusunu araştırmak istiyor. Kullanabileceği malzemeler fotoğraflandı: beherde nişasta çözeltisi, kahverengi damlalıklı şişede iyot çözeltisi, plastik bardakta tükürük toplanacak.",
[("Volkan'ın araştırması için sınanabilir bir hipotez yazınız.","Tükürük eklenen nişasta çözeltisinde, bir süre sonra iyotla nişasta saptanmaz; tükürük nişastayı kimyasal olarak sindirir.",2,
  "Tükürük ile nişasta arasındaki ilişkiyi kuran ama sınanabilir biçimde yazılmamış (gözlenecek sonucu belirtmeyen) hipotez 1 puan alır."),
 ("Fotoğraftaki malzemeleri kullanarak deneyin adımlarını yazınız. Kontrol tüpünü ve sabit tutacağınız değişkenleri belirtiniz.","1) İki tüpe ölçü silindiriyle eşit miktarda nişasta çözeltisi koymak. 2) Birine tükürük, diğerine aynı miktarda su eklemek (su eklenen tüp kontrol tüpüdür). 3) İki tüpü aynı süre ılık su banyosunda bekletmek. 4) Süre sonunda iki tüpe de birkaç damla iyot ekleyip renkleri karşılaştırmak. Sabit: nişasta miktarı, sıvı miktarı, sıcaklık, bekleme süresi.",5,
  "Kontrol tüpü kurulmuş ama sabit değişkenlerden en az ikisi yazılmamışsa 3 puan; kontrol tüpü yoksa ve yalnız tükürüklü tüp test ediliyorsa 1 puan verilir."),
 ("Hipotez doğruysa iki tüpte hangi renkleri gözlemeyi beklersiniz? Nedenini açıklayınız.","Tükürüklü tüpte koyu mavi renk oluşmaz, çünkü nişasta sindirilmiştir; kontrol tüpünde koyu mavi renk oluşur, çünkü nişasta olduğu gibi durmaktadır.",3,
  "İki tüpün rengini doğru yazıp nedenini açıklamayan 2 puan; yalnız bir tüpü doğru açıklayan 1 puan alır.")])

# O2
CIZ["P43"]=tbl(["Tüp","İçindekiler (eşit miktarlarda)","20 dakika sonra iyot eklenince"],[["1","Ekmek suyu + tükürük","Sarımsı kahverengi (iyodun rengi)"],
 ["2","Ekmek suyu + saf su","Koyu mavi"],["3","Saf su + tükürük","Sarımsı kahverengi (iyodun rengi)"]],gen=(6.0,1.9),gw=[4,24,26])
o("deney yorumlama","orta",
"Nazlı, ekmek suyu ile yaptığı deneyde üç tüpü aynı sıcaklıkta 20 dakika bekletti, sonra her tüpe iyot çözeltisi ekledi. İyot, nişasta varsa koyu mavi renk verir.",
[("Tüplerden hangi ikisinin sonuçları tükürüğün nişastayı sindirdiğini gösterir? Açıklayınız.","1. ve 2. tüpler. İki tüpte de aynı ekmek suyu vardır; yalnız tükürük farklıdır. Tükürüklü 1. tüpte koyu mavi renk oluşmamış, 2. tüpte oluşmuştur; tükürük nişastayı sindirmiştir.",4,
  "Doğru tüpleri seçip renk farkıyla gerekçelendirmeyen 2 puan; yalnız 1. tüpü yorumlayan 1 puan alır."),
 ("3. tüp deneye neden eklenmiş olabilir?","Tükürüğün kendisinin iyotla koyu mavi renk vermediğini, yani 1. tüpteki sonucun tükürüğün renginden kaynaklanmadığını göstermek için.",3,
  "'Karşılaştırma için' deyip neyin kontrol edildiğini açıklamayan 1 puan alır."),
 ("Yutulan ekmekteki nişastanın kimyasal sindirimi sindirim kanalının hangi organında tamamlanır? Hangi salgı bu sindirime katılır?","İnce bağırsakta tamamlanır; pankreas öz suyu (ve bağırsak öz suyu) bu sindirime katılır.",3,
  "Organı doğru yazıp salgıyı yazmayan 2 puan; organı mide yazan 0 puan alır.")])

# O3
GEM["P44"]=("""A student's model of the human digestive system made from coloured modelling clay on a white cardboard sheet, front view, simple and tidy, like a school project. A narrow red clay tube goes down from a clay mouth to a pink J-shaped clay stomach; a long thin yellow clay rope is coiled tightly in the middle (small intestine); a thicker brown clay rope frames the coils on three sides (large intestine); a large dark-red clay liver sits at the upper left, above the stomach; a slim light-orange clay pancreas lies just below the stomach. Five small solid dark-grey geometric markers with thin leader lines: a star on the red tube, a triangle on the pink stomach, a circle on the dark-red liver, a square on the light-orange pancreas, a diamond on the thin coiled yellow rope. No text, letters or numbers.""",[])
o("model-benzetme","kolay",
"Rüzgar, oyun hamurundan bir sindirim sistemi modeli yaptı. Modeldeki beş yapı geometrik işaretlerle gösterilmiştir.",
[("Yıldız, üçgen ve baklava ile gösterilen yapıların adlarını ve her birinde gerçekleşen bir olayı yazınız.","Yıldız: yemek borusu, lokmayı kas hareketleriyle mideye iletir. Üçgen: mide, besini karıştırır ve proteinlerin kimyasal sindirimini başlatır. Baklava: ince bağırsak, kimyasal sindirim tamamlanır ve sindirilmiş besinler emilir.",5,
  "Üç yapının adını doğru yazıp görevlerden yalnız birini doğru açıklayan 3 puan; yalnız adları doğru yazan 2 puan alır."),
 ("Daire ve kare ile gösterilen yapıları diğer üç yapıdan ayıran özellik nedir? Bu yapıların sindirime katkısını yazınız.","Daire (karaciğer) ve kare (pankreas) yardımcı organlardır; besinler içlerinden geçmez. Karaciğer safra üretir; safra yağları küçük damlacıklara ayırır. Pankreas, ince bağırsağa dökülen ve kimyasal sindirime katılan pankreas öz suyunu üretir.",5,
  "Besinlerin bu organlardan geçmediğini belirtip yalnız bir organın katkısını açıklayan 3 puan; safrayı enzim olarak açıklayan cevap en fazla 2 puan alır.")])

# O4
CIZ["P45"]=kanal(["Ağız","K","L","Mide","M","N","Anüs"],yan={4:"Karaciğer ve pankreas salgıları"},gen=(6.0,2.6))
o("süreç açıklama","orta",
"Tolga, bir lokmanın vücuttaki yolunu akış şemasıyla gösterdi; bazı yapıların adlarını harflerle gizledi. Turuncu kutudaki salgılar kesikli okla gösterilen bölüme dökülmektedir.",
[("K, L, M ve N ile gösterilen yapıların adlarını yazınız.","K: yutak, L: yemek borusu, M: ince bağırsak, N: kalın bağırsak.",4,
  "Bağırsakların sırasını ters yazan, diğerlerini doğru yazan 2 puan; yalnız iki harfi doğru yazan 1 puan alır."),
 ("Şemadaki yapılardan hangilerinde kimyasal sindirim gerçekleşir? Her biri için sindirimi başlayan ya da tamamlanan besin türünü yazınız.","Ağız: karbonhidratların (nişastanın) kimyasal sindirimi başlar. Mide: proteinlerin kimyasal sindirimi başlar. M (ince bağırsak): yağların sindirimi başlar, bütün besinlerin kimyasal sindirimi tamamlanır.",4,
  "Üç organı doğru seçip besin türlerinden birini eksik ya da yanlış yazan 3 puan; yalnız organları doğru seçen 2 puan alır."),
 ("Karaciğer ve pankreas salgılarının M bölümüne dökülmesinin nedeni nedir?","Besinlerin kimyasal sindirimi ince bağırsakta tamamlanır; pankreas öz suyu kimyasal sindirime, safra yağların fiziksel sindirimine burada katılır.",2,
  "Yalnız 'sindirime yardım eder' diyen 1 puan alır.")])

# O5
o("neden-sonuç","kolay",
"Ali Dede'nin birkaç azı dişi eksik olduğu için yemeklerini iyi çiğneyemeden yutuyor. Son zamanlarda yemekten sonra midesinde ağırlık hissettiğini söylüyor.",
[("Dişlerin sindirimdeki görevini ve bu görevin hangi sindirim türüne girdiğini yazınız.","Dişler besinleri kesip parçalar ve ezip öğütür; besinin yapısı değişmediği için bu fiziksel sindirimdir.",3,
  "Görevi doğru yazıp sindirim türünü yazmayan ya da kimyasal diyen 1 puan alır."),
 ("Besinlerin iyi çiğnenmemesi midedeki sindirimi nasıl etkiler? Açıklayınız.","Büyük parçaların sindirim sıvılarıyla temas eden yüzeyi küçüktür; mide öz suyu besinlere daha yavaş etki eder, mide kasları daha uzun çalışır ve besin midede daha uzun kalır.",4,
  "Yüzey ya da sindirimin yavaşlaması fikrinden yalnız birini yazan 2 puan alır."),
 ("Ali Dede'ye sindirimini kolaylaştırmak için iki öneri yazınız.","Diş hekimine gidip eksik dişlerini tamamlatmak; besinleri küçük parçalar hâlinde ve yavaş yemek; yumuşak besinleri tercih etmek.",3,
  "Tek bir uygun öneri yazan 2 puan alır; sindirimle ilgisi olmayan öneri puan almaz.")])

# O6
CIZ["P46"]=cubuk2(["Mide","İnce bağırsak","Kalın bağırsak"],[3,5,20],"Besinin kaldığı süre (saat)",birim=" sa",renk="#8d6e63",gen=(5.0,2.9))
o("veri yorumlama","orta",
"Hande, bir öğün yemeğin mide ve bağırsaklarda kaldığı ortalama süreleri bir sağlık kaynağından bulup sütun grafiğine aktardı.",
[("Grafiğe göre besin en uzun süre hangi organda kalmaktadır? Bu organda gerçekleşen olayı yazınız.","Kalın bağırsakta (20 saat). Kalın bağırsakta sindirilemeyen artıklardaki su ve mineraller emilir, artıklar katılaşır.",3,
  "Organı doğru bulup olayı 'sindirim' olarak yazan 1 puan alır."),
 ("Besinin ince bağırsakta 5 saat kalmasını, ince bağırsağın görevleriyle ilişkilendiriniz.","İnce bağırsakta karbonhidrat, protein ve yağların kimyasal sindirimi tamamlanır ve sindirilmiş besinler emilir. Bu olayların tamamlanması için besinin bir süre bağırsakta kalması gerekir.",4,
  "Sindirimin tamamlanmasından ya da emilimden yalnız birini yazan 2 puan alır."),
 ("Hande, grafiğe ağız ve yemek borusunu da eklemek istiyor. Bu iki organın sütunu grafikte nasıl görünür? Neden?","Çok kısa, neredeyse görünmez olur; besin ağızda yalnız birkaç saniye ile dakikalar arası, yemek borusunda yaklaşık 10 saniye kalır.",3,
  "'Kısa olur' deyip gerekçe yazmayan 1 puan alır.")])

# O7
GEM["P47"]=("""A tidy classroom table with materials for a model experiment, seen from the front: three strips of material of exactly the same length and width laid side by side — a smooth clear plastic strip, a flat thin cotton cloth strip, and a thick looped terry-towel strip; three identical clear glass bowls each filled with the same amount of water; a plastic measuring cylinder; a kitchen timer; a pair of tweezers. No text, letters or numbers on any object.""",[])
o("deney tasarımı","zor",
"Sarp, 'İnce bağırsağın iç yüzeyindeki çok sayıda çıkıntı, emilimi artırır.' fikrini bir modelle sınamak istiyor. Kullanabileceği malzemeler fotoğraflandı: aynı boyutta plastik şerit, düz bez ve ilmekli havlu, eşit miktarda su bulunan üç kap, ölçü silindiri ve zamanlayıcı.",
[("Modelde emilimin ölçüsü olarak neyi ölçebilirsiniz? Bağımsız ve bağımlı değişkeni yazınız.","Şeritlerin tuttuğu (emdiği) su miktarı ölçülür. Bağımsız değişken: şeridin yüzey yapısı (düz ya da ilmekli). Bağımlı değişken: şeridin tuttuğu su miktarı.",4,
  "Ölçülecek niceliği doğru yazıp değişkenlerden birini yanlış yazan 2 puan alır."),
 ("Deneyin adımlarını yazınız. Hangi değişkenleri sabit tutacağınızı belirtiniz.","1) Şeritleri eşit miktarda su bulunan kaplara aynı anda batırmak. 2) Zamanlayıcıyla aynı süre (örneğin 1 dakika) bekletmek. 3) Şeritleri çıkarıp kaplarda kalan suyu ölçü silindiriyle ölçmek. 4) Tutulan suyu başlangıçtaki sudan çıkarak hesaplamak. Sabit: şerit boyutu, su miktarı, bekletme süresi.",4,
  "Adımları yazıp sabit değişkenlerden yalnız birini yazan 3 puan; ölçüm adımı olmayan plan 1 puan alır."),
 ("Modelin ince bağırsağı temsil etmekteki bir sınırlılığını yazınız.","Havlu suyu yalnız tutar; ince bağırsaktaki gibi sindirilmiş besinleri kana aktarmaz. Ayrıca bağırsak çıkıntılarının içindeki kılcal damarlar modelde yoktur.",2,
  "Sınırlılığı yazıp ince bağırsakla karşılaştırmayan 1 puan alır.")])

# O8
CIZ["P48"]=tbl(["Yapı","Posterde yazan görev"],[["Ağız","Nişastanın kimyasal sindirimi başlar; dişler besini parçalar."],["Mide","Sindirilmiş besinlerin büyük kısmı burada kana geçer."],
 ["Karaciğer","Safra üretir."],["Safra","Yağları kimyasal olarak sindiren bir enzimdir."],["Kalın bağırsak","Su ve mineraller emilir."]],gen=(6.0,2.3),gw=[12,40])
o("hata bulma","orta",
"Taylan'ın sindirim sistemi posterinden alınan bilgiler tabloda verilmiştir. Öğretmeni, tablodaki satırlardan ikisinde bilimsel hata olduğunu söyledi.",
[("Hatalı iki satırı bulunuz ve her birini doğru biçimde yeniden yazınız.","Mide: besini karıştırır, proteinlerin kimyasal sindirimini başlatır; sindirilmiş besinler ince bağırsakta kana geçer. Safra: enzim değildir; yağları küçük damlacıklara ayırarak fiziksel sindirimlerine yardım eder.",6,
  "İki hatalı satırı bulup yalnız birini doğru düzelten 4 puan; yalnız bir hatalı satırı bulup düzelten 3 puan alır."),
 ("Fiziksel sindirim ile kimyasal sindirim arasındaki farkı, tablodan birer örnekle açıklayınız.","Fiziksel sindirimde besin küçük parçalara ayrılır ama yapısı değişmez; örneğin dişlerin besini parçalaması. Kimyasal sindirimde besin enzimlerle daha küçük yapı birimlerine ayrılır ve yapısı değişir; örneğin nişastanın ağızda sindirimi.",4,
  "Farkı doğru açıklayıp örnek vermeyen 2 puan; yalnız örnek veren 1 puan alır.")])

# O9
GEM["P49"]=("""Clean textbook-style side-view schematic diagram of a human head and neck cut in half to show the inside, simple flat colours, not realistic. Show the mouth with tongue and teeth, the throat area behind the mouth (pharynx) where the food passage and air passage meet, the windpipe in front (light blue) and the esophagus behind it (pink) going down. A small round brown lump of chewed food (bolus) is drawn in the throat area, entering the top of the esophagus. Three small solid dark-grey geometric markers with thin leader lines: a star on the tongue, a triangle on the throat area where the passages meet, a circle on the esophagus. No text, letters or numbers.""",[])
o("süreç açıklama","orta",
"Fen kitabındaki şema, yutma sırasında lokmanın ağızdan yemek borusuna geçişini göstermektedir. Şemadaki üç yapı geometrik işaretlerle gösterilmiştir.",
[("Yıldız, üçgen ve daire ile gösterilen yapıların adlarını yazınız.","Yıldız: dil, üçgen: yutak, daire: yemek borusu.",3,
  "İki yapıyı doğru adlandıran 2 puan, bir yapıyı doğru adlandıran 1 puan alır."),
 ("Dilin lokma oluşumundaki görevini yazınız. Bu görev hangi sindirim türüne katkı sağlar?","Dil besini tükürükle karıştırır, lokma hâline getirir ve yutağa doğru iter. Besinin yapısı değişmediği için fiziksel sindirime katkı sağlar.",3,
  "Görevi doğru yazıp sindirim türünü kimyasal olarak belirten 1 puan alır."),
 ("Lokma daireyle gösterilen yapıda mideye nasıl ilerler? Bu yapıda kimyasal sindirim olur mu? Açıklayınız.","Yemek borusunun kasları lokmanın arkasında sırayla kasılıp önünde gevşeyerek lokmayı mideye iter. Yemek borusunda sindirim olmaz; yalnız iletim gerçekleşir.",4,
  "İlerlemeyi yer çekimiyle açıklayan 1 puan; kas hareketini yazıp sindirim olmadığını belirtmeyen 3 puan alır.")])

# O10
CIZ["P50"]=grid(["Tükürük bezleri","Yemek borusu","Karaciğer","Mide","Pankreas","İnce bağırsak","Kalın bağırsak","Safra kesesi"],sutun=4,w=12)
o("sınıflandırma","orta",
"Poyraz'ın çalışma kâğıdındaki yapılandırılmış gridde sindirimle ilgili sekiz yapı numaralandırılmıştır.",
[("Griddeki yapıları 'Besinlerin içinden geçtiği yapılar' ve 'Besinlerin içinden geçmediği, sindirime yardım eden yapılar' olarak iki gruba ayırınız.","Besinlerin geçtiği yapılar: 2 (yemek borusu), 4 (mide), 6 (ince bağırsak), 7 (kalın bağırsak). Geçmediği yapılar: 1 (tükürük bezleri), 3 (karaciğer), 5 (pankreas), 8 (safra kesesi).",4,
  "Bir ya da iki yapıyı yanlış gruba yazan 2 puan alır; üç ve daha fazla hata 0 puan alır."),
 ("İkinci gruptaki yapıların salgılarının döküldüğü yeri ve bu salgıların sindirime katkısını yazınız.","Tükürük bezlerinin salgısı ağza dökülür, nişastanın kimyasal sindirimini başlatır. Karaciğerin ürettiği ve safra kesesinde depolanan safra ince bağırsağa dökülür, yağları küçük damlacıklara ayırır. Pankreas öz suyu ince bağırsağa dökülür, besinlerin kimyasal sindirimine katılır.",6,
  "Üç salgıdan ikisini döküldüğü yer ve katkısıyla doğru yazan 4 puan; yalnız döküldükleri yerleri doğru yazan 2 puan alır.")])

# O11
o("neden-sonuç","zor",
"Ahmet Bey, çok yağlı bir akşam yemeğinden sonra uzun süre midesinin şiştiğini ve hazımsızlık çektiğini söyledi. Doktoru, safra yolunda daralma olduğunu ve safranın bağırsağa yeterince ulaşamadığını belirledi.",
[("Safra nerede üretilir, nereye dökülür ve yağların sindirimine nasıl yardım eder?","Safra karaciğerde üretilir (safra kesesinde depolanır) ve ince bağırsağa dökülür. Yağları küçük damlacıklara ayırarak yüzeylerini artırır; bu fiziksel sindirimdir.",4,
  "Üretildiği ve döküldüğü yeri doğru yazıp etkisini açıklamayan 2 puan; safrayı enzim olarak açıklayan cevap en fazla 2 puan alır."),
 ("Safra bağırsağa yeterince ulaşamazsa yağların kimyasal sindirimi neden yavaşlar? Açıklayınız.","Yağlar büyük damlalar hâlinde kalır; pankreas öz suyundaki enzimlerin etki edeceği yüzey küçülür. Bu nedenle yağların kimyasal sindirimi yavaşlar.",4,
  "Yağların damlacıklara ayrılamadığını yazıp enzimlerin etki yüzeyiyle ilişkilendirmeyen 2 puan alır."),
 ("Ahmet Bey'e beslenmesiyle ilgili bir öneri yazınız.","Tedavi sürecinde yağlı yemekleri azaltması, az ve sık yemesi.",2,
  "Sindirimle ilgisi olmayan genel öneri (yalnız 'spor yapsın') 0 puan alır.")])

# O12
GEM["P51"]=("""Three equal panels in one row, each showing the same clear glass jar with a lid, half-filled with water, side view on a white table. Panel 1: a layer of yellow cooking oil floats on top of the water as one smooth, separate layer. Panel 2: the jar has just been shaken; the oil is broken into some large drops that are already rising back to form a layer on top. Panel 3: a few drops of dish soap were added before shaking; the liquid looks evenly cloudy, with the oil spread through the water as countless very tiny droplets and no separate oil layer. No text, letters or numbers; leave an empty band under the panels.""",["1. Su + yağ","2. Su + yağ, çalkalandı","3. Su + yağ + deterjan, çalkalandı"])
o("model-benzetme","orta",
"Fen kulübü, safranın yağlara etkisini modellemek için kavanozlarla bir etkinlik yaptı; modelde bulaşık deterjanı safranın yerine kullanıldı.",
[("2. ve 3. kavanozdaki gözlemleri karşılaştırınız. Bu fark safranın hangi etkisini modellemektedir?","2. kavanozda yağ büyük damlalara ayrılıp yeniden üstte toplanmıştır; 3. kavanozda deterjan yağı çok küçük damlacıklara ayırmış, yağ su içinde dağılmıştır. Bu, safranın yağları küçük damlacıklara ayırmasını modeller.",4,
  "Gözlem farkını doğru yazıp safrayla ilişkilendirmeyen 2 puan alır."),
 ("Safranın yaptığı bu değişim fiziksel sindirim mi, kimyasal sindirim mi? Gerekçenizi yazınız.","Fiziksel sindirimdir; yağ yalnız küçük damlacıklara ayrılır, yapısı değişmez ve yeni madde oluşmaz.",3,
  "Doğru türü yazıp gerekçe vermeyen 1 puan alır."),
 ("Yağların küçük damlacıklara ayrılması, ince bağırsakta kimyasal sindirimi nasıl kolaylaştırır?","Damlacıklar küçüldükçe toplam yüzey artar; pankreas öz suyundaki enzimler yağlara daha geniş yüzeyden etki eder ve sindirim hızlanır.",3,
  "'Kolaylaştırır' deyip yüzey ya da enzim ilişkisini kurmayan 1 puan alır.")])

# O13
CIZ["P52"]=coklu(["Ağız","Yemek borusu","Mide","İnce bağırsak (ilk bölüm)","İnce bağırsak (son bölüm)"],[[100,100,100,55,5],[100,100,100,90,60]],["Sağlıklı kişi","Safra yolu tıkalı kişi"],"Sindirim kanalı bölümü","Sindirilmeden kalan yağ (%)",gen=(6.0,3.2))
o("veri yorumlama","zor",
"Bir sağlık dergisinde, sağlıklı bir kişi ile safra yolu tıkalı bir kişinin sindirim kanalı boyunca sindirilmeden kalan yağ miktarını karşılaştıran temsilî bir grafik yayımlandı.",
[("Grafiğe göre yağların kimyasal sindirimi hangi organda başlar? Grafikten kanıt gösteriniz.","İnce bağırsakta başlar; iki kişide de yağ miktarı ağız, yemek borusu ve midede %100'de kalmış, ilk kez ince bağırsakta azalmıştır.",3,
  "Organı doğru yazıp grafikten kanıt göstermeyen 1 puan alır."),
 ("İki kişinin ince bağırsağın son bölümündeki değerlerini karşılaştırınız. Farkın nedenini açıklayınız.","Sağlıklı kişide %5, safra yolu tıkalı kişide %60 yağ sindirilmeden kalmıştır. Safra bağırsağa ulaşmadığı için yağlar küçük damlacıklara ayrılamamış, enzimlerin etki yüzeyi küçük kalmış ve yağlar daha az sindirilmiştir.",5,
  "Değerleri doğru karşılaştırıp nedeni yalnız 'safra yok' diye açıklayan 3 puan; safrayı yağları kimyasal sindiren madde olarak açıklayan cevap en fazla 2 puan alır."),
 ("Safra yolu tıkalı kişide yağların bir kısmı yine de sindirilmiştir. Bunu hangi salgı sağlamış olabilir?","Pankreas öz suyu; içerdiği enzimler yağları, damlacıklar büyük olsa da bir ölçüde sindirebilir.",2,
  "Salgıyı 'safra' olarak yazan 0 puan alır.")])

# O14
GEM["P53"]=("""A kitchen table with materials for a simple experiment, seen from the front: two identical round plain crackers on a small plate; a stone mortar and pestle; two identical clear glass cups each filled with the same amount of water; a digital kitchen stopwatch with a blank display; a teaspoon. No text, letters or numbers on any object.""",[])
o("deney tasarımı","zor",
"Ümran, 'Besinlerin dişlerle küçük parçalara ayrılması, sindirim sıvılarının besinlere etki etmesini hızlandırır.' hipotezini bir modelle sınamak istiyor. Kullanabileceği malzemeler fotoğraflandı: iki özdeş kraker, havan, eşit miktarda su bulunan iki bardak ve kronometre. Modelde su, sindirim sıvısının; krakerin suda dağılması ise sindirimin yerine kullanılacak.",
[("Deneyin bağımsız ve bağımlı değişkenini yazınız.","Bağımsız değişken: krakerin parçalanma durumu (bütün ya da havanda ezilmiş). Bağımlı değişken: krakerin suda tamamen dağılma süresi.",3,
  "İki değişkenden yalnız birini doğru yazan 1 puan; ikisini yer değiştirerek yazan 0 puan alır."),
 ("Fotoğraftaki malzemelerle deneyin adımlarını yazınız.","1) Krakerlerden birini havanda ezmek, diğerini bütün bırakmak. 2) İkisini aynı anda eşit miktarda su bulunan bardaklara koymak. 3) Kronometreyle her birinin suda tamamen dağılma süresini ölçmek. 4) Deneyi birkaç kez tekrarlayıp sonuçları tabloya yazmak.",4,
  "Ezme, aynı anda koyma ve süre ölçme adımlarını yazıp tekrar ya da kayıt adımı olmayan plan 3 puan; süre ölçülmeyen plan 1 puan alır."),
 ("Hipotez doğruysa hangi sonucu beklersiniz? Bu sonucu dişlerin görevleriyle ilişkilendiriniz.","Ezilmiş kraker daha kısa sürede dağılır. Dişler besini parçalayarak sindirim sıvılarının etki ettiği yüzeyi artırır; bu da kimyasal sindirimi hızlandırır.",3,
  "Beklenen sonucu yazıp dişlerle ilişkilendirmeyen 1 puan alır.")])

# O15
CIZ["P54"]=tbl(["Özellik","Mide","İnce bağırsak","Kalın bağırsak"],[["Fiziksel sindirim","Var (kas hareketleri)","Var (kas hareketleri, safra)","Yok"],
 ["Kimyasal sindirim","Proteinlerin sindirimi başlar","Tüm besinlerin sindirimi tamamlanır","Yok"],["Emilim","Yok denecek kadar az","Sindirilmiş besinler, su","Su, mineraller"],
 ["Besinin kaldığı süre","2-4 saat","3-5 saat","10-30 saat"]],gen=(6.0,2.4),gw=[13,17,20,13])
o("karşılaştırma","zor",
"Feyza, üç organı karşılaştırmak için kaynaklardan bulduğu bilgilerle bir tablo hazırladı.",
[("Tabloya göre üç organdan hangisinin görevleri diğer ikisinden en çok farklıdır? Gerekçesiyle yazınız.","Kalın bağırsak; mide ve ince bağırsakta hem fiziksel hem kimyasal sindirim olur, kalın bağırsakta sindirim olmaz, yalnız su ve mineraller emilir.",3,
  "Kalın bağırsağı seçip gerekçede sindirim olmamasına değinmeyen 1 puan alır."),
 ("İnce bağırsağı 'sindirimin ve emilimin merkezi' olarak tanımlayan bir öğrenciye katılır mısınız? Tablodan iki kanıtla açıklayınız.","Katılırım. İnce bağırsakta tüm besinlerin kimyasal sindirimi tamamlanır ve sindirilmiş besinler emilir; ayrıca safra ile fiziksel sindirim de burada gerçekleşir.",4,
  "Katılıp yalnız bir kanıt gösteren 2 puan alır; kanıt göstermeyen cevap 0 puan alır."),
 ("Midede emilimin yok denecek kadar az olması, midenin görevleriyle nasıl açıklanır?","Midede besinler henüz tam sindirilmemiştir; mide besini karıştırıp proteinlerin sindirimini başlatır. Emilim, sindirim tamamlandıktan sonra ince bağırsakta gerçekleşir.",3,
  "Yalnız 'sindirim bitmemiştir' diyen 1 puan alır.")])
