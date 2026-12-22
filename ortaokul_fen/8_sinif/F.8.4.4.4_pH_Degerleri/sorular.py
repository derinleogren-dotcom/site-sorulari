KOD="F.8.4.4.4"; AD="Maddelerin asitlik ve bazlık durumlarına ilişkin pH değerlerini kullanarak çıkarımda bulunur."
from ciz import *
# ---- asit-baz ünitesine özgü çizim yardımcıları (tüp, beher, ayraç kâğıdı, pH cetveli, renk tablosu, ağaç, kart, grafik)
import matplotlib.colors as mc, matplotlib.ticker as _mt, re as _re
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch, Ellipse, Circle
RN={"pembe":"#f48fb1","kırmızı":"#e53935","pembe-kırmızı":"#ec407a","mor":"#8e44ad","açık mor":"#b39ddb","mavi":"#1e88e5",
    "yeşil":"#43a047","sarı":"#fdd835","açık sarı":"#fff59d","renksiz":"#eef5fb","turuncu":"#fb8c00","kahve":"#8d4a2f",
    "kırmızı-kahve":"#a0402a","koyu kahve":"#5d3a1a","açık kahve":"#c8935a","mavi-yeşil":"#26a69a","lacivert":"#283593",
    "gri":"#9e9e9e","beyaz":"#ffffff","bulanık":"#e0e0d8","amber":"#d98b1e","koyu yeşil":"#2e7d32","sarı-yeşil":"#c0ca33"}
def _r(c): return RN.get(c,c)
def _koyu(c): return sum(mc.to_rgb(_r(c)))<1.6
def tup_ciz(ax,x,renk="renksiz",et="",ust="",dolu=.62,kab=0,cisim=None,h=2.2,w=.55,fs=9):
    """Deney tüpü: renk sıvı rengi, kab kabarcık sayısı, cisim (renk) dibe konmuş şerit."""
    y0=.3; L=h*dolu
    ax.add_patch(Rectangle((x-w/2,y0+w/2),w,L-w/2,fc=_r(renk),ec="none",zorder=2))
    ax.add_patch(Wedge((x,y0+w/2),w/2,180,360,fc=_r(renk),ec="none",zorder=2))
    ax.plot([x-w/2,x-w/2],[y0+w/2,y0+h],c="#444",lw=1.4,zorder=4); ax.plot([x+w/2,x+w/2],[y0+w/2,y0+h],c="#444",lw=1.4,zorder=4)
    ax.add_patch(matplotlib.patches.Arc((x,y0+w/2),w,w,theta1=180,theta2=360,color="#444",lw=1.4,zorder=4))
    ax.plot([x-w/2-.06,x+w/2+.06],[y0+h,y0+h],c="#444",lw=1.4,zorder=4)
    if cisim: ax.add_patch(Rectangle((x-.07,y0+.12),.14,L*.55,fc=_r(cisim),ec="#333",lw=.8,zorder=3))
    rr=np.random.RandomState(int(x*10)+kab)
    for i in range(kab):
        ax.add_patch(Circle((x+rr.uniform(-w/2+.1,w/2-.1),y0+rr.uniform(.35,L-.05)),.045,fc="white",ec="#555",lw=.6,zorder=3))
    if et: ax.text(x,y0-.12,et,ha="center",va="top",fontsize=fs,weight="bold")
    if ust: ax.text(x,y0+h+.12,ust,ha="center",va="bottom",fontsize=fs-.5)
def tupler(liste,baslik="",gen=None,ara=1.25,fs=9):
    """liste: dict(renk, et, ust, dolu, kab, cisim)"""
    n=len(liste)
    def f(ax):
        for i,t in enumerate(liste): tup_ciz(ax,i*ara,fs=fs,**t)
        alt=max(t.get("et","").count("\n") for t in liste); ust=max(t.get("ust","").count("\n") for t in liste) if any(t.get("ust") for t in liste) else -1
        ax.set_xlim(-.75,(n-1)*ara+.75); ax.set_ylim(-.45-.3*alt,2.75+(.35+.28*ust if ust>=0 else 0)); ax.set_aspect("equal"); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen or (min(1.15*n+.6,6),3.0))
def beher_ciz(ax,x,sivi="renksiz",et="",ust="",cisim=None,kab=0,boyut=1.0,dolu=.6,fs=9,cisim_renk="#b0bec5"):
    """Beher: cisim 'şerit' | 'parça' | 'yumurta' | 'tel' | 'kumaş' | None"""
    w=1.3*boyut; h=1.5*boyut; y0=.3
    ax.add_patch(Rectangle((x-w/2,y0),w,h*dolu,fc=_r(sivi),ec="none",alpha=.85,zorder=2))
    ax.plot([x-w/2,x-w/2,x+w/2,x+w/2],[y0+h,y0,y0,y0+h],c="#444",lw=1.5,zorder=4)
    ax.plot([x-w/2,x-w/2-.08],[y0+h,y0+h+.06],c="#444",lw=1.5,zorder=4)
    for k in range(1,4): ax.plot([x+w/2-.18,x+w/2],[y0+h*k/4.4,y0+h*k/4.4],c="#777",lw=.8,zorder=4)
    rr=np.random.RandomState(int(abs(x)*7)+kab)
    if cisim=="şerit": ax.add_patch(Rectangle((x-.08,y0+.03),.16,h*dolu*.75,fc=cisim_renk,ec="#333",lw=.8,zorder=3)); bx=(x-.25,x+.25); by=(y0+.15,y0+h*dolu-.05)
    elif cisim=="tel": ax.plot([x-.25,x-.1,x+.05,x+.2],[y0+.05,y0+h*dolu*.6,y0+.08,y0+h*dolu*.55],c=cisim_renk,lw=2.4,zorder=3); bx=(x-.3,x+.3); by=(y0+.15,y0+h*dolu-.05)
    elif cisim=="parça": ax.add_patch(Polygon([(x-.3,y0+.02),(x-.22,y0+.28),(x+.05,y0+.34),(x+.3,y0+.2),(x+.26,y0+.02)],fc=cisim_renk,ec="#333",lw=.8,zorder=3)); bx=(x-.3,x+.3); by=(y0+.35,y0+h*dolu-.05)
    elif cisim=="yumurta": ax.add_patch(Ellipse((x,y0+.3),.42,.55,fc=cisim_renk,ec="#333",lw=.8,zorder=3)); bx=(x-.3,x+.3); by=(y0+.2,y0+h*dolu-.05)
    elif cisim=="kumaş": ax.add_patch(Rectangle((x-.35,y0+.03),.7,.12,fc=cisim_renk,ec="#333",lw=.8,zorder=3)); bx=(x-.35,x+.35); by=(y0+.2,y0+h*dolu-.05)
    else: bx=(x-w/2+.1,x+w/2-.1); by=(y0+.1,y0+h*dolu-.05)
    for i in range(kab): ax.add_patch(Circle((rr.uniform(*bx),rr.uniform(*by)),.045,fc="white",ec="#555",lw=.6,zorder=5))
    if et: ax.text(x,y0-.1,et,ha="center",va="top",fontsize=fs,weight="bold")
    if ust: ax.text(x,y0+h+.12,ust,ha="center",va="bottom",fontsize=fs-.5)
def beherler(liste,baslik="",gen=None,ara=1.75,fs=9):
    n=len(liste)
    def f(ax):
        for i,b in enumerate(liste): beher_ciz(ax,i*ara,fs=fs,**b)
        alt=max(b.get("et","").count("\n") for b in liste); ust=max(b.get("ust","").count("\n") for b in liste) if any(b.get("ust") for b in liste) else -1
        ax.set_xlim(-.9,(n-1)*ara+.9); ax.set_ylim(-.45-.28*alt,2.0+(.35+.27*ust if ust>=0 else 0)); ax.set_aspect("equal"); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen or (min(1.6*n+.5,6),2.8))
def kagitlar(liste,baslik="",gen=None,fs=9):
    """Ayraç kâğıdı şeritleri: dict(once, sonra, et, ust). Alt yarı sıvıya batırılan kısımdır."""
    n=len(liste)
    def f(ax):
        for i,k in enumerate(liste):
            x=i*1.2
            ax.add_patch(Rectangle((x-.25,1.0),.5,1.2,fc=_r(k["once"]),ec="#444",lw=1,zorder=2))
            ax.add_patch(Rectangle((x-.25,.2),.5,.8,fc=_r(k.get("sonra",k["once"])),ec="#444",lw=1,zorder=2))
            ax.plot([x-.33,x+.33],[1.0,1.0],"--",c="#555",lw=.8,zorder=3)
            if k.get("et"): ax.text(x,.08,k["et"],ha="center",va="top",fontsize=fs,weight="bold")
            if k.get("ust"): ax.text(x,2.3,k["ust"],ha="center",va="bottom",fontsize=fs-.5)
        alt=max(k.get("et","").count("\n") for k in liste)
        ax.text((n-1)*1.2+.45,1.0,"ıslatılan\nkısım ↓",fontsize=7.5,va="center",ha="left",color="#555")
        ax.set_xlim(-.6,(n-1)*1.2+1.35); ax.set_ylim(-.35-.28*alt,2.75); ax.set_aspect("equal"); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen or (min(1.05*n+1.2,6),2.9))
PHR=["#d50000","#ff1744","#ff6d00","#ff9100","#ffc400","#ffea00","#c6ff00","#76d275","#26a69a","#00acc1","#1e88e5","#3949ab","#5e35b1","#6a1b9a","#4a148c"]
def ph_cetvel(isaret=(),renkli=True,sayi=True,bolge=True,baslik="",gen=(6,2.2),ok_alt=()):
    """isaret: [(pH, yazı)] cetvelin üstünde; ok_alt: [(pH, yazı)] altında."""
    def f(ax):
        for i in range(15): ax.add_patch(Rectangle((i-.5,0),1,.6,fc=PHR[i] if renkli else "#f5f5f5",ec="#333",lw=.8))
        if sayi:
            for i in range(15): ax.text(i,.3,str(i),ha="center",va="center",fontsize=9,weight="bold",color="white" if renkli and i not in (5,6,7) else "#222")
        if bolge:
            ax.annotate("",(-.5,-.25),(6.5,-.25),arrowprops=dict(arrowstyle="->",lw=1.2)); ax.text(1.9,-.32,"asitlik artar",ha="center",va="top",fontsize=8.5)
            ax.annotate("",(14.5,-.25),(7.5,-.25),arrowprops=dict(arrowstyle="->",lw=1.2)); ax.text(13,-.32,"bazlık artar",ha="center",va="top",fontsize=8.5)
            ax.text(7,-.32,"nötr",ha="center",va="top",fontsize=8.5)
        sv=sorted(isaret)
        for j,(p,y) in enumerate(sv):
            hy=.95+.42*(j%2)
            ax.annotate(y,(p,.62),(p,hy),ha="center",va="bottom",fontsize=8.5,arrowprops=dict(arrowstyle="-|>",lw=1,color="#333"))
        for j,(p,y) in enumerate(sorted(ok_alt)):
            hy=-.95-.4*(j%2)
            ax.annotate(y,(p,-.02),(p,hy),ha="center",va="top",fontsize=8.5,arrowprops=dict(arrowstyle="-|>",lw=1,color="#333"))
        ax.set_xlim(-.8,14.8); ax.set_ylim(-1.75 if ok_alt else -.75,1.9 if sv else .8); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen)
def renk_tablo(bas,satir,gen=None,fs=9,ilk_gen=1.9,gen_h=1.45):
    """bas: başlıklar; satir: hücreler. Hücre 'renk:<ad>' ise o renkte boyanır ve adı yazılır."""
    nr=len(satir)+1; nc=len(bas)
    def f(ax):
        ws=[ilk_gen]+[gen_h]*(nc-1); xs=np.cumsum([0]+ws)
        for i in range(nr):
            for j in range(nc):
                y=(nr-1-i)*.6; v=bas[j] if i==0 else satir[i-1][j]; fc="#dbe8f5" if i==0 else "white"; tc="#222"
                if isinstance(v,str) and v.startswith("renk:"):
                    v=v[5:]; fc=_r(v); tc="white" if _koyu(v) else "#222"
                ax.add_patch(Rectangle((xs[j],y),ws[j],.6,fc=fc,ec="#333",lw=1))
                ax.text(xs[j]+ws[j]/2,y+.3,v,ha="center",va="center",fontsize=fs,weight="bold" if i==0 or j==0 else "normal",color=tc)
        ax.set_xlim(-.05,xs[-1]+.05); ax.set_ylim(-.05,nr*.6+.05); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,(ilk_gen+gen_h*(nc-1))*.9+.3),.55*nr+.3))
def agac(ifade,gen=(6,4.4)):
    """Tanılayıcı dallanmış ağaç: ifadeler (I, II, III) üstte yazılı; I -> II -> III, 8 çıkış. Üst dal D, alt dal Y."""
    def f(ax):
        def kutu(x,y,t): ax.text(x,y,t,ha="center",va="center",fontsize=10,weight="bold",bbox=dict(boxstyle="round,pad=.3",fc="#e3f2fd",ec="#1565c0"))
        def kol(a,b,t,ust):
            ax.plot([a[0]+.3,b[0]-.3],[a[1],b[1]],c="#555",lw=1.2)
            ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+(.13 if ust else -.13),t,ha="center",va="bottom" if ust else "top",fontsize=9,weight="bold",color="#2e7d32" if t=="D" else "#c62828")
        for i,t in enumerate(ifade):
            ax.text(-.4,4.35-.5*i,f"{'I'*(i+1) if i<3 else i+1}. {t}",ha="left",va="center",fontsize=9)
        ax.add_patch(FancyBboxPatch((-.5,4.35-.5*(len(ifade)-1)-.28),7.6,.5*(len(ifade)-1)+.56,boxstyle="round,pad=.02",fc="#fafafa",ec="#999",lw=.8,zorder=0))
        kutu(0,0,"I"); k2=[(2,1.6),(2,-1.6)]
        for k,u in zip(k2,(1,0)): kol((0,0),k,"D" if u else "Y",u); kutu(*k,"II")
        n=1
        for k in k2:
            for dy,u in ((.8,1),(-.8,0)):
                k3=(4,k[1]+dy); kol(k,k3,"D" if u else "Y",u); kutu(*k3,"III")
                for dy2,u2 in ((.38,1),(-.38,0)):
                    e=(6,k3[1]+dy2); kol(k3,e,"D" if u2 else "Y",u2)
                    ax.text(e[0]+.05,e[1],f"{n}. çıkış",ha="left",va="center",fontsize=8.5); n+=1
        ax.set_xlim(-.6,7.2); ax.set_ylim(-2.8,4.75); ax.axis("off")
    return (f,gen)
def kartlar(liste,sutun=3,gen=None,fs=8.5,renk="#fffde7",kenar="#f9a825",h=1.0):
    """Bilgi kartları: (başlık, metin). Metin satırları \\n ile."""
    n=len(liste); sat=(n+sutun-1)//sutun
    def f(ax):
        for i,(b,m) in enumerate(liste):
            x=(i%sutun)*2.1; y=-(i//sutun)*(h+.3)
            ax.add_patch(FancyBboxPatch((x,y),1.9,h,boxstyle="round,pad=.04",fc=renk,ec=kenar,lw=1.3))
            ax.text(x+.95,y+h-.12,b,ha="center",va="top",fontsize=fs+.5,weight="bold")
            ax.text(x+.95,y+h-.38,m,ha="center",va="top",fontsize=fs-.5,linespacing=1.25)
        ax.set_xlim(-.1,sutun*2.1-.1); ax.set_ylim(-(sat-1)*(h+.3)-.1,h+.1); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,2.0*sutun),(h+.3)*sat*.95+.2))
def _vir(fn,x=False):
    def g(ax):
        fn(ax); ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        if x: ax.xaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return g
def cizgiler(x,ys,etik,xl,yl,stil=("-o","-s","-^","-d"),ylim=None,xlim=None,gen=(5.2,3),yatay=None,yatay_et="",xt=None):
    def f(ax):
        for y,e,s_ in zip(ys,etik,stil): ax.plot(x if not isinstance(x[0],(list,tuple)) else x[ys.index(y)],y,s_,label=e)
        if xt is not None: ax.set_xticks(xt)
        else: ax.set_xticks(x)
        ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.35)
        if ylim: ax.set_ylim(*ylim)
        if xlim: ax.set_xlim(*xlim)
        if yatay is not None: ax.axhline(yatay,c="#777",ls="--",lw=1,label=yatay_et or None)
        if len(ys)>1 or etik[0] or yatay_et: ax.legend(fontsize=8,loc="lower center",bbox_to_anchor=(.5,1.0),ncol=3,frameon=False)
        ax.spines[["top","right"]].set_visible(False)
    return (_vir(f,True),gen)
def cubuklar(ad,de,yl,renk="#64b5f6",ylim=None,gen=(5.2,3),yatay=None,yatay_et="",xl="",etiket=True):
    def f(ax):
        ax.bar(ad,de,color=[_r(c) for c in renk] if isinstance(renk,(list,tuple)) else renk,ec="#333")
        ax.set_ylabel(yl); ax.spines[["top","right"]].set_visible(False)
        if xl: ax.set_xlabel(xl)
        if ylim: ax.set_ylim(*ylim)
        if yatay is not None:
            ax.axhline(yatay,c="#555",ls="--",lw=1,label=yatay_et or None)
            if yatay_et: ax.legend(fontsize=8,loc="lower center",bbox_to_anchor=(.5,1.0),frameon=False)
        if etiket:
            for i,v in enumerate(de): ax.text(i,v+(ax.get_ylim()[1])*.015,f"{v:g}".replace(".",","),ha="center",va="bottom",fontsize=9)
        ax.tick_params(axis="x",labelsize=8.5)
    return (_vir(f),gen)
def ciftcubuk(ad,s1,s2,e1,e2,yl,renk=("#64b5f6","#ffb74d"),ylim=None,gen=(5.4,3),yt=None):
    def f(ax):
        x=np.arange(len(ad)); ax.bar(x-.2,s1,.4,color=renk[0],ec="#333",label=e1); ax.bar(x+.2,s2,.4,color=renk[1],ec="#333",label=e2)
        ax.set_xticks(x); ax.set_xticklabels(ad,fontsize=8.5); ax.set_ylabel(yl); ax.legend(fontsize=8); ax.spines[["top","right"]].set_visible(False)
        if ylim: ax.set_ylim(*ylim)
        if yt is not None: ax.set_yticks(yt)
    return (_vir(f),gen)
def sema(adimlar,dikey=False,renk="#e8f5e9",kenar="#2e7d32",gen=None,fs=8.5,w=1.7,h=.85):
    """Akış şeması: kutu metinleri (\\n ile satır), oklarla."""
    n=len(adimlar)
    def f(ax):
        for i,a in enumerate(adimlar):
            x,y=(0,-i*(h+.5)) if dikey else (i*(w+.45),0)
            ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.03",fc=renk,ec=kenar,lw=1.3))
            ax.text(x+w/2,y+h/2,a,ha="center",va="center",fontsize=fs,linespacing=1.2)
            if i<n-1:
                if dikey: ax.annotate("",(w/2,y-.47),(w/2,y-.03),arrowprops=dict(arrowstyle="-|>",lw=1.4))
                else: ax.annotate("",(x+w+.43,h/2),(x+w+.03,h/2),arrowprops=dict(arrowstyle="-|>",lw=1.4))
        if dikey: ax.set_xlim(-.1,w+.1); ax.set_ylim(-(n-1)*(h+.5)-.1,h+.1)
        else: ax.set_xlim(-.1,n*(w+.45)-.35); ax.set_ylim(-.1,h+.1)
        ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or ((2.2,(h+.5)*n*.85) if dikey else (min(6,(w+.45)*n*.95),1.25)))
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
def venn(sol,orta,sag,b1,b2,gen=(5.2,3.2)):
    def f(ax):
        ax.set_xlim(-3.6,3.6); ax.set_ylim(-2.2,2.6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Circle((-.95,0),1.95,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(Circle((.95,0),1.95,fc="#f8bbd0",ec="#ad1457",alpha=.55,lw=1.5))
        ax.text(-1.7,2.15,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.15,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L in ((-1.85,sol),(0,orta),(1.85,sag)):
            for i,t in enumerate(L): ax.text(xs,.6*(len(L)-1)/2-.6*i,t,ha="center",va="center",fontsize=9)
    return (f,gen)
def _harf_duzelt():
    """Çözümlerdeki 'X seçeneği' göndermelerini, kurucunun şıkları karıştırmasından sonraki harflere çevirir
    (kur2.py'deki harfler() ile aynı algoritma; s listesinde yazılış sırası A, B, C, D kabul edilir)."""
    import random as _rd
    n=len(T); sabit={i:"ABCD"[x["s"].index(x["dogru"])] for i,x in enumerate(T) if x.get("sira")}
    r=_rd.Random(KOD)
    while True:
        h=list("ABCD"*(n//4+1))[:n]
        for v in sabit.values(): h.remove(v)
        r.shuffle(h)
        for i in sorted(sabit): h.insert(i,sabit[i])
        if all(not (h[i]==h[i-1]==h[i-2]) for i in range(2,n)): break
    for x,hh in zip(T,h):
        if x.get("sira"): continue
        yer=["ABCD".index(hh)]+[j for j in range(4) if j!="ABCD".index(hh)]
        m={"ABCD"[i]:"ABCD"[yer[i]] for i in range(4)}
        def ce(t): return _re.sub(r"\b[ABCD](?=(?: ve [ABCD])? seçene)",lambda mm:m[mm.group(0)],t)
        x["coz"]=ce(x["coz"]); x["cel"]=[c if c is None else ce(c) for c in x["cel"]]
def phmetreler(liste,gen=None,ara=1.9,fs=9):
    """pH metreli beherler: dict(ph (gösterge yazısı), sivi (renk), et (alt yazı))"""
    n=len(liste)
    def f(ax):
        for i,b in enumerate(liste):
            x=i*ara; beher_ciz(ax,x,sivi=b.get("sivi","renksiz"),et=b.get("et",""),fs=fs)
            ax.plot([x+.15,x+.15],[.45,2.05],c="#333",lw=2.2,zorder=6); ax.add_patch(Rectangle((x+.09,.38),.12,.14,fc="#90a4ae",ec="#333",lw=.8,zorder=6))
            ax.plot([x+.15,x+.15,x-.2],[2.05,2.25,2.25],c="#555",lw=1,zorder=6)
            ax.add_patch(FancyBboxPatch((x-.68,2.25),.9,.48,boxstyle="round,pad=.03",fc="#37474f",ec="#222",lw=1,zorder=6))
            ax.add_patch(Rectangle((x-.6,2.33),.74,.32,fc="#c5e1a5",ec="#222",lw=.6,zorder=7))
            ax.text(x-.23,2.49,str(b["ph"]),ha="center",va="center",fontsize=fs+1,weight="bold",family="DejaVu Sans Mono",zorder=8)
            ax.text(x-.23,2.79,"pH",ha="center",va="bottom",fontsize=fs-1.5,zorder=8)
        alt=max(b.get("et","").count("\n") for b in liste)
        ax.set_xlim(-.95,(n-1)*ara+.9); ax.set_ylim(-.45-.28*alt,3.05); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.55*n+.4,6),3.0))

# ===================== TEST =====================
# 1
CIZ["P01"]=ph_cetvel([(2,"Limon suyu"),(7,"Saf su"),(9,"Diş macunu"),(12.5,"Çamaşır suyu")],ok_alt=[(4,"Domates"),(10,"Sabunlu su")])
q("veri_yorumlama","görselli","kolay",
"Fen öğretmeni Aysel Hanım, sınıf panosuna bazı maddelerin pH değerlerini gösteren bir pH cetveli asıyor.\n\n**Cetveldeki maddelerden hangisi en kuvvetli asidik özelliği gösterir?**",
["Limon suyu","Domates","Saf su","Çamaşır suyu"],
[None,"Domatesin pH değeri 4'tür; asidiktir ama limon suyundan daha az asidiktir.",
 "Saf suyun pH değeri 7'dir; nötrdür.",
 "Çamaşır suyunun pH değeri 12,5'tir; en kuvvetli bazik maddedir, asidik değildir."],
"pH cetvelinde 7'den küçük değerler asidik, 7 nötr, 7'den büyük değerler bazik ortamı gösterir. pH değeri küçüldükçe asitlik artar; cetvelde en küçük pH değeri (2) limon suyuna aittir. Çamaşır suyu cetvelin en uç noktasındadır, ama bu uç bazik taraftır; en uçtaki maddeyi en asidik sanan öğrenci bu seçeneğe yönelir.","P01")
# 2
CIZ["P02"]=phmetreler([dict(ph="3,0",et="K"),dict(ph="7,0",et="L"),dict(ph="11,0",sivi="açık sarı",et="M")])
q("siniflandirma","görselli","kolay",
"Bir laboratuvar teknisyeni K, L ve M beherlerindeki sıvıların pH değerlerini pH metreyle ölçüyor.\n\n**Teknisyenin ölçümlerine göre sıvılar hangi seçenekte doğru sınıflandırılmıştır?**",
["K: asidik, L: nötr, M: bazik","K: bazik, L: nötr, M: asidik","K: asidik, L: bazik, M: nötr","K: nötr, L: asidik, M: bazik"],
[None,"Sınıflandırma ters yapılmıştır; pH değeri 7'den küçük olan K asidiktir.",
 "L'nin pH değeri 7'dir; nötrdür. M'nin pH değeri 11'dir; baziktir.",
 "K'nin pH değeri 3'tür; nötr değil asidiktir."],
"pH metre K'de 3,0, L'de 7,0, M'de 11,0 değerini göstermektedir. pH değeri 7'den küçük olan K asidik, 7 olan L nötr, 7'den büyük olan M baziktir. B seçeneği pH değeri büyüdükçe asitliğin arttığını sanan yaygın bir yanılgıya dayanır.","P02",kurgu='KG8',islev='Öğrenci sıvıların pH değerlerini yalnız görselden alır.')
# 3
CIZ["P70"]=tablo(["Belge","Kâğıdın pH değeri"],[["K","4,6"],["L","7,2"],["M","5,8"],["N","9,0"]],gen=(3.8,1.9))
q("oncullu","öncüllü","orta",
"Eski belgeleri koruyan bir arşivde kâğıtların pH değeri 6,5 ile 8,5 arasında tutulmaya çalışılıyor. Aralığa en uzak belge öncelikle işleme alınıyor. Arşiv uzmanı Sevda Hanım'ın dört belgede yaptığı ölçümler tablodadır.\n\nI. Uygun aralıkta olan tek belge L'dir.\nII. Öncelikle işleme alınması gereken belge N'dir.\nIII. K ve M'nin pH değeri büyütülmeli, N'nin pH değeri küçültülmelidir.\n\n**Sevda Hanım'ın ölçümlerine göre hangi yargılar doğrudur?**",
ONC,["III'ü gözden kaçırır; 6,5'in altındaki K ve M'nin pH değeri büyütülerek, 8,5'in üstündeki N'ninki küçültülerek aralığa getirilir.","En büyük sayıyı en sorunlu belge sayar; N aralığa 0,5, K ise 1,9 birim uzaktır.",None,"II'de N'yi seçer, I'de ise M'nin 5,8 değerini aralığın içinde sanır."],
"I doğrudur: 6,5-8,5 aralığında yalnız 7,2 değeriyle L vardır. II yanlıştır: K aralığın 6,5 - 4,6 = 1,9 birim altında, N ise 9,0 - 8,5 = 0,5 birim üstündedir; öncelik K'nindir. III doğrudur: K ve M asidiktir, pH değerleri büyütülmelidir; N fazla baziktir, pH değeri küçültülmelidir.","P70",sira=True,dogru="I ve III",kurgu="KG8",islev="Öğrenci belgelerin pH değerlerini yalnız görselden alır.")
# 4
CIZ["P04"]=cubuklar(["Mide\nözsuyu","Kola","Portakal\nsuyu","Süt","Kan","Deniz\nsuyu"],[1.5,2.5,3.5,6.5,7.4,8.2],"pH",renk=["#d50000","#ff6d00","#ffc400","#c6ff00","#76d275","#26a69a"],ylim=(0,10),gen=(5.4,3),yatay=7,yatay_et="nötr (pH 7)")
q("veri_yorumlama","grafikli","orta",
"Bir sağlık dergisinde vücut sıvıları ve bazı içeceklerin pH değerleri grafikle verilmiştir. Dergiyi okuyan Nazlı, çubukların pH 7 çizgisine göre yerini inceliyor.\n\n**Grafiğe göre aşağıdakilerden hangisi doğrudur?**",
["Kan hafif bazik, süt hafif asidiktir.","Kan ile deniz suyu asidiktir.","Mide özsuyu en az asidik sıvıdır.","Portakal suyu kola içeceğinden daha asidiktir."],
[None,"Kanın pH değeri 7,4, deniz suyununki 8,2'dir; ikisi de 7'den büyük olduğu için baziktir.",
 "Mide özsuyunun pH değeri en küçüktür (1,5); en asidik sıvıdır.",
 "Kolanın pH değeri (2,5) portakal suyununkinden (3,5) küçüktür; kola daha asidiktir."],
"Grafikte kanın pH değeri 7,4'tür; 7'nin biraz üstünde olduğu için hafif baziktir. Sütün pH değeri 6,5'tir; 7'nin biraz altında olduğu için hafif asidiktir. D seçeneği pH değeri büyük olanın daha asidik olduğunu sanan yanılgıya dayanır; oysa pH küçüldükçe asitlik artar.","P04",kurgu='KG3',islev='Öğrenci sıvıların pH değerlerini yalnız görselden alır.')
# 5
GEM["P05"]=("""Single panel: a close-up of a hand holding a strip of universal indicator paper next to a printed colour chart card. The chart card shows fifteen equal coloured squares in a row going from deep red (left) through orange, yellow, green, blue to deep purple (right); leave an empty white band under each square where numbers will be added later. The paper strip in the hand has been dipped into a small glass of liquid at the bottom of the image and its dipped end is clearly orange, matching the fourth square from the left. No text, no numbers, no letters.""",["pH kâğıdının renk skalası: soldan sağa pH 0 … 14 (dördüncü kare pH 3)"])
q("deney_yorumlama","görselli","kolay",
"Gıda kontrol laboratuvarında çalışan Batuhan, bir meyve suyuna pH kâğıdı batırıyor ve kâğıdın rengini kutunun üzerindeki renk skalasıyla karşılaştırıyor.\n\n**Batuhan'ın ölçümüne göre meyve suyu için aşağıdakilerden hangisi söylenebilir?**",
["pH değeri yaklaşık 3'tür; asidiktir.","pH değeri yaklaşık 3'tür; baziktir.","pH değeri yaklaşık 11'dir; baziktir.","pH değeri yaklaşık 7'dir; nötrdür."],
[None,"pH değeri 3 olan bir sıvı 7'den küçük olduğu için asidiktir, bazik değildir.",
 "Kâğıdın rengi skalanın kırmızı-turuncu tarafındadır; pH 11 mavi-mor tarafa karşılık gelir.",
 "pH 7 skalada yeşil renge karşılık gelir; kâğıt turuncudur."],
"Çizimde pH kâğıdının batırılan ucu turuncu olmuş ve skalanın soldan dördüncü karesiyle eşleşmiştir; bu kare pH 3'e karşılık gelir. pH değeri 7'den küçük olduğu için meyve suyu asidiktir. B seçeneği değeri doğru okur ama asidik-bazik bölgeleri karıştırır.","P05",kurgu='KG3',islev='Öğrenci kâğıdın rengini ve renk skalasını yalnız görselden alır.')
# 6
CIZ["P06"]=cizgiler([0,50,100,150,200],[[2,2.6,3.0,3.3,3.5]],[""],"Eklenen saf su (mL)","pH",ylim=(0,8),gen=(5,2.9),yatay=7,yatay_et="nötr")
q("deney_yorumlama","grafikli","orta",
"Cemil, 50 mL limon suyuna azar azar saf su ekleyip her eklemeden sonra pH metreyle ölçüm yapıyor ve sonuçları grafikle gösteriyor (temsilî veriler).\n\n**Cemil'in grafiğinden çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Asidik bir çözeltiye su eklendikçe pH değeri artar ama 7'yi geçmez.","Asidik bir çözeltiye su eklendikçe pH değeri azalır.","Asidik bir çözeltiye su eklenince çözelti bazik olur.","Su eklemek asidik çözeltinin pH değerini değiştirmez."],
[None,"Grafikte pH değeri 2'den 3,5'e çıkmıştır; azalmamıştır.",
 "pH değerleri hiçbir noktada 7'yi geçmemiştir; çözelti asidik kalmıştır.",
 "Grafikteki değerler her eklemede değişmiştir."],
"Grafikte su eklendikçe pH değeri 2'den 3,5'e yükselmiştir; çözelti seyreldikçe asitliği azalmıştır. Ancak değerler 7'ye yaklaşmakta, onu aşmamaktadır; çözelti hâlâ asidiktir. Saf su nötr olduğu için asidik bir çözeltiyi bazik yapamaz; C seçeneği bu nedenle yanlıştır.","P06",kurgu='KG3',islev='Öğrenci su eklendikçe pH değişimini yalnız görselden alır.')
# 7
q("gorus_degerlendirme","bağlam","kolay",
"Bir fen sınıfında pH ile ilgili üç görüş tartışılıyor.\nDilek: \"pH değeri 2 olan bir çözelti, pH değeri 5 olan bir çözeltiden daha asidiktir.\"\nEmir: \"pH değeri 12 olan bir çözelti, pH değeri 9 olan bir çözeltiden daha az baziktir.\"\nFatih: \"pH değeri 7 olan bir çözelti ne asidik ne baziktir.\"\n\n**Hangi öğrencilerin görüşleri doğrudur?**",
["Dilek ve Fatih","Yalnız Fatih","Dilek ve Emir","Emir ve Fatih"],
[None,"Dilek de haklıdır; pH değeri küçüldükçe asitlik artar.",
 "Emir yanılmaktadır; pH değeri 12 olan çözelti daha baziktir.",
 "Emir'in görüşü yanlıştır; Fatih'inki doğrudur."],
"pH değeri küçüldükçe asitlik artar; pH 2 olan çözelti pH 5 olandan daha asidiktir (Dilek). pH değeri büyüdükçe bazlık artar; pH 12 olan çözelti pH 9 olandan daha baziktir, bu nedenle Emir yanılmaktadır. pH değeri 7 olan çözeltiler nötrdür (Fatih).")
# 8
GEM["P08"]=("""Single panel: a home aquarium with clear water, a few small tropical fish and green aquatic plants. In front of the aquarium on a small table: a small test kit with a test tube filled with aquarium water that has turned clearly yellow-green, and next to it a plain colour card with seven coloured squares from yellow (left) through green to blue (right), with empty white bands under the squares for numbers. A boy compares the test tube colour with the card. No text, no numbers, no letters.""",["Renk kartı: sarı = pH 6 · sarı-yeşil = pH 6,5 · yeşil = pH 7 · mavi-yeşil = pH 7,5 · mavi = pH 8"])
q("karar_tasarim","görselli","zor",
"Akvaryum meraklısı Gürkan, balıklarının sağlıklı yaşaması için suyun pH değerinin 7 ile 7,5 arasında olması gerektiğini öğreniyor. Akvaryum suyunu test kitiyle ölçüp sonucu renk kartıyla karşılaştırıyor.\n\n**Gürkan'ın ölçüm sonucuna göre yapması gereken nedir?**",
["Su biraz asidiktir; pH değerini yükseltecek hafif bazik bir düzenleyici kullanmalıdır.","Su biraz baziktir; pH değerini düşürecek hafif asidik bir düzenleyici kullanmalıdır.","Su uygun aralıktadır; hiçbir şey yapmasına gerek yoktur.","Su kuvvetli asidiktir; akvaryumdaki suyun tamamını sirkeli suyla değiştirmelidir."],
[None,"Test tüpü sarı-yeşildir (pH 6,5); su bazik değil hafif asidiktir.",
 "pH 6,5 uygun aralığın (7-7,5) altındadır; düzenleme gerekir.",
 "pH 6,5 kuvvetli asidik değildir; ayrıca sirke asidi artırır, sorunu büyütür."],
"Test tüpündeki sarı-yeşil renk, renk kartına göre pH 6,5'e karşılık gelir. Bu değer 7'nin altında olduğu için su hafif asidiktir ve istenen aralığın (7-7,5) altında kalmıştır. pH değerini biraz yükseltmek için hafif bazik bir düzenleyici kullanılmalıdır; B seçeneği suyun asidik mi bazik mi olduğunu karıştırır.","P08",kurgu='KG8',islev='Öğrenci tüpün rengini ve renk kartını yalnız görselden alır.')
# 9
CIZ["P09"]=tablo(["Madde","pH"],[["Sirke","3"],["Kahve","5"],["Karbonatlı su","8,5"],["Sabunlu su","10"],["Lavabo açıcı","13,5"]],gen=(3.6,2.3))
q("karsilastirma","tablolu","kolay",
"Mutfak ve banyodaki bazı maddelerin pH değerlerini ölçen Hilal, sonuçlarını tabloya yazıyor.\n\n**Hilal'in tablosundaki maddeler bazlığı artan sırada nasıl dizilir?**",
["Karbonatlı su — sabunlu su — lavabo açıcı","Lavabo açıcı — sabunlu su — karbonatlı su","Sirke — kahve — karbonatlı su","Sabunlu su — karbonatlı su — lavabo açıcı"],
[None,"Bu sıralama bazlığı azalan sıradadır.",
 "Sirke ve kahve asidiktir; bazlık sıralamasına girmez.",
 "Karbonatlı suyun pH değeri sabunlu sudan küçüktür; daha az baziktir."],
"Tabloda pH değeri 7'den büyük olan bazik maddeler karbonatlı su (8,5), sabunlu su (10) ve lavabo açıcıdır (13,5). pH büyüdükçe bazlık arttığı için bazlığı artan sıra karbonatlı su, sabunlu su, lavabo açıcıdır. B seçeneği aynı maddeleri ters sırada verir.","P09",kurgu='KG1',islev='Öğrenci maddelerin pH değerlerini yalnız görselden alır.')
# 10
q("varsayim","bağlam","orta",
"pH değeri 12 olan bir temizlik çözeltisinden bir bardak alınıp üzerine bol miktarda saf su ekleniyor.\n\n**Bu işlemden sonra çözeltinin pH değeri için aşağıdakilerden hangisi beklenir?**",
["12'den küçük, 7'den büyük bir değer olur.","12'den büyük bir değer olur.","Tam 7 olur ve çözelti nötrleşir.","7'den küçük bir değer olur ve çözelti asidikleşir."],
[None,"Saf su eklemek bazlığı artırmaz; çözelti seyrelir ve bazlığı azalır.",
 "Su eklendikçe pH 7'ye yaklaşır ama bazik madde ortamda durduğu için tam nötr olmaz.",
 "Saf su nötrdür; bazik bir çözeltiyi asidik hâle getiremez."],
"Bazik bir çözeltiye saf su eklendiğinde çözelti seyrelir ve bazlığı azalır; pH değeri 12'den küçülür. Ancak ortamdaki baz yok olmadığı için değer 7'ye yaklaşır, 7'nin altına inmez. Asit eklenmediği için çözelti asidik olamaz; D seçeneği seyreltme ile nötrleşmeyi karıştırır.",kurgu='KG5')
# 11
CIZ["P11"]=ph_cetvel([(3,"K"),(6,"L"),(8,"M"),(11,"N")],bolge=False)
q("model_benzetme","görselli","orta",
"Bir öğretmen, pH cetvelini bir termometreye benzetiyor: \"Termometredeki 0 °C nasıl suyun donma noktasıysa, pH cetvelindeki 7 de nötr noktadır.\" Sonra cetvelde dört çözeltinin yerini işaretliyor.\n\n**Öğretmenin işaretlediği çözeltilerle ilgili aşağıdakilerden hangisi doğrudur?**",
["L ile M nötr noktaya eşit uzaklıktadır; L hafif asidik, M hafif baziktir.","K ile N nötr noktaya eşit uzaklıktadır; ikisi de asidiktir.","L, M'den daha baziktir; çünkü nötr noktanın solundadır.","Çözeltilerin tamamı asidiktir; çünkü hepsinin pH değeri 14'ten küçüktür."],
[None,"N'nin pH değeri 11'dir; bazik bölgededir.",
 "Nötr noktanın solundaki değerler asidiktir; L bazik değildir.",
 "pH değerinin 14'ten küçük olması asidik olmak için ölçüt değildir; ölçüt 7'dir."],
"Cetvelde L 6'da, M 8'dedir; ikisi de 7'den 1 birim uzaktadır. L 7'nin solunda olduğu için hafif asidik, M sağında olduğu için hafif baziktir. Termometre benzetmesinde sıfırın altı ve üstü nasıl farklı anlam taşıyorsa, pH 7'nin altı asidik, üstü bazik ortamı gösterir.","P11")
# 12
GEM["P12"]=("""Single panel: a vegetable field in early spring. An agricultural engineer (adult, cap, vest) kneels and pushes the long metal probe of a handheld digital soil pH meter into the soil; the meter's display is a blank light-green rectangle (no digits). Behind her, small rows of young plants; a farmer with a shovel watches. No text, no numbers, no letters.""",["Ölçüm sonucu: pH 5,0"])
q("karar_tasarim","görselli","kolay",
"Ziraat mühendisi Gülşen Hanım, çiftçi İbrahim'in tarlasının toprağını pH metreyle ölçüyor. Çiftçi, tarladaki ürünü topladıktan sonra buraya çay mı, yonca mı, yoksa şeker pancarı mı ekeceğine karar verecek. Çay pH 4,5-5,5; yonca pH 6,5-7,5; şeker pancarı pH 7-8 aralığındaki topraklarda iyi yetişir.\n\n**Ölçüm sonucuna göre çiftçinin bu tarlaya ekmesi en uygun bitki hangisidir?**",
["Çay","Yonca","Şeker pancarı","Üç bitki de aynı derecede uygundur."],
[None,"Yonca 6,5-7,5 aralığını sever; pH 5 bu aralığın altındadır.",
 "Şeker pancarı nötr-hafif bazik toprak ister; pH 5 bu bitki için çok asidiktir.",
 "Bitkilerin uygun pH aralıkları farklıdır; ölçülen değer yalnız birine uyar."],
"Ölçüm sonucu pH 5,0'dır; toprak asidiktir. Bu değer yalnız çayın iyi yetiştiği 4,5-5,5 aralığının içindedir. Yonca ve şeker pancarı daha az asidik, nötre yakın topraklarda iyi yetişir; bu tarla onlar için fazla asidiktir.","P12")
# 13
CIZ["P71"]=tablo(["Meyve","Ham iken pH","Olgunlaşınca pH"],[["Erik","2,8","3,5"],["Üzüm","2,9","3,8"],["Elma","3,2","3,6"]],gen=(5.0,1.7))
q("hipotez_sinama","tablolu","orta",
"Meyve bahçesi olan Yasin, \"Olgunlaşma, bütün meyvelerin asitliğini azaltır ve pH değerlerini aynı miktarda değiştirir.\" hipotezini kuruyor. Üç meyvenin suyunu ham ve olgun hâlde ölçüyor.\n\n**Yasin'in ölçümleri hipotezi için neyi gösterir?**",
["Hipotezin yalnız ilk bölümünü destekler; asitlik azalmış ama pH farkları eşit çıkmamıştır.",
 "Hipotezin tamamını destekler; üç meyvede de pH değeri büyümüştür.",
 "Hipotezin yalnız ikinci bölümünü destekler; asitlik artmış ama pH farkları eşit çıkmıştır.",
 "Hipotezin iki bölümünü de çürütür; pH değeri büyüdükçe asitlik artmış, farklar eşit çıkmamıştır."],
[None,"Yalnız değişimin yönüne bakar; farkları (0,7; 0,9; 0,4) hesaplamaz.",
 "pH büyümesini asitlik artışı sayar, farkları da hesaplamadan eşit kabul eder.",
 "Farkların eşit olmadığını bulur ama pH büyüdükçe asitliğin arttığını sanır."],
"pH değeri üç meyvede de büyümüştür: erikte 2,8'den 3,5'e, üzümde 2,9'dan 3,8'e, elmada 3,2'den 3,6'ya. pH büyüdükçe asitlik azaldığı için hipotezin ilk bölümü desteklenir. Değişim miktarları 0,7; 0,9 ve 0,4'tür; birbirine eşit değildir, bu yüzden ikinci bölüm desteklenmez.","P71",kurgu="KG3",islev="Öğrenci meyvelerin ham ve olgun hâldeki pH değerlerini yalnız görselden alır.")
# 14
GEM["P14"]=("""Single panel: an outdoor swimming pool. A pool maintenance worker (adult, uniform) sits at the edge holding a small transparent test block with two chambers of pool water: the left chamber is clearly pink-red. Beside her on the tiles lie a plain colour comparison card with five squares from yellow to deep red with empty white bands under them, and two closed plastic chemical containers with plain blank labels. A few swimmers in the background. No text, no numbers, no letters.""",["Ölçüm sonucu: pH 8,2 · Havuz suyu için uygun aralık: pH 7,2 - 7,6"])
q("neden_sonuc","görselli","zor",
"Bir otelin havuz görevlisi, sabah ölçümünde havuz suyunun pH değerinin uygun aralığın dışında olduğunu görüyor. Yüzücüler de gözlerinin yandığından şikâyet ediyor.\n\n**Görevlinin ölçüm sonucuna göre suyu düzeltmek için ne yapması gerektiği ve nedeni hangi seçenekte doğru verilmiştir?**",
["pH değerini düşüren bir madde eklemeli; çünkü su uygun aralığa göre fazla baziktir.","pH değerini yükselten bir madde eklemeli; çünkü su uygun aralığa göre fazla asidiktir.","pH değerini düşüren bir madde eklemeli; çünkü su fazla asidiktir.","Hiçbir şey eklememeli; çünkü pH 8,2 nötr bir değerdir."],
[None,"pH 8,2, 7'den büyüktür; su asidik değil baziktir. pH'yi yükseltmek sorunu büyütür.",
 "Yapılacak işlem doğru ama gerekçe yanlıştır; pH 8,2 asidik değil bazik bir değerdir.",
 "Nötr değer pH 7'dir; 8,2 hafif bazik bir değerdir ve uygun aralığın dışındadır."],
"Ölçüm sonucu pH 8,2'dir; bu değer 7'den büyük olduğu için su baziktir ve 7,2-7,6 aralığının üstündedir. Suyu uygun aralığa getirmek için pH değerini düşüren, yani hafif asidik bir düzenleyici eklenmelidir. C seçeneği doğru işlemi önerir ama suyun asidik olduğunu söyleyerek gerekçeyi ters kurar.","P14",kurgu='KG8',islev='Öğrenci ölçüm sonucunu ve uygun aralığı yalnız görselden alır.')
# 15
CIZ["P72"]=tablo(["Ölçülen madde","pH"],[["Doğal saç teli","4,5 - 5,5"],["Şampuan","6,0"],["Saç boyası","10,5"],["Saç kremi","4,0"]],gen=(4.4,1.9))
q("olumsuz_kok","uzun şıklı","orta",
"Kuaför çırağı Mina, ustasının ölçtüğü pH değerlerinden yararlanarak müşterilere bilgi kartı hazırlıyor. Ustası, kartlardan birinin ölçümlerle çeliştiğini söylüyor.\n\n**Mina'nın kartlarındaki bilgilerden hangisi <u>yanlıştır</u>?**",
["Boyadan sonra sürülen krem, saçın pH değerini daha da büyütür.",
 "Saçın doğal pH aralığından en uzak ürün saç boyasıdır.",
 "Şampuan asidiktir ama saç kreminden daha az asidiktir.",
 "Boya bazik özellik gösterir, saç kremi ise asidiktir."],
[None,"Boyanın pH değeri 10,5'tir; aralığın üst sınırına 5 birim uzaktır, öteki ürünler çok daha yakındır. Bilgi doğrudur.",
 "Şampuanın pH değeri 6,0, kremin 4,0'dır; ikisi de 7'den küçüktür ve küçük olan daha asidiktir. Bilgi doğrudur.",
 "10,5 değeri 7'den büyük, 4,0 değeri 7'den küçüktür. Bilgi doğrudur."],
"Boyanın pH değeri 10,5'tir ve saçı bazik ortama taşır. Kremin pH değeri 4,0'dır; asidik olduğu için boyadan kalan bazın etkisini azaltır ve saçın pH değerini küçültür. Bu nedenle kremin pH değerini büyüttüğünü söyleyen kart yanlıştır.","P72",kurgu="KG15",islev="Öğrenci saç telinin ve ürünlerin pH değerlerini yalnız görselden alır.")
# 16
CIZ["P16"]=cizgiler([0,10,20,30,40,50],[[1.5,2.0,3.0,7.0,11.5,12.0]],[""],"Eklenen baz çözeltisi (mL)","Karışımın pH değeri",ylim=(0,14),gen=(5.2,3),yatay=7,yatay_et="nötr")
q("veri_yorumlama","grafikli","zor",
"Laboratuvarda Kübra, bir asit çözeltisine damlalıkla baz çözeltisi ekliyor ve pH metreyle karışımın pH değerini izleyerek grafik çiziyor (temsilî veriler).\n\n**Kübra'nın grafiğine göre 40 mL baz eklendiğinde karışım için aşağıdakilerden hangisi söylenebilir?**",
["Baziktir; asidin etkisi giderilmiş, eklenen bazın fazlası ortamı bazik yapmıştır.","Asidiktir; çünkü karışımda asit çözeltisi bulunmaktadır.","Nötrdür; çünkü asit ile baz karıştırılmıştır.","Kuvvetli asidiktir; çünkü pH değeri büyümüştür."],
[None,"pH 11,5'tir; 7'den büyük olduğu için karışım asidik değildir.",
 "Nötr değer 30 mL'de (pH 7) görülür; 40 mL'de karışım baziktir.",
 "pH değerinin büyümesi asitliğin arttığını değil, azaldığını ve bazlığın arttığını gösterir."],
"Grafikte baz eklendikçe pH değeri 1,5'ten yükselmiş, 30 mL'de 7 olmuş ve 40 mL'de 11,5'e çıkmıştır. 30 mL'de asidin etkisi tamamen giderilmiş, karışım nötr olmuştur; bundan sonra eklenen baz karışımı bazik yapmıştır. C seçeneği asit ile baz karıştırılan her karışımın nötr olduğunu sanan yanılgıya dayanır.","P16",kurgu='KG3',islev='Öğrenci baz eklendikçe pH değişimini yalnız görselden alır.')
# 17
q("siniflandirma","bağlam","orta",
"Gözyaşının pH değeri yaklaşık 7,4'tür. Bir göz damlasının gözü yakmaması için pH değerinin gözyaşınınkine olabildiğince yakın olması isteniyor. Eczacı Nesrin Hanım'ın elindeki damlaların pH değerleri şöyledir: K 6,9; L 7,3; M 7,8.\n\n**Nesrin Hanım'ın önermesi gereken damla ve bu damlanın özelliği hangisidir?**",
["L; hafif bazik","K; hafif asidik","L; hafif asidik","M; hafif bazik"],
[None,"Gözyaşına değil nötr noktaya (pH 7) en yakın damlayı seçer; K'nin gözyaşına uzaklığı 0,5'tir.",
 "Damlayı doğru bulur ama 7,3'ü gözyaşının değerinden küçük olduğu için asidik sayar; ölçüt 7'dir.",
 "Gözyaşı bazik diye en bazik damlayı seçer; M'nin gözyaşına uzaklığı 0,4'tür."],
"Her damlanın gözyaşına uzaklığı bulunur: K için 7,4 - 6,9 = 0,5; L için 7,4 - 7,3 = 0,1; M için 7,8 - 7,4 = 0,4. En yakın damla L'dir. L'nin pH değeri 7,3'tür; 7'den biraz büyük olduğu için hafif baziktir.",kurgu="KG8")
# 18
CIZ["P18"]=phmetreler([dict(ph="2,4",et="1. bardak"),dict(ph="4,1",et="2. bardak"),dict(ph="5,8",et="3. bardak")],gen=(5,3.0))
q("deney_tasarimi","görselli","zor",
"Pınar, üç bardağa farklı miktarlarda limon suyu ve su koyuyor; ama bardaklara ne kadar limon suyu koyduğunu yazmayı unutuyor. Daha sonra pH metreyle ölçüm yapıyor.\n\n**Pınar'ın ölçümlerine göre limon suyu oranı en fazla olan bardak hangisidir ve neden?**",
["1. bardak; pH değeri en küçük olduğu için en asidik olan odur.","3. bardak; pH değeri en büyük olduğu için en çok asit ondadır.","2. bardak; pH değeri ortada olduğu için limon suyu ve su eşittir.","Bardaklar ayırt edilemez; çünkü hepsi asidiktir."],
[None,"pH değeri büyüdükçe asitlik azalır; 3. bardak en az asidiktir.",
 "pH değerinin ortada olması karışım oranlarının eşit olduğunu göstermez.",
 "Üçü de asidik olsa da pH değerleri farklı olduğu için asitlik dereceleri karşılaştırılabilir."],
"Ölçümlerde 1. bardağın pH değeri 2,4, 2. bardağınki 4,1, 3. bardağınki 5,8'dir. Limon suyu oranı arttıkça çözelti daha asidik olur ve pH değeri küçülür; en küçük pH değeri 1. bardaktadır. D seçeneği pH'nin yalnız asidik-bazik ayrımı yaptığını sanır; oysa pH, aynı gruptaki çözeltilerin asitlik derecesini de karşılaştırmaya yarar.","P18",kurgu='KG6',islev='Öğrenci bardakların pH değerlerini yalnız görselden alır.')
# 19
GEM["P19"]=("""Single panel: a dentist's office. A dentist shows a large model of teeth to a girl sitting in the dental chair. Beside them on a tray: a can of fizzy cola, a glass of water and a toothbrush with toothpaste. A cut-away inset circle next to the model tooth shows a tooth whose outer white enamel has a slightly rough, worn surface. No text, no numbers, no letters.""",["Kola: pH 2,5 · Diş minesi pH 5,5'in altındaki ortamlarda aşınmaya başlar"])
q("neden_sonuc","görselli","kolay",
"Diş hekimi Hülya Hanım, muayeneye gelen Ilgın'a gazlı içecekleri sık içmenin dişlere zararını anlatıyor.\n\n**Hekimin verdiği bilgilere göre gazlı içeceklerin dişlere zarar vermesinin nedeni hangisidir?**",
["İçeceğin pH değeri, minenin aşınmaya başladığı değerden küçüktür.","İçeceğin pH değeri, minenin aşınmaya başladığı değerden büyüktür.","İçecek bazik olduğu için mineyi çözer.","İçecek nötr olduğu için diş üzerinde birikir."],
[None,"Kolanın pH değeri (2,5), 5,5'ten küçüktür; büyük değildir.",
 "pH 2,5 olan bir içecek asidiktir; bazik değildir.",
 "pH 2,5 nötr bir değer değildir; nötr değer 7'dir."],
"Çizimin altındaki bilgiye göre diş minesi pH 5,5'in altındaki ortamlarda aşınmaya başlar ve kolanın pH değeri 2,5'tir. pH 2,5, 5,5'ten küçük olduğu için ağızdaki ortam bu sınırın altına iner ve mine aşınır. C seçeneği kolayı bazik sayar; oysa pH değeri 7'nin çok altında olan kola asidiktir.","P19",kurgu='KG17',islev='Öğrenci kolanın pH değerini ve minenin aşınma sınırını yalnız görselden alır.')
# 20
q("dy_dizisi","öncüllü","orta",
"pH ile ilgili aşağıdaki ifadeler Kerem tarafından doğru (D) ya da yanlış (Y) olarak değerlendiriliyor:\n\n• pH değeri 1 olan çözelti, pH değeri 4 olan çözeltiden daha asidiktir.\n• Bazik bir çözeltiye su eklendikçe pH değeri artar.\n• pH değeri 9 olan bir çözelti mavi turnusol kâğıdını kırmızıya çevirir.\n• Asidik ve bazik çözeltiler karıştırıldığında pH değeri 7'ye yaklaşabilir.\n\n**Kerem'in ifadeleri doğru değerlendirdiği sıralama hangisidir?**",
["D, Y, Y, D","D, D, Y, D","Y, Y, D, D","D, Y, D, Y"],
[None,"Bazik çözelti seyrelince pH değeri 7'ye doğru azalır, artmaz.",
 "pH 1 olan çözelti daha asidiktir; ilk ifade doğrudur.",
 "pH 9 olan çözelti baziktir; mavi turnusolü kırmızıya çevirmez. Son ifade de doğrudur."],
"pH değeri küçüldükçe asitlik arttığı için ilk ifade doğrudur. Bazik çözelti seyreltildiğinde pH değeri 7'ye doğru azalır; ikinci ifade yanlıştır. pH 9 olan çözelti baziktir ve mavi turnusolün rengini değiştirmez (Y). Asit ve baz birbirinin etkisini azalttığı için karışımın pH değeri 7'ye yaklaşabilir (D).")
# 21
CIZ["P73"]=ph_cetvel([(3,"Sirke"),(5,"Yumurta akı"),(6.5,"Süt"),(10,"Sabunlu su")],renkli=False,bolge=False)
q("hata_bulma","görselli","orta",
"Selda'nın defterindeki ölçümler şöyledir: sirke 3, süt 6,5, yumurta akı 9, sabunlu su 10. Selda bu maddeleri sunumunda kullanacağı pH cetveline yerleştiriyor, ancak birini yanlış yere koyuyor.\n\n**Selda'nın cetvelinde yapılması gereken düzeltme hangisidir?**",
["Yumurta akı, nötr noktanın bazik tarafına taşınmalıdır.",
 "Yumurta akı, asidik tarafta 0'a daha yakın bir yere taşınmalıdır.",
 "Süt, nötr noktanın bazik tarafına taşınmalıdır.",
 "Sabunlu su, nötr noktanın asidik tarafına taşınmalıdır."],
[None,"Yanlış maddeyi bulur ama 9 değerinin asidik olduğunu sanır; 9, 7'den büyüktür.",
 "6,5'i 7'ye yakın diye bazik sayar; süt defterdeki değere uygun yerdedir.",
 "Büyük pH değerini asidik sayar; sabunlu su defterdeki gibi 10'dadır."],
"Defterdeki değerler cetvelle tek tek karşılaştırılır. Sirke 3'te, süt 6,5'te, sabunlu su 10'dadır; bunlar doğrudur. Yumurta akının pH değeri 9 olduğu hâlde 5'e konmuştur. 5 asidik, 9 bazik bölgededir; bu nedenle yumurta akı 7'nin öteki tarafına, 9'a taşınmalıdır.","P73",kurgu="KG4",islev="Öğrenci maddelerin cetvelde konduğu yerleri yalnız görselden alır.")
# 22
CIZ["P22"]=cizgiler([0,10,20,30,40],[[12.5,12.0,11.6,11.3,11.0],[12.5,11.4,7.0,5.2,4.8]],["Su eklenen","Sirke eklenen"],"Eklenen sıvı (mL)","pH",ylim=(0,14),gen=(5.2,3.1),yatay=7,yatay_et="nötr")
q("karsilastirma","grafikli","zor",
"Kimya öğretmeni Nur Hanım, pH değeri 12,5 olan iki özdeş baz çözeltisinin birine su, diğerine sirke ekleyerek pH değişimini grafikte karşılaştırıyor (temsilî veriler).\n\n**Nur Hanım'ın grafiğine göre aşağıdakilerden hangisi doğrudur?**",
["Su eklenen çözelti bazik kalmış, sirke eklenen çözelti 20 mL'den sonra asidik olmuştur.","İki çözelti de 40 mL eklemenin sonunda asidik olmuştur.","Su eklenen çözeltinin pH değeri sirke eklenenden daha hızlı azalmıştır.","Sirke eklenen çözelti hiçbir anda nötr olmamıştır."],
[None,"Su eklenen çözeltinin pH değeri 40 mL'de 11'dir; bazik kalmıştır.",
 "Su eklenen çözeltinin pH değeri 1,5 azalırken sirke eklenenin değeri 7,7 azalmıştır.",
 "Sirke eklenen çözeltinin pH değeri 20 mL'de 7'dir; bu anda nötrdür."],
"Grafikte su eklenen çözeltinin pH değeri 12,5'ten yalnız 11'e inmiştir; çözelti seyrelmiş ama bazik kalmıştır. Sirke eklenen çözeltinin pH değeri 20 mL'de 7 olmuş, sonra 7'nin altına inerek asidik bölgeye geçmiştir. Su yalnız seyreltirken asidik sirke bazın etkisini gidermiş ve fazlası ortamı asidik yapmıştır.","P22",kurgu='KG1',islev='Öğrenci iki çözeltinin pH değişimini yalnız görselden alır.')
# 23
GEM["P23"]=("""Single panel: a school laboratory bench. Three identical beakers in a row containing colourless liquids, each with a strip of universal indicator paper lying in front of it after being dipped: the strip in front of the first beaker is red, in front of the second is green, in front of the third is dark blue-purple. A student wearing safety goggles and gloves holds a dropper; a pH colour chart card (row of coloured squares from red to purple, with blank white bands for numbers) lies on the bench. No text, no numbers, no letters.""",["1","2","3"])
q("deney_yorumlama","görselli","kolay",
"Okul laboratuvarında gözlük ve eldiven takan Kenan, üç beherdeki sıvılara pH kâğıdı batırıp kâğıtları beherlerin önüne koyuyor.\n\n**Kenan'ın kâğıtlarına göre beherlerdeki sıvılar hangi seçenekte doğru eşleştirilmiştir?**",
["1: asidik, 2: nötr, 3: bazik","1: bazik, 2: nötr, 3: asidik","1: nötr, 2: asidik, 3: bazik","1: asidik, 2: bazik, 3: nötr"],
[None,"pH kâğıdı asidik ortamda kırmızı, bazik ortamda mavi-mor olur; eşleştirme ters yapılmıştır.",
 "Kırmızı renk nötr değil asidik ortamı, yeşil renk nötr ortamı gösterir.",
 "Yeşil renk pH 7 civarını, yani nötr ortamı gösterir; bazik değildir."],
"pH kâğıdının renk skalasında kırmızı küçük pH değerlerine (asidik), yeşil pH 7 civarına (nötr), mavi-mor büyük pH değerlerine (bazik) karşılık gelir. Çizimde 1. beherin önündeki kâğıt kırmızı, 2.'ninki yeşil, 3.'nünkü mavi-mordur. Kırmızıyı \"tehlike\" ve dolayısıyla baz sanan öğrenci B seçeneğine yönelebilir.","P23")
# 24
q("karar_tasarim","uzun şıklı","orta",
"Bir zeytin işleme tesisinde biriken atık suyun pH değeri 3,2'dir. Belediye, yalnız pH değeri 6 ile 9 arasında olan suların kanalizasyona verilmesine izin veriyor. Tesis sorumlusu Sevgi Hanım suyu boşaltmadan önce ne yapacağına karar verecek.\n\n**Sevgi Hanım'ın izlemesi gereken yol hangisidir?**",
["Suya azar azar kireçli su katmak; pH değeri 7 dolayına gelince boşaltmak",
 "Suya azar azar sirke katmak; pH değeri 2 dolayına gelince boşaltmak",
 "Suya bol miktarda kireçli su katmak; pH değeri 12 dolayına gelince boşaltmak",
 "Suya hiçbir şey katmamak; pH değeri 9'dan küçük olduğu için hemen boşaltmak"],
[None,"Asidik suya asidik madde katarak pH değerini daha da küçültür; aralıktan uzaklaşır.",
 "Baz kullanır ama fazlasını katar; pH 12 aralığın üst sınırını aşar.",
 "Yalnız üst sınıra bakar; 3,2 değeri alt sınır olan 6'dan küçüktür."],
"Suyun pH değeri 3,2'dir; asidiktir ve aralığın altındadır. pH değerini büyütmek için bazik bir madde gerekir; kireçli su baziktir. Baz fazla katılırsa pH değeri 9'u aşar, bu yüzden azar azar eklenip ölçülmeli ve su, 6-9 aralığına giren 7 dolayında boşaltılmalıdır.",kurgu="KG8")
# 25
CIZ["P25"]=tablo(["Ürün","pH","Kullanım yeri"],[["Mide ilacı","9,5","sindirim"],["El sabunu","10","temizlik"],["Cilt temizleme jeli","5,5","yüz bakımı"],["Çamaşır suyu","12,5","beyazlatma"]],gen=(4.8,2.0))
q("siniflandirma","tablolu","orta",
"Bir eczacı, raftaki dört ürünün pH değerlerini ve kullanım yerlerini tabloya yazarak müşterilere bilgi veriyor.\n\n**Eczacının tablosundaki ürünlerden hangisi diğerlerinden farklı gruptadır?**",
["Cilt temizleme jeli","Mide ilacı","El sabunu","Çamaşır suyu"],
[None,"Mide ilacının pH değeri 9,5'tir; baziktir ve diğer bazik ürünlerle aynı gruptadır.",
 "El sabununun pH değeri 10'dur; baziktir.",
 "Çamaşır suyunun pH değeri 12,5'tir; en kuvvetli bazik üründür ama yine bazik gruptadır."],
"Tabloda mide ilacı (9,5), el sabunu (10) ve çamaşır suyu (12,5) 7'den büyük pH değerleriyle bazik ürünlerdir. Cilt temizleme jelinin pH değeri ise 5,5'tir; 7'den küçük olduğu için hafif asidiktir. Çamaşır suyu en uçtaki değere sahip olduğu için farklı sanılabilir, ancak bu fark grup değil derece farkıdır.","P25")
# 26
GEM["P26"]=("""Two panels side by side. Panel 1 (left): a glass of milk freshly poured from a bottle in a refrigerator, cold and white. Panel 2 (right): the same glass of milk left on a warm kitchen counter next to a window with sun; the milk looks slightly lumpy with a thin curdled layer on top, and a small calendar on the wall shows a later day (no numbers, just one more page torn). No text, no numbers, no arrows.""",["Taze süt: pH 6,7","İki gün sonra: pH 4,6"])
q("neden_sonuc","görselli","zor",
"Ev ekonomisi dersinde Levent, buzdolabından çıkarıp mutfak tezgâhında unuttuğu sütün iki gün sonra kesildiğini fark ediyor ve iki ölçüm yapıyor.\n\n**Levent'in ölçümleri ve gözlemi için aşağıdaki açıklamalardan hangisi doğrudur?**",
["Sütteki bakteriler laktik asit üretmiş, pH değeri düşmüş ve süt daha asidik olmuştur.","Süt bozulunca baziğe dönmüş, bu yüzden pH değeri düşmüştür.","Sütün pH değeri düşmüş, bu da asitliğin azaldığını gösterir.","Süt sıcakta buharlaşıp koyulaştığı için pH değeri değişmiştir."],
[None,"pH değerinin düşmesi asitliğin arttığını gösterir; süt bazik olmamıştır.",
 "pH değeri düştükçe asitlik artar, azalmaz.",
 "Sütün kesilmesi buharlaşmadan değil, bakterilerin ürettiği asitten kaynaklanır."],
"Çizimin altındaki ölçümlere göre sütün pH değeri 6,7'den 4,6'ya düşmüştür; süt daha asidik olmuştur. Sıcak ortamda çoğalan bakteriler süt şekerinden laktik asit üretir; artan asitlik sütün kesilmesine yol açar. C seçeneği pH ile asitlik arasındaki ters ilişkiyi karıştırır.","P26",kurgu='KG17',islev='Öğrenci sütün iki ölçümdeki pH değerini yalnız görselden alır.')
# 27
q("hipotez_sinama","bağlam","orta",
"Ebru, \"Rengi koyu olan sıvılar daha asidiktir.\" hipotezini kuruyor. Kahve (koyu kahverengi, pH 5), kola (koyu kahverengi, pH 2,5), limon suyu (açık sarı, pH 2,2) ve sirke (renksiz, pH 3) ölçümlerini inceliyor.\n\n**Ebru'nun verileri hipotez hakkında ne gösterir?**",
["Hipotezi çürütür; renksiz sirke, koyu renkli kahveden daha asidiktir.","Hipotezi destekler; koyu renkli kola en asidik sıvıdır.","Hipotezi destekler; koyu renkli kahve en asidik sıvıdır.","Hipotez hakkında bilgi vermez; çünkü bütün sıvılar asidiktir."],
[None,"En küçük pH değeri limon suyundadır (2,2); kola en asidik değildir.",
 "Kahvenin pH değeri (5) en büyüktür; en az asidik sıvıdır.",
 "Sıvıların hepsi asidik olsa da asitlik dereceleri farklıdır; bu farklar rengin etkisini sınamaya yeter."],
"Hipoteze göre koyu renkli kahve ve kolanın en asidik sıvılar olması gerekirdi. Oysa en küçük pH değeri açık sarı limon suyuna (2,2), ardından kolaya (2,5) ve renksiz sirkeye (3) aittir; koyu renkli kahve ise pH 5 ile en az asidik sıvıdır. Bu veriler sıvının rengi ile asitliği arasında hipotezdeki gibi bir ilişki olmadığını gösterir.",kurgu='KG10')
# 28
CIZ["P28"]=ph_cetvel([(2.5,"X"),(9,"Y")],ok_alt=[(4,"?"),(11.5,"?")],bolge=True)
q("varsayim","görselli","zor",
"Öğretmen pH cetvelinde X ve Y çözeltilerinin yerini işaretliyor. Sonra X'e bol su, Y'ye ise biraz X eklendiğinde çözeltilerin cetvelde nereye gidebileceğini soru işaretleriyle gösteriyor.\n\n**Öğretmenin cetvelindeki alttaki soru işaretleri için aşağıdakilerden hangisi doğrudur?**",
["pH 4 olan nokta, X'e su eklendiğinde ulaşılabilecek bir değerdir.","pH 11,5 olan nokta, Y'ye X eklendiğinde ulaşılabilecek bir değerdir.","pH 4 olan nokta, Y'ye su eklendiğinde ulaşılabilecek bir değerdir.","İki nokta da X'e su eklendiğinde ulaşılabilecek değerlerdir."],
[None,"Y'ye asidik X eklenirse bazlık azalır; pH 9'dan büyümez, küçülür.",
 "Y'ye su eklenirse pH 7'ye doğru azalır ama 7'nin altına inemez.",
 "X'e su eklenince pH 7'ye yaklaşır ama 7'yi aşamaz; pH 11,5'e ulaşamaz."],
"X'in pH değeri 2,5'tir; su eklendikçe seyrelir ve pH değeri 7'ye doğru büyür, örneğin 4 olabilir. Y'nin pH değeri 9'dur; asidik X eklenirse bazlığı azalır ve pH değeri küçülür, 11,5'e çıkamaz. Su ise Y'nin pH değerini 7'nin altına indiremez; bu nedenle pH 4'e yalnız X'in seyreltilmesiyle ulaşılabilir.","P28")
# 29
GEM["P29"]=("""Single panel: a supermarket aisle with a shelf of liquid hand soaps and shower gels in plain bottles (no text on labels). A mother holding a toddler's hand picks a bottle with a simple drawing of a drop on its label and reads the back of it. No text, no numbers, no letters.""",["Ürün 1: pH 5,5 · Ürün 2: pH 7 · Ürün 3: pH 10"])
q("karar_tasarim","görselli","kolay",
"Bebeğinin cildi hassas olan Merve Hanım, cildin doğal pH değerinin yaklaşık 5,5 olduğunu okuyor ve cildin bu değerini en az bozacak sıvı sabunu seçmek istiyor.\n\n**Merve Hanım'ın seçmesi gereken ürün hangisidir?**",
["Ürün 1","Ürün 2","Ürün 3","Üç ürün de cildin pH değerini eşit etkiler."],
[None,"pH 7 nötrdür; cildin hafif asidik değerinden (5,5) farklıdır.",
 "pH 10 bazik bir değerdir; cildin pH değerinden en uzak üründür.",
 "Ürünlerin pH değerleri farklı olduğu için cilde etkileri de farklıdır."],
"Cildin doğal pH değeri yaklaşık 5,5'tir; bu değeri en az bozacak ürün pH değeri buna en yakın olandır. Çizimin altındaki bilgilere göre Ürün 1'in pH değeri tam 5,5'tir. Ürün 3'ün pH değeri 10'dur; bazik olduğu için cildin pH değerini en çok değiştirecek üründür.","P29")
# 30
q("oncullu","öncüllü","orta",
"pH değerleri bilinen K (pH 2), L (pH 7) ve M (pH 12) çözeltileriyle ilgili şu çıkarımlar yapılıyor:\n\nI. K mavi turnusol kâğıdını kırmızıya çevirir.\nII. M'ye L eklenirse M'nin pH değeri küçülür.\nIII. K ile M uygun miktarda karıştırılırsa karışımın pH değeri 7 olabilir.\n\n**Bu çıkarımlardan hangileri doğrudur?**",
ONC2,["I ve III de doğrudur; K asidiktir ve uygun karışım nötrleşebilir.","II de doğrudur; nötr çözelti eklemek bazı seyreltir ve pH değerini küçültür.","I de doğrudur; K asidik olduğu için mavi turnusolü kırmızıya çevirir.",None],
"K'nin pH değeri 2'dir; asidik olduğu için mavi turnusolü kırmızıya çevirir (I). L nötr (saf su gibi) bir çözeltidir; bazik M'ye eklenirse M seyrelir ve pH değeri 7'ye doğru küçülür (II). Asidik K ile bazik M uygun miktarlarda karıştırılırsa birbirlerinin etkisini giderir ve karışım nötr olabilir (III).",sira=True,dogru="I, II ve III")
# 31
CIZ["P31"]=cubuklar(["1. gün","2. gün","3. gün","4. gün","5. gün"],[5.6,5.5,4.3,4.1,5.4],"Yağmur suyunun pH'si",renk="#90caf9",ylim=(0,7),gen=(5,2.9),yatay=5.6,yatay_et="temiz yağmur (pH 5,6)")
q("veri_yorumlama","grafikli","orta",
"Bir çevre kulübü, beş gün boyunca okul bahçesinde topladığı yağmur suyunun pH değerini ölçüyor. Temiz yağmur suyunun pH değerinin yaklaşık 5,6 olduğunu biliyorlar.\n\n**Kulübün grafiğine göre hangi günlerde yağmur suyu temiz yağmur suyundan belirgin biçimde daha asidiktir?**",
["3. ve 4. gün","1. ve 2. gün","1. ve 5. gün","2. ve 5. gün"],
[None,"1. gün pH 5,6, 2. gün 5,5'tir; temiz yağmura çok yakındır.",
 "1. ve 5. gündeki değerler 5,6'ya çok yakındır.",
 "2. ve 5. gündeki değerler temiz yağmur suyununkine yakındır."],
"Grafikte 3. gün pH 4,3, 4. gün pH 4,1'dir; bu değerler 5,6'dan belirgin biçimde küçüktür ve yağmurun daha asidik olduğunu gösterir. Diğer günlerdeki değerler 5,4-5,6 arasındadır ve temiz yağmur suyuna yakındır. Temiz yağmur suyunun da 7 değil 5,6 civarında, yani hafif asidik olduğuna dikkat edilmelidir.","P31")
# 32
q("varsayim","bağlam","orta",
"Bir laboratuvarda pH metrenin pili bitmiştir ve elde yalnız mavi turnusol kâğıdı vardır. Laborant, pH değeri 9 ve pH değeri 12 olan iki çözeltinin hangisinin daha bazik olduğunu bulmak istiyor.\n\n**Laborant bu iki çözeltiyi mavi turnusol kâğıdıyla deneseydi ne olurdu?**",
["İki kâğıt da mavi kalır; hangi çözeltinin daha bazik olduğu anlaşılamazdı.","pH 12 olan çözeltideki kâğıt daha koyu kırmızı olur; o daha bazik bulunurdu.","pH 9 olan çözeltideki kâğıt kırmızıya döner; o asidik bulunurdu.","İki kâğıt da kırmızıya döner; ikisi de asidik bulunurdu."],
[None,"Mavi turnusol bazik ortamda kırmızıya dönmez; renk farkı oluşmaz.",
 "pH 9 olan çözelti baziktir; mavi turnusolün rengini değiştirmez.",
 "İki çözelti de baziktir; mavi turnusol ikisinde de mavi kalır."],
"Mavi turnusol kâğıdı yalnız asidik ortamda kırmızıya döner; pH 9 ve pH 12 olan bazik çözeltilerde mavi kalır. Turnusol bir çözeltinin asidik mi bazik mi olduğunu gösterir, ama asitlik ya da bazlık derecesini göstermez. Bu karşılaştırma için pH kâğıdı ya da pH metre gerekir.")
# 33
CIZ["P33"]=tablo(["Deneme","Su miktarı (mL)","Eklenen sabun (g)","pH"],[["1","100","1","9,2"],["2","100","2","9,6"],["3","200","2","9,3"],["4","100","4","10,0"]],gen=(5.2,2.0))
q("deney_tasarimi","tablolu","zor",
"Bir sabun atölyesinde çalışan Fikret, sabunlu suyun pH değerinin neye bağlı olduğunu araştırıyor ve dört denemenin sonucunu tabloya yazıyor.\n\n**Fikret, sabun miktarının pH değerine etkisini göstermek için hangi denemeleri karşılaştırmalıdır?**",
["1, 2 ve 4","2 ve 3","1 ve 3","1, 3 ve 4"],
[None,"2 ve 3'te sabun miktarı aynıdır; değişen su miktarıdır.",
 "1 ve 3'te hem su hem sabun miktarı farklıdır; iki değişken birlikte değişmiştir.",
 "3. denemede su miktarı farklı olduğu için sabunun etkisi ayrılamaz."],
"Sabun miktarının etkisini görmek için su miktarının sabit, sabun miktarının farklı olduğu denemeler karşılaştırılmalıdır. Tabloda 1, 2 ve 4. denemelerde su 100 mL'dir, sabun 1, 2 ve 4 g'dır; sabun arttıkça pH 9,2'den 10'a çıkmıştır. 2 ve 3. denemelerin karşılaştırması ise suyun etkisini (seyreltmeyi) gösterir.","P33")
# 34
GEM["P34"]=("""Single panel: a hiking scene by a mountain lake surrounded by pine forest. A student in a cap kneels at the lake shore and dips a strip of indicator paper into a small sample cup of lake water; his teacher stands next to him with a notebook. Dead fish lie on the shore near some brown dried water plants. No text, no numbers, no letters.""",["Göl suyu: pH 4,5 · Bu göldeki balık türleri için uygun aralık: pH 6,5 - 8"])
q("gunluk_yasam","görselli","orta",
"Doğa gezisinde göl kıyısında ölü balıklar gören Hakan, öğretmeniyle birlikte göl suyunun pH değerini ölçüyor.\n\n**Hakan'ın ölçüm sonucuna göre balık ölümleri için yapılabilecek en uygun açıklama hangisidir?**",
["Göl suyu, balıkların yaşayabildiği aralığa göre çok asidiktir.","Göl suyu, balıkların yaşayabildiği aralığa göre çok baziktir.","Göl suyu nötrdür; ölümlerin pH ile ilgisi yoktur.","Göl suyu hafif baziktir; balıklar için uygun aralıktadır."],
[None,"pH 4,5 değeri 7'den küçüktür; su bazik değil asidiktir.",
 "Nötr değer pH 7'dir; ölçülen değer 4,5'tir.",
 "pH 4,5 bazik değildir ve 6,5-8 aralığının dışındadır."],
"Ölçülen pH değeri 4,5'tir; balıklar için uygun aralık 6,5-8'dir. Bu değer aralığın çok altında kaldığı için göl suyu balıklar için fazla asidiktir ve ölümlerin olası bir nedenidir. pH 4,5 değeri asidik bölgededir; B seçeneği değeri doğru okusa da asidik-bazik bölgeleri karıştırır.","P34",kurgu='KG15',islev='Öğrenci gölün pH değerini ve uygun aralığı yalnız görselden alır.')
# 35
q("hata_bulma","bağlam","kolay",
"Bir öğrenci deney raporuna şu sonucu yazıyor: \"Sirkenin pH değeri 3, limon suyunun pH değeri 2 çıktı. Sirkenin pH değeri daha büyük olduğu için sirke limon suyundan daha asidiktir.\"\n\n**Öğrencinin çıkarımındaki hata aşağıdakilerden hangisidir?**",
["pH değeri küçüldükçe asitlik artar; limon suyu sirkeden daha asidiktir.","pH değerleri 7'den küçük olduğu için iki sıvı da baziktir.","pH değerleri eşit olmadığı için sıvılar karşılaştırılamaz.","Sirke ve limon suyu nötr maddelerdir; ölçümler yanlıştır."],
[None,"pH değeri 7'den küçük olan sıvılar baziktir değil, asidiktir.",
 "pH değerlerinin farklı olması, aksine karşılaştırmayı mümkün kılar.",
 "Sirke ve limon suyu asidiktir; ölçümler bu bilgiyle uyumludur."],
"Ölçümler doğrudur: sirkenin pH değeri 3, limon suyununki 2'dir ve ikisi de asidiktir. Hata çıkarımdadır; pH değeri küçüldükçe asitlik artar. Limon suyunun pH değeri daha küçük olduğu için limon suyu sirkeden daha asidiktir.")
# 36
CIZ["P74"]=phmetreler([dict(ph="3,0",et="Başlangıçtaki\nçözelti"),dict(ph="3,3",et="Q eklenince"),dict(ph="9,0",et="R eklenince")],gen=(5.4,3.2),ara=2.1)
q("deney_yorumlama","görselli","zor",
"Laborant Nevin Hanım, etiketleri düşmüş Q ve R şişelerinde ne olduğunu bilmiyor. pH değeri 3,0 olan çözeltiyi iki behere eşit miktarda bölüyor; birine Q, ötekine R sıvısından ekleyip ölçüm yapıyor.\n\n**Nevin Hanım'ın ölçümlerinden Q ve R için kesin olarak çıkarılabilecek sonuç hangisidir?**",
["R baziktir; Q ise saf su da olabilir, bazik bir sıvı da.",
 "Q ve R'nin ikisi de baziktir; ikisi de pH değerini büyütmüştür.",
 "Q ve R'nin ikisi de saf sudur; ikisi de çözeltiyi seyreltmiştir.",
 "Q baziktir; R ise saf su da olabilir, bazik bir sıvı da."],
[None,"pH değerini büyüten her sıvıyı bazik sayar; saf su da asidik çözeltiyi seyrelterek pH değerini büyütür.",
 "Suyun pH değerini 7'nin üstüne çıkarabileceğini sanır; R'li beher 9,0'a ulaşmıştır.",
 "İki sıvının sonucunu karıştırır; 7'yi aşan beher Q'nun değil R'nin eklendiğidir."],
"Asidik çözeltiye saf su eklenirse pH değeri 7'ye doğru büyür ama 7'yi aşamaz. R eklenince değer 9,0 olmuş, yani 7 aşılmıştır; bunu yalnız bazik bir sıvı yapabilir. Q eklenince değer 3,3'tür; bu artış saf suyla seyreltmeden de az miktarda bazdan da kaynaklanabilir, bu ölçüm ikisini ayırt etmez.","P74",kurgu="KG6",islev="Öğrenci eklemeden önceki ve sonraki pH değerlerini yalnız görselden alır.")
# 37
q("model_benzetme","uzun şıklı","zor",
"Tarkan, pH değerlerini bir koşu yarışının sonuç listesine benzetiyor: \"Listede sıra numarası küçüldükçe koşucu öne geçer. pH değeri küçüldükçe de çözelti asitlikte öne geçer.\" Öğretmeni, benzetmenin yararlı olduğunu ama pH'nin bir özelliğini göstermediğini söylüyor.\n\n**Tarkan'ın benzetmesinin gösteremediği özellik hangisidir?**",
["7'den sonra çözeltilerin bazik özellik göstermeye başlaması",
 "pH değeri 2 olan çözeltinin 5 olandan daha asidik olması",
 "pH değeri büyüdükçe çözeltinin asitliğinin azalması",
 "Çözeltilerin asitlik derecesine göre sıralanabilmesi"],
[None,"Benzetme bunu gösterir: 2. sıradaki koşucu, 5. sıradakinin önündedir.",
 "Benzetme bunu gösterir: sıra numarası büyüdükçe koşucu geriye düşer.",
 "Benzetme bunu gösterir: sonuç listesi zaten bir sıralamadır."],
"Yarış listesi, sayı küçüldükçe bir özelliğin öne çıktığını gösterir; bu yönüyle pH değeri ile asitlik arasındaki ters ilişkiye uyar. Listede koşucuların türünün değiştiği bir orta nokta yoktur. pH'de ise 7 nötr noktadır ve 7'den büyük değerlerde çözelti artık baziktir; benzetme bunu göstermez.",kurgu="KG12")
# 38
CIZ["P38"]=renk_tablo(["Sıvı","pH kâğıdı rengi","Lahana suyu rengi"],[["1","renk:kırmızı","renk:pembe-kırmızı"],["2","renk:yeşil","renk:mor"],["3","renk:lacivert","renk:yeşil"],["4","renk:turuncu","renk:pembe"]],ilk_gen=1.0,gen_h=2.1)
q("siniflandirma","tablolu","zor",
"Bir öğrenci dört sıvıyı pH kâğıdı ve lahana suyuyla deniyor. Öğretmeni pH kâğıdının skalasını hatırlatıyor: kırmızı pH 1-2, turuncu pH 3-4, yeşil pH 7, lacivert pH 11-12.\n\n**Öğrencinin tablosuna göre sıvıların asitliği en fazla olandan en aza doğru sıralaması hangisidir?**",
["1, 4, 2, 3","3, 2, 4, 1","4, 1, 2, 3","1, 2, 4, 3"],
[None,"Sıralama tersine yapılmıştır; bu en bazikten en asidiğe doğrudur.",
 "Turuncu (pH 3-4), kırmızıdan (pH 1-2) daha az asidiktir.",
 "2. sıvı nötrdür (pH 7); asidik olan 4. sıvıdan sonra gelmelidir."],
"pH kâğıdı skalasına göre 1. sıvı pH 1-2, 4. sıvı pH 3-4, 2. sıvı pH 7, 3. sıvı pH 11-12 aralığındadır. Asitlik pH küçüldükçe arttığı için sıralama 1, 4, 2, 3'tür. Lahana suyu renkleri de bu sıralamayla uyumludur; ancak pH kâğıdı asidik sıvıların derecesini daha ayrıntılı gösterir.","P38")
# 39
GEM["P39"]=("""Single panel: a car repair garage. On a workbench stand three containers side by side with plain blank labels: (1) a car battery with a corrosion hazard diamond icon (no letters) on its side, (2) a bottle of car shampoo with a simple drawing of foam, (3) a jug of distilled water with a simple drawing of a water drop. A digital pH meter with a blank display lies on the bench. A mechanic wearing gloves and goggles holds a small beaker. No text, no numbers, no letters.""",["1","2","3"])
q("gunluk_yasam","görselli","zor",
"Oto tamircisi Ramazan Usta, tezgâhındaki üç sıvının pH değerini ölçüp bir tabloya yazacak: akü sıvısı, araba şampuanı ve saf su. Çırağı ölçümden önce tahminde bulunuyor.\n\n**Çırağın yapabileceği en doğru tahmin hangisidir?**",
["1'in pH değeri 7'den küçük, 2'ninki 7'den büyük, 3'ünkü 7'ye eşit çıkar.","1'in pH değeri 7'den büyük, 2'ninki 7'den küçük, 3'ünkü 7'ye eşit çıkar.","Üçünün de pH değeri 7 çıkar; çünkü hepsi sıvıdır.","1'in pH değeri 14, 3'ünkü 0 çıkar."],
[None,"Akü sıvısı sülfürik asit içerir; pH değeri 7'den küçüktür.",
 "Sıvı olmak pH değerinin 7 olacağını göstermez; asidik ve bazik sıvılar da vardır.",
 "Saf suyun pH değeri 0 değil 7'dir; akü sıvısı da bazik değil asidiktir."],
"Akü sıvısı sülfürik asit içerdiği için kuvvetli asidiktir; pH değeri 7'den çok küçüktür. Araba şampuanı sabun gibi bazik özellik gösterir; pH değeri 7'den büyüktür. Saf su nötrdür ve pH değeri 7'dir; B seçeneği asit ve bazı yer değiştirerek verir.","P39",kurgu='KG5',islev='Öğrenci numaralandırılmış sıvıların hangileri olduğunu yalnız görselden alır.')
# 40
q("olumsuz_kok","bağlam","orta",
"Cam temizleyicisi üreten bir atölyede çalışan Pelin, hazırladığı karışımın pH değerini 10 ölçüyor ve bu karışımla yapacağı denemeleri önceden tahmin ediyor.\n\n**Pelin'in karışımı için aşağıdaki tahminlerden hangisi <u>yanlıştır</u>?**",
["Mavi turnusol kâğıdını kırmızıya çevirir.","Kırmızı lahana suyunu yeşile çevirir.","Kırmızı turnusol kâğıdını maviye çevirir.","Üzerine saf su eklenirse pH değeri küçülür."],
[None,"pH 10 olan çözelti baziktir; lahana suyu bazik ortamda yeşil olur.",
 "Bazik çözeltiler kırmızı turnusolü maviye çevirir; tahmin doğrudur.",
 "Bazik çözelti seyreldikçe pH değeri 7'ye doğru küçülür; tahmin doğrudur."],
"pH değeri 10 olan çözelti baziktir. Bazik çözelti kırmızı turnusolü maviye çevirir ve lahana suyunu yeşile döndürür; su eklenirse seyrelir ve pH değeri 7'ye doğru küçülür. Mavi turnusolü kırmızıya çevirmek ise asidik çözeltilerin özelliğidir; bu nedenle bu tahmin yanlıştır.",kurgu='KG5')
# 41
CIZ["P75"]=cizgiler([0,1,2,3,4,5,6],[[6.6,5.3,5.0,6.1,7.4,8.1,8.0]],[""],"Süre (hafta)","Karışımın pH değeri",ylim=(4,9),gen=(5,2.9),xt=[0,1,2,3,4,5,6])
q("veri_yorumlama","grafikli","orta",
"Okul bahçesindeki kompost kutusuna sebze artıkları ve kuru yaprak atan öğrenciler, karışımın pH değerini her hafta ölçüyor (temsilî veriler). Öğretmenleri, kompostun asidik evreden bazik evreye geçtiği zamanı bulmalarını istiyor.\n\n**Öğrencilerin aradığı geçiş hangi haftalar arasında gerçekleşmiştir?**",
["3. ile 4. hafta","0. ile 1. hafta","2. ile 3. hafta","4. ile 5. hafta"],
[None,"pH değerinin en hızlı değiştiği aralığı seçer; değer 6,6'dan 5,3'e inmiş, karışım asidik kalmıştır.",
 "Değerin küçülmeyi bırakıp büyümeye başladığı yeri seçer; 5,0 ve 6,1'in ikisi de 7'den küçüktür.",
 "En büyük değere ulaşılan aralığı seçer; karışım 4. haftada zaten baziktir (7,4)."],
"Asidik ile bazik ortamı ayıran değer 7'dir. Grafikte pH değeri 3. haftada 6,1 (asidik), 4. haftada 7,4'tür (bazik); 7 bu iki ölçüm arasında aşılmıştır. 2. haftadan sonra pH değeri büyümeye başlasa da karışım 7'yi aşana kadar asidik kalır.","P75",kurgu="KG3",islev="Öğrenci haftalara göre pH değişimini yalnız görselden alır.")
# 42
GEM["P42"]=("""Two panels side by side showing two school students doing the same experiment at a lab bench. Panel 1 (left): student A dips a strip of universal indicator paper into a beaker and compares its colour to a colour chart card. Panel 2 (right): student B dips the metal probe of a digital pH meter (display blank, no digits) into an identical beaker. Both wear goggles. No text, no numbers, no letters.""",["1. öğrenci: pH kâğıdı → yaklaşık 4","2. öğrenci: pH metre → 4,3"])
q("karsilastirma","görselli","kolay",
"Aynı limonata örneğinin pH değerini iki öğrenci farklı araçlarla ölçüyor. Çıkan değerler aynı olmayınca öğretmenlerine danışıyorlar.\n\n**Öğrencilerin kullandıkları araçlar için aşağıdakilerden hangisi doğrudur?**",
["İkisi de limonatanın asidik olduğunu gösterir; pH metre daha ayrıntılı bir değer verir.","pH kâğıdı limonatanın bazik, pH metre asidik olduğunu gösterir.","İki araç farklı sonuç verdiği için ölçümlerden biri kesinlikle yanlıştır.","pH metre yalnız bazik, pH kâğıdı yalnız asidik çözeltileri ölçer."],
[None,"pH kâğıdı yaklaşık 4 değerini göstermiştir; bu da asidik bir değerdir.",
 "4 ile 4,3 birbirine çok yakındır; fark ölçüm araçlarının duyarlılığından kaynaklanır.",
 "İki araç da 0-14 aralığındaki bütün değerleri ölçebilir."],
"Çizimin altındaki sonuçlara göre pH kâğıdı yaklaşık 4, pH metre 4,3 değerini vermiştir; iki değer de 7'den küçüktür ve limonatanın asidik olduğunu gösterir. pH kâğıdı rengi skalayla karşılaştırarak yaklaşık bir değer verirken pH metre ondalıklı, daha ayrıntılı bir değer verir. Bu küçük fark ölçümlerden birinin yanlış olduğunu değil, araçların duyarlılığının farklı olduğunu gösterir.","P42",kurgu='KG1',islev='Öğrenci iki aracın verdiği değerleri yalnız görselden alır.')
# 43
q("surec_siralama","öncüllü","zor",
"Staj yapan bir teknisyen adayı, sabunlu suyun pH değerini pH metreyle ölçmek için şu işlemleri sırasıyla yazıyor:\n\n1. pH metrenin ucunu saf suyla yıkayıp kurulamak\n2. Ucu sabunlu suya daldırıp gösterge sabitlenince değeri okumak\n3. Değeri tabloya kaydetmek\n4. Ucu yeniden saf suyla yıkamak\n\n**Adayın 1. ve 4. adımları yapmasının amacı aşağıdakilerden hangisidir?**",
["Farklı ölçümlerin birbirini etkilemesini önlemek","pH metrenin pH değerini 7'ye ayarlamak","Sabunlu suyun pH değerini düşürmek","Sabunlu suyu daha bazik hâle getirmek"],
[None,"Yıkama ayarlama (kalibrasyon) işlemi değildir; ucu temizler.",
 "Yıkama sabunlu suya değil pH metrenin ucuna yapılır; sabunlu su seyreltilmez.",
 "Saf su bazlığı artırmaz; ayrıca yıkama sabunlu suyu değiştirmek için yapılmaz."],
"pH metrenin ucunda önceki ölçümden kalan bir sıvı varsa yeni ölçümü etkiler. 1. adımda uç ölçümden önce, 4. adımda ölçümden sonra saf suyla yıkanarak hem bu ölçümün hem de bir sonrakinin başka sıvı kalıntılarından etkilenmesi önlenir. Yıkama, sabunlu suyun kendisini değiştirmek için yapılmaz.",kurgu='KG17')
# 44
CIZ["P44"]=ph_cetvel([(1,"K"),(4,"L"),(7,"M"),(13,"N")],bolge=False,gen=(6,1.7))
q("varsayim","görselli","zor",
"Öğretmen, cetvelde yerleri gösterilen K, L, M ve N çözeltilerinden ikisini karıştırarak pH değeri 7'ye yakın bir karışım elde etmek istiyor. Öğrencilerden hangi ikisini karıştırması gerektiğini soruyor.\n\n**Öğretmenin uygun miktarlarda karıştırması gereken çözeltiler hangileridir?**",
["K ve N","K ve L","L ve M","M ve N"],
[None,"K ve L'nin ikisi de asidiktir; karışım asidik kalır.",
 "L asidik, M nötrdür; karışım asidik kalır, yalnız seyrelir.",
 "M nötr, N baziktir; karışım bazik kalır."],
"Cetvelde K'nin pH değeri 1 (kuvvetli asidik), L'ninki 4 (asidik), M'ninki 7 (nötr), N'ninki 13'tür (kuvvetli bazik). Bir karışımın nötre yaklaşması için asidik ve bazik bir çözeltinin birbirinin etkisini gidermesi gerekir; bu yalnız K ile N'nin karıştırılmasıyla olur. Nötr M ile karıştırma yalnız seyreltme yapar ve karışım 7'ye yaklaşsa da asidik ya da bazik kalır.","P44")
# 45
q("gorus_degerlendirme","bağlam","zor",
"Bir televizyon programında pH ile ilgili üç yorum yapılıyor.\nUzman 1: \"Saf suyun pH değeri 7'dir; içine bir miktar sirke damlatılınca pH değeri 7'nin altına iner.\"\nUzman 2: \"pH değeri 0 olan bir çözelti, hiç asit içermeyen çözeltidir.\"\nUzman 3: \"Lavabo açıcının pH değeri 13-14 civarındadır; bu nedenle dikkatle kullanılmalıdır.\"\n\n**Hangi uzmanların yorumları doğrudur?**",
["1 ve 3","Yalnız 2","1 ve 2","2 ve 3"],
[None,"pH 0 çok kuvvetli asidik bir ortamı gösterir; asit içermemek değildir.",
 "2. uzman yanılmaktadır; 1. uzman haklıdır.",
 "3. uzman doğrudur ama 2. uzman değildir."],
"Saf su nötrdür (pH 7); sirke asidik olduğu için eklenince pH 7'nin altına iner (Uzman 1 doğru). pH değeri 0, asit içermeyen değil, tam tersine çok kuvvetli asidik bir çözeltiyi gösterir (Uzman 2 yanlış). Lavabo açıcılar kuvvetli bazdır ve pH değerleri 13-14 civarındadır; cilde ve göze zarar verdikleri için dikkatle kullanılmalıdır (Uzman 3 doğru).")
# 46
CIZ["P46"]=tablo(["Bölge","Toprak pH'si","Ekilen ürün","Verim"],[["A","5,0","çay","yüksek"],["B","5,2","şeker pancarı","düşük"],["C","7,5","şeker pancarı","yüksek"],["D","7,4","çay","düşük"]],gen=(5.2,2.0))
q("veri_yorumlama","tablolu","zor",
"Bir tarım danışmanı, dört bölgedeki toprakların pH değerlerini, ekilen ürünleri ve verimi tabloda karşılaştırıyor.\n\n**Danışmanın tablosu aşağıdaki yorumlardan hangisini destekler?**",
["Çay asidik, şeker pancarı hafif bazik topraklarda daha verimlidir.","Çay ve şeker pancarı asidik topraklarda daha verimlidir.","Toprak pH'si verimi etkilemez.","Şeker pancarı asidik, çay hafif bazik topraklarda daha verimlidir."],
[None,"Şeker pancarı asidik B bölgesinde düşük verim vermiştir.",
 "Aynı ürün farklı pH'deki topraklarda farklı verim vermiştir; pH etkilidir.",
 "İlişki ters kurulmuştur; çay asidik A'da, şeker pancarı hafif bazik C'de verimlidir."],
"Tabloda çay pH 5,0 olan A'da yüksek, pH 7,4 olan D'de düşük verim vermiştir. Şeker pancarı ise pH 7,5 olan C'de yüksek, pH 5,2 olan B'de düşük verim vermiştir. Bu veriler çayın asidik, şeker pancarının hafif bazik toprakları sevdiğini destekler; aynı ürünün farklı pH'de farklı verim vermesi toprak pH'sinin etkili olduğunu gösterir.","P46")
# 47
q("deney_tasarimi","uzun şıklı","orta",
"Rukiye, \"Portakal suyu, elma suyundan daha asidiktir.\" hipotezini sınamak istiyor.\n\n**Rukiye'nin hipotezini sınamak için yapacağı en uygun deney hangisidir?**",
["Eşit hacimdeki taze portakal ve elma sularının pH değerlerini aynı pH metreyle ölçüp karşılaştırmak","İki meyve suyunu mavi turnusol kâğıdıyla deneyip kâğıdın kırmızıya dönüp dönmediğine bakmak","İki meyve suyunun tadına bakıp hangisinin daha ekşi olduğunu belirlemek","Portakal suyunun pH değerini ölçüp elma suyunu ölçmeden karşılaştırma yapmak"],
[None,"Turnusol iki sıvının da asidik olduğunu gösterir ama hangisinin daha asidik olduğunu göstermez.",
 "Tadım güvenli ve bilimsel bir ölçüm yöntemi değildir.",
 "Karşılaştırma için iki sıvının da ölçülmesi gerekir."],
"Hipotez iki sıvının asitlik derecelerini karşılaştırır; bunun için sayısal bir ölçüm gerekir. Aynı pH metreyle eşit hacimdeki iki meyve suyunun pH değeri ölçülür; pH değeri küçük olan daha asidiktir. Turnusol kâğıdı yalnız asidik-bazik ayrımı yaptığı için B seçeneği bu karşılaştırmaya yetmez.",kurgu='KG11')
# 48
CIZ["P48"]=agac(["pH değeri 7'den büyük olan çözeltiler baziktir.","pH değeri küçüldükçe asitlik azalır.","Asidik bir çözeltiye su eklenirse pH değeri 7'yi aşabilir."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="orta",g="P48",kurgu="KG8",
 k="Yüzme havuzunun bakım görevlisi Tülin, pH eğitiminin sonunda verilen ağaçta I. ifadeden başlıyor; doğru bulduğu ifadede D, yanlış bulduğunda Y dalından ilerliyor. Eğitmen, Tülin'in üç kararını da onaylıyor.\n\n**Tülin ağaçta hangi çıkışa ulaşmıştır?**",
 s=["2",
 "3",
 "4",
 "8"],
 cel=["2. çıkış D-D-Y yoludur; II'nin yanlış olduğu gözden kaçırılmıştır.",
 "3. çıkış D-Y-D yoludur; III'ün yanlış olduğu gözden kaçırılmıştır.",
 None,
 "8. çıkış Y-Y-Y yoludur; I doğru bir ifadedir."],
 coz="I doğrudur: pH değeri 7'den büyük çözeltiler baziktir. II yanlıştır: pH değeri küçüldükçe asitlik artar. III yanlıştır: asidik bir çözelti seyreltildikçe pH 7'ye yaklaşır ama onu aşamaz. D-Y-Y yolu 4. çıkışa götürür.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="4"))
# 49
GEM["P49"]=("""Single panel: a hospital laboratory. A lab technician in a white coat holds a small test tube with a red blood sample next to a compact blood gas analyser machine whose screen is blank (no digits). In the background shelves with plain sample racks. No text, no numbers, no letters.""",["Sağlıklı insanda kan pH'si: 7,35 - 7,45","Hastanın kan pH'si: 7,25"])
q("hata_bulma","görselli","orta",
"Laborant Saliha Hanım, bir hastanın kan pH değerini ölçüyor. Stajyer öğrenci sonucu görünce \"Kanın pH değeri 7'den büyük, demek ki hasta normal.\" diyor.\n\n**Stajyerin yorumundaki hata aşağıdakilerden hangisidir?**",
["Ölçüt 7'yi aşmak değil, sağlıklı aralıkta olmaktır; sonuç bu aralığın altındadır.","Kanın pH değeri 7'den küçük olmalıdır; ölçüm hatalıdır.","pH değeri 7,25 olan kan asidiktir; çünkü 7,35'ten küçüktür.","Kanın pH değeri ölçülemez; sonuç geçersizdir."],
[None,"Sağlıklı kanın pH değeri 7,35-7,45'tir; 7'den büyüktür.",
 "pH 7,25, 7'den büyük olduğu için asidik değil hafif baziktir; ancak sağlıklı aralığa göre düşüktür.",
 "Kan pH'si laboratuvarda ölçülebilir ve tanıda kullanılır."],
"Çizimin altındaki bilgiye göre sağlıklı kan pH'si 7,35-7,45 aralığındadır; hastanın değeri 7,25'tir. Bu değer 7'den büyük olsa da sağlıklı aralığın altındadır; vücut için önemli olan dar bir aralıkta kalmaktır. C seçeneği değerin düşük olduğunu doğru görür ama 7,25'i yanlış biçimde asidik sayar.","P49",kurgu='KG4',islev='Öğrenci hastanın kan pH değerini ve sağlıklı aralığı yalnız görselden alır.')
# 50
q("karsilastirma","bağlam","kolay",
"İçme sularında pH değerinin 6,5 ile 9,5 arasında olması isteniyor. Bir köyün muhtarı dört çeşmenin suyunu ölçtürüyor: 1. çeşme 6,1; 2. çeşme 6,8; 3. çeşme 8,4; 4. çeşme 9,9.\n\n**Muhtarın ölçtürdüğü sulardan hangisi istenen aralıktadır ve asidiktir?**",
["2. çeşme","1. çeşme","3. çeşme","4. çeşme"],
[None,"Yalnız asidik olmasına bakar; 6,1 değeri 6,5'ten küçüktür, aralığın dışındadır.",
 "Yalnız aralığa bakar; 8,4 değeri 7'den büyüktür, su baziktir.",
 "En büyük pH değerini en asidik sayar; 9,9 hem baziktir hem aralığın dışındadır."],
"İki koşul birlikte aranır. 6,5-9,5 aralığında olan sular 2. (6,8) ve 3. (8,4) çeşmelerdedir. Asidik olması için pH değeri 7'den küçük olmalıdır; bu iki sudan yalnız 2. çeşmeninki 7'den küçüktür.",kurgu="KG8")
# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""Single panel: laboratory materials laid out on a white bench, seen from slightly above: a digital pH meter with probe (blank display), a wash bottle of distilled water, five identical clean beakers, a 100 mL graduated cylinder, a bottle of lemon juice, a jug of distilled water, a dropper, a notebook and pencil, safety goggles. No people, no text, no numbers.""",[])
o("deney_tasarimi","orta",
"Nihal, çizimdeki malzemelerle \"Limon suyuna eklenen su miktarı pH değerini nasıl etkiler?\" sorusunu araştırmak istiyor.",
[("Bu araştırma için bir hipotez yazınız.","Limon suyuna eklenen su miktarı arttıkça çözeltinin pH değeri büyür (7'ye yaklaşır) ama 7'yi aşmaz.",2,
  "pH'nin büyüyeceğini yazıp 7'yi aşmayacağını belirtmeyen cevap 1 puan."),
 ("Deneyin adımlarını değişkenleri de belirterek yazınız.","Beş behere eşit hacimde (ör. 20 mL) limon suyu konur; dereceli silindirle sırasıyla 0, 20, 40, 60, 80 mL saf su eklenir. Her beherin pH değeri ölçülür; ölçümler arasında pH metrenin ucu saf suyla yıkanır. Bağımsız: eklenen su miktarı; bağımlı: pH değeri; kontrol: limon suyu miktarı, aynı pH metre, sıcaklık.",3,
  "Su miktarının değiştirildiği ve pH'nin ölçüldüğü adımları yazıp değişkenlerden birini belirtmeyen cevap 2 puan; yalnız \"suya ekleyip ölçerim\" düzeyindeki cevap 1 puan."),
 ("Sonuçları gösterecek grafiğin eksenlerini ve beklediğiniz biçimini yazınız.","Çizgi grafiği; yatay eksen eklenen su (mL), dikey eksen pH. pH değeri artan ama 7'ye yaklaştıkça artışı yavaşlayan bir eğri beklenir.",2,
  "Eksenleri doğru yazıp beklenen biçimi vermeyen cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=ph_cetvel([(2,"Limon"),(3,"Sirke"),(6.5,"Süt"),(8.5,"Karbonatlı su"),(10,"Sabunlu su"),(12.5,"Çamaşır suyu")],gen=(6,2.4))
o("veri_yorumlama","kolay",
"Bir fen kitabında bazı maddelerin pH değerleri cetvel üzerinde gösterilmiştir.",
[("Cetveldeki maddeleri asidik ve bazik olarak gruplayınız.","Asidik: limon, sirke, süt. Bazik: karbonatlı su, sabunlu su, çamaşır suyu.",2,
  "Beş maddeyi doğru gruplayan cevap 1 puan."),
 ("En asidik ve en bazik maddeyi gerekçesiyle yazınız.","En asidik: limon (pH değeri en küçük, 2). En bazik: çamaşır suyu (pH değeri en büyük, 12,5).",2,
  "İkisini gerekçesiz ya da yalnız birini gerekçesiyle veren cevap 1 puan."),
 ("Nötr noktaya en yakın maddeyi belirleyiniz ve kararınızı pH değerleriyle açıklayınız.","Süt; pH değeri 6,5'tir, 7'ye uzaklığı 0,5'tir ve cetveldeki diğer maddelerin hepsinden 7'ye daha yakındır.",2,
  "Sütü bulup 7'ye uzaklıkları karşılaştırmayan cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=cizgiler([0,5,10,15,20,25],[[12,11.6,11,7,3,2.5]],[""],"Eklenen asit çözeltisi (mL)","pH",ylim=(0,14),gen=(5,2.9),yatay=7,yatay_et="nötr")
o("grafik_yorumlama","zor",
"Kimya kulübünde Doğan, bir baz çözeltisine damlalıkla asit çözeltisi ekleyip pH değişimini grafikle gösteriyor (temsilî veriler).",
[("Başlangıçtaki çözelti ne tür bir çözeltidir? Grafikten gerekçe gösteriniz.","Baziktir; 0 mL'de pH değeri 12'dir ve 7'den büyüktür.",1,
  "Kısmi puan yoktur."),
 ("Karışım kaç mL asit eklendiğinde nötr olmuştur? Bu noktada ne olduğunu açıklayınız.","15 mL; eklenen asit bazın etkisini tamamen gidermiş, karışım nötrleşmiştir (pH 7).",3,
  "Değeri doğru okuyup olayı açıklamayan cevap 2 puan; yalnız açıklama yapıp değeri yanlış okuyan cevap 1 puan."),
 ("25 mL asit eklendiğinde karışım lahana suyuyla denenirse hangi renk beklenir? Nedenini yazınız.","Pembe-kırmızı; 25 mL'de pH değeri 2,5'tir, karışım asidiktir.",3,
  "Rengi doğru yazıp gerekçeyi grafikteki pH değeriyle ilişkilendirmeyen cevap 2 puan; yalnız \"asidik\" deyip rengi yazmayan cevap 1 puan.")],"P53")
# O4
GEM["P54"]=("""Two panels side by side showing the same farm field. Panel 1 (left): a field with weak, small, yellowish plants; an engineer measures the soil with a handheld digital soil pH meter (blank display). Panel 2 (right): the same field a season later with tall healthy green plants; a farmer spreading white powdered garden lime from a sack is shown in a small circular inset at the corner. No text, no numbers, no arrows.""",["Önce: toprak pH 4,8","Bir mevsim sonra: toprak pH 6,6"])
o("gunluk_yasam","orta",
"Bir ziraat mühendisi, verimi düşük bir tarlanın toprağını ölçüyor ve bir öneride bulunuyor. Bir mevsim sonra yeniden ölçüm yapıyor.",
[("İlk ölçüme göre toprağın asitlik-bazlık durumunu yazınız.","pH 4,8 olduğu için toprak asidiktir.",1,
  "Kısmi puan yoktur."),
 ("Toprağa serpilen kirecin pH değerini nasıl değiştirdiğini ölçümlerle açıklayınız.","Kireç baziktir; topraktaki asidin etkisini azaltmış ve pH 4,8'den 6,6'ya yükselmiştir. Toprak hâlâ hafif asidiktir ama nötre yaklaşmıştır.",3,
  "pH'nin yükseldiğini ve kirecin bazik olduğunu yazıp toprağın hâlâ hafif asidik olduğunu belirtmeyen cevap 2 puan; yalnız \"pH yükseldi\" diyen cevap 1 puan."),
 ("Gereğinden fazla kireç kullanılırsa toprağın pH değerinde ve üründe neler olabileceğini nedeniyle açıklayınız.","Toprak bazik hâle gelebilir (pH 7'nin üstüne çıkabilir); kireç bazik olduğu için fazlası ortamı bazik yapar. Bu da nötr-hafif asidik toprak seven bitkilerin verimini düşürebilir.",3,
  "Toprağın bazikleşeceğini söyleyip nedeni ya da sonucu yazmayan cevap 2 puan; yalnız \"zarar verir\" diyen cevap 1 puan.")],"P54")
# O5
CIZ["P55"]=tablo(["Ürün","pH"],[["Cilt temizleme jeli","5,5"],["Bulaşık deterjanı","8"],["Kireç sökücü","1"],["Çamaşır suyu","12,5"],["Saf su","7"]],gen=(3.8,2.3))
o("siniflandirma","orta",
"Bir temizlik firması, ürünlerinin pH değerlerini tabloda listeliyor ve depo görevlisinden ürünleri gruplamasını istiyor.",
[("Tablodaki ürünleri asidik, nötr ve bazik olarak gruplayınız.","Cilt temizleme jeli: asidik; bulaşık deterjanı: bazik; kireç sökücü: asidik; çamaşır suyu: bazik; saf su: nötr.",2,
  "Dört ürünü doğru sınıflandıran cevap 1 puan."),
 ("Görevli, kuvvetli asidik ve kuvvetli bazik ürünleri ayrı raflara koymak istiyor. Hangi ürünleri ayırmalıdır? Gerekçesiyle yazınız.","Kireç sökücü (pH 1, kuvvetli asidik) ve çamaşır suyu (pH 12,5, kuvvetli bazik); pH değerleri 7'den en uzak ürünlerdir ve karıştırıldıklarında tehlikeli olabilirler.",3,
  "İki ürünü bulup gerekçe yazmayan cevap 2 puan; yalnız birini bulan cevap 1 puan."),
 ("Cilt temizleme jelinin pH değerinin neden 5,5 seçildiğini tahmin ediniz.","Cildin doğal pH değeri yaklaşık 5,5'tir (hafif asidik); bu değere yakın bir ürün cildin doğal yapısını bozmaz.",2,
  "Cildin hafif asidik olduğunu belirtmeden \"cilde zararsız olsun diye\" diyen cevap 1 puan.")],"P55")
# O6
CIZ["P56"]=phmetreler([dict(ph="2,0",et="1. beher"),dict(ph="2,0",et="2. beher"),dict(ph="7,0",et="3. beher")],gen=(5,3.0))
o("deney_yorumlama","zor",
"Bir öğretmen, 1. ve 2. beherlere aynı asit çözeltisinden eşit hacimde koyuyor; 3. behere saf su koyuyor. Ardından 1. behere bir miktar saf su, 2. behere bir miktar baz çözeltisi ekleyeceğini söylüyor. Çizimde eklemeden önceki ölçümler gösterilmiştir.",
[("1. behere saf su eklenince pH değeri nasıl değişir? Bir sınır belirterek açıklayınız.","pH değeri büyür (ör. 2'den 3'e çıkabilir); çözelti seyrelir ve asitliği azalır, ama 7'yi aşamaz; çözelti asidik kalır.",2,
  "pH'nin büyüyeceğini yazıp 7 sınırını belirtmeyen cevap 1 puan."),
 ("2. behere baz eklendikçe pH değeri hangi değerlerden geçebilir? Açıklayınız.","pH 2'den başlayarak büyür; yeterli baz eklenirse 7 olur (nötrleşme), daha fazla baz eklenirse 7'nin üstüne çıkar ve karışım bazik olur.",3,
  "Nötrleşmeyi yazıp fazla bazla bazik hâle geleceğini belirtmeyen cevap 2 puan; yalnız \"pH büyür\" diyen cevap 1 puan."),
 ("3. beherin deneydeki görevini yazınız.","Nötr ortamın pH değerini (7) göstererek karşılaştırma yapmayı sağlar; ayrıca pH metrenin doğru ölçüp ölçmediğini kontrol etmeye yarar.",2,
  "Yalnız \"karşılaştırma için\" diyen cevap 1 puan.")],"P56")
# O7
CIZ["P57"]=cubuklar(["Kola","Portakal\nsuyu","Elma\nsuyu","Süt","Su"],[2.5,3.5,3.8,6.7,7],"pH",renk=["#ff1744","#ff9100","#ffc400","#c6ff00","#76d275"],ylim=(0,8),gen=(5,2.9),yatay=5.5,yatay_et="mine aşınma sınırı (pH 5,5)")
o("karar_tasarim","orta",
"Diş hekimi, bir okul sağlık gününde içeceklerin pH değerlerini ve diş minesinin aşınmaya başladığı sınırı gösteren grafiği öğrencilere sunuyor.",
[("Grafikteki hangi içecekler diş minesi için risk oluşturur? Gerekçesiyle yazınız.","Kola, portakal suyu ve elma suyu; pH değerleri 5,5'in altındadır.",2,
  "İçeceklerden ikisini doğru bulan ya da üçünü gerekçesiz yazan cevap 1 puan."),
 ("Okul kantini için diş sağlığı açısından en uygun iki içeceği seçiniz ve gerekçenizi yazınız.","Su ve süt; pH değerleri (7 ve 6,7) mine aşınma sınırının (5,5) üstündedir.",2,
  "Seçimi doğru yapıp gerekçe yazmayan cevap 1 puan."),
 ("Asitli bir içecek içildikten sonra dişleri korumak için yapılabilecek bir şey öneriniz ve pH kavramıyla açıklayınız.","Ağzı suyla çalkalamak: su asidi seyreltir ve ağızdaki pH'yi 7'ye yaklaştırır. (Ya da bir süre sonra hafif bazik diş macunuyla fırçalamak: asidin etkisini azaltır.)",3,
  "Uygun bir öneri yazıp pH'nin nasıl değiştiğini açıklamayan cevap 2 puan; yalnız \"diş fırçalamak\" diyen cevap 1 puan.")],"P57")
# O8
CIZ["P76"]=tablo(["Ölçülen su","pH"],[["K deterjanlı su","7,2"],["L deterjanlı su","10,5"],["Havluların 1. durulama suyu","9,5"],["Havluların 2. durulama suyu","8,6"],["Havluların 3. durulama suyu","7,8"]],gen=(4.8,2.3))
o("karar_tasarim","orta",
"Çamaşırhane işleten Yeliz Hanım, yünlü giysilerin pH değeri 8'den büyük sularda zarar gördüğünü, pamuklu havluların ise bu sulara dayandığını biliyor. Havluları L deterjanıyla yıkayıp üç kez saf suyla duruluyor ve ölçümlerini tabloya yazıyor.",
[("Yeliz Hanım'ın yünlü kazaklar için seçmesi gereken deterjanı tablodaki değerle gerekçelendirerek yazınız.","K deterjanı; suyunun pH değeri 7,2'dir ve 8'den küçüktür. L deterjanlı suyun pH değeri 10,5'tir, yüne zarar verir.",2,
  "K'yi seçip pH değerini 8 sınırıyla karşılaştırmayan cevap 1 puan."),
 ("Durulama suyunun pH değerindeki değişimi nedeniyle açıklayınız.","pH değeri 9,5'ten 8,6'ya, sonra 7,8'e inmiştir. Her durulamada havluda kalan bazik deterjan azalır ve suyla seyrelir; bu yüzden suyun bazlığı azalır.",3,
  "Değerlerin küçüldüğünü yazıp bunu deterjanın azalmasına bağlamayan cevap 1 puan; deterjanın azaldığını yazıp bazlığın azaldığını belirtmeyen cevap 2 puan."),
 ("Yeni çalışan, \"Birkaç kez daha saf suyla durularsak su asidik olur.\" diyor. Bu düşüncenin doğru olup olmadığını gerekçesiyle değerlendiriniz.","Doğru değildir. Saf su nötrdür; durulama bazı seyreltir, pH değeri 7'ye yaklaşır ama saf su ortama asit katmadığı için 7'nin altına inmez.",2,
  "\"Doğru değildir\" deyip pH değerinin 7'ye yaklaşacağını yazan ama saf suyun asit katmadığını belirtmeyen cevap 1 puan.")],"P76")
# O9
CIZ["P59"]=tablo(["Öğrenci","Ölçülen sıvı","pH","Öğrencinin yorumu"],[["Seda","sirke","3","bazik"],["Tarık","kireç suyu","12","bazik"],["Ümran","tuzlu su","7","asidik"],["Volkan","portakal suyu","3,5","asidik"]],gen=(5.4,2.0))
o("hata_bulma","orta",
"Bir laboratuvar dersinde dört öğrenci ölçtükleri sıvıların pH değerlerini ve yorumlarını tabloya yazıyor.",
[("Hangi öğrencilerin yorumları yanlıştır? Doğrusunu yazınız.","Seda: sirke pH 3, asidiktir. Ümran: tuzlu su pH 7, nötrdür.",2,
  "Yanlış yorumlardan yalnız birini bulup düzelten cevap 1 puan."),
 ("Seda'nın yaptığı hatanın kaynağı olabilecek kavram yanılgısını yazınız.","pH değeri 7'den küçük olan maddeleri bazik sanmak (ya da pH arttıkça asitliğin arttığını düşünmek).",2,
  "Yanılgıyı belirsiz (\"yanlış bilmiş\") ifade eden cevap 1 puan."),
 ("Sirke ve portakal suyunu asitlik bakımından karşılaştırınız.","Sirke (pH 3) portakal suyundan (pH 3,5) daha asidiktir; çünkü pH değeri daha küçüktür.",2,
  "Karşılaştırmayı doğru yapıp gerekçe yazmayan cevap 1 puan.")],"P59")
# O10
GEM["P60"]=("""Single panel: a stomach cut-away drawn like a textbook diagram (simple, no blood, no gore), located inside an outline of an upper human torso wearing a shirt. The stomach shows a pool of liquid at the bottom. Next to the torso, a glass of water and a white chewable tablet on a small plate. A tiny inset circle shows the oesophagus with small upward bubbles. No text, no numbers, no arrows.""",["Mide özsuyu: pH 1,5 - 3,5","Mide ilacı: pH 9"])
o("neden_sonuc","orta",
"Bir sağlık broşüründe midenin yapısı ve mide ilacıyla ilgili bilgiler verilmiştir.",
[("Mide özsuyunun asitlik-bazlık durumunu pH değeriyle açıklayınız.","Mide özsuyunun pH değeri 1,5-3,5 arasındadır; 7'den çok küçük olduğu için kuvvetli asidiktir.",2,
  "\"Asidik\" deyip pH değerini kullanmayan cevap 1 puan."),
 ("Mide ilacı içildikten sonra mide özsuyunun pH değerindeki değişimi nedeniyle açıklayınız.","Büyür (asitlik azalır); ilaç bazik olduğu için asidin bir kısmının etkisini giderir.",3,
  "Değişimi doğru yazıp nedeni açıklamayan cevap 2 puan; yalnız \"değişir\" diyen cevap 1 puan."),
 ("Bir hasta, \"İlacın pH değeri 9 olduğuna göre mide özsuyum da pH 9 olur.\" diyor. Bu düşüncenin doğru olup olmadığını gerekçesiyle değerlendiriniz.","Doğru değildir. Midede çok miktarda asit vardır ve ilaç yalnız bir kısmının etkisini giderir; karışım nötre yaklaşsa da genellikle asidik kalır. Ayrıca mide sürekli yeni asit üretir.",2,
  "Asidin fazla olduğunu ya da midenin yeni asit ürettiğini tek başına yazan cevap 1 puan.")],"P60")
# O11
CIZ["P61"]=cubuklar(["Göl A","Göl B","Göl C","Göl D"],[7.2,5.0,6.6,4.4],"Göl suyunun pH'si",renk="#80deea",ylim=(0,8.5),gen=(4.8,2.8),yatay=6.5,yatay_et="balıklar için alt sınır (pH 6,5)")
o("veri_yorumlama","orta",
"Çevre mühendisleri, bir bölgedeki dört gölün suyunun pH değerini ölçüyor. Bu göllerdeki balık türleri pH 6,5'in altındaki sularda sağlıklı yaşayamıyor.",
[("Hangi göllerde balıklar risk altındadır? Grafikten değerleri yazarak gösteriniz.","Göl B (pH 5,0) ve Göl D (pH 4,4); değerleri 6,5'in altındadır.",2,
  "Göllerden yalnız birini değeriyle veren ya da ikisini değersiz yazan cevap 1 puan."),
 ("Göl A ile Göl D'yi asitlik bakımından karşılaştırınız.","Göl D (pH 4,4) Göl A'dan (pH 7,2) çok daha asidiktir; Göl A ise hafif baziktir.",2,
  "Karşılaştırmayı doğru yapıp Göl A'nın hafif bazik olduğunu belirtmeyen cevap 1 puan."),
 ("Göllerdeki pH değişimini bir yıl boyunca izlemek için bir ölçüm planı yazınız.","Her gölden her ay aynı gün, aynı saat ve aynı derinlikten su örneği almak; aynı pH metreyle (her ölçümden önce ucu saf suyla yıkayarak) ölçmek; sonuçları tabloya ve zaman-pH grafiğine işlemek.",3,
  "Düzenli ölçüm ve kayıt planı yazıp aynı tutulacak koşulları belirtmeyen cevap 2 puan; yalnız \"her ay ölçerim\" diyen cevap 1 puan.")],"P61")
# O12
o("hipotez_sinama","zor",
"Gizem, \"Bir bazik çözeltiye ne kadar çok su eklenirse eklensin çözelti asidik olmaz.\" hipotezini sınamak istiyor. Elinde pH değeri 11 olan sabunlu su, saf su, pH metre ve dereceli silindir var.",
[("Hipotezi sınamak için yapacağınız deneyi adımlarıyla yazınız.","Eşit hacimde (ör. 10 mL) sabunlu su beş behere konur; sırayla 0, 50, 100, 200, 400 mL saf su eklenir; her beherin pH değeri aynı pH metreyle ölçülür ve kaydedilir.",3,
  "Su miktarını değiştirip pH ölçen ama sabunlu su miktarını sabit tutmayan ya da ölçüm aralığını belirtmeyen cevap 2 puan; yalnız \"su ekleyip ölçerim\" diyen cevap 1 puan."),
 ("Hipotezi destekleyecek ölçüm sonuçlarının nasıl olması gerektiğini yazınız.","Su arttıkça pH değeri 11'den 7'ye doğru azalmalı ama hiçbir ölçümde 7'nin altına inmemelidir.",2,
  "pH'nin azalacağını yazıp 7'nin altına inmeyeceğini belirtmeyen cevap 1 puan."),
 ("Ölçümlerden birinde pH 6,8 çıkmasının olası bir nedenini açıklayınız.","Saf su havadaki karbon dioksiti çözüp hafif asidikleşmiş olabilir ya da pH metrenin ucu iyi yıkanmamış, önceki asidik bir ölçümün kalıntısı karışmış olabilir; ölçüm hatası da olabilir.",2,
  "Geçerli bir neden yazıp açıklamayan cevap 1 puan.")])
# O13
CIZ["P63"]=renk_tablo(["pH","0-2","3-5","6-8","9-11","12-14"],[["Renk","renk:kırmızı","renk:turuncu","renk:yeşil","renk:mavi","renk:mor"]],ilk_gen=.9,gen_h=.95,fs=8.5)
o("deney_yorumlama","kolay",
"Bir pH kâğıdı kutusunun üzerindeki renk skalası gösterilmiştir. Alper, bu kâğıtla sirke, şekerli su ve çamaşır suyunu deniyor.",
[("Her sıvıda kâğıdın hangi renge dönmesi beklenir? Gerekçesiyle yazınız.","Sirke: turuncu (pH yaklaşık 3, asidik). Şekerli su: yeşil (pH yaklaşık 7, nötr). Çamaşır suyu: mor (pH yaklaşık 12-13, kuvvetli bazik).",3,
  "İki sıvının rengini doğru yazan cevap 2 puan; bir sıvının rengini doğru yazan cevap 1 puan."),
 ("pH kâğıdının turnusol kâğıdından üstün olan yönünü yazınız.","pH kâğıdı yalnız asidik-bazik ayrımını değil, asitlik ya da bazlığın derecesini (yaklaşık pH değerini) de gösterir.",2,
  "\"Daha çok renk var\" deyip derece bilgisinden söz etmeyen cevap 1 puan."),
 ("Alper'in, pH değerleri 3,5 ve 4,5 olan iki sıvının asitliğini bu kâğıtla karşılaştırıp karşılaştıramayacağını gerekçesiyle değerlendiriniz.","Karşılaştıramaz; iki değer de 3-5 aralığındadır ve kâğıt ikisinde de turuncu olur. Aradaki farkı görmek için pH metre gerekir.",2,
  "\"Karşılaştıramaz\" deyip iki değerin aynı renk aralığında olduğunu belirtmeyen cevap 1 puan.")],"P63")
# O14
GEM["P64"]=("""Single panel: a dairy workshop. A worker in a white cap stands next to a large steel yogurt vat; she dips the probe of a digital pH meter (blank display) into the vat. On a wall-mounted plain board next to her, an empty chart area (no lines, no text). A clock on the wall without numbers. No text, no numbers, no letters.""",["Başlangıç: pH 6,7 · 3 saat sonra: pH 5,2 · 5 saat sonra: pH 4,6"])
o("neden_sonuc","zor",
"Bir mandırada yoğurt mayalanırken karışımın pH değeri belirli aralıklarla ölçülüyor. Yoğurt pH 4,6'ya ulaşınca soğuk odaya alınıyor.",
[("Mayalanma sırasında pH değerinin değişimini ve nedenini açıklayınız.","pH değeri 6,7'den 4,6'ya düşer; yoğurt mayasındaki bakteriler süt şekerinden laktik asit ürettiği için karışım giderek asidikleşir.",3,
  "pH'nin düştüğünü ve asidikleştiğini yazıp laktik aside değinmeyen cevap 2 puan; yalnız \"pH düşer\" diyen cevap 1 puan."),
 ("Yoğurdun soğuk odaya alınmasının pH değerine etkisini tahmin ediniz.","Soğukta bakterilerin çalışması yavaşlar; laktik asit üretimi azalır ve pH değeri çok daha yavaş düşer, yoğurt fazla ekşimez.",2,
  "Bakterilerin yavaşlamasından söz etmeden \"pH sabit kalır\" diyen cevap 1 puan."),
 ("Ölçümleri bir grafikte göstermek için eksenleri yazınız ve grafiğin biçimini tarif ediniz.","Yatay eksen: süre (saat); dikey eksen: pH. Zamanla azalan bir çizgi.",2,
  "Eksenleri doğru verip biçimi yanlış (artan) tarif eden cevap 1 puan.")],"P64")
# O15
CIZ["P65"]=kartlar([("Ayşe","\"pH 0 olan çözelti\nasit içermez.\""),("Burak","\"pH değeri 7'den\nbüyükse çözelti\nbaziktir.\""),("Cansın","\"Seyreltilen asidin\npH değeri\nküçülür.\"")],sutun=3,gen=(6,1.8),h=1.25,renk="#f3e5f5",kenar="#7b1fa2")
o("gorus_degerlendirme","orta",
"Fen kulübünde üç öğrenci pH ile ilgili görüşlerini kartlara yazıyor.",
[("Hangi öğrencinin görüşü doğrudur? Bir örnekle destekleyiniz.","Burak; örneğin sabunlu suyun pH değeri 10'dur ve baziktir.",2,
  "Burak'ı bulup örnek vermeyen cevap 1 puan."),
 ("Ayşe'nin ve Cansın'ın görüşlerini düzeltiniz.","Ayşe: pH 0 olan çözelti çok kuvvetli asidiktir. Cansın: seyreltilen asidin pH değeri büyür (7'ye yaklaşır).",3,
  "İki görüşten birini doğru düzelten cevap 1 puan; ikisini düzeltip birinde gerekçe eksik olan cevap 2 puan."),
 ("Cansın'ın görüşünü sınamak için kısa bir deney öneriniz.","Bir miktar sirkenin pH değeri ölçülür, sonra eşit hacimde su eklenip yeniden ölçülür; pH değerinin büyüdüğü görülür.",2,
  "Deneyi önerip beklenen sonucu yazmayan cevap 1 puan.")],"P65")

_harf_duzelt()
