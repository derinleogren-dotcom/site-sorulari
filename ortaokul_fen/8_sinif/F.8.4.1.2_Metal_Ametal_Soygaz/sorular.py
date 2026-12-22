KOD="F.8.4.1.2"; AD="Elementleri periyodik tablo üzerinde metal, yarımetal ve ametal olarak sınıflandırır."
from ciz import *
import textwrap
import matplotlib.patches as mp, matplotlib.ticker

# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
SEM={1:{1:"H",18:"He"},2:{1:"Li",2:"Be",13:"B",14:"C",15:"N",16:"O",17:"F",18:"Ne"},
     3:{1:"Na",2:"Mg",13:"Al",14:"Si",15:"P",16:"S",17:"Cl",18:"Ar"},
     4:dict(zip(range(1,19),"K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr".split())),
     5:dict(zip(range(1,19),"Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe".split()))}
_YM={"B","Si","Ge","As","Sb","Te"}; _A={"H","C","N","O","F","P","S","Cl","Se","Br","I"}; _S={"He","Ne","Ar","Kr","Xe"}
def sinif(s): return "Y" if s in _YM else "A" if s in _A else "S" if s in _S else "M"
RENK={"M":"#90caf9","Y":"#ffcc80","A":"#a5d6a7","S":"#ce93d8","":"white","G":"#e0e0e0"}
ADI={"M":"Metal","Y":"Yarı metal","A":"Ametal","S":"Soygaz"}
def tablo(baslik,satir,gen=(5.4,2.2),renk=None,fs=9):
    """Sütun genişliği içeriğe göre; uzun hücreler iki satıra kırılır; figüre sığar."""
    def f(ax):
        ax.axis("off"); n=len(baslik)
        sar=lambda t,w: textwrap.fill(str(t),w) if len(str(t))>w else str(t)
        ul=[max(min(len(str(baslik[j])),12),*(len(str(r[j])) for r in satir)) for j in range(n)]
        lim=[min(u,22) for u in ul]
        B=[sar(b,max(l,len(str(b))//2+2)) for b,l in zip(baslik,lim)]; R=[[sar(c,l) for c,l in zip(r,lim)] for r in satir]
        w=[l+2 for l in lim]; w=[x/sum(w) for x in w]
        satirlar=[B]+R; ls=[max(str(c).count("\n")+1 for c in r)+.35 for r in satirlar]; U=sum(ls)
        ax.figure.set_size_inches(gen[0],max(gen[1]*.8,.24*U+.3))
        t=ax.table(cellText=R,colLabels=B,loc="center",cellLoc="center",colWidths=w,bbox=[0,0,1,1])
        for (i,j),c in t.get_celld().items(): c.set_height(ls[i]/U)
        t.auto_set_font_size(False); t.set_fontsize(fs)
        for (i,j),c in t.get_celld().items():
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35"):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3)

def pt(harf=None,boya=None,sembol=False,cizgi=True,per=4,lejant=None,isaret=(),baslik="",gen=(6,2.9)):
    """Periyodik tablo iskeleti. harf {(p,g):'X'}; boya None|'hepsi'|{(p,g):sınıf} (hepsi + düzeltme);
       isaret: gri taranacak hücreler; lejant: gösterilecek sınıflar."""
    harf=harf or {}
    def f(ax):
        for p in range(1,per+1):
            for g,s in SEM[p].items():
                c="white"
                if boya=="hepsi": c=RENK[sinif(s)]
                elif isinstance(boya,dict): c=RENK[boya.get((p,g),sinif(s))]
                if (p,g) in isaret: c="#bdbdbd"
                ax.add_patch(Rectangle((g-1,-p),1,1,fc=c,ec="#555",lw=.8))
                if (p,g) in harf: ax.text(g-.5,-p+.5,harf[(p,g)],ha="center",va="center",fontsize=10,weight="bold")
                elif sembol: ax.text(g-.5,-p+.5,s,ha="center",va="center",fontsize=8.5)
        for g in range(1,19): ax.text(g-.5,.25 if g not in (1,18) else .25,str(g),ha="center",va="bottom",fontsize=7.5,color="#444")
        for p in range(1,per+1): ax.text(-.25,-p+.5,str(p),ha="right",va="center",fontsize=8,color="#444")
        ax.text(-.25,.3,"Periyot",ha="right",va="bottom",fontsize=7.5,color="#444")
        if cizgi:
            xs=[12,12,13,13,14,14][:6]; ys=[-1,-2,-2,-4,-4,-5]
            P=[(12,-1),(12,-2),(13,-2),(13,-4)]+([(14,-4),(14,-5)] if per>=5 else [])
            ax.plot([a for a,b in P],[b for a,b in P],c="#c62828",lw=3,zorder=5,solid_capstyle="round")
        yb=-per-.35
        if lejant:
            for i,k in enumerate(lejant):
                x=1+i*4.4; ax.add_patch(Rectangle((x,yb-.75),.7,.6,fc=RENK[k],ec="#555")); ax.text(x+.9,yb-.45,ADI[k],va="center",fontsize=9)
        if baslik: ax.set_title(baslik,fontsize=9.5)
        ax.set_xlim(-1.6,18.2); ax.set_ylim(yb-(1.0 if lejant else .1),1.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)

def serit(p=3,goster=None,baslik=""):
    """Bir periyodun şeridi, sembol + sınıf rengi."""
    def f(ax):
        G=sorted(SEM[p]);
        for i,g in enumerate(G):
            s=SEM[p][g]; ax.add_patch(Rectangle((i,0),1,1,fc=RENK[sinif(s)] if goster!="beyaz" else "white",ec="#444"))
            ax.text(i+.5,.62,s,ha="center",va="center",fontsize=11,weight="bold"); ax.text(i+.5,.2,f"{g}. grup",ha="center",va="center",fontsize=7.5)
        if goster!="beyaz":
            for j,k in enumerate("MYAS"):
                x=j*2.05; ax.add_patch(Rectangle((x,-.75),.4,.4,fc=RENK[k],ec="#555")); ax.text(x+.5,-.55,ADI[k],va="center",fontsize=8.5)
        if baslik: ax.set_title(baslik,fontsize=9.5)
        ax.set_xlim(-.1,len(G)+.1); ax.set_ylim(-.9,1.1); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5.6,1.9))

def yigin(kat,seri,adlar,renk,yl,baslik="",gen=(5.4,3.0)):
    def f(ax):
        alt=[0]*len(kat)
        for s,a,c in zip(seri,adlar,renk):
            ax.bar(kat,s,bottom=alt,color=c,ec="#333",label=a)
            for i,v in enumerate(s):
                if v: ax.text(i,alt[i]+v/2,str(v),ha="center",va="center",fontsize=9)
            alt=[x+y for x,y in zip(alt,s)]
        ax.set_ylabel(yl); ax.legend(fontsize=8.5,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
        ax.set_ylim(0,max(alt)*1.08); ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
        if baslik: ax.set_title(baslik,fontsize=9.5)
    return (f,gen)

def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.2,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.5,5.0,8.5]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=17,fs=8.6); k+=1
                hed=[(X[lv+1]-1.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.05,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if et=="D" else -.2),et,ha="center",va="center",fontsize=8.5,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.65,"Çıkış",ha="center",fontsize=8,weight="bold")
    return (f,(9.6,5.2))

def venn(sol,orta,sag,b1,b2):
    def f(ax):
        ax.set_xlim(-3.8,3.8); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-1.0,0),2.0,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((1.0,0),2.0,fc="#c8e6c9",ec="#2e7d32",alpha=.55,lw=1.5))
        ax.text(-1.8,2.15,b1,ha="center",fontsize=10,weight="bold"); ax.text(1.8,2.15,b2,ha="center",fontsize=10,weight="bold")
        for xs,L_,w in ((-1.95,sol,13),(0,orta,11),(1.95,sag,13)):
            for i,t in enumerate(L_): ax.text(xs,.9-.75*i,textwrap.fill(t,w),ha="center",va="center",fontsize=8.6)
    return (f,(5.8,3.8))

def devre(paneller,gen=None):
    """panel: (pil sayısı, örnek adı, örnek uzunluğu yazısı, parlaklık 0..1, etiket)"""
    def f(ax):
        x0=0
        for npil,orn,uz,par,et in paneller:
            W=4.2
            ax.plot([x0,x0,x0+W,x0+W],[1.2,3,3,1.2],c="#333",lw=1.6)
            for i in range(npil):
                bx=x0+.5+i*.75; ax.add_patch(Rectangle((bx,2.75),.6,.5,fc="#ffd54f",ec="#333",zorder=3)); ax.add_patch(Rectangle((bx+.6,2.88),.08,.24,fc="#333",zorder=3))
            ax.text(x0+.5+npil*.375,3.45,f"{npil} pil",ha="center",fontsize=9)
            cx=x0+W-.9; ax.add_patch(mp.Circle((cx,3),.32,fc="#fff59d" if par>0 else "white",ec="#333",lw=1.3,zorder=3))
            if par>0:
                for a in np.linspace(0,2*np.pi,9)[:-1]:
                    L_=.18+.35*par; ax.plot([cx+.38*np.cos(a),cx+(.38+L_)*np.cos(a)],[3+.38*np.sin(a),3+(.38+L_)*np.sin(a)],c="#f9a825",lw=1.4,zorder=2)
            ax.plot([x0,x0+1.2],[1.2,1.2],c="#333",lw=1.6); ax.plot([x0+W-1.2,x0+W],[1.2,1.2],c="#333",lw=1.6)
            ax.add_patch(mp.Circle((x0+1.2,1.2),.09,fc="#333")); ax.add_patch(mp.Circle((x0+W-1.2,1.2),.09,fc="#333"))
            ax.add_patch(Rectangle((x0+1.2,1.08),W-2.4,.24,fc="#b0bec5",ec="#333",zorder=3))
            ax.text(x0+W/2,.75,orn,ha="center",va="top",fontsize=9); ax.text(x0+W/2,.35,uz,ha="center",va="top",fontsize=9)
            ax.text(x0+W/2,-.25,et,ha="center",va="top",fontsize=11,weight="bold")
            x0+=W+.9
        ax.set_xlim(-.3,x0-.6); ax.set_ylim(-.8,4.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (2.9*len(paneller),2.8))

def anahtar(kutular,oklar,xl=(0,10),yl=(0,6),gen=(6,3.4)):
    """kutular: {ad:(x,y,yazi,renk)}; oklar: [(a,b,etiket)]"""
    def f(ax):
        for k,(x,y,t,c) in kutular.items(): _kutu(ax,x,y,t,fc=c,ec="#555",fs=9,w=22)
        for a,b,et in oklar:
            (x1,y1),(x2,y2)=kutular[a][:2],kutular[b][:2]
            ax.annotate("",(x2,y2+.42 if y2<y1 else y2),(x1,y1-.42 if y2<y1 else y1),arrowprops=dict(arrowstyle="-|>",lw=1.2,color="#555",shrinkA=6,shrinkB=6))
            ax.text((x1+x2)/2+.15,(y1+y2)/2,et,fontsize=9,weight="bold",color="#2e7d32" if et=="Evet" else "#c62828",ha="left",va="center",
                    bbox=dict(fc="white",ec="none",pad=.5))
        ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis("off")
    return (f,gen)

def tanecik_kutu(kutular,gen=None):
    """kutular: [(etiket, tür)] tür: 'tek' (tek atomlu gaz), 'iki' (iki atomlu molekül), 'metal' (sıkı dizilmiş atomlar), 'kristal'"""
    rnd=np.random.RandomState(4)
    def f(ax):
        for i,(et,tur) in enumerate(kutular):
            x0=i*3.4; ax.add_patch(Rectangle((x0,0),3,3,fc="white",ec="#333",lw=1.5))
            if tur=="tek":
                for (x,y) in [(.5,.6),(1.6,2.3),(2.4,1.0),(.8,2.2),(1.9,1.4),(2.5,2.5),(1.2,.4)]: ax.add_patch(mp.Circle((x0+x,y),.16,fc="#ce93d8",ec="#333"))
            elif tur=="iki":
                for (x,y,a) in [(.6,.6,.3),(1.8,2.3,1.2),(2.3,1.0,2.2),(.8,2.1,.8),(1.6,1.4,0)]:
                    for s in (-1,1): ax.add_patch(mp.Circle((x0+x+s*.15*np.cos(a),y+s*.15*np.sin(a)),.16,fc="#ef9a9a",ec="#333"))
            elif tur=="metal":
                for r in range(5):
                    for c in range(5): ax.add_patch(mp.Circle((x0+.38+c*.56,.38+r*.56),.26,fc="#90caf9",ec="#333"))
            elif tur=="kristal":
                for r in range(4):
                    for c in range(4):
                        ax.add_patch(mp.Circle((x0+.5+c*.67,.5+r*.67),.2,fc="#fff176",ec="#333"))
                        if c<3: ax.plot([x0+.7+c*.67,x0+.97+c*.67],[.5+r*.67]*2,c="#333",lw=1)
            ax.text(x0+1.5,-.25,et,ha="center",va="top",fontsize=11,weight="bold")
        ax.set_xlim(-.2,len(kutular)*3.4-.2); ax.set_ylim(-.8,3.2); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (1.6*len(kutular)+.4,2.3))

def kasaba(gen=(6,3.0)):
    """Periyodik tabloyu kasaba haritasına benzeten model: 4 bölge, numaralı."""
    def f(ax):
        mav,tur,yes,mor="#bbdefb","#ffe0b2","#c8e6c9","#e1bee7"
        def blok(c,hs,fc):
            for (x,y) in hs: ax.add_patch(Rectangle((x,y),1,1,fc=fc,ec=fc,lw=0))
        P={1:[1,18],2:[1,2]+list(range(13,19)),3:[1,2]+list(range(13,19)),4:list(range(1,19))}
        for p,gs in P.items():
            for g in gs:
                s=SEM[p][g]; k=sinif(s); fc={"M":mav,"Y":tur,"A":yes,"S":mor}[k]
                ax.add_patch(Rectangle((g-1,-p),1,1,fc=fc,ec="white",lw=.6))
        for p in (1,2,3,4): ax.add_patch(Rectangle((17,-p),1,1,fc="none",ec="#6a1b9a",lw=3.2,hatch=""))
        ax.plot([17,17,18,18,17],[0,-4,-4,0,0],c="#4a148c",lw=4,zorder=6)
        for i in range(9): ax.add_patch(Rectangle((17.05,-.32-i*.42),.22,.22,fc="#4a148c",zorder=7))
        P2=[(12,-1),(12,-2),(13,-2),(13,-4)]; ax.plot([a for a,b in P2],[b for a,b in P2],c="#795548",lw=5,zorder=5)
        for (x,y,t) in [(4.5,-3.3,"1"),(13.5,-2.6,"2"),(15,-1.6,"3"),(17.5,-4.5,"4")]:
            ax.text(x,y,t,ha="center",va="center",fontsize=12,weight="bold",bbox=dict(boxstyle="circle,pad=.3",fc="white",ec="#333"),zorder=8)
        ax.text(4,-.5,"Kasaba haritası",fontsize=10,weight="bold",va="center")
        ax.add_patch(Rectangle((0,-5.6),1,.45,fc="#795548")); ax.text(1.2,-5.38,"Merdivenli sokak",fontsize=9,va="center")
        ax.add_patch(Rectangle((7,-5.6),1,.45,fc="#4a148c")); ax.text(8.2,-5.38,"Sur",fontsize=9,va="center")
        ax.set_xlim(-.3,18.3); ax.set_ylim(-5.8,.2); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
CIZ["P01"]=pt(harf={(3,1):"X",(3,14):"Y",(3,16):"Z",(3,18):"T"},per=4)
q("karsilastirma","görselli","kolay",
"Nur Öğretmen, tahtaya astığı boş periyodik tablonun 3. periyodundaki dört kutuya X, Y, Z ve T kartlarını yapıştırıyor. Tablodaki kalın kırmızı basamaklı çizgi, metallerle ametaller arasındaki sınırı göstermektedir.\n\n**Tablodaki kartların temsil ettiği elementler hangi seçenekte doğru sınıflandırılmıştır?**",
["X: metal · Y: yarı metal · Z: ametal · T: soygaz",
 "X: metal · Y: ametal · Z: yarı metal · T: soygaz",
 "X: ametal · Y: yarı metal · Z: metal · T: soygaz",
 "X: metal · Y: yarı metal · Z: soygaz · T: ametal"],
[None,"Y basamak çizgisinin hemen sağındaki kutudadır; çizgi boyunca dizilen elementler yarı metaldir, Z ise çizginin daha sağındadır.",
 "Sınıflar tablonun iki ucu ters çevrilerek eşleştirilmiştir; tablonun solundaki 1. grup kutusu metallere aittir.",
 "18. grup soygazların grubudur; T son sütunda, Z ise 16. gruptadır."],
"Tabloda X 1. grupta, yani tablonun en solundadır; hidrojen dışındaki 1. grup elementleri metaldir. Y, 14. grupta basamak çizgisinin hemen sağında durduğu için yarı metaldir; Z çizginin daha sağında, 16. gruptadır ve ametaldir. T en sağdaki 18. sütundadır; bu sütun soygazlarındır. B seçeneği çizgiye bitişik kutu ile ondan uzaktaki kutuyu karıştırır.","P01")
# 2
CIZ["P02"]=yigin(["1. periyot","2. periyot","3. periyot","4. periyot"],[[0,2,3,13],[0,1,1,2],[1,4,3,2],[1,1,1,1]],
                 ["Metal","Yarı metal","Ametal","Soygaz"],[RENK["M"],RENK["Y"],RENK["A"],RENK["S"]],"Element sayısı",gen=(5.4,3.2))
q("veri_yorumlama","grafikli","orta",
"Fen kulübündeki Doruk, periyodik tablonun ilk dört periyodundaki elementleri tek tek sayıyor ve her periyotta hangi sınıftan kaç element bulunduğunu üst üste çubuklarla gösteriyor.\n\n**Doruk'un grafiğinden aşağıdaki sonuçlardan hangisi çıkarılabilir?**",
["Her periyotta bir soygaz vardır ve metal sayısı periyot numarasıyla birlikte artar.",
 "Her periyotta ametal sayısı metal sayısından fazladır.",
 "Yarı metaller yalnızca 2. ve 3. periyotlarda bulunur.",
 "1. periyotta metal ve ametal sayıları birbirine eşittir."],
[None,"3. periyotta ametal ve metal sayıları eşittir (3), 4. periyotta metal sayısı (13) ametal sayısının (2) çok üstündedir.",
 "4. periyotta da 2 yarı metal vardır; grafikte turuncu bölüm 4. periyotta da görünür.",
 "1. periyotta hiç metal yoktur; bu periyotta yalnız bir ametal (hidrojen) ve bir soygaz (helyum) bulunur."],
"Grafikte mor bölüm her periyotta 1'dir; yani her periyot bir soygazla biter. Mavi bölümler 0, 2, 3 ve 13 olarak periyot numarasıyla birlikte artmaktadır. B seçeneği yalnız 2. periyot için doğrudur; 3. periyotta sayılar eşit, 4. periyotta metaller çok fazladır.","P02")
# 3
CIZ["P03"]=pt(boya={(1,1):"M"},sembol=True,per=3,lejant="MYAS",gen=(6,2.7))
q("hata_bulma","görselli","orta",
"Selin, ödevi için periyodik tablonun ilk üç periyodunu çizip elementleri sınıflarına göre boyuyor. Öğretmeni, boyamada yalnızca bir elementin yanlış renkte olduğunu söylüyor.\n\n**Selin'in boyamasındaki hata hangi elementle ilgilidir?**",
["1. grupta yer aldığı için metal renginde boyanan hidrojen",
 "Basamak çizgisinin solunda kaldığı için metal renginde boyanan alüminyum",
 "Basamak çizgisinin yanında olduğu için yarı metal renginde boyanan bor",
 "18. grupta yer aldığı için soygaz renginde boyanan helyum"],
[None,"Alüminyum 13. grupta çizginin solundadır ve metaldir; mavi boyanması doğrudur.",
 "Bor, basamak çizgisi boyunca dizilen yarı metallerdendir; turuncu boyanması doğrudur.",
 "Helyum 18. grubun ilk elementidir ve soygazdır; mor boyanması doğrudur."],
"Tabloda hidrojen 1. grupta durduğu için metallerle aynı maviye boyanmıştır. Oysa hidrojen 1. grupta yer almasına rağmen bir ametaldir; bu grubun metal olmayan tek elementidir. Alüminyum, bor ve helyumun renkleri tablodaki konumlarıyla uyumludur. Bir elementin sınıfını yalnız grup numarasıyla belirlemek bu tür hatalara yol açar.","P03")
# 4
q("neden_sonuc","bağlam","orta",
"Hat sanatçısı Nihal, küçük bir altın parçasını çekiçle döverek ışığı geçirecek kadar ince bir yaprağa dönüştürüyor. Aynı işlemi bir kükürt parçasında denediğinde parça ilk vuruşta dağılıyor.\n\n**İki elementin çekiç altında farklı davranmasının nedeni hangisidir?**",
["Altın işlenebilen bir metal, kükürt kırılgan bir ametaldir.",
 "Altın elektriği ileten bir metal, kükürt iletmeyen bir ametaldir.",
 "Altın parlak görünüşlü bir ametal, kükürt mat bir metaldir.",
 "Altın sert bir yarı metal, kükürt yumuşak bir soygazdır."],
[None,"Bilgi doğrudur ama çekiç altındaki davranışı açıklamaz; iletkenlik ince yaprak olmanın nedeni değildir.",
 "Sınıflar ters yazılmıştır; altın metal, kükürt ametaldir.",
 "Altın yarı metal değildir; soygazlar oda koşulunda gazdır, kükürt ise katıdır."],
"Metaller dövüldüğünde kırılmadan ince levha hâline gelebilir; altın bunun en belirgin örneklerindendir. Katı ametaller ise kırılgandır; kükürt darbe alınca ufalanır. Gözlemdeki fark işlenebilirlikten kaynaklanır. B seçeneğindeki bilgi doğru olsa da elektrik iletkenliği, bir elementin çekiç altında yassılaşmasının nedeni değildir.",kurgu="KG17")

# 5
CIZ["P04"]=tablo(["Örnek","Görünüş","Çekiçle vurulunca","Elektrik iletkenliği","Hâli (oda koşulu)"],
   [["K","parlak, gri","yassılaşır","çok iyi","katı"],["L","mat, sarı","ufalanır","iletmez","katı"],
    ["M","parlak, koyu gri","kırılır","az iletir","katı"],["N","renksiz","—","iletmez","gaz"]],gen=(6,2.0))
q("veri_yorumlama","tablolu","orta",
"Bir elektronik firmasının laboratuvarında teknisyen, etiketleri silinmiş dört element örneğini inceleyip gözlemlerini tabloya yazıyor. Firmanın bilgisayar yongalarında kullandığı silisyum bir yarı metaldir.\n\n**Tablodaki örneklerden hangisi silisyumla aynı sınıfta olabilir?**",
["M","K","L","N"],
[None,"K parlaktır, dövülünce yassılaşır ve elektriği çok iyi iletir; bunlar metallerin özellikleridir.",
 "L mat, ufalanan ve elektriği iletmeyen bir katıdır; ametallere benzer.",
 "N oda koşulunda gazdır; yarı metallerin hepsi oda koşulunda katıdır."],
"Yarı metaller metallerle ametaller arasında özellik gösterir: parlak olabilirler ama dövülünce yassılaşmaz, kırılırlar; elektriği metallerden az, ametallerden iyi iletirler. Tabloda bu özelliklerin hepsini taşıyan örnek M'dir: parlak, kırılgan ve elektriği az iletiyor. K'nin parlaklığı da dikkat çeker, ancak yassılaşıp elektriği çok iyi iletmesi onu metal yapar.","P04")
# 6
CIZ["P05"]=kasaba()
q("model_benzetme","görselli","orta",
"Ayşe Öğretmen, periyodik tablonun ilk dört periyodunu bir kasabanın haritasına benzetiyor. Haritada bölgeler numaralanmış, 4 numaralı bölgenin çevresi kalın bir surla kapatılmıştır.\n\n**Haritadaki sur, 4 numaralı bölgedeki elementlerin hangi özelliğini anlatır?**",
["Tepkimeye girme eğilimlerinin çok az olmasını",
 "Elektriği ve ısıyı çok iyi iletmelerini",
 "Oda koşulunda katı ve kırılgan olmalarını",
 "Tel ve levha hâline getirilebilmelerini"],
[None,"Elektriği ve ısıyı iyi iletmek metallerin özelliğidir; metaller haritanın en büyük bölgesi olan 1 numarada yer alır.",
 "4 numaralı bölge 18. gruptur; buradaki elementlerin hepsi oda koşulunda gazdır.",
 "Tel ve levha hâline gelebilmek metallere özgüdür; sur, bölgenin dışarıyla bağının kopukluğunu anlatır."],
"Haritada 4 numaralı bölge en sağdaki tek sütundur; bu sütun periyodik tablonun 18. grubu, yani soygazlardır. Sur, bölgedekilerin dışarıyla \"ilişki kurmamasını\" anlatır; bu da soygazların başka elementlerle tepkimeye girme eğiliminin yok denecek kadar az olmasına karşılık gelir. B ve D seçenekleri 1 numaralı bölgedeki metallerin özellikleridir.","P05",kurgu="KG12",islev="Öğrenci surla çevrili bölgenin tablodaki yeri bilgisini yalnız görselden alır.")
# 7
GEM["P06"]=("""Four square panels side by side, each showing one element sample on a plain white table, same size scale, straight front view. Panel 1: a coil of thin shiny reddish-orange copper wire, the end of the wire bent into a loop without breaking. Panel 2: a sheet of shiny silver aluminium foil, partly crumpled and folded, very thin. Panel 3: a few shiny grey iron nails, one of them bent into a U shape without cracking. Panel 4: a small heap of dull, pale yellow powder with a few crumbled yellow lumps next to it, clearly broken into small pieces, with no shine at all. No people, no text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Mira, okul laboratuvarındaki malzeme dolabından aldığı dört element örneğini masaya dizip fotoğraflıyor. Her fotoğrafta örneğin görünüşü ve bükülüp bükülmediği izleniyor.\n\n**Fotoğraflanan örneklerden hangisi metallerin genel özelliklerini <u>göstermez</u>?**",
["4. örnek","1. örnek","2. örnek","3. örnek"],
[None,"1. örnek parlak ve tel hâlindedir; ucu kırılmadan bükülmüştür. Bu, metallerin işlenebilirliğini gösterir.",
 "2. örnek parlak ve çok ince levha (folyo) hâlindedir; levha hâline gelebilmek metallere özgüdür.",
 "3. örnekteki çiviler parlaktır ve biri çatlamadan bükülmüştür; bu da bir metal özelliğidir."],
"Metaller genellikle parlaktır ve kırılmadan tel ya da levha hâline getirilebilir. 1, 2 ve 3. fotoğraflardaki örnekler parlaktır; tel, folyo ve bükülmüş çivi bu işlenebilirliği gösterir. 4. örnek ise mat, sarı ve ufalanmış bir tozdur; katı ametallerin mat ve kırılgan olmasıyla uyumludur. Bu örneklerin sarı renkli olanı kükürt gibi bir ametal olabilir.","P06")
# 8
CIZ["P07"]=pt(harf={(4,2):"X",(2,15):"Y",(4,14):"Z",(1,18):"T"},per=4)
q("onculu","öncüllü","orta",
"Bir yayınevinin hazırladığı çalışma kâğıdında periyodik tablonun ilk dört periyodu verilmiş, dört elementin yeri X, Y, Z ve T harfleriyle işaretlenmiştir.\n\nI. X elektriği ve ısıyı iyi iletir.\nII. Y ile T aynı sınıftaki elementlerdir.\nIII. Z, basamaklı çizgi boyunca dizilen yarı metallerdendir.\n\n**Çalışma kâğıdındaki tabloya göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["III de doğrudur; Z 14. grupta çizginin hemen sağında, yarı metallerin bulunduğu yerdedir.",
 "II yanlıştır; Y 15. grupta bir ametal, T ise 18. grupta bir soygazdır.",None,
 "I doğrudur; X 2. grupta yer alan bir metaldir. II ise yanlıştır."],
"X tablonun solunda, 2. gruptadır; bu bölgedeki elementler metaldir ve metaller elektriği, ısıyı iyi iletir (I doğru). Y 2. periyotta 15. gruptadır ve ametaldir; T ise 18. grubun ilk elementi olan bir soygazdır, bu yüzden aynı sınıfta değillerdir (II yanlış). Z, 4. periyotta 14. grupta, basamak çizgisinin hemen sağındadır ve yarı metaldir (III doğru).","P07",sira=True,dogru="I ve III")
# 9
CIZ["P08"]=sm_yatay(["Oksijen","Silisyum","Alüminyum","Demir","Kalsiyum","Sodyum","Potasyum","Magnezyum"],[46,28,8,5,4,3,3,2],"Yer kabuğunun kütlesindeki pay (%, yaklaşık)")
T.append(dict(tip="hipotez_sinama",kalip="grafikli",z="zor",g="P08",kurgu="KG10",
 k="Jeoloji müzesinde gezen Kuzey, \"Elementlerin çoğu metaldir; öyleyse yer kabuğunun kütlesinin yarısından fazlası da metal elementlerden oluşur.\" diyor. Müze görevlisi ona yer kabuğunda en çok bulunan sekiz elementin grafiğini gösteriyor.\n\n**Grafik, Kuzey'in çıkarımı hakkında ne gösterir?**",
 s=["Çıkarımı çürütür; altı metalin payı toplam % 25'tir.",
 "Çıkarımı destekler; sekiz elementten altısı metaldir.",
 "Çıkarımı destekler; yedi metalin payı toplam % 53'tür.",
 "Çıkarımı çürütür; yalnız demir metaldir ve payı % 5'tir."],
 cel=[None,
 "Element sayısına bakılmıştır; çıkarım ise metallerin sayısıyla değil kütledeki payıyla ilgilidir.",
 "Silisyum da metal sayılıp 28 eklenmiştir; silisyum yarı metaldir.",
 "Alüminyum, kalsiyum, sodyum, potasyum ve magnezyumun metal olduğu gözden kaçmıştır."],
 coz="Grafikteki metaller alüminyum, demir, kalsiyum, sodyum, potasyum ve magnezyumdur: 8 + 5 + 4 + 3 + 3 + 2 = % 25. Oksijen ametal, silisyum yarı metaldir; ikisinin payı % 74'tür. Metal elementler sayıca çok olsa da yer kabuğunun kütlesinde yarıyı geçmez; grafik Kuzey'in çıkarımını çürütür.",
 islev="Öğrenci elementlerin yer kabuğundaki paylarını yalnız grafikten alır."))
# 10
q("gorus_degerlendirme","bağlam","orta",
"Bir müze rehberi, eski bir barometrede kullanılan gümüş renkli, parlak ve oda sıcaklığında sıvı hâlde bulunan cıvayı gösteriyor. Cıvanın elektriği ve ısıyı iyi ilettiğini de ekliyor.\nEce: \"Cıva sıvı olduğu için metal olamaz; metallerin hepsi katıdır.\"\nBora: \"Cıva parlak ve iletken olduğu için oda sıcaklığında sıvı olan bir metaldir.\"\nLina: \"Cıva sıvı olduğuna göre bir ametaldir; ametallerin bazıları sıvıdır.\"\n\n**Rehberin verdiği bilgilere göre hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
["Yalnız Bora","Yalnız Ece","Ece ve Lina","Bora ve Lina"],
[None,"Metallerin çoğu oda sıcaklığında katıdır ama cıva bunun bilinen istisnasıdır; parlaklığı ve iletkenliği onu metal yapar.",
 "İki görüş de cıvanın hâline bakarak sınıf belirler; parlaklık ve iletkenlik bilgisi görmezden gelinmiştir.",
 "Lina'nın görüşü yanlıştır; sıvı olmak tek başına ametal olmanın ölçütü değildir, cıva elektriği iyi iletir."],
"Bir elementin sınıfı tek bir özelliğe göre değil, özelliklerin bütününe göre belirlenir. Rehberin anlattığı cıva parlaktır, elektriği ve ısıyı iyi iletir; bunlar metal özellikleridir. Metallerin hemen hepsi oda koşulunda katı olsa da cıva sıvı hâlde bulunan bir metaldir. Ece istisnayı tanımamış, Lina ise yalnız hâle bakarak yanlış sınıf seçmiştir.")
# 11
CIZ["P09"]=devre([(1,"Bakır tel","10 cm",1.0,"1"),(2,"Kükürt çubuğu","5 cm",0,"2")],gen=(5.8,2.8))
q("deney_tasarimi","görselli","orta",
"Deniz, \"Metaller elektriği ametallerden daha iyi iletir.\" düşüncesini sınamak için iki düzenek kuruyor. Örnekleri ampule bağlı iki kıskacın arasına yerleştirip ampulün ışık verip vermediğini gözlüyor.\n\n**Deniz'in karşılaştırmasını güvenilir kılmak için düzeneklerde hangi değişikliği yapması gerekir?**",
["İki düzenekte aynı sayıda pil ve aynı uzunlukta örnek kullanmak",
 "İki düzenekte de bakır tel kullanıp pil sayısını değiştirmek",
 "Kükürt çubuğunu daha uzun, bakır teli daha kısa seçmek",
 "İki düzenekte de kükürt çubuğu kullanıp ampul sayısını artırmak"],
[None,"Bu durumda örnek değişmez; metal ile ametali karşılaştırmak mümkün olmaz.",
 "Uzunlukların farklı tutulması, sonucun örneğin cinsinden mi uzunluktan mı kaynaklandığını yine ayırt ettirmez.",
 "Örnek cinsi aynı tutulursa araştırılan değişken ortadan kalkar."],
"Düzeneklere bakıldığında 1'de 1 pil ve 10 cm'lik bakır tel, 2'de 2 pil ve 5 cm'lik kükürt çubuğu kullanılmıştır. Araştırılan değişken örneğin cinsi (metal ya da ametal) olduğundan pil sayısı ve örnek uzunluğu iki düzenekte aynı olmalıdır. B ve D seçenekleri tam tersine örneğin cinsini sabitleyip başka bir değişkeni değiştirir.","P09")
# 12
CIZ["P10"]=anahtar({"a":(5,5.3,"Başka maddelerle tepkimeye giriyor mu?","#fff9c4"),"s":(8.6,3.9,"SOYGAZ","#e1bee7"),
  "b":(3.2,3.9,"Parlak mı ve dövülünce yassılaşıyor mu?","#fff9c4"),"m":(0.9,2.3,"METAL","#bbdefb"),
  "c":(5.2,2.3,"Elektriği az da olsa iletiyor mu?","#fff9c4"),"y":(3.3,.6,"YARI METAL","#ffe0b2"),"n":(7.6,.6,"AMETAL","#c8e6c9")},
  [("a","s","Hayır"),("a","b","Evet"),("b","m","Evet"),("b","c","Hayır"),("c","y","Evet"),("c","n","Hayır")],xl=(-.6,10.4),yl=(0,6),gen=(6,3.5))
q("surec_siralama","görselli","orta",
"Eslem, bilinmeyen element örneklerini sınıflandırmak için bir sınıflandırma anahtarı hazırlıyor. Bir örneği incelerken anahtardaki sorulara sırasıyla \"Evet, Hayır, Hayır\" cevaplarını veriyor.\n\n**Anahtarı bu cevaplarla izleyen Eslem, örneği hangi sınıfa yerleştirir?**",
["Ametal","Yarı metal","Metal","Soygaz"],
[None,"Üçüncü soruya \"Evet\" cevabı verilseydi yarı metale ulaşılırdı; Eslem \"Hayır\" demiştir.",
 "İkinci soruya \"Evet\" denseydi metale ulaşılırdı; örnek parlak değil ya da yassılaşmıyor.",
 "Soygaza yalnız ilk soruya \"Hayır\" cevabı verilince ulaşılır; örnek başka maddelerle tepkimeye girmektedir."],
"Anahtarda ilk soru tepkimeye girip girmediğidir; \"Evet\" cevabı soygaz kutusunu eler ve parlaklık sorusuna götürür. İkinci soruya \"Hayır\" denince metal kutusu elenir, elektrik iletkenliği sorusuna geçilir. Bu soruya da \"Hayır\" denince ametal kutusuna ulaşılır. Örnek tepkimeye giren, mat ya da kırılgan ve elektriği iletmeyen bir elementtir; bu da ametallerin özellikleridir.","P10")
# 13
CIZ["P72"]=tablo(["Element","Periyot","Grup"],[["K","2","16"],["L","3","18"],["M","3","17"],["N","4","1"]],gen=(4.4,2.2))
q("karar","tablolu","orta",
"Bir müze, yüzlerce yıllık el yazmasını hava almayan cam bir vitrinde sergileyecek. Vitrindeki hava boşaltılıp yerine saf bir element doldurulacak. Bu element oda koşulunda gaz olmalı ve kâğıtla ya da mürekkeple tepkimeye girmemelidir. Uzman, dört adayın periyodik tablodaki yerini çizelgeye yazıyor.\n\n**Uzmanın vitrin için seçmesi gereken element hangisidir?**",
["K","L","M","N"],
["K 2. periyodun 16. grubundaki oksijendir; gazdır ama kâğıt ve mürekkeple tepkimeye girebilir.",None,
 "M 17. grupta bir ametaldir; tepkimeye girme eğilimi yüksek olduğu için yazmaya zarar verir.",
 "N 4. periyodun 1. grubunda bir metaldir; oda koşulunda katıdır, vitrine gaz olarak doldurulamaz."],
"İstenen iki özelliği, yani oda koşulunda gaz olmayı ve tepkimeye girmemeyi soygazlar taşır. Soygazlar 18. gruptadır; çizelgede bu grupta yalnız L vardır. K ve M gaz olabilen ametallerdir ama tepkimeye girme eğilimleri yüksektir. N ise bir metaldir ve katıdır. K'yi seçen öğrenci yalnız gaz olma ölçütüne bakmıştır.","P72",sira=True,dogru="L",kurgu="KG15",islev="Öğrenci adayların periyot ve grup bilgisini yalnız görselden alır.")

# 14
q("varsayim","bağlam","orta",
"Elektrikçi Kerem, bir masa lambasının kablosunu söküp içindeki bakır teli kızına gösteriyor. Tel hem lambaya elektriği taşıyor hem de kablo bükülünce kopmadan eğiliyor. Kızı, telin yerinde aynı kalınlıkta bir kükürt çubuğu olsaydı ne olacağını merak ediyor.\n\n**Bakır tel yerine kükürt çubuğu kullanılsaydı lamba ve kablo için ne beklenirdi?**",
["Lamba yanmaz, kablo bükülünce içindeki çubuk kırılırdı.",
 "Lamba yanmaz, kablo bükülünce içindeki çubuk eğilirdi.",
 "Lamba yanar, kablo bükülünce içindeki çubuk kırılırdı.",
 "Lamba yanar, kablo bükülünce içindeki çubuk eğilirdi."],
[None,"Elektriği iletmeme doğru öngörülmüştür; ancak katı ametaller eğilmez, kırılır.",
 "Kırılganlık doğru öngörülmüştür; ancak kükürt elektriği iletmediği için lamba yanmaz.",
 "İki öngörü de metallere uygundur; kükürt bir ametaldir ve bu özellikleri taşımaz."],
"Kükürt bir ametaldir. Elektriği iletmediği için devreden akım geçmez ve lamba yanmaz. Katı ametaller kırılgan olduğundan kablo büküldüğünde kükürt çubuğu eğilmez, kırılır. Bakırın bu iş için seçilmesinin nedeni, metallerin hem elektriği iyi iletmesi hem de tel hâline getirilip bükülebilmesidir.",kurgu="KG5")

# 15
GEM["P12"]=("""Three panels side by side, each showing a small sample lying on a steel anvil block, with a small hammer resting just after striking it, straight side view, same scale. Panel 1: a shiny silver-grey metal piece that has become a flat, wide, thin disc after the hammer blow, with no cracks. Panel 2: a shiny, mirror-like dark blue-grey crystalline piece that has shattered into several sharp-edged shiny fragments scattered around the hammer. Panel 3: a dull pale yellow lump that has crumbled into fine yellow powder and small dull pieces. No people, no hands, no text, no numbers.""",["1","2","3"])
q("deney_yorumlama","görselli","zor",
"Arda, üç element örneğini çekiçle dövüyor ve sonuçları fotoğraflıyor. Ardından 2. örneğe bakarak \"Bu örnek parlak olduğuna göre bir metaldir.\" diyor.\n\n**Fotoğraflardaki gözlemlere göre Arda'nın 2. örnek hakkındaki yargısı için hangisi söylenebilir?**",
["Yerinde değildir; parlak olsa da dövülünce kırılması, örneğin yarı metal olabileceğini gösterir.",
 "Yerindedir; parlaklık bir elementin metal olduğunu tek başına kanıtlar.",
 "Yerinde değildir; dövülünce kırılan ve parlak olan elementler soygazdır.",
 "Yerindedir; 2. örnek 1. örnekle aynı sonucu vermiştir."],
[None,"Parlaklık metal özelliğidir ama yarı metallerin bazıları da parlaktır; tek özellik sınıf belirlemeye yetmez.",
 "Soygazlar oda koşulunda gazdır; çekiçle dövülebilecek katı bir soygaz örneği yoktur.",
 "Fotoğraflarda 1. örnek yassılaşmış, 2. örnek parçalanmıştır; sonuçlar farklıdır."],
"Fotoğraflarda 1. örnek dövülünce kırılmadan yassılaşmıştır; bu metal davranışıdır. 2. örnek parlaktır ama dövülünce keskin parçalara ayrılmıştır; parlak ve kırılgan olmak yarı metallere özgü bir birleşimdir. 3. örnek mat ve ufalanan bir katıdır, ametale benzer. Arda yalnız parlaklığa bakarak karar verdiği için yanılmıştır; sınıf, özelliklerin bütününe göre belirlenir.","P12")
# 16
CIZ["P13"]=cubuk(["Helyum","Neon","Argon","Kripton","Ksenon","Radon"],[-269,-246,-186,-153,-108,-62],"Kaynama noktası (°C)",renk="#ce93d8",ylim=(-300,40),yatay=25)
def _p13(c=CIZ["P13"]):
    fn,gen=c
    def f(ax):
        fn(ax); ax.text(5.45,32,"oda sıcaklığı (25 °C)",ha="right",va="bottom",fontsize=8.5,color="#c62828")
        ax.axhline(25,c="#c62828",lw=1.2,ls="--"); ax.tick_params(axis="x",labelsize=8.5)
    return (f,(5.6,3.2))
CIZ["P13"]=_p13()
q("veri_yorumlama","grafikli","zor",
"Bir gaz dolum tesisinde çalışan mühendis, ziyaretçilere soygazların kaynama noktalarını gösteren grafiği açıklıyor. Grafikteki soygazlar periyodik tablonun 18. grubunda yukarıdan aşağıya doğru sıralanmıştır.\n\n**Grafikteki verilerden hangi sonuç çıkarılabilir?**",
["Grafikteki soygazların hepsi oda sıcaklığında gaz hâlindedir.",
 "Gruptaki sırası ilerledikçe soygazların kaynama noktası düşer.",
 "Helyum, soygazlar içinde en kolay sıvılaştırılanıdır.",
 "Radon oda sıcaklığında sıvı hâlde bulunur."],
[None,"Çubuklar sağa doğru kısalmaktadır, yani kaynama noktaları yükselir (−269 °C'den −62 °C'ye).",
 "Helyumun kaynama noktası en düşüktür (−269 °C); sıvılaştırmak için en çok soğutulması gereken odur.",
 "Radonun kaynama noktası −62 °C'dir; 25 °C'de kaynama noktasının çok üstünde olduğu için gazdır."],
"Bir madde, bulunduğu sıcaklık kaynama noktasından yüksekse gaz hâlindedir. Grafikteki en yüksek kaynama noktası radonun −62 °C'sidir; bütün değerler 25 °C'lik kesikli çizginin çok altında kalır. Bu yüzden soygazların hepsi oda sıcaklığında gazdır. D seçeneğini seçen öğrenci, radonun çubuğunun en kısa olmasını yanlış yorumlamıştır.","P13")
# 17
GEM["P14"]=("""Four panels side by side at a science and technology fair, each showing one product on a display table, straight front view, same scale. Panel 1: a glowing red-orange glass tube advertising sign shaped like a simple wavy line (no letters), mounted on a dark board. Panel 2: a classic clear incandescent light bulb, lit, with a visible glowing coiled filament inside. Panel 3: a bunch of five shiny foil party balloons floating upward on strings tied to a small weight on the table. Panel 4: a welder in protective mask and gloves welding a steel pipe with a torch, a grey gas cylinder connected by a hose standing next to him. No text, no numbers, no logos.""",["1","2","3","4"])
q("neden_sonuc","görselli","kolay",
"Bilim fuarındaki bir stantta, soygazların kullanıldığı dört ürün yan yana sergileniyor. Stant görevlisi her üründe gazın neden seçildiğini ziyaretçilere soruyor.\n\n**Stanttaki ürünlerin hangisinde gazın seçilme nedenlerinden biri ürünü havada yükseltmesidir?**",
["3. ürün","1. ürün","2. ürün","4. ürün"],
[None,"1. ürün bir reklam tabelasıdır; gaz, elektrik verilince renkli ışık saçması için kullanılır.",
 "2. ürün akkor ampuldür; içindeki gaz, ısınan telin tepkimeye girmesini önler.",
 "4. üründe kaynak yapılır; tüpteki gaz, eriyen metali havadaki oksijenden korur."],
"3. fotoğrafta iple masaya bağlanmış balonlar yukarı doğru yükselmektedir; bu balonlar havadan hafif olan helyumla doldurulur. Helyumun yanmaması da balonları güvenli kılar. Tabeladaki neon ışık vermek, ampuldeki ve kaynaktaki argon ise tepkimeyi önlemek için kullanılmıştır; bu ürünlerde gazın görevi yükseltmek değildir.","P14")
# 18
CIZ["P15"]=tablo(["Element","Periyot","Grup"],[["X","3","2"],["Y","2","17"],["Z","4","14"],["T","2","1"]],gen=(3.6,1.8))
q("karsilastirma","tablolu","zor",
"Bir bilgi yarışmasında yarışmacılara, periyodik tablodaki yerleri tabloda verilen dört element soruluyor. Yarışmacılar tabloyu kullanmadan, yalnızca periyot ve grup numaralarından yararlanacaktır.\n\n**Tablodaki elementlerden hangi ikisi aynı sınıftadır?**",
["X ve T","Y ve Z","Z ve T","X ve Y"],
[None,"Y 17. grupta bir ametaldir, Z ise 4. periyotta 14. grupta bir yarı metaldir.",
 "Z yarı metaldir; T ise 2. periyotta 1. grupta yer alan bir metaldir.",
 "X 2. grupta bir metaldir; Y ise 17. grupta bir ametaldir."],
"X 3. periyodun 2. grubunda, T 2. periyodun 1. grubundadır; 1. periyot dışında 1. ve 2. gruptaki elementlerin hepsi metaldir. Y 2. periyodun 17. grubunda olduğu için ametal, Z 4. periyodun 14. grubunda basamak çizgisinin yanında olduğu için yarı metaldir. Aynı sınıfta olan çift X ve T'dir. T'yi hidrojenle karıştıran öğrenci yanılır; hidrojen 1. periyottadır.","P15")
# 19
q("neden_sonuc","bağlam","orta",
"Bir teknoloji firması, bilgisayar yongalarını ve güneş panellerini silisyumdan üretiyor. Firmanın mühendisi, silisyumun elektriği bakır gibi çok iyi iletmediğini ama kükürt gibi hiç iletmeyen bir madde de olmadığını anlatıyor.\n\n**Mühendisin anlattığı özelliğe göre silisyum hangi sınıfta yer alır ve periyodik tablonun neresinde bulunur?**",
["Yarı metaldir; basamaklı çizgi boyunca, metallerle ametallerin arasında bulunur.",
 "Metaldir; periyodik tablonun sol tarafında bulunur.",
 "Ametaldir; periyodik tablonun sağ üst bölümünde bulunur.",
 "Soygazdır; periyodik tablonun 18. grubunda bulunur."],
[None,"Metaller elektriği çok iyi iletir; mühendis silisyumun bakır kadar iyi iletmediğini söylemektedir.",
 "Ametallerin çoğu elektriği iletmez; silisyum az da olsa iletir.",
 "Soygazlar oda koşulunda gazdır; silisyum katı bir elementtir."],
"Elektriği metallerden az, ametallerden iyi iletmek yarı metallerin belirgin özelliğidir; bu yüzden silisyum gibi elementler yonga yapımında kullanılır. Yarı metaller periyodik tabloda metallerle ametalleri ayıran basamaklı çizgi boyunca dizilir. B seçeneği iletkenliği, C seçeneği iletmemeyi abartır; ikisi de mühendisin anlattığı ara özelliği karşılamaz.")
# 20
CIZ["P16"]=tablo(["Gaz","Sınıfı","Tanecik yapısı","Rengi","Tepkimeye girme eğilimi"],
   [["Helyum","soygaz","tek atom","renksiz","yok denecek kadar az"],["Neon","soygaz","tek atom","renksiz","yok denecek kadar az"],
    ["Oksijen","ametal","iki atomlu molekül","renksiz","yüksek"],["Klor","ametal","iki atomlu molekül","sarı-yeşil","çok yüksek"]],gen=(6,1.9))
q("karsilastirma","tablolu","zor",
"Bir kimya öğretmeni, oda koşulunda gaz hâlinde bulunan dört elementin bazı özelliklerini tabloda karşılaştırıyor.\n\n**Tabloya göre soygazları diğer gaz hâlindeki elementlerden ayıran özellikler hangi seçenekte birlikte verilmiştir?**",
["Tek atomlu hâlde bulunmaları ve tepkimeye girme eğilimlerinin çok az olması",
 "Oda koşulunda gaz olmaları ve renksiz olmaları",
 "Renksiz olmaları ve tek atomlu hâlde bulunmaları",
 "Oda koşulunda gaz olmaları ve tepkimeye girme eğilimlerinin çok az olması"],
[None,"Dört elementin hepsi gazdır; oksijen de renksizdir. Bu özellikler soygazları ayırmaz.",
 "Oksijen de renksizdir; renk soygazları ayıran özellik değildir.",
 "Tepkime eğilimi doğru ayrımdır ama oda koşulunda gaz olmak tablodaki dört element için ortaktır."],
"Tablodaki dört element de oda koşulunda gazdır; bu yüzden gaz olmak ayırt edici değildir. Renk sütununda oksijen de soygazlar gibi renksizdir. Yalnız helyum ve neonda tanecikler tek atomdur ve tepkimeye girme eğilimi yok denecek kadar azdır; oksijen ve klor ise iki atomlu moleküllerden oluşur ve kolay tepkimeye girer. D seçeneği ayırt edici bir özelliği ortak bir özellikle birleştirdiği için yanlıştır.","P16")
# 21
CIZ["P17"]=venn(["Parlaktır","Tel ve levha hâline gelir","Elektriği iyi iletir"],["Elementtir"],["Katıları kırılgandır","Isıyı iyi iletir","Genellikle mattır"],"Metaller","Ametaller")
q("hata_bulma","görselli","kolay",
"Beren, metallerle ametallerin özelliklerini karşılaştırmak için bir şema hazırlıyor. Ortak özellikleri iki halkanın kesiştiği bölgeye, ayırt edici özellikleri ise kendi halkalarına yazıyor.\n\n**Beren'in şemasındaki yanlış bilgi hangisidir?**",
["Ametaller halkasındaki \"Isıyı iyi iletir.\" bilgisi",
 "Metaller halkasındaki \"Parlaktır.\" bilgisi",
 "Ortak bölgedeki \"Elementtir.\" bilgisi",
 "Ametaller halkasındaki \"Katıları kırılgandır.\" bilgisi"],
[None,"Metaller genellikle parlaktır; bu bilgi doğru halkadadır.",
 "Metaller de ametaller de elementtir; bu bilgi ortak bölgeye doğru yazılmıştır.",
 "Kükürt gibi katı ametaller dövülünce ufalanır; bilgi doğrudur."],
"Şemanın sol halkasındaki üç bilgi metallere, ortadaki bilgi iki gruba ortaktır ve hepsi doğrudur. Sağ halkadaki \"Isıyı iyi iletir.\" ifadesi ise yanlıştır: ametaller genellikle ısıyı ve elektriği iyi iletmez. Isıyı iyi iletmek metallere özgü bir özelliktir; bu bilgi ametaller halkasına değil metaller halkasına yazılmalıdır.","P17")
# 22
GEM["P70"]=("""Three panels side by side, aerial-style side view, same scale, each showing one road between two identical small towns. Panel 1: a wide straight six-lane motorway with many cars flowing freely from one town to the other. Panel 2: a narrow single-lane country road with only three cars moving slowly one behind another. Panel 3: a road completely blocked by a large pile of fallen rocks, no car passing, the road beyond the rocks empty. No people, no road signs with writing, no arrows, no lightning bolts, no electric symbols, no wires, no text, no numbers, no letters.""",["1","2","3"])
q("model_benzetme","görselli","kolay",
"Fen öğretmeni Defne Hanım, katı elementlerin elektriği iletmesini yollardaki araç akışına benzetiyor. Arabalar elektriği, iki kasaba arasındaki yol ise devreye bağlanan elementi temsil ediyor. Üç yolun durumu çizimdeki gibidir.\n\n**Defne Hanım'ın benzetmesinde yolların temsil ettiği sınıflar hangi seçenekte doğru eşleştirilmiştir?**",
["1: metal · 2: yarı metal · 3: ametal",
 "1: metal · 2: ametal · 3: yarı metal",
 "1: yarı metal · 2: metal · 3: ametal",
 "1: ametal · 2: yarı metal · 3: metal"],
[None,"Kapalı yoldan hiç araç geçmez; yarı metaller ise elektriği az da olsa iletir.",
 "En çok araç geniş yoldan geçmektedir; elektriği en iyi ileten sınıf metallerdir.",
 "Sıralama ters kurulmuştur; ametallerin çoğu elektriği iletmez, metaller çok iyi iletir."],
"1. yol geniştir ve çok sayıda araç rahatça geçer; bu, elektriği çok iyi ileten metalleri temsil eder. 2. yolda az sayıda araç yavaşça ilerler; elektriği metallerden az, ametallerden iyi ileten yarı metallere karşılık gelir. 3. yol kapalıdır ve araç geçmez; elektriği iletmeyen ametalleri anlatır.","P70",kurgu="KG12",islev="Öğrenci yollardaki araç akışı bilgisini yalnız görselden alır.")

# 23
q("model_benzetme","bağlam","orta",
"Görme engelli öğrenciler için dokunulabilir bir periyodik tablo hazırlayan Zeynep, kutulara yapıştıracağı malzemeleri elementlerin görünüşüne ve dövülünce gösterdikleri davranışa göre seçiyor. Metal kutularına alüminyum folyo, katı ametal kutularına tebeşir parçası yapıştırmıştır.\n\n**Zeynep'in yarı metal kutuları için seçebileceği en uygun malzeme hangisidir?**",
["Küçük bir ayna parçası","Kalın bir bakır tel","Kuru bir kil topağı","Şeffaf bir hava kabarcığı"],
[None,"Bakır tel parlaktır ama dövülünce kırılmaz, yassılaşır; metal gibi davranır.",
 "Kil topağı mattır ve ufalanır; görünüşü ve davranışı ametallere benzer.",
 "Hava kabarcığı oda koşulunda gaz olan elementleri çağrıştırır; yarı metallerin hepsi katıdır."],
"Yarı metaller parlak görünebilir ama metaller gibi dövülerek yassılaşmaz, kırılır. Seçilecek malzeme bu iki özelliği birlikte taşımalıdır. Ayna parçası parlaktır ve vurulunca kırılır. Bakır tel yalnız parlaklık, kil topağı yalnız kırılganlık ölçütünü karşılar. Benzetme yalnız bu iki özellik içindir; aynanın kendisi bir yarı metal değildir.",kurgu="KG12")

# 24
q("olumsuz_kok","bağlam","orta",
"Geri dönüşüm tesisinde çalışan Sinem, etiketi silinmiş saf bir element parçası buluyor. Parçanın metal olup olmadığını anlamak için gözlem yapıp sonuçlarını not ediyor.\n\n**Sinem'in aşağıdaki gözlemlerinden hangisi tek başına parçanın metal olduğuna kanıt <u>sayılamaz</u>?**",
["Parçanın oda koşulunda katı hâlde bulunması",
 "Parçanın çekilerek ince tel hâline getirilebilmesi",
 "Parçanın dövülünce kırılmadan levha hâline gelmesi",
 "Parçanın bükülünce kırılmadan biçim değiştirmesi"],
[None,"Tel hâline getirilebilme metallere özgü bir özelliktir; bu gözlem kanıt sayılır.",
 "Kırılmadan yassılaşma metallerin işlenebilirliğini gösterir; ametal ve yarı metaller kırılır.",
 "Kırılmadan bükülme metallere özgüdür; katı ametaller ve yarı metaller bükülmeye zorlanınca kırılır."],
"Bir gözlemin kanıt sayılması için metalleri öteki sınıflardan ayırması gerekir. Kükürt ve karbon gibi ametallerle silisyum gibi yarı metaller de oda koşulunda katıdır; katı olmak metali ayırt etmez. Bükülebilme, tel ve levha hâline gelebilme ise metallere özgüdür, çünkü katı ametaller ve yarı metaller kırılır.",kurgu="KG9")

# 25
CIZ["P73"]=tablo(["Sınıf","Katı","Sıvı","Gaz"],[["Metal","18","0","0"],["Yarı metal","4","0","0"],["Ametal","4","1","5"],["Soygaz","0","0","4"]],gen=(5,2.4))
q("olumsuz_kok","tablolu","orta",
"Kütüphanede araştırma yapan Oğuz, periyodik tablonun ilk dört periyodundaki 36 elementi oda koşulundaki hâllerine göre sayıyor ve sayıları sınıflara ayırarak çizelgeye yazıyor.\n\n**Oğuz'un çizelgesine göre ilk dört periyot için hangisi <u>söylenemez</u>?**",
["Katı hâldeki her element metaldir.",
 "Sıvı hâldeki tek element ametaldir.",
 "Ametaller üç hâlde de bulunabilir.",
 "Soygazların hepsi gaz hâlindedir."],
[None,"Sıvı sütunundaki tek sayı ametal satırındadır; bu ifade çizelgeyle uyumludur.",
 "Ametal satırında katı, sıvı ve gaz sütunlarının üçünde de element vardır.",
 "Soygaz satırındaki dört element de gaz sütunundadır; ifade doğrudur."],
"Çizelgede katı sütununda 18 metalin yanında 4 yarı metal ve 4 ametal bulunur; demek ki katı olan her element metal değildir. Metallerin hepsinin katı olması, bu ifadenin tersinin de doğru olduğu anlamına gelmez. Sıvı olan tek element bir ametaldir, ametaller üç hâlde de bulunur ve soygazların dördü de gazdır.","P73",kurgu="KG10",islev="Öğrenci sınıflardaki element sayıları bilgisini yalnız görselden alır.")

# 26
q("onculu","öncüllü","kolay",
"Yarı metaller hakkında bir sunum hazırlayan Batu, slaytına üç bilgi yazıyor.\n\nI. Periyodik tabloda metallerle ametalleri ayıran basamaklı çizgi boyunca dizilirler.\nII. Hepsi oda koşulunda gaz hâlindedir.\nIII. Elektriği metallerden az, ametallerden iyi iletirler.\n\n**Batu'nun slaytındaki bilgilerden hangileri doğrudur?**",
ONC,["III de doğrudur; ara iletkenlik yarı metallerin en bilinen özelliğidir.",
 "II yanlıştır; yarı metallerin hepsi oda koşulunda katıdır.",None,"I doğrudur; II ise yarı metallerle soygazları karıştırır."],
"Yarı metaller, periyodik tabloda metallerle ametalleri ayıran basamaklı çizginin yanında yer alır (I doğru). Bor, silisyum, germanyum gibi yarı metallerin hepsi oda koşulunda katıdır (II yanlış). Elektriği metaller kadar iyi iletmez ama ametallerden daha iyi iletirler; bu ara özellik onları elektronik yongalarda kullanışlı kılar (III doğru).",sira=True,dogru="I ve III")
# 27
CIZ["P20"]=tablo(["Örnek","Görünüş","Elektrik iletkenliği","Bükülünce"],
   [["Bakır","parlak, kızıl","çok iyi","kırılmadan bükülür"],["Silisyum","parlak, koyu gri","az","kırılır"],
    ["İyot","parlak, mor-siyah kristal","iletmez","ufalanır"],["Kükürt","mat, sarı","iletmez","ufalanır"]],gen=(6,1.9))
q("hipotez_sinama","tablolu","zor",
"Arda, \"Parlak olan her element metaldir.\" hipotezini sınamak için dört elementin özelliklerini kaynaklardan bulup tabloya yazıyor. İyot ve kükürt ametal, silisyum yarı metal, bakır ise metaldir.\n\n**Tablodaki hangi örnekler Arda'nın hipotezini çürütür?**",
["Silisyum ve iyot","Bakır ve kükürt","Yalnız kükürt","Bakır ve silisyum"],
[None,"Bakır hem parlak hem metaldir; hipotezle uyumludur. Kükürt mat olduğu için hipotezi sınamaz.",
 "Kükürt mattır; hipotez parlak elementler hakkındadır, mat bir örnek onu çürütemez.",
 "Bakır hipotezi destekler; çürüten örnek parlak olduğu hâlde metal olmayandır."],
"Hipotezi çürütmek için parlak olduğu hâlde metal olmayan bir element gerekir. Tabloda silisyum (yarı metal) ve iyot (ametal) parlak görünüşlüdür ama metal değildir; ikisi de elektriği iyi iletmez ve bükülünce kırılır ya da ufalanır. Kükürt mat olduğu için hipotez hakkında bilgi vermez. Bu durum, sınıflandırmada tek bir özelliğe bakılmaması gerektiğini gösterir.","P20")
# 28
CIZ["P21"]=pt(isaret={(1,1),(1,18),(2,15),(2,16),(2,17),(2,18),(3,17),(3,18),(4,18)},sembol=True,per=4)
q("hipotez_sinama","görselli","orta",
"Ege, \"Oda koşulunda gaz hâlinde bulunan elementlerin hepsi 18. gruptadır.\" hipotezini kuruyor. Ardından periyodik tablonun ilk dört periyodunda oda koşulunda gaz olan elementlerin kutularını griye boyuyor.\n\n**Tabloya göre Ege'nin hipotezi için hangi değerlendirme doğrudur?**",
["Çürütülür; gaz olan elementlerin bir kısmı 18. grubun dışında, ametallerin bulunduğu bölgededir.",
 "Desteklenir; gri kutuların hepsi tablonun en sağındaki sütundadır.",
 "Çürütülür; 18. gruptaki elementlerin bir kısmı oda koşulunda katıdır.",
 "Desteklenir; gaz olan elementlerin hepsi soygazdır."],
[None,"Gri kutuların bir bölümü H, N, O, F ve Cl kutularıdır; bunlar 18. grupta değildir.",
 "Tabloda 18. gruptaki kutuların hepsi gridir; bu grupta katı bir element yoktur.",
 "Hidrojen, azot, oksijen, flor ve klor da gazdır; bunlar soygaz değil ametaldir."],
"Tabloda 18. gruptaki He, Ne, Ar ve Kr kutularının yanında H, N, O, F ve Cl kutuları da gridir. Bu elementler oda koşulunda gaz olan ametallerdir ve 18. grupta değildir; hipotezi çürütürler. Soygazların hepsi gazdır, ancak gaz olan her element soygaz değildir. C seçeneği tabloda 18. grubun tamamen gri olduğunu gözden kaçırır.","P21")
# 29
def _dov(ax):
    ax.plot([0,1,2,3,4,5],[10,8,6.5,5,4,3],"-o",lw=2,ms=5,color="#1565c0",label="K örneği")
    ax.plot([0,1,2],[10,10,10],"-s",lw=2,ms=5,color="#ef6c00",label="L örneği"); ax.plot([3],[10],"x",ms=12,mew=3,color="#c62828")
    ax.annotate("L parçalandı",(3,10),(3.3,10.9),fontsize=9,color="#c62828")
    ax.set_xlabel("Çekiç vuruşu sayısı",fontsize=9.5); ax.set_ylabel("Örneğin kalınlığı (mm)",fontsize=9.5); ax.set_ylim(0,12.4); ax.set_xticks(range(6)); ax.grid(alpha=.35)
    ax.legend(fontsize=8.5,loc="lower left"); ax.spines[["top","right"]].set_visible(False)
CIZ["P74"]=(_dov,(5.2,3.1))
q("veri_yorumlama","grafikli","zor",
"Malzeme laboratuvarında Tuna, K ve L adlı iki katı element örneğine eşit kuvvetle çekiç vuruyor. Her vuruştan sonra örneklerin kalınlığını ölçüp grafiğe geçiriyor. Başka bir inceleme yapmıyor.\n\n**Tuna'nın grafiğinden örneklerin sınıfları için hangi sonuca ulaşılabilir?**",
["K metaldir; L'nin yarı metal mi ametal mi olduğu için başka inceleme gerekir.",
 "K metaldir; L vuruşlarda inceldiği için onun da metal olduğu kesindir.",
 "K yarı metaldir; L'nin metal mi ametal mi olduğu için başka inceleme gerekir.",
 "K ametaldir; L parçalandığı için onun yarı metal olduğu kesindir."],
[None,"L'nin kalınlığı iki vuruşta değişmemiş, üçüncü vuruşta örnek parçalanmıştır; metal gibi incelmemiştir.",
 "K kırılmadan 10 mm'den 3 mm'ye incelmiştir; yarı metaller dövülünce incelmez, kırılır.",
 "K'nin kırılmadan incelmesi ametallere uymaz; parçalanma da tek başına yarı metali göstermez."],
"K'nin kalınlığı vuruşlarla 10 mm'den 3 mm'ye inmiş, örnek kırılmamıştır; dövülünce yassılaşmak metal özelliğidir. L ise incelmeden üçüncü vuruşta parçalanmıştır. Hem yarı metaller hem katı ametaller kırılgan olduğundan yalnız bu grafikle L'nin sınıfı belirlenemez; örneğin elektrik iletkenliğine de bakmak gerekir.","P74",kurgu="KG9",islev="Öğrenci örneklerin kalınlığındaki değişim bilgisini yalnız görselden alır.")

# 30
q("dy","bağlam","orta",
"Yonga üreten bir fabrikada kalite uzmanı Ferit, tedarikçiden gelen X elementini inceliyor. X oda koşulunda katıdır ve parlaktır. Elektriği bakırdan az, kükürtten iyi iletmekte, çekiçle vurulunca kırılmaktadır. Ferit, X için dört ifade yazıyor. İfadeler doğru (D) ya da yanlış (Y) olarak değerlendirilecektir:\n\n• X bir yarı metaldir.\n• X çekilerek ince tel hâline getirilebilir.\n• X periyodik tabloda basamaklı çizginin yanında yer alır.\n• X elektronik yonga yapımında kullanılmaya uygundur.\n\n**Ferit'in yazdığı ifadeler yukarıdan aşağıya nasıl değerlendirilmelidir?**",
["D, Y, D, D","D, D, D, Y","Y, Y, D, D","D, Y, Y, D"],
[None,"Dövülünce kırılan X tel hâline getirilemez; ara düzeydeki iletkenliği ise yonga yapımına uygundur.",
 "Parlak ama kırılgan olan ve elektriği ara düzeyde ileten X yarı metaldir; ilk ifade doğrudur.",
 "Yarı metaller, metallerle ametalleri ayıran basamaklı çizginin yanında bulunur; üçüncü ifade doğrudur."],
"X'in parlak ama kırılgan olması ve elektriği metallerden az, ametallerden iyi iletmesi yarı metal olduğunu gösterir (D). Kırılgan olduğu için tel hâline getirilemez (Y). Yarı metaller tabloda basamaklı çizginin yanında dizilir (D) ve ara düzeydeki iletkenlikleri nedeniyle yongalarda kullanılır (D). Doğru sıralama D, Y, D, D'dir.",kurgu="KG14")

# 31
CIZ["P23"]=pt(harf={(2,14):"1",(3,13):"2",(4,17):"3",(4,18):"4"},per=4,cizgi=True)
q("dy","görselli","zor",
"Bir çalışma kâğıdında periyodik tabloda yerleri 1, 2, 3 ve 4 ile gösterilen elementler hakkında şu ifadeler veriliyor:\n• 1 numaralı element basamak çizgisinin sağında olduğu için yarı metaldir.\n• 2 numaralı element metaldir.\n• 3 numaralı element ametaldir.\n• 4 numaralı element tepkimeye girme eğilimi çok az olan bir gazdır.\n\n**Tabloya göre ifadelerin sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirilmesi hangisidir?**",
["Y, D, D, D","D, D, D, D","Y, Y, D, D","D, D, Y, D"],
[None,"1 numaralı kutu 2. periyodun 14. grubudur; çizgiye bitişik değildir, karbonun yeridir ve ametaldir.",
 "2 numaralı kutu 13. grupta ama 3. periyottadır; çizginin solunda kalır ve metaldir.",
 "3 numaralı kutu 17. gruptadır; bu grubun bu bölümündeki elementler ametaldir."],
"1 numaralı kutu 2. periyodun 14. grubundadır; basamak çizgisine bitişik kutu 13. gruptaki bordur, 14. grup karbon ise ametaldir; ilk ifade yanlıştır. 2 numaralı kutu 3. periyodun 13. grubudur, çizginin solunda kaldığı için metaldir (D). 3 numaralı kutu 17. grupta bir ametaldir (D), 4 numaralı kutu 18. gruptaki bir soygazdır (D). Çizginin sağında olmak tek başına yarı metal olmak anlamına gelmez; yarı metaller çizgiye bitişik kutulardadır.","P23",sira=True,dogru="Y, D, D, D")
# 32
q("gorus_degerlendirme","bağlam","zor",
"Bir sınıfta yarı metallerle ilgili tartışma yaşanıyor.\nOmar: \"Yarı metaller hem metallerin hem ametallerin bazı özelliklerini taşır.\"\nZehra: \"Yarı metaller yarı metal, yarı ametal atomların karışımından oluşur.\"\nYağız: \"Yarı metaller, elektriği iletme bakımından metallerle ametaller arasındadır.\"\n\n**Hangi öğrencilerin görüşü bilimsel olarak doğrudur?**",
["Omar ve Yağız","Yalnız Zehra","Zehra ve Yağız","Omar, Zehra ve Yağız"],
[None,"Zehra'nın görüşü bir yanılgıdır; yarı metaller tek tür atomdan oluşan elementlerdir, karışım değildir.",
 "Yağız doğru söyler ama Zehra yarı metalleri karışım sanmaktadır.",
 "Zehra'nın görüşü yanlış olduğu için üç görüş birlikte kabul edilemez."],
"Yarı metaller, metallerle ametaller arasında özellik gösteren elementlerdir: bazıları parlaktır ama kırılgandır, elektriği de ara düzeyde iletirler; Omar ve Yağız bunu doğru anlatır. Zehra ise \"yarı\" sözcüğünü atomların karışımı olarak yorumlamıştır. Her element tek tür atomdan oluşur; yarı metaller de karışım değil, kendine özgü atomları olan elementlerdir.")
# 33
CIZ["P75"]=pt(per=5,isaret={(2,14),(3,14),(4,14),(5,14)},gen=(6,3.1))
q("surec_siralama","görselli","zor",
"Bir öğrenci periyodik tablonun ilk beş periyodunda, aynı gruptaki dört kutuyu griye boyuyor. Ardından parmağını en üstteki gri kutudan başlayıp en alttakine doğru kaydırıyor ve kutulardaki elementlerin sınıfını söylüyor. Kalın kırmızı çizgi, metallerle ametalleri ayıran basamaklı çizgidir.\n\n**Öğrenci gri kutularda ilerlerken sınıflar hangi sırayla değişir?**",
["Ametal → yarı metal → metal","Metal → yarı metal → ametal","Ametal → metal → yarı metal","Yarı metal → ametal → metal"],
[None,"Sıra aşağıdan yukarıya okunmuştur; metal olan element en alttaki kutudadır.",
 "Yarı metaller çizgiye bitişik ve çizginin sağında kalan kutulardadır; metalden sonra gelmez.",
 "En üstteki kutu çizgiye bitişik değildir; karbonun yeridir ve ametaldir."],
"Gri kutular 14. gruptadır. 2. periyottaki kutu çizgiye bitişik değildir ve ametaldir (karbon). 3 ve 4. periyottaki kutular çizginin hemen sağında, çizgiye bitişiktir; yarı metaldir (silisyum ve germanyum). 5. periyottaki kutu çizginin solunda kalır ve metaldir (kalay). Buna göre sıra ametal, yarı metal, metal olur; aynı gruptaki elementler farklı sınıflarda olabilir.","P75",kurgu="KG16",islev="Öğrenci gri kutuların basamaklı çizgiye göre yeri bilgisini yalnız görselden alır.")

# 34
GEM["P25"]=("""Two panels side by side showing close-ups of two identical steel plates welded together along a straight seam, straight top view, same scale. Panel 1: a welder's torch with a thin blue flame over the seam, a grey gas cylinder with a hose beside the plates; the finished part of the weld seam is smooth, shiny and silvery, evenly rippled. Panel 2: the same kind of plates welded without any gas cylinder; the weld seam is rough, dark brown-black, full of small holes and bubbles, and flaky. No people's faces, no text, no numbers.""",["1","2"])
q("neden_sonuc","görselli","orta",
"Bir kaynak atölyesinde usta, aynı çelik levhaları önce tüpten argon gazı vererek, sonra gaz vermeden birleştiriyor ve iki kaynak dikişini çırağına gösteriyor.\n\n**Fotoğraflardaki dikişlerin farklı olmasının nedeni aşağıdakilerden hangisidir?**",
["1. kaynakta argon, eriyen metalin havadaki oksijenle tepkimeye girmesini önlemiştir.",
 "1. kaynakta argon, eriyen metalle tepkimeye girerek onu parlatmıştır.",
 "2. kaynakta havadaki argon fazla geldiği için dikiş kararmıştır.",
 "2. kaynakta metal soğumadığı için ametale dönüşmüştür."],
[None,"Argon bir soygazdır; metalle tepkimeye girmez. Dikişi parlak tutan, tepkimenin önlenmesidir.",
 "Kararmanın nedeni havadaki oksijenin eriyen metalle tepkimeye girmesidir; argon tepkimeye yol açmaz.",
 "Bir element başka bir sınıftaki elemente dönüşmez; kararma oksijenle oluşan tepkimeden kaynaklanır."],
"1. fotoğraftaki dikiş parlak ve düzgün, 2. fotoğraftaki dikiş koyu renkli ve gözeneklidir. Kaynak sırasında eriyen metal havadaki oksijenle kolayca tepkimeye girer; tüpten verilen argon eriyik metalin çevresini kaplayıp havayı uzaklaştırır. Argonun kendisi soygaz olduğu için tepkimeye girmez; B seçeneği argonun asıl işlevini tersine çevirir.","P25")
# 35
CIZ["P26"]=tablo(["Malzeme","Element sınıfı","Elektrik iletkenliği","Işığa duyarlılığı"],
   [["Bakır","metal","çok iyi","yok"],["Silisyum","yarı metal","ara düzeyde, ışıkta artar","var"],
    ["Kükürt","ametal","iletmez","yok"],["Alüminyum","metal","çok iyi","yok"]],gen=(5.8,1.9))
q("karar","tablolu","orta",
"Bir girişimci, güneş ışığını elektriğe çeviren güneş panelinin ışık alan katmanı için malzeme seçecektir. Bu katmanın ışık düştüğünde elektriği iletmeye başlaması gerekmektedir.\n\n**Tabloya göre girişimcinin seçmesi gereken malzeme ve sınıfı hangisidir?**",
["Silisyum, yarı metal","Bakır, metal","Kükürt, ametal","Alüminyum, metal"],
[None,"Bakır elektriği her durumda çok iyi iletir; ışığa duyarlılığı yoktur.",
 "Kükürt elektriği hiç iletmez ve ışığa duyarlı değildir.",
 "Alüminyum her durumda iletkendir; katmandan beklenen, ışıkla değişen iletkenliktir."],
"Panelin ışık alan katmanı ışık düşünce elektriği iletmeye başlamalıdır; bu, ışığa duyarlı ara iletkenlik demektir. Tabloda bu özelliği yalnız silisyum gösterir: iletkenliği ara düzeydedir ve ışıkta artar. Silisyum bir yarı metaldir; güneş panellerinde ve bilgisayar yongalarında bu yüzden kullanılır. Bakır ve alüminyum panelin kablolarında kullanılabilir ama ışığı elektriğe çeviren katman olamaz.","P26")
# 36
q("karar","uzun şıklı","zor",
"Bir parti malzemeleri firması, kutlama balonlarını doldurmak için bir gaz seçecektir. Gazın havadan hafif olması, yanmaması ve balonun içindeki diğer maddelerle tepkimeye girmemesi istenmektedir. Seçenekler hidrojen, helyum, azot ve argondur. (Hidrojen ve helyum havadan hafif, azot havaya yakın, argon havadan ağırdır.)\n\n**Firmanın tercihi ve bu tercihin gerekçesi hangi seçenekte doğru verilmiştir?**",
["Helyum; havadan hafif bir soygazdır, yanmaz ve tepkimeye girme eğilimi çok azdır.",
 "Hidrojen; havadan hafiftir ve bir soygaz olduğu için tepkimeye girmez.",
 "Argon; bir soygaz olduğu için yanmaz, bu yüzden balonu en iyi o yükseltir.",
 "Azot; bir ametal olduğu için yanmaz ve balonu hızla yükseltir."],
[None,"Hidrojen havadan hafiftir ama soygaz değil ametaldir; kolay alev alır.",
 "Argon yanmaz ama havadan ağırdır; balonu yükseltemez.",
 "Azot havaya yakın yoğunluktadır; balonu yükseltmez. Ayrıca ametal olmak yanmamanın gerekçesi değildir."],
"İstenen üç koşulun hepsini yalnız helyum sağlar: havadan hafiftir, soygaz olduğu için yanmaz ve tepkimeye girme eğilimi çok azdır. Hidrojen havadan hafif olsa da yanıcı bir ametaldir. Argon da soygazdır ama havadan ağır olduğu için balonu yükseltmez. Bu seçim, bir maddenin kullanım alanının birden çok özelliğine birlikte bakılarak belirlendiğini gösterir.")
# 37
q("varsayim","bağlam","zor",
"Bir öğrenci, silisyumdan yapılmış ince bir levhanın kenarını bir çekiçle hafifçe dövmeyi düşünüyor. Öğretmeni, silisyumun bir yarı metal olduğunu hatırlatıyor.\n\n**Öğrenci silisyum levhayı dövseydi büyük olasılıkla ne gözlerdi ve bunun nedeni ne olurdu?**",
["Levha kırılırdı; çünkü yarı metaller parlak olabilse de metaller gibi dövülerek işlenemez, kırılgandır.",
 "Levha yassılaşırdı; çünkü silisyum parlak olduğu için metaller gibi davranır.",
 "Levha toza dönüşüp gaz hâline geçerdi; çünkü yarı metaller oda koşulunda gazdır.",
 "Levhada hiçbir değişiklik olmazdı; çünkü yarı metaller hiçbir maddeyle etkileşmez."],
[None,"Parlaklık tek başına metal olmayı göstermez; silisyum parlak ama kırılgandır.",
 "Yarı metallerin hepsi oda koşulunda katıdır; dövülen bir katı gaz hâline geçmez.",
 "Hiçbir maddeyle etkileşmemek yarı metallerin değil, soygazların tepkime eğilimiyle ilgili bir yanılgıdır."],
"Yarı metaller bazı özellikleriyle metallere, bazılarıyla ametallere benzer. Silisyum parlak görünür ama metaller gibi dövülerek yassılaşmaz, tel ya da levha hâline getirilemez; darbe alınca kırılır. Bu yüzden yonga üretiminde silisyum levhalar özel testerelerle kesilir. B seçeneği yalnız parlaklığa bakarak yanlış genelleme yapar.")
# 38
CIZ["P27"]=pt(harf={(4,1):"A",(4,13):"B",(4,15):"C",(4,17):"D"},per=4)
q("varsayim","görselli","orta",
"Bir öğrenci, periyodik tablonun 4. periyodundaki dört elementin yerini A, B, C ve D harfleriyle işaretliyor. Öğretmeni, harflerden biri bulunduğu kutudan bir sağdaki kutuya kaydırılırsa ne olacağını soruyor.\n\n**Hangi harf bir sağdaki kutuya kaydırılsaydı temsil ettiği elementin sınıfı değişmezdi?**",
["A","B","C","D"],
[None,"B 13. gruptaki metal kutusundadır; bir sağa kayınca basamak çizgisinin sağındaki 14. grup yarı metal kutusuna geçer.",
 "C 15. gruptaki yarı metal kutusundadır; bir sağa kayınca 16. gruptaki ametal kutusuna geçer.",
 "D 17. gruptaki ametal kutusundadır; bir sağa kayınca 18. gruptaki soygaz kutusuna geçer."],
"A 1. grupta bir metaldir; bir sağa kayınca 2. gruba geçer ve yine metal olur, sınıfı değişmez. B 13. gruptan 14. gruba kayarsa basamak çizgisinin sağına geçip yarı metal olur. C yarı metaldir, 16. gruba kayınca ametal olur. D ise 17. gruptaki bir ametaldir; 18. gruba kayınca soygaz olur. Sınıf sınırlarına yakın kutularda küçük bir kayma sınıfı değiştirir.","P27",sira=True,dogru="A")
# 39
CIZ["P28"]=tablo(["Kullanım alanı","Element","Öğrencinin yazdığı sınıf"],
   [["Elektrik kablosu","Bakır","Metal"],["Bilgisayar yongası","Silisyum","Yarı metal"],["Işıklı reklam tabelası","Neon","Ametal"],["Barometre","Cıva","Metal"]],gen=(5.4,1.9))
q("hata_bulma","tablolu","kolay",
"Damla, evde ve çevresinde gördüğü bazı ürünlerde kullanılan elementleri araştırıyor ve elementlerin sınıflarını tabloya yazıyor.\n\n**Damla'nın tablosundaki hangi satırda sınıflandırma hatası yapılmıştır?**",
["Işıklı reklam tabelası satırında","Elektrik kablosu satırında","Bilgisayar yongası satırında","Barometre satırında"],
[None,"Bakır parlak, iletken ve tel hâline getirilebilen bir metaldir; satır doğrudur.",
 "Silisyum bir yarı metaldir; satır doğrudur.",
 "Cıva oda koşulunda sıvı olsa da bir metaldir; satır doğrudur."],
"Neon periyodik tablonun 18. grubunda yer alan bir soygazdır; Damla onu ametal olarak yazmıştır. Soygazlar ayrı bir sınıf olarak ele alınır, çünkü başka elementlerle tepkimeye girme eğilimleri yok denecek kadar azdır. Cıva satırı ilk bakışta yanlış gibi görünebilir; ancak cıva oda koşulunda sıvı hâlde bulunan bir metaldir.","P28")
# 40
GEM["P71"]=("""Two panels side by side on a white laboratory table, straight side view, same scale. Panel 1: a simple electric circuit with one battery in a holder, wires, one small light bulb and two crocodile clips; a thin dark grey pencil lead rod (graphite) is held between the two clips and the bulb is clearly glowing. Panel 2: an identical dark grey pencil lead rod lies on a small steel block, broken into several short pieces with some fine grey powder, a small hammer resting beside it. No wooden pencil body, no hands, no people, no chemical symbols, no text, no numbers, no letters.""",["1","2"])
q("deney_yorumlama","görselli","zor",
"Poyraz, arkadaşının \"Elektriği ileten her element metaldir.\" sözünü sınamak istiyor. Bu iş için kurşun kalemin içindeki gri ucu kullanıyor. Kalem ucunun büyük bölümü, periyodik tabloda basamaklı çizginin sağında bulunan karbon elementidir. Poyraz uçla iki deneme yapıyor.\n\n**Fotoğraflardaki sonuçlar arkadaşının sözü hakkında ne gösterir?**",
["Söz yanlıştır; karbon elektriği iletir ama metal gibi yassılaşmayan bir ametaldir.",
 "Söz doğrudur; karbon elektriği iletir ve metal gibi dövülünce yassılaşır.",
 "Söz doğrudur; karbon elektriği iletmez ve ametal gibi dövülünce kırılır.",
 "Söz yanlıştır; karbon elektriği iletir ama tepkimeye girmeyen bir soygazdır."],
[None,"2. fotoğrafta kalem ucu yassılaşmamış, parçalara ayrılmıştır; metal davranışı göstermemiştir.",
 "1. fotoğrafta devredeki ampul yanmaktadır; kalem ucu elektriği iletmiştir.",
 "Karbon oda koşulunda katıdır ve 14. gruptadır; soygazlar ise 18. gruptaki gazlardır."],
"1. fotoğrafta ampulün yanması kalem ucundaki karbonun elektriği ilettiğini, 2. fotoğrafta ucun parçalanması ise kırılgan olduğunu gösterir. Karbon basamaklı çizginin sağında yer alan bir ametaldir. Elektriği ileten bir ametal bulunduğuna göre arkadaşının genellemesi yanlıştır. Bir elementin sınıfı tek özelliğe değil, özelliklerin bütününe bakılarak belirlenir.","P71",kurgu="KG10",islev="Öğrenci ampulün yanması ve ucun kırılması bilgisini yalnız görselden alır.")

# 41
CIZ["P30"]=tablo(["Örnek","Bükülünce","Kesit yüzeyi","Ampul testi"],
   [["1","kırılmadan bükülür","parlak","ışık verir"],["2","kırılır","parlak","sönük ışık verir"],["3","ufalanır","mat","ışık vermez"]],gen=(5.4,1.6))
q("deney_yorumlama","tablolu","kolay",
"Bir maden mühendisi, ocaktan çıkarılan üç elementin örneklerini test ediyor ve gözlemlerini tabloya yazıyor.\n\n**Tablodaki gözlemlere göre örneklerin sınıfları hangi seçenekte doğru eşleştirilmiştir?**",
["1: metal · 2: yarı metal · 3: ametal","1: metal · 2: ametal · 3: yarı metal",
 "1: yarı metal · 2: metal · 3: ametal","1: metal · 2: soygaz · 3: ametal"],
[None,"3. örnek ampulü hiç yakmamıştır; ara iletkenlik gösteren 2. örnektir.",
 "1. örnek kırılmadan bükülür ve ampulü yakar; bu metal davranışıdır.",
 "Soygazlar oda koşulunda gazdır; bükülen ya da kırılan bir soygaz örneği olmaz."],
"1. örnek kırılmadan bükülür, parlaktır ve elektriği iletir: metal. 2. örnek parlak ama kırılgandır ve ampulü sönük yakar: metallerle ametaller arasında özellik gösteren yarı metal. 3. örnek mat, ufalanan ve elektriği iletmeyen bir katıdır: ametal. Sınıf belirlenirken her örneğin bütün gözlemleri birlikte değerlendirilmiştir.","P30")
# 42
CIZ["P31"]=cizgi([1,2,3,4,5,6],[[100,100,100,100,100,100],[100,97,93,88,84,80]],["Ampul 1","Ampul 2"],"Çalışma süresi (bin saat)","Telin kalan kalınlığı (%)")
q("hipotez_sinama","grafikli","zor",
"Bir lamba fabrikasında aynı tür telle üretilen iki ampulden birinin içi argonla, diğerinin içi ise bir miktar oksijen bulunan gazla doldurulmuştur. Mühendis, \"Ampul içindeki gaz tepkimeye girmezse tel incelmez.\" hipotezini sınamak için tellerin kalınlığını ölçüyor.\n\n**Grafiğe göre hipotezin desteklenip desteklenmediği ve hangi ampulün argonla doldurulduğu hangi seçenekte doğru verilmiştir?**",
["Desteklenir; argonla doldurulan ampul 1'dir.","Desteklenir; argonla doldurulan ampul 2'dir.",
 "Çürütülür; argonla doldurulan ampul 1'dir.","Çürütülür; argonla doldurulan ampul 2'dir."],
[None,"Ampul 2'nin teli zamanla %80'e kadar incelmiştir; bu, gazın tel ile tepkimeye girdiğini gösterir.",
 "Ampul 1'in teli hiç incelmemiştir; bu sonuç hipotezi çürütmez, destekler.",
 "Hem hipotez hem eşleştirme yanlış kurulmuştur; incelen tel oksijenli ampuldedir."],
"Grafikte ampul 1'in tel kalınlığı 6 bin saat boyunca %100'de kalmış, ampul 2'ninki ise %80'e düşmüştür. Argon bir soygazdır ve tel ile tepkimeye girmez; bu yüzden incelmeyen tel argonlu ampul 1'e aittir. Oksijen ise ısınan telle tepkimeye girerek onu inceltir. Tepkimeye girmeyen gazda telin incelmemesi hipotezi destekler.","P31")
# 43
q("deney_tasarimi","uzun şıklı","kolay",
"Ömer'in elinde etiketleri silinmiş, üçü de gri renkte üç element örneği vardır. Öğretmeni, hangisinin metal olduğunu güvenli bir yöntemle belirlemesini istiyor.\n\n**Ömer'in bu amaçla yapması gereken en uygun inceleme aşağıdakilerden hangisidir?**",
["Örnekleri aynı devreye sırayla bağlayıp ampulün yanıp yanmadığına bakmak ve örnekleri çekiçle dövüp yassılaşıp yassılaşmadığını gözlemek",
 "Örneklerin renklerini dikkatle karşılaştırıp en koyu gri olanın metal olduğuna karar vermek",
 "Örnekleri tartıp en ağır olanının metal olduğuna karar vermek",
 "Örneklerin kokusuna ve tadına bakarak sınıflarını belirlemek"],
[None,"Üç örnek de gridir; renk, metali ayırt etmek için yeterli bir ölçüt değildir.",
 "Kütle, örneğin büyüklüğüne bağlıdır; ağır olmak metal olmanın ölçütü değildir.",
 "Laboratuvarda maddelerin tadına ve kokusuna bakılmaz; ayrıca bu özellikler sınıf belirlemez."],
"Metalleri ayırt etmenin güvenilir yolu onların ayırt edici özelliklerini sınamaktır: elektriği iyi iletirler ve dövülünce kırılmadan yassılaşırlar. Devre testi ve çekiç testi bu iki özelliği birlikte inceler. Renk ve kütle sınıfı belirlemez; tat ve koku ise güvenli değildir ve laboratuvar kurallarına aykırıdır.")
# 44
q("deney_tasarimi","öncüllü","zor",
"Ada, \"Metaller ısıyı ametallerden daha iyi iletir.\" hipotezini sınamak için aynı uzunluk ve kalınlıkta bir bakır çubuk ile bir kükürt çubuğunun uçlarına birer mum damlası koyup diğer uçlarını aynı anda sıcak suya daldıracaktır. Planına şu maddeleri ekliyor:\n\nI. İki çubuğu aynı sıcaklıktaki suya aynı derinlikte daldırmak\nII. Mum damlalarını eşit büyüklükte yapmak\nIII. Bakır çubuğu kükürt çubuğundan daha kısa seçmek\n\n**Ada'nın planına eklediği maddelerden hangileri deneyin güvenilirliğini artırır?**",
["I ve II","Yalnız I","II ve III","I, II ve III"],
[None,"Mum damlalarının büyüklüğü de erime süresini etkiler; II de gereklidir.",
 "III kontrol edilmesi gereken uzunluğu değiştirir; güvenilirliği azaltır.",
 "III çubuk uzunluğunu farklılaştırır; sonuç cinsten mi uzunluktan mı kaynaklanıyor, ayırt edilemez."],
"Deneyde değiştirilen değişken çubuğun cinsidir (metal ya da ametal); ölçülen ise mum damlasının erime süresidir. Su sıcaklığı, daldırma derinliği (I) ve mum damlasının büyüklüğü (II) sonucu etkileyebileceği için iki çubukta aynı tutulmalıdır. III ise kontrol edilmesi gereken uzunluğu değiştirir; bakır kısa seçilirse ısı ona daha çabuk ulaşır ve karşılaştırma bozulur.",sira=True,dogru="I ve II")
# 45
q("gorus_degerlendirme","bağlam","kolay",
"Periyodik tabloyu inceleyen üç arkadaş, hidrojen hakkında konuşuyor.\nIrmak: \"Hidrojen 1. grupta yer alır ama metal değil, ametaldir.\"\nSarp: \"Hidrojen 1. gruptaki diğer elementler gibi parlak bir metaldir.\"\nNil: \"Hidrojen oda koşulunda gazdır ve elektriği iletmez.\"\n\n**Hangi arkadaşların söyledikleri doğrudur?**",
["Irmak ve Nil","Yalnız Sarp","Sarp ve Nil","Irmak, Sarp ve Nil"],
[None,"Sarp, hidrojenin bulunduğu gruba bakarak onu metal sanmıştır.",
 "Nil doğru söyler; Sarp ise hidrojenin ametal olduğunu gözden kaçırır.",
 "Sarp'ın görüşü yanlış olduğu için üç görüş birlikte doğru olamaz."],
"Hidrojen periyodik tablonun 1. grubunda gösterilir ama bu grubun metal olmayan tek elementidir; ametaldir (Irmak doğru). Oda koşulunda renksiz bir gazdır ve elektriği iletmez (Nil doğru). Sarp, bir elementin sınıfını yalnız grubuna bakarak belirlemiş; bu, sık yapılan bir yanılgıdır.")
# 46
CIZ["P32"]=agac(["Elementlerin çoğu metaldir.","Yarı metaller oda koşulunda gazdır.","Ametaller genellikle mattır.",
  "Argon bir soygazdır.","Metaller kırılgandır.","Silisyum yarı metaldir.","Soygazlar 1. gruptadır."])
q("agac","görselli","zor",
"Gizem, tanılayıcı dallanmış ağaç etkinliğinde ilk kutudan başlayıp her ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendiriyor ve 1 numaralı çıkışa ulaşıyor. Öğretmeni, Gizem'in yalnızca bir ifadeyi yanlış değerlendirdiğini söylüyor.\n\n**Gizem'in yanlış değerlendirdiği ifade hangisidir?**",
["Yarı metaller oda koşulunda gazdır.","Elementlerin çoğu metaldir.","Argon bir soygazdır.","Metaller kırılgandır."],
[None,"Bu ifade doğrudur; Gizem onu yanlış sayıp Y okunu izleseydi ağacın alt yarısına geçer ve 1 numaralı çıkışa ulaşamazdı.",
 "Argon gerçekten bir soygazdır; Gizem bu ifadeyi D sayarak doğru değerlendirmiştir.",
 "Bu ifade Gizem'in izlediği yolda değildir; 1 numaralı çıkışa giden yol \"Argon bir soygazdır.\" kutusundan geçer."],
"1 numaralı çıkışa yalnız üç D cevabıyla ulaşılır: \"Elementlerin çoğu metaldir.\" (D) → \"Yarı metaller oda koşulunda gazdır.\" (D) → \"Argon bir soygazdır.\" (D). Birinci ve üçüncü ifadeler gerçekten doğrudur; ikinci ifade ise yanlıştır, çünkü yarı metallerin hepsi oda koşulunda katıdır. Gizem bu ifadeyi D saydığı için yolu sapmıştır; doğru değerlendirseydi \"Metaller kırılgandır.\" kutusuna geçip 4 numaralı çıkışa ulaşacaktı.","P32")
# 47
q("onculu","öncüllü","zor",
"Bir öğrenci, periyodik tablonun 2. periyodundaki elementler için şu çıkarımları yazıyor. (2. periyot soldan sağa Li, Be, B, C, N, O, F ve Ne elementlerinden oluşur.)\n\nI. Bu periyotta iki metal vardır.\nII. Bu periyottaki tek yarı metal bordur.\nIII. Bu periyottaki gaz hâlindeki elementlerin hepsi soygazdır.\n\n**Öğrencinin çıkarımlarından hangileri doğrudur?**",
ONC,["II de doğrudur; bor bu periyotta basamak çizgisi boyunca yer alan tek elementtir.",None,
 "III yanlıştır; azot, oksijen ve flor da gazdır ve ametaldir.","I doğrudur; lityum ve berilyum metaldir. III ise yanlıştır."],
"2. periyotta lityum ve berilyum metaldir (I doğru). Bor, basamak çizgisi boyunca dizilen yarı metallerdendir ve bu periyodun tek yarı metalidir (II doğru). Karbon, azot, oksijen ve flor ametaldir; azot, oksijen ve flor oda koşulunda gazdır. Bu periyottaki tek soygaz neondur; III yanlıştır.",sira=True,dogru="I ve II")
# 48
q("neden_sonuc","bağlam","zor",
"Bilgisayar teknisyeni Ozan, silisyumdan yapılmış işlemci yongasının üzerine bakır bir soğutma bloğu yerleştiriyor. Blok, yongada oluşan ısıyı hızla dışarı taşıyor. Ozan vidaları fazla sıkınca bakır blok zarar görmüyor, ancak yonga çatlıyor.\n\n**Ozan'ın karşılaştığı iki sonucu birlikte açıklayan özellikler hangileridir?**",
["Bakırın ısıyı iyi iletmesi ve silisyumun kırılgan olması",
 "Bakırın elektriği iyi iletmesi ve silisyumun parlak olması",
 "Bakırın ısıyı iyi iletmesi ve silisyumun kolay işlenmesi",
 "Bakırın tepkimeye girmemesi ve silisyumun kırılgan olması"],
[None,"Bu bilgiler doğrudur ama ısının taşınmasını da yonganın çatlamasını da açıklamaz.",
 "Silisyum kolay işlenseydi basınç altında çatlamaz, biçim değiştirirdi.",
 "Tepkimeye girmeme soygazlara özgüdür; ısının dışarı taşınmasını da açıklamaz."],
"Isının yongadan hızla uzaklaşması, bir metal olan bakırın ısıyı iyi iletmesiyle açıklanır. Vidalar sıkıldığında bakırın zarar görmeyip yonganın çatlaması ise silisyumun bir yarı metal olarak kırılgan olmasındandır. B seçeneğindeki özellikler doğru olsa da gözlenen iki sonuçla ilgili değildir; neden seçilirken sonuçla bağ kurulmalıdır.",kurgu="KG17")

# 49
CIZ["P34"]=pt(boya="hepsi",per=5,lejant="MYAS",gen=(6,3.1))
q("veri_yorumlama","görselli","orta",
"Bir ders kitabında periyodik tablonun ilk beş periyodu, elementlerin sınıflarına göre renklendirilmiş olarak veriliyor.\n\n**Renklendirilmiş tabloya göre aşağıdaki ifadelerden hangisi doğrudur?**",
["Tablodaki elementlerin çoğunluğu metaldir.","Yarı metaller tablonun en solunda toplanmıştır.",
 "Her periyotta en az bir metal bulunur.","Ametallerin hepsi 17. gruptadır."],
[None,"Turuncu yarı metal kutuları basamaklı çizgi boyunca, tablonun sağ tarafındadır.",
 "1. periyotta hiç mavi kutu yoktur; bu periyotta yalnız hidrojen ve helyum bulunur.",
 "Yeşil ametal kutuları 1, 14, 15, 16 ve 17. gruplara dağılmıştır."],
"Tabloda mavi metal kutuları sol tarafı ve ortadaki geniş bölümü kaplar; 4. ve 5. periyotlarda kutuların çoğu mavidir. Bu da elementlerin çoğunluğunun metal olduğunu gösterir. C seçeneği 1. periyodu gözden kaçırır; bu periyotta yalnız bir ametal (H) ve bir soygaz (He) vardır.","P34")
# 50
q("hata_bulma","bağlam","zor",
"Talha, periyodik tablodaki bir elementin metal mi ametal mi olduğunu belirlemek için defterine bir kural yazıyor: \"Bir element basamaklı çizginin solundaysa metal, sağındaysa ametaldir. Bunun dışında başka bir sınıf yoktur.\"\n\n**Talha'nın kuralındaki eksiklik ya da hata aşağıdakilerden hangisidir?**",
["Çizgi boyunca dizilen yarı metalleri ve 18. gruptaki soygazları ayrı sınıflar olarak dikkate almamıştır.",
 "Metallerin çizginin sağında, ametallerin solunda olduğunu ters yazmıştır.",
 "Periyodik tabloda böyle bir çizgi bulunmadığını gözden kaçırmıştır.",
 "Hidrojenin 18. grupta yer aldığını dikkate almamıştır."],
[None,"Metallerin çizginin solunda, ametallerin sağında olduğu doğru yazılmıştır.",
 "Periyodik tabloda metallerle ametalleri ayıran basamaklı çizgi gösterilir.",
 "Hidrojen 18. grupta değil 1. grupta yer alır; kuralın asıl eksiği başka sınıfları yok saymasıdır."],
"Talha'nın kuralındaki yön doğrudur: metaller çizginin solunda, ametaller sağındadır. Ancak çizgi boyunca dizilen bor, silisyum, germanyum gibi elementler yarı metaldir; 18. gruptaki elementler de soygaz olarak ayrı bir sınıfta incelenir. Kural bu iki sınıfı yok saydığı için eksiktir. Ayrıca çizginin solunda olduğu hâlde hidrojen bir ametaldir; bu da kuralın istisnasıdır.")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P35"]=("""One panel: laboratory materials laid out neatly on a white table, seen from slightly above. Left: a simple circuit kit consisting of one battery in a holder, one small light bulb in a holder, and three insulated wires ending in two crocodile clips. Middle: a small steel hammer and a small steel anvil block. Right: four unlabelled element samples of the same size in four small identical glass dishes: a dull grey rod, a shiny grey strip, a small shiny dark-grey crystal piece, and a dull pale yellow lump. Also a pair of safety goggles and protective gloves. No people, no text, no numbers.""",["Devre takımı","Çekiç ve örs","Dört örnek"])
o("deney_tasarimi","orta",
"Bir laboratuvar teknisyeni, etiketleri kaybolmuş dört element örneğinin hangilerinin metal olduğunu belirlemek istiyor. Kullanabileceği malzemeler fotoğrafta gösterilmiştir.",
[("Örneklerin metal olup olmadığını anlamak için fotoğraftaki malzemelerle yapılabilecek iki test yazınız ve her testte neyi gözleyeceğinizi belirtiniz.","1) Devre testi: Örneği iki kıskacın arasına bağlayıp ampulün ışık verip vermediğini gözlemek. 2) Çekiç testi: Örneği örs üzerinde dövüp kırılmadan yassılaşıp yassılaşmadığını gözlemek.",3,
  "İki testi doğru yazıp yalnız birinde gözlenecek sonucu belirten cevap 2 puan; yalnız bir testi gözlemiyle birlikte yazan cevap 1 puan."),
 ("Devre testinde sonuçların karşılaştırılabilir olması için hangi değişkenler sabit tutulmalıdır? İki tanesini yazınız.","Aynı pil, aynı ampul ve kablolar kullanılmalı; örneklerin boyu ve kalınlığı birbirine yakın olmalı; kıskaçlar örneklere aynı uzaklıktan bağlanmalıdır.",2,
  "Sabit tutulması gereken değişkenlerden yalnız birini yazan cevap 1 puan."),
 ("Bir örnek ampulü sönük yakmış ve çekiçle vurulunca kırılmıştır. Bu örneğin sınıfı ne olabilir? Gerekçesini yazınız.","Yarı metal olabilir; elektriği metallerden az ama ametallerden iyi iletmesi ve kırılgan olması yarı metallerin özelliğidir.",2,
  "\"Yarı metal\" cevabını gerekçesiz veren ya da gerekçede yalnız bir gözlemi kullanan cevap 1 puan.")],"P35")
# O2
CIZ["P36"]=pt(harf={(1,1):"A",(3,2):"B",(4,14):"C",(3,17):"D",(2,18):"E",(4,10):"F"},per=4)
o("karsilastirma","orta",
"Bir çalışma etkinliğinde altı elementin periyodik tablodaki yeri A, B, C, D, E ve F harfleriyle işaretlenmiştir.",
[("A–F elementlerini metal, yarı metal, ametal ve soygaz olarak sınıflandırınız.","Metal: B ve F. Yarı metal: C. Ametal: A ve D. Soygaz: E.",3,
  "Altı elementten beş ya da dördünü doğru sınıflandıran cevap 2 puan; iki ya da üçünü doğru sınıflandıran cevap 1 puan."),
 ("A elementinin sınıfını belirlerken yapılabilecek yaygın hata nedir? Açıklayınız.","A 1. grupta olduğu için metal sanılabilir; oysa bu konum hidrojenin yeridir ve hidrojen 1. grupta olmasına rağmen ametaldir.",2,
  "A'nın ametal olduğunu belirtip hatanın grup numarasına bakmaktan kaynaklandığını açıklamayan cevap 1 puan."),
 ("E elementinin bulunduğu gruptaki elementlerin ortak iki özelliğini yazınız.","E 18. gruptadır, soygazdır: oda koşulunda gazdır, başka elementlerle tepkimeye girme eğilimi yok denecek kadar azdır, tanecikleri tek atomludur.",2,
  "Soygaz olduğunu belirtip yalnız bir ortak özellik yazan cevap 1 puan.")],"P36")
# O3
GEM["P37"]=("""Three panels side by side showing tests on three different solid element samples of equal size, straight side view, same scale. Panel 1: a shiny reddish metal strip connected between two crocodile clips of a battery-and-bulb circuit; the bulb is glowing brightly. Panel 2: a shiny dark blue-grey crystalline piece connected in an identical circuit; the bulb glows only dimly. Panel 3: a dull pale yellow lump connected in an identical circuit; the bulb is completely dark. All three circuits use identical batteries, bulbs and wires. No people, no text, no numbers.""",["1","2","3"])
o("deney_yorumlama","kolay",
"Bir öğrenci, aynı boyuttaki üç element örneğini özdeş devrelere bağlayarak ampullerin durumunu gözlemliyor.",
[("Fotoğraflardaki ampullerin durumuna göre örnekleri elektrik iletkenliği bakımından çoktan aza sıralayınız.","1 > 2 > 3. 1. örnekte ampul parlak, 2. örnekte sönük yanmış, 3. örnekte hiç yanmamıştır.",2,
  "Sıralamayı doğru verip ampullerin durumunu gerekçe olarak göstermeyen cevap 1 puan."),
 ("Her örneğin hangi sınıfta olabileceğini gözleme dayanarak yazınız.","1: metal (parlak ve elektriği iyi iletir). 2: yarı metal (parlak ama elektriği az iletir). 3: ametal (mat ve elektriği iletmez).",3,
  "Üç örnekten ikisini doğru sınıflandıran cevap 2 puan; birini doğru sınıflandıran cevap 1 puan."),
 ("2. örneğin sınıfından emin olmak için yapılabilecek ek bir testi gerekçesiyle yazınız.","Bu deney tek başına yetmez; ara iletkenliğe ek olarak örneği çekiçle dövüp kırılgan olup olmadığına da bakmalıdır. Parlak ve kırılgan olması yarı metal olduğunu destekler.",2,
  "Ek test önerip neden gerektiğini açıklamayan cevap 1 puan.")],"P37")
# O4
GEM["P38"]=("""Two panels side by side. Panel 1: a night street scene with a shop front showing a glowing red-orange gas-discharge glass tube sign bent into a simple flower shape (no letters). Panel 2: inside a lighting factory, a worker's gloved hand holding a clear incandescent light bulb with a coiled filament, next to a grey gas cylinder connected by a thin hose to a bulb-filling machine. No faces, no text, no numbers, no logos.""",["1 · Neon","2 · Argon"])
o("neden_sonuc","orta",
"Fotoğraflarda, iki soygazın kullanıldığı ürünler gösterilmiştir: 1'de neonlu ışıklı tabela, 2'de argon doldurulan akkor ampul.",
[("Neon ve argonun periyodik tablodaki ortak yerini ve bu gruptaki elementlerin tepkimeye girme eğilimini yazınız.","İkisi de 18. gruptadır; bu gruptaki soygazların başka elementlerle tepkimeye girme eğilimi yok denecek kadar azdır.",2,
  "Yalnız grubu ya da yalnız tepkime eğilimini doğru yazan cevap 1 puan."),
 ("Ampulün içine argon doldurulmasının nedenini açıklayınız.","Ampuldeki tel çalışırken çok ısınır; argon tel ile tepkimeye girmediği için telin yanıp kopmasını önler, ampulün ömrünü uzatır.",2,
  "Argonun tepkimeye girmediğini yazıp telin korunmasıyla ilişkilendirmeyen cevap 1 puan."),
 ("Ampulün içine argon yerine oksijen doldurulsaydı ne olurdu? Gerekçesiyle yazınız.","Isınan tel oksijenle tepkimeye girerek yanar ve kısa sürede koparak ampul bozulurdu; oksijen tepkimeye yatkın bir ametaldir.",2,
  "Telin bozulacağını söyleyip nedeni oksijenin tepkimeye girmesine bağlamayan cevap 1 puan.")],"P38")
# O5
CIZ["P39"]=pt(boya={(1,1):"M",(3,13):"Y",(2,14):"Y"},sembol=True,per=4,lejant="MYAS",gen=(6,3.0))
o("hata_bulma","zor",
"Bir öğrenci periyodik tablonun ilk dört periyodunu elementlerin sınıflarına göre boyamıştır. Öğretmeni, boyamada üç hata olduğunu söylüyor.",
[("Boyamadaki üç hatalı elementi bulunuz ve her birinin doğru sınıfını yazınız.","H (hidrojen): metal boyanmış, ametal olmalı. Al (alüminyum): yarı metal boyanmış, metal olmalı. C (karbon): yarı metal boyanmış, ametal olmalı.",3,
  "Üç hatadan ikisini doğru sınıfıyla bulan cevap 2 puan; birini doğru sınıfıyla bulan cevap 1 puan."),
 ("Öğrencinin alüminyum ve karbonu yanlış boyamasının olası nedenini açıklayınız ve bu hatayı önleyecek kuralı yazınız.","Basamaklı çizgiye yakın her elementi yarı metal sanmıştır. Yarı metaller yalnız çizgiye bitişik ve çizginin sağındaki kutulardadır; alüminyum çizginin solunda kaldığı için metal, karbon ise bordan sonra geldiği için ametaldir.",2,
  "Hatanın nedenini doğru açıklayıp doğru kuralı yazmayan cevap 1 puan."),
 ("Tablodaki 4. periyotta kaç yarı metal vardır? Adlarını yazınız.","İki: germanyum (Ge) ve arsenik (As).",2,
  "Sayıyı doğru verip adlardan yalnız birini yazan cevap 1 puan.")],"P39")
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Takı atölyesinde çalışan Ada, \"Bakır, alüminyuma göre daha kolay ince levha hâline gelir.\" sözünün doğru olup olmadığını araştıracak. Atölyede aynı boyutta kesilmiş bakır ve alüminyum küpler, bir örs, belirli yükseklikten bırakılabilen bir ağırlık ve kumpas (kalınlık ölçer) var.",
[("Ada'nın deneyindeki bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: metalin cinsi (bakır ya da alüminyum). Bağımlı: vuruşlardan sonra örneğin kalınlığı. Kontrol: küplerin başlangıç boyutu, bırakılan ağırlık, ağırlığın bırakıldığı yükseklik, vuruş sayısı.",3,
  "Bağımsız değişkeni metalin cinsi olarak yazan 1 puan, bağımlı değişkeni kalınlık olarak yazan 1 puan, en az iki kontrol değişkeni yazan 1 puan alır."),
 ("Deneyin adımlarını sırasıyla yazınız.","1) İki küpün kalınlığını kumpasla ölçmek. 2) Bakır küpü örse koyup ağırlığı aynı yükseklikten belirli sayıda bırakmak. 3) Aynı işlemi alüminyum küpe uygulamak. 4) İki örneğin son kalınlıklarını ölçüp karşılaştırmak.",2,
  "İki metale aynı işlemi uygulamayı yazıp yüksekliğin ya da vuruş sayısının aynı tutulacağını belirtmeyen cevap 1 puan."),
 ("Ada küplerden biriyle aynı boyutta bir kükürt parçası denediğinde ölçüm yapamamıştır. Bunun nedenini elementlerin sınıfıyla açıklayınız.","Kükürt bir ametaldir; katı ametaller kırılgandır. Parça ilk vuruşta ufalandığı için yassılaşmaz ve kalınlığı ölçülemez; bakır ve alüminyum ise metal oldukları için yassılaşır.",2,
  "Kükürdün kırıldığını yazıp bunu ametal olmasıyla ilişkilendirmeyen cevap 1 puan.")])

# O7
GEM["P40"]=("""Two panels side by side. Panel 1: a historic large silver airship (rigid zeppelin) flying above a field, with a large orange fire burning at its tail end and dark smoke. Panel 2: a modern smaller white airship (blimp) flying safely over a stadium on a sunny day. Both airships drawn in side view at similar scale. No text, no numbers, no logos.""",["1 · Hidrojenli","2 · Helyumlu"])
o("karar","orta",
"Fotoğraflarda eski bir hidrojenli hava gemisi ile günümüzde kullanılan helyumlu bir hava gemisi gösterilmiştir. Hidrojen ve helyum havadan hafif gazlardır.",
[("Hidrojen ve helyum hangi element sınıflarındadır? Periyodik tablodaki yerlerini yazınız.","Hidrojen ametaldir, 1. periyotta 1. gruptadır. Helyum soygazdır, 1. periyotta 18. gruptadır.",2,
  "İki elementin sınıfını doğru yazıp yerlerini belirtmeyen ya da yalnız birini tam doğru veren cevap 1 puan."),
 ("Fotoğraflardaki durumu dikkate alarak hava gemilerinde helyumun tercih edilme nedenini açıklayınız.","Hidrojen havadaki oksijenle kolayca tepkimeye girerek yanar; 1. fotoğraftaki yangın bunu gösterir. Helyum soygaz olduğu için tepkimeye girme eğilimi çok azdır ve yanmaz; bu yüzden güvenlidir.",3,
  "Helyumun yanmadığını yazıp hidrojenin yanıcılığıyla karşılaştırmayan cevap 2 puan; yalnız \"helyum güvenlidir\" diyen cevap 1 puan."),
 ("Helyum yerine yanmayan başka bir soygaz olan argon kullanılabilir mi? Gerekçesiyle yazınız. (Argon havadan ağırdır.)","Kullanılamaz; argon yanmasa da havadan ağır olduğu için hava gemisini yükseltemez.",2,
  "\"Kullanılamaz\" deyip gerekçe olarak havadan ağır olmasını yazmayan cevap 0 puan; gerekçeyi doğru yazıp sonucu açıkça belirtmeyen cevap 1 puan.")],"P40")
# O8
CIZ["P41"]=tablo(["Özellik","Metaller","Yarı metaller","Ametaller"],
   [["Parlaklık","parlak","parlak ya da mat","genellikle mat"],["Elektrik iletkenliği","çok iyi","ara düzeyde","genellikle iletmez"],
    ["Dövülünce","yassılaşır","kırılır","katıları kırılır"],["Oda koşulunda hâl","cıva dışında katı","katı","katı, sıvı ya da gaz"]],gen=(6,2.1))
o("karsilastirma","orta",
"Tabloda metallerin, yarı metallerin ve ametallerin bazı genel özellikleri karşılaştırılmıştır.",
[("Tabloya göre yarı metallerin metallere ve ametallere benzeyen birer özelliğini yazınız.","Metallere benzer: parlak olabilmeleri (ve katı olmaları). Ametallere benzer: dövülünce kırılmaları.",2,
  "Yalnız metallere ya da yalnız ametallere benzeyen bir özelliği doğru yazan cevap 1 puan."),
 ("Elektrik iletkenliği satırına göre yarı metallerin teknolojide neden önemli olduğunu açıklayınız.","Elektriği ara düzeyde iletmeleri, iletkenliklerinin koşullara göre (ör. ışıkla) değiştirilebilmesini sağlar; bu yüzden silisyum gibi yarı metaller bilgisayar yongalarında ve güneş panellerinde kullanılır.",3,
  "Ara iletkenliği belirtip bir kullanım alanı yazmayan cevap 2 puan; yalnız kullanım alanı yazan cevap 1 puan."),
 ("Oda koşulunda sıvı olan bir element parlak ve elektriği iyi iletiyorsa bu elementin sınıfını tablodaki bir bilgiye dayanarak yazınız.","Metaldir (cıva). Tabloda metallerin \"cıva dışında katı\" olduğu yazmaktadır; parlaklık ve iyi iletkenlik de metal özellikleridir.",2,
  "\"Metal\" cevabını verip tablodaki istisnadan söz etmeyen cevap 1 puan.")],"P41")
# O9
CIZ["P42"]=cubuk(["K","L","M","N","R"],[0,100,0,30,95],"Ampul parlaklığı (%)",renk="#4db6ac",ylim=(0,112))
o("veri_yorumlama","orta",
"Bir öğrenci, beş katı elementi özdeş devrelere bağlayıp ampulün parlaklığını ölçüyor. Örneklerden ikisi çekiçle dövülünce kırılmış, biri ufalanmış, ikisi yassılaşmıştır; K ve M mat, diğerleri parlaktır.",
[("Grafiğe göre elektriği iyi ileten örnekleri bulunuz ve sınıflarını yazınız.","L ve R; ampulü %100 ve %95 parlaklıkla yakmışlardır. Elektriği iyi iletmeleri metal olduklarını düşündürür.",2,
  "Örnekleri doğru bulup sınıfı yazmayan cevap 1 puan."),
 ("N örneğinin sınıfını grafikteki veriye dayanarak tahmin ediniz ve gerekçesini yazınız.","Yarı metal; ampulü %30 parlaklıkla yakmıştır, yani elektriği metallerden az ama ametallerden iyi iletir. Parlak olması da bu sonucu destekler.",2,
  "\"Yarı metal\" cevabını gerekçesiz veren cevap 1 puan."),
 ("K ve M örneklerinin aynı sınıfta olup olamayacağını grafikteki ve metindeki bilgileri kullanarak açıklayınız.","İkisi de mat ve elektriği iletmez; ametal olabilirler. Biri ufalanmış, diğeri kırılmıştır; katı ametaller kırılgan olduğu için iki gözlem de ametal sınıfıyla uyumludur.",3,
  "K ve M'nin ametal olabileceğini yazıp iletkenlik verisini kullanan ama kırılganlık bilgisini kullanmayan cevap 2 puan; yalnız \"aynı sınıftadır\" diyen cevap 1 puan.")],"P42")
# O10
GEM["P43"]=("""Two panels side by side, each showing a close-up of a clear incandescent light bulb lying on a white table after many hours of use, same scale, straight side view. Panel 1: the bulb glass is perfectly clear and the thin coiled filament inside is intact and continuous. Panel 2: the bulb glass has a dark grey-black deposit on the inside, and the coiled filament is broken in the middle, the two broken ends hanging apart. No text, no numbers, no logos.""",["1","2"])
o("varsayim","zor",
"Bir lamba fabrikasının kalite kontrol bölümünde, aynı süre çalıştırılmış iki ampul inceleniyor. Bunlardan birinin içi argonla doldurulmuştur, diğerinin camında üretim sırasında görünmeyen ince bir çatlak oluşmuştur.",
[("Hangi ampulün camı çatlaktır? Fotoğraftaki gözleme dayanarak açıklayınız.","2. ampulün; çatlaktan içeri hava girmiş, havadaki oksijen ısınan telle tepkimeye girmiştir. Bu yüzden 2. ampulde tel kopmuş, cam kararmıştır.",3,
  "2. ampulü seçip telin kopmasını gerekçe gösteren ama oksijenden söz etmeyen cevap 2 puan; yalnız \"2. ampul\" diyen cevap 1 puan."),
 ("1. ampulde telin sağlam kalmasını argonun sınıfıyla ilişkilendirerek açıklayınız.","Argon bir soygazdır; tepkimeye girme eğilimi çok az olduğu için ısınan telle tepkimeye girmez, tel bozulmaz.",2,
  "Argonun tepkimeye girmediğini yazıp soygaz olduğunu belirtmeyen cevap 1 puan."),
 ("Fabrika argon yerine helyum kullanmayı düşünseydi tel korunur muydu? Gerekçesiyle yazınız.","Korunurdu; helyum da bir soygazdır ve telle tepkimeye girmez.",2,
  "\"Korunurdu\" deyip gerekçe yazmayan cevap 1 puan.")],"P43")
# O11
CIZ["P44"]=tanecik_kutu([("1","tek"),("2","iki"),("3","metal"),("4","kristal")],gen=(6,2.3))
o("model_benzetme","orta",
"Bir öğrenci, oda koşulundaki dört farklı elementin taneciklerini kutular içinde modellemiştir. Birbirine değen ya da çizgiyle bağlanan küreler aynı yapıda bağlı atomları göstermektedir.",
[("Hangi kutular gaz hâlindeki bir elementi gösterir? Modeldeki hangi ayrıntıya baktığınızı yazınız.","1 ve 2. kutular; tanecikler arasında çok boşluk vardır ve tanecikler düzensiz dağılmıştır.",2,
  "Kutuları doğru bulup gerekçe yazmayan cevap 1 puan."),
 ("Bu iki gaz kutusundan hangisi bir soygaz olabilir? Gerekçesiyle yazınız.","1. kutu; tanecikleri birbirine bağlanmamış tek atomlardır. Soygazlar tepkimeye girme eğilimleri çok az olduğu için tek atom hâlinde bulunur. 2. kutudaki iki atomlu moleküller oksijen gibi ametal gazlara uyar.",3,
  "1. kutuyu seçip tek atomlu yapıyı gerekçe gösteren ama tepkime eğilimiyle ilişkilendirmeyen cevap 2 puan; yalnız \"1. kutu\" diyen cevap 1 puan."),
 ("3. kutudaki element parlak ve tel hâline getirilebiliyorsa hangi sınıftadır? Bu sınıfın periyodik tablodaki yerini yazınız.","Metaldir; periyodik tablonun sol tarafında ve orta bölümünde, basamaklı çizginin solunda yer alır.",2,
  "Sınıfı doğru verip yerini belirtmeyen cevap 1 puan.")],"P44")
# O12 — deney tasarlatan
GEM["P45"]=("""One panel: materials on a school laboratory table, side view. Two identical tall clear glass jars, two identical short white candles on small saucers, a box of matches, a grey gas cylinder with a valve and a thin rubber hose, and a pair of safety goggles. Nothing else. No people, no text, no numbers.""",[])
o("deney_tasarimi","orta",
"Bir öğretmen, fotoğraftaki malzemelerle argonun yanmayı desteklemediğini öğrencilerine göstermek istiyor. Gaz tüpünde argon vardır.",
[("Bu gösteri deneyinin adımlarını yazınız.","1) İki mumu aynı anda yakmak. 2) Kavanozlardan birini hortumla tüpten gelen argonla doldurmak, diğerini hava ile bırakmak. 3) İki kavanozu aynı anda mumların üzerine kapatmak. 4) Mumların ne kadar sürede söndüğünü gözlemek.",3,
  "Bir kavanozun argonla doldurulduğunu ve karşılaştırma için hava dolu bir kavanoz kullanıldığını belirten ama sırayı eksik veren cevap 2 puan; yalnız argonlu kavanozu anlatan cevap 1 puan."),
 ("Hava dolu kavanozun deneydeki görevini açıklayınız.","Karşılaştırma (kontrol) düzeneğidir; mumun sönmesinin kavanozun kapatılmasından değil argondan kaynaklandığını gösterir.",2,
  "\"Karşılaştırma için\" deyip neyi ayırt ettiğini açıklamayan cevap 1 puan."),
 ("Beklenen sonucu argonun özelliğiyle açıklayınız.","Argonlu kavanozdaki mum hemen söner, hava dolu kavanozdaki mum bir süre yanar. Argon soygaz olduğu için yanma tepkimesine katılmaz ve oksijenin yerini aldığı için mum yanamaz.",2,
  "Sonucu doğru yazıp argonun tepkimeye girmemesiyle ilişkilendirmeyen cevap 1 puan.")],"P45")
# O13
o("gorus_degerlendirme","orta",
"Periyodik tabloyu inceleyen üç öğrenci tartışıyor.\nHira: \"Periyodik tabloda elementlerin çoğu metaldir; metaller tablonun solunda ve ortasında yer alır.\"\nEmir: \"18. gruptaki elementler gaz olduğu için ametal sayılır, ayrı bir sınıf değildir.\"\nLeyla: \"Hidrojen 1. grupta olduğuna göre lityum ve sodyum gibi metaldir.\"",
[("Hangi öğrencinin görüşü doğrudur? Gerekçesiyle yazınız.","Hira; tablodaki elementlerin büyük çoğunluğu metaldir ve basamaklı çizginin solunda, tablonun sol ve orta bölümünde yer alır.",2,
  "Hira'yı seçip gerekçe yazmayan cevap 1 puan."),
 ("Emir'in görüşündeki yanlışı açıklayınız.","18. gruptaki elementler soygazdır; tepkimeye girme eğilimleri çok az olduğu için ametallerden ayrı bir sınıf olarak incelenir. Gaz olmak tek başına ametal olmak demek değildir.",2,
  "Soygazların ayrı sınıf olduğunu söyleyip gerekçe yazmayan cevap 1 puan."),
 ("Leyla'nın görüşünü düzeltiniz.","Hidrojen 1. grupta yer alır ama metal değil ametaldir; oda koşulunda gazdır ve elektriği iletmez.",2,
  "Hidrojenin ametal olduğunu belirtip özelliklerinden söz etmeyen cevap 1 puan.")])
# O14
GEM["P46"]=("""Two panels side by side. Panel 1: a close-up of a thin, round, mirror-like shiny dark blue-grey silicon wafer disc held by plastic tweezers above a clean white table; a few sharp shiny fragments of a broken wafer lie on the table beside it. Panel 2: a solar panel on a house roof under the sun, the dark blue cells clearly visible in a grid pattern. No people's faces, no text, no numbers, no logos.""",["1 · Silisyum levha","2 · Güneş paneli"])
o("neden_sonuc","zor",
"Fotoğraflarda yarı metal olan silisyumdan yapılmış ince levhalar ve bu levhalarla üretilen bir güneş paneli gösterilmiştir.",
[("1. fotoğrafta silisyumun hangi özelliği metallere, hangi özelliği ametallere benzer? Fotoğraftaki ayrıntılara dayanarak yazınız.","Parlak görünüşü metallere benzer; kırılan levhanın keskin parçalara ayrılması (kırılgan olması) ametallere benzer.",2,
  "İki özellikten yalnız birini doğru eşleştiren cevap 1 puan."),
 ("Silisyumun periyodik tablodaki yerini sınıfıyla ilişkilendirerek açıklayınız.","Silisyum 3. periyotta 14. gruptadır; metallerle ametalleri ayıran basamaklı çizgiye bitişik kutudadır, bu konumdaki elementler yarı metaldir.",2,
  "Yerini doğru verip basamak çizgisiyle ilişkilendirmeyen cevap 1 puan."),
 ("Güneş panellerinde neden bakır gibi bir metal yerine silisyum kullanıldığını açıklayınız.","Silisyum elektriği ara düzeyde iletir ve ışık düşünce iletkenliği artar; ışığı elektriğe çeviren katman için bu özellik gerekir. Bakır her durumda iyi iletir, ışığa göre değişmez.",3,
  "Ara iletkenliği belirtip ışıkla değişmesinden söz etmeyen cevap 2 puan; yalnız \"silisyum yarı metaldir\" diyen cevap 1 puan.")],"P46")
# O15
CIZ["P47"]=serit(2,goster="beyaz")
o("surec_siralama","kolay",
"Şeritte periyodik tablonun 2. periyodundaki elementler soldan sağa sıralanmıştır.",
[("Şeritteki elementleri metal, yarı metal, ametal ve soygaz olarak gruplandırınız.","Metal: Li, Be. Yarı metal: B. Ametal: C, N, O, F. Soygaz: Ne.",3,
  "Dört gruptan üçünü doğru oluşturan cevap 2 puan; iki grubu doğru oluşturan cevap 1 puan."),
 ("Soldan sağa ilerlerken sınıfların sırası nasıldır? Bu sıranın diğer periyotlarda da görülen ortak yönünü yazınız.","Metal → yarı metal → ametal → soygaz. Her periyotta metaller solda, ametaller sağda yer alır ve periyot bir soygazla biter.",2,
  "Sırayı doğru verip ortak yönü yazmayan cevap 1 puan."),
 ("Şeritteki elementlerden oda koşulunda gaz olanlardan biri soygaz değildir. Bu elementlere bir örnek verip neden soygaz olmadığını yazınız.","Azot, oksijen ya da flor; bu elementler 18. grupta değildir, tepkimeye kolay girer ve ametal sınıfındadır.",2,
  "Doğru örneği verip gerekçe yazmayan cevap 1 puan.")],"P47")
