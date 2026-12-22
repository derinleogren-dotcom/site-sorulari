KOD="F.8.4.5.4"; AD="Günlük yaşamda meydana gelen hâl değişimleri ile ısı alışverişini ilişkilendirir."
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
def _boru_ok(ax,a,b,c="#555"): ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.8,color=c))
def klima_sema():
    def f(ax):
        ax.set_xlim(0,12); ax.set_ylim(0,6.2); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Rectangle((0,0),6.6,6,fc="#fffde7",ec="#8d6e63",lw=2)); ax.text(3.3,.3,"Oda (içerisi)",ha="center",fontsize=9.5,style="italic")
        ax.add_patch(mp.Rectangle((6.6,0),.35,6,fc="#bcaaa4",ec="#6d4c41")); ax.text(9.6,.3,"Dışarısı",ha="center",fontsize=9.5,style="italic")
        ax.add_patch(mp.FancyBboxPatch((1.0,4.3),3.6,1.0,boxstyle="round,pad=.05",fc="#e3f2fd",ec="#1565c0",lw=1.5))
        ax.text(2.8,4.8,"K: iç ünitedeki borular",ha="center",va="center",fontsize=9.5,weight="bold")
        ax.add_patch(mp.FancyBboxPatch((7.7,1.6),3.6,2.0,boxstyle="round,pad=.05",fc="#ffebee",ec="#c62828",lw=1.5))
        ax.text(9.5,3.0,"L: dış ünitedeki",ha="center",fontsize=9.5,weight="bold"); ax.text(9.5,2.55,"borular",ha="center",fontsize=9.5,weight="bold")
        ax.text(9.5,1.95,"(kompresör burada)",ha="center",fontsize=9)
        ax.plot([4.6,8.3,8.3],[4.6,4.6,3.6],c="#555",lw=2); ax.plot([1.6,1.6,10.8,10.8],[4.3,1.1,1.1,1.6],c="#555",lw=2)
        _boru_ok(ax,(6.2,4.6),(7.4,4.6)); _boru_ok(ax,(9.0,1.1),(5.0,1.1))
        ax.text(5.6,4.0,"gaz hâlinde\nakışkan",ha="center",fontsize=9); ax.text(5.0,1.45,"sıvı hâlinde akışkan",ha="center",fontsize=9)
        for x in (1.6,2.6,3.6): ax.annotate("",(x,3.3),(x,4.2),arrowprops=dict(arrowstyle="-|>",lw=1.2,color="#1e88e5"))
        ax.text(3.6,2.9,"serin hava",fontsize=9,color="#1565c0",ha="center")
        ax.annotate("",(11.9,4.5),(11.3,3.5),arrowprops=dict(arrowstyle="-|>",lw=1.2,color="#e53935")); ax.text(11.2,4.75,"sıcak hava",fontsize=9,color="#c62828",ha="center")
    return (f,(6.0,3.2))
def akis_dikey(adim,et,gen=(4.6,4.6),fc="#e3f2fd"):
    def f(ax):
        n=len(adim); ax.set_xlim(0,10); ax.set_ylim(-.3,n*1.5-.2); ax.axis("off")
        for i,(a,e) in enumerate(zip(adim,et)):
            y=(n-1-i)*1.5+.4
            _kutu(ax,5.4,y,a,fc=fc,fs=9.5,w=38); ax.text(.5,y,e,ha="center",va="center",fontsize=11,weight="bold",bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
            if i<n-1: ax.annotate("",(5.4,y-1.05),(5.4,y-.45),arrowprops=dict(arrowstyle="-|>",lw=1.5,color="#555"))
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
def buzdolabi():
    def f(ax):
        ax.set_xlim(0,10); ax.set_ylim(0,7); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.FancyBboxPatch((1,.3),3.6,6.3,boxstyle="round,pad=.05",fc="#eceff1",ec="#455a64",lw=2))
        ax.add_patch(mp.Rectangle((1.2,4.6),3.2,1.8,fc="#e1f5fe",ec="#0277bd",lw=1.4)); ax.text(2.8,6.05,"Dondurucu bölmesi",ha="center",fontsize=9)
        xs=np.linspace(1.5,4.1,9); ax.plot(xs,[5.0+.35*(i%2) for i in range(9)],c="#0277bd",lw=2); ax.text(2.8,4.75,"K",ha="center",fontsize=11,weight="bold")
        ax.add_patch(mp.Rectangle((1.2,.5),3.2,3.9,fc="#f5f5f5",ec="#90a4ae",lw=1))
        ys=np.linspace(1.4,6.0,10); ax.plot([6.0+.45*(i%2) for i in range(10)],ys,c="#c62828",lw=2); ax.text(6.95,3.8,"L",fontsize=11,weight="bold")
        ax.add_patch(mp.FancyBboxPatch((5.6,.4),1.3,.7,boxstyle="round,pad=.05",fc="#bdbdbd",ec="#424242")); ax.text(6.25,.75,"M",ha="center",va="center",fontsize=10,weight="bold")
        ax.plot([4.1,4.9,4.9,5.6],[5.35,5.35,.75,.75],c="#555",lw=1.5,ls="--"); ax.plot([6.45,6.45],[1.1,1.4],c="#555",lw=1.5,ls="--")
        ax.plot([6.0,5.2,5.2,1.5],[6.0,6.0,5.0,5.0],c="#555",lw=1.5,ls="--")
        ax.text(7.5,6.3,"Buzdolabının arkası",fontsize=9,style="italic")
        for i,t in enumerate(["K: dondurucudaki borular","L: arkadaki borular","M: kompresör"]): ax.text(7.3,2.6-.55*i,t,fontsize=9)
    return (f,(5.2,3.7))

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)

# ===================== TEST =====================
# 1
GEM["P01"]=("""Two panels side by side, a shaded wooden table on a sunny summer terrace, same light. Panel 1: a traditional UNGLAZED reddish-brown porous clay water jug; its outer surface shows clearly darker damp patches and many tiny beads of water seeping out, a small wet ring on the table under it. Panel 2: a clear GLASS carafe of the same size filled with water; its outer surface is completely dry, no droplets, no wet ring. Both filled to the same level. No people, no text, no numbers.""",["1","2"])
q("neden_sonuc","görselli","kolay",
"Ege kıyısındaki bir köyde Güler Teyze, yaz günlerinde suyunu iki farklı kapta saklıyor. İki kabı da aynı sıcaklıktaki suyla doldurup gölgedeki masaya koyuyor.\n\n**Fotoğraftaki kaplardan hangisi suyu daha serin tutar ve bunun nedeni nedir?**",
["1; dış yüzeyine sızan su buharlaşırken kaptan ve içindeki sudan ısı alır.",
 "2; cam, soğukluğu topraktan daha iyi koruyan bir maddedir.",
 "1; toprak kap, içindeki suya soğukluk verir.",
 "2; yüzeyi kuru kaldığı için içindeki su buharlaşamaz ve ısınmaz."],
[None,"Serinliği sağlayan kabın maddesi değil, yüzeyden olan buharlaşmadır; cam sürahinin yüzeyi kuru olduğu için serinleme olmaz.",
 "'Soğukluk verme' diye bir aktarım yoktur; serinleme, suyun buharlaşırken ısı almasıyla olur.",
 "Buharlaşmanın olmaması serinlemeyi önler; cam sürahideki su ortamın sıcaklığına ulaşır."],
"Fotoğrafta 1 numaralı toprak testinin yüzeyi ıslaktır; gözeneklerden sızan su yüzeyde buharlaşmaktadır. Buharlaşma ısı alan bir hâl değişimidir; buharlaşan su gereken ısıyı testiden ve içindeki sudan alır, bu yüzden su serinler. 2 numaralı cam sürahinin yüzeyi kuru olduğu için böyle bir ısı kaybı yoktur. C seçeneği, soğukluğun bir maddeden ötekine 'geçtiğini' düşünen yaygın yanılgıya dayanır.","P01")
# 2
CIZ["P02"]=gr([([0,1,2,3,4,5,6],[30]*7,"Hava (iki yerde de)"),([0,1,2,3,4,5,6],[30,27,25,24,23,23,23],"Odadaki testi"),([0,1,2,3,4,5,6],[30,24,21,19.5,19,19,19],"Rüzgârlı balkondaki testi")],
              list(range(0,7,1)),list(range(10,36,5)),xl="Zaman (saat)",yl="Su sıcaklığı (°C)",gen=(5.4,3.2))
q("veri_grafik","grafikli","kolay",
"Bir çömlek atölyesi, ürettiği özdeş iki toprak testiyi aynı sıcaklıktaki suyla dolduruyor. Testilerden birini kapalı bir odaya, ötekini rüzgâr alan bir balkona koyuyor; iki yerde de hava sıcaklığı 30 °C'dir.\n\n**Grafiğe göre balkondaki testide suyun daha çok soğumasının nedeni nedir?**",
["Rüzgâr, testinin yüzeyindeki suyun buharlaşmasını hızlandırmış ve testiden daha çok ısı alınmıştır.",
 "Balkondaki hava odadakinden daha soğuk olduğu için testi daha çok soğumuştur.",
 "Rüzgâr testinin içindeki suya soğukluk taşımıştır.",
 "Balkondaki testinin gözenekleri daha büyük olduğu için içine hava girmiştir."],
[None,"Grafikte iki yerdeki hava sıcaklığı da 30 °C'dir; fark hava sıcaklığından kaynaklanamaz.",
 "Rüzgâr soğukluk taşımaz; yüzeydeki suyun buharlaşmasını hızlandırarak ısı kaybını artırır.",
 "Testiler özdeştir; fark ortamdaki rüzgârdan kaynaklanır."],
"Grafikte iki testinin bulunduğu yerde hava sıcaklığı aynıdır (30 °C), ama rüzgârlı balkondaki testinin suyu 19 °C'ye, odadakininki 23 °C'ye kadar düşmüştür. Rüzgâr, testinin yüzeyindeki suyun daha hızlı buharlaşmasını sağlar; buharlaşan su gereken ısıyı testiden aldığından daha çok soğuma olur. B seçeneği grafikteki 'Hava' çizgisine bakmayan öğrencinin seçeceği çeldiricidir.","P02")
# 3
GEM["P03"]=("""One panel: a café table on a hot humid summer day. On the left a tall glass of iced lemonade with many ice cubes; the OUTSIDE of this glass is covered with many small water droplets, and a few droplets run down to form a small wet ring on the table. On the right a glass of hot black tea (a little steam rising); the outside of the tea glass is completely dry. Both glasses clearly visible side by side. No people, no text, no numbers.""",["Limonata","Çay"])
q("neden_sonuc","görselli","kolay",
"Sıcak ve nemli bir günde bir kafeye oturan Tolga, masadaki iki bardağın dış yüzeylerinin farklı göründüğünü fark ediyor.\n\n**Fotoğraftaki gözleme göre damlacıklar hangi bardakta oluşmuştur ve bu sırada ısı alışverişi nasıldır?**",
["Limonata bardağında; havadaki su buharı yoğuşurken bardağa ısı verir.",
 "Limonata bardağında; bardaktaki içecek dışarı sızarken havadan ısı alır.",
 "Çay bardağında; çaydan çıkan buhar bardağın dışında yoğuşurken ısı alır.",
 "Limonata bardağında; havadaki su buharı yoğuşurken bardaktan ısı alır."],
[None,"Cam su geçirmez; damlacıklar içecekten değil, havadaki su buharından gelir.",
 "Fotoğrafta çay bardağının dışı kurudur; sıcak yüzeyde yoğuşma olmaz.",
 "Yoğuşma ısı veren bir hâl değişimidir; su buharı yoğuşurken ısı alamaz."],
"Fotoğrafta damlacıklar yalnız buzlu limonata bardağının dışında oluşmuştur. Havadaki su buharı soğuk cama değince yoğuşur ve sıvı hâle geçer; yoğuşma sırasında su buharı cama ısı verir. Sıcak çay bardağının yüzeyi soğuk olmadığı için yoğuşma olmaz. D seçeneği en güçlü çeldiricidir: olay doğru adlandırılmış, ama ısının yönü ters verilmiştir.","P03")
# 4
GEM["P04"]=("""One panel: inside a simple stone fruit cellar at night in winter, lit by a single lantern. Wooden crates full of apples and potatoes stand along the walls. Between the crates, on the floor, stand four open metal buckets full of water; on the surface of the water in each bucket a thin layer of ice has clearly formed (white, cracked ice skin), while the water below is still liquid. Frost on the small window. No people, no text, no numbers.""",[])
q("neden_sonuc","görselli","kolay",
"Erzurum'daki bir çiftçi, kışın en soğuk gecelerinde meyve deposuna fotoğraftaki gibi su dolu kovalar bırakıyor. Sabah depoya girdiğinde kovalardaki değişikliği ve meyvelerin donmadığını görüyor.\n\n**Kovaların meyveleri korumasını sağlayan olay hangi seçenekte doğru açıklanmıştır?**",
["Kovalardaki su donarken çevresine ısı verir ve deponun sıcaklığının hızla düşmesini önler.",
 "Kovalardaki su buharlaşarak depodaki soğuk havayı dışarı taşır.",
 "Kovalardaki su donarken depodaki soğukluğu üzerine çeker.",
 "Kovalardaki su, depodan ısı alarak meyvelerin ısınmasını sağlar."],
[None,"Gece çok soğuk olduğundan kovalarda buharlaşma değil donma gerçekleşmiştir; fotoğrafta su yüzeyinde buz vardır.",
 "'Soğukluk çekme' bilimsel bir açıklama değildir; donan su ısı verir.",
 "Depodan ısı alan su depoyu soğutur; meyveleri ısıtmaz."],
"Fotoğrafta kovalardaki suyun yüzeyinde buz tabakası oluşmuştur; su donmaktadır. Donma ısı veren bir hâl değişimidir: su donarken çevresine ısı verir. Bu ısı, deponun sıcaklığının meyvelerin donacağı değere hızla düşmesini geciktirir. C seçeneği, soğuğun bir şey gibi 'çekildiğini' düşünen öğrencinin seçeceği çeldiricidir.","P04")
# 5
CIZ["P05"]=gr([([0,2,4,6,8,10,12],[4,1,0,0,0,0,0],"Su püskürtülen bahçe"),([0,2,4,6,8,10,12],[4,1,-1,-3,-4,-5,-5],"Su püskürtülmeyen bahçe")],
              list(range(0,13,2)),list(range(-6,7,2)),xl="Gece 20.00'den sonra geçen süre (saat)",yl="Meyve yüzeyi (°C)",gen=(5.4,3.1))
q("karar","grafikli","orta",
"Mersin'deki bir narenciye kooperatifi, soğuk bir gecede iki bahçede meyve yüzeylerinin sıcaklığını ölçüyor. Bahçelerden birinde gece boyunca ağaçlara ince su zerrecikleri püskürtülüyor. Meyveler −2 °C'nin altına inerse zarar görüyor.\n\n**Grafikteki verilere göre kooperatifin üyelerine önermesi gereken uygulama ve gerekçesi hangisidir?**",
["Su püskürtmek; püskürtülen su meyvelerin üzerinde donarken ısı verir ve meyveler 0 °C'de kalır.",
 "Su püskürtmemek; püskürtülen su meyvelerden ısı alarak onları daha çok soğutur.",
 "Su püskürtmek; püskürtülen su buharlaşırken meyvelere ısı verir.",
 "Su püskürtmemek; iki bahçede de meyveler gece boyunca aynı sıcaklıkta kalmıştır."],
[None,"Grafikte su püskürtülmeyen bahçedeki meyveler −5 °C'ye kadar soğumuştur; zarar gören onlardır.",
 "Doğru uygulama seçilmiş ama gerekçe yanlıştır: buharlaşma ısı verir değil, ısı alır.",
 "Grafikte iki çizgi 4. saatten sonra ayrılmaktadır; sıcaklıklar aynı değildir."],
"Grafikte su püskürtülen bahçede meyvelerin sıcaklığı 4. saatten sonra 0 °C'de sabit kalmıştır; püskürtülmeyen bahçede ise −5 °C'ye kadar inmiştir. Meyvelerin üzerindeki su donarken çevresine ısı verir; bu ısı meyvelerin 0 °C'nin altına inmesini önler. C seçeneği en güçlü çeldiricidir: uygulama doğrudur, ama ısıyı veren olay buharlaşma değil donmadır.","P05")
# 6
CIZ["P06"]=tablo(["Düzenek","Termometre haznesi","Vantilatör","Bezi ıslatan sıvı"],[["1","kuru bezle sarılı","kapalı","—"],["2","ıslak bezle sarılı","kapalı","su"],["3","ıslak bezle sarılı","açık","su"],["4","ıslak bezle sarılı","açık","kolonya"],["5","kuru bezle sarılı","açık","—"]],gen=(5.6,2.4))
q("deney_tasarimi","tablolu","orta",
"Bir bilim kampındaki öğrenciler, buharlaşmanın serinletici etkisini incelemek için beş düzenek planlıyor. Bütün termometreler aynı odada ve başlangıçta aynı sıcaklıktadır.\n\n**Rüzgârın, buharlaşmayla oluşan serinlemeye etkisini incelemek için tablodaki hangi iki düzenek karşılaştırılmalıdır?**",
["2 ve 3","1 ve 5","3 ve 4","1 ve 3"],
[None,"1 ve 5'te bez kurudur; buharlaşma olmadığından rüzgârın buharlaşmaya etkisi görülemez.",
 "3 ve 4'te rüzgâr aynıdır; değişen bezi ıslatan sıvıdır.",
 "1 ve 3'te hem bezin ıslaklığı hem rüzgâr değişmiştir; fark hangi değişkene bağlı anlaşılmaz."],
"Rüzgârın etkisini görmek için iki düzenekte de bez aynı sıvıyla ıslatılmış olmalı ve yalnız vantilatörün durumu farklı olmalıdır. Tabloda 2 ve 3. düzeneklerde haznenin ıslak bezle sarılı olduğu ve bezin suyla ıslatıldığı görülür; yalnız 3'te vantilatör açıktır. 1-3 çifti en güçlü çeldiricidir; iki değişken birden değiştiği için sonuç rüzgâra bağlanamaz.","P06")
# 7
CIZ["P07"]=tablo(["Pamuğu ıslatan\nsıvı","5 dk sonra sıcaklık\ndüşüşü (°C)","5 dk sonra pamukta\nkalan sıvı"],[["Su","3","yaklaşık yarısı"],["Kolonya","8","çok az"],["Zeytinyağı","0","tamamı"],["Etil alkol","7","çok az"]],gen=(5.8,2.0))
q("hipotez_sinama","tablolu","zor",
"Burak, \"Hangi sıvı olursa olsun, ıslattığı yüzeyi aynı miktarda serinletir.\" hipotezini sınamak istiyor. Dört özdeş termometrenin haznesine eşit miktarda pamuk sarıyor, pamukları eşit miktarda farklı sıvılarla ıslatıyor ve 5 dakika sonra ölçüm yapıyor.\n\n**Tablodaki sonuçlar Burak'ın hipotezi için ne gösterir?**",
["Hipotezi çürütür; hızlı buharlaşan sıvılar daha çok soğutmuştur.",
 "Hipotezi destekler; sıvıların hepsi termometrenin sıcaklığını düşürmüştür.",
 "Hipotezi çürütür; zeytinyağı termometreyi en çok soğutmuştur.",
 "Hipotezi sınayamaz; sıvıların miktarları farklıdır."],
[None,"Tabloda zeytinyağıyla sıcaklık hiç düşmemiştir; ayrıca düşüşler birbirinden çok farklıdır.",
 "Zeytinyağıyla sıcaklık düşüşü 0 °C'dir; en az soğutan sıvıdır.",
 "Pamuklar eşit miktarda sıvıyla ıslatılmıştır; karşılaştırma adildir."],
"Tabloda sıcaklık düşüşleri sıvıdan sıvıya değişmiştir: kolonya 8 °C, etil alkol 7 °C, su 3 °C, zeytinyağı 0 °C. Pamukta kalan sıvı miktarı, en çok soğutan sıvıların en hızlı buharlaşanlar olduğunu gösterir; zeytinyağı neredeyse hiç buharlaşmamış ve serinletmemiştir. Bu sonuç, serinlemenin buharlaşmadan kaynaklandığını ve sıvıya göre değiştiğini gösterir; hipotez çürütülür.","P07")
# 8
GEM["P08"]=("""Two panels side by side showing the SAME small mountain village street with the same houses, seen from the same viewpoint. Panel 1: a calm grey day while snow is falling; many large snowflakes in the air, fresh snow piling on roofs; villagers walk outside with open jackets and no hats, looking comfortable. Panel 2: a bright sunny day after the snowfall; the snow on the roofs is melting, long icicles dripping water, puddles and slush on the street; villagers wear thick coats, scarves and hats and hug themselves as if cold. No text, no numbers.""",["1","2"])
q("olumsuz_kok","görselli","orta",
"Kars'ın bir köyünde yaşayan Hasan Amca, art arda gelen iki günü torunlarına anlatırken iki fotoğraf gösteriyor.\n\n**Fotoğraflardaki iki günle ilgili aşağıdaki açıklamalardan hangisi <u>yanlıştır</u>?**",
["2. günde eriyen kar çevresine ısı verdiği için hava soğuk hissedilir.",
 "1. günde kar oluşurken su damlacıkları donarak çevreye ısı verir.",
 "2. günde eriyen kar, gereken ısıyı çevresinden alır.",
 "2. günde karın erimesi havanın ısınmasını yavaşlatır."],
[None,"Kar, bulutlardaki su damlacıklarının donmasıyla oluşur; donma ısı verir, bu açıklama doğrudur.",
 "Erime ısı alan bir hâl değişimidir; bu açıklama doğrudur.",
 "Eriyen kar havadan ısı aldığı için hava güneşe rağmen yavaş ısınır; açıklama doğrudur."],
"1 numaralı fotoğrafta kar yağmakta, insanlar rahat görünmektedir; kar oluşurken su donar ve çevresine ısı verir. 2 numaralı fotoğrafta kar erimekte, insanlar üşümektedir; eriyen kar gereken ısıyı çevresinden alır ve havanın ısınmasını yavaşlatır. Bu yüzden 'eriyen kar ısı verir' açıklaması yanlıştır; ısı yönü ters kurulmuştur.","P08")
# 9
q("gorus_degerlendirme","bağlam","orta",
"Çay demlerken elini çaydanlığın ağzından çıkan buhara değdiren Yasemin'in eli kaynar suyun sıçradığı zamandan daha çok yanıyor. Ailesindekiler bunu şöyle yorumluyor:\nEzgi: \"100 °C'deki buhar deriye değip yoğuşurken ayrıca ısı verir; bu yüzden aynı sıcaklıktaki sudan daha çok yakar.\"\nCan: \"Buhar her zaman kaynar sudan çok daha sıcak olduğu için daha çok yakar.\"\nDuru: \"Buhar deriye değince deriden ısı alır; yanık hissi bundan kaynaklanır.\"\n\n**Hangi aile üyesinin yorumu bilimsel olarak doğrudur?**",
["Yalnız Ezgi","Ezgi ve Can","Can ve Duru","Yalnız Duru"],
[None,"Can'ın yorumu yanlıştır; çaydanlıktan çıkan buhar ile kaynayan su aynı sıcaklıktadır.",
 "Can sıcaklık farkını, Duru ise ısının yönünü yanlış açıklamıştır.",
 "Buhar deride yoğuşur ve deriye ısı verir; deriden ısı alsaydı yakmaz, serinletirdi."],
"Kaynayan suyun ağzından çıkan buhar ile kaynayan su aynı sıcaklıktadır. Buhar deriye değdiğinde önce yoğuşur; yoğuşma ısı veren bir hâl değişimi olduğu için deriye ek ısı aktarılır, ardından oluşan sıcak su da deriye ısı vermeyi sürdürür. Bu nedenle buhar yanıkları daha ağırdır; doğru yorum yalnız Ezgi'nindir. Duru'nun yorumu ısı akışının yönünü ters kurduğu için yanlıştır.")
# 10
CIZ["P10"]=gr([([0,2,4,6,8,10],[24]*6,"Kuru hazneli"),([0,2,4,6,8,10],[24,20,18,17,17,17],"Islak bezli hazneli")],list(range(0,11,1)),list(range(10,31,2)),gen=(5.2,3.0))
q("veri_grafik","grafikli","kolay",
"Bir meteoroloji istasyonunda iki özdeş termometre yan yana duruyor. Termometrelerden birinin haznesi kuru, diğerininki ıslak bir bezle sarılıdır.\n\n**Grafiğe göre 8. dakikada iki termometrenin gösterdiği değerler arasındaki fark ve bu farkın nedeni hangisidir?**",
["7 °C; bezdeki su buharlaşırken hazneden ısı alır.","7 °C; bezdeki su hazneye ısı verir.","17 °C; bezdeki su donarak hazneyi soğutur.","24 °C; kuru termometre havadan ısı alır."],
[None,"Fark doğru okunmuş ama ısının yönü ters kurulmuştur; ısı veren bez hazneyi ısıtırdı.",
 "17 °C ıslak bezli termometrenin gösterdiği değerdir, iki değer arasındaki fark değildir; ayrıca odada donma olmaz.",
 "24 °C kuru termometrenin değeridir; iki termometre arasındaki fark sorulmaktadır."],
"Grafikte 8. dakikada kuru hazneli termometre 24 °C, ıslak bezli termometre 17 °C göstermektedir; fark 7 °C'dir. Bezdeki su buharlaşırken gereken ısıyı termometrenin haznesinden alır, bu yüzden ıslak bezli termometre daha düşük bir değer gösterir. B seçeneğini seçen öğrenci farkı doğru hesaplamış ama ısının hazneden bezdeki suya aktığını gözden kaçırmıştır.","P10")
# 11
CIZ["P11"]=tablo(["Bağıl nem\n(%)","Kuru termometre\n(°C)","Islak bezli\ntermometre (°C)"],[["20","30","16"],["40","30","20"],["60","30","24"],["80","30","27"],["100","30","30"]],gen=(5.2,2.3))
q("deney_yorumlama","tablolu","zor",
"Bir üniversitenin iklim laboratuvarında, sıcaklığı 30 °C'de sabit tutulan bir odanın nemi değiştirilerek kuru ve ıslak bezli iki termometrenin değerleri okunuyor.\n\n**Tablodaki ölçümlerden hangi sonuca ulaşılır?**",
["Havadaki nem arttıkça ıslak bezdeki suyun buharlaşmasıyla oluşan soğuma azalır.",
 "Havadaki nem arttıkça buharlaşma hızlanır ve soğuma artar.",
 "Islak bezli termometre her nem değerinde kuru termometreden düşük değer gösterir.",
 "Kuru termometrenin gösterdiği değer nem arttıkça yükselir."],
[None,"Nem arttıkça ıslak bezli termometre kuru termometreye yaklaşmıştır; soğuma artmamış, azalmıştır.",
 "%100 nemde iki termometre de 30 °C göstermektedir; düşük değer gösterme her nemde geçerli değildir.",
 "Kuru termometre bütün ölçümlerde 30 °C göstermektedir; değeri değişmemiştir."],
"Tabloda kuru termometre her ölçümde 30 °C göstermektedir. Islak bezli termometre %20 nemde 16 °C'ye inmiş, nem arttıkça değeri yükselmiş ve %100 nemde kuru termometreyle eşitlenmiştir. Nemli havada buharlaşma yavaşladığından bezden alınan ısı azalır; bu, nemli günlerde terin bizi neden az serinlettiğini de açıklar. C seçeneği tablonun son satırını gözden kaçıran öğrencinin seçeceği çeldiricidir.","P11")
# 12
q("karar","uzun şıklı","orta",
"Bir okulun beden eğitimi öğretmeni, hava sıcaklığının 34 °C ve neminin %85 olduğu bir günde futbol antrenmanı yapacak. Öğrencilerin vücut sıcaklığının aşırı yükselmesini önlemek istiyor.\n\n**Öğretmenin alması gereken en uygun önlem ve gerekçesi hangisidir?**",
["Antrenmanı serin saatlere almak, sık mola verip su içirmek; çünkü nemli havada ter yeterince buharlaşamaz ve vücut az serinler.",
 "Öğrencilere kalın eşofman giydirmek; çünkü çok terlemek vücudu her koşulda daha çok serinletir.",
 "Öğrencilerden terlerini sürekli havluyla silmelerini istemek; çünkü silinen ter vücudu buharlaşan terden daha çok serinletir.",
 "Su molalarını kaldırmak; çünkü içilen su terlemeyi artırıp vücudu ısıtır."],
[None,"Serinleme terin miktarından değil buharlaşmasından kaynaklanır; kalın giysi buharlaşmayı engeller.",
 "Silinen ter buharlaşamaz; terin serinletici etkisi buharlaşırken vücuttan ısı almasından gelir.",
 "Su içmek vücudun terleyebilmesi için gereklidir; su içmemek tehlikelidir."],
"Ter vücudu, deride buharlaşırken vücuttan ısı alarak serinletir. Nemi yüksek havada buharlaşma yavaşlar; ter damlalar hâlinde akar ama vücudu yeterince serinletemez. Bu yüzden en uygun önlem, antrenmanı serin saatlere almak, sık mola verip su içirmektir. C seçeneği, terin silinmesinin serinlettiğini sanan yaygın bir yanılgıya dayanır.")
# 13
CIZ["P13"]=klima_sema()
q("model_benzetme","görselli","orta",
"Bir klima teknisyeni, yaz aylarında odayı serinleten klimanın çalışmasını müşterisine şemayla anlatıyor. Klimadaki akışkan borular içinde dolaşırken hâl değiştirmektedir.\n\n**Şemaya göre akışkan hangi borularda çevresinden ısı alır ve bu sırada hangi hâl değişimi gerçekleşir?**",
["K; buharlaşma","L; yoğuşma","K; yoğuşma","L; buharlaşma"],
[None,"L'de akışkan gazdan sıvıya geçer, yani yoğuşur; yoğuşma ısı verir, bu yüzden dışarıya sıcak hava üflenir.",
 "K'de akışkan sıvı olarak girip gaz olarak çıkar; bu buharlaşmadır, yoğuşma değildir.",
 "L'de akışkan gaz olarak girip sıvı olarak çıkar; bu yoğuşmadır ve ısı verir."],
"Şemada akışkan iç üniteye (K) sıvı hâlinde girer, gaz hâlinde çıkar; yani K'de buharlaşır. Buharlaşma ısı alan bir hâl değişimidir; akışkan odanın havasından ısı alır ve odaya serin hava üflenir. Dış ünitede (L) gaz hâlindeki akışkan yoğuşarak sıvıya döner ve çevresine ısı verir; bu yüzden dışarıya sıcak hava çıkar. C seçeneği, odanın serinlemesini yoğuşmaya bağlayan öğrencinin seçeceği çeldiricidir.","P13")
# 14
GEM["P14"]=("""Two panels side by side at an outdoor swimming pool on a sunny but very windy day (flags and towels on the fence flap strongly in the wind, trees bending). Both panels show the same boy who has just come out of the pool. Panel 1: the boy stands in the wind still dripping wet, water drops on his skin and hair, arms wrapped around himself, shivering, goose bumps. Panel 2: the same boy is wrapped in a large dry towel, hair rubbed dry, standing in the same windy spot, relaxed and smiling. Boy wears swimming shorts. No text, no numbers.""",["1","2"])
q("neden_sonuc","görselli","kolay",
"Rüzgârlı bir günde açık havuzda yüzen Eren'in fotoğraflarını çeken annesi, iki fotoğraftaki farkı oğluna soruyor.\n\n**Eren'in hangi fotoğrafta daha çok üşüdüğü ve bunun nedeni hangi seçenekte doğru verilmiştir?**",
["1; derisindeki su buharlaşırken vücudundan ısı alır.",
 "2; havlu vücudundaki ısıyı emerek onu soğutur.",
 "1; vücudundaki su donarken vücudundan ısı alır.",
 "2; kurulandığı için vücudu havadan ısı alamaz."],
[None,"Havlu suyu uzaklaştırır; buharlaşacak su kalmadığı için vücut daha az ısı kaybeder.",
 "Rüzgârlı ama güneşli bir havada su donmaz; üşümenin nedeni buharlaşmadır.",
 "Kuru vücut buharlaşma yoluyla ısı kaybetmez; 2. fotoğrafta Eren rahattır."],
"1 numaralı fotoğrafta Eren ıslaktır ve rüzgârda durmaktadır. Derisindeki su buharlaşırken gereken ısıyı vücudundan alır; rüzgâr buharlaşmayı hızlandırdığı için ısı kaybı artar ve Eren üşür. Havluyla kurulanınca buharlaşacak su kalmaz. C seçeneği, üşümeyi donmaya bağlayan ve hâl değişimini yanlış adlandıran bir çeldiricidir.","P14")
# 15
CIZ["P15"]=tablo(["Olay","Hâl değişimi","Su ısı alır mı, verir mi?"],[["Terin deride kuruması","buharlaşma","alır"],["Banyo aynasının buğulanması","yoğuşma","alır"],["Göl yüzeyinin donması","donma","verir"],["Dondurmanın erimesi","erime","alır"]],gen=(5.4,2.0))
q("hata_bulma","tablolu","kolay",
"Ödevi için günlük yaşamdan dört olay seçen Ece, her olaydaki hâl değişimini ve ısı alışverişini tabloya yazıyor. Öğretmeni, tablonun bir satırında hata olduğunu söylüyor.\n\n**Ece'nin tablosundaki hangi satır düzeltilmelidir?**",
["Banyo aynasının buğulanması","Terin deride kuruması","Göl yüzeyinin donması","Dondurmanın erimesi"],
[None,"Ter buharlaşırken vücuttan ısı alır; bu satır doğrudur.",
 "Su donarken çevresine ısı verir; bu satır doğrudur.",
 "Dondurma erirken çevreden ısı alır; bu satır doğrudur."],
"Banyo aynasının buğulanması, havadaki su buharının soğuk aynada yoğuşmasıdır. Yoğuşma ısı veren bir hâl değişimidir; Ece bu satıra 'alır' yazmıştır, doğrusu 'verir' olmalıdır. Öteki satırlarda buharlaşma ve erime ısı alan, donma ise ısı veren hâl değişimi olarak doğru eşleştirilmiştir.","P15")
# 16
q("varsayim","bağlam","orta",
"Bir fen öğretmeni öğrencilerine şu düşünce deneyini soruyor: \"Suyun buharlaşırken çevresinden hiç ısı almadığını varsayalım.\"\n\n**Bu varsayım doğru olsaydı aşağıdakilerden hangisi gözlenirdi?**",
["Terlemek vücudu serinletmez, toprak testideki su da çevreden daha serin olmazdı.",
 "Buzlu bardakların dış yüzeyinde hiç damlacık oluşmazdı.",
 "Kış gecelerinde göllerin yüzeyi hiç donmazdı.",
 "Kar yağarken havanın biraz ılıması gözlenmezdi."],
[None,"Damlacıklar yoğuşmayla oluşur; varsayım buharlaşmayla ilgilidir, yoğuşmayı etkilemez.",
 "Donma ısı verme ile ilgilidir; buharlaşmanın ısı alıp almaması donmayı değiştirmez.",
 "Kar yağarken havanın ılıması, kar oluşurken suyun donup ısı vermesine bağlıdır; varsayım bunu değiştirmez."],
"Terin vücudu ve testinin suyu serinletmesi, buharlaşan suyun gereken ısıyı yüzeyden almasından kaynaklanır. Buharlaşma ısı almasaydı bu serinleme ortadan kalkardı. B, C ve D seçenekleri yoğuşma ve donmayla, yani ısı veren hâl değişimleriyle ilgilidir; varsayım bu olayları doğrudan değiştirmez.")
# 17
CIZ["P17"]=termometreler([(12,"1"),(25,"2")],0,40,1,5,gen=(3.0,3.6))
q("karsilastirma","görselli","orta",
"Bir pastanede, 30 °C'deki eşit miktarda meyve suyu iki özdeş bardağa konuyor. 1. bardağa 0 °C'deki 50 g buz, 2. bardağa 0 °C'deki 50 g su ekleniyor. 10 dakika sonra bardaklardaki termometreler okunuyor.\n\n**Termometrelere göre 1. bardaktaki meyve suyunun daha çok soğumasının nedeni nedir?**",
["Buz önce erirken meyve suyundan ısı almış, sonra oluşan su da ısınırken ısı almıştır.",
 "Buzun sıcaklığı 0 °C'deki sudan daha düşük olduğu için meyve suyunu daha çok soğutmuştur.",
 "Buz meyve suyuna soğukluk vererek sıcaklığını düşürmüştür.",
 "2. bardaktaki su meyve suyuna ısı vererek onu ısıtmıştır."],
[None,"İkisi de 0 °C'dedir; fark sıcaklıktan değil, buzun erimek için ısı almasından kaynaklanır.",
 "Isı sıcaktan soğuğa akar; 'soğukluk verme' diye bir aktarım yoktur.",
 "0 °C'deki su 30 °C'deki meyve suyundan soğuktur; meyve suyuna ısı veremez, ondan ısı alır."],
"Termometreye göre 1. bardak 12 °C, 2. bardak 25 °C göstermektedir. İki bardağa eklenen buz ve su aynı kütlede ve aynı sıcaklıktadır; fark, buzun önce erimesi gerektiğinden doğar. Buz erirken meyve suyundan ısı alır, ardından oluşan su da ısınırken ısı almaya devam eder; bu yüzden buz daha çok soğutur. B seçeneği en güçlü çeldiricidir: buzun her zaman sudan soğuk olduğu düşünülür, oysa burada ikisi de 0 °C'dedir.","P17")
# 18
CIZ["P18"]=akis_dikey(["Deniz suyu güneşle ısınıp buharlaşır.","Yükselen su buharı soğuyup yoğuşur ve bulutları oluşturur.",
                       "Buluttaki su damlacıkları donar ve kar tanelerine dönüşür.","Dağlara yağan kar baharda güneşle erir."],["K","L","M","N"],gen=(4.8,4.4))
q("surec_siralama","görselli","orta",
"Bir coğrafya öğretmeniyle birlikte ders işleyen fen öğretmeni, suyun doğadaki yolculuğunu dört aşamalı bir akış şemasıyla anlatıyor.\n\n**Akış şemasındaki hangi aşamalarda su çevresinden ısı alır?**",
["K ve N","L ve M","K ve L","M ve N"],
[None,"Yoğuşma (L) ve donma (M) ısı veren hâl değişimleridir.",
 "K'de su ısı alır, ama L'deki yoğuşma ısı verir.",
 "N'de kar erirken ısı alır, ama M'deki donma ısı verir."],
"Şemadaki K aşamasında buharlaşma, N aşamasında erime gerçekleşir; bu iki hâl değişiminde su çevresinden ısı alır. L'de su buharı yoğuşur, M'de su damlacıkları donar; bu iki aşamada su çevresine ısı verir. Bulutların oluşması ve kar yağışı sırasında atmosferin ısı kazanmasının nedeni de budur. D seçeneği, donmayı soğukla ilişkilendirip 'ısı alır' sanan öğrencinin seçeceği çeldiricidir.","P18")
# 19
def _p19(ax):
    t=[0,20,40,60]
    a=ax.inset_axes([.09,.2,.38,.7]); b=ax.inset_axes([.6,.2,.38,.7]); ax.axis("off")
    a.plot(t,[300,240,190,150],"-o",color=RENK[1],lw=2,ms=4,label="Rüzgârlı"); a.plot(t,[300,285,270,255],"-s",color=RENK[0],lw=2,ms=4,label="Rüzgârsız")
    _eksen(a,"Zaman (dk)","Havlunun kütlesi (g)",t,list(range(100,351,50))); a.legend(fontsize=8.5)
    b.plot(t,[24,16,15,15],"-o",color=RENK[1],lw=2,ms=4); b.plot(t,[24,21,20,20],"-s",color=RENK[0],lw=2,ms=4)
    _eksen(b,"Zaman (dk)","Havlunun sıcaklığı (°C)",t,list(range(10,27,2)))
CIZ["P19"]=(_p19,(6.2,3.0))
q("hipotez_sinama","grafikli","zor",
"Selim, \"Islak bir yüzeyden su ne kadar hızlı buharlaşırsa yüzey o kadar çok soğur.\" hipotezini sınıyor. Özdeş iki ıslak havludan birini vantilatörün önüne, diğerini rüzgârsız bir köşeye asıyor; ikisi de aynı odada. Havluların kütlesini ve yüzey sıcaklığını 20 dakikada bir ölçüyor.\n\n**Selim'in grafikleri bu hipotez için ne gösterir?**",
["Hipotezi destekler; rüzgârlı havlu hem daha hızlı su kaybetmiş hem de daha çok soğumuştur.",
 "Hipotezi çürütür; iki havlunun sıcaklığı 40. dakikadan sonra değişmemiştir.",
 "Hipotezi destekler; rüzgârsız havlu daha az su kaybettiği için daha çok soğumuştur.",
 "Hipotezi sınayamaz; havluların başlangıç kütleleri farklıdır."],
[None,"Sıcaklıkların bir süre sonra sabitlenmesi, hipotezdeki karşılaştırmayı geçersiz kılmaz; rüzgârlı havlu yine daha soğuktur.",
 "Rüzgârsız havlu daha az soğumuştur (20 °C); grafik yanlış okunmuştur.",
 "İki havlunun kütlesi de 300 g'dan başlamaktadır."],
"Kütle grafiğinde rüzgârlı havlu 60 dakikada 150 g, rüzgârsız havlu 45 g su kaybetmiştir; rüzgârlı havludan su daha hızlı buharlaşmıştır. Sıcaklık grafiğinde rüzgârlı havlu 15 °C'ye, rüzgârsız havlu 20 °C'ye inmiştir. Daha hızlı buharlaşan yüzey daha çok soğuduğundan hipotez desteklenir; bunun nedeni, buharlaşan suyun gereken ısıyı yüzeyden almasıdır.","P19")
# 20
q("dy_dizisi","bağlam","kolay",
"Bir fen öğretmeni, günlük yaşamdaki hâl değişimleriyle ilgili dört ifadeyi akıllı tahtaya yansıtıyor ve öğrencilerden doğru (D) ya da yanlış (Y) olarak işaretlemelerini istiyor.\n\n• Kış gecesinde göl suyu donarken çevresinden ısı alır.\n• Ele sürülen kolonya buharlaşırken eli serinletir.\n• Buğulanan aynada su buharı yoğuşurken aynaya ısı verir.\n• Kar erirken çevresine ısı verir.\n\n**Doğru işaretlemenin yukarıdan aşağıya sırası hangisidir?**",
["Y, D, D, Y","D, D, D, Y","Y, D, Y, Y","Y, Y, D, D"],
[None,"Donma ısı veren bir hâl değişimidir; ilk ifade yanlıştır.",
 "Yoğuşma ısı verir; üçüncü ifade doğrudur.",
 "Kolonya buharlaşırken elden ısı alır ve eli serinletir; erime ise ısı alır, ısı vermez."],
"Göl suyu donarken çevresine ısı verir (Y). Kolonya buharlaşırken elden ısı alır ve eli serinletir (D). Su buharı aynada yoğuşurken aynaya ısı verir (D). Kar erirken çevresinden ısı alır, ısı vermez (Y). En sık yapılan hata, donma ve yoğuşmayı 'soğuk' olaylar sayıp ısı aldıklarını düşünmektir.")
# 21
CIZ["P21"]=agac(["Terin buharlaşması vücuttan ısı alır.",
                 "Buzlu bardağın dışındaki damlacıklar bardaktaki sudan sızar.",
                 "Buhar yanığı, aynı sıcaklıktaki su yanığından daha hafiftir.",
                 "Kar yağarken hava, kar eridiği güne göre daha soğuk hissedilir.",
                 "Su donarken çevresine ısı verir.",
                 "Islak çamaşır rüzgârlı havada daha yavaş kurur.",
                 "Testideki su, testinin yüzeyindeki su buharlaştıkça serinler."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P21",kurgu="KG5",
 k="Balıkçı teknesinde çalışan Rıza Kaptan, \"Isıyı yalnız sıcak şeyler verir; buz tutan su çevresine ısı veremez.\" diyor. Terlemeyle serinlediğini ve buzlu bardağın dışındaki suyun havadan geldiğini ise doğru biliyor.\n\n**Rıza Kaptan bu düşünceleriyle ağaçta hangi çıkışa ulaşır?**",
 s=["2",
 "3",
 "4",
 "7"],
 cel=["Bardaktaki damlacıkları içteki suyun sızması sandığı düşünülmüştür; oysa bu bilgisi doğrudur.",
 "Donan suyla ilgili sözü hesaba katılmamış, son ifade bilimsel doğruya göre D sayılmıştır.",
 None,
 "Terin buharlaşmasıyla ilgili ilk ifadede yanıldığı sanılmıştır; oysa terlemenin serinlettiğini bilmektedir."],
 coz="Rıza Kaptan terin buharlaşırken vücuttan ısı aldığını bildiği için D, damlacıkların bardaktan sızmadığını bildiği için Y der. Gelinen \"Su donarken çevresine ısı verir.\" ifadesi düşüncesine aykırıdır; Y der ve 4. çıkışa ulaşır. Gerçekte su donarken çevresine ısı verir; doğru yol 3. çıkışa gider.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="4"))
# 22
GEM["P22"]=("""One panel, winter evening. A teenage boy wearing glasses has just stepped from a snowy street (snow visible through the open glass door behind him, people outside in coats) into a warm, cosy café with steaming cups on the tables. His eyeglass lenses are completely fogged up, white and misty, so his eyes cannot be seen; he holds the glasses frame with one hand, surprised. Warm yellow light inside, cold blue light outside. No text, no numbers, no signs.""",[])
q("neden_sonuc","görselli","orta",
"Karlı bir kış akşamı sokaktan sıcak bir kafeye giren Barış'ın gözlükleri bir anda fotoğraftaki gibi buğulanıyor.\n\n**Barış'ın gözlük camlarında gerçekleşen olay hangi seçenekte doğru açıklanmıştır?**",
["Kafedeki havada bulunan su buharı soğuk camlarda yoğuşur ve camlara ısı verir.",
 "Sokaktaki soğuk hava camların üzerinde donarak ince bir buz tabakası oluşturur.",
 "Kafedeki su buharı soğuk camlarda yoğuşurken camlardan ısı alır.",
 "Camlar kafenin sıcağında ısınınca içlerindeki nem dışarı çıkar."],
[None,"Buğu, kafenin sıcak ve nemli havasından gelir; dışarıdaki soğuk hava camda donmaz.",
 "Olay doğru adlandırılmış ama ısının yönü ters verilmiştir; yoğuşma ısı verir.",
 "Gözlük camı nem barındırmaz; damlacıklar havadaki su buharından oluşur."],
"Barış soğuk sokaktan geldiği için gözlük camları soğuktur. Kafenin sıcak havasındaki su buharı bu soğuk yüzeye değince yoğuşur ve camlarda küçük damlacıklar (buğu) oluşur. Yoğuşma ısı veren bir hâl değişimidir; yoğuşan su buharı camlara ısı verir ve camlar ısındıkça buğu kaybolur. C seçeneği yoğuşmayı doğru adlandırır ama ısının yönünü ters kurar.","P22")
# 23
CIZ["P23"]=gr([([0,2,4,6,8],[80,76,72,69,66],"Derin kase"),([0,2,4,6,8],[80,72,65,59,54],"Geniş tabak"),([0,2,4,6,8],[80,66,55,47,41],"Geniş tabak + üfleme")],
              list(range(0,9,1)),list(range(30,91,10)),gen=(5.2,3.1))
q("deney_yorumlama","grafikli","orta",
"Bir lokantanın aşçısı, aynı sıcaklıktaki eşit miktarda çorbayı derin bir kaseye ve iki geniş tabağa koyuyor. Tabaklardan birindeki çorbanın üzerine sürekli hafifçe üflüyor ve üç kaptaki sıcaklığı ölçüyor.\n\n**Grafikteki ölçümlerden hangi sonuca ulaşılabilir?**",
["Çorbanın yüzeyi genişledikçe ve üzerine üflendikçe çorba daha hızlı soğumuştur.",
 "Derin kasedeki çorba, yüzeyi küçük olduğu için en hızlı soğumuştur.",
 "Üflemek, geniş tabaktaki çorbanın soğumasını yavaşlatmıştır.",
 "Üç kaptaki çorba 8. dakikada aynı sıcaklığa ulaşmıştır."],
[None,"Grafikte derin kasedeki çorba 8. dakikada 66 °C'dedir; en yavaş soğuyan odur.",
 "Üflenen tabaktaki çorba 41 °C'ye inmiştir; üfleme soğumayı hızlandırmıştır.",
 "8. dakikada sıcaklıklar 66, 54 ve 41 °C'dir; eşit değildir."],
"Grafikte 8. dakikada derin kasedeki çorba 66 °C, geniş tabaktaki 54 °C, üflenen geniş tabaktaki 41 °C'dir. Geniş yüzey ve üfleme, çorbanın yüzeyinden olan buharlaşmayı artırır; buharlaşan su gereken ısıyı çorbadan aldığı için çorba daha hızlı soğur. B seçeneği, grafikteki çizgileri karıştıran öğrencinin seçeceği çeldiricidir.","P23")
# 24
q("model_benzetme","bağlam","kolay",
"Bir öğretmen terlemeyi şöyle anlatıyor: \"Deriden ayrılan her ter damlası, vücudun fazla ısısını sırtına yükleyip götüren bir hamal gibidir.\"\n\n**Bu benzetmede hamalın yükünü sırtlayıp gitmesi neyi temsil eder?**",
["Buharlaşan terin, buharlaşmak için aldığı ısıyı vücuttan uzaklaştırmasını",
 "Terin vücuda dışarıdan ısı taşımasını",
 "Terin yalnızca sıcak havalarda oluşmasını",
 "Ter damlalarının deriden yere akarak vücudun suyunu azaltmasını"],
[None,"Benzetmede yük vücuttan dışarı taşınmaktadır; terin vücuda ısı getirdiği düşüncesi ters yöndedir.",
 "Benzetme terin ne zaman oluştuğunu değil, ısının nasıl uzaklaştırıldığını anlatır.",
 "Akıp giden ter buharlaşmadığı için vücuttan ısı almaz; benzetmedeki hamal buharlaşan teri temsil eder."],
"Ter deride buharlaşırken gereken ısıyı vücuttan alır ve buhar hâlinde uzaklaşırken bu ısıyı da vücuttan götürmüş olur. Benzetmedeki hamalın yükü, vücuttan alınan bu ısıdır. D seçeneği en güçlü çeldiricidir: akıp giden ter vücudu serinletmez, çünkü serinleme buharlaşmayla olur.")
# 25
CIZ["P25"]=kartlar(["Islak saçın fönle kuruması","Sabahları çimenlerde çiy oluşması","Limonatadaki buz küplerinin erimesi",
                    "Kışın göl yüzeyinin donması","Ocakta kaynayan suyun azalması","Sıcak bir odaya giren gözlüğün buğulanması"],
                   et=["1","2","3","4","5","6"],sutun=2,w=26,gen=(6.0,2.9))
q("karsilastirma","görselli","kolay",
"Fen kulübü, panoya günlük yaşamdan altı olay kartı asıyor ve kartları \"Su ısı alır\" ile \"Su ısı verir\" başlıklı iki gruba ayırmak istiyor.\n\n**\"Su ısı verir\" grubuna konması gereken kartlar hangileridir?**",
["2, 4 ve 6","1, 3 ve 5","2 ve 4","4 ve 6"],
[None,"1, 3 ve 5'te buharlaşma, erime ve kaynama vardır; bunlar ısı alan hâl değişimleridir.",
 "6. karttaki buğulanma da yoğuşmadır ve ısı verir.",
 "2. karttaki çiy de havadaki su buharının yoğuşmasıyla oluşur ve ısı verir."],
"Çiy oluşması (2) ve gözlüğün buğulanması (6) su buharının yoğuşmasıdır; gölün donması (4) donmadır. Yoğuşma ve donma, suyun çevresine ısı verdiği hâl değişimleridir. Saçın kuruması (1) ve suyun kaynayarak azalması (5) buharlaşma, buzun erimesi (3) erimedir; bunlarda su ısı alır. C ve D seçenekleri, çiyin ya da buğunun yoğuşma olduğunu fark etmeyen öğrencilerin seçeceği çeldiricilerdir.","P25")
# 26
CIZ["P26"]=tablo(["İl","Yaz ortalama sıcaklığı (°C)","Ortalama bağıl nem (%)"],[["Konya","30","30"],["Rize","27","80"],["Antalya","34","65"],["Erzurum","26","40"]],gen=(5.2,2.0))
q("karar","tablolu","zor",
"Bir firma, suyu ıslak pedlerden buharlaştırarak havayı serinleten bir cihaz üretiyor. Cihazın en çok işe yarayacağı ve en çok ihtiyaç duyulacağı ilde satış yapmak istiyor. Firmanın topladığı yaklaşık verilere göre tablo hazırlanmıştır.\n\n**Tablodaki verilere göre firma satışa hangi ilde başlamalıdır?**",
["Konya","Antalya","Erzurum","Rize"],
[None,"Antalya en sıcak ildir, ama nemi yüksek olduğu için su yavaş buharlaşır ve cihaz az serinletir.",
 "Erzurum'un nemi düşüktür, ama yaz sıcaklığı en düşük il olduğu için serinletmeye daha az ihtiyaç vardır.",
 "Rize'nin nemi çok yüksektir; buharlaşma çok yavaş olur ve cihaz neredeyse hiç serinletmez."],
"Cihaz, suyun buharlaşırken havadan ısı almasıyla serinletir; buharlaşma kuru havada hızlıdır. Tabloda nemi en düşük il Konya'dır (%30) ve yaz sıcaklığı da yüksektir (30 °C); hem cihaz iyi çalışır hem de serinlemeye ihtiyaç vardır. Antalya en güçlü çeldiricidir: en sıcak il olduğu için seçilir, ama yüksek nem cihazın verimini düşürür.","P26")
# 27
GEM["P27"]=("""One panel: a picnic in a sunny meadow at noon. A father has placed a whole watermelon inside a tightly closed, DRY, transparent PLASTIC bag and left it lying in full sunlight on the grass; the plastic bag is shiny and dry, with a few water droplets INSIDE the bag. Nearby, in the shade of a tree, a bucket of water and a dry folded cotton cloth lie unused. Family members sit on a picnic blanket. No text, no numbers.""",[])
q("hata_bulma","görselli","orta",
"Piknikte karpuzu serinletmek isteyen Murat Bey, \"Karpuzu buharlaşmayla serinleteceğim.\" diyor ve fotoğraftaki düzenlemeyi yapıyor. Bir saat sonra karpuz ısınmış oluyor.\n\n**Murat Bey'in düzenlemesindeki hata aşağıdakilerden hangisidir?**",
["Karpuzu ıslak beze sarıp gölgeye koyması gerekirken kuru torbada güneşe bırakmıştır.",
 "Karpuzu güneşte bırakması doğrudur, ama torbanın ağzını açık bırakmalıydı.",
 "Karpuzu kovadaki suyun içine koyması gerekirken torbayı gölgeye koymuştur.",
 "Karpuzu kuru bir beze sarması gerekirken plastik torbaya koymuştur."],
[None,"Güneş karpuza ısı verir; torbanın ağzı açık olsa bile kuru plastik yüzeyden buharlaşma olmaz.",
 "Torba fotoğrafta güneştedir; ayrıca suya koymak buharlaşmayla serinletme değildir.",
 "Kuru bezden buharlaşacak su yoktur; serinletmek için bezin ıslak olması gerekir."],
"Buharlaşmayla serinletme için karpuzun yüzeyinde buharlaşacak su bulunmalı ve buharlaşmayı hızlandıran gölge, rüzgârlı bir yer seçilmelidir. Fotoğrafta karpuz kuru plastik torbada güneşe bırakılmıştır; torbanın dışında buharlaşacak su yoktur, güneş de karpuzu ısıtır. Gölgedeki kova ve pamuklu bez kullanılarak karpuz ıslak beze sarılıp gölgeye konmalıydı. D seçeneği, bezin ıslak olması gerektiğini gözden kaçıran öğrencinin seçeceği çeldiricidir.","P27")
# 28
CIZ["P28"]=gr([([0,5,10,15,20],[80,70,62,56,51],"Kapaksız bardak"),([0,5,10,15,20],[80,75,71,67,64],"Kapaklı bardak")],list(range(0,21,5)),list(range(40,91,10)),gen=(5.0,3.0))
q("gorus_degerlendirme","grafikli","zor",
"Sıcak çayın soğumasını inceleyen bir grup, aynı sıcaklıktaki eşit miktarda çayı özdeş iki bardağa koyuyor; bardaklardan birinin üzerine kapak kapatıyor. Grafiği inceleyen öğrenciler şu yorumları yapıyor:\nKerem: \"Kapaksız bardaktaki çay daha hızlı soğumuştur; buharlaşan su çaydan ısı almıştır.\"\nLale: \"Kapak çaya ısı verdiği için kapaklı bardaktaki çay daha sıcak kalmıştır.\"\nOya: \"Kapak buharlaşmayı azalttığı için kapaklı bardaktaki çay daha yavaş soğumuştur.\"\n\n**Grafiğe göre hangi öğrencilerin yorumları doğrudur?**",
["Kerem ve Oya","Yalnız Kerem","Kerem ve Lale","Lale ve Oya"],
[None,"Oya'nın yorumu da doğrudur; kapak buharlaşmayı azaltarak ısı kaybını yavaşlatır.",
 "Lale'nin yorumu yanlıştır; kapak çaya ısı vermez, çaydan ısı kaybını azaltır.",
 "Lale'nin yorumu yanlıştır; kapağın çaydan daha sıcak olması için bir neden yoktur."],
"Grafikte 20. dakikada kapaksız bardaktaki çay 51 °C'ye, kapaklı bardaktaki 64 °C'ye inmiştir; kapaksız bardak daha hızlı soğumuştur. Kapaksız bardakta çayın yüzeyinden su serbestçe buharlaşır ve buharlaşan su çaydan ısı alır (Kerem doğru); kapak bu buharlaşmayı azaltır (Oya doğru). Kapak çaya ısı vermez, yalnızca ısı kaybını yavaşlatır; Lale ısı kaynağını yanlış yorumlamıştır.","P28")
# 29
CIZ["P29"]=gr([([0,10,20,30,40],[33,34,34.5,34.5,34.5],"Nem %30"),([0,10,20,30,40],[33,34.5,35.5,36,36.5],"Nem %70")],list(range(0,41,10)),[32,33,34,35,36,37,38],
              yl="Deri sıcaklığı (°C)",gen=(5.0,3.0))
q("varsayim","grafikli","zor",
"Bir spor bilimleri laboratuvarında aynı sporcu, sıcaklığı aynı ama nemi farklı iki odada koşu bandında 40 dakika koşuyor ve deri sıcaklığı ölçülüyor.\n\n**Aynı koşu, havası tamamen nemli (%100 nem) bir odada yapılsaydı deri sıcaklığı için ne beklenirdi?**",
["%70 nemli odadakinden de hızlı yükselirdi; çünkü ter neredeyse hiç buharlaşamazdı.",
 "%30 nemli odadakinden daha düşük kalırdı; çünkü sporcu daha çok terlerdi.",
 "Hiç değişmezdi; çünkü nem deri sıcaklığını etkilemez.",
 "%30 nemli odadakiyle aynı olurdu; çünkü iki odanın sıcaklığı aynıdır."],
[None,"Çok terlemek, ter buharlaşamazsa serinletmez; ter damlalar hâlinde akar.",
 "Grafikte nem arttığında deri sıcaklığının daha çok yükseldiği açıkça görülmektedir.",
 "Grafikte oda sıcaklıkları aynı olduğu hâlde deri sıcaklıkları farklıdır; fark nemden kaynaklanır."],
"Grafikte %30 nemde deri sıcaklığı 34,5 °C'de dengelenmiş, %70 nemde ise 36,5 °C'ye kadar yükselmiştir. Nem arttıkça ter daha yavaş buharlaşır ve vücuttan daha az ısı alır. Hava tamamen nemli olsaydı ter neredeyse hiç buharlaşamaz, deri sıcaklığı %70 nemdekinden de hızlı yükselirdi. B seçeneği, serinlemenin terin miktarına bağlı olduğunu sanan öğrencinin seçeceği çeldiricidir.","P29")
# 30
GEM["P30"]=("""One panel: a sandy beach at noon on a very hot sunny day, seen from the side. A barefoot girl walks from the dry, light-coloured sand at the top of the beach towards the sea. Two zones of sand are clearly different: zone 1 near the water is dark, wet, shiny sand with a thin film of water; zone 2 higher up is dry, pale, bright sand with heat shimmer above it. In zone 2 the girl hops on tiptoe as if the sand is burning her feet; in zone 1 her footprints are calm and she walks normally. No text, no numbers.""",["1","2"])
q("karsilastirma","görselli","kolay",
"Sıcak bir yaz öğlesinde denize koşan Defne, kumsalın bir bölümünde ayaklarının yandığını, öteki bölümünde ise rahat yürüdüğünü fark ediyor.\n\n**Fotoğrafa göre kumsalın hangi bölümü daha serindir ve bunun nedeni nedir?**",
["1; ıslak kumdaki su buharlaşırken kumdan ısı alır.",
 "2; kuru kum güneşin ısısını yansıttığı için serin kalır.",
 "1; deniz suyu kuma soğukluk verir.",
 "2; kuru kum, ıslak kumdan daha az ısı alır."],
[None,"Fotoğrafta kuru kumda Defne ayaklarını kaldırmaktadır; kuru kum daha sıcaktır.",
 "'Soğukluk verme' yanlış bir açıklamadır; serinleme, kumdaki suyun buharlaşırken ısı almasıyla olur.",
 "Fotoğraftaki gözlem kuru kumun daha sıcak olduğunu gösterir."],
"Fotoğrafta Defne, 2 numaralı kuru kumda parmak uçlarında sekmekte, 1 numaralı ıslak kumda rahat yürümektedir; ıslak kum daha serindir. Islak kumdaki su güneşle buharlaşırken gereken ısıyı kumdan alır, bu yüzden kum fazla ısınamaz. Kuru kumda buharlaşacak su olmadığından güneşten alınan ısı kumu ısıtır. C seçeneği 'soğukluk aktarımı' yanılgısına dayanır.","P30")
# 31
GEM["P31"]=("""One panel: a school science bench with three identical glass thermometers standing upright in a rack, side by side, in front of a small electric fan that blows on all three (no readable numbers). Thermometer 1: its bulb is wrapped in a piece of cotton soaked with water (visibly wet, dark, dripping). Thermometer 2: its bulb is wrapped in an identical piece of DRY cotton (white, fluffy). Thermometer 3: its bulb is bare, no cotton at all. Same cotton size on 1 and 2. A beaker of water and a dropper next to the rack. No people, no text, no numbers.""",["1","2","3"])
q("deney_tasarimi","görselli","orta",
"Elif, \"Buharlaşma, ıslak yüzeyi serinletir.\" fikrini sınamak için fotoğraftaki düzeneği kuruyor. Termometrelerin değerlerini 10 dakika boyunca karşılaştıracak.\n\n**Elif'in düzeneğinde 2 numaralı termometrenin kullanılma amacı nedir?**",
["Serinlemenin pamuktan değil, buharlaşan sudan geldiğini göstermek",
 "Pamuktaki suyun buharlaşma hızını ölçmek",
 "Vantilatörün havayı ne kadar soğuttuğunu ölçmek",
 "Odanın neminin değişip değişmediğini belirlemek"],
[None,"2 numaralı termometrede su yoktur; buharlaşma olmadığı için buharlaşma hızı ölçülemez.",
 "Vantilatörün etkisini görmek için vantilatörlü ve vantilatörsüz düzenek gerekir; bu düzenekte üç termometre de rüzgâr almaktadır.",
 "Kuru pamuklu termometre nemi ölçmez; yalnızca pamuğun etkisini ayırmak için kullanılır."],
"Fotoğrafta 1 numaralı termometre ıslak pamukla, 2 numaralı termometre aynı büyüklükte kuru pamukla sarılıdır. 1 ile 2 arasında tek fark pamuğun ıslaklığıdır; 1 soğur, 2 soğumazsa serinlemenin pamuktan değil buharlaşan sudan kaynaklandığı anlaşılır. 3 numaralı termometre ise oda havasının sıcaklığını gösterir. C seçeneği, vantilatörün havayı soğuttuğunu sanan öğrencinin seçeceği çeldiricidir.","P31")
# 32
q("oncullu","öncüllü","orta",
"Kaloriferli bir sınıfta, kış sabahları soğuk pencere camlarının iç yüzeyinde su damlacıkları oluştuğu görülüyor.\n\nI. Damlacıklar, sınıf havasındaki su buharının soğuk camda yoğuşmasıyla oluşur.\nII. Su buharı yoğuşurken cama ısı verir.\nIII. Sınıfın havası nemlendikçe camda damlacık oluşumu azalır.\n\n**Bu olayla ilgili yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; yoğuşma ısı veren bir hâl değişimidir.",None,
 "III yanlıştır; hava nemlendikçe yoğuşacak su buharı artar ve damlacık oluşumu artar.",
 "I doğrudur; damlacıklar dışarıdan değil, sınıf havasından gelir."],
"Sınıfın sıcak havasındaki su buharı soğuk cama değince yoğuşur ve damlacıklar oluşur (I doğru). Yoğuşma ısı veren bir hâl değişimidir; yoğuşan su buharı cama ısı verir (II doğru). Sınıfın havası nemlendikçe camda yoğuşacak su buharı artar, damlacıklar azalmaz, çoğalır (III yanlış). Bu yüzden sınıfların havalandırılması buğulanmayı azaltır.",sira=True,dogru="I ve II")
# 33
q("neden_sonuc","uzun şıklı","orta",
"Sıcak bir yaz akşamı bahçeyi hortumla sulayan Erdem ve ailesi, sulamadan kısa bir süre sonra bahçede oturdukları yerin belirgin biçimde serinlediğini hissediyor.\n\n**Ailenin hissettiği serinlemenin nedeni aşağıdakilerden hangisidir?**",
["Toprakta ve yapraklarda kalan su buharlaşırken gereken ısıyı çevreden alır.",
 "Hortumdan gelen su havaya soğukluk vererek bahçenin sıcaklığını düşürür.",
 "Sulanan toprak, havadaki su buharının yoğuşmasını sağlayarak çevreden ısı alır.",
 "Islak yapraklar güneş ışığını yansıttığı için akşam bahçeye ısı ulaşmaz."],
[None,"Soğukluk diye bir şey aktarılmaz; serinleme, ısının çevreden alınmasıyla olur.",
 "Yoğuşma ısı verir; bahçeyi serinletmez, ısıtır.",
 "Akşam güneş ışığı zayıftır; serinlemenin nedeni ışığın yansıması değil, buharlaşmadır."],
"Sulamadan sonra toprakta ve yapraklarda çok miktarda su kalır. Bu su buharlaşırken gereken ısıyı topraktan, bitkilerden ve havadan alır; bu yüzden bahçe serinler. C seçeneği en güçlü çeldiricidir: yoğuşma ve buharlaşmanın ısı alışverişi yönleri karıştırılmıştır.")
# 34

def _p70(ax):
    ax.axis("off"); t=[0,10,20,30]
    for x0,y,l,r,yt in((.09,[5,25,45,65],"Sütün sıcaklığı (°C)","#c62828",range(0,81,20)),(.62,[200,207,214,221],"Kaptaki sıvının kütlesi (g)","#1565c0",range(190,231,10))):
        a=ax.inset_axes([x0,.18,.37,.78]); a.plot(t,y,"o-",color=r,lw=2); a.set_xticks(t); a.set_yticks(list(yt)); a.set_ylim(min(yt),max(yt)); a.grid(alpha=.35)
        a.set_xlabel("Zaman (s)",fontsize=9); a.set_ylabel(l,fontsize=9); a.tick_params(labelsize=9); a.spines[["top","right"]].set_visible(False)
CIZ["P70"]=(_p70,(6.2,2.8))
q("veri_grafik","grafikli","kolay",
"Bir kafede Nazlı, kahve makinesinin ince borusundan çıkan su buharını soğuk sütün içine veriyor. Süt ocağa konmadan ısınıyor. Nazlı, ısınan sütün sıcaklığını ve kaptaki sıvının kütlesini ölçüp grafiğe geçiriyor.\n\n**İki grafik birlikte incelendiğinde sütün ısınması nasıl açıklanır?**",
["Buhar sütün içinde yoğuşmuş, yoğuşurken süte ısı vermiştir.",
 "Süt buharlaşmış, buharlaşırken kendi kendini ısıtmıştır.",
 "Buhar sütün içinde yoğuşmuş, yoğuşurken sütten ısı almıştır.",
 "Buhar süte karışmadan geçmiş, yalnız kabı ısıtmıştır."],
[None,"Süt buharlaşsaydı kaptaki sıvının kütlesi azalırdı; grafikte kütle artmaktadır.",
 "Yoğuşma doğru belirlenmiş ama ısının yönü ters kurulmuştur; süt ısı verseydi soğurdu.",
 "Buhar süte karışmasaydı kütle değişmezdi; kütle 200 g'dan 221 g'a çıkmıştır."],
"Kaptaki sıvının kütlesi 30 saniyede 200 g'dan 221 g'a çıkmıştır; bu artış, buharın sütün içinde yoğuşup sıvı suya dönüştüğünü gösterir. Yoğuşma ısı veren bir hâl değişimidir. Buharın verdiği ısı sütün sıcaklığını 5 °C'den 65 °C'ye çıkarmıştır.","P70",kurgu="KG18",islev="Öğrenci sıcaklık ve kütle değişimi bilgisini yalnız görselden alır.")
# 35
q("hata_bulma","uzun şıklı","orta",
"Rutubetli bodrumuna nem alma cihazı kuran Tunç, cihazın çalışmasını kardeşine dört adımda anlatıyor:\n\n1. adım: Vantilatör, nemli havayı cihazın soğuk plakasına üfler.\n2. adım: Havadaki su buharı plakanın üzerinde sıvı hâle geçer.\n3. adım: Su buharı sıvılaşırken plakadan ısı alır.\n4. adım: Oluşan damlalar süzülüp cihazın haznesinde birikir.\n\n**Tunç'un anlatımındaki hatalı adım ve doğrusu hangi seçenekte verilmiştir?**",
["3. adım; su buharı sıvılaşırken plakaya ısı verir.",
 "1. adım; nemli hava soğuk değil, sıcak plakaya üflenir.",
 "2. adım; su buharı plakada sıvılaşmaz, doğrudan donar.",
 "4. adım; haznedeki su havadan değil, plakanın içinden gelir."],
[None,"Sıcak yüzeyde su buharı yoğuşmaz; nemin tutulması için plakanın soğuk olması gerekir.",
 "Damlaların süzülüp haznede birikmesi, plakada buz değil sıvı su oluştuğunu gösterir.",
 "Plakanın içindeki akışkan dışarı sızmaz; haznedeki su, odanın havasındaki su buharıdır."],
"Su buharının sıvı hâle geçmesi yoğuşmadır ve yoğuşma ısı veren bir hâl değişimidir. Su buharı plakaya ısı verir; plaka bu yüzden sürekli soğutulmak zorundadır. Nemli havanın soğuk plakaya üflenmesi, buharın orada yoğuşması ve damlaların haznede toplanması doğru anlatılmıştır; hata yalnız üçüncü adımdaki ısı yönündedir.",kurgu="KG4")
# 36
q("deney_tasarimi","öncüllü","zor",
"Seda, \"Kolonya mı, su mu eli daha çok serinletir?\" sorusunu araştırmak için iki özdeş termometrenin haznelerine sıvıları damlatıp sıcaklık düşüşlerini karşılaştıracak.\n\nI. Damlatılan sıvının miktarı\nII. Damlatılan sıvının cinsi\nIII. Termometrelerin bulunduğu yerdeki rüzgâr\n\n**Seda'nın deney boyunca sabit tutması gereken değişkenler hangileridir?**",
ONC,["III de sabit tutulmalıdır; rüzgâr buharlaşma hızını değiştirir ve sonucu etkiler.",
 "II, Seda'nın araştırdığı bağımsız değişkendir; sabit tutulamaz.",None,
 "II bağımsız değişkendir; sıvı miktarı (I) ise sabit tutulmazsa karşılaştırma adil olmaz."],
"Seda'nın araştırmasında bağımsız değişken sıvının cinsi (II), bağımlı değişken sıcaklık düşüşüdür. Buharlaşmayı ve dolayısıyla serinlemeyi etkileyebilecek sıvı miktarı (I) ve ortamdaki rüzgâr (III) iki termometre için de aynı tutulmalıdır. 'Yalnız I' en güçlü çeldiricidir; rüzgârın buharlaşmayı hızlandırdığı çoğu zaman gözden kaçırılır.",sira=True,dogru="I ve III")
# 37
GEM["P37"]=("""One panel, close-up kitchen scene, side view. A cook has just lifted the glass lid of a pot of boiling water on a gas stove and holds it slightly tilted above the pot with an oven mitt; the INNER (under) side of the lid is covered with many large water drops, some dripping back into the pot, and steam rises from the pot. The cook's other hand (bare) is pulled back quickly from the steam above the pot, as if it got too hot. No text, no numbers.""",[])
q("neden_sonuc","görselli","zor",
"Makarna suyu kaynarken tencerenin kapağını kaldıran bir aşçı, kapağın iç yüzeyini fotoğraftaki gibi görüyor; buharın üzerindeki eli de çok ısınıyor.\n\n**Kapağın iç yüzeyindeki damlacıkların oluşması ve aşçının elinin ısınması hangi olayla açıklanır?**",
["Su buharı soğuk yüzeylerde yoğuşur; yoğuşurken bu yüzeylere ısı verir.",
 "Su buharı kapakta donar; donarken kapaktan ısı alır.",
 "Kaynayan su kapağa sıçrar; sıçrayan su ele soğukluk verir.",
 "Su buharı kapakta buharlaşır; buharlaşırken ele ısı verir."],
[None,"Kapak ve el 0 °C'nin çok üzerindedir; donma olmaz, ayrıca donma ısı alan değil ısı veren bir olaydır.",
 "Fotoğraftaki damlalar kapağın her yerine dağılmıştır ve el buhardan çekilmektedir; ısınmanın kaynağı buharın yoğuşmasıdır.",
 "Buharlaşma su buharının oluşmasıdır, damla oluşması değildir; ayrıca buharlaşma ısı alır."],
"Tencereden yükselen su buharı, kendisinden daha soğuk olan kapağa ve aşçının eline değince yoğuşur. Kapağın iç yüzeyindeki damlalar bu yoğuşmanın ürünüdür. Yoğuşma ısı veren bir hâl değişimi olduğundan buhar kapağa ve ele ısı verir; bu yüzden buhar eli çabuk ısıtır ve yakabilir. D seçeneği buharlaşma ile yoğuşmayı karıştıran öğrencinin seçeceği çeldiricidir.","P37")
# 38
GEM["P38"]=("""Three panels side by side, the same sunny picnic spot on a hot day, each showing two identical bottles of water. Panel 1: the bottles stand in a cooler bag filled with ICE CUBES. Panel 2: the bottles are wrapped in a SOAKING WET cotton towel (visibly dripping) and hung on a tree branch in the shade, where a breeze moves the leaves. Panel 3: the bottles are inside a CLOSED black plastic bag lying in full sun on the grass. No people, no text, no numbers.""",["1","2","3"])
q("karar","görselli","kolay",
"Bir aile, elektriğin olmadığı bir piknik alanında şişelerdeki suyu serin tutmak istiyor. Yanlarında buz yok, ama bir kova su ve pamuklu havlular var. Ailenin düşündüğü üç seçenek fotoğrafta gösterilmiştir.\n\n**Ailenin elindeki malzemelerle uygulayabileceği en uygun yöntem hangisidir?**",
["2","1","3","1 ve 3"],
[None,"Bu yöntem suyu serinletir ama ailenin yanında buz yoktur; uygulanamaz.",
 "Kapalı siyah torba güneşte ısınır; buharlaşacak su da olmadığından şişeler ısınır.",
 "3 numaralı yöntem şişeleri ısıtır; 1 numaralı yöntem için de buz yoktur."],
"Ailenin elinde buz olmadığı için 1 numaralı yöntem uygulanamaz. 2 numaralı yöntemde ıslak havludaki su gölgede ve rüzgârda buharlaşır; buharlaşan su gereken ısıyı havludan ve şişelerden alır, şişeler serinler. 3 numaralı yöntemde güneş, siyah torbayı ve şişeleri ısıtır. A seçeneği, malzeme koşulunu gözden kaçıran öğrencinin seçeceği çeldiricidir.","P38")
# 39
q("olumsuz_kok","bağlam","kolay",
"Malatya'da kayısı üreten bir aile, yıkadığı kayısıları ikiye bölüp güneşli ve rüzgârlı bir damda tepsilere seriyor. Birkaç gün içinde kayısıların suyunun çoğu buharlaşıyor.\n\n**Kayısılar kururken aşağıdakilerden hangisi <u>beklenmez</u>?**",
["Buharlaşan suyun çevresindeki havaya ısı vermesi",
 "Islak kayısıların boş tepsiden daha serin olması",
 "Rüzgâr dinince kurumanın yavaşlaması",
 "Tepsideki kayısıların kütlesinin azalması"],
[None,"Buharlaşan su kayısıdan ısı aldığı için ıslak kayısı, kuru tepsi kadar ısınmaz; bu beklenir.",
 "Rüzgâr buharlaşmayı hızlandırır; rüzgâr dinince buharlaşmanın yavaşlaması beklenir.",
 "Suyun bir bölümü gaz hâlinde havaya karıştığı için kütlenin azalması beklenir."],
"Kayısıların kuruması, içlerindeki suyun buharlaşmasıdır. Buharlaşma ısı alan bir hâl değişimidir; su gereken ısıyı kayısıdan ve çevredeki havadan alır, havaya ısı vermez. Kayısıların serin kalması, rüzgârla kurumanın hızlanması ve kütlenin azalması ise buharlaşmanın beklenen sonuçlarıdır.",kurgu="KG17")
# 40
CIZ["P40"]=cbk(["A: buhar\ngönderilen","B: kaynar su\neklenen"],[50,24],"Son sıcaklık (°C)",gen=(4.0,3.0),ylim=(0,60))
q("hipotez_sinama","grafikli","zor",
"Ufuk, \"Su buharı yoğuşurken çevresine ısı verir.\" hipotezini sınamak istiyor. 20 °C'deki 200 g su içeren özdeş A ve B kaplarından A'ya 10 g su buharı gönderip tamamen yoğuşturuyor, B'ye ise 100 °C'deki 10 g kaynar su ekliyor. Su buharı da 100 °C'dedir.\n\n**Sütun grafiğindeki sonuçlar Ufuk'un hipotezi için ne gösterir?**",
["Destekler; aynı sıcaklık ve kütlede olmalarına rağmen buhar, kaptaki suyu kaynar sudan çok daha fazla ısıtmıştır.",
 "Çürütür; A kabındaki su buhardan ısı almamış, sıcaklığı kendiliğinden yükselmiştir.",
 "Destekler; buharın sıcaklığı kaynar sudan yüksek olduğu için A daha çok ısınmıştır.",
 "Sınayamaz; A ve B'ye eklenen maddelerin kütleleri farklıdır."],
[None,"Sıcaklık kendiliğinden yükselmez; A'daki artışın kaynağı yoğuşan buharın verdiği ısıdır.",
 "Sonuç doğru, gerekçe yanlıştır: buhar da kaynar su da 100 °C'dedir.",
 "İki kaba da 10 g madde eklenmiştir; kütleler eşittir."],
"İki kaba eklenen buhar ve kaynar su aynı kütlede (10 g) ve aynı sıcaklıktadır (100 °C). Grafikte buhar gönderilen A kabı 50 °C'ye, kaynar su eklenen B kabı 24 °C'ye ulaşmıştır. Aradaki büyük fark, buharın önce yoğuşurken suya ek ısı vermesinden kaynaklanır; bu sonuç hipotezi destekler. C seçeneği, buharın kaynar sudan daha sıcak olduğu yanılgısına dayanır.","P40")
# 41
CIZ["P41"]=tablo(["Saat","Islak örtülü çadır (°C)","Örtüsüz çadır (°C)"],[["10.00","26","27"],["12.00","27","31"],["14.00","28","33"],["16.00","29","34"]],gen=(5.0,2.0))
q("deney_yorumlama","tablolu","kolay",
"Bir yaz kampında özdeş iki çadır güneş altına kuruluyor. Çadırlardan birinin üzerine, sabah suyla ıslatılmış ince bir pamuklu örtü seriliyor ve örtü gün boyunca ara ara yeniden ıslatılıyor. İki çadırın içindeki sıcaklık ölçülüyor.\n\n**Tablodaki ölçümlerin en uygun açıklaması hangisidir?**",
["Örtüdeki su buharlaşırken çadırdan ısı aldığı için ıslak örtülü çadır daha serin kalmıştır.",
 "Islak örtü çadıra soğukluk verdiği için içerisi daha serin kalmıştır.",
 "Örtüdeki su yoğuşurken çadırdan ısı aldığı için içerisi serin kalmıştır.",
 "Islak örtü güneş ışınlarını tamamen engellediği için çadır hiç ısınmamıştır."],
[None,"Soğukluk aktarılmaz; serinleme suyun buharlaşırken ısı almasıyla olur.",
 "Örtüdeki su buharlaşır, yoğuşmaz; yoğuşma zaten ısı verir.",
 "Tabloda ıslak örtülü çadırın sıcaklığı da 26 °C'den 29 °C'ye yükselmiştir; çadır ısınmıştır."],
"Tabloda örtüsüz çadırın içi 27 °C'den 34 °C'ye, ıslak örtülü çadırın içi ise yalnız 26 °C'den 29 °C'ye çıkmıştır. Islak örtüdeki su güneşle buharlaşırken gereken ısıyı örtüden ve çadırdan alır; bu yüzden ıslak örtülü çadır daha serin kalır. D seçeneği en güçlü çeldiricidir, ama tablo bu çadırın da ısındığını gösterir.","P41")
# 42
CIZ["P42"]=kartlar(["Sürücü ısıtıcıyı çalıştırınca camdaki buz tabakası erir.","Gece soğuyan camın yüzeyinde havadaki su buharı yoğuşur.",
                    "Eriyen su, ısınan camdan buharlaşarak kaybolur.","Camdaki su damlacıkları donar ve ince bir buz tabakası oluşur."],
                   et=["K","L","M","N"],sutun=2,w=30,gen=(6.0,2.2))
q("surec_siralama","görselli","zor",
"Bir kış gecesi sokakta kalan bir arabanın ön camında sabaha kadar ve sabah sürücü yola çıkarken gerçekleşen olaylar karışık sırayla kartlara yazılmıştır.\n\n**Kartlar olayların gerçekleşme sırasına konulursa ilk iki kart ve bu iki olaydaki ısı alışverişi hangi seçenekte doğru verilir?**",
["L, N; iki olayda da su cama ve çevreye ısı verir.","L, N; iki olayda da su camdan ve çevreden ısı alır.","N, L; iki olayda da su cama ve çevreye ısı verir.","K, M; iki olayda da su camdan ve çevreden ısı alır."],
[None,"Sıra doğrudur ama ısının yönü ters verilmiştir; yoğuşma ve donma ısı verir.",
 "Damlacıklar donmadan önce oluşmalıdır; önce yoğuşma (L), sonra donma (N) gelir.",
 "K ve M sabah, sürücü ısıtıcıyı açtığında gerçekleşen son iki olaydır."],
"Gece cam soğur ve havadaki su buharı camda yoğuşur (L); sonra bu damlacıklar donarak buz tabakası oluşturur (N). Sabah sürücü ısıtıcıyı açınca buz erir (K) ve eriyen su buharlaşarak kaybolur (M). İlk iki olay olan yoğuşma ve donmada su çevresine ısı verir; son iki olay olan erime ve buharlaşmada ise ısı alır. B seçeneği sırayı doğru bulup ısının yönünü ters kuran öğrencinin seçeceği çeldiricidir.","P42")
# 43
CIZ["P43"]=gr([([18,20,22,24,26,28,30],[6,3,0,-2,-4,-5,-6],"Varilsiz sera"),([18,20,22,24,26,28,30],[6,3,0,0,0,-1,-3],"Su varilli sera")],
              list(range(18,31,2)),list(range(-8,9,2)),xl="Saat (18 = akşam 18.00, 30 = sabah 06.00)",yl="Sera içi (°C)",gen=(5.4,3.1))
q("olumsuz_kok","grafikli","zor",
"Bir çiçek üreticisi, kış gecelerinde seralardan birine su dolu büyük variller koyuyor, ötekine koymuyor. İki seranın içindeki hava sıcaklığını akşamdan sabaha kadar ölçüyor; gece boyunca varillerdeki suyun donduğunu görüyor.\n\n**Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?**",
["Varillerdeki su donarken seradan ısı almıştır.","Varilli seranın sıcaklığı bir süre 0 °C'de sabit kalmıştır.","Varillerdeki suyun donması seranın soğumasını geciktirmiştir.","Varilsiz sera gece boyunca sürekli soğumuştur."],
[None,"Grafikte varilli seranın sıcaklığı 22. ile 26. saatler arasında 0 °C'dedir; bu söylenebilir.",
 "Varilli sera 0 °C'de bir süre beklemiş ve sabaha varilsiz seradan daha sıcak çıkmıştır; bu söylenebilir.",
 "Varilsiz seranın sıcaklığı her ölçümde bir öncekinden düşüktür; bu söylenebilir."],
"Grafikte varilli seranın sıcaklığı gece 22.00 ile 02.00 arasında 0 °C'de kalmış, varilsiz sera ise bu sırada −4 °C'ye düşmüştür. Bu, varillerdeki su donarken seraya ısı verdiğini ve soğumayı geciktirdiğini gösterir. Donma ısı veren bir hâl değişimidir; 'su donarken seradan ısı aldı' yargısı hem ısının yönü bakımından hem de grafikteki verilere göre yanlıştır.","P43")
# 44
q("karar","bağlam","kolay",
"Gece ateşi 38,5 °C'ye çıkan çocuğuna doktorun önerdiği ilacı veren bir anne, ateşin düşmesine yardımcı olmak için evde bir uygulama daha yapmak istiyor.\n\n**Annenin seçebileceği en uygun uygulama ve gerekçesi hangisidir?**",
["Çocuğun alnına ve bileklerine ılık suyla ıslatılmış bez koymak; bezdeki su buharlaşırken vücuttan ısı alır.",
 "Çocuğu kalın battaniyeye sarmak; terleyen vücut battaniyenin altında daha çabuk serinler.",
 "Çocuğun vücuduna kuru havlu sarmak; havlu vücudun ısısını emerek dışarı atar.",
 "Odanın pencerelerini kapatıp ortamı nemlendirmek; nemli hava terin buharlaşmasını hızlandırır."],
[None,"Battaniye altında ter buharlaşamaz ve ısı dışarı çıkamaz; vücut daha çok ısınır.",
 "Kuru havlu buharlaşacak su içermez; ısıyı 'emip dışarı atma' diye bir etkisi yoktur.",
 "Nemli hava buharlaşmayı hızlandırmaz, yavaşlatır."],
"Islak bezdeki su deride buharlaşırken gereken ısıyı vücuttan alır; bu, ateşin düşmesine yardımcı olur. Battaniyeye sarmak buharlaşmayı engeller, ortamı nemlendirmek de buharlaşmayı yavaşlatır. Bu yüzden ılık suyla ıslatılmış bez en uygun uygulamadır.")
# 45
q("gorus_degerlendirme","bağlam","zor",
"Yaz aylarında çalışan klimanın dış ünitesinden sıcak hava çıktığını, iç ünitenin hortumundan ise su damladığını gören üç arkadaş şu yorumları yapıyor:\nMelek: \"Hortumdan damlayan su, odadaki havada bulunan su buharının soğuk iç ünitede yoğuşmasıyla oluşur.\"\nYavuz: \"Bu su yoğuşurken iç üniteden ısı alır; odanın serinlemesi bundandır.\"\nSinan: \"Dış üniteden sıcak hava çıkmasının nedeni, akışkanın orada yoğuşurken çevresine ısı vermesidir.\"\n\n**Hangi arkadaşların yorumları bilimsel olarak doğrudur?**",
["Melek ve Sinan","Yalnız Melek","Melek ve Yavuz","Yavuz ve Sinan"],
[None,"Sinan'ın yorumu da doğrudur; dış ünitede gaz hâlindeki akışkan yoğuşur ve ısı verir.",
 "Yavuz'un yorumu yanlıştır; yoğuşma ısı verir, ısı almaz.",
 "Yavuz ısının yönünü ters kurmuştur; odayı serinleten, akışkanın iç ünitede buharlaşmasıdır."],
"İç ünitenin soğuk yüzeylerine değen oda havasındaki su buharı yoğuşur ve hortumdan su damlar (Melek doğru). Yoğuşma ısı veren bir hâl değişimidir; su buharı yoğuşurken iç üniteye ısı verir, ısı almaz (Yavuz yanlış). Odayı serinleten, akışkanın iç ünitede buharlaşırken havadan ısı almasıdır. Dış ünitede akışkan yoğuşur ve çevresine ısı verir; bu yüzden dışarıya sıcak hava üflenir (Sinan doğru).")
# 46
q("varsayim","bağlam","zor",
"Bir çiftçi, sebze deposunu ıslak keçeli soğutucuyla serinletiyor: Vantilatör kuru ve sıcak havayı ıslak keçeden geçirip depoya üflüyor. Pencereler açıkken depo 36 °C'den 26 °C'ye iniyor. Çiftçi, serinlik kaçmasın diye bütün pencereleri kapatıp aynı havanın dönüp durmasını sağlamayı düşünüyor.\n\n**Çiftçi pencereleri kapatırsa soğutucu bir süre sonra nasıl çalışır?**",
["Hava nemlendikçe keçeden buharlaşma yavaşlar, soğutma zayıflar.",
 "Serinlik içeride kaldığı için depo durmadan daha çok soğur.",
 "Biriken su buharı havadan ısı alarak soğutmayı güçlendirir.",
 "Keçedeki su havanın neminden etkilenmez, soğutma aynı kalır."],
[None,"Serinliğin kaçtığı düşünülmüştür; soğutmayı sağlayan, keçedeki suyun buharlaşırken ısı almasıdır.",
 "Isıyı alan, buharlaşmakta olan sudur; havada birikmiş buhar yeniden ısı alıp havayı soğutmaz.",
 "Buharlaşma hızı havanın nemine bağlıdır; nemli havada keçedeki su daha yavaş buharlaşır."],
"Soğutucuda havayı serinleten, keçedeki suyun buharlaşırken havadan ısı almasıdır. Pencereler kapalıyken buharlaşan su depoda kalır ve havanın nemi artar. Nemli havada buharlaşma yavaşlar, havadan alınan ısı azalır. Bu yüzden böyle soğutucular, kuru havanın sürekli girebildiği yerlerde iyi çalışır.",kurgu="KG5")
# 47
q("deney_tasarimi","uzun şıklı","zor",
"Gökhan, \"Su donarken çevresine ısı verir.\" fikrini dondurucu kullanarak sınamak istiyor. Elinde özdeş iki kapalı kutu, iki özdeş termometre ve su dolu bir şişe var.\n\n**Gökhan'ın bu fikri sınamak için yapması gereken en uygun deney hangisidir?**",
["Kutulardan birine su dolu şişeyi, ötekine aynı büyüklükte boş bir şişe koyup ikisini dondurucuya yerleştirmek ve kutuların içindeki hava sıcaklığını düzenli aralıklarla karşılaştırmak",
 "Su dolu şişeyi dondurucuya koyup donduktan sonra şişenin kaç derece olduğunu bir kez ölçmek",
 "Bir kutuya su dolu şişe koyup dondurucuya, ötekini buzdolabının alt rafına koymak ve kutuların sıcaklıklarını karşılaştırmak",
 "Su dolu şişeyi önce dondurucuya, sonra güneşe koyup buzun ne kadar sürede eridiğini ölçmek"],
[None,"Tek ölçüm karşılaştırma sağlamaz; donma sırasında ısı verildiğini göstermek için kontrol düzeneği gerekir.",
 "İki kutu farklı sıcaklıktaki yerlere konmuştur; fark sudan değil ortamdan kaynaklanır.",
 "Bu deney erimeyi inceler; donma sırasında ısı verildiğini göstermez."],
"Fikri sınamak için iki düzenekte tek bir fark bulunmalıdır: birinde donan su olmalı, ötekinde olmamalıdır. Su dolu şişenin bulunduğu kutudaki hava, su donarken bir süre daha yavaş soğur; boş şişeli kutunun havası ise hızla soğur. C seçeneği en güçlü çeldiricidir: iki kutu kullanılmıştır ama ortamları farklıdır.")
# 48
GEM["P48"]=("""One panel: a small home bathroom just after a hot shower, steam in the air. A large rectangular wall mirror above the sink is completely fogged with white mist EXCEPT for a clearly defined clear RECTANGLE in the middle of the mirror, through which the reflection of the room is sharply visible. Behind that middle area, a thin electric heating pad is attached to the back of the mirror, with a small cable going to a wall socket (seen at the side). No people, no text, no numbers.""",[])
q("neden_sonuc","görselli","orta",
"Bir otel, banyolarındaki aynaların arkasına ince elektrikli ısıtıcı pedler yerleştiriyor. Sıcak duştan sonra aynalardan birinin görüntüsü fotoğraftaki gibidir.\n\n**Aynanın orta bölümünün buğulanmamasının nedeni nedir?**",
["Bu bölüm ısıtıldığı için yüzeyi sıcaktır; su buharı sıcak yüzeyde yoğuşmaz.",
 "Bu bölümde su buharı yoğuşur, ama ısı vererek hemen donar.",
 "Isıtıcı, banyodaki havada bulunan su buharını yok eder.",
 "Bu bölümde yoğuşma ısı aldığı için ayna soğur ve buğu tutmaz."],
[None,"Banyo sıcaktır; aynada donma olmaz. Ayrıca buz tabakası da görüntüyü bulanıklaştırırdı.",
 "Isıtıcı su buharını yok etmez; aynanın öteki bölümleri buğulanmaya devam etmektedir.",
 "Yoğuşma ısı almaz, ısı verir; ayrıca açık bölümde yoğuşma hiç olmamıştır."],
"Buğu, banyodaki su buharının kendisinden daha soğuk olan ayna yüzeyinde yoğuşmasıyla oluşur. Fotoğrafta yalnız arkasında ısıtıcı ped bulunan orta bölüm açıktır; bu bölüm ısıtıldığı için yüzeyi sıcaktır ve su buharı burada yoğuşmaz. Isıtılmayan bölümler soğuk kaldığı için buğulanmıştır. C seçeneği, açık bölümün her yerde nemi yok ettiğini düşünen öğrencinin seçeceği çeldiricidir.","P48")
# 49
GEM["P49"]=("""Four panels side by side, each a small everyday scene, bright and clear. Panel 1: early morning, close-up of green grass blades covered with many round dew drops, the sun just rising. Panel 2: colourful washed clothes hanging on a clothesline in bright sun and wind, a few drops falling. Panel 3: a glass of lemonade with ice cubes that are clearly melting (rounded edges, smaller), on a sunny table. Panel 4: a cup of hot tea with steam rising from its surface. No people, no text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Bir öğrenci, \"Günlük Hayatta Hâl Değişimi\" sunumu için dört fotoğraf hazırlıyor ve her fotoğraftaki suyun çevresiyle yaptığı ısı alışverişini açıklayacak.\n\n**Fotoğraflardan hangisinde su çevresinden ısı <u>almaz</u>?**",
["1","2","3","4"],
[None,"2'de çamaşırlardaki su buharlaşmaktadır; buharlaşan su çevreden ısı alır.",
 "3'te buz erimektedir; eriyen buz içecekten ısı alır.",
 "4'te çayın yüzeyinden su buharlaşmaktadır; bu sırada çaydan ısı alınır."],
"1 numaralı fotoğraftaki çiy damlaları, havadaki su buharının soğuk çimenlerde yoğuşmasıyla oluşur; yoğuşan su buharı çevresine ısı verir. 2'de buharlaşma, 3'te erime, 4'te buharlaşma vardır; bu hâl değişimlerinde su çevresinden ısı alır. Çiyin yoğuşma olduğunu fark etmeyen öğrenci, 'su damlaları serinletir' düşüncesiyle yanılabilir.","P49",sira=True,dogru="1")
# 50
CIZ["P50"]=tablo(["Gün","Hava\nsıcaklığı (°C)","Bağıl\nnem (%)","Rüzgâr","Testideki\nsu (°C)"],[["1","32","30","var","22"],["2","32","30","yok","25"],["3","32","80","var","29"],["4","32","80","yok","31"]],gen=(5.8,2.0))
q("oncullu","öncüllü","zor",
"Bir köy evinde aynı toprak testi dört farklı günde aynı sıcaklıktaki suyla dolduruluyor ve öğle saatinde balkona konuyor. Üç saat sonra testideki suyun sıcaklığı ölçülüyor.\n\nI. Rüzgârlı günlerde testi suyu daha çok serinletmiştir.\nII. Nemli günlerde testi suyu daha az serinletmiştir.\nIII. Hava sıcaklığı arttıkça testi suyu daha çok serinletir.\n\n**Tablodaki ölçümler yukarıdaki yargılardan hangilerini destekler?**",
ONC,["II de desteklenir; 1 ile 3, 2 ile 4 karşılaştırıldığında nemli günlerde su daha sıcak kalmıştır.",None,
 "III sınanamaz; dört günde de hava sıcaklığı 32 °C'dir.",
 "I de desteklenir; 1 ile 2, 3 ile 4 karşılaştırıldığında rüzgârlı günlerde su daha serindir."],
"I için nemi aynı olan günler karşılaştırılır: 1. günde (rüzgârlı) su 22 °C, 2. günde (rüzgârsız) 25 °C'dir; 3 ve 4. günlerde de rüzgârlı gün daha serindir. II için rüzgârı aynı olan günlere bakılır: nemin %80 olduğu 3. günde su 29 °C, %30 olduğu 1. günde 22 °C'dir. III sınanamaz, çünkü tabloda hava sıcaklığı hiç değişmemiştir. Rüzgâr buharlaşmayı hızlandırır, nem yavaşlatır; serinleme de buharlaşma hızına bağlıdır.","P50",sira=True,dogru="I ve II")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: materials laid out neatly on a white lab bench, slightly from above. From left to right: four identical glass thermometers in a rack; a bag of cotton wool and rubber bands; three small dropper bottles with clear liquids (one water, one cologne, one cooking oil, no labels); a small electric desk fan; a digital stopwatch with a blank display; a notebook and pencil. Everything clearly separated. No people, no text, no numbers.""",[])
o("deney_tasarimi","orta",
"Okulun bilim şenliğinde bir grup, \"Bir sıvının buharlaşma hızı, yüzeyi ne kadar serinlettiğini etkiler mi?\" sorusunu araştıracak. Grubun kullanabileceği malzemeler fotoğrafta gösterilmiştir.",
[("Bu soruya uygun, sınanabilir bir hipotez yazınız.","Daha hızlı buharlaşan bir sıvı, ıslattığı termometre haznesini daha çok soğutur (ör. kolonya sudan, su da sıvı yağdan daha çok soğutur).",2,
  "Buharlaşma hızı ile soğuma arasındaki ilişkiyi yönüyle kuran ama örnek ya da karşılaştırma içermeyen cevap 1 puan; yalnız \"sıvılar serinletir\" diyen cevap 0 puan."),
 ("Fotoğraftaki malzemelerle deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: pamuğu ıslatan sıvının cinsi (su, kolonya, sıvı yağ). Bağımlı: termometrelerin belli bir süre sonraki sıcaklık düşüşü. Kontrol: pamuk miktarı, damlatılan sıvı miktarı, vantilatörün durumu (hepsinde aynı), bekleme süresi; dördüncü termometre kuru pamukla kontrol olarak kullanılır.",3,
  "Bağımsız ve bağımlı değişkenleri doğru verip kontrol değişkenlerinden en az ikisini yazmayan cevap 2 puan; yalnız bağımsız değişkeni doğru veren cevap 1 puan."),
 ("Deneyin adımlarını sırasıyla yazınız.","1) Dört termometrenin haznesine eşit miktarda pamuk sarmak. 2) Üç pamuğu eşit miktarda su, kolonya ve sıvı yağla ıslatmak, birini kuru bırakmak. 3) Başlangıç sıcaklıklarını yazmak, kronometreyi başlatmak. 4) Her dakika sıcaklıkları okumak. 5) 5-10 dakika sonra sıcaklık düşüşlerini ve pamukta kalan sıvıyı karşılaştırmak.",3,
  "Adımlar doğru sıralanmış ama eşit sıvı miktarı ya da kuru pamuklu kontrol termometresi belirtilmemişse 2 puan; yalnız \"sıvıları damlatıp ölçerim\" düzeyinde kalan cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=gr([([0,1,2,3,4,5,6],[25,25,25,25,25,25,25],"Cam sürahi"),([0,1,2,3,4,5,6],[25,22,20,19,18.5,18.5,18.5],"Toprak testi"),([0,1,2,3,4,5,6],[25,25,25,25,25,25,25],"Oda havası")],
              list(range(0,7,1)),list(range(14,29,2)),xl="Zaman (saat)",yl="Sıcaklık (°C)",gen=(5.2,3.0))
o("veri_grafik","orta",
"Sıcaklığı 25 °C'de sabit olan bir odaya, 25 °C'deki suyla doldurulmuş bir cam sürahi ile bir toprak testi konuyor. Altı saat boyunca kaplardaki suyun sıcaklığı ölçülüyor. (Cam sürahi ile oda havasının çizgileri üst üste gelmiştir.)",
[("Grafikteki verilerle iki kaptaki suyu karşılaştırınız.","Cam sürahideki su 6 saat boyunca 25 °C'de, yani oda sıcaklığında kalmıştır. Toprak testideki su 4. saatte 18,5 °C'ye inmiş ve orada sabitlenmiştir; oda sıcaklığından 6,5 °C daha serindir.",2,
  "Karşılaştırmayı doğru yapıp grafikten değer kullanmayan cevap 1 puan."),
 ("Toprak testideki suyun oda sıcaklığının altına inmesini hâl değişimi ve ısı alışverişiyle açıklayınız.","Testinin gözeneklerinden sızan su dış yüzeyde buharlaşır. Buharlaşma ısı alan bir hâl değişimidir; gereken ısı testiden ve içindeki sudan alınır, bu yüzden su oda sıcaklığının altına iner.",3,
  "Buharlaşmayı adlandırıp ısının testiden alındığını belirtmeyen cevap 2 puan; yalnız \"testi soğutur\" ya da \"soğukluk verir\" diyen cevap 0 puan, yalnız \"gözeneklerden su sızar\" diyen cevap 1 puan."),
 ("Aynı deney nemi çok yüksek bir odada yapılsaydı toprak testinin grafiği nasıl değişirdi? Açıklayınız.","Testideki su daha az soğurdu; çizgi 18,5 °C'ye inmez, 25 °C'ye daha yakın kalırdı. Nemli havada buharlaşma yavaşlar ve testiden daha az ısı alınır.",2,
  "Daha az soğuyacağını söyleyip nedenini buharlaşmanın yavaşlamasına bağlamayan cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=buzdolabi()
o("model_benzetme","zor",
"Bir beyaz eşya servisi, buzdolabının nasıl soğuttuğunu müşterilerine şemayla anlatıyor. Akışkan, K, L ve M'den oluşan kapalı bir boru sisteminde dolaşmaktadır.",
[("Akışkanın K borularında geçirdiği hâl değişimini ve dondurucunun içiyle yaptığı ısı alışverişini açıklayınız.","K'de akışkan buharlaşır (sıvıdan gaza geçer). Buharlaşma ısı aldığı için akışkan dondurucunun içinden ısı alır ve içerisi soğur.",2,
  "Hâl değişimini doğru adlandırıp ısının yönünü belirtmeyen ya da ısının yönünü doğru verip hâl değişimini yanlış adlandıran cevap 1 puan."),
 ("Buzdolabının arkasındaki L borularının dokunulduğunda neden sıcak olduğunu açıklayınız.","L'de akışkan yoğuşur (gazdan sıvıya geçer); yoğuşma ısı verir, akışkan bu borularda mutfak havasına ısı verdiği için borular sıcaktır.",2,
  "Yoğuşmayı adlandırıp ısı verildiğini belirtmeyen cevap 1 puan."),
 ("Buzdolabının arkası duvara tamamen yapıştırılıp L borularının çevresinde hava dolaşamazsa buzdolabının çalışması nasıl etkilenir? Açıklayınız.","L'deki akışkan çevresine ısıyı kolay veremez, yoğuşma zorlaşır; akışkan yeterince soğuyamadığı için dondurucudan da daha az ısı alabilir. Buzdolabı daha zor soğutur ve daha çok enerji harcar.",3,
  "Isının dışarı verilemeyeceğini söyleyip soğutmanın zayıflayacağını belirtmeyen cevap 2 puan; yalnız \"buzdolabı bozulur\" ya da \"ısınır\" diyen cevap 1 puan.")],"P53")
# O4
GEM["P54"]=("""Two panels side by side, the same kitchen counter, the same cold soda can just taken out of the refrigerator (frosty cold, no logo, no text). Panel 1: a hot, humid summer day: the kitchen window is open showing green trees and bright sun; the can is completely covered with many water droplets that run down and form a small puddle. Panel 2: a dry winter day with a heater on: snow can be seen outside the closed window; the same cold can has only a very few tiny droplets, almost dry, no puddle. No people, no text, no numbers.""",["1","2"])
o("deney_yorumlama","orta",
"Buzdolabından çıkardığı soğuk teneke kutuyu bir yaz günü ve bir kış günü mutfak tezgâhına koyan Aslı, iki gündeki görüntüyü fotoğraflıyor.",
[("Kutunun dış yüzeyindeki damlacıkların nereden geldiğini ve hangi hâl değişimiyle oluştuğunu yazınız.","Damlacıklar mutfak havasındaki su buharından gelir; su buharı soğuk kutunun yüzeyine değince yoğuşur.",2,
  "Yoğuşmayı adlandırıp suyun kaynağını (havadaki su buharı) belirtmeyen cevap 1 puan; damlacıkların kutudan sızdığını söyleyen cevap 0 puan."),
 ("İki fotoğraf arasındaki farkın nedenini açıklayınız.","Yaz günü (1) hava sıcak ve nemlidir, havada çok su buharı vardır; bu yüzden çok yoğuşma olur. Kış günü (2) kalorifer açık ve hava kurudur; yoğuşacak su buharı az olduğu için çok az damlacık oluşur.",2,
  "Farkı havanın nemine bağlayıp fotoğraftaki ipuçlarıyla (yaz-kış, açık pencere-kalorifer) ilişkilendirmeyen cevap 1 puan."),
 ("Damlacıklar oluşurken kutudaki içeceğin sıcaklığı nasıl etkilenir? Gerekçesiyle yazınız.","İçecek daha hızlı ısınır; çünkü su buharı yoğuşurken kutuya ısı verir. Yaz gününde çok yoğuşma olduğundan içecek daha çabuk ılır.",3,
  "\"Isınır\" deyip yoğuşmanın ısı verdiğini gerekçe olarak yazmayan cevap 1 puan; yoğuşmanın ısı verdiğini yazıp içeceğe etkisini açıklamayan cevap 2 puan.")],"P54")
# O5 — deney tasarlatan
o("deney_tasarimi","zor",
"Kerim'in cep ısıtıcısında, oda sıcaklığında sıvı hâlde duran bir jel var. İçindeki metal pul bükülünce jel katılaşmaya başlıyor ve ısıtıcı ellerini ısıtıyor. Kerim, \"Jel katılaşırken çevresine ısı verir.\" fikrini sınamak istiyor. Elinde iki özdeş cep ısıtıcısı, iki özdeş bardak, iki termometre ve oda sıcaklığında su bulunuyor.",
[("Kerim'in kurması gereken iki düzeneği, aralarındaki tek farkı belirterek tarif ediniz.","İki bardağa eşit kütlede ve aynı sıcaklıkta su konur; her birine bir termometre ile bir cep ısıtıcısı yerleştirilir. Birinde metal pul bükülüp jelin katılaşması başlatılır, ötekinde pul bükülmez. Tek fark, jelin katılaşıp katılaşmamasıdır.",3,
  "İki düzeneği kurup suyun kütlesinin ya da ilk sıcaklığının eşit olması gerektiğini belirtmeyen cevap 2 puan; yalnız katılaşan ısıtıcılı düzeneği tarif eden cevap 1 puan."),
 ("Fikir doğruysa iki bardaktaki suyun sıcaklığının nasıl değişeceğini yazınız.","Jeli katılaşan ısıtıcının bulunduğu bardakta suyun sıcaklığı yükselir; öteki bardakta su oda sıcaklığında kalır.",2,
  "Yalnız katılaşan jelin bulunduğu bardaktaki değişimi yazıp öteki bardakla karşılaştırmayan cevap 1 puan."),
 ("Kullanılmış ısıtıcı, jeli yeniden sıvılaşsın diye sıcak suda bekletiliyor. Bunun nedenini ısı alışverişiyle açıklayınız.","Katı jelin erimesi ısı alan bir hâl değişimidir; gereken ısı sıcak sudan alınır. Jel sonra yeniden katılaşırken ısı verebilir.",2,
  "Jelin eridiğini yazıp erime için sıcak sudan ısı alındığını belirtmeyen cevap 1 puan.")])
# O6
CIZ["P55"]=tablo(["Gün","Hava\nsıcaklığı (°C)","Bağıl\nnem (%)","Koşu sonrası deri\nsıcaklığı (°C)","Tişörtteki\nter"],[["Pazartesi","30","30","34,0","kurumuş"],["Çarşamba","30","60","35,0","nemli"],["Cuma","30","90","36,5","sırılsıklam"]],gen=(6.0,1.6))
o("veri_grafik","orta",
"Bir atletizm antrenörü, aynı sporcunun aynı mesafeyi aynı hızla koştuğu üç günde ölçüm yapıyor.",
[("Tablodaki verilere göre havanın nemi ile koşu sonrası deri sıcaklığı arasındaki ilişkiyi yazınız.","Nem arttıkça koşu sonrası deri sıcaklığı yükselmiştir (%30'da 34,0 °C, %90'da 36,5 °C).",2,
  "İlişkinin yönünü doğru yazıp tablodan değer kullanmayan cevap 1 puan."),
 ("Cuma günü tişörtün sırılsıklam olmasına rağmen sporcunun en az serinlemesini açıklayınız.","Nem çok yüksek olduğu için ter buharlaşamamış, tişörtte birikmiştir. Ter ancak buharlaşırken vücuttan ısı alır; buharlaşmayan ter vücudu serinletmez.",3,
  "Terin buharlaşamadığını söyleyip serinlemenin buharlaşmaya bağlı olduğunu açıklamayan cevap 2 puan; yalnız \"çok terlemiş\" diyen cevap 0 puan."),
 ("Antrenör nemli günlerde sporcunun sağlığını korumak için ne yapmalıdır? Bir öneri yazınız.","Antrenmanı serin ve nemin düşük olduğu saatlere almak, temponun düşürülmesi, sık su molası ve gölgede dinlenme sağlanması.",2,
  "Geçerli bir öneri yazıp gerekçesini terin buharlaşmasıyla ilişkilendirmeyen cevap 1 puan.")],"P55")
# O7

GEM["P71"]=("""One photorealistic panel, outdoors on a very cold clear winter morning in snowy mountains: a cross-country skier in a dark blue jacket and dark hat, head and shoulders seen from the front at a slight angle. A dark knitted wool scarf covers the neck, mouth and nose. White frost and small ice crystals have built up ONLY on the part of the scarf right in front of the mouth and nose; the rest of the scarf (neck and sides) is dark and free of ice. A faint cloud of breath is visible in the air. No falling snow, no sun glare, no text, no logos, no numbers, no arrows.""",[])
o("neden_sonuc","orta",
"Sarıkamış'ta −20 °C'de kayak yapan Umut, bir saat sonra atkısının fotoğraftaki gibi değiştiğini görüyor. O gün hiç kar yağmamış, Umut da karın içine düşmemiştir.",
[("Umut'un nefesindeki su buharının atkıda buz olana kadar geçirdiği hâl değişimlerini, her birinde çevresiyle nasıl ısı alışverişi yaptığını belirterek yazınız.","Su buharı önce soğuk atkıda yoğuşup sıvı olur, sonra donup buza dönüşür. İki hâl değişiminde de su, atkıya ve havaya ısı verir.",3,
  "İki hâl değişimini doğru sırayla yazıp ısının yönünü yalnız birinde belirten cevap 2 puan; yalnız bir hâl değişimini yazan cevap 1 puan."),
 ("Buzun atkının yalnız bir bölümünde oluşmasını fotoğrafa dayanarak açıklayınız.","Buz yalnız ağız ve burnun önündedir; nefesle gelen nemli hava atkının bu bölümüne çarpar. Boynu saran bölüme nefes ulaşmadığı için orada yoğuşacak yeterli su buharı yoktur.",2,
  "Buzun ağız ve burun önünde olduğunu yazıp nefesteki su buharıyla ilişkilendirmeyen cevap 1 puan."),
 ("Umut sıcak kulübeye girip atkısını çıkarmadan oturursa atkıdaki buz ile yüzü arasındaki ısı alışverişini açıklayınız.","Buz erirken çevresinden, bu arada Umut'un yüzünden de ısı alır; eriyen su buharlaşırken de ısı almayı sürdürür. Bu yüzden Umut yüzünün üşüdüğünü hisseder.",2,
  "Buzun eriyeceğini yazıp ısının yüzden alındığını belirtmeyen cevap 1 puan.")],"P71")
# O8
o("gorus_degerlendirme","orta",
"Bir fen dersinde \"Kar yağarken hava neden biraz ılır?\" sorusu tartışılıyor.\nGamze: \"Kar oluşurken bulutlardaki su donar ve çevresine ısı verir; bu yüzden hava ılır.\"\nOrhan: \"Kar soğuk olduğu için havayı soğutur; kar yağarken havanın ılık hissedilmesi bir yanılsamadır.\"\nPınar: \"Kar erirken de çevresine ısı verir; bu yüzden karın eridiği günler de ılıktır.\"",
[("Hangi öğrencinin görüşü doğrudur? Gerekçesiyle açıklayınız.","Gamze; kar, bulutlardaki su damlacıklarının donmasıyla oluşur. Donma ısı veren bir hâl değişimi olduğundan çevreye ısı verilir ve hava biraz ılır.",2,
  "Gamze'yi seçip gerekçe yazmayan cevap 1 puan."),
 ("Pınar'ın görüşündeki yanılgıyı açıklayınız.","Kar erirken çevresine ısı vermez, çevresinden ısı alır. Bu yüzden karın eridiği günler genellikle daha soğuk hissedilir.",2,
  "Erimenin ısı aldığını söyleyip karın eridiği günün daha soğuk hissedildiği sonucuna varmayan cevap 1 puan."),
 ("Orhan'ın görüşünü bilimsel olarak düzeltiniz.","Soğukluk bir şeyden ötekine geçmez; ısı sıcaktan soğuğa akar. Kar yağarken havanın ılıması bir yanılsama değildir; kar oluşurken donan su havaya ısı verir.",3,
  "\"Soğukluk aktarımı\" yanılgısını düzeltip donmanın ısı verdiğini yazmayan cevap 2 puan; yalnız \"Orhan yanılıyor\" diyen cevap 0 puan, yalnız donmanın ısı verdiğini yazan cevap 1 puan.")])
# O9
CIZ["P57"]=gr([([0,1,2,3,4,5,6],[4,3,3,3,4,7,10],"Buz aküsü"),([0,1,2,3,4,5,6],[4,8,12,15,17,18,19],"Akü yok"),([0,1,2,3,4,5,6],[4,6,9,12,14,16,17],"Dondurulmuş taş")],
              list(range(0,7,1)),list(range(0,22,2)),xl="Zaman (saat)",yl="Beslenme çantası içi (°C)",gen=(5.2,3.1))
o("karsilastirma","zor",
"Bir öğrenci, buzdolabından çıkardığı özdeş üç beslenme çantasını sıcak bir sınıfa koyuyor. Çantalardan birine dondurucudan çıkardığı içi su dolu buz aküsü, birine aynı kütlede dondurucudan çıkardığı taş koyuyor, üçüncüsüne hiçbir şey koymuyor. Çantaların içindeki sıcaklığı saat saat ölçüyor.",
[("Hangi çanta içeriğini en uzun süre serin tutmuştur? Grafikten bir veriyle gösteriniz.","Buz aküsü konan çanta; içi 1. ile 3. saatler arasında 3 °C civarında kalmış, 6. saatte bile 10 °C'dir. Öteki çantalar 6. saatte 17-19 °C'ye ulaşmıştır.",2,
  "Doğru çantayı seçip grafikten değer okumayan cevap 1 puan."),
 ("Buz aküsü ile dondurulmuş taş aynı kütlede ve aynı sıcaklıkta olduğu hâlde neden farklı sonuç verdiğini açıklayınız.","Buz aküsündeki buz erirken çevresinden, yani çantanın içinden ısı alır; bu yüzden çanta uzun süre serin kalır. Taş eriyip hâl değiştirmediği için yalnız ısınırken ısı alır ve çok daha az ısı alabilir.",3,
  "Buzun erirken ısı aldığını söyleyip taşın hâl değiştirmediğini belirtmeyen cevap 2 puan; yalnız \"buz daha soğuktur\" diyen cevap 0 puan, yalnız erimeden söz eden cevap 1 puan."),
 ("Buz aküsünün çizgisinin 4. saatten sonra neden hızla yükselmeye başladığını açıklayınız.","Akünün içindeki buzun tamamı erimiştir; artık erime için ısı alınmadığından çantanın içi hızla ısınır.",2,
  "Buzun bittiğini söyleyip ısı alımının azaldığını açıklamayan cevap 1 puan.")],"P57")
# O10
GEM["P58"]=("""Two panels side by side in a hot, dry, sunny desert-like landscape with a dirt path. Both show the same hiker with the same backpack and clothes walking in the sun. Panel 1: the hiker wears a wide-brimmed cotton hat and a cotton scarf around the neck that are both visibly SOAKED with water (dark, dripping), and looks comfortable. Panel 2: the same hiker wears the same hat and scarf but completely DRY, and looks hot and tired, wiping the forehead. No text, no numbers.""",["1","2"])
o("neden_sonuc","kolay",
"Sıcak ve kuru bir bölgede yürüyüş yapan bir dağcı, iki farklı günde yanındaki şapka ve atkıyı farklı biçimde kullanıyor.",
[("Dağcı hangi fotoğrafta daha serin hissetmektedir? Nedenini hâl değişimiyle açıklayınız.","1. fotoğrafta; ıslak şapka ve atkıdaki su buharlaşırken gereken ısıyı dağcının başından ve boynundan alır, dağcı serinler.",2,
  "Doğru fotoğrafı seçip buharlaşmanın ısı aldığını açıklamayan cevap 1 puan."),
 ("Bu yöntem kuru bölgede mi, nemli bir ormanda mı daha etkilidir? Gerekçesiyle yazınız.","Kuru bölgede daha etkilidir; kuru havada su daha hızlı buharlaşır ve vücuttan daha çok ısı alınır. Nemli havada buharlaşma yavaştır.",2,
  "Kuru bölgeyi seçip gerekçe yazmayan cevap 1 puan."),
 ("Dağcının şapkasını ve atkısını ne zaman yeniden ıslatması gerektiğini nedeniyle yazınız.","Kumaşlar kurumaya başladığında yeniden ıslatmalıdır; buharlaşacak su bittiğinde vücuttan ısı alınması da durur.",2,
  "Kuruyunca ıslatılması gerektiğini söyleyip nedenini yazmayan cevap 1 puan.")],"P58")
# O11
CIZ["P59"]=kartlar(["Ateşli hastanın alnına ıslak bez konması","Kışın narenciye bahçelerine su püskürtülmesi","Yazın balkona toprak testi konması",
                    "Sıcak çayın üflenerek içilmesi","Kış gecesi meyve deposuna su kovaları bırakılması","Buhar kazanıyla binaların ısıtılması"],
                   et=["1","2","3","4","5","6"],sutun=2,w=28,gen=(6.0,2.9))
o("karsilastirma","orta",
"Bir fen öğretmeni, hâl değişimlerindeki ısı alışverişinden yararlanılan altı günlük yaşam uygulamasını kartlara yazıyor.",
[("Kartları \"buharlaşmanın ısı almasından yararlanılan\" ve \"suyun ısı vermesinden yararlanılan\" uygulamalar olarak iki gruba ayırınız.","Buharlaşmanın ısı almasından yararlanılanlar: 1, 3, 4. Suyun ısı vermesinden yararlanılanlar: 2, 5, 6.",3,
  "Bir kartı yanlış gruba koyan cevap 2 puan; iki kartı yanlış gruba koyan cevap 1 puan."),
 ("6 numaralı karttaki uygulamada ısı veren hâl değişimi nedir? Kısaca açıklayınız.","Yoğuşma; kazanda üretilen su buharı radyatörlerde yoğuşur ve yoğuşurken odalara ısı verir.",2,
  "Yoğuşmayı adlandırıp nerede ve nasıl ısı verildiğini açıklamayan cevap 1 puan."),
 ("2 ve 5 numaralı kartlardaki uygulamaların ortak noktasını yazınız.","İkisinde de su donarken çevresine ısı verir; bu ısı, meyvelerin bulunduğu yerin sıcaklığının 0 °C'nin altına hızla düşmesini önler.",2,
  "Donmayı ortak nokta olarak yazıp amacını belirtmeyen cevap 1 puan.")],"P59")
# O12 — deney tasarlatan
GEM["P60"]=("""One panel: lab materials on a white bench, seen from slightly above: two identical glass thermometers on small stands, a roll of white cotton cloth and scissors, a beaker of water, a small electric desk fan, a cardboard screen that can be placed between the fan and a thermometer, a digital stopwatch with a blank display, and a notebook. No people, no text, no numbers.""",[])
o("deney_tasarimi","zor",
"Bir öğrenci grubu, \"Rüzgâr, ıslak bir yüzeyin buharlaşmayla serinlemesini nasıl etkiler?\" sorusunu fotoğraftaki malzemelerle araştıracak.",
[("Deney düzeneğini tarif ediniz.","İki termometrenin haznesi eşit büyüklükte, eşit miktarda suyla ıslatılmış bezle sarılır. Vantilatör çalıştırılır; termometrelerden biri vantilatörün rüzgârını alır, ötekinin önüne karton perde konarak rüzgâr alması engellenir. İki termometre aynı odadadır.",3,
  "İki termometrenin ıslak bezle sarıldığını ve yalnız birinin rüzgâr aldığını belirten ama bezlerin eşit ıslatıldığını belirtmeyen cevap 2 puan; yalnız tek termometreli düzenek tarif eden cevap 1 puan."),
 ("Deneyde toplanacak verileri ve bunların nasıl düzenleneceğini yazınız.","İki termometrenin sıcaklıkları eşit aralıklarla (ör. her dakika) okunur; zaman ve sıcaklık sütunlarından oluşan bir tabloya yazılıp aynı kâğıda iki çizgili grafik çizilir.",2,
  "Ölçülecek niceliği ve aralığı yazıp verilerin düzenlenmesini belirtmeyen cevap 1 puan."),
 ("Rüzgâr serinlemeyi artırıyorsa sonuçlarda ne görülmesi beklenir? Nedenini açıklayınız.","Rüzgâr alan termometrenin sıcaklığı daha hızlı ve daha çok düşer. Rüzgâr bezdeki suyun buharlaşmasını hızlandırır; buharlaşan su hazneden daha çok ısı alır.",2,
  "Beklenen sonucu yazıp nedenini buharlaşmanın hızlanmasına bağlamayan cevap 1 puan.")],"P60")
# O13
CIZ["P61"]=cbk(["Gölge,\nrüzgârlı","Güneş,\nrüzgârsız","Gölge,\nrüzgârsız","Kapalı\nbanyo"],[3.5,5,7,12],"Deri sıcaklığının normale\ndönme süresi (dk)",gen=(4.8,3.1),ylim=(0,14),renk="#ffb74d")
o("veri_grafik","orta",
"Sıcak bir günde aynı kişi kolunu ıslatıp dört farklı ortamda bekliyor. Islak kolun deri sıcaklığı önce düşüyor; kol kurudukça deri sıcaklığı normale dönüyor. Sütun grafiğinde her ortamda deri sıcaklığının normale dönme süresi verilmiştir.",
[("Grafiğe göre kol en hızlı hangi ortamda kurumuştur? Nasıl anladığınızı açıklayınız.","Gölge ve rüzgârlı ortamda (3,5 dk); deri sıcaklığı en kısa sürede normale dönmüştür, bu da buharlaşacak suyun en çabuk bittiğini gösterir.",2,
  "Doğru ortamı seçip sürenin kuruma ile ilişkisini açıklamayan cevap 1 puan."),
 ("Kapalı banyoda sürenin en uzun olmasının nedenini açıklayınız.","Kapalı banyonun havası nemli ve rüzgârsızdır; su yavaş buharlaşır, bu yüzden kol geç kurur.",2,
  "Nemi ya da rüzgârsızlığı belirtip buharlaşmanın yavaşladığını yazmayan cevap 1 puan."),
 ("Islak kolun deri sıcaklığının önce düşmesini ısı alışverişiyle açıklayınız.","Koldaki su buharlaşırken gereken ısıyı deriden alır; deri ısı kaybettiği için sıcaklığı düşer.",2,
  "Buharlaşmayı adlandırıp ısının deriden alındığını belirtmeyen cevap 1 puan.")],"P61")
# O14
o("varsayim","zor",
"Bir öğretmen sınıfa şu soruyu yöneltiyor: \"Suyun buharlaşırken çevresinden ısı aldığı, ama yoğuşurken çevresine hiç ısı vermediği bir dünya düşünelim.\"",
[("Bu dünyada buhar yanıkları ile kaynar su yanıkları nasıl karşılaştırılırdı? Açıklayınız.","Buhar yanıkları kaynar su yanıklarından daha ağır olmazdı; çünkü buhar deride yoğuşurken ek ısı vermezdi.",2,
  "Farkın ortadan kalkacağını söyleyip yoğuşmanın ısı vermemesiyle ilişkilendirmeyen cevap 1 puan."),
 ("Bu dünyada buharla çalışan kalorifer sistemlerinin işe yarayıp yaramayacağını nedeniyle açıklayınız.","Yaramazdı ya da çok az ısıtırdı; çünkü buhar radyatörlerde yoğuşurken odaya ısı vermezdi.",2,
  "Yaramayacağını söyleyip nedenini yazmayan cevap 1 puan."),
 ("Bu dünyada terleme vücudu serinletir miydi? Gerekçesiyle yazınız.","Serinletirdi; çünkü varsayımda buharlaşmanın ısı alması değişmemiştir. Ter buharlaşırken yine vücuttan ısı alır.",3,
  "\"Serinletir\" deyip buharlaşmanın etkilenmediğini açıklamayan cevap 1 puan; buharlaşmanın ısı aldığını yazıp varsayımla ilişkisini kurmayan cevap 2 puan.")])
# O15
CIZ["P62"]=tablo(["Yöntem","6 saat sonra sebze\nsıcaklığı (°C)","6 saatte su\nkaybı (%)","Günlük\nmaliyet"],[["Açık tezgâh","31","8","yok"],["Plastik örtü","33","2","düşük"],["Su sisleme","24","1","düşük"],["Buzlu kasa","10","1","yüksek"]],gen=(6.0,2.0))
o("karar","orta",
"Bir semt pazarındaki sebzeci, sıcak günlerde yeşil yaprakları ve sebzeleri taze tutmak için dört yöntem deniyor. Pazarın havası 32 °C'dir.",
[("Su sisleme yönteminde sebzelerin hava sıcaklığından daha serin kalmasını açıklayınız.","Sebzelerin üzerine püskürtülen ince su zerrecikleri buharlaşırken gereken ısıyı sebzelerden ve çevredeki havadan alır; bu yüzden sebzeler 24 °C'de kalır.",2,
  "Buharlaşmayı adlandırıp ısının sebzelerden alındığını belirtmeyen cevap 1 puan."),
 ("Plastik örtü altındaki sebzelerin açık tezgâhtakilerden bile daha sıcak olmasının nedenini açıklayınız.","Plastik örtü buharlaşmayı engeller; sebzelerden su buharlaşamadığı için serinleme olmaz, ayrıca örtünün altında ısı birikir.",2,
  "Buharlaşmanın engellendiğini yazıp serinlemenin ortadan kalktığıyla ilişkilendirmeyen cevap 1 puan."),
 ("Sebzeci, maliyeti düşük tutarak sebzeleri hem serin hem taze tutmak istiyor. Hangi yöntemi seçmelidir? Tablodan iki veriyle gerekçelendiriniz.","Su sisleme; maliyeti düşüktür, sebzeleri 24 °C'de tutmuş ve su kaybını %1'de bırakmıştır. Buzlu kasa daha serin tutsa da maliyeti yüksektir.",3,
  "Su sislemeyi seçip yalnız bir veriyle gerekçelendiren cevap 2 puan; yöntemi gerekçesiz seçen cevap 1 puan.")],"P62")
