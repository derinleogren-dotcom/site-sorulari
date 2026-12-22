KOD="FB.7.3.3"; AD="Dolaşım sistemini oluşturan yapı ve organların görevlerini model üzerinde bilimsel olarak gözlemleyebilme"
from ciz import *
import textwrap
import matplotlib.patches as mp

# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
_tw0=textwrap.fill
def _tw(t,w,**k): return _tw0(t,w,break_long_words=False,break_on_hyphens=False)
textwrap.fill=_tw
def akis(adim,renk="#e3f2fd",fs=9,gen=None):
    """Yatay akış şeması, en çok 6 inç."""
    n=len(adim)
    def f(ax):
        ax.set_xlim(-.1,n*1.0-.1); ax.set_ylim(-.5,.5); ax.axis("off")
        for i,a in enumerate(adim):
            ax.text(i*1.0+.35,0,a,ha="center",va="center",fontsize=fs,linespacing=1.15,
                    bbox=dict(boxstyle="round,pad=.4",fc=renk,ec="#333",lw=1.2))
            if i<n-1: ax.annotate("",(i+1.0-.02,0),(i+.72,0),arrowprops=dict(arrowstyle="-|>",lw=1.4))
    return (f,gen or (6.0,1.2))

def tbl(bas,sat,gen=None,w=None,fs=9,maxw=6.0):
    """Sarmalı tablo: sütun genişliği metne göre, en çok maxw inç."""
    n=len(bas); rows=[bas]+[[str(c) for c in r] for r in sat]
    if w is None:
        w=[max(max(len(l) for l in str(r[j]).split("\n")) for r in rows) for j in range(n)]
        w=[min(max(x,4),30) for x in w]
    cw=fs*0.66/72  # inç / karakter
    while sum(x*cw+.16 for x in w)>maxw:
        i=w.index(max(w)); w[i]-=1
    def sar(t,k): return "\n".join(textwrap.fill(p,k) for p in str(t).split("\n"))
    cells=[[sar(c,w[j]) for j,c in enumerate(r)] for r in rows]
    lh=[max(c.count("\n")+1 for c in r) for r in cells]
    W=sum(x*cw+.16 for x in w); lin=fs*1.45/72; H=sum(l*lin+.12 for l in lh)
    def f(ax):
        ax.set_xlim(-.04,W+.04); ax.set_ylim(-.04,H+.04); ax.axis("off"); y=H
        for i,r in enumerate(cells):
            h=lh[i]*lin+.12; x=0
            for j,c in enumerate(r):
                cwj=w[j]*cw+.16
                ax.add_patch(mp.Rectangle((x,y-h),cwj,h,fc="#dbe8f5" if i==0 else ("white" if i%2 else "#f7f9fb"),ec="#333",lw=1))
                ax.text(x+cwj/2,y-h/2,c,ha="center",va="center",fontsize=fs,weight="bold" if i==0 else None,linespacing=1.25)
                x+=cwj
            y-=h
    return (f,(W+.1,H+.1))
def tablo(baslik,satir,gen=None,renk=None): return tbl(baslik,satir)
def cizgi(x,ys,etik,xl,yl,stil=("-o","-s","-^"),ylim=None,gen=(5.4,3.4),renk=("#1e88e5","#fb8c00","#43a047")):
    def f(ax):
        for y,e,s,c in zip(ys,etik,stil,renk): ax.plot(x,y,s,label=e,color=c)
        hi=max(max(y) for y in ys); ax.set_ylim(*(ylim or (0,hi*1.15)))
        if len(x)<=12: ax.set_xticks(x)
        ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
        ax.legend(fontsize=8.5,loc="upper center",bbox_to_anchor=(.5,-.22),ncol=min(len(ys),2),frameon=False)
    return (f,gen)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",kalin=False):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,weight="bold" if kalin else None,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3)
def _ok(ax,a,b,et=None,fs=8,c="#444",dy=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış; 6 inç genişlik."""
    def f(ax):
        ax.set_xlim(-.1,12.6); ax.set_ylim(.1,7.9); ax.axis("off")
        X=[1.35,5.05,8.75]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=15,fs=9); k+=1
                hed=[(X[lv+1]-1.35,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.55,y+.42),(11.55,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.35,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.22 if et=="D" else -.22),et,ha="center",va="center",fontsize=9,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.5,ty,str(2*j+n+1),ha="center",va="center",fontsize=9.5,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(12.05,7.75,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6.0,6.6))

def ekran(arama,sonuc,gen=(6.0,4.0)):
    """Arama motoru ekranı. sonuc: [(no, adres, başlık, açıklama)]"""
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
        ax.add_patch(mp.FancyBboxPatch((.1,.1),9.8,9.8,boxstyle="round,pad=0,rounding_size=.4",fc="#fafafa",ec="#455a64",lw=2))
        ax.add_patch(mp.FancyBboxPatch((.6,8.6),8.8,.8,boxstyle="round,pad=0,rounding_size=.35",fc="white",ec="#90a4ae",lw=1.2))
        ax.text(1.0,9.0,"Ara:  "+arama,va="center",fontsize=9.5,color="#333")
        n=len(sonuc); h=8.1/n
        for i,(no,adr,bas,acik) in enumerate(sonuc):
            y=8.2-i*h
            ax.text(.55,y-.25,no,fontsize=10,weight="bold",va="top",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
            ax.text(1.3,y-.15,adr,fontsize=8.5,color="#2e7d32",va="top")
            ax.text(1.3,y-.65,bas,fontsize=9.5,color="#1a237e",weight="bold",va="top")
            ax.text(1.3,y-1.15,textwrap.fill(acik,68),fontsize=8.5,color="#555",va="top")
    return (f,gen)

def kartlar(liste,gen=(6.4,2.6),renk=("#fff59d","#ffcc80","#c5e1a5","#b3e5fc","#f8bbd0","#d1c4e9")):
    """Yapışkan not kartları: liste [(harf, metin)]"""
    def f(ax):
        n=len(liste); ax.set_xlim(0,n*3.2); ax.set_ylim(0,3.4); ax.axis("off")
        for i,(h,t) in enumerate(liste):
            x=i*3.2+.15
            ax.add_patch(mp.Rectangle((x,.15),2.9,3.0,fc=renk[i%len(renk)],ec="#795548",lw=1.1))
            ax.text(x+1.45,2.75,h,ha="center",va="center",fontsize=12,weight="bold")
            ax.text(x+1.45,1.45,textwrap.fill(t,15),ha="center",va="center",fontsize=9)
    return (f,gen)

def izgara(hucre,gen=(6.2,4.0),sut=3):
    """Yapılandırılmış grid: numaralı kutular"""
    def f(ax):
        n=len(hucre); sat=(n+sut-1)//sut; ax.set_xlim(0,sut*3.4); ax.set_ylim(0,sat*2.2); ax.axis("off")
        for i,t in enumerate(hucre):
            r,c=divmod(i,sut); x=c*3.4; y=(sat-1-r)*2.2
            ax.add_patch(mp.Rectangle((x+.05,y+.05),3.3,2.1,fc="#f1f8e9" if (r+c)%2==0 else "#e3f2fd",ec="#37474f",lw=1.3))
            ax.text(x+.3,y+1.9,str(i+1),fontsize=10,weight="bold",va="top",bbox=dict(boxstyle="circle,pad=.18",fc="#fff9c4",ec="#555"))
            ax.text(x+1.75,y+.95,textwrap.fill(t,17),ha="center",va="center",fontsize=9)
    return (f,gen)

def takip(gunler,satir,gen=(6.4,2.4)):
    """Alışkanlık takip çizelgesi: satir [(ad,[1/0...])]"""
    def f(ax):
        n=len(gunler); m=len(satir); ax.set_xlim(-4.2,n); ax.set_ylim(-.2,m+1); ax.axis("off")
        for j,g in enumerate(gunler): ax.text(j+.5,m+.45,g,ha="center",va="center",fontsize=9,weight="bold")
        for i,(ad,v) in enumerate(satir):
            y=m-1-i; ax.text(-.15,y+.5,ad,ha="right",va="center",fontsize=9)
            for j,b in enumerate(v):
                ax.add_patch(mp.Rectangle((j,y),1,1,fc="#e8f5e9" if b else "#ffebee",ec="#555"))
                ax.text(j+.5,y+.5,"✓" if b else "✗",ha="center",va="center",fontsize=11,color="#2e7d32" if b else "#c62828",weight="bold")
    return (f,gen)

def afis_sema(kutu,gen=(6.2,3.6)):
    """Afiş taslağı: başlık + kutular [(başlık, metin)]"""
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6.4); ax.axis("off")
        ax.add_patch(mp.Rectangle((.1,.1),9.8,6.2,fc="#fffde7",ec="#f57f17",lw=2))
        ax.text(5,5.8,kutu[0],ha="center",va="center",fontsize=11,weight="bold",color="#e65100")
        n=len(kutu)-1
        for i,(b,t) in enumerate(kutu[1:]):
            r,c=divmod(i,2); x=.4+c*4.8; y=3.0-r*2.6+.0
            ax.add_patch(mp.FancyBboxPatch((x,y+.05),4.4,2.2,boxstyle="round,pad=0,rounding_size=.2",fc="white",ec="#8d6e63",lw=1.1))
            ax.text(x+2.2,y+1.85,b,ha="center",va="center",fontsize=9.5,weight="bold")
            ax.text(x+2.2,y+.9,textwrap.fill(t,30),ha="center",va="center",fontsize=8.6)
    return (f,gen)

def karar_akis(soru1,soru2,son,gen=(6.4,4.2)):
    def f(ax):
        ax.set_xlim(0,10.4); ax.set_ylim(-.4,6.6); ax.axis("off")
        _kutu(ax,5.2,6.1,"Genel ağda bir bilgi bulundu",fc="#e3f2fd")
        _kutu(ax,5.2,4.7,soru1,w=34,fc="#fff9c4",ec="#f9a825",stil="round4,pad=.45"); _ok(ax,(5.2,5.8),(5.2,5.2))
        _kutu(ax,1.6,3.0,son[0],w=18,fc="#ffebee",ec="#c62828"); _ok(ax,(3.3,4.4),(2.0,3.4),"Hayır",dy=.18)
        _kutu(ax,7.0,3.0,soru2,w=26,fc="#fff9c4",ec="#f9a825",stil="round4,pad=.45"); _ok(ax,(6.0,4.3),(6.8,3.5),"Evet",dy=.18)
        _kutu(ax,4.6,.7,son[1],w=18,fc="#fff3e0",ec="#ef6c00"); _ok(ax,(6.2,2.5),(5.0,1.1),"Hayır",dy=.18)
        _kutu(ax,8.8,.7,son[2],w=16,fc="#e8f5e9",ec="#2e7d32"); _ok(ax,(7.8,2.5),(8.6,1.1),"Evet",dy=.18)
    return (f,gen)

def zaman_serit(olay,gen=(6.4,2.0)):
    """Günlük zaman şeridi: olay [(saat_float, metin, renk)]"""
    def f(ax):
        ax.set_xlim(6.5,24.4); ax.set_ylim(-.8,2.0); ax.axis("off")
        ax.plot([7,24],[0,0],c="#455a64",lw=2)
        for h in range(7,25,2): ax.plot([h,h],[-.12,.12],c="#455a64"); ax.text(h,-.45,f"{h:02d}.00" if h<24 else "24.00",ha="center",fontsize=8.5)
        for i,(s,t,c) in enumerate(olay):
            yy=0.75 if i%2==0 else 1.55
            ax.plot([s,s],[0,yy*.7],c=c,lw=1.2); ax.plot(s,0,"o",c=c,ms=7)
            ax.text(s,yy,t,ha="center",va="center",fontsize=8.6,bbox=dict(boxstyle="round,pad=.25",fc="white",ec=c))
    return (f,gen)

def iki_tabak(t1,t2,b1,b2):
    def f(ax):
        ax.set_xlim(-2.6,2.6+5.4); ax.set_ylim(-1.9,1.7); ax.set_aspect("equal"); ax.axis("off")
        for cx,dil,b in ((0,t1,b1),(5.4,t2,b2)):
            tot=sum(d[1] for d in dil); a0=90
            for ad,pay,rn in dil:
                a1=a0-360*pay/tot; ax.add_patch(mp.Wedge((cx,0),1.25,a1,a0,fc=rn,ec="white",lw=2))
                m=np.radians((a0+a1)/2); ax.text(cx+.78*np.cos(m),.78*np.sin(m),f"{ad}\n%{pay}",ha="center",va="center",fontsize=8.3)
                a0=a1
            ax.add_patch(mp.Circle((cx,0),1.38,fc="none",ec="#9e9e9e",lw=3)); ax.text(cx,1.55,b,ha="center",fontsize=9.5,weight="bold")
    return (f,(6.2,3.2))

def eslestir(sol,sag,bag,gen=(6.0,2.8)):
    def f(ax):
        n=len(sol); ax.set_xlim(-.3,10.3); ax.set_ylim(-.6,n-.3); ax.axis("off")
        for i,t in enumerate(sol): _kutu(ax,1.4,n-1-i,t,fc="#e3f2fd",fs=9.5)
        for i,t in enumerate(sag): _kutu(ax,7.5,n-1-i,t,fc="#fce4ec",ec="#ad1457",fs=9)
        for a,b in bag: ax.plot([2.75,5.0],[n-1-a,n-1-b],c="#333",lw=1.4); ax.plot([2.75,5.0],[n-1-a,n-1-b],"o",c="#333",ms=3)
    return (f,gen)
def venn(sol,orta,sag,b1,b2,gen=(6.0,3.6)):
    def f(ax):
        ax.set_xlim(-3.7,3.7); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-1.0,0),2.0,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((1.0,0),2.0,fc="#ffcdd2",ec="#c62828",alpha=.55,lw=1.5))
        ax.text(-1.8,2.2,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.8,2.2,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L,wd in ((-2.0,sol,13),(0,orta,10),(2.0,sag,13)):
            for i,t in enumerate(L): ax.text(xs,1.0-.95*i,textwrap.fill(t,wd),ha="center",va="center",fontsize=9)
    return (f,gen)
def tarih(olay,gen=(6.2,3.6)):
    """Bilim tarihi şeridi: olay [(yıl_konumu, üst_etiket, açıklama)]"""
    def f(ax):
        ax.set_xlim(1150,1750); ax.set_ylim(-2.7,2.7); ax.axis("off")
        ax.annotate("",(1745,0),(1160,0),arrowprops=dict(arrowstyle="-|>",lw=2,color="#455a64"))
        for y in range(1200,1701,100): ax.plot([y,y],[-.1,.1],c="#455a64"); ax.text(y-14,-.28,str(y),ha="center",fontsize=8.5,color="#455a64")
        for i,(x,b,t) in enumerate(olay):
            u=-1 if i%2==0 else 1; xt=min(max(x,1265),1640)
            ax.plot(x,0,"o",ms=9,c="#c62828"); ax.plot([x,xt],[0,.6*u],c="#c62828",lw=1)
            ax.text(xt,.65*u,b+"\n"+textwrap.fill(t,24),ha="center",va="top" if u<0 else "bottom",fontsize=8.6,bbox=dict(boxstyle="round,pad=.3",fc="#fff8e1",ec="#c62828"))
    return (f,gen)

_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed beside the object with a thin dark-grey leader line whose end touches it; use each symbol only once."
_DOL="a simple front-view textbook schematic of the human circulatory system inside a light-grey outline silhouette of a standing, fully clothed child (no body details): a red rounded heart in the chest, two pink lungs on either side of the heart, red vessels branching from the heart to the head, arms, abdomen and legs, and blue vessels returning from these regions to the heart, with thin vessels connecting heart and lungs"

CIZ={
 "P01":dolasim_sema(renkli=False,et={"akciger":"Akciğerler","vucut":"Vücut hücreleri"},ok_et={1:"K",2:"L",3:"M",4:"N"}),
 "P02":cubuk(["Bilek\natardamarı","Kol\ntoplardamarı","Ayak\natardamarı","Ayak\ntoplardamarı"],[97,72,96,68],"Kanın oksijen doygunluğu (%)",renk=["#e53935","#1e88e5","#e53935","#1e88e5"],ylim=(0,110)),
 "P03":damar_ciz(("K","L","M"),("atar","toplar","kilcal")),
 
 "P07":tablo(["Özellik","K damarı","L damarı","M damarı"],
    [["Duvar yapısı","Çok ince, tek kat hücre","Kalın ve esnek","İnce, içinde kapakçıklar var"],
     ["Kanın akış yönü","L ile M arasında","Kalpten organlara","Organlardan kalbe"],
     ["Kan basıncı","Düşük","Yüksek","Düşük"]]),
 "P08":cizgi(list(range(0,11)),[[80,80,80,110,135,148,150,128,110,100,95]],["Doruk'un nabzı"],"Zaman (dakika)","Nabız (atım/dakika)",ylim=(0,170)),
 "P10":kartlar([("K","Kan akciğerlerde karbondioksit bırakır, oksijen alır."),("L","Oksijence fakir kan kalpten akciğerlere pompalanır."),
                ("M","Oksijence zengin kan akciğerlerden kalbe döner."),("N","Vücuttan dönen oksijence fakir kan kalbe ulaşır.")]),
 "P11":tarih([(1242,"İbnü'n Nefis (13. yüzyıl)","Kanın kalpten akciğerlere gidip kalbe döndüğünü tanımladı ve çizdi."),
                (1628,"William Harvey (1628)","Kanın kalp tarafından pompalanıp vücutta dolaştığını deneylerle gösterdi."),
                (1661,"Marcello Malpighi (1661)","Mikroskopla kılcal damarları gözlemledi.")]),
 "P13":tablo(["Kişi","Alyuvar sayısı","Akyuvar sayısı","Kan pulcuğu sayısı"],
    [["K","Normal","Normalden yüksek","Normal"],["L","Normalden düşük","Normal","Normal"],["M","Normal","Normal","Normalden düşük"]]),
 
 "P16":cubuk(["Dakikada\n20 sıkma","Dakikada\n40 sıkma","Dakikada\n60 sıkma"],[200,400,600],"Hortumdan akan su (mL/dakika)",renk="#ef5350",ylim=(0,700)),
 "P18":agac(["Atardamarlar kanı kalpten organlara taşır.","Kılcal damarlarda madde alışverişi olur.","Toplardamar duvarı, atardamar duvarından kalındır.",
             "Küçük kan dolaşımında kanın oksijen oranı azalır.","Akyuvarlar oksijen taşır.","Plazma kanın sıvı kısmıdır.","Kan pulcukları pıhtılaşmada görev alır."]),
 
 "P21":tablo(["Taşınan madde","Kana katıldığı yer","Kandan ayrıldığı yer"],
    [["Oksijen","Akciğerler","Vücut hücreleri"],["Karbondioksit","Vücut hücreleri","Akciğerler"],
     ["Besin","İnce bağırsak","Vücut hücreleri"],["Atık madde (üre)","Vücut hücreleri","Böbrekler"]]),
 
 
 "P26":tablo(["Durak","Alyuvarın günlüğü"],
    [["1. Kalp","Pompalanarak akciğerlere gönderildim."],["2. Akciğerdeki kılcal damarlar","Oksijen aldım, karbondioksit bıraktım."],
     ["3. Kalp","Yeniden pompalanıp vücuda gönderildim."],["4. Bacak kasındaki kılcal damarlar","Oksijen aldım, karbondioksit bıraktım."],
     ["5. Kalp","Toplardamarlarla kalbe geri döndüm."]]),
 
 
 "P29":akis(["İnce\nbağırsak","Kan","Kalp","Atar-\ndamar","K","Kas\nhücresi"],"#fff3e0"),
 
 "P31":tablo(["Dolaşım yapısı","Benzetme","Gerekçe"],
    [["Kalp","Pompa istasyonu","Sıvıyı borulara basınçla iter."],["Atardamar","Merkezden mahallelere giden ana boru","Sıvıyı merkezden uzaklara taşır."],
     ["Kılcal damar","Evlere uzanan ince borular","Sıvı ile kullanıcı arasında alışveriş yapılan yerdir."],["Toplardamar","Su deposu","Kanı uzun süre içinde bekletip saklar."]]),
 "P32":eslestir(["Kalp","Atardamar","Toplardamar","Kılcal damar"],
                ["Kanı organlardan kalbe taşır.","Kanı pompalar.","Hücrelerle madde alışverişi yapılır.","Kanı kalpten organlara taşır."],
                [(0,1),(1,0),(2,3),(3,2)]),
}

GEM={
 "P04":("Single scene on a school lab table, front view: a classroom model of blood circulation built from simple materials, no people except two hands. In the centre, a red rubber hand-pump bulb (like a blood-pressure bulb) is being squeezed by one hand. From the RIGHT end of the bulb, a THICK transparent plastic tube filled with red-coloured water goes out, runs to the right and splits into many very thin transparent tubes that wind through a kitchen sponge block on the far right. From the other side of the sponge the thin tubes join into a THINNER transparent tube with darker purplish water, which runs back along the bottom of the table and enters the LEFT end of the bulb, closing the loop. Small dark arrows printed along the tubes show the flow direction: out of the bulb into the thick tube, through the thin tubes in the sponge, back through the thinner tube into the bulb. "+_ISARET+" Place a star at the bulb, a triangle at the thick tube leaving the bulb, a circle at the thinner return tube near the bulb, and a square at the bundle of very thin tubes inside the sponge. No text, letters or numbers.",[]),
 "P06":("Single scene: a sunny school yard where middle-school students act out blood circulation in a role-play game, seen from slightly above. A long red rope lies on the ground in a big closed loop. Three groups of students wearing coloured vests stand along the rope. Group A: three students in RED vests walk along the rope, each carrying a red ball in both hands. Group B: two students in WHITE vests run toward and catch a student dressed in a green spiky costume who has stepped inside the loop through a gap. Group C: three students in YELLOW vests stand shoulder to shoulder, holding hands to form a wall that closes a gap where the rope has been cut. "+_ISARET+" Place a star at group A, a triangle at group B, and a circle at group C. Do not use the square. No text, letters or numbers.",[]),
 "P09":("Three equal panels in one row, each a close-up of a middle-school student measuring his or her own pulse while looking at a simple wall clock that has only a second hand and tick marks (no numerals). Panel K: the index and middle fingertips of the right hand are pressed lightly on the inner left wrist, on the thumb side. Panel L: the index and middle fingertips are pressed gently on the side of the neck, just below the jaw. Panel M: the THUMB of the right hand is pressed firmly on the inner left wrist, the other fingers are wrapped behind the wrist. No text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P12":("Single textbook schematic, magnified view of a small piece of muscle tissue drawn as a group of rounded pale-pink body cells. On the LEFT edge, a medium-sized red blood vessel enters and branches into a dense network of very thin capillaries that wind between the cells; on the RIGHT side the capillaries join together into a medium-sized blue blood vessel that leaves the picture. The capillaries change colour gradually from red on the left to purple-blue on the right. Small dark arrows inside the vessels show the flow from left to right. "+_ISARET+" Place a star at the red vessel on the left, a triangle at the capillary network in the middle, a circle at the blue vessel on the right, and a square at one of the body cells. No text, letters or numbers.",[]),
 "P14":("Three equal panels in one row, close-up of the same child's knee, same scale and angle. Panel 1: a fresh small scrape with a few drops of bright red blood. Panel 2: the same scrape covered by a dry dark-red crust (scab); no fresh blood. Panel 3: the scab is gone and the skin is almost healed, only a faint pink mark. No text, letters or numbers; leave an empty band under the panels.",["1. gün","2. gün","7. gün"]),
 "P17":("Three transparent laboratory tubes lying side by side on a white table, each cut open lengthwise at one end so the inside of the wall is visible, same length. Tube 1: a THICK-walled, stiff-looking rubber tube with a narrow opening, its wall clearly springy. Tube 2: a THIN-walled, soft, slightly flattened plastic tube with a wide opening; inside the cut-open part, several small pocket-like one-way flaps are attached to the inner wall, all pointing in the same direction. Tube 3: an extremely thin, hair-like glass capillary tube with a wall that is barely visible. No text, letters or numbers; leave an empty band under the tubes.",["1. hortum","2. hortum","3. hortum"]),
 "P19":("Three equal panels in one row, the same 12-year-old girl in plain sports clothes. Panel K: she sits calmly on a sofa reading a book. Panel L: she walks slowly in a park. Panel M: she runs fast on a school running track, sweating. No text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P23":("Single image: "+_DOL+". "+_ISARET+" Place a star at the heart, a triangle at one of the lungs, a circle at the red vessels in the lower leg, and a square at the blue vessels in the upper arm. No text, letters or numbers.",[]),
 "P25":("Two equal panels side by side, close-up of the same person's bare forearm and hand resting palm-up on a clinic table, seen from above, the elbow at the top of the picture and the hand at the bottom. Panel 1: no band; the forearm skin looks normal with faint thin bluish veins. Panel 2: a blue elastic rubber band is tied tightly around the upper part of the forearm just below the elbow; BELOW the band (between the band and the hand) the bluish veins are clearly swollen and raised under the skin; ABOVE the band (toward the elbow) the veins are not swollen. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum"]),
}

# ---------------------------------------------------------------- v3 denetiminde eklenen görseller (22.12.2026)
def _katman(ad,alt,et=("Üst katman","Alt katman"),yl="Kanın hacimce payı (%)"):
    def f(ax):
        ust=[100-a for a in alt]
        ax.bar(ad,alt,.45,color="#b71c1c",ec="k",label=et[1]); ax.bar(ad,ust,.45,bottom=alt,color="#fff176",ec="k",label=et[0])
        for i,a in enumerate(alt):
            ax.text(i,a/2,str(a),ha="center",va="center",color="white",weight="bold"); ax.text(i,a+(100-a)/2,str(100-a),ha="center",va="center",weight="bold")
        ax.set_ylabel(yl); ax.set_ylim(0,105); ax.set_xlim(-.6,len(ad)-.4); ax.spines[["top","right"]].set_visible(False)
        ax.legend(fontsize=9,loc="upper center",bbox_to_anchor=(.5,-.17),ncol=2,frameon=False)
    return (f,(4.6,3.6))
def _ikili_cubuk(ad,a,b,ea,eb,yl,renk=("#90caf9","#e53935"),gen=(6.0,3.5)):
    def f(ax):
        for i,(p,q) in enumerate(zip(a,b)):
            for dx,v,c in((-.19,p,renk[0]),(.19,q,renk[1])):
                ax.bar(i+dx,v,.36,color=c,ec="k"); ax.text(i+dx,v+max(a+b)*.015,str(v),ha="center",va="bottom",fontsize=8.5)
        ax.set_xticks(range(len(ad)),ad); ax.set_ylabel(yl); ax.set_ylim(0,max(a+b)*1.12); ax.spines[["top","right"]].set_visible(False)
        ax.legend(handles=[mp.Patch(fc=renk[0],ec="k",label=ea),mp.Patch(fc=renk[1],ec="k",label=eb)],fontsize=9,loc="upper center",bbox_to_anchor=(.5,-.14),ncol=2,frameon=False)
    return (f,gen)
def _yol_grafigi():
    def f(ax):
        x=[0,1,2,3,4]; y=[97,97,72,72,97]
        ax.plot(x,y,"-o",color="#c62828",lw=2)
        ax.set_xticks(x,["K","L","M","N","P"],weight="bold"); ax.set_ylim(50,105); ax.set_yticks(range(50,101,10))
        ax.set_xlabel("Alyuvarın izlediği yoldaki noktalar"); ax.set_ylabel("Kanın oksijen doygunluğu (%)")
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,3.3))
CIZ.update({
 "P70":_katman(["Deniz düzeyinde","4000 m'de\nüç hafta sonra"],[45,53]),
 "P71":tablo(["Damar türü","Kanın 1 saniyede aldığı yol (cm)"],[["Atardamar","30"],["Kılcal damar","0,05"],["Toplardamar","10"]]),
 "P72":tablo(["100 mL kandaki kısım","Hacmi (mL)"],[["Su","50"],["Suda taşınan maddeler","5"],["Kan hücreleri","45"]]),
 "P73":tablo(["Sporcu","Sayma süresi (saniye)","Sayılan atım"],[["K","10","13"],["L","15","20"],["M","30","36"],["N","20","25"]]),
 "P74":_ikili_cubuk(["Beyin","Bacak kasları","Sindirim\norganları"],[750,1200,2400],[750,9500,600],"Dinlenirken","Hızlı koşarken","Bir dakikada giden kan (mL)"),
 "P75":tablo(["Hayvan","Kütlesi (kg)","Dinlenme nabzı (atım/dakika)"],[["Fare","0,03","600"],["Kedi","4","150"],["Köpek","20","90"],["At","500","35"],["Fil","5000","28"]]),
 "P76":_yol_grafigi(),
})
GEM.update({
 "P77":("Three equal panels in one row, each a clean close-up of children in a school health corner. Panel K: a student holds the round metal end of a stethoscope flat on the middle-left of a classmate's chest (over a T-shirt). Panel L: the index and middle fingertips of one hand are pressed lightly on the inner wrist of another hand, on the thumb side. Panel M: the back of an elderly person's relaxed hand hanging down, with several bluish vessels clearly raised under the thin skin; nobody is touching the hand. No organs drawn, no arrows, no text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P78":("Single circular microscope field of view on a white background, showing the thin transparent tail fin of a living small fish magnified. A wide vessel enters from the left, filled with many small reddish oval blood cells travelling side by side; it branches into a net of extremely thin vessels in the middle, where the blood cells pass ONE BEHIND THE OTHER in a single row; on the right the thin vessels join again into another wide vessel filled with many blood cells. Small dark arrows inside the vessels show the flow from left to right. Between the vessels, pale fin cells. All blood has the same light reddish colour. "+_ISARET+" Place a star at the wide vessel on the left, a circle at one of the extremely thin vessels in the middle, and a triangle at the wide vessel on the right. Do not use the square. No text, letters or numbers.",[]),
})

T=[]
def t(**k): T.append(k)

t(tip="yapı-görev ilişkisi",kalip="görselli",z="orta",g="P01",
  k="Fen öğretmeni, kanın kalp, akciğerler ve vücut hücreleri arasındaki yolunu renksiz bir şema olarak tahtaya çizdi; okların yönü kanın akış yönünü gösteriyor.\n\n**Şemadaki yollardan hangilerinde oksijence zengin kan taşınır?**",
  s=["L ve M","K ve L","K ve N","M ve N"],
  cel=[None,"K yolu kalpten akciğerlere gider; bu yoldaki kan vücuttan dönmüştür, oksijence fakirdir.",
       "K ve N yollarındaki kan vücut hücrelerine oksijen bırakmış kandır; ikisi de oksijence fakirdir.",
       "N yolu vücut hücrelerinden kalbe döner; kan hücrelere oksijen bıraktığı için oksijence fakirdir."],
  coz="Kan akciğerlerde oksijen alır; bu nedenle akciğerlerden kalbe dönen L yolundaki kan oksijence zengindir. Kalp bu kanı M yoluyla vücut hücrelerine pompalar. K yolunda vücuttan dönen kan akciğerlere gider, N yolunda ise oksijenini hücrelere bırakmış kan kalbe döner. 'M ve N' çeldiricisi, vücut tarafındaki bütün yolların aynı kanı taşıdığını sanan öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P02",
  k="Bir hastanede hekim, aynı kişinin farklı damarlarından alınan kan örneklerinde oksijen doygunluğunu ölçtürdü. Doygunluk, kanın taşıyabileceği en fazla oksijenin yüzde kaçını taşıdığını gösterir.\n\n**Ölçüm grafiğine göre yapılabilecek en uygun açıklama hangisidir?**",
  s=["Toplardamar kanında oksijen daha azdır; kan dokulardan geçerken hücrelere oksijen bırakmıştır.",
     "Atardamarlar oksijeni kendileri üretip kana kattıkları için değerleri yüksektir.",
     "Ayaktaki kan kalpten uzak olduğu için hiç oksijen taşımamaktadır.",
     "Toplardamarlarda kan kalpten organlara doğru aktığı için oksijeni azdır."],
  cel=[None,"Damarlar oksijen üretmez; kan oksijeni akciğerlerden alır.",
       "Ayak toplardamarında bile doygunluk %68'dir; kan oksijen taşımaya devam etmektedir.",
       "Toplardamarlar kanı organlardan kalbe getirir; akış yönü ters verilmiştir."],
  coz="Grafikte atardamar örnekleri %96-97, toplardamar örnekleri %68-72 doygunluktadır. Atardamarlar kalpten organlara oksijence zengin kan taşır; kan kılcal damarlarda hücrelere oksijen bırakır ve toplardamarlarla kalbe döner. Bu nedenle toplardamar kanında oksijen azalmıştır; 'kalpten uzak olduğu için hiç oksijen yok' çeldiricisi grafikteki değeri gözden kaçırır.")

t(tip="yapı-görev ilişkisi",kalip="görselli",z="kolay",g="P03",
  k="Bir biyoloji kitabında üç damar türünün enine kesiti aynı ölçekte çizilmiştir.\n\n**Kan ile vücut hücreleri arasındaki madde alışverişinin gerçekleştiği damar hangi harfle gösterilmiştir?**",
  s=["M","K","L","K ve L"],
  cel=[None,"K'nin duvarı kalın ve kaslıdır; bu atardamardır ve kanı kalpten organlara taşır, madde alışverişi yapmaz.",
       "L geniş ama ince duvarlı toplardamardır; kanı kalbe taşır.",
       "Atardamar ve toplardamarın duvarları madde alışverişine uygun değildir."],
  coz="Çizimde M en küçük çaplı ve çok ince duvarlı damardır; bu kılcal damardır. Kılcal damarların duvarı tek kat hücreden oluştuğu için oksijen, besin ve atık maddeler kan ile hücreler arasında buradan geçer. K kalın ve esnek duvarlı atardamar, L ince duvarlı ve geniş boşluklu toplardamardır.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P04",
  k="Fen kulübündeki öğrenciler, dolaşım sistemini puar, hortumlar ve sünger kullanarak modelledi. Puar sıkıldıkça hortumlardaki boyalı su oklar yönünde hareket ediyor.\n\n**Bu modelde kalbi ve kanı kalbe geri getiren damarı temsil eden parçalar sırasıyla hangi işaretlerle gösterilmiştir?**",
  s=["Yıldız - Daire","Yıldız - Üçgen","Kare - Daire","Üçgen - Kare"],
  cel=[None,"Üçgen, puardan çıkan kalın hortumdur; sıvıyı kalpten uzaklaştırdığı için atardamarı temsil eder.",
       "Kare, süngerin içindeki çok ince hortumlardır; bunlar kılcal damarları temsil eder, kalbi değil.",
       "Üçgen atardamarı, kare kılcal damarları temsil eder; kalp puardır."],
  coz="Modelde sıvıyı iterek dolaştıran puar (yıldız) kalbi temsil eder. Oklara göre sıvı puardan kalın hortuma (üçgen, atardamar), oradan süngerdeki ince hortumlara (kare, kılcal damarlar) geçer ve daha ince duvarlı dönüş hortumuyla (daire) puara geri gelir. Kanı organlardan kalbe getiren damar toplardamar olduğundan cevap 'Yıldız - Daire'dir.")

t(tip='veri yorumlama',kalip='grafikli',z='orta',kurgu='KG3',g='P70',
  islev='Öğrenci kan katmanlarının paylarını ve bu payların nasıl değiştiğini yalnız görselden alır.',
  k='Bir dağcıdan önce deniz düzeyinde, sonra 4000 m yükseklikteki kampta geçen üç haftanın sonunda kan örneği alınıyor. Örnekler döndürülünce tüpte iki katman oluşuyor. Kan hücrelerinin en kalabalığı alyuvarlar olduğu için alt katmanın neredeyse tamamı alyuvardır. Katmanların payları grafikteki gibidir.\n\n**Dağcının kanındaki değişimle ilgili en uygun çıkarım hangisidir?**',
  s=['Alyuvarların payı arttığı için aynı hacimdeki kan daha çok oksijen taşıyabilir.',
     'Plazmanın payı arttığı için aynı hacimdeki kan daha çok besin taşıyabilir.',
     'Alyuvarların payı azaldığı için aynı hacimdeki kan daha az oksijen taşıyabilir.',
     'Katmanların toplamı değişmediği için kanın oksijen taşıması aynı kalır.'],
  cel=[None,
       "Üst katman plazmadır ve payı 55'ten 47'ye inmiştir; öğrenci katmanları ters adlandırmıştır.",
       "Alt katmanın payı 45'ten 53'e çıkmıştır; öğrenci iki sütunun sırasını karıştırmıştır.",
       "Toplam her zaman %100'dür; oksijen taşınmasını toplam değil, alyuvarların payı belirler."],
  coz="Döndürülen kanda ağır olan kan hücreleri altta, plazma üstte toplanır. Alt katmanın payı %45'ten %53'e çıkmış, plazmanın payı %55'ten %47'ye inmiştir. Oksijeni alyuvarlar taşıdığından aynı hacimdeki kan artık daha çok oksijen taşıyabilir. Bu değişim, havada oksijenin az olduğu yüksek yerlerde vücudun uyum sağlamasına yardım eder.")

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P06",
  k="Beden eğitimi ve fen öğretmenleri birlikte okul bahçesinde 'kan hücreleri' rol oyunu düzenledi. Yere serilen ip damarları, renkli yelekli öğrenci grupları kan hücrelerini canlandırıyor.\n\n**Rol oyununda kan pulcuklarını canlandıran öğrenci grubu hangi işaretle gösterilmiştir?**",
  s=["Daire","Yıldız","Üçgen","Yıldız ve daire"],
  cel=[None,"Yıldızlı grup kırmızı topları taşıyarak dolaşmaktadır; oksijen taşıyan alyuvarları canlandırır.",
       "Üçgenli grup yeşil kostümlü 'mikrobu' yakalamaktadır; mikroplarla savaşan akyuvarları canlandırır.",
       "Yıldızlı grup alyuvarları canlandırır; kan pulcukları yalnız ipteki kesik yeri kapatan gruptur."],
  coz="Kan pulcukları, damar zarar gördüğünde kanın pıhtılaşmasını sağlayarak kan kaybını önler. Rol oyununda daire ile gösterilen sarı yelekli öğrenciler, ipin kesildiği yeri el ele tutuşarak kapatmaktadır; bu, yaralanan damarın pıhtıyla kapatılmasını canlandırır. Yıldızlı grup oksijen taşıyan alyuvarları, üçgenli grup mikroplarla savaşan akyuvarları temsil eder.")

t(tip="sınıflandırma",kalip="görselli",z="orta",g="P07",
  k="Elçin, ders kitabından üç damar türünün özelliklerini bir tabloya aktardı ancak damarların adlarını yazmayı unuttu.\n\n**Tablodaki K, L ve M damarları sırasıyla hangileridir?**",
  s=["Kılcal damar - Atardamar - Toplardamar","Atardamar - Kılcal damar - Toplardamar",
     "Kılcal damar - Toplardamar - Atardamar","Toplardamar - Atardamar - Kılcal damar"],
  cel=[None,"K'nin duvarı tek kat hücredir ve atar ile toplardamar arasında yer alır; bu kılcal damardır.",
       "L kanı kalpten organlara taşır ve basıncı yüksektir; bu atardamardır, toplardamar değildir.",
       "K tek kat hücreli duvara sahiptir; toplardamarın duvarı birden çok katmanlıdır ve kapakçıklıdır."],
  coz="Tabloda K'nin duvarı tek kat hücrelidir ve L ile M arasında bulunur; bu kılcal damardır. L kalın ve esnek duvarlıdır, kanı kalpten organlara yüksek basınçla taşır; bu atardamardır. M ince duvarlı ve kapakçıklıdır, kanı organlardan kalbe getirir; bu toplardamardır.")

t(tip='veri yorumlama',kalip='grafikli',z='orta',kurgu='KG3',g='P08',
  islev='Öğrenci nabzın zamanla değişimini yalnız görselden alır.',
  k="Doruk, nabzını ölçen bir saat takarak önce 2 dakika dinlendi, sonra 4 dakika koştu ve ardından 4 dakika oturdu. Saatin kaydettiği nabız değerleri grafikte verilmiştir.\n\n**Doruk'un nabzındaki değişim için en uygun açıklama hangisidir?**",
  s=['Koşu bittikten sonra da kaslara bir süre fazladan kan gönderilmiştir.',
     'Koşu biter bitmez kasların oksijen ihtiyacı başlangıçtaki düzeye inmiştir.',
     'Koşunun ilk iki dakikasında kasların oksijen ihtiyacı değişmemiştir.',
     'Kaslara dakikada en çok kan, koşu bittikten iki dakika sonra gönderilmiştir.'],
  cel=[None,
       "Koşu 6. dakikada bitmiştir; 10. dakikada bile nabız 95'tir, 80'e inmemiştir.",
       "Koşunun ilk iki dakikasında (2-4) nabız 80'den 135'e çıkmıştır; ihtiyaç hızla artmıştır.",
       "Nabzın en yüksek olduğu an koşunun sonudur (6. dakika, 150); 8. dakikada 110'a inmiştir."],
  coz="Nabız dinlenirken 80, koşunun sonunda (6. dakika) 150'dir. Oturmaya başlayınca azalır ama 10. dakikada hâlâ 95'tir. Nabzın başlangıç değerinden yüksek kalması, kalbin dinlenmenin ilk dakikalarında da kaslara fazladan kan gönderdiğini gösterir. Böylece kaslara oksijen taşınır, biriken karbondioksit uzaklaştırılır.")

t(tip='neden-sonuç',kalip='bağlam',z='kolay',kurgu='KG17',
  k="Kışın eldivensiz kartopu oynayan Alper'in parmak uçları bir süre sonra soluyor. Eve girip ellerini ısıttığında parmakları yeniden pembeleşiyor. Deriye yakın ince damarlar soğukta daralır, sıcakta genişler.\n\n**Alper'in parmak uçlarının soğukta solmasının nedeni hangisidir?**",
  s=['Deriye yakın damarlardan geçen kanın azalması',
     'Alyuvarların soğukta parçalanıp yok olması',
     'Kalbin kan pompalamayı kısa süre bırakması',
     'Parmaklardaki kanın yalnız plazmaya dönüşmesi'],
  cel=[None,
       'Alyuvarlar yok olsaydı parmaklar ısınır ısınmaz pembeleşemezdi; değişen, oradan geçen kan miktarıdır.',
       'Kalp sürekli çalışır; dursaydı yalnız parmak uçları değil bütün vücut etkilenirdi.',
       'Kan hücreleri plazmaya dönüşmez; plazma kanın ayrı bir kısmıdır.'],
  coz='Kana kırmızı rengini alyuvarlar verir. Soğukta deriye yakın damarlar daralınca parmak uçlarından daha az kan geçer ve deri soluk görünür. Isınınca damarlar genişler, geçen kan artar ve pembe renk geri gelir. Rengin hemen düzelmesi alyuvarların yok olmadığını gösterir.')

t(tip="hata bulma",kalip="görselli",z="orta",g="P09",
  k="Beden eğitimi dersinde üç öğrenci, saniye ibreli duvar saatine bakarak kendi nabızlarını ölçüyor.\n\n**Hangi öğrencinin nabız ölçme yöntemi hatalıdır?**",
  s=["M","K","L","K ve L"],
  cel=[None,"K'de işaret ve orta parmak bileğin iç yüzüne, başparmak tarafına hafifçe bastırılmıştır; doğru yöntemdir.",
       "L'de iki parmak boynun yan tarafına hafifçe konmuştur; boyundaki atardamarda da nabız ölçülebilir.",
       "K ve L'de nabız doğru yerden ve doğru parmaklarla ölçülmektedir."],
  coz="Nabız, kalbin her kasılmasında atardamarlarda oluşan atımın hissedilmesidir ve bilek ya da boyun gibi atardamarın deriye yakın olduğu yerlerden işaret ve orta parmakla ölçülür. M'deki öğrenci başparmağını kullanmaktadır; başparmakta da hissedilebilen bir atım olduğundan kendi atımını sayıp yanlış sonuç bulabilir. Ayrıca sert bastırmak atımın hissedilmesini zorlaştırır.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P10",
  k="Kaan, küçük kan dolaşımını anlatmak için olayları kartlara yazdı ama kartları karışık sırayla panoya astı.\n\n**Kartlar küçük kan dolaşımındaki olay sırasına göre dizilirse doğru dizilim hangisi olur?**",
  s=["N - L - K - M","L - N - K - M","N - K - L - M","N - L - M - K"],
  cel=[None,"Kalp, akciğerlere pompaladığı kanı önce vücuttan almalıdır; N, L'den önce gelir.",
       "Kan akciğerlere ulaşmadan (L) oksijen alamaz (K).",
       "Kan, akciğerlerde oksijen almadan (K) kalbe 'oksijence zengin' olarak dönemez (M)."],
  coz="Vücuttan dönen oksijence fakir kan önce kalbe ulaşır (N). Kalp bu kanı akciğerlere pompalar (L); kan akciğerlerde karbondioksit bırakıp oksijen alır (K) ve oksijence zengin olarak kalbe döner (M). Küçük kan dolaşımında kanın oksijen oranı artar; 'N - L - M - K' dizilimi oksijenlenmeyi kalbe dönüşten sonraya koyduğu için hatalıdır.")

t(tip="bilim tarihi yorumu",kalip="görselli",z="zor",g="P11",
  k="Tarih ve fen öğretmenlerinin ortak hazırladığı bir zaman şeridinde, kan dolaşımıyla ilgili üç önemli bilimsel çalışma gösterilmiştir.\n\n**Zaman şeridindeki bilgilere göre aşağıdakilerden hangisi söylenebilir?**",
  s=["Küçük kan dolaşımı, kılcal damarların mikroskopla gözlenmesinden yüzyıllar önce tanımlanmıştır.",
     "Küçük kan dolaşımını ilk tanımlayan bilim insanı William Harvey'dir.",
     "Kılcal damarlar İbnü'n Nefis tarafından mikroskopla gözlenmiştir.",
     "Kanın vücutta dolaştığı fikri ilk kez kılcal damarların gözlenmesiyle ortaya atılmıştır."],
  cel=[None,"Harvey'in çalışması 1628 yılına aittir; küçük dolaşım İbnü'n Nefis tarafından 13. yüzyılda tanımlanmıştır.",
       "Şeride göre kılcal damarları mikroskopla Malpighi (1661) gözlemlemiştir.",
       "Harvey 1628'de kanın dolaştığını göstermiştir; kılcal damarlar ise 1661'de gözlenmiştir."],
  coz="Zaman şeridinde İbnü'n Nefis'in küçük kan dolaşımını 13. yüzyılda tanımlayıp çizdiği, kılcal damarların ise 1661'de Malpighi tarafından mikroskopla gözlendiği görülmektedir; arada yaklaşık dört yüzyıl vardır. Harvey'in çalışması (1628) küçük dolaşımın tanımlanmasından sonradır. 'Harvey ilk tanımlayan kişidir' çeldiricisi, Batı kaynaklarında öne çıkan adı ilk keşif sanan öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P12",
  k="Büyütülmüş bir kas dokusu çiziminde, kanın kas hücreleri arasından geçtiği damarlar işaretlenmiştir. Damarlardaki küçük oklar akış yönünü gösteriyor.\n\n**Kan, işaretli damarlardan hangi sırayla geçer?**",
  s=["Yıldız - Üçgen - Daire","Daire - Üçgen - Yıldız","Üçgen - Yıldız - Daire","Yıldız - Daire - Üçgen"],
  cel=[None,"Oklar soldan sağa doğrudur; daire akışın sonundaki damardır.",
       "Kan kılcal ağa (üçgen) ancak onu besleyen damardan (yıldız) gelerek ulaşır.",
       "Kan, kılcal damarlardan geçmeden toplardamara (daire) ulaşamaz."],
  coz="Çizimde oklar soldan sağa doğrudur: kan soldaki kırmızı damardan (yıldız, atardamar) gelir, hücreler arasındaki ince kılcal ağdan (üçgen) geçer ve sağdaki mavi damarla (daire, toplardamar) dokudan ayrılır. Kılcal damarlarda renk kırmızıdan mora döner; bu, kanın hücrelere oksijen bıraktığını gösterir. Kare ise kan değil, madde alışverişi yapılan kas hücresidir.")

t(tip='genelleme çürütme',kalip='bağlam',z='kolay',kurgu='KG10',
  k="Elif, kanın görevini anlatırken 'Kan, vücutta yalnız oksijen taşır.' diyor. Arkadaşı Baran bu genellemenin yanlış olduğunu tek bir örnekle göstermek istiyor.\n\n**Baran'ın kullanacağı örnek hangisi olmalıdır?**",
  s=['İnce bağırsakta emilen besinin bacak kasına ulaşması',
     'Akciğerlerde alınan oksijenin beyne ulaşması',
     'Kalbin kasılırken stetoskopla duyulan bir ses çıkarması',
     'Atardamar duvarının toplardamar duvarından kalın olması'],
  cel=[None,
       "Bu örnekte taşınan madde yine oksijendir; Elif'in genellemesini çürütmez, destekler.",
       'Kalbin çalışmasıyla ilgili doğru bir bilgidir ama kanın hangi maddeleri taşıdığını göstermez.',
       'Damarların yapısını anlatır; kanla taşınan maddeler hakkında bir kanıt vermez.'],
  coz="'Yalnız oksijen taşır' genellemesini çürütmek için kanın oksijen dışında bir madde taşıdığı bir örnek gerekir. Besinler ince bağırsaktan kana geçer ve kanla kas hücrelerine ulaşır; bu tek örnek genellemeyi bozmaya yeter. Kan ayrıca karbondioksidi ve atık maddeleri de taşır.")

t(tip="öncüllü çıkarım",kalip="görselli",z="zor",g="P13",sira=True,dogru="I, II ve III",
  k="Bir laboratuvar, üç kişinin kan tahlilinde kan hücresi sayılarını normal değerlerle karşılaştırarak tabloya yazdı.\nI. K kişisinin vücudu bir mikropla mücadele ediyor olabilir.\nII. L kişisinde dokulara oksijen taşınması azalabilir.\nIII. M kişisinde küçük bir kesikte kanama daha geç durabilir.\n\n**Tahlil tablosuna göre bu yorumlardan hangileri yapılabilir?**",
  s=ONC2,
  cel=["I ve III de yapılabilir; akyuvar artışı savunmayla, pulcuk azlığı pıhtılaşmayla ilgilidir.",
       "II de yapılabilir; L'de oksijen taşıyan alyuvarlar normalden azdır.",
       "I de yapılabilir; K'de akyuvar sayısı normalden yüksektir.",None],
  coz="K'de akyuvar sayısı normalden yüksektir; akyuvarlar mikroplarla savaştığı için bu, vücudun bir mikropla mücadele ettiğini düşündürür (I). L'de oksijen taşıyan alyuvarlar normalden azdır (II). M'de pıhtılaşmayı sağlayan kan pulcukları azdır; kanamanın durması gecikebilir (III). Üç yorum da tablodaki verilere ve kan hücrelerinin görevlerine dayanır.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P14",
  k="Bisikletten düşüp dizini sıyıran Ali'nin annesi, yaranın iyileşmesini bir hafta boyunca fotoğrafladı; fotoğraflardan çizimler yapıldı.\n\n**1. günden 2. güne yaranın üzerinde kabuk oluşmasında en çok hangi kan bileşeni görev almıştır?**",
  s=["Kan pulcukları","Alyuvarlar","Akyuvarlar","Plazmadaki su"],
  cel=[None,"Alyuvarlar oksijen taşır; kabuğun rengi onlardan gelse de pıhtılaşmayı başlatan onlar değildir.",
       "Akyuvarlar yaraya giren mikroplarla savaşır; kanamayı durdurmazlar.",
       "Plazmadaki su taşımada görev alır; pıhtılaşmayı sağlamaz."],
  coz="Çizimde 1. günde yaradan kan sızmakta, 2. günde yaranın üstü koyu kırmızı bir kabukla kapanmaktadır. Damar zarar gördüğünde kan pulcukları pıhtılaşmayı başlatır; pıhtı kurudukça kabuk oluşur ve kan kaybı durur. 7. günde kabuk düşmüş, deri neredeyse iyileşmiştir.")

t(tip='veri yorumlama',kalip='görselli',z='orta',kurgu='KG3',g='P71',
  islev='Öğrenci kanın üç damar türündeki hızını yalnız görselden alır.',
  k='Bir tıp müzesindeki etkileşimli ekranda, dinlenen bir yetişkinin damarlarında kanın bir saniyede yaklaşık ne kadar yol aldığı gösteriliyor.\n\n**Kanın hızı ile damarların görevi arasındaki ilişkiyi hangi açıklama doğru kurar?**',
  s=['Kan kılcal damarda çok yavaş aktığı için madde alışverişine yeterli zaman kalır.',
     'Kan atardamarda çok hızlı aktığı için madde alışverişi en çok bu damarda olur.',
     'Kan toplardamarda en hızlı aktığı için kalbe geri akmadan ulaşır.',
     'Kan kılcal damarda en yavaş aktığı için burada kapakçıklar kanı durdurur.'],
  cel=[None,
       'Hızlı akan kanla alışveriş zorlaşır; ayrıca atardamarın kalın duvarı madde geçişine uygun değildir.',
       'Tabloya göre en hızlı akış toplardamarda (10 cm) değil, atardamardadır (30 cm).',
       'Kapakçıklar kılcal damarlarda değil toplardamarlarda bulunur ve kanı durdurmaz, geri akmasını önler.'],
  coz='Tabloda kan atardamarda saniyede 30 cm, toplardamarda 10 cm, kılcal damarda ise yalnız 0,05 cm ilerler. Kılcal damarlar hücrelerle madde alışverişinin yapıldığı yerdir. Kanın burada çok yavaş akması oksijen, besin ve atık maddelerin ince duvardan geçmesine zaman tanır.')

t(tip="model-benzetme",kalip="grafikli",z="orta",g="P16",
  k="Puar ve hortumla kurulan dolaşım modelinde Ece, puarı dakikada farklı sayılarda sıkarak hortumdan bir dakikada akan suyu ölçtü.\n\n**Bu modelin sonuçları, gerçek dolaşım sistemi için hangi çıkarımı destekler?**",
  s=["Kalp dakikada daha çok kasıldıkça organlara giden kan miktarı artar.",
     "Kalbin atım sayısı, organlara giden kan miktarını etkilemez.",
     "Kalp daha yavaş attıkça organlara daha çok kan ulaşır.",
     "Organlara giden kan miktarı yalnız damarların uzunluğuna bağlıdır."],
  cel=[None,"Grafikte sıkma sayısı arttıkça akan su miktarı 200 mL'den 600 mL'ye çıkmıştır.",
       "Model ters yönde bir ilişki göstermektedir; sıkma azalınca akan su azalmıştır.",
       "Modelde hortum uzunluğu değiştirilmemiştir; bu konuda çıkarım yapılamaz."],
  coz="Modelde puar kalbi, puarın sıkılması kalbin kasılmasını temsil eder. Grafikte dakikadaki sıkma sayısı 20'den 60'a çıkınca hortumdan akan su 200 mL'den 600 mL'ye çıkmıştır. Buna benzer biçimde kalbin dakikadaki atım sayısı arttığında organlara birim zamanda daha çok kan pompalanır; egzersizde nabzın yükselmesi bu nedenle önemlidir.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P17",
  k="Müze için dolaşım sistemi maketi hazırlayan Selin, damar türlerini temsil etmek için üç farklı hortum buldu. Hortumların uç kısımları içi görünecek biçimde kesilmiştir.\n\n**Selin'in toplardamarı temsil etmek için seçmesi en uygun hortum ve gerekçesi hangisidir?**",
  s=["2. hortum; ince duvarlı ve içi kapakçıklıdır.","1. hortum; kalın ve esnek duvarlıdır.",
     "3. hortum; duvarı neredeyse görünmeyecek kadar incedir.","2. hortum; duvarı tek kat hücre kadar incedir."],
  cel=[None,"Kalın ve esnek duvar, kalpten yüksek basınçla çıkan kanı taşıyan atardamarın özelliğidir.",
       "Kıl inceliğinde, duvarı neredeyse görünmeyen hortum kılcal damarı temsil eder.",
       "Hortum doğru seçilmiş ama gerekçe kılcal damara aittir; toplardamarın duvarı tek kat hücre değildir."],
  coz="Toplardamarlar kanı organlardan kalbe düşük basınçla taşır; duvarları atardamarlarınkinden incedir ve içlerinde kanın geri akmasını önleyen kapakçıklar bulunur. Çizimde ince duvarlı ve içinde tek yönlü kapakçıklar olan 2. hortum bu özellikleri taşır. 1. hortum atardamarı, 3. hortum kılcal damarı temsil etmeye daha uygundur.")

T.append(dict(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P18",kurgu="KG6",
 k="İlk yardım kursunun kapanış oyununda Alperen, dallanmış ağaçtaki ifadeleri doğru (D) ya da yanlış (Y) diye değerlendirerek 1. çıkıştan çıkıyor. Kurs eğitmeni, 1. çıkışa varmak için tek bir hatanın yettiğini belirtiyor.\n\n**Alperen'i 1. çıkışa götüren hatalı değerlendirme hangi ifadededir?**",
 s=["Küçük kan dolaşımında kanın oksijen oranı azalır.",
 "Kılcal damarlarda madde alışverişi olur.",
 "Atardamarlar kanı kalpten organlara taşır.",
 "Akyuvarlar oksijen taşır."],
 cel=[None,
 "Alperen bu ifadeye D demiştir; besin ve oksijen dokulara kılcal damarlardan geçtiği için bu değerlendirme doğrudur.",
 "İlk kutuda D okunu izlemiştir; atardamarlar kanı kalpten uzaklaştırdığı için bu değerlendirme doğrudur.",
 "Akyuvar kutusuna ikinci ifadede Y diyenler gelir; Alperen'in yolu bu kutudan geçmez."],
 coz="1. çıkışa giden yol D, D, D'dir. İlk iki ifade gerçekten doğrudur. Küçük kan dolaşımında kan akciğerlere gider ve oksijen alır; kandaki oksijen oranı azalmaz, artar. Alperen son kutudaki bu ifadeye D dediği için 2. çıkış yerine 1. çıkışa varmıştır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P19",
  k="Sağlık bilgisi dersinde aynı öğrencinin günün farklı anlarındaki etkinlikleri çizilmiştir.\n\n**Hangi etkinlik sırasında öğrencinin kalbinin dakikadaki atım sayısının en yüksek olması beklenir ve neden?**",
  s=["M; koşan kaslar en çok oksijene ihtiyaç duyar.","K; dinlenirken kalp kanı daha hızlı pompalar.",
     "L; yürürken kasların oksijen ihtiyacı en yüksektir.","M; koşarken kalp kanı vücuttan uzak tutar."],
  cel=[None,"Dinlenirken kasların oksijen ihtiyacı en düşüktür; nabız da en düşüktür.",
       "Yavaş yürüyüş, hızlı koşuya göre daha az oksijen gerektirir.",
       "Etkinlik doğru seçilmiş ama gerekçe yanlıştır; kalp kanı vücuda daha hızlı pompalar."],
  coz="Çizimde K'de öğrenci kitap okumakta, L'de yavaş yürümekte, M'de terleyerek hızlı koşmaktadır. Etkinlik ağırlaştıkça kas hücrelerinin oksijen ve besin ihtiyacı artar; kalp bu ihtiyacı karşılamak için daha hızlı atar. Bu nedenle en yüksek nabız M'de beklenir.")

t(tip='koşul değiştirme',kalip='görselli',z='orta',kurgu='KG5',g='P72',
  islev='Öğrenci kanın kısımlarının hacmini yalnız görselden alır.',
  k='Bir spor hekimi, 100 mL kanın hangi kısımlardan oluştuğunu tabloyla gösteriyor. Sıcak havada uzun süre koşup su içmeyen bir sporcuda bu 100 mL kandan 10 mL suyun eksildiğini, başka hiçbir kısmın değişmediğini düşünmelerini istiyor.\n\n**Bu durumda plazmanın hacmi ve kan hücrelerinin kandaki payı için ne söylenir?**',
  s=['Plazma 45 mL olur, hücrelerin payı artar.',
     'Plazma 45 mL olur, hücrelerin payı değişmez.',
     'Plazma 40 mL olur, hücrelerin payı artar.',
     'Plazma 55 mL kalır, hücrelerin payı azalır.'],
  cel=[None,
       "Hücrelerin hacmi (45 mL) değişmez ama toplam 100 mL'den 90 mL'ye iner; bu yüzden pay aynı kalmaz.",
       'Plazmayı yalnız su sanıp 50 - 10 = 40 bulur; suda taşınan 5 mL madde de plazmanın parçasıdır.',
       'Suyun plazmanın dışında olduğunu sanır; oysa eksilen su plazmadan gider.'],
  coz="Plazma, su ile suda taşınan maddelerden oluşur: 50 + 5 = 55 mL. 10 mL su eksilince plazma 45 mL olur. Kan hücreleri 45 mL kalır, toplam 90 mL'ye iner. Hücrelerin payı 45/100'den 45/90'a, yani %45'ten %50'ye çıkar.")

t(tip="sistemler arası ilişki",kalip="görselli",z="zor",g="P21",
  k="Bir sağlık dergisi, kanla taşınan bazı maddelerin kana nerede katılıp kandan nerede ayrıldığını tablo hâlinde vermiştir.\n\n**Tabloya göre kanın vücuttaki rolü için en uygun açıklama hangisidir?**",
  s=["Sindirim, solunum ve boşaltım sistemlerini vücut hücrelerine bağlar.",
     "Yalnız solunum sistemiyle vücut hücreleri arasında madde taşır.",
     "Maddeleri yalnız vücut hücrelerinden dışarıya taşır.",
     "Atık maddeleri akciğerlere, oksijeni böbreklere taşır."],
  cel=[None,"Tabloda besin ince bağırsaktan, atık madde böbreklere taşınmaktadır; yalnız solunum değildir.",
       "Oksijen ve besin dışarıdan hücrelere taşınır; taşıma iki yönlüdür.",
       "Tabloya göre üre böbreklere, oksijen hücrelere taşınır; yerler karıştırılmıştır."],
  coz="Tabloda oksijen akciğerlerde (solunum), besin ince bağırsakta (sindirim) kana katılıp vücut hücrelerine taşınmaktadır; karbondioksit akciğerlere, üre ise böbreklere (boşaltım) götürülmektedir. Kan bu sistemlerle vücut hücreleri arasında taşıma yaparak onları birbirine bağlar. 'Yalnız solunum sistemi' çeldiricisi tablonun ilk iki satırına bakıp kalanını gözden kaçıran öğrenciyi yakalar.")

t(tip='ölçümleri karşılaştırma',kalip='görselli',z='orta',kurgu='KG1',g='P73',sira=True,dogru='L',
  islev='Öğrenci sayma sürelerini ve sayılan atımları yalnız görselden alır.',
  k='Okul takımının antrenörü, ısınmadan sonra dört sporcudan bileklerindeki atımı saymalarını istiyor. Sporcular farklı sürelerle saydığı için sonuçlar doğrudan karşılaştırılamıyor.\n\n**Dakikadaki nabzı en yüksek olan sporcu hangisidir?**',
  s=['K',
     'L',
     'M',
     'N'],
  cel=['En kısa sürede sayıldığı için en hızlı sanılır; oysa 13 × 6 = 78 atım/dakikadır.',
       None,
       'Yalnız sayılan atıma bakar (36 en büyük); oysa 36 × 2 = 72 atım/dakikadır.',
       "20 saniyeyi de 4 ile çarpıp 100 bulur; bir dakikada üç tane 20 saniye vardır, 25 × 3 = 75'tir."],
  coz="Karşılaştırmak için bütün ölçümler bir dakikaya çevrilir. K: 60 : 10 = 6, 13 × 6 = 78. L: 60 : 15 = 4, 20 × 4 = 80. M: 60 : 30 = 2, 36 × 2 = 72. N: 60 : 20 = 3, 25 × 3 = 75. En yüksek nabız 80 atım/dakika ile L'dedir.")

t(tip="yapı-görev ilişkisi",kalip="görselli",z="orta",g="P23",
  k="Bir ders kitabında, giyinik bir çocuk silueti üzerinde dolaşım sistemi şeması verilmiş ve bazı yapılar işaretlenmiştir.\n\n**Küçük kan dolaşımında kanın kalpten çıkıp yeniden kalbe dönünceye kadar uğradığı yapılar hangi işaretlerle gösterilmiştir?**",
  s=["Yıldız ve üçgen","Yıldız ve daire","Üçgen ve kare","Daire ve kare"],
  cel=[None,"Daire bacaktaki damarları gösterir; bacağa giden kan büyük dolaşıma aittir.",
       "Küçük dolaşım yalnız kalp ile akciğerler arasındadır; kol damarları (kare) büyük dolaşımdadır.",
       "Bacak ve kol damarları büyük kan dolaşımına aittir."],
  coz="Küçük kan dolaşımı kalp ile akciğerler arasında gerçekleşir: kan kalpten (yıldız) akciğerlere (üçgen) gider, oksijen alır ve kalbe döner. Bacaktaki (daire) ve koldaki (kare) damarlar, kalpten vücuda giden ve vücuttan kalbe dönen büyük kan dolaşımının parçalarıdır.")

t(tip='veriden çıkarım',kalip='grafikli',z='orta',kurgu='KG3',g='P74',
  islev='Öğrenci organlara giden kan miktarlarını yalnız görselden alır.',
  k='Bir spor bilimleri laboratuvarında aynı atletin dinlenirken ve hızlı koşarken bazı organlarına bir dakikada giden kan miktarı ölçülüyor.\n\n**Bu verilerle açıklanabilecek durum hangisidir?**',
  s=['Yemekten hemen sonra koşan kişide besinlerin kana geçişi yavaşlayabilir.',
     'Koşu sırasında beyne giden kan azaldığı için dikkat dağılır.',
     'Dinlenirken bacak kaslarına kan gitmediği için kaslar gevşer.',
     'Koşu sırasında kalbin pompaladığı kanın tamamı bacaklara gider.'],
  cel=[None,
       "Beyne giden kan iki durumda da 750 mL'dir; azalma yoktur.",
       'Dinlenirken de bacak kaslarına dakikada 1200 mL kan gitmektedir.',
       'Koşarken beyne 750 mL, sindirim organlarına 600 mL kan gitmeyi sürdürür.'],
  coz="Koşarken bacak kaslarına giden kan 1200 mL'den 9500 mL'ye çıkmış, sindirim organlarına giden kan 2400 mL'den 600 mL'ye inmiştir. Besinler sindirim organlarında kana geçer. Bu organlara daha az kan gidince besinlerin kana geçişi yavaşlayabilir. Beyne giden kan ise değişmemiştir.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P25",
  k="Kan alma işleminden önce hemşire, hastanın ön koluna lastik bir bant bağlıyor. Bant bağlanmadan önceki ve bağlandıktan sonraki görünüm çizilmiştir.\n\n**2. durumda bandın el tarafındaki damarların şişmesi neyi gösterir?**",
  s=["Bu damarlarda kan elden kalbe doğru akmaktadır.","Bu damarlarda kan kalpten ele doğru akmaktadır.",
     "Bant, kalbin kan pompalamasını tamamen durdurmuştur.","Bandın altındaki damarlar kanı depolayan atardamarlardır."],
  cel=[None,"Kan kalpten ele aksaydı, birikme bandın dirsek tarafında olurdu.",
       "Bant yalnız koldaki dönüş yolunu sıkıştırır; kalbin çalışmasını durdurmaz.",
       "Deriye yakın, bandın altında şişen damarlar toplardamarlardır ve kanı depolamaz."],
  coz="Çizimde bant dirseğin hemen altına bağlanmış ve damarlar yalnız bandın el tarafında şişmiştir. Bu damarlar deriye yakın toplardamarlardır; kan bunlarda elden kalbe doğru akar. Bant yolu sıkıştırınca kalbe dönemeyen kan bandın gerisinde birikir. Harvey de benzer gözlemlerle toplardamarlarda kanın kalbe doğru aktığını göstermiştir.")

t(tip="hata bulma",kalip="görselli",z="zor",g="P26",
  k="Fen dersinde Defne, bir alyuvarın vücuttaki yolculuğunu anlatan bir günlük yazdı ve durakları tabloya geçirdi.\n\n**Defne'nin günlüğündeki bilimsel hata hangi duraktadır ve doğrusu nedir?**",
  s=["4. durak; alyuvar burada oksijen bırakıp karbondioksit alır.","2. durak; alyuvar burada oksijen bırakıp karbondioksit alır.",
     "5. durak; kan kalbe atardamarlarla döner.","1. durak; kalp kanı akciğerlere değil vücuda gönderir."],
  cel=[None,"Akciğerdeki kılcal damarlarda kan oksijen alır; 2. durak doğrudur.",
       "Kan kalbe toplardamarlarla döner; 5. durak doğrudur.",
       "Vücuttan dönen kan önce akciğerlere gönderilir; 1. durak doğrudur."],
  coz="Alyuvar akciğerdeki kılcal damarlarda oksijen alır, karbondioksit bırakır (2. durak). Bacak kasındaki kılcal damarlarda ise kas hücrelerine oksijen bırakıp karbondioksit almalıdır; Defne 4. durakta akciğerdeki olayı tekrarlamıştır. Büyük kan dolaşımında kanın oksijen oranı azalır; bu nedenle doğrusu 'oksijen bıraktım, karbondioksit aldım' olmalıdır.")

t(tip='eşleştirme',kalip='görselli',z='kolay',kurgu='KG12',g='P77',
  islev='Öğrenci hangi gözlemin vücudun neresinde ve nasıl yapıldığını yalnız görselden alır.',
  k='Okulun sağlık köşesinde öğrenciler, vücudu kesmeden dolaşım sistemi yapıları hakkında bilgi toplamak için üç gözlem yapıyor.\n\n**K, L ve M gözlemleriyle hakkında bilgi toplanan yapılar sırasıyla hangileridir?**',
  s=['Kalp - Atardamar - Toplardamar',
     'Kalp - Toplardamar - Atardamar',
     'Atardamar - Kalp - Toplardamar',
     'Kalp - Atardamar - Kılcal damar'],
  cel=[None,
       'Bilekte hissedilen atım atardamardan gelir; el sırtında mavimsi görünen damarlar ise toplardamardır.',
       'Göğse konan stetoskopla damar değil kalp dinlenir; bilekteki atım da atardamara aittir.',
       'Kılcal damarlar gözle görülemeyecek kadar incedir; elin sırtında kabaran damarlar toplardamardır.'],
  coz="K'de göğse konan stetoskopla kalbin sesi dinlenir. L'de bilekten hissedilen atım, kalbin kasılmasıyla atardamarda oluşan atımdır (nabız). M'de elin sırtında deri altında kabarık ve mavimsi görünen damarlar, kanı kalbe geri taşıyan toplardamarlardır.")

t(tip='kural çıkarma',kalip='grafikli',z='orta',kurgu='KG14',g='P75',
  islev='Öğrenci hayvanların kütlesini ve nabzını yalnız görselden alır.',
  k='Bir veteriner, muayene ettiği memeli hayvanların dinlenme nabzını kütleleriyle birlikte listelemiş. Kliniğe ilk kez 2 kg kütleli sağlıklı bir tavşan getiriliyor.\n\n**Veterinerin listesindeki ilişkiye göre tavşanın dinlenme nabzı için en uygun tahmin hangisidir?**',
  s=['Dakikada yaklaşık 200 atım',
     'Dakikada yaklaşık 120 atım',
     'Dakikada yaklaşık 60 atım',
     'Dakikada yaklaşık 700 atım'],
  cel=[None,
       'Tavşan kediden küçük diye nabzının da kediden az olacağını düşünür; ilişki ters yöndedir.',
       'Tavşanı köpek ile at arasına koyar; oysa kütlesi kediden bile küçüktür.',
       "Küçük hayvanların nabzı yüksektir ama 2 kg, 0,03 kg'lık fareden büyüktür; 600'ü geçmesi beklenmez."],
  coz='Listede kütle büyüdükçe dinlenme nabzı azalmaktadır. Tavşanın kütlesi (2 kg) fare (0,03 kg) ile kedi (4 kg) arasındadır. O hâlde nabzı da 600 ile 150 arasında olmalıdır. Bu aralığa giren tek tahmin dakikada yaklaşık 200 atımdır.')

t(tip="süreç çıkarımı",kalip="görselli",z="orta",g="P29",
  k="Fen öğretmeni, yenen bir elmadaki besinin bir kas hücresine ulaşıncaya kadar izlediği yolu akış şeması olarak çizdi; bir yapının adını K harfiyle gizledi.\n\n**Akış şemasında K harfi yerine hangi yapı yazılmalıdır?**",
  s=["Kılcal damar","Toplardamar","Akciğer","Mide"],
  cel=[None,"Toplardamar kanı organlardan kalbe taşır; besin hücreye toplardamardan değil kılcal damardan geçer.",
       "Akciğerler oksijen alışverişinin yeridir; besinin hücreye geçtiği yer değildir.",
       "Mide besinin kana geçmesinden önceki bir sindirim organıdır; şemada ince bağırsaktan önce gelir."],
  coz="Sindirilen besin ince bağırsakta kana geçer, kalbe ulaşır ve atardamarlarla vücuda pompalanır. Atardamarlar dokularda kılcal damarlara ayrılır; kılcal damarların ince duvarından besin kas hücresine geçer. Bu nedenle atardamar ile kas hücresi arasındaki K yapısı kılcal damardır.")

t(tip='temsil değiştirme',kalip='grafikli',z='zor',kurgu='KG7',g='P76',
  islev='Öğrenci kanın yol boyunca oksijen değişimini yalnız görselden alır.',
  k='Bir animasyonda, vücutta tam bir tur atan alyuvarın çevresindeki kanın oksijen doygunluğu yol boyunca kaydediliyor. Yolculuk, kalpten vücuda kan götüren atardamarın içindeki K noktasında başlıyor.\n\n**Alyuvar, akciğerlerdeki kılcal damarlardan grafiğin hangi bölümünde geçmektedir?**',
  s=['N-P',
     'K-L',
     'L-M',
     'M-N'],
  cel=[None,
       'Bu bölümde oksijen yüksek ve sabittir; kan atardamarda ilerlemektedir, henüz alışveriş olmamıştır.',
       'Oksijen burada azalır; alyuvar vücut hücrelerinin arasındaki kılcal damarlardan geçmektedir.',
       'Oksijen düşük ve sabittir; kan toplardamarla kalbe dönüp akciğerlere doğru pompalanmaktadır.'],
  coz="K-L'de doygunluk %97'de sabittir (atardamar). L-M'de %72'ye iner: kan vücuttaki kılcal damarlarda hücrelere oksijen bırakmıştır. M-N'de düşük değerde kalır: kan toplardamarla kalbe, oradan akciğerlere gider. N-P'de yeniden %97'ye çıkar; oksijen kana yalnız akciğerlerdeki kılcal damarlarda katılır.")

t(tip='model-benzetme',kalip='görselli',z='zor',g='P31',
  k='Fen kulübü, dolaşım sistemi yapılarını bir şehrin su dağıtım sistemine benzeten bir tablo hazırladı.\n\n**Tablodaki benzetmelerden hangisi gerekçesiyle birlikte bilimsel olarak <u>uygun değildir</u>?**',
  s=['Toplardamar - Su deposu',
     'Kalp - Pompa istasyonu',
     'Atardamar - Merkezden mahallelere giden ana boru',
     'Kılcal damar - Evlere uzanan ince borular'],
  cel=[None,
       'Kalp gerçekten pompa gibi çalışır; kanı basınçla damarlara iter.',
       'Atardamarlar kanı kalpten organlara taşır; ana boru benzetmesi uygundur.',
       'Kılcal damarlarda hücrelerle madde alışverişi olur; evlere uzanan ince boru benzetmesi uygundur.'],
  coz="Bir benzetmenin uygun olması için nesnenin görevi yapının göreviyle örtüşmelidir. Toplardamarlar kanı organlardan kalbe geri taşır; kanı içinde uzun süre bekletip saklamaz. Bu nedenle 'su deposu' benzetmesi ve 'kanı bekletip saklar' gerekçesi yanlıştır; daha uygun benzetme 'kullanılmış suyu merkeze geri getiren dönüş borusu' olabilir.")

t(tip='eşleştirme',kalip='görselli',z='kolay',g='P32',
  k='Çalışma kâğıdının son etkinliğinde Mert, dolaşım sisteminin dört yapısını görevleriyle çizgi çekerek eşleştirdi. Öğretmen her doğru eşleştirme için bir yıldız yapıştıracak.\n\n**Mert kaç yıldız alır?**',
  s=['2',
     '1',
     '3',
     '4'],
  cel=[None,
       'Kalp-pompalama ve kılcal damar-madde alışverişi eşleştirmelerinin ikisi de doğrudur.',
       'Atardamar ve toplardamar eşleştirmeleri birbirinin tersidir; ikisi de yanlıştır.',
       'Atardamar kanı kalpten organlara, toplardamar organlardan kalbe taşır; Mert bunları ters bağlamıştır.'],
  coz="Mert kalbi 'kanı pompalar' ile, kılcal damarı 'hücrelerle madde alışverişi' ile doğru eşleştirmiştir. Atardamarı 'kanı organlardan kalbe taşır' ile, toplardamarı 'kanı kalpten organlara taşır' ile eşleştirmiştir; bu iki eşleştirme yer değiştirmiştir. Bu nedenle doğru eşleştirme sayısı 2'dir.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Fen kulübünde öğrenciler damarlar hakkında bildiklerini paylaşıyor:\nGökay: Atardamarlar her zaman oksijence zengin kan taşır.\nIrmak: Toplardamarlarda kan organlardan kalbe doğru akar.\nPolat: Kılcal damarlar yalnız akciğerlerde bulunur.\nSevgi: Kalp kanı yalnız vücut hücrelerine pompalar, akciğerlere pompalamaz.\n\n**Hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
  s=["Irmak","Gökay","Polat","Sevgi"],
  cel=[None,"Kalpten akciğerlere giden damar da kanı kalpten uzaklaştırır ama oksijence fakir kan taşır.",
       "Kılcal damarlar akciğerlerin yanında bütün doku ve organlarda bulunur.",
       "Kalp vücuttan dönen kanı akciğerlere de pompalar; küçük kan dolaşımı bunu gösterir."],
  coz="Toplardamarlar kanı organlardan kalbe getirir; Irmak'ın görüşü doğrudur. Gökay'ın görüşü yaygın bir yanılgıdır: atardamarın tanımı kanı kalpten uzaklaştırmasıdır, taşıdığı kanın oksijen miktarı değildir; küçük dolaşımda kalpten akciğerlere oksijence fakir kan gider. Kılcal damarlar bütün dokularda bulunur ve kalp kanı hem akciğerlere hem vücuda pompalar.")

t(tip="varsayım",kalip="bağlam",z="zor",
  k="Toplardamarların içindeki kapakçıklar kanın yalnız bir yönde akmasını sağlar. Özellikle bacaklardaki toplardamarlarda kan, yerçekimine karşı yukarıya, kalbe doğru taşınır.\n\n**Bacak toplardamarlarındaki kapakçıklar görevini yapamasaydı hangisi beklenirdi?**",
  s=["Kanın bir kısmı geriye akarak bacaklarda birikir, kalbe dönüş zorlaşırdı.",
     "Kan bacaklara hiç ulaşamaz, bacaklar oksijensiz kalırdı.",
     "Kalpten çıkan kanın basıncı artarak atardamarlar daralırdı.",
     "Kan bacaklarda daha hızlı akarak kalbe daha çabuk dönerdi."],
  cel=[None,"Kan bacaklara atardamarlarla ulaşır; toplardamar kapakçıkları bu yolu etkilemez.",
       "Kapakçıklar toplardamarlardadır; atardamarların çapını belirlemez.",
       "Kapakçıklar geri akışı önler; işlevini yitirince akış hızlanmaz, geri akış olur."],
  coz="Kapakçıklar kanın geriye akmasını önleyen tek yönlü yapılardır. Bacaklarda kan yerçekimine karşı yukarı çıktığı için kapakçıklar çalışmazsa kanın bir kısmı aşağı doğru geri akar ve bacak toplardamarlarında birikir; kalbe dönen kan miktarı azalır. 'Kan bacaklara ulaşamaz' çeldiricisi, kanın bacaklara atardamarlarla gittiğini gözden kaçırır.")

t(tip="varsayım",kalip="bağlam",z="orta",
  k="Kılcal damarların duvarı tek kat hücreden oluşur ve bu damarlar bütün dokularda hücrelerin arasına kadar uzanır.\n\n**Kılcal damarların duvarı atardamarlarınki kadar kalın olsaydı ne olurdu?**",
  s=["Kan ile hücreler arasında madde alışverişi zorlaşırdı.","Kan hücrelere daha hızlı oksijen verirdi.",
     "Kalp kanı pompalamayı bırakırdı.","Kanın akciğerlerde oksijen alması kolaylaşırdı."],
  cel=[None,"Kalın duvar maddelerin geçişini kolaylaştırmaz, zorlaştırır.",
       "Kalbin pompalaması damar duvarının kalınlığına bağlı olarak durmaz.",
       "Akciğerlerdeki gaz alışverişi de kılcal damarlarda olur; kalın duvar bunu da zorlaştırır."],
  coz="Kılcal damarların duvarının tek kat hücre olması, oksijen, besin ve atık maddelerin kan ile hücreler arasında kolayca geçmesini sağlar. Duvar kalın olsaydı maddelerin geçmesi gereken yol uzar ve alışveriş zorlaşırdı. Bu durum hem vücut dokularında hem de akciğerlerdeki gaz alışverişinde sorun oluştururdu.")

t(tip='öncüllü çıkarım',kalip='öncüllü',z='orta',kurgu='KG17',sira=True,dogru='I ve II',
  k="Parmağındaki yara için hastaneye giden Kuzey'e ilaç, öteki kolundaki bir toplardamardan veriliyor. Kuzey, ilacın yaraya nasıl ulaştığını merak ediyor.\nI. İlaç yaraya ulaşmadan önce kalpten geçer.\nII. İlaç yaraya ulaşmadan önce akciğerlerden geçer.\nIII. İlaç, verildiği toplardamarla doğrudan yaraya akar.\n\n**İlacın izlediği yolla ilgili ifadelerden hangileri doğrudur?**",
  s=['Yalnız I',
     'Yalnız III',
     'I ve II',
     'II ve III'],
  cel=['Vücuttan dönen kan kalpten önce akciğerlere gönderilir; II de doğrudur.',
       'Toplardamarda kan organlara değil kalbe doğru akar; ilaç doğrudan yaraya gidemez.',
       None,
       'II doğrudur ama III, toplardamardaki akış yönünü ters sanmaktan kaynaklanır.'],
  coz='Toplardamara verilen ilaç kanla birlikte kalbe gider (I). Kalp, vücuttan dönen bu kanı önce akciğerlere pompalar; kan kalbe döndükten sonra atardamarlarla parmağa gönderilir (II). Toplardamarlar kanı organlardan kalbe taşıdığı için ilaç doğrudan yaraya akamaz (III yanlış). Yaradaki hücrelere kılcal damarlardan geçer.')

t(tip="neden-sonuç",kalip="uzun şıklı",z="zor",
  k="Bir trafik kazasında çok kan kaybeden hastaya ilk yardım ekibi hemen müdahale ediyor; hekimler kan kaybının hızla durdurulması gerektiğini vurguluyor.\n\n**Çok kan kaybının vücut için tehlikeli olmasının temel nedeni hangisidir?**",
  s=["Dokulara taşınan oksijen ve besin azalır; hücreler görevlerini yapamaz hâle gelir.",
     "Kan kaybı yalnız derinin rengini değiştirir; iç organlar bundan etkilenmez.",
     "Kalp kanı pompalamayı tamamen bırakır ve damarlar kendiliğinden kapanır.",
     "Kaybedilen kanın yerine vücut hemen eşit miktarda kan üreterek kaybı anında karşılar."],
  cel=[None,"Kan bütün organlara oksijen ve besin taşır; kayıp iç organları da etkiler.",
       "Kalp kalan kanı pompalamaya devam eder; ama taşınan madde miktarı azalır.",
       "Vücut kaybedilen kanı ancak zamanla yerine koyabilir; anında karşılayamaz."],
  coz="Kan, oksijeni akciğerlerden, besinleri ince bağırsaktan alıp bütün hücrelere taşır. Çok kan kaybedildiğinde dolaşan kan miktarı azalır, hücrelere yeterli oksijen ve besin ulaşamaz ve organlar görevlerini yapamaz hâle gelebilir. Vücut kanı yeniden üretebilir ancak bu zaman alır; bu nedenle büyük kayıplarda kan nakli hayat kurtarır.")

t(tip='karar-tercih',kalip='bağlam',z='kolay',
  k='Sınıfta dolaşım sistemi modeli yapacak olan grup; kalbin, kanı vücuda iten görevini en iyi gösterecek malzemeyi seçmek istiyor.\n\n**Grubun kalbi temsil etmek için seçmesi en uygun malzeme hangisidir?**',
  s=['Sıkıldıkça suyu hortuma iten lastik puar',
     'Suyu içinde saklayan ağzı kapalı şişe',
     'Suyun içinden geçtiği uzun ince pipet',
     'Suyu emip içinde bekleten sünger'],
  cel=[None,
       'Kapalı bir şişe sıvıyı itip dolaştıramaz; yalnız saklar.',
       'Pipet sıvının geçtiği bir yolu, yani damarı temsil etmeye daha uygundur.',
       'Sünger sıvıyı tutar; pompalama görevini temsil etmez.'],
  coz='Kalbin görevi kasılarak kanı damarlara pompalamaktır. Lastik puar sıkıldığında içindeki sıvıyı hortuma iter, bırakıldığında yeniden sıvıyla dolar; bu, kalbin kasılıp gevşemesine benzer. Pipet damara, sünger dokuya daha uygun benzetmelerdir.')

t(tip="deney tasarımı",kalip="bağlam",z="zor",
  k="Ahu, 'Yapılan hareketin süresi arttıkça nabız artar.' hipotezini sınamak istiyor. Bunun için arkadaşlarından üç gruba farklı sürelerle yerinde koşu yaptıracak ve hemen ardından nabızlarını ölçecek.\n\n**Ahu'nun deneyinde bağımlı değişken ve sabit tutması gereken bir değişken hangi seçenekte doğru verilmiştir?**",
  s=["Nabız; koşunun hızı","Koşu süresi; nabız","Nabız; koşu süresi","Koşunun hızı; nabız"],
  cel=[None,"Koşu süresi Ahu'nun değiştirdiği bağımsız değişkendir; ölçülen nabız ise bağımlı değişkendir.",
       "Bağımlı değişken doğru, ancak koşu süresi sabit tutulmaz; deneyde bilinçli olarak değiştirilir.",
       "Koşunun hızı sabit tutulması gereken değişkendir; nabız ise ölçülen değişkendir."],
  coz="Ahu'nun bilinçli olarak değiştirdiği değişken koşu süresidir (bağımsız değişken); koşudan sonra ölçtüğü nabız bağımlı değişkendir. Sonucun yalnız süreden kaynaklandığını söyleyebilmek için koşunun hızı, ölçüm yöntemi ve ölçüm zamanı gibi değişkenler bütün gruplarda aynı tutulmalıdır. 'Nabız; koşu süresi' çeldiricisi bağımlı değişkeni doğru bulup bağımsız değişkeni sabit sanır.")

t(tip='kanıt seçme',kalip='bağlam',z='kolay',kurgu='KG18',
  k='Fen laboratuvarında öğretmen, eğitim için hazırlanmış bir koyun kalbini keserek inceletiyor. Öğrenciler gördüklerini not ederken kalbin kanı damarlara nasıl itebildiğini tartışıyor.\n\n**Kalbin kanı damarlara itebilmesini en iyi açıklayan gözlem hangisidir?**',
  s=['Duvarının kalın kaslardan oluşması',
     'İçinde boşlukların bulunması',
     'Renginin koyu kırmızı olması',
     'Üzerinin ince bir zarla örtülü olması'],
  cel=[None,
       'Boşluklar kanın kalbe dolmasını sağlar; kanı itecek kuvveti tek başına oluşturmaz.',
       'Renk, dokudaki kanla ilgilidir; kalbin nasıl çalıştığını açıklamaz.',
       'Zar kalbi korur; kanı damarlara iten yapı değildir.'],
  coz='Kalp bir pompadır; kanı itebilmesi için kasılması gerekir. Kasılan yapı kastır. Kalın kas duvar kasıldığında içerideki kan sıkışır ve basınçla damarlara itilir. Boşluklar kanın dolduğu yerdir, itme işini ise kas duvar yapar.')

t(tip="görüş değerlendirme",kalip="bağlam",z="zor",
  k="Kolundaki damarların deri altında mavimsi göründüğünü fark eden Umut, 'Demek ki toplardamarlardaki kan mavidir.' diyor. Arkadaşları Umut'a şu cevapları veriyor:\nAslı: Haklısın; kan akciğere gidince maviden kırmızıya döner.\nDoğa: Toplardamar kanı da kırmızıdır; oksijeni daha az olduğu için daha koyu kırmızıdır, mavi görünmesi deri altından bakılmasındandır.\nEren: Toplardamarlarda kan yoktur, yalnız plazma vardır; bu yüzden mavi görünür.\nNaz: Kan yalnız yaralanınca hava ile temas edip kırmızı olur.\n\n**Hangi arkadaşın açıklaması bilimsel olarak doğrudur?**",
  s=["Doğa","Aslı","Eren","Naz"],
  cel=[None,"Kan hiçbir zaman mavi değildir; oksijen oranına göre açık ya da koyu kırmızıdır.",
       "Toplardamarlarda da kan hücreleri ve plazmadan oluşan kanın tamamı bulunur.",
       "Kan damar içinde de kırmızıdır; havayla temas rengini maviden kırmızıya çevirmez."],
  coz="Kandaki kırmızı renk alyuvarlardan kaynaklanır; oksijence zengin kan açık kırmızı, oksijence fakir kan daha koyu kırmızıdır. Damarların deri altında mavimsi görünmesi, ışığın deri ve doku içinden geçerken değişmesinden kaynaklanır; kanın gerçekten mavi olduğunu göstermez. Ders kitaplarında kullanılan mavi renk de yalnız oksijence fakir kanı ayırt etmek içindir.")

t(tip='gerekçeli yorum',kalip='uzun şıklı',z='zor',kurgu='KG15',
  k='İlk yardım eğitiminde iki kanama anlatılıyor. Birinci kanamada açık kırmızı kan, kalp atımlarıyla aynı ritimde fışkırıyor. İkinci kanamada koyu kırmızı kan, fışkırmadan sürekli akıyor.\n\n**Bu kanamalarla ilgili hangi yorum gerekçesiyle birlikte doğrudur?**',
  s=['Birinci kanama atardamardandır; çünkü kalbin her kasılması kanı bu damarda yüksek basınçla iter.',
     'Birinci kanama toplardamardandır; çünkü organlardan dönen kan oksijence zengin ve açık renklidir.',
     'İkinci kanama atardamardandır; çünkü kalpten organlara giden kan oksijence fakir ve koyu renklidir.',
     'İkinci kanama kılcal damardandır; çünkü kan en yüksek basınçla kılcal damarlarda akar.'],
  cel=[None,
       'Organlardan dönen kan oksijenini hücrelere bırakmıştır; açık değil koyu kırmızıdır.',
       'Kalpten organlara giden kan oksijence zengindir; koyu ve fışkırmayan kan toplardamarı düşündürür.',
       'Basınç en çok atardamarlardadır; kılcal damar kanaması ise damla damla sızar.'],
  coz='Atardamarlarda kan, kalbin her kasılmasıyla yüksek basınçta itilir; bu yüzden kanama nabızla aynı ritimde fışkırır. Vücuda giden kan oksijence zengin olduğundan açık kırmızıdır. İkinci kanamadaki koyu renk ve fışkırmadan akış, düşük basınçlı toplardamarı düşündürür.')

t(tip='deney tasarımı',kalip='bağlam',z='zor',kurgu='KG11',
  k="Nil, toplardamarlardaki kapakçıkların kanın geri akmasını önlediğini bir modelle göstermek istiyor. Dik tuttuğu şeffaf hortumlara puarla su itecek, pompalamayı bırakınca su düzeyinin kaç santimetre alçaldığını ölçecek.\n\n**Nil'in bu etkiyi sınayabilmesi için hangi iki düzeneği karşılaştırması gerekir?**",
  s=['Aynı kalınlıkta iki hortum ve eşit su; yalnız birinde kapakçık var',
     'Farklı kalınlıkta iki hortum ve eşit su; yalnız birinde kapakçık var',
     'Aynı kalınlıkta iki hortum ve farklı su; ikisinde de kapakçık var',
     'Aynı kalınlıkta iki hortum ve eşit su; ikisinde de kapakçık yok'],
  cel=[None,
       'Hem kalınlık hem kapakçık değişir; su düzeyindeki farkın hangisinden kaynaklandığı anlaşılamaz.',
       'Değişen, su miktarıdır; bu düzenekler kapakçığın etkisini değil su miktarının etkisini sınar.',
       'İki düzenek birbirinin aynısıdır; kapakçıklı bir hortum olmadan karşılaştırma yapılamaz.'],
  coz='Adil bir deneyde yalnız etkisi merak edilen değişken farklı olur. Burada bağımsız değişken kapakçığın bulunup bulunmamasıdır; hortumun kalınlığı ve su miktarı sabit tutulur. Kapakçıklı hortumda su daha az alçalırsa, kapakçığın geri akışı önlediği düşüncesi desteklenir.')

t(tip='kural çıkarma',kalip='bağlam',z='kolay',kurgu='KG14',
  k='Duygu bir ansiklopedide akciğerlerin, ince bağırsağın ve böbreklerin çok sık bir kılcal damar ağıyla sarılı olduğunu, saç telinde ve tırnağın ucunda ise hiç damar bulunmadığını okuyor.\n\n**Kılcal damar ağının çok sık olduğu organların ortak özelliği hangisidir?**',
  s=['Kan ile aralarında çok miktarda madde geçişi olması',
     'Kanı kasılarak damarlara pompalamaları',
     'Kanın kalbe dönüşünü engellemeleri',
     'Vücudun dış yüzeyinde bulunmaları'],
  cel=[None,
       'Kanı pompalayan organ kalptir; akciğer, ince bağırsak ve böbrek kanı pompalamaz.',
       'Bu organlardan geçen kan toplardamarlarla kalbe döner; dönüş engellenmez.',
       'Üç organ da vücudun içindedir; dış yüzeyde olan saç ve tırnakta damar yoktur.'],
  coz='Akciğerlerde oksijen ve karbondioksit, ince bağırsakta besinler, böbreklerde atık maddeler kan ile organ arasında yer değiştirir. Üçünün ortak yanı kanla çok miktarda madde alışverişi yapmalarıdır. Bu alışveriş kılcal damarların ince duvarından olduğu için ağ sıktır. Saç telinde ve tırnak ucunda böyle bir alışveriş yoktur.')

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",sira=True,dogru="II ve III",
  k="Kanın yapısını araştıran Özge, defterine şu notları aldı:\nI. Kan hücreleri kanın hacminin yarısından fazlasını oluşturur.\nII. Plazma, kan hücrelerini de içinde taşıyan sıvı kısımdır.\nIII. Sindirilmiş besinler ve atık maddeler plazmayla taşınır.\n\n**Özge'nin notlarından hangileri doğrudur?**",
  s=ONC,
  cel=["I yanlıştır; kanın hacminin yaklaşık yarıdan fazlası plazmadır.","I yanlıştır; II ise doğrudur.","I yanlıştır; II doğrudur.",None],
  coz="Kanın yaklaşık %55'i plazma, %45'i kan hücreleridir; bu nedenle I yanlıştır. Plazma, kan hücrelerinin içinde yüzdüğü sıvı kısımdır (II) ve sindirilmiş besinler, atık maddeler, ilaçlar gibi maddeler plazmayla taşınır (III). 'I ve III' çeldiricisi plazma ile kan hücrelerinin oranlarını karıştıran öğrenciyi yakalar.")

t(tip='yeterli bilgi',kalip='bağlam',z='orta',kurgu='KG9',
  k="Selim, bir anatomi atlasında adı silinmiş bir damar görüyor. Atlasta damarların tümü aynı renge boyanmış. Selim bu damarın atardamar olduğundan emin olmak istiyor.\n\n**Selim'in karar vermesi için hangi bilgi tek başına yeterlidir?**",
  s=['Damarın kanı kalpten uzaklaştırdığı',
     'Damardaki kanın oksijence zengin olduğu',
     'Damarın içinde plazma ve alyuvar bulunduğu',
     'Damarın kalbe bağlı olduğu'],
  cel=[None,
       'Akciğerlerden kalbe dönen toplardamarda da oksijence zengin kan vardır; bu bilgi yetmez.',
       'Bütün damarlarda kan bulunur; plazma ve alyuvar damar türünü ayırt ettirmez.',
       'Toplardamarlar da kalbe bağlıdır; önemli olan kanın hangi yöne aktığıdır.'],
  coz='Damarlar taşıdıkları kanın yönüne göre adlandırılır: kanı kalpten uzaklaştıran damar atardamar, kalbe getiren damar toplardamardır. Oksijence zengin kan taşımak yeterli değildir; akciğerlerden kalbe kan getiren toplardamarda da oksijen çoktur.')

t(tip='hipotez sınama',kalip='bağlam',z='zor',
  k="Berkay, 'Vücudun neresinden ölçülürse ölçülsün, aynı anda sayılan nabız aynıdır.' hipotezini sınamak için arkadaşının bileğinden ve boynundan aynı 1 dakikada nabız saydırdı. Bilekte 78, boyunda 78 atım sayıldı.\n\n**Bu sonuç için en uygun değerlendirme hangisidir?**",
  s=['Sonuç hipotezi destekler; iki atım da aynı kalbin kasılmalarından kaynaklanır.',
     'Sonuç hipotezi çürütür; boyun kalbe yakın olduğu için nabız daha yüksek olmalıydı.',
     'Sonuç hipotezi destekler; nabız damarların kendi kasılmasıyla oluştuğu için her yerde aynıdır.',
     'Hipotez sınanamaz; nabız yalnız bilekten ölçülebilir.'],
  cel=[None,
       'Kalbe yakınlık atım sayısını değiştirmez; her kasılma bütün atardamarlarda bir atım oluşturur.',
       'Sonuç doğru değerlendirilmiş ama gerekçe yanlıştır; atımlar kalbin kasılmasından kaynaklanır.',
       'Nabız boyun, şakak, kol içi gibi atardamarın deriye yakın olduğu yerlerden de ölçülebilir.'],
  coz="Nabız, kalbin her kasılmasıyla atardamarlara pompalanan kanın oluşturduğu atımdır. Kalp tek bir pompa olduğundan aynı anda bilekte ve boyunda sayılan atımlar eşit olur; Berkay'ın sonucu (78 ve 78) hipotezi destekler. Atımı damarların kendi kasılmasına bağlayan açıklama ise sonucu doğru yorumlasa da nabzın kaynağını yanlış gösterir.")

t(tip='sıralama-süreç',kalip='uzun şıklı',z='orta',kurgu='KG17',
  k='Bir bilim öyküsünün kahramanı olan alyuvar, bacak kasına oksijen bıraktıktan sonra yeni oksijen alıp aynı kasa geri dönmek istiyor.\n\n**Alyuvarın izleyeceği yol hangi seçenekte doğru verilmiştir?**',
  s=['Toplardamar → kalp → akciğer → kalp → atardamar → bacak kası',
     'Toplardamar → akciğer → kalp → atardamar → bacak kası',
     'Atardamar → kalp → akciğer → kalp → toplardamar → bacak kası',
     'Toplardamar → kalp → atardamar → akciğer → bacak kası'],
  cel=[None,
       'Bacaktan dönen kan akciğerlere doğrudan gitmez; önce kalbe gelir ve oradan pompalanır.',
       'Damarlar ters yazılmıştır; bacaktan kalbe toplardamar, kalpten bacağa atardamar götürür.',
       'Oksijen alan kan akciğerden doğrudan bacağa gitmez; kalbe dönüp yeniden pompalanır.'],
  coz='Oksijenini bırakan alyuvar toplardamarla kalbe döner. Kalp onu akciğerlere pompalar; alyuvar oksijen alıp yeniden kalbe gelir (küçük kan dolaşımı). Kalp bu kez kanı atardamarla vücuda, bacak kasına gönderir (büyük kan dolaşımı). Yolculukta kalpten iki kez geçilir.')

# ---------------------------------------------------------------- OYSS görselleri
CIZ.update({
 
 "P34":tablo(["Öğrenci","Dinlenirken nabız","1 dakika ip atladıktan hemen sonra","3 dakika dinlendikten sonra"],
    [["Aras","76","128","88"],["Beril","82","140","92"],["Cenk","70","118","78"]]),
 "P36":kan_tup(("X","Y"),(55,45),yuzde=False),
 "P37":akis(["Vücuttan\ngelen kan","Kalp","K","Kalp","Vücut\nhücreleri"],"#e8eaf6"),
 "P39":tablo(["Örnek","Alındığı yer","Oksijen","Karbondioksit"],
    [["1","Kalpten akciğerlere giden damar","Az","Çok"],["2","Akciğerlerden kalbe dönen damar","Çok","Az"],
     ["3","Bacak kasından kalbe dönen damar","Az","Çok"]]),
 "P40":kartlar([("Alyuvar","Akciğerlerden oksijen alıp vücut hücrelerine taşırım."),("Akyuvar","Yaralanan damarı tıkayarak kanamayı durdururum."),
                ("Kan pulcuğu","Pıhtı oluşumunda görev alırım."),("Plazma","Kan hücrelerini, besinleri ve atıkları taşırım.")],gen=(6.4,2.8)),
 "P41":tablo(["Öğrenci","15 s'de sayılan atım","Dakikadaki nabız"],
    [["Ali","18","72"],["Bade","21","84"],["Ceyda","9","36"],["Deniz","20","80"],["Ece","19","76"]]),
 "P42":venn(["a","e"],["b"],["c","d"],"Küçük kan dolaşımı","Büyük kan dolaşımı",gen=(5.6,3.4)),
})
GEM.update({
 "P35":("Single scene on a classroom desk: a student-built circulation model, front view, no people. In the centre a red rubber hand-pump bulb. A thick transparent tube leaves the bulb going UP to a pair of pink sponge pieces shaped like lungs, passes through them as thin tubes, and comes back down into the bulb. A second thick transparent tube leaves the bulb going DOWN to a large yellow sponge block representing the body, passes through it as many thin tubes, and comes back up into the bulb. Liquid in all tubes is the SAME pale red colour everywhere (no colour change). Small dark arrows printed on the tubes show the flow direction. "+_ISARET+" Place a star at the bulb, a triangle at the pink lung sponges, a circle at the yellow body sponge, and a square at the thin tubes inside the yellow sponge. No text, letters or numbers.",[]),
 
 "P43":("Two equal panels side by side in a classroom. Panel 1: a homemade stethoscope made of two small plastic kitchen funnels joined by a long transparent plastic tube lies on a desk next to scissors and tape. Panel 2: one student holds the wide end of one funnel against the left side of a seated classmate's chest (over clothing) while pressing the other funnel to her own ear; a third student stands beside them looking at a wall clock with only a second hand and tick marks (no numerals) and holding a notebook. No text, letters or numbers; leave an empty band under the panels.",["1","2"]),
})

O=[]
def o(**k): O.append(k)

o(tip='model-gerçek eşleme',z='kolay',kurgu='KG12',
  k='Bazı kalp ameliyatlarında kalp kısa bir süre durdurulur. Bu sırada vücuttan dönen kan bir makineye alınır. Makine kana oksijen verir, kandaki karbondioksidi uzaklaştırır ve kanı yeniden vücuda iter. Ameliyat bitince makine ayrılır.',
  p=[('Makinenin görevini üstlendiği iki organı, yaptıkları işle eşleştirerek yazınız.',
      'Kalp: makine kanı vücuda iter. Akciğerler: makine kana oksijen verip karbondioksidi uzaklaştırır.',
      4,
      'Her doğru organ 1, organa uygun iş 1 puandır; yalnız iki organın adını yazan cevap 2 puan alır.'),
     ('Makineye giren kan ile makineden çıkan kanı oksijen ve karbondioksit bakımından karşılaştırınız.',
      'Giren kan vücuttan döndüğü için oksijence fakir, karbondioksitçe zengindir. Çıkan kan oksijence zengin, karbondioksitçe fakirdir.',
      3,
      'Yalnız oksijeni ya da yalnız karbondioksidi doğru karşılaştıran cevap 2 puan; kanın yalnız birinin durumunu yazan cevap 1 puan alır.'),
     ('Makineden çıkan kanın vücuda atardamardan mı, toplardamardan mı verilmesi gerektiğini damarın görevini kullanarak açıklayınız.',
      'Atardamardan verilmelidir; atardamarlar kanı kalpten organlara götürür ve kalın, esnek duvarlarıyla yüksek basınca dayanır. Toplardamar kanı organlardan kalbe getirir.',
      3,
      'Atardamarı seçip kanın akış yönünü ya da duvar yapısını belirtmeyen cevap 1 puan alır.')])

o(tip='veri yorumlama',z='orta',g='P34',
  k='Beden eğitimi dersinde üç öğrencinin nabzı önce dinlenirken, sonra 1 dakika ip atladıktan hemen sonra ve en son 3 dakika dinlendikten sonra ölçüldü.',
  p=[('Her öğrencinin ip atladıktan sonraki nabız artışını hesaplayarak en fazla artışın kimde olduğunu yazınız.',
      "Aras: 128 - 76 = 52; Beril: 140 - 82 = 58; Cenk: 118 - 70 = 48. En fazla artış Beril'dedir.",
      3,
      'Üç farkı doğru hesaplayıp sonucu yazmayan öğrenciye 2 puan; yalnız en yüksek değeri (140) okuyup artışı hesaplamadan Beril diyen öğrenciye 1 puan verilir.'),
     ('İp atladıktan sonra nabzın artmasının nedenini, dolaşım sisteminin göreviyle ilişkilendirerek açıklayınız.',
      'Çalışan kasların oksijen ve besin ihtiyacı artar, daha çok karbondioksit üretilir. Kalp daha hızlı atarak kaslara birim zamanda daha çok kan pompalar.',
      4,
      "Yalnız 'kaslar çalıştığı için' yazıp oksijen ihtiyacı ve kalbin pompalama hızı ilişkisini kurmayan öğrenciye 2 puan verilir."),
     ('Nabızların 3 dakika dinlendikten sonra başlangıç değerlerine dönüp dönmediğini tablodaki değerlerle açıklayınız.',
      'Üç öğrencinin de nabzı düşmüştür ama henüz dinlenme değerine dönmemiştir (Aras 88/76, Beril 92/82, Cenk 78/70); nabzın eski hâline dönmesi zaman alır.',
      3,
      'Nabzın düştüğünü yazıp dinlenme değerine dönmediğini belirtmeyen öğrenciye 2 puan verilir.')])

o(tip='model tasarımı',z='zor',
  k='Fen kulübü; lastik puar, farklı kalınlıklarda şeffaf hortumlar, iki sünger, kırmızı ve mavi gıda boyası, su ve bant kullanarak küçük ve büyük kan dolaşımını gösteren bir model yapacak.',
  p=[('Kulübün modelinde kalbi, akciğerleri ve vücut dokularını hangi malzemelerle temsil edeceğini gerekçesiyle yazınız.',
      'Kalp: puar; sıkılınca sıvıyı hortumlara iterek pompalar. Akciğerler: bir sünger; içinden geçen ince hortumlar gaz alışverişini temsil eder. Vücut dokuları: diğer sünger; içindeki ince hortumlar kılcal damarları temsil eder.',
      4,
      'Üç eşleştirmeyi yapıp gerekçe yazmayan öğrenciye 2 puan; iki eşleştirmeyi gerekçesiyle yazana 3 puan verilir.'),
     ('Atardamar, toplardamar ve kılcal damarları hortumlarla nasıl ayırt edeceğinizi yazınız.',
      'Atardamar: puardan çıkan kalın duvarlı hortum. Toplardamar: puara geri dönen daha ince duvarlı, geniş hortum. Kılcal damarlar: süngerlerin içinden geçen en ince hortumlar.',
      3,
      'İki damar türünü doğru ayırt eden öğrenciye 2 puan verilir.'),
     ('Modelde kanın oksijen oranındaki değişimi nasıl göstereceğinizi, değişimin hangi dolaşımda ve nerede olduğunu belirterek açıklayınız.',
      'Akciğer süngerinden çıkan hortumlarda kırmızı, vücut süngerinden çıkan hortumlarda mavi (koyu) boyalı su kullanılabilir. Küçük dolaşımda kan akciğerlerde oksijen alır; büyük dolaşımda vücut dokularında oksijen bırakır.',
      3,
      'Renk kullanımını önerip değişimin yerini belirtmeyen öğrenciye 1 puan verilir.')])

o(tip='model değerlendirme',z='orta',g='P35',
  k='Bir öğrenci grubunun hazırladığı dolaşım modeli sınıfta sergileniyor. Modelde puar sıkıldığında sıvı oklar yönünde dolaşıyor.',
  p=[('Modeldeki işaretli parçaların dolaşım sisteminde neyi temsil ettiğini yazınız.',
      'Yıldız: kalp. Üçgen: akciğerler. Daire: vücut dokuları (vücut hücreleri). Kare: kılcal damarlar.',
      4,
      'Her doğru eşleştirme 1 puandır.'),
     ('Bütün hortumlardaki sıvının aynı renkte olmasının, gerçek dolaşımdaki hangi değişimi göstermeyi engellediğini açıklayınız.',
      'Kanın oksijen oranındaki değişimi gösteremez: akciğerlerden dönen kan oksijence zengin, vücuttan dönen kan oksijence fakirdir.',
      3,
      "Yalnız 'renkler farklı olmalı' deyip neden farklı olması gerektiğini açıklamayan öğrenciye 1 puan verilir."),
     ('Modeli gerçeğe daha yakın hâle getirmek için bir öneri yazınız.',
      'Akciğer süngerinden çıkan hortumlara açık kırmızı, vücut süngerinden çıkan hortumlara koyu kırmızı ya da mavi boya eklemek; toplardamar hortumlarına tek yönlü vana (kapakçık) koymak.',
      3,
      'Uygun öneriyi gerekçesiz yazan öğrenciye 2 puan verilir.')])

o(tip='yapı-görev ilişkisi',z='kolay',g='P36',
  k='Laboratuvarda döndürülen bir kan örneği tüpte iki katmana ayrılmıştır.',
  p=[('X ve Y katmanlarının adlarını yazınız.',
      'X: plazma (kanın sıvı kısmı). Y: kan hücreleri.',
      2,
      'Her doğru ad 1 puandır.'),
     ('Y katmanında bulunan üç kan hücresi türünü ve görevlerini yazınız.',
      'Alyuvar: oksijen taşır. Akyuvar: vücuda giren mikroplarla savaşır. Kan pulcuğu: kanın pıhtılaşmasını sağlar.',
      6,
      'Her doğru hücre-görev eşleştirmesi 2 puandır; yalnız hücre adı yazana 1 puan verilir.'),
     ('X katmanının vücutta taşıdığı iki maddeyi yazınız.',
      'Sindirilmiş besinler, su, atık maddeler (üre gibi), karbondioksitin bir kısmı, ilaçlar.',
      2,
      'Her doğru örnek 1 puandır.')])

o(tip='bilim tarihi',z='orta',g='P37',
  k="İbnü'n Nefis'in 13. yüzyılda tanımladığı kan yolu, bir müze panosunda akış şemasıyla gösterilmiştir; şemada bir organın adı K harfiyle gizlenmiştir.",
  p=[("K ile gösterilen organın adını ve şemanın 'Vücuttan gelen kan'dan ikinci 'Kalp' kutusuna kadar olan kısmının hangi dolaşımı gösterdiğini yazınız.",
      'K: akciğerler. Bu kısım küçük kan dolaşımını (kalp → akciğerler → kalp) gösterir.',
      3,
      'Organı doğru yazıp dolaşımın adını yazmayan öğrenciye 2 puan verilir.'),
     ('K organında kanda olan değişimi ve bu değişimin vücut için önemini açıklayınız.',
      'Kan karbondioksit bırakır, oksijen alır; kanın oksijen oranı artar. Böylece kalbe dönen oksijence zengin kan büyük dolaşımla vücut hücrelerine oksijen taşıyabilir.',
      4,
      'Değişimi doğru yazıp önemini açıklamayan öğrenciye 2 puan verilir.'),
     ("İbnü'n Nefis'in bu çalışmasının bilim tarihi açısından önemini bir cümleyle yazınız.",
      "Küçük kan dolaşımını ilk kez tanımlayıp anatomik çizimini yapmıştır; bu bilgi Avrupa'daki benzer çalışmalardan yüzyıllar öncedir.",
      3,
      "Yalnız 'küçük dolaşımı buldu' yazıp ilk olduğunu ya da çizimini belirtmeyen öğrenciye 2 puan verilir.")])

o(tip='gözlem yorumlama',z='orta',kurgu='KG3',g='P78',
  islev='Öğrenci damarların genişliğini ve kan hücrelerinin dizilişini yalnız görselden alır.',
  k='Fen dersinde küçük bir balığın saydam kuyruk yüzgeci, balığa zarar verilmeden mikroskopta birkaç dakika inceleniyor. Öğrenciler damarların içinde ilerleyen kan hücrelerini görüyor; oklar kanın akış yönünü gösteriyor.',
  p=[('Daire ile gösterilen damarın türünü, görselden bir kanıt vererek yazınız.',
      'Kılcal damardır; o kadar incedir ki kan hücreleri tek sıra hâlinde geçer (ya da geniş iki damarı birbirine bağlayan ince ağın parçasıdır).',
      3,
      "Yalnız 'kılcal damar' yazıp kanıt göstermeyen cevap 1 puan alır."),
     ('Kan hücrelerinin bu damardan tek sıra hâlinde geçmesinin yüzgeç hücrelerine nasıl yarar sağladığını açıklayınız.',
      'Kan hücreleri damar duvarına çok yakın ve yavaş geçer; oksijen ve besin ince duvardan yüzgeç hücrelerine, karbondioksit ve atıklar kana kolayca geçer.',
      4,
      "Yalnız 'madde alışverişi olur' yazıp ince duvar, yakınlık ya da yavaş geçişle ilişki kurmayan cevap 2 puan alır."),
     ('Yıldız ve üçgenle gösterilen damarlardaki kanı oksijen miktarı bakımından karşılaştırınız.',
      'Yıldızla gösterilen damardaki kan daha çok oksijen içerir; kan ince damarlardan geçerken hücrelere oksijen bıraktığı için üçgenle gösterilen damarda oksijen azalmıştır.',
      3,
      'Doğru damarı seçip nedenini (hücrelere oksijen bırakılması) yazmayan cevap 1 puan alır.')])

o(tip='deney tasarımı',z='zor',
  k="Asya, 'Vücut pozisyonu dinlenme nabzını etkiler mi?' sorusunu araştırmak istiyor. Sınıfında 20 gönüllü arkadaşı ve saniye ibreli bir saat var.",
  p=[("Asya'nın araştırması için bir hipotez yazınız ve bağımsız, bağımlı değişkenleri belirtiniz.",
      "Örnek hipotez: 'Ayakta dururken ölçülen dinlenme nabzı, uzanırken ölçülenden yüksektir.' Bağımsız değişken: vücut pozisyonu (uzanma, oturma, ayakta durma). Bağımlı değişken: nabız (atım/dakika).",
      4,
      'Hipotezi uygun yazıp değişkenlerden birini yanlış belirten öğrenciye 2 puan; yalnız değişkenleri doğru belirtene 2 puan verilir.'),
     ('Deneyin adımlarını, sabit tutulacak iki değişkeni de belirterek yazınız.',
      'Her öğrenci önce 3 dakika uzanır, sonra nabzı bilekten 1 dakika sayılır; ardından oturup 3 dakika bekler ve ölçüm tekrarlanır; sonra ayakta 3 dakika bekleyip ölçülür. Sabit tutulacaklar: ölçüm süresi (1 dakika), her pozisyonda bekleme süresi, ölçüm yeri (bilek), ölçümden önce egzersiz yapılmaması.',
      4,
      'Adımları yazıp sabit değişken belirtmeyen öğrenciye 2 puan; bir sabit değişken belirtene 3 puan verilir.'),
     ("Asya'nın sonuçlarını daha güvenilir kılmak için yapması gereken iki şeyi yazınız.",
      'Ölçümleri her pozisyon için birkaç kez tekrarlayıp ortalama almalı ve 20 öğrencinin tamamının verilerini bir tabloya kaydedip karşılaştırmalıdır.',
      2,
      "Her uygun öneri 1 puandır; yalnız 'tekrar etmeli' yazan cevap 1 puan alır.")])

o(tip="veri yorumlama",z="zor",g="P39",
  k="Bir laboratuvarda, aynı kişinin üç farklı damarından alınan kan örneklerinde oksijen ve karbondioksit miktarları karşılaştırıldı.",
  p=[("1. örneğin alındığı damarda oksijen azdır. Bu damar kanı kalpten uzaklaştırdığı hâlde oksijenin neden az olduğunu açıklayınız.",
      "Bu damardaki kan vücuttan kalbe dönmüş ve vücut hücrelerine oksijenini bırakmış kandır; kalp bu kanı oksijen alması için akciğerlere pompalar.",4,
      "Kanın vücuttan döndüğünü yazıp akciğerlere oksijen almaya gittiğini belirtmeyen öğrenciye 2 puan verilir."),
     ("1. ve 2. örnekler arasındaki farkın nerede ve nasıl oluştuğunu yazınız.",
      "Akciğerlerde (akciğerlerdeki kılcal damarlarda) oluşur; kan karbondioksit bırakıp oksijen alır.",3,
      "Yeri doğru yazıp değişimi ters yazan öğrenciye 1 puan verilir."),
     ("3. örnekteki değerleri bacak kasının etkinliğiyle ilişkilendiriniz.",
      "Kas hücreleri kandan oksijen alıp karbondioksit bıraktığı için kastan dönen kanda oksijen az, karbondioksit çoktur; kas çalıştıkça bu fark artar.",3,
      "Değerleri açıklayıp kasın oksijen kullanımına değinmeyen öğrenciye 1 puan verilir.")])

o(tip="hata bulma",z="orta",g="P40",
  k="Rol oyunu için hazırlanan dört görev kartından birinde bilimsel bir hata vardır.",
  p=[("Hatalı kartı belirleyiniz ve hatayı açıklayınız.",
      "Akyuvar kartı hatalıdır. Yaralanan damarı tıkayıp kanamayı durdurmak (pıhtılaşma) kan pulcuklarının görevidir; akyuvarlar vücuda giren mikroplarla savaşır.",4,
      "Hatalı kartı bulup doğru görevi yazmayan öğrenciye 2 puan verilir."),
     ("Hatalı kartı düzeltilmiş hâliyle yeniden yazınız.",
      "'Vücuda giren mikroplarla savaşarak vücudu korurum.'",3,
      "Görevi doğru ama eksik ifade eden ('savaşırım') öğrenciye 2 puan verilir."),
     ("Rol oyununda kalbi canlandıran öğrenci için bir görev kartı yazınız.",
      "Örnek: 'Kasılıp gevşeyerek kanı hem akciğerlere hem vücuda pompalarım; vücuttan ve akciğerlerden dönen kanı alırım.'",3,
      "Yalnız 'kanı pompalarım' yazıp iki dolaşıma değinmeyen öğrenciye 2 puan verilir.")])

o(tip='veri yorumlama',z='kolay',g='P41',
  k='Beş öğrenci, bilekten 15 saniye boyunca nabızlarını saydı ve dakikadaki nabzı hesaplayıp tabloya yazdı.',
  p=[('15 saniyede sayılan atımdan dakikadaki nabzın nasıl hesaplandığını tablodan bir örnekle gösteriniz.',
      '15 saniyedeki atım sayısı 4 ile çarpılır; örneğin Ali: 18 × 4 = 72 atım/dakika.',
      3,
      'Kuralı yazıp örnek vermeyen öğrenciye 2 puan verilir.'),
     ('Diğerlerinden çok farklı olan ölçümü belirleyerek bunun olası iki nedenini yazınız.',
      "Ceyda'nın değeri (36). Olası nedenler: nabzı başparmakla ölçmüş ya da atımları kaçırmış olabilir; parmağını yanlış yere koymuş ya da çok sert bastırmış olabilir; 15 yerine daha kısa süre saymış olabilir.",
      4,
      'Farklı değeri bulup tek neden yazan öğrenciye 2 puan; yalnız değeri bulana 1 puan verilir.'),
     ("Ceyda'nın ölçümünü daha güvenilir hâle getirecek iki öneri yazınız.",
      'İşaret ve orta parmakla bileğin başparmak tarafından hafifçe bastırarak ölçüm yapmalı, ölçümü birkaç kez tekrarlayıp ortalamasını almalıdır.',
      3,
      'Tek uygun öneri yazan öğrenciye 2 puan verilir.')])

o(tip="sınıflandırma",z="orta",g="P42",
  k="Çalışma kâğıdında Kerem'den aşağıdaki bilgileri küçük ve büyük kan dolaşımını karşılaştıran Venn şemasına harfleriyle yerleştirmesi istendi; Kerem'in yerleştirmesi şemada görülmektedir.\na) Kan akciğerlerde oksijen alır.\nb) Kan kalpten pompalanır.\nc) Kan vücut hücrelerine besin bırakır.\nd) Kan kalbe geri döner.\ne) Kanın oksijen oranı azalır.",
  p=[("Kerem'in yanlış yerleştirdiği bilgileri harfleriyle yazınız ve her birinin doğru yerini belirtiniz.",
      "e yanlış yerdedir; yalnız büyük kan dolaşımına yazılmalıdır (küçük dolaşımda oksijen oranı artar). d yanlış yerdedir; ortak bölüme yazılmalıdır (iki dolaşımda da kan kalbe döner).",4,
      "İki yanlışı bulup doğru yerlerini yazmayan öğrenciye 2 puan; bir yanlışı doğru yeriyle yazana 2 puan verilir."),
     ("Küçük kan dolaşımının vücut için temel amacını bir cümleyle yazınız.",
      "Vücuttan dönen kanın akciğerlerde karbondioksit bırakıp oksijen almasını sağlamaktır.",2,"Yalnız 'kan akciğere gider' yazan öğrenciye 1 puan verilir."),
     ("İki dolaşım arasındaki ilişkiyi açıklayınız.",
      "İki dolaşım kalpte birleşir ve birbirini tamamlar: küçük dolaşımda oksijen alan kan kalbe döner ve büyük dolaşımla vücuda pompalanır; vücuttan dönen kan da yeniden küçük dolaşıma gönderilir.",4,
      "Kalpte birleştiklerini yazıp birbirini nasıl tamamladığını açıklamayan öğrenciye 2 puan verilir.")])

o(tip='model-gözlem',z='orta',g='P43',
  k='Fen dersinde öğrenciler iki huni ve bir hortumla basit bir stetoskop yaptı ve bir arkadaşlarının kalp sesini dinledi.',
  p=[('Öğrencilerin yaptığı aracın kalp sesini duymayı nasıl kolaylaştırdığını açıklayınız.',
      'Göğse konan geniş huni kalbin çalışırken oluşturduğu sesi toplar; ses hortumdan geçerek kulaktaki huniye ulaşır ve daha kolay duyulur.',
      3,
      "Yalnız 'sesi büyütür' yazan öğrenciye 1 puan verilir."),
     ('Arkadaşları 1 dakika ip atladıktan sonra kalp seslerinde bekledikleri değişimi nedeniyle açıklayınız.',
      'Kalp sesleri daha sık (hızlı) duyulur. Kaslar daha çok oksijen ve besin istediği için kalp daha hızlı atarak daha çok kan pompalar.',
      4,
      'Değişimi doğru yazıp nedenini açıklamayan öğrenciye 2 puan verilir.'),
     ('Aynı sürede sayılan kalp sesi ile bilekten sayılan nabzın nasıl bir ilişki göstereceğini nedeniyle açıklayınız.',
      'İki sayı eşit (ya da çok yakın) olur; çünkü bilekte hissedilen her atım, kalbin bir kasılmasıyla atardamarlara itilen kanın oluşturduğu atımdır.',
      3,
      'Sayıların eşit olacağını yazıp nedenini açıklamayan cevap 1 puan alır.')])

o(tip='örnek olay',z='orta',
  k="Okul gezisinde dizini taşa sürten Tuna'nın yarasından bir süre kan aktı, birkaç dakika sonra kanama durdu. Ertesi gün yaranın üzerinde kabuk oluştuğu, çevresinin hafif kızarıp ısındığı görüldü.",
  p=[('Kanamanın durmasını sağlayan kan bileşenini ve görevini yazınız.',
      'Kan pulcukları; damar zarar gördüğünde pıhtılaşmayı başlatarak yaranın kapanmasını ve kan kaybının durmasını sağlar.',
      3,
      'Bileşeni doğru yazıp görevini açıklamayan öğrenciye 1 puan verilir.'),
     ('Yaradan girebilecek mikroplara karşı görev alan kan hücresini ve görevini yazınız.',
      'Akyuvarlar; vücuda giren mikroplarla savaşır.',
      2,
      'Hücreyi doğru yazıp görevini yazmayan öğrenciye 1 puan verilir.'),
     ('Yaranın iyileşmesi için gereken oksijen ve besinin yaraya nasıl ulaştığını, dolaşım sisteminin yapılarını kullanarak açıklayınız.',
      'Kalp, oksijen ve besince zengin kanı atardamarlarla vücuda pompalar; atardamarlar yara bölgesinde kılcal damarlara ayrılır; oksijen ve besin kılcal damarların ince duvarından hücrelere geçer. Oksijeni alyuvarlar, besinleri plazma taşır.',
      5,
      "Kalp-atardamar-kılcal damar yolunu yazıp taşıyıcı bileşenleri belirtmeyen öğrenciye 3 puan; yalnız 'kan taşır' diyen öğrenciye 1 puan verilir.")])

o(tip='etkinlik tasarımı',z='zor',
  k='Fen öğretmeni, dolaşım sistemi konusunu okul bahçesinde rol oyunu ile canlandırmak istiyor ve öğrencilerden oyunun planını hazırlamalarını bekliyor.',
  p=[('Rol oyununda yer alacak dört rolü ve her rolün oyundaki hareketini yazınız.',
      "Örnek: Kalp: ortada durup gelen öğrencileri ritimli itişlerle akciğer ve vücut alanlarına gönderir. Alyuvar: akciğer alanından kırmızı top (oksijen) alıp vücut alanına taşır. Akyuvar: alana giren 'mikrop' rolündeki öğrenciyi yakalar. Kan pulcuğu: ipte açılan boşluğu el ele tutuşarak kapatır.",
      4,
      'Her doğru rol ve hareket 1 puandır.'),
     ('Oyun alanını kurarken damarları ve iki dolaşımı nasıl göstereceğinizi açıklayınız.',
      'İple ya da tebeşirle iki halka çizilir; biri kalp ile akciğer alanı arasında (küçük dolaşım), diğeri kalp ile vücut alanı arasında (büyük dolaşım). Kalpten çıkan yollar atardamarı, kalbe dönen yollar toplardamarı, alanların içindeki dar yollar kılcal damarları temsil eder.',
      3,
      'İki dolaşımı ayrı gösterip damar türlerini belirtmeyen öğrenciye 2 puan verilir.'),
     ('Oyunda kanın oksijen bakımından değişimini nasıl canlandıracağınızı iki dolaşımı da kullanarak açıklayınız.',
      'Alyuvarlar akciğer alanında kırmızı topları alıp mavi topları bırakır; vücut alanında kırmızı topları bırakıp mavi topları alır. Böylece küçük dolaşımda oksijenin arttığı, büyük dolaşımda azaldığı gösterilir.',
      3,
      'Değişimi canlandırıp hangi dolaşımda olduğunu belirtmeyen öğrenciye 2 puan verilir.')])
