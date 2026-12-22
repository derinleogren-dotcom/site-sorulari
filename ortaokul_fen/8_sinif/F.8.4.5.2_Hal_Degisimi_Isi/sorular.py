KOD="F.8.4.5.2"; AD="Hâl değiştirmek için gerekli ısının maddenin cinsi ve kütlesiyle ilişkili olduğunu deney yaparak keşfeder."
from ciz import *
# ---- bu kazanıma özgü çizim yardımcıları (tablo, kart, grafik, ağaç, kap/düzenek)
import textwrap, re as _re, numpy as np
import matplotlib.ticker as _mt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, Ellipse
def _w(t,n): return "\n".join(textwrap.fill(s,n,break_long_words=False) if s else "" for s in str(t).split("\n"))
def _vir(s): return _re.sub(r"(\d)\.(\d)",r"\1,\2",str(s))
def _et(v,b): return ("%"+_vir(f"{v:g}")) if b=="%" else _vir(f"{v:g}")+b
def tabw(bas,sat,gen=(6,2.4),gw=None,fs=9,wr=None,baslik="",vurgu=None):
    """Elle çizilen tablo: hücre metinleri sarılır, satır yükseklikleri kendiliğinden ayarlanır."""
    n=len(bas); gw=gw or [1]*n; wr=wr or [max(4,int(gen[0]*12.5*9/fs*g/sum(gw))-2) for g in gw]
    def f(ax):
        ax.axis("off"); X=np.cumsum([0]+[g/sum(gw) for g in gw])
        rows=[[_w(c,wr[j]) for j,c in enumerate(bas)]]+[[_w(_vir(c),wr[j]) for j,c in enumerate(r)] for r in sat]
        hs=[max(c.count("\n")+1 for c in r)+.7 for r in rows]; H=sum(hs); y=1
        for i,r in enumerate(rows):
            h=hs[i]/H*(.9 if baslik else 1)
            for j,c in enumerate(r):
                fc="#dbe8f5" if i==0 else ("#fff9c4" if vurgu and (i-1) in vurgu else "white")
                ax.add_patch(Rectangle((X[j],y-h),X[j+1]-X[j],h,fc=fc,ec="#555",lw=.9,transform=ax.transAxes))
                ax.text((X[j]+X[j+1])/2,y-h/2,c,ha="center",va="center",fontsize=fs,weight="bold" if i==0 else "normal",transform=ax.transAxes)
            y-=h
        if baslik: ax.text(.5,1.0,baslik,ha="center",va="bottom",fontsize=fs+.5,weight="bold",transform=ax.transAxes)
    return (f,gen)
def kartlar(liste,sut=2,gen=(6,3),w=30,baslik="",renk="#e3f2fd",fs=9):
    n=len(liste); sat=(n+sut-1)//sut
    def f(ax):
        ax.set_xlim(0,sut*10); ax.set_ylim(0,sat*4+(1 if baslik else 0)); ax.axis("off")
        for i,(et,t) in enumerate(liste):
            r,c=divmod(i,sut); x=c*10+.3; y=(sat-1-r)*4+.3
            ax.add_patch(FancyBboxPatch((x,y),9.4,3.4,boxstyle="round,pad=0,rounding_size=.4",fc=renk,ec="#455a64",lw=1.2))
            ax.text(x+.85,y+1.7,et,ha="center",va="center",fontsize=10.5,weight="bold",bbox=dict(boxstyle="circle,pad=.3",fc="#fff9c4",ec="#555"))
            ax.text(x+1.8,y+1.7,_w(t,w),ha="left",va="center",fontsize=fs)
        if baslik: ax.text(sut*5,sat*4+.5,baslik,ha="center",va="center",fontsize=10,weight="bold")
    return (f,gen)
def cizgiG(x,ys,etik,xl,yl,baslik="",stil=("-o","-s","-^","-D"),ylim=None,gen=(5.4,3.1),yatay=None,yatay_et="",xt=None):
    def f(ax):
        for y,e,s_ in zip(ys,etik,stil): ax.plot(x,y,s_,label=e,lw=1.6,ms=5)
        ax.set_xticks(xt if xt is not None else x); ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.35)
        ax.tick_params(labelsize=9)
        if ylim: ax.set_ylim(*ylim)
        if yatay is not None:
            ax.axhline(yatay,ls="--",c="#c62828",lw=1.1)
            if yatay_et: ax.text(x[0],yatay,yatay_et,ha="left",va="bottom",fontsize=9,color="#c62828")
        if len(ys)>1: ax.legend(fontsize=9)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False)
        ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        ax.xaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)
def cubukG(kat,deg,yl,baslik="",renk="#5c9bd5",gen=(5.4,3.0),yatay=False,birim="",ylim=None,xl=""):
    def f(ax):
        if yatay:
            ax.barh(kat,deg,color=renk,ec="k"); ax.invert_yaxis(); ax.set_xlabel(yl,fontsize=9.5)
            for i,v in enumerate(deg): ax.text(v+max(deg)*.015,i,_et(v,birim),va="center",fontsize=9)
            ax.set_xlim(0,max(deg)*1.15)
        else:
            ax.bar(kat,deg,color=renk,ec="k"); ax.set_ylabel(yl,fontsize=9.5)
            for i,v in enumerate(deg): ax.text(i,v+max(deg)*.02,_et(v,birim),ha="center",fontsize=9)
            ax.set_ylim(*(ylim or (0,max(deg)*1.18)))
            if xl: ax.set_xlabel(xl,fontsize=9.5)
        ax.tick_params(labelsize=9); ax.spines[["top","right"]].set_visible(False)
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen)
def ciftG(kat,s1,s2,e1,e2,yl,baslik="",gen=(5.6,3.1),renk=("#64b5f6","#ffb74d"),birim="",ust=1.22):
    def f(ax):
        x=np.arange(len(kat)); w=.38; m=max(max(s1),max(s2))
        ax.bar(x-w/2,s1,w,color=renk[0],ec="k",label=e1); ax.bar(x+w/2,s2,w,color=renk[1],ec="k",label=e2)
        for i,(a,b) in enumerate(zip(s1,s2)):
            ax.text(i-w/2,a+m*.02,_et(a,birim),ha="center",fontsize=8.5); ax.text(i+w/2,b+m*.02,_et(b,birim),ha="center",fontsize=8.5)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9); ax.set_ylabel(yl,fontsize=9.5); ax.legend(fontsize=9,loc="upper center",ncol=2)
        ax.set_ylim(0,m*ust); ax.spines[["top","right"]].set_visible(False)
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,gen)
def agac(ifade,gen=(6.2,5.4)):
    """Tanılayıcı dallanmış ağaç: 7 ifade (1 | 2,3 | 4-7), 8 çıkış."""
    def f(ax):
        ax.set_xlim(0,12.6); ax.set_ylim(.1,8.2); ax.axis("off")
        X=[1.75,5.55,9.35]; ys=[[4.1],[6.1,2.1],[7.1,5.1,3.1,1.1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                ax.text(X[lv],y,_w(ifade[k],19),ha="center",va="center",fontsize=8.6,zorder=3,
                        bbox=dict(boxstyle="round,pad=.35",fc="#e3f2fd",ec="#1565c0",lw=1.1))
                ax.text(X[lv]-1.62,y+.62,str(k+1),fontsize=8,weight="bold",color="#1565c0",zorder=4)
                k+=1
                hed=[(X[lv+1]-1.62,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.55,y+.45),(11.55,y-.45)]
                for n_,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.62,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.0,color="#555"),zorder=1)
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.17 if et=="D" else -.17),et,ha="center",va="center",fontsize=8.5,weight="bold",color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.42,ty,str(2*j+n_+1),ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="circle,pad=.22",fc="#fff9c4",ec="#555"))
        ax.text(12.0,8.0,"Çıkış",ha="center",fontsize=8.5,weight="bold")
    return (f,gen)
def akisG(adim,gen=(6,1.9),w=14,fs=9,renk="#e3f2fd"):
    n=len(adim)
    def f(ax):
        W=10/n; ax.set_xlim(0,10); ax.set_ylim(0,1); ax.axis("off")
        for i,a in enumerate(adim):
            x=i*W
            ax.add_patch(FancyBboxPatch((x+.08,.12),W-.55,.76,boxstyle="round,pad=0,rounding_size=.08",fc=renk,ec="#333",lw=1.1))
            ax.text(x+.08+(W-.55)/2,.5,_w(a,w),ha="center",va="center",fontsize=fs)
            if i<n-1: ax.annotate("",(x+W+.06,.5),(x+W-.45,.5),arrowprops=dict(arrowstyle="-|>",lw=1.4))
    return (f,gen)
def beher(ax,x,y,w=1.2,h=1.5,sivi=.6,renk="#bbdefb",et=None,fs=9,kapak=False):
    """Basit cam kap: sol-alt köşe (x,y)."""
    ax.add_patch(Rectangle((x,y),w,h*sivi,fc=renk,ec="none",zorder=1))
    ax.plot([x,x,x+w,x+w],[y+h,y,y,y+h],c="#37474f",lw=1.6,zorder=3)
    if kapak: ax.add_patch(Rectangle((x-.06,y+h),w+.12,.1,fc="#78909c",ec="#37474f",lw=1,zorder=3))
    if et: ax.text(x+w/2,y-.12,et,ha="center",va="top",fontsize=fs)
# ---- ısıtıcı üzerinde kap + termometre düzeneği
SR={"buz":"#bbdefb","naftalin":"#eceff1","parafin":"#fff8e1","alkol":"#e0f7fa","etil alkol":"#e0f7fa","aseton":"#f1f8e9","su":"#bbdefb","zeytinyağı":"#fff59d","gliserin":"#f3e5f5","alkol":"#e0f7fa","süt":"#fafafa","kum":"#f0d9a0"}
def termometre(ax,x,y,h,deger,lo=0,hi=100,adim=10,fs=7.5,yazi=True):
    ax.add_patch(FancyBboxPatch((x-.09,y),.18,h,boxstyle="round,pad=0,rounding_size=.09",fc="white",ec="#455a64",lw=1,zorder=6))
    ax.add_patch(Circle((x,y),.16,fc="#e53935",ec="#455a64",lw=1,zorder=7))
    yy=y+.15+(h-.3)*(deger-lo)/(hi-lo); ax.add_patch(Rectangle((x-.04,y),.08,yy-y,fc="#e53935",ec="none",zorder=7))
    for t in range(lo,hi+1,adim):
        ty=y+.15+(h-.3)*(t-lo)/(hi-lo); ax.plot([x+.09,x+.2],[ty,ty],c="#455a64",lw=.7,zorder=7)
        if yazi: ax.text(x+.23,ty,str(t),fontsize=fs,va="center",zorder=7)
def duzenek(paneller,gen=None,ust="",alt_ek=True,lo=0,hi=100,adim=10,h_t=2.6):
    """panel: et, madde, m (g), ısıtıcı yazısı, termometre değeri (None ise yok), sv (sıvı yüksekliği 0-1)"""
    n=len(paneller)
    def f(ax):
        W=3.1; ax.set_xlim(-.2,n*W); ax.set_ylim(-1.6,(3.45 if any(p.get("t") is not None for p in paneller) else 2.75)+(.75 if ust else 0)); ax.set_aspect("equal"); ax.axis("off")
        for i,p in enumerate(paneller):
            x=i*W+.25; c=SR.get(p.get("madde","su"),"#bbdefb")
            ax.add_patch(Rectangle((x-.1,-.45),2.0,.45,fc="#78909c",ec="#37474f",lw=1.1))
            ax.text(x+.9,-.22,p.get("isitici","özdeş ısıtıcı"),ha="center",va="center",fontsize=7.8,color="white",weight="bold")
            beher(ax,x+.1,0,1.6,2.1,p.get("sv",.55),c)
            kr={"buz":("#e3f2fd","#64b5f6"),"naftalin":("#fafafa","#9e9e9e"),"parafin":("#fff3c4","#c9a227")}.get(p.get("kati_cins","buz"),("#eeeeee","#757575"))
            for j in range(p.get("kati",0)):
                cx=x+.28+(j%3)*.36; cy=.08+(j//3)*.34
                ax.add_patch(Rectangle((cx,cy),.3,.3,fc=kr[0],ec=kr[1],lw=1,zorder=5))
            if p.get("kab"):
                for bx,by in ((.45,.3),(.75,.6),(.5,.85),(.95,.4),(.7,.15)):
                    ax.add_patch(Circle((x+bx,by*2.1*p.get("sv",.55)),.06,fc="white",ec="#1e88e5",lw=.8,zorder=5))
                for bx in (.5,.8):
                    ax.plot([x+bx,x+bx-.08,x+bx+.04],[2.1*p.get("sv",.55)+.15,2.1*p.get("sv",.55)+.45,2.1*p.get("sv",.55)+.75],c="#90a4ae",lw=1.2)
            if p.get("t") is not None:
                termometre(ax,x+1.2,.12,h_t,p["t"],lo,hi,adim,yazi=False)
                ax.text(x+1.88,1.5,f"{p['t']} °C",ha="left",va="center",fontsize=10,weight="bold",color="#b71c1c",bbox=dict(boxstyle="round,pad=.25",fc="#fff8e1",ec="#b71c1c",lw=.9))
                ax.plot([x+1.42,x+1.85],[1.5,1.5],c="#b71c1c",lw=.8,ls=":")
            ax.text(x+.9,2.3 if p.get("t") is None else 3.0,p["et"],ha="center",fontsize=11,weight="bold")
            if alt_ek: ax.text(x+.9,-.6,p.get("alt",f"{p['m']} g {p.get('madde','su')}"),ha="center",va="top",fontsize=8.8)
        if ust: ax.text(n*W/2-.2,(3.45 if any(p.get("t") is not None for p in paneller) else 2.75)+.35,ust,ha="center",fontsize=9)
    return (f,gen or (min(6.2,1.6*n+.4),2.9))

# ===================== TEST =====================
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)
# 1
CIZ["P01"]=duzenek([dict(et="K",m=100,madde="buz",sv=.18,kati=3,alt="100 g buz"),dict(et="L",m=200,madde="buz",sv=.25,kati=6,alt="200 g buz"),dict(et="M",m=300,madde="buz",sv=.32,kati=9,alt="300 g buz")],ust="Buzların hepsi 0 °C'de; buz tamamen eriyince ısıtıcı kapatılıyor.")
q("deney_tasarimi","görselli","kolay",
"Fen kulübündeki Batu, 0 °C'deki buzları özdeş ısıtıcılar üzerindeki üç behere koyuyor. Her beherdeki buzun tamamen erimesi için geçen süreyi ölçecek.\n\n**Batu bu düzenekle hangi sorunun cevabını araştırmaktadır?**",
["Buzun kütlesi, erimesi için gereken ısıyı etkiler mi?","Maddenin cinsi, erimesi için gereken ısıyı etkiler mi?","Isıtıcının gücü, buzun erime süresini etkiler mi?","Buzun ilk sıcaklığı, erime süresini etkiler mi?"],
[None,"Üç beherde de aynı madde (buz) vardır; maddenin cinsi değiştirilmemiştir.",
 "Isıtıcılar özdeştir; ısıtıcının gücü sabit tutulmuştur.",
 "Buzların hepsi 0 °C'dedir; ilk sıcaklık sabit tutulmuştur."],
"Düzenekte K, L ve M beherlerinde sırasıyla 100 g, 200 g ve 300 g buz vardır; değişen tek şey buzun kütlesidir. Maddenin cinsi, ilk sıcaklık ve ısıtıcılar aynı tutulmuştur. Özdeş ısıtıcılar eşit sürede eşit ısı verdiğinden ölçülen süre, buzun erimesi için gereken ısıyı gösterir.","P01")
# 2
CIZ["P02"]=tabw(["Buzun kütlesi (g)","50","100","150","200"],[["Tamamen erime süresi (dk)","2","4","6","8"]],gen=(5.6,1.2),gw=[2.4,.7,.7,.7,.7])
q("deney_yorumlama","tablolu","kolay",
"Selin, 0 °C'deki farklı kütlelerde buzu özdeş ısıtıcılarla ısıtıyor ve her birinin tamamen erimesi için geçen süreyi tabloya yazıyor.\n\n**Selin'in ölçümlerinden çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Buzun kütlesi arttıkça tamamen erimesi için gereken ısı artar.",
 "Buzun kütlesi arttıkça erime sırasındaki sıcaklığı yükselir.",
 "Buzun erimesi için gereken ısı kütlesine bağlı değildir.",
 "Farklı katıları eritmek için farklı miktarda ısı gerekir."],
[None,"Saf maddeler erirken sıcaklık sabit kalır; buz kütlesi ne olursa olsun 0 °C'de erir.",
 "Kütle 50 g'dan 200 g'a çıkınca süre 2 dakikadan 8 dakikaya çıkmıştır; gereken ısı kütleye bağlıdır.",
 "Yargı doğrudur ama deneyde yalnız buz kullanılmıştır; maddenin cinsi sınanmamıştır."],
"Tabloda buzun kütlesi her 50 g arttığında erime süresi 2 dakika artmaktadır. Özdeş ısıtıcılar eşit sürede eşit ısı verdiği için uzun süre, çok ısı demektir. Buna dayanarak kütle arttıkça buzun tamamen erimesi için gereken ısının arttığı söylenebilir; D seçeneği doğru bir bilgidir ama bu deneyin verileriyle desteklenemez.","P02")
# 3
GEM["P03"]=("""One panel, a sunny late-winter afternoon in a snowy school garden. In the centre stands a large snowman (as tall as a child) with a carrot nose, coal eyes and a red scarf. Next to it on the same sunny patch of ground sits a single small snowball the size of a fist, already half melted, with a small puddle of water spreading under it. The snowman shows only slight melting. A girl and a boy look at the small snowball curiously. Bright sun in a blue sky. No text, no numbers.""",[])
q("neden_sonuc","görselli","kolay",
"Okul bahçesinde aynı güneşli yerde duran kardan adamla küçük kar topunu izleyen iki öğrenci, kar topunun çok daha önce erimeye başladığını fark ediyor.\n\n**Kar topunun tamamen erimesinin daha kısa sürmesinin nedeni aşağıdakilerden hangisidir?**",
["Kar topunun kütlesi küçük olduğu için tamamen erimesi için daha az ısı gerekir.",
 "Güneş kar topuna kardan adamdan daha çok ısı verir.",
 "Kar topundaki kar, kardan adamdaki kardan farklı bir maddedir.",
 "Kar topunun erime sıcaklığı kardan adamınkinden düşüktür."],
[None,"İkisi aynı yerde durmaktadır; aradaki fark aldıkları ısıdan değil, kütlelerinden kaynaklanır.",
 "İkisi de kardan, yani aynı maddeden yapılmıştır.",
 "Aynı saf madde, miktarı ne olursa olsun aynı sıcaklıkta erir."],
"Kardan adam ile kar topu aynı maddeden (kar) oluşur ve aynı güneşli yerde durur. Bir maddeyi tamamen eritmek için gereken ısı kütlesine bağlıdır; kütlesi küçük olan kar topu daha az ısıyla tamamen erir. Erime sıcaklığı ise maddenin miktarına bağlı değildir; D seçeneği bu iki kavramı karıştıran öğrenciyi yakalar.","P03")
# 4
CIZ["P04"]=cubukG(["Buz","Parafin","Naftalin","Kalay"],[8,5,3.5,1.5],"Tamamen erime süresi (dk)",birim=" dk",gen=(5.2,3.0),renk="#90caf9")
q("veri_yorumlama","grafikli","orta",
"Bir laboratuvarda eşit kütleli dört saf katı, erime sıcaklıklarına kadar ısıtıldıktan sonra özdeş ısıtıcılarla tamamen eritiliyor. Erime süreleri grafikte gösterilmiştir.\n\n**Grafiğe göre erime sıcaklığındaki bu katıları tamamen eritmek için gereken ısının büyükten küçüğe sıralaması hangisidir?**",
["Buz > Parafin > Naftalin > Kalay","Kalay > Naftalin > Parafin > Buz","Parafin > Buz > Kalay > Naftalin","Buz = Parafin = Naftalin = Kalay"],
[None,"En kısa sürede eriyen katının en çok ısı aldığı sanılmıştır; ilişki ters kurulmuştur.",
 "Buz 8 dakikada, parafin 5 dakikada erimiştir; buz parafinden daha çok ısı gerektirir.",
 "Katıların kütleleri eşittir ama erime süreleri farklıdır; gereken ısılar eşit olamaz."],
"Özdeş ısıtıcılar eşit sürede eşit ısı verdiği için daha uzun sürede eriyen katı daha çok ısı almıştır. Süreler buz 8, parafin 5, naftalin 3,5 ve kalay 1,5 dakikadır. Kütleler eşit olduğuna göre bu fark maddenin cinsinden kaynaklanır: hâl değişimi için gereken ısı maddeden maddeye değişir.","P04")
# 5
q("hata_bulma","bağlam","orta",
"Kerem, \"Erimek için gereken ısı maddenin cinsine bağlıdır.\" yargısını sınamak için erime sıcaklıklarındaki 100 g buzu ve 200 g naftalini özdeş ısıtıcılarla tamamen eritiyor. Naftalinin daha uzun sürede eridiğini görünce \"Naftalini eritmek buzu eritmekten daha çok ısı gerektirir.\" sonucuna varıyor.\n\n**Kerem'in deneyindeki hata aşağıdakilerden hangisidir?**",
["Maddelerin cinsiyle birlikte kütlelerini de değiştirmiştir.",
 "Katıları erime sıcaklıklarından ısıtmaya başlamıştır.",
 "İki katıyı özdeş ısıtıcılarla ısıtmıştır.",
 "Katıların tamamen erime sürelerini ölçmüştür."],
[None,"Katıları erime sıcaklığından başlatmak, yalnız hâl değişimi için harcanan ısının ölçülmesini sağlar.",
 "Özdeş ısıtıcılar eşit sürede eşit ısı verir; bu doğru bir uygulamadır.",
 "Erime süresi, özdeş ısıtıcılarla verilen ısıyı karşılaştırmanın doğru yoludur."],
"Maddenin cinsinin etkisini görmek için yalnız cins değişmeli, kütle aynı tutulmalıdır. Kerem naftalinin kütlesini buzunkinin iki katı almıştır; naftalinin daha uzun sürede erimesi kütlesinin büyük olmasından da kaynaklanabilir. Eşit kütleler kullanılsaydı 100 g naftalin, 100 g buzdan daha kısa sürede eriyecekti.")
# 6

CIZ["P75"]=duzenek([dict(et="K",m=100,madde="buz",sv=.18,kati=3,alt="100 g buz"),dict(et="L",m=200,madde="su",sv=.45,kati=3,alt="100 g buz + 100 g su"),dict(et="M",m=200,madde="buz",sv=.25,kati=6,alt="200 g buz")],ust="Kaplardaki maddelerin hepsi 0 °C'de")
q("karsilastirma","görselli","orta",
"Bir dondurma atölyesinde çalışan Ece, üç beherdeki buzu özdeş ısıtıcılarla aynı anda ısıtmaya başlıyor ve her beherde son buz parçasının eridiği anı not ediyor.\n\n**Beherlerdeki buzun tamamen erime sürelerinin sıralaması hangisidir?**",
["K = L < M","K < L = M","K < L < M","L < K < M"],
[None,"Kaptaki toplam kütleye bakılmıştır; L'deki 100 g madde zaten sudur, erimesi gerekmez.",
 "L'deki suyun da ısı çekip erimeyi geciktirdiği sanılmıştır; buz varken su 0 °C'de kalır ve ısınmaz.",
 "L'deki 0 °C'lik suyun buza ısı verdiği düşünülmüştür; buz ile su aynı sıcaklıktadır, aralarında ısı akışı olmaz."],
"Bir kaptaki buzun tamamen erimesi için gereken ısı, yalnız buzun kütlesine bağlıdır. K'de ve L'de 100 g, M'de 200 g buz vardır. L'deki 0 °C'lik su, buz bitene kadar ısınmadığı için erime süresini değiştirmez. Özdeş ısıtıcılarla K ile L'deki buz aynı sürede, M'deki buz bunun iki katı sürede erir.","P75",kurgu="KG9",islev="Öğrenci buz ve su kütleleri bilgisini yalnız görselden alır.")
# 7
CIZ["P06"]=tabw(["Deneme","Katı","Kütle (g)","Tamamen erime süresi (dk)"],[["1","Buz","100","8"],["2","Buz","200","16"],["3","Naftalin","100","3,5"],["4","Naftalin","200","7"]],gen=(5.4,2.1),gw=[.8,1.1,1,2.1])
q("hipotez_sinama","tablolu","orta",
"Sinan, \"Bir katıyı eritmek için gereken ısı yalnız katının kütlesine bağlıdır; cinsinin önemi yoktur.\" hipotezini sınıyor. Erime sıcaklığındaki katıları özdeş ısıtıcılarla tamamen eritip sonuçları tabloya yazıyor.\n\n**Tablodaki hangi iki deneme Sinan'ın hipotezini çürütmek için yeterlidir?**",
["1 ve 3","1 ve 2","3 ve 4","2 ve 3"],
[None,"1 ve 2'de aynı madde vardır; yalnız kütle değişmiştir, bu çift hipotezle çelişmez.",
 "3 ve 4'te de aynı madde vardır; kütle iki katına çıkınca süre de iki katına çıkmıştır.",
 "2 ve 3'te hem cins hem kütle farklıdır; sürenin farklı olması hangi değişkenden kaynaklandığını göstermez."],
"Hipotezi çürütmek için kütlesi aynı olduğu hâlde farklı miktarda ısı gerektiren iki katı gerekir. 1 ve 3. denemelerde kütle 100 g'dır ama buz 8 dakikada, naftalin 3,5 dakikada erimiştir; fark maddenin cinsinden kaynaklanır. Bu sonuç, gereken ısının yalnız kütleye bağlı olmadığını gösterir.","P06",sira=True,dogru="1 ve 3")
# 8
q("varsayim","bağlam","kolay",
"Tuğba Hanım, buzdolabının dondurucusuna koyduğu 200 g suyun yaklaşık 2 saatte tamamen donduğunu biliyor. Misafirleri için dondurucuya aynı sıcaklıkta 400 g su koyuyor.\n\n**Dondurucu aynı biçimde çalışırsa 400 g suyun tamamen donması için ne beklenir?**",
["Daha uzun sürer; çünkü kütle arttıkça donma sırasında suyun vermesi gereken ısı artar.",
 "Daha kısa sürer; çünkü çok su soğuğu daha iyi tutar.",
 "Aynı sürer; çünkü suyun donma sıcaklığı miktarına bağlı değildir.",
 "Aynı sürer; çünkü dondurucunun sıcaklığı değişmemiştir."],
[None,"Çok suyun soğuğu tutması donmayı hızlandırmaz; daha çok ısının uzaklaştırılması gerekir.",
 "Donma sıcaklığının aynı kalması doğrudur ama tamamen donmak için verilmesi gereken ısı kütleyle artar.",
 "Dondurucu her saat aynı miktarda ısı uzaklaştırır; daha çok ısı gerektiği için süre uzar."],
"Su donarken ısı verir; tamamen donması için vermesi gereken ısı kütlesine bağlıdır. 400 g su, 200 g suyun iki katı kütlededir ve donarken iki kat ısı vermelidir. Dondurucu her saat aynı miktarda ısı uzaklaştırdığı için donma süresi uzar.")
# 9
def _merdiven():
    def f(ax):
        ax.set_xlim(-.3,10.3); ax.set_ylim(-.9,5.2); ax.set_aspect("equal"); ax.axis("off")
        xs=[0]; ys=[0]
        for i in range(3): xs+= [xs[-1]+.7,xs[-1]+.7]; ys+=[ys[-1],ys[-1]+.6]
        xs+=[xs[-1]+3.2]; ys+=[ys[-1]]
        L=xs[-1]
        for i in range(3): xs+= [xs[-1],xs[-1]+.7]; ys+=[ys[-1]+.6,ys[-1]+.6]
        ax.fill_between(xs,ys,-.05,step=None,color="#d7ccc8"); ax.plot(xs,ys,c="#5d4037",lw=2)
        ax.annotate("",xy=(L,ys[6]+.45),xytext=(xs[6],ys[6]+.45),arrowprops=dict(arrowstyle="<->",color="#c62828",lw=1.6))
        ax.text((xs[6]+L)/2,ys[6]+.6,"sahanlık",ha="center",fontsize=10,color="#c62828",weight="bold")
        ax.text(.9,-.45,"basamaklar",ha="center",va="top",fontsize=9.5); ax.text(L+1.1,-.45,"basamaklar",ha="center",va="top",fontsize=9.5)
        ax.add_patch(Circle((1.6,ys[4]+.95),.14,fc="#ffcc80",ec="#5d4037")); ax.plot([1.6,1.6],[ys[4]+.8,ys[4]+.35],c="#5d4037",lw=2)
        ax.plot([1.45,1.6,1.75],[ys[4]+.02,ys[4]+.35,ys[4]+.02],c="#5d4037",lw=2)
        ax.annotate("",xy=(9.8,4.6),xytext=(9.8,0),arrowprops=dict(arrowstyle="->",color="#37474f",lw=1.3)); ax.text(9.95,2.3,"yükseklik",rotation=90,va="center",fontsize=9)
    return (f,(5.8,3.0))
CIZ["P07"]=_merdiven()
q("model_benzetme","görselli","zor",
"Fen öğretmeni Oya Hanım, bir buz parçasının ısıtılıp önce eridiğini, sonra suyun ısındığını anlatmak için arada geniş bir sahanlık bulunan bir merdiven çiziyor. Merdivende çıkılan yükseklik maddenin sıcaklığını, yürünen yol ise maddeye verilen ısıyı temsil ediyor.\n\n**Bu modelde sahanlığın uzunluğu aşağıdakilerden hangisini temsil eder?**",
["Maddenin hâl değiştirmesi için gereken ısıyı","Maddenin erime sıcaklığını","Isıtıcının verdiği ısının hızını","Maddenin ilk sıcaklığını"],
[None,"Erime sıcaklığı, sahanlığın bulunduğu yüksekliktir; uzunluğu değildir.",
 "Isıtıcının hızı, öğrencinin yürüme hızına benzer; sahanlığın uzunluğuyla ilgili değildir.",
 "İlk sıcaklık, merdivenin başladığı yüksekliktir."],
"Modelde basamaklarda yürüdükçe yükseklik artar; bu, ısı alan maddenin sıcaklığının artmasına karşılık gelir. Sahanlıkta yol alınır ama yükseklik değişmez; hâl değişimi sırasında da madde ısı alır ama sıcaklığı sabit kalır. Sahanlığın uzunluğu, hâl değişiminin tamamlanması için gereken ısıyı temsil eder ve bu ısı maddenin cinsine ve kütlesine göre değişir.","P07")
# 10
q("gorus_degerlendirme","bağlam","orta",
"Hâl değişimi konusunu tartışan üç öğrenci şu görüşleri ileri sürüyor:\nCan: \"Buz erirken sıcaklığı değişmediğine göre ısı almaz.\"\nDeniz: \"200 g buzu tamamen eritmek için 100 g buzu eritmekten daha çok ısı gerekir.\"\nEfe: \"Eşit kütleli buz ve naftalini erime sıcaklıklarında tamamen eritmek için gereken ısılar farklıdır.\"\n\n**Hangi öğrencilerin görüşü doğrudur?**",
["Deniz ve Efe","Yalnız Deniz","Can ve Efe","Can ve Deniz"],
[None,"Efe'nin görüşü de doğrudur; hâl değişimi için gereken ısı maddenin cinsine bağlıdır.",
 "Can'ın görüşü yanlıştır; buz erirken ısı alır, aldığı ısı erime için kullanıldığından sıcaklık değişmez.",
 "Can, sıcaklığın sabit kalmasını ısı alınmaması sanmıştır; erime sırasında buz sürekli ısı alır."],
"Buz erirken sürekli ısı alır; bu ısı hâl değişimi için kullanıldığından sıcaklık 0 °C'de sabit kalır, bu yüzden Can yanılmaktadır. Aynı maddenin kütlesi arttıkça tamamen erimesi için gereken ısı da artar; Deniz haklıdır. Eşit kütleli farklı maddeleri eritmek için gereken ısılar farklıdır; Efe de haklıdır.")
# 11
q("onculu","öncüllü","kolay",
"Hâl değişimi konusunu çalışan Melis, defterine şu bilgileri yazıyor:\n\nI. Saf bir madde erirken sıcaklığı sabit kalır.\nII. Eşit kütleli farklı katıları tamamen eritmek için eşit ısı gerekir.\nIII. Kaynayan suyun kütlesi arttıkça tamamı buharlaşıncaya kadar gereken ısı artar.\n\n**Melis'in yazdığı bilgilerden hangileri doğrudur?**",
ONC,
["III de doğrudur; daha çok su buharlaşırken daha çok ısı alır.",
 "II yanlıştır; hâl değişimi için gereken ısı maddenin cinsine bağlıdır.",None,
 "I doğrudur; saf maddeler hâl değiştirirken sıcaklıkları sabit kalır. II ise yanlıştır."],
"Saf bir madde erirken aldığı ısı hâl değişimi için kullanılır ve sıcaklığı sabit kalır (I). Eşit kütleli buz ile naftalini eritmek için farklı miktarda ısı gerekir; gereken ısı maddenin cinsine bağlıdır (II yanlış). Kaynayan suyun kütlesi büyüdükçe tamamen buharlaşması için gereken ısı da artar (III).",sira=True,dogru="I ve III")
# 12
q("olumsuz_kok","bağlam","kolay",
"Tolga, \"Buzun kütlesi, tamamen erimesi için gereken ısıyı etkiler mi?\" sorusunu araştırmak için 0 °C'deki buzları özdeş ısıtıcılarla eritecek.\n\n**Tolga'nın deneyinde aşağıdakilerden hangisini sabit tutmasına <u>gerek yoktur</u>?**",
["Buzun kütlesini","Isıtıcıların gücünü","Buzun ilk sıcaklığını","Isıtılan maddenin cinsini"],
[None,"Isıtıcıların gücü farklı olursa buzlar eşit sürede farklı ısı alır; güç sabit tutulmalıdır.",
 "Buzlardan biri 0 °C'nin altında olursa önce ısınması gerekir; ilk sıcaklık eşit tutulmalıdır.",
 "Farklı maddeler kullanılırsa süre farkı cinsten de kaynaklanabilir; madde sabit tutulmalıdır."],
"Tolga'nın araştırdığı değişken buzun kütlesidir; bağımsız değişken olduğu için bilerek değiştirilir. Isıtıcıların gücü, buzun ilk sıcaklığı ve maddenin cinsi sonucu etkileyebileceği için sabit tutulması gereken kontrol değişkenleridir. Kütle sabit tutulsaydı araştırılan etki görülemezdi.")
# 13
CIZ["P08"]=duzenek([dict(et="K",m=100,madde="buz",sv=.18,kati=3,isitici="500 W",alt="100 g buz"),dict(et="L",m=100,madde="naftalin",sv=.18,kati=3,kati_cins="naftalin",isitici="500 W",alt="100 g naftalin"),
                    dict(et="M",m=200,madde="naftalin",sv=.25,kati=6,kati_cins="naftalin",isitici="500 W",alt="200 g naftalin"),dict(et="N",m=100,madde="buz",sv=.18,kati=3,isitici="1000 W",alt="100 g buz")],gen=(6.0,2.6),ust="Katıların hepsi erime sıcaklığında")
q("deney_tasarimi","görselli","orta",
"Kimya öğretmeni İpek Hanım, erime sıcaklıklarındaki katılarla dört düzenek hazırlıyor. Isıtıcıların güçleri altlarında yazmaktadır.\n\n**Erimek için gereken ısının kütleye bağlı olduğunu göstermek için hangi iki düzenek karşılaştırılmalıdır?**",
["L ve M","K ve L","K ve M","K ve N"],
[None,"K ve L'de kütleler eşit, maddeler farklıdır; bu çift maddenin cinsinin etkisini gösterir.",
 "K ve M'de hem madde hem kütle farklıdır; iki değişken birlikte değişmiştir.",
 "K ve N'de madde ve kütle aynıdır; değişen ısıtıcının gücüdür."],
"Kütlenin etkisini görmek için madde ve ısıtıcı aynı kalmalı, yalnız kütle değişmelidir. L'de 100 g, M'de 200 g naftalin vardır ve ikisi de 500 W'lık ısıtıcıdadır. K-L çifti maddenin cinsinin etkisini, K-N çifti ise ısıtıcının gücünün etkisini göstermek için kullanılabilir.","P08")
# 14
CIZ["P09"]=cizgiG([100,200,300,400],[[2,4,6,8],[1,2,3,4]],["X katısı","Y katısı"],"Kütle (g)","Tamamen erime süresi (dk)",ylim=(0,9),gen=(5.0,3.0))
q("veri_yorumlama","grafikli","zor",
"Gizem, erime sıcaklıklarındaki X ve Y katılarından farklı kütlelerde örnekleri özdeş ısıtıcılarla tamamen eritiyor. Her örneğin erime süresini grafiğe geçiriyor.\n\n**Grafiğe göre 200 g X katısını tamamen eritmek için gereken ısıyla kaç gram Y katısı tamamen eritilebilir?**",
['100','200','300','400'],
['İlişki ters kurulmuştur; Y daha az ısıyla eridiği için aynı ısıyla daha çok Y eritilir.',
 "Kütleler eşit alınmıştır; 200 g Y, 200 g X'in yarısı kadar sürede erir.",
 "300 g Y 3 dakikada erir; 200 g X'in erime süresi 4 dakikadır.",
 None],
"Grafikte 200 g X katısı 4 dakikada tamamen erimektedir. Y çizgisinde 4 dakikaya karşılık gelen kütle 400 g'dır. Özdeş ısıtıcılar eşit sürede eşit ısı verdiği için 200 g X'i eritmek için gereken ısıyla 400 g Y eritilebilir; bu da eşit kütleli Y'yi eritmek için daha az ısı gerektiğini gösterir.","P09",sira=True,dogru="400")
# 15
CIZ["P10"]=sm_kart([("K","Piste dökülen suyun kütlesi:\n40 000 kg"),("L","1 kg suyun donarken\nçevreye verdiği ısı"),("M","1 kg suyun sıcaklığı 1 °C\ndüşerken verdiği ısı"),("N","Suyun donma sıcaklığı:\n0 °C")],gen=(6,2.5))
T.append(dict(tip="karar_tercih",kalip="görselli",z="orta",g="P10",kurgu="KG9",
 k="Buz pateni pistini hazırlayan mühendis Dilara, piste 0 °C'de su döküyor. Suyun tamamı donuyor ve buzun sıcaklığı 0 °C'de kalıyor. Dilara, soğutma sisteminin bu sudan ne kadar ısı çektiğini bulmak için bilgi kartlarına bakıyor.\n\n**Dilara'nın bu ısıyı hesaplaması için hangi kartlar yeterli ve gereklidir?**",
 s=["K ve L",
 "K ve M",
 "L ve N",
 "K, L ve M"],
 cel=[None,
 "M kartı sıcaklığın düştüğü durumlarda işe yarar; donarken suyun sıcaklığı 0 °C'de sabit kalmıştır.",
 "Suyun kütlesi hesaba katılmamıştır; aynı sıcaklıkta donan çok su, az sudan daha çok ısı verir.",
 "M kartı fazladan alınmıştır; su başta da sonda da 0 °C'de olduğu için sıcaklık değişimi yoktur."],
 coz="Su 0 °C'de donmuş ve sıcaklığı değişmemiştir; çekilen ısının tamamı hâl değişiminde verilmiştir. Bu ısı maddenin cinsine ve kütlesine bağlıdır. Cinsle ilgili bilgi 1 kg suyun donarken verdiği ısıdır (L), kütle ise K kartındadır; ikisi çarpılınca sonuç bulunur. Sıcaklık değişmediği için M, durum zaten metinde verildiği için N gerekmez.",
 islev="Öğrenci kartlarda hangi bilgilerin bulunduğunu yalnız görselden alır."))
# 16
CIZ["P11"]=agac(["Saf madde erirken sıcaklığı sabit kalır.",
 "     ?     ",
 "Su donarken ısı alır.",
 "Kaynayan su ısı almaz.",
 "Eşit kütleli farklı katıları eritmek için gereken ısılar farklıdır.",
 "Kaynama sırasında sıcaklık sürekli artar.",
 "Buharlaşma sırasında madde ısı verir."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P11",kurgu="KG9",
 k="Buz müzesinin girişindeki ağaçta 2. ifadenin levhası kırılmış. Yeni levhayı yazacak görevli, hatasız ilerleyenlerin eskisi gibi 2. çıkıştan salona girmesini sağlayacak.\n\n**Görevli kırılan levhaya hangi ifadeyi yazmalıdır?**",
 s=["200 g buzu eritmek, 100 g buzu eritmekten çok ısı gerektirir.",
 "Eriyen buza verilen ısı, buzun sıcaklığını yükseltir.",
 "Eşit kütledeki bütün katılar eşit ısıyla erir.",
 "Su buharı yoğuşurken çevresinden ısı alır."],
 cel=[None,
 "Erime sırasında sıcaklık sabit kalır; yanlış ifadede Y denir ve yol 5. ifadeye sapar.",
 "Erimek için gereken ısı maddenin cinsine de bağlıdır; ifade yanlış olduğundan 2. çıkışın yolu kapanır.",
 "Yoğuşan buhar çevresine ısı verir; yanlış olan bu ifade ziyaretçiyi Y okuna yöneltir."],
 coz="2. çıkışa D, D, Y yoluyla ulaşılır. Saf madde erirken sıcaklığı sabit kalır (D) ve kaynayan su ısı aldığı için 4. ifade yanlıştır (Y). Kırılan levhadaki ifadeye D denmesi gerekir, yani ifade doğru olmalıdır. Kütle arttıkça erimek için gereken ısı da artar; 200 g buz daha çok ısı gerektirir.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))
# 17
GEM["P12"]=("""One panel, a family picnic in a sunny park on a hot summer day. An open blue picnic cooler bag stands on the grass. Inside it, clearly visible, lies one large plastic water bottle completely frozen into a solid block of ice (frosty, white), surrounded by canned drinks. Next to the cooler, on a plastic plate in the sun, a small pile of ordinary ice cubes has almost entirely melted into a puddle of water. A father and a daughter sit on a picnic blanket nearby. No text, no numbers, no brand logos.""",[])
q("neden_sonuc","görselli","orta",
"Hasan Bey ailesiyle pikniğe giderken soğutucu çantaya dondurucuda bütünüyle buza dönüşmüş büyük bir su şişesi koyuyor. Kızı ise birkaç buz küpünü tabağa alıyor. Öğleden sonra durum resimdeki gibi görünüyor.\n\n**Şişedeki buzun buz küplerinden çok daha uzun sürede erimesinin temel nedeni aşağıdakilerden hangisidir?**",
["Şişedeki buzun kütlesi büyük olduğu için tamamen erimesi için çok daha fazla ısı gerekir.",
 "Şişedeki buzun erime sıcaklığı buz küplerininkinden yüksektir.",
 "Şişedeki buz, buz küplerinden farklı bir maddedir.",
 "Şişedeki buz eridikçe sıcaklığı düştüğü için erimesi yavaşlar."],
[None,"Aynı saf madde, miktarı ne olursa olsun aynı sıcaklıkta erir.",
 "İkisi de donmuş sudur; maddenin cinsi aynıdır.",
 "Buz erirken sıcaklığı düşmez, 0 °C'de sabit kalır."],
"Şişedeki buz ile buz küpleri aynı maddedir (donmuş su) ve ikisi de 0 °C'de erir. Bir maddenin tamamen erimesi için gereken ısı kütlesiyle artar; büyük şişedeki buzun kütlesi birkaç buz küpününkinden çok büyüktür. Bu yüzden şişedeki buz, eriyene kadar çevresinden çok daha fazla ısı almak zorundadır ve içecekleri uzun süre soğuk tutar.","P12")
# 18
CIZ["P13"]=tabw(["Soğutucu paket","Erime sıcaklığı (°C)","1 g'ını eritmek için gereken ısı (J)"],[["K","2","120"],["L","3","330"],["M","2","210"],["N","3","180"]],gen=(5.8,2.1),gw=[1.4,1.6,2.6])
q("karar_tercih","tablolu","orta",
"İlaç taşıyan bir firma, aşıları yol boyunca soğuk tutacak soğutucu paket seçiyor. Paketler dondurulup taşıma kutusuna konacak; eridikçe çevredeki ısıyı alacaklar. Firmanın elindeki eşit kütleli paketlerin bilgileri tablodadır.\n\n**Aşıları en uzun süre soğuk tutacak paket hangisidir?**",
["K","L","M","N"],
["K'yi eritmek için en az ısı gerekir; en kısa sürede erir ve en az ısıyı alır.",None,
 "M'nin 1 g'ını eritmek için 210 J gerekir; L'ninkinden azdır.",
 "N'nin erime sıcaklığı L'ninkiyle aynıdır ama eritmek için gereken ısı daha azdır."],
"Paketlerin kütleleri eşit, erime sıcaklıkları birbirine yakındır; asıl fark, eritmek için gereken ısıdadır. L paketinin 1 g'ını eritmek için 330 J gerekir; bu, tablodaki en büyük değerdir. L eriyene kadar çevreden en çok ısıyı alacağı için aşıları en uzun süre soğuk tutar.","P13",sira=True,dogru="L",kurgu="KG8",islev="Öğrenci paketlerin erime özellikleri bilgisini yalnız görselden alır.")
# 19
CIZ["P14"]=cubukG(["100 g buz","200 g buz"],[4,8],"Tamamen erime süresi (dk)",birim=" dk",gen=(4.2,2.8),renk="#90caf9")
q("varsayim","grafikli","zor",
"Zeynep, 0 °C'deki 100 g ve 200 g buzu aynı ısıtıcıyla ayrı ayrı eritiyor ve erime sürelerini grafiğe geçiriyor.\n\n**Zeynep 0 °C'deki 300 g buzu gücü bu ısıtıcının üç katı olan bir ısıtıcıyla eritseydi buzun tamamen erimesi kaç dakika sürerdi?**",
['2','4','8','12'],
['Isıtıcının gücü hesaba katılmış, kütlenin üç katına çıktığı gözden kaçırılmıştır.',
 None,
 '300 g buz, 200 g buzdan daha çok ısı ister ama ısıtıcı da üç kat güçlüdür.',
 'Kütlenin etkisi hesaba katılmış, ısıtıcının gücü gözden kaçırılmıştır.'],
"Grafiğe göre bu ısıtıcı 100 g buzu 4 dakikada eritmektedir. 300 g buzu eritmek için üç kat ısı gerekir; aynı ısıtıcıyla bu 12 dakika sürerdi. Isıtıcının gücü üç katına çıkınca her dakika üç kat ısı verir ve süre yine 4 dakikaya iner.","P14",sira=True,dogru="4")
# 20
CIZ["P15"]=tabw(["Metal","Erime sıcaklığı (°C)","1 g'ını eritmek için gereken ısı (J)"],[["Kurşun","327","23"],["Bakır","1085","205"],["Alüminyum","660","397"],["Altın","1064","64"]],gen=(5.8,2.1),gw=[1.3,1.6,2.6])
q("karsilastirma","tablolu","orta",
"Bir metal geri dönüşüm tesisinde mühendis Koray Bey, erime sıcaklıklarına kadar ısıtılmış eşit kütleli dört metali eritme fırınında tamamen eritecek. Metallerin bilgileri tabloda verilmiştir.\n\n**Erime sıcaklığındaki bu metallerden hangisini tamamen eritmek için en çok ısı gerekir?**",
['Kurşun','Altın','Bakır','Alüminyum'],
["Kurşun, 1 g'ı yalnız 23 J ile eridiği için en az ısıyı gerektirir.",
 "Altının erime sıcaklığı yüksektir ama 1 g'ını eritmek için gereken ısı küçüktür.",
 "Bakırın erime sıcaklığı en yüksektir ama 1 g'ını eritmek için gereken ısı alüminyumunkinden azdır.",
 None],
"Metaller zaten erime sıcaklığındadır; bu yüzden gereken ısıyı erime sıcaklığı değil, maddenin hâl değiştirmek için gereken ısısı belirler. Kütleler eşit olduğuna göre 1 g'ını eritmek için en çok ısı gereken alüminyum (397 J) tamamen erimek için en çok ısıyı ister. Bakırı ya da altını seçen öğrenci, erime sıcaklığı yüksek olan metali eritmenin daha çok ısı gerektirdiğini sanmıştır.","P15",sira=True,dogru="Alüminyum")
# 21
CIZ["P16"]=tabw(["Isıtma süresi (dk)","0","2","4","6","8","10"],[["Termometrenin gösterdiği (°C)","0","0","0","0","6","12"],["Kaptaki durum","buz + su","buz + su","buz + su","yalnız su","yalnız su","yalnız su"]],gen=(6.0,1.6),gw=[2.4,.8,.8,.8,.8,.8,.8],fs=8.5)
q("deney_yorumlama","tablolu","kolay",
"Hande, bir beherdeki buz-su karışımını ısıtıcıyla ısıtırken her 2 dakikada bir sıcaklığı ölçüyor ve kaptaki durumu not ediyor.\n\n**Hande'nin tablosundan çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Buz erirken karışım ısı aldığı hâlde sıcaklığı sabit kalmıştır.",
 "Buz erirken karışım ısı almadığı için sıcaklığı değişmemiştir.",
 "Buz eridikçe karışımın sıcaklığı düzenli olarak artmıştır.",
 "Buzun tamamı eridikten sonra suyun sıcaklığı sabit kalmıştır."],
[None,"Isıtıcı sürekli çalışmıştır; karışım bu sürede de ısı almış, ısı buzun erimesi için kullanılmıştır.",
 "İlk 6 dakikada termometre 0 °C'de kalmıştır; erime sırasında sıcaklık artmamıştır.",
 "Buz bittikten sonra sıcaklık 0 °C'den 12 °C'ye çıkmıştır; sabit kalmamıştır."],
"Tabloya göre kapta buz bulunduğu ilk 6 dakika boyunca termometre 0 °C'yi göstermiştir. Isıtıcı bu sürede de çalıştığı için karışım ısı almıştır; alınan ısı buzun erimesi için kullanılmıştır. Buz tamamen eridikten sonra aynı ısı suyun sıcaklığını artırmaya başlamıştır.","P16")
# 22
q("surec_siralama","bağlam","kolay",
"Okul laboratuvarında öğrenciler eşit kütleli buz ve naftalinin erimesi için gereken ısıyı karşılaştıracak. Öğretmenin tahtaya yazdığı adımlar karışık verilmiştir:\nI. Isıtıcıları aynı anda çalıştırıp kronometreyi başlatmak\nII. Terazi ile iki behere eşit kütlede buz ve naftalin koymak\nIII. Katıları erime sıcaklıklarına kadar getirip termometreyle kontrol etmek\nIV. Her katı tamamen eridiğinde geçen süreyi kaydetmek\n\n**Deneyin doğru sıralaması aşağıdakilerden hangisidir?**",
["II, III, I, IV","III, II, I, IV","II, I, III, IV","I, II, III, IV"],
[None,"Katılar behere konmadan sıcaklıkları kontrol edilemez; önce kütleler ölçülmelidir.",
 "Kronometre başladıktan sonra katılar erime sıcaklığına getirilirse ölçülen süre ısınmayı da içerir.",
 "Isıtıcılar katılar konmadan çalıştırılmıştır."],
"Önce katılar terazi ile eşit kütlede tartılıp behere konur (II), ardından erime sıcaklıklarına getirildikleri kontrol edilir (III). Isıtıcılar ve kronometre aynı anda başlatılır (I), her katı tamamen eridiğinde süre kaydedilir (IV). Katıların erime sıcaklığından başlatılması, ölçülen sürenin yalnız hâl değişimi için harcanan ısıyı göstermesini sağlar.")
# 23
GEM["P17"]=("""One panel, a home kitchen, side view. A large steel pot of water is boiling vigorously on a gas stove; big bubbles and lots of steam rise from it. A teenage boy turns the stove knob all the way to the maximum, and the blue gas flame under the pot is very large. He holds a bag of dry pasta in his other hand and looks pleased, as if he believes he is making the water hotter. A wall clock in the background. No thermometer, no text, no numbers.""",[])
q("hata_bulma","görselli","orta",
"Makarna pişirecek olan Arda, tenceredeki su kaynamaya başlayınca ocağın düğmesini sonuna kadar çeviriyor. \"Alev büyüyünce su 100 °C'nin üstüne çıkar, makarna daha çabuk pişer.\" diye düşünüyor.\n\n**Arda'nın düşüncesindeki hata aşağıdakilerden hangisidir?**",
["Kaynayan suyun sıcaklığı sabit kalır; büyük alev yalnız buharlaşmayı hızlandırır.",
 "Büyük alev suya daha az ısı verir; bu yüzden su soğur.",
 "Kaynama sırasında su ısı almaz; alevin büyüklüğü suyu etkilemez.",
 "Suyun kaynama sıcaklığı alev büyüdükçe düşer."],
[None,"Büyük alev birim zamanda daha çok ısı verir; su soğumaz.",
 "Kaynayan su sürekli ısı alır; aldığı ısı suyun buharlaşması için kullanılır.",
 "Kaynama sıcaklığı alevin büyüklüğüne bağlı değildir."],
"Saf bir madde kaynarken aldığı ısı hâl değişimi için kullanılır ve sıcaklığı sabit kalır. Ocağı sonuna kadar açmak suya her dakika daha çok ısı verir ama bu ısı suyu 100 °C'nin üstüne çıkarmaz, yalnız daha çok suyun buharlaşmasını sağlar. Bu nedenle makarna daha çabuk pişmez, yalnız tencerede su daha çabuk azalır.","P17")
# 24
CIZ["P18"]=cubukG(["K katısı","L katısı"],[6,3],"Tamamen erime süresi (dk)",birim=" dk",gen=(4.2,2.8),renk="#ce93d8")
q("olumsuz_kok","grafikli","zor",
"Eşit kütleli K ve L katıları erime sıcaklıklarına getirildikten sonra özdeş ısıtıcılarla tamamen eritiliyor. Erime süreleri grafikte gösterilmiştir.\n\n**Grafikteki verilerle aşağıdaki yargılardan hangisine <u>ulaşılamaz</u>?**",
["K'nin erime sıcaklığı L'ninkinden yüksektir.",
 "Eşit kütleli K'yi tamamen eritmek için L'yi eritmekten daha çok ısı gerekir.",
 "K ve L katıları farklı maddelerden oluşmaktadır.",
 "K'nin kütlesi iki katına çıkarılırsa tamamen erimesi daha uzun sürer."],
[None,"K 6 dakikada, L 3 dakikada erimiştir; eşit kütlede K daha çok ısı gerektirir.",
 "Eşit kütleli iki katıyı eritmek için gereken ısılar farklı olduğuna göre farklı maddelerdir.",
 "Kütle artınca tamamen erimek için gereken ısı artar; bu yargıya ulaşılabilir."],
"Grafik yalnız erime sıcaklığındaki katıların tamamen erimesi için geçen süreleri gösterir; bu süreler gereken ısıyı karşılaştırmayı sağlar. K'yi eritmek daha çok ısı gerektirdiği için K ve L'nin farklı maddeler olduğu söylenebilir. Ancak katıların erime sıcaklıkları grafikte yoktur; erime sıcaklığı yüksek olan maddeyi eritmenin daha çok ısı gerektireceği düşüncesi de yanlıştır.","P18")
# 25
GEM["P19"]=("""One panel, a home kitchen, side view. On a stove, two identical gas burners have identical blue flames of the same size. On the left burner stands a small Turkish coffee pot (cezve) with a little boiling water; on the right burner stands a large steel pot full of boiling water. Both are boiling with bubbles and steam. The pots are drawn slightly cut-away so the water amounts are clearly visible: the cezve holds very little water, the large pot holds a lot. A boy and a girl stand behind the stove, the boy pointing at the cezve, the girl pointing at the large pot, both talking. No text, no numbers.""",[])
q("gorus_degerlendirme","görselli","orta",
"Annesinin ocakta kaynattığı sularla ilgili Kerem ve Lale tahminde bulunuyor. İki kaptaki su da kaynamaktadır ve ocaklar aynı biçimde yanmaya devam edecektir.\nKerem: \"Cezvedeki suyun tamamı tenceredekinden önce buharlaşıp biter.\"\nLale: \"Tenceredeki su daha çok olduğu için sıcaklığı cezvedekinden yüksektir.\"\n\n**Resimdeki duruma göre öğrencilerin tahminleri için ne söylenebilir?**",
["Yalnız Kerem'in tahmini doğrudur.","Yalnız Lale'nin tahmini doğrudur.","İkisinin tahmini de doğrudur.","İkisinin tahmini de yanlıştır."],
[None,"Lale'nin tahmini yanlıştır; kaynayan suyun sıcaklığı miktarına bağlı değildir.",
 "Kerem haklıdır ama Lale'nin tahmini yanlıştır; iki kaptaki kaynayan suyun sıcaklığı aynıdır.",
 "Kerem'in tahmini doğrudur; cezvedeki az suyu tamamen buharlaştırmak için daha az ısı gerekir."],
"İki kap özdeş alevlerle ısıtıldığı için eşit sürede eşit ısı alır. Cezvedeki suyun kütlesi küçük olduğundan tamamen buharlaşması için gereken ısı daha azdır ve önce biter; Kerem haklıdır. Kaynayan saf suyun sıcaklığı miktarına bağlı olmadan sabit kalır; iki kaptaki suyun sıcaklığı aynıdır, Lale yanılmaktadır.","P19",sira=True,dogru="Yalnız Kerem'in tahmini doğrudur.")
# 26
CIZ["P20"]=tabw(["Sıvı (100 g)","Kaynama sıcaklığı (°C)","Tamamen buharlaşma süresi (dk)"],[["Su","100","45"],["Etil alkol","78","17"],["Aseton","56","10"]],gen=(5.4,1.8),gw=[1.3,1.7,2.4],fs=10)
q("veri_yorumlama","tablolu","orta",
"Bir laboratuvarda eşit kütleli üç sıvı kaynama sıcaklıklarına getirildikten sonra özdeş ısıtıcılarla ısıtılmaya devam ediliyor ve sıvıların tamamının buharlaşma süreleri ölçülüyor.\n\n**Tablodaki verilerle ilgili aşağıdaki yargılardan hangisi doğrudur?**",
["Eşit kütleli bu sıvıları kaynama sıcaklığında tamamen buharlaştırmak için gereken ısılar farklıdır.",
 "Kaynama sıcaklığı yüksek olan sıvının kaynarken sıcaklığı daha hızlı artar.",
 "Sıvıların tamamını buharlaştırmak için gereken ısılar kütleleri eşit olduğundan eşittir.",
 "Aseton en kısa sürede buharlaştığı için en çok ısıyı almıştır."],
[None,"Saf sıvılar kaynarken sıcaklıkları sabit kalır; kaynama sırasında sıcaklık artmaz.",
 "Kütleler eşittir ama süreler farklıdır; gereken ısıyı maddenin cinsi de belirler.",
 "Özdeş ısıtıcılarla en kısa süre, en az ısı demektir."],
"Sıvılar kaynama sıcaklığından başlatılmış ve özdeş ısıtıcılarla ısıtılmıştır; buharlaşma süreleri gereken ısıyı gösterir. Eşit kütleli su 45, etil alkol 17, aseton 10 dakikada tamamen buharlaşmıştır. Kütleler aynı olduğu hâlde süreler farklıdır; bu, buharlaşma için gereken ısının maddenin cinsine bağlı olduğunu gösterir.","P20")
# 27
CIZ["P21"]=cubukG(["100 g X","200 g X","100 g Y"],[3,6,5],"Tamamen erime süresi (dk)",birim=" dk",gen=(4.8,2.9),renk="#a5d6a7")
q("onculu","öncüllü","zor",
"Gökhan, erime sıcaklıklarındaki X ve Y katılarından aldığı örnekleri özdeş ısıtıcılarla tamamen eritiyor ve erime sürelerini grafiğe geçiriyor.\n\nI. Eşit kütleli Y'yi tamamen eritmek için X'i eritmekten daha çok ısı gerekir.\nII. 200 g X'i tamamen eritmek için gereken ısı, 100 g Y'yi eritmek için gereken ısıdan fazladır.\nIII. X'in erimesi sırasında sıcaklığı sürekli artar.\n\n**Grafiğe göre yargılardan hangileri doğrudur?**",
ONC,
["II de doğrudur; 200 g X 6 dakikada, 100 g Y 5 dakikada erimiştir.",None,
 "III yanlıştır; saf katılar erirken sıcaklıkları sabit kalır.",
 "I doğrudur; 100 g Y 5 dakikada, 100 g X 3 dakikada erimiştir. III ise yanlıştır."],
"100 g Y 5 dakikada, 100 g X 3 dakikada erimiştir; eşit kütlede Y daha çok ısı gerektirir (I). 200 g X'in erimesi 6 dakika, 100 g Y'ninki 5 dakika sürmüştür; X'in kütlesi büyük olduğu için daha çok ısı gerekmiştir (II). Saf katılar erirken aldıkları ısı hâl değişimi için kullanılır ve sıcaklıkları sabit kalır (III yanlış).","P21",sira=True,dogru="I ve II")
# 28
q("deney_tasarimi","uzun şıklı","zor",
"Nehir, \"Bir sıvıyı tamamen buharlaştırmak için gereken ısı sıvının cinsine bağlıdır.\" hipotezini sınamak istiyor. Elinde su, etil alkol, iki beher, iki özdeş ısıtıcı, terazi, termometre ve kronometre var.\n\n**Nehir'in hipotezini sınayabileceği en uygun deney planı aşağıdakilerden hangisidir?**",
["Eşit kütlede su ve alkolü kaynama sıcaklıklarına getirip özdeş ısıtıcılarla ısıtır, ikisinin de tamamen buharlaşma süresini ölçerim.",
 "Eşit hacimde su ve alkolü oda sıcaklığından başlatıp özdeş ısıtıcılarla ısıtır, kaynamaya başlama sürelerini karşılaştırırım.",
 "Eşit kütlede su ve alkolü kaynama sıcaklıklarına getirip suyu güçlü, alkolü zayıf ısıtıcıyla ısıtır, buharlaşma sürelerini ölçerim.",
 "Farklı kütlelerde iki su örneğini kaynama sıcaklığına getirip özdeş ısıtıcılarla ısıtır, buharlaşma sürelerini karşılaştırırım."],
[None,"Kaynamaya başlama süresi ısınmayı ölçer, buharlaşma için gereken ısıyı değil; ayrıca eşit hacim eşit kütle değildir.",
 "Isıtıcıların gücü farklı olursa sıvılar eşit sürede farklı ısı alır; fark ısıtıcıdan da kaynaklanabilir.",
 "Bu plan aynı maddeyle yapıldığı için kütlenin etkisini sınar; cins değiştirilmemiştir."],
"Buharlaşma için gereken ısının cinse bağlı olup olmadığını sınamak için yalnız sıvının cinsi değişmelidir. A planında kütle terazi ile eşitlenmiş, sıvılar kaynama sıcaklığından başlatılarak yalnız hâl değişimi ölçülmüş ve özdeş ısıtıcılar kullanılmıştır. B planı ısınmayı, C planı ısıtıcı gücünü, D planı ise kütleyi değiştirmektedir.")
# 29

GEM["P70"]=("""One photorealistic panel: a juice stand counter with exactly TWO identical tall transparent glasses of cloudy orange juice, evenly spaced in two equal columns, both filled to exactly the same level. In the LEFT glass several ice cubes float in the juice; in the RIGHT glass there is only juice, no ice at all. In each glass stands one identical simple glass thermometer with a red liquid column and no scale: the red column in the LEFT glass is clearly SHORTER, the red column in the RIGHT glass is clearly TALLER. The ice cubes are partly melted, with rounded edges. No people, no text, no numbers, no scale marks, no letters.""",["K","L"])
q("neden_sonuc","görselli","kolay",
"Büfeci Bora Bey, aynı sürahiden eşit miktarda meyve suyu doldurduğu iki bardaktan birine 0 °C'deki 50 g buzu, ötekine 0 °C'deki 50 g suyu ekliyor. Beş dakika sonra bardaklara bakan çırağı, \"İkisi de sıfır dereceydi, neden fark etti?\" diye soruyor.\n\n**Çırağın sorusunu en iyi açıklayan ifade hangisidir?**",
["Buz, ısınmaya başlamadan önce erimek için de meyve suyundan ısı alır.",
 "Buz, 0 °C'deki sudan daha soğuk olduğu için daha çok ısı alır.",
 "Buz erirken bardağa soğukluk verir, su ise soğukluk veremez.",
 "Buzun kütlesi erirken arttığı için meyve suyundan daha çok ısı alır."],
[None,"İkisinin de sıcaklığı 0 °C'dir; fark sıcaklıktan değil, buzun hâl değiştirmesinden doğar.",
 "Soğukluk aktarılan bir şey değildir; ısı sıcak meyve suyundan buza geçer.",
 "Madde erirken kütlesi değişmez; 50 g buz eriyince yine 50 g su olur."],
"Bardaklara konan buz ve su eşit kütlede ve aynı sıcaklıktadır. Buz önce tamamen erimek için ısı almak zorundadır; bu ısı meyve suyundan gelir. Su ise yalnız ısınırken ısı alır. Buzlu bardaktaki meyve suyu daha çok ısı kaybettiği için termometresi daha düşük bir değer gösterir.","P70",kurgu="KG17",islev="Öğrenci bardakların içeriği ve sıcaklık farkı bilgisini yalnız görselden alır.")
# 30

CIZ["P71"]=cizgiG([0,100,200,300,400,500,600],[[0,10,20,30,40,50,60],[0,15,30,45,60,75,90]],["X paketi","Y paketi"],"Paketin kütlesi (g)","Tamamen erime süresi (dk)",ylim=(0,100),gen=(5.4,3.1))
q("karar_tercih","grafikli","kolay",
"Hastaneler arasında kan örneği taşıyan bir drone, 60 dakikalık uçuş yapacak. Örnekler ancak soğutucu paketin tamamı erimeden varırsa kullanılabilir. Drone en çok 500 g paket kaldırabilmektedir. Umut, iki paket türünün taşıma kutusundaki erime sürelerini grafikten inceliyor.\n\n**Umut'un hangi paketi seçmesi en uygundur?**",
["450 g Y paketi","600 g X paketi","500 g X paketi","300 g Y paketi"],
[None,"Süre ölçütü tam sınırdadır, üstelik kütle 500 g'ı aşar; drone bu paketi kaldıramaz.",
 "Yalnız kütle sınırına bakılmıştır; 500 g X paketi 50 dakikada tamamen erir.",
 "Hafif olması yeterli görülmüştür; 300 g Y paketi 45 dakikada tamamen erir."],
"Paket hem 500 g'dan ağır olmamalı hem de 60 dakikadan uzun dayanmalıdır. 500 g X paketi 50 dakikada, 300 g Y paketi 45 dakikada erir; 600 g X ise kaldırılamaz. 400 g Y paketi 60 dakikada eridiğine göre 450 g Y paketi 60 dakikadan uzun dayanır ve kütlesi sınırın altındadır.","P71",kurgu="KG1",islev="Öğrenci kütleye göre erime süresi bilgisini yalnız görselden alır.")
# 31

CIZ["P72"]=cizgiG([0,1,2,3,4,5,6],[[300,250,200,150,100,50,0]],[""],"Zaman (saat)","Donmamış su (g)",ylim=(0,330),gen=(5.2,3.1))
q("varsayim","grafikli","zor",
"Buz heykeli atölyesinde Pelin, 0 °C'deki 300 g suyu dondurucuya koyup donmadan kalan suyun kütlesini her saat ölçüyor. Dondurucu her saat eşit ısı çekmektedir. Aynı işi ertesi gün yinelerken 2. saatin sonunda kaba 0 °C'deki 100 g su daha ekliyor.\n\n**Ertesi gün kaptaki suyun tamamı kaçıncı saatin sonunda donar?**",
["4","6","8","12"],
["Yalnız 2. saatte kalan 200 g suyun donma süresi bulunmuştur; eklenen su ve geçen süre hesaba katılmamıştır.",
 "Yalnız grafikteki ilk günün süresi okunmuştur; eklenen 100 g su için de ısı çekilmelidir.",None,
 "300 g su için 6 saat gerektiğinden, eklenen su miktarı ne olursa olsun sürenin iki katına çıkacağı düşünülmüştür."],
"Grafikte su her saat 50 g azalmaktadır; dondurucunun bir saatte çektiği ısı 50 g suyu dondurur. 2. saatin sonunda 200 g su kalmıştır; 100 g eklenince 300 g olur. 300 g suyun donması 300 ÷ 50 = 6 saat sürer. Baştaki 2 saatle birlikte su 8. saatin sonunda tamamen donar.","P72",sira=True,dogru="8",kurgu="KG5",islev="Öğrenci saatte donan su miktarı bilgisini yalnız görselden alır.")
# 32
q("model_benzetme","bağlam","kolay",
"Fen öğretmeni Tarık Bey, okul kapısındaki turnikelerle bir benzetme yapıyor: \"Sınıftaki her öğrenci kartını okutarak içeri girer. Kalabalık bir sınıfın tamamının içeri girmesi daha uzun sürer.\" Bu benzetmede öğrencilerin içeri girmesi maddenin eriyip sıvıya dönüşmesini, okutulan her kart ise maddeye verilen ısıyı temsil ediyor.\n\n**Benzetmedeki sınıfın kalabalığı aşağıdakilerden hangisini temsil eder?**",
["Maddenin kütlesini","Maddenin erime sıcaklığını","Isıtıcının gücünü","Maddeye verilen ısıyı"],
[None,"Erime sıcaklığı, benzetmede kapının bulunduğu yere karşılık gelir; kalabalıkla ilgili değildir.",
 "Isıtıcının gücü, turnikenin ne kadar hızlı çalıştığına benzer.",
 "Maddeye verilen ısıyı okutulan kartlar temsil eder."],
"Benzetmede her öğrencinin içeri girmesi için kart okutulması gerekir; öğrenci sayısı arttıkça okutulan kart sayısı da artar. Hâl değişiminde de kütle arttıkça maddenin tamamen erimesi için gereken ısı artar. Sınıfın kalabalığı, eriyen madde miktarını yani kütleyi temsil eder.")
# 33
CIZ["P25"]=cubukG(["100 g","200 g","300 g"],[15,30,45],"Tamamen buharlaşma süresi (dk)",birim=" dk",gen=(4.6,2.9),renk="#80cbc4",xl="Kaynayan suyun kütlesi")
q("veri_yorumlama","grafikli","orta",
"Feyza, kaynamakta olan farklı kütlelerdeki suyu özdeş ısıtıcılarla ısıtmaya devam ediyor ve suyun tamamının buharlaşma süresini grafiğe geçiriyor.\n\n**Grafikteki ilişkiye göre kaynamakta olan 250 g suyun tamamı aynı ısıtıcıyla kaç dakikada buharlaşır?**",
["25","30","37,5","40"],
["Kütle ile süre aynı sayı sanılmıştır; grafikte 100 g su 15 dakikada buharlaşmaktadır.",
 "200 g suyun süresi alınmış, 50 g'lık fark hesaba katılmamıştır.",
 None,
 "Grafikteki değerler arasında yanlış ara değer seçilmiştir; 250 g, 200 g ile 300 g'ın tam ortasıdır."],
"Grafikte kütle her 100 g arttığında buharlaşma süresi 15 dakika artmaktadır; yani 50 g su için 7,5 dakika gerekir. 250 g su, 200 g suyun 30 dakikasına 7,5 dakika eklenerek 37,5 dakikada buharlaşır. Bu düzenli artış, buharlaşma için gereken ısının kütleyle arttığını gösterir.","P25",sira=True,dogru="37,5")
# 34
GEM["P26"]=("""Top-down view of a clean school laboratory bench with materials neatly laid out and clearly separated: a small glass bowl of ice cubes; a small glass bowl of white naphthalene mothballs; two identical empty glass beakers; two identical small electric hot plates; two glass laboratory thermometers; a digital stopwatch; a digital kitchen scale with a flat weighing pan. No people, no text, no numbers, no readable labels or scales.""",[])
q("deney_tasarimi","görselli","zor",
"Ozan, eşit kütleli buz ve naftalinin tamamen erimesi için gereken ısıları karşılaştıracak. Öğretmeni ona resimdeki malzemeleri veriyor. Naftalinin erime sıcaklığı 80 °C, buzunki 0 °C'dir.\n\n**Ozan'ın ölçümü nasıl yapması en uygundur?**",
["Her katıyı kendi erime sıcaklığına getirdikten sonra kronometreyi başlatıp tamamen eriyinceye kadar geçen süreyi ölçmelidir.",
 "İki katıyı oda sıcaklığından başlatıp ikisi de tamamen eriyinceye kadar geçen toplam süreyi ölçmelidir.",
 "İki katıyı da aynı anda ısıtıp önce erimeye başlayan katının erime ısısının büyük olduğunu söylemelidir.",
 "Katıları 80 °C'ye kadar ısıtıp termometredeki değerleri karşılaştırmalıdır."],
[None,"Oda sıcaklığından başlanırsa naftalinin 80 °C'ye ısınması için harcanan ısı da süreye eklenir.",
 "Erimeye başlama anı erime sıcaklığına bağlıdır; erime için gereken ısı hakkında bilgi vermez.",
 "Termometre değerleri sıcaklığı gösterir; hâl değişimi için gereken ısı tamamen erime süresiyle karşılaştırılır."],
"Ölçülen sürenin yalnız hâl değişimi için harcanan ısıyı göstermesi gerekir. Naftalin 80 °C'de, buz 0 °C'de erir; katılar oda sıcaklığından başlatılırsa naftalini 80 °C'ye ısıtmak için harcanan ısı da sonuca karışır. Bu yüzden her katı önce kendi erime sıcaklığına getirilmeli, kronometre ancak o anda başlatılmalı ve tamamen erime süresi ölçülmelidir.","P26")
# 35
CIZ["P27"]=cizgiG([0,2,4,6,8,10,12],[[0,0,0,6,12,18,24],[0,0,0,0,0,6,12]],["100 g buz + su","200 g buz + su"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(-2,30),gen=(5.0,3.0))
q("hipotez_sinama","grafikli","zor",
"Ceren, \"Buzun miktarı arttıkça buz-su karışımının erime sırasındaki sıcaklığı yükselir.\" hipotezini sınıyor. 0 °C'deki iki karışımı özdeş ısıtıcılarla ısıtıp sıcaklıklarını grafiğe geçiriyor.\n\n**Grafikteki sonuçlar Ceren'in hipotezi için ne gösterir?**",
["Hipotezi desteklemez; iki karışımın sıcaklığı da buz bitene kadar 0 °C'de kalmış, yalnız bu süre farklı olmuştur.",
 "Hipotezi destekler; 200 g buz içeren karışımın sıcaklığı daha uzun süre sabit kalmıştır.",
 "Hipotezi destekler; 100 g buz içeren karışımın sıcaklığı 12. dakikada daha yüksektir.",
 "Hipotez sınanamaz; çünkü iki karışım özdeş ısıtıcılarla ısıtılmıştır."],
[None,"Sıcaklığın daha uzun sabit kalması, buzun erimesi için daha çok ısı gerektiğini gösterir; sıcaklığın yüksek olduğunu göstermez.",
 "12. dakikadaki fark, 100 g buzun daha önce erimesinden kaynaklanır; erime sırasındaki sıcaklıklar aynıdır.",
 "Özdeş ısıtıcılar kullanmak deneyin doğru bir parçasıdır; hipotezin sınanmasını engellemez."],
"Grafikte iki karışımın sıcaklığı da buz bulunduğu sürece 0 °C'de sabit kalmıştır; buzun miktarı erime sıcaklığını değiştirmemiştir. 100 g buz 4. dakikada, 200 g buz 8. dakikada tamamen erimiş ve ardından sıcaklık artmaya başlamıştır. Buz miktarı yalnız erime için gereken ısıyı değiştirmiştir; sonuçlar hipotezi desteklemez.","P27")
# 36

GEM["P73"]=("""One photorealistic panel, seen from above at a slight angle: an open insulated white foam ice box on a school lab bench. In it exactly FOUR identical ice cubes remain, clearly separated and countable, on the dry white floor of the box. The four cubes are whole, sharp-edged, equal in size and shape, no melted water. No other ice anywhere, no people, no text, no numbers, no letters, no thermometer.""",[])
q("veri_yorumlama","görselli","kolay",
"Yiğit, yalıtımlı kutudaki 0 °C'lik 12 özdeş buz küpünü bir kaba birer birer atıp eritiyor; biri tamamen eriyince ötekini atıyor. Isıtıcı her dakika eşit ısı vermektedir. 40. dakikada bir küp daha erimiş, Yiğit kutunun fotoğrafını çekmiştir.\n\n**Kutuda kalan buzun da erimesi için kaç dakika daha gerekir?**",
["10","20","40","60"],
["Her küpün 2,5 dakikada eridiği sanılmıştır; 40 dakika kalan 4 küpe değil, 8 küpe aittir.",None,
 "İlk 40 dakikanın yineleneceği düşünülmüştür; kalan buz eriyenin yarısı kadardır.",
 "12 küpün toplam erime süresi verilmiştir; bunun 40 dakikası zaten geçmiştir."],
"Fotoğrafta 4 küp kaldığına göre 40 dakikada 12 − 4 = 8 küp erimiştir. Isıtıcı her dakika eşit ısı verdiğinden bir küpün erimesine yetecek ısı 40 ÷ 8 = 5 dakikada alınır. Kalan 4 küpün kütlesi eriyenlerin yarısıdır; tamamen erimeleri için 4 × 5 = 20 dakika daha gerekir.","P73",sira=True,dogru="20",kurgu="KG6",islev="Öğrenci kalan küp sayısı bilgisini yalnız görselden alır.")
# 37
CIZ["P29"]=tabw(["Deneme","Katı","Kütle (g)"],[["1","Buz","100"],["2","Naftalin","100"],["3","Naftalin","200"],["4","Parafin","100"],["5","Buz","200"]],gen=(4.0,2.4),gw=[.9,1.2,1])
q("olumsuz_kok","tablolu","orta",
"Doruk, erime sıcaklıklarındaki katıları özdeş ısıtıcılarla tamamen eritip erime sürelerini ölçecek. Hazırladığı denemeler tabloda verilmiştir.\n\n**Hangi iki denemenin sonuçları karşılaştırılarak erimek için gereken ısının maddenin cinsine bağlı olduğu <u>gösterilemez</u>?**",
["1 ve 2","1 ve 4","3 ve 5","2 ve 5"],
["1 ve 2'de kütleler eşit, maddeler farklıdır; bu çift cinsin etkisini gösterir.",
 "1 ve 4'te 100 g buz ile 100 g parafin karşılaştırılır; yalnız cins değişmiştir.",
 "3 ve 5'te ikisi de 200 g'dır, yalnız maddenin cinsi farklıdır.",None],
"Maddenin cinsinin etkisini göstermek için iki denemede yalnız katının cinsi farklı, kütlesi aynı olmalıdır. 1-2, 1-4 ve 3-5 çiftlerinde bu koşul sağlanır. 2. denemede 100 g naftalin, 5. denemede 200 g buz vardır; hem cins hem kütle değiştiği için süre farkının nedeni ayırt edilemez.","P29",sira=True,dogru="2 ve 5")
# 38
q("gorus_degerlendirme","bağlam","zor",
"Bir sınıf tartışmasında üç öğrenci şu görüşleri ileri sürüyor:\nEmre: \"Erime sıcaklığı yüksek olan bir katıyı erime sıcaklığında tamamen eritmek için her zaman daha çok ısı gerekir.\"\nIrmak: \"Kaynamakta olan 1 L su ile 2 L suyun sıcaklıkları aynıdır ama 2 L suyun tamamen buharlaşması için daha çok ısı gerekir.\"\nKaan: \"Su donarken ısı aldığı için dondurucu suyu ısıtır.\"\n\n**Hangi öğrencinin ya da öğrencilerin görüşü doğrudur?**",
["Yalnız Irmak","Yalnız Emre","Emre ve Irmak","Irmak ve Kaan"],
[None,"Emre erime sıcaklığı ile erime için gereken ısıyı karıştırmıştır; bakır alüminyumdan yüksek sıcaklıkta erir ama eşit kütlede daha az ısıyla erir.",
 "Emre'nin görüşü yanlıştır; erime sıcaklığı yüksek bir katıyı eritmek için gereken ısı daha az olabilir.",
 "Kaan'ın görüşü yanlıştır; su donarken ısı verir, dondurucu bu ısıyı sudan uzaklaştırır."],
"Kaynayan saf suyun sıcaklığı miktarına bağlı olmadan aynıdır; ancak 2 L suyun tamamen buharlaşması için 1 L suyunkinden daha çok ısı gerekir, Irmak haklıdır. Emre erime sıcaklığı ile hâl değişimi için gereken ısıyı karıştırmıştır; bu iki nicelik birbirinden bağımsızdır. Kaan ise donma sırasında ısının alındığını sanmıştır; su donarken ısı verir.")
# 39
GEM["P30"]=("""One panel, a home kitchen, side view. A steel pot stands on a gas stove with a medium blue flame. The pot is drawn slightly cut-away: it contains water with several large ice cubes still floating in it, and a simple glass thermometer stands in the water (no scale markings visible). A teenage girl leans over the pot with a puzzled expression, holding a notebook. The flame has clearly been burning for a while: the pot's outside is wet with condensation. No text, no numbers.""",[])
q("neden_sonuc","görselli","zor",
"Mine, tencerede buz-su karışımını ocakta ısıtıyor. Ocak dakikalardır yanmasına rağmen tencerede buz bulunduğu sürece termometre hep 0 °C'yi gösteriyor.\n\n**Termometrenin gösterdiği değerin değişmemesini en iyi açıklayan ifade hangisidir?**",
["Karışım ocaktan ısı almaktadır; ancak bu ısı buzun erimesi için kullanıldığından sıcaklık değişmez.",
 "Buz, ocaktan gelen ısının karışıma geçmesini engellediği için karışım ısı almaz.",
 "Buz eridikçe çevresine soğuk verdiği için ocaktan gelen ısı yok olur.",
 "Su ocaktan ısı alır ama aynı ısıyı hemen buhar olarak havaya verir."],
[None,"Ocak yanmaya devam ettiği sürece karışım ısı alır; buz bu ısıyı engellemez, kullanır.",
 "\"Soğuk verme\" diye bir şey yoktur; ısı sıcak olan ocaktan karışıma geçer ve buzu eritir.",
 "Karışım kaynamamaktadır; aldığı ısı buharlaşmaya değil, buzun erimesine harcanır."],
"Ocak yandığı sürece karışım sürekli ısı alır. Kapta buz bulundukça bu ısı buzun sıvı hâle geçmesi için kullanılır ve saf maddelerin hâl değişimi sırasında olduğu gibi sıcaklık 0 °C'de sabit kalır. Buzun tamamı eridikten sonra aynı ısı suyun sıcaklığını artırmaya başlar. B ve C seçenekleri, sabit sıcaklığı ısı alınmaması sanan öğrenciyi yakalar.","P30")
# 40
q("onculu","öncüllü","kolay",
"Seda, deney raporunun sonuç bölümüne \"Bir katının erime sıcaklığında tamamen erimesi için gereken ısı miktarı şunlara bağlıdır:\" diye yazıp bir liste oluşturuyor.\n\nI. Katının kütlesi\nII. Katının cinsi\nIII. Kullanılan ısıtıcının gücü\n\n**Seda'nın listesindeki maddelerden hangileri doğrudur?**",
ONC,
["II gözden kaçırılmıştır; eşit kütleli buz ve parafini eritmek için farklı miktarda ısı gerekir.",None,
 "III yanlıştır; ısıtıcının gücü gereken ısıyı değil, bu ısının ne kadar sürede verileceğini değiştirir.",
 "I de doğrudur; III ise erime süresini etkiler, gereken ısıyı etkilemez."],
"Aynı katının kütlesi arttıkça tamamen erimesi için gereken ısı artar (I). Eşit kütleli farklı katıları eritmek için farklı miktarda ısı gerekir (II). Isıtıcının gücü yalnız bu ısının ne kadar sürede verileceğini belirler; güçlü ısıtıcı katıyı daha kısa sürede eritir ama gereken ısı aynıdır (III yanlış).",sira=True,dogru="I ve II")
# 41
CIZ["P31"]=cubukG(["100 g buzun\ntamamen erimesi","100 g kaynayan suyun\ntamamen buharlaşması"],[4,27],"Süre (dk)",birim=" dk",gen=(4.8,2.9),renk="#b39ddb")
q("deney_yorumlama","grafikli","orta",
"Talha, aynı ısıtıcıyla önce 0 °C'deki 100 g buzu tamamen eritiyor, sonra kaynamakta olan 100 g suyun tamamını buharlaştırıyor. Ölçtüğü süreleri grafiğe aktarıyor.\n\n**Talha'nın ölçümlerinden çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Aynı maddenin aynı kütlesi için buharlaşma, erimeden çok daha fazla ısı gerektirir.",
 "Su buharlaşırken buzun erimesine göre daha az ısı alır.",
 "Kütle arttıkça hâl değişimi için gereken ısı artar.",
 "Farklı maddelerin erimesi için farklı miktarda ısı gerekir."],
[None,"Aynı ısıtıcıyla buharlaşma 27, erime 4 dakika sürmüştür; buharlaşma daha çok ısı gerektirir.",
 "Yargı doğrudur ama Talha'nın deneyinde kütle 100 g'da sabittir; bu ilişki sınanmamıştır.",
 "Deneyde yalnız su kullanılmıştır; farklı maddeler karşılaştırılmamıştır."],
"Talha aynı ısıtıcıyı kullandığı için süreler alınan ısıyı karşılaştırmayı sağlar. 100 g buzun erimesi 4 dakika, 100 g suyun tamamen buharlaşması 27 dakika sürmüştür. Aynı madde ve aynı kütle için buharlaşma, erimeden yaklaşık yedi kat daha fazla ısı gerektirmiştir; C ve D seçenekleri doğru bilgiler olsa da bu deneyle desteklenemez.","P31")
# 42
CIZ["P32"]=duzenek([dict(et="X",m=100,madde="parafin",sv=.2,kati=7,kati_cins="parafin",alt="Kalan katı: 70 g"),dict(et="Y",m=100,madde="parafin",sv=.3,kati=4,kati_cins="parafin",alt="Kalan katı: 40 g"),dict(et="Z",m=100,madde="parafin",sv=.4,kati=1,kati_cins="parafin",alt="Kalan katı: 10 g")],ust="Başlangıçta her beherde erime sıcaklığında 100 g katı vardı; 3 dakika ısıtıldı.")
q("veri_yorumlama","görselli","zor",
"Kimya laboratuvarında Buse, X, Y ve Z katılarından 100'er gramı erime sıcaklıklarında özdeş ısıtıcılara koyuyor. Üç dakika sonra ısıtıcıları kapatıp beherlerde kalan katıları tartıyor.\n\n**Bu katılardan 1 g'ını tamamen eritmek için en çok ısı gereken hangisidir?**",
["X","Y","Z","Üçü için eşit ısı gerekir"],
[None,"Y'den 60 g erimiştir; X'ten daha çok Y aynı ısıyla erimiştir.",
 "Z'den 90 g erimiştir; aynı ısıyla en çok eriyen katı, 1 g'ı en az ısı isteyen katıdır.",
 "Beherler eşit ısı almıştır ama eriyen kütleler farklıdır; gereken ısılar eşit değildir."],
"Özdeş ısıtıcılarla 3 dakikada her beher eşit ısı almıştır. Bu sürede X'ten 30 g, Y'den 60 g, Z'den 90 g erimiştir. Aynı ısıyla en az kütlesi eriyen X'in 1 g'ını eritmek için en çok ısı gerekir; Z'yi seçen öğrenci çok eriyen katının çok ısı aldığını sanmıştır.","P32",sira=True,dogru="X")
# 43
q("hata_bulma","bağlam","zor",
"Elif, 0 °C'deki 100 g buzu ısıtıcıyla eriterek yaptığı deneyin raporuna şu cümleleri yazıyor:\nI. Buz tamamen eriyene kadar termometre 0 °C'yi gösterdi.\nII. Bu sürede sıcaklık değişmediği için buz ısı almadı.\nIII. 200 g buz kullansaydım tamamen erimesi daha uzun sürerdi.\n\n**Elif'in raporundaki hatalı cümle ve hatanın nedeni aşağıdakilerden hangisidir?**",
["II; buz erirken ısı alır ama bu ısı erime için kullanılır.",
 "I; buz erirken sıcaklığı sürekli artar.",
 "III; buzun kütlesi tamamen erime süresini etkilemez.",
 "II; buz erirken çevresine ısı verir."],
[None,"Saf bir madde erirken sıcaklığı sabit kalır; I. cümle doğrudur.",
 "Kütle arttıkça tamamen erimek için gereken ısı artar; III doğrudur.",
 "Hatalı cümle doğru seçilmiştir ama gerekçe yanlıştır; buz erirken ısı verir değil, ısı alır."],
"Elif II. cümlede sıcaklığın sabit kalmasını ısı alınmaması olarak yorumlamıştır. Isıtıcı çalıştığı sürece buz ısı alır; bu ısı buzun sıvıya dönüşmesi için kullanıldığından sıcaklık 0 °C'de kalır. D seçeneği hatalı cümleyi bulup erimeyi ısı veren bir olay sanan öğrenciyi yakalar.")
# 44

q("varsayim","bağlam","kolay",
"Uludağ eteklerinde yaşayan Aslı, karın ilkbaharda haftalarca yavaş yavaş eridiğini ve derelerin yaza kadar su taşıdığını görüyor. \"Karın 1 gramını eritmek için gereken ısı şimdikinin yüzde biri kadar olsaydı ne olurdu?\" diye düşünüyor.\n\n**Aslı'nın düşündüğü durumda ilkbaharda hangisi beklenirdi?**",
["Kar birkaç güneşli günde erir, dereler taşıp sel riski artardı.",
 "Kar 0 °C'den daha yüksek bir sıcaklıkta erimeye başlardı.",
 "Kar daha az ısı aldığı için yaza kadar erimeden kalırdı.",
 "Kar eridiğinde oluşan suyun kütlesi yüzde birine inerdi."],
[None,"Eritmek için gereken ısı ile erime sıcaklığı karıştırılmıştır; varsayım erime sıcaklığını değiştirmez.",
 "İlişki ters kurulmuştur; az ısı yeten kar daha geç değil, daha çabuk erir.",
 "Değişen kütle değil ısıdır; eriyen karın kütlesi kadar su oluşur."],
"Güneş ve hava, kara her gün belli bir miktar ısı verir. 1 g karı eritmek için gereken ısı yüzde birine inseydi aynı ısı yüz kat fazla karı eritirdi. Dağdaki kar haftalar yerine birkaç günde suya dönüşür, bu su derelere birden karışıp taşkına yol açabilirdi.",kurgu="KG5")
# 45
CIZ["P34"]=tabw(["Parti","Katı","Kütle (g)"],[["K","Buz","200"],["L","Buz","100"],["M","Parafin","100"],["N","Parafin","200"]],gen=(3.8,2.1),gw=[.8,1.2,1])
q("karar_tercih","tablolu","zor",
"Bir mum ve buz atölyesinde çalışan Cem, erime sıcaklıklarındaki dört partiyi tek bir ısıtıcıyla sırayla tamamen eritecek. Isıtıcı her dakika eşit ısı vermektedir. Eşit kütleli parafini eritmek için buzu eritmekten daha az ısı gerekir.\n\n**Cem ısıtıcıyı en uzun süre meşgul edecek partiyi en sona bırakmak istiyorsa hangisini seçmelidir?**",
["K","L","M","N"],
[None,"L de buzdur ama kütlesi K'ninkinin yarısıdır; daha az ısıyla erir.",
 "M hem küçük kütleli hem de 1 g'ı daha az ısıyla eriyen parafindir; en kısa sürede erir.",
 "N'nin kütlesi K'ninkine eşittir ama parafin eşit kütlede buzdan daha az ısıyla erir."],
"En uzun süre gerektiren parti, tamamen erimesi için en çok ısı gereken partidir. K'yi diğerleriyle karşılaştıralım: L'den kütlesi büyüktür, N'den 1 g'ını eritmek için gereken ısı fazladır, M'den ise hem kütlesi hem bu ısı büyüktür. Her karşılaştırmada K daha çok ısı gerektirdiği için en sona K bırakılmalıdır.","P34",sira=True,dogru="K",kurgu="KG8",islev="Öğrenci partilerin cins ve kütlesi bilgisini yalnız görselden alır.")
# 46
q("deney_tasarimi","öncüllü","kolay",
"Dilan, \"Erime sıcaklığındaki bir katıyı tamamen eritmek için gereken ısı katının cinsine bağlıdır.\" hipotezini sınamak için bir deney planlıyor.\n\nI. Katıların kütlesi\nII. Katıların cinsi\nIII. Isıtıcıların gücü\n\n**Dilan'ın deneyinde yukarıdakilerden hangilerini sabit tutması gerekir?**",
ONC,
["Isıtıcıların gücü de sabit tutulmalıdır; aksi hâlde katılar eşit sürede farklı ısı alır.",
 "Katıların cinsi hipotezde araştırılan değişkendir; sabit tutulursa etkisi görülemez.",None,
 "Cins bağımsız değişkendir, değiştirilmelidir; kütle ise sabit tutulmalıdır."],
"Dilan'ın hipotezinde araştırılan değişken katının cinsidir; bu nedenle cins bilerek değiştirilir (II). Sonucun yalnız cinsten kaynaklandığından emin olmak için katıların kütlesi (I) ve ısıtıcıların gücü (III) aynı tutulmalıdır. Bu iki değişken sabit tutulmazsa erime süresi farkının nedeni ayırt edilemez.",sira=True,dogru="I ve III")
# 47
CIZ["P35"]=duzenek([dict(et="1",m=100,madde="su",sv=.5,kab=True,alt="Su\n100 g → kalan 90 g"),dict(et="2",m=100,madde="alkol",sv=.36,kab=True,alt="Etil alkol\n100 g → kalan 70 g")],gen=(5.2,3.0),ust="İki sıvı da kendi kaynama sıcaklığında, 5 dakika ısıtıldı")
q("deney_yorumlama","görselli","kolay",
"Fen kulübündeki Alp, kaynamakta olan eşit kütleli su ve etil alkolü özdeş ısıtıcılarla 5 dakika daha ısıtıyor. Isıtma sonunda kaplarda kalan sıvıları tartıyor.\n\n**Alp'in ölçümlerinden çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Eşit ısı alan farklı sıvılardan farklı miktarda sıvı buharlaşmıştır.",
 "Etil alkol sudan daha çok ısı almıştır.",
 "Etil alkolün kütlesi başlangıçta sudan büyüktür.",
 "Su ve etil alkolü buharlaştırmak için gereken ısılar eşittir."],
[None,"Isıtıcılar özdeş, süreler eşittir; iki sıvı eşit ısı almıştır.",
 "İki sıvının başlangıç kütlesi de 100 g'dır.",
 "Gereken ısılar eşit olsaydı eşit ısıyla eşit miktarda sıvı buharlaşırdı."],
"İki sıvı da özdeş ısıtıcılarla 5 dakika ısıtıldığı için eşit ısı almıştır. Bu sürede sudan 10 g, etil alkolden 30 g buharlaşmıştır. Eşit ısıyla farklı miktarda sıvının buharlaşması, buharlaşma için gereken ısının maddenin cinsine bağlı olduğunu gösterir.","P35")
# 48
CIZ["P36"]=cubukG(["100 g","200 g","300 g"],[1,2,3],"Tamamen donma süresi (saat)",birim=" sa",gen=(4.6,2.9),renk="#81d4fa",xl="0 °C'deki suyun kütlesi")
q("hipotez_sinama","grafikli","orta",
"Işıl, \"Su donarken çevresine verdiği ısı, suyun kütlesi arttıkça artar.\" hipotezini sınamak için 0 °C'deki farklı kütlelerde suyu aynı dondurucuya koyuyor ve tamamen donma sürelerini ölçüyor.\n\n**Grafikteki veriler Işıl'ın hipotezi için ne gösterir?**",
["Hipotezi destekler; kütle arttıkça donma süresi, yani suyun vermesi gereken ısı artmıştır.",
 "Hipotezi desteklemez; çünkü su donarken ısı vermez, ısı alır.",
 "Hipotezi desteklemez; çünkü suların hepsi 0 °C'de donmuştur.",
 "Hipotezi destekler; kütle arttıkça suyun donma sıcaklığı düşmüştür."],
[None,"Su donarken ısı verir; dondurucu bu ısıyı uzaklaştırır.",
 "Donma sıcaklığının aynı olması hipotezle çelişmez; hipotez verilen ısının miktarıyla ilgilidir.",
 "Grafikte donma sıcaklığıyla ilgili bir veri yoktur; saf su miktarı ne olursa olsun 0 °C'de donar."],
"Dondurucu sudan her saat yaklaşık eşit miktarda ısı uzaklaştırır; donma süresinin uzaması suyun daha çok ısı vermesi gerektiğini gösterir. Grafikte 100 g su 1 saatte, 200 g su 2 saatte, 300 g su 3 saatte donmuştur. Kütle arttıkça donma sırasında verilmesi gereken ısı arttığı için veriler hipotezi destekler.","P36")
# 49
CIZ["P37"]=cubukG(["100 g X katısı","200 g Y katısı"],[4,4],"Tamamen erime süresi (dk)",birim=" dk",gen=(4.2,2.8),renk="#ffab91")
q("karsilastirma","grafikli","zor",
"Laboratuvar teknisyeni Onur, erime sıcaklıklarındaki 100 g X katısını ve 200 g Y katısını özdeş ısıtıcılarla aynı anda ısıtıyor. İki katının tamamen erime süreleri grafikte gösterilmiştir.\n\n**Grafiğe göre X ve Y katılarının 1 g'ını tamamen eritmek için gereken ısılar için ne söylenebilir?**",
["Y için gereken ısı X'inkinden azdır.","X ve Y için gereken ısılar eşittir.","Y için gereken ısı X'inkinden fazladır.","Kütleler farklı olduğu için karşılaştırma yapılamaz."],
[None,"Erime süreleri eşit diye 1 g için gereken ısılar eşit sanılmıştır; oysa Y'nin kütlesi iki katıdır.",
 "Y'nin kütlesi büyük olduğu hâlde X ile aynı sürede erimiştir; 1 g'ı için gereken ısı daha azdır.",
 "Isı (süre) ve kütle bilindiği için 1 g için gereken ısılar karşılaştırılabilir."],
"İki katı 4 dakikada tamamen erimiştir; yani eşit ısı almışlardır. Bu ısıyla 100 g X, 200 g Y erimiştir. Aynı ısı Y'nin daha büyük bir kütlesini eritebildiğine göre Y'nin 1 g'ını eritmek için gereken ısı X'inkinden azdır.","P37",sira=True,dogru="Y için gereken ısı X'inkinden azdır.")
# 50
q("onculu","öncüllü","orta",
"Cansu, \"Hâl değişimi için gereken ısı kütleye bağlıdır\" başlıklı bir pano hazırlıyor ve aşağıdaki gözlemleri panoya eklemeyi düşünüyor.\n\nI. Bahçedeki büyük kar yığını, küçük kar topundan günlerce sonra erir.\nII. Kaynayan suyun sıcaklığı, ocağın alevi büyütülünce artmaz.\nIII. Ocakta kaynayan çok su, aynı ocakta kaynayan az sudan daha geç buharlaşıp biter.\n\n**Cansu'nun panoya eklemesi gereken gözlemler hangileridir?**",
ONC,
["III de kütleyle açıklanır; çok suyun tamamen buharlaşması için daha çok ısı gerekir.",
 "II kütleyle değil, kaynama sırasında sıcaklığın sabit kalmasıyla açıklanır.",None,
 "II'de kütle değişmemektedir; gözlem hâl değişimi sırasında sıcaklığın sabit kalmasıyla ilgilidir."],
"I. gözlemde aynı madde (kar) farklı kütlelerdedir; büyük kar yığını tamamen erimek için daha çok ısıya ihtiyaç duyar. III. gözlemde de çok suyun tamamen buharlaşması daha çok ısı gerektirir. II. gözlem ise kütleyle değil, saf maddelerin hâl değiştirirken sıcaklıklarının sabit kalmasıyla ilgilidir.",sira=True,dogru="I ve III")
# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan

GEM["P74"]=("""One photorealistic panel, slightly from above, a white school lab bench: exactly THREE identical glass beakers containing only crushed ice at three clearly different amounts (left: one quarter full, centre: half full, right: three quarters full), standing in a row NEXT TO three identical small electric hot plates that are switched off; also a digital kitchen scale with a blank display, a digital stopwatch with a blank display, a glass stirring rod and one glass thermometer without readable marks. The ice is not melting yet; no water in the beakers. No people, no text, no numbers, no letters.""",[])
o("deney_tasarimi","orta",
"Soğuk hava deposunda buz kalıplarının neden farklı sürelerde eridiğini merak eden Kadir, okul laboratuvarında fotoğraftaki malzemeleri hazırlıyor. Beherlerdeki buzların hepsi erime sıcaklığındadır.",
[("Kadir'in bu malzemelerle araştırabileceği sınanabilir bir araştırma sorusu yazınız.","Örnek: Buzun kütlesi arttıkça tamamen erimesi için geçen süre (gereken ısı) nasıl değişir?",2,
  "Kütleye değinip ölçülecek niceliği (süre ya da ısı) belirtmeyen soru 1 puan."),
 ("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: buzun kütlesi. Bağımlı: buzun tamamen erimesi için geçen süre. Kontrol: maddenin cinsi, buzun ilk sıcaklığı (0 °C), buz parçalarının büyüklüğü, ısıtıcıların gücü, beherlerin cinsi.",3,
  "Bağımsız ve bağımlı değişkeni doğru yazıp tek kontrol değişkeni yazan cevap 2 puan; yalnız bağımsız değişkeni doğru yazan cevap 1 puan."),
 ("Kronometrenin hangi anda başlatılıp hangi anda durdurulacağını nedeniyle birlikte yazınız.","Kronometre, 0 °C'deki buzların altındaki ısıtıcılar aynı anda açılınca başlatılır; her beher için son buz parçası eridiği anda okunur. Böylece ölçülen süre yalnız erimeye aittir; suyun sonradan ısınması süreye katılmaz.",3,
  "Başlatma ve durdurma anını doğru yazıp nedenini açıklamayan cevap 2 puan; yalnız bir anı doğru yazan cevap 1 puan.")],"P74")
# O2
CIZ["P39"]=cubukG(["Buz","Parafin","Naftalin","Kalay"],[25,40,57,100],"2 dakikada eriyen kütle (g)",birim=" g",gen=(5.2,3.0),renk="#ffe082")
o("veri_yorumlama","orta",
"Bir laboratuvarda erime sıcaklıklarındaki dört katının her birinden 100 g, özdeş ısıtıcılarla 2 dakika ısıtılıyor. Gamze Hanım her kapta eriyen kütleyi ölçüp grafiğe geçiriyor.",
[("2 dakikanın sonunda hangi katının tamamı erimiştir? Grafikten gerekçesiyle yazınız.","Kalay; 100 g kalayın 100 g'ı erimiştir.",2,
  "Kalayı seçip değeri grafikten okumayan cevap 1 puan."),
 ("Katıların 1 g'ını eritmek için gereken ısıları büyükten küçüğe sıralayınız ve gerekçenizi yazınız.","Buz > Parafin > Naftalin > Kalay. Katılar 2 dakikada eşit ısı almıştır; aynı ısıyla en az kütlesi eriyen buzun 1 g'ı için en çok ısı, en çok eriyen kalayın 1 g'ı için en az ısı gerekir.",3,
  "Sıralamayı doğru yapıp gerekçede eşit ısıya değinmeyen cevap 2 puan; sıralamayı ters yapan ama \"eşit ısı\" ilişkisini kuran cevap 1 puan."),
 ("Isıtma 2 dakika daha sürdürülseydi buz beherinde toplam kaç gram buz erimiş olurdu? Açıklayınız.","50 g. Isıtıcı her 2 dakikada eşit ısı verdiği için her 2 dakikada 25 g buz erir; 4 dakikada 50 g buz erir.",2,
  "Sonucu doğru yazıp açıklamayan cevap 1 puan.")],"P39")
# O3
GEM["P40"]=("""One panel, a park on a sunny late-winter morning. In the foreground, a shallow puddle on a footpath is covered with a very thin layer of ice that is already cracking and melting into water. Behind it, a large pond is still completely covered by a thick white layer of ice, with a duck standing on the ice. Snow patches lie on the grass. A boy and his grandfather stand on the path looking at the puddle and the pond. Bright sun in a blue sky. No text, no numbers.""",[])
o("neden_sonuc","kolay",
"Hilal, dedesiyle parkta yürürken yol üstündeki su birikintisinin buzunun erimeye başladığını, göletin üstündeki kalın buz tabakasının ise hâlâ yerinde durduğunu görüyor.",
[("Birikintideki buz ile göletteki buzun tamamen erimesi için gereken ısıları karşılaştırınız. Nedenini yazınız.","Göletteki buz için çok daha fazla ısı gerekir; iki buz da aynı maddedir ama göletteki buzun kütlesi çok büyüktür. Tamamen erimek için gereken ısı kütleyle artar.",3,
  "Karşılaştırmayı doğru yapıp aynı madde ya da kütle gerekçesinden yalnız birini yazan cevap 2 puan; yalnız \"gölet büyük\" diyen cevap 1 puan."),
 ("Göletteki buz erirken buz ile suyun sınırındaki sıcaklığın kaç °C olduğunu nedeniyle birlikte yazınız.","0 °C olur; buz erirken aldığı ısı hâl değişimi için kullanılır ve buz-su karışımının sıcaklığı buz bitene kadar 0 °C'de sabit kalır.",2,
  "Sıcaklığı doğru yazıp nedenini açıklamayan cevap 1 puan."),
 ("Hilal, \"Göletin buzu birikintininkinden daha soğuk olduğu için geç eriyor.\" diyor. Bu düşünceyi değerlendiriniz.","Düşünce yanlıştır. İki buz da erirken 0 °C'dedir; göletteki buzun geç erimesinin nedeni sıcaklığı değil, kütlesinin büyük olması ve tamamen erimek için çok daha fazla ısıya ihtiyaç duymasıdır.",2,
  "\"Yanlış\" deyip gerekçeyi kütleyle açıklamayan cevap 1 puan.")],"P40")
# O4 — çözüm tasarlatan
CIZ["P41"]=tabw(["Malzeme","Erime sıcaklığı (°C)","1 g'ını eritmek için gereken ısı (J)","Fiyat"],[["Su (buz)","0","334","Çok ucuz"],["Jel A","−5","180","Ucuz"],["Jel B","3","280","Orta"],["Jel C","20","250","Orta"]],gen=(6.0,2.1),gw=[1.2,1.5,2.4,1])
o("cozum_tasarimi","zor",
"Bir köy kooperatifi, sağdığı sütü merkeze götürürken yol boyunca soğuk tutmak istiyor; süt 4 °C'nin altında, ama donmadan taşınmalıdır. Kooperatif başkanı Halil Bey, süt kaplarının çevresine yerleştirilecek dondurulmuş soğutucu paketler için tablodaki malzemeleri inceliyor.",
[("Tablodaki malzemelerden bu iş için uygun olmayan ikisini belirleyiniz ve gerekçelendiriniz.","Jel C uygun değildir; 20 °C'de erir, sütü 4 °C'nin altında tutamaz. Jel A da uygun değildir; −5 °C'de eridiği için çevresini 0 °C'nin altına soğutup sütü dondurabilir.",2,
  "Uygun olmayan malzemelerden yalnız birini doğru gerekçeyle yazan cevap 1 puan."),
 ("Kalan iki malzemeden hangisini seçersiniz? Erime ısısı ve erime sıcaklığıyla gerekçelendiriniz.","Su (buz) seçilebilir: 0 °C'de erir, 1 g'ı için 334 J ile en çok ısıyı alır, en ucuzdur; ancak süt kabına doğrudan değerse sütü dondurabileceği için kaplarla arasına ince bir katman konmalıdır. Jel B de 3 °C'de erir ve 280 J ile çok ısı alır; sütü donma riski olmadan soğuk tutar. Gerekçeli her iki seçim de kabul edilir.",3,
  "Seçimi hem erime sıcaklığı hem 1 g için gereken ısıyla gerekçelendirmeyen, yalnız birine değinen cevap 2 puan; yalnız fiyatla gerekçelendiren cevap 1 puan."),
 ("Yol iki kat uzarsa soğutucu paketlerde nasıl bir değişiklik yapılmalıdır? Kütle ile açıklayınız.","Paketlerin toplam kütlesi artırılmalıdır (yaklaşık iki katına çıkarılmalıdır). Kütle büyüdükçe paketlerin tamamen erimesi için gereken ısı artar; paketler daha uzun süre ısı alarak sütü soğuk tutar.",2,
  "Kütlenin artırılmasını önerip erime için gereken ısıyla ilişkilendirmeyen cevap 1 puan.")],"P41")
# O5
CIZ["P42"]=tabw(["Deneme","Katı","Kütle (g)","Tamamen erime süresi (dk)"],[["1","Buz","100","8"],["2","Buz","200","16"],["3","Parafin","100","5"],["4","Parafin","300","15"]],gen=(5.4,2.1),gw=[.8,1.1,1,2.1])
o("hipotez_sinama","orta",
"Yusuf, erime sıcaklıklarındaki katıları özdeş ısıtıcılarla tamamen eritip sonuçları tabloya yazıyor. Arkadaşı Derya, \"Bir katıyı eritmek için gereken ısı yalnız kütlesine bağlıdır; hangi madde olduğunun önemi yoktur.\" diyor.",
[("Derya'nın görüşünü sınamak için karşılaştırılması gereken iki denemeyi nedeniyle birlikte yazınız.","1 ve 3. denemeler; ikisinde de kütle 100 g'dır, yalnız katının cinsi farklıdır.",2,
  "Doğru çifti seçip gerekçede kütlenin eşit olduğunu belirtmeyen cevap 1 puan."),
 ("Seçtiğiniz denemelerin sonuçları Derya'nın görüşünü destekliyor mu? Açıklayınız.","Desteklemiyor. Kütleler eşit olduğu hâlde buz 8, parafin 5 dakikada erimiştir; eşit kütleli farklı maddeleri eritmek için farklı ısı gerekir.",3,
  "\"Desteklemez\" deyip verileri kullanmadan açıklayan cevap 2 puan; yalnız \"desteklemez\" diyen cevap 1 puan."),
 ("2 ve 4. denemelerden yalnız bakılarak \"Parafini eritmek buzu eritmekten daha zordur.\" denebilir mi? Açıklayınız.","Denemez. 4. denemede parafinin kütlesi (300 g) 2. denemedeki buzunkinden (200 g) büyüktür; iki değişken birlikte değiştiği için süre farkının nedeni ayırt edilemez.",2,
  "\"Denemez\" deyip iki değişkenin birlikte değiştiğini belirtmeyen cevap 1 puan.")],"P42")
# O6
CIZ["P43"]=duzenek([dict(et="K",m=100,madde="buz",sv=.18,kati=3,alt="100 g buz"),dict(et="L",m=300,madde="buz",sv=.32,kati=9,alt="300 g buz"),dict(et="M",m=100,madde="naftalin",sv=.18,kati=3,kati_cins="naftalin",alt="100 g naftalin")],ust="Katıların hepsi kendi erime sıcaklığında")
o("karsilastirma","orta",
"Nazlı, özdeş ısıtıcılar üzerindeki üç beherdeki katıları aynı anda ısıtmaya başlıyor. Eşit kütleli naftalini eritmek için buzu eritmekten daha az ısı gerektiğini biliyor.",
[("K ve L beherlerindeki buzların tamamen erime sürelerini karşılaştırınız ve nedenini yazınız.","L'deki buz daha uzun sürede erir. İki beherde de aynı madde vardır; L'deki buzun kütlesi K'dekinin üç katı olduğu için tamamen erimesi için daha çok ısı gerekir.",2,
  "Karşılaştırmayı doğru yapıp kütleyle açıklamayan cevap 1 puan."),
 ("K ve M beherlerinden hangisindeki katı önce tamamen erir? Açıklayınız.","M'deki naftalin önce erir. Kütleler eşittir (100 g); naftalinin 1 g'ını eritmek için buzunkinden daha az ısı gerektiği için özdeş ısıtıcıyla daha kısa sürede erir.",3,
  "Doğru beheri seçip gerekçede kütlelerin eşit olduğunu belirtmeyen cevap 2 puan; maddenin cinsine değinip yanlış beheri seçen cevap 1 puan."),
 ("Erime sırasında K ve M beherlerindeki termometrelerin göstereceği değerleri karşılaştırınız.","Her beherin termometresi, içindeki katı tamamen eriyene kadar o katının erime sıcaklığında sabit kalır: K'de 0 °C, M'de naftalinin erime sıcaklığı (yaklaşık 80 °C).",2,
  "Sıcaklıkların sabit kalacağını yazıp değerlerin farklı olduğunu belirtmeyen cevap 1 puan.")],"P43")
# O7 — deney tasarlatan
CIZ["P44"]=kartlar([("A","Su ve etil alkol (aynı kaplarda)"),("B","İki özdeş elektrikli ısıtıcı plaka (açık alev yok)"),("C","İki beher, terazi, termometre"),("D","Kronometre, koruyucu gözlük, havalandırmalı ortam")],sut=2,gen=(6.0,2.3),w=28,baslik="Kullanılabilecek malzemeler",renk="#fff3e0")
o("deney_tasarimi","zor",
"Bir parfüm fabrikasında çalışan kimyager Levent Bey, su ve etil alkolden hangisini tamamen buharlaştırmak için daha çok ısı gerektiğini stajyerlerine deneyle göstermek istiyor. Kullanabileceği malzemeler kartlarda listelenmiştir.",
[("Deneyin hipotezini ve ölçülecek niceliği yazınız.","Hipotez (örnek): Eşit kütleli su ve etil alkolü kaynama sıcaklıklarında tamamen buharlaştırmak için gereken ısılar farklıdır; su için daha çok ısı gerekir. Ölçülecek nicelik: kaynama sıcaklığından başlayarak tamamen buharlaşma süresi (ya da eşit sürede buharlaşan kütle).",2,
  "Hipotezi yazıp ölçülecek niceliği belirtmeyen ya da niceliği yazıp sınanabilir hipotez kurmayan cevap 1 puan."),
 ("Deneyin adımlarını yazınız; sıvıların kütlesi ve başlangıç sıcaklıkları için ne yapılacağını belirtiniz.","Terazi ile iki behere eşit kütlede (örneğin 50 g) su ve etil alkol konur. Sıvılar özdeş plakalarda kaynama sıcaklıklarına getirilir; termometre kaynama başladığını gösterince kronometre başlatılır. Her sıvının tamamen buharlaştığı an kaydedilir ya da belirli bir süre sonra kalan sıvılar tartılıp buharlaşan kütleler karşılaştırılır.",3,
  "Eşit kütle ve kaynama sıcaklığından başlatma koşullarından birini atlayan cevap 2 puan; yalnız \"ikisini ısıtıp bakarız\" diyen cevap 1 puan."),
 ("Kartlarda açık alev yerine elektrikli ısıtıcı ve havalandırmalı ortam seçilmesinin nedenini açıklayınız.","Etil alkol buharı kolay tutuşur; açık alev yangına yol açabilir. Havalandırma, ortamda biriken alkol buharının solunmasını ve tutuşmasını önler.",2,
  "Yalnız tutuşma tehlikesine ya da yalnız buharın solunmasına değinen cevap 1 puan.")],"P44")
# O8
CIZ["P45"]=duzenek([dict(et="1",m=100,madde="buz",sv=.001,kati=3,isitici="500 W",alt="100 g buz\nilk sıcaklık −10 °C"),dict(et="2",m=150,madde="naftalin",sv=.25,kati=5,kati_cins="naftalin",isitici="1000 W",alt="150 g naftalin\nilk sıcaklık 80 °C")],gen=(4.6,3.0))
o("hata_bulma","orta",
"Reyhan, \"Erimek için gereken ısı maddenin cinsine bağlı mıdır?\" sorusunu araştırmak için iki düzenek kuruyor. Naftalin daha önce eriyince \"Naftalini eritmek için daha az ısı gerekir.\" sonucuna varıyor.",
[("Reyhan'ın düzeneklerindeki üç hatayı yazınız.","1) Katıların kütleleri farklıdır (100 g ve 150 g). 2) Isıtıcıların güçleri farklıdır (500 W ve 1000 W). 3) Buz erime sıcaklığında değildir (−10 °C); önce 0 °C'ye ısınması gerekir, naftalin ise erime sıcaklığındadır.",3,
  "İki hatayı doğru yazan cevap 2 puan, bir hatayı doğru yazan cevap 1 puan."),
 ("Buzun −10 °C'den başlatılmasının ölçülen süreyi nasıl etkilediğini açıklayınız.","Buz önce −10 °C'den 0 °C'ye ısınır; bu sürede alınan ısı erime için değil ısınma için harcanır. Ölçülen süre erime süresinden uzun olur ve karşılaştırma yanlış olur.",2,
  "Sürenin uzayacağını yazıp nedenini (önce ısınma) açıklamayan cevap 1 puan."),
 ("Reyhan'ın vardığı sonucun, bilimsel olarak doğru olsa bile bu deneyle neden kanıtlanmış sayılmadığını açıklayınız.","Birden fazla değişken aynı anda değiştiği için naftalinin önce erimesinin nedeni bilinemez; sonuç, gücü iki kat olan ısıtıcıdan ya da buzun önce ısınmasından kaynaklanmış olabilir.",2,
  "Birden fazla değişkenin değiştiğini belirtip örnek vermeyen cevap 1 puan.")],"P45")
# O9
o("model_benzetme","orta",
"Fen öğretmeni Selim Bey hâl değişimini şu modelle anlatıyor: \"Bir sınıf dolusu öğrenci, okul bahçesinden spor salonuna geçecek. Her öğrenci kapıda bir bilet vermeden geçemez. Bilet görevlisi ise dakikada belli sayıda bilet dağıtabiliyor.\" Modelde öğrencilerin salona geçmesi maddenin eriyip sıvı hâle geçmesini temsil ediyor.",
[("Modeldeki bilet görevlisinin dakikada dağıttığı bilet sayısının ve öğrenci sayısının neyi temsil ettiğini yazınız.","Dakikada dağıtılan bilet sayısı ısıtıcının birim zamanda verdiği ısıyı (gücünü), öğrenci sayısı ise maddenin kütlesini temsil eder.",2,
  "İki eşleştirmeden yalnız birini doğru yapan cevap 1 puan."),
 ("Bu okulda bazı salonlara girmek için öğrenci başına iki bilet gerekiyor. Bu kural hâl değişiminde neye karşılık gelir? Açıklayınız.","Maddenin cinsine karşılık gelir. Bazı maddelerin 1 g'ını eritmek için daha çok ısı gerekir; öğrenci başına daha çok bilet gereken salona geçiş, eşit sayıda öğrenci için daha uzun sürer.",3,
  "Cinsi doğru belirleyip benzerliği açıklamayan cevap 2 puan; \"erime sıcaklığı\" yazıp benzerliği yine de açıklamaya çalışan cevap 1 puan."),
 ("Model, hâl değişimi sırasında sıcaklığın sabit kalmasını nasıl gösterebilir? Bir öneri yazınız.","Örnek: Öğrenciler kapıdan geçerken boyları (sıcaklık) değişmez; bilet verilmesi (ısı alınması) yalnız bulundukları yeri (hâli) değiştirir.",2,
  "Öneri hâl değişimi sırasında sıcaklığın sabit kalmasına karşılık gelmiyorsa puan verilmez; karşılık gelen ama ısı alımıyla ilişkilendirilmeyen öneri 1 puan.")])
# O10
GEM["P46"]=("""One panel, a family kitchen in the evening, side view. On a gas stove, a large steel pot of water is boiling with lots of steam, the flame at medium size. The pot is drawn slightly cut-away and shows that the water level has dropped to about one third of the pot's height, with a faint ring mark on the inner wall showing where the water level was originally near the top. A teenage boy in school clothes looks at the pot in surprise, holding a mobile phone in his hand as if he had forgotten the pot. A wall clock in the background. No text, no numbers.""",[])
o("varsayim","kolay",
"Barış, makarna için ocağa koyduğu suyu unutup telefonla oynuyor. Döndüğünde tenceredeki suyun resimdeki gibi azaldığını görüyor. Su bu süre boyunca kaynamıştır.",
[("Tenceredeki suyun kaynarken sıcaklığının nasıl değiştiğini ve kaybolan suyun nereye gittiğini açıklayınız.","Sıcaklığı değişmemiş, kaynama sıcaklığında sabit kalmıştır. Su ocaktan aldığı ısıyla buharlaşıp su buharı olarak havaya karışmıştır.",2,
  "İki sorudan yalnız birini doğru cevaplayan cevap 1 puan."),
 ("Tencerede başlangıçta iki katı su olsaydı ve Barış aynı süre sonra dönseydi tenceredeki suyun durumu nasıl olurdu? Açıklayınız.","Aynı ocakta aynı sürede aynı miktarda ısı alınır ve yaklaşık aynı miktarda su buharlaşır; bu yüzden tencerede daha çok su kalırdı. Çok suyun tamamen buharlaşması için daha çok ısı, yani daha uzun süre gerekir.",3,
  "Daha çok su kalacağını yazıp ısı ile ilişkilendirmeyen cevap 2 puan; yalnız \"daha geç biter\" diyen cevap 1 puan."),
 ("Ocağın alevi büyütülseydi suyun sıcaklığının ve buharlaşan su miktarının nasıl değişeceğini açıklayınız.","Sıcaklık değişmez, kaynama sıcaklığında kalırdı; alınan ısı arttığı için aynı sürede daha çok su buharlaşırdı.",2,
  "İki değişimden yalnız birini doğru yazan cevap 1 puan.")],"P46")
# O11
CIZ["P47"]=cizgiG([0,10,20,30,40,50,60,70,80],[[200,150,100,50,0,0,0,0,0],[400,350,300,250,200,150,100,50,0]],["200 g buz","400 g buz"],"Isıtma süresi (dk)","Kalan buz kütlesi (g)",ylim=(0,440),gen=(5.2,3.0))
o("veri_yorumlama","zor",
"Belediyede çalışan Sevgi Hanım, buz pistinin bakımı için yaptığı bir denemede 0 °C'deki 200 g ve 400 g buzu özdeş ısıtıcılarla eritiyor ve kalan buz kütlesini her 10 dakikada bir ölçüyor.",
[("Her iki kapta 10 dakikada kaç gram buz eridiğini bulunuz ve sonucun iki kapta neden aynı olduğunu açıklayınız.","Her iki kapta da 10 dakikada 50 g buz erimektedir. Isıtıcılar özdeş olduğu için kaplar eşit sürede eşit ısı alır ve aynı madde olduğu için bu ısı eşit kütlede buzu eritir.",3,
  "Değeri doğru okuyup nedenini açıklamayan cevap 1 puan; nedeni özdeş ısıtıcıyla açıklayıp aynı maddeye değinmeyen cevap 2 puan."),
 ("İki kaptaki buzların tamamen erime sürelerini grafikten okuyup karşılaştırınız. Bu sonuç ne gösterir?","200 g buz 40 dakikada, 400 g buz 80 dakikada tamamen erimiştir. Kütle iki katına çıkınca tamamen erimek için gereken ısı da iki katına çıkmıştır.",2,
  "Süreleri doğru okuyup kütleyle ilişkilendirmeyen cevap 1 puan."),
 ("Sevgi Hanım aynı ısıtıcıyla 0 °C'deki 300 g buzu eritseydi tamamen erimesi kaç dakika sürerdi? Açıklayınız.","60 dakika; her 10 dakikada 50 g buz eridiğine göre 300 g buz 6 × 10 = 60 dakikada erir.",2,
  "Sonucu doğru yazıp açıklamayan cevap 1 puan.")],"P47")
# O12
o("gorus_degerlendirme","orta",
"Bir sınıf tartışmasında Okan, \"Bakır 1085 °C'de, alüminyum 660 °C'de erir. Erime sıcaklığı yüksek olduğu için eşit kütleli bakırı erime sıcaklığında tamamen eritmek, alüminyumu eritmekten daha çok ısı gerektirir.\" diyor. Görkem bu görüşe karşı çıkıyor.",
[("Okan'ın görüşündeki kavram yanılgısını açıklayınız.","Okan erime sıcaklığı ile erime için gereken ısıyı karıştırmaktadır. Erime sıcaklığı maddenin hangi sıcaklıkta eridiğini gösterir; erime sıcaklığındaki bir katıyı tamamen eritmek için gereken ısı ise ayrı bir özelliktir ve erime sıcaklığına göre sıralanmaz.",3,
  "İki kavramın karıştırıldığını belirtip farkı açıklamayan cevap 2 puan; yalnız \"Okan yanılıyor\" diyen cevap 0 puan, yalnız \"bakır daha az ısıyla erir\" diyen cevap 1 puan."),
 ("Görkem, görüşünü sınamak için bir deney önermek istiyor. Deneyde ne yapılması ve neyin ölçülmesi gerektiğini kısaca yazınız.","Eşit kütleli bakır ve alüminyum, erime sıcaklıklarına getirildikten sonra özdeş ısıtıcılarla (fırınlarla) ısıtılır ve tamamen erime süreleri ölçülüp karşılaştırılır.",2,
  "Eşit kütle ya da erime sıcaklığından başlatma koşullarından birini atlayan cevap 1 puan.")])
# O13
CIZ["P48"]=tabw(["Malzeme","Erime sıcaklığı (°C)","1 g'ı donarken verdiği ısı (J)"],[["Parafin","58","200"],["Sodyum asetat","58","265"],["Mum yağı","45","150"],["Çikolata yağı","34","160"]],gen=(5.8,2.1),gw=[1.6,1.6,2.4])
o("karar_tercih","zor",
"Bir girişimci olan Hakan Bey, öğrencilerin öğle yemeğini saatlerce ılık tutacak bir sefer tası tasarlıyor. Tasın çeperindeki bölmeye konan malzeme sabah eritilecek, gün boyunca donarken yemeğe ısı verecek. Yemeğin 50-60 °C arasında tutulması isteniyor.",
[("Tablodaki malzemelerden hangilerinin erime sıcaklığı bu iş için uygundur? Gerekçesiyle yazınız.","Parafin ve sodyum asetat; ikisi de 58 °C'de donar, donarken sıcaklıkları sabit kaldığı için yemeği 50-60 °C arasında tutabilirler. Mum yağı ve çikolata yağı daha düşük sıcaklıkta donar, yemeği istenen sıcaklıkta tutamaz.",3,
  "İki uygun malzemeyi seçip gerekçede donma sırasında sıcaklığın sabit kalmasına değinmeyen cevap 2 puan; yalnız bir uygun malzemeyi doğru gerekçeyle seçen cevap 1 puan."),
 ("Uygun iki malzemeden eşit kütlede kullanılacak olanı nedeniyle birlikte belirleyiniz.","Sodyum asetat; 1 g'ı donarken 265 J ısı verir, parafinden (200 J) daha çok ısı verdiği için yemeği daha uzun süre ılık tutar.",2,
  "Doğru malzemeyi seçip tablodaki değerle gerekçelendirmeyen cevap 1 puan."),
 ("Tas daha uzun süre ılık kalsın diye tasarımda başka ne değiştirilebilir? Kütle ile açıklayınız.","Bölmeye konan malzemenin kütlesi artırılabilir; kütle büyüdükçe malzemenin tamamen donarken verdiği ısı da artar ve yemek daha uzun süre ılık kalır.",2,
  "Kütleyi artırmayı önerip verilen ısıyla ilişkilendirmeyen cevap 1 puan.")],"P48")
# O14
GEM["P49"]=("""One panel, a citrus orchard at dawn on a frosty night. Rows of small orange trees with ripe oranges. Fine sprinklers between the rows spray water onto the trees; thin layers of clear ice have formed on the leaves and oranges, glistening. A farmer in a warm coat and boots stands between the rows holding a flashlight and checking the ice on a branch. Frost on the ground, pale blue early-morning light. No text, no numbers.""",[])
o("neden_sonuc","zor",
"Mersin'de narenciye üreticisi Ahmet Bey, don beklenen gecelerde ağaçları ince ince sulayan fıskiyeleri çalıştırıyor. Sabah meyvelerin üstünde ince bir buz tabakası oluşmuş ama meyvelerin içi donmamış oluyor.",
[("Meyvelerin üstündeki su donarken ısı alır mı, verir mi? Bu durumun meyveleri nasıl koruduğunu açıklayınız.","Su donarken ısı verir. Donan su bu ısıyı meyveye ve yaprağa verir; buz tabakası oluştuğu sürece meyvenin yüzeyi 0 °C'de kalır, meyvenin içi daha düşük sıcaklıklara inip donmaz.",3,
  "Donmanın ısı verdiğini yazıp meyvenin korunmasıyla ilişkilendirmeyen cevap 1 puan; ilişkiyi kurup 0 °C'de sabit kalmaya değinmeyen cevap 2 puan."),
 ("Ahmet Bey fıskiyelerin gece boyunca sürekli çalışması gerektiğini söylüyor. Yalnız bir kez sulamanın neden yetmediğini açıklayınız.","Bir kez verilen suyun kütlesi azdır; donarken verebileceği ısı da azdır ve kısa sürede tamamen donar. Fıskiyeler sürekli su verdikçe yeni su donar ve ısı vermeye devam eder.",2,
  "Kütle ile verilen ısı arasında ilişki kurmayan, yalnız \"su biter\" diyen cevap 1 puan."),
 ("Fıskiyelerden püskürtülen su 0 °C'de ve iki katı kütlede olsaydı, tamamı donarken meyvelere verilecek ısının nasıl değişeceğini açıklayınız.","Verilen ısı iki katına çıkardı. Madde aynıdır (su) ve donma sıcaklığındadır; donarken verilen ısı donan suyun kütlesiyle artar.",2,
  "Isının artacağını yazıp bunu donan suyun kütlesine bağlamayan cevap 1 puan.")],"P49")
# O15
CIZ["P50"]=cizgiG([0,2,4,6,8,10],[[0,0,0,0,8,16]],["Buz-su karışımı"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(-2,20),gen=(5.0,2.9))
o("deney_yorumlama","kolay",
"Görkem, 0 °C'deki buz-su karışımını bir ısıtıcıyla ısıtıp sıcaklığını her 2 dakikada bir ölçüyor ve grafiğe geçiriyor.",
[("Karışımdaki buzun tamamı kaçıncı dakikada erimiştir? Grafikten nasıl anladığınızı yazınız.","6. dakikada; 6. dakikaya kadar sıcaklık 0 °C'de sabit kalmış, buz bittikten sonra sıcaklık artmaya başlamıştır.",2,
  "Dakikayı doğru yazıp gerekçe yazmayan cevap 1 puan."),
 ("İlk 6 dakikada karışım ısı almış mıdır? Sıcaklığın değişmemesini açıklayınız.","Almıştır; ısıtıcı sürekli çalışmaktadır. Alınan ısı buzun erimesi için kullanıldığından sıcaklık 0 °C'de sabit kalmıştır.",3,
  "\"Almıştır\" deyip sabit sıcaklığı açıklamayan cevap 1 puan; açıklamayı yapıp ısının buzu eritmek için kullanıldığını belirtmeyen cevap 2 puan."),
 ("Karışımdaki buz miktarı iki katına çıkarılsaydı grafiğin 0 °C'deki yatay bölümünün nasıl değişeceğini açıklayınız.","Yatay bölüm uzardı (yaklaşık 12. dakikaya kadar sürerdi); buzun kütlesi arttığı için tamamen erimesi için daha çok ısı, aynı ısıtıcıyla daha uzun süre gerekir.",2,
  "Uzayacağını yazıp kütle ile gereken ısıyı ilişkilendirmeyen cevap 1 puan.")],"P50")

# ---- çözümlerdeki seçenek harflerini kurucunun dağıttığı son harflere çevir (kur2.py harfler() ile aynı tohum)
def _harf_duzelt():
    import random as _rnd, re as _rx
    L="ABCD"
    def _harfler(n, seed, sabit):
        r=_rnd.Random(seed)
        while True:
            h=list("ABCD"*(n//4+1))[:n]
            for v in sabit.values(): h.remove(v)
            r.shuffle(h)
            for i in sorted(sabit): h.insert(i, sabit[i])
            if all(not (h[i]==h[i-1]==h[i-2]) for i in range(2,n)): return h
    H=_harfler(len(T),KOD,{i:L[x["s"].index(x["dogru"])] for i,x in enumerate(T) if x.get("sira")})
    for x,h in zip(T,H):
        if x.get("sira"): continue
        s=x["s"]; sec=[None]*4; sec[L.index(h)]=s[0]; kal=iter(s[1:])
        for j in range(4):
            if sec[j] is None: sec[j]=next(kal)
        m={L[s.index(t)]:L[j] for j,t in enumerate(sec)}
        x["coz"]=_rx.sub(r"\b([A-D])\b(?=(?: ve [A-D])? (?:seçene|plan))",lambda g:m[g.group(1)],x["coz"])
_harf_duzelt()
