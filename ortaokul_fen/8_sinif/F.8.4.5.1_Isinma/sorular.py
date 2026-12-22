KOD="F.8.4.5.1"; AD="Isınmanın maddenin cinsine, kütlesine ve/veya sıcaklık değişimine bağlı olduğunu deney yaparak keşfeder."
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
SR={"su":"#bbdefb","zeytinyağı":"#fff59d","gliserin":"#f3e5f5","alkol":"#e0f7fa","süt":"#fafafa","kum":"#f0d9a0"}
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
CIZ["P01"]=duzenek([dict(et="K",m=100,sv=.3),dict(et="L",m=200,sv=.5),dict(et="M",m=300,sv=.72)],ust="Her kapta ilk sıcaklık 20 °C; su 50 °C olunca ısıtıcı kapatılıyor.")
q("deney_tasarimi","görselli","kolay",
"Fen kulübündeki Batu, özdeş ısıtıcılar üzerine üç beher yerleştirip içlerine su koyuyor. Her beherdeki suyun sıcaklığının 50 °C'ye çıkması için geçen süreyi ölçecek.\n\n**Batu'nun düzeneğinde değiştirdiği değişken aşağıdakilerden hangisidir?**",
["Suyun kütlesi","Maddenin cinsi","Suyun ilk sıcaklığı","Isıtıcının gücü"],
[None,"Üç beherde de su vardır; maddenin cinsi değiştirilmemiştir.",
 "Her beherde ilk sıcaklık 20 °C'dir; sabit tutulmuştur.",
 "Düzenekte özdeş ısıtıcılar kullanılmıştır; ısıtıcının gücü kontrol değişkenidir."],
"Düzenekte K, L ve M beherlerinde sırasıyla 100 g, 200 g ve 300 g su vardır; değişen tek şey suyun kütlesidir. Maddenin cinsi (su), ilk sıcaklık (20 °C), son sıcaklık (50 °C) ve ısıtıcılar aynı tutulmuştur. Bu yüzden deney, ısınmanın kütleye bağlı olup olmadığını araştırır; ölçülen süre bağımlı değişkendir.","P01")
# 2
CIZ["P02"]=tabw(["Kap","Suyun kütlesi (g)","İlk sıcaklık (°C)","Son sıcaklık (°C)","Isıtma süresi (dk)"],[["K","100","20","50","2"],["L","200","20","50","4"],["M","300","20","50","6"]],gen=(6,1.9),gw=[.6,1.3,1.2,1.2,1.3])
q("deney_yorumlama","tablolu","kolay",
"Özdeş ısıtıcılarla yapılan bir deneyin sonuçları tabloya yazılmıştır. Özdeş ısıtıcılar eşit sürede eşit miktarda ısı vermektedir.\n\n**Tablodaki sonuçlardan çıkarılabilecek en uygun yargı aşağıdakilerden hangisidir?**",
["Aynı maddenin sıcaklığını eşit miktarda artırmak için kütle arttıkça daha çok ısı gerekir.",
 "Kütlesi büyük olan su, ısıtıldığında daha yüksek bir sıcaklığa çıkar.",
 "Suyun sıcaklığını artırmak için gereken ısı kütlesinden etkilenmez.",
 "Farklı maddelerin sıcaklığını eşit miktarda artırmak için farklı miktarda ısı gerekir."],
[None,"Üç kaptaki su da aynı son sıcaklığa (50 °C) çıkarılmıştır; kütle son sıcaklığı değil, gereken süreyi değiştirmiştir.",
 "Kütle arttıkça ısıtma süresi 2 dakikadan 6 dakikaya çıkmıştır; gereken ısı kütleden etkilenmiştir.",
 "Yargı bilimsel olarak doğrudur ama deneyde yalnız su kullanılmıştır; maddenin cinsi sınanmamıştır."],
"Tabloda üç kapta da aynı madde (su) 20 °C'den 50 °C'ye ısıtılmış, değişen yalnız kütle olmuştur. Kütle 100 g'dan 300 g'a çıktıkça ısıtma süresi 2 dakikadan 6 dakikaya çıkmıştır; özdeş ısıtıcılar eşit sürede eşit ısı verdiğine göre büyük kütle daha çok ısı almıştır. D seçeneği doğru bir bilgidir ama bu deneyin verileriyle desteklenemez.","P02")
# 3
CIZ["P03"]=cizgiG([0,1,2,3,4,5],[[20,24,28,32,36,40],[20,30,40,50,60,70],[20,28,36,44,52,60]],["Su","Zeytinyağı","Gliserin"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(0,80),gen=(5.2,3.1))
q("veri_yorumlama","grafikli","orta",
"Bir laboratuvar teknisyeni, eşit kütleli su, zeytinyağı ve gliserini özdeş ısıtıcılarla ısıtıp sıcaklıklarını her dakika ölçüyor.\n\n**Grafiğe göre bu üç sıvının sıcaklığını 20 °C artırmak için gereken ısının büyükten küçüğe sıralaması hangisidir?**",
["Su > Gliserin > Zeytinyağı","Zeytinyağı > Gliserin > Su","Gliserin > Su > Zeytinyağı","Su = Gliserin = Zeytinyağı"],
[None,"Sıcaklığı en hızlı artan sıvı en çok ısı alan sanılmıştır; oysa en az süre, en az ısı demektir.",
 "Gliserinin sıcaklığı 20 °C'yi 2,5 dakikada, suyunki 5 dakikada artırır; su gliserinden daha çok ısı ister.",
 "Sıvılar eşit sürede eşit ısı alır ama sıcaklık artışları farklıdır; 20 °C artış için gereken süreler eşit değildir."],
"Özdeş ısıtıcılar eşit sürede eşit ısı verdiği için gereken ısı, geçen süreyle karşılaştırılır. Grafikte 20 °C'lik artış (20 °C'den 40 °C'ye) zeytinyağında 2 dakikada, gliserinde 2,5 dakikada, suda 5 dakikada gerçekleşmiştir. En uzun süre, yani en çok ısı su için gerekir; en az ısı ise zeytinyağı için gerekir. B seçeneği sıralamayı ters kuran öğrenciyi yakalar.","P03")
# 4
GEM["P04"]=("""One panel, a sunny beach at noon in summer, side view. On the left, dry pale sand; a barefoot boy hops on tiptoe on the sand with a pained expression, lifting one foot, clearly because the sand is very hot (a faint shimmer above the sand). On the right, the same boy's sister stands relaxed and smiling ankle-deep in the calm sea water at the shoreline, clearly feeling cool. The sun is high in a clear sky above both. No text, no numbers, no thermometers.""",[])
q("neden_sonuc","görselli","kolay",
"Yaz tatilinde öğle saatinde sahile inen iki kardeşin yaşadıkları resimde gösterilmiştir. Kum ve deniz suyu sabahtan beri aynı güneş ışığını almaktadır.\n\n**Resimdeki durumun nedeni aşağıdakilerden hangisidir?**",
["Kumun öz ısısı suyunkinden küçük olduğu için kumun sıcaklığı daha çabuk artar.",
 "Güneş kuma, deniz suyuna verdiğinden daha çok ısı verir.",
 "Deniz suyunun öz ısısı kumunkinden küçük olduğu için su geç ısınır.",
 "Kumun kütlesi deniz suyunun kütlesinden büyük olduğu için kum daha çok ısınır."],
[None,"Kum ile deniz aynı güneş ışığını almaktadır; aradaki fark aldıkları ısıdan değil, maddenin cinsinden kaynaklanır.",
 "Suyun öz ısısı kumunkinden büyüktür; öz ısı büyükse sıcaklık daha geç artar.",
 "Denizin kütlesi kumdan çok daha büyüktür; ayrıca fark kütleden değil maddenin cinsinden kaynaklanır."],
"Resimde çocuk sıcak kumda ayağını yerden kaldırırken kardeşi denizde rahatça durmaktadır. Kum ile su aynı güneş ışığını almasına rağmen kumun sıcaklığı çok daha fazla artmıştır. Bunun nedeni maddelerin cinsine bağlı bir özellik olan öz ısıdır: suyun öz ısısı büyük, kumunki küçüktür; öz ısısı küçük olan kum aynı ısıyla daha çok ısınır.","P04")
# 5
q("hata_bulma","bağlam","orta",
"Berra, \"Isınma maddenin cinsine bağlıdır.\" yargısını sınamak için bir beherde 100 g su, ötekinde 200 g zeytinyağını özdeş ısıtıcılarla 3 dakika ısıtıyor. Zeytinyağının sıcaklığının daha az arttığını görünce \"Zeytinyağının öz ısısı suyunkinden büyüktür.\" sonucuna varıyor.\n\n**Berra'nın deneyindeki hata aşağıdakilerden hangisidir?**",
["Maddelerin cinsiyle birlikte kütlelerini de değiştirmiştir.",
 "Isıtma süresini iki beherde eşit tutmuştur.",
 "İki beheri özdeş ısıtıcılarla ısıtmıştır.",
 "Sıcaklık artışını termometreyle ölçmüştür."],
[None,"Isıtma süresinin eşit olması iki sıvının eşit ısı almasını sağlar; doğru bir uygulamadır.",
 "Özdeş ısıtıcı kullanmak eşit sürede eşit ısı verilmesini sağlar; deneyin doğru bir parçasıdır.",
 "Sıcaklık değişimi termometreyle ölçülür; bu bir hata değildir."],
"Maddenin cinsinin etkisini görmek için yalnız cins değişmeli; kütle, ısıtıcı ve süre aynı tutulmalıdır. Berra zeytinyağının kütlesini suyun iki katı almıştır; zeytinyağının sıcaklığının az artması kütlesinin büyük olmasından da kaynaklanabilir. İki değişken birlikte değiştiği için Berra'nın vardığı sonuç güvenilir değildir; eşit kütleli zeytinyağının sıcaklığı aslında sudan daha çok artar.")
# 6
CIZ["P05"]=duzenek([dict(et="K",m=100,sv=.35,alt="100 g su\n20 °C → 30 °C"),dict(et="L",m=100,sv=.35,alt="100 g su\n20 °C → 50 °C"),dict(et="M",m=300,sv=.75,alt="300 g su\n20 °C → 30 °C")],gen=(5.4,3.0))
q("karsilastirma","görselli","orta",
"Ece, özdeş ısıtıcılar üzerindeki üç beherdeki suyu ısıtıyor ve her beheri, altında yazan son sıcaklığa ulaşınca ısıtıcıdan alıyor. Sonra beherleri aldıkları ısıya göre dizmek istiyor.\n\n**Beherlerdeki suların aldığı ısıların doğru sıralaması hangisidir?**",
["K < L = M","K = M < L","K = L < M","K < L < M"],
[None,"Yalnız sıcaklık değişimine bakılmıştır; K ile M aynı miktarda ısınsa da M'nin kütlesi üç kat büyüktür.",
 "Yalnız kütleye bakılmıştır; K ile L'nin kütlesi eşittir ama L'nin sıcaklığı üç kat fazla artmıştır.",
 "M'deki büyük kütlenin tek başına belirleyici olduğu sanılmıştır; L'deki üç kat sıcaklık artışı bu farkı dengeler."],
"L'nin kütlesi K'ninkine eşittir ama sıcaklık artışı üç katıdır (30 °C ve 10 °C); L, K'nin üç katı ısı almıştır. M'nin sıcaklık artışı K'ninkine eşittir ama kütlesi üç katıdır (300 g ve 100 g); M de K'nin üç katı ısı almıştır. Bu yüzden L ile M eşit, K onlardan az ısı almıştır.","P05",kurgu="KG1",islev="Öğrenci kütle ve sıcaklık değişimi bilgisini yalnız görselden alır.")
# 7
CIZ["P06"]=tabw(["Deneme","Madde","Kütle (g)","Sıcaklık artışı (°C)","Isıtma süresi (dk)"],[["1","Su","100","20","4"],["2","Zeytinyağı","100","20","2"],["3","Su","200","20","8"],["4","Su","300","20","12"]],gen=(6,2.1),gw=[.8,1.2,.9,1.5,1.4])
q("hipotez_sinama","tablolu","orta",
"Sinan, \"Bir maddenin sıcaklığını artırmak için gereken ısı yalnız maddenin kütlesine bağlıdır.\" hipotezini sınamak için özdeş ısıtıcılarla dört deneme yapıyor.\n\n**Tablodaki denemelerden hangi ikisi Sinan'ın hipotezini çürütmek için yeterlidir?**",
["1 ve 2","1 ve 3","2 ve 3","3 ve 4"],
[None,"1 ve 3'te madde ve sıcaklık artışı aynıdır; kütle artınca süre de artmıştır. Bu çift hipotezle çelişmez.",
 "2 ve 3'te kütlesi büyük olan daha uzun ısıtılmıştır; bu sonuç hipotezle çelişmez, maddeler farklı olsa da hipotezi çürütmez.",
 "3 ve 4'te yalnız kütle değişmiş ve süre kütleyle artmıştır; sonuç hipotezle uyumludur."],
"Hipotez \"yalnız kütle\" dediği için, kütlesi ve sıcaklık artışı aynı olduğu hâlde farklı miktarda ısı gerektiren iki deneme onu çürütür. 1 ve 2. denemelerde kütle (100 g) ve sıcaklık artışı (20 °C) aynıdır ama su 4 dakika, zeytinyağı 2 dakika ısıtılmıştır; fark maddenin cinsinden kaynaklanır. Diğer çiftlerde kütlesi büyük olan her zaman daha uzun ısıtıldığı için sonuçlar hipotezle çelişmez.","P06",sira=True,dogru="1 ve 2")
# 8
q("varsayim","bağlam","kolay",
"Tuğba Hanım her sabah çaydanlığa 1 litre su koyup ocağın aynı gözünde aynı alevle kaynatıyor; su yaklaşık 6 dakikada kaynıyor. Bir sabah misafirleri olduğu için çaydanlığa 2 litre su koyuyor.\n\n**Bu sabah suyun kaynama süresi için ne beklenir?**",
["Süre uzar; çünkü daha büyük kütledeki suyun sıcaklığını aynı miktarda artırmak için daha çok ısı gerekir.",
 "Süre kısalır; çünkü çok su ısıyı daha iyi tutar ve daha çabuk kaynar.",
 "Süre değişmez; çünkü suyun kaynama sıcaklığı miktarına bağlı değildir.",
 "Süre değişmez; çünkü ocağın alevi değiştirilmemiştir."],
[None,"Çok suyun ısıyı tutması kaynamayı hızlandırmaz; aynı alev daha büyük kütleyi daha uzun sürede ısıtır.",
 "Kaynama sıcaklığının aynı kalması doğrudur ama o sıcaklığa ulaşmak için gereken ısı kütleyle artar.",
 "Alev aynıysa birim zamanda verilen ısı aynıdır; daha çok ısı gerektiği için süre uzar."],
"Suyun 20 °C'den kaynama sıcaklığına çıkması için gereken ısı, aynı madde ve aynı sıcaklık değişiminde kütleyle artar. 2 litre suyun kütlesi 1 litreninkinin iki katıdır; aynı alev birim zamanda aynı ısıyı verdiği için kaynama süresi uzar. C seçeneği güçlü bir çeldiricidir: kaynama sıcaklığı değişmez ama bu sıcaklığa ulaşmak için gereken ısı değişir.")
# 9
def _kaplar():
    def f(ax):
        ax.set_xlim(0,10.2); ax.set_ylim(-1.3,4.6); ax.set_aspect("equal"); ax.axis("off")
        for i,(w,sv,et) in enumerate(((.8,2.4,"1"),(1.6,1.2,"2"),(2.4,.8,"3"))):
            x=.4+i*3.3
            ax.add_patch(Rectangle((x,0),w,sv,fc="#64b5f6",ec="none")); ax.plot([x,x,x+w,x+w],[3.2,0,0,3.2],c="#37474f",lw=1.8)
            ax.add_patch(Rectangle((x+w/2-.15,3.6),.3,.35,fc="#90a4ae",ec="#37474f")); ax.plot([x+w/2,x+w/2],[3.55,sv+.05],c="#1e88e5",lw=2.2,ls=(0,(2,1)))
            ax.text(x+w/2,-.2,et+". kap",ha="center",va="top",fontsize=9.5,weight="bold")
        ax.text(5.1,-.85,"Üç musluktan 1 dakika boyunca eşit miktarda su akıtılmıştır.",ha="center",va="top",fontsize=9)
    return (f,(5.6,3.2))
CIZ["P07"]=_kaplar()
q("model_benzetme","görselli","zor",
"Fen öğretmeni Oya Hanım, ısınmayı anlatmak için tabanları farklı genişlikte üç kap kullanıyor. Eşit sürede eşit miktarda su akıtan musluklar ısıtıcıları, kaplardaki su yüksekliği maddenin sıcaklığını temsil ediyor.\n\n**Bu modelde kabın taban genişliği aşağıdakilerden hangisini temsil eder?**",
["Maddenin 1 °C ısınması için gereken ısıyı","Isıtıcının verdiği ısı miktarını","Maddenin ilk sıcaklığını","Maddenin ısıtılma süresini"],
[None,"Isıtıcının verdiği ısı, musluktan akan su miktarıyla temsil edilir; musluklar özdeştir.",
 "İlk sıcaklık, kapların başlangıçtaki su yüksekliği olurdu; kaplar boş başlamıştır.",
 "Isıtma süresi muslukların açık kaldığı süredir; üç kapta da 1 dakikadır."],
"Modelde eşit miktarda su (ısı) alan kaplardan geniş olanda su yüksekliği (sıcaklık) daha az yükselmiştir. Bir maddenin kütlesi ya da öz ısısı büyüdükçe, aynı ısıyla sıcaklığı daha az artar; bu da 1 °C artış için daha çok ısı gerektiği anlamına gelir. Taban genişliği bu niceliği, yani maddenin sıcaklığını 1 °C artırmak için gereken ısıyı temsil eder. B seçeneği modelde musluğun rolünü kapın rolüyle karıştırır.","P07")
# 10
q("gorus_degerlendirme","bağlam","orta",
"Bir deneyde eşit kütleli su ve zeytinyağı özdeş ısıtıcılarla 3 dakika ısıtılmıştır. Öğrenciler sonuçlar hakkında tahminde bulunuyor.\nCan: \"İki sıvı da 3 dakikada eşit miktarda ısı almıştır.\"\nDeniz: \"Sıcaklığı daha çok artan sıvı daha çok ısı almıştır.\"\nEfe: \"Zeytinyağının öz ısısı daha küçük olduğu için sıcaklığı sudan daha çok artar.\"\n\n**Hangi öğrencilerin tahmini doğrudur?**",
["Can ve Efe","Yalnız Can","Deniz ve Efe","Can ve Deniz"],
[None,"Efe'nin tahmini de doğrudur; eşit kütle ve eşit ısıda öz ısısı küçük olan sıvının sıcaklığı daha çok artar.",
 "Deniz ısı ile sıcaklığı karıştırmaktadır; özdeş ısıtıcılarla eşit sürede iki sıvı eşit ısı alır.",
 "Can'ın tahmini doğrudur ama Deniz'in tahmini Can'ınkiyle çelişir; eşit ısı alan sıvıların sıcaklık artışı farklı olabilir."],
"Özdeş ısıtıcılar eşit sürede eşit ısı verir; bu nedenle iki sıvı da 3 dakikada eşit ısı alır ve Can haklıdır. Aynı ısı, kütleleri eşit olan bu iki sıvıda farklı sıcaklık artışına yol açar; öz ısısı küçük olan zeytinyağının sıcaklığı daha çok artar, Efe de haklıdır. Deniz, sıcaklık artışının büyük olmasını daha çok ısı alma sanmıştır; ısı ile sıcaklık farklı kavramlardır.")
# 11
q("onculu","öncüllü","kolay",
"Öz ısı kavramını çalışan Melis, defterine şu bilgileri yazıyor:\n\nI. Öz ısı, maddeler için ayırt edici bir özelliktir.\nII. Bir maddenin kütlesi artırılırsa öz ısısı da artar.\nIII. Eşit kütleli iki maddeden öz ısısı büyük olanın sıcaklığını 1 °C artırmak için daha çok ısı gerekir.\n\n**Melis'in yazdığı bilgilerden hangileri doğrudur?**",
["I ve III","Yalnız I","I ve II","II ve III"],
[None,"III de doğrudur; öz ısı büyükse eşit kütlede 1 °C artış için daha çok ısı gerekir.",
 "II yanlıştır; öz ısı maddenin cinsine bağlıdır, kütleyle değişmez.",
 "II yanlıştır; bir bardak suyun da bir kova suyun da öz ısısı aynıdır."],
"Öz ısı, 1 g maddenin sıcaklığını 1 °C artırmak için gereken ısıdır ve her madde için farklıdır; bu yüzden ayırt edici bir özelliktir (I). Kütle artınca maddenin sıcaklığını artırmak için gereken toplam ısı artar ama öz ısı değişmez (II yanlış). Eşit kütleli maddelerden öz ısısı büyük olanın sıcaklığını 1 °C artırmak için daha çok ısı gerekir (III).")
# 12
q("olumsuz_kok","bağlam","kolay",
"Tolga, farklı sıvıların ısınmasını karşılaştırmak için su, süt ve zeytinyağını özdeş ısıtıcılarla ısıtacak ve her birinin sıcaklığının 20 °C artması için geçen süreyi ölçecek.\n\n**Tolga'nın deneyinde aşağıdakilerden hangisini sabit tutmasına <u>gerek yoktur</u>?**",
["Sıvıların cinsini","Sıvıların kütlesini","Sıvıların ilk sıcaklığını","Isıtıcıların gücünü"],
[None,"Kütle değişirse süre farkı kütleden de kaynaklanabilir; kütle sabit tutulmalıdır.",
 "İlk sıcaklıklar farklı olursa sıvılar farklı koşullarda ısıtılmış olur; ilk sıcaklık eşit tutulmalıdır.",
 "Isıtıcıların gücü farklı olursa sıvılar eşit sürede farklı ısı alır; güç sabit tutulmalıdır."],
"Tolga'nın araştırdığı değişken sıvıların cinsidir; bağımsız değişken olduğu için bilerek değiştirilir, sabit tutulmaz. Kütle, ilk sıcaklık ve ısıtıcıların gücü ise ölçülen süreyi etkileyebileceği için sabit tutulması gereken kontrol değişkenleridir. Bağımsız değişkeni sabit tutan bir deneyde araştırılan etki görülemez.")
# 13
CIZ["P08"]=duzenek([dict(et="K",m=100,madde="su",sv=.35,isitici="500 W"),dict(et="L",m=100,madde="zeytinyağı",sv=.4,isitici="500 W"),
                    dict(et="M",m=200,madde="zeytinyağı",sv=.75,isitici="500 W"),dict(et="N",m=100,madde="su",sv=.35,isitici="1000 W")],gen=(6.2,2.6))
q("deney_tasarimi","görselli","orta",
"Kimya öğretmeni İpek Hanım, öğrencilerine sıvılarla dört düzenek hazırlıyor. Her düzenekteki sıvının ilk sıcaklığı 20 °C'dir ve ısıtıcıların güçleri altlarında yazmaktadır.\n\n**Isınmanın maddenin cinsine bağlı olduğunu göstermek için hangi iki düzenek karşılaştırılmalıdır?**",
["K ve L","K ve M","L ve M","K ve N"],
[None,"K ile M'de hem maddenin cinsi hem kütlesi farklıdır; iki değişken birlikte değişmiştir.",
 "L ile M'de madde aynıdır (zeytinyağı); değişen kütledir, bu çift kütlenin etkisini gösterir.",
 "K ile N'de madde ve kütle aynıdır; değişen ısıtıcının gücüdür, maddenin cinsi sınanmaz."],
"Maddenin cinsinin etkisini görmek için yalnız cins değişmeli; kütle, ilk sıcaklık ve ısıtıcı aynı olmalıdır. K'de 100 g su, L'de 100 g zeytinyağı vardır ve ikisi de 500 W'lık ısıtıcıdadır; değişen tek şey maddenin cinsidir. L-M çifti kütlenin etkisini, K-N çifti ise ısıtıcı gücünün etkisini gösterir.","P08")
# 14
CIZ["P09"]=cizgiG([0,1,2,3,4],[[20,36,52,68,84],[20,28,36,44,52],[20,24,28,32,36]],["X","Y","Z"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(0,95),gen=(5.0,3.0))
q("veri_yorumlama","grafikli","zor",
"Gizem, kütleleri 100 g, 200 g ve 400 g olan üç beherdeki suyu özdeş ısıtıcılarla ısıtıyor ve beherleri X, Y, Z diye adlandırıyor. Hangi beherde ne kadar su olduğunu not etmeyi unutuyor.\n\n**Grafiğe göre X, Y ve Z beherlerindeki suyun kütleleri sırasıyla hangi seçenekte doğru verilmiştir?**",
["100 g, 200 g, 400 g","400 g, 200 g, 100 g","200 g, 100 g, 400 g","100 g, 400 g, 200 g"],
[None,"Sıcaklığı en hızlı artan suyun kütlesinin en büyük olduğu sanılmıştır; ilişki ters kurulmuştur.",
 "Y'nin sıcaklığı X'inkinden yavaş arttığı için Y'nin kütlesi X'inkinden büyük olmalıdır.",
 "Z en yavaş ısınan sudur; kütlesi en büyük olmalıdır."],
"Özdeş ısıtıcılar eşit sürede eşit ısı verir. Aynı maddeye eşit ısı verildiğinde kütle küçükse sıcaklık daha çok artar. Grafikte 1 dakikada X'in sıcaklığı 16 °C, Y'ninki 8 °C, Z'ninki 4 °C artmıştır; en hızlı ısınan X en küçük kütleli (100 g), en yavaş ısınan Z en büyük kütleli (400 g) sudur. B seçeneği bu ilişkiyi ters kuran öğrenciyi yakalar.","P09")
# 15
CIZ["P10"]=tabw(["","İfade","Ahsen'in cevabı"],[["1","Özdeş ısıtıcılar eşit sürede eşit ısı verir.","D"],["2","Öz ısı maddenin kütlesine bağlıdır.","D"],
  ["3","Eşit kütleli su ve kum eşit ısı alırsa kumun sıcaklığı daha çok artar.","D"],["4","Isı ve sıcaklık aynı kavramdır.","Y"],["5","Kütle arttıkça aynı sıcaklık artışı için gereken ısı azalır.","D"]],gen=(6,2.7),gw=[.35,4,1.1],wr=[3,50,9])
q("dy_dizisi","görselli","kolay",
"Fen dersinde yapılan doğru-yanlış etkinliğinde her doğru cevap 5 puandır; yanlış cevap puan götürmez. Ahsen'in cevapları tabloda gösterilmiştir.\n\n**Ahsen bu etkinlikten kaç puan alır?**",
["10","15","20","25"],
["1, 3 ve 4. cevapların üçü de doğrudur; yalnız ikisi sayılmıştır.",
 None,
 "2. ifadeye verilen D doğru sanılmıştır; öz ısı maddenin cinsine bağlıdır, kütlesine bağlı değildir.",
 "Tüm cevaplar doğru kabul edilmiştir; 2 ve 5. cevaplar yanlıştır."],
"İfadelerin doğru cevapları sırasıyla D, Y, D, Y, Y'dir: öz ısı kütleye bağlı değildir (2), kütle arttıkça gereken ısı azalmaz, artar (5). Ahsen 1, 3 ve 4. ifadeleri doğru, 2 ve 5. ifadeleri yanlış cevaplamıştır. Üç doğru cevap 3 × 5 = 15 puan eder.","P10",sira=True,dogru="15")
# 16
CIZ["P11"]=agac(["Özdeş ısıtıcılar eşit sürede eşit ısı verir.","Öz ısı maddenin kütlesine bağlıdır.","Isıtıcının gücü ısıtılan maddeye bağlıdır.",
 "Bir bardak suyun öz ısısı bir kova suyunkinden küçüktür.","Kütle artınca aynı sıcaklık artışı için daha çok ısı gerekir.",
 "Isı ve sıcaklık aynı kavramdır.","Suyun öz ısısı kumunkinden küçüktür."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P11",kurgu="KG5",
 k="Aşevinde çalışan Gülten Hanım, \"Büyük kazandaki su, çaydanlıktaki sudan geç ısınıyor; çünkü su çoğaldıkça öz ısısı da büyüyor.\" diyor. Gülten Hanım özdeş ocakların eşit sürede eşit ısı verdiğini biliyor.\n\n**Gülten Hanım, tanılayıcı ağaçta bu düşünceyle hangi çıkışa ulaşır?**",
 s=["1",
 "2",
 "3",
 "4"],
 cel=[None,
 "Düşünce yalnız 2. ifadeye uygulanmış, bardak ile kovayı karşılaştıran 4. ifadeye de D diyeceği unutulmuştur.",
 "Gülten Hanım'ın sözü dikkate alınmamış, 2. ifade bilimsel doğruya göre Y sayılmıştır.",
 "2. ifadeye Y dediği ve kütle arttıkça daha az ısı gerektiğini düşündüğü sanılmıştır; sözleri bunu göstermez."],
 coz="Gülten Hanım 1. ifadeye D der. Suyun miktarı artınca öz ısısının da arttığını düşündüğü için 2. ifadeye D der ve 4. ifadeye gelir. Bir bardak suyun öz ısısını bir kovanınkinden küçük sandığından ona da D der ve 1. çıkışa ulaşır. Öz ısı maddenin cinsine bağlıdır; kazanın geç ısınmasının nedeni kütlesinin büyük olmasıdır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="1"))
# 17
CIZ["P12"]=duzenek([dict(et="1",m=100,madde="su",sv=.4,t=35),dict(et="2",m=100,madde="zeytinyağı",sv=.46,t=55)],gen=(4.6,3.2),ust="İkisinin de ilk sıcaklığı 20 °C, ısıtma süresi 3 dakika")
q("neden_sonuc","görselli","orta",
"Bir aşçılık okulunda öğrenciler, eşit kütleli su ve zeytinyağını özdeş ısıtıcılarla aynı anda ısıtıyor. Üç dakika sonra termometreler resimdeki değerleri gösteriyor.\n\n**Termometrelerdeki değerlerin farklı olmasının nedeni aşağıdakilerden hangisidir?**",
["Zeytinyağının öz ısısı suyunkinden küçük olduğu için eşit ısıyla sıcaklığı daha çok artmıştır.",
 "Zeytinyağı 3 dakikada sudan daha çok ısı aldığı için sıcaklığı daha çok artmıştır.",
 "Zeytinyağının kütlesi suyunkinden büyük olduğu için sıcaklığı daha çok artmıştır.",
 "Suyun öz ısısı zeytinyağınınkinden küçük olduğu için suyun sıcaklığı daha az artmıştır."],
[None,"Özdeş ısıtıcılar eşit sürede eşit ısı verir; iki sıvı da eşit ısı almıştır.",
 "Sıvıların kütleleri eşittir (100 g); fark kütleden kaynaklanmaz.",
 "Suyun öz ısısı zeytinyağınınkinden büyüktür; öz ısı küçük olsaydı suyun sıcaklığı daha çok artardı."],
"İki beherde de 100 g sıvı vardır ve özdeş ısıtıcılarla aynı süre ısıtılmışlardır; yani eşit ısı almışlardır. Buna rağmen suyun sıcaklığı 20 °C'den 35 °C'ye, zeytinyağınınki 55 °C'ye çıkmıştır. Kütle ve ısı aynıyken sıcaklık artışını belirleyen maddenin cinsidir: öz ısısı küçük olan zeytinyağı daha çok ısınmıştır. B seçeneği, sıcaklık artışını alınan ısının fazlalığı sanan öğrenciyi yakalar.","P12")
# 18
CIZ["P13"]=tabw(["Madde","Öz ısı (J/g·°C)"],[["Su","4,18"],["Zeytinyağı","1,97"],["Alüminyum","0,90"],["Kum","0,84"],["Bakır","0,39"]],gen=(4.2,2.4),gw=[1.4,1.4])
q("karar_tercih","tablolu","orta",
"Bir mühendis, evleri ısıtan kalorifer sisteminin borularında dolaşacak maddeyi seçiyor. Bu madde kazanda ısıtılıp peteklere gelecek ve soğurken odaya olabildiğince çok ısı verecek. Mühendisin elindeki seçeneklerin öz ısıları tablodadır.\n\n**Eşit kütle ve eşit sıcaklık düşüşünde odaya en çok ısıyı verecek madde hangisidir?**",
["Su","Zeytinyağı","Alüminyum","Bakır"],
[None,"Zeytinyağının öz ısısı suyunkinin yarısından azdır; aynı sıcaklık düşüşünde daha az ısı verir.",
 "Alüminyumun öz ısısı küçüktür; ayrıca katı olduğu için borularda dolaşamaz.",
 "Bakır en küçük öz ısıya sahiptir; aynı sıcaklık düşüşünde en az ısıyı verir."],
"Bir maddenin sıcaklığı 1 °C değişirken alıp verdiği ısı öz ısısıyla ilgilidir; eşit kütle ve eşit sıcaklık değişiminde öz ısısı büyük olan madde daha çok ısı verir. Tabloda en büyük öz ısı 4,18 J/g·°C ile suya aittir. Bu yüzden kalorifer sistemlerinde su kullanılır; D seçeneği metallerin iyi iletken olmasını ısı depolama ile karıştıran öğrenciyi yakalar.","P13",sira=True,dogru="Su")
# 19
CIZ["P14"]=cizgiG([0,4,8,12,16,20,24],[[18,17,21,25,26,22,19],[8,6,18,30,32,20,11]],["Kıyı kenti","İç kesimdeki kent"],"Günün saati","Hava sıcaklığı (°C)",ylim=(0,38),gen=(5.2,3.0))
q("varsayim","grafikli","zor",
"Aynı enlemde bulunan, biri deniz kıyısında öteki iç kesimde iki kentte bir yaz gününde hava sıcaklığı ölçülüyor. İki kent aynı miktarda güneş ışığı almaktadır.\n\n**Kıyı kentinin yanındaki deniz olmasaydı ve kentin çevresi kuru toprakla kaplı olsaydı kentin sıcaklık grafiği nasıl değişirdi?**",
["Gündüz sıcaklıklar daha çok yükselir, gece daha çok düşerdi.",
 "Gündüz ve gece sıcaklıkları birbirine daha da yaklaşırdı.",
 "Gündüz sıcaklıklar düşer, gece sıcaklıklar yükselirdi.",
 "Grafik değişmezdi; çünkü iki kent aynı güneş ışığını alır."],
[None,"Gün içindeki sıcaklık farkını azaltan, suyun büyük öz ısısıdır; deniz olmazsa fark büyür.",
 "Bu değişim denizin etkisinin arttığı duruma uyar; deniz kalkarsa tersi olur.",
 "Aynı güneş ışığı öz ısısı küçük olan toprağı daha çok ısıtır; grafik iç kentinkine benzer."],
"Grafikte iç kentte sıcaklık gün içinde 6 °C ile 32 °C arasında, kıyı kentinde 17 °C ile 26 °C arasında değişmektedir. Suyun öz ısısı büyük olduğu için deniz aynı güneş ışığıyla az ısınır ve geceleri yavaş soğur; bu da kıyıdaki sıcaklık değişimini küçültür. Deniz yerine öz ısısı küçük kuru toprak olsaydı kıyı kentinin grafiği iç kentinkine benzer, gündüz daha sıcak ve gece daha soğuk olurdu.","P14")
# 20
CIZ["P15"]=tabw(["Metal (100 g)","20 °C'den 40 °C'ye çıkma süresi (s)"],[["Alüminyum","90"],["Demir","45"],["Bakır","39"]],gen=(4.6,1.7),gw=[1.4,2.4])
q("karsilastirma","tablolu","orta",
"Bir metal atölyesinde çalışan Koray, eşit kütleli üç metal bloğu özdeş ısıtıcılarla ısıtıyor ve her bloğun sıcaklığının 20 °C'den 40 °C'ye çıkma süresini ölçüyor.\n\n**Tablodaki sonuçlara göre metallerin öz ısıları büyükten küçüğe nasıl sıralanır?**",
["Alüminyum > Demir > Bakır","Bakır > Demir > Alüminyum","Demir > Alüminyum > Bakır","Alüminyum = Demir = Bakır"],
[None,"En kısa sürede ısınan metalin öz ısısının en büyük olduğu sanılmıştır; ilişki ters kurulmuştur.",
 "Demir 45 saniyede, alüminyum 90 saniyede ısınmıştır; alüminyum daha çok ısı almıştır.",
 "Metallerin kütlesi ve sıcaklık artışı eşittir ama süreleri farklıdır; öz ısıları eşit olamaz."],
"Metallerin kütleleri ve sıcaklık artışları (20 °C) eşit olduğuna göre süre farkı maddenin cinsinden, yani öz ısıdan kaynaklanır. Özdeş ısıtıcılarla daha uzun ısıtılan madde daha çok ısı almıştır; öz ısısı daha büyüktür. Süreler alüminyum 90 s, demir 45 s, bakır 39 s olduğuna göre sıralama Alüminyum > Demir > Bakır'dır. B seçeneği ilişkiyi ters kuran öğrenciyi yakalar.","P15")
# 21
CIZ["P16"]=tabw(["Isıtma süresi (dk)","0","1","2","3","4"],[["Suyun sıcaklığı (°C)","20","26","32","38","44"]],gen=(5.6,1.2),gw=[2.2,.7,.7,.7,.7,.7])
q("deney_yorumlama","tablolu","kolay",
"Hasan, 250 g suyu bir ısıtıcıyla ısıtırken her dakika sıcaklığını ölçüp tabloya yazıyor. Isıtıcı her dakika eşit miktarda ısı vermektedir.\n\n**Tablodaki ölçümlerden çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Suya verilen ısı arttıkça suyun sıcaklık değişimi de artar.",
 "Suyun kütlesi arttıkça sıcaklığı daha yavaş artar.",
 "Suyun öz ısısı ısıtıldıkça artar.",
 "Suyun sıcaklığı her dakika iki katına çıkar."],
[None,"Deneyde kütle değiştirilmemiştir (250 g); kütlenin etkisi bu verilerle görülemez.",
 "Öz ısı maddenin cinsine bağlıdır ve ısıtmayla değişmez; sıcaklık her dakika eşit miktarda artmıştır.",
 "Sıcaklık her dakika 6 °C artmıştır; iki katına çıkmamıştır (20, 26, 32...)."],
"Isıtıcı her dakika eşit ısı verdiğine göre süre arttıkça suya verilen ısı da artar. Tabloda suyun sıcaklığı her dakika 6 °C artmış; 1 dakikada 6 °C, 4 dakikada 24 °C değişmiştir. Buna göre aynı kütledeki suya verilen ısı arttıkça sıcaklık değişimi de artar; ısınma sıcaklık değişimiyle ilişkilidir.","P16")
# 22
q("surec_siralama","bağlam","kolay",
"Okul laboratuvarında öğrenciler eşit kütleli su ve sütün ısınmasını karşılaştıracaktır. Öğretmenin tahtaya yazdığı adımlar karışık verilmiştir:\nI. Isıtıcıları aynı anda çalıştırıp kronometreyi başlatmak\nII. Terazi ile iki behere eşit kütlede su ve süt koymak\nIII. İki sıvının ilk sıcaklığını termometreyle ölçmek\nIV. Belirli bir süre sonra iki sıvının son sıcaklığını ölçmek\n\n**Deneyin doğru uygulama sırası aşağıdakilerden hangisidir?**",
["II, III, I, IV","III, II, I, IV","II, I, III, IV","I, II, III, IV"],
[None,"Sıvılar beherlere konmadan ilk sıcaklıkları ölçülemez; önce kütleler ölçülüp sıvılar konmalıdır.",
 "Isıtma başladıktan sonra ölçülen sıcaklık ilk sıcaklık olmaz; ilk sıcaklık ısıtmadan önce ölçülür.",
 "Isıtıcılar sıvılar konmadan ve ilk sıcaklıklar ölçülmeden çalıştırılmıştır."],
"Önce terazi ile eşit kütlede su ve süt behere konur (II), ardından ısıtmaya başlamadan ilk sıcaklıklar ölçülür (III). Isıtıcılar aynı anda çalıştırılıp kronometre başlatılır (I) ve belirli bir süre sonra son sıcaklıklar ölçülür (IV). C seçeneğini işaretleyen öğrenci, ilk sıcaklığın ısıtmadan önce ölçülmesi gerektiğini gözden kaçırmıştır.")
# 23
CIZ["P17"]=duzenek([dict(et="K",m=100,madde="su",sv=.35,isitici="500 W",alt="100 g su\nilk sıcaklık 20 °C"),dict(et="L",m=200,madde="su",sv=.7,isitici="1000 W",alt="200 g su\nilk sıcaklık 20 °C")],gen=(4.4,3.0))
q("hata_bulma","görselli","orta",
"Defne, kütlenin ısınmaya etkisini araştırmak için iki düzenek kuruyor. İki beherdeki suyun 3 dakika sonra aynı sıcaklığa ulaştığını görünce \"Kütle ısınmayı etkilemez.\" sonucuna varıyor.\n\n**Defne'nin düzeneğindeki hata aşağıdakilerden hangisidir?**",
["Kütle değiştirilirken ısıtıcıların gücü de değiştirilmiştir.",
 "İki beherde aynı cins sıvı kullanılmıştır.",
 "Suların ilk sıcaklıkları eşit tutulmuştur.",
 "Isıtma süresi iki beherde eşit tutulmuştur."],
[None,"Kütlenin etkisini görmek için aynı cins sıvı kullanılmalıdır; bu doğru bir uygulamadır.",
 "İlk sıcaklıkların eşit olması kontrol değişkenidir; doğru bir uygulamadır.",
 "Eşit süre, eşit güçteki ısıtıcılarla eşit ısı verilmesini sağlar; sorun sürede değil ısıtıcıdadır."],
"Düzenekte K'deki 100 g su 500 W'lık, L'deki 200 g su 1000 W'lık ısıtıcıdadır. Güçlü ısıtıcı aynı sürede iki kat ısı verdiği için L'deki büyük kütle daha çok ısı almış ve iki su aynı sıcaklığa çıkmıştır. Kütlenin etkisini görmek için özdeş ısıtıcılar kullanılmalıdır; Defne'nin vardığı sonuç bu hata yüzünden yanlıştır.","P17")
# 24
CIZ["P18"]=cizgiG([0,1,2,3,4],[[20,35,50,65,80],[20,27,34,41,48]],["K sıvısı","L sıvısı"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(0,90),gen=(5.0,3.0))
q("olumsuz_kok","grafikli","zor",
"Eşit kütleli K ve L sıvıları özdeş ısıtıcılarla ısıtılmış ve sıcaklıklarının zamanla değişimi grafikte gösterilmiştir. Deney süresince iki sıvı da kaynamamıştır.\n\n**Grafikteki verilerle aşağıdaki yargılardan hangisine <u>ulaşılamaz</u>?**",
["K'nin kaynama sıcaklığı L'ninkinden düşüktür.","K'nin öz ısısı L'ninkinden küçüktür.","İki sıvı eşit sürede eşit ısı almıştır.","L'nin sıcaklığını 28 °C artırmak için K'ninkinden daha uzun süre gerekir."],
[None,"Eşit kütle ve eşit ısıda K'nin sıcaklığı daha çok arttığı için K'nin öz ısısı daha küçüktür; bu yargıya ulaşılır.",
 "Özdeş ısıtıcılar eşit sürede eşit ısı verir; bu yargı doğrudur.",
 "L'nin sıcaklığı 28 °C'yi 4 dakikada, K'ninki yaklaşık 2 dakikada artar; bu yargıya ulaşılır."],
"Grafikte eşit kütleli iki sıvı eşit sürede eşit ısı almış, K'nin sıcaklığı daha hızlı artmıştır; buradan K'nin öz ısısının daha küçük olduğu ve L'yi aynı miktar ısıtmanın daha uzun süreceği sonuçlarına ulaşılır. Sıvılar deney boyunca kaynamadığı için grafikte kaynama sıcaklıklarıyla ilgili hiçbir bilgi yoktur. Öz ısının küçük olması kaynama sıcaklığının düşük olduğunu göstermez.","P18")
# 25

GEM["P70"]=("""One photorealistic panel: a school charity fair table outdoors. Exactly THREE identical small stainless-steel pots, each standing on its own identical small electric hot plate, evenly spaced in three equal columns (left, centre, right). In front of the LEFT pot stands exactly ONE empty drinking glass; in front of the CENTRE pot stand exactly TWO empty drinking glasses; in front of the RIGHT pot stand exactly FOUR empty drinking glasses. All seven glasses are identical, empty and clearly countable, with a drop or two of water left inside. The pots are opaque, so the water inside cannot be seen; no thermometers, no steam, no lids. No people, no text, no numbers, no letters.""",["1. kap","2. kap","3. kap"])
q("gorus_degerlendirme","görselli","orta",
"Kermes için su ısıtan öğrenciler, özdeş çelik kaplara önlerindeki bardaklar dolusu su boşaltıyor ve özdeş ocakları aynı anda açıyor. Suların ilk sıcaklığı aynıdır; 1. kaptaki su 4 dakikada 20 °C ısınıyor.\nNil: \"2. kaptaki su aynı 4 dakikada yalnız 10 °C ısınır.\"\nKaan: \"3. kaptaki suyun 20 °C ısınması 16 dakika sürer.\"\nEce: \"3. kap en geç ısınır, çünkü oradaki suyun öz ısısı daha büyüktür.\"\n\n**Hangi öğrencilerin düşünceleri doğrudur?**",
["Nil ve Kaan","Yalnız Nil","Kaan ve Ece","Nil, Kaan ve Ece"],
[None,"Kaan'ın hesabı da doğrudur; dört kat kütle aynı sıcaklık artışı için dört kat süre ister.",
 "Ece kütle ile öz ısıyı karıştırmıştır; ayrıca Nil'in tahmini de doğrudur.",
 "Ece yanılmaktadır; üç kapta da su vardır, öz ısı su miktarıyla değişmez."],
"Boş bardak sayısı kaplardaki su kütlesini gösterir: 1, 2 ve 4 bardak. 2. kapta kütle iki kat olduğundan aynı sürede alınan eşit ısı suyu yarısı kadar, 10 °C ısıtır (Nil doğru). 3. kapta kütle dört kat olduğundan 20 °C artış için 4 × 4 = 16 dakika gerekir (Kaan doğru). Öz ısı maddenin cinsine bağlıdır; üç kapta da su olduğu için aynıdır (Ece yanlış).","P70",kurgu="KG6",islev="Öğrenci kaplardaki su miktarı bilgisini yalnız görselden alır.")
# 26
CIZ["P20"]=tabw(["Sıvı (100 g)","5 dakikadaki sıcaklık artışı (°C)"],[["Su","10"],["Etil alkol","17"],["Zeytinyağı","21"],["Gliserin","17"]],gen=(4.6,2.0),gw=[1.4,2.4])
q("veri_yorumlama","tablolu","orta",
"Bir ilaç fabrikasının laboratuvarında eşit kütleli dört sıvı, özdeş ısıtıcılarla 5 dakika ısıtılıyor ve sıcaklık artışları tabloya yazılıyor.\n\n**Tabloya göre hangi iki sıvının öz ısıları birbirine eşit olabilir?**",
["Etil alkol ve gliserin","Su ve zeytinyağı","Su ve etil alkol","Zeytinyağı ve gliserin"],
[None,"Su ile zeytinyağının sıcaklık artışları en farklı olan iki değerdir (10 °C ve 21 °C).",
 "Suyun sıcaklığı 10 °C, alkolünki 17 °C artmıştır; öz ısıları farklıdır.",
 "Zeytinyağının sıcaklığı 21 °C, gliserininki 17 °C artmıştır; değerler eşit değildir."],
"Sıvıların kütleleri eşittir ve eşit sürede eşit ısı almışlardır; bu durumda öz ısıları eşit olan sıvıların sıcaklık artışları da eşit olur. Tabloda sıcaklık artışları eşit olan sıvılar etil alkol ve gliserindir (17 °C). Bu iki sıvının öz ısıları eşit olabilir; diğer çiftlerde sıcaklık artışları farklı olduğu için öz ısılar da farklıdır.","P20")
# 27
CIZ["P21"]=cizgiG([0,1,2,3],[[20,30,40,50],[20,25,30,35],[20,40,60,80]],["X (100 g su)","Y (200 g su)","Z (100 g sıvı)"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(0,90),gen=(5.0,3.0))
q("onculu","öncüllü","zor",
"Arda, 100 g su, 200 g su ve cinsini bilmediği 100 g sıvıyı özdeş ısıtıcılarla ısıtıyor. Kapları X, Y ve Z diye adlandırıp sıcaklıkları grafiğe geçiriyor.\n\nI. Z sıvısının öz ısısı suyunkinden küçüktür.\nII. X'in sıcaklığı 10 °C artarken geçen sürede Y'nin sıcaklığı 5 °C artar.\nIII. Y'deki suyun öz ısısı X'teki suyunkinden büyüktür.\n\n**Grafikteki verilere göre yargılardan hangileri doğrudur?**",
ONC,
["Z'nin sıcaklığı eşit kütledeki sudan daha hızlı arttığı için I doğrudur; II de doğrudur, eksik seçilmiştir.",None,
 "III yanlıştır; X ve Y'de aynı madde (su) vardır, öz ısı kütleye bağlı değildir.",
 "I doğrudur; eşit kütleli Z, sudan daha hızlı ısındığına göre öz ısısı daha küçüktür. III ise yanlıştır."],
"X ve Z'nin kütleleri eşittir (100 g); eşit sürede eşit ısı aldıkları hâlde Z'nin sıcaklığı dakikada 20 °C, suyunki 10 °C artmıştır, bu yüzden Z'nin öz ısısı daha küçüktür (I). İlk 1 dakikada X'in sıcaklığı 10 °C, Y'ninki 5 °C artmıştır (II). Y ile X'te aynı madde bulunur; Y'nin daha yavaş ısınması kütlesinin büyük olmasındandır, öz ısıları eşittir (III yanlış).","P21",sira=True,dogru="I ve II")
# 28
q("deney_tasarimi","uzun şıklı","zor",
"Nehir, \"Isınma maddenin cinsine bağlıdır.\" hipotezini sınamak istiyor. Elinde su, zeytinyağı, iki beher, iki özdeş ısıtıcı, terazi, iki termometre ve kronometre var.\n\n**Nehir'in hipotezini sınayabileceği en uygun deney planı aşağıdakilerden hangisidir?**",
["Eşit kütlede su ve zeytinyağını aynı ilk sıcaklıktan başlatıp özdeş ısıtıcılarla eşit süre ısıtır, sıcaklık artışlarını karşılaştırırım.",
 "Beherleri ağzına kadar su ve zeytinyağıyla doldurup özdeş ısıtıcılarla eşit süre ısıtır, ulaştıkları son sıcaklıkları karşılaştırırım.",
 "Eşit kütlede su ve zeytinyağını aynı ilk sıcaklıktan başlatıp suyu 2 dakika, zeytinyağını 4 dakika ısıtır, sıcaklık artışlarını karşılaştırırım.",
 "İki behere farklı kütlelerde su koyup özdeş ısıtıcılarla eşit süre ısıtır, iki beherdeki suyun sıcaklık artışlarını karşılaştırırım."],
[None,"Beherleri doldurmak eşit hacim sağlar, eşit kütle sağlamaz; zeytinyağının kütlesi aynı hacimdeki sudan küçüktür.",
 "Isıtma süreleri farklı olursa sıvılar farklı miktarda ısı alır; fark cinsten mi süreden mi kaynaklandı anlaşılmaz.",
 "Bu plan aynı maddeyle yapıldığı için kütlenin etkisini sınar; maddenin cinsi hiç değiştirilmemiştir."],
"Maddenin cinsinin etkisini sınamak için yalnız cins değişmeli, diğer değişkenler sabit tutulmalıdır. A planında kütle terazi ile eşitlenmiş, ilk sıcaklık, ısıtıcı ve süre aynı tutulmuş; yalnız sıvının cinsi değişmiştir. B planında kütleler eşit olmaz, C planında verilen ısı eşit olmaz, D planında ise cins değil kütle değiştirilmiştir.")
# 29
GEM["P22"]=("""One panel, a home kitchen, side view at counter height. Two identical black frying pans stand on two identical gas burners with identical medium blue flames. The left pan contains only a very thin layer of sunflower oil covering the bottom, with a few small bubbles and light shimmer showing it is already hot. The right pan is filled almost to the rim with sunflower oil for deep frying, a basket of raw potato sticks waiting beside it on the counter, and its oil surface is calm with no bubbles. A woman cook stands behind, looking at the right pan with a slightly impatient expression and glancing at a wall clock. No text, no numbers.""",[])
q("neden_sonuc","görselli","kolay",
"Aşçı Pelin Hanım, özdeş iki tavayı aynı anda özdeş ocaklara koyuyor; birine yumurta için biraz, ötekine patates kızartmak için çok yağ dolduruyor. Birkaç dakika sonra tavalar resimdeki gibi görünüyor.\n\n**Az yağın çok yağdan daha önce ısınmasının nedeni aşağıdakilerden hangisidir?**",
["Az yağın kütlesi küçük olduğu için aynı ısıyla sıcaklığı daha çok artar.",
 "Az yağ bulunan tava ocaktan daha çok ısı alır.",
 "Az yağın öz ısısı çok yağınkinden küçüktür.",
 "Çok yağın kaynama sıcaklığı az yağınkinden yüksektir."],
[None,"Ocaklar ve alevler özdeştir; iki tava eşit sürede eşit ısı alır.",
 "İki tavada da aynı yağ vardır; öz ısı maddenin cinsine bağlıdır, miktarına bağlı değildir.",
 "Kaynama sıcaklığı da maddenin miktarına bağlı değildir; fark ısınma hızındadır."],
"Resimde iki tava özdeş ocaklarda aynı büyüklükteki alevle ısıtılmaktadır; eşit sürede eşit ısı alırlar. İki tavada da aynı cins yağ vardır, fark yalnız yağın miktarındadır. Aynı ısı, kütlesi küçük olan yağın sıcaklığını daha çok artırır; C seçeneği öz ısının miktara bağlı olduğunu sanan öğrenciyi yakalar.","P22")
# 30

GEM["P73"]=("""One photorealistic panel: a campsite kitchen counter with exactly FOUR identical transparent glass cooking pots in a row, evenly spaced in four equal columns. Each pot holds clear water and one identical simple glass thermometer with a red liquid column standing in it. From left to right: pot 1 is one quarter full and its red column is very SHORT; pot 2 is one quarter full (same level as pot 1) and its red column is TALL; pot 3 is three quarters full and its red column is very SHORT; pot 4 is three quarters full (same level as pot 3) and its red column is TALL (same height as pot 2). The two water levels and the two column heights must be clearly different and easy to compare. No flames, no steam, no bubbles, no people, no text, no numbers, no scale marks, no letters.""",["K","L","M","N"])
q("karar_tercih","görselli","kolay",
"Kampın aşçısı Bora Bey'in tüpünde çok az gaz kalmış. Sabah, içinde su bulunan dört özdeş tencereden yalnız birini ocağa koyup suyunu kaynatacak; en az gazla kaynayacak olanı arıyor.\n\n**Bora Bey'in hangi tencereyi seçmesi en uygundur?**",
["K","L","M","N"],
["K'de su azdır ama soğuktur; kaynayana kadar L'dekinden daha fazla ısınması gerekir.",None,
 "M'de su hem çok hem soğuktur; kaynaması için en çok ısı gereken tencere budur.",
 "N'de su ılıktır ama miktarı L'dekinin üç katıdır; aynı sıcaklık artışı için daha çok ısı ister."],
"Kaynatmak için gereken ısı, suyun kütlesi ve kaynayana kadarki sıcaklık değişimi küçüldükçe azalır. L'deki su hem az hem de başlangıçta ılıktır; K'de yalnız kütle, N'de yalnız ilk sıcaklık elverişlidir. İki ölçütü birlikte sağlayan L, en az ısıyla ve en az gazla kaynar.","P73",sira=True,dogru="L",kurgu="KG8",islev="Öğrenci su miktarı ve ilk sıcaklık bilgisini yalnız görselden alır.")
# 31
CIZ["P24"]=cizgiG([0,1,2,3],[[20,25,30,35],[20,30,40,50],[20,22.5,25,27.5],[20,40,60,80]],["200 g su (deney)","K","M","N"],"Isıtma süresi (dk)","Sıcaklık (°C)",stil=("-o","--s","--^","--D"),ylim=(0,90),gen=(5.0,3.1))
q("varsayim","grafikli","zor",
"Zeynep, 200 g suyu bir ısıtıcıyla ısıtıp sıcaklığın zamanla değişimini düz çizgiyle çiziyor. Öğretmeni, deney farklı koşullarda yapılsaydı elde edilebilecek K, M ve N çizgilerini kesikli olarak aynı grafiğe ekliyor.\n\n**Deney 100 g suyla ve gücü iki katı olan bir ısıtıcıyla yapılsaydı hangi çizgi elde edilirdi?**",
["N","K","M","Deneydeki düz çizgi"],
[None,"K, yalnız kütle yarıya indiğinde ya da yalnız ısıtıcı gücü iki katına çıktığında elde edilir; iki değişiklik birlikte yapılmıştır.",
 "M, sıcaklığın daha yavaş arttığı durumdur; kütle küçülüp ısıtıcı güçlendiğinde su daha hızlı ısınır.",
 "Kütle küçülmesi ve ısıtıcının güçlenmesi sıcaklık artışını hızlandırır; iki etki birbirini götürmez."],
"Kütle yarıya inince aynı ısı suyun sıcaklığını iki kat artırır; ısıtıcının gücü iki katına çıkınca da su her dakika iki kat ısı alır. İki etki birlikte suyun sıcaklığını deneydekinden dört kat hızlı artırır: deneyde dakikada 5 °C olan artış 20 °C olur. Grafikte dakikada 20 °C artan çizgi N'dir; K'yi seçen öğrenci değişikliklerden yalnız birini hesaba katmıştır.","P24",sira=True,dogru="N")
# 32
q("model_benzetme","bağlam","kolay",
"Fen öğretmeni Umut Bey, ısınmayı bir benzetmeyle anlatıyor: \"Bir tepsi lokmayı sınıfa eşit paylaştırdığımızı düşünün. Lokma sayısı aynıyken sınıf kalabalıksa herkese az, sınıf az kişiliyse herkese çok lokma düşer.\" Bu benzetmede lokmalar maddeye verilen ısıyı, kişi başına düşen lokma ise sıcaklık artışını temsil ediyor.\n\n**Benzetmedeki sınıfın mevcudu aşağıdakilerden hangisini temsil eder?**",
["Maddenin kütlesini","Maddeye verilen ısıyı","Maddenin ilk sıcaklığını","Isıtma süresini"],
[None,"Verilen ısıyı tepsideki lokmalar temsil eder; lokma sayısı sabittir.",
 "İlk sıcaklık, benzetmede herkesin başlangıçta elinde olan lokmaya karşılık gelirdi; böyle bir öğe yoktur.",
 "Isıtma süresi verilen ısıyı belirler; benzetmede bu da tepsideki lokma sayısına karşılık gelir."],
"Benzetmede aynı miktar lokma kalabalık sınıfta her kişiye az düşmektedir. Isınmada da aynı ısı kütlesi büyük maddenin sıcaklığını az, kütlesi küçük maddenin sıcaklığını çok artırır. Sınıfın mevcudu, ısıyı paylaşan madde miktarını, yani kütleyi temsil eder.")
# 33
CIZ["P25"]=cizgiG([100,200,300,400],[[2,4,6,8],[1,2,3,4]],["Su","Zeytinyağı"],"Kütle (g)","Isıtma süresi (dk)",ylim=(0,9),gen=(5.0,3.0))
q("veri_yorumlama","grafikli","orta",
"Bir gıda mühendisi olan Feyza Hanım, farklı kütlelerdeki su ve zeytinyağını özdeş ısıtıcılarla ısıtıyor. Her örneğin sıcaklığını 20 °C'den 60 °C'ye çıkarmak için geçen süreyi grafiğe geçiriyor.\n\n**Grafiğe göre 300 g zeytinyağının ısıtıldığı sürede kaç gram suyun sıcaklığı 20 °C'den 60 °C'ye çıkar?**",
["150","300","600","100"],
[None,"Kütleler eşit alınmıştır; 300 g suyun ısınması 6 dakika sürer, zeytinyağınınkinin iki katıdır.",
 "İlişki ters kurulmuştur; su zeytinyağından daha geç ısındığı için aynı sürede daha az kütle ısınır.",
 "Grafikte 100 g su 2 dakikada ısınır; 3 dakikada daha fazla su ısıtılabilir."],
"Grafikte 300 g zeytinyağının sıcaklığı 3 dakikada 60 °C'ye çıkmaktadır. Su çizgisinde 100 g su 2 dakikada, 200 g su 4 dakikada ısınmaktadır; 3 dakika bu iki değerin tam ortasıdır ve 150 g suya karşılık gelir. Aynı sürede daha az su ısınması, suyun öz ısısının zeytinyağınınkinden büyük olmasından kaynaklanır.","P25",sira=True,dogru="150")
# 34
GEM["P26"]=("""Top-down view of a clean school laboratory bench with materials neatly laid out and clearly separated: two identical empty glass beakers; two identical small electric hot plates; two glass laboratory thermometers; a digital stopwatch; a digital kitchen scale with a flat weighing pan; a tall transparent graduated measuring cylinder; a large transparent bottle of water; a large transparent bottle of golden olive oil. No people, no text, no numbers, no readable labels or scales.""",[])
q("deney_tasarimi","görselli","zor",
"Ozan, eşit kütleli su ve zeytinyağının ısınmasını karşılaştıracak. Öğretmeni ona resimdeki malzemeleri veriyor. Ozan, \"Dereceli silindirle iki sıvıdan da 100 mL ölçersem kütleleri eşit olur.\" diye düşünüyor.\n\n**Ozan'ın sıvıları behere koyarken izlemesi gereken en uygun yol aşağıdakilerden hangisidir?**",
["Sıvıları terazide tartarak eşit kütlede almalıdır; eşit hacimdeki su ile zeytinyağının kütleleri farklıdır.",
 "Sıvıları dereceli silindirle eşit hacimde almalıdır; eşit hacimdeki sıvıların kütleleri de eşittir.",
 "Beherleri aynı yüksekliğe kadar doldurmalıdır; böylece iki sıvı eşit ısı alır.",
 "Sıvıları ölçmeden behere koymalıdır; kütle ısınmayı etkileyen bir değişken değildir."],
[None,"Zeytinyağı sudan daha az yoğundur; 100 mL zeytinyağının kütlesi 100 mL suyunkinden küçüktür.",
 "Aynı yükseklik eşit hacim demektir, eşit kütle değildir; ayrıca alınan ısıyı ısıtıcı ve süre belirler.",
 "Kütle ısınmayı etkiler; sabit tutulmazsa sonuç cinsten mi kütleden mi kaynaklandı anlaşılmaz."],
"Deneyde maddenin cinsinin etkisi araştırıldığı için kütle sabit tutulmalıdır. Su ile zeytinyağının yoğunlukları farklı olduğundan eşit hacimdeki örneklerin kütleleri eşit olmaz; Ozan'ın düşüncesi bu yüzden hatalıdır. Resimdeki terazi ile iki sıvı tartılarak eşit kütlede alınmalıdır.","P26")
# 35
CIZ["P27"]=cizgiG([0,1,2,3],[[10,20,30,40],[30,40,50,60],[50,60,70,80]],["1. kap","2. kap","3. kap"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(0,90),gen=(5.0,3.0))
q("hipotez_sinama","grafikli","zor",
"Ceren, \"İlk sıcaklığı yüksek olan su daha yavaş ısınır.\" hipotezini sınıyor. İlk sıcaklıkları farklı, kütleleri 100 g olan üç kaptaki suyu özdeş ısıtıcılarla ısıtıp sonuçları grafiğe geçiriyor.\n\n**Grafikteki sonuçlar Ceren'in hipotezi için ne gösterir?**",
["Hipotezi desteklemez; ilk sıcaklıklar farklı olsa da üç kaptaki suyun sıcaklığı her dakika eşit miktarda artmıştır.",
 "Hipotezi destekler; ilk sıcaklığı en yüksek olan 3. kaptaki su en yüksek son sıcaklığa ulaşmıştır.",
 "Hipotezi destekler; 3. kaptaki suyun sıcaklık artışı 1. kaptakinden küçüktür.",
 "Hipotez sınanamaz; çünkü deneyde suyun kütlesi değiştirilmemiştir."],
[None,"Son sıcaklığın yüksek olması ilk sıcaklığın yüksek olmasındandır; ısınma hızıyla ilgili bir şey söylemez.",
 "Üç kapta da 3 dakikada 30 °C'lik artış vardır; 3. kaptaki artış küçük değildir.",
 "Hipotezdeki değişken ilk sıcaklıktır; kütlenin sabit tutulması deneyin doğru bir parçasıdır."],
"Grafikteki üç çizgi birbirine paraleldir: 1. kap 10 °C'den 40 °C'ye, 2. kap 30 °C'den 60 °C'ye, 3. kap 50 °C'den 80 °C'ye çıkmıştır. Eşit kütleli sular eşit sürede eşit ısı almış ve hepsinin sıcaklığı 30 °C artmıştır. İlk sıcaklık ısınma hızını değiştirmediği için sonuçlar Ceren'in hipotezini desteklemez.","P27")
# 36

GEM["P71"]=("""One photorealistic panel, front cut-away view: a long rectangular block of white paraffin wax with a clean transparent front face so the inside is visible, on a laboratory bench. Exactly THREE metal balls of equal mass but clearly different sizes (LEFT ball the largest, CENTRE ball medium, RIGHT ball the smallest) have melted their way down into the wax from the top, evenly spaced in three equal columns, each at the bottom of its own vertical channel that is as wide as the ball. LEFT ball (silvery, light metal): sunk VERY DEEP, near the bottom of the block. CENTRE ball (dark grey metal): sunk to about HALF the depth. RIGHT ball (reddish-grey metal): sunk only a LITTLE, just below the top surface. The three depths must be clearly different. No thermometers, no flames, no people, no text, no numbers, no letters, no arrows.""",["K","L","M"])
q("karsilastirma","görselli","kolay",
"Bir bilim merkezindeki gösteride eşit kütleli üç metal bilye aynı kaynar suda bekletilip aynı anda parafin kalıbının üstüne bırakılıyor. Bilyeler soğurken verdikleri ısıyla parafini eritip kalıba batıyor ve soğuyunca duruyor.\n\n**Bilyelerin öz ısılarının büyükten küçüğe sıralaması hangisidir?**",
["K > L > M","M > L > K","L > K > M","K = L = M"],
[None,"Az batan bilyenin ısısını içinde sakladığı düşünülmüştür; oysa az batan bilye az ısı vermiştir.",
 "Derinlikler yanlış karşılaştırılmıştır; en derine batan bilye L değil K'dir.",
 "Kütle ve ilk sıcaklık eşittir ama batma derinlikleri farklıdır; öz ısılar eşit olsaydı üçü de aynı derinliğe batardı."],
"Bilyelerin kütleleri ve başlangıç sıcaklıkları eşittir; bu yüzden soğurken verdikleri ısının farkı öz ısılarından gelir. Daha çok ısı veren bilye daha çok parafin eritir ve daha derine iner. En derine K, sonra L, en az M battığına göre öz ısıların sıralaması K > L > M olur.","P71",kurgu="KG17",islev="Öğrenci bilyelerin batma derinliği bilgisini yalnız görselden alır.")
# 37
CIZ["P29"]=tabw(["Deneme","Madde","Kütle (g)","İlk sıcaklık (°C)"],[["1","Su","100","20"],["2","Zeytinyağı","100","20"],["3","Zeytinyağı","200","20"],["4","Gliserin","100","20"],["5","Su","200","20"]],gen=(5.2,2.4),gw=[.9,1.3,1,1.4])
q("olumsuz_kok","tablolu","orta",
"Doruk, sıvıları özdeş ısıtıcılarla ısıtıp her birinin sıcaklığının 30 °C artması için geçen süreyi ölçecek. Hazırladığı denemeler tabloda verilmiştir.\n\n**Hangi iki denemenin sonuçları karşılaştırılarak ısınmanın maddenin cinsine bağlı olduğu <u>gösterilemez</u>?**",
["1 ve 2","1 ve 4","3 ve 5","2 ve 5"],
["1 ve 2'de kütleler eşit, maddeler farklıdır; bu çift cinsin etkisini gösterir.",
 "1 ve 4'te 100 g su ile 100 g gliserin karşılaştırılır; yalnız cins değişmiştir.",
 "3 ve 5'te ikisi de 200 g'dır, yalnız maddenin cinsi farklıdır; bu çift kullanılabilir.",None],
"Maddenin cinsinin etkisini göstermek için iki denemede yalnız madde farklı, kütle ve ilk sıcaklık aynı olmalıdır. 1-2, 1-4 ve 3-5 çiftlerinde bu koşul sağlanır. 2. denemede 100 g zeytinyağı, 5. denemede 200 g su vardır; hem cins hem kütle değiştiği için süre farkının nedeni ayırt edilemez.","P29",sira=True,dogru="2 ve 5")
# 38
q("gorus_degerlendirme","bağlam","zor",
"Isınma konusunu tartışan üç öğrenci şu görüşleri ileri sürüyor:\nEmre: \"Eşit kütleli iki maddeden sıcaklığı daha çok artan, daha çok ısı almıştır.\"\nIrmak: \"Eşit kütleli iki maddeye eşit ısı verilirse öz ısısı büyük olanın sıcaklığı daha az artar.\"\nKaan: \"Bir maddenin kütlesi iki katına çıkarsa öz ısısı da iki katına çıkar.\"\n\n**Hangi öğrencinin ya da öğrencilerin görüşü doğrudur?**",
["Yalnız Irmak","Yalnız Emre","Irmak ve Kaan","Emre ve Irmak"],
[None,"Emre ısı ile sıcaklığı karıştırmaktadır; eşit ısı alan maddelerin sıcaklık artışları öz ısılarına göre farklı olabilir.",
 "Kaan'ın görüşü yanlıştır; öz ısı maddenin cinsine bağlıdır, kütle değişince değişmez.",
 "Emre'nin görüşü yanlıştır; sıcaklık artışının büyük olması daha çok ısı alındığını göstermez."],
"Eşit kütleli maddelere eşit ısı verildiğinde öz ısısı büyük olanın sıcaklığı daha az artar; Irmak haklıdır. Emre'nin görüşünde ısı ile sıcaklık karıştırılmıştır: eşit ısı alan zeytinyağının sıcaklığı sudan daha çok artar. Kaan ise kütle ile öz ısıyı karıştırmıştır; kütle artınca gereken toplam ısı artar ama öz ısı aynı kalır.")
# 39
GEM["P30"]=("""One panel, a home kitchen, side view. Two identical gas burners with identical medium blue flames. On the left burner sits an empty black cast-iron frying pan; a thin wisp of smoke rises from its dry surface and the air above it shimmers with heat. On the right burner sits a large steel pot filled with water nearly to the top; the water surface is completely calm, with no bubbles and no steam. A teenage girl stands between them holding her hand a safe distance above the empty pan with a surprised expression. A wall clock is visible in the background. No text, no numbers.""",[])
q("neden_sonuc","görselli","zor",
"Mine, makarna suyu için tencereyi ve sos için boş döküm tavayı özdeş ocaklara koyup ocakları aynı anda yakıyor. İki dakika sonra mutfakta resimdeki durumla karşılaşıyor.\n\n**Boş tavanın sıcaklığının tenceredeki sudan çok daha fazla artmasını en iyi açıklayan ifade hangisidir?**",
["Tavanın hem kütlesi hem öz ısısı tenceredeki sudan küçük olduğu için eşit ısı onu daha çok ısıtmıştır.",
 "Demir ısıyı iyi ilettiği için tava ocaktan tenceredeki sudan daha çok ısı almıştır.",
 "Tavanın öz ısısı suyunkinden büyük olduğu için tava ısıyı daha çok depolamıştır.",
 "Su ısıyı aldıkça hemen buharlaştırıp kaybettiği için suyun sıcaklığı artmamıştır."],
[None,"Ocaklar ve alevler özdeştir; tava ile tencere iki dakikada eşit ısı alır.",
 "Demirin öz ısısı suyunkinden küçüktür; öz ısı büyük olsaydı tava daha yavaş ısınırdı.",
 "Resimde suyun yüzeyi durgundur, buhar yoktur; su ısıyı kaybetmemiş, aldığı ısıyla az ısınmıştır."],
"Özdeş ocaklar iki dakikada tava ile tencereye eşit ısı vermiştir. Tavadaki demirin kütlesi tenceredeki sudan küçüktür ve demirin öz ısısı suyunkinden küçüktür; iki etki de aynı ısının tavanın sıcaklığını çok daha fazla artırmasına yol açar. Bu soru, ısınmanın hem kütleye hem maddenin cinsine bağlı olduğunu birlikte düşünmeyi gerektirir.","P30")
# 40
q("onculu","öncüllü","kolay",
"Sabun atölyesinde çalışan Seda, 2 kg suyu 20 °C'den 60 °C'ye çıkarmak için ocağı 10 dakika çalıştırıyor. Aynı ocakla bu süreyi kısaltmak için üç değişiklik düşünüyor:\n\nI. Tarifi yarıya indirip 1 kg su ısıtmak\nII. 20 °C yerine 40 °C'deki 2 kg suyla başlamak\nIII. Su yerine öz ısısı daha küçük olan 2 kg yağı 20 °C'den 60 °C'ye ısıtmak\n\n**Seda'nın düşündüğü değişikliklerden hangileri ısıtma süresini kısaltır?**",
ONC2,
["Yalnız sıcaklık değişiminin azalması dikkate alınmıştır; kütlenin ve öz ısının küçülmesi de süreyi kısaltır.",
 "II gözden kaçırılmıştır; 40 °C'den başlayan su 40 °C yerine yalnız 20 °C ısıtılacaktır.",
 "I gözden kaçırılmıştır; yarısı kadar suyu aynı sıcaklığa çıkarmak yarısı kadar ısı ister.",None],
"Ocak her dakika eşit ısı verdiği için gereken ısı azalırsa süre kısalır. I'de kütle yarıya iner, II'de sıcaklık değişimi 40 °C yerine 20 °C olur, III'te öz ısı küçülür. Üç değişiklikte de öteki iki etken aynı kalır; bu yüzden üçü de ısıtma süresini kısaltır.",sira=True,dogru="I, II ve III",kurgu="KG5")
# 41
CIZ["P31"]=cubukG(["20 °C → 30 °C","20 °C → 40 °C","20 °C → 50 °C","20 °C → 60 °C"],[2,4,6,8],"Isıtma süresi (dk)",birim=" dk",gen=(5.4,3.0),renk="#ef9a9a")
q("deney_yorumlama","grafikli","orta",
"Talha, 200 g suyu aynı ısıtıcıyla dört kez ısıtıyor. Her seferinde su 20 °C'den başlıyor ve farklı bir son sıcaklığa ulaşınca ısıtıcı kapatılıyor. Ölçtüğü süreleri grafiğe aktarıyor.\n\n**Talha'nın deneyinden çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Aynı maddenin aynı kütlesinde sıcaklık değişimi arttıkça gereken ısı da artar.",
 "Suyun sıcaklığı yükseldikçe su daha yavaş ısınır.",
 "Kütle arttıkça aynı sıcaklık değişimi için gereken ısı artar.",
 "Maddenin cinsi değiştikçe gereken ısı değişir."],
[None,"Her 10 °C'lik artış 2 dakika sürmüştür; su yükseldikçe yavaşlamamıştır.",
 "Yargı doğrudur ama Talha'nın deneyinde kütle sabittir (200 g); bu sonuç sınanmamıştır.",
 "Deneyde yalnız su kullanılmıştır; maddenin cinsi değiştirilmemiştir."],
"Talha'nın deneyinde madde (su), kütle (200 g) ve ısıtıcı aynıdır; değişen yalnız istenen sıcaklık değişimidir. Sıcaklık değişimi 10 °C'den 40 °C'ye çıktıkça süre 2 dakikadan 8 dakikaya, yani alınan ısı da aynı oranda artmıştır. C ve D seçeneklerindeki yargılar bilimsel olarak doğrudur ama bu deneyin verileriyle desteklenemez.","P31")
# 42
CIZ["P32"]=duzenek([dict(et="K",m=100,madde="su",sv=.35,t=40),dict(et="L",m=200,madde="su",sv=.7,t=30),dict(et="M",m=100,madde="zeytinyağı",sv=.4,t=60),dict(et="N",m=200,madde="zeytinyağı",sv=.78,t=40)],gen=(6.0,2.9),ust="Hepsinin ilk sıcaklığı 20 °C, özdeş ısıtıcılarla 2 dakika ısıtıldı")
q("veri_yorumlama","görselli","zor",
"Kimya laboratuvarında Buse, dört behere farklı kütlelerde su ve zeytinyağı koyup özdeş ısıtıcılarla aynı süre ısıtıyor. Sıvıların hepsi başlangıçta 20 °C'dedir. Isıtma sonunda termometreler resimdeki değerleri gösteriyor.\n\n**Buse'nin sonuçlarından hangi çıkarım yapılabilir?**",
["200 g zeytinyağını 20 °C ısıtan ısı, 100 g suyu da 20 °C ısıtır.",
 "N'deki zeytinyağı, K'deki sudan daha çok ısı almıştır.",
 "Kütleleri eşit olan L ve N, aynı miktarda ısınmıştır.",
 "Zeytinyağının kütlesi iki katına çıkınca öz ısısı da artmıştır."],
[None,"Kütlesi büyük olanın çok ısı aldığı sanılmıştır; özdeş ısıtıcılar aynı süre çalıştığı için dört beher eşit ısı almıştır.",
 "Yalnız kütleye bakılmıştır; L'deki su 10 °C, N'deki zeytinyağı 20 °C ısınmıştır.",
 "M ile N aynı maddedir; sıcaklık artışının yarıya inmesi öz ısıdan değil, kütlenin iki katına çıkmasındandır."],
"Bütün beherler eşit ısı almıştır. Sıcaklık artışları K'de 20 °C, L'de 10 °C, M'de 40 °C, N'de 20 °C'dir. K'deki 100 g su ile N'deki 200 g zeytinyağı aynı ısıyla aynı miktarda ısınmıştır; suyun öz ısısı zeytinyağınınkinden büyük olduğu için bunun yarısı kadar su yeterli olmuştur.","P32",kurgu="KG3",islev="Öğrenci kütle ve son sıcaklık bilgisini yalnız görselden alır.")
# 43
q("hata_bulma","bağlam","zor",
"Elif, özdeş ısıtıcılarla 100 g su ve 100 g zeytinyağını 3 dakika ısıttığı deneyin raporuna şu cümleleri yazıyor:\nI. İki sıvı 3 dakikada eşit miktarda ısı almıştır.\nII. Suya 15 °C, zeytinyağına 30 °C ısı verilmiştir.\nIII. Zeytinyağının sıcaklığı daha çok arttığı için öz ısısı daha küçüktür.\n\n**Elif'in raporundaki hatalı cümle ve hatanın nedeni aşağıdakilerden hangisidir?**",
["II; ısı miktarı °C ile ifade edilmez, °C sıcaklık birimidir.",
 "I; sıcaklığı daha çok artan zeytinyağı daha çok ısı almıştır.",
 "III; sıcaklığı daha çok artan maddenin öz ısısı daha büyüktür.",
 "II; zeytinyağına suya verilenin iki katı ısı verilmiştir."],
[None,"Özdeş ısıtıcılar eşit sürede eşit ısı verir; I. cümle doğrudur.",
 "Eşit kütle ve eşit ısıda sıcaklığı daha çok artan maddenin öz ısısı daha küçüktür; III doğrudur.",
 "Hatalı cümle doğru seçilmiştir ama gerekçe yanlıştır; iki sıvıya eşit ısı verilmiştir."],
"Elif II. cümlede ısı ile sıcaklık değişimini karıştırmıştır: 15 °C ve 30 °C sıvıların sıcaklık artışlarıdır, verilen ısı değildir. Isı bir enerji türüdür ve joule ya da kalori ile ölçülür; °C ise sıcaklık birimidir. D seçeneği hatalı cümleyi bulup yanlış gerekçe yazan öğrenciyi yakalar.")
# 44
GEM["P33"]=("""One panel, a small family bathroom. On the wall hangs a white cylindrical electric water heater (boiler) with a round temperature control knob on its front; a woman's hand is turning the knob clockwise to a higher setting. Next to it, a shower with a showerhead. A child's yellow rubber duck sits on the bathroom shelf. Clean, simple style. No text, no numbers, no markings on the knob.""",[])
q("varsayim","görselli","kolay",
"Aslı'nın evindeki elektrikli su ısıtıcısı her gün 80 kg suyu 20 °C'den 40 °C'ye ısıtıyor. Kış gelince annesi, resimdeki gibi ayar düğmesini çevirerek suyun 60 °C'ye kadar ısıtılmasını sağlıyor.\n\n**Su ısıtıcısı aynı kütledeki suyu 60 °C'ye ısıtırsa suya vermesi gereken ısı için ne söylenebilir?**",
["Artar; çünkü suyun sıcaklık değişimi büyümüştür.","Azalır; çünkü sıcak su daha kolay ısınır.","Değişmez; çünkü suyun kütlesi aynıdır.","Değişmez; çünkü ısıtılan madde yine sudur."],
[None,"Suyun sıcaklığı yükseldikçe ısınması kolaylaşmaz; her derece artış için gereken ısı aynıdır.",
 "Kütle aynı olsa da sıcaklık değişimi 20 °C'den 40 °C'ye çıkmıştır; gereken ısı artar.",
 "Madde ve kütle aynıdır ama istenen sıcaklık değişimi büyümüştür; gereken ısı değişir."],
"Su ısıtıcısındaki suyun kütlesi (80 kg) ve cinsi değişmemiştir. Değişen, istenen sıcaklık değişimidir: önceden 20 °C olan artış şimdi 40 °C'dir. Aynı maddenin aynı kütlesinde sıcaklık değişimi büyüdükçe gereken ısı da artar; bu yüzden ısıtıcı daha uzun çalışır.","P33")
# 45
CIZ["P34"]=tabw(["Parti","Madde","Kütle (g)","İlk → son sıcaklık (°C)"],[["K","Su","200","20 → 50"],["L","Su","100","20 → 60"],["M","Zeytinyağı","100","20 → 50"],["N","Zeytinyağı","200","20 → 50"]],gen=(5.4,2.1),gw=[.8,1.3,1,1.9])
q("karar_tercih","tablolu","zor",
"Bir hazır yemek mutfağında çalışan Cem, tek bir ocakla dört partiyi sırayla ısıtacak. Ocağın her dakika verdiği ısı aynıdır. Partilerin bilgileri tabloda verilmiştir ve zeytinyağının öz ısısı suyunkinden küçüktür.\n\n**Cem ocağı en kısa süre meşgul edecek partiyi önce ısıtmak istiyorsa hangisini seçmelidir?**",
["K","L","M","N"],
["K'de madde su ve kütle 200 g'dır; M'den hem kütlesi hem öz ısısı büyüktür.",
 "L'nin kütlesi M'ninkine eşittir ama L sudur ve sıcaklık değişimi daha büyüktür (40 °C).",None,
 "N, M ile aynı madde ve aynı sıcaklık değişimine sahiptir ama kütlesi iki katıdır."],
"En kısa sürede ısınacak parti, en az ısı gerektiren partidir. M'yi diğerleriyle karşılaştıralım: K'den kütlesi ve öz ısısı küçüktür, L'den öz ısısı ve sıcaklık değişimi küçüktür, N'den ise yalnız kütlesi küçüktür. Her karşılaştırmada M daha az ısı gerektirdiği için Cem önce M partisini ısıtmalıdır.","P34",sira=True,dogru="M",kurgu="KG8",islev="Öğrenci parti özellikleri bilgisini yalnız görselden alır.")
# 46
q("deney_tasarimi","öncüllü","kolay",
"Dilan, \"Kütle arttıkça maddenin sıcaklığını aynı miktar artırmak için gereken ısı artar.\" hipotezini sınamak için bir deney planlıyor.\n\nI. Isıtılan maddenin cinsi\nII. Isıtıcıların gücü\nIII. Isıtılan maddenin kütlesi\n\n**Dilan'ın deneyinde yukarıdakilerden hangilerini sabit tutması gerekir?**",
ONC,
["Isıtıcıların gücü de sabit tutulmalıdır; aksi hâlde maddeler eşit sürede farklı ısı alır.",None,
 "Kütle hipotezde araştırılan değişkendir; sabit tutulursa etkisi görülemez.",
 "Kütle bağımsız değişkendir, değiştirilmelidir; maddenin cinsi ise sabit tutulmalıdır."],
"Dilan'ın hipotezinde araştırılan değişken kütledir; bu nedenle kütle bilerek değiştirilir (III). Sonucun yalnız kütleden kaynaklandığından emin olmak için maddenin cinsi (I) ve ısıtıcıların gücü (II) aynı tutulmalıdır. Bu iki değişken sabit tutulmazsa süre farkının nedeni ayırt edilemez.",sira=True,dogru="I ve II")
# 47

CIZ["P72"]=cizgiG([0,2,4,6,8],[[80,60,45,34,26],[80,71,63,56,50]],["K sıvısı","L sıvısı"],"Soğuma süresi (dk)","Sıcaklık (°C)",ylim=(0,90),gen=(5.2,3.1))
q("deney_yorumlama","grafikli","kolay",
"Fen kulübündeki Alp, eşit kütleli K ve L sıvılarını özdeş kaplarda 80 °C'den başlayarak aynı masada soğumaya bırakıyor ve ölçümlerini grafiğe geçiriyor. Ertesi gün aynı sıvıları 20 °C'den başlayıp özdeş ısıtıcılarla ısıtacak.\n\n**Alp'in ertesi gün gözlemesi beklenen durum hangisidir?**",
["L'nin sıcaklığı K'ninkinden daha yavaş artar.",
 "L'nin sıcaklığı K'ninkinden daha hızlı artar.",
 "İki sıvının sıcaklığı aynı hızla artar.",
 "K'nin sıcaklığı hiç değişmez, yalnız L ısınır."],
[None,"Yavaş soğuyanın hızlı ısınacağı sanılmıştır; öz ısısı büyük madde hem yavaş soğur hem yavaş ısınır.",
 "Kütlelerin ve ısıtıcıların eşit olması yeterli görülmüştür; soğuma çizgileri sıvıların cinsinin farklı olduğunu gösterir.",
 "Hızlı soğuyan sıvının ısı alamadığı düşünülmüştür; K de ısı alır ve L'den daha çabuk ısınır."],
"Grafikte L, K'den daha yavaş soğumuştur. Kütleler ve ortam aynı olduğundan bu fark, L'nin öz ısısının daha büyük olduğunu gösterir. Öz ısısı büyük maddenin sıcaklığı ısı verirken de alırken de az değişir; bu yüzden özdeş ısıtıcılarla ısıtılınca L'nin sıcaklığı daha yavaş artar.","P72",kurgu="KG5",islev="Öğrenci sıvıların soğuma hızı bilgisini yalnız görselden alır.")
# 48
CIZ["P36"]=cizgiG([0,2,4,6,8],[[20,30,40,50,60],[20,25,30,35,40]],["150 g su","300 g su"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(0,70),gen=(5.0,3.0))
q("hipotez_sinama","grafikli","orta",
"Işıl, \"Suyun kütlesi iki katına çıkarsa sıcaklığını aynı miktar artırmak için gereken süre de iki katına çıkar.\" hipotezini sınamak için 150 g ve 300 g suyu özdeş ısıtıcılarla ısıtıyor.\n\n**Grafikteki veriler Işıl'ın hipotezi için ne gösterir?**",
["Hipotezi destekler; 150 g suyun 20 °C ısınması 4 dakika, 300 g suyunki 8 dakika sürmüştür.",
 "Hipotezi destekler; 300 g suyun sıcaklığı 8 dakikada 150 g suyunkinin iki katı artmıştır.",
 "Hipotezi desteklemez; iki su da sonunda aynı sıcaklığa ulaşamamıştır.",
 "Hipotezi desteklemez; 300 g suyun sıcaklığı 150 g suyunkinin yarısı kadar artmıştır."],
[None,"Grafik okunurken çizgiler karıştırılmıştır; 8 dakikada 300 g suyun sıcaklığı 20 °C, 150 g suyunki 40 °C artmıştır.",
 "Hipotez aynı son sıcaklıkla değil, aynı sıcaklık artışı için gereken süreyle ilgilidir.",
 "Eşit sürede sıcaklık artışının yarıya inmesi, aynı artış için sürenin iki katına çıkması demektir; hipotezle çelişmez."],
"Hipotezi sınamak için iki suyun aynı sıcaklık artışına ulaştığı süreler karşılaştırılmalıdır. Grafikte 150 g su 20 °C'den 40 °C'ye 4 dakikada, 300 g su ise 8 dakikada ulaşmıştır. Kütle iki katına çıkınca süre de iki katına çıktığı için veriler Işıl'ın hipotezini destekler.","P36")
# 49
CIZ["P37"]=cizgiG([0,1,2,3],[[20,32,44,56],[20,32,44,56]],["X sıvısı (100 g)","Y sıvısı (200 g)"],"Isıtma süresi (dk)","Sıcaklık (°C)",baslik="X ve Y sıvılarının çizgileri üst üste çakışmaktadır.",stil=("-o","--s"),ylim=(0,70),gen=(5.0,3.0))
q("karsilastirma","grafikli","zor",
"Laboratuvar teknisyeni Onur, 100 g X sıvısını ve 200 g Y sıvısını özdeş ısıtıcılarla aynı anda ısıtıyor. İki sıvının sıcaklığının zamanla değişimini aynı grafikte gösteriyor.\n\n**Grafiğe göre X ve Y sıvılarının öz ısıları için ne söylenebilir?**",
["Y'nin öz ısısı X'inkinden küçüktür.","X ile Y'nin öz ısıları eşittir.","Y'nin öz ısısı X'inkinden büyüktür.","Kütleler farklı olduğu için karşılaştırma yapılamaz."],
[None,"Sıcaklık artışları eşit diye öz ısılar eşit sanılmıştır; oysa Y'nin kütlesi iki katıdır.",
 "Y'nin kütlesi büyük olduğu hâlde X kadar ısınmıştır; öz ısısı büyük olsaydı daha yavaş ısınırdı.",
 "Isı, kütle ve sıcaklık artışı bilindiği için öz ısılar karşılaştırılabilir."],
"İki sıvı eşit sürede eşit ısı almış ve sıcaklıkları aynı miktarda artmıştır; grafikte çizgiler üst üste gelir. Aynı maddeden 200 g olsaydı 100 g'lık örneğin yarısı kadar ısınması gerekirdi. Y, kütlesi iki katı olduğu hâlde X kadar ısındığına göre Y'nin 1 gramını 1 °C ısıtmak için daha az ısı gerekir; Y'nin öz ısısı daha küçüktür.","P37",sira=True,dogru="Y'nin öz ısısı X'inkinden küçüktür.")
# 50
q("onculu","öncüllü","orta",
"Cansu, \"Öz ısı farkıyla açıklanabilen olaylar\" başlıklı bir pano hazırlıyor ve aşağıdaki gözlemleri panoya eklemeyi düşünüyor.\n\nI. Yazın öğle saatinde kumsaldaki kum deniz suyundan çok daha sıcaktır.\nII. Çaydanlıktaki az su, çok sudan daha önce kaynar.\nIII. Kıyı kentlerinde gece ile gündüz arasındaki sıcaklık farkı iç kesimdekinden azdır.\n\n**Cansu'nun panoya eklemesi gereken gözlemler hangileridir?**",
ONC,
["III de suyun büyük öz ısısıyla açıklanır; deniz gündüz geç ısınıp gece geç soğur.",
 "II öz ısıyla değil kütleyle açıklanır; iki durumda da madde aynıdır (su).",None,
 "II'de madde aynıdır; fark öz ısıdan değil kütleden kaynaklanır."],
"I. gözlemde kum ile su aynı güneş ışığını alır ama kumun öz ısısı küçük olduğu için daha çok ısınır. III. gözlemde deniz suyunun büyük öz ısısı kıyıdaki sıcaklık değişimini küçültür. II. gözlemde iki durumda da aynı madde vardır; az suyun önce kaynaması kütlenin küçük olmasından kaynaklanır.",sira=True,dogru="I ve III")
# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan

GEM["P74"]=("""One photorealistic panel, slightly from above: a sunny school garden with a wooden table in full sunlight. Laid out separately on the table: two identical EMPTY shallow white metal trays; an open small bag of dry sand; a clear jug of water; a digital kitchen scale with a blank display; two identical glass thermometers without readable marks; a wristwatch-style stopwatch with a blank display; a notebook and pencil. The trays are empty and nothing is being measured yet. No people, no text, no numbers, no letters.""",[])
o("deney_tasarimi","orta",
"Yaz tatilinde deniz kıyısında kumun ayağını yaktığını, suyun ise serin olduğunu fark eden Kadir, \"Güneş altında kum mu su mu daha çabuk ısınır?\" sorusunu okul bahçesinde fotoğraftaki malzemelerle araştıracak.",
[("Kadir'in sorusuna uygun, sınanabilir bir hipotez yazınız.","Örnek: Eşit kütledeki kum ve su güneş altında aynı süre bekletilirse kumun sıcaklığı sudan daha çok artar.",2,
  "Kum ile suyu karşılaştırıp ölçülecek niceliği (sıcaklık artışı) belirtmeyen cevap 1 puan."),
 ("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: maddenin cinsi (kum, su). Bağımlı: aynı sürede oluşan sıcaklık artışı. Kontrol: kütle, ilk sıcaklık, tepsinin büyüklüğü ve rengi, güneşte kalma süresi ve yeri.",3,
  "Bağımsız ve bağımlı değişkeni doğru yazıp tek kontrol değişkeni yazan cevap 2 puan; yalnız bağımsız değişkeni doğru yazan cevap 1 puan."),
 ("Deneyin adımlarını sırasıyla yazınız ve fotoğraftaki terazinin hangi adımda kullanılacağını belirtiniz.","1) Terazi ile tepsilere eşit kütlede kum ve su konur. 2) İki maddenin ilk sıcaklığı ölçülür; eşit değilse gölgede bekletilip eşitlenir. 3) Tepsiler aynı anda güneşe, yan yana konur ve saat başlatılır. 4) Eşit aralıklarla sıcaklıklar okunup yazılır, artışlar karşılaştırılır.",3,
  "Tartma, ilk sıcaklık ölçme, birlikte güneşe koyma ve düzenli ölçme adımlarından üçünü yazan cevap 2 puan; terazinin yerini belirtmeyen ya da yalnız iki adım yazan cevap 1 puan.")],"P74")
# O2
CIZ["P39"]=cizgiG([0,1,2,3,4],[[20,25,30,35,40],[20,30,40,50,60],[20,32,44,56,68]],["Su","Zeytinyağı","X sıvısı"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(0,80),gen=(5.0,3.0))
o("veri_yorumlama","orta",
"Bir laboratuvarda eşit kütleli su, zeytinyağı ve adı bilinmeyen X sıvısı özdeş ısıtıcılarla ısıtılıyor. Gamze Hanım ölçtüğü sıcaklıkları grafiğe geçiriyor.",
[("4 dakikanın sonunda hangi sıvının sıcaklık artışı en büyüktür? Artış miktarını grafikten okuyarak yazınız.","X sıvısı; sıcaklığı 20 °C'den 68 °C'ye çıkmış, 48 °C artmıştır.",2,
  "Sıvıyı doğru belirleyip artış miktarını yanlış okuyan ya da son sıcaklığı (68 °C) artış olarak yazan cevap 1 puan."),
 ("Üç sıvının öz ısılarını büyükten küçüğe sıralayınız ve gerekçenizi yazınız.","Su > Zeytinyağı > X. Sıvıların kütleleri eşittir ve eşit sürede eşit ısı almışlardır; eşit ısıyla sıcaklığı en az artan suyun öz ısısı en büyük, en çok artan X'inki en küçüktür.",3,
  "Sıralamayı doğru yapıp gerekçede eşit kütle ve eşit ısıya değinmeyen cevap 2 puan; sıralamayı ters yapıp ilişkiyi (\"öz ısı büyükse çok ısınır\") açıkça yanlış kuran cevap 0 puan, yalnız suyu doğru yere koyan cevap 1 puan."),
 ("Gamze Hanım deneyi suyun kütlesini iki katına çıkararak tekrarlarsa su çizgisi nasıl değişir? Açıklayınız.","Çizgi daha yatık olur; aynı sürede suyun sıcaklığı yarı yarıya artar (4 dakikada 20 °C yerine 10 °C). Kütle arttığı için aynı ısı suyun sıcaklığını daha az artırır.",2,
  "\"Daha yavaş ısınır\" deyip nedenini kütleyle açıklamayan cevap 1 puan.")],"P39")
# O3
GEM["P40"]=("""One panel, a cosy bedroom on a cold winter night, warm lamp light. An elderly grandmother sits in bed under a thick blanket, holding a red rubber hot-water bottle against her stomach with both hands, smiling comfortably. On the bedside table sits a steaming electric kettle next to a glass of water. Frost patterns on the dark window. No text, no numbers.""",[])
o("neden_sonuc","kolay",
"Hilal'in babaannesi kış gecelerinde yatmadan önce kauçuk torbayı sıcak suyla doldurup yatağına alıyor. Torba sabaha kadar yatağı ılık tutuyor.",
[("Torba soğurken yatağa ısı mı verir, yatağın ısısını mı alır? Açıklayınız.","Torba yatağa ısı verir. Isı sıcak maddeden soğuk maddeye geçer; torbadaki sıcak su soğurken ısısını yatağa ve babaanneye aktarır.",2,
  "Isının torbadan yatağa geçtiğini yazıp nedenini (sıcaktan soğuğa geçiş) belirtmeyen cevap 1 puan."),
 ("Torbaya su yerine aynı kütlede ve aynı sıcaklıkta zeytinyağı konsaydı torba yatağı daha uzun mu, daha kısa mı ılık tutardı? Öz ısıyla açıklayınız.","Daha kısa süre ılık tutardı. Zeytinyağının öz ısısı sudan küçüktür; aynı sıcaklık düşüşünde daha az ısı verir, bu yüzden verebileceği ısı daha çabuk tükenir.",3,
  "Doğru tahmini yapıp öz ısıyla değil yalnız \"yağ çabuk soğur\" diyerek açıklayan cevap 2 puan; öz ısıyı doğru karşılaştırıp yanlış tahminde bulunan cevap 1 puan."),
 ("Torbaya aynı sıcaklıkta ama daha az su konsaydı ne olurdu? Gerekçesiyle yazınız.","Torba yatağı daha kısa süre ılık tutardı; kütle azalınca aynı sıcaklık düşüşünde suyun verebileceği ısı da azalır.",2,
  "Sonucu doğru yazıp kütleyle ilişkilendirmeyen cevap 1 puan.")],"P40")
# O4 — çözüm tasarlatan
CIZ["P41"]=tabw(["Malzeme","Öz ısı (J/g·°C)","Bulunabilirlik","Fiyat"],[["Su","4,18","Her yerde","Çok ucuz"],["Taş (mıcır)","0,84","Köyde bol","Ucuz"],["Kum","0,84","Köyde bol","Ucuz"],["Demir hurdası","0,45","Sınırlı","Orta"]],gen=(5.8,2.2),gw=[1.4,1.3,1.3,1])
o("cozum_tasarimi","zor",
"Bir köy okulunun sınıfı gündüz güneşle ısınıyor ama gece çok soğuduğu için sabah dersleri soğuk geçiyor. Fen öğretmeni Halil Bey, gündüz güneşin ısısını depolayıp gece sınıfa geri veren ucuz bir sistem tasarlamayı öneriyor. Kullanılabilecek malzemelerin bilgileri tablodadır.",
[("Sistemde ısı depolamak için tablodaki malzemelerden hangisini seçersiniz? Seçiminizi öz ısıyla gerekçelendiriniz.","Su seçilmelidir. Öz ısısı en büyük olan sudur; eşit kütlede ve eşit sıcaklık değişiminde en çok ısıyı depolar ve gece soğurken en çok ısıyı sınıfa verir. Ayrıca her yerde bulunur ve çok ucuzdur.",3,
  "Suyu seçip gerekçede öz ısıya değinmeyen (yalnız ucuzluğu yazan) cevap 1 puan; suyu seçip öz ısıyla gerekçelendiren ama gecenin ısı verme işlevine değinmeyen cevap 2 puan."),
 ("İlk soruda seçilen malzemeyle sistemi tasarlayınız; malzemenin nereye, hangi kaplarda ve nasıl yerleştirileceğini yazınız.","Örnek tasarım: Koyu renge boyanmış kapaklı bidonlar ya da variller suyla doldurulur ve gün boyu güneş alan pencerenin önüne dizilir. Gündüz güneşte ısınan su, gece sınıf soğudukça ısısını sınıfa verir. Kapların sayısı (su kütlesi) artırılırsa depolanan ısı da artar.",3,
  "Kapların güneş alan yere konacağını ve gece ısı vereceğini yazıp kütle ile depolanan ısı ilişkisine değinmeyen cevap 2 puan; yalnız \"su bidonları koyarız\" diyen cevap 1 puan."),
 ("Tasarımınızın işe yarayıp yaramadığını sınamak için yapılacak ölçümü yazınız.","Birkaç gün sistem kullanılmadan, birkaç gün sistemle sabah ilk dersten önce sınıfın sıcaklığı aynı saatte termometreyle ölçülür ve karşılaştırılır; hava koşulları benzer günler seçilmelidir.",2,
  "Sistemli ve sistemsiz ölçüm karşılaştırmasını önerip ölçüm koşullarını (aynı saat, benzer hava) belirtmeyen cevap 1 puan.")],"P41")
# O5
CIZ["P42"]=tabw(["Deneme","Madde","Kütle (g)","Sıcaklık artışı (°C)","Süre (dk)"],[["1","Su","100","10","2"],["2","Su","100","20","4"],["3","Su","100","30","6"],["4","Su","200","10","4"]],gen=(5.8,2.1),gw=[.8,.9,.9,1.6,.9])
o("hipotez_sinama","orta",
"Yusuf, özdeş ısıtıcılarla yaptığı dört denemenin sonuçlarını tabloya yazıyor. Arkadaşı Derya, \"Suyu ısıtmak için gereken ısı yalnız suyun kütlesine bağlıdır; ne kadar ısıtmak istediğimizin önemi yoktur.\" diyor.",
[("Derya'nın görüşünü sınamak için karşılaştırılması gereken denemeleri nedeniyle birlikte yazınız.","1, 2 ve 3. denemeler karşılaştırılmalıdır. Bu denemelerde madde ve kütle aynıdır; yalnız istenen sıcaklık artışı değişmiştir.",2,
  "Doğru denemeleri seçip gerekçede kütlenin sabit olduğunu belirtmeyen ya da yalnız iki denemeyi (örneğin 1 ve 2) seçip doğru gerekçe yazan cevap 1 puan."),
 ("Tablodaki veriler Derya'nın görüşünü destekliyor mu? Verilerle açıklayınız.","Desteklemiyor. Kütle 100 g'da sabitken sıcaklık artışı 10 °C'den 30 °C'ye çıkınca süre 2 dakikadan 6 dakikaya çıkmıştır; özdeş ısıtıcıyla daha uzun süre daha çok ısı demektir. Gereken ısı sıcaklık değişimine de bağlıdır.",3,
  "\"Desteklemez\" deyip verilerden yalnız birini kullanarak açıklayan cevap 2 puan; yalnız \"desteklemez\" diyen cevap 1 puan."),
 ("1 ve 4. denemeleri karşılaştırınız ve hangi değişkenin etkisini gösterdiklerini açıklayınız.","Kütlenin etkisini gösterir. Aynı sıcaklık artışı (10 °C) için 200 g su 100 g suyun iki katı süre (4 dk) ısıtılmıştır; kütle arttıkça gereken ısı artar.",2,
  "Değişkeni doğru belirleyip sonucu yazmayan cevap 1 puan.")],"P42")
# O6
CIZ["P43"]=duzenek([dict(et="K",m=100,madde="su",sv=.35,t=50,alt="100 g su"),dict(et="L",m=300,madde="su",sv=.8,t=50,alt="300 g su"),dict(et="M",m=100,madde="gliserin",sv=.3,t=50,alt="100 g gliserin")],gen=(5.4,3.2),ust="İlk sıcaklıklar 20 °C; her beher 50 °C'ye ulaşınca ısıtıcı kapatıldı")
o("karsilastirma","orta",
"Nazlı, özdeş ısıtıcılar üzerindeki üç beherdeki sıvıları ısıtıyor ve her beheri termometresi 50 °C gösterince ısıtıcıdan alıyor.",
[("K ve L beherlerindeki suların aldığı ısıları karşılaştırınız ve nedenini yazınız.","L'deki su daha çok ısı almıştır. İki beherde de aynı madde vardır ve sıcaklık artışları eşittir (30 °C); L'deki suyun kütlesi K'dekinin üç katı olduğu için daha çok ısı gerekir.",2,
  "Karşılaştırmayı doğru yapıp nedeni kütleyle açıklamayan cevap 1 puan."),
 ("K ve M beherlerinden hangisi daha uzun süre ısıtılmıştır? Gliserinin öz ısısının sudan küçük olduğunu düşünerek açıklayınız.","K beheri daha uzun süre ısıtılmıştır. Kütleler (100 g) ve sıcaklık artışları eşittir; öz ısısı büyük olan suyu 30 °C ısıtmak için daha çok ısı, özdeş ısıtıcıyla da daha uzun süre gerekir.",3,
  "Doğru beheri seçip gerekçede kütle ve sıcaklık artışının eşit olduğunu belirtmeyen cevap 2 puan; öz ısıyı doğru karşılaştırıp yanlış beheri seçen cevap 1 puan."),
 ("Üç beherin ısıtılma sürelerini uzundan kısaya sıralayınız.","L > K > M. L'de kütle en büyüktür; K ile M'de kütle eşittir ama suyun öz ısısı daha büyüktür.",2,
  "L'yi en uzun yazıp K ile M'nin yerini karıştıran cevap 1 puan.")],"P43")
# O7 — deney tasarlatan
CIZ["P44"]=kartlar([("A","Eşit kütleli iki metal blok: alüminyum ve bakır (her biri 200 g)"),("B","İki özdeş ısıtıcı plaka"),("C","İki termometre (metallerdeki deliğe takılabiliyor)"),("D","Kronometre ve terazi")],sut=2,gen=(6.0,2.3),w=28,baslik="Kullanılabilecek malzemeler",renk="#fff3e0")
o("deney_tasarimi","zor",
"Bir tencere üreticisinde çalışan mühendis Levent Bey, alüminyum ve bakırdan hangisinin daha çabuk ısındığını deneyle göstermek istiyor. Kullanabileceği malzemeler kartlarda listelenmiştir.",
[("Levent Bey'in araştırma sorusunu ve hipotezini yazınız.","Araştırma sorusu: Eşit kütleli alüminyum ve bakır bloklardan hangisinin sıcaklığı eşit sürede daha çok artar? Hipotez (örnek): Öz ısısı küçük olan bakırın sıcaklığı eşit sürede alüminyumunkinden daha çok artar.",2,
  "Soruyu doğru yazıp sınanabilir bir hipotez yazmayan ya da hipotezi yazıp soruyu yazmayan cevap 1 puan."),
 ("Deneyin adımlarını ve kontrol değişkenlerini yazınız.","Bloklar teraziyle tartılıp kütlelerinin eşit olduğu doğrulanır; ilk sıcaklıklar ölçülür. Bloklar özdeş plakalara konup plakalar ve kronometre aynı anda başlatılır; örneğin her dakika iki termometre okunup kaydedilir. Kontrol değişkenleri: kütle, ilk sıcaklık, ısıtıcı plakaların gücü, ısıtma süresi.",3,
  "Adımları doğru yazıp kontrol değişkenlerinden ikisini yazan cevap 2 puan; yalnız \"ikisini ısıtıp bakarız\" diyen, ölçüm yöntemi içermeyen cevap 1 puan."),
 ("Deney sonunda bakırın sıcaklığı alüminyumunkinden daha çok artmışsa iki metalin öz ısılarını karşılaştırınız ve bu bilginin tencere tasarımında nasıl kullanılabileceğini yazınız.","Bakırın öz ısısı alüminyumunkinden küçüktür. Çabuk ısınması istenen tencerelerin tabanında öz ısısı küçük olan bakır kullanılabilir; aynı ısıyla sıcaklığı daha çabuk artar.",2,
  "Öz ısı karşılaştırmasını doğru yapıp tasarımla ilişkilendirmeyen cevap 1 puan.")],"P44")
# O8
CIZ["P45"]=duzenek([dict(et="1",m=100,madde="su",sv=.35,isitici="500 W",alt="100 g su\nilk sıcaklık 20 °C"),dict(et="2",m=150,madde="zeytinyağı",sv=.6,isitici="1000 W",alt="150 g zeytinyağı\nilk sıcaklık 30 °C")],gen=(4.6,3.0))
o("hata_bulma","orta",
"Reyhan, \"Isınma maddenin cinsine bağlı mıdır?\" sorusunu araştırmak için iki düzenek kuruyor. Zeytinyağının sıcaklığının daha hızlı arttığını görünce \"Zeytinyağının öz ısısı küçüktür.\" sonucuna varıyor.",
[("Reyhan'ın düzeneklerindeki üç hatayı yazınız.","1) Sıvıların kütleleri farklıdır (100 g ve 150 g). 2) Isıtıcıların güçleri farklıdır (500 W ve 1000 W). 3) İlk sıcaklıklar farklıdır (20 °C ve 30 °C).",3,
  "İki hatayı doğru yazan cevap 2 puan, bir hatayı doğru yazan cevap 1 puan."),
 ("Bu hataların Reyhan'ın vardığı sonucu neden güvenilmez kıldığını açıklayınız.","Birden fazla değişken aynı anda değiştiği için zeytinyağının daha hızlı ısınmasının nedeni bilinemez; fark cinsten değil, örneğin gücü iki kat olan ısıtıcıdan kaynaklanmış olabilir.",2,
  "Birden fazla değişkenin değiştiğini belirtip örnek vermeyen cevap 1 puan."),
 ("Deneyi düzeltmek için düzeneklerde yapılması gereken değişiklikleri yazınız.","İki behere eşit kütlede (örneğin 100 g) su ve zeytinyağı konur, ilk sıcaklıklar eşitlenir ve iki düzenekte de özdeş ısıtıcılar (aynı güçte) kullanılır; yalnız sıvının cinsi farklı kalır.",2,
  "Üç düzeltmeden ikisini yazan cevap 1 puan.")],"P45")
# O9
o("model_benzetme","orta",
"Fen öğretmeni Tarık Bey ısınmayı şu modelle anlatıyor: \"Isıyı cebinize konan para, sıcaklık artışını da harcayabileceğiniz para gibi düşünün. Her ürünün bir fiyatı var. Fiyatı yüksek ürün alırsanız aynı parayla az ürün alırsınız.\" Modelde aldığınız ürün sayısı, maddenin sıcaklık artışını temsil ediyor.",
[("Modelde ürünün fiyatı maddenin hangi özelliğini temsil eder? Açıklayınız.","Öz ısıyı temsil eder. Fiyatı yüksek ürünle aynı parada az ürün alındığı gibi öz ısısı büyük maddede aynı ısıyla sıcaklık az artar.",3,
  "Öz ısıyı doğru belirleyip benzerlik ilişkisini açıklamayan cevap 2 puan; \"maddenin cinsi\" diyip öz ısı kavramını kullanmayan cevap 1 puan."),
 ("Modele göre su ile zeytinyağından hangisi \"pahalı ürün\"e benzer? Gerekçesiyle yazınız.","Su; suyun öz ısısı zeytinyağınınkinden büyüktür, aynı ısıyla sıcaklığı daha az artar.",2,
  "Suyu seçip gerekçe yazmayan cevap 1 puan."),
 ("Bu model ısınmanın kütleye bağlı olduğunu açıklamada yetersiz kalır. Modele kütleyi temsil edecek bir öğe ekleyiniz.","Örnek: Alınan ürünler bir grup arkadaş arasında paylaşılır; arkadaş sayısı kütleyi temsil eder. Kalabalık grupta kişi başına az ürün düşer, kütle büyükse aynı ısıyla sıcaklık az artar.",2,
  "Kütle için bir öğe önerip öğenin işleyişini açıklamayan cevap 1 puan.")])
# O10
GEM["P46"]=("""One panel, a family kitchen in the early morning, side view. On a gas stove stand two identical steel tea kettles on two identical burners with identical blue flames. The left kettle has its lid open and is shown slightly cut-away so it is visibly only one quarter full of water; the right kettle, also slightly cut-away, is nearly full of water. Steam is already rising strongly from the spout of the left kettle, while no steam comes from the right kettle. A teenage boy in school uniform looks at the two kettles holding a glass teapot. No text, no numbers.""",[])
o("varsayim","kolay",
"Barış sabah kahvaltısı için özdeş iki çaydanlığa farklı miktarda su koyup aynı anda ocağa koyuyor. Birkaç dakika sonra mutfakta resimdeki durum görülüyor. Çaydanlıklardaki suyun ilk sıcaklığı aynıdır.",
[("Soldaki çaydanlıktaki suyun daha önce kaynamasının nedenini yazınız.","Ocaklar özdeş olduğu için çaydanlıklar eşit sürede eşit ısı alır. Soldaki suyun kütlesi küçük olduğu için aynı ısıyla sıcaklığı daha çabuk artar ve önce kaynama sıcaklığına ulaşır.",2,
  "Nedeni kütleyle açıklayıp eşit ısı alındığını belirtmeyen cevap 1 puan."),
 ("Sağdaki çaydanlık, ocağın alevi büyütülmüş bir gözüne konsaydı kaynama süresinin nasıl değişeceğini nedeniyle açıklayınız.","Kısalırdı; büyük alev birim zamanda daha çok ısı verir, suyun kaynama sıcaklığına ulaşması için gereken ısı daha kısa sürede sağlanır.",2,
  "Süre değişimini doğru tahmin edip birim zamanda verilen ısıyla açıklamayan cevap 1 puan."),
 ("Sağdaki çaydanlığa soğuk su yerine aynı miktarda ılık su konsaydı kaynama süresi nasıl değişirdi? Açıklayınız.","Kısalırdı; ılık suyun kaynama sıcaklığına kadar olan sıcaklık değişimi daha küçüktür, daha küçük sıcaklık değişimi için daha az ısı gerekir.",3,
  "Doğru tahmini yapıp sıcaklık değişimiyle açıklamayan cevap 2 puan; \"ılık su daha çabuk ısınır\" gibi hızla ilgili yanlış bir gerekçe yazan cevap 1 puan.")],"P46")
# O11
CIZ["P47"]=cubukG(["Asfalt","Kuru kum","Çimenli\ntoprak","Havuz suyu"],[24,21,12,4],"Sıcaklık artışı (°C)",birim=" °C",gen=(5.4,3.0),renk="#ffcc80")
o("veri_yorumlama","zor",
"Belediyede çalışan Sevgi Hanım, yaz günü bir parkta güneş alan dört yüzeyin sıcaklığını sabah 08.00'de ve öğle 13.00'te ölçüyor. Sıcaklık artışları grafikte gösterilmiştir.",
[("Hangi yüzeyin sıcaklığı en az artmıştır? Bu durumu öz ısıyla açıklayınız.","Havuz suyunun sıcaklığı en az artmıştır (4 °C). Suyun öz ısısı büyük olduğu için aynı güneş ışığıyla sıcaklığı az artar.",2,
  "Yüzeyi doğru seçip öz ısıyla açıklamayan cevap 1 puan."),
 ("Kuru kum ile çimenli topraktaki farkın bir nedeni toprağın içindeki sudur. Bu düşünceyi grafik verileriyle ilişkilendiriniz.","Çimenli toprağın sıcaklığı 12 °C, kuru kumunki 21 °C artmıştır. Nemli toprağın içindeki suyun öz ısısı büyük olduğu için toprağı ısıtmak daha çok ısı gerektirir; bu da sıcaklık artışını küçültür.",3,
  "Verileri doğru okuyup suyun öz ısısıyla ilişki kurmayan cevap 1 puan; ilişkiyi kurup verileri kullanmayan cevap 2 puan."),
 ("Sevgi Hanım çocuk oyun alanı için zemin seçecektir. Grafiğe göre hangi zemini önerirsiniz? Gerekçesiyle yazınız.","Çimenli toprak önerilir; gölge olmasa bile sıcaklığı asfalt ve kumdan daha az artar, çocukların yanma ve aşırı ısınma riski azalır. (Havuz suyu zemin olamayacağı için seçilmez.)",2,
  "Çimeni seçip gerekçede grafik verisine değinmeyen cevap 1 puan.")],"P47")
# O12
o("gorus_degerlendirme","orta",
"Isınma konusundaki bir sınıf tartışmasında Okan, \"Bir bardak kaynar çay, bir küvet ılık sudan daha çok ısı içerir; çünkü sıcaklığı daha yüksektir.\" diyor. Görkem ise bu görüşe karşı çıkıyor.",
[("Okan'ın görüşündeki kavram yanılgısını yazınız.","Okan ısı ile sıcaklığı karıştırmaktadır. Sıcaklık bir maddenin ne kadar sıcak olduğunu gösterir; bir maddenin verebileceği ısı ise sıcaklığın yanında kütlesine ve cinsine de bağlıdır.",3,
  "Isı ve sıcaklığın karıştırıldığını belirtip ısının kütleye ve cinse bağlı olduğunu yazmayan cevap 2 puan; yalnız \"Okan yanılıyor\" diyen cevap 0 puan, yalnız kütleye değinen cevap 1 puan."),
 ("Görkem, görüşünü bir günlük yaşam örneğiyle desteklemek istiyor. Uygun bir örnek yazınız.","Örnek: Kaynar çay bardağı odayı ısıtamaz ama sıcak suyla dolu bir küvet banyoyu ısıtır; çünkü küvetteki suyun kütlesi çok büyüktür ve soğurken çok daha fazla ısı verir.",2,
  "Örnek verip örneği kütle ya da ısı miktarıyla ilişkilendirmeyen cevap 1 puan.")])
# O13
CIZ["P48"]=tabw(["Tava","Malzeme","Öz ısı (J/g·°C)","Kütle (g)"],[["1","Alüminyum","0,90","500"],["2","Döküm demir","0,45","2000"],["3","Bakır","0,39","600"]],gen=(5.2,1.8),gw=[.6,1.4,1.4,1])
o("karar_tercih","zor",
"Restoran mutfağında çalışan şef Hakan Bey, iki farklı iş için tava seçecek: sabah kahvaltısında yumurtaları çok çabuk pişirmek ve akşam masaya kızgın hâlde gelip uzun süre sıcak kalacak et servisi yapmak. Elindeki tavaların bilgileri tablodadır.",
[("Hızlı ısınması gereken iş için hangi tavayı seçersiniz? Gerekçesini öz ısı ve kütleyle yazınız.","3 numaralı bakır tava. Öz ısısı en küçük olan bakırdır ve kütlesi döküm tavadan çok küçüktür; aynı ısıyla sıcaklığı en çabuk artar.",3,
  "Bakırı seçip yalnız öz ısıyla ya da yalnız kütleyle gerekçelendiren cevap 2 puan; alüminyumu seçip kütlenin küçüklüğüyle gerekçelendiren cevap 1 puan."),
 ("Akşam servisinde tava ocaktan alındıktan sonra uzun süre sıcak kalmalıdır. Döküm demir tavanın, öz ısısı küçük olduğu hâlde buna neden uygun olabileceğini açıklayınız.","Döküm tavanın kütlesi çok büyüktür (2000 g). Kütle büyük olduğu için aynı sıcaklık düşüşünde tava çok daha fazla ısı verir; bu yüzden geç soğur ve yemeği uzun süre sıcak tutar.",3,
  "Kütlenin büyük olduğunu belirtip verilen ısıyla ilişkilendirmeyen cevap 2 puan; yalnız \"demir ağırdır\" diyen cevap 1 puan."),
 ("Döküm tavanın ısınma süresini öteki tavalarla karşılaştırınız ve bunun hangi işte dezavantaj olduğunu yazınız.","Döküm tava, kütlesi büyük olduğu için uzun sürede ısınır; hızlı pişirilmesi gereken sabah kahvaltısında dezavantajdır.",1,
  "Bu madde tam puan ya da sıfır puanla değerlendirilir; uzun ısınma süresi ve kahvaltı işi birlikte yazılmalıdır.")],"P48")
# O14
GEM["P49"]=("""One panel, a car repair workshop, side view of an open car bonnet. A mechanic in blue overalls pours a clear liquid from a plain unlabelled jug into the car's radiator filler cap at the front of the engine. The front radiator with its thin metal fins is visible behind the grille, connected by black rubber hoses to the engine block. A young apprentice stands beside him watching attentively. Bright, clear, simple illustration. No text, no numbers, no brand logos.""",[])
o("neden_sonuc","zor",
"Otomobil motorları çalışırken çok ısınır. Motorun içindeki kanallarda dolaşan sıvı, motordan ısı alıp öndeki radyatöre taşır ve orada havaya verir. Usta Selim Bey, çırağı Görkem'e bu sistemde neden su kullanıldığını anlatıyor.",
[("Motor soğutma sisteminde neden su kullanıldığını öz ısıyla açıklayınız.","Suyun öz ısısı büyüktür; motordan ısı alırken sıcaklığı az artar ve aynı sıcaklık değişiminde çok miktarda ısı taşıyabilir. Bu sayede motor aşırı ısınmadan soğutulur.",3,
  "Suyun öz ısısının büyük olduğunu yazıp çok ısı taşıma ya da sıcaklığın az artması ile ilişkilendirmeyen cevap 1 puan; ilişkiyi kurup motorun aşırı ısınmasının önlenmesine değinmeyen cevap 2 puan."),
 ("Soğutma sistemine aynı kütlede su yerine zeytinyağı konsaydı motorda ne olurdu? Açıklayınız.","Zeytinyağının öz ısısı küçük olduğu için motordan aldığı ısıyla sıcaklığı çok hızlı artardı; aynı sıcaklık değişiminde daha az ısı taşıyabileceği için motor yeterince soğutulamaz ve aşırı ısınırdı.",2,
  "\"Motor ısınır\" deyip öz ısıyla açıklamayan cevap 1 puan."),
 ("Büyük kamyonların soğutma sistemlerinde otomobillere göre çok daha fazla su bulunur. Bunun nedenini kütle ile açıklayınız.","Kamyon motoru daha çok ısı üretir; soğutma suyunun kütlesi büyük olursa aynı ısıyı aldığında sıcaklığı daha az artar ve sistem motoru daha iyi soğutur.",2,
  "Kütle ile sıcaklık artışı arasındaki ilişkiyi kurup kamyon motorunun daha çok ısı ürettiğine değinmeyen cevap 1 puan.")],"P49")
# O15
CIZ["P50"]=cizgiG([0,1,2,3,4,5],[[20,28,36,44,52,60]],["P sıvısı"],"Isıtma süresi (dk)","Sıcaklık (°C)",ylim=(0,70),gen=(5.0,3.0))
o("deney_yorumlama","kolay",
"Ahmet Bey, 200 g P sıvısını bir ısıtıcıyla ısıtıp sıcaklığını her dakika ölçüyor. Sıvı deney boyunca kaynamıyor ve ısıtıcı her dakika eşit miktarda ısı veriyor.",
[("P sıvısının sıcaklığının 1 dakikada kaç °C arttığını ve 20 °C'den 60 °C'ye kaç dakikada çıktığını yazınız.","Her dakika 8 °C artmaktadır; 20 °C'den 60 °C'ye çıkması 5 dakika sürmüştür.",2,
  "İki değerden yalnız birini doğru yazan cevap 1 puan."),
 ("Ahmet Bey deneyi aynı ısıtıcıyla 100 g P sıvısıyla tekrarlarsa sıvının sıcaklığı 1 dakikada kaç °C artar? Açıklayınız.","16 °C artar. Kütle yarıya inince aynı ısı sıvının sıcaklığını iki kat artırır.",3,
  "Sıcaklığın daha çok artacağını belirtip değeri bulamayan ya da yanlış bulan cevap 2 puan; değeri doğru yazıp açıklama yapmayan cevap 1 puan."),
 ("Grafikteki çizginin düz olmasının (sıcaklığın her dakika eşit artmasının) ne gösterdiğini açıklayınız.","Sıvı her dakika eşit ısı aldığı için sıcaklığı her dakika eşit miktarda artmıştır; aynı maddenin aynı kütlesinde eşit ısı eşit sıcaklık artışı sağlar.",2,
  "Eşit ısı ile eşit sıcaklık artışını ilişkilendirmeyen, yalnız \"düzenli ısınmıştır\" diyen cevap 1 puan.")],"P50")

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
