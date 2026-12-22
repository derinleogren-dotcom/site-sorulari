KOD="FB.6.3.3"; AD="Tohumun çimlenmesine etki eden faktörlere ilişkin hipotez oluşturabilme"
from ciz import *
import textwrap
import matplotlib.patches as mp
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,kurgu,k,s,cel,coz,g=None,islev=None,baglam=True):
    d=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k,s=s,cel=[None]+cel,coz=coz)
    if g: d["g"]=g; d["islev"]="Öğrenci "+islev+" bilgisini yalnız görselden alır."
    if not baglam: d["baglam"]=False
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
R=["#4a90d9","#ef8a3c","#6aa84f","#9c6bb3"]
def _tr(v): return f"{v:g}".replace(".",",")
def tbl(baslik,satir,gw=None,W=5.7,fs=10):
    n=len(baslik); Rr=[list(map(str,baslik))]+[list(map(str,r)) for r in satir]
    if gw is None: gw=[min(max(max(len(r[j]) for r in Rr),7),26) for j in range(n)]
    cw=[W*g/sum(gw) for g in gw]; cpi=72/(fs*.66)
    rows=[["\n".join(textwrap.wrap(c,max(4,int((cw[j]-.12)*cpi)),break_long_words=False)) for j,c in enumerate(r)] for r in Rr]
    lh=fs*1.25/72; rh=[max(c.count("\n")+1 for c in r)*lh+.17 for r in rows]; H=sum(rh)
    def f(ax):
        ax.set_xlim(-.02,W+.02); ax.set_ylim(-H-.02,.02); ax.axis("off"); y=0
        for i,r in enumerate(rows):
            x=0
            for j,c in enumerate(r):
                ax.add_patch(Rectangle((x,y-rh[i]),cw[j],rh[i],fc="#dbe8f5" if i==0 else ("#f7f9fc" if i%2==0 else "white"),ec="#444",lw=.9))
                ax.text(x+cw[j]/2,y-rh[i]/2,c,ha="center",va="center",fontsize=fs,weight="bold" if i==0 or j==0 else "normal",linespacing=1.15); x+=cw[j]
            y-=rh[i]
    return (f,(W+.25,H+.25))
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#33658a",fs=9.5,w=None,b=False,st="round,pad=.38"):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,weight="bold" if b else "normal",bbox=dict(boxstyle=st,fc=fc,ec=ec,lw=1.2),zorder=3)
def _ok(ax,a,b,et=None,rad=0,c="#444",fs=9.5):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.5,color=c,connectionstyle=f"arc3,rad={rad}"),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2,et,ha="center",va="center",fontsize=fs,bbox=dict(fc="white",ec="none",pad=1),zorder=4)
def cub(ad,ser,yl,xl="",gen=(5.4,3.0),ylim=None,etik=True,renk=None,yatay=False):
    """ser: {'seri adı': [değerler]} ya da [değerler]"""
    if not isinstance(ser,dict): ser={"":ser}
    def f(ax):
        n=len(ser); w=.62/n if n>1 else .55; mx=max(max(v) for v in ser.values()); har=["","//","..",""]
        for i,(e,v) in enumerate(ser.items()):
            xs=[j+(i-(n-1)/2)*w for j in range(len(v))]
            (ax.barh if yatay else ax.bar)(xs,v,w*.94,color=(renk or R)[i],ec="k",lw=.9,label=e,hatch=har[i])
            if etik:
                for x,d in zip(xs,v):
                    if yatay: ax.text(d+mx*.02,x,_tr(d),va="center",fontsize=9.5)
                    else: ax.text(x,d+mx*.025,_tr(d),ha="center",fontsize=9.5)
        if yatay: ax.set_yticks(range(len(ad)),ad,fontsize=9.5); ax.set_xlabel(yl); ax.set_xlim(0,mx*1.15); ax.set_xticks(range(0,int(mx)+3,2)); ax.invert_yaxis()
        else: ax.set_xticks(range(len(ad)),ad,fontsize=9.5); ax.set_ylabel(yl); ax.set_ylim(0,ylim or mx*(1.32 if n>1 else 1.17)); ax.set_xlabel(xl)
        if n>1: ax.legend(fontsize=9,ncol=n,loc="best" if yatay else "upper center",frameon=False)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
def cizg(x,ser,xl,yl,gen=(5.4,3.1),yt=None,ym=None,uc=True):
    def f(ax):
        for i,((e,y),m) in enumerate(zip(ser.items(),("-o","--s","-.^",":D"))): ax.plot(x[:len(y)],y,m,color=R[i],lw=2,label=e,ms=6)
        ax.set_xticks(x); ax.set_ylim(0,ym or max(max(y) for y in ser.values())*1.15); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.35)
        if yt is not None: ax.set_yticks(yt)
        if len(ser)>1: ax.legend(fontsize=9.5)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
def mini(gr,xl,yl,gen=(5.8,4.0),ym=None):
    """4 küçük grafik: [(ad,x,y)]"""
    def f(ax):
        ax.axis("off"); fig=ax.figure
        for i,(ad,x,y) in enumerate(gr):
            a=ax.inset_axes([.07+(i%2)*.52,.60-(i//2)*.56,.40,.36]); a.plot(x,y,"-o",color="#33658a",lw=2,ms=4)
            a.set_ylim(0,ym*1.12 if ym else max(max(g[2]) for g in gr)*1.15); a.set_xticks(x); a.tick_params(labelsize=9); a.grid(alpha=.3); a.set_title(ad,fontsize=11,weight="bold",pad=3)
            a.set_xlabel(xl,fontsize=9,labelpad=1); a.set_ylabel(yl,fontsize=9)
    return (f,gen)
def akis(kutular,oklar,xl,yl,gen,fs=9.5):
    """kutular: {ad:(x,y,metin,genislik[,renk])}, oklar: [(a,b[,etiket])] koordinatla: ((x1,y1),(x2,y2),etiket)"""
    def f(ax):
        ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis("off")
        for k in kutular: _kutu(ax,k[0],k[1],k[2],w=k[3],fs=fs,fc=k[4] if len(k)>4 else "#e3f2fd")
        for a in oklar: _ok(ax,a[0],a[1],a[2] if len(a)>2 else None,a[3] if len(a)>3 else 0)
    return (f,gen)
def defter(bas,sat,gen=(5.4,2.6),w=62):
    L=[]; 
    for s in sat: L+=textwrap.wrap(s,w,subsequent_indent="   ")
    def f(ax):
        n=len(L)+1.6; ax.set_xlim(0,10); ax.set_ylim(-n,0.3); ax.axis("off")
        ax.add_patch(Rectangle((0,-n),10,n+.3,fc="#fffdf2",ec="#8a7a4a",lw=1.3)); ax.plot([.45,.45],[-n,.3],c="#d98080",lw=1)
        ax.text(.65,-.55,bas,fontsize=10.5,weight="bold",va="center")
        for i,l in enumerate(L):
            ax.plot([.0,10],[-2.0-i,-2.0-i],c="#c9d6e6",lw=.6); ax.text(.65,-1.55-i,l,fontsize=9.8,va="center")
    return (f,(gen[0],.27*(len(L)+2)+.2))
def kartlar(liste,sutun=2,w=27,gen=None,h=1.1,fs=9.5):
    sat=(len(liste)-1)//sutun+1
    def f(ax):
        for i,(et,t) in enumerate(liste):
            x=(i%sutun)*5.2; y=-(i//sutun)*(h+.35)
            ax.add_patch(mp.FancyBboxPatch((x,y-h/2),4.85,h,boxstyle="round,pad=.05",fc="#fffde7",ec="#b8860b",lw=1.2))
            ax.text(x+.35,y,et,ha="center",va="center",fontsize=12,weight="bold",color="#8a4b00"); ax.text(x+.75,y,textwrap.fill(t,w),va="center",fontsize=fs,linespacing=1.15)
        ax.set_xlim(-.15,sutun*5.2-.1); ax.set_ylim(-(sat-1)*(h+.35)-h/2-.1,h/2+.1); ax.axis("off")
    return (f,gen or (5.8,.62*sat*(h+.35)/1.1+.1))
def agac(ifade,cik="12345678",dal=("D","Y")):
    """3 ifade (4 çıkış) ya da 7 ifade (8 çıkış)"""
    def f(ax):
        n=2 if len(ifade)==3 else 3; ax.axis("off"); H=2**n; ax.set_ylim(.3,H+.7); ax.set_xlim(-.1,n*4+.9); k=0
        for lv in range(n):
            m=2**lv
            for j in range(m):
                y=H+.5-(j+.5)*H/m; x=1.7+lv*4 ; _kutu(ax,x,y,ifade[k],w=20 if n==2 else 17,fs=9.5 if n==2 else 9); k+=1
                for t in (0,1):
                    yy=H+.5-(2*j+t+.5)*H/(2*m); son=lv==n-1; tx=(n*4+.25) if son else x+4-1.62
                    _ok(ax,(x+1.6,y),(tx,yy)); ax.text((x+1.6+tx)/2-.18,(y+yy)/2+(.27 if t==0 else -.27),dal[t],fontsize=10,weight="bold",ha="center",va="center")
                    if son: ax.text(tx+.32,yy,cik[2*j+t],ha="center",va="center",fontsize=11,weight="bold",bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
    return (f,(6.0,2.9 if len(ifade)==3 else 4.6))
def venn(sol,sag,a,o_,b,gen=(5.8,3.1)):
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,5.3); ax.axis("off")
        for x,c in ((3.5,"#cfe2f3"),(6.5,"#fce5cd")): ax.add_patch(mp.Ellipse((x,2.35),6.4,4.5,fc=c,ec="#444",alpha=.55,lw=1.4))
        ax.text(2.4,4.9,sol,ha="center",fontsize=10.5,weight="bold"); ax.text(7.6,4.9,sag,ha="center",fontsize=10.5,weight="bold")
        for x,l,w in ((1.95,a,15),(5,o_,14),(8.05,b,15)):
            for i,t in enumerate(l): ax.text(x,3.45-i*(2.3/max(1,len(l)-1)) if len(l)>1 else 2.35,textwrap.fill(t,w),ha="center",va="center",fontsize=9.3,linespacing=1.1)
    return (f,gen)
def cizelge(sat,xl,xt,gen=(5.8,2.6),xe=None):
    """zaman çizelgesi: [(ad,[(bas,son,etiket)])]"""
    def f(ax):
        g=["#cfe2f3","#ffe2b8","#d5e8d4","#eadcf4"]; h=["","//","..","xx"]
        for i,(ad,p) in enumerate(sat):
            for j,(a,b,e) in enumerate(p):
                ax.barh(i,b-a,left=a,height=.56,color=g[j%4],ec="#333"); ax.text((a+b)/2,i,e,ha="center",va="center",fontsize=9)
        ax.set_yticks(range(len(sat)),[s[0] for s in sat],fontsize=9.5); ax.invert_yaxis(); ax.set_xticks(xt,xe or xt,fontsize=9); ax.set_xlabel(xl); ax.grid(axis="x",alpha=.35); ax.set_axisbelow(True)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
def kap(ax,x,y,n,c,r=1.0,sutun=5,zemin="#eaf4fb"):
    """Üstten petri kabı: n tohum, c tanesi çimlenmiş (kök çıkıntılı)"""
    ax.add_patch(Circle((x,y),r,fc=zemin,ec="#444",lw=1.5)); sat=(n-1)//sutun+1
    for i in range(n):
        a=x+(i%sutun-(sutun-1)/2)*r*.33; b=y-(i//sutun-(sat-1)/2)*r*.42
        ax.add_patch(mp.Ellipse((a,b),r*.2,r*.14,fc="#b07d48",ec="#4a3015",lw=.7))
        if i<c: ax.plot([a+r*.08,a+r*.14,a+r*.10],[b+r*.05,b+r*.14,b+r*.24],c="#2e7d32",lw=2)
def kaplar(liste,gen=(5.8,2.2),sutun=None,acik=True,zemin=None):
    """liste: [(üst etiket, alt etiket, n, c)]"""
    s=sutun or len(liste); sat=(len(liste)-1)//s+1
    def f(ax):
        ax.set_xlim(-1.35,(s-1)*2.7+1.35); ax.set_ylim(-(sat-1)*3.4-1.95-(.3 if acik else 0),1.55); ax.set_aspect("equal"); ax.axis("off")
        for i,(u,a,n,c) in enumerate(liste):
            x=(i%s)*2.7; y=-(i//s)*3.4; kap(ax,x,y,n,c,zemin=(zemin[i] if zemin else "#eaf4fb")); ax.text(x,y+1.2,u,ha="center",va="center",fontsize=11,weight="bold"); ax.text(x,y-1.12,a,ha="center",va="top",fontsize=9.3,linespacing=1.15)
    return (f,gen)
CIZ["P01"]=cizg([0,1,2,3,4,5,6],{"Kök":[0,0,4,12,23,35,48],"Gövde":[0,0,0,0,6,18,33]},"Gün","Uzunluk (mm)")
q("veri yorumlama","grafikli","kolay","KG3",
"Nemli pamuğa konan bir börülce tohumundan çıkan yapıların uzunluğu altı gün boyunca cetvelle ölçülüyor.\n\n**Ölçümlere göre çimlenme sırasında ne olmuştur?**",
["Önce kök, sonra gövde çıkmıştır.","Önce gövde, sonra kök çıkmıştır.","Kök ve gövde aynı gün çıkmıştır.","Kök altıncı güne kadar çıkmamıştır."],
["İki çizgiyi karıştırır; gövde 3. günde hâlâ 0 mm'dir.","Yalnız başlangıçtaki sıfırlara bakar; kökün 2. günde ölçüldüğünü görmez.","Kökün 6. gündeki uzunluğunu çıkış günü sanır."],
"Kök çizgisi 2. günde 4 mm olmuştur, gövde ise 3. güne kadar 0'dır ve 4. günde 6 mm ölçülmüştür. Demek ki tohumdan ilk kök çıkmıştır. Kökün önce çıkması, genç bitkinin su almasını kolaylaştırır.","P01","kök ve gövdenin günlere göre uzunluğu")

CIZ["P02"]=kaplar([("K","0 mL su",10,0),("L","5 mL su",10,5),("M","10 mL su",10,9),("N","60 mL su\n(tohumlar suyun altında)",10,1)],gen=(6.0,2.1))
q("veri yorumlama","görselli","orta","KG3",
"Bir grup, dört kaba onar buğday tohumu koyup farklı miktarda su ekliyor. Kaplar aynı dolapta tutuluyor. Beşinci günde kök çıkaran tohumlar yeşil çıkıntıyla çiziliyor.\n\n**Çizimlerden hangi sonuca varılır?**",
["Su gereklidir ama tohumu tamamen örten su çimlenmeyi azaltır.","Su miktarı arttıkça çimlenen tohum sayısı hep artar.","Su miktarı azaldıkça çimlenen tohum sayısı hep artar.","Su miktarının çimlenen tohum sayısına etkisi yoktur."],
["İlk üç kaptaki artışı sürdürür; N'de yalnız bir tohum çimlenmiştir.","M'den N'ye geçişe bakmaz ya da kuru kaptaki 0 değerini atlar.","Kaplardaki sayılar 0, 5, 9 ve 1'dir; birbirinden çok farklıdır."],
"Kuru kapta hiç, 5 mL'de beş, 10 mL'de dokuz tohum çimlenmiştir; çimlenme için su gerekir. 60 mL'de tohumlar suyun altında kalmış ve yalnız biri çimlenmiştir. Suyun altındaki tohum yeterli oksijen alamaz. Bu yüzden suyun azı da çoğu da çimlenmeyi azaltır.","P02","kaplardaki su miktarı ve çimlenen tohum sayısı")

GEM["P03"]=("""One large textbook illustration of a kidney bean seed opened into its two halves, lying side by side, inner faces visible. The left half shows a tiny pale embryo plant with a small root tip and two folded tiny leaves near the notch; both halves are otherwise smooth, thick and creamy (cotyledons). A thin brown seed coat is peeled back at the edge. Three solid dark geometric markers with thin leader lines: a star at the tiny embryo, a triangle at the thick creamy half, a circle at the thin brown coat. No text.""",[])
q("model-benzetme","görselli","kolay","KG12",
"Bir öğrenci suda bekletilmiş barbunyayı ikiye ayırıyor ve tohumu yola çıkan bir gezgine benzetiyor: \"Gezgin, içindeki yiyeceklerle ilk günlerini geçirir.\"\n\n**Benzetmedeki \"yiyecek\", tohumun hangi bölümüdür?**",
["Üçgenle gösterilen bölüm","Yıldızla gösterilen bölüm","Daireyle gösterilen bölüm","Yıldız ve daireyle gösterilen bölümler"],
["Yeni bitkiyi oluşturacak küçük taslağı besin deposu sanır; o, gezginin kendisidir.","İnce kabuğu besin sayar; kabuk tohumu dış etkilerden korur.","Taslak ile kabuğu birlikte depo sanır; kalın, etli bölümü gözden kaçırır."],
"Üçgen, tohumun kalın ve etli bölümünü gösterir; burada besin depolanır. Genç bitki yaprakları çalışıncaya kadar bu besini kullanır. Yıldız, bitki taslağını (embriyoyu), daire ise tohum kabuğunu gösterir. Bu yüzden çimlenme sırasında topraktaki gübre zorunlu değildir.","P03","işaretlerin tohumun hangi bölümünü gösterdiği")

CIZ["P04"]=tbl(["Kap","Tohum","Pamuk","Sıcaklık","Işık"],[["1","20 mısır","Nemli","22 °C","Karanlık"],["2","20 mısır","Kuru","22 °C","Karanlık"],["3","20 mısır","Nemli","6 °C","Karanlık"],["4","20 mısır","Nemli","6 °C","Aydınlık"],["5","20 nohut","Nemli","6 °C","Karanlık"]],gw=[7,12,10,11,11])
q("deney tasarımı","tablolu","kolay","KG11",
"Çimlenme laboratuvarına beş kap hazırlanmıştır. Bir öğrenci bunlardan yalnız ikisini seçip \"Sıcaklık mısırın çimlenmesini etkiler mi?\" sorusunu yanıtlayacaktır.\n\n**Öğrenci hangi kapları seçmelidir?**",
["1 ve 3","1 ve 2","1 ve 4","3 ve 5"],
["Bu kaplarda sıcaklık aynıdır; değişen pamuğun nemidir.","Sıcaklıkla birlikte ışık da değişmiştir; etki ayrılamaz.","Sıcaklık ikisinde de 6 °C'dir; değişen tohumun türüdür."],
"Yalnız sıcaklığın farklı olduğu iki kap gerekir. 1 ve 3'te tohum türü, tohum sayısı, nem ve ışık aynıdır; sıcaklıklar 22 °C ve 6 °C'dir. Sonuçlar farklı çıkarsa bu fark sıcaklığa bağlanabilir.","P04","kapların tohum, nem, sıcaklık ve ışık koşulları")

q("hipotez kurma","bağlam","kolay","KG8",
"Bir sınıf \"tohum\" üzerine dört cümle yazıyor. Öğretmen, deneyle sınanabilen ve iki değişkeni ilişkilendiren cümleyi hipotez olarak seçecektir.\n\n**Öğretmen hangi cümleyi seçmelidir?**",
["Su sıcaklığı arttıkça mercimek daha kısa sürede çimlenir.","Mercimek, tohumların en güzel görünenidir.","Mercimek neden çimlenmeye karar verir?","Mercimek bir tohumdur ve yenebilir."],
["Güzellik kişiden kişiye değişir; ölçülüp sınanamaz.","Bu bir sorudur, üstelik tohumun karar verdiğini varsayar.","Bilinen bir bilgiyi söyler; iki değişken arasında ilişki kurmaz."],
"Hipotez, sınanabilir bir önermedir ve değişkenler arasındaki ilişkiyi tahmin eder. \"Su sıcaklığı\" değiştirilebilir, \"çimlenme süresi\" ölçülebilir. Öteki cümleler kişisel görüş, soru ya da tanımdır.")

CIZ["P06"]=tbl(["Grup","Değiştirdiği","Ölçtüğü","Aynı tuttuğu"],[["K","Suyun tuz oranı","Çimlenen tohum sayısı","Sıcaklık, su miktarı, tohum türü"],["L","Tohum türü ve sıcaklık","Çimlenme süresi","Su miktarı"],["M","Çimlenen tohum sayısı","Sıcaklık","Su miktarı, tohum türü"],["N","Işık süresi","Pamuğun rengi","Sıcaklık, su miktarı, tohum türü"]],gw=[6,15,15,19])
q("değişken belirleme","tablolu","orta","KG8",
"Bilim şenliğine katılan dört grup, çimlenme deneylerinin planını veriyor. Jüri yalnız değişkenleri doğru belirleyen grubu yarışmaya alacaktır.\n\n**Jüri hangi grubu seçmelidir?**",
["K","L","M","N"],
["İki koşulu birden değiştirir; sonucun nedeni anlaşılamaz.","Sonucu değiştirilen, sıcaklığı ölçülen değişken yazar; neden ile sonuç terstir.","Pamuğun rengi çimlenmeyi göstermez; uygun bir ölçüm değildir."],
"İyi bir planda tek koşul değiştirilir, çimlenmeyi gösteren bir sonuç ölçülür, ötekiler aynı tutulur. K grubu yalnız tuz oranını değiştirir, çimlenen tohumları sayar ve öteki koşulları sabit tutar. L iki koşul değiştirir, M neden ile sonucu karıştırır, N ilgisiz bir şey ölçer.","P06","grupların değişken planları")

CIZ["P07"]=cizg([0,2,4,6,8,10],{"15 °C":[0,0,10,40,70,88],"25 °C":[0,30,75,90,90,90],"35 °C":[0,45,60,62,62,62]},"Gün","Çimlenen tohum (%)",ym=100)
q("karşılaştırma","grafikli","zor","KG1",
"Tohum firması, kavun tohumlarını üç sıcaklıkta deniyor. Raporda iki şey aranıyor: ilk iki günde en hızlı başlangıcın ve onuncu günde en çok çimlenmenin hangi sıcaklıkta olduğu.\n\n**Rapora sırasıyla hangi sıcaklıklar yazılmalıdır?**",
["35 °C ve 25 °C","25 °C ve 25 °C","35 °C ve 15 °C","25 °C ve 15 °C"],
["4. gündeki en yüksek değeri başlangıç sanır; 2. günde %45 ile 35 °C öndedir.","15 °C'nin sonda yükseldiğine bakar; 88, 90'dan küçüktür.","İki okumayı da yanlış yapar; 2. gün ve 10. gün değerleri karışmıştır."],
"İkinci günde değerler 15 °C'de %0, 25 °C'de %30, 35 °C'de %45'tir; en hızlı başlangıç 35 °C'dedir. Onuncu günde ise %88, %90 ve %62 vardır; en çok çimlenme 25 °C'dedir. Yüksek sıcaklık başlangıcı hızlandırmış ama toplam çimlenmeyi azaltmıştır.","P07","üç sıcaklıkta günlere göre çimlenme yüzdesi")

GEM["P08"]=("""One kitchen scene in side view with three identical small clear jars, each containing the same number of chickpeas on wet cotton and an identical lid. First jar stands inside an open refrigerator on a shelf (cold blue light). Second jar stands on a kitchen shelf in the middle. Third jar stands on a warm radiator with little heat waves. Everything else about the jars is identical. No sprouts visible, no thermometer, no text.""",[])
q("hipotez kurma","görselli","kolay","KG6",
"Annesi, Poyraz'ın üç kavanozu mutfağın farklı yerlerine koyduğunu görüp ne araştırdığını soruyor. Kavanozlardaki nohut sayısı ve su aynıdır.\n\n**Poyraz'ın hipotezi hangisi olabilir?**",
["Ortamın sıcaklığı nohudun çimlenme süresini etkiler.","Kavanozdaki su miktarı nohudun çimlenme süresini etkiler.","Kavanozdaki nohut sayısı çimlenme süresini etkiler.","Kavanozun büyüklüğü nohudun çimlenme süresini etkiler."],
["Su miktarının eşit olduğu bilgisini kullanmaz.","Nohut sayısı üç kavanozda da eşittir; değiştirilmemiştir.","Resimde üç kavanozun da aynı boyda olduğunu görmez."],
"Kavanozlar buzdolabında, rafta ve sıcak radyatörün üstündedir. Kavanoz, nohut ve su aynı olduğuna göre bilerek değiştirilen koşul ortamın sıcaklığıdır. Hipotez, değiştirilen koşulla çimlenme arasında ilişki kurar.","P08","kavanozların konduğu yerler")

CIZ["P09"]=defter("Işık ve çimlenme",["1. adım: Hipotezim: Işık, turp tohumunun çimlenmesini etkiler.","2. adım: İki kaba yirmişer turp tohumu ve 8'er mL su koydum.","3. adım: Birini masanın üstüne, ötekini kapalı kutuya koydum.","4. adım: İkinci gün kuruyan masadaki kaba 8 mL su daha ekledim.","5. adım: Beşinci gün çimlenenleri saydım."])
q("hata bulma","görselli","orta","KG4",
"Bir öğrenci deney günlüğünü bilim danışmanına gönderiyor. Danışman, günlükte sabit tutulması gereken bir değişkenin bozulduğu adımı işaretleyecektir.\n\n**Danışman hangi adımı işaretlemelidir?**",
["4. adım","1. adım","2. adım","3. adım"],
["Hipotez sınanabilir ve iki değişken içerir; burada kusur yoktur.","Tohum ve su miktarı bu adımda eşit tutulmuştur.","Araştırılan değişken ışıktır; ışığın farklı olması istenen durumdur."],
"Işığın etkisi araştırılırken su miktarı aynı kalmalıdır. 4. adımda yalnız masadaki kaba 8 mL su eklenmiş, kaplardaki toplam su farklı olmuştur. Sonuçtaki fark ışıktan mı sudan mı kaynaklanıyor bilinemez. İki kabın da ağzı aynı biçimde örtülerek kuruma önlenebilirdi.","P09","deney günlüğünün adımları")

q("öncüllü çıkarım","öncüllü","kolay","KG3",
"Pencere önündeki kapta 30 nohuttan 27'si, kapalı kutudaki kapta 30 nohuttan 28'i çimleniyor. Su ve sıcaklık iki kapta eşittir.\n\n**Bu sonuçlarla ilgili**\nI. Nohudun çimlenmesi için ışık zorunlu değildir.\nII. Karanlık, nohudun çimlenmesini engellemiştir.\nIII. Değiştirilen koşul ışıktır.\n\n**yorumlarından hangileri doğrudur?**",
["I ve III","Yalnız III","I ve II","II ve III"],
["Kapalı kutuda 28 tohumun çimlendiği sonucundan yararlanmaz.","27 ve 28'in neredeyse eşit olduğunu, karanlıkta da çimlenme olduğunu görmez.","Bitkinin büyümesi için ışık gerektiğini çimlenmeye taşır."],
"Kapalı kutuda 30 nohuttan 28'i çimlenmiştir; ışık olmadan da çimlenme gerçekleşir, I doğrudur ve II yanlıştır. Kapların su ve sıcaklığı eşit, ışığı farklıdır; III doğrudur. Işık çoğu tohumun çimlenmesi için gerekmez, yaprakları açılan bitkinin büyümesi için gerekir.")

CIZ["P11"]=tbl(["Ay","Toprak sıcaklığı","Beklenen yağış"],[["Mart","8 °C","60 mm"],["Nisan","13 °C","55 mm"],["Mayıs","18 °C","40 mm"],["Haziran","24 °C","5 mm"]],gw=[10,16,16])
q("karar verme","tablolu","orta","KG15",
"Pamuk tohumu, toprak en az 16 °C olunca çimlenir. Sulama olanağı bulunmayan bir çiftçi, tohumu ektiği ayda en az 30 mm yağış da bekliyor. Elinde uzun yılların ortalamaları vardır.\n\n**Çiftçi pamuğu hangi ayda ekmelidir?**",
["Mayıs","Mart","Nisan","Haziran"],
["Yalnız en yağışlı ayı seçer; toprak 8 °C'dir, tohum çimlenemez.","Yağış yeterlidir ama 13 °C, gereken 16 °C'den düşüktür.","En sıcak toprağı seçer; 5 mm yağışla tohum susuz kalır."],
"Sıcaklık koşulunu mayıs (18 °C) ve haziran (24 °C) sağlar. Haziranda yalnız 5 mm yağış beklenir ve sulama yoktur. Mayısta 40 mm yağış vardır; iki koşul birlikte sağlanır. Çimlenme için su ve uygun sıcaklık aynı zamanda bulunmalıdır.","P11","ayların toprak sıcaklığı ve yağış miktarı")

GEM["P12"]=("""One wide side view cutaway of a gently sloping field a week after heavy rain. Upper left part of the slope: moist brown crumbly soil with small visible air spaces, and a row of wheat seeds that have sprouted into short green shoots. Lower right part: a pool of standing water covering the soil, soil dark and completely soaked with no air spaces, wheat seeds lying in it swollen but not sprouted, some rotting. Same sunshine over both parts. No text.""",[])
q("neden-sonuç","görselli","orta","KG17",
"Şiddetli yağıştan bir hafta sonra tarlasını kazıp bakan bir çiftçi, tohumların bir bölümünün çimlenmediğini görüyor. Tarlanın her yerinde sıcaklık aynıdır.\n\n**Çimlenmeyen tohumlar için doğru neden-sonuç zinciri hangisidir?**",
["Toprağın boşluklarına su dolar, tohum yeterli oksijen alamaz, çimlenme durur.","Toprağın boşluklarına hava dolar, tohum su alamaz, çimlenme durur.","Toprak suyla soğur, tohumdaki besin artar, çimlenme durur.","Toprağa ışık ulaşamaz, tohum besin üretemez, çimlenme durur."],
["Tohumların bulunduğu yerde su birikmiştir; su eksikliği yoktur.","Sıcaklığın aynı olduğu verilmiştir; ayrıca su tohumun besinini artırmaz.","Yamaçtaki tohumlar da toprağın altında, ışıksız yerde çimlenmiştir."],
"Aşağıdaki bölümde toprağın boşlukları suyla dolmuş, hava kalmamıştır. Tohum çimlenirken oksijene gereksinim duyar; oksijen alamayınca çimlenemez ve çürümeye başlar. Yukarıda nem de hava da vardır, tohumlar çimlenmiştir.","P12","tarlanın iki bölümündeki toprak, su ve tohumların durumu")

CIZ["P13"]=mini([("K",[0,10,20,30,40,50],[0,20,70,90,40,0]),("L",[0,10,20,30,40,50],[0,20,40,60,80,100]),("M",[0,10,20,30,40,50],[90,70,50,30,10,0]),("N",[0,10,20,30,40,50],[50,50,50,50,50,50])],"Sıcaklık (°C)","Çimlenme (%)",ym=100)
q("temsil dönüştürme","grafikli","zor","KG7",
"Bir tarım uzmanı şu önermeyi yazıyor: \"Karpuz tohumunun çimlenmesi sıcaklıkla belli bir değere kadar artar; bu değer aşılınca azalır ve çok sıcakta durur.\"\n\n**Deney sonuçları önermeyi doğrularsa çizilecek grafik hangisidir?**",
["K","L","M","N"],
["Çimlenmenin sürekli arttığını gösterir; önermedeki azalmayı içermez.","Soğukta en çok çimlenme gösterir; önermedeki artış bölümü yoktur.","Sıcaklığın etkisinin olmadığını gösterir; çimlenme hep %50'dir."],
"Önermede üç bölüm vardır: artış, azalma ve durma. K grafiğinde çimlenme 30 °C'ye kadar %90'a çıkar, 40 °C'de %40'a iner, 50 °C'de sıfır olur. L yalnız artar, M yalnız azalır, N ise hiç değişmez.","P13","sıcaklığa göre çimlenmenin dört grafikteki değişimi")

CIZ["P14"]=tbl(["Tohum","Aydınlıkta çimlenen","Karanlıkta çimlenen"],[["Fasulye","100'de 94","100'de 95"],["Bir marul çeşidi","100'de 91","100'de 12"],["Çörek otu","100'de 21","100'de 88"],["Mısır","100'de 96","100'de 96"]],gw=[16,18,18])
q("genellemeyi sınama","tablolu","zor","KG10",
"Bir ders videosunda \"Hiçbir tohumun çimlenmek için ışığa gereksinimi yoktur.\" deniyor. İzleyicilerden biri, sıcaklığı ve suyu eşit tutulan bir araştırmanın sonuçlarını paylaşıyor.\n\n**Hangi tohum videodaki sözü çürütür?**",
["Marul çeşidi","Fasulye","Çörek otu","Mısır"],
["Işıkta da karanlıkta da neredeyse aynı çimlenmiştir; sözle uyumludur.","Karanlıkta daha çok çimlenmiştir; ışığa gereksinim duyduğunu göstermez.","İki ortamda da 100'de 96'dır; ışığın etkisi yoktur."],
"Sözü çürütmek için ışık olmadan çok az çimlenen bir tohum bulmak yeterlidir. Marul çeşidi aydınlıkta 100'de 91, karanlıkta 100'de 12 çimlenmiştir. Çörek otunda ışık çimlenmeyi azaltmıştır. Işığın etkisi tohumun türüne göre değişebilir; çoğu tohum için ışık gerekmez.","P14","tohumların aydınlık ve karanlıkta çimlenme sayıları")

GEM["P15"]=("""Cutaway view of a seed vault built into an icy, snowy mountain: a concrete entrance, a long tunnel, and a cold storage room with shelves of tightly sealed foil packets and boxes; frost on the walls; a small open packet in the foreground shows dry hard seeds with no sprouts. Room is dark except one lamp. A dehumidifier-like machine removes moisture. No plants anywhere, no text.""",[])
q("çıkarım yapma","görselli","kolay","KG17",
"Dünyanın her yerinden gelen tohumlar, buzlu bir dağın içindeki depoda onlarca yıl çimlenmeden ve canlılığını yitirmeden saklanıyor.\n\n**Depodaki hangi koşullar tohumların çimlenmesini önler?**",
["Soğuk ve kuru ortam","Karanlık ve sessiz ortam","Soğuk ve nemli ortam","Kapalı ve sıcak ortam"],
["Karanlık çoğu tohumun çimlenmesini engellemez; sesin de etkisi yoktur.","Nem tohumun su almasına yol açar; paketler kuru ve kapalıdır.","Depo buzlu dağın içindedir; duvarlarda kırağı görülür."],
"Çimlenme için su ve uygun sıcaklık gerekir. Depoda duvarlar kırağılıdır, yani sıcaklık çok düşüktür; tohumlar kuru ve sıkıca kapalı paketlerdedir. İki koşul da bulunmadığı için tohumlar çimlenmez. Karanlık tek başına çimlenmeyi durdurmazdı.","P15","deponun sıcaklığı ve tohum paketlerinin durumu")

def _v(ax):
    ax.set_xlim(0,10); ax.set_ylim(0,6.2); ax.axis("off")
    ax.plot([2.75,5,7.25],[6.0,.9,6.0],c="#33658a",lw=2.5)
    _kutu(ax,5,4.75,"Araştırma sorusu: Su miktarı arpanın çimlenmesini etkiler mi?",w=16,fc="#fff2cc")
    _kutu(ax,1.4,4.0,"Hipotez: 1. kutu",w=18); _kutu(ax,1.55,2.1,"Bilinen: Tohum su alınca şişer ve kabuğu çatlar.",w=17)
    _kutu(ax,8.55,4.0,"Kayıt: 4 mL'de 5, 8 mL'de 14, 12 mL'de 19 tohum çimlendi.",w=15); _kutu(ax,8.4,2.0,"Sonuç: 2. kutu",w=17)
    _kutu(ax,5,.55,"Deney: Üç kapta 20'şer arpa, 4 - 8 - 12 mL su, 20 °C",w=36,fc="#e8f5e9")
CIZ["P16"]=(_v,(5.9,3.7))
q("deney tasarımı","görselli","orta","KG12",
"Bir grup, arpa deneyini V diyagramıyla özetliyor. İki kutuya henüz yazı yazmamıştır. Birinci kutuya deneyden önceki tahminini, ikinciye verilerin gösterdiğini yazacaktır.\n\n**Kutulara hangi cümleler yazılmalıdır?**",
["1: Su arttıkça çimlenme artar. 2: 4-12 mL arasında su arttıkça çimlenme artmıştır.","1: 12 mL'de 19 arpa çimlendi. 2: Su arttıkça çimlenme artabilir.","1: Su arttıkça çimlenme artar. 2: Sıcaklık arttıkça çimlenme artmıştır.","1: Arpa 20 °C'de çimlenir. 2: 4-12 mL arasında su arttıkça çimlenme azalmıştır."],
["Deneyin verisini hipotez, tahmini ise sonuç kutusuna yazar.","Sıcaklık bütün kaplarda 20 °C'dir; hakkında sonuç yazılamaz.","Hipotezde su yoktur; ayrıca çimlenen sayısı 5'ten 19'a artmıştır."],
"Hipotez, sorudaki su miktarı ile çimlenmeyi ilişkilendiren bir tahmindir. Sonuç ise yalnız kayıtlara dayanır: 4, 8 ve 12 mL'de 5, 14 ve 19 arpa çimlenmiştir. Sıcaklık değiştirilmediği için onunla ilgili sonuç yazılamaz.","P16","diyagramdaki soru, deney ve kayıtlar")

def _sac(ax):
    x=[2,4,5,30,35,180,220,450,520]; y=[3,9,5,4,8,3,10,4,7]
    ax.plot(x,y,"o",color=R[0],mec="k",ms=9); ax.set_xlabel("Bir tohumun kütlesi (mg)"); ax.set_ylabel("Çimlenme süresi (gün)"); ax.set_ylim(0,12); ax.set_xlim(-20,560); ax.set_yticks(range(0,13,2)); ax.grid(alpha=.35); ax.spines[["top","right"]].set_visible(False)
CIZ["P17"]=(_sac,(5.3,3.0))
q("hipotez sınama","grafikli","zor","KG18",
"Efsun, \"Büyük tohumlar küçük tohumlardan daha geç çimlenir.\" hipotezini kuruyor. Dokuz tür tohumu aynı sıcaklık ve nemde bekletip her türü grafikte bir noktayla gösteriyor.\n\n**Grafikteki noktalar hipotez için ne söyler?**",
["Desteklemez; hem hafif hem ağır tohumlarda kısa ve uzun süreler vardır.","Destekler; en ağır tohumun süresi en hafif tohumunkinden uzundur.","Desteklemez; tohumlar ağırlaştıkça süre düzenli olarak kısalmıştır.","Destekler; tohumlar ağırlaştıkça süre düzenli olarak uzamıştır."],
["Yalnız iki noktaya bakar; dokuz türün tamamını değerlendirmez.","Noktalarda düzenli bir azalma yoktur; 220 mg'lık tohum 10 günde çimlenmiştir.","Noktalar düzenli yükselmez; 450 mg'lık tohum 4 günde çimlenmiştir."],
"Hipotez doğru olsaydı noktalar soldan sağa yükselirdi. Oysa 4 mg'lık tohum 9 günde, 450 mg'lık tohum 4 günde çimlenmiştir. Hafif ve ağır tohumların ikisinde de kısa ve uzun süreler vardır. Veriler kütle ile süre arasında bir ilişki göstermemektedir.","P17","tohum kütlesi ile çimlenme süresini gösteren noktalar")

q("bilgi yeterliliği","uzun şıklı","orta","KG9",
"Bir öğrenci sıcaklığın çimlenmeye etkisini araştırmak için sıcak ve serin odaya birer kabak çekirdeği koyuyor. Yalnız serindeki çimleniyor. Bu sonuca bakıp \"Serin oda daha uygundur.\" diyor.\n\n**Bu sonuca güvenilememesinin en önemli nedeni hangisidir?**",
["Tek çekirdek zaten çimlenmeyecek bir çekirdek olabilir; her odaya çok sayıda çekirdek konmalıdır.","Kabak çekirdeği oda sıcaklığında çimlenemez; deneyde başka bir tohum kullanılmalıdır.","Odaların sıcaklığı farklıdır; iki çekirdek de aynı sıcaklıkta tutulmalıdır.","Serin odadaki çekirdek çimlenmiştir; deneyde yalnız çimlenmeyen çekirdeğe bakılmalıdır."],
["Tohumun türü sorun değildir; kabak çekirdeği uygun sıcaklıkta çimlenir.","Sıcaklık araştırılan değişkendir; aynı tutulursa etkisi görülemez.","Sonuç, iki odanın birlikte karşılaştırılmasıyla bulunur."],
"Bir tohum bozuk, yaşlı ya da zedelenmiş olabilir. Her odada tek çekirdek olduğu için çimlenmeme, sıcaklıktan değil o çekirdekten kaynaklanabilir. Her odaya örneğin 20 çekirdek konup çimlenenler sayılırsa tek bir tohumun etkisi azalır ve sonuç daha güvenilir olur.")

CIZ["P19"]=cub(["1 yıl","3 yıl","5 yıl","8 yıl","12 yıl"],{"Soğan":[85,42,8,0,0],"Domates":[92,88,80,61,30]},"Çimlenme (%)","Tohumun saklandığı süre",gen=(5.6,3.1))
q("karar verme","grafikli","orta","KG8",
"Köydeki tohum takas günü için elindeki eski paketleri ayıran bir teyze, 100 tohumdan en az 60'ı çimlenebilen paketleri verecektir. Tohumlar aynı kuru dolapta saklanmıştır.\n\n**Teyze hangi paketleri verebilir?**",
["1 yıllık soğan ve 8 yıllık domates","3 yıllık soğan ve 5 yıllık domates","1 yıllık soğan ve 12 yıllık domates","5 yıllık soğan ve 3 yıllık domates"],
["3 yıllık soğanın %42'si çimlenir; bu paket koşulu sağlamaz.","12 yıllık domatesin %30'u çimlenir; sınırın altındadır.","5 yıllık soğanın yalnız %8'i çimlenir; domatesle karıştırılmıştır."],
"En az %60 koşulu aranır. Soğanda yalnız 1 yıllık tohum (%85) uygundur. Domateste 8 yıllık tohum bile %61 ile sınırın üstündedir. Tohumun yaşı ve türü çimlenmeyi etkiler; bazı türler canlılığını daha uzun süre korur.","P19","iki türün saklama süresine göre çimlenme yüzdesi")

q("doğru-yanlış dizisi","bağlam","kolay","KG2",
"Bir öğrenci, çimlenmeyi çocuk dergisi için kısa cümlelerle anlatıyor. Yayımlamadan önce cümlelerini kontrol ettiriyor.\n(…) Tohum çimlenmek için su alır.\n(…) Bütün tohumlar aynı sıcaklıkta en iyi çimlenir.\n(…) Tohum nemli pamukta da çimlenebilir.\n\n**Cümlelerin doğruluğu sırasıyla nasıl işaretlenmelidir?**",
["D – Y – D","D – D – D","D – Y – Y","Y – D – Y"],
["Tohum türlerinin farklı sıcaklıklara uygun olduğunu bilmez.","Çimlenme için toprağın zorunlu olduğunu sanır.","Suyun gerekli olmadığını, sıcaklığın her türde aynı olduğunu düşünür."],
"Birinci cümle doğrudur; su tohumu şişirir ve çimlenmeyi başlatır. İkinci cümle yanlıştır; buğday serin, karpuz sıcak toprakta daha iyi çimlenir. Üçüncü cümle doğrudur; tohum ilk besinini kendi deposundan alır, toprak zorunlu değildir.")

CIZ["P21"]=agac(["Bağımsız değişken su miktarıdır.","Tohum sayısı iki kapta aynı olmalıdır.","Çimlenen tohum sayısı ölçülür."],"PRST")
q("dallanmış ağaç","görselli","orta","KG8",
"Bir öğrenci \"Sıcaklık roka tohumunun çimlenmesini etkiler.\" hipotezi için iki kaplı bir deney kuruyor. Ağaçtaki her ifade bu deney için doğruysa D, yanlışsa Y yolunu izliyor.\n\n**Kararların hepsi doğruysa öğrenci hangi harfe ulaşır?**",
["S","P","R","T"],
["Suyu değiştirilen koşul sanıp ilk adımda D yoluna gider.","İlk ifadeye D, tohum sayısının eşit olması gerektiğine Y der.","İlk adımı doğru geçer ama çimlenen tohumların sayılacağını kabul etmez."],
"Hipotezde değiştirilen koşul sıcaklıktır; su miktarı sabit tutulur, bu yüzden ilk ifade yanlıştır ve Y yoluna gidilir. Orada \"Çimlenen tohum sayısı ölçülür.\" ifadesi vardır; bu, deneyin bağımlı değişkenidir ve doğrudur. D yolu S harfine götürür.","P21","ağaçtaki ifadeler ve yolların götürdüğü harfler")

GEM["P22"]=("""Two equal panels in one row, each showing a round dish with the same number of lentil seeds on cotton, close-up side-angle view on a sunny table. Panel 1: dish covered with a clear glass lid with water droplets on the inside of the lid; cotton glistening and wet; most seeds have sprouted. Panel 2: identical dish with NO lid; cotton pale, dry and curled at edges; almost no seeds sprouted. No text.""",["Kapaklı kap","Kapaksız kap"])
q("neden-sonuç","görselli","orta","KG2",
"İkizler aynı gün, aynı sayıda mercimeği aynı miktarda suyla ıslatıp güneşli masaya koyuyor. Biri kabının ağzını cam kapakla örtüyor. Dört gün sonra kapların durumu farklıdır.\n\n**Deneyin başında aynı olup zamanla farklılaşan ve sonucu değiştiren koşul hangisidir?**",
["Pamuktaki su miktarı","Kaplardaki tohum sayısı","Tohumların türü","Kabın büyüklüğü"],
["Tohum sayısı baştan eşittir ve deney süresince değişmez.","İki kapta da mercimek vardır; tür kendiliğinden değişmez.","Kaplar aynı büyüklüktedir; bu koşul da sabit kalır."],
"Başta kaplara eşit su konmuştur. Kapaksız kapta su buharlaşmış, pamuk kurumuştur; kapaklı kapta kapağın içinde damlalar vardır ve pamuk ıslaktır. Tohumlar su bulamayınca çimlenememiştir. Su miktarını sabit tutmak için kapların ağzı aynı biçimde örtülmelidir.","P22","pamukların ve tohumların dört gün sonraki durumu")

CIZ["P23"]=tbl(["Durum","Tahmin","Gözlem (5. gün)"],[["Nemli pamuk, 21 °C","Çimlenir","Çimlendi"],["Nemli kum, 21 °C","Çimlenmez","Çimlendi"],["Nemli talaş, 21 °C","Çimlenmez","Çimlendi"],["Kuru toprak, 21 °C","Çimlenir","Çimlenmedi"]],gw=[18,13,15])
q("görüş değerlendirme","tablolu","kolay","KG3",
"Tahmin-Gözlem-Açıklama etkinliğinde Asmin önce tahminlerini yazıyor, sonra gözlemleriyle karşılaştırıyor. Açıklama bölümünde önceki düşüncesini düzeltmesi gerekiyor.\n\n**Asmin açıklama bölümüne ne yazmalıdır?**",
["Çimlenme için toprak şart değil, su şarttır.","Çimlenme için su şart değil, toprak şarttır.","Çimlenme için hem toprak hem ışık şarttır.","Çimlenme yalnız pamukta gerçekleşebilir."],
["Tahminini değiştirmez; kuru toprakta çimlenme gözlenmemiştir.","Kumda ve talaşta da çimlenme olmuştur; ışık hakkında veri yoktur.","Kum ve talaştaki çimlenmeleri dikkate almaz."],
"Asmin, tohumun toprakta çimleneceğini, kum ve talaşta çimlenmeyeceğini düşünmüştür. Gözlemde nemli olan üç ortamda da çimlenme olmuş, kuru toprakta olmamıştır. Ortak koşul nemdir. Bu yüzden toprağın değil suyun gerekli olduğunu yazmalıdır.","P23","tahminler ile gözlemlerin karşılaştırması")

CIZ["P24"]=cub(["0","6","12","18","24","36"],[8,6,4,4,5,9],"Çimlenme süresi (gün)","Ekimden önce suda bekletme (saat)")
q("karar verme","grafikli","kolay","KG13",
"Bamya eken bir üretici, tohumları ekmeden önce suda bekletiyor. Bekletme süresinin çimlenmeye etkisini denemiştir. En kısa sürede çimlenme istiyor ama tohumları suda gereğinden uzun tutmak istemiyor.\n\n**Üreticinin seçmesi gereken bekletme süresi kaç saattir?**",
["12","6","18","24"],
["Altı saat bekletmede çimlenme 6 gün sürer; daha kısası vardır.","On sekiz saat da 4 gün verir ama tohum gereğinden uzun suda kalır.","24 saatte süre yeniden uzayıp 5 gün olmuştur."],
"En kısa çimlenme süresi 4 gündür; bu değer 12 ve 18 saatte görülür. Üretici gereğinden uzun bekletmek istemediği için 12 saati seçer. Suda bekleyen tohum su alıp çimlenmeye hazırlanır; çok uzun bekletilince oksijen azaldığı için çimlenme gecikebilir.","P24","bekletme sürelerine göre çimlenme günleri")

q("olumsuz kök","bağlam","orta","KG2",
"Bir araştırmacı \"Suyun tuzluluğu şeker pancarının çimlenmesini etkiler.\" hipotezini sınayacaktır. Beş kap hazırlıyor ve her kaba yirmi beşer tohum koyuyor.\n\n**Hangisi bu deneyde kaptan kaba aynı tutulması gereken bir koşul <u>değildir</u>?**",
["Suya katılan tuz miktarı","Kapların bulunduğu odanın sıcaklığı","Kaplara konan suyun hacmi","Tohumların saklandığı süre"],
["Sıcaklık çimlenmeyi etkiler; farklı olursa tuzun etkisi anlaşılamaz.","Su miktarı da çimlenmeyi etkiler; bütün kaplarda eşit olmalıdır.","Eski ve yeni tohumlar farklı çimlenir; aynı yaşta tohum seçilmelidir."],
"Hipotezin bağımsız değişkeni suyun tuzluluğudur; araştırmacı bunu kaptan kaba bilerek değiştirir. Sıcaklık, su hacmi, tohumların yaşı ve türü çimlenmeyi etkileyebildiği için aynı tutulmalıdır. Ölçülen, çimlenen tohum sayısıdır.")
CIZ["P26"]=tbl(["Yer","Yer çekimi etkisi","Çimlenen","Köklerin yönü"],[["Dünya'daki kap","Var","50 tohumdan 46'sı","Hepsi aşağı"],["Uzay istasyonundaki kap","Hissedilmez","50 tohumdan 45'i","Her yöne"]],gw=[16,14,17,14])
q("deney yorumlama","tablolu","orta","KG2",
"Astronotlar, uzay istasyonunda roka tohumlarını çimlendiriyor. Dünya'daki ekip aynı kabı aynı sıcaklık, su ve ışıkta tutuyor. Sonuçlar bir okulla paylaşılıyor.\n\n**Tabloya göre yer çekiminin etkisi neyi değiştirmiş, neyi değiştirmemiştir?**",
["Köklerin yönünü değiştirmiş, çimlenen tohum sayısını pek değiştirmemiştir.","Çimlenen tohum sayısını değiştirmiş, köklerin yönünü değiştirmemiştir.","Hem çimlenen tohum sayısını hem köklerin yönünü çok değiştirmiştir.","Ne çimlenen tohum sayısını ne köklerin yönünü değiştirmiştir."],
["İki sütunu karıştırır; 46 ile 45 neredeyse aynıdır.","Bir tohumluk farkı büyük bir etki sayar.","Uzayda köklerin her yöne uzadığını okumaz."],
"Çimlenen tohumlar 46 ve 45'tir; bu küçük fark, yer çekiminin çimlenme için gerekli olmadığını düşündürür. Dünya'da köklerin hepsi aşağı, istasyonda her yöne uzamıştır. Yani yer çekimi çimlenmeyi değil, kökün uzama yönünü etkilemiştir.","P26","iki yerdeki çimlenen tohum sayısı ve kök yönleri")

GEM["P27"]=("""One wide side view cutaway of garden soil with four pea seeds of identical size planted at four clearly increasing depths from left to right (very shallow, moderate, deep, very deep). First seed almost at the surface: soil around it is dry and pale, seed not sprouted. Second seed at moderate depth: sprouted, green seedling above ground with leaves. Third seed deep: sprouted, thin pale shoot just reaching the surface. Fourth seed very deep: sprouted, a long pale shoot that has stopped far below the surface, seed shrivelled and empty. No text, no ruler.""",["K","L","M","N"])
q("neden-sonuç","görselli","zor","KG6",
"Bahçıvan, bezelyeleri farklı derinliklere ekiyor. Üç hafta sonra toprağı yandan kesip bakıyor. N tohumu çimlendiği hâlde toprağın üstüne çıkamamıştır.\n\n**N'nin toprağın üstüne çıkamamasını en iyi hangi açıklama karşılar?**",
["Tohumdaki besin, sürgün ışığa ulaşmadan bitmiştir.","Tohumdaki su, sürgün ışığa ulaşmadan donmuştur.","Tohum, yanında ışık olmadığı için hiç çimlenmemiştir.","Tohum, yüzeye yakın olduğu için su bulamamıştır."],
["Toprağın derininde donma olduğuna dair bir veri yoktur; sürgün oluşmuştur.","N'nin uzun, soluk bir sürgünü vardır; tohum çimlenmiştir.","Bu açıklama kuru toprakta kalan K tohumuna uyar; N en derindedir."],
"N'de uzun ve soluk bir sürgün vardır, tohum ise büzüşüp boşalmıştır. Çimlenen bitki, yaprakları ışık alana kadar tohumdaki depo besini kullanır. Tohum çok derine ekildiği için besin yüzeye varmadan bitmiştir. K'de ise sorun, yüzeydeki kuru topraktır.","P27","tohumların derinliği, sürgünü ve kalan besini")

CIZ["P28"]=cub(["Pamuk","Kum","Bahçe toprağı","Talaş"],[37,36,38,12],"Çimlenen tohum\n(40 tohumdan)","Tohumların konduğu ortam")
q("hipotez kurma","grafikli","orta","KG14",
"Tere tohumlarını dört ortama eken öğrenciler hepsine aynı sıcaklıkta 20'şer mL su veriyor. Talaş suyun çoğunu içine çekiyor ve yüzeyi kuru kalıyor. Öteki ortamların yüzeyi nemli kalıyor.\n\n**Sonuçları açıklayan ve yeni bir deneyle sınanabilecek hipotez hangisidir?**",
["Talaşa daha çok su verilirse çimlenen tohum sayısı artar.","Talaşa daha çok ışık verilirse çimlenen tohum sayısı artar.","Bahçe toprağı kullanılmazsa tohumlar çimlenemez.","Tere tohumu en çok talaşın rengini sevmez."],
["Gözlemde ışıkla ilgili bir ipucu yoktur; sorun yüzeyin kurumasıdır.","Pamukta 37, kumda 36 tohum çimlenmiştir; bu önerme veriyle çelişir.","Tohumun rengi sevmesi ölçülemez; bu cümle sınanamaz."],
"Üç nemli ortamda 36-38 tohum, yüzeyi kuru kalan talaşta 12 tohum çimlenmiştir. Fark, tohumun ulaşabildiği suyla açıklanabilir. \"Talaşa daha çok su verilirse çimlenme artar.\" önermesinde su miktarı değiştirilebilir, çimlenen tohum sayılabilir; bu yüzden sınanabilir.","P28","dört ortamda çimlenen tohum sayıları")

CIZ["P29"]=cizg([0,5,10,15,20],{"Arpa":[95,92,80,55,25],"Fasulye":[95,60,20,2,0]},"Bir litre sudaki tuz (g)","Çimlenme (%)",ym=100)
q("öncüllü çıkarım","öncüllü","zor","KG15",
"Deniz kıyısındaki bir tarlanın suyunda litrede yaklaşık 10 g tuz vardır. Ziraat öğrencileri iki tohumu farklı tuzluluktaki sularla, aynı sıcaklıkta çimlendirmiştir.\n\n**Grafikteki sonuçlar**\nI. Tuzun artması iki tohumun da çimlenmesini azaltır.\nII. Bu tarla için arpa, fasulyeden daha uygundur.\nIII. Fasulyenin çimlenmesi için tuz gereklidir.\n\n**yargılarından hangilerini destekler?**",
["I ve II","Yalnız I","II ve III","I, II ve III"],
["10 g'da arpanın %80, fasulyenin %20 çimlendiğini karşılaştırmaz.","Tuz arttıkça iki çizginin de düştüğünü görmez.","Tuzsuz suda fasulyenin %95 çimlendiğini dikkate almaz."],
"Tuz 0'dan 20 g'a çıkınca arpa %95'ten %25'e, fasulye %95'ten %0'a iner; I desteklenir. Tarladaki 10 g değerinde arpa %80, fasulye %20 çimlenir; II desteklenir. Fasulye en çok tuzsuz suda çimlenmiştir; III desteklenmez.","P29","tuz miktarına göre iki tohumun çimlenme yüzdesi")

q("varsayım","uzun şıklı","zor","KG5",
"Bir kampçı, kuru fasulyelerin yarısını haşlayıp yarısını çiğ bırakıyor. Soğuyan fasulyeler ile çiğ fasulyeleri aynı nemli bezde, 23 °C'de bir hafta bekletiyor.\n\n**Bir hafta sonunda ne görülmesi beklenir ve neden?**",
["Yalnız çiğ fasulyeler çimlenir; haşlanan tohumların canlılığı yüksek sıcaklıkta yok olmuştur.","Yalnız haşlanan fasulyeler çimlenir; bu tohumlar kaynarken daha çok su almıştır.","İki grup da çimlenir; bezde su ve uygun sıcaklık vardır.","İki grup da çimlenmez; bezde tohumların besin alacağı toprak yoktur."],
["Çok su almanın yeteceğini sanır; çimlenme için tohumun canlı olması da gerekir.","Koşullara bakar ama haşlamanın tohuma verdiği zararı hesaba katmaz.","Toprağı zorunlu sanır; tohum kendi besinini kullanarak çimlenir."],
"Bezde su, hava ve uygun sıcaklık vardır; canlı tohum çimlenir. Kaynar su, fasulyenin içindeki bitki taslağını öldürür. Bu yüzden haşlanan fasulyeler su alıp şişse de çimlenemez. Çimlenme için uygun koşulların yanında tohumun canlı olması gerekir.")

q("hipotez kurma","uzun şıklı","zor","KG18",
"Yangından sonra bir ormanda, yıllardır görülmeyen bir çalının fideleri çıkıyor. Bilim insanları bu çalının tohum kabuğunun çok sert ve su geçirmez olduğunu biliyor. Yanan yerin birkaç metre dışında ise fide yoktur.\n\n**Bu gözlemlere en uygun hipotez hangisidir?**",
["Yangının ısısı kabuğu çatlatıp tohumun su almasını sağladığı için çimlenme artar.","Yangının dumanı yağışı artırıp her yeri ıslattığı için çimlenme artar.","Yangının ışığı tohuma besin ürettirdiği için çimlenme artar.","Yangının külü yeni tohumlar oluşturduğu için çimlenme artar."],
["Yağış artsaydı yanan yerin dışında da fide çıkması beklenirdi.","Tohum çimlenirken ışıkla besin üretmez; deposundaki besini kullanır.","Kül tohum oluşturamaz; tohum çiçekli bitkinin üremesiyle oluşur."],
"Hipotez iki gözlemi de açıklamalıdır: kabuk su geçirmez ve fideler yalnız yanan yerde çıkmıştır. Isı kabuğu çatlatırsa su içeri girer ve çimlenme başlar. Bu önerme, ısıtılan ve ısıtılmayan tohumlar karşılaştırılarak sınanabilir.")

GEM["P32"]=("""One wide illustration of a small mountain valley in early spring, seen from the front. Left slope: brightly lit by the sun, no snow, brown soil with many tiny green seedlings just emerged. Right slope: in the shade of the mountain, still covered with patches of snow, soil visible in between with no seedlings at all. A farmer with a bag of seeds stands in the middle by a stream. Sun shown at upper right behind the mountain ridge so light falls on the left slope. No text.""",[])
q("karşılaştırma","görselli","kolay","KG17",
"Bir çiftçi, vadinin iki yamacına aynı gün aynı yulaf tohumunu ekiyor. İki yamacın toprağı ve nemi benzerdir. Bir süre sonra vadinin ortasında durup yamaçları karşılaştırıyor.\n\n**Yamaçlar arasındaki farkın en olası nedeni hangisidir?**",
["Güneş alan yamacın toprağının daha sıcak olması","Güneş alan yamacın toprağının daha soğuk olması","Karlı yamaçta tohumların daha sıcak kalması","Karlı yamaçtaki tohumların başka tür olması"],
["Güneş alan yerin daha soğuk olacağını düşünür; orada kar erimiştir.","Karın bulunduğu toprağın sıcak olduğunu sanır; düşük sıcaklık çimlenmeyi geciktirir.","İki yamaca da aynı yulaf tohumunun ekildiği bilgisini atlar."],
"Güneşli yamaçta kar erimiş ve fideler çıkmıştır; gölgeli yamaçta kar hâlâ vardır ve fide yoktur. Tohum, toprak ve nem benzerdir. Farklı olan sıcaklıktır; güneş toprağı ısıtmış ve çimlenmeyi başlatmıştır.","P32","iki yamacın güneş, kar ve fide durumu")

def _isi(ax):
    v=[[0,3,6,2],[5,42,60,18],[8,75,93,30],[4,51,70,12]]; ax.set_xlim(0,4); ax.set_ylim(4,0)
    for i in range(4):
        for j in range(4):
            ax.add_patch(Rectangle((j,i),1,1,fc="white",ec="#444")); ax.text(j+.5,i+.5,f"%{v[i][j]}",ha="center",va="center",fontsize=11)
    ax.set_xticks([.5,1.5,2.5,3.5],["10 °C","20 °C","28 °C","38 °C"],fontsize=10); ax.set_yticks([.5,1.5,2.5,3.5],["2 mL","6 mL","10 mL","20 mL"],fontsize=10); ax.set_xlabel("Sıcaklık"); ax.set_ylabel("Su miktarı"); ax.xaxis.set_label_position("top"); ax.xaxis.tick_top(); ax.tick_params(length=0)
CIZ["P33"]=(_isi,(4.6,3.0))
q("karar verme","görselli","zor","KG13",
"Seracılar, susam tohumunu on altı farklı koşulda deniyor. Serayı ısıtmak ve sulamak pahalıdır. Bu yüzden çimlenmenin en az %70 olduğu koşullardan önce sıcaklığı, sonra suyu en az olanı seçeceklerdir.\n\n**Seracılar hangi koşulu seçmelidir?**",
["20 °C ve 10 mL","28 °C ve 10 mL","28 °C ve 20 mL","20 °C ve 20 mL"],
["En yüksek yüzdeyi seçer; %93'tür ama sıcaklık gereğinden yüksektir.","%70 koşulunu sağlar ama hem sıcaklığı hem suyu daha fazladır.","Bu koşulda çimlenme %51'dir; en az %70 sağlanmaz."],
"En az %70 olan koşullar şunlardır: 20 °C-10 mL (%75), 28 °C-10 mL (%93) ve 28 °C-20 mL (%70). Önce en düşük sıcaklık istendiği için 20 °C seçilir; bu sıcaklıkta koşulu yalnız 10 mL sağlar.","P33","her sıcaklık ve su birleşiminin çimlenme yüzdesi")

q("değişken belirleme","bağlam","kolay","KG9",
"\"Nem miktarı ıspanağın çimlenme süresini etkiler.\" hipotezinde **ölçülecek (bağımlı) değişken hangisidir?**",
["Çimlenme süresi","Nem miktarı","Tohumun türü","Ortamın sıcaklığı"],
["Nem, araştırmacının değiştirdiği bağımsız değişkendir.","Tür yalnız ıspanaktır; deneyde sabit tutulur.","Sıcaklık hipotezde geçmez; sabit tutulması gereken bir koşuldur."],
"Hipotezde neden nem miktarı, sonuç çimlenme süresidir. Araştırmacı nemi değiştirir ve tohumların kaç günde çimlendiğini ölçer. Tohum türü ve sıcaklık kontrol değişkenleridir, aynı tutulur.",baglam=False)

CIZ["P35"]=tbl(["Saha bölümü","Toprağın sıcaklığı","Sulama","10. gündeki çim"],[["Kuzey kale","9 °C","Her gün","Seyrek"],["Orta saha","17 °C","Her gün","Sık"],["Güney kale","17 °C","Üç günde bir","Seyrek"]],gw=[13,17,14,15])
q("öncüllü çıkarım","öncüllü","orta","KG11",
"Stadyumun çimi yenileniyor. Bütün bölümlere aynı çim tohumu, metrekareye eşit miktarda atılıyor. Tribünün gölgesi nedeniyle toprak sıcaklıkları farklıdır.\n\n**Saha görevlisi, tabloyu kullanarak**\nI. Kuzey kale ile orta sahayı karşılaştırarak sıcaklığın etkisini\nII. Orta saha ile güney kaleyi karşılaştırarak sulamanın etkisini\nIII. Kuzey kale ile güney kaleyi karşılaştırarak sulamanın etkisini\n\n**etkilerinden hangilerini doğru biçimde inceleyebilir?**",
["I ve II","Yalnız I","II ve III","I, II ve III"],
["Orta saha ile güney kalede sıcaklığın aynı, sulamanın farklı olduğunu görmez.","Kuzey ve güney kalede hem sıcaklık hem sulama farklıdır.","Üçüncü karşılaştırmada iki değişkenin birden değiştiğini atlar."],
"Kuzey kale ile orta sahada sulama aynı, sıcaklık farklıdır; I uygundur. Orta saha ile güney kalede sıcaklık aynı, sulama farklıdır; II uygundur. Kuzey ve güney kalede iki koşul da farklıdır; çimin seyrek olmasının hangisinden geldiği ayrılamaz, III uygun değildir.","P35","bölümlerin sıcaklık, sulama ve çim durumu")

GEM["P36"]=("""Two equal panels in one row, close-up of the same kind of hard round sweet pea seeds after three days on wet cotton. Panel 1: a seed whose coat has a clear scratch made by sandpaper; the seed is swollen to nearly double size and a small white root is emerging through the scratch. Panel 2: a seed with a smooth, shiny, unscratched coat; the seed is still small and hard, water droplets sitting on its surface, no root. No text.""",["Zımparalanan tohum","Zımparalanmayan tohum"])
q("çıkarım yapma","görselli","orta","KG18",
"Itır çiçeği tohumlarını zımparalayan bir çiçekçi, bunun nedenini soran çırağına üç gün sonraki iki tohumu gösteriyor. Tohumlar aynı nem ve sıcaklıktadır.\n\n**\"Zımpara, tohumun su almasını kolaylaştırır.\" sözüne kanıt olan gözlem hangisidir?**",
["Zımparalanan tohumun şişmiş, ötekinin sert ve küçük kalmış olması","Zımparalanan tohumun üzerinde su damlalarının durması","Zımparalanmayan tohumun kabuğunun parlak olması","İki tohumun da nemli pamuğun üzerinde bulunması"],
["Damlalar zımparalanmayan tohumun üzerindedir; su içeri girmemiştir.","Parlaklık bir görünüş özelliğidir; su alındığını göstermez.","Bu ortak bir koşuldur; iki tohum arasındaki farkı açıklamaz."],
"Tohum su alınca şişer. Zımparalanan tohum neredeyse iki katına şişmiş ve kökü çıkmıştır; öteki sert ve küçük kalmış, su damlaları kabuğunun üstünde durmuştur. Bu fark, çizilen kabuktan suyun içeri girebildiğini gösterir.","P36","iki tohumun büyüklüğü, kabuğu ve su damlalarının yeri")

CIZ["P37"]=tbl(["Kap sıcaklığı","Çimlenme (1. deneme)","Çimlenme (2. deneme)"],[["10 °C","%15","%18"],["18 °C","%55","%52"],["26 °C","%86","%89"],["34 °C","%47","%44"]],gw=[14,20,20])
q("hipotez sınama","tablolu","zor","KG10",
"Bir öğrenci \"Sıcaklık arttıkça börülcenin çimlenmesi artar.\" hipotezini iki kez sınıyor. Sonuçları gören arkadaşları hipotezi daha doğru olacak biçimde değiştirmesini öneriyor.\n\n**Verilere en uygun yeni hipotez hangisidir?**",
["Çimlenme yaklaşık 26 °C'ye kadar artar, daha sıcakta azalır.","Çimlenme yaklaşık 18 °C'ye kadar artar, daha sıcakta azalır.","Çimlenme sıcaklık arttıkça her zaman azalır.","Çimlenme her sıcaklıkta aynı yüzdede gerçekleşir."],
["18 °C'den 26 °C'ye geçerken yüzdenin %55'ten %86'ya çıktığını görmez.","10 °C'den 26 °C'ye kadar olan artışı yok sayar.","Değerler %15 ile %89 arasında değişmektedir; aynı değildir."],
"İki denemede de çimlenme 26 °C'ye kadar artmış, 34 °C'de %40'lara düşmüştür. İlk hipotez son satırla çelişir. Yeni hipotez artışı da azalışı da içermelidir. İki denemenin birbirine yakın çıkması sonuca güveni artırır.","P37","dört sıcaklıkta iki denemenin çimlenme yüzdeleri")

CIZ["P38"]=kaplar([("1. kap","Nemli\n24 °C",12,11),("2. kap","Nemli\n24 °C",12,11),("3. kap","Etiket\nsilinmiş",12,0),("4. kap","Nemli\n14 °C",12,4)],gen=(6.0,2.1))
q("bilgi yeterliliği","görselli","zor","KG6",
"Aynı kutudan alınan on ikişer sağlam bezelye tohumu dört kapta beşer gün bekletiliyor. Kaplardan birinin etiketi siliniyor. Yeşil çıkıntılı tohumlar çimlenmiştir.\n\n**Üçüncü kabın etiketinde hangisi yazıyor <u>olamaz</u>?**",
["Nemli, 24 °C","Kuru, 24 °C","Nemli, 1 °C","Kuru, 14 °C"],
["Kuru ortamda tohum su alamaz; hiç çimlenme olmaması olanaklıdır.","Donmaya yakın sıcaklıkta çimlenme durabilir; bu etiket olabilir.","Su bulunmadığından çimlenme olmaz; bu etiket olabilir."],
"3. kapta hiçbir tohum çimlenmemiştir. 1. ve 2. kaplar nemli ve 24 °C'dir; ikisinde de on iki tohumdan on biri çimlenmiştir. Aynı koşuldaki üçüncü kapta sıfır çimlenme beklenmez. Kuru ya da çok soğuk bir ortam ise bu sonucu verebilir.","P38","kaplardaki etiketler ve çimlenen tohum sayıları")

GEM["P39"]=("""Four equal panels in one row, each a close-up of one broad bean on wet cotton. Panel 1: a dry, flat, wrinkled bean, unchanged. Panel 2: a swollen smooth bean, larger, but coat intact with no opening. Panel 3: a swollen bean whose coat has split and a short white root tip clearly sticks out. Panel 4: a swollen bean whose coat has a crack but nothing is coming out. No text.""",["K","L","M","N"])
q("veri toplama","görselli","kolay","KG8",
"Bir sınıf, sayım yaparken herkesin aynı ölçütü kullanması için karar alıyor: \"Kökü kabuktan dışarı çıkmış tohum çimlenmiş sayılır.\" Üçüncü gün dört bakla inceleniyor.\n\n**Bu ölçüte göre hangi bakla çimlenmiş olarak kaydedilmelidir?**",
["M","L","N","K"],
["Şişmek su almanın sonucudur; L'nin kabuğu hiç açılmamıştır.","N'nin kabuğu çatlamıştır ama kök dışarı çıkmamıştır.","K kuru ve buruşuktur; su bile almamıştır."],
"Ölçütte kökün kabuktan dışarı çıkması istenir. Yalnız M'de beyaz kök ucu görülür. L yalnız su alıp şişmiş, N'nin kabuğu çatlamış ama kökü çıkmamıştır. Ortak ölçüt kullanmak, farklı kişilerin sayımlarının karşılaştırılabilmesini sağlar.","P39","baklaların kabuk ve kök durumu")

def _ekim(ax):
    for i,(ad,c,b) in enumerate((("Turp",4,28),("Havuç",14,75),("Bezelye",8,65))):
        ax.barh(i,c,height=.55,color="#cfe2f3",ec="#333",hatch="///",label="Çimlenme (toprak altında)" if i==0 else None); ax.barh(i,b-c,left=c,height=.55,color="#ffe2b8",ec="#333",label="Büyüme (toprak üstünde)" if i==0 else None)
    ax.set_yticks([0,1,2],["Turp","Havuç","Bezelye"],fontsize=10); ax.set_ylim(2.5,-1.1); ax.set_xticks(range(0,81,4),[str(v) if v%8==0 else "" for v in range(0,81,4)],fontsize=9); ax.set_xlabel("Ekimden sonraki gün"); ax.grid(axis="x",alpha=.35); ax.set_axisbelow(True)
    ax.legend(ncol=2,fontsize=9,loc="upper center",frameon=False); ax.spines[["top","right"]].set_visible(False)
CIZ["P40"]=(_ekim,(5.9,2.7))
q("veri yorumlama","grafikli","orta","KG13",
"Bir bahçede üç sebze aynı gün ekiliyor. Fidelerin toprak üstünde görünmeye başladığı gün çimlenmenin bittiği gün sayılıyor. Çizelge üç sebzenin planını gösteriyor.\n\n**Üç sıranın da toprak üstünde görülebileceği en erken gün hangisidir?**",
["14. gün","4. gün","8. gün","28. gün"],
["Yalnız turpun çıktığı günü seçer; öteki sebzeler henüz toprağın altındadır.","Bezelyenin gününü seçer; havucun çimlenmesi hâlâ sürmektedir.","Turpun büyümesinin bittiği günü, çimlenmenin bittiği gün sanır."],
"Turp 4., bezelye 8., havuç 14. günde toprağın üstüne çıkar. Üçünün birden görülmesi için en geç çıkan havuç beklenir. Bu yüzden en erken 14. gün olur. Aynı koşullarda farklı tohumların çimlenme süresi farklı olabilir.","P40","üç sebzenin çimlenme sürelerinin bitişi")

q("model-benzetme","bağlam","kolay","KG12",
"Kuru bir sünger suya konunca şişer ve üzerine sarılan ince kâğıdı yırtar. Öğretmen bu gösteriyi, çimlenmenin ilk adımını anlatmak için kullanıyor.\n\n**Modeldeki sünger, kâğıt ve yırtılma çimlenmede neyi temsil eder?**",
["Su alan tohumun içini, tohum kabuğunu ve kabuğun çatlamasını","Tohum kabuğunu, su alan tohumun içini ve kökün kurumasını","Toprağı, pamuğu ve gövdenin toprağın üstüne çıkmasını","Güneşi, yaprağı ve genç bitkinin besin üretmesini"],
["Şişen iç kısım ile dıştaki ince örtüyü ters eşler.","Model tohumun kendisini anlatır; ortamları anlatmaz.","Besin üretimi yapraklar çıktıktan sonra olur; ilk adım su almaktır."],
"Sünger gibi tohumun içi de su alınca şişer. Süngeri saran kâğıt, tohumu saran ince kabuktur. Kâğıdın yırtılması, şişen tohumun kabuğunu çatlatmasını gösterir; kök bu açıklıktan çıkar. Model, tohumun canlı olduğunu ve besin deposunu ise gösteremez.")

CIZ["P42"]=cizg([0,4,8,12,24,48],{"Canlı bezelye":[10,14,17,19,20,24],"Isıyla öldürülmüş bezelye":[10,14,17,19,20,20]},"Islatmadan sonra geçen süre (saat)","Kütle (g)",yt=[0,5,10,15,20,25])
q("öncüllü çıkarım","öncüllü","zor","KG3",
"Bir laboratuvarda 10'ar gram canlı ve ısıyla öldürülmüş bezelye nemli bezde tutulup tartılıyor. Canlı bezelyelerin kökü 24. saatten sonra çıkmaya başlıyor.\n\n**Ölçümlere dayanarak**\nI. İlk 24 saatte iki grup da aynı miktarda su almıştır.\nII. Tohumun şişmesi, onun canlı olduğunu kanıtlar.\nIII. Kökün çıkmasıyla birlikte canlı tohumlar su almayı sürdürmüştür.\n\n**çıkarımlarından hangileri yapılabilir?**",
["I ve III","Yalnız I","I ve II","II ve III"],
["24. saatten sonra canlı grubun 20 g'dan 24 g'a çıktığını görmez.","Ölü bezelyelerin de 10 g'dan 20 g'a çıktığını dikkate almaz.","İlk 24 saatte çizgilerin çakıştığını okumaz, şişmeyi canlılık sayar."],
"İlk 24 saatte iki grup da 10 g'dan 20 g'a çıkmıştır; ikisi de 10 g su almıştır, I yapılabilir. Ölü tohum da su alıp şiştiği için şişme canlılığı kanıtlamaz, II yapılamaz. 24. saatten sonra canlı grup 24 g'a çıkmış, öteki değişmemiştir; III yapılabilir.","P42","iki bezelye grubunun saatlere göre kütlesi")

q("neden-sonuç","bağlam","kolay","KG17",
"Fırtınada çatısı akan bir ambarda buğday çuvallarının altı ıslanıyor. Bir hafta sonra yalnız ıslanan buğdayların filizlendiği, kuru kalanların hiç değişmediği görülüyor. Ambarın içi 20 °C'dir.\n\n**Islanan buğdayların filizlenmesinin nedeni hangisidir?**",
["Uygun sıcaklıktaki tohumların su almış olması","Uygun sıcaklıktaki tohumların ışık almış olması","Çuvaldaki tohumların toprakla karışmış olması","Çuvaldaki tohumların fırtınada soğumuş olması"],
["Işıkla ilgili bilgi yoktur; çuvalların altı zaten karanlıktır.","Çuvallarda toprak yoktur; çimlenme için toprak zorunlu değildir.","Soğuma çimlenmeyi hızlandırmaz; ambar 20 °C'dir."],
"Ambardaki bütün buğdaylar aynı sıcaklıktadır; fark, altta kalanların ıslanmasıdır. Su alan tohumlar çimlenmiş, kuru kalanlar değişmemiştir. Bu yüzden tahıllar kuru yerde saklanır.")

GEM["P44"]=("""Three equal panels in one row showing three closed shoeboxes with the front side cut away. In each box the same dish of ten bean seeds on wet cotton. Box 1: a hole on the top lid with a beam of light falling in. Box 2: completely closed, dark inside. Box 3: a transparent red plastic window on the top so red light falls on the seeds. In all three boxes most seeds have sprouted with short white roots, equal number (nine of ten) in each. No text, no thermometer.""",["1. kutu","2. kutu","3. kutu"])
q("görüş değerlendirme","görselli","orta","KG18",
"Aynı oda sıcaklığında ve eşit suyla bekletilen üç kutu açılıyor.\nTaylan: \"Fasulye çimlenmek için beyaz ışık ister.\"\nHira: \"Bu fasulyelerin çimlenmesini ışık değiştirmedi.\"\nBatu: \"Kırmızı ışık çimlenmeyi durdurur.\"\n\n**Kutulardaki sonuç kimin sözünü destekler?**",
["Yalnız Hira'nın","Yalnız Taylan'ın","Taylan ve Batu'nun","Hira ve Batu'nun"],
["Karanlık ikinci kutuda da tohumların çoğu çimlenmiştir.","İki söz de sonuçla çelişir; karanlıkta ve kırmızı ışıkta çimlenme vardır.","Kırmızı ışık alan üçüncü kutuda çimlenme ötekilerle aynıdır."],
"Üç kutuda da on fasulyeden dokuzu çimlenmiştir. İkinci kutuda hiç ışık yoktur, üçüncüde kırmızı ışık vardır; sonuç değişmemiştir. Hira'nın sözü veriye uygundur. Taylan'ın sözünü karanlık kutu, Batu'nun sözünü kırmızı pencereli kutu çürütür.","P44","kutuların aldığı ışık ve çimlenen fasulye sayısı")

CIZ["P45"]=tbl(["Tablo","1. kap","2. kap","Sonuç"],[["K","Taze tohum, 20 mL su","Eski tohum, 20 mL su","1. kapta daha çok"],["L","Taze tohum, 20 mL su","Eski tohum, 5 mL su","1. kapta daha çok"],["M","Taze tohum, 20 mL su","Taze tohum, 5 mL su","1. kapta daha çok"],["N","Taze tohum, 20 mL su","Eski tohum, 20 mL su","İki kapta eşit"]],gw=[7,17,17,15])
q("temsil dönüştürme","tablolu","zor","KG7",
"Bir makalenin özetinde şu cümle vardır: \"Yalnız tohumun yaşını değiştirdik; yeni toplanan tohumların daha çok çimlendiğini bulduk.\"\n\n**Bu cümleye uyan deney kaydı hangisidir?**",
["K","L","M","N"],
["Yaşla birlikte su miktarı da değiştirilmiştir; özette yalnız yaş geçer.","Yaş aynıdır, yalnız su değişmiştir; özet başka bir deneyi anlatır.","Yaş farklıdır ama sonuçlar eşittir; özetteki bulguyla uyuşmaz."],
"Cümlede iki koşul vardır: yalnız yaş değişmeli ve taze tohum daha çok çimlenmelidir. K'de su iki kapta 20 mL'dir, yaşlar farklıdır ve taze tohumlu kapta çimlenme fazladır. L'de su da değişmiş, M'de yaş aynı kalmış, N'de sonuç eşit çıkmıştır.","P45","kayıtlardaki koşullar ve sonuçlar")

CIZ["P46"]=cub(["Mercimek","Maydanoz","Buğday","Biber"],[2,18,3,10],"Çimlenme süresi (gün)",gen=(5.4,2.5),yatay=True)
q("değişken belirleme","grafikli","kolay","KG6",
"Bir ev hanımı, aynı saksıda, aynı sıcaklık ve nemde dört tohum çimlendiriyor. Sonuçlarını grafiğe döküp torununa \"Ben burada tek bir şeyi değiştirdim.\" diyor.\n\n**Değiştirilen şey hangisidir ve grafikte ne ölçülmüştür?**",
["Tohumun türü değiştirilmiş, süre ölçülmüştür.","Süre değiştirilmiş, tohumun türü ölçülmüştür.","Sıcaklık değiştirilmiş, süre ölçülmüştür.","Tohumun türü değiştirilmiş, nem ölçülmüştür."],
["Neden ile sonucu ters çevirir; süreyi kişi belirlememiştir.","Metinde sıcaklığın aynı olduğu söylenmiştir.","Grafiğin ekseninde nem değil, çimlenme süresi yazar."],
"Grafikte dört ayrı tohum türü ve her birinin çimlenme süresi vardır. Türü kadın seçmiştir; bağımsız değişken tohum türüdür. Süre sonuçta ölçülmüştür; bağımlı değişkendir. Sıcaklık ve nem sabittir. Maydanoz 18 günle en geç çimlenmiştir.","P46","grafiğin eksenlerinde yer alan değişkenler")

CIZ["P47"]=kartlar([("1","Verileri tabloya yazıp sütun grafiği çizme"),("2","\"Su sertliği nohudun çimlenmesini etkiler.\" önermesini yazma"),("3","Çeşme ve şişe suyuyla iki eş kap hazırlama, tohumları her gün sayma"),("4","Önermenin desteklenip desteklenmediğine karar verme")],h=1.55,w=26)
q("süreç sıralama","görselli","kolay","KG17",
"Kireçli çeşme suyunun nohudu etkileyip etkilemediğini merak eden bir öğrenci, yapacağı işleri kartlara yazıyor ve kartları düşürüyor.\n\n**Öğrenci bilimsel araştırmasını hangi sırayla yürütmelidir?**",
["2 – 3 – 1 – 4","2 – 1 – 3 – 4","3 – 2 – 4 – 1","1 – 3 – 2 – 4"],
["Veri toplanmadan tablo ve grafik yapmaya çalışır.","Deneyi önermeden önce yapar, grafiği karardan sonraya bırakır.","Grafiği en başa koyar; ortada henüz sayım yoktur."],
"Araştırma sınanabilir bir önermeyle (hipotezle) başlar. Sonra yalnız suyun türü farklı olan iki kap hazırlanır ve tohumlar sayılır. Toplanan veriler tablo ve grafikle düzenlenir. En sonda hipotezin desteklenip desteklenmediğine karar verilir.","P47","kartlarda yazan araştırma işleri")

q("genellemeyi sınama","uzun şıklı","zor","KG4",
"Bir haberde şöyle yazıyor: \"Müzik dinletilen 50 mısırın 45'i çimlendi. Demek ki müzik çimlenmeyi artırıyor.\" Haberde başka bir kap ya da ölçüm geçmiyor.\n\n**Haberdeki sonucun dayanaksız olmasının nedeni hangisidir?**",
["Aynı koşullarda müzik dinletilmeyen mısırların kaçının çimlendiği bilinmemektedir.","Elli mısırdan kırk beşinin çimlenmesi, müziğin çimlenmeyi azalttığını göstermektedir.","Müzik dinletilen mısırların sıcaklığının her gün değiştirilmesi gerekmektedir.","Mısır tohumlarının çimlenmesi için müzikten önce toprağa gereksinim vardır."],
["Azalma da söylenemez; karşılaştırılacak bir sayı verilmemiştir.","Sıcaklığın değişmesi deneyi iyileştirmez, yeni bir değişken ekler.","Çimlenme için toprak zorunlu değildir; sorun karşılaştırma eksikliğidir."],
"\"Artırıyor\" diyebilmek için müzik dinletilen ve dinletilmeyen iki grup karşılaştırılmalıdır. Müziksiz mısırların da 45'i çimlenseydi müziğin etkisi olmazdı. Haberde ikinci grup, yani karşılaştırma yoktur. Bu yüzden sonuç dayanaksızdır.")

q("deney tasarımı","uzun şıklı","zor","KG11",
"Bir öğrenci \"Tohumun hangi yöne bakarak konduğu, fasulyenin çimlenmesini etkiler.\" hipotezini kuruyor. Elinde aynı paketten 60 fasulye, üç eş kap, pamuk ve su vardır.\n\n**Hipotezi doğru biçimde sınayan plan hangisidir?**",
["Her kaptaki 20 fasulyeyi o kaba özgü tek bir yöne baktırmak, su ve sıcaklığı eşit tutup çimlenenleri saymak","Bütün kaplardaki 20'şer fasulyeyi aynı yöne baktırmak, su ve sıcaklığı eşit tutup çimlenenleri saymak","Her kaptaki 20 fasulyeyi o kaba özgü tek bir yöne baktırmak, suyu farklı tutup çimlenenleri saymak","Her kaptaki 20 fasulyeyi o kaba özgü tek bir yöne baktırmak, su ve sıcaklığı eşit tutup kapları tartmak"],
["Araştırılan yön değiştirilmemiştir; kaplar arasında fark kalmaz.","Yönle birlikte su da değişir; sonucun nedeni ayrılamaz.","Kabın kütlesi çimlenmeyi göstermez; çimlenen tohum sayılmalıdır."],
"Bağımsız değişken tohumun yönüdür; kaptan kaba değişmelidir. Su, sıcaklık ve tohum sayısı aynı tutulmalıdır. Bağımlı değişken çimlenmedir; bu, çimlenen tohumlar sayılarak ölçülür. Üç koşulu birden sağlayan plan, yönü değiştirip ötekileri eşit tutan ve sayım yapan plandır.")

GEM["P50"]=("""One view from slightly above of a long rectangular seed tray on a table, divided by a wooden strip into a left half and a right half. At the left end, right next to the tray, an electric heater glows orange, blowing warm air toward the left half; the right end is beside an open window with a cold breeze and a little snow on the sill. Left half: small round brown radish seeds, most sprouted with green shoots. Right half: flat pale pumpkin seeds, only one sprouted. Soil equally dark and moist in both halves. No text, no thermometer.""",[])
q("hata bulma","görselli","zor","KG9",
"Bir öğrenci, solda turp, sağda kabak tohumu bulunan tepsiye bakıp \"Turp, kabaktan daha kolay çimlenir.\" sonucuna varıyor. İki yana eşit sayıda tohum ekmiş ve eşit su vermiştir.\n\n**Bu sonuca varmadan önce öğrencinin yapması gereken nedir?**",
["Tohumları aynı sıcaklıkta tutarak deneyi yinelemek","Kabak tohumlarına daha çok su vererek deneyi yinelemek","Yalnız turp tohumlarını kullanarak deneyi yinelemek","Tepsiyi olduğu yerde bırakıp çimlenenleri yeniden saymak"],
["Suyu farklılaştırmak yeni bir değişken ekler; sorun sıcaklık farkıdır.","Karşılaştırılacak ikinci tür kalmazsa turpla kabak hakkında sonuç çıkarılamaz.","Isıtıcı ve açık pencere yerinde kaldıkça aynı hata sürer."],
"Tepsinin solunda çalışan bir ısıtıcı, sağında açık ve soğuk bir pencere vardır. Turp sıcakta, kabak soğukta kalmıştır; tohum türüyle birlikte sıcaklık da değişmiştir. Farkın türden mi sıcaklıktan mı geldiği anlaşılamaz. İki tür aynı sıcaklıkta denenmelidir.","P50","tepsinin iki ucundaki ısıtıcı ve pencere")
GEM["P51"]=("""Three equal panels in one row showing a school experiment after six days, each with a wide transparent glass jar with ten sunflower seeds. Panel 1: seeds on wet cotton, jar on a warm shelf; nine seeds sprouted with white roots. Panel 2: seeds on dry fluffy cotton, same warm shelf; none sprouted. Panel 3: seeds on wet cotton, jar standing in a bowl full of ice cubes; none sprouted. No text.""",["K","L","M"])
o("deney yorumlama","kolay","Bir sınıf, ayçiçeği tohumlarını üç kavanozda altı gün bekletmiştir. Kavanozlar aynı ışığı almıştır.",
[("K ve L kavanozlarını karşılaştırarak hangi faktörün etkisinin görüldüğünü yazınız.","Suyun etkisi görülür. K'de pamuk ıslaktır ve tohumlar çimlenmiştir, L'de kurudur ve çimlenmemiştir.",3,"Yalnız 'su' yazan 1 puan; pamuk farkını yazıp sonucu belirtmeyen 2 puan alır."),
("Sıcaklığın etkisini gösteren iki kavanozu gerekçesiyle belirleyiniz.","K ve M. İkisinde de pamuk ıslaktır; M buzların içindedir, yalnız sıcaklık farklıdır.",3,"Kavanozları yazıp gerekçe vermeyen 1 puan; gerekçede nemin aynı olduğunu atlayan 2 puan alır."),
("L ve M kavanozlarının neden birbiriyle karşılaştırılmaması gerektiğini açıklayınız.","İkisinde hem su hem sıcaklık farklıdır; iki değişken birlikte değiştiği için sonuç hangisine bağlı bilinemez.",3,"'İkisi de çimlenmemiş' yazan 0 puan; tek farkı yazan 1 puan alır.")],"P51")
CIZ["P52"]=cizg([0,1,2,3,4,5,6,7],{"Su değiştirilen kap":[0,4,15,26,34,38,39,39],"Su değiştirilmeyen kap":[0,4,13,19,21,22,22,22]},"Gün","Çimlenen tohum (40 tohumdan)")
o("veri yorumlama","orta","Bir filiz üreticisi, iki kavanoza kırkar yonca tohumu koymuştur. Bir kavanozun suyunu her gün taze suyla değiştirmiş, ötekinin suyunu hiç değiştirmemiştir. Bekleyen suda oksijen azalır.",
[("7. günde iki kaptaki çimlenen tohum sayılarının farkını hesaplayınız.","39 − 22 = 17 tohum.",2,"Değerlerden birini yanlış okuyup çıkarma yapan 1 puan alır."),
("Bu farkın nedenini metindeki bilgiyi kullanarak açıklayınız.","Su değişmeyince suda oksijen azalmıştır. Tohumlar çimlenirken oksijene gereksinim duyduğu için bu kapta daha az tohum çimlenmiştir.",3,"'Taze su iyidir' yazan 1 puan; oksijenden söz edip çimlenmeyle ilişki kurmayan 2 puan alır."),
("Üreticinin deneyinde aynı tuttuğu bir, değiştirdiği bir koşulu yazınız.","Aynı: tohum sayısı ya da türü. Değişen: suyun yenilenmesi.",2,"Her doğru koşul 1 puandır.")],"P52")
o("hipotez kurma","kolay","Bahçesine havuç eken bir kadın, gölgede kalan sıranın güneş alan sıradan altı gün geç çıktığını görüyor. Toprağın nemini ölçüyor; iki sırada da aynı buluyor.",
[("Bu gözleme uygun, sınanabilir bir hipotez yazınız.","Toprağın sıcaklığı arttıkça havuç tohumu daha kısa sürede çimlenir.",3,"Bir değişken içermeyen cümle 1 puan; ilişkiyi kurup soru biçiminde yazan 2 puan alır."),
("Hipotezinizdeki bağımsız ve bağımlı değişkeni belirtiniz.","Bağımsız: toprak sıcaklığı. Bağımlı: çimlenme süresi.",2,"Her doğru değişken 1 puandır; ikisi yer değiştirmişse puan verilmez."),
("Nemin ölçülmesinin hipotezi nasıl güçlendirdiğini açıklayınız.","Nem aynı olduğu için geç çıkmanın nedeni nem olamaz; sıcaklık daha olası neden olur.",2,"'Doğru ölçmüş' yazan 0 puan; 'nem aynı' yazıp sonuca bağlamayan 1 puan alır.")])
GEM["P53"]=("""One illustration of a school laboratory table seen from the front with materials for a seed experiment: a bowl of dry barley grains, two identical empty glass dishes with lids, a roll of cotton, a measuring cylinder with water, a small box with a lid, a digital thermometer without digits, a small table lamp. Neat arrangement, no sprouts, no people, no text.""",[])
o("deney tasarlama","orta","Bir grup, ışığın arpanın çimlenmesini etkileyip etkilemediğini araştıracaktır. Masadaki malzemeler resimde görülmektedir.",
[("Resimdeki malzemeleri kullanarak bu soruyu yanıtlayacak bir deney tasarlayınız.","İki kaba eşit miktarda pamuk, su ve 20'şer arpa konup kapaklar kapatılır. Biri lambanın altına, öteki kapalı kutuya konur. Termometreyle iki yerin sıcaklığının aynı olduğu denetlenir. Bir hafta her gün çimlenenler sayılır.",5,"Işığın farklı olması 1, tohum ve suyun eşit olması 2, sıcaklığın aynı tutulması 1, sayım yapılması 1 puandır."),
("Termometrenin bu deneyde neden gerekli olduğunu açıklayınız.","Lamba kabı ısıtabilir. Sıcaklık değişirse sonucun ışıktan mı sıcaklıktan mı olduğu bilinmez; termometre sıcaklığın aynı kaldığını denetler.",3,"'Sıcaklığı ölçer' yazan 1 puan; sıcaklığın sabit kalması gerektiğini yazıp nedenini açıklamayan 2 puan alır.")],"P53")
CIZ["P54"]=tbl(["Kap","Pamuk","Tohum","Sıcaklık","Yer"],[["1","Nemli","15 kişniş","20 °C","Dolap"],["2","Kuru","10 kişniş","20 °C","Dolap"]],gw=[7,10,14,12,11])
o("hata düzeltme","kolay","Bir öğrenci \"Su, kişniş tohumunun çimlenmesi için gereklidir.\" hipotezini sınamak için iki kap hazırlamıştır.",
[("Deneyde aynı tutulmayan ve hataya yol açan koşulu belirleyiniz.","Tohum sayısı: 1. kapta 15, 2. kapta 10 tohum vardır.",2,"'Pamuk' yazan puan alamaz; tohum sayısını yazıp değerleri göstermeyen de tam puan alır."),
("Bu hatanın sonucu yorumlamayı nasıl zorlaştıracağını açıklayınız.","Bir kapta daha çok tohum olduğu için çimlenen sayısı baştan farklı olabilir; sayılar doğrudan karşılaştırılamaz.",3,"'Adil değildir' yazan 1 puan; sayıların karşılaştırılamayacağını yazıp nedenini belirtmeyen 2 puan alır."),
("2. kabın koşullarını düzelterek yeniden yazınız.","Kuru pamuk, 15 kişniş, 20 °C, dolap.",2,"Yalnız tohum sayısını düzeltip pamuğu da nemli yapan 1 puan alır.")],"P54")
GEM["P55"]=("""Two equal panels in one row. Panel 1: a boy blowing air through a straw into a glass of water in which several mung bean seeds lie at the bottom; many bubbles rise. Panel 2: the same type of glass with the same number of mung beans under the same amount of still water, surface covered with a thin layer of yellow oil, no bubbles. In panel 1 most beans have tiny white roots; in panel 2 none. No text.""",["1. bardak","2. bardak"])
o("neden-sonuç","zor","Suyun altındaki maş fasulyesi tohumlarıyla bir gösteri yapılıyor. 1. bardağa günde birkaç kez akvaryum pompasıyla ya da kamışla hava veriliyor; 2. bardağın yüzeyi yağla örtülüyor.",
[("İki bardaktaki sonucu karşılaştırınız.","1. bardakta tohumların çoğu kök çıkarmış, 2. bardakta hiçbiri çimlenmemiştir.",2,"Yalnız bir bardağı doğru yazan 1 puan alır."),
("Yağ tabakasının tohumları nasıl etkilediğini açıklayınız.","Yağ, havadaki oksijenin suya geçmesini engeller. Oksijen alamayan tohum çimlenemez.",3,"'Yağ zararlıdır' yazan 1 puan; hava geçişinden söz edip oksijeni belirtmeyen 2 puan alır."),
("\"Suyun altındaki tohum hiçbir zaman çimlenmez.\" cümlesini bu gösteriye göre değerlendiriniz.","Yanlıştır. 1. bardakta tohumlar suyun altındadır ama yeterli hava verildiği için çimlenmiştir.",3,"'Yanlış' yazıp kanıt göstermeyen 1 puan; kanıtı yazıp hava verilmesini belirtmeyen 2 puan alır.")],"P55")
CIZ["P56"]=cub(["Soğukta\nbekletilmeyen","4 hafta","8 hafta","12 hafta"],[3,24,58,81],"Çimlenme (%)","5 °C'de nemli kumda bekletme",gen=(5.6,3.0))
o("veri yorumlama","zor","Elma tohumları sonbaharda toprağa düşer ama ilkbahara kadar çimlenmez. Araştırmacılar tohumları soğuk ve nemli kumda farklı sürelerde bekletip sonra 20 °C'de çimlendirmiştir.",
[("Bekletme süresi ile çimlenme arasındaki ilişkiyi iki değer kullanarak yazınız.","Süre uzadıkça çimlenme artmıştır; bekletilmeyen tohumların %3'ü, 12 hafta bekletilenlerin %81'i çimlenmiştir.",2,"İlişkiyi yazıp değer vermeyen 1 puan alır."),
("Bu özelliğin elma için doğada sağladığı yararı açıklayınız.","Tohum sonbaharda hemen çimlenirse genç bitki kışın donabilir. Soğuk dönem geçtikten sonra çimlenince bitki ilkbahara rastlar.",3,"'Kışın çimlenmez' yazan 1 puan; ilkbaharı yazıp donma tehlikesini belirtmeyen 2 puan alır."),
("Evinde elma çekirdeği çimlendirmek isteyen birine uygulayabileceği bir yöntem öneriniz.","Çekirdekleri nemli kumla ya da bezle buzdolabında yaklaşık 12 hafta bekletip sonra ılık yerde nemli tutabilir.",2,"'Buzdolabına koysun' yazıp nem ya da süreyi belirtmeyen 1 puan alır.")],"P56")
o("görüş değerlendirme","orta","İki arkadaş tartışıyor. Lidya: \"Tohuma gübre verirsek çimlenme hızlanır.\" Doruk: \"Tohum çimlenirken kendi besinini kullanır, gübre gerekmez.\"",
[("Bu tartışmayı sonuçlandıracak iki kaplı bir deney tasarlayınız.","İki kaba aynı tür ve sayıda tohum, eşit su konur, sıcaklık aynı tutulur. Yalnız birinin suyuna gübre eklenir. Çimlenme süresi ve çimlenen tohum sayısı kaydedilir.",4,"Yalnız gübrenin farklı olması 2, en az iki koşulun eşit tutulması 1, ölçüm 1 puandır."),
("Doruk haklıysa deneyden beklenen sonucu yazınız.","İki kapta da çimlenme süresi ve çimlenen tohum sayısı birbirine yakın çıkar.",2,"'Gübresizde çimlenir' yazıp iki kabı karşılaştırmayan 1 puan alır."),
("Gübrenin bitkiye ne zaman yararlı olacağını açıklayınız.","Tohumdaki besin bitip kökler topraktan su ve mineral almaya başlayınca büyümeye yardım eder.",2,"'Büyüyünce' yazan 1 puan alır.")])
CIZ["P57"]=kaplar([("K","4 °C",10,0),("L","12 °C",10,3),("M","20 °C",10,8),("N","28 °C",10,10),("P","36 °C",10,6),("R","44 °C",10,0)],gen=(5.0,4.0),sutun=3)
o("veri kaydetme","orta","Kavun tohumları altı farklı sıcaklıkta, eşit nemde bekletilmiştir. Yeşil çıkıntılı olanlar çimlenmiştir.",
[("Kaplardaki verileri sıcaklık ve çimlenen tohum sayısı sütunları olan bir tabloya aktarınız.","4 °C: 0, 12 °C: 3, 20 °C: 8, 28 °C: 10, 36 °C: 6, 44 °C: 0.",3,"Altı değerden 4-5'i doğruysa 2 puan, 2-3'ü doğruysa 1 puan verilir."),
("Verilere dayanarak kavun tohumunun çimlenmesiyle ilgili bir önerme yazınız.","Kavun tohumlarının çimlenmesi yaklaşık 28 °C'ye kadar artar, daha yüksek sıcaklıkta azalır.",3,"Yalnız 'sıcaklık etkiler' yazan 1 puan; yalnız artışı ya da azalışı yazan 2 puan alır."),
("En uygun sıcaklığı daha kesin bulmak için denenecek üç yeni sıcaklık öneriniz.","24 °C, 26 °C, 30 °C gibi 28 °C'ye yakın üç değer.",2,"Üç değerden yalnız biri ya da ikisi 20-36 °C arasındaysa 1 puan verilir.")],"P57")
GEM["P58"]=("""One wide illustration of a dry desert landscape shown in two equal halves side by side. Left half: cracked dry sandy ground with no plants, tiny seeds visible half buried in the sand, hot sun. Right half: the same place (same rock shapes) a few weeks after rain, with small puddles, covered with thousands of tiny green seedlings and a few first flowers. No people, no text.""",["Yağmurdan önce","Yağmurdan birkaç hafta sonra"])
o("çıkarım yapma","kolay","Bir çölde yıllarca hiç bitki görülmeyen bir alan, nadir bir yağmurdan sonra yemyeşil olmuştur. Alana dışarıdan tohum getirilmemiştir.",
[("Alanın yeşermesinin nedenini iki resmi karşılaştırarak açıklayınız.","Kumda çimlenmeden bekleyen tohumlar vardır. Yağmurla su almışlar ve çimlenmişlerdir.",3,"'Yağmur yağdı' yazan 1 puan; tohumlardan söz edip su almayı belirtmeyen 2 puan alır."),
("Tohumların yağmurdan önce çimlenmemesine rağmen sıcaklık bakımından ne söylenebileceğini yazınız.","Sıcaklık çimlenme için uygundu ya da engel değildi; eksik olan su idi.",2,"Yalnız 'su yoktu' yazıp sıcaklıktan söz etmeyen 1 puan alır."),
("Tohumların kuru dönemde beklemesinin bitki türüne yararını açıklayınız.","Susuz dönemde çimlenseydi genç bitkiler kururdu. Tohumlar uygun koşulu bekleyerek türün devamını sağlar.",3,"'Korunurlar' yazan 1 puan; kuruma tehlikesini yazıp türün devamına bağlamayan 2 puan alır.")],"P58")
CIZ["P59"]=defter("Tarçınlı su deneyi",["Hipotez: Tarçın, küflenmeyi önleyerek çimlenmeyi artırır.","1. kap: 30 mercimek, 10 mL tarçınlı su, 21 °C","2. kap: 30 mercimek, 10 mL musluk suyu, 21 °C","Sonuç (6. gün): 1. kapta 25 çimlenme, 2 küflü tohum.","Sonuç (6. gün): 2. kapta 24 çimlenme, 9 küflü tohum."])
o("hipotez sınama","zor","Büyükannesinden \"tarçın tohumu korur\" sözünü duyan bir öğrenci deney yapmış ve sonuçlarını defterine yazmıştır.",
[("Hipotezin küflenmeyle ilgili bölümünü iki değeri kullanarak değerlendiriniz.","Desteklenir. Küflü tohum tarçınlı kapta 2, öteki kapta 9'dur.",2,"'Desteklenir' yazıp değer kullanmayan 1 puan alır."),
("Hipotezin çimlenmeyle ilgili bölümünü iki değeri kullanarak değerlendiriniz.","Bu veriler yeterli destek vermez. 25 ile 24 birbirine çok yakındır; fark rastlantıyla oluşabilir.",3,"'25 daha büyük, desteklenir' yazan 1 puan; farkın küçük olduğunu yazıp yorum yapmayan 2 puan alır."),
("Çimlenme konusunda daha kesin karar vermek için deneyin nasıl geliştirileceğini açıklayınız.","Daha çok tohumla ve birkaç kez tekrarlanır; öteki koşullar aynı tutulur.",2,"Yalnız 'tekrar yapılır' yazan 1 puan alır.")],"P59")
GEM["P60"]=("""One illustration of a low cost balcony setup problem: a balcony in winter with a small wooden seed tray filled with moist soil and no sprouts; around it unused items: a transparent plastic storage box with lid, bubble wrap, a stack of newspapers, a few clear plastic bottles, a dark metal tray. Snow lightly on the balcony railing, weak sun shining on the balcony. No text, no people.""",[])
o("çözüm tasarlama","orta","Kışın balkonda maydanoz yetiştirmek isteyen bir ailenin tohumları nemli olduğu hâlde çimlenmiyor. Balkonda kullanılmayan bazı eşyalar vardır.",
[("Tohumların çimlenmemesinin en olası nedenini resimden yararlanarak yazınız.","Balkonda sıcaklık çok düşüktür; kar vardır.",2,"'Kış olduğu için' yazan 1 puan alır."),
("Resimdeki eşyaları kullanarak tohumları çimlendirecek bir düzenek tasarlayınız.","Tohum kabı saydam kutunun içine konur, kapağı kapatılır ve güneş alan yere bırakılır. Çevresi balonlu naylon ya da gazeteyle sarılır; içerisi daha sıcak kalır.",4,"Saydam örtüyle ısının tutulması 2, yalıtım 1, güneş alan yere konması 1 puandır."),
("Düzeneğin işe yaradığını göstermek için yapacağınız bir karşılaştırmayı açıklayınız.","Aynı tohumdan ikinci bir kap düzeneksiz bırakılır; iki kapta sıcaklık ve çimlenen tohum sayısı ölçülür.",2,"Yalnız 'termometreyle bakılır' yazan 1 puan alır.")],"P60")
o("değişken belirleme","orta","Üç öğrenci hipotezlerini yazmıştır. 1. Tohumlar eskidikçe daha az çimlenir. 2. Deniz suyu buğdayın çimlenmesini azaltır. 3. Derine ekilen bakla geç çıkar.",
[("Her hipotezin bağımsız değişkenini yazınız.","1: tohumun yaşı, 2: suyun tuzluluğu (su türü), 3: ekim derinliği.",3,"Her doğru değişken 1 puandır; bağımlı değişken yazılırsa o hipotez için puan verilmez."),
("İkinci hipotez için aynı tutulması gereken üç koşulu belirleyiniz.","Buğday sayısı, su miktarı, sıcaklık (tohum yaşı, ortam da kabul edilir).",3,"Her doğru koşul 1 puandır; 'suyun tuzluluğu' yazılırsa puan verilmez.")])
CIZ["P61"]=tbl(["Tohum","En az","En uygun","En çok"],[["Ispanak","3 °C","18 °C","28 °C"],["Mısır","10 °C","32 °C","42 °C"],["Hıyar","14 °C","30 °C","40 °C"],["Bezelye","4 °C","22 °C","30 °C"]],gw=[14,12,13,12])
o("karar verme","zor","Bir kooperatif, çimlenmenin gerçekleşebildiği en az, en uygun ve en çok toprak sıcaklıklarını listelemiştir. Tarlanın toprağı bugün 8 °C'dir ve on gün boyunca aynı kalacaktır.",
[("Bugün ekilirse çimlenebilecek tohumları gerekçesiyle belirleyiniz.","Ispanak ve bezelye. En az sıcaklıkları 3 °C ve 4 °C'dir; 8 °C bu değerlerin üstündedir.",3,"Yalnız birini gerekçeli yazan 1 puan; ikisini gerekçesiz yazan 2 puan alır."),
("Bu tohumların en kısa sürede çimlenip çimlenmeyeceğini tabloya göre açıklayınız.","En kısa sürede çimlenmez. 8 °C, en uygun sıcaklıklar olan 18 °C ve 22 °C'nin altındadır; çimlenme yavaş olur.",3,"'Geç çimlenir' yazıp en uygun sıcaklıkla karşılaştırmayan 1 puan alır."),
("Yaz ortasında 35 °C'lik toprağa ekilebilecek bir tohum öneriniz.","Mısır ya da hıyar; en çok sıcaklıkları 42 °C ve 40 °C'dir.",1,"Kısmi puan yoktur.")],"P61")
GEM["P62"]=("""Four equal panels in one row, each drawn as a page of a student's sketchbook showing the same runner bean pressed against the wall of a glass jar with wet paper. Panel 1: swollen bean. Panel 2: bean with a short white root pointing down. Panel 3: longer root with small side roots and a bent pale stem just rising. Panel 4: upright green stem with two open green leaves, the two thick seed halves shrivelled and small. No text, no numbers.""",["2. gün","4. gün","7. gün","11. gün"])
o("gözlem kaydı","kolay","Bir öğrenci, cam kavanozdaki tek bir fasulyenin çimlenmesini çizerek kaydetmiştir. Çizimlerin altına yalnız günleri yazmıştır.",
[("4. ve 7. günler arasında görülen iki değişikliği yazınız.","Kök uzamış, yan kökler çıkmıştır; gövde görünmeye başlamıştır.",2,"Her doğru değişiklik 1 puandır."),
("Tohumun kalın yarımlarının 11. günde küçülmesinin nedenini açıklayınız.","Tohumdaki depo besin, kök ve gövde büyürken kullanılmıştır.",3,"'Kurudu' yazan 0 puan; 'besin bitti' yazıp nerede kullanıldığını belirtmeyen 2 puan alır."),
("Çizimlerle birlikte kaydedilseydi başka gözlemlerle karşılaştırmayı kolaylaştıracak iki ölçüm öneriniz.","Kökün ve gövdenin uzunluğu, ortamın sıcaklığı, verilen su miktarı (ikisi yeterlidir).",2,"Her uygun ölçüm 1 puandır; 'renk' gibi ölçülmeyen özellik puan alamaz.")],"P62")
