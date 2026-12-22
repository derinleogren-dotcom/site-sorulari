KOD="FB.7.3.5"; AD="Dolaşım sisteminin sağlığı için yapılması gerekenler konusunda bilgi toplayabilme"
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

def cift_cubuk(kat,s1,s2,e1,e2,yl,renk=("#64b5f6","#ffb74d")):
    """Ondalık virgüllü çift çubuk"""
    def f(ax):
        x=np.arange(len(kat)); w=.38
        ax.bar(x-w/2,s1,w,color=renk[0],ec="k",label=e1); ax.bar(x+w/2,s2,w,color=renk[1],ec="k",label=e2)
        m_=max(max(s1),max(s2))*.02
        for i,(a,b) in enumerate(zip(s1,s2)):
            ax.text(i-w/2,a+m_,f"{a:g}".replace(".",","),ha="center",fontsize=9); ax.text(i+w/2,b+m_,f"{b:g}".replace(".",","),ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(kat); ax.set_ylabel(yl); ax.legend(fontsize=8.5,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
        ax.set_ylim(0,max(max(s1),max(s2))*1.25)
    return (f,(5.4,3.2))

def tam_cubuk(*a,**k):
    """cubuk + tamsayı eksen bölmeleri"""
    f0,g=cubuk(*a,**k)
    def f(ax):
        f0(ax); import matplotlib.ticker as mt; ax.yaxis.set_major_locator(mt.MaxNLocator(integer=True))
    return (f,g)

_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed beside the object with a thin dark-grey leader line whose end touches it; use each symbol only once."

_ZAM="#455a64"
CIZ={
 "P01":tablo(["Satır","Araştırma sorusu","Planlanan bilgi toplama aracı"],
    [["K","Günde kaç saat uyumalıyım?","Sağlık Bakanlığının resmî internet sitesi"],["L","Spor yapmak nabzımı nasıl etkiler?","Beden eğitimi öğretmeniyle görüşme ve nabız ölçümü"],
     ["M","Kalbim için hangi besinler yararlıdır?","Bir gazlı içecek reklamındaki bilgiler"],["N","Ekran süresi hareketliliğimi nasıl etkiler?","Bir hafta boyunca kendi ekran ve hareket sürelerimi kaydetme"]]),
 
 "P03":ekran("kalp sağlığı için hareket önerileri",[
    ("1","www.saglik.gov.tr","Çocuk ve gençler için fiziksel aktivite rehberi","Resmî kurum sayfası. Gençlere her gün en az 60 dakika hareket önerir. Son güncelleme: 2026."),
    ("2","www.mucizecay-satis.com","Spor yapmadan kalbini güçlendiren mucize çay!","Satış sitesi. Yazar ve kaynak belirtilmemiş. 'Tek bardakla tüm sorunlara son!' iddiası."),
    ("3","www.universitehastanesi.edu.tr","Gençlerde düzenli egzersiz ve kalp","Bir kardiyoloji uzmanının yazdığı, kaynakları gösterilmiş makale. Tarih: 2025."),
    ("4","forum.sohbetkosesi.com","Enerji içeceği içen daha hızlı koşar mı?","Kullanıcı yorumları: 'Bence içen daha iyi koşuyor.' gibi kişisel görüşler.")],gen=(6.0,4.6)),
 "P04":tam_cubuk(["30 dk'dan\naz","30-59 dk","60-89 dk","90 dk ve\nüzeri"],[8,10,7,5],"Öğrenci sayısı",renk="#4db6ac",ylim=(0,12)),
 "P05":cizgi([0,2,4,6,8,10,12],[[84,82,80,78,76,74,72]],["Selin'in dinlenme nabzı"],"Yüzmeye başladıktan sonraki hafta","Atım/dakika",ylim=(60,90),renk=("#e53935",)),
 "P06":tablo(["Öğrenci","Yatmadan önceki ekran süresi (dk)","Uyku süresi (saat)"],
    [["A","15","9,5"],["B","30","9"],["C","60","8"],["D","90","7,5"],["E","120","6,5"]]),
 "P08":takip(["Pzt","Sal","Çar","Per","Cum","Cmt","Paz"],[("En az 60 dk hareket",[1,1,0,1,1,0,0]),("8-10 saat uyku",[1,1,1,1,0,0,0]),
    ("En çok 2 saat ekran",[1,0,1,0,0,0,0]),("6-8 bardak su",[1,1,1,1,1,1,1])],gen=(6.4,2.6)),
 "P09":iki_tabak([("Sebze-\nmeyve",40,"#81c784"),("Tahıl",25,"#ffd54f"),("Et-\nbaklagil",20,"#e57373"),("Süt\nürünü",15,"#90caf9")],
                 [("Kızartma",45,"#a1887f"),("Tatlı",25,"#f06292"),("Gazlı\niçecek",20,"#ffb74d"),("Sebze",10,"#81c784")],"Ali'nin tabağı","Can'ın tabağı"),
 "P11":tablo(["Menü","Kahvaltı","Öğle","Akşam"],
    [["1","Peynir, zeytin \n(2,5\u00a0g)","Hazır çorba \n(2\u00a0g)","Sebze yemeği \n(1\u00a0g)"],["2","Yumurta, domates \n(0,5\u00a0g)","Mercimek çorbası \n(1\u00a0g)","Izgara tavuk, salata \n(1,5\u00a0g)"],
     ["3","Sucuklu yumurta \n(2\u00a0g)","Simit, ayran \n(1,5\u00a0g)","Pilav, turşu \n(2,5\u00a0g)"]]),
 "P13":kartlar([("K","Gençlere günde en az 60 dk hareket önerilir. (Sağlık Bakanlığı sitesi, 12.03.2026)"),("L","Uyku kalbi dinlendirir. (Bir yerde okudum.)"),
                ("M","Tuzu azaltmak gerekir."),("N","Enerji içeceği zararsızdır. (Arkadaşım söyledi.)")],gen=(6.4,2.8)),
 "P14":karar_akis("Yazarı ya da yayımlayan kurumu belli mi?","Başka güvenilir bir kaynakla uyuşuyor mu?",["Kullanma","Uzmana danış","Kaydet"]),
 
 "P18":sm_zincir([("Araştırma raporu","12 hafta boyunca her gün 30 dakika yürüyen 200 yetişkinin dinlenme nabzı ortalama 5 atım düştü."),("Üniversite duyurusu","200 yetişkin 12 hafta, her gün 30 dakika yürüdü; dinlenme nabızları ortalama 5 atım azaldı."),("Dergi yazısı","Üç ay her gün yarım saat yürüyen yetişkinlerin dinlenme nabzı ortalama 5 atım düştü."),("Haber sitesi","Üç ay her gün yarım saat yürüyenlerin nabzı ortalama 5 atım düştü ve damar tıkanıklıkları açıldı."),("Sosyal medya","Yürüyün, bütün damar tıkanıklıklarınız açılsın!")],gen=(6.2,4.8)),
 
 "P20":cift_cubuk(["Ekran süresi","Hareket süresi","Uyku süresi"],[2.5,1.5,8.5],[6,0.5,10],"Hafta içi","Hafta sonu","Günlük ortalama (saat)",renk=("#64b5f6","#ff8a65")),
 
 "P22":afis_sema(["KALBİNİ SEV, HAREKETE GEÇ!",("Hareket","Her gün en az 60 dakika hareket et; asansör yerine merdiveni kullan."),("Uyku","Gençler için 5 saat uyku yeterlidir."),
                  ("Beslenme","Sebze-meyveyi artır; tuzu ve şekerli içecekleri azalt."),("Kaynaklar","Sağlık Bakanlığı sitesi; okul hemşiresiyle görüşme")]),
 "P24":cizgi(list(range(1,11)),[[35,40,30,45,50,35,40,30,45,40],[60]*10],["Günlük hareket süresi","Önerilen en az süre"],"Gün","Dakika",stil=("-o","--"),ylim=(0,80),renk=("#43a047","#455a64")),
 "P25":tablo(["İçecek (1 bardak)","Şeker (küp, temsilî)","Kafein"],
    [["Su","0","Yok"],["Ayran","0","Yok"],["Kola","7","Var"],["Enerji içeceği","8","Yüksek miktarda var"],["Hazır meyve suyu","5","Yok"]]),
 "P26":tam_cubuk(["Sosyal\nmedya","Video\nsiteleri","Sağlık\nkurumu\nsiteleri","Kitap ve\ndergiler","Uzman\ngörüşü"],[14,8,3,3,2],"Öğrenci sayısı",renk="#9575cd",ylim=(0,16)),
 
 "P31":tablo(["Grup","Öğrenci sayısı","Ders arasında yapılan","Nabzın ölçüldüğü zaman"],
    [["1","15","5 dakika bahçede yürüme","Matematik dersinin sonunda"],["2","15","Sırada oturarak bekleme","Beden eğitimi dersinin sonunda"],
     ["3","15","Sınıfta 5 dakika esneme hareketleri","Müzik dersinin sonunda"]]),
 
 "P34":tablo(["Kaynak","Yazarı ya da kurumu","Yayım tarihi","Dayanak gösterilmiş mi?","Ürün satışı var mı?"],
    [["K: Resmî sağlık sitesi","Sağlık Bakanlığı","2026","Evet","Hayır"],["L: Kişisel blog","Belirtilmemiş","2014","Hayır","Hayır"],
     ["M: Bilim dergisi","Kardiyoloji uzmanı","2025","Evet","Hayır"],["N: Takviye satış sitesi","Firma","2026","Hayır","Evet"]]),
 
 
 
 "P39":cizgi([0,1,2,3,4,5,6],[[70,110,125,130,95,80,72],[85,135,155,160,140,125,110]],["Okan (düzenli spor yapıyor)","Kerim (spor yapmıyor)"],
             "Dakika (1-3. dakikalarda basamak çıkma)","Nabız (atım/dakika)",ylim=(50,180)),
 "P41":afis_sema(["KALP HASTALIKLARI",("Bölüm 1","Kalp krizi nedir? Belirtileri nelerdir?"),("Bölüm 2","Enerji içeceği içen öğrenci derste daha dikkatli olur."),
                  ("Bölüm 3","Her gün en az 60 dakika hareket edin."),("Bölüm 4","Kaynak: internet")]),
 
 "P44":zaman_serit([(9,"Kalkış ve\nkahvaltı",_ZAM),(10.5,"Bilgisayar oyunu\n(4 saat)",_ZAM),(14.5,"Öğle\nyemeği",_ZAM),
                    (15.5,"Telefonda video\n(4 saat)",_ZAM),(20,"Akşam\nyemeği",_ZAM),(21,"Dizi izleme",_ZAM),(24,"Uyku",_ZAM)],gen=(6.4,2.2)),
 "P45":cift_cubuk(["Ekran süresi","Hareket süresi","Uyku süresi"],[4.5,0.5,7],[2.5,1.2,8.5],"Etkinlikten önce","Etkinlikten sonra","Sınıf ortalaması (saat/gün)",renk=("#b0bec5","#66bb6a")),
}

GEM={
 "P07":("Four equal panels in one row, clean friendly illustration, each showing one middle-school student in daily life. Panel K: a boy climbs the stairs of an apartment building, walking past a closed elevator door. Panel L: a girl lies on a sofa for hours holding a tablet, an open bag of chips and a bottle of fizzy drink beside her, the window shows it is dark outside. Panel M: a family of three rides bicycles together in a green park on a sunny day. Panel N: a boy sits at a desk late at night drinking from a tall energy drink can (plain can, no logo), a clock silhouette without numbers on the wall. No text, letters, numbers or logos; leave an empty band under each panel.",["K","L","M","N"]),
 "P10":("Single scene, side view of a teenager's bedroom late at night (dark window, moon). A 13-year-old boy sits slouched in a gaming chair in front of a large screen with a game controller in his hands; he looks tired. On the desk: an empty pizza box, an open bag of salty chips, two empty fizzy drink bottles (no labels). His sports shoes lie dusty under the bed and a football sits in the corner covered with a thin layer of dust. No text, letters, numbers or logos on the screen or objects.",[]),
 "P12":("Single scene in a supermarket aisle. A middle-school girl holds two similar packaged snacks, one in each hand, and carefully compares the nutrition information panels on the back of the packages (panels shown only as blank grey rectangles with lines, no readable text). Her mother stands beside her pushing a shopping cart with fruits and vegetables. Shelves with plain unbranded packages in the background. No readable text, letters, numbers or logos anywhere.",[]),
 "P16":("Single scene: a school yard during a long break, seen from above at an angle. "+_ISARET+" (a) A group of students play volleyball over a net, laughing. (b) Four students sit side by side on a bench, each silently looking down at their own phone, not talking. (c) A group of students do a traditional folk dance in a circle holding hands while a teacher claps. (d) Two students sit facing each other playing chess at a small table. Place a star at the volleyball group, a triangle at the bench with phones, a circle at the folk dance group, and a square at the chess players. No text, letters, numbers or logos.",[]),
 "P17":("Single scene in a city park on a sunny afternoon. On a bench an adult man smokes a cigarette and grey smoke drifts directly toward a small child sitting next to him eating an ice cream. Nearby, a woman in a green vest (volunteer, plain vest with no text or logo) hands a folded leaflet to a passing family and points toward a playground area marked only with a simple crossed-out cigarette pictogram on a small sign. No text, letters or numbers anywhere.",[]),
 "P23":("Single scene in a school infirmary. A friendly school nurse in a light blue uniform sits at a desk and talks. Across from her a middle-school girl writes in an open notebook, and a second student holds a small handheld voice recorder pointed toward the nurse. On the desk lie a blood pressure monitor and a plain poster rolled up. The nurse is smiling and gesturing as she explains. No text, letters, numbers or logos; the notebook pages show only scribble lines.",[]),
 "P27":("Four equal panels in a 2x2 grid, clean illustration, each showing a middle-school student collecting information for a school project about heart health. Panel K: a girl at a library table writes notes in a notebook while an open reference book lies beside her; she is copying the book's title from the cover into her notebook. Panel L: a boy interviews a doctor in a white coat in a clinic while writing notes; the doctor smiles. Panel M: a girl sits at a computer comparing two open web pages side by side (pages show only blank shapes) and ticks a checklist in her notebook. Panel N: a boy secretly copies another student's finished project poster at a desk while the other student is away; he looks around nervously. No readable text, letters, numbers or logos; leave an empty band under each panel.",["K","L","M","N"]),
 "P28":("Two equal panels side by side showing the same 13-year-old boy climbing the same four-floor school staircase. Panel 1 (early autumn, leaves just starting to turn): the boy, carrying a school bag, stops half way up, holds the railing, breathes heavily and looks exhausted. Panel 2 (winter, snow visible through the stairwell window): the same boy climbs the stairs easily and smiling, cheeks rosy; through the window his bicycle with a helmet hanging on it is visible, parked in the school's bicycle rack. No text, letters, numbers or logos; leave an empty band under each panel.",["Eylül","Aralık"]),
 "P30":("Single scene: a school canteen counter seen from the front. "+_ISARET+" (a) A basket of fresh fruits (apples, bananas, mandarins). (b) A refrigerator with rows of plain-labelled energy drink cans (no text or logos). (c) Plain bottles of water and glasses of ayran (white yogurt drink). (d) A shelf of large bags of salty chips and fried snacks (plain packaging). A canteen worker stands behind the counter. Place a star at the fruit basket, a triangle at the energy drink refrigerator, a circle at the water and ayran, and a square at the chips shelf. No text, letters, numbers or logos.",[]),
 "P32":("Single scene: a family dinner table seen from slightly above, four family members (grandfather, mother, father, a middle-school girl) eating together and chatting. "+_ISARET+" (a) A large bowl of fresh green salad with tomatoes. (b) A big jar of very salty pickles and a salt shaker that the father is shaking heavily over his plate. (c) A plate piled with deep-fried potatoes and fried meatballs glistening with oil. (d) A glass jug of water with glasses. Place a star at the salad, a triangle at the father's hand with the salt shaker and pickles, a circle at the fried food plate, and a square at the water jug. No text, letters, numbers or logos.",[]),
 "P37":("Three equal panels in one row showing one day of the same 13-year-old girl (long dark ponytail, purple hoodie). Panel 1 (morning): she rushes out of the apartment past the kitchen table with an untouched breakfast, and waits in front of an elevator instead of using the stairs next to it. Panel 2 (afternoon): she sits on a sofa for hours looking at her phone, a large bag of salty chips open beside her, a clock silhouette without numbers on the wall, school sports shoes untouched by the door. Panel 3 (late night, dark window with moon): she lies in bed still looking at her bright phone screen, a can of cola on the bedside table. No text, letters, numbers or logos; leave an empty band under each panel.",["1","2","3"]),
 "P40":("Single scene in a hospital nutrition clinic office. A friendly dietitian in a white coat sits at a desk with a food plate model and some fruits and vegetables on it. Across the desk sit two middle-school students: one holds an open notebook and a pen, the other holds a small handheld voice recorder. A blank whiteboard on the wall. Everyone is smiling; the students look ready to begin an interview. No text, letters, numbers or logos.",[]),
 "P42":("Single scene: a school library corner. "+_ISARET+" (a) A desktop computer with a browser window showing a plain health website layout (only shapes, no text). (b) A shelf of printed health and science magazines and books. (c) A school nurse in a light blue uniform sitting at a small table ready to answer students' questions. (d) A television on the wall showing a colourful commercial of a sugary drink bottle with sparkles (no brand, no text). Place a star at the computer, a triangle at the magazine shelf, a circle at the nurse, and a square at the television. No text, letters, numbers or logos.",[]),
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
 "P70":tablo(["Gün","Yusuf'un yaptığı"],[["Pazartesi","'Gençler kaç saat uyumalı?' sorusunu yazdı, Sağlık Bakanlığının sitesini kullanmaya karar verdi."],
    ["Salı","Sitede '8-10 saat' bilgisini buldu."],["Çarşamba","Bilgiyi, sitenin adını ve tarihi defterine yazdı."],["Perşembe","Posterini hazırlayıp panoya astı."]]),
 "P71":tablo(["Saat","Defne ne yapıyor?"],[["15.00-15.30","Okuldan eve yürüyor."],["15.30-17.00","Koltukta tablette oyun oynuyor."],["17.00-19.00","Masada ödev yapıyor."],
    ["19.00-20.00","Sofrada yemek yiyor."],["20.00-21.30","Koltukta dizi izliyor."],["21.30-22.00","Köpeğini yürüyüşe çıkarıyor."]]),
 "P72":tablo(["No","Kaynakta yazan","Burcu'nun notu"],[["1","Günlük tuz tüketimi 5 gramdan az olmalıdır.","Bir günde alınan tuz 5 gramın altında kalmalı."],
    ["2","Gençlere her gece 8-10 saat uyku önerilir.","Gençler geceleri 8-10 saat uyumalı."],["3","Her gün en az 60 dakika hareket edilmesi önerilir.","Hareket süresi günde en çok 60 dakika olmalı."],
    ["4","Enerji içecekleri gençlere önerilmez.","Gençlerin enerji içeceği içmesi önerilmiyor."]]),
 "P73":_grid(["Bilginin kaynağı ve tarihi not edilmelidir.","Çok beğeni alan bir paylaşım doğrudur.","Alan uzmanıyla görüşme bir bilgi toplama aracıdır.",
               "Eski tarihli bir bilginin güncel olup olmadığı kontrol edilmelidir.","Ürün reklamları tarafsız bilgi kaynağıdır.","Bilgiyi birkaç güvenilir kaynakla karşılaştırmak doğrulamaya yardım eder."],gen=(6.2,3.0)),
 "P74":cizgi([0,30,60,90],[[72,72,73,72],[72,80,84,82]],["Su içen grup","Enerji içeceği içen grup"],"İçtikten sonra geçen süre (dakika)","Ortalama nabız (atım/dakika)",ylim=(60,90)),
 "P75":tablo(["Atıştırmalık","100 gramındaki tuz (g)","Bir paketin kütlesi (g)"],[["Kraker","2","50"],["Cips","1,5","150"],["Tuzlu fındık","1,2","25"]]),
 "P76":tablo(["Kaynak","Yayımlayan","Yıl","Bulunan bilgi"],[["1","Bir spor dergisi","2009","Gençlere haftada üç gün hareket yeterlidir."],["2","Sağlık Bakanlığı sitesi","2026","Gençler her gün en az 60 dakika hareket etmelidir."],
    ["3","Fen bilimleri ders kitabı","2026","Her gün düzenli hareket kalbi güçlendirir."]]),
 "P77":tablo(["Tarih","Bulunan bilgi","Kaynak","Doğrulandı mı?"],[["3 Mart","Gençlere günde en az 60 dk hareket önerilir.","Sağlık Bakanlığı sitesi","Evet, ders kitabıyla karşılaştırıldı."],
    ["4 Mart","Tuzu tamamen kesmek kalbi korur.","Bir video","Hayır"],["5 Mart","Uzun oturmaları hareketle bölmek kan akışını destekler.","Okul hemşiresi","Evet, sağlık sitesiyle karşılaştırıldı."],
    ["6 Mart","Ekran süresinin artması hareketsizliği artırır.","—","Hayır"]]),
})
GEM.update({
 "P78":("Three equal panels in one row showing three middle-school students on their way to school on the same tree-lined street, clean illustration style. Panel K: a girl sits on a seat inside a school minibus, looking out of the window. Panel L: a boy with a helmet stands still on an electric kick scooter, both feet on the deck, a small battery light visible. Panel M: a boy with a backpack walks briskly along the pavement, one leg clearly stepping forward. No text, letters, numbers or logos; leave an empty band under the panels.",["K","L","M"]),
 "P79":("Two equal panels side by side showing two different streets in the same town on a sunny afternoon, clean illustration style. Panel 1: a narrow pavement completely blocked by parked cars, a small playground behind a locked rusty gate with a broken swing, heavy traffic, no people outside, a child looking out from an apartment window. Panel 2: a wide clear pavement with trees, a separate cycle lane with a mother and two children cycling, an open playground where children run, an elderly couple walking, a traffic-free crossing. No text, letters, numbers or logos; leave an empty band under the panels.",["1. sokak","2. sokak"]),
})

T=[]
def t(**k): T.append(k)

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P01",
  k="Ece, 'Dolaşım sistemimi nasıl sağlıklı tutarım?' konulu bir poster hazırlayacak. Araştırma sorularını ve her soru için kullanmayı planladığı bilgi toplama aracını tabloya yazdı.\n\n**Tablodaki hangi satırda seçilen araç değiştirilmelidir?**",
  s=["M","K","L","N"],
  cel=[None,"Sağlık Bakanlığının resmî sitesi uyku önerileri için güvenilir bir kaynaktır.",
       "Öğretmenle görüşmek ve nabzı ölçmek, sporun nabza etkisini öğrenmek için uygun yöntemlerdir.",
       "Kendi sürelerini bir hafta kaydetmek, soruya doğrudan veri sağlayan uygun bir yöntemdir."],
  coz="Bir reklamın amacı ürünü satmaktır; bu nedenle reklamdaki bilgiler tarafsız değildir ve besinlerin kalbe etkisini öğrenmek için güvenilir bir araç olamaz. M satırındaki araç; resmî sağlık kurumlarının siteleri, ders kitabı ya da bir diyetisyenle görüşme gibi güvenilir bir araçla değiştirilmelidir. Diğer satırlarda seçilen araçlar soruya uygun ve güvenilirdir.")

t(tip='eksik halkayı bulma',kalip='görselli',z='kolay',kurgu='KG17',g='P70',
  islev="Öğrenci Yusuf'un hangi işleri hangi sırayla yaptığını yalnız görselden alır.",
  k="Yusuf uyku düzeni ile kalp sağlığını anlatan bir poster hazırladı. Öğretmeni çalışma günlüğünü inceleyince bilgi toplama sürecinde bir basamağın atlandığını söyledi.\n\n**Yusuf'un atladığı iş hangisidir?**",
  s=['Bulduğu bilgiyi başka bir kaynakla karşılaştırma',
     'Bilgiyi aldığı kaynağı ve tarihi not etme',
     'Araştıracağı soruyu açık biçimde belirleme',
     'Bilgi toplamak için kullanacağı aracı seçme'],
  cel=[None,
       'Çarşamba günü sitenin adını ve tarihi defterine yazmıştır; kaydetme basamağı yapılmıştır.',
       'Pazartesi günü sorusunu yazmıştır; bu basamak atlanmamıştır.',
       'Pazartesi günü Sağlık Bakanlığının sitesini kullanmaya karar vermiştir.'],
  coz='Bilgi toplama sürecinde soru belirlenir, araç seçilir, bilgi bulunur, doğrulanır ve kaydedilir. Yusuf pazartesi soruyu ve aracı belirlemiş, salı bilgiyi bulmuş, çarşamba kaydetmiştir. Arada bilgiyi ders kitabı ya da bir uzman gibi ikinci bir kaynakla karşılaştırmamış, yani doğrulama basamağını atlamıştır.')

t(tip="hata bulma",kalip="görselli",z="orta",g="P03",
  k="Mina, ödevi için bir arama motoruna 'kalp sağlığı için hareket önerileri' yazdı ve dört sonuç buldu.\n\n**Arama sonuçlarından hangileri ödevde güvenilir kaynak olarak kullanılabilir?**",
  s=["1 ve 3","1 ve 2","2 ve 4","3 ve 4"],
  cel=[None,"2. sonuç bir satış sitesidir; yazarı ve kaynağı belli değildir, abartılı bir iddia içerir.",
       "2. sonuç ürün satan bir sitedir, 4. sonuç ise kişisel görüşlerden oluşan bir forumdur.",
       "4. sonuçtaki bilgiler kanıta değil kişisel görüşe dayanır."],
  coz="Güvenilir bir kaynağın yazarı ya da yayımlayan kurumu bellidir, güncel tarihlidir ve bilgilerin dayanağını gösterir. 1. sonuç resmî bir kurumun güncel sayfası, 3. sonuç ise kaynaklarını gösteren bir uzman makalesidir. 2. sonuç ürün satmak amacıyla abartılı iddia içerir; 4. sonuç ise kişisel görüşlerden oluşur.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P04",
  k="Beden eğitimi öğretmeni, sınıftaki 30 öğrencinin bir günde hareket ettiği süreleri sordu ve sonuçları grafiğe aktardı. Uzmanlar, gençlerin dolaşım sisteminin sağlığı için her gün en az 60 dakika hareket etmesini önermektedir.\n\n**Grafiğe göre sınıfta öneriye uyan öğrenci sayısı kaçtır?**",
  s=["12","5","7","18"],
  cel=[None,"5, yalnız 90 dakika ve üzeri hareket edenlerin sayısıdır; 60-89 dakika hareket edenler de öneriye uyar.",
       "7, yalnız 60-89 dakika hareket edenlerin sayısıdır.","18, öneriye uymayanların (8 + 10) sayısıdır."],
  coz="Öneriye uyan öğrenciler en az 60 dakika hareket edenlerdir. Grafikte 60-89 dakika hareket eden 7, 90 dakika ve üzeri hareket eden 5 öğrenci vardır. 7 + 5 = 12 öğrenci öneriye uymaktadır; kalan 18 öğrencinin daha fazla harekete ihtiyacı vardır.")

t(tip="neden-sonuç",kalip="grafikli",z="orta",g="P05",
  k="Selin, haftada üç gün yüzme kursuna gitmeye başladı. Okul hemşiresinin önerisiyle her iki haftada bir, sabah dinlenirken nabzını ölçüp grafiğe kaydetti.\n\n**Grafikteki değişimin en olası nedeni hangisidir?**",
  s=["Düzenli hareketle güçlenen kalp, her atımda daha çok kan pompaladığı için dinlenirken daha az atmaktadır.",
     "Yüzme kalbi yorduğu için kalp giderek daha yavaş çalışmaya başlamıştır.",
     "Yüzme, vücuttaki kan miktarını azalttığı için nabız düşmüştür.",
     "Nabız ölçümleri yüzmeden hemen sonra yapıldığı için değerler düşük çıkmıştır."],
  cel=[None,"Kalp yorgunluk nedeniyle değil, güçlendiği için dinlenirken daha az atar.",
       "Düzenli spor kandaki miktarı azaltmaz; dinlenme nabzındaki düşüş kalbin güçlenmesiyle ilgilidir.",
       "Ölçümler sabah, dinlenirken yapılmıştır; ayrıca egzersizden hemen sonra nabız yükselir."],
  coz="Grafikte Selin'in dinlenme nabzı 12 haftada dakikada 84'ten 72'ye düşmüştür. Düzenli hareket kalp kasını güçlendirir; güçlenen kalp her atımda daha fazla kan pompalayabildiği için vücudun ihtiyacını daha az atımla karşılar. Bu bilgi, düzenli hareketin dolaşım sistemi sağlığına katkısını gösterir.")

t(tip='hipotez sınama',kalip='görselli',z='zor',g='P06',
  k="Kaan, 'Yatmadan önce ekrana bakma süresi arttıkça uyku süresi kısalır.' hipotezini sınamak istedi. Beş arkadaşının bir gecelik ekran ve uyku sürelerini sordu ve tabloya kaydetti.\n\n**Veriler Kaan'ın hipotezini nasıl etkiler?**",
  s=['Destekler; ancak az kişiden bir gecelik veri toplandığı için araştırma genişletilmelidir.',
     'Kesin olarak kanıtlar; bu nedenle sonuç bütün insanlar için geçerli sayılmalıdır.',
     'Çürütür; çünkü en uzun uyuyan öğrenci ekrana en az bakan öğrencidir.',
     'Sınamaya yetmez; çünkü ekran ve uyku süreleri farklı birimlerle ölçülmüştür.'],
  cel=[None,
       'Beş kişiden bir gecelik veriyle bütün insanlar için kesin bir yargıya varılamaz.',
       'En az ekrana bakanın en uzun uyuması hipotezi çürütmez, tam tersine destekler.',
       'İki niceliğin farklı birimlerle ölçülmesi aralarındaki ilişkinin incelenmesine engel değildir.'],
  coz='Tabloda ekran süresi 15 dakikadan 120 dakikaya çıktıkça uyku süresi 9,5 saatten 6,5 saate düşmektedir; veriler hipotezi destekler. Ancak yalnız beş kişiden bir gecelik bilgi toplanmıştır; güvenilir bir sonuç için araştırmanın daha çok kişiyle ve birkaç gece boyunca tekrarlanması gerekir. Bilimsel bilgi toplamada az sayıda gözleme dayanarak genelleme yapılmaz.')

t(tip="sınıflandırma",kalip="görselli",z="kolay",g="P07",
  k="Sağlık kulübü, 'Kalbimizi koruyan alışkanlıklar' panosu için dört öğrencinin günlük hayatından sahneler çizdi.\n\n**Hangi sahnelerde dolaşım sisteminin sağlığını destekleyen davranışlar gösterilmiştir?**",
  s=["K ve M","K ve L","L ve N","M ve N"],
  cel=[None,"L'deki öğrenci saatlerce hareketsiz kalmakta, tuzlu ve şekerli yiyecekler tüketmektedir.",
       "L'de hareketsizlik, N'de ise gece geç saatte enerji içeceği tüketme gösterilmiştir.",
       "N'deki öğrenci gece geç saatte enerji içeceği içmektedir; bu davranış uykuyu ve kalbi olumsuz etkiler."],
  coz="Asansör yerine merdiven kullanmak (K) ve aileyle bisiklet sürmek (M) kalbin ve damarların çalışmasını destekleyen hareketlerdir. Saatlerce uzanıp ekrana bakarken cips ve gazlı içecek tüketmek (L) hareketsizliğe ve sağlıksız beslenmeye örnektir. Gece geç saatte enerji içeceği içmek (N) ise uykuyu bozar ve kalbin daha hızlı çalışmasına yol açar.")

t(tip='soru seçme',kalip='bağlam',z='kolay',kurgu='KG9',
  k="Melek, 'Düzenli spor dinlenirken ölçülen nabzı nasıl etkiler?' sorusunu araştırıyor. Bir spor hekimiyle görüşecek ama hekimin yalnız bir soruya ayıracak zamanı var.\n\n**Melek hangi soruyu sorarsa araştırması için en yararlı bilgiyi alır?**",
  s=['Spora başlayanların dinlenme nabzı aylar içinde nasıl değişir?',
     'Hızlı koşan bir gencin nabzı en çok kaça kadar çıkar?',
     'Spor yaparken hangi ayakkabı ve giysiler seçilmelidir?',
     'Spor hekimi olmak için kaç yıl eğitim almak gerekir?'],
  cel=[None,
       'Bu soru koşu sırasındaki nabzı sorar; Melek dinlenirken ölçülen nabzı araştırmaktadır.',
       'Güvenli spor için önemlidir ama nabızla ilgili bilgi sağlamaz.',
       'Hekimin mesleğiyle ilgilidir; araştırma sorusunu yanıtlamaz.'],
  coz='Görüşmede sorulan soru, araştırma sorusundaki iki şeyi birlikte içermelidir: düzenli spor ve dinlenme nabzı. Spora başlayanların dinlenme nabzının aylar içindeki değişimini soran soru ikisini de içerir. Koşu sırasındaki nabız, düzenli sporun uzun süreli etkisini göstermez.')

t(tip="veri yorumlama",kalip="görselli",z="orta",g="P08",
  k="Arda, okulda başlatılan 'Sağlıklı Hafta' etkinliği için bir alışkanlık çizelgesi tuttu. Hedefini gerçekleştirdiği günleri ✓, gerçekleştiremediği günleri ✗ ile işaretledi.\n\n**Çizelgeye göre Arda'ya yapılabilecek en yerinde öneri hangisidir?**",
  s=["Özellikle hafta sonları ekran süresini azaltıp hareket ve uykuya zaman ayırmalıdır.","Su içme alışkanlığını geliştirmesi gerekir.",
     "Bütün hedeflerini her gün gerçekleştirdiği için değişiklik yapmasına gerek yoktur.","Yalnız çarşamba günleri daha çok hareket etmelidir."],
  cel=[None,"Su içme hedefini haftanın her günü gerçekleştirmiştir.",
       "Ekran hedefini yalnız 2 gün, uyku hedefini 4 gün gerçekleştirebilmiştir.",
       "Hareket hedefini çarşamba dışında cumartesi ve pazar da gerçekleştirememiştir."],
  coz="Çizelgede Arda su içme hedefini her gün gerçekleştirmiştir. Ekran süresi hedefine yalnız 2 gün uyabilmiş; cumartesi ve pazar günleri ise su dışındaki hiçbir hedefini gerçekleştirememiştir. Bu nedenle özellikle hafta sonları ekran süresini azaltıp hareket ve uykuya zaman ayırması gerekir.")

t(tip='karşılaştırma',kalip='görselli',z='orta',g='P09',
  k="Okul kantininde öğle yemeği yiyen Ali ve Can'ın tabaklarındaki besinlerin oranları diyetisyen tarafından grafiğe dönüştürüldü.\n\n**İki tabak dolaşım sisteminin sağlığı açısından karşılaştırıldığında hangisi söylenebilir?**",
  s=["Ali'ninki dengelidir; Can'ınkinde yağlı ve şekerli besinler çoktur.",
     'İkisi de dengelidir; çünkü iki tabakta da sebze bulunmaktadır.',
     "Ali'ninki dengesizdir; çünkü tabağında hiç tatlı bulunmamaktadır.",
     "Can'ınki daha yararlıdır; çünkü daha çok enerji vermektedir."],
  cel=[None,
       "Can'ın tabağında sebzenin payı yalnız %10'dur; tabağın %90'ı kızartma, tatlı ve gazlı içecektir.",
       "Dengeli bir tabakta tatlı bulunması gerekmez; Ali'nin tabağı dört temel besin grubunu içerir.",
       'Fazla yağ ve şeker içeren besinler, enerji verse de kalp ve damar sağlığını olumsuz etkiler.'],
  coz="Ali'nin tabağında sebze-meyve, tahıl, et-baklagil ve süt ürünü bir arada bulunur; bu dengeli bir beslenmedir. Can'ın tabağının %45'i kızartma, %25'i tatlı, %20'si gazlı içecektir. Fazla yağ ve şeker tüketmek dolaşım sisteminin sağlığını olumsuz etkiler.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P10",
  k="Bir sağlık dergisinin 'Gece yarısı alışkanlıkları' başlıklı yazısına, 13 yaşındaki bir öğrencinin odası çizilerek eklendi.\n\n**Çizimdeki yaşam biçimi uzun süre devam ederse dolaşım sisteminde ortaya çıkabilecek durum ve nedeni hangi seçenekte birlikte verilmiştir?**",
  s=["Kalp ve damarlar zorlanır; çünkü hareketsizlik, uykusuzluk ve tuzlu-şekerli beslenme bir arada görülmektedir.",
     "Kalp güçlenir; çünkü oyun sırasında heyecanlanan kişinin nabzı yükselir.",
     "Dolaşım sistemi etkilenmez; çünkü öğrenci yalnız gece saatlerinde oyun oynamaktadır.",
     "Kan dolaşımı hızlanarak sağlık artar; çünkü öğrenci yeterince enerji almaktadır."],
  cel=[None,"Heyecanla yükselen nabız kalbi güçlendirmez; kalbi güçlendiren düzenli fiziksel harekettir.",
       "Gece saatlerinde oyun oynamak uykuyu azaltır; yeterli uyku dolaşım sisteminin sağlığı için gereklidir.",
       "Pizza, cips ve gazlı içecekten alınan fazla yağ, tuz ve şeker dolaşım sistemini olumsuz etkiler."],
  coz="Çizimde öğrenci gece geç saatte hareketsiz şekilde oyun oynamakta; pizza, cips ve gazlı içecek tüketmektedir. Tozlanmış spor ayakkabıları ve top, uzun süredir hareket etmediğini gösterir. Hareketsizlik, yetersiz uyku ve fazla tuz-şeker içeren beslenme birlikte kalp ve damarları zorlar.")

t(tip="karar-tercih",kalip="görselli",z="zor",g="P11",
  k="Elif, tuz tüketimini azaltmak istiyor. Uzmanlar günlük tuz tüketiminin 5 gramdan az olmasını önermektedir. Elif ayrıca her öğleden sonra yaklaşık 1 g tuz içeren bir paket kraker yiyor. Tabloda Elif'in seçebileceği üç günlük menü ve öğünlerdeki yaklaşık tuz miktarları verilmiştir.\n\n**Kraker de hesaba katıldığında hangi menü ya da menüler öneriye uygundur?**",
  s=["Yalnız Menü 2","Menü 1 ve Menü 2","Yalnız Menü 1","Menü 2 ve Menü 3"],
  cel=[None,"Menü 1'in toplamı 5,5 g'dır; kraker ile 6,5 g'a ulaşır.",
       "Menü 1 krakersiz bile 5,5 g tuz içerir.","Menü 3'ün toplamı 6 g'dır; kraker ile 7 g'a ulaşır."],
  coz="Menülerdeki toplam tuz: Menü 1: 2,5 + 2 + 1 = 5,5 g; Menü 2: 0,5 + 1 + 1,5 = 3 g; Menü 3: 2 + 1,5 + 2,5 = 6 g. Kraker eklendiğinde değerler 6,5 g, 4 g ve 7 g olur. Yalnız Menü 2 günlük 5 gramın altında kalır.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P12",
  k="Zehra, 'Kalbimi koruyan atıştırmalıklar' konulu ödevi için annesiyle markete gitti. Annesi, Zehra'nın marketteki davranışını fotoğrafladı.\n\n**Zehra'nın çizimdeki davranışı, bilgi toplama sürecinin hangi aşamasına örnektir?**",
  s=["Ürün etiketlerini inceleyerek bilgi bulma","Bulduğu bilgiyi kaynakçaya kaydetme",
     "Araştırma sorusunu belirleme","Bilgiyi bir uzmana danışarak doğrulama"],
  cel=[None,"Zehra not almamakta, ürünlerin üzerindeki bilgileri incelemektedir.",
       "Zehra'nın sorusu zaten belirlidir; markette bilgiyi aramaktadır.","Çizimde bir uzmanla görüşme yoktur."],
  coz="Zehra iki ürünün paketindeki besin değeri tablolarını karşılaştırmaktadır. Ürün etiketleri, ürünün içerdiği tuz, şeker ve yağ miktarını gösteren bir bilgi kaynağıdır. Bu davranış, belirlenen araç kullanılarak bilgi bulma aşamasına örnektir.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P13",
  k="Sağlıklı yaşam projesinde dört öğrenci, buldukları birer bilgiyi not kartlarına yazdı. Öğretmen, bilgilerin kaydedilme biçimini değerlendirecek.\n\n**Hangi kart, bilginin kaydedilmesi açısından en uygun örnektir?**",
  s=["K","L","M","N"],
  cel=[None,"'Bir yerde okudum' ifadesi kaynağı belirtmez; bilginin nereden alındığı bulunamaz.",
       "M kartında kaynak ve tarih hiç yazılmamıştır.","Arkadaşın söylediği bilgi doğrulanmamıştır; ayrıca bilginin kendisi de yanlıştır."],
  coz="Bir bilgi kaydedilirken bilginin yanında kaynağı ve kaynağa ulaşılan tarih yazılmalıdır. K kartı bilgiyi, güvenilir kaynağını ve tarihini birlikte vermektedir. L ve M kartlarında kaynak belirsizdir; N kartında ise doğrulanmamış bir kişisel görüş kaydedilmiştir.")

t(tip="tanılayıcı akış",kalip="görselli",z="zor",g="P14",
  k="Bilişim teknolojileri öğretmeni, genel ağda bulunan bilgilerin nasıl değerlendirileceğini gösteren bir akış şeması hazırladı. Öğrenciler üç bilgiyi bu şemaya göre inceleyecek:\nX: Kalp sağlığıyla ilgili bir derneğin sitesinde yer alan ve ders kitabındaki bilgiyle uyuşan bir öneri\nY: Kim tarafından yazıldığı bilinmeyen bir sosyal medya paylaşımı\nZ: Adı ve mesleği belli bir yazarın kişisel sayfasında yer alan, ancak başka hiçbir güvenilir kaynakta bulunamayan bir bilgi\n\n**Şemaya göre X, Y ve Z bilgileri için yapılması gerekenler hangi seçenekte doğru verilmiştir?**",
  s=["X: Kaydet, Y: Kullanma, Z: Uzmana danış","X: Kaydet, Y: Uzmana danış, Z: Kullanma",
     "X: Uzmana danış, Y: Kullanma, Z: Kaydet","X: Kaydet, Y: Kaydet, Z: Uzmana danış"],
  cel=[None,"Y'nin yazarı belli olmadığından şemanın ilk sorusunda 'Hayır' yoluna gider; Z'nin yazarı bellidir.",
       "X'in kurumu bellidir ve başka kaynakla uyuşur; şemaya göre kaydedilir. Z başka kaynakla uyuşmadığı için kaydedilmez.",
       "Y'nin yazarı belli olmadığından kaydedilemez."],
  coz="X'in yayımlayan kurumu bellidir ve ders kitabıyla uyuşur; iki soruya da 'Evet' yanıtı verildiği için kaydedilir. Y'nin yazarı belli olmadığı için ilk sorudan 'Hayır' yoluyla 'Kullanma' sonucuna gider. Z'nin yazarı bellidir ama başka güvenilir kaynakla doğrulanamamıştır; bu nedenle uzmana danışılmalıdır.")

t(tip='koşullara uygun karar',kalip='görselli',z='orta',kurgu='KG13',g='P71',
  islev="Öğrenci Defne'nin aralıksız oturduğu süreyi yalnız görselden bulur.",
  k="Okul hemşiresi, Defne'ye uyanık olduğu saatlerde hiçbir zaman 2 saatten uzun süre aralıksız oturmamasını öneriyor. Defne okuldan sonraki programını çıkarıp ayağa kalkacağı ve kısa bir yürüyüş yapacağı saatlere alarm kuracak.\n\n**Defne alarmlarını hangi saatlere kurarsa öneriye uymuş olur?**",
  s=['17.30 ve 19.30',
     '18.30',
     '17.00 ve 20.00',
     '16.30 ve 17.30'],
  cel=[None,
       '6 saati ikiye böler; alarmdan önce de sonra da 3 saat aralıksız oturmuş olur.',
       'Etkinlik değiştiği saatleri seçer; 17.00 ile 20.00 arasında 3 saat aralıksız oturur.',
       "İlk iki aralık kısadır ama 17.30'dan 21.30'a kadar 4 saat aralıksız oturur."],
  coz="Defne 15.30'dan 21.30'a kadar oyun, ödev, yemek ve dizi boyunca hep oturmaktadır; etkinliğin değişmesi hareket ettiği anlamına gelmez. 6 saatlik oturmayı en çok 2 saatlik parçalara bölmek için 17.30 ve 19.30'da kalkması gerekir. Kısa yürüyüşler bacak kaslarını çalıştırarak kanın kalbe dönüşünü kolaylaştırır.")

t(tip="sınıflandırma",kalip="görselli",z="kolay",g="P16",
  k="Okul yönetimi, teneffüslerde öğrencilerin katıldığı etkinlikleri inceleyip bir rapor hazırlıyor. Rapora eklenen çizimde dört grup işaretlenmiştir.\n\n**Hangi iki grup, hem sosyal hem de dolaşım sistemini çalıştıran bir etkinlik yapmaktadır?**",
  s=["Yıldız ve daire","Yıldız ve üçgen","Daire ve kare","Üçgen ve kare"],
  cel=[None,"Üçgendeki öğrenciler telefonlarıyla ilgilenmekte, birbirleriyle konuşmamakta ve hareket etmemektedir.",
       "Satranç sosyal bir etkinliktir; ancak oturarak oynandığı için dolaşım sistemini çalıştırmaz.",
       "Üçgendeki grup ne sosyal ne de hareketli bir etkinlik yapmaktadır."],
  coz="Voleybol (yıldız) ve halk oyunu (daire), arkadaşlarla birlikte yapılan ve kalbi çalıştıran sosyal-sportif etkinliklerdir. Satranç (kare) sosyal bir etkinliktir ama oturarak oynanır. Bankta telefonlarına bakan öğrenciler (üçgen) ise hareketsizdir ve birbirleriyle etkileşim kurmamaktadır.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P17",
  k="Yeşilay gönüllüleri bir parkta 'Dumansız hava, sağlıklı kalp' etkinliği düzenledi. Etkinlik sırasında çekilen fotoğrafta, bankta oturan bir yetişkin ile yanındaki çocuk dikkat çekiyor.\n\n**Gönüllülerin, yetişkinin yanındaki çocuğun da sağlığı için uyarı yapmasının nedeni hangisidir?**",
  s=["Tütün dumanını soluyan çocuğun kanına zararlı maddeler geçerek kalbine ve damarlarına zarar verebilir.",
     "Sigara dumanı yalnız sigarayı içen kişiyi etkiler; uyarı yalnız yetişkin içindir.",
     "Duman yalnız ciğerleri etkiler; dolaşım sistemiyle ilgisi yoktur.",
     "Çocuk dondurma yediği için dumanın etkisi ortadan kalkar."],
  cel=[None,"Dumanı solumak zorunda kalan kişi de etkilenir; buna pasif içicilik denir.",
       "Dumandaki zararlı maddeler soluk alma yoluyla kana geçer ve kanla tüm vücuda taşınır.",
       "Yiyecek tüketmek, solunan dumanın zararını ortadan kaldırmaz."],
  coz="Tütün dumanındaki zararlı maddeler solunduğunda akciğerlerden kana geçer ve kanla birlikte kalbe ve tüm damarlara ulaşır. Bu nedenle dumanı yalnız soluyan çocuk da etkilenir. Yeşilay gibi kuruluşlar, dolaşım sisteminin sağlığı için tütün ve tütün dumanından uzak durulmasını önerir.")

T.append(dict(tip="bilgi zinciri",kalip="görselli",z="zor",g="P18",kurgu="KG4",
 k="Büyükannesinin telefonuna gelen paylaşımdan kuşkulanan Metehan, bilginin izini geriye doğru sürüyor ve ilk kaynağına ulaşıyor. Bilginin elden ele nasıl geçtiğini bir şemada gösteriyor.\n\n**Raporda bulunmayan bir bilgi, zincire ilk kez hangi kaynakta eklenmiştir?**",
 s=["Üniversite duyurusunda",
 "Dergi yazısında",
 "Haber sitesinde",
 "Sosyal medyada"],
 cel=["Duyuruda cümlenin sırası değişmiştir, ama kişi sayısı, süre ve nabız bilgisi raporla aynıdır.",
 "\"12 hafta\" yerine \"üç ay\", \"30 dakika\" yerine \"yarım saat\" yazılması yeni bilgi sanılmıştır; ölçüler eşittir.",
 None,
 "En abartılı cümle burada olduğu için seçilmiştir; oysa damar tıkanıklığı daha önce haber sitesinde eklenmiştir."],
 coz="Rapor yalnız dinlenme nabzının ortalama 5 atım düştüğünü söyler. Duyuru aynı bilgiyi başka sırayla, dergi ise 12 haftayı üç ay ve 30 dakikayı yarım saat diye yazarak aktarır; anlam değişmez. Haber sitesi raporda olmayan \"damar tıkanıklıkları açıldı\" bilgisini ekler. Sosyal medya da bu eklenen bilgiyi büyütür.",
 islev="Öğrenci her kaynağın ne yazdığını yalnız şemadan alır.",
 sira=True,dogru="Haber sitesinde"))

t(tip='hata bulma',kalip='görselli',z='orta',kurgu='KG4',g='P72',sira=True,dogru='3',
  islev='Öğrenci kaynaktaki bilgileri ve alınan notları yalnız görselden alır.',
  k='Burcu, kalp sağlığı raporu için bulduğu bilgileri kendi cümleleriyle defterine yazıyor. Rapora geçirmeden önce notlarını kaynaklarla karşılaştırınca birinin anlamının değiştiğini fark ediyor.\n\n**Burcu kaç numaralı notunu düzeltmelidir?**',
  s=['1',
     '2',
     '3',
     '4'],
  cel=["'5 gramdan az' ile '5 gramın altında' aynı anlama gelir; sözcükler değişse de bilgi değişmemiştir.",
       "Uyku süresi aynıdır; 'her gece' ile 'geceleri' aynı öneriyi anlatır.",
       None,
       "'Önerilmez' ile 'önerilmiyor' aynı bilgiyi verir; anlam değişmemiştir."],
  coz="Bilgi kaydedilirken sözcükler değişebilir ama anlam değişmemelidir. 3. kaynakta 'en az 60 dakika' yazarken Burcu 'en çok 60 dakika' yazmıştır. Böylece alt sınır üst sınıra dönüşmüş ve günde 90 dakika hareket eden bir genç yanlış yapıyormuş gibi görünmüştür. Not 'günde en az 60 dakika' olarak düzeltilmelidir.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P20",
  k="Rehberlik öğretmeni, yedinci sınıf öğrencilerinin hafta içi ve hafta sonundaki günlük ortalama ekran, hareket ve uyku sürelerini grafiğe dönüştürdü. Uzmanlar gençlere her gün en az 1 saat hareket ve 8-10 saat uyku önermektedir.\n\n**Grafiğe dayanan yorumlardan hangisi doğrudur?**",
  s=["Hafta sonu ekran süresi artarken hareket süresi önerilen 1 saatin altına düşmüştür.","Hafta sonu uyku arttığı için bütün alışkanlıklar iyileşmiştir.",
     "Hafta içi hareket süresi önerinin altındadır.","Ekran süresi hafta içi ve hafta sonu aynıdır."],
  cel=[None,"Uyku süresi öneri aralığında kalmış, ancak ekran süresi artmış ve hareket süresi azalmıştır.",
       "Hafta içi hareket süresi 1,5 saattir; önerilen 1 saatin üzerindedir.","Ekran süresi hafta içi 2,5, hafta sonu 6 saattir."],
  coz="Grafikte ekran süresi hafta içi 2,5 saatten hafta sonu 6 saate çıkmıştır. Hareket süresi ise 1,5 saatten 0,5 saate düşerek önerilen 1 saatin altına inmiştir. Uyku süreleri (8,5 ve 10 saat) öneri aralığındadır; bu yalnız uykunun yeterli olduğunu gösterir, diğer alışkanlıkların iyileştiğini göstermez.")

t(tip='sınıflandırma',kalip='görselli',z='kolay',g='P73',
  k='Bilgi okuryazarlığı haftasında yapılan grid etkinliğinde altı kutuya bilgi toplama ve doğrulamayla ilgili ifadeler yazıldı.\n\n**Doğru ifadelerin bulunduğu kutular hangi seçenekte eksiksiz verilmiştir?**',
  s=['1, 3, 4 ve 6',
     '1, 3 ve 6',
     '1, 2, 3 ve 6',
     '3, 4, 5 ve 6'],
  cel=[None,
       '4. kutu da doğrudur; sağlık önerileri zamanla güncellenebilir.',
       '2. kutu yanlıştır; beğeni sayısı bilginin doğruluğunu göstermez.',
       '5. kutu yanlıştır; reklamın amacı ürünü satmaktır.'],
  coz='Bilginin kaynağı ve tarihi not edilmelidir (1); uzmanla görüşme bir bilgi toplama aracıdır (3); eski tarihli bilginin güncel olup olmadığı kontrol edilmelidir (4); bilgiyi birkaç güvenilir kaynakla karşılaştırmak doğrulamaya yardım eder (6). Çok beğeni alan paylaşımın doğru olması gerekmez (2) ve reklamlar tarafsız değildir (5).')

t(tip="hata bulma",kalip="görselli",z="zor",g="P22",
  k="Sağlık kulübü, okul koridoruna asılacak 'Kalbini sev, harekete geç!' afişinin taslağını hazırladı. Danışman öğretmen, afişteki bir kutunun bilimsel olarak yanlış bilgi içerdiğini söyledi.\n\n**Düzeltilmesi gereken kutu ve doğru bilgi hangi seçenekte verilmiştir?**",
  s=["Uyku kutusu; gençler için günde 8-10 saat uyku önerilir.","Hareket kutusu; gençler için haftada bir gün hareket yeterlidir.",
     "Beslenme kutusu; şekerli içecekler kalbi güçlendirdiği için artırılmalıdır.","Kaynaklar kutusu; okul hemşiresi güvenilir bir kaynak değildir."],
  cel=[None,"Hareket kutusundaki bilgi doğrudur; gençlere her gün en az 60 dakika hareket önerilir.",
       "Beslenme kutusundaki bilgi doğrudur; şekerli içeceklerin azaltılması önerilir.",
       "Okul hemşiresi sağlık konusunda bilgi alınabilecek bir alan uzmanıdır."],
  coz="Afişteki 'Gençler için 5 saat uyku yeterlidir.' bilgisi yanlıştır. Ergenlik çağındaki gençlere her gece 8-10 saat uyku önerilir; yetersiz uyku kalbin dinlenmesini engeller ve dolaşım sisteminin sağlığını olumsuz etkiler. Hareket, beslenme ve kaynaklar kutularındaki bilgiler doğrudur.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P23",
  k="İki öğrenci, 'Okulda kalp sağlığımızı nasıl koruruz?' sorusunu araştırmak için okul hemşiresiyle görüştü. Görüşme sırasında çekilen fotoğraf okul gazetesinde yayımlandı.\n\n**Fotoğrafta öğrencilerin kullandığı bilgi toplama aracı ve bilgiyi kaydetme yöntemleri hangi seçenekte birlikte verilmiştir?**",
  s=["Alan uzmanıyla görüşme; not alma ve ses kaydı","Genel ağda arama; ekran görüntüsü alma",
     "Basılı kaynak inceleme; kitaptan fotokopi çekme","Anket uygulama; sonuçları grafiğe dökme"],
  cel=[None,"Fotoğrafta bilgisayar ya da genel ağ kullanımı yoktur.",
       "Öğrenciler bir kitap değil, okul hemşiresini kaynak olarak kullanmaktadır.","Öğrenciler birçok kişiye soru sormamakta, tek bir uzmanla görüşmektedir."],
  coz="Okul hemşiresi sağlık konusunda bilgi alınabilecek bir alan uzmanıdır; öğrenciler onunla görüşerek bilgi toplamaktadır. Bir öğrenci deftere not alırken diğeri ses kayıt cihazı kullanmaktadır. Not alma ve ses kaydı, görüşmede elde edilen bilgilerin kaydedilme yöntemleridir.")

t(tip="varsayım",kalip="grafikli",z="zor",g="P24",
  k="Nehir, on gün boyunca her gün kaç dakika hareket ettiğini akıllı saatiyle ölçüp grafiğe aktardı. Nehir her gün okula servisle gidiyor. Okul hemşiresi, servis yerine yürüyerek gidip gelirse her gün hareket süresine 25 dakika ekleneceğini söyledi.\n\n**Nehir bu on gün boyunca okula yürüyerek gidip gelseydi, kaç gün önerilen en az hareket süresine ulaşmış olurdu?**",
  s=["8","0","2","10"],
  cel=[None,"Yürüyüş eklenmeden hiçbir gün 60 dakikaya ulaşılmamıştır; soru yürüyüş eklendiğindeki durumu sormaktadır.",
       "2, yürüyüş eklendiğinde bile 60 dakikaya ulaşılamayan gün sayısıdır.",
       "3. ve 8. günlerde 30 + 25 = 55 dakika olur; bu değer 60 dakikanın altındadır."],
  coz="Her güne 25 dakika eklendiğinde süreler 60, 65, 55, 70, 75, 60, 65, 55, 70 ve 65 dakika olur. 60 dakikanın altında kalan yalnız 3. ve 8. günlerdir (55 dakika). Bu nedenle 10 günün 8'inde öneriye ulaşılmış olurdu; günlük hayattaki küçük değişiklikler dolaşım sistemine önemli katkı sağlar.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P25",
  k="Futbol antrenmanından sonra susayan Ayşe'ye takım arkadaşı bir enerji içeceği uzattı. Ayşe, okulda hazırladıkları içecek tablosunu hatırladı.\n\n**Tabloya göre Ayşe'nin dolaşım sisteminin sağlığı için yapacağı en uygun seçim ve gerekçesi hangisidir?**",
  s=["Su içmelidir; şeker ve kafein içermez, vücudun kaybettiği sıvıyı karşılar.","Enerji içeceği içmelidir; yorgunluğunu hemen giderir.",
     "Kola içmelidir; şekeri enerji verir ve kalbi güçlendirir.","Hazır meyve suyu içmelidir; kafein içermediği için şekeri de yoktur."],
  cel=[None,"Enerji içeceği en fazla şekeri ve yüksek miktarda kafeini içerir; kalbi hızlandırır ve gençlere önerilmez.",
       "Kola 7 küp şeker ve kafein içerir; fazla şeker kalbi ve damarları zorlar.",
       "Tabloya göre hazır meyve suyunda kafein yoktur ama 5 küp şeker vardır."],
  coz="Tabloda su ve ayran şeker ya da kafein içermez. Enerji içeceği 8 küp şeker ve yüksek miktarda kafein içerir; kafein kalbin hızlı çalışmasına neden olur ve gençlere önerilmez. Antrenmandan sonra kaybedilen sıvıyı karşılamak için en uygun seçim sudur.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P26",
  k="Sınıf başkanı, 'Sağlıkla ilgili bilgileri en çok nereden öğreniyorsunuz?' sorusunu 30 arkadaşına sordu; her öğrenci bir seçenek işaretledi.\n\n**Grafiğe göre sınıf için yapılabilecek en uygun öneri hangisidir?**",
  s=["Öğrencilere güvenilir kaynakları tanıtan ve bilgi doğrulamayı öğreten bir etkinlik düzenlenmelidir.",
     "Sosyal medya en çok kullanılan kaynak olduğu için en güvenilir kaynak da odur.",
     "Uzman görüşü en az seçilen kaynak olduğu için kullanılmamalıdır.",
     "Ders kitabı ve dergiler hiç kullanılmamaktadır."],
  cel=[None,"Bir kaynağın çok kullanılması güvenilir olduğunu göstermez.",
       "Uzman görüşü güvenilir bir bilgi toplama aracıdır; az kullanılması önemsiz olduğunu göstermez.",
       "Ders kitabı ve dergileri 3 öğrenci seçmiştir."],
  coz="Grafikte 30 öğrencinin 22'si (14 + 8) bilgiyi sosyal medya ve video sitelerinden almaktadır. Bu kaynaklarda yazar ve dayanak çoğu zaman belirsizdir. Sağlık kurumlarının siteleri, basılı kaynaklar ve uzman görüşü ise yalnız 8 öğrenci tarafından seçilmiştir; bu nedenle güvenilir kaynakları tanıtan ve doğrulamayı öğreten bir etkinlik gereklidir.")

t(tip="olumsuz kök",kalip="görselli",z="kolay",g="P27",
  k="Fen bilimleri öğretmeni, 'Kalp sağlığı' projesinde bilgi toplayan dört öğrencinin çalışmalarını çizimlerle gösterdi.\n\n**Çizimlerdeki öğrencilerden hangisinin yaptığı, doğru bir bilgi toplama yöntemi <u>değildir</u>?**",
  s=["N","K","L","M"],
  cel=[None,"K, basılı bir kaynaktan bilgi toplayıp kaynağın adını kaydetmektedir.",
       "L, bir alan uzmanıyla görüşüp not almaktadır.","M, iki kaynağı karşılaştırarak bilgiyi doğrulamaktadır."],
  coz="Bilgi toplamada güvenilir kaynaklar kullanılır, bilgiler doğrulanır ve kaynaklarıyla birlikte kaydedilir. K basılı kaynaktan not alıp kaynağı yazmakta, L uzmanla görüşmekte, M ise iki kaynağı karşılaştırmaktadır. N'deki öğrenci arkadaşının çalışmasını izinsiz kopyalamaktadır; bu hem bilgi toplama yöntemi değildir hem de etik değildir.")

t(tip='neden-sonuç',kalip='görselli',z='orta',g='P28',
  k="Mert, eylül ayında okulun dördüncü katına çıkarken çok yoruluyordu. Ekim ayından itibaren her gün okula bisikletle gidip gelmeye başladı. Annesi, Mert'in eylül ve aralık aylarında merdiven çıkarken çizdiği resimleri karşılaştırdı.\n\n**Aralık ayında Mert'in merdivenleri daha kolay çıkabilmesinin en olası nedeni hangisidir?**",
  s=['Güçlenen kalbi, kaslarına daha kolay kan ulaştırmaktadır.',
     'Soğuk hava, kaslarının oksijen ihtiyacını ortadan kaldırmaktadır.',
     'Kalbi, merdiven çıkarken artık hiç hızlanmamaktadır.',
     'Kasları, artık kandan oksijen almadan çalışabilmektedir.'],
  cel=[None,
       'Kaslar her havada oksijen kullanır; soğuk hava bu ihtiyacı ortadan kaldırmaz.',
       'Merdiven çıkarken herkesin nabzı artar; güçlü kalp yalnız daha az hızlanarak yeterli kan pompalar.',
       'Kaslar çalışmak için oksijene ihtiyaç duyar; bu oksijeni kan taşır.'],
  coz='Mert üç ay boyunca her gün bisiklet sürmüştür. Düzenli hareket kalp kasını güçlendirir; kalp her atımda daha çok kan pompalayarak kaslara oksijen ve besini daha kolay ulaştırır. Bu nedenle Mert aynı merdiveni aralık ayında daha az yorularak çıkabilmektedir.')

t(tip='gözlem yorumlama',kalip='görselli',z='kolay',kurgu='KG8',g='P78',
  islev='Öğrenci üç öğrencinin okula nasıl gittiğini yalnız görselden alır.',
  k='Üç arkadaş her sabah okula farklı biçimde gidiyor. Beden eğitimi öğretmeni, yolda kendi kaslarını düzenli çalıştıranların kalbini de güçlendirdiğini anlatıyor.\n\n**Öğretmenin sözüne göre okul yolunda kalbini güçlendiren öğrenci ya da öğrenciler hangileridir?**',
  s=['Yalnız M',
     'L ve M',
     'K ve L',
     'Yalnız L'],
  cel=[None,
       "L yol alırken ayakta durmaktadır; scooter'ı kasları değil elektrikli motor götürür.",
       "K araçta oturmakta, L motorlu scooter'da hareketsiz durmaktadır; ikisinin de kasları düzenli çalışmaz.",
       "L'nin hızlı ilerlemesi kaslarının çalıştığını göstermez; M yürüdüğü hâlde seçilmemiştir."],
  coz="Kalbi güçlendiren, kişinin hızla yer değiştirmesi değil kaslarının düzenli çalışmasıdır. M yürürken bacak kasları çalışır, kalbi bu kaslara daha çok kan pompalar. K araçta oturur. L ise elektrikli scooter'ın üstünde hareketsiz durur; işi motor yapar.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P30",
  k="Okul aile birliği, kantinde satılan ürünleri dolaşım sisteminin sağlığını gözeterek yeniden düzenlemek istiyor. Kantin tezgâhının çiziminde dört ürün grubu işaretlenmiştir.\n\n**Kantinden kaldırılması önerilecek ürün grupları hangi seçenekte birlikte verilmiştir?**",
  s=["Üçgen ve kare","Yıldız ve daire","Yıldız ve kare","Daire ve üçgen"],
  cel=[None,"Taze meyve (yıldız) ile su ve ayran (daire) dolaşım sistemi için uygun seçeneklerdir.",
       "Taze meyve (yıldız) uygun bir atıştırmalıktır.","Su ve ayran (daire) şeker ve kafein içermez."],
  coz="Enerji içecekleri (üçgen) yüksek miktarda kafein ve şeker içerir; kalbi hızlandırır ve gençlere önerilmez. Cips ve kızartılmış atıştırmalıklar (kare) fazla tuz ve yağ içerir; kalbi ve damarları zorlar. Taze meyve (yıldız), su ve ayran (daire) ise sağlıklı seçeneklerdir.")

t(tip='deney tasarımı',kalip='görselli',z='zor',g='P31',
  k="Fen kulübü, 'Ders aralarında hareket etmek, ders sonundaki nabzı etkiler mi?' sorusunu araştırmak için üç grup oluşturdu. Gruplara ders arasında farklı etkinlikler yaptırıp nabızlarını ölçtüler ve planı tabloya yazdılar.\n\n**Bu planla elde edilen sonuçların güvenilir olmamasının nedeni hangisidir?**",
  s=['Nabızların farklı derslerin sonunda ölçülmesi',
     'Gruplardaki öğrenci sayılarının eşit olması',
     'Gruplara farklı etkinlikler yaptırılması',
     'Kalbin çalışmasının nabızla ölçülmesi'],
  cel=[None,
       'Grupların öğrenci sayısının eşit olması karşılaştırmayı kolaylaştırır.',
       'Araştırmada değiştirilen değişken ders arası etkinliktir; farklı etkinlikler araştırmanın amacına uygundur.',
       'Nabız, kalbin çalışma hızını gösterdiği için dolaşım sistemi hakkında bilgi verir.'],
  coz='Araştırmada değiştirilen değişken ders arasında yapılan etkinliktir; diğer koşullar bütün gruplarda aynı tutulmalıdır. Planda nabız matematik, beden eğitimi ve müzik derslerinin sonunda ölçülmüştür. Özellikle beden eğitimi dersi nabzı kendiliğinden yükseltir; bu nedenle ölçümler aynı dersin sonunda yapılmalıdır.')

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",g="P32",sira=True,s=ONC,dogru="I ve III",
  k="Sağlık sınıfında, aile sofrasındaki alışkanlıkları gösteren bir çizim incelendi. Öğrenciler çizimdeki işaretli bölümlerle ilgili üç yorum yaptı:\nI. Üçgenle gösterilen davranış, tuz tüketimini artırarak kalbi ve damarları zorlar.\nII. Daireyle gösterilen besinler, yağ oranı düşük olduğu için her gün çok miktarda tüketilmelidir.\nIII. Yıldızla gösterilen salata ve kareyle gösterilen su, dolaşım sisteminin sağlığını destekler.\n\n**Hangi yorumlar doğrudur?**",
  cel=["III de doğrudur; sebzeler ve su dolaşım sağlığını destekler.","II yanlıştır; kızartmalar yağ oranı yüksek besinlerdir.",None,
       "II yanlıştır; kızartmaların sık ve fazla tüketilmesi kalbi ve damarları zorlar."],
  coz="Babanın yemeğe bolca tuz eklemesi ve turşu tüketmesi (üçgen) tuz tüketimini artırır; fazla tuz kalbi ve damarları zorlar (I doğru). Kızartılmış patates ve köfte (daire) yağ oranı yüksek besinlerdir; sık ve fazla tüketilmemelidir (II yanlış). Salata ve su (yıldız ve kare) dolaşım sisteminin sağlığını destekler (III doğru).")

t(tip='model-benzetme',kalip='bağlam',z='kolay',
  k='Öğretmen, bir bilgiyi tek bir kaynağa değil birkaç güvenilir kaynağa bakarak doğrulamanın önemini günlük hayattan bir benzetmeyle anlatmak istiyor.\n\n**Öğretmenin amacına en uygun benzetme hangisidir?**',
  s=['Yolu bulmak için hem haritaya hem levhaya bakmak',
     'Bir kitabı yalnız kapağına bakarak seçmek',
     'Bir yarışmada ilk duyduğu cevabı hemen söylemek',
     'Bir oyunu yalnız reklamını izleyerek satın almak'],
  cel=[None,
       'Yalnız kapağa bakmak tek ve yetersiz bir bilgiye dayanmaktır.',
       'İlk duyulan cevabı kontrol etmeden söylemek doğrulama yapmamaktır.',
       'Reklam tarafsız bir kaynak değildir; tek kaynağa güvenmeyi gösterir.'],
  coz='Doğrulama, bir bilginin birden fazla güvenilir kaynakla karşılaştırılmasıdır. Yolu bulmak için hem haritaya hem levhalara bakmak, iki bağımsız kaynağın birbirini doğrulamasına benzer. Diğer seçeneklerde tek ve yetersiz bir kaynağa göre karar verilmektedir.')

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,s=ONC2,dogru="II ve III",
  k="Rehberlik servisi, teknoloji bağımlılığının dolaşım sistemine etkisini anlatan bir seminer düzenledi. Seminerden sonra öğrenciler kendi alışkanlıklarını yazdı:\nI. Ahmet: 'Gece yarısına kadar telefonla oynuyorum, sabah zor uyanıyorum.'\nII. Buse: 'Ekran süremi günde 2 saatle sınırladım, akşamları basketbol oynuyorum.'\nIII. Ceren: 'Ders çalışırken her saat başı kalkıp biraz yürüyorum.'\n\n**Hangi öğrencilerin alışkanlıkları dolaşım sisteminin sağlığını destekler?**",
  cel=["III de desteklemektedir; uzun oturmaları hareketle bölmek kan akışına yardım eder.","I desteklemez; uzun ekran süresi uykuyu azaltır ve hareketsizliğe yol açar.",None,
       "I desteklemez; Ahmet'in alışkanlığı uykusuzluğa ve hareketsizliğe yol açar."],
  coz="Ahmet'in gece yarısına kadar telefonla oynaması hem uykusunu azaltır hem de hareketsiz kalmasına yol açar (I). Buse ekran süresini sınırlamış ve akşamları spor yapmaktadır (II). Ceren uzun oturmaları kısa yürüyüşlerle bölmektedir (III). II ve III dolaşım sisteminin sağlığını destekler.")

t(tip='genelleme çürütme',kalip='bağlam',z='kolay',kurgu='KG10',
  k="Umut, 'Kalbi güçlendirmek için mutlaka spor salonunda ağır egzersiz yapmak gerekir.' diyor. Seda, Umut'un düşüncesinin yanlış olduğunu gerçek bir örnekle göstermek istiyor.\n\n**Seda'nın vereceği en uygun örnek hangisidir?**",
  s=['Üç ay her gün yürüyen dedesinin dinlenme nabzının düşmesi',
     'Her gün ağır egzersiz yapan ağabeyinin nabzının düşük olması',
     'Mahalledeki spor salonunun üye sayısının iki katına çıkması',
     'Komşusunun ilk ağır egzersizden sonra kaslarının ağrıması'],
  cel=[None,
       "Bu örnek Umut'un söylediğine uyar; onu çürütmez.",
       'Üye sayısı kalbin güçlenmesiyle ilgili bir kanıt değildir.',
       'Kas ağrısı kalbin güçlenip güçlenmediğini göstermez.'],
  coz="Umut'un genellemesini çürütmek için, spor salonuna gitmeden kalbi güçlenen bir kişi örneği gerekir. Üç ay her gün yürüyen dedenin dinlenme nabzı düşmüştür. Bu, kalbinin her atımda daha çok kan pompalayacak kadar güçlendiğini gösterir. Demek ki yürüyüş gibi düzenli hareketler de kalbi güçlendirir.")

t(tip="görüş değerlendirme",kalip="uzun şıklı",z="zor",
  k="Sınıfta enerji içecekleri tartışılıyor:\nCan: 'Sporcular enerji içeceği içiyor; demek ki kalbe yararlı.'\nDerya: 'İçeceğin kutusunda yüksek kafein içerdiği ve çocuklara önerilmediği yazıyor.'\nEmir: 'Ben bir kez içtim, hiçbir şey olmadı; o hâlde herkes içebilir.'\nFulya: 'Sağlık Bakanlığının sitesinde de gençlerin enerji içeceği tüketmemesi gerektiği yazıyor.'\n\n**Bu görüşlerle ilgili hangi değerlendirme en geçerlidir?**",
  s=["Derya ve Fulya'nın görüşleri, ürün etiketi ve resmî bir kurum gibi birbirini doğrulayan iki kaynağa dayandığı için en güvenilir görüşlerdir.",
     "Can'ın görüşü en geçerlidir; çünkü sporcuların tercihleri, bir ürünün kalbe yararlı olduğunu kanıtlayan bilimsel bir kaynaktır.",
     "Emir'in görüşü en geçerlidir; çünkü kendi deneyimine dayanmaktadır ve kişisel deneyim her zaman herkes için geçerli sonuç verir.",
     "Dört görüş de eşit derecede geçerlidir; çünkü herkesin kendi düşüncesini söyleme hakkı vardır ve görüşler kanıtla karşılaştırılamaz."],
  cel=[None,"Sporcuların bir ürünü kullanması, o ürünün yararlı olduğunu gösteren bilimsel bir kanıt değildir.",
       "Tek bir kişinin tek bir deneyimi herkes için genelleme yapmaya yetmez.",
       "Görüş bildirmek herkesin hakkıdır; ancak görüşlerin geçerliliği dayandıkları kanıtlara göre değerlendirilir."],
  coz="Derya ürünün etiketindeki bilgiye, Fulya ise resmî bir sağlık kurumunun açıklamasına dayanmaktadır; iki kaynak birbirini doğrulamaktadır. Can, sporcuların davranışından yanlış bir genelleme yapmaktadır. Emir ise tek bir kişisel deneyimden herkes için sonuç çıkarmaktadır.")

t(tip='kuralı uygulama',kalip='bağlam',z='kolay',kurgu='KG14',
  k='Okul hemşiresi, bir etkinliğin kalbi güçlendirmesi için iki koşul söylüyor: Büyük kaslar en az 10 dakika sürekli çalışmalı ve kişi hafifçe hızlı solumaya başlamalıdır.\n\n**Hangi etkinlik iki koşulu birlikte sağlar?**',
  s=['Bahçede yirmi dakika kuru yaprak süpürmek',
     'Heyecanlı bir maçı televizyondan izlemek',
     'Asansörle onuncu kattaki eve çıkmak',
     'Balkonda yirmi dakika kitap okumak'],
  cel=[None,
       'Heyecanla nabız artabilir ama büyük kaslar çalışmaz; ilk koşul sağlanmaz.',
       'Yukarı çıkaran asansördür; kişi hareketsiz durur.',
       'Süre uzundur ama kaslar çalışmaz ve soluma hızlanmaz.'],
  coz='Yaprak süpürürken kol, sırt ve bacak kasları yirmi dakika boyunca çalışır ve soluma hafifçe hızlanır; iki koşul da sağlanır. Maç izlerken nabız heyecanla artsa bile kaslar çalışmaz. Demek ki spor salonu dışındaki günlük işler de dolaşım sisteminin sağlığını destekleyebilir.')

t(tip="olumsuz kök",kalip="bağlam",z="orta",
  k="Bilgi toplama sürecinin 'kaydetme' basamağını öğrenen öğrenciler, kaydetme sırasında dikkat edilmesi gerekenleri listeledi.\n\n**Listeye yazılan maddelerden hangisi kaydetme basamağında yapılması gerekenlerden biri <u>değildir</u>?**",
  s=["Kaynağı hatırlanamayan bilgileri, kaynak yerine 'internet' yazarak kaydetmek","Bilginin alındığı kaynağı ve tarihi yazmak",
     "Bilgileri konu başlıklarına göre düzenlemek","Görüşme yapılan kişinin adını ve görevini not etmek"],
  cel=[None,"Kaynağın ve tarihin yazılması, bilgiye yeniden ulaşmayı ve doğrulamayı sağlar.",
       "Bilgileri başlıklara göre düzenlemek, raporu ya da posteri hazırlarken kolaylık sağlar.","Görüşülen kişinin adı ve görevi, bilginin kaynağını gösterir."],
  coz="Kaydetme basamağında bilgi; kaynağı, tarihi ve düzenli bir biçimde not edilir. 'İnternet' yazmak bir kaynak belirtmek değildir; bilginin hangi siteden alındığı bilinmezse bilgi yeniden kontrol edilemez. Kaynağı bilinmeyen bir bilgi kaydedilmemeli, önce kaynağı bulunmalıdır.")

t(tip="varsayım",kalip="bağlam",z="zor",
  k="Bir okulda 'Sağlıklı Yaşam Ayı' boyunca öğrencilerin kantinden aldığı ürünler kaydedildi. Ay sonunda öğretmen şu soruyu sordu: 'Kantinde gazlı içecek ve cips yerine yalnız su, ayran ve taze meyve satılsaydı ne olurdu?'\n\n**Öğretmenin sorusuna verilebilecek bilimsel temelli en uygun yanıt hangisidir?**",
  s=["Öğrencilerin şeker ve tuz tüketimi azalır; bu durum kalp ve damarların daha az zorlanmasına katkı sağlardı.",
     "Öğrencilerin dolaşım sistemi hiç etkilenmezdi; çünkü kantin yalnız okul saatlerinde açıktır.",
     "Öğrencilerin kalbi zayıflardı; çünkü şekerli içecekler kalbe enerji verir.",
     "Öğrencilerin hareket süresi kendiliğinden günde 60 dakikaya çıkardı."],
  cel=[None,"Okulda geçen süre günün önemli bir bölümüdür; okulda yapılan seçimler de beslenmeyi etkiler.",
       "Fazla şeker kalbi güçlendirmez; tersine kalbi ve damarları zorlar.","Kantindeki ürünlerin değişmesi beslenmeyi etkiler; hareket süresini doğrudan artırmaz."],
  coz="Gazlı içecekler fazla şeker, cips ise fazla tuz ve yağ içerir. Bu ürünler yerine su, ayran ve taze meyve tüketilmesi öğrencilerin şeker ve tuz alımını azaltır. Bu da kalp ve damarların daha az zorlanmasına katkı sağlar; ancak hareket süresi ayrıca artırılmalıdır.")

t(tip='neden-sonuç',kalip='bağlam',z='zor',
  k='Uzun otobüs yolculuklarında şoförler, yolculara her iki saatte bir mola verildiğini ve molada biraz yürümelerini öneriyor. Benzer şekilde, okul hemşiresi de ders çalışırken her saat başı kısa bir süre kalkıp hareket etmeyi öneriyor.\n\n**Bu önerilerin dolaşım sistemiyle ilgili ortak nedeni hangisidir?**',
  s=['Bacak kasları çalışınca kanın kalbe dönüşü kolaylaşır.',
     'Kısa bir yürüyüş kandaki alyuvar sayısını iki katına çıkarır.',
     'Yürürken kalp atışı durduğu için kalp dinlenmiş olur.',
     'Ayağa kalkınca kan yalnız bacaklarda toplanıp orada kalır.'],
  cel=[None,
       'Kısa bir yürüyüş, kandaki alyuvar sayısını değiştirmez.',
       'Kalp hiçbir zaman durmadan çalışır; yürürken durmaz, biraz hızlanır.',
       'Yürüyüşte çalışan kaslar toplardamarları sıkıştırır; kan bacaklarda birikmez, kalbe döner.'],
  coz='Uzun süre oturulduğunda bacaklardaki kasların hareketi azalır ve kanın bacaklardan kalbe dönüşü yavaşlar. Kısa yürüyüşlerde çalışan bacak kasları toplardamarlara baskı yaparak kanın kalbe dönmesine yardım eder. Bu nedenle uzun oturmaların hareketle bölünmesi dolaşım sisteminin sağlığını destekler.')

t(tip="hipotez sınama",kalip="bağlam",z="zor",
  k="Can, 'Merdiven çıkmak nabzı asansörle çıkmaktan daha çok artırır.' hipotezini sınamak istiyor. Beş arkadaşının nabzını önce dinlenirken ölçtü. Ardından aynı arkadaşlarından dördüncü kata önce asansörle çıkmalarını istedi ve nabızlarını ölçtü. Arkadaşlarının nabzı normale döndükten sonra aynı kata merdivenle çıkmalarını istedi ve nabızlarını yeniden ölçtü.\n\n**Can'ın hipotezini desteklemesi için hangi sonucun elde edilmesi gerekir?**",
  s=["Merdivenle çıktıktan sonraki nabızların, asansörle çıktıktan sonrakilerden belirgin biçimde yüksek olması",
     "Asansörle çıktıktan sonraki nabızların dinlenme nabzından yüksek olması",
     "Beş arkadaşın dinlenme nabızlarının birbirine eşit olması",
     "Merdivenle ve asansörle çıktıktan sonraki nabızların birbirine eşit olması"],
  cel=[None,"Bu sonuç asansör ile merdiveni karşılaştırmaz; hipotez iki yöntemi karşılaştırmaktadır.",
       "Dinlenme nabızlarının eşit olması hipotezle ilgili değildir; hipotez, iki çıkış biçiminin etkisini karşılaştırır.",
       "Nabızların eşit olması hipotezi destekleyen değil, desteklemeyen bir sonuçtur."],
  coz="Can'ın hipotezi merdivenle çıkmanın nabzı asansöre göre daha çok artırdığını öne sürmektedir. Bu hipotezin desteklenmesi için merdivenden sonraki nabız değerlerinin asansörden sonrakilerden belirgin biçimde yüksek çıkması gerekir. Can, ölçümler arasında nabzın normale dönmesini bekleyerek iki durumu karşılaştırılabilir kılmıştır.")

t(tip='karşılaştırma',kalip='uzun şıklı',z='kolay',
  k="Aslı ve Burak, 'Uyku düzeni dolaşım sistemini nasıl etkiler?' sorusunu araştırmak için birer plan hazırladı.\nAslı'nın planı: Sağlık Bakanlığının sitesi ve ders kitabından bilgi toplamak, okul hemşiresine danışmak, bilgileri kaynaklarıyla birlikte deftere yazmak.\nBurak'ın planı: Bir sosyal medya uygulamasında bu konudaki ilk videoyu izlemek ve izlediklerini aklında tutmak.\n\n**İki planla ilgili hangi karşılaştırma doğrudur?**",
  s=["Aslı'nınki daha uygundur; birden çok güvenilir kaynak kullanıp bilgiyi kaydetmektedir.",
     "Burak'ınki daha uygundur; tek videoyla bilgiye çok daha kısa sürede ulaşmaktadır.",
     'İkisi de aynı derecede uygundur; her iki planda da en az bir araç kullanılmaktadır.',
     "Aslı'nınki uygun değildir; hemşireye danışmak bilgi toplama aracı sayılmamaktadır."],
  cel=[None,
       'Hız, güvenilirliği göstermez; Burak tek ve kaynağı belirsiz bir videoya dayanmakta, bilgiyi de kaydetmemektedir.',
       "Burak'ın planında doğrulama ve kaydetme basamakları yoktur; bu yüzden iki plan eşit değildir.",
       'Alan uzmanıyla görüşmek önemli bir bilgi toplama aracıdır.'],
  coz="Aslı resmî bir kurumun sitesi, ders kitabı ve uzman görüşü gibi birbirini doğrulayabilecek farklı güvenilir araçlar kullanmakta ve bilgileri kaynaklarıyla kaydetmektedir. Burak ise kaynağı belirsiz tek bir videoyla yetinmekte, bilgiyi doğrulamamakta ve kaydetmemektedir. Bu nedenle Aslı'nın planı bilgi toplama sürecine daha uygundur.")

t(tip="sıralama-süreç",kalip="bağlam",z="orta",
  k="Kerem, dolaşım sisteminin sağlığı hakkında bir afiş hazırlamak için yaptıklarını karışık sırayla yazdı:\n1. Bulduğu bilgileri kaynakları ve tarihleriyle defterine kaydetti.\n2. 'Hangi alışkanlıklar kalbimi korur?' sorusunu belirledi.\n3. Ders kitabını ve bir sağlık kurumunun sitesini kullanmaya karar verdi.\n4. Bulduğu bilgileri öğretmenine danışarak ve iki kaynağı karşılaştırarak doğruladı.\n5. Seçtiği kaynaklardan bilgileri buldu.\n\n**Kerem'in yaptıklarının bilgi toplama sürecine göre doğru sıralaması hangisidir?**",
  s=["2, 3, 5, 4, 1","2, 5, 3, 4, 1","3, 2, 5, 1, 4","2, 3, 5, 1, 4"],
  cel=[None,"Bilgi bulunmadan önce hangi aracın kullanılacağına karar verilmelidir.",
       "Araç belirlenmeden önce araştırma sorusu belirlenmelidir.","Bilgiler kaydedilmeden önce doğrulanmalıdır; doğrulanmamış bilgi kaydedilmez."],
  coz="Bilgi toplama sürecinde önce araştırma sorusu belirlenir (2), sonra kullanılacak araçlar seçilir (3). Seçilen araçlarla bilgi bulunur (5), bulunan bilgiler doğrulanır (4) ve son olarak kaynaklarıyla kaydedilir (1). Doğru sıralama 2, 3, 5, 4, 1'dir.")

t(tip="hata bulma",kalip="uzun şıklı",z="zor",
  k="Pelin'in 'Kalp dostu alışkanlıklar' raporunda şu bölüm yer alıyor:\n'Bilgileri toplamak için bir sağlık kurumunun sitesini ve ders kitabını kullandım. Sitede gençlere günde en az 60 dakika hareket önerildiğini okudum ve ders kitabıyla karşılaştırdım. Bir forumda da enerji içeceklerinin kalbi güçlendirdiğini okudum; bu bilgiyi de doğrudan raporuma ekledim. Tüm bilgilerin kaynaklarını raporun sonuna yazdım.'\n\n**Pelin'in bilgi toplama sürecinde yaptığı hata ve düzeltilmesi hangi seçenekte doğru verilmiştir?**",
  s=["Forumdaki bilgiyi doğrulamadan eklemiştir; bilgiyi güvenilir kaynaklarla karşılaştırmalı, doğrulanamazsa rapordan çıkarmalıdır.",
     "Ders kitabını kullanmıştır; ders kitabı yerine yalnız genel ağdaki forumlardan yararlanması gerekirdi.",
     "Kaynakları raporun sonuna yazmıştır; kaynakların hiç yazılmaması raporu daha anlaşılır kılardı.",
     "Hareket önerisini iki kaynakla karşılaştırmıştır; ilk bulduğu bilgiyle yetinmesi daha doğru olurdu."],
  cel=[None,"Ders kitabı güvenilir bir basılı kaynaktır; forumlar ise çoğunlukla kişisel görüşlerden oluşur.",
       "Kaynakları yazmak kaydetme basamağının gereğidir; bilgiye yeniden ulaşmayı ve doğrulamayı sağlar.",
       "Bilgiyi iki kaynakla karşılaştırmak doğru bir doğrulama yöntemidir."],
  coz="Pelin hareket önerisini iki güvenilir kaynakla doğrulamış ve kaynaklarını kaydetmiştir. Ancak forumdaki bilgiyi doğrulamadan rapora eklemiştir; üstelik bu bilgi yanlıştır, çünkü enerji içecekleri gençlere önerilmez. Doğrulanmamış bilgiler güvenilir kaynaklarla karşılaştırılmalı, doğrulanamazsa kullanılmamalıdır.")

t(tip='karar-tercih',kalip='bağlam',z='zor',
  k="Emre her gece 01.00'e kadar telefonla oyun oynuyor, sabah kahvaltı yapmadan okula gidiyor ve beden eğitimi dersinde çabuk yoruluyor. Emre'nin ailesi, onun dolaşım sisteminin sağlığı için bir plan hazırlamak istiyor ve önce bilgi toplayacak.\n\n**Ailenin izleyeceği en uygun yol hangisidir?**",
  s=['Uzmana danışıp ekran, uyku ve kahvaltı düzenini planlamak',
     "Emre'yi beden eğitimi dersinden uzak tutup beklemek",
     'Yorgunluğunu bir enerji içeceğiyle gidermeye çalışmak',
     'Oyun süresini artırıp gündüz uyumasını sağlamak'],
  cel=[None,
       'Yorgunluğun nedeni hareketsizlik ve uykusuzluktur; dersten uzak durmak sorunu çözmez.',
       'Enerji içeceği gençlere önerilmez; sosyal medyadaki bilgi de doğrulanmamıştır.',
       'Ekran süresini artırmak uykusuzluğu ve hareketsizliği artırır.'],
  coz="Emre'nin geç yatması, kahvaltıyı atlaması ve uzun süre ekran başında kalması yorgunluğunun olası nedenleridir. Aile önce güvenilir kaynaklardan (uzman görüşü, resmî kurumların önerileri) bilgi toplamalı, ardından ekran süresini sınırlayan, uyku saatini ve kahvaltıyı düzenleyen bir plan yapmalıdır. Böylece kararlar doğrulanmış bilgiye dayanır.")

t(tip='araç-soru eşleme',kalip='bağlam',z='kolay',kurgu='KG8',
  k='Sağlık kulübü öğrencileri dört araştırma sorusu yazıyor. Soruların üçü için uzmana ya da güvenilir bir kaynağa başvuracak, birini ise kendi sınıflarına anket uygulayarak yanıtlayacaklar.\n\n**Anketle yanıtlanması en uygun soru hangisidir?**',
  s=['Sınıfımızda kaç kişi okula kahvaltı yapmadan geliyor?',
     'Gençlere bir gecede kaç saat uyku öneriliyor?',
     'Fazla tuz tüketmek damarları nasıl etkiliyor?',
     'Kafein kalbin atışını neden hızlandırıyor?'],
  cel=[None,
       'Öneriyi uzmanlar belirler; sınıf arkadaşlarının tahminleri doğru süreyi vermez.',
       'Tuzun damarlara etkisi bilimsel araştırmalarla bilinir; ankette yalnız görüşler toplanır.',
       'Nedeni açıklamak uzmanlık ister; öğrencilere sorarak öğrenilemez.'],
  coz='Anket, insanların kendi alışkanlıklarını ve görüşlerini öğrenmek için kullanılır. Kaç kişinin kahvaltı yapmadan geldiğini en iyi sınıftaki öğrenciler bilir. Önerilen uyku süresi, tuzun ve kafeinin etkisi ise bilimsel bilgidir; bunlar resmî sağlık sitelerinden, kitaplardan ya da uzmandan öğrenilir.')

t(tip='veriden çıkarım',kalip='grafikli',z='kolay',kurgu='KG3',g='P74',
  islev='Öğrenci iki grubun nabız değişimini yalnız görselden alır.',
  k='Bir üniversitede yetişkin gönüllüler iki gruba ayrılıyor. Bir grup su, öteki grup aynı miktarda enerji içeceği içiyor. Herkes koltukta dinlenirken nabızları 90 dakika boyunca ölçülüyor.\n\n**Bu ölçümlerden hangi sonuç çıkarılabilir?**',
  s=['Enerji içeceği, kişi hareketsizken bile kalbi hızlandırmıştır.',
     'Enerji içeceğinin etkisi 30 dakika sonra tamamen bitmiştir.',
     'İki içecek de nabzı aynı ölçüde artırmıştır.',
     'Enerji içeceği içenlerin nabzı başlangıçta daha yüksektir.'],
  cel=[None,
       "30. dakikadan sonra nabız artmayı sürdürmüş, 60. dakikada 84'e çıkmıştır.",
       "Su içen grubun nabzı 72-73'te kalmış, öteki grubunki 84'e yükselmiştir.",
       "Başlangıçta iki grubun nabzı da 72'dir."],
  coz="Başlangıçta iki grubun nabzı da 72'dir ve herkes dinlenmektedir. Su içenlerin nabzı değişmezken enerji içeceği içenlerinki 60. dakikada 84'e çıkmıştır. Hareket olmadığına göre artış içecekten kaynaklanır; içindeki kafein kalbi hızlandırır. Enerji içecekleri bu yüzden gençlere önerilmez.")

t(tip='yeterli bilgi',kalip='bağlam',z='orta',kurgu='KG9',
  k="Melis'in on arkadaşı sekiz hafta boyunca her gün ip atlıyor. Program bitince Melis dinlenme nabızlarını ölçüyor ve ortalamayı 74 buluyor. 'İp atlamak dinlenme nabzını düşürdü.' sonucunu yazacakken öğretmeni bir bilginin eksik olduğunu söylüyor.\n\n**Melis'in bu sonuca varabilmesi için hangi bilgiye ihtiyacı vardır?**",
  s=['Arkadaşlarının programdan önceki dinlenme nabzı',
     'Arkadaşlarının ip atlarken ulaştığı en yüksek nabız',
     'Arkadaşlarının bir dakikada ip atlama sayısı',
     'Arkadaşlarının kullandığı iplerin uzunluğu'],
  cel=[None,
       'İp atlarken ölçülen nabız, dinlenme nabzının düşüp düşmediğini göstermez.',
       'Atlama sayısı etkinliğin yoğunluğunu gösterir; nabızdaki değişimi göstermez.',
       'İpin uzunluğu nabızla ilgili bir karşılaştırma yapmayı sağlamaz.'],
  coz="'Düşürdü' diyebilmek için önceki ve sonraki değerin karşılaştırılması gerekir. Melis yalnız sonraki değeri (74) biliyor. Programdan önceki ortalama örneğin 82 ise nabız düşmüştür, 74 ise değişmemiştir. Bu yüzden aynı kişilerin programdan önceki dinlenme nabzı gereklidir.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P34",sira=True,s=ONC2,dogru="II ve III",
  k="Rehber öğretmen, öğrencilerin 'Kalp sağlığı için beslenme' ödevinde kullanmayı düşündüğü dört kaynağı güvenilirlik ölçütlerine göre tabloda değerlendirdi. Öğrenciler tabloya bakarak üç yorum yaptı:\nI. L kaynağı yayım tarihi eski olsa da dayanak göstermediği için tek başına kullanılabilir.\nII. N kaynağının amacı ürün satmak olduğu için bilgileri tarafsız olmayabilir.\nIII. K ve M kaynakları, ölçütlerin tamamını karşıladığı için kullanılmaya en uygun kaynaklardır.\n\n**Hangi yorumlar tablodaki ölçütlere göre doğrudur?**",
  cel=["III de doğrudur; K ve M kaynaklarının kurumu ya da yazarı bellidir, günceldir, dayanak gösterir ve satış yapmaz.",
       "I yanlıştır; L kaynağının yazarı belli değildir, tarihi eskidir ve dayanak göstermez.",None,
       "I yanlıştır; L kaynağı hiçbir güvenilirlik ölçütünü karşılamamaktadır."],
  coz="L kaynağının yazarı belli değildir, 2014 tarihlidir ve dayanak göstermez; tek başına kullanılamaz (I yanlış). N kaynağı ürün satan bir firmaya aittir; bilgileri satış amacıyla yönlendirilmiş olabilir (II doğru). K ve M kaynaklarının kurumu ya da yazarı bellidir, günceldir, dayanak gösterir ve satış yapmaz (III doğru).")

O=[]
def o(**k): O.append(k)

o(tip='etiket karşılaştırma',z='kolay',kurgu='KG1',g='P75',
  islev='Öğrenci atıştırmalıkların tuz oranını ve paket kütlesini yalnız görselden alır.',
  k="Uzmanlar bir günde 5 gramdan az tuz tüketilmesini öneriyor. İdil, marketteki üç atıştırmalığın etiketini inceleyip tabloya geçiriyor ve 'Etikette 100 gramında en çok tuz olan krakerdir; o hâlde bana en çok tuz veren paket de odur.' diyor.",
  p=[('Her bir pakette kaç gram tuz bulunduğunu hesaplayınız.',
      'Kraker: 2 : 2 = 1 g. Cips: 1,5 + 0,75 = 2,25 g. Tuzlu fındık: 1,2 : 4 = 0,3 g.',
      3,
      'Her doğru hesap 1 puandır.'),
     ("İdil'in sonucunun doğru olup olmadığını bulduğunuz değerlerle gerekçelendiriniz.",
      'Doğru değildir. 100 gramda en çok tuz krakerdedir ama cips paketi daha büyük olduğu için bir pakette en çok tuzu cips verir (2,25 g).',
      3,
      "Yalnız 'yanlış' yazıp paket kütlesine değinmeyen cevap 1 puan alır."),
     ("Bir paket cips yiyen İdil'e, o günün kalan öğünleri için dolaşım sistemini koruyacak iki öneri yazınız.",
      'Örnek: Günün kalanında 2,75 gramdan az tuz almalı; yemeğe tuz eklememeli, turşu ve hazır çorba gibi tuzlu besinler yerine taze sebze, meyve ve yoğurt seçmelidir.',
      4,
      "Tek uygun öneri 2 puan alır; 'sağlıklı beslensin' gibi tuzla ilişkisi kurulmayan cevap puan almaz.")])

o(tip='doğrulama',z='orta',kurgu='KG15',g='P76',
  islev='Öğrenci üç kaynağın yayımlayanını, yılını ve verdiği bilgiyi yalnız görselden alır.',
  k="Selim, 'Gençler ne kadar hareket etmeli?' sorusunu üç kaynaktan araştırıyor. Bulduğu bilgilerin ikisi birbirini tutmuyor ve hangisini raporuna yazacağına karar vermesi gerekiyor.",
  p=[('Birbiriyle çelişen iki bilgiyi kaynak numaralarıyla yazınız.',
      '1. kaynak haftada üç günün yeterli olduğunu, 2. kaynak her gün en az 60 dakika hareket gerektiğini söyler.',
      2,
      'Yalnız kaynak numaralarını yazan cevap 1 puan alır.'),
     ("Selim'in raporunda kullanması gereken bilgiyi iki gerekçeyle belirleyiniz.",
      "2. kaynaktaki bilgiyi kullanmalıdır. Resmî bir sağlık kurumuna aittir, günceldir (2026) ve 3. kaynaktaki 'her gün düzenli hareket' bilgisiyle uyuşur.",
      4,
      '2. kaynağı tek gerekçeyle seçen cevap 3 puan, gerekçesiz seçen cevap 1 puan alır.'),
     ('Seçtiğiniz bilgiyi, kaynağı daha sonra bulunabilecek biçimde kaydediniz.',
      "Örnek: 'Gençler her gün en az 60 dakika hareket etmelidir. Kaynak: Sağlık Bakanlığı internet sitesi, 2026. Erişim tarihi: 14.03.2026.'",
      4,
      'Bilgi 1, kaynağın adı 2, tarih 1 puandır.')])

o(tip="örnek olay",z="orta",g="P37",
  k="Rehberlik servisi, 'Zeynep'in bir günü' adlı örnek olay için üç çizim hazırladı. Öğrenciler Zeynep'in alışkanlıklarını inceleyip ona öneriler sunacak.",
  p=[("Çizimlerde dolaşım sisteminin sağlığını olumsuz etkileyen üç alışkanlığı yazınız.",
      "Kahvaltı yapmaması; merdiven yerine asansör kullanması ve öğleden sonra saatlerce hareketsiz oturması; cips ve kola tüketmesi; gece geç saate kadar telefona bakarak uykusunu azaltması.",3,
      "İki alışkanlığı doğru yazan öğrenciye 2 puan verilir."),
     ("Her alışkanlığın yerine konabilecek doğru davranışı yazınız.",
      "Her sabah kahvaltı yapmak; merdiven kullanmak ve öğleden sonra en az 60 dakika hareket etmek; cips ve kola yerine meyve ve su tüketmek; telefonu yatmadan önce kapatıp 8-10 saat uyumak.",4,
      "Üç alışkanlıktan ikisine uygun davranış yazan öğrenciye 3 puan; birine yazan öğrenciye 1 puan verilir."),
     ("Zeynep, önerilerin doğru olduğundan emin olmak için hangi bilgi toplama araçlarını kullanabilir? İki araç yazınız.",
      "Sağlık Bakanlığının resmî internet sitesi, ders kitabı, okul hemşiresi ya da aile hekimiyle görüşme.",3,
      "Bir güvenilir araç yazan öğrenciye 2 puan verilir; sosyal medya paylaşımları güvenilir araç olarak kabul edilmez.")])

o(tip='gözlem yorumlama',z='orta',kurgu='KG12',g='P79',
  islev='Öğrenci iki sokağın hareket etmeyi kolaylaştıran ve zorlaştıran özelliklerini yalnız görselden alır.',
  k="Aynı ilçedeki iki sokakta yaşayan yedinci sınıf öğrencileri, 'Mahallem kalbimi koruyor mu?' projesi için sokaklarını karşılaştırıyor. Sonuçları belediyeye bir mektupla bildirecekler.",
  p=[('2. sokakta yaşayanların hareket etmesini kolaylaştıran iki ayrıntı yazınız.',
      'Geniş ve boş kaldırım, ayrı bisiklet yolu, açık oyun alanı, güvenli geçit (ikisi yeterli).',
      2,
      'Her doğru ayrıntı 1 puandır.'),
     ('1. sokaktaki koşulların orada yaşayan çocukların dolaşım sistemini uzun sürede nasıl etkileyebileceğini açıklayınız.',
      'Kaldırım kapalı ve oyun alanı kilitli olduğu için çocuklar evde kalır ve az hareket eder. Kalp kası yeterince çalışmadığı için güçlenemez; uzun süre oturmak bacaklardaki kan akışını da yavaşlatır.',
      4,
      "Yalnız 'hareketsiz kalırlar' yazıp kalbe ya da kan akışına etkisini belirtmeyen cevap 2 puan alır."),
     ('Belediyeye 1. sokak için, dolaşım sistemi sağlığına dayanan bir gerekçeyle bir değişiklik öneriniz.',
      'Örnek: Kaldırıma park etmek engellenmeli ve oyun alanı onarılıp açılmalı; böylece çocuklar her gün en az 60 dakika hareket ederek kalplerini güçlendirebilir.',
      4,
      'Uygulanabilir öneri 2, dolaşım sistemiyle ilgili gerekçe 2 puandır.')])

o(tip="veri yorumlama",z="zor",g="P39",
  k="Beden eğitimi dersinde Okan ve Kerim, 1. ile 3. dakikalar arasında basamak çıkıp indi. Öğretmen her dakika nabızlarını ölçüp grafiğe aktardı. Okan haftada dört gün yüzüyor, Kerim ise düzenli spor yapmıyor.",
  p=[("İki öğrencinin dinlenme nabızlarını ve etkinlik sırasında ulaştıkları en yüksek nabızları karşılaştırınız.",
      "Dinlenme nabzı Okan'da 70, Kerim'de 85 atım/dakikadır. En yüksek nabız Okan'da 130, Kerim'de 160 atım/dakikadır. Kerim'in nabzı her ikisinde de daha yüksektir.",3,
      "Dört değerden üçünü doğru okuyup karşılaştıran öğrenciye 2 puan verilir."),
     ("Etkinlik bittikten 3 dakika sonra (6. dakikada) iki öğrencinin nabzı dinlenme değerine ne kadar yaklaşmıştır? Hesaplayarak açıklayınız.",
      "Okan: 72 - 70 = 2 atım fark kalmıştır; neredeyse dinlenme değerine dönmüştür. Kerim: 110 - 85 = 25 atım fark kalmıştır; henüz dönmemiştir.",3,
      "Farkları hesaplamadan yalnız 'Okan'ınki daha hızlı düştü' yazan öğrenciye 1 puan verilir."),
     ("Okan'ın nabzının daha az yükselip daha çabuk normale dönmesini dolaşım sistemiyle ilişkilendirerek açıklayınız.",
      "Düzenli spor Okan'ın kalbini güçlendirmiştir. Güçlü kalp her atımda daha çok kan pompaladığı için kasların ihtiyacını daha az atımla karşılar ve etkinlikten sonra daha çabuk dinlenme değerine döner.",4,
      "'Spor yaptığı için' yazıp kalbin her atımda daha çok kan pompalaması ilişkisini kurmayan öğrenciye 2 puan verilir.")])

o(tip='görüşme tasarımı',z='zor',g='P40',
  k="İki öğrenci, 'Kalp dostu beslenme' posterleri için bir hastanedeki diyetisyenle görüşme yapacak. Görüşme öncesinde bir plan hazırlamaları gerekiyor.",
  p=[('Diyetisyene sorabilecekleri, posterin konusuna uygun üç soru yazınız.',
      "Örnek: 'Kalp ve damar sağlığı için günde ne kadar tuz tüketilmeli?', 'Gençler hangi atıştırmalıkları tercih etmeli?', 'Şekerli içeceklerin kalbe etkisi nedir?', 'Dengeli bir tabakta hangi besin grupları bulunmalı?'",
      4,
      'Konuya uygun iki soru yazan öğrenciye 3 puan; hastalık ve ilaç tedavisine yönelik sorulara puan verilmez.'),
     ('Görüşmede bilgileri kaydetmek için bir yöntem ve kayıt sırasında dikkat edilecek iki noktayı yazınız.',
      'Not alma ve ses kaydı kullanabilirler. Ses kaydından önce diyetisyenden izin almalı; notlara görüşülen kişinin adını, görevini ve görüşme tarihini yazmalıdırlar.',
      3,
      'Yöntem 1, her dikkat noktası (izin, ad-görev, tarih) 1 puandır.'),
     ('Diyetisyenden öğrendikleri bir bilgiyi postere koymadan önce nasıl doğrulayabileceklerini açıklayınız.',
      'Bilgiyi Sağlık Bakanlığının sitesi ya da ders kitabı gibi başka bir güvenilir kaynakla karşılaştırabilirler.',
      3,
      "'Arkadaşlarına sorarak' gibi güvenilir olmayan bir doğrulama yolu yazan öğrenciye puan verilmez.")])

o(tip="afiş tasarımı",z="zor",g="P41",
  k="Bir grup öğrenci, 'Dolaşım sisteminin sağlığı için yapılması gerekenler' konulu performans görevi için afiş taslağı hazırladı. Öğretmen, afişin hem konu hem de bilgi doğruluğu açısından yeniden düzenlenmesini istedi.",
  p=[("Taslaktaki üç sorunu bulunuz ve her birinin neden sorun olduğunu açıklayınız.",
      "1. Başlık ve Bölüm 1 hastalıklara odaklanmıştır; performans görevi sağlıklı yaşam alışkanlıklarıyla ilgilidir. 2. Bölüm 2'deki bilgi yanlıştır; enerji içecekleri gençlere önerilmez. 3. Bölüm 4'te kaynak 'internet' olarak yazılmıştır; hangi siteden alındığı belli değildir.",4,
      "Üç sorundan ikisini nedeniyle yazan öğrenciye 3 puan; nedensiz üç sorunu yazana 2 puan verilir."),
     ("Afiş için konuya uygun yeni bir başlık ve Bölüm 1 ile Bölüm 2 yerine konabilecek iki doğru bilgi yazınız.",
      "Örnek başlık: 'Kalbini Koru, Sağlıklı Yaşa!' Bölüm 1: 'Gençler her gece 8-10 saat uyumalıdır.' Bölüm 2: 'Tuzlu ve şekerli yiyecekleri azaltın, su için.'",3,
      "Başlığı uygun yazıp bilgilerden yalnız birini doğru yazan öğrenciye 2 puan verilir."),
     ("Bölüm 4'ün nasıl yazılması gerektiğini bir örnekle gösteriniz.",
      "Örnek: 'Kaynaklar: Sağlık Bakanlığı internet sitesi (erişim: 10.03.2026); Fen bilimleri ders kitabı; okul hemşiresiyle görüşme (12.03.2026).'",3,
      "Kaynak adını yazıp tarih belirtmeyen öğrenciye 2 puan verilir.")])

o(tip='araç belirleme',z='kolay',g='P42',
  k="Okul kütüphanesinin 'Bilgi köşesi' çiziminde dört bilgi kaynağı işaretlenmiştir. Öğrenciler 'Dolaşım sistemimi nasıl sağlıklı tutarım?' sorusunu araştıracak.",
  p=[('İşaretli kaynaklardan araştırmada kullanılabilecek üç tanesini yazınız ve her birinin türünü belirtiniz.',
      'Yıldız: bilgisayardaki sağlık sitesi (genel ağ adresi). Üçgen: dergi ve kitaplar (basılı kaynak). Daire: okul hemşiresi (alan uzmanıyla görüşme).',
      3,
      'Üç kaynağı türlerini belirtmeden yazan öğrenciye 2 puan verilir.'),
     ('Kare ile gösterilen kaynağın araştırmada neden kullanılmaması gerektiğini açıklayınız.',
      'Televizyondaki reklamın amacı ürünü satmaktır; bilgileri tarafsız değildir ve bilimsel bir dayanağa sahip değildir.',
      3,
      "Yalnız 'güvenilir değil' yazıp nedenini açıklamayan öğrenciye 1 puan verilir."),
     ('Seçtiğiniz üç kaynaktan hangisine ilk olarak başvuracağınızı gerekçesiyle yazınız.',
      'Örnek: Okul hemşiresini; çünkü konuda uzmandır ve sorulara yaşıma uygun, doğrudan yanıt verebilir. (Güvenilir sağlık sitesi ya da basılı kaynak da gerekçesiyle kabul edilir.)',
      4,
      'Güvenilir bir kaynak seçip gerekçe yazmayan öğrenciye 2 puan verilir.')])

o(tip='kaydetme',z='orta',g='P77',
  k='Hande, dolaşım sisteminin sağlığıyla ilgili bilgi toplarken bir araştırma günlüğü tuttu. Öğretmen günlüğü inceleyip bazı kayıtların düzeltilmesini istedi.',
  p=[('Günlükte doğru biçimde tutulmuş iki kaydı belirleyiniz ve neden doğru olduklarını yazınız.',
      '3 Mart ve 5 Mart kayıtları. İki kayıtta da bilginin kaynağı belirtilmiş ve bilgi ikinci bir kaynakla karşılaştırılmıştır.',
      3,
      'Kayıtları doğru belirleyip gerekçe yazmayan öğrenciye 2 puan verilir.'),
     ('4 Mart kaydındaki sorunları açıklayınız.',
      "Kaynak yalnız 'bir video' olarak yazılmıştır; hangi videonun kim tarafından hazırlandığı belli değildir. Bilgi doğrulanmamıştır; üstelik tuzu tamamen kesmek değil, azaltmak önerilir.",
      4,
      'Kaynak sorununu ya da doğrulanmama sorununu açıklayan öğrenciye 2 puan verilir.'),
     ("6 Mart kaydının tamamlanması için Hande'nin yapması gereken iki işi yazınız.",
      'Bilginin kaynağını bulup yazmalı ve bilgiyi güvenilir bir kaynakla (örneğin ders kitabı ya da okul hemşiresi) karşılaştırarak doğrulamalıdır.',
      3,
      'Yalnız kaynağı eklemeyi yazıp doğrulamayı belirtmeyen öğrenciye 2 puan verilir.')])

o(tip="plan tasarımı",z="orta",g="P44",
  k="Can'ın bir cumartesi gününü gösteren zaman şeridi, 'Hafta sonumu planlıyorum' etkinliğinde kullanılacak. Can'ın günü 09.00'da başlıyor ve 24.00'te bitiyor.",
  p=[("Can'ın gününde ekran karşısında geçirdiği toplam süreyi hesaplayınız ve bu sürenin dolaşım sistemi açısından neden sorun olduğunu açıklayınız.",
      "Bilgisayar oyunu 4 saat, telefonda video 4 saat ve dizi izleme yaklaşık 3 saat olmak üzere yaklaşık 11 saat ekran karşısında kalmıştır. Bu süre boyunca hareketsiz kaldığı için kalbi ve damarları yeterince çalışmamıştır; ayrıca gece 24.00'te yattığı için uykusu da kısalmaktadır.",4,
      "Toplam süreyi bulup sorunu açıklamayan öğrenciye 2 puan; dizi süresini hesaba katmadan 8 saat bulup sorunu açıklayana 3 puan verilir."),
     ("Can'ın cumartesi gününü dolaşım sisteminin sağlığını destekleyecek biçimde yeniden planlayınız. Planınızda hareket, sosyal etkinlik, ekran süresi ve uyku saati yer almalıdır.",
      "Örnek: 09.00 kalkış ve kahvaltı; 10.00-12.00 arkadaşlarla parkta futbol; 12.30 öğle yemeği; 13.30-15.30 ödev ve kitap; 16.00-17.00 ailece yürüyüş; 17.00-19.00 en çok 2 saat oyun ya da video; 19.30 akşam yemeği; 22.00 uyku.",4,
      "Dört öğeden üçünü uygun yerleştiren öğrenciye 3 puan; ekran süresini 2 saatin üzerinde planlayan öğrenciye en çok 2 puan verilir."),
     ("Planınızdaki uyku saatinin seçilme nedenini açıklayınız.",
      "22.00'de yatıp 08.00 civarında kalkmak, gençler için önerilen 8-10 saatlik uykuyu sağlar.",2,
      "Uyku saatini yazıp önerilen süreyle ilişkilendirmeyen öğrenciye 1 puan verilir.")])

o(tip='veri yorumlama',z='kolay',g='P45',
  k="Bir sınıfta bir ay süren 'Hareketli yaşam' etkinliği düzenlendi. Etkinlikten önce ve sonra öğrencilerin günlük ortalama ekran, hareket ve uyku süreleri ölçüldü.",
  p=[('Etkinlikten sonra hangi sürelerin arttığını, hangisinin azaldığını yazınız.',
      'Hareket süresi (0,5 saatten 1,2 saate) ve uyku süresi (7 saatten 8,5 saate) artmış; ekran süresi (4,5 saatten 2,5 saate) azalmıştır.',
      3,
      'Değişimlerin yönünü doğru yazıp değerleri belirtmeyen öğrenciye 2 puan verilir.'),
     ('Etkinlikten sonra sınıf ortalamasının hangi önerileri karşıladığını, hangisini karşılamadığını grafikteki değerlerle belirtiniz. (Öneriler: en az 1 saat hareket, 8-10 saat uyku, en çok 2 saat eğlence amaçlı ekran)',
      'Hareket (1,2 saat) ve uyku (8,5 saat) önerileri karşılanmıştır. Ekran süresi 2,5 saattir; azalmış olsa da hâlâ önerinin üzerindedir.',
      4,
      'İki öneriyi doğru belirleyip ekran süresinin hâlâ öneri üzerinde olduğunu belirtmeyen öğrenciye 3 puan verilir.'),
     ('Ekran süresinin azalması ile hareket ve uyku sürelerinin artması arasındaki olası ilişkiyi açıklayınız.',
      'Ekranda geçirilen süre azaldığında öğrencilere harekete ve uykuya ayıracak daha çok zaman kalmıştır.',
      3,
      'İlişkiyi yalnız hareket ya da yalnız uyku için kuran öğrenciye 2 puan verilir.')])

o(tip="araştırma tasarımı",z="zor",
  k="Okul meclisi, kantinde satılan ürünlerin öğrencilerin dolaşım sisteminin sağlığına uygun olup olmadığını araştırıp okul yönetimine bir öneri sunacak.",
  p=[("Meclisin bu araştırmada kullanabileceği iki bilgi toplama aracını ve her birinden hangi bilgiyi elde edeceğini yazınız.",
      "Örnek: Kantindeki ürünlerin etiketlerini incelemek (tuz, şeker ve yağ miktarları); okul hemşiresi ya da bir diyetisyenle görüşmek (gençler için uygun atıştırmalıklar); öğrencilere anket uygulamak (en çok tercih edilen ürünler).",4,
      "Bir aracı elde edilecek bilgiyle birlikte yazan öğrenciye 2 puan verilir."),
     ("Toplanan bilgilerin doğruluğundan emin olmak için meclisin yapması gerekenleri yazınız.",
      "Etiketlerden elde edilen değerleri resmî sağlık kurumlarının önerileriyle karşılaştırmak; uzmandan alınan bilgiyi ders kitabı ya da resmî sitelerle doğrulamak.",3,
      "Yalnız 'kontrol ederler' yazıp nasıl doğrulanacağını belirtmeyen öğrenciye 1 puan verilir."),
     ("Meclis bulgularını okul yönetimine sunarken nasıl kaydetmelidir? İki özellik yazınız.",
      "Bulguları ürünlere göre bir tabloda düzenlemek; her bilginin kaynağını ve tarihini yazmak; önerileri gerekçeleriyle belirtmek.",3,
      "Bir uygun kaydetme özelliği yazan öğrenciye 2 puan verilir.")])

o(tip="örnek olay",z="orta",
  k="Tuğba'nın amcası evde sigara içiyor. Tuğba, Yeşilay'ın okuldaki semineri sonrasında bu durumun ailesinin sağlığını nasıl etkilediğini merak etti ve araştırma yapmaya karar verdi.",
  p=[("Tuğba'nın merakını bir araştırma sorusuna dönüştürünüz.",
      "Örnek: 'Evde sigara dumanını solumak, aile bireylerinin dolaşım sistemini nasıl etkiler?'",3,
      "Soru konuyla ilgili ama araştırılabilir değilse ('Sigara kötü mü?' gibi) 1 puan verilir."),
     ("Tuğba'nın bu soruyu araştırırken kullanabileceği iki güvenilir bilgi toplama aracını yazınız.",
      "Yeşilay'ın resmî internet sitesi, Sağlık Bakanlığının yayınları, okul hemşiresi ya da aile hekimiyle görüşme, ders kitabı.",3,
      "Bir güvenilir araç yazan öğrenciye 2 puan verilir."),
     ("Tuğba bulduğu bilgileri ailesiyle paylaşmak istiyor. Bilgileri nasıl kaydedip sunabileceğine bir örnek veriniz ve sunumda yer alması gereken bir öneriyi yazınız.",
      "Örnek: Bilgileri kaynaklarıyla birlikte bir bilgi kartına ya da kısa bir sunuya kaydedebilir. Öneri: 'Evin içinde sigara içilmemeli; tütün dumanındaki zararlı maddeler kana geçerek kalbe ve damarlara zarar verir.'",4,
      "Kaydetme yöntemini kaynak belirtmeden yazan öğrenciye 1 puan; öneriyi gerekçesiz yazan öğrenciye 1 puan eksik verilir.")])

o(tip="görüş değerlendirme",z="orta",
  k="Sınıfta 'Hafta sonu bol uyursam hafta içi az uyumam sorun olmaz.' görüşü tartışılıyor.\nAhmet: 'Katılıyorum; hafta sonu 12 saat uyuyorum, açığı kapatıyorum.'\nBerra: 'Katılmıyorum; uzmanlar her gece düzenli olarak 8-10 saat uyunmasını öneriyor.'\nCenk: 'Bilmiyorum; ama bir videoda bir ünlü 4 saat uyuduğunu söyledi.'",
  p=[("Hangi öğrencinin görüşü bilimsel bilgiye dayanmaktadır? Açıklayınız.",
      "Berra'nın görüşü; çünkü uzmanların önerisine, yani güvenilir bir bilgiye dayanmaktadır.",3,
      "Berra'yı seçip gerekçe yazmayan öğrenciye 1 puan verilir."),
     ("Cenk'in kullandığı bilgi kaynağının neden yeterli olmadığını açıklayınız.",
      "Bir ünlünün kendi uyku düzeni uzmanlık bilgisi değildir ve tek bir kişinin deneyimidir; herkes için genellenemez ve doğrulanmamıştır.",3,
      "Yalnız 'video güvenilmez' yazan öğrenciye 1 puan verilir."),
     ("Ahmet'in görüşünün doğru olup olmadığını öğrenmek için sınıfın izleyebileceği bilgi toplama sürecini basamaklarıyla yazınız.",
      "Araştırma sorusu belirlenir ('Düzensiz uyku dolaşım sistemini nasıl etkiler?'); araçlar seçilir (resmî sağlık siteleri, uzman görüşü); bilgiler bulunur; birden fazla kaynakla doğrulanır; kaynaklarıyla kaydedilir.",4,
      "Beş basamaktan üçünü doğru sırayla yazan öğrenciye 2 puan; doğrulama basamağını atlayan öğrenciye en çok 2 puan verilir.")])

o(tip='araç belirleme',z='kolay',
  k="Fen bilimleri öğretmeni, her gruba dolaşım sisteminin sağlığıyla ilgili bir poster konusu verdi: 1. grup 'Uyku ve kalp', 2. grup 'Hareket ve kalp', 3. grup 'Teknoloji bağımlılığı ve hareketsizlik'.",
  p=[('1. grubun kullanabileceği bir basılı kaynak ve bir güvenilir genel ağ adresi örneği yazınız.',
      'Basılı kaynak: Fen bilimleri ders kitabı ya da bir sağlık dergisi. Genel ağ adresi: Sağlık Bakanlığının resmî internet sitesi.',
      3,
      'İki örnekten yalnız birini doğru yazan öğrenciye 2 puan verilir.'),
     ('2. grubun görüşebileceği bir alan uzmanını ve bu kişiye sorulabilecek bir soruyu yazınız.',
      "Beden eğitimi öğretmeni, spor hekimi ya da okul hemşiresi. Örnek soru: 'Düzenli hareket kalbimizi nasıl güçlendirir?'",
      3,
      'Uzmanı doğru seçip soru yazmayan öğrenciye 2 puan verilir.'),
     ('3. grubun kendi sınıfından veri toplamak için kullanabileceği aracı ve toplaması gereken bilgileri yazınız.',
      'Anket ya da bir haftalık süre kayıt çizelgesi kullanabilirler. Öğrencilerin günlük ekran süresi ile hareket süresini birlikte toplamalıdırlar.',
      4,
      'Aracı yazıp yalnız ekran süresini toplamayı öneren öğrenciye 2 puan verilir.')])
