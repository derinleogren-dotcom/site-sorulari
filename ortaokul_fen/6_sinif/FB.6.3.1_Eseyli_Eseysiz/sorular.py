KOD="FB.6.3.1"; AD="Eşeyli ve eşeysiz üremeyi karşılaştırabilme"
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
                ax.barh(i,b-a,left=a,height=.56,color=g[2] if e=="Çiçek" else g[j%4],ec="#333"); ax.text((a+b)/2,i,e,ha="center",va="center",fontsize=9)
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
GEM["P01"]=("""Four equal square panels in one row, each a round microscope view of the same freshwater amoeba on a pale blue background, deliberately in mixed order. Panel 1: an amoeba stretched long with a deep pinch in the middle and one dark nucleus in each half, halves still joined. Panel 2: one single irregular amoeba with one round dark nucleus. Panel 3: two completely separate smaller amoebas, each with one nucleus. Panel 4: a slightly elongated amoeba whose single nucleus is stretched like a dumbbell, body not pinched yet. Do not add arrows showing the order.""",["K","L","M","N"])
q("süreç sıralama","görselli","kolay","KG17",
"Fen laboratuvarında su birikintisinden alınan bir damla mikroskopla izleniyor. Aynı amip art arda dört kez fotoğraflanıyor ama fotoğraflar bilgisayara karışık kaydediliyor.\n\n**Fotoğrafların çekilme sırası hangisidir?**",
["L – N – K – M","L – K – N – M","M – K – N – L","N – L – K – M"],
["Boğumlanmayı çekirdeğin uzamasından önceye koyar; oysa K'de iki ayrı çekirdek zaten vardır.","Olayı tersten okur; iki amibin birleşip tek amip olduğunu düşünür.","Çekirdeği uzamış amibi başlangıç sayar; başlangıçta çekirdek yuvarlaktır."],
"L'de tek amip ve yuvarlak tek çekirdek vardır; olay burada başlar. N'de çekirdek uzamış, K'de iki çekirdek oluşmuş ve gövde ortadan boğumlanmıştır. M'de iki ayrı amip görülür. Bu, bölünerek üremedir.","P01","amibin her fotoğraftaki çekirdek ve gövde durumu")

CIZ["P02"]=tbl(["Canlı","Yeni bireyi oluşturan ata sayısı","Üreme hücrelerinin birleşmesi","Yavruların ataya benzerliği"],[["K","1","Yok","Aynı"],["L","2","Var","Benzer ama farklı"],["M","1","Yok","Aynı"],["N","2","Var","Benzer ama farklı"]],gw=[8,17,18,19])
q("veri yorumlama","tablolu","kolay","KG3",
"Bir araştırma merkezinde dört canlının üremesi izlenmiş ve gözlemler tabloya işlenmiştir.\n\n**Tablodaki kayıtlara göre eşeysiz üreyen canlılar hangileridir?**",
["K ve M","L ve N","K ve L","M ve N"],
["Üreme hücrelerinin birleştiği canlıları seçer; birleşme eşeyli üremenin özelliğidir.","L'nin iki atadan oluştuğunu gözden kaçırır, yalnız K'nin satırına bakar.","N'de üreme hücrelerinin birleştiğini gözden kaçırır, yalnız M'nin satırına bakar."],
"Eşeysiz üremede tek ata yeterlidir, üreme hücreleri birleşmez ve yavrular atayla aynı kalıtsal özellikleri taşır. Tabloda bu üç özelliği birlikte taşıyanlar K ve M'dir. L ve N'de üreme hücreleri birleşmiştir; bunlar eşeyli ürer.","P02","K, L, M ve N'nin üreme özellikleri")

GEM["P03"]=("""Three equal panels in one row, textbook illustration style. Panel 1: a green freshwater hydra attached to a water plant, with one small complete baby hydra with tiny tentacles growing out of the side of its body like a side branch. Panel 2: a flat brown planarian worm cut crosswise into three pieces lying in a dish in the upper half, and below them three complete small planarians, each with a head with two eye spots. Panel 3: a cut leafy willow twig standing in a glass jar of water, with several white roots grown from its lower end and fresh new leaves on top.""",["1","2","3"])
q("sınıflandırma","görselli","kolay","KG8",
"Okul panosunda \"Tek atadan çoğalanlar\" köşesi hazırlanıyor. Köşeye asılacak üç resmin altına üreme türünü bildiren kartlar konacaktır.\n\n**Kartlar resimlere hangi sırayla konmalıdır?**",
["1: Tomurcuklanma, 2: Rejenerasyon, 3: Vejetatif üreme","1: Rejenerasyon, 2: Tomurcuklanma, 3: Vejetatif üreme","1: Tomurcuklanma, 2: Bölünme, 3: Rejenerasyon","1: Vejetatif üreme, 2: Rejenerasyon, 3: Tomurcuklanma"],
["Gövdeden çıkan küçük hidrayı kopan parçanın tamamlanması sanır.","Kesilen solucanı bölünen tek hücreliyle, köklenen dalı yenilenmeyle karıştırır.","Hidranın bitkiye benzeyen dallı görünüşüne aldanıp onu bitki sayar."],
"1. resimde hidranın gövdesinde bir çıkıntı büyüyüp yeni hidra olmuştur; bu tomurcuklanmadır. 2. resimde kesilen her parça eksik kısımlarını tamamlamıştır; bu rejenerasyondur. 3. resimde kesilen söğüt dalı köklenip yeni bitki olmuştur; bu vejetatif üremedir.","P03","canlıların yeni bireyi nasıl oluşturduğu")

CIZ["P04"]=venn("Eşeyli üreme","Eşeysiz üreme",["1. Üreme hücreleri birleşir","2. Yavrular atadan farklı özellik taşıyabilir"],["3. Yeni bireyler oluşur","4. Tek ata yeterlidir"],["5. Yavrular atayla aynı kalıtsal özelliktedir","6. Üreme hücreleri birleşmez"])
q("hata bulma","görselli","orta","KG4",
"Bir grup, altı kartı iki kesişen çemberden oluşan şemaya yerleştiriyor. Öğretmen yalnız bir kartın yanlış yerde olduğunu söylüyor.\n\n**Şemadaki yanlışı düzeltmek için ne yapılmalıdır?**",
["4. kart yalnız \"Eşeysiz üreme\" bölümüne alınmalıdır.","3. kart yalnız \"Eşeyli üreme\" bölümüne alınmalıdır.","2. kart ortak bölüme alınmalıdır.","6. kart ortak bölüme alınmalıdır."],
["Yeni birey oluşmasını yalnız eşeyli üremeye özgü sanır; bu iki türde de görülür.","Eşeysiz üremede de yavruların atadan farklı olacağını düşünür.","Eşeyli üremede de üreme hücrelerinin birleşmediğini sanır."],
"Ortak bölümde iki üreme türünde de görülen özellikler bulunmalıdır. Yeni birey oluşması ortaktır, ama tek atanın yeterli olması eşeysiz üremenin özelliğidir. Bu yüzden 4. kart ortak bölümden çıkarılmalıdır. Öteki kartlar doğru yerdedir.","P04","kartların şemada bulunduğu bölüm")

GEM["P05"]=("""Two equal panels in one row showing the same garden bed in side view with a cutaway of the soil. Panel 1: a large mature strawberry plant on the left with a thin horizontal runner stem lying on the soil, connected to a smaller young strawberry plant on the right that already has its own small roots in the soil. Panel 2: the same scene later; the runner stem has been cut in the middle (a clear gap, small scissors lying beside), the small plant on the right is now larger, healthy, upright with more leaves and longer roots. No fruits, no flowers, no seeds visible anywhere.""",["1. gün","20. gün"])
q("kanıt seçme","uzun şıklı","zor","KG18",
"Bir bahçıvan, çilek fidesini büyük bitkiye bağlayan gövdeyi kesiyor ve yirmi gün sonra aynı yere bakıyor. \"Fide artık başlı başına yeni bir bitkidir.\" diyor.\n\n**Bahçıvanın sözünü destekleyen en güçlü kanıt hangisidir?**",
["Fide, bağlantı kesildikten sonra kendi kökleriyle büyümeyi sürdürmüştür.","Fidenin yaprakları, büyük bitkinin yapraklarıyla aynı biçimdedir.","Fide, büyük bitkinin hemen yanındaki toprakta çıkmıştır.","Fide ile büyük bitki kesilmeden önce ince bir gövdeyle bağlıdır."],
["Aynı biçim akrabalığı gösterir ama bitkinin tek başına yaşayabildiğini göstermez.","Yakın yerde çıkması iki bitkinin birbirinden bağımsız olduğunu kanıtlamaz.","Bağlantının varlığı bağımsızlığı değil, fidenin nereden çıktığını gösterir."],
"Yeni birey olmak, atadan ayrı yaşayabilmek demektir. İkinci resimde bağlantı kesik olduğu hâlde fidenin kökleri uzamış, yaprakları artmıştır. Yaprak biçimi ve yakınlık yalnız fidenin hangi bitkiden geldiğini düşündürür. Kanıt, kesildikten sonra süren büyümedir.","P05","kesilen bağlantıdan sonra fidenin kök ve yaprak durumu")

GEM["P06"]=("""Four equal panels in one row. Each panel shows one cut piece of a brown-skinned potato lying on dark soil. Panel 1: a chunk whose skin has two clearly visible eyes with tiny sprouts. Panel 2: a peeled, smooth pale-yellow inner chunk with no skin and no eyes at all. Panel 3: a chunk with one clearly visible eye with a tiny sprout on its skin. Panel 4: a chunk with smooth brown skin but absolutely no eyes. All pieces about the same size.""",["K","L","M","N"])
q("varsayım","görselli","orta","KG5",
"Tarlasına patates dikecek bir çiftçi, yumruları dört parçaya kesiyor. Yeni patates bitkisi yalnız yumrunun \"göz\" denilen filizlenen yerinden çıkar.\n\n**Dört parça da dikilirse hangilerinden yeni bitki çıkması beklenir?**",
["K ve M","Yalnız K","K, M ve N","K, L, M ve N"],
["Yeni bitki için en az iki göz gerektiğini sanır; M'deki tek göz de yeterlidir.","Kabuğu olan her parçanın filizleneceğini düşünür; N'nin kabuğunda göz yoktur.","Yumrunun her parçasının yeni bitki vereceğini sanır, göz bilgisini kullanmaz."],
"Yeni bitki yumrudaki gözlerden gelişir. K'de iki, M'de bir göz görülür; bu iki parça filiz verebilir. L soyulmuştur, N'nin kabuğu ise gözsüzdür. Patatesin yumruyla çoğalması vejetatif üremedir.","P06","patates parçalarında göz bulunup bulunmadığı")

CIZ["P07"]=cizg([0,2,4,6,8],{"Kopan kol":[8,9,10,11,12],"Kopan yerden çıkan yeni kollar":[0,1,3,5,7]},"Süre (ay)","Uzunluk (cm)")
q("veri yorumlama","grafikli","orta","KG3",
"Bir deniz akvaryumunda, gövdesinden de parça taşıyan bir deniz yıldızı kolu ayrı bir havuza alınıyor. Kolun ve bu koldan çıkan yeni kolların uzunluğu iki ayda bir ölçülüyor.\n\n**Ölçümler hangi yargıyı destekler?**",
["Kopan parça bir yandan büyürken bir yandan eksik kollarını tamamlamıştır.","Yeni kollar, kopan kolun kısalan bölümlerinden oluşmuştur.","Yeni kollar sekizinci ayda kopan kolla aynı uzunluğa ulaşmıştır.","Kopan parça ilk dört ay boyunca hiç değişmeden kalmıştır."],
["Kopan kolun kısaldığını düşünür; kolun çizgisi 8 cm'den 12 cm'ye çıkmıştır.","Son noktaları karıştırır; yeni kollar 7 cm, kopan kol 12 cm'dir.","İlk dört ayda iki çizginin de yükseldiğini gözden kaçırır."],
"Kopan kol 8 cm'den 12 cm'ye uzamış, yeni kollar 0'dan 7 cm'ye çıkmıştır. Yani parça hem büyümüş hem eksik kısımlarını tamamlamıştır. Bu olay rejenerasyondur ve deniz yıldızında yeni bir birey oluşturabilir.","P07","kolların aylara göre uzunluğu")

CIZ["P08"]=mini([("K",[0,1,2,3],[1,2,4,8]),("L",[0,1,2,3],[1,2,3,4]),("M",[0,1,2,3],[8,4,2,1]),("N",[0,1,2,3],[1,1,1,8])],"Saat","Birey sayısı",ym=8)
q("temsil dönüştürme","grafikli","zor","KG7",
"Uygun ortamda bulunan bir tek hücreli, her saatin sonunda ikiye bölünüyor. Oluşan bireylerin hepsi de aynı biçimde bölünmeyi sürdürüyor ve hiçbiri ölmüyor.\n\n**Bu üremeyi gösteren grafik hangisidir?**",
["K","L","M","N"],
["Her saat yalnız bir bireyin bölündüğünü düşünür ve sayıyı birer artırır.","Bölünmeyi canlının küçülüp azalması olarak yorumlar.","İki saat boyunca hiç bölünme olmadığını, sonra birden çoğalma olduğunu varsayar."],
"Her saat bütün bireyler ikiye bölündüğünden sayı 1, 2, 4, 8 olur. K grafiği bu sayıları gösterir. L grafiğinde her saat yalnız bir birey eklenmiştir; bu, bireylerden yalnız birinin bölünmesi demektir.","P08","birey sayısının saatlere göre değişimi")

GEM["P09"]=("""One wide illustration of a cat family on a rug in a living room: a solid black mother cat with short fur on the left, a solid orange long-haired father cat on the right, and between them four kittens: one solid black short-haired, one orange long-haired, one black-and-orange patched short-haired, one black long-haired. All kittens clearly visible, sitting. No text.""",[])
q("neden-sonuç","görselli","kolay","KG17",
"Komşusunun evine giden Beril, anne kediyi, baba kediyi ve dört yavruyu yan yana görüyor. Yavruların tüylerinin birbirine benzemediğini fark ediyor.\n\n**Yavruların tüy rengi ve uzunluğundaki bu farklılığın nedeni hangisidir?**",
["Yavruların özelliklerini iki atadan farklı biçimlerde alması","Yavruların tek bir atadan bölünerek oluşması","Yavruların aynı evde, aynı besinle büyümesi","Yavruların anne kedinin tüylerinden tomurcuklanması"],
["Bölünmede yavrular atayla aynı olur; kedilerde böyle bir üreme görülmez.","Aynı ortam farklılığın değil, olsa olsa benzerliğin nedeni olabilir.","Tomurcuklanmayı memelilere taşır; bu üremede yavru atayla aynı olurdu."],
"Anne kısa siyah, baba uzun turuncu tüylüdür. Yavrularda bu özellikler farklı birleşimlerle görülür: biri siyah ve uzun, biri iki renkli ve kısa tüylüdür. Kediler eşeyli ürer; yavru iki atanın özelliklerini taşır ve kardeşler birbirinden farklı olabilir.","P09","anne, baba ve yavruların tüy rengi ile uzunluğu")

GEM["P10"]=("""Three equal panels in one row showing a child's hands with green modelling clay on a white table. Panel 1: one large round ball of green clay with a small bump just starting on its upper right side. Panel 2: the same large ball, the bump has grown into a clearly smaller ball still attached by a thin neck. Panel 3: the large ball and the much smaller ball are separate, lying side by side; the large ball is almost its original size.""",["1","2","3"])
q("model-benzetme","görselli","kolay","KG12",
"Oğuz, oyun hamuruyla bir üreme türünü üç aşamada modelliyor. Modelini sınıfa gösterip arkadaşlarından türü tahmin etmelerini istiyor.\n\n**Oğuz'un modeli hangi üreme türünü gösterir?**",
["Tomurcuklanma","Bölünme","Rejenerasyon","Eşeyli üreme"],
["Bölünmede ata iki eş parçaya ayrılır; modelde büyük top yerinde kalmıştır.","Modelde kopmuş ve eksik kısmını tamamlayan bir parça yoktur.","Modelde iki ayrı atadan gelen hücrelerin birleşmesi gösterilmemiştir."],
"Modelde büyük topun üzerinde bir çıkıntı oluşur, büyür ve sonunda küçük bir top olarak ayrılır. Ata yerinde ve neredeyse aynı büyüklükte kalır. Bu, tomurcuklanmadır. Bölünmede ise ata iki eş parçaya ayrılır ve eski hâliyle kalmaz.","P10","hamur topların büyüklüğü ve ayrılma biçimi")

q("model-benzetme","uzun şıklı","orta","KG12",
"Bir öğretmen iki üreme türünü anlatmak için iki örnek veriyor: \"Bir sayfanın fotokopisini çekmek\" ve \"iki ayrı boyayı karıştırıp yeni bir ton elde etmek\".\n\n**Bu örnekler üreme türleriyle nasıl eşleşir?**",
["Fotokopi eşeysiz üremeyi anlatır, çünkü oluşan sayfa kaynağının aynısıdır.","Fotokopi eşeyli üremeyi anlatır, çünkü sonuçta iki sayfa bulunur.","Boya karışımı eşeysiz üremeyi anlatır, çünkü oluşan ton tektir.","Boya karışımı eşeysiz üremeyi anlatır, çünkü ton boyalardan farklıdır."],
["Sonuçtaki sayfa sayısını ata sayısı sanır; kaynak sayfa tektir.","Sonucun tek olmasına bakar; oysa karışıma iki ayrı boya katılmıştır.","Farklılık doğru gözlenmiştir ama farklılık eşeysiz üremenin özelliği değildir."],
"Fotokopide tek kaynak vardır ve sonuç onun aynısıdır; bu eşeysiz üremeye benzer. Boya karışımında iki kaynak birleşir ve ikisinden de farklı bir sonuç çıkar; bu eşeyli üremeye benzer. Karşılaştırmada kaynak sayısına ve sonucun kaynağa benzerliğine bakılır.")

CIZ["P12"]=tbl(["Yöntem","İlk meyve","Meyvenin tadı","Bahçıvanın işi"],[["Tohum ekme","6. yıl","Atadan farklı olabilir","Az"],["Dal dikme","3. yıl","Atayla aynı","Az"],["Kökten çıkan sürgünü ayırma","4. yıl","Atayla aynı","Çok"],["Başka bahçeden fide alma","2. yıl","Bilinmiyor","Az"]],gw=[17,9,16,12])
q("karar verme","tablolu","orta","KG8",
"Bir incir ağacının meyvesini çok beğenen bahçıvan üç koşul koyuyor: Yeni ağaçlar aynı tatta incir vermeli, ilk meyve en geç 4. yılda alınmalı ve iş az olmalıdır.\n\n**Tabloya göre bahçıvan hangi yöntemi seçmelidir?**",
["Dal dikme","Tohum ekme","Kökten çıkan sürgünü ayırma","Başka bahçeden fide alma"],
["Yalnız işin az olmasına bakar; ilk meyve 6. yıldadır ve tat değişebilir.","Tat ve yıl koşulunu sağlar ama işi çoktur; üçüncü koşulu atlar.","En erken meyveyi seçer; tadın bilinmediğini gözden kaçırır."],
"Tat koşulunu dal dikme ve sürgün ayırma sağlar. İkisi de en geç 4. yılda meyve verir ama sürgün ayırmanın işi çoktur. Üç koşulu birden sağlayan dal dikmedir. Dal dikme vejetatif üremedir; bu yüzden yeni ağaç atayla aynı özelliktedir.","P12","yöntemlerin süre, tat ve iş özellikleri")

CIZ["P13"]=agac(["Üreme hücreleri birleşir.","Yavrular atalarının tıpatıp aynısıdır.","Ata iki eş parçaya ayrılarak çoğalır."],"KLMN")
q("dallanmış ağaç","görselli","orta","KG15",
"Bir öğrenci hidranın tomurcuklanarak üremesini düşünüyor. Her kutudaki yargı bu üreme için doğruysa D, yanlışsa Y yolundan ilerliyor.\n\n**Öğrenci hata yapmazsa hangi çıkışa ulaşır?**",
["N","M","L","K"],
["İlk adımı doğru geçer ama tomurcuklanmayı ikiye bölünmeyle karıştırır.","Hidrada üreme hücrelerinin birleştiğini kabul edip ilk adımda D yoluna gider.","İlk yargıya da ikinci yargıya da doğru diyerek hep D yolunu izler."],
"Tomurcuklanma eşeysizdir; üreme hücreleri birleşmez, ilk kutuda Y yoluna gidilir. Alttaki kutuda \"Ata iki eş parçaya ayrılır.\" yargısı vardır. Bu, bölünmenin özelliğidir; tomurcuklanmada ata yerinde kalır. Yine Y yolu izlenir ve N çıkışına ulaşılır.","P13","kutulardaki yargılar ile çıkışların yeri")

q("doğru-yanlış dizisi","bağlam","kolay","KG2",
"Bir öğrenci defterine üç cümle yazıyor ve arkadaşından her birine D ya da Y koymasını istiyor.\n(…) Eşeyli üremede yavru iki atadan özellik alır.\n(…) Eşeysiz üremede de yeni birey oluşur.\n(…) Tek hücreli canlılar üreyemez.\n\n**Cümlelerin yanına sırasıyla ne yazılmalıdır?**",
["D – D – Y","D – Y – Y","Y – D – D","D – D – D"],
["Eşeysiz üremenin yeni birey oluşturmadığını sanır.","Yavrunun yalnız anneden özellik aldığını, tek hücrelilerin üremediğini düşünür.","Amip gibi tek hücrelilerin bölünerek ürediğini unutur."],
"Birinci cümle doğrudur; eşeyli üremede iki atanın özellikleri yavruya geçer. İkinci cümle doğrudur; iki üreme türünde de yeni birey oluşur. Üçüncü cümle yanlıştır; amip gibi tek hücreli canlılar bölünerek ürer.")

GEM["P15"]=("""Two equal panels in one row. Panel 1: a green-brown lizard on a stone wall in side view; its tail has regrown, the last part of the tail is slightly lighter in colour than the rest; only ONE lizard, no loose tail anywhere. Panel 2: underwater sandy sea floor with TWO complete orange starfish side by side, one with four long arms and one short growing arm, the other with one long arm and four short growing arms (it has grown from a single detached arm). No text.""",["1. Kuyruğu kopan kertenkele","2. Kolu kopan deniz yıldızı"])
q("genellemeyi sınama","görselli","zor","KG10",
"Bir öğrenci \"Kopan kısmını yenileyen her canlı böylece üremiş olur.\" diyor. Öğretmen, iki canlının yenilenme bittikten sonraki resimlerini gösteriyor.\n\n**Öğrencinin genellemesi için ne söylenebilir?**",
["Yanlıştır; kertenkelede yenilenme olmuş ama yeni birey oluşmamıştır.","Yanlıştır; deniz yıldızında yenilenme olmuş ama yeni birey oluşmamıştır.","Doğrudur; iki canlı da kopan kısmının yerine yenisini yapmıştır.","Doğrudur; iki canlıda da birey sayısı ikiye çıkmıştır."],
["İkinci resimdeki iki ayrı deniz yıldızını görmez; burada birey sayısı artmıştır.","Yenilenmeyi üreme ile bir tutar; üreme için yeni birey gerekir.","Birinci resimde de iki canlı olduğunu sanır; orada tek kertenkele vardır."],
"Üremede yeni birey oluşur. Kertenkele yalnız kuyruğunu yenilemiştir; resimde hâlâ tek kertenkele vardır. Deniz yıldızında ise kopan kol da tam bir canlı olmuş, birey sayısı ikiye çıkmıştır. Kertenkele örneği \"her canlı\" diyen genellemeyi çürütür.","P15","yenilenmeden sonra kaç birey bulunduğu")

CIZ["P16"]=cub(["1. tarla","2. tarla"],{"Hastalıktan önce":[100,100],"Hastalıktan sonra":[8,64]},"Bitki sayısı")
q("veri yorumlama","grafikli","orta","KG6",
"Aynı bitkinin yetiştirildiği iki tarlaya aynı hastalık bulaşıyor. Tarlalardan biri tek bir bitkiden alınan dallarla, öteki tohumla kurulmuştur. İki tarlanın toprağı ve bakımı aynıdır.\n\n**Grafiğe göre tohumla kurulan tarla ve gerekçesi hangisidir?**",
["2. tarla; bitkiler birbirinden farklı olduğu için bir bölümü dayanmıştır.","1. tarla; bitkiler birbirinden farklı olduğu için çoğu hastalanmıştır.","2. tarla; bitkiler birbirinin aynısı olduğu için hepsi korunmuştur.","1. tarla; tohumdan çıkan bitkiler hastalığa hiç yakalanmamıştır."],
["Farklılığın dayanıksızlık getirdiğini düşünür; farklılık bazı bitkileri korur.","Doğru tarlayı seçer ama tohumla üremenin aynı bitkiler verdiğini sanır.","1. tarlada 100 bitkiden yalnız 8'inin kaldığını dikkate almaz."],
"Tohum, bitkilerde eşeyli üreme ürünüdür; bitkiler birbirinden farklı özellikler taşır ve bazıları hastalığa dayanabilir. 2. tarlada 64 bitki kalmıştır. 1. tarlada yalnız 8 bitki kalması, bitkilerin aynı özellikte olduğunu düşündürür.","P16","hastalıktan sonra kalan bitki sayıları")

CIZ["P17"]=tbl(["Düzenek","Çoğaltma","Toprak","Günlük su"],[["1","Dal dikme","Bahçe toprağı","100 mL"],["2","Tohum ekme","Bahçe toprağı","100 mL"],["3","Dal dikme","Kum","50 mL"],["4","Tohum ekme","Kum","100 mL"]],gw=[10,14,15,12])
q("deney tasarımı","tablolu","orta","KG11",
"Sardunya yetiştiren bir grup, \"Dalla çoğaltılan bitki mi, tohumla çoğaltılan bitki mi daha önce çiçek açar?\" sorusunu araştırıyor. Bunun için dört düzenek düşünüyor.\n\n**Grubun sorusunu yanıtlamak için hangi iki düzenek karşılaştırılmalıdır?**",
["1 ve 2","1 ve 3","2 ve 4","3 ve 4"],
["İkisi de dal dikmedir; araştırılan çoğaltma yolu değişmemiştir.","İkisi de tohum ekmedir; burada yalnız toprağın etkisi görülür.","Çoğaltma yolu farklıdır ama su miktarı da değişmiştir."],
"Yalnız çoğaltma yolu farklı, öteki koşullar aynı olmalıdır. 1 ve 2'de toprak ve su aynıdır; biri dalla, öteki tohumla çoğaltılmıştır. 3 ve 4'te çoğaltma yolu ile birlikte su da değiştiği için sonuç yorumlanamaz.","P17","düzeneklerin çoğaltma yolu, toprak ve su bilgileri")

q("bilgi yeterliliği","uzun şıklı","zor","KG9",
"Balkonda iki saksı menekşe vardır. Saksılardan birindeki bitki yaprakla, ötekindeki bitki tohumla çoğaltılmıştır ama etiketler düşmüştür. İki bitkinin atası da hâlâ yaşamaktadır.\n\n**Yaprakla çoğaltılan bitkiyi bulmaya en çok hangi bilgi yardım eder?**",
["Bitkilerin özelliklerinin atadaki özelliklerle aynı olup olmadığı","Bitkilerin bulunduğu saksıların büyüklüğünün aynı olup olmadığı","Bitkilerin son bir haftada aldığı su miktarının aynı olup olmadığı","Bitkilerin pencereye uzaklığının birbiriyle aynı olup olmadığı"],
["Saksı büyüklüğü bitkinin nasıl çoğaltıldığı hakkında bilgi vermez.","Su miktarı büyümeyi etkiler ama üreme türünü göstermez.","Pencereye uzaklık alınan ışığı değiştirir, atayla benzerliği açıklamaz."],
"Yaprakla çoğaltma eşeysizdir; yeni bitki atasıyla aynı kalıtsal özellikleri taşır. Tohumla çoğalan bitki ise atadan farklı özellikler gösterebilir. Bu yüzden çiçek rengi ve biçimi gibi özellikler atayla karşılaştırılır. Saksı, su ve ışık bitkinin bakımıyla ilgilidir.")

GEM["P19"]=("""One wide greenhouse illustration: a long bench with six identical flowerpots in a row, each with a plant that looks exactly the same: same deep-purple flower colour, same white edge on petals, same heart-shaped leaves, same height. To the left on a separate small table a larger older plant with the same purple flowers with white edges and heart-shaped leaves. No people, no seed packets, no cut stems, no text.""",[])
q("varsayım","görselli","orta","KG6",
"Bir çiçekçi, soldaki yaşlı bitkiyi çoğaltarak raftaki altı saksıyı elde ettiğini söylüyor ama yöntemi açıklamıyor.\n\n**Bitkilerin görünüşüne göre çiçekçi büyük olasılıkla ne yapmıştır?**",
["Yaşlı bitkiden aldığı gövde parçalarını köklendirmiştir.","Yaşlı bitkiyle başka renkte bir bitkinin tohumlarını ekmiştir.","Altı ayrı renkte bitkinin tohumlarını saksılara paylaştırmıştır.","Yaşlı bitkinin çiçek tozunu farklı bitkilere taşımıştır."],
["Farklı renkte iki atadan gelen tohumların aynı bitkiler vermesini bekler.","Raftaki bitkilerin hepsinin aynı renkte olduğunu gözden kaçırır.","Çiçek tozu taşınınca eşeyli üreme olur; yavrularda farklılık beklenir."],
"Raftaki altı bitki hem birbirinin hem yaşlı bitkinin aynısıdır. Bu benzerlik eşeysiz üremeyi düşündürür. Gövde parçasını köklendirmek vejetatif üremedir. Öteki yollarda eşeyli üreme vardır; altı bitkinin hepsinin aynı olması beklenmez.","P19","bitkilerin çiçek, yaprak ve boy benzerliği")

GEM["P20"]=("""One detailed close-up illustration of a kalanchoe (mother-of-thousands) leaf: a thick green toothed leaf, along its edges a row of about eight tiny plantlets each with two small round leaves and hair-thin roots; below the leaf, on dark soil, three fallen plantlets already rooted and growing. No flowers, no seeds visible.""",[])
q("çıkarım yapma","görselli","kolay","KG3",
"Çiçek meraklısı bir öğretmen, evindeki kalanşo bitkisinin yaprağını büyüteçle inceleyip gördüklerini öğrencilerine çiziyor.\n\n**Çizimden kalanşonun üremesiyle ilgili hangi sonuç çıkarılır?**",
["Yaprak kenarında oluşan yavrular düşünce yeni bitki olabilir.","Yaprak kenarında oluşan tohumlar düşünce çimlenmeye başlar.","Yavru bitkiler iki ayrı yaprağın birleşmesiyle oluşur.","Yavru bitkiler kökleri olmadığı için toprakta yaşayamaz."],
["Kenardaki yapıları tohum sanır; çizimde yaprağı ve kökü olan yavrular vardır.","İki yaprağın birleştiğini düşünür; çizimde tek yaprak görülür.","Toprağa düşen yavruların köklendiğini gözden kaçırır."],
"Yaprağın kenarında küçük yaprakları ve ince kökleri olan yavru bitkiler vardır. Toprağa düşen üç yavru köklenip büyümüştür. Yeni bitkiler tek bir atanın yaprağından oluştuğu için bu, vejetatif üremedir.","P20","yaprak kenarındaki ve topraktaki yavruların yapısı")

CIZ["P21"]=cizelge([("Tohumla",[(0,1,"Çimlenme"),(1,5,"Yalnız yaprak"),(5,6,"Çiçek")]),("Soğanla",[(0,.5,""),(.5,1.5,"Çiçek")])],"Yıl",[0,1,2,3,4,5,6],gen=(5.8,2.0))
q("karşılaştırma","grafikli","kolay","KG1",
"Lale yetiştiren bir üretici, tohumla ve soğanla çoğalttığı lalelerin çiçek açana kadar geçirdiği süreyi çizelgeye işliyor. Kısa boş bölüm soğanın köklenmesini gösterir.\n\n**Çizelgeye göre soğanla üretimin yararı hangisidir?**",
["Çiçek açan bitkiyi yaklaşık dört buçuk yıl önce elde etmek","Çiçek açan bitkiyi yaklaşık yarım yıl önce elde etmek","Çiçeklerin yaklaşık beş yıl boyunca açık kalmasını sağlamak","Bitkinin çiçekten önce daha uzun süre yaprak vermesini sağlamak"],
["Yalnız soğanın köklenme süresini okur; iki yöntem arasındaki farkı bulmaz.","Tohumla üretimin çiçeklenme yılını çiçeğin açık kaldığı süre sanır.","İki satırı karıştırır; uzun yaprak dönemi tohumla üretimdedir."],
"Tohumla çoğaltılan lale 5. yılın sonunda, soğanla çoğaltılan lale 0,5. yılda çiçek açmaya başlar. Arada 4,5 yıl vardır. Soğanla üretim vejetatif üremedir ve çiçekçi için çok zaman kazandırır.","P21","iki yöntemde çiçeklenmenin başladığı zaman")

GEM["P22"]=("""Two equal panels in one row, each a round microscope view on a pale background. Panel 1: a slipper-shaped paramecium pinched across the middle into two halves of exactly equal size, still joined. Panel 2: an oval yeast cell with one small round bud, about one third of its size, attached to its upper side. No arrows, no text.""",["Terliksi hayvan","Maya mantarı"])
q("karşılaştırma","görselli","zor","KG1",
"Hamur işleri atölyesinde maya, havuz suyunda terliksi hayvan inceleniyor. İkisi de tek hücrelidir ve çoğalmaları sırasında çizilmiştir.\n\n**İki üreme arasındaki fark hangisidir?**",
["Terliksi hayvan iki eş parçaya ayrılır, mayada küçük bir çıkıntı büyür.","Terliksi hayvanda iki ata gerekir, mayada tek ata yeterli olur.","Terliksi hayvanda yavru ataya benzemez, mayada yavru ataya benzer.","Terliksi hayvan kopan ucunu yeniler, maya iki eş parçaya ayrılır."],
["Boğumlanan tek canlıyı birleşen iki canlı sanır.","İki üreme de eşeysizdir; yavrular atayla aynı özellikleri taşır.","Boğumlanmayı yenilenme sanır, mayadaki küçük çıkıntıyı eş parça gibi okur."],
"Terliksi hayvan ortadan boğumlanmıştır ve iki parça eş büyüklüktedir; bu bölünmedir. Mayada atanın üzerinde çok daha küçük bir çıkıntı vardır; bu tomurcuklanmadır. İkisi de eşeysizdir, tek ata yeterlidir ve yavrular atayla aynıdır.","P22","oluşan parçaların büyüklüğü ve konumu")

q("neden-sonuç","bağlam","orta","KG5",
"Bir çiftçi, tarlasındaki ayrık otlarını çapayla küçük parçalara ayırıp toprağın içinde bırakıyor. Ayrık otunun toprak altındaki gövdesinin her parçası yeni sürgün verebilir.\n\n**Birkaç hafta sonra tarlada hangi sonuçla karşılaşılması beklenir?**",
["Parçalardan yeni otlar çıkar ve ot sayısı artar.","Parçalar tohuma dönüşür ve otlar gelecek yıl çıkar.","Parçalar birleşir ve tek, büyük bir ot oluşur.","Parçalar kurur ve tarladaki ot sayısı azalır."],
["Gövde parçasının tohum olduğunu sanır; tohum çiçekten oluşur.","Yenilenmeyi parçaların yapışması gibi düşünür.","Kesilen bitkinin hep öleceğini varsayar, verilen bilgiyi kullanmaz."],
"Metinde her gövde parçasının sürgün verebildiği söylenir. Çapa bir otu çok sayıda parçaya ayırmıştır; her parça yeni bir ot olabilir. Bu vejetatif üremedir. Bu nedenle çiftçinin parçaları tarladan toplaması gerekir.")

CIZ["P24"]=akis([(5,5.2,"Üreme",12,"#fff2cc"),(2.3,3.7,"Eşeyli üreme",16),(7.7,3.7,"Eşeysiz üreme",16),(.95,1.6,"İki atadan özellik alma",11),(3.7,1.6,"Yavruların atayla aynı olması",12),(6.4,1.6,"Tek atanın yetmesi",11),(9.05,1.6,"Tomurcuk- lanma",11)],
[((4.4,4.9),(2.9,4.1),"1"),((5.6,4.9),(7.1,4.1),"2"),((2.0,3.3),(1.2,2.3),"3"),((2.7,3.3),(3.5,2.4),"4"),((7.4,3.3),(6.6,2.3),"5"),((8.0,3.3),(8.8,2.2),"6")],(-.3,10.3),(.7,5.7),(5.8,3.1))
q("hata bulma","görselli","orta","KG4",
"Bir öğrenci üreme konusunu özetlemek için kavram haritası çiziyor. Haritadaki oklar numaralanmıştır ve oklardan yalnız biri yanlış yere gitmektedir.\n\n**Haritayı düzeltmek için ne yapılmalıdır?**",
["4 numaralı ok \"Eşeysiz üreme\" kutusundan çıkmalıdır.","3 numaralı ok \"Eşeysiz üreme\" kutusundan çıkmalıdır.","5 numaralı ok \"Eşeyli üreme\" kutusundan çıkmalıdır.","6 numaralı ok \"Eşeyli üreme\" kutusundan çıkmalıdır."],
["İki atadan özellik almanın eşeysiz üremede olduğunu sanır.","Eşeyli üremede de tek atanın yeterli olduğunu düşünür.","Tomurcuklanmayı eşeyli üreme sayar; burada üreme hücreleri birleşmez."],
"Yavruların atayla aynı olması eşeysiz üremenin özelliğidir. Haritada 4 numaralı ok bu özelliği eşeyli üremeye bağlamıştır. Eşeyli üremede yavru iki atadan özellik alır ve onlardan farklı olabilir. Öteki oklar doğrudur.","P24","okların hangi kutuları bağladığı")

q("olumsuz kök","bağlam","kolay","KG2",
"Fen dersinde bir grup, kedinin üremesi ile hidranın tomurcuklanmasını karşılaştırıp ortak yönlerini listeliyor.\n\n**Aşağıdakilerden hangisi bu listede <u>yer alamaz</u>?**",
["Yavrular atalarının tıpatıp aynısıdır.","Üreme sonunda yeni bireyler oluşur.","Türün devam etmesi sağlanır.","Yavru, atasının türünden bir canlıdır."],
["Yeni bireyin yalnız kedide oluştuğunu sanır; tomurcuk da yeni bireydir.","Tür devamının yalnız eşeyli üremeyle olduğunu düşünür.","Tomurcuktan çıkan hidranın başka bir tür olacağını sanır."],
"Kedi eşeyli, hidra tomurcuklanarak eşeysiz ürer. İkisinde de yeni birey oluşur, tür devam eder ve yavru aynı türdendir. Yavruların atanın aynısı olması yalnız hidradaki eşeysiz üremede görülür; kedi yavruları atalarından farklı olabilir.")
GEM["P26"]=("""Three equal panels in one row about a rose bush. Panel 1: a hand with pruning shears cutting a leafy green stem from a rose bush with deep-pink flowers. Panel 2: the cut stem planted upright in a small pot of moist soil, with a cutaway showing several new white roots at its lower end. Panel 3: a small young rose bush in a larger pot with one flower of exactly the same deep-pink colour and shape. No seeds, no insects, no text.""",["1","2","3"])
q("öncüllü çıkarım","öncüllü","kolay","KG3",
"Bir park görevlisi, gül fidanı üretirken yaptığı işi üç fotoğrafla belgeliyor.\n\n**Bu üretimle ilgili**\nI. Yeni fidan tek bir atadan oluşmuştur.\nII. Yeni fidan üreme hücrelerinin birleşmesiyle oluşmuştur.\nIII. Yeni fidanın çiçeği atasının çiçeğiyle aynıdır.\n\n**yargılarından hangileri fotoğraflara uygundur?**",
["I ve III","Yalnız I","I ve II","II ve III"],
["Son fotoğraftaki çiçeğin ata bitkinin çiçeğiyle aynı renkte olduğunu görmez.","Her yeni bitkinin üreme hücrelerinden oluştuğunu sanır; burada dal köklenmiştir.","Fidanı tohumdan çıkmış sayar ve tek ata olduğunu gözden kaçırır."],
"I doğrudur: dal tek bir gül ağacından alınmıştır. II yanlıştır: kesilen dal köklenmiştir, üreme hücreleri birleşmemiştir. III doğrudur: yeni fidanın çiçeği ata bitkininkiyle aynı renk ve biçimdedir. Bu, vejetatif üremedir.","P26","fidanın nasıl üretildiği ve çiçeğinin rengi")

CIZ["P27"]=tbl(["Bahçe","Fidelerin kaynağı","Çeşit sayısı","Hastalıktan sonra kalan fide"],[["Kuzey","Tek bir muz bitkisi","1","100'de 3"],["Güney","Tek bir muz bitkisi","1","100'de 97"],["Batı","Beş farklı muz bitkisi","5","100'de 61"]],gw=[8,17,9,17])
q("öncüllü çıkarım","öncüllü","zor","KG15",
"Muz fidesi genellikle bitkinin kökünden çıkan sürgünlerle üretilir. Böyle üretilen fideler atalarıyla aynı özellikleri taşır. Üç bahçeye aynı hastalık bulaşıyor ve kalan fideler sayılıyor.\n\n**Bu bilgilere göre**\nI. Kuzey'in ata bitkisi bu hastalığa dayanıksızdır.\nII. Tek atadan üretilen fideler her zaman hastalığa yakalanır.\nIII. Çeşit sayısının artması, fidelerin bir bölümünün kalma olasılığını artırır.\n\n**çıkarımlarından hangileri yapılabilir?**",
["I ve III","Yalnız III","I ve II","II ve III"],
["Kuzey'de fidelerin atayla aynı özellikte olduğu bilgisini kullanmaz.","Güney'de tek atadan gelen fidelerin çoğunun kaldığını gözden kaçırır.","Güney örneğini atlar; Kuzey'in sonucundan ata için çıkarım yapmaz."],
"Kuzey'de fideler atanın aynısıdır ve neredeyse hepsi ölmüştür; ata da dayanıksızdır, I yapılabilir. Güney'de de tek ata vardır ama 97 fide kalmıştır; II yanlıştır. Batı'da farklı çeşitlerin bir bölümü dayanmıştır; çeşitlilik bütün fideleri birden yitirme tehlikesini azaltır, III yapılabilir.","P27","bahçelerdeki çeşit sayısı ve kalan fideler")

CIZ["P28"]=tbl(["Canlı","Bir yılda oluşan yavru","Üreme hücresi birleşir mi?"],[["Morina balığı","Yaklaşık 4 000 000","Evet"],["Hidra","Yaklaşık 60","Hayır"],["Fil","0 ya da 1","Evet"],["Çilek","Yaklaşık 30 fide","Hayır"]],gw=[13,19,18])
q("genellemeyi sınama","tablolu","zor","KG10",
"Sınıf tartışmasında bir öğrenci \"Bir yılda en çok yavrusu olan canlı eşeysiz ürüyordur.\" diyor. Arkadaşı yaklaşık sayıların bulunduğu bir tablo getiriyor. Çileğin yalnız sürünücü gövdeyle çoğalması yazılmıştır.\n\n**Tablodaki hangi canlı bu sözü çürütür?**",
["Morina balığı","Hidra","Fil","Çilek"],
["Hidra çok yavru vermese de eşeysiz ürer; sözü çürüten örnek değildir.","Fil eşeyli ürer ama yavrusu çok azdır; sözün koşuluna uymaz.","Çileğin yavruları eşeysiz oluşmuştur; bu örnek sözle çelişmez."],
"Sözü çürütmek için en çok yavrusu olan ama eşeysiz üremeyen bir canlı gerekir. Morina balığının yaklaşık 4 000 000 yavrusu olur ve üreme hücreleri birleşir; yani eşeyli ürer. Demek ki yavru sayısına bakarak üreme türü belirlenemez.","P28","canlıların yavru sayısı ve üreme hücresi bilgisi")

CIZ["P29"]=cizg([0,1,2,3,4],{"Su mercimeği":[5,12,28,55,90]},"Hafta","Kaplanan su yüzeyi (%)",ym=100)
q("neden-sonuç","grafikli","orta","KG17",
"Su mercimeği, göletlerde yüzen küçük bir bitkidir. Gövdesinden çıkan yavrular ayrılıp yeni bitki olur. Bir köyde göletin ne kadarının bitkiyle kaplandığı dört hafta izleniyor.\n\n**Grafikteki artışı en iyi hangi açıklama karşılar?**",
["Her yavru kısa sürede yeni yavrular verdiği için kaplanan alan hızla büyümüştür.","Bitkiler her hafta eşit sayıda yavru verdiği için alan eşit miktarda artmıştır.","Bitkiler iki ata bulmak zorunda olduğu için alan haftalarca aynı kalmıştır.","Yavrular atadan çok büyük olduğu için alan ilk hafta tamamen dolmuştur."],
["Haftalık artışları karşılaştırmaz; artış 7, 16, 27 ve 35 puandır, eşit değildir.","Yavrular tek atadan ayrılır; grafikte de alan her hafta artmıştır.","İlk hafta sonunda yüzeyin yalnız %12'sinin kaplandığını okumaz."],
"Kaplanan alan 5, 12, 28, 55 ve 90 olmuştur; artış her hafta büyümektedir. Yeni oluşan yavrular da kısa sürede yavru verdiği için bitki sayısı gittikçe daha hızlı artar. Tek atanın yetmesi eşeysiz üremeyi hızlı yapar.","P29","kaplanan su yüzeyinin haftalık değişimi")

GEM["P30"]=("""One wide illustration on a wooden kitchen board: a large knobbly beige ginger rhizome lying horizontally; from two of its knobs short green pointed shoots are growing upward and a few thin roots hang below. Next to it, at right, a flowerpot in cutaway view: a small cut piece of the same ginger is buried in soil and one green leafy stem has grown from it. No flowers, no seeds, no text.""",[])
q("çıkarım yapma","görselli","kolay","KG15",
"Mutfakta unutulan bir zencefil parçası filizleniyor. Eylem, bir dilimini saksıya gömüyor ve sonucu fotoğraflıyor. Zencefil, bitkinin toprak altındaki gövdesidir.\n\n**Fotoğraf ve verilen bilgi birlikte neyi gösterir?**",
["Zencefil, gövdesinden vejetatif olarak çoğalabilir.","Zencefil, tohumları toprağa gömülünce çoğalabilir.","Zencefil, iki parçası birleşince çoğalabilir.","Zencefil, yapraklarının köklenmesiyle çoğalabilir."],
["Saksıya gömülen dilimi tohum sanır; metinde gövde olduğu söylenir.","Saksıda tek dilimden bitki çıktığını gözden kaçırır.","Köklenen kısmın yaprak değil gövde parçası olduğunu ayırt etmez."],
"Saksıya gömülen zencefil diliminden yeşil bir bitki çıkmıştır. Metinde zencefilin toprak altı gövdesi olduğu yazılıdır. Bitkinin gövde gibi bir bölümünden yeni bitki oluşması vejetatif üremedir; burada tohum ve iki ata yoktur.","P30","saksıdaki dilimden yeni bitki çıktığı")

CIZ["P31"]=defter("Planarya deneyi – 14 günlük kayıt",["1. adım: Bir planaryayı enine üç parçaya ayırdım, parçaları temiz suya koydum.","2. adım: 14. günde kapta üç küçük ama tam planarya saydım.","3. adım: Parçalar eksik kısımlarını tamamladığı için bu olay rejenerasyondur.","4. adım: Üç planarya olduğuna göre her birinin ayrı bir atası vardır.","5. adım: Bu nedenle olay eşeyli üremedir."])
q("hata bulma","görselli","zor","KG4",
"Deneylerini düzenli kaydeden bir öğrenci, planarya adlı yassı solucanla ilgili notlarını öğretmenine gösteriyor. Öğretmen gözlemlerin doğru olduğunu ama düşünme zincirinin bir yerde koptuğunu söylüyor.\n\n**Kayıttaki ilk hatalı adım hangisidir?**",
["4. adım","2. adım","3. adım","5. adım"],
["Üç parçadan üç planarya çıkmasını olanaksız sanır; planarya eksik kısmını tamamlar.","Olayın adını yanlış bulur; eksik kısmı tamamlama rejenerasyondur.","5. adım da yanlıştır ama bu yanlışlık bir önceki adımdan kaynaklanır."],
"Üç planarya da aynı solucanın parçalarından oluşmuştur; hepsinin tek bir atası vardır. 4. adımda her birine ayrı ata düşünülmüştür ve hata burada başlar. 5. adımdaki \"eşeyli üreme\" sonucu bu hatanın devamıdır. Olay eşeysiz üremedir.","P31","öğrencinin adım adım yazdığı gözlem ve yorumlar")

CIZ["P32"]=tbl(["Canlı","Ata sayısı","Yavrunun ataya benzerliği"],[["1","1","Tıpatıp aynı"],["2","2","Benzer, farklı yönleri var"],["3","Okunmuyor","Tıpatıp aynı"],["4","1","Tıpatıp aynı"],["5","2","Okunmuyor"]],gw=[8,14,24])
q("bilgi yeterliliği","tablolu","zor","KG13",
"Bir müzenin eski gözlem defterinde beş canlının üremesi yazılıdır ama bazı yerler ıslandığı için okunmuyor. Araştırmacı, iki ata bilgisini üreme hücrelerinin birleştiği durumlar için kullanmıştır.\n\n**Eldeki bilgilerle kaç canlının eşeysiz ürediği söylenebilir?**",
["3","1","2","4"],
["Yalnız ilk satıra bakar; öteki satırlardaki aynı özellikleri taramaz.","3 numarada ata sayısı okunmadığı için onu saymaz; yavrunun aynı olması yeterli ipucudur.","5 numarayı da ekler; iki atası olan bu canlı eşeyli ürer."],
"1 ve 4 numarada tek ata vardır, yavrular aynıdır. 3 numarada ata sayısı okunmuyor ama yavru atanın tıpatıp aynısıdır; bu, eşeysiz üremenin özelliğidir. 2 ve 5 numarada iki ata vardır, bunlar eşeyli ürer. Toplam 3 canlı bulunur.","P32","okunabilen ata sayısı ve benzerlik bilgileri")

q("kural çıkarma","bağlam","orta","KG14",
"Bir öğretmen üç örnek veriyor: Söğüt dalı suda köklenip yeni söğüt olur. Begonya yaprağı toprakta köklenip yeni begonya olur. Yer elmasının toprak altı gövdesi filizlenip yeni bitki olur.\n\n**Aynı kurala uyan dördüncü örnek hangisidir?**",
["Sarımsağın bir dişi dikilince yeni sarımsak çıkması","Ayçiçeği çekirdeği ekilince yeni ayçiçeği çıkması","Bezelye tanesi ekilince yeni bezelye bitkisi çıkması","Kiraz çekirdeği ekilince yeni kiraz fidanı çıkması"],
["Çekirdeği bitkinin gövdesi gibi düşünür; ayçiçeği çekirdeğinde tohum bulunur.","Bezelye tanesinin tohum olduğunu unutur; tohum eşeyli üreme ürünüdür.","Kiraz çekirdeğini dal ya da yaprak gibi bir bitki bölümü sayar."],
"Üç örnekte yeni bitki dal, yaprak ya da gövdeden çıkmıştır; tohum kullanılmamıştır. Kural, bitkinin bir bölümünden yeni bitki oluşmasıdır, yani vejetatif üremedir. Sarımsak dişi soğanın bir bölümüdür ve kurala uyar. Ötekilerde tohum ekilmiştir.")

q("genellemeyi sınama","bağlam","kolay","KG10",
"Köy gezisinde bir öğrenci \"Bitkiler yalnız tohumla çoğalır.\" diyor. Rehber, gezide gördükleri bir olayı hatırlatarak ona karşı çıkıyor.\n\n**Rehber hangi olayı hatırlatmış olabilir?**",
["Yere değen asma dalının köklenip yeni asma olmasını","Rüzgârla savrulan karahindiba tohumunun çimlenmesini","Kuşun düşürdüğü vişne çekirdeğinden fidan çıkmasını","Tarlaya serpilen buğday tanelerinin filizlenmesini"],
["Tohumun taşınma biçimine bakar; yine tohumla çoğalma vardır.","Çekirdeğin içinde tohum olduğunu gözden kaçırır.","Buğday tanesinin tohum gibi ekildiğini fark etmez."],
"\"Yalnız tohumla\" sözünü çürütmek için tohumsuz bir çoğalma gerekir. Asma dalının köklenmesi vejetatif üremedir; tohum kullanılmaz. Karahindiba, vişne ve buğday örneklerinde yeni bitki tohumdan çıkar, bunlar sözü çürütmez.")

q("varsayım","uzun şıklı","zor","KG5",
"Şiddetli bir yağmur, komşu gölden yeni oluşan küçük bir gölete yalnız bir hidra ve yalnız bir balık taşıyor. Balık türünde üreme için bir dişi ve bir erkek gerekir. Gölette besin boldur.\n\n**Bir ay sonra gölette ne görülmesi beklenir?**",
["Hidra tek başına tomurcuk verebildiği için birden çok hidra ve yine bir balık","Balık tek başına yumurtlayabildiği için birden çok balık ve yine bir hidra","Besin bol olduğu için hem birden çok hidra hem birden çok balık","İki tür de eş bulamadığı için yine bir hidra ve yine bir balık"],
["Yumurtanın tek başına yavruya dönüşeceğini sanır; metinde iki balık gerektiği yazar.","Besinin üreme için yettiğini düşünür; balık için ikinci ata da gerekir.","Hidranın da eşe gereksinim duyduğunu sanır; tomurcuklanmada tek ata yeter."],
"Hidra tomurcuklanarak eşeysiz ürer; tek ata yeterlidir, besin de boldur. Bu yüzden hidra sayısı artabilir. Balık eşeyli ürer ve gölette tek balık vardır; besin bol olsa da yavru oluşamaz. Eşeysiz üremenin yararı, canlının yalnız kaldığında da çoğalabilmesidir.")

def _nokta(ax):
    a=[41,42,42,43,43,43,44,44,45,42]; b=[28,33,36,40,43,47,51,55,60,38]
    for y,v,c,m in ((1,a,R[0],"o"),(0,b,R[1],"s")):
        say={}
        for x in v: ax.plot(x,y+say.get(x,0)*.13,m,color=c,mec="k",ms=8); say[x]=say.get(x,0)+1
    ax.set_yticks([0,1],["2. sıra","1. sıra"],fontsize=10); ax.set_ylim(-.35,1.6); ax.set_xlim(25,63); ax.set_xlabel("Fidanın boyu (cm) – her işaret bir fidandır"); ax.grid(axis="x",alpha=.35); ax.spines[["top","right"]].set_visible(False)
CIZ["P37"]=(_nokta,(5.6,2.5))
q("veri yorumlama","grafikli","zor","KG7",
"Bir fidanlıkta aynı gün, aynı toprakta iki sıra zeytin fidanı yetiştiriliyor. Sıralardan biri tek ağaçtan alınan dallarla, öteki tohumlarla kurulmuştur. Bir yıl sonra fidanların boyları ölçülüyor.\n\n**Grafikteki dağılıma göre hangi yorum doğrudur?**",
["1. sıra dalla kurulmuştur; boylar birbirine çok yakındır.","1. sıra tohumla kurulmuştur; boylar birbirine çok yakındır.","2. sıra dalla kurulmuştur; en uzun fidan bu sıradadır.","2. sıra dalla kurulmuştur; en kısa fidan bu sıradadır."],
["Tohumdan çıkan fidanların birbirinin aynısı olacağını sanır.","Dalla çoğalan fidanın daha uzun olması gerektiğini düşünür; dağılıma bakmaz.","Tek bir fidana bakar; sıradaki boyların ne kadar farklı olduğunu incelemez."],
"1. sırada boylar 41-45 cm arasındadır, 2. sırada 28-60 cm arasına yayılmıştır. Toprak ve süre aynı olduğuna göre farklılık daha çok fidanların kendi özelliklerinden gelir. Tek ağacın dallarından çıkan fidanlar aynı kalıtsal özelliktedir; birbirine yakın boylar 1. sıranın dalla kurulduğunu gösterir.","P37","iki sıradaki fidan boylarının dağılımı")

GEM["P38"]=("""Four equal panels in one row about growing dahlias. Panel 1: a hand planting seeds taken from a paper envelope; beside it stand two different parent flowers, one red and one white, with a bee flying from the red to the white. Panel 2: a hand dividing one clump of tuber-like roots of a red flower into two pieces. Panel 3: a cut leafy stem of a red flower rooting in a glass of water. Panel 4: a low branch of a red flower bent down and partly buried in soil, rooting. No text, no letters.""",["K","L","M","N"])
q("karar verme","görselli","kolay","KG8",
"Yıldız çiçeği yetiştiren bir uzman, bugüne kadar bahçesinde görülmemiş renklerde çiçekler elde etmek istiyor. Aklındaki dört yolu çizerek karşılaştırıyor.\n\n**Uzman amacına ulaşmak için hangi yolu denemelidir?**",
["K","L","M","N"],
["Kökü bölünce iki kırmızı çiçekli bitki olur; yeni renk beklenmez.","Suda köklenen dal atasının aynısı olur; çiçeği yine kırmızıdır.","Dalın gömülmesi de vejetatif üremedir; yeni özellik çıkması beklenmez."],
"Yeni renkler için iki farklı atanın özelliklerinin birleşmesi gerekir. K'de kırmızı ve beyaz çiçekli iki bitki arasında çiçek tozu taşınmış, oluşan tohumlar ekilmiştir; bu eşeyli üremedir. L, M ve N'de tek kırmızı bitkinin bölümleri çoğaltılmıştır, bitkiler atayla aynı olur.","P38","her yolda kullanılan bitkiler ve bölümler")

CIZ["P39"]=cizg([0,3,6,9,12],{"Bol besinli kap":[4,6,10,16,24],"Az besinli kap":[4,4,5,6,7]},"Gün","Hidra sayısı")
q("deney tasarımı","grafikli","orta","KG11",
"Bir araştırma grubu, özdeş iki kaba dörder hidra koyuyor. Suyun miktarını ve sıcaklığını aynı tutup yalnız verdiği besini değiştiriyor.\n\n**Grup bu deneyle hangi soruya yanıt bulmuştur?**",
["Besin miktarı hidraların tomurcuklanma hızını etkiler mi?","Su sıcaklığı hidraların tomurcuklanma hızını etkiler mi?","Hidra sayısı kaba konan besinin miktarını etkiler mi?","Başlangıçtaki hidra sayısı tomurcuklanma hızını etkiler mi?"],
["Sıcaklık iki kapta aynı tutulmuştur; etkisi bu deneyle araştırılamaz.","Neden ile sonucu ters çevirir; grubun değiştirdiği şey besindir.","İki kapta da başlangıçta dört hidra vardır; bu değişken sabittir."],
"Deneyde yalnız besin değiştirilmiş, hidra sayısı ölçülmüştür. On ikinci günde bol besinli kapta 24, az besinli kapta 7 hidra vardır. Araştırılan soru, değiştirilen ile ölçülen şeyi birleştirir: besin miktarı ve tomurcuklanma hızı.","P39","kaplardaki koşullar ve hidra sayıları")

q("kanıt seçme","uzun şıklı","orta","KG18",
"Bir öğrenci sunumunda \"Eşeysiz üreme, ortam uygunken türün sayısını kısa sürede artırır.\" cümlesini kullanıyor. Dinleyenler bu cümleyi destekleyen bir gözlem istiyor.\n\n**Öğrenci hangi gözlemi göstermelidir?**",
["Ilık sütteki bir bakterinin bölünerek bir gecede binlerce bakteriye ulaşması","Bir kuş çiftinin ilkbaharda dört yumurta bırakıp yavrularını büyütmesi","Bir bakteri türünün soğuk ortamda bir ay boyunca hiç bölünmemesi","Bir kavak ağacının dalının köklenip ata ağaçla aynı özelliği taşıması"],
["Kuşlar eşeyli ürer; bu gözlem eşeysiz üremenin hızını göstermez.","Ortam uygun değildir ve sayı artmamıştır; gözlem cümleyi desteklemez.","Benzerliği gösterir ama sayının kısa sürede arttığını göstermez."],
"Cümlede üç parça vardır: eşeysiz üreme, uygun ortam ve kısa sürede sayı artışı. Ilık sütteki bakteri bölünerek ürer, ortam uygundur ve sayı bir gecede binlere çıkar. Kavak örneği de eşeysiz üremedir ama hız hakkında bilgi vermez.")

q("öncüllü çıkarım","öncüllü","orta","KG9",
"Bir araştırmacı, adını bilmediği bir su canlısının eşeysiz ürediğini göstermek istiyor. Canlıyı kaba tek başına koyuyor ve gözlem yapmaya başlıyor.\n\n**Araştırmacının**\nI. Kapta tek canlı varken yeni bireylerin oluşması\nII. Canlının suda yüzerek hareket etmesi\nIII. Yeni bireylerin atayla tıpatıp aynı özellikte olması\n\n**gözlemlerinden hangileri düşüncesini destekler?**",
["I ve III","Yalnız I","II ve III","I, II ve III"],
["Yavruların atayla aynı olmasının da eşeysiz üremeye işaret ettiğini atlar.","Tek canlıdan yavru oluşmasını kanıt saymaz, yüzmeyi üremeyle ilişkilendirir.","Hareketi üreme türünün göstergesi sayar; yüzen canlılar eşeyli de üreyebilir."],
"Kapta tek canlı varken yeni birey oluşması tek atanın yettiğini gösterir; I destekler. Yavruların atayla aynı olması da eşeysiz üremenin özelliğidir; III destekler. Suda yüzmek hareketle ilgilidir ve üreme türü hakkında bilgi vermez; II desteklemez.")

q("neden-sonuç","uzun şıklı","zor","KG5",
"Bir kıyı gölünün suyu yıllar içinde tuzlanıyor. Gölde yalnız eşeysiz üreyen bir su bitkisi ile yalnız eşeyli üreyen bir su böceği yaşıyor. İki türün de çoğu bireyi tuza dayanıksızdır.\n\n**Böcek türünün gölde kalma olasılığının daha yüksek olmasının nedeni hangisidir?**",
["Böceklerin yavruları birbirinden farklı olduğu için bazıları tuza dayanabilir.","Böceklerin yavruları birbirinin aynısı olduğu için hepsi tuza dayanabilir.","Bitkinin üremesi için iki ata gerektiğinden bitki tuzlu suda çoğalamaz.","Bitkinin yavruları birbirinden farklı olduğu için hiçbiri tuza dayanamaz."],
["Aynı olma özelliğini eşeyli üremeye verir; bu eşeysiz üremenin özelliğidir.","Eşeysiz üremede iki ata gerektiğini sanır; tek ata yeterlidir.","Farklılığı eşeysiz üremeye verir ve farklılığın zararlı olduğunu düşünür."],
"Böcek eşeyli ürer; yavrular iki atadan özellik alır ve birbirinden farklı olur. Bu farklılık içinde tuza dayanan bireyler bulunabilir. Bitki eşeysiz ürediği için yavrular atayla aynıdır; ata dayanıksızsa yavrular da dayanıksız olur.")

GEM["P43"]=("""Three equal underwater panels in one row showing the same sea anemone on a rock, side view. Panel 1: one single orange sea anemone with many tentacles. Panel 2: the same anemone stretched sideways, its body splitting down the middle from top to bottom into two equal halves, still joined at the base. Panel 3: two separate, complete orange sea anemones of equal size next to each other on the rock. No text.""",["1","2","3"])
q("sınıflandırma","görselli","kolay","KG14",
"Dalgıç bir belgeselci, kayadaki bir deniz şakayığını haftalarca izliyor ve üç kare yayımlıyor. Bilgi kutusuna \"Amip ile aynı yolla çoğaldı.\" yazıyor.\n\n**Belgeselcinin sözünü ettiği yol hangisidir?**",
["Bölünme","Tomurcuklanma","Vejetatif üreme","Eşeyli üreme"],
["Tomurcukta ata büyük kalır, yavru küçük olur; burada iki eş parça vardır.","Bitkiye benzeyen görünüşe aldanır; vejetatif üreme bitkilerde görülür.","İki şakayığın birleştiğini düşünür; kareler ayrılmayı gösterir."],
"İkinci karede şakayık ortadan ayrılmakta, üçüncü karede eş büyüklükte iki şakayık görülmektedir. Bir canlının iki eş parçaya ayrılarak çoğalması bölünmedir. Amip de bu yolla çoğalır; iki olay da eşeysiz üremedir.","P43","canlının iki eş parçaya ayrıldığı")

q("sınıflandırma","bağlam","kolay","KG8",
"Hafta sonu köyde çalışan bir aile dört iş yapıyor: Tavuğun yumurtasından civciv çıkarıyor, soğan dikiyor, kavak dalı köklendiriyor ve sarımsak dişi dikiyor.\n\n**Bu işlerden hangisinde eşeyli üremeyle oluşan bir canlı elde edilmiştir?**",
["Yumurtadan civciv çıkarma","Baştan soğan bitkisi çıkarma","Kavak dalını köklendirme","Sarımsak dişinden bitki çıkarma"],
["Soğanın bitkinin bir bölümü olduğunu unutur; bu vejetatif üremedir.","Dalın köklenmesinde üreme hücrelerinin birleştiğini sanır.","Sarımsak dişini tohum sayar; diş, soğanın bir bölümüdür."],
"Civciv, tavuk ve horozun üreme hücrelerinin birleşmesiyle oluşur; bu eşeyli üremedir. Soğan, kavak dalı ve sarımsak dişinde yeni bitki tek bir atanın bölümünden çıkar. Bunlar vejetatif üremedir ve eşeysizdir.")

q("kavram ilişkisi","bağlam","kolay","KG8",
"Tek hücreli bir canlı ikiye ayrılarak çoğalıyor. **Bu olay için hangisi söylenebilir?**",
["Tek ata yeterlidir ve yavrular atayla aynıdır.","Tek ata yeterlidir ve yavrular atadan farklıdır.","İki ata gerekir ve yavrular atayla aynıdır.","İki ata gerekir ve yavrular atadan farklıdır."],
["Ata sayısını doğru bulur ama eşeysiz üremede çeşitlilik bekler.","Oluşan iki yavruyu iki ata ile karıştırır.","Olayı eşeyli üreme sanır; burada üreme hücresi yoktur."],
"Bir hücrenin ikiye ayrılarak çoğalması bölünmedir ve eşeysiz üremedir. Eşeysiz üremede tek ata yeterlidir; üreme hücreleri birleşmediği için yavrular atayla aynı kalıtsal özellikleri taşır.",baglam=False)

CIZ["P46"]=kartlar([("K","Gövdemden çıkan küçük yavru bir süre bana bağlı kalır."),("L","Kesilen parçam eksik kısımlarını tamamlar, yeni bir birey olur."),("M","Yavrum hem annesinden hem babasından özellik alır."),("N","Dalım toprağa değince köklenir, yeni bir bitki olur.")],h=1.3)
q("sınıflandırma","görselli","kolay","KG12",
"Sınıfta \"Ben kimim?\" oyunu oynanıyor. Dört öğrenci, birer canlı adına kart okuyor. Canlılar hidra, planarya, tavşan ve böğürtlendir.\n\n**Tavşanın kartı hangisidir?**",
["M","K","L","N"],
["Anne karnındaki yavruyu gövdeye bağlı tomurcuk gibi düşünür; bu kart hidraya aittir.","Yenilenme kartını seçer; tavşan bir parçasından yeni birey oluşturamaz.","Köklenen dal bitkilere özgüdür; bu kart böğürtlene aittir."],
"Tavşan eşeyli ürer; yavru iki atanın da özelliklerini taşır. Bunu anlatan kart M'dir. K tomurcuklanan hidrayı, L rejenerasyonla çoğalan planaryayı, N vejetatif üreyen böğürtleni anlatır.","P46","kartlarda anlatılan üreme özellikleri")

CIZ["P47"]=tbl(["Adada görülen","İlk yıl","5. yıl"],[["Kaya kekiği (tek bitki geldi)","1","240"],["Yaban tavşanı (dişi ve erkek geldi)","2","75"],["Yılan (tek dişi geldi)","1","0"]],gw=[26,9,9])
q("çıkarım yapma","tablolu","orta","KG15",
"Yanardağ patlamasından sonra bomboş kalan bir adaya üç tür ulaşıyor. Araştırmacılar birey sayılarını not ediyor. Kekiğin toprağa değen dalları köklenebilir; adaya gelen yılan türü yalnız eşeyli ürer.\n\n**Kekik ile yılanın sayılarındaki farkı hangisi açıklar?**",
["Kekik tek başına eşeysiz üremiş, yılan ise eş bulamamıştır.","Kekik iki atadan üremiş, yılan ise tek başına üremiştir.","Kekik ve yılan eşeyli üremiş, yılanın yavruları adadan ayrılmıştır.","Kekik ve yılan eşeysiz üremiş, kekik daha hızlı çoğalmıştır."],
["Üreme türlerini ters eşler; adaya tek kekik gelmiştir.","Tek kekiğin eşeyli ürediğini düşünür, köklenen dal bilgisini kullanmaz.","Yılanın eşeysiz ürediğini sanır; metinde yalnız eşeyli ürediği yazar."],
"Adaya tek kekik gelmiş, beş yılda 240 bitki olmuştur. Dalları köklenebildiği için tek ata yeterlidir; bu vejetatif üremedir. Yılan da tek gelmiştir ama eşeyli ürer; erkek olmadığı için yavru oluşmamış, sayı 0'a inmiştir.","P47","türlerin adaya kaç bireyle geldiği ve son sayıları")

CIZ["P48"]=akis([(1.3,4.2,"1. saksı: turuncu çiçek",13),(1.3,1.2,"2. saksı: sarı çiçek",13),(5,4.2,"3. saksı: turuncu çiçek",13),(5,1.2,"4. saksı: turuncu benekli sarı çiçek",15),(8.7,4.2,"5. saksı: turuncu çiçek",13),(8.7,1.2,"6. saksı: turuncu benekli sarı çiçek",15)],
[((2.5,4.2),(3.8,4.2)),((2.3,3.6),(4.0,1.9)),((2.5,1.2),(3.7,1.2)),((6.2,4.2),(7.5,4.2)),((6.3,1.2),(7.4,1.2))],(-.1,10.1),(.2,5.1),(5.8,2.7))
q("çıkarım yapma","görselli","zor","KG6",
"Bir çiçek üreticisi, saksıların birbirinden nasıl üretildiğini oklarla gösteriyor. Ok, ata bitkiden yeni bitkiye doğru çizilmiştir.\n\n**Şemadaki hangi saksının oluşumunda eşeyli üreme gerçekleşmiştir?**",
["4. saksı","3. saksı","5. saksı","6. saksı"],
["3. saksıya yalnız bir ok gelir ve çiçeği atasıyla aynıdır; bu eşeysiz üremedir.","5. saksı yalnız 3. saksıdan üretilmiştir, rengi de aynıdır.","Benekli çiçeği görünce karışım arar; oysa tek atası 4. saksıdır."],
"Eşeyli üremede iki atanın özellikleri birleşir. Yalnız 4. saksıya iki ayrı saksıdan ok gelmiştir ve çiçeği iki atanın renklerini taşır. 3, 5 ve 6. saksılara tek ok gelir ve bunlar atalarının aynısıdır; eşeysiz üretilmişlerdir.","P48","saksılar arasındaki oklar ve çiçek renkleri")

CIZ["P49"]=tbl(["Kayıt","Başlangıç","Değişim","Sonuç"],[["K","Bir canlı","Bir parçası kopar, parça büyür","Atayla aynı iki canlı"],["L","İki canlı","Üreme hücreleri birleşir","Ataya benzeyen farklı bir canlı"],["M","Bir canlı","Ortadan ikiye ayrılır","Atayla aynı iki küçük canlı"],["N","Bir canlı","Üzerinde çıkıntı büyür, ayrılır","Biri büyük biri küçük iki canlı"]],gw=[7,10,17,18])
q("temsil dönüştürme","tablolu","zor","KG7",
"Bir öykü yazarı, öyküsünde yaşlı bir deniz canlısını anlatıyor: \"Fırtına kollarımdan birini götürdü. Aylar sonra yanımda aynı bana benzeyen biri belirdi; o, giden kolumdu.\"\n\n**Öyküdeki üreme tabloda hangi kayıtla gösterilmiştir?**",
["K","L","M","N"],
["İki benzer canlıdan söz edilince iki ata olduğunu düşünür; öyküde tek ata vardır.","İki canlının ortadan ayrılmayla oluştuğunu sanır; öyküde yalnız kol kopmuştur.","Kopan kolu gövdede büyüyen çıkıntı gibi yorumlar; kol gövdeden ayrı büyümüştür."],
"Öyküde canlının bir kolu kopmuş ve bu kol büyüyerek atanın aynısı olan yeni bir canlı olmuştur. Bu, K kaydındaki rejenerasyondur. M bölünmeyi, N tomurcuklanmayı, L ise eşeyli üremeyi gösterir.","P49","kayıtların başlangıç, değişim ve sonuç bilgileri")

q("varsayım","bağlam","zor","KG2",
"Bir çiftçi, çok tatlı bir çeşit armudu yıllardır dal dikerek çoğaltıyor. Bir gün bu yöntemi bırakıp yalnız tohum ekmeye başladığını düşünelim. Toprak, su ve bakım aynı kalsın.\n\n**Bu değişiklikten sonra ne değişmeden kalır?**",
["Yeni bitkilerin armut ağacı olması","Yeni ağaçların hepsinin aynı tatta armut vermesi","Yeni ağaçların tek bir atadan özellik alması","Yeni ağaçların birbirinin tıpatıp aynısı olması"],
["Tohumla üremede tadın da değişmeyeceğini sanır; yavrular farklı olabilir.","Tohum genellikle iki atanın üreme hücrelerinin birleşmesiyle oluşur.","Aynılık dalla üretimin sonucudur; tohumla üretimde çeşitlilik görülür."],
"Dal dikme eşeysiz, tohumla üretim eşeyli üremedir. Tohuma geçince yeni ağaçlar atadan ve birbirinden farklı özellikler taşıyabilir, armutların tadı değişebilir. Ama iki üremede de yavru aynı türdendir; armut tohumundan yine armut ağacı çıkar.")

CIZ["P50"]=(lambda ax:[bos(ax,(-1.3,6.7),(-1.75,1.5))]+[ax.add_patch(Circle((i*2.7,0),1,fc="#eaf4fb",ec="#444",lw=1.5)) for i in range(3)]+[ax.add_patch(matplotlib.patches.Ellipse((i*2.7+a,b),w,w*.55,fc=c,ec="#333",hatch=h)) for i,L in enumerate([[(0,0,.42,"#f2b661","")],[(-.35,.3,.42,"#f2b661",""),(.35,.35,.24,"#f2b661",""),(-.1,-.35,.24,"#f2b661",""),(.5,-.2,.24,"#f2b661","")],[(-.5,.35,.42,"#f2b661",""),(0,.55,.36,"#f2b661",""),(.45,.35,.36,"#f2b661",""),(-.55,-.1,.36,"#f2b661",""),(0,.1,.24,"#f2b661",""),(.5,-.05,.24,"#f2b661",""),(-.3,-.5,.24,"#f2b661",""),(.1,-.35,.24,"#f2b661",""),(.45,-.5,.24,"#f2b661","")]]) for a,b,w,c,h in L]+[ax.text(i*2.7,1.2,t,ha="center",fontsize=11,weight="bold") for i,t in enumerate(["Başlangıç","10. gün","20. gün"])],(5.6,2.3))
q("öncüllü çıkarım","öncüllü","zor","KG9",
"Adı bilinmeyen bir su canlısı kaba tek başına konuyor. Kap ağzı kapalı tutuluyor ve on günde bir üstten çiziliyor. Çizimde canlıların büyüklüğü de gösteriliyor.\n\n**Çizimlerden yola çıkarak bu canlı için**\nI. Tek ata ile üreyebildiği\nII. Yavrularının atadan küçük olduğu\nIII. Yeni koşullara uyum sağlayan farklı yavrular verdiği\n\n**bilgilerinden hangilerine ulaşılabilir?**",
["I ve II","Yalnız I","I ve III","I, II ve III"],
["10. günde bir büyük, üç küçük canlı olduğunu gözden kaçırır.","Eşeysiz üremede çeşitlilik bekler ve boy farkını dikkate almaz.","Büyüklük farkını kalıtsal çeşitlilik sanır; küçük canlılar yalnızca gençtir."],
"Kapta tek canlı vardır ve dışarıdan canlı girmemiştir; sayı 4 ve 9 olduğuna göre tek ata yetmiştir, I'e ulaşılır. 10. günde biri büyük, üçü küçüktür; yavrular atadan küçüktür, II'ye ulaşılır. Yavruların kalıtsal olarak farklı olduğunu gösteren bir veri yoktur; eşeysiz üremede yavrular atayla aynıdır.","P50","canlıların günlere göre sayısı ve büyüklüğü")
GEM["P51"]=("""Four equal panels in one row, each showing a different way a living thing makes a new one. Panel 1: a green hydra with a small baby hydra growing from its side. Panel 2: a brown hen sitting beside a rooster and three chicks of different colours. Panel 3: an aloe vera plant in a pot with two small aloe pups sprouting from its base. Panel 4: a single-celled euglena-like green cell splitting lengthwise into two equal halves. No text.""",["1","2","3","4"])
o("sınıflandırma","kolay","Bilim köşesi için dört canlının üremesini gösteren resimler hazırlanmıştır. Resimler iki gruba ayrılarak asılacaktır.",
[("Dört resmi eşeyli ve eşeysiz üreme olarak gruplandırınız.","Eşeyli üreme: 2. Eşeysiz üreme: 1, 3 ve 4.",4,"Her doğru yerleştirilen resim 1 puandır."),
("Eşeysiz üreyen üç canlının üreme türünü yazınız.","1: tomurcuklanma, 3: vejetatif üreme, 4: bölünme.",3,"Üç türden doğru yazılan her biri 1 puandır; 'eşeysiz' yazıp tür belirtmeyen puan alamaz."),
("2. resimdeki civcivlerin farklı renklerde olmasının nedenini açıklayınız.","Tavuk eşeyli ürer. Civcivler anne ve babanın özelliklerini farklı biçimlerde alır, bu yüzden birbirinden farklı olabilir.",3,"'İki atası vardır' deyip farklılıkla ilişkilendirmeyen 1 puan; 'eşeyli ürer' deyip iki atadan özellik almayı yazmayan 2 puan alır.")],"P51")
CIZ["P52"]=cizg([0,1,2,3,4,5],{"Tek hücreli L":[50,100,200,400,800,800]},"Süre (saat)","Birey sayısı",yt=[0,100,200,300,400,500,600,700,800])
o("veri yorumlama","orta","Bir laboratuvarda, bölünerek çoğalan bir canlı küçük bir besin tüpüne konmuş ve sayısı her saat ölçülmüştür. Tüpe sonradan besin eklenmemiştir.",
[("Birey sayısının bir saatte kaç katına çıktığını grafikteki iki değeri kullanarak belirleyiniz.","0. saatte 50, 1. saatte 100 birey vardır; sayı bir saatte iki katına çıkmıştır.",3,"İki değeri doğru okuyup 'arttı' diyen 1 puan; 'iki katı' yazıp değer göstermeyen 2 puan alır."),
("Bu canlının sayısının ilk dört saatte hızla artmasını üreme türüyle açıklayınız.","Canlı bölünerek eşeysiz ürer. Tek ata yeterlidir ve oluşan her birey yeniden bölünür; bu yüzden sayı kısa sürede artar.",3,"Yalnız 'eşeysiz ürer' yazan 1 puan; tek atanın yettiğini ya da her bireyin bölündüğünü ekleyen 2 puan alır."),
("4. saatten sonra sayının artmamasının olası nedenini yazınız.","Tüpe besin eklenmemiştir. Sayı artınca besin azalmış, canlılar bölünmeyi sürdürememiştir. (Yer darlığı ya da atıkların birikmesi de kabul edilir.)",2,"'Ortam bozuldu' deyip neyin eksildiğini belirtmeyen 1 puan alır.")],"P52")
GEM["P53"]=("""One illustration, side view, of a school windowsill with materials for one activity: a potted coleus plant with green-and-purple patterned leaves, small scissors, two empty identical clear glasses, a jug of water, one small empty flowerpot with soil, a ruler. No cut stem yet, no roots visible, no text.""",[])
o("deney tasarlama","orta","Bir grup, pencere önündeki alacalı süs bitkisini tohum kullanmadan çoğaltmak istiyor. Eldeki malzemeler resimde görülmektedir.",
[("Resimdeki malzemeleri kullanarak çoğaltma etkinliğinin basamaklarını yazınız.","Bitkiden yapraklı bir dal makasla kesilir. Dal, içinde su olan bardağa konur. Kök çıkana kadar beklenir, kökler cetvelle ölçülür. Köklenen dal saksıdaki toprağa dikilip sulanır.",5,"Dalın kesilmesi 1, suda köklendirme 2, toprağa dikip sulama 2 puandır; tohum kullanan plan puan alamaz."),
("Oluşacak bitkinin yaprak desenini gerekçesiyle tahmin ediniz.","Desen ata bitkiyle aynı olur. Bu vejetatif üremedir; tek ata vardır ve yavru atayla aynı kalıtsal özellikleri taşır.",3,"'Aynı olur' deyip gerekçe yazmayan 1 puan; 'eşeysiz üreme' deyip tek atayla ilişki kurmayan 2 puan alır.")],"P53")
CIZ["P54"]=defter("Karşılaştırma ödevi",["1. Eşeyli üremede iki atanın üreme hücreleri birleşir.","2. Eşeysiz üremede yavrular atalarından çok farklıdır.","3. İki üreme türünde de yeni bireyler oluşur.","4. Eşeysiz üreme yalnız bitkilerde görülür."])
o("hata düzeltme","kolay","Bir öğrenci, eşeyli ve eşeysiz üremeyi karşılaştırdığı ödevini teslim etmeden önce arkadaşına kontrol ettiriyor.",
[("Ödevdeki yanlış cümlelerin numaralarını yazınız.","2 ve 4.",2,"Her doğru numara 1 puandır; doğru cümle de yanlış sayılmışsa 1 puan düşülür."),
("Yanlış cümleleri düzelterek yeniden yazınız.","2: Eşeysiz üremede yavrular atalarıyla aynı kalıtsal özellikleri taşır. 4: Eşeysiz üreme bitkilerin yanında amip, hidra, deniz yıldızı gibi canlılarda da görülür.",4,"Her cümle 2 puandır; 'aynıdır' ya da 'hayvanlarda da vardır' gibi eksik düzeltme 1 puan alır."),
("Ödevde benzerlik bildiren cümleyi belirleyiniz ve bir benzerlik daha ekleyiniz.","Benzerlik 3. cümledir. İki üremede de türün devamı sağlanır (yavru ataya benzer ve aynı türdendir de kabul edilir).",3,"Cümle numarası 1, yeni benzerlik 2 puandır.")],"P54")
o("karar verme","zor","Bir belediye, parkın girişine otuz tane aynı renkte ve aynı boyda süs çalısı dikecektir. Aynı parkın arka bölümünde ise hastalıklara karşı güçlü, çeşitli çalılardan oluşan bir alan kuracaktır.",
[("Giriş için uygun üreme türünü gerekçesiyle belirleyiniz.","Eşeysiz üreme (dalla çoğaltma) uygundur. Çalılar tek atadan gelir ve atayla aynı olur; renkleri ve özellikleri aynı çıkar.",3,"Yalnız 'eşeysiz' ya da 'dalla' yazan 1 puan; 'aynı olur' deyip tek atadan geldiğini yazmayan 2 puan alır."),
("Arka bölüm için uygun üreme türünü gerekçesiyle belirleyiniz.","Eşeyli üreme (tohumla çoğaltma) uygundur. Çalılar birbirinden farklı özellikler taşır; hastalık çıkarsa bir bölümü dayanabilir.",3,"Yalnız 'tohumla' yazan 1 puan; çeşitliliği yazıp hastalıkla ilişkilendirmeyen 2 puan alır."),
("Giriş bölümündeki çalıların karşılaşabileceği bir tehlikeyi açıklayınız.","Hepsi aynı özellikte olduğu için birini etkileyen hastalık ya da kuraklık hepsini etkileyebilir.",2,"'Hastalanırlar' deyip aynı özellikte olmayla ilişki kurmayan 1 puan alır.")])
CIZ["P55"]=cub(["Kök çıkana kadar","İlk çiçeğe kadar"],{"Dalla çoğaltma":[2,20],"Tohumla çoğaltma":[3,48]},"Süre (hafta)")
o("veri yorumlama","orta","Bir sera işçisi, aynı tür ortancayı iki yolla çoğaltmış ve geçen süreleri kaydetmiştir. Serada haziran ayında çiçekli bitki satılacaktır.",
[("İki yöntemde ilk çiçeğe kadar geçen süreler arasındaki farkı hesaplayınız.","48 − 20 = 28 hafta.",2,"İki değeri doğru okuyup çıkarma işleminde hata yapan 1 puan alır."),
("Kısa sürede çiçekli bitki isteyen işçiye uygun yöntemi, üreme türünün adını da kullanarak öneriniz.","Dalla çoğaltma uygundur. Bu vejetatif (eşeysiz) üremedir ve bitki 20 haftada çiçek açar.",3,"Yöntemi yazıp üreme türünü belirtmeyen 2 puan; yalnız 'daha hızlı' diyen 1 puan alır."),
("Tohumla çoğaltmanın bu işçiye sağlayabileceği bir yararı açıklayınız.","Tohumla üreme eşeylidir; farklı renkte ya da daha dayanıklı yeni bitkiler elde edilebilir.",3,"'Çeşitlilik olur' yazıp örnek vermeyen 2 puan; yalnız 'eşeyli üreme' yazan 1 puan alır.")],"P55")
GEM["P56"]=("""Two equal panels in one row. Panel 1: on the deck of an old small fishing boat, a fisherman's gloved hands cutting an orange starfish into several arm pieces, each piece with a part of the central disc, and throwing them into the sea. Panel 2: underwater view of the same mussel bed months later with many small and medium complete orange starfish on the mussels. Cartoon-like, no blood, no text.""",["Başlangıç","Aylar sonra"])
o("neden-sonuç","orta","Midye yetiştiren balıkçılar, midyeleri yiyen deniz yıldızlarından kurtulmak için resimdeki yolu deniyor ama beklemedikleri bir sonuçla karşılaşıyor.",
[("Deniz yıldızı sayısındaki değişimin nedenini, üreme türünün adını yazarak açıklayınız.","Kesilen parçalar eksik kısımlarını tamamlayıp yeni deniz yıldızları olmuştur. Bu rejenerasyondur; bu yüzden sayı artmıştır.",4,"'Sayı arttı' yazıp nedeni belirtmeyen 1 puan; parçaların tamamlandığını yazıp rejenerasyon adını vermeyen 3 puan alır."),
("Balıkçılara deniz yıldızı sayısını artırmayacak bir çözüm öneriniz.","Deniz yıldızları kesilmeden, bütün olarak toplanıp midyelerden uzak bir yere bırakılabilir. (Midyelerin ağla korunması da kabul edilir.)",3,"'Toplasınlar' deyip bütün olarak bırakılacağını belirtmeyen 2 puan; kesmeyi içeren öneri puan alamaz.")],"P56")
CIZ["P57"]=tbl(["Özellik","Eşeyli üreme","Eşeysiz üreme"],[["Ata sayısı","Genellikle iki","(1)"],["Üreme hücrelerinin birleşmesi","(2)","Yok"],["Yavruların ataya benzerliği","(3)","Aynı kalıtsal özellikte"],["Yeni birey oluşması","Var","(4)"]],gw=[20,16,16])
o("karşılaştırma","kolay","Bir öğrenci hazırladığı karşılaştırma tablosunda dört kutuyu numaralandırıp boş bırakmıştır.",
[("Numaralı kutulara gelecek bilgileri yazınız.","(1) Bir, (2) Var, (3) Benzer ama farklı özellikte olabilir, (4) Var.",4,"Her doğru kutu 1 puandır; (3) için yalnız 'benzer' yazan da puan alır."),
("Tablodaki hangi satırın benzerlik bildirdiğini nedeniyle belirleyiniz.","\"Yeni birey oluşması\" satırıdır; iki sütunda da \"Var\" yazar.",2,"Satırı doğru seçip neden yazmayan 1 puan alır."),
("Kutup koşulları gibi hızla değişen bir ortamda hangi üreme türünün daha yararlı olacağını açıklayınız.","Eşeyli üreme yararlıdır. Yavrular farklı özellikler taşır; değişen koşullara dayanabilenler bulunabilir.",3,"'Eşeyli' yazıp gerekçe vermeyen 1 puan; çeşitliliği yazıp ortamla ilişki kurmayan 2 puan alır.")],"P57")
o("görüş değerlendirme","zor","Bir tartışmada iki öğrenci konuşuyor. Tolga: \"Eşeysiz üreme daha iyidir, çünkü hızlıdır ve eş gerekmez.\" Irmak: \"Eşeyli üreme daha iyidir, çünkü yavrular farklı olur.\"",
[("Tolga'nın görüşünün geçerli olduğu bir ortam örneği yazınız.","Besini bol ve koşulları uzun süre değişmeyen bir gölde hidranın hızla çoğalması. Tek ata yeter, bireyler ortama zaten uygundur.",3,"Ortamı yazıp üremeyle ilişkilendirmeyen 1 puan; hız ya da eş gerekmemesini ekleyen 2 puan alır."),
("Irmak'ın görüşünün geçerli olduğu bir ortam örneği yazınız.","Yeni bir hastalığın yayıldığı ya da iklimin değiştiği bir ortam. Farklı yavrulardan bazıları dayanabilir.",3,"Ortamı yazıp farklılıkla ilişkilendirmeyen 1 puan; 'dayanır' deyip bazı bireyler olduğunu belirtmeyen 2 puan alır."),
("\"Daha iyi üreme türü hangisidir?\" sorusuna iki görüşü de kullanarak yanıt veriniz.","Her ortamda daha iyi olan tek bir tür yoktur. Koşullar sabitse hızlı olan eşeysiz üreme, koşullar değişiyorsa çeşitlilik sağlayan eşeyli üreme yararlıdır.",3,"Tek görüşü seçip gerekçesini yazan 1 puan; ortama bağlı olduğunu söyleyip örnek vermeyen 2 puan alır.")])
GEM["P58"]=("""Three equal panels in one row showing a child's model made with paper and beads on a table. Panel 1: two different paper creatures, one blue with a round head and one yellow with a square head, each with a small bowl of beads of its own colour in front. Panel 2: a hand putting some blue beads and some yellow beads together into a third bowl. Panel 3: a new paper creature with a round head and a yellow body with blue spots, next to the bowl containing mixed blue and yellow beads. No text.""",["1","2","3"])
o("model yorumlama","orta","Bir öğrenci, bir üreme türünü kâğıt canlılar ve boncuklarla modelliyor. Boncuklar canlıların kalıtsal özelliklerini temsil ediyor.",
[("Modelin gösterdiği üreme türünü iki kanıtla belirleyiniz.","Eşeyli üreme. İki farklı ata vardır; yavru iki atanın da boncuklarını, yani özelliklerini taşır.",4,"Türü yazıp kanıt vermeyen 1 puan; tek kanıt yazan 3 puan alır."),
("Aynı malzemelerle eşeysiz üremeyi gösteren bir model tasarlayınız.","Tek bir kâğıt canlı alınır, örneğin mavi olan. Yalnız onun boncuklarıyla ikinci bir kap doldurulur ve onunla aynı renk ve biçimde bir kâğıt canlı yapılır.",4,"Tek ata 2, yavrunun atayla aynı olması 2 puandır.")],"P58")
CIZ["P59"]=cizelge([("K türü",[(0,2,"Büyüme"),(2,3,"Çift.")]+[(3,6,"Yavru gelişimi")]),("L türü",[(0,1,"Büy."),(1,2,"Tomurcuk"),(2,3,"Tomurcuk"),(3,4,"Tomurcuk"),(4,5,"Tomurcuk"),(5,6,"Tomurcuk")])],"Hafta",[0,1,2,3,4,5,6],gen=(5.9,2.0))
o("karşılaştırma","zor","İki su canlısının altı haftalık yaşamı çizelgeye işlenmiştir. \"Çift.\" dişi ile erkeğin bir araya gelmesini, \"Büy.\" büyüme dönemini gösterir. Tomurcuk yazan her haftanın sonunda bir yavru ayrılır.",
[("K ve L türlerinin üreme türlerini çizelgeden kanıt göstererek belirleyiniz.","K eşeyli ürer; dişi ve erkeğin bir araya geldiği bir dönem vardır. L eşeysiz ürer; tek canlı tomurcuk vermektedir.",4,"Her tür için ad 1, kanıt 1 puandır."),
("L türünden bir canlının altı haftada kaç yavru oluşturduğunu yazınız.","Beş yavru.",1,"Kısmi puan yoktur."),
("L türü daha çok yavru verse de K türünün yavrularının üstün olduğu bir yönü açıklayınız.","K'nin yavruları iki atadan özellik alır ve birbirinden farklıdır; koşullar değişirse bazıları uyum sağlayabilir.",3,"'Farklıdır' yazıp yararını belirtmeyen 2 puan; 'daha güçlüdür' gibi dayanaksız yanıt puan alamaz.")],"P59")
o("araştırma sorusu oluşturma","orta","Hidranın sıcak suda daha çok tomurcuk verdiğini duyan Sude, bunu okul laboratuvarında incelemek istiyor. Elinde yirmi hidra, eş kaplar, su, hidra besini ve termometre vardır.",
[("Sude'nin araştırma sorusunu yazınız.","Su sıcaklığı hidranın verdiği tomurcuk sayısını etkiler mi?",2,"Yalnız bir değişken içeren soru 1 puan alır."),
("Sude için iki kaplı bir deney tasarlayınız ve değiştireceği tek koşulu belirtiniz.","İki kaba onar hidra konur. Su ve besin miktarı aynı tutulur. Birinde su 15 °C, ötekinde 22 °C yapılır; on gün boyunca tomurcuklar sayılır. Değiştirilen tek koşul sıcaklıktır.",4,"Sıcaklığın farklı olması 1, en az iki koşulun aynı tutulması 2, tomurcukların sayılması 1 puandır."),
("Tomurcuklanan hidraların yavrularının neden birbirine benzediğini açıklayınız.","Tomurcuklanma eşeysiz üremedir; yavrular tek atadan oluşur ve atayla aynı kalıtsal özellikleri taşır.",2,"Yalnız 'eşeysiz ürer' yazan 1 puan alır.")])
CIZ["P60"]=tbl(["Bağ","Asmaların kaynağı","İlk yıl ürün (ton)","Hastalık yılında ürün (ton)"],[["Yukarı bağ","Tek asmadan alınan dallar","12","1"],["Aşağı bağ","Tohumdan yetişen asmalar","9","6"]],gw=[10,20,12,16])
o("veri yorumlama","zor","İki komşu bağda aynı büyüklükte alan ve eşit sayıda asma vardır. Bağların ürünü, hastalık görülmeyen ilk yılda ve hastalığın yayıldığı yılda tartılmıştır.",
[("Hastalık yılında her bağın ürününün kaç ton azaldığını hesaplayınız.","Yukarı bağ: 12 − 1 = 11 ton. Aşağı bağ: 9 − 6 = 3 ton.",2,"Her doğru fark 1 puandır."),
("İki bağdaki azalmanın farklı olmasını asmaların kaynağına göre açıklayınız.","Yukarı bağdaki asmalar tek atadan gelir ve aynı özelliktedir; hastalık hepsini etkilemiştir. Aşağı bağda tohumdan yetişen asmalar farklıdır, bir bölümü dayanmıştır.",4,"Yalnız bir bağı doğru açıklayan 2 puan; 'biri dayanıklı' deyip üreme türüyle ilişki kurmayan 1 puan alır."),
("Bağcıya hem bol ürün alıp hem tehlikeyi azaltacağı bir dikim planı öneriniz.","Asmaları tek atadan değil, bol ürün veren birkaç farklı çeşitten alınan dallarla çoğaltabilir; böylece bir hastalık hepsini etkilemez.",3,"'Tohum eksin' yazıp ürün miktarını dikkate almayan 1 puan; farklı çeşit öneren ama gerekçe yazmayan 2 puan alır.")],"P60")
GEM["P61"]=("""One scene in a small forest clearing, side view with soil cutaway: a tall mature aspen tree at the left; from its long horizontal root running under the soil to the right, five slim young aspen trees have grown up in a row, getting smaller with distance. All six trees have identical leaf shape and identical bright yellow autumn colour. In the background a mixed group of other trees of the same leaf shape but in clearly different autumn stages: one green, one orange, one half bare. No text.""",[])
o("kanıt değerlendirme","orta","Bir orman mühendisi, sonbaharda titrek kavakların bir bölümünün aynı gün sarardığını fark ediyor. Toprağı kazınca resimdeki durumu görüyor.",
[("Öndeki kavakların nasıl çoğaldığını resimden bir kanıt kullanarak açıklayınız.","Genç kavaklar büyük ağacın toprak altındaki uzun kökünden çıkmıştır. Bu vejetatif üremedir.",3,"Kanıtı yazıp üreme türünü belirtmeyen ya da yalnız türü yazan 1 puan; 'eşeysiz' yazıp vejetatif demeyen 2 puan alır."),
("Öndeki kavakların aynı gün sararmasının nedenini açıklayınız.","Hepsi aynı atadan eşeysiz oluşmuştur, kalıtsal özellikleri aynıdır; aynı ortamda aynı zamanda sararırlar.",3,"'Yan yanalar' diyen 0 puan; 'aynı atadandır' deyip özelliklerle ilişki kurmayan 2 puan alır."),
("Arkadaki ağaçların farklı zamanlarda renk değiştirmesinden yararlanarak üremeleri hakkında bir tahminde bulununuz.","Büyük olasılıkla tohumdan, yani eşeyli üremeyle oluşmuşlardır; bu yüzden özellikleri farklıdır.",2,"'Farklı ağaçlardır' yazıp üreme türünü belirtmeyen 1 puan alır.")],"P61")
o("sınıflandırma ölçütü","orta","Bir öğrenci amip, tavşan, bira mayası, patates, planarya ve güvercini iki gruba ayırıyor: \"suda yaşayanlar\" ve \"karada yaşayanlar\". Öğretmeni üremeye göre yeni bir gruplama istiyor.",
[("Canlıları üreme türüne göre iki gruba ayırınız. (Patatesi yumruyla, planaryayı kopan parçasıyla çoğalıyor kabul ediniz.)","Eşeyli: tavşan, güvercin. Eşeysiz: amip, bira mayası, patates, planarya.",3,"Altı canlıdan 4-5'ini doğru yerleştiren 2 puan, 3'ünü doğru yerleştiren 1 puan alır."),
("Eşeysiz gruptaki dört canlının üreme türlerini yazınız.","Amip: bölünme. Bira mayası: tomurcuklanma. Patates: vejetatif üreme. Planarya: rejenerasyon.",4,"Her doğru canlı-tür eşlemesi 1 puandır."),
("İki grubun ortak bir özelliğini yazınız.","İki grupta da yeni bireyler oluşur ve tür devam eder.",1,"Kısmi puan yoktur.")])
