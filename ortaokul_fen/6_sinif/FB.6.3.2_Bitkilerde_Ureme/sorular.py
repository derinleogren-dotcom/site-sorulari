KOD="FB.6.3.2"; AD="Bitkilerde üreme, büyüme ve gelişme hakkında bilimsel çıkarım yapabilme"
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
GEM["P01"]=("""Textbook vertical cut-away of one large pink lily-like flower on a green stem, front view, all parts clearly separated. In the centre one pistil: swollen green base containing small white ovules, long style, sticky flat top. On each side two stamens: thin white filaments with yellow powdery oval sacs on top. Large pink petals, small green sepals under the petals. Four solid dark geometric markers with thin leader lines: a star pointing to a yellow sac on top of a filament, a triangle pointing to the sticky flat top of the pistil, a circle pointing to a pink petal, a square pointing to a green sepal at the base. No other markers.""",[])
q("yapı-görev eşleme","görselli","kolay","KG12",
"Bir arıcı, çiçeğe konan arının ayaklarına sarı tozların bulaştığını görüyor. Bu tozlar başka bir çiçeğe taşınınca tozlaşma gerçekleşiyor.\n\n**Çiçek kesitinde tozların alındığı ve tozlaşma için ulaşması gereken yerler hangi işaretlerdir?**",
["Alındığı yer yıldız, ulaşması gereken yer üçgen","Alındığı yer üçgen, ulaşması gereken yer yıldız","Alındığı yer daire, ulaşması gereken yer üçgen","Alındığı yer yıldız, ulaşması gereken yer kare"],
["Polenin üretildiği yer ile tutulduğu yeri ters eşler.","Renkli taç yaprakta polen üretildiğini sanır; taç yaprak böcekleri çeker.","Çanak yaprağı polenin tutulduğu yer sayar; o, tomurcuğu korur."],
"Sarı tozlar polendir ve erkek organın başçığında üretilir; kesitte başçık yıldızla gösterilmiştir. Tozlaşma, polenin dişi organın yapışkan tepeciğine ulaşmasıdır; tepecik üçgenle gösterilmiştir. Daire taç yaprağı, kare çanak yaprağı gösterir.","P01","işaretlerin çiçeğin hangi kısmında olduğu")

GEM["P02"]=("""Four equal panels in one row, each showing one whole plant in its habitat. Panel 1: a green fern with large feathery fronds in a shady forest. Panel 2: a low soft cushion of green moss on a wet stone. Panel 3: a white daisy with yellow centre in a meadow. Panel 4: a tall apple tree in full white-pink blossom. No text.""",["K","L","M","N"])
q("sınıflandırma","görselli","kolay","KG8",
"Botanik gezisinde her öğrenci gördüğü bitkileri çiçekli ve çiçeksiz olarak iki sütuna yazıyor. Ayla'nın fotoğrafladığı dört bitki de listeye girecektir.\n\n**Bitkilerin doğru gruplandırılması hangisidir?**",
["Çiçekli: M, N – Çiçeksiz: K, L","Çiçekli: M – Çiçeksiz: K, L, N","Çiçekli: K, M, N – Çiçeksiz: L","Çiçekli: K, N – Çiçeksiz: L, M"],
["Yalnız otsu bitkileri çiçekli sayar; ağaçlar da çiçek açabilir.","Büyük yaprakları nedeniyle eğrelti otunu çiçekli bitki sanır.","Papatyayı küçük boyundan ötürü çiçeksiz bitkilerle bir tutar."],
"M papatyadır, N çiçek açmış elma ağacıdır; ikisi de çiçekli bitkidir. K eğrelti otu, L kara yosunudur; bunlar çiçek açmaz. Bitkinin ağaç ya da ot olması gruplandırmayı değiştirmez, çiçek açıp açmadığına bakılır.","P02","dört bitkinin hangileri olduğu ve çiçeklerinin bulunup bulunmadığı")

GEM["P03"]=("""Two equal panels in one row showing close-ups of flowers on their plants. Panel 1: a grass-like plant with tiny pale-green flowers without coloured petals, long yellow sacs hanging out on thin threads, a light cloud of fine dust blowing to the right from them. Panel 2: a plant with large bright purple petals, a sweet nectar drop visible at the centre, short thick stamens inside the petals, a few sticky pollen lumps. No insects, no animals in either panel, no text.""",["K bitkisi","L bitkisi"])
q("karşılaştırma","görselli","orta","KG1",
"Bir ressam, doğa defterine iki ayrı bitkinin çiçeğini yakından çiziyor. Çizimlerde böcek bulunmuyor ama çiçeklerin yapısı tozlaşma hakkında ipucu veriyor.\n\n**İki bitkinin tozlaşması için en uygun yorum hangisidir?**",
["K rüzgârla, L böceklerle tozlaşır.","K böceklerle, L rüzgârla tozlaşır.","İki bitki de yalnız böceklerle tozlaşır.","İki bitki de yalnız rüzgârla tozlaşır."],
["Gösterişsiz çiçeğin böcek çekeceğini, renkli çiçeğin buna gereksinimi olmadığını sanır.","K'nin taç yaprağının ve bal özünün olmadığını dikkate almaz.","L'nin parlak rengini ve bal özünü ipucu olarak kullanmaz."],
"K'nin çiçekleri küçük ve renksizdir, dışarı sarkan başçıklarından ince polen havaya savrulur; bu, rüzgârla tozlaşmaya uygundur. L'nin büyük mor taç yaprakları ve bal özü böcekleri çeker, yapışkan poleni böceğe tutunur.","P03","çiçeklerin rengi, bal özü ve polen yapısı")

CIZ["P04"]=cizg([0,1,2,3,4],{"Günde 12 saat ışık":[10,14,19,25,32],"Günde 6 saat ışık":[10,12,14,17,20],"Günde 2 saat ışık":[10,11,12,12,12]},"Hafta","Boy (cm)")
q("veri yorumlama","grafikli","kolay","KG3",
"Fide yetiştiren bir işletme, aynı tür domates fidelerini üç bölmeye ayırıyor. Sıcaklık, su ve toprak aynı tutuluyor, yalnız günlük ışık süresi değiştiriliyor.\n\n**Ölçümlerden hangi sonuç çıkarılır?**",
["Denenen süreler içinde ışık arttıkça fideler daha çok uzamıştır.","Denenen süreler içinde ışık azaldıkça fideler daha çok uzamıştır.","Günde iki saat ışık alan fideler dört hafta boyunca hiç uzamamıştır.","Işık süresi değişince fidelerin son boyları birbirine eşit olmuştur."],
["Çizgileri tersinden eşler; 12 saat ışık alanların son boyu 32 cm'dir.","İki saatlik bölmede boyun 10 cm'den 12 cm'ye çıktığını okumaz.","Yalnız başlangıçtaki eşitliğe bakar; son boylar 32, 20 ve 12 cm'dir."],
"Bütün fideler 10 cm ile başlamıştır. Dördüncü haftada 12 saat ışık alanlar 32 cm, 6 saat alanlar 20 cm, 2 saat alanlar 12 cm olmuştur. Yalnız ışık değiştiğine göre bu farkın nedeni ışık süresidir. Sonuç yalnız denenen süreler için geçerlidir.","P04","üç bölmedeki boyların haftalara göre değişimi")

GEM["P05"]=("""Four equal panels in one row, deliberately in mixed order, all of the same pea plant in a garden. Panel 1: plant with white open flowers, no pods. Panel 2: a dry brown pod split open with round seeds falling onto soil. Panel 3: a small young plant with only a few leaves, no flowers. Panel 4: plant with green swelling pods, withered petals at the pod tips. No arrows, no text.""",["K","L","M","N"])
q("süreç sıralama","görselli","kolay","KG17",
"Bir televizyon ekibi, bezelyenin yaşam döngüsünü aylarca çekiyor. Montajda görüntüler karışıyor. Bölüm, toprağa yeni yerleşmiş genç bitkiyle başlayacaktır.\n\n**Görüntüler yaşam döngüsüne göre nasıl sıralanmalıdır?**",
["M – K – N – L","M – N – K – L","M – K – L – N","K – M – N – L"],
["Yeşil meyvenin çiçekten önce oluştuğunu sanır; meyve çiçekten gelişir.","Kuru meyvenin yeşil meyveden önce geldiğini düşünür.","Çiçekle başlar; bölümün genç bitkiyle başlaması istenmiştir."],
"M'de yalnız yaprakları olan genç bitki, K'de çiçekli bitki vardır. Tozlaşma ve döllenmeden sonra N'deki yeşil meyveler oluşur. L'de meyve kurumuş, tohumlar toprağa dökülmüştür. Uygun koşullarda bu tohumlardan yeni bitkiler çıkar ve döngü sürer.","P05","bitkinin her görüntüdeki gelişme aşaması")

GEM["P06"]=("""Three equal panels in one row about the same pumpkin variety, each panel divided into an upper and a lower half. Panel 1: upper half an open yellow flower with a bee near it; lower half a large pumpkin fruit. Panel 2: upper half the same yellow flower completely enclosed in a fine white mesh bag, bee outside; lower half a dried withered flower stalk with no fruit. Panel 3: upper half the same flower with the mesh bag partly opened and a hand touching the flower centre with a small brush full of yellow powder; lower half a large pumpkin fruit. No text.""",["1. çiçek","2. çiçek","3. çiçek"])
q("deney yorumlama","görselli","zor","KG3",
"Kabak yetiştiren bir çiftçi, dişi organı bulunan üç çiçekle deneme yapıyor. Üstte denemenin başı, altta bir ay sonrası görülüyor. Fileli çiçeklere böcek giremiyor.\n\n**Deneme, meyve oluşması için neyin gerekli olduğunu gösterir?**",
["Polenin dişi organa ulaşmasının","Polenin yalnız arıyla taşınmasının","Çiçeğin fileyle örtülmesinin","Çiçeğin fırçayla temizlenmesinin"],
["3. çiçekte arı olmadan da meyve oluştuğunu gözden kaçırır.","2. çiçek fileyle örtülüdür ama meyve vermemiştir.","Fırçadaki sarı tozu görmez; fırça temizlik için değil polen taşımak içindir."],
"1. çiçeğe polen arıyla, 3. çiçeğe fırçayla ulaşmış ve ikisinde de kabak oluşmuştur. 2. çiçeğe polen ulaşmamış, meyve oluşmamıştır. Ortak nokta arı ya da file değil, polenin dişi organa ulaşmasıdır. Tozlaşma olmazsa döllenme ve meyve oluşumu gerçekleşmez.","P06","çiçeklere yapılan uygulamalar ve oluşan meyveler")

CIZ["P07"]=cub(["0","2","4","6","8"],[18,34,52,61,62],"Ağaç başına meyve (kg)","Bahçeye konan kovan sayısı")
q("karar verme","grafikli","orta","KG13",
"Badem üreticileri, eşit büyüklükteki beş bahçeye farklı sayıda arı kovanı koyuyor. Bahçelerin toprağı, suyu ve ağaç sayısı aynıdır. Üreticiler her ağaçtan en az 50 kg ürün istiyor ama az kovan kiralamak da istiyor.\n\n**Üreticilere kaç kovan önerilmelidir?**",
["4","2","6","8"],
["İki kovanda ürün 34 kg'da kalır; 50 kg koşulu sağlanmaz.","Koşulu sağlar ama gereğinden çok kovan kiralanmış olur.","En yüksek ürüne bakar; en az kovan isteğini dikkate almaz."],
"En az 50 kg koşulunu 4, 6 ve 8 kovanlı bahçeler sağlar. Bunların içinde en az kovanlı olan 4 kovandır; ürün 52 kg'dır. Arılar polen taşıyarak tozlaşmayı artırır ama 6 kovandan sonra ürün neredeyse artmamıştır.","P07","kovan sayılarına karşılık gelen ürün miktarları")

GEM["P08"]=("""Three equal panels in one row showing the same cherry branch tip, close-up, cut-away of the flower base visible in each. Panel 1: open white flower, all petals present, the green swollen base small, with one tiny white ovule inside. Panel 2: petals falling off, stamens dry, green swollen base slightly larger with a small seed inside. Panel 3: a ripe red cherry on a stalk in cut-away, fleshy outside and one hard seed in the centre; no petals. No text.""",["1","2","3"])
q("neden-sonuç","görselli","orta","KG17",
"Kiraz bahçesinde çalışan bir teknisyen, işaretlediği tek bir çiçeği nisan ve haziran arasında üç kez kesit olarak çiziyor.\n\n**Çizimlere göre çiçeğin kısımlarının dönüşümü hangisidir?**",
["Yumurtalık meyveye, içindeki tohum taslağı tohuma dönüşmüştür.","Yumurtalık tohuma, içindeki tohum taslağı meyveye dönüşmüştür.","Taç yapraklar meyveye, erkek organ tohuma dönüşmüştür.","Taç yapraklar tohuma, yumurtalık çiçeğin sapına dönüşmüştür."],
["Dıştaki etli kısım ile içteki sert kısmı ters eşler.","Dökülen taç yaprakların etlendiğini sanır; çizimde bunlar düşmüştür.","Taç yaprağın içe girdiğini düşünür; tohum yumurtalığın içinde oluşur."],
"İlk çizimde şişkin yeşil yumurtalığın içinde küçük bir tohum taslağı vardır. Taç yapraklar düşerken yumurtalık büyümüş, sonunda etli kiraz olmuştur. Kirazın çekirdeğinin içindeki tohum, tohum taslağından gelişmiştir. Taç yaprak ve erkek organ görevini bitirip kurumuştur.","P08","çiçek kısımlarının üç zamandaki durumu")

def _harita(ax):
    ax.set_xlim(-.3,10.6); ax.set_ylim(-.9,5.6); ax.axis("off")
    ax.add_patch(Rectangle((0,0),10,5,fc="#eef5e6",ec="#444",lw=1.4))
    ax.add_patch(Rectangle((.25,2.1),.9,.8,fc="#f0c05a",ec="#333")); ax.text(.7,1.75,"Kovan",ha="center",fontsize=9.5,weight="bold")
    for x,n,a in ((2.4,"46","K"),(4.6,"33","L"),(6.8,"19","M"),(9.0,"8","N")):
        ax.add_patch(Circle((x,2.7),.62,fc="#7cb36b",ec="#333")); ax.text(x,2.7,a,ha="center",va="center",fontsize=12,weight="bold"); ax.text(x,1.45,n+" elma",ha="center",fontsize=9.5)
    ax.annotate("",(9,4.4),(.7,4.4),arrowprops=dict(arrowstyle="<->",lw=1.2)); ax.text(4.85,4.6,"400 m",ha="center",fontsize=9.5)
    ax.text(5,-.55,"Sayılar, 100 çiçekten kaçının elmaya dönüştüğünü gösterir.",ha="center",fontsize=9.3)
CIZ["P09"]=(_harita,(5.8,3.2))
q("çıkarım yapma","görselli","orta","KG15",
"Bir elma bahçesinin planında arı kovanı ile dört ağacın yeri gösterilmiştir. Ağaçların çeşidi, yaşı ve bakımı aynıdır. Arılar en çok kovanlarına yakın çiçekleri dolaşır.\n\n**Plandaki verileri en iyi hangi açıklama karşılar?**",
["Uzaktaki çiçeklere daha az polen taşındığı için daha az elma oluşmuştur.","Uzaktaki çiçeklere daha çok polen taşındığı için daha az elma oluşmuştur.","Yakındaki ağaçlar daha çok sulandığı için daha çok elma vermiştir.","Yakındaki ağaçların çiçekleri rüzgâr almadığı için elma vermiştir."],
["Tozlaşma arttıkça meyvenin azalacağını sanır.","Metinde bakımın aynı olduğu yazar; su farkı olduğu düşünülemez.","Rüzgâr hakkında bilgi yoktur; değişen, kovana uzaklıktır."],
"Kovana en yakın K'de 100 çiçekten 46'sı, en uzak N'de 8'i elma olmuştur. Bakım aynı, uzaklık farklıdır. Arılar yakın çiçekleri daha çok dolaştığı için uzak ağaçlarda tozlaşma azalmıştır. Tozlaşmayan çiçekte döllenme olmaz ve meyve oluşmaz.","P09","ağaçların kovana uzaklığı ve elmaya dönüşen çiçek sayısı")

CIZ["P10"]=tbl(["Bir saksıya verilen gübre","Yaprak sayısı","Yaprakların durumu"],[["0 g","9","Soluk yeşil"],["2 g","16","Canlı yeşil"],["4 g","21","Canlı yeşil"],["6 g","20","Canlı yeşil"],["8 g","11","Kenarları kurumuş"]],gw=[17,12,17])
q("hipotez sınama","tablolu","orta","KG10",
"Marul yetiştiren Kaya, \"Ne kadar çok gübre verirsem marullarım o kadar çok yaprak verir.\" diyor. Aynı boydaki marulları aynı ışık ve suyla büyütüp farklı miktarda gübre veriyor.\n\n**Kaya'nın düşüncesini çürüten karşılaştırma hangisidir?**",
["4 g ile 8 g","0 g ile 2 g","2 g ile 4 g","0 g ile 4 g"],
["Gübre artınca yaprak 9'dan 16'ya çıkmıştır; bu, düşünceyle uyumludur.","Yaprak sayısı 16'dan 21'e çıkmıştır; sonuç düşünceyi destekler.","Gübre artınca yaprak 9'dan 21'e çıkmıştır; çelişki yoktur."],
"Düşünceyi çürütmek için gübre arttığı hâlde yaprağın azaldığı bir durum gerekir. 4 g'da 21 yaprak varken 8 g'da 11 yaprak vardır ve kenarlar kurumuştur. Mineraller büyüme için gereklidir ama fazlası bitkiye zarar verir.","P10","gübre miktarına göre yaprak sayısı ve durumu")

q("öncüllü çıkarım","öncüllü","orta","KG17",
"Yağmurlu geçen bir ilkbaharda bademler çiçekteyken arılar iki hafta kovanlarından çıkamıyor. Bademlerin çoğu arılarla tozlaşır.\n\n**Bu durumda**\nI. Çiçeklere taşınan polen miktarının azalması\nII. Oluşan badem sayısının azalması\nIII. Çiçeklerin polen üretmeyi bırakması\n\n**sonuçlarından hangileri beklenir?**",
["I ve II","Yalnız I","I ve III","I, II ve III"],
["Tozlaşma azalınca meyvenin de azalacağını düşünemez, zinciri yarıda keser.","Polenin arı tarafından üretildiğini sanır; polen çiçekte oluşur.","Arı gelmeyince çiçeğin polen üretemeyeceğini düşünür."],
"Arılar çıkamayınca polen çiçekten çiçeğe daha az taşınır; I beklenir. Tozlaşma azalınca döllenme ve badem oluşumu da azalır; II beklenir. Polen erkek organda oluşur, arı yalnız taşır; arının gelmemesi polen üretimini durdurmaz, III beklenmez.")

CIZ["P12"]=kartlar([("1","Daha az çiçekte döllenme gerçekleşir."),("2","Çiçekli tarlaya öğle saatinde böcek ilacı atılır."),("3","Ayçiçekleri daha az tohum verir."),("4","Çiçeklere konan arıların sayısı azalır.")],h=1.25)
q("neden-sonuç","görselli","orta","KG17",
"Tarım müdürlüğü, ayçiçeği üreticilerine yanlış ilaçlamanın sonucunu dört kartla anlatıyor. Kartlar sunumda karışıyor.\n\n**Kartlar olayların oluş sırasına göre nasıl dizilmelidir?**",
["2 – 4 – 1 – 3","2 – 1 – 4 – 3","4 – 2 – 3 – 1","2 – 4 – 3 – 1"],
["Döllenmenin arılar azalmadan önce azaldığını düşünür; polen taşınması atlanmış olur.","Arıların ilaçtan önce azaldığını sanır; zinciri başlatan ilaçlamadır.","Tohumun döllenmeden önce oluştuğunu düşünür; tohum döllenmeden sonra oluşur."],
"Zinciri öğle saatinde yapılan ilaçlama başlatır; o saatte çiçeklerde arı çoktur. Arılar azalınca daha az polen taşınır ve daha az döllenme olur. Döllenme azalınca tohum da azalır. Bu, insan etkinliğinin bitkilerin üremesine olumsuz etkisidir.","P12","kartlarda yazan olaylar")

CIZ["P13"]=agac(["Polen, tepeciğe ulaşınca tozlaşma olur.","Döllenmeden sonra yumurtalık meyveye dönüşür.","Kara yosunu çiçekli bir bitkidir.","Çanak yaprak polen üretir.","Rüzgâr polen taşıyabilir.","Başçık dişi organın kısmıdır.","Bitkinin büyümesi için ışık gerekir."])
q("dallanmış ağaç","görselli","orta","KG8",
"Konu sonunda öğretmen, yedi ifadeli bir ağaç dağıtıyor. Öğrenci en soldaki ifadeden başlayıp her ifade için doğruysa D, yanlışsa Y yolundan gidiyor.\n\n**Bütün kararları doğru veren öğrenci hangi çıkışa ulaşır?**",
["2","1","3","4"],
["Çanak yaprağın polen ürettiğini kabul eder; polen başçıkta üretilir.","Meyvenin yumurtalıktan oluştuğunu yanlış sayar.","Meyve ifadesine Y verir, rüzgârla tozlaşmayı da kabul etmez."],
"İlk ifade doğrudur, D yolundan \"Döllenmeden sonra yumurtalık meyveye dönüşür.\" ifadesine gidilir. Bu da doğrudur, D yolu \"Çanak yaprak polen üretir.\" ifadesine çıkar. Polen başçıkta üretildiği için bu ifade yanlıştır, Y yolu 2 numaralı çıkışa götürür.","P13","ağaçtaki ifadeler ve yolların götürdüğü çıkışlar")

GEM["P14"]=("""Two equal panels in one row, side view of the same potted young bean plant on a table beside a window on the LEFT side with sunlight coming in. Panel 1: the stem and leaves clearly bend to the left toward the window. Panel 2: a hand has just turned the pot half way round, so the same bent stem now leans to the right, away from the window; a small mark (red dot) on the pot shows it was turned. No text.""",["10. gün","10. gün, saksı döndürülünce"])
q("varsayım","görselli","orta","KG5",
"Bir öğrenci pencere kenarındaki fasulyeyi on gün hiç yerinden oynatmıyor. Onuncu gün saksıyı yarım tur döndürüyor ve bir hafta daha aynı yerde bırakıyor.\n\n**Bu haftanın sonunda bitkinin nasıl görünmesi beklenir?**",
["Üst kısmı yeniden pencereye doğru yönelmiş","Üst kısmı pencereden iyice uzağa eğilmiş","Gövdesi büyümeyi bırakmış ve kısalmış","Döndürüldüğü andaki biçimini aynen korumuş"],
["Eğimin saksının yönüyle belirlendiğini sanır; bitki ışığa yönelir.","Saksının dönmesinin büyümeyi durduracağını düşünür.","Bitkinin yeni ışık yönüne tepki vermeyeceğini varsayar."],
"İlk on günde bitki, ışığın geldiği pencereye doğru büyümüştür. Saksı dönünce bitkinin ucu odanın içine bakar ama ışık yine pencereden gelir. Büyüme sürerken uç kısım yeniden ışığa yönelir. Işık, bitkinin büyümesini etkileyen temel bir faktördür.","P14","ışığın geldiği yön ve bitkinin eğimi")

CIZ["P15"]=tbl(["Saksı","Bitki","Mineral","Su","Işık"],[["1","Biber","Var","200 mL","8 saat"],["2","Biber","Yok","200 mL","8 saat"],["3","Biber","Yok","100 mL","8 saat"],["4","Patlıcan","Var","200 mL","8 saat"],["5","Biber","Var","200 mL","4 saat"]],gw=[8,11,10,10,10])
q("deney tasarımı","tablolu","kolay","KG11",
"Topraksız tarım kulübü, topraktan alınan minerallerin biberin büyümesine etkisini araştırıyor. Beş saksı hazırlanmıştır ama yalnız ikisi karşılaştırılacaktır.\n\n**Mineralin etkisini görmek için hangi saksılar seçilmelidir?**",
["1 ve 2","1 ve 3","1 ve 4","2 ve 5"],
["Mineralle birlikte su miktarı da değişmiştir; fark hangisinden bilinmez.","İkisinde de mineral vardır; değişen yalnız bitkinin türüdür.","Mineral değişirken ışık süresi de değişmiştir; iki değişken vardır."],
"Yalnız mineralin farklı olduğu iki saksı gerekir. 1 ve 2'de bitki, su ve ışık aynıdır; birinde mineral var, ötekinde yoktur. Sonuçta görülecek büyüme farkı minerale bağlanabilir. Öteki çiftlerde başka bir koşul da değişmiştir ya da mineral hiç değişmemiştir.","P15","saksılardaki bitki, mineral, su ve ışık koşulları")

CIZ["P16"]=cizelge([("Badem çiçeği",[(2,3.5,"Açık")]),("Ihlamur çiçeği",[(6,7,"Açık")]),("Kızılcık çiçeği",[(2.5,4,"Açık")]),("1. arı türü",[(3,8,"Uçuyor")]),("2. arı türü",[(5.5,9,"Uçuyor")])],"Ay başı",list(range(1,10)),gen=(5.9,2.9),xe=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl"])
q("veri yorumlama","grafikli","zor","KG15",
"Bir vadide üç bitkinin çiçeklerinin açık kaldığı ve iki yaban arısı türünün uçtuğu dönemler izleniyor. Üç bitki de yalnız bu iki arıyla tozlaşıyor.\n\n**1. arı türü vadiden kaybolursa üremesi en çok hangi bitkiler zarar görür?**",
["Badem ve kızılcık","Yalnız badem","Ihlamur ve kızılcık","Yalnız ıhlamur"],
["Kızılcığın da ilk arı türüyle aynı dönemde çiçekli olduğunu atlar.","Ihlamur açıkken ikinci arı türü de uçar; polen taşınmaya devam eder.","İki arının da uçtuğu dönemi, tozlaşmanın zorlaştığı dönem sanır."],
"Badem ve kızılcık şubat ile mart sonu arasında çiçeklidir. Bu dönemde yalnız 1. arı türü uçar; o kaybolursa poleni taşıyan kalmaz. Ihlamur haziranda açar ve o dönemde 2. arı türü de uçmaktadır. Bu yüzden ıhlamur en az etkilenen bitkidir.","P16","çiçeklerin açık olduğu ve arıların uçtuğu aylar")

GEM["P17"]=("""One wide forest cross-section scene: a dense group of tall pine trees with thick closed canopy; on the shaded forest floor beneath them several very small thin young pine seedlings, pale and few needles. On the right there is a gap where one big tree has fallen; a bright sunbeam reaches the ground there and several young pines of clearly greater height, dark green and bushy, are growing. Same soil and same stream water visible under both areas. No text.""",[])
q("çıkarım yapma","görselli","orta","KG18",
"Orman mühendisleri, on yıl önce aynı günde dikilmiş çam fidelerini inceliyor. Toprağın ve nemin ormanın her yerinde aynı olduğunu ölçüyorlar.\n\n**\"Fidelerin boy farkının nedeni ışıktır.\" diyen bir mühendis hangi kanıtı göstermelidir?**",
["Yüksek fidelerin, güneşin yere ulaştığı açıklıkta bulunması","Yüksek fidelerin, büyük ağaçların gövdelerine yakın olması","Kısa fidelerin, topraktaki suyun az olduğu yerde bulunması","Kısa fidelerin, uzun fidelerden daha sonra dikilmiş olması"],
["Uzun fideler gölgedeki gövdelerin yanında değil, devrilen ağacın açtığı alandadır.","Nem her yerde aynı ölçülmüştür; su farkı bu durumu açıklamaz.","Fidelerin hepsi aynı günde dikilmiştir; yaşları eşittir."],
"Fidelerin yaşı, toprağı ve nemi aynıdır. Resimde devrilen ağacın bıraktığı açıklığa güneş ışını iner ve oradaki fideler uzun, koyu yeşil ve gürdür. Gölgedekiler kısa ve soluktur. Farklı olan koşul ışıktır; kanıt, uzun fidelerin yeridir.","P17","uzun ve kısa fidelerin ışığa göre yeri")

q("bilgi yeterliliği","bağlam","zor","KG9",
"Bir seracı, çiçek açan ama hiç meyve vermeyen salatalıklarının sorununu bulmak istiyor. Seçtiği salatalık çeşidi böceklerle tozlaşır. Serada ışık, su, sıcaklık ve toprak mineralleri uygundur.\n\n**Sorunun nedenini bulmak için seracı önce neyi araştırmalıdır?**",
["Seraya tozlaşmayı sağlayan böceklerin girip girmediğini","Salatalık yapraklarının kaç santimetre uzunlukta olduğunu","Çiçeklerin çanak yapraklarının hangi renkte olduğunu","Seranın köydeki evlerden kaç metre uzakta olduğunu"],
["Yaprak boyu büyümeyi gösterir; meyvenin oluşmama nedenini açıklamaz.","Çanak yaprağın rengi polen taşınması hakkında bilgi vermez.","Evlere uzaklık bitkinin meyve vermesini belirleyen bir koşul değildir."],
"Bitkiler çiçek açtığına ve koşullar uygun olduğuna göre büyüme sorunu yoktur. Meyve oluşması için tozlaşma ve döllenme gerekir. Bu çeşit böceklerle tozlaştığından kapalı seraya böcek girmiyorsa polen taşınamaz. İlk araştırılacak bilgi budur.")

GEM["P19"]=("""One illustration of a child's paper model of a flower on a desk, front view: large red paper petals in a ring, small green paper sepals beneath, a green straw as stem, and inside the ring six thin white sticks with yellow pompoms on top. The very centre of the flower is clearly EMPTY: there is no pistil, no central green bottle-shaped part. Nothing else on the desk, no text.""",[])
q("model-benzetme","görselli","kolay","KG12",
"Selim, tam bir çiçek modeli yaptığını söylüyor. Çanak yaprak, taç yaprak ve erkek organı kâğıt, pipet ve ponponlarla göstermiş.\n\n**Selim'in modeline eklemesi gereken bölümün görevi hangisidir?**",
["Poleni tepeciğiyle tutmak ve tohumun oluştuğu yer olmak","Polen üretmek ve polenleri böceklere bulaştırmak","Tomurcuk hâlindeki çiçeği dıştan sarıp korumak","Renkleriyle böcekleri çiçeğe çekmek"],
["Erkek organ modelde altı çubuk ve ponponla zaten vardır.","Çanak yapraklar modelde kırmızı yaprakların altında yer almıştır.","Taç yapraklar modelde büyük kırmızı kâğıtlarla gösterilmiştir."],
"Modelde yeşil çanak yapraklar, kırmızı taç yapraklar ve sarı ponponlu erkek organlar vardır. Çiçeğin ortası boştur; dişi organ eksiktir. Dişi organın tepeciği poleni tutar, yumurtalığında tohum taslakları bulunur ve tohum burada oluşur.","P19","modelde hangi çiçek kısımlarının bulunduğu")

CIZ["P20"]=defter("Menekşe gözlemi",["1. adım: Aynı boydaki iki menekşeyi aynı toprağa diktim, ikisine de günde 50 mL su verdim.","2. adım: Birini 22 °C'lik odaya, ötekini 8 °C'lik balkona koydum.","3. adım: Odadaki 6 saat, balkondaki 10 saat ışık aldı.","4. adım: Bir ay sonra odadaki 5 cm, balkondaki 1 cm uzadı.","5. adım: Farkın tek nedeni sıcaklıktır."])
q("hata bulma","görselli","zor","KG4",
"Sıcaklığın büyümeye etkisini araştıran bir öğrenci, gözlem defterini arkadaşına okutuyor. Arkadaşı \"Ölçümlerin doğru ama deneyin kurulumunda bir yanlış var, bu yüzden son cümleni yazamazsın.\" diyor.\n\n**Kurulumdaki yanlış hangi adımdadır?**",
["3. adımda","1. adımda","2. adımda","4. adımda"],
["Boy, toprak ve suyun aynı olması yanlış değil, adil deneyin koşuludur.","Sıcaklığın farklı olması gerekir; araştırılan değişken budur.","Bu adım kurulumu değil, bir ay sonraki ölçümü anlatır."],
"Sıcaklığın etkisi araştırılıyorsa yalnız sıcaklık farklı olmalıdır. 3. adımda ışık süreleri de farklıdır: 6 saat ve 10 saat. Büyüme farkının sıcaklıktan mı ışıktan mı kaynaklandığı ayrılamaz. 5. adımdaki kesin yargı bu yüzden dayanaksızdır.","P20","deneyin adım adım yazılmış koşulları")

CIZ["P21"]=cub(["Işıksız çayır","Lambalı çayır"],{"Bir gecede gelen böcek":[120,45],"100 çiçekten tohum veren":[70,58]},"Sayı")
q("veri yorumlama","grafikli","zor","KG3",
"Araştırmacılar, gece böcekleriyle de tozlaşan bir yabani çiçeği iki benzer çayırda izliyor. Çayırlardan birine gece boyunca yanan sokak lambaları konmuştur. Gündüz gelen böcek sayısı iki çayırda aynıdır.\n\n**Grafikten çıkarılabilecek en uygun sonuç hangisidir?**",
["Gece ışığı böcek ziyaretini ve tohum oluşumunu azaltmıştır.","Gece ışığı bitkinin büyümesini hızlandırıp tohumu artırmıştır.","Tohum oluşumu yalnız gece gelen böceklere bağlıdır.","Lambalı çayırda gece hiç böcek görülmemiştir."],
["Işığın büyümeye gerekli olması bilgisini buraya taşır; grafikte tohum azalmıştır.","Lambalı çayırda böcek çok azaldığı hâlde 58 çiçek tohum vermiştir; gündüz böcekleri de etkilidir.","Lambalı çayırda bir gecede 45 böcek sayıldığını okumaz."],
"Lambalı çayırda gece gelen böcek 120'den 45'e, tohum veren çiçek 70'ten 58'e düşmüştür. Tohum böcek kadar çok azalmamıştır, çünkü gündüz gelen böcekler de polen taşır. İnsanların gece ışıklandırması bitkilerin üremesini olumsuz etkileyebilir.","P21","iki çayırdaki böcek ve tohum sayıları")

CIZ["P22"]=tbl(["Ağaç","Açan çiçek","Tozlaşan çiçek","Toplanan meyve"],[["Vişne","1200","500","310"],["Armut","800","290","140"],["Şeftali","600","350","220"]],gw=[10,12,14,14])
q("genellemeyi sınama","tablolu","zor","KG10",
"Dede ile torunu bahçedeki ağaçları konuşuyor. Dede, \"Bir çiçek tozlaştıysa ondan mutlaka meyve toplarsın.\" diyor. Torunu bütün yıl tuttuğu kayıtlara bakıyor.\n\n**Torunun kayıtları dedenin sözü hakkında neyi gösterir?**",
["Söz yanlıştır; üç ağaçta da meyve sayısı tozlaşan çiçekten azdır.","Söz yanlıştır; üç ağaçta da meyve sayısı tozlaşan çiçekten çoktur.","Söz doğrudur; en çok çiçek açan ağaç en çok meyveyi vermiştir.","Söz doğrudur; tozlaşan çiçek sayısı açan çiçekten azdır."],
["İki sütunu ters okur; vişnede 500 tozlaşmaya karşılık 310 meyve vardır.","Ağaçları birbiriyle karşılaştırır; sözün sınanması için aynı satıra bakılmalıdır.","Tozlaşma ile açan çiçeği karşılaştırır; söz meyve hakkındadır."],
"Söz doğru olsaydı her ağaçta meyve sayısı tozlaşan çiçek sayısına eşit olurdu. Vişnede 500'e 310, armutta 290'a 140, şeftalide 350'ye 220'dir. Tozlaşma meyve için gereklidir ama yetmez; döllenme ve meyvenin gelişmesi için uygun koşullar da gerekir.","P22","ağaçların tozlaşan çiçek ve meyve sayıları")

GEM["P23"]=("""Two items side by side on a wooden cutting board. Left: a round red tomato cut in half showing juicy flesh and many small pale seeds. Right: a carrot cut lengthwise in half showing a uniform orange inside with a slightly paler core and absolutely no seeds. No text, no knife.""",["Domates","Havuç"])
q("sınıflandırma","görselli","kolay","KG14",
"Mutfakta salata yapan Defne, kestiği sebzelerin bitkinin hangi kısmı olduğunu merak ediyor. Kitabında \"Meyve, çiçeğin yumurtalığından gelişir ve içinde tohum taşır.\" yazıyor.\n\n**Defne bu bilgiyle kestiği sebzeler için ne söyleyebilir?**",
["Domates meyvedir, havuç meyve değildir.","Havuç meyvedir, domates meyve değildir.","Domates de havuç da meyvedir.","Domates de havuç da meyve değildir."],
["Domatesin içindeki tohumları gözden kaçırır, havucun ortasını tohum sanır.","Yenen her bitki kısmını meyve sayar; havuçta tohum görülmez.","Mutfaktaki \"sebze\" adına bakar; bilimsel ölçüt tohum taşımasıdır."],
"Kitaptaki ölçüt, içinde tohum bulunmasıdır. Kesilen domateste çok sayıda tohum vardır; domates yumurtalıktan gelişen bir meyvedir. Havucun içinde tohum yoktur; havuç bitkinin köküdür. Mutfakta ikisine de sebze denmesi bu durumu değiştirmez.","P23","kesilen sebzelerin içinde tohum bulunup bulunmadığı")

q("karar verme","uzun şıklı","kolay","KG8",
"Bir belediye, boş bir arsayı tozlaşmaya yardım eden böcekler için bahçeye dönüştürecektir. Bahçede böceklerin ilkbahardan sonbahara kadar bal özü ve polen bulması isteniyor.\n\n**Bu amaca en uygun plan hangisidir?**",
["Farklı aylarda açan renkli çiçekler dikmek ve böcek ilacı kullanmamak","Yalnız nisanda açan renkli çiçekler dikmek ve böcek ilacı kullanmamak","Farklı aylarda açan renkli çiçekler dikmek ve her hafta böcek ilacı atmak","Eğrelti otu ve kara yosunu dikmek ve böcek ilacı kullanmamak"],
["Nisandan sonra bahçede besin kalmaz; süre koşulu sağlanmaz.","İlaç, polen taşıyan böcekleri de öldürür; amaçla çelişir.","Bu bitkiler çiçeksizdir; böcekler bal özü ve polen bulamaz."],
"Böceklerin aylarca besin bulması için değişik zamanlarda açan çiçekler gerekir. İlaç kullanılmaması böcekleri korur. Yalnız nisanda açan çiçekler süreyi karşılamaz, ilaçlama böcekleri azaltır, çiçeksiz bitkiler ise polen ve bal özü vermez.")

q("olumsuz kök","bağlam","kolay","KG2",
"Bir ilkbahar günü rüzgârla savrulan çam poleni arabaların üstünü sarıya boyuyor. Aynı saatlerde meyve bahçesinde arılar, kelebekler ve küçük kuşlar çiçekten çiçeğe dolaşıyor.\n\n**Aşağıdakilerden hangisi polenin taşınmasına yardım <u>etmez</u>?**",
["Toprağın mineral bakımından zengin olması","Rüzgârın çiçeklere doğru esmesi","Kelebeğin değişik çiçeklere konması","Bahçıvanın polenli fırçayı çiçeklere değdirmesi"],
["Çam poleninin havada savrulduğunu dikkate almaz; rüzgâr polen taşır.","Yalnız arıların polen taşıdığını sanır; kelebekler de taşır.","İnsanların elle tozlaşma yapabildiğini bilmez."],
"Polen rüzgâr, böcek, kuş ve insan yardımıyla bir çiçekten ötekine taşınabilir. Topraktaki mineraller bitkinin büyümesi ve gelişmesi için gereklidir ama poleni bir yerden bir yere götürmez. Bu yüzden toprağın zenginliği taşınmayı sağlamaz.")
GEM["P26"]=("""One wide illustration of a mountain meadow seen from slightly above, divided by a low rope fence running through the middle. Left side of the fence: dense colourful wildflowers in full bloom with several butterflies and bees. Right side: the same meadow with footprints and tyre tracks, a picnic blanket, flattened broken plants, bare brown soil patches, only two small flowers, no insects, a person walking away holding a big bunch of picked wildflowers. No text.""",[])
q("neden-sonuç","görselli","kolay","KG5",
"Bir yaylada çayırın yarısı iple çevrilip ziyaretçilere kapatılıyor, öteki yarısı açık bırakılıyor. İki yıl sonra yaylaya çıkan bir gazeteci bu manzarayı çiziyor.\n\n**Açık bırakılan bölüm böyle kullanılmaya devam ederse gelecek yıl ne beklenir?**",
["Çiçekler azaldığı için oluşan tohum ve yeni bitki sayısı da azalır.","Çiçekler toplandığı için kalan bitkiler daha çok tohum verir.","Toprak ezildiği için bitkiler köklerini daha kolay geliştirir.","Böcekler azaldığı için polen çiçekler arasında daha çok taşınır."],
["Koparılan çiçeğin tohum veremeyeceğini, geriye çok az çiçek kaldığını düşünmez.","Sıkışan toprağın kök gelişimini kolaylaştırdığını sanır; bitkiler çiğnenmiştir.","Poleni böceklerin taşıdığını unutur; böcek azalınca taşınma da azalır."],
"Açık bölümde bitkiler çiğnenmiş, çiçekler koparılmış, böcek kalmamıştır. Çiçek koparılınca tohum oluşamaz; böcek azalınca kalan çiçeklerde tozlaşma güçleşir. Bu yüzden gelecek yıl daha az yeni bitki çıkması beklenir. Kapalı bölüm, korumanın etkisini gösterir.","P26","iki bölümdeki bitki, böcek ve toprak durumu")

CIZ["P27"]=tbl(["Hafta","Boy (cm)","Yaprak","Çiçek","Meyve"],[["2","8","4","0","0"],["4","21","10","0","0"],["6","38","18","3","0"],["8","45","22","9","2"],["10","45","22","6","8"]],gw=[8,10,9,9,9])
q("çıkarım yapma","tablolu","orta","KG2",
"Bir biber fidesi on hafta izleniyor. Öğretmen, büyümeyi \"boy ve yaprak sayısının artması\", gelişmeyi ise \"çiçek ve meyve gibi yeni yapıların oluşması\" diye tanımlıyor.\n\n**Bu tanımlara göre 8. ve 10. haftalar arasında fidede ne olmuştur?**",
["Büyüme durmuş ama gelişme sürmüştür.","Gelişme durmuş ama büyüme sürmüştür.","Büyüme de gelişme de sürmüştür.","Büyüme de gelişme de durmuştur."],
["Tanımları ters kullanır; bu aralıkta boy ve yaprak sayısı değişmemiştir.","Meyve sayısının artışını boy uzaması gibi yorumlar; boy 45 cm'de kalmıştır.","Yalnız boy sütununa bakar; meyve sayısı 2'den 8'e çıkmıştır."],
"8. ve 10. haftalarda boy 45 cm, yaprak sayısı 22'dir; büyüme durmuştur. Aynı aralıkta çiçeklerin bir kısmı meyveye dönüşmüş, meyve 2'den 8'e çıkmıştır; gelişme sürmüştür. Bitkinin yaşamında büyüme ve gelişme aynı hızda ilerlemeyebilir.","P27","haftalara göre boy, yaprak, çiçek ve meyve sayıları")

CIZ["P28"]=tbl(["Çiçeğin kısmı","Yazılan görev"],[["Çanak yaprak","Tomurcuğu dıştan korur."],["Taç yaprak","Rengiyle böcekleri çeker."],["Başçık","Taşınan poleni yapışkan yüzeyinde tutar."],["Tepecik","İçinde polen üretir."],["Yumurtalık","Tohum taslaklarını taşır."]],gw=[14,30])
q("hata bulma","tablolu","kolay","KG4",
"Sınıf panosu için hazırlanan görev listesinde iki satırın açıklaması birbirine karışmıştır. Liste asılmadan önce düzeltilecektir.\n\n**Listenin doğru olması için hangi iki satırın görevi yer değiştirmelidir?**",
["Başçık ile tepecik","Çanak yaprak ile taç yaprak","Tepecik ile yumurtalık","Taç yaprak ile başçık"],
["Koruma ve böcek çekme görevleri listede doğru satırlardadır.","Yumurtalığın görevi doğru yazılmıştır; tohum taslakları yumurtalıktadır.","Taç yaprağın renkli olma görevi doğrudur; yalnız başçığın görevi yanlıştır."],
"Polen, erkek organın başçığında üretilir. Taşınan polen, dişi organın yapışkan tepeciğinde tutulur. Listede bu iki görev ters yazılmıştır. Çanak yaprak, taç yaprak ve yumurtalık satırları doğrudur.","P28","çiçek kısımlarının karşısına yazılan görevler")

CIZ["P29"]=cizg([0,1,2,3,4,5,6,7],{"K saksısı":[5,8,11,14,17,20,23,26],"L saksısı":[5,8,11,14,15,15,15,15]},"Hafta","Boy (cm)")
q("veri yorumlama","grafikli","zor","KG6",
"İki saksıdaki kadife çiçekleri aynı koşullarda büyütülürken bir çalışan yanlışlıkla saksılardan birini sulamayı bırakıyor. Ne zaman bıraktığını hatırlamıyor. Susuz kalan bitki, bir hafta içinde yavaşlayıp sonra uzamayı durduruyor.\n\n**Sulama hangi saksıda, yaklaşık kaçıncı haftanın sonunda bırakılmıştır?**",
["L saksısında, 3. haftanın sonunda","L saksısında, 5. haftanın sonunda","K saksısında, 3. haftanın sonunda","L saksısında, 1. haftanın sonunda"],
["Uzamanın bütünüyle durduğu dönemin içini seçer; yavaşlama daha önce başlamıştır.","K'nin boyu her hafta 3 cm artmıştır; bu saksı sulanmaya devam etmiştir.","1. haftada iki saksının boyu eşittir ve ikisi de aynı hızla uzamaktadır."],
"İki saksı da 3. haftaya kadar haftada 3 cm uzamış ve 14 cm olmuştur. K uzamayı sürdürürken L 4. haftada yalnız 1 cm uzamış, sonra 15 cm'de kalmıştır. Yavaşlama 3. haftadan sonra başladığına göre sulama 3. haftanın sonunda bırakılmıştır.","P29","iki saksıdaki bitkilerin haftalık boyları")

CIZ["P30"]=mini([("K",[0,2,4,6,8],[2,10,60,140,150]),("L",[0,2,4,6,8],[2,40,80,120,160]),("M",[0,2,4,6,8],[2,90,130,145,150]),("N",[0,2,4,6,8],[2,10,60,150,90])],"Hafta","Boy (cm)",ym=165)
q("temsil dönüştürme","grafikli","zor","KG7",
"Bir çiftçi ayçiçeğini şöyle anlatıyor: \"İlk iki hafta çok yavaş uzadı, sonra hızla boy attı. Sekizinci haftaya doğru uzaması neredeyse durdu ve çiçeğini açtı.\"\n\n**Çiftçinin anlattığı büyümeyi gösteren grafik hangisidir?**",
["K","L","M","N"],
["Her iki haftada eşit uzama vardır; ilk haftalardaki yavaşlık görülmez.","En hızlı uzama ilk iki haftadadır; anlatılanın tersidir.","Son iki haftada boy kısalmıştır; çiftçi yalnız uzamanın durduğunu söyler."],
"Aranan grafikte başta az, ortada çok, sonda çok az artış olmalıdır. K'de boy iki haftada 2 cm'den 10 cm'ye, sonraki dört haftada 140 cm'ye, son iki haftada yalnız 150 cm'ye çıkmıştır. L düzenli artar, M başta hızlıdır, N'de ise boy sonda azalır.","P30","boyun dört grafikteki değişim biçimi")

q("hipotez sınama","uzun şıklı","orta","KG18",
"Bir köyde kavun üreticisi, \"Kavunlarımın azalmasının nedeni polen taşıyan böceklerin azalmasıdır.\" diye düşünüyor. Tarlasını iki eş bölüme ayırıp deneme yapıyor.\n\n**Hangi sonuç üreticinin düşüncesini destekler?**",
["Elle polen taşınan bölümde daha çok kavun oluşması","Elle polen taşınan bölümde daha az kavun oluşması","Çok sulanan bölümde yaprakların daha büyük olması","İki bölümde de eşit sayıda kavun oluşması"],
["Polen taşınınca ürünün azalması düşünceyi destekleyemez, ona ters düşer.","Yaprak büyüklüğü sulamayla ilgilidir; polen taşınması hakkında bilgi vermez.","Sonuç eşitse polen eksikliği sorunun nedeni değildir; düşünce desteklenmez."],
"Sorun polen taşınmasının azalması ise, polen elle taşındığında ürün artmalıdır. Elle tozlaştırılan bölümde daha çok kavun oluşması bu beklentiye uyar. Eşit ya da daha az kavun, sorunun başka bir nedenden geldiğini düşündürür.")

q("kural çıkarma","bağlam","orta","KG14",
"Bir bahçıvan üç bitkisini not ediyor: Gece açan, beyaz, güçlü kokulu hanımeline gece kelebekleri gelir. Kırmızı, boru biçimli çiçeğe uzun gagalı kuş gelir. Mor, geniş çiçeğe gündüz arı gelir.\n\n**Bu notlardan çıkan kural hangisidir?**",
["Çiçeğin özellikleri, onu tozlaştıran canlıya uygundur.","Çiçeğin büyüklüğü, vereceği tohum sayısına eşittir.","Bütün çiçekler aynı canlı tarafından tozlaştırılır.","Yalnız renkli taç yapraklı çiçekler tozlaşabilir."],
["Notlarda tohum sayısı hakkında hiçbir bilgi verilmemiştir.","Üç çiçeğe üç farklı canlı gelmiştir; not bu genellemeye uymaz.","Beyaz hanımeli de tozlaşır; ayrıca rüzgârla tozlaşan renksiz çiçekler vardır."],
"Üç örnekte de çiçeğin rengi, biçimi, kokusu ve açılma zamanı ona gelen canlıyla uyumludur. Gece kelebeği koku ve beyaz renkle çiçeği bulur, uzun gaga boru biçimine uyar, arı gündüz açan geniş çiçeğe konar. Ortak kural bu uygunluktur.")

GEM["P33"]=("""Three equal panels in one row showing apples, each apple cut in half horizontally so the star-shaped core is visible, plus the whole apple shape above. Panel 1: whole apple round and symmetrical, large; cut half shows a five-chamber core with many (nine) dark seeds. Panel 2: whole apple small and lopsided, one side clearly flatter; cut half shows only two seeds, both on the fuller side. Panel 3: whole apple medium, slightly lopsided; cut half shows five seeds. No text.""",["K","L","M"])
q("çıkarım yapma","görselli","zor","KG6",
"Elmanın içindeki her tohum, bir polenin yumurtalığa ulaşmasıyla başlayan bir döllenme sonucu oluşur. Bir çiftçi, aynı ağaçtan topladığı üç elmayı keserek inceliyor.\n\n**Elmaların geldiği çiçekler, aldıkları etkili polen miktarına göre çoktan aza nasıl sıralanır?**",
["K, M, L","L, M, K","M, K, L","K, L, M"],
["Az tohumlu, eğri elmanın çok polen aldığını sanır; sıralama terstir.","Orta boy elmayı başa alır; oysa K'de daha çok tohum vardır.","M'nin tohumlarının L'dekinden çok olduğunu gözden kaçırır."],
"Tohum sayısı, gerçekleşen döllenme sayısını gösterir. K'de dokuz, M'de beş, L'de iki tohum vardır. Demek ki en çok etkili polen K'nin çiçeğine ulaşmıştır. Az tohumlu elmanın bir yanı iyi gelişmemiştir; tozlaşma yalnız meyve sayısını değil, biçimini de etkiler.","P33","elmalardaki tohum sayısı")

def _don(ax):
    y=[6,7,4,-3,2,5,8]; ax.plot(range(1,8),y,"-o",color=R[0],lw=2); ax.axhline(0,c="k",lw=1)
    for a,b in zip(range(1,8),y): ax.text(a,b+.6 if b>0 else b-1.3,str(b).replace("-","−"),ha="center",fontsize=9.5)
    ax.set_ylim(-6,11); ax.set_yticks([-4,-2,0,2,4,6,8,10],["−4","−2","0","2","4","6","8","10"]); ax.set_xticks(range(1,8)); ax.set_xlabel("Nisan ayının günleri"); ax.set_ylabel("Gecenin en düşük\nsıcaklığı (°C)"); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
CIZ["P34"]=(_don,(5.4,2.9))
q("neden-sonuç","grafikli","kolay","KG15",
"Kayısı çiçeği −2 °C'nin altında donar ve dişi organı ölür. Bir köyde kayısılar nisanın ilk haftasında çiçektedir. Köylüler o yıl neredeyse hiç kayısı alamamıştır.\n\n**Çiçeklerin zarar gördüğü gün ve bunun sonucu hangisidir?**",
["4. gün; dişi organ öldüğü için meyve oluşmamıştır.","4. gün; dişi organ öldüğü için polen üretilmemiştir.","5. gün; çiçekler donduğu için meyve oluşmamıştır.","7. gün; çiçekler ısındığı için meyve oluşmamıştır."],
["Polenin dişi organda üretildiğini sanır; polen erkek organda oluşur.","5. gün sıcaklık 2 °C'dir; donma sınırının altına inmemiştir.","7. günün 8 °C'si zararlı değildir; zarar düşük sıcaklıktan gelir."],
"Grafikte yalnız 4. gün sıcaklık −3 °C olmuş, −2 °C'nin altına inmiştir. O gece çiçeklerin dişi organı ölmüştür. Meyve dişi organın yumurtalığından geliştiği için kayısı oluşamamıştır. Sıcaklık, bitkilerin üremesini etkileyen bir faktördür.","P34","gecelerin en düşük sıcaklıkları")

GEM["P35"]=("""One large close-up of a honeybee sitting in the centre of a big yellow squash blossom, seen from the side with the front petals cut away. The bee's hairy body and hind legs are clearly covered with yellow pollen grains; its long tongue reaches down into a clear nectar drop at the bottom of the flower; its back is touching the sticky top of the flower's central pistil, where a few pollen grains are stuck. No text.""",[])
q("öncüllü çıkarım","öncüllü","orta","KG12",
"Bir belgeselde arının çiçekteki hâli çok yakından gösteriliyor. Yönetmen, \"İki taraf da bu karşılaşmadan yararlanır.\" diyor.\n\n**Görüntüye göre**\nI. Arı, çiçekten besin olarak bal özü alır.\nII. Arının gövdesindeki polenler dişi organa ulaşabilir.\nIII. Arı, çiçeğin içinde polen üretir.\n\n**açıklamalarından hangileri yapılabilir?**",
["I ve II","Yalnız II","I ve III","I, II ve III"],
["Arının dilini uzattığı damlayı fark etmez; arı bal özüyle beslenir.","Polenin arının ürünü olduğunu sanır, dişi organa yapışan polenleri görmez.","Arının tüylerindeki poleni onun ürettiğini düşünür; polen başçıkta oluşur."],
"Arının dili çiçeğin dibindeki bal özü damlasına uzanır; I yapılabilir. Sırtı dişi organın yapışkan ucuna değmekte ve polenler oraya yapışmaktadır; II yapılabilir. Polen çiçeğin erkek organında üretilir, arı onu yalnız taşır; III yapılamaz.","P35","arının dilinin, tüylerinin ve sırtının değdiği yerler")

CIZ["P36"]=tbl(["Göl kıyısı","Kıyıya atılan atık","Su kamışının boyu","m² başına kamış"],[["Kuzey koyu","Yok","210 cm","48"],["İskele yanı","Az","170 cm","31"],["Fabrika önü","Çok","90 cm","7"]],gw=[13,14,14,13])
q("öncüllü çıkarım","öncüllü","kolay","KG3",
"Çevre kulübü, bir gölün üç kıyısında su kamışlarını sayıp ölçüyor. Kıyıların derinliği ve aldığı güneş aynıdır.\n\n**Tablodaki verilere göre**\nI. Atığın çok olduğu kıyıda kamışlar daha kısadır.\nII. Atığın olmadığı kıyıda kamışlar daha sık yetişmiştir.\nIII. İskele yanındaki atık kamışları hiç etkilememiştir.\n\n**ifadelerinden hangileri söylenebilir?**",
["I ve II","Yalnız I","II ve III","I, II ve III"],
["Yalnız boy sütununu okur; kuzey koyunda metrekarede 48 kamış vardır.","İskele yanında boy ve sayının kuzey koyundan az olduğunu görmez.","Az atığın etkisi olmadığını varsayar; değerler azalmıştır."],
"Fabrika önünde boy 90 cm, kuzey koyunda 210 cm'dir; I söylenebilir. Atık olmayan kıyıda metrekarede 48 kamış vardır; II söylenebilir. İskele yanında boy 170 cm ve sayı 31'dir, iki değer de kuzey koyundan küçüktür; III söylenemez. İnsan etkinliği bitkilere zarar verebilir.","P36","kıyılardaki atık miktarı, kamış boyu ve sayısı")

q("doğru-yanlış dizisi","bağlam","kolay","KG8",
"Bilgi yarışmasında sunucu üç cümle okuyor. Yarışmacılar doğru cümleye D, yanlış cümleye Y kartı kaldırıyor.\n(…) Döllenme olmadan önce polenin tepeciğe ulaşması gerekir.\n(…) Tohum, taç yaprakların kurumasıyla oluşur.\n(…) Rüzgârla tozlaşan bitkiler de çiçekli bitkidir.\n\n**Yarışmacılar kartları hangi sırayla kaldırmalıdır?**",
["D – Y – D","D – D – Y","Y – Y – D","D – Y – Y"],
["Dökülen taç yaprağı tohumun kaynağı sayar, rüzgârla tozlaşanı çiçeksiz sanır.","Döllenmenin tozlaşmadan önce gerçekleştiğini düşünür.","Gösterişsiz çiçekleri çiçekten saymaz; buğday da çiçekli bitkidir."],
"Birinci cümle doğrudur; önce tozlaşma, sonra döllenme olur. İkinci cümle yanlıştır; tohum, yumurtalıktaki tohum taslağından gelişir. Üçüncü cümle doğrudur; buğday ve mısır rüzgârla tozlaşan çiçekli bitkilerdir, çiçekleri yalnızca gösterişsizdir.")

CIZ["P38"]=defter("Bitkilerin etiket bilgileri",["Aloe: Günde 6-8 saat güneş ister. İki haftada bir sulanır.","Eğrelti: Doğrudan güneşi sevmez. Toprağı hep nemli olmalıdır.","Begonya: Aydınlık ama gölgeli yer ister. Haftada bir sulanır.","Fesleğen: Günde 6-8 saat güneş ister. Her gün sulanır."])
q("karar verme","görselli","orta","KG8",
"Güneye bakan balkonuna bitki alacak bir öğretmen, balkonun günde yedi saat doğrudan güneş aldığını ölçüyor. Sık sık on günlük gezilere çıktığı için bitkisini her gün sulayamıyor.\n\n**Öğretmen için en uygun bitki hangisidir?**",
["Aloe","Eğrelti","Begonya","Fesleğen"],
["Doğrudan güneş ve kuruyan toprak bu bitkiye uygun değildir.","Gölgeli yer ister ve haftada bir sulanması gerekir.","Güneş isteği uygundur ama gezide her gün sulanamaz."],
"Balkonda yedi saat doğrudan güneş vardır; bunu isteyen bitkiler aloe ve fesleğendir. Öğretmen on gün boyunca sulama yapamaz. Fesleğen her gün, aloe iki haftada bir su ister. İki koşula da uyan bitki aloedir.","P38","bitkilerin güneş ve su isteği")

def _boylar(ax):
    ax.set_xlim(0,12.4); ax.set_ylim(-4.5,37); ax.set_ylabel("Boy (cm)"); ax.set_yticks(range(0,36,5)); ax.grid(axis="y",alpha=.45); ax.set_xticks([])
    ax.spines[["top","right","bottom"]].set_visible(False); ax.axhline(0,c="#6b4a2b",lw=3)
    for x,h,e in ((1.3,5,"İlk gün"),(3.1,15,"4 hafta\nsonra"),(5.6,10,"İlk gün"),(7.4,25,"4 hafta\nsonra"),(9.7,20,"İlk gün"),(11.4,30,"4 hafta\nsonra")):
        ax.plot([x,x],[0,h],c="#2e7d32",lw=4,solid_capstyle="round")
        for y in np.linspace(h*.35,h*.92,3): ax.add_patch(matplotlib.patches.Ellipse((x+.3,y),.6,1.7,angle=25,fc="#7cb36b",ec="#2e7d32")); ax.add_patch(matplotlib.patches.Ellipse((x-.3,y),.6,1.7,angle=-25,fc="#7cb36b",ec="#2e7d32"))
        ax.text(x,-.8,e,ha="center",va="top",fontsize=9)
    for x,a in ((2.2,"Nane"),(6.5,"Kekik"),(10.55,"Adaçayı")): ax.text(x,34.5,a,ha="center",fontsize=11,weight="bold")
CIZ["P39"]=(_boylar,(5.9,3.7))
q("karşılaştırma","görselli","zor","KG1",
"Aktarlık bitki yetiştiren bir kadın, üç bitkisinin boyunu dört hafta arayla ölçüp çiziyor. En hızlı uzayanı bulmak için iki ölçüt kullanıyor: boyun kaç cm arttığı ve ilk boyun kaç katına çıktığı.\n\n**Bu ölçütlere göre birinci olan bitkiler hangileridir?**",
["cm artışında kekik, kat artışında nane","cm artışında nane, kat artışında kekik","cm artışında adaçayı, kat artışında nane","İki ölçütte de kekik"],
["Ölçütleri ters eşler; nane 10 cm, kekik 15 cm uzamıştır.","Son boyu en büyük olanı seçer; adaçayı yalnız 10 cm uzamıştır.","Kekiğin 2,5, nanenin 3 katına çıktığını hesaplamaz."],
"Nane 5 cm'den 15 cm'ye, kekik 10 cm'den 25 cm'ye, adaçayı 20 cm'den 30 cm'ye çıkmıştır. Artışlar 10, 15 ve 10 cm'dir; en büyüğü kekiktedir. Son boy ilk boyun nanede 3, kekikte 2,5, adaçayında 1,5 katıdır; en büyüğü nanededir.","P39","üç bitkinin ilk ve son boyları")

q("yapı-görev eşleme","bağlam","kolay","KG12",
"Bir çiçekte polen üretilir. **Polenin üretildiği organ ile meyveye dönüşen kısım hangi seçenekte sırasıyla verilmiştir?**",
["Erkek organ – yumurtalık","Dişi organ – yumurtalık","Erkek organ – tepecik","Taç yaprak – çanak yaprak"],
["Polenin dişi organda üretildiğini sanır; dişi organ poleni alır.","Tepecik poleni tutar; meyve ise yumurtalıktan gelişir.","Renkli yapraklarla koruyucu yaprakları üreme yapısı sayar."],
"Polen, erkek organın başçığında oluşur. Tozlaşma ve döllenmeden sonra dişi organın yumurtalığı büyüyüp meyveye dönüşür. Tepecik yalnız poleni tutar; taç ve çanak yapraklar üremeye yardımcı ya da koruyucu yapılardır.",baglam=False)

q("varsayım","uzun şıklı","zor","KG5",
"Bir adada iki bitki yetişir: Mısırın poleni rüzgârla, adaya özgü mavi bir çiçeğin poleni yalnız bir kelebek türüyle taşınır. Yanlış ilaçlama yüzünden bu kelebek adada tamamen yok olur.\n\n**Bundan sonraki yıllarda iki bitki için ne beklenir?**",
["Mavi çiçek tohum veremeyip azalır, mısır tohum vermeyi sürdürür.","Mısır tohum veremeyip azalır, mavi çiçek tohum vermeyi sürdürür.","Mavi çiçek polenini artık rüzgârla taşıtıp mısır gibi çoğalır.","İki bitki de tohum veremez, çünkü tozlaşma yalnız böceklerle olur."],
["Tozlaşma yollarını ters eşler; mısırın kelebeğe gereksinimi yoktur.","Çiçeğin tozlaşma yolunu kısa sürede değiştirebileceğini sanır.","Rüzgârın da polen taşıdığını unutur; mısır etkilenmez."],
"Mavi çiçeğin polenini yalnız bu kelebek taşır. Kelebek yok olunca tozlaşma ve döllenme olmaz, tohum oluşmaz; bitki yıllar içinde azalır. Mısır rüzgârla tozlaştığı için kelebeğin yok olmasından etkilenmez. Tek bir canlıya bağlı tozlaşma bitkiyi tehlikeye açık bırakır.")

GEM["P42"]=("""Top view looking straight down into one single open lily flower: six large orange petals arranged like a star; in the centre one pistil with a dark three-lobed sticky top; around it exactly six stamens with long brown pollen sacs, evenly spaced. Three solid dark geometric markers with thin leader lines: a star at the pistil's top, a triangle at one of the brown pollen sacs, a circle at a petal. Flat plain background, no stem visible, no text.""",[])
q("yapı-görev eşleme","görselli","orta","KG16",
"Zambak üreticisi, çiçeğin kendi poleniyle tozlaşmasını istemiyor. Bu yüzden çiçek açılır açılmaz bazı parçaları makasla kesip atıyor; dişi organa dokunmuyor. Çiçek yukarıdan görünmektedir.\n\n**Üretici hangi parçaları, kaç tane kesmelidir?**",
["Üçgenle gösterilenden altı tane","Yıldızla gösterilenden bir tane","Daireyle gösterilenden altı tane","Üçgenle gösterilenden bir tane"],
["Dişi organın tepeciğini keser; bu durumda çiçek hiç tozlaşamaz.","Taç yaprakları keser; polen üretimi yine sürer.","Yalnız bir başçığı keser; kalan beşi polen vermeye devam eder."],
"Polen, erkek organların başçıklarında üretilir. Yukarıdan bakınca başçıklar kahverengi uzun parçalar olarak görünür ve üçgenle gösterilmiştir. Resimde altı tane sayılır; hepsi kesilmelidir. Yıldız dişi organın tepeciğini, daire taç yaprağı gösterir.","P42","işaretlerin gösterdiği yapılar ve erkek organ sayısı")

CIZ["P43"]=akis([(1.3,3.6,"Yaz: Tohumlar olgunlaşır",13),(5,3.6,"Sonbahar: Tohumlar toprağa düşer",15),(8.7,3.6,"Kış: Tohumlar toprakta bekler",15),(8.7,1.1,"Mart: Genç bitki yapraklanır",15),(5,1.1,"Nisan: Çiçek açar, arılar gelir",15),(1.3,1.1,"Mayıs: Yumurtalık büyür, meyve olur",15)],
[((2.5,3.6),(3.6,3.6)),((6.4,3.6),(7.3,3.6)),((8.7,2.95),(8.7,1.75)),((7.3,1.1),(6.4,1.1)),((3.6,1.1),(2.7,1.1)),((1.3,1.75),(1.3,2.95))],(-.2,10.2),(.2,4.5),(5.9,2.7))
q("varsayım","görselli","zor","KG17",
"Yol kenarında yetişen yabani gelincik için yıllık bir yaşam döngüsü çiziliyor. Belediye, yol kenarındaki otları yılda bir kez kökünden biçecek ve bunu gelinciğin gelecek yıl da çıkmasını engellemeyecek bir zamanda yapmak istiyor.\n\n**Döngüye göre biçim için en uygun zaman hangisidir?**",
["Sonbaharda, tohumlar toprağa düştükten sonra","Nisanda, çiçekler açtıktan hemen sonra","Mayısta, yumurtalıklar büyümeye başlayınca","Martta, genç bitkiler yapraklanınca"],
["Çiçekler biçilirse döllenme tamamlanamaz ve tohum oluşmaz.","Meyve gelişirken biçilirse tohumlar olgunlaşmadan yok olur.","Genç bitki biçilirse o yıl çiçek açamaz ve tohum veremez."],
"Gelincik gelecek yıl toprağa düşen tohumlardan çıkar. Tohumlar yazın olgunlaşır, sonbaharda toprağa düşer. Biçme bundan sonra yapılırsa tohumlar toprakta kalır. Mart, nisan ya da mayısta biçilirse döngü tohum aşamasına gelmeden kesilir.","P43","yaşam döngüsündeki olayların mevsimleri")

GEM["P44"]=("""Two equal panels in one row showing two students' classroom observation sheets as pictures only. Panel 1: a hand measuring a small potted tomato plant with a ruler placed exactly from the soil surface to the top of the stem. Panel 2: a hand measuring an identical potted tomato plant with a ruler that starts from the table surface, next to the pot, so the ruler also passes along the height of the pot. Same plant size, same pot size. Ruler marks without numbers. No text.""",["Sarp'ın ölçümü","Yağız'ın ölçümü"])
q("veri toplama","görselli","kolay","KG4",
"İki arkadaş, aynı boydaki domates fidelerini her cuma ölçüp tabloya yazıyor. Sarp ilk hafta 14 cm, Yağız ise 26 cm buluyor. Öğretmenleri ölçüm yaparken onları izliyor.\n\n**İki kaydın farklı çıkmasının nedeni hangisidir?**",
["Yağız'ın saksının yüksekliğini de ölçmesi","Sarp'ın saksının yüksekliğini de ölçmesi","Yağız'ın fidesinin daha hızlı büyümesi","Sarp'ın cetveli yaprağın ucundan başlatması"],
["Cetvellerin başlangıç yerini karıştırır; Sarp toprağın yüzeyinden başlamıştır.","Fidelerin aynı boyda olduğu bilgisini kullanmaz.","Sarp'ın cetveli gövdenin dibinden, toprak yüzeyinden başlar."],
"Bitkinin boyu toprak yüzeyinden ölçülmelidir. Sarp cetveli toprağın yüzeyine koymuştur. Yağız ise cetveli masadan başlatmış, saksının yüksekliğini de ölçmüştür; bu yüzden sayı büyük çıkmıştır. Güvenilir veri için her ölçüm aynı yerden başlamalıdır.","P44","cetvelin nereden başlatıldığı")

CIZ["P45"]=tbl(["Sera","Sıcaklık","Işık","Bombus arısı","Haftalık domates"],[["1","24 °C","10 saat","Var","95 kg"],["2","24 °C","10 saat","Yok","38 kg"],["3","12 °C","10 saat","Var","41 kg"],["4","24 °C","4 saat","Var","44 kg"]],gw=[7,11,10,13,14])
q("öncüllü çıkarım","öncüllü","zor","KG11",
"Dört eş serada aynı domates çeşidi, aynı toprak ve suyla yetiştiriliyor. Seralar arasında yalnız tabloda yazan koşullar farklıdır.\n\n**Tablodaki seralar karşılaştırılarak**\nI. Tozlaşmanın ürüne etkisi\nII. Sıcaklığın ürüne etkisi\nIII. Işık süresinin ürüne etkisi\n\n**konularından hangileri hakkında çıkarım yapılabilir?**",
["I, II ve III","Yalnız I","I ve II","II ve III"],
["Yalnız arının olmadığı serayı fark eder; öteki seralarda da tek koşul değişmiştir.","1. ve 4. seralarda yalnız ışık süresinin farklı olduğunu gözden kaçırır.","1. ve 2. seralarda yalnız arının farklı olduğunu gözden kaçırır."],
"1. sera ile her karşılaştırmada tek koşul değişir. 2. serada arı yoktur ve ürün 38 kg'a inmiştir; tozlaşmanın etkisi görülür. 3. serada yalnız sıcaklık, 4. serada yalnız ışık farklıdır ve ürün azalmıştır. Böylece üç konu için de çıkarım yapılabilir.","P45","seraların koşulları ve ürün miktarları")

q("neden-sonuç","bağlam","orta","KG2",
"Bir fotoğrafçı, bir lale çiçeğinin iki haftalık değişimini çekiyor. Son karede taç yapraklar dökülmüş, erkek organlar kurumuş, dişi organın dibi şişmiştir.\n\n**Son kareden sonra lalenin üremesi için hangi kısmın korunması gerekir?**",
["Şişen yumurtalığın","Dökülen taç yaprakların","Kuruyan başçıkların","Solan çanak yaprakların"],
["Böcekleri çekme işi bitmiştir; dökülen yapraklar tohum oluşturmaz.","Polen artık taşınmıştır; kuruyan başçık yeni polen vermez.","Tomurcuğu koruma görevi çiçek açınca sona ermiştir."],
"Yumurtalığın şişmesi, döllenmenin gerçekleştiğini ve tohumların gelişmeye başladığını düşündürür. Taç yaprak ve başçıklar görevini tamamlamıştır, onların dökülmesi olağandır. Yumurtalık koparılırsa içindeki tohumlar olgunlaşamaz.")

CIZ["P47"]=cub(["Çiçekli yol kenarı","Biçilen çim alan","Beton meydan"],{"Bitki türü":[26,5,1],"Tozlaştırıcı böcek türü":[14,3,0]},"Tür sayısı")
q("görüş değerlendirme","grafikli","zor","KG18",
"Mahalle toplantısında üç görüş konuşuluyor.\nAyhan: \"Çim alan yeşil olduğu için böceklere yol kenarı kadar yarar sağlar.\"\nNurgül: \"Bitki türü çok olan yerde polen taşıyan böcek türü de çoktur.\"\nCem: \"Beton meydanda bitki türü olmadığı için böcek de yoktur.\"\n\n**Sayım sonuçları kimin görüşünü destekler?**",
["Yalnız Nurgül'ün","Yalnız Ayhan'ın","Nurgül ve Cem'in","Ayhan ve Cem'in"],
["Çim alanda 3, yol kenarında 14 böcek türü sayılmıştır; yarar eşit değildir.","Beton meydanda bir bitki türü vardır; Cem'in dediği gibi sıfır değildir.","İki görüş de sayılarla uyuşmaz; çim alan böcek bakımından çok daha yoksuldur."],
"Bitki türü 26, 5, 1; böcek türü 14, 3, 0'dır. Bitki türü azaldıkça böcek türü de azalmıştır; Nurgül'ün görüşü desteklenir. Çim alanda böcek türü yol kenarına göre çok azdır, Ayhan yanılır. Meydanda bir bitki türü bulunduğundan Cem'in \"bitki türü olmadığı için\" sözü verilere uymaz.","P47","üç alandaki bitki ve böcek türü sayıları")

GEM["P48"]=("""One wide illustration of a cornfield in cut-away, side view. Two rows of identical tall corn plants. On top of each plant a brownish feathery tassel releasing a fine pale dust; halfway down each stem a green ear with long silky threads hanging out of its tip. A light wind blows from left to right (bent leaves, dust drifting right and slightly down onto the silky threads of the plants on the right). No insects, no arrows, no text.""",[])
q("model-benzetme","görselli","zor","KG16",
"Tepedeki püskülde erkek çiçekler, gövdenin ortasındaki koçanda dişi çiçekler bulunan mısır, tarlada tek sıra hâlinde değil yan yana birçok sıra hâlinde ekilir. Resimdeki tarlada rüzgâr hep aynı yönde esmektedir.\n\n**Sol baştaki mısırın koçanında az tane oluşmasının nedeni hangisi olabilir?**",
["Rüzgârın o yana, öteki bitkilerin polenini pek taşımaması","Rüzgârın o yana, öteki bitkilerin polenini çokça taşıması","Bitkinin püskülünde polen üretilmemesi","Bitkinin koçanında ipliksi uçların bulunmaması"],
["Rüzgârın yönünü ters okur; polen sola değil sağa savrulmaktadır.","Resimde bütün bitkilerin püskülünden polen savrulduğunu görmez.","Resimde her koçandan ipliksi uçlar sarkmaktadır."],
"Resimde polen soldan sağa savrulur. Sağdaki koçanlara kendinden önceki bitkilerin poleni de ulaşır. Sol baştaki bitkinin solunda bitki yoktur, kendi polenleri de sağa gider; koçanına az polen düşer. Az tozlaşma, az döllenme ve az tane demektir.","P48","rüzgârın yönü ve polenin düştüğü yerler")

CIZ["P49"]=cizg([15,20,25,30,35],{"Domates fidesi":[4,9,14,11,3],"Marul fidesi":[8,12,7,3,1]},"Sıcaklık (°C)","Bir ayda uzama (cm)",yt=list(range(0,17,2)))
q("karar verme","grafikli","orta","KG13",
"Fide üreticisi, tek bir serada hem domates hem marul yetiştirmek istiyor. İki fidenin de bir ayda en az 8 cm uzaması gerekiyor. Üretici farklı sıcaklıklarda yaptığı denemelere bakıyor.\n\n**Sera hangi sıcaklıkta tutulmalıdır?**",
["20 °C","15 °C","25 °C","30 °C"],
["Marul 8 cm uzar ama domates 4 cm'de kalır; iki koşul birlikte sağlanmaz.","Domates en çok burada uzar ama marul 7 cm'de kalır.","Domates 11 cm uzar ama marul yalnız 3 cm uzar."],
"İki çizginin de 8 cm ya da üstünde olduğu sıcaklık aranır. 20 °C'de domates 9, marul 12 cm uzar; koşul sağlanır. 25 °C domates için en iyi değerdir ama marul 7 cm'de kalır. Her bitkinin en uygun sıcaklığı farklı olabilir.","P49","iki fidenin sıcaklığa göre uzama miktarı")

q("bilgi yeterliliği","uzun şıklı","zor","KG9",
"Apartman girişindeki süs bitkisi bir aydır uzamıyor. Yönetici suyun az geldiğini, kapıcı ise ışığın yetmediğini düşünüyor. Ellerinde aynı tür ve boyda iki bitki daha vardır.\n\n**Hangi uygulamanın sonucu yalnız kapıcının düşüncesini sınar?**",
["Bitkilerden birini girişte bırakıp ötekini aydınlık yere koymak ve ikisini eşit sulamak","Bitkilerden birini girişte bırakıp ötekini aydınlık yere koymak ve onu daha çok sulamak","Bitkilerin ikisini de girişte bırakmak ve birini ötekinden daha çok sulamak","Bitkilerin ikisini de aydınlık yere koymak ve ikisini eşit sulamak"],
["Işıkla birlikte su da değişir; uzamanın hangisinden geldiği anlaşılmaz.","Yalnız su değişir; bu uygulama yöneticinin düşüncesini sınar.","İki bitki de aynı ışığı alır; ışığın etkisini gösterecek bir fark kalmaz."],
"Kapıcının düşüncesi ışıkla ilgilidir. Bu düşünceyi sınamak için yalnız ışık farklı, su ve bitki aynı olmalıdır. Biri loş girişte, öteki aydınlıkta kalan ve eşit sulanan bitkiler bunu sağlar. Aydınlıktaki uzar, girişteki uzamazsa kapıcının düşüncesi desteklenir.")
GEM["P51"]=("""Flat-lay view of a dismantled tulip flower on white paper, parts neatly separated in one row from left to right: one long green stem piece with the swollen green pistil still attached (bottle shape, three-lobed top); six long dark stamens with powdery tips lying in a group; six red petals lying in a group; one magnifying glass at the far right with a tiny heap of dark yellow powder under it. No text.""",["1","2","3","4"])
o("yapı-görev ilişkisi","kolay","Bir öğrenci, laleyi parçalarına ayırıp kâğıda dizmiş ve parçaları numaralandırmıştır. 4 numarada büyüteçle incelediği toz vardır.",
[("1, 2 ve 3 numaralı parçaların adlarını yazınız.","1: dişi organ, 2: erkek organ, 3: taç yaprak.",3,"Her doğru ad 1 puandır; 'yaprak' yazılırsa taç yaprak için puan verilmez."),
("4 numaralı tozun adını ve hangi parçadan geldiğini belirleyiniz.","Polendir; 2 numaralı erkek organın başçığından gelir.",2,"Ad 1, geldiği parça 1 puandır."),
("Bu tozun 1 numaralı parçaya ulaşmasından sonra gerçekleşecek iki olayı sırasıyla yazınız.","Önce döllenme olur, sonra yumurtalıktan meyve (tohum taslağından tohum) oluşur.",3,"İki olayı ters sırayla yazan 1 puan; yalnız birini yazan 1 puan alır.")],"P51")
CIZ["P52"]=cizg([8,10,12,14,16],{"Kasımpatı":[90,80,45,10,0],"Ispanak":[0,5,40,85,95]},"Günlük aydınlık süresi (saat)","Çiçek açan bitki (%)",ym=100)
o("veri yorumlama","orta","Bir araştırma serasında iki bitki türünün, günlük aydınlık süresine göre ne kadarının çiçek açtığı ölçülmüştür.",
[("Aydınlık süresi 8 saatten 16 saate çıkınca iki bitkideki değişimi karşılaştırınız.","Kasımpatıda çiçek açanlar %90'dan %0'a iner, ıspanakta %0'dan %95'e çıkar.",3,"Yalnız bir bitkiyi doğru yazan 1 puan; yönü yazıp grafikten değer kullanmayan 2 puan alır."),
("Kasımpatının ülkemizde neden çoğunlukla sonbaharda çiçek açtığını açıklayınız.","Sonbaharda gündüzler kısalır. Kasımpatı kısa aydınlık süresinde daha çok çiçek açar.",3,"'Sonbaharda gündüz kısadır' yazıp grafikle ilişkilendirmeyen 1 puan alır."),
("Yazın kasımpatı satmak isteyen bir seracıya öneri yazınız.","Yazın gündüz uzundur; serayı her gün belli saatlerde siyah örtüyle kapatıp aydınlık süresini 8-10 saate indirebilir.",2,"'Işığı azaltsın' yazıp nasıl yapacağını belirtmeyen 1 puan alır.")],"P52")
GEM["P53"]=("""Two equal panels in one row of the same sunflower variety, both planted on the same day, side view against a white ruler-like pole without numbers. Panel 1: a sunny open field, sunflower very tall, thick stem, large dark-green leaves, big open flower head. Panel 2: next to a high wall that throws a deep shadow on the plant, sunflower less than half the height, thin stem, few pale leaves, a tiny closed bud. Soil equally moist in both. No text.""",["Tarlanın ortası","Duvarın dibi"])
o("gözlem yorumlama","kolay","Aynı gün, aynı çeşitten ekilen iki ayçiçeği üç ay sonra çizilmiştir. İki bitkinin toprağı ve suyu aynıdır.",
[("İki bitki arasında gördüğünüz üç farkı yazınız.","Tarladaki daha uzun, gövdesi daha kalın, yaprakları koyu yeşil ve büyük, çiçeği açmıştır. Duvar dibindeki kısa, ince, soluk ve tomurcuk hâlindedir.",3,"Her doğru fark 1 puandır."),
("Farkların nedenini açıklayınız.","Duvar bitkiyi gölgede bırakmıştır. Az ışık alan bitki yeterince besin üretemediği için az büyümüş, çiçek açmakta gecikmiştir.",3,"'Işık az' yazıp büyümeyle ilişkilendirmeyen 1 puan; besin üretiminden söz etmeyen ama ışık-büyüme ilişkisini kuran 2 puan alır."),
("Farklardan birinin büyüme, birinin gelişme ile ilgili olduğunu örnekle gösteriniz.","Boy farkı büyüme, çiçeğin açmış ya da tomurcukta olması gelişme ile ilgilidir.",2,"Her doğru örnek 1 puandır.")],"P53")
CIZ["P54"]=tbl(["Bahçe","İlaçlama zamanı","1 saatte sayılan arı","100 çiçekten oluşan çilek"],[["1","İlaç yok","42","88"],["2","Akşam, çiçekler kapalıyken","36","81"],["3","Öğlen, çiçekler açıkken","6","29"]],gw=[7,18,14,17])
o("karar verme","orta","Tarım danışmanı, aynı çilek çeşidinin yetiştiği üç bahçede arı ve ürün sayımı yapmıştır. Bahçelerin toprağı ve sulaması aynıdır.",
[("Arı sayısı ile oluşan çilek arasındaki ilişkiyi iki bahçenin verisini kullanarak açıklayınız.","1. bahçede 42 arı ve 88 çilek, 3. bahçede 6 arı ve 29 çilek vardır. Arı azalınca tozlaşma ve çilek azalmıştır.",3,"İlişkiyi yazıp veri kullanmayan 2 puan; yalnız sayıları kopyalayan 1 puan alır."),
("İlaç kullanmak zorunda olan bir çiftçiye tablodan yararlanarak öneride bulununuz.","İlacı akşam, çiçekler kapalıyken ve arılar uçmazken atmalıdır; bu bahçede arı ve çilek az azalmıştır.",3,"Zamanı doğru yazıp nedenini belirtmeyen 2 puan; 'ilaç atmasın' yazan 1 puan alır.")],"P54")
o("deney tasarlama","zor","Kompost, mutfak ve bahçe atıklarının çürümesiyle oluşur ve toprağa mineral kazandırır. Bir okulun kompost kulübü, ürettiği kompostun ıspanağın büyümesini artırıp artırmadığını merak ediyor.",
[("Değiştirilen, ölçülen ve sabit tutulan koşulların belli olduğu bir deney tasarlayınız.","Aynı boydaki 10 ıspanak fidesi iki gruba ayrılır. Bir grubun toprağına kompost eklenir, ötekine eklenmez. Işık, su, sıcaklık ve saksı aynı tutulur. Her hafta boy ve yaprak sayısı ölçülür.",5,"Değiştirilen koşul 1, ölçülen koşul 1, en az iki sabit koşul 2, gruplarda birden çok fide kullanılması 1 puandır."),
("Ölçümlerinizi yazacağınız tablonun sütun başlıklarını belirleyiniz.","Hafta, kompostlu grubun ortalama boyu, kompostsuz grubun ortalama boyu (yaprak sayısı da eklenebilir).",2,"Yalnız zaman ya da yalnız ölçüm sütunu yazan 1 puan alır.")])
CIZ["P55"]=cub(["14 °C","19 °C","24 °C","29 °C","34 °C"],[12,48,85,63,9],"Meyveye dönüşen\nçiçek (%)","Gündüz sıcaklığı")
o("veri yorumlama","orta","Biber seralarında sıcaklığın, çiçeklerin meyveye dönüşmesine etkisi araştırılmıştır. Bütün seralarda tozlaşma elle ve aynı biçimde yapılmıştır.",
[("Biber için en uygun sıcaklığı, grafikteki değeri kullanarak belirleyiniz.","24 °C; bu sıcaklıkta çiçeklerin %85'i meyveye dönüşmüştür.",2,"Yalnız sıcaklığı yazan 1 puan alır."),
("\"Hava ne kadar sıcak olursa o kadar çok biber olur.\" sözünün doğru olup olmadığını gerekçesiyle değerlendiriniz.","Doğru değildir. 24 °C'ye kadar meyve artar ama 29 °C'de %63'e, 34 °C'de %9'a düşer.",3,"'Yanlış' yazıp veri kullanmayan 1 puan; tek değerle açıklayan 2 puan alır."),
("Tozlaşmanın bütün seralarda aynı yapılmasının nedenini açıklayınız.","Tozlaşma farklı olsaydı meyve farkının sıcaklıktan mı tozlaşmadan mı kaynaklandığı bilinemezdi. Yalnız sıcaklık değişmelidir.",3,"'Adil olsun diye' yazan 1 puan; iki değişkenin karışacağını söyleyip sıcaklığı belirtmeyen 2 puan alır.")],"P55")
GEM["P56"]=("""Circular life-cycle picture of a sunflower-like zinnia plant: five round vignettes placed evenly on a circle connected by simple curved arrows going clockwise. Top: seeds in a hand. Right: young plant with a few leaves. Lower right: plant with open pink flower. Lower left: an EMPTY dashed circle with nothing inside. Left: dry flower head with ripe seeds. No text.""",[])
o("süreç tamamlama","kolay","Zinya bitkisinin yaşam döngüsü bir afişte gösterilecektir. Ressam bir aşamayı çizmeyi unutmuş, yerini kesik çizgili daireyle boş bırakmıştır.",
[("Boş daireye çizilmesi gereken olayları yazınız.","Polenin dişi organın tepeciğine taşınması (tozlaşma) ve ardından döllenme.",3,"Yalnız tozlaşmayı ya da yalnız döllenmeyi yazan 2 puan; 'böcek gelir' yazan 1 puan alır."),
("Bu aşama gerçekleşmezse döngünün nasıl etkileneceğini açıklayınız.","Döllenme olmayacağı için tohum oluşmaz; yeni bitkiler çıkmaz ve döngü kesilir.",3,"'Döngü bozulur' yazıp tohumdan söz etmeyen 1 puan alır."),
("Döngüdeki genç bitkinin büyümesini etkileyen üç faktör yazınız.","Su, ışık, uygun sıcaklık (topraktaki mineraller ve hava da kabul edilir).",3,"Her doğru faktör 1 puandır.")],"P56")
CIZ["P57"]=defter("Işık deneyi raporu",["Amaç: Işığın soğan bitkisinin büyümesine etkisini görmek.","Yöntem: Bir saksıya soğan, bir saksıya nane diktim.","Soğanı pencereye, naneyi dolaba koydum. İkisini de iki günde bir 40 mL suladım.","Sonuç: Soğan 12 cm, nane 2 cm uzadı. Işık büyümeyi artırır."])
o("hata düzeltme","zor","Bir öğrencinin deney raporu arkadaşları tarafından değerlendiriliyor. Raporda bir kurulum hatası vardır.",
[("Deneyin kurulumundaki hatayı açıklayınız.","İki saksıda farklı bitkiler vardır. Işıkla birlikte bitki türü de değişmiştir; farkın nedeni anlaşılamaz.",3,"'Bitkiler farklı' yazıp bunun sonucu nasıl etkilediğini açıklamayan 2 puan alır."),
("Yöntem bölümünü hatasız olacak biçimde yeniden yazınız.","Aynı boydaki iki soğan aynı toprağa dikilir. Biri pencereye, öteki dolaba konur. İkisi de iki günde bir 40 mL sulanır, sıcaklık aynı tutulur ve her hafta boyları ölçülür.",4,"Aynı bitkinin kullanılması 2, ışığın farklı olması 1, öteki koşulların aynı tutulması 1 puandır."),
("Sonuca daha çok güvenmek için yapılabilecek bir değişiklik öneriniz.","Her ortamda bir yerine birden çok bitki kullanmak (ölçümü tekrarlamak da kabul edilir).",2,"'Daha dikkatli ölçmek' gibi genel yanıt 1 puan alır.")],"P57")
o("görüş değerlendirme","orta","Bir site toplantısında bahçedeki lavantalar konuşuluyor. Birinci kişi: \"Arılar gelmesin diye lavantaları sökelim.\" İkinci kişi: \"Lavantalar kalsın, ama oturma alanından uzağa taşıyalım.\"",
[("Lavantaların sökülmesinin çevredeki meyve ağaçlarını nasıl etkileyebileceğini açıklayınız.","Lavanta arılara bal özü ve polen sağlar. Lavantalar sökülürse bahçeye gelen arılar azalabilir; meyve ağaçlarında tozlaşma ve meyve oluşumu azalabilir.",3,"'Arılar gider' yazıp meyveyle ilişki kurmayan 1 puan; tozlaşmayı yazıp meyveye bağlamayan 2 puan alır."),
("Hem insanları hem arıları gözeten görüşü gerekçesiyle belirleyiniz.","İkinci görüştür. İnsanlar arılardan uzak oturur, arılar da çiçeklerden besin almayı ve polen taşımayı sürdürür.",3,"Görüşü seçip yalnız bir tarafı gözeten gerekçe yazan 2 puan; gerekçesiz seçim 1 puan alır.")])
CIZ["P58"]=cizelge([("1980",[(4.3,5.6,"Çiçekli")]),("2000",[(4,5.3,"Çiçekli")]),("2020",[(3.5,4.8,"Çiçekli")]),("Don görülen dönem",[(3,4.2,"Gece donu")])],"Ay başı",[3,4,5,6],gen=(5.8,2.4),xe=["Mart","Nisan","Mayıs","Haziran"])
o("veri yorumlama","zor","Bir ilçede kayısı ağaçlarının çiçekli olduğu dönem üç farklı yılda kaydedilmiştir. Çizelgenin son satırı, ilçede gece donlarının görülebildiği dönemi gösterir ve yıllar içinde değişmemiştir.",
[("1980'den 2020'ye çiçeklenme zamanında görülen değişimi yazınız.","Çiçeklenme yaklaşık 25 gün erkene kaymıştır: nisanın ikinci haftasından martın ortasına gelmiştir. (“3-4 hafta” ya da “yaklaşık bir ay” da kabul edilir.)",2,"Yalnız 'değişmiştir' yazan 0 puan; 'erkene kaymış' yazıp zaman belirtmeyen 1 puan alır."),
("Bu değişimin kayısı üretimini neden tehlikeye soktuğunu açıklayınız.","2020'de çiçekler don döneminde açıktır. Don dişi organa zarar verirse döllenme ve meyve oluşumu gerçekleşmez.",4,"Çakışmayı yazıp meyveyle ilişki kurmayan 2 puan; 'soğuk zararlıdır' yazan 1 puan alır."),
("Çiftçilerin çiçekleri dondan korumak için yapabileceği bir uygulama öneriniz.","Geç çiçek açan çeşit dikmek (bahçeyi ısıtmak ya da örtmek de kabul edilir).",2,"Uygulamayı yazıp nasıl koruyacağını açıklamayan 1 puan alır.")],"P58")
GEM["P59"]=("""One wide aerial-perspective illustration of a small town square: grey concrete paving, four parked cars, two benches, one narrow strip of short mown grass, a single young tree with no flowers, tall buildings around, one sunny unused empty corner of bare soil about the size of two cars. No flowers and no insects anywhere, no people, no text.""",[])
o("çözüm tasarlama","orta","Bir mahallenin meydanında birkaç yıldır kelebek ve arı görülmüyor. Mahalleli, resimdeki meydanı bitkilerin üremesine yardım eden böcekler için uygun hâle getirmek istiyor.",
[("Meydanda böceklerin bulunmamasının iki nedenini resimden yararlanarak yazınız.","Çiçekli bitki yoktur, böcekler bal özü ve polen bulamaz. Alanın çoğu betondur, böceklerin barınacağı yer yoktur.",4,"Her doğru neden 2 puandır; nedeni resimle ilişkilendirmeyen 1 puan alır."),
("Meydan için iki özelliği belirtilmiş bir böcek bahçesi tasarlayınız.","Boş toprak köşeye farklı aylarda açan yerli çiçekler dikilir; böcek ilacı kullanılmaz (böcek evi, su kabı, biçilmeyen çim de kabul edilir).",4,"Her uygun özellik 2 puandır; 'çiçek dikilir' yazıp yer ya da zaman belirtmeyen 1 puan alır.")],"P59")
CIZ["P60"]=kartlar([("1","Gelincik: Kırmızı taç yaprakları, siyah erkek organları vardır."),("2","Eğrelti otu: Nemli ormanda yetişir, hiç çiçek açmaz."),("3","Buğday: Başakta küçük, renksiz çiçekleri vardır."),("4","At kuyruğu: Dere kıyısında yetişir, çiçeği yoktur.")],h=1.35)
o("sınıflandırma","kolay","Bir okulun doğa parkuru için dört bitki tanıtım kartı hazırlanmıştır.",
[("Kartlardaki bitkileri çiçekli ve çiçeksiz olarak gruplandırınız.","Çiçekli: gelincik, buğday. Çiçeksiz: eğrelti otu, at kuyruğu.",4,"Her doğru yerleştirilen bitki 1 puandır."),
("Çiçekli bitkilerden hangisinin rüzgârla tozlaşmaya daha uygun olduğunu nedeniyle belirleyiniz.","Buğday; çiçekleri küçük ve renksizdir, böcekleri çekmez, poleni rüzgârla taşınır.",3,"Bitkiyi yazıp neden belirtmeyen 1 puan alır."),
("Gruplardan birine kendi bildiğiniz bir bitki ekleyiniz.","Çiçekliye elma, papatya, gül; çiçeksize kara yosunu, ciğer otu gibi bir örnek.",1,"Kısmi puan yoktur.")],"P60")
o("veri toplama planı","zor","Bir sınıf, okul bahçesindeki iki ıhlamur ağacından yola yakın olanın daha az çiçek açtığını düşünüyor. Bunu ilkbahar boyunca veri toplayarak araştıracaktır.",
[("Sınıfın cevaplayabileceği bir araştırma sorusu yazınız.","Yola yakın ıhlamur, yoldan uzak ıhlamurdan daha az mı çiçek açar?",2,"Karşılaştırma içermeyen soru 1 puan alır."),
("Toplanacak veriyi ve toplama yolunu açıklayınız.","Her hafta aynı gün, iki ağacın eşit uzunlukta beşer dalındaki çiçekler sayılır ve tarihle birlikte tabloya yazılır.",4,"Ne sayılacağı 1, iki ağaçta eşit sayıda dal seçilmesi 2, düzenli kayıt 1 puandır."),
("Yola yakın ağaç daha az çiçek açarsa buna yol açabilecek bir insan etkisini yazınız.","Egzoz gazı ve toz (yola dökülen tuz, toprağın betonla kaplanması da kabul edilir).",2,"'Kirlilik' yazıp kaynağını belirtmeyen 1 puan alır.")])
GEM["P61"]=("""Two equal panels in one row showing the same vanilla-like orchid plant in a greenhouse. Panel 1: a hand holding a thin wooden stick gently lifting yellow pollen inside a pale-green orchid flower. Panel 2: the same vine weeks later: the flower that was touched has turned into a long green pod, while a neighbouring flower that was not touched has withered and fallen. No insects, greenhouse glass closed. No text.""",["Çiçek açtığı gün","Haftalar sonra"])
o("kanıt değerlendirme","orta","Vanilya, anayurdunda özel bir arıyla tozlaşır. Başka ülkelerde bu arı yaşamadığı için vanilya seralarında işçiler resimdeki işlemi yapar.",
[("İşçinin yaptığı işlemin adını ve amacını yazınız.","Elle tozlaştırmadır; poleni dişi organın tepeciğine ulaştırmak için yapılır.",3,"Yalnız adı yazan 1 puan; amacı yazıp dişi organı belirtmeyen 2 puan alır."),
("İşlemin gerekli olduğunu gösteren kanıtı ikinci resimden yararlanarak açıklayınız.","Dokunulan çiçek uzun yeşil meyve vermiş, dokunulmayan çiçek kurumuştur. Polen taşınmayınca meyve oluşmamıştır.",3,"Yalnız bir çiçeğin durumunu yazan 1 puan; ikisini karşılaştırıp polenle ilişki kurmayan 2 puan alır.")],"P61")
CIZ["P62"]=cizg([0,10,20,30,40,50],{"Bozulmamış toprak":[0,6,18,34,46,50],"Araçların sıkıştırdığı toprak":[0,3,8,14,18,20]},"Gün","Boy (cm)")
o("neden-sonuç","orta","Piknikçilerin araçlarını bir çayıra park etmesi toprağı sertleştirmiştir. Çayırın iki bölümünde yetişen aynı tür yoncaların boyu izlenmiştir.",
[("50. günde iki bölümdeki yoncaların boy farkını hesaplayınız.","50 − 20 = 30 cm.",2,"Değerleri doğru okuyup işlemi yanlış yapan 1 puan alır."),
("Sıkışan toprağın yoncanın büyümesini nasıl etkilemiş olabileceğini açıklayınız.","Sert toprakta kökler zor ilerler, su ve hava toprağa az girer. Kök yeterince su ve mineral alamayınca bitki az büyür.",3,"'Toprak sert olduğu için' yazan 1 puan; kökü yazıp su-mineral alımıyla ilişki kurmayan 2 puan alır."),
("Çayırı korumak için piknikçilere yönelik bir kural öneriniz.","Araçlar çayır dışında ayrılmış yere park edilmelidir.",2,"'Dikkatli olsunlar' gibi genel yanıt 1 puan alır.")],"P62")
