KOD="F.8.4.1.1"; AD="Periyodik sistemde, grup ve periyotların nasıl oluşturulduğunu açıklar."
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
# ---- periyodik tablo iskeleti
def _hucreler(kisa):
    if kisa:  # yalnız A grupları, 1-4. periyot (8 sütun)
        H=[(1,1),(1,8)]+[(p,c) for p in (2,3,4) for c in range(1,9)]
        return H
    H=[(1,1),(1,18)]+[(p,c) for p in (2,3) for c in [1,2]+list(range(13,19))]+[(p,c) for p in range(4,8) for c in range(1,19)]
    return H
AG=["1A","2A","3A","4A","5A","6A","7A","8A"]
BG={3:"3B",4:"4B",5:"5B",6:"6B",7:"7B",8:"8B",9:"8B",10:"8B",11:"1B",12:"2B"}
def _baslik(c,kisa,num):
    if kisa: return AG[c-1] if num in ("A","ikisi") else str([1,2,13,14,15,16,17,18][c-1])
    if num=="18": return str(c)
    if num=="A": return AG[c-1] if c<=2 else (AG[c-11] if c>=13 else BG[c])
    if num=="ikisi":
        a=AG[c-1] if c<=2 else (AG[c-11] if c>=13 else BG[c]); return f"{c}\n{a}"
    return ""
def iskelet(isaret=None,dolu=None,renkli=None,sutun_renk=None,satir_renk=None,num="18",per_no=True,kisa=False,gen=None,fs=9,sinir=None,soru=None,kalin=None,ln=False):
    """isaret: {(periyot,sütun):"K"}; dolu: {(p,s):"Na\\n11"}; renkli: {(p,s):renk}; sutun_renk {s:renk}; satir_renk {p:renk};
       num: '18' | 'A' | 'ikisi' | None; kisa: yalnız A grupları 1-4. periyot; soru: {(p,s):'?'}; sinir: periyot sayısı (üstten)."""
    isaret=isaret or {}; dolu=dolu or {}; renkli=renkli or {}; sutun_renk=sutun_renk or {}; satir_renk=satir_renk or {}; soru=soru or {}
    H=_hucreler(kisa); np_=sinir or (4 if kisa else 7)
    H=[h for h in H if h[0]<=np_]; nc=8 if kisa else 18
    def f(ax):
        for (p,c) in H:
            fc=renkli.get((p,c)) or sutun_renk.get(c) or satir_renk.get(p) or "white"
            ax.add_patch(Rectangle((c-1,-p),1,1,fc=fc,ec="#555",lw=.9 if not (kalin and (p,c) in kalin) else 2.4))
            t=isaret.get((p,c)) or dolu.get((p,c)) or soru.get((p,c))
            if t: ax.text(c-.5,-p+.5,t,ha="center",va="center",fontsize=(fs+2 if (p,c) in isaret or (p,c) in soru else fs),weight="bold" if (p,c) in isaret or (p,c) in soru else "normal",linespacing=1.0)
        if num:
            for c in range(1,nc+1):
                top=min(p for (p,cc) in H if cc==c)
                ax.text(c-.5,-top+1.12,_baslik(c,kisa,num),ha="center",va="bottom",fontsize=fs,linespacing=1.0)
        if per_no:
            for p in range(1,np_+1): ax.text(-.25,-p+.5,str(p),ha="right",va="center",fontsize=fs)
        alt=-np_-.15
        if ln:
            for i,(p,rk) in enumerate([(6,"#ffe0b2"),(7,"#d1c4e9")]):
                ax.add_patch(Rectangle((2,-p),1,1,fc=rk,ec="#555",lw=.9))
                for c in range(14): ax.add_patch(Rectangle((3+c,-8.6-i),1,1,fc=rk,ec="#555",lw=.9))
                ax.annotate("",(3,-8.1-i),(2.5,-p+.1),arrowprops=dict(arrowstyle="-|>",color="#555",lw=1.2,connectionstyle="arc3,rad=.25"))
            alt=-9.75
        ax.set_xlim(-1.1 if per_no else -.1,nc+.1); ax.set_ylim(alt,(1.9 if num=="ikisi" else 1.6) if num else .2); ax.set_aspect("equal"); ax.axis("off")
    w=6 if not kisa else 4.2
    return (f,gen or (w,w*(np_+2+(2.6 if ln else 0))/(nc+1.3)))
def elkart(liste,gen=None,fs=9,renk=None):
    """liste: [(sembol, ad, atom no, alt yazı)] element kartları yan yana."""
    def f(ax):
        for i,(s,a,z,alt) in enumerate(liste):
            x=i*2.4; fc=(renk[i] if renk else "#fffde7")
            ax.add_patch(FancyBboxPatch((x,0),2.1,2.5,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec="#5d4037",lw=1.5))
            ax.text(x+.15,2.3,str(z),ha="left",va="top",fontsize=fs+1,weight="bold")
            ax.text(x+1.05,1.35,s,ha="center",va="center",fontsize=fs+9,weight="bold")
            ax.text(x+1.05,.62,a,ha="center",va="center",fontsize=fs)
            if alt: ax.text(x+1.05,.22,alt,ha="center",va="center",fontsize=fs-1,color="#444")
        ax.set_xlim(-.1,len(liste)*2.4-.2); ax.set_ylim(-.1,2.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,1.45*len(liste)),1.6))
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
CIZ["P01"]=iskelet(isaret={(3,1):"K",(3,16):"L",(5,1):"M"})
q("karsilastirma","görselli","kolay",
"Kimya öğretmeni Nurten Hanım, akıllı tahtaya periyodik tablonun boş iskeletini yansıtıyor ve üç elementin yerini K, L ve M harfleriyle işaretliyor.\n\n**İskelette işaretlenen elementlerle ilgili hangi karşılaştırma doğrudur?**",
["K ile L aynı periyotta, K ile M aynı gruptadır.",
 "K ile L aynı grupta, K ile M aynı periyottadır.",
 "K ile L aynı periyotta, L ile M aynı gruptadır.",
 "K ile M aynı periyotta, L ile M aynı gruptadır."],
[None,"Grup ve periyot kavramları ters kullanılmıştır; K ile L aynı yatay sırada, K ile M aynı dikey sütundadır.",
 "L 16. sütunda, M 1. sütunda yer alır; bu iki element aynı grupta değildir.",
 "K 3. periyotta, M 5. periyottadır; aynı yatay sırada değildirler."],
"Periyodik tabloda yatay sıralara periyot, dikey sütunlara grup denir. K ve L iskeletin 3. yatay sırasında olduğu için aynı periyottadır. K ve M ise 1. sütunda alt alta yer aldığı için aynı gruptadır. B seçeneği periyot ile grubu karıştıran öğrencinin seçimidir.","P01")
# 2
GEM["P02"]=("""A nineteenth-century chemist's study, warm lamplight, realistic illustration. A bearded scientist in a dark coat sits at a wooden desk covered with many small blank paper cards arranged in neat horizontal rows and vertical columns, like a grid. A few places in the grid are deliberately left empty, with no card, and the scientist is pointing at one of these empty places while holding a blank card in his other hand. Shelves with glass bottles of chemicals in the background. All cards are blank: no letters, no symbols, no numbers, no text anywhere.""",[])
q("neden_sonuc","görselli","kolay",
"1860'lı yıllarda bilinen element sayısı 60'ı geçmişti ve kimyacılar bu elementlerin özelliklerini tek tek akılda tutmakta zorlanıyordu. Çizimde, bu dönemde bir kimyacının element kartlarını masasında satırlar ve sütunlar hâlinde düzenleyişi canlandırılmıştır.\n\n**Çizimde canlandırılan çalışmanın yapılmasının temel nedeni hangisidir?**",
["Sayısı artan elementleri sistemli biçimde inceleyip aralarındaki benzerlikleri ortaya koymak",
 "Benzer özellikteki elementleri birleştirerek element sayısını azaltmak",
 "Yeni elementlerin keşfedilmesine artık gerek kalmadığını göstermek",
 "Elementleri adlarının ilk harfine göre alfabetik bir sıraya koymak"],
[None,"Sınıflandırma elementleri birleştirmez; her element tabloda ayrı bir yerde kalır.",
 "Çizimde boş bırakılan yerler, yeni elementlerin bulunmasının beklendiğini gösterir.",
 "Düzenleme elementlerin özelliklerine dayanır; alfabetik sıra benzerlikleri göstermez."],
"Bilinen element sayısı arttıkça her elementin özelliklerini ayrı ayrı incelemek zorlaşmıştı. Kimyacılar elementleri belirli bir ölçüte göre dizip benzer özellikte olanları bir araya getirerek bu bilgiyi düzenlemek istemiştir. Çizimde kartların satır ve sütunlara dizilmesi ve bazı yerlerin boş bırakılması bu sistemli düzenlemeyi gösterir.","P02")
# 3
GEM["P03"]=("""A modern classroom, view from slightly above a large table. A teenage girl is arranging about eighteen small square cards on the table into a grid. The cards have four background colours: all cards of the same colour are placed one under another in the same vertical column, forming clear coloured columns; the grid has a short top row with only two cards (one at the far left, one at the far right), and two longer rows below it. All cards are blank: no letters, no numbers, no text.""",[])
q("deney_tasarimi","görselli","orta",
"Ece'nin öğretmeni ona ilk 18 elementin kartlarını veriyor. Her kartta elementin atom numarası ile oda koşullarındaki hâli ve başka maddelerle tepkime verme durumu yazılıdır. Ece kartları çizimdeki gibi periyodik tabloya benzer bir düzende dizmeye çalışıyor.\n\n**Ece'nin kartları dizerken izlemesi gereken yol hangisidir?**",
["Kartları atom numarasına göre sıralayıp benzer özellikteki elementler alt alta gelecek biçimde yeni satıra geçmek",
 "Kartları atom numarasına göre sıralayıp her satıra eşit sayıda kart gelecek biçimde yeni satıra geçmek",
 "Kartları oda koşullarındaki hâllerine göre katı, sıvı ve gaz olarak üç sütunda toplamak",
 "Kartları atom numarasına göre büyükten küçüğe doğru tek bir uzun satır hâlinde dizmek"],
[None,"Periyotların uzunlukları farklıdır; her satıra eşit sayıda kart koymak benzer elementleri alt alta getirmez.",
 "Yalnızca hâle göre yapılan gruplama atom numarası sırasını bozar ve tabloya benzemez.",
 "Tek satırlık bir dizi, benzer özellikteki elementleri alt alta getirmez; grup oluşmaz."],
"Günümüz periyodik tablosunda elementler artan atom numarasına göre dizilir. Benzer özellikteki elementler aynı sütuna gelecek biçimde yeni satıra geçilir; böylece sütunlar grupları, satırlar periyotları oluşturur. Çizimde de aynı renkteki kartlar alt alta gelmiş, en üst satırda yalnızca iki kart kalmıştır. B seçeneği periyotların hep aynı uzunlukta olduğunu sanan öğrencinin seçimidir.","P03")
# 4
GEM["P04"]=("""Three panels side by side, frames from an educational chemistry video, each showing the same glass trough of water seen from the side with a transparent safety screen in front; a few drops of indicator make the water pale. Panel 1: a small piece of soft silvery metal floats and fizzes gently, a few small bubbles. Panel 2: an equal-sized piece of metal has melted into a shiny ball that darts quickly across the water surface with many bubbles and a little white fume. Panel 3: an equal-sized piece of metal reacts violently, bursting into a small lilac-purple flame with sparks while skimming the surface. No people, no text, no numbers.""",["Lityum","Sodyum","Potasyum"])
q("deney_yorumlama","görselli","orta",
"Fen öğretmeni Kadir Bey, 1A grubundaki lityum, sodyum ve potasyumun suyla tepkimesini gösteren bir eğitim videosundan kareler gösteriyor. Videoda üç metalin eşit büyüklükteki parçaları aynı sıcaklıktaki suya bırakılmıştır.\n\n**Videodaki gözlemlerden çıkarılabilecek en uygun sonuç hangisidir?**",
["Aynı gruptaki bu elementler suyla benzer biçimde tepkime verir, ancak tepkimenin şiddeti farklıdır.",
 "Aynı gruptaki bu elementlerin suyla davranışları birbirine hiç benzemez; her biri farklı tepkime verir.",
 "Üç elementten yalnızca potasyum suyla tepkime verir; diğer ikisi suda değişmeden kalır.",
 "Bu elementler aynı periyotta bulundukları için suyla benzer biçimde tepkime verir."],
[None,"Üç metal de suyla tepkime verip gaz kabarcıkları oluşturmuştur; davranışları benzerdir.",
 "Lityum ve sodyumun çevresinde de kabarcıklar oluşmuştur; ikisi de tepkime vermiştir.",
 "Lityum 2., sodyum 3., potasyum 4. periyottadır; benzerliğin nedeni aynı grupta olmalarıdır."],
"Üç karede de metal suyla tepkime vermiş ve gaz kabarcıkları oluşmuştur; bu, aynı gruptaki elementlerin kimyasal özelliklerinin benzer olduğunu gösterir. Tepkimenin şiddeti ise lityumdan potasyuma doğru artmıştır. D seçeneği grup ile periyodu karıştırır; bu üç element farklı periyotlarda, aynı gruptadır.","P04")
# 5
CIZ["P05"]=tabloG(["Özellik","Mendeleyev'in tahmini (1871)","Bulunan germanyum (1886)"],
 [["Atom kütlesi","yaklaşık 72","72,6"],["Yoğunluk (g/cm³)","yaklaşık 5,5","5,35"],["Rengi","koyu gri","grimsi beyaz"],["Su ile davranışı","suda çözünmez","suda çözünmez"]],gen=(6,2.4),fs=9.5,n=24)
q("hipotez_sinama","tablolu","zor",
"Mendeleyev 1871'de tablosunda silisyumun altında boş bir yer bırakmış ve buraya ait olduğunu düşündüğü, henüz bilinmeyen elemente \"ekasilisyum\" adını vermişti. Bu elementin özelliklerini komşu elementlere bakarak tahmin etmişti. 1886'da germanyum keşfedildi.\n\n**Çizelgedeki veriler Mendeleyev'in hangi düşüncesini destekler?**",
["Tablodaki boşlukların henüz bulunmamış elementlere ait olduğu ve özelliklerinin önceden tahmin edilebileceği",
 "Elementlerin atom kütlesine göre değil, atom numarasına göre sıralanması gerektiği",
 "Kendi döneminde bütün elementlerin bulunmuş olduğu ve tablonun tamamlandığı",
 "Aynı periyottaki elementlerin kimyasal özelliklerinin birbirine benzediği"],
[None,"Atom numarasına göre sıralama Moseley'in (1913) katkısıdır; çizelge bunu sınamaz.",
 "Germanyumun sonradan keşfedilmesi, Mendeleyev'in döneminde bütün elementlerin bilinmediğini gösterir.",
 "Çizelge tek bir elementin tahmin edilen ve ölçülen özelliklerini karşılaştırır; periyot benzerliğiyle ilgili değildir."],
"Mendeleyev boş bıraktığı yerin keşfedilmemiş bir elemente ait olduğunu düşünmüş ve özelliklerini aynı gruptaki komşu elementlerden tahmin etmişti. Germanyumun ölçülen atom kütlesi ve yoğunluğu tahminlere çok yakın çıkmış, renk dışındaki özellikler de büyük ölçüde örtüşmüştür. Bu sonuç, tablodaki düzenin bilinmeyen elementlerin özelliklerini öngörmeye imkân verdiği düşüncesini destekler.","P05")
# 6
q("varsayim","bağlam","zor",
"Tellürün atom numarası 52, atom kütlesi 127,6; iyotun atom numarası 53, atom kütlesi 126,9'dur. Tellür özellikleri bakımından oksijen, kükürt ve selenyuma; iyot ise flor, klor ve broma benzer. Fen kulübünde Doğa, \"Periyodik tablo hâlâ yalnızca atom kütlesine göre düzenlenseydi ne olurdu?\" diye soruyor.\n\n**Elementler yalnızca artan atom kütlesine göre sıralansaydı tellür ile iyot için ne olurdu?**",
["İyot tellürden önce yerleşir, iki element benzer özellik gösterdikleri elementlerin gruplarından ayrılırdı.",
 "İki elementin yeri değişmezdi; çünkü atom kütleleri birbirine çok yakın olduğu için sıra bozulmazdı.",
 "Tellür iyottan önce yerleşir, iki element de benzer özellik gösterdikleri gruplarda kalırdı.",
 "Atom kütleleri birbirine çok yakın olduğu için iki element tablodaki aynı hücreye yerleştirilirdi."],
[None,"Atom kütlesine göre sıralamada daha hafif olan iyot öne geçer; yerleri değişir.",
 "Tellürün atom kütlesi iyotunkinden büyüktür; kütleye göre sıralamada tellür sonra gelir.",
 "Periyodik tabloda her hücrede yalnızca bir element bulunur."],
"İyotun atom kütlesi tellürünkinden küçük olduğu için yalnızca kütleye göre yapılan bir sıralamada iyot tellürden önce gelir. Bu durumda iyot oksijen ve kükürdün grubuna, tellür ise flor ve klorun grubuna düşer; benzer özellikteki elementler aynı sütunda toplanamaz. Mendeleyev bu iki elementin sırasını özelliklerine bakarak değiştirmişti; Moseley'in atom numarasına göre sıralaması bu sorunu kendiliğinden çözmüştür.")
# 7
CIZ["P07"]=tabloG(["Element","Atom numarası","Periyot","Grup"],
 [["Lityum","3","2","1A"],["Neon","10","3","8A"],["Magnezyum","12","3","2A"],["Klor","17","3","7A"],["Kalsiyum","20","4","2A"]],gen=(5.2,2.5))
q("hata_bulma","tablolu","kolay",
"Burcu, ödevi için ilk 20 elementten bazılarının periyodik tablodaki yerlerini bir çizelgeye yazıyor. Öğretmeni çizelgedeki satırlardan birinde hata olduğunu söylüyor.\n\n**Çizelgedeki hatalı satır ve doğrusu hangisidir?**",
["Neon; 3. periyotta değil, 2. periyottadır.",
 "Magnezyum; 3. periyotta değil, 2. periyottadır.",
 "Klor; 7A grubunda değil, 6A grubundadır.",
 "Kalsiyum; 4. periyotta değil, 3. periyottadır."],
[None,"Magnezyum (12) 3. periyodun ikinci elementidir; satır doğrudur.",
 "Klor (17) 3. periyodun yedinci elementidir ve 7A grubundadır; satır doğrudur.",
 "3. periyot 18 numaralı argonla biter; kalsiyum (20) 4. periyottadır."],
"1. periyotta 2, 2. periyotta 8 element vardır; bu yüzden 2. periyot atom numarası 3 olan lityumla başlar, 10 olan neonla biter. Neon 2. periyodun son elementi olup 8A grubundadır; çizelgede periyodunun 3 yazılması hatalıdır. Diğer satırlar doğrudur: magnezyum ve klor 3. periyotta, kalsiyum 4. periyottadır.","P07")
# 8
CIZ["P08"]=iskelet(sutun_renk={17:"#fff59d"},satir_renk={3:"#bbdefb"},renkli={(3,17):"#c5e1a5"})
q("gorus_degerlendirme","görselli","orta",
"Periyodik tablo iskeletinde bir sütun sarıya, bir satır maviye boyanmış; ikisinin kesiştiği hücre yeşil görünüyor. Öğrenciler boyalı bölümler hakkında görüş bildiriyor.\nArda: \"Sarı sütundaki elementlerin kimyasal özellikleri birbirine benzer.\"\nZehra: \"Mavi satırdaki elementlerin atom numaraları soldan sağa birer birer artar.\"\nOkan: \"Mavi satırdaki elementlerin kimyasal özellikleri birbirine benzer.\"\n\n**İskeletle ilgili hangi öğrencilerin görüşü doğrudur?**",
["Arda ve Zehra","Yalnız Arda","Zehra ve Okan","Arda ve Okan"],
[None,"Zehra'nın görüşü de doğrudur; bir periyotta soldan sağa atom numarası birer artar.",
 "Okan'ın görüşü yanlıştır; benzer kimyasal özellik aynı periyotta değil, aynı grupta görülür.",
 "Okan periyot ile grubun özelliklerini karıştırmıştır."],
"Sarı sütun bir gruptur; aynı gruptaki elementlerin kimyasal özellikleri birbirine benzer, Arda haklıdır. Mavi satır 3. periyottur; bir periyotta soldan sağa gidildikçe atom numarası birer birer artar, Zehra da haklıdır. Aynı periyottaki elementlerin kimyasal özellikleri ise birbirinden farklıdır; Okan'ın görüşü yanlıştır.","P08")
# 9
GEM["P09"]=("""A tidy supermarket shelf unit seen straight from the front. The unit has four tall vertical sections side by side and five horizontal shelf levels. Each vertical section holds only one kind of product stacked from top to bottom: section 1 only milk cartons and yoghurt pots, section 2 only bottles of cleaning products, section 3 only bags of dry beans and lentils, section 4 only boxes of tea. On every shelf level, the products get larger from left to right is NOT shown; keep the focus on the vertical sections. No brand names, no text, no price tags, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Bir marketin reyon sorumlusu Ali Bey, rafları çizimdeki gibi düzenliyor. Bunu gören öğrencisi, \"Bu raflar periyodik tabloya benziyor.\" diyor.\n\n**Çizimdeki rafların dikey bölümleri, periyodik tablodaki hangi kavrama benzetilebilir ve neden?**",
["Gruba; çünkü her dikey bölümde benzer özellikteki ürünler üst üste dizilmiştir.",
 "Periyoda; çünkü her dikey bölümde benzer özellikteki ürünler üst üste dizilmiştir.",
 "Gruba; çünkü her dikey bölümdeki ürünler büyükten küçüğe doğru sıralanmıştır.",
 "Periyoda; çünkü her dikey bölümde farklı türden ürünler bir arada bulunur."],
[None,"Periyotlar yatay sıralardır; benzer özellikteki elementlerin üst üste dizildiği dikey sütunlar gruptur.",
 "Benzetmenin temeli büyüklük sırası değil, ürünlerin aynı türden olmasıdır.",
 "Çizimde her dikey bölümde yalnızca tek tür ürün vardır; ayrıca dikey bölümler periyot değildir."],
"Çizimdeki her dikey bölümde yalnızca bir tür ürün üst üste dizilmiştir. Periyodik tabloda da benzer kimyasal özellikteki elementler aynı dikey sütunda yer alır ve bu sütunlara grup denir. B seçeneği gerekçeyi doğru kurup kavramı karıştırır; periyot yatay sıraların adıdır.","P09")
# 10
CIZ["P10"]=kartlar([("K","Mendeleyev, elementleri artan atom kütlesine göre dizen ve boşluklar bırakan tablosunu yayımlar."),
 ("L","Döbereiner, benzer özellikteki elementleri üçlü gruplar hâlinde inceler."),
 ("M","Moseley, elementlerin atom numarasına göre sıralanması gerektiğini gösterir."),
 ("N","Argon ve helyum gibi soy gazlar keşfedilir ve tabloya yeni bir grup olarak eklenir.")],n=30,renk=("#ede7f6","#5e35b1"))
q("surec_siralama","görselli","orta",
"Ders başında öğretmen Levent Bey, periyodik sistemin gelişimini anlatan dört kartı karışık sırayla tahtaya asıyor ve öğrencilerden kartları olayların oluş sırasına koymalarını istiyor.\n\n**Kartlardaki olayların eskiden yeniye doğru sıralanışı hangisidir?**",
["L, K, N, M","K, L, N, M","L, K, M, N","L, N, K, M"],
[None,"Döbereiner'in üçlüleri (1829), Mendeleyev'in tablosundan (1869) önce gelir.",
 "Soy gazlar 1890'larda bulunmuştur; Moseley'in çalışması (1913) bundan sonradır.",
 "Mendeleyev'in tablosunda soy gazlar yoktu; soy gazlar tablodan sonra keşfedilip eklenmiştir."],
"Döbereiner 1829'da benzer özellikteki elementleri üçlüler hâlinde incelemiştir (L). Mendeleyev 1869'da elementleri artan atom kütlesine göre dizen tablosunu yayımlamıştır (K). 1890'larda soy gazlar keşfedilmiş ve tabloya yeni bir grup olarak eklenmiştir (N). 1913'te Moseley atom numarasına göre sıralamanın gerektiğini göstermiştir (M).","P10",sira=True,dogru="L, K, N, M")
# 11
CIZ["P11"]=cubukG(["1.","2.","3.","4.","5.","6.","7."],[2,8,8,18,18,32,32],"Periyottaki element sayısı",renk="#7e57c2",ylim=(0,36),xl="Periyot",gen=(5.2,3))
q("grafik_yorumlama","grafikli","kolay",
"Bir kimya dergisinde, günümüz periyodik tablosunun her periyodunda kaç element bulunduğunu gösteren bir grafik yayımlanıyor.\n\n**Grafikteki verilere göre aşağıdakilerden hangisi doğrudur?**",
["Periyotların uzunlukları farklıdır; ilk üç periyotta toplam 18 element bulunur.",
 "Periyotların uzunlukları aynıdır; her periyotta 18 element bulunur.",
 "Periyotların uzunlukları farklıdır; ilk üç periyotta toplam 26 element bulunur.",
 "Periyotların uzunlukları farklıdır; en kısa periyot 2. periyottur."],
[None,"Grafikte periyotların element sayıları 2'den 32'ye kadar değişmektedir.",
 "26, ilk üç periyodun değil 1., 2. periyot ile 4. periyodun toplamıdır; ilk üç periyotta 2 + 8 + 8 = 18 element vardır.",
 "En kısa periyot yalnızca 2 element içeren 1. periyottur."],
"Grafiğe göre 1. periyotta 2, 2. ve 3. periyotta 8'er, 4. ve 5. periyotta 18'er, 6. ve 7. periyotta 32'şer element vardır. Periyotların uzunlukları bu yüzden farklıdır. İlk üç periyottaki elementlerin toplamı 2 + 8 + 8 = 18'dir.","P11")
# 12
CIZ["P12"]=iskelet(dolu={(3,2):"Mg"},isaret={(4,2):"K",(3,13):"L",(4,3):"M",(2,1):"N"})
q("karar_tercih","görselli","kolay",
"Bir fen projesinde magnezyumun kimyasal davranışını incelemek isteyen Utku, magnezyum yerine benzer kimyasal özellik gösteren bir elementle de çalışmak istiyor. Öğretmeni, periyodik tablo iskeletinde işaretli dört elementten birini seçmesini söylüyor.\n\n**Utku'nun iskeletteki elementlerden hangisini seçmesi uygun olur?**",
["K","L","M","N"],
[None,"L, magnezyumla aynı periyottadır; aynı periyottaki elementlerin özellikleri farklıdır.",
 "M, magnezyumla aynı grupta değildir; farklı bir sütunda yer alır.",
 "N, 1. sütunda yer alır; magnezyumla aynı grupta değildir."],
"Benzer kimyasal özellik gösteren elementler periyodik tabloda aynı grupta, yani aynı dikey sütunda yer alır. İskelette magnezyumun hemen altındaki K elementi magnezyumla aynı gruptadır. L magnezyumla aynı periyottadır, ancak aynı periyottaki elementlerin kimyasal özellikleri birbirinden farklıdır.","P12",sira=True,dogru="K")
# 13
CIZ["P13"]=iskelet(num="ikisi")
q("olumsuz_kok","görselli","orta",
"Bir kimya öğretmeni, sütunlarının üzerinde hem 1-18 numaralandırması hem de A-B adlandırması bulunan periyodik tablo iskeletini sınıfa dağıtıyor ve öğrencilerden iskeleti incelemelerini istiyor.\n\n**İskeletle ilgili aşağıdaki ifadelerden hangisi <u>yanlıştır</u>?**",
["Her periyotta aynı sayıda element bulunur.",
 "Tabloda 7 periyot ve 18 sütun bulunur.",
 "1. periyotta yalnızca iki element vardır.",
 "8B grubu üç sütundan oluşur."],
[None,"İskelette 7 yatay sıra ve 1'den 18'e kadar numaralanmış sütun vardır; ifade doğrudur.",
 "İskeletin ilk satırında yalnızca iki hücre vardır; ifade doğrudur.",
 "8, 9 ve 10 numaralı sütunların üçü de 8B olarak adlandırılmıştır; ifade doğrudur."],
"İskelette 7 periyot ve 18 sütun bulunur; 1. periyotta iki hücre vardır. 8, 9 ve 10 numaralı sütunların üzerinde 8B yazdığı için 8B grubu üç sütundan oluşur. Periyotların uzunlukları ise farklıdır: 1. periyot 2, 2. ve 3. periyot 8'er element içerir. Bu yüzden \"her periyotta aynı sayıda element bulunur\" ifadesi yanlıştır.","P13")
# 14
q("oncullu_cikarim","öncüllü","zor",
"Bir sınav etkinliğinde atom numaraları verilen X, Y ve Z elementleri hakkında yargılar yazılması isteniyor. X'in atom numarası 3, Y'ninki 11, Z'ninki 10'dur.\n\nI. X ile Y aynı gruptadır.\nII. X ile Z aynı periyottadır.\nIII. Y ile Z aynı periyottadır.\n\n**Atom numaralarına göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; 3 ile 10 arasındaki elementlerin hepsi 2. periyottadır.",None,"III yanlıştır; Z (10) 2. periyodun son elementi, Y (11) 3. periyodun ilk elementidir.","I de doğrudur; 3 ve 11 numaralı elementler 2. ve 3. periyodun ilk elementleridir."],
"1. periyotta 2 element bulunduğu için 2. periyot 3 ile başlar, 10 ile biter; 3. periyot 11 ile başlar. X (3) ve Y (11) bulundukları periyotların ilk elementleridir ve aynı grupta (1A) yer alır, I doğrudur. X ve Z (10) 2. periyottadır, II doğrudur. Z 2. periyotta, Y 3. periyotta olduğu için III yanlıştır.",None,sira=True,dogru="I ve II")
# 15
q("dy_dizisi","bağlam","kolay",
"Fizik ve kimya kulübünün panosunda periyodik sistemin gelişimiyle ilgili üç ifade asılı. Kulüp üyesi Melek, ifadeleri doğru (D) ya da yanlış (Y) olarak değerlendiriyor.\nI. Mendeleyev elementleri artan atom numarasına göre dizmiştir.\nII. Günümüz periyodik tablosunda elementler artan atom numarasına göre dizilir.\nIII. Mendeleyev, tablosunda henüz bulunmamış elementler için boşluklar bırakmıştır.\n\n**Panodaki ifadeleri doğru değerlendiren Melek hangi sıralamayı elde eder?**",
["Y, D, D","D, D, D","Y, D, Y","D, Y, D"],
[None,"I yanlıştır; Mendeleyev atom kütlesini kullanmıştır, atom numarası Moseley'in katkısıdır.",
 "III doğrudur; Mendeleyev boşluklar bırakıp bu yerlere gelecek elementlerin özelliklerini tahmin etmiştir.",
 "I ve II ters değerlendirilmiştir; atom numarası ölçütü günümüz tablosuna aittir."],
"Mendeleyev 1869'daki tablosunda elementleri artan atom kütlesine göre dizmiştir; I yanlıştır. Günümüz tablosu Moseley'in çalışmasından sonra artan atom numarasına göre düzenlenir; II doğrudur. Mendeleyev bilinmeyen elementler için boşluklar bırakmış ve bunların özelliklerini tahmin etmiştir; III doğrudur.",None,sira=True,dogru="Y, D, D")
# 16
CIZ["P16"]=agac("Periyodik tabloda dikey sütunlara grup denir.",
 "Aynı periyottaki elementlerin kimyasal özellikleri benzerdir.",
 "Periyodik tabloda 7 periyot bulunur.",fs=9)
q("dallanmis_agac","görselli","zor",
"Sınav öncesi tekrar yapan Ozan, öğretmeninin hazırladığı tanılayıcı dallanmış ağaçta ilk ifadeden başlıyor; ifadeyi doğru bulursa D, yanlış bulursa Y okunu izliyor. Ozan ilk ifadeyi doğru, ulaştığı ikinci ifadeyi de doğru olarak değerlendiriyor.\n\n**Ozan'ın ulaştığı çıkış ve değerlendirmesi için hangisi doğrudur?**",
["1. çıkışa ulaşır; ikinci değerlendirmesi hatalıdır.",
 "1. çıkışa ulaşır; iki değerlendirmesi de doğrudur.",
 "2. çıkışa ulaşır; iki değerlendirmesi de doğrudur.",
 "3. çıkışa ulaşır; ilk değerlendirmesi hatalıdır."],
[None,"Aynı periyottaki elementlerin özellikleri benzer değildir; ikinci değerlendirme hatalıdır.",
 "Doğru değerlendiren öğrenci ikinci ifadede Y okunu izleyip 2. çıkışa ulaşır; Ozan ise D okunu izlemiştir.",
 "Ozan ilk ifadeyi doğru bulduğu için üst dala geçmiştir; ilk ifade gerçekten doğrudur."],
"İlk ifade doğrudur; dikey sütunlar gruptur ve Ozan D okuyla üst daldaki ikinci ifadeye geçer. İkinci ifadeyi de doğru bulup D okunu izlediği için 1. çıkışa ulaşır. Oysa aynı periyottaki elementlerin kimyasal özellikleri birbirinden farklıdır; benzerlik aynı grupta görülür. Bu yüzden Ozan'ın ikinci değerlendirmesi hatalıdır; doğru yol 2. çıkışa çıkar.","P16",sira=True,dogru="1. çıkışa ulaşır; ikinci değerlendirmesi hatalıdır.")
# 17
q("deney_tasarimi","uzun şıklı","zor",
"Bir fen öğretmeni, öğrencilerinin \"aynı gruptaki elementlerin kimyasal özellikleri benzerdir\" sonucuna kendileri ulaşmasını istiyor. Elinde ilk 20 elementin bilgi kartları var; kartlarda atom numarası, oda koşullarındaki hâl ve elementin suyla ya da başka maddelerle tepkime verme durumu yazılıdır.\n\n**Öğretmenin bu amaca en uygun etkinlik planı hangisidir?**",
["Öğrencilere önce kartları atom numarasına göre periyodik tablodaki yerlerine dizdirmek, ardından her sütundaki ve her satırdaki elementlerin tepkime bilgilerini karşılaştırıp hangisinde benzerlik olduğunu yazdırmak",
 "Öğrencilere kartları atom numarasına göre periyodik tablodaki yerlerine dizdirmek, ardından yalnızca her satırdaki elementlerin tepkime bilgilerini karşılaştırıp benzerlikleri yazdırmak",
 "Öğrencilere \"aynı gruptaki elementler benzerdir\" bilgisini önce söyleyip ardından kartları atom numarası sırasıyla tek bir uzun satır hâlinde dizdirmek",
 "Öğrencilere kartları oda koşullarındaki hâllerine göre üç kümeye ayırtmak ve her kümedeki elementlerin atom numaralarını küçükten büyüğe sıralatmak"],
[None,"Yalnız satırlar karşılaştırılırsa grupların benzerliği fark edilemez; sütunlar da incelenmelidir.",
 "Sonucu baştan söylemek, öğrencilerin kendilerinin ulaşması amacına uymaz; tek satırlık dizi de grup oluşturmaz.",
 "Hâle göre gruplama periyodik tablonun düzenini oluşturmaz ve grup benzerliğini göstermez."],
"Öğrencilerin sonuca kendilerinin ulaşması için önce elementleri periyodik tablodaki yerlerine dizmeleri gerekir. Ardından hem sütunlardaki hem satırlardaki elementlerin tepkime bilgilerini karşılaştırırlarsa benzerliğin sütunlarda (gruplarda) görüldüğünü, satırlarda (periyotlarda) görülmediğini kendileri fark eder. B seçeneği yalnız satırlara baktırdığı için karşılaştırma yapma imkânı vermez.")
# 18
CIZ["P18"]=tabloG(["Benzer elementler","Atom kütleleri","İlk ile sonuncunun ortalaması"],
 [["Lityum, sodyum, potasyum","7 – 23 – 39","23"],["Kalsiyum, stronsiyum, baryum","40 – 88 – 137","88,5"],["Klor, brom, iyot","35,5 – 80 – 127","81,25"]],gen=(6,1.9),fs=9.5,n=26)
q("deney_yorumlama","tablolu","kolay",
"Alman kimyacı Döbereiner 1829'da, kimyasal özellikleri birbirine benzeyen elementleri üçerli gruplar hâlinde incelemiştir. Döbereiner'in incelediği üçlülerden bazılarının günümüzdeki atom kütleleri çizelgede verilmiştir.\n\n**Çizelgedeki verilerden çıkarılabilecek sonuç hangisidir?**",
["Her üçlüde ortadaki elementin atom kütlesi, diğer ikisinin ortalamasına çok yakındır.",
 "Her üçlüde ortadaki elementin atom kütlesi, diğer iki elementinkinden küçüktür.",
 "Üçlülerdeki elementlerin atom kütleleri birbirine eşittir.",
 "Her üçlüde en hafif elementin atom kütlesi en ağır elementinkinin yarısıdır."],
[None,"Ortadaki elementin atom kütlesi ilk elementinkinden büyük, sonuncununkinden küçüktür.",
 "Çizelgedeki atom kütleleri birbirinden çok farklıdır.",
 "Örneğin lityum (7) potasyumun (39) yarısı değildir."],
"Lityum ile potasyumun atom kütlelerinin ortalaması 23'tür ve sodyumunkine eşittir. Kalsiyum ile baryumun ortalaması 88,5, stronsiyumunki 88; klor ile iyotun ortalaması 81,25, bromunki 80'dir. Her üçlüde ortadaki elementin atom kütlesi diğer ikisinin ortalamasına çok yakındır. Döbereiner'in bu çalışması, benzer elementler arasında bir düzen arayan ilk girişimlerden biridir.","P18")
# 19
GEM["P19"]=("""Two panels side by side, school science laboratory, side view, simple realistic style. Panel 1: a teacher wearing safety goggles holds a burning wooden splint near the mouth of an upturned test tube; at the mouth of the tube there is a small bright flash and a small burst, showing the gas inside catches fire with a pop. Panel 2: the same teacher holds a burning splint near the open neck of a party balloon that is slowly letting its gas out; the flame is unaffected and nothing happens to the gas. No text, no numbers, no labels.""",["Hidrojen","Helyum"])
q("neden_sonuc","görselli","kolay",
"Bir oyuncakçı, uçan balonları neden hidrojenle değil helyumla doldurduğunu soran müşterisine fen öğretmeninin derste yaptığı gösterimin çizimlerini gösteriyor. Hidrojen 1A grubunda, helyum ise 8A grubunda yer alır.\n\n**Çizimlere göre balonların helyumla doldurulmasının nedeni hangisidir?**",
["Helyumun bulunduğu gruptaki elementler başka maddelerle kolayca tepkime vermez; helyum alev alıp yanmaz.",
 "Helyum hidrojenle aynı grupta olduğu için onunla aynı kimyasal özellikleri gösterir; ikisi de güvenlidir.",
 "Helyum 1. periyotta, hidrojen ise 2. periyotta bulunduğu için helyum daha güvenli bir gazdır.",
 "Helyumun atom numarası hidrojeninkinden büyük olduğu için helyum havadan daha hafiftir."],
[None,"Hidrojen 1A, helyum 8A grubundadır; farklı gruplarda oldukları için özellikleri de farklıdır.",
 "Hidrojen ve helyumun ikisi de 1. periyottadır.",
 "Balonun yükselmesi atom numarasıyla açıklanmaz; soru güvenlik nedenini sormaktadır."],
"Çizimlerde hidrojen alevle küçük bir patlama oluşturarak yanmış, helyum ise alevle hiçbir tepkime vermemiştir. Helyum, başka maddelerle kolayca tepkime vermeyen 8A grubu elementlerindendir; bu yüzden balonlarda güvenle kullanılır. Hidrojen ve helyum aynı periyotta ama farklı gruplarda olduğu için kimyasal özellikleri farklıdır.","P19")
# 20
CIZ["P20"]=tabloG(["Element çifti","Atom numaraları","Numaralar arasındaki fark","Kimyasal özellikleri"],
 [["Lityum – sodyum","3 ve 11","8","benzer"],["Flor – klor","9 ve 17","8","benzer"],["Klor – brom","17 ve 35","18","benzer"],["Potasyum – rubidyum","19 ve 37","18","benzer"]],gen=(6,2.2),fs=9.5,n=16)
q("hipotez_sinama","tablolu","zor",
"Ahmet, \"Atom numaraları arasında her zaman 8 fark bulunan elementlerin kimyasal özellikleri benzerdir.\" hipotezini kuruyor. Hipotezini sınamak için kütüphaneden bazı element çiftlerinin bilgilerini topluyor.\n\n**Çizelgedeki bilgiler Ahmet'in hipotezi için ne gösterir?**",
["Hipotezle uyumlu örnekler olsa da benzer özellikteki bazı elementlerin numaraları arasında 18 fark olduğu için hipotez her durumda geçerli değildir.",
 "Çizelgedeki bütün çiftlerin özellikleri benzer olduğu için hipotez her durumda geçerlidir.",
 "Numaraları arasında 18 fark bulunan çiftlerin özellikleri benzer olduğu için hipotez tamamen doğrulanmıştır.",
 "Çizelgedeki çiftler farklı periyotlarda bulunduğu için hipotez hakkında bilgi vermez."],
[None,"Klor–brom ve potasyum–rubidyum çiftlerinde fark 8 değil 18'dir; hipotez bu çiftleri açıklayamaz.",
 "18 farkın görülmesi hipotezi doğrulamaz, aksine \"her zaman 8\" ifadesini çürütür.",
 "Aynı gruptaki elementler zaten farklı periyotlardadır; çizelge hipotezi sınamaya uygundur."],
"İlk iki çiftte numaralar arasındaki fark 8'dir ve özellikler benzerdir; bu çiftler hipotezle uyumludur. Ancak klor–brom ve potasyum–rubidyum çiftlerinde fark 18 olduğu hâlde özellikler yine benzerdir. Bunun nedeni 4. ve 5. periyotların 18 element içermesidir. Bu yüzden \"her zaman 8 fark\" hipotezi yalnızca ilk periyotlar için geçerlidir.","P20")
# 21
CIZ["P21"]=iskelet(dolu={(7,18):"118"},kalin={(7,18)})
q("varsayim","görselli","zor",
"Günümüz periyodik tablosu 7. periyodun son hücresindeki 118 numaralı elementle tamamlanmıştır. Bir bilim kurgu öyküsünde bilim insanları, atom numarası 119 olan yeni bir element elde ediyor.\n\n**Bu element gerçekten elde edilseydi iskelette nereye yerleştirilirdi?**",
["Yeni bir 8. periyot açılır ve bu periyodun 1. grubuna yerleşirdi.",
 "7. periyodun sonuna 19. sütun olarak eklenirdi.",
 "Yeni bir 8. periyot açılır ve bu periyodun 18. grubuna yerleşirdi.",
 "7. periyotta 118'in yanındaki hücreyle aynı hücreye yerleşirdi."],
[None,"Tabloda 18 sütun vardır; periyot dolunca yeni sütun açılmaz, yeni periyoda geçilir.",
 "Yeni periyot soldan, 1. gruptan başlar; 18. grup periyodun son hücresidir.",
 "Her hücrede yalnızca bir element bulunur."],
"Periyodik tabloda elementler artan atom numarasına göre dizilir ve bir periyot son hücreye (18. gruba) ulaşınca bir alt satırda yeni periyoda geçilir. Her periyot 1. grupla başladığı için 119 numaralı element 8. periyodun 1. grubuna yerleşirdi. Örneğin 18 numaralı argondan sonra gelen 19 numaralı potasyum da 4. periyodun 1. grubundadır.","P21")
# 22
q("gorus_degerlendirme","bağlam","orta",
"Fen dersinde \"Bu tabloya neden periyodik tablo denir?\" sorusu tartışılıyor.\nBerk: \"Elementler artan atom numarasına göre dizildiğinde benzer özellikler belirli aralıklarla tekrarlanır.\"\nDuru: \"Tablodaki her satıra periyot dendiği için bu adı almıştır; benzerliklerle ilgisi yoktur.\"\nTuna: \"Lityum, sodyum ve potasyum gibi benzer elementler belirli aralıklarla ortaya çıkıp alt alta gelir.\"\n\n**Tartışmada hangi öğrencilerin açıklaması doğrudur?**",
["Berk ve Tuna","Yalnız Berk","Duru ve Tuna","Berk ve Duru"],
[None,"Tuna'nın açıklaması da doğrudur; tekrarlanan benzerliğe uygun bir örnek vermiştir.",
 "Duru'nun açıklaması yanlıştır; ad, özelliklerin belirli aralıklarla tekrarlanmasından gelir.",
 "Duru adın kaynağını yalnızca satırların adına bağlamış, tekrarlanan benzerliği görmezden gelmiştir."],
"\"Periyodik\" sözcüğü belirli aralıklarla tekrarlanan anlamına gelir. Elementler artan atom numarasına göre dizildiğinde benzer özellikler belirli aralıklarla yeniden ortaya çıkar; Berk haklıdır. Tuna da lityum, sodyum ve potasyumun bu tekrarlanma sayesinde alt alta geldiğini doğru örneklemiştir. Duru ise tablonun adını yalnızca satırların adına bağlayıp asıl nedeni gözden kaçırmıştır.")
# 23
CIZ["P23"]=cizgiG(list(range(3,19)),[[181,1287,2076,3550,-210,-218,-220,-249,98,650,660,1414,44,115,-101,-189]],[""],"Atom numarası","Erime noktası (°C, yaklaşık)",ylim=(-400,3900),xt=list(range(3,19)),gen=(5.6,3.1))
q("grafik_yorumlama","grafikli","zor",
"Bir üniversite öğrencisi, 2. ve 3. periyottaki elementlerin erime noktalarını atom numarasına göre grafiğe aktarıyor. Grafikte 3-10 arası 2. periyodu, 11-18 arası 3. periyodu gösterir.\n\n**Grafikteki değişim için aşağıdakilerden hangisi söylenebilir?**",
["İki periyotta erime noktaları benzer bir düzenle değişir; her periyodun en düşük değeri son elementtedir.",
 "Atom numarası arttıkça erime noktası düzenli olarak artar; en yüksek değer son elementtedir.",
 "Aynı periyottaki elementlerin erime noktaları birbirine eşit ya da çok yakındır.",
 "İki periyotta da en yüksek erime noktası periyodun ilk elementindedir."],
[None,"Erime noktası sürekli artmaz; her periyotta önce artıp sonra azalır.",
 "Aynı periyotta erime noktaları −249 °C ile 3550 °C arasında çok farklıdır.",
 "En yüksek değerler periyodun ortasındaki 6 ve 14 numaralı elementlerdedir."],
"Grafikte erime noktası her iki periyotta da periyodun başından ortasına doğru artmış, sonra azalmıştır; en düşük değerler periyotların son elementleri olan neon (10) ve argondadır (18). Bu benzer düzenin her periyotta tekrarlanması, özelliklerin belirli aralıklarla yinelendiğini, yani periyodikliği gösterir. B seçeneği grafiğin yalnızca ilk bölümüne bakan öğrencinin seçimidir.","P23")
# 24
CIZ["P24"]=elkart([("Li","Lityum",3,""),("Na","Sodyum",11,""),("Mg","Magnezyum",12,"")])
q("karsilastirma","görselli","kolay",
"Kimya kulübünde Nazlı, üç element kartını masaya koyuyor ve arkadaşlarından kartlardaki elementleri periyodik tablodaki yerlerine göre karşılaştırmalarını istiyor.\n\n**Kartlardaki elementlerle ilgili hangi karşılaştırma doğrudur?**",
["Lityum ile sodyum aynı grupta, sodyum ile magnezyum aynı periyottadır.",
 "Lityum ile sodyum aynı periyotta, sodyum ile magnezyum aynı gruptadır.",
 "Lityum ile magnezyum aynı grupta, sodyum ile magnezyum aynı periyottadır.",
 "Üç element de aynı periyotta bulunur; atom numaraları soldan sağa artar."],
[None,"Grup ile periyot ters kullanılmıştır; 3 ve 11 periyotlarının ilk elementleridir.",
 "Lityum 1A, magnezyum 2A grubundadır; aynı grupta değildirler.",
 "Lityum 2. periyotta, sodyum ve magnezyum 3. periyottadır."],
"1. periyotta 2, 2. periyotta 8 element olduğu için 2. periyot 3 ile, 3. periyot 11 ile başlar. Lityum (3) ve sodyum (11) periyotlarının ilk elementleridir ve aynı gruptadır (1A). Sodyum (11) ve magnezyum (12) ardışık atom numaralarına sahiptir ve aynı periyotta yan yana bulunur.","P24")
# 25
CIZ["P25"]=kartlar([("K","Benzer özellikteki elementler alt alta gelecek biçimde yeni satıra geçer."),
 ("L","Her elementin bilinen özelliklerini birer karta yazar."),
 ("M","Uygun element bulunamayan yerleri boş bırakıp bu yerlere gelecek elementlerin özelliklerini tahmin eder."),
 ("N","Kartları artan atom kütlesine göre sıralar.")],n=30,renk=("#e0f7fa","#00838f"))
q("surec_siralama","görselli","orta",
"Bir belgeselde Mendeleyev'in 1869'da tablosunu oluştururken izlediği yol canlandırılıyor. Belgeseli izleyen Gizem, aşamaları kartlara yazıyor ama kartları karıştırıyor.\n\n**Kartlardaki aşamaların doğru sıralanışı hangisidir?**",
["L, N, K, M","N, L, K, M","L, K, N, M","L, N, M, K"],
[None,"Kartları sıralayabilmek için önce elementlerin bilgileri kartlara yazılmalıdır.",
 "Benzer elementleri alt alta getirmek için önce kartların kütle sırasına konması gerekir.",
 "Boş yerler, benzer elementler alt alta dizilirken ortaya çıkar; M, K'den sonra gelir."],
"Mendeleyev önce bilinen elementlerin özelliklerini kartlara yazmıştır (L). Kartları artan atom kütlesine göre sıralamış (N), benzer özellikteki elementler alt alta gelecek biçimde yeni satıra geçmiştir (K). Bu sırada uygun element bulunamayan yerleri boş bırakmış ve buraya gelecek elementlerin özelliklerini tahmin etmiştir (M).","P25",sira=True,dogru="L, N, K, M")
# 26
q("olumsuz_kok","uzun şıklı","zor",
"Bir bilim tarihi sergisinde Mendeleyev'in 1869 tarihli tablosunun bir kopyası, günümüz periyodik tablosunun yanında sergileniyor. Sergi rehberi, iki tablonun benzer ve farklı yönlerini anlatan dört açıklama hazırlıyor.\n\n**Rehberin hazırladığı açıklamalardan hangisi <u>yanlıştır</u>?**",
["Mendeleyev'in tablosunda soy gazlar ayrı bir grup olarak yer alıyordu; günümüz tablosunda da bu grup en sağdaki sütundur.",
 "Mendeleyev elementleri artan atom kütlesine göre dizmişti; günümüz tablosunda ise elementler artan atom numarasına göre dizilir.",
 "İki tabloda da kimyasal özellikleri birbirine benzeyen elementler aynı sütunda, yani alt alta yer alır.",
 "Mendeleyev'in tablosunda bilinmeyen elementler için boşluklar vardı; bu boşlukların bir bölümü sonradan bulunan elementlerle dolmuştur."],
[None,"Mendeleyev atom kütlesini, günümüz tablosu atom numarasını kullanır; açıklama doğrudur.",
 "Benzer elementlerin alt alta dizilmesi iki tablonun ortak yönüdür; açıklama doğrudur.",
 "Galyum ve germanyum gibi elementler Mendeleyev'in bıraktığı boşlukları doldurmuştur; açıklama doğrudur."],
"Mendeleyev tablosunu 1869'da yayımladığında soy gazlar henüz bilinmiyordu; argon ve helyum gibi soy gazlar 1890'larda bulunmuş ve tabloya sonradan yeni bir grup olarak eklenmiştir. Bu yüzden A seçeneğindeki açıklama yanlıştır. Diğer açıklamalar, iki tablonun sıralama ölçütündeki farkı, benzer elementlerin alt alta dizilmesini ve boşlukların sonradan dolmasını doğru anlatır.")
# 27
CIZ["P27"]=tabloG(["Gaz","Periyodik tablodaki yeri","Başka maddelerle tepkime"],
 [["Hidrojen","1. periyot, 1A","kolay tepkime verir, yanıcıdır"],["Helyum","1. periyot, 8A","tepkime vermez"],["Oksijen","2. periyot, 6A","yanmaya yardım eder"],["Neon","2. periyot, 8A","tepkime vermez"]],gen=(6,2.3),fs=9.5,n=22)
q("karar_tercih","tablolu","orta",
"Bir fabrikada, havayla temas edince bozulan bir metalin saklanacağı kaba bir gaz doldurulacak. Laboratuvar teknisyeni Hülya Hanım'ın elinde çizelgedeki bilgiler var. Fabrikanın deposunda ise yalnızca oksijen ve 3. periyodun 8A grubunda bulunan argon gazı mevcut.\n\n**Hülya Hanım'ın seçmesi gereken gaz ve gerekçesi hangisidir?**",
["Argon; helyum ve neonla aynı grupta olduğu için onlar gibi başka maddelerle tepkime vermez.",
 "Oksijen; neonla aynı periyotta olduğu için onun gibi başka maddelerle tepkime vermez.",
 "Argon; hidrojenle aynı grupta olduğu için onun gibi başka maddelerle tepkime vermez.",
 "Oksijen; yanmaya yardım ettiği için metalin bozulmasını önler."],
[None,"Aynı periyottaki elementlerin özellikleri benzer değildir; oksijen yanmaya yardım eden etkin bir gazdır.",
 "Argon 8A, hidrojen 1A grubundadır; ayrıca hidrojen kolay tepkime veren bir gazdır.",
 "Yanmaya yardım eden oksijen metalle tepkime verip bozulmasını hızlandırır."],
"Çizelgeye göre 8A grubundaki helyum ve neon başka maddelerle tepkime vermez. Aynı gruptaki elementlerin kimyasal özellikleri benzer olduğu için 8A grubundaki argonun da tepkime vermemesi beklenir; metali korumak için uygun gaz argondur. B seçeneği aynı periyottaki elementlerin benzer olduğunu sanan öğrencinin seçimidir.","P27")
# 28
q("model_benzetme","bağlam","orta",
"Matematik öğretmeni İlker Bey, periyodik tabloyu bir aylık takvime benzetiyor: \"Takvimde aynı sütundaki günler haftanın aynı günüdür, tabloda da aynı sütundaki elementler benzer özellik gösterir. Takvimde günler soldan sağa birer artar, tabloda da atom numaraları öyle.\"\n\n**İlker Bey'in benzetmesinin periyodik tabloyla uyuşmayan yönü hangisidir?**",
["Takvimin her satırında 7 gün vardır; periyodik tabloda ise periyotların element sayıları farklıdır.",
 "Takvimde aynı sütundaki günler haftanın aynı günüdür; tabloda aynı sütundaki elementler benzer özellik gösterir.",
 "Takvimde günler soldan sağa birer birer artar; tabloda da atom numaraları soldan sağa birer birer artar.",
 "Takvimde günlerin yeri satır ve sütunla belirlenir; tabloda da elementin yeri periyot ve grupla belirlenir."],
[None,"Bu yön benzetmenin tabloyla uyuşan kısmıdır.",
 "Atom numaralarının bir periyotta birer artması benzetmenin uyuşan yönüdür.",
 "Elementin yerinin periyot ve grupla belirlenmesi benzetmeye uygundur."],
"Takvimin her satırı haftanın 7 gününü içerir ve satırlar eşit uzunluktadır. Periyodik tabloda ise 1. periyotta 2, 2. ve 3. periyotta 8, 4. ve 5. periyotta 18 element bulunur; periyotların uzunlukları farklıdır. Benzetmenin uyuşan yönleri; aynı sütundaki benzerlik, soldan sağa birer artış ve yerin satır-sütunla belirlenmesidir.")
# 29
CIZ["P29"]=cizgiG([1750,1800,1850,1869,1900,1950,2000,2016],[[17,31,59,63,83,98,112,118]],[""],"Yıl","Bilinen element sayısı (yaklaşık)",ylim=(0,130),deger=(0,),xt=[1750,1800,1869,1900,1950,2016],gen=(5.6,3.1))
q("grafik_yorumlama","grafikli","orta",
"Bilim tarihi dersinde öğretmen Sinem Hanım, bilinen element sayısının yıllara göre değişimini gösteren bir grafik paylaşıyor. Mendeleyev tablosunu 1869'da yayımlamıştır.\n\n**Grafikteki veriler ile periyodik sistemin oluşturulması arasındaki ilişkiyi en iyi açıklayan ifade hangisidir?**",
["1800 ile 1869 arasında bilinen element sayısı iki katına çıkmış, bu artış elementleri sınıflandırma ihtiyacını doğurmuştur.",
 "1869'da bütün elementler bilindiği için periyodik tablo o yıl tamamlanmış ve sonra değişmemiştir.",
 "1869'dan sonra hiç yeni element bulunmadığı için Mendeleyev'in tablosu bugün de aynen kullanılır.",
 "Bilinen element sayısı 1750'den beri hiç değişmediği için sınıflandırmaya ihtiyaç duyulmamıştır."],
[None,"Grafikte 1869'da yaklaşık 63 element bilinirken bugün 118 element bilinmektedir.",
 "Grafiğe göre 1869'dan sonra da yeni elementler bulunmuş ve tablo genişlemiştir.",
 "Bilinen element sayısı 1750'de yaklaşık 17 iken sürekli artmıştır."],
"Grafiğe göre 1800'de yaklaşık 31 olan bilinen element sayısı 1869'da yaklaşık 63'e çıkarak iki katına ulaşmıştır. Bu kadar çok elementi ve özelliklerini düzenleyecek bir sisteme ihtiyaç duyulması periyodik tablonun oluşturulmasını hızlandırmıştır. 1869'dan sonra da yeni elementler bulunmuş ve tablo bugünkü 118 elemente ulaşmıştır.","P29")
# 30
CIZ["P30"]=cizgiG(list(range(1,21)),[[1,1,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,4,4]],[""],"Atom numarası","Periyot",stil=("o",),ylim=(0,4.6),xt=list(range(1,21)),gen=(5.6,2.6))
q("grafik_yorumlama","grafikli","kolay",
"Bir öğrenci, ilk 20 elementin hangi periyotta bulunduğunu atom numaralarına göre bir grafikte gösteriyor.\n\n**Grafiğe göre atom numarası 13 olan element kaçıncı periyottadır ve bu periyotta kaç element gösterilmiştir?**",
["3. periyot; 8 element","2. periyot; 8 element","3. periyot; 13 element","4. periyot; 2 element"],
[None,"2. periyot 10 numaralı elementle biter; 13, 3. periyottadır.",
 "13 atom numarasıdır; 3. periyotta 11'den 18'e kadar 8 element vardır.",
 "4. periyot 19 numaralı elementle başlar; 13 bu periyotta değildir."],
"Grafikte 11'den 18'e kadar olan atom numaraları 3. periyot hizasındadır; atom numarası 13 olan element bu aralıktadır. 3. periyotta 11, 12, 13, 14, 15, 16, 17 ve 18 numaralı olmak üzere 8 element gösterilmiştir.","P30")
# 31
q("hata_bulma","bağlam","zor",
"Bir yazılı sınavda \"Periyodik tabloda grup ve periyotlar nasıl oluşturulmuştur?\" sorusu soruluyor. Selin şu cevabı yazıyor: \"Günümüz periyodik tablosunda elementler artan atom numarasına göre dizilir. Yatay sıralara grup, dikey sütunlara periyot denir. Aynı dikey sütundaki elementlerin kimyasal özellikleri birbirine benzer.\"\n\n**Selin'in cevabındaki hata ve doğrusu hangisidir?**",
["Adlandırma ters yapılmıştır; yatay sıralar periyot, dikey sütunlar gruptur.",
 "Sıralama ölçütü yanlıştır; elementler artan atom kütlesine göre dizilir.",
 "Benzerlik yanlış yerde aranmıştır; aynı sütundaki elementler farklı özellik gösterir.",
 "Sıralama ölçütü yanlıştır; elementler adlarına göre alfabetik dizilir."],
[None,"Günümüz tablosunda sıralama ölçütü atom numarasıdır; cevabın bu kısmı doğrudur.",
 "Aynı sütundaki (gruptaki) elementlerin özellikleri benzerdir; cevabın bu kısmı doğrudur.",
 "Periyodik tabloda alfabetik bir sıralama yoktur; cevabın ilk cümlesi doğrudur."],
"Selin sıralama ölçütünü (atom numarası) ve benzerliğin aynı dikey sütunda görüldüğünü doğru yazmıştır. Ancak adlandırmayı ters yapmıştır: periyodik tabloda yatay sıralara periyot, dikey sütunlara grup denir. Bu yüzden cevabın ikinci cümlesi hatalıdır.")
# 32
CIZ["P32"]=iskelet(kisa=True,num="A",isaret={(2,1):"X",(2,7):"Y",(3,7):"Z",(4,1):"T"})
q("oncullu_cikarim","öncüllü","orta",
"Periyodik tablonun yalnızca A gruplarını ve ilk dört periyodunu gösteren bir iskelette X, Y, Z ve T elementlerinin yerleri işaretlenmiştir. Gülşen bu elementlerle ilgili üç yargı yazıyor.\n\nI. X ile T aynı gruptadır.\nII. Y ile Z'nin kimyasal özellikleri birbirine benzer.\nIII. X ile Y'nin atom numaraları arasındaki fark 6'dır.\n\n**İskelete göre Gülşen'in yargılarından hangileri doğrudur?**",
ONC2,["I ve III de doğrudur; X ile T aynı sütunda, X ile Y arasındaki fark 6'dır.","II de doğrudur; Y ve Z 7A sütununda alt alta yer alır, özellikleri benzerdir.","I de doğrudur; X ve T 1A sütununda alt alta yer alır.",None],
"X ve T 1A sütunundadır, aynı gruptadır; I doğrudur. Y ve Z 7A sütununda alt alta bulunur; aynı gruptaki elementlerin kimyasal özellikleri benzer olduğu için II doğrudur. X 2. periyodun ilk elementi (3), Y aynı periyodun 7A grubundaki elementidir (9); aralarındaki fark 6'dır, III de doğrudur.","P32",sira=True,dogru="I, II ve III")
# 33
q("dy_dizisi","bağlam","kolay",
"Fen öğretmeni Cemre Hanım, ders başında periyodik tabloyla ilgili üç ifadeyi tahtaya yazıyor ve öğrencilerden her birini doğru (D) ya da yanlış (Y) olarak değerlendirmelerini istiyor.\nI. Periyodik tabloda 7 periyot vardır.\nII. Periyodik tabloda 18 sütun vardır.\nIII. Aynı periyottaki elementlerin kimyasal özellikleri benzerdir.\n\n**Tahtadaki ifadelerin doğru değerlendirilmesi hangisidir?**",
["D, D, Y","D, D, D","D, Y, Y","Y, D, Y"],
[None,"III yanlıştır; benzer kimyasal özellik aynı grupta görülür.",
 "II doğrudur; günümüz tablosunda 1'den 18'e kadar numaralanan 18 sütun vardır.",
 "I doğrudur; tabloda 7 yatay sıra, yani 7 periyot bulunur."],
"Günümüz periyodik tablosunda 7 periyot (yatay sıra) ve 18 sütun bulunur; I ve II doğrudur. Kimyasal özellikleri birbirine benzeyen elementler aynı periyotta değil, aynı grupta yer alır; III yanlıştır.",None,sira=True,dogru="D, D, Y")
# 34
CIZ["P34"]=agac("Günümüz periyodik tablosunda elementler artan atom kütlesine göre dizilir.",
 "Periyodik tabloda 18 grup bulunur.",
 "8B grubu üç sütundan oluşur.",fs=9)
q("dallanmis_agac","görselli","orta",
"Bir çalışma kitabında periyodik tabloyla ilgili tanılayıcı dallanmış ağaç etkinliği var. Öğrenci ilk ifadeden başlıyor; ifadeyi doğru bulursa D, yanlış bulursa Y okunu izliyor.\n\n**İfadelerin hepsini doğru değerlendiren bir öğrenci ağaçta hangi çıkışa ulaşır?**",
["1. çıkış","2. çıkış","3. çıkış","4. çıkış"],
["Bu çıkışa ilk ifadeyi doğru sayan öğrenci ulaşır; oysa günümüz tablosunda ölçüt atom numarasıdır.",
 "Bu çıkışa da ilk ifadeyi doğru sayan öğrenci ulaşır; ilk değerlendirme hatalıdır.",None,
 "Alttaki ifadeyi yanlış sayan öğrenci buraya ulaşır; 8, 9 ve 10. sütunların üçü de 8B grubudur."],
"İlk ifade yanlıştır; günümüz periyodik tablosunda elementler artan atom numarasına göre dizilir. Y okuyla alttaki ifadeye geçilir. 8, 9 ve 10 numaralı sütunlar birlikte 8B grubunu oluşturduğu için bu ifade doğrudur. D okunu izleyen öğrenci 3. çıkışa ulaşır.","P34",sira=True,dogru="3. çıkış")
# 35
CIZ["P35"]=iskelet(ln=True,gen=(6,3.6))
q("neden_sonuc","görselli","zor",
"Bir ders kitabındaki periyodik tablo iskeletinde 6. ve 7. periyodun 3. sütunundaki hücreler renklendirilmiş ve oklarla tablonun altındaki iki ayrı satıra bağlanmıştır. Bu iki satırdaki elementler gerçekte 6. ve 7. periyotta yer alır.\n\n**İskelette bu elementlerin tablonun altına ayrı satırlar hâlinde yazılmasının nedeni hangisidir?**",
["Bu elementler tablonun içine yazılsaydı tablo çok genişleyeceği için tabloyu daha kullanışlı tutmak",
 "Bu elementlerin hiçbir grupla benzerliği olmadığı için onları periyodik sistemin dışında tutmak",
 "Bu elementlerin atom numaraları bilinmediği için onları geçici olarak ayrı bir yere koymak",
 "Bu elementleri 8. ve 9. periyot olarak tabloya eklemek ve yeni periyotlar oluşturmak"],
[None,"Oklar bu elementlerin tablodaki yerlerini gösterir; periyodik sistemin dışında değildirler.",
 "Bu elementlerin atom numaraları bilinmektedir; yalnızca yazım kolaylığı için aşağıda gösterilirler.",
 "Alttaki satırlardaki elementler 6. ve 7. periyoda aittir; yeni periyot oluşturmazlar."],
"6. ve 7. periyotlarda 32'şer element bulunur. Bu periyotlardaki elementlerin hepsi tek satıra yazılsaydı tablo 18 değil 32 sütunluk, çok geniş bir tabloya dönüşürdü. Bu yüzden 3. sütundaki hücreye sığmayan elementler tablonun altına iki ayrı satır hâlinde yazılır; iskeletteki oklar bu elementlerin aslında 6. ve 7. periyoda ait olduğunu gösterir.","P35")
# 36
CIZ["P36"]=iskelet(isaret={(3,15):"K",(2,2):"L",(4,15):"M",(3,2):"N"})
q("karsilastirma","görselli","zor",
"Bir bilgi yarışmasında ekrana periyodik tablo iskeleti yansıtılıyor ve dört elementin yerleri K, L, M ve N harfleriyle gösteriliyor. Yarışmacılardan bu elementleri atom numaralarına göre sıralamaları isteniyor.\n\n**İskeletteki elementlerin atom numaralarına göre küçükten büyüğe sıralanışı hangisidir?**",
["L, N, K, M","L, K, N, M","N, L, K, M","L, N, M, K"],
[None,"N, K ile aynı periyotta ama daha soldadır; N'nin atom numarası K'ninkinden küçüktür.",
 "L 2. periyotta, N 3. periyottadır; L'nin atom numarası daha küçüktür.",
 "M 4. periyottadır; 3. periyottaki K'den sonra gelir."],
"Atom numarası periyotlar boyunca soldan sağa ve yukarıdan aşağıya artar. L 2. periyotta olduğu için en küçük atom numarası onundur. N ile K 3. periyottadır; N daha solda (2. sütunda) olduğu için K'den önce gelir. M 4. periyotta olduğu için en büyük atom numarasına sahiptir. Sıralama L, N, K, M'dir.","P36",sira=True,dogru="L, N, K, M")
# 37
GEM["P37"]=("""A science museum hall. One large wall is covered with small glass display boxes arranged exactly in the shape of the modern periodic table: a single box at the top far left and a single box at the top far right; the next two rows have two boxes on the left and six boxes on the right with a wide empty gap of bare wall between them; the rows below are complete and continuous, with no gap; and two separate rows of boxes are mounted lower on the wall underneath. Each box contains a small sample (shiny metal pieces, powders, sealed glass tubes). Two teenage visitors look at the wall from behind. No text, no labels, no numbers, no symbols on the boxes.""",[])
q("gorus_degerlendirme","görselli","kolay",
"Bir bilim müzesindeki duvarda, element örnekleri periyodik tablonun biçimine göre dizilmiş camlı kutularda sergileniyor. Müzeyi gezen öğrenciler duvarın biçimi hakkında görüş bildiriyor.\nKaan: \"En üst satırda yalnızca iki kutu olması, 1. periyotta iki element bulunmasındandır.\"\nIrmak: \"Üstteki iki satırın ortasındaki boşluk, bu periyotların diğerlerinden daha kısa olmasından kaynaklanır.\"\nEmir: \"Duvardaki kutuların dikey sütunları periyotları gösterir.\"\n\n**Duvarla ilgili hangi öğrencilerin görüşü doğrudur?**",
["Kaan ve Irmak","Yalnız Kaan","Irmak ve Emir","Kaan ve Emir"],
[None,"Irmak'ın görüşü de doğrudur; 2. ve 3. periyotlarda 8'er element vardır, ortada boşluk kalır.",
 "Emir'in görüşü yanlıştır; dikey sütunlar grupları gösterir.",
 "Emir sütunlarla satırların adlarını karıştırmıştır."],
"Duvarın en üst satırında iki kutu vardır; 1. periyotta yalnızca hidrojen ve helyum bulunur, Kaan haklıdır. 2. ve 3. periyotlarda 8'er element olduğu için bu satırlarda kutular iki yana ayrılır ve ortada boşluk kalır; Irmak da haklıdır. Dikey sütunlar ise periyotları değil grupları gösterir; Emir'in görüşü yanlıştır.","P37")
# 38
CIZ["P38"]=iskelet(kisa=True,num="A",dolu={(1,1):"H",(1,8):"He",(2,1):"Li",(2,2):"Be",(2,3):"B",(2,4):"C",(2,5):"N",(2,6):"O",(2,7):"F",(2,8):"Ne",(3,1):"Na",(3,2):"Mg",(3,3):"Al",(3,4):"Si",(3,5):"P",(3,6):"S",(3,7):"Cl",(3,8):"Ar",(4,1):"K",(4,2):"Ca"},gen=(4.4,2.9))
q("deney_tasarimi","görselli","orta",
"Batuhan, \"Aynı gruptaki elementler suyla benzer biçimde tepkime verir.\" hipotezini, güvenli olarak çekilmiş eğitim videolarındaki gözlemlerle sınamak istiyor. İskelette ilk 20 elementin sembolleri verilmiştir.\n\n**Batuhan'ın hipotezini sınamak için seçmesi gereken videolar hangisidir?**",
["Li, Na ve K'nin eşit büyüklükteki parçalarının aynı sıcaklıktaki suya bırakıldığı videolar",
 "Na, Mg ve Al'nin eşit büyüklükteki parçalarının aynı sıcaklıktaki suya bırakıldığı videolar",
 "Li, Na ve K'nin farklı büyüklükteki parçalarının farklı sıcaklıktaki sulara bırakıldığı videolar",
 "Yalnızca Na'nın eşit büyüklükteki parçalarının aynı sıcaklıktaki suya bırakıldığı videolar"],
[None,"Na, Mg ve Al aynı periyottadır; bu seçim grup benzerliğini değil periyottaki değişimi sınar.",
 "Parça büyüklüğü ve su sıcaklığı da değiştiği için farklılığın nedeni ayırt edilemez.",
 "Tek elementle gruptaki elementlerin benzerliği sınanamaz."],
"Hipotezi sınamak için aynı gruptaki elementler seçilmelidir; iskelette Li, Na ve K 1A sütununda alt alta yer alır. Gözlemlerin karşılaştırılabilmesi için parçaların büyüklüğü ve suyun sıcaklığı aynı olmalıdır. B seçeneği aynı periyottaki elementleri seçer; bu, hipotezdeki \"aynı grup\" koşuluna uymaz.","P38")
# 39
CIZ["P39"]=cubukG(["1.","2.","3.","4.","5.","6.","7."],[1,3,11,19,37,55,87],"Periyodun ilk elementinin\natom numarası",renk="#26a69a",ylim=(0,98),xl="Periyot",gen=(5.2,3))
q("grafik_yorumlama","grafikli","zor",
"Kimya öğretmeni Rabia Hanım, her periyodun ilk elementinin atom numarasını gösteren bir grafik çiziyor ve öğrencilerden grafikten periyotların uzunluğunu bulmalarını istiyor.\n\n**Grafiğe göre 4. ve 6. periyotlarda kaçar element bulunur?**",
["4. periyotta 18, 6. periyotta 32","4. periyotta 19, 6. periyotta 55","4. periyotta 8, 6. periyotta 18","4. periyotta 18, 6. periyotta 18"],
[None,"19 ve 55, bu periyotların ilk elementlerinin atom numarasıdır; element sayısı değildir.",
 "8, 3. periyodun; 18, 4. ve 5. periyotların uzunluğudur.",
 "6. periyot 55 ile başlar, 7. periyot 87 ile başlar; 6. periyotta 87 − 55 = 32 element vardır."],
"Bir periyottaki element sayısı, sonraki periyodun ilk elementinin atom numarasından o periyodun ilk elementinin atom numarası çıkarılarak bulunur. 4. periyot 19 ile, 5. periyot 37 ile başladığı için 4. periyotta 37 − 19 = 18 element vardır. 6. periyot 55 ile, 7. periyot 87 ile başladığı için 6. periyotta 87 − 55 = 32 element vardır.","P39")
# 40
CIZ["P40"]=elkart([("He","Helyum",2,""),("Ne","Neon",10,""),("Na","Sodyum",11,""),("Ar","Argon",18,"")])
q("olumsuz_kok","görselli","kolay",
"Ders arasında Bora, dört element kartından üçünün periyodik tabloda aynı grupta olduğunu, birinin ise bu gruba ait olmadığını söylüyor.\n\n**Kartlardaki elementlerden hangisi diğerleriyle aynı grupta <u>değildir</u>?**",
["Sodyum","Helyum","Neon","Argon"],
[None,"Helyum 1. periyodun son elementidir ve 8A grubundadır.",
 "Neon (10) 2. periyodun son elementidir ve 8A grubundadır.",
 "Argon (18) 3. periyodun son elementidir ve 8A grubundadır."],
"Helyum (2), neon (10) ve argon (18) bulundukları periyotların son elementleridir; üçü de 8A grubunda alt alta yer alır. Sodyumun atom numarası (11) neonunkinden bir fazladır; sodyum 3. periyodun ilk elementidir ve 1A grubundadır. Atom numaraları ardışık olan neon ve sodyum farklı gruplardadır.","P40")
# 41
CIZ["P41"]=kartlar([("K","Önceki periyotlardaki element sayılarını çıkarır: 17\u00a0−\u00a02\u00a0−\u00a08\u00a0=\u00a07."),
 ("L","Elementin 3. periyodun 7. elementi olduğunu belirler."),
 ("M","İlk iki periyotta toplam 10 element bulunduğunu, 17'nin 3. periyotta olduğunu belirler."),
 ("N","3. periyodun 7. elementinin 7A grubunda yer aldığını belirler.")],n=30,renk=("#fce4ec","#ad1457"))
q("surec_siralama","görselli","zor",
"Ödev yapan Hande, atom numarası 17 olan klorun periyodik tablodaki yerini bulurken izlediği adımları kartlara yazıyor; ancak kartları karışık sırayla defterine yapıştırıyor.\n\n**Kartlardaki adımların doğru sıralanışı hangisidir?**",
["M, K, L, N","K, M, L, N","M, L, K, N","M, K, N, L"],
[None,"Çıkarma işlemi, elementin hangi periyotta olduğu belirlendikten sonra yapılır.",
 "Elementin periyottaki sırası, çıkarma işleminin sonucuna göre bulunur; L, K'den sonra gelir.",
 "Grup, elementin periyottaki sırası bilindikten sonra belirlenir; N, L'den sonra gelir."],
"Hande önce ilk iki periyotta toplam 2 + 8 = 10 element olduğunu ve 17'nin 3. periyotta yer aldığını belirler (M). Ardından 17 − 2 − 8 = 7 işlemini yapar (K) ve klorun 3. periyodun 7. elementi olduğunu bulur (L). 3. periyodun 7. elementi 7A grubundadır (N).","P41",sira=True,dogru="M, K, L, N")
# 42
GEM["P42"]=("""Three panels side by side, frames from a chemistry demonstration video filmed behind a safety screen in a fume cupboard. Each panel shows a tall glass gas jar on a heat-proof mat. Panel 1: the jar is filled with pale yellow-green gas; a small piece of hot glowing sodium on a deflagrating spoon burns brightly inside and white powder forms on the jar walls. Panel 2: the jar contains orange-brown vapour; the same kind of hot sodium on a spoon glows and white powder forms on the jar walls. Panel 3: the jar contains violet vapour with a few dark grey-violet crystals at the bottom; the hot sodium on a spoon glows and white powder forms. No people, no text, no numbers.""",["Klor","Brom","İyot"])
q("hipotez_sinama","görselli","kolay",
"Fen öğretmeni Yavuz Bey, \"Aynı gruptaki elementlerin kimyasal özellikleri benzerdir.\" düşüncesini sınamak için 7A grubundaki klor, brom ve iyotun ısıtılmış sodyumla tepkimesini gösteren bir video izletiyor.\n\n**Videodaki hangi gözlem bu düşünceyi destekler?**",
["Üç elementin de sodyumla tepkime verip benzer beyaz katılar oluşturması",
 "Üç elementin oda koşullarında farklı renklerde ve farklı hâllerde bulunması",
 "Sodyumun her üç kavanozda da kavanozun dibine çökmesi",
 "Klorun gaz, iyotun ise katı kristaller hâlinde bulunması"],
[None,"Renk ve hâl farkı fiziksel bir özelliktir; benzer kimyasal özelliği göstermez.",
 "Sodyumun kavanoza nasıl konduğu kimyasal benzerlik hakkında bilgi vermez.",
 "Hâl farkı benzerliği değil farklılığı gösterir; kimyasal davranışla ilgili değildir."],
"Klor, brom ve iyot 7A grubunda alt alta yer alır. Videoda üçü de ısıtılmış sodyumla tepkime vermiş ve benzer beyaz katılar oluşturmuştur; bu benzer kimyasal davranış, aynı gruptaki elementlerin kimyasal özelliklerinin benzer olduğu düşüncesini destekler. Renk ve hâl gibi fiziksel özellikler ise aynı grupta da farklı olabilir.","P42")
# 43
GEM["P43"]=("""Two panels side by side, a school library, front view of two identical wooden bookshelves, each with four vertical sections and four shelf levels. The books have coloured spines in four colours (red, blue, green, yellow). Panel 1: every vertical section holds books of only one colour, stacked from the top shelf to the bottom shelf (one red column, one blue column, one green column, one yellow column); on each shelf the books are lined up neatly from left to right. Panel 2: the same books are mixed so that colours are scattered randomly across sections and shelves. No text on spines, no numbers, no labels.""",["1. öneri","2. öneri"])
q("karar_tercih","görselli","orta",
"Okul kütüphanesinin sorumlusu Hatice Hanım, kitapların kolay bulunması için iki yerleştirme önerisini değerlendiriyor. Kitap sırtlarının renkleri kitapların türünü gösteriyor. Hatice Hanım periyodik tablonun mantığına en çok benzeyen öneriyi seçmek istiyor.\n\n**Hatice Hanım'ın seçmesi gereken öneri ve gerekçesi hangisidir?**",
["1. öneri; aynı türdeki kitaplar periyodik tablodaki gruplar gibi aynı dikey bölümde üst üste toplanmıştır.",
 "2. öneri; farklı türdeki kitaplar periyodik tablodaki periyotlar gibi aynı rafta karışık bulunmuştur.",
 "1. öneri; aynı türdeki kitaplar periyodik tablodaki periyotlar gibi aynı dikey bölümde toplanmıştır.",
 "2. öneri; kitaplar periyodik tablodaki elementler gibi hiçbir ölçüt kullanılmadan yerleştirilmiştir."],
[None,"Periyotlarda elementler gelişigüzel değil, atom numarasına göre sıralıdır; karışık raflar tabloya benzemez.",
 "Seçim doğru, gerekçe yanlıştır; dikey bölümler periyoda değil gruba karşılık gelir.",
 "Periyodik tabloda elementler belirli bir ölçüte, atom numarasına göre yerleştirilir."],
"1. öneride aynı renkteki, yani aynı türdeki kitaplar aynı dikey bölümde üst üste toplanmıştır. Bu düzen, benzer özellikteki elementlerin aynı dikey sütunda, yani aynı grupta yer aldığı periyodik tabloya benzer. 2. öneride ise hiçbir düzen yoktur. C seçeneği doğru öneriyi seçse de dikey bölümleri periyotla karıştırır.","P43")
# 44
GEM["P44"]=("""A close view of a piano keyboard from above, showing about three octaves of white and black keys. On every octave, the same key position (the white key just to the left of each group of two black keys) is highlighted with a soft yellow glow, so the highlighted keys repeat at regular intervals along the keyboard; every eighth white key is highlighted. A pair of hands rests at the side. No letters, no numbers, no text, no musical notation.""",[])
q("model_benzetme","görselli","zor",
"İngiliz kimyacı Newlands 1865'te, elementleri artan atom kütlesine göre dizdiğinde her sekizinci elementin bir öncekine benzediğini fark etmiş ve bunu piyanodaki notaların her sekizinci beyaz tuşta tekrarlanmasına benzetmiştir. Bu benzetme çizimde canlandırılmıştır.\n\n**Bu benzetmenin günümüz periyodik tablosunda geçerliliğini yitirdiği durum hangisidir?**",
["4. periyottan itibaren periyotlar 18 element içerdiği için benzer elementler arasında sekizli düzen bozulur.",
 "İlk periyotlarda lityum ile sodyum gibi benzer elementler arasında sekizli düzen görülür.",
 "Günümüz tablosunda da benzer özellikteki elementler belirli aralıklarla tekrarlanır.",
 "Piyanoda notaların sırası değişmediği gibi tabloda da elementlerin sırası atom numarasıyla belirlenir."],
[None,"Bu durum benzetmenin geçerli olduğu kısmıdır; lityum (3) ile sodyum (11) arasında 8 fark vardır.",
 "Özelliklerin belirli aralıklarla tekrarlanması benzetmenin tabloya uyan yönüdür.",
 "Bu ifade benzetmenin geçerliliğini yitirdiği bir durumu değil, uyan bir yönünü anlatır."],
"Newlands'in sekizli düzeni ilk periyotlarda işler; örneğin lityum ile sodyum ve flor ile klor arasında 8 fark vardır. 4. periyottan itibaren ise periyotlar 18 element içerdiği için benzer elementler arasındaki fark 8 değil 18 olur; örneğin klor ile brom arasında 18 fark vardır. Bu yüzden her sekizinci elementin benzer olduğu fikri günümüz tablosunun tamamında geçerli değildir.","P44")
# 45
q("varsayim","bağlam","orta",
"Mendeleyev tablosunu hazırlarken bazı yerleri boş bırakmış ve buralara gelecek elementlerin özelliklerini tahmin etmişti. Tarih öğretmeni Mustafa Bey öğrencilerine \"Mendeleyev boşluk bırakmasaydı tablosunda ne olurdu?\" diye soruyor.\n\n**Mendeleyev boşluk bırakmadan elementleri sırayla dizseydi ne olurdu?**",
["Bazı elementler benzer özellik gösterdikleri elementlerin altına gelemez, gruplar arasındaki benzerlik bozulurdu.",
 "Tablosu daha düzenli olur ve bütün gruplardaki benzerlikler daha açık biçimde görülürdü.",
 "Bilinmeyen elementlerin özelliklerini daha doğru tahmin edebilirdi.",
 "Elementler atom numarasına göre dizilmiş olur ve tablo günümüz tablosunun aynısı olurdu."],
[None,"Boşluk bırakılmasaydı benzer elementler kayarak yanlış sütunlara düşerdi; düzen bozulurdu.",
 "Tahminler boşluklar sayesinde yapılmıştır; boşluk olmasaydı tahmin edilecek yer de olmazdı.",
 "Boşluk bırakıp bırakmamak sıralama ölçütünü değiştirmez; Mendeleyev atom kütlesini kullanmıştır."],
"Mendeleyev'in döneminde bazı elementler henüz bulunmamıştı. Elementler boşluk bırakılmadan dizilseydi, sonraki elementler bir sütun kayarak benzer özellik gösterdikleri elementlerin altına gelemezdi; örneğin germanyum yerine başka bir element silisyumun altına düşerdi. Boşluklar sayesinde hem gruplardaki benzerlik korunmuş hem de bulunmamış elementlerin özellikleri tahmin edilebilmiştir.")
# 46
GEM["P46"]=("""A dark workshop wall with three straight glass discharge tubes mounted side by side, each connected to wires and glowing as electricity passes through it. Tube 1 glows a pale peach-pink colour, tube 2 glows a bright red-orange colour, tube 3 glows a soft lavender-violet colour. Under each tube, a small identical glass jar of the same gas has been standing for years, still clear and unchanged. No people, no text, no numbers, no labels.""",["Helyum","Neon","Argon"])
q("deney_yorumlama","görselli","kolay",
"Bir tabela atölyesinde çalışan Kenan Usta, 8A grubundaki helyum, neon ve argonla doldurulmuş tüplere elektrik verdiğinde her birinin farklı renkte ışık yaydığını gösteriyor. Ayrıca bu gazların tüplerde yıllarca başka maddelerle tepkime vermeden kaldığını anlatıyor.\n\n**Kenan Usta'nın gözlemlerinden çıkarılabilecek en uygun sonuç hangisidir?**",
["Aynı gruptaki elementler kimyasal özellikleri bakımından benzerdir, ancak bazı fiziksel özellikleri farklı olabilir.",
 "Aynı gruptaki elementlerin bütün özellikleri, renkleri de dâhil olmak üzere birbirinin aynısıdır.",
 "Bu gazlar farklı renkte ışık yaydığı için periyodik tabloda farklı gruplarda yer almalıdır.",
 "Bu gazlar farklı periyotlarda olduğu için hiçbir özellikleri birbirine benzemez."],
[None,"Tüplerin farklı renkte ışık yayması, aynı gruptaki elementlerin her özelliğinin aynı olmadığını gösterir.",
 "Grup, kimyasal özelliklerin benzerliğine göre belirlenir; ışığın rengi grubu değiştirmez.",
 "Üç gaz da başka maddelerle tepkime vermez; bu kimyasal özellikleri ortaktır."],
"Helyum, neon ve argon 8A grubunda yer alır ve üçü de başka maddelerle kolay kolay tepkime vermez; bu ortak kimyasal özellik aynı grupta olmalarıyla uyumludur. Tüplerin farklı renkte ışık yayması ise aynı gruptaki elementlerin her özelliğinin aynı olmadığını gösterir. B seçeneği gruptaki benzerliği \"her şeyin aynı olması\" olarak yorumlayan yanılgıdır.","P46")
# 47
CIZ["P47"]=tabloG(["Sütun numarası","A-B adlandırması"],
 [["1","1A"],["8","8B"],["11","1A"],["13","3A"],["18","8A"]],gen=(4.2,2.4))
q("hata_bulma","tablolu","orta",
"Periyodik tabloda sütunlar 1'den 18'e kadar numaralandırılabildiği gibi A ve B harfleriyle de adlandırılabilir. Kerem, bazı sütun numaralarının A-B karşılıklarını çizelgeye yazıyor; ancak bir satırda hata yapıyor.\n\n**Çizelgedeki hatalı satır ve doğrusu hangisidir?**",
["11. sütun; 1A değil 1B grubudur.",
 "8. sütun; 8B değil 8A grubudur.",
 "13. sütun; 3A değil 3B grubudur.",
 "18. sütun; 8A değil 8B grubudur."],
[None,"8. sütun 8B grubundadır; 8A grubu 18. sütundur.",
 "13. sütun, 2. sütundan sonra gelen ilk A grubu olan 3A'dır.",
 "18. sütun soy gazların bulunduğu 8A grubudur."],
"1A grubu tablonun en solundaki 1. sütundur. 3 ile 12 arasındaki sütunlar B gruplarıdır; 11. sütun 1B, 12. sütun 2B grubudur. Bu yüzden 11. sütuna 1A yazılması hatalıdır. Diğer satırlar doğrudur: 8. sütun 8B, 13. sütun 3A, 18. sütun 8A grubudur.","P47")
# 48
q("oncullu_cikarim","öncüllü","kolay",
"Bilim tarihi kulübündeki Elif, periyodik sistemin gelişimine katkıda bulunan bilim insanları hakkında okuduklarını özetleyip üç yargı yazıyor.\n\nI. Mendeleyev, henüz bulunmamış bazı elementlerin özelliklerini tahmin etmiştir.\nII. Moseley, elementlerin atom numarasına göre sıralanması gerektiğini göstermiştir.\nIII. Döbereiner, bilinen bütün elementleri 18 gruba ayırmıştır.\n\n**Elif'in yazdığı yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; günümüzdeki atom numarası sıralaması Moseley'in çalışmasına dayanır.",None,"III yanlıştır; Döbereiner yalnızca benzer elementlerden oluşan üçlüleri incelemiştir.","I de doğrudur; Mendeleyev ekasilisyumun (germanyum) özelliklerini önceden tahmin etmiştir."],
"Mendeleyev tablosunda boşluklar bırakıp bu yerlere gelecek elementlerin özelliklerini tahmin etmiştir; I doğrudur. Moseley 1913'te elementlerin atom numarasına göre sıralanması gerektiğini göstermiştir; II doğrudur. Döbereiner ise yalnızca benzer özellikteki elementlerden oluşan üçlüleri incelemiştir; 18 gruplu düzen günümüz tablosuna aittir, III yanlıştır.",None,sira=True,dogru="I ve II")
# 49
CIZ["P49"]=iskelet(sutun_renk={2:"#fff59d"},satir_renk={4:"#bbdefb"},renkli={(4,2):"#c5e1a5"})
q("dy_dizisi","görselli","zor",
"Çalışma yaprağındaki periyodik tablo iskeletinde bir sütun sarıya, bir satır maviye boyanmış; ikisinin kesiştiği hücre yeşil görünüyor. Öğrenci Furkan iskeletle ilgili üç yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirecek.\nI. Sarı sütundaki elementlerin kimyasal özellikleri birbirine benzer.\nII. Mavi satırda 8 element bulunur.\nIII. Yeşil hücredeki elementin atom numarası 20'dir.\n\n**İskeletle ilgili yargıları doğru değerlendiren Furkan hangi sıralamayı elde eder?**",
["D, Y, D","D, D, D","D, Y, Y","Y, Y, D"],
[None,"II yanlıştır; mavi satır 4. periyottur ve 18 element içerir.",
 "III doğrudur; 4. periyot 19 ile başlar, 2. sütundaki element 20 numaralıdır.",
 "I doğrudur; sarı sütun bir gruptur ve aynı gruptaki elementler benzer özellik gösterir."],
"Sarı sütun 2. gruptur; aynı gruptaki elementlerin kimyasal özellikleri benzerdir, I doğrudur. Mavi satır 4. periyottur ve iskelette 18 hücreden oluşur; II yanlıştır. İlk üç periyotta 2 + 8 + 8 = 18 element olduğu için 4. periyot 19 ile başlar; yeşil hücre bu periyodun ikinci hücresi olduğundan atom numarası 20'dir, III doğrudur.","P49",sira=True,dogru="D, Y, D")
# 50
CIZ["P50"]=zaman([("1829","Döbereiner'in üçlüleri"),("1865","Newlands'in sekizlileri"),("1869","Mendeleyev'in tablosu"),("1894-1898","Soy gazların bulunması"),("1913","Moseley: atom numarası")],gen=(6,2.2),n=12,fs=9)
q("gorus_degerlendirme","görselli","orta",
"Bilim tarihi haftasında periyodik sistemin gelişimini gösteren zaman şeridi tahtaya asılıyor. Öğrenciler şeride bakarak bilimin doğası hakkında görüş bildiriyor.\nAylin: \"Periyodik tablo, tek bir bilim insanının bir seferde tamamladığı bir çalışmadır.\"\nRüzgar: \"Yeni keşifler, tablonun zaman içinde değiştirilmesine yol açmıştır.\"\nDeniz: \"Bilim insanları önceki çalışmalardan yararlanarak tabloyu geliştirmiştir.\"\n\n**Zaman şeridine göre hangi öğrencilerin görüşü doğrudur?**",
["Rüzgar ve Deniz","Yalnız Rüzgar","Aylin ve Deniz","Aylin ve Rüzgar"],
[None,"Deniz'in görüşü de doğrudur; şeritte birbirini izleyen çalışmalar görülmektedir.",
 "Aylin'in görüşü yanlıştır; şeritte farklı yıllarda farklı bilim insanlarının katkıları vardır.",
 "Aylin'in görüşü şeritle çelişir; tablo yaklaşık yüz yılda birçok katkıyla gelişmiştir."],
"Zaman şeridinde 1829'dan 1913'e kadar farklı bilim insanlarının katkıları görülmektedir; tablo tek bir kişinin bir seferde yaptığı bir çalışma değildir, Aylin yanılmaktadır. Soy gazların bulunması ve atom numarasının keşfi tabloda değişikliklere yol açmıştır; Rüzgar haklıdır. Her çalışma öncekilerin üzerine kurulmuştur; Deniz de haklıdır. Bilimsel bilgi yeni kanıtlarla değişebilir ve birikerek gelişir.","P50")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""Equipment laid out on a laboratory bench next to a fume cupboard, seen from slightly above, realistic illustration. A large glass trough half filled with water; a tall transparent safety screen; a pair of safety goggles and a lab coat; long metal tongs; a scalpel on a white tile; filter paper; three small glass jars each containing a few small silvery metal pieces stored under clear oil; a bottle of universal indicator solution with a dropper; a stopwatch. Nothing else. No people, no text, no labels, no numbers.""",[])
o("deney_tasarimi","zor",
"Fen öğretmeni Serkan Bey, 1A grubundaki lityum, sodyum ve potasyumun suyla tepkimesini sınıfta, öğrencilerin güvenli bir uzaklıktan izleyeceği bir gösteriyle karşılaştırmak istiyor. Bu metaller havayla tepkime verdiği için kavanozlarda yağ içinde saklanmaktadır. Gösteride kullanılacak malzemeler çizimde verilmiştir.",
[("Gösterinin amacı \"aynı gruptaki elementlerin suyla benzer tepkime verip vermediğini görmek\" ise karşılaştırmanın adil olması için sabit tutulması gereken üç değişkeni yazınız.","Metal parçalarının büyüklüğü, kaptaki suyun miktarı ve suyun sıcaklığı (ayrıca suya eklenen belirteç miktarı) aynı olmalıdır.",3,
  "Her doğru sabit değişken 1 puan alır; metalin türünü sabit değişken olarak yazmak puan almaz."),
 ("Gösteri sırasında öğretmenin ve öğrencilerin alması gereken iki güvenlik önlemini malzemelerden yararlanarak yazınız.","Öğretmen gözlük ve önlük takmalı, metalleri maşayla tutmalı, çok küçük parçalar kullanmalı; öğrenciler koruyucu ekranın arkasından ve uzaktan izlemeli.",2,
  "Her doğru önlem 1 puan; malzemelerle ilişkisi kurulmayan genel önlemler (\"dikkatli olmak\") puan almaz."),
 ("Üç metal de suyla tepkime verip gaz kabarcıkları oluşturur, ancak tepkimenin şiddeti lityumdan potasyuma doğru artarsa bu sonucu grup kavramıyla nasıl yorumlarsınız?","Üç metal aynı gruptadır ve suyla benzer biçimde tepkime verir; bu, aynı gruptaki elementlerin kimyasal özelliklerinin benzer olduğunu gösterir. Tepkimenin şiddetindeki fark ise aynı gruptaki elementlerin özelliklerinin birebir aynı olmadığını gösterir.",2,
  "Benzerliği grupla ilişkilendirip şiddet farkını yorumlamayan cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=iskelet(isaret={(1,1):"A",(2,2):"D",(2,17):"E",(3,17):"G",(4,1):"J",(4,8):"M"},num="ikisi")
o("karsilastirma","orta",
"Okulun kimya zümresi, sütunlarında hem 1-18 numaralandırması hem de A-B adlandırması bulunan periyodik tablo iskeletinde altı elementin yerini harflerle işaretliyor. (Harfler elementlerin gerçek sembolleri değildir.)",
[("A, D, E, G, J ve M elementlerinin her birinin periyot numarasını ve grubunu (A-B adlandırmasıyla) yazınız.","A: 1. periyot, 1A; D: 2. periyot, 2A; E: 2. periyot, 7A; G: 3. periyot, 7A; J: 4. periyot, 1A; M: 4. periyot, 8B.",3,
  "Altı elementten beş ya da altısını doğru yazan 3 puan, üç ya da dördünü doğru yazan 2 puan, bir ya da ikisini doğru yazan 1 puan alır."),
 ("Kimyasal özellikleri birbirine en çok benzeyen iki elementi seçiniz ve gerekçenizi yazınız.","E ve G; ikisi de aynı grupta (7A, 17. sütun) alt alta yer alır. Aynı gruptaki elementlerin kimyasal özellikleri benzerdir.",2,
  "Doğru çifti seçip gerekçe yazmayan cevap 1 puan. A ve J'yi seçip ikisinin 1A grubunda olduğunu yazan cevap da 1 puan alır; çünkü A (hidrojen) 1A grubunda olsa da diğer 1A elementlerinden farklı özellik gösterir."),
 ("D ve E elementlerinin atom numaralarını bulunuz; nasıl bulduğunuzu açıklayınız.","1. periyotta 2 element olduğundan 2. periyot 3 ile başlar. D bu periyodun 2. elementidir: 4. E 2. periyotta 17. sütundadır; 2. periyodun 7. elementidir: 3 + 6 = 9.",2,
  "İki atom numarasını doğru bulup yöntemi açıklamayan cevap 1 puan; yalnız birini doğru bulup açıklayan cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=tabloG(["Kart","Atom no.","Oda koşullarında hâli","Gözlenen kimyasal davranış"],
 [["P","3","katı, yumuşak metal","suyla tepkime verir, gaz çıkar"],["R","9","gaz","çok etkin, metallerle hızla tepkime verir"],["S","10","gaz","hiçbir maddeyle tepkime vermez"],["T","11","katı, yumuşak metal","suyla hızlı tepkime verir, gaz çıkar"],["U","17","gaz","çok etkin, metallerle hızla tepkime verir"],["V","18","gaz","hiçbir maddeyle tepkime vermez"]],gen=(6,3.0),fs=9,n=22,genis=(.09,.13,.3,.48))
o("karsilastirma","zor",
"Bir kimya yarışmasında takımlara, adları ve sembolleri gizlenmiş altı element kartı veriliyor. Takımlardan kartları periyodik tabloya benzer biçimde düzenlemeleri isteniyor.",
[("Kartları iki periyot oluşturacak biçimde iki satıra ayırınız; her satırdaki kartları ve neden o satıra koyduğunuzu yazınız.","1. satır (2. periyot): P (3), R (9), S (10). 2. satır (3. periyot): T (11), U (17), V (18). 2. periyot 3-10, 3. periyot 11-18 arasındaki atom numaralarını içerir.",2,
  "Kartları doğru satırlara ayırıp atom numarası aralıklarını gerekçe göstermeyen cevap 1 puan."),
 ("Aynı gruba konması gereken kart çiftlerini yazınız ve her çift için çizelgeden bir kanıt gösteriniz.","P ve T: ikisi de yumuşak metal, suyla tepkime verip gaz çıkarır (1A). R ve U: ikisi de çok etkin gaz, metallerle hızla tepkime verir (7A). S ve V: ikisi de hiçbir maddeyle tepkime vermez (8A).",3,
  "Her doğru çift kanıtıyla 1 puan; kanıtı yazılmamış doğru çift 0,5 puandır."),
 ("Atom numarası 19 olan bir elementin kartı gelseydi bu kart hangi kartların bulunduğu gruba konmalıydı? Bu elementin suyla davranışı hakkında ne tahmin edersiniz?","19, 4. periyodun ilk elementidir; P ve T ile aynı gruba (1A) konmalıdır. Bu element de suyla tepkime verip gaz çıkarır; tepkimesi büyük olasılıkla T'ninkinden de hızlıdır.",2,
  "Doğru grubu seçip davranışı tahmin etmeyen cevap 1 puan; tahminde yalnızca \"tepkime verir\" yazmak da tam puan alır.")],"P53")
# O4
CIZ["P54"]=zaman([("1829","Döbereiner: benzer elementlerden üçlüler"),("1865","Newlands: her sekizinci element benzer"),("1869","Mendeleyev: atom kütlesine göre tablo, boşluklar"),("1894-1898","Soy gazlar bulunur, yeni grup eklenir"),("1913","Moseley: atom numarasına göre sıralama")],gen=(6,2.4),n=12,fs=9)
o("neden_sonuc","orta",
"Bilim tarihi kulübünün hazırladığı zaman şeridinde periyodik sistemin gelişimindeki önemli adımlar gösterilmiştir.",
[("Mendeleyev'in tablosunda bıraktığı boşlukların bilim insanlarına sağladığı yararı bir örnekle açıklayınız.","Boşluklar henüz bulunmamış elementlerin varlığını ve özelliklerini tahmin etmeyi sağladı. Örneğin silisyumun altındaki boşluğa gelecek elementin özelliklerini tahmin etti; 1886'da bulunan germanyum bu tahminlere çok yakın çıktı.",2,
  "Yararı yazıp örnek vermeyen cevap 1 puan."),
 ("Soy gazlar bulunduğunda tabloya mevcut gruplardan birine yerleştirilmek yerine neden yeni bir grup olarak eklendiğini açıklayınız.","Soy gazlar başka maddelerle neredeyse hiç tepkime vermez; bu özellikleriyle bilinen hiçbir gruptaki elementlere benzemiyorlardı. Benzer özellikteki elementler aynı grupta toplandığı için kendilerine ait yeni bir grup oluşturuldu.",2,
  "Soy gazların farklı özelliklerinden söz edip grup oluşturma ölçütüyle (benzer özellik) ilişki kurmayan cevap 1 puan."),
 ("Moseley'in çalışması, Mendeleyev'in tablosunda hangi tür sorunları çözmüştür? Bir örnek veriniz.","Atom kütlesine göre sıralamada bazı elementler, benzer oldukları elementlerin grubuna düşmüyordu. Örneğin tellürün atom kütlesi iyotunkinden büyüktür; atom numarasına göre sıralamada tellür (52) iyottan (53) önce gelir ve iki element de doğru gruba yerleşir.",3,
  "Sorunu genel olarak açıklayan 2 puan; ayrıca doğru bir örnek (tellür-iyot, argon-potasyum, kobalt-nikel) veren 1 puan daha alır.")],"P54")
# O5
CIZ["P55"]=tabloG(["Özellik","Mendeleyev'in tahmini (1871)","Bulunan galyum (1875)"],
 [["Atom kütlesi","yaklaşık 68","69,7"],["Yoğunluk (g/cm³)","yaklaşık 5,9","5,9"],["Erime noktası","düşük","yaklaşık 30 °C"],["Havada davranışı","havada pek değişmez","havada pek değişmez"]],gen=(6,2.3),fs=9.5,n=24)
o("hipotez_sinama","orta",
"Mendeleyev, alüminyumun altındaki boş yere gelecek elementi \"ekaalüminyum\" diye adlandırmış ve özelliklerini tahmin etmişti. 1875'te galyum keşfedildi. Çizelgede tahminler ile galyumun ölçülen özellikleri verilmiştir.",
[("Çizelgedeki verilere göre Mendeleyev'in tahminleri ne ölçüde doğrulanmıştır? İki veriyle açıklayınız.","Tahminler büyük ölçüde doğrulanmıştır: tahmin edilen atom kütlesi (68) ölçülene (69,7) çok yakındır; tahmin edilen yoğunluk (5,9) ölçülenle aynıdır; galyumun erime noktası da tahmin edildiği gibi düşüktür.",2,
  "Tahminlerin doğrulandığını yazıp tek veriyle destekleyen cevap 1 puan."),
 ("Mendeleyev bu tahminleri hangi bilgilere dayanarak yapmış olabilir?","Boş yerin çevresindeki, özellikle aynı gruptaki (alüminyum gibi) elementlerin bilinen özelliklerine dayanarak; benzer özelliklerin grupta düzenli değiştiği varsayımıyla.",2,
  "Yalnızca \"komşu elementlere bakarak\" yazan cevap 1 puan; aynı gruptaki elementlerin benzerliğini belirten cevap 2 puan."),
 ("Tahminlerin doğru çıkması, Mendeleyev'in tablosuna olan güveni nasıl etkilemiştir? Bilimsel bilginin özellikleriyle ilişkilendiriniz.","Tahminlerin deneylerle doğrulanması tablonun güvenilirliğini artırmış ve kabul görmesini sağlamıştır. Bilimsel bilgi kanıtlarla desteklendikçe güçlenir; tahmin yapabilen bir model daha çok kabul görür.",2,
  "Güvenin arttığını yazıp kanıtla desteklenme fikrini kurmayan cevap 1 puan.")],"P55")
# O6
GEM["P56"]=("""Three panels side by side, everyday scenes, realistic illustration. Panel 1: a shop front at night with a glowing bright red-orange tube sign bent into a simple wavy decorative shape (no letters). Panel 2: a child holding a bunch of floating party balloons tied with ribbons at a park. Panel 3: a welder in a mask welding two steel pieces; a gas cylinder stands beside him with a hose leading to the welding torch, and a soft protective gas flow surrounds the weld. No text, no numbers, no logos, no letters anywhere.""",["Neon tabela","Helyum balonu","Argonla kaynak"])
o("neden_sonuc","orta",
"Kimya öğretmeni Tülay Hanım, 8A grubundaki neon, helyum ve argonun günlük yaşamda kullanıldığı yerleri gösteren çizimleri sınıfa getiriyor.",
[("Neon, helyum ve argonun periyodik tablodaki ortak yerini ve bu yer nedeniyle beklenen ortak kimyasal özelliklerini yazınız.","Üçü de 8A grubundadır (18. sütun). Aynı gruptaki elementlerin kimyasal özellikleri benzer olduğu için üçü de başka maddelerle kolay kolay tepkime vermez.",2,
  "Grubu doğru yazıp ortak özelliği belirtmeyen cevap 1 puan."),
 ("Kaynak yaparken çevreye argon gönderilmesinin nedenini, argonun kimyasal özelliğiyle açıklayınız.","Argon, kızgın metalle tepkime vermez; kaynak yapılan bölgenin çevresini sarıp havadaki oksijenin kızgın metalle tepkime vermesini önler.",2,
  "Argonun tepkime vermediğini yazıp havayla temasın engellendiğini açıklamayan cevap 1 puan."),
 ("Aynı gruptaki bu üç gazın tabelada farklı renklerde ışık vermesi, \"aynı gruptaki elementlerin özellikleri benzerdir\" ifadesiyle çelişir mi? Açıklayınız.","Çelişmez. Grup benzerliği kimyasal özelliklerle ilgilidir; üçü de tepkime vermeme özelliğini paylaşır. Işığın rengi gibi bazı fiziksel özellikler aynı gruptaki elementlerde farklı olabilir.",3,
  "\"Çelişmez\" deyip kimyasal-fiziksel özellik ayrımını yapan 3 puan; ayrımı yapmadan yalnızca \"benzer ama aynı değil\" diyen cevap 2 puan; \"çelişir\" diyen cevap 0 puan.")],"P56")
# O7
CIZ["P57"]=elkart([("Te","Tellür",52,"kütle 127,6"),("I","İyot",53,"kütle 126,9"),("Ar","Argon",18,"kütle 39,9"),("K","Potasyum",19,"kütle 39,1")])
o("hata_bulma","zor",
"Ödev için kartlar hazırlayan Yiğit, \"Günümüz periyodik tablosunda elementler artan atom kütlesine göre dizilir.\" diye yazıyor. Öğretmeni ona kartlardaki atom numaralarını ve atom kütlelerini incelemesini öneriyor.",
[("Yiğit'in ifadesindeki hatayı kartlardan bir örnekle gösteriniz ve ifadenin doğrusunu yazınız.","Argonun atom numarası 18, potasyumunki 19'dur; potasyum argondan sonra gelir. Oysa argonun atom kütlesi (39,9) potasyumunkinden (39,1) büyüktür. Doğrusu: Günümüz periyodik tablosunda elementler artan atom numarasına göre dizilir.",3,
  "Doğru ifadeyi yazan 1 puan; kartlardan doğru bir çifti (Te-I ya da Ar-K) seçen 1 puan; numara ve kütle karşılaştırmasını açıkça yapan 1 puan alır."),
 ("Elementler atom kütlesine göre dizilseydi argon ile potasyum hangi gruplara düşerdi? Bunun neden sorun olacağını açıklayınız.","Potasyum argondan önce gelir; potasyum soy gazların (8A) sütununa, argon 1A sütununa düşerdi. Potasyum soy gazlara değil lityum ve sodyuma benzediği için benzer elementler aynı grupta toplanamazdı.",2,
  "Yer değişimini yazıp benzerlik sorununu açıklamayan cevap 1 puan."),
 ("Mendeleyev atom numarasını bilmediği hâlde tellür ile iyotun sırasını nasıl doğru kurmuş olabilir?","Atom kütlesi sırasına uymayıp elementlerin özelliklerine bakmıştır; iyotu, benzer olduğu flor, klor ve bromun grubuna yerleştirmek için tellürden sonraya koymuştur.",2,
  "\"Özelliklerine bakarak\" yazıp benzer olduğu grubu belirtmeyen cevap 1 puan.")],"P57")
# O8
CIZ["P58"]=kartlar([("1","Periyodik tablodaki yatay sıralara grup, dikey sütunlara periyot denir."),
 ("2","Her periyot 8 element içerir; bu yüzden tabloda 8 sütun vardır."),
 ("3","Aynı periyottaki elementlerin atom numaraları soldan sağa birer birer artar."),
 ("4","Aynı gruptaki elementlerin kimyasal özellikleri birbirine benzer.")],sutun=1,n=58,renk=("#e8f5e9","#2e7d32"),baslik="Ufuk'un özet notları")
o("hata_bulma","orta",
"Ufuk, \"Grup ve periyotlar nasıl oluşturulur?\" konusunu çalışırken özet notlar çıkarıyor. Öğretmeni notlardaki bazı ifadelerin hatalı olduğunu söylüyor.",
[("Ufuk'un notlarından hatalı olanların numaralarını yazıp her birini düzeltiniz.","1: Yatay sıralar periyot, dikey sütunlar gruptur. 2: Periyotların element sayıları farklıdır (2, 8, 8, 18, 18, 32, 32); tabloda 18 sütun vardır.",3,
  "Her hatalı notu bulup doğru düzelten 1,5 puan; hatalı notu bulup düzeltmeyen 0,5 puan alır. Doğru bir notu hatalı sayan öğrenciden 1 puan düşülür (en düşük 0)."),
 ("3 ve 4 numaralı notlar birlikte düşünüldüğünde, periyodik tablodaki bir elementin yeri hangi iki bilgiyle belirlenir? Açıklayınız.","Periyot ve grup numarasıyla. Periyot, elementin hangi yatay sırada olduğunu (atom numarası sırasını); grup, hangi elementlerle benzer özellik gösterdiğini belirtir.",2,
  "İki bilgiyi yazıp açıklamayan cevap 1 puan."),
 ("3 numaralı notu kullanarak atom numarası 14 olan elementin hangi periyotta ve periyodun kaçıncı elementi olduğunu bulunuz.","3. periyot 11 ile başlar; 14 bu periyodun 4. elementidir (11, 12, 13, 14). Element 3. periyotta, 4A grubundadır.",2,
  "Periyodu doğru bulup sırayı bulamayan cevap 1 puan.")],"P58")
# O9
GEM["P59"]=("""Three sealed glass containers side by side on a white laboratory bench, realistic illustration, behind a safety screen. Container 1: a tall gas jar filled with pale yellow-green gas. Container 2: a small sealed glass ampoule containing a dark red-brown liquid with orange-brown vapour above it. Container 3: a small glass bottle containing shiny dark grey-violet crystals with a faint violet vapour above them. No people, no text, no labels, no numbers.""",["Klor","Brom","İyot"])
o("varsayim","zor",
"Bir kimya laboratuvarında 7A grubundaki klor, brom ve iyot çizimdeki gibi kapalı kaplarda saklanıyor. Laboratuvara yeni başlayan stajyer Nehir, \"Bunlar aynı grupta olsaydı aynı hâlde ve aynı renkte olurlardı.\" diyor.",
[("Çizime göre üç elementin oda koşullarındaki hâllerini ve renklerini yazınız.","Klor: sarımsı yeşil gaz. Brom: kırmızımsı kahverengi sıvı. İyot: koyu gri-mor katı kristaller.",2,
  "Üç elementten ikisini doğru yazan cevap 1 puan."),
 ("Nehir'in düşüncesini değerlendiriniz; aynı gruptaki elementlerde neyin benzer olması beklenir?","Nehir'in düşüncesi yanlıştır. Aynı gruptaki elementlerde benzer olması beklenen kimyasal özelliklerdir (örneğin metallerle benzer biçimde tepkime vermeleri); hâl ve renk gibi fiziksel özellikler farklı olabilir.",3,
  "Düşüncenin yanlış olduğunu söyleyip kimyasal özelliklerin benzer olduğunu açıklayan 3 puan; yalnız \"yanlıştır\" diyen 1 puan."),
 ("Aynı grupta ve klordan bir periyot yukarıda bulunan florun, klor gibi metallerle tepkime verip vermeyeceğini tahmin ediniz; gerekçenizi yazınız.","Flor da metallerle tepkime verir; flor klorla aynı grupta (7A) olduğu için kimyasal özellikleri klorunkine benzer.",2,
  "Doğru tahmini yapıp grup gerekçesini yazmayan cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=iskelet(kisa=True,num="A",dolu={(1,1):"1",(2,1):"3",(2,3):"5",(2,8):"10",(3,1):"11",(3,5):"15",(4,2):"20"},soru={(2,6):"?1",(3,8):"?2",(4,1):"?3"},gen=(4.4,2.9))
o("karsilastirma","kolay",
"Periyodik tablonun A gruplarını ve ilk dört periyodunu gösteren bir iskelette bazı hücrelere elementlerin atom numaraları yazılmış, üç hücre ise ?1, ?2 ve ?3 ile işaretlenmiştir.",
[("?1, ?2 ve ?3 ile gösterilen hücrelere yazılması gereken atom numaralarını bulunuz.","?1 = 8 (2. periyot 6A), ?2 = 18 (3. periyot 8A), ?3 = 19 (4. periyot 1A).",3,
  "Her doğru atom numarası 1 puan."),
 ("?1'e gelen element ile hangi atom numarasına sahip element aynı gruptadır? İskeletten yararlanarak bulunuz ve gerekçesini yazınız.","16; ?1 (8) 2. periyodun 6A grubundadır. 3. periyodun 6A grubundaki element 11, 12, 13, 14, 15, 16 sırasıyla 16'dır; ikisi aynı sütunda alt alta yer alır.",2,
  "16'yı bulup gerekçe yazmayan cevap 1 puan."),
 ("İskelette 1 numaralı elementin bulunduğu periyotta neden yalnızca iki hücre vardır? Bu periyodun ikinci elementinin atom numarasını yazınız.","1. periyotta yalnızca iki element (atom numarası 1 ve 2) bulunur; bu yüzden iki hücre vardır. İkinci elementin atom numarası 2'dir ve 8A grubundadır.",2,
  "Atom numarasını doğru yazıp periyodun iki element içerdiğini açıklamayan cevap 1 puan.")],"P60")
# O11
GEM["P61"]=("""A tall apartment building seen straight from the front, simple flat illustration. The top floor has only two flats, one at the far left and one at the far right, with empty space (a rooftop terrace) between them. The next two floors each have two flats on the left and six flats on the right, with a wide inner courtyard gap in the middle. The lower floors are complete with a continuous row of many flats from left to right. Each vertical column of flats has balconies painted in the same colour from top to bottom (each column a different colour). No text, no numbers, no signs.""",[])
o("model_benzetme","orta",
"Mimarlık öğrencisi Pınar, periyodik tablodan esinlenerek çizimdeki apartmanı tasarlıyor. Apartmanda aynı dikey sıradaki dairelerin balkonları aynı renge boyanmıştır.",
[("Apartmandaki katlar ve aynı renkli dikey daire sıraları periyodik tablodaki hangi kavramlara karşılık gelir? Açıklayınız.","Katlar periyotlara (yatay sıralar), aynı renkli dikey daire sıraları gruplara (dikey sütunlar) karşılık gelir. Aynı renk, aynı gruptaki elementlerin benzer özelliklerini temsil eder.",2,
  "İki eşleştirmeden yalnız birini doğru yapan cevap 1 puan."),
 ("Apartmanın en üst katında iki daire bulunması ve alttaki iki katın ortasında boşluk olması, periyodik tablonun hangi özelliklerini yansıtır?","En üst kat 1. periyodu yansıtır; bu periyotta yalnızca iki element vardır. Alttaki iki kattaki boşluk, 2. ve 3. periyotlarda 8'er element bulunduğu, B gruplarının bu periyotlarda yer almadığı için oluşur.",3,
  "En üst katı doğru açıklayan 1,5 puan; ortadaki boşluğu doğru açıklayan 1,5 puan alır."),
 ("Bu benzetmenin periyodik tabloyu açıklamakta yetersiz kaldığı bir noktayı yazınız.","Örnek: Apartmanda daireler ve kişiler değişebilir, bir daireye istenen kişi taşınabilir; periyodik tabloda bir elementin yeri atom numarasıyla kesin olarak belirlenir. Ya da apartmandaki aynı renkli balkonlar gerçek bir benzerliği göstermez; gruptaki elementler gerçekten benzer kimyasal özellik gösterir.",2,
  "Yetersizliği yazıp periyodik tablodaki doğru durumu belirtmeyen cevap 1 puan.")],"P61")
# O12
CIZ["P62"]=tabloG(["Ölçüt","Mendeleyev'in tablosu (1869)","Günümüz periyodik tablosu"],
 [["Sıralama ölçütü","artan atom kütlesi","(1)"],["Benzer elementlerin yeri","aynı sütunda alt alta","aynı sütunda alt alta"],["Bilinmeyen elementler","boşluk bırakılmıştı","(2)"],["Soy gazlar","(3)","18. sütunda (8A)"]],gen=(6,2.4),fs=9.5,n=22)
o("karsilastirma","orta",
"Ünite sonu tekrarında öğretmen, Mendeleyev'in tablosu ile günümüz periyodik tablosunu karşılaştıran bir çizelge hazırlıyor ve bazı hücreleri (1), (2) ve (3) ile boş bırakıyor.",
[("(1), (2) ve (3) ile gösterilen boşluklara yazılması gerekenleri yazınız.","(1) artan atom numarası; (2) boşlukların büyük bölümü sonradan bulunan elementlerle doldu, tablo 118 elemente ulaştı; (3) bulunmamıştı, tabloda yer almıyordu.",3,
  "Her doğru boşluk 1 puan."),
 ("Çizelgeye göre iki tablonun ortak yönü nedir? Bu ortak yönün periyodik tablonun adıyla ilişkisini açıklayınız.","İki tabloda da benzer özellikteki elementler aynı sütunda alt alta yer alır. Elementler sıralandığında benzer özellikler belirli aralıklarla tekrarlandığı için tablo \"periyodik\" adını alır.",2,
  "Ortak yönü yazıp \"periyodik\" adıyla ilişkisini kurmayan cevap 1 puan."),
 ("Günümüz tablosunun Mendeleyev'in tablosundan farklılaşmasını sağlayan iki bilimsel gelişmeyi yazınız.","Soy gazların bulunması ve yeni bir grup olarak eklenmesi; Moseley'in atom numarasını ortaya koyması (ayrıca yeni elementlerin bulunması).",2,
  "Her doğru gelişme 1 puan.")],"P62")
# O13
o("varsayim","zor",
"Bir bilim dergisinde, araştırmacıların gelecekte atom numarası 119 ve 120 olan elementleri elde etmeye çalıştığı yazıyor. Dergiyi okuyan Sude, bu elementlerin periyodik tabloya nasıl yerleştirileceğini merak ediyor.",
[("119 ve 120 numaralı elementler elde edilseydi tabloda hangi periyoda ve hangi gruplara yerleşirdi? Gerekçesiyle yazınız.","7. periyot 118 ile tamamlandığı için 119 yeni bir 8. periyodun ilk elementi olarak 1A (1. sütun), 120 ise 2A (2. sütun) grubuna yerleşirdi. Her periyot 1. grupla başlar.",3,
  "Yeni periyot açılacağını yazan 1 puan; her elementin grubunu doğru yazan 1'er puan alır."),
 ("119 numaralı elementin kimyasal davranışı hakkında hangi elementlere bakarak tahmin yapılabilir? Neden?","1A grubundaki lityum, sodyum, potasyum gibi elementlere bakılarak tahmin yapılabilir; çünkü aynı gruptaki elementlerin kimyasal özellikleri benzerdir.",2,
  "Grubu doğru belirtip gerekçe yazmayan cevap 1 puan."),
 ("Bu durum, Mendeleyev'in yaptığı tahminlere nasıl benzer?","Mendeleyev de tablosundaki boş yerlere gelecek elementlerin özelliklerini, aynı gruptaki komşu elementlere bakarak tahmin etmişti. Periyodik tablo, henüz bulunmamış elementler hakkında tahmin yapmaya imkân verir.",2,
  "Benzerliği yazıp grup komşularına dayalı tahmin fikrini kurmayan cevap 1 puan.")])
# O14 — deney tasarlatan
o("deney_tasarimi","orta",
"Fen öğretmeni Gamze Hanım, sınıfın periyodik tablonun nasıl oluşturulduğunu kendi deneyimleriyle anlaması için bir etkinlik tasarlamalarını istiyor. Sınıfın elinde ilk 20 elementin kartları var; her kartta yalnızca atom numarası, oda koşullarındaki hâli ve tepkime verme durumu yazılıdır, adlar ve semboller yazılı değildir.",
[("Kartlarla periyodik tabloya benzer bir düzen kurmak için izlenecek adımları sırasıyla yazınız.","1) Kartları atom numarasına göre küçükten büyüğe sıralamak. 2) Kartları sırayla soldan sağa dizmek; benzer özellikte bir element geldiğinde yeni satıra geçip onu benzer olduğu kartın altına koymak. 3) Satırları (periyotları) ve sütunları (grupları) adlandırmak.",3,
  "Atom numarasına göre sıralamayı yazan 1 puan; benzer özellikte yeni satıra geçmeyi yazan 1 puan; satır ve sütunları periyot-grup olarak adlandıran 1 puan alır."),
 ("Etkinliğin sonunda öğrencilerin \"aynı sütundaki elementler benzerdir\" sonucuna ulaşıp ulaşmadığını anlamak için hangi soruları sorarsınız? İki soru yazınız.","Örnek: \"Aynı sütundaki kartlarda hangi özellikler ortak?\", \"Aynı satırdaki kartların özellikleri benzer mi?\", \"Atom numarası 19 olan yeni bir kart hangi sütuna gider, neden?\"",2,
  "Her uygun soru 1 puan; sonucu doğrudan söyleyen ya da evet-hayır ile yanıtlanıp gerekçe istemeyen soru 0,5 puandır."),
 ("Kartlarda adlar ve semboller yazılı olmamasının etkinliğe katkısı nedir?","Öğrenciler ezberledikleri bilgilere dayanmak yerine yalnızca verilere (atom numarası ve özellikler) bakarak düzen kurar; bu, bilim insanlarının tabloyu verilerden oluşturma sürecine benzer.",2,
  "Ezberden uzaklaşmayı yazıp bilim insanlarının süreciyle ilişki kurmayan cevap 1 puan.")])
# O15 — çözüm tasarlatan
o("deney_tasarimi","zor",
"Okul laboratuvarında kapalı tüplerde saklanan 20 element örneği bir dolapta karışık biçimde duruyor. Laboratuvar sorumlusu öğretmen İbrahim Bey, öğrencilerden örneklerin hem kolay bulunacağı hem de periyodik tablonun mantığını öğreteceği bir dolap düzeni tasarlamalarını istiyor. Dolabın raflarına istenen sayıda bölme yapılabiliyor.",
[("Dolabın raflarını ve bölmelerini periyodik tabloya göre nasıl düzenlersiniz? Raf sayısını ve her raftaki bölme sayısını gerekçesiyle yazınız.","Atom numarası 1-20 olan elementler için 4 raf: en üst rafta 2 bölme (1 ve 2), ikinci ve üçüncü raflarda 8'er bölme (3-10, 11-18), dördüncü rafta 2 bölme (19, 20). Bölmeler, aynı gruptaki elementler alt alta gelecek biçimde hizalanır; raflar periyotlara, dikey hizalar gruplara karşılık gelir.",3,
  "Raf-periyot eşleştirmesini yapan 1 puan; raflardaki element sayılarını doğru veren 1 puan; aynı gruptakilerin alt alta hizalanacağını belirten 1 puan alır."),
 ("Tasarımınızda bir örneğin yerinin kolay bulunması için hangi iki bilgiyi etiketlere yazarsınız? Neden?","Periyot (raf) numarası ve grup (sütun) numarası; bu iki bilgi bir elementin tablodaki yerini tek başına belirler. Ayrıca atom numarası yazılabilir.",2,
  "İki bilgiyi yazıp gerekçe göstermeyen cevap 1 puan."),
 ("İleride okula 21 numaralı bir element örneği gelirse tasarımınızda nasıl bir değişiklik yapmanız gerekir?","21 numaralı element 4. periyotta, 2. sütundan sonraki ilk B grubundadır (3B). Dördüncü rafta 2A bölmesinin yanına, A gruplarının arasına B grupları için yeni bölmeler eklemek gerekir.",2,
  "4. rafa ekleneceğini yazıp B grubu için yeni bölme gerektiğini belirtmeyen cevap 1 puan.")])
