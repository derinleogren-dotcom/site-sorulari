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
            for a,b in zip(x,y): ax.text(a,b+max(y)*.04,f"{b:g}",ha="center",fontsize=9)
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

def g2(c,gen): return (c[0],gen)

# ================================================================ TEST
# 1
CIZ["P01"]=sarkac_ciz(("K","L","M"),aci=40,top_at=0)
q("karşılaştırma","görselli","kolay",
"Fen laboratuvarında bir sarkaç K noktasından serbest bırakılıyor ve K, L, M noktaları arasında salınıyor. Hava direnci ihmal ediliyor.\n\n**Şemaya göre sarkacın kinetik enerjisi hangi noktada en büyüktür?**",
["L","K","M","Üç noktada da eşittir."],
[None,"K'de sarkaç bırakıldığı an hareketsizdir; kinetik enerjisi yoktur.","M, K ile aynı yüksekliktedir; sarkaç orada bir an durur.","Sarkacın hızı noktalar arasında değişir; kinetik enerjisi de değişir."],
"Sarkaç K'den bırakıldığında potansiyel enerjisi en büyük, kinetik enerjisi sıfırdır. Aşağı inerken potansiyel enerji kinetik enerjiye dönüşür; en alttaki L noktasında yükseklik en az, hız en fazladır. Bu yüzden kinetik enerji L'de en büyüktür. 'K' çeldiricisi, en yüksek noktadaki potansiyel enerjiyi kinetik enerjiyle karıştıran öğrenciyi yakalar.")

# 2
GEM["P02"]=("""Three equal panels in one row in a playground, side view, showing the same girl on the same swing hanging from a wooden frame. Panel 1: the swing is at its highest point at the back, the girl momentarily still, the chains tilted far back. Panel 2: the swing is at the lowest point, directly under the frame, with long motion lines showing high speed. Panel 3: the swing is at its highest point at the front, the chains tilted far forward, the girl momentarily still. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an","3. an"])
q("süreç sıralama","görselli","kolay",
"Salıncakta sallanan Pelin'in bir salınım boyunca üç anı fotoğraflandı. Pelin 1. andan 3. ana doğru hareket ediyor.\n\n**Fotoğraflara göre Pelin'in potansiyel enerjisinin kinetik enerjiye dönüştüğü aralık hangisidir?**",
["1. andan 2. ana","2. andan 3. ana","Yalnız 2. anda","1. andan 3. ana kadar hiç dönüşüm olmaz"],
[None,"2. andan 3. ana Pelin yükselir; bu aralıkta kinetik enerji potansiyel enerjiye dönüşür.","2. an tek bir andır; dönüşüm bir aralıkta, Pelin alçalırken olur.","Salıncakta Pelin yükselip alçaldıkça enerji sürekli dönüşür."],
"1. anda Pelin en yüksektedir ve bir an durur; 2. anda en alçaktadır ve en hızlıdır. Bu aralıkta Pelin alçalırken hızlandığı için potansiyel enerji kinetik enerjiye dönüşür. 2. andan 3. ana ise yükselip yavaşlar; kinetik enerji potansiyel enerjiye dönüşür. '2. andan 3. ana' çeldiricisi, dönüşümün yönünü ters kuran öğrenciyi yakalar.")

# 3
CIZ["P03"]=ec(["K (en üst)","L (orta)","M (yere yakın)"],[[120,60,10],[0,60,110]],["Potansiyel enerji","Kinetik enerji"])
q("veri yorumlama","grafikli","orta",
"Bir top, hava direncinin ihmal edildiği bir ortamda K noktasından serbest bırakılıyor. Topun K, L ve M noktalarındaki enerjileri sütun grafiğinde gösterilmiştir.\n\n**Grafikteki değerlere göre topun düşüşü sırasında hangisi gözlenir?**",
["Potansiyel enerji azalırken kinetik enerji aynı miktarda artmış, toplam enerji 120 J'de sabit kalmıştır.",
 "İki enerji de düşüş boyunca azalmıştır.",
 "Toplam enerji K'de 120 J, M'de 110 J olduğu için 10 J'lik enerji yok olmuştur.",
 "Kinetik enerji azalırken potansiyel enerji artmıştır."],
[None,"Kinetik enerji 0 J'den 110 J'ye artmıştır.","M'de potansiyel enerji 10 J, kinetik enerji 110 J'dür; toplam yine 120 J'dür.","Dönüşümün yönü ters okunmuştur; top düşerken potansiyel enerji azalır."],
"K'de potansiyel enerji 120 J, kinetik enerji 0 J'dür; L'de 60 J + 60 J, M'de 10 J + 110 J vardır. Potansiyel enerjideki her azalma kinetik enerjide aynı miktarda artış olarak görülmüştür; toplam enerji her noktada 120 J'dür. Enerji yok olmamış, bir türden ötekine dönüşmüştür. 'Toplam 110 J' çeldiricisi, M'deki potansiyel enerjiyi toplama katmayan öğrenciyi yakalar.")

# 4
CIZ["P04"]=dusme_ciz(("K","L","M"),(3,1.8,.6))
q("neden-sonuç","görselli","kolay",
"Bir balkon saksısından kopan bir çiçek tohumu K noktasından düşmeye başlıyor; L ve M, düşüş sırasında geçtiği noktalardır. Hava direnci ihmal ediliyor.\n\n**Tohum K'den M'ye düşerken hızının artmasının nedeni nedir?**",
["Potansiyel enerjisinin kinetik enerjiye dönüşmesi","Kinetik enerjisinin potansiyel enerjiye dönüşmesi",
 "Kütlesinin düşüş boyunca artması","Enerjisinin yok olması"],
[None,"Düşen cisimde yükseklik azalır; dönüşüm potansiyelden kinetiğe doğrudur.","Tohumun kütlesi düşerken değişmez.","Enerji yok olmaz; azalan potansiyel enerji kinetik enerjiye dönüşür."],
"Tohum K'den M'ye düşerken yüksekliği azalır; çekim potansiyel enerjisi azalır. Azalan potansiyel enerji kinetik enerjiye dönüşür ve tohumun hızı artar. 'Kinetik enerjinin potansiyele dönüşmesi' çeldiricisi, yukarı atılan cisimlerdeki dönüşümle düşen cisimdekini karıştıran öğrenciyi yakalar.")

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
CIZ["P07"]=tbl(["Sekiş","Topun çıktığı yükseklik (cm)"],[["Bırakılma","100"],["1. sekiş","78"],["2. sekiş","61"],["3. sekiş","48"],["4. sekiş","37"]],gen=(4.2,2.2))
q("deney yorumlama","görselli","orta",
"Fen kulübünden Özge, bir lastik topu 100 cm yükseklikten bırakıp her sekişte çıktığı yüksekliği ölçtü ve tabloya yazdı.\n\n**Özge'nin ölçümlerine göre hangi açıklama doğrudur?**",
["Her çarpmada enerjinin bir kısmı ısı ve sese dönüştüğü için topun çıktığı yükseklik azalmıştır.",
 "Her çarpmada topun enerjisinin bir kısmı yok olduğu için çıktığı yükseklik azalmıştır.",
 "Topun kütlesi her sekişte azaldığı için yükseklik azalmıştır.",
 "Top her sekişte bırakıldığı yüksekliğe çıkmıştır; ölçümler hatalıdır."],
[None,"Enerji yok olmaz; görünmeyen türlere dönüşür.","Kütle sekerken değişmez.","Tabloda yükseklikler 100, 78, 61, 48, 37 cm'dir; azalma düzenlidir, hata değildir."],
"Tabloda topun çıktığı yükseklik her sekişte azalmıştır: 100 cm'den 78, 61, 48 ve 37 cm'ye. Bu, topun her seferinde daha az potansiyel enerji kazandığını gösterir; çünkü çarpışmalarda enerjinin bir kısmı ısı ve sese dönüşür. Toplam enerji korunur. 'Enerjinin bir kısmı yok olur' çeldiricisi, enerjinin korunumunu bilmeyen öğrenciyi yakalar.")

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
["Yokuş sonunda kinetik enerji 200 J değil 180 J'dür; eksik 20 J ısıya dönüşmüştür ve toplam enerji korunmuştur.",
 "Yokuş sonunda toplam enerji 180 J'dür; 20 J'lük enerji yok olmuştur.",
 "Isı oluştuğu için toplam enerji tepedekinden daha büyük olmuştur.",
 "Sürtünme olmasaydı da yokuş sonundaki kinetik enerji 180 J olurdu."],
[None,"Isı da enerjidir; 180 J kinetik enerjiye 20 J ısı eklenince toplam yine 200 J olur.","Isı, potansiyel enerjinin bir kısmından oluşmuştur; toplam artmaz.","Sürtünme olmasaydı ısıya dönüşen 20 J de kinetik enerjiye katılır, kinetik enerji 200 J olurdu."],
"Tepede kızağın 200 J potansiyel enerjisi vardır. Yokuş ortasında 100 + 90 + 10 = 200 J, yokuş sonunda 0 + 180 + 20 = 200 J'dür. Sürtünme yüzünden potansiyel enerjinin bir kısmı kinetik enerji yerine ısıya dönüşmüş, ama toplam enerji korunmuştur. '20 J yok olmuştur' çeldiricisi, ısıyı enerji türü olarak saymayan öğrenciyi yakalar.")

# 13
GEM["P11"]=("""Three equal panels in one row showing the same pendulum (a heavy ball on a string hanging from a fixed bar) photographed at the far end of its swing at three different times, side view. A faint vertical dashed line marks the rest position in each panel, and a faint curved dotted arc shows the swing path. Panel 1: the ball is at a wide angle, high to the right. Panel 2: the ball reaches a clearly smaller angle, lower to the right. Panel 3: the ball reaches only a small angle, just slightly to the right of the dashed line. The bar, string and ball are identical in all panels. No text, letters or numbers; leave an empty band under the panels.""",["Başlangıç","5 dakika sonra","15 dakika sonra"])
q("neden-sonuç","görselli","orta",
"Bir sarkaç salınmaya bırakıldı ve aynı tarafta ulaştığı en uç konum farklı zamanlarda fotoğraflandı.\n\n**Fotoğraflara göre sarkacın zamanla daha az yükseğe çıkmasının nedeni nedir?**",
["Hava direnci ve sürtünme nedeniyle enerjinin bir kısmı ısıya dönüşmüştür.","Sarkacın enerjisinin bir kısmı yok olmuştur.",
 "Sarkacın kütlesi zamanla azalmıştır.","Sarkaç ipinin boyu zamanla uzamıştır."],
[None,"Enerji yok olmaz; sarkacın hareket enerjisi azalırken çevreye ısı aktarılır.","Sarkacın kütlesi değişmemiştir.","Fotoğraflarda ip ve top aynıdır; boy değişmemiştir."],
"Fotoğraflarda sarkacın ulaştığı uç konum zamanla düşmüştür; bu, her salınımda sarkacın daha az potansiyel enerjiye ulaştığını gösterir. Sarkaç hareket ederken hava direnci ve asıldığı noktadaki sürtünme, enerjinin bir kısmını ısıya dönüştürür. Toplam enerji korunur ama sarkacın kinetik ve potansiyel enerjilerinin toplamı azalır. 'Enerji yok olmuştur' çeldiricisi en güçlüsüdür.")

# 14
def iki_cizgi():
    def f(ax):
        x=[0,1,2,3,4]
        ax.plot(x,[80,60,40,20,0],"-o",c="#1565c0",label="Potansiyel enerji"); ax.plot(x,[0,20,40,60,80],"-s",c="#ef6c00",label="Kinetik enerji")
        ax.set_xticks(x); ax.set_xticklabels(["Tepe","1","2","3","Dip"]); ax.set_ylim(0,95)
        ax.set_xlabel("Rampadaki ölçüm noktası"); ax.set_ylabel("Enerji (J)"); ax.grid(alpha=.35); ax.legend(fontsize=9); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,3.0))
CIZ["P12"]=iki_cizgi()
q("hipotez sınama","grafikli","orta",
"Murat, 'Rampadan inen bir arabanın potansiyel enerjisindeki azalma, kinetik enerjisindeki artışa eşittir.' hipotezini sınamak istiyor. Sürtünmenin çok az olduğu bir rampada sensörlerle ölçüm yapıp grafiğe aktardı.\n\n**Murat'ın grafiği hipotez için ne göstermektedir?**",
["Hipotezi destekler; potansiyel enerji her noktada 20 J azalırken kinetik enerji 20 J artmıştır.",
 "Hipotezi desteklemez; iki enerji de rampa boyunca artmıştır.",
 "Hipotezi desteklemez; dipte potansiyel enerji sıfır olduğu için enerji yok olmuştur.",
 "Hipotezi destekler; potansiyel enerji ile kinetik enerji her noktada eşittir."],
[None,"Potansiyel enerji 80 J'den 0 J'ye azalmıştır.","Dipte potansiyel enerjinin tamamı kinetik enerjiye (80 J) dönüşmüştür.","İki enerji yalnız 2. noktada eşittir; hipotez eşit değişimden söz eder."],
"Grafikte potansiyel enerji tepeden dibe her noktada 20 J azalmış (80, 60, 40, 20, 0), kinetik enerji ise her noktada 20 J artmıştır (0, 20, 40, 60, 80). Azalma ile artış eşittir; toplam 80 J'de sabittir. Bu, Murat'ın hipotezini destekler. 'İki enerji her noktada eşittir' çeldiricisi, yalnız 2. noktadaki kesişmeye bakan öğrenciyi yakalar.")

# 15
CIZ["P13"]=kartlar([("K","Sarkacın en alt ve en üst noktalardaki hızını gözlemek"),("L","Sarkacı ipini gergin tutarak bir yükseklikten bırakmak"),
                    ("M","Gözlemlerden enerji dönüşümüne ilişkin örüntüyü yazmak"),("N","Gözlemleri yükseklik ve hız sütunları olan tabloya kaydetmek")])
q("süreç sıralama","görselli","kolay",
"Fen laboratuvarında Batu'nun grubu, sarkaçta enerji dönüşümünü incelemek için yapacaklarını kartlara yazdı.\n\n**Grubun kartları hangi sırayla uygulaması gerekir?**",
["L - K - N - M","K - L - N - M","L - N - K - M","L - K - M - N"],
[None,"Sarkaç bırakılmadan hız gözlenemez.","Gözlem yapılmadan tabloya kayıt yapılamaz.","Örüntü, kaydedilen verilerden çıkarılır; kayıt önce gelir."],
"Önce sarkaç bir yükseklikten bırakılır (L), en alt ve en üst noktalardaki hızı gözlenir (K). Gözlemler tabloya kaydedilir (N) ve en son verilerden enerji dönüşümüne ilişkin örüntü yazılır (M). 'L - K - M - N' çeldiricisi, verileri kaydetmeden sonuç çıkarmaya çalışan öğrenciyi yakalar.")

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
CIZ["P17"]=tbl(["Deneme","Bırakma yüksekliği (cm)","Öbür tarafta ulaşılan yükseklik (cm)"],[["1","10","9,8"],["2","20","19,6"],["3","30","29,4"],["4","40","39,1"]],gen=(5.4,1.9))
q("deney yorumlama","görselli","orta",
"Cemre, bir sarkacı farklı yüksekliklerden bırakıp ilk salınımda öbür tarafta ulaştığı yüksekliği ölçtü.\n\n**Cemre'nin ölçümlerinden hangi sonuç çıkarılabilir?**",
["Sarkaç neredeyse bırakıldığı yüksekliğe çıkmıştır; aradaki küçük fark, enerjinin bir kısmının ısıya dönüşmesinden kaynaklanır.",
 "Sarkaç her seferinde bırakıldığı yükseklikten daha yükseğe çıkmıştır.",
 "Bırakma yüksekliği arttıkça sarkacın ulaştığı yükseklik azalmıştır.",
 "Sarkacın enerjisinin yarısı her salınımda yok olmaktadır."],
[None,"Tabloda ulaşılan yükseklikler bırakma yüksekliklerinden biraz küçüktür.","Bırakma yüksekliği arttıkça ulaşılan yükseklik de artmıştır.","Fark yarı değil çok küçüktür (örneğin 10 cm'de 0,2 cm); ayrıca enerji yok olmaz."],
"Tabloda sarkaç 10 cm'den bırakıldığında 9,8 cm'ye, 40 cm'den bırakıldığında 39,1 cm'ye çıkmıştır. Ulaşılan yükseklik bırakma yüksekliğine çok yakındır: potansiyel enerji kinetiğe, sonra yeniden potansiyele dönüşmüştür. Küçük fark, hava direnci ve sürtünmeyle enerjinin bir kısmının ısıya dönüşmesinden kaynaklanır. 'Daha yükseğe çıkmıştır' çeldiricisi tabloyu yanlış okuyan öğrenciyi yakalar.")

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
"Bir oyuncak kutusunun kapağı açıldığında içindeki palyaço yukarı fırlıyor. Kutunun açılmadan önceki ve açıldıktan hemen sonraki anları fotoğraflandı.\n\n**Palyaçonun yukarı fırlamasını sağlayan enerji dönüşümü hangisidir?**",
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
"Elif, bir sarkaçta potansiyel enerjinin kinetik enerjiye, kinetik enerjinin de yeniden potansiyel enerjiye dönüştüğünü göstermek istiyor. Masadaki malzemeler fotoğraflandı.\n\n**Elif'in bu dönüşümü göstermek için sarkaçta ölçmesi gereken en uygun büyüklük hangisidir?**",
["Sarkacın bırakıldığı yükseklik ile öbür tarafta ulaştığı yükseklik","Bardaktaki suyun miktarı",
 "Sarkaç ipinin rengi","Sarkacın asıldığı ayağın kütlesi"],
[None,"Su bardağı bu deneyle ilgili değildir.","İpin rengi enerjiyi etkilemez.","Ayak hareket etmez; sarkacın enerjisini belirlemez."],
"Sarkaç bırakıldığı yükseklikten inip öbür tarafta yeniden yükselir. Bırakma yüksekliği ile ulaşılan yüksekliğin karşılaştırılması, potansiyel enerjinin kinetiğe, sonra yeniden potansiyele dönüştüğünü ve neredeyse korunduğunu gösterir. Cetvel bu ölçüm için masadadır. Diğer seçenekler dönüşümle ilgili bir veri sağlamaz.")

# 28
GEM["P24"]=("""Three equal panels in one row, side view, each showing an identical smooth wooden ramp leading onto an identical flat table, and an identical toy cart at the top of the ramp. Only the height of the ramp's raised end differs: Panel 1: the raised end rests on one book; Panel 2: on two books; Panel 3: on three books. At the bottom of each ramp a tall paper strip stands a short distance ahead on the table as a finish line. No people. No text, letters or numbers; leave an empty band under the panels.""",["1. düzenek","2. düzenek","3. düzenek"])
q("deney tasarımı","görselli","orta",
"Tuncer, özdeş arabaları üç rampanın tepesinden bırakıp arabaların rampanın dibindeki hızlarını karşılaştıracak. Düzenekler fotoğraflandı.\n\n**Tuncer'in düzenekleriyle hangi soru araştırılmaktadır?**",
["Rampanın yüksekliği arttıkça arabanın dipteki kinetik enerjisi artar mı?","Arabanın kütlesi arttıkça dipteki hızı artar mı?",
 "Rampanın yüzeyi pürüzlüleştikçe araba yavaşlar mı?","Arabanın tekerlek sayısı hızını etkiler mi?"],
[None,"Fotoğraflarda arabalar özdeştir; kütle değişmemektedir.","Rampalar özdeş ve düzgündür; yüzey sabit tutulmuştur.","Arabalar özdeştir; tekerlek sayısı değişmemektedir."],
"Fotoğraflarda rampalar ve arabalar özdeştir; tek fark rampanın altındaki kitap sayısı, yani yüksekliktir. Daha yüksekten bırakılan arabanın potansiyel enerjisi daha büyüktür ve dipte daha çok kinetik enerjiye dönüşür. Bu düzenek, yükseklik ile dipteki kinetik enerji arasındaki ilişkiyi araştırır. 'Kütle' çeldiricisi sabit tutulan değişkeni bağımsız değişken sanan öğrenciyi yakalar.")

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
q("görüş değerlendirme","uzun şıklı","kolay",
"Sarkaç, zıplayan top, kaydırak ve yay örneklerini inceleyen dört öğrenci birer genelleme yazdı.\n\n**Hangi öğrencinin genellemesi bu örneklerden çıkarılabilecek en doğru genellemedir?**",
["Selin: Enerji bir türden başka bir türe dönüşür ama toplam enerji korunur.",
 "Tarık: Hareket eden cisimlerin enerjisi zamanla yok olur.",
 "Umay: Enerji dönüşümü yalnız sarkaçlarda görülür.",
 "Veysel: Cisimler her zaman bırakıldıkları yükseklikten daha yükseğe çıkar."],
[None,"Durmak, enerjinin ısı gibi başka türlere dönüştüğünü gösterir; enerji yok olmaz.","Dönüşüm top, kaydırak ve yayda da görülmüştür; genelleme tek örneğe dayanamaz.","Cisimler bırakıldıkları yükseklikten daha yükseğe çıkamaz; bu enerjinin yoktan var olması demektir."],
"İncelenen bütün örneklerde kinetik ve potansiyel enerji birbirine dönüşmüş, sürtünme olan durumlarda enerjinin bir kısmı ısıya geçmiştir; ama hiçbir örnekte enerji yoktan var olmamış ya da yok olmamıştır. Bu örüntüden çıkan genelleme, enerjinin dönüştüğü ve toplamının korunduğudur. Tarık'ın genellemesi en güçlü çeldiricidir; durmayı enerjinin yok olması sanar.")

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
q("dallanmış ağaç","görselli","zor",
"Fen öğretmeni enerji dönüşümü konusunda bir tanılayıcı dallanmış ağaç hazırladı. Öğrenci ilk ifadeden başlıyor; doğru bulursa D, yanlış bulursa Y okunu izliyor.\n\n**İfadelerin hepsini doğru değerlendiren öğrenci hangi çıkışa ulaşır?**",
["2","1","3","5"],
[None,"'Enerji dönüşürken bir kısmı yok olur.' ifadesine D diyen öğrenci 1'e ulaşır; enerji yok olmaz.","'Sürtünme enerjinin bir kısmını ısıya dönüştürür.' ifadesine Y diyen öğrenci alt kola geçer.","İlk ifadeye Y diyen öğrenci ağacın alt yarısına sapar."],
"İlk ifade doğrudur; düşen cismin yüksekliği azaldıkça potansiyel enerjisi azalır (D). 'Sürtünme enerjinin bir kısmını ısıya dönüştürür.' ifadesi de doğrudur (D). Bu yol 'Enerji dönüşürken bir kısmı yok olur.' ifadesine çıkar; enerji yok olmadığı için ifade yanlıştır ve Y okuyla 2. çıkışa varılır. 1. çıkış en güçlü çeldiricidir; enerjinin korunumunu bilmeyen öğrenciyi yakalar.")

# 34
CIZ["P29"]=g2(cubuk(["1.","2.","3.","4.","5."],[30,27,24.3,21.9,19.7],"Sarkacın ulaştığı yükseklik (cm)",renk="#9fa8da",ylim=(0,35)),(5.2,3.0))
q("varsayım","grafikli","orta",
"Kaan, bir sarkacı 30 cm yükseklikten bırakıp sonraki salınımlarda aynı tarafta ulaştığı yükseklikleri ölçtü. Sütunların altındaki sayılar salınım sırasını göstermektedir.\n\n**Deney havası boşaltılmış ve hiç sürtünme olmayan bir ortamda yapılsaydı grafik nasıl olurdu?**",
["Bütün sütunlar 30 cm'de eşit olurdu.","Sütunlar her salınımda daha hızlı kısalırdı.",
 "Sütunlar her salınımda uzayarak 30 cm'yi aşardı.","İlk salınımdan sonra bütün sütunlar sıfır olurdu."],
[None,"Enerjiyi ısıya dönüştüren hava direnci ve sürtünme olmasaydı yükseklik azalmazdı.","Enerji yoktan var olmaz; sarkaç bırakıldığı yükseklikten yükseğe çıkamaz.","Sarkacın enerjisi ilk salınımda tükenmez; ısıya dönüşüm olmadığında korunur."],
"Grafikte yükseklik her salınımda azalmıştır: 30 cm'den 19,7 cm'ye. Bu azalma, hava direnci ve sürtünmenin enerjinin bir kısmını ısıya dönüştürmesinden kaynaklanır. Bu etkiler olmasaydı potansiyel ve kinetik enerji kayıpsız dönüşür, sarkaç her seferinde 30 cm'ye çıkardı. 'Sütunlar uzardı' çeldiricisi, enerjinin yoktan var olabileceğini düşünen öğrenciyi yakalar.")

# 35
CIZ["P30"]=tbl(["Top","Bırakma yüksekliği (cm)","İlk sekişte çıktığı yükseklik (cm)"],[["Süper lastik top","100","88"],["Tenis topu","100","55"],["Hamur top","100","0"]],gen=(5.4,1.6))
q("hipotez sınama","görselli","zor",
"Nehir, 'Yere bırakılan bir top, enerji korunduğu için her zaman bırakıldığı yüksekliğe geri çıkar.' hipotezini ileri sürdü. Arkadaşları üç topla deney yapıp sonuçları tabloya yazdı.\n\n**Tablodaki veriler Nehir'in hipotezi için ne gösterir ve neden?**",
["Çürütür; topların hiçbiri 100 cm'ye çıkamamıştır, çünkü enerjinin bir kısmı ısı ve sese dönüşmüş, hamur topta ise biçim değişikliğine harcanmıştır.",
 "Destekler; süper lastik top bırakıldığı yüksekliğe çok yakın çıkmıştır.",
 "Çürütür; çünkü hamur topun enerjisi tamamen yok olmuştur.",
 "Destekler; çünkü üç top da bir miktar sekmiştir."],
[None,"Hipotez 'her zaman bırakıldığı yüksekliğe' der; 88 cm bile 100 cm'ye ulaşmamıştır.","Hamur topun enerjisi yok olmaz; ısıya ve biçim değişikliğine dönüşür.","Hamur top hiç sekmemiştir; ayrıca sekmek hipotezi doğrulamaz."],
"Hipoteze göre toplar 100 cm'ye geri çıkmalıdır; tabloda toplar 88, 55 ve 0 cm'ye çıkmıştır, hipotez çürür. Enerjinin korunumu doğrudur ama korunan, toplam enerjidir: çarpmada enerjinin bir kısmı ısı ve sese, hamur topta ise kalıcı biçim değişikliğine dönüşür; topun yükselmesine yetecek kinetik enerji azalır. 'Hamur topun enerjisi yok olmuştur' çeldiricisi korunumu yanlış anlayan öğrenciyi yakalar.")

# 36
CIZ["P31"]=tbl(["Satır","Olay","Kerem'in yazdığı dönüşüm"],[["1","Yokuş aşağı inen bisiklet","Potansiyel → kinetik"],["2","Yukarı fırlatılan taş","Kinetik → potansiyel"],
 ["3","Gerilip bırakılan lastik","Kinetik → esneklik potansiyel"],["4","Şelaleden düşen su","Potansiyel → kinetik"],["5","Frenle duran bisiklet","Kinetik → ısı"]],gen=(6.0,2.2))
q("hata bulma","görselli","kolay",
"Kerem, beş olaydaki temel enerji dönüşümünü tablosuna yazdı. Öğretmeni tablodaki satırlardan yalnız birinin hatalı olduğunu söyledi.\n\n**Kerem'in tablosunda hangi satır hatalıdır?**",
["3","1","2","5"],
[None,"Bisiklet yokuştan inerken alçalıp hızlanır; dönüşüm doğrudur.","Taş yükselirken yavaşlar; dönüşüm doğrudur.","Frenlemede bisikletin kinetik enerjisi sürtünmeyle ısıya dönüşür; dönüşüm doğrudur."],
"Gerilmiş lastik bırakıldığında, depoladığı esneklik potansiyel enerjisi kinetik enerjiye dönüşür. Kerem bu dönüşümü ters yazmıştır: 'kinetik → esneklik potansiyel' dönüşümü lastik gerilirken olabilir, bırakılırken olmaz. 5. satır en güçlü çeldiricidir; ısıyı enerji türü olarak tanımayan öğrenci bu satırı hatalı sanabilir.")

# 37
CIZ["P32"]=g2(ray_ciz([4,2.5,.5,1.5,3],["K","L","M","N","P"],olcek=False,top=0),(5.0,2.3))
q("karşılaştırma","görselli","kolay",
"Bir oyuncak top, sürtünmesi ihmal edilen rayın K noktasında hareketsiz tutulup serbest bırakılıyor.\n\n**Şemaya göre top hangi noktadan geçerken en hızlıdır?**",
["M","L","N","P"],
[None,"L, M'den yüksektir; L'de potansiyel enerjinin daha azı kinetiğe dönüşmüştür.","N, M'den yüksektir; top N'ye çıkarken yavaşlar.","P, M ve N'den yüksektir; top burada daha yavaştır."],
"Sürtünme olmadığından toplam enerji sabittir; top ne kadar alçalırsa potansiyel enerjisinin o kadar fazlası kinetik enerjiye dönüşür. Rayın en alçak noktası M olduğu için top en hızlı M'den geçer. 'P' çeldiricisi, topun yol boyunca sürekli hızlandığını sanan öğrenciyi yakalar.")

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
CIZ["P33"]=ec(["Tepe","1. nokta","2. nokta","Dip"],[[150,100,50,0],[0,45,85,120],[0,5,15,30]],["Potansiyel enerji","Kinetik enerji","Isı"],gen=(6.0,3.0))
q("veri yorumlama","grafikli","zor",
"Bir kızak, tepeden hareketsiz hâlde kaymaya başlıyor. Kızağın dört noktadaki potansiyel enerjisi, kinetik enerjisi ve sürtünmeyle oluşan ısı grafikte gösterilmiştir.\n\n**Grafikteki değerlere göre hangi çıkarım doğrudur?**",
["Kızak aşağı indikçe ısıya dönüşen enerji artmış, her noktada toplam enerji 150 J kalmıştır.",
 "Dipte kızağın kinetik enerjisi tepedeki potansiyel enerjisine eşittir.",
 "Isıya dönüşen enerji yol boyunca azalmıştır.",
 "2. noktada toplam enerji 135 J'ye düşmüştür."],
[None,"Dipte kinetik enerji 120 J, tepedeki potansiyel enerji 150 J'dür; 30 J ısıya dönüşmüştür.","Isı 0'dan 5, 15 ve 30 J'ye artmıştır.","2. noktada 50 + 85 + 15 = 150 J'dür; ısı da toplama katılmalıdır."],
"Tepede 150 J potansiyel enerji vardır. 1. noktada 100 + 45 + 5, 2. noktada 50 + 85 + 15, dipte 0 + 120 + 30 toplamı hep 150 J'dür. Kızak yol aldıkça sürtünme nedeniyle ısıya dönüşen enerji artmış, bu yüzden dipteki kinetik enerji 150 J yerine 120 J olmuştur. '135 J' çeldiricisi ısıyı toplama katmayan öğrenciyi yakalar.")

# 40
GEM["P34"]=("""Single side-view scene on a laboratory table: a smooth U-shaped curved track made of a bent metal strip is fixed upright on two stands, with a ball held by a hand at the top of the left arm of the U. A tall vertical measuring stick stands right behind the right arm of the U so that heights on both arms can be compared. A camera on a small tripod is placed in front, pointing at the right arm. No text, letters or numbers readable anywhere.""",[])
q("hipotez sınama","görselli","kolay",
"Zafer, bir bilyeyi U biçimli rayın sol kolundan bırakıp sağ kolda ulaştığı yüksekliği arkadaki ölçüm çubuğu ve kamerayla belirleyecek.\n\n**Zafer'in düzeneğiyle hangi hipotez sınanabilir?**",
["Sürtünmenin az olduğu bir rayda bilye, bırakıldığı yüksekliğe yakın bir yüksekliğe çıkar.","Bilyenin kütlesi arttıkça rayın sağ kolunda daha yükseğe çıkar.",
 "Rayın rengi bilyenin hızını etkiler.","Bilye ne kadar uzun süre tutulursa o kadar yükseğe çıkar."],
[None,"Düzenekte tek bir bilye vardır; kütle değiştirilmemektedir.","Rengin enerjiyle ilgisi yoktur.","Bırakmadan önce tutma süresi bilyenin enerjisini değiştirmez."],
"Düzenekte bilyenin bırakıldığı yükseklik ile öbür kolda ulaştığı yükseklik ölçülebilir. Bu iki yüksekliğin karşılaştırılması, potansiyel enerjinin kinetiğe, sonra yeniden potansiyele dönüşüp dönüşmediğini ve korunup korunmadığını sınar. Diğer hipotezler düzenekteki değişkenlerle sınanamaz.")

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
q("hata bulma","bağlam","kolay",
"Arda, sarkaçla ilgili gözlemini şöyle yazdı: 'Sarkaç en alt noktadan geçerken bütün enerjisi biter; bu yüzden orada bir an durur.'\n\n**Arda'nın yazdığı açıklamadaki hata nedir?**",
["Sarkaç en alt noktada durmaz, en hızlı hâlindedir; potansiyel enerjisi kinetik enerjiye dönüşmüştür.",
 "Sarkacın enerjisi en alt noktada değil, en üst noktada tamamen biter.",
 "Hata yoktur; sarkaç en alt noktada gerçekten durur.",
 "Sarkacın enerjisi yalnız en alt noktada vardır, diğer noktalarda yoktur."],
[None,"En üst noktada sarkaç bir an durur ama potansiyel enerjisi en büyüktür; enerjisi bitmez.","En alt noktada sarkaç en hızlıdır; durmaz.","Sarkacın her noktada enerjisi vardır; yalnız türleri arasındaki pay değişir."],
"Sarkaç inerken potansiyel enerjisi kinetik enerjiye dönüşür; en alt noktada kinetik enerji ve hız en büyüktür. Sarkacın bir an durduğu yerler en uç (en yüksek) noktalardır ve orada enerji potansiyel enerji olarak bulunur. Arda hem durma yerini hem de enerjinin bittiğini söyleyerek iki hata yapmıştır.")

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
CIZ["P38"]=g2(ray_ciz([3,0,2.2,0,1.6],["K","L","M","N","P"],olcek=False,top=0),(5.0,2.3))
q("neden-sonuç","görselli","zor",
"Bir oyuncak araba rayın K noktasından hareketsiz hâlde bırakılıyor. Araba önce M'ye, sonra P'ye kadar çıkıp P'de duruyor ve geri dönüyor; ray ile araba arasında sürtünme vardır.\n\n**Arabanın her tepede bir öncekinden daha alçağa çıkabilmesinin nedeni nedir?**",
["Sürtünme nedeniyle arabanın enerjisinin bir kısmı her yolda ısıya dönüşmektedir.",
 "Araba her inişte kütlesinin bir kısmını kaybetmektedir.",
 "Tepeler alçaldığı için arabanın enerjisi kendiliğinden artmaktadır.",
 "Arabanın enerjisi her inişte tamamen yok olmaktadır."],
[None,"Arabanın kütlesi değişmez.","Enerji kendiliğinden artmaz; araba alçak tepede durduğuna göre enerjisi azalmıştır.","Enerji tamamen yok olsaydı araba M'ye de çıkamazdı; ayrıca enerji yok olmaz."],
"Şemada K, M ve P tepeleri giderek alçalmaktadır; araba her tepede bir öncekinden daha düşük bir yüksekliğe ulaşmıştır. Bu, arabanın kinetik ve potansiyel enerjilerinin toplamının azaldığını gösterir. Azalan enerji yok olmamış, sürtünmeyle ısıya dönüşmüştür. 'Enerji tamamen yok olmaktadır' çeldiricisi korunumu bilmeyen öğrenciyi yakalar.")

# 47
GEM["P39"]=("""Single scene at a bungee-jumping bridge over a river canyon, side view: a jumper in a harness hangs at the lowest point of the fall, upside down, momentarily still, far below the bridge; the thick elastic bungee cord from the bridge to the jumper's ankles is stretched very long and thin. A dashed curved line shows the path from the bridge down to the jumper. Spectators watch from the bridge. No text, letters or numbers.""",[])
q("neden-sonuç","görselli","zor",
"Bir köprüden atlayan bungee sporcusunun en alt noktadaki anı fotoğraflandı; sporcu bu noktada bir an duruyor.\n\n**Bu anda sporcunun köprüdeki çekim potansiyel enerjisinin büyük kısmı nerededir?**",
["Gerilmiş bungee ipinde esneklik potansiyel enerjisi olarak depolanmıştır.","Sporcunun kinetik enerjisi olarak bulunmaktadır.",
 "Sporcu en alçak noktada olduğu için tamamen yok olmuştur.","Köprünün ağırlığına eklenmiştir."],
[None,"Sporcu en alt noktada bir an durduğu için kinetik enerjisi sıfırdır.","Enerji yok olmaz; ip gerildikçe ipte depolanır.","Köprüye enerji aktarımı bu olayın temel dönüşümü değildir."],
"Sporcu düşerken çekim potansiyel enerjisi önce kinetik enerjiye dönüşür. İp gerilmeye başlayınca sporcu yavaşlar ve kinetik enerji ipte esneklik potansiyel enerjisi olarak depolanır. En alt noktada sporcu bir an durur; fotoğraftaki çok gerilmiş ip, enerjinin büyük kısmının burada olduğunu gösterir. Bir kısmı da hava direnciyle ısıya dönüşür. 'Kinetik enerji olarak' çeldiricisi, durma anını gözden kaçıran öğrenciyi yakalar.")

# 48
q("varsayım","bağlam","zor",
"Dünya'da açık havada salınan bir sarkaç, hava direnci yüzünden birkaç dakika içinde duruyor.\n\n**Aynı sarkaç atmosferi olmayan Ay yüzeyinde, sürtünmesi çok az olan bir askıda salındırılsaydı ne gözlenirdi?**",
["Sarkaç çok daha uzun süre, neredeyse aynı yüksekliğe çıkarak salınırdı.",
 "Sarkaç Ay'da hiç salınmazdı; çünkü orada enerji dönüşümü olmaz.",
 "Sarkaç her salınımda bir öncekinden daha yükseğe çıkardı.",
 "Sarkaç Dünya'dakinden daha kısa sürede dururdu."],
[None,"Ay'da da çekim vardır; potansiyel ve kinetik enerji birbirine dönüşür.","Enerji yoktan var olmaz; sarkaç bırakıldığı yükseklikten yükseğe çıkamaz.","Hava direnci olmadığı için enerjinin ısıya dönüşen kısmı azalır; sarkaç daha uzun salınır."],
"Sarkacın Dünya'da durmasının temel nedeni hava direncidir; hareket enerjisinin bir kısmı ısıya dönüşür. Ay'da hava olmadığından bu kayıp ortadan kalkar; askıdaki sürtünme de çok azsa enerji neredeyse kayıpsız dönüşür ve sarkaç çok uzun süre aynı yüksekliğe yakın salınır. 'Ay'da enerji dönüşümü olmaz' çeldiricisi, Ay'da çekim olmadığını sanan öğrenciyi yakalar.")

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
"Fen kulübünden Burak, 'Bir sarkaç bırakıldığı yüksekliğe geri çıkar mı?' sorusunu araştırmak istiyor. Kullanabileceği malzemeler fotoğraflandı.",
[("Burak'ın araştırması için sınanabilir bir hipotez yazınız.","Sürtünme ve hava direnci az olduğunda sarkaç, bırakıldığı yüksekliğe çok yakın bir yüksekliğe çıkar.",2,
  "Hipotezi yazıp sürtünme ya da hava direncine değinmeyen cevap 1 puan alır."),
 ("Fotoğraftaki malzemelerle sarkacı nasıl kurup ölçümleri nasıl yapacağını adım adım yazınız.","1) İpi ayağa bağlayıp ucuna metal topu asmak. 2) Ölçüm çubuğunu sarkacın yanına dikmek. 3) Topu belirli bir yüksekliğe çekip bırakmak. 4) Telefonla çekim yapıp topun öbür tarafta ulaştığı yüksekliği görüntüden okumak. 5) Farklı yüksekliklerde tekrarlayıp tabloya yazmak.",5,
  "Bırakma ve ulaşma yüksekliklerinin ikisinin de ölçüldüğü adımlar yazılmış ama tekrar ya da kayıt adımı yoksa 3 puan; yalnız bırakma yüksekliği ölçülüyorsa 1 puan verilir."),
 ("Ulaşılan yükseklik bırakma yüksekliğinden biraz düşük çıkarsa bunu enerji dönüşümüyle nasıl açıklarsınız?","Hava direnci ve asılma noktasındaki sürtünme, sarkacın enerjisinin bir kısmını ısıya dönüştürür; toplam enerji korunur ama sarkaca kalan potansiyel enerji azalır.",3,
  "Yalnız 'sürtünme' diyen, enerjinin ısıya dönüştüğünü belirtmeyen cevap 1 puan alır.")],"P42")

# O2
CIZ["P43"]=ec(["K","L","M","N"],[[90,60,30,0],[0,30,60,90]],["Potansiyel enerji","Kinetik enerji"],gen=(5.4,3.0))
o("veri yorumlama","orta",
"Bir elma, daldaki K noktasından düşüyor; L, M ve N düşüş sırasında geçtiği noktalardır ve N yerin hemen üstündedir. Elmanın bu noktalardaki enerjileri grafikte gösterilmiştir; hava direnci ihmal ediliyor.",
[("Grafiğe göre elmanın K noktasındaki ve N noktasındaki enerji türlerini karşılaştırınız.","K'de enerjinin tamamı potansiyel enerjidir (90 J), kinetik enerji yoktur. N'de enerjinin tamamı kinetik enerjidir (90 J), potansiyel enerji yoktur.",3,
  "İki noktadan yalnız birini doğru açıklayan 1 puan; ikisini açıklayıp değer okumayan 2 puan alır."),
 ("Her noktadaki toplam enerjiyi hesaplayınız. Bu sonuçtan nasıl bir genellemeye ulaşırsınız?","K: 90 J, L: 60 + 30 = 90 J, M: 30 + 60 = 90 J, N: 90 J. Enerji bir türden ötekine dönüşür ama toplam enerji korunur.",4,
  "Toplamları doğru hesaplayıp genelleme yazmayan 2 puan; yalnız genellemeyi yazan 2 puan alır."),
 ("Hava direnci ihmal edilmeseydi N noktasındaki kinetik enerji nasıl olurdu? Açıklayınız.","90 J'den biraz küçük olurdu; potansiyel enerjinin bir kısmı hava direnciyle ısıya dönüşürdü. Toplam enerji yine korunurdu.",3,
  "'Azalır' deyip nedenini yazmayan 1 puan alır.")],"P43")

# O3
GEM["P44"]=("""Single side-view scene of a small roller coaster in an amusement park, with five small solid dark-grey geometric symbols beside the track, each with a thin leader line (star, triangle, circle, square, diamond). The track starts from a high first hill on the left, drops into a deep valley, rises over a medium second hill, dips into a shallow valley and ends on a flat platform at the right, at ground level. A car with passengers is drawn at the top of the first hill, almost stopped. Star: top of the first hill. Triangle: bottom of the deep valley. Circle: top of the second hill. Square: bottom of the shallow valley. Diamond: on the flat end platform where a short brake section is drawn as a darker strip on the track. No text, letters or numbers.""",[])
o("süreç açıklama","orta",
"Lunaparktaki hız treninin rayı ve bazı noktaları geometrik işaretlerle gösterilmiştir. Vagon yıldızdaki tepeden neredeyse durmuş hâlde harekete geçiyor ve motor kullanılmıyor.",
[("Vagon yıldızdan üçgene ve üçgenden daireye giderken gerçekleşen enerji dönüşümlerini yazınız.","Yıldızdan üçgene: potansiyel enerji kinetik enerjiye dönüşür. Üçgenden daireye: kinetik enerji potansiyel enerjiye dönüşür.",4,
  "İki aralıktan yalnız birini doğru yazan 2 puan alır."),
 ("Vagonun kinetik enerjisinin en büyük olduğu işaret hangisidir? Gerekçesiyle yazınız.","Üçgen; rayın en alçak noktasıdır, potansiyel enerjinin en büyük kısmı burada kinetik enerjiye dönüşmüştür.",3,
  "Üçgeni seçip gerekçe yazmayan 2 puan alır."),
 ("Baklava işaretindeki fren bölümünde vagonun kinetik enerjisi ne olur? Enerjinin korunumuyla açıklayınız.","Frenlerdeki sürtünme vagonun kinetik enerjisini ısıya dönüştürür; vagon yavaşlayıp durur. Enerji yok olmaz, ısı olarak çevreye geçer.",3,
  "Yalnız 'vagon durur' diyen 0 puan; 'ısıya dönüşür' deyip korunuma değinmeyen 2 puan alır.")],"P44")

# O4
CIZ["P45"]=kilcik2("Enerji\nkorunur",["Salınan sarkaç","Kaydıraktan kayan çocuk","Sekip zıplayan top"],["Yukarı atılan top","Sıkıştırılıp bırakılan yay","Frenle duran bisiklet"])
o("model-benzetme","orta",
"Ayten, performans görevi için bir balık kılçığı diyagramı hazırladı. Kılçıklara örnekleri, balığın başına ise ulaştığı genellemeyi yazdı.",
[("Kılçıklardaki 'Salınan sarkaç' ve 'Yukarı atılan top' örneklerinde gerçekleşen enerji dönüşümlerini yazınız.","Sarkaç: inerken potansiyel → kinetik, çıkarken kinetik → potansiyel. Yukarı atılan top: yükselirken kinetik → potansiyel (düşerken potansiyel → kinetik).",4,
  "İki örnekten birini tam yazan 2 puan; ikisini tek yönlü yazan 3 puan alır."),
 ("'Frenle duran bisiklet' örneği diğerlerinden hangi yönüyle ayrılır? Bu örnek balığın başındaki genellemeyi nasıl destekler?","Bu örnekte kinetik enerji potansiyel enerjiye değil, sürtünmeyle ısıya dönüşür. Bisiklet dursa da enerji yok olmaz, ısıya dönüşür; bu da enerjinin korunduğunu gösterir.",4,
  "Farkı yazıp genellemeyle ilişkilendirmeyen 2 puan alır."),
 ("Diyagrama eklenebilecek, kinetik ve potansiyel enerjinin dönüştüğü bir günlük yaşam örneği yazınız.","Örneğin: şelaleden düşen su, trambolinde zıplayan çocuk, salıncakta sallanan çocuk, rampadan inen kaykaycı.",2,
  "Örnek uygun ama dönüşümle ilgisi açık değilse 1 puan verilir.")],"P45")

# O5
o("neden-sonuç","kolay",
"Bir yokuştan aşağı inen otomobilin sürücüsü, yokuş boyunca sık sık fren yapıyor. Yokuşun sonunda durduklarında, otomobilin tekerlek çevresinden sıcaklık yayıldığı fark ediliyor.",
[("Otomobil yokuş aşağı inerken fren yapılmasaydı hızı nasıl değişirdi? Enerji dönüşümüyle açıklayınız.","Hızı artardı; azalan potansiyel enerji kinetik enerjiye dönüşürdü.",3,
  "'Artardı' deyip enerji dönüşümünü yazmayan 1 puan alır."),
 ("Fren yapıldığında otomobilin enerjisinde ne olur? Tekerlek çevresindeki ısınmayla ilişkilendiriniz.","Frendeki sürtünme, enerjinin bir kısmını ısıya dönüştürür; tekerlek çevresindeki ısınma bu ısıdan kaynaklanır.",4,
  "Isınmayı sürtünmeyle açıklayıp enerji dönüşümüne değinmeyen 2 puan alır."),
 ("'Fren yapınca otomobilin enerjisi yok olur.' ifadesini değerlendiriniz.","Yanlıştır; enerji yok olmaz, ısıya dönüşür. Toplam enerji korunur.",3,
  "'Yanlış' deyip gerekçe yazmayan 1 puan alır.")])

# O6
CIZ["P46"]=tbl(["Zemin","Bırakma yüksekliği (cm)","1. sekiş (cm)","2. sekiş (cm)"],[["Beton","100","72","52"],["Tahta parke","100","65","42"],["Halı","100","30","9"]],gen=(5.6,1.7))
o("veri yorumlama","orta",
"Ceyhun, aynı topu üç farklı zemine 100 cm yükseklikten bırakıp sekiş yüksekliklerini ölçtü.",
[("Top hangi zeminde en çok enerji kaybetmiş gibi görünmektedir? Tablodan kanıt gösteriniz.","Halıda; ilk sekişte yalnız 30 cm'ye, ikincide 9 cm'ye çıkmıştır.",3,
  "Halıyı seçip kanıt göstermeyen 2 puan alır."),
 ("Topun 'kaybettiği' görünen enerji nereye gitmiştir?","Çarpışmalarda ısıya ve sese dönüşmüştür; halıda halının liflerinin ezilmesi gibi biçim değişikliklerine de harcanmıştır. Enerji yok olmamıştır.",4,
  "Isı ve sesten yalnız birini yazan 2 puan; 'yok oldu' diyen 0 puan alır."),
 ("Bu deneyde sabit tutulan iki değişkeni yazınız.","Aynı top ve aynı bırakma yüksekliği (ölçüm yöntemi de aynı).",3,
  "Bir değişken yazan 1 puan alır.")],"P46")

# O7 — deney tasarlatan
GEM["P47"]=("""Single top-down view of materials neatly arranged on a white laboratory table, each separate: one long wooden board that can be used as a ramp; three removable covers of the same size for the board (a sheet of glass, a piece of carpet, a sheet of coarse sandpaper); a stack of identical books; a small toy cart; a metre stick; a digital stopwatch; an infrared thermometer. No people, no hands. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","zor",
"Feride, 'Rampanın yüzeyi, rampadan inen arabanın dipteki kinetik enerjisini etkiler mi?' sorusunu araştırmak istiyor. Kullanabileceği malzemeler fotoğraflandı.",
[("Deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: rampanın yüzeyi (cam, halı, zımpara). Bağımlı: arabanın dipteki hızı ya da dipten sonra aldığı yol (kinetik enerji göstergesi). Kontrol: aynı araba, aynı rampa yüksekliği (aynı kitap sayısı), aynı bırakma noktası.",4,
  "Bağımsız ve bağımlı değişkenleri yazan 2 puan; kontrol değişkenlerinden ikisini yazan 2, birini yazan 1 puan daha alır."),
 ("Deneyin adımlarını yazınız.","1) Rampayı aynı sayıda kitapla yükseltip cam kaplamayı takmak. 2) Arabayı tepeden bırakıp dibe varış süresini kronometreyle ya da dipten sonra aldığı yolu metreyle ölçmek. 3) Rampanın yüzeyini termometreyle ölçmek. 4) Aynı işlemleri halı ve zımparayla tekrarlamak; her ölçümü üçer kez yapmak.",4,
  "Yüzey değiştirilip ölçüm yapılan adımlar yazılmış ama yüksekliğin sabit tutulduğu belirtilmemişse 2 puan verilir."),
 ("Sonuçların nasıl çıkmasını beklersiniz? Enerjinin korunumuyla açıklayınız.","Zımparalı yüzeyde araba en yavaş, cam yüzeyde en hızlı iner. Sürtünme arttıkça potansiyel enerjinin daha büyük kısmı ısıya dönüşür, kinetik enerjiye daha az kalır; toplam enerji korunur.",2,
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
  "2 ve 3. bilgilerin her doğru düzeltmesi 1,5 puan, 4. bilginin düzeltmesi 2 puandır; 4. bilgide yalnız 'yok olmaz' yazıp ısıya değinmeyen 1 puan alır."),
 ("Okan'ın posterine eklenebilecek bir genelleme yazınız.","Sarkaçta kinetik ve potansiyel enerji birbirine dönüşür; toplam enerji korunur.",2,
  "Yalnız dönüşümden ya da yalnız korunumdan söz eden 1 puan alır.")],"P48")

# O9
GEM["P49"]=("""Four equal panels in one row at a gymnasium, side view, showing the same girl on the same trampoline during one bounce. Panel 1: she is at the highest point in the air, momentarily still. Panel 2: she is falling, halfway down, with downward motion lines. Panel 3: she is at the lowest point, the trampoline bed stretched deeply, momentarily still. Panel 4: she is shooting upward just above the bed, the bed returning to flat, with upward motion lines. No text, letters or numbers; leave an empty band under the panels.""",["1","2","3","4"])
o("süreç açıklama","orta",
"Trambolinde zıplayan Dilan'ın bir zıplama boyunca dört anı fotoğraflandı.",
[("1. andan 2. ana ve 2. andan 3. ana giderken gerçekleşen enerji dönüşümlerini yazınız.","1→2: çekim potansiyel enerjisi kinetik enerjiye dönüşür. 2→3: kinetik enerji (ve kalan çekim potansiyel enerjisi) trambolinin esneklik potansiyel enerjisine dönüşür.",4,
  "İki aralıktan yalnız birini doğru yazan 2 puan alır."),
 ("3. andan 4. ana giderken hangi dönüşüm olur?","Trambolinde depolanan esneklik potansiyel enerjisi Dilan'ın kinetik enerjisine dönüşür.",3,
  "Dönüşümü ters yazan 0 puan; yalnız 'trambolin fırlatır' diyen 1 puan alır."),
 ("Dilan zıplamayı bırakırsa her zıplamada daha az yükselir. Bunun nedenini açıklayınız.","Her zıplamada enerjinin bir kısmı trambolin yaylarında ve havada ısıya (ve sese) dönüşür; Dilan'a kalan enerji azalır. Enerji yok olmaz.",3,
  "'Enerji azalır' deyip nereye gittiğini yazmayan 1 puan alır.")],"P49")

# O10
CIZ["P50"]=sarkac_ciz(("X","Y","Z"),aci=45,top_at=0)
o("karşılaştırma","kolay",
"Bir sarkaç X noktasından serbest bırakılıyor ve X ile Z arasında salınıyor; Y en alt noktadır. Hava direnci ihmal ediliyor.",
[("Sarkacın potansiyel enerjisinin en büyük olduğu noktaları yazınız.","X ve Z (en yüksek noktalar).",2,
  "Yalnız birini yazan 1 puan alır."),
 ("Sarkaç X'ten Y'ye giderken kinetik ve potansiyel enerjisi nasıl değişir?","Potansiyel enerji azalır, kinetik enerji artar; azalan potansiyel enerji kinetiğe dönüşür.",4,
  "İki değişimi doğru yazıp dönüşümü belirtmeyen 3 puan; tek değişimi yazan 2 puan alır."),
 ("Sarkacın Z noktasına ulaşmasının enerjinin korunumu açısından anlamını yazınız.","Z, X ile aynı yüksekliktedir; sarkaç bırakıldığı yüksekliğe geri çıkmıştır. Bu, enerjinin dönüşürken korunduğunu gösterir.",4,
  "Aynı yüksekliğe değinip korunumla ilişkilendirmeyen 2 puan alır.")],"P50")

# O11
o("neden-sonuç","orta",
"Bisiklet sürmeyi öğrenen Eren, uzun bir yokuştan pedal çevirmeden iniyor ve yokuşun dibinden sonra düz yolda yine pedal çevirmeden bir süre gidip duruyor.",
[("Eren yokuştan inerken hızlanmasını enerji dönüşümüyle açıklayınız.","Eren alçaldıkça çekim potansiyel enerjisi azalır ve kinetik enerjiye dönüşür; hızı artar.",3,
  "'Yokuş aşağı olduğu için' gibi enerjiye değinmeyen cevap 0 puan alır."),
 ("Düz yolda pedal çevirmeden giden bisikletin sonunda durmasının nedenini yazınız.","Tekerlek ile yol arasındaki sürtünme ve hava direnci, kinetik enerjiyi ısıya dönüştürür; kinetik enerji azalır ve bisiklet durur.",4,
  "Sürtünmeyi yazıp enerjinin ısıya dönüştüğünü belirtmeyen 2 puan alır."),
 ("Eren yokuşun daha yüksek bir noktasından inmeye başlasaydı düz yolda daha uzun mu, daha kısa mı yol alırdı? Açıklayınız.","Daha uzun yol alırdı; başlangıçtaki potansiyel enerji büyük olacağı için dipteki kinetik enerji de büyük olur ve tamamen ısıya dönüşmesi daha uzun sürer.",3,
  "'Daha uzun' deyip gerekçe yazmayan 1 puan alır.")])

# O12
GEM["P51"]=("""Three equal panels in one row on an open archery field, side view, showing the same archer and the same arrow. Panel 1: the archer holds the bow with the string pulled far back, aiming straight up into the sky, arrow not yet released. Panel 2: the arrow is flying straight up, high above the archer, with upward motion lines. Panel 3: the arrow is at the very top of its flight, momentarily still, high in the sky. No text, letters or numbers; leave an empty band under the panels.""",["1. an","2. an","3. an"])
o("süreç açıklama","zor",
"Okçu Hakan, okunu dikey olarak yukarı fırlattı. Okun üç farklı anı fotoğraflandı; hava direnci ihmal ediliyor.",
[("1. anda enerji nerede ve hangi türdedir?","Gerilmiş yayda esneklik potansiyel enerjisi olarak depolanmıştır.",2,
  "Yalnız 'potansiyel' deyip türünü yazmayan 1 puan alır."),
 ("Ok 1. andan 3. ana kadar hangi enerji dönüşümlerinden geçer? Sırasıyla yazınız.","Yayın esneklik potansiyel enerjisi okun kinetik enerjisine dönüşür; ok yükselirken kinetik enerji çekim potansiyel enerjisine dönüşür; 3. anda enerjinin tamamı çekim potansiyel enerjisidir.",5,
  "İki dönüşümden yalnız birini doğru yazan 2 puan; sıralamayı karıştıran ama iki dönüşümü de yazan 3 puan alır."),
 ("Ok 3. anda bir an durduğuna göre enerjisi bitmiş midir? Açıklayınız.","Bitmemiştir; ok en yüksek noktada olduğu için enerjisi çekim potansiyel enerjisi olarak bulunur. Ok düşerken bu enerji yeniden kinetiğe dönüşür.",3,
  "'Bitmemiştir' deyip enerji türünü yazmayan 1 puan alır.")],"P51")

# O13
CIZ["P52"]=cizgi_kirik([0,1,2,3,4,5],[40,36,32.4,29.2,26.2,23.6],"Salınım sayısı","Sarkacın ulaştığı yükseklik (cm)",gen=(5.4,3.0))
o("grafik yorumlama","zor",
"Bir öğrenci, sarkacı 40 cm yükseklikten bırakıp sonraki salınımlarda aynı tarafta ulaştığı yükseklikleri grafiğe işledi.",
[("Grafiğe göre sarkacın ulaştığı yükseklik nasıl değişmektedir? Bu değişim sarkacın enerjisi hakkında ne söyler?","Yükseklik her salınımda azalmaktadır (40 cm'den 23,6 cm'ye). Sarkacın kinetik ve potansiyel enerjilerinin toplamı azalmaktadır.",3,
  "Değişimi doğru yazıp enerjiyle ilişkilendirmeyen 2 puan alır."),
 ("Bu değişim enerjinin korunumuyla çelişir mi? Açıklayınız.","Çelişmez; azalan enerji hava direnci ve sürtünmeyle ısıya dönüşür. Sarkaç ve çevresi birlikte düşünüldüğünde toplam enerji korunur.",4,
  "'Çelişmez' deyip ısıya değinmeyen 2 puan alır."),
 ("Sarkacın daha uzun süre salınması için yapılabilecek iki değişiklik öneriniz.","Asılma noktasındaki sürtünmeyi azaltmak (yağlamak, rulman kullanmak); hava direncini azaltmak (daha küçük, düzgün yüzeyli ve ağır top kullanmak ya da havası azaltılmış ortamda salındırmak).",3,
  "Bir uygun öneri yazan 2 puan alır.")],"P52")

# O14 — deney tasarlatan
GEM["P53"]=("""Single side-view scene on a laboratory table: a vertical clear plastic tube about one metre tall is fixed upright on a stand; at its bottom a spring sits inside the tube with a small ball resting on it; a thin rod with a handle can push the spring down. A vertical measuring stick stands right next to the tube. A smartphone on a small tripod faces the tube. No people. No text, letters or numbers readable anywhere.""",[])
o("deney tasarımı","zor",
"Kerem, sıkıştırılmış bir yayın topu yukarı fırlatmasıyla ilgili 'Yay daha çok sıkıştırıldıkça top daha yükseğe çıkar.' hipotezini sınamak istiyor. Hazırladığı düzenek fotoğraflandı.",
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
[("Grafikte diskin potansiyel enerjisinin hep sıfır olmasının nedeni nedir?","Disk düz zeminde kaymaktadır; yüksekliği değişmez ve başlangıç düzeyinde bulunur.",2,
  "Yalnız 'disk yerde' diyen 1 puan alır."),
 ("Diskin kinetik enerjisi nereye gitmiştir? Grafikten kanıt gösteriniz.","Sürtünmeyle ısıya dönüşmüştür; kinetik enerji 120 J'den 0 J'ye inerken ısı 0 J'den 120 J'ye çıkmıştır.",4,
  "Isıya dönüştüğünü yazıp grafikten değer göstermeyen 2 puan alır."),
 ("Bu örnekten enerjinin korunumuyla ilgili hangi genellemeye ulaşılır?","Enerji yok olmaz, başka bir türe dönüşür; her anda kinetik enerji ile ısının toplamı 120 J'dür.",4,
  "Genellemeyi yazıp toplamın sabit olduğunu göstermeyen 2 puan alır.")],"P54")
