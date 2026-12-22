KOD="FB.7.4.1"; AD="Ortam değiştiren ışığın izlediği yolu gözlemleyerek kırılma olayına yönelik bilimsel çıkarım yapabilme"
from ciz import *
import math, textwrap
from matplotlib.patches import Arc, Polygon, Rectangle, Circle

# ---------------------------------------------------------------- bu kazanıma özgü çizim yardımcıları
# Kırılma açıları gerçek kırılma indisleriyle hesaplanır (soru metninde Snell yasası kullanılmaz).
NN={"Hava":1.0,"Su":1.333,"Cam":1.5,"Elmas":2.42}
RR={"Hava":"#ffffff","Su":"#cfe8fb","Cam":"#dde6ea","Elmas":"#ecdcf3"}
KIR="#e53935"
def _kir(n1,n2,a): return math.degrees(math.asin(min(1,n1/n2*math.sin(math.radians(a)))))
def _yay(ax,x,y,r,t1,t2,et,c="#c62828",fs=10,rr=1.35):
    ax.add_patch(Arc((x,y),2*r,2*r,theta1=t1,theta2=t2,color=c,lw=1.3))
    m=math.radians((t1+t2)/2); ax.text(x+rr*r*math.cos(m),y+rr*r*math.sin(m),et,color=c,fontsize=fs,ha="center",va="center",weight="bold")
def isin(ax,x0,ust,alt,aci,n=None,yukari=False,kir="h",sec=None,normal=True,aet=None,ad=True,L=2.0,W=2.5,et=None,ru=None,ra=None,adlar=None):
    """Tek kırılma paneli. ust/alt: ortam adları; aci: gelme açısı; yukari=True ise ışık alttaki ortamdan gelir.
       kir: 'h' (hesapla), sayı (zorla), None (çizme). sec: [(etiket, açı)] aday ışınlar. aet: (gelme_et, kırılma_et)."""
    n1,n2=n or (NN.get(ust,1),NN.get(alt,1))
    ax.add_patch(Rectangle((x0-W,0),2*W,W,fc=ru or RR.get(ust,"#fff"),ec="none",zorder=0))
    ax.add_patch(Rectangle((x0-W,-W),2*W,W,fc=ra or RR.get(alt,"#e8f0e0"),ec="none",zorder=0))
    ax.add_patch(Rectangle((x0-W,-W),2*W,2*W,fc="none",ec="#999",lw=.8,zorder=1))
    ax.plot([x0-W,x0+W],[0,0],c="#333",lw=1.5,zorder=2)
    if normal: ax.plot([x0,x0],[-W*.93,W*.93],c="#666",ls="--",lw=1,zorder=2)
    sg=-1 if yukari else 1
    b=(_kir(n2,n1,aci) if yukari else _kir(n1,n2,aci)) if kir=="h" else kir
    a=math.radians(aci); sx,sy=x0-L*math.sin(a),sg*L*math.cos(a)
    ax.plot([sx,x0],[sy,0],c=KIR,lw=2.2,zorder=3); ok(ax,(sx,sy),(sx+(x0-sx)*.6,sy*.4),KIR)
    if b is not None:
        bb=math.radians(b); ex,ey=x0+L*math.sin(bb),-sg*L*math.cos(bb)
        ax.plot([x0,ex],[0,ey],c=KIR,lw=2.2,zorder=3); ok(ax,(x0,0),(x0+(ex-x0)*.62,ey*.62),KIR)
    for lab,ang in (sec or []):
        bb=math.radians(ang); ex,ey=x0+L*math.sin(bb),-sg*L*math.cos(bb)
        ax.plot([x0,ex],[0,ey],c="#1e63b5",lw=1.6,ls=(0,(4,2)),zorder=3)
        ax.text(x0+(L+.3)*math.sin(bb),-sg*(L+.3)*math.cos(bb),lab,fontsize=11,weight="bold",color="#0d47a1",ha="center",va="center")
    if aet:
        r=.55
        if not yukari:
            _yay(ax,x0,0,r,90,90+aci,aet[0])
            if b is not None and aet[1]: _yay(ax,x0,0,r,-90,-90+b,aet[1])
        else:
            _yay(ax,x0,0,r,-90-aci,-90,aet[0])
            if b is not None and aet[1]: _yay(ax,x0,0,r,90-b,90,aet[1])
    nm=adlar or (ust,alt)
    if ad:
        if yukari: ax.text(x0-W+.12,W*.8,nm[0],ha="left",fontsize=10,weight="bold"); ax.text(x0+W-.12,-W*.8,nm[1],ha="right",va="center",fontsize=10,weight="bold")
        else: ax.text(x0+W-.12,W*.8,nm[0],ha="right",fontsize=10,weight="bold"); ax.text(x0-W+.12,-W*.8,nm[1],ha="left",va="center",fontsize=10,weight="bold")
    if et: ax.text(x0,-W-.35,et,ha="center",va="top",fontsize=12,weight="bold")
def isinlar(pan,gen=None,W=2.5):
    def f(ax):
        for i,p in enumerate(pan): isin(ax,i*(2*W+.6),W=W,**p)
        et=any("et" in p for p in pan)
        ax.set_xlim(-W-.1,(len(pan)-1)*(2*W+.6)+W+.1); ax.set_ylim(-W-(1.0 if et else .1),W+.1); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(2.3*len(pan)+.3,6),2.6))
def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def kutu(ax,x,y,t): ax.text(x,y,textwrap.fill(t,18),ha="center",va="center",fontsize=8.3,bbox=dict(boxstyle="round,pad=.35",fc="#e3f2fd",ec="#1565c0",lw=1.2),zorder=3)
    def f(ax):
        ax.set_xlim(-.4,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.3,5.0,8.7]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                kutu(ax,X[lv],y,ifade[k]); k+=1
                hed=[(X[lv+1]-1.3,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for nn,((tx,ty),e) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.3,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if e=="D" else -.2),e,ha="center",va="center",fontsize=9,weight="bold",color="#2e7d32" if e=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+nn+1),ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.7,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6,4.6))
def _kutu(ax,x,y,t,w=18,fs=9,fc="#e3f2fd",ec="#1565c0"):
    ax.text(x,y,textwrap.fill(t,w),ha="center",va="center",fontsize=fs,bbox=dict(boxstyle="round,pad=.4",fc=fc,ec=ec,lw=1.2),zorder=3)
def vir(c):
    import matplotlib.ticker as mt, re
    fn,gen=c
    def f(ax):
        fn(ax); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
def _p01(ax):
    isin(ax,0,"Hava","Su",50,ad=True,L=2.1,W=2.6)
    b=_kir(1,1.333,50)
    _yay(ax,0,0,.6,90,140,"x"); _yay(ax,0,0,.6,-90,-90+b,"y"); _yay(ax,0,0,1.05,-90+b,0,"z",rr=1.18)
    for t,(x,y) in {"1":(-1.75,1.0),"2":(.25,2.25),"3":(1.05,-1.25),"4":(-2.35,.22)}.items():
        ax.text(x,y,t,fontsize=10.5,weight="bold",ha="center",va="center",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
    ax.set_xlim(-2.7,2.7); ax.set_ylim(-2.7,2.7); ax.set_aspect("equal"); ax.axis("off")
CIZ["P01"]=(_p01,(3.3,3.3))
q("kavram_tanima","görselli","kolay",
"Selin, fen defterine havadan suya geçen bir ışığın yolunu çiziyor. Çizgileri 1'den 4'e kadar numaralandırıyor, açıları da x, y ve z harfleriyle gösteriyor.\n\n**Selin'in çiziminde kırılma açısını gösteren harf ile normali gösteren numara hangi seçenekte birlikte verilmiştir?**",
["y ve 2","z ve 2","y ve 4","x ve 2"],
[None,"z, kırılan ışın ile su yüzeyi arasındadır; kırılma açısı yüzeyden değil normalden ölçülür.",
 "4 numaralı çizgi iki ortamı ayıran su yüzeyidir; normal bu yüzeye dik çizilen kesikli çizgidir.",
 "x, gelen ışın ile normal arasındaki açıdır; bu açı gelme açısıdır."],
"Normal, ışığın yüzeye çarptığı noktadan yüzeye dik çizilen kesikli çizgidir; Selin'in çiziminde 2 numarayla gösterilmiştir. Kırılma açısı, sudaki kırılan ışın (3) ile normal arasındaki açıdır; bu da y'dir. z seçeneği en güçlü çeldiricidir: açıyı yüzeyden ölçen öğrenci z'yi seçer, oysa kırılmayla ilgili bütün açılar normalden ölçülür.","P01")
# 2
CIZ["P02"]=isinlar([dict(ust="Hava",alt="Su",aci=0,et="1. deneme"),dict(ust="Hava",alt="Su",aci=45,et="2. deneme")],gen=(5,2.9))
q("deney_yorumlama","görselli","kolay",
"Kerem, karanlık bir odada lazer kalemiyle su dolu bir akvaryumun yüzeyine iki farklı biçimde ışık gönderiyor ve ışığın yolunu çiziyor.\n\n**Kerem'in iki denemesindeki çizimlere dayanarak yapılabilecek çıkarım aşağıdakilerden hangisidir?**",
["Işık, ortam değiştirirken yüzeye eğik geldiğinde doğrultu değiştirir.",
 "Işık, suya her girişinde aynı miktarda doğrultu değiştirir.",
 "Işık, yüzeye dik geldiğinde suya geçemeyip geri döner.",
 "Işık, suya eğik girdiğinde normalden uzaklaşarak ilerler."],
[None,"1. denemede ışık doğrultusunu hiç değiştirmemiştir; kırılma miktarı geliş biçimine bağlıdır.",
 "1. denemede ışın suyun içinde ilerlemeye devam etmiştir; geri dönen bir ışın çizilmemiştir.",
 "2. denemedeki kırılan ışın normale yaklaşmıştır; havadan suya geçen ışık normalden uzaklaşmaz."],
"1. denemede lazer yüzeye dik tutulmuş ve ışık suya geçerken doğrultusunu değiştirmemiştir. 2. denemede ışık yüzeye eğik gelmiş ve suya geçerken normale yaklaşarak kırılmıştır. İki çizim birlikte, kırılmanın yalnız eğik gelişte gözlendiğini gösterir. D seçeneği ışığın yönünü ters okuyan öğrencinin seçeneğidir; havadan suya geçen ışın normale yaklaşır.","P02")
# 3
CIZ["P03"]=tablo(["Ölçüm","Gelme açısı","Kırılma açısı"],[["1","0°","0°"],["2","20°","13°"],["3","40°","25°"],["4","60°","35°"],["5","80°","41°"]],gen=(4.2,2.3))
q("veri_yorumlama","tablolu","kolay",
"Fen kulübündeki bir grup, ışık kutusundan çıkan ince ışını havadan yarım daire biçimli bir cam bloğa farklı açılarla gönderiyor. Her ölçümde gelme ve kırılma açılarını açıölçerden okuyup kaydediyor.\n\n**Grubun ölçüm tablosuna göre aşağıdaki yargılardan hangisi doğrudur?**",
["Gelme açısı büyüdükçe kırılma açısı da büyür ama gelme açısından küçük kalır.",
 "Gelme açısı büyüdükçe kırılma açısı küçülür.",
 "Kırılma açısı her ölçümde gelme açısının yarısı kadardır.",
 "Gelme açısı sıfır olduğunda ışık en çok kırılır."],
[None,"Tabloda kırılma açısı 0°, 13°, 25°, 35°, 41° diye sürekli artmaktadır.",
 "20°'ye karşı 13°, 60°'ye karşı 35° yarı değildir; tek bir sayı ilişkisi aramak veriyle uyuşmaz.",
 "Gelme açısı 0° iken kırılma açısı da 0°'dir; ışık doğrultusunu değiştirmemiştir."],
"Tabloda gelme açısı 0°'den 80°'ye çıkarken kırılma açısı 0°'den 41°'ye çıkmaktadır; iki açı birlikte artar. Eğik gelişlerin hepsinde kırılma açısı gelme açısından küçüktür, çünkü ışık havadan cama geçerken normale yaklaşır. 1. ölçümde ışık dik geldiği için hiç kırılmamıştır; D seçeneği bu satırı yanlış okur.","P03",kurgu="KG3",islev="Öğrenci ölçülen gelme ve kırılma açıları bilgisini yalnız görselden alır.")
# 4
def _p04(ax):
    x=[0,20,40,60,80]
    for ad,nn,s in (("K",1.333,"-o"),("L",1.5,"-s"),("M",2.42,"-^")):
        ax.plot(x,[round(_kir(1,nn,a)) for a in x],s,label=f"Havadan {ad} ortamına")
    ax.set_xticks(x); ax.set_yticks(range(0,60,10)); ax.set_xlabel("Gelme açısı (°)"); ax.set_ylabel("Kırılma açısı (°)")
    ax.grid(alpha=.35); ax.legend(fontsize=8.5); ax.spines[["top","right"]].set_visible(False); ax.set_ylim(0,55)
CIZ["P04"]=(_p04,(5,3.1))
q("grafik_yorumlama","grafikli","orta",
"Bir optik laboratuvarında teknisyen, ışığı havadan K, L ve M adlı üç saydam ortama farklı gelme açılarıyla gönderiyor ve kırılma açılarını grafiğe işliyor.\n\n**Grafikteki verilere göre K, L ve M ortamlarının yoğunluk sıralaması hangisidir?**",
["M > L > K","K > L > M","L > M > K","K = L = M"],
[None,"Kırılma açısı büyük olan ortamın daha yoğun olduğu sanılmıştır; oysa kırılma açısı küçüldükçe ışın normale daha çok yaklaşır.",
 "M'nin kırılma açıları her gelme açısında en küçüktür; M en yoğun ortamdır.",
 "Üç çizgi 0°'de çakışır ama eğik gelişlerde ayrılır; ortamlar aynı yoğunlukta değildir."],
"Aynı gelme açısında kırılma açısı küçük olan ortam ışığı normale daha çok yaklaştırır, yani daha yoğundur. Grafikte örneğin 60°'lik gelişte kırılma açıları K'de yaklaşık 41°, L'de 35°, M'de 21°'dir. Bu yüzden yoğunluk sıralaması M > L > K olur. B seçeneği kırılma açısı büyüdükçe yoğunluğun arttığını sanan öğrencinin seçeneğidir.","P04")
# 5
GEM["P05"]=("""Two panels side by side, side view at eye level, on a plain white kitchen table. Each panel shows an identical tall, straight-sided transparent drinking glass (cylindrical, thin glass walls) with an identical yellow wooden pencil leaning diagonally inside it, the pencil's lower end resting on the bottom of the glass at the left side and the upper end sticking out over the rim at the right side, at the same angle in both panels. Panel 1: the glass is completely EMPTY (no water at all); the pencil looks perfectly straight and continuous. Panel 2: the glass is filled with clear water up to two thirds of its height (water surface clearly visible as a horizontal line); the part of the pencil under the water appears visibly shifted sideways and bent at the water surface, so the pencil looks broken exactly at the water line, while the part above the water looks the same as in panel 1. No hands, no people, no text, no numbers, no arrows.""",["1. bardak","2. bardak"])
q("deney_tasarimi","görselli","kolay",
"Nehir, \"Su dolu bardaktaki kalem neden kırık görünür?\" sorusunu araştırıyor. Özdeş iki bardağa özdeş kalemleri aynı biçimde yerleştirip bardakları yandan inceliyor.\n\n**Nehir'in deneyinde 1. bardağın kullanılmasının amacı aşağıdakilerden hangisidir?**",
["Kalemin kırık görünmesinin sudan kaynaklandığını karşılaştırarak gösterebilmek",
 "Kalemden gelen ışığın camdan geçerken kırıldığını gösterebilmek",
 "Kalemin boyunun su içinde kısaldığını ölçebilmek",
 "Işığın havada da kırıldığını gösterebilmek"],
[None,"1. bardakta da ışık bardağın camından geçmektedir ama kalem düz görünür; kırık görünme camdan kaynaklanmaz.",
 "Kalemin boyu değişmez; değişen, kalemden gelen ışığın göze ulaşırken izlediği yoldur.",
 "Işık tek bir ortamda, yani havada ilerlerken kırılmaz; 1. bardaktaki düz kalem bunu gösterir."],
"Görselde 1. bardak boştur ve kalem düz görünür; 2. bardakta su vardır ve kalem su yüzeyinde kırık görünür. İki bardakta yalnız su olup olmadığı farklıdır, bu yüzden 1. bardak karşılaştırma (kontrol) düzeneğidir. B seçeneği güçlü bir çeldiricidir; ama boş bardakta da ışık camdan geçtiği hâlde kalem düz göründüğü için kırık görünmenin nedeni cam değil sudur.","P05")
# 6
def _p06(ax):
    W=3.2
    ax.add_patch(Rectangle((-W,-2.6),2*W,2.6,fc=RR["Su"],ec="none")); ax.plot([-W,W],[0,0],c="#1565c0",lw=1.6)
    fx,fy=-1.6,-1.5; gx,gy=2.4,2.3
    # kırılma noktası (sayısal)
    best=None
    for i in range(4001):
        px=fx+(gx-fx)*i/4000
        a1=math.atan2(px-fx,-fy); a2=math.atan2(gx-px,gy)
        e=abs(1.333*math.sin(a1)-math.sin(a2))
        if best is None or e<best[0]: best=(e,px)
    px=best[1]
    ax.plot([fx,px],[fy,0],c=KIR,lw=2); ax.plot([px,gx],[0,gy],c=KIR,lw=2); ok(ax,(px,0),(px+(gx-px)*.55,gy*.55),KIR); ok(ax,(fx,fy),(fx+(px-fx)*.55,fy*.45),KIR)
    k=(gy-0)/(gx-px); dx=-1.25; ax.plot([px,px+dx*1.0],[0,dy:=dx*k],c="#777",ls="--",lw=1.2)
    ax.plot([px,px],[-1.0,1.0],c="#666",ls=":",lw=1)
    # balık
    ax.add_patch(matplotlib.patches.Ellipse((fx,fy),.62,.3,fc="#ff8f00",ec="#333",zorder=4)); ax.add_patch(Polygon([(fx-.31,fy),(fx-.52,fy+.17),(fx-.52,fy-.17)],fc="#ff8f00",ec="#333",zorder=4))
    # göz
    ax.add_patch(matplotlib.patches.Ellipse((gx+.12,gy+.1),.42,.24,fc="white",ec="#333",zorder=4)); ax.add_patch(Circle((gx+.02,gy+.07),.08,fc="#333",zorder=5))
    for lab,(x,y) in {"K":(px+dx*1.0,dy),"L":(fx+.05,fy),"M":(fx,fy-.8)}.items():
        ax.plot(x,y,"o",c="#0d47a1",ms=5,zorder=6); ax.text(x+(-.3 if lab!="L" else .15),y-(0 if lab!="L" else .33),lab,fontsize=11,weight="bold",color="#0d47a1",ha="center",va="center")
    ax.text(W-.1,.25,"Hava",ha="right",fontsize=10,weight="bold"); ax.text(W-.1,-.35,"Su",ha="right",fontsize=10,weight="bold",va="top")
    ax.set_xlim(-W,W); ax.set_ylim(-2.7,2.7); ax.set_aspect("equal"); ax.axis("off")
CIZ["P06"]=(_p06,(4.2,3.5))
q("cizim_yorumlama","görselli","orta",
"Bir göletin kenarındaki Aras, suyun içindeki bir balığa yukarıdan eğik bakıyor. Fen öğretmeni, balıktan gelen ışığın Aras'ın gözüne ulaşırken izlediği yolu tahtaya çiziyor; L noktası balığın gerçek yeridir, K ve M ise iki olası görüntü yeridir.\n\n**Öğretmenin çizimine göre Aras balığı hangi noktada görür ve bunun nedeni nedir?**",
["K noktasında; balıktan gelen ışık sudan havaya geçerken kırılır, beyin ışığın düz bir çizgi boyunca geldiğini varsayar.",
 "L noktasında; ışık sudan havaya geçerken kırılsa da göz cismi her zaman gerçek yerinde görür.",
 "M noktasında; ışık sudan havaya geçerken normale yaklaştığı için balık olduğundan derinde görünür.",
 "K noktasında; balıktan gelen ışık su yüzeyinden yansıyarak göze ulaşır."],
[None,"Göz, ışığın kırıldığını algılayamaz; cismi ışığın göze geldiği doğrultunun gerisinde görür. Bu yüzden balık gerçek yerinde görünmez.",
 "Sudan havaya geçen ışık normalden uzaklaşır; bu nedenle balık daha derinde değil daha yakında (yüksekte) görünür.",
 "Nokta doğru seçilmiş ama gerekçe yanlıştır; çizimde ışık yüzeyden yansımamış, havaya geçerek kırılmıştır."],
"Çizimde balıktan çıkan ışık su yüzeyinde normalden uzaklaşarak kırılır ve Aras'ın gözüne ulaşır. Beyin ışığın düz bir çizgi boyunca geldiğini varsaydığı için Aras, gözüne gelen ışının kesikli uzantısı üzerindeki K noktasında bir balık görür. K, balığın gerçek yeri olan L'den daha yüksektedir; bu yüzden sudaki cisimler olduklarından yakında görünür. D seçeneği doğru noktayı verir ama olayı yansımayla açıklar.","P06",kurgu="KG16",islev="Öğrenci noktaların yeri ve ışığın yolu bilgisini yalnız görselden alır.")
# 7
def _p70(ax):
    D=2.4; ax.add_patch(Rectangle((-3,-D),7.6,D,fc=RR["Su"],ec="#333",lw=1.2)); ax.plot([0,0],[-D,1.9],c="#666",ls="--",lw=1)
    a=math.radians(60); ax.plot([-1.9*math.tan(a),0],[1.9,0],c=KIR,lw=2.2); ok(ax,(-1.9*math.tan(a),1.9),(-1.9*math.tan(a)*.45,1.9*.45),KIR)
    xs=[0,.51*D,.855*D,1.732*D]; ax.plot([0,xs[2]],[0,-D],c=KIR,lw=2.2); ok(ax,(0,0),(xs[2]*.6,-D*.6),KIR)
    ax.plot([0,xs[3]],[0,-D],c="#999",ls=":",lw=1.4)
    for i,x in enumerate(xs,1):
        ax.add_patch(Rectangle((x-.2,-D-.22),.4,.22,fc="#455a64",ec="k",zorder=4)); ax.text(x,-D-.5,str(i),ha="center",va="center",fontsize=11,weight="bold")
    ax.text(-2.85,.25,"Hava",fontsize=10,weight="bold"); ax.text(-2.85,-.45,"Su",fontsize=10,weight="bold")
    ax.set_xlim(-3.5,4.8); ax.set_ylim(-3.1,2.1); ax.set_aspect("equal"); ax.axis("off")
CIZ["P70"]=(_p70,(4.8,3.1))
q(tip="varsayim",kalip="görselli",z="zor",g="P70",kurgu="KG5",islev="Öğrenci suya giren ışının hangi alıcıya ulaştığını ve alıcıların yerini yalnız görselden alır.",
k="Robotik kulübündeki Ömer, ışık alıcılarıyla çalışan bir kilit yapıyor. Su dolu saydam kabın tabanına 1, 2, 3 ve 4 numaralı alıcıları yerleştirip yüzeye eğik bir lazer ışını gönderiyor ve ışının yolunu çiziyor. Noktalı çizgi, ışının su olmasaydı izleyeceği yolu gösteriyor. Ömer daha sonra suyu boşaltıp yerine aynı kalınlıkta, sudan daha yoğun saydam bir blok koyuyor.\n\n**Lazerin yeri ve açısı değişmediğine göre ışın bu kez hangi alıcıya ulaşabilir?**",
sira=True,dogru="2",s=["1","2","3","4"],
cel=["Yoğunluk arttıkça ışının normal üzerinde gideceğini düşünür; eğik gelen ışık normale yaklaşır ama onunla çakışmaz.",None,
"Kırılmanın yalnız gelme açısına bağlı olduğunu düşünüp ışının yolunu değiştirmez; ortamın yoğunluğu da kırılmayı etkiler.",
"Yoğun ortamda ışının doğrultusunu koruyacağını sanır; 4 numaralı alıcı kırılmanın hiç olmadığı yolun ucundadır."],
coz="Işın havadan suya geçerken normale yaklaşmış ve 3 numaralı alıcıya ulaşmıştır. Sudan daha yoğun bir ortama aynı açıyla gelen ışık normale daha çok yaklaşır. Bu yüzden ışın, 3 numaralı alıcı ile normal arasındaki bir noktaya düşer. Normalin ucundaki 1 numaralı alıcıya ise yalnız dik gelen ışın ulaşabilir. Aradaki tek alıcı 2 numaralı olandır.")

# 8
CIZ["P07"]=isinlar([dict(ust="Hava",alt="Cam",aci=45,et="1"),dict(ust="Hava",alt="Su",aci=40,yukari=True,kir=24,et="2"),
                     dict(ust="Hava",alt="Su",aci=0,et="3"),dict(ust="Hava",alt="Cam",aci=30,yukari=True,et="4")],gen=(6,1.9),W=2.3)
q("hata_bulma","görselli","kolay",
"Melis, ışığın farklı ortamlar arasındaki geçişlerini ödev için dört ayrı çizimde gösteriyor. Öğretmeni, çizimlerden birinde ışığın yolunun yanlış çizildiğini söylüyor.\n\n**Melis'in hangi numaralı çiziminde ışığın yolu yanlış gösterilmiştir?**",
["2","1","3","4"],
[None,"Havadan cama eğik geçen ışık normale yaklaşır; 1. çizim doğrudur.",
 "Yüzeye dik gelen ışık doğrultusunu değiştirmeden geçer; 3. çizim doğrudur.",
 "Camdan havaya geçen ışık normalden uzaklaşır; 4. çizim doğrudur."],
"2. çizimde ışık sudan havaya geçmektedir. Çok yoğun ortamdan az yoğun ortama eğik geçen ışık normalden uzaklaşır; oysa Melis kırılan ışını normale yaklaşmış çizmiştir. 4. çizimde camdan havaya geçen ışık doğru biçimde normalden uzaklaşmıştır. 3. çizimi yanlış sanan öğrenci, dik gelen ışığın da kırılması gerektiğini düşünmektedir.","P07")
# 9
q("dy_dizisi","D-Y","orta",
"Fen öğretmeni Gizem Hanım, ışığın kırılması konusunun sonunda sınıfa aşağıdaki beş ifadeyi yazıyor ve öğrencilerden her birini doğru (D) ya da yanlış (Y) olarak değerlendirmelerini istiyor.\n\n1. Işık bir saydam ortamdan başka bir saydam ortama eğik geçerken doğrultu değiştirir.\n2. Yüzeye dik gelen ışık en çok kırılan ışındır.\n3. Işık sudan havaya eğik geçerken normale yaklaşır.\n4. Gelme açısı, gelen ışın ile normal arasındaki açıdır.\n5. Prizmadan geçen beyaz ışık renklerine ayrılır.\n\n**İfadeleri doğru değerlendiren bir öğrencinin cevapları sırasıyla hangisidir?**",
["D, Y, Y, D, D","D, D, Y, D, D","D, Y, D, D, D","D, Y, Y, Y, D"],
[None,"Dik gelen ışık hiç kırılmaz; 2. ifadeyi doğru sanan öğrenci bu seçeneği işaretler.",
 "Sudan havaya geçen ışık normalden uzaklaşır; 3. ifade yanlıştır.",
 "Gelme açısı normalden ölçülür; 4. ifade doğrudur. Açıyı yüzeyden ölçen öğrenci bu ifadeye Y der."],
"1. ifade kırılmanın tanımıdır (D). Dik gelen ışık doğrultu değiştirmez, bu yüzden 2. ifade yanlıştır (Y). Sudan havaya eğik geçen ışık normalden uzaklaşır; 3. ifade yanlıştır (Y). 4. ifade gelme açısının doğru tanımıdır (D), 5. ifade ise prizmada beyaz ışığın renklerine ayrılmasını anlatır (D). En güçlü çeldirici, dik gelen ışığın en çok kırıldığını sanan öğrencinin 2. ifadeye D demesidir.",kurgu="KG4")
# 10
CIZ["P08"]=agac(["Işık sudan havaya eğik geçerken normalden uzaklaşır.",
                 "Yüzeye dik gelen ışık doğrultusunu değiştirmez.","Işık havadan cama eğik geçerken normale yaklaşır.",
                 "Gelme açısı, gelen ışın ile yüzey arasındaki açıdır.","Kırılma, ışığın tek bir ortamda ilerlerken doğrultu değiştirmesidir.",
                 "Elmas, havadan gelen ışığı camdan daha az kırar.","Su dolu bardaktaki kalem suyun içinde gerçekten bükülür."])
T.append(dict(tip="dallanmis_agac",kalip="görselli",z="zor",g="P08",kurgu="KG8",
 k="Bir optik müzesinin zemininde ışıklı kutular var. Ziyaretçi bastığı kutudaki ifadeyi doğru bulursa D, yanlış bulursa Y yönüne ilerliyor; yalnız bir çıkışın kapısı açılıyor.\n\n**Kararlarının tümü doğru olan ziyaretçi hangi çıkışın kapısını açar?**",
 s=["2",
 "1",
 "4",
 "6"],
 cel=[None,
 "Gelme açısını gelen ışın ile yüzey arasındaki açı sanan öğrenci son kutuda D okunu izler ve 1. çıkışa ulaşır.",
 "Dik gelen ışığın da kırıldığını düşünen öğrenci ikinci kutuda Y'yi seçer; ardından doğru olarak Y'yi izleyip 4. çıkışa ulaşır.",
 "Sudan havaya geçen ışığın normale yaklaştığını sanan öğrenci ilk kutuda Y'yi seçer; elmasla ilgili ifadeyi doğru değerlendirip 6. çıkışa ulaşır."],
 coz="İlk ifade doğrudur (D): sudan havaya geçen ışık normalden uzaklaşır. D oku \"Yüzeye dik gelen ışık doğrultusunu değiştirmez.\" kutusuna gider; bu da doğrudur. Ardından gelen \"Gelme açısı, gelen ışın ile yüzey arasındaki açıdır.\" ifadesi yanlıştır, çünkü açı normalden ölçülür; Y oku 2. çıkışa ulaşır. 1. çıkış en güçlü çeldiricidir ve açıyı yüzeyden ölçme yanılgısından kaynaklanır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 11
GEM["P09"]=("""Two panels side by side, dark classroom laboratory, side view, on a black table. Each panel: on the left a small rectangular light box (ray box) sends a single narrow straight beam to the right into an identical equilateral triangular glass prism standing on the table; on the right side stands an identical white vertical paper screen. Panel 1: the beam from the ray box is WHITE; after passing through the prism it bends downward and spreads into a fan of colours that lands on the screen as a vertical band of rainbow colours in the correct order (red at the top, then orange, yellow, green, blue, violet at the bottom). Panel 2: a red transparent colour filter sheet is attached in front of the ray box so the beam is RED; after the prism the red beam bends downward by about the same amount as the red part in panel 1 and lands on the screen as a single small red spot; no other colours appear anywhere. The prism, ray box and screen are in identical positions in both panels. No people, no text, no numbers.""",["1. düzenek","2. düzenek"])
q("hipotez_sinama","görselli","orta",
"Ada, prizmadan geçen beyaz ışığın renkli bir şerit oluşturduğunu görünce \"Prizmanın camı, içinden geçen ışığa yeni renkler ekliyor.\" hipotezini kuruyor. Öğretmeni ona iki düzenek hazırlıyor.\n\n**Hangi gözlem Ada'nın hipotezini çürütür?**",
["Kırmızı ışık prizmadan geçtikten sonra perdede yalnız kırmızı renkte görünmüştür.",
 "Beyaz ışık prizmadan geçtikten sonra perdede renkli bir şerit oluşturmuştur.",
 "Kırmızı ışık prizmadan geçerken doğrultusunu değiştirmiştir.",
 "Prizmadan çıkan ışınlar perdeye prizmaya girdikleri yerden daha aşağıda ulaşmıştır."],
[None,"Bu gözlem Ada'nın hipotezini kurmasına yol açan gözlemdir; hipotezle çelişmez.",
 "Doğrultu değiştirmesi ışığın kırıldığını gösterir; renk eklenip eklenmediği hakkında bilgi vermez.",
 "Işınların aşağı doğru sapması kırılmayı gösterir; prizmanın renk ekleyip eklemediğini sınamaz."],
"Prizma ışığa renk ekleseydi, tek renkli kırmızı ışık da prizmadan çıkınca başka renkler oluşturmalıydı. 2. düzenekte perdede yalnız kırmızı bir nokta görülmüştür; demek ki prizma renk üretmez, beyaz ışığın içindeki renkleri farklı miktarlarda kırarak birbirinden ayırır. B seçeneği hipotezi destekliyor gibi görünse de iki açıklamayla da uyumlu olduğu için hipotezi sınamaz.","P09")
# 12
q("model_benzetme","uzun şıklı","kolay",
"Bir ilkokulda öğretmenlik yapan Burcu Hanım, öğrencilerine gökkuşağının nasıl oluştuğunu okul bahçesinde göstermek istiyor. Gökkuşağında güneş ışığının yağmur damlalarına girip çıkarken kırıldığını ve renklerine ayrıldığını biliyor.\n\n**Burcu Hanım'ın yapabileceği en uygun model etkinlik aşağıdakilerden hangisidir?**",
["Güneş arkasında kalacak biçimde durup bahçe hortumuyla havaya ince su zerrecikleri püskürtmek",
 "Güneşe dönük biçimde durup bir düz aynayla güneş ışığını duvara yansıtmak",
 "Güneşli bir günde bir ağacın gölgesinin gün içinde nasıl değiştiğini gözlemek",
 "Bulutlu bir günde bahçe hortumuyla yere su döküp oluşan su birikintisine bakmak"],
[None,"Düz ayna ışığı yansıtır; ışık başka bir ortama geçmediği için renklerine ayrılmaz.",
 "Gölge, ışığın doğrusal yayılmasıyla ilgilidir; kırılmayı ve renklere ayrılmayı göstermez.",
 "Gökkuşağı için güneş ışığının su damlalarından geçmesi gerekir; bulutlu havada ve birikintide bu koşul sağlanmaz."],
"Gökkuşağı, güneş ışığının havadaki su damlalarına girip çıkarken kırılması ve renklerine ayrılmasıyla oluşur; bu sırada Güneş gözlemcinin arkasındadır. Hortumla püskürtülen ince su zerrecikleri yağmur damlalarının yerini tutar ve güneş arkadayken küçük bir gökkuşağı görülür. Ayna seçeneği ışıkla yapılan bir etkinlik olduğu için çekici görünür, ancak yansıma kırılmanın modeli değildir.")
# 13
q(tip="karsilastirma",kalip="bağlam",z="kolay",kurgu="KG2",
k="Işıklı su gösterisi hazırlayan bir teknisyen, tek renkli yeşil bir ışını havuzun yüzeyine eğik olarak gönderiyor. Havuzun yan camından bakan Ece, ışının havadaki ve sudaki bölümlerini karşılaştırıyor.\n\n**Ece'nin karşılaştırması sonunda ışınla ilgili yazabileceği sonuç hangisidir?**",
s=["Doğrultusu değişmiş, rengi değişmemiştir.","Rengi değişmiş, doğrultusu değişmemiştir.","Doğrultusu da rengi de değişmiştir.","Doğrultusu da rengi de değişmemiştir."],
cel=[None,"Suyun ışığı boyadığını, ışığın ise her ortamda aynı doğrultuda gittiğini düşünür.",
"Prizmadaki renkleri hatırlayıp her kırılmada renk oluşacağını sanır; tek renkli ışık ayrılacak başka renk içermez.",
"Işının eğik geldiğini gözden kaçırır; doğrultunun korunması yalnız dik gelişte görülür."],
coz="Işın havadan suya eğik geçerken kırılır ve normale yaklaşır; bu yüzden sudaki doğrultusu havadakinden farklıdır. Prizmada renklerin görülmesi, beyaz ışığın farklı renkleri içermesinden kaynaklanır. Burada gönderilen ışık tek renklidir; suya geçince yine yeşildir. Sonuçta doğrultu değişir, renk değişmez.")

# 14
CIZ["P10"]=isinlar([dict(ust="Hava",alt="K",aci=50,n=(1,1.3),ra="#e8f5e9",et="1"),dict(ust="Hava",alt="L",aci=50,n=(1,2.0),ra="#c8e6c9",et="2"),
                     dict(ust="Hava",alt="M",aci=50,n=(1,1.6),ra="#dcedc8",et="3")],gen=(6,2.15),W=2.3)
q("varsayim","görselli","zor",
"Bir araştırmacı, ışığı havadan K, L ve M adlı üç saydam maddeye aynı gelme açısıyla gönderiyor ve kırılan ışınları çiziyor.\n\n**Işık L maddesinden M maddesine eğik olarak geçseydi nasıl bir yol izlerdi?**",
["Normalden uzaklaşarak kırılırdı.","Normale yaklaşarak kırılırdı.","Hiç kırılmadan doğrultusunu korurdu.","Ayırma yüzeyinden geri dönerdi."],
[None,"L'nin M'den daha az yoğun olduğu sanılmıştır; çizimlerde L'deki kırılan ışın normale M'dekinden daha çok yaklaşmıştır.",
 "L ile M'nin yoğunlukları farklıdır; eğik gelen ışık bu iki madde arasında kırılır.",
 "Işık iki saydam madde arasında kırılarak geçer; çizimlerde geri dönmeyi gösteren bir veri yoktur."],
"Aynı gelme açısında ışını normale en çok yaklaştıran madde en yoğundur. Çizimlerde kırılan ışın normale en çok 2. panelde (L), sonra 3. panelde (M), en az 1. panelde (K) yaklaşmıştır; yoğunluk sırası L > M > K'dir. Işık L'den M'ye geçerken çok yoğun ortamdan az yoğun ortama geçer ve normalden uzaklaşır. B seçeneği yoğunluk sıralamasını ters kuran öğrencinin seçeneğidir.","P10")
# 15
def _p11(ax):
    W=2.6; kat=[("Hava","#ffffff",None),("K","#e3f2fd",30),("L","#bbdefb",40),("M","#90caf9",20)]
    ang=[55,30,40,20]; y=3.0; x=-1.9; H=[1.2,1.0,1.0,1.1]
    top=y
    for i,(ad,rk,_) in enumerate(kat):
        ax.add_patch(Rectangle((-W,top-H[i]),2*W,H[i],fc=rk,ec="#555",lw=.9)); ax.text(W-.1,top-H[i]/2,ad,ha="right",va="center",fontsize=11,weight="bold"); top-=H[i]
    top=y; px,py=x,y
    for i in range(4):
        a=math.radians(ang[i]); nx,ny=px+H[i]*math.tan(a),py-H[i]
        ax.plot([px,nx],[py,ny],c=KIR,lw=2.2); ok(ax,(px,py),(px+(nx-px)*.6,py-H[i]*.6),KIR)
        if i>0: ax.plot([px,px],[py+.45,py-.45],c="#666",ls="--",lw=1)
        px,py=nx,ny
    ax.set_xlim(-W,W); ax.set_ylim(y-sum(H)-.1,y+.1); ax.set_aspect("equal"); ax.axis("off")
CIZ["P11"]=(_p11,(3.4,3.0))
q("karsilastirma","görselli","zor",
"Bir malzeme mühendisi, havadan gelen bir ışını üst üste konmuş K, L ve M adlı saydam katmanlardan geçiriyor. Işının her ayırma yüzeyinde izlediği yolu, normalleri kesikli çizgiyle göstererek çiziyor.\n\n**Mühendisin çizimine göre katmanların yoğunlukları için hangi sıralama doğrudur?**",
["M > K > L","K > L > M","L > K > M","M > L > K"],
[None,"Işının katmanları geçiş sırası yoğunluk sırası sanılmıştır; yoğunluk ışının normale ne kadar yaklaştığına bakılarak bulunur.",
 "Kırılan ışın normalden ne kadar uzaksa katmanın o kadar yoğun olduğu sanılmıştır; ilişki terstir.",
 "K'den L'ye geçerken ışın normalden uzaklaşmıştır; bu yüzden L, K'den daha az yoğundur."],
"Işın normalle ne kadar küçük açı yapıyorsa bulunduğu katman o kadar yoğundur. Çizimde ışın havadan K'ye girerken normale yaklaşır, K'den L'ye geçerken normalden biraz uzaklaşır, L'den M'ye geçerken ise normale en çok yaklaşır. Işının normalle yaptığı açı en küçük M'de, sonra K'de, en büyük L'dedir; sıralama M > K > L'dir. D seçeneği L'yi K'den yoğun sanan, K-L yüzeyindeki uzaklaşmayı gözden kaçıran öğrencinin seçeneğidir.","P11")
# 16
CIZ["P12"]=isinlar([dict(ust="K",alt="L",aci=35,n=(1.6,1.2),ru="#d1c4e9",ra="#f3e5f5")],gen=(2.9,2.9))
q("onculu","görselli","orta",
"Optik dersinde öğretmen, K maddesinden L maddesine eğik gönderilen bir ışığın yolunu tahtaya çiziyor ve öğrencilerden aşağıdaki yargıları değerlendirmelerini istiyor.\n\nI. K maddesi L maddesinden daha yoğundur.\nII. Işık L'den K'ye aynı yoldan geri gönderilseydi normale yaklaşarak kırılırdı.\nIII. Işık K'den L'ye yüzeye dik gönderilseydi kırılmadan geçerdi.\n\n**Tahtadaki çizime göre yargılardan hangileri doğrudur?**",
ONC2,["Işığın geri gönderildiği durum (II) ve dik geliş (III) de doğrudur.","I de doğrudur; ışığın normalden uzaklaşması K'nin daha yoğun olduğunu gösterir.",
 "II de doğrudur; L'den K'ye geçen ışık az yoğundan çok yoğuna geçer ve normale yaklaşır.",None],
"Çizimde ışın K'den L'ye geçerken normalden uzaklaşmıştır; bu, ışığın çok yoğun ortamdan az yoğun ortama geçtiğini, yani K'nin daha yoğun olduğunu gösterir (I). Işık L'den K'ye gönderilirse az yoğundan çok yoğuna geçer ve normale yaklaşır (II). Yüzeye dik gelen ışık hangi maddeler arasında olursa olsun kırılmaz (III). Üç yargı da doğrudur; yalnız I'i seçen öğrenci II ve III'ün de çizimden çıkarılabileceğini gözden kaçırır.","P12",sira=True,dogru="I, II ve III")
# 17
CIZ["P13"]=tablo(["Deneme","Işığın geçtiği ortamlar","Gelme açısı"],[["1","Havadan suya","30°"],["2","Havadan cama","30°"],["3","Havadan suya","50°"],["4","Havadan elmasa","50°"],["5","Havadan cama","60°"]],gen=(4.6,2.3))
q("deney_tasarimi","tablolu","orta",
"Doruk, \"Işığın kırılma miktarı, geçtiği maddenin cinsine bağlı mıdır?\" sorusunu araştırmak için yapabileceği denemeleri bir tabloda planlıyor.\n\n**Doruk'un araştırma sorusunu yanıtlamak için karşılaştırması gereken iki deneme hangisidir?**",
["1 ve 2","1 ve 3","2 ve 5","3 ve 5"],
[None,"1 ve 3'te madde aynıdır (su), yalnız gelme açısı değişmiştir; bu çift gelme açısının etkisini gösterir.",
 "2 ve 5'te madde aynıdır (cam); değişen yalnız gelme açısıdır.",
 "3 ve 5'te hem madde hem gelme açısı farklıdır; farkın hangi değişkenden kaynaklandığı anlaşılamaz."],
"Maddenin cinsinin etkisini görmek için madde değişmeli, gelme açısı ise aynı tutulmalıdır. Tabloda 1 ve 2. denemelerde gelme açısı 30°'dir ve ışık biri suya biri cama geçmektedir. 3 ve 4. denemeler de bu koşulu sağlar, ancak seçeneklerde yoktur. D seçeneği iki değişkeni birden değiştirdiği için güvenilir bir karşılaştırma sağlamaz.","P13")
# 18
q("deney_tasarimi","bağlam","kolay",
"Işığın sudaki yolunu inceleyen Yağmur, karanlık odada lazer kalemiyle bir akvaryuma ışık gönderiyor ama ışının suyun içindeki yolunu göremiyor. Öğretmeni suya birkaç damla süt eklemesini ve suyun üstündeki havaya bir miktar tütsü dumanı vermesini öneriyor.\n\n**Öğretmenin bu öneriyi yapmasının amacı aşağıdakilerden hangisidir?**",
["Işının havada ve suda izlediği yolun görünür olmasını sağlamak",
 "Suyun yoğunluğunu artırarak ışığın daha çok kırılmasını sağlamak",
 "Işığın suya geçerken renklerine ayrılmasını sağlamak",
 "Işığın su yüzeyinden yansımasını tamamen önlemek"],
[None,"Birkaç damla süt suyun kırma özelliğini fark edilir biçimde değiştirmez; amaç ölçülen değeri değiştirmek değildir.",
 "Süt ve duman ışığı renklerine ayırmaz; renklere ayrılma prizma gibi düzeneklerde gözlenir.",
 "Süt ve duman yüzeydeki yansımayı engellemez; yalnız ışığın yolunu izlemeyi kolaylaştırır."],
"Saf su ve temiz hava ışığı yanlara çok az saçtığı için lazer ışınının yolu karanlıkta zor görülür. Sudaki süt damlacıkları ve havadaki duman parçacıkları ışığın bir kısmını gözümüze doğru saçar; böylece ışının iki ortamdaki yolu ve kırıldığı nokta görünür hâle gelir. B seçeneği çekicidir ama birkaç damla süt suyun kırma özelliğini fark edilir biçimde değiştirmez; düzeneğin amacı yalnız gözlemi kolaylaştırmaktır.")
# 19
def _p15(ax):
    R=2.2
    ax.add_patch(Wedge((0,0),R*.78,180,360,fc=RR["Cam"],ec="#555",lw=1.2))
    ax.add_patch(Circle((0,0),R,fc="none",ec="#333",lw=1.2))
    for d in range(0,360,5):
        t=math.radians(d); L=.16 if d%10==0 else .08
        ax.plot([R*math.cos(t),(R-L)*math.cos(t)],[R*math.sin(t),(R-L)*math.sin(t)],c="#333",lw=.8)
    for d in range(0,91,10):
        for base,sgn in ((90,1),(90,-1),(270,1),(270,-1)):
            if d==0 and sgn<0: continue
            t=math.radians(base+sgn*d); ax.text((R+.28)*math.cos(t),(R+.28)*math.sin(t),str(d),fontsize=7,ha="center",va="center")
    ax.plot([-R,R],[0,0],c="#333",lw=1); ax.plot([0,0],[-R,R],c="#666",ls="--",lw=1)
    a=math.radians(60); b=math.radians(_kir(1,1.5,60))
    sx,sy=-R*.95*math.sin(a),R*.95*math.cos(a); ax.plot([sx,0],[sy,0],c=KIR,lw=2); ok(ax,(sx,sy),(sx*.45,sy*.45),KIR)
    ex,ey=R*.95*math.sin(b),-R*.95*math.cos(b); ax.plot([0,ex],[0,ey],c=KIR,lw=2); ok(ax,(0,0),(ex*.6,ey*.6),KIR)
    ax.text(-R+.15,.18,"Hava",fontsize=9.5,weight="bold"); ax.text(-.55,-1.25,"Cam blok",fontsize=9.5,weight="bold",ha="center")
    ax.set_xlim(-R-.5,R+.5); ax.set_ylim(-R-.5,R+.5); ax.set_aspect("equal"); ax.axis("off")
CIZ["P14"]=(_p15,(3.4,3.4))
q("veri_yorumlama","görselli","kolay",
"Okul laboratuvarında Tuna, yarım daire biçimli bir cam bloğu dairesel bir açıölçerin ortasına yerleştiriyor. Işık kutusundan gelen ince ışını bloğun düz yüzünün tam ortasına gönderiyor.\n\n**Açıölçere göre bu ışının gelme açısı ve kırılma açısı hangi seçenekte doğru verilmiştir?**",
["Gelme açısı 60°, kırılma açısı 35°","Gelme açısı 30°, kırılma açısı 55°","Gelme açısı 60°, kırılma açısı 55°","Gelme açısı 35°, kırılma açısı 60°"],
[None,"İki açı da yüzeyden (yatay çizgiden) ölçülmüştür; açılar normalden ölçülmelidir.",
 "Gelme açısı doğru okunmuş, kırılma açısı ise yüzeyden ölçülmüştür.",
 "Açılar yer değiştirmiştir; 60° gelen ışın ile normal arasındaki açıdır."],
"Açıölçerin sıfır çizgileri kesikli normal üzerindedir; açılar bu çizgiden okunur. Havadaki gelen ışın normalle 60°, camdaki kırılan ışın normalle yaklaşık 35° yapmaktadır. Işık havadan cama geçtiği için kırılma açısının gelme açısından küçük olması da bu okumayı doğrular. B seçeneği açıları yatay yüzeyden ölçen öğrencinin bulduğu değerlerdir.","P14")
# 20
def _p16(ax):
    W=3.0; ax.add_patch(Rectangle((-W,-1.0),2*W,2.0,fc=RR["Cam"],ec="#333",lw=1.4))
    a=math.radians(45); b=math.radians(_kir(1,1.5,45)); x0=-1.6
    sx,sy=x0-1.3*math.sin(a),1.0+1.3*math.cos(a); ax.plot([sx,x0],[sy,1.0],c=KIR,lw=2.2); ok(ax,(sx,sy),(sx+(x0-sx)*.6,sy-(sy-1)*.6),KIR)
    x1=x0+2.0*math.tan(b); ax.plot([x0,x1],[1.0,-1.0],c=KIR,lw=2.2); ok(ax,(x0,1),(x0+(x1-x0)*.6,1-1.2),KIR)
    for xx,yy in ((x0,1.0),(x1,-1.0)): ax.plot([xx,xx],[yy-.7,yy+.7],c="#666",ls="--",lw=1)
    for lab,ang in (("1",15),("2",math.degrees(b)),("3",45),("4",68)):
        t=math.radians(ang); ex,ey=x1+1.5*math.sin(t),-1.0-1.5*math.cos(t)
        ax.plot([x1,ex],[-1.0,ey],c="#1e63b5",lw=1.6,ls=(0,(4,2))); ax.text(x1+1.75*math.sin(t),-1.0-1.75*math.cos(t),lab,fontsize=11,weight="bold",color="#0d47a1",ha="center",va="center")
    ax.text(W-.1,1.2,"Hava",ha="right",fontsize=10,weight="bold"); ax.text(W-.1,0,"Cam",ha="right",va="center",fontsize=10,weight="bold"); ax.text(W-.1,-1.25,"Hava",ha="right",va="top",fontsize=10,weight="bold")
    ax.set_xlim(-W-.1,W+.1); ax.set_ylim(-3.0,2.9); ax.set_aspect("equal"); ax.axis("off")
CIZ["P15"]=(_p16,(3.6,3.5))
q("cizim_yorumlama","görselli","zor",
"Bir gözlükçü dükkânında çalışan Leyla Hanım, kalın ve iki yüzü birbirine paralel bir cam levhaya havadan eğik bir ışın gönderiyor. Işının camın içindeki yolunu çiziyor ve camdan çıktıktan sonra izleyebileceği dört yolu numaralandırıyor.\n\n**Işın camdan havaya çıktıktan sonra hangi yolu izler?**",
["3","1","2","4"],
[None,"Camdan havaya geçen ışık normale yaklaşmaz, normalden uzaklaşır.",
 "Işığın camdan çıkarken doğrultusunu koruduğu sanılmıştır; çok yoğundan az yoğuna eğik geçen ışık kırılır.",
 "Işık normalden uzaklaşır ama ilk geliş açısından daha fazla sapmaz; iki yüzey paralel olduğu için çıkan ışın gelen ışına paraleldir."],
"Işık havadan cama girerken normale yaklaşmış, camın içinde daha küçük bir açıyla ilerlemiştir. Alt yüzeyde camdan havaya geçerken bu kez normalden uzaklaşır. Levhanın iki yüzü paralel ve iki taraftaki ortam aynı (hava) olduğu için ışın, girdiği andaki doğrultuya paralel olarak, yani 3 numaralı yolu izleyerek çıkar. 2 numaralı yol, ışığın camdan çıkarken kırılmadığını sanan öğrencinin seçeneğidir.","P15")
# 21
def _p17(ax):
    oran=["%0","%20","%40","%60"]; nn=[1.333,1.364,1.399,1.442]; v=[round(_kir(1,x,50),1) for x in nn]
    ax.bar(oran,v,color="#81d4fa",ec="#333",width=.6)
    for i,x in enumerate(v): ax.text(i,x+.4,f"{x:g}".replace(".",","),ha="center",fontsize=9)
    ax.set_ylim(25,37); ax.set_xlabel("Şekerli sudaki şeker oranı"); ax.set_ylabel("Kırılma açısı (°)"); ax.spines[["top","right"]].set_visible(False)
CIZ["P16"]=vir((_p17,(4.6,3.0)))
q("grafik_yorumlama","grafikli","orta",
"Bir şekerleme fabrikasındaki kalite kontrol uzmanı, farklı oranlarda şeker içeren dört çözeltiye havadan 50°'lik gelme açısıyla ışık gönderiyor ve kırılma açılarını ölçüyor.\n\n**Grafikteki ölçümlerden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?**",
["Çözeltideki şeker oranı arttıkça ışık normale daha çok yaklaşır.",
 "Çözeltideki şeker oranı arttıkça ışık normalden daha çok uzaklaşır.",
 "Şeker oranı, ışığın kırılma miktarını etkilemez.",
 "Şeker oranı arttıkça ışık çözeltiye geçemez hâle gelir."],
[None,"Kırılma açısı küçülmektedir; kırılma açısının küçülmesi ışının normale yaklaştığını gösterir.",
 "Kırılma açıları 35,1°'den 32,1°'ye düzenli olarak azalmıştır; etki vardır.",
 "Bütün çözeltilerde bir kırılma açısı ölçülmüştür; ışık her çözeltiye geçmiştir."],
"Gelme açısı her ölçümde 50° olduğu hâlde kırılma açısı, şeker oranı %0'dan %60'a çıktıkça 35,1°'den 32,1°'ye düşmüştür. Kırılma açısının küçülmesi, ışığın normale daha çok yaklaştığını gösterir. Bu da şeker oranı arttıkça çözeltinin ışığı daha çok kıran, daha yoğun bir ortam olduğunu düşündürür. B seçeneği küçülen açıyı uzaklaşma diye yorumlayan öğrencinin seçeneğidir.","P16")
# 22
def _p18(ax):
    x=[0,10,20,30,40]; y=[round(_kir(1.333,1,a)) for a in x]
    ax.plot(x,y,"-o",c="#e65100",label="Sudan havaya"); ax.plot([0,45],[0,45],":",c="#777",label="Kırılma açısı = gelme açısı")
    ax.set_xticks(x); ax.set_yticks(range(0,70,10)); ax.set_xlabel("Gelme açısı (°)"); ax.set_ylabel("Kırılma açısı (°)")
    ax.grid(alpha=.35); ax.legend(fontsize=8.5); ax.spines[["top","right"]].set_visible(False); ax.set_ylim(0,65); ax.set_xlim(0,45)
CIZ["P17"]=(_p18,(4.8,3.1))
q("grafik_yorumlama","grafikli","orta",
"Bir dalış okulundaki eğitmen, havuzun dibine yerleştirdiği su geçirmez bir lambanın ışığını farklı açılarla su yüzeyine gönderiyor. Işığın havaya çıkarken yaptığı kırılma açılarını ölçüp grafiğe işliyor.\n\n**Eğitmenin grafiğine göre sudan havaya geçen ışık için hangisi doğrudur?**",
["Eğik gelen ışık normalden uzaklaşarak kırılır.","Eğik gelen ışık normale yaklaşarak kırılır.","Gelme açısı arttıkça kırılma açısı azalır.","Işık sudan havaya geçerken hiç kırılmaz."],
[None,"Grafikte kırılma açısı her eğik gelişte gelme açısından büyüktür; bu normale yaklaşma değil uzaklaşmadır.",
 "Grafikte gelme açısı arttıkça kırılma açısı da artmaktadır.",
 "Yalnız 0°'de iki açı eşittir; eğik gelişlerde ışık kırılmıştır."],
"Grafikteki noktaların hepsi kesikli \"kırılma açısı = gelme açısı\" çizgisinin üstündedir; örneğin 30°'lik gelişte kırılma açısı yaklaşık 42°'dir. Kırılma açısının gelme açısından büyük olması, ışığın sudan havaya geçerken normalden uzaklaştığını gösterir. B seçeneği havadan suya geçişte doğru olan bilgiyi bu duruma uygulayan öğrencinin seçeneğidir.","P17")
# 23
GEM["P18"]=("""Two panels side by side, side view of the same scene. On a table stands an opaque ceramic coffee mug (straight sides, no handle visible). A single shiny coin lies flat on the bottom of the mug, near the side closest to the viewer's eye. On the left edge of each panel, at exactly the same position, a child's eye and face is seen in profile looking down at the mug from a low angle, so the line of sight just passes over the near rim of the mug. Panel 1: the mug is EMPTY; the coin is completely hidden behind the rim of the mug and cannot be seen by the child (show the coin with a light dashed outline through the mug wall so the reader knows where it is). Panel 2: the mug is filled with clear water almost to the top; the eye, mug and coin are in exactly the same positions as in panel 1, and now the coin appears slightly raised and visible to the child above the rim. No arrows, no light rays, no text, no numbers.""",["1. durum","2. durum"])
q("neden_sonuc","görselli","orta",
"Kardeşiyle sihirbazlık oyunu oynayan Emir, kupanın dibine bir madeni para koyuyor. Kardeşi başını hiç oynatmadan kupaya bakarken Emir kupaya yavaşça su dolduruyor.\n\n**Kardeşinin 2. durumda parayı görebilmesinin nedeni aşağıdakilerden hangisidir?**",
["Paradan gelen ışık sudan havaya geçerken normalden uzaklaşarak kırılır ve göze ulaşır.",
 "Su, parayı kaldırma kuvvetiyle yukarı doğru iter ve para kupanın kenarından görünür hâle gelir.",
 "Paradan gelen ışık sudan havaya geçerken normale yaklaşarak kırılır ve göze ulaşır.",
 "Paradan gelen ışık suyun yüzeyinden yansıyarak göze ulaşır."],
[None,"Para yerinden oynamaz; değişen yalnız paradan gelen ışığın izlediği yoldur.",
 "Sudan havaya geçen ışık normale yaklaşmaz, uzaklaşır; ışığın göze doğru eğilmesini sağlayan budur.",
 "Su yüzeyinde bir miktar yansıma olsa da paranın görünmesini sağlayan, paradan gelen ışığın havaya geçerken kırılmasıdır."],
"1. durumda paradan gelen ışık düz bir çizgide ilerlediği için kupanın kenarına çarpar ve göze ulaşamaz. 2. durumda ışık su yüzeyinden havaya geçerken normalden uzaklaşarak kırılır; doğrultusu değiştiği için kupanın kenarının üstünden geçip göze ulaşır. B seçeneği yaygın bir yanılgıdır: metal para suda yüzmez, yerinde kalır.","P18")
# 24
CIZ["P19"]=isinlar([dict(ust="Hava",alt="Cam",aci=0,et="1"),dict(ust="Hava",alt="Cam",aci=30,et="2"),dict(ust="Hava",alt="Cam",aci=60,et="3")],gen=(6,2.15),W=2.3)
q("onculu","görselli","orta",
"Işığın kırılmasını inceleyen bir öğrenci grubu, ışık kutusundan çıkan ışını havadan bir cam bloğa üç farklı gelme açısıyla gönderiyor ve gözlemlerini çiziyor.\n\nI. Yüzeye dik gelen ışık doğrultusunu değiştirmez.\nII. Gelme açısı büyüdükçe kırılma açısı da büyür.\nIII. Gelme açısı büyüdükçe ışın normale daha az yaklaşır.\n\n**Grubun çizimlerine göre yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; çizimlerde gelme açısı büyüdükçe kırılma açısı da büyümüştür.",
 None,
 "I ve III'ü birlikte seçen öğrenci, büyüyen kırılma açısını normale az yaklaşma diye yorumlamıştır.",
 "I de doğrudur; 1. çizimde ışın kırılmadan geçmiştir."],
"1. çizimde ışık yüzeye dik gelmiş ve doğrultusunu değiştirmemiştir (I doğru). 2. ve 3. çizimler karşılaştırılınca gelme açısı 30°'den 60°'ye çıkınca kırılma açısı da yaklaşık 19°'den 35°'e çıkmıştır (II doğru). Gelen ışın ile kırılan ışın arasındaki sapma 2. çizimde yaklaşık 11°, 3. çizimde yaklaşık 25°'dir; ışın normale daha az değil daha çok yaklaşmıştır, III yanlıştır.","P19",sira=True,dogru="I ve II",kurgu="KG3",islev="Öğrenci gelme ve kırılma açıları bilgisini yalnız görselden alır.")
# 25
CIZ["P20"]=tablo(["Ölçüm","Işığın geçişi","Gelme açısı","Kırılma açısı"],[["1","Havadan suya","40°","29°"],["2","Havadan cama","40°","25°"],["3","Sudan cama","40°","35°"],["4","Havadan elmasa","40°","15°"]],gen=(5.2,2.0))
q("veri_yorumlama","tablolu","zor",
"Bir üniversitenin bilim şenliğinde gönüllü öğrenciler, ışığı farklı ortam çiftleri arasında 40°'lik gelme açısıyla gönderip kırılma açılarını ölçüyor.\n\n**Tablodaki ölçümlere göre 3. ölçümde ışığın 2. ölçümdekinden daha az kırılmasının nedeni aşağıdakilerden hangisidir?**",
["Su ile cam arasındaki yoğunluk farkının hava ile cam arasındakinden küçük olması",
 "Işığın 3. ölçümde çok yoğun ortamdan az yoğun ortama geçmesi",
 "Gelme açısının 3. ölçümde daha küçük seçilmiş olması",
 "Camın, sudan gelen ışığı havadan gelen ışıktan daha az yoğun hâle getirmesi"],
[None,"Su camdan daha az yoğundur; ışık 3. ölçümde de az yoğundan çok yoğuna geçmiş ve normale yaklaşmıştır (35° < 40°).",
 "Tabloda bütün ölçümlerde gelme açısı 40°'dir; gelme açısı değişmemiştir.",
 "Işığın yoğunluğu diye bir özellik bu olayı açıklamaz; belirleyici olan iki ortamın yoğunlukları arasındaki farktır."],
"2. ve 3. ölçümde ışık aynı açıyla cama girer; farklı olan, ışığın geldiği ortamdır. Havadan cama geçen ışık 40°'den 25°'ye, sudan cama geçen ışık ise yalnız 40°'den 35°'ye kırılmıştır. Su, havadan daha yoğun olduğu için su ile cam arasındaki yoğunluk farkı küçüktür ve ışık daha az doğrultu değiştirir. Elmas satırı da bu ilişkiyi destekler: havayla yoğunluk farkı en büyük olan elmasta ışık en çok kırılmıştır.","P20")
# 26
def _p22(ax):
    W=3.0; ax.add_patch(Rectangle((-W,0),2*W,2.4,fc="#f5e6c8",ec="none")); ax.add_patch(Rectangle((-W,-2.4),2*W,2.4,fc="#a5d6a7",ec="none"))
    for i in range(-14,15): ax.plot([i*.22,i*.22+.08],[-2.3,-2.15],c="#558b2f",lw=.7) if False else None
    ax.plot([-W,W],[0,0],c="#333",lw=1.5); ax.plot([0,0],[-2.2,2.2],c="#666",ls="--",lw=1)
    a=math.radians(50); b=math.radians(28)
    for t in (1.9,1.1):
        cx,cy=-t*math.sin(a),t*math.cos(a); dx,dy=.55*math.cos(a),.55*math.sin(a)
        ax.plot([cx-dx,cx+dx],[cy-dy,cy+dy],c="#333",lw=3); [ax.add_patch(Circle(p,.13,fc="#424242")) for p in ((cx-dx,cy-dy),(cx+dx,cy+dy))]
    for t in (.9,1.7):
        cx,cy=t*math.sin(b),-t*math.cos(b); dx,dy=.55*math.cos(b),.55*math.sin(b)
        ax.plot([cx-dx,cx+dx],[cy-dy,cy+dy],c="#333",lw=3); [ax.add_patch(Circle(p,.13,fc="#424242")) for p in ((cx-dx,cy-dy),(cx+dx,cy+dy))]
    ax.plot([-2.3*math.sin(a),0],[2.3*math.cos(a),0],c=KIR,lw=1.6,ls=":"); ax.plot([0,2.3*math.sin(b)],[0,-2.3*math.cos(b)],c=KIR,lw=1.6,ls=":")
    ok(ax,(-2.3*math.sin(a),2.3*math.cos(a)),(-1.5*math.sin(a),1.5*math.cos(a)),KIR); ok(ax,(0,0),(2.2*math.sin(b),-2.2*math.cos(b)),KIR)
    ax.text(W-.1,2.0,"Parke zemin (araba hızlı)",ha="right",fontsize=9,weight="bold"); ax.text(-W+.1,-2.1,"Halı (araba yavaş)",ha="left",fontsize=9,weight="bold")
    ax.set_xlim(-W,W); ax.set_ylim(-2.4,2.4); ax.set_aspect("equal"); ax.axis("off")
CIZ["P21"]=(_p22,(4.2,3.4))
q("model_benzetme","görselli","zor",
"Fen öğretmeni, iki tekerleği bir aksla birbirine bağlı oyuncak bir arabayı parke zeminden halıya eğik olarak sürüyor. Halıya önce değen tekerlek yavaşladığı için aracın yönü değişiyor. Öğretmen bu modelle ışığın kırılmasını anlatıyor.\n\n**Öğretmenin modelindeki öğelerin ışığın kırılmasındaki karşılıkları hangi seçenekte doğru eşleştirilmiştir?**",
["Halı: çok yoğun ortam — Aracın yön değiştirmesi: ışığın normale yaklaşması",
 "Halı: az yoğun ortam — Aracın yön değiştirmesi: ışığın normalden uzaklaşması",
 "Parke: çok yoğun ortam — Aracın yön değiştirmesi: ışığın normale yaklaşması",
 "Halı: çok yoğun ortam — Aracın yön değiştirmesi: ışığın yüzeyden yansıması"],
[None,"Modelde araç halıda yavaşlar ve kesikli normale yaklaşır; bu, ışığın çok yoğun ortama girişine karşılık gelir.",
 "Parkede araç hızlıdır; modelde ışığın geldiği az yoğun ortamı temsil eder.",
 "Araç halıya geçmiştir, geri dönmemiştir; model yansımayı değil kırılmayı temsil eder."],
"Modelde araç parkeden halıya geçerken yavaşlar ve yolu kesikli normale yaklaşacak biçimde döner. Işık da az yoğun ortamdan çok yoğun ortama eğik geçtiğinde normale yaklaşarak kırılır. Bu yüzden halı çok yoğun ortama, aracın dönmesi de ışığın normale yaklaşmasına karşılık gelir. D seçeneği ortamı doğru eşleştirir ama aracın halıya geçtiğini, geri dönmediğini gözden kaçırır.","P21")
# 27
def _p23(ax):
    adim=["Işık su yüzeyinde\nnormalden uzaklaşarak\nkırılır.","Kaşığa çarpan ışık\nkaşıktan yansır.","Göz, ışığın düz bir\nçizgide geldiğini\nvarsayar.","Kaşıktan yansıyan ışık\nsudan havaya geçer.","Işık göze ulaşır."]
    xs=[0,2.75,5.5,1.37,4.13]; ys=[1.4,1.4,1.4,0,0]
    for i,(t,x,y) in enumerate(zip(adim,xs,ys)):
        ax.text(x,y,t,ha="center",va="center",fontsize=8.6,bbox=dict(boxstyle="round,pad=.45",fc="#e3f2fd",ec="#1565c0"))
        ax.text(x-1.12,y+.42,["K","L","M","N","P"][i],fontsize=10,weight="bold",ha="center",va="center",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
    ax.set_xlim(-1.4,6.9); ax.set_ylim(-.65,2.05); ax.axis("off")
CIZ["P22"]=(_p23,(6,2.3))
q("surec_siralama","görselli","zor",
"Çay ocağında çalışan Hasan Usta, ince belli çay bardağındaki kaşığın su yüzeyinde kırık göründüğünü fark ediyor. Ustanın kızı, bu durumu açıklayan adımları kartlara yazıp karıştırıyor.\n\n**Kartlardaki adımların oluş sırası aşağıdakilerden hangisidir?**",
["L, N, K, P, M","N, L, K, P, M","L, K, N, P, M","L, N, P, K, M"],
[None,"Işığın kaşıktan çıkabilmesi için önce kaşığa çarpıp yansıması gerekir; ilk adım L'dir.",
 "Kırılma, ışık ayırma yüzeyinden geçerken olur; ışık yüzeye ulaşmadan kırılamaz, K adımı N'den sonra gelir.",
 "Işık göze ulaşmadan önce su yüzeyinde kırılır; K adımı P'den önce gelir."],
"Kaşık kendi ışığını üretmez; önce kaşığa çarpan ışık kaşıktan yansır (L). Bu ışık çayın içinden yukarı doğru ilerleyip su yüzeyinde sudan havaya geçer (N) ve burada normalden uzaklaşarak kırılır (K). Ardından göze ulaşır (P); göz ışığın düz bir çizgide geldiğini varsaydığı için kaşığın sudaki parçasını olduğundan farklı yerde, yani kırık görür (M). C seçeneği kırılmayı yüzeye ulaşmadan önce gerçekleşiyormuş gibi sıralar.","P22")
# 28
CIZ["P23"]=isinlar([dict(ust="Hava",alt="Su",aci=35,yukari=True,kir=None,sec=[("K",20),("L",35),("M",50)])],gen=(3,3))
q("cizim_yorumlama","görselli","kolay",
"Bir akvaryumcu, akvaryumun dibine yerleştirdiği su geçirmez bir lazer ışığını su yüzeyine eğik olarak gönderiyor. Işığın havaya çıktıktan sonra izleyebileceği üç yolu kesikli çizgilerle çiziyor. L yolu, gelen ışının doğrultusunun devamıdır.\n\n**Lazer ışığı havaya çıktıktan sonra hangi yolu izler?**",
["M","K","L","Işık havaya çıkmaz, suyun içinde kalır."],
[None,"K yolu normale yaklaşır; bu, ışığın az yoğundan çok yoğuna geçişinde görülür.",
 "Eğik gelen ışık ortam değiştirirken doğrultusunu korumaz; L yolu kırılma olmadığı anlamına gelir.",
 "Işık sudan havaya geçebilir; havuzun dibindeki fayansları görebilmemiz bunu gösterir."],
"Işık sudan havaya, yani çok yoğun ortamdan az yoğun ortama eğik geçmektedir. Bu durumda ışık normalden uzaklaşarak kırılır; kırılma açısı gelme açısından büyük olur. Çizimde normalle gelen ışından daha büyük açı yapan yol M'dir. K yolu, havadan suya geçişte doğru olan normale yaklaşmayı bu duruma uygulayan öğrencinin seçeneğidir.","P23")
# 29
GEM["P24"]=("""Four panels in a 2x2 grid, each a simple everyday scene, side view, natural proportions. Panel 1 (top left): a thin-waisted Turkish tea glass filled with tea on a saucer with a teaspoon inside; the spoon looks visibly broken and shifted at the tea surface. Panel 2 (top right): a calm mountain lake with pine trees and a mountain on the shore, and their clear upside-down mirror image on the still water surface. Panel 3 (bottom left): a child at the edge of a clear shallow stream looking at smooth pebbles on the bottom; part of the stream bottom is shown in cut-away so the real depth is visible (the stream is deeper than it looks from above). Panel 4 (bottom right): a garden after rain with the Sun low behind a girl and a clear rainbow arc in front of her in the sky. No arrows, no text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Bir fotoğraf yarışmasına katılan Defne, \"Işık ve doğa\" temalı dört fotoğrafını sergiye hazırlıyor. Sergi, ışığın kırılmasının günlük hayattaki örneklerini anlatacak.\n\n**Defne'nin fotoğraflarından hangisi ışığın kırılmasına örnek <u>değildir</u>?**",
["2","1","3","4"],
[None,"Çay bardağındaki kaşık, ondan gelen ışığın çaydan havaya geçerken kırılması nedeniyle kırık görünür.",
 "Derenin sığ görünmesi, dipten gelen ışığın sudan havaya geçerken kırılmasından kaynaklanır.",
 "Gökkuşağı, güneş ışığının yağmur damlalarında kırılıp renklerine ayrılmasıyla oluşur."],
"1. fotoğraftaki kırık görünen kaşık, 3. fotoğraftaki olduğundan sığ görünen dere ve 4. fotoğraftaki gökkuşağı, ışığın bir saydam ortamdan diğerine geçerken kırılmasıyla açıklanır. 2. fotoğraftaki dağların ve ağaçların göl yüzeyindeki ters görüntüsü ise ışığın durgun su yüzeyinden yansımasıyla oluşur; bu ışık başka bir ortama geçmez. Su yüzeyi her iki olayda da rol aldığı için bazı öğrenciler 1 ile 2'yi karıştırabilir.","P24")
# 30

CIZ["P71"]=tablo(["Ölçüm","Gelme açısı","Deftere yazılan açı"],[["1","20°","13°"],["2","40°","25°"],["3","50°","59°"],["4","60°","35°"]],gen=(4.6,2.0))
q(tip="hata_bulma",kalip="tablolu",z="zor",g="P71",kurgu="KG4",islev="Öğrenci dört ölçümde yazılan açı değerlerini yalnız görselden alır.",
k="Defne, ışık kutusuyla havadan cam bloğa ışın gönderip kırılma açılarını ölçüyor. Defterini kontrol eden öğretmeni, bir ölçümde açının normal yerine cam yüzeyinden başlanarak okunduğunu söylüyor.\n\n**Defne'nin hatalı okuduğu ölçüm ve bu ölçümdeki gerçek kırılma açısı hangi seçenekte verilmiştir?**",
s=["3. ölçüm – 31°","3. ölçüm – 40°","4. ölçüm – 55°","2. ölçüm – 65°"],
cel=[None,"Hatalı ölçümü bulur ama 90°'den yazılan açıyı değil gelme açısını çıkarır: 90 − 50 = 40 der.",
"En büyük gelme açılı satırı hatalı sayıp 90 − 35 = 55 bulur; 35° ise gelme açısından küçüktür ve düzene uyar.",
"Düzenin bozulduğu satırı aramadan ikinci ölçümü dönüştürür: 90 − 25 = 65; camda kırılma açısı gelme açısını geçemez."],
coz="Havadan cama eğik geçen ışık normale yaklaşır; kırılma açısı gelme açısından küçük olmalıdır. 3. ölçümde ise 59° > 50° yazılmıştır; hatalı okuma budur. Normal yüzeye dik olduğundan yüzeyle yapılan açı ile normalle yapılan açının toplamı 90°'dir. Gerçek kırılma açısı 90 − 59 = 31°'dir. Bu değer, 25° ile 35° arasında kaldığı için diğer ölçümlerin düzenine de uyar.")

# 31
def _p27(ax):
    for k,(x0,ust,alt,gi,ki) in enumerate(((0,"K","L",(2,-4),(4,-4)),(10,"M","N",(4,-4),(2,-4)))):
        for i in range(9): ax.plot([x0+i,x0+i],[-4.5,4.5],c="#ccc",lw=.6) if False else None
        for i in range(0,9): ax.plot([x0+i,x0+i],[-4,4],c="#ccc",lw=.6)
        for j in range(-4,5): ax.plot([x0,x0+8],[j,j],c="#ccc",lw=.6)
        ax.plot([x0,x0+8],[0,0],c="#333",lw=1.6); ax.plot([x0+4,x0+4],[-4,4],c="#666",ls="--",lw=1)
        sx,sy=x0+4-gi[0],-gi[1]; ax.plot([sx,x0+4],[sy,0],c=KIR,lw=2.2); ok(ax,(sx,sy),(sx+gi[0]*.6,sy+gi[1]*.6),KIR)
        ex,ey=x0+4+ki[0],ki[1]; ax.plot([x0+4,ex],[0,ey],c=KIR,lw=2.2); ok(ax,(x0+4,0),(x0+4+ki[0]*.6,ki[1]*.6),KIR)
        ax.text(x0+7.8,3.5,ust,ha="right",fontsize=12,weight="bold",bbox=dict(fc="white",ec="none",pad=1)); ax.text(x0+7.8,-3.5,alt,ha="right",fontsize=12,weight="bold",bbox=dict(fc="white",ec="none",pad=1))
        ax.text(x0+4,-4.8,f"{k+1}. çizim",ha="center",va="top",fontsize=11,weight="bold")
    ax.set_xlim(-.3,18.3); ax.set_ylim(-5.8,4.3); ax.set_aspect("equal"); ax.axis("off")
CIZ["P26"]=(_p27,(5.6,3.2))
q("karsilastirma","görselli","orta",
"Kareli kâğıt kullanan Tarık, K-L ve M-N ortam çiftleri arasında geçen iki ışığın yolunu karelerin köşelerinden geçecek biçimde dikkatle çiziyor.\n\n**Tarık'ın kareli çizimlerine göre ortamların yoğunlukları için hangisi doğrudur?**",
["K, L'den; N, M'den daha yoğundur.","L, K'den; M, N'den daha yoğundur.","K, L'den; M, N'den daha yoğundur.","L, K'den; N, M'den daha yoğundur."],
[None,"İki çizimde de yoğunluk ilişkisi ters kurulmuştur; kırılan ışın normalden uzaklaşıyorsa ışık az yoğun ortama geçmiştir.",
 "2. çizimde ışın N'de normale yaklaşmıştır (4 kareden 2 kareye); N daha yoğundur.",
 "1. çizimde ışın L'de normalden uzaklaşmıştır (2 kareden 4 kareye); L daha az yoğundur."],
"Işının normalden ne kadar uzaklaştığı, aynı dikey mesafede kaç kare yana kaydığına bakılarak karşılaştırılabilir. 1. çizimde ışın K'de 4 karelik inişte 2 kare, L'de ise 4 kare yana gitmektedir; ışın normalden uzaklaşmış, yani K'den daha az yoğun olan L'ye geçmiştir. 2. çizimde ışın M'de 4 kare, N'de 2 kare yana gitmektedir; normale yaklaştığı için N daha yoğundur. Çizimlerden yalnız birini doğru yorumlayan öğrenci, ortam çiftlerinden birinin sırasını ters yazar.","P26",kurgu="KG7",islev="Öğrenci ışınların karelere göre kayma miktarı bilgisini yalnız görselden alır.")
# 32
def _p28(ax):
    ad=["Buz\n(katı)","Su\n(sıvı)","Gliserin\n(sıvı)","Cam\n(katı)","Elmas\n(katı)"]; v=[33,32,29,28,17]
    ax.bar(ad,v,color=["#b3e5fc","#81d4fa","#ffe082","#cfd8dc","#e1bee7"],ec="#333",width=.6)
    for i,x in enumerate(v): ax.text(i,x+.6,f"{x}°",ha="center",fontsize=9)
    ax.set_ylim(0,38); ax.set_ylabel("Kırılma açısı (°)"); ax.spines[["top","right"]].set_visible(False); ax.tick_params(axis="x",labelsize=9)
CIZ["P27"]=(_p28,(4.8,3.0))
q("hipotez_sinama","grafikli","zor",
"Mert, \"Katı maddeler ışığı sıvılardan her zaman daha çok kırar.\" hipotezini kuruyor. Hipotezini sınamak için ışığı havadan beş farklı saydam maddeye 45°'lik gelme açısıyla gönderip kırılma açılarını ölçüyor.\n\n**Mert'in grafiğindeki hangi veri onun hipotezini çürütür?**",
["Katı buzdaki kırılma açısının, sıvı sudakinden büyük olması",
 "Katı elmastaki kırılma açısının, sıvı gliserindekinden küçük olması",
 "Katı camdaki kırılma açısının, sıvı gliserindekinden küçük olması",
 "Sıvı sudaki kırılma açısının, sıvı gliserindekinden büyük olması"],
[None,"Elmas katıdır ve ışığı gliserinden daha çok kırmıştır; bu veri hipotezle uyumludur.",
 "Cam katıdır ve ışığı sıvı gliserinden biraz daha çok kırmıştır; bu veri hipotezi destekler, çürütmez.",
 "İki sıvının karşılaştırılması katı-sıvı ilişkisini sınamaz."],
"Kırılma açısı küçük olan madde ışığı daha çok kırar. Hipotez doğru olsaydı her katının kırılma açısı her sıvınınkinden küçük olmalıydı. Oysa katı buzdaki kırılma açısı (33°), sıvı sudakinden (32°) ve sıvı gliserindekinden (29°) büyüktür; yani buz ışığı bu sıvılardan daha az kırmıştır. B ve C seçeneklerindeki veriler hipotezle uyumlu olduğu için onu çürütemez.","P27")
# 33
def _p29(ax):
    W=2.7; ax.add_patch(Rectangle((-W,0),2*W,2.6,fc="white",ec="none")); ax.add_patch(Rectangle((-W,-2.6),2*W,2.6,fc=RR["Su"],ec="none"))
    ax.plot([-W,W],[0,0],c="#333",lw=1.5); ax.plot([0,0],[-2.4,2.4],c="#666",ls="--",lw=1)
    for lab,a in (("1",20),("2",45),("3",70)):
        t=math.radians(a); sx,sy=-2.3*math.sin(t),2.3*math.cos(t); ax.plot([sx,0],[sy,0],c=KIR,lw=1.8); ok(ax,(sx,sy),(sx*.5,sy*.5),KIR)
        ax.text(-2.55*math.sin(t),2.55*math.cos(t),lab,fontsize=11,weight="bold",ha="center",va="center",color="#b71c1c")
    for lab,a in (("K",45),("L",70),("M",20)):
        b=math.radians(_kir(1,1.333,a)); ex,ey=2.3*math.sin(b),-2.3*math.cos(b); ax.plot([0,ex],[0,ey],c="#1e63b5",lw=1.8); ok(ax,(0,0),(ex*.6,ey*.6),"#1e63b5")
        ax.text(2.55*math.sin(b),-2.55*math.cos(b),lab,fontsize=11,weight="bold",ha="center",va="center",color="#0d47a1")
    ax.text(W-.1,2.2,"Hava",ha="right",fontsize=10,weight="bold"); ax.text(-W+.1,-2.2,"Su",fontsize=10,weight="bold")
    ax.set_xlim(-W,W); ax.set_ylim(-2.9,2.9); ax.set_aspect("equal"); ax.axis("off")
CIZ["P28"]=(_p29,(3.5,3.6))
q("esleştirme","görselli","orta",
"Bir dalgıç eğitmeni, havadan su yüzeyinde aynı noktaya gelen 1, 2 ve 3 numaralı ışınları ve bunların sudaki kırılan ışınlarını çiziyor. Kırılan ışınları ise karışık sırayla K, L ve M harfleriyle adlandırıyor.\n\n**Eğitmenin çiziminde gelen ışınlar ile kırılan ışınlar hangi seçenekte doğru eşleştirilmiştir?**",
["1-M, 2-K, 3-L","1-K, 2-L, 3-M","1-L, 2-K, 3-M","1-M, 2-L, 3-K"],
[None,"Harf sırası ışın sırasıyla aynı sanılmıştır; kırılan ışınların normalle yaptığı açılara bakılmalıdır.",
 "En büyük gelme açısı en küçük kırılma açısıyla eşleştirilmiştir; iki açı birlikte artar.",
 "2 ve 3 karıştırılmıştır; normale en uzak gelen 3 numaralı ışın, sudaki en eğik ışın olan L'ye karşılık gelir."],
"Havadan suya geçen ışıkta gelme açısı büyüdükçe kırılma açısı da büyür, ama her zaman gelme açısından küçük kalır. Normale en yakın gelen 1 numaralı ışın sudaki normale en yakın ışın olan M'ye, ortadaki 2 numaralı ışın K'ye, normalle en büyük açıyı yapan 3 numaralı ışın da sudaki en eğik ışın olan L'ye karşılık gelir. Yanlış eşleştirmeler ya harf sırasını ışın sırası sanır ya da açıların birlikte arttığını gözden kaçırır.","P28",kurgu="KG7",islev="Öğrenci ışınların normale göre konumu bilgisini yalnız görselden alır.")
# 34
q("onculu","öncüllü","kolay",
"Fen ders kitabındaki \"Kırılma kanunları\" kutusunu özetleyen Eylül, defterine aşağıdaki maddeleri yazıyor.\n\nI. Gelen ışın, kırılan ışın ve normal aynı düzlemdedir.\nII. Az yoğun ortamdan çok yoğun ortama eğik geçen ışık normale yaklaşarak kırılır.\nIII. Ayırma yüzeyine dik gelen ışık en büyük kırılma açısıyla kırılır.\n\n**Eylül'ün yazdığı maddelerden hangileri kırılma kanunlarına uygundur?**",
ONC,["II de kanunlara uygundur; az yoğun ortamdan çok yoğun ortama eğik geçen ışık normale yaklaşır.",
 None,
 "III kanunlara uymaz; dik gelen ışık kırılmadan geçer.",
 "I de doğrudur; gelen ışın, normal ve kırılan ışın aynı düzlemde bulunur."],
"Kırılma kanunlarına göre gelen ışın, normal ve kırılan ışın aynı düzlemdedir (I). Işık az yoğundan çok yoğuna eğik geçerken normale yaklaşır, çok yoğundan az yoğuna geçerken normalden uzaklaşır (II). Ayırma yüzeyine dik gelen ışık ise kırılmadan, doğrultusunu koruyarak geçer; III bu kanunla çelişir. III'ü doğru sanan öğrenci \"dik\" geliş ile \"en çok kırılma\"yı karıştırmıştır.",sira=True,dogru="I ve II")
# 35
q(tip="olumsuz_kok",kalip="bağlam",z="orta",kurgu="KG9",
k="Bilgisayar oyunu tasarlayan Zeynep, \"Işık Labirenti\" oyununda bir ışının iki saydam ortamın sınırında nasıl davranacağını programa öğretiyor. Program her sınırda \"normale yaklaş\", \"normalden uzaklaş\" ya da \"düz devam et\" kararlarından birini verecek.\n\n**Programın doğru karar vermesi için aşağıdaki bilgilerden hangisine gereksinimi <u>yoktur</u>?**",
s=["Işık kaynağının sınıra ne kadar uzak olduğuna","Işının yüzeye eğik mi, dik mi geldiğine","Ortamlardan hangisinin daha yoğun olduğuna","Işığın hangi ortamdan geldiğine"],
cel=[None,"Dik gelen ışığın kırılmadığını hesaba katmaz; program bu bilgi olmadan \"düz devam et\" kararını veremez.",
"Yoğunluğun kırılmanın yönünü belirlediğini atlar; yaklaşma mı uzaklaşma mı olacağı bu bilgiyle bulunur.",
"Yolculuğun yönünü önemsiz sayar; aynı sınırda karşı taraftan gelen ışık ters yönde kırılır."],
coz="Program önce ışının yüzeye dik gelip gelmediğine bakmalıdır; dik gelen ışık doğrultusunu korur. Eğik gelişte ise ışığın hangi ortamdan geldiği ve hangi ortamın daha yoğun olduğu bilinmelidir. Az yoğundan çok yoğuna geçen ışık normale yaklaşır, tersinde uzaklaşır. Kaynağın sınıra uzaklığı bu kararların hiçbirini değiştirmez.")

# 36
q("varsayim","bağlam","zor",
"Bir bilim kurgu öyküsünde, ışığı kırma bakımından suyla tamamen aynı özellikte olan saydam bir cam türü icat ediliyor. Öykünün kahramanı bu camdan yapılmış bir bardağı suyla dolduruyor.\n\n**Bardağın içindeki suyun içinden geçip bardağın cam duvarına eğik ulaşan ışık nasıl ilerlerdi?**",
["Cama geçerken doğrultusunu değiştirmeden ilerlerdi.","Cama geçerken normale yaklaşarak kırılırdı.","Cama geçerken normalden uzaklaşarak kırılırdı.","Camdan geçemeyip tamamen geri yansırdı."],
[None,"Normale yaklaşma, ışığın daha yoğun bir ortama geçtiğinde görülür; burada iki ortam ışığı aynı biçimde etkilemektedir.",
 "Normalden uzaklaşma, daha az yoğun bir ortama geçişte görülür; iki ortam arasında böyle bir fark yoktur.",
 "Cam saydamdır ve ışığı sudan farklı etkilemediği için ışık geçişini engellemez."],
"Kırılma, ışık yoğunlukları farklı iki saydam ortam arasında geçerken gerçekleşir. Öyküdeki cam ışığı kırma bakımından suyla aynıdır; ışık için ortam değişmemiş gibidir. Bu yüzden ışık cama eğik ulaşsa bile doğrultusunu değiştirmeden ilerler; böyle bir bardak suyun içinde neredeyse görünmez olurdu. B seçeneği camın her durumda sudan yoğun olduğunu ezberlemiş öğrencinin seçeneğidir.")
# 37
q("gorus_degerlendirme","bağlam","zor",
"Işık kutusuyla deney yapan üç öğrenci, ışığı havadan cama ve camdan havaya gönderdikten sonra şunları söylüyor.\nDuru: \"Işık havadan cama geçerken de camdan havaya geçerken de kırılıyor; ama birinde normale yaklaşırken ötekinde normalden uzaklaşıyor.\"\nKaan: \"Işık camdan havaya geçerken kırılmaz, çünkü hava ışığı kıracak kadar yoğun değildir.\"\nLina: \"Işığı camdan havaya dik gönderirsek hiç kırılmadan geçer.\"\n\n**Hangi öğrencilerin görüşü bilimsel olarak doğrudur?**",
["Duru ve Lina","Yalnız Duru","Duru ve Kaan","Kaan ve Lina"],
[None,"Lina'nın görüşü de doğrudur; dik gelen ışık hangi yönde olursa olsun kırılmaz.",
 "Kaan'ın görüşü yanlıştır; kırılma tek bir ortamın yoğunluğuna değil iki ortamın yoğunluk farkına bağlıdır.",
 "Kaan'ın görüşü yanlıştır; Duru ve Lina'nın görüşleri doğrudur."],
"Kırılma, yoğunlukları farklı iki saydam ortam arasında eğik geçişte olur; ışığın hangi ortamdan hangisine geçtiği yalnız kırılmanın yönünü belirler. Duru bunu doğru söylemiştir: havadan cama geçen ışık normale yaklaşır, camdan havaya geçen ışık normalden uzaklaşır. Lina da dik gelen ışığın kırılmadığını doğru belirtmiştir. Kaan'ın görüşü yaygın bir yanılgıdır; hava az yoğundur ama ışık camdan havaya eğik geçerken yine kırılır.")
# 38
q(tip="neden_sonuc",kalip="bağlam",z="orta",kurgu="KG15",
k="Piknikte yanan mangalın üzerinden karşıya bakan Barış, uzaktaki ağaçların dalgalanıyormuş gibi göründüğünü fark ediyor. Mangalın yanından baktığında ise ağaçlar kıpırtısız görünüyor. Babası, ısınan havanın soğuk havadan daha az yoğun olduğunu ve sürekli yer değiştirdiğini söylüyor.\n\n**Barış'ın ağaçları dalgalanıyormuş gibi görmesinin nedeni aşağıdakilerden hangisidir?**",
s=["Yoğunluğu farklı hava bölümleri arasında ışığın kırılması","Ağaçlardan gelen ışığın sıcak havadan geri yansıması","Mangalın yaydığı ışığın ağaçların ışığına karışması","Yükselen sıcak havanın ağaçların dallarını oynatması"],
cel=[None,"Yansıma ile kırılmayı karıştırır; ışık geri dönseydi Barış ağaçları mangalın üzerinden göremezdi.",
"Işık kaynağının parlaklığını nedene çevirir; kor ışığı ağaçların görünen yerini değiştirmez.",
"Görüntüyü gerçek hareket sanır; mangalın yanından bakıldığında ağaçların kıpırtısız olduğu görülmektedir."],
coz="Ağaçlardan gelen ışık, mangalın üzerindeki sıcak ve soğuk hava bölümlerinden geçerek göze ulaşır. Bu bölümlerin yoğunlukları farklı olduğu için ışık birinden ötekine geçerken kırılır. Hava sürekli yer değiştirdiğinden ışığın yolu da durmadan değişir ve ağaçlar dalgalanıyormuş gibi görünür. Yandan bakıldığında ışık bu bölgeden geçmediği için aynı görüntü oluşmaz.")

# 39
q("surec_siralama","öncüllü","orta",
"Fen kulübündeki Batu, ışığın havadan suya geçerken izlediği yolu kaydetmek için aşağıdaki adımları karışık olarak not ediyor.\n\n1. Işık kutusunu açıp ışını su dolu yarım daire kabın düz yüzünün ortasına eğik göndermek\n2. Kabı açıölçerli kâğıdın ortasına, düz yüzü kâğıttaki çizgiyle çakışacak biçimde yerleştirmek\n3. Gelen ve kırılan ışınların izini kâğıda çizip açıları normalden ölçmek\n4. Gelme açısını değiştirip ölçümleri tekrarlamak ve sonuçları tabloya yazmak\n\n**Batu'nun adımları hangi sırayla uygulaması gerekir?**",
["2, 1, 3, 4","1, 2, 3, 4","2, 1, 4, 3","1, 3, 2, 4"],
[None,"Işık gönderilmeden önce kap açıölçere yerleştirilmelidir; aksi hâlde ışın doğru noktaya gönderilemez.",
 "Tekrar ölçüm yapmadan önce ilk ölçümün çizilip açılarının okunması gerekir.",
 "Açıların ölçülebilmesi için kabın önceden açıölçerin ortasına yerleştirilmiş olması gerekir."],
"Önce düzenek kurulmalıdır: kap açıölçerli kâğıdın ortasına yerleştirilir (2). Ardından ışın kabın düz yüzünün ortasına gönderilir (1), gelen ve kırılan ışınların izi çizilip açılar normalden ölçülür (3). Son olarak gelme açısı değiştirilerek ölçümler tekrarlanır ve tabloya yazılır (4). B seçeneğinde ışın, düzenek kurulmadan gönderildiği için ölçüm güvenilir olmaz.")
# 40
q("hata_bulma","bağlam","zor",
"Rüzgar, laboratuvar raporunun sonuç bölümüne şunu yazıyor: \"Işık havadan cama eğik geçerken normalden uzaklaştı. Bunun nedeni, camın havadan daha yoğun olmasıdır. Dik gönderdiğimizde ise ışık kırılmadan geçti.\" Öğretmeni raporda bir hata olduğunu söylüyor.\n\n**Rüzgar'ın raporundaki hata aşağıdakilerden hangisidir?**",
["Havadan cama eğik geçen ışığın normalden uzaklaştığını yazması",
 "Camın havadan daha yoğun olduğunu yazması",
 "Dik gönderilen ışığın kırılmadan geçtiğini yazması",
 "Kırılmayı yoğunluk farkıyla açıklamaya çalışması"],
[None,"Cam havadan daha yoğundur; bu bilgi doğrudur.",
 "Dik gelen ışık kırılmaz; bu gözlem doğrudur.",
 "Kırılma, ortamların yoğunluk farkıyla açıklanır; açıklama biçimi doğrudur."],
"Rüzgar camın havadan yoğun olduğunu doğru bilmektedir, ama bu bilgiden yanlış sonuca varmıştır. Az yoğun ortamdan (hava) çok yoğun ortama (cam) eğik geçen ışık normale yaklaşarak kırılır; normalden uzaklaşma, camdan havaya geçişte görülür. Dik gelişle ilgili gözlem ve kırılmayı yoğunluk farkıyla açıklama yaklaşımı doğrudur.")
# 41
q("karar_tercih","bağlam","kolay",
"Bir bilim merkezi, ziyaretçilere ışığın kırılmasını en belirgin biçimde göstermek için bir düzenek hazırlayacak. Işık havadan aynı açıyla, aşağıdaki saydam maddelerden yapılmış bloklardan birine gönderilecek. Yoğunluk sırası elmas > cam > su > havadır.\n\n**Bilim merkezinin kırılmanın en belirgin görüleceği düzenek için hangi bloğu seçmesi uygundur?**",
["Elmas blok","Cam blok","Su dolu ince duvarlı kap","Hava dolu ince duvarlı kap"],
[None,"Cam havadan yoğundur ama elmastan azdır; ışığı elmas kadar kırmaz.",
 "Su ile hava arasındaki yoğunluk farkı, elmas ile hava arasındakinden küçüktür.",
 "Hava dolu kapta ışık aynı ortamda kalır; kırılma görülmez."],
"Işık havadan geldiğine göre, kırılmanın en belirgin olması için hava ile yoğunluk farkı en büyük olan madde seçilmelidir. Verilen sıraya göre bu madde elmastır; aynı gelme açısında ışık elmasta normale en çok yaklaşır. Hava dolu kap ise ışığın ortam değiştirmediği bir düzenektir.")
# 42
CIZ["P72"]=tablo(["Ölçüm","Gelme açısı","Kırılma açısı"],[["1","15°","11°"],["2","30°","22°"],["3","45°","32°"],["4","60°","41°"]],gen=(4.2,2.0))
q(tip="veri_yorumlama",kalip="tablolu",z="zor",g="P72",kurgu="KG10",islev="Öğrenci gelme ve kırılma açılarının değerlerini yalnız görselden alır.",
k="Sualtı fotoğrafçısı Kaan, havadan suya gönderdiği ışınların açılarını ölçüyor. Yardımcısı ilk ölçümlere bakıp şu kuralı söylüyor: \"Gelme açısı iki katına çıkarsa kırılma açısı da iki katına çıkar.\" Kaan bu kuralın her zaman geçerli olmadığını göstermek istiyor.\n\n**Kaan'ın bunun için karşılaştırması gereken ölçümler hangileridir?**",
s=["2 ve 4","1 ve 2","1 ve 3","3 ve 4"],
cel=[None,"Kurala uyan örneği seçer: 15° → 30° olurken 11° → 22° olmuştur; bu ölçümler kuralı destekler.",
"Gelme açısının iki değil üç katına çıktığı ölçümleri seçer; yardımcının kuralı bu durum için bir şey söylemez.",
"En büyük iki açıyı karşılaştırır; 45°'den 60°'ye çıkış iki kat değildir, kural bu ölçümlerle sınanamaz."],
coz="Kuralı çürütmek için gelme açısı iki katına çıktığı hâlde kırılma açısı iki katına çıkmayan bir çift gerekir. Gelme açısı 1. ölçümden 2. ölçüme (15° → 30°) ve 2. ölçümden 4. ölçüme (30° → 60°) iki katına çıkar. İlkinde kırılma açısı 11° → 22° olur ve kurala uyar. İkincisinde 22°'nin iki katı 44° beklenirken 41° ölçülmüştür. Bu yüzden 2 ve 4 numaralı ölçümler kuralı çürütür.")

# 43
def _p30(ax):
    W=3.2; ax.add_patch(Rectangle((-W,-2.6),2*W,2.6,fc=RR["Su"],ec="none")); ax.plot([-W,W],[0,0],c="#1565c0",lw=1.6)
    lx,ly=2.2,1.5; dx_,dy_=-1.5,-2.0
    a=math.atan2(lx-0,ly); b=math.asin(math.sin(a)/1.333)
    ex,ey=-2.0*math.tan(b),-2.0
    ax.plot([lx,0],[ly,0],c=KIR,lw=2); ok(ax,(lx,ly),(lx*.45,ly*.45),KIR); ax.plot([0,ex],[0,ey],c=KIR,lw=2); ok(ax,(0,0),(ex*.6,ey*.6),KIR)
    ax.plot([0,-ex*1.7],[0,-ey*1.7],c="#777",ls="--",lw=1.2); ax.plot([0,0],[-1.2,1.2],c="#666",ls=":",lw=1)
    # lamba direği
    ax.plot([lx,lx],[0,ly],c="#555",lw=2.5); ax.add_patch(Circle((lx,ly),.16,fc="#ffeb3b",ec="#333",zorder=4))
    # dalgıç gözü
    ax.add_patch(matplotlib.patches.Ellipse((ex-.15,ey-.05),.42,.24,fc="white",ec="#333",zorder=4)); ax.add_patch(Circle((ex-.05,ey-.02),.08,fc="#333",zorder=5))
    kx,ky=-ex*1.7,-ey*1.7
    for lab,(x,y) in {"K":(kx,ky),"L":(lx,ly),"M":(lx+.05,ly-.9)}.items():
        ax.plot(x,y,"o",c="#0d47a1",ms=5,zorder=6); ax.text(x+.32,y,lab,fontsize=11,weight="bold",color="#0d47a1",ha="center",va="center")
    ax.text(-W+.1,.25,"Hava",fontsize=10,weight="bold"); ax.text(-W+.1,-.35,"Su",fontsize=10,weight="bold",va="top")
    ax.set_xlim(-W,W); ax.set_ylim(-2.7,max(ky,ly)+.4); ax.set_aspect("equal"); ax.axis("off")
CIZ["P29"]=(_p30,(4.0,4.0))
q("cizim_yorumlama","görselli","zor",
"Bir gece dalışında dalgıç, su altından iskeledeki lambaya bakıyor. Dalış eğitmeni, lambadan gelen ışığın dalgıcın gözüne ulaşırken izlediği yolu çiziyor ve K, L, M noktalarını işaretliyor. L noktası lambanın gerçek yeridir.\n\n**Eğitmenin çizimine göre dalgıç lambayı hangi noktada görür?**",
["K","L","M","Lamba su altından görülemez."],
[None,"Işık havadan suya geçerken kırılır; göz kırılmayı algılamadığı için lamba gerçek yerinde görünmez.",
 "Lambanın aşağıda görüneceği sanılmıştır; sudaki gözlemci için ışığın geldiği doğrultunun uzantısı lambanın üstünden geçer.",
 "Lambadan gelen ışık suya geçerek dalgıcın gözüne ulaşmaktadır; lamba görülebilir."],
"Lambadan gelen ışık havadan suya geçerken normale yaklaşarak kırılır ve dalgıcın gözüne daha dik bir doğrultuda ulaşır. Göz bu son doğrultuyu düz bir çizgi olarak geriye uzattığı için lambayı kesikli çizgi üzerindeki K noktasında, yani gerçek yerinden daha yukarıda görür. M seçeneği, sudaki balığın yakında görünmesini ezberleyip durumu ters uygulayan öğrencinin seçeneğidir.","P29")
# 44
CIZ["P30"]=tablo(["Günlük olay","Işığın geçtiği ortamlar"],[["Çay bardağındaki kaşığın kırık görünmesi","Çaydan havaya"],["Havuzun dibinin sığ görünmesi","Sudan havaya"],["Akvaryumdaki balığın yakın görünmesi","Havadan suya"],["Dalgıcın kıyıdaki ağacı yüksekte görmesi","Havadan suya"]],gen=(6,2.4))
q("hata_bulma","tablolu","orta",
"Işığın kırılmasıyla ilgili bir ödev hazırlayan Selim, günlük hayattaki dört olayda ışığın hangi ortamdan hangi ortama geçtiğini bir tabloya yazıyor.\n\n**Selim'in tablosundaki hangi olayın karşısına yazılan bilgi yanlıştır?**",
["Akvaryumdaki balığın yakın görünmesi","Çay bardağındaki kaşığın kırık görünmesi","Havuzun dibinin sığ görünmesi","Dalgıcın kıyıdaki ağacı yüksekte görmesi"],
[None,"Kaşıktan gelen ışık çaydan havaya geçerek göze ulaşır; bilgi doğrudur.",
 "Dipten gelen ışık sudan havaya geçer; bilgi doğrudur.",
 "Ağaçtan gelen ışık havadan suya geçerek dalgıcın gözüne ulaşır; bilgi doğrudur."],
"Bir cismi görmemiz için cisimden gelen ışığın gözümüze ulaşması gerekir; ışığın yönü cisimden göze doğrudur. Akvaryumdaki balıktan gelen ışık sudan havaya geçerek dışarıdaki gözlemciye ulaşır; tabloda ise \"havadan suya\" yazılmıştır. Dalgıç örneğinde göz su içinde olduğu için ışık havadan suya geçer ve bu bilgi doğrudur. Bu iki satırı karıştıran öğrenci, ışığın gözden cisme gittiğini düşünmektedir.","P30")
# 45
def _p32(ax):
    x=[0,20,40,60,80]
    ax.plot(x,[round(_kir(1,1.333,a)) for a in x],"-o",label="Havadan suya"); ax.plot(x,[round(_kir(1,1.5,a)) for a in x],"-s",label="Havadan cama")
    ax.set_xticks(x); ax.set_yticks(range(0,60,5)); ax.set_xlabel("Gelme açısı (°)"); ax.set_ylabel("Kırılma açısı (°)")
    ax.grid(alpha=.35); ax.legend(fontsize=8.5); ax.spines[["top","right"]].set_visible(False); ax.set_ylim(0,52); ax.tick_params(labelsize=8.5)
CIZ["P31"]=(_p32,(5,3.3))
q("grafik_yorumlama","grafikli","zor",
"Bir optik firmasında çalışan Gamze Hanım, ışığı havadan suya ve havadan cama farklı gelme açılarıyla gönderip kırılma açılarını aynı grafikte gösteriyor. Bir deneyde ışığın camın içinde normalle 35°'lik açı yaparak ilerlemesini istiyor.\n\n**Grafiğe göre Gamze Hanım ışığı havadan cama kaç derecelik gelme açısıyla göndermeli; aynı gelme açısıyla suya gönderilen ışığın kırılma açısı yaklaşık kaç derece olur?**",
["60° ve 41°","35° ve 35°","60° ve 35°","41° ve 60°"],
[None,"Gelme açısı ile kırılma açısı eğik gelişte eşit olmaz; ışık havadan cama geçerken normale yaklaşır.",
 "Su camdan az yoğun olduğu için aynı gelme açısında sudaki kırılma açısı camdakinden büyük olur.",
 "Grafikteki eksenler karıştırılmıştır; 41° bir gelme açısı değil, 60°'lik gelişte sudaki kırılma açısıdır."],
"Grafikte havadan cama çizgisinde 35°'lik kırılma açısı 60°'lik gelme açısına karşılık gelir. Aynı 60°'lik gelme açısında havadan suya çizgisi yaklaşık 41°'yi gösterir. Sudaki kırılma açısının camdakinden büyük olması, suyun ışığı camdan daha az kırdığını gösterir. C seçeneği iki ortamda kırılma açısının aynı kalacağını sanan öğrencinin seçeneğidir.","P31")
# 46
q("neden_sonuc","bağlam","kolay",
"Bir müzenin camlı vitrininde duran cam prizmaya pencereden güneş ışığı düşüyor. Ziyaretçiler, prizmanın arkasındaki beyaz duvarda kırmızıdan mora uzanan renkli bir şerit görüyor.\n\n**Duvarda renklerin farklı yerlere düşmesinin nedeni aşağıdakilerden hangisidir?**",
["Beyaz ışığı oluşturan renklerin prizmada farklı miktarlarda kırılması",
 "Prizmanın camının beyaz ışığı renkli ışığa boyaması",
 "Işığın prizmanın yüzeyinden yansıyarak duvara ulaşması",
 "Duvarın beyaz ışığın bir kısmını soğurup geri kalanını renklendirmesi"],
[None,"Prizma renk üretmez; tek renkli ışık prizmadan geçince yeni renkler oluşmaz.",
 "Yansıma ışığı renklerine ayırmaz; renkler ışık prizmanın içinden geçerken ayrılır.",
 "Beyaz duvar bütün renkleri yansıtır; renkli şeridi oluşturan duvar değil prizmadır."],
"Güneşten gelen beyaz ışık, farklı renklerdeki ışıkların karışımıdır. Bu ışık prizmaya girip çıkarken kırılır; her renk farklı miktarda kırıldığı için renkler birbirinden ayrılır ve duvarda farklı yerlere düşer. Prizmanın ışığı boyadığını düşünmek yaygın bir yanılgıdır; prizma yalnız ışığın içinde zaten bulunan renkleri ayırır.")
# 47
q("karsilastirma","uzun şıklı","kolay",
"Işığın yansıması ile kırılmasını karşılaştıran bir kavram haritası hazırlayan Elçin, iki olayın farkını tek bir cümleyle özetlemek istiyor.\n\n**Elçin'in iki olayı karşılaştırmak için yazabileceği en doğru cümle aşağıdakilerden hangisidir?**",
["Yansımada ışık çarptığı yüzeyden geldiği ortama geri döner; kırılmada ise başka bir saydam ortama geçerken doğrultu değiştirir.",
 "Yansımada ışık başka bir saydam ortama geçer; kırılmada ise çarptığı yüzeyden geldiği ortama geri döner.",
 "Yansıma yalnız aynalarda, kırılma ise yalnız suda görülen bir olaydır.",
 "Yansımada ışığın doğrultusu değişmez; kırılmada ise ışık her zaman doğrultu değiştirir."],
[None,"İki olayın tanımları yer değiştirmiştir.",
 "Yansıma her yüzeyde, kırılma ise farklı yoğunluktaki bütün saydam ortamlar arasında görülür; yalnız ayna ve su ile sınırlı değildir.",
 "Yansımada da ışığın doğrultusu değişir; ayrıca dik gelen ışık kırılmaz, yani kırılmada her zaman doğrultu değişmez."],
"Yansımada ışık bir yüzeye çarpıp geldiği ortama geri döner; kırılmada ise yoğunluğu farklı başka bir saydam ortama geçer ve eğik gelişte doğrultusunu değiştirir. D seçeneği çekicidir, ancak yansımada da ışık doğrultu değiştirir; üstelik dik gelen ışık ortam değiştirse de kırılmaz. C seçeneği ise iki olayı örneklerle sınırlayan bir aşırı genellemedir.")
# 48
q("onculu","öncüllü","zor",
"Bir araştırma ekibi, K ortamından L ortamına gönderilen bir ışığın ayırma yüzeyinde hiç kırılmadan geçtiğini gözlemliyor.\n\nI. K ve L'nin yoğunlukları farklı olabilir.\nII. Işık ayırma yüzeyine dik gelmiş olabilir.\nIII. K ve L ışığı kırma bakımından aynı özellikte olabilir.\n\n**Ekibin gözlemine göre yukarıdakilerden hangileri doğru olabilir?**",
ONC2,["Yalnız dik gelişi düşünen öğrenci, ortamların aynı olması ihtimalini (III) ve dik gelişte ortamların farklı olabileceğini (I) gözden kaçırır.",
 "II de olabilir; yüzeye dik gelen ışık farklı ortamlar arasında da kırılmaz.","I de olabilir; ışık dik geldiyse ortamların yoğunlukları farklı olsa da kırılma görülmez.",None],
"Işığın kırılmadan geçmesi için iki olasılık vardır: ışık yüzeye dik gelmiştir (II) ya da iki ortam ışığı kırma bakımından aynıdır (III). Işık dik geldiyse K ile L'nin yoğunlukları farklı olsa bile kırılma gözlenmez; bu yüzden I de olabilir. Gözlem bu olasılıklardan hangisinin gerçekleştiğini ayırt etmeye yetmediği için üç yargı da doğru olabilir.",sira=True,dogru="I, II ve III")
# 49
q("deney_tasarimi","uzun şıklı","zor",
"Elif, ışığın sudan cama geçerken nasıl kırıldığını gözlemlemek istiyor. Elinde lazer kalemi, su dolu büyük bir cam akvaryum, kalın bir cam levha ve açıölçer var.\n\n**Elif'in amacına uygun düzenek aşağıdakilerden hangisidir?**",
["Cam levhayı akvaryumun içine, suyun altında kalacak biçimde yatay koyup lazeri sudan levhaya eğik göndermek",
 "Cam levhayı akvaryumun üstüne koyup lazeri havadan levhaya eğik göndermek",
 "Cam levhayı akvaryumun içine koyup lazeri levhanın yüzeyine dik göndermek",
 "Cam levhayı masaya koyup lazeri havadan levhaya eğik göndermek"],
[None,"Bu düzenekte ışık önce havadan cama geçer; incelenen sudan cama geçiş değildir.",
 "Dik gelen ışık kırılmaz; kırılmanın yönü bu düzenekte gözlenemez.",
 "Masadaki levhaya gelen ışık havadan cama geçer; düzenekte su yoktur."],
"Sudan cama geçişi incelemek için ışığın cam levhaya suyun içinden ulaşması gerekir; bunun için levha suyun altına yerleştirilmelidir. Işık levhaya eğik gönderilmelidir, çünkü dik gelen ışık kırılmaz. C seçeneği doğru ortamları kullansa da dik geliş nedeniyle kırılma gözlenemez; B ve D seçeneklerinde ise ışık sudan değil havadan gelir.")
# 50
q("varsayim","bağlam","orta",
"Bir fen kitabında şu soru soruluyor: \"Işık bütün saydam ortamlarda tamamen aynı biçimde ilerleseydi, yani hiçbir ortam ışığın yolunu ötekilerden farklı etkilemeseydi, dünyamız nasıl görünürdü?\"\n\n**Böyle bir dünyada aşağıdaki olaylardan hangisi gözlenmeye devam ederdi?**",
["Durgun göl yüzeyinde ağaçların ters görüntüsünün oluşması",
 "Su dolu bardaktaki kalemin kırık görünmesi",
 "Yağmurdan sonra gökkuşağının oluşması",
 "Havuzun olduğundan sığ görünmesi"],
[None,"Kalemin kırık görünmesi kırılmadan kaynaklanır; ışık ortam değiştirirken yolu değişmeseydi kalem düz görünürdü.",
 "Gökkuşağı, güneş ışığının su damlalarında kırılıp renklerine ayrılmasıyla oluşur; kırılma olmasaydı oluşmazdı.",
 "Havuzun sığ görünmesi, dipten gelen ışığın kırılmasından kaynaklanır."],
"Ortamlar ışığın yolunu farklı etkilemeseydi kırılma gerçekleşmezdi; kırılmaya bağlı olaylar da ortadan kalkardı. Kalemin kırık görünmesi, gökkuşağı ve havuzun sığ görünmesi kırılmayla açıklanır. Durgun suda ağaçların ters görüntüsü ise ışığın yüzeyden yansımasıyla oluşur ve kırılmaya bağlı değildir; bu nedenle gözlenmeye devam ederdi.")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None,**e):
    d=dict(tip=tip,z=z,k=k,p=p); d.update(e)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P32"]=("""One panel: laboratory materials laid out neatly on a white table, seen from slightly above. From left to right: a small black rectangular ray box (light box) with a narrow slit on its front side and a power cable; a solid transparent glass block in the shape of a half disc (semicircular, flat side facing the viewer); an identical-size EMPTY transparent plastic half-disc container with thin walls; a clear glass bottle full of water; a large sheet of white paper printed with a full circular protractor (only tick marks, no readable numbers); a pencil. All objects clearly separated. No people, no text, no numbers.""",[])
o("deney_tasarimi","orta",
"Bir fen kulübünün malzeme dolabında ışık kutusu, yarım daire biçimli cam blok, aynı biçimde boş plastik kap, bir şişe su, dairesel açıölçerli kâğıt ve kurşun kalem bulunuyor. Kulüp üyeleri bu malzemelerle \"Işığın kırılma miktarı, ışığın girdiği maddenin cinsine bağlı mıdır?\" sorusunu araştıracak.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Havadan aynı gelme açısıyla gönderilen ışık, cama girdiğinde suya girdiğinden daha çok kırılır (camdaki kırılma açısı sudakinden küçük olur).",2,
  "Maddenin cinsinin kırılmayı etkilediğini söyleyip gelme açısının aynı olması gerektiğini belirtmeyen ya da hangi maddede daha çok kırılacağını yazmayan cevap 1 puan; \"ışık kırılır\" gibi karşılaştırma içermeyen ifade 0 puan."),
 ("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: ışığın girdiği madde (cam ya da plastik kaptaki su). Bağımlı: açıölçerden okunan kırılma açısı. Kontrol: gelme açısı, ışığın bloğun düz yüzünün ortasına gönderilmesi, blok ile kabın biçimi ve büyüklüğü.",3,
  "Bağımsız değişkeni madde cinsi olarak veren 1 puan, bağımlı değişkeni kırılma açısı olarak veren 1 puan, kontrol değişkenleri arasında gelme açısını yazan 1 puan alır; kontrol olarak yalnız \"ışık kutusu\" yazana bu puan verilmez."),
 ("Malzemeleri kullanarak deneyin adımlarını sırasıyla yazınız.","1) Cam bloğu açıölçerin ortasına, düz yüzü çaplı çizgiyle çakışacak biçimde koymak. 2) Işığı düz yüzün ortasına belirli bir gelme açısıyla (örneğin 40°) göndermek ve kırılma açısını okuyup kaydetmek. 3) Cam bloğun yerine su doldurulmuş plastik kabı aynı yere koyup aynı gelme açısıyla ölçümü tekrarlamak. 4) Farklı gelme açılarında ölçümleri yineleyip sonuçları tabloda karşılaştırmak.",3,
  "Cam ve su için ölçüm yapıldığını doğru sıralayıp gelme açısının aynı tutulduğunu belirtmeyen cevap 2 puan; yalnız \"ışığı gönderir, açıyı ölçerim\" düzeyinde kalan cevap 1 puan.")],"P32")
# O2
CIZ["P33"]=tablo(["Gelme açısı","Havadan K'ye kırılma açısı","Havadan L'ye kırılma açısı"],[["20°","15°","8°"],["40°","29°","15°"],["60°","41°","21°"],["80°","48°","24°"]],gen=(6.2,2.0))
o("veri_yorumlama","orta",
"Bir araştırma görevlisi, ışığı havadan K ve L adlı iki saydam maddeye aynı gelme açılarıyla gönderiyor ve ölçtüğü kırılma açılarını tabloya yazıyor.",
[("K ve L maddelerinden hangisi daha yoğundur? Tablodan bir veriyle gerekçelendiriniz.","L daha yoğundur; örneğin 40°'lik gelişte kırılma açısı L'de 15°, K'de 29°'dir. Aynı gelme açısında ışık L'de normale daha çok yaklaşmıştır.",2,
  "\"L\" cevabını verip tablodan değer kullanmadan yalnız \"L'de açılar küçük\" diyen cevap 1 puan."),
 ("Işık K maddesinden L maddesine eğik geçseydi normale göre nasıl kırılırdı? Açıklayınız.","Normale yaklaşarak kırılırdı; çünkü ışık az yoğun K'den çok yoğun L'ye geçmiş olur.",2,
  "\"Normale yaklaşır\" deyip gerekçe olarak yoğunluk ilişkisini yazmayan cevap 1 puan."),
 ("Işık havadan K'ye 0°'lik gelme açısıyla gönderilseydi kırılma açısı kaç derece olurdu? Nedenini yazınız.","0° olurdu; yüzeye dik gelen ışık doğrultusunu değiştirmeden geçer.",2,
  "0° cevabını gerekçesiz veren cevap 1 puan; tablodaki değerlerden tahmin yürütüp sıfırdan farklı değer yazan cevap 0 puan.")],"P33",kurgu="KG3",islev="Öğrenci K ve L için ölçülen kırılma açıları bilgisini yalnız görselden alır.")
# O3
GEM["P34"]=("""One panel, side view with a cut-away cross-section of a clear, shallow, calm river. On the left, a barefoot adult fisherman in rolled-up trousers stands on a flat rock at the river bank, holding a long wooden spear raised in both hands, looking down diagonally at a fish in the water in front of him. The water surface is a straight horizontal line; under the water, drawn in cross-section, a single fish swims near the sandy bottom about two metres in front of him. Draw a second, faint, semi-transparent ghost image of the same fish slightly HIGHER and slightly closer to the fisherman than the real fish, to show where the fish appears to him; the real fish is solid and clearly coloured. No rays, no arrows, no text, no numbers.""",["Balıkçı","Görünen balık","Gerçek balık"])
o("neden_sonuc","orta",
"Bir köyde mızrakla balık tutan balıkçı, berrak derede yüzen bir balığa yukarıdan eğik bakıyor. Çizimde balığın gerçek yeri ile balıkçıya göründüğü yer birlikte gösterilmiştir.",
[("Balık, balıkçıya neden gerçek yerinden daha yukarıda görünür? Açıklayınız.","Balıktan gelen ışık sudan havaya eğik geçerken normalden uzaklaşarak kırılır. Göz ışığın düz bir çizgi boyunca geldiğini varsaydığı için balığı, gözüne gelen ışının uzantısında, yani daha yukarıda görür.",3,
  "Kırılmayı ve ışığın sudan havaya geçtiğini belirtip gözün ışığı düz çizgide geriye uzattığını açıklamayan cevap 2 puan; yalnız \"ışık kırılır\" diyen cevap 1 puan."),
 ("Balıkçı mızrağı nereye nişan alarak atmalıdır? Gerekçesiyle yazınız.","Gördüğü balığın biraz altına (daha derine) nişan almalıdır; çünkü gerçek balık, görünen balıktan daha aşağıdadır.",2,
  "\"Altına\" cevabını gerekçesiz veren cevap 1 puan; \"üstüne\" ya da \"tam gördüğü yere\" diyen cevap 0 puan."),
 ("Balıkçı balığın tam üstüne gelip suya dik olarak baksaydı ve mızrağı dik saplasaydı ıskalama olasılığı nasıl değişirdi? Açıklayınız.","Azalırdı; balıktan dik olarak gelen ışık kırılmadan geçtiği için balık yana kaymış görünmez. Balık yine biraz yakın görünse de mızrak aynı doğrultuda saplandığı için balığa ulaşır.",2,
  "Olasılığın azalacağını söyleyip dik gelen ışığın kırılmadığını gerekçe olarak yazmayan cevap 1 puan.")],"P34")
# O4
def _p36(ax):
    x=[0,10,20,30]; y=[round(_kir(1.5,1,a)) for a in x]
    ax.plot(x,y,"-o",c="#6a1b9a",label="Camdan havaya"); ax.plot([0,32],[0,32],":",c="#777",label="Kırılma açısı = gelme açısı")
    ax.set_xticks([0,5,10,15,20,25,30]); ax.set_yticks(range(0,60,5)); ax.set_xlabel("Gelme açısı (°)"); ax.set_ylabel("Kırılma açısı (°)")
    ax.grid(alpha=.35); ax.legend(fontsize=8.5); ax.spines[["top","right"]].set_visible(False); ax.set_ylim(0,55); ax.set_xlim(0,32); ax.tick_params(labelsize=8.5)
CIZ["P35"]=(_p36,(5,3.3))
o("grafik_yorumlama","zor",
"Bir öğrenci, yarım daire cam bloğun eğri yüzünden gönderdiği ışığın düz yüzden havaya çıkarken yaptığı kırılma açılarını ölçüp grafiğe işliyor.",
[("Camdan havaya geçen ışık normale göre nasıl kırılır? Grafikten bir veriyle gösteriniz.","Normalden uzaklaşarak kırılır; örneğin 20°'lik gelişte kırılma açısı yaklaşık 31°'dir, kırılma açısı gelme açısından büyüktür.",2,
  "\"Normalden uzaklaşır\" deyip grafikten değer kullanmayan cevap 1 puan."),
 ("Işık 25°'lik gelme açısıyla gönderilseydi kırılma açısı yaklaşık kaç derece olurdu? Nasıl bulduğunuzu yazınız.","Yaklaşık 39-40°; grafikte 20° (31°) ile 30° (49°) arasındaki değerin ortası alınır.",2,
  "31° ile 49° arasında bir değer verip yöntemini açıklamayan cevap 1 puan; 25° ya da 25°'ten küçük bir değer yazan cevap 0 puan."),
 ("Öğrenci ışığı havadan cama 31°'lik gelme açısıyla, aynı yoldan ters yönde gönderseydi kırılma açısı ne olurdu? Gerekçesiyle yazınız.","Yaklaşık 20° olurdu; ışık aynı yolu ters yönde izler. Havadan cama geçerken normale yaklaşır, bu yüzden kırılma açısı gelme açısından küçük olur.",3,
  "20° cevabını verip ışığın aynı yolu ters yönde izlediğini ya da normale yaklaştığını belirtmeyen cevap 2 puan; yalnız \"31°'den küçük olur\" diyen cevap 1 puan.")],"P35")
# O5
CIZ["P36"]=isinlar([dict(ust="Hava",alt="Su",aci=40,kir=55,et="A"),dict(ust="Hava",alt="Su",aci=35,yukari=True,et="B"),dict(ust="Hava",alt="Cam",aci=0,yukari=True,kir=22,et="C")],gen=(6,2.15),W=2.3)
o("hata_bulma","orta",
"Fen öğretmeni, bir öğrencinin ışığın ortam değiştirmesiyle ilgili ödevinden üç çizimi tahtaya asıyor. A'da ışık havadan suya, B'de sudan havaya, C'de camdan havaya geçmektedir.",
[("Çizimlerden hangileri hatalıdır? Her birinin hatasını yazınız.","A hatalıdır: havadan suya eğik geçen ışık normale yaklaşmalıyken normalden uzaklaşmış çizilmiştir. C hatalıdır: yüzeye dik gelen ışık kırılmadan geçmeliyken kırılmış çizilmiştir.",4,
  "İki hatalı çizimi de bulup yalnız birinin hatasını doğru açıklayan cevap 3 puan; yalnız bir hatalı çizimi hatasıyla birlikte bulan cevap 2 puan; hatalı çizimleri bulup hiçbirini açıklamayan cevap 1 puan."),
 ("B çizimi neden doğrudur? Açıklayınız.","Işık sudan havaya, yani çok yoğun ortamdan az yoğun ortama eğik geçmektedir; bu durumda normalden uzaklaşarak kırılır ve çizim bunu göstermektedir.",2,
  "\"Normalden uzaklaşır\" deyip ışığın çok yoğundan az yoğuna geçtiğini belirtmeyen cevap 1 puan.")],"P36")
# O6
GEM["P37"]=("""One panel, close-up side view at eye level of a traditional thin-waisted Turkish tea glass (ince belli çay bardağı) on a small saucer on a wooden table. The glass is filled two thirds with clear amber tea; the tea surface is a clear horizontal line. A thin metal teaspoon leans diagonally inside the glass: the part above the tea is straight; the part inside the tea appears visibly shifted sideways and bent at the tea surface, so the spoon looks broken exactly at the liquid surface. Next to it, a second identical tea glass, EMPTY, with an identical teaspoon leaning at the same angle that looks perfectly straight. No people, no text, no numbers, no arrows.""",["Çaylı bardak","Boş bardak"])
o("surec_siralama","kolay",
"Bir çay bahçesinde garsonluk yapan Yusuf, çaylı bardaktaki kaşığın kırık göründüğünü, boş bardaktaki kaşığın ise düz göründüğünü fark ediyor.",
[("Çaylı bardaktaki kaşığın kırık görünmesinin nedenini ışığın izlediği yolu adım adım anlatarak açıklayınız.","Kaşığa çarpan ışık kaşıktan yansır, çayın içinden geçerek yüzeye ulaşır, çaydan havaya geçerken normalden uzaklaşarak kırılır ve göze ulaşır. Göz ışığın düz bir çizgide geldiğini varsaydığı için kaşığın çaydaki parçasını farklı yerde görür.",3,
  "Kırılmanın çay yüzeyinde ve çaydan havaya geçişte olduğunu belirtip ışığın kaşıktan yansıdığını ya da gözün düz çizgi varsaydığını yazmayan cevap 2 puan; yalnız \"ışık kırılır\" diyen cevap 1 puan."),
 ("Boş bardaktaki kaşığın düz görünmesinden yararlanarak kırık görünmenin nedeni hakkında bir çıkarım yazınız.","Kırık görünmenin nedeni bardağın camı değil çaydır (sıvıdır); ışık sıvıdan havaya geçmediğinde kaşık düz görünür.",2,
  "Farkın sıvıdan kaynaklandığını söyleyip camın etkisini dışlamayan ya da karşılaştırmayı açıklamayan cevap 1 puan.")],"P37",kurgu="KG17",islev="Öğrenci kaşığın sıvı içindeki görünümü bilgisini yalnız görselden alır.")
# O7
def _p39(ax):
    W=2.6; H=[1.1,1.2,1.2]; ang=[50,25,38]; ad=["Hava","X","Y"]; rk=["#ffffff","#c5cae9","#e8eaf6"]; top=0
    for i in range(3): ax.add_patch(Rectangle((-W,top-H[i]),2*W,H[i],fc=rk[i],ec="#555",lw=.9)); ax.text(W-.1,top-H[i]/2,ad[i],ha="right",va="center",fontsize=11,weight="bold"); top-=H[i]
    px,py=-1.8,0
    for i in range(3):
        a=math.radians(ang[i]); nx,ny=px+H[i]*math.tan(a),py-H[i]
        ax.plot([px,nx],[py,ny],c=KIR,lw=2.2); ok(ax,(px,py),(px+(nx-px)*.6,py-H[i]*.6),KIR)
        if i>0: ax.plot([px,px],[py+.5,py-.5],c="#666",ls="--",lw=1)
        px,py=nx,ny
    ax.set_xlim(-W,W); ax.set_ylim(-sum(H)-.05,.05); ax.set_aspect("equal"); ax.axis("off")

def _p74(ax):
    xs=[(0,2.6,"#ffffff","Dışarısı\n(hava)"),(2.6,1.1,"#b9cbd3","1. cam"),(3.7,1.9,"#ffffff","Boşluk\n(hava)"),(5.6,1.1,"#b9cbd3","2. cam"),(6.7,2.6,"#ffffff","Oda\n(hava)")]
    for x,w,c,e in xs:
        ax.add_patch(Rectangle((x,0),w,4,fc=c,ec="#555",lw=1)); ax.text(x+w/2,4.45,e,ha="center",va="center",fontsize=9,weight="bold")
    ax.plot([.5,2.6],[3.6,2.2],c=KIR,lw=2.2); ok(ax,(.5,3.6),(1.7,2.8),KIR)
    ax.plot([1.7,3.6],[2.2,2.2],c="#666",ls="--",lw=1); ax.text(1.15,2.02,"Normal",fontsize=8.5,color="#444",ha="center",va="center")
    ax.set_xlim(-.1,9.4); ax.set_ylim(-.1,4.9); ax.set_aspect("equal"); ax.axis("off")
CIZ["P74"]=(_p74,(5.2,2.8))
o(tip="cizim_yorumlama",z="zor",g="P74",kurgu="KG5",islev="Öğrenci ışığın sırasıyla hangi ortamlardan geçeceğini yalnız görselden alır.",
k="Cam ustası Nuri Bey, evlere taktığı çift camlı pencerenin kesitini çırağına çiziyor. İki camın arasında hava dolu bir boşluk var. Nuri Bey, dışarıdan eğik gelen ışığın yalnız ilk bölümünü çiziyor ve gerisini çırağından tamamlamasını istiyor.",
p=[("Işığın odaya ulaşana kadar geçeceği dört yüzeyin her birinde normale yaklaşacağını mı, normalden uzaklaşacağını mı sırasıyla yazınız.",
"1. camın dış yüzeyinde normale yaklaşır, 1. camdan boşluğa çıkarken uzaklaşır, 2. cama girerken yaklaşır, 2. camdan odaya çıkarken uzaklaşır.",3,
"Dört yüzeyden üçünü doğru yazan cevap 2 puan; yalnız ilk iki yüzeyi doğru yazan cevap 1 puan."),
("Boşluk, camla aynı yoğunlukta ve ışığı aynı biçimde kıran saydam bir sıvıyla doldurulsaydı ışığın kaç yüzeyde kırılacağını gerekçesiyle yazınız.",
"İki yüzeyde kırılırdı: havadan 1. cama girerken ve 2. camdan odaya çıkarken. Cam ile sıvı arasında fark olmadığı için aradaki iki yüzeyde ışık doğrultusunu korurdu.",2,
"'İki' yazıp aradaki yüzeylerde neden kırılma olmadığını açıklamayan cevap 1 puan."),
("Işık pencereye yüzeye dik olarak gelseydi izleyeceği yolu nedeniyle açıklayınız.",
"Işık dört yüzeyin hepsine dik ulaşır; dik gelen ışık doğrultu değiştirmediği için odaya düz bir çizgi boyunca geçerdi.",2,
"Düz geçeceğini yazıp dik gelen ışığın kırılmadığını belirtmeyen cevap 1 puan.")])

# O8 — deney tasarlatan
GEM["P39"]=("""One panel, side view of a darkened classroom. A narrow beam of white sunlight comes through a small slit in a dark window curtain on the left and hits an equilateral triangular glass prism standing on a stand on a desk. On the right, on a white wall/screen, the light coming out of the prism forms a band of rainbow colours in the correct order (red at the top, violet at the bottom). Two students stand at the side watching, seen from the side, normal proportions. No arrows, no text, no numbers.""",["Prizma","Perde"])
o(tip="gozlem_yorumlama",z="zor",g="P39",kurgu="KG3",islev="Öğrenci perdedeki renklerin yukarıdan aşağıya dizilişini yalnız görselden alır.",
k="Karartılmış bir sınıfta perdedeki küçük bir yarıktan giren güneş ışığı cam prizmadan geçiyor ve karşıdaki beyaz perdede renkli bir şerit oluşuyor. Öğrencilerden Ada, şeridin en üstündeki ve en altındaki rengi not edip düzenekte bazı değişiklikler yapmayı planlıyor.",
p=[("Şeridin en üstündeki ve en altındaki rengi yazınız. Işık prizmada aşağı doğru kırıldığına göre bu iki renkten hangisinin daha çok kırıldığını belirtiniz.",
"En üstte kırmızı, en altta mor vardır. Işık aşağı doğru kırıldığı için ilk doğrultusundan en çok ayrılan, en altta kalan mor ışıktır; en az kırılan kırmızıdır.",3,
"Renkleri doğru yazıp kırılma miktarlarını ters sıralayan cevap 1 puan; mor ışığı seçip gerekçe göstermeyen cevap 2 puan."),
("Perde prizmadan uzaklaştırıldığında renkli şeridin genişliğinde olacak değişimi nedeniyle yazınız.",
"Şerit genişler; çünkü renkler prizmadan farklı doğrultularda çıkar ve ilerledikçe aralarındaki uzaklık artar.",2,
"'Genişler' yazıp renklerin farklı doğrultularda ilerlediğini belirtmeyen cevap 1 puan."),
("Ada, renkli ışıkları ters çevrilmiş özdeş bir prizmayla yeniden bir araya getiriyor. Perdede göreceği ışığın rengini gerekçesiyle tahmin ediniz.",
"Beyaz ışık görür. İkinci prizma, renkleri ters yönde kırarak yeniden birleştirir; bu durum beyaz ışığın bu renklerin karışımı olduğunu gösterir.",2,
"'Beyaz' yazıp renklerin birleşmesinden söz etmeyen cevap 1 puan.")])

# O9
def _p41(ax):
    for i in range(0,13): ax.plot([i,i],[-4,4],c="#ccc",lw=.6)
    for j in range(-4,5): ax.plot([0,12],[j,j],c="#ccc",lw=.6)
    ax.add_patch(Rectangle((0,-2),12,4,fc=RR["Cam"],ec="#333",lw=1.4,alpha=.8))
    pts=[(1,4),(3,2),(5,-2),(7,-4)]
    for (a,b),(c,d) in zip(pts,pts[1:]): ax.plot([a,c],[b,d],c=KIR,lw=2.2); ok(ax,(a,b),(a+(c-a)*.6,b+(d-b)*.6),KIR)
    for x,y in ((3,2),(5,-2)): ax.plot([x,x],[y-1.6,y+1.6],c="#666",ls="--",lw=1)
    ax.text(11.8,3.2,"Hava",ha="right",fontsize=10,weight="bold"); ax.text(11.8,0,"Cam levha",ha="right",va="center",fontsize=10,weight="bold"); ax.text(11.8,-3.2,"Hava",ha="right",fontsize=10,weight="bold")
    ax.set_xlim(-.2,12.2); ax.set_ylim(-4.2,4.2); ax.set_aspect("equal"); ax.axis("off")
CIZ["P40"]=(_p41,(4.6,3.2))
o("cizim_yorumlama","zor",
"Bir öğrenci, kareli kâğıda yerleştirdiği kalın cam levhaya havadan eğik bir ışın gönderiyor ve ışının yolunu karelerin köşelerinden geçecek biçimde işaretliyor.",
[("Işın levhaya girerken ve levhadan çıkarken normale göre nasıl davranmıştır? Kareli çizimden bir veriyle açıklayınız.","Girerken normale yaklaşmıştır: havada 2 karelik inişte 2 kare, camda 4 karelik inişte 2 kare yana gitmiştir. Çıkarken normalden uzaklaşmıştır: alttaki havada yine 2 karelik inişte 2 kare yana gitmiştir.",3,
  "İki yüzeydeki davranışı doğru yazıp karelerden veri kullanmayan cevap 2 puan; yalnız bir yüzeydeki davranışı doğru açıklayan cevap 1 puan."),
 ("Levhadan çıkan ışın ile levhaya gelen ışın arasındaki ilişki nedir? Neden böyle olduğunu yazınız.","Birbirine paraleldir (aynı doğrultudadır, yalnız yana kaymıştır). Işık iki yüzeyde aynı iki ortam arasında ters yönde geçtiği ve yüzeyler paralel olduğu için girerken yaptığı sapmayı çıkarken geri alır.",2,
  "\"Paraleldir\" deyip gerekçe yazmayan cevap 1 puan."),
 ("Aynı düzenekte cam levha yerine aynı kalınlıkta su dolu ince duvarlı bir kap kullanılması durumunda ışının kabın içindeki yolunun nasıl değişeceğini açıklayınız.","Su camdan daha az yoğun olduğu için ışık girerken normale daha az yaklaşır; kabın içinde daha eğik ilerler ve kaymanın miktarı azalır.",2,
  "Işığın normale daha az yaklaşacağını yazıp gerekçe olarak yoğunluğu belirtmeyen cevap 1 puan.")],"P40",kurgu="KG3",islev="Öğrenci ışının karelere göre kayma miktarı bilgisini yalnız görselden alır.")
# O10
GEM["P41"]=("""One panel, side view with a cut-away cross-section of an outdoor swimming pool with clear water. A boy of about twelve in swimming shorts stands at the pool edge looking down into the water at an angle. The real pool bottom is drawn deep (the water reaches about twice the boy's height), with blue tiles. A faint, semi-transparent dashed outline of a shallower "apparent" pool bottom is drawn at about three quarters of the real depth, to show how deep the pool appears to him. A lifeguard chair stands at the far side. No arrows, no rays, no text, no numbers, no signs with writing.""",["Görünen dip","Gerçek dip"])
o("gunluk_yasam","kolay",
"Bir yüzme havuzunun kenarında duran çocuk, havuzu olduğundan daha sığ görüyor. Çizimde havuzun gerçek dibi ile çocuğa görünen dibi birlikte gösterilmiştir.",
[("Havuzun olduğundan sığ görünmesinin nedenini açıklayınız.","Havuzun dibinden gelen ışık sudan havaya eğik geçerken normalden uzaklaşarak kırılır. Göz ışığı geldiği son doğrultuda geriye uzattığı için dibi daha yukarıda görür.",2,
  "Kırılmayı söyleyip ışığın sudan havaya geçtiğini ya da gözün ışığı geriye uzattığını belirtmeyen cevap 1 puan."),
 ("Bu bilgiye dayanarak havuza girecek yüzme bilmeyen çocuklar için bir güvenlik önerisi yazınız ve önerinizi gerekçelendiriniz.","Havuzun derinliğini gözle tahmin etmeden kenardaki derinlik işaretlerine bakmak ya da önce sığ kısımdan girmek; çünkü havuz göründüğünden derindir.",2,
  "Uygun bir öneri yazıp gerekçesini havuzun göründüğünden derin olmasına bağlamayan cevap 1 puan.")],"P41")
# O11

def _p73(ax):
    x=[0,1,2,3,4]; ax.plot(x[:4],[0,.75,1.5,2.25],"-o",c="#1565c0",ms=5); ax.plot([0,4],[0,4],c="#999",ls="--",lw=1.2); ax.text(3.02,3.32,"Eşit olsaydı",fontsize=8.5,color="#666",ha="right")
    ax.set_xlim(0,4.1); ax.set_ylim(0,4.1); ax.set_xticks([0,1,2,3,4]); ax.set_yticks([0,.75,1.5,2.25,3,4]); ax.grid(alpha=.35)
    ax.set_xlabel("Tabağın gerçek derinliği (m)",fontsize=9.5); ax.set_ylabel("Tekneden görünen derinlik (m)",fontsize=9.5); ax.spines[["top","right"]].set_visible(False)
CIZ["P73"]=vir((_p73,(4.6,3.3)))
o(tip="grafik_yorumlama",z="orta",g="P73",kurgu="KG14",islev="Öğrenci gerçek ve görünen derinlik değerlerini yalnız görselden alır.",
k="Sığ bir koyda batık arayan arkeologlar, deniz dibindeki tabaklara tekneden tam yukarıdan bakıyor. Her tabağın görünen derinliğini tahmin ediyor, ardından dalgıçlar gerçek derinliği ölçüyor. Sonuçlar bir grafikte toplanıyor.",
p=[("Gerçek derinlik ile görünen derinlik arasındaki ilişkiyi grafikteki iki veriyle açıklayınız.",
"Görünen derinlik her ölçümde gerçek derinliğin dörtte üçüdür; örneğin 2 m derinlikteki tabak 1,5 m, 3 m derinlikteki tabak 2,25 m derinlikte görünür.",3,
"'Tabaklar daha yakın görünür' yazıp bir veri kullanan cevap 2 puan; veri kullanmayan cevap 1 puan."),
("Ekip, 3 m derinlikte görünen bir vazoyu çıkaracak. Dalgıcın kaç metre dalması gerektiğini bulup hesabınızı gösteriniz.",
"Görünen derinlik gerçek derinliğin dörtte üçüdür: 3 ÷ 3 × 4 = 4. Dalgıç 4 metre dalmalıdır.",2,
"Oranı kullanıp işlemde hata yapan cevap 1 puan; 3 metrenin dörtte üçünü alıp 2,25 bulan cevaba puan verilmez."),
("Tabakların olduğundan daha yakında görünmesinin nedenini ışığın izlediği yolla açıklayınız.",
"Tabaktan gelen ışık sudan havaya geçerken kırılır ve normalden uzaklaşır. Göz ışığın düz geldiğini varsaydığı için tabağı gerçek yerinden daha yukarıda görür.",2,
"Yalnız 'ışık kırılır' yazıp göze ulaşan ışığın doğrultusundan söz etmeyen cevap 1 puan.")])

# O12
CIZ["P43"]=tablo(["İfade","Öğrencinin cevabı"],[["1. Işık havadan suya eğik geçerken normale yaklaşır.","D"],["2. Dik gelen ışığın kırılma açısı gelme açısına eşittir (0°).","Y"],["3. Kırılma yalnız ışık sudan geçerken olur.","D"],["4. Kırılma açısı, kırılan ışın ile normal arasındaki açıdır.","D"]],gen=(6,2.0))
o("hata_bulma","orta",
"Bir doğru-yanlış etkinliğinde öğrencinin ifadelere verdiği cevaplar tabloda gösterilmiştir. Öğretmen bazı cevapların hatalı olduğunu belirtiyor.",
[("Öğrencinin hangi ifadelere verdiği cevaplar hatalıdır? Doğru cevaplarını yazınız.","2. ifade: doğrudur (D), öğrenci Y demiştir. 3. ifade: yanlıştır (Y), öğrenci D demiştir.",2,
  "Hatalı cevaplardan yalnız birini doğru cevabıyla birlikte bulan cevap 1 puan."),
 ("Hatalı cevapladığı ifadelerin her biri için öğrencinin hangi bilgiyi eksik ya da yanlış bildiğini açıklayınız.","2. ifadede öğrenci dik gelen ışığın kırılmadığını, yani gelme ve kırılma açılarının ikisinin de 0° olduğunu bilmemektedir. 3. ifadede öğrenci kırılmanın yalnız suya özgü olduğunu sanmaktadır; oysa ışık yoğunlukları farklı tüm saydam ortamlar (cam, elmas, hava vb.) arasında kırılır.",3,
  "İki ifade için de açıklama yapıp yalnız birini doğru açıklayan cevap 2 puan; yalnız bir ifadeye yetersiz açıklama yapan cevap 1 puan.")],"P43")
# O13 — deney tasarlatan
o("deney_tasarimi","zor",
"Bir öğrenci, sınıf arkadaşlarına ışığın sudan havaya geçerken normalden uzaklaştığını göstermek istiyor. Elinde su geçirmez küçük bir lazer, cam akvaryum, su, bir miktar süt, tütsü ve büyük bir açıölçer var.",
[("Bu gösteri için düzeneği nasıl kurmalıdır? Lazerin yerini ve yönünü belirterek yazınız.","Akvaryum suyla doldurulup birkaç damla süt eklenir, suyun üstüne tütsü dumanı verilir. Lazer akvaryumun içine, suyun altına yerleştirilip ışık su yüzeyine eğik olarak yukarı doğru gönderilir; açıölçer akvaryumun yan camına, merkezi ışığın yüzeye çarptığı noktada olacak biçimde tutulur.",3,
  "Lazerin su altında olup ışığı yüzeye eğik gönderdiğini yazıp ışının görünür kılınmasını (süt/duman) belirtmeyen cevap 2 puan; yalnız \"lazeri suya tutarım\" diyen cevap 1 puan."),
 ("Öğrencinin yapması gereken ölçümleri yazınız. Sonucun beklenen biçimde çıktığını gösterecek ölçütü belirtiniz.","Gelme açısını (sudaki ışın ile normal arası) ve kırılma açısını (havadaki ışın ile normal arası) ölçmelidir. Kırılma açısı gelme açısından büyük çıkarsa ışığın normalden uzaklaştığı gösterilmiş olur.",2,
  "İki açıyı ölçmeyi yazıp karşılaştırma ölçütünü vermeyen cevap 1 puan."),
 ("Lazer yüzeye dik tutulduğunda gözlenecek sonucu yazınız. Bu gözlemin gösteriye katkısını açıklayınız.","Işık kırılmadan, doğrultusunu koruyarak havaya çıkar. Bu, kırılmanın yalnız eğik gelişte olduğunu gösteren karşılaştırma (kontrol) gözlemi olur.",2,
  "Kırılmadan geçtiğini yazıp gösteriye katkısını açıklamayan cevap 1 puan.")],kurgu="KG11")
# O14
o(tip="gorus_degerlendirme",z="orta",kurgu="KG18",
k="Akşamüstü bir mağazanın vitrinine bakan iki arkadaş, camda hem kendi görüntülerini hem de içerideki mankeni görüyor.\nSarp: \"Işık cama çarpınca ya tamamen geri döner ya da tamamen içeri geçer; ikisi birden olamaz.\"\nİpek: \"Işığın bir bölümü camdan yansır, bir bölümü kırılarak camın içine geçer.\"",
p=[("Hangi arkadaşın görüşünün bilimsel olarak doğru olduğunu, vitrinde görülenlerden birer kanıt göstererek açıklayınız.",
"İpek'in görüşü doğrudur. Arkadaşların camda kendilerini görmesi ışığın bir bölümünün yansıdığını, içerideki mankeni görmeleri ise ışığın camdan geçebildiğini gösterir.",3,
"İpek'i seçip yalnız yansıma ya da yalnız geçiş için kanıt gösteren cevap 2 puan; kanıtsız cevap 1 puan."),
("Mankenden gelen ışığın camdan eğik geçerek göze ulaşırken iki cam yüzeyinde nasıl kırıldığını yazınız.",
"Havadan cama girerken normale yaklaşır, camdan havaya çıkarken normalden uzaklaşır.",2,
"Yalnız bir yüzeydeki kırılmayı doğru yazan cevap 1 puan."),
("Sarp'ın görüşünü sınamak için evde bir bardak su ve bir el feneriyle yapılabilecek bir gözlem öneriniz.",
"Karanlık odada fener ışığı su yüzeyine eğik gönderilir; hem duvarda ya da tavanda yansıyan ışık lekesi hem de suyun içinde ilerleyen ışık gözlenirse ışığın iki yola ayrıldığı anlaşılır.",2,
"Düzeneği yazıp hangi iki sonucun birlikte gözleneceğini belirtmeyen cevap 1 puan.")])

# O15 — çözüm tasarlatan
o(tip="model_benzetme",z="orta",kurgu="KG12",
k="Beyaz ışığın prizmada renklerine ayrılmasını canlandırmak isteyen öğrenciler okul bahçesinde bir oyun kuruyor. Kırmızı, yeşil ve mor formalı üç öğrenci asfaltta yan yana, aynı hızla yürüyüp kum havuzuna eğik olarak giriyor. Kuma girince kırmızı formalı az, yeşil formalı biraz daha çok, mor formalı en çok yavaşlıyor ve yön değiştirme miktarları da aynı sırayla artıyor.",
p=[("Asfaltın, kum havuzunun ve formalı öğrencilerin ışık olayındaki karşılıklarını yazınız.",
"Asfalt havayı, kum havuzu prizmanın camını, formalı öğrenciler beyaz ışığı oluşturan renkleri temsil eder.",3,
"Her doğru eşleştirme 1 puandır."),
("Üç öğrenci de kumda eşit miktarda yavaşlayıp eşit miktarda yön değiştirseydi modelin göstereceği sonucu ışık olayıyla ilişkilendirerek açıklayınız.",
"Öğrenciler kumda da birlikte ilerlerdi. Bu, bütün renklerin eşit miktarda kırılması demektir; renkler birbirinden ayrılmaz ve renkli şerit oluşmazdı.",2,
"Öğrencilerin ayrılmayacağını yazıp bunu renklerin ayrılmamasına bağlamayan cevap 1 puan."),
("Modelin gerçek olayı tam olarak gösteremediği bir yönü yazınız.",
"Örnek: Prizmadan çıkan ışık ikinci yüzeyde bir kez daha kırılır, model yalnız girişi gösterir. Gerçekte üçten çok renk vardır ya da renkler ayrı ayrı değil karışık hâlde gelir cevapları da kabul edilir.",2,
"'Öğrenciler ışık değildir' gibi olayla ilişkilendirilmeyen cevap 1 puan.")])

