KOD="FB.7.2.3"; AD="Enerji dönüşümünden hareketle enerjinin korunduğuna yönelik tümevarımsal akıl yürütebilme"
from ciz import *
import textwrap
import matplotlib.patches as mp
# ---------------------------------------------------------------- yardımcı çizimler (yalnız bu kazanım)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35"):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3)
def _ok(ax,a,b,et=None,fs=9,c="#444",dy=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

def tbl(baslik,satir,gen=(6.0,2.0),gw=None,fs=9):
    """Sarmalı tablo: hücre metni sütun genişliğine göre satıra bölünür, taşma olmaz."""
    W=gen[0]-.25; n=len(baslik); R=[list(map(str,baslik))]+[list(map(str,r)) for r in satir]
    if gw is None: gw=[min(max(max(len(r[j]) for r in R),5),34) for j in range(n)]
    cw=[W*g/sum(gw) for g in gw]; cpi=72/(fs*.62)
    mn=[(max(len(w)*(1.12 if i==0 else 1) for i,r in enumerate(R) for w in r[j].split() or [""])+1)/cpi+.14 for j in range(n)]  # en uzun sözcük bölünmesin
    if sum(mn)<W:
        for _ in range(9):
            ac=sum(max(0,m-c) for m,c in zip(mn,cw)); bol=sum(max(0,c-m) for m,c in zip(mn,cw))
            if ac<1e-6: break
            cw=[m if c<m else c-(c-m)/bol*ac for m,c in zip(mn,cw)]
    rows=[["\n".join(textwrap.wrap(c,max(4,int((cw[j]-.12)*cpi)))) or "" for j,c in enumerate(r)] for r in R]
    lh=fs*1.22/72; rh=[max(c.count("\n")+1 for c in r)*lh+.13 for r in rows]; H=sum(rh)
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(-H,0); ax.axis("off"); y=0
        for i,r in enumerate(rows):
            x=0
            for j,c in enumerate(r):
                ax.add_patch(Rectangle((x,y-rh[i]),cw[j],rh[i],fc="#dbe8f5" if i==0 else "white",ec="#333",lw=.9))
                ax.text(x+cw[j]/2,y-rh[i]/2,c,ha="center",va="center",fontsize=fs,weight="bold" if i==0 else "normal",linespacing=1.1)
                x+=cw[j]
            y-=rh[i]
    return (f,(W+.25,H+.25))

def agac(ifade):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.2,12.4); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.5,5.0,8.5]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=14,fs=9); k+=1
                hed=[(X[lv+1]-1.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.2,y+.42),(11.2,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.05,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.2 if et=="D" else -.2),et,ha="center",va="center",fontsize=9,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(11.65,7.65,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6.0,4.6))

def cizgi_kirik(x,y,xl,yl,etiket=True,gen=(5.4,3.0)):
    def f(ax):
        ax.plot(x,y,"-o",c="#1565c0")
        if etiket:
            for a,b in zip(x,y): ax.text(a,b+max(y)*.04,f"{b:g}".replace(".",","),ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_ylim(0,max(y)*1.18); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
_KUL=set()
def _yeni(g):
    # soru, kendinden hemen önce tanımlanan (henüz kullanılmamış) görseli alır
    if g is None:
        y=[a for a in list(CIZ)+list(GEM) if a not in _KUL]
        assert len(y)<=1, y
        g=y[0] if y else None
    if g: _KUL.add(g)
    return g
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    g=_yeni(g)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    g=_yeni(g)
    if g: d["g"]=g
    O.append(d)


def kartlar(liste,gen=(6.0,2.6),sutun=2,w=26):
    def f(ax):
        n=len(liste); sat=(n-1)//sutun+1
        for i,(et,t) in enumerate(liste):
            x=(i%sutun)*5.2; y=-(i//sutun)*1.5
            ax.add_patch(mp.FancyBboxPatch((x,y-.55),4.8,1.1,boxstyle="round,pad=.05",fc="#fffde7",ec="#f9a825",lw=1.3))
            ax.text(x+.35,y,et,ha="center",va="center",fontsize=11,weight="bold",color="#e65100")
            ax.text(x+.7,y,textwrap.fill(t,w),va="center",fontsize=9)
        ax.set_xlim(-.2,sutun*5.2-.2); ax.set_ylim(-(sat-1)*1.5-.75,.75); ax.axis("off")
    return (f,gen)


# ---------------------------------------------------------------- bu kazanıma özgü çizimler
def ec(kat,seri,adlar,renk=("#1565c0","#ef6c00","#9e9e9e"),yl="Enerji (J)",gen=(5.4,3.0),ust=None):
    """Gruplu enerji sütunları: seri = [potansiyel], [kinetik], ([ısı])"""
    def f(ax):
        x=np.arange(len(kat)); n=len(seri); w=.8/n
        for i,(s,a) in enumerate(zip(seri,adlar)):
            ax.bar(x-.4+w/2+i*w,s,w,color=renk[i],ec="k",label=a)
            for j,v in enumerate(s): ax.text(x[j]-.4+w/2+i*w,v+(ust or max(max(t) for t in seri))*.02,f"{v:g}",ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(kat); ax.set_ylabel(yl); ax.legend(fontsize=9,loc="upper center",ncol=n,bbox_to_anchor=(.5,1.17),frameon=False)
        ax.set_ylim(0,(ust or max(max(t) for t in seri))*1.15); ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

def kilcik2(bas,ustler,altlar,gen=(6.0,3.2)):
    def f(ax):
        ax.annotate("",(9.4,0),(0,0),arrowprops=dict(arrowstyle="-|>",lw=2.5,color="#37474f"))
        ax.text(9.5,0,bas,va="center",fontsize=9.5,weight="bold",bbox=dict(fc="#fff9c4",ec="#555"))
        for L,yy,va,fc,ec_ in ((ustler,1.3,"bottom","#e3f2fd","#90caf9"),(altlar,-1.3,"top","#fce4ec","#f48fb1")):
            for i,e in enumerate(L):
                x=2.2+i*3.0; ax.plot([x-1,x],[yy*.92,0],c="#555")
                ax.text(x-1,yy,textwrap.fill(e,13),ha="center",va=va,fontsize=9,bbox=dict(fc=fc,ec=ec_),linespacing=1.1)
        ax.set_xlim(-.6,12.4); ax.set_ylim(-2.6,2.6); ax.axis("off")
    return (f,gen)

def kaplar(durumlar):
    """Enerji kabı modeli: durum = (et, kinetik, potansiyel, isi) birim su"""
    def f(ax):
        for i,(e,k,p,h) in enumerate(durumlar):
            x0=i*3.1
            for j,(v,c,ad) in enumerate(((p,"#1565c0","P"),(k,"#ef6c00","K"),(h,"#9e9e9e","I"))):
                xb=x0+j*.9
                ax.add_patch(Rectangle((xb,0),.7,2.0,fc="white",ec="#333",lw=1.2))
                ax.add_patch(Rectangle((xb,0),.7,2.0*v/10,fc=c,ec="none",alpha=.85))
                ax.text(xb+.35,-.25,ad,ha="center",va="top",fontsize=10,weight="bold")
                ax.text(xb+.35,2.0*v/10+.08,str(v),ha="center",va="bottom",fontsize=9)
            ax.text(x0+1.25,2.65,e,ha="center",fontsize=11,weight="bold")
        ax.text(len(durumlar)*3.1/2-.3,-.85,"P: potansiyel enerji   K: kinetik enerji   I: ısı (birim)",ha="center",va="top",fontsize=9)
        ax.set_xlim(-.3,len(durumlar)*3.1-.2); ax.set_ylim(-1.3,3.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,(6.0,2.6))

def kum_grafik():
    def f(ax):
        x=[0,2,4,6]; y=[20,20.8,21.6,22.4]; ax.plot(x,y,"-o",c="#c62828")
        for a,b in zip(x,y): ax.text(a,b+.12,f"{b:g}".replace(".",","),ha="center",fontsize=9)
        ax.set_xticks(x); ax.set_ylim(19,23); ax.set_yticks([19,20,21,22,23]); ax.grid(alpha=.35)
        ax.set_xlabel("Sallama süresi (dk)"); ax.set_ylabel("Kumun sıcaklığı (°C)"); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.0,3.0))

def g2(c,gen): return (c[0],gen)

# ================================================================ TEST
# 1
CIZ["P55"]=tbl(["An","Yerden yükseklik (m)","Hız (m/s)"],[["K","1","10"],["L","6","0"],["M","4","6"]],gen=(4.8,1.6))
q(tip='karşılaştırma',
  kalip='görselli',
  z='kolay',
  k='Güneşli bir günde dik bir çatıdan kopan kar kütlesi yere düşüyor. Bir güvenlik kamerası, düşüşün üç anını karışık sırayla kaydediyor. Hava direnci ihmal ediliyor.\n\n**Kar kütlesinin çatıdaki potansiyel enerjisinin en büyük kısmı hangi anda kinetik enerjiye dönüşmüştür?**',
  s=['K anında', 'L anında', 'M anında', 'Üç anda da eşit'],
  cel=[None, "En yüksek potansiyel enerjiyi en çok dönüşüm sanır; L'de kar kütlesi henüz hareketsizdir, dönüşüm başlamamıştır.", "Düşüşün ortasını en hızlı an sanır; M'de kar kütlesinin 4 m'lik yüksekliği hâlâ potansiyel enerji olarak durur.", 'Toplam enerjinin sabit kalmasını, her türün sabit kalması sanır; yükseklik ve hız anlar arasında değişmiştir.'],
  coz="Kar kütlesi alçaldıkça potansiyel enerjisi kinetik enerjiye dönüşür ve hızı artar. K anında yükseklik en az (1 m), hız en fazladır (10 m/s); potansiyel enerjinin en büyük kısmı bu anda dönüşmüştür. Düşüşün sırası L - M - K'dir.",
  g='P55',
  kurgu='KG15',
  islev='Öğrenci her andaki yükseklik ve hızı yalnız görselden alır.')

# 2
GEM["P02"]=("""Three equal panels in one row in a playground, side view, showing the same girl on the same swing hanging from a wooden frame. Panel 1: the swing is at its highest point at the back, the girl momentarily still, the chains tilted far back. Panel 2: the swing is at the lowest point, directly under the frame, with long motion lines showing high speed. Panel 3: the swing is at its highest point at the front, the chains tilted far forward, the girl momentarily still. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an","3. an"])
q("süreç sıralama","görselli","kolay",
"Salıncakta sallanan Pelin'in bir salınım boyunca üç anı fotoğraflandı. Pelin 1. andan 3. ana doğru hareket ediyor.\n\n**Fotoğraflara göre Pelin'in potansiyel enerjisinin kinetik enerjiye dönüştüğü aralık hangisidir?**",
["1. andan 2. ana","2. andan 3. ana","Yalnız 2. anda","1. andan 3. ana kadar hiç dönüşüm olmaz"],
[None,"2. andan 3. ana Pelin yükselir; bu aralıkta kinetik enerji potansiyel enerjiye dönüşür.","2. an tek bir andır; dönüşüm bir aralıkta, Pelin alçalırken olur.","Salıncakta Pelin yükselip alçaldıkça enerji sürekli dönüşür."],
"1. anda Pelin en yüksektedir ve bir an durur; 2. anda en alçaktadır ve en hızlıdır. Bu aralıkta Pelin alçalırken hızlandığı için potansiyel enerji kinetik enerjiye dönüşür. 2. andan 3. ana ise yükselip yavaşlar; kinetik enerji potansiyel enerjiye dönüşür. '2. andan 3. ana' çeldiricisi, dönüşümün yönünü ters kuran öğrenciyi yakalar.")

# 3
CIZ["P56"]=tbl(["An","Potansiyel enerji (J)","Kinetik enerji (J)"],[["1","20","40"],["2","45","X"],["3","Y","25"]],gen=(5.0,1.6))
q(tip='veri yorumlama',
  kalip='görselli',
  z='orta',
  k="Yukarı doğru atılan 2 kg kütleli bir sağlık topunun üç andaki enerjileri hesaplanıp tabloya yazılıyor. İki değer sonradan siliniyor. Hava direnci ihmal ediliyor.\n\n**Tabloda silinen X ve Y değerleri sırasıyla kaç joule'dür?**",
  s=['15 ve 35', '40 ve 20', '45 ve 25', '65 ve 5'],
  cel=[None, 'Silinen değerlerin 1. andakiyle aynı kaldığını sanır; yükseklik ve hız değiştiği için iki enerji de değişir.', 'Her anda kinetik ve potansiyel enerjiyi birbirine eşit sanır; eşit kalan, ikisinin toplamıdır.', 'İki enerjinin birlikte arttığını ve birlikte azaldığını sanır: 40 + 25 = 65, 20 - 15 = 5.'],
  coz="Hava direnci ihmal edildiği için kinetik ve potansiyel enerjinin toplamı değişmez. 1. anda toplam 20 + 40 = 60 J'dür. 2. anda X = 60 - 45 = 15 J, 3. anda Y = 60 - 25 = 35 J olur. Biri arttığında öteki aynı miktarda azalır.",
  g='P56',
  kurgu='KG6',
  islev='Öğrenci topun bilinen enerji değerlerini yalnız görselden alır.',
  sira=True,
  dogru='15 ve 35')

# 4
GEM["P70"]=('Single side-view scene on the floor of a school hall: a rigid thick wooden seesaw plank balanced on a triangular block in the middle. The left end of the plank is up and empty; the right end rests on the floor and a small light ball sits on it. High above the raised left end, a boy standing on a sturdy step platform holds a big heavy ball with both hands, about to let it go; the ball is still. No arrows, no motion lines, no springs. No text, letters or numbers.',[])
q(tip='neden-sonuç',
  kalip='görselli',
  z='orta',
  k='Bilim şenliğinde Tolga, büyük bir topu yüksekten bir tahterevallinin boş ucuna bırakıyor. Öteki uçta duran küçük top havaya fırlıyor ve bir süre yükseliyor.\n\n**Büyük topun bırakılmasından küçük topun en yüksek noktaya ulaşmasına kadar enerji hangi sırayla dönüşür?**',
  s=['Çekim potansiyel - kinetik - çekim potansiyel', 'Kinetik - çekim potansiyel - kinetik', 'Çekim potansiyel - esneklik potansiyel - kinetik', 'Kinetik - esneklik potansiyel - çekim potansiyel'],
  cel=[None, 'Bırakılan topu baştan hareketli sanır; büyük top elde tutulurken hareketsiz ve yüksektedir.', 'Sert tahtayı yay gibi düşünür ve zinciri küçük topun hareketinde bitirir; küçük top tepe noktasında bir an durur.', 'İki hatayı birleştirir: büyük topu baştan hareketli, tahtayı da esneyen bir yay sanır.'],
  coz='Yüksekte tutulan büyük topun çekim potansiyel enerjisi vardır. Top düşerken bu enerji kinetik enerjiye dönüşür, tahterevalli aracılığıyla küçük topu harekete geçirir. Küçük top yükselirken kinetik enerjisi yeniden çekim potansiyel enerjisine dönüşür.',
  g='P70',
  kurgu='KG17',
  islev='Öğrenci düzeneğin parçalarını ve topların konumlarını yalnız görselden alır.')

# 5
GEM["P05"]=("""Single side-view scene of a roller coaster track in an amusement park with four small solid dark-grey geometric markers beside the track (star, triangle, circle, square), each connected to the track with a thin leader line. The track starts with a very high first hill on the left, goes down into a deep valley, then rises over a lower second hill, then goes down to a flat section on the right. One roller coaster car with passengers is shown sitting at the top of the first hill, almost stopped. Star marks the top of the first hill; triangle marks the middle of the steep downhill slope; circle marks the lowest point of the valley; square marks the top of the lower second hill. No text, letters or numbers.""",[])
q("süreç sıralama","görselli","orta",
"Lunaparktaki bir hız treni vagonu, ilk tepenin üstünden neredeyse durmuş hâlde harekete geçiyor. Rayın bazı noktaları geometrik işaretlerle gösterilmiştir; sürtünme ihmal ediliyor.\n\n**Vagon yıldızdan kareye giderken enerji dönüşümleri hangi seçenekte doğru sıralanmıştır?**",
["Önce potansiyel enerji kinetiğe, daireden sonra kinetik enerji potansiyele dönüşür.",
 "Önce kinetik enerji potansiyele, daireden sonra potansiyel enerji kinetiğe dönüşür.",
 "Yol boyunca yalnız potansiyel enerji kinetiğe dönüşür.",
 "Yol boyunca enerji dönüşümü olmaz; vagon hep aynı hızla gider."],
[None,"Vagon yıldızdan daireye inerken alçalır; bu kısımda potansiyel enerji azalır.","Daireden kareye vagon yükselir; bu kısımda kinetik enerji potansiyele dönüşür.","Vagon tepeye çıkarken yavaşlar ve yükselir; hız ve yükseklik sürekli değişir."],
"Yıldızdan daireye vagon alçalır ve hızlanır: potansiyel enerji kinetik enerjiye dönüşür. Daireden kareye vagon yükselir ve yavaşlar: kinetik enerji potansiyel enerjiye dönüşür. İkinci tepe ilkinden alçak olduğu için vagon onu aşabilir. 'Yalnız potansiyel kinetiğe dönüşür' çeldiricisi, tırmanıştaki ters dönüşümü gözden kaçırır.")

# 6
CIZ["P06"]=g2(ray_ciz([3,1,2,.5,4],["K","L","M","N","P"],olcek=False,top=0),(5.0,2.3))
q("varsayım","görselli","orta",
"Bir oyuncak top, şemadaki rayın K noktasında hareketsiz tutulup serbest bırakılıyor.\n\n**Rayda hiç sürtünme olmasaydı top hangi noktaya <u>ulaşamazdı</u>?**",
["P","L","M","N"],
[None,"L, K'den alçaktadır; top oraya inerek ulaşır.","M, K'den alçaktadır; top bu yüksekliğe çıkabilir.","N, rayın en alçak noktasıdır; top oradan en hızlı biçimde geçer."],
"Sürtünme yoksa toplam enerji korunur; top en fazla bırakıldığı K yüksekliğine kadar çıkabilir. L, M ve N, K'den alçak olduğu için top bu noktalara ulaşır. P ise K'den yüksektir; topun enerjisi bu yüksekliğe çıkmaya yetmez ve top P'ye varamadan geri döner. 'M' çeldiricisi, topun ilk inişten sonra yeniden yükselemeyeceğini sanan öğrenciyi yakalar.")

# 7
q("görüş değerlendirme","bağlam","kolay",
"Bir basketbol topu yere bırakıldığında her sekişte bir öncekinden daha az yükseğe çıkıyor ve sonunda duruyor. Öğrenciler bu gözlemi şöyle yorumladı:\nBerkay: Topun enerjisi her sekişte biraz yok oldu.\nNisa: Topun enerjisinin bir kısmı her çarpmada ısı ve sese dönüştü; toplam enerji korundu.\nOğuzhan: Top durduğuna göre enerjinin korunumu yasası bu durumda geçerli değildir.\nPelin: Top her sekişte daha ağırlaştığı için daha az yükselmiştir.\n\n**Hangi öğrencinin yorumu bilimsel olarak doğrudur?**",
["Nisa","Berkay","Oğuzhan","Pelin"],
[None,"Enerji yok olmaz; başka türlere dönüşür.","Korunum her durumda geçerlidir; enerji gözle görülmeyen türlere dönüşmüştür.","Topun kütlesi sekerken değişmez."],
"Top her çarpışmada biraz ısınır ve ses çıkarır; hareket enerjisinin bir kısmı ısı ve ses enerjisine dönüşür. Bu yüzden top her seferinde daha az yükselir ama toplam enerji korunur, yok olmaz. Berkay'ın yorumu en güçlü çeldiricidir; görünür hareketin azalmasını enerjinin yok olması sanır.")

# 8
CIZ["P57"]=kum_grafik()
q(tip='deney yorumlama',
  kalip='grafikli',
  z='orta',
  k='Yarısı kumla dolu, ağzı kapalı bir termosu hızla sallayan öğrenciler, kumun sıcaklığını iki dakikada bir ölçüyor. Termos dışarıyla ısı alışverişini büyük ölçüde önlüyor.\n\n**Öğrencilerin ölçümleri hangi sonuca kanıt oluşturur?**',
  s=['Kum tanelerinin kinetik enerjisinin bir kısmı ısıya dönüşmüştür.', 'Kum tanelerinin kinetik enerjisi yok olmuş, kum bu yüzden ısınmıştır.', 'Kumun çekim potansiyel enerjisi arttığı için sıcaklığı yükselmiştir.', 'Kum, enerji almadan kendiliğinden ısı üretmiştir.'],
  cel=[None, 'Hareketin durmasını enerjinin yok olması sayar; sıcaklık artışı enerjinin başka bir türe geçtiğini gösterir.', 'Sıcaklığı yükseklikle ilişkilendirir; termos sallansa da kum bir yere yükseltilip orada bırakılmamıştır.', 'Enerjinin yoktan var olabileceğini sanır; kuma enerjiyi termosu sallayan öğrenci aktarmıştır.'],
  coz="Sallanan termosta kum taneleri hareket eder, birbirine ve termosun yüzeyine sürtünür. Grafikte sallama süresi arttıkça sıcaklık 20 °C'tan 22,4 °C'a çıkmıştır. Isı dışarıdan gelmediğine göre artış, hareket enerjisinin sürtünmeyle ısıya dönüştüğünü gösterir.",
  g='P57',
  kurgu='KG18',
  islev='Öğrenci sıcaklığın sallama süresiyle değişimini yalnız görselden alır.')

# 9
CIZ["P08"]=kilcik2("Kinetik ↔ potansiyel\nenerji dönüşümü",["Salınan sarkaç","Sekip zıplayan top","Gerilip bırakılan sapan"],["Rafta duran vazo","Kaydıraktan kayan çocuk","Yukarı atılan top"])
q("hata bulma","görselli","zor",
"Gülsüm, performans görevi için kinetik ve potansiyel enerjinin birbirine dönüştüğü örnekleri balık kılçığı diyagramının kılçıklarına yazdı. Öğretmeni, kılçıklardan birinin bu başlığa uymadığını söyledi.\n\n**Gülsüm'ün diyagramındaki uygun olmayan örnek hangisidir?**",
["Rafta duran vazo","Gerilip bırakılan sapan","Kaydıraktan kayan çocuk","Yukarı atılan top"],
[None,"Gerilen sapandaki esneklik potansiyel enerjisi, bırakılınca taşın kinetik enerjisine dönüşür.","Kayan çocuğun potansiyel enerjisi kinetik enerjiye dönüşür.","Yükselen topun kinetik enerjisi potansiyel enerjiye dönüşür."],
"Diyagramın başlığı, kinetik ve potansiyel enerjinin birbirine dönüştüğü örnekleri istemektedir. Rafta duran vazonun potansiyel enerjisi vardır ama vazo hareketsiz olduğu için bir dönüşüm gerçekleşmez. Diğer örneklerin hepsinde cisim hareket ederken yüksekliği ya da biçimi değişir ve enerji dönüşür. 'Gerilip bırakılan sapan' çeldiricisi, esneklik potansiyel enerjisini dönüşüm örneği saymayan öğrenciyi yakalar.")

# 10
GEM["P09"]=("""Three equal panels in one row in a gymnasium, side view, showing the same boy on the same round trampoline. Panel 1: the boy is at the highest point of his jump in the air above the trampoline, momentarily still, arms up; the trampoline bed is flat. Panel 2: the boy is falling and his feet are just touching the flat trampoline bed, with motion lines above him showing he is moving down fast. Panel 3: the boy is at the lowest point, the trampoline bed is stretched deeply downward in a V shape and the springs around the frame are visibly stretched; the boy is momentarily still. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an","3. an"])
q("süreç sıralama","görselli","orta",
"Trambolinde zıplayan Alp'in bir zıplama boyunca üç anı fotoğraflandı.\n\n**Alp 2. andan 3. ana giderken gerçekleşen temel enerji dönüşümü hangisidir?**",
["Kinetik enerji, trambolinde esneklik potansiyel enerjisine dönüşür.","Esneklik potansiyel enerjisi kinetik enerjiye dönüşür.",
 "Kinetik enerji çekim potansiyel enerjisine dönüşür.","Hiçbir enerji dönüşümü gerçekleşmez."],
[None,"Bu dönüşüm 3. andan sonra, trambolin Alp'i yukarı fırlatırken gerçekleşir.","Alp 2. andan 3. ana alçalmaktadır; çekim potansiyel enerjisi artmaz.","Alp yavaşlayıp durmakta, trambolin gerilmektedir; dönüşüm vardır."],
"2. anda Alp hızla aşağı inerek trambolin yatağına değer; 3. anda yatak derin biçimde gerilmiş ve Alp bir an durmuştur. Bu aralıkta Alp'in kinetik enerjisi azalır, trambolinin gerilen yatağında ve yaylarında esneklik potansiyel enerjisi depolanır. 'Esneklik enerjisi kinetiğe dönüşür' çeldiricisi, dönüşümün yönünü ters kuran öğrenciyi yakalar.")

# 11
q("öncüllü çıkarım","öncüllü","kolay",
"Fen öğretmeni Aysel Hanım, sarkaç, zıplayan top ve kaydırak örneklerini inceledikten sonra öğrencilerden genellemelere ulaşmalarını istedi. Tahtaya şu genellemeler yazıldı:\nI. Kinetik ve potansiyel enerji birbirine dönüşebilir.\nII. Enerji bir türden başka bir türe dönüşürken yok olmaz.\nIII. Sürtünme olan durumlarda enerji yoktan var olur.\n\n**Tahtadaki genellemelerden hangileri doğrudur?**",
ONC,
["II de doğrudur; enerji dönüşürken korunur.",None,"III yanlıştır; sürtünme enerjiyi yoktan var etmez, bir kısmını ısıya dönüştürür.","III yanlış, I doğrudur."],
"Örneklerde kinetik ve potansiyel enerjinin birbirine dönüştüğü görülür (I). Bu dönüşümlerde enerji yok olmaz; bir kısmı ısı gibi başka türlere dönüşse de toplam enerji korunur (II). Sürtünme enerjiyi yoktan var etmez; hareket enerjisinin bir kısmını ısıya dönüştürür (III yanlış). 'I ve III' çeldiricisi, sürtünmenin rolünü ters anlayan öğrenciyi yakalar.",sira=True,dogru="I ve II")

# 12
CIZ["P10"]=ec(["Tepe","Yokuş ortası","Yokuş sonu"],[[200,100,0],[0,90,180],[0,10,20]],["Potansiyel enerji","Kinetik enerji","Isı"],gen=(5.6,3.0))
q("veri yorumlama","grafikli","zor",
"Bir kızak, karlı bir yokuşun tepesinden hareketsiz hâlde kaymaya başlıyor. Kızak ile kar arasındaki sürtünme nedeniyle bir miktar ısı oluşuyor. Kızağın üç noktadaki enerjileri grafikte gösterilmiştir.\n\n**Grafikteki değerlere göre hangisi doğrudur?**",
["Yokuş sonunda toplam enerji 200 J'dür; bunun 20 J'lük kısmı ısıdır.",
 "Yokuş sonunda toplam enerji 180 J'dür; 20 J'lük enerji yok olmuştur.",
 "Isı oluştuğu için toplam enerji tepedekinden daha büyük olmuştur.",
 "Sürtünme olmasaydı da yokuş sonundaki kinetik enerji 180 J olurdu."],
[None,"Isı da enerjidir; 180 J kinetik enerjiye 20 J ısı eklenince toplam yine 200 J olur.","Isı, potansiyel enerjinin bir kısmından oluşmuştur; toplam artmaz.","Sürtünme olmasaydı ısıya dönüşen 20 J de kinetik enerjiye katılır, kinetik enerji 200 J olurdu."],
"Tepede kızağın 200 J potansiyel enerjisi vardır. Yokuş ortasında 100 + 90 + 10 = 200 J, yokuş sonunda 0 + 180 + 20 = 200 J'dür. Sürtünme yüzünden potansiyel enerjinin bir kısmı kinetik enerji yerine ısıya dönüşmüş, ama toplam enerji korunmuştur. '20 J yok olmuştur' çeldiricisi, ısıyı enerji türü olarak saymayan öğrenciyi yakalar.",kurgu='KG3')

# 13
GEM["P11"]=("""Three equal panels in one row showing the same pendulum (a heavy ball on a string hanging from a fixed bar) photographed at the far end of its swing at three different times, side view. A faint vertical dashed line marks the rest position in each panel, and a faint curved dotted arc shows the swing path. Panel 1: the ball is at a wide angle, high to the right. Panel 2: the ball reaches a clearly smaller angle, lower to the right. Panel 3: the ball reaches only a small angle, just slightly to the right of the dashed line. The bar, string and ball are identical in all panels. No text, letters or numbers; leave an empty band under the panels.""",["Başlangıç","5 dakika sonra","15 dakika sonra"])
q("neden-sonuç","görselli","orta",
"Bir sarkaç salınmaya bırakıldı ve aynı tarafta ulaştığı en uç konum, farklı zamanlar için görselde gösterilmiştir.\n\n**Görsellere göre sarkacın zamanla daha az yükseğe çıkmasının nedeni nedir?**",
["Enerjisinin bir kısmı sürtünmeyle ısıya dönüşmüştür.","Enerjisinin bir kısmı salınım sırasında yok olmuştur.",
 "Kütlesi salınım boyunca giderek azalmıştır.","İpi zamanla uzadığı için daha alçakta kalmıştır."],
[None,"Enerji yok olmaz; sarkacın hareket enerjisi azalırken çevreye ısı aktarılır.","Kütle ile yükselmeyi ilişkilendirir; görsellerde aynı top vardır, kütle değişmemiştir.","Görsellerde ip ve top aynıdır; boy değişmemiştir."],
"Görsellerde sarkacın ulaştığı uç konum zamanla düşmüştür; bu, her salınımda sarkacın daha az potansiyel enerjiye ulaştığını gösterir. Sarkaç hareket ederken hava direnci ve asıldığı noktadaki sürtünme, enerjinin bir kısmını ısıya dönüştürür. Toplam enerji korunur ama sarkacın kinetik ve potansiyel enerjilerinin toplamı azalır. 'Enerji yok olmuştur' çeldiricisi en güçlüsüdür.")

# 14
def iki_cizgi():
    def f(ax):
        x=[0,1,2,3,4]
        ax.plot(x,[80,60,40,20,0],"-o",c="#1565c0",label="Potansiyel enerji"); ax.plot(x,[0,20,40,60,80],"-s",c="#ef6c00",label="Kinetik enerji")
        ax.set_xticks(x); ax.set_xticklabels(["Tepe","1","2","3","Dip"]); ax.set_ylim(0,95)
        ax.set_xlabel("Rampadaki ölçüm noktası"); ax.set_ylabel("Enerji (J)"); ax.grid(alpha=.35); ax.legend(fontsize=9); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,3.0))
CIZ["P58"]=ec(["Buz","Toprak","Çakıl"],[[90,60,35],[10,40,65]],["Kinetik enerji","Isı"],renk=("#ef6c00","#9e9e9e"))
q(tip='hipotez sınama',
  kalip='grafikli',
  z='orta',
  k="Murat, 'Sürtünme arttıkça toplam enerji azalır.' hipotezini ileri sürüyor. Bunu sınamak için aynı oyuncak arabayı, aynı yükseklikten başlayan buz, toprak ve çakıl parkurlardan indiriyor. Arabanın başlangıçtaki potansiyel enerjisi her parkurda 100 J'dür.\n\n**Parkurların sonunda ölçülen değerler Murat'ın hipotezi için ne gösterir?**",
  s=["Hipotezi çürütür; kinetik enerji ile ısının toplamı üç parkurda da 100 J'dür.", 'Hipotezi destekler; kinetik enerji buzdan çakıla doğru azalmıştır.', 'Hipotezi destekler; ısı arttıkça arabanın toplam enerjisi tükenmiştir.', 'Hipotezi çürütür; arabanın kinetik enerjisi üç parkurda da aynıdır.'],
  cel=[None, 'Yalnız kinetik enerjiyi toplam enerji sayar; ısıya dönüşen kısmı hesaba katmaz.', 'Isıyı enerji türü saymaz; ısı artarken kinetik enerji aynı miktarda azalmıştır.', "Sonucu doğru seçer ama grafiği yanlış okur; kinetik enerji 90, 60 ve 35 J'dür."],
  coz="Parkur sonunda buzda 90 + 10, toprakta 60 + 40, çakılda 35 + 65 = 100 J'dür. Sürtünme arttıkça kinetik enerji azalmış, ısı aynı miktarda artmıştır. Toplam enerji değişmediği için hipotez çürür.",
  g='P58',
  kurgu='KG18',
  islev='Öğrenci parkur sonundaki kinetik enerji ve ısı değerlerini yalnız görselden alır.')

# 15
q(tip='süreç sıralama',
  kalip='bağlam',
  z='kolay',
  k='Kabuğunu kıramadığı bir midyeyi ağzına alan martı, kayalığın üzerinde yükseliyor ve midyeyi bırakıyor. Midye hızlanarak düşüyor, kayaya çarpıp kırılıyor. Doğa kulübü, midyenin enerjisini üç kartla anlatıyor:\nK: Çekim potansiyel enerjisi kinetik enerjiye dönüşüyor.\nL: Kinetik enerjisi ses ve ısı gibi türlere dönüşüyor.\nM: Çekim potansiyel enerjisi giderek artıyor.\n\n**Kartlar olayların oluş sırasına göre nasıl dizilmelidir?**',
  s=['M - K - L', 'K - M - L', 'M - L - K', 'K - L - M'],
  cel=[None, 'Düşüşü yükselmeden önce başlatır; midye bırakılmadan önce martıyla birlikte yükselmiştir.', 'Çarpmayı düşüşten önceye alır; kinetik enerji ancak düşüş sırasında kazanılır.', 'Midyenin bırakıldığı anı başlangıç sayar ve yükselişi en sona koyar.'],
  coz='Martı yükselirken midye de yükselir, çekim potansiyel enerjisi artar (M). Bırakılan midye alçalırken hızlanır; çekim potansiyel enerjisi kinetik enerjiye dönüşür (K). Kayaya çarpınca kinetik enerji ses ve ısı gibi türlere dönüşür (L).',
  kurgu='KG17')

# 16
GEM["P14"]=("""Four equal square panels in one row, each with a thin grey border. Panel 1: water pouring over the edge of a high waterfall and falling down onto rocks below. Panel 2: an archer just releasing an arrow from a bow; the arrow is leaving the bow, the string springing back. Panel 3: a boy has thrown a ball straight up; the ball is rising above his raised hand with a short upward arrow. Panel 4: a car driving along a long, straight, completely flat road at steady speed, with even motion lines behind it. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3","4"])
q("olumsuz kök","görselli","orta",
"Fen kitabındaki dört fotoğraf, enerji dönüşümlerini tartışmak için seçilmiştir.\n\n**Hangi fotoğraftaki olayda kinetik ve potansiyel enerji arasında bir dönüşüm <u>gerçekleşmemektedir</u>?**",
["4","1","2","3"],
[None,"Şelaleden düşen suyun potansiyel enerjisi kinetik enerjiye dönüşür.","Gerilmiş yayın esneklik potansiyel enerjisi okun kinetik enerjisine dönüşür.","Yükselen topun kinetik enerjisi potansiyel enerjiye dönüşür."],
"4. fotoğrafta otomobil düz yolda sabit hızla ilerlemektedir; yüksekliği ve hızı değişmediği için kinetik ve potansiyel enerji arasında dönüşüm olmaz. Diğer fotoğraflarda ya yükseklik (şelale, yukarı atılan top) ya da esnek cismin biçimi (yay) değişmekte ve enerji dönüşmektedir. 2. fotoğraf, esneklik potansiyel enerjisini dönüşüm saymayan öğrenciyi yakalar.")

# 17
CIZ["P15"]=ec(["El (atış)","K","L","Tepe"],[[0,30,60,90],[90,60,30,0]],["Potansiyel enerji","Kinetik enerji"])
q("veri yorumlama","grafikli","orta",
"Voleybol antrenmanında Seda topu dikey olarak yukarı attı. Topun elden çıktığı an ile ulaştığı en yüksek nokta arasındaki enerjileri grafikte gösterilmiştir; hava direnci ihmal ediliyor.\n\n**Grafiğe göre top yükselirken hangisi gerçekleşmiştir?**",
["Kinetik enerji azalırken potansiyel enerji aynı miktarda artmıştır.","Potansiyel enerji azalırken kinetik enerji artmıştır.",
 "Tepede topun hiç enerjisi kalmamıştır.","Toplam enerji yükseldikçe artmıştır."],
[None,"Grafikte potansiyel enerji 0 J'den 90 J'ye artmıştır.","Tepede kinetik enerji sıfırdır ama potansiyel enerji 90 J'dür.","Toplam her noktada 90 J'dür."],
"Top elden çıktığında 90 J kinetik enerjiye sahiptir; yükseldikçe kinetik enerji 60, 30, 0 J'ye inerken potansiyel enerji 30, 60, 90 J'ye çıkar. Kinetik enerji potansiyel enerjiye dönüşmüş, toplam 90 J'de sabit kalmıştır. 'Tepede hiç enerji kalmamıştır' çeldiricisi, tepede durmayı enerjinin bitmesi sanan öğrenciyi yakalar.")

# 18
CIZ["P16"]=tbl(["No","İfade","Selim'in cevabı"],
 [["1","Sarkaç en alt noktada en hızlıdır.","D"],["2","Yukarı atılan topun potansiyel enerjisi yükseldikçe azalır.","D"],
  ["3","Sürtünme, hareket enerjisinin bir kısmını ısıya dönüştürür.","D"],["4","Enerji dönüşümlerinde toplam enerji korunur.","Y"],
  ["5","Sıkıştırılıp bırakılan yay, cisme kinetik enerji kazandırır.","D"]],gen=(6.0,2.2))
q("D-Y değerlendirme","görselli","zor",
"Selim, enerji dönüşümü ile ilgili beş ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendirdi.\n\n**Selim'in tablosuna göre hangi ifadeler yanlış değerlendirilmiştir?**",
["2 ve 4","Yalnız 2","Yalnız 4","3 ve 4"],
[None,"4. ifade doğrudur; Selim'in Y demesi de hatalıdır.","2. ifade yanlıştır; Selim'in D demesi de hatalıdır.","3. ifade doğrudur; sürtünme hareket enerjisinin bir kısmını ısıya dönüştürür."],
"2. ifade yanlıştır: yukarı atılan topun yüksekliği arttıkça potansiyel enerjisi artar; Selim D demiştir. 4. ifade doğrudur: enerji dönüşümlerinde toplam enerji korunur; Selim Y demiştir. Diğer ifadeler doğrudur ve D işaretlenmiştir. 'Yalnız 4' çeldiricisi, D işaretli satırlardaki hatayı gözden kaçıran öğrenciyi yakalar.")

# 19
q("varsayım","bağlam","zor",
"Parktaki bir salıncakta sallanan çocuk, kimse itmezse bir süre sonra duruyor.\n\n**Salıncakta hiç sürtünme ve hava direnci olmasaydı ne gözlenirdi?**",
["Salıncak her salınımda aynı yüksekliğe çıkarak sallanmayı sürdürürdü.",
 "Salıncak ilk salınımda durur, enerjisi hemen biterdi.",
 "Salıncak her salınımda bir öncekinden daha yükseğe çıkardı.",
 "Salıncak en alt noktada durup orada kalırdı."],
[None,"Enerjiyi ısıya dönüştüren bir etki olmasaydı enerji salıncaktan ayrılmazdı.","Enerji yoktan var olmaz; salıncak bırakıldığı yükseklikten daha yükseğe çıkamaz.","En alt noktada salıncak en hızlıdır; durmaz."],
"Salıncağın zamanla durmasının nedeni sürtünme ve hava direncidir; bunlar hareket enerjisinin bir kısmını ısıya dönüştürür. Bu etkiler olmasaydı kinetik ve potansiyel enerji birbirine kayıpsız dönüşür, salıncak her seferinde aynı yüksekliğe çıkardı. 'Daha yükseğe çıkardı' çeldiricisi, enerjinin yoktan var olabileceğini düşünen öğrenciyi yakalar.")

# 20
CIZ["P59"]=tbl(["Deneme","Rampanın boyu (cm)","Bırakma yüksekliği (cm)","Dipteki hız (m/s)"],[["1","100","50","3,1"],["2","200","50","3,1"],["3","200","100","4,4"]],gen=(6.0,1.7))
q(tip='deney yorumlama',
  kalip='görselli',
  z='zor',
  k="Cemre, çok az sürtünmeli rampalardan aynı arabayı bırakıp arabanın dipteki hızını ölçüyor. Rampaların boylarını ve yüksekliklerini farklı seçiyor.\n\n**Cemre'nin ölçümlerinden hangi genellemeye ulaşılabilir?**",
  s=['Bırakma yüksekliği aynıysa rampa uzasa da kinetik enerjiye dönüşen miktar değişmez.', 'Rampa uzadıkça çekim potansiyel enerjisinin daha büyük kısmı kinetik enerjiye dönüşür.', 'Rampanın hem boyu hem yüksekliği iki katına çıkarsa dipteki kinetik enerji değişmez.', 'Rampa kısaldıkça araba daha az yol aldığı için dipteki kinetik enerjisi azalır.'],
  cel=[None, "1 ve 2. denemelere bakmaz; rampanın boyu 100 cm'den 200 cm'ye çıktığı hâlde dipteki hız aynıdır.", "1 ve 3. denemeleri yanlış okur; bu denemelerde dipteki hız 3,1 m/s'den 4,4 m/s'ye çıkmıştır.", 'Alınan yolu enerjinin kaynağı sanır; 1. denemede rampa kısa olduğu hâlde hız 2. denemedekiyle aynıdır.'],
  coz="1 ve 2. denemelerde yükseklik 50 cm'dir; rampanın boyu iki katına çıktığı hâlde dipteki hız 3,1 m/s kalmıştır. 2 ve 3. denemelerde boy aynı, yükseklik farklıdır ve hız artmıştır. Demek ki kinetik enerjiye dönüşen miktarı belirleyen, bırakma yüksekliğidir.",
  g='P59',
  kurgu='KG14',
  islev='Öğrenci rampa boyu, yükseklik ve hız ölçümlerini yalnız görselden alır.')

# 21
GEM["P18"]=("""Single scene on a snowy mountain slope, side view: a skier has just reached the flat bottom of a long steep slope and is gliding fast, with long motion lines; behind him, the long slope rises up to the left with ski tracks in the snow from top to bottom. At the very top of the slope a tiny flag marks the starting point. Two students in winter coats stand at the bottom of the slope watching. No text, letters or numbers.""",[])
q("görüş değerlendirme","görselli","orta",
"Kayak merkezinde tepeden hareketsiz hâlde kaymaya başlayan bir kayakçı yokuşun dibine ulaştı. Fotoğrafı inceleyen öğrenciler şunları söyledi:\nKöksal: Kayakçının tepedeki potansiyel enerjisinin tamamı kinetik enerjiye dönüşmüştür; başka hiçbir enerji türü oluşmamıştır.\nElçin: Potansiyel enerjinin çoğu kinetik enerjiye, bir kısmı da sürtünmeyle ısıya dönüşmüştür.\nFatih: Kayakçı hızlandığı için enerjisi tepedekinden daha büyük olmuştur.\nGönül: Dipte kayakçının hiç enerjisi yoktur, çünkü potansiyel enerjisi bitmiştir.\n\n**Hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
["Elçin","Köksal","Fatih","Gönül"],
[None,"Kayakla kar arasında sürtünme vardır; bir miktar ısı oluşur.","Enerji yoktan var olmaz; toplam enerji tepedekini aşamaz.","Dipte kayakçı hızla kaymaktadır; kinetik enerjisi vardır."],
"Kayakçı yokuştan inerken yüksekliği azalır; potansiyel enerjisi azalır ve büyük kısmı kinetik enerjiye dönüşür. Kayaklar ile kar arasındaki sürtünme, enerjinin bir kısmını ısıya dönüştürür. Toplam enerji korunur. Köksal'ın görüşü en güçlü çeldiricidir; sürtünmenin etkisini yok sayar.")

# 22
CIZ["P19"]=tbl(["Tasarım","1. tepe (m)","2. tepe (m)","3. tepe (m)"],[["K","30","35","20"],["L","30","25","20"],["M","25","30","15"],["N","20","25","10"]],gen=(5.0,1.9))
q("karar-tercih","görselli","zor",
"Bir lunapark mühendisi, hız treni için dört ray tasarımı hazırladı. Vagon 1. tepenin üstünden neredeyse durmuş hâlde harekete geçecek, motor kullanılmayacak ve sürtünme küçük olacaktır.\n\n**Vagonun bütün tepeleri aşabilmesi için mühendis tablodaki hangi tasarımı seçmelidir?**",
["L","K","M","N"],
[None,"K'de 2. tepe (35 m) 1. tepeden yüksektir; vagonun enerjisi bu tepeyi aşmaya yetmez.","M'de 2. tepe (30 m) 1. tepeden (25 m) yüksektir.","N'de 2. tepe (25 m) 1. tepeden (20 m) yüksektir."],
"Vagon 1. tepeden neredeyse hareketsiz başladığı için toplam enerjisi, 1. tepedeki potansiyel enerjisi kadardır; sürtünmeyle de bir miktar azalır. Vagon bu yüzden 1. tepeden daha yüksek hiçbir tepeyi aşamaz. Yalnız L tasarımında sonraki tepeler (25 m ve 20 m) 1. tepeden (30 m) alçak ve giderek alçalmaktadır. Diğer tasarımların hepsinde 2. tepe 1. tepeden yüksektir.")

# 23
q("olumsuz kök","uzun şıklı","kolay",
"Fen dersinde öğrenciler 'enerjinin korunumu' ile ilgili dört cümle yazdı.\n\n**Yazılan cümlelerden hangisi enerjinin korunumuna uygun <u>değildir</u>?**",
["Kaydıraktan kayan çocuğun enerjisinin bir kısmı kayarken yok olur.",
 "Enerji yoktan var edilemez, var olan enerji yok edilemez.",
 "Enerji bir türden başka bir türe dönüşebilir.",
 "Sürtünme olan durumlarda enerjinin bir kısmı ısıya dönüşür."],
[None,"Bu cümle korunumun tanımıdır.","Bu cümle dönüşüm genellemesidir; korunuma uygundur.","Isıya dönüşen enerji yok olmaz; korunuma uygundur."],
"Enerjinin korunumuna göre enerji yoktan var edilemez ve yok edilemez; yalnız bir türden başka bir türe dönüşür. Kaydıraktan kayan çocuğun enerjisinin bir kısmı yok olmaz, sürtünmeyle ısıya dönüşür. Bu yüzden 'yok olur' ifadesi korunuma uygun değildir.")

# 24
GEM["P20"]=("""Three equal panels in one row at an indoor swimming pool, side view, showing the same diver in a swimsuit and a high diving platform. Panel 1: the diver stands still at the edge of the high platform, arms raised. Panel 2: the diver is in the air halfway between the platform and the water, falling head first, with motion lines. Panel 3: the diver's hands are just touching the water surface, body straight, with long motion lines showing high speed. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an","3. an"])
q("karşılaştırma","görselli","kolay",
"Atlama kulesinden suya atlayan Deniz'in üç anı fotoğraflandı. Su yüzeyi başlangıç düzeyi kabul ediliyor ve hava direnci ihmal ediliyor.\n\n**Fotoğraflara göre Deniz'in kinetik enerjisi en büyük ve potansiyel enerjisi en büyük olduğu anlar sırasıyla hangileridir?**",
["3. an – 1. an","1. an – 3. an","2. an – 2. an","3. an – 2. an"],
[None,"Sıra ters verilmiştir; 1. anda Deniz hareketsizdir.","2. anda iki enerji de vardır ama ikisi de en büyük değerinde değildir.","2. anda Deniz kuleden daha alçaktadır; potansiyel enerji en büyük 1. andadır."],
"1. anda Deniz en yüksekte ve hareketsizdir: potansiyel enerjisi en büyük, kinetik enerjisi sıfırdır. Düştükçe potansiyel enerji kinetik enerjiye dönüşür; 3. anda suya değerken en hızlıdır ve kinetik enerjisi en büyüktür. 'Ters sıra' çeldiricisi hareket ile yükseklik kavramlarını karıştıran öğrenciyi yakalar.")

# 25
GEM["P21"]=("""Two equal panels side by side on a white table, side view. Panel 1: a closed jack-in-the-box toy; a cut-away window on its side shows a tightly squeezed coiled spring inside, and a small clown figure folded on top of it. Panel 2: the lid has just opened and the clown figure is shooting upward on the now stretched-out spring, with upward motion lines. No people. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an"])
q("neden-sonuç","görselli","kolay",
"Bir oyuncak kutusunun kapağı açıldığında içindeki palyaço yukarı fırlıyor. Kutunun açılmadan önceki ve açıldıktan hemen sonraki anları görselde gösterilmiştir.\n\n**Palyaçonun yukarı fırlamasını sağlayan enerji dönüşümü hangisidir?**",
["Sıkışmış yaydaki esneklik potansiyel enerjisinin kinetik enerjiye dönüşmesi","Palyaçonun kinetik enerjisinin esneklik potansiyel enerjisine dönüşmesi",
 "Kutunun çekim potansiyel enerjisinin palyaçoya geçmesi","Kapağın açılmasıyla enerjinin yoktan oluşması"],
[None,"Dönüşüm ters yazılmıştır; palyaço başlangıçta hareketsizdir.","Kutunun yüksekliği değişmemektedir; enerji yaydan gelir.","Enerji yoktan var olmaz; yayda depolanmış enerji açığa çıkar."],
"1. anda yay kutunun içinde sıkıştırılmıştır ve esneklik potansiyel enerjisi depolar. Kapak açılınca yay açılır; depolanan enerji palyaçonun kinetik enerjisine dönüşür ve palyaço yukarı fırlar. 'Enerjinin yoktan oluşması' çeldiricisi, korunumu bilmeyen öğrenciyi yakalar.")

# 26
GEM["P22"]=("""Single scene in a playground, side view: a long metal slide; a girl has just reached the bottom of the slide and is sitting at the end, touching the metal surface of the slide with her palm and looking surprised. Small wavy heat lines rise from the slide surface near her hand and along the lower part of the slide. Two classmates stand next to the slide watching. No text, letters or numbers.""",[])
q("görüş değerlendirme","görselli","orta",
"Teneffüste metal kaydıraktan kayan İnci, aşağıya indiğinde kaydırağın yüzeyine dokundu ve yüzeyin ısındığını fark etti. Arkadaşları şunları söyledi:\nRüya: İnci'nin enerjisinin bir kısmı sürtünmeyle ısıya dönüşmüş, kaydırak bu yüzden ısınmıştır.\nSarp: Kaydırak güneşte kaldığı için ısınmıştır; kaymanın bununla ilgisi yoktur.\nTuğba: İnci'nin potansiyel enerjisinin tamamı kinetik enerjiye dönüşmüştür.\nVural: Isınma, enerjinin yok olduğunu gösterir.\n\n**Fotoğraftaki duruma göre hangi öğrencinin açıklaması enerji dönüşümüyle en uyumludur?**",
["Rüya","Sarp","Tuğba","Vural"],
[None,"Fotoğrafta ısınma kayılan yüzeyde, İnci'nin geçtiği yolda görülmektedir.","Sürtünme olduğu için enerjinin bir kısmı ısıya dönüşmüştür; tamamı kinetiğe dönüşmez.","Isı da bir enerji türüdür; enerji yok olmaz."],
"İnci kayarken kaydırak yüzeyi ile arasında sürtünme olur. Potansiyel enerjinin büyük kısmı kinetik enerjiye, bir kısmı ise sürtünmeyle ısıya dönüşür; fotoğraftaki ısı çizgileri kayılan yüzeyde görülmektedir. Vural'ın açıklaması en güçlü çeldiricidir; ısıya dönüşen enerjiyi yok olmuş sanır.")

# 27
GEM["P23"]=("""Single top-down view of materials neatly arranged on a white laboratory table, each separate: a metal stand with a clamp and a horizontal rod; a ball of string; three metal balls of the same size; a vertical ruler on a small base; a protractor; a stopwatch; a small cup of water. No people, no hands. No text, letters or numbers readable anywhere.""",[])
q("deney tasarımı","görselli","kolay",
"Elif, bir sarkaçta potansiyel enerjinin kinetik enerjiye, kinetik enerjinin de yeniden potansiyel enerjiye dönüştüğünü göstermek istiyor. Masadaki malzemeler görselde gösterilmiştir.\n\n**Elif'in bu dönüşümü göstermek için sarkaçta ölçmesi gereken en uygun büyüklük hangisidir?**",
["Sarkacın bırakıldığı yükseklik ile öbür tarafta ulaştığı yükseklik","Sarkacın bir gidiş gelişini tamamlaması için geçen süre",
 "Sarkaç ipinin uzunluğu ile ucundaki topun kütlesi","Sarkacın asıldığı çubuğun masadan yüksekliği"],
[None,"Kronometreyi görünce süreyi ölçmeyi yeterli sanır; süre, potansiyel enerjinin geri kazanılıp kazanılmadığını göstermez.","Düzeneğin özelliklerini ölçmeyi yeterli sanır; bu değerler salınım boyunca değişmez, dönüşümü göstermez.","Sabit duran çubuğun yüksekliğini topun yüksekliğiyle karıştırır; çubuğun konumu salınımda değişmez."],
"Sarkaç bırakıldığı yükseklikten inip öbür tarafta yeniden yükselir. Bırakma yüksekliği ile ulaşılan yüksekliğin karşılaştırılması, potansiyel enerjinin kinetiğe, sonra yeniden potansiyele dönüştüğünü ve neredeyse korunduğunu gösterir. Cetvel bu ölçüm için masadadır. Diğer seçenekler dönüşümle ilgili bir veri sağlamaz.")

# 28
GEM["P24"]=("""Three equal panels in one row, side view, each showing an identical smooth wooden ramp leading onto an identical flat table, and an identical toy cart at the top of the ramp. Only the height of the ramp's raised end differs: Panel 1: the raised end rests on one book; Panel 2: on two books; Panel 3: on three books. At the bottom of each ramp a tall paper strip stands a short distance ahead on the table as a finish line. No people. No text, letters or numbers; leave an empty band under the panels.""",["1. düzenek","2. düzenek","3. düzenek"])
q("deney tasarımı","görselli","orta",
"Tuncer, özdeş arabaları üç rampanın tepesinden bırakıp arabaların rampanın dibindeki hızlarını karşılaştıracak. Düzenekler görselde gösterilmiştir.\n\n**Tuncer'in düzenekleriyle hangi soru araştırılmaktadır?**",
["Rampanın yüksekliği arttıkça arabanın dipteki kinetik enerjisi artar mı?","Arabanın kütlesi arttıkça dipteki hızı artar mı?",
 "Rampanın yüzeyi pürüzlüleştikçe araba yavaşlar mı?","Arabanın tekerlek sayısı hızını etkiler mi?"],
[None,"Görsellerde arabalar özdeştir; kütle değişmemektedir.","Rampalar özdeş ve düzgündür; yüzey sabit tutulmuştur.","Arabalar özdeştir; tekerlek sayısı değişmemektedir."],
"Görsellerde rampalar ve arabalar özdeştir; tek fark rampanın altındaki kitap sayısı, yani yüksekliktir. Daha yüksekten bırakılan arabanın potansiyel enerjisi daha büyüktür ve dipte daha çok kinetik enerjiye dönüşür. Bu düzenek, yükseklik ile dipteki kinetik enerji arasındaki ilişkiyi araştırır. 'Kütle' çeldiricisi sabit tutulan değişkeni bağımsız değişken sanan öğrenciyi yakalar.")

# 29
GEM["P25"]=("""Three equal panels in one row at an athletics stadium, side view, showing the same pole vaulter. Panel 1: the athlete sprints along the flat runway holding the long pole, with long motion lines. Panel 2: the end of the pole is planted in the box and the pole is bent strongly into a deep curve while the athlete hangs on it low above the ground. Panel 3: the athlete is at the highest point, body curved over the high crossbar, the pole straight again and falling away. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an","3. an"])
q("öncüllü çıkarım","öncüllü","zor",
"Sırıkla atlama yarışmasında bir sporcunun üç anı fotoğraflandı. Bir öğrenci fotoğraflar için şu çıkarımları yaptı:\nI. 1. andaki koşu, sporcuya kinetik enerji kazandırır.\nII. 2. anda bükülen sırık esneklik potansiyel enerjisi depolar.\nIII. 3. anda sporcunun çekim potansiyel enerjisi 1. andakinden küçüktür.\n\n**Fotoğraflara göre öğrencinin çıkarımlarından hangileri doğrudur?**",
ONC,
["II de doğrudur; bükülen sırık enerji depolar.",None,"III yanlıştır; 3. anda sporcu çıtanın üstünde, en yüksektedir.","III yanlış, I doğrudur."],
"1. anda sporcu hızla koşarak kinetik enerji kazanır (I doğru). 2. anda sırık bükülür; kinetik enerjinin bir kısmı sırıkta esneklik potansiyel enerjisi olarak depolanır (II doğru). 3. anda sırık düzelir ve depolanan enerji sporcuyu yükseltir; sporcu en yüksekte olduğu için çekim potansiyel enerjisi en büyüktür (III yanlış). 'I ve III' çeldiricisi, yükseklik ile potansiyel enerji ilişkisini ters kuran öğrenciyi yakalar.",sira=True,dogru="I ve II")

# 30
GEM["P26"]=("""Single scene in a green valley, side view: a stream of water falls from a high rocky ledge onto the paddles of a large wooden water wheel of an old mill below; the wheel turns, shown with curved motion arrows around it; splashes where the water hits the paddles; the water then flows away in a channel at the bottom. No people. No text, letters or numbers.""",[])
q("neden-sonuç","görselli","kolay",
"Eski bir su değirmeninde, yüksekteki kayalıktan dökülen su değirmenin çarkını döndürüyor.\n\n**Suyun çarkı döndürebilmesini sağlayan enerji dönüşümü hangisidir?**",
["Yüksekteki suyun potansiyel enerjisinin düşerken kinetik enerjiye dönüşmesi","Çarkın kinetik enerjisinin suya geçip suyu yukarı çıkarması",
 "Suyun esneklik potansiyel enerjisinin ısıya dönüşmesi","Suyun enerjisinin çarka çarpınca yoktan oluşması"],
[None,"Fotoğrafta su yukarıdan aşağı düşmektedir; çark suyu yukarı çıkarmaz.","Su esnek bir cisim gibi sıkıştırılmış değildir.","Enerji yoktan oluşmaz; suyun yüksekte sahip olduğu enerji dönüşür."],
"Su yüksekteki kayalıkta çekim potansiyel enerjisine sahiptir. Düşerken bu enerji kinetik enerjiye dönüşür ve hızlanan su çarkın kanatlarına çarparak onu döndürür. 'Enerjinin yoktan oluşması' çeldiricisi, enerjinin korunumunu bilmeyen öğrenciyi yakalar.")

# 31
q(tip='görüş değerlendirme',
  kalip='uzun şıklı',
  z='orta',
  k="Selin, düşen ve yükselen cisimleri inceledikten sonra şu genellemeyi yazıyor: 'Bir cismin kinetik enerjisi azalıyorsa çekim potansiyel enerjisi mutlaka artıyordur.' Arkadaşları bu genellemeye uymayan bir örnek arıyor.\n\n**Hangi örnek Selin'in genellemesini çürütür?**",
  s=['Düz yolda fren yapan otobüs; yavaşlar ama yerden yüksekliği değişmez.', 'Yukarı doğru atılan anahtar; yükseldikçe yavaşlar ve bir an durur.', 'Pedal çevrilmeden yokuş çıkan bisiklet; yükseldikçe yavaşlar.', 'Daldan düşen kestane; yere yaklaştıkça hızlanır ve yüksekliği azalır.'],
  cel=[None, 'Genellemeye uyan bir örnek seçer; anahtarın kinetik enerjisi azalırken çekim potansiyel enerjisi artar.', 'Yavaşlayan her cismi karşı örnek sanır; bisiklet yükseldiği için çekim potansiyel enerjisi artar.', 'Koşulu gözden kaçırır; kestanenin kinetik enerjisi azalmaz, artar.'],
  coz='Genellemeyi çürütmek için kinetik enerjisi azalan ama çekim potansiyel enerjisi artmayan bir cisim gerekir. Düz yolda fren yapan otobüsün yüksekliği değişmez; kinetik enerjisi potansiyel enerjiye değil, sürtünmeyle ısıya dönüşür.',
  kurgu='KG10')

# 32
CIZ["P27"]=kaplar([("1. an",0,10,0),("2. an",5,4,1),("3. an",8,1,1),("4. an",6,1,1)])
q("model-benzetme","görselli","orta",
"Fen öğretmeni, kaydıraktan kayan bir çocuğun enerjisini su kaplarıyla modelledi: her kaptaki su, bir enerji türünü gösteriyor ve su bir kaptan ötekine aktarılabiliyor. Toplam su miktarı toplam enerjiyi temsil ediyor.\n\n**Modeldeki anlardan hangisi enerjinin korunumuna <u>uymaz</u>?**",
["4. an","1. an","2. an","3. an"],
[None,"1. anda bütün enerji potansiyel enerjidir; toplam 10 birimdir.","2. anda 5 + 4 + 1 = 10 birimdir; korunum sağlanır.","3. anda 8 + 1 + 1 = 10 birimdir; korunum sağlanır."],
"Modelde toplam su miktarı toplam enerjiyi gösterir ve her anda 10 birim olmalıdır. 1, 2 ve 3. anlarda kaplardaki su toplamı 10 birimdir. 4. anda ise 6 + 1 + 1 = 8 birim su vardır; 2 birim kaybolmuş gibi görünür. Bu, enerjinin yok olduğu anlamına gelir ve korunuma uymaz. 2. an çeldiricisi, ısı kabındaki suyu toplama katmayan öğrenciyi yakalar.")

# 33
CIZ["P28"]=agac(["Düşen cismin potansiyel enerjisi azalır.","Sürtünme enerjinin bir kısmını ısıya dönüştürür.","Yukarı atılan top yükselirken hızlanır.",
                 "Enerji dönüşürken bir kısmı yok olur.","Sarkaç en üst noktada bir an durur.",
                 "Yay sıkıştırılınca enerji depolar.","Zıplayan top her seferinde daha yükseğe çıkar."])
q(tip="dallanmış ağaç",kalip="görselli",z="zor",kurgu="KG4",
 k="Kaykay parkında ağaç oyununu oynayan Umay 2. çıkışa, Bartu 3. çıkışa ulaşıyor. İkisinden birinin bütün kararları doğru, ötekinin kararlarından biri hatalıdır.\n\n**Bütün kararları doğru olan kimdir ve öteki hangi ifadede yanılmıştır?**",
 s=["Umay; Bartu sürtünme ifadesinde yanılmıştır.",
 "Umay; Bartu sarkaç ifadesinde yanılmıştır.",
 "Bartu; Umay sürtünme ifadesinde yanılmıştır.",
 "Bartu; Umay enerjinin yok olması ifadesinde yanılmıştır."],
 cel=[None,
 "Bartu sarkaç ifadesine D demiştir; sarkaç en üst noktada bir an durduğu için bu kararı doğrudur.",
 "Umay sürtünme ifadesine D demiştir; sürtünme enerjinin bir kısmını ısıya dönüştürdüğü için yanılmamıştır.",
 "Umay, enerjinin bir kısmının yok olduğu ifadesine Y demiştir; enerji yok olmadığı için bu kararı doğrudur."],
 coz="Umay'ın yolu D, D, Y'dir: düşen cismin potansiyel enerjisi azalır, sürtünme enerjinin bir kısmını ısıya dönüştürür, enerji yok olmaz. Üç karar da doğrudur. Bartu'nun yolu D, Y, D'dir: sürtünme ifadesine Y demiş, sarkaç ifadesine doğru olarak D demiştir. Bartu'nun tek hatası sürtünme ifadesindedir.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.")

# 34
CIZ["P60"]=ec(["Tepe","Dip"],[[300,0],[0,300]],["Potansiyel enerji","Kinetik enerji"],gen=(4.8,3.0))
q(tip='varsayım',
  kalip='grafikli',
  z='zor',
  k='Kaykaycı Kaan, iki kenarı da yüksek olan bir rampanın sol kenarından hareketsiz hâlde inmeye başlıyor. Rampanın tepesindeki ve dibindeki enerjileri grafiğe aktarılıyor. Sürtünme ihmal ediliyor.\n\n**Kaan aynı noktadan 50 J kinetik enerjiyle inmeye başlasaydı ne gözlenirdi?**',
  s=['Dipteki kinetik enerjisi 350 J olur, sağ kenarda başladığından daha yükseğe çıkardı.', 'Dipteki kinetik enerjisi 300 J olur, sağ kenarda başladığı yüksekliğe çıkardı.', 'Dipteki kinetik enerjisi 350 J olur, sağ kenarda başladığı yüksekliğe çıkardı.', 'Dipteki kinetik enerjisi 250 J olur, sağ kenarda başladığından daha alçağa çıkardı.'],
  cel=[None, 'Başlangıçtaki kinetik enerjiyi hesaba katmaz; toplam enerjiyi yine 300 J sanır.', "Dipteki enerjiyi doğru bulur ama fazladan 50 J'ün de yükselirken potansiyel enerjiye dönüşeceğini unutur.", 'Başlangıçtaki kinetik enerjiyi toplama eklemek yerine çıkarır: 300 - 50 = 250.'],
  coz="Tepede potansiyel enerji 300 J'dür. Kaan 50 J kinetik enerjiyle başlasaydı toplam 350 J olurdu ve dipte bunun tamamı kinetik enerji olarak bulunurdu. Toplam enerji başlangıçtaki potansiyel enerjiden büyük olduğu için sağ kenarda daha yükseğe çıkabilirdi.",
  g='P60',
  kurgu='KG5',
  islev='Öğrenci tepedeki ve dipteki enerji değerlerini yalnız görselden alır.')

# 35
CIZ["P30"]=tbl(["Top","Bırakma yüksekliği (cm)","İlk sekişte çıktığı yükseklik (cm)"],[["Süper lastik top","100","88"],["Tenis topu","100","55"],["Hamur top","100","0"]],gen=(5.4,1.6))
q("hipotez sınama","görselli","zor",
"Nehir, 'Yere bırakılan bir top, enerji korunduğu için her zaman bırakıldığı yüksekliğe geri çıkar.' hipotezini ileri sürdü. Arkadaşları üç topla deney yapıp sonuçları tabloya yazdı.\n\n**Tablodaki veriler Nehir'in hipotezi için ne gösterir ve neden?**",
["Çürütür; çünkü çarpmada enerjinin bir kısmı ısı ve sese dönüşmüş, toplar 100 cm'ye çıkamamıştır.",
 "Destekler; çünkü süper lastik top bırakıldığı yüksekliğe çok yakın bir yüksekliğe çıkmıştır.",
 "Çürütür; çünkü hamur topun enerjisi yere çarptığı anda tamamen yok olmuştur.",
 "Destekler; çünkü üç top da bir miktar sekmiştir."],
[None,"Hipotez 'her zaman bırakıldığı yüksekliğe' der; 88 cm bile 100 cm'ye ulaşmamıştır.","Hamur topun enerjisi yok olmaz; ısıya ve biçim değişikliğine dönüşür.","Hamur top hiç sekmemiştir; ayrıca sekmek hipotezi doğrulamaz."],
"Hipoteze göre toplar 100 cm'ye geri çıkmalıdır; tabloda toplar 88, 55 ve 0 cm'ye çıkmıştır, hipotez çürür. Enerjinin korunumu doğrudur ama korunan, toplam enerjidir: çarpmada enerjinin bir kısmı ısı ve sese, hamur topta ise kalıcı biçim değişikliğine dönüşür; topun yükselmesine yetecek kinetik enerji azalır. 'Hamur topun enerjisi yok olmuştur' çeldiricisi korunumu yanlış anlayan öğrenciyi yakalar.",kurgu='KG18')

# 36
CIZ["P31"]=tbl(["Satır","Olay","Kerem'in yazdığı dönüşüm"],[["1","Yokuş aşağı inen bisiklet","Potansiyel → kinetik"],["2","Yukarı fırlatılan taş","Kinetik → potansiyel"],
 ["3","Gerilip bırakılan lastik","Kinetik → esneklik potansiyel"],["4","Şelaleden düşen su","Potansiyel → kinetik"],["5","Frenle duran bisiklet","Kinetik → ısı"]],gen=(6.0,2.2))
q("hata bulma","görselli","kolay",
"Kerem, beş olaydaki temel enerji dönüşümünü tablosuna yazdı. Öğretmeni tablodaki satırlardan yalnız birinin hatalı olduğunu söyledi.\n\n**Kerem'in tablosunda hangi satır hatalıdır?**",
["3","1","2","5"],
[None,"Bisiklet yokuştan inerken alçalıp hızlanır; dönüşüm doğrudur.","Taş yükselirken yavaşlar; dönüşüm doğrudur.","Frenlemede bisikletin kinetik enerjisi sürtünmeyle ısıya dönüşür; dönüşüm doğrudur."],
"Gerilmiş lastik bırakıldığında, depoladığı esneklik potansiyel enerjisi kinetik enerjiye dönüşür. Kerem bu dönüşümü ters yazmıştır: 'kinetik → esneklik potansiyel' dönüşümü lastik gerilirken olabilir, bırakılırken olmaz. 5. satır en güçlü çeldiricidir; ısıyı enerji türü olarak tanımayan öğrenci bu satırı hatalı sanabilir.")

# 37
GEM["P71"]=('Four equal square panels in one row, each with a thin grey border, side view. Panel 1: a dolphin leaping upward out of the sea, body pointing up, water splashing below its tail, still rising. Panel 2: a skier gliding down a steep snowy slope, with motion lines behind. Panel 3: a basketball just thrown by a boy, rising steeply above his raised hands, short motion lines below the ball, the ball still far below the hoop. Panel 4: a train braking on a perfectly flat straight railway, small sparks at the wheels. No arrows. No text, letters or numbers; leave an empty band under the panels.',['K', 'L', 'M', 'N'])
q(tip='karşılaştırma',
  kalip='görselli',
  z='kolay',
  k='Belgesel çekimi yapan Işıl, dört olayın fotoğrafını enerji dönüşümünün yönüne göre eşleştiriyor.\n\n**Hangi iki fotoğraftaki olayda aynı enerji dönüşümü gerçekleşmektedir?**',
  s=['K ve M', 'K ve L', 'L ve M', 'M ve N'],
  cel=[None, 'Yön farkını gözden kaçırır; yunus yükselir, kayakçı ise alçalır ve dönüşüm ters yönde olur.', 'Hareketli her cisimde aynı dönüşümü bekler; kayakçı alçalırken top yükselmektedir.', 'Yavaşlayan iki cismi aynı sayar; frenleyen trenin kinetik enerjisi potansiyele değil ısıya dönüşür.'],
  coz="K'de sudan sıçrayan yunus, M'de potaya doğru atılan top yükselmektedir; ikisinde de kinetik enerji çekim potansiyel enerjisine dönüşür. L'de kayakçı alçaldığı için dönüşüm ters yöndedir. N'de düz rayda frenleyen trenin kinetik enerjisi ısıya dönüşür.",
  g='P71',
  kurgu='KG1',
  islev='Öğrenci cisimlerin yükseldiğini, alçaldığını ya da frenlediğini yalnız görselden alır.')

# 38
q("karar-tercih","uzun şıklı","zor",
"Bir park tasarımcısı, küçük çocuklar için kaydırağın dibinde çocukların çok hızlı olmamasını istiyor. Elindeki dört tasarım önerisini karşılaştırıyor.\n\n**Tasarımcının amacına en uygun öneri hangisidir?**",
["Kaydırağı daha alçak yapmak; böylece çocukların tepedeki potansiyel enerjisi ve dipteki kinetik enerjisi küçük olur.",
 "Kaydırağı daha yüksek ama daha kaygan yapmak; böylece çocuklar enerjilerini korur.",
 "Kaydırağı aynı yükseklikte tutup yüzeyini cilalamak; böylece sürtünme azalır.",
 "Kaydırağı daha yüksek yapmak; böylece çocuklar tepede daha uzun süre bekler."],
[None,"Daha yüksek ve kaygan kaydırakta potansiyel enerji artar, ısıya dönüşen kısım azalır; çocuklar daha hızlı iner.","Sürtünmeyi azaltmak, ısıya dönüşen enerjiyi azaltır ve dipteki hızı artırır.","Tepede bekleme süresi dipteki hızı belirlemez; yükseklik arttıkça hız da artar."],
"Kaydıraktan inen çocuğun dipteki kinetik enerjisi, tepedeki potansiyel enerjisinden gelir. Kaydırak alçaldıkça bu potansiyel enerji küçülür; dipteki kinetik enerji ve hız da azalır. Yüzeyi cilalamak sürtünmeyi azaltacağı için çocukları hızlandırır. 'Daha yüksek ama kaygan' çeldiricisi, korunumu tasarım amacına ters biçimde uygulayan öğrenciyi yakalar.")

# 39
CIZ["P61"]=ec(["1. an","2. an","3. an"],[[100,70,40],[1,1,1],[0,30,60]],["Potansiyel enerji","Kinetik enerji","Isı"],yl="Enerji (kJ)",gen=(5.6,3.0))
q(tip='veri yorumlama',
  kalip='grafikli',
  z='zor',
  k='Paraşütünü açan bir sporcu, yere doğru sabit hızla iniyor. İnişin üç anında sporcunun enerjileri ve o ana kadar oluşan ısı grafiğe aktarılıyor.\n\n**Bu iniş sırasında enerjiyle ilgili hangi çıkarım yapılabilir?**',
  s=['Azalan potansiyel enerji, hava direnci nedeniyle ısıya dönüşmüştür.', 'Azalan potansiyel enerji, aynı miktarda kinetik enerjiye dönüşmüştür.', 'Kinetik enerji değişmediği için enerji dönüşümü gerçekleşmemiştir.', "Toplam enerji 101 kJ'den 41 kJ'ye düşmüştür."],
  cel=[None, "Her düşüşte potansiyel enerjinin kinetik enerjiye dönüştüğünü sanır; grafikte kinetik enerji 1 kJ'de sabittir.", 'Dönüşümü yalnız kinetik ve potansiyel enerji arasında arar; potansiyel enerji azalırken ısı artmıştır.', 'Isıyı toplama katmaz; 3. anda 40 + 1 = 41 değil, 40 + 1 + 60 = 101 kJ enerji vardır.'],
  coz="Hız sabit olduğu için kinetik enerji 1 kJ'de kalmıştır. Potansiyel enerji 100 kJ'den 40 kJ'ye inerken ısı 0'dan 60 kJ'ye çıkmıştır. Azalma ile artış eşittir; hava direnci potansiyel enerjiyi ısıya dönüştürmüş, toplam 101 kJ'de sabit kalmıştır.",
  g='P61',
  kurgu='KG3',
  islev='Öğrenci üç andaki enerji değerlerini yalnız görselden alır.')

# 40
GEM["P34"]=("""Single side-view scene on a laboratory table: a smooth U-shaped curved track made of a bent metal strip is fixed upright on two stands, with a ball held by a hand at the top of the left arm of the U. A tall vertical measuring stick stands right behind the right arm of the U so that heights on both arms can be compared. A camera on a small tripod is placed in front, pointing at the right arm. No text, letters or numbers readable anywhere.""",[])
q("hipotez sınama","görselli","kolay",
"Zafer, bir bilyeyi U biçimli rayın sol kolundan bırakıp sağ kolda ulaştığı yüksekliği arkadaki ölçüm çubuğu ve kamerayla belirleyecek.\n\n**Zafer'in düzeneğiyle hangi hipotez sınanabilir?**",
["Bilye, düzgün rayda bırakıldığı yüksekliğe yakın bir yüksekliğe çıkar.","Bilyenin kütlesi arttıkça rayın sağ kolunda daha yükseğe çıkar.",
 "Rayın yüzeyi pürüzlendikçe bilye sağ kolda daha alçağa çıkar.","Rayın kolları uzadıkça bilyenin en alttaki hızı artar."],
[None,"Düzenekte tek bir bilye vardır; kütle değiştirilmemektedir.","Düzenekte tek bir düzgün ray vardır; yüzey değiştirilmediği için pürüzün etkisi görülemez.","Rayın boyu değiştirilmemekte, bilyenin en alttaki hızı da ölçülmemektedir."],
"Düzenekte bilyenin bırakıldığı yükseklik ile öbür kolda ulaştığı yükseklik ölçülebilir. Bu iki yüksekliğin karşılaştırılması, potansiyel enerjinin kinetiğe, sonra yeniden potansiyele dönüşüp dönüşmediğini ve korunup korunmadığını sınar. Diğer hipotezler düzenekteki değişkenlerle sınanamaz.",kurgu='KG11')

# 41
q("hipotez sınama","bağlam","orta",
"Ufuk, 'Frenle duran bir bisikletin kinetik enerjisi yok olur.' hipotezini ileri sürdü. Öğretmeni hipotezi sınamak için bir gözlem önerdi.\n\n**Hangi gözlem Ufuk'un hipotezini çürütür?**",
["Sert frenden hemen sonra fren balatalarının ve jantın ısınmış olduğunun hissedilmesi",
 "Frenlenen bisikletin bir süre sonra durması",
 "Fren yapılmayan bisikletin düz yolda daha uzun süre gitmesi",
 "Bisikletin frenden önce hızlı gittiğinin görülmesi"],
[None,"Bisikletin durması kinetik enerjinin azaldığını gösterir; nereye gittiğini göstermez.","Bu gözlem frenin bisikleti yavaşlattığını gösterir; enerjinin dönüştüğünü göstermez.","Frenden önceki hız, enerjinin sonradan ne olduğunu göstermez."],
"Ufuk'un hipotezine göre kinetik enerji yok olur. Fren balatalarının ve jantın ısınması, kinetik enerjinin sürtünme yoluyla ısıya dönüştüğünü gösterir. Enerji yok olmamış, başka bir türe geçmiştir; bu gözlem hipotezi çürütür. Bisikletin durması tek başına enerjinin nereye gittiğini göstermediği için hipotezi çürütmez.")

# 42
CIZ["P35"]=tbl(["Olay","Gözlem"],[["Yay sıkıştırılıp üstüne konan top bırakılıyor","Top yukarı fırlıyor"],["Topa tekme atılıyor, top havaya yükseliyor","Top yükseldikçe yavaşlıyor"],
 ["Kaykaycı rampadan iniyor","Kaykaycı hızlanıyor"],["Yokuş yukarı yuvarlanan top","Top yavaşlayıp duruyor"],["Elma daldan kopuyor","Elma yere düşerken hızlanıyor"]],gen=(6.0,2.2))
q("sınıflandırma","görselli","orta",
"Selda, günlük yaşamdan beş olayı ve gözlemini tabloya yazdı. Her olaydaki temel dönüşümü belirleyip olayları gruplayacak.\n\n**Tablodaki olaylardan kaç tanesinde çekim potansiyel enerjisi kinetik enerjiye dönüşmektedir?**",
["2","3","1","4"],
[None,"Yay olayında esneklik potansiyel enerjisi kinetiğe dönüşür; çekim potansiyel enerjisi değil.","Kaykaycı ve elma örneklerinin ikisinde de bu dönüşüm vardır.","Yükselen ve yokuş yukarı yuvarlanan toplarda dönüşüm ters yöndedir."],
"Çekim potansiyel enerjisi kinetik enerjiye, cisim alçalırken hızlandığında dönüşür. Rampadan inen kaykaycı ve daldan düşen elma bu durumdadır; toplam 2 olay. Havaya yükselen top ve yokuş yukarı yuvarlanan topta kinetik enerji potansiyele dönüşür. Yay olayında ise esneklik potansiyel enerjisi kinetiğe dönüşür. '3' çeldiricisi esneklik ve çekim potansiyel enerjisini ayırmayan öğrenciyi yakalar.")

# 43
def zaman_grafik():
    def f(ax):
        t=[0,.5,1,1.5,2,2.5,3]; p=[0,35,60,75,80,75,60]; k=[80,45,20,5,0,5,20]
        ax.plot(t,p,"-o",c="#1565c0",label="Potansiyel enerji"); ax.plot(t,k,"-s",c="#ef6c00",label="Kinetik enerji")
        ax.set_xticks(t); ax.set_xticklabels([str(x).replace(".",",") for x in t]); ax.set_ylim(0,95); ax.set_xlabel("Zaman (s)"); ax.set_ylabel("Enerji (J)")
        ax.grid(alpha=.35); ax.legend(fontsize=9,loc="center right"); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,3.0))
CIZ["P36"]=zaman_grafik()
q("veri yorumlama","grafikli","zor",
"Bir öğrenci, yerden yukarı doğru fırlatılan bir topun enerjilerini sensörlerle ölçüp zamana göre grafiğe aktardı. Yer başlangıç düzeyidir; hava direnci ihmal edilecek kadar küçüktür.\n\n**Grafiğe göre aşağıdakilerden hangisi doğrudur?**",
["Top 2. saniyede en yüksek noktadadır ve 2. saniyeden sonra düşmeye başlamıştır.",
 "Top 2. saniyede en hızlıdır.",
 "0-2 saniye arasında potansiyel enerji kinetik enerjiye dönüşmüştür.",
 "3. saniyede toplam enerji 2. saniyedekinden azdır."],
[None,"2. saniyede kinetik enerji sıfırdır; top bir an durmuştur.","0-2 saniye arasında kinetik enerji azalıp potansiyel enerji artmıştır; dönüşüm ters yöndedir.","3. saniyede 60 + 20 = 80 J'dür; toplam değişmemiştir."],
"Grafikte potansiyel enerji 2. saniyede en büyük değerine (80 J), kinetik enerji ise sıfıra ulaşmıştır; top en yüksek noktada bir an durmuştur. 2. saniyeden sonra potansiyel enerji azalıp kinetik enerji arttığı için top düşmektedir. Her anda toplam enerji 80 J'dür. '0-2 saniye arasında potansiyel enerji kinetiğe dönüşmüştür' çeldiricisi, çizgileri ters okuyan öğrenciyi yakalar.")

# 44
q(tip='hata bulma',
  kalip='bağlam',
  z='orta',
  k="İtfaiyeci Zeynep, istasyondaki direğe tutunarak aşağı kayıyor ve eldivenlerinin ısındığını fark ediyor. Arda, bu olayı şu adımlarla açıklıyor:\n1. adım: Zeynep direğin üst ucunda hareketsizken çekim potansiyel enerjisine sahiptir.\n2. adım: Kaydıkça yüksekliği azaldığı için çekim potansiyel enerjisi azalır.\n3. adım: Eldivenler ısındığına göre enerjinin bir kısmı yok olmuştur.\n4. adım: Bu yüzden aşağıda toplam enerji başlangıçtakinden azdır.\n\n**Arda'nın açıklamasındaki ilk hata hangi adımdadır?**",
  s=['1. adım', '2. adım', '3. adım', '4. adım'],
  cel=['Hareketsiz cismin enerjisi olmadığını sanır; Zeynep yüksekte olduğu için çekim potansiyel enerjisi vardır.', 'Kayarken yalnız hızın değiştiğini sanır; yükseklik azaldığı için çekim potansiyel enerjisi de azalır.', None, 'Hatalı sonuca bakıp hatanın orada başladığını sanır; bu sonuç 3. adımdaki yanlış bilgiden çıkmıştır.'],
  coz='Eldivenlerin ısınması, enerjinin bir kısmının sürtünmeyle ısıya dönüştüğünü gösterir. Isı da bir enerji türüdür; enerji yok olmamıştır. Hata 3. adımda başlar, 4. adımdaki yanlış sonuç da buradan doğar.',
  kurgu='KG4',
  sira=True,
  dogru='3. adım')

# 45
GEM["P37"]=("""Two equal panels side by side in a playground, side view, each showing a slide of exactly the same height and the same length, with a faint dashed horizontal line across both panels at the top platform height. Panel 1: the sliding surface is smooth shiny metal; a boy in a plain tracksuit has reached the bottom and shoots off the end quickly, with long motion lines. Panel 2: the sliding surface is covered with a rough carpet; an identical-looking boy in the same tracksuit has reached the bottom and has almost stopped at the end, with very short motion lines. No text, letters or numbers; leave an empty band under the panels.""",["1. kaydırak","2. kaydırak"])
q("karşılaştırma","görselli","zor",
"Kütleleri eşit iki ikiz kardeş, aynı yükseklikteki iki farklı kaydıraktan hareketsiz hâlde kaymaya başlıyor.\n\n**Fotoğraflara göre kaydırakların dibinde kardeşlerin enerjileri için hangisi doğrudur?**",
["1. kaydıraktaki kardeşin kinetik enerjisi daha büyüktür; 2. kaydırakta enerjinin daha büyük kısmı ısıya dönüşmüştür.",
 "Tepedeki potansiyel enerjileri eşit olduğu için dipteki kinetik enerjileri de eşittir.",
 "2. kaydıraktaki kardeşin toplam enerjisi daha azdır; enerjinin bir kısmı halıda yok olmuştur.",
 "1. kaydıraktaki kardeşin tepedeki potansiyel enerjisi daha büyüktür."],
[None,"Sürtünmesi farklı yüzeylerde ısıya dönüşen enerji de farklıdır; kinetik enerjiler eşit olamaz.","Enerji halıda yok olmaz; ısıya dönüşür ve toplam korunur.","Kaydıraklar aynı yükseklikte, kardeşlerin kütleleri eşittir; potansiyel enerjiler eşittir."],
"İki kardeşin tepedeki potansiyel enerjileri eşittir; çünkü kütleleri ve kaydırak yükseklikleri aynıdır. Halı kaplı yüzeyde sürtünme çok fazladır; potansiyel enerjinin büyük kısmı ısıya dönüşür ve kardeş dipte neredeyse durur. Düzgün metal yüzeyde ısıya dönüşen pay küçüktür; kinetik enerji büyük olur. 'Dipteki kinetik enerjiler eşittir' çeldiricisi, sürtünmenin etkisini yok sayan öğrenciyi yakalar.")

# 46
q(tip='neden-sonuç',
  kalip='bağlam',
  z='zor',
  k='Uzaydan dönen bir kapsül atmosfere çok hızlı giriyor. Alçalmasına rağmen hızı giderek azalıyor ve dış yüzeyi yüzlerce derece ısınıyor. Mühendisler olayı bir zincirle özetliyor: Kapsül havayla karşılaşır - (?) - Kapsül yavaşlar ve yüzeyi ısınır.\n\n**Zincirde soru işaretinin yerine hangi açıklama gelmelidir?**',
  s=['Hava direnci, kapsülün kinetik enerjisinin bir kısmını ısıya dönüştürür.', 'Hava direnci, kapsülün kinetik enerjisini çekim potansiyel enerjisine dönüştürür.', 'Kapsülün çekim potansiyel enerjisi, hızını azaltarak kinetik enerjiye dönüşür.', 'Kapsülün kinetik enerjisi yok olur, yerine yeni bir ısı enerjisi oluşur.'],
  cel=[None, 'Yavaşlayan her cismin potansiyel enerjisinin arttığını sanır; kapsül alçaldığı için bu enerjisi azalır.', 'Potansiyel enerjinin kinetiğe dönüşmesinin cismi yavaşlattığını sanır; bu dönüşüm cismi hızlandırırdı.', 'Dönüşümü yok olma ve yeniden oluşma diye açıklar; enerji yoktan var olmaz, yalnız tür değiştirir.'],
  coz='Kapsül alçalırken yavaşlıyor ve ısınıyorsa kinetik enerjisi azalmakta, ısı artmaktadır. Bunu sağlayan, havanın kapsülün hareketine karşı koymasıdır: hava direnci kinetik enerjiyi ısıya dönüştürür. Enerji yok olmaz.',
  kurgu='KG17')

# 47
GEM["P39"]=("""Single scene at a bungee-jumping bridge over a river canyon, side view: a jumper in a harness hangs at the lowest point of the fall, upside down, momentarily still, far below the bridge; the thick elastic bungee cord from the bridge to the jumper's ankles is stretched very long and thin. A dashed curved line shows the path from the bridge down to the jumper. Spectators watch from the bridge. No text, letters or numbers.""",[])
q("neden-sonuç","görselli","zor",
"Bir köprüden atlayan bungee sporcusunun en alt noktadaki anı fotoğraflandı; sporcu bu noktada bir an duruyor.\n\n**Bu anda sporcunun köprüdeki çekim potansiyel enerjisinin büyük kısmı nerededir?**",
["Gerilmiş bungee ipinde esneklik potansiyel enerjisi olarak depolanmıştır.","Sporcunun kinetik enerjisi olarak bulunmaktadır.",
 "Sporcu en alçak noktada olduğu için tamamen yok olmuştur.","Köprünün ağırlığına eklenmiştir."],
[None,"Sporcu en alt noktada bir an durduğu için kinetik enerjisi sıfırdır.","Enerji yok olmaz; ip gerildikçe ipte depolanır.","Köprüye enerji aktarımı bu olayın temel dönüşümü değildir."],
"Sporcu düşerken çekim potansiyel enerjisi önce kinetik enerjiye dönüşür. İp gerilmeye başlayınca sporcu yavaşlar ve kinetik enerji ipte esneklik potansiyel enerjisi olarak depolanır. En alt noktada sporcu bir an durur; fotoğraftaki çok gerilmiş ip, enerjinin büyük kısmının burada olduğunu gösterir. Bir kısmı da hava direnciyle ısıya dönüşür. 'Kinetik enerji olarak' çeldiricisi, durma anını gözden kaçıran öğrenciyi yakalar.")

# 48
q(tip='varsayım',
  kalip='bağlam',
  z='zor',
  k="Bilim şenliği yarışmasında Duygu, oyuncak arabasını U biçimli rayın sol kolundan 30 cm yükseklikten hareketsiz bırakıyor. Araba sağ kolda 26 cm'ye çıkıp geri dönüyor. Ödül, sağ kolda 30 cm'ye ulaşan arabaya verilecektir.\n\n**Duygu hangi değişikliği yaparsa arabası 30 cm'ye ulaşabilir?**",
  s=["Arabayı sol kolda 30 cm'den daha yüksek bir noktadan bırakırsa", "Arabayı daha az yol alması için 30 cm'den daha alçak bir noktadan bırakırsa", "Arabayı 30 cm'de bir süre tutup enerji biriktirdikten sonra bırakırsa", 'Arabanın raya daha iyi tutunması için rayın yüzeyini pürüzlendirirse'],
  cel=[None, "Kısalan yolun kaybı azaltacağını düşünür ama başlangıçtaki enerjinin de azaldığını unutur; araba 30 cm'ye çıkacak enerjiyi alamaz.", 'Beklemenin enerji kazandırdığını sanır; yükseklik ve kütle değişmediği için çekim potansiyel enerjisi aynı kalır.', 'Sürtünmenin yükselmeye yardım ettiğini sanır; pürüz artınca ısıya dönüşen enerji artar, araba daha alçakta durur.'],
  coz="Araba 30 cm'den bırakıldığında 26 cm'ye çıkmıştır; enerjinin bir kısmı sürtünmeyle ısıya dönüşmüştür. Sağ kolda 30 cm'ye ulaşmak için başlangıçtaki çekim potansiyel enerjisi, ısıya dönüşen kısmı da karşılayacak kadar büyük olmalıdır; bu da daha yüksekten bırakmakla sağlanır.",
  kurgu='KG8')

# 49
CIZ["P40"]=tbl(["Rampa yüzeyi","Bırakma yüksekliği (cm)","Dipteki hız (m/s)","Rampanın dibindeki sıcaklık artışı"],[["Cam","50","3,1","Fark edilmedi"],["Tahta","50","2,6","Çok az"],["Zımpara","50","1,4","Hissedildi"]],gen=(6.0,1.8))
q("deney yorumlama","görselli","zor",
"Gizem, aynı tahta takozu yüzeyleri farklı üç rampadan aynı yükseklikten bıraktı; takozun dipteki hızını ve rampanın dibindeki ısınmayı kaydetti.\n\n**Gizem'in tablosundaki verilerden hangi sonuç çıkarılabilir?**",
["Sürtünme arttıkça potansiyel enerjinin daha büyük kısmı kinetik enerji yerine ısıya dönüşmüştür.",
 "Takozun tepedeki potansiyel enerjisi zımparalı rampada daha küçüktür.",
 "Zımparalı rampada enerjinin bir kısmı yok olmuştur.",
 "Rampa yüzeyi, takozun dipteki hızını etkilememiştir."],
[None,"Üç rampada da takoz aynı yükseklikten bırakılmıştır; potansiyel enerjiler eşittir.","Enerji yok olmaz; ısınmanın hissedilmesi enerjinin ısıya dönüştüğünü gösterir.","Dipteki hız camda 3,1 m/s, zımparada 1,4 m/s'dir; yüzey etkilidir."],
"Takozun başlangıçtaki potansiyel enerjisi üç rampada da aynıdır. Cam rampada dipteki hız en büyük, ısınma fark edilmeyecek kadar azdır; zımparalı rampada hız en küçük, ısınma ise hissedilecek kadar fazladır. Demek ki sürtünme arttıkça enerjinin daha büyük kısmı ısıya dönüşmüş, kinetik enerjiye kalan pay azalmıştır. 'Enerji yok olmuştur' çeldiricisi ısınma kanıtını gözden kaçırır.")

# 50
CIZ["P41"]=kartlar([("K","Kılçıklara her örnekte gerçekleşen dönüşümü yazmak"),("L","Kinetik ve potansiyel enerjinin dönüştüğü günlük yaşam örneklerini toplamak"),
                    ("M","Balığın başına ana fikri, yani 'enerji korunur' genellemesini yazmak"),("N","Örnekleri benzerliklerine göre gruplayıp ortak örüntüyü bulmak")])
q("süreç sıralama","görselli","kolay",
"Performans görevi için balık kılçığı diyagramı hazırlayacak olan Melis, çalışma adımlarını kartlara yazdı. Diyagramın başına örneklerden çıkan genelleme yazılacak.\n\n**Melis'in adımları hangi sırayla yürütmesi uygun olur?**",
["L - K - N - M","K - L - N - M","L - N - M - K","M - L - K - N"],
[None,"Örnekler toplanmadan kılçıklara dönüşüm yazılamaz.","Genelleme, kılçıklardaki dönüşümler yazılıp örüntü bulunduktan sonra yapılır.","Tümevarımda genelleme en sonda, örneklerden yola çıkılarak yapılır."],
"Tümevarımsal akıl yürütmede önce örnekler toplanır (L), her örnekteki dönüşüm kılçıklara yazılır (K), örnekler gruplanıp ortak örüntü bulunur (N) ve en son bu örüntüden genelleme çıkarılarak balığın başına yazılır (M). 'M - L - K - N' çeldiricisi, genellemeyi örneklerden önce yazan, yani tümdengelimle ilerleyen öğrenciyi yakalar.")

# ================================================================ OYSS
# O1 — deney tasarlatan
GEM["P42"]=("""Single top-down view of materials neatly arranged on a white laboratory table, each separate: a metal stand with a clamp; a ball of string; one heavy metal ball with a small hook; a vertical one-metre measuring stick on a base; a smartphone on a small tripod (for filming); a pair of scissors; a roll of tape. No people, no hands. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","orta",
"Fen kulübünden Burak, 'Bir sarkaç bırakıldığı yüksekliğe geri çıkar mı?' sorusunu araştırmak istiyor. Kullanabileceği malzemeler görselde gösterilmiştir.",
[("Burak'ın araştırması için sınanabilir bir hipotez yazınız.","Sürtünme ve hava direnci az olduğunda sarkaç, bırakıldığı yüksekliğe çok yakın bir yüksekliğe çıkar.",2,
  "Hipotezi yazıp sürtünme ya da hava direncine değinmeyen cevap 1 puan alır."),
 ("Görseldeki malzemelerle sarkacı nasıl kurup ölçümleri nasıl yapacağını adım adım yazınız.","1) İpi ayağa bağlayıp ucuna metal topu asmak. 2) Ölçüm çubuğunu sarkacın yanına dikmek. 3) Topu belirli bir yüksekliğe çekip bırakmak. 4) Telefonla çekim yapıp topun öbür tarafta ulaştığı yüksekliği görüntüden okumak. 5) Farklı yüksekliklerde tekrarlayıp tabloya yazmak.",5,
  "Bırakma ve ulaşma yüksekliklerinin ikisinin de ölçüldüğü adımlar yazılmış ama tekrar ya da kayıt adımı yoksa 3 puan; yalnız bırakma yüksekliği ölçülüyorsa 1 puan verilir."),
 ("Ulaşılan yükseklik bırakma yüksekliğinden biraz düşük çıkarsa bunun nedenini enerji dönüşümüyle açıklayınız.","Hava direnci ve asılma noktasındaki sürtünme, sarkacın enerjisinin bir kısmını ısıya dönüştürür; toplam enerji korunur ama sarkaca kalan potansiyel enerji azalır.",3,
  "Yalnız 'sürtünme' diyen, enerjinin ısıya dönüştüğünü belirtmeyen cevap 1 puan alır.")],"P42")

# O2
CIZ["P43"]=ec(["K","L","M","N"],[[90,60,30,0],[0,30,60,90]],["Potansiyel enerji","Kinetik enerji"],gen=(5.4,3.0))
o("veri yorumlama","orta",
"Bir elma, daldaki K noktasından düşüyor; L, M ve N düşüş sırasında geçtiği noktalardır ve N yerin hemen üstündedir. Elmanın bu noktalardaki enerjileri grafikte gösterilmiştir; hava direnci ihmal ediliyor.",
[("Grafiğe göre elmanın K noktasındaki ve N noktasındaki enerji türlerini karşılaştırınız.","K'de enerjinin tamamı potansiyel enerjidir (90 J), kinetik enerji yoktur. N'de enerjinin tamamı kinetik enerjidir (90 J), potansiyel enerji yoktur.",3,
  "İki noktadan yalnız birini doğru açıklayan 1 puan; ikisini açıklayıp değer okumayan 2 puan alır."),
 ("Her noktadaki toplam enerjiyi hesaplayınız ve bu sonuçtan ulaşılan genellemeyi yazınız.","K: 90 J, L: 60 + 30 = 90 J, M: 30 + 60 = 90 J, N: 90 J. Enerji bir türden ötekine dönüşür ama toplam enerji korunur.",4,
  "Toplamları doğru hesaplayıp genelleme yazmayan 2 puan; yalnız genellemeyi yazan 2 puan alır."),
 ("Hava direnci ihmal edilmeseydi N noktasındaki kinetik enerjinin nasıl değişeceğini nedeniyle açıklayınız.","90 J'den biraz küçük olurdu; potansiyel enerjinin bir kısmı hava direnciyle ısıya dönüşürdü. Toplam enerji yine korunurdu.",3,
  "'Azalır' deyip nedenini yazmayan 1 puan alır.")],"P43")

# O3
GEM["P44"]=("""Single side-view scene of a small roller coaster in an amusement park, with five small solid dark-grey geometric symbols beside the track, each with a thin leader line (star, triangle, circle, square, diamond). The track starts from a high first hill on the left, drops into a deep valley, rises over a medium second hill, dips into a shallow valley and ends on a flat platform at the right, at ground level. A car with passengers is drawn at the top of the first hill, almost stopped. Star: top of the first hill. Triangle: bottom of the deep valley. Circle: top of the second hill. Square: bottom of the shallow valley. Diamond: on the flat end platform where a short brake section is drawn as a darker strip on the track. No text, letters or numbers.""",[])
o("süreç açıklama","orta",
"Lunaparktaki hız treninin rayı ve bazı noktaları geometrik işaretlerle gösterilmiştir. Vagon yıldızdaki tepeden neredeyse durmuş hâlde harekete geçiyor ve motor kullanılmıyor.",
[("Vagon yıldızdan üçgene ve üçgenden daireye giderken gerçekleşen enerji dönüşümlerini yazınız.","Yıldızdan üçgene: potansiyel enerji kinetik enerjiye dönüşür. Üçgenden daireye: kinetik enerji potansiyel enerjiye dönüşür.",4,
  "İki aralıktan yalnız birini doğru yazan 2 puan alır."),
 ("Vagonun kinetik enerjisinin en büyük olduğu işareti gerekçesiyle yazınız.","Üçgen; rayın en alçak noktasıdır, potansiyel enerjinin en büyük kısmı burada kinetik enerjiye dönüşmüştür.",3,
  "Üçgeni seçip gerekçe yazmayan 2 puan alır."),
 ("Baklava işaretindeki fren bölümünde vagonun kinetik enerjisindeki değişimi enerjinin korunumuyla açıklayınız.","Frenlerdeki sürtünme vagonun kinetik enerjisini ısıya dönüştürür; vagon yavaşlayıp durur. Enerji yok olmaz, ısı olarak çevreye geçer.",3,
  "Yalnız 'vagon durur' diyen 0 puan; 'ısıya dönüşür' deyip korunuma değinmeyen 2 puan alır.")],"P44")

# O4
CIZ["P45"]=kilcik2("Enerji\nkorunur",["Salınan sarkaç","Kaydıraktan kayan çocuk","Sekip zıplayan top"],["Yukarı atılan top","Sıkıştırılıp bırakılan yay","Frenle duran bisiklet"])
o("model-benzetme","orta",
"Ayten, performans görevi için bir balık kılçığı diyagramı hazırladı. Kılçıklara örnekleri, balığın başına ise ulaştığı genellemeyi yazdı.",
[("Kılçıklardaki 'Salınan sarkaç' ve 'Yukarı atılan top' örneklerinde gerçekleşen enerji dönüşümlerini yazınız.","Sarkaç: inerken potansiyel → kinetik, çıkarken kinetik → potansiyel. Yukarı atılan top: yükselirken kinetik → potansiyel (düşerken potansiyel → kinetik).",4,
  "İki örnekten birini tam yazan 2 puan; ikisini tek yönlü yazan 3 puan alır."),
 ("'Frenle duran bisiklet' örneğinin diğerlerinden farkını yazınız ve bu örneğin balığın başındaki genellemeyi nasıl desteklediğini açıklayınız.","Bu örnekte kinetik enerji potansiyel enerjiye değil, sürtünmeyle ısıya dönüşür. Bisiklet dursa da enerji yok olmaz, ısıya dönüşür; bu da enerjinin korunduğunu gösterir.",4,
  "Farkı yazıp genellemeyle ilişkilendirmeyen 2 puan alır."),
 ("Diyagrama eklenebilecek, kinetik ve potansiyel enerjinin dönüştüğü bir günlük yaşam örneği yazınız.","Örneğin: şelaleden düşen su, trambolinde zıplayan çocuk, salıncakta sallanan çocuk, rampadan inen kaykaycı.",2,
  "Örnek uygun ama dönüşümle ilgisi açık değilse 1 puan verilir.")],"P45")

# O5
o("neden-sonuç","kolay",
"Bir yokuştan aşağı inen otomobilin sürücüsü, yokuş boyunca sık sık fren yapıyor. Yokuşun sonunda durduklarında, otomobilin tekerlek çevresinden sıcaklık yayıldığı fark ediliyor.",
[("Yokuş aşağı inerken fren yapılmasaydı otomobilin hızının nasıl değişeceğini enerji dönüşümüyle açıklayınız.","Hızı artardı; azalan potansiyel enerji kinetik enerjiye dönüşürdü.",3,
  "'Artardı' deyip enerji dönüşümünü yazmayan 1 puan alır."),
 ("Fren yapılırken otomobilin enerjisinde gerçekleşen dönüşümü, tekerlek çevresindeki ısınmayla ilişkilendirerek açıklayınız.","Frendeki sürtünme, enerjinin bir kısmını ısıya dönüştürür; tekerlek çevresindeki ısınma bu ısıdan kaynaklanır.",4,
  "Isınmayı sürtünmeyle açıklayıp enerji dönüşümüne değinmeyen 2 puan alır."),
 ("'Fren yapınca otomobilin enerjisi yok olur.' ifadesinin doğru olup olmadığını gerekçesiyle değerlendiriniz.","Yanlıştır; enerji yok olmaz, ısıya dönüşür. Toplam enerji korunur.",3,
  "'Yanlış' deyip gerekçe yazmayan 1 puan alır.")])

# O6
CIZ["P46"]=tbl(["Zemin","Bırakma yüksekliği (cm)","1. sekiş (cm)","2. sekiş (cm)"],[["Beton","100","72","52"],["Tahta parke","100","65","42"],["Halı","100","30","9"]],gen=(5.6,1.7))
o("veri yorumlama","orta",
"Ceyhun, aynı topu üç farklı zemine 100 cm yükseklikten bırakıp sekiş yüksekliklerini ölçtü.",
[("Topun kinetik ve potansiyel enerjisinin en çok azaldığı zemini tablodan iki veriyle belirleyiniz.","Halıda; ilk sekişte yalnız 30 cm'ye, ikincide 9 cm'ye çıkmıştır.",3,
  "Halıyı seçip kanıt göstermeyen 2 puan alır."),
 ("Topun azalan enerjisinin hangi türlere dönüştüğünü yazınız ve enerjinin korunumuyla ilişkisini açıklayınız.","Çarpışmalarda ısıya ve sese dönüşmüştür; halıda halının liflerinin ezilmesi gibi biçim değişikliklerine de harcanmıştır. Enerji yok olmamıştır.",4,
  "Isı ve sesten yalnız birini yazan 2 puan; 'yok oldu' diyen 0 puan alır."),
 ("Bu deneyde sabit tutulan iki değişkeni yazınız.","Aynı top ve aynı bırakma yüksekliği (ölçüm yöntemi de aynı).",3,
  "Bir değişken yazan 1 puan alır.")],"P46")

# O7 — deney tasarlatan
GEM["P47"]=("""Single top-down view of materials neatly arranged on a white laboratory table, each separate: one long wooden board that can be used as a ramp; three removable covers of the same size for the board (a sheet of glass, a piece of carpet, a sheet of coarse sandpaper); a stack of identical books; a small toy cart; a metre stick; a digital stopwatch; an infrared thermometer. No people, no hands. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","zor",
"Feride, 'Rampanın yüzeyi, rampadan inen arabanın dipteki kinetik enerjisini etkiler mi?' sorusunu araştırmak istiyor. Kullanabileceği malzemeler görselde gösterilmiştir.",
[("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: rampanın yüzeyi (cam, halı, zımpara). Bağımlı: arabanın dipteki hızı ya da dipten sonra aldığı yol (kinetik enerji göstergesi). Kontrol: aynı araba, aynı rampa yüksekliği (aynı kitap sayısı), aynı bırakma noktası.",4,
  "Bağımsız ve bağımlı değişkenleri yazan 2 puan; kontrol değişkenlerinden ikisini yazan 2, birini yazan 1 puan daha alır."),
 ("Deneyin adımlarını yazınız.","1) Rampayı aynı sayıda kitapla yükseltip cam kaplamayı takmak. 2) Arabayı tepeden bırakıp dibe varış süresini kronometreyle ya da dipten sonra aldığı yolu metreyle ölçmek. 3) Rampanın yüzeyini termometreyle ölçmek. 4) Aynı işlemleri halı ve zımparayla tekrarlamak; her ölçümü üçer kez yapmak.",4,
  "Yüzey değiştirilip ölçüm yapılan adımlar yazılmış ama yüksekliğin sabit tutulduğu belirtilmemişse 2 puan verilir."),
 ("Üç yüzeyde beklenen sonuçları yazınız ve bunları enerjinin korunumuyla açıklayınız.","Zımparalı yüzeyde araba en yavaş, cam yüzeyde en hızlı iner. Sürtünme arttıkça potansiyel enerjinin daha büyük kısmı ısıya dönüşür, kinetik enerjiye daha az kalır; toplam enerji korunur.",2,
  "Beklentiyi yazıp ısıya değinmeyen 1 puan alır.")],"P47")

# O8
def poster3():
    def f(ax):
        ax.add_patch(mp.FancyBboxPatch((0,0),10,5.6,boxstyle="round,pad=.1",fc="#e8f5e9",ec="#2e7d32",lw=2))
        ax.text(5,5.15,"SARKAÇ GÖZLEMLERİM (Okan)",ha="center",fontsize=11,weight="bold",color="#1b5e20")
        sat=["1. Sarkaç en üst noktada bir an durur; orada kinetik enerjisi yoktur.",
             "2. Sarkaç en alt noktada en yavaştır.",
             "3. İnerken kinetik enerji potansiyel enerjiye dönüşür.",
             "4. Sarkaç zamanla durur; çünkü enerjisi yok olur.",
             "5. Sarkacın en üstteki potansiyel enerjisi en büyüktür."]
        for i,t in enumerate(sat): ax.text(.35,4.35-i*.85,t,fontsize=9,va="center")
        ax.set_xlim(-.2,10.2); ax.set_ylim(-.2,5.8); ax.axis("off")
    return (f,(6.0,3.4))
CIZ["P48"]=poster3()
o("hata bulma","zor",
"Okan, sarkaçla yaptığı gözlemleri bir posterde topladı. Öğretmeni posterdeki bilgilerin üçünde hata olduğunu söyledi.",
[("Hatalı bilgilerin numaralarını yazınız.","2, 3 ve 4.",3,
  "Üç hatadan ikisini bulan 2, birini bulan 1 puan alır; doğru bir bilgiyi hatalı sayan cevaptan 1 puan düşülür."),
 ("Her hatalı bilgiyi düzeltiniz.","2: Sarkaç en alt noktada en hızlıdır. 3: İnerken potansiyel enerji kinetik enerjiye dönüşür. 4: Sarkaç zamanla durur; çünkü enerjisinin bir kısmı hava direnci ve sürtünmeyle ısıya dönüşür, enerji yok olmaz.",5,
  "2. bilginin düzeltmesi 1 puan, 3 ve 4. bilgilerin düzeltmesi 2'şer puandır; 4. bilgide yalnız 'yok olmaz' yazıp ısıya değinmeyen 1 puan alır."),
 ("Okan'ın posterine eklenebilecek bir genelleme yazınız.","Sarkaçta kinetik ve potansiyel enerji birbirine dönüşür; toplam enerji korunur.",2,
  "Yalnız dönüşümden ya da yalnız korunumdan söz eden 1 puan alır.")],"P48")

# O9
GEM["P49"]=("""Four equal panels in one row at a gymnasium, side view, showing the same girl on the same trampoline during one bounce. Panel 1: she is at the highest point in the air, momentarily still. Panel 2: she is falling, halfway down, with downward motion lines. Panel 3: she is at the lowest point, the trampoline bed stretched deeply, momentarily still. Panel 4: she is shooting upward just above the bed, the bed returning to flat, with upward motion lines. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3","4"])
o("süreç açıklama","orta",
"Trambolinde zıplayan Dilan'ın bir zıplama boyunca dört anı fotoğraflandı.",
[("1. andan 2. ana ve 2. andan 3. ana giderken gerçekleşen enerji dönüşümlerini yazınız.","1→2: çekim potansiyel enerjisi kinetik enerjiye dönüşür. 2→3: kinetik enerji (ve kalan çekim potansiyel enerjisi) trambolinin esneklik potansiyel enerjisine dönüşür.",4,
  "İki aralıktan yalnız birini doğru yazan 2 puan alır."),
 ("3. andan 4. ana giderken gerçekleşen enerji dönüşümünü yazınız.","Trambolinde depolanan esneklik potansiyel enerjisi Dilan'ın kinetik enerjisine dönüşür.",3,
  "Dönüşümü ters yazan 0 puan; yalnız 'trambolin fırlatır' diyen 1 puan alır."),
 ("Dilan zıplamayı bırakırsa her zıplamada daha az yükselir. Bunun nedenini açıklayınız.","Her zıplamada enerjinin bir kısmı trambolin yaylarında ve havada ısıya (ve sese) dönüşür; Dilan'a kalan enerji azalır. Enerji yok olmaz.",3,
  "'Enerji azalır' deyip nereye gittiğini yazmayan 1 puan alır.")],"P49")

# O10
GEM["P72"]=('Two equal panels side by side in a clock museum, front view, each with a thin grey border. Panel 1: a tall wall clock with its lower case open; a heavy metal weight hangs on a chain inside, about halfway down, connected to the gears behind the dial. Panel 2: a table clock with its back opened and turned to the viewer; a flat spiral spring, tightly wound, is visible next to the gears; no hanging weight. Clock dials without numerals. No arrows, no people. No text, letters or numbers; leave an empty band under the panels.',['1', '2'])
o(tip='karşılaştırma',
  z='kolay',
  k='Saat müzesini gezen Yağmur, iki eski saatin içini inceliyor. 1. saatte zincire asılı ağır bir metal kütle yavaşça alçalırken, 2. saatte önceden kurulmuş sarmal bir yay yavaşça açılırken akrep ve yelkovan dönüyor.',
  p=[('Her saatte akrep ve yelkovanın dönmesi için kullanılan enerjinin hangi potansiyel enerji türü olarak depolandığını yazınız.', '1. saatte çekim potansiyel enerjisi, 2. saatte esneklik potansiyel enerjisi olarak depolanır.', 3, 'Saatlerden yalnız birinin enerji türünü doğru yazan 1 puan; iki tür yazıp saatleri karıştıran 1 puan alır.'), ('İki saatteki enerji dönüşümünün ortak yönünü açıklayınız.', 'İki saatte de depolanan potansiyel enerji, akrep ve yelkovanın kinetik enerjisine dönüşür (bir kısmı da sürtünmeyle ısıya dönüşür).', 3, "Yalnız 'ikisi de döner' diyen 1 puan; dönüşümün başındaki ya da sonundaki enerji türünü eksik bırakan 2 puan alır."), ("1. saat bir süre sonra duruyor. Yağmur 'Saatin enerjisi yok oldu.' diyor. Bu görüşün doğru olup olmadığını değerlendiriniz ve saatin yeniden çalışması için yapılması gerekeni enerjiyle açıklayınız.", 'Görüş doğru değildir; enerji kinetik enerjiye, sonra ısı ve sese dönüşmüştür. Ağır kütle yeniden yukarı çekilirse çekim potansiyel enerjisi kazanır ve saat çalışır.', 4, 'Görüşün yanlışlığını enerjinin dönüştüğünü belirterek açıklayan 2 puan; yalnız kütlenin yukarı çekilmesini yazan 1 puan, bunu çekim potansiyel enerjisiyle ilişkilendiren 2 puan alır.')],
  g='P72')

# O11
o("neden-sonuç","orta",
"Bisiklet sürmeyi öğrenen Eren, uzun bir yokuştan pedal çevirmeden iniyor ve yokuşun dibinden sonra düz yolda yine pedal çevirmeden bir süre gidip duruyor.",
[("Eren yokuştan inerken hızlanmasını enerji dönüşümüyle açıklayınız.","Eren alçaldıkça çekim potansiyel enerjisi azalır ve kinetik enerjiye dönüşür; hızı artar.",3,
  "'Yokuş aşağı olduğu için' gibi enerjiye değinmeyen cevap 0 puan alır."),
 ("Düz yolda pedal çevirmeden giden bisikletin sonunda durmasının nedenini yazınız.","Tekerlek ile yol arasındaki sürtünme ve hava direnci, kinetik enerjiyi ısıya dönüştürür; kinetik enerji azalır ve bisiklet durur.",4,
  "Sürtünmeyi yazıp enerjinin ısıya dönüştüğünü belirtmeyen 2 puan alır."),
 ("Eren yokuşun daha yüksek bir noktasından inmeye başlasaydı düz yolda alacağı yolun nasıl değişeceğini açıklayınız.","Daha uzun yol alırdı; başlangıçtaki potansiyel enerji büyük olacağı için dipteki kinetik enerji de büyük olur ve tamamen ısıya dönüşmesi daha uzun sürer.",3,
  "'Daha uzun' deyip gerekçe yazmayan 1 puan alır.")])

# O12
GEM["P51"]=("""Three equal panels in one row on an open archery field, side view, showing the same archer and the same arrow. Panel 1: the archer holds the bow with the string pulled far back, aiming straight up into the sky, arrow not yet released. Panel 2: the arrow is flying straight up, high above the archer, with upward motion lines. Panel 3: the arrow is at the very top of its flight, momentarily still, high in the sky. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an","3. an"])
o("süreç açıklama","zor",
"Okçu Hakan, okunu dikey olarak yukarı fırlattı. Okun üç farklı anı fotoğraflandı; hava direnci ihmal ediliyor.",
[("1. anda enerjinin nerede ve hangi türde depolandığını yazınız.","Gerilmiş yayda esneklik potansiyel enerjisi olarak depolanmıştır.",2,
  "Yalnız 'potansiyel' deyip türünü yazmayan 1 puan alır."),
 ("1. andan 3. ana kadar gerçekleşen enerji dönüşümlerini sırasıyla yazınız.","Yayın esneklik potansiyel enerjisi okun kinetik enerjisine dönüşür; ok yükselirken kinetik enerji çekim potansiyel enerjisine dönüşür; 3. anda enerjinin tamamı çekim potansiyel enerjisidir.",5,
  "İki dönüşümden yalnız birini doğru yazan 2 puan; sıralamayı karıştıran ama iki dönüşümü de yazan 3 puan alır."),
 ("'Ok 3. anda durduğuna göre enerjisi bitmiştir.' görüşünün doğru olup olmadığını gerekçesiyle açıklayınız.","Bitmemiştir; ok en yüksek noktada olduğu için enerjisi çekim potansiyel enerjisi olarak bulunur. Ok düşerken bu enerji yeniden kinetiğe dönüşür.",3,
  "'Bitmemiştir' deyip enerji türünü yazmayan 1 puan alır.")],"P51")

# O13
CIZ["P62"]=ec(["Bırakılma","Yerden\nayrılma","Yükselirken","Tepe"],[[50,0,0,0],[0,45,20,0],[0,1,23,42]],["Esneklik potansiyel","Kinetik","Çekim potansiyel"],renk=("#6a1b9a","#ef6c00","#1565c0"),yl="Enerji (mJ)",gen=(6.0,3.0))
o(tip='grafik yorumlama',
  z='zor',
  k="Yayı sıkıştırılıp yere konan oyuncak bir kurbağa serbest bırakılınca zıplıyor. Kurbağanın dört andaki kinetik ve potansiyel enerjileri grafikte gösterilmiştir. Bu sırada oluşan ısı grafiğe eklenmemiştir. Kurbağanın ilk andaki toplam enerjisi 50 mJ'dür (1000 mJ = 1 J).",
  p=[('Kurbağa bırakıldıktan tepe noktasına ulaşana kadar gerçekleşen iki enerji dönüşümünü grafikteki değişimlere dayanarak sırasıyla yazınız.', "Önce esneklik potansiyel enerjisi kinetik enerjiye (50 mJ'den 0'a inerken kinetik enerji 45 mJ olur), sonra kinetik enerji çekim potansiyel enerjisine (45 mJ'den 0'a inerken çekim potansiyel enerjisi 42 mJ olur) dönüşür.", 4, 'Dönüşümleri doğru sırayla yazıp grafikten değer kullanmayan 3 puan; dönüşümlerden yalnız birini yazan 2 puan alır.'), ('Tepe anına kadar ısıya dönüşen enerji miktarını hesaplayınız.', 'Tepede 0 + 0 + 42 = 42 mJ enerji görünmektedir. 50 - 42 = 8 mJ ısıya dönüşmüştür.', 3, 'Tepedeki toplamı 42 mJ bulup çıkarma işlemini yapmayan ya da sonucu yanlış yazan 2 puan alır.'), ("Bir öğrenci 'Tepede 42 mJ kaldığına göre enerji korunmamıştır.' diyor. Bu görüşün doğru olup olmadığını gerekçesiyle değerlendiriniz.", "Doğru değildir. Eksik görünen 8 mJ hava direnci ve sürtünmeyle ısıya dönüşmüştür; ısı da eklenince toplam 50 mJ'dür, enerji korunur.", 3, "'Doğru değildir' deyip enerjinin nereye gittiğini yazmayan 1 puan; ısıyı yazıp toplamın 50 mJ olduğunu göstermeyen 2 puan alır.")],
  g='P62')

# O14 — deney tasarlatan
GEM["P53"]=("""Single side-view scene on a laboratory table: a vertical clear plastic tube about one metre tall is fixed upright on a stand; at its bottom a spring sits inside the tube with a small ball resting on it; a thin rod with a handle can push the spring down. A vertical measuring stick stands right next to the tube. A smartphone on a small tripod faces the tube. No people. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","zor",
"Kerem, sıkıştırılmış bir yayın topu yukarı fırlatmasıyla ilgili 'Yay daha çok sıkıştırıldıkça top daha yükseğe çıkar.' hipotezini sınamak istiyor. Hazırladığı düzenek görselde gösterilmiştir.",
[("Kerem'in deneyinde bağımsız ve bağımlı değişkenleri, en az iki kontrol değişkeniyle birlikte yazınız.","Bağımsız: yayın sıkıştırılma miktarı. Bağımlı: topun çıktığı en yüksek nokta. Kontrol: aynı top, aynı yay, aynı tüp, ölçümün aynı yöntemle yapılması.",4,
  "Bağımsız ve bağımlı değişkenleri yazan 2 puan; her uygun kontrol değişkeni için 1 puan (en çok 2) verilir."),
 ("Deneyde topun çıktığı en yüksek noktayı nasıl ölçeceğini ve sonuçların güvenilirliğini nasıl artıracağını yazınız.","Telefonla yavaş çekim yapıp topun en yüksekte bulunduğu kareyi ölçüm çubuğuyla karşılaştırır; her sıkıştırma miktarı için ölçümü birkaç kez tekrarlayıp ortalama alır.",3,
  "Ölçüm yöntemini yazıp tekrar ya da ortalamadan söz etmeyen 2 puan alır."),
 ("Bu deneyde gerçekleşen enerji dönüşümlerini sırasıyla yazınız.","Yayın esneklik potansiyel enerjisi topun kinetik enerjisine, top yükseldikçe kinetik enerji çekim potansiyel enerjisine dönüşür; bir kısmı da sürtünme ve hava direnciyle ısıya dönüşür.",3,
  "İki dönüşümü yazıp ısıya değinmeyen 2 puan; tek dönüşüm yazan 1 puan alır.")],"P53")

# O15
CIZ["P54"]=ec(["Başlangıç","1. ölçüm","2. ölçüm","Durduğu an"],[[0,0,0,0],[120,80,40,0],[0,40,80,120]],["Potansiyel enerji","Kinetik enerji","Isı"],gen=(6.0,3.0))
o("veri yorumlama","orta",
"Buz pistinde itilen bir hokey diski, düz zeminde kendi başına kayarken yavaşlayıp duruyor. Diskin enerjileri dört anda ölçülüp grafikte gösterilmiştir.",
[("Grafikte diskin potansiyel enerjisinin hep sıfır olmasının nedenini açıklayınız.","Disk düz zeminde kaymaktadır; yüksekliği değişmez ve başlangıç düzeyinde bulunur.",2,
  "Yalnız 'disk yerde' diyen 1 puan alır."),
 ("Diskin kinetik enerjisinin hangi enerjiye dönüştüğünü grafikten iki değer kullanarak açıklayınız.","Sürtünmeyle ısıya dönüşmüştür; kinetik enerji 120 J'den 0 J'ye inerken ısı 0 J'den 120 J'ye çıkmıştır.",4,
  "Isıya dönüştüğünü yazıp grafikten değer göstermeyen 2 puan alır."),
 ("Bu örnekten ulaşılan, enerjinin korunumuyla ilgili genellemeyi yazınız ve grafikteki toplamlarla destekleyiniz.","Enerji yok olmaz, başka bir türe dönüşür; her anda kinetik enerji ile ısının toplamı 120 J'dür.",4,
  "Genellemeyi yazıp toplamın sabit olduğunu göstermeyen 2 puan alır.")],"P54")
