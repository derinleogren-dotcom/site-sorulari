KOD="FB.7.3.4"; AD="Kan bağışının toplumsal dayanışma açısından önemini tartışabilme"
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

SR={"Beyaz":"#ffffff","Kırmızı":"#e53935","Siyah":"#212121","Sarı":"#fdd835","Yeşil":"#43a047","Mavi":"#1e88e5"}
def sapka_konus(liste,gen=(6.0,4.6)):
    """Altı şapka: [(renk adı, söz)] 3x2 ızgara"""
    def f(ax):
        ax.set_xlim(0,9); ax.set_ylim(0,7.2); ax.axis("off")
        for i,(r,t) in enumerate(liste):
            c,rw=i%3,i//3; x=1.5+c*3.0; y=6.5-rw*3.5; col=SR[r]
            ax.add_patch(mp.Ellipse((x,y-.35),1.3,.32,fc=col,ec="#333",lw=1.2))
            ax.add_patch(mp.FancyBboxPatch((x-.38,y-.35),.76,.55,boxstyle="round,pad=0,rounding_size=.15",fc=col,ec="#333",lw=1.2))
            ax.text(x,y-.75,r+" şapka",ha="center",va="center",fontsize=9,weight="bold")
            ax.text(x,y-1.9,textwrap.fill(t,22),ha="center",va="center",fontsize=8.8,
                    bbox=dict(boxstyle="round,pad=.35",fc="#fafafa",ec="#90a4ae"))
    return (f,gen)
def bilesen():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,6); ax.axis("off")
        _kutu(ax,1.3,3,"1 ünite kan\n(yaklaşık 450 mL)",fc="#ffcdd2",ec="#b71c1c",fs=9.5)
        for y,(b,h,c) in zip((5,3,1),(("Alyuvar","Ameliyat geçiren hasta","#ef9a9a"),("Plazma","Yanık tedavisi gören hasta","#fff59d"),("Kan pulcuğu","Kanser tedavisi gören hasta","#ffe0b2"))):
            _ok(ax,(2.7,3),(4.0,y)); _kutu(ax,5.0,y,b,fc=c,ec="#555",fs=9.5); _ok(ax,(6.0,y),(7.0,y)); _kutu(ax,8.4,y,h,w=14,fc="#e3f2fd",fs=9)
        ax.text(4.8,5.8,"Bileşenlere ayırma",ha="center",fontsize=9,style="italic")
    return (f,(6.0,3.4))

def uygunluk(sorular,gen=(6.2,4.4)):
    """Dikey uygunluk akışı: her soruda Hayır -> sağda kırmızı kutu, Evet -> aşağı"""
    def f(ax):
        n=len(sorular); ax.set_xlim(0,10); ax.set_ylim(-1.9,n*1.5+.9); ax.axis("off")
        _kutu(ax,3.4,n*1.5+.4,"Bağış için başvuru",fc="#e3f2fd")
        for i,q in enumerate(sorular):
            y=n*1.5-1.0-i*1.5
            _ok(ax,(3.4,y+1.15),(3.4,y+.45),"Evet" if i else None,dy=0)
            _kutu(ax,3.4,y,q,w=30,fc="#fff9c4",ec="#f9a825",stil="round4,pad=.4")
            _ok(ax,(5.9,y),(7.0,y),"Hayır",dy=.18); _kutu(ax,8.4,y,"Bugün bağış\nyapamaz",fc="#ffebee",ec="#c62828")
        _ok(ax,(3.4,.15),(3.4,-1.15),"Evet",dy=0); _kutu(ax,3.4,-1.5,"Bağış yapabilir",fc="#e8f5e9",ec="#2e7d32")
    return (f,gen)

_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed beside the object with a thin dark-grey leader line whose end touches it; use each symbol only once."

CIZ={
 "P01":akis(["Kayıt ve\nbilgi formu","K","Kan alma\n(yaklaşık\n10 dakika)","Dinlenme\nve ikram"],"#fce4ec"),
 
 "P03":bilesen(),
 "P04":tablo(["Kan bileşeni","Saklama koşulu","En uzun saklama süresi"],
    [["Alyuvar","Buzdolabında (2-6 °C)","42 gün"],["Kan pulcuğu","Oda sıcaklığında, sürekli çalkalanarak","5 gün"],["Plazma","Dondurularak","Bir yıldan fazla"]]),
 "P05":tablo(["Gönüllü","Cinsiyet","Yaş","Kütle (kg)","Son bağış"],
    [["Ayten","Kadın","24","58","2 ay önce"],["Burak","Erkek","17","70","Hiç yapmadı"],["Cemil","Erkek","35","82","4 ay önce"],["Dilek","Kadın","40","47","Hiç yapmadı"]]),
 "P07":sapka_konus([("Beyaz","Bir ünite kan yaklaşık 450 mL'dir."),("Kırmızı","Kan bekleyen bir çocuğu düşününce içim burkuluyor."),
                    ("Siyah","Bağış yapmak çok güzel bir duygu, herkese öneririm."),("Sarı","Bağış, toplumda dayanışmayı güçlendirir."),
                    ("Yeşil","Okulumuzda velilerle bir bağış günü düzenleyebiliriz."),("Mavi","Söylenenleri özetleyip bir karara varalım.")]),
 
 "P09":cubuk(["İğneden\nkorkuyorum","Hastalık\nbulaşır\nsanıyorum","Nereye\nbaşvuracağımı\nbilmiyorum","Zamanım\nyok","Sağlığım\nuygun değil"],[60,45,50,30,15],"Kişi sayısı",renk="#ef5350",ylim=(0,72)),
 "P11":agac(["     ?     ",
 "Bağış yapan kişiye her seferinde yeni steril iğne kullanılır.",
 "Kan bağışı zorunlu bir görevdir.",
 "Bir ünite kan yalnız tek bir hastaya verilebilir.",
 "Kan bağışı yalnız afetlerde gereklidir.",
 "Organ bağışı toplumsal dayanışmanın bir örneğidir.",
 "Bağıştan önce sağlık kontrolü yapılmaz."]),
 "P12":cift_cubuk(["18-24","25-34","35-44","45-54","55-65"],[40,30,20,12,6],[10,25,30,22,13],"İlk kez bağış yapan","Düzenli bağış yapan","Bağışçı sayısı (yüz kişi, temsilî)",renk=("#ffb74d","#e53935")),
 
 
 
 
 "P20":cizgi([1,2,3,4,5,6,7],[[120,110,95,80,70,90,130],[100]*7],["Alyuvar stoku (ünite)","Günlük ihtiyaç (ünite)"],"Gün","Ünite",stil=("-o","--"),ylim=(0,150)),
 "P22":tablo(["Bağış","Tarih"],[["1. bağış","10 Ocak 2026"],["2. bağış","15 Mart 2026"],["3. bağış","20 Haziran 2026"],["4. bağış","1 Ekim 2026"]]),
 "P24":(lambda: (lambda ax: (ax.pie([35,25,20,10,10],labels=["Ameliyatlar\n%35","Kanser\ntedavisi\n%25","Kaza ve\nyaralanmalar\n%20","Doğum\n%10","Diğer\n%10"],
          colors=["#ef9a9a","#ce93d8","#ffcc80","#80cbc4","#e0e0e0"],startangle=90,wedgeprops=dict(ec="white",lw=2),textprops=dict(fontsize=9),labeldistance=1.18),
          ax.set_aspect("equal"),ax.set_title("Bir kan merkezinden çıkan kanın kullanıldığı alanlar (temsilî)",fontsize=9.5)), (5.6,3.8)))(),
 
 "P26":tablo(["Gün","Mobil bağış aracının yeri","Saat"],
    [["Pazartesi","Okul bahçesi","10.00-16.00"],["Çarşamba","Belediye meydanı","09.00-17.00"],["Cuma","AVM önü","12.00-20.00"],["Cumartesi","Spor salonu","10.00-14.00"]]),
 "P28":cizgi([0,2,7,14,28,56],[[90,100,100,100,100,100],[90,91,93,95,98,100]],["Plazma (sıvı kısım)","Alyuvarlar"],"Bağıştan sonraki gün","Bağış öncesine göre miktar (%)",ylim=(80,104)),
 
 "P30":cift_cubuk(["Bağışta hastalık\nbulaşmaz.","Bağışlanan kan\nyenilenir.","Bir ünite kan\nbirkaç hastaya\nyarar."],[40,55,20],[85,90,75],"Seminerden önce","Seminerden sonra","Doğru bilen öğrenci (%)",renk=("#90a4ae","#43a047")),
 "P31":kartlar([("K","Kan üretilemez, paylaşılır."),("L","Bir bağış, üç hayat."),("M","Kan ver, hiç hastalanma!"),("N","Düzenli bağış, güvenli yarın.")],gen=(6.0,2.4)),
 "P27":tablo(["Hastanın ihtiyaç duyduğu kan bileşeni","Hasta sayısı"],[["Alyuvar","280"],["Plazma","150"],["Kan pulcuğu","120"]]),
 
 "P33":cizgi([1,2,3,4,5,6],[[2,2,9,6,3,1],[5,5,6,5,5,6]],["A şehri (yalnız 3. ayda büyük kampanya)","B şehri (her ay bağış günü)"],"Ay","Stokun yeteceği gün",ylim=(0,11)),
 "P34":tablo(["Mahalle","18-65 yaş nüfus","Bilgilendirme yapıldı mı?","Önceki ay bağışçı","Sonraki ay bağışçı"],
    [["A","5 000","Evet","40","70"],["B","5 100","Hayır","42","44"],["C","4 900","Evet","35","60"],["D","5 000","Hayır","38","37"]]),
 "P37":tablo(["Bağış günü sonuçları","Kişi sayısı"],[["Bağış için başvuran","120"],["Bağış yapan","84"],["Uygun bulunmadı: kütlesi 50 kg'ın altında","12"],
    ["Uygun bulunmadı: son bağıştan yeterli süre geçmemiş","15"],["Uygun bulunmadı: o gün ateşli ve halsiz","9"]]),
 "P38":cizgi([1,2,3,4,5,6,7],[[520,480,430,360,310,340,420],[400]*7],["Alyuvar stoku (ünite)","Kritik seviye"],"Gün","Ünite",stil=("-o","--"),ylim=(0,600),renk=("#e53935","#455a64")),
 
 
 "P42":tablo(["Bileşen","Eldeki stok (ünite)","Günlük ihtiyaç (ünite)","En uzun saklama süresi"],
    [["Alyuvar","600","100","42 gün"],["Kan pulcuğu","40","10","5 gün"],["Plazma","900","60","Bir yıldan fazla"]]),
 "P43":kartlar([("K","Kan bağışı yapmalıyız; çünkü komşumuz da yapıyor."),("L","Kan üretilemez; hastalar ancak bağışlanan kanla tedavi edilebilir."),
                ("M","Bağışta her seferinde yeni steril set kullanıldığı için hastalık bulaşmaz."),("N","Kan bağışı gereksizdir; ben hiç kan nakline ihtiyaç duymadım.")]),
 "P44":cubuk(["Kış","İlkbahar","Yaz","Sonbahar"],[2600,2400,1500,2300],"Bağışlanan kan (ünite)",renk="#ef5350",ylim=(0,3000),yatay=2200),
 "P46":afis_sema(["KAN VER, HAYAT KURTAR!",("Neden?","Kan bağışı yapan herkes bir daha hiç hastalanmaz."),("Kimler?","Okulumuzun tüm öğrencileri bağış yapabilir."),
                  ("Ne zaman?","Bağış günü: 12 Mart, okul spor salonu"),("Nasıl?","Bağışa aç karnına ve uykusuz gelmeyin.")]),
 "P48":uygunluk(["18-65 yaş arasında mı?","Kütlesi 50 kg veya üzerinde mi?","O gün sağlıklı mı?"]),
}

GEM={
 "P06":("Single scene: the rest area inside a blood donation centre, bright and clean, front view. Four adult donors who have just given blood, each with a small bandage on the inner elbow. (a) A woman sits relaxed in an armchair drinking a glass of fruit juice and eating a biscuit. (b) A man, bandage still on his arm, is lifting a large heavy cardboard box from the floor, straining. (c) A young man sits on a chair drinking a glass of water. (d) A woman sits on a chair while a nurse in a white uniform checks her pulse at the wrist. "+_ISARET+" Place a star at the woman with juice, a triangle at the man lifting the box, a circle at the young man with water, and a square at the woman with the nurse. No text, letters, numbers or logos.",[]),
 "P10":("Two equal panels side by side showing the same town square with the same white mobile blood donation bus with a plain red drop symbol on its side (no text, no logo). Panel 1: an ordinary sunny weekday; only two adults wait beside the bus door, the square is quiet. Panel 2: the day after a big earthquake in a nearby city (a few emergency tents in the background); a very long queue of adults of different ages stretches across the square toward the bus, and some volunteers hand out water bottles. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum"]),
 "P13":("Three equal panels in one row, close-up of a blood donation chair, the same adult donor's arm resting on the armrest, a nurse's gloved hands. Panel K: the nurse tears open a brand-new sealed plastic package containing a sterile needle and tube set, the donor watching. Panel L: the nurse wipes the inner elbow skin with a cotton pad soaked in brown antiseptic. Panel M: after donation, the nurse drops the used needle set into a yellow hard plastic disposal box with a lid. No text, letters, numbers or logos; leave an empty band under the panels.",["K","L","M"]),
 "P15":("Single scene: six middle-school students sit around a round classroom table in a lively discussion, seen from slightly above. Each student wears a simple coloured paper hat: white, red, black, yellow, green and blue, going around the table in that order. The student in the BLACK hat is speaking with a serious, cautious expression and one raised finger. The student in the YELLOW hat smiles. Papers and pencils lie on the table. "+_ISARET+" Place a star at the student wearing the black hat, a triangle at the student wearing the green hat, and a circle at the student wearing the blue hat. Do not use the square. No text, letters or numbers.",[]),
 "P19":("Single scene: a school sports hall turned into a blood donation day. On the left, several adult parents and teachers lie on donation chairs with nurses beside them. In the middle, two middle-school students stand at a table handing out paper cups of juice and biscuits to adults who have finished donating. On the right, two other middle-school students give folded information leaflets to adults waiting in a queue. No student is donating blood. No text, letters, numbers or logos on leaflets or walls.",[]),
 "P21":("Single scene in a blood donation centre pre-check room. A nurse sits at a desk with an adult volunteer. On the desk: a small handheld device testing a drop of blood from the volunteer's fingertip, and a blood pressure monitor whose cuff is wrapped around the volunteer's upper arm. In the corner stands a weighing scale. The display screens of devices show only blank shapes, no digits. No text, letters, numbers or logos.",[]),
 "P23":("Single scene in a hospital blood bank room, front view, no people. Three storage units side by side. (a) Left: a tall glass-door refrigerator with shelves holding many dark red blood bags. (b) Middle: an open chest freezer with frost, containing flat frozen pale-yellow plasma bags. (c) Right: a small benchtop machine with a gently moving flat tray (agitator) holding several small pale-yellow-orange bags, at room temperature. "+_ISARET+" Place a star at the refrigerator, a triangle at the freezer, and a square at the agitator tray. Do not use the circle. No text, letters, numbers or labels on the bags.",[]),
 "P35":("Four equal panels in a 2x2 grid, simple clean illustration style. Panel K: after a flood (muddy street, sandbags), adults of different ages wait in a long orderly queue in front of a white mobile blood donation bus with a plain red drop symbol. Panel L: in a hospital room a nurse hangs a dark red blood bag on a stand beside the bed of a smiling child patient. Panel M: middle-school students hand folded leaflets to adults beside a small blood donation tent in a park. Panel N: a man lounging on a sofa at home watches a TV news report showing an empty blood bank shelf, yawning and switching the channel with the remote control. No text, letters, numbers or logos; leave an empty band under each panel.",["K","L","M","N"]),
 "P36":("Four equal panels in one row, the same early-morning hour (window shows sunrise) in four different homes, each showing one adult who will donate blood later that morning. Panel K: a rested man sits at a kitchen table eating a balanced breakfast (eggs, bread, cheese, tomatoes) and drinking a glass of water. Panel L: a woman lies in bed under a blanket with a thermometer in her mouth, looking ill and feverish. Panel M: a young man with dark circles under his eyes still sits at a desk playing a video game on a computer, the bed untouched, clearly awake all night. Panel N: a woman in a hurry leaves her home through the door with an untouched breakfast plate left on the table behind her. No text, letters, numbers or logos; leave an empty band under the panels.",["K","L","M","N"]),
 "P41":("Four equal panels in a 2x2 grid showing four stages of blood donation in a shuffled order, clean illustration style, same adult donor (short dark hair, green shirt) where present. Panel K: a laboratory technician in a white coat and gloves places small labelled-free blood sample tubes into a testing machine. Panel L: the donor reclines on a donation chair, a needle in the inner elbow and a tube leading to a dark red blood bag on a rocking scale beside the chair, a nurse watching. Panel M: in a small pre-check room a nurse measures the donor's blood pressure with an arm cuff while the donor sits at a desk. Panel N: in a hospital ward a nurse connects a dark red blood bag on a stand to an elderly patient lying in bed. No text, letters, numbers or logos; leave an empty band under each panel.",["K","L","M","N"]),
 "P45":("Single wide scene: the day after a strong earthquake in a city; in the background a few damaged buildings and rescue teams with helmets. In the foreground, beside a large white tent with a plain red drop symbol (no text, no logo), a very long orderly queue of adults of different ages and appearances (young people, an elderly man, a woman in a headscarf, a man in a work uniform) waits to donate blood. Volunteers in vests hand out water bottles to the people in the queue. Calm, hopeful mood. No text, letters, numbers or logos.",[]),
 "P47":("Single scene: a blood donation day held in a school gym. "+_ISARET+" (a) A nurse tears open a brand-new sealed sterile needle package in front of an adult donor sitting on a donation chair. (b) A boy who looks about 14 years old, in a school uniform, sits on a donation chair with his sleeve rolled up while a nurse prepares to insert a needle. (c) An adult man with a fresh bandage on his inner elbow is running out of the gym door in a hurry, without stopping at the rest area. (d) An adult woman with a bandage on her elbow sits in the rest area drinking a glass of juice. Place a star at the nurse with the package, a triangle at the boy, a circle at the running man, and a square at the woman drinking juice. No text, letters, numbers or logos.",[]),
}

# ---------------------------------------------------------------- v3 denetiminde eklenen görseller (22.12.2026)
def _grid(hucre,gen=(6.2,4.0),sut=3):
    """Numaralı kutular; hepsi aynı renkte (renk, doğru kutuları ele vermesin)"""
    def f(ax):
        n=len(hucre); sat=(n+sut-1)//sut; ax.set_xlim(0,sut*3.4); ax.set_ylim(0,sat*2.2); ax.axis("off")
        for i,t in enumerate(hucre):
            r,c=divmod(i,sut); x=c*3.4; y=(sat-1-r)*2.2
            ax.add_patch(mp.Rectangle((x+.05,y+.05),3.3,2.1,fc="#f5f7fa",ec="#37474f",lw=1.3))
            ax.text(x+.3,y+1.9,str(i+1),fontsize=10,weight="bold",va="top",bbox=dict(boxstyle="circle,pad=.18",fc="#fff9c4",ec="#555"))
            ax.text(x+1.75,y+.95,textwrap.fill(t,17),ha="center",va="center",fontsize=9)
    return (f,gen)
CIZ.update({
 "P70":tablo(["İlçe","18-65 yaş nüfus","Bir yılda bağış sayısı"],[["K","100 000","4 000"],["L","400 000","12 000"],["M","50 000","2 500"],["N","200 000","5 000"]]),
 "P71":_grid(["Bağışta her seferinde yeni ve steril set kullanılır.","Bağış yapan kişinin kanı bir daha yenilenmez.","Kan, laboratuvarda yapay olarak üretilebilir.",
               "Vücut, kanın sıvı kısmını kısa sürede yeniler.","Bağıştan önce kısa bir sağlık kontrolü yapılır.","Kan bağışı yalnız savaş zamanında gereklidir.",
               "Bağışçı bağışa aç karnına gelmelidir.","Bir ünite kan birden fazla hastaya yarayabilir.","Kan bağışı gönüllülük esasına dayanır."]),
 "P72":kartlar([("K","Kan üretilemediği için her bağış çok değerli."),("L","Bağışta iğneler başkalarında da kullanılıyor, hastalık bulaşıyor."),
                ("M","Geçen ay bağış yaptım; hemşire yeni iğne paketini önümde açtı."),("N","Bağıştan sonra bir süre oturup meyve suyu içtim.")]),
 "P73":kartlar([("1. adım","Bir ünite kan üç bileşene ayrılabilir."),("2. adım","Bu bileşenler farklı hastalara verilebilir."),
                ("3. adım","Öyleyse bir ünite kan ancak bir hastaya yarar."),("4. adım","Bu yüzden her hasta için bir bağışçı bulunmalıdır.")]),
 "P74":tablo(["Veri","Kan merkezinin raporundan alınan bilgi"],[["K","Kan alan her 100 hastadan 94'ü bağışçısını tanımıyor."],["L","Her 100 bağışçıdan 70'i bağıştan sonra mutlu hissettiğini söylüyor."],
               ["M","Her 100 bağışçıdan 15'i bir yakını hastalandığı için gelmiş."],["N","Bağış sayısı geçen yıla göre yüzde 10 arttı."]]),
 "P75":cizgi([2022,2023,2024,2025],[[2000,2100,2250,2400],[500,520,540,560]],["Organ bekleyen hasta (temsilî)","O yıl nakil yapılan hasta (temsilî)"],"Yıl","Hasta sayısı",ylim=(0,2700)),
 "P76":tablo(["Kan pulcuğunun geçtiği aşama","Geçen süre"],[["Bağış ve merkeze taşıma","Aynı gün"],["Testler ve bileşenlere ayırma","1 gün"],["Hastaneye gönderme","1 gün"]]),
 "P77":tablo(["Öneri","Nasıl uygulanacak?","Beklenen bağışçı","Bunlardan düzenli bağışçı olması beklenen"],
    [["A","Bağış yapana para verilecek","400","20"],["B","Mobil araç her ay aynı gün gelecek, randevu mesajı gönderilecek","180","120"],["C","Yılda bir kez büyük bir konserde bağış alınacak","300","30"]]),
})
GEM.update({
 "P78":("Three equal panels in one row about transporting red blood bags, clean illustration style, no logos. Panel K: a courier places several dark red blood bags into an open insulated cool box with ice packs around them. Panel L: several dark red blood bags lie loose on the back seat of a parked car in strong summer sunlight coming through the window; no cool box. Panel M: a hospital worker puts dark red blood bags on the shelf of a glass-door medical refrigerator. No thermometer, no text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
})

T=[]
def t(**k): T.append(k)

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P01",
  k="Kızılay'ın bağış noktasında, ilk kez kan bağışı yapacak olanlar için sürecin basamakları bir akış şemasıyla anlatılıyor; bir basamağın adı K harfiyle gizlenmiştir.\n\n**K ile gösterilen basamakta aşağıdakilerden hangisi yapılır?**",
  s=["Bağışçının nabzı, tansiyonu ve kanındaki demir düzeyi ölçülür.","Bağışlanan kan bileşenlerine ayrılır.",
     "Bağışçıya ikram verilerek dinlenmesi sağlanır.","Kan, hastanedeki hastaya nakledilir."],
  cel=[None,"Bileşenlere ayırma, kan bağış noktasında değil, kan alındıktan sonra kan merkezinde yapılır.",
       "İkram ve dinlenme, kan alındıktan sonraki son basamaktır.","Nakil, hastanede ve süreç tamamlandıktan çok sonra gerçekleşir."],
  coz="Şemada K, kayıt ile kan alma arasındadır; bu basamak ön muayenedir. Ön muayenede bağışçının nabzı, tansiyonu, ateşi ve kanındaki demir (hemoglobin) düzeyi kontrol edilerek bağış yapmasının kendi sağlığı için uygun olup olmadığına bakılır. Dinlenme ve ikram kan alındıktan sonra, bileşenlere ayırma ise kan merkezinde yapılır.")

t(tip='oranla karşılaştırma',kalip='görselli',z='orta',kurgu='KG1',g='P70',
  islev='Öğrenci ilçelerin nüfusunu ve bağış sayısını yalnız görselden alır.',
  k='Bir ilin kan merkezi, dayanışma ödülünü bağış yapabilecek yaştaki nüfusuna oranla en çok bağış toplayan ilçeye verecek.\n\n**Ödülü hangi ilçe almalıdır?**',
  s=['M',
     'K',
     'L',
     'N'],
  cel=[None,
       "Her 100 kişiye 4 bağış düşer (4 000 : 100 000); M'de bu sayı 5'tir.",
       'Yalnız bağış sayısına bakar; 12 000 en büyük sayıdır ama her 100 kişiye 3 bağış düşer.',
       "Bağış sayısı M'nin iki katıdır; ancak nüfusu dört katı olduğundan her 100 kişiye 2,5 bağış düşer."],
  coz="Karşılaştırma nüfusa oranla yapılır. Her 100 kişiye düşen bağış K'de 4, L'de 3, M'de 5, N'de 2,5'tir. En çok bağış L'de toplanmıştır ama nüfusu da çok büyüktür. Oranı en yüksek ilçe M olduğu için ödülü M almalıdır.")

t(tip='mantıksal temellendirme',kalip='görselli',z='orta',kurgu='KG12',g='P03',
  k="Bir kampanya afişinde 'Bir bağış, üç hayat!' yazıyor. Afişin arkasındaki bilgilendirme şeması, bağışlanan kanın hastalara ulaşmasını göstermektedir.\n\n**Şemaya göre afişteki iddianın bilimsel dayanağı hangisidir?**",
  s=['Bir ünite kan bileşenlerine ayrılarak farklı hastaların tedavisinde kullanılabilir.',
     'Bir ünite kan, üç hastaya bölünmeden aynı anda verilebilir.',
     'Bağış yapan kişinin vücudu bağışlanan kanın üç katını hemen üretir.',
     'Bir kişi aynı gün içinde üç kez kan bağışı yapabilir.'],
  cel=[None,
       'Şemada kan bütün olarak değil, alyuvar, plazma ve kan pulcuğu olarak ayrılıp farklı hastalara gitmektedir.',
       'Vücut kaybedilen kanı zamanla yeniler; üç katını üretmez.',
       'Bağışlar arasında en az birkaç ay beklenmelidir; aynı gün birden fazla bağış yapılmaz.'],
  coz="Şemada 1 ünite kan alyuvar, plazma ve kan pulcuğu olarak üç bileşene ayrılmakta ve her bileşen farklı bir hastaya ulaşmaktadır: ameliyat geçiren, yanık tedavisi gören ve kanser tedavisi gören hasta. Bu nedenle tek bir bağış birden fazla kişinin tedavisine katkı sağlayabilir. 'Üç kez bağış' çeldiricisi sloganı bağış sayısı gibi yorumlar.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P04",
  k="Bir hastanede kanser tedavisi gören hastalara sık sık kan pulcuğu verilmesi gerekiyor. Hastanenin kan merkezi, bileşenlerin saklama koşullarını bir tabloda gösteriyor.\n\n**Tabloya göre kan pulcuğu ihtiyacının karşılanması için bağışların neden sürekli yapılması gerekir?**",
  s=["Kan pulcukları en çok 5 gün saklanabildiği için stok çok kısa sürede yenilenmelidir.",
     "Kan pulcukları dondurulduğu için çözülmeleri uzun sürer.",
     "Kan pulcukları buzdolabında 42 gün saklanabildiği için stokta fazlası birikir.",
     "Kan pulcukları yalnız ameliyatlarda kullanıldığı için ihtiyaç bellidir."],
  cel=[None,"Tabloya göre plazma dondurulur; kan pulcukları oda sıcaklığında çalkalanarak saklanır.",
       "42 gün alyuvarlara ait süredir; kan pulcukları en çok 5 gün saklanabilir.",
       "Kök, kan pulcuklarının kanser tedavisinde de kullanıldığını belirtmektedir; ayrıca bu durum saklama süresini değiştirmez."],
  coz="Tabloda kan pulcuklarının oda sıcaklığında, sürekli çalkalanarak en çok 5 gün saklanabildiği görülmektedir; bu süre alyuvarlarınkinden (42 gün) ve plazmanınkinden çok kısadır. Bu nedenle kan pulcuğu stoku birkaç günde bir yenilenmeli, yani bağışlar yıl boyunca düzenli yapılmalıdır. Alyuvarın süresini kan pulcuğuna atfeden seçenek, tablodaki satırları karıştıran öğrenciyi yakalar.")

t(tip='mantıksal temellendirme',kalip='bağlam',z='kolay',
  k="Sınıf tartışmasında öğretmen, 'Kan bağışı neden toplumsal dayanışmanın bir parçasıdır?' sorusunu yöneltti.\n\n**Öğrencilerin verdiği cevaplardan hangisi mantıklı bir temele dayanır?**",
  s=['Kan yapay olarak üretilemediği için hastalar bağışa ihtiyaç duyar.',
     'Kan bağışı yapanlar bağıştan sonra bir daha hiç hastalanmaz.',
     'Kan bağışı yalnız tanıdıklarımız için yapılırsa anlamlı olur.',
     'Ünlü kişiler de bağış yaptığı için kan bağışı önemlidir.'],
  cel=[None,
       'Bu iddia bilimsel değildir; bağış hastalıklardan koruma sağlamaz.',
       'Bağışlanan kan, ihtiyacı olan herhangi bir hastaya ulaşır; dayanışma tanımadığımız insanları da kapsar.',
       'Bir düşüncenin doğruluğu onu kimin desteklediğine bağlı değildir; bu bir gerekçe değildir.'],
  coz="Mantıklı bir temellendirme doğru bilgilere ve neden-sonuç ilişkisine dayanır. Kan laboratuvarda üretilemez; kaza, ameliyat ve bazı tedavilerde gereken kan yalnız insanların gönüllü bağışlarıyla sağlanır. Bu da toplumdaki bireylerin birbirine destek olmasını, yani dayanışmayı gösterir. 'Ünlüler yaptığı için' gerekçesi popülerliğe dayanan bir mantık hatasıdır.")

t(tip='mantıksal çelişki',kalip='bağlam',z='orta',
  k="Bir veli toplantısında Murat Bey şunları söylüyor: 'Kan bağışı herkesin yapması gereken çok önemli bir görev. Ama ben kanımı tanımadığım insanlara vermem; yalnız ailemden biri hastalanırsa bağış yaparım.'\n\n**Murat Bey'in sözlerindeki mantıksal çelişki hangisidir?**",
  s=['Bağışı herkesin görevi sayarken kendi bağışını ailesiyle sınırlaması',
     'Bağışın önemli olduğunu söylerken onu bir görev olarak görmesi',
     'Ailesine yardım etmek isterken hastalanan yakınlarını düşünmesi',
     'Bağışa karşı olduğunu söylerken toplantıda bağıştan söz etmesi'],
  cel=[None,
       'Bağışı hem önemli hem görev saymak birbirini destekler; çelişki sözüyle davranışı arasındadır.',
       'Ailesine yardım etmek ile hasta yakınını düşünmek çelişmez; ikisi aynı isteğin parçasıdır.',
       'Murat Bey bağışa karşı olduğunu söylememiştir; tersine çok önemli bulduğunu belirtmiştir.'],
  coz='Murat Bey, kan bağışının herkesin yapması gereken önemli bir görev olduğunu, yani toplumun bütün bireylerine yönelik bir dayanışma olduğunu savunmaktadır. Ardından kendi bağışını yalnız ailesiyle sınırlamaktadır. Bir ilkenin herkes için geçerli olduğunu söyleyip kendi davranışında bu ilkeyi daraltmak mantıksal bir çelişkidir; ayrıca bağışlanan kan, kime ulaşacağı önceden bilinmeden ihtiyacı olana verilir.')

t(tip="karar-tercih",kalip="görselli",z="orta",g="P05",
  k="Kan bağış noktasındaki görevli, bağış için başvuran dört gönüllünün bilgilerini tabloya yazdı. Bağış koşulları şöyledir: yaş 18-65, kütle en az 50 kg; iki bağış arasında erkeklerde en az 90 gün, kadınlarda en az 120 gün olmalıdır.\n\n**Tablodaki bilgilere göre bugün bağış yapabilecek gönüllü hangisidir?**",
  s=["Cemil","Ayten","Burak","Dilek"],
  cel=[None,"Ayten kadındır ve son bağışının üzerinden yalnız 2 ay (yaklaşık 60 gün) geçmiştir; 120 gün dolmamıştır.",
       "Burak 17 yaşındadır; 18 yaş koşulunu sağlamaz.","Dilek'in kütlesi 47 kg'dır; en az 50 kg koşulunu sağlamaz."],
  coz="Koşullar tek tek denetlenir: Ayten'in son bağışından bu yana yaklaşık 60 gün geçmiştir, kadınlar için gereken 120 gün dolmamıştır. Burak 18 yaşından küçük, Dilek ise 50 kg'ın altındadır. Cemil 35 yaşında, 82 kg'dır ve son bağışından 4 ay (yaklaşık 120 gün) geçmiştir; erkekler için gereken 90 günü aşmıştır, bu nedenle bugün bağış yapabilir.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P06",
  k="Kan bağış merkezinin dinlenme alanında, bağışını yeni tamamlamış dört kişi işaretlerle gösterilmiştir.\n\n**İşaretli kişilerden hangisinin davranışı bağıştan hemen sonra yapılmaması gereken bir davranıştır?**",
  s=["Üçgen","Yıldız","Daire","Kare"],
  cel=[None,"Yıldızla gösterilen kişi oturup meyve suyu içmekte ve bisküvi yemektedir; bu önerilen bir davranıştır.",
       "Daireyle gösterilen kişi su içerek sıvı kaybını karşılamaktadır.","Karede hemşire bağışçının nabzını kontrol etmektedir; bu güvenli bir uygulamadır."],
  coz="Bağıştan sonra vücut kısa bir süre kaybedilen sıvıyı yerine koymaya çalışır; bu nedenle oturup dinlenmek, sıvı içmek ve hafif bir şeyler yemek önerilir. Üçgenle gösterilen kişi, kolunda bant varken yerden ağır bir koli kaldırmaktadır; bağış günü ağır yük kaldırmak baş dönmesine ve iğne yerinde kanamaya yol açabilir. Diğer kişilerin davranışları önerilere uygundur.")

t(tip="hata bulma",kalip="görselli",z="orta",g="P07",
  k="Altı şapka düşünme tekniğiyle 'Kan bağışı' konusunu tartışan bir grupta, her öğrenci taktığı şapkanın rolüne göre bir cümle söyledi.\n\n**Hangi şapkayı takan öğrencinin cümlesi şapkasının rolüne uygun değildir?**",
  s=["Siyah","Beyaz","Sarı","Mavi"],
  cel=[None,"Beyaz şapka bilgi ve verileri dile getirir; '450 mL' tarafsız bir bilgidir.",
       "Sarı şapka olumlu yönleri ve yararları anlatır; dayanışmayı güçlendirmesi bir yarardır.",
       "Mavi şapka tartışmayı yönetir, özetler ve karara yöneltir; cümle bu role uygundur."],
  coz="Altı şapka tekniğinde siyah şapka riskleri, sakıncaları ve dikkat edilmesi gerekenleri eleştirel bir bakışla dile getirir. Siyah şapkalı öğrencinin 'Bağış yapmak çok güzel bir duygu, herkese öneririm.' cümlesi ise duygu (kırmızı) ve olumlu yön (sarı) içerir. Siyah şapkaya uygun bir cümle örneğin 'Bağıştan önce sağlık kontrolü yapılmazsa bağışçı zarar görebilir.' olabilir.")

t(tip='sınıflandırma',kalip='görselli',z='orta',g='P71',
  k='Yapılandırılmış grid etkinliğinde dokuz kutuya kan bağışıyla ilgili ifadeler yazıldı. Öğrencilerden bilimsel olarak doğru ifadelerin bulunduğu kutuları seçmeleri istendi.\n\n**Doğru ifadelerin bulunduğu kutuların tamamı hangi seçenekte verilmiştir?**',
  s=['1, 4, 5, 8 ve 9',
     '1, 4, 5 ve 9',
     '1, 3, 4, 5, 8 ve 9',
     '1, 4, 7, 8 ve 9'],
  cel=[None,
       '8. kutu da doğrudur; bir ünite kan bileşenlerine ayrılıp birden fazla hastaya verilebilir.',
       '3. kutu yanlıştır; kan laboratuvarda yapay olarak üretilemez.',
       '5. kutu doğrudur, 7. kutu yanlıştır; bağışçı bağıştan önce yemek yemelidir.'],
  coz='Bağışta her seferinde yeni steril set kullanılır (1), vücut kanın sıvı kısmını kısa sürede yeniler (4), bağıştan önce sağlık kontrolü yapılır (5), bir ünite kan birden fazla hastaya yarayabilir (8) ve bağış gönüllülüğe dayanır (9). Bağışlanan kan yenilenir (2 yanlış), kan üretilemez (3 yanlış), ihtiyaç yalnız savaşta değil her zaman vardır (6 yanlış) ve bağışçı aç gelmemelidir (7 yanlış).')

t(tip="karar-tercih",kalip="grafikli",z="zor",g="P09",
  k="Belediye, kan bağışı yapmayan 200 yetişkine bağış yapmama nedenlerini sordu; her kişi bir neden seçti. Belediye bu sonuçlara göre bir bilgilendirme kampanyası hazırlayacak.\n\n**Grafiğe göre en çok kişiye ulaşabilecek kampanya içeriği hangisidir?**",
  s=["Bağışta tek kullanımlık steril set kullanıldığını ve bağış noktalarının adreslerini anlatan içerik",
     "Sağlık durumu bağışa uygun olmayanların nasıl bağış yapabileceğini anlatan içerik",
     "Yalnız zamanı olmayanlar için hafta sonu bağış saatlerini duyuran içerik",
     "Bağışın ne kadar önemli olduğunu anlatan, başka bilgi içermeyen içerik"],
  cel=[None,"Bu grup yalnız 15 kişidir; ayrıca sağlığı uygun olmayanların bağış yapması doğru değildir.",
       "Zaman sorunu yaşayan 30 kişidir; hastalık bulaşma kaygısı (45) ve bilgi eksikliği (50) daha fazla kişiyi kapsar.",
       "Önemi anlatmak, grafikteki somut engellerin (yanlış bilgi ve bilgi eksikliği) hiçbirine çözüm getirmez."],
  coz="Grafikte 'Hastalık bulaşır sanıyorum' (45) ve 'Nereye başvuracağımı bilmiyorum' (50) nedenleri birlikte 95 kişiyi oluşturur; bu iki engel doğru bilgiyle giderilebilir. Steril, tek kullanımlık setler bağışçıya hastalık bulaşmasını önler; bağış noktalarının duyurulması da başvuru engelini kaldırır. İğne korkusu en çok seçilen tek neden olsa da bilgiyle doğrudan giderilmesi daha zordur.")

t(tip='öncüllü çıkarım',kalip='öncüllü',z='kolay',kurgu='KG8',sira=True,dogru='I ve III',
  k="Komşusunun ameliyatı nedeniyle ilk kez kan bağışı yapmaya karar veren Derya Hanım'a yakınları üç yol öneriyor:\nI. Türk Kızılay'ın resmî sitesinden en yakın bağış noktasını bulup oraya gitmek\nII. Sosyal medyada 'Kanınızı satın alırız.' yazan bir hesaba adresini göndermek\nIII. Meydana gelen Kızılay bağış aracına kimliğiyle başvurmak\n\n**Derya Hanım hangi yollarla güvenli biçimde bağış yapabilir?**",
  s=['Yalnız I',
     'I ve II',
     'I ve III',
     'II ve III'],
  cel=["Bağış yalnız sabit merkezlerde yapılmaz; Kızılay'ın mobil araçları da resmî bağış noktasıdır.",
       'Kan alınıp satılmaz; para öneren kimliği belirsiz bir hesap resmî bir kuruluş değildir.',
       None,
       'Mobil araç uygundur ama satın alma öneren hesap güvenli değildir; I de uygun bir yoldur.'],
  coz='Ülkemizde kan bağışı Türk Kızılay ile yetkili sağlık kuruluşlarında, gönüllü ve ücretsiz yapılır. Bağış noktası resmî siteden bulunabilir (I) ve mobil bağış araçlarına başvurulabilir (III). Kan satın almayı öneren bir hesap (II) hem gönüllülüğe aykırıdır hem de güvenli değildir.')

t(tip='mantıksal temellendirme',kalip='görselli',z='zor',g='P10',
  k="Bir şehrin meydanındaki mobil bağış aracının çevresi, sıradan bir günde ve komşu ildeki depremin ertesi günü çizilmiştir. Kızılay yetkilisi ikinci gün 'Bugünkü ilginiz için teşekkür ederiz; lütfen bağışlarınızı yıl boyunca düzenli yapın.' çağrısında bulunuyor.\n\n**Yetkilinin, yoğun ilgiye rağmen düzenli bağış istemesinin en güçlü gerekçesi hangisidir?**",
  s=['Kan sınırlı süre saklanabilir, ihtiyaç ise yıl boyunca sürer.',
     'Afetten sonra toplanan kan hastalara hiçbir zaman verilmez.',
     'Düzenli bağış yapanlar afet günlerinde bağış yapamaz.',
     'Kısa sürede toplanan kan yıl boyunca bütün hastalara yeter.'],
  cel=[None,
       'Afetten sonra toplanan kan ihtiyaç sahiplerine ulaştırılır; sorun, fazlasının uzun süre saklanamamasıdır.',
       'Düzenli bağışçılar da koşulları uygunsa afet sonrasında bağış yapabilir.',
       'Kan bileşenlerinin saklama süresi sınırlıdır; bir günde toplanan kan yıl boyunca bekletilemez.'],
  coz='Çizimde 1. durumda araçta yalnız iki kişi beklerken, depremden sonraki 2. durumda uzun bir kuyruk oluşmuştur. Afet sonrası bu ilgi dayanışmanın güzel bir örneğidir; ancak kan bileşenleri sınırlı süre saklanabildiğinden kısa sürede toplanan fazla kan aylarca beklemeye uygun değildir. Ameliyat, kaza ve tedavilerdeki ihtiyaç yıl boyunca sürdüğü için bağışların düzenli olması gerekir.')

T.append(dict(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P11",kurgu="KG9",
 k="Kızılay gönüllüsü Hülya, bağış otobüsünün camına asacağı ağacın ilk kutusunu boş bırakmış. Ağacı hatasız tamamlayan ziyaretçiler 8. çıkışa ulaşsın istiyor.\n\n**Hülya'nın ilk kutuya yazması gereken ifade hangisidir?**",
 s=["15 yaşındaki sağlıklı bir genç kan bağışlayabilir.",
 "Alınan kan, laboratuvarda incelendikten sonra kullanılır.",
 "Ameliyat olan hastalar bağış kanına ihtiyaç duyabilir.",
 "Bağışlanan kan, bileşenlerine ayrılabilir."],
 cel=[None,
 "Bağışlanan kan önce test edilir; ifade doğru olduğu için ziyaretçi D okuyla üst kola gider.",
 "Ameliyatlarda kan gerekebilir; bu doğru ifade ziyaretçiyi 1-4 numaralı çıkışlara yöneltir.",
 "Kan alyuvar, plazma gibi bileşenlere ayrılabilir; ifade doğru olduğu için 8. çıkışın yolu açılmaz."],
 coz="8. çıkışa giden yol Y, Y, Y'dir. Kan bağışı zorunlu değildir ve bağıştan önce sağlık kontrolü yapılır; bu iki kutuda Y demek doğrudur. İlk kutuda da Y denmesi için yanlış bir ifade gerekir. Kan bağışı için en az 18 yaşında olmak gerektiğinden 15 yaşındaki gençle ilgili ifade yanlıştır.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))

t(tip='veri yorumlama',kalip='grafikli',z='orta',kurgu='KG8',g='P12',sira=True,dogru='18-24',
  islev='Öğrenci yaş gruplarındaki ilk kez ve düzenli bağışçı sayılarını yalnız görselden alır.',
  k='Bir il kan merkezi, bir yılda bağış yapan kişileri yaş gruplarına ve ilk kez ya da düzenli bağışçı olmalarına göre gruplandırdı. Merkez, ilk bağışını yapmış ama bunu sürdürmemiş kişileri düzenli bağışçı yapmak için tek bir yaş grubuna mektup gönderecek.\n\n**Mektup hangi yaş grubuna gönderilirse amaca en uygun olur?**',
  s=['18-24',
     '25-34',
     '35-44',
     '55-65'],
  cel=[None,
       'Toplam bağışçı en çok bu gruptadır (55) ama ilk kez bağış yapanlarla düzenli bağışçılar birbirine yakındır.',
       'Düzenli bağışçı en çok bu gruptadır (30); mektubun hedeflediği kişiler burada azdır.',
       'Toplam bağışçı en az bu gruptadır; ilk kez bağış yapan yalnız 6 (yüz kişi) vardır.'],
  coz="Mektubun hedefi, ilk kez bağış yapıp düzenli bağışçı olmayan kişilerdir. 18-24 grubunda ilk kez bağış yapanlar 40, düzenli bağışçılar 10 (yüz kişi) ile aradaki fark en büyüktür. 25-34'te bu değerler 30 ve 25'tir; 35 yaşından sonra düzenli bağışçılar daha fazladır. Bu yüzden mektup 18-24 yaş grubuna gönderilmelidir.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Organ bağışı konulu bir panelde öğrenciler görüşlerini paylaşıyor:\nAyça: Organ bağışı, yaşamını yitiren bir kişinin organlarıyla birden fazla hastanın yaşamasını sağlayabilir; bu da dayanışmanın bir örneğidir.\nBerk: Organ bağışı yapılmamalı; çünkü bir dizide bunun kötü sonuçlandığını izledim.\nCansu: Organ bağışı önemlidir; çünkü sınıftaki herkes öyle düşünüyor.\nDeniz: Organ bağışı yapanlar sağlıklarını hemen kaybeder.\n\n**Hangi öğrencinin görüşü mantıklı ve bilimsel bir gerekçeye dayanır?**",
  s=["Ayça","Berk","Cansu","Deniz"],
  cel=[None,"Kurgusal bir diziden genelleme yapmak geçerli bir gerekçe değildir.",
       "Bir görüşün çok kişi tarafından savunulması onu doğru yapmaz.",
       "Organ bağışının çoğu, kişi yaşamını yitirdikten sonra gerçekleşir; bu ifade bilimsel değildir."],
  coz="Ayça'nın görüşü, bir bağışçının organlarının birden fazla hastaya nakledilebilmesi gibi doğru bir bilgiye dayanır ve bunu dayanışmayla ilişkilendirir. Berk'in görüşü kurgusal bir örnekten genelleme, Cansu'nunki çoğunluğa dayanma hatasıdır. Deniz'in ifadesi ise organ bağışının büyük bölümünün yaşamını yitirmiş kişilerden yapıldığını gözden kaçırır.")

t(tip='mantıksal çelişki',kalip='bağlam',z='orta',
  k="Okul meclisindeki tartışmada Selim şöyle diyor: 'Kan bağışı tamamen gönüllülük işidir; kimse zorlanmamalıdır. Bu yüzden okulumuzdaki bağış gününde bağış yapmayan öğretmenlerin isimlerini panoya asalım.'\n\n**Selim'in önerisindeki çelişki hangisidir?**",
  s=['Gönüllülüğü savunurken bağış yapmayanlara baskı oluşturması',
     'Bağış gününü savunurken okulda etkinlik yapılmasını istemesi',
     'Bağışı gönüllülük sayarken kimsenin zorlanmamasını istemesi',
     'Bağışı önemserken öğretmenlerin de bağış yapmasını istemesi'],
  cel=[None,
       'Bağış gününü savunmak ile okulda etkinlik istemek aynı düşüncenin parçasıdır; çelişmez.',
       'Gönüllülük zaten kimsenin zorlanmaması demektir; bu iki düşünce birbirini destekler.',
       'Öğretmenlerin bağış yapmasını istemek bağışı önemsemekle uyumludur; çelişki isimlerin asılmasındadır.'],
  coz='Selim önce kan bağışının gönüllü olması ve kimsenin zorlanmaması gerektiğini söylemektedir. Ardından bağış yapmayanların isimlerinin panoya asılmasını önermektedir; bu, insanlar üzerinde baskı oluşturur ve gönüllülük ilkesine aykırıdır. Ayrıca bir kişinin sağlık durumu gibi nedenlerle bağış yapamaması kişisel bir bilgidir ve teşhir edilmemelidir.')

t(tip="mantıksal temellendirme",kalip="görselli",z="orta",g="P13",
  k="Kan bağışında hastalık kapmaktan korkan Nermin Hanım'a, bağış merkezindeki hemşire işlemin üç aşamasını gösteren çizimleri gösteriyor.\n\n**Kullanılan iğnenin başka birinde yeniden kullanılmadığını gösteren çizimler hangileridir?**",
  s=["K ve M","Yalnız K","Yalnız L","L ve M"],
  cel=[None,"M'de kullanılan iğnenin özel atık kutusuna atıldığı da görülmektedir; bu da yeniden kullanılmadığını gösterir.",
       "L'de deri antiseptikle temizlenmektedir; bu, iğnenin yeni olup olmadığıyla ilgili değildir.",
       "L deri temizliğini gösterir; iğnenin yeniden kullanılmadığını K ve M gösterir."],
  coz="K çiziminde hemşire, bağışçının gözü önünde kapalı ve steril yeni bir iğne setinin paketini açmaktadır. M çiziminde ise kullanılan iğne seti, bir daha kullanılmamak üzere sarı atık kutusuna atılmaktadır. L'deki antiseptikle temizlik önemli bir hijyen adımıdır ama iğnenin tek kullanımlık olduğunu göstermez.")

t(tip='mantıksal çelişki',kalip='görselli',z='orta',g='P72',
  islev='Öğrenci dört paylaşımın içeriğini yalnız görselden alır.',
  k="Kerem'in sosyal medya hesabında kan bağışıyla ilgili farklı zamanlarda yaptığı dört paylaşım kartlara aktarılmıştır. Arkadaşları iki paylaşımının birbirini tutmadığını fark etmiştir.\n\n**Kerem'in hangi iki paylaşımı birbiriyle çelişir?**",
  s=['L ve M',
     'K ve L',
     'M ve N',
     'K ve N'],
  cel=[None,
       'K kanın üretilemediğini, L iğnelerle ilgili bir iddiayı anlatır; konuları farklıdır, biri ötekini çürütmez.',
       'M bağıştan önce, N bağıştan sonra olanları anlatır; ikisi aynı bağışın birbirini tamamlayan anlarıdır.',
       'Bağışın değerli olması ile bağış sonrası dinlenmek birbiriyle uyumludur.'],
  coz="L'de Kerem, iğnelerin başkalarında da kullanıldığını öne sürer. M'de ise kendi bağışında yeni iğne paketinin önünde açıldığını anlatır. Kendi gözlemi, L'deki iddiasını çürütür; bu iki paylaşım çelişir. K ve N başka konulardaki doğru bilgilerdir ve hiçbiriyle çelişmez.")

t(tip="varsayım",kalip="bağlam",z="kolay",
  k="Bir şehirde iki ay boyunca, çeşitli nedenlerle hiç kan bağışı yapılamadığını düşünelim.\n\n**Böyle bir durumda aşağıdakilerden hangisinin olması beklenir?**",
  s=["Kan gerektiren ameliyatlar ertelenir, acil durumlarda hastalara kan bulmak zorlaşır.",
     "Hastaneler gereken kanı laboratuvarda kolayca üretir.",
     "Hastaların kana olan ihtiyacı kendiliğinden ortadan kalkar.",
     "Stoktaki kan bileşenleri yıllarca bozulmadan kullanılır."],
  cel=[None,"Kan yapay olarak üretilemez.","Kaza, ameliyat ve tedavilerdeki ihtiyaç bağış yapılmasa da sürer.",
       "Alyuvarlar en çok 42 gün, kan pulcukları en çok 5 gün saklanabilir."],
  coz="Kan üretilemediği ve bileşenleri sınırlı süre saklanabildiği için bağış iki ay durursa stoklar tükenir. Bu durumda kan gerektiren ameliyatlar ertelenebilir, kaza geçirenler ve tedavi gören hastalar için kan bulmak zorlaşır. Bu örnek, düzenli bağışın toplum sağlığı için ne kadar önemli olduğunu gösterir.")

t(tip="sınıflandırma",kalip="görselli",z="kolay",g="P15",
  k="Kan bağışını altı şapka tekniğiyle tartışan bir grubun çizimi yapılmıştır; her öğrencinin şapkası farklı renktedir.\n\n**Yıldızla gösterilen öğrencinin söylemesi şapkasının rolüne en uygun cümle hangisidir?**",
  s=["Bağıştan önce sağlık kontrolü yapılmazsa bağışçı zarar görebilir.","Bağış yapmak insana mutluluk veriyor.",
     "Okul bahçesine mobil bağış aracı getirtebiliriz.","Konuşulanları özetleyip karar verelim."],
  cel=[None,"Duyguları dile getirmek kırmızı şapkanın rolüdür.",
       "Yeni ve yaratıcı fikirler yeşil şapkanın (üçgen) rolüdür.","Tartışmayı özetleyip yönetmek mavi şapkanın (daire) rolüdür."],
  coz="Çizimde yıldızla gösterilen öğrenci siyah şapka takmaktadır. Siyah şapka, riskleri ve dikkat edilmesi gereken olumsuz yönleri dile getirir. 'Sağlık kontrolü yapılmazsa bağışçı zarar görebilir' cümlesi bir riski belirttiği için bu role uygundur; diğer cümleler kırmızı, yeşil ve mavi şapkalara aittir.")

t(tip='mantıksal çelişki',kalip='görselli',z='kolay',kurgu='KG4',g='P73',sira=True,dogru='3. adım',
  islev='Öğrenci akıl yürütmenin dört adımını yalnız görselden alır.',
  k="Derin, kan bağışı tartışması için düşüncesini dört adımda yazıp panoya astı. Arkadaşları adımların birbirini izlemediğini, bir yerde öncekiyle çelişen bir sonuca varıldığını fark etti.\n\n**Derin'in akıl yürütmesindeki hata ilk olarak hangi adımda ortaya çıkmıştır?**",
  s=['1. adım',
     '2. adım',
     '3. adım',
     '4. adım'],
  cel=['Kan alyuvar, plazma ve kan pulcuğu olarak bileşenlerine ayrılabilir; bu bilgi doğrudur.',
       'Her bileşen başka bir hastanın tedavisinde kullanılabilir; bu bilgi doğrudur ve 1. adımı izler.',
       None,
       'Bu sonuç da yanlıştır ama hata burada başlamamıştır; 3. adımdaki yanlıştan kaynaklanır.'],
  coz='İlk iki adım doğrudur: bir ünite kan bileşenlerine ayrılır ve bileşenler farklı hastalara verilir. Bu bilgilerden çıkması gereken sonuç, bir ünite kanın birden fazla hastaya yarayabileceğidir. 3. adım bunun tersini söyleyerek 2. adımla çelişir. 4. adım ise 3. adımdaki yanlışın devamıdır.')

t(tip='mantıksal temellendirme',kalip='görselli',z='orta',kurgu='KG18',g='P74',
  islev='Öğrenci dört veriyi yalnız görselden alır.',
  k="Okul gazetesine yazı hazırlayan Ada, 'Kan bağışı, tanımadığımız insanlara kadar uzanan bir dayanışmadır.' düşüncesini tek bir veriyle desteklemek istiyor. Kan merkezinin raporunda dört veri buluyor.\n\n**Ada'nın düşüncesini en güçlü destekleyen veri hangisidir?**",
  s=['K',
     'L',
     'M',
     'N'],
  cel=[None,
       'Bağışçının duygusunu anlatır; kanın kime ulaştığı konusunda bilgi vermez.',
       "Bu veri tanıdığı için bağış yapanları gösterir; Ada'nın düşüncesini değil, tersini örnekler.",
       'Bağışın arttığını gösterir ama bağışların tanınmayan insanlara gidip gitmediğini göstermez.'],
  coz="Bir düşünceyi desteklemek için verinin doğrudan o düşünceyle ilgili olması gerekir. Ada'nın düşüncesinin özü, kanın tanınmayan insanlara ulaşmasıdır. K'de kan alan 100 hastadan 94'ünün bağışçısını tanımadığı belirtilir; bu, düşünceyi doğrudan destekler. Öteki veriler doğru olsa da başka bir konuyu anlatır.")

t(tip='veriden çıkarım',kalip='grafikli',z='orta',kurgu='KG3',g='P75',
  islev='Öğrenci bekleyen ve nakil yapılan hasta sayılarını yalnız görselden alır.',
  k='Bir bölgede organ bekleyen hastalar ile o yıl organ nakli yapılabilen hastaların sayısı dört yıl boyunca izleniyor. Sağlık müdürlüğü bu verilerle bir bilgilendirme toplantısı hazırlıyor.\n\n**Toplantıda bu verilere dayanarak hangi sonuç açıklanabilir?**',
  s=['Nakil sayısı artsa da bağışlar artan ihtiyaca yetişememektedir.',
     'Nakil sayısı arttığı için organ bekleyen hastalar azalmaktadır.',
     'Nakil sayısı değişmediği için organ bekleyen hastalar artmaktadır.',
     'Organ bekleyen hastaların yarısına aynı yıl nakil yapılmaktadır.'],
  cel=[None,
       "Bekleyen hasta sayısı 2000'den 2400'e çıkmıştır; azalma yoktur.",
       "Nakil sayısı 500'den 560'a yükselmiştir; sabit kalmamıştır.",
       "2025'te 2400 hastanın 560'ına nakil yapılmıştır; bu, yarıdan çok daha azdır."],
  coz="Dört yılda nakil sayısı 60 artmış (500'den 560'a), bekleyen hasta sayısı ise 400 artmıştır (2000'den 2400'e). İhtiyaç, bağıştan daha hızlı büyümektedir. Bu nedenle daha çok kişinin organ bağışı konusunda bilgilendirilmesi, toplumsal dayanışma açısından önemlidir.")

t(tip="görüş değerlendirme",kalip="görselli",z="kolay",g="P19",
  k="Okulun spor salonunda düzenlenen kan bağışı gününde veliler ve öğretmenler bağış yaparken bazı yedinci sınıf öğrencileri de etkinlikte görev aldı. Öğrencilerin katkısı sınıfta tartışılıyor.\n\n**Çizimdeki öğrencilerin katkısıyla ilgili en uygun değerlendirme hangisidir?**",
  s=["Yaşları bağışa uygun olmasa da ikram ve bilgilendirmeyle dayanışmaya katılmışlardır.",
     "Kan bağışı yapmadıkları için dayanışmaya hiçbir katkıları olmamıştır.",
     "Öğrenciler de bağış yapmalıydı; yaş koşulu önemli değildir.",
     "Öğrencilerin broşür dağıtması bağışçıları korkuttuğu için yanlıştır."],
  cel=[None,"Dayanışma yalnız kan vermekle değil, bilgilendirme ve gönüllü destekle de gösterilir.",
       "18 yaş koşulu bağışçının sağlığını korumak içindir; öğrenciler bağış yapamaz.",
       "Doğru bilgilendirme, yanlış inanışları giderdiği için bağışçıları destekler."],
  coz="Çizimde bağışı yetişkinler yapmakta; öğrencilerin bir kısmı bağışını tamamlayanlara meyve suyu ve bisküvi vermekte, bir kısmı da sıradakilere bilgilendirme broşürü dağıtmaktadır. Yedinci sınıf öğrencileri yaşları nedeniyle bağış yapamaz ama gönüllü çalışma ve bilgilendirmeyle dayanışmaya katılabilir. Bu katılım, ileride gönüllü bağışçı olmaları için de farkındalık oluşturur.")

t(tip='sonuçtan başa gitme',kalip='grafikli',z='orta',kurgu='KG6',g='P20',sira=True,dogru='120',
  islev='Öğrenci günlük stok ve ihtiyaç değerlerini yalnız görselden alır.',
  k='Bir hastanenin kan merkezi, elindeki alyuvar stokunu bir hafta boyunca her günün sonunda kaydetti. Hastalara her gün, grafikteki günlük ihtiyaç kadar kan verildi. Bozulan ya da başka yere gönderilen kan olmadı.\n\n**6. gün merkeze kaç ünite alyuvar bağışlanmıştır?**',
  s=['20',
     '80',
     '120',
     '190'],
  cel=['Yalnız stoktaki artışı bulur (90 - 70); o gün hastalara verilen 100 üniteyi hesaba katmaz.',
       'Hastalara verilen miktardan artışı çıkarır (100 - 20); bağış hem verileni hem artışı karşılamalıdır.',
       None,
       '6. günün sonundaki stokla verilen kanı toplar (90 + 100); bir önceki günden kalan 70 üniteyi unutur.'],
  coz='5. günün sonunda stok 70, 6. günün sonunda 90 ünitedir. O gün hastalara 100 ünite verilmiştir. Bağış olmasaydı stok yetmezdi; stokun 20 artabilmesi için bağış, verilen 100 üniteyi karşılayıp 20 ünite de artırmalıdır: 100 + 20 = 120 ünite. Denetleme: 70 + 120 - 100 = 90.')

t(tip="neden-sonuç",kalip="görselli",z="kolay",g="P21",
  k="Bağış merkezinde ön muayene odasının çizimi bilgilendirme broşürüne konmuştur. Çizimde hemşire bağışçı adayına bazı ölçümler yapmaktadır.\n\n**Bu ölçümlerin kan alınmadan önce yapılmasının temel amacı hangisidir?**",
  s=["Bağışın, bağışçının sağlığı için uygun olup olmadığını belirlemek","Bağışçının kan grubunu belirleyip ona göre ücret ödemek",
     "Bağışçıya hangi hastaya kan vereceğini söylemek","Bağışçının bağışa zorlanıp zorlanmadığını anlamak"],
  cel=[None,"Kan bağışı karşılığında ücret ödenmez; bağış gönüllüdür.",
       "Bağışlanan kanın kime gideceği önceden bilinmez.","Ölçümler sağlık durumuna yöneliktir; gönüllülük başvuru sırasında sorulur."],
  coz="Çizimde hemşire bağışçının parmağından alınan bir damla kanla demir (hemoglobin) düzeyini ölçmekte, kolundaki manşetle tansiyonunu kontrol etmektedir; köşede kütlenin ölçüldüğü tartı vardır. Bu ön muayene, bağışçının kan vermesinin kendi sağlığına zarar verip vermeyeceğini anlamak içindir. Örneğin demir düzeyi düşük ya da kütlesi 50 kg'ın altında olan kişiden kan alınmaz.")

t(tip="hata bulma",kalip="görselli",z="zor",g="P22",
  k="Düzenli bağışçı olan Hakan Bey'in bir yıllık bağış tarihleri tabloda verilmiştir. Erkek bağışçılar için iki bağış arasında en az 90 gün olmalı, yılda en çok 4 bağış yapılmalıdır. 2026 yılında şubat ayı 28 gündür.\n\n**Hakan Bey hangi bağışında kurala uymamıştır?**",
  s=["2. bağış","3. bağış","4. bağış","Hiçbirinde"],
  cel=[None,"15 Mart ile 20 Haziran arasında 97 gün vardır; 90 günden fazladır.",
       "20 Haziran ile 1 Ekim arasında 103 gün vardır; kurala uygundur.",
       "10 Ocak ile 15 Mart arasında yalnız 64 gün vardır; 2. bağış kurala aykırıdır."],
  coz="10 Ocak'tan 15 Mart'a kadar ocakta 21, şubatta 28, martta 15 gün olmak üzere 64 gün geçmiştir; bu süre 90 günden azdır. 15 Mart-20 Haziran arası 97, 20 Haziran-1 Ekim arası 103 gündür. Yılda 4 bağış sınırına uyulmuş olsa da 2. bağışta iki bağış arasındaki süre kuralı çiğnenmiştir; bu süre bağışçının kan hücrelerini yenilemesi için gereklidir.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P23",
  k="Hastanenin kan bankasında üç saklama birimi işaretlenmiştir. Kan pulcukları oda sıcaklığında, sürekli hafifçe çalkalanarak saklanır ve yalnız birkaç gün dayanır.\n\n**Kan bankası görevlisinin en kısa sürede kullanılması gereken bileşenleri alacağı birim hangi işaretle gösterilmiştir?**",
  s=["Kare","Yıldız","Üçgen","Yıldız ve üçgen"],
  cel=[None,"Yıldız buzdolabındaki koyu kırmızı alyuvar torbalarını gösterir; bunlar haftalarca saklanabilir.",
       "Üçgen dondurucudaki plazma torbalarını gösterir; plazma dondurularak uzun süre saklanır.",
       "Alyuvar ve plazma, kan pulcuklarına göre çok daha uzun süre saklanabilir."],
  coz="Çizimde yıldız buzdolabını (alyuvar torbaları), üçgen dondurucuyu (donmuş plazma), kare ise oda sıcaklığında hareket eden çalkalayıcı tablayı gösterir. Kökte kan pulcuklarının oda sıcaklığında, çalkalanarak saklandığı ve yalnız birkaç gün dayandığı belirtilmiştir. Bu nedenle en kısa sürede kullanılması gereken bileşenler karedeki çalkalayıcıdadır.")

t(tip="mantıksal temellendirme",kalip="grafikli",z="orta",g="P24",
  k="Tartışmada Egemen, 'Kan bağışı yalnız kaza olduğunda gerekir; kaza az olduğu için bağışa pek gerek yok.' görüşünü savunuyor. Arkadaşı Rana, kan merkezinin hazırladığı daire grafiği ile ona cevap veriyor.\n\n**Rana'nın grafiğe dayanarak Egemen'in görüşünü çürüten en güçlü kanıtı hangisidir?**",
  s=["Kanın yalnız %20'si kaza ve yaralanmalarda kullanılmaktadır; büyük bölümü ameliyat ve tedavilerde gerekir.",
     "Kaza ve yaralanmalar, kanın en çok kullanıldığı alandır.",
     "Doğumda kana hiç ihtiyaç duyulmamaktadır.",
     "Kanser tedavisinde kullanılan kan, ameliyatlarda kullanılandan fazladır."],
  cel=[None,"Grafikte en büyük pay ameliyatlara (%35) aittir; kazalar %20'dir.",
       "Doğum %10'luk bir paya sahiptir; ihtiyaç vardır.",
       "Kanser tedavisi %25, ameliyatlar %35'tir; ayrıca bu bilgi Egemen'in görüşünü doğrudan çürütmez."],
  coz="Egemen kanın yalnız kazalarda gerektiğini savunmaktadır. Grafikte ise kaza ve yaralanmaların payı %20'dir; ameliyatlar %35, kanser tedavisi %25, doğum %10 ve diğer alanlar %10'dur. Kanın büyük bölümünün kazalar dışında kullanılması, Egemen'in görüşünü veriye dayalı olarak çürütür.")

t(tip='genelleme çürütme',kalip='bağlam',z='orta',kurgu='KG10',
  k="Organ bağışı üzerine yapılan bir söyleşide izleyicilerden biri 'Organ bağışı yalnız bağışçının kendi ailesine yarar sağlar.' diyor. Konuşmacı bu genellemeyi gerçek bir olayla çürütmek istiyor.\n\n**Konuşmacının anlatacağı olay hangisi olmalıdır?**",
  s=['Bir bağışçının böbreklerinin başka şehirlerdeki iki hastaya nakledilmesi',
     'Bir annenin böbreklerinden birini hasta olan oğluna bağışlaması',
     'Bir gencin organlarını bağışlama kararını ailesine anlatması',
     'Bir organ nakli ameliyatının sekiz saatte tamamlanması'],
  cel=[None,
       'Bu olayda yarar gören bağışçının ailesidir; genellemeyi çürütmez, ona uyar.',
       'Kararın aileyle paylaşılması önemlidir ama organın kime ulaştığını göstermez.',
       'Ameliyatın süresi, bağıştan kimin yararlandığı hakkında bilgi vermez.'],
  coz="'Yalnız kendi ailesine' genellemesini çürütmek için aile dışından birinin yarar gördüğü tek bir örnek yeter. Böbrekleri başka şehirlerdeki iki hastaya nakledilen bağışçı, tanımadığı insanlara yardım etmiştir. Organ bağışı da kan bağışı gibi toplumsal dayanışmanın bir örneğidir.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P26",
  k="Mobil kan bağış aracının haftalık programı mahalle panosuna asıldı. Ayşe Hanım hafta içi her gün 08.00-17.00 saatleri arasında çalışıyor, cumartesi günü ise şehir dışında olacak.\n\n**Programa göre Ayşe Hanım bu hafta hangi gün ve yerde bağış yapabilir?**",
  s=["Cuma, AVM önü","Pazartesi, okul bahçesi","Çarşamba, belediye meydanı","Cumartesi, spor salonu"],
  cel=[None,"Pazartesi araç 16.00'da kapanır; Ayşe Hanım bu saatte çalışmaktadır.",
       "Çarşamba araç 17.00'de kapanır; Ayşe Hanım işten çıktığında araç kapanmış olur.",
       "Cumartesi Ayşe Hanım şehir dışındadır."],
  coz="Ayşe Hanım hafta içi 17.00'ye kadar çalıştığı için yalnız 17.00'den sonra açık olan noktaya gidebilir. Programda pazartesi 16.00'da, çarşamba 17.00'de kapanmaktadır; cuma ise araç AVM önünde 20.00'ye kadar açıktır. Cumartesi şehir dışında olacağından uygun tek seçenek cuma günü AVM önüdür.")

t(tip='ilkeyi uygulama',kalip='bağlam',z='kolay',kurgu='KG14',
  k='Kan bağışında bağışçı, kanının kime verileceğini bilmez ve yaptığı yardım için karşılık beklemez. Öğretmen, sınıftan aynı dayanışma anlayışını taşıyan bir davranış bulmalarını istiyor.\n\n**Hangi davranış aynı dayanışma anlayışını taşır?**',
  s=['Okul kitaplığına adını yazmadan kitap bırakmak',
     'Komşusunun eşyasını ücret karşılığı taşımak',
     'Yarışmada ödül almak için çevreyi temizlemek',
     'Kendisine de verilmesi koşuluyla defterini paylaşmak'],
  cel=[None,
       'Yardım edilen kişi bellidir ve yapılan iş için ücret alınmaktadır.',
       'Çevreye yarar sağlar ama davranışın amacı ödül, yani karşılık almaktır.',
       'Paylaşma bir koşula bağlıdır; karşılık beklenmektedir.'],
  coz='Aranan davranışın iki özelliği vardır: yardımın kime ulaşacağı bilinmez ve karşılık beklenmez. Adını yazmadan kitap bırakan kişi, kitabı kimin okuyacağını bilmez ve bir şey istemez. Öteki davranışlarda ücret, ödül ya da koşul biçiminde bir karşılık beklentisi vardır.')

t(tip="neden-sonuç",kalip="grafikli",z="zor",g="P28",
  k="Bir sağlık dergisinde, kan bağışından sonra vücudun kanın sıvı kısmını (plazmayı) ve alyuvarları yenileme süreci grafikle gösterilmiştir.\n\n**Grafiğe göre iki kan bağışı arasında haftalarca beklenmesinin nedeni hangisidir?**",
  s=["Alyuvarların bağış öncesi düzeyine dönmesi yaklaşık sekiz hafta sürer.","Plazmanın yenilenmesi aylar sürer.",
     "Bağıştan sonra alyuvarlar hiç yenilenmez.","Plazma ve alyuvarlar aynı hızla, iki günde yenilenir."],
  cel=[None,"Grafikte plazma 2. günde %100'e ulaşmıştır; birkaç gün içinde yenilenir.",
       "Alyuvar miktarı 56. günde %100'e ulaşmıştır; yenilenir ama yavaştır.",
       "2. günde plazma %100'e ulaşırken alyuvarlar yalnız %91'dedir."],
  coz="Grafikte plazma bağıştan sonraki 2. günde bağış öncesi düzeyine (%100) dönmüştür. Alyuvarlar ise yavaş artmış; 28. günde %98'e, 56. günde (yaklaşık 8 hafta) %100'e ulaşmıştır. İki bağış arasında haftalarca beklenmesi, alyuvarların tamamen yenilenmesi ve bağışçının sağlığının korunması içindir.")

t(tip='süre hesaplama',kalip='görselli',z='orta',kurgu='KG13',g='P76',sira=True,dogru='3',
  islev='Öğrenci kan pulcuğunun hastaneye varana kadar geçirdiği süreyi yalnız görselden alır.',
  k='Kan pulcukları bağışın yapıldığı günden sonra en çok 5 gün kullanılabilir. Bir hastane, eline ulaşan pulcukları süresi dolmadan hastalara verebilmek için plan yapıyor.\n\n**Pulcuklar hastanede en çok kaç gün bekletilebilir?**',
  s=['2',
     '3',
     '4',
     '5'],
  cel=['Bağış gününü de bir gün sayıp 5 - 1 - 1 - 1 işlemini yapar; oysa o aşama aynı gün biter.',
       None,
       'Yalnız testlerin süresini çıkarır; hastaneye gönderme de 1 gün sürer.',
       'Süreyi pulcuğun hastaneye geldiği günden başlatır; oysa süre bağış günüyle başlar.'],
  coz='Süre bağış günüyle başlar. Testler ve bileşenlere ayırma 1 gün, hastaneye gönderme 1 gün sürer; pulcuklar hastaneye ulaştığında 2 gün geçmiştir. Geriye 5 - 2 = 3 gün kalır. Bu kadar kısa süre, pulcuk stokunun neden sürekli yeni bağışlarla beslenmesi gerektiğini gösterir.')

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P30",
  k="Bir okulda kan bağışı semineri düzenlendi. Seminerden önce ve sonra öğrencilere üç ifadeyi doğru bilip bilmedikleri soruldu; sonuçlar yüzde olarak grafiğe aktarıldı.\n\n**Grafiğe göre seminerin en çok hangi bilgiyi öğrenmeye katkı sağladığı söylenebilir?**",
  s=["Bir ünite kanın birkaç hastaya yarayabileceği","Bağışta hastalık bulaşmayacağı",
     "Bağışlanan kanın yenileneceği","Üç bilgide de artış eşit olmuştur"],
  cel=[None,"Bu bilgide artış %40'tan %85'e, yani 45 puandır; en büyük artış değildir.",
       "Bu bilgide artış %55'ten %90'a, yani 35 puandır.","Artışlar 45, 35 ve 55 puandır; eşit değildir."],
  coz="Seminerden önce ve sonraki değerler arasındaki farklar hesaplanır: 'Bağışta hastalık bulaşmaz' için 85 - 40 = 45, 'Bağışlanan kan yenilenir' için 90 - 55 = 35, 'Bir ünite kan birkaç hastaya yarar' için 75 - 20 = 55 puan. En büyük artış üçüncü bilgidedir. Seminerden sonraki en yüksek değere (%90) bakan öğrenci yanlış olarak ikinci bilgiyi seçer.")

t(tip="olumsuz kök",kalip="görselli",z="orta",g="P31",
  k="Okulun kan bağışı kampanyası için öğrencilerin önerdiği dört slogan kartlara yazıldı. Jüri, bilimsel olarak yanıltıcı bir slogan kullanılmamasını istiyor.\n\n**Jürinin <u>seçmemesi</u> gereken slogan hangisidir?**",
  s=["M","K","L","N"],
  cel=[None,"K kartı doğrudur: kan üretilemez, ancak bağışla paylaşılabilir.",
       "L kartı, bir ünite kanın bileşenlerine ayrılıp birden fazla hastaya ulaşabilmesine dayanır.",
       "N kartı düzenli bağışın stokları güvenceye almasını anlatır; doğru bir mesajdır."],
  coz="Bir slogan kısa olsa da doğru bilgiye dayanmalıdır. M kartındaki 'Kan ver, hiç hastalanma!' sloganı, kan bağışının bağışçıyı hastalıklardan koruduğunu ima eder; böyle bir etki yoktur ve bu ifade yanıltıcıdır. Diğer sloganlar kanın üretilemediği, bir bağışın birden fazla hastaya yarayabileceği ve düzenli bağışın önemi gibi doğru bilgilere dayanır.")

t(tip="varsayım",kalip="görselli",z="zor",g="P27",
  k="Bölge kan merkezinde bir hafta içinde 300 ünite kan bağışlandı. Aynı hafta bölgedeki hastanelerden gelen istekler tabloda verilmiştir. Merkezde her ünite kan alyuvar, plazma ve kan pulcuğu olarak üç bileşene ayrılmakta ve her bileşen bir hastanın ihtiyacını karşılamaktadır (temsilî).\n\n**Kan bileşenlerine ayrılamasaydı ve her ünite kan yalnız bir hastaya verilebilseydi, tabloya göre bu haftaki durum nasıl olurdu?**",
  s=["En fazla 300 hastanın ihtiyacı karşılanır, en az 250 hasta bekleyen olurdu.","Yine 550 hastanın tamamının ihtiyacı karşılanırdı.",
     "Yalnız alyuvar bekleyen 280 hastanın ihtiyacı karşılanabilirdi, diğer hastalar etkilenmezdi.","Her ünite üç hastaya verilebileceği için 900 hastanın ihtiyacı karşılanırdı."],
  cel=[None,"Bileşenlere ayırma sayesinde 300 ünite 550 hastaya yetmektedir; ayırma olmasaydı bu mümkün olmazdı.",
       "Bileşenlere ayrılmayan 300 ünite, hangi bileşene ihtiyaç duyulursa duyulsun en fazla 300 hastaya verilebilir; plazma ve pulcuk bekleyenler de etkilenir.",
       "Bir ünitenin üç hastaya yaraması, bileşenlere ayrılmasıyla mümkündür; varsayımda bu ayırma yapılamamaktadır."],
  coz="Tabloda toplam 280 + 150 + 120 = 550 hasta vardır. Bileşenlere ayırma yapıldığında 300 ünite; 300 alyuvar, 300 plazma ve 300 kan pulcuğu bileşeni verir ve 550 hastanın tamamına yeter. Ayırma yapılamasaydı her ünite tek hastaya gider; en fazla 300 hastaya yardım edilir ve en az 550 - 300 = 250 hasta beklemek zorunda kalırdı.")

t(tip="görüş değerlendirme",kalip="uzun şıklı",z="zor",
  k="Okulun münazara kulübünde 'Kan bağışı herkes için zorunlu olmalı mı?' sorusu tartışılıyor.\nİrem: Zorunlu olursa stoklar hiç azalmaz; bu yüzden zorunlu olmalı.\nOğuz: Bağış gönüllü olduğu için değerlidir; ayrıca her insan sağlık durumu nedeniyle bağış yapamaz.\nPınar: Gönüllülük korunmalı ama insanlar düzenli bağışa bilgilendirmeyle özendirilmeli.\nUmut: Kan bağışı gerekli değil; çünkü hastanelerde her zaman kan vardır.\n\n**Bu görüşlerle ilgili hangi değerlendirme en geçerlidir?**",
  s=["Oğuz ile Pınar'ın görüşleri, bağışın gönüllülüğe dayandığı ve herkesin bağışa uygun olmadığı bilgisiyle tutarlıdır; Pınar ayrıca stok sorununa uygulanabilir bir çözüm önerir.",
     "İrem'in görüşü en geçerlidir; çünkü zorunlu bağış, bağışa uygun olmayan kişiler de dâhil herkesin kan vermesini sağlayarak stok sorununu tamamen çözer.",
     "Umut'un görüşü en geçerlidir; çünkü hastanelerde kan bulunması, bağışçılara artık ihtiyaç olmadığını gösterir ve tartışmayı gereksiz kılar.",
     "Dört görüş de aynı derecede geçerlidir; çünkü tartışmada her öğrenci kendi düşüncesini söylemekte özgürdür ve görüşler kanıtla değerlendirilemez."],
  cel=[None,"Bağışa sağlık durumu uygun olmayanların kan vermesi onların sağlığını tehlikeye atar; ayrıca kan bağışı ülkemizde gönüllülüğe dayanır.",
       "Hastanelerdeki kan, gönüllülerin yaptığı bağışlardan gelir; bağış durursa stoklar kısa sürede tükenir.",
       "Görüş bildirmek herkesin hakkıdır, ancak görüşlerin geçerliliği bilimsel bilgilere ve kanıtlara göre değerlendirilebilir."],
  coz="Kan bağışı gönüllülük esasına dayanır ve yaş, kütle, sağlık durumu gibi koşullar nedeniyle herkes bağış yapamaz; Oğuz bunu doğru belirtmiştir. Pınar da gönüllülüğü korurken düzenli bağışı artırmak için bilgilendirme gibi uygulanabilir bir öneri sunmuştur. İrem'in önerisi uygun olmayan kişileri de bağışa zorlar; Umut ise hastanedeki kanın bağışçılardan geldiğini gözden kaçırır.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,s=ONC2,dogru="I ve III",
  k="Hayat bilgisi panosu için 'Dayanışma örnekleri' köşesi hazırlanıyor. Öğrenciler panoya asılmak üzere üç durum yazdı:\nI. Depremden sonra binlerce kişi, tanımadığı yaralılar için kan bağışı yapmak üzere sıraya girdi.\nII. Bir kişi, kan bağışı yaparsa kendisine para verileceğini duyunca bağış merkezine gitti.\nIII. Emekli öğretmen Hasan Bey, yıllardır her üç ayda bir düzenli olarak kan bağışı yapıyor.\n\n**Hangi durumlar panoya kan bağışıyla dayanışma örneği olarak asılabilir?**",
  cel=["II karşılık beklenerek yapılan bir davranıştır; ayrıca ülkemizde kan bağışına ücret ödenmez.",None,
       "II karşılık beklenen bir davranıştır; dayanışma örneği sayılmaz.","II dayanışma örneği değildir."],
  coz="Toplumsal dayanışma, insanların karşılık beklemeden birbirine destek olmasıdır. Depremden sonra tanımadığı yaralılar için bağış yapmak (I) ve yıllardır düzenli bağış yapmak (III) bu tanıma uyar. Para almak amacıyla bağışa gitmek (II) karşılık beklentisi taşır; üstelik kan bağışı ülkemizde ücretsiz ve gönüllüdür.")

t(tip='gözlem yorumlama',kalip='görselli',z='kolay',kurgu='KG8',g='P78',
  islev='Öğrenci kan torbalarının hangi koşulda tutulduğunu yalnız görselden alır.',
  k="Alyuvar torbaları bağıştan hastaya kadar 2-6 °C'ta tutulmalıdır. Isınan torba hastaya verilemez ve bağışçının emeği boşa gider. Bir eğitimde kan torbalarının taşınmasıyla ilgili üç durum gösteriliyor.\n\n**Hangi durumda bağışlanan kan kullanılamaz hâle gelebilir?**",
  s=['Yalnız L',
     'Yalnız K',
     'K ve M',
     'L ve M'],
  cel=[None,
       "K'de torbalar buz aküleriyle birlikte yalıtımlı kutuya konmaktadır; soğuk kalırlar.",
       'Soğutmalı kutu da buzdolabı da torbaları soğuk tutar; ikisi de uygun koşuldur.',
       "L uygun değildir ama M'de torbalar buzdolabına yerleştirilmektedir; bu doğru saklama biçimidir."],
  coz="L'de torbalar güneş alan bir arabanın koltuğunda, soğutucu olmadan durmaktadır; sıcaklıkları kısa sürede 6 °C'ı aşar. K'de buz aküleri bulunan yalıtımlı kutu, M'de buzdolabı torbaları soğuk tutar. Doğru taşıma ve saklama, bağışın hastaya ulaşması için bağışın kendisi kadar önemlidir.")

t(tip='karşılaştırma',kalip='grafikli',z='kolay',g='P33',
  k='Komşu iki şehrin kan merkezleri farklı yöntemler uyguluyor: A şehri yalnız stok çok azaldığında büyük bir kampanya yapıyor, B şehri ise her ay düzenli bağış günleri düzenliyor. İki şehirdeki stokun kaç gün yeteceği altı ay boyunca izlenip grafiğe aktarıldı.\n\n**Grafiğe göre hangi yorum doğrudur?**',
  s=['B şehrinde her ay yapılan bağış, stoku daha dengeli tutmuştur.',
     'A şehrinde stok, altı ayın tamamında B şehrinden yüksek kalmıştır.',
     'A şehrinde stok, kampanyadan sonraki aylarda sürekli artmıştır.',
     'B şehrinde stok, A şehrinin kampanya yaptığı ayda en aza inmiştir.'],
  cel=[None,
       "A şehrinde stok yalnız 3. ve 4. aylarda B'den yüksektir; 1, 2, 5 ve 6. aylarda daha düşüktür.",
       'A şehrinde stok 3. aydan sonra 6, 3 ve 1 güne düşmüştür.',
       'Kampanya 3. aydadır; B şehrinde o ay stok 6 gündür, yani en yüksek değerlerinden biridir.'],
  coz='Grafikte B şehrinde stok her ay 5-6 gün arasında kalmıştır. A şehrinde ise kampanya ayında stok 9 güne çıkmış, ardından kan bileşenleri sınırlı süre saklanabildiği ve kullanıldığı için 1 güne kadar düşmüştür. Düzenli bağış, ihtiyacın sürekli karşılanması açısından daha güvenlidir.')

t(tip='hipotez sınama',kalip='görselli',z='zor',g='P34',
  k="İlçe sağlık müdürlüğü, 'Kan bağışı konusunda bilgilendirme yapılan mahallelerde bağışçı sayısı artar.' hipotezini sınamak istedi. Nüfusları birbirine yakın dört mahallenin ikisinde ev ev bilgilendirme yapıldı, diğer ikisinde yapılmadı.\n\n**Tablodaki veriler bu hipotezi nasıl değerlendirmeye olanak verir?**",
  s=['Destekler; bilgilendirilen iki mahallede bağışçı 25 ve 30 kişi artmıştır, ötekiler neredeyse aynıdır.',
     'Çürütür; bilgilendirme yapılmayan B mahallesinde de bağışçı sayısı artmıştır.',
     'Sınanmasına izin vermez; mahallelerin nüfusları birbirinden çok farklıdır.',
     'Destekler; bilgilendirmeden önce en çok bağışçı A mahallesindedir.'],
  cel=[None,
       "B'deki artış yalnız 2 kişidir; A ve C'deki 30 ve 25 kişilik artışlarla karşılaştırıldığında önemsizdir.",
       'Mahallelerin 18-65 yaş nüfusları 4 900 ile 5 100 arasındadır; birbirine çok yakındır.',
       "Önceki ayda en çok bağışçının olduğu mahalle B'dir (42); ayrıca bu bilgi bilgilendirmenin etkisini göstermez."],
  coz="Hipotezi sınamak için bilgilendirme yapılan ve yapılmayan mahallelerdeki değişim karşılaştırılır. A'da 40'tan 70'e (+30), C'de 35'ten 60'a (+25) artış olmuştur; B'de yalnız +2, D'de -1 değişim vardır. Nüfusların birbirine yakın olması karşılaştırmayı adil kılar; veriler hipotezi destekler.")

t(tip="model-benzetme",kalip="bağlam",z="kolay",
  k="Nehir, kan bankasının işleyişini arkadaşlarına bir benzetmeyle anlatmak istiyor. Kan bankasında stokun, bağışlarla dolduğunu ve hastaların ihtiyacıyla boşaldığını; ayrıca bileşenlerin uzun süre saklanamadığını vurgulamak istiyor.\n\n**Nehir'in amacına en uygun benzetme hangisidir?**",
  s=["Musluktan sürekli su akan ve alttan da sürekli su kullanılan bir su deposu","İçine bir kez para atılıp yıllarca açılmayan bir kumbara",
     "Kitapların sonsuza kadar bozulmadan saklandığı bir kütüphane rafı","Bir kez doldurulup hiç kullanılmayan bir yangın tüpü"],
  cel=[None,"Kumbara bir kez dolup yıllarca beklemektedir; kan bankasında ise sürekli giriş ve çıkış vardır.",
       "Kan bileşenleri sınırsız saklanamaz; alyuvarlar yaklaşık 42 gün, kan pulcukları birkaç gün saklanabilir.",
       "Kan bankasındaki kan sürekli kullanılır ve yerine yenisinin gelmesi gerekir."],
  coz="Kan bankasına bağışlarla sürekli kan girer, hastaların ihtiyacıyla sürekli kan çıkar. Su deposu benzetmesi bu giriş-çıkış dengesini en iyi gösterir: musluk kapanırsa (bağış durursa) depo kısa sürede boşalır. Kumbara, kütüphane rafı ve yangın tüpü ise uzun süre değişmeden bekleyen sistemlerdir.")

t(tip="deney tasarımı",kalip="bağlam",z="zor",
  k="Elif, okulunda asılacak kan bağışı afişlerinin velilerin bağış yapma isteğini artırıp artırmadığını araştırmak istiyor. Okulda aynı sayıda öğrencisi bulunan iki bina var ve iki binadaki velilerle de bağış gününden önce anket yapılacak.\n\n**Elif'in araştırmasını geçerli kılacak en uygun plan hangisidir?**",
  s=["Afişleri yalnız bir binaya asmalı, iki binadaki velilere aynı anketi aynı zamanda uygulayıp sonuçları karşılaştırmalı.",
     "Afişleri iki binaya da asmalı, ardından yalnız bir binadaki velilere anket uygulamalı.",
     "Afişleri bir binaya asmalı, o binada ankette farklı, diğer binada farklı sorular sormalı.",
     "Hiç afiş asmadan iki binadaki velilere anket uygulamalı ve sonuca göre afişin etkili olduğuna karar vermeli."],
  cel=[None,"İki binaya da afiş asılırsa afiş olmayan bir karşılaştırma grubu kalmaz.",
       "Anketin soruları değiştirilirse sonuçlardaki fark afişten mi sorulardan mı kaynaklandığı anlaşılamaz.",
       "Afiş hiç kullanılmazsa afişin etkisi hakkında bilgi elde edilemez."],
  coz="Afişin etkisini anlamak için afiş olan ve olmayan iki grup karşılaştırılmalıdır. Bu nedenle afiş yalnız bir binaya asılır; anket soruları, uygulama zamanı ve öğrenci sayısı gibi diğer koşullar iki binada aynı tutulur. Böylece iki binanın sonuçları arasındaki fark afişe bağlanabilir.")

t(tip="olumsuz kök",kalip="görselli",z="kolay",g="P35",
  k="Bir sanat atölyesinde öğrenciler, kan bağışının toplumsal dayanışmaya katkısını anlatan dört sahne çizdi.\n\n**Çizimlerdeki sahnelerden hangisi kan bağışının toplumsal dayanışmaya katkısını gösteren bir durum <u>değildir</u>?**",
  s=["N","K","L","M"],
  cel=[None,"K'de insanlar afetten sonra tanımadıkları kişiler için bağışa gelmiştir; bu bir dayanışma örneğidir.",
       "L'de bağışlanan kan bir hastaya ulaşmıştır; dayanışmanın sonucunu gösterir.",
       "M'de öğrenciler bağış kampanyasına bilgilendirme yaparak destek olmaktadır."],
  coz="Toplumsal dayanışma, insanların karşılık beklemeden birbirine destek olmasıdır. K'de afetten sonra bağış kuyruğu, L'de bağışlanan kanın bir hastaya verilmesi, M'de öğrencilerin bağış kampanyasını tanıtması dayanışmayı gösterir. N'de kişi kan sıkıntısı haberini duyduğu hâlde ilgisiz kalmaktadır; bu sahne dayanışmaya katkı göstermez.")

t(tip='neden-sonuç',kalip='bağlam',z='orta',kurgu='KG17',
  k='Bir ilçede her hafta yapılan bağış sayısı değişmemiş, saklama süresi dolduğu için atılan hiçbir alyuvar torbası olmamıştır. Buna karşın alyuvar stoku her hafta biraz daha azalmaktadır.\n\n**Stoktaki azalmayı hangisi açıklar?**',
  s=['Hastalara bir haftada verilen kanın bağışlanandan çok olması',
     'Bağışçıların vücudunun verdikleri kanı yenileyememesi',
     'Kanın bileşenlerine ayrılırken alyuvarların yok olması',
     'Bağışçıların bağıştan sonra yeterince dinlenmemesi'],
  cel=[None,
       'Vücut kanı yeniler; ayrıca bağış sayısının değişmediği verilmiştir, sorun bağışçılarda değildir.',
       'Bileşenlere ayırma alyuvarları yok etmez, ayrı torbada toplar.',
       'Dinlenmemek bağışçının sağlığını etkiler; merkezdeki torba sayısını değiştirmez.'],
  coz='Stok, giren ve çıkan kanın farkına bağlıdır. Giren miktar aynıdır ve süresi dolup atılan torba yoktur. O hâlde çıkan, yani hastalara verilen kan artmış ve gelen kanı geçmiştir. Stokun korunması için ihtiyaç arttığında bağışçı sayısının da artması gerekir.')

t(tip='mantıksal çelişki',kalip='bağlam',z='zor',
  k="Sınıf tartışmasında Tolga şu iki cümleyi söylüyor:\n1. 'Kan üretilemediği için hastaların yaşamı tamamen bağışçılara bağlıdır.'\n2. 'Yine de benim bağış yapmama gerek yok; nasılsa başkaları bağış yapar.'\n\n**Tolga'nın görüşündeki çelişki hangisidir?**",
  s=['Bağışı hayati sayarken bu sorumluluğu başkalarına bırakması',
     'Kanın üretilemediğini söylerken üretilebildiğini de savunması',
     'Bağışın afette gerektiğini söylerken her gün gerektiğini savunması',
     'Bağışın zorunlu olduğunu söylerken gönüllü olduğunu savunması'],
  cel=[None,
       'Tolga kanın üretilebildiğini söylememiştir; birinci cümlesinde üretilemediğini belirtmiştir.',
       'Tolga afetlerden ya da bağışın sıklığından söz etmemiştir.',
       'Tolga bağışın zorunlu olduğunu söylememiştir.'],
  coz="Tolga birinci cümlede kanın üretilemediğini ve hastaların bağışçılara bağlı olduğunu kabul eder. İkinci cümlede ise sorumluluğu başkalarına bırakır. Herkes aynı şekilde düşünürse kimse bağış yapmaz; bu da Tolga'nın birinci cümlede kabul ettiği gerçekle çelişir.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P36",
  k="Dört gönüllü aynı sabah saat 10.00'da kan bağışı yapmak üzere randevu aldı. Çizimde gönüllülerin o sabah erken saatteki durumları gösterilmiştir.\n\n**Hangi gönüllü bağış için en uygun şekilde hazırlanmıştır?**",
  s=["K","L","M","N"],
  cel=[None,"L ateşli ve hastadır; hasta kişiden kan alınmaz, iyileşmesi beklenir.",
       "M gece uyumamıştır; yorgun ve uykusuz kişilerde bağış sırasında baş dönmesi görülebilir.",
       "N kahvaltı yapmadan çıkmıştır; aç karnına bağış yapmak baş dönmesine yol açabilir."],
  coz="Bağış öncesinde dinlenmiş olmak, kahvaltı yapmak ve su içmek önerilir. K hem dinlenmiş hem de kahvaltısını yapıp su içmiştir. L hastadır, M uykusuzdur, N ise aç karnına yola çıkmıştır; bu kişilerin bağış sırasında ya da sonrasında sağlık sorunları yaşama olasılığı yüksektir.")

t(tip="veri yorumlama",kalip="öncüllü",z="zor",g="P37",sira=True,s=ONC,dogru="I ve II",
  k="Belediyenin düzenlediği bağış gününün sonuçları tabloda verilmiştir. Gazete muhabiri tabloya bakarak üç yorum yaptı:\nI. Başvuranların %70'i bağış yapmıştır.\nII. Uygun bulunmamanın en sık nedeni, son bağıştan yeterli süre geçmemesidir.\nIII. Uygun bulunmayan kişilerin hiçbiri ileride bağış yapamaz.\n\n**Muhabirin yorumlarından hangileri tabloya göre doğrudur?**",
  cel=["II de doğrudur; 15, ret nedenleri arasında en büyük sayıdır.",None,
       "III yanlıştır; süre doldurulduğunda ya da hastalık geçtiğinde bu kişiler bağış yapabilir.",
       "III yanlıştır; ret nedenlerinin çoğu geçicidir."],
  coz="84 ÷ 120 = 0,70 olduğundan başvuranların %70'i bağış yapmıştır (I doğru). Ret nedenleri 12, 15 ve 9 kişidir; en büyük sayı 15 ile 'son bağıştan yeterli süre geçmemesi'dir (II doğru). Bu kişiler gereken süre dolunca, ateşli olanlar da iyileşince bağış yapabilir; bu nedenle III yanlıştır.")

O=[]
def o(**k): O.append(k)

o(tip='veri yorumlama',z='kolay',g='P38',
  k='Şehir hastanesinin kan bankası, bir hafta boyunca her gün sonunda elindeki alyuvar stokunu kaydetti. Hastane, stok 400 ünitenin altına indiğinde bağışçılara kısa mesajla çağrı yapıyor.',
  p=[('Bağışçılara çağrı yapılması gereken günleri, grafikteki değerlerle gerekçelendirerek yazınız.',
      '4, 5 ve 6. günlerde; çünkü bu günlerde stok 360, 310 ve 340 ünite ile kritik seviye olan 400 ünitenin altındadır.',
      3,
      'Günleri doğru yazıp değerleri karşılaştırmayan öğrenciye 2 puan; yalnız en düşük günü (5. gün) yazana 1 puan verilir.'),
     ('6. ve 7. günlerde stokun yeniden artmasının en olası nedenini açıklayınız.',
      'Yapılan çağrıya yanıt veren gönüllüler bağış yapmış, gelen kan günlük kullanımdan fazla olduğu için stok artmıştır.',
      3,
      "Yalnız 'bağış yapıldı' yazıp bağış miktarının kullanımı aşması gerektiğini belirtmeyen öğrenciye 2 puan verilir."),
     ('Stokun kritik seviyenin altına hiç düşmemesi için kan bankasına bir öneri yazınız ve önerinizin toplumsal dayanışmayla ilişkisini belirtiniz.',
      'Örnek: Düzenli bağışçılardan oluşan bir liste oluşturulup her gün belirli sayıda kişi randevuyla çağrılabilir. Böylece hastaların ihtiyacı, karşılık beklemeden düzenli bağış yapan gönüllülerin desteğiyle sürekli karşılanır.',
      4,
      "Uygulanabilir öneriyi yazıp dayanışmayla ilişkisini kurmayan öğrenciye 2 puan verilir; 'stok artırılmalı' gibi yöntem içermeyen yanıta puan verilmez.")])

o(tip='karar-tercih',z='orta',kurgu='KG8',g='P77',
  islev='Öğrenci önerilerin uygulanışını ve beklenen sonuçlarını yalnız görselden alır.',
  k='Bir belediye meclisi, ilçede kan bağışını yıl boyunca sürecek biçimde artırmak istiyor. Meclise sunulan üç öneri tabloda verilmiştir. Kan bağışının temel ilkeleri gönüllülük ve karşılık beklememektir.',
  p=[('Bağışın temel ilkeleriyle çelişen öneriyi nedeniyle birlikte yazınız.',
      'A önerisi; bağış yapana para verilmesi, bağışın karşılık beklemeden yapılması ilkesiyle çelişir.',
      3,
      "A'yı seçip hangi ilkeyle çeliştiğini yazmayan cevap 1 puan alır."),
     ('B ve C önerilerinde beklenen bağışçıların kaçta kaçının düzenli bağışçı olacağını hesaplayarak karşılaştırınız.',
      "B: 120/180 = 2/3. C: 30/300 = 1/10. B'de gelenlerin büyük bölümü, C'de çok azı düzenli bağışçı olur.",
      3,
      'Bir oranı doğru hesaplayan cevap 1 puan; iki oranı bulup karşılaştırma yapmayan cevap 2 puan alır.'),
     ('Meclisin amacına en uygun öneriyi, kanın saklanma süresini de kullanarak gerekçelendiriniz.',
      'B önerisi uygundur. Kan bileşenleri sınırlı süre saklanabildiği için yılda bir kez toplanan çok kan yıl boyu yetmez; her ay gelen araç ve düzenli bağışçılar ihtiyacı sürekli karşılar.',
      4,
      "B'yi yalnız oranla gerekçelendirip saklama süresine değinmeyen cevap 2 puan; gerekçesiz B diyen cevap 1 puan alır.")])

o(tip='görüş değerlendirme',z='orta',kurgu='KG18',
  k="'Kan stoku azaldığında kan önce kime verilmeli?' sorusunu tartışan iki öğrencinin görüşü şöyledir:\n1. görüş: 'Daha önce kan bağışlayanlara öncelik verilmeli. Böylece insanlar bağışa özenir.'\n2. görüş: 'Bağış yapıp yapmadığına bakılmadan, durumu en acil olan hastaya verilmeli.'",
  p=[('Her iki görüşün dayandığı gerekçeyi birer cümleyle yazınız.',
      '1. görüş, önceliğin insanları bağışa özendireceğini; 2. görüş, kanın en çok ihtiyacı olana ulaşması gerektiğini savunur.',
      3,
      'Bir görüşün gerekçesini doğru yazan cevap 1 puan; iki görüşü yalnız tekrar edip gerekçe belirtmeyen cevap 1 puan alır.'),
     ('Kan bağışı yapması mümkün olmayan iki grup insanı düşünerek 1. görüşün yol açacağı haksızlığı açıklayınız.',
      "18 yaşından küçükler, kütlesi 50 kg'ın altında olanlar ya da hastalığı nedeniyle bağış yapamayanlar, istedikleri hâlde bağış yapamadıkları için sıranın sonuna kalır; oysa kana ihtiyaçları olabilir.",
      4,
      'Yalnız bir grup yazıp haksızlığı açıklayan cevap 3 puan; iki grubu yazıp haksızlığı açıklamayan cevap 2 puan alır.'),
     ('İnsanları bağışa özendirirken gönüllülüğü de koruyan bir öneri yazınız.',
      'Örnek: Düzenli bağışçılara teşekkür mesajı ve randevu hatırlatması göndermek; okullarda velilere bağışın güvenli olduğunu anlatan toplantılar yapmak.',
      3,
      'Özendiren ama para, ödül ya da zorlama içeren öneri 1 puan alır.')])

o(tip='süreç sıralama',z='kolay',g='P41',
  k='Kızılay gönüllüsü Tuba Hanım, öğrencilere kan bağışı sürecini anlatmak için dört aşamayı gösteren çizimler hazırladı; ancak çizimleri karışık sıraya koydu.',
  p=[('Çizimleri bağış sürecindeki doğru sıraya koyunuz.',
      'M (ön muayene) → L (kan alma) → K (laboratuvar testleri) → N (hastaya nakil)',
      4,
      "Yalnız M ile L'nin ya da K ile N'nin yeri karışmışsa 2 puan; dört aşamadan yalnız ilkini ve sonuncusunu doğru yazan öğrenciye 1 puan verilir."),
     ('M aşamasının neden kan alınmadan önce yapıldığını açıklayınız.',
      'Ön muayenede kişinin tansiyonu, kan değeri gibi durumları kontrol edilir. Böylece bağışın bağışçının sağlığına zarar vermeyeceğinden emin olunur.',
      3,
      "'Kontrol için' gibi kimin sağlığının korunduğunu belirtmeyen yanıta 1 puan verilir."),
     ('K aşaması atlanıp kan doğrudan N aşamasına gönderilseydi hastada oluşabilecek sorunu nedeniyle açıklayınız.',
      'Kanın bulaşıcı hastalık taşıyıp taşımadığı ve kan grubu belirlenmemiş olurdu; alıcı hasta zarar görebilirdi.',
      3,
      "Yalnız 'tehlikeli olur' yazıp hastanın neden zarar göreceğini açıklamayan öğrenciye 1 puan verilir.")])

o(tip='neden-sonuç',z='zor',g='P42',
  k='Hafta sonu nöbetini devralan hastane yöneticisine, kan bankasındaki üç kan bileşeninin stok durumunu, günlük ihtiyacını ve en uzun saklama sürelerini gösteren bir tablo sunuldu.',
  p=[('Yeni bağış yapılmazsa her bileşenin stokunun kaç gün yeteceğini hesaplayarak ilk tükenecek bileşeni yazınız.',
      'Alyuvar: 600 ÷ 100 = 6 gün; kan pulcuğu: 40 ÷ 10 = 4 gün; plazma: 900 ÷ 60 = 15 gün. İlk önce kan pulcuğu tükenir.',
      4,
      'Üç bölmeden ikisini doğru yapıp sonucu doğru yazan öğrenciye 3 puan; yalnız en küçük stok değerine (40) bakarak pulcuk diyen öğrenciye 1 puan verilir.'),
     ("Hastane yöneticisi 'Pulcuk stokunu 200 üniteye çıkarırsak bir sorun kalmaz.' diyor. Bu görüşü tablodaki bir veriye dayanarak değerlendiriniz.",
      'Görüş doğru değildir. Kan pulcukları en çok 5 gün saklanabilir; günde 10 ünite kullanıldığında 5 günde yalnız 50 ünite kullanılır, kalan 150 ünitenin süresi dolar ve kullanılamaz.',
      3,
      'Saklama süresine değinip hesap yapmayan öğrenciye 2 puan verilir.'),
     ('Tablodaki verilere dayanarak düzenli ve sürekli bağışın neden önemli olduğunu toplumsal dayanışma açısından açıklayınız.',
      'Kan bileşenleri sınırlı süre saklanabildiği ve her gün kullanıldığı için stok bir kerede biriktirilemez. Hastaların ihtiyacı ancak toplumdaki gönüllülerin düzenli ve sürekli bağışıyla karşılanabilir; bu da insanların birbirine sürekli destek olması, yani dayanışma demektir.',
      3,
      'Saklama süresi ya da sürekli kullanım gerekçelerinden yalnız birini yazıp dayanışmaya bağlamayan öğrenciye 2 puan verilir.')])

o(tip="mantıksal temellendirme",z="orta",g="P43",
  k="Münazaraya hazırlanan bir grup, kan bağışı hakkında dört gerekçe kartı yazdı. Öğretmen kartlardan bazılarının mantıklı bir dayanağı olmadığını söyledi.",
  p=[("Kartları 'bilimsel bir dayanağı olan' ve 'dayanağı zayıf olan' olarak iki gruba ayırınız.",
      "Dayanağı olan: L ve M. Dayanağı zayıf olan: K ve N.",4,
      "L ve M'yi doğru gruba koyup K ya da N'den birini yanlış gruplayan öğrenciye 3 puan; yalnız N'yi dayanağı zayıf olarak bulan öğrenciye 1 puan verilir."),
     ("N kartındaki gerekçenin neden zayıf olduğunu açıklayınız.",
      "Bir kişinin kendisinin kan nakline ihtiyaç duymamış olması, başkalarının da ihtiyaç duymayacağını göstermez. Kişisel deneyim tüm toplum için genelleme yapmaya yetmez; her gün birçok hasta kana ihtiyaç duyar.",3,
      "Yalnız 'yanlış' yazıp kişisel deneyimden genelleme yapıldığını açıklamayan öğrenciye 1 puan verilir."),
     ("K kartını bilimsel bir dayanakla yeniden yazınız.",
      "Örnek: 'Kan bağışı yapmalıyız; çünkü bir ünite kan bileşenlerine ayrılarak birden fazla hastanın tedavisinde kullanılabilir.'",3,
      "Gerekçe kan bağışıyla ilgili doğru bir bilgiye dayanıyor ama 'çünkü' bağlantısı kurulmamışsa 2 puan verilir; yine başkasını örnek gösteren gerekçeye puan verilmez.")])

o(tip='veri yorumlama',z='orta',g='P44',
  k='Bir il kan merkezinin bir yılda mevsimlere göre topladığı kan miktarı grafikte verilmiştir. Grafikteki yatay çizgi, ilin bir mevsimdeki ihtiyacını (2 200 ünite) gösterir.',
  p=[('İhtiyacın karşılanamadığı mevsimi ve eksik kan miktarını bulunuz.',
      'Yaz mevsiminde. 2 200 - 1 500 = 700 ünite eksik kalmıştır.',
      3,
      'Mevsimi doğru bulup eksiği hesaplamayan öğrenciye 2 puan verilir.'),
     ('Yaz aylarında bağışın azalmasının iki olası nedenini yazınız.',
      'Örnek: İnsanların tatile gitmesi ve şehir dışında olması; okulların kapalı olması nedeniyle okul ve üniversitelerdeki bağış etkinliklerinin yapılamaması; sıcak havada insanların bağış merkezlerine gitmek istememesi.',
      3,
      'Bir uygun neden yazan öğrenciye 2 puan verilir.'),
     ('Diğer mevsimlerdeki fazla kanın yaza saklanarak bu sorunun çözülüp çözülemeyeceğini değerlendiriniz ve uygulanabilir bir çözüm önerisi yazınız.',
      'Çözülemez; alyuvarlar yaklaşık 42 gün, kan pulcukları birkaç gün saklanabilir, bu nedenle ilkbahardaki fazla yaza yetmez. Öneri: Yaz başında tatil bölgelerine mobil bağış araçları gönderilmesi ve düzenli bağışçılara yaz randevusu verilmesi.',
      4,
      'Değerlendirmeyi saklama süresine dayandırıp öneri yazmayan öğrenciye 2 puan; yalnız öneri yazana 2 puan verilir.')])

o(tip='geçerli fikir oluşturma',z='orta',g='P45',
  k="Büyük bir depremin ertesi günü çekilen bir fotoğraf, gazetelerde 'Bir milletin nabzı' başlığıyla yayımlandı.",
  p=[('Fotoğraftaki iki ayrıntıyı kullanarak kan bağışının toplumsal dayanışma açısından önemini açıklayınız.',
      'Farklı yaş ve meslekten insanlar, tanımadıkları yaralılar için karşılık beklemeden uzun bir kuyrukta beklemektedir. Gönüllüler de kuyruktakilere su dağıtarak destek olmaktadır; toplum zor bir anda birlikte hareket etmektedir.',
      4,
      'Tek bir ayrıntıyı dayanışmayla ilişkilendiren öğrenciye 2 puan; ayrıntıları yazıp dayanışmayla ilişkilendirmeyen öğrenciye 1 puan verilir.'),
     ("Bir öğrenci 'Afet olunca herkes zaten bağış yapıyor; diğer zamanlarda bağışa gerek yok.' diyor. Bu görüşe katılıp katılmadığınızı bilimsel bir gerekçeyle yazınız.",
      'Katılmıyorum. Kan bileşenleri sınırlı süre saklanabilir; afette toplanan kan birkaç hafta içinde kullanılır ya da süresi dolar. Ayrıca ameliyat, kanser tedavisi ve doğum gibi nedenlerle her gün kana ihtiyaç vardır.',
      3,
      "Katılmadığını belirtip yalnız 'her gün ihtiyaç var' diyen ve saklama süresine değinmeyen öğrenciye 2 puan verilir."),
     ('18 yaşından küçük bir öğrencinin kan bağışı yoluyla toplumsal dayanışmaya nasıl katkı verebileceğine iki örnek yazınız.',
      'Örnek: Ailesini ve çevresini bağışa özendirebilir; okulda bağış günü için bilgilendirme broşürü hazırlayabilir; bağış alanında ikram ve yönlendirme gibi görevlerde gönüllü olabilir.',
      3,
      'Bir uygun örnek yazan öğrenciye 2 puan verilir; öğrencinin kendisinin bağış yapmasını öneren yanıta puan verilmez.')])

o(tip='kampanya tasarımı',z='zor',g='P46',
  k='Okul meclisi, okulda düzenlenecek kan bağışı günü için bir afiş taslağı hazırladı. Fen bilimleri öğretmeni, afişte yanlış ve eksik bilgiler olduğunu söyledi.',
  p=[('Afişteki iki yanlış bilgiyi bulunuz ve nedenini açıklayınız.',
      "'Kan bağışı yapan herkes bir daha hiç hastalanmaz.' yanlıştır; bağış, kişiyi hastalıklardan korumaz. 'Okulumuzun tüm öğrencileri bağış yapabilir.' yanlıştır; bağış için 18 yaşını doldurmuş ve en az 50 kg olmak gerekir.",
      4,
      'İki yanlışı bulup yalnız birinin nedenini açıklayan öğrenciye 3 puan; nedenleri yazmadan iki yanlışı bulan öğrenciye 2 puan verilir.'),
     ('Afişin üst satırındaki iki kutuyu bilimsel olarak doğru bilgilerle yeniden yazınız.',
      'Neden?: Kan üretilemez; bir ünite kan bileşenlerine ayrılarak birden fazla hastanın yaşamını kurtarabilir. Kimler?: 18-65 yaş arasındaki, en az 50 kg olan sağlıklı velilerimiz ve öğretmenlerimiz.',
      3,
      'Bir kutuyu doğru yazan öğrenciye 2 puan verilir.'),
     ('Afişe, bağışa gelmekten çekinen kişilerin bir kaygısını gideren yeni bir kutu tasarlayınız (kutu başlığı ve metni).',
      "Örnek başlık: 'Güvenli mi?' Metin: 'Bağışta her seferinde yeni ve steril, tek kullanımlık set kullanılır; hastalık bulaşmaz. Bağış yaklaşık 10 dakika sürer.'",
      3,
      'Başlık ve metin yazılmış ama metin bir kaygıyı bilimsel bilgiyle gidermiyorsa 1 puan verilir.')])

o(tip='hata bulma',z='kolay',g='P47',
  k='Yerel bir gazete, bir okulun spor salonunda düzenlenen kan bağışı gününü haberleştirdi. Habere eklenen çizimde dört kişi işaretlenmiştir.',
  p=[('Durumu kan bağışı kurallarına uygun olmayan iki kişinin işaretini yazınız.',
      'Üçgenle gösterilen çocuk ve daireyle gösterilen koşarak çıkan adam.',
      4,
      'Bir kişiyi doğru bulan öğrenciye 2 puan verilir; uygun davranışı yanlış olarak işaretleyen her seçim için 1 puan düşülür.'),
     ('Belirlediğiniz her durumun neden uygun olmadığını açıklayınız.',
      'Çocuk 18 yaşından küçük olduğu için bağış yapamaz. Koşarak çıkan adam bağıştan sonra dinlenmemiş ve sıvı almamıştır; başı dönebilir ya da bayılabilir.',
      4,
      "Yaş sınırını açıklayıp dinlenmeme sonucunu (baş dönmesi) yazmayan öğrenciye 3 puan; yalnız 'kurala aykırı' yazan yanıta puan verilmez."),
     ('Yıldızla gösterilen hemşirenin davranışının bağışçılara hangi konuda güven verdiğini açıklayınız.',
      'Hemşire yeni ve kapalı steril paketi bağışçının önünde açmaktadır; bu, iğne ve setlerin tek kullanımlık olduğunu ve bağışta hastalık bulaşmayacağını gösterir.',
      2,
      'Steril set ile hastalık bulaşmaması arasında ilişki kurmayan yanıta 1 puan verilir.')])

o(tip='tanılayıcı akış',z='zor',g='P48',
  k='Bağış merkezi, başvuran kişilerin uygunluğunu kontrol etmek için bir akış şeması hazırladı. Bu hafta başvuran üç kişi şunlardır:\nCan Bey: 40 yaşında, 85 kg, sağlıklı, 30 gün önce kan bağışı yapmış.\nNur Hanım: 66 yaşında, 70 kg, sağlıklı, hiç bağış yapmamış.\nEce Hanım: 25 yaşında, 58 kg, o gün ateşli, hiç bağış yapmamış.',
  p=[('Üç kişinin akış şemasında hangi sorudan çıktığını ve sonucunu yazınız.',
      "Nur Hanım 1. sorudan (yaş 65'in üzerinde) 'Bugün bağış yapamaz' kutusuna gider. Ece Hanım 3. sorudan (o gün sağlıklı değil) çıkar. Can Bey üç soruya da 'Evet' yanıtı verdiği için şemaya göre 'Bağış yapabilir' kutusuna ulaşır.",
      3,
      "Can Bey'in şemaya göre 'Bağış yapabilir' kutusuna ulaştığını göremeyip onu da 'yapamaz' olarak yazan öğrenciye 2 puan verilir."),
     ("Can Bey'in gerçekte bağış yapamaması gerekir. Şemadaki eksikliği bulunuz ve şemaya eklenmesi gereken soruyu yazınız.",
      "Şemada iki bağış arasındaki süre sorulmamıştır. Eklenecek soru: 'Son bağıştan bu yana yeterli süre (erkeklerde en az 90 gün, kadınlarda en az 120 gün) geçti mi?' Can Bey'in son bağışından yalnız 30 gün geçmiştir.",
      4,
      "Eksikliği bulup soruyu süreleriyle yazmayan öğrenciye 3 puan; yalnız 'Can Bey yakın zamanda bağış yapmış' yazana 2 puan verilir."),
     ("Ece Hanım ile Nur Hanım'ın bağış yapamama nedenlerini, hangisinin ileride bağış yapabileceğini belirterek karşılaştırınız.",
      "Ece Hanım'ın engeli geçicidir; iyileştiğinde bağış yapabilir. Nur Hanım'ın engeli ise yaş sınırıdır ve zamanla ortadan kalkmaz.",
      3,
      'Doğru kişiyi seçip nedeni geçici/kalıcı olarak açıklamayan öğrenciye 1 puan verilir.')])

o(tip='tartışma tasarımı',z='zor',
  k="Fen bilimleri öğretmeni, 'Kan bağışının toplumsal dayanışma açısından önemi' konusunu altı şapka düşünme tekniğiyle tartışmak üzere sınıfı altı kişilik gruplara ayırdı. Her grup kendi tartışma planını hazırlayacak.",
  p=[('Tartışmada her şapkanın görevine uygun birer soru yazınız (beyaz, kırmızı, siyah, sarı, yeşil, mavi).',
      "Örnek: Beyaz: 'Ülkemizde günde kaç ünite kana ihtiyaç duyuluyor?' Kırmızı: 'Kan bekleyen bir hastayı düşününce neler hissediyorsun?' Siyah: 'Bağışta hangi riskler olabilir?' Sarı: 'Kan bağışı topluma ne kazandırır?' Yeşil: 'Okulumuzda bağışı artırmak için neler yapabiliriz?' Mavi: 'Tartışmayı nasıl özetleyip karara bağlarız?'",
      6,
      'Kırmızı şapkaya bilgi sorusu ya da beyaz şapkaya duygu sorusu yazmak gibi karışıklıklarda o soru puanlanmaz; altı sorudan dördünü şapkasına uygun yazan öğrenciye 4 puan verilir.'),
     ('Beyaz şapkanın sorusuna yanıt bulmak için hangi güvenilir kaynaklardan yararlanılabileceğini yazınız.',
      "Kızılay'ın ve Sağlık Bakanlığının resmî internet siteleri, ders kitabı, kan merkezinde çalışan bir sağlık personeliyle görüşme.",
      2,
      'Bir güvenilir kaynak yazan öğrenciye 1 puan verilir; doğrulanmamış sosyal medya paylaşımı kaynak olarak kabul edilmez.'),
     ('Grubun ortak bir karara varması için mavi şapkanın yapacağı iki işi yazınız.',
      'Mavi şapka tartışmayı yönetir, söylenenleri özetler ve grubun ulaştığı sonucu, örneğin bir eylem planı olarak, ortaya koyar.',
      2,
      "Yalnız 'yönetir' yazıp özetleme ve karar verme görevlerini belirtmeyen öğrenciye 1 puan verilir.")])

o(tip='araştırma tasarımı',z='zor',
  k='Arda ve Defne, mahallelerindeki yetişkinlerin kan bağışı yapmama nedenlerini öğrenip bir bilgilendirme broşürü hazırlamak istiyor.',
  p=[("Arda ve Defne'nin bu bilgiyi toplamak için kullanabileceği bir yöntemi ve bu yöntemde soracakları üç soruyu yazınız.",
      "Yöntem: Mahalledeki yetişkinlere anket uygulamak. Örnek sorular: 'Daha önce kan bağışı yaptınız mı?', 'Bağış yapmıyorsanız nedeni nedir? (iğne korkusu, hastalık kapma kaygısı, zaman, bilgi eksikliği, sağlık durumu)', 'En yakın bağış noktasını biliyor musunuz?'",
      4,
      'Yöntemi yazıp yalnız bir ya da iki uygun soru yazan öğrenciye 2 puan verilir.'),
     ('Sonuçların mahalledeki yetişkinleri temsil etmesi için ankete katılanların nasıl seçilmesi gerektiğini açıklayınız.',
      'Yalnız aile ve yakın akrabalara değil, mahalledeki farklı yaş gruplarından, kadın ve erkek, yeterli sayıda (örneğin en az 50) yetişkine uygulanmalıdır.',
      3,
      "Yalnız 'çok kişiye sorulmalı' yazıp kişilerin çeşitliliğine değinmeyen öğrenciye 1 puan verilir."),
     ("Ankette en sık neden 'Hastalık bulaşmasından korkuyorum.' çıkarsa broşüre konması gereken bilgiyi gerekçesiyle yazınız.",
      'Bağışta her seferinde yeni, steril ve tek kullanımlık iğne ve set kullanıldığı, bu nedenle bağışçıya hastalık bulaşmadığı bilgisi.',
      3,
      'Kaygıyı giderecek bilgiyi gerekçesiz yazan öğrenciye 2 puan verilir.')])

o(tip='örnek olay',z='orta',
  k="Ameliyat olacak 12 yaşındaki Berk için hastane, ailesinden aynı kan grubundan bağışçı bulmasını istedi. Berk'in annesi sosyal medyada bir çağrı yayımladı. Ertesi gün, aileyi hiç tanımayan 20 kişi hastaneye gelip bağış yaptı. Berk'in ameliyatı başarıyla geçti; kullanılmayan kan, kan bankasında diğer hastalar için ayrıldı.",
  p=[('Bu olayda toplumsal dayanışmayı gösteren iki davranışı yazınız.',
      'Aileyi tanımayan 20 kişinin karşılık beklemeden bağış yapması; çağrıyı gören insanların hemen harekete geçmesi; kullanılmayan kanın diğer hastalar için bankada tutulması.',
      3,
      'Bir davranışı dayanışmayla ilişkilendiren öğrenciye 2 puan verilir.'),
     ("Berk için yapılan bağışın, Berk'ten başka hastalara da yarar sağlamasının iki nedenini açıklayınız.",
      'Kullanılmayan kan kan bankasında diğer hastalara ayrılmıştır. Ayrıca her ünite kan alyuvar, plazma ve kan pulcuğu olarak bileşenlerine ayrılıp farklı hastalarda kullanılabilir.',
      4,
      'Bir nedeni açıklayan öğrenciye 2 puan verilir.'),
     ("Berk'in ailesinin acil çağrı yapmak zorunda kalmasını önleyecek durumu, düzenli bağışla ilişkilendirerek açıklayınız.",
      'Kan bankasında yeterli kan olsaydı acil çağrıya gerek kalmazdı. Düzenli bağış stoku sürekli besler; hastalar ve aileleri acil anda bağışçı aramak zorunda kalmaz.',
      3,
      "Yalnız 'bankada kan olsaydı' yazıp bunun düzenli bağışla sağlanacağını belirtmeyen cevap 1 puan alır.")])

o(tip="mantıksal çelişki",z="orta",
  k="Bir okurun gazeteye gönderdiği mektuptan bir bölüm:\n'Kan bağışı çok önemlidir; çünkü kan yapay olarak üretilemez ve hastalar bağışçılara muhtaçtır. Ancak bağış yapan kişinin kanı bir daha yenilenmediği için ben bağış yapmıyorum. Zaten bağışlanan kan aylarca saklanabildiğinden yılda bir kampanya yapılması yeterlidir.'",
  p=[("Mektuptaki bilimsel olarak doğru bilgiyi yazınız.",
      "Kan yapay olarak üretilemez; hastalar bağışlanan kana ihtiyaç duyar.",2,
      "Doğru bilgiyi yanlışlarla birlikte yazan öğrenciye 1 puan verilir."),
     ("Mektuptaki iki yanlış bilgiyi bulunuz ve doğrusunu yazınız.",
      "1. 'Bağış yapan kişinin kanı bir daha yenilenmez.' Doğrusu: Vücut, kanın sıvı kısmını birkaç günde, alyuvarları birkaç haftada yeniler. 2. 'Bağışlanan kan aylarca saklanabilir.' Doğrusu: Alyuvarlar yaklaşık 42 gün, kan pulcukları yalnız birkaç gün saklanabilir.",4,
      "Her yanlışı doğrusuyla yazan öğrenciye 2 puan; doğrusunu yazmadan yanlışı bulana 1 puan verilir."),
     ("Mektubun yazarının görüşleri arasındaki çelişkiyi açıklayınız.",
      "Yazar, hastaların bağışçılara muhtaç olduğunu kabul ettiği hâlde kendisi bağış yapmamakta ve yılda bir kampanyanın yeterli olduğunu söylemektedir. Hastaların ihtiyacı her gün olduğuna göre yılda bir kez toplanan kan bu ihtiyacı karşılayamaz.",4,
      "Çelişkinin yalnız bir yönünü (kendisinin bağış yapmaması ya da kampanya sıklığı) açıklayan öğrenciye 2 puan verilir.")])
