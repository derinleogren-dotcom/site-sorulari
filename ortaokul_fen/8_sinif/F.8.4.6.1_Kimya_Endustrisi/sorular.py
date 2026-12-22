KOD="F.8.4.6.1"
AD="Geçmişten günümüze Türkiye'deki kimya endüstrisinin gelişimini araştırır."
from ciz import *
import textwrap
import numpy as np
import matplotlib.patches as mp

# ---------------------------------------------------------------- bu kazanıma özgü çizim yardımcıları
RENK=["#c62828","#1565c0","#2e7d32","#6a1b9a"]; ISR=["o","s","^","D"]
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",**k):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3,**k)
def _v(x): return f"{x:g}".replace(".",",")
def _eksen(ax,xl,yl,xt,yt):
    ax.set_xticks(xt); ax.set_yticks(yt); ax.set_xlim(min(xt),max(xt)); ax.set_ylim(min(yt),max(yt))
    ax.set_xticklabels([_v(t) for t in xt],fontsize=9); ax.set_yticklabels([_v(t) for t in yt],fontsize=9)
    ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.35); ax.spines[["top","right"]].set_visible(False)
def _seri(ax,ser,nokta=False):
    for i,s in enumerate(ser):
        xs,ys=s[0],s[1]; et=s[2] if len(s)>2 else None
        if nokta: ax.plot(xs,ys,ISR[i],color=RENK[i],ms=6,label=et,ls="none")
        else: ax.plot(xs,ys,"-",color=RENK[i],lw=2.2,label=et,marker=ISR[i],ms=3.5)
    if any(len(s)>2 for s in ser): ax.legend(fontsize=9,loc="best")
def gr(ser,xt,yt,xl="Zaman (dk)",yl="Sıcaklık (°C)",bolge=None,gen=(5.4,3.2),nokta=False,baslik="",ek=None):
    """Isınma/soğuma grafiği. ser: [(xs,ys[,etiket])]; bolge: [(x,y,yazı)]"""
    def f(ax):
        _seri(ax,ser,nokta); _eksen(ax,xl,yl,xt,yt)
        if 0>min(yt): ax.axhline(0,c="#555",lw=.8)
        for x,y,t in (bolge or []): ax.text(x,y,t,ha="center",va="bottom",fontsize=10,weight="bold",color="#333",
                                            bbox=dict(fc="white",ec="none",pad=.5,alpha=.8))
        if baslik: ax.set_title(baslik,fontsize=10)
        if ek: ek(ax)
    return (f,gen)
def kartgr(kartlar,xt,yt,xl="Zaman (dk)",yl="Sıcaklık (°C)",gen=None,ust=None):
    """Yan yana küçük grafik kartları: [(başlık, [(xs,ys)])]"""
    n=len(kartlar)
    def f(ax):
        ax.axis("off")
        for i,(bas,ser) in enumerate(kartlar):
            a=ax.inset_axes([i/n+.085,.2,1/n-.115,.62])
            for xs,ys in ser: a.plot(xs,ys,"-",color=RENK[i%4],lw=2.2)
            _eksen(a,xl,yl if i==0 else "",xt,yt)
            a.set_title(bas,fontsize=10,weight="bold")
        if ust: ax.text(.5,.99,ust,ha="center",va="top",fontsize=9,style="italic",transform=ax.transAxes)
    return (f,gen or (2.35*n+.4,2.9))
def kartlar(metin,et=None,sutun=2,w=30,gen=None,fs=9,fc="#fffde7",ec="#f9a825"):
    n=len(metin); sat=(n+sutun-1)//sutun
    def f(ax):
        ax.set_xlim(0,sutun); ax.set_ylim(0,sat); ax.axis("off")
        for i,t in enumerate(metin):
            r,c=divmod(i,sutun); x=c+.5; y=sat-r-.5
            etk=(et[i]+"  ") if et else ""
            _kutu(ax,x,y,etk+textwrap.fill(t,w),fc=fc,ec=ec,fs=fs)
    return (f,gen or (3.0*sutun,1.05*sat+.2))
def _beher(ax,x,y,w=1.0,h=1.2,c="#90a4ae"):
    ax.plot([x,x,x+w,x+w],[y+h,y,y,y+h],c=c,lw=1.6,zorder=4)
def _tanecik(ax,x,y,tur,w=1.0,h=1.2,r=.055,tohum=1):
    rng=np.random.RandomState(tohum); P=[]
    if tur in("kati","kati_sivi"):
        nx=7 if tur=="kati" else 4; ny=5 if tur=="kati" else 4
        for i in range(nx):
            for j in range(ny): P.append((x+.12+i*2.05*r,y+.08+r+j*2.05*r,"#1e88e5"))
    if tur in("sivi","kati_sivi","sivi_gaz"):
        n=26 if tur=="sivi" else (14 if tur=="kati_sivi" else 20); x0=x+(.12+4*2.05*r if tur=="kati_sivi" else .08)
        tries=0
        while sum(1 for p in P if p[2]=="#43a047")<n and tries<4000:
            tries+=1; px=rng.uniform(x0+r,x+w-.08-r); py=rng.uniform(y+.06+r,y+.62)
            if all((px-a)**2+(py-b)**2>(2.05*r)**2 for a,b,_ in P): P.append((px,py,"#43a047"))
    if tur in("gaz","sivi_gaz"):
        n=9 if tur=="gaz" else 5; lo=y+.12 if tur=="gaz" else y+.78; tries=0
        while sum(1 for p in P if p[2]=="#fb8c00")<n and tries<4000:
            tries+=1; px=rng.uniform(x+.1,x+w-.1); py=rng.uniform(lo,y+h-.1)
            if all((px-a)**2+(py-b)**2>(5*r)**2 for a,b,_ in P): P.append((px,py,"#fb8c00"))
    for a,b,c in P: ax.add_patch(mp.Circle((a,b),r,fc=c,ec="#333",lw=.6,zorder=3))
    _beher(ax,x,y,w,h)
def tanecikler(liste,et,gen=None,ust=None):
    def f(ax):
        n=len(liste); ax.set_xlim(-.15,1.35*n); ax.set_ylim(-.45,1.45 if ust else 1.3); ax.set_aspect("equal"); ax.axis("off")
        for i,(tur,e) in enumerate(zip(liste,et)):
            _tanecik(ax,i*1.35,0,tur,tohum=i+3); ax.text(i*1.35+.5,-.22,e,ha="center",va="center",fontsize=11,weight="bold")
        if ust: ax.text(1.35*n/2-.2,1.38,ust,ha="center",fontsize=9,style="italic")
    return (f,gen or (1.25*len(liste)+.3,2.0))
def _termometre(ax,x,deger,lo,hi,adim,et=None,yaz_adim=None,h=3.0,y0=0):
    k=h/(hi-lo); yv=lambda v:y0+(v-lo)*k
    ax.add_patch(mp.FancyBboxPatch((x-.09,y0-.05),.18,h+.25,boxstyle="round,pad=.02,rounding_size=.09",fc="white",ec="#555",lw=1.1,zorder=2))
    ax.add_patch(mp.Circle((x,y0-.22),.17,fc="#e53935",ec="#555",lw=1.1,zorder=3))
    ax.add_patch(mp.Rectangle((x-.045,y0-.1),.09,yv(deger)-y0+.1,fc="#e53935",ec="none",zorder=3))
    v=lo
    while v<=hi+1e-9:
        L=.12 if (yaz_adim and abs((v-lo)%yaz_adim)<1e-9) else .07
        ax.plot([x+.09,x+.09+L],[yv(v)]*2,c="#333",lw=.8,zorder=4)
        if yaz_adim and abs((v-lo)%yaz_adim)<1e-9: ax.text(x+.25,yv(v),_v(v),fontsize=9,va="center",zorder=4)
        v+=adim
    if et: ax.text(x,y0-.6,et,ha="center",va="top",fontsize=10,weight="bold")
def termometreler(liste,lo,hi,adim,yaz_adim,gen=None,alt=None):
    """liste: [(değer, etiket)]"""
    def f(ax):
        n=len(liste); ax.set_xlim(-.4,1.1*n); ax.set_ylim(-1.2 if not alt else -1.9,3.4); ax.set_aspect("equal"); ax.axis("off")
        for i,(d,e) in enumerate(liste): _termometre(ax,i*1.1+.1,d,lo,hi,adim,e,yaz_adim)
        if alt:
            for i,a in enumerate(alt): ax.text(i*1.1+.1,-1.25,a,ha="center",va="top",fontsize=9)
    return (f,gen or (1.0*len(liste)+.5,3.4))
def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.2,13.6); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.5,5.4,9.3]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=17,fs=9); k+=1
                hed=[(X[lv+1]-1.45,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(12.3,y+.42),(12.3,y-.42)]
                for n,((tx,ty),e) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.45,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if e=="D" else -.2),e,ha="center",va="center",fontsize=9,weight="bold",
                            color="#2e7d32" if e=="D" else "#c62828")
                    if lv==2: ax.text(tx+.5,ty,str(2*j+n+1),ha="center",va="center",fontsize=9.5,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(12.8,7.65,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6.6,4.8))

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)

def tablo(baslik,satir,gen=(5.4,2.2),renk=None):
    """Sütun genişliği içeriğe göre; başlıkta \\n ile alt satır."""
    def f(ax):
        ax.axis("off"); n=len(baslik)
        L=[max(len(p) for r in [baslik]+satir for p in str(r[j]).split("\n")) for j in range(n)]
        w=[l+2.5 for l in L]; s=sum(w); w=[x/s for x in w]
        t=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center",colWidths=w)
        t.auto_set_font_size(False); t.set_fontsize(9); t.scale(1,1.6)
        nl=max(str(b).count("\n")+1 for b in baslik)
        for (i,j),c in t.get_celld().items():
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold"); c.set_height(c.get_height()*(1+.75*(nl-1)))
    return (f,gen)
# ---- bu kazanıma özgü şemalar
def zaman(olay,gen=(6.6,3.0),w=15,fs=9):
    n=len(olay)
    def f(ax):
        ax.set_xlim(-.6,n-.4); ax.set_ylim(-1.8,1.8); ax.axis("off")
        ax.annotate("",(n-.45,0),(-.55,0),arrowprops=dict(arrowstyle="-|>",lw=2.4,color="#455a64"))
        for i,(y,t) in enumerate(olay):
            up=(i%2==0); yy=1.08 if up else -1.08
            ax.plot([i,i],[0,yy*.82],c="#888",lw=1,zorder=1)
            ax.plot(i,0,"o",ms=9,mfc="#ffca28",mec="#555",zorder=4)
            ax.text(i,-.3 if up else .3,y,ha="center",va="center",fontsize=10,weight="bold")
            _kutu(ax,i,yy,t,w=w,fs=fs)
    return (f,gen)
def cbk(ad,de,yl,xl="",renk="#64b5f6",ylim=None,gen=(4.8,3.0),fs=9.5):
    def f(ax):
        ax.bar(ad,de,color=renk,ec="#333",width=.55)
        top=ylim[1] if ylim else max(de)*1.25
        for i,v in enumerate(de): ax.text(i,v+top*.02,_v(v),ha="center",fontsize=10)
        ax.set_ylim(*(ylim or (0,top))); ax.set_ylabel(yl,fontsize=9.5); ax.set_xlabel(xl,fontsize=9.5)
        ax.tick_params(axis="x",labelsize=fs); ax.tick_params(axis="y",labelsize=9)
        ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",alpha=.3)
    return (f,gen)
def cift(kat,ser,yl,xl="",gen=(5.2,3.1),leg="upper left",renk=("#ef9a9a","#90caf9","#a5d6a7")):
    def f(ax):
        n=len(ser); w=.8/n; x=np.arange(len(kat)); top=max(max(d) for _,d in ser)*1.35
        for i,(et,de) in enumerate(ser):
            xs=x+(i-(n-1)/2)*w; ax.bar(xs,de,w,label=et,color=renk[i],ec="#333")
            for xi,v in zip(xs,de): ax.text(xi,v+top*.015,_v(v),ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.set_xlabel(xl,fontsize=9.5)
        ax.set_ylim(0,top); ax.legend(fontsize=9,frameon=False,loc=leg)
        ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",alpha=.3); ax.tick_params(axis="y",labelsize=9)
    return (f,gen)
def pasta(ad,de,gen=(5.4,2.9),renk=("#64b5f6","#ffb74d","#81c784","#e57373","#ba68c8")):
    def f(ax):
        w,_,_=ax.pie(de,colors=renk[:len(de)],autopct=lambda p:f"%{p:.0f}",startangle=90,counterclock=False,
                     wedgeprops=dict(ec="white",lw=1.5),pctdistance=.7,textprops=dict(fontsize=9.5))
        ax.set_xlim(-1.1,3.6); ax.set_ylim(-1.1,1.1); ax.legend(w,ad,loc="center right",fontsize=9.5,frameon=False); ax.set_aspect("equal")
    return (f,gen)
def akis(adim,et=None,alt=None,gen=None,w=12,fs=9,fc="#e3f2fd",ec="#1565c0"):
    n=len(adim)
    def f(ax):
        ax.set_xlim(-.2,n*3-.8); ax.set_ylim(-1.5 if alt else -1.0,1.25 if et else 1.0); ax.axis("off")
        for i,a in enumerate(adim):
            x=i*3+1.1; _kutu(ax,x,0,a,w=w,fs=fs,fc=fc,ec=ec)
            if et: ax.text(x,1.0,et[i],ha="center",va="center",fontsize=10.5,weight="bold")
            if alt: ax.text(x,-1.15,alt[i],ha="center",va="center",fontsize=9,color="#b71c1c",weight="bold")
            if i<n-1: ax.annotate("",(x+1.95,0),(x+1.25,0),arrowprops=dict(arrowstyle="-|>",lw=1.8,color="#555"))
    return (f,gen or (1.55*n+.2,1.9 if alt else 1.6))
def ikieksen(x,y1,y2,l1,l2,xl,gen=(5.4,3.1)):
    def f(ax):
        ax.bar(x,y1,color="#90caf9",ec="#333",width=.55,label=l1)
        for xi,v in zip(x,y1): ax.text(xi,v+max(y1)*.02,_v(v),ha="center",fontsize=9)
        ax.set_ylim(0,max(y1)*1.3); ax.set_ylabel(l1,fontsize=9.5,color="#1565c0"); ax.set_xlabel(xl,fontsize=9.5)
        ax.tick_params(labelsize=9); ax.spines[["top"]].set_visible(False)
        a2=ax.twinx(); a2.plot(x,y2,"-o",color="#c62828",lw=2.2,label=l2); a2.set_ylim(0,max(y2)*1.75)
        for xi,v in zip(x,y2): a2.text(xi,v+max(y2)*.07,_v(v),ha="center",fontsize=9,color="#c62828",weight="bold")
        a2.set_ylabel(l2,fontsize=9.5,color="#c62828"); a2.tick_params(labelsize=9); a2.spines[["top"]].set_visible(False)
        h1,e1=ax.get_legend_handles_labels(); h2,e2=a2.get_legend_handles_labels(); ax.legend(h1+h2,e1+e2,fontsize=9,frameon=False,loc="upper left")
    return (f,gen)
def kumbara():
    def f(ax):
        ax.set_xlim(0,12); ax.set_ylim(0,6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Ellipse((6,3),4.6,3.4,fc="#f8bbd0",ec="#ad1457",lw=2))
        ax.add_patch(mp.Rectangle((5.4,4.55),1.2,.22,fc="#555"))
        for xx in (4.7,7.3): ax.add_patch(mp.Rectangle((xx-.25,.85),.5,.6,fc="#f8bbd0",ec="#ad1457",lw=1.5))
        ax.text(6,3,"Ülkenin\nkumbarası",ha="center",va="center",fontsize=10,weight="bold")
        ax.annotate("",(5.8,4.9),(2.2,5.6),arrowprops=dict(arrowstyle="-|>",lw=2,color="#2e7d32",connectionstyle="arc3,rad=-.2"))
        _kutu(ax,1.8,4.6,"Yurt dışına satılan ürünler: para girer",w=16,fc="#e8f5e9",ec="#2e7d32")
        ax.annotate("",(10.2,1.4),(8.1,2.2),arrowprops=dict(arrowstyle="-|>",lw=2,color="#c62828"))
        _kutu(ax,10.2,.75,"Yurt dışından alınan ürünler: para çıkar",w=16,fc="#ffebee",ec="#c62828")
    return (f,(5.4,2.8))

# ================================================================ TEST
# 1
CIZ["P01"]=cbk(["2005","2010","2015","2020"],[6,10,15,22],"İhracat (milyar dolar)",xl="Yıl",gen=(4.6,2.9))
q("veri_grafik","grafikli","kolay",
"Ayşe, \"Kimya Sanayimiz\" sunumu için ülkemizin kimya ürünleri ihracatının yıllara göre değişimini temsilî değerlerle sütun grafiğine dönüştürüyor.\n\n**Sütun grafiğindeki verilerle desteklenen yargı hangisidir?**",
["Kimya ürünleri ihracatı 2005'ten 2020'ye kadar her dönemde artmıştır.",
 "Kimya ürünleri ithalatı aynı yıllarda sürekli azalmıştır.",
 "İhracattaki en büyük artış 2005-2010 arasında olmuştur.",
 "2020'deki ihracat, 2005'tekinin iki katından azdır."],
[None,"Grafikte yalnız ihracat vardır; ithalat hakkında bir yargıya varılamaz.",
 "2005-2010 arasındaki artış 4, 2015-2020 arasındaki artış 7 milyar dolardır; en büyük artış son dönemdedir.",
 "22 milyar dolar, 6 milyar doların üç katından da fazladır."],
"Sütunlar 6, 10, 15 ve 22 milyar dolar olarak sürekli yükselmektedir; ihracat her dönemde artmıştır. Artış miktarları sırasıyla 4, 5 ve 7 milyar dolardır, yani en büyük artış 2015-2020 arasındadır. Grafik yalnız ihracatı gösterdiği için ithalat hakkında yorum yapmak veriyle desteklenmez.","P01")
# 2
GEM["P02"]=("""One panel, warm sepia-toned scene that looks like an old photograph from the late 1920s, flat countryside in Thrace. In the foreground several horse-drawn wooden carts, heavily loaded with freshly harvested sugar beets (large whitish-beige roots, some green leaves), move along a dirt road towards the viewer's right. On both sides of the road are wide sugar beet fields where farmers in 1920s rural clothing are pulling beets from the soil and piling them up. In the background, directly next to the fields and only a short distance away, stands a large brick factory building with two tall chimneys releasing light smoke, and a small railway track with a few freight wagons beside it. No text, no signs, no numbers.""",[])
q("neden_sonuc","görselli","kolay",
"Ülkemizin ilk şeker fabrikalarından biri 1926'da Kırklareli'nin Alpullu ilçesinde üretime başladı. Bir proje grubu, o yılları canlandıran bir fotoğrafı inceliyor.\n\n**Fotoğraftaki düzene bakıldığında fabrikanın bu bölgeye kurulmasının en önemli nedeni hangisidir?**",
["Ham madde olan şeker pancarının fabrikaya kısa sürede ve az masrafla taşınabilmesi",
 "Fabrika bacasından çıkan dumanın tarlalardaki pancarın büyümesini hızlandırması",
 "Şekerin pancardan değil, bölgedeki topraktan doğrudan elde edilmesi",
 "Bölgede at arabasından başka hiçbir taşıma yolunun bulunmaması"],
[None,"Baca dumanı pancarın büyümesine katkı sağlamaz; fotoğraftaki düzen ham maddeye yakınlığı gösterir.",
 "Şeker topraktan değil, tarlada yetişen şeker pancarından elde edilir.",
 "Fotoğrafta fabrikanın yanında demir yolu da görülmektedir."],
"Fotoğrafta pancar tarlaları fabrikanın hemen çevresindedir ve hasat edilen pancar arabalarla doğrudan fabrikaya taşınmaktadır. Pancar ağır ve uzun süre bekletilince bozulabilen bir ham maddedir; fabrikanın tarlalara yakın kurulması taşıma masrafını ve kaybı azaltır. Ham maddeye yakınlık, sanayi tesislerinin yerini belirleyen önemli etkenlerden biridir.","P02")
# 3
CIZ["P03"]=tablo(["Dönem","Üretim yeri","Örnek ürün","Ham madde"],
 [["Osmanlı dönemi","Baruthane, boyahane","Barut, kök boya","Güherçile, bitki kökü"],
  ["1920-1940","İlk büyük fabrikalar","Şeker, kâğıt, cam","Pancar, odun, kum"],
  ["1950-1980","Rafineri, petrokimya","Akaryakıt, plastik","Ham petrol"],
  ["Günümüz","Kamu ve özel tesisler","İlaç, boya, deterjan","Petrol türevleri, bor"]],gen=(6.2,2.1))
q("karsilastirma","tablolu","orta",
"Kerem, kitaplardan ve bir müze sitesinden topladığı bilgileri dönemlere göre tablo hâlinde düzenliyor.\n\n**Tablodaki bilgilerden hangi sonuca ulaşılabilir?**",
["Zamanla bitki ve maden gibi doğal ham maddelerin yanına petrol kaynaklı ham maddeler eklenmiş, ürün çeşidi artmıştır.",
 "Osmanlı döneminde ülkemizde kimyasal üretim hiç yapılmamıştır.",
 "Cumhuriyetin ilk yıllarındaki fabrikalarda ham madde olarak ham petrol kullanılmıştır.",
 "Günümüzde kimya endüstrisinde ham madde olarak yalnız ham petrol kullanılmaktadır."],
[None,"Tabloda Osmanlı döneminde baruthanelerde barut, boyahanelerde kök boya üretildiği görülmektedir.",
 "Tabloya göre 1920-1940 arasında pancar, odun ve kum kullanılmış; ham petrol 1950'den sonra yer almıştır.",
 "Tabloda günümüz için petrol türevlerinin yanında bor da ham madde olarak verilmiştir."],
"Tabloda Osmanlı döneminde güherçile ve bitki kökü, Cumhuriyetin ilk yıllarında pancar, odun ve kum gibi doğal ham maddeler kullanılmıştır. 1950'den sonra ham petrol işlenmeye başlanmış; günümüzde petrol türevleri ve bor kullanılarak ilaç, boya ve deterjan gibi pek çok ürün üretilmektedir. Bu durum hem ham madde hem de ürün çeşidinin zamanla arttığını gösterir.","P03")
# 4
GEM["P04"]=("""Four panels side by side, each a bright, clear close-up photograph. Panel 1: a row of plain plastic bottles of liquid laundry detergent in different colours on a supermarket shelf (no labels, no text, no logos). Panel 2: many empty clear glass jars and glass bottles neatly stacked on a wooden shelf. Panel 3: a wicker basket full of freshly hand-picked raw white cotton bolls, still with dry brown husks, standing at the edge of a cotton field. Panel 4: several closed metal paint cans in different colours, one open can with bright blue paint and a paint brush resting on top. No text, no numbers, no logos anywhere.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Defne, çevresinde gördüğü ürünlerin fotoğraflarını çekerek \"Kimya endüstrisi hayatımızda\" panosu hazırlıyor.\n\n**Fotoğraflardaki ürünlerden hangisi kimya endüstrisinde üretilmiş bir ürün <u>değildir</u>?**",
["1","2","3","4"],
["Deterjan, kimyasal işlemlerle fabrikalarda üretilen bir temizlik ürünüdür.",
 "Cam, kum gibi ham maddelerin yüksek sıcaklıkta işlenmesiyle cam fabrikalarında üretilir.",
 None,
 "Boyalar, boya fabrikalarında kimyasal işlemlerle üretilir."],
"3 numaralı fotoğraftaki pamuk, tarlada yetişen bir bitkiden elle toplanmış tarım ürünüdür; bir fabrikada kimyasal işlemlerle üretilmemiştir. Deterjan (1), cam şişe ve kavanozlar (2) ile boya (4) ise ham maddelerin fabrikalarda işlenmesiyle elde edilen kimya endüstrisi ürünleridir. Pamuk daha sonra boyanırken kimya endüstrisinin ürünleri kullanılabilir, ama fotoğraftaki ham pamuk bir sanayi ürünü değildir.","P04",sira=True,dogru="3")
# 5
q("hata_bulma","uzun şıklı","orta",
"Emir, araştırma ödevi için kimya endüstrisinin gelişimini üç cümleyle özetliyor:\n\nI. 1933'te kurulan Sümerbank, dokuma ve deri gibi alanlarda devlet fabrikaları açmıştır.\nII. Petrokimya ürünleri üretmek amacıyla 1965'te Petkim kurulmuştur.\nIII. Ülkemiz bor rezervi bakımından dünyada son sıralarda olduğu için bor ürünlerini ithal eder.\n\n**Emir'in yazdıklarındaki hata ve bu hatanın doğru düzeltmesi hangisidir?**",
["III hatalıdır; ülkemiz dünya bor rezervlerinin büyük bölümüne sahiptir ve bor ürünlerini ihraç eder.",
 "I hatalıdır; Sümerbank, ham petrolü işlemek amacıyla kurulmuş bir rafineridir.",
 "II hatalıdır; Petkim, Osmanlı döneminde barut üretmek amacıyla kurulmuştur.",
 "III hatalıdır; ülkemizde bor bulunur ama hiçbir bor ürünü yurt dışına satılmaz."],
[None,"Sümerbank rafineri değildir; dokuma ve deri gibi alanlarda fabrikalar açmıştır, I doğrudur.",
 "Petkim 1965'te petrokimya ürünleri için kurulmuştur; Osmanlı döneminde barut baruthanelerde üretilirdi.",
 "Hata doğru yerde aranmış ama düzeltme yanlıştır; bor ürünleri ülkemizin önemli ihraç ürünlerindendir."],
"I ve II doğrudur: Sümerbank 1933'te kurulmuş ve dokuma, deri gibi alanlarda fabrikalar açmıştır; Petkim de 1965'te petrokimya ürünleri üretmek için kurulmuştur. III ise yanlıştır: ülkemiz dünya bor rezervlerinin yaklaşık %73'üne sahiptir ve bor ürünlerini ithal etmek yerine ihraç eder. D seçeneği hatayı doğru bulmuş ama yanlış düzeltmiştir.")
# 6
CIZ["P05"]=kartlar(["Rafinerilerimizde işlenen ham petrolün büyük bölümü yurt dışından getirilir.",
 "Ülkemizde petrokimya tesisi olduğuna göre plastik ham maddesi hiç ithal edilmez.",
 "Ham petrolü işleyip plastik ham maddesi üretmek, onu olduğu gibi satmaktan daha çok gelir sağlar."],
 et=["Zeynep:","Kaan:","Lina:"],sutun=3,w=20,gen=(6.6,1.6),fc="#e8f5e9",ec="#43a047")
q("gorus_degerlendirme","görselli","orta",
"Sınıfta \"Petrol ve kimya endüstrisi\" tartışması yapılırken üç öğrenci düşüncelerini konuşma kartlarına yazıyor.\n\n**Konuşma kartlarındaki görüşlerden hangileri doğrudur?**",
["Zeynep ve Lina","Yalnız Zeynep","Kaan ve Lina","Zeynep, Kaan ve Lina"],
[None,"Lina'nın görüşü de doğrudur; ham madde işlendikçe değeri artar.",
 "Kaan'ın görüşü yanlıştır; yurt içi üretim ihtiyacın tamamını karşılamadığı için plastik ham maddesi ithal edilir.",
 "Kaan yanılmaktadır; bir ürünün yurt içinde üretilmesi, o ürünün hiç ithal edilmediği anlamına gelmez."],
"Ülkemiz ham petrol ihtiyacının büyük bölümünü ithal eder; Zeynep doğru söylemektedir. Petrokimya tesisleri bulunsa da yurt içi üretim ihtiyacın tamamını karşılamaz ve plastik ham maddesinin önemli bir kısmı ithal edilir; Kaan yanılmaktadır. Ham madde işlendikçe katma değer kazanır; Lina'nın görüşü doğrudur.","P05")
# 7
q("dy_dizisi","bağlam","kolay",
"Fen öğretmeni Nur Hanım, kimya endüstrisinin gelişimi konusunu dört ifadeyle tekrar ediyor ve öğrencilerden her ifadeyi doğru (D) ya da yanlış (Y) olarak işaretlemelerini istiyor.\n\n• Osmanlı döneminde baruthanelerde barut üretilirdi.\n• Ülkemizde petrokimya tesisleri, ilk şeker fabrikalarından önce kurulmuştur.\n• Ar-Ge çalışmaları yeni ürünlerin geliştirilmesini sağlar.\n• Kimya endüstrisinin ürünlerinin tamamı yurt içinde tüketilir, hiç ihraç edilmez.\n\n**Doğru işaretlemenin yukarıdan aşağıya sırası hangisidir?**",
["D, Y, D, Y","D, D, D, Y","D, Y, Y, Y","Y, Y, D, Y"],
[None,"İlk şeker fabrikaları 1926'da, Petkim ise 1965'te kurulmuştur; ikinci ifade yanlıştır.",
 "Ar-Ge çalışmaları yeni ürün geliştirmeyi amaçlar; üçüncü ifade doğrudur.",
 "Baruthaneler Osmanlı döneminde barut üretilen yerlerdir; ilk ifade doğrudur."],
"Osmanlı döneminde barut baruthanelerde üretilirdi (D). İlk şeker fabrikaları 1926'da, ilk petrokimya kuruluşu Petkim ise 1965'te kurulmuştur (Y). Ar-Ge çalışmaları yeni ürünlerin geliştirilmesini sağlar (D). Boya, deterjan, cam ve bor ürünleri gibi pek çok kimya ürünü ihraç edilir (Y).")
# 8
CIZ["P06"]=agac(["Kimya endüstrisi ham maddeleri kimyasal işlemlerle yeni ürünlere dönüştürür.",
 "Ülkemiz ham petrol ihtiyacının tamamını kendi kuyularından karşılar.",
 "Kimya endüstrisinin ürünleri yalnız fabrikalarda kullanılır, evlerde kullanılmaz.",
 "Petkim, ülkemizde petrokimya ürünleri üretmek için kurulmuştur.",
 "Bor cevherini boraks gibi ürünlere dönüştürüp satmak ihracat gelirini artırır.",
 "Deterjan ve boya kimya endüstrisinin ürünleridir.",
 "TÜBİTAK, kâr amacıyla fabrika işleten özel bir şirkettir."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P06",kurgu="KG18",
 k="Liman gezisinden dönen Yağız ile Sude, serviste aynı dallanmış ağacı çözüyor; Yağız 3. çıkışa, Sude 1. çıkışa ulaşıyor. Yollarının ayrıldığı ifadede kimin doğru karar verdiğini bir belgeyle göstermek istiyorlar.\n\n**Doğru karar veren kişi ve bunu gösterecek belge hangisidir?**",
 s=["Yağız; ülkemizin yıllık ham petrol ithalat miktarı",
 "Yağız; ülkemizin yıllık boraks satış geliri",
 "Sude; ülkemizdeki petrol kuyularının haritası",
 "Sude; Petkim'in kuruluş yılını gösteren belge"],
 cel=[None,
 "Boraks satışı, Yağız'ın yolundaki son ifadeyle ilgilidir; yolların ayrıldığı ham petrol ifadesini sınamaz.",
 "Kuyuların bulunması ihtiyacın tamamının karşılandığını göstermez; ham petrolün büyük bölümü dışarıdan alınır.",
 "Petkim ifadesi Sude'nin sonraki kutusudur; kuruluş yılı ham petrolün nereden geldiğini göstermez."],
 coz="Yağız'ın yolu D, Y, D; Sude'nin yolu D, D, D'dir. \"Ülkemiz ham petrol ihtiyacının tamamını kendi kuyularından karşılar.\" ifadesinde ayrılmışlardır. Tamamı karşılansaydı ham petrol ithalatına gerek kalmazdı; ithalat miktarını gösteren belge bu ifadeyi çürütür. Y diyen Yağız doğru karar vermiştir.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 9
q("oncullu","öncüllü","orta",
"Bir okulun bilim kulübü, kimya endüstrisine katkı sağlayan resmî kurumları araştırırken TÜBİTAK hakkında üç bilgi topluyor:\n\nI. Üniversitelerin ve şirketlerin bilimsel araştırma projelerine destek verir.\nII. Temel amacı fabrikalarda ürün üretip satarak kâr elde etmektir.\nIII. Öğrenciler için bilim olimpiyatları ve proje yarışmaları düzenler.\n\n**Kulübün topladığı bilgilerden hangileri doğrudur?**",
ONC,["III de doğrudur; TÜBİTAK öğrencilere yönelik bilim olimpiyatları ve proje yarışmaları düzenler.",
 "II yanlıştır; TÜBİTAK kâr amacıyla üretim yapan bir şirket değil, bilimsel araştırmaları destekleyen resmî bir kurumdur.",
 None,
 "I doğrudur, II yanlıştır; TÜBİTAK araştırma projelerini destekler ama kâr amacıyla üretim yapmaz."],
"TÜBİTAK, 1963'te kurulmuş resmî bir kurumdur. Üniversitelerin ve şirketlerin araştırma projelerini destekler (I doğru), öğrencilere yönelik bilim olimpiyatları ve proje yarışmaları düzenler (III doğru). Ürün üretip satarak kâr elde etmek özel şirketlerin amacıdır; TÜBİTAK'ın temel amacı bu değildir (II yanlış).",sira=True,dogru="I ve III")
# 10
CIZ["P07"]=kartlar(["Adı bilinmeyen bir hesabın sosyal medya paylaşımı",
 "Rafineriyi işleten şirketin resmî internet sitesindeki tarihçe sayfası",
 "Bir sohbet forumunda kullanıcıların yaptığı tahminler",
 "Arkadaşının \"Galiba babam söylemişti.\" diyerek aktardığı bilgi"],
 et=["K","L","M","N"],sutun=2,w=26,gen=(6.0,2.2))
q("karar","görselli","kolay",
"Nehir, \"Batman Rafinerisi hangi yıl üretime başladı?\" sorusunun cevabını araştırıyor ve bulduğu dört kaynağı kartlara yazıyor.\n\n**Nehir'in araştırmasında kartlardaki kaynaklardan hangisini kullanması en uygundur?**",
["K","L","M","N"],
["Kimin yazdığı belli olmayan bir paylaşımın doğruluğu denetlenemez.",
 None,
 "Tahminler kanıta dayanmaz; araştırmada bilgi kaynağı olarak kullanılamaz.",
 "\"Galiba\" diye aktarılan bilgi kesin değildir ve kaynağı belirsizdir."],
"Güvenilir bir kaynak, bilgiyi kimin verdiği belli olan, konuyu doğrudan bilen ve denetlenebilen kaynaktır. Rafineriyi işleten şirketin resmî sitesindeki tarihçe (L) bu özellikleri taşır. Adı bilinmeyen paylaşım (K), forum tahminleri (M) ve kulaktan dolma bilgi (N) denetlenemez. Nehir bu kaynaktan Batman Rafinerisi'nin 1955'te üretime başladığını öğrenebilir.","P07",sira=True,dogru="L")
# 11
q("deney_tasarimi","uzun şıklı","orta",
"Yerli bir ambalaj şirketi, nişastadan yapılmış yeni bir torba geliştiriyor. Şirkette staj yapan Berk, \"Torbanın yapıldığı madde, toprakta parçalanma hızını etkiler mi?\" sorusunu petrol türevi plastik torbayla karşılaştırarak araştıracak.\n\n**Berk'in planlarından hangisi bu soruyu sınamaya en uygundur?**",
["Eşit büyüklük ve kalınlıkta birer nişasta ve plastik torba parçasını aynı nemli toprağa gömüp altı ay boyunca ayda bir tartmak",
 "Nişasta torbayı nemli bahçe toprağına, plastik torbayı kuru kuma gömüp altı ay sonra ikisinin de kütlesini tartmak",
 "Eşit büyüklükte iki nişasta torba parçasının birini ıslak, ötekini kuru toprağa gömüp altı ay boyunca ayda bir tartmak",
 "Nişasta torbayı altı ay, plastik torbayı bir ay aynı nemli toprakta bekletip ikisinin de son kütlesini tartmak"],
[None,"Torbayla birlikte toprağın türü ve nemi de değişmiştir; fark maddeye bağlanamaz.",
 "Torbanın maddesi hiç değişmemiştir; bu plan toprağın neminin etkisini sınar.",
 "Bekleme süreleri farklıdır; nişasta torba yalnız uzun beklediği için daha çok parçalanmış olabilir."],
"Soruda değiştirilen, torbanın yapıldığı madde; ölçülen, torbanın zamanla kaybettiği kütledir. Adil bir karşılaştırma için parçaların büyüklüğü ve kalınlığı, toprağın türü ve nemi ile bekleme süresi aynı kalmalıdır. Ayda bir tartmak parçalanma hızını da gösterir. Böyle Ar-Ge çalışmaları, petrol türevi ham maddelere olan ihtiyacı azaltabilir.",kurgu="KG11")
# 12
CIZ["P08"]=pasta(["Plastik ham maddeleri","Organik kimyasallar","İlaç ve etken maddeler","Boya ve diğerleri"],[35,25,20,20])
q("veri_grafik","grafikli","kolay",
"Duru, bir yılda ülkemize ithal edilen kimya ürünlerinin gruplara göre dağılımını temsilî değerlerle daire grafiğinde gösteriyor.\n\n**Daire grafiğinden hangi yargıya ulaşılabilir?**",
["İthal edilen kimya ürünleri içinde en büyük payı plastik ham maddeleri almaktadır.",
 "İthal edilen ilaç ve etken maddeler, plastik ham maddelerinden daha fazladır.",
 "Ülkemiz o yıl hiç boya ithal etmemiştir.",
 "Plastik ham maddesi ithalatı yıllar içinde sürekli artmıştır."],
[None,"İlaç ve etken maddelerin payı %20, plastik ham maddelerinin payı %35'tir.",
 "Boya, \"Boya ve diğerleri\" dilimi içinde ithal edilen ürünler arasında yer almaktadır.",
 "Grafik tek bir yılı gösterir; yıllar içindeki değişim hakkında bilgi vermez."],
"Daire grafiğinde en büyük dilim %35 ile plastik ham maddelerine aittir. İlaç ve etken maddeler %20 ile daha küçük bir paya sahiptir. Grafik yalnız bir yılın dağılımını gösterdiği için yıllar içindeki artış ya da azalış hakkında yargıya varılamaz.","P08")
# 13
GEM["P09"]=("""Two panels side by side. Panel 1: an atmospheric 19th-century Ottoman-era dye workshop with stone walls and wooden beams. Large copper cauldrons sit over open wood fires, filled with steaming deep-red liquid. Baskets full of dried reddish-brown plant roots (madder roots) stand on the floor, and some roots are being crushed in a big stone mortar. Workers in traditional 19th-century clothing lift skeins of wool dyed deep red out of a cauldron with long wooden poles; many red skeins hang from a rope to dry. Panel 2: a modern dye factory hall: tall stainless-steel tanks and pipes, a large automatic dyeing machine, a worker in a white coverall, gloves and safety goggles checking a control panel (screen not readable), and rows of sealed plastic drums of brightly coloured dye powder on pallets. No text, no labels, no numbers.""",["1","2"])
q("karsilastirma","görselli","kolay",
"Ela, bir müzede Osmanlı dönemine ait bir boyahane canlandırmasını gördükten sonra günümüzdeki bir boya fabrikasının fotoğrafını buluyor ve iki üretim yerini karşılaştırıyor.\n\n**Fotoğraflardaki iki üretim yeri için yapılan karşılaştırmalardan hangisi doğrudur?**",
["1'de boya bitki köklerinden elle hazırlanırken 2'de kimyasal yollarla üretilmiş boyalar makinelerle büyük miktarda kullanılır.",
 "1'deki boyama işinde ısı kullanılmaz; 2'de ise boyama ancak ısıtılarak yapılabilir.",
 "İki üretim yerinde de boyanın ham maddesi yalnız bitki kökleridir.",
 "1'deki üretim yöntemi, günümüzde ülkenin boya ihtiyacının tamamını karşılayacak kadar hızlıdır."],
[None,"1'de kazanlar odun ateşi üzerinde kaynatılmaktadır; ısı kullanılmaktadır.",
 "2'deki boya tozları fabrikada kimyasal yollarla üretilmiş sentetik boyalardır.",
 "1'deki üretim el emeğine dayanır ve az miktarda ürün verir; bugünkü ihtiyacı karşılayamaz."],
"1 numaralı fotoğrafta kök boya bitkisinin kökleri dövülüp kazanlarda kaynatılmakta, yünler elle boyanmaktadır. 2 numaralı fotoğrafta ise hazır sentetik boyalar büyük makinelerde ve kontrol panelleriyle kullanılmaktadır. Bu karşılaştırma, boya üretiminin doğal ham maddelere ve el emeğine dayalı atölyelerden sentetik boyalar kullanan büyük fabrikalara doğru geliştiğini gösterir.","P09")
# 14
GEM["P10"]=("""Two panels side by side, both daytime, realistic photographs. Panel 1: an inland oil refinery in dry, rocky, brownish hills far from any sea. On the hills right next to the refinery many oil pumpjacks (nodding-donkey well pumps) are working, and pipelines run from these wells directly into the refinery's distillation towers and round storage tanks. Panel 2: a large refinery on a sea coast: a big oil tanker ship is moored at a long pier, connected by thick hoses and pipelines to rows of round storage tanks on the shore, with distillation towers behind; the sea fills the foreground; there are NO oil wells or pumpjacks anywhere in this panel. No text, no logos, no numbers.""",["1","2"])
q("neden_sonuc","görselli","zor",
"Ülkemizde petrol ilk kez 1940'ta Raman Dağı'nda bulundu ve ilk rafineri 1955'te Batman'da üretime başladı. Daha sonra kurulan büyük rafinerilerin çoğu ise İzmit ve İzmir gibi kıyı kentlerindedir. Can, iki tür rafineriyi temsil eden fotoğrafları karşılaştırıyor.\n\n**Fotoğraflar birlikte düşünüldüğünde rafinerilerin kuruldukları yerin farklı olmasının en iyi açıklaması hangisidir?**",
["1'deki rafineri yerli petrol kuyularına yakın kurulmuştur; 2'deki ise yurt dışından gemiyle getirilen ham petrolü kolayca alabilmek için kıyıya kurulmuştur.",
 "Ham petrol yalnız deniz suyuyla işlenebildiği için sonraki rafineriler kıyıya kurulmuştur.",
 "2'deki rafineri, deniz dibindeki kuyulardan çıkarılan petrolü işlemek için kıyıya kurulmuştur.",
 "Yerli petrol tamamen tükendiği için 1'deki gibi rafinerilerin hepsi kapatılmış, üretim kıyıya taşınmıştır."],
[None,"1'deki rafineri denizden uzaktadır ve petrolü işlemektedir; ham petrolün işlenmesi deniz suyuna bağlı değildir.",
 "2'de petrol kuyusu yoktur; ham petrol tanker gemisinden boşaltılmaktadır.",
 "1'de kuyular hâlâ çalışmaktadır; ayrıca rafinerilerin kapatıldığına dair bir bilgi yoktur."],
"1 numaralı fotoğrafta rafineri, çevresindeki petrol kuyularından boru hatlarıyla ham petrol almaktadır; ilk rafinerimiz de Raman'daki petrol sahasına yakın olan Batman'da kurulmuştur. 2 numaralı fotoğrafta ise ham petrol tanker gemisinden boşaltılmaktadır. Ülkemiz ham petrol ihtiyacının büyük bölümünü ithal ettiği için sonraki büyük rafineriler, gemilerin yanaşabileceği kıyı kentlerine kurulmuştur.","P10")
# 15
CIZ["P11"]=akis(["Bor cevheri\n(madenden\nçıkan)","Konsantre\nbor (zengin-\nleştirilmiş)","Boraks,\nborik asit\n(rafine ürün)","Cam elyafı,\ndeterjan\nkatkısı\n(ileri ürün)"],
 alt=["Değer: 1","Değer: 3","Değer: 8","Değer: 30"],w=None,gen=(6.6,1.9))
q("varsayim","görselli","orta",
"Asya, bor madenlerinden çıkan cevherin hangi aşamalardan geçtiğini araştırıp akış şemasında gösteriyor. Şemanın altındaki sayılar, aynı miktar bor için her aşamadaki ürünün temsilî değeridir.\n\n**Akış şemasına göre ülkemiz bor cevherini hiç işlemeden yalnız ham hâlde satsaydı ne beklenirdi?**",
["Aynı miktar bordan elde edilen gelir azalır, işleme tesislerinde oluşabilecek iş olanakları da başka ülkelere kayardı.",
 "Bor cevheri işlenmediği için daha değerli hâle gelir, gelir artardı.",
 "Cam elyafı ve deterjan katkısı gibi ürünlerin dünyadaki üretimi tamamen dururdu.",
 "Ülkemizin bor rezervi artar, madenler hiç tükenmezdi."],
[None,"Şemada değer, cevher işlendikçe 1'den 30'a çıkmaktadır; işlenmemiş cevher en düşük değerlidir.",
 "Cevheri satın alan başka ülkeler onu işleyip bu ürünleri üretmeye devam edebilir.",
 "Cevherin satılma biçimi, yer altındaki rezervin miktarını artırmaz."],
"Akış şemasında bor cevheri işlendikçe ürünün değeri 1'den 3'e, 8'e ve 30'a yükselmektedir. Cevher ham hâlde satılırsa bu katma değer cevheri satın alan ülkede oluşur; ülkemizin geliri azalır, işleme tesislerinde çalışabilecek kişilerin iş olanakları da yurt dışına kayar. Bu yüzden ham maddeyi yurt içinde işleyip ileri ürün olarak satmak tercih edilir.","P11")
# 16
CIZ["P12"]=cift(["2005","2010","2015","2020"],[("İthalat",[19,29,33,39]),("İhracat",[7,11,16,24])],"Değer (milyar dolar)",xl="Yıl")
q("veri_grafik","grafikli","zor",
"Efe, ülkemizin kimya ürünleri ithalatını ve ihracatını temsilî değerlerle aynı sütun grafiğinde karşılaştırıyor.\n\n**Sütun grafiğindeki verilere göre hangisi doğrudur?**",
["Dört yılda da kimya ürünlerinde dış ticaret açığı vardır ve en büyük açık 2010 yılındadır.",
 "İhracat arttıkça ithalat azalmış, 2020'de ithalat en düşük düzeye inmiştir.",
 "2020'de ihracat ithalata eşitlenmiş ve dış ticaret açığı kapanmıştır.",
 "İhracatın ithalatı karşılama oranı yıllar içinde sürekli düşmüştür."],
[None,"Grafikte ithalat da her dönemde artmıştır; en yüksek ithalat 2020'dedir.",
 "2020'de ithalat 39, ihracat 24 milyar dolardır; açık 15 milyar dolar olarak sürmektedir.",
 "İhracatın ithalata oranı 7/19'dan 24/39'a yükselmiştir; karşılama oranı artmıştır."],
"Her yıl ithalat ihracattan büyüktür, yani dış ticaret açığı vardır. Açık 2005'te 12, 2010'da 18, 2015'te 17, 2020'de 15 milyar dolardır; en büyük açık 2010'dadır. İhracat ithalattan daha hızlı arttığı için ihracatın ithalatı karşılama oranı yükselmiştir. D seçeneği, açığın sürmesini oranın düşmesiyle karıştıran öğrencileri yanıltır.","P12")
# 17
CIZ["P13"]=tablo(["Yıl","Yurt içi üretim\n(bin ton)","İthalat\n(bin ton)","Toplam tüketim\n(bin ton)"],
 [["1","100","500","600"],["2","100","520","620"],["3","300","360","660"],["4","320","350","670"],["5","330","340","670"]],gen=(5.4,2.4))
q("hipotez_sinama","tablolu","zor",
"Tuna, \"Yurt içinde yeni bir plastik ham maddesi tesisinin açılması, bu ham maddenin ithalatını azaltır.\" hipotezini kuruyor. Hipotezini sınamak için 3. yılın başında yeni tesisin açıldığı bir dönemin temsilî verilerini tabloya geçiriyor.\n\n**Tablodaki veriler Tuna'nın hipotezi için ne gösterir?**",
["Hipotezi destekler; tesisin açıldığı 3. yıldan sonra tüketim artmasına karşın ithalat azalmıştır.",
 "Hipotezi çürütür; toplam tüketim tesis açıldıktan sonra da artmaya devam etmiştir.",
 "Hipotezi destekler; tesis açıldıktan sonra ithalat tamamen sona ermiştir.",
 "Hipotez sınanamaz; tabloda tesisin açılmasından önceki yıllara ait veri yoktur."],
[None,"Hipotez tüketimle değil ithalatla ilgilidir; tüketimin artması ithalatın azaldığı gerçeğini değiştirmez.",
 "5. yılda bile 340 bin ton ithalat yapılmaktadır; ithalat azalmış ama bitmemiştir.",
 "1. ve 2. yıllar tesis açılmadan önceki dönemi gösterir; karşılaştırma yapılabilir."],
"Tesis açılmadan önce (1. ve 2. yıl) ithalat 500-520 bin tondur. Tesis açıldıktan sonra yurt içi üretim 300 bin tonun üzerine çıkmış, ithalat 360, 350 ve 340 bin tona düşmüştür. Toplam tüketim artmasına karşın ithalatın azalması hipotezi destekler; ancak ithalat bitmemiştir, çünkü yurt içi üretim tüketimin tamamını karşılamamaktadır.","P13")
# 18
GEM["P14"]=("""One panel: a bright, modern paint research and development laboratory. Two researchers in white lab coats and safety glasses work at a long bench. The first researcher brushes paint samples of different colours onto rows of small identical metal test panels. The second researcher places finished painted panels into a large transparent test cabinet in which very bright lamps shine strongly on the panels, imitating strong sunlight. On the shelves behind them stand many small sample cans of paint in many colours and a few glass beakers. Clean, professional atmosphere. No text, no labels, no numbers, no logos.""",[])
q("neden_sonuc","görselli","kolay",
"Selin'in annesi, yerli bir boya şirketinin Ar-Ge laboratuvarında çalışıyor. Annesinin ekibi, yeni geliştirdikleri boyaları güneş ışığını taklit eden güçlü lambalar altında aylarca bekletip renklerin solup solmadığını izliyor.\n\n**Fotoğraftaki gibi Ar-Ge çalışmalarının şirkete ve ülkeye en önemli katkısı hangisidir?**",
["Nitelikli yerli boya geliştirerek ithalatı azaltıp ihracatı artırmak",
 "Boyanın ham maddesi olan ham petrolü laboratuvarda üretmek",
 "Boyaları fabrikada üretmek yerine yalnız laboratuvarda üretip satmak",
 "Boyaların satış fiyatını belirleyip mağazalara duyurmak"],
[None,"Ar-Ge laboratuvarında ham petrol üretilmez; ham petrol yer altından çıkarılır.",
 "Laboratuvarda küçük miktarlarda denemeler yapılır; satılacak boyalar fabrikada üretilir.",
 "Fiyat belirlemek Ar-Ge'nin değil, satış biriminin işidir; fotoğraftaki çalışma ürünün dayanıklılığını sınamaktadır."],
"Fotoğraftaki araştırmacılar, boyaların güneş ışığına dayanıklılığını sınayarak daha kaliteli ürünler geliştirmektedir. Yurt içinde geliştirilen kaliteli ürünler, aynı ürünlerin yurt dışından alınmasına olan ihtiyacı azaltır ve başka ülkelere satılabilir. Ar-Ge çalışmaları bu yönüyle kimya endüstrisinin gelişmesinde ve dışa bağımlılığın azalmasında önemli bir yer tutar.","P14")
# 19
GEM["P15"]=("""One panel, wide landscape photograph of a large open-pit boron mine in the dry steppe of Central Anatolia on a sunny day. Terraced benches of whitish and light-grey ore are cut into the ground in steps. Large yellow dump trucks and excavators load the whitish ore. At the edge of the pit stands an industrial processing plant with tall silos, conveyor belts carrying white material, and a few factory buildings with steam rising. No text, no logos, no numbers.""",[])
q("olumsuz_kok","görselli","orta",
"Yusuf, ailesiyle Eskişehir'e giderken yol kenarındaki bir bor madenini fotoğraflıyor. Madenin hemen yanında cevherin işlendiği tesisler de görülüyor.\n\n**Fotoğraftaki maden ve ülkemizin bor kaynakları için aşağıdakilerden hangisi söylenemez?**",
["Ülkemizde bor cevherini işleyen tesis olmadığından cevherin tamamı ham hâlde yurt dışına gönderilir.",
 "Ülkemiz, dünyadaki bor rezervlerinin büyük bölümüne sahiptir.",
 "Madenin yanındaki tesislerde cevher, daha değerli ürünlere dönüştürülebilir.",
 "Bor ürünleri, ülkemizin yurt dışına sattığı kimya ürünleri arasındadır."],
[None,"Bu ifade doğrudur; ülkemiz dünya bor rezervlerinin yaklaşık %73'üne sahiptir.",
 "Bu ifade doğrudur; fotoğrafta madenin yanında silolar ve işleme tesisleri görülmektedir.",
 "Bu ifade doğrudur; boraks ve borik asit gibi bor ürünleri ihraç edilmektedir."],
"Fotoğrafta madenin yanında silolar, konveyör bantları ve işleme tesisleri bulunmaktadır; ülkemizde bor cevheri zenginleştirilip boraks ve borik asit gibi ürünlere dönüştürülür. Bu yüzden cevherin tamamının ham hâlde gönderildiğini söylemek yanlıştır. Ülkemiz dünya bor rezervlerinin yaklaşık %73'üne sahiptir ve bor ürünleri önemli ihraç ürünlerimizdendir.","P15")
# 20
GEM["P16"]=("""Two panels side by side. Panel 1: a 1930s glass workshop, black-and-white old-photograph style: hot furnace openings glowing orange, several glassblowers in work clothes each blowing a single bottle by mouth through a long metal pipe, a few hand-made bottles of slightly different shapes and sizes cooling on a wooden table. Panel 2: a modern glass bottle factory in colour: a long automatic production line where hundreds of identical glowing-hot glass bottles move in neat rows on a conveyor belt out of a large forming machine, one worker in protective clothing and a helmet watching from a distance. No text, no numbers, no logos.""",["1","2"])
q("karsilastirma","görselli","orta",
"Ülkemizde 1935'te İstanbul Paşabahçe'de bir cam fabrikası üretime başladı. Ömer, o yılların cam atölyelerini canlandıran bir fotoğrafla günümüzdeki bir cam şişe fabrikasının fotoğrafını yan yana koyuyor.\n\n**Fotoğraflardaki iki üretim biçimi karşılaştırıldığında hangisi söylenebilir?**",
["2'de aynı sürede çok daha fazla şişe üretilmekte ve şişelerin biçimi birbirinin aynısı olmaktadır.",
 "1'de cam üretmek için yüksek sıcaklığa gerek duyulmamaktadır.",
 "2'de üretim tamamen makinelerle yapıldığı için cam için ham madde gerekmemektedir.",
 "1'deki şişeler makinelerde biçimlendirildiği için hepsi aynı büyüklüktedir."],
[None,"1'de de fırınlar kızgın biçimde yanmaktadır; cam üretimi her iki dönemde de yüksek sıcaklık ister.",
 "Makineler de cam üretmek için kum gibi ham maddeleri işler; ham madde ihtiyacı ortadan kalkmaz.",
 "1'de şişeler ağızla üflenerek tek tek biçimlendirilmiştir ve boyutları birbirinden biraz farklıdır."],
"1 numaralı fotoğrafta her işçi şişeyi borusuyla tek tek üflemekte, masadaki şişelerin biçimleri birbirinden biraz farklı görünmektedir. 2'de ise otomatik üretim hattından birbirinin aynısı yüzlerce şişe çıkmaktadır. İki fotoğrafta da cam yüksek sıcaklıkta işlenmektedir. Bu değişim, kimya endüstrisinde el emeğinden makineleşmeye geçişi ve üretim miktarının artışını gösterir.","P16")
# 21

CIZ["P70"]=tablo(["Üretim aşaması","Olması gereken","O gün ölçülen"],[["1. Kum, soda ve kireç taşını tartma","1000 kg","1000 kg"],["2. Fırında eritme","1500 °C","1250 °C"],["3. Kalıpta şişirme","1000 °C","850 °C"],["4. Yavaş soğutma","60 dk","60 dk"]],gen=(6.0,2.3))
q("surec_siralama","tablolu","kolay",
"Bir cam şişe fabrikasında o gün çıkan şişelerin içinde erimemiş kum taneleri görülüyor. Vardiya sorumlusu İpek, üretimin dört aşamasında ölçülen değerleri olması gerekenlerle karşılaştırıyor. Her aşamadan çıkan malzeme bir sonrakine geçmektedir.\n\n**İpek sorunu gidermek için önce hangi aşamaya müdahale etmelidir?**",
["1. aşama","2. aşama","3. aşama","4. aşama"],
["Ham maddeler doğru miktarda tartılmıştır; kum tanelerinin kalması fazla kumdan değil, erimemesinden kaynaklanır.",None,
 "Kalıptaki düşük sıcaklık, fırından zaten soğuk çıkan camın sonucudur; kum fırında erimiş olmalıydı.",
 "Soğutma süresi olması gerektiği gibidir; soğutma ayrıca kumun erimesinden sonra gelir."],
"Olması gerekenden ilk sapma fırındadır: 1500 °C yerine 1250 °C ölçülmüştür. Kum bu sıcaklıkta tamamen erimediği için şişelerde kum taneleri kalmıştır. Kalıptaki düşük sıcaklık da fırından gelen camın yeterince sıcak olmamasından doğar. İlk hata düzeltilirse sonraki aşama da düzelir.","P70",sira=True,dogru="2. aşama",kurgu="KG4",islev="Öğrenci ölçülen değerler bilgisini yalnız görselden alır.")
# 22
CIZ["P18"]=zaman([("1926","Alpullu'da şeker fabrikası açıldı."),("1936","K"),("1955","L"),("1965","Petkim kuruldu."),("1983","M")],gen=(6.6,3.0))
q("surec_siralama","görselli","zor",
"Arda, zaman şeridindeki K, L ve M kutularına şu üç olayı yerleştirecek:\n\n• İzmit'te kâğıt fabrikası üretime başladı.\n• Ülkemizin ilk rafinerisi Batman'da üretime başladı.\n• Rafinerileri tek çatı altında toplayan Tüpraş kuruldu.\n\nArda şunları biliyor: Ülkemizde petrol ilk kez 1940'ta bulunmuştur. Tüpraş kurulduğunda ülkede birden fazla rafineri vardı ve Petkim çalışıyordu.\n\n**Zaman şeridindeki kutulara olayların doğru yerleşimi hangisidir?**",
["K: kâğıt fabrikası, L: ilk rafineri, M: Tüpraş",
 "K: ilk rafineri, L: kâğıt fabrikası, M: Tüpraş",
 "K: kâğıt fabrikası, L: Tüpraş, M: ilk rafineri",
 "K: Tüpraş, L: ilk rafineri, M: kâğıt fabrikası"],
[None,"K 1936'dadır; petrol 1940'ta bulunduğu için o yıl petrol rafinerisi açılamazdı.",
 "Tüpraş, Petkim çalışırken kurulmuştur; 1965'ten önceki L kutusuna yerleştirilemez.",
 "Tüpraş kurulduğunda ülkede rafineriler vardı; ilk rafineriden önce kurulamaz."],
"Petrol 1940'ta bulunduğuna göre 1936'daki K kutusunda bir rafineri olamaz; K, İzmit'teki kâğıt fabrikasıdır. Tüpraş kurulduğunda Petkim çalıştığına göre Tüpraş 1965'ten sonradır; bu da 1983'teki M kutusudur. Geriye kalan ilk rafineri L'ye (1955) yerleşir. Soru, ipuçlarını zaman şeridindeki yıllarla birlikte kullanmayı gerektirir.","P18")
# 23

def _p71(ax):
    R=["#90caf9","#ffcc80","#a5d6a7"]; V=[("K",92,5,3),("L",4,95,1),("M",6,10,84)]
    for e,*v in V:
        x=0
        for a,r in zip(v,R):
            ax.barh(e,a,left=x,color=r,ec="#333",height=.55)
            if a>=10: ax.text(x+a/2,e,f"%{a}",ha="center",va="center",fontsize=9.5)
            x+=a
    ax.invert_yaxis(); ax.set_xlim(0,100); ax.set_xlabel("Yıllık gelirin payı (%)",fontsize=9.5); ax.tick_params(labelsize=10); ax.spines[["top","right"]].set_visible(False)
    ax.legend(handles=[mp.Patch(fc=r,ec="#333",label=t) for r,t in zip(R,("Devlet bütçesi","Ürün satışı","Üye aidatı ve bağış"))],ncol=3,fontsize=9,loc="lower center",bbox_to_anchor=(.5,1.0),frameon=False)
CIZ["P71"]=(_p71,(5.8,2.6))
q("olumsuz_kok","grafikli","orta",
"Ceren, kimya endüstrisiyle ilgili K, L ve M kuruluşlarının yıllık gelirlerinin nereden geldiğini temsilî değerlerle grafikte gösteriyor. Bu kuruluşlardan biri resmî kurum, biri özel kuruluş, biri de sivil toplum kuruluşudur.\n\n**Ceren'in grafiğine göre aşağıdaki eşleştirmelerden hangisi <u>yapılamaz</u>?**",
["L – temizlik ürünlerini denetleyen bir bakanlık",
 "K – araştırma projelerine destek veren TÜBİTAK",
 "M – üyelerine bilimsel toplantılar düzenleyen bir kimya derneği",
 "L – yurt içinde ve dışında boya satan bir şirket"],
[None,"K'nin gelirinin %92'si devlet bütçesindendir; TÜBİTAK gibi resmî bir kurum olabilir, eşleştirme yapılabilir.",
 "M'nin gelirinin çoğu üye aidatı ve bağıştır; dernekler böyle çalışır, eşleştirme yapılabilir.",
 "L'nin gelirinin %95'i ürün satışındandır; bir özel şirketle eşleştirilebilir."],
"Grafikte K büyük ölçüde devlet bütçesiyle, L ürün satışıyla, M üye aidatı ve bağışla gelir sağlamaktadır. Buna göre K resmî kurum, L özel kuruluş, M sivil toplum kuruluşudur. Bakanlık bir resmî kurumdur ve ürün satarak kâr elde etmez; bu yüzden L ile eşleştirilemez.","P71",kurgu="KG3",islev="Öğrenci kuruluşların gelir kaynağı bilgisini yalnız görselden alır.")
# 24
CIZ["P20"]=kumbara()
q("model_benzetme","görselli","kolay",
"Kuzey, ülkenin dış ticaretini sınıf arkadaşlarına anlatmak için bir kumbara modeli çiziyor. Modelinde yurt dışına satılan ürünler kumbaraya para girişini, yurt dışından alınan ürünler kumbaradan para çıkışını gösteriyor.\n\n**Kuzey'in kumbara modelinde \"dış ticaret açığı\" hangi durumla gösterilir?**",
["Bir yılda kumbaradan çıkan paranın kumbaraya giren paradan fazla olmasıyla",
 "Bir yılda kumbaraya giren paranın kumbaradan çıkan paradan fazla olmasıyla",
 "Kumbaraya giren ve çıkan paranın birbirine eşit olmasıyla",
 "Kumbaraya hiç para girmemesi, kumbaradan da hiç para çıkmamasıyla"],
[None,"Bu durum ihracatın ithalattan fazla olmasını, yani dış ticaret fazlasını gösterir.",
 "Giriş ve çıkış eşitse dış ticaret dengededir; açık yoktur.",
 "Bu durum, ülkenin hiç dış ticaret yapmadığını gösterir."],
"Modelde ihracat kumbaraya para girişi, ithalat para çıkışıdır. Dış ticaret açığı, ithalatın ihracattan fazla olmasıdır; modelde bu, kumbaradan çıkan paranın giren paradan fazla olmasıyla gösterilir. Örneğin ham petrolün büyük bölümünü ithal eden ülkemizde kimya ürünlerinde böyle bir açık vardır; ihracatı artırmak açığı küçültür.","P20")
# 25

GEM["P72"]=("""One photorealistic panel: a museum display table with TWO rows of objects, seen from the front and slightly above. BACK ROW, three raw materials in three identical glass bowls: a heap of fine white sand; two whole freshly harvested sugar beets with some soil; a bowl of green olives. FRONT ROW, four finished products placed evenly in four equal columns from left to right: an empty clear glass jar; a small white bowl full of white sugar cubes; a plain blue plastic bucket; two bars of plain greenish olive-oil soap. Nothing else on the table: no oil, no petroleum, no pellets, no wood, no bottles. No people, no text, no labels, no numbers, no letters.""",["1","2","3","4"])
q("karsilastirma","görselli","kolay",
"Bir sanayi müzesinde çalışan Oğuz, ziyaretçiler ürünleri ham maddeleriyle eşleştirsin diye sergi masası hazırlıyor. Arka sıraya ham maddeleri, ön sıraya ürünleri diziyor. Masaya bakan bir ziyaretçi, ürünlerden birinin ham maddesinin eksik olduğunu söylüyor.\n\n**Oğuz masayı tamamlamak için arka sıraya hangisini eklemelidir?**",
["Bir kavanoz ham petrol","Bir parça odun","Bir avuç bor cevheri","Bir avuç güherçile"],
[None,"Odun kâğıt üretiminde kullanılır; ön sırada kâğıt yoktur.",
 "Bor cevherinden boraks ve borik asit üretilir; ön sırada bu ürünler yoktur.",
 "Güherçile barut yapımında kullanılırdı; ön sıradaki ürünlerin ham maddesi değildir."],
"Masadaki kum cam kavanozun, şeker pancarı şekerin, zeytin de sabunun ham maddesidir. Geriye plastik kova kalır. Plastik, rafineride işlenen ham petrolden elde edilen maddelerle petrokimya tesislerinde üretilir. Eksik olan ham madde bu yüzden ham petroldür.","P72",kurgu="KG9",islev="Öğrenci sergilenen ham madde ve ürünler bilgisini yalnız görselden alır.")
# 26
GEM["P22"]=("""Four panels side by side, each a clear realistic photograph. Panel 1: close-up of two cupped hands holding many small, round, translucent white plastic pellets (granules). Panel 2: a colourful display of finished plastic products: buckets, water pipes, toy blocks, food containers and a garden chair. Panel 3: a large oil tanker ship at sea carrying crude oil, seen from the side. Panel 4: a big petrochemical plant with tall steel reactor towers, many pipes and flare stack, seen from a distance. No text, no numbers, no logos.""",["1","2","3","4"])
q("surec_siralama","görselli","orta",
"Hira, plastik bir kovanın hikâyesini anlatmak için dört fotoğraf seçiyor ama fotoğrafları karışık sırayla numaralandırıyor.\n\n**Fotoğraflar, ham maddeden kullanılan ürüne doğru hangi sırayla dizilmelidir?**",
["3 – 4 – 1 – 2","4 – 3 – 1 – 2","3 – 1 – 4 – 2","1 – 4 – 3 – 2"],
[None,"Petrokimya tesisi ham madde olarak petrol türevlerini kullanır; önce ham petrol getirilmelidir.",
 "Plastik granüller petrokimya tesisinde üretilir; tesisten önce gelemez.",
 "Granüller ham petrolden elde edilir; süreç granülle başlayamaz."],
"Sürecin başında ham petrol (3) getirilir ve rafineride işlenir. Petrol türevleri petrokimya tesisinde (4) kimyasal işlemlerle plastik ham maddesine dönüştürülür ve granül (1) hâlinde paketlenir. Plastik ürün fabrikaları bu granülleri eritip kalıplarda kova, boru ve oyuncak gibi ürünlere (2) dönüştürür.","P22")
# 27
GEM["P23"]=("""Two panels side by side showing the SAME factory beside the SAME river from the same viewpoint. Panel 1: a pipe from the factory releases dark, brownish-coloured foamy water directly into the river; the river water near the pipe is discoloured and a few dead fish float on the surface; a worried group of people stands on the riverbank. Panel 2: years later: between the factory and the river there are now several large round concrete water-treatment tanks with clear water; a pipe releases clean, clear water into the river; the river is clear, fish swim, ducks float, and a person in a vest takes a water sample with a bottle. No text, no logos, no numbers.""",["1","2"])
q("karar","görselli","zor",
"Bir kentte nehir kenarındaki bir boya fabrikasının atık suyu yıllar önce nehri kirletiyordu. Yapılan çalışmalarla fabrika ve nehir fotoğraflardaki gibi değişti. Bu süreçte bir bakanlık, fabrikanın sahibi olan şirket ve bir çevre derneği görev aldı.\n\n**Fotoğraflardaki değişimi sağlamada kuruluşların rolleri en uygun biçimde hangi seçenekte eşleştirilmiştir?**",
["Bakanlık atık su kurallarını koyup denetler; şirket arıtma tesisi kurar; çevre derneği nehri izleyip halkı bilgilendirir.",
 "Çevre derneği arıtma tesisini kurup işletir; bakanlık boya üretir; şirket kuralları belirler.",
 "Şirket hem kuralları koyar hem kendini denetler; bakanlığın ve derneğin bir rolü yoktur.",
 "Bakanlık fabrikanın boyalarını satar; şirket halkı bilgilendirir; çevre derneği atık suyu cezalandırır."],
[None,"Dernekler fabrika tesisi işletmez; kuralları koymak da şirketin değil devletin görevidir.",
 "Bir şirketin hem kural koyup hem kendini denetlemesi güvenilir olmaz; denetim resmî kurumların görevidir.",
 "Bakanlık ürün satmaz, dernekler ceza veremez; ceza ve denetim resmî kurumlara aittir."],
"1'de atık su arıtılmadan nehre verilmekte, 2'de ise arıtma havuzlarından geçen temiz su bırakılmaktadır. Resmî kurumlar (bakanlık) kuralları koyar ve uygulanıp uygulanmadığını denetler. Özel kuruluş olan şirket, kurallara uymak için arıtma tesisini kurar ve işletir. Sivil toplum kuruluşu olan çevre derneği ise nehri gönüllü olarak izler, örnek alır ve halkı bilgilendirir.","P23")
# 28
GEM["P24"]=("""One panel: inside a large industrial heritage museum housed in a restored old factory hall with brick walls and iron roof beams. A group of middle-school students with notebooks stands around a big old machine. An elderly man (a retired factory worker acting as guide) points at the machine and talks to them. In the foreground glass display cases show old glass bottles, old dye jars with coloured powders, and old soap bars; on the walls hang framed black-and-white photographs of factory workers (photos without any readable text). No readable text, no numbers, no logos.""",[])
q("karar","görselli","kolay",
"Sude, sınıf arkadaşlarıyla eski bir fabrika binasında açılan sanayi müzesine gidiyor. Müzede, yıllarca bu fabrikada çalışmış bir rehber eski makineleri ve ürünleri anlatıyor. Sude, \"Fabrikada üretim yıllar içinde nasıl değişti?\" sorusunu araştırıyor.\n\n**Fotoğraftaki ortamda Sude'nin araştırması için yapacağı en uygun çalışma hangisidir?**",
["Eski makineleri ve ürünleri inceleyip not almak, rehberle görüşmek ve öğrendiklerini müzenin belgeleriyle karşılaştırmak",
 "Müzedeki bilgileri not almadan yalnız fotoğraf çekip eve dönünce hatırladıklarını yazmak",
 "Rehberin anlattıklarından yalnız kendi tahminine uyanları seçip ötekilerini yok saymak",
 "Müzeyi gezmek yerine fabrikanın bugünkü üretimini hayal ederek bir yazı yazmak"],
[None,"Not almadan yapılan çalışmada bilgiler unutulabilir ve kaynağı belirsizleşir.",
 "Yalnız tahmine uyan bilgileri seçmek araştırmayı yanlı yapar; bütün kanıtlar değerlendirilmelidir.",
 "Hayal ederek yazmak kanıta dayanmaz; müzedeki kaynaklar kullanılmamış olur."],
"Müze, bir araştırma için çok değerli kaynaklar sunar: eski makineler, ürünler ve o fabrikada çalışmış bir kişinin anlattıkları. Sude bunları inceleyip not almalı, rehberle görüşmeli ve aktarılanları müzenin belgeleriyle karşılaştırarak doğrulamalıdır. Böylece bilgiler hem ayrıntılı hem de güvenilir olur.","P24")
# 29
CIZ["P25"]=ikieksen(["1. yıl","2. yıl","3. yıl","4. yıl","5. yıl","6. yıl"],[2,3,5,6,8,9],[1,1,3,4,5,7],"Ar-Ge harcaması (milyon TL)","Yeni ürün sayısı","Yıl")
q("veri_grafik","grafikli","orta",
"Barış, yerli bir deterjan şirketinin altı yıllık Ar-Ge harcamasını ve her yıl piyasaya sürdüğü yeni ürün sayısını temsilî değerlerle aynı grafikte gösteriyor.\n\n**Grafikteki verilere dayanarak hangisi söylenebilir?**",
["Ar-Ge harcaması arttıkça şirketin piyasaya sürdüğü yeni ürün sayısı da genel olarak artmıştır.",
 "Ar-Ge harcaması her yıl iki katına çıkmıştır.",
 "Yeni ürün sayısı ilk iki yılda azalmıştır.",
 "Ar-Ge harcaması 10 milyon TL'ye ulaştığında yeni ürün sayısı kesinlikle 10 olur."],
[None,"Harcama 2'den 3'e, 3'ten 5'e yükselmiştir; her yıl iki katına çıkmamıştır.",
 "Yeni ürün sayısı 1. ve 2. yılda 1'dir; azalmamış, aynı kalmıştır.",
 "Grafik 9 milyon TL'den sonrasını göstermez; ayrıca ürün sayısı harcamayla tam orantılı değişmemiştir."],
"Sütunlar Ar-Ge harcamasının 2'den 9 milyon TL'ye çıktığını, çizgi de yeni ürün sayısının 1'den 7'ye yükseldiğini göstermektedir. İki değer birlikte artma eğilimindedir. Ancak grafikteki veriler gelecekteki bir değeri kesin olarak tahmin etmeye yetmez; ürün sayısı başka etkenlere de bağlı olabilir.","P25")
# 30
CIZ["P26"]=tablo(["Kumaş","Boya türü","10 yıkamadan sonra\nrenk puanı"],
 [["Pamuk","Kök boya","3"],["Pamuk","Sentetik boya","5"],["Yün","Kök boya","4"],["Yün","Sentetik boya","5"]],gen=(5.0,2.2))
q("deney_yorumlama","tablolu","orta",
"Melis, dört özdeş kumaş parçasından ikisi pamuk, ikisi yün olacak biçimde kök boya ve sentetik boyayla boyuyor. Kumaşları aynı koşullarda 10 kez yıkadıktan sonra renklerini 1-5 arasında puanlıyor (5: hiç solmamış, 1: çok solmuş).\n\n**Tablodaki sonuçlara göre hangi yorum doğrudur?**",
["Her iki kumaşta da sentetik boya, kök boyaya göre daha az solmuştur.",
 "Kök boya yünde, pamukta olduğundan daha çok solmuştur.",
 "Sentetik boyalı kumaşlar, kök boyalılardan daha çok solmuştur.",
 "Kumaşın türü, kök boyanın solmasını hiç etkilememiştir."],
[None,"Kök boyalı yünün puanı 4, kök boyalı pamuğun puanı 3'tür; yün daha az solmuştur.",
 "Sentetik boyalı kumaşların puanı 5'tir; hiç solmamışlardır.",
 "Kök boyada pamuk 3, yün 4 puan almıştır; kumaş türü sonucu etkilemiştir."],
"Pamukta sentetik boya 5, kök boya 3; yünde sentetik boya 5, kök boya 4 puan almıştır. İki kumaşta da sentetik boya daha az solmuştur. Kök boyalı kumaşlar karşılaştırıldığında yün pamuktan daha az solmuştur; yani kumaşın türü de kök boyanın solmasını etkilemiştir.","P26")
# 31
q("hipotez_sinama","bağlam","orta",
"Onur, \"Kimya endüstrisinin gelişmesi, ülkemizin bazı kimyasal ürünlerde dışa bağımlılığını azaltmıştır.\" hipotezini sınamak istiyor.\n\n**Onur'un hipotezini sınamak için toplaması en uygun veri hangisidir?**",
["Belirli kimyasal ürünlerin yıllara göre yurt içi üretim ve ithalat miktarları",
 "Ülkemizdeki ilk kimya fabrikasının hangi yıl kurulduğu",
 "Bir deterjanın bugünkü market fiyatı",
 "Kimya fabrikalarının kaç işçi çalıştırdığının illere göre dağılımı"],
[None,"Tek bir kuruluş yılı, bağımlılığın zaman içinde nasıl değiştiğini göstermez.",
 "Bugünkü fiyat, ürünün yurt içinde mi üretildiğini yoksa ithal mi edildiğini göstermez.",
 "İşçi sayısının illere dağılımı ithalatla ilgili bilgi vermez."],
"Dışa bağımlılık, bir ürünün ne kadarının yurt dışından alındığıyla ölçülür. Hipotezi sınamak için aynı ürünlerin yıllar içindeki yurt içi üretim ve ithalat miktarları karşılaştırılmalıdır. Yurt içi üretim artarken ithalatın payı azalıyorsa hipotez desteklenir.")
# 32
q("varsayim","uzun şıklı","zor",
"Bir ülke, plastik ürün fabrikalarında kullandığı ham maddenin tamamını tek bir ülkeden ithal ediyor. Bir gün o ülkedeki üretim tesislerinde uzun süren bir arıza çıkıyor ve ham madde gönderimi aylarca duruyor.\n\n**Bu durum gerçekleşseydi ham maddeyi ithal eden ülkede ne olması beklenirdi?**",
["Plastik ürün fabrikaları ham madde bulmakta zorlanır, üretim azalır ve plastik ürünlerin fiyatı yükselebilirdi.",
 "Ham madde gelmediği için ülkedeki plastik ürünlerin fiyatı hemen düşerdi.",
 "Plastik ürün fabrikaları hiçbir şekilde etkilenmez, üretime aynı hızla devam ederdi.",
 "Ülke, ham maddeyi ithal ettiği için o ülkeye karşı hiçbir zaman dış ticaret açığı vermezdi."],
[None,"Ürün azaldığında ve üretim maliyeti arttığında fiyatlar düşmez, genellikle yükselir.",
 "Ham maddenin tamamı ithal edildiği için gönderim durunca fabrikalar doğrudan etkilenir.",
 "İthalat, ülkeden para çıkışı demektir; dış ticaret açığını büyütebilir, önlemez."],
"Ham maddenin tamamı tek bir ülkeden alındığı için gönderim durunca fabrikalar üretimde kullanacak ham madde bulamaz. Üretim azalır, ürün sıkıntısı yaşanır ve fiyatlar yükselebilir. Bu örnek, ham maddeyi yurt içinde üretmenin ve tedarikçileri çeşitlendirmenin dışa bağımlılık riskini azaltmak için neden önemli olduğunu gösterir.")
# 33
q("neden_sonuc","bağlam","kolay",
"1934'te uygulanmaya başlanan Birinci Beş Yıllık Sanayi Planı ile dokuma, kâğıt, cam ve kimya gibi alanlarda yeni fabrikaların kurulması planlandı. O yıllarda bu ürünlerin önemli bir bölümü yurt dışından alınıyordu.\n\n**Bu planla fabrikalar kurulmasının en önemli nedeni hangisidir?**",
["Temel ihtiyaç ürünlerini yurt içinde üreterek yurt dışından alımı azaltmak",
 "Ülkedeki bütün tarım alanlarını fabrikaya dönüştürmek",
 "Yurt dışından alınan ürünlerin sayısını artırmak",
 "Kimya ürünlerinin kullanımını tamamen yasaklamak"],
[None,"Fabrikalar tarımın yerini almak için değil, ihtiyaç duyulan ürünleri üretmek için kurulmuştur.",
 "Plan, yurt dışından alımı artırmayı değil azaltmayı amaçlamıştır.",
 "Fabrikalar kimya ürünlerini yasaklamak için değil, üretmek için kurulmuştur."],
"Cumhuriyetin ilk yıllarında dokuma, kâğıt ve cam gibi temel ürünlerin önemli bir bölümü ithal ediliyordu. Birinci Beş Yıllık Sanayi Planı, bu ürünleri yurt içinde üretecek fabrikalar kurarak ithalatı azaltmayı ve sanayiyi geliştirmeyi amaçladı. 1936'da İzmit'te kâğıt fabrikasının açılması bu planın sonuçlarındandır.")
# 34
q("olumsuz_kok","bağlam","kolay",
"Bir sınıfta \"ithalat\" ve \"ihracat\" kavramları örneklerle tartışılıyor. Öğretmen, ihracatın bir ülkenin yurt dışına ürün satması olduğunu hatırlatıyor.\n\n**Aşağıdakilerden hangisi bir ihracat örneği <u>değildir</u>?**",
["Bir rafinerinin yurt dışından ham petrol satın alması",
 "Yerli bir boya şirketinin ürettiği boyaları Almanya'daki bir şirkete satması",
 "Bor ürünlerinin gemilerle Çin'e satılması",
 "Bir cam fabrikasının şişelerini Avrupa'daki bir firmaya satması"],
[None,"Yurt içinde üretilen boyanın yurt dışına satılması ihracattır.",
 "Bor ürünlerinin yurt dışına satılması ihracattır.",
 "Cam şişelerin yurt dışındaki bir firmaya satılması ihracattır."],
"İhracat, bir ülkenin ürettiği ürünleri başka ülkelere satmasıdır. Boya, bor ürünleri ve cam şişelerin yurt dışına satılması ihracattır. Rafinerinin yurt dışından ham petrol satın alması ise ülkeye ürün girişidir; bu bir ithalat örneğidir.")
# 35
q("gorus_degerlendirme","bağlam","zor",
"Ada ile Toprak, ülkemizin kimya endüstrisindeki dış ticareti tartışıyor.\n\nAda: \"İthalat her zaman zararlıdır. Hiçbir ham maddeyi yurt dışından almamalıyız.\"\nToprak: \"Yurt içinde bulunmayan ya da yeterince üretilemeyen ham maddeleri almak gerekebilir. Önemli olan, bu ham maddeleri işleyip daha değerli ürünler olarak satabilmek ve bağımlılığı zamanla azaltmaktır.\"\n\n**Bu iki öğrencinin görüşleri için yapılan değerlendirmelerden hangisi en uygundur?**",
["Toprak'ın görüşü daha uygundur; ithal ham maddeyi işleyip ihraç etmek ülkeye katma değer kazandırabilir.",
 "Ada'nın görüşü daha uygundur; ham petrol gibi ham maddelerin tamamı yurt içinde zaten yeterince üretilmektedir.",
 "İki görüş de yanlıştır; bir ülke ithal ettiği ham maddeyi işleyip yeniden satamaz.",
 "İki görüş de aynı şeyi söylemektedir; ikisi de ithalatın tamamen durdurulmasını istemektedir."],
[None,"Ülkemiz ham petrol ihtiyacının büyük bölümünü ithal eder; yurt içi üretim yeterli değildir.",
 "İthal ham petrol rafinerilerde işlenip akaryakıt ve plastik ham maddesi gibi ürünlere dönüştürülür; bu ürünlerin bir kısmı ihraç edilir.",
 "Toprak ithalatın durdurulmasını değil, işlenerek değer kazandırılmasını ve bağımlılığın azaltılmasını savunmaktadır."],
"Ham petrol gibi bazı ham maddeler ülkemizde yeterince bulunmadığı için ithal edilmek zorundadır. Bu ham maddeler rafineri ve petrokimya tesislerinde işlenerek daha değerli ürünlere dönüştürülür; bir kısmı yurt dışına satılır. Bu yüzden Toprak'ın görüşü daha uygundur. Ada'nın \"hiç ithalat yapılmamalı\" görüşü, yurt içinde bulunmayan ham maddeler düşünüldüğünde gerçekçi değildir.")
# 36
CIZ["P27"]=gr([([1970,1980,1990,2000,2010,2020],[35,20,15,10,8,7])],[1970,1980,1990,2000,2010,2020],list(range(0,41,10)),
 xl="Yıl",yl="Yurt içi üretimle\nkarşılanan pay (%)",gen=(5.2,3.0))
q("veri_grafik","grafikli","zor",
"Asım Bey, öğrencilerine ülkemizin ham petrol ihtiyacının ne kadarının yurt içindeki kuyulardan karşılandığını gösteren temsilî bir çizgi grafiği sunuyor.\n\n**Çizgi grafiğindeki verilerle desteklenen yargı hangisidir?**",
["Ham petrolde yurt dışına bağımlılık yıllar içinde artmıştır.",
 "Yurt içinde çıkarılan ham petrol miktarı her on yılda azalmıştır.",
 "2020'de ülkemizde hiç ham petrol çıkarılmamıştır.",
 "1970'te ham petrol ihtiyacının tamamı yurt içinden karşılanmıştır."],
[None,"Grafik miktarı değil payı gösterir; çıkarılan petrol aynı kalsa bile tüketim artarsa pay düşer.",
 "2020'de pay %7'dir; az da olsa yurt içinde ham petrol çıkarılmıştır.",
 "1970'te yurt içi üretimin payı %35'tir; ihtiyacın büyük bölümü yine ithal edilmiştir."],
"Grafikte yurt içi üretimle karşılanan pay %35'ten %7'ye düşmüştür; geri kalan pay ithalatla karşılandığına göre ham petrolde dışa bağımlılık artmıştır. Grafik bir oranı gösterdiği için yurt içinde çıkarılan petrol miktarının azaldığı söylenemez; tüketim hızla arttığında üretim aynı kalsa da pay düşer. B seçeneği oran ile miktarı karıştıranları yanıltır.","P27")
# 37
GEM["P28"]=("""One panel: a traditional olive-oil soap workshop in an old stone building in a western Anatolian coastal town. In the centre a huge metal cauldron over a fire; two workers stir the hot soap mixture with long wooden paddles. In the foreground the hot liquid soap has been poured into a large shallow wooden frame on the floor to harden, and a worker cuts the hardened greenish-cream soap into bars by hand with a long knife. Freshly cut soap bars are stacked in tall hollow towers to dry. Large clay jars of olive oil stand along the wall, and olive trees are visible through an open door. Only hand tools, no machines. No text, no numbers, no logos.""",[])
q("hata_bulma","görselli","kolay",
"Eylül, Ayvalık'taki eski bir sabunhaneyi canlandıran fotoğrafın altına üç açıklama yazıyor:\n\nI. Sabunun ham maddesi olarak zeytinyağı kullanılmaktadır.\nII. Sıcak sabun karışımı kalıplarda katılaştırılıp kesilmektedir.\nIII. Üretim tamamen makinelerle yapılmakta, el emeği kullanılmamaktadır.\n\n**Eylül'ün açıklamalarındaki hata ve düzeltmesi hangisidir?**",
["III hatalıdır; fotoğrafta sabun, basit araçlar ve el emeğiyle üretilmektedir.",
 "I hatalıdır; fotoğraftaki sabunun ham maddesi ham petroldür.",
 "II hatalıdır; sabun kalıba dökülmeden önce kesilmektedir.",
 "III hatalıdır; fotoğrafta sabun değil, deterjan üretilmektedir."],
[None,"Duvar dibindeki küplerde zeytinyağı vardır ve zeytin ağaçları görülmektedir; I doğrudur.",
 "Fotoğrafta sabun önce kalıba dökülüp katılaşmakta, sonra elle kesilmektedir; II doğrudur.",
 "Hata doğru yerde aranmış ama düzeltme yanlıştır; kesilip kurutulan kalıplar sabundur."],
"Fotoğrafta işçiler kazandaki karışımı küreklerle karıştırmakta, sabunu kalıba döküp bıçakla elle kesmektedir; makine yoktur. Bu yüzden III hatalıdır. Ham madde olarak zeytinyağı kullanıldığı (I) ve sabunun kalıplarda katılaştırılıp kesildiği (II) doğrudur. Osmanlı döneminde zeytinyağının bol olduğu bölgelerde bu tür sabunhaneler yaygındı.","P28")
# 38
q("hata_bulma","bağlam","zor",
"Alp, \"Ülkemizde kimya endüstrisi 1950'den sonra nasıl gelişti?\" sorusunu araştırırken şu adımları izliyor:\n\n1. adım: Araştırma sorusunu yazdı.\n2. adım: Bir boya fabrikasının 1950-2000 yılları arasında üretiminin arttığını gösteren raporunu buldu.\n3. adım: \"Ülkemizdeki bütün kimya fabrikalarının üretimi bu dönemde arttı.\" sonucunu yazdı.\n4. adım: Kullandığı raporu kaynakçasına ekledi.\n\n**Alp'in hangi adımında hata vardır?**",
["3. adımda; tek bir fabrikanın verisinden bütün fabrikalar için genelleme yapılamaz.",
 "1. adımda; araştırmaya bir soru yazarak başlanmaz.",
 "2. adımda; fabrikaların kendi raporları hiçbir zaman kaynak olarak kullanılamaz.",
 "4. adımda; kullanılan kaynakların kaynakçaya yazılmasına gerek yoktur."],
[None,"Araştırmaya açık bir soru belirleyerek başlamak doğru bir adımdır.",
 "Fabrikanın kendi üretim raporu o fabrika hakkında kullanılabilir bir kaynaktır; sorun bu verinin genellenmesidir.",
 "Kaynakça yazmak, bilginin nereden alındığını gösterdiği için gerekli ve doğru bir adımdır."],
"Alp'in 3. adımında hata vardır: Tek bir boya fabrikasının üretiminin artması, ülkedeki bütün kimya fabrikalarının üretiminin arttığını kanıtlamaz. Böyle bir sonuç için farklı fabrikalardan ya da ülke genelinden toplu veriler gerekir. Diğer adımlar bir araştırmada izlenmesi gereken doğru adımlardır.")
# 39
CIZ["P29"]=kartlar(["Sivil toplum kuruluşları, devlet adına kimya fabrikaları kurup işletir.",
 "Bir çevre derneği, fabrika atıklarıyla ilgili halkı bilgilendirip kampanya yapabilir.",
 "Kimya alanındaki dernekler, öğrenciler ve kimyacılar için eğitim ve bilimsel toplantılar düzenleyebilir."],
 et=["Poyraz:","Nil:","Beren:"],sutun=3,w=20,gen=(6.6,1.7),fc="#fff3e0",ec="#ef6c00")
q("gorus_degerlendirme","görselli","orta",
"Bir sınıf, kimya endüstrisinde sivil toplum kuruluşlarının (STK) rolünü tartışıyor. Üç öğrencinin görüşü konuşma kartlarında verilmiştir.\n\n**Konuşma kartlarındaki görüşlerden hangileri doğrudur?**",
["Nil ve Beren","Poyraz ve Nil","Yalnız Beren","Poyraz, Nil ve Beren"],
[None,"Poyraz yanılmaktadır; STK'lar devlet adına fabrika işletmez, gönüllülük esasıyla çalışır.",
 "Nil'in görüşü de doğrudur; çevre dernekleri halkı bilgilendirip kampanya yapabilir.",
 "Poyraz'ın görüşü yanlıştır; fabrika kurup işletmek STK'ların görevi değildir."],
"STK'lar devletten bağımsız, gönüllülük esasıyla çalışan dernek ve vakıflardır. Fabrika kurup işletmek resmî kurumların ya da özel şirketlerin işidir; Poyraz yanılmaktadır. Çevre dernekleri kirlilikle ilgili halkı bilgilendirip kampanya yapabilir (Nil), kimya alanındaki dernekler eğitim ve bilimsel toplantılar düzenleyebilir (Beren).","P29")
# 40
CIZ["P30"]=tablo(["Ürün","Yurt içi üretim","Dış ticaret"],
 [["Ham petrol","İhtiyacın küçük bölümü","Çoğunlukla ithal"],["Bor ürünleri","İhtiyaçtan çok fazla","İhraç"],
  ["Plastik ham maddesi","İhtiyacın bir bölümü","Çoğunlukla ithal"],["Cam şişe","İhtiyaçtan fazla","İhraç"]],gen=(5.8,2.3))
q("oncullu","öncüllü","orta",
"Batu, bazı ürünlerin yurt içi üretimini ve dış ticaret durumunu tabloya geçirdikten sonra üç çıkarım yapıyor:\n\nI. İhtiyaçtan fazla üretilen ürünler ihraç edilmektedir.\nII. Yurt içi üretimin ihtiyacı karşılamadığı ürünler ithal edilmektedir.\nIII. Bir ürünün ithal edilmesi, o ürünün ülkede hiç üretilmediğini gösterir.\n\n**Tablodaki bilgilere göre Batu'nun çıkarımlarından hangileri doğrudur?**",
ONC,["II de doğrudur; ham petrol ve plastik ham maddesi yurt içi üretim yetmediği için ithal edilmektedir.",
 None,
 "III yanlıştır; ham petrol ve plastik ham maddesi hem üretilmekte hem ithal edilmektedir.",
 "I de doğrudur, III ise yanlıştır; bor ürünleri ve cam şişe ihtiyaçtan fazla üretildiği için ihraç edilmektedir."],
"Tabloda ihtiyaçtan fazla üretilen bor ürünleri ve cam şişe ihraç edilmektedir (I doğru). Yurt içi üretimi ihtiyacın yalnız bir bölümünü karşılayan ham petrol ve plastik ham maddesi ithal edilmektedir (II doğru). Bu ürünler ülkede az da olsa üretildiği hâlde ithal edilmektedir; bu yüzden III yanlıştır.","P30",sira=True,dogru="I ve II")
# 41
q("oncullu","öncüllü","zor",
"Bir müzede, 1890'lı yıllardan kalma bir atölyenin defterini canlandıran şu temsilî kayıtlar sergileniyor:\n\n• Çevre köylerden 8 ton zeytinyağı alındı.\n• Kazan için 5 araba odun alındı.\n• Fransa'ya giden gemiye 3 ton kalıp yüklendi, 5 ton kalıp yurt içindeki tüccarlara satıldı.\n\nZiyaretçiler üç çıkarım yapıyor:\n\nI. Atölyenin ana ham maddesi yakın çevreden sağlanan doğal bir üründür.\nII. Atölyenin ürünlerinin bir bölümü ihraç edilmiştir.\nIII. O yıllarda ülkemizdeki sabun üretiminin tamamı bu atölyede yapılmıştır.\n\n**Kayıtlara göre çıkarımlardan hangileri yapılabilir?**",
ONC,
["II gözden kaçırılmıştır; Fransa'ya giden gemiye yüklenen 3 ton ürün yurt dışına satılmıştır.",None,
 "III yapılamaz; defter tek bir atölyenin kaydıdır, ülkedeki öteki atölyeler hakkında bilgi vermez.",
 "I de yapılabilir; zeytinyağı çevre köylerden alınmıştır. III ise tek atölyeden yapılan bir genellemedir."],
"Zeytinyağı ve kalıp hâlindeki ürün, atölyenin sabunhane olduğunu gösterir. Zeytinyağı doğal bir üründür ve çevre köylerden alınmıştır (I). Ürünün 3 tonu Fransa'ya gönderilmiştir; bu bir ihracattır (II). Tek bir atölyenin defterinden bütün ülkenin üretimi hakkında sonuç çıkarılamaz (III yapılamaz).",sira=True,dogru="I ve II",kurgu="KG18")
# 42
q("karar","bağlam","zor",
"Bir ülke, ilaç üretiminde kullandığı etken maddelerin çoğunu yurt dışından almaktadır. Ülkenin uzmanları, bu bağımlılığı uzun vadede azaltmak için çözüm arıyor.\n\n**Uzmanların önerebileceği en uygun çözüm hangisidir?**",
["Üniversite ve şirketlerin ortak Ar-Ge projelerini destekleyip etken madde üreten tesisler kurmak",
 "Etken maddeleri tek ülke yerine birkaç farklı ülkeden satın almaya devam etmek",
 "Etken madde yerine hazır ilaçların tamamını yurt dışından almak",
 "Etken madde ithalatını hemen durdurup yurt içinde ilaç üretimini bırakmak"],
[None,"Satın alınan ülke sayısı artsa da etken maddeler yine yurt dışından gelir; bağımlılık sürer.",
 "Hazır ilaç almak bağımlılığı azaltmaz, tersine artırır.",
 "İthalat hemen durdurulursa ilaç üretilemez; bu, hastaların ilaca ulaşmasını engeller."],
"Dışa bağımlılığı uzun vadede azaltmanın yolu, ithal edilen maddeyi yurt içinde üretebilecek bilgi ve tesislere sahip olmaktır. Üniversiteler ve şirketlerin Ar-Ge çalışmaları, etken maddelerin üretim yöntemlerini geliştirir; kurulan tesisler bu maddeleri üretir. B seçeneği riskleri dağıtsa da bağımlılığı ortadan kaldırmaz.")
# 43
GEM["P31"]=("""One panel: materials laid out neatly on a white school lab bench, seen slightly from above. From left to right: two identical clear plastic bottles with screw caps, empty; a large glass jug of water; a bar of plain greenish olive-oil soap with a small kitchen grater and a little pile of grated soap flakes; a plain unlabelled bottle of liquid detergent; a set of measuring spoons; a measuring cylinder; a ruler; a digital stopwatch with a blank screen. No text, no labels, no numbers, no logos.""",[])
q("deney_tasarimi","görselli","orta",
"Irmak, geleneksel zeytinyağı sabunu ile sanayide üretilen deterjanı karşılaştırmak istiyor. \"Kireçli (sert) suda hangisi daha çok köpük oluşturur?\" sorusunu sınamak için fotoğraftaki malzemeleri hazırlıyor.\n\n**Irmak'ın deneyinde bağımlı değişken ve sabit tutulması gereken bir değişken hangi seçenekte doğru verilmiştir?**",
["Bağımlı: Çalkalamadan sonra oluşan köpüğün yüksekliği – Sabit: Şişelerdeki su miktarı",
 "Bağımlı: Temizlik ürününün türü – Sabit: Köpüğün yüksekliği",
 "Bağımlı: Şişelerdeki su miktarı – Sabit: Temizlik ürününün türü",
 "Bağımlı: Çalkalama süresi – Sabit: Köpüğün yüksekliği"],
[None,"Temizlik ürününün türü Irmak'ın değiştirdiği bağımsız değişkendir; köpük yüksekliği ise ölçülecek sonuçtur.",
 "Su miktarı sabit tutulmalıdır; ürün türü ise deneyde değiştirilir.",
 "Çalkalama süresi sabit tutulmalıdır; köpük yüksekliği ölçülen bağımlı değişkendir."],
"Irmak, temizlik ürününün türünü (sabun ya da deterjan) değiştirecektir; bu bağımsız değişkendir. Ölçeceği sonuç, çalkalamadan sonra cetvelle ölçülen köpük yüksekliğidir; bu bağımlı değişkendir. Su miktarı, suyun türü, eklenen ürün miktarı ve çalkalama süresi iki şişede de aynı tutulmalıdır.","P31")
# 44
q("deney_tasarimi","uzun şıklı","zor",
"İzmit'te 1936'da açılan kâğıt fabrikasını araştıran Emre, kâğıt üretiminde nişastanın da kullanıldığını öğreniyor. \"Kâğıt hamuruna eklenen nişasta miktarı, kâğıdın dayanıklılığını etkiler mi?\" sorusunu sınamak için okulda kâğıt yapmayı planlıyor.\n\n**Emre'nin planlarından hangisi bu soruyu sınamak için en uygundur?**",
["Eşit miktarda kâğıt hamuruna 0, 1, 2 ve 3 gram nişasta ekleyip aynı büyüklükte ve kalınlıkta kâğıtlar yapmak; kurutulan kâğıtların yırtılmadan taşıyabildiği en büyük ağırlığı ölçmek",
 "Farklı miktarlardaki kâğıt hamurlarına aynı miktarda nişasta ekleyip yapılan kâğıtların taşıyabildiği en büyük ağırlığı ölçmek",
 "Eşit miktarda kâğıt hamuruna 0, 1, 2 ve 3 gram nişasta ekleyip farklı kalınlıklarda kâğıtlar yapmak ve renklerini karşılaştırmak",
 "Tek bir kâğıt hamuruna 3 gram nişasta ekleyip yapılan kâğıdın taşıyabildiği en büyük ağırlığı ölçmek"],
[None,"Bu planda nişasta miktarı değişmemiş, hamur miktarı değişmiştir; soruya cevap vermez.",
 "Kalınlık da değiştiği için fark nişastaya bağlanamaz; ayrıca renk, dayanıklılığın ölçüsü değildir.",
 "Tek bir kâğıtla karşılaştırma yapılamaz; nişastasız ve farklı miktarda nişastalı kâğıtlar da gerekir."],
"Bağımsız değişken nişasta miktarı, bağımlı değişken kâğıdın dayanıklılığıdır; dayanıklılık, kâğıdın yırtılmadan taşıyabildiği en büyük ağırlıkla ölçülebilir. Kâğıt hamuru miktarı, kâğıdın büyüklüğü ve kalınlığı bütün denemelerde aynı tutulmalıdır. Nişastasız (0 gram) kâğıt da karşılaştırma için gereklidir. Bu koşulların hepsini yalnız A planı sağlar.")
# 45
q("varsayim","bağlam","kolay",
"Ülkemizde petrokimya ürünleri üretmek için 1965'te Petkim kuruldu ve tesisler 1970'lerde plastik ham maddesi üretmeye başladı. Bir öğrenci, \"Bu tesisler hiç kurulmasaydı ne olurdu?\" sorusunu düşünüyor.\n\n**Petrokimya tesisleri hiç kurulmasaydı hangisi beklenirdi?**",
["Plastik ürün fabrikaları ham maddeyi yurt dışından almak zorunda kalırdı.",
 "Ülkemizde plastik ürünlere hiç ihtiyaç duyulmazdı.",
 "Ham petrol ithalatı tamamen sona ererdi.",
 "Plastik ham maddesi yurt içinde daha ucuza ve daha çok üretilirdi."],
[None,"Plastik ürünlere ihtiyaç, tesislerin varlığına bağlı değildir; ihtiyaç sürer.",
 "Rafineriler akaryakıt için de ham petrol işlediğinden ham petrol ithalatı sürerdi.",
 "Tesis olmadan plastik ham maddesi yurt içinde üretilemezdi."],
"Petrokimya tesisleri, ham petrolden elde edilen maddeleri işleyerek plastik ham maddesi üretir. Bu tesisler kurulmasaydı plastik ürün üreten fabrikalar ham maddenin neredeyse tamamını ithal etmek zorunda kalırdı. Bu da dışa bağımlılığı ve dış ticaret açığını artırırdı.")
# 46
CIZ["P32"]=tablo(["Kent","Limanı var mı?","Nüfus","Kimya tesisi sayısı"],
 [["K","Var","Kalabalık","40"],["L","Var","Az","25"],["M","Yok","Kalabalık","22"],["N","Yok","Az","5"]],gen=(5.6,2.2))
q("hipotez_sinama","tablolu","zor",
"Zehra, \"Kimya tesisleri limanı olan kentlerde daha çok kurulur.\" hipotezini sınamak istiyor. Bir ülkenin dört kentine ait temsilî verileri tabloya geçiriyor. Nüfusun da tesis sayısını etkileyebileceğini düşünüyor.\n\n**Zehra, hipotezini sınamak için tablodaki hangi iki kenti karşılaştırmalıdır?**",
["L ile N'yi; iki kentin de nüfusu azdır, yalnız liman durumu farklıdır.",
 "K ile N'yi; tesis sayıları arasındaki fark en büyüktür.",
 "L ile M'yi; tesis sayıları birbirine en yakındır.",
 "K ile L'yi; iki kentte de liman vardır."],
[None,"K ile N'de hem liman hem nüfus farklıdır; farkın hangi etkenden kaynaklandığı anlaşılamaz.",
 "L ile M'de hem liman hem nüfus farklıdır; tesis sayılarının yakın olması karşılaştırmayı geçerli kılmaz.",
 "K ile L'de liman durumu aynıdır; limanın etkisi sınanamaz, yalnız nüfusun etkisi görülür."],
"Bir değişkenin etkisini sınamak için yalnız o değişken farklı, öteki değişkenler aynı olmalıdır. L ile N'nin nüfusu azdır, yalnız L'de liman vardır; L'de 25, N'de 5 tesis bulunması hipotezi destekler. K ile M karşılaştırması da (ikisi de kalabalık) aynı sonucu verir. K ile N'de iki değişken birden farklı olduğu için en büyük fark, liman etkisini tek başına göstermez.","P32")
# 47
CIZ["P33"]=kartlar(["Bilgileri yıllara göre zaman şeridinde düzenlemek",
 "\"Ülkemizde cam üretimi nasıl gelişti?\" sorusunu belirlemek",
 "Ulaştığı sonuçları sınıfa sunmak ve kaynakçayı paylaşmak",
 "Fabrikaların resmî siteleri, müze ve kitaplardan bilgi toplamak"],
 et=["K","L","M","N"],sutun=2,w=26,gen=(6.0,2.2),fc="#f3e5f5",ec="#8e24aa")
q("surec_siralama","görselli","kolay",
"Yaren, bir araştırma ödevinde izleyeceği adımları kartlara yazıyor ama kartları karışık sırayla diziyor.\n\n**Yaren'in kartlarındaki adımların doğru sırası hangisidir?**",
["L – N – K – M","N – L – K – M","L – K – N – M","K – L – N – M"],
[None,"Bilgi toplamaya başlamadan önce neyin araştırılacağı, yani araştırma sorusu belirlenmelidir.",
 "Bilgiler toplanmadan zaman şeridinde düzenlenemez.",
 "Zaman şeridine yerleştirilecek bilgiler henüz toplanmamışken düzenleme yapılamaz."],
"Bir araştırma, cevabı aranacak sorunun belirlenmesiyle başlar (L). Ardından güvenilir kaynaklardan bilgi toplanır (N), bu bilgiler zaman şeridinde düzenlenir (K) ve sonuçlar kaynakçasıyla birlikte sunulur (M).","P33")
# 48
q("model_benzetme","uzun şıklı","zor",
"Kader Hanım, ham petrolün rafineride ve petrokimya tesisinde işlenip plastik ürünlere dönüşmesini, bir ağacın kerestecide tahtaya, marangozda da masaya dönüşmesine benzetiyor.\n\n**Bu benzetmenin uygun olan yönü ile sınırlı kalan yönü hangi seçenekte doğru verilmiştir?**",
["Uygun yönü: Her aşamada ürünün değeri artar. Sınırlı yönü: Ağaç tahtaya dönüşürken yeni madde oluşmaz; petrokimya tesisinde ise kimyasal tepkimelerle plastik gibi yeni maddeler oluşur.",
 "Uygun yönü: Ham madde işlendikçe değeri azalır. Sınırlı yönü: Ağaç yenilenebilir bir kaynaktır, petrol de yenilenebilir bir kaynaktır.",
 "Uygun yönü: İki süreçte de ürünler tek aşamada elde edilir. Sınırlı yönü: Masa yapımında hiç el emeği kullanılmaz.",
 "Uygun yönü: İki süreçte de yalnız fiziksel değişim olur. Sınırlı yönü: Plastik ürünler ağaçtan daha dayanıksızdır."],
[None,"İşlenen ham maddenin değeri azalmaz, artar; ayrıca petrol yenilenebilir bir kaynak değildir.",
 "İki süreç de birden fazla aşamadan oluşmaktadır; benzetme de aşamaları anlatmaktadır.",
 "Petrokimya tesisinde kimyasal tepkimelerle yeni maddeler oluşur; yalnız fiziksel değişim olmaz."],
"Benzetme, ham maddenin aşama aşama işlendikçe daha değerli ürünlere dönüşmesini iyi anlatır. Ancak ağacın tahtaya ve masaya dönüşmesinde maddenin kimliği değişmez, yalnız biçimi değişir. Petrokimya tesisinde ise petrol türevleri kimyasal tepkimelere girerek plastik gibi yeni maddelere dönüşür. Bu yüzden benzetme kimyasal değişimi göstermekte sınırlı kalır.")
# 49
GEM["P34"]=("""Two panels side by side, close-up photographs on a white lab bench, same light, same background. Each panel shows one identical clear plastic bottle, half filled with water, standing upright just after being shaken, with a ruler standing beside it. Panel 1: only a very thin layer of foam on top of the water, and the water is cloudy, with small white flakes and a greyish scum floating on the surface and sticking to the bottle walls. Panel 2: a tall thick layer of white foam fills almost the whole upper half of the bottle; the water below is clear. No text, no labels, no numbers on the ruler, no logos.""",["1","2"])
q("deney_yorumlama","görselli","orta",
"Selim, eşit miktarda kireçli (sert) su bulunan iki özdeş şişeden 1'e bir çay kaşığı rendelenmiş zeytinyağı sabunu, 2'ye bir çay kaşığı sıvı deterjan ekliyor. Şişeleri aynı sürede çalkaladıktan sonra fotoğraflıyor.\n\n**Fotoğraftaki sonuçlara göre hangi yorum doğrudur?**",
["Sert suda deterjan sabundan daha çok köpürmüş, sabun tortu bırakmıştır.",
 "Sabun sert suda deterjandan daha fazla köpük oluşturmuştur.",
 "Deterjan suyun sertliğini artırmış ve suyu bulandırmıştır.",
 "Deney yumuşak suyla yapılsaydı da kesinlikle aynı sonuç elde edilirdi."],
[None,"1 numaralı şişede (sabun) köpük çok azdır; köpük 2'de (deterjan) çok fazladır.",
 "2 numaralı şişede su berraktır; bulanıklık ve tortu sabunlu şişededir.",
 "Deney yalnız sert suyla yapılmıştır; yumuşak sudaki sonuç bu deneyden çıkarılamaz."],
"1 numaralı şişede (sabun) çok az köpük oluşmuş, su bulanmış ve beyaz tortular oluşmuştur. 2 numaralı şişede (deterjan) yüksek bir köpük tabakası vardır ve su berraktır. Bu sonuç, sert suda deterjanın sabundan daha iyi köpürdüğünü gösterir. Sanayide deterjanların geliştirilmesinin bir nedeni de sert sularda daha etkili temizlik yapabilmektir.","P34")
# 50

def _p73(ax):
    ax.axis("off"); t=[0,2,4,6,8]
    for x0,y,l,r,yt in((.08,[3,4,5,7,10],"Kuruma süresi (saat)","#c62828",range(0,13,2)),(.61,[4,6,8,9,9.5],"Dayanma süresi (yıl)","#1565c0",range(0,13,2))):
        a=ax.inset_axes([x0,.18,.38,.78]); a.plot(t,y,"o-",color=r,lw=2); a.set_xticks(t); a.set_yticks(list(yt)); a.set_ylim(0,12); a.grid(alpha=.35)
        a.set_xlabel("Katkı oranı (%)",fontsize=9); a.set_ylabel(l,fontsize=9); a.tick_params(labelsize=9); a.spines[["top","right"]].set_visible(False)
CIZ["P73"]=(_p73,(6.2,2.8))
q("deney_yorumlama","grafikli","zor",
"Yerli bir boya şirketinin Ar-Ge ekibindeki Emre, yeni dış cephe boyasına farklı oranlarda katkı maddesi ekleyip sonuçları iki grafikte topluyor. İhracat yapılacak ülke, boyanın en geç 6 saatte kurumasını ve en az 8 yıl dayanmasını istiyor.\n\n**Emre'nin sonuçlarına göre hangi katkı oranı bu koşulları sağlar?**",
["%2","%4","%6","%8"],
["Yalnız kuruma süresine bakılmıştır; %2 katkılı boya 4 saatte kurur ama 6 yıl dayanır.",None,
 "Yalnız dayanma süresine bakılmıştır; %6 katkılı boya 9 yıl dayanır ama 7 saatte kurur.",
 "En dayanıklı boya seçilmiştir; %8 katkılı boya 10 saatte kurur, süre sınırını aşar."],
"Kuruma süresi en çok 6 saat olmalıdır; bu koşulu %0, %2 ve %4 oranları sağlar. Dayanma süresi en az 8 yıl olmalıdır; bu koşulu %4, %6 ve %8 oranları sağlar. İki koşulu birlikte sağlayan tek oran %4'tür: boya 5 saatte kurur ve 8 yıl dayanır.","P73",sira=True,dogru="%4",kurgu="KG1",islev="Öğrenci kuruma ve dayanma süresi bilgisini yalnız görselden alır.")
# ================================================================ OYSS
# O1
GEM["P36"]=("""One panel: materials laid out neatly on a white school lab bench next to a bright sunny window, seen slightly from above. Items: eight identical small squares of plain white cotton fabric; a small bowl of dry brown onion skins; a beaker of deep orange-brown liquid dye made from onion skins; a small closed jar of bright blue synthetic fabric dye powder (no label); two identical cooking pots; a pair of scissors; clothes pegs; a piece of thick black cardboard; a sunny windowsill in the background. No text, no labels, no numbers, no logos.""",[])
o("deney_tasarimi","orta",
"Kök boya gibi doğal boyaların yerini zamanla fabrikalarda üretilen sentetik boyalar aldı. Damla, \"Güneş ışığı, doğal boyayla ve sentetik boyayla boyanmış kumaşların solmasını farklı etkiler mi?\" sorusunu araştıracak. Kullanabileceği malzemeler fotoğrafta gösterilmiştir.",
[("Damla'nın sorusuna uygun, sınanabilir bir hipotez yazınız.","Güneş ışığında aynı süre bekletildiğinde doğal (soğan kabuğu) boyayla boyanmış kumaş, sentetik boyayla boyanmış kumaştan daha çok solar.",2,
  "Boya türü ile solma arasında ilişki kurup hangi boyanın daha çok solacağını belirtmeyen cevap 1 puan; \"güneş kumaşı soldurur\" gibi boya türünü içermeyen cevap 0 puan."),
 ("Deneyin bağımsız, bağımlı ve sabit tutulması gereken değişkenlerini yazınız.","Bağımsız: boyanın türü (doğal / sentetik). Bağımlı: belirli süre sonra kumaştaki renk solması. Sabit: kumaş türü ve büyüklüğü, boyama süresi, güneşte bekletme süresi ve yeri, yıkama yapılmaması.",3,
  "Bağımsız ve bağımlı değişkeni doğru verip yalnız bir sabit değişken yazan cevap 2 puan; yalnız bağımsız değişkeni doğru veren cevap 1 puan."),
 ("Siyah kartonun deneyde nasıl kullanılacağını, deneyin adımlarıyla birlikte açıklayınız.","1) Kumaşların yarısını doğal, yarısını sentetik boyayla aynı süre boyayıp kurutmak. 2) Her kumaşın yarısını siyah kartonla örtüp pencere önüne aynı süre koymak. 3) Örtülü (güneş görmeyen) ve açık kalan bölümlerin rengini karşılaştırmak; örtülü bölüm başlangıç rengini gösteren kontroldür.",3,
  "Adımları sıralayıp kartonun kontrol amacıyla kullanıldığını belirtmeyen cevap 2 puan; yalnız \"kumaşları güneşe koyarım\" düzeyinde kalan cevap 1 puan.")],"P36")
# O2
CIZ["P37"]=cift(["Plastik ham maddesi","Plastik ürünler"],[("İthalat",[10,2]),("İhracat",[1,6])],"Değer (milyar dolar)",gen=(5.0,3.0),leg="upper center")
o("veri_grafik","orta",
"Bir ülkenin bir yıllık plastik ham maddesi ve plastik ürün (kova, boru, ambalaj gibi) ticareti temsilî değerlerle sütun grafiğinde gösterilmiştir. Bu ülke, ithal ettiği plastik ham maddesinin önemli bir bölümünü kendi fabrikalarında ürüne dönüştürmektedir.",
[("Grafikteki değerleri kullanarak dış ticaret açığı ve dış ticaret fazlası olan ürün gruplarını gösteriniz.","Plastik ham maddesinde açık vardır: ithalat 10, ihracat 1 milyar dolar, açık 9 milyar dolar. Plastik ürünlerde fazla vardır: ihracat 6, ithalat 2 milyar dolar, fazla 4 milyar dolar.",2,
  "İki grubu doğru adlandırıp değer kullanmayan cevap 1 puan."),
 ("Ülkenin ham maddeyi ithal edip ürünü ihraç edebilmesini kimya endüstrisinin işleyişiyle açıklayınız.","Ham madde yurt dışından alınır, ülkedeki fabrikalarda eritilip kalıplanarak kova, boru, ambalaj gibi ürünlere dönüştürülür. İşlenen ürünün değeri ham maddeden fazladır; bu ürünler yurt dışına satılarak ham maddeye ödenen paranın bir kısmı geri kazanılır.",3,
  "İthal edilen ham maddenin işlenip ürüne dönüştürüldüğünü söyleyip katma değere değinmeyen cevap 2 puan; yalnız \"ham madde alıp ürün satar\" diyen cevap 1 puan."),
 ("Ülkenin plastik ham maddesindeki açığı azaltmak için bir öneri yazınız ve gerekçesini belirtiniz.","Yurt içinde yeni petrokimya tesisleri kurmak ya da var olanların kapasitesini artırmak; ham madde yurt içinde üretilirse ithalat azalır. (Plastik geri dönüşümünü artırmak da kabul edilir; geri kazanılan plastik ham madde ihtiyacını azaltır.)",2,
  "Uygun bir öneri yazıp gerekçesini vermeyen cevap 1 puan.")],"P37")
# O3
CIZ["P38"]=zaman([("Osmanlı","Baruthaneler, boyahaneler, sabunhaneler"),("1926","İlk şeker fabrikaları"),("1936","İzmit'te kâğıt fabrikası"),
 ("1955","İlk rafineri (Batman)"),("1965","Petkim kuruldu"),("Günümüz","Ar-Ge merkezleri, ihracat")],gen=(6.8,3.0),w=13,fs=8.8)
o("surec_siralama","orta",
"Bir öğrenci grubu, ülkemizde kimya endüstrisinin gelişimini zaman şeridinde özetlemiştir.",
[("Zaman şeridindeki olayları kullanılan ham maddeye göre iki döneme ayırınız ve her dönemin ham maddelerine örnek veriniz.","Osmanlı döneminden 1936'ya kadar doğal ham maddeler kullanılmıştır: güherçile, bitki kökleri, zeytinyağı, pancar, odun. 1955'ten sonra ham petrol ve petrol türevleri önem kazanmıştır: akaryakıt, plastik ham maddesi.",3,
  "Dönemleri doğru ayırıp yalnız bir dönem için örnek veren cevap 2 puan; dönemleri ayırmadan yalnız birkaç ham madde sayan cevap 1 puan."),
 ("İlk rafinerinin Petkim'den önce kurulmasının mantıklı olduğunu açıklayınız.","Petrokimya tesisleri ham madde olarak ham petrolün rafineride işlenmesiyle elde edilen maddeleri kullanır. Önce ham petrolü işleyen rafinerinin kurulması gerekir.",2,
  "Rafineri ile petrokimya arasındaki ham madde bağını kurmayan, yalnız \"rafineri daha önemlidir\" diyen cevap 0 puan; bağı kurup açıklaması eksik olan cevap 1 puan."),
 ("Zaman şeridinin son kutusuna bakarak kimya endüstrisinin günümüzde hangi yöne geliştiğini bir örnekle açıklayınız.","Günümüzde Ar-Ge çalışmalarıyla yeni ve daha nitelikli ürünler geliştirilmekte, bu ürünler ihraç edilmektedir. Örneğin yerli şirketlerin geliştirdiği boya, ilaç ya da bor ürünleri yurt dışına satılmaktadır.",2,
  "Ar-Ge ya da ihracat yönünü belirtip örnek vermeyen cevap 1 puan.")],"P38")
# O4
GEM["P39"]=("""Three panels side by side, each an aerial view of an empty plot of land marked out for a new factory (the plot shown as a bare, flat, fenced field). Panel 1: dry steppe landscape; a large open-pit white boron mine is visible close by, a railway line runs right next to the plot, no houses nearby. Panel 2: a coastal area; the plot lies right beside a busy seaport with cranes, containers and cargo ships; no mine in sight. Panel 3: the plot lies in the middle of a crowded city, surrounded on all sides by apartment blocks, a school with a playground and busy streets. No text, no numbers, no logos.""",["1","2","3"])
o("karar","zor",
"Bir şirket, bor madeninden çıkan cevheri işleyerek borik asit üretecek bir fabrika kuracaktır. Fabrika için üç arsa önerilmiştir: 1 numaralı arsa bor madenine 15 km uzaklıktadır ve demir yolu bağlantısı vardır; 2 numaralı arsa büyük bir limanın yanındadır ama madene 450 km uzaklıktadır; 3 numaralı arsa kalabalık bir kentin merkezindedir.",
[("Fotoğraflardaki arsalardan fabrika için en uygun olanını seçiniz ve ham madde ile ulaşım bakımından gerekçesini yazınız.","1 numaralı arsa. Fabrikanın ham maddesi olan bor cevheri madene 15 km uzaklıktaki arsaya kısa yoldan ve ucuza taşınır; demir yolu da ürünlerin limana ve kentlere taşınmasını sağlar.",3,
  "Doğru arsayı seçip yalnız ham maddeye ya da yalnız ulaşıma değinen cevap 2 puan; gerekçesiz doğru seçim 1 puan."),
 ("3 numaralı arsanın neden uygun olmadığını çevre ve insan sağlığı açısından açıklayınız.","Kimya fabrikalarında kullanılan maddeler, atıklar ve olası kazalar çevredeki insanlar için risk oluşturur. Konutlar ve okul arasında kurulan bir fabrika bu riskleri artırır; ayrıca kent trafiğinde ham madde taşımak zordur.",2,
  "Yalnız \"kalabalık\" diyerek insan sağlığına ya da çevreye yönelik bir risk belirtmeyen cevap 1 puan."),
 ("Ürünlerin büyük bölümü yurt dışına satılacaksa bu arsanın bir dezavantajını ve bunun nasıl giderilebileceğini yazınız.","Seçilen arsa limandan uzaktır; ürünlerin gemilere ulaşması zaman ve masraf gerektirir. Bu dezavantaj, ürünlerin demir yoluyla limana taşınmasıyla azaltılabilir.",2,
  "Dezavantajı doğru belirtip çözüm önermeyen cevap 1 puan.")],"P39")
# O5
GEM["P40"]=("""One panel: an 18th-century Ottoman gunpowder works (baruthane) beside a calm lake, far outside a city whose domes and minarets are only faintly visible on the distant horizon. Several separate low stone buildings stand far apart from each other with open ground between them. A large wooden water wheel turns beside one building, driving heavy stone grinding wheels inside (visible through a wide doorway). Workers in period clothing carry small wooden barrels; sacks and baskets of whitish crystals, yellow powder and black charcoal stand under a shelter. Soldiers guard the gate. No text, no numbers.""",[])
o("neden_sonuc","orta",
"Osmanlı döneminde baruthanelerde güherçile, kükürt ve odun kömürü belirli oranlarda karıştırılıp öğütülerek barut üretilirdi. Fotoğrafta o döneme ait bir baruthane canlandırılmıştır.",
[("Fotoğraftaki baruthanenin kurulduğu yeri ve binaların yerleşimini inceleyiniz. Baruthanelerin bu biçimde kurulmasının nedenini açıklayınız.","Barut kolayca patlayabilen bir maddedir. Baruthane kentten uzağa kurulmuş, binalar birbirinden ayrı yapılmıştır; böylece bir patlama olduğunda kent halkı ve öteki binalar zarar görmez.",3,
  "Patlama tehlikesini belirtip binaların ayrı yapılmasına ya da kentten uzaklığa değinmeyen cevap 2 puan; yalnız \"güvenlik için\" diyen cevap 1 puan."),
 ("Fotoğraftaki su çarkının üretimde ne işe yaradığını açıklayınız.","Su çarkı, akan suyun hareketinden yararlanarak öğütme taşlarını döndürür. Böylece ham maddeler insan ya da hayvan gücü yerine su gücüyle öğütülür.",2,
  "Çarkın öğütmede kullanıldığını söyleyip enerjinin sudan sağlandığını belirtmeyen cevap 1 puan."),
 ("Baruthanelerde uygulanan bir güvenlik önleminin günümüz kimya fabrikalarında da sürdüğünü bir örnekle açıklayınız.","Günümüzde de tehlikeli madde üreten kimya tesisleri konutlardan uzak sanayi bölgelerine kurulur; depolar birbirinden belirli uzaklıkta yapılır ve tesislerde güvenlik görevlileri bulunur.",2,
  "Günümüzden doğru bir örnek verip baruthanedeki önlemle ilişkilendirmeyen cevap 1 puan.")],"P40")
# O6
GEM["P41"]=("""One panel: materials laid out neatly on a white kitchen-style lab bench, seen slightly from above. Items: three identical stainless-steel pots; a bowl of dry brown onion skins; a bowl of loose black tea leaves; half a red cabbage, partly chopped; nine identical small squares of plain white cotton fabric; a small electric hot plate; a kitchen timer with a blank screen; a measuring jug of water; a pair of tongs; a white paper card showing a row of colour swatches from very light to very dark brown (only colours, no text). No text, no labels, no numbers, no logos.""",[])
o("deney_tasarimi","zor",
"Osmanlı döneminde kumaşlar bitkilerden elde edilen doğal boyalarla boyanırdı. Kaya, \"Soğan kabuğu, siyah çay ve kırmızı lahanadan hangisi pamuklu kumaşı daha koyu renge boyar?\" sorusunu araştıracak. Kullanabileceği malzemeler fotoğrafta gösterilmiştir.",
[("Deneyin bağımsız ve bağımlı değişkenini, sabit tutulması gereken en az üç değişkeni yazınız.","Bağımsız: boyanın elde edildiği bitki. Bağımlı: kumaşın aldığı rengin koyuluğu (renk kartıyla karşılaştırılarak). Sabit: bitki miktarı, su miktarı, kaynatma süresi, kumaşın türü ve büyüklüğü, kumaşın boyada kalma süresi.",3,
  "Bağımsız ve bağımlı değişkeni doğru verip bir ya da iki sabit değişken yazan cevap 2 puan; yalnız bağımsız değişkeni doğru veren cevap 1 puan."),
 ("Fotoğraftaki malzemelerle deneyin adımlarını yazınız. Her bitki için neden üç kumaş parçası kullanılması gerektiğini de belirtiniz.","1) Eşit miktarda soğan kabuğu, çay ve lahanayı eşit miktarda suyla üç tencerede aynı süre kaynatmak. 2) Her tencereye üç kumaş parçası koyup aynı süre bekletmek. 3) Kumaşları çıkarıp kurutmak. 4) Her kumaşın rengini renk kartıyla karşılaştırıp kaydetmek. Üç parça kullanmak, sonucun tekrarlanabilir olup olmadığını görmeyi ve ölçüm hatalarını azaltmayı sağlar.",3,
  "Adımları doğru sıralayıp tekrar (üç parça) gerekçesini vermeyen cevap 2 puan; adımları eşit koşulları belirtmeden sıralayan cevap 1 puan."),
 ("Sonuçları kaydetmek için kullanacağınız tablonun sütun başlıklarını yazınız.","Bitki | 1. kumaşın renk koyuluğu | 2. kumaşın renk koyuluğu | 3. kumaşın renk koyuluğu | Ortalama koyuluk.",2,
  "Bitki ve renk koyuluğu sütunlarını içerip tekrarları ya da ortalamayı göstermeyen tablo 1 puan.")],"P41")
# O7
o("deney_tasarimi","orta",
"Defne'nin sınıfı, \"Mahallemizdeki evlerde kullanılan temizlik ürünlerinin ne kadarı yurt içinde üretilmiştir?\" sorusunu araştıracak. Ürünlerin ambalajlarında üretildiği ülke yazmaktadır.",
[("Bu araştırmada verileri nasıl toplayacağınızı adım adım açıklayınız.","1) Araştırmaya katılacak evleri belirlemek ve ailelerden izin almak. 2) Her evdeki deterjan, sabun, çamaşır suyu gibi temizlik ürünlerinin ambalajlarındaki üretim yerini okumak. 3) Her ürünü yerli ya da ithal olarak kaydetmek. 4) Bütün evlerin verilerini bir araya getirmek.",3,
  "Veri kaynağını (ambalajdaki üretim yeri) belirtip adımları sıralamayan cevap 2 puan; yalnız \"sorarım\" diyen cevap 1 puan."),
 ("Verileri kaydetmek için bir tablo tasarlayınız ve tablonun sütun başlıklarını yazınız.","Ev numarası | Ürünün türü | Üretildiği ülke | Yerli / İthal.",2,
  "Yerli-ithal ayrımını gösteren bir sütun içermeyen tablo 1 puan."),
 ("Sınıf yalnız 5 evden veri toplarsa sonuçlarını bütün ülke için genellemesi doğru olur mu? Açıklayınız.","Doğru olmaz. 5 ev mahallenin, hele bütün ülkenin alışkanlıklarını temsil etmez; daha çok ve farklı bölgelerden evlerle veri toplanmalıdır.",2,
  "\"Doğru olmaz\" deyip örneklemin küçüklüğüne değinmeyen cevap 1 puan.")])
# O8
CIZ["P42"]=pasta(["Plastik ürünler","Boya ve vernik","Temizlik ürünleri","Bor ürünleri","Diğer"],[30,15,15,10,30])
o("veri_grafik","orta",
"Bir yılda ülkemizden ihraç edilen kimya ürünlerinin gruplara göre dağılımı temsilî değerlerle daire grafiğinde gösterilmiştir.",
[("İhracattaki payı en büyük olan ürün grubunu ve boya-vernik ile temizlik ürünlerinin toplam payını yazınız.","En büyük pay %30 ile plastik ürünlere aittir (\"Diğer\" dilimi tek bir ürün grubu değildir). Boya-vernik ile temizlik ürünlerinin payları birlikte %30'dur.",2,
  "İki sorudan yalnız birini doğru cevaplayan cevap 1 puan."),
 ("Plastik ham maddesinin önemli bir bölümü ithal edildiği hâlde plastik ürünlerin ihracatta büyük pay almasını açıklayınız.","İthal edilen ham madde ülkedeki fabrikalarda işlenip kova, boru, ambalaj gibi ürünlere dönüştürülür. Bu ürünlerin değeri ham maddeden fazladır ve yurt dışına satılır.",3,
  "Ham maddenin işlendiğini söyleyip ürünün değer kazanmasına değinmeyen cevap 2 puan; yalnız \"plastik çok üretiliyor\" diyen cevap 1 puan."),
 ("Ülkemiz dünya bor rezervlerinin büyük bölümüne sahiptir. Bor ürünlerinin ihracattaki payını artırmak için bir öneri yazınız.","Bor cevherini ham ya da yarı işlenmiş hâlde satmak yerine Ar-Ge çalışmalarıyla bor içeren ileri ürünler (ör. özel cam, deterjan katkısı, temizlik ürünleri) geliştirip ihraç etmek.",2,
  "Öneri yazıp ileri ürün ya da Ar-Ge vurgusu yapmayan cevap (ör. \"daha çok cevher satmak\") 1 puan.")],"P42")
# O9
CIZ["P43"]=akis(["Ham petrol (ithal)","Rafineri","Petrokimya tesisi","Plastik granül","Plastik ürün fabrikası","Kova, boru (ihraç)"],
 et=["1","2","3","4","5","6"],w=10,fs=8.8,gen=(6.8,1.7))
o("model_benzetme","zor",
"Bir öğrenci, ithal edilen ham petrolün ülkemizde plastik ürünlere dönüşüp ihraç edilmesini akış şemasıyla modellemiştir.",
[("Şemada ülkeye giren ve ülkeden çıkan ürünleri numaralarıyla belirtiniz. Bu iki ürünün değerini karşılaştırınız.","Ülkeye giren ürün 1 (ithal ham petrol), ülkeden çıkan ürün 6'dır (ihraç edilen kova, boru). İşlenmiş ürün olan 6'nın birim değeri ham petrolden çok daha fazladır.",2,
  "Numaraları doğru verip değerleri karşılaştırmayan cevap 1 puan."),
 ("Şemadaki tesislerden biri kapanırsa ülke ne yapmak zorunda kalır? Bir örnekle açıklayınız.","Örneğin petrokimya tesisi (3) kapanırsa plastik granül üretilemez; plastik ürün fabrikaları granülü yurt dışından almak zorunda kalır, ithalat ve dışa bağımlılık artar.",3,
  "Kapanan tesisi ve etkisini doğru söyleyip ithalatın artacağına değinmeyen cevap 2 puan; yalnız \"üretim durur\" diyen cevap 1 puan."),
 ("Bu modelin, ülkenin bütün ham petrolünün plastiğe dönüştüğünü düşündürebileceğini göz önünde bulundurarak modelin bir sınırlılığını yazınız.","Model yalnız plastiğe giden yolu göstermektedir; oysa rafineride işlenen ham petrolün büyük bölümünden benzin, motorin gibi akaryakıtlar elde edilir. Model bu ürünleri ve yurt içinde tüketilen plastik ürünleri göstermez.",2,
  "Akaryakıt gibi başka ürünlerin gösterilmediğini ya da yurt içi tüketimin eksik olduğunu belirtmeyen genel bir eleştiri 1 puan.")],"P43")
# O10
CIZ["P44"]=kartlar(["Kimya fabrikaları çevreyi kirletiyor. Hepsi kapatılmalı, ihtiyaçlarımızı yurt dışından almalıyız.",
 "Kimya endüstrisi ilaçtan boyaya pek çok ürünü üretiyor. Çevre konusunda hiçbir kurala gerek yok.",
 "Fabrikalar çalışmalı ama atıklarını arıtmalı. Devlet denetlemeli, dernekler de izlemeli."],
 et=["Rüzgâr:","Mina:","Kaya:"],sutun=3,w=21,gen=(6.6,1.9),fc="#e8f5e9",ec="#43a047")
o("gorus_degerlendirme","orta",
"Bir sınıfta \"Kimya endüstrisi ve çevre\" konulu bir münazara yapılmaktadır. Üç öğrencinin görüşleri konuşma kartlarında verilmiştir.",
[("Rüzgâr'ın görüşünü dışa bağımlılık açısından değerlendiriniz.","Fabrikalar kapatılıp bütün ürünler yurt dışından alınırsa ithalat ve dışa bağımlılık artar, dış ticaret açığı büyür; fabrikalardaki iş olanakları da kaybolur. Ayrıca kirlilik sorunu üretimin yapıldığı başka bir ülkeye kaymış olur.",3,
  "Dışa bağımlılığın ya da ithalatın artacağını söyleyip ek bir gerekçe vermeyen cevap 2 puan; yalnız \"yanlış\" diyen cevap 0 puan."),
 ("Mina'nın görüşündeki eksikliği bir örnekle açıklayınız.","Kimya endüstrisi önemli ürünler üretir ama kural ve denetim olmazsa atıklar arıtılmadan nehirlere ya da havaya verilebilir; örneğin boya fabrikasının arıtılmamış atık suyu nehirdeki canlıları öldürebilir.",2,
  "Kural gerekliliğini belirtip örnek vermeyen cevap 1 puan."),
 ("Kaya'nın görüşünde resmî kurum, özel kuruluş ve sivil toplum kuruluşunun rollerini belirtiniz.","Özel kuruluş (fabrika) atıklarını arıtır; resmî kurum (bakanlık) kuralları koyar ve denetler; sivil toplum kuruluşu (dernek) gönüllü olarak izler ve halkı bilgilendirir.",3,
  "Üç rolden ikisini doğru eşleştiren cevap 2 puan, yalnız birini doğru eşleştiren cevap 1 puan.")],"P44")
# O11
CIZ["P45"]=tablo(["Şirket","Ar-Ge harcaması\n(milyon TL)","Son 5 yılda\nyeni ürün sayısı","Satışlarda\nihracatın payı (%)"],
 [["A","2","3","10"],["B","5","8","25"],["C","9","15","40"],["D","10","4","12"]],gen=(5.8,2.4))
o("hipotez_sinama","zor",
"Dört yerli kimya şirketine ait temsilî veriler tabloda verilmiştir.",
[("A, B ve C şirketlerinin verilerine dayanarak Ar-Ge harcaması ile ihracat arasındaki ilişkiye yönelik bir hipotez yazınız.","Ar-Ge harcaması fazla olan şirketlerin satışlarında ihracatın payı daha yüksektir. (A: 2 milyon TL – %10, B: 5 – %25, C: 9 – %40.)",2,
  "İlişkiyi doğru kurup tablodaki değerlere dayanmayan cevap 1 puan."),
 ("D şirketinin verileri bu hipotezi destekler mi? Açıklayınız.","Desteklemez. D en fazla Ar-Ge harcaması yapan şirkettir ama ihracat payı yalnız %12'dir ve yeni ürün sayısı da azdır. Ar-Ge harcamasının yeni ürüne dönüşmesi başka etkenlere de bağlı olabilir.",3,
  "\"Desteklemez\" deyip D'nin değerlerini kullanmayan cevap 1 puan; değerleri kullanıp olası bir neden belirtmeyen cevap 2 puan."),
 ("Dört şirketin verileriyle kesin bir genelleme yapılamamasının nedenini yazınız ve hipotezi daha iyi sınamak için ne yapılabileceğini belirtiniz.","Dört şirket az bir örnektir ve şirketler büyüklük, ürün türü gibi başka yönlerden de farklıdır. Daha çok şirketten veri toplanmalı, benzer büyüklükteki şirketler karşılaştırılmalıdır.",2,
  "Örneklemin küçüklüğüne değinip bir öneri yazmayan cevap 1 puan.")],"P45")
# O12
GEM["P46"]=("""Two panels side by side. Panel 1: black-and-white style scene from the 1940s inside a large state-run chemical factory hall: many workers in overalls and caps operate big manual valves and wheels on large tanks, carry sacks on their backs, and check gauges by eye; a foreman writes on a clipboard; crowded, busy, hard manual work. Panel 2: colour photograph of a modern chemical plant control room: three engineers sit in front of large computer screens showing colourful process diagrams (no readable text or numbers) and monitor the whole plant; through a big window behind them the outdoor plant with towers and pipes is visible, with no workers in it. No readable text, no numbers, no logos.""",["1","2"])
o("karsilastirma","orta",
"Cumhuriyetin ilk yıllarında kimya fabrikalarının çoğu devlet eliyle kurulup işletildi. Sonraki yıllarda özel şirketlerin sayısı arttı; Tüpraş ve Petkim gibi büyük kamu kuruluşları da 2000'li yıllarda özelleştirildi. Fotoğraflarda iki farklı döneme ait üretim ortamları canlandırılmıştır.",
[("Fotoğraflardaki iki üretim ortamını çalışanların yaptığı işler bakımından karşılaştırınız.","1'de çok sayıda işçi vanaları elle çevirmekte, çuval taşımakta ve göstergeleri gözle okumaktadır. 2'de az sayıda mühendis bütün tesisi bilgisayar ekranlarından izleyip yönetmektedir.",2,
  "Yalnız bir fotoğraftaki işleri anlatıp karşılaştırma yapmayan cevap 1 puan."),
 ("Üretimde bilgisayar ve otomasyon kullanılmasının kimya endüstrisine iki katkısını yazınız.","Üretim daha hızlı ve daha çok olur; ölçümler daha doğru yapılır, ürün kalitesi aynı kalır; tehlikeli işlerde insanlar daha az risk alır.",2,
  "Yalnız bir katkı yazan cevap 1 puan."),
 ("Cumhuriyetin ilk yıllarında fabrikaların devlet eliyle kurulmasının bir nedenini yazınız.","O yıllarda özel girişimcilerin büyük fabrika kuracak sermayesi ve deneyimi azdı; temel ihtiyaç ürünlerinin yurt içinde üretilmesi için devlet öncülük etmiştir.",3,
  "Sermaye eksikliği ya da temel ihtiyaçların karşılanması gerekçelerinden birini belirtip açıklamayan cevap 2 puan; yalnız \"devlet istedi\" diyen cevap 1 puan.")],"P46")
# O13
CIZ["P47"]=kartlar(["Bir devlet üniversitesinin kimya laboratuvarı","Antibakteriyel boyayı üretecek özel şirket","TSE (Türk Standardları Enstitüsü)",
 "İlgili bakanlık","Tüketici hakları derneği","TÜBİTAK"],et=["1","2","3","4","5","6"],sutun=3,w=19,gen=(6.6,2.0),fc="#e3f2fd",ec="#1565c0")
o("karar","zor",
"Yerli bir şirket, hastane duvarları için mikropların çoğalmasını azaltan antibakteriyel bir boya geliştirip satmak istiyor. Bu süreçte kartlardaki kuruluşlarla çalışılacaktır.",
[("Kartlardaki kuruluşları resmî kurum, özel kuruluş ve sivil toplum kuruluşu olarak sınıflandırınız.","Resmî kurum: 1 (devlet üniversitesi), 3 (TSE), 4 (bakanlık), 6 (TÜBİTAK). Özel kuruluş: 2 (şirket). Sivil toplum kuruluşu: 5 (tüketici hakları derneği).",2,
  "Şirketi ve derneği doğru sınıflandırıp resmî kurumlardan birini eksik ya da yanlış veren cevap 1 puan."),
 ("Boyanın geliştirilmesinden satışına kadar 1, 2, 3 ve 6 numaralı kuruluşların her birinin üstlenebileceği bir görevi yazınız.","1: Boyanın etkisini sınayan bilimsel deneyler yapar. 2: Boyayı üretir, pazarlar. 3: Boyanın uyması gereken standartları belirler ve belgelendirir. 6: Ar-Ge projesine destek verir.",3,
  "Dört kuruluştan üçünün görevini doğru yazan cevap 2 puan, ikisini doğru yazan cevap 1 puan."),
 ("Tüketici hakları derneğinin şirketten bağımsız olmasının neden önemli olduğunu açıklayınız.","Dernek şirketten bağımsız olursa boyanın gerçekten etkili ve zararsız olup olmadığını tarafsız biçimde izleyip halka bildirebilir; şirketin çıkarına göre davranmaz.",2,
  "Tarafsızlığı belirtip halkın bilgilendirilmesine ya da tüketicinin korunmasına değinmeyen cevap 1 puan.")],"P47")
# O14

CIZ["P74"]=tablo(["Yıl","Gübre ihtiyacı (bin ton)","Yurt içi üretim (bin ton)","İthalat (bin ton)"],[["1","500","100","400"],["2","560","200","360"],["3","640","300","340"]],gen=(6.0,2.0))
o("hata_bulma","orta",
"Bir kentte yeni bir gübre fabrikası açılıyor. Yerel gazete, fabrikanın açılışından sonraki üç yılı şöyle özetliyor: \"Gübre üretimimiz üç katına çıktı. Artık gübre ithal etmiyoruz. Çiftçimizin gübre ihtiyacı da azaldı.\" Toprak, haberi temsilî veriler içeren tabloyla karşılaştırıyor.",
[("Haberdeki üç cümleden tabloyla uyuşmayan ikisini belirleyip tablodaki değerlerle düzeltiniz.","\"Artık gübre ithal etmiyoruz\" cümlesi yanlıştır; 3. yılda 340 bin ton gübre ithal edilmiştir. \"İhtiyaç azaldı\" cümlesi de yanlıştır; ihtiyaç 500 bin tondan 640 bin tona çıkmıştır.",3,
  "İki cümleyi belirleyip yalnız birini değerle düzelten cevap 2 puan; yalnız bir cümleyi belirleyip düzelten cevap 1 puan."),
 ("Üretim 200 bin ton arttığı hâlde ithalatın neden yalnız 60 bin ton azaldığını açıklayınız.","Aynı sürede ihtiyaç da 140 bin ton artmıştır. Üretimdeki artışın 140 bin tonu yeni ihtiyacı karşılamış, ithalat ancak kalan 60 bin ton kadar azalmıştır.",2,
  "İhtiyacın arttığını söyleyip değerlerle ilişki kurmayan cevap 1 puan."),
 ("Gazetenin verileri doğrulamak için başvurabileceği iki güvenilir kaynak yazınız.","Resmî istatistik kurumunun dış ticaret verileri, ilgili bakanlığın raporları ya da fabrikanın yayımlanmış üretim raporu. Bu kaynaklarda bilgiyi verenin kim olduğu bellidir ve bilgi denetlenebilir.",2,
  "Yalnız bir uygun kaynak yazan cevap 1 puan.")],"P74")
# O15
o("varsayim","zor",
"Ülkemiz dünya bor rezervlerinin yaklaşık %73'üne sahiptir. Bor; cam, seramik, deterjan ve tarım gibi pek çok alanda kullanılır. Bor ürünleri ülkemizin önemli ihraç ürünleri arasındadır.",
[("Ülkemizde hiç bor yatağı bulunmasaydı bor ürünlerinin ithalatı ve ihracatı nasıl değişirdi? Açıklayınız.","Bor ürünleri ihraç edilemezdi; tersine, cam, seramik ve deterjan fabrikalarının ihtiyacı olan bor yurt dışından ithal edilmek zorunda kalınırdı. Bu da ihracat gelirini azaltır, ithalatı artırırdı.",3,
  "İhracatın biteceğini ya da ithalatın başlayacağını söyleyip ikisini birlikte açıklamayan cevap 2 puan; yalnız \"bor olmazdı\" diyen cevap 0 puan."),
 ("Bu durumda bor kullanan yerli fabrikalar hangi sorunlarla karşılaşabilirdi? İki sorun yazınız.","Ham maddeyi daha pahalıya almak zorunda kalırlardı, üretim maliyeti artardı; satıcı ülkede bir sorun çıkınca ham madde bulamayıp üretimi durdurabilirlerdi.",2,
  "Yalnız bir sorun yazan cevap 1 puan."),
 ("Gerçekte bor yataklarına sahip olan ülkemizin bu kaynaktan daha çok yararlanması için MTA ve TÜBİTAK gibi resmî kurumların yapabileceği birer çalışma yazınız.","MTA yeni bor yataklarını arayıp rezervleri belirleyebilir. TÜBİTAK, bor içeren yeni ürünler geliştirmeye yönelik Ar-Ge projelerini destekleyebilir.",2,
  "Yalnız bir kurumun çalışmasını doğru yazan cevap 1 puan.")])
