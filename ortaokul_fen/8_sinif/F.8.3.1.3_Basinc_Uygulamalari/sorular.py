KOD="F.8.3.1.3"; AD="Katı, sıvı ve gazların basınç özelliklerinin günlük yaşam ve teknolojideki uygulamalarına örnekler verir."
from ciz import *
# ---- ortak çizim yardımcıları (kartlar, zaman çizelgesi, dallanmış ağaç, akış, grafikler)
import textwrap as _tw, re as _re, matplotlib.ticker as _mt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon
def _s(t,n): return "\n".join("\n".join(_tw.wrap(p,n,break_long_words=False)) for p in t.split("\n"))
def vir(c):
    fn,gen=c
    def f(ax):
        fn(ax)
        if ax.axison: ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        for t in ax.texts:
            if _re.fullmatch(r"-?\d+\.\d+",t.get_text()): t.set_text(t.get_text().replace(".",","))
    return (f,gen)
def kartlar(liste,sutun=2,gen=None,n=30,renk=("#e3f2fd","#1565c0"),fs=9,baslik=""):
    """liste: (başlık, metin); kutular ızgara."""
    sat=(len(liste)+sutun-1)//sutun
    sar=[_s(m,n) for _,m in liste]; hmax=max(s.count("\n")+1 for s in sar)
    H=.55+hmax*.36
    def f(ax):
        for i,((b,_),m) in enumerate(zip(liste,sar)):
            r,c=divmod(i,sutun); x=c*(n*.13+.4); y=-r*(H+.35)
            w=n*.13
            ax.add_patch(FancyBboxPatch((x,y-H),w,H,boxstyle="round,pad=0.02,rounding_size=0.12",fc="white",ec=renk[1],lw=1.4))
            ax.add_patch(Rectangle((x,y-.42),w,.42,fc=renk[0],ec=renk[1],lw=1.2))
            ax.text(x+w/2,y-.21,b,ha="center",va="center",fontsize=fs+.5,weight="bold",color="#222")
            ax.text(x+.12,y-.55,m,ha="left",va="top",fontsize=fs,color="#222",linespacing=1.35)
        W=sutun*(n*.13+.4)-.4
        if baslik: ax.text(W/2,.35,baslik,ha="center",va="center",fontsize=fs+1,weight="bold")
        ax.set_xlim(-.1,W+.1); ax.set_ylim(-sat*(H+.35)+.2,.7 if baslik else .1); ax.set_aspect("equal"); ax.axis("off")
    W=sutun*(n*.13+.4); Hh=sat*(H+.35)+(.6 if baslik else 0)
    s=min(6/W,1.0) if gen is None else None
    return (f,gen or (min(6,W*.62),max(1.4,Hh*.62)))
def zaman(olaylar,gen=(6,2.0),n=11,fs=8.5,renk="#6a1b9a"):
    """olaylar: (üst yazı, alt yazı); yatay çizelge."""
    def f(ax):
        k=len(olaylar); ax.annotate("",(k-.35,0),(-.65,0),arrowprops=dict(arrowstyle="-|>",lw=2,color="#555"))
        for i,(u,a) in enumerate(olaylar):
            ax.plot(i,0,"o",ms=9,mfc=renk,mec="white",zorder=3)
            ax.text(i,.22,u,ha="center",va="bottom",fontsize=fs+.5,weight="bold")
            ax.text(i,-.25,_s(a,n),ha="center",va="top",fontsize=fs,bbox=dict(boxstyle="round,pad=.3",fc="#f3e5f5",ec=renk,lw=.8))
        ax.set_xlim(-.7,k-.3); ax.set_ylim(-1.75,.65); ax.axis("off")
    return (f,gen)
def agac(I,II,III,gen=(6,3.2),fs=8.5,n=22):
    """Tanılayıcı dallanmış ağaç: I -> (D) II, (Y) III -> çıkışlar 1-4."""
    def f(ax):
        def kutu(x,y,t,c="#fff8e1",e="#f9a825"):
            ax.text(x,y,_s(t,n),ha="center",va="center",fontsize=fs,bbox=dict(boxstyle="round,pad=.35",fc=c,ec=e,lw=1.2))
        kutu(0,0,I); kutu(3.6,1.25,II); kutu(3.6,-1.25,III)
        for yy,et in ((1.25,"D"),(-1.25,"Y")):
            ax.annotate("",(2.25,yy),(1.4,0),arrowprops=dict(arrowstyle="-|>",lw=1.3,color="#555"))
            ax.text(1.65,yy*.45,et,fontsize=fs+1,weight="bold",color="#c62828" if et=="Y" else "#2e7d32")
        no=1
        for yy in (1.25,-1.25):
            for d,et in ((.55,"D"),(-.55,"Y")):
                ax.annotate("",(5.95,yy+d),(4.95,yy),arrowprops=dict(arrowstyle="-|>",lw=1.3,color="#555"))
                ax.text(5.3,yy+d*.8,et,fontsize=fs,weight="bold",color="#c62828" if et=="Y" else "#2e7d32")
                ax.text(6.05,yy+d,f"{no}. çıkış",va="center",fontsize=fs+.5,weight="bold"); no+=1
        ax.set_xlim(-1.6,7.5); ax.set_ylim(-2.1,2.1); ax.axis("off")
    return (f,gen)
def akis2(adim,gen=None,n=14,fs=8.5,renk="#e8f5e9",ec="#2e7d32",dikey=False):
    k=len(adim)
    def f(ax):
        for i,a in enumerate(adim):
            x,y=(0,-i*1.25) if dikey else (i*2.3,0)
            ax.text(x,y,_s(a,n),ha="center",va="center",fontsize=fs,bbox=dict(boxstyle="round,pad=.4",fc=renk if a!="?" else "#fff9c4",ec=ec,lw=1.2))
            if i<k-1:
                if dikey: ax.annotate("",(0,y-.8),(0,y-.45),arrowprops=dict(arrowstyle="-|>",lw=1.5))
                else: ax.annotate("",(x+1.5,0),(x+.82,0),arrowprops=dict(arrowstyle="-|>",lw=1.5))
        if dikey: ax.set_xlim(-1.4,1.4); ax.set_ylim(-(k-1)*1.25-.6,.6)
        else: ax.set_xlim(-1.1,(k-1)*2.3+1.1); ax.set_ylim(-.9,.9)
        ax.axis("off")
    return (f,gen or ((2.8,1.1*k) if dikey else (min(6,1.45*k),1.6)))
def cizgiG(x,ys,etik,xl,yl,ylim=None,stil=("-o","-s","-^","-d"),gen=(5.2,3),baslik="",xt=None,deger=(),deger_alt=False):
    def f(ax):
        for j,(y,e,s_) in enumerate(zip(ys,etik,stil)):
            ax.plot(x,y,s_,label=e,lw=1.8,ms=5)
            if j in deger:
                for a,b in zip(x,y): ax.annotate(f"{b:g}".replace(".",","),(a,b),textcoords="offset points",xytext=(0,-14 if deger_alt else 6),ha="center",fontsize=8.5)
        ax.set_xticks(xt if xt is not None else x); ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.35)
        if ylim: ax.set_ylim(*ylim)
        if len(ys)>1 or etik[0]: ax.legend(fontsize=8.5)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
    return vir((f,gen))
def cubukG(ad,de,yl,renk="#4a90d9",ylim=None,gen=(5,3),baslik="",xl="",deger=True,yatay=False):
    def f(ax):
        if yatay:
            ax.barh(ad,de,color=renk,ec="k"); ax.set_xlabel(yl,fontsize=9.5); ax.invert_yaxis()
            if deger:
                for i,v in enumerate(de): ax.text(v+max(de)*.02,i,f"{v:g}".replace(".",","),va="center",fontsize=9)
            if ylim: ax.set_xlim(*ylim)
        else:
            ax.bar(ad,de,color=renk,ec="k"); ax.set_ylabel(yl,fontsize=9.5)
            if deger:
                for i,v in enumerate(de): ax.text(i,v+max(de)*.02,f"{v:g}".replace(".",","),ha="center",fontsize=9)
            if ylim: ax.set_ylim(*ylim)
            if xl: ax.set_xlabel(xl,fontsize=9.5)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
    return vir((f,gen)) if not yatay else (f,gen)
def cift_cubukG(kat,seriler,etik,yl,renk=("#64b5f6","#ffb74d","#81c784"),ylim=None,gen=(5.4,3),baslik="",xl=""):
    import numpy as _np
    def f(ax):
        x=_np.arange(len(kat)); k=len(seriler); w=.8/k
        for j,(s_,e) in enumerate(zip(seriler,etik)):
            ax.bar(x-.4+w/2+j*w,s_,w,color=renk[j],ec="k",label=e)
            for i,v in enumerate(s_): ax.text(i-.4+w/2+j*w,v+max(map(max,seriler))*.02,f"{v:g}".replace(".",","),ha="center",fontsize=8)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9); ax.set_ylabel(yl,fontsize=9.5); ax.legend(fontsize=8.5,ncol=k,loc="upper center",frameon=False)
        if xl: ax.set_xlabel(xl,fontsize=9.5)
        ax.set_ylim(*(ylim or (0,max(map(max,seriler))*1.3)))
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False)
    return vir((f,gen))
def tabloG(baslik,satir,gen=(5.6,2.2),fs=9.5,n=None,genis=None):
    """Tablo; n verilirse hücre yazıları n karakterde satır kaydırılır, satır yükseklikleri satır sayısına göre ayarlanır."""
    B=[_s(str(b),n or 18) for b in baslik]; R=[[_s(str(c),n) if n else str(c) for c in r] for r in satir]
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=R,colLabels=B,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs)
        if genis:
            for (i,j),c in t.get_celld().items(): c.set_width(genis[j])
        else: t.auto_set_column_width(list(range(len(B))))
        sat=[max(x.count("\n")+1 for x in B)]+[max(x.count("\n")+1 for x in r) for r in R]
        top=sum(sat)+.6*len(sat)
        for (i,j),c in t.get_celld().items():
            c.set_height(.96*(sat[i]+.6)/top)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
# ---- basınç uygulamaları çizim yardımcıları (hidrolik düzenek, şırınga)
def hidrolik(P,H=4.2,gen=None,fs=9,sivi="#f6c86b",baslik="",kanal=.7,grup_et=None):
    """P: [dict(w=genişlik, y=piston yüksekliği, et, ust=yük yazısı, ok=kuvvet yazısı (aşağı ok), alt=alt yazı)]
       Birbirinden bağımsız sistemler için P listelerin listesi verilir (grup_et: her sistemin alt yazısı)."""
    G=P if isinstance(P[0],list) else [P]
    def f(ax):
        x=0; tum=[]
        for gi,Q in enumerate(G):
            xs=[]
            for p in Q: xs.append((x,p["w"])); x+=p["w"]+1.1
            x0g=xs[0][0]; L=xs[-1][0]+xs[-1][1]
            ax.add_patch(Rectangle((x0g,-kanal),L-x0g,kanal,fc=sivi,ec="none"))
            ax.plot([x0g,L],[-kanal,-kanal],c="#333",lw=2)
            for i,((x0,w),p) in enumerate(zip(xs,Q)):
                y=p["y"]
                ax.add_patch(Rectangle((x0,0),w,y,fc=sivi,ec="none"))
                ax.plot([x0,x0],[H,0 if i else -kanal],c="#333",lw=2); ax.plot([x0+w,x0+w],[H,0 if i<len(Q)-1 else -kanal],c="#333",lw=2)
                if i<len(Q)-1: ax.plot([x0+w,xs[i+1][0]],[0,0],c="#333",lw=2)
                ax.add_patch(Rectangle((x0+.03,y),w-.06,.22,fc="#607d8b",ec="#263238",lw=1,zorder=3))
                top=y+.22
                if p.get("ust"):
                    bw=min(w*.95,max(min(w*.8,1.6),.32*len(p["ust"]))); ax.add_patch(Rectangle((x0+w/2-bw/2,top),bw,.6,fc="#8d6e63",ec="#3e2723",zorder=3))
                    ax.text(x0+w/2,top+.3,p["ust"],ha="center",va="center",fontsize=fs,color="white",weight="bold",zorder=4); top+=.6
                if p.get("ok"):
                    ax.annotate("",(x0+w/2,top+.02),(x0+w/2,top+1.0),arrowprops=dict(arrowstyle="-|>",lw=2,color="#c62828"))
                    ax.text(x0+w/2,top+1.05,p["ok"],ha="center",va="bottom",fontsize=fs+1,color="#c62828",weight="bold")
                ax.text(x0+w/2,-kanal-.25,p.get("et",""),ha="center",va="top",fontsize=fs+2,weight="bold")
                if p.get("alt"): ax.text(x0+w/2,-kanal-.8,p["alt"],ha="center",va="top",fontsize=fs)
                tum.append(p)
            if grup_et:
                ga=any(p.get("alt") for p in Q)
                ax.text((x0g+L)/2,-kanal-(1.5 if ga else .3),grup_et[gi],ha="center",va="top",fontsize=fs+1.5,weight="bold")
            x=L+1.8
        L=x-1.8
        if baslik: ax.text(L/2,H+.5,baslik,ha="center",fontsize=fs)
        alt=-kanal-(1.4 if any(p.get("alt") for p in tum) else .9)-(.8 if grup_et and any(p.get("alt") for p in tum) else 0)
        ax.set_xlim(-.3,L+.3); ax.set_ylim(alt,H+1.7 if any(p.get("ok") or p.get("ust") for p in tum) else H+.3); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,1.3*sum(p["w"] for Q in G for p in Q)+1.4*sum(len(Q) for Q in G)),3))
def siringalar(P,gen=None,fs=9):
    """P: [dict(d=çap, x0=piston konumu (0-1), icerik='su|hava', et, ok=True)] yan yana yatay şırıngalar, uçları kapalı."""
    def f(ax):
        y=0
        for p in P:
            L=4; d=p.get("d",.8); c="#9ecae1" if p.get("icerik","su")=="su" else "#f5f5f5"
            px=p.get("x0",.0)*L
            ax.add_patch(Rectangle((px,y-d/2),L-px,d,fc=c,ec="none"))
            if p.get("icerik")=="hava":
                import numpy as _n; r=_n.random.RandomState(3)
                for _ in range(int(14*(L-px)/L)+3): ax.plot(px+.1+r.rand()*(L-px-.2),y-d/2+.1+r.rand()*(d-.2),".",c="#999",ms=3)
            ax.plot([0,L,L+.3,L+.3,L,L,0],[y+d/2,y+d/2,y+.1,y-.1,y-d/2,y-d/2,y-d/2],c="#333",lw=1.6)
            ax.plot([L+.3,L+.45],[0+y,0+y],c="#333",lw=4)
            ax.add_patch(Rectangle((px-.15,y-d/2+.03),.15,d-.06,fc="#455a64",ec="none"))
            ax.plot([px-.15,-1.2+px],[y,y],c="#455a64",lw=3); ax.plot([-1.2+px,-1.2+px],[y-d/2,y+d/2],c="#455a64",lw=4)
            if p.get("ok"): ax.annotate("",(-1.25+px,y),(-2.2+px,y),arrowprops=dict(arrowstyle="-|>",lw=2,color="#c62828"))
            ax.text(-2.6,y,p.get("et",""),ha="right",va="center",fontsize=fs+2,weight="bold")
            if p.get("alt"): ax.text(L+.7,y,p["alt"],ha="left",va="center",fontsize=fs)
            y-=1.6
        ax.set_xlim(-3.2,7.6); ax.set_ylim(y+.8,1); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (5.4,1.1*len(P)+.4))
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
CIZ["P01"]=hidrolik([dict(w=.7,y=2.4,et="K",ok="F",alt="dar piston"),dict(w=3,y=2.4,et="L",ust="Yük",alt="geniş piston")],gen=(4.2,3))
q("karsilastirma","görselli","kolay",
"Bir oto servisindeki hidrolik kaldıracın basit şeması çizimde verilmiştir. Usta, K pistonuna F kuvveti uygulayarak L pistonunun üzerindeki yükü dengede tutuyor. Kapalı kapta sıvı vardır.\n\n**K ve L pistonlarının altındaki sıvı basınçları ile sıvının pistonlara uyguladığı kuvvetler için ne söylenebilir?**",
["Basınçlar eşittir; L pistonuna etki eden kuvvet daha büyüktür.",
 "Basınçlar eşittir; iki pistona etki eden kuvvetler de eşittir.",
 "L'deki basınç daha büyüktür; L'ye etki eden kuvvet de daha büyüktür.",
 "K'deki basınç daha büyüktür; K'ye etki eden kuvvet de daha büyüktür."],
[None,"Basınç eşittir ama kuvvet, basıncın etki ettiği yüzeye bağlıdır; geniş L pistonuna daha büyük kuvvet etki eder.",
 "Kapalı kaptaki sıvı, K'ye uygulanan basıncı L'ye aynen iletir; aynı seviyedeki pistonlarda basınç farklı olmaz.",
 "Dar pistonda basınç daha büyük değildir; sıvı basıncı her yere eşit iletir."],
"Pascal prensibine göre kapalı kaptaki sıvıya uygulanan basınç, sıvının her noktasına aynen iletilir; çizimde pistonlar aynı seviyede olduğu için altlarındaki basınçlar eşittir. Aynı basınç geniş L pistonunun büyük yüzeyine etki ettiğinden L'ye etki eden kuvvet daha büyüktür; küçük bir F ile ağır yük dengede tutulur. B seçeneği basıncın iletilmesini kuvvetin aynen iletilmesi sanan yaygın yanılgıdır.","P01")
# 2
GEM["P02"]=("""One scene in a barber shop, side view with a simple cut-away of the chair base. A heavy adult customer sits in a classic barber chair. The barber presses a small foot pedal at the base of the chair with one foot, using little effort. The cut-away base shows a simple hydraulic system: a thin narrow cylinder with a small piston connected to the pedal, joined by a short pipe filled with yellow oil to a much wider vertical cylinder with a wide piston that supports the seat column; the chair is rising. No text, no numbers, no arrows.""",[])
q("neden_sonuc","görselli","kolay",
"Berber Hasan Usta, koltuğun altındaki pedala ayağıyla birkaç kez hafifçe basarak iri yapılı bir müşteriyi kolayca yükseltiyor. Koltuğun alt kısmının kesiti çizimde gösterilmiştir.\n\n**Hasan Usta'nın küçük bir kuvvetle ağır müşteriyi yükseltebilmesinin nedeni hangisidir?**",
["Dar pistona uygulanan basıncın yağ ile geniş pistona aynen iletilmesi ve geniş yüzeyde büyük kuvvet oluşması",
 "Yağın, koltuğa iletilen basınçla birlikte müşterinin ağırlığını da azaltarak koltuğu hafifletmesi",
 "Pedala uygulanan kuvvetin yağ tarafından geniş pistona hiç değişmeden, aynı büyüklükte iletilmesi",
 "Koltuğun altındaki silindirde bulunan havanın sıkışıp genişleyerek müşteriyi yukarı itmesi"],
[None,"Yağ müşterinin ağırlığını değiştirmez; yalnızca basıncı iletir.",
 "Sıvı kuvveti değil basıncı aynen iletir; kuvvet aynen iletilseydi büyük yük kaldırılamazdı.",
 "Çizimde koltuğun içinde hava değil yağ vardır; sistem sıvı basıncının iletilmesine dayanır."],
"Kesitte pedal dar bir pistona, dar piston da yağla dolu boru aracılığıyla koltuğu taşıyan geniş pistona bağlıdır. Pedala basılınca dar pistonun yağa uyguladığı basınç, Pascal prensibine göre geniş pistona aynen iletilir. Aynı basınç geniş yüzeye etki ettiği için büyük bir kuvvet oluşur ve müşteri kolayca yükselir. C seçeneği basınç yerine kuvvetin iletildiğini sanan öğrencinin seçimidir.","P02")
# 3
GEM["P03"]=("""One panel: materials laid out neatly on a white laboratory bench, seen from slightly above. Left: two plastic medical syringes without needles, one narrow (small diameter) and one wide (large diameter), both empty with plungers pushed in. Middle: a 30-centimetre transparent flexible plastic tube whose ends fit the syringe tips, a beaker of water tinted light blue, and a beaker of yellow cooking oil. Right: a small stack of identical metal weights (slotted masses) and a small kitchen scale. Nothing else. No people, no text, no numbers, no readable markings.""",[])
q("deney_tasarimi","görselli","orta",
"Nehir, çizimdeki malzemelerle \"Kapalı bir kaptaki sıvıya uygulanan basınç sıvı tarafından iletilir.\" bilgisini gösteren bir model yapacak.\n\n**Nehir'in yapması gereken en uygun düzenek hangisidir?**",
["İki şırıngayı içi suyla dolu hortumla birleştirip dar şırınganın pistonunu itince geniş şırınganın pistonunun yükseldiğini gözlemek",
 "İki şırıngayı içi boş hortumla birleştirip dar şırınganın pistonunu itince geniş şırıngadaki pistonun hareketini gözlemek",
 "Şırıngaları birbirine bağlamadan birine su, diğerine yağ doldurup pistonları ayrı ayrı itmek",
 "Geniş şırıngayı yağla doldurup ucunu açık bırakarak pistonunu itmek ve yağın aktığı uzaklığı ölçmek"],
[None,"Hortumun ve şırıngaların içi havayla dolu olursa hava sıkışır; basıncın sıvı tarafından iletildiği gösterilemez.",
 "Şırıngalar birbirine bağlanmadığı için basıncın bir yerden başka bir yere iletilmesi gözlenemez.",
 "Ucu açık şırınga kapalı bir kap değildir; Pascal prensibi kapalı kaptaki sıvı için geçerlidir."],
"Basıncın sıvı tarafından iletildiğini göstermek için sıvı kapalı bir sistemde bulunmalı ve bir uçtaki pistonun hareketi diğer uca ulaşmalıdır. Şırıngalar suyla dolu hortumla birleştirilince dar pistona uygulanan basınç su aracılığıyla geniş pistona iletilir ve geniş piston yükselir. B seçeneği en güçlü çeldiricidir; düzenek aynıdır ama içi hava dolu olduğu için hava sıkışır ve iletim zayıf olur.","P03")
# 4
CIZ["P04"]=tabloG(["Deneme","Geniş pistonun alanı (cm²)","Kaldırılan yük (N)","Dar pistona uygulanan kuvvet (N)"],
 [["1","100","500","50"],["2","200","500","25"],["3","400","500","12,5"]],gen=(5.8,1.9))
q("deney_yorumlama","tablolu","orta",
"Bir meslek lisesinin atölyesinde öğrenciler, dar pistonu aynı kalan hidrolik bir düzenekte geniş pistonu değiştirerek aynı yükü kaldırmak için gereken kuvveti ölçüyor.\n\n**Çizelgedeki ölçümlerden hangi sonuç çıkarılır?**",
["Geniş pistonun alanı arttıkça aynı yükü kaldırmak için dar pistona uygulanması gereken kuvvet azalır.",
 "Geniş pistonun alanı arttıkça aynı yükü kaldırmak için daha büyük kuvvet gerekir.",
 "Geniş pistonun alanı kaldırılan yükü değiştirdiği için deneme sonuçları karşılaştırılamaz.",
 "Dar pistona uygulanan kuvvet, geniş pistonun alanından etkilenmez."],
[None,"Çizelgede alan 100 cm²'den 400 cm²'ye çıkarken kuvvet 50 N'dan 12,5 N'a inmiştir; kuvvet artmamıştır.",
 "Çizelgede üç denemede de kaldırılan yük 500 N'dur; yük sabit tutulmuştur.",
 "Kuvvet her denemede farklıdır (50, 25, 12,5 N); geniş pistonun alanından etkilenmektedir."],
"Çizelgede kaldırılan yük her denemede 500 N'dur. Geniş pistonun alanı 100, 200 ve 400 cm² olduğunda dar pistona uygulanan kuvvet 50, 25 ve 12,5 N'dur; alan arttıkça gereken kuvvet azalmıştır. Bunun nedeni, aynı basıncın daha geniş yüzeyde daha büyük kuvvet oluşturmasıdır. B seçeneği çizelgedeki değişimi ters okuyan öğrencinin seçimidir.","P04")
# 5
CIZ["P05"]=siringalar([dict(icerik="su",x0=.05,et="1",ok=True,alt="su dolu, ucu kapalı"),dict(icerik="hava",x0=.45,et="2",ok=True,alt="hava dolu, ucu kapalı")],gen=(5.8,2.4))
q("hipotez_sinama","görselli","zor",
"Kaan, \"Hidrolik sistemlerde sıvı kullanılmasının nedeni sıvıların sıkıştırılamamasıdır.\" hipotezini sınamak için iki şırınganın ucunu kapatıyor; birini suyla, diğerini havayla dolduruyor ve pistonlara aynı kuvvetle bastırıyor. Sonuç çizimdeki gibidir.\n\n**Bu gözlem Kaan'ın hipotezini nasıl etkiler?**",
["Destekler; hava dolu şırınganın pistonu ilerlemiş, su dolu olanınki ilerlememiştir.",
 "Çürütür; iki şırınganın pistonu da aynı miktarda ilerlemiştir.",
 "Destekler; su dolu şırınganın pistonu ilerlemiş, hava dolu olanınki ilerlememiştir.",
 "Hipotez hakkında bilgi vermez; çünkü şırıngaların uçları kapalıdır."],
[None,"Çizimde 1. şırınganın pistonu başlangıca yakın kalmış, 2. şırınganınki ortaya kadar ilerlemiştir; ilerlemeler eşit değildir.",
 "Çizim ters okunmuştur; ilerlemeyen su dolu şırınganın pistonudur, hava dolu olanınki ilerlemiştir.",
 "Uçların kapalı olması, sıkıştırılabilirliği sınamak için gereklidir; içerik dışarı kaçmadan yalnız sıkışma gözlenir."],
"Çizimde su dolu şırınganın pistonu itildiği hâlde hemen hemen yerinde kalmış, hava dolu şırınganın pistonu ise yarı yola kadar ilerlemiştir. Bu, havanın sıkıştırılabildiğini, suyun ise neredeyse sıkıştırılamadığını gösterir. Sıvı sıkışmadığı için bir uca uygulanan basıncı diğer uca kayıpsız iletir; bu yüzden hidrolik sistemlerde sıvı kullanılır ve gözlem hipotezi destekler. D seçeneği, uçların kapatılmasının deneyin gereği olduğunu gözden kaçırır.","P05",kurgu="KG18",islev="Öğrenci pistonların ilerleme miktarı bilgisini yalnız görselden alır.")
# 6
q("varsayim","bağlam","zor",
"Otomobillerin hidrolik fren sisteminde fren pedalına basınca oluşan basınç, borulardaki fren sıvısı aracılığıyla tekerleklerdeki pistonlara iletilir. Servis ustası Necati Bey, bir aracın fren borusundan içeri hava kaçtığını fark ediyor.\n\n**Fren borusundaki sıvının bir kısmının yerini hava alsaydı sürücü frene bastığında ne olurdu?**",
["Hava sıkışacağı için basınç tekerleklere yeterince iletilmez, frenler zayıf tutar.",
 "Hava sıvıdan hafif olduğu için frenler daha güçlü tutar.",
 "Hava basıncı daha iyi ilettiği için frenler daha hızlı tutar.",
 "Hava fren sıvısının yerini aldığı için hiçbir değişiklik olmaz."],
[None,"Havanın hafif olması basıncın iletimini iyileştirmez; havanın sıkışması iletimi zayıflatır.",
 "Gazlar sıkıştırılabildiği için pedalın hareketinin bir kısmı havayı sıkıştırmaya gider; iletim kötüleşir.",
 "Sistemde sıkışabilen bir gaz bulunması, pedal hareketinin bir kısmının boşa gitmesine yol açar; değişiklik olur."],
"Sıvılar neredeyse sıkıştırılamadığı için pedala uygulanan basıncı tekerleklere hemen ve kayıpsız iletir. Borulara hava girerse pedala basıldığında önce bu hava sıkışır; pedal daha derine iner ama tekerleklerdeki pistonlara yeterli basınç ulaşmaz ve frenler zayıf tutar. Bu yüzden ustalar fren sisteminin havasını alır. B seçeneği havanın hafifliğini önemli bir özellik sanan yanılgıdır.")
# 7
CIZ["P07"]=tabloG(["Örnek","Burak'ın yazdığı basınç türü"],
 [["Bıçağın keskin ağzı","katı basıncı"],["Pipetle meyve suyu içme","gaz (açık hava) basıncı"],["Hidrolik kriko","sıvı basıncı"],["Kar ayakkabısı","sıvı basıncı"],["Vantuzlu askı","gaz (açık hava) basıncı"]],gen=(5,2.5))
q("hata_bulma","tablolu","kolay",
"Burak, ödevi için günlük yaşamdaki basınç uygulamalarını, temel aldıkları basınç türüne göre bir çizelgede sınıflandırıyor. Öğretmeni çizelgede bir hata olduğunu söylüyor.\n\n**Burak'ın çizelgesindeki hatalı satır ve düzeltmesi hangisidir?**",
["Kar ayakkabısı; katı basıncı olmalıdır.",
 "Hidrolik kriko; gaz basıncı olmalıdır.",
 "Pipetle meyve suyu içme; sıvı basıncı olmalıdır.",
 "Bıçağın keskin ağzı; sıvı basıncı olmalıdır."],
[None,"Hidrolik krikoda basıncı ileten yağdır; sıvı basıncı doğru bir sınıflandırmadır.",
 "Pipette meyve suyunu yukarı iten açık hava basıncıdır; gaz basıncı doğrudur.",
 "Bıçağın ince ağzı, kesilen nesneye değen yüzeyi küçültüp katı basıncını artırır; satır doğrudur."],
"Kar ayakkabısı, kişinin ağırlığını daha büyük bir yüzeye dağıtarak kara uygulanan basıncı azaltır; bu bir katı basıncı uygulamasıdır. Burak bu satıra sıvı basıncı yazmıştır. Bıçak ağzı (katı), pipet ve vantuz (açık hava basıncı) ile hidrolik kriko (sıvı) doğru sınıflandırılmıştır.","P07")
# 8
GEM["P08"]=("""Two close-up panels side by side, side view, an adult's hand sewing a thick denim fabric with a steel sewing needle. Panel 1: the needle's blunt eye end presses directly into the bare fingertip of the middle finger; the fingertip shows a deep, painful-looking dent. Panel 2: the same finger wears a metal thimble with a wide, dimpled flat top; the blunt end of the needle rests in one of the dimples and the finger is comfortable; the sharp tip of the needle on the other side is passing easily through the fabric. No text, no numbers.""",["1","2"])
q("gorus_degerlendirme","görselli","orta",
"Terzi Saadet Hanım, kalın bir kumaşı dikerken parmağını korumak için yüksük kullanıyor. Çırakları yüksüksüz ve yüksüklü dikiş yapan eli gösteren çizim üzerine konuşuyor:\nMert: \"Yüksük, iğnenin küt ucunun parmağa uyguladığı kuvveti daha geniş bir yüzeye dağıttığı için parmağa uygulanan basıncı azaltır.\"\nŞule: \"İğnenin sivri ucu kumaşa küçük bir yüzeyle değdiği için kumaşa büyük basınç uygular.\"\nOnur: \"Yüksük, iğneye uygulanan kuvveti azalttığı için iğne kumaşa daha kolay girer.\"\n\n**Hangi çırakların açıklaması doğrudur?**",
["Mert ve Şule","Yalnız Mert","Şule ve Onur","Mert, Şule ve Onur"],
[None,"Şule'nin açıklaması da doğrudur; iğnenin sivri ucu küçük yüzey nedeniyle kumaşa büyük basınç uygular.",
 "Onur'un açıklaması yanlıştır; yüksük kuvveti azaltmaz, parmaktaki basıncı azaltır.",
 "Onur'un açıklaması yanlış olduğu için üçü birden doğru olamaz."],
"1. çizimde iğnenin küt ucu parmakta derin bir iz bırakmıştır; 2. çizimde yüksüğün geniş başı aynı kuvveti büyük bir yüzeye dağıtır ve parmağa uygulanan basınç azalır, Mert haklıdır. İğnenin sivri ucu kumaşa çok küçük bir yüzeyle değdiği için aynı kuvvet kumaşa büyük basınç uygular, Şule de haklıdır. Onur ise basınçtaki azalmayı kuvvetin azalması sanmıştır.","P08")
# 9
CIZ["P09"]=siringalar([dict(icerik="su",x0=.15,et="Dar",ok=True,d=.5,alt="küçük şırınga"),dict(icerik="su",x0=.15,et="Geniş",d=1.1,alt="büyük şırınga")],gen=(5.8,2.4))
q("model_benzetme","görselli","orta",
"Teknoloji tasarım dersinde Ceren, hidrolik bir krikonun modelini yapmak için su dolu dar ve geniş iki şırıngayı hortumla birbirine bağlıyor. Modelin şırınga bölümü çizimde gösterilmiştir; hortum çizilmemiştir.\n\n**Ceren'in modelinde dar şırınganın pistonuna parmakla bastırmak, gerçek krikoda neye karşılık gelir?**",
["Krikonun koluna basarak dar pistonu itmeye","Arabanın geniş pistonun üzerine konmasına","Krikonun içindeki yağın ısınmasına","Geniş pistonun arabayı yukarı itmesine"],
[None,"Arabanın yerleştirildiği yer geniş pistondur; modelde bu, büyük şırınganın pistonuna karşılık gelir.",
 "Modelde ısınmayı temsil eden bir işlem yoktur; parmakla bastırmak dışarıdan uygulanan kuvveti temsil eder.",
 "Geniş pistonun yükselmesi, dar pistona bastırmanın sonucudur; büyük şırınganın pistonunun hareketiyle temsil edilir."],
"Hidrolik krikoda kişi kola basarak dar pistonu iter; dar pistonun yağa uyguladığı basınç geniş pistona iletilir ve geniş piston arabayı kaldırır. Ceren'in modelinde dar şırınganın pistonuna bastırmak, krikonun koluna basarak dar pistonu itmeyi temsil eder. Geniş şırınganın pistonunun yükselmesi ise arabanın kaldırılmasını temsil eder; D seçeneği nedeni ile sonucu karıştırır.","P09")
# 10
CIZ["P10"]=kartlar([("K","Sürücü fren pedalına basar."),("L","Basınç fren sıvısıyla borular boyunca tekerleklere iletilir."),
 ("M","Pedala bağlı dar pistonun fren sıvısına uyguladığı basınç artar."),("N","Tekerleklerdeki pistonlar fren balatalarını diske bastırır.")],n=27,renk=("#fce4ec","#c2185b"))
q("surec_siralama","görselli","kolay",
"Sürücü kursunda eğitmen, hidrolik fren sisteminin çalışmasını anlatmak için olayları kartlara yazıyor ama kartları karışık sırayla tahtaya asıyor.\n\n**Kartlardaki olayların doğru sıralaması hangisidir?**",
["K, M, L, N","K, L, M, N","M, K, L, N","K, M, N, L"],
[None,"Basıncın iletilebilmesi için önce dar pistonun sıvıya basınç uygulaması gerekir; M, L'den önce gelir.",
 "Olay sürücünün pedala basmasıyla başlar; M, K'den önce olamaz.",
 "Balataların diske bastırılması, basıncın tekerleklere ulaşmasından sonra olur; N, L'den sonra gelir."],
"Önce sürücü pedala basar (K). Pedala bağlı dar piston fren sıvısına basınç uygular (M). Bu basınç sıvı tarafından borular boyunca tekerleklere aynen iletilir (L). Tekerleklerdeki pistonlar balataları diske bastırır ve araç yavaşlar (N). N'yi L'den önceye koyan öğrenci, basıncın tekerleklere ulaşmadan balataların çalışabileceğini sanmıştır.","P10",sira=True,dogru="K, M, L, N")
# 11
CIZ["P11"]=cizgiG([0,500,1000,1500,2000],[[0,25,50,75,100]],[""],"Kaldırılan yük (N)","Kola uygulanan kuvvet (N)",ylim=(0,115),deger=(0,))
q("grafik_yorumlama","grafikli","orta",
"Bir kriko üreticisi, yeni ürettiği hidrolik krikonun farklı yükleri kaldırmak için kola uygulanması gereken kuvveti ölçüp grafiğe aktarıyor.\n\n**Grafiğe göre bu krikoyla 1200 N'luk bir yükü kaldırmak için kola yaklaşık kaç N'luk kuvvet uygulanmalıdır?**",
["60 N","50 N","75 N","1200 N"],
[None,"50 N, 1000 N'luk yüke karşılık gelir; 1200 N için biraz daha büyük kuvvet gerekir.",
 "75 N, 1500 N'luk yüke karşılık gelir; 1200 N için gerekenden fazladır.",
 "Kriko kuvveti büyütür; yük kadar kuvvet uygulamak gerekmez, grafikte en büyük kuvvet 100 N'dur."],
"Grafikte yük her 500 N arttığında kola uygulanan kuvvet 25 N artmaktadır; 1000 N için 50 N, 1500 N için 75 N gerekir. 1200 N bu iki yükün arasındadır ve 1000 N'dan 200 N fazladır; bu da 10 N'luk ek kuvvete karşılık gelir, yani yaklaşık 60 N gerekir. 1200 N cevabı, krikonun kuvveti büyüttüğünü gözden kaçıran öğrencinin seçimidir.","P11")
# 12
CIZ["P12"]=hidrolik([[dict(w=.6,y=2.2),dict(w=2.0,y=2.2,ust="Araba")],[dict(w=.6,y=2.2),dict(w=4.0,y=2.2,ust="Araba")],[dict(w=.6,y=2.2),dict(w=3.0,y=2.2,ust="Araba")]],grup_et=["1. kaldıraç","2. kaldıraç","3. kaldıraç"],gen=(6,2.6))
q("karar_tercih","görselli","kolay",
"Bir tamirhane, aynı ağırlıktaki arabaları kaldırmak için üç hidrolik kaldıraçtan birini satın alacak. Kaldıraçların dar pistonları özdeştir; geniş pistonlarının genişlikleri farklıdır. Mühendisin hazırladığı şemada her kaldıraç bir dar ve bir geniş pistondan oluşur.\n\n**Arabayı en küçük kuvvetle kaldırmak için hangi kaldıraç seçilmelidir?**",
["2. kaldıraç; geniş pistonu en büyüktür.","1. kaldıraç; geniş pistonu en küçüktür.","3. kaldıraç; geniş pistonu orta büyüklüktedir.","Üçü de aynı kuvveti gerektirir; dar pistonlar özdeştir."],
[None,"Geniş piston küçüldükçe aynı yükü kaldırmak için dar pistona uygulanması gereken kuvvet artar.",
 "3. kaldıracın geniş pistonu 2. kaldıracınkinden küçüktür; daha büyük kuvvet gerektirir.",
 "Dar pistonlar özdeş olsa da geniş pistonlar farklıdır; gereken kuvvet geniş pistonun büyüklüğüne bağlıdır."],
"Dar pistona uygulanan basınç geniş pistona aynen iletilir; geniş pistonun yüzeyi büyüdükçe aynı basınç daha büyük kuvvet oluşturur. Şemada en geniş piston 2. kaldıracındır; bu yüzden arabayı kaldırmak için dar pistona en küçük kuvvet bu kaldıraçta uygulanır. D seçeneği yalnız dar pistonlara bakıp geniş pistonların farkını gözden kaçırır.","P12")
# 13
GEM["P13"]=("""Four panels in a 2x2 grid, simple technical scenes, side view. Panel 1: a red dump truck tipping its loaded rear tipper body upward, with a shiny telescopic hydraulic cylinder visible under the body pushing it up. Panel 2: a yellow excavator digging, its arm moved by shiny hydraulic cylinders. Panel 3: a car lifted on a hydraulic floor jack by a mechanic pumping its handle. Panel 4: a builder checking that two marks on opposite walls are at the same height using a long transparent water-filled hose (water level tool). No text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","orta",
"Bir mühendislik sergisinde \"Pascal prensibi iş başında\" başlıklı bir pano hazırlanıyor. Panoya konacak dört çizimden birinin bu başlığa uymadığı fark ediliyor.\n\n**Çizimlerden hangisi Pascal prensibinin bir uygulaması <u>değildir</u>?**",
["4","1","2","3"],
[None,"Damperli kamyonun kasası, hidrolik silindirdeki yağa iletilen basınçla kaldırılır.",
 "Kepçenin kolları, hidrolik silindirlerdeki sıvıya iletilen basınçla hareket eder.",
 "Hidrolik kriko, dar pistona uygulanan basıncın geniş pistona iletilmesiyle arabayı kaldırır."],
"Damperli kamyon, iş makinesi ve hidrolik kriko, kapalı bir sistemdeki sıvıya uygulanan basıncın aynen iletilmesiyle çalışır; bunlar Pascal prensibinin uygulamalarıdır. 4. çizimdeki su terazisi hortumu ise açık uçlu bir bileşik kaptır; iki uçtaki su yüzeylerinin aynı seviyede durmasına dayanır, kapalı kaptaki basıncın iletilmesiyle çalışmaz.","P13")
# 14
CIZ["P14"]=hidrolik([dict(w=.6,y=2.6,et="K",ok="F"),dict(w=1.4,y=2.6,et="L"),dict(w=2.6,y=2.6,et="M")],gen=(4.6,3))
q("oncullu_cikarim","öncüllü","zor",
"Bir hidrolik sistemin şemasında, birbirine bağlı K, L ve M pistonları aynı seviyededir. K pistonuna F kuvveti uygulanıyor ve L ile M pistonları üstlerindeki yüklerle dengede tutuluyor (yükler çizilmemiştir).\n\nI. Üç pistonun altındaki sıvı basınçları eşittir.\nII. Sıvının pistonlara uyguladığı kuvvetlerden en büyüğü M'ye etki eder.\nIII. Sıvının pistonlara uyguladığı kuvvetler eşittir.\n\n**Yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; aynı basınç en geniş yüzeye sahip M'de en büyük kuvveti oluşturur.",None,"III yanlıştır; basınçlar eşit olsa da yüzeyler farklı olduğu için kuvvetler farklıdır.","I de doğrudur; aynı seviyedeki noktalarda sıvı basıncı eşittir."],
"Pascal prensibine göre K'ye uygulanan basınç sıvının her noktasına aynen iletilir; pistonlar aynı seviyede olduğundan altlarındaki basınçlar eşittir, I doğrudur. Kuvvet, basınç ile yüzeyin büyüklüğüne bağlıdır; şemada en geniş piston M'dir, en büyük kuvvet M'ye etki eder, II doğrudur. Yüzeyler farklı olduğu için kuvvetler eşit olamaz; III yanlıştır.","P14",sira=True,dogru="I ve II")
# 15
q("dy_dizisi","bağlam","zor",
"Diş hekimi koltuğunun altındaki hidrolik sistemde, pedala bağlı dar piston ile koltuğu taşıyan geniş piston aynı seviyededir. Teknisyen Halil, koltuğun çalışmasını yeni gelen yardımcısına üç ifadeyle anlatıyor. İfadeler doğru (D) ya da yanlış (Y) olarak değerlendirilecektir:\nI. Pedala basılınca iki pistonun altındaki basınç artışları birbirine eşittir.\nII. Dar piston 10 cm itildiğinde koltuk da 10 cm yükselir.\nIII. Daha ağır bir hasta oturduğunda koltuğu yükseltmek için pedala daha büyük kuvvet uygulanmalıdır.\n\n**Halil'in ifadeleri sırasıyla nasıl değerlendirilmelidir?**",
["D, Y, D","D, D, D","D, Y, Y","Y, D, D"],
[None,"II yanlıştır; itilen sıvı geniş pistonun altına yayıldığından koltuk 10 cm'den az yükselir.",
 "III doğrudur; ağır yük için geniş pistonda daha büyük basınç, pedalda da daha büyük kuvvet gerekir.",
 "I doğrudur; kapalı kaptaki sıvı, uygulanan basıncı her noktaya aynen iletir. II ise yanlıştır."],
"Kapalı kaptaki sıvı basıncı her noktaya aynen iletir; basınç artışları eşittir, I doğrudur. Dar pistondan itilen sıvı geniş pistonun altına daha ince bir tabaka hâlinde yayılır; koltuk 10 cm'den az yükselir, II yanlıştır. Yük artınca onu kaldıracak basınç da artar, III doğrudur. D, D, D seçeneğini işaretleyen öğrenci, basınç gibi yolun da aynen iletildiğini sanmıştır.",kurgu="KG2")

# 16
CIZ["P16"]=agac("Kar ayakkabısı, ağırlığı geniş yüzeye yayarak kara uygulanan basıncı azaltır.",
 "     ?     ",
 "Bıçak bilendiğinde ağzı incelir ve aynı kuvvetle daha büyük basınç uygular.")
T.append(dict(tip="dallanmis_agac",kalip="görselli",z="zor",g="P16",kurgu="KG9",
 k="Dağcılık malzemeleri satan bir mağaza, vitrinindeki ağaç oyununda bir ifadeyi değiştirecek. Kuponlar bastırıldığı için hatasız oynayan müşterinin yine 1. çıkışa ulaşması gerekiyor.\n\n**Mağazanın boş kutuya yazması gereken ifade hangisidir?**",
 s=["Traktörün geniş lastikleri, toprağa yaptığı basıncı azaltır.",
 "Buz pateninin ince ağzı, buza yaptığı basıncı azaltır.",
 "İnce topuklu ayakkabı, zemine yaptığı basıncı azaltır.",
 "Kramponun sivri dişleri, buza yaptığı basıncı azaltır."],
 cel=[None,
 "İnce ağız, ağırlığı küçük yüzeyde toplar ve basıncı artırır; yanlış ifade müşteriyi 2. çıkışa götürür.",
 "İnce topuk değen yüzeyi küçülttüğü için basınç artar; ifade yanlış olduğundan Y oku izlenir.",
 "Sivri dişler basıncı artırarak buza saplanır; ifade yanlıştır ve yol 1. çıkışa gitmez."],
 coz="1. çıkışa D, D yoluyla ulaşılır. Kar ayakkabısıyla ilgili ilk ifade doğrudur; boş kutudaki ifade de doğru olmalıdır. Geniş lastik, traktörün ağırlığını geniş yüzeye yayar ve basıncı azaltır. Paten ağzı, ince topuk ve krampon dişi ise değen yüzeyi küçülterek basıncı artırır.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))
# 17
q("deney_tasarimi","uzun şıklı","zor",
"Teknoloji kulübü, hidrolik kaldıraçta geniş pistonun yüzey alanı büyüdükçe kaldırılabilen yükün nasıl değiştiğini araştıracak. Kulübün elinde genişlikleri farklı şırıngalar, bağlantı hortumları, su ve özdeş kitaplar var. Kitaplar geniş şırınganın pistonuna konacak.\n\n**Kulübün araştırması için en uygun plan hangisidir?**",
["Dar şırıngayı değiştirmeden sırayla farklı genişlikte şırıngalara bağlayıp dar pistona her seferinde eşit kuvvet uygulamak",
 "Dar şırıngayı değiştirmeden sırayla farklı genişlikte şırıngalara bağlayıp dar pistona her seferinde daha büyük kuvvet uygulamak",
 "Geniş şırıngayı değiştirmeden sırayla farklı genişlikte dar şırıngalara bağlayıp dar pistona her seferinde eşit kuvvet uygulamak",
 "Her denemede hem dar hem geniş şırıngayı değiştirip dar pistona her seferinde eşit kuvvet uygulamak"],
[None,"Kuvvet de değiştiği için kaldırılan yükteki farkın geniş pistonun yüzeyinden kaynaklandığı söylenemez.",
 "Geniş pistonun yüzeyi hep aynı kalır; araştırılan değişken değiştirilmemiş olur.",
 "İki pistonun yüzeyi birlikte değişir; hangi yüzeyin yükü etkilediği ayırt edilemez."],
"Araştırılan değişken geniş pistonun yüzey alanıdır; denemeler arasında yalnız o değiştirilmelidir. Dar şırınga ve dar pistona uygulanan kuvvet aynı tutulursa sıvıya uygulanan basınç her denemede eşit olur ve kaldırılan kitap sayısındaki fark geniş pistona bağlanabilir. C seçeneği eşit kuvveti korur ama yanlış pistonu değiştirir.",kurgu="KG11")

# 18
GEM["P18"]=("""One scene in a school laboratory, side view: a 'Pascal sphere' demonstration. A hollow round glass ball is attached to the end of a wide glass cylinder with a piston and handle; the ball has about ten small holes spread evenly all around its surface (top, bottom, sides, front). The apparatus is held horizontally over a large basin. A teacher's hand pushes the piston handle. Thin streams of water spray out from EVERY hole of the ball, all streams equally long and strong, in all directions (up, down, sideways). No text, no numbers.""",[])
q("deney_yorumlama","görselli","kolay",
"Fizik laboratuvarında öğretmen, ucunda delikli bir cam küre bulunan ve suyla doldurulmuş pistonlu bir düzeneği kullanıyor. Pistonu ittiğinde kürenin deliklerinden fışkıran sular çizimdeki gibidir.\n\n**Bu gözlemden hangi sonuç çıkarılır?**",
["Kapalı kaptaki suya uygulanan basınç her yöne eşit büyüklükte iletilir.",
 "Su yalnızca pistonun itildiği yönde basınç iletir.",
 "Su, kürenin alt tarafına daha büyük basınç iletir.",
 "Pistona uygulanan basınç suyun içinde kaybolur."],
[None,"Çizimde su yalnız ileri değil yukarı, aşağı ve yanlara da fışkırmaktadır.",
 "Bütün deliklerden çıkan sular eşit uzunluktadır; alt taraftaki basınç daha büyük değildir.",
 "Basınç kaybolsaydı delikler su fışkırtmazdı; bütün deliklerden güçlü su çıkmaktadır."],
"Piston itildiğinde kürenin üstündeki, altındaki ve yanlarındaki bütün deliklerden eşit uzunlukta su fışkırmaktadır. Bu, pistonun suya uyguladığı basıncın su tarafından her yöne ve her noktaya eşit büyüklükte iletildiğini gösterir; bu Pascal prensibidir. B seçeneği basıncın yalnız itme yönünde iletildiğini sanan yanılgıdır.","P18")
# 19
GEM["P19"]=("""One scene on a highway, side view: a long heavy truck (tractor unit with a long loaded trailer) with very many wheels: three axles on the tractor and three axles under the trailer, each axle with twin tyres, so the many tyres touching the road are clearly visible. Next to it on the same road, for comparison, a small family car with four tyres. The road surface is smooth asphalt. No text, no numbers, no logos.""",[])
q("neden_sonuc","görselli","kolay",
"Karayolları mühendisi Selçuk Bey, öğrencilere çok ağır yük taşıyan bir tırın neden çizimdeki gibi çok sayıda tekerleğe sahip olduğunu soruyor.\n\n**Ağır yük taşıyan tırların çok sayıda tekerlekle yapılmasının nedeni hangisidir?**",
["Ağırlığı daha büyük bir yüzeye dağıtarak yola uygulanan basıncı azaltmak",
 "Tırın ağırlığını azaltarak daha hızlı gitmesini sağlamak",
 "Tekerleklerin yola değen yüzeyini küçülterek basıncı artırmak",
 "Yola uygulanan kuvveti artırarak yolun daha sağlam olmasını sağlamak"],
[None,"Tekerlek eklemek tırın ağırlığını azaltmaz, biraz artırır; amaç ağırlığı yaymaktır.",
 "Tekerlek sayısı arttıkça yola değen toplam yüzey büyür, küçülmez.",
 "Yola uygulanan kuvvet tırın ağırlığıdır; tekerlek sayısı bunu artırmaz ve amaç yolu korumaktır."],
"Tırın ağırlığı yola tekerleklerin yola değen yüzeyleri üzerinden etki eder. Çizimde tırda çok sayıda çift tekerlek vardır; bu, yola değen toplam yüzeyi büyütür ve aynı ağırlığın oluşturduğu basıncı küçültür. Böylece asfalt daha az zarar görür. B seçeneği basıncın azalmasını ağırlığın azalması sanan yanılgıdır.","P19")
# 20
CIZ["P20"]=tabloG(["Satır","Makinenin ağırlığı (kN)","Palet genişliği (cm)","Çamura batma (cm)"],
 [["1","200","40","30"],["2","200","80","15"],["3","300","80","22"],["4","300","40","45"]],gen=(5.8,2.3))
q("hipotez_sinama","tablolu","zor",
"Bir iş makinesi üreticisi \"Palet genişliği arttıkça makinenin çamura batması azalır.\" hipotezini sınamak için farklı makinelerle yapılan ölçümleri çizelgede topluyor.\n\n**Hipotezi sınamak için karşılaştırılabilecek satır çiftlerinin tamamı hangi seçenekte verilmiştir?**",
["1-2 ve 3-4","1-3 ve 2-4","Yalnız 1-2","1-4 ve 2-3"],
[None,"1-3 ve 2-4 çiftlerinde makinelerin ağırlıkları farklıdır; ayrıca 2-4'te palet genişliği de farklıdır.",
 "3-4 çiftinde de ağırlık aynı (300 kN), palet genişliği farklıdır; bu çift de uygundur.",
 "1-4 ve 2-3 çiftlerinde ağırlık değişmiştir; genişliğin etkisi tek başına görülemez."],
"Palet genişliğinin etkisini görmek için ağırlığı aynı, palet genişliği farklı satırlar karşılaştırılmalıdır. 1 ve 2. satırlarda ağırlık 200 kN'dur, genişlik 40'tan 80 cm'ye çıkınca batma 30'dan 15 cm'ye inmiştir. 3 ve 4. satırlarda ağırlık 300 kN'dur; 40 cm'lik palet 45 cm, 80 cm'lik palet 22 cm batmıştır. Yalnız 1-2'yi seçen öğrenci 3-4 çiftini gözden kaçırmıştır.","P20")
# 21
CIZ["P21"]=hidrolik([dict(w=.7,y=2.4,et="K",ust="",ok="F",alt="dar piston"),dict(w=3,y=2.4,et="L",ust="Araba",alt="geniş piston")],gen=(4.2,3))
q("varsayim","görselli","zor",
"Bir lastikçi dükkânında usta, çizimdeki hidrolik krikonun dar K pistonuna F kuvveti uygulayarak geniş L pistonunun üzerindeki arabayı kaldırıyor. Çırağı, krikonun ters bağlandığı bir durumu soruyor.\n\n**Araba dar K pistonunun üzerine konup kuvvet geniş L pistonuna uygulansaydı arabayı kaldırmak için gereken kuvvet nasıl olurdu?**",
["Çizimdeki F'den çok daha büyük olurdu.","Çizimdeki F'ye eşit olurdu.","Çizimdeki F'den daha küçük olurdu.","Araba hiçbir kuvvetle kaldırılamazdı."],
[None,"Pistonların yerleri değişince kuvvet büyütme ortadan kalkar; gereken kuvvet aynı kalmaz.",
 "Kuvvet dar pistondan geniş pistona iletildiğinde büyür; ters yönde iletildiğinde küçülür, daha küçük kuvvet yetmez.",
 "Yeterince büyük bir kuvvetle araba yine kaldırılabilir; sistem ters de çalışır ama kuvvet kazancı olmaz."],
"Hidrolik sistemde dar pistona uygulanan basınç geniş pistona aynen iletilir ve geniş yüzeyde büyük kuvvet oluşur; bu yüzden küçük F ile araba kaldırılabilir. Araba dar pistona konup kuvvet geniş pistona uygulanırsa, arabayı dengeleyecek basıncı oluşturmak için geniş yüzeye çok daha büyük bir kuvvet uygulanması gerekir. C seçeneği, hidrolik sistemin her durumda kuvveti büyüttüğünü sanan öğrencinin seçimidir.","P21")
# 22
q("gorus_degerlendirme","bağlam","orta",
"Fen dersinde \"Pascal prensibi nasıl bir bilgidir?\" sorusu tartışılıyor.\nÖzge: \"Pascal prensibi, sıvıların davranışını özetleyen ve deneylerle defalarca doğrulanmış genel bir bilgidir; bu yüzden ilke olarak adlandırılır.\"\nVolkan: \"Pascal prensibi, Pascal'ın kişisel düşüncesidir; deneyle sınanamaz.\"\nSena: \"Bilimsel ilkeler bile yeni kanıtlar ortaya çıkarsa gözden geçirilebilir.\"\n\n**Hangi öğrencilerin görüşü bilimsel bilginin doğasıyla uyumludur?**",
["Özge ve Sena","Yalnız Özge","Volkan ve Sena","Özge ve Volkan"],
[None,"Sena'nın görüşü de doğrudur; bilimsel bilgi yeni kanıtlarla değişebilir.",
 "Volkan'ın görüşü yanlıştır; Pascal prensibi şırınga ve hidrolik düzeneklerle kolayca sınanabilir.",
 "Volkan, ilkeyi kişisel görüşle karıştırmıştır; ilkeler deneylerle sınanmış genel bilgilerdir."],
"Pascal prensibi, kapalı kaptaki sıvıların basıncı nasıl ilettiğini özetleyen ve sayısız deneyle doğrulanmış genel bir bilgidir; bu tür bilgilere ilke ya da prensip denir, Özge haklıdır. Bilimsel bilgiler, ilkeler de dâhil, yeni kanıtlarla gözden geçirilebilir; Sena da haklıdır. Volkan ise ilkeyi sınanamayan kişisel bir düşünce sanmıştır; oysa Pascal küresi ya da şırıngalarla bu ilke kolayca sınanabilir.")
# 23
CIZ["P23"]=cizgiG([0,50,100,150,200],[[0,1000,2000,3000,4000],[0,500,1000,1500,2000]],["P presi","R presi"],"Dar pistona uygulanan kuvvet (N)","Geniş pistonda oluşan kuvvet (N)",ylim=(0,4400))
q("grafik_yorumlama","grafikli","zor",
"Bir fabrikada kullanılan P ve R hidrolik preslerinde, dar pistona uygulanan kuvvetle geniş pistonda oluşan kuvvet arasındaki ilişki ölçülüp grafiğe aktarılıyor. Fabrika, 2000 N'luk kuvvet gerektiren bir işi en az kuvvetle yapmak istiyor.\n\n**Grafiğe göre fabrikanın tercih etmesi gereken pres ve dar pistona uygulanacak kuvvet hangi seçenekte doğru verilmiştir?**",
["P presi; 100 N","R presi; 100 N","P presi; 200 N","R presi; 200 N"],
[None,"R presinde 100 N ile geniş pistonda yalnızca 1000 N oluşur; 2000 N için 200 N gerekir.",
 "P presinde 2000 N için 100 N yeterlidir; 200 N, 4000 N oluşturur.",
 "R presi 2000 N'u 200 N ile sağlar; P presi aynı işi 100 N ile yaptığı için daha uygundur."],
"Grafikte P presinde 100 N'luk kuvvet geniş pistonda 2000 N oluşturur; R presinde 2000 N için 200 N gerekir. Aynı işi daha küçük kuvvetle yapan P presidir; bu, P'nin geniş pistonunun dar pistonuna göre daha büyük olduğunu gösterir. R presi ve 200 N seçeneği grafiği doğru okusa da daha az kuvvet isteyen presi seçmediği için yanlıştır.","P23")
# 24
GEM["P24"]=("""Two panels side by side on a frozen lake covered with thin ice, side view with the ice drawn as a thin layer over dark water. Panel 1: an adult man walking upright on the thin ice in ordinary boots; around his feet the ice shows clear cracks spreading out. Panel 2: the same adult man lying flat on his stomach on top of a long wooden ladder laid flat on the same thin ice, arms stretched forward toward a hole in the ice; there are no cracks under the ladder. Same man, same winter clothes. No text, no numbers.""",["1","2"])
q("karsilastirma","görselli","kolay",
"Kış aylarında bir göl kenarında görev yapan cankurtaran, ince buz üzerinde nasıl hareket edilmesi gerektiğini çizimdeki iki durumla anlatıyor.\n\n**Cankurtaranın buza uyguladığı basınç ve kuvvet iki durumda nasıl karşılaştırılır?**",
["Kuvvetler eşittir; 2. durumda basınç daha küçüktür.",
 "Kuvvetler eşittir; 1. durumda basınç daha küçüktür.",
 "2. durumda hem kuvvet hem basınç daha küçüktür.",
 "Basınçlar eşittir; 2. durumda kuvvet daha küçüktür."],
[None,"1. durumda ağırlık yalnız iki ayak tabanına biner; yüzey küçük olduğu için basınç büyüktür ve buz çatlamıştır.",
 "Buza uygulanan kuvvet adamın (ve merdivenin) ağırlığıdır; yere uzanmak ağırlığı azaltmaz.",
 "Ağırlık neredeyse aynı kaldığı için kuvvetler eşittir; değişen yüzey ve dolayısıyla basınçtır."],
"Cankurtaranın buza uyguladığı kuvvet, ağırlığıdır; ayakta dursa da yatsa da bu kuvvet değişmez (merdivenin ağırlığı ihmal edilmiştir). 1. durumda ağırlık iki ayak tabanına binmiş, buz çatlamıştır. 2. durumda ağırlık uzun merdivenin büyük yüzeyine dağılmış, basınç küçülmüş ve buz çatlamamıştır. C seçeneği basınçtaki azalmayı kuvvetin azalması sanan yanılgıdır.","P24")
# 25
GEM["P25"]=("""Four separate small panels in one row, side view, each showing a mechanic, a red hatchback car and a hydraulic floor jack in a garage. The panels are deliberately shown in a MIXED order. Panel 1: the mechanic pumps the jack handle up and down; the jack's lifting arm is under the car's jacking point and the left side of the car is already lifted a little, the wheel just off the ground. Panel 2: the mechanic rolls the jack under the car toward the jacking point; the car is on the ground. Panel 3: the car's left side is fully raised and the mechanic is removing the wheel. Panel 4: the jack is under the jacking point, its lifting pad just touching the car; the mechanic grabs the handle; the car is still on the ground. No text, no numbers.""",["K","L","M","N"])
q("surec_siralama","görselli","orta",
"Oto tamircisi Fatih Usta, çırağına lastik değiştirme işlemini anlatmak için aşamaların fotoğraflarını çekiyor. Fotoğraflar karışık sırayla dizilmiştir.\n\n**Fotoğraflardaki aşamaların doğru sıralaması hangisidir?**",
["L, N, K, M","N, L, K, M","L, K, N, M","L, N, M, K"],
[None,"Kriko önce arabanın altına sürülmeli, sonra kaldırma noktasına yerleştirilmelidir; L, N'den önce gelir.",
 "Krikonun kolu pompalanmadan önce kaldırma ucu arabaya değmelidir; N, K'den önce gelir.",
 "Tekerlek ancak araba kaldırıldıktan sonra sökülebilir; M, K'den sonra gelir."],
"Önce kriko arabanın altına doğru sürülür (L). Kaldırma ucu arabanın kaldırma noktasına değecek biçimde yerleştirilir (N). Ardından krikonun kolu pompalanarak araba kaldırılır (K); her pompalamada dar pistonun yağa uyguladığı basınç geniş pistona iletilir. Araba yeterince kalkınca tekerlek sökülür (M). M'yi K'den önce koyan sıralama, araba kalkmadan tekerleğin sökülebileceğini varsayar.","P25",sira=True,dogru="L, N, K, M")
# 26
q("olumsuz_kok","uzun şıklı","zor",
"Atık kâğıtları balya hâline getiren bir tesiste hidrolik pres kullanılıyor. Dar pistona uygulanan kuvvet, sıvı aracılığıyla geniş pistona iletiliyor ve geniş piston kâğıtları sıkıştırıyor. Mühendis, geniş pistonun kâğıtlara uyguladığı kuvveti artırmak için öneriler topluyor.\n\n**Mühendise gelen önerilerden hangisi bu kuvveti <u>artırmaz</u>?**",
["Pistonlar arasındaki hortumu daha uzun bir hortumla değiştirmek",
 "Dar pistonu değiştirmeden geniş pistonu daha geniş bir pistonla değiştirmek",
 "Geniş pistonu değiştirmeden dar pistonu daha dar bir pistonla değiştirmek",
 "Pistonları değiştirmeden dar pistona daha büyük kuvvet uygulamak"],
[None,"Aynı basınç daha geniş bir yüzeye etki edeceği için kâğıtlara uygulanan kuvvet artar.",
 "Aynı kuvvet daha dar yüzeyde daha büyük basınç oluşturur; bu basınç geniş pistondaki kuvveti artırır.",
 "Dar pistondaki kuvvet artınca sıvıya uygulanan basınç, dolayısıyla geniş pistondaki kuvvet artar."],
"Geniş pistonda oluşan kuvveti sıvıya uygulanan basınç ve geniş pistonun yüzeyi belirler. Basınç kapalı sistemde her noktaya aynen iletildiği için hortumun uzunluğu bu kuvveti değiştirmez. Geniş pistonu büyütmek yüzeyi, dar pistonu küçültmek ya da kuvveti artırmak ise sıvıdaki basıncı büyütür. Dar pistonu küçültmenin kuvveti azaltacağını sanan öğrenci C seçeneğine yönelir.",kurgu="KG2")

# 27
CIZ["P27"]=tabloG(["Akışkan","Sıkıştırılabilirlik","Donma sıcaklığı","Metal parçaları paslandırır mı?"],
 [["Hava","çok","—","hayır"],["Su","çok az","0 °C","evet"],["Hidrolik yağ","çok az","−40 °C","hayır"],["Zeytinyağı","çok az","yaklaşık −5 °C","hayır"]],gen=(5.8,2.3))
q("karar_tercih","tablolu","orta",
"Kışın sıcaklığın −25 °C'a kadar düştüğü bir kentte çalışacak iş makinelerinin hidrolik sistemi için akışkan seçilecek. Mühendis Oya Hanım, seçenekleri bir çizelgede karşılaştırıyor.\n\n**Çizelgeye göre bu sistem için en uygun akışkan hangisidir?**",
["Hidrolik yağ","Su","Hava","Zeytinyağı"],
[None,"Su 0 °C'ta donar ve metal parçaları paslandırır; bu kentte sistem donar.",
 "Hava çok sıkıştırılabilir; basıncı kayıpsız iletemez.",
 "Zeytinyağı yaklaşık −5 °C'ta donar; −25 °C'ta sistem çalışmaz."],
"Hidrolik sistemdeki akışkan basıncı kayıpsız iletebilmek için sıkıştırılamaz olmalı, ortam sıcaklığında donmamalı ve metal parçalara zarar vermemelidir. Çizelgede hava çok sıkıştırılabilir; su ve zeytinyağı −25 °C'tan yüksek sıcaklıklarda donar, su ayrıca paslandırır. Üç koşulu birlikte sağlayan tek akışkan hidrolik yağdır. Zeytinyağı en güçlü çeldiricidir; yalnız donma sütunu gözden kaçırılırsa seçilir.","P27")
# 28
q("model_benzetme","bağlam","orta",
"Hava yastıklı araçlar, altlarına sürekli hava basan fanlar sayesinde su ve kara üzerinde yüzeye sürtünmeden ilerler. Defne bu aracı modellemek için bir CD'nin deliğine şişirilmiş bir balon yapıştırıyor. Balondan çıkan hava CD'yi masadan biraz kaldırıyor; balon sönünce CD masaya oturup duruyor.\n\n**Defne'nin modelinde balonun sönmesi, gerçek araçtaki hangi duruma karşılık gelir?**",
["Fanların durup aracın altına hava basılamamasına",
 "Araçtaki yükün azalıp aracın hafiflemesine",
 "Aracın altındaki yüzeyin genişlemesine",
 "Aracın karadan suya geçip ilerlemesine"],
[None,"Yükün azalması aracı yüzeye oturtmaz; havanın aracı kaldırması kolaylaşır.",
 "Balon sönerken CD'nin yüzeyi değişmez; modelde genişleyen bir yüzey yoktur.",
 "CD masada oturup kalmıştır; bu, aracın başka bir yüzeyde ilerlemesini temsil etmez."],
"Modelde CD'yi masadan kaldıran, balondan CD'nin altına dolan havanın basıncıdır. Balon sönünce hava akışı kesilir, alttaki basınç azalır ve CD masaya oturur. Gerçek araçta bu havayı fanlar sağlar; balonun sönmesi fanların durmasına karşılık gelir. B seçeneği aracın yükselmesini kolaylaştıran bir değişikliktir, oturmasını açıklamaz.",kurgu="KG12")

# 29
CIZ["P29"]=cizgiG([0,20,40,60],[[50,40,33,28],[50,50,50,50]],["Hava dolu şırınga","Su dolu şırınga"],"Pistona uygulanan kuvvet (N)","Şırıngadaki hacim (mL)",ylim=(0,56),deger=(0,))
q("deney_yorumlama","grafikli","zor",
"Ucu kapatılmış iki özdeş şırıngadan biri 50 mL havayla, diğeri 50 mL suyla dolduruluyor. Pistonlara giderek artan kuvvetler uygulanıyor ve şırıngalardaki hacimler ölçülüyor.\n\n**Grafikteki sonuçlar, hidrolik sistemlerde neden gaz yerine sıvı kullanıldığını en iyi nasıl açıklar?**",
["Sıvı neredeyse sıkıştırılamadığı için pistona uygulanan basıncı kayıpsız iletir; gaz ise sıkışarak basıncın bir kısmını iletmez.",
 "Gazın hacmi kuvvet arttıkça arttığı için gaz basıncı daha iyi iletir.",
 "Sıvının hacmi kuvvet arttıkça azaldığı için sıvı basıncı daha iyi iletir.",
 "İki maddenin hacmi de aynı biçimde değiştiği için hangisinin kullanıldığı önemli değildir."],
[None,"Grafikte havanın hacmi 50 mL'den 28 mL'ye azalmıştır; artmamıştır.",
 "Grafikte suyun hacmi bütün kuvvetlerde 50 mL'de kalmıştır; azalmamıştır.",
 "İki çizgi çok farklıdır: hava sıkışmış, su sıkışmamıştır."],
"Grafikte kuvvet 0'dan 60 N'a çıkınca hava dolu şırınganın hacmi 50 mL'den 28 mL'ye inmiş, su dolu şırınganınki 50 mL'de kalmıştır. Hava sıkıştırılabilir, su neredeyse sıkıştırılamaz. Hidrolik sistemde akışkan sıkışırsa pistonun hareketinin bir kısmı akışkanı sıkıştırmaya gider ve basınç kayıpsız iletilemez; bu yüzden sıvı kullanılır. C seçeneği suyun çizgisini yanlış okuyan öğrencinin seçimidir.","P29")
# 30
CIZ["P30"]=cubukG(["Yeni bilenmiş","1 ay kullanılmış","6 ay kullanılmış"],[8,18,32],"Domatesi kesmek için\ngereken kuvvet (N)",renk=["#90caf9","#64b5f6","#1e88e5"],ylim=(0,37),xl="Bıçağın durumu")
q("grafik_yorumlama","grafikli","kolay",
"Bir mutfak gereçleri firması, aynı model bıçağın ağzı köreldikçe aynı büyüklükteki domatesleri kesmek için gereken kuvveti ölçüp grafiğe aktarıyor.\n\n**Grafikteki sonuçların en doğru açıklaması hangisidir?**",
["Bıçağın ağzı köreldikçe domatese değen yüzey büyür; aynı basıncı oluşturmak için daha büyük kuvvet gerekir.",
 "Bıçağın ağzı köreldikçe bıçağın ağırlığı artar; bu yüzden daha büyük kuvvet gerekir.",
 "Bıçağın ağzı köreldikçe domatese değen yüzey küçülür; bu yüzden daha büyük kuvvet gerekir.",
 "Bıçağın ağzının durumu domatesi kesmek için gereken kuvveti etkilemez."],
[None,"Bıçak kullanıldıkça ağırlaşmaz; değişen, ağzının kesilen nesneye değen yüzeyidir.",
 "Körelen bıçağın ağzı kalınlaşır; değen yüzey küçülmez, büyür.",
 "Grafikte gereken kuvvet 8 N'dan 32 N'a çıkmıştır; ağzın durumu kuvveti etkilemektedir."],
"Grafikte yeni bilenmiş bıçakla 8 N, 6 ay kullanılmış bıçakla 32 N kuvvet gerekmiştir. Körelen bıçağın ağzı kalınlaşır ve domatese daha büyük bir yüzeyle değer. Domatesin kabuğunu kesmek için belli bir basınç gerektiğinden, yüzey büyüdükçe bu basıncı oluşturmak için daha büyük kuvvet uygulanmalıdır. C seçeneği körelmenin yüzeyi küçülttüğünü sanan öğrencinin seçimidir.","P30")
# 31
q("hata_bulma","bağlam","zor",
"Bir sınav sorusunda hidrolik krikonun nasıl çalıştığı sorulmuş. Yağmur şu cevabı yazmış: \"Krikodaki yağ, dar pistona uygulanan kuvveti geniş pistona aynen iletir. Geniş piston bu kuvvetle arabayı kaldırır. Kriko, kişinin uyguladığı kuvveti değiştirmeden yalnızca yönünü değiştirir.\"\n\n**Yağmur'un cevabındaki temel hata hangisidir?**",
["Yağın kuvveti değil basıncı ilettiğini, geniş pistonda daha büyük kuvvet oluştuğunu gözden kaçırması",
 "Krikoda basıncı dar pistondan geniş pistona ileten maddenin yağ olduğunu söylemesi",
 "Kişinin kola basarak dar pistona bir kuvvet uyguladığını söylemesi",
 "Arabayı doğrudan yükselten parçanın geniş piston olduğunu söylemesi"],
[None,"Hidrolik krikolarda basıncı ileten madde gerçekten yağdır; bu bölüm doğrudur.",
 "Kişi kola basarak dar pistona kuvvet uygular; bu bölüm doğrudur.",
 "Arabayı kaldıran gerçekten geniş pistondur; hata bu bölümde değildir."],
"Pascal prensibine göre kapalı kaptaki sıvı, kendisine uygulanan basıncı her noktaya aynen iletir; kuvveti aynen iletmez. Aynı basınç geniş pistonun büyük yüzeyine etki ettiğinde dar pistondakinden çok daha büyük bir kuvvet oluşur; kriko bu yüzden küçük kuvvetle ağır arabayı kaldırabilir. Yağmur kuvvetin aynen iletildiğini söylediği için krikonun kuvvet kazancı sağladığını açıklayamamıştır.")
# 32
GEM["P32"]=("""Simplified cut-away diagram of a car's hydraulic brake system, side view, textbook style. On the left, a driver's foot presses the brake pedal; the pedal pushes a small piston inside a small master cylinder. From the master cylinder, thin pipes filled with yellow-orange brake fluid run to all four wheels (two wheels drawn clearly in cut-away, front and rear). At each wheel a wider piston pushes a brake pad against a brake disc. The fluid in all pipes is shown in the same colour; no air bubbles. No text, no numbers.""",[])
q("oncullu_cikarim","öncüllü","orta",
"Sürücü kursundaki eğitmen, bir otomobilin hidrolik fren sistemini kesit çizimiyle anlatıyor. Kursiyerlerden çizime dayanarak üç yargıyı değerlendirmelerini istiyor.\n\nI. Pedala uygulanan kuvvetin oluşturduğu basınç, fren sıvısıyla tekerleklere iletilir.\nII. Borulardaki fren sıvısının yerine hava kullanılsaydı frenler daha iyi çalışırdı.\nIII. Ana silindirdeki basınç, fren sıvısıyla dört tekerleğe de aynı büyüklükte iletilir.\n\n**Yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["III de doğrudur; Pascal prensibine göre basınç bütün borulara aynen iletilir.","II yanlıştır; hava sıkışacağı için basınç tekerleklere yeterince iletilmez.",None,"I doğrudur; pedalın oluşturduğu basınç fren sıvısıyla tekerleklere ulaşır."],
"Çizimde pedal ana silindirdeki dar pistonu iter; oluşan basınç borulardaki fren sıvısıyla tekerleklere iletilir, I doğrudur. Kapalı sistemdeki sıvı basıncı her noktaya aynen ilettiği için dört tekerleğe aynı basınç ulaşır, III doğrudur. Fren sıvısının yerine hava kullanılsaydı hava sıkışır ve basınç yeterince iletilemezdi; II yanlıştır.","P32",sira=True,dogru="I ve III")
# 33
q("dy_dizisi","bağlam","kolay",
"Bir fen öğretmeni gazların basınç özelliklerinin günlük yaşamdaki uygulamalarıyla ilgili üç ifade yazıp öğrencilerden bunları doğru (D) ya da yanlış (Y) olarak değerlendirmelerini istiyor:\nI. Elektrikli süpürge, içindeki hava basıncını düşürür; dışarıdaki hava tozları süpürgenin içine iter.\nII. Bisiklet pompasıyla lastiğe hava doldurulabilmesi, gazların sıkıştırılabilmesiyle ilgilidir.\nIII. Vantuz, yapıştığı yüzeyi emerek tutunur.\n\n**İfadelerin doğru değerlendirilmesi hangi seçenekte verilmiştir?**",
["D, D, Y","D, D, D","Y, D, Y","D, Y, Y"],
[None,"III yanlıştır; vantuzu yüzeye bastıran dışarıdaki açık hava basıncıdır, vantuz yüzeyi emmez.",
 "I doğrudur; tozları süpürgeye iten, içerideki basıncın düşmesiyle dışarıdaki havanın itmesidir.",
 "II doğrudur; pompa havayı sıkıştırarak lastiğe daha çok hava girmesini sağlar."],
"Elektrikli süpürgenin fanı içerideki hava basıncını düşürür; dışarıdaki hava, tozları da sürükleyerek içeri dolar, I doğrudur. Bisiklet pompası havayı sıkıştırarak lastiğe iter; bu, gazların sıkıştırılabilme özelliğinin bir uygulamasıdır, II doğrudur. Vantuz yüzeyi emmez; içindeki hava basıncı azalınca dışarıdaki açık hava basıncı vantuzu yüzeye bastırır, III yanlıştır.",None,sira=True,dogru="D, D, Y")
# 34
CIZ["P34"]=sm_ray()
T.append(dict(tip="varsayim",kalip="görselli",z="orta",g="P34",kurgu="KG5",
 k="Demir yolu bakım ekibinden Haydar Usta, çırağına ağır trenlerin taş dolguyu neden çökertmediğini hattın kesitini göstererek anlatıyor. Çırak, \"Traversleri kaldırıp rayları doğrudan taşların üzerine koysak ne olurdu?\" diye soruyor.\n\n**Haydar Usta'nın çırağına vermesi gereken yanıt hangisidir?**",
 s=["Taşlara etki eden basınç artardı; aynı ağırlık daha küçük yüzeye yayılırdı.",
 "Taşlara etki eden basınç azalırdı; aradaki traversin ağırlığı kalkardı.",
 "Taşlara etki eden basınç değişmezdi; trenin ağırlığı aynı kalırdı.",
 "Taşlara etki eden basınç azalırdı; taşlara değen yüzey küçülürdü."],
 cel=[None,
 "Traversin ağırlığı trenin yanında çok küçüktür; asıl değişen, taşlara değen yüzeyin küçülmesidir.",
 "Yalnız ağırlığa bakılmıştır; basınç, ağırlığın yayıldığı yüzeyin büyüklüğüne de bağlıdır.",
 "Yüzeyin küçüldüğü doğru görülmüş, ama küçülen yüzeyin basıncı azalttığı sanılmıştır."],
 coz="Kesitte raylar taşlara değil, taşlara geniş yüzeyle oturan traverse değer. Travers, trenin ağırlığını geniş bir yüzeye yayarak taşlara etki eden basıncı azaltır. Travers kaldırılırsa ağırlık neredeyse aynı kalır, ama rayların dar tabanı taşlara değer. Aynı kuvvet daha küçük yüzeye etki ettiği için basınç artar ve raylar dolguya gömülür.",
 islev="Öğrenci traversin ve rayın alt yüzeylerinin genişliğini ve neyin neye değdiğini yalnız çizimden alır."))
# 35
GEM["P35"]=("""Simplified cut-away drawing of a canister vacuum cleaner in use on a carpet, side view, textbook style. Inside the body: an electric motor with a spinning fan near the back that blows air out through a rear vent; in front of it a dust bag. A flexible hose runs from the front of the body to a floor nozzle on the carpet. Around the nozzle, small dust particles and crumbs are moving from the carpet into the nozzle opening, carried by streams of room air entering the nozzle; air leaves at the rear vent. Use simple curved lines (not arrows with text) to show air entering at the nozzle and leaving at the back. No text, no numbers.""",[])
q("neden_sonuc","görselli","zor",
"Elektrik mühendisliği öğrencisi Zafer, küçük kardeşine elektrikli süpürgenin nasıl çalıştığını kesit çizimiyle anlatıyor. Kardeşi \"Süpürge tozları içine çekiyor.\" diyor.\n\n**Çizime göre tozların süpürgenin içine girmesinin bilimsel açıklaması hangisidir?**",
["Fan havayı dışarı attığı için süpürgenin içindeki basınç düşer; dışarıdaki hava tozları içeri iter.",
 "Süpürgenin motoru, dönerken tozları bir mıknatıs gibi kendine doğru çeker ve içeri alır.",
 "Fan süpürgenin içindeki hava basıncını artırır; artan basınç tozları içeri doğru sürükler.",
 "Süpürgenin hortumu tozların ağırlığını azaltır; hafifleyen tozlar kendiliğinden içeri girer."],
[None,"Motor tozları çekmez; tozları taşıyan, içeri giren havadır.",
 "Fan havayı dışarı attığından içerideki basınç artmaz, azalır.",
 "Hortum tozların ağırlığını değiştirmez; tozları içeri taşıyan hava akımıdır."],
"Çizimde fan havayı süpürgenin arkasındaki delikten dışarı atmaktadır. Bu nedenle süpürgenin içindeki hava basıncı dışarıdakinden düşük kalır ve odadaki hava, ağızlıktan içeri dolarken halıdaki tozları da birlikte taşır. Yani tozlar \"çekilmez\"; dışarıdaki daha yüksek basınçlı hava tarafından içeri itilir. C seçeneği basıncın değişim yönünü ters kuran yanılgıdır.","P35")
# 36
CIZ["P36"]=hidrolik([[dict(w=.5,y=2.2,alt="10 cm²"),dict(w=2.2,y=2.2,ust="1000 N",alt="100 cm²")],[dict(w=.5,y=2.2,alt="10 cm²"),dict(w=4.0,y=2.2,ust="1000 N",alt="200 cm²")],[dict(w=.5,y=2.2,alt="10 cm²"),dict(w=4.0,y=2.2,ust="2000 N",alt="200 cm²")]],grup_et=["1","2","3"],gen=(6,2.9))
q("karsilastirma","görselli","zor",
"Bir hidrolik sistemler dersinde öğretmen, piston alanları ve geniş pistonların üzerindeki yükler verilen üç ayrı düzeneği tahtaya çiziyor. Düzenekler soldan sağa 1, 2 ve 3 olarak numaralandırılmıştır. Yükleri dengede tutmak için dar pistonlara F₁, F₂ ve F₃ kuvvetleri uygulanacaktır.\n\n**F₁, F₂ ve F₃ kuvvetleri için hangi karşılaştırma doğrudur?**",
["F₁ = F₃ > F₂","F₁ = F₂ = F₃","F₃ > F₁ > F₂","F₂ > F₁ = F₃"],
[None,"Dar pistonlar aynı olsa da geniş pistonlar ve yükler farklıdır; kuvvetler eşit olamaz.",
 "3. düzenekte yük iki katına çıkmış ama geniş piston da iki katına çıkmıştır; gereken kuvvet 1. düzenektekine eşittir.",
 "Sıralama ters kurulmuştur; 2. düzenekte geniş piston büyük, yük küçük olduğu için en küçük kuvvet F₂'dir."],
"Dar pistonlar özdeştir; gereken kuvvet, geniş pistondaki yükü dengeleyecek basınca bağlıdır. 1. düzenekte 1000 N'luk yük 100 cm²'ye, 2. düzenekte aynı yük 200 cm²'ye dağılır; 2'de basınç yarıya indiği için F₂ < F₁ olur. 3. düzenekte yük de alan da 1. düzenektekinin iki katıdır; basınç 1. düzenektekiyle aynıdır, bu yüzden F₃ = F₁ olur. F₃'ü en büyük bulan öğrenci, yalnız yüke bakıp alanın da büyüdüğünü gözden kaçırmıştır.","P36")
# 37
GEM["P37"]=("""One scene on a garden path, side view: a teenage girl pumps air into the rear tyre of an upside-down bicycle using a standing floor pump. The floor pump is drawn in simple cut-away: inside its tall cylinder the piston is being pushed down by the handle, and the air below the piston is shown squeezed (denser small dots) as it passes through the hose into the tyre. The tyre is drawn in simple cut-away too, showing evenly spread air dots pushing on the whole inner surface of the tyre. No text, no numbers, no arrows with labels.""",[])
q("gorus_degerlendirme","görselli","kolay",
"Bisiklet tamircisinin çırakları, çizimde gösterilen pompayla lastiğin şişirilmesi hakkında konuşuyor.\nSeda: \"Pompanın içindeki hava sıkıştırılabildiği için lastiğe daha çok hava doldurulabilir.\"\nCan: \"Lastiğe dolan hava, lastiğin iç yüzeyinin her yerine basınç uygular.\"\nAras: \"Lastikteki hava yalnızca lastiğin yere değen kısmına basınç uygular.\"\n\n**Hangi çırakların açıklaması doğrudur?**",
["Seda ve Can","Yalnız Seda","Can ve Aras","Seda ve Aras"],
[None,"Can'ın açıklaması da doğrudur; gazlar bulundukları kabın her yerine basınç uygular.",
 "Aras'ın açıklaması yanlıştır; lastikteki hava yalnız alt kısma değil her yöne basınç uygular.",
 "Aras gaz basıncının yalnız aşağı doğru olduğunu sanmıştır; bu açıklama yanlıştır."],
"Pompanın pistonu itildikçe silindirdeki hava sıkışır ve hortumdan lastiğe geçer; gazların sıkıştırılabilmesi sayesinde lastiğe çok miktarda hava doldurulabilir, Seda haklıdır. Lastikteki hava, lastiğin iç yüzeyinin her noktasına basınç uygular ve lastiği her yönde gergin tutar; Can haklıdır. Aras gaz basıncının yalnız yere doğru etki ettiğini sanmıştır.","P37")
# 38
def _kapali(ax):
    ax.add_patch(Rectangle((0,0),5,3,fc="#9ecae1",ec="#333",lw=2))
    ax.add_patch(Rectangle((1.8,3),1.4,1.6,fc="#9ecae1",ec="none")); ax.plot([1.8,1.8],[3,4.9],c="#333",lw=2); ax.plot([3.2,3.2],[3,4.9],c="#333",lw=2)
    ax.add_patch(Rectangle((1.83,4.4),1.34,.22,fc="#607d8b",ec="#263238",zorder=3))
    ax.annotate("",(2.5,4.64),(2.5,5.5),arrowprops=dict(arrowstyle="-|>",lw=2,color="#c62828")); ax.text(2.65,5.2,"F",color="#c62828",fontsize=11,weight="bold")
    for (x,y,et,yon) in [(-.75,2.2,"1",-1),(5.75,1.4,"2",1),(-.75,.6,"3",-1)]:
        ax.plot([x+(.45 if yon<0 else -.45),0 if yon<0 else 5],[y,y],c="#333",lw=2)
        ax.add_patch(Circle((x,y),.45,fc="white",ec="#333",lw=1.5)); ax.plot([x,x+.25],[y,y+.25],c="#c62828",lw=1.5)
        ax.text(x+(-.65 if yon<0 else .65),y,et,ha="right" if yon<0 else "left",va="center",fontsize=11,weight="bold")
    ax.set_xlim(-1.8,6.9); ax.set_ylim(-.3,5.8); ax.set_aspect("equal"); ax.axis("off")
CIZ["P38"]=(_kapali,(3.6,2.8))
q("deney_tasarimi","görselli","zor",
"İlayda, su dolu kapalı bir kabın üstündeki pistona kuvvet uygulandığında oluşan basıncın kabın her noktasına aynen iletildiğini göstermek istiyor. Kabın farklı yüksekliklerine 1, 2 ve 3 numaralı basınç göstergeleri takılıdır.\n\n**İlayda'nın amacına uygun ölçüm planı hangisidir?**",
["Pistona bastırmadan önce ve bastırırken üç göstergedeki değerleri okuyup her göstergedeki artış miktarını karşılaştırmak",
 "Pistona bastırırken üç göstergedeki değerleri okuyup bu değerlerin birbirine eşit olup olmadığına bakmak",
 "Pistona bastırırken yalnızca en alttaki 3 numaralı göstergedeki değeri okumak",
 "Pistona farklı kuvvetlerle bastırıp yalnızca 1 numaralı göstergedeki değişimi incelemek"],
[None,"Göstergeler farklı derinliklerde olduğu için suyun kendi ağırlığından doğan basınçları zaten farklıdır; değerler eşit çıkmaz, eşit olması gereken artışlardır.",
 "Tek göstergeyle basıncın kabın her noktasına iletildiği gösterilemez.",
 "Yalnız bir göstergeye bakmak, basıncın başka noktalara da aynı büyüklükte iletildiğini göstermez."],
"Göstergeler farklı yüksekliklerde olduğu için pistona dokunulmasa bile alttaki göstergeler suyun derinliğinden dolayı daha büyük değer gösterir. Pascal prensibini göstermek için her göstergedeki değerin pistona bastırınca ne kadar arttığına bakılmalıdır; üç göstergedeki artışın eşit çıkması, uygulanan basıncın her noktaya aynen iletildiğini gösterir. B seçeneği en güçlü çeldiricidir; derinlik farkını hesaba katmadığı için değerleri eşit bekler.","P38")
# 39
CIZ["P39"]=cizgiG([0,2,4,6,8,10],[[0,1,2,3,4,5]],[""],"Kola basma sayısı","Arabanın yükselme miktarı (cm)",ylim=(0,6),deger=(0,))
q("grafik_yorumlama","grafikli","orta",
"Bir hidrolik krikonun kolu, her basışta 20 cm'lik bir yol alıyor. Bir öğrenci, kola her basıştan sonra arabanın ne kadar yükseldiğini ölçüp grafiğe aktarıyor.\n\n**Grafiğe ve verilen bilgiye göre arabayı 4 cm yükseltmek için kolun toplam kaç cm yol alması gerekir?**",
["160 cm","4 cm","20 cm","80 cm"],
[None,"Kolun aldığı yol arabanın yükseldiği miktara eşit değildir; kol çok daha fazla yol alır.",
 "20 cm, kolun yalnızca bir basışta aldığı yoldur; araba bir basışta 0,5 cm yükselir.",
 "80 cm, 4 basışa karşılık gelir; grafikte 4 basışta araba yalnızca 2 cm yükselmiştir."],
"Grafikte araba her iki basışta 1 cm, yani her basışta 0,5 cm yükselmektedir; 4 cm yükselmesi için 8 basış gerekir. Kol her basışta 20 cm yol aldığından toplam yol 8 × 20 = 160 cm olur. Kriko küçük kuvvetle büyük yükü kaldırır ama bunun karşılığında kol, arabanın yükseldiği yoldan çok daha uzun bir yol alır. 80 cm cevabı, 4 cm yükseklik için 4 basış yeteceğini sanan öğrencinin seçimidir.","P39")
# 40
q("olumsuz_kok","bağlam","kolay",
"Kumsalda ilerlerken tekerlekleri kuma gömülen bir arazi aracının sürücüsü, yolcularla birlikte çözüm arıyor. Amaçları, aracın kuma uyguladığı basıncı azaltıp yeniden yola çıkmaktır.\n\n**Yolcuların önerilerinden hangisi bu amaca <u>uygun değildir</u>?**",
["Bagajdaki eşyaları aracın tavanına taşımak",
 "Lastiklerin havasını bir miktar indirmek",
 "Tekerleklerin altına geniş tahtalar koymak",
 "Araçtaki yolcuları ve eşyaları indirmek"],
[None,"Havası azalan lastik yassılaşır ve kuma daha geniş bir yüzeyle değer; basınç azalır.",
 "Tahtalar ağırlığı daha geniş yüzeye dağıtır; kuma uygulanan basınç azalır.",
 "Ağırlık azalırken tekerleklerin kuma değen yüzeyi yaklaşık aynı kalır; basınç azalır."],
"Aracın kuma uyguladığı basınç, toplam ağırlığa ve kuma değen yüzeye bağlıdır. Eşyaların bagajdan tavana taşınması ne aracın toplam ağırlığını ne de kuma değen yüzeyi değiştirir; bu yüzden işe yaramaz. Lastik havasını indirmek ve tahta koymak yüzeyi büyütür, yükü indirmek ağırlığı azaltır; üçü de basıncı küçültür.",kurgu="KG8")

# 41
CIZ["P41"]=kartlar([("K","Şoför düğmeye basınca tüpteki sıkışmış hava kapının pistonuna gönderilir."),("L","Motorun çalıştırdığı kompresör dışarıdaki havayı sıkıştırır."),
 ("M","Pistona iletilen hava basıncı pistonu iter ve kapı açılır."),("N","Sıkıştırılmış hava, otobüsün altındaki hava tüpünde depolanır.")],n=30,renk=("#e0f2f1","#00796b"))
q("surec_siralama","görselli","zor",
"Şehir içi otobüslerin kapıları basınçlı havayla açılıp kapanır. Bir otobüs bakım teknisyeni, kapının açılmasına kadar geçen olayları kartlara yazıyor; ancak kartlar karışmıştır.\n\n**Kartlardaki olayların doğru sıralaması hangisidir?**",
["L, N, K, M","N, L, K, M","L, K, N, M","L, N, M, K"],
[None,"Havanın depolanabilmesi için önce kompresör tarafından sıkıştırılması gerekir; L, N'den önce gelir.",
 "Şoför düğmeye bastığında gönderilecek hava önceden tüpte depolanmış olmalıdır; N, K'den önce gelir.",
 "Piston, hava ona gönderildikten sonra hareket eder; M, K'den sonra gelir."],
"Önce motorun çalıştırdığı kompresör dışarıdaki havayı sıkıştırır (L). Sıkıştırılmış hava tüpte depolanır (N). Şoför düğmeye basınca bu hava kapının pistonuna gönderilir (K). Hava basıncı pistonu iter ve kapı açılır (M). Bu sistem gazların sıkıştırılıp depolanabilmesinden ve basıncı iletebilmesinden yararlanır; M'yi K'den önce koyan sıralama sonucu nedenden önce yazar.","P41",sira=True,dogru="L, N, K, M")
# 42
q("hipotez_sinama","bağlam","kolay",
"Marangoz çırağı Ufuk, \"Çivinin ucu ne kadar sivriyse tahtaya o kadar kolay girer.\" hipotezini sınamak istiyor. Bunun için ucu sivri ve ucu küt, diğer özellikleri aynı iki çiviyi aynı tahtaya çakıyor.\n\n**Aşağıdaki sonuçlardan hangisi Ufuk'un hipotezini destekler?**",
["Aynı çekiçle eşit kuvvetle vurulduğunda sivri uçlu çivinin küt uçlu çividen daha derine girmesi",
 "Küt uçlu çiviye daha büyük kuvvetle vurulduğunda iki çivinin aynı derinliğe girmesi",
 "Aynı çekiçle eşit kuvvetle vurulduğunda iki çivinin aynı derinliğe girmesi",
 "Sivri uçlu çiviye daha büyük kuvvetle vurulduğunda daha derine girmesi"],
[None,"Kuvvetler farklı olduğu için sonuç çivinin ucuna mı kuvvete mi bağlı ayırt edilemez.",
 "Eşit kuvvetle aynı derinliğe girmeleri, uç biçiminin etkisi olmadığını gösterir; hipotezi desteklemez.",
 "Kuvvet de değiştiği için daha derine girme yalnız uca bağlanamaz."],
"Hipotezi sınamak için çivilere eşit kuvvetle vurulmalı, yalnızca uçları farklı olmalıdır. Sivri uç tahtaya çok küçük bir yüzeyle değdiği için aynı kuvvet daha büyük bir basınç oluşturur ve çivi daha derine girer. A seçeneğindeki sonuç bu yüzden hipotezi destekler. B ve D seçeneklerinde kuvvet de değiştiği için sonuç hipotez hakkında güvenilir bilgi vermez.")
# 43
GEM["P43"]=("""Three panels side by side, the same very muddy, soft construction site after heavy rain, side view with the mud drawn as a cut-away layer so the sinking depth is visible. Each panel shows an excavator of the same size and same body. Panel 1: the excavator stands on four rubber wheels; the wheels have sunk deep into the mud, almost to the axles. Panel 2: the excavator stands on narrow crawler tracks; the tracks have sunk about halfway into the mud. Panel 3: the excavator stands on very wide crawler tracks (clearly about twice as wide as in panel 2, seen in a slight three-quarter view); the tracks sink only slightly. No people, no text, no numbers.""",["1. makine","2. makine","3. makine"])
q("karar_tercih","görselli","orta",
"Yağmurlardan sonra çamurlaşan bir şantiyede kazı yapılacak. Şantiye şefi Dilek Hanım, aynı ağırlıktaki üç iş makinesini denedikten sonra çizimdeki gözlemleri yapıyor.\n\n**Dilek Hanım'ın seçmesi gereken makine ve gerekçesi hangisidir?**",
["3. makine; geniş paletleri ağırlığı en büyük yüzeye yaydığı için zemine en küçük basıncı uygular.",
 "1. makine; tekerlekleri hızlı hareket ettiği için çamura saplanmaz.",
 "2. makine; dar paletleri zemine en büyük basıncı uyguladığı için çamuru sıkıştırır.",
 "3. makine; geniş paletleri makinenin ağırlığını azaltır."],
[None,"Çizimde tekerlekli makine en çok batmıştır; tekerleklerin zemine değen yüzeyi küçüktür.",
 "Büyük basınç makinenin daha çok batmasına yol açar; amaç batmayı azaltmaktır.",
 "Seçim doğru, gerekçe yanlıştır; paletler ağırlığı değiştirmez, ağırlığı daha büyük yüzeye dağıtır."],
"Üç makinenin ağırlığı aynıdır; zemine uyguladıkları basıncı belirleyen, ağırlığın dağıldığı yüzeydir. Çizimdeki zemin kesitinde en derin çöküntü tekerlekli makinenin altındadır; dar paletli makinenin altındaki çöküntü daha azdır, geniş paletli makine ise zemini neredeyse hiç çökertmemiştir. Geniş paletler ağırlığı en büyük yüzeye dağıttığı için en küçük basıncı uygular. D seçeneği doğru makineyi seçse de basıncın azalmasını ağırlığın azalması sanır.","P43")
# 44
q("model_benzetme","bağlam","orta",
"Fen öğretmeni Gökhan Bey, hidrolik krikoyu uzun bir demir çubukla ağır bir taşı kaldırmaya benzetiyor: \"Çubuğun uzun ucuna küçük bir kuvvetle bastırırsın, uzun ucu çok aşağı iner, taş ise biraz yükselir. Krikoda da buna benzer bir durum vardır.\"\n\n**Bu benzetmede çubuğun uzun ucunun çok yol alıp taşın az yükselmesi, krikoda hangi duruma karşılık gelir?**",
["Dar pistonun çok yol almasına karşılık geniş pistonun az yükselmesi",
 "Dar pistonun az yol almasına karşılık geniş pistonun çok yükselmesi",
 "İki pistonun da aynı miktarda yol alması",
 "Krikodaki yağın sıkışarak hacminin azalması"],
[None,"Kriko kuvvetten kazandırdığı için yoldan kaybettirir; geniş piston dar pistondan daha çok yükselmez.",
 "Pistonların yüzeyleri farklı olduğu için aldıkları yollar da farklıdır.",
 "Yağ neredeyse sıkışmaz; benzetme yağın sıkışmasıyla ilgili değildir."],
"Benzetmede uzun ucu küçük kuvvetle bastırılan çubuk çok yol alırken taş az yükselir; küçük kuvvet, uzun yol karşılığında büyük yükü kaldırır. Krikoda da dar pistona küçük kuvvet uygulanır; dar piston çok yol alırken itilen yağ geniş pistonun büyük yüzeyine yayılır ve geniş piston yalnızca biraz yükselir. B seçeneği kuvvet kazancının yanında yol kazancı da olacağını sanan yanılgıdır.")
# 45
GEM["P45"]=("""Two panels side by side, the muddy bank of a village pond, side view with the mud drawn as a cut-away layer so footprint depths are visible. Panel 1: a domestic duck standing in the mud; its webbed feet are spread wide, and a close-up circle shows the wide webbed footprint; the feet sink only slightly. Panel 2: a domestic hen of similar size standing in the same mud; its thin separate toes have sunk clearly deeper, and a close-up circle shows the narrow three-toed footprint. The undisturbed mud surface is at the same height in both panels. No text, no numbers.""",["Ördek","Tavuk"])
q("varsayim","görselli","kolay",
"Bir köyde yaşayan Hacer, gölet kenarındaki çamurda yürüyen benzer ağırlıktaki ördek ile tavuğun ayak izlerini inceliyor. Gözlemleri çizimdeki gibidir.\n\n**Ördeğin ayak parmakları arasında perde olmasaydı çamurda yürürken ne olurdu?**",
["Ayaklarının çamura değen yüzeyi küçüleceği için daha çok batardı.",
 "Ağırlığı azalacağı için daha az batardı.",
 "Ayaklarının çamura değen yüzeyi büyüyeceği için daha az batardı.",
 "Batma miktarı değişmezdi; çünkü ağırlığı aynı kalırdı."],
[None,"Perde ağırlıkla ilgili değildir; perdenin olmaması ağırlığı azaltmaz.",
 "Perde ortadan kalkınca ayağın çamura değen yüzeyi büyümez, küçülür.",
 "Ağırlık aynı kalsa da yüzey küçüleceği için basınç artar ve batma artar."],
"Çizimde ördek ile tavuğun ağırlıkları benzerdir; perdeli ayaklı ördek çamura az, ince parmaklı tavuk daha çok batmıştır. Perde, ördeğin ayağının çamura değen yüzeyini büyütür ve aynı ağırlığın oluşturduğu basıncı azaltır. Perde olmasaydı yüzey küçülür, basınç artar ve ördek de tavuk gibi daha çok batardı. D seçeneği basıncın yalnız ağırlığa bağlı olduğunu sanan öğrencinin seçimidir.","P45")
# 46
GEM["P46"]=("""Two panels side by side on a white table, side view. Two plastic syringes of the same size lie side by side, their tips connected by a short transparent plastic tube; both syringes and the tube are completely filled with blue-tinted water, no air bubbles. Panel 1: both plungers are halfway out. Panel 2: a hand pushes the LEFT plunger all the way in; the RIGHT plunger has moved out by the same distance, sticking far out of its barrel. No text, no numbers.""",["Başlangıç","Sol piston itildikten sonra"])
q("deney_yorumlama","görselli","kolay",
"Fen kulübünde Batuhan, iki şırıngayı su dolu bir hortumla birbirine bağlıyor ve soldaki şırınganın pistonunu itiyor. Gözlemleri çizimde verilmiştir.\n\n**Bu gözlemden çıkarılabilecek en uygun sonuç hangisidir?**",
["Kapalı sistemdeki su, bir pistona uygulanan basıncı diğer pistona iletir.",
 "Su, pistona uygulanan basıncı yalnızca hortumun içinde tutar.",
 "Hortumdaki su sıkışarak hacmini kaybeder.",
 "Sağdaki piston, soldaki pistondan bağımsız hareket eder."],
[None,"Basınç hortumda kalsaydı sağdaki piston hareket etmezdi; çizimde dışarı çıkmıştır.",
 "Su sıkışsaydı sağdaki piston aynı miktarda dışarı çıkmazdı.",
 "Sağdaki piston, soldakinin itilmesinin hemen ardından dışarı çıkmıştır; hareketi soldakine bağlıdır."],
"Çizimde soldaki piston itilince sağdaki piston aynı miktarda dışarı çıkmıştır. Soldaki pistonun suya uyguladığı basınç hortumdaki su tarafından sağdaki şırıngaya iletilmiş ve pistonu itmiştir. Su neredeyse sıkışmadığı için piston aynı miktarda hareket eder. Bu düzenek, hidrolik sistemlerin temeli olan Pascal prensibinin basit bir modelidir.","P46")
# 47
CIZ["P47"]=tabloG(["Uygulama","Basınç türü","Açıklama"],
 [["Kayak","katı","Kayaklar kara değen yüzeyi küçülterek batmayı azaltır."],
  ["Su kulesi","sıvı","Depo yüksekte olduğu için musluklarda su basıncı büyük olur."],
  ["Damperli kamyon","sıvı","Yağa uygulanan basınç iletilerek kasa kaldırılır."],
  ["Vantuz","gaz","Dışarıdaki açık hava basıncı vantuzu yüzeye bastırır."]],gen=(6,2.6),fs=9,n=30)
q("hata_bulma","tablolu","orta",
"Bir öğretmen, öğrencilerinin hazırladığı \"Basınç uygulamaları\" çizelgesini inceliyor ve açıklama sütununda bir bilimsel hata buluyor.\n\n**Çizelgedeki hatalı açıklama ve doğrusu hangisidir?**",
["Kayak; kayaklar kara değen yüzeyi büyüterek batmayı azaltır.",
 "Su kulesi; depo alçakta olursa musluklarda su basıncı büyük olur.",
 "Damperli kamyon; kasayı kaldıran havaya uygulanan basınçtır.",
 "Vantuz; vantuz yüzeye kendi ağırlığıyla bastırır."],
[None,"Depo yükseldikçe depo ile musluk arasındaki yükseklik farkı artar ve basınç büyür; satırdaki açıklama doğrudur.",
 "Damperli kamyonların çoğunda kasayı hidrolik yağ kaldırır; satırdaki açıklama doğrudur.",
 "Vantuzu bastıran açık hava basıncıdır; satırdaki açıklama doğrudur, önerilen düzeltme yanlıştır."],
"Kayaklar, kayakçının ağırlığını daha büyük bir yüzeye dağıtarak kara uygulanan basıncı azaltır; açıklamada \"yüzeyi küçülterek\" yazması hatadır. Su kulesi, damperli kamyon ve vantuz satırlarındaki açıklamalar doğrudur. Diğer seçenekler doğru açıklamaları yanlış bilgilerle değiştirmektedir.","P47")
# 48
q("oncullu_cikarim","öncüllü","kolay",
"Selda, pipetle ayran içmenin, vantuzun cama yapışmasının ve enjektörle ilaç çekmenin ortak bir yönü olduğunu düşünüyor ve şu yargıları yazıyor:\n\nI. Üçünde de belirli bir bölgedeki hava basıncı azaltılır.\nII. Üçünde de dışarıdaki açık hava basıncı etkili olur.\nIII. Üçü de kapalı kaptaki sıvıya uygulanan basıncın aynen iletilmesiyle çalışır.\n\n**Selda'nın yargılarından hangileri doğrudur?**",
ONC,["II de doğrudur; üç olayda da sonucu doğuran dışarıdaki açık hava basıncıdır.",None,"III yanlıştır; bu olaylar Pascal prensibiyle değil, açık hava basıncıyla açıklanır.","I de doğrudur; pipette ağızdaki, vantuzda lastiğin altındaki, enjektörde şırınganın içindeki basınç azalır."],
"Pipetle içerken ağızdaki, vantuzda lastiğin altındaki, enjektörde ise şırınganın içindeki hava basıncı azalır; I doğrudur. Üç olayda da dışarıdaki açık hava basıncı ayranı pipete, vantuzu cama, ilacı enjektöre iter; II doğrudur. Bu olaylar kapalı kaptaki sıvıya uygulanan basıncın iletilmesiyle (Pascal prensibi) değil, açık hava basıncıyla açıklanır; III yanlıştır.",None,sira=True,dogru="I ve II")
# 49
CIZ["P49"]=hidrolik([dict(w=2.6,y=2.4,et="L",ust="Yük",alt="geniş piston"),dict(w=.8,y=2.4,et="K",ok="F",alt="dar piston")],gen=(4.2,3))
q("dy_dizisi","görselli","zor",
"Bir hidrolik düzenekte K pistonuna uygulanan F kuvvetiyle L pistonunun üzerindeki yük dengede tutuluyor. Öğrenci Selim, düzenekle ilgili şu yargıları yazıyor:\nI. K pistonu 10 cm aşağı itilirse L pistonu da 10 cm yükselir.\nII. Sıvının L pistonuna uyguladığı kuvvet F'den büyüktür.\nIII. K pistonunun altındaki sıvı basıncı L pistonunun altındakine eşittir.\n\n**Selim'in yargıları doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?**",
["Y, D, D","D, D, D","Y, Y, D","D, D, Y"],
[None,"I yanlıştır; dar pistondan itilen sıvı geniş pistonun büyük yüzeyine yayılır, L daha az yükselir.",
 "II doğrudur; aynı basınç L'nin büyük yüzeyinde daha büyük kuvvet oluşturur.",
 "III doğrudur; pistonlar aynı seviyede olduğu için altlarındaki basınçlar eşittir."],
"K pistonu 10 cm itildiğinde yerinden çıkan sıvı, L'nin geniş yüzeyine yayılır; L 10 cm'den çok daha az yükselir, I yanlıştır. Pascal prensibine göre basınç aynen iletilir ve pistonlar aynı seviyede olduğu için altlarındaki basınçlar eşittir, III doğrudur. Aynı basınç L'nin daha büyük yüzeyinde daha büyük kuvvet oluşturur, II doğrudur. D, D, D seçeneği hidrolik sistemin yoldan da kazandırdığını sanan öğrencinin seçimidir.","P49",sira=True,dogru="Y, D, D")
# 50
GEM["P50"]=("""Two panels side by side, a car crash test laboratory, side view. Each panel shows an identical crash-test dummy in the driver's seat of the same car during a frontal impact. Panel 1: no airbag; the dummy's head hits the hard, narrow rim of the steering wheel, and a small area of the forehead touches the rim. Panel 2: a large, round, fully inflated white airbag has come out of the steering wheel; the dummy's head and upper chest sink into the soft airbag, which touches a large area of the face and chest. Same seat belt in both. No text, no numbers, no logos.""",["1","2"])
q("gorus_degerlendirme","görselli","orta",
"Bir otomobil fabrikasında yapılan çarpışma testlerinin çizimleri öğrencilere gösteriliyor. Öğrenciler hava yastığının sürücüyü nasıl koruduğu hakkında görüş bildiriyor.\nEge: \"Hava yastığı, başın çarptığı yüzeyi büyüterek başa uygulanan basıncı azaltır.\"\nLale: \"Hava yastığının içindeki gaz sıkışabildiği için çarpmanın etkisini yumuşatır.\"\nArif: \"Hava yastığı, sürücünün başının ağırlığını azalttığı için yaralanmayı önler.\"\n\n**Hangi öğrencilerin görüşü doğrudur?**",
["Ege ve Lale","Yalnız Ege","Lale ve Arif","Ege ve Arif"],
[None,"Lale'nin görüşü de doğrudur; yastıktaki gazın sıkışabilmesi çarpmayı yumuşatır.",
 "Arif'in görüşü yanlıştır; hava yastığı başın ağırlığını değiştirmez.",
 "Arif'in görüşü yanlış olduğu için bu seçenek doğru olamaz."],
"1. çizimde baş, direksiyonun dar kenarına küçük bir yüzeyle çarpmaktadır; 2. çizimde ise hava yastığı baş ve göğsün büyük bir bölümüne değer. Kuvvet büyük bir yüzeye dağıldığından başa uygulanan basınç azalır, Ege haklıdır. Yastıktaki gaz sıkışabildiği için baş yastığa gömülürken çarpma yumuşar, Lale de haklıdır. Arif ise basınçtaki azalmayı ağırlığın azalması sanmıştır.","P50")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: materials laid out neatly on a white school bench, seen from slightly above. Left: two transparent plastic syringes without needles, one small (10 mL size) and one large (60 mL size). Next to them: a short piece of flexible transparent plastic tube that fits both syringe tips. Middle: a glass jug of water tinted light blue and a small plastic funnel. Right: a set of small slotted metal weights of equal size stacked on a holder and a 30-centimetre ruler. Nothing else. No people, no text, no numbers, no readable markings.""",[])
o("deney_tasarimi","orta",
"Okulun bilim şenliğine hazırlanan Barış'a çizimdeki malzemeler veriliyor. Barış'tan, \"Kapalı bir kaptaki sıvıya uygulanan basınç sıvının her yerine iletilir ve bu sayede küçük bir kuvvetle büyük bir yük dengelenebilir.\" ifadesini gösteren bir düzenek kurması isteniyor.",
[("Barış düzeneği nasıl kurmalıdır? Şırıngaları, hortumu ve suyu nasıl kullanacağını sırasıyla yazınız.","Küçük ve büyük şırıngayı hortumla birbirine bağlamak; şırıngaları ve hortumu, içinde hava kabarcığı kalmayacak biçimde suyla doldurmak; şırıngaları pistonları yukarı bakacak şekilde dik tutmak.",3,
  "Şırıngaların hortumla bağlanıp suyla doldurulacağını yazan 2 puan alır; ayrıca hava kabarcığı kalmaması gerektiğini belirten 1 puan daha alır. Yalnızca \"şırıngaları bağlarım\" diyen cevap 1 puandır."),
 ("Ağırlıkları hangi şırınganın pistonuna koymalı, diğer pistona ne yapmalıdır? Ne gözlemlemeyi beklediğini yazınız.","Ağırlıklar büyük şırınganın pistonuna konur; küçük şırınganın pistonuna parmakla bastırılır. Küçük bir kuvvetle küçük pistona bastırıldığında büyük pistondaki ağırlıkların yükseldiği gözlenir.",2,
  "Yükü büyük pistona koyup gözlemi yazmayan cevap 1 puan; yükü küçük pistona koyan cevap 0 puan."),
 ("Düzenekte su yerine hava kullanılsaydı gözlem nasıl değişirdi? Nedeniyle açıklayınız.","Küçük pistona bastırıldığında hava önce sıkışır; büyük piston geç ve daha az yükselir ya da ağırlığı kaldıramaz. Gazlar sıkıştırılabildiği için uygulanan basıncın bir bölümü havayı sıkıştırmaya harcanır.",2,
  "Gözlemdeki değişimi doğru yazıp gazların sıkıştırılabilmesini gerekçe göstermeyen cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=cift_cubukG(["1\n(20 cm)","2\n(40 cm)","3\n(60 cm)","4\n(80 cm)"],[[2,4,6,8],[32,34,36,38]],["Pistona bastırmadan önce","Pistona bastırırken"],"Göstergedeki basınç (kPa)",ylim=(0,48),xl="Gösterge (derinliği)",gen=(5.6,3.1))
o("deney_yorumlama","orta",
"Bir fizik laboratuvarında su dolu, kapalı bir kabın farklı derinliklerine dört basınç göstergesi takılıyor. Kabın üstündeki pistona bastırmadan önce ve sabit bir kuvvetle bastırırken göstergelerdeki değerler okunup grafiğe aktarılıyor.",
[("Pistona bastırmadan önce göstergelerin farklı değerler göstermesinin nedenini yazınız.","Göstergeler farklı derinliklerdedir; derinlik arttıkça suyun kendi ağırlığından doğan basınç artar. Bu yüzden en derindeki 4. gösterge en büyük değeri gösterir.",2,
  "Farkı derinliğe bağlayıp hangi göstergenin en büyük değeri gösterdiğini belirtmeyen cevap 1 puan."),
 ("Pistona bastırınca göstergelerdeki basınç artışlarını bulunuz ve bu sonucu bir prensiple açıklayınız.","Her göstergede artış 30 kPa'dır (ör. 1. göstergede 2'den 32'ye). Pistona uygulanan basınç kapalı kaptaki sıvının her noktasına aynen iletilmiştir; bu sonuç Pascal prensibini destekler.",3,
  "Artışları doğru okuyup eşit olduğunu belirten 2 puan; ayrıca Pascal prensibini (basıncın aynen iletilmesi) adlandıran ya da açıklayan 1 puan alır. Yalnız \"basınçlar arttı\" diyen cevap 1 puan."),
 ("Kap aynı yüksekliğe kadar sudan daha az yoğun olan zeytinyağıyla doldurulup pistona aynı kuvvetle bastırılsaydı bastırmadan önceki değerler ve bastırınca oluşan artışlar nasıl değişirdi, gerekçesiyle yazınız.","Bastırmadan önceki değerler küçülürdü; çünkü zeytinyağının yoğunluğu sudan küçüktür ve aynı derinlikte daha küçük basınç oluşturur. Pistona aynı kuvvetle bastırıldığı için artışlar yine her göstergede eşit, yaklaşık 30 kPa olurdu.",2,
  "İki değişimden yalnız birini gerekçesiyle doğru yazan cevap 1 puan.")],"P52")
# O3
GEM["P53"]=("""A dump truck at a construction site, side view, simple textbook style. The truck bed is tilted up about 40 degrees and gravel is sliding out of the back. Under the front of the raised bed, a long telescopic hydraulic cylinder (shiny silver piston rod inside a darker cylinder) pushes the bed up. A small cut-away window on the truck chassis shows a small pump connected by a thin hose to the bottom of the big cylinder, with yellow oil inside the hose and the cylinder. A worker in a helmet stands at a safe distance. No text, no numbers, no logos.""",[])
o("neden_sonuc","orta",
"İnşaat mühendisi Melis Hanım, şantiyeyi gezen öğrencilere çizimdeki damperli kamyonu gösteriyor: \"Kamyonun kasasını, motorun çalıştırdığı küçük bir pompa ile büyük bir silindirin içindeki yağ kaldırıyor.\" diyor.",
[("Küçük pompanın yağa uyguladığı basınç, tonlarca çakılla dolu kasayı nasıl kaldırabilir? Açıklayınız.","Pompanın yağa uyguladığı basınç, kapalı sistemdeki yağ tarafından büyük silindirin pistonuna aynen iletilir (Pascal prensibi). Büyük silindirin pistonunun yüzeyi pompanınkinden çok büyük olduğu için aynı basınç çok büyük bir kuvvet oluşturur ve kasayı kaldırır.",3,
  "Basıncın yağ tarafından iletildiğini yazan 1 puan; büyük yüzeyde aynı basıncın büyük kuvvet oluşturduğunu açıklayan 2 puan daha alır."),
 ("Silindire giden hortumda bir delik oluşup yağ sızmaya başlarsa kasanın kaldırılmasında ne gibi bir sorun ortaya çıkar? Nedeniyle yazınız.","Kasa kaldırılamaz ya da yukarıdayken yavaş yavaş iner. Sistem artık kapalı olmadığı için pompanın uyguladığı basınç pistona iletilmez, yağ delikten dışarı çıkar.",2,
  "Sorunu yazıp sistemin kapalılığının bozulmasını gerekçe göstermeyen cevap 1 puan."),
 ("Kamyonun kasasının kaldırılması ile berber koltuğunun yükseltilmesi arasındaki benzerliği yazınız.","İkisinde de küçük bir kuvvetle (pompa/pedal) kapalı sistemdeki sıvıya basınç uygulanır; basınç geniş pistona iletilerek büyük bir yük kaldırılır.",2,
  "Yalnız \"ikisi de hidroliktir\" diyen cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=cubukG(["Spor\nayakkabı","Kışlık\nbot","Kar\nayakkabısı","Kayak"],[18,15,4,2],"Kardaki batma derinliği (cm)",renk="#5c9bd5",ylim=(0,21),xl="Kullanılan araç",gen=(5.2,3))
o("karsilastirma","kolay",
"Dağ rehberi Onur, aynı sırt çantasını taşıyarak yumuşak karda dört farklı araçla yürüyor ve her seferinde karda ne kadar battığını ölçüyor. Sonuçlar grafikte verilmiştir.",
[("Onur'un en az ve en çok battığı araçları grafikteki değerleriyle yazınız.","En az kayakla (2 cm), en çok spor ayakkabıyla (18 cm) batmıştır.",2,
  "İkisinden yalnız birini doğru yazan cevap 1 puan."),
 ("Onur'un ağırlığı hep aynı kaldığı hâlde batma derinliklerinin farklı olmasının nedenini açıklayınız.","Araçların kara değen yüzeyleri farklıdır. Aynı ağırlık daha büyük bir yüzeye dağıldığında kara uygulanan basınç azalır ve kişi daha az batar; kayağın yüzeyi en büyük, spor ayakkabının yüzeyi en küçüktür.",3,
  "Batmayı yüzeyle ilişkilendiren 1 puan; basıncın yüzey büyüdükçe azaldığını açıklayan 1 puan; araçları yüzeylerine göre doğru karşılaştıran 1 puan alır."),
 ("Kar ayakkabısıyla yürüyen Onur, sırt çantasını bir arkadaşına verip yeniden ölçüm yapsa batma derinliği nasıl değişir? Gerekçesiyle yazınız.","Azalır; kara değen yüzey aynı kalırken kara etki eden ağırlık azalır, bu yüzden basınç azalır.",2,
  "\"Azalır\" deyip gerekçeyi ağırlığın azalmasına bağlamayan cevap 1 puan.")],"P54")
# O5
CIZ["P55"]=kartlar([("1","Kayaklar kara değen yüzeyi büyüterek kara uygulanan basıncı azaltır."),
 ("2","Hidrolik sistemlerde sıvı yerine hava kullanmak daha uygundur, çünkü hava sıkışmaz."),
 ("3","Pipetle ayran içerken ayranı pipete ağzımız çeker."),
 ("4","Bıçak bilenince kesen yüzeyi küçülür; aynı kuvvet daha büyük basınç oluşturur."),
 ("5","Hidrolik krikoda geniş piston, dar pistondan daha çok yol alır.")],sutun=1,n=58,renk=("#fff8e1","#f57f17"),baslik="Tuba'nın ders notları")
o("hata_bulma","orta",
"Tuba, \"Basıncın uygulama alanları\" konusunu tekrar ederken notlarını kartlara yazıyor. Öğretmeni notların bazılarında bilimsel hata olduğunu söylüyor.",
[("Tuba'nın notlarından hatalı olanların numaralarını yazınız ve her birinin doğrusunu yazınız.","2: Hava sıkıştırılabilir; hidrolik sistemlerde neredeyse sıkışmayan sıvılar (yağ) kullanılır. 3: Ayranı pipete, ağızdaki basınç azaldığında dışarıdaki açık hava basıncı iter. 5: Geniş piston dar pistondan daha az yol alır.",3,
  "Hatalı her not için doğru düzeltmeyi yazan 1 puan alır; hatalı notu bulup düzeltmesini yazmayan bu not için puan alamaz. Doğru bir notu hatalı sayan öğrenciden 1 puan düşülür (en düşük 0)."),
 ("5 numaralı notun neden yanlış olduğunu, dar pistondan itilen sıvının nereye gittiğini düşünerek açıklayınız.","Dar piston itildiğinde yerinden çıkan sıvı geniş silindire geçer. Aynı miktar sıvı geniş pistonun büyük yüzeyine yayıldığı için geniş piston çok az yükselir; kriko kuvvetten kazandırırken yoldan kaybettirir.",2,
  "Geniş pistonun az yol aldığını yazıp sıvının büyük yüzeye yayıldığını açıklamayan cevap 1 puan."),
 ("3 numaralı notun yanlış olduğunu sınıfta göstermek için yapılabilecek basit bir etkinlik öneriniz.","Ağzı delikli bir kapakla sıkıca kapatılmış dolu bir şişeye pipet sokup deliğin çevresini hamurla kapatmak; ayran şişeden pipetle içilmeye çalışılınca içilemez. Çünkü şişeye hava giremediği için ayranı iten açık hava basıncı etki edemez.",2,
  "Etkinliği yazıp sonucunu açık hava basıncıyla açıklamayan cevap 1 puan.")],"P55")
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Kerem, ağır çantasını taşırken ince askılı çantanın omzunu daha çok acıttığını fark ediyor ve \"Askı genişledikçe omza uygulanan basınç azalır.\" hipotezini sınamak istiyor. Elinde oyun hamuru, cetvel, kumaş şeritten yapılmış farklı genişlikte askılar ve kum doldurulabilen küçük bir torba var.",
[("Hipotezi sınamak için bağımsız, bağımlı ve sabit tutulması gereken değişkenleri yazınız.","Bağımsız: askının genişliği. Bağımlı: askının hamurda bıraktığı izin derinliği. Sabit: torbanın ağırlığı (kum miktarı), hamurun kalınlığı ve yumuşaklığı, bekleme süresi.",3,
  "Bağımsız ve bağımlı değişkenin her biri 1 puan; en az iki sabit değişkeni yazan 1 puan alır."),
 ("Deneyin adımlarını yazınız.","1) Hamuru eşit kalınlıkta düz bir tabaka hâline getirmek. 2) Torbaya aynı miktarda kum koymak. 3) Torbayı sırayla farklı genişlikteki askılarla hamurun üzerine asılı biçimde bırakmak ve eşit süre beklemek. 4) Her izin derinliğini cetvelle ölçüp tabloya yazmak.",3,
  "Ağırlığın aynı tutulduğunu ve derinliğin ölçüleceğini belirten, ancak adımları eksik olan cevap 2 puan; yalnız \"askıları hamura koyarım\" diyen cevap 1 puan."),
 ("Hipotez doğruysa beklenen sonucu yazınız ve bu sonuca dayanarak çanta üreticilerine bir öneride bulununuz.","Askı genişledikçe hamurdaki izin derinliği azalır. Ağır yük taşınacak çantalarda geniş, dolgulu askılar kullanılmasını öneririm; ağırlık daha büyük yüzeye dağılır ve omza uygulanan basınç azalır.",2,
  "Sonucu doğru yazıp öneriyi basınçla gerekçelendirmeyen cevap 1 puan.")])
# O7
GEM["P56"]=("""Four square panels in a 2x2 grid, realistic nature illustration, each panel with one animal. Panel 1: a camel walking on soft desert sand, close view of its very wide, flat, padded feet barely sinking into the sand. Panel 2: an eagle gripping a branch with very sharp, pointed, curved talons. Panel 3: a mosquito on human skin, close-up showing its very thin needle-like mouthpart piercing the skin. Panel 4: a polar bear walking on snow, close view of its very large wide paws spreading on the snow surface. No text, no numbers, no labels.""",["1","2","3","4"])
o("karsilastirma","orta",
"Biyoloji ve fen öğretmenleri ortak bir sergi hazırlıyor: \"Doğadaki basınç uygulamaları\". Sergide çizimdeki dört hayvan yer alıyor. Öğrenci Nisa bu hayvanların vücut yapılarını basınçla ilişkilendirecek.",
[("Çizimdeki hayvanları, vücut yapılarının basıncı artırmasına ya da azaltmasına göre iki gruba ayırınız.","Basıncı artıran: kartal (2) ve sivrisinek (3). Basıncı azaltan: deve (1) ve kutup ayısı (4).",2,
  "Dört hayvandan üçünü doğru gruplandıran cevap 1 puan."),
 ("Basıncı artıran gruptan bir hayvanın, azaltan gruptan bir hayvanın yaşamını kolaylaştıran yapıyı basınçla ilişkilendirerek açıklayınız.","Sivrisineğin ağız yapısı çok ince ve sivridir; küçük bir kuvvet çok küçük yüzeye etki ettiği için büyük basınç oluşur ve deriyi kolayca deler. Devenin ayakları geniştir; ağırlığı büyük yüzeye dağıttığı için kuma uyguladığı basınç azalır ve kuma gömülmez.",3,
  "Her hayvan için yapıyı yüzey büyüklüğü ve basınçla doğru ilişkilendiren 1,5 puan alır; yalnız yapıyı adlandırıp basınçla ilişkilendirmeyen cevap her hayvan için 0,5 puandır."),
 ("Bu hayvanlardan birinden esinlenerek insanların kullanabileceği bir araç öneriniz ve aracın basınçla ilişkisini yazınız.","Örnek: Kutup ayısının pençelerinden esinlenen geniş tabanlı kar ayakkabısı; ağırlığı büyük yüzeye dağıtarak karda batmayı azaltır. Ya da sivrisinekten esinlenen çok ince iğne; küçük kuvvetle deriyi delerek ağrıyı azaltır.",2,
  "Aracı yazıp basınçla ilişkisini kurmayan cevap 1 puan.")],"P56")
# O8
GEM["P57"]=("""Three panels side by side, a science classroom demonstration, side view. Panel 1: a student's hand holds a drinking glass completely full of water to the brim, a flat square piece of thin cardboard being placed on top. Panel 2: the glass has been turned upside down over a plastic basin; the hand holds only the glass, the cardboard stays pressed against the rim and no water falls. Panel 3: the same upside-down glass with cardboard, but now a small hole has been drilled in the glass's base (now at the top); water is falling down into the basin and the cardboard has dropped. No text, no numbers.""",["1","2","3"])
o("neden_sonuc","zor",
"Fen kulübünde Sinan, ağzına kadar su dolu bir bardağı kartonla kapatıp ters çeviriyor. Daha sonra aynı deneyi tabanı delinmiş bir bardakla tekrarlıyor. Gözlemleri çizimde verilmiştir.",
[("2. resimde kartonun düşmemesini ve suyun dökülmemesini açıklayınız.","Bardağın içinde hava yoktur; kartona aşağıdan, dışarıdaki açık hava basıncı etki eder. Açık hava basıncının kartonu yukarı doğru itmesi, suyun kartonu aşağı itmesinden büyük olduğu için karton düşmez ve su dökülmez.",3,
  "Kartonu tutanın açık hava basıncı olduğunu yazan 2 puan; açık hava basıncının her yönden, bu durumda aşağıdan yukarıya da etki ettiğini belirten 1 puan daha alır. \"Su kartona yapışır\" diyen cevap 0 puan."),
 ("3. resimde bardağın tabanındaki deliğin suyun dökülmesine nasıl yol açtığını açıklayınız.","Delikten bardağa hava girer; suyun üstüne de açık hava basıncı etki etmeye başlar. Karton üstten ve alttan aynı hava basıncıyla itilir; suyun ağırlığı kartonu aşağı iter ve su dökülür.",2,
  "Deliğin hava girmesine yol açtığını yazıp suyun üstüne de basınç etki ettiğini açıklamayan cevap 1 puan."),
 ("Günlük yaşamdan, bu deneydekiyle aynı açıklamaya dayanan iki örnek yazınız.","Örnekler: pipetle içecek içmek, vantuzun cama yapışması, enjektöre ilaç çekmek, damlalıkla su almak.",2,
  "Her doğru örnek 1 puan; sıvı basıncı ya da Pascal prensibiyle açıklanan örnekler (ör. kriko) puan almaz.")],"P57")
# O9
GEM["P70"]=("""Two panels side by side, same scale, straight side view of a rescue training ground. A heavy grey concrete slab lies on the ground with one flat, square black rubber lifting bag placed under it, connected by a thin hose to a small yellow compressed-air cylinder standing at the side. Panel 1: the bag is completely flat, the slab rests level on the ground. Panel 2: the same bag is inflated thick like a pillow and the slab is raised clearly above the ground on top of the bag. The slab, bag footprint, hose and cylinder are identical in both panels. No people, no arrows, no pressure gauge, no text, no numbers, no letters.""",["1","2"])
o("varsayim","orta",
"Kurtarma ekibi, beton blok altında kalan eşyaları çıkarmak için tatbikat yapıyor. Ekip, bloğun altına yerleştirdiği kauçuk yastığın vanasını açıp yastığa tüpteki sıkıştırılmış havayı dolduruyor.",
[("Beton bloğun konumunda oluşan değişimi yastıktaki havanın basıncıyla açıklayınız.","Blok yerden yükselmiştir. Tüpten gelen hava yastığın içindeki basıncı artırır; bu basınç yastığın yüzeyi boyunca bloğa yukarı doğru büyük bir kuvvet uygular ve bloğu kaldırır.",2,
  "Bloğun yükseldiğini yazıp bunu havanın basıncıyla ilişkilendirmeyen cevap 1 puan."),
 ("Ekip, havanın basıncı aynı kalmak üzere bloğa değen yüzeyi iki kat büyük bir yastık kullansaydı, bloğa uygulanan kuvvetin nasıl değişeceğini gerekçesiyle yazınız.","Kuvvet artar, iki katına çıkar; aynı basınç iki kat büyük bir yüzeye etki eder. Bu yüzden geniş yastıkla daha ağır bloklar kaldırılabilir.",3,
  "Kuvvetin arttığını yazan 1 puan, basıncın aynı kaldığını yazan 1 puan, artışı yüzeyin büyümesine bağlayan 1 puan alır."),
 ("Küçük bir tüpte yastığı şişirecek kadar çok hava taşınabilmesini gazların bir özelliğiyle açıklayınız.","Gazlar sıkıştırılabilir; taneciklerinin arasındaki boşluk çok olduğundan çok miktarda hava küçük bir tüpe sığdırılabilir. Vana açılınca hava genişleyerek yastığı doldurur.",2,
  "\"Hava sıkıştırılmıştır\" deyip bunu tanecikler arasındaki boşlukla ilişkilendirmeyen cevap 1 puan.")],"P70")

# O10
GEM["P59"]=("""A large tracked excavator working on a muddy construction site, side view, clear textbook style. The excavator stands on two very wide crawler tracks. Its long arm is raised; on the arm, three shiny hydraulic cylinders (silver piston rods sliding out of darker cylinders) are clearly visible, connected by black hoses to the body. At the end of the arm, a digging bucket with a row of sharp pointed steel teeth is biting into hard, compacted soil. No people, no text, no numbers, no logos.""",[])
o("neden_sonuc","zor",
"Makine mühendisi Oğuz Bey, öğrencilere çizimdeki iş makinesini tanıtıyor: \"Bu makinede basıncın üç farklı uygulamasını birden görebilirsiniz.\" diyor.",
[("Makinenin paletlerinin geniş olmasını basınçla ilişkilendirerek açıklayınız.","Paletler makinenin büyük ağırlığını geniş bir yüzeye dağıtır; zemine uygulanan basınç azalır ve makine çamura batmaz.",2,
  "Batmamayı yazıp yüzeyin büyümesiyle basıncın azalmasını açıklamayan cevap 1 puan."),
 ("Kepçenin uçlarındaki dişlerin sivri yapılmasının amacını açıklayınız.","Sivri dişler toprağa çok küçük yüzeylerle değer; kolun uyguladığı kuvvet küçük yüzeyde büyük basınç oluşturur ve sert toprak kolayca kazılır.",2,
  "Kazmayı kolaylaştırdığını yazıp küçük yüzeyde büyük basıncı açıklamayan cevap 1 puan."),
 ("Kolu hareket ettiren silindirlerin içinde hava yerine yağ bulunmasının iki üstünlüğünü yazınız.","1) Yağ neredeyse sıkışmadığı için pompanın uyguladığı basınç pistonlara aynen ve hemen iletilir; kol istenen anda hareket eder. 2) Kol ağır bir yükü kaldırdığında yağ sıkışmadığı için kol yerinde sabit kalır, aşağı çökmez.",3,
  "Her doğru üstünlük 1,5 puan; üstünlüğü yazıp sıkışmazlıkla ilişkilendirmeyen cevap üstünlük başına 0,5 puandır.")],"P59")
# O11
CIZ["P60"]=tabloG(["Araç","Çalışma biçimi"],
 [["Dalgıç tüpü","Çok miktarda hava küçük bir tüpe sıkıştırılarak doldurulur."],
  ["Berber koltuğu","Pedala basınca yağa uygulanan basınç koltuğun pistonuna iletilir."],
  ["Raptiye","Başparmakla başına bastırılınca sivri ucu panoya batar."],
  ["Hidrolik fren","Pedalın yağa uyguladığı basınç tekerleklerdeki pistonlara iletilir."],
  ["Vantuz","Lastiğin altındaki hava çıkarılınca vantuz cama yapışır."],
  ["Paletli tank","Ağırlığını geniş paletlerle zemine dağıtır."]],gen=(6,3.0),fs=9,n=45,genis=(.27,.73))
o("karsilastirma","kolay",
"Pelin, \"Basıncın günlük yaşam ve teknolojideki uygulamaları\" konulu sunumu için altı aracı ve çalışma biçimlerini çizelgede topluyor.",
[("Çizelgedeki araçları katı, sıvı ve gaz basıncından yararlananlar olarak gruplandırınız.","Katı: raptiye, paletli tank. Sıvı: berber koltuğu, hidrolik fren. Gaz: dalgıç tüpü, vantuz.",3,
  "Her doğru grup 1 puan; bir grupta tek hata varsa o gruptan puan alınmaz."),
 ("Katı basıncından yararlanan iki aracı, basıncı artırma ya da azaltma amacına göre karşılaştırınız.","Raptiye sivri ucuyla yüzeyi küçülterek basıncı artırır ve panoya kolay batar. Paletli tank ise ağırlığını geniş yüzeye dağıtarak basıncı azaltır ve yumuşak zemine batmaz.",2,
  "İki aracın amacını doğru yazıp yüzeyle ilişki kurmayan cevap 1 puan."),
 ("Berber koltuğu ile hidrolik frenin ortak çalışma ilkesini yazınız.","İkisinde de kapalı bir kaptaki sıvıya uygulanan basınç, sıvı tarafından her yöne ve her noktaya aynen iletilir (Pascal prensibi).",2,
  "Basıncın iletildiğini yazıp kapalı kap ya da her noktaya aynen iletilme vurgusu yapmayan cevap 1 puan.")],"P60")
# O12
o("model_benzetme","zor",
"Fen öğretmeni Umut Bey, Pascal prensibini şöyle bir benzetmeyle anlatıyor: \"Sıkış tıkış dolu bir koridorda en arkadaki kişi öne doğru iterse itme, en öndeki kişiye kadar iletilir. Kapalı kaptaki sıvıya uygulanan basınç da böyle iletilir.\"",
[("Benzetmede kişiler ve en arkadaki kişinin itmesinin kapalı kaptaki sıvıda nelere karşılık geldiğini yazınız.","Kişiler sıvının taneciklerine, en arkadaki kişinin itmesi pistona uygulanan kuvvete (sıvıya uygulanan basınca) karşılık gelir.",2,
  "İki eşleştirmeden yalnız birini doğru yapan cevap 1 puan."),
 ("Bu benzetmenin Pascal prensibini açıklamakta yetersiz kaldığı iki noktayı yazınız.","1) Koridordaki itme yalnızca ileri doğru iletilir; sıvıda basınç her yöne iletilir. 2) İnsanlar arasında boşluk olduğu ve insanlar sıkışabildiği için itme öne doğru zayıflar; sıvıda basınç her noktaya aynen (azalmadan) iletilir.",3,
  "Her doğru yetersizlik 1,5 puan; yetersizliği yazıp sıvıdaki doğru durumu belirtmeyen cevap yetersizlik başına 0,5 puandır."),
 ("Basıncın sıvıda her yöne iletildiğini gösteren daha uygun bir model ya da etkinlik öneriniz.","Örnek: Üzerinde farklı yönlerde iğneyle delikler açılmış bir su balonunu ya da poşeti suyla doldurup bir noktasından sıkmak; su bütün deliklerden fışkırır. Ya da delikli bir şişeye su doldurup kapağına bastırmak.",2,
  "Etkinliği yazıp basıncın her yöne iletildiğini nasıl göstereceğini açıklamayan cevap 1 puan.")])
# O13
CIZ["P61"]=cizgiG([0,20,40,60,80,100],[[0,1,2,3,4,5],[0,2,4,6,8,10]],["A krikosu","B krikosu"],"Dar pistonun toplam itilme yolu (cm)","Geniş pistonun yükselmesi (cm)",ylim=(0,11),gen=(5.4,3.1))
o("grafik_yorumlama","zor",
"Yasemin, oto yedek parça dükkânında satılan A ve B hidrolik krikolarını karşılaştırıyor. İki krikonun dar pistonları özdeştir. Dar pistonun toplam itilme yolu ile geniş pistonun yükselmesi arasındaki ilişki grafikte verilmiştir.",
[("Dar piston toplam 60 cm itildiğinde A ve B krikolarının geniş pistonlarının yükselme miktarlarını yazınız.","A krikosunda 3 cm, B krikosunda 6 cm yükselir.",2,
  "İki değerden yalnız birini doğru okuyan cevap 1 puan."),
 ("Aynı otomobili kaldırırken dar pistonuna daha küçük kuvvet uygulanan krikoyu bulunuz ve seçiminizi grafikteki bilgiyle açıklayınız.","A krikosu. A'da dar pistondan itilen sıvı geniş pistonu daha az yükseltmektedir; yani aynı miktar sıvı daha geniş bir yüzeye yayılmaktadır. Dar pistonlar özdeş olduğu için aynı basınç A'nın daha geniş pistonunda daha büyük kuvvet oluşturur; aynı yükü kaldırmak için A'da daha küçük kuvvet yeterlidir.",3,
  "A'yı seçen 1 puan; A'nın geniş pistonunun daha büyük olduğunu grafikten çıkaran 1 puan; geniş pistonda aynı basıncın daha büyük kuvvet oluşturduğunu açıklayan 1 puan alır."),
 ("Yasemin, A krikosuyla otomobili 12 cm yükseltmek istiyor. Dar piston her basışta 20 cm itiliyorsa kaç kez basması gerekir? İşlemini gösteriniz.","A'da dar piston 20 cm itilince geniş piston 1 cm yükselir. 12 cm için 12 × 20 = 240 cm itme gerekir; 240 ÷ 20 = 12 kez basmalıdır.",2,
  "Toplam itme yolunu (240 cm) doğru bulup basma sayısını bulamayan cevap 1 puan.")],"P61")
# O14
GEM["P62"]=("""Two panels side by side, simple textbook style. Panel 1: a road repair scene; a worker in a helmet and ear protectors uses a pneumatic jackhammer to break asphalt; a thick rubber hose runs from the jackhammer to a portable air compressor on wheels standing nearby. Panel 2: a car repair garage; a car is raised high on a hydraulic car lift with a single large shiny piston column under it; a mechanic stands beside the control unit with a small pump. No text, no numbers, no logos.""",["1","2"])
o("karar_tercih","zor",
"Teknoloji dersinde Cem, çizimdeki iki aracı inceliyor. 1. araçta kompresörde sıkıştırılmış hava, 2. araçta ise yağ kullanılmaktadır.",
[("Hangi araç gaz basıncından, hangi araç sıvı basıncından yararlanarak çalışır? Her biri için çalışma biçimini kısaca açıklayınız.","1. araç (havalı kırıcı) gaz basıncından yararlanır; kompresörde sıkıştırılan hava hortumla kırıcıya gönderilir ve ucunu iter. 2. araç (hidrolik lift) sıvı basıncından yararlanır; pompanın yağa uyguladığı basınç geniş pistona iletilir ve araba kaldırılır.",2,
  "İki aracı doğru eşleştirip çalışma biçimlerini açıklamayan cevap 1 puan."),
 ("Havalı kırıcıda sıvı yerine sıkıştırılmış hava kullanılmasının bir üstünlüğünü yazınız.","Hava sıkıştırılıp tankta depolanabilir; kırıcının sarsıntısını bir miktar sönümler; kullanılan hava açık havaya bırakılabildiği için sızıntı çevreyi kirletmez.",2,
  "Üstünlüğü yazıp gazların bir özelliğiyle ilişkilendirmeyen cevap 1 puan."),
 ("Bir mühendis, liftte de yağ yerine hava kullanılmasını öneriyor. Bu öneriyi destekliyor musunuz? Gerekçesiyle yazınız.","Desteklemem. Hava sıkıştırılabildiği için otomobilin ağırlığı altında piston biraz çöker ya da sarsılır; otomobili istenen yükseklikte sabit ve güvenli tutmak zorlaşır. Yağ neredeyse sıkışmadığı için lift otomobili sabit tutar.",3,
  "Kararı sıkıştırılabilirlik ve güvenlik gerekçesiyle savunan 3 puan; kararı yazıp yalnız sıkıştırılabilirliği gerekçe gösteren 2 puan; gerekçesiz karar 0 puan.")],"P62")
# O15 — çözüm tasarlatan
o("deney_tasarimi","zor",
"Bir ortaokulun kütüphanesinin girişinde üç basamak var ve tekerlekli sandalye kullanan öğrenci Esra kütüphaneye kendi başına giremiyor. Okulun teknoloji kulübü, öğretmen gözetiminde küçük bir kaldırma platformunun modelini tasarlayacak. Kulüp başkanı Tolga, platformun hidrolik bir sistemle çalışmasını öneriyor.",
[("Platformun hidrolik sistemini tasarlayınız: platformun altına hangi pistonu, kuvvetin uygulanacağı yere hangi pistonu koyacağınızı ve sistemi nasıl dolduracağınızı yazınız.","Platformun altına yüzeyi geniş bir piston, kuvvetin uygulanacağı yere (pedal ya da kol) yüzeyi dar bir piston konur. İki silindir bir boruyla bağlanır ve sistem, içinde hava kalmayacak biçimde yağ ya da suyla doldurulup kapatılır.",3,
  "Geniş pistonu platformun altına, dar pistonu kuvvet tarafına koyan 1 puan; silindirlerin boruyla bağlanıp kapalı sistem oluşturulduğunu yazan 1 puan; hava kalmaması gerektiğini belirten 1 puan alır."),
 ("Tasarımınızda küçük bir kuvvetle Esra'yı ve sandalyesini kaldırmanızı sağlayan şeyi Pascal prensibiyle açıklayınız.","Dar pistona uygulanan kuvvetin oluşturduğu basınç, sıvı tarafından geniş pistona aynen iletilir. Geniş pistonun yüzeyi büyük olduğu için aynı basınç orada büyük bir kuvvet oluşturur ve platform kaldırılır.",2,
  "Basıncın iletildiğini yazıp geniş yüzeyde büyük kuvvet oluştuğunu açıklamayan cevap 1 puan."),
 ("Platformun güvenli olması için tasarımınızda dikkat edeceğiniz iki durumu yazınız.","Örnek: Borularda sızıntı olmamalı (sıvı azalırsa platform iner); sisteme hava girmemeli (platform sarsılır ya da çöker); platformun tabanı kaymaz ve kenarları korkuluklu olmalı; platformu indirmek için yavaşça açılan bir boşaltma vanası bulunmalı.",2,
  "Her doğru durum 1 puan; en az biri basınç sistemiyle (sızıntı, hava girmesi, vana) ilgili olmalıdır, değilse en fazla 1 puan verilir.")])
