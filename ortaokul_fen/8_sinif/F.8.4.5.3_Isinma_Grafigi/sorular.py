KOD="F.8.4.5.3"; AD="Maddelerin hâl değişimi ve ısınma grafiğini çizerek yorumlar."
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

# ===================== TEST =====================
# 1
GEM["P01"]=("""Four panels side by side on a plain light background, each panel showing ONE laboratory instrument lying on a white lab bench, drawn large and centred, same scale feel. Panel 1: a long glass laboratory thermometer with a red liquid column and a round bulb at the bottom (scale lines visible but no readable numbers). Panel 2: a handheld digital stopwatch with three round buttons on top and a blank display. Panel 3: a flat electronic kitchen/lab balance (digital scale) with a square weighing plate and a blank display. Panel 4: a transparent 30-centimetre plastic ruler lying flat. No people, no hands, no ice, no text, no readable numbers or letters on any instrument.""",["1","2","3","4"])
q("deney_tasarimi","görselli","kolay",
"Fen kulübündeki Melis, buzun ısınma grafiğini çizmek için dolaptan dört araç çıkarıyor. Buzu ısıtırken grafiğin iki eksenine yazacağı değerleri bu araçlarla düzenli aralıklarla ölçecek.\n\n**Melis'in ölçüm sırasında kullanması gereken araçlar hangi numaralı olanlardır?**",
["1 ve 2","1 ve 3","2 ve 4","3 ve 4"],
[None,"3 numaralı terazi kütle ölçer; buzun kütlesi ısıtma boyunca değişmediği için grafiğin eksenlerinde yer almaz.",
 "2 numaralı kronometre doğru seçilmiştir ama 4 numaralı cetvel sıcaklık ölçmez; uzunluk ölçümü grafikte kullanılmaz.",
 "Terazi ve cetvel ne zamanı ne de sıcaklığı ölçer; ısınma grafiğinin eksenleri boş kalır."],
"Isınma grafiğinin dikey ekseninde sıcaklık, yatay ekseninde zaman bulunur. Sıcaklık 1 numaralı termometreyle, zaman 2 numaralı kronometreyle ölçülür. En güçlü çeldirici 1 ve 3'tür: deneyden önce buzun kütlesini ölçmek yararlı olabilir, ama kütle ısıtma boyunca değişmediği için düzenli aralıklarla ölçülen bir nicelik değildir.","P01")
# 2
CIZ["P02"]=gr([([0,3,9,13],[20,50,50,90])],list(range(0,15,1)),list(range(0,101,10)),gen=(5.4,3.1))
q("veri_grafik","grafikli","kolay",
"Bir ilaç fabrikasının kalite laboratuvarında teknisyen, katı hâldeki saf X maddesini ısıtıp sıcaklığını her dakika ölçüyor ve ısınma grafiğini çiziyor.\n\n**Grafiğe göre X'in erime noktası ve erimenin sürdüğü süre hangi seçenekte doğru verilmiştir?**",
["50 °C ve 6 dakika","50 °C ve 9 dakika","20 °C ve 3 dakika","90 °C ve 4 dakika"],
[None,"Yatay bölüm 9. dakikada biter ama 3. dakikada başlar; erime 6 dakika sürmüştür, 9 dakika değil.",
 "20 °C maddenin başlangıç sıcaklığıdır; ilk 3 dakikada madde erimemiş, katı hâlde ısınmıştır.",
 "90 °C ölçümün bittiği sıcaklıktır; son eğik bölümde madde sıvı hâlde ısınmaktadır."],
"Saf bir katı erirken sıcaklığı sabit kalır; bu nedenle grafikteki yatay bölüm erimeyi gösterir. Yatay bölüm 50 °C'dedir ve 3. dakikadan 9. dakikaya kadar, yani 6 dakika sürmüştür. B seçeneğini işaretleyen öğrenci, yatay bölümün bittiği dakikayı erime süresi sanmıştır.","P02")
# 3
CIZ["P03"]=gr([([0,2,6,9,15,17],[120,80,80,30,30,10])],list(range(0,19,2)),list(range(0,141,20)),
              bolge=[(1.7,104,"I"),(4,83,"II"),(7.6,58,"III"),(12,33,"IV"),(16.3,24,"V")],gen=(5.4,3.2))
q("veri_grafik","grafikli","orta",
"Bir araştırmacı, gaz hâldeki saf Y maddesini kapalı bir kapta soğutuyor ve elde ettiği soğuma grafiğini beş bölgeye ayırıyor.\n\n**Soğuma grafiğindeki hangi bölgelerde Y maddesi çevresine ısı verir?**",
["I, II, III, IV ve V","Yalnız II ve IV","Yalnız I, III ve V","Yalnız III"],
[None,"Yalnız hâl değişiminde ısı verildiği sanılmıştır; eğik bölümlerde de madde ısı vererek soğumaktadır.",
 "Sıcaklığın sabit kaldığı bölgelerde ısı alışverişi olmadığı sanılmıştır; yoğuşan ve donan madde de ısı verir.",
 "Yalnız sıvının soğuduğu sanılmıştır; gaz ve katı da soğurken çevresine ısı verir."],
"Soğuma grafiğinin tamamında madde çevresine ısı verir. Eğik bölümlerde (I, III, V) verilen ısı sıcaklığın düşmesine yol açar; yatay bölümlerde (II: 80 °C'de yoğuşma, IV: 30 °C'de donma) ise madde ısı vermeyi sürdürür ama hâl değiştirdiği için sıcaklığı sabit kalır. B seçeneği en güçlü çeldiricidir: yatay bölümde 'sıcaklık değişmiyorsa ısı alışverişi de yoktur' düşüncesi yaygın bir yanılgıdır.","P03")
# 4
CIZ["P04"]=gr([([0,2,5,7],[10,40,40,70],"K"),([0,4,10,12],[10,70,70,90],"L")],list(range(0,13,1)),list(range(0,101,10)),gen=(5.4,3.2))
q("oncullu","öncüllü","orta",
"Eşit kütledeki saf K ve L katıları, özdeş ısıtıcılarla aynı anda ısıtılmaya başlanıyor ve ısınma grafikleri aynı kâğıda çiziliyor.\n\nI. K ve L farklı maddelerdir.\nII. L'nin erimesi için gereken ısı, K'ninkinden fazladır.\nIII. K'nin erime noktası L'ninkinden yüksektir.\n\n**Çizilen grafiklere göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["Yalnız I seçen öğrenci, özdeş ısıtıcılar kullanıldığı için erime süresinin alınan ısıyı gösterdiğini gözden kaçırmıştır.",None,
 "III yanlıştır: K 40 °C'de, L 70 °C'de erir; L'nin erime noktası daha yüksektir.",
 "I doğrudur, III yanlıştır; erime noktaları farklı olan iki saf madde aynı madde olamaz."],
"K'nin yatay bölümü 40 °C'de, L'ninki 70 °C'dedir; erime noktası saf maddeler için ayırt edici olduğundan K ve L farklı maddelerdir (I doğru). Isıtıcılar özdeş olduğundan yatay bölümün süresi alınan ısıyı gösterir: K 3 dakikada (2-5), L 6 dakikada (4-10) erimiştir, yani L'nin erimesi daha çok ısı gerektirir (II doğru). III yanlıştır, çünkü yüksek erime noktası L'ye aittir.","P04",sira=True,dogru="I ve II")
# 5
CIZ["P05"]=gr([([0,1,5,7],[-20,0,0,20],"100 g buz"),([0,2,10,14],[-20,0,0,20],"200 g buz")],list(range(0,15,1)),list(range(-20,31,10)),gen=(5.4,3.1))
q("hipotez_sinama","grafikli","orta",
"Efe, \"Buzun kütlesi artarsa erime noktası yükselir.\" hipotezini sınamak istiyor. −20 °C'deki 100 g ve 200 g buzu özdeş ısıtıcılarla ısıtıp iki grafiği aynı kâğıda çiziyor.\n\n**Efe'nin hipotezi bu grafiklere göre nasıl değerlendirilmelidir?**",
["Çürütülür; iki buz da 0 °C'de erimiş, yalnız erime süreleri farklı olmuştur.",
 "Desteklenir; 200 g buz, 100 g buzdan daha uzun sürede erimiştir.",
 "Desteklenir; 200 g buz, 0 °C'ye 100 g buzdan daha geç ulaşmıştır.",
 "Sınanamaz; iki buzun başlangıç sıcaklıkları birbirinden farklıdır."],
[None,"Erime süresinin uzaması erime noktasının yükseldiğini göstermez; hipotez sıcaklıkla ilgilidir, süreyle değil.",
 "0 °C'ye geç ulaşmak, büyük kütlenin daha yavaş ısındığını gösterir; erime yine 0 °C'de olmuştur.",
 "Grafikte iki çizgi de −20 °C'den başlar; başlangıç sıcaklıkları eşittir."],
"Hipotez erime noktasıyla, yani yatay bölümün hangi sıcaklıkta oluştuğuyla ilgilidir. Grafikte iki buzun yatay bölümü de 0 °C'dedir; kütle iki katına çıktığı hâlde erime noktası değişmemiştir, hipotez çürütülür. Kütle yalnız erimenin süresini etkilemiştir (100 g için 4 dk, 200 g için 8 dk). B seçeneği, erime süresi ile erime noktasını karıştıran öğrencinin seçeceği güçlü bir çeldiricidir.","P05")
# 6
CIZ["P06"]=gr([([0,4,10,13],[30,80,80,110])],list(range(0,15,1)),list(range(20,121,10)),gen=(5.4,3.1))
q("varsayim","grafikli","orta",
"Sınıfa ısınma grafiğini tanıtan öğretmen, 50 g katı naftalini su banyosunda ısıtıp grafiğini tahtaya çiziyor. Ardından öğrencilerine bir soru yöneltiyor.\n\n**Deney, aynı miktar naftalinle iki kat güçlü bir ısıtıcı kullanılarak tekrarlansaydı grafikte hangi değişiklik görülürdü?**",
["Yatay bölüm yine 80 °C'de oluşur ama daha kısa sürer.",
 "Yatay bölüm daha yüksek bir sıcaklıkta oluşur ve aynı süre sürer.",
 "Yatay bölüm yine 80 °C'de oluşur ama daha uzun sürer.",
 "Yatay bölüm ortadan kalkar; sıcaklık hiç durmadan artar."],
[None,"Isıtıcının gücü erime noktasını değiştirmez; naftalin her koşulda aynı sıcaklıkta erir.",
 "Güçlü ısıtıcı aynı sürede daha çok ısı verir; erime için gereken ısı daha kısa sürede verilir, süre kısalır.",
 "Saf bir madde erirken sıcaklığı her zaman sabit kalır; güçlü ısıtıcı yatay bölümü yok etmez."],
"Grafikte naftalinin yatay bölümü 80 °C'dedir; bu sıcaklık naftalinin erime noktasıdır ve ısıtıcıya bağlı değildir. Naftalinin miktarı aynı kaldığından erimesi için gereken ısı da aynıdır; iki kat güçlü ısıtıcı bu ısıyı daha kısa sürede verir. Bu yüzden yatay bölüm yine 80 °C'de oluşur ama 6 dakikadan daha kısa sürer. B seçeneğini seçen öğrenci 'daha çok ısı, daha yüksek sıcaklık' diye düşünerek erime noktasının değişmeyeceğini gözden kaçırmıştır.","P06")
# 7
def _p07(ax):
    ax.set_xlim(0,10); ax.set_ylim(0,5); ax.axis("off")
    a=ax.inset_axes([.07,.16,.46,.78])
    a.plot([0,1,3,8,15,16.5],[-20,0,0,100,100,120],"-",color=RENK[0],lw=2.2)
    _eksen(a,"Zaman (dk)","Sıcaklık (°C)",list(range(0,19,3)),list(range(-20,141,20))); a.axhline(0,c="#555",lw=.8)
    for x,y,t in [(1.3,-15,"I"),(2,4,"II"),(4.6,56,"III"),(11.5,104,"IV"),(17.2,108,"V")]: a.text(x,y,t,fontsize=10,weight="bold",ha="center")
    for i,(tur,e) in enumerate([("kati","1"),("sivi","2"),("sivi_gaz","3"),("kati_sivi","4")]):
        x=5.9+(i%2)*2.05; y=2.75 if i<2 else .55
        _tanecik(ax,x,y,tur,w=1.45,h=1.55,r=.07,tohum=i+7); ax.text(x+.72,y-.3,e,ha="center",fontsize=11,weight="bold")
CIZ["P07"]=(_p07,(6.0,3.6))
q("model_benzetme","görselli","orta",
"Tanecik modeli çalışması için öğretmen, deniz seviyesinde −20 °C'deki buzun ısınma grafiğini çiziyor. Grafiğin yanına, kaptaki maddeyi tanecik modelleriyle gösteren dört kart yapıştırıyor.\n\n**Grafikteki III. ve IV. bölgelerdeki maddeyi gösteren modeller sırasıyla hangileridir?**",
["2 ve 3","4 ve 2","3 ve 2","2 ve 4"],
[None,"Bölgeler bir kaydırılarak okunmuştur: 4 numaralı model (katı ve sıvı bir arada) II. bölgeye aittir.",
 "Sıra ters çevrilmiştir; III. bölgede su yalnız sıvıdır, kaynama IV. bölgede gerçekleşir.",
 "IV. bölge 100 °C'deki kaynamadır; erimeyi gösteren 4 numaralı model 0 °C'deki II. bölgeye aittir."],
"Grafikte III. bölge 0 °C ile 100 °C arasında yükselen eğik bölümdür; burada maddenin tamamı sıvıdır ve 2 numaralı model uygundur. IV. bölge 100 °C'deki yatay bölümdür; su kaynamaktadır, sıvı ve gaz bir aradadır ve bu durum 3 numaralı modelle gösterilir. D seçeneği, her yatay bölümde 'katı ve sıvı' bir arada olduğunu sanan öğrencinin seçeceği çeldiricidir.","P07")
# 8
GEM["P08"]=("""One panel, school laboratory, clear side view of a heating setup on a white bench. A glass beaker about two-thirds full of water sits on a tripod with wire gauze above a blue-flame spirit burner. A glass test tube is held upright by a metal clamp on a stand and dipped into the water of the beaker; the test tube contains a column of white solid crystals (naphthalene) filling its lower third. A long glass laboratory thermometer is ALSO held in the beaker, BUT its bulb is in the water of the beaker, OUTSIDE the test tube, next to the tube; the thermometer clearly does not enter the test tube and does not touch the white crystals. A glass stirring rod lies on the bench. Make the position of the thermometer bulb outside the test tube very obvious. No people, no text, no numbers.""",[])
q("hata_bulma","görselli","orta",
"Okul laboratuvarında Kaan, katı naftalinin ısınma grafiğini çizmek için düzeneği kuruyor. Ölçümlerini bitirdiğinde grafiğinde naftalinin eridiğini gösteren yatay bölümü bulamıyor; öğretmeni düzeneğin fotoğrafını inceliyor.\n\n**Kaan'ın düzeneğindeki hangi durum grafiğin hatalı çıkmasına yol açmıştır?**",
["Termometrenin haznesi naftalinin içinde değil, tüpün dışındaki suda durmaktadır.",
 "Naftalin doğrudan alevde değil, su banyosunun içinde ısıtılmaktadır.",
 "Tüp, kıskaçla sabitlenerek beherin içine daldırılmıştır.",
 "Beherdeki su, naftalinin erime noktasını aşacak kadar ısıtılmaktadır."],
[None,"Su banyosu naftalinin her yerden eşit ve güvenli ısınmasını sağlar; doğru bir uygulamadır.",
 "Tüpün kıskaçla tutulması güvenlik içindir ve ölçümü bozmaz.",
 "Su naftalinin erime noktasından sıcak olmazsa naftalin hiç erimez; bu bir hata değil, gerekliliktir."],
"Isınma grafiği, ısıtılan maddenin kendi sıcaklığını göstermelidir. Fotoğrafta termometrenin haznesi tüpün dışında, beherdeki suyun içindedir; bu yüzden Kaan naftalinin değil, suyun sıcaklığını ölçmüştür. Su erime yaşamadığı için ölçümlerde 80 °C civarında bir yatay bölüm görülmemiştir. B seçeneği en güçlü çeldiricidir; ama su banyosu hata değil, naftalinin dengeli ısınması için seçilen doğru yöntemdir.","P08")
# 9
CIZ["P09"]=kartlar(["Noktaları birleştirip grafiği çizmek","Buzu behere koyup termometreyi buzun içine yerleştirmek",
                    "Isıtıcıyı ve kronometreyi aynı anda çalıştırmak","Her dakika termometredeki değeri tabloya yazmak",
                    "Tablodaki değerleri grafik kâğıdına nokta olarak işaretlemek","Grafiğin yatay bölümünden erime noktasını okumak"],
                   et=["K","L","M","N","P","R"],sutun=2,w=28,gen=(6.0,3.0))
q("surec_siralama","görselli","kolay",
"Bir öğretmen, buzun ısınma grafiğini çizme etkinliğinin adımlarını kartlara yazıp karıştırıyor ve öğrencilerden kartları doğru sıraya koymalarını istiyor.\n\n**Kartlar etkinliğin yapılış sırasına konulursa üçüncü ve beşinci sıraya hangi kartlar gelir?**",
["N ve K","M ve P","N ve P","P ve R"],
[None,"M ikinci adımdır; ölçümlere başlamadan önce ısıtıcı ve kronometre çalıştırılır, ardından ölçüm yazılır.",
 "Üçüncü kart doğru seçilmiştir ama P dördüncü sıradadır; noktalar işaretlenmeden birleştirilemez.",
 "P dördüncü, R altıncı adımdır; erime noktası grafik tamamlandıktan sonra okunur."],
"Doğru sıra L (düzeneği kurmak), M (ısıtıcı ve kronometreyi çalıştırmak), N (ölçümleri tabloya yazmak), P (noktaları işaretlemek), K (noktaları birleştirmek), R (erime noktasını okumak) biçimindedir. Üçüncü sırada N, beşinci sırada K bulunur. C seçeneği, işaretleme ile birleştirmeyi aynı adım sayan öğrencinin seçeceği çeldiricidir.","P09")
# 10
q("dy_dizisi","bağlam","kolay",
"Ünite sonu tekrarında öğretmen, ısınma ve soğuma grafikleriyle ilgili dört ifadeyi tahtaya yazıyor ve öğrencilerden her birini doğru (D) ya da yanlış (Y) olarak işaretlemelerini istiyor.\n\n• Saf bir maddenin erime noktası ile donma noktası aynı sıcaklıktır.\n• Kütle artırılırsa erimeyi gösteren yatay bölüm daha yüksek sıcaklıkta oluşur.\n• Soğuma grafiğinin yatay bölümünde madde çevresine ısı verir.\n• Isınma grafiğinin eğik bölümlerinde madde hâl değiştirir.\n\n**İfadeleri doğru değerlendiren bir öğrencinin işaretlemesi yukarıdan aşağıya hangisidir?**",
["D, Y, D, Y","D, D, D, Y","Y, Y, D, D","D, Y, Y, Y"],
[None,"Kütle, yatay bölümün sıcaklığını değil süresini değiştirir; ikinci ifade yanlıştır.",
 "Saf maddenin erime ve donma noktaları eşittir; eğik bölümlerde ise madde hâl değiştirmez, ısınır.",
 "Soğuma grafiğinin yatay bölümünde madde donar ya da yoğuşur ve bu sırada ısı verir; üçüncü ifade doğrudur."],
"Saf bir madde hangi sıcaklıkta eriyorsa aynı sıcaklıkta donar (D). Kütle yalnız hâl değişiminin süresini etkiler, yatay bölümün sıcaklığını değiştirmez (Y). Soğuma grafiğinin yatay bölümünde madde donar ya da yoğuşur ve çevresine ısı verir (D). Eğik bölümlerde madde tek hâldedir ve sıcaklığı değişir; hâl değişimi yatay bölümlerde olur (Y). En sık hata, yatay bölümde ısı alışverişi olmadığını düşünüp üçüncü ifadeye Y demektir.")
# 11
CIZ["P11"]=agac(["Isınma grafiğinin yatay bölümünde madde ısı almaz.",
                 "Isınma grafiğinin yatay bölümünde sıcaklık sabittir.",
                 "Saf bir maddenin donma noktası erime noktasına eşittir.",
                 "Soğuma grafiğinde yatay bölüm donma ya da yoğuşma sırasında oluşur.",
                 "Kütle artarsa erime noktası yükselir.",
                 "Aynı ısıtıcıyla ısıtılan buzun kütlesi artarsa erime süresi uzar.",
                 "Kaynama sırasında sıvının sıcaklığı artmaya devam eder."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P11",kurgu="KG8",
 k="Çikolata atölyesinin duvarında ısınma ve soğuma grafikleriyle ilgili bir ağaç asılı. Ustalık belgesi isteyen çırak, her ifadeyi doğru (D) ya da yanlış (Y) diye değerlendirerek ilerliyor; belge yalnız hatasız yolun ucundaki kutuda.\n\n**Çırağın belgeyi alabilmesi için hangi çıkışa ulaşması gerekir?**",
 s=["5",
 "1",
 "6",
 "8"],
 cel=[None,
 "İlk ifadeyi doğru sanan öğrenci (yatay bölümde ısı alınmadığını düşünen) üstteki dala geçer ve 1. çıkışa ulaşır.",
 "Kütle artınca erime süresinin uzadığını bilmeyen öğrenci son ifadeye Y der ve 6. çıkışa ulaşır.",
 "Erime ve donma noktalarının eşit olduğunu bilmeyen öğrenci alt dala geçer; kaynama ifadesine Y diyerek 8. çıkışa varır."],
 coz="İlk ifade yanlıştır: yatay bölümde madde ısı alır, ama bu ısı hâl değişiminde kullanılır. Y okuyla 'Saf bir maddenin donma noktası erime noktasına eşittir.' ifadesine geçilir; bu doğrudur. D okuyla 'Aynı ısıtıcıyla ısıtılan buzun kütlesi artarsa erime süresi uzar.' ifadesine varılır; bu da doğru olduğundan 5. çıkışa ulaşılır. 1. çıkış en güçlü çeldiricidir, çünkü 'sıcaklık değişmiyorsa ısı alınmıyordur' yanılgısı çok yaygındır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 12
CIZ["P12"]=gr([([0,8],[20,100],"K"),([0,2,8],[20,40,40],"L")],list(range(0,9,1)),list(range(0,121,20)),gen=(5.2,3.1))
q("olumsuz_kok","grafikli","zor",
"20 °C'deki katı hâldeki saf K ve L maddeleri, bir araştırma laboratuvarında özdeş ısıtıcılarla 8 dakika boyunca ısıtılıyor. Ölçümler 8. dakikada sona eriyor.\n\n**Çizilen grafiklere göre aşağıdakilerden hangisi <u>kesinlikle söylenemez</u>?**",
["K'nin erime noktası 100 °C'dir.","L'nin erime noktası 40 °C'dir.","K ile L farklı maddelerdir.","8. dakikada L'nin bir kısmı hâlâ katıdır."],
[None,"L katı hâlde başlamış ve 40 °C'de sıcaklığı sabit kalmıştır; bu ilk yatay bölüm erimeyi gösterir.",
 "K de L de katıdır; K 40 °C'yi hiç durmadan geçmiştir, bu yüzden L ile aynı madde olamaz.",
 "L'nin yatay bölümü 8. dakikada hâlâ sürmektedir; erime bitmediği için katı ve sıvı bir aradadır."],
"K'nin grafiğinde hiç yatay bölüm yoktur; K, 8 dakika boyunca katı hâlde ısınmış ve 100 °C'ye ulaşmıştır. Bu yalnız K'nin erime noktasının 100 °C'den yüksek olduğunu gösterir; tam değerini söylemek mümkün değildir. L ise 2. dakikadan itibaren 40 °C'de erimektedir ve ölçüm bittiğinde erime henüz tamamlanmamıştır. C seçeneği doğrudur, çünkü aynı hâldeki aynı madde 40 °C'de durmadan geçemezdi.","P12")
# 13
def _p13(ax):
    V=[(-6,"0. dk",5),(0,"2. dk",4),(0,"4. dk",3),(0,"6. dk",2),(0,"8. dk",1),(6,"10. dk",0)]
    n=len(V); ax.set_xlim(-.4,1.25*n); ax.set_ylim(-2.75,3.4); ax.set_aspect("equal"); ax.axis("off")
    for i,(d,e,b) in enumerate(V):
        x=i*1.25+.25; _termometre(ax,x,d,-10,20,1,None,5,h=2.8)
        bx=x-.4; ax.add_patch(mp.Rectangle((bx,-2.35),.8,.95,fc="#e3f2fd" if b<5 else "white",ec="none",zorder=1))
        ax.plot([bx,bx,bx+.8,bx+.8],[-1.25,-2.35,-2.35,-1.25],c="#78909c",lw=1.4,zorder=4)
        for j in range(b): ax.add_patch(mp.Rectangle((bx+.06+(j%3)*.24,-2.3+(j//3)*.24),.2,.2,fc="white",ec="#64b5f6",lw=1.1,zorder=3))
        ax.text(x,-2.5,e,ha="center",va="top",fontsize=9.5,weight="bold")
CIZ["P13"]=(_p13,(6.0,4.0))
q("neden_sonuc","görselli","kolay",
"Ilık bir odada bıraktığı buzlu bardağa termometre koyan Yiğit, iki dakikada bir hem termometreyi okuyor hem de bardaktaki buz küplerini sayıyor. Her ölçümde termometreyi ve bardağı yan yana çiziyor.\n\n**Yiğit'in çizimine göre sıcaklık hangi zaman aralığında değişmemiştir ve bunun nedeni nedir?**",
["2. ile 8. dakikalar arasında; alınan ısı buzun erimesinde kullanıldığı için",
 "0. ile 2. dakikalar arasında; buz henüz ortamdan ısı almadığı için",
 "2. ile 8. dakikalar arasında; bardak bu sürede ortamdan ısı almadığı için",
 "8. ile 10. dakikalar arasında; bardaktaki buzun tamamı eridiği için"],
[None,"Termometre 0. dakikada −6 °C, 2. dakikada 0 °C gösterir; bu aralıkta sıcaklık artmıştır.",
 "Aralık doğrudur ama neden yanlıştır: buz küplerinin sayısı azaldığına göre bardak ısı almış ve buz erimiştir.",
 "8. dakikadan sonra sıcaklık 0 °C'den 6 °C'ye yükselmiştir; buzun bitmesi sıcaklığın artmasına yol açar."],
"Termometreler 2, 4, 6 ve 8. dakikalarda 0 °C gösterir; aynı sürede bardaktaki buz küplerinin sayısı 4'ten 1'e düşmüştür. Bardak odadan ısı almaya devam etmiş, ama bu ısı buzun erimesinde kullanıldığı için sıcaklık yükselmemiştir. C seçeneği en güçlü çeldiricidir: sıcaklık sabit kaldığı için ısı alınmadığı sanılır, oysa eriyen buz ısı alındığının kanıtıdır.","P13")
# 14
CIZ["P14"]=tablo(["Zaman (dk)","Sıcaklık (°C)"],[["0","90"],["2","80"],["4","72"],["6","69"],["8","69"],["10","69"],["12","69"],["14","60"],["16","50"]],gen=(3.4,3.3))
q("veri_grafik","tablolu","orta",
"Bir üniversitenin yaz okulunda öğrenciler, sıvı hâldeki saf stearik asidi tüpte soğutuyor ve iki dakikada bir sıcaklığını ölçüyor. Tüpün içindeki maddenin katılaşmaya başladığını da gözlemliyorlar.\n\n**Tablodaki ölçümlere göre stearik asit hangi zaman aralığında donmaktadır?**",
["6. ile 12. dakikalar arasında","0. ile 6. dakikalar arasında","12. ile 16. dakikalar arasında","4. ile 14. dakikalar arasında"],
[None,"Bu aralıkta sıcaklık 90 °C'den 69 °C'ye düşmüştür; madde sıvı hâlde soğumaktadır.",
 "12. dakikadan sonra sıcaklık yeniden düşmeye başlamıştır; donma bitmiş, katı soğumaktadır.",
 "4. dakikada sıcaklık 72 °C, 14. dakikada 60 °C'dir; bu ölçümlerde sıcaklık değiştiği için donma aralığına dahil edilemez."],
"Donma sırasında saf maddenin sıcaklığı sabit kalır. Tabloda sıcaklık 6, 8, 10 ve 12. dakikalarda 69 °C'dir; bu ölçümler stearik asidin 69 °C'de donduğunu ve donmanın en az 6. ile 12. dakikalar arasında sürdüğünü gösterir. D seçeneği, sabit değerlerin hemen önündeki ve arkasındaki ölçümleri de yatay bölüme katan öğrencinin seçeceği çeldiricidir.","P14")
# 15
CIZ["P15"]=gr([([0,3,9,12],[25,80,80,110])],list(range(0,13,1)),list(range(20,131,10)),gen=(5.2,3.1))
q("karar","grafikli","kolay",
"Bir okulun kimya deposunda etiketi düşmüş bir kavanoz bulunuyor. Laboratuvar teknisyeni, depodaki saf katıların listesini çıkarıyor: stearik asit (erime noktası 69 °C), naftalin (80 °C), paradiklorobenzen (53 °C) ve benzoik asit (122 °C). Kavanozdaki katıdan bir örnek alıp ısıtıyor ve ısınma grafiğini çiziyor.\n\n**Teknisyen kavanozun etiketine hangi maddenin adını yazmalıdır?**",
["Naftalin","Stearik asit","Benzoik asit","Paradiklorobenzen"],
[None,"Stearik asidin erime noktası 69 °C'dir; grafikteki yatay bölüm ise 80 °C'dedir.",
 "Grafik 110 °C'de bitmektedir; benzoik asit 122 °C'de erir ve bu aralıkta yatay bölüm vermezdi.",
 "53 °C'de grafikte yatay bölüm yoktur; madde bu sıcaklıkta durmadan ısınmaya devam etmiştir."],
"Saf maddelerin erime noktası maddeyi tanıtan bir özelliktir. Grafikte sıcaklık 3. ile 9. dakikalar arasında 80 °C'de sabit kalmıştır; listede erime noktası 80 °C olan madde naftalindir. C seçeneğini seçen öğrenci grafiğin sonundaki en yüksek sıcaklığa bakmış, yatay bölümü dikkate almamıştır.","P15")
# 16
CIZ["P16"]=gr([([0,1,4,9,19],[-10,0,0,100,100])],list(range(0,21,2)),list(range(-20,121,20)),gen=(5.4,3.1))
q("gorus_degerlendirme","grafikli","orta",
"Deniz seviyesinde −10 °C'deki buz, sabit güçte bir ısıtıcıyla ısıtılıyor ve ısınma grafiği çiziliyor. Grafiği inceleyen üç öğrenci şu yorumları yapıyor:\nAda: \"Grafikteki iki yatay bölümde de su ısı almaktadır.\"\nBora: \"100 °C'deki yatay bölüm daha uzun sürdüğüne göre bu suyu kaynatmak için eritmekten daha çok ısı gerekmiştir.\"\nCem: \"0 °C'deki yatay bölümde kaptaki maddenin tamamı sıvıdır.\"\n\n**Grafikteki verilere göre hangi öğrencilerin yorumları doğrudur?**",
["Ada ve Bora","Yalnız Ada","Bora ve Cem","Ada, Bora ve Cem"],
[None,"Bora'nın yorumu da doğrudur; ısıtıcı sabit güçte olduğundan daha uzun süren yatay bölüm daha çok ısı alındığını gösterir.",
 "Cem'in yorumu yanlıştır; 0 °C'deki yatay bölümde buz erimektedir, katı ve sıvı bir aradadır.",
 "Cem'in yorumu yanlıştır; erime sırasında maddenin tamamı sıvı değildir."],
"Isıtıcı sürekli çalıştığı için su yatay bölümlerde de ısı alır; bu ısı hâl değişiminde kullanılır (Ada doğru). Grafikte 0 °C'deki yatay bölüm 3 dakika (1-4), 100 °C'deki yatay bölüm 10 dakika (9-19) sürmüştür; ısıtıcı aynı olduğundan kaynama için daha çok ısı gerekmiştir (Bora doğru). 0 °C'deki yatay bölümde buz erimektedir, yani buz ve su bir aradadır (Cem yanlış).","P16")
# 17
CIZ["P17"]=kartgr([("1",[([0,2,5,7],[20,50,50,80])]),("2",[([0,4,10,14],[20,50,50,80])]),("3",[([0,3,7,9],[20,70,70,90])])],
                  list(range(0,15,2)),list(range(0,101,20)),gen=(6.4,2.8))
q("karsilastirma","grafikli","zor",
"Aynı başlangıç sıcaklığındaki üç saf katı, özdeş ısıtıcılarla ısıtılıyor. Isınma grafikleri aynı ölçekle üç ayrı karta çiziliyor.\n\n**Kartlardaki grafiklerle ilgili aşağıdaki çıkarımlardan hangisi doğrudur?**",
["1 ve 2 aynı madde olabilir; 2'nin kütlesi 1'inkinden büyüktür.",
 "1 ve 2 farklı maddelerdir; çünkü yatay bölümlerinin süreleri farklıdır.",
 "3'ün kütlesi en büyüktür; çünkü yatay bölümü en yüksek sıcaklıktadır.",
 "2'nin erime noktası en yüksektir; çünkü yatay bölümü en uzun sürmüştür."],
[None,"Erime süresi kütleye bağlıdır; aynı maddenin farklı kütleleri de farklı sürede erir.",
 "Yatay bölümün sıcaklığı kütleyi değil maddenin cinsini gösterir; 3 farklı bir maddedir.",
 "Erime noktası yatay bölümün sıcaklığıdır; 2'nin yatay bölümü 50 °C'de, 3'ünki 70 °C'dedir."],
"1 ve 2 numaralı grafiklerde yatay bölüm aynı sıcaklıkta (50 °C) oluşmuştur; bu iki katı aynı madde olabilir. 2'nin 50 °C'ye ulaşması iki kat uzun sürmüş, erimesi de 3 yerine 6 dakika sürmüştür; özdeş ısıtıcılar kullanıldığından 2'nin kütlesi daha büyüktür. 3'ün yatay bölümü 70 °C'dedir; erime noktası farklı olduğundan 3 başka bir maddedir. B seçeneği, erime süresini maddeyi tanıtan bir özellik sanan öğrencinin seçeceği güçlü bir çeldiricidir.","P17")
# 18
GEM["P18"]=("""Four panels side by side, each a close-up of the SAME glass laboratory beaker standing on an electric hot plate, with the same glass thermometer dipped into the contents (no readable numbers). Panel 1: the beaker contains many ice cubes floating in liquid water, about half ice and half water, the ice clearly melting. Panel 2: the beaker contains only dry, frosty ice cubes piled up, no liquid water at all, frost on the outside of the glass. Panel 3: the beaker contains only water that is boiling vigorously, with many large bubbles rising and steam above the surface. Panel 4: the beaker contains only calm, clear liquid water with no ice and no bubbles at all. Same beaker size and the same water level in panels 1, 3 and 4. No people, no text, no numbers.""",["1","2","3","4"])
q("deney_yorumlama","görselli","kolay",
"Ders kitabına fotoğraf hazırlayan bir öğretmen, deniz seviyesinde −10 °C'deki buzu sürekli ısıtırken dört farklı anda kabın fotoğrafını çekiyor. Fotoğrafları çekim sırasına göre değil, karışık olarak numaralandırıyor.\n\n**Fotoğraflardan hangileri ısınma grafiğinin yatay bölümleri sırasında çekilmiştir?**",
["1 ve 3","2 ve 4","Yalnız 1","1, 3 ve 4"],
[None,"2'de yalnız buz, 4'te yalnız su vardır; tek hâldeki madde ısındıkça sıcaklığı artar, bu anlar eğik bölümlere aittir.",
 "3 numaralı fotoğrafta su kaynamaktadır; kaynama da sıcaklığın sabit kaldığı bir hâl değişimidir.",
 "4 numaralı fotoğrafta yalnız durgun su vardır; su bu sırada ısınmaktadır, sıcaklığı sabit değildir."],
"Isınma grafiğinin yatay bölümleri hâl değişimi sırasında oluşur; bu sırada iki hâl bir arada bulunur. 1 numaralı fotoğrafta buz ve su bir aradadır (erime, 0 °C), 3 numaralı fotoğrafta su kaynamaktadır (sıvı ve gaz bir arada, 100 °C). 2 ve 4'te madde tek hâldedir ve ısındıkça sıcaklığı yükselir. C seçeneği, kaynamayı hâl değişimi olarak görmeyen öğrencinin seçeceği çeldiricidir.","P18")
# 19
CIZ["P19"]=gr([([0,1,4,9,17,18.5],[-20,0,0,100,100,120])],list(range(0,21,2)),list(range(-20,141,20)),
              bolge=[(2.1,-16,"I: katı"),(2.6,6,"II: sıvı"),(5,56,"III: sıvı"),(13,106,"IV: sıvı + gaz"),(18.6,124,"V: gaz")],gen=(5.6,3.2))
q("hata_bulma","grafikli","kolay",
"Ece, deniz seviyesinde −20 °C'deki buzu ısıttığı deneyin grafiğini çiziyor ve her bölgeye kaptaki maddenin hâlini yazıyor. Öğretmeni, yazdığı hâllerden birinin yanlış olduğunu söylüyor.\n\n**Ece'nin grafiğe yazdığı hâllerden hangisi düzeltilmelidir?**",
["II. bölgedeki","III. bölgedeki","IV. bölgedeki","V. bölgedeki"],
[None,"III. bölgede sıcaklık 0 °C'den 100 °C'ye yükselir; bu sırada madde yalnız sıvıdır, Ece doğru yazmıştır.",
 "IV. bölge 100 °C'deki kaynamadır; sıvı ve gaz bir arada bulunur, Ece doğru yazmıştır.",
 "V. bölgede kaynama bitmiştir ve madde gaz hâlinde ısınır; Ece doğru yazmıştır."],
"II. bölge 0 °C'deki yatay bölümdür; burada buz erimektedir ve kapta buz ile su bir arada bulunur. Ece bu bölgeye yalnız 'sıvı' yazmıştır; doğrusu 'katı + sıvı' olmalıdır. Öteki bölgeler doğru adlandırılmıştır; IV. bölgeyi işaretleyen öğrenci kaynamada iki hâlin bir arada olduğunu gözden kaçırmıştır.","P19")
# 20
q("varsayim","bağlam","orta",
"Küçük bir buz parçasının tamamen erimesi yaklaşık 3 dakika sürüyor. Bir öğrenci bu buz parçasını −10 °C'den başlayarak ısıtıyor ve sıcaklığı yalnızca 5 dakikada bir okuyor.\n\n**Öğrenci ölçümleri bu aralıkla yaparsa çizeceği grafikte hangi sorunla karşılaşabilir?**",
["Erimeyi gösteren yatay bölüm grafikte hiç görünmeyebilir.","Yatay bölüm 0 °C yerine daha yüksek bir sıcaklıkta görünür.","Buzun erimesi 3 dakikadan daha uzun sürer.","Grafik yalnız yatay bölümlerden oluşur."],
[None,"Ölçüm aralığı buzun erime sıcaklığını değiştirmez; buz yine 0 °C'de erir.",
 "Ölçüm sıklığı erimenin süresini etkilemez; yalnız kaydedilen veri sayısını etkiler.",
 "Seyrek ölçüm yatay bölüm eklemez; tersine, kısa süren yatay bölümün kaçırılmasına yol açar."],
"Erime yalnız 3 dakika sürdüğü için 5 dakikalık aralıklarla yapılan ölçümlerden hiçbiri erime sırasına denk gelmeyebilir. Bu durumda grafik −10 °C'den doğrudan sıvının sıcaklığına yükselen bir çizgi gibi görünür ve yatay bölüm kaçırılır. Bu yüzden ısınma grafiği çizilirken sıcaklık kısa ve eşit zaman aralıklarıyla okunmalıdır. B seçeneği, ölçüm aralığının maddenin özelliğini değiştirdiğini sanan bir yanılgıya dayanır.")
# 21
q("neden_sonuc","uzun şıklı","orta",
"Bir öğrenci, kapalı bir düzenekte su buharını soğutarak soğuma grafiğini çiziyor. Su buharı yoğuşurken termometredeki değerin bir süre 100 °C'de sabit kaldığını görüyor.\n\n**Yoğuşma sırasında sıcaklığın sabit kalmasının nedeni aşağıdakilerden hangisidir?**",
["Madde çevresine ısı vermeyi sürdürür; ancak bu sırada hâl değiştirdiği için sıcaklığı düşmez.",
 "Madde yoğuşurken çevresinden ısı alır; aldığı ısı sıcaklığının düşmesini engeller.",
 "Madde bu sırada çevresiyle hiç ısı alışverişi yapmaz; bu yüzden sıcaklığı değişmez.",
 "Yoğuşan suyun sıcaklığı düşer, buharınki yükselir; ikisinin ortalaması sabit kalır."],
[None,"Yoğuşma ısı veren bir hâl değişimidir; buhar yoğuşurken çevreden ısı almaz.",
 "Madde soğutulmaya devam ettiği için ısı vermeyi sürdürür; sabit sıcaklık ısı alışverişinin durduğunu göstermez.",
 "Saf bir maddede yoğuşma boyunca sıvı ve buhar aynı sıcaklıktadır; ortalama alma düşüncesi yanlıştır."],
"Su buharı soğutulurken her aşamada çevresine ısı verir. Yoğuşma sırasında verilen ısı, maddenin gaz hâlinden sıvı hâline geçmesinden kaynaklanır; bu yüzden sıcaklık yoğuşma bitene kadar 100 °C'de kalır. C seçeneği en güçlü çeldiricidir: sıcaklık değişmiyor diye ısı alışverişinin de durduğu sanılır, oysa madde soğutulmaya devam etmektedir.")
# 22
def _p22(ax):
    ax.set_xlim(-.5,5.2); ax.set_ylim(-1.3,3.5); ax.set_aspect("equal"); ax.axis("off")
    for i,(lo,hi,ad,a,y) in enumerate([(-10,50,"K",5,10),(-20,110,"L",10,20),(0,200,"M",10,40),(20,120,"N",10,20)]):
        _termometre(ax,i*1.35+.1,lo,lo,hi,a,ad,yaz_adim=y,h=3.0)
CIZ["P22"]=(_p22,(5.2,3.9))
q("karar","görselli","kolay",
"Ozan, deniz seviyesindeki okulunun laboratuvarında −8 °C'deki buzu kaynayıncaya kadar ısıtıp ısınma grafiğini çizecek. Dolapta ölçme aralıkları farklı dört termometre buluyor.\n\n**Ozan'ın deney boyunca bütün sıcaklıkları ölçebilmesi için hangi termometreyi seçmesi gerekir?**",
["L","K","M","N"],
[None,"K en çok 50 °C'yi ölçebilir; suyun kaynadığı 100 °C'ye ulaşamaz.",
 "M 0 °C'nin altını göstermez; buzun başlangıçtaki −8 °C'lik sıcaklığı okunamaz.",
 "N 20 °C'den başlar; hem buzun sıcaklığı hem de erime noktası olan 0 °C ölçülemez."],
"Ozan'ın ölçeceği sıcaklıklar −8 °C'den başlayıp deniz seviyesinde suyun kaynadığı 100 °C'ye kadar çıkar. Termometrelerin ölçeklerine bakıldığında bu aralığın tamamını yalnız −20 °C ile 110 °C arasını ölçen L kapsar. M en geniş ölçeğe sahip olduğu için cazip görünür, ama negatif sıcaklıkları göstermediği için buzun ilk ölçümleri yapılamaz.","P22")
# 23
CIZ["P23"]=tablo(["Deney","Madde","Kütle (g)","Özdeş ısıtıcı sayısı"],[["1","Buz","100","1"],["2","Buz","200","1"],["3","Naftalin","100","1"],["4","Buz","100","2"],["5","Naftalin","200","2"]],gen=(5.0,2.4))
q("deney_tasarimi","tablolu","orta",
"Bir araştırma grubu, ısınma grafiklerinde yatay bölümün hangi sıcaklıkta oluştuğunu etkileyen etmenleri incelemek için beş deney planlıyor.\n\n**Yatay bölümün sıcaklığının maddenin cinsine bağlı olup olmadığını anlamak için tablodaki hangi iki deney karşılaştırılmalıdır?**",
["1 ve 3","1 ve 2","1 ve 4","2 ve 5"],
[None,"1 ve 2'de yalnız kütle değişmiştir; bu çift maddenin cinsinin etkisini göstermez.",
 "1 ve 4'te yalnız ısıtıcı sayısı değişmiştir; madde iki deneyde de buzdur.",
 "2 ve 5'te maddenin cinsiyle birlikte ısıtıcı sayısı da değişmiştir; iki değişken birden değiştiği için karşılaştırma adil olmaz."],
"Maddenin cinsinin etkisini görmek için yalnız madde değişmeli, kütle ve ısıtıcı aynı kalmalıdır. Tabloda 1. deneyde 100 g buz, 3. deneyde 100 g naftalin aynı sayıda ısıtıcıyla ısıtılmaktadır; değişen tek şey maddenin cinsidir. 2 ve 5 en güçlü çeldiricidir: maddeler farklıdır ama ısıtıcı sayısı da değiştiği için sonuç tek bir değişkene bağlanamaz.","P23")
# 24
CIZ["P24"]=gr([([0,4,10,12],[20,0,0,-8],"Saf su"),([0,4.6,8,12],[20,-2,-4.5,-8],"Tuzlu su")],list(range(0,13,1)),list(range(-10,26,5)),gen=(5.4,3.1))
q("deney_yorumlama","grafikli","orta",
"Bir dondurma atölyesinde çalışan teknisyen, eşit miktardaki saf su ile tuzlu suyu aynı dondurucuya koyuyor ve iki sıvının sıcaklığını dakika dakika ölçerek soğuma grafiklerini çiziyor.\n\n**Grafikteki verilerden hangi sonuca ulaşılabilir?**",
["Tuzlu suyun sıcaklığı donma sırasında sabit kalmamış, sürekli düşmüştür.",
 "Tuzlu su, saf sudan daha yüksek bir sıcaklıkta donmaya başlamıştır.",
 "Saf su, 4. ile 10. dakikalar arasında çevresinden ısı almıştır.",
 "İki sıvı da donma sırasında aynı sıcaklıkta sabit kalmıştır."],
[None,"Tuzlu suyun sıcaklığı 0 °C'nin altına düşmüştür; donmaya saf sudan daha düşük sıcaklıkta başlar.",
 "Saf su bu aralıkta donmaktadır; donma sırasında madde ısı verir, almaz.",
 "Yalnız saf suyun grafiğinde yatay bölüm vardır; tuzlu suyun sıcaklığı sürekli düşmüştür."],
"Saf suyun grafiğinde 4. ile 10. dakikalar arasında 0 °C'de bir yatay bölüm vardır; saf su bu sıcaklıkta donmuştur. Tuzlu suyun grafiğinde yatay bölüm yoktur, sıcaklık 0 °C'nin altında yavaşlayarak ama sürekli düşmüştür. Bu, hâl değişimi sırasında sıcaklığın sabit kalmasının saf maddelere özgü olduğunu gösterir. C seçeneği, yatay bölümde maddenin ısı aldığını sanan öğrencinin seçeceği çeldiricidir.","P24")
# 25
q("model_benzetme","bağlam","kolay",
"Bir öğretmen buzun ısınmasını su fıçısıyla modelliyor. Fıçıya sabit akan musluk ısıtıcıyı, fıçıdaki suyun düzeyi sıcaklığı temsil ediyor. Düzey yan delikteki seviyeye gelince su yandaki kovaya akıyor; kova dolana kadar düzey yükselmiyor, dolunca yeniden yükseliyor.\n\n**Erime noktası buzla aynı, ancak erimesi için daha çok ısı gereken bir madde bu modelde nasıl gösterilir?**",
["Delik aynı yükseklikte bırakılıp daha büyük kova konur.",
 "Delik daha yukarıya açılıp aynı kova kullanılır.",
 "Delik daha aşağıya açılıp daha küçük kova konur.",
 "Delik ve kova değiştirilmeden musluk daha çok açılır."],
[None,"Deliğin yüksekliği erime noktasını gösterir; yükseltmek erime noktasını değiştirir, erime ısısını değil.",
 "İki özellik de ters yönde değiştirilmiştir; erime noktası düşer ve erime için daha az ısı gerekir.",
 "Musluk ısıtıcıyı temsil eder; çok açmak maddeyi değil, ısı verilme hızını değiştirir."],
"Modelde düzey sıcaklıktır; düzeyin durduğu delik yüksekliği erime noktasını, kovanın büyüklüğü erime için gereken ısıyı gösterir. Erime noktası aynı olduğundan delik yerinde kalmalı, daha çok ısı gerektiğinden kova büyümelidir. Böyle bir maddenin grafiğinde yatay bölüm aynı sıcaklıkta ama daha uzun olur.",kurgu="KG12")
# 26
CIZ["P26"]=tablo(["Deney","Madde","Kütle (g)","Erime noktası (°C)","Erime süresi (dk)"],[["1","Buz","50","0","4"],["2","Buz","100","0","8"],["3","Naftalin","50","80","2"],["4","Naftalin","100","80","4"]],gen=(5.8,2.1))
q("hipotez_sinama","tablolu","zor",
"Zeynep, \"Özdeş ısıtıcılarla ısıtılan saf katıların erime süresi yalnızca kütlelerine bağlıdır.\" hipotezini sınamak için arkadaşlarıyla dört deney yapıyor ve sonuçları tabloya yazıyor.\n\n**Tablodaki hangi iki deney Zeynep'in hipotezini çürütmek için yeterlidir?**",
["1 ve 3","1 ve 2","3 ve 4","2 ve 3"],
[None,"1 ve 2'de madde aynıdır; kütle artınca süre artmıştır. Bu çift hipotezle çelişmez.",
 "3 ve 4'te de madde aynıdır, yalnız kütle değişmiştir; sonuç hipotezle uyumludur.",
 "2 ve 3'te hem madde hem kütle farklıdır; süre farkının hangi değişkenden kaynaklandığı anlaşılamaz."],
"Hipotez 'yalnızca kütle' dediği için, kütlesi aynı olduğu hâlde farklı sürede eriyen iki madde onu çürütür. 1. ve 3. deneylerde kütle 50 g'dır ama buz 4 dakikada, naftalin 2 dakikada erimiştir; fark maddenin cinsinden kaynaklanır. 1-2 ve 3-4 çiftlerinde madde aynı olduğu için yalnız kütlenin etkisi görülür ve hipotez çürütülemez.","P26")
# 27
q("gorus_degerlendirme","bağlam","kolay",
"Bir fen dersinde öğretmen, saf suyun soğuma grafiğini tahtaya çiziyor ve öğrencilerden grafiğin 0 °C'deki yatay bölümü hakkında yorum yapmalarını istiyor.\nSelin: \"Su bu bölümde donarken çevresine ısı verir.\"\nUmut: \"Suyun donma noktası 0 °C'dir ama buzun erime noktası bundan farklıdır.\"\nNehir: \"Bu bölüm boyunca kapta su ve buz bir arada bulunur.\"\n\n**Hangi öğrencilerin yorumları bilimsel olarak doğrudur?**",
["Selin ve Nehir","Yalnız Selin","Umut ve Nehir","Selin, Umut ve Nehir"],
[None,"Nehir'in yorumu da doğrudur; donma sürerken kapta hem su hem buz bulunur.",
 "Umut'un yorumu yanlıştır; saf bir maddenin donma ve erime noktaları aynı sıcaklıktır.",
 "Umut'un yorumu yanlıştır; buz da 0 °C'de erir."],
"Soğuma grafiğinin yatay bölümünde su donar; donan madde çevresine ısı verir (Selin doğru) ve donma bitene kadar kapta su ile buz bir arada bulunur (Nehir doğru). Saf bir maddenin donma noktası erime noktasına eşittir; buz da 0 °C'de erir, Umut yanılmaktadır. D seçeneği, 'donma ve erime farklı olaylar olduğuna göre sıcaklıkları da farklıdır' diye düşünen öğrencinin seçeceği çeldiricidir.")
# 28
GEM["P28"]=("""Three panels side by side, each a close-up of the SAME glass test tube held upright in a clamp, with a thin glass thermometer standing inside it (no readable numbers). The tube is filled to the same height in every panel. Panel 1: the contents are completely solid, opaque white crystalline mass filling the tube, the thermometer frozen into it. Panel 2: the contents are completely clear, colourless, transparent liquid, no crystals at all. Panel 3: white crystals have formed as a thick layer along the inner walls and the bottom of the tube, while the centre of the tube is still clear transparent liquid around the thermometer. Plain light background, no people, no text, no numbers.""",["1","2","3"])
q("deney_yorumlama","görselli","orta",
"Bir laboratuvar dersinde sıvı naftalin içeren bir tüp soğumaya bırakılıyor. Öğrenciler, sıcaklığın ilk 3 dakikada 95 °C'den 80 °C'ye düştüğünü, 3. ile 9. dakikalar arasında 80 °C'de kaldığını, sonra yeniden düşmeye başladığını kaydediyor. Bu sırada tüpün üç fotoğrafını da çekiyorlar.\n\n**Fotoğraflar hangi dakikalarda çekilmiş olabilir?**",
["1: 11. dakika · 2: 1. dakika · 3: 6. dakika",
 "1: 1. dakika · 2: 6. dakika · 3: 11. dakika",
 "1: 6. dakika · 2: 1. dakika · 3: 11. dakika",
 "1: 11. dakika · 2: 6. dakika · 3: 1. dakika"],
[None,"1 numaralı fotoğrafta naftalin tamamen katıdır; bu durum soğumanın başında değil, donma bittikten sonra görülür.",
 "1. fotoğraftaki tamamen katı naftalin donmanın ortasında olamaz; 3. fotoğraftaki katı-sıvı karışımı yatay bölüme aittir.",
 "2. fotoğraftaki tamamen sıvı naftalin 6. dakikada olamaz; o sırada naftalin donmaktadır ve katı da bulunur."],
"1. dakikada sıcaklık 80 °C'nin üzerindedir ve naftalin tamamen sıvıdır (2 numaralı fotoğraf). 6. dakikada sıcaklık 80 °C'de sabittir; naftalin donmaktadır, katı ve sıvı bir aradadır (3 numaralı fotoğraf). 11. dakikada donma bitmiştir, naftalin tamamen katıdır (1 numaralı fotoğraf). B seçeneği, fotoğrafların çekim sırasına göre numaralandığını varsayan öğrencinin seçeceği çeldiricidir.","P28")
# 29
CIZ["P29"]=gr([([0,4,10,12],[20,60,60,80],"K"),([0,10,12],[20,90,90],"L")],list(range(0,13,1)),list(range(0,101,10)),gen=(5.4,3.1))
q("veri_grafik","grafikli","orta",
"Bir kozmetik firmasının laboratuvarında, 20 °C'deki eşit kütlede saf K ve L sıvıları özdeş ısıtıcılarla aynı anda ısıtılmaya başlanıyor ve ısınma grafikleri çiziliyor.\n\n**Grafiğe göre 7. dakikada K ve L'nin hâlleri hangi seçenekte doğru verilmiştir?**",
["K: sıvı ve gaz bir arada · L: sıvı","K: gaz · L: sıvı","K: sıvı · L: sıvı ve gaz bir arada","K: sıvı ve gaz bir arada · L: sıvı ve gaz bir arada"],
[None,"7. dakikada K'nin yatay bölümü sürmektedir; kaynama bitmediği için K'nin tamamı gaz değildir.",
 "Hâller ters eşleştirilmiştir; 7. dakikada yatay bölümde olan K'dir, L ise hâlâ ısınmaktadır.",
 "L'nin yatay bölümü 10. dakikada başlar; 7. dakikada L yalnız sıvıdır."],
"K'nin grafiği 4. ile 10. dakikalar arasında 60 °C'de yataydır; K sıvı olarak başladığı için bu yatay bölüm kaynamayı gösterir ve 7. dakikada K'nin sıvı ve gaz hâlleri bir aradadır. L ise 10. dakikaya kadar yükselmektedir; 7. dakikada yaklaşık 69 °C'de, yalnız sıvı hâlde ısınmaktadır. B seçeneği, yatay bölümün başladığı anda maddenin tamamen gaz olduğunu sanan öğrencinin seçeceği çeldiricidir.","P29")
# 30


def _p70(ax):
    R=["#90caf9","#fff59d","#ffab91"]; V=[("K",2,6,4),("L",4,3,5),("M",3,4,5)]
    for i,(e,a,b,c) in enumerate(V):
        x=0
        for v,r in zip((a,b,c),R): ax.barh(e,v,left=x,color=r,ec="#333",height=.5); x+=v
    ax.invert_yaxis(); ax.set_xticks(range(0,13)); ax.set_xlim(0,12); ax.tick_params(labelsize=9.5); ax.grid(axis="x",alpha=.4); ax.set_axisbelow(True)
    ax.set_xlabel("Zaman (dk)",fontsize=9.5); ax.spines[["top","right"]].set_visible(False)
    ax.legend(handles=[mp.Patch(fc=r,ec="#333",label=t) for r,t in zip(R,("yalnız katı","katı + sıvı","yalnız sıvı"))],ncol=3,fontsize=9,loc="lower center",bbox_to_anchor=(.5,1.0),frameon=False)
CIZ["P70"]=(_p70,(5.6,2.6))
q("karsilastirma","grafikli","kolay",
"Mum üreten bir atölyede saf K, L ve M katıları özdeş ısıtıcılarla aynı anda ısıtılmaya başlanıyor. Çalışan Zehra termometre kullanmıyor; yalnız kaplarda hangi hâllerin görüldüğünü dakika dakika kaydediyor.\n\n**Aynı deneyin ısınma grafikleri çizilseydi hangisi kesin olarak görülürdü?**",
["K'nin grafiğindeki yatay bölüm en uzun olurdu.",
 "L'nin grafiğindeki yatay bölüm en yüksekte olurdu.",
 "M'nin grafiğindeki yatay bölüm en erken başlardı.",
 "6. dakikada üç grafik de yükselen bölümde olurdu."],
[None,"L'nin en geç erimeye başlaması erime noktasının en yüksek olduğunu kanıtlamaz; kayıtta sıcaklık yoktur.",
 "Erimeye ilk başlayan M değil K'dir; K'de 2. dakikada katı ve sıvı bir arada görülür.",
 "6. dakikada üç kapta da katı ile sıvı bir aradadır; grafikler yatay bölümdedir."],
"Katı ile sıvının bir arada görüldüğü süre, ısınma grafiğindeki yatay bölümün süresidir. Bu süre K'de 6, L'de 3, M'de 4 dakikadır; en uzun yatay bölüm K'nindir. Kayıtta sıcaklık bulunmadığı için hangi yatay bölümün daha yüksekte olacağı söylenemez.","P70",kurgu="KG7",islev="Öğrenci hâllerin görülme süresi bilgisini yalnız görselden alır.")
# 31
GEM["P31"]=("""Two panels side by side, kitchen stove scene, straight side view. Each panel shows an identical stainless-steel cooking pot full of water that is boiling (bubbles and a little steam), on an identical gas burner. Inside each pot stands an identical long glass cooking thermometer clipped to the rim, its red liquid column clearly visible; the red column reaches EXACTLY the same height in both thermometers. Panel 1: the blue gas flame under the pot is very small and low. Panel 2: the blue gas flame under the pot is large and high, licking the sides of the pot, and the boiling is more vigorous with much more steam. No people, no text, no readable numbers.""",["1","2"])
q("olumsuz_kok","görselli","orta",
"Makarna haşlamak için iki tencerede su kaynatan bir aşçı, tencerelerin altındaki ateşi farklı ayarlıyor ve her tencereye aynı tür bir mutfak termometresi yerleştiriyor.\n\n**Fotoğraftaki ateşleri ve termometreleri inceleyen biri için aşağıdaki yorumlardan hangisi <u>yanlıştır</u>?**",
["2. tenceredeki su daha yüksek sıcaklıkta kaynamaktadır.",
 "İki tenceredeki su da ocaktan ısı almaktadır.",
 "2. tenceredeki su daha hızlı buharlaşarak azalır.",
 "Kaynama sürdükçe iki tenceredeki suyun sıcaklığı değişmez."],
[None,"İki tencerenin altında da ateş yanmaktadır; kaynayan su ısı almayı sürdürür, bu yorum doğrudur.",
 "Büyük ateş aynı sürede daha çok ısı verir; su daha hızlı kaynayarak buharlaşır, bu yorum doğrudur.",
 "Saf su kaynarken sıcaklığı sabit kalır; bu yorum doğrudur."],
"Fotoğrafta 2. tencerenin altındaki ateş büyük olduğu hâlde iki termometredeki kırmızı sıvı aynı yüksekliktedir; iki tenceredeki suyun sıcaklığı eşittir. Kaynama sırasında suyun sıcaklığı sabit kalır, ateşi açmak yalnız kaynamayı hızlandırır, yani suyun daha çabuk buharlaşmasını sağlar. Bu yüzden 'daha yüksek sıcaklıkta kaynar' yorumu yanlıştır; makarnanın pişme sıcaklığı da değişmez.","P31")
# 32
q("hata_bulma","uzun şıklı","zor",
"Mustafa, deney raporuna şu dört cümleyi yazıyor:\n(1) 100 g buzu −10 °C'den başlayarak ısıttım.\n(2) Sıcaklık 0 °C'ye ulaşınca 5 dakika boyunca değişmedi.\n(3) Bu sürede buz ısı almadığı için sıcaklığı sabit kaldı.\n(4) Buz tamamen eridikten sonra sıcaklık yeniden yükseldi.\n\n**Mustafa'nın raporundaki hatalı cümle ve doğrusu hangi seçenekte verilmiştir?**",
["(3); buz bu sürede ısı almıştır, ancak aldığı ısı erimede kullanılmıştır.",
 "(2); buz 0 °C'ye ulaştıktan sonra sıcaklığı yükselmeye devam etmelidir.",
 "(4); buz eridikten sonra suyun sıcaklığı sabit kalmalıdır.",
 "(1); ısınma grafiği için buz mutlaka 0 °C'den başlatılmalıdır."],
[None,"Saf bir madde erirken sıcaklığı sabit kalır; (2) numaralı cümle doğru bir gözlemdir.",
 "Erime bitince su ısı almaya devam eder ve sıcaklığı yükselir; (4) doğrudur.",
 "Başlangıç sıcaklığı 0 °C'nin altında da olabilir; bu durumda grafiğe katının ısındığı bir bölüm eklenir."],
"Raporda (1), (2) ve (4) numaralı cümleler doğru gözlemlerdir. (3) numaralı cümle yaygın bir yanılgıyı içerir: ısıtıcı çalıştığı sürece buz ısı alır; erime sırasında aldığı ısı sıcaklığını artırmak yerine buzun suya dönüşmesinde kullanılır. B seçeneği, saf maddelerin hâl değiştirirken sıcaklığının sabit kaldığını bilmeyen öğrencinin seçeceği çeldiricidir.")
# 33
q("deney_tasarimi","öncüllü","orta",
"Deniz, buzun kütlesinin ısınma grafiğindeki yatay bölümün süresine etkisini araştıracak. Farklı kütlelerde buzları ayrı ayrı ısıtıp grafiklerini çizecek.\n\nI. Isıtıcının gücü\nII. Buzun kütlesi\nIII. Buzun konduğu kabın türü ve büyüklüğü\n\n**Deniz'in deney boyunca sabit tutması gereken değişkenler hangileridir?**",
ONC,["III de sabit tutulmalıdır; farklı kaplar ısıyı farklı biçimde iletirse süre farkı kütleye bağlanamaz.",
 "II, Deniz'in değiştireceği bağımsız değişkendir; sabit tutulursa araştırma yapılamaz.",None,
 "II bağımsız değişkendir; ısıtıcının gücü ise sabit tutulmazsa süre farkı kütleden mi ısıtıcıdan mı anlaşılmaz."],
"Deniz'in araştırmasında bağımsız değişken buzun kütlesi (II), bağımlı değişken yatay bölümün süresidir. Süreyi kütle dışında etkileyebilecek ısıtıcının gücü (I) ve kabın türü ile büyüklüğü (III) bütün denemelerde aynı tutulmalıdır. 'Yalnız I' seçeneği en güçlü çeldiricidir; kabın da ısı alışverişini etkileyebileceği çoğu zaman gözden kaçırılır.",sira=True,dogru="I ve III")
# 34
CIZ["P34"]=tablo(["Madde","Isıtma başındaki hâli","Yatay bölümün sıcaklığı (°C)"],[["K","katı","45"],["L","sıvı","70"],["M","katı","70"],["N","katı","95"]],gen=(5.0,1.9))
q("karar","tablolu","zor",
"Bir elektronik mühendisi, cihazın içi 70 °C'ye ulaşınca eriyerek bir güvenlik devresini açacak saf bir madde arıyor. Dört maddeyi oda sıcaklığından başlayarak ayrı ayrı ısıtıyor ve ısınma grafiklerinden çıkardığı bilgileri tabloya yazıyor.\n\n**Tablodaki bilgilere göre mühendisin seçmesi gereken madde hangisidir?**",
["M","L","K","N"],
[None,"L'nin yatay bölümü de 70 °C'dedir; ama L ısıtmaya sıvı olarak başladığı için bu yatay bölüm kaynamayı gösterir, erimeyi değil.",
 "K 45 °C'de erir; cihaz henüz 70 °C'ye ulaşmadan devre açılır.",
 "N 95 °C'de erir; 70 °C'de hâlâ katı olduğu için devre zamanında açılmaz."],
"Mühendisin aradığı madde katı olmalı ve 70 °C'de erimelidir. Tabloda 70 °C'de yatay bölüm veren iki madde vardır: L ve M. L ısıtmaya sıvı olarak başladığından yatay bölümü kaynamayı gösterir; M ise katı olarak başlamıştır ve yatay bölümü erime noktasıdır. Bu nedenle M seçilmelidir; L, yatay bölümün her zaman erime olduğunu düşünen öğrenciyi yanıltan güçlü bir çeldiricidir.","P34")
# 35

CIZ["P71"]=tablo(["Zaman (dk)","Sıcaklık (°C)"],[["0","20"],["3","50"],["6","80"],["9","?"],["12","80"],["15","100"]],gen=(3.4,2.6))
q("veri_grafik","tablolu","kolay",
"Gökçe, saf bir katıyı sabit güçteki ısıtıcıyla ısıtıp sıcaklığını üç dakikada bir tabloya yazıyor. Kapı çalınca 9. dakikadaki ölçümü kaçırıyor; döndüğünde kapta hâlâ katı parçalar olduğunu görüyor.\n\n**Gökçe'nin kaçırdığı ölçüm kaç °C olmalıdır?**",
["65","80","90","110"],
["50 °C ile 80 °C'nin ortası alınmıştır; ısıtılan maddenin sıcaklığı bu aralıkta geriye düşmez.",None,
 "80 °C ile 100 °C'nin ortası alınmıştır; oysa 12. dakikada sıcaklık yeniden 80 °C okunmuştur.",
 "İlk dakikalardaki 30 °C'lik artışın sürdüğü düşünülmüştür; hâl değişimi sırasında sıcaklık artmaz."],
"Sıcaklık 6. ve 12. dakikalarda 80 °C'dir ve ısıtıcı hiç kapatılmamıştır. Isı aldığı hâlde sıcaklığı değişmeyen saf madde erimektedir; kapta katı parçaların kalması da bunu destekler. Erime sürdükçe sıcaklık sabit kaldığından 9. dakikadaki değer de 80 °C olmalıdır.","P71",sira=True,dogru="80",kurgu="KG6",islev="Öğrenci ölçülen sıcaklık değerleri bilgisini yalnız görselden alır.")
# 36
def _p36(ax):
    xt=[0,1,2,5,6,10,12]; T_=[-10,0,0,0,0,40,60]; i=list(range(len(xt)))
    ax.plot(i,T_,"-o",color=RENK[0],lw=2.2,ms=4.5)
    ax.set_xticks(i); ax.set_xticklabels([str(t) for t in xt],fontsize=9); ax.set_yticks(range(-20,71,10)); ax.set_ylim(-20,70); ax.set_xlim(0,6)
    ax.set_yticklabels([str(t) for t in range(-20,71,10)],fontsize=9)
    ax.set_xlabel("Zaman (dk)",fontsize=9.5); ax.set_ylabel("Sıcaklık (°C)",fontsize=9.5); ax.grid(alpha=.35); ax.axhline(0,c="#555",lw=.8)
    ax.spines[["top","right"]].set_visible(False)
CIZ["P36"]=(_p36,(5.0,3.1))
q("hata_bulma","grafikli","zor",
"Defne, buzu ısıtırken sıcaklığı 0, 1, 2, 5, 6, 10 ve 12. dakikalarda ölçüyor ve verilerini grafik kâğıdına aktarıyor. Öğretmeni, grafiğin erimenin süresini ve suyun ısınma hızını yanlış gösterdiğini söylüyor.\n\n**Defne'nin çizdiği grafikteki hata nedir?**",
["Yatay eksendeki zaman değerleri eşit aralıklarla yerleştirilmemiştir.",
 "Sıcaklık değerleri yatay eksende gösterilmelidir.",
 "Grafikte yatay bölüm bulunmamalıdır.",
 "Ölçüm noktaları çizgiyle birleştirilmemelidir."],
[None,"Eksenlerin yeri değil ölçeği hatalıdır; zamanın yatay, sıcaklığın dikey eksende olması doğrudur.",
 "Buz erirken sıcaklık 0 °C'de sabit kalır; grafikte yatay bölüm bulunmalıdır.",
 "Isınma grafiğinde noktalar birleştirilerek sıcaklığın zamanla değişimi gösterilir; bu bir hata değildir."],
"Grafiğin yatay ekseninde 0, 1, 2, 5, 6, 10 ve 12 değerleri aralarındaki farklara bakılmadan eşit uzaklıklara yazılmıştır. Örneğin 1 ile 2 arası 1 dakika, 6 ile 10 arası 4 dakika olduğu hâlde ikisi aynı uzunlukta gösterilmiştir; bu yüzden erimenin süresi ve suyun ısınma hızı olduğundan farklı görünür. Eksen üzerinde eşit uzaklıklar eşit zaman aralıklarını göstermelidir. D seçeneği, noktaları birleştirmenin hatalı olduğunu sanan öğrencinin seçeceği çeldiricidir.","P36")
# 37
GEM["P37"]=("""Two panels side by side, school laboratory, side view. In each panel an identical glass beaker of hot water (water bath) sits on an identical electric hot plate, and an identical glass test tube held by a clamp is dipped in the water; each tube has a thin glass thermometer standing inside the naphthalene (no readable numbers). Panel 1: the test tube contains only a SMALL amount of naphthalene (filling about one fifth of the tube), and it is ALL clear transparent liquid, no crystals left. Panel 2: the test tube contains about THREE TIMES as much naphthalene (filling about three fifths of the tube); its lower half is still white solid crystals and its upper part is clear liquid, so solid and liquid are together. Same water level and same tiny bubbles in both water baths. No people, no text, no numbers.""",["1","2"])
q("neden_sonuc","görselli","zor",
"Bir fen öğretmeni, aynı başlangıç sıcaklığındaki farklı miktarlarda katı naftalin içeren iki tüpü özdeş su banyolarına aynı anda koyuyor. Naftalinin 80 °C'de eridiğini hatırlatıyor ve bir süre sonra tüplerin fotoğrafını çekiyor.\n\n**Fotoğrafın çekildiği anda tüplerdeki termometrelerle ilgili hangisi beklenir?**",
["1. tüpteki termometre, 2. tüptekinden daha yüksek bir değer gösterir.",
 "2. tüpteki termometre, 1. tüptekinden daha yüksek bir değer gösterir.",
 "İki termometre de 80 °C'nin altında bir değer gösterir.",
 "Tüpler aynı anda ısıtılmaya başlandığı için iki termometre aynı değeri gösterir."],
[None,"Çok miktardaki naftalin hâlâ erimektedir; sıcaklığı 80 °C'de kalır, erimesi biten tüpü geçemez.",
 "2. tüpte katı ve sıvı bir arada olduğundan sıcaklık 80 °C'dir; 1. tüp ise erimesini bitirmiştir.",
 "Isıtma aynı anda başlasa da miktarlar farklıdır; az olan naftalin daha önce erir ve ısınmayı sürdürür."],
"Fotoğrafta 1. tüpteki az miktardaki naftalin tamamen erimiş, 2. tüpteki çok miktardaki naftalinin ise bir kısmı hâlâ katıdır. 2. tüpte erime sürdüğü için sıcaklık 80 °C'de sabittir. 1. tüpte erime bitmiştir ve sıvı naftalin ısınmayı sürdürdüğünden sıcaklığı 80 °C'nin üzerine çıkmıştır. D seçeneği, aynı anda başlayan ısıtmanın her durumda aynı sonucu vereceğini düşünen öğrencinin seçeceği çeldiricidir.","P37")
# 38
CIZ["P38"]=gr([([0,2,6,10],[20,50,50,90])],list(range(0,11,1)),list(range(0,101,10)),gen=(5.0,3.0))
q("varsayim","grafikli","zor",
"Bir malzeme laboratuvarında 20 °C'deki 40 g saf X katısı ısıtılıyor ve ısınma grafiği çiziliyor. Teknisyen, aynı deneyi aynı ısıtıcıyla 80 g X katısı için de yapmayı planlıyor.\n\n**Deney 80 g X katısıyla yapılsaydı grafikte nasıl bir değişiklik olurdu?**",
["50 °C'ye daha geç ulaşılır; yatay bölüm yine 50 °C'de olur ve daha uzun sürer.",
 "50 °C'ye aynı sürede ulaşılır; yatay bölüm yine 50 °C'de olur ve daha uzun sürer.",
 "50 °C'ye daha geç ulaşılır; yatay bölüm daha yüksek bir sıcaklıkta olur.",
 "50 °C'ye daha erken ulaşılır; yatay bölüm daha kısa sürer."],
[None,"Kütle artınca katıyı 50 °C'ye kadar ısıtmak için de daha çok ısı gerekir; aynı ısıtıcıyla bu daha uzun sürer.",
 "Kütle erime noktasını değiştirmez; X her durumda 50 °C'de erir.",
 "Daha büyük kütle aynı ısıtıcıyla daha yavaş ısınır ve erimesi için daha çok ısı gerekir; süreler kısalmaz, uzar."],
"Grafikte 40 g X 2. dakikada 50 °C'ye ulaşmış ve 4 dakika erimiştir. Kütle iki katına çıkınca hem katıyı 50 °C'ye kadar ısıtmak hem de eritmek için daha çok ısı gerekir; ısıtıcı aynı olduğundan bu ısılar daha uzun sürede verilir. Erime noktası ise maddenin cinsine bağlıdır, kütleyle değişmez. B seçeneği en güçlü çeldiricidir: kütlenin yalnız erime süresini etkilediği, ısınma süresini etkilemediği sanılır.","P38")
# 39
CIZ["P39"]=tablo(["Zaman (dk)","Sıcaklık (°C)","Kaptaki görünüm"],[["0","−6","yalnız buz"],["2","0","buz + su"],["4","0","buz + su"],["6","0","buz + su"],["8","5","yalnız su"],["10","12","yalnız su"]],gen=(4.6,2.6))
q("deney_yorumlama","tablolu","kolay",
"Bir ortaokulun bilim fuarında Hira, kaptaki buzu ısıtırken hem termometreyi okuyor hem de kabın içinde ne gördüğünü not ediyor.\n\n**Hira'nın gözlem tablosuna göre buzun erime noktası ve erimenin gerçekleştiği aralık hangisidir?**",
["0 °C; yaklaşık 2. ile 8. dakikalar arası","−6 °C; 0. ile 2. dakikalar arası","5 °C; 6. ile 8. dakikalar arası","0 °C; 0. ile 10. dakikalar arası"],
[None,"−6 °C buzun başlangıç sıcaklığıdır; bu sırada kapta yalnız buz vardır, erime başlamamıştır.",
 "8. dakikada kapta yalnız su vardır ve sıcaklık 5 °C'ye çıkmıştır; erime bitmiştir.",
 "0. ve 10. dakikalarda kapta tek hâl vardır; erime bütün süre boyunca sürmemiştir."],
"Tabloda 2, 4 ve 6. dakikalarda kapta buz ve su bir arada görülmüş ve sıcaklık 0 °C'de kalmıştır; buzun erime noktası 0 °C'dir. 8. dakikada kapta yalnız su vardır, yani erime 6. ile 8. dakikalar arasında bir anda bitmiştir; erime yaklaşık 2. ile 8. dakikalar arasında gerçekleşmiştir. D seçeneği, tüm deneyi erime sanan ve görünüm sütununu dikkate almayan öğrencinin seçeceği çeldiricidir.","P39")
# 40
CIZ["P40"]=gr([([0,4,10,14],[50,0,0,-10])],list(range(0,15,1)),list(range(-20,61,10)),gen=(5.2,3.0))
q("gorus_degerlendirme","grafikli","zor",
"Bir dondurucuya konulan 50 °C'deki saf suyun soğuma grafiği çiziliyor. Grafiği inceleyen öğrenciler şu yorumları yapıyor:\nPelin: \"4. ile 10. dakikalar arasında kaptaki suyun tamamı buz hâlindedir.\"\nTuna: \"10. dakikadan sonra buz çevresine ısı vermeye devam etmiştir.\"\nArda: \"Bu buz yeniden ısıtılırsa ısınma grafiğinde 0 °C'de bir yatay bölüm oluşur.\"\n\n**Soğuma grafiğine göre hangi öğrencilerin yorumları doğrudur?**",
["Tuna ve Arda","Yalnız Tuna","Pelin ve Arda","Pelin, Tuna ve Arda"],
[None,"Arda'nın yorumu da doğrudur; donma noktası 0 °C olan su, ısıtılınca aynı sıcaklıkta erir.",
 "Pelin'in yorumu yanlıştır; yatay bölüm boyunca su donmaktadır, su ve buz bir aradadır.",
 "Pelin'in yorumu yanlıştır; suyun tamamı ancak 10. dakikada donmuş olur."],
"Grafikte 4. ile 10. dakikalar arasındaki yatay bölüm donmayı gösterir; bu sırada su ve buz bir aradadır (Pelin yanlış). 10. dakikadan sonra sıcaklık düşmeye devam ettiğine göre buz çevresine ısı vermektedir (Tuna doğru). Saf suyun donma noktası erime noktasına eşittir; bu buz ısıtılırsa 0 °C'de erir ve grafikte bu sıcaklıkta yatay bölüm oluşur (Arda doğru).","P40")
# 41
CIZ["P41"]=tanecikler(["sivi","kati","sivi_gaz","gaz","kati_sivi"],["K","L","M","N","P"],gen=(6.2,2.0))
q("surec_siralama","görselli","orta",
"Bir bilim merkezindeki animasyonda, kapalı bir kaptaki su buharı soğutulup tamamen buz oluncaya kadar kaptaki tanecikler beş ayrı karede gösteriliyor. Kareler karışık sırayla verilmiştir.\n\n**Soğuma sırasında modellerin görüldüğü sıra hangi seçenekte doğru verilmiştir?**",
["N, M, K, P, L","N, K, M, P, L","N, M, P, K, L","L, P, K, M, N"],
[None,"Gazdan sonra doğrudan yalnız sıvı gelmez; önce yoğuşma sırasında sıvı ve gaz bir arada (M) bulunur.",
 "Donma (P) yalnız sıvı hâlindeki suyun soğumasından sonra gelir; P ile K'nin yeri karışmıştır.",
 "Bu sıra buzun ısıtılmasına aittir; soğuma gaz hâlinden başlar."],
"Soğuma gaz hâlinden başlar: önce yalnız gaz (N), sonra yoğuşma sırasında sıvı ve gaz bir arada (M), ardından yalnız sıvı (K), donma sırasında katı ve sıvı bir arada (P) ve en son yalnız katı (L) görülür. D seçeneği ısıtma sırasını verir; soğumanın gazdan katıya doğru ilerlediğini gözden kaçıran öğrenci bu seçeneği işaretler.","P41")
# 42
CIZ["P42"]=tablo(["Madde","Erime noktası (°C)","Kaynama noktası (°C)"],[["Etil alkol","−114","78"],["Su","0","100"],["Naftalin","80","218"],["Cıva","−39","357"]],gen=(4.8,2.0))
q("karsilastirma","tablolu","zor",
"Bir kimya öğretmeni, deniz seviyesindeki erime ve kaynama noktalarını verdiği dört saf maddenin her birini 25 °C'den 90 °C'ye kadar ısıtmayı planlıyor.\n\n**Bu maddelerden hangilerinin ısınma grafiğinde yatay bölüm görülür?**",
["Etil alkol ve naftalin","Su ve naftalin","Yalnız naftalin","Etil alkol, su ve cıva"],
[None,"Su 25 °C'de sıvıdır ve 100 °C'de kaynar; 90 °C'ye kadar hâl değiştirmez.",
 "Etil alkol de bu aralıkta kaynar; 78 °C, 25 °C ile 90 °C arasındadır.",
 "Su ve cıva 25 °C ile 90 °C arasında hâl değiştirmez; yalnız etil alkol bu gruptan kaynar."],
"Yatay bölüm, erime ya da kaynama noktası 25 °C ile 90 °C arasında kalan maddelerde görülür. Tabloda etil alkolün kaynama noktası (78 °C) ve naftalinin erime noktası (80 °C) bu aralıktadır. Su 100 °C'de kaynadığı, cıva 357 °C'de kaynadığı için bu aralıkta yalnız ısınırlar. B seçeneği, suyu kaynama ile ilişkilendirip tablodaki kaynama noktasını kontrol etmeyen öğrencinin seçeceği çeldiricidir.","P42")
# 43
q("deney_yorumlama","bağlam","kolay",
"Bir araştırma istasyonunda, saf olduğu bilinen gümüş renkli bir sıvı çok soğuk bir ortamda soğutuluyor. Ölçümlerde sıvının sıcaklığının 6 dakika boyunca −39 °C'de sabit kaldığı, sonra yeniden düşmeye başladığı görülüyor.\n\n**Bu ölçümden yapılabilecek en uygun çıkarım hangisidir?**",
["Maddenin donma noktası −39 °C'dir; madde ısıtılırsa da bu sıcaklıkta erir.",
 "Madde −39 °C'de kaynamaktadır; bu sırada gaz hâline geçer.",
 "Sıcaklık sabit kaldığı için madde bu 6 dakikada ısı vermemiştir.",
 "Madde −39 °C'nin altına hiçbir koşulda soğumaz."],
[None,"Sıvı soğutulurken sıcaklığın sabit kalması donmayı gösterir; kaynama ısıtma sırasında olur.",
 "Donan madde çevresine ısı verir; sabit sıcaklık ısı alışverişinin durduğunu göstermez.",
 "Ölçümlerde sıcaklık 6 dakika sonra yeniden düşmüştür; madde donduktan sonra soğumaya devam eder."],
"Soğutulan saf bir sıvının sıcaklığı bir süre sabit kalıyorsa sıvı o sıcaklıkta donmaktadır; maddenin donma noktası −39 °C'dir. Saf maddelerin donma ve erime noktaları aynı olduğundan bu madde ısıtıldığında da −39 °C'de erir. C seçeneği, yatay bölümde ısı alışverişinin olmadığını düşünen öğrencinin seçeceği çeldiricidir.")
# 44
CIZ["P44"]=kartgr([("1 ısıtıcı",[([0,1,7,9],[-10,0,0,10])]),("2 ısıtıcı",[([0,.5,3.5,4.5],[-10,0,0,10])]),("3 ısıtıcı",[([0,.33,2.33,3],[-10,0,0,10])])],
                  list(range(0,10,1)),list(range(-10,21,5)),gen=(6.6,2.8))
q("hipotez_sinama","görselli","zor",
"Sena, \"Buzun erimesi için gereken ısı, kullanılan ısıtıcının gücüne bağlıdır.\" hipotezini sınamak istiyor. Eşit kütlede üç buz parçasını 1, 2 ve 3 özdeş ısıtıcıyla ayrı ayrı ısıtıp grafikleri aynı ölçekle çiziyor.\n\n**Sena'nın kartlarındaki grafikler bu hipotez için ne gösterir?**",
["Hipotezi çürütür; her deneyde ısıtıcı sayısı ile erime süresinin çarpımı aynıdır, yani buz hep aynı miktarda ısıyla erimiştir.",
 "Hipotezi destekler; ısıtıcı sayısı arttıkça buz daha kısa sürede erimiştir.",
 "Hipotezi destekler; ısıtıcı sayısı arttıkça erime daha yüksek sıcaklıkta gerçekleşmiştir.",
 "Hipotezi sınayamaz; deneylerde buzun erime noktası ölçülmemiştir."],
[None,"Erime süresinin kısalması ısıtıcının daha hızlı ısı verdiğini gösterir; gereken toplam ısının değiştiğini göstermez.",
 "Üç grafikte de yatay bölüm 0 °C'dedir; erime sıcaklığı değişmemiştir.",
 "Grafiklerde yatay bölüm açıkça 0 °C'de görülmektedir; erime noktası okunabilir."],
"Grafiklerde erime 1 ısıtıcıyla 6 dakika, 2 ısıtıcıyla 3 dakika, 3 ısıtıcıyla 2 dakika sürmüştür. Isıtıcı sayısı ile süre çarpıldığında her deneyde 6 'ısıtıcı-dakika' bulunur; buz her seferinde aynı miktarda ısı alarak erimiştir. Isıtıcının gücü yalnız bu ısının ne kadar sürede verildiğini değiştirir. B seçeneği en güçlü çeldiricidir: daha kısa süre, daha az ısı gerektiği biçiminde yanlış yorumlanır.","P44")
# 45
GEM["P45"]=("""Three panels side by side, school laboratory, side view, each showing a glass beaker with ice on an electric hot plate and a long glass thermometer (no readable numbers). Panel 1: a beaker with a few large whole ice cubes; the thermometer is held by a clamp so that its bulb TOUCHES THE HOT BOTTOM GLASS of the beaker, below the ice. Panel 2: a beaker filled with finely crushed ice; the thermometer bulb is pushed into the MIDDLE of the crushed ice, not touching the glass, and a glass stirring rod stands in the ice. Panel 3: one single big ice block filling the beaker; the thermometer simply LIES ON TOP of the block, its bulb in the air above the ice. Make the thermometer bulb position in each panel very clear. No people, no text, no numbers.""",["1","2","3"])
q("karar","görselli","kolay",
"Bir öğretmen, buzun ısınma grafiğini çizecek üç grubun kurduğu düzenekleri ölçüm başlamadan önce fotoğraflıyor ve gruplarla birlikte inceliyor.\n\n**Hangi düzeneklerle yapılan ölçümler buzun sıcaklık değişimini doğru gösterir?**",
["Yalnız 1","Yalnız 2","1 ve 2","2 ve 3"],
["1'de termometrenin haznesi ısıtıcının üzerindeki sıcak cam tabana değer; buzun değil, camın sıcaklığı okunur.",None,
 "2 uygundur ama 1'de hazne buzdan çok, ısıtıcının ısıttığı cam tabana değmektedir.",
 "2 uygundur ama 3'te hazne buzun içinde değil, havadadır; çoğunlukla havanın sıcaklığı ölçülür."],
"Termometre, sıcaklığı ölçülen maddenin içinde olmalı ve kabın sıcak tabanına değmemelidir. 2. düzenekte haznesi kırılmış buzun ortasındadır; kırılmış buz ve karıştırıcı, ısının buzun her yerine dağılmasını kolaylaştırır. 1. düzenekte hazne cama değdiği için gerçekte olduğundan yüksek değerler, 3. düzenekte ise havanın sıcaklığı okunur.","P45",sira=True,dogru="Yalnız 2",kurgu="KG8",islev="Öğrenci termometre haznesinin yeri bilgisini yalnız görselden alır.")
# 46
CIZ["P46"]=gr([([0,2,5,8],[80,40,40,10],"K"),([0,5,9,11],[80,10,10,0],"L")],list(range(0,12,1)),list(range(0,91,10)),gen=(5.2,3.0))
q("veri_grafik","grafikli","zor",
"Bir kimyager, 80 °C'deki sıvı hâlde bulunan saf K ve L maddelerini soğutarak soğuma grafiklerini çiziyor. Daha sonra bu maddeleri 30 °C'deki bir depoda uzun süre saklayacak.\n\n**Kimyager depoya girdiğinde maddeleri hangi hâllerde bulur?**",
["K katı, L sıvı","K sıvı, L katı","İkisi de katı","İkisi de sıvı"],
[None,"Donma noktaları ters yorumlanmıştır; 30 °C, L'nin donma noktasının üstünde, K'ninkinin altındadır.",
 "L'nin donması için sıcaklığın 10 °C'ye inmesi gerekir; 30 °C'de L donmaz.",
 "K 40 °C'de donmaya başlar; 30 °C'de uzun süre bekleyen K tamamen donmuştur."],
"Grafikte K'nin yatay bölümü 40 °C'de, L'ninki 10 °C'dedir; bunlar maddelerin donma (ve erime) noktalarıdır. 30 °C, K'nin donma noktasının altında olduğu için K depoda katıdır; L'nin donma noktasının üzerinde olduğu için L sıvı kalır.","P46",kurgu="KG3",islev="Öğrenci donma noktaları bilgisini yalnız görselden alır.")
# 47
CIZ["P47"]=gr([([0,2,8,10],[-20,0,0,20])],list(range(0,11,1)),list(range(-20,31,10)),gen=(5.0,3.0))
q("varsayim","grafikli","zor",
"Bir öğrenci, −20 °C'deki buzu ısıtıp ısınma grafiğini çiziyor. Ardından öğretmeni şu soruyu soruyor: \"Isıtma 5. dakikada durdurulup kap, sıcaklığı tam 0 °C olan bir ortama konsaydı ne olurdu?\"\n\n**Bu durumda kaptaki madde için ne gözlenirdi?**",
["Buz ve su bir arada kalır; sıcaklık 0 °C'de sabit kalır.",
 "Buzun tamamı erir; sıcaklık 0 °C'de kalır.",
 "Suyun tamamı donar; sıcaklık 0 °C'nin altına düşer.",
 "Kaptaki madde tamamen su olur ve sıcaklığı yükselir."],
[None,"Erimenin sürmesi için ısı alınması gerekir; 0 °C'lik ortamla 0 °C'lik kap arasında ısı alışverişi olmaz.",
 "Donma için kabın ısı vermesi gerekir; sıcaklıklar eşit olduğundan kap ısı vermez.",
 "Isı alınmadığı için erime ilerlemez; sıcaklık da yükselmez."],
"Grafikte 2. ile 8. dakikalar arasında buz erimektedir; 5. dakikada kapta buz ve su bir arada, sıcaklık 0 °C'dir. Kap sıcaklığı tam 0 °C olan bir ortama konursa kap ile ortam arasında sıcaklık farkı kalmaz ve ısı alışverişi olmaz. Ne erime ne de donma ilerler; buz ve su bir arada 0 °C'de kalır. B seçeneği, erimenin ısı alınmadan da kendiliğinden tamamlanacağını düşünen öğrencinin seçeceği çeldiricidir.","P47")
# 48
q("neden_sonuc","uzun şıklı","kolay",
"Bir laboratuvar teknisyeni, etiketi okunmayan bir şişedeki saf katının ne olduğunu anlamak için katıdan küçük bir örnek alıp ısınma grafiğini çiziyor ve grafiğin yatay bölümünün sıcaklığını kayıtlardaki değerlerle karşılaştırıyor.\n\n**Teknisyenin bu yöntemi seçmesinin nedeni aşağıdakilerden hangisidir?**",
["Saf maddelerin erime noktaları maddeye özgüdür; yatay bölümün sıcaklığı maddeyi tanıtır.",
 "Yatay bölümün süresi maddeye özgüdür; örneğin kütlesi ne olursa olsun aynı kalır.",
 "Bütün saf katılar aynı sıcaklıkta erir; yatay bölüm termometrenin doğruluğunu sınar.",
 "Isınma grafiğinin eğimi maddeyi tanıtır; yatay bölüm yalnız ölçümün bittiğini gösterir."],
[None,"Yatay bölümün süresi örneğin kütlesine ve ısıtıcının gücüne bağlıdır; maddeyi tanıtmaz.",
 "Saf katıların erime noktaları birbirinden farklıdır; bu yüzden maddeleri ayırt etmede kullanılır.",
 "Yatay bölüm ölçümün bittiğini değil, maddenin hâl değiştirdiğini gösterir."],
"Her saf maddenin belirli bir erime noktası vardır ve bu değer örneğin miktarına bağlı değildir. Isınma grafiğindeki yatay bölümün sıcaklığı erime noktasını verdiği için teknisyen bu değeri kayıtlardaki maddelerle karşılaştırarak katıyı tanıyabilir. B seçeneği, yatay bölümün süresi ile sıcaklığını karıştıran öğrencinin seçeceği çeldiricidir.")
# 49
GEM["P49"]=("""Two panels side by side, school laboratory, side view. Panel 1: a LARGE glass beaker filled to the top with crushed ice, standing directly on a large ELECTRIC HOT PLATE; a thermometer is in the middle of the ice. Panel 2: a small glass test tube containing only a SMALL amount of white naphthalene crystals (a short layer at the bottom), held by a clamp in a small beaker of water (water bath) which is heated by a small SPIRIT LAMP with a small blue flame; a thermometer is in the naphthalene. The difference in the amount of substance (large beaker of ice versus a little naphthalene) and the different heat sources (electric hot plate versus small spirit lamp) must be very clear. No people, no text, no numbers.""",["1","2"])
q("deney_tasarimi","görselli","zor",
"Mina, buzun ve naftalinin erimesi için gereken ısıyı karşılaştırmak istiyor. Fotoğraftaki iki düzeneği kuruyor, iki maddenin erime sürelerini ölçüyor ve \"Buzu eritmek, naftalini eritmekten daha çok ısı gerektirir.\" sonucuna varıyor.\n\n**Mina'nın düzeneklerindeki hangi durum bu karşılaştırmayı geçersiz kılar?**",
["Maddelerin miktarları ve ısı kaynakları farklıdır.",
 "Termometreler maddelerin içine yerleştirilmiştir.",
 "Naftalin su banyosunda ısıtılmıştır.",
 "İki maddenin erime noktaları birbirinden farklıdır."],
[None,"Termometrenin maddenin içinde olması doğru bir uygulamadır; karşılaştırmayı bozmaz.",
 "Su banyosu naftalinin güvenli ve dengeli ısınmasını sağlar; asıl sorun ısı kaynağının farklı olmasıdır.",
 "Erime noktalarının farklı olması maddelerin doğal özelliğidir; karşılaştırmayı geçersiz kılan bir düzenek hatası değildir."],
"Erime için gereken ısıyı erime süreleriyle karşılaştırabilmek için maddelerin kütleleri eşit olmalı ve özdeş ısı kaynakları kullanılmalıdır. Fotoğrafta büyük bir beher dolusu buz güçlü bir elektrikli ısıtıcıyla, az miktardaki naftalin ise küçük bir ispirto ocağıyla ısıtılmaktadır. Süre farkı maddenin cinsinden mi, miktardan mı, ısı kaynağından mı kaynaklanıyor, anlaşılamaz. C seçeneği, su banyosunu hata sanan öğrencinin seçeceği çeldiricidir.","P49")
# 50
CIZ["P50"]=gr([([0,2,6,10,16,18],[140,90,90,30,30,10])],list(range(0,19,2)),list(range(0,161,20)),gen=(5.2,3.0))
q("oncullu","öncüllü","zor",
"Bir endüstri laboratuvarında, gaz hâldeki saf W maddesi kapalı bir kapta soğutuluyor ve soğuma grafiği çiziliyor.\n\nI. W'nin kaynama noktası 90 °C'dir.\nII. 12. dakikada W'nin bir kısmı katı hâldedir.\nIII. 0. ile 18. dakikalar boyunca W çevresine ısı vermiştir.\n\n**Soğuma grafiğine göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC2,["I ve III de doğrudur; yoğuşma noktası kaynama noktasına eşittir ve madde soğurken sürekli ısı verir.",
 "II de doğrudur; 12. dakikada W 30 °C'de donmaktadır, katı ve sıvı bir aradadır.",
 "I de doğrudur; saf maddenin yoğuştuğu sıcaklık, kaynadığı sıcaklıkla aynıdır.",None],
"Grafikte 2. ile 6. dakikalar arasındaki yatay bölüm 90 °C'deki yoğuşmayı gösterir; saf bir maddenin yoğuşma noktası kaynama noktasına eşit olduğundan W 90 °C'de kaynar (I doğru). 10. ile 16. dakikalar arasında W 30 °C'de donmaktadır; 12. dakikada katı ve sıvı bir aradadır (II doğru). Soğuma grafiğinin her bölümünde madde çevresine ısı verir (III doğru). I'i yanlış bulan öğrenci, soğuma grafiğinden kaynama noktası okunamayacağını sanmaktadır.","P50",sira=True,dogru="I, II ve III")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: laboratory materials laid out neatly on a white bench, seen from slightly above. From left to right: three identical empty glass beakers; a bowl of finely crushed ice with a small scoop; an electronic balance with a blank display; three identical small electric hot plates; three identical glass thermometers; a digital stopwatch with a blank display; a glass stirring rod; a pad of square-grid graph paper and a pencil. Everything clearly separated and recognisable. No people, no text, no numbers.""",[])
o("deney_tasarimi","orta",
"Bir fen kulübü, \"Buzun kütlesi, ısınma grafiğindeki erime bölümünü nasıl etkiler?\" sorusunu araştıracak. Kulüp sorumlusu masaya fotoğraftaki malzemeleri hazırlamıştır.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Buzun kütlesi arttıkça, özdeş ısıtıcıyla ısıtılan buzun erime süresi (grafikteki yatay bölümün uzunluğu) artar; erime sıcaklığı ise değişmez.",2,
  "Kütle ile erime süresi arasındaki ilişkinin yönünü doğru yazıp ısıtıcıların özdeş olacağını ya da sıcaklığın değişmeyeceğini belirtmeyen cevap 1 puan; yalnız \"kütle erimeyi etkiler\" diyen cevap 0 puan."),
 ("Fotoğraftaki malzemeleri kullanarak deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: buzun kütlesi (teraziyle ölçülen farklı kütleler, ör. 50, 100, 150 g). Bağımlı: yatay bölümün süresi (kronometreyle) ve sıcaklığı (termometreyle). Kontrol: özdeş ısıtıcılar, özdeş beherler, buzun başlangıç sıcaklığı ve kırılmış hâli, ölçüm aralığı.",3,
  "Bağımsız değişkeni kütle olarak veren 1 puan; bağımlı değişkeni erime süresi ya da yatay bölüm olarak veren 1 puan; kontrol değişkenleri arasında en az özdeş ısıtıcıyı yazan 1 puan alır. Kontrol olarak yalnız \"buz\" yazana son puan verilmez."),
 ("Deneyin adımlarını sırasıyla yazınız.","1) Teraziyle üç farklı kütlede kırılmış buzu ölçüp özdeş beherlere koymak. 2) Termometreleri buzların ortasına yerleştirmek. 3) Özdeş ısıtıcıları ve kronometreyi aynı anda başlatmak. 4) Her dakika sıcaklıkları okuyup tabloya yazmak, ara ara karıştırmak. 5) Her buz için grafik çizip yatay bölümlerin süresini ve sıcaklığını karşılaştırmak.",3,
  "Kütlenin ölçülmesi, eşit aralıklı sıcaklık ölçümü ve grafiklerin karşılaştırılması adımlarını içeren ama özdeş ısıtıcı kullanımını ya da termometrenin buzun içine konmasını belirtmeyen cevap 2 puan; yalnız \"buzları ısıtıp ölçerim\" düzeyinde kalan cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=tablo(["Zaman (dk)","0","2","4","6","8","10","12","14"],[["Sıcaklık (°C)","30","55","80","80","80","80","95","110"]],gen=(6.0,1.0))
o("veri_grafik","orta",
"Bir öğrenci, katı hâldeki saf naftalini su banyosu yerine yağ banyosunda ısıtıyor ve iki dakikada bir ölçtüğü sıcaklıkları tabloya yazıyor.",
[("Tablodaki verilerle çizilecek ısınma grafiğinin eksenlerine hangi nicelikler yazılmalıdır? Grafiğin genel biçimini tarif ediniz.","Yatay eksene zaman (dk), dikey eksene sıcaklık (°C) yazılır. Grafik 0-4. dakikalarda 30 °C'den 80 °C'ye yükselir, 4-10. dakikalarda 80 °C'de yatay kalır, 10. dakikadan sonra yeniden yükselir.",2,
  "Eksenleri doğru yazıp grafiğin biçiminde yatay bölümü belirtmeyen cevap 1 puan; grafiği doğru tarif edip eksenleri ters yazan cevap 1 puan."),
 ("Naftalinin erime noktası kaç °C'dir? Tablodan hangi veriyle belirlediğinizi açıklayınız.","80 °C; 4, 6, 8 ve 10. dakikalarda sıcaklık 80 °C'de sabit kalmıştır, saf madde erirken sıcaklığı değişmez.",2,
  "80 °C cevabını gerekçesiz veren cevap 1 puan."),
 ("7. ve 13. dakikalarda tüpteki naftalinin hâli nedir? Gerekçesiyle yazınız.","7. dakikada katı ve sıvı bir aradadır, çünkü sıcaklık 80 °C'de sabittir ve erime sürmektedir. 13. dakikada yalnız sıvıdır, çünkü erime bitmiş, sıcaklık yeniden yükselmeye başlamıştır.",3,
  "İki hâli de doğru yazıp gerekçelerden yalnız birini veren cevap 2 puan; hâllerden yalnız birini gerekçesiyle doğru veren cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=gr([([0,2,7,11,15,17],[130,100,100,0,0,-20])],list(range(0,19,2)),list(range(-20,141,20)),
              bolge=[(1.7,118,"I"),(4.5,103,"II"),(9.9,53,"III"),(13,3,"IV"),(17.2,-6,"V")],gen=(5.4,3.2))
o("veri_grafik","zor",
"Deniz seviyesinde 130 °C'deki su buharı soğutularak buz elde ediliyor. Soğuma grafiği beş bölgeye ayrılmıştır.",
[("Grafikteki yatay bölgelerde hangi hâl değişimleri gerçekleşir? Her birinin sıcaklığını yazınız.","II. bölgede 100 °C'de yoğuşma, IV. bölgede 0 °C'de donma gerçekleşir.",2,
  "İki hâl değişimini doğru adlandırıp sıcaklıkları yazmayan ya da yalnız birini sıcaklığıyla doğru veren cevap 1 puan."),
 ("III. bölgede suyun hangi hâlde olduğunu ve çevresiyle nasıl ısı alışverişi yaptığını yazınız.","III. bölgede su yalnız sıvı hâldedir; çevresine ısı verir ve sıcaklığı 100 °C'den 0 °C'ye düşer.",2,
  "Hâli doğru yazıp ısı alışverişinin yönünü belirtmeyen ya da \"ısı alır\" diyen cevap 1 puan."),
 ("Bir öğrenci \"IV. bölgede sıcaklık değişmediğine göre su bu sırada ısı vermez.\" diyor. Bu görüşü grafiğe dayanarak değerlendiriniz.","Görüş yanlıştır. IV. bölgede su donmaktadır ve donma sırasında çevresine ısı vermeye devam eder; verilen ısı hâl değişiminden kaynaklandığı için sıcaklık 0 °C'de sabit kalır. Donma bitince (15. dakikadan sonra) sıcaklık düşmeyi sürdürür.",3,
  "Görüşün yanlış olduğunu söyleyip donma sırasında ısı verildiğini açıklayan ama sıcaklığın neden sabit kaldığını ilişkilendirmeyen cevap 2 puan; yalnız \"yanlıştır\" diyen cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=gr([([0,2,5,8],[20,40,40,70],"K"),([0,4,10,13],[20,40,40,70],"L"),([0,5,9,11],[20,90,90,110],"M")],list(range(0,15,1)),list(range(0,121,20)),gen=(5.4,3.2))
o("karsilastirma","zor",
"Bir malzeme laboratuvarında 20 °C'deki K, L ve M katıları özdeş ısıtıcılarla ayrı ayrı ısıtılıyor ve ısınma grafikleri aynı kâğıda çiziliyor. K ile L'nin kütleleri farklıdır.",
[("K ile L aynı madde olabilir mi? Grafikten iki gerekçe yazınız.","Olabilir. İkisinin de yatay bölümü aynı sıcaklıkta (40 °C) oluşmuştur; ayrıca L'nin hem 40 °C'ye ulaşması hem de erimesi K'ninkinin iki katı sürmüştür, bu da aynı maddenin iki kat kütlesinden beklenen durumdur.",2,
  "\"Olabilir\" deyip yalnız yatay bölümlerin aynı sıcaklıkta olmasını gerekçe gösteren, sürelerdeki düzenli farktan söz etmeyen cevap 1 puan."),
 ("K ve L'den hangisinin kütlesi daha büyüktür? Açıklayınız.","L'nin kütlesi daha büyüktür; özdeş ısıtıcılarla L'nin erimesi 6 dakika, K'ninki 3 dakika sürmüştür. Aynı maddenin kütlesi büyüdükçe erimesi için gereken ısı ve süre artar.",2,
  "L'yi seçip erime süreleri ile kütle arasındaki ilişkiyi kurmayan cevap 1 puan."),
 ("M'nin K ve L'den farklı bir madde olduğunu gösteren veri nedir? M'nin 10. dakikadaki hâlini de yazınız.","M'nin yatay bölümü 90 °C'dedir; erime noktası farklı olduğu için başka bir maddedir. 10. dakikada M'nin erimesi bitmiştir, M sıvı hâldedir.",3,
  "Farklı maddeyi erime noktasıyla gerekçelendirip 10. dakikadaki hâli yanlış yazan cevap 2 puan; yalnız 10. dakikadaki hâli doğru veren cevap 1 puan.")],"P54")
# O5
GEM["P55"]=("""Three panels side by side, each a close-up photograph-like view of the SAME glass beaker with a glass thermometer (no readable numbers) on an electric hot plate in a school lab, same camera angle. Panel 1: the beaker contains only clear liquid water with tiny bubbles starting to form at the bottom but NOT boiling yet, and no ice. Panel 2: the beaker contains only frosty dry ice cubes, no liquid water, frost on the glass. Panel 3: the beaker contains ice cubes floating in water, roughly half ice half water. No people, no text, no numbers.""",["1","2","3"])
o("deney_yorumlama","kolay",
"Bir öğrenci, deniz seviyesinde −15 °C'deki buzu ısıtırken üç farklı anda kabın fotoğrafını çekiyor; fotoğrafları karışık numaralandırıyor.",
[("Fotoğrafları çekim sırasına göre sıralayınız.","2, 3, 1. Önce yalnız buz (2), sonra eriyen buz ile su (3), en son yalnız su (1) görülür.",2,
  "Sıralamada bir fotoğrafın yeri yanlış olan cevap 1 puan."),
 ("Termometrenin gösterdiği değerin kesin olarak bilinebileceği fotoğrafı, sıcaklık değerini ve nedenini yazınız.","3 numaralı fotoğraf; buz ve su bir arada olduğu için buz erimektedir ve sıcaklık 0 °C'dir. Erime sırasında saf maddenin sıcaklığı sabit kalır.",2,
  "3 numaralı fotoğrafı seçip sıcaklığı yazmayan ya da gerekçesiz bırakan cevap 1 puan."),
 ("1 numaralı fotoğraftaki kap ısıtılmaya devam edilirse grafikte bir sonraki yatay bölümün kaç °C'de oluşacağını ve kapta ne gözleneceğini yazınız.","100 °C'de oluşur; su kaynar, kabın her yerinden büyük kabarcıklar çıkar ve sıvı ile buhar bir arada bulunur.",2,
  "Sıcaklığı doğru yazıp gözlemi belirtmeyen ya da kaynamayı adlandırıp sıcaklığı yazmayan cevap 1 puan.")],"P55")
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Ayşe, \"Saf bir katının erime noktası maddenin cinsine bağlıdır.\" hipotezini sınamak istiyor. Laboratuvarda buz, naftalin ve stearik asit, özdeş tüpler, termometreler, su banyosu ve özdeş ısıtıcılar bulunuyor.",
[("Ayşe'nin değiştireceği, ölçeceği ve sabit tutacağı değişkenleri yazınız.","Değiştirilen: maddenin cinsi (buz, naftalin, stearik asit). Ölçülen: yatay bölümün sıcaklığı (erime noktası). Sabit: maddelerin kütlesi, ısıtıcı, tüp ve ölçüm aralığı.",3,
  "Değiştirilen ve ölçülen değişkenleri doğru verip sabit tutulanlara en az iki doğru örnek yazmayan cevap 2 puan; yalnız değiştirilen değişkeni doğru veren cevap 1 puan."),
 ("Deneyin nasıl yapılacağını adım adım yazınız.","1) Her maddeden eşit kütlede örnek alıp özdeş tüplere koymak. 2) Termometreyi maddenin içine yerleştirmek. 3) Tüpleri su banyosunda özdeş ısıtıcılarla ısıtmak; her dakika sıcaklığı yazmak. 4) Her madde için ısınma grafiği çizip yatay bölümün sıcaklığını okumak.",3,
  "Isıtma, düzenli ölçüm ve grafikten yatay bölümü okuma adımlarını içeren ama eşit kütle ya da termometrenin maddenin içine konmasını belirtmeyen cevap 2 puan; adımlardan yalnız biri yazılmışsa 1 puan."),
 ("Hipotezin desteklenmesi için deney sonunda gözlenmesi gereken durumu yazınız.","Üç maddenin ısınma grafiğindeki yatay bölümlerin farklı sıcaklıklarda oluşması gerekir.",1,
  "Bu madde tam ya da sıfır puanlanır; yatay bölümlerin süresinden söz eden cevap 0 puandır.")])
# O7
def _p56(ax):
    ax.plot([0,2,4,6,8,10],[-10,-4,2,8,14,20],"-o",color=RENK[0],lw=2.2,ms=4.5)
    ax.set_xticks(range(0,11,2)); ax.set_yticks(range(-10,21,5)); ax.set_xlim(0,10); ax.set_ylim(-10,20)
    ax.set_xlabel("Sıcaklık (°C)",fontsize=9.5); ax.set_ylabel("Zaman (dk)",fontsize=9.5); ax.grid(alpha=.35)
    ax.spines[["top","right"]].set_visible(False)
CIZ["P56"]=(_p56,(4.8,3.0))
o("hata_bulma","orta",
"Murat, −10 °C'deki buzu ısıtırken iki dakikada bir şu ölçümleri alıyor: −10, −4, 0, 0, 6, 20 °C. Ardından grafiği aşağıdaki gibi çiziyor.",
[("Murat'ın grafiğindeki eksen hatasını yazınız.","Eksenler ters yazılmıştır; zaman yatay eksende, sıcaklık dikey eksende olmalıdır. Ayrıca eksendeki değerler ölçülen niceliklerle uyuşmamaktadır.",2,
  "Eksenlerin ters olduğunu belirtmeyen ama eksen adlarındaki uyumsuzluğu fark eden cevap 1 puan."),
 ("Ölçümlere göre Murat'ın grafiğinde eksik olan bölümü belirleyiniz ve bu bölümün neden oluşması gerektiğini açıklayınız.","0 °C'de yatay bölüm eksiktir. 4. ve 6. dakikalarda ölçülen sıcaklık 0 °C'dir; buz bu sırada erimiş ve sıcaklık sabit kalmıştır. Murat ölçümlerini değil, düzgün artan bir çizgi çizmiştir.",3,
  "Yatay bölümün eksik olduğunu belirtip 0 °C'deki ölçümlere dayanmayan cevap 2 puan; yalnız \"grafik yanlış\" diyen cevap 0 puan, yalnız ölçümlerin grafikle uyuşmadığını söyleyen cevap 1 puan."),
 ("Ölçümlere göre 8. ile 10. dakikalar arasında suyun sıcaklığının nasıl değiştiğini nedeniyle yazınız.","6 °C'den 20 °C'ye yükselmiştir; su tamamen erimiş ve sıvı hâlde ısınmaktadır.",2,
  "Değerleri doğru okuyup suyun hâlini yazmayan cevap 1 puan.")],"P56")
# O8
o("gorus_degerlendirme","orta",
"Bir fen dersinde öğrenciler deniz seviyesinde ısıtılan suyun grafiğini tartışıyor.\nKaya: \"Ocağın ateşini artırırsak su daha yüksek sıcaklıkta kaynar.\"\nLeyla: \"Daha çok su koyarsak kaynama 100 °C'de olur ama daha uzun sürer.\"\nOsman: \"Kaynama sırasında su ısı almadığı için sıcaklığı değişmez.\"",
[("Hangi öğrencinin görüşü doğrudur? Gerekçesiyle yazınız.","Leyla; saf suyun kaynama noktası kütleye bağlı değildir, ama kütle arttıkça kaynaması için gereken ısı artar ve aynı ateşle süre uzar.",2,
  "Leyla'yı seçip gerekçe yazmayan cevap 1 puan."),
 ("Kaya'nın görüşündeki yanılgıyı açıklayınız ve ateşi artırmanın gerçek etkisini yazınız.","Ateşi artırmak kaynama sıcaklığını değiştirmez; su yine 100 °C'de kaynar. Ateş arttığında aynı sürede daha çok ısı verilir; su daha çabuk kaynamaya başlar ve daha hızlı buharlaşır.",2,
  "Kaynama noktasının değişmediğini söyleyip ateşin gerçek etkisini yazmayan cevap 1 puan."),
 ("Osman'ın görüşünü düzelterek yeniden yazınız.","Kaynama sırasında su ısı almaya devam eder; aldığı ısı sıvının gaza dönüşmesinde kullanıldığı için sıcaklığı değişmez.",2,
  "Suyun ısı aldığını belirtip ısının nerede kullanıldığını yazmayan cevap 1 puan.")])
# O9
CIZ["P57"]=termometreler([(-8,"0. dk"),(0,"3. dk"),(0,"6. dk"),(0,"9. dk"),(10,"12. dk"),(20,"15. dk")],-10,30,1,10,gen=(6.0,3.4))
o("veri_grafik","kolay",
"Bir öğrenci, kar dolu bir kabı ısıtırken üç dakikada bir termometrenin fotoğrafını çekiyor. Fotoğraflardaki termometreler yan yana çizilmiştir.",
[("Termometrelerdeki değerleri zaman ve sıcaklık sütunlarından oluşan bir tabloya yazınız.","0. dk: −8 °C; 3. dk: 0 °C; 6. dk: 0 °C; 9. dk: 0 °C; 12. dk: 10 °C; 15. dk: 20 °C.",2,
  "Altı değerden en çok bir tanesi yanlış okunmuşsa 1 puan."),
 ("Karın erime noktasını ve erimenin en az hangi zaman aralığında sürdüğünü yazınız.","0 °C; erime en az 3. ile 9. dakikalar arasında sürmüştür, çünkü bu ölçümlerde sıcaklık 0 °C'de sabittir.",2,
  "Erime noktasını doğru verip zaman aralığını yanlış yazan cevap 1 puan."),
 ("Öğrenci daha kesin bir grafik için ölçümlerini nasıl değiştirmelidir? Gerekçesiyle yazınız.","Sıcaklığı daha kısa ve eşit aralıklarla (örneğin her dakika) okumalıdır; böylece erimenin tam olarak ne zaman başlayıp bittiği daha doğru belirlenir.",2,
  "Ölçüm aralığının kısaltılması gerektiğini söyleyip gerekçe yazmayan cevap 1 puan.")],"P57")
# O10
CIZ["P58"]=kartgr([("K",[([0,3,9,12],[80,52,52,30])]),("L",[([0,3,6,9,12],[80,55,47,40,30])])],list(range(0,13,3)),list(range(20,91,10)),gen=(5.6,2.9))
o("deney_yorumlama","orta",
"Bir parfüm fabrikasında iki sıvı hammaddenin saf olup olmadığı anlaşılmak isteniyor. Sıvılar soğutularak soğuma grafikleri çiziliyor.",
[("Hangi sıvının saf olduğu söylenebilir? Grafikteki bir veriyle açıklayınız.","K saftır; K'nin grafiğinde 3. ile 9. dakikalar arasında 52 °C'de bir yatay bölüm vardır, saf maddeler donarken sıcaklıkları sabit kalır.",2,
  "K'yi seçip yatay bölümün sıcaklığını ya da zaman aralığını belirtmeyen cevap 1 puan."),
 ("L'nin grafiğinin K'ninkinden farkını yazınız ve bu farkın L hakkında ne düşündürdüğünü açıklayınız.","L'nin grafiğinde yatay bölüm yoktur; sıcaklık yavaşlayarak da olsa sürekli düşmüştür. Bu, L'nin saf olmadığını, birden çok maddenin karışımı olduğunu düşündürür.",2,
  "Yatay bölümün olmadığını belirtip L'nin saf olmadığı sonucunu yazmayan cevap 1 puan."),
 ("K'nin erime noktasını nedeniyle birlikte yazınız.","52 °C'dir; saf bir maddenin donma ve erime noktaları aynı sıcaklıktır.",1,
  "Bu madde tam ya da sıfır puanlanır.")],"P58")
# O11
GEM["P59"]=("""Three panels side by side, school laboratory, side view. In each panel an identical small glass beaker of water (water bath) sits on an identical electric hot plate, and an identical glass test tube held by a clamp is dipped into the water, with a thin thermometer standing inside the tube (no readable numbers). All three tubes contain white solid crystals of the same substance at the start. Panel 1: a small amount of crystals, filling one fifth of the tube. Panel 2: twice as much, filling two fifths of the tube. Panel 3: three times as much, filling three fifths of the tube. All crystals are still fully solid. No people, no text, no numbers.""",["1","2","3"])
o("varsayim","zor",
"Bir öğretmen, 20 °C'deki naftalin kristallerini farklı miktarlarda üç tüpe koyuyor ve tüpleri özdeş su banyolarında aynı anda ısıtmaya başlıyor. Naftalinin erime noktası 80 °C'dir.",
[("Üç tüpün ısınma grafikleri aynı kâğıda çizilseydi grafiklerin hangi yönlerden aynı, hangi yönlerden farklı olacağını yazınız.","Aynı: üç grafikte de yatay bölüm 80 °C'de oluşur ve grafikler 20 °C'den başlar. Farklı: miktar arttıkça 80 °C'ye ulaşma süresi ve yatay bölümün süresi uzar; en kısa 1. tüpte, en uzun 3. tüpte olur.",3,
  "Yatay bölümün sıcaklığının aynı olduğunu ve sürelerin farklı olduğunu yazıp sıralamayı vermeyen cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
 ("1. tüpteki naftalin tamamen eridiği anda 3. tüpteki termometre yaklaşık kaç °C gösterir? Açıklayınız.","3. tüpteki naftalin 80 °C'ye henüz ulaşmamış olabilir ya da erimeye yeni başlamış olabilir; termometre en çok 80 °C gösterir, çünkü 3. tüpteki çok miktardaki naftalin daha yavaş ısınır ve erimesi daha uzun sürer.",2,
  "\"80 °C ya da altında\" sonucunu gerekçesiz veren cevap 1 puan."),
 ("Su banyosu yerine tüpler doğrudan alevde ısıtılsaydı çıkabilecek sorunu nedeniyle açıklayınız.","Tüp ve naftalin dengesiz ısınır; alev değen yerler aşırı ısınıp erime noktasının üzerine çıkar, ölçülen sıcaklık maddenin tamamını göstermez; ayrıca naftalin alev alabilir, güvenli değildir.",2,
  "Dengesiz ısınma ya da güvenlik sorunlarından yalnız birini yazan cevap 1 puan.")],"P59")
# O12 — deney tasarlatan
GEM["P60"]=("""One panel: laboratory materials on a white bench, slightly from above. From left to right: a small sealed brown glass bottle of an unknown clear liquid; a round-bottom flask; a few small white boiling chips in a dish; a lab stand with a clamp; an electric heating mantle; a glass thermometer; safety goggles; a digital stopwatch with a blank display; a pad of graph paper with a pencil. No people, no text, no labels, no numbers.""",[])
o("deney_tasarimi","zor",
"Bir laboratuvarda kaynama noktası bilinmeyen saf bir sıvının kaynama noktası belirlenecek. Teknisyen masaya fotoğraftaki malzemeleri hazırlamıştır.",
[("Kaynama noktasını ısınma grafiğinden belirlemek için deneyin adımlarını yazınız.","1) Gözlüğü takmak. 2) Sıvıyı balona koyup kaynama taşlarını eklemek. 3) Balonu ısıtıcıya oturtup kıskaçla sabitlemek, termometrenin haznesini sıvının içine yerleştirmek. 4) Isıtıcıyı ve kronometreyi başlatıp her dakika sıcaklığı yazmak. 5) Grafiği çizip yatay bölümün sıcaklığını okumak.",3,
  "Isıtma, düzenli ölçüm ve grafikten yatay bölümü okuma adımlarını içeren ama termometrenin yerini ya da güvenlik önlemini belirtmeyen cevap 2 puan; yalnız \"ısıtıp ölçerim\" düzeyinde kalan cevap 1 puan."),
 ("Grafikte kaynama noktasının nasıl tanınacağını ve kapta bu sırada ne gözleneceğini yazınız.","Sıvının sıcaklığının bir süre sabit kaldığı yatay bölümün sıcaklığı kaynama noktasıdır. Bu sırada sıvının her yerinden kabarcıklar çıkar, sıvı ve buhar bir arada bulunur.",2,
  "Yatay bölümü belirtip gözlemi yazmayan cevap 1 puan."),
 ("Teknisyen deneyi daha fazla sıvıyla yinelerse kaynama noktasının değişip değişmeyeceğini nedeniyle açıklayınız.","Değişmez; kaynama noktası saf maddeye özgüdür, miktara bağlı değildir. Yalnız kaynamanın başlaması ve sürmesi daha uzun zaman alır.",2,
  "\"Değişmez\" deyip gerekçe yazmayan cevap 1 puan.")],"P60")
# O13
def _p61(ax):
    ax.plot([50,100,150,200],[3,6,9,12],"-o",color=RENK[1],lw=2.2,ms=5)
    ax.set_xticks([0,50,100,150,200,250]); ax.set_yticks(range(0,19,3)); ax.set_xlim(0,250); ax.set_ylim(0,18)
    ax.set_xlabel("Buzun kütlesi (g)",fontsize=9.5); ax.set_ylabel("Yatay bölümün süresi (dk)",fontsize=9.5); ax.grid(alpha=.35)
    ax.spines[["top","right"]].set_visible(False)
CIZ["P61"]=(_p61,(4.8,3.0))
o("veri_grafik","orta",
"Bir grup, 0 °C'deki farklı kütlelerde buzları aynı ısıtıcıyla ayrı ayrı eritiyor ve ısınma grafiklerindeki yatay bölümün süresini ölçüp bu grafiği çiziyor.",
[("Grafikten buzun kütlesi ile yatay bölümün süresi arasındaki ilişkiyi yazınız.","Buzun kütlesi arttıkça yatay bölümün süresi aynı oranda artar; kütle iki katına çıkınca süre de iki katına çıkar (50 g'da 3 dk, 100 g'da 6 dk).",2,
  "İlişkinin yönünü doğru yazıp grafikten bir veriyle desteklemeyen cevap 1 puan."),
 ("250 g buz aynı ısıtıcıyla eritilirse yatay bölümün yaklaşık kaç dakika süreceğini ve hangi sıcaklıkta oluşacağını yazınız.","Yaklaşık 15 dakika sürmesi beklenir; yatay bölüm yine 0 °C'de oluşur.",2,
  "Süreyi doğru tahmin edip sıcaklığı yazmayan ya da sıcaklığı doğru yazıp süreyi yanlış tahmin eden cevap 1 puan."),
 ("Bu deneyde yatay bölümün süresinin, buzun aldığı ısı hakkında ne gösterdiğini açıklayınız.","Isıtıcı aynı olduğundan süre, buzun erimesi için aldığı ısıyı gösterir; kütle arttıkça erime için gereken ısı da artar.",2,
  "Sürenin ısıyla ilişkili olduğunu söyleyip kütle ile ilişkilendirmeyen cevap 1 puan.")],"P61")
# O14
o("varsayim","zor",
"Sera su deposunu buzdan kurtarmaya çalışan Yiğit, işi önce küçük bir denemeyle planlıyor. −10 °C'deki buzu tek ısıtıcıyla ısıtınca buz 1 dakikada 0 °C'ye ulaşıyor, erime 16 dakika sürüyor, oluşan su da 4 dakikada 20 °C'ye çıkıyor. İkinci denemede aynı miktar buzu aynı biçimde ısıtıyor; ancak buzun yarısı eridiği anda özdeş bir ısıtıcı daha açıyor.",
[("İkinci denemede erimenin toplam kaç dakika sürdüğünü hesaplayınız.","Buzun yarısı 8 dakikada erir. Kalan yarısı için de aynı miktarda ısı gerekir; iki özdeş ısıtıcı bu ısıyı 4 dakikada verir. Erime 8 + 4 = 12 dakika sürer.",2,
  "İlk yarının 8 dakikada eridiğini bulup ikinci ısıtıcının etkisini hesaba katmayan cevap 1 puan."),
 ("İki denemenin ısınma grafiklerini yatay bölümün sıcaklığı, yatay bölümün süresi ve sonraki bölümün eğimi bakımından karşılaştırınız.","İki grafikte de yatay bölüm 0 °C'dedir. İkinci denemede yatay bölüm daha kısadır (16 yerine 12 dakika). Yatay bölümden sonra su iki ısıtıcıyla ısındığı için çizgi daha diktir; 20 °C'ye 4 yerine 2 dakikada ulaşılır.",3,
  "Üç özellikten ikisini doğru karşılaştıran cevap 2 puan, yalnız birini doğru karşılaştıran cevap 1 puan."),
 ("Arkadaşı, \"Erime kısaldığına göre buz bu kez daha az ısı aldı.\" diyor. Bu görüşü değerlendiriniz.","Görüş yanlıştır. Buzun kütlesi değişmediği için erimesi için gereken ısı aynıdır; iki ısıtıcı bu ısıyı daha kısa sürede vermiştir.",2,
  "Görüşün yanlış olduğunu yazıp ısının kütleye bağlı olduğunu ya da daha hızlı verildiğini açıklamayan cevap 1 puan.")])
# O15
CIZ["P62"]=gr([([0,10,40,48],[4,0,0,4],"Buz kalıplı kutu"),([0,10,20,48],[4,13,20,25],"Buz kalıpsız kutu")],list(range(0,49,6)),list(range(-5,31,5)),
              xl="Zaman (saat)",yl="Kutunun içi (°C)",gen=(5.4,3.1))
o("karar","orta",
"Aşı taşıyan bir sağlık ekibi, sıcak bir günde iki taşıma kutusunu deniyor. Kutulardan birine donmuş buz kalıpları konuyor, diğerine konmuyor. Kutuların içindeki sıcaklık 48 saat boyunca ölçülüp grafiğe aktarılıyor.",
[("Buz kalıplı kutunun grafiğinde 10. ile 40. saatler arasında sıcaklığın sabit kalmasının nedenini açıklayınız.","Bu sürede buz kalıpları erimektedir; buz eridiği sürece kutunun içi 0 °C'de kalır, çünkü dışarıdan gelen ısı buzun erimesinde kullanılır.",2,
  "Buzun eridiğini söyleyip ısının erimede kullanıldığını belirtmeyen cevap 1 puan."),
 ("Aşıların 0 °C ile 8 °C arasında tutulması gerekiyorsa sağlık ekibi hangi kutuyu seçmelidir? Grafikten gerekçe yazınız.","Buz kalıplı kutuyu seçmelidir; bu kutunun içi 48 saat boyunca 0 °C ile 4 °C arasında kalmıştır. Buz kalıpsız kutunun içi yaklaşık 5. saatte 8 °C'yi geçmiştir.",2,
  "Doğru kutuyu seçip grafikten değer okumayan cevap 1 puan."),
 ("Ekip yolculuğun 60 saat süreceğini öğrenirse buz kalıplı kutuda ne değişiklik yapmalıdır? Nedenini yazınız.","Daha fazla buz kalıbı koymalıdır; buz miktarı artınca buzun tamamen erimesi daha uzun sürer, kutunun içi daha uzun süre 0 °C'de kalır.",2,
  "\"Daha çok buz\" deyip erime süresi ile ilişkilendirmeyen cevap 1 puan.")],"P62")
