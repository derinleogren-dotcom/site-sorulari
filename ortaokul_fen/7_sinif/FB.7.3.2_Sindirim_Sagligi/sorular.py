KOD="FB.7.3.2"; AD="Sindirim sisteminin sağlığı için yapılması gerekenler konusunda bilgi toplayabilme"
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
        n=len(gunler); m=len(satir); ax.set_xlim(-4.2,n+.05); ax.set_ylim(-.2,m+1); ax.axis("off")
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

_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed beside the object with a thin dark-grey leader line whose end touches it; use each symbol only once."

_cubuk0=cubuk
def cubuk(*a,adim=None,**k):
    """adim verilirse düşey eksen tam sayı aralıklarla çizilir"""
    f0,gen=_cubuk0(*a,**k)
    if adim is None: return (f0,gen)
    def f(ax):
        f0(ax); lo,hi=ax.get_ylim(); ax.set_yticks(range(int(lo),int(hi)+1,adim))
    return (f,gen)
def lif_grafigi():
    """Ekseni 49'dan başlayan yanıltıcı paylaşım grafiği (P63)."""
    def f(ax):
        ax.bar(["Ürünü\nkullanmayanlar","Ürünü\nkullananlar"],[50,52],color=["#b0bec5","#43a047"],ec="k",width=.55)
        ax.set_ylim(49,52.6); ax.set_yticks([49,50,51,52]); ax.set_ylabel("Bağırsakları düzenli\nçalışanlar (%)")
        ax.set_title("LİFMAX FARKI ORTADA!",fontsize=11,weight="bold",color="#1b5e20"); ax.spines[["top","right"]].set_visible(False)
    return (f,(4.6,3.2))
def etiket(satir,gen=(4.6,1.9)):
    """Ambalaj etiketi: [(ad, bilgi)]"""
    def f(ax):
        n=len(satir); ax.set_xlim(0,10); ax.set_ylim(0,n+.4); ax.axis("off")
        ax.add_patch(mp.FancyBboxPatch((.15,.12),9.7,n+.16,boxstyle="round,pad=0,rounding_size=.3",fc="#fffde7",ec="#455a64",lw=1.8))
        for i,(a,b) in enumerate(satir):
            y=n-i-.3; ax.text(.5,y,a,va="center",fontsize=9.5,weight="bold"); ax.text(4.5,y,b,va="center",fontsize=9.5)
            if i<n-1: ax.plot([.4,9.6],[y-.5,y-.5],c="#b0bec5",lw=.8)
    return (f,gen)

# ---------------------------------------------------------------- kodla çizilen veri görselleri
CIZ={
 "P01":ekran("sindirim sistemi sağlığı",[
    ("1","www.saglik.gov.tr","Sağlıklı Beslenme Rehberi - T.C. Sağlık Bakanlığı","Yeterli ve dengeli beslenme, öğün düzeni ve su tüketimi önerileri; yazarları ve kaynakları belirtilmiş."),
    ("2","www.mucizekapsul-satis.com","3 günde sindirim sorunlarına son! Hemen sipariş ver","Tek kapsülle bütün sindirim sorunlarına elveda. Stoklar tükenmeden %50 indirim fırsatını kaçırmayın!"),
    ("3","forum.herkesyazar.net","Bence su içmeye gerek yok, çay yeter","Kullanıcı yorumu: Ben yıllardır neredeyse hiç su içmiyorum, bana bir şey olmadı. (214 beğeni)"),
    ("4","www.ornekuniversite.edu.tr","Lifli besinler ve bağırsak düzeni - Diyetisyen yazısı","Üniversite hastanesi beslenme bölümünün hazırladığı, kaynakları belirtilmiş bilgilendirme yazısı.")]),
 "P02":cubuk(["10 dk'dan\naz","10-15\ndk","15-20\ndk","20 dk'dan\nfazla"],[60,45,25,15],"Şişkinlik hisseden\nöğrenci oranı (%)",renk="#ffb74d",ylim=(0,75)),
 "P03":kartlar([("K","Bulduğu bilgileri okul hemşiresine sorarak doğrulamak"),("L","Bilgiye hangi kaynaklardan ulaşacağını belirlemek"),
                ("M","Doğrulanan bilgileri kaynaklarıyla birlikte afişe yazmak"),("N","Seçtiği kaynaklardan sindirim sağlığıyla ilgili bilgi toplamak")]),
 "P04":tablo(["No","Bulunan bilgi","Kaynak","Doğrulama"],
    [["1","Lifli besinler bağırsakların düzenli\nçalışmasına yardım eder.","Ders kitabı","Fen öğretmenine danışıldı."],
     ["2","Yemekten hemen sonra koşmak\nsindirimi hızlandırır.","Sosyal medya videosu","Video 2 milyon kez izlenmiş."],
     ["3","Yemekten önce el yıkamak mikrop\nbulaşmasını azaltır.","Sağlık Bakanlığı sitesi","Okul hemşiresine soruldu."],
     ["4","Yeterli su içmek sindirimi\nkolaylaştırır.","Diyetisyenle görüşme","Basılı beslenme rehberiyle\nkarşılaştırıldı."]],gen=(6.0,2.9)),
 "P11":cizgi([1,2,3,4,5,6],[[1,2,3,4,5,5],[2,3,4,5,6,6]],["Günlük lifli besin (porsiyon)","Bağırsakların düzenli çalıştığı gün (haftada)"],"Hafta","Sayı",stil=("-o","-s")),

 "P12":tablo(["100 g'daki miktar","K gevreği","L gevreği","M gevreği"],
    [["Lif (g)","2","9","10"],["Eklenmiş şeker (g)","30","8","25"],["Tuz (g)","1,2","0,4","0,5"],["Tam tahıllı mı?","Hayır","Evet","Evet"]],gen=(5.4,2.0)),
 "P15":zaman_serit([(7.5,"Kahvaltı yok","#c62828"),(10,"Paketli cips","#ef6c00"),(13,"Öğle yemeği\n(10 dakikada)","#6a1b9a"),
                    (17,"Gazlı içecek","#ef6c00"),(22.5,"Akşam yemeği","#1565c0"),(23.0,"Yatma","#455a64")],gen=(6.4,2.2)),
 "P17":karar_akis("Bilgiyi veren kaynak resmî bir kurum, üniversite ya da alan uzmanı mı?","Bilgi başka bir güvenilir kaynakta da aynı biçimde yer alıyor mu?",
                  ("Bilgiyi kullanma","Uzmana sor, sonra karar ver","Bilgiyi kaydet ve kullan")),
 "P18":cift_cubuk(["Kahvaltı\nyapan","Günde 6 bardak\nsu içen","Yemekte ekran\nkullanan"],[14,8,20],[22,18,12],"Kampanyadan önce","Kampanyadan sonra","Öğrenci sayısı",renk=("#90a4ae","#66bb6a")),
 "P21":tablo(["Günlük ekran süresi","Haftalık hareket süresi (saat)","Günlük paketli atıştırmalık (adet)"],
    [["1 saatten az","7","1"],["1-3 saat","5","2"],["3-5 saat","3","3"],["5 saatten fazla","1","5"]],gen=(6.0,2.0)),
 "P23":cizgi([8,10,12,14,16,18,20],[[1,2,3,4,5,6,7],[0,0,1,1,1,2,3]],["Ece","Tolga"],"Saat","Toplam içilen su (bardak)"),
 "P24":iki_tabak([("Sebze",35,"#81c784"),("Tam tahıl",25,"#ffcc80"),("Protein",25,"#ef9a9a"),("Meyve",15,"#ce93d8")],
                 [("Patates\nkızartması",45,"#ffb74d"),("Beyaz\nekmek",25,"#fff59d"),("Et",25,"#ef9a9a"),("Sebze",5,"#81c784")],"Önerilen tabak","Kuzey'in tabağı"),
 "P25":agac(["Lifli besinler bağırsakların düzenli çalışmasına yardım eder.","Yemekten hemen sonra ağır egzersiz yapmak sindirimi hızlandırır.",
             "Sosyal medyada çok beğenilen bir bilgi doğrudur.","Öğün atlamak sindirim sistemini dinlendirir.","Bir bilgiyi doğrulamak için alan uzmanına danışılabilir.",
             "Gazlı içecekler suyun yerini tutar.","İyi çiğnenen besinler daha kolay sindirilir."]),
 "P27":tablo(["Site","Yazarı belli","Kaynakça var","Satış amacı yok","Son 3 yılda güncellenmiş"],
    [["K","✓","✓","✗","✓"],["L","✓","✓","✓","✓"],["M","✗","✗","✗","✓"],["N","✓","✗","✓","✗"]],gen=(6.0,2.0)),
 "P28":sindirim_sema({"agiz":"K","mide":"L","ince":"M","kalin":"N"}),
 "P31":cubuk(["Sosyal\nmedya","Ders\nkitabı","Resmî\nsağlık\nsiteleri","Uzman\ngörüşmesi","Aile\nbüyükleri"],[14,6,4,2,4],"Öğrenci sayısı",renk="#7986cb",ylim=(0,16),adim=2),
 "P32":tablo(["Öğün","Selim","Eda"],
    [["Kahvaltı","Atladı","Yumurta, tam buğday ekmeği, domates"],["Ara öğün","Cips, gazlı içecek","Elma, su"],
     ["Öğle","Hamburger, patates kızartması","Mercimek yemeği, salata, ayran"],["Akşam","Makarna (saat 23.00)","Sebze yemeği, yoğurt (saat 19.00)"]],gen=(6.2,2.1)),
 "P33":afis_sema(["SAĞLIKLI SİNDİRİM İÇİN 4 ADIM",("Su iç","Günde 6-8 bardak su içmek sindirime yardım eder."),("Çiğne","Her lokmayı acele etmeden, iyice çiğneyin."),
                  ("Hareket et","Yemekten hemen sonra koşarak sindiriminizi hızlandırın."),("Temizlik","Meyve ve sebzeleri yemeden önce yıkayın.")]),
 "P35":tablo(["Grup","Kişi sayısı","Yenen menü","Yemekten sonraki 15 dakika","Ölçülen"],
    [["1","15","Aynı menü","Hafif yürüyüş","Ağırlık hissi puanı (1-5)"],["2","15","Aynı menü","Oturarak dinlenme","Ağırlık hissi puanı (1-5)"]],gen=(6.4,1.4)),
 "P38":tablo(["Kahvaltı türü","Öğrenci sayısı","Öğleye kadar atıştırmalık yiyen"],
    [["Lifli kahvaltı (tam tahıl, sebze, yumurta)","15","3"],["Lifsiz kahvaltı (beyaz ekmek, reçel)","15","9"],["Kahvaltı yok","10","8"]],gen=(6.0,1.6)),
 "P37":cubuk(["Gazlı içecek\n(330 mL)","Hazır meyve\nsuyu (200 mL)","Ayran\n(200 mL)","Su\n(200 mL)"],[35,22,4,0],"Şeker miktarı (g)",renk="#4dd0e1",ylim=(0,42)),
}

# ---------------------------------------------------------------- Gemini istemleri
GEM={
 "P05":("Three school cafeteria trays side by side, seen from directly above, same size and same light-grey tray colour, each with compartments. Tray 1: a sandwich made with white bread, a portion of deep-fried potato chips, a can of fizzy cola, a wrapped chocolate bar. Tray 2: a bowl of red lentil soup, one slice of dark whole-grain bread with visible seeds, a green salad of lettuce, tomato and cucumber slices, one whole red apple, a glass of plain water. Tray 3: a portion of plain white rice, two small grilled meatballs, a small slice of cream cake, a small carton of fruit juice with a straw. All foods clearly recognisable. No people. No text, letters, numbers or logos on any package; leave an empty band under the trays.",["1. tepsi","2. tepsi","3. tepsi"]),
 "P06":("Two identical clear glass beakers side by side on a lab table, filled to the same level with water, side view. Left beaker: one whole white sugar cube lying on the bottom, its edges only slightly rounded, almost undissolved. Right beaker: the same amount of sugar crushed into fine grains; only a few tiny grains remain on the bottom, most has dissolved, faint wavy lines in the water show dissolving. Between the beakers lies a small mortar and pestle containing a few white sugar grains. No thermometer, no stopwatch, no people. No text, letters or numbers; leave an empty band under the beakers.",["1. bardak","2. bardak"]),
 "P08":("Single scene: a bright, tidy home kitchen, front view. Four separate actions happen at the same time. (a) At the sink on the left, a child washes his hands with soap foam under running water. (b) On the counter in the middle, an adult cuts fresh lettuce and tomatoes with a knife on a wooden cutting board that still has several pieces of raw pink chicken meat lying on the same board, right next to the vegetables. (c) On the right of the counter, a colander full of apples and grapes is being rinsed under a second tap. (d) On the far right, an open refrigerator shows cooked food stored inside closed plastic containers on the shelves. "+_ISARET+" Place a star at the child washing hands, a triangle at the cutting board with chicken and vegetables, a circle at the colander of fruit, and a square at the refrigerator shelves. No text, letters or numbers.",[]),
 "P09":("Three equal comic panels in one row showing the same 12-year-old boy in plain clothes. Panel 1: late evening, the window behind is dark with a moon visible; a wall clock WITHOUT numerals has its hour hand just past the 10-o'clock position and minute hand pointing down (half past ten); the boy sits slouched on a sofa eating a very large plate of pasta while looking at a smartphone in his other hand. Panel 2: the same night, the boy lies flat on his back in bed right after eating, the empty plate is still on the bedside table, the room is dark. Panel 3: next morning, bright window; the boy runs out of the front door with his school bag toward a school bus, while an untouched breakfast plate (bread, cheese, tomato, a glass of milk) remains on the kitchen table behind him. No text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P13":("Two equal panels side by side showing a school break time in a sunny schoolyard. Panel 1: a group of middle-school students actively play: two kick a football, two jump rope, one runs; everyone is moving. Panel 2: the same number of students sit still in a row on a bench along the school wall, each bent over looking at his or her own smartphone, nobody moving or talking. Same schoolyard background in both panels. No text, letters or numbers; leave an empty band under the panels.",["K","L"]),
 "P16":("Two equal panels side by side, same sunny park with grass. Panel 1: a picnic blanket in full direct sunshine at midday (sun high, short shadows, no tree nearby); on it, open bowls of potato salad with mayonnaise, a plate of cooked meatballs and a bowl of yogurt dip sit uncovered; a few small flies hover above the food. Panel 2: a second family sits under the shade of a large tree; their food is inside an open blue cooler bag that contains visible ice packs, and the dishes inside have lids. No text, letters or numbers; leave an empty band under the panels.",["1. aile","2. aile"]),
 "P19":("Four equal panels in a 2-by-2 grid, each showing a different middle-school student gathering information about healthy eating. Panel 1: a girl in a school library reads a thick printed book with a picture of vegetables and a plate on its open page, a notebook beside her. Panel 2: a boy sits across a desk from a dietitian in a white coat, holding a notebook and writing; on the desk stands a plastic food-plate model with vegetables, grains and protein portions. Panel 3: a girl watches a television screen showing an advertisement in which a smiling cartoon-like presenter holds up a shiny colourful product bottle surrounded by sparkles and stars. Panel 4: a boy talks with a classmate in a school corridor, both holding backpacks. No text, letters or numbers anywhere, including on the book, TV and bottle; leave an empty band under each panel.",["1","2","3","4"]),
 "P20":("Two equal panels side by side. Panel K: a family of four sits at a dining table in a calm home; the television in the background is switched off (black screen); they eat slowly, chatting, with plates of vegetables, rice and chicken; one child is visibly chewing with mouth closed. Panel L: on a busy city sidewalk, a boy walks quickly with long steps, holding a big hamburger in one hand and a smartphone in the other, looking at the phone screen while taking a large bite. No text, letters or numbers; leave an empty band under the panels.",["K","L"]),
 "P22":("Three equal panels side by side, close-up of a child's two hands, palms up, under a school sink, same scale. Panel 1: both hands are covered all over with many tiny shiny glitter specks (representing germs). Panel 2: the hands after a quick rinse with plain water only: about half of the glitter specks are still on the palms, between the fingers and around the nails. Panel 3: the hands after washing with soap foam and scrubbing: almost no glitter left, only two or three specks near the nails; a bar of soap lies beside the sink. No text, letters or numbers; leave an empty band under the panels.",["1. aşama","2. aşama","3. aşama"]),
 "P26":("Single scene: a school canteen counter, front view, with four kinds of snacks displayed side by side on the counter, no people. (a) A basket of fresh whole apples and bananas. (b) A stack of shiny bags of potato chips. (c) A row of cans of fizzy cola. (d) A row of small plastic bottles of plain white ayran (yogurt drink). "+_ISARET+" Place a star at the fruit basket, a triangle at the chips bags, a circle at the cola cans and a square at the ayran bottles. No text, letters, numbers or logos on packages.",[]),
 "P30":("Three equal panels in one row, each showing a 12-year-old child shortly after finishing a meal. Panel K: right after lunch, the child sprints at full speed in an intense football match in a schoolyard, sweating, an empty lunch plate visible on a bench nearby. Panel L: after dinner, the child takes a relaxed slow walk with family members along a quiet tree-lined street in the evening. Panel M: right after a large meal, the child lies flat on a sofa with an empty plate on the coffee table. No text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P34":("Three equal panels in one row, the same 12-year-old girl in a home setting. Panel K: in the bathroom, she brushes her teeth carefully in front of a mirror while a small sand hourglass timer stands on the sink. Panel L: at night in bed, the lights dim, she eats candy; several candy wrappers lie on the bedside table and her dry toothbrush stands unused in a cup in the background bathroom visible through the door. Panel M: at the dining table after a meal she drinks a glass of plain water. No text, letters or numbers; leave an empty band under the panels.",["K","L","M"]),
 "P36":("Single scene: an open kitchen pantry cupboard with four items on its shelves, front view, no people. (a) A few slices of bread in an open bag with clearly visible fuzzy green-grey mould spots on the slices. (b) A metal food can whose top and bottom lids are clearly bulging and swollen outward. (c) A bowl of fresh, shiny red apples. (d) A sealed, intact package of dry pasta. "+_ISARET+" Place a star at the mouldy bread, a triangle at the swollen can, a circle at the apples and a square at the pasta package. No text, letters, numbers or logos on any package.",[]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P01",
  k="Ece, okul koridoruna asılacak sindirim sağlığı afişi için genel ağda arama yaptı ve ilk dört sonucu ekran görüntüsü olarak kaydetti.\n\n**Afişte kullanmak için arama sonuçlarından hangi ikisi en güvenilir kaynaktır?**",
  s=["1 ve 4","1 ve 2","2 ve 3","3 ve 4"],
  cel=[None,"2. sonuç ürün satan bir sitedir; indirim ve 'hemen sipariş ver' çağrısı bilgi değil satış amacı taşır.",
       "2. sonuç satış sitesi, 3. sonuç kimliği belli olmayan bir kullanıcının kişisel deneyimidir; ikisi de güvenilir değildir.",
       "3. sonuçtaki beğeni sayısı bilginin doğruluğunu göstermez; kişisel deneyim bilimsel kanıt değildir."],
  coz="Güvenilir bir kaynağın yazarı ya da kurumu bellidir, kaynak gösterir ve bir ürün satma amacı taşımaz. 1. sonuç Sağlık Bakanlığının (gov.tr), 4. sonuç bir üniversite hastanesinin (edu.tr) kaynaklı yazısıdır. 3. sonuç en güçlü çeldiricidir: 214 beğeni almış olsa da tek bir kişinin deneyimidir ve bilimsel olarak doğrulanmamıştır.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P02",
  k="Okulun beslenme kulübü, 80 öğrenciye öğle yemeğini kaç dakikada bitirdiklerini ve yemekten sonra midede şişkinlik hissedip hissetmediklerini sordu. Her süre grubunda 20 öğrenci vardır.\n\n**Kulübün anket grafiğinden çıkarabileceği en uygun sonuç hangisidir?**",
  s=["Yemeğini daha uzun sürede bitiren gruplarda şişkinlik hissedenlerin oranı daha düşüktür.",
     "Yemeğini 20 dakikadan uzun sürede bitiren öğrencilerin hiçbiri şişkinlik hissetmemiştir.",
     "Yemekten sonra hissedilen şişkinliğin tek nedeni yemeğin hızlı yenmesidir.",
     "Şişkinlik hisseden öğrencilerin sayısı en çok 15-20 dakika grubundadır."],
  cel=[None,"Bu grupta da oran %15'tir; yani 20 öğrenciden 3'ü şişkinlik hissetmiştir.",
       "Anket yalnız yeme süresini sorduğu için başka nedenleri dışlayamaz; 'tek neden' genellemesi veriyle desteklenmez.",
       "Gruplar eşit büyüklüktedir; en yüksek oran (%60) 10 dakikadan kısa sürede yiyen gruptadır."],
  coz="Grafikte yeme süresi uzadıkça şişkinlik hissedenlerin oranı %60'tan %45'e, %25'e ve %15'e düşmektedir. Her grupta 20 öğrenci olduğundan oranlar doğrudan karşılaştırılabilir. 'Tek nedeni hızlı yemektir' seçeneği en güçlü çeldiricidir; anket iki durumun birlikte değiştiğini gösterir ama başka etkenleri incelemediği için tek neden hakkında karar verdirmez.")

t(tip='karşılaştırma',
  kalip='bağlam',
  z='orta',
  k='Bir huzurevinin aşçısı, dişleri eksik olduğu için sert besinleri çiğneyemeyen sakinlere öğle yemeği hazırlayacak. Diyetisyen, menünün hem az çiğneme gerektirmesini hem de lif içermesini istiyor.\n\n**Aşçı, diyetisyenin iki isteğini de karşılamak için hangi menüyü hazırlamalıdır?**',
  s=['Mercimek çorbası ve rendelenmiş elma', 'Beyaz ekmek içi ve pirinç lapası', 'Çiğ havuç dilimleri ve bütün badem', 'Muhallebi ve süzülmüş meyve suyu'],
  cel=[None, 'Yalnız yumuşaklığa bakar; beyaz ekmek ve pirinç lapası lif bakımından fakirdir.', 'Yalnız life bakar; çiğ havuç ve badem sert olduğu için iyi çiğneme gerektirir.', 'Meyveden yapılan her içeceği lifli sanır; süzülen meyve suyunda lifin çoğu kalmaz.'],
  coz='Mercimek ve elma lif içerir; çorba yapılınca ve rendelenince az çiğneme gerektirir. Beyaz ekmek içi, lapa, muhallebi ve süzülmüş meyve suyu yumuşak ama lifçe fakirdir. Çiğ havuç ile badem lifli ama serttir.',
  kurgu='KG1')

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P03",
  k="Yedinci sınıf öğrencisi Baran, sindirim sağlığı afişi hazırlarken yapacağı işleri kartlara yazdı, ancak kartlar masada karıştı.\n\n**Baran'ın kartlarının doğru iş sırası hangisidir?**",
  s=["L - N - K - M","N - L - K - M","L - N - M - K","L - K - N - M"],
  cel=[None,"Bilgi toplamadan (N) önce hangi kaynakların kullanılacağı (L) belirlenmelidir.",
       "Bilgi doğrulanmadan afişe yazılırsa yanlış bilgi yayılabilir; doğrulama (K) kayıttan (M) önce gelir.",
       "Henüz toplanmamış bir bilgi doğrulanamaz; K, N'den sonra gelmelidir."],
  coz="Bilgi toplama sürecinde önce bilgiye ulaşılacak araçlar belirlenir (L), sonra bu araçlarla bilgi toplanır (N). Toplanan bilgi bir uzmana ya da güvenilir kaynağa sorularak doğrulanır (K) ve en son kaynaklarıyla birlikte kaydedilir (M). 'L - N - M - K' en güçlü çeldiricidir; doğrulanmamış bilgiyi afişe yazmak sürecin amacına aykırıdır.")

t(tip="hata bulma",kalip="görselli",z="zor",g="P04",
  k="Melis, sindirim sağlığı araştırmasında topladığı bilgileri bir kayıt tablosuna geçirdi. Öğretmeni, tablodaki bir satırın hem bilgi hem de doğrulama yönünden hatalı olduğunu söyledi.\n\n**Öğretmenin hatalı bulduğu satır ve o satırdaki doğrulama sorunu hangi seçenekte doğru verilmiştir?**",
  s=["2. satır; izlenme sayısı bir bilginin doğru olduğunu göstermez.",
     "1. satır; ders kitabındaki bilgi öğretmene sorularak doğrulanamaz.",
     "3. satır; resmî kurum sitesindeki bilgi ayrıca doğrulanmamalıdır.",
     "4. satır; uzmandan alınan bilgi basılı kaynakla karşılaştırılamaz."],
  cel=[None,"Öğretmen alanında bilgili bir kişidir; ders kitabı bilgisini ona danışmak uygun bir doğrulama yoludur.",
       "Güvenilir kaynaktan gelen bilgiyi ikinci bir kaynakla doğrulamak yanlış değil, iyi bir uygulamadır.",
       "Uzman görüşünü basılı bir rehberle karşılaştırmak iki bağımsız kaynakla doğrulama demektir."],
  coz="2. satırdaki bilgi yanlıştır: yemekten hemen sonra koşmak sindirimi hızlandırmaz, kanın kaslara yönelmesiyle sindirimi zorlaştırabilir. Ayrıca 'video 2 milyon kez izlenmiş' bir doğrulama değildir; bir bilginin çok izlenmesi doğru olduğunu göstermez. Diğer satırlarda bilgi doğru ve bir uzman ya da ikinci güvenilir kaynakla doğrulanmıştır; 3. satırı seçen öğrenci, doğrulamayı gereksiz bir işlem sanmaktadır.")

t(tip='bilgi doğrulama',
  kalip='bağlam',
  z='orta',
  k="Kerem, bir yapay zekâ uygulamasına sindirim sağlığı için ne yapması gerektiğini soruyor. Uygulama, 'Bağırsakların düzenli çalışması için yeterli su içilmelidir.' diye başlayan akıcı bir metin yazıyor ama hiçbir kaynak göstermiyor. Kerem bu cümleyi ödevinde kullanmak istiyor.\n\n**Kerem, cümleyi kullanmadan önce hangisini yapmalıdır?**",
  s=['Cümledeki bilgiyi bir sağlık kurumunun rehberinde arayıp karşılaştırmalıdır.', 'Aynı soruyu aynı uygulamaya birkaç kez sorup cevapları karşılaştırmalıdır.', 'Metnin yazım kurallarına uygun ve ayrıntılı olduğunu kontrol etmelidir.', 'Aynı cevabı alan arkadaşlarının sayısını öğrenip buna göre karar vermelidir.'],
  cel=[None, 'Aynı kaynağı yeniden kullanmayı doğrulama sanır; uygulama aynı yanlışı her seferinde yineleyebilir.', 'İyi yazılmış metni doğru bilgi sanır; akıcı bir anlatım bilginin doğru olduğunu göstermez.', 'Aynı bilgiyi gören kişi sayısını kanıt sayar; hepsi aynı uygulamayı kullandığı için bu bağımsız bir kaynak değildir.'],
  coz='Bilgi, onu veren kaynaktan bağımsız ve güvenilir başka bir kaynakla karşılaştırılarak doğrulanır. Sağlık kurumunun rehberi buna uygundur. Uygulamaya yeniden sormak aynı kaynağa geri dönmektir; anlatımın düzgünlüğü de doğruluk kanıtı değildir.',
  kurgu='KG8')

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P05",
  k="Okul kantini için menü hazırlayan diyetisyen, bağırsakların düzenli çalışmasını desteklemek amacıyla lif ve su bakımından zengin bir tepsi seçecek.\n\n**Diyetisyenin seçmesi gereken tepsi ve gerekçesi hangi seçenekte doğru verilmiştir?**",
  s=["2. tepsi; sebze, baklagil, tam tahıllı ekmek, meyve ve su içerir.",
     "1. tepsi; enerji verici besinler bakımından en zengin tepsidir.",
     "3. tepsi; kutudaki meyve suyu meyvenin bütün lifini içerir.",
     "2. tepsi; besinleri hiç sindirilmediği için bağırsakları yormaz."],
  cel=[None,"Kızartma, gazlı içecek ve çikolata lif bakımından fakirdir; tepsinin enerjisi yüksek olsa da diyetisyenin ölçütü lif ve sudur.",
       "Meyve suyu yapılırken lifin büyük bölümü ayrılır; bütün meyve kadar lif içermez.",
       "Tepsi doğru seçilmiş ama gerekçe yanlıştır; bu besinler de sindirilir, lifler bağırsak hareketlerini destekler."],
  coz="Lifli besinler (sebze, baklagil, tam tahıl, bütün meyve) ve yeterli su, kalın bağırsakta atıkların kolay ilerlemesine yardım eder. Görseldeki 2. tepside mercimek çorbası, tohumlu tam tahıllı ekmek, salata, elma ve su vardır. D seçeneği tepsiyi doğru seçtiği hâlde 'hiç sindirilmez' gerekçesiyle yanılgıya dayanır.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P06",
  k="Fen öğretmeni Gülsüm Hanım, iyi çiğnemenin önemini anlatmak için iki bardakla bir model kurdu. Bardaklardaki su miktarı ve sıcaklığı aynıdır; birkaç dakika sonra bardaklar çizimdeki gibi görünmektedir.\n\n**Bu modelde şekerin havanda ezilmesi neyi temsil eder ve model hangi sonucu destekler?**",
  s=["Dişlerle çiğnemeyi; küçük parçalara ayrılan besin daha kolay sindirilir.",
     "Midedeki kimyasal sindirimi; çiğneme sindirimi yavaşlatır.",
     "Kalın bağırsakta su emilimini; su azaldıkça besin daha hızlı çözünür.",
     "Besinin kana geçmesini; besinler ağızdayken emilir."],
  cel=[None,"Havanda ezmek mekanik bir parçalamadır; bu, dişlerin yaptığı fiziksel sindirime benzer. 2. bardakta çözünme hızlanmıştır.",
       "Modelde su miktarı değişmemiştir; değişen yalnız şekerin parça büyüklüğüdür.",
       "Şekerin suda çözünmesi emilimi değil, sindirim sıvılarının küçük parçalarla daha kolay karışmasını temsil eder."],
  coz="Modelde iki bardak arasındaki tek fark şekerin parça büyüklüğüdür; havan, besinleri parçalayan dişlerin yerini tutar. Çizimde ezilmiş şekerin neredeyse tamamı çözünmüş, bütün küp ise hemen hiç çözünmemiştir. Bu, iyi çiğnenen besinin sindirim sıvılarıyla daha kolay karışıp daha kolay sindirileceğini destekler; 'kimyasal sindirim' çeldiricisi ezmenin fiziksel bir işlem olduğunu gözden kaçırır.")

t(tip='deney tasarımı',
  kalip='bağlam',
  z='zor',
  k="Kaan, yiyeceklerin bozulmasında sıcaklığın etkisini inceleyecek. İlk düzeneği hazır: Kapağı kapalı bir kutuda 100 g pişmiş makarna, 25 °C'deki odada iki gün bekleyecek. Karşılaştırma için ikinci bir düzenek kuracak.\n\n**Kaan'ın ikinci düzeneği nasıl olmalıdır?**",
  s=["Kapalı kutuda 100 g makarna, 4 °C'de iki gün", "Açık kutuda 100 g makarna, 4 °C'de iki gün", "Kapalı kutuda 50 g makarna, 4 °C'de iki gün", "Açık kutuda 100 g makarna, 25 °C'de iki gün"],
  cel=[None, 'Sıcaklığı değiştirmeyi yeterli bulur; kapağın da açılması ikinci bir fark oluşturur.', 'Miktarın önemsiz olduğunu düşünür; makarna yarıya indiği için sonuç yalnız sıcaklığa bağlanamaz.', 'Kapağın etkisini sınayan düzeneği seçer; burada sıcaklık değişmemiştir.'],
  coz="Sıcaklığın etkisini görmek için yalnız sıcaklık değişmeli; makarna miktarı, kapağın durumu ve bekleme süresi aynı kalmalıdır. Kapalı kutudaki 100 g makarnayı 4 °C'de iki gün bekletmek bu koşulu sağlar.",
  kurgu='KG11')

t(tip="hata bulma",kalip="görselli",z="kolay",g="P08",
  k="Aşçılık kursuna giden Hatice Hanım, mutfakta besin temizliğiyle ilgili dört davranışı işaretlerle gösteren bir çizim hazırladı.\n\n**Çizimde işaretlenen davranışlardan hangisi sindirim sistemi sağlığını tehlikeye atar?**",
  s=["Üçgen","Yıldız","Daire","Kare"],
  cel=[None,"Yıldız, elleri sabunla yıkayan çocuğu gösterir; bu davranış mikrop bulaşmasını azaltır.",
       "Daire, meyvelerin akan suda yıkandığını gösterir; bu, sağlıklı bir davranıştır.",
       "Kare, pişmiş yemeklerin buzdolabında kapalı kaplarda saklandığını gösterir; bu da doğru bir uygulamadır."],
  coz="Üçgenle işaretlenen kesme tahtasında çiğ tavuk parçaları ile çiğ yenecek marul ve domates aynı yüzeyde doğranmaktadır. Çiğ etteki mikroplar pişirilmeden yenecek sebzelere geçebilir ve sindirim sistemi sağlığını bozabilir. Diğer işaretler el yıkama, meyve yıkama ve yemekleri kapalı kapta soğukta saklama gibi doğru davranışları gösterir.")

t(tip='hipotez sınama',
  kalip='bağlam',
  z='orta',
  k="Yaylada yürüyüş yapan izciler bir dereye rastlıyor. Tuna, 'Berrak görünen her su temizdir, içilebilir.' diyor. İzci lideri, bu genellemenin yanlış olduğunu bir gözlemle göstermek istiyor.\n\n**Tuna'nın genellemesini hangi gözlem çürütür?**",
  s=['Berrak bir su örneğinde mikroskopla mikrop görülmesi', 'Bulanık bir su örneğinde mikroskopla mikrop görülmesi', 'Kaynatılan berrak suda canlı mikrop bulunmaması', 'Kapalı şişedeki berrak suda mikrop bulunmaması'],
  cel=[None, 'Mikrop görülen her örneği karşı örnek sayar; genelleme berrak sularla ilgilidir, bulanık su onu çürütmez.', 'Kaynatmanın yararıyla genellemeyi karıştırır; bu sonuç berrak suyun içilebilir olduğu görüşüyle çelişmez.', 'Genellemeye uyan örneği seçer; berrak ve temiz su genellemeyi destekler görünür.'],
  coz='Genellemeyi çürütmek için berrak olduğu hâlde temiz olmayan bir su gerekir. Mikroplar gözle görülmediği için su berrak görünse de sindirim sistemi sağlığını bozabilir. Bulanık su örneği ise genellemenin konusu değildir.',
  kurgu='KG10')

t(tip="hata bulma",kalip="görselli",z="orta",g="P09",
  k="Rehberlik servisi, öğrencilerin akşam ve sabah alışkanlıklarını anlatan üç karelik bir çizgi resim hazırladı. Karelerde aynı öğrencinin bir gecesi ve ertesi sabahı gösteriliyor.\n\n**Çizgi resimdeki hangi karelerde sindirim sağlığı için değiştirilmesi gereken davranış vardır?**",
  s=["K, L ve M","Yalnız K","K ve L","L ve M"],
  cel=[None,"L'de yemekten hemen sonra yatılmakta, M'de kahvaltı atlanmaktadır; bunlar da değiştirilmelidir.",
       "M karesinde masada bırakılan kahvaltı, öğün atlandığını gösterir; bu da sağlıksız bir alışkanlıktır.",
       "K karesinde geç saatte, ekrana bakarak ve büyük porsiyonla yemek yenmektedir; bu da değiştirilmelidir."],
  coz="K karesinde saat 22.30 civarında, telefona bakarak ve büyük bir porsiyonla yemek yenmektedir; L karesinde yemekten hemen sonra yatılmış, M karesinde kahvaltı masada bırakılmıştır. Geç ve dikkatsiz yemek, yemekten hemen sonra uzanmak ve öğün atlamak sindirim sağlığını olumsuz etkiler. 'K ve L' en güçlü çeldiricidir; kahvaltının atlanması da öğün düzenini bozan bir davranıştır.")

CIZ["P55"]=tablo(["Besin","Lif (g)"],[["Süzülmüş elma suyu (1 bardak)","0"],["Elma (1 adet)","4"],["Beyaz ekmek (2 dilim)","1"],["Tam buğday ekmeği (2 dilim)","4"],["Pirinç pilavı (1 tabak)","1"],["Bulgur pilavı (1 tabak)","4"],["Mercimek yemeği (1 tabak)","10"]])
t(tip='karar-tercih',
  kalip='görselli',
  z='zor',
  k="Defne'nin öğle öğünü şöyledir: bir bardak süzülmüş elma suyu, iki dilim beyaz ekmek, bir tabak pirinç pilavı ve bir tabak mercimek yemeği. Defne, tek bir değişiklikle öğünündeki lif miktarını en az 16 grama çıkarmak istiyor.\n\n**Defne hangi değişikliği yapmalıdır?**",
  s=['Elma suyunun yerine bir elma yemelidir.', 'Beyaz ekmeğin yerine tam buğday ekmeği yemelidir.', 'Pirinç pilavının yerine bulgur pilavı yemelidir.', 'Elma suyunu iki bardağa çıkarmalıdır.'],
  cel=[None, 'Tam buğday ekmeğinin lifini ekler ama çıkan beyaz ekmeğin 1 gramını unutur; öğün 15 gramda kalır.', 'Bulgurun lifini ekler ama çıkan pirincin 1 gramını hesaba katmaz; öğün 15 gramda kalır.', 'Elma suyunun da elma kadar lif içerdiğini sanır; süzülmüş elma suyunda lif yoktur, toplam 12 gramda kalır.'],
  coz="Öğünde 0 + 1 + 1 + 10 = 12 g lif vardır. Elma suyu (0 g) yerine elma (4 g) yenirse toplam 16 g olur. Beyaz ekmek ya da pirinç pilavı değiştirildiğinde ise 1 g çıkıp 4 g girdiği için toplam 15 g'dır.",
  g='P55',
  kurgu='KG8',
  islev='Öğrenci besinlerin lif miktarlarını yalnız görselden alır.')

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P11",
  k="Bir diyetisyen, danışanının altı haftalık beslenme değişikliğini izledi. Her hafta günlük ortalama lifli besin porsiyonunu ve bağırsakların düzenli çalıştığı gün sayısını kaydedip çizgi grafiğe aktardı.\n\n**Grafiğe dayanarak yapılabilecek en uygun yorum hangisidir?**",
  s=["Lifli besin artırıldıkça bağırsakların düzenli çalıştığı gün sayısı da artmıştır.",
     "Lifli besin tüketimi altıncı haftaya kadar her hafta artmaya devam etmiştir.",
     "Danışanın su tüketimi de lifli besinle birlikte artırılmıştır.",
     "Bağırsakların düzenli çalıştığı gün sayısı, lif artırılmadan önce yükselmeye başlamıştır."],
  cel=[None,"5. ve 6. haftada lifli besin 5 porsiyonda sabit kalmıştır; artış 5. haftada durmuştur.",
       "Grafikte su tüketimiyle ilgili hiçbir veri yoktur; veride olmayan bir bilgi sonuç gibi sunulmuştur.",
       "İki çizgi de 1. haftadan itibaren birlikte artmıştır; düzenli gün sayısının lifi öncelediğine dair veri yoktur."],
  coz="Grafikte lifli besin 1. haftada 1, 5. haftada 5 porsiyondur; aynı dönemde düzenli çalışan gün sayısı 2'den 6'ya çıkmıştır. 6. haftada iki değer de sabit kalmıştır. 'Su tüketimi de artırılmıştır' seçeneği en güçlü çeldiricidir; bilgi doğru olabilecek bir öneri gibi görünse de grafikte su ile ilgili ölçüm yoktur.")

t(tip="karar-tercih",kalip="görselli",z="zor",g="P12",
  k="Kahvaltılık gevrek almak isteyen Oğuz, diyetisyeninin 'Lifi yüksek, eklenmiş şekeri ve tuzu düşük ürün seç.' önerisini hatırlayarak üç ürünün besin etiketini karşılaştırıyor.\n\n**Etiketlere göre Oğuz'un seçmesi gereken gevrek ve gerekçesi hangisidir?**",
  s=["L; lifi yüksek, eklenmiş şekeri ve tuzu düşüktür.","M; lif miktarı en yüksek olan üründür.",
     "K; şekeri en yüksek olduğundan en çok enerjiyi verir.","M; tam tahıllı olduğu için şeker miktarı önemsizdir."],
  cel=[None,"M'nin lifi en yüksektir (10 g) ama 25 g eklenmiş şeker içerir; öneri üç ölçütü birlikte istemektedir.",
       "Diyetisyen yüksek enerjiyi değil, yüksek lifi ve düşük şekeri ölçüt olarak vermiştir.",
       "Tam tahıllı olmak eklenmiş şekerin olumsuz etkisini ortadan kaldırmaz."],
  coz="Etiketlerde L gevreği 9 g lif, 8 g eklenmiş şeker ve 0,4 g tuz içerir; üç ölçütü birlikte karşılayan tek üründür. M gevreği 10 g lifle bir ölçütü biraz daha iyi karşılasa da 25 g eklenmiş şeker içerir. Bu nedenle yalnız tek bir satıra bakarak M'yi seçen öğrenci, önerideki öbür ölçütleri gözden kaçırmıştır.")

t(tip="varsayım",kalip="bağlam",z="zor",
  k="Okul hemşiresi, bir hafta boyunca günde yalnız 2 bardak su içen ve hiç sebze ya da meyve yemeyen bir öğrencinin beslenme kaydını inceliyor. Kalın bağırsakta atıklardaki suyun bir kısmının geri emildiği bilinmektedir.\n\n**Bu öğrencinin beslenmesi aynı biçimde sürerse aşağıdakilerden hangisinin olması beklenir?**",
  s=["Atıklar kalın bağırsakta sertleşir, bağırsakların düzenli çalışması zorlaşır.",
     "Ağızda dişlerle yapılan fiziksel sindirim tamamen durur.",
     "Besinler midede hiç sindirilmeden ince bağırsağa geçer.",
     "Kalın bağırsak atıklardan su emmeyi tamamen bırakır."],
  cel=[None,"Çiğneme dişlerle yapılır; su ve lif azlığı dişlerin çalışmasını durdurmaz.",
       "Midedeki sindirim sıvıları salgılanmaya devam eder; az su içmek mide sindirimini tamamen durdurmaz.",
       "Kalın bağırsak su emmeyi sürdürür; su az olduğunda atıklar daha da sertleşir."],
  coz="Lifler bağırsak hareketlerini destekler, yeterli su ise atıkların yumuşak kalmasını sağlar. Öğrenci az su içip lifli besin yemediğinde kalın bağırsakta su emilmeye devam ettiği için atıklar sertleşir ve ilerlemesi güçleşir. 'Su emmeyi bırakır' çeldiricisi, kalın bağırsağın görevinin vücuttaki su miktarına göre durduğu yanılgısına dayanır.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P13",
  k="Okul müdürü, teneffüs saatlerini gözlemledikten sonra çizimdeki iki durumdan K'deki etkinlikleri artırmak için bahçeye top ve atlama ipi koydurdu.\n\n**Müdürün bu kararının sindirim sağlığı açısından gerekçesi hangisi olabilir?**",
  s=["Düzenli hareket bağırsakların çalışmasını destekler; hareketsizlik sindirimi yavaşlatabilir.",
     "Hareket, besinlerin ağızda kimyasal olarak sindirilmesini tamamlar.",
     "Spor yapan öğrencilerin gün boyunca su içmesine gerek kalmaz.",
     "Telefon ekranının ışığı besinlerin midede parçalanmasını durdurur."],
  cel=[None,"Hareket ağızdaki sindirimi tamamlamaz; ağızda sindirim yalnız başlar.",
       "Hareket eden kişi terle su kaybeder; su ihtiyacı azalmaz, artar.",
       "Ekran ışığının midedeki sindirime doğrudan bir etkisi yoktur; sorun hareketsizliktir."],
  coz="Çizimde K'de öğrenciler top oynayıp ip atlarken, L'de bankta oturup telefonlarına bakmaktadır. Düzenli fiziksel etkinlik bağırsak hareketlerini destekler; uzun süre hareketsiz kalmak ise sindirimi yavaşlatabilir. 'Ekran ışığı' çeldiricisi teknolojinin olumsuz etkisini yanlış bir nedene bağlar; asıl etki hareketsizlik ve dikkatsiz yemedir.")

t(tip='öncüllü çıkarım',
  kalip='öncüllü',
  z='orta',
  k='Hira, bir kahvaltılık gevreğin kutusunda şu ifadeleri okuyor:\nI. 100 gramında 9 gram lif vardır.\nII. Kahvaltının en keyifli hâlidir.\nIII. Bir porsiyonu, günlük lif ihtiyacının onda birini karşılar.\n\n**Bu ifadelerden hangileri ölçümle ya da güvenilir bir kaynakla doğrulanabilir?**',
  s=['Yalnız I', 'I ve II', 'I ve III', 'II ve III'],
  cel=['Yalnız sayı ve birim içeren ifadeyi doğrulanabilir sanır; III de porsiyondaki lif, günlük ihtiyaçla karşılaştırılarak denetlenir.', 'Kutuda yazan her ifadeyi bilgi sayar; II kişiden kişiye değişen bir görüştür, III ise dışarıda kalmıştır.', None, 'Reklam cümlesini doğrulanabilir sanır; keyif ölçülerek kanıtlanamaz, I ise laboratuvarda ölçülebilir.'],
  coz="I'deki lif miktarı laboratuvarda ölçülebilir. III'teki oran, porsiyondaki lif ile sağlık kurumlarının önerdiği günlük lif miktarı karşılaştırılarak denetlenebilir. II ise kişisel beğeni bildirir; doğrulanacak bir bilgi içermez.",
  kurgu='KG9',
  sira=True,
  dogru='I ve III')

CIZ["P56"]=cift_cubuk(["5. sınıf","6. sınıf","7. sınıf","8. sınıf"],[5,10,15,20],[23,18,13,8],"Sırada bekleme","Yemek yeme","Süre (dakika)")
t(tip='veri yorumlama',
  kalip='grafikli',
  z='zor',
  k='Bir okulda bütün sınıflar öğle arasına aynı anda çıkıyor ve sırayla yemek alıyor. Beslenme kulübü, her sınıf düzeyinin sırada bekleme ve masada yemek yeme sürelerini ölçtü. Kulüp, öğrencilerin lokmalarını acele etmeden çiğneyebilmesini istiyor.\n\n**Kulübün yönetime yapacağı en uygun öneri hangisidir?**',
  s=['Sınıfların yemekhaneye farklı saatlerde alınması', '8. sınıfların yemeklerini ayakta yiyip zaman kazanması', '5. sınıfların masada kalma süresinin kısaltılması', 'Öğle arasının sonuna bir koşu etkinliği eklenmesi'],
  cel=[None, 'Zaman kazanmayı yavaş yemek sanır; ayakta yemek 8. sınıfların masada geçirdiği süreyi uzatmaz.', 'Bir grubun süresini azaltmanın öbürüne yarayacağını düşünür; asıl sorun olan sıra beklemesi değişmez.', 'Hareketin her durumda yararlı olduğunu sanır; yemekten hemen sonra koşmak önerilmez, yemek süresini de uzatmaz.'],
  coz='Sınıf düzeyi yükseldikçe sırada bekleme 5 dakikadan 20 dakikaya çıkmış, yemek yeme süresi 23 dakikadan 8 dakikaya inmiştir. Yemek süresini kısaltan şey sıradır; sınıflar farklı saatlerde alınırsa bekleme azalır, yavaş yemek için süre kalır.',
  g='P56',
  kurgu='KG17',
  islev='Öğrenci bekleme ve yemek yeme sürelerini yalnız görselden alır.')

t(tip="karar-tercih",kalip="görselli",z="orta",g="P15",
  k="Arda'nın diyetisyeni, bir okul gününde ne zaman ne yediğini gösteren bir zaman şeridi hazırladı.\n\n**Zaman şeridine göre diyetisyenin Arda'ya önereceği en uygun düzenleme hangisidir?**",
  s=["Kahvaltı yapması ve akşam yemeğini yatmadan birkaç saat önce yemesi",
     "Akşam yemeğini daha geç yiyerek gece aç kalmaması",
     "Öğle yemeğini daha da hızlı bitirip teneffüse çıkması",
     "Kahvaltı yerine cips ve gazlı içeceği sabah tüketmesi"],
  cel=[None,"Arda zaten 22.30'da yemek yiyip 23.00'te yatmaktadır; daha geç yemek sorunu büyütür.",
       "Öğle yemeğini 10 dakikada bitirmek zaten hızlıdır; daha hızlı yemek iyi çiğnemeyi engeller.",
       "Cips ve gazlı içecek kahvaltının yerini tutmaz; öğün düzeni bozulmaya devam eder."],
  coz="Şeritte 07.30'da kahvaltının atlandığı ve akşam yemeğinden yalnız yarım saat sonra (23.00) yatıldığı görülmektedir. Kahvaltı öğün düzenini başlatır; yemekten hemen sonra uzanmak ise midede ağırlık ve yanma hissine yol açabilir. 'Akşam yemeğini daha geç yemek' en güçlü çeldiricidir; aç kalmamayı amaçlasa da yemek ile uyku arasındaki süreyi daha da kısaltır.")

t(tip="varsayım",kalip="görselli",z="orta",g="P16",
  k="Ailesiyle pikniğe giden Cem, yakınındaki iki ailenin yiyeceklerini saklama biçimini gözlemleyip çizdi.\n\n**1. ailenin yiyecekleri akşama kadar bu biçimde bekletilip yenirse aşağıdakilerden hangisi beklenir?**",
  s=["Sıcakta mikroorganizmalar hızla çoğalır; bu yiyecekler sindirim sistemine zarar verebilir.",
     "Güneş ışığı mikropları öldürdüğü için yiyecekler daha güvenli hâle gelir.",
     "Yiyeceklerin yalnız rengi değişir; sağlık açısından bir değişiklik olmaz.",
     "Yiyecekler, 2. ailenin soğutucu çantadaki yiyeceklerinden daha uzun süre bozulmadan kalır."],
  cel=[None,"Güneş, açıktaki yemeği ısıtır; sıcaklık mikroorganizmaların çoğalmasını hızlandırır.",
       "Bozulma her zaman gözle görülmez; görünüşü değişmeyen yiyecek de mikroplu olabilir.",
       "Soğuk ortam bozulmayı yavaşlatır; buz kalıplı, kapaklı kaplar yiyecekleri daha uzun korur."],
  coz="Çizimde 1. ailenin mayonezli salata, köfte ve yoğurtlu yiyecekleri öğle güneşinde, kapaksız ve sinekli biçimde beklemektedir. Sıcak ortamda mikroorganizmalar hızla çoğalır; bu yiyecekler yenirse sindirim sistemi sağlığı bozulabilir. 2. aile yiyeceklerini gölgede, buz kalıplı soğutucu çantada ve kapaklı kaplarda saklamaktadır; 'güneş mikropları öldürür' çeldiricisi ısınmanın çoğalmayı hızlandırdığını gözden kaçırır.")

t(tip="karar-tercih",kalip="görselli",z="zor",g="P17",
  k="Nazlı, genel ağda bulduğu bilgileri bir akış şemasıyla değerlendiriyor.\n1. bilgi: Bir takviye satıcısının sitesinde 'Ürünümüz bağırsakları bir günde temizler.' yazıyor.\n2. bilgi: 'Yemekte acele etmeyin.' önerisi hem Sağlık Bakanlığının sitesinde hem de ders kitabında yer alıyor.\n\n**Akış şemasını doğru izleyen Nazlı, bu iki bilgiyi sırasıyla nasıl değerlendirir?**",
  s=["1. bilgiyi kullanmaz; 2. bilgiyi kaydedip kullanır.",
     "1. bilgiyi uzmana sorar; 2. bilgiyi kaydedip kullanır.",
     "1. bilgiyi kaydedip kullanır; 2. bilgiyi kullanmaz.",
     "İki bilgiyi de uzmana sorduktan sonra karar verir."],
  cel=[None,"Uzmana sorma kutusuna, kaynak güvenilir olduğu hâlde bilgi başka kaynakta bulunmadığında ulaşılır; satıcı sitesi ilk sorudan geçemez.",
       "Sıralama ters çevrilmiştir; satıcı sitesi resmî kurum ya da uzman değildir.",
       "2. bilgi iki güvenilir kaynakta yer aldığından şemada doğrudan 'kaydet ve kullan' sonucuna gider."],
  coz="Şemadaki ilk soru kaynağın resmî kurum, üniversite ya da alan uzmanı olup olmadığıdır. Takviye satıcısı bunlardan biri olmadığı için 1. bilgi 'Hayır' okuyla 'Bilgiyi kullanma' sonucuna gider. 2. bilgi Sağlık Bakanlığından alındığı ve ders kitabında da aynı biçimde geçtiği için iki sorudan da 'Evet' alarak 'Bilgiyi kaydet ve kullan' sonucuna ulaşır.")

t(tip='görüş değerlendirme',
  kalip='bağlam',
  z='orta',
  k='Bir diyetisyen iftar için üç öneride bulunuyor: acele etmeden yemek, lifli besinlere yer vermek ve suyu sahura kadar bölerek içmek. Dört kuzen iftarını şöyle anlatıyor:\nBatu: Yavaş yedim, sebze yemeği aldım, suyumun tamamını iftarda içtim.\nLara: Çorbadan sonra ara verdim, sebze yemeği aldım, suyumu geceye yaydım.\nMete: Uzun uzun çiğnedim, kızartma ve beyaz ekmek yedim, suyumu bölerek içtim.\nSu: Sebze yemeğimi beş dakikada bitirdim, suyumu sahura kadar bölerek içtim.\n\n**Diyetisyenin üç önerisine de uyan kuzen hangisidir?**',
  s=['Batu', 'Lara', 'Mete', 'Su'],
  cel=['Yeterli su içmeyi yeterli bulur; Batu suyunu bölerek değil, tek seferde içmiştir.', None, 'Yavaş yemeyi ve suyu görür; kızartma ile beyaz ekmeğin lif bakımından fakir olduğunu kaçırır.', 'Lifi ve suyu görür; yemeğini beş dakikada bitirmesi acele yediğini gösterir.'],
  coz='Lara çorbadan sonra ara vererek yavaş yemiş, lifli olan sebze yemeğini seçmiş ve suyunu geceye yaymıştır. Batu suyu tek seferde içmiş, Mete lifli besin yememiş, Su ise yemeğini çok hızlı bitirmiştir.',
  kurgu='KG8',
  sira=True,
  dogru='Lara')

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P18",
  k="7-A sınıfında 28 öğrenci vardır. Sınıf, 'Sağlıklı Sindirim Haftası' kampanyasından önce ve sonra üç davranışı gösteren öğrencileri saydı.\n\n**Grafiğe göre kampanyanın etkisiyle ilgili hangi yorum doğrudur?**",
  s=["Yemekte ekran kullanan öğrenci sayısı azalmış, diğer iki davranışı gösterenlerin sayısı artmıştır.",
     "Kampanyadan sonra sınıftaki bütün öğrenciler kahvaltı yapmaya başlamıştır.",
     "Kampanyadan sonraki en büyük artış kahvaltı yapan öğrencilerde görülmüştür.",
     "Yemekte ekran kullanan öğrenci sayısı kampanyadan sonra artmıştır."],
  cel=[None,"Kahvaltı yapan öğrenci sayısı 22'dir; sınıfta 28 öğrenci olduğundan 6 öğrenci hâlâ kahvaltı yapmamaktadır.",
       "Kahvaltıda artış 8 (14→22), su içmede 10'dur (8→18); en büyük artış su içmededir.",
       "Grafikte ekran kullanan öğrenci sayısı 20'den 12'ye düşmüştür."],
  coz="Grafikte kahvaltı yapan öğrenci sayısı 14'ten 22'ye, günde 6 bardak su içen sayısı 8'den 18'e çıkmış; yemekte ekran kullanan sayısı 20'den 12'ye inmiştir. Ekran kullanımı zararlı bir davranış olduğu için azalması da olumlu bir değişimdir. 'En büyük artış kahvaltıda' çeldiricisi sütun yüksekliğine bakıp farkı hesaplamayan öğrenciyi yakalar.")

t(tip="deney tasarımı",kalip="bağlam",z="orta",
  k="Zehra, 'Yemeği yavaş yemek tokluk hissini etkiler mi?' sorusunu araştırmak için okulunda bir anket yapmayı planlıyor.\n\n**Zehra'nın anketinden güvenilir bir sonuç çıkarabilmesi için hangisini yapması en uygundur?**",
  s=["Çok sayıda öğrenciye aynı soruları aynı biçimde sorup cevapları yazılı kaydetmek",
     "Yalnız en yakın arkadaşına sorup onun cevabını bütün okula genellemek",
     "Soruları her öğrenciye farklı biçimde sorarak çeşitlilik sağlamak",
     "Cevapları yazmadan aklında tutup sonunda genel bir izlenimle karar vermek"],
  cel=[None,"Tek kişinin cevabı genellenemez; sonuç o kişiye özgü olabilir.",
       "Sorular farklı sorulursa cevaplar karşılaştırılamaz; herkese aynı soru sorulmalıdır.",
       "Kaydedilmeyen veriler unutulabilir ya da yanlış hatırlanabilir; sonuç güvenilir olmaz."],
  coz="Bir anketin güvenilir olması için yeterli sayıda kişiye ulaşılmalı, herkese aynı sorular aynı biçimde sorulmalı ve cevaplar kaydedilmelidir. Böylece veriler karşılaştırılabilir ve başkaları tarafından kontrol edilebilir. 'Soruları farklı biçimde sormak' çeşitlilik gibi görünse de cevapların karşılaştırılmasını engellediği için en güçlü çeldiricidir.")

t(tip="sınıflandırma",kalip="görselli",z="kolay",g="P19",
  k="Fen öğretmeni, bilgi edinme yollarını tanıtmak için dört öğrencinin sağlıklı beslenme hakkında bilgi topladığı anları çizdi. Öğrencilerden bu yolları 'basılı kaynak' ve 'alan uzmanıyla görüşme' başlıkları altında sınıflandırmaları istendi.\n\n**Çizimlerden hangileri sırasıyla bu iki başlığa örnektir?**",
  s=["1 ve 2","2 ve 1","1 ve 4","3 ve 2"],
  cel=[None,"Sıra ters verilmiştir; kütüphanede okunan kitap basılı kaynaktır (1), diyetisyenle konuşmak uzman görüşmesidir (2).",
       "4. çizimdeki sınıf arkadaşı alan uzmanı değildir.",
       "3. çizimdeki televizyon reklamı basılı bir kaynak değildir; amacı ürün tanıtmaktır."],
  coz="1. çizimde öğrenci kütüphanede basılı bir beslenme kitabı okumaktadır; bu basılı kaynaktır. 2. çizimde öğrenci beyaz önlüklü bir diyetisyenle görüşüp not almaktadır; bu alan uzmanıyla görüşmedir. 3. çizimdeki reklam ve 4. çizimdeki arkadaş sohbeti bu iki başlığa girmez; reklam ayrıca satış amaçlı olduğu için güvenilir bilgi kaynağı sayılmaz.")

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P20",
  k="Beden eğitimi öğretmeni, sağlıklı yaşam dersinde iki farklı yemek yeme durumunu gösteren çizimi tahtaya yansıttı.\n\n**Çizimdeki iki durumu karşılaştıran öğrencilerden hangisinin açıklaması doğrudur?**",
  s=["K'deki kişiler yemeğe odaklandığı için lokmalarını daha iyi çiğneyebilir.",
     "L'deki çocuk hızlı yürüdüğü için besinleri daha iyi sindirir.",
     "K'deki kişiler daha yavaş yediği için sindirimleri zorlaşır.",
     "İki durum arasında sindirim sağlığı bakımından bir fark yoktur."],
  cel=[None,"Yürürken ve telefona bakarken büyük lokmalar alan çocuk iyi çiğneyemez; hızlı yürümek sindirimi iyileştirmez.",
       "Yavaş ve sakin yemek, iyi çiğnemeye ve tokluğun fark edilmesine yardım eder; sindirimi zorlaştırmaz.",
       "Dikkatli ve yavaş yemek ile dikkati dağılmış hâlde hızla yemek sindirim açısından farklıdır."],
  coz="K'de aile, televizyon kapalıyken masada sakin biçimde yemek yemektedir; L'de çocuk kalabalık bir kaldırımda hızla yürürken telefona bakıp büyük bir lokma almaktadır. Yemeğe odaklanan kişi lokmalarını daha iyi çiğner ve tokluğunu daha kolay fark eder. 'L'deki çocuk daha iyi sindirir' seçeneği hareketin her zaman sindirime yararlı olduğu yanılgısına dayanır.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P21",
  k="Bir araştırma grubu, 200 ortaokul öğrencisini günlük ekran sürelerine göre dört gruba ayırdı ve her grubun ortalama hareket süresini ve paketli atıştırmalık tüketimini tabloya yazdı.\n\n**Tablodaki sonuçlara göre uzun ekran süresinin sindirim sağlığını olumsuz etkileyebilmesinin iki nedeni hangisidir?**",
  s=["Hareket süresini azaltması ve paketli atıştırmalık tüketimini artırması",
     "Su tüketimini ve uyku süresini artırması",
     "Hareket süresini artırıp paketli atıştırmalık tüketimini azaltması",
     "Diş fırçalama sıklığını ve öğün sayısını azaltması"],
  cel=[None,"Tabloda su tüketimi ve uyku süresiyle ilgili veri yoktur.",
       "Ekran süresi arttıkça hareket süresi 7 saatten 1 saate düşmüş, atıştırmalık 1'den 5'e çıkmıştır; yönler ters verilmiştir.",
       "Tablo diş fırçalama ya da öğün sayısıyla ilgili bilgi içermez."],
  coz="Tabloda günlük ekran süresi arttıkça haftalık hareket süresi 7 saatten 1 saate inmiş, günlük paketli atıştırmalık 1 adetten 5 adede çıkmıştır. Hareketsizlik bağırsak hareketlerini yavaşlatabilir; paketli atıştırmalıklar ise genellikle lif bakımından fakir, yağ, şeker ve tuz bakımından zengindir. 'Su ve uyku' seçeneği doğru olabilecek bilgiler içerse de tabloda bu verilerin bulunmadığı gözden kaçırılmıştır.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P22",
  k="Okul hemşiresi, el yıkamanın önemini göstermek için öğrencinin ellerine mikropları temsil eden parlak simler sürdü ve üç aşamada ellerin görünümünü çizdirdi.\n\n**Hemşirenin etkinliğinden çıkarılabilecek en uygun sonuç hangisidir?**",
  s=["Elleri sabunla ovarak yıkamak, yalnız suyla çalkalamaktan daha etkilidir.",
     "Ellerde gözle görülür kir yoksa yıkamaya gerek yoktur.",
     "Suyla kısa süre çalkalamak elleri tamamen temizler.",
     "Ellerdeki simlerin miktarı yıkama yönteminden etkilenmez."],
  cel=[None,"Mikroplar gözle görülmez; simler bunu temsil etmek için kullanılmıştır.",
       "2. aşamada yalnız suyla çalkalanan ellerde simlerin yaklaşık yarısı kalmıştır.",
       "2. ve 3. aşamalar arasında sim miktarı açıkça farklıdır; yıkama yöntemi sonucu etkilemiştir."],
  coz="1. aşamada eller simle kaplıdır; 2. aşamada yalnız suyla çalkalandığında simlerin yaklaşık yarısı avuç içinde, parmak aralarında ve tırnak çevresinde kalmıştır. 3. aşamada sabunla ovalanarak yıkanan ellerde neredeyse hiç sim kalmamıştır. Yemekten önce elleri sabunla yıkamak, ağız yoluyla sindirim sistemine mikrop girmesini azaltır.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P23",
  k="Beslenme uzmanı, ortaokul öğrencilerine gün içinde yaklaşık 6-8 bardak su içmelerini öneriyor. Ece ve Tolga, bir gün boyunca o saate kadar içtikleri toplam su miktarını grafiğe işledi.\n\n**Tolga saat 14.00'ten sonra Ece'yle aynı hızda su içseydi gün sonunda ne olurdu?**",
  s=["Toplamı 4 bardak olur, önerilenin altında kalırdı.",
     "Toplamı 7 bardak olur, önerilen aralığa girerdi.",
     "Toplamı 3 bardak olur, önerilenin altında kalırdı.",
     "Toplamı 6 bardak olur, önerilen aralığa girerdi."],
  cel=[None,"Tolga'nın Ece'nin toplamına yetişeceğini sanır; aynı hızda içmek aradaki 3 bardaklık farkı kapatmaz.",
       "Ya gerçek durumu okur ya da yalnız eklenen 3 bardağı alır; 14.00'e kadar içilen 1 bardağı unutur.",
       "Eklenecek suyu saat sayısı kadar, yani 6 saatte 6 bardak sanır; Ece 2 saatte 1 bardak içmektedir."],
  coz="Ece her 2 saatte 1 bardak içmektedir; 14.00 ile 20.00 arasında toplamı 4'ten 7'ye, yani 3 bardak artmıştır. Tolga'nın 14.00'teki toplamı 1 bardaktır; aynı hızda içseydi 1 + 3 = 4 bardağa ulaşırdı. Bu değer önerilen 6-8 bardağın altındadır.",kurgu='KG5')

t(tip="karar-tercih",kalip="görselli",z="orta",g="P24",
  k="Diyetisyen, Kuzey'in akşam tabağının içeriğini önerilen tabak modeliyle karşılaştıran iki daire grafiği hazırladı.\n\n**Kuzey'in tabağını önerilen tabağa yaklaştırmak için yapılacak en uygun değişiklik hangisidir?**",
  s=["Patates kızartmasını azaltıp sebze ve meyve payını artırmak",
     "Et payını artırıp sebzeyi tabaktan tamamen çıkarmak",
     "Beyaz ekmeği artırıp kızartmayı aynı bırakmak",
     "Tabağın oranlarını değiştirmeden yemeği daha hızlı yemek"],
  cel=[None,"Önerilen tabakta sebze en büyük paya (%35) sahiptir; sebzeyi çıkarmak tabağı modelden uzaklaştırır.",
       "Önerilen tabakta beyaz ekmek değil tam tahıl vardır; kızartma ise modelde hiç yer almaz.",
       "Hızlı yemek oranları değiştirmez ve iyi çiğnemeyi engeller."],
  coz="Önerilen tabakta sebze %35, tam tahıl %25, protein %25 ve meyve %15 yer tutar. Kuzey'in tabağında patates kızartması %45 ile en büyük paya sahipken sebze yalnız %5'tir ve hiç meyve yoktur. Kızartmayı azaltıp sebze ve meyve payını artırmak tabağı modele en çok yaklaştıran değişikliktir.")

t(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P25",
  k="Sindirim sağlığı ünitesinin sonunda öğretmen bir tanılayıcı dallanmış ağaç hazırladı. Öğrenci ilk ifadeden başlıyor; ifadeyi doğru bulursa D, yanlış bulursa Y okunu izleyerek bir çıkışa ulaşıyor.\n\n**İfadelerin hepsini doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?**",
  s=["3","1","4","7"],
  cel=[None,"İkinci ifadeye (yemekten hemen sonra ağır egzersiz) D diyen öğrenci 'Öğün atlamak...' ifadesine geçer; ona da D derse 1. çıkışa ulaşır.",
       "'Alan uzmanına danışılabilir' ifadesine Y diyen öğrenci 4. çıkışa ulaşır; oysa bu ifade doğrudur.",
       "İlk ifadeye Y diyen öğrenci alt dala geçer; lifli besinlerin yararını bilmeyen öğrenci 7. çıkışa ulaşabilir."],
  coz="'Lifli besinler bağırsakların düzenli çalışmasına yardım eder.' ifadesi doğrudur; D okuyla 'Yemekten hemen sonra ağır egzersiz...' ifadesine geçilir. Bu ifade yanlış olduğundan Y okuyla 'Bir bilgiyi doğrulamak için alan uzmanına danışılabilir.' ifadesine ulaşılır; bu doğru olduğundan D okuyla 3. çıkışa varılır. 1. çıkış en güçlü çeldiricidir; yemekten sonra ağır egzersizin sindirimi hızlandırdığını sanan öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P26",
  k="Teneffüste kantine giden Yiğit, sindirim sağlığına uygun ve lif ya da besin değeri yüksek iki atıştırmalık seçmek istiyor. Kantin tezgâhındaki ürünler işaretlerle gösterilmiştir.\n\n**Yiğit'in seçmesi en uygun olan iki ürün hangi işaretlerle gösterilmiştir?**",
  s=["Yıldız ve kare","Yıldız ve üçgen","Üçgen ve daire","Daire ve kare"],
  cel=[None,"Üçgen paketli cipstir; yağ ve tuz bakımından zengin, lif bakımından fakirdir.",
       "Cips ve gazlı içecek, sindirim sağlığı için en az uygun iki üründür.",
       "Daire gazlı içeceği gösterir; fazla şeker içerir ve suyun yerini tutmaz."],
  coz="Tezgâhta yıldız taze meyve sepetini, kare sade ayranı, üçgen cipsleri, daire gazlı içecekleri gösterir. Bütün meyve lif ve vitamin, ayran ise sıvı ve besin öğesi sağlar. Cips yağ ve tuz, gazlı içecek ise şeker bakımından zengindir; bu ürünler sık tüketildiğinde sindirim sağlığını olumsuz etkiler.")

t(tip="hata bulma",kalip="görselli",z="zor",g="P27",
  k="Sena, sindirim sağlığıyla ilgili dört siteyi öğretmeninin verdiği dört ölçüte göre değerlendirip tabloya işledi. Ardından 'Yalnız güncel olmalarına baktım; K ve M de güvenilir.' diye not düştü.\n\n**Sena'nın vardığı sonuçtaki hata hangisidir?**",
  s=["Tek bir ölçüte bakmış; K satış amaçlı, M ise yazarsız ve kaynaksız olduğu için güvenilir sayılamaz.",
     "Güncellik ölçütüne hiç bakmamış; K ve M son üç yılda güncellenmemiştir.",
     "L'yi güvenilir saymamıştır; oysa L hiçbir ölçütü karşılamamaktadır.",
     "N'yi K ve M'den daha güvenilir bulmuştur; oysa N hiçbir ölçütü karşılamaz."],
  cel=[None,"Tabloda K ve M'nin güncellik sütununda ✓ vardır; ikisi de güncellenmiştir.",
       "L dört ölçütün hepsini karşılamaktadır; en güvenilir site L'dir.",
       "N'nin yazarı bellidir ve satış amacı yoktur; iki ölçütü karşılamaktadır."],
  coz="Tabloda K'nin 'Satış amacı yok' sütununda ✗ vardır, yani site ürün satmaktadır. M ise yazarı belli olmayan ve kaynakça göstermeyen bir sitedir; yalnız güncellik ölçütünü karşılar. Bir kaynağın güvenilirliğine tek bir ölçüte bakılarak karar verilmez; dört ölçütün hepsini karşılayan L en güvenilir sitedir.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P28",
  k="Diyetisyen Banu Hanım, danışanına bol su içmesini ve lifli besinleri artırmasını öneriyor. Danışanına önerisini açıklarken sindirim sistemi şemasında bir organı gösteriyor.\n\n**Banu Hanım'ın önerisini en çok ilişkilendireceği organ ve gerekçesi hangi seçenekte doğru verilmiştir?**",
  s=["N; atıklar burada ilerlerken su emilir, lif ve su atıkların kolay ilerlemesini sağlar.",
     "K; besinler burada dişlerle çiğnenerek küçük parçalara ayrılır.",
     "L; besinler burada sindirim sıvılarıyla karışarak bulamaç hâline gelir.",
     "M; sindirilmiş besinler burada kana geçer."],
  cel=[None,"Ağızdaki çiğneme önemli olsa da su ve lif önerisinin asıl etkisi atıkların ilerlediği bölümle ilgilidir.",
       "Mide besinleri sindirim sıvılarıyla karıştırır; atıkların ilerlemesi ve su emilimi burada olmaz.",
       "Besinlerin kana geçişi ince bağırsakta olur; öneri ise atıkların düzenli atılmasıyla ilgilidir."],
  coz="Şemada K ağzı, L mideyi, M ince bağırsağı, N kalın bağırsağı gösterir. Kalın bağırsakta sindirilemeyen atıklardan su emilir ve atıklar dışarı atılmak üzere ilerler. Yeterli su atıkların yumuşak kalmasını, lifler ise bağırsak hareketlerinin desteklenmesini sağlar; M'yi seçen öğrenci emilimi atıkların ilerlemesiyle karıştırmaktadır.")

CIZ["P57"]=kartlar([("K","Su içmeyi sever misiniz?"),("L","Dün kaç bardak su içtiniz?"),("M","Su içmek sindirime nasıl yardım eder?"),("N","Az su içmek kötü bir alışkanlık değil mi?")])
t(tip='gerekli bilgi',
  kalip='görselli',
  z='orta',
  k='Sınıf gazetesi için araştırma yapan dört öğrenci, 7. sınıfların bir günde içtiği su miktarını sayılarla gösteren bir grafik çizmek istiyor. Her biri ankete konacak bir soru önerdi ve sorusunu bir karta yazdı.\n\n**Grafik için gereken veriyi hangi karttaki soru sağlar?**',
  s=['K', 'L', 'M', 'N'],
  cel=["Konunun su olmasını yeterli bulur; bu sorunun cevabı 'evet' ya da 'hayır'dır, miktar bildirmez.", None, 'Bilgi ölçen soruyu alışkanlık ölçen soru sanır; suyun yararını bilmek ne kadar içildiğini göstermez.', 'Cevabı içine yerleştirilmiş soruyu uygun bulur; bu soru cevaplayanı yönlendirir ve miktar sormaz.'],
  coz='Grafik için her öğrenciden bir sayı alınmalıdır. L kartı belirli bir gün için bardak sayısını sorar; cevaplar karşılaştırılıp grafiğe aktarılabilir. K beğeniyi, M bilgiyi sorar; N ise cevaplayanı belirli bir cevaba yönlendirir.',
  g='P57',
  kurgu='KG9',
  islev='Öğrenci anket sorularını yalnız görselden okur.',
  sira=True,
  dogru='L')

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P30",
  k="Bir spor kulübü antrenörü, 'Yemekten sonra hafif hareket yararlıdır ama ağır egzersiz için beklemek gerekir.' bilgisini anlatmak üzere üç durum çizdi.\n\n**Antrenörün bilgisine göre çizimdeki hangi çocuğun davranışı sindirim sağlığına uygundur?**",
  s=["L","K","M","K ve M"],
  cel=[None,"K'deki çocuk öğle yemeğinin hemen ardından yoğun bir maça katılmıştır; bu ağır egzersizdir.",
       "M'deki çocuk yemekten hemen sonra uzanmıştır; bu da önerilmez.",
       "İki davranış da bilgiye aykırıdır: biri ağır egzersiz, öbürü hemen uzanmadır."],
  coz="K'de çocuk yemekten hemen sonra terleyerek yoğun maç oynamakta, M'de büyük bir yemekten hemen sonra kanepeye uzanmaktadır. L'de ise akşam yemeğinden sonra ailesiyle yavaş bir yürüyüş yapmaktadır. Antrenörün bilgisine göre yemekten sonra hafif hareket uygundur; ağır egzersiz ve hemen uzanmak sindirim sağlığını olumsuz etkiler.")

t(tip="karar-tercih",kalip="grafikli",z="orta",g="P31",
  k="Sindirim sağlığı ödevini teslim eden 30 öğrenci, bilgiyi en çok hangi kaynaktan edindiklerini işaretledi; fen öğretmeni sonuçları sütun grafiğe aktardı.\n\n**Öğretmenin bu grafiğe bakarak sınıfa yapacağı en uygun öneri hangisidir?**",
  s=["Bilgiler resmî sitelerden, basılı kaynaklardan ve uzmanlardan da toplanmalı ve doğrulanmalıdır.",
     "En çok kullanılan kaynak sosyal medya olduğuna göre en güvenilir kaynak odur.",
     "Uzman görüşmesini yalnız 2 öğrenci yaptığına göre bu yol gereksizdir.",
     "Aile büyüklerinden alınan bilgiler hiçbir zaman doğru olmadığı için kullanılmamalıdır."],
  cel=[None,"Bir kaynağın çok kullanılması güvenilir olduğunu göstermez.",
       "Az kullanılması gereksiz olduğunu göstermez; uzman görüşü en güvenilir doğrulama yollarından biridir.",
       "Aile büyüklerinin bilgisi doğru da olabilir; ancak güvenilir bir kaynakla doğrulanmalıdır."],
  coz="Grafikte 30 öğrenciden 14'ü bilgiyi sosyal medyadan almış, resmî sağlık sitelerini 4, uzman görüşmesini yalnız 2 öğrenci kullanmıştır. Sosyal medyadaki bilgilerin kaynağı çoğu zaman belirsizdir; bu nedenle öğretmenin güvenilir kaynakları ve doğrulamayı önermesi gerekir. 'En çok kullanılan en güvenilirdir' seçeneği sık rastlanan bir yanılgıdır.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",g="P32",sira=True,dogru="I ve III",
  k="Selim ile Eda, bir gün boyunca yedikleri her şeyi beslenme günlüğüne yazdı; öğretmenleri iki günlüğü bir tabloda birleştirdi. Öğrenciler tabloya bakarak şu yorumları yaptı:\nI. Selim'in günlük beslenmesinde lifli besinler Eda'nınkinden azdır.\nII. Eda akşam yemeğini Selim'den daha geç saatte yemiştir.\nIII. Selim'in kahvaltıyı atlaması öğün düzenini bozmuştur.\n\n**Beslenme günlüklerine dayanan bu yorumlardan hangileri doğrudur?**",
  s=ONC,
  cel=["III. yorum da doğrudur; Selim kahvaltıyı atlamıştır.","II. yorum yanlıştır; Eda saat 19.00'da, Selim 23.00'te akşam yemeği yemiştir.",None,
       "I. yorum doğrudur; II. yorum ise saatlerin ters okunmasıyla yapılmıştır."],
  coz="Eda'nın günlüğünde tam buğday ekmeği, domates, elma, mercimek, salata ve sebze yemeği gibi lifli besinler vardır; Selim'in günlüğünde ise cips, hamburger, kızartma ve makarna yer alır (I doğru). Selim kahvaltıyı atlamıştır; bu da öğün düzenini bozar (III doğru). Akşam yemeği saatleri Eda'da 19.00, Selim'de 23.00 olduğu için II yanlıştır.")

t(tip="görüş değerlendirme",kalip="görselli",z="zor",g="P33",
  k="Bir öğrenci grubu, sindirim sağlığı afişinin taslağını hazırlayıp sınıfa sundu. Arkadaşları taslak hakkında şu görüşleri bildirdi:\nAyşe: 'Su iç' kutusu gereksiz, çıkarılmalı.\nEmre: 'Hareket et' kutusundaki öneri yanlış; yemekten sonra ağır egzersiz yerine hafif yürüyüş önerilmeli.\nCan: 'Temizlik' kutusundaki öneri yanlış; meyveler yıkanınca besin değerini tamamen kaybeder.\nDuru: 'Çiğne' kutusu yanlış; iyi çiğnemek sindirimi yavaşlatır.\n\n**Afiş taslağı hakkındaki görüşlerden hangisi doğrudur?**",
  s=["Emre'nin görüşü","Ayşe'nin görüşü","Can'ın görüşü","Duru'nun görüşü"],
  cel=[None,"Yeterli su içmek sindirimi kolaylaştırır; bu kutu afişte yer almalıdır.",
       "Yıkamak meyvelerin besin değerini yok etmez; yüzeydeki toprak ve mikropları uzaklaştırır.",
       "İyi çiğnemek besinleri küçük parçalara ayırarak sindirimi kolaylaştırır."],
  coz="Taslaktaki 'Hareket et' kutusunda yemekten hemen sonra koşarak sindirimin hızlandırılması önerilmiştir; bu bilgi yanlıştır. Ağır egzersiz kanı kaslara yönelterek sindirimi zorlaştırabilir; bu nedenle Emre'nin hafif yürüyüş önerisi doğrudur. Diğer üç kutudaki öneriler doğru olduğu için Ayşe, Can ve Duru'nun görüşleri bilimsel bilgilerle desteklenmez.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P34",
  k="Ağız ve diş sağlığı haftasında okul hemşiresi, aynı öğrencinin günlük üç alışkanlığını gösteren bir çizim hazırladı.\n\n**Hangi karedeki alışkanlık uzun süre devam ederse besinlerin iyi çiğnenmesi zamanla zorlaşabilir?**",
  s=["L","K","M","K ve M"],
  cel=[None,"K'de öğrenci kum saatiyle süre tutarak dişlerini özenle fırçalamaktadır; bu diş sağlığını korur.",
       "M'de yemekten sonra su içilmektedir; bu, dişlere ve sindirime zarar veren bir alışkanlık değildir.",
       "K ve M'deki alışkanlıklar diş sağlığını korur; çiğnemeyi zorlaştırmaz."],
  coz="L karesinde öğrenci gece yatağında şeker yemekte, diş fırçası ise kullanılmadan bardakta durmaktadır. Şekerli besinlerden sonra dişlerin fırçalanmaması zamanla diş çürümesine yol açabilir. Sağlıksız dişlerle besinler iyi çiğnenemez; böylece sindirimin ağızdaki ilk basamağı, yani fiziksel sindirim aksar.")

t(tip="deney tasarımı",kalip="görselli",z="zor",g="P35",
  k="Eylül, 'Yemekten sonra hafif yürüyüş yapanlar midelerinde daha az ağırlık hisseder.' hipotezini sınamak için bir plan hazırladı.\n\n**Eylül'ün planında bağımsız değişken ve sabit tutulan değişken hangi seçenekte doğru verilmiştir?**",
  s=["Yemekten sonraki etkinlik; yenen menü","Ağırlık hissi puanı; yemekten sonraki etkinlik",
     "Kişi sayısı; ağırlık hissi puanı","Yenen menü; yemekten sonraki etkinlik"],
  cel=[None,"Ağırlık hissi ölçülen, yani bağımlı değişkendir; yemekten sonraki etkinlik ise iki grupta farklıdır, sabit değildir.",
       "Kişi sayısı iki grupta aynıdır ama araştırmacının değiştirdiği değişken değildir; ağırlık hissi ise ölçülen değişkendir.",
       "Bağımsız ve sabit değişkenler yer değiştirmiştir; menü iki grupta aynıdır."],
  coz="Planda iki grup arasındaki tek bilinçli fark, yemekten sonraki 15 dakikada yapılan etkinliktir (hafif yürüyüş ya da oturma); bu bağımsız değişkendir. Ölçülen ağırlık hissi puanı bağımlı değişkendir. Yenen menü ve kişi sayısı iki grupta aynı tutulmuştur; menünün aynı olması, farkın yemekten değil etkinlikten kaynaklandığını gösterebilmek için gereklidir.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P36",
  k="Mutfak dolabını düzenleyen Gizem'in annesi, dolaptaki dört ürünü kontrol ediyor; ürünler işaretlerle gösterilmiştir.\n\n**Hangi işaretli ürünler sindirim sistemi sağlığı için tüketilmeden atılmalıdır?**",
  s=["Yıldız ve üçgen","Yıldız ve daire","Üçgen ve kare","Daire ve kare"],
  cel=[None,"Daire taze ve parlak elmaları gösterir; tüketilebilir.",
       "Kare açılmamış, sağlam makarna paketini gösterir; tüketilebilir.",
       "Taze elmalar ve sağlam paketteki makarna bozulma belirtisi göstermez."],
  coz="Yıldızla gösterilen ekmek dilimlerinde yeşilimsi küf lekeleri vardır; küflü besinler sağlığa zarar verebilir. Üçgenle gösterilen konservenin kapakları dışa doğru şişmiştir; bu, içinde mikroorganizmaların çoğaldığını gösteren tehlikeli bir işarettir. Elmalar ve sağlam makarna paketi ise bozulma belirtisi taşımaz.")

t(tip="varsayım",kalip="grafikli",z="orta",g="P37",
  k="Bir beslenme dergisinde bazı içeceklerin yaklaşık şeker miktarları sütun grafikle verilmiştir. Eray her gün bir kutu gazlı içecek içmektedir.\n\n**Eray bu kutu yerine her gün bir bardak ayran içseydi, grafiğe göre günlük şeker alımı nasıl değişirdi?**",
  s=["Yaklaşık 31 g azalırdı.","Yaklaşık 35 g azalırdı.","Yaklaşık 13 g azalırdı.","Yaklaşık 4 g artardı."],
  cel=[None,"Ayranın da yaklaşık 4 g şeker içerdiği gözden kaçırılmış, ayran su gibi düşünülmüştür.",
       "Ayran yerine hazır meyve suyunun değeri (22 g) kullanılmıştır.",
       "Yalnız ayranın şeker miktarına bakılmış, gazlı içeceğin şekeri hesaba katılmamıştır."],
  coz="Grafikte bir kutu gazlı içecekte yaklaşık 35 g, bir bardak ayranda yaklaşık 4 g şeker vardır. Gazlı içecek yerine ayran içildiğinde günlük şeker alımı 35 - 4 = 31 g azalır. Fazla şeker hem diş sağlığını hem de beslenme dengesini bozduğu için bu değişiklik sindirim sağlığını destekler.")

CIZ["P58"]=etiket([("Ürün","Günlük süt (1 L)"),("Son tüketim tarihi","12 Mart"),("Saklama","2 - 6 °C arasında"),("Kutu açıldıktan sonra","2 gün içinde tüketiniz")])
t(tip='öncüllü çıkarım',
  kalip='görselli',
  z='zor',
  k="Cem, 5 Mart'ta açıp hemen buzdolabına koyduğu sütü 9 Mart'ta bardağına doldurmak üzere. Kutunun üzerindeki etiketi okuyunca şu sonuçları çıkarıyor:\nI. Etiketteki son tüketim tarihi henüz geçmemiştir.\nII. Kutu açıldıktan sonra tüketilmesi gereken süre aşılmıştır.\nIII. Buzdolabında beklediği için süt güvenle içilebilir.\n\n**Cem'in çıkardığı sonuçlardan hangileri doğrudur?**",
  s=['Yalnız I', 'I ve II', 'I ve III', 'II ve III'],
  cel=['Yalnız son tüketim tarihine bakar; süt açılalı 4 gün olmuştur, etiketteki 2 günlük süre aşılmıştır.', None, 'Son tüketim tarihi ile buzdolabını yeterli bulur; açılan kutuda mikroplar soğukta da yavaşça çoğalabilir.', "Sürenin aşıldığını görür ama III'le çeliştiğini fark etmez; süresi aşan süt güvenli sayılmaz."],
  coz="9 Mart, son tüketim tarihi olan 12 Mart'tan öncedir (I doğru). Süt 5 Mart'ta açılmıştır; 4 gün geçmiş, etiketteki 2 günlük süre aşılmıştır (II doğru). Soğuk ortam mikropların çoğalmasını yavaşlatır ama durdurmaz; III yanlıştır.",
  g='P58',
  kurgu='KG15',
  islev='Öğrenci tarih ve saklama bilgilerini yalnız görselden alır.',
  sira=True,
  dogru='I ve II')

t(tip="neden-sonuç",kalip="uzun şıklı",z="zor",
  k="Karaciğerin ürettiği safra, yağların sindirimine yardım eder. Bir beslenme uzmanı ise çok yağlı ve kızartılmış yiyeceklerin sık tüketilmesinin midede ağırlık hissine yol açabileceğini söylüyor.\n\n**Uzmanın uyarısının bilimsel açıklaması hangisidir?**",
  s=["Yağlı besinlerin sindirimi daha uzun sürer; bu besinler midede uzun süre kalarak ağırlık hissi oluşturabilir.",
     "Yağlar ağızda tamamen sindirildiği için mideye hiç besin ulaşmaz ve mide boş kalır.",
     "Kızartmalar lif bakımından çok zengin olduğundan bağırsaklar aşırı hızlı çalışır.",
     "Yağlı besinler karaciğerin safra üretmesini tamamen durdurarak sindirimi bitirir."],
  cel=[None,"Yağların sindirimi ağızda değil, büyük ölçüde ince bağırsakta safra ve pankreas sıvısının yardımıyla gerçekleşir.",
       "Kızartmalar genellikle lif bakımından fakirdir; ağırlık hissi lif fazlalığından kaynaklanmaz.",
       "Yağlı besinler safra üretimini durdurmaz; safra tam da yağların sindirimine yardım etmek için salgılanır."],
  coz="Yağların sindirimi büyük ölçüde ince bağırsakta, karaciğerin ürettiği safra ve pankreas sıvısı yardımıyla gerçekleşir ve diğer besinlere göre daha uzun sürer. Bu nedenle çok yağlı yiyecekler midede daha uzun süre kalarak ağırlık hissi oluşturabilir. 'Safra üretimi durur' çeldiricisi safranın görevini tersine çeviren bir yanılgıdır.")

t(tip='neden-sonuç',
  kalip='bağlam',
  z='zor',
  k="Derya, bağırsaklarının düzenli çalışması için yediği kepekli ekmeği ve kuru baklagili üç katına çıkarıyor. Ancak günde yalnız iki bardak su içmeyi sürdürüyor. Bir hafta sonra tuvalete çıkmakta daha çok zorlandığını söylüyor.\n\n**Derya'nın yaşadığı durumun nedeni hangisidir?**",
  s=['Lifler atıklarda su tutar; su az olunca atıklar yumuşak kalmaz.', 'Lifler ince bağırsakta emilir; kalın bağırsağa atık ulaşmaz.', 'Lifler mide öz suyunun üretimini durdurur; besinler sindirilmez.', 'Lifler kalın bağırsağın su emmesini durdurur; atıklar sulu kalır.'],
  cel=[None, 'Lifin de öbür besinler gibi kana geçtiğini sanır; lifler sindirilmeden kalın bağırsağa ulaşır.', 'Lifin sindirimi durduran bir madde olduğunu düşünür; lif mide öz suyunun üretimini durdurmaz.', 'Etkiyi tersine çevirir; atıklar sulu kalsaydı ilerlemeleri zorlaşmaz, kolaylaşırdı.'],
  coz='Lifler sindirilmeden kalın bağırsağa ulaşır, su tutarak atıkların yumuşak ve kolay ilerler olmasını sağlar. Su az içildiğinde bu etki gerçekleşemez, hacmi artan atıklar sertleşir. Bu yüzden lif artırılırken su da artırılmalıdır.',
  kurgu='KG17')

t(tip="hata bulma",kalip="uzun şıklı",z="orta",
  k="Kerem, beş kişiyle yaptığı görüşmede düzenli kahvaltı yapan üç kişinin hiç mide şikâyeti olmadığını öğrendi ve araştırma raporuna 'Kahvaltı yapan hiç kimse mide şikâyeti yaşamaz.' cümlesini yazdı.\n\n**Kerem'in raporundaki hata hangisidir?**",
  s=["Az sayıda kişiden elde ettiği sonucu bütün insanlara genellemiştir.",
     "Görüşme sonuçlarını kaydetmesi gereksiz bir işlemdir.",
     "Kahvaltının sindirim sağlığıyla hiçbir ilişkisi olmadığını gözden kaçırmıştır.",
     "Bilgiyi doğrulamak için uzmana değil sosyal medyaya başvurmalıydı."],
  cel=[None,"Sonuçların kaydedilmesi bilgi toplamanın önemli bir aşamasıdır; hata kayıtta değildir.",
       "Düzenli kahvaltı sindirim sağlığını destekler; hata bu ilişkide değil genellemededir.",
       "Sosyal medya, doğrulama için uzmandan daha güvenilir değildir."],
  coz="Kerem yalnız beş kişiyle görüşmüş ve bunlardan üçüne dayanarak 'hiç kimse' diye kesin bir genelleme yapmıştır. Bu kadar küçük bir gruptan bütün insanlar için kesin sonuç çıkarılamaz; ayrıca mide şikâyetinin başka nedenleri de olabilir. Doğru bir rapor, 'Görüştüğüm kişilerde...' gibi sınırlı bir ifade kullanmalı ve bilgiyi güvenilir kaynaklarla doğrulamalıdır.")

CIZ["P59"]=etiket([("Bilgi","Lifli besinler tokluk hissini uzatır."),("Kaynak","Bir internet sitesi"),("Erişim tarihi","3 Mart 2026"),("Doğrulama","Fen bilimleri ders kitabı")],gen=(5.2,1.9))
t(tip='hata bulma',
  kalip='görselli',
  z='kolay',
  k='Lale, sindirim sağlığı araştırmasında bulduğu bir bilgiyi kayıt fişine yazıyor. Fişi okuyan arkadaşı, bilginin alındığı yazıyı bulup kendisi de okumak istiyor ama fişteki bilgiyle yazıya ulaşamıyor.\n\n**Lale, arkadaşının yazıya ulaşabilmesi için fişin hangi bölümünü düzeltmelidir?**',
  s=['Kaynak bölümüne sitenin ve yazının adını eklemelidir.', 'Bilgi bölümündeki cümleyi kısaltıp bir başlık yazmalıdır.', 'Tarih bölümünden gün ve ayı silip yalnız yılı bırakmalıdır.', 'Doğrulama bölümüne ders kitabı yerine bir video yazmalıdır.'],
  cel=[None, 'Sorunu cümlenin uzunluğunda arar; bilgi kısaltılınca kaynağın nerede olduğu yine bilinmez.', 'Tarihi gereksiz ayrıntı sanır; erişim tarihi, değişebilen sitelerde bilginin izini sürmeyi kolaylaştırır.', 'Doğrulamayı kaynakla karıştırır; ders kitabı uygun bir doğrulama yoludur ve değiştirilmesi yazıyı buldurmaz.'],
  coz="Fişte bilgi, erişim tarihi ve doğrulama yolu açıkça yazılmıştır; kaynak için ise yalnız 'Bir internet sitesi' denmiştir. Sitenin ve yazının adı eklenirse başkaları da yazıyı bulup bilgiyi kontrol edebilir.",
  g='P59',
  kurgu='KG9',
  islev='Öğrenci kayıt fişinin bölümlerini yalnız görselden okur.')

t(tip="hipotez sınama",kalip="görselli",z="zor",g="P38",
  k="Ozan, 'Lifli kahvaltı yapan öğrenciler öğle yemeğine kadar daha az atıştırmalık yer.' hipotezini sınamak için 40 öğrenciyle anket yaptı ve sonuçları tabloya yazdı.\n\n**Tablodaki anket sonuçları Ozan'ın hipotezi hakkında ne söyler?**",
  s=["Hipotezi destekler; atıştırmalık yiyenlerin oranı en düşük lifli kahvaltı grubundadır.",
     "Hipotezi çürütür; atıştırmalık yiyen en az öğrenci kahvaltı yapmayanlar grubundadır.",
     "Hipotezi destekler; kahvaltı yapmayanların hiçbiri atıştırmalık yememiştir.",
     "Hipotez sınanamaz; gruplardaki öğrenci sayıları birbirine eşit değildir."],
  cel=[None,"Kahvaltı yapmayan 10 öğrenciden 8'i atıştırmalık yemiştir; oran olarak en yüksek grup budur. Sayıyı oranla karıştıran öğrenci bu seçeneği seçer.",
       "Kahvaltı yapmayan 10 öğrenciden 8'i atıştırmalık yemiştir; 'hiçbiri' ifadesi tabloyla çelişir.",
       "Grup büyüklükleri farklı olsa da oranlar (3/15, 9/15, 8/10) hesaplanarak karşılaştırma yapılabilir."],
  coz="Grupların büyüklükleri farklı olduğu için sayılar değil oranlar karşılaştırılmalıdır: lifli kahvaltı grubunda 15'te 3 (%20), lifsiz kahvaltı grubunda 15'te 9 (%60), kahvaltı yapmayanlarda 10'da 8 (%80) öğrenci atıştırmalık yemiştir. En düşük oran lifli kahvaltı grubundadır; veri hipotezi destekler. 'Kahvaltı yapmayanlarda en az' çeldiricisi 8'i 9'dan küçük görüp grup büyüklüğünü hesaba katmayan öğrenciyi yakalar.")

# ---------------------------------------------------------------- OYSS görselleri
CIZ.update({
 "P39":ekran("yemekten sonra spor",[
    ("1","www.sporla-zayifla-blog.com","Yemekten hemen sonra koşun, hızla yağ yakın!","Yazarı belirtilmemiş blog yazısı; sayfanın yanında spor içeceği reklamları var."),
    ("2","www.saglik.gov.tr","Fiziksel Etkinlik Rehberi - T.C. Sağlık Bakanlığı","Yaş gruplarına göre hareket önerileri; yemek ile egzersiz arasındaki süreye ilişkin bilgiler."),
    ("3","www.ornekhastanesi.edu.tr","Spor hekimi yazısı: Yemek ve egzersiz arasındaki süre","Üniversite hastanesinde çalışan bir spor hekiminin, kaynakları belirtilmiş yazısı."),
    ("4","video.paylasim.com","Tokken antrenman yaptım, hiçbir şey olmadı!","Bir kullanıcının kendi deneyimini anlattığı video (1,2 milyon izlenme).")]),
 "P41":takip(["Pzt","Sal","Çar","Per","Cum","Cmt","Paz"],
    [("Kahvaltı yaptım",[0,0,1,0,0,1,1]),("Sebze ya da meyve yedim",[1,0,0,1,0,0,1]),("En az 6 bardak su içtim",[1,1,1,1,1,1,0]),
     ("Yemekte ekran kullanmadım",[1,1,1,0,1,1,1])],gen=(6.4,2.6)),
 "P44":cubuk(["Ekrana\nbakarak","Ailesiyle\nsohbet ederek","Ayakta ya da\nyürürken","Sessizce,\nyalnız"],[12,9,5,4],"Öğrenci sayısı",renk="#a1887f",ylim=(0,15)),
 "P45":kartlar([("K","Limonlu su içmek mideyi bir günde tamamen temizler."),("L","Yeterli su içmek sindirime yardım eder."),
                ("M","Akşam altıdan sonra yenen her şey sindirilmeden yağa dönüşür.")],gen=(5.2,2.6)),
 "P49":tablo(["Röportaj sorusu","Diyetisyenin cevabı"],
    [["Günde kaç öğün yemeliyiz?","Üç ana öğün düzenli saatlerde yenmeli; gerekirse sağlıklı ara öğün eklenebilir."],
     ["Lifli besinler neden önemli?","Bağırsak hareketlerini destekler, tokluk hissini uzatır."],
     ["Yemekten ne kadar sonra yatılabilir?","Akşam yemeği ile uyku arasında en az 2-3 saat olmalıdır."],
     ["Su yerine gazlı içecek olur mu?","Olmaz; gazlı içecekler fazla şeker içerir, suyun yerini tutmaz."]],gen=(6.4,2.2)),
})
GEM.update({
 "P40":("Single scene: an open-air street market stall, front view, four separate situations at the same moment. (a) On the left, a tray of peeled and sliced watermelon and melon pieces lies uncovered in the sun, with several flies on and above the fruit. (b) In the middle, the seller takes coins from a customer with one bare hand while holding a piece of bread for a sandwich in the other bare hand. (c) On the right of the counter, a row of sealed, unopened plastic water bottles stands in the shade under the counter roof. (d) At the far right, beside a public drinking-water fountain, a girl rinses a whole apple under the running water. "+_ISARET+" Place a star at the uncovered fruit tray, a triangle at the seller's hands, a circle at the sealed water bottles and a square at the girl rinsing the apple. No text, letters, numbers or logos.",[]),
 "P43":("Three breakfast plates side by side on a kitchen table, seen from slightly above, same size plates. Plate 1: one sesame-covered Turkish simit (ring bread) and a can of fizzy cola next to the plate. Plate 2: a boiled egg cut in half, a slice of white cheese, tomato slices, cucumber slices, a few olives, one slice of whole-grain bread, and a glass of milk next to the plate. Plate 3: a piece of chocolate cake with chocolate frosting and a small carton of fruit juice with a straw next to the plate. No people. No text, letters, numbers or logos; leave an empty band under the plates.",["1. tabak","2. tabak","3. tabak"]),
 "P46":("A classroom wall poster drawn as four large pictograms in a 2-by-2 grid on a cream background with a thin orange border, simple and bold, no people's faces. Top-left: a clear glass of water with a few droplets. Top-right: a plate filled with colourful vegetables (broccoli, carrot slices, tomato) and a slice of whole-grain bread. Bottom-left: two hands being washed under a tap with soap bubbles. Bottom-right: a child running happily outdoors in sports clothes. Nothing else on the poster. No text, letters or numbers; leave an empty band under the poster.",["1","2","3","4"]),
 "P48":("Two open school lunch boxes side by side on a desk, seen from above, same size boxes. Box 1: a sandwich made of white bread with chocolate hazelnut spread visible, a wrapped packaged cream cake, and a can of fizzy orange soda. Box 2: a sandwich made of whole-grain bread with white cheese, lettuce and tomato visible, a handful of carrot sticks, apple slices, and a small bottle of plain water. No people. No text, letters, numbers or logos; leave an empty band under the boxes.",["1. beslenme çantası","2. beslenme çantası"]),
})

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

o(tip="kaynak değerlendirme",z="orta",g="P39",
  k="Ahmet, 'Yemekten ne kadar sonra spor yapılmalı?' sorusunun cevabını ararken genel ağda dört sonuçla karşılaştı ve ekran görüntüsünü kaydetti.",
  p=[("Arama sonuçlarından en güvenilir iki tanesinin numarasını yazınız ve seçiminizi iki ölçüte dayanarak açıklayınız.",
      "2 ve 3. 2. sonuç Sağlık Bakanlığının resmî sitesidir; 3. sonuç üniversite hastanesindeki bir spor hekiminin kaynaklı yazısıdır. Yazarı ya da kurumu bellidir, kaynak gösterilmiştir ve satış amacı yoktur.",4,
      "2 ve 3'ü seçip tek bir ölçüt (ör. yalnız 'resmî kurum') yazan öğrenciye 2 puan; ölçüt yazmadan yalnız doğru numaraları veren öğrenciye 1 puan verilir."),
     ("1. ve 4. sonuçlardaki bilgilerin afişte doğrudan kullanılmamasının nedenini her biri için ayrı ayrı yazınız.",
      "1. sonuç yazarı belli olmayan, reklam içeren bir blogdur; ürün satma amacı taşıyabilir. 4. sonuç tek bir kişinin deneyimidir; izlenme sayısının yüksek olması bilginin doğru olduğunu göstermez.",3,
      "Yalnız bir sonuç için doğru gerekçe yazan öğrenciye 2 puan; 4. sonuç için yalnız 'çok izlenmiş ama doğru değil' diyip nedenini açıklamayan öğrenciye o kısım için 1 puan verilir."),
     ("Ahmet'in bulduğu bilgiyi doğrulayabileceği iki yol yazınız.",
      "Bilgiyi başka bir güvenilir kaynakla (ders kitabı, resmî rehber) karşılaştırabilir; beden eğitimi öğretmenine, okul hemşiresine ya da bir hekime danışabilir.",3,
      "Tek bir uygun doğrulama yolu yazan öğrenciye 2 puan; 'internetten tekrar bakmak' gibi kaynağı belirtilmemiş bir yol yazana 1 puan verilir.")])

o(tip="araştırma tasarımı",z="zor",
  k="Yedinci sınıf öğrencisi Simge'ye 'Sindirim sistemimizi nasıl korurum?' başlıklı bir afiş hazırlama performans görevi verildi. Simge, afişi hazırlamadan önce bir araştırma planı yapmak istiyor.",
  p=[("Simge'nin araştırmasına yön verecek, cevabı araştırılabilir bir soru yazınız.",
      "Örnek: 'Ortaokul öğrencileri sindirim sistemi sağlığı için günlük hayatta hangi alışkanlıkları edinmelidir?' ya da 'Lifli besinler ve su tüketimi sindirim sistemi sağlığını nasıl etkiler?'",2,
      "Konuyla ilgili ama çok genel ya da evet-hayır biçiminde bir soru yazan öğrenciye 1 puan verilir."),
     ("Simge'nin bilgiye ulaşmak için kullanabileceği üç farklı türde araç yazınız ve her birinden ne tür bilgi elde edebileceğini belirtiniz.",
      "Güvenilir genel ağ adresi (ör. Sağlık Bakanlığı sitesi): beslenme ve öğün önerileri. Basılı kaynak (ders kitabı, beslenme rehberi): sindirim organları ve sağlıklı alışkanlıklar. Alan uzmanıyla görüşme (diyetisyen, okul hemşiresi): kişisel sorulara uzman cevabı.",4,
      "Üç türü doğru adlandırıp ne elde edeceğini yalnız birinde açıklayan öğrenciye 2 puan; iki türü açıklamalı yazana 3 puan; araç türü yerine aynı türden üç örnek (ör. üç site) yazana 1 puan verilir."),
     ("Simge'nin bulduğu bilgileri doğrulama yolunu ve kayıt formuna koyacağı başlıkları yazınız.",
      "Bilgiyi en az iki bağımsız güvenilir kaynakla karşılaştırmalı ya da öğretmene, alan uzmanına danışmalıdır. Kayıt formunda bilgi, kaynak, erişim tarihi ve doğrulama yolu başlıkları bulunmalıdır.",4,
      "Doğrulama yolunu doğru yazıp kayıt başlıklarından yalnız 1-2'sini veren öğrenciye 2 puan; yalnız kayıt başlıklarını eksiksiz yazana 2 puan verilir.")])

o(tip="gözlem yorumlama",z="kolay",g="P40",
  k="Hafta sonu pazara giden Dilan, bir tezgâhın çevresinde gördüğü dört durumu işaretleyerek çizdi.",
  p=[("İşaretli durumlardan sindirim sistemi sağlığı için risk oluşturan ikisini yazınız.",
      "Yıldız (güneşte açıkta bekleyen, sinek konmuş dilimlenmiş meyveler) ve üçgen (parayı tuttuğu eliyle ekmeğe dokunan satıcı).",2,
      "Risklerden yalnız birini doğru gösteren öğrenciye 1 puan verilir."),
     ("Seçilen her durumun sindirim sistemi sağlığını nasıl etkileyebileceğini açıklayınız.",
      "Açıkta ve sıcakta bekleyen dilimlenmiş meyvelerde mikroorganizmalar çoğalır, sinekler mikrop taşır. Paraya dokunan el mikrop taşıyabilir; bu el ile tutulan ekmek yenince mikroplar ağız yoluyla sindirim sistemine girer.",4,
      "Yalnız bir durumun etkisini doğru açıklayan öğrenciye 2 puan; 'sağlıksızdır' gibi gerekçesiz cevaplara 1 puan verilir."),
     ("Satıcıya bu riskleri azaltmak için iki öneride bulununuz.",
      "Dilimlenmiş meyveleri kapalı ve serin bir yerde saklamalı; para ile yiyeceğe farklı ellerle ya da eldiven/maşa ile dokunmalı, ellerini sık sık yıkamalıdır.",4,
      "Tek bir uygun öneri yazan öğrenciye 2 puan verilir.")])

o(tip="veri yorumlama",z="orta",g="P41",
  k="Umut, sindirim sağlığına yönelik dört alışkanlığını bir hafta boyunca çizelgeye işledi. Yaptığı günleri ✓, yapmadığı günleri ✗ ile gösterdi.",
  p=[("Çizelgeye göre Umut'un geliştirmesi gereken iki alışkanlığı, kaç gün yaptığını belirterek yazınız.",
      "Kahvaltı yapmak (7 günün 3'ünde) ve sebze ya da meyve yemek (7 günün 3'ünde). Su içme 6 gün, ekransız yemek 6 gün gerçekleşmiştir.",3,
      "İki alışkanlığı doğru seçip gün sayılarını yazmayan öğrenciye 2 puan; yalnız birini gün sayısıyla yazana 1 puan verilir."),
     ("Bu alışkanlıklardan biri için Umut'a ölçülebilir bir hedef ve bu hedefe ulaşmasını kolaylaştıracak bir yöntem öneriniz.",
      "Örnek: 'Önümüzdeki hafta her gün kahvaltı yapacağım.' Yöntem: Akşamdan kahvaltılığı hazırlamak, 15 dakika erken kalkmak.",3,
      "Hedefi ölçülebilir olmayan biçimde ('daha çok kahvaltı yapsın') yazıp yöntem öneren öğrenciye 2 puan; yalnız hedef yazana 1 puan verilir."),
     ("Umut'un, önerilen değişikliğin işe yarayıp yaramadığını nasıl anlayabileceğini açıklayınız.",
      "Çizelgeyi aynı biçimde birkaç hafta daha tutup ✓ sayılarını karşılaştırır; hedeflenen alışkanlığın gün sayısı artmışsa değişiklik işe yaramıştır.",4,
      "Karşılaştırma yapılacağını yazıp neyin karşılaştırılacağını (✓ sayısı) belirtmeyen öğrenciye 2 puan verilir.")])

CIZ["P60"]=cizgi([0,2,4,6],[[1,4,16,64],[1,1,1,2]],["K kabı (25 °C)","L kabı (4 °C)"],"Süre (saat)","1 gramdaki mikrop\nsayısı (bin)")
o(tip='veri yorumlama',
  z='zor',
  k="Gıda laboratuvarında çalışan Batuhan, pişmiş köfteyi iki eşit parçaya ayırıp aynı tür kapalı kaplara koydu. K kabı 25 °C'deki odada, L kabı 4 °C'deki buzdolabında bekledi. Batuhan, 1 gram köftedeki mikrop sayısını iki saatte bir ölçüp temsilî bir grafik çizdi.",
  p=[('K ve L kaplarındaki köftelerin 6 saat içindeki değişimini grafikten sayı kullanarak karşılaştırınız.', "K'de 1 gramdaki mikrop sayısı 1000'den 64 000'e çıkmıştır. L'de ise 1000'den 2000'e çıkmış, çok az değişmiştir.", 3, 'İki kabı doğru karşılaştırıp grafikten sayı yazmayan 1 puan; yalnız bir kabın değişimini sayıyla yazan 2 puan alır.'), ('Pişirdiği köfteyi 4 saat sonra piknikte yiyecek bir aileye, köfteyi taşıma biçimiyle ilgili bir öneriyi grafikten kanıtla yazınız.', "Köfte buz kalıplı, kapalı bir soğutucu çantada taşınmalıdır. 4. saatte 25 °C'deki köftede 16 000, 4 °C'dekinde yaklaşık 1000 mikrop vardır; soğuk, çoğalmayı yavaşlatır.", 4, "Uygun öneri yazıp grafikten kanıt göstermeyen 2 puan; yalnız 'soğukta mikrop az olur' deyip taşıma önerisi yazmayan 1 puan alır."), ("Batuhan'ın kardeşi, 6 saat sonra 'K'deki köftenin kokusu değişmemiş, yenebilir.' diyor. Bu görüşün doğru olup olmadığını gerekçesiyle değerlendiriniz.", 'Doğru değildir. Mikroplar gözle görülmez ve sayıları arttığı hâlde koku ya da görünüş değişmeyebilir. Köftedeki mikrop sayısı 64 katına çıkmıştır; yenirse sindirim sistemi sağlığı bozulabilir.', 3, "Görüşün yanlış olduğunu yazıp yalnız 'mikrop vardır' diyen 1 puan; görünüşle mikrop sayısının ilişkisini kurup grafikle desteklemeyen 2 puan alır.")],
  g='P60')

o(tip="karar-tercih",z="kolay",g="P43",
  k="Aile sağlığı merkezindeki diyetisyen, bir velinin hazırladığı üç kahvaltı tabağının çizimini inceliyor.",
  p=[("Sindirim sağlığı açısından en uygun tabağın numarasını yazınız ve bu tabağın iki özelliğini belirtiniz.",
      "2. tabak. Farklı besin gruplarını (yumurta, peynir, sebze, tam tahıllı ekmek, süt) bir arada içerir; sebze ve tam tahıllı ekmek lif sağlar; şekerli ve gazlı içecek yoktur.",4,
      "2. tabağı seçip tek özellik yazan öğrenciye 2 puan; gerekçesiz doğru seçime 1 puan verilir."),
     ("1. tabağı sindirim sağlığı açısından daha uygun hâle getirmek için iki değişiklik öneriniz.",
      "Gazlı içecek yerine süt, ayran ya da su koymak; simidin yanına peynir, domates, salatalık gibi besinler ya da tam tahıllı simit eklemek.",4,
      "Tek uygun değişiklik yazan öğrenciye 2 puan; 'simidi kaldırmak' gibi yerine bir şey önermeyen değişikliğe 1 puan verilir."),
     ("3. tabaktaki meyve suyunun bütün meyvenin yerini tam olarak tutmamasının nedenini yazınız.",
      "Kutu meyve suyunda meyvenin lifinin büyük bölümü yoktur, çoğu zaman şeker eklenmiştir; bütün meyve ise lif sağlar.",2,
      "Yalnız 'şekerli' diyip lif farkını belirtmeyen öğrenciye 1 puan verilir.")])

o(tip="veri yorumlama",z="orta",g="P44",
  k="Bir ortaokulun 30 öğrencisine 'Akşam yemeğini genellikle nasıl yersiniz?' diye soruldu; sonuçlar sütun grafikle gösterildi.",
  p=[("Grafiğe göre en yaygın yemek yeme biçimini belirleyiniz ve bu biçimde yiyenlerin yüzdesini hesaplayınız.",
      "Ekrana bakarak yemek; 30 öğrenciden 12'si, yani %40.",3,
      "Biçimi doğru yazıp yüzdeyi hesaplamayan ya da yanlış hesaplayan öğrenciye 1 puan verilir."),
     ("Ekrana bakarak ve ayakta ya da yürürken yemenin sindirim sağlığını nasıl etkileyebileceğini iki nedenle açıklayınız.",
      "Dikkat yemeğe verilmediği için lokmalar iyi çiğnenmeden yutulabilir; tokluk fark edilmeden fazla yemek yenebilir; aceleyle yemek midede ağırlık hissine yol açabilir.",4,
      "Tek bir uygun neden yazan öğrenciye 2 puan verilir."),
     ("Okul yönetimine, bu sonuçları iyileştirmek için uygulanabilir bir etkinlik öneriniz ve etkinliğin işe yarayıp yaramadığını nasıl ölçeceklerini yazınız.",
      "Örnek: 'Ekransız Akşam Yemeği' haftası düzenlenip ailelere bilgilendirme yapılabilir. Etkinlikten sonra aynı anket tekrarlanır; ekrana bakarak yiyen öğrenci sayısı karşılaştırılır.",3,
      "Uygun etkinlik önerip ölçme yolunu yazmayan öğrenciye 2 puan verilir.")])

o(tip="deney tasarımı",z="zor",
  k="Fen kulübündeki Nisa, 'Lifli besinler suyu tutarak bağırsaktaki atıkların yumuşak kalmasına yardım eder.' bilgisini okudu ve bunu basit bir deneyle sınamak istiyor. Elinde yulaf kepeği, beyaz un, özdeş ölçekli kaplar, su ve terazi var.",
  p=[("Nisa'nın deneyi için bir hipotez yazınız.",
      "Örnek: 'Eşit kütlede yulaf kepeği, beyaz una göre suyu daha çok tutar (daha çok şişer).'",2,
      "Değişkenleri belirtmeden 'lif suyu tutar' gibi genel bir ifade yazan öğrenciye 1 puan verilir."),
     ("Deneyin nasıl yapılacağını, bağımsız değişkeni, bağımlı değişkeni ve sabit tutulacak iki değişkeni belirterek yazınız.",
      "Eşit kütlede (ör. 20 g) yulaf kepeği ve beyaz un iki özdeş kaba konur, ikisine de eşit miktarda ve aynı sıcaklıkta su eklenir; 30 dakika sonra karışımların hacmi ya da süzülünce geriye kalan su miktarı ölçülür. Bağımsız değişken: malzeme türü. Bağımlı değişken: tutulan su miktarı (şişme). Sabit: malzeme kütlesi, su miktarı, su sıcaklığı, bekleme süresi.",5,
      "Uygun yöntemi yazıp değişkenlerden yalnız ikisini doğru belirten öğrenciye 3 puan; yalnız değişkenleri doğru belirten öğrenciye 2 puan; yöntemi bir değişkeni kontrol etmeden yazana 1 puan verilir."),
     ("Deneyin hipotezi destekleyen sonucunu sindirim sağlığıyla ilişkilendirerek açıklayınız.",
      "Yulaf kepeği daha çok su tutuyorsa lifli besinlerin kalın bağırsakta atıkların daha yumuşak kalmasına ve kolay ilerlemesine yardım edebileceği düşünülür; bu nedenle lifli besinlerle birlikte yeterli su içmek önerilir.",3,
      "İlişkiyi kurup su içmenin gerekliliğine değinmeyen öğrenciye 2 puan verilir.")])

o(tip="bilgi doğrulama",z="orta",g="P45",
  k="Nehir, sosyal medyada sindirim sağlığıyla ilgili paylaşılan üç iddiayı kartlara yazdı ve hangilerini afişinde kullanabileceğini araştırıyor.",
  p=[("Kartlardaki abartılı ya da şüpheli iddiaları, şüphe duyma nedeniyle birlikte yazınız.",
      "K ve M. K'de 'bir günde tamamen temizler' gibi kesin ve mucizevi bir sonuç vaat edilmektedir. M'de 'her şey sindirilmeden yağa dönüşür' denmektedir; besinler saat fark etmeksizin sindirilir.",4,
      "İki iddiayı doğru seçip yalnız birinin nedenini yazan öğrenciye 3 puan; nedensiz doğru seçime 2 puan; yalnız birini nedeniyle seçene 2 puan verilir."),
     ("Nehir'in L kartındaki bilgiyi doğrulamak için izleyebileceği bir yol yazınız.",
      "Bilgiyi ders kitabı ya da Sağlık Bakanlığı rehberi gibi güvenilir bir kaynakla karşılaştırabilir veya okul hemşiresine, diyetisyene danışabilir.",2,
      "Yalnız 'başka bir siteye bakmak' gibi kaynağın güvenilirliğini belirtmeyen öğrenciye 1 puan verilir."),
     ("Doğrulanmış bir bilginin kaynağını da afişe yazmanın gerekli olup olmadığını nedeniyle açıklayınız.",
      "Evet. Kaynağın yazılması bilginin nereden alındığını gösterir; okuyanlar bilgiyi kontrol edebilir ve afişin güvenilirliği artar.",4,
      "'Evet' deyip yalnız 'kural olduğu için' gibi yüzeysel bir gerekçe yazan öğrenciye 1 puan; gerekçenin yalnız bir yönünü (kontrol edilebilirlik) açıklayana 3 puan verilir.")])

o(tip="afiş değerlendirme",z="orta",g="P46",
  k="Bir öğrenci grubu, sindirim sağlığı afişini yalnız resimlerle hazırladı. Afişte dört resim bulunuyor.",
  p=[("Afişteki her resmin sindirim sağlığıyla ilgili hangi mesajı verdiğini yazınız.",
      "1: Yeterli su içmek. 2: Sebze ve tam tahıllı besinlerle dengeli ve lifli beslenmek. 3: Yemekten önce elleri sabunla yıkamak. 4: Düzenli fiziksel etkinlik yapmak.",4,
      "Her doğru mesaj için 1 puan verilir; resmi yalnız betimleyip (ör. 'su bardağı') mesajı belirtmeyen öğrenciye o resim için puan verilmez."),
     ("Afişe eklenmesi gereken, sindirim sağlığıyla ilgili bir mesaj daha öneriniz ve önemini açıklayınız.",
      "Örnek: 'Yemekleri yavaş ve iyice çiğneyerek yiyin.' Çiğneme besinleri küçük parçalara ayırarak sindirimi kolaylaştırır. Ya da 'Dişlerinizi günde iki kez fırçalayın; sağlıklı dişler iyi çiğnemeyi sağlar.'",3,
      "Uygun mesaj önerip önemini açıklamayan öğrenciye 1 puan verilir."),
     ("Afiş sunulurken bilgilerin alındığı kaynakların belirtilmesinin nedenini açıklayınız.",
      "Bilginin güvenilir kaynaklardan alındığını gösterir, izleyenlerin bilgiyi kontrol etmesine olanak verir ve yanlış bilginin yayılmasını önler.",3,
      "Tek bir uygun gerekçe yazan öğrenciye 2 puan verilir.")])

CIZ["P61"]=lif_grafigi()
o(tip='hata bulma',
  z='zor',
  k="Mina, sosyal medyada 'LİFMAX' adlı bir ürünü tanıtan grafiği görüyor. Paylaşımda 'Kullananların bağırsakları kat kat daha düzenli!' yazıyor. Mina, grafiği babasıyla birlikte inceliyor.",
  p=[('İki grup arasındaki farkın kaç puan olduğunu hesaplayınız ve grafikte çok daha büyük görünmesinin nedenini açıklayınız.', "52 - 50 = 2 puandır. Düşey eksen 0'dan değil 49'dan başladığı için ikinci sütun birincinin üç katı gibi görünmektedir.", 4, "Farkı doğru hesaplayıp eksenin 49'dan başladığını belirtmeyen 2 puan; ekseni fark edip farkı hesaplamayan 2 puan alır."), ("Mina'nın bu sonuca güvenebilmesi için paylaşımda bulunması gereken iki bilgiyi yazınız.", 'Araştırmaya kaç kişinin katıldığı, araştırmayı kimin yaptığı, grupların beslenme ve su tüketiminin benzer olup olmadığı ya da sonucun hangi kaynakta yayımlandığı.', 3, 'Uygun bir bilgi yazan 2 puan; yalnız ürünün fiyatı ya da tadı gibi sonuçla ilgisiz bilgi yazan 0 puan alır.'), ('Paylaşımdaki cümleyi, grafikteki verileri doğru yansıtacak biçimde yeniden yazınız.', "Örnek: 'Ürünü kullananların %52'sinin, kullanmayanların %50'sinin bağırsakları düzenli çalışıyor; iki grup arasındaki fark yalnız 2 puandır.'", 3, 'Farkın küçük olduğunu belirtip yüzdeleri yazmayan 2 puan; ürünün kesin etkili olduğunu söylemeyi sürdüren cümle 0 puan alır.')],
  g='P61')

o(tip='görüş değerlendirme',
  z='kolay',
  k="İki kardeşin okul beslenme çantaları masada açık duruyor. Küçük kardeş Kerem çantalara bakıp 'İkisinde de bir sandviç, bir yiyecek, bir içecek var; sindirim sağlığı için aralarında fark yok.' diyor.",
  p=[("Kerem'in görüşünün doğru olup olmadığını, çantalardan iki kanıt göstererek değerlendiriniz.", 'Doğru değildir. 2. çantadaki tam tahıllı ekmek, havuç ve elma lif sağlar, içecek olarak su vardır. 1. çantada ise beyaz ekmek, paketli kek ve gazlı içecek bulunur; bunlar lifçe fakir, şekerce zengindir.', 4, "Görüşün yanlış olduğunu tek kanıtla açıklayan 2 puan; kanıtsız 'yanlış' diyen 0 puan alır."), ('1. çantada yalnız bir ürün değiştirilebilseydi yapılacak değişikliği gerekçesiyle yazınız.', 'Örnek: Gazlı içecek yerine su konabilir; şeker alımı azalır, su atıkların yumuşak kalmasına yardım eder. Ya da paketli kek yerine meyve konabilir; lif artar.', 3, 'Uygun değişikliği yazıp sindirim sağlığıyla ilgili gerekçe göstermeyen 1 puan alır.'), ('2. çantadaki peynirli sandviç, sıcak bir sınıfta öğleye kadar bekleyecek. Bozulmaması için alınabilecek bir önlemi nedeniyle yazınız.', 'Çantaya buz kalıbı koymak ya da sandviçi buzdolabında bekletmek gerekir; soğuk ortamda mikroplar daha yavaş çoğalır.', 3, 'Uygun önlemi yazıp mikropların çoğalmasıyla ilişkilendirmeyen 1 puan alır.')],
  g='P48')

o(tip="bilgi kaydetme",z="orta",g="P49",
  k="Sınıf gazetesinin muhabiri Barış, okul diyetisyeniyle yaptığı röportajda sorduğu soruları ve aldığı cevapları bir tabloya geçirdi.",
  p=[("Akşam yemeğini 21.30'da yiyen bir öğrencinin en erken kaçta yatması gerektiğini, röportaj tablosundan gerekçe göstererek yazınız.",
      "En erken 23.30-24.00 civarında; diyetisyen akşam yemeği ile uyku arasında en az 2-3 saat olması gerektiğini söylemiştir.",3,
      "Saati doğru bulup tablodaki gerekçeyi yazmayan öğrenciye 2 puan verilir."),
     ("Barış, bir videoda 'Gazlı içecek sindirime yardım eder, su yerine içilebilir.' bilgisini gördü. Bu bilginin çeliştiği röportaj cevabını ve hangisine güvenilmesi gerektiğini nedeniyle yazınız.",
      "Dördüncü sorunun cevabıyla çelişir. Diyetisyen alan uzmanıdır; kaynağı belirsiz bir videoya göre daha güvenilirdir. Bu nedenle diyetisyenin bilgisine güvenmelidir.",4,
      "Çelişkiyi doğru gösterip güvenme gerekçesini yazmayan öğrenciye 2 puan verilir."),
     ("Barış'ın, röportajın güvenilirliğini göstermek için gazeteye eklemesi gereken iki bilgiyi yazınız.",
      "Röportaj yapılan kişinin adı ve unvanı (diyetisyen), röportajın tarihi, gerekiyorsa bilgilerin hangi kaynakla karşılaştırıldığı.",3,
      "Tek uygun bilgi yazan öğrenciye 2 puan verilir.")])

o(tip="örnek olay",z="orta",
  k="Bora sabahları geç kalktığı için kahvaltı yapmadan okula gidiyor. Teneffüslerde kantinden cips ve gazlı içecek alıyor, öğle yemeğini on dakikada bitirip telefonuyla oyun oynamaya başlıyor. Okul çıkışı spor kursuna gitmeyi bıraktığını, akşamları da yemeğini bilgisayar başında yediğini söylüyor.",
  p=[("Bora'nın sindirim sağlığını olumsuz etkileyen dört alışkanlığını yazınız.",
      "Kahvaltı yapmaması (öğün atlaması); cips ve gazlı içecek tüketmesi; yemeğini çok hızlı yemesi; spor kursunu bırakıp hareketsiz kalması; akşam yemeğini bilgisayar başında yemesi.",4,
      "Her doğru alışkanlık 1 puandır; en çok 4 puan verilir."),
     ("Bu alışkanlıklardan ikisi için Bora'ya uygulanabilir birer öneri yazınız.",
      "Örnek: Akşamdan hazırlık yapıp 15 dakika erken kalkarak kahvaltı etmek; kantinden meyve, ayran ya da tam tahıllı simit almak; yemeği en az 20 dakikada, iyice çiğneyerek yemek; spor kursuna yeniden başlamak.",4,
      "Tek uygun öneri yazan öğrenciye 2 puan verilir."),
     ("Bora'nın önerilerin doğruluğunu araştırmak için başvurabileceği güvenilir bir kaynağı yazınız.",
      "Sağlık Bakanlığının resmî sitesi, ders kitabı ya da basılı beslenme rehberi, okul hemşiresi veya diyetisyen.",2,
      "Kaynak türünü belirtmeden 'internet' gibi genel bir cevap verene puan verilmez; uygun tek örnek 2 puandır.")])

o(tip="etkinlik tasarımı",z="zor",
  k="Okul sağlık kulübü, gelecek ay bir 'Sindirim Sağlığı Haftası' düzenleyecek ve bunun için öğrencilerden plan istiyor. Kulüp, haftanın sonunda öğrencilerin alışkanlıklarında bir değişiklik olup olmadığını da öğrenmek istiyor.",
  p=[("Hafta boyunca okulda verilecek üç mesajı yazınız ve her mesajın sindirim sağlığına katkısını açıklayınız.",
      "Örnek: 'Kahvaltıyı atlama' (öğün düzenini korur); 'Yemeğini iyice çiğne' (fiziksel sindirimi kolaylaştırır); 'Lifli besin ye, su iç' (bağırsakların düzenli çalışmasını destekler); 'Yemekten önce ellerini yıka' (mikrop bulaşmasını önler).",4,
      "Üç mesaj yazıp yalnız birinin katkısını açıklayan öğrenciye 2 puan; iki mesajı açıklamalı yazana 3 puan verilir."),
     ("Mesajların bilimsel olarak doğru olduğundan emin olmak için kulübün izleyeceği yolu yazınız.",
      "Mesajlar güvenilir kaynaklarla (Sağlık Bakanlığı rehberi, ders kitabı) karşılaştırılır ve okul hemşiresi ya da bir diyetisyene danışılarak doğrulanır.",3,
      "Tek bir doğrulama yolu yazan öğrenciye 2 puan verilir."),
     ("Haftanın öğrencilerin alışkanlıklarını değiştirip değiştirmediğini gösterecek bir ölçme planı yazınız.",
      "Haftadan önce ve sonra aynı öğrencilere aynı anket uygulanır (ör. kahvaltı yapan, yeterli su içen öğrenci sayısı); sonuçlar karşılaştırılır.",3,
      "Yalnız haftadan sonra anket yapılacağını yazıp öncesiyle karşılaştırmayı belirtmeyen öğrenciye 1 puan verilir.")])
