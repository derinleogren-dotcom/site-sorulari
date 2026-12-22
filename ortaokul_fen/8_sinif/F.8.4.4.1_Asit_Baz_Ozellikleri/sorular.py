KOD="F.8.4.4.1"; AD="Asit ve bazların genel özelliklerini ifade eder."
from ciz import *
import textwrap
import matplotlib.patches as mp, matplotlib.ticker

# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
def tablo(baslik,satir,gen=(5.4,2.2),renk=None,fs=9):
    """Sütun genişliği içeriğe göre; uzun hücreler iki satıra kırılır; figüre sığar."""
    def f(ax):
        ax.axis("off"); n=len(baslik)
        sar=lambda t,w: textwrap.fill(str(t),w) if len(str(t))>w else str(t)
        ul=[max(min(len(str(baslik[j])),12),*(len(str(r[j])) for r in satir)) for j in range(n)]
        lim=[min(u,max(22,60//n)) for u in ul]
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

def _cizgi_tek(x,y,xl,yl,renk="#6a1b9a",ylim=None,gen=(5,2.8)):
    def f(ax):
        ax.plot(x,y,"-o",c=renk); ax.set_xticks(x); ax.set_xticklabels([f"{v:g}".replace(".",",") for v in x]); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3)
        if ylim: ax.set_ylim(*ylim)
        ax.spines[["top","right"]].set_visible(False)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)
def venn(sol,orta,sag,b1,b2):
    def f(ax):
        ax.set_xlim(-3.8,3.8); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-1.0,0),2.0,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((1.0,0),2.0,fc="#c8e6c9",ec="#2e7d32",alpha=.55,lw=1.5))
        ax.text(-1.8,2.15,b1,ha="center",fontsize=10,weight="bold"); ax.text(1.8,2.15,b2,ha="center",fontsize=10,weight="bold")
        for xs,L_,w in ((-1.95,sol,14),(0,orta,11),(1.95,sag,14)):
            sar=[textwrap.fill(t,w) for t in L_]; nl=[t.count("\n")+1 for t in sar]
            top=.13*(sum(nl)+.9*(len(nl)-1)); y=top
            for t,k in zip(sar,nl):
                ax.text(xs,y-.13*k,t,ha="center",va="center",fontsize=9); y-=.26*k+.24
    return (f,(5.8,3.8))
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

# ---------------------------------------------------------------- asit-baz çizimleri
KIR="#e53935"; MAV="#1e88e5"
def _beher(ax,x,y,w=1.3,h=1.5,sivi="#e3f2fd",dolu=.55):
    ax.add_patch(Rectangle((x-w/2,y),w,h*dolu,fc=sivi,ec="none",zorder=2))
    ax.plot([x-w/2,x-w/2,x+w/2,x+w/2],[y+h,y,y,y+h],c="#455a64",lw=1.6,zorder=3)
    ax.plot([x-w/2-.08,x-w/2],[y+h+.06,y+h],c="#455a64",lw=1.6,zorder=3)
def _serit(ax,x,y,ilk,son,L=1.3,w=.26):
    """turnusol şeridi: üst kısım ilk renk, alt uç (batırılan kısım) son renk"""
    ax.add_patch(Rectangle((x-w/2,y+L*.45),w,L*.55,fc=ilk,ec="#333",lw=.9,zorder=4))
    ax.add_patch(Rectangle((x-w/2,y),w,L*.45,fc=son,ec="#333",lw=.9,zorder=4))
def turnusol(paneller,gen=None):
    """panel: (etiket, kırmızı şeridin son rengi 'k'|'m', mavi şeridin son rengi 'k'|'m', alt yazı).
    Şeritlerin üst kısmı ilk rengi, çözeltideki alt kısmı son rengi gösterir."""
    R={"k":KIR,"m":MAV}
    def f(ax):
        x0=0
        for p in paneller:
            et,a,b=p[:3]; alt=p[3] if len(p)>3 else ""
            _beher(ax,x0+1.1,0,w=1.5,h=1.5,dolu=.62)
            _serit(ax,x0+.75,.18,KIR,R[a],L=2.1); _serit(ax,x0+1.45,.18,MAV,R[b],L=2.1)
            ax.text(x0+1.1,-.18,et,ha="center",va="top",fontsize=11,weight="bold")
            if alt: ax.text(x0+1.1,-.62,alt,ha="center",va="top",fontsize=9)
            x0+=2.5
        yb=-1.05 if any(len(p)>3 and p[3] for p in paneller) else -.65
        ax.set_xlim(-.2,x0-.2); ax.set_ylim(yb,2.4); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.45*len(paneller)+.2,6),2.3))
def iletken(paneller,gen=None,sivi="#e3f2fd"):
    """panel: (etiket, yanıyor mu (0/1 ya da 0..1 parlaklık), alt yazı)"""
    def f(ax):
        x0=0
        for p in paneller:
            et,par=p[:2]; alt=p[2] if len(p)>2 else ""
            cx=x0+1.3; _beher(ax,cx,0,w=1.8,h=1.4,sivi=sivi,dolu=.6)
            for ex in (cx-.45,cx+.45): ax.add_patch(Rectangle((ex-.06,.2),.12,1.65,fc="#90a4ae",ec="#333",zorder=4))
            ax.plot([cx-.45,cx-.45,cx-.2],[1.85,2.6,2.6],c="#333",lw=1.4); ax.plot([cx+.45,cx+.45,cx+.25],[1.85,2.6,2.6],c="#333",lw=1.4)
            # pil (sol üst) ve ampul (sağ üst) tek telde
            ax.add_patch(Rectangle((cx-1.0,2.45),.55,.3,fc="#ffd54f",ec="#333",zorder=3)); ax.add_patch(Rectangle((cx-.45,2.53),.06,.14,fc="#333",zorder=3))
            ax.plot([cx-1.0,cx-1.15,cx-1.15,cx+1.15,cx+1.15,cx+.9],[2.6,2.6,3.2,3.2,2.6,2.6],c="#333",lw=1.4)
            ax.plot([cx-.39,cx-.2],[2.6,2.6],c="#333",lw=1.4)
            bx=cx+.62; ax.add_patch(mp.Circle((bx,2.72),.24,fc="#fff176" if par else "white",ec="#333",lw=1.2,zorder=4))
            ax.plot([bx-.28,bx-.28+.0],[2.6,2.6],c="#333"); ax.plot([cx+.25,bx-.2],[2.6,2.6],c="#333",lw=1.4); ax.plot([bx+.2,cx+.9],[2.6,2.6],c="#333",lw=1.4)
            if par:
                for a in np.linspace(0,np.pi,6):
                    L_=.12+.25*par; ax.plot([bx+.3*np.cos(a),bx+(.3+L_)*np.cos(a)],[2.72+.3*np.sin(a),2.72+(.3+L_)*np.sin(a)],c="#f9a825",lw=1.4,zorder=2)
            ax.text(cx,-.18,et,ha="center",va="top",fontsize=11,weight="bold")
            if alt: ax.text(cx,-.62,alt,ha="center",va="top",fontsize=9)
            x0+=2.9
        ax.set_xlim(-.2,x0-.3); ax.set_ylim(-1.1,3.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.6*len(paneller)+.2,6),2.4))
IYON={"H⁺":("#ef9a9a","#c62828"),"OH⁻":("#90caf9","#1565c0"),"Cl⁻":("#e0e0e0","#616161"),"Na⁺":("#fff59d","#9e9d24"),
      "Ş":("#d7ccc8","#5d4037"),"HCl":("#e1bee7","#6a1b9a"),"NaOH":("#c8e6c9","#2e7d32")}
def iyon(paneller,gen=None,seed=3,lejant=None):
    """panel: (etiket, [(iyon, sayı)])  — su molekülleri gösterilmez"""
    def f(ax):
        x0=0; r=np.random.RandomState(seed)
        for et,ls in paneller:
            cx=x0+1.4; _beher(ax,cx,0,w=2.4,h=2.2,dolu=.95)
            ad=[a for a,k in ls for _ in range(k)]; n=max(len(ad),1)
            gc=min(3,int(np.ceil(np.sqrt(n)))); gr=int(np.ceil(n/gc))
            hucre=[(i,j) for i in range(gc) for j in range(gr)]; r.shuffle(hucre)
            for a,(i,j) in zip(ad,hucre):
                x=cx-1.2+(i+.5)*2.4/gc+r.uniform(-.06,.06); y=.05+(j+.5)*1.95/gr+r.uniform(-.03,.03)
                fc,ec=IYON[a]; ax.add_patch(mp.Circle((x,y),.27 if len(a)<4 else .4,fc=fc,ec=ec,lw=1.1,zorder=4))
                ax.text(x,y,a,ha="center",va="center",fontsize=9,weight="bold",color=ec,zorder=5)
            ax.text(cx,-.18,et,ha="center",va="top",fontsize=11,weight="bold"); x0+=3.1
        if lejant: ax.text(-.1,-.75,lejant,fontsize=9,va="top")
        ax.set_xlim(-.2,x0-.3); ax.set_ylim(-1.2 if lejant else -.7,2.4); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.6*len(paneller)+.3,6),2.3))
def iletken_temas(et,alt="",gen=(2.2,2.5)):
    """Elektrotları beherin içinde birbirine değen hatalı düzenek."""
    def f(ax):
        cx=1.3; _beher(ax,cx,0,w=1.8,h=1.4,dolu=.6)
        ax.plot([cx-.45,cx-.06],[1.85,.25],c="#78909c",lw=5,solid_capstyle="round",zorder=4)
        ax.plot([cx+.45,cx+.06],[1.85,.25],c="#78909c",lw=5,solid_capstyle="round",zorder=4)
        ax.plot([cx-.45,cx-.45,cx-.2],[1.85,2.6,2.6],c="#333",lw=1.4); ax.plot([cx+.45,cx+.45,cx+.25],[1.85,2.6,2.6],c="#333",lw=1.4)
        ax.add_patch(Rectangle((cx-1.0,2.45),.55,.3,fc="#ffd54f",ec="#333",zorder=3)); ax.add_patch(Rectangle((cx-.45,2.53),.06,.14,fc="#333",zorder=3))
        ax.plot([cx-1.0,cx-1.15,cx-1.15,cx+1.15,cx+1.15,cx+.9],[2.6,2.6,3.2,3.2,2.6,2.6],c="#333",lw=1.4)
        bx=cx+.62; ax.add_patch(mp.Circle((bx,2.72),.24,fc="#fff176",ec="#333",lw=1.2,zorder=4))
        ax.plot([cx+.25,bx-.2],[2.6,2.6],c="#333",lw=1.4); ax.plot([bx+.2,cx+.9],[2.6,2.6],c="#333",lw=1.4)
        for a in np.linspace(0,np.pi,6): ax.plot([bx+.3*np.cos(a),bx+.67*np.cos(a)],[2.72+.3*np.sin(a),2.72+.67*np.sin(a)],c="#f9a825",lw=1.4,zorder=2)
        ax.text(cx,-.18,et,ha="center",va="top",fontsize=11,weight="bold")
        if alt: ax.text(cx,-.62,alt,ha="center",va="top",fontsize=9)
        ax.set_xlim(-.2,2.8); ax.set_ylim(-1.1,3.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def kartlar(liste,gen=None,fs=9.5,fc="#fffde7",ec="#8d6e63",w=2.6,h=1.15,sut=2):
    """liste: [(etiket, metin)]"""
    n=len(liste); sat=(n+sut-1)//sut
    def f(ax):
        for i,(et,t) in enumerate(liste):
            r,c=divmod(i,sut); x=c*(w+.35); y=-r*(h+.35)
            ax.add_patch(mp.FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.04",fc=fc,ec=ec,lw=1.4))
            ax.text(x+.22,y+h-.22,et,ha="center",va="center",fontsize=10,weight="bold",color="#4e342e",
                    bbox=dict(boxstyle="circle,pad=.2",fc="white",ec=ec))
            ax.text(x+w/2+.12,y+h/2-.05,textwrap.fill(t,22),ha="center",va="center",fontsize=fs)
        ax.set_xlim(-.15,sut*(w+.35)-.2); ax.set_ylim(-(sat-1)*(h+.35)-.15,h+.15); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,sut*2.2),sat*1.05+.2))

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
CIZ["P01"]=turnusol([("K","k","k"),("L","m","m"),("M","k","m")])
q("karsilastirma","görselli","kolay",
"Bir fen öğretmeni, etiketleri silinmiş üç şişedeki sıvıları K, L ve M beherlerine koyuyor. Her behere bir kırmızı, bir mavi turnusol kâğıdı batırıyor. Şeritlerin üst kısmı turnusolün ilk rengini, sıvıdaki alt ucu ise sonraki rengini göstermektedir.\n\n**Turnusol kâğıtlarındaki renklere göre K, L ve M sıvıları hangi seçenekte doğru sınıflandırılmıştır?**",
["K: asit · L: baz · M: ne asit ne baz","K: baz · L: asit · M: ne asit ne baz","K: asit · L: baz · M: asit","K: ne asit ne baz · L: baz · M: asit"],
[None,"Mavi turnusolü kırmızıya çeviren K asittir; kırmızı turnusolü maviye çeviren L bazdır. Bu seçenek ikisini ters eşleştirmiştir.",
 "M'deki iki şeridin rengi de değişmemiştir; M asit değildir.",
 "K'de mavi şeridin alt ucu kırmızıya dönmüştür; K'nin turnusole etkisi vardır."],
"K'de mavi turnusolün ucu kırmızıya dönmüş, kırmızı turnusol değişmemiştir; bu asitlerin özelliğidir. L'de kırmızı turnusolün ucu maviye dönmüştür; bu bazların özelliğidir. M'de iki şerit de ilk rengini korumuştur; M asit ya da baz özelliği göstermez. B seçeneği, \"asit kırmızı turnusolü maviye çevirir\" yanılgısına dayanır.","P01")
# 2
CIZ["P02"]=iletken([("K",1,"sirke"),("L",0,"şekerli su"),("M",1,"sabunlu su")])
q("deney_yorumlama","görselli","kolay",
"Okulun bilim şenliği için devre kuran Selim, pil ve ampulden oluşan aynı düzeneğin metal çubuklarını sırasıyla üç ayrı sıvıya daldırıyor. Sirkenin asit, sabunlu suyun baz özelliği gösterdiğini, şekerli suyun ise ikisi de olmadığını biliyor.\n\n**Selim'in düzeneklerindeki ampullerin durumuna göre hangi sonuca ulaşılabilir?**",
["Asit ve baz özelliği gösteren sıvılar elektrik akımını iletmiştir.","Yalnız asit özelliği gösteren sıvı elektrik akımını iletmiştir.","Suda çözünen her madde sıvıyı elektrik iletken yapar.","Şekerli su, sirkeden daha iyi elektrik iletir."],
[None,"Sabunlu suyun bulunduğu M düzeneğinde de ampul yanmaktadır; baz özelliği gösteren sıvı da akımı iletmiştir.",
 "Şeker de suda çözünür ama L'de ampul yanmamıştır; her çözünen madde iletkenlik sağlamaz.",
 "Şekerli suyun bulunduğu L'de ampul hiç yanmamıştır; şekerli su akımı iletmemiştir."],
"Ampul yalnızca devreden akım geçtiğinde yanar. Sirke (K) ve sabunlu su (M) düzeneklerinde ampul yanmış, şekerli su (L) düzeneğinde yanmamıştır. Asit ve bazların sulu çözeltileri iyon içerdiği için elektrik akımını iletir; şeker ise suda iyon oluşturmaz. B seçeneği M'deki yanan ampulü gözden kaçırır.","P02")
# 3
CIZ["P03"]=iyon([("K",[("H⁺",4),("Cl⁻",4)]),("L",[("Na⁺",4),("OH⁻",4)]),("M",[("Ş",5)])],lejant="Su molekülleri gösterilmemiştir.  Ş: şeker molekülü",seed=4)
q("model_benzetme","görselli","orta",
"Bir ders kitabında, suda çözünmüş maddelerin tanecikleri üç beherde model olarak gösterilmiştir.\n\n**Modellere göre aşağıdaki yargılardan hangisi doğrudur?**",
["L'deki çözelti kırmızı turnusol kâğıdını maviye çevirir.","M'deki çözelti elektrik akımını iletir.","K'deki çözelti kırmızı turnusol kâğıdını maviye çevirir.","K ve L'deki çözeltilerin ikisi de H⁺ iyonu içerir."],
[None,"M'de yalnız şeker molekülleri vardır; iyon bulunmadığı için çözelti akımı iletmez.",
 "K'de H⁺ iyonları vardır; K asittir ve mavi turnusolü kırmızıya çevirir, kırmızı turnusolü değiştirmez.",
 "L'de H⁺ değil OH⁻ iyonları vardır."],
"K'deki çözeltide H⁺ iyonları bulunduğundan K bir asit çözeltisidir. L'de OH⁻ iyonları vardır; L bir baz çözeltisidir ve bazlar kırmızı turnusolü maviye çevirir. M'de iyon yoktur, yalnız şeker molekülleri vardır. C seçeneği asit ile bazın turnusole etkisini karıştırır.","P03")
# 4
q("neden_sonuc","bağlam","kolay",
"Laboratuvar kurallarını anlatan bir afişte \"Laboratuvardaki hiçbir maddenin tadına bakılmaz, maddelere çıplak elle dokunulmaz.\" yazmaktadır. Öğrenciler, asitlerin tadının ekşi, bazların tadının acı olduğunu kitaplarından öğrenmiştir.\n\n**Afişteki kuralın asit ve bazlarla ilgili gerekçesi aşağıdakilerden hangisidir?**",
["Birçok asit ve bazın ağza ve cilde zarar verebilmesi","Asitlerin ve bazların tatlarının birbirine benzemesi","Tatları bilindiği için denemenin yeni bilgi vermemesi","Tadına bakılan maddenin asit ya da baz özelliğini yitirmesi"],
[None,"Asitlerin tadı ekşi, bazlarınki acıdır; kuralın nedeni tatların benzemesi değil, maddelerin zarar verebilmesidir.",
 "Kuralı gereksiz tekrarı önlemek için konmuş sanmıştır; tadı bilinmeyen maddeler de tadılmaz.",
 "Tatmanın maddeyi değiştireceğini düşünmüştür; kural maddeyi değil insanı korumak içindir."],
"Kitapta asitlerin ekşi, bazların acı tadı olduğu yazsa da bu bilgi deneyle sınanmaz. Derişik asit ve bazlar ağız, göz ve cilt için yakıcı, aşındırıcı ya da tahriş edicidir; bu yüzden tadına bakılmaz, çıplak elle dokunulmaz. Tatların farklı ya da bilinen tatlar olması bu tehlikeyi ortadan kaldırmaz.")
# 5
q("olumsuz_kok","bağlam","kolay",
"Köy pazarında ev yapımı sıvı sabun satan Melis, ürününü denetleyen görevliye sabunun ele kayganlık verdiğini söylüyor. Görevli, sıvıya batırdığı kırmızı turnusol kâğıdının maviye döndüğünü görüyor.\n\n**Bu iki bilgiye dayanarak sıvı sabun için hangi tahmin <u>yapılamaz</u>?**",
["Mermere damlatılırsa gaz kabarcıkları çıkarması","Bir devreye bağlanırsa elektrik akımını iletmesi","Suda OH⁻ iyonu oluşturan bir madde içermesi","Mavi turnusol kâğıdının rengini değiştirmemesi"],
[None,"Akımı yalnız asitlerin ilettiğini sanmıştır; bazların sulu çözeltileri de iyon içerir ve akımı iletir.",
 "Bazların suda hangi iyonu oluşturduğunu karıştırmıştır; OH⁻ iyonu bazlara özgüdür.",
 "Bazın iki turnusolü de değiştirdiğini sanmıştır; baz yalnız kırmızı turnusolü maviye çevirir."],
"Kayganlık vermesi ve kırmızı turnusolü maviye çevirmesi sıvı sabunun baz özelliği gösterdiğini belirtir. Bazlar suda OH⁻ iyonu oluşturur, çözeltileri akımı iletir ve mavi turnusolü değiştirmez. Mermerle gaz oluşturmak ise asitlerin özelliğidir; bu tahmin eldeki bilgilerden çıkmaz.",kurgu="KG3")
# 6
GEM["P04"]=("""Two panels side by side, school laboratory, straight side view, same scale. Panel 1: a glass beaker filled halfway with clear vinegar, with several small white eggshell pieces at the bottom; many tiny gas bubbles are forming on the surface of the eggshell pieces and rising to the top. Panel 2: an identical glass beaker filled halfway with clear tap water, with the same amount of eggshell pieces at the bottom; there are no bubbles at all. Both beakers stand on a white bench. No people, no text, no numbers.""",["Sirke","Su"])
q("deney_yorumlama","görselli","orta",
"Bir mutfak atölyesinde aşçı adayı Barış, yumurta kabuğu parçalarını iki bardağa paylaştırıyor. Birinci bardağa sirke, ikinci bardağa su ekliyor ve birkaç dakika gözlem yapıyor.\n\n**Fotoğraflardaki gözlemlere göre Barış'ın ulaşabileceği en uygun sonuç hangisidir?**",
["Sirke yumurta kabuğuyla tepkimeye girerek gaz oluşturmuş ve kabuğu aşındırmaya başlamıştır.","Su da sirke gibi yumurta kabuğunu aşındırmıştır.","Sirkede görülen kabarcıklar, sirkenin kaynamaya başladığını gösterir.","Yumurta kabuğu sirkede yalnızca küçük parçalara bölünmüş, yeni madde oluşmamıştır."],
[None,"Sudaki kabukların yüzeyinde hiç kabarcık yoktur; su kabukla tepkimeye girmemiştir.",
 "Deney oda sıcaklığında yapılmıştır; kabarcıklar yalnız kabuk parçalarının yüzeyinde oluşmaktadır, kaynama değildir.",
 "Kabarcıklar yeni bir gaz oluştuğunu gösterir; bu yalnızca bölünme değil, kimyasal bir değişimdir."],
"Sirkedeki kabuk parçalarının yüzeyinde sürekli gaz kabarcıkları çıkmakta, sudakinde ise hiç kabarcık görülmemektedir. Asitler yumurta kabuğu ve mermer gibi maddelerle tepkimeye girip gaz oluşturur ve bu maddeleri aşındırır. Kontrol olarak kullanılan su bardağı, kabarcıkların sirkeden kaynaklandığını gösterir.","P04")
# 7
CIZ["P05"]=tablo(["Sıvı","Bilinen tadı","Mavi turnusol","Kırmızı turnusol"],
   [["Limon suyu","ekşi","kırmızı oldu","değişmedi"],["Sirke","ekşi","kırmızı oldu","değişmedi"],["Ayran","ekşimsi","kırmızı oldu","değişmedi"],["Şekerli su","tatlı","değişmedi","değişmedi"]],gen=(5.6,2.0))
q("hipotez_sinama","tablolu","orta",
"Bir gıda mühendisi, \"Tadı ekşi olarak bilinen sıvılar mavi turnusol kâğıdını kırmızıya çevirir.\" hipotezini sınıyor. Sıvıların tadına bakmıyor; tatları ürün etiketlerinden alıyor ve turnusol sonuçlarıyla birlikte tabloya yazıyor.\n\n**Tablodaki sonuçlar hipotez için ne gösterir?**",
["Tadı ekşi bilinen sıvıların hepsi mavi turnusolü kırmızıya çevirdiği için hipotezi destekler.","Şekerli su mavi turnusolü değiştirmediği için hipotezi çürütür.","Kırmızı turnusol hiçbir sıvıda değişmediği için hipotezi çürütür.","Ayranın tadı tam ekşi olmadığı için hipotez hakkında bilgi vermez."],
[None,"Şekerli suyun tadı tatlıdır; hipotez yalnız ekşi tatlı sıvılarla ilgilidir, bu sonuç hipotezle çelişmez.",
 "Asitler kırmızı turnusolün rengini değiştirmez; bu sonuç asit özelliğiyle uyumludur.",
 "Ayran da mavi turnusolü kırmızıya çevirmiştir; bu sonuç hipotezi destekleyen bir veridir."],
"Hipotez yalnızca ekşi tatlı sıvıların mavi turnusole etkisiyle ilgilidir. Tabloda tadı ekşi ya da ekşimsi bilinen üç sıvının hepsi mavi turnusolü kırmızıya çevirmiştir; bu, ekşi tadın ve mavi turnusolü kırmızıya çevirmenin asitlerin ortak özellikleri olduğuyla uyumludur. Tatlı olan şekerli suyun turnusolü değiştirmemesi hipotezle çelişmez.","P05")
# 8
GEM["P06"]=("""Two panels side by side, school laboratory, straight side view, same scale. Each panel shows an identical simple circuit: a single AA battery in a holder, a small flashlight bulb in a holder, red and black wires, and two separate vertical metal rods dipped into a glass beaker of clear liquid; the rods do not touch each other. Panel 1: the beaker contains clear distilled water and the bulb is completely dark. Panel 2: the beaker contains clear vinegar and the bulb is glowing bright yellow. Everything else identical. No people, no text, no numbers.""",["Saf su","Saf su + sirke"])
q("varsayim","görselli","orta",
"Bir öğretmen, aynı devrenin metal çubuklarını önce saf suya daldırıyor; sonra aynı saf suya bir miktar sirke ekleyip deneyi tekrarlıyor. Fotoğraflar iki denemeyi göstermektedir.\n\n**Öğretmen saf suya sirke yerine aynı miktarda şeker ekleseydi ampul için ne gözlenirdi?**",
["Yanmazdı; çünkü şeker suda iyon oluşturmaz.","Yanardı; çünkü suda çözünen her madde akımı iletir.","Yanardı; çünkü şeker de sirke gibi tatlı bir maddedir.","Daha parlak yanardı; çünkü şeker sirkeden daha kolay çözünür."],
[None,"Şeker suda çözünür ama iyon oluşturmaz; çözünmek, akım iletmek için yeterli değildir.",
 "Sirkenin tadı ekşidir; ayrıca ampulün yanması tatla değil çözeltideki iyonlarla ilgilidir.",
 "Çözünme kolaylığı iletkenliği belirlemez; şekerli su akımı hiç iletmez."],
"Saf suda ampul yanmamış, sirke eklenince yanmıştır. Sirke asit özelliği gösterir; suda H⁺ iyonu oluşturduğu için çözelti akımı iletir. Şeker suda çözünse de iyon oluşturmadığından şekerli su akımı iletmez; ampul ilk denemedeki gibi sönük kalırdı.","P06")
# 9
CIZ["P07"]=tablo(["Özellik","Asitler","Bazlar"],
   [["Tadı","ekşi","acı"],["Suda oluşturduğu iyon","H⁺","OH⁻"],["Turnusol kâğıdına etkisi","maviyi kırmızıya çevirir","kırmızıyı maviye çevirir"],["Elektrik iletkenliği","iletir","iletmez"],["Ele verdiği his","—","kayganlık"]],gen=(5.6,2.3))
q("hata_bulma","tablolu","orta",
"Defter kontrolü yapan bir öğretmen, Arda'nın asit ve bazların özelliklerini karşılaştırdığı tabloda bir satırda yanlış bilgi olduğunu söylüyor.\n\n**Arda'nın tablosundaki hangi satırda yanlış bilgi vardır?**",
["Elektrik iletkenliği","Suda oluşturduğu iyon","Turnusol kâğıdına etkisi","Tadı"],
[None,"Asitler suda H⁺, bazlar OH⁻ iyonu oluşturur; bu satır doğrudur.",
 "Asitler mavi turnusolü kırmızıya, bazlar kırmızı turnusolü maviye çevirir; bu satır doğrudur.",
 "Asitlerin tadı ekşi, bazlarınki acıdır; bu satır doğrudur."],
"Asitlerin de bazların da sulu çözeltileri iyon içerir ve elektrik akımını iletir. Arda bazlar sütununa \"iletmez\" yazarak hata yapmıştır. Tablodaki diğer satırlar, asit ve bazların ders kitabındaki genel özellikleriyle uyumludur.","P07")
# 10
q("gorus_degerlendirme","bağlam","kolay",
"Bir öğretmen, etiketi düşmüş renksiz bir sıvının asit mi baz mı olduğunun nasıl anlaşılabileceğini soruyor.\n\nEce: \"Bir damlasının tadına bakarız; ekşiyse asittir.\"\nKaan: \"Sıvıya kırmızı ve mavi turnusol kâğıdı batırıp renklerine bakarız.\"\nLale: \"Parmağımızla dokunup kayganlık hissi verip vermediğine bakarız.\"\n\n**Hangi öğrencinin önerisi hem güvenli hem de bilimsel olarak uygundur?**",
["Yalnız Kaan","Yalnız Ece","Ece ve Lale","Kaan ve Lale"],
[None,"Bilinmeyen bir maddenin tadına bakmak tehlikelidir; asit ve bazlar yakıcı olabilir.",
 "Tat almak da dokunmak da bilinmeyen maddeyle doğrudan temas gerektirir; ikisi de güvenli değildir.",
 "Lale'nin önerisi çıplak elle temas gerektirir; tahriş edici bir baz cilde zarar verebilir."],
"Turnusol kâğıdı, maddeye dokunmadan asit ve bazları ayırt etmeyi sağlar: asitler mavi turnusolü kırmızıya, bazlar kırmızı turnusolü maviye çevirir. Ekşi tat ve kayganlık asit ile bazların özellikleri olsa da bilinmeyen bir sıvıyı tatmak ya da ona dokunmak güvenli değildir. Bu yüzden yalnız Kaan'ın önerisi uygundur.")
# 11
CIZ["P08"]=sm_tanecik_sise([("K",[("H⁺","#ffcdd2",3),("Cl⁻","#c8e6c9",3)]),("L",[("Na⁺","#fff9c4",3),("OH⁻","#bbdefb",3)]),("M",[("Na⁺","#fff9c4",3),("Cl⁻","#c8e6c9",3)]),("N",[("şeker","#e1bee7",4)])])
T.append(dict(tip="deney_tasarimi",kalip="görselli",z="orta",g="P08",kurgu="KG9",
 k="Nakliye sırasında dört çözelti şişesinin etiketleri düşmüş. Depo görevlisi Berrin, içlerindeki tanecikleri bildiği bu çözeltilerin hangisinin hangi şişede olduğunu bulmak için iki deneme aracından oluşan bir takım seçecek.\n\n**Hangi takım dört çözeltinin de birbirinden ayırt edilmesini sağlar?**",
 s=["Kırmızı lahana suyu ve ampullü devre",
 "Kırmızı lahana suyu ve mermer parçası",
 "Mavi turnusol kâğıdı ve ampullü devre",
 "Kırmızı turnusol kâğıdı ve mermer parçası"],
 cel=[None,
 "M ve N ne lahana suyunun rengini değiştirir ne de mermerle tepkimeye girer; bu ikisi ayırt edilemez.",
 "L ve M mavi turnusolün rengini değiştirmez, ikisi de akımı iletir; bu ikisi ayırt edilemez.",
 "M ve N kırmızı turnusolün rengini değiştirmez, mermerle de tepkimeye girmez; bu ikisi karışır."],
 coz="K'de H⁺ bulunduğu için asit, L'de OH⁻ bulunduğu için bazdır. M'de H⁺ ve OH⁻ yoktur ama iyon vardır; N'de iyon yoktur. Kırmızı lahana suyu asitte ve bazda farklı renk alır, böylece K ve L ayrılır. Renk değiştirmeyen M ve N ise devreyle ayrılır: iyon içeren M akımı iletir, N iletmez.",
 islev="Öğrenci şişelerdeki tanecik türlerini yalnız görselden alır."))
# 12
CIZ["P09"]=cizgi([0,2,4,6,8],[[20,18.5,17.2,16.1,15.3],[20,20,20,20,20]],["Sirkedeki mermer","Sudaki mermer"],"Zaman (gün)","Mermer parçasının kütlesi (g)")
_f09,_g09=CIZ["P09"]
def _p09(ax):
    _f09(ax); ax.set_ylim(14,21); ax.legend(fontsize=9,loc="lower left")
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
CIZ["P09"]=(_p09,_g09)
q("veri_yorumlama","grafikli","zor",
"Bir taş ustası, 20 g kütleli iki özdeş mermer parçasından birini sirkeye, diğerini suya koyuyor. Parçaları iki günde bir kurutup tartarak sonuçları grafiğe geçiriyor.\n\n**Grafiğe göre aşağıdakilerden hangisi söylenebilir?**",
["Sirkedeki mermer parçasının kütlesi 8 günde 4,7 g azalmıştır.","Sirkedeki mermerin kütlesi her iki günde eşit miktarda azalmıştır.","Sudaki mermer parçası en çok ilk iki günde aşınmıştır.","Sirke, mermeri ilk iki günde hiç aşındırmamıştır."],
[None,"Azalmalar sırasıyla 1,5 g, 1,3 g, 1,1 g ve 0,8 g'dır; eşit değildir.",
 "Sudaki mermerin kütlesi 8 gün boyunca 20 g'da kalmıştır; hiç aşınmamıştır.",
 "İlk iki günde kütle 20 g'dan 18,5 g'a inmiştir; en büyük azalma bu aralıktadır."],
"Sirkedeki parçanın kütlesi 20 g'dan 15,3 g'a inmiştir: 20 − 15,3 = 4,7 g. Sudaki parçanın kütlesi hiç değişmemiştir; aşınmanın nedeni sirkedeki asittir. Asitler mermerle tepkimeye girerek onu aşındırır. B seçeneği azalma miktarlarını tek tek hesaplamayan öğrenciyi yanıltır.","P09")
# 13
GEM["P10"]=("""A home kitchen, view from slightly above a polished white marble countertop. On the marble there are several dull, rough, matte patches with irregular round shapes exactly where lemon juice drips had been left, next to half-cut lemons and a knife lying directly on the marble. On the right side of the countertop there is a clean wooden cutting board that has not been used yet. No people, no text, no numbers.""",["Mermer tezgâh"])
q("karar","görselli","orta",
"Yeni taşındıkları evde Nehir'in annesi, limonları doğrudan mermer tezgâhın üzerinde kesiyor. Birkaç hafta sonra tezgâhta fotoğraftaki lekeler oluşuyor.\n\n**Fotoğraftaki durumu önlemek için Nehir'in annesine yapılabilecek en uygun öneri hangisidir?**",
["Limonları tahta kesme tahtasında kesmesi ve tezgâha damlayan limon suyunu hemen silmesi","Limonları kestikten sonra tezgâhı sirkeyle silmesi","Tezgâhtaki lekeleri limon suyuyla ovarak parlatması","Limonları tezgâhta kesmeye devam edip yalnızca bıçağını değiştirmesi"],
[None,"Sirke de asittir; mermerin aşınmasını artırır.",
 "Lekelere neden olan limon suyudur; onunla ovmak aşınmayı artırır.",
 "Lekelerin nedeni bıçak değil, mermere değen limon suyundaki asittir."],
"Fotoğrafta mat lekeler yalnız limon suyunun damladığı yerlerde oluşmuştur. Limon suyu asit özelliği gösterir ve asitler mermeri aşındırır. Limonu kesme tahtasında kesmek ve damlayanı hemen silmek, asidin mermerle temasını önler. Sirke ile silmek de limon suyu gibi asidin mermere değmesi demektir.","P10")
# 14
CIZ["P11"]=kartlar([("K","Damlayı kırmızı ve mavi turnusol kâğıdına ayrı ayrı damlat."),("L","Koruyucu gözlüğünü ve eldivenini tak."),
   ("M","Renk değişimlerini tabloya kaydet."),("N","Sıvıdan temiz bir damlalıkla birkaç damla al.")])
q("surec_siralama","görselli","kolay",
"Okul laboratuvarında bir sıvının asit mi baz mı olduğunu belirleyecek olan Yaren, deney basamaklarını kartlara yazıyor ancak kartlar karışıyor.\n\n**Yaren'in kartları hangi sırayla dizildiğinde deney güvenli ve doğru biçimde yapılmış olur?**",
["L – N – K – M","N – L – K – M","L – K – N – M","N – K – L – M"],
[None,"Koruyucu gözlük ve eldiven, sıvıya dokunmadan önce takılmalıdır.",
 "Sıvı damlalıkla alınmadan turnusol kâğıdına damlatılamaz.",
 "Koruyucu donanım en sonda değil en başta takılmalıdır; damla da alınmadan damlatılamaz."],
"Önce koruyucu gözlük ve eldiven takılır (L). Ardından sıvıdan temiz bir damlalıkla damla alınır (N) ve bu damla kırmızı ve mavi turnusol kâğıdına damlatılır (K). Son olarak gözlenen renk değişimleri kaydedilir (M).","P11",sira=True,dogru="L – N – K – M")
# 15
q("onculu","öncüllü","kolay",
"Bir fen öğretmeni, asit ve bazları karşılaştıran bir etkinlik yaparken tahtaya üç özellik yazıyor.\n\nI. Sulu çözeltileri elektrik akımını iletir.\nII. Turnusol kâğıdının rengini değiştirir.\nIII. Ele kayganlık hissi verir.\n\n**Bu özelliklerden hangileri hem asitlerde hem bazlarda görülür?**",
["Yalnız I","Yalnız III","I ve II","II ve III"],
["Asitler mavi turnusolü, bazlar kırmızı turnusolü değiştirir; II de iki grupta görülür.",
 "Kayganlık hissi yalnız bazlara özgüdür; I ve II'yi gözden kaçırmıştır.",None,
 "Kayganlık hissi asitlerde görülmez; ayrıca iletkenlik iki grubun da ortak özelliğidir."],
"Asit ve bazların sulu çözeltileri iyon içerdiğinden ikisi de elektrik akımını iletir. İkisi de turnusol kâğıdının rengini değiştirir: asitler maviyi kırmızıya, bazlar kırmızıyı maviye çevirir. Ele kayganlık hissi ise yalnız bazların özelliğidir.",sira=True,dogru="I ve II")
# 16
GEM["P12"]=("""One panel: materials laid out on a school laboratory table, seen from slightly above: a battery in a holder, a small bulb in a holder, three wires with crocodile clips, two metal rods, three identical empty glass beakers, a bottle of distilled water, a bottle of clear vinegar, a measuring cylinder, and safety goggles. No people, no text, no numbers.""",["Malzemeler"])
q("deney_tasarimi","görselli","orta",
"Doğa bilimleri kulübündeki Tuna, \"Asitlerin sulu çözeltileri elektrik akımını iletir.\" düşüncesini fotoğraftaki malzemelerle göstermek istiyor.\n\n**Tuna'nın yapacağı en uygun deney aşağıdakilerden hangisidir?**",
["Aynı devreyi eşit miktarda saf su ve sirkeli suda sırayla denemek","Devreyi yalnız sirkeli suyla kurup ampulün yanıp yanmadığına bakmak","Saf suyu bir devreyle, sirkeli suyu pil sayısı farklı başka bir devreyle denemek","Sirkeli suyu ve saf suyu karıştırıp tek bir beherde denemek"],
[None,"Karşılaştırma yapılmazsa ampulün yanmasının sudan mı sirkeden mi kaynaklandığı anlaşılamaz.",
 "İki denemede devre farklı olursa ampuldeki fark pil sayısından da kaynaklanabilir.",
 "Tek beherde deneme yapılırsa karşılaştırılacak bir durum kalmaz."],
"Sirkenin etkisini görmek için yalnız sıvının türü değiştirilmeli, devre, sıvı miktarı ve çubuklar aynı tutulmalıdır. Saf suyla yapılan deneme kontrol görevi görür; saf suda ampul yanmayıp sirkeli suda yanarsa iletkenliğin asitten kaynaklandığı anlaşılır. B seçeneğinde kontrol deneyi yoktur.","P12")
# 17
CIZ["P13"]=iyon([("K",[("H⁺",3),("Cl⁻",3)]),("L",[("Na⁺",3),("OH⁻",3)]),("M",[("Na⁺",3),("Cl⁻",3)]),("N",[("Ş",4)])],gen=(6,1.95),
   lejant="Su molekülleri gösterilmemiştir.  Ş: şeker molekülü",seed=9)
q("model_benzetme","görselli","zor",
"Bir kimya öğretmeni, dört farklı çözeltideki tanecikleri modelle gösteriyor ve öğrencilerinden her çözeltinin turnusole etkisini ve elektrik iletkenliğini tahmin etmelerini istiyor.\n\n**Modellere göre hangi çözelti elektrik akımını iletir ama turnusol kâğıtlarının rengini değiştirmez?**",
["M","K","L","N"],
[None,"K'de H⁺ iyonları vardır; K asittir ve mavi turnusolü kırmızıya çevirir.",
 "L'de OH⁻ iyonları vardır; L bazdır ve kırmızı turnusolü maviye çevirir.",
 "N'de iyon yoktur; şekerli su elektrik akımını iletmez."],
"Bir çözeltinin akımı iletmesi için içinde iyonlar bulunmalıdır; K, L ve M iyon içerir, N içermez. Turnusolün rengini asitlerdeki H⁺ ve bazlardaki OH⁻ iyonları değiştirir. M'de iyonlar vardır ama H⁺ ya da OH⁻ yoktur; bu çözelti akımı iletir ama turnusolün rengini değiştirmez.","P13")
# 18
CIZ["P14"]=turnusol([("1","k","k","sirke"),("2","m","m","çamaşır sodası\nçözeltisi"),("3","k","m","musluk suyu"),("4","k","k","limon suyu")])
q("hata_bulma","görselli","zor",
"Gizem, dört sıvıyı kırmızı ve mavi turnusol kâğıtlarıyla deniyor. Şeritlerin üst kısmı ilk rengi, alt ucu sıvıya batırıldıktan sonraki rengi göstermektedir. Gizem deneyden sonra şu notları alıyor:\n\n• Sirke ve limon suyu asit özelliği gösterir.\n• Çamaşır sodası çözeltisi kırmızı turnusolü maviye çevirmiştir.\n• Musluk suyu turnusol kâğıtlarının rengini değiştirmemiştir.\n• Çamaşır sodası çözeltisi suda H⁺ iyonu oluşturur.\n\n**Gizem'in notlarından hangisi turnusol sonuçlarıyla çelişir?**",
["Çamaşır sodası çözeltisi suda H⁺ iyonu oluşturur.","Sirke ve limon suyu asit özelliği gösterir.","Çamaşır sodası çözeltisi kırmızı turnusolü maviye çevirmiştir.","Musluk suyu turnusol kâğıtlarının rengini değiştirmemiştir."],
[None,"1 ve 4'te mavi turnusolün ucu kırmızıya dönmüştür; bu not sonuçlarla uyumludur.",
 "2'de kırmızı turnusolün ucu maviye dönmüştür; bu not doğrudur.",
 "3'te iki şerit de ilk rengini korumuştur; bu not doğrudur."],
"Çamaşır sodası çözeltisi (2) kırmızı turnusolü maviye çevirdiği için baz özelliği gösterir. Bazlar suda H⁺ değil OH⁻ iyonu oluşturur; Gizem'in son notu sonuçlarla çelişir. Diğer üç not, beherlerdeki şerit renkleriyle uyumludur.","P14")
# 19
CIZ["P15"]=tablo(["Gözlem","X","Y"],
   [["Mavi turnusol","kırmızı oldu","değişmedi"],["Kırmızı turnusol","değişmedi","mavi oldu"],["Mermer parçası eklenince","gaz çıktı","değişiklik olmadı"],["Elektrik devresindeki ampul","yandı","yandı"]],gen=(5.4,2.0))
q("karsilastirma","tablolu","orta",
"Bir araştırma laboratuvarında teknisyen Burak, X ve Y çözeltileriyle dört deney yapıp gözlemlerini tabloya yazıyor.\n\n**Tablodaki gözlemlere göre X ve Y çözeltilerinin ortak özelliği aşağıdakilerden hangisidir?**",
["Sulu çözeltileri elektrik akımını iletir.","Mermerle tepkimeye girerek gaz oluşturur.","Suda çözündüğünde H⁺ iyonu oluşturur.","Kırmızı turnusol kâğıdını maviye çevirir."],
[None,"Mermerle gaz çıkışı yalnız X'te gözlenmiştir.",
 "X mavi turnusolü kırmızıya çevirdiği için asittir ve H⁺ oluşturur; Y ise bazdır.",
 "Kırmızı turnusolü yalnız Y maviye çevirmiştir."],
"Tabloda X mavi turnusolü kırmızıya çevirmiş ve mermerle gaz oluşturmuştur; X bir asittir. Y kırmızı turnusolü maviye çevirmiştir; Y bir bazdır. İki çözeltide de ampul yanmıştır; asit ve bazların sulu çözeltileri iyon içerdiği için elektrik akımını iletir.","P15")
# 20
GEM["P16"]=("""School chemistry laboratory, a lab technician seen from the side from the waist up, wearing a white lab coat, safety goggles and long chemical-resistant gloves, carefully pouring a clear liquid from a glass bottle into a glass beaker on the bench, the bottle held low and close to the beaker. On the glass bottle there is only a red-bordered diamond hazard pictogram showing liquid dripping from two test tubes onto a hand and onto a metal bar, both being eaten away. No other text or numbers anywhere.""",["Laboratuvar"])
q("neden_sonuc","görselli","orta",
"Bir fabrikanın kalite kontrol laboratuvarında çalışan teknisyen, derişik bir asit çözeltisini behere aktarırken fotoğraftaki önlemleri alıyor.\n\n**Teknisyenin gözlük ve eldiven kullanmasının nedeni aşağıdakilerden hangisidir?**",
["Derişik asitlerin aşındırıcı olması ve göze ya da cilde sıçradığında yanığa yol açabilmesi","Asidin keskin kokusunun gözlük ve eldivenle azaltılması","Asidin elektrik akımını ileterek elektrik çarpmasına neden olması","Asit çözeltisinin dökülürken hızla donması ve eli üşütmesi"],
[None,"Gözlük ve eldiven koku almayı engellemez; amaç sıçrayan sıvıdan korunmaktır.",
 "Asit çözeltisi akımı iletir ama burada bir elektrik kaynağı yoktur; önlemin nedeni aşındırıcılıktır.",
 "Asit çözeltileri dökülürken donmaz; bu uydurma bir gerekçedir."],
"Şişedeki uyarı işaretinde sıvının ele ve metale damlayıp onları aşındırdığı gösterilmektedir. Derişik asitler aşındırıcıdır; göze ya da cilde sıçradığında ciddi yanıklara yol açabilir. Gözlük ve eldiven bu temas riskine karşı kullanılır.","P16")
# 21
CIZ["P17"]=tablo(["Çözelti","Turnusol kâğıdına etkisi","Ampul"],
   [["Sirke","maviyi kırmızıya çevirdi","yandı"],["Şekerli su","etki yok","yanmadı"],["Sabunlu su","kırmızıyı maviye çevirdi","yandı"],["Saf su","etki yok","yanmadı"],["Limon suyu","maviyi kırmızıya çevirdi","yandı"]],gen=(5.4,2.3))
q("veri_yorumlama","tablolu","kolay",
"Bir ortaokulun bilim haftasında öğrenciler, beş sıvıyı önce turnusol kâğıtlarıyla, sonra pil ve ampulden oluşan bir devreyle deniyor.\n\n**Tablodaki sonuçlara göre aşağıdakilerden hangisi söylenebilir?**",
["Turnusolün rengini değiştiren sıvıların hepsi elektrik akımını iletmiştir.","Elektrik akımını ileten sıvıların hepsi asittir.","Asit özelliği gösteren sıvılar akımı iletmemiştir.","Saf su, sabunlu sudan daha iyi akım iletir."],
[None,"Sabunlu su kırmızı turnusolü maviye çevirmiştir; baz olduğu hâlde akımı iletmiştir.",
 "Sirke ve limon suyunda ampul yanmıştır; asitler akımı iletmiştir.",
 "Saf suda ampul hiç yanmamıştır."],
"Tabloda turnusolün rengini değiştiren üç sıvı (sirke, sabunlu su, limon suyu) vardır ve üçünde de ampul yanmıştır. Turnusolü etkilemeyen şekerli su ve saf suda ampul yanmamıştır. Bu sonuçlar, asit ve bazların sulu çözeltilerinin elektrik akımını ilettiğini gösterir.","P17")
# 22
CIZ["P18"]=venn(["Tadı ekşidir","Mavi turnusolü kırmızıya çevirir","Sulu çözeltisi elektriği iletir"],["Aşındırıcı ya da tahriş edici olabilir"],
   ["Tadı acıdır","Ele kayganlık hissi verir","Kırmızı turnusolü maviye çevirir"],"Asitler","Bazlar")
q("karsilastirma","görselli","orta",
"Ödevini hazırlayan Can, asit ve bazların özelliklerini iki halkalı bir şemada düzenliyor. Ortak özellikleri halkaların kesiştiği bölgeye, yalnız bir gruba ait olanları o grubun halkasına yazıyor.\n\n**Can'ın şemasında yalnız bir halkaya yazılmış olan ama ortak bölgeye taşınması gereken özellik hangisidir?**",
["Sulu çözeltisi elektriği iletir","Tadı ekşidir","Ele kayganlık hissi verir","Kırmızı turnusolü maviye çevirir"],
[None,"Ekşi tat yalnız asitlere özgüdür; doğru halkadadır.",
 "Kayganlık hissi yalnız bazlara özgüdür; doğru halkadadır.",
 "Kırmızı turnusolü maviye çevirmek yalnız bazlara özgüdür."],
"Asitlerin de bazların da sulu çözeltileri iyon içerir ve elektrik akımını iletir. Can bu özelliği yalnız asitler halkasına yazmıştır; özellik iki gruba da ait olduğu için kesişim bölgesine taşınmalıdır. Şemadaki diğer özellikler doğru yerdedir.","P18")
# 23
CIZ["P19"]=tablo(["İfade","Ayşe'nin cevabı"],
   [["1. Asitler mavi turnusol kâğıdını kırmızıya çevirir.","D"],["2. Bazların sulu çözeltileri elektrik akımını iletmez.","D"],
    ["3. Bazlar suda çözündüğünde OH⁻ iyonu oluşturur.","D"],["4. Bir maddenin asit mi baz mı olduğu tadına bakılarak belirlenir.","Y"],
    ["5. Asitler bazı metallerle tepkimeye girerek gaz oluşturur.","Y"]],gen=(5.6,2.6))
q("dy","tablolu","orta",
"Bir çalışma kâğıdında beş ifade verilmiş ve öğrencilerden her birini doğru (D) ya da yanlış (Y) olarak işaretlemeleri istenmiştir. Ayşe'nin cevapları tabloda gösterilmiştir.\n\n**Tablodaki işaretlemelere göre Ayşe kaç ifadeyi doğru değerlendirmiştir?**",
["2","3","4","5"],
["Ayşe 1, 3 ve 4. ifadeleri doğru değerlendirmiştir; doğru sayısı 2'den fazladır.",None,
 "2. ifade yanlıştır ama Ayşe D demiştir; 5. ifade doğrudur ama Ayşe Y demiştir. Bu iki hata doğru sayısını 3'e indirir.",
 "Ayşe'nin iki işaretlemesi hatalıdır."],
"1. ve 3. ifadeler doğrudur, Ayşe D demiştir. 4. ifade yanlıştır, Ayşe Y demiştir. 2. ifade yanlıştır (bazların sulu çözeltileri akımı iletir) ama Ayşe D demiştir; 5. ifade doğrudur (asitler bazı metallerle hidrojen gazı oluşturur) ama Ayşe Y demiştir. Ayşe'nin doğru sayısı 3'tür.","P19",sira=True,dogru="3")
# 24
CIZ["P70"]=tablo(["Kap","Asitte 1 günde azalan kütle","1 m yükseklikten düşünce","Işık geçirme","Boş kabın kütlesi"],[["K","0 g","Kırıldı","Saydam","3 kg"],["L","0 g","Sağlam","Saydam","2 kg"],["M","35 g","Sağlam","Saydam değil","2 kg"],["N","0 g","Sağlam","Saydam","5 kg"]],gen=(6,2.5))
q("karar","tablolu","zor",
"Bir akü fabrikasında 11 kg'lık asit çözeltisi depoya elle taşınacaktır. Kabın asitten etkilenmemesi, düşünce kırılmaması ve içindeki sıvı düzeyinin dışarıdan görülmesi isteniyor. Dolu kabın kütlesi 15 kg'ı geçmemelidir. Dört kabın deneme sonuçları tabloya yazılmıştır.\n\n**Fabrika hangi kabı seçmelidir?**",
["L kabı","K kabı","M kabı","N kabı"],
[None,"Asitten etkilenmeme, saydamlık ve kütle koşullarını denetlemiş, düşme sonucunu atlamıştır.",
 "Kırılmamasına ve hafifliğine bakmıştır; asit bu kabı aşındırmış, kütlesini 35 g azaltmıştır.",
 "Boş kabın kütlesine bakıp 11 kg'lık çözeltiyi eklememiştir; dolu hâli 16 kg olur."],
"Dört koşul birlikte sağlanmalıdır. K düşünce kırılmıştır; M'nin asitte kütlesi azaldığı için asit onu aşındırır, üstelik M saydam değildir. N'nin dolu kütlesi 5 + 11 = 16 kg'dır ve sınırı aşar. L asitten etkilenmez, kırılmaz, saydamdır ve dolu kütlesi 2 + 11 = 13 kg'dır.","P70",kurgu="KG8",islev="Öğrenci kapların aşınma, dayanıklılık ve kütle bilgisini yalnız görselden alır.")
# 25
GEM["P20"]=("""Three identical glass test tubes standing in a test-tube rack, school laboratory, straight side view, same scale. Each tube contains the same number of small grey zinc granules at the bottom and is half filled with a clear colorless liquid. Tube 1: many gas bubbles are forming on the zinc granules and rising quickly. Tube 2: no bubbles at all. Tube 3: no bubbles at all. No people, no text, no numbers.""",["1","2","3"])
q("deney_yorumlama","görselli","zor",
"Bir öğrenci, aynı miktarda çinko parçası koyduğu üç deney tüpünün birine seyreltik asit çözeltisi, birine saf su, birine de şekerli su ekliyor. Hangi tüpe hangi sıvıyı eklediğini not almayı unutuyor.\n\n**Fotoğraftaki tüplerde yapılan gözleme göre aşağıdakilerden hangisi kesin olarak söylenebilir?**",
["Asit çözeltisi 1. tüpe eklenmiştir.","Saf su 2. tüpe eklenmiştir.","Şekerli su 1. tüpe eklenmiştir.","Üç tüpte de çinko aşınmıştır."],
[None,"2 ve 3. tüplerde de kabarcık yoktur; saf suyun hangisine eklendiği gözlemle ayırt edilemez.",
 "Şekerli su çinkoyla tepkimeye girmez; gaz çıkışı asidin özelliğidir.",
 "2 ve 3. tüplerde hiç gaz çıkışı yoktur; bu tüplerde tepkime olmamıştır."],
"Asitler çinko gibi bazı metallerle tepkimeye girerek gaz (hidrojen) oluşturur ve metali aşındırır. Yalnız 1. tüpte gaz kabarcıkları çıktığına göre asit bu tüpe eklenmiştir. Saf su ve şekerli su çinkoyla tepkimeye girmediğinden 2 ve 3. tüplerde aynı görüntü oluşur; bu ikisi gözlemle ayırt edilemez.","P20")
# 26
CIZ["P21"]=iletken([("1",0,"saf su"),("2",0,"şekerli su"),("3",1,"tuzlu su"),("4",1,"sirke")],gen=(6,2.15))
q("hipotez_sinama","görselli","zor",
"Ozan, \"Yalnızca asit ve bazların sulu çözeltileri elektrik akımını iletir.\" hipotezini sınamak için aynı devreyi dört sıvıda deniyor. Sınıf arkadaşı, tuzlu suyun asit ya da baz özelliği göstermediğini turnusolle daha önce belirlemiştir.\n\n**Ozan'ın sonuçlarından hangisi bu hipotezi çürütür?**",
["Tuzlu suyun bulunduğu 3. düzenekte ampulün yanması","Saf suyun bulunduğu 1. düzenekte ampulün yanmaması","Sirkenin bulunduğu 4. düzenekte ampulün yanması","Şekerli suyun bulunduğu 2. düzenekte ampulün yanmaması"],
[None,"Saf su asit ya da baz değildir ve akımı iletmemiştir; bu sonuç hipotezle uyumludur.",
 "Sirke asittir ve akımı iletmiştir; bu sonuç hipotezi destekler.",
 "Şekerli su asit ya da baz değildir ve akımı iletmemiştir; hipotezle uyumludur."],
"Hipoteze göre asit ya da baz olmayan hiçbir sulu çözelti akımı iletmemelidir. Tuzlu su turnusolün rengini değiştirmediği hâlde 3. düzenekte ampul yanmıştır. Tuzlu suda da iyonlar bulunur; demek ki akım iletme asit ve bazlara özgü değildir. Bu sonuç hipotezdeki \"yalnızca\" sözcüğünü çürütür.","P21")
# 27
GEM["P22"]=("""Close-up, straight side view, school laboratory. A small glass beaker half filled with a clear colorless liquid. A single strip of blue litmus paper is held vertically by plastic tweezers clamped on a small stand (no hands), with its lower half dipped into the liquid. The lower, dipped half of the strip has turned clearly red, while the upper half above the liquid is still blue. Beside the beaker on the white bench lies a dry, unused strip of red litmus paper. No people, no text, no numbers.""",["X sıvısı"])
q("varsayim","görselli","kolay",
"Bir öğrenci, X sıvısına mavi turnusol kâğıdı batırıyor ve fotoğraftaki görüntüyü elde ediyor. Masada kullanılmamış bir kırmızı turnusol kâğıdı da durmaktadır.\n\n**Öğrenci masadaki kırmızı turnusol kâğıdını da X sıvısına batırsaydı ne gözlerdi?**",
["Kâğıdın rengi değişmez, kırmızı kalırdı.","Kâğıt maviye dönerdi.","Kâğıt önce maviye sonra yeniden kırmızıya dönerdi.","Kâğıdın rengi beyaza dönerdi."],
[None,"Kırmızı turnusolü maviye çeviren maddeler bazlardır; X mavi turnusolü kırmızıya çevirdiğine göre asittir.",
 "Turnusol kâğıdında böyle bir ara renk değişimi gözlenmez.",
 "Turnusol kâğıdı asit ya da bazda beyaza dönmez."],
"Fotoğrafta mavi turnusolün sıvıya batan kısmı kırmızıya dönmüştür; X bir asittir. Asitler kırmızı turnusol kâğıdının rengini değiştirmez. Bu yüzden kırmızı turnusol X'e batırıldığında kırmızı kalır.","P22")
# 28
CIZ["P23"]=iyon([("K",[("H⁺",4),("Cl⁻",4)]),("L",[]),("M",[("HCl",4)])],lejant="Su molekülleri gösterilmemiştir.",seed=12)
q("surec_siralama","görselli","orta",
"Bir animasyon tasarımcısı, hidrojen klorür gazının suda çözünmesini üç kareyle anlatan bir çizim hazırlıyor. Ancak kareleri K, L ve M diye karışık sırayla adlandırıyor.\n\n**Çözünme sürecini doğru anlatmak için kareler hangi sırayla dizilmelidir?**",
["L – M – K","M – L – K","K – M – L","L – K – M"],
[None,"Önce içinde hiç tanecik olmayan su (L) gösterilmelidir; gaz molekülleri suya sonradan eklenir.",
 "Süreç, iyonların oluştuğu kareyle başlamaz; iyonlar çözünmenin sonucudur.",
 "İyonlar (K), molekül hâlindeki hidrojen klorürün suya eklenmesinden (M) sonra oluşur."],
"Süreç yalnız suyun bulunduğu L karesiyle başlar. Ardından hidrojen klorür molekülleri suya eklenir (M). Bu moleküller suda H⁺ ve Cl⁻ iyonlarına ayrışır (K); asitlerin suda H⁺ iyonu oluşturması bu aşamada görülür.","P23",sira=True,dogru="L – M – K")
# 29
GEM["P24"]=("""A kitchen counter, view from the front at counter height. Three items in a row with clear space between them: on the left a lemon cut in half on a small plate; in the middle a bar of white soap on a soap dish with some foam; on the right a clear glass bottle of golden olive oil with a small puddle of oil on a saucer in front of it. No people, no text, no numbers.""",["1","2","3"])
q("gorus_degerlendirme","görselli","zor",
"Mutfakta sohbet eden üç kardeş, fotoğraftaki malzemelerle ilgili görüşlerini söylüyor.\n\nDeniz: \"1. malzemenin ekşi tadı, onun asit özelliği gösterdiğine işaret eder.\"\nEfe: \"2 ve 3. malzemeler ele kaygan geldiğine göre ikisi de bazdır.\"\nSu: \"Bir maddenin asit mi baz mı olduğunu kesin anlamak için turnusol kâğıdı kullanmalıyız.\"\n\n**Kardeşlerden hangilerinin görüşü bilimsel olarak doğrudur?**",
["Deniz ve Su","Yalnız Efe","Deniz ve Efe","Efe ve Su"],
[None,"Kaygan his tek başına baz olduğunu göstermez; zeytinyağı kaygandır ama baz değildir.",
 "Efe'nin görüşü yanlıştır; yağın kayganlığı baz özelliğinden kaynaklanmaz.",
 "Su'nun görüşü doğrudur ama Efe'ninki yanlıştır."],
"Limonun ekşi tadı asitlerin bilinen bir özelliğidir; Deniz'in görüşü doğrudur. Kayganlık bazların bir özelliği olsa da kaygan olan her madde baz değildir; zeytinyağı (3) baz değildir, Efe yanılır. Kesin sonuç için turnusol gibi bir ayırt edici kullanmak gerekir; Su'nun görüşü doğrudur.","P24")
# 30
CIZ["P25"]=turnusol([("K","k","k"),("L","k","m"),("M","m","m")])
q("onculu","öncüllü","orta",
"Bir araştırmacı, etiketsiz üç şişedeki sıvıları K, L ve M beherlerinde turnusol kâğıtlarıyla deniyor. Şeritlerin üst kısmı ilk rengi, alt ucu sonraki rengi göstermektedir.\n\nI. K'deki sıvı suda H⁺ iyonu oluşturan bir madde içerir.\nII. M'deki sıvı ele kayganlık hissi verir.\nIII. L'deki sıvı elektrik akımını iletmez.\n\n**Turnusol sonuçlarına göre bu yargılardan hangileri kesinlikle doğrudur?**",
["Yalnız I","I ve II","I ve III","I, II ve III"],
["M kırmızı turnusolü maviye çevirmiştir; bazdır ve bazlar ele kayganlık hissi verir. II de doğrudur.",None,
 "L'nin turnusole etkisi yoktur ama bu, akımı iletmediğini kesin göstermez; tuzlu su gibi bir sıvı olabilir.",
 "III kesin değildir; turnusolü etkilemeyen bazı sıvılar da akımı iletir."],
"K mavi turnusolü kırmızıya çevirmiştir; asittir ve suda H⁺ iyonu oluşturur. M kırmızı turnusolü maviye çevirmiştir; bazdır ve bazlar ele kayganlık hissi verir. L'nin asit ya da baz olmadığı anlaşılır ama iletkenliği hakkında kesin bilgi yoktur; tuzlu su gibi turnusolü etkilemeyen bazı sıvılar da akımı iletir.","P25",sira=True,dogru="I ve II")
# 31
q("neden_sonuc","uzun şıklı","zor",
"Bir öğrenci, sirkenin ve sabunlu suyun turnusole etkilerinin birbirine zıt olduğunu, ancak iki sıvının da elektrik devresindeki ampulü yaktığını görüyor ve bunun nedenini merak ediyor.\n\n**İki sıvının da elektrik akımını iletmesinin nedeni aşağıdakilerden hangisidir?**",
["Sirkedeki asit suda H⁺, sabunlu sudaki baz suda OH⁻ iyonu oluşturur; iki çözeltide de akımı taşıyabilecek iyonlar bulunur.",
 "İki sıvının da büyük bölümü su olduğundan, suyun kendisi akımı iletir; çözünen maddelerin bir etkisi yoktur.",
 "Sirkenin ekşi, sabunlu suyun acı tadı vardır; tadı olan sıvılar akımı iletir.",
 "İki sıvıda da metal tanecikleri bulunur; akımı bu metal tanecikleri iletir."],
[None,"Saf su akımı neredeyse hiç iletmez; iletkenliği çözünen maddenin oluşturduğu iyonlar sağlar.",
 "Tat ile elektrik iletkenliği arasında bir ilişki yoktur; şekerli suyun da tadı vardır ama akımı iletmez.",
 "Bu sıvılarda metal tanecikleri yoktur; akımı iyonlar taşır."],
"Asitler suda çözündüğünde H⁺, bazlar ise OH⁻ iyonu oluşturur. Bu yüklü tanecikler çözeltide hareket ederek elektrik akımını taşır. Saf su ya da şekerli su gibi iyon içermeyen sıvılar akımı iletmez; B seçeneği bu yüzden yanlıştır.")
# 32
CIZ["P26"]=cubuk(["Sirke","Limon suyu","Saf su","Sabunlu su"],[14,22,0,0],"10 dakikada toplanan gaz (mL)",renk="#7e57c2",ylim=(0,25))
q("veri_yorumlama","grafikli","orta",
"Bir araştırma ekibi, eşit kütlede dört çinko parçasını dört farklı sıvıya koyuyor ve 10 dakikada toplanan gazın hacmini ölçüyor. Sirke ve limon suyunun asit, sabunlu suyun baz özelliği gösterdiği turnusolle önceden belirlenmiştir.\n\n**Grafiğe göre aşağıdaki çıkarımlardan hangisi yapılabilir?**",
["Yalnız asit özelliği gösteren sıvılar gaz oluşturmuştur.","Bazlar da çinkoyla asitler kadar gaz oluşturur.","Limon suyu, sirkeden daha az gaz oluşturmuştur.","Saf su, çinkoyu en çok aşındıran sıvıdır."],
[None,"Sabunlu suda hiç gaz toplanmamıştır.",
 "Limon suyunda 22 mL, sirkede 14 mL gaz toplanmıştır; limon suyu daha fazla gaz oluşturmuştur.",
 "Saf suda hiç gaz oluşmamıştır; çinko saf suda aşınmamıştır."],
"Grafikte gaz yalnız sirkede (14 mL) ve limon suyunda (22 mL) toplanmıştır. Bu iki sıvı asit özelliği gösterir; asitler çinko gibi bazı metallerle tepkimeye girerek hidrojen gazı oluşturur. Saf su ve baz özelliği gösteren sabunlu suda gaz oluşmamıştır.","P26")
# 33
GEM["P27"]=("""Four hazard pictograms side by side in one row, each a white square turned 45 degrees (diamond) with a thick red border, same size, flat graphic style on a light grey background. Pictogram 1: liquid dripping from two test tubes, one drop eating into a hand and one drop eating into a metal bar. Pictogram 2: a black flame. Pictogram 3: a black skull and crossbones. Pictogram 4: a dead tree and a dead fish. No letters, no words, no numbers anywhere.""",["K","L","M","N"])
q("karar","görselli","kolay",
"Bir okulun laboratuvar sorumlusu, derişik asit ve baz şişelerinin bulunduğu dolabın kapağına, bu maddelerin cilde ve metallere zarar verebileceğini anlatan bir uyarı işareti asacaktır.\n\n**Sorumlunun dolaba asması gereken en uygun işaret hangisidir?**",
["K","L","M","N"],
[None,"L alev işaretidir; kolay tutuşan maddeler için kullanılır.","M kuru kafa işaretidir; zehirli maddeler için kullanılır.","N çevreye zararlı maddeler için kullanılır."],
"Derişik asit ve bazların ortak özelliklerinden biri aşındırıcı ya da tahriş edici olmalarıdır; cilde ve bazı metallere zarar verebilirler. K işaretinde damlayan sıvının eli ve metali aşındırdığı gösterilmektedir; bu, aşındırıcı madde işaretidir. Diğer işaretler yanıcılık, zehirlilik ve çevreye zarar için kullanılır.","P27",sira=True,dogru="K")
# 34
q("model_benzetme","bağlam","kolay",
"Drama dersinde öğrenciler, bir asidin suda çözünmesini canlandırıyor. H⁺ ve Cl⁻ kartı taşıyan öğrenciler el ele tutuşarak suyu temsil eden çembere giriyor, çemberde ellerini bırakıp ayrı ayrı dolaşıyor.\n\n**Aynı oyunla bir bazın suda çözünmesi nasıl canlandırılır?**",
["Na⁺ ve OH⁻ kartlı çiftler çemberde ellerini bırakıp ayrılır.",
 "Na⁺ ve OH⁻ kartlı çiftler çemberde el ele dolaşmayı sürdürür.",
 "H⁺ ve Na⁺ kartlı çiftler çemberde ellerini bırakıp ayrılır.",
 "H⁺ ve Cl⁻ kartlı öğrenciler çemberin dışında ayrılıp öyle girer."],
[None,"Bazların suda iyonlarına ayrılmadığını sanmıştır; OH⁻ iyonu çözünme sırasında serbest kalır.",
 "Bazların da H⁺ iyonu oluşturduğunu düşünmüştür; bazların suda oluşturduğu iyon OH⁻'dir.",
 "Yalnız ayrılma yerini değiştirmiştir; kartlar yine bir asidi anlatmaktadır."],
"Oyunda el ele tutuşma, çözünmeden önceki bağlı hâli; ellerin bırakılması ise suda iyonların oluşmasını temsil eder. Asitler suda H⁺, bazlar OH⁻ iyonu oluşturur. Bu yüzden bazı canlandırmak için kartlardan biri OH⁻ olmalı ve çift, suyu temsil eden çemberde ayrılmalıdır.",kurgu="KG14")
# 35
CIZ["P71"]=tablo(["Deneme","Asit hacmi","10 g mermerin biçimi","Bekleme süresi"],[["1","20 mL","Tek parça","5 dakika"],["2","40 mL","Tek parça","5 dakika"],["3","40 mL","Toz","5 dakika"],["4","40 mL","Tek parça","10 dakika"],["5","20 mL","Toz","10 dakika"]],gen=(5.8,2.4))
q("deney_tasarimi","tablolu","zor",
"Esra, asidin mermeri aşındırmasını etkileyen iki etkeni araştırıyor. Önce mermerin tek parça ya da toz olmasının, sonra bekleme süresinin etkisine bakacaktır. Hazırladığı beş denemenin koşullarını tabloya yazmıştır; her araştırma için iki deneme karşılaştıracaktır.\n\n**Esra sırasıyla hangi denemeleri karşılaştırmalıdır?**",
["2 ile 3; 2 ile 4","2 ile 4; 2 ile 3","1 ile 3; 1 ile 4","1 ile 5; 3 ile 5"],
[None,"Doğru deneme çiftlerini bulmuş ama iki araştırmanın sırasını yer değiştirmiştir.",
 "Asit hacmini sabit tutmamıştır; 1. denemede 20 mL, 3 ve 4. denemelerde 40 mL asit vardır.",
 "İlk çiftte biçimle birlikte süreyi, ikinci çiftte süreyle birlikte asit hacmini değiştirmiştir."],
"Bir etkenin etkisi, yalnız o etkenin farklı olduğu iki denemeyle anlaşılır. 2 ve 3. denemelerde asit hacmi ile süre aynıdır, yalnız mermerin biçimi farklıdır. 2 ve 4. denemelerde hacim ile biçim aynıdır, yalnız süre farklıdır. Öteki çiftlerde iki etken birden değişmektedir.","P71",kurgu="KG11",islev="Öğrenci denemelerin hacim, biçim ve süre bilgisini yalnız görselden alır.")
# 36
CIZ["P29"]=tablo(["Çözelti","Mavi turnusol","Kırmızı turnusol","Ampul"],
   [["K","kırmızı oldu","değişmedi","yandı"],["L","değişmedi","mavi oldu","yandı"],["M","değişmedi","değişmedi","yanmadı"],["N","değişmedi","değişmedi","yandı"]],gen=(5.4,2.0))
q("olumsuz_kok","tablolu","zor",
"Bir kimya öğretmeni, dört çözeltiyi turnusol kâğıtları ve pil-ampul devresiyle deneyerek sonuçları tabloya yazıyor ve öğrencilerinden sonuçları yorumlamalarını istiyor.\n\n**Tablodaki sonuçlara göre aşağıdakilerden hangisi <u>söylenemez</u>?**",
["N çözeltisi saf sudur.","K çözeltisi suda H⁺ iyonu oluşturan bir madde içerir.","L çözeltisi ele kayganlık hissi verir.","M çözeltisi asit ya da baz değildir."],
[None,"K mavi turnusolü kırmızıya çevirdiği için asittir; asitler suda H⁺ iyonu oluşturur.",
 "L kırmızı turnusolü maviye çevirdiği için bazdır; bazlar ele kayganlık hissi verir.",
 "M iki turnusolün de rengini değiştirmemiştir; asit ya da baz özelliği göstermez."],
"N turnusolün rengini değiştirmemiştir ama ampulü yakmıştır; demek ki N'de iyonlar vardır. Saf su akımı iletmediğinden N saf su olamaz; tuzlu su gibi bir çözelti olabilir. Diğer üç yargı tablodaki turnusol sonuçlarıyla desteklenir.","P29")
# 37
q("dy","bağlam","kolay",
"Bir müzede mermer heykelleri temizlemek için iki sıvı öneriliyor. Müze görevlisi sıvıları turnusol kâğıtlarıyla deniyor: K sıvısı mavi turnusolü kırmızıya, L sıvısı kırmızı turnusolü maviye çeviriyor. Görevli raporuna dört cümle yazıyor.\n• K sıvısı suda H⁺ iyonu oluşturan bir madde içerir.\n• L sıvısı heykele sürülürse gaz kabarcıkları çıkar.\n• K sıvısı heykelin yüzeyini aşındırabilir.\n• L sıvısı mavi turnusolün rengini değiştirmez.\n\n**Rapordaki cümlelerin doğru (D) ve yanlış (Y) dizilişi hangisidir?**",
["D – D – Y – Y","D – Y – D – D","Y – D – Y – D","D – Y – D – Y"],
["Mermerle tepkimeyi bazın özelliği sanmış, asidin aşındırıcı etkisini de L'ye yüklemiştir.",None,
 "Asit ile bazın turnusole etkisini ters çevirmiştir; mavi turnusolü kırmızıya çeviren K asittir.",
 "Bazın iki turnusolün de rengini değiştirdiğini sanmıştır; L yalnız kırmızı turnusolü değiştirir."],
"K mavi turnusolü kırmızıya çevirdiği için asittir; suda H⁺ iyonu oluşturur ve mermeri aşındırır (D, D). L kırmızı turnusolü maviye çevirdiği için bazdır; bazlar mermerle gaz oluşturmaz (Y) ve mavi turnusolün rengini değiştirmez (D). Sıralama D – Y – D – D olur.",kurgu="KG15",sira=True,dogru="D – Y – D – D")
# 38
CIZ["P30"]=iletken_temas("Pelin'in düzeneği","şekerli su")
q("hata_bulma","görselli","orta",
"Pelin, şekerli suyun elektrik akımını iletip iletmediğini sınamak için düzeneğini kuruyor. Ampulün yandığını görünce \"Şekerli su elektrik akımını iletir.\" sonucuna varıyor.\n\n**Düzeneğe göre Pelin'in hatası aşağıdakilerden hangisidir?**",
["Metal çubuklar beherde birbirine değdiğinden akım sıvıdan değil çubuklardan geçmiştir.","Behere çok az şekerli su koyduğu için ampul yanmıştır.","Şekerli su yerine saf su kullanması gerekirdi; çünkü şeker akımı engeller.","Devrede pil kullanması gereksizdir; şekerli su kendiliğinden akım üretir."],
[None,"Sıvı miktarı akımın çubuklardan geçmesini değiştirmez; asıl sorun çubukların birbirine değmesidir.",
 "Şekerli su akımı iletmez ama burada sorun sıvının türü değil, düzeneğin kurulumudur.",
 "Sıvılar kendiliğinden akım üretmez; devrede pil gerekir."],
"Düzenekte iki metal çubuk beherin dibinde birbirine değmektedir; akım sıvıya uğramadan çubuklar üzerinden devreyi tamamlar ve ampul yanar. Şeker suda iyon oluşturmadığından şekerli su akımı iletmez. Doğru sonuç için çubuklar birbirinden ayrı tutulmalıdır.","P30")
# 39
GEM["P31"]=("""Close-up top view of a white ceramic tile on a laboratory bench. On the tile lie two short strips of litmus paper side by side with a gap between them: on the left a red strip, on the right a blue strip. A single drop of a clear colorless liquid has been placed on the middle of each strip from a glass dropper lying beside the tile. On the left red strip, the wet spot under the drop has turned clearly blue. On the right blue strip, the wet spot is still the same blue, unchanged. No people, no text, no numbers.""",["Kırmızı turnusol","Mavi turnusol"])
q("deney_yorumlama","görselli","orta",
"Bir temizlik ürünleri firmasında çalışan kimyager, yeni geliştirdiği renksiz bir sıvıdan iki turnusol kâğıdına birer damla damlatıyor.\n\n**Turnusol kâğıtlarındaki görünüme göre sıvı için aşağıdakilerden hangisi söylenebilir?**",
["Suda OH⁻ iyonu oluşturan bir madde içerir.","Suda H⁺ iyonu oluşturan bir madde içerir.","Tadı ekşidir.","Elektrik akımını iletmez."],
[None,"H⁺ iyonu oluşturan asitler mavi turnusolü kırmızıya çevirir; burada mavi şerit değişmemiştir.",
 "Ekşi tat asitlerin özelliğidir; sıvı baz özelliği göstermektedir.",
 "Bazların sulu çözeltileri iyon içerdiği için akımı iletir."],
"Kırmızı turnusolün damla değen yeri maviye dönmüş, mavi turnusol değişmemiştir; sıvı baz özelliği gösterir. Bazlar suda çözündüğünde OH⁻ iyonu oluşturur. B ve C seçenekleri asitlerin özelliklerini anlatır.","P31")
# 40
def _p72(ax):
    x=np.arange(3); a=[10,10,10]; b=[7,9,10]
    ax.bar(x-.2,a,.4,color="#90caf9",ec="#333",label="Başlangıçta"); ax.bar(x+.2,b,.4,color="#ffcc80",ec="#333",label="İki gün sonra")
    for i in range(3): ax.text(i-.2,a[i]+.15,a[i],ha="center",fontsize=9); ax.text(i+.2,b[i]+.15,b[i],ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(["Çinko","Demir","Bakır"]); ax.set_ylabel("Kütle (g)"); ax.set_ylim(0,12)
    ax.legend(fontsize=9,loc="lower center",bbox_to_anchor=(.5,1.0),ncol=2,frameon=False); ax.spines[["top","right"]].set_visible(False)
CIZ["P72"]=(_p72,(4.8,2.9))
q("karsilastirma","grafikli","kolay",
"Turşu üreten bir işletme, asit içeren turşu suyunun değeceği vidaların hangi metalden yapılacağına karar verecektir. Kerem, üç metal parçasını iki gün turşu suyunda bekletip kütlelerini grafiğe geçiriyor.\n\n**Kerem'in ölçümlerinden hangi sonuç çıkar?**",
["Asit bazı metalleri aşındırmış, bakırı ise aşındırmamıştır.","Asit üç metalin her birini eşit ölçüde aşındırmıştır.","Vidalar için en uygun metal, kütlesi en çok değişen çinkodur.","Demir, asitten çinkoya göre daha çok etkilenmiştir."],
[None,"Metallerin hepsinin asitten aynı biçimde etkilendiğini varsaymıştır; azalmalar 3 g, 1 g ve 0 g'dır.",
 "Kütle değişimini dayanıklılık sanmıştır; kütlesi en çok azalan metal en çok aşınandır.",
 "Kalan kütleyi aşınan kütle sanmıştır; demirden 1 g, çinkodan 3 g eksilmiştir."],
"Metalin asitten etkilenmesi kütlesindeki azalmayla anlaşılır. Çinko 10 g'dan 7 g'a, demir 10 g'dan 9 g'a inmiştir; bakırın kütlesi 10 g'da kalmıştır. Demek ki asitler metallerin hepsini değil, bazılarını aşındırır; bu denemeye göre vida için uygun metal bakırdır.","P72",kurgu="KG2",islev="Öğrenci metallerin iki durumdaki kütlesi bilgisini yalnız görselden alır.")
# 41
CIZ["P33"]=tablo(["Sıvı","Mavi turnusol","Mermer parçası eklenince"],
   [["Limon suyu","kırmızı oldu","gaz çıktı"],["Saf su","değişmedi","değişiklik olmadı"],["Sirke","kırmızı oldu","gaz çıktı"],["Sabunlu su","değişmedi","değişiklik olmadı"]],gen=(5.2,2.0))
q("hipotez_sinama","tablolu","kolay",
"Taş işçiliği yapan bir atölyede çırak Yiğit, \"Mavi turnusol kâğıdını kırmızıya çeviren sıvılar mermerle tepkimeye girerek gaz oluşturur.\" hipotezini sınıyor. Dört sıvıyı önce mavi turnusolle deniyor, sonra her birine küçük bir mermer parçası atıyor.\n\n**Tablodaki sonuçlara göre Yiğit'in hipoteziyle ilgili hangi yargı doğrudur?**",
["Mavi turnusolü kırmızıya çeviren iki sıvıda da gaz çıktığı için hipotez desteklenir.","Sabunlu suda gaz çıkmadığı için hipotez çürütülür.","Saf su mavi turnusolü değiştirmediği için hipotez çürütülür.","Sıvıların hiçbiri kırmızı turnusolle denenmediği için hipotez sınanamaz."],
[None,"Sabunlu su mavi turnusolü kırmızıya çevirmemiştir; hipotez bu sıvı için bir tahminde bulunmaz.",
 "Hipotez yalnız mavi turnusolü kırmızıya çeviren sıvılarla ilgilidir; saf suyun sonucu hipotezle çelişmez.",
 "Hipotezi sınamak için mavi turnusol ve mermer sonuçları yeterlidir."],
"Hipotezin sınanacağı sıvılar mavi turnusolü kırmızıya çeviren limon suyu ve sirkedir; ikisinde de mermerle gaz çıkmıştır. Diğer iki sıvı turnusolü değiştirmemiş ve mermerle tepkimeye girmemiştir; bu da hipotezle uyumludur. Sonuçlar, asitlerin mermerle tepkimeye girdiğini gösteren hipotezi destekler.","P33")
# 42
CIZ["P34"]=iyon([("Y çözeltisi",[("H⁺",4),("Cl⁻",4)])],lejant="Su molekülleri\ngösterilmemiştir.",seed=31,gen=(2.4,2.6))
q("gorus_degerlendirme","görselli","zor",
"Öğretmenleri, suda çözünmüş bir maddenin taneciklerini gösteren modeli tahtaya asıyor ve öğrencilerden Y çözeltisi hakkında tahmin yürütmelerini istiyor.\n\nZehra: \"Y çözeltisi kırmızı turnusol kâğıdını maviye çevirir.\"\nOnur: \"Y çözeltisi elektrik akımını iletir.\"\nİpek: \"Y çözeltisine çinko parçası atılırsa gaz çıkışı gözlenir.\"\n\n**Modele göre hangi öğrencilerin tahmini doğrudur?**",
["Onur ve İpek","Yalnız Onur","Zehra ve Onur","Zehra, Onur ve İpek"],
[None,"İpek'in tahmini de doğrudur; asitler çinko gibi bazı metallerle gaz oluşturur.",
 "Zehra yanılır; Y'de H⁺ iyonları vardır, Y asittir ve kırmızı turnusolü değiştirmez.",
 "Zehra'nın tahmini bazlar için geçerlidir; Y bir asittir."],
"Modeldeki çözeltide H⁺ iyonları vardır; Y bir asit çözeltisidir. Asitler mavi turnusolü kırmızıya çevirir, kırmızı turnusolü değiştirmez; Zehra yanılır. Çözeltide iyonlar bulunduğu için Y akımı iletir (Onur), asit olduğu için çinkoyla tepkimeye girerek gaz oluşturur (İpek).","P34")
# 43
CIZ["P35"]=_cizgi_tek([0,5,10,15,20],[0,40,80,115,150],"Saf suya eklenen sirke (damla)","Devreden geçen akım (mA)",renk="#00897b",ylim=(0,160))
q("veri_yorumlama","grafikli","kolay",
"Bir elektrik teknisyeni, saf suya daldırdığı iki metal çubuğu pile ve bir akım ölçere bağlıyor. Suya beşer damla sirke ekleyerek her seferinde akım ölçerdeki değeri grafiğe işliyor.\n\n**Grafiğe göre aşağıdakilerden hangisi söylenebilir?**",
["Saf suya sirke eklendikçe devreden geçen akım artmıştır.","Sirke eklenmeden önce devreden 40 mA akım geçmiştir.","Sirke eklendikçe devreden geçen akım azalmıştır.","Saf su, sirkeli sudan daha fazla akım iletmiştir."],
[None,"Grafikte 0 damlada akım 0 mA'dir; saf su akımı iletmemiştir.",
 "Grafik sürekli yükselmektedir; akım artmıştır.",
 "Saf suda akım 0 mA, 20 damla sirke eklendiğinde 150 mA'dir."],
"Saf suda akım ölçer 0 mA göstermiştir; saf su akımı iletmez. Sirke eklendikçe akım 40, 80, 115 ve 150 mA'e yükselmiştir. Sirkedeki asit suda H⁺ iyonu oluşturur; eklenen sirke arttıkça çözeltideki iyonlar artar ve devreden daha fazla akım geçer.","P35")
# 44
GEM["P36"]=("""Two panels side by side, school laboratory, straight side view, same scale. Each panel shows an identical glass beaker half filled with clear vinegar. Panel 1: a long, shiny, silver-grey strip of magnesium ribbon has just been put in; the ribbon is intact and smooth, with only a few tiny bubbles. Panel 2: the same beaker 20 minutes later; the ribbon is now much shorter and thinner, with a rough dull surface, and many gas bubbles are still rising from it. No people, no text, no numbers.""",["Başlangıç","20 dakika sonra"])
q("neden_sonuc","görselli","zor",
"Bir öğretmen, sirkeye bir magnezyum şerit koyuyor ve 20 dakika sonra şeridin görünümünü başlangıçtaki görünümle karşılaştırıyor.\n\n**Fotoğraflardaki değişimin nedeni ve sonucu hangi seçenekte doğru verilmiştir?**",
["Sirkedeki asit magnezyumla tepkimeye girmiş; gaz oluşmuş ve şerit aşınarak incelmiştir.","Sirkedeki su magnezyumu eritmiş; şerit yalnızca hâl değiştirmiştir.","Sirkedeki asit şeridi soğutmuş; şerit büzülerek kısalmıştır.","Sirkedeki baz şeridi kaygan yapmış; şerit kayarak parçalara ayrılmıştır."],
[None,"Magnezyum suda erimez; gaz çıkışı ve aşınma kimyasal bir tepkimeyi gösterir.",
 "Şeridin kısalmasının nedeni soğuma değil, asidin metali aşındırmasıdır.",
 "Sirke baz değil, asit özelliği gösterir."],
"İkinci fotoğrafta şerit kısalmış, incelmiş ve yüzeyi pürüzlü hâle gelmiştir; üzerinden sürekli gaz kabarcıkları çıkmaktadır. Asitler magnezyum gibi bazı metallerle tepkimeye girerek hidrojen gazı oluşturur ve metali aşındırır. Bu yüzden asitler metal kaplarda saklanmaz.","P36")
# 45
CIZ["P37"]=kartlar([("1","Şeker: suda çözünür, iyon oluşturmaz."),("2","Sirke: suda çözünür, H⁺ iyonu oluşturur."),
   ("3","Zeytinyağı: suda çözünmez."),("4","Alkol: suda çözünür, iyon oluşturmaz.")])
q("karar","görselli","kolay",
"Bir oyuncak tasarımcısı, saf suya daldırılan iki metal çubuk, bir pil ve bir ampulden oluşan bir oyuncak devre hazırlıyor. Ampul yanmıyor. Tasarımcı, suya ekleyebileceği maddeler hakkındaki bilgileri kartlara yazıyor.\n\n**Kartlara göre ampulün yanması için suya hangi madde eklenmelidir?**",
["Sirke","Şeker","Zeytinyağı","Alkol"],
[None,"Şeker suda iyon oluşturmaz; şekerli su akımı iletmez.",
 "Zeytinyağı suda çözünmez; suya iyon kazandırmaz.",
 "Alkol suda çözünür ama iyon oluşturmaz."],
"Bir çözeltinin elektrik akımını iletmesi için içinde iyonlar bulunmalıdır. Kartlarda suda iyon oluşturduğu belirtilen tek madde sirkedir; sirkedeki asit suda H⁺ iyonu oluşturur. Şeker ve alkol suda çözünse de iyon oluşturmaz.","P37")
# 46
q("deney_tasarimi","bağlam","kolay",
"Rüya elindeki mavi turnusol kâğıdını limon suyuna batırıyor, kâğıt kırmızıya dönüyor. Aynı kâğıdı sıvı sabuna batırınca kâğıt maviye dönüyor. Kâğıdı bu kez saf suya batırıyor, renk mavi kalıyor ve Rüya \"Saf su da sabun gibi bazdır.\" sonucunu yazıyor.\n\n**Rüya doğru sonuca ulaşmak için deneyinde neyi değiştirmelidir?**",
["Her sıvıyı kullanılmamış kırmızı ve mavi kâğıtlarla denemelidir.","Kâğıdı saf suda sabundakinden daha uzun süre bekletmelidir.","Sıvıları saf su, sıvı sabun, limon suyu sırasıyla denemelidir.","Saf suyun miktarını limon suyununkinden fazla almalıdır."],
[None,"Rengin süreyle değişeceğini sanmıştır; saf su turnusolün rengini bekletilse de değiştirmez.",
 "Sıra değişse de aynı kâğıdı kullanmıştır; her ölçüm bir önceki sıvının etkisini taşır.",
 "Sıvı miktarını etken saymıştır; saf suyun turnusole etkisi miktarla değişmez."],
"Kâğıttaki mavi renk saf suyun değil, daha önce batırılan sabunun etkisidir. Bir sıvının etkisini görmek için başlangıç rengi bilinen, kullanılmamış kâğıtlar gerekir. Yeni kırmızı ve mavi kâğıtlar saf suda renk değiştirmez; böylece saf suyun asit ya da baz özelliği göstermediği anlaşılır.",kurgu="KG11")
# 47
q("varsayim","uzun şıklı","zor",
"Bir laboratuvarda K çözeltisinin asit, L çözeltisinin baz olduğu bilinmektedir ancak şişelerin etiketleri karışmıştır. Laboratuvarda turnusol kâğıdı kalmamıştır; yalnızca pil, ampul, kablolar ve metal çubuklardan oluşan bir devre vardır.\n\n**Laboratuvar görevlisi yalnız bu devreyi kullansaydı K ve L çözeltilerini ayırt edebilir miydi?**",
["Hayır; asit ve bazların sulu çözeltilerinin ikisi de akımı ilettiğinden ampul iki çözeltide de yanardı.",
 "Evet; asit çözeltisinde ampul yanar, baz çözeltisinde yanmazdı.",
 "Evet; baz çözeltisinde ampul yanar, asit çözeltisinde yanmazdı.",
 "Hayır; asit ve bazların sulu çözeltilerinin ikisi de akımı iletmediğinden ampul hiç yanmazdı."],
[None,"Bazların sulu çözeltileri de OH⁻ iyonları içerdiği için akımı iletir.",
 "Asitlerin sulu çözeltileri de H⁺ iyonları içerdiği için akımı iletir.",
 "İki çözelti de iyon içerir ve akımı iletir; ampul yanardı."],
"Asitler suda H⁺, bazlar OH⁻ iyonu oluşturur; iki çözelti de iyon içerdiği için elektrik akımını iletir. Elektrik iletkenliği asit ile bazın ortak özelliği olduğundan iki çözeltiyi ayırt etmez. Ayırt etmek için turnusol gibi asit ve baza farklı tepki veren bir ayıraç gerekir.")
# 48
CIZ["P39"]=tablo(["Çözelti","Kırmızı turnusol","Mavi turnusol","Mermer eklenince","Ampul"],
   [["K","değişmedi","kırmızı oldu","gaz çıktı","yandı"],["L","mavi oldu","değişmedi","değişiklik yok","yandı"],["M","değişmedi","değişmedi","değişiklik yok","yanmadı"],
    ["N","değişmedi","kırmızı oldu","gaz çıktı","yandı"],["R","değişmedi","değişmedi","değişiklik yok","yandı"]],gen=(5.8,2.3))
q("veri_yorumlama","tablolu","zor",
"Bir çevre laboratuvarında, beş farklı su örneği turnusol kâğıtları, mermer parçası ve pil-ampul devresiyle inceleniyor. Sonuçlar tabloda gösterilmiştir.\n\n**Tablodaki sonuçlara göre asit özelliği gösteren örneklerin tümü hangi seçenekte verilmiştir?**",
["K ve N","K, N ve R","Yalnız K","K ve L"],
[None,"R'de ampul yanmıştır ama R turnusolün rengini değiştirmemiş ve mermerle gaz oluşturmamıştır; asit değildir.",
 "N de mavi turnusolü kırmızıya çevirmiş ve mermerle gaz oluşturmuştur.",
 "L kırmızı turnusolü maviye çevirmiştir; L bazdır."],
"Asitler mavi turnusolü kırmızıya çevirir ve mermerle tepkimeye girerek gaz oluşturur. Bu iki özellik yalnız K ve N'de görülmektedir. Ampulün yanması asitleri ayırt etmez; baz olan L ve asit ya da baz olmayan R'de de ampul yanmıştır.","P39")
# 49
GEM["P40"]=("""Four identical shallow glass Petri dishes in a row on a white laboratory bench, top view, same scale. Each dish contains a thin layer of clear colorless liquid and two short litmus paper strips lying in the liquid side by side: one red strip on the left and one blue strip on the right. Dish 1: the red strip is still red; the blue strip has turned red. Dish 2: the red strip has turned blue; the blue strip is still blue. Dish 3: the red strip is still red and the blue strip is still blue. Dish 4: the red strip is still red; the blue strip has turned red. Colors must be clearly distinguishable. No people, no text, no numbers.""",["K","L","M","N"])
q("olumsuz_kok","görselli","zor",
"Bir su arıtma tesisinde çalışan mühendis, dört farklı sıvı örneğini Petri kaplarına koyup her kaba bir kırmızı ve bir mavi turnusol kâğıdı bırakıyor. Fotoğraf, kâğıtların birkaç saniye sonraki görünümünü göstermektedir.\n\n**Petri kaplarındaki gözlemlere göre aşağıdaki yargılardan hangisi kesin olarak <u>söylenemez</u>?**",
["M'deki sıvı elektrik akımını iletmez.","K ve N'deki sıvılar mermerle tepkimeye girer.","L'deki sıvı suda OH⁻ iyonu oluşturan bir madde içerir.","K'deki sıvı kırmızı turnusolün rengini değiştirmemiştir."],
[None,"K ve N mavi turnusolü kırmızıya çevirmiştir; asittir ve asitler mermerle tepkimeye girer.",
 "L kırmızı turnusolü maviye çevirmiştir; bazdır ve bazlar suda OH⁻ iyonu oluşturur.",
 "K kabındaki kırmızı şerit kırmızı kalmıştır; bu doğrudan gözlenmiştir."],
"K ve N asit, L baz özelliği gösterir; M ise turnusollerin rengini değiştirmediğinden ne asit ne bazdır. Ancak asit ya da baz olmayan bir sıvının akımı iletip iletmediği turnusolle anlaşılamaz; tuzlu su gibi sıvılar turnusolü etkilemediği hâlde akımı iletir. Bu yüzden M için verilen yargı kesin değildir.","P40")
# 50
CIZ["P41"]=agac(["Asit ve bazlar suda çözündüğünde iyon oluşturur.","Bazların sulu çözeltisi mavi turnusolün rengini değiştirmez.","Asitlerin tadı ekşidir.",
  "Bazlar ele kayganlık hissi verir.","Asitler bazı metalleri aşındırır.","Şekerli su elektrik akımını iletir.","Asitler suda OH⁻ iyonu oluşturur."])
q("agac","görselli","zor",
"Bir sınıfta asit ve bazlarla ilgili tanılayıcı dallanmış ağaç etkinliği yapılıyor. Her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip okların yönünde ilerleniyor. Furkan yalnız bir ifadeyi yanlış değerlendirerek 6. çıkışa ulaşıyor.\n\n**Ağaca göre Furkan hangi ifadeyi yanlış değerlendirmiştir?**",
["Asit ve bazlar suda çözündüğünde iyon oluşturur.","Asitlerin tadı ekşidir.","Şekerli su elektrik akımını iletir.","Bazların sulu çözeltisi mavi turnusolün rengini değiştirmez."],
[None,"Bu ifade doğrudur; Furkan onu D saymış olmalıdır, çünkü 6. çıkışa bu ifadeden D ile geçilir.",
 "Bu ifade yanlıştır ve 6. çıkışa Y okuyla ulaşılır; Furkan onu doğru değerlendirmiştir.",
 "6. çıkışa giden yol bu ifadeden geçmez."],
"6. çıkışa ulaşmak için ilk ifade Y, \"Asitlerin tadı ekşidir.\" D, \"Şekerli su elektrik akımını iletir.\" Y sayılmalıdır. Son iki değerlendirme doğrudur. İlk ifade ise doğrudur (asitler H⁺, bazlar OH⁻ iyonu oluşturur); Furkan'ın tek hatası bu ifadeyi Y saymasıdır. Bütün ifadeleri doğru değerlendiren öğrenci D–D–D yoluyla 1. çıkışa ulaşır.","P41")

# ===================== OYSS =====================
# O1 — deney tasarlatan
o("deney_tasarimi","orta",
"Bir okulun giriş basamakları mermerdir ve üzerlerine sık sık limonata dökülmektedir. Müdür yardımcısı, cila firmasının \"Cilamız mermeri asitlerin etkisinden korur.\" sözünü sınamak istiyor. Elinde özdeş mermer parçaları, cila, fırça, seyreltik asit çözeltisi, saf su, özdeş beherler, tartı ve saat vardır.",
[("Firmanın sözünü sınayacak deneyin adımlarını yazınız.","1) Özdeş iki mermer parçasından biri cilalanıp kurutulur. 2) İki parça da tartılır. 3) Parçalar eşit miktarda asit çözeltisi bulunan özdeş beherlere konup eşit süre bekletilir. 4) Çıkarılıp yıkanır, kurutulur ve yeniden tartılır.",3,
  "Cilalı ve cilasız parçayı asitte karşılaştırıp süreyi ya da asit miktarını eşitlemeyen cevap 2 puan; yalnız cilalı parçayı aside koyan cevap 1 puan."),
 ("Cilalı bir parçanın ayrıca saf suda bekletilmesinin deneye katkısını açıklayınız.","Cilanın suda kendiliğinden soyulup soyulmadığını gösterir; böylece asitteki kütle azalmasının suyun değil asidin etkisi olduğu anlaşılır.",2,
  "\"Karşılaştırma yapmak için\" deyip neyin karşılaştırıldığını yazmayan cevap 1 puan."),
 ("Firmanın sözünü doğrulayan ölçüm sonucunu asitlerin mermere etkisiyle ilişkilendirerek yazınız.","Cilasız parçanın kütlesi azalır, çünkü asit mermerle tepkimeye girip onu aşındırır ve gaz çıkar; cilalı parçanın kütlesi değişmezse cila asidin mermere ulaşmasını engellemiştir.",2,
  "İki parçadaki sonucu yazıp asidin mermeri aşındırdığını belirtmeyen cevap 1 puan.")])
# O2
CIZ["P43"]=iyon([("K",[("H⁺",4),("Cl⁻",4)]),("L",[("Na⁺",4),("OH⁻",4)])],lejant="Su molekülleri gösterilmemiştir.",seed=41,gen=(4.0,2.4))
o("model_benzetme","orta",
"Ders kitabındaki modelde, suda çözünmüş iki farklı maddenin oluşturduğu tanecikler K ve L beherlerinde gösterilmiştir.",
[("K ve L çözeltilerinden hangisi asit, hangisi bazdır? Modelden gerekçe gösteriniz.","K asittir; çözeltide H⁺ iyonları vardır. L bazdır; çözeltide OH⁻ iyonları vardır.",2,
  "Sınıflandırmayı doğru yapıp iyonla gerekçelendirmeyen cevap 1 puan."),
 ("Her çözeltiye kırmızı ve mavi turnusol kâğıdı batırıldığında gözlenecek renkleri yazınız.","K'de mavi turnusol kırmızıya döner, kırmızı turnusol değişmez. L'de kırmızı turnusol maviye döner, mavi turnusol değişmez.",2,
  "Yalnız bir çözelti için iki turnusolün sonucunu doğru veren ya da iki çözeltide yalnız renk değiştiren kâğıdı yazan cevap 1 puan."),
 ("Turnusole etkileri zıt olan bu iki çözeltinin elektrik devresinde aynı sonucu vermesinin nedenini açıklayınız.","İki çözeltide de iyonlar bulunur; iyonlar akımı taşıdığı için ikisi de elektrik akımını iletir ve ampulü yakar.",2,
  "\"İkisi de iletir\" deyip iyonlardan söz etmeyen cevap 1 puan.")],"P43")
# O3
CIZ["P44"]=tablo(["Sıvı","Kırmızı turnusol","Mavi turnusol"],
   [["1","değişmedi","kırmızı oldu"],["2","mavi oldu","değişmedi"],["3","değişmedi","değişmedi"],["4","değişmedi","kırmızı oldu"],["5","mavi oldu","değişmedi"]],gen=(4.6,2.3))
o("veri_yorumlama","kolay",
"Bir mutfak malzemeleri firmasının kalite laboratuvarında beş sıvı turnusol kâğıtlarıyla denenmiş ve sonuçlar tabloya yazılmıştır.",
[("Tablodaki sıvıları asit, baz ve ne asit ne baz olarak sınıflandırınız.","Asit: 1 ve 4. Baz: 2 ve 5. Ne asit ne baz: 3.",3,
  "Beş sıvıdan dördünü doğru sınıflandıran cevap 2 puan; asitleri ya da bazları doğru bulup diğerlerini yanlış sınıflandıran cevap 1 puan."),
 ("Mermer parçası atıldığında gaz çıkışı beklenen sıvıları nedeniyle yazınız.","1 ve 4; bunlar asittir ve asitler mermerle tepkimeye girerek gaz oluşturur.",2,
  "Sıvıları doğru seçip gerekçe yazmayan cevap 1 puan."),
 ("Bir öğrenci \"3. sıvı kesinlikle saf sudur.\" diyor. Bu yargıyı değerlendiriniz.","Kesin değildir; 3. sıvının yalnız asit ya da baz olmadığı anlaşılır. Şekerli su, tuzlu su gibi başka sıvılar da turnusolün rengini değiştirmez.",2,
  "Yargının kesin olmadığını söyleyip örnek ya da gerekçe vermeyen cevap 1 puan.")],"P44")
# O4 — deney tasarlatan
GEM["P45"]=("""One panel: materials on a school laboratory bench, seen from slightly above: a digital kitchen scale with a blank display, several small white marble chips of similar size in a dish, two identical empty glass beakers, a bottle of clear vinegar, a bottle of tap water, a measuring cylinder, plastic tweezers, a stack of paper towels, and safety goggles. No people, no text, no numbers.""",["Malzemeler"])
o("deney_tasarimi","zor",
"Bir öğrenci, fotoğraftaki malzemelerle \"Asitler mermeri aşındırır.\" düşüncesini ölçüm yaparak sınamak istiyor.",
[("Deneyinizin bağımsız, bağımlı ve kontrol edilen değişkenlerini yazınız.","Bağımsız: mermerin konduğu sıvının türü (sirke ya da su). Bağımlı: mermer parçasının kütlesindeki azalma. Kontrol edilen: mermer parçasının büyüklüğü, sıvı miktarı, bekleme süresi, sıcaklık.",3,
  "Üç değişken türünü doğru verip kontrol edilenlerden yalnız birini yazan cevap 2 puan; yalnız bağımsız ve bağımlı değişkeni doğru veren cevap 1 puan."),
 ("Deneyin adımlarını yazınız.","Eşit kütleli iki mermer parçası tartılıp kütleleri not edilir. Birine eşit hacimde sirke, diğerine su eklenir. Aynı süre (ör. bir gün) bekletildikten sonra parçalar maşayla çıkarılır, kâğıt havluyla kurulanır ve yeniden tartılır.",2,
  "Tartma ve bekletme adımlarını yazıp parçaların kurulanması ya da eşit süre bekletilmesi gibi bir ayrıntıyı atlayan cevap 1 puan."),
 ("Düşünceyi destekleyecek ölçüm sonuçlarını yazınız.","Sirkedeki mermerin kütlesi azalmalı, sudaki mermerin kütlesi değişmemelidir.",2,
  "Yalnız sirkedeki sonucu yazıp sudaki kontrol parçasının sonucunu belirtmeyen cevap 1 puan.")],"P45")
# O5
CIZ["P46"]=kartlar([("1","Bazlar suda çözündüğünde H⁺ iyonu oluşturur."),("2","Asitlerin tadı ekşidir."),
   ("3","Asitlerin sulu çözeltisi elektriği iletir, bazlarınki iletmez."),("4","Bazlar kırmızı turnusol kâğıdını maviye çevirir.")])
o("hata_bulma","orta",
"Sınava hazırlanan bir öğrenci, asit ve bazlarla ilgili bilgileri dört karta yazmıştır. Öğretmeni kartların bazılarında hata olduğunu söylüyor.",
[("Hatalı kartların numaralarını yazıp her birini düzeltiniz.","1. kart: Bazlar suda çözündüğünde OH⁻ iyonu oluşturur. 3. kart: Asitlerin de bazların da sulu çözeltisi elektriği iletir.",4,
  "İki hatalı kartı bulup yalnız birini doğru düzelten cevap 3 puan; iki kartı bulup düzeltmeyen cevap 2 puan; yalnız bir hatalı kartı bulup düzelten cevap 2 puan, düzeltmeyen 1 puan."),
 ("2. karttaki bilgi doğru olduğu hâlde laboratuvarda bir maddenin asit olup olmadığını anlamak için neden tat alma yönteminin kullanılmadığını açıklayınız.","Asit ve bazların çoğu aşındırıcı, yakıcı ya da zehirli olabilir; tadına bakmak ağıza ve sağlığa zarar verir. Bunun yerine turnusol kâğıdı kullanılır.",2,
  "Yalnız \"tehlikelidir\" deyip nedenini (aşındırıcı/zehirli) ya da güvenli yöntemi yazmayan cevap 1 puan.")],"P46")
# O6
GEM["P47"]=("""Two panels side by side, straight front view, same scale, storeroom shelf. Panel 1: a sturdy brown glass bottle with a glass stopper, completely intact and clean, standing on a shelf. Panel 2: an old thin metal can of the same size on the same kind of shelf, badly corroded: rusty patches, several small holes near the bottom, and a dark stain of leaked liquid spreading on the shelf under it. No people, no text, no labels, no numbers.""",["Cam şişe","Metal kutu"])
o("neden_sonuc","orta",
"Bir okulun depo görevlisi, bir süre metal kutuda saklanan asit çözeltisinin kutuyu deldiğini fark ediyor. Yanındaki cam şişede saklanan asit çözeltisi ise sorun çıkarmamıştır.",
[("Metal kutunun delinmesinin nedenini asitlerin özellikleriyle açıklayınız.","Asitler bazı metallerle tepkimeye girerek onları aşındırır; asit kutunun metaliyle tepkimeye girdiği için kutu incelmiş ve delinmiştir.",3,
  "Asidin metali aşındırdığını söyleyip tepkimeden söz etmeyen cevap 2 puan; yalnız \"asit yakıcıdır\" diyen cevap 1 puan."),
 ("Asitlerin hangi tür kaplarda saklanması gerektiğini ve kapların üzerine hangi uyarının konması gerektiğini yazınız.","Asitlerle tepkimeye girmeyen cam (ya da uygun plastik) kaplarda, ağzı sıkıca kapalı saklanmalıdır. Kabın üzerine \"aşındırıcı\" uyarı işareti konmalıdır.",2,
  "Uygun kap türünü yazıp uyarı işaretini belirtmeyen ya da yalnız uyarıyı yazan cevap 1 puan."),
 ("Metal kutudan sızan sıvının raftaki mermer bir zemine damlaması durumunda gözlenebilecek değişimleri yazınız.","Asit mermerle tepkimeye girer; damlanın değdiği yerde köpürme (gaz çıkışı) olur ve mermer aşınarak matlaşır.",2,
  "Yalnız köpürmeyi ya da yalnız aşınmayı yazan cevap 1 puan.")],"P47")
# O7
o("gorus_degerlendirme","orta",
"Bir fen dersinde öğrenciler asit ve bazları tanımanın yollarını tartışıyor.\n\nSelin: \"Kaygan olan her madde bazdır; örneğin sıvı yağ da kaygan olduğu için bazdır.\"\nUmut: \"Asit ve bazları elektrik devresiyle ayırt edebiliriz; asitlerde ampul yanar, bazlarda yanmaz.\"\nAslı: \"Asitler mavi turnusolü kırmızıya, bazlar kırmızı turnusolü maviye çevirir; ayırt etmek için turnusol kullanmalıyız.\"",
[("Selin'in görüşünü değerlendiriniz.","Yanlıştır. Kayganlık bazların bir özelliğidir ama kaygan olan her madde baz değildir; sıvı yağ kaygandır ama baz değildir.",2,
  "Görüşün yanlış olduğunu söyleyip sıvı yağ örneğini ya da benzer bir gerekçeyi vermeyen cevap 1 puan."),
 ("Umut'un görüşünü değerlendiriniz.","Yanlıştır. Asit ve bazların sulu çözeltilerinin ikisi de iyon içerir ve akımı iletir; ampul iki durumda da yanar, bu yöntem ayırt edici değildir.",2,
  "Yanlış olduğunu söyleyip iki çözeltinin de akımı ilettiğini açıklamayan cevap 1 puan."),
 ("Aslı'nın önerdiği yöntemle bir sıvının ne asit ne baz olduğunun nasıl anlaşılacağını açıklayınız.","Sıvı kırmızı ve mavi turnusol kâğıdının ikisinin de rengini değiştirmiyorsa ne asit ne bazdır.",2,
  "Yalnız bir turnusol kâğıdının sonucunu yazan cevap 1 puan.")])
# O8
CIZ["P48"]=kartlar([("1","Tadı ekşidir."),("2","Ele kayganlık hissi verir."),("3","Sulu çözeltisi elektriği iletir."),("4","Suda OH⁻ iyonu oluşturur."),
   ("5","Mavi turnusolü kırmızıya çevirir."),("6","Aşındırıcı ya da tahriş edici olabilir."),("7","Tadı acıdır."),("8","Mermerle tepkimeye girip gaz oluşturur.")],h=.95,gen=(4.6,4.0))
o("karsilastirma","kolay",
"Bir öğretmen, asit ve bazların özelliklerini sekiz karta yazıp öğrencilerinden kartları \"Yalnız asitler\", \"Yalnız bazlar\" ve \"Hem asitler hem bazlar\" gruplarına ayırmalarını istiyor.",
[("\"Yalnız asitler\" grubuna girecek kartların numaralarını yazınız.","1, 5 ve 8.",2,
  "Üç karttan ikisini doğru yazan cevap 1 puan."),
 ("\"Yalnız bazlar\" grubuna girecek kartların numaralarını yazınız.","2, 4 ve 7.",2,
  "Üç karttan ikisini doğru yazan cevap 1 puan."),
 ("\"Hem asitler hem bazlar\" grubuna girecek kartları yazıp bu özelliklerden birinin neden iki grupta da görüldüğünü açıklayınız.","3 ve 6. Asitler suda H⁺, bazlar OH⁻ iyonu oluşturur; iki çözeltide de iyon bulunduğundan ikisi de elektriği iletir.",3,
  "İki kartı doğru yazıp açıklama yapmayan cevap 2 puan; yalnız bir kartı doğru yazan cevap 1 puan.")],"P48")
# O9
GEM["P49"]=("""Two panels side by side, school laboratory, straight side view, same scale. Each panel shows an identical glass conical flask containing clear dilute acid and a few grey zinc granules, with an uninflated red balloon stretched over its mouth. Panel 1 (start): the balloon is empty and hanging limp, a few small bubbles on the zinc. Panel 2 (10 minutes later): the balloon is clearly inflated upright, many bubbles rise from the zinc, and the zinc granules are visibly smaller. No people, no text, no numbers.""",["Başlangıç","10 dakika sonra"])
o("deney_yorumlama","orta",
"Bir öğrenci, içinde seyreltik asit çözeltisi bulunan erlene çinko parçaları atıyor ve erlenin ağzına hemen bir balon geçiriyor. Fotoğraflar başlangıcı ve 10 dakika sonrasını göstermektedir.",
[("10 dakika sonra yapılan gözlemleri yazıp bu gözlemlerin neyi gösterdiğini açıklayınız.","Çinkodan kabarcıklar çıkmış, balon şişmiş ve çinko parçaları küçülmüştür. Asit çinkoyla tepkimeye girerek gaz (hidrojen) oluşturmuş ve metali aşındırmıştır.",3,
  "Gözlemlerden ikisini yazıp tepkimeyle açıklayan cevap 2 puan; yalnız gözlemleri yazan cevap 1 puan."),
 ("Erlendeki asit yerine aynı miktarda saf su kullanılsaydı balonda beklenen durumu nedeniyle yazınız.","Balon şişmezdi; su çinkoyla tepkimeye girmez, gaz oluşmaz.",2,
  "Balonun şişmeyeceğini söyleyip gerekçe yazmayan cevap 1 puan."),
 ("Bu deneyden yola çıkarak asitlerin günlük hayatta nasıl saklanması gerektiğine dair bir öneri yazınız.","Asitler metal kaplarda saklanmamalı; cam ya da asitle tepkimeye girmeyen plastik kaplarda saklanmalıdır.",2,
  "Yalnız \"dikkatli saklanmalı\" gibi genel bir öneri yazan cevap 1 puan.")],"P49")
# O10
CIZ["P50"]=cizgi([0,5,10,15,20],[[0,30,60,90,120],[0,0,0,0,0]],["Sirke eklenen su","Şeker şurubu eklenen su"],"Eklenen sıvı (damla)","Devreden geçen akım (mA)")
_f50,_g50=CIZ["P50"]
def _p50(ax):
    _f50(ax); ax.set_ylim(-5,130); ax.legend(fontsize=9,loc="upper left")
CIZ["P50"]=(_p50,_g50)
o("veri_yorumlama","zor",
"Bir öğrenci, saf su bulunan iki özdeş behere aynı devreyi sırayla bağlıyor. Beherlerden birine sirke, diğerine şeker şurubu damlatarak her beş damlada bir akım ölçerdeki değeri grafiğe işliyor.",
[("Grafikteki iki doğruyu karşılaştırarak sonuçları yazınız.","Sirke eklenen suda akım damla sayısıyla düzenli olarak artmış, 20 damlada 120 mA olmuştur. Şeker şurubu eklenen suda akım hiç geçmemiştir (0 mA).",2,
  "Yalnız bir beherdeki sonucu doğru yazan cevap 1 puan."),
 ("Bu farkın nedenini tanecikler düzeyinde açıklayınız.","Sirkedeki asit suda H⁺ iyonu oluşturur; eklenen sirke arttıkça çözeltideki iyon sayısı artar ve akım artar. Şeker suda iyon oluşturmaz; şurup eklense de akım taşıyacak tanecik oluşmaz.",3,
  "İki beherden yalnız birini iyonlarla doğru açıklayan cevap 2 puan; iyonlardan söz etmeden \"sirke iletken, şeker yalıtkan\" diyen cevap 1 puan."),
 ("Sirke yerine sabunlu su damlatılsaydı grafiğin nasıl olmasını beklersiniz? Gerekçesiyle yazınız.","Akım yine artardı; sabunlu su baz özelliği gösterir, suda OH⁻ iyonu oluşturur ve çözelti akımı iletir.",2,
  "Akımın artacağını söyleyip gerekçe yazmayan cevap 1 puan.")],"P50")
# O11
CIZ["P51"]=turnusol([("1","k","k","sirke"),("2","m","m","arap sabunlu\nsu"),("3","k","m","şekerli su"),("4","k","k","limon suyu")],gen=(6,2.5))
o("hipotez_sinama","orta",
"Mutfakta deney yapan Yusuf, \"Mutfakta kullandığımız sıvıların hepsi asit özelliği gösterir.\" hipotezini dört sıvıyla sınıyor. Şeritlerin üst kısmı ilk rengi, alt ucu sıvıya batırıldıktan sonraki rengi göstermektedir.",
[("Turnusol sonuçlarına göre hipotezi destekleyen ve çürüten sıvıları gerekçeleriyle yazınız.","Destekleyen: sirke (1) ve limon suyu (4); mavi turnusolü kırmızıya çevirmişlerdir. Çürüten: arap sabunlu su (2) kırmızı turnusolü maviye çevirmiştir, bazdır; şekerli su (3) turnusolü etkilememiştir, ne asit ne bazdır.",3,
  "Sıvıları doğru gruplayıp gerekçe yazmayan cevap 2 puan; yalnız destekleyen ya da yalnız çürüten sıvıları doğru bulan cevap 1 puan."),
 ("Sonuçlara göre hipotezi nasıl yeniden yazarsınız?","Mutfakta kullanılan sıvıların bazıları asit, bazıları baz özelliği gösterir; bazıları ise ne asit ne bazdır.",2,
  "Hipotezi yalnız \"bazıları asittir\" diye daraltıp bazları ya da nötr sıvıları belirtmeyen cevap 1 puan.")],"P51")
# O12 — deney tasarlatan
o("deney_tasarimi","zor",
"Laboratuvar dolabını düzenleyen Ece, nemli bir çekmecede yıllardır duran bir kutu kırmızı ve bir kutu mavi turnusol kâğıdı buluyor. Kâğıtların hâlâ çalışıp çalışmadığını bilmiyor. Dolapta asit olduğu bilinen sirke, baz olduğu bilinen sabunlu su ve saf su vardır.",
[("Mavi turnusol kâğıtlarının çalıştığını gösterecek denemeyi beklenen sonucuyla yazınız.","Mavi kâğıtlardan biri sirkeye batırılır; kâğıt çalışıyorsa kırmızıya döner. Sabunlu su bu kâğıtları denemeye yaramaz, çünkü bazlar mavi turnusolü değiştirmez.",2,
  "Sirkeyi seçip beklenen rengi yazmayan cevap 1 puan."),
 ("Kırmızı kâğıtlar saf suya batırıldığında renk değişmiyor. Bu denemenin kâğıtların çalıştığını göstermeye yetip yetmeyeceğini gerekçesiyle açıklayınız.","Yetmez; saf su asit ya da baz özelliği göstermediğinden çalışan kâğıdın da bozuk kâğıdın da rengi değişmez. Kâğıt sabunlu suya batırılmalı, maviye dönüp dönmediğine bakılmalıdır.",3,
  "Yetmeyeceğini saf suyun etkisiyle açıklayıp doğru denemeyi önermeyen cevap 2 puan; yalnız \"yetmez\" diyen cevap 1 puan."),
 ("Ece, denemediği mavi kâğıdı bilinmeyen bir sıvıya batırıyor; renk değişmeyince \"Bu sıvı asit değildir.\" diyor. Bu sonucun neden güvenilir olmadığını yazınız.","Kâğıt nemden bozulmuşsa sıvı asit olsa bile rengi değişmez; önce kâğıdın bilinen bir asitle çalıştığı gösterilmelidir.",2,
  "Kâğıdın bozuk olabileceğini yazıp sonucu nasıl etkilediğini açıklamayan cevap 1 puan.")])
# O13
o("varsayim","zor",
"Bir öğrenci, kırmızı turnusol kâğıdını bir baz çözeltisine batırıyor ve kâğıdın maviye döndüğünü görüyor.",
[("Maviye dönen bu kâğıt kurumadan bir asit çözeltisine batırılsaydı kâğıdın alacağı rengi nedeniyle yazınız.","Kâğıt yeniden kırmızıya dönerdi; asitler mavi turnusolü kırmızıya çevirir.",2,
  "Rengin kırmızıya döneceğini söyleyip gerekçe yazmayan cevap 1 puan."),
 ("Laboratuvarda yalnız mavi turnusol kâğıdı olsaydı, bir baz çözeltisi ile saf su ayırt edilebilir miydi? Açıklayınız.","Edilemezdi; bazlar mavi turnusolün rengini değiştirmez, saf su da değiştirmez. İki durumda da kâğıt mavi kalır.",3,
  "\"Edilemez\" deyip yalnız bir sıvının mavi turnusole etkisini açıklayan cevap 2 puan; yalnız \"edilemez\" yazan cevap 1 puan."),
 ("Bu durumda asit çözeltisinin diğer ikisinden ayırt edilip edilemeyeceğini nedeniyle yazınız.","Edilebilirdi; asit mavi turnusolü kırmızıya çevirir, diğer ikisi çevirmez.",2,
  "Ayırt edilebileceğini söyleyip gerekçe yazmayan cevap 1 puan.")])
# O14
CIZ["P73"]=kartlar([("K","Levha asit çözeltisine daldırılır."),("L","Levhanın yüzeyi ince bir mum tabakasıyla kaplanır."),("M","Levha yıkanır ve mum temizlenir."),("N","Desen iğneyle kazınır, metal açığa çıkar.")],gen=(5,2.6),w=3.0)
o("surec_siralama","kolay",
"Bir baskı atölyesinde sanatçı, çinko levhanın üzerine ince çizgili bir desen oymak için asitten yararlanıyor. Mum, asitten etkilenmeyen bir maddedir. Atölyede yapılan dört işlem kartlara karışık sırayla yazılmıştır.",
[("Kartları işlem sırasına göre diziniz.","L – N – K – M.",2,
  "Yalnız ilk ve son kartı doğru yerleştiren cevap 1 puan."),
 ("Çinko levhanın yalnız kazınan yerlerde oyulmasının nedenini açıklayınız.","Asit, çinko gibi bazı metallerle tepkimeye girip onları aşındırır. Kazınan yerlerde çinko aside değer; diğer yerleri asitten etkilenmeyen mum örttüğü için orada aşınma olmaz.",3,
  "Asidin çinkoyu aşındırdığını yazıp mumun görevini belirtmeyen cevap 2 puan; yalnız \"mum korur\" diyen cevap 1 puan."),
 ("Levha asit yerine saf suya daldırılsaydı desenin nasıl etkileneceğini nedeniyle yazınız.","Desen oyulmazdı; saf su çinkoyu asit gibi aşındırmaz, levhada yalnız mumun üzerindeki çizgiler kalırdı.",2,
  "\"Oyulmazdı\" deyip nedenini yazmayan cevap 1 puan.")],"P73")
# O15
GEM["P53"]=("""A school laboratory bench seen from slightly above. On the bench, a small glass bottle without any label lies tipped over, and a puddle of clear colorless liquid has spread from it across part of the bench. Neatly arranged at the side of the bench, away from the puddle: a pair of safety goggles, a pair of rubber gloves, a small box of red and blue litmus paper strips, a glass dropper, a roll of paper towels, and a bucket of clean water. No people, no text, no numbers.""",["Laboratuvar tezgâhı"])
o("karar","orta",
"Laboratuvara giren bir öğretmen, fotoğraftaki gibi devrilmiş etiketsiz bir şişe ve masaya yayılmış renksiz bir sıvı görüyor. Sıvının asit, baz ya da su olabileceğini düşünüyor.",
[("Sıvıya müdahale etmeden önce öğretmenin alması gereken iki önlemi yazınız.","Koruyucu gözlük ve eldiven takmalı, öğrencileri masadan uzaklaştırmalı; sıvıya çıplak elle dokunmamalı ve koklamamalıdır.",2,
  "Yalnız bir önlem yazan cevap 1 puan."),
 ("Sıvının türünü fotoğraftaki malzemelerle nasıl belirleyeceğini ve sonuçları nasıl yorumlayacağını yazınız.","Damlalıkla sıvıdan alıp kırmızı ve mavi turnusol kâğıtlarına damlatır. Mavi turnusol kırmızıya dönerse asit, kırmızı turnusol maviye dönerse baz, hiçbiri değişmezse ne asit ne bazdır.",3,
  "Yöntemi yazıp yalnız asit ya da yalnız baz sonucunu yorumlayan cevap 2 puan; yalnız \"turnusol kullanır\" yazan cevap 1 puan."),
 ("Sıvının asit çıkması durumunda masadaki metal eşyaların sıvıdan uzak tutulmasının neden önemli olduğunu açıklayınız.","Asitler bazı metallerle tepkimeye girerek onları aşındırır; metal eşyalar zarar görebilir.",2,
  "\"Zarar verir\" deyip aşındırmadan söz etmeyen cevap 1 puan.")],"P53")
