KOD="F.8.1.1.1"; AD="Mevsimlerin oluşumuna yönelik tahminlerde bulunur."
from ciz import *
import math, textwrap
from matplotlib.patches import Arc, Polygon, Rectangle, Circle, Ellipse, Wedge

# ---------------------------------------------------------------- bu kazanıma özgü çizim yardımcıları
EG=23.44
def gun_suresi(enlem,dek):
    x=-math.tan(math.radians(enlem))*math.tan(math.radians(dek)); x=max(-1,min(1,x))
    return 2*math.degrees(math.acos(x))/15
def ss_dk(h): s=int(h); d=int(round((h-s)*60/5)*5); s,d=(s+1,0) if d==60 else (s,d); return f"{s} sa {d:02d} dk"
def kure(ax,cx,cy,R,egim=EG,gunes="sol",par=True,isaret=None,isin=True,et_par=True,eksen_et=False,gece=True,fs=8.5):
    """Dünya'nın yandan görünüşü. egim>0: Kuzey Kutbu Güneş'e doğru eğik. isaret: {etiket: enlem}."""
    sg=-1 if gunes=="sol" else 1
    t=math.radians(egim)*sg  # kuzey ucu güneşe doğru
    ux,uy=math.sin(t),math.cos(t)          # eksen yönü
    px,py=uy,-ux                            # eksene dik
    ax.add_patch(Circle((cx,cy),R,fc="#bfe3ff",ec="#1f4f7f",lw=1.4,zorder=2))
    if gece:
        a0=90 if gunes=="sol" else -90
        ax.add_patch(Wedge((cx,cy),R,-90 if gunes=="sol" else 90,90 if gunes=="sol" else 270,fc="#1a237e",alpha=.45,zorder=3,ec="none"))
    ax.plot([cx-1.25*R*ux,cx+1.25*R*ux],[cy-1.25*R*uy,cy+1.25*R*uy],c="#333",lw=1.6,zorder=5)
    ax.text(cx+1.32*R*ux,cy+1.32*R*uy,"K",fontsize=fs,ha="center",va="bottom",weight="bold",zorder=6)
    if par:
        for la,ad,st in ((0,"Ekvator","-"),(EG,"Yengeç Dönencesi","--"),(-EG,"Oğlak Dönencesi","--"),(66.56,"Kuzey Kutup Dairesi",":"),(-66.56,"Güney Kutup Dairesi",":")):
            s=R*math.sin(math.radians(la)); h=R*math.cos(math.radians(la))
            mx,my=cx+s*ux,cy+s*uy
            ax.plot([mx-h*px,mx+h*px],[my-h*py,my+h*py],ls=st,c="#c62828" if la==0 else "#555",lw=1.1,zorder=4)
            if et_par: ax.text(mx+h*px*(1 if gunes=="sol" else -1)*1.04+(.05 if gunes=="sol" else -.05),my+h*py*(1 if gunes=="sol" else -1)*1.04,ad,fontsize=fs-1,va="center",ha="left" if gunes=="sol" else "right",zorder=6)
    for e,la in (isaret or {}).items():
        s=R*math.sin(math.radians(la)); h=R*math.cos(math.radians(la))
        mx,my=cx+s*ux,cy+s*uy; qx,qy=mx-h*px*(1 if gunes=="sol" else -1)*.55,my-h*py*(1 if gunes=="sol" else -1)*.55
        ax.plot(qx,qy,"o",c="#ffeb3b",mec="#333",ms=7,zorder=7); ax.text(qx-.12*R*(1 if gunes=="sol" else -1),qy,e,fontsize=fs+1.5,weight="bold",ha="right" if gunes=="sol" else "left",va="center",zorder=7,color="#b71c1c")
    if isin:
        x0=cx-sg*2.0*R*(-1)
        for k in range(-4,5):
            y=cy+k*R*.22; x1=cx-R*1.05 if gunes=="sol" else cx+R*1.05
            xs=cx-2.1*R if gunes=="sol" else cx+2.1*R
            xe=cx-math.sqrt(max(R*R-(y-cy)**2,0)) if gunes=="sol" else cx+math.sqrt(max(R*R-(y-cy)**2,0))
            ax.annotate("",(xe,y),(xs,y),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=1.1),zorder=1)
def kure_ciz(gen=(4.6,3.2),baslik=None,**k):
    def f(ax):
        kure(ax,0,0,1,**k)
        ax.set_xlim(-2.2,2.2); ax.set_ylim(-1.45,1.5); ax.set_aspect("equal"); ax.axis("off")
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.text(-2.15,1.35,"Güneş ışınları",fontsize=8.5,color="#e65100")
    return (f,gen)
def yorunge4(et=("I","II","III","IV"),aci=(0,90,180,270),ok_yon=1,elips=1.0,en_yakin=None,gen=(5.6,3.4)):
    """Üstten eğik görünüm; eksen hep aynı yöne (sola) eğik. aci=0: Dünya Güneş'in sağında (K.Y.K. Güneş'e eğik → 21 Haziran)."""
    def f(ax):
        A,B=2.6,1.35*elips
        t=np.linspace(0,2*np.pi,300); ax.plot(A*np.cos(t),B*np.sin(t),c="#888",ls="--",lw=1)
        ax.add_patch(Circle((0,0),.35,fc="#ffd54f",ec="#f57f17",lw=1.5,zorder=3)); ax.text(.45,0,"Güneş",ha="left",va="center",fontsize=9)
        for e,a in zip(et,aci):
            r=math.radians(a); x,y=A*math.cos(r),B*math.sin(r)
            ax.add_patch(Circle((x,y),.24,fc="#64b5f6",ec="#1f4f7f",zorder=4))
            ax.add_patch(Wedge((x,y),.24,-90+a+0,90+a,fc="#1a237e",alpha=.45,zorder=5,ec="none"))
            tt=math.radians(EG); ax.plot([x+.38*math.sin(tt),x-.38*math.sin(tt)],[y-.38*math.cos(tt),y+.38*math.cos(tt)],c="#333",lw=1.4,zorder=6)
            ax.text(x-.38*math.sin(tt)-.04,y+.38*math.cos(tt)+.04,"K",fontsize=7.5,weight="bold",zorder=6)
            c_,s_=math.cos(r),math.sin(r); ha="left" if c_>.5 else ("right" if c_<-.5 else "center")
            ax.text(x+.42*c_,y+.5*s_+(.27 if s_>.5 else (-.12 if s_<-.5 else 0)),e,fontsize=11 if len(e)<4 else 9.5,weight="bold",ha=ha,va="center",color="#b71c1c")
        for a in (45,225):
            r1,r2=math.radians(a),math.radians(a+20*ok_yon)
            ax.annotate("",(A*math.cos(r2),B*math.sin(r2)),(A*math.cos(r1),B*math.sin(r1)),arrowprops=dict(arrowstyle="-|>",lw=1.5,color="#444",connectionstyle=f"arc3,rad={.15*ok_yon}"))
        if en_yakin:
            for txt,a in en_yakin: r=math.radians(a); ax.text(A*math.cos(r),-B-.75,txt,fontsize=8.5,ha="center",style="italic")
        L_=max(len(e) for e in et); ax.set_xlim(-3.5-(.17*L_ if L_>3 else 0),3.5+(.17*L_ if L_>3 else 0)); ax.set_ylim(-2.1,2.3); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def _kutu(ax,x,y,t,w=18,fs=9,fc="#e3f2fd",ec="#1565c0"):
    ax.text(x,y,textwrap.fill(t,w),ha="center",va="center",fontsize=fs,bbox=dict(boxstyle="round,pad=.4",fc=fc,ec=ec,lw=1.2),zorder=3)
def agac(ifade):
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
def gunes_yolu(yollar,gen=(5,2.8)):
    """yollar: [(etiket, öğle yüksekliği, doğuş azimut kayması)] — doğu solda değil: güneye bakan gözlemci, doğu solda."""
    def f(ax):
        ax.plot([-3.2,3.2],[0,0],c="#6d4c41",lw=2); ax.add_patch(Rectangle((-3.2,-.35),6.4,.35,fc="#a1887f",ec="none"))
        for e,h,w in yollar:
            t=np.linspace(0,np.pi,100); x=-w*np.cos(t); y=h*np.sin(t); ax.plot(x,y,c="#f9a825",lw=2)
            ax.plot(0,h,"o",c="#f57f17",ms=6); ax.text(.15,h+.08,e,fontsize=11,weight="bold",color="#b71c1c")
        ax.add_patch(Circle((0,.25),.13,fc="#5d4037")); ax.plot([0,0],[0,.12],c="#5d4037",lw=2)
        ax.text(-3.1,-.25,"Doğu",fontsize=9,va="center",color="white",weight="bold"); ax.text(3.1,-.25,"Batı",fontsize=9,va="center",ha="right",color="white",weight="bold")
        ax.text(0,-.25,"Güney",fontsize=9,va="center",ha="center",color="white",weight="bold")
        ax.set_xlim(-3.3,3.3); ax.set_ylim(-.4,max(h for _,h,_ in yollar)+.4); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def vir(c):
    import matplotlib.ticker as mt
    fn,gen=c
    def f(ax): fn(ax); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
def _p01(ax):
    t=math.radians(EG); R=1
    ax.add_patch(Circle((0,0),R,fc="#bfe3ff",ec="#1f4f7f",lw=1.4))
    ax.plot([-2.4,2.4],[0,0],c="#2e7d32",lw=1.4); ax.text(2.35,.08,"1",fontsize=10,weight="bold",ha="right",va="bottom",color="#2e7d32",bbox=dict(boxstyle="circle,pad=.15",fc="#fff9c4",ec="#555"))
    ax.plot([0,0],[-1.45,1.45],c="#1565c0",ls="--",lw=1.2); ax.text(-.3,1.38,"2",fontsize=10,weight="bold",color="#1565c0",bbox=dict(boxstyle="circle,pad=.15",fc="#fff9c4",ec="#555"))
    ax.plot([-1.45*math.sin(t),1.45*math.sin(t)],[-1.45*math.cos(t),1.45*math.cos(t)],c="#333",lw=1.8); ax.text(1.5*math.sin(t)+.12,1.4*math.cos(t),"3",fontsize=10,weight="bold",bbox=dict(boxstyle="circle,pad=.15",fc="#fff9c4",ec="#555"))
    ax.plot([-math.cos(t),math.cos(t)],[math.sin(t),-math.sin(t)],c="#c62828",lw=1.4); ax.text(math.cos(t)+.08,-math.sin(t)-.05,"4",fontsize=10,weight="bold",color="#c62828",bbox=dict(boxstyle="circle,pad=.15",fc="#fff9c4",ec="#555"))
    ax.add_patch(Arc((0,0),1.9,1.9,theta1=90-EG,theta2=90,color="#6a1b9a",lw=1.4)); ax.text(.2,1.02,"x",fontsize=11,color="#6a1b9a",weight="bold")
    ax.add_patch(Arc((0,0),1.3,1.3,theta1=-EG,theta2=0,color="#e65100",lw=1.4)); ax.text(.75,-.17,"y",fontsize=11,color="#e65100",weight="bold")
    ax.set_xlim(-2.5,2.5); ax.set_ylim(-1.6,1.7); ax.set_aspect("equal"); ax.axis("off")
CIZ["P01"]=(_p01,(4.2,2.9))
q("kavram_tanima","görselli","kolay",
"Dünya'nın eksen eğikliğini anlatan bir posterde Dünya modeli üzerine dört çizgi ve iki açı çizilmiştir. 1 numaralı çizgi Dünya'nın Güneş etrafındaki dolanma düzlemini, 4 numaralı çizgi Ekvator'u göstermektedir.\n\n**Posterde Dünya'nın eksen eğikliği olan 23° 27'lik açı hangi harfle, dönme ekseni hangi numarayla gösterilmiştir?**",
["x ve 3","y ve 3","x ve 2","y ve 4"],
[None,"y, Ekvator ile dolanma düzlemi arasındaki açıdır; büyüklüğü de 23° 27' olsa da eksen eğikliği eksenin dik doğruyla yaptığı açı olarak tanımlanır.",
 "2 numaralı kesikli çizgi dolanma düzlemine dik doğrudur; Dünya bu çizgi çevresinde değil 3 numaralı eksen çevresinde döner.",
 "4 numaralı çizgi Ekvator'dur; dönme ekseni Ekvator'a diktir ve kutuplardan geçer."],
"Dönme ekseni Dünya'nın kutuplarından geçen ve Ekvator'a dik olan çizgidir; posterde 3 numarayla gösterilmiştir. Eksen eğikliği, dönme ekseni ile dolanma düzlemine dik doğru (2) arasındaki açıdır; bu da x'tir. y açısı da 23° 27'dir ama bu açı Ekvator düzlemi ile dolanma düzlemi arasındadır; eksen eğikliği olarak tanımlanan açı değildir.","P01",kurgu="KG12",islev="Öğrenci çizgi ve açıların model üzerindeki yeri bilgisini yalnız görselden alır.")
# 2
CIZ["P02"]=yorunge4(et=("I","II","III","IV"),aci=(0,90,180,270))
q("cizim_yorumlama","görselli","kolay",
"Bir planetaryum gösterisinde Dünya'nın Güneş çevresindeki yörüngesinde dört konumu, ekseni hep aynı yöne eğik olacak biçimde gösteriliyor. Gece yaşanan yarı koyu renkle boyanmıştır.\n\n**Gösterideki konumlardan hangisinde Kuzey Yarım Küre'de yaz mevsimi başlar?**",
["I","II","III","IV"],
[None,"II'de eksen Güneş'e doğru da ters yöne de eğik değildir; bu konumda ekinoks yaşanır.",
 "III'te Kuzey Kutbu Güneş'ten uzağa eğiktir; Kuzey Yarım Küre'de kış başlar.",
 "IV'te de eksen Güneş'e göre yana eğiktir; bu konum ekinokslardan birini gösterir."],
"Kuzey Yarım Küre'de yaz, Kuzey Kutbu'nun Güneş'e doğru eğik olduğu konumda (21 Haziran) başlar. Gösteride eksen hep sola eğiktir; Dünya Güneş'in sağındaki I konumundayken eksenin K ucu Güneş'e bakar. III'te ise aynı eğiklik Kuzey Kutbu'nu Güneş'ten uzaklaştırır ve Kuzey Yarım Küre'de kış başlar. II ve IV konumlarında eksen Güneş'e göre yana eğik olduğundan gece ile gündüz her yerde eşittir.","P02",sira=True,dogru="I")
# 3
CIZ["P03"]=tablo(["Geliş açısı","Aydınlanan kare","Sıcaklık artışı (10 dk)"],
                 [["90°","4","6,0 °C"],["60°","5","5,2 °C"],["45°","6","4,3 °C"],["30°","8","3,0 °C"]],gen=(4.6,1.9))
q("veri_yorumlama","tablolu","orta",
"Selim, aynı el fenerini kareli siyah bir kâğıda her seferinde aynı uzaklıktan, farklı açılarla tutuyor. Her denemede aydınlanan kare sayısını sayıyor ve kâğıdın altına yerleştirdiği termometreyle 10 dakikadaki sıcaklık artışını ölçüyor.\n\n**Selim'in ölçüm tablosundan çıkarılabilecek sonuç aşağıdakilerden hangisidir?**",
["Işık yüzeye dike yakın geldikçe daha küçük alana yayılır ve yüzey daha çok ısınır.",
 "Işık yüzeye eğik geldikçe daha büyük alanı aydınlattığı için yüzey daha çok ısınır.",
 "Aydınlanan alan değişse de yüzeyin ısınması değişmez.",
 "Fenerin geliş açısı küçüldükçe fenerin verdiği toplam ışık azalır."],
[None,"Aydınlanan alan büyürken sıcaklık artışı azalmıştır; büyük alan aynı ışığın daha seyrek dağılması demektir.",
 "Sıcaklık artışı 6,0 °C'den 3,0 °C'ye düşmüştür; ısınma değişmiştir.",
 "Fener ve uzaklık aynıdır; toplam ışık değişmez, yalnız yayıldığı alan değişir."],
"Tabloda geliş açısı 90°'den 30°'ye indikçe aydınlanan kare sayısı 4'ten 8'e çıkarken sıcaklık artışı 6,0 °C'den 3,0 °C'ye düşmüştür. Fenerden çıkan ışık aynıdır; açı küçülünce bu ışık daha geniş alana yayılır ve birim alana düşen enerji azalır. Bu yüzden ışığın dike yakın geldiği yüzey daha çok ısınır; bu, mevsimlerin oluşumundaki temel etkendir. B seçeneği daha büyük aydınlanan alanı daha çok enerji sanan öğrencinin seçeneğidir.","P03")
# 4
def _p04(ax):
    ay=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]; dek=[-20.1,-11.2,0,11.6,20.1,23.4,20.4,12.1,0,-11.5,-20.2,-23.4]
    ax.plot(ay,[gun_suresi(40,d) for d in dek],"-o",ms=4,label="K şehri"); ax.plot(ay,[gun_suresi(-38,d) for d in dek],"-s",ms=4,label="L şehri")
    ax.axhline(12,c="#777",ls=":",lw=1); ax.set_ylabel("Gündüz süresi (saat)"); ax.set_ylim(8,16.5); ax.set_yticks(range(8,17,2)); ax.grid(alpha=.3)
    ax.legend(fontsize=8.5,loc="upper right"); ax.tick_params(axis="x",labelsize=8.5); ax.spines[["top","right"]].set_visible(False)
CIZ["P04"]=(_p04,(5.6,3.0))
q("grafik_yorumlama","grafikli","zor",
"Bir havayolu şirketinin pilotu, düzenli uçtuğu K ve L şehirlerinde her ayın 21'inde gündüz süresini not ediyor ve verileri grafiğe dönüştürüyor.\n\n**Pilotun grafiğine göre L şehri hangi yarım kürededir ve Haziran ayında bu şehirde hangi mevsim yaşanır?**",
["Güney Yarım Küre — kış","Kuzey Yarım Küre — yaz","Güney Yarım Küre — yaz","Kuzey Yarım Küre — kış"],
[None,"Haziran'da gündüzü yılın en uzun olan şehir K'dir; L'de bu ayda gündüz en kısadır.",
 "Yarım küre doğru bulunmuş ama Haziran'da L'de gündüzler en kısa olduğu için kış yaşanır.",
 "Kuzey Yarım Küre'de Haziran'da gündüzler uzundur; L'nin verisi buna uymaz."],
"Grafikte L şehrinde gündüz süresi Haziran'da yaklaşık 9,4 saatle en kısa, Aralık'ta en uzundur. Bu, L'nin Güney Yarım Küre'de olduğunu gösterir; çünkü 21 Haziran'da Güney Yarım Küre Güneş'ten uzağa eğiktir. Gündüzlerin kısa, güneş ışınlarının eğik geldiği bu dönemde L'de kış yaşanır. C seçeneği yarım küreyi doğru bulup mevsimi Kuzey Yarım Küre'ye göre söyleyen öğrencinin seçeneğidir.","P04")
# 5
GEM["P05"]=("""One panel, a school science lab table seen from the front at eye level. A bright desk lamp with a bare bulb stands in the middle of the table. To its left and to its right, at exactly equal distances from the bulb, two identical small matte black cardboard squares are held by identical clamp stands. The LEFT card faces the bulb squarely (its surface perpendicular to the line to the bulb). The RIGHT card is tilted so it is almost horizontal, so the light hits it at a very low, grazing angle. A small identical stick thermometer is taped to the back of each card. A wooden ruler lies on the table between the lamp and each stand to show the distances are equal. No people, no text, no numbers.""",["1. kart","2. kart"])
q("deney_tasarimi","görselli","kolay",
"Defne, ışığın yüzeye geliş açısının yüzeyin ısınmasına etkisini araştırmak için laboratuvarda bir düzenek kuruyor. On dakika sonra kartların arkasındaki termometreleri okuyacak.\n\n**Defne'nin düzeneğinde değiştirdiği değişken aşağıdakilerden hangisidir?**",
["Kartların ışığa göre duruş açısı","Kartların lambaya olan uzaklığı","Kartların rengi","Kartların sıcaklığı"],
[None,"Görselde cetveller iki kartın lambaya eşit uzaklıkta olduğunu gösterir; uzaklık sabit tutulmuştur.",
 "İki kart da özdeş siyah karttır; renk kontrol değişkenidir.",
 "Sıcaklık, deney sonunda termometreden okunan bağımlı değişkendir; Defne bunu değiştirmez, ölçer."],
"Düzenekte iki kart özdeştir, aynı lambaya eşit uzaklıkta durur ve aynı termometrelerle ölçülür. Farklı olan tek şey kartların duruşudur: 1. kart lambaya dik bakarken 2. kart yatırılarak tutulmuştur, ışık ona eğik gelir. Bu yüzden değiştirilen (bağımsız) değişken geliş açısıdır; sıcaklık ise ölçülen (bağımlı) değişkendir. D seçeneği bağımlı ile bağımsız değişkeni karıştıran öğrencinin seçeneğidir.","P05",kurgu="KG11",islev="Öğrenci kartların ışığa göre duruşu bilgisini yalnız görselden alır.")
# 6
def _p06(ax):
    for p,(x0,ang,et) in enumerate(((0,90,"1. durum"),(7.5,30,"2. durum"))):
        for i in range(7): ax.plot([x0+i,x0+i],[0,-.25],c="#999",lw=.6)
        ax.add_patch(Rectangle((x0,-.25),6.5,.25,fc="#eeeeee",ec="#888"))
        for i in range(14): ax.plot([x0+i*.5,x0+i*.5],[-.25,0],c="#bbb",lw=.5)
        w=1.0; L=2.0/math.sin(math.radians(ang)) if ang!=90 else 2.0
        cx=x0+3.25; a=math.radians(ang)
        bx,by=math.cos(a),math.sin(a)
        p1=(cx-L/2*(1 if ang==90 else 1)+0,0)
        half=w/math.sin(a)
        left,right=cx-half,cx+half
        d=3.2
        poly=[(left,0),(right,0),(right-d*bx,d*by),(left-d*bx,d*by)] if ang!=90 else [(left,0),(right,0),(right,d),(left,d)]
        ax.add_patch(Polygon(poly,fc="#fff176",ec="#f9a825",alpha=.85))
        ax.plot([left,right],[0,0],c="#e65100",lw=4)
        ax.text(cx,-.65,f"{et}: aydınlanan şerit {int(round(2*half/.5))} kare",ha="center",fontsize=9)
    ax.set_xlim(-.3,14.3); ax.set_ylim(-1.0,3.4); ax.set_aspect("equal"); ax.axis("off")
CIZ["P06"]=(_p06,(5.8,2.0))
q("model_benzetme","görselli","orta",
"Coğrafya öğretmeni, genişliği eşit iki ışık demetinin kareli bir şeride iki farklı açıyla geldiği bir model çiziyor. Bu modelle Türkiye'de yaz ve kış mevsimlerini karşılaştırmak istiyor.\n\n**Öğretmenin modelinde Türkiye'deki kış mevsimini temsil eden durum ve bunun gerekçesi hangi seçenekte doğru verilmiştir?**",
["2. durum; aynı ışık daha geniş alana yayıldığı için birim yüzeye düşen enerji azdır.",
 "1. durum; ışık küçük alana toplandığı için birim yüzeye düşen enerji azdır.",
 "2. durum; ışık daha geniş alanı aydınlattığı için yüzeye düşen toplam enerji azdır.",
 "1. durum; ışık yüzeye dik geldiği için Dünya Güneş'ten uzaktadır."],
[None,"Küçük alana toplanan ışık birim yüzeye daha çok enerji aktarır; bu yaz mevsimini temsil eder.",
 "Durum doğru seçilmiş ama gerekçe yanlıştır; iki demet de aynı genişlikte olduğundan toplam enerji aynıdır, değişen birim yüzeye düşen enerjidir.",
 "Işığın geliş açısı Dünya ile Güneş arasındaki uzaklıkla ilgili değildir; mevsimler uzaklıkla açıklanmaz."],
"İki ışık demeti eşit genişlikte olduğu için aynı miktarda enerji taşır. 1. durumda ışık yüzeye dik gelip 4 karelik dar bir şeride, 2. durumda eğik gelip 8 karelik geniş bir şeride yayılır. Kışın güneş ışınları Türkiye'ye daha eğik geldiğinden 2. durum kışı temsil eder; birim yüzeye düşen enerji yarıya iner. C seçeneği doğru durumu seçse de farkı toplam enerjiye bağladığı için yanlıştır.","P06")
# 7
GEM["P07"]=("""Two panels side by side, same calendar day, each a simple everyday outdoor scene. Panel 1: a sunny sandy beach in Australia with a eucalyptus tree; a family in summer clothes and sunhats, one child holding a small decorated New Year pine-tree ornament, sea and bright high sun. Panel 2: a snowy street in the eastern Turkish city of Kars with low wooden houses with snow-covered roofs, a child in a thick winter coat, scarf and gloves building a snowman, low pale sun near the horizon. No text, no numbers, no flags with writing.""",["Avustralya'dan bir sahil","Kars'tan bir sokak"])
q("neden_sonuc","görselli","orta",
"Kars'ta yaşayan Can, Avustralya'daki kuzeni Emre ile 21 Aralık'ta görüntülü konuşuyor. İkisi de bulundukları yerden birer fotoğraf paylaşıyor.\n\n**İki fotoğraftaki durumun farklı olmasının nedeni aşağıdakilerden hangisidir?**",
["Eksen eğikliği nedeniyle bu tarihte Güney Yarım Küre'nin Güneş'e doğru eğik olması",
 "Bu tarihte Avustralya'nın Güneş'e Türkiye'den çok daha yakın olması",
 "Avustralya'da yıl boyunca güneş ışınlarının dik gelmesi",
 "Bu tarihte Dünya'nın kendi ekseni etrafında dönmeyi durdurması"],
[None,"Dünya'nın çapı Güneş'e olan uzaklık yanında çok küçüktür; iki ülke arasındaki uzaklık farkı mevsimleri belirleyemez.",
 "Güneş ışınları yalnız dönenceler arasındaki bölgelere yılın belirli günlerinde dik gelir; Avustralya'da da mevsimler yaşanır.",
 "Dünya kendi ekseni etrafında dönmeyi hiç durdurmaz; gece ve gündüz her gün yaşanır."],
"Avustralya'dan paylaşılan fotoğrafta yaz, Kars'tan paylaşılanda kış yaşanmaktadır. 21 Aralık'ta Dünya'nın ekseni Güney Yarım Küre'yi Güneş'e doğru eğik tutar; güneş ışınları Oğlak Dönencesi'ne dik gelir ve Güney Yarım Küre'de yaz başlar. Aynı tarihte Kuzey Yarım Küre'ye ışınlar eğik gelir ve kış başlar. B seçeneği yaygın uzaklık yanılgısıdır.","P07")
# 8
q(tip="neden_sonuc",kalip="bağlam",z="kolay",kurgu="KG15",
k="Kuş gözlemcisi Nil, kutup sumrusu adlı göçmen kuşu izliyor. Bu kuş Haziran'da Kuzey Kutbu çevresinde, Aralık'ta ise Antarktika kıyılarında besleniyor. İki bölge arasında her yıl on binlerce kilometre uçuyor.\n\n**Kuşun bu yolculukla sağladığı üstünlük aşağıdakilerden hangisidir?**",
s=["Yılda iki kez uzun gündüzlü yaz dönemi yaşaması","Yıl boyunca Güneş'e en yakın bölgede kalması","Yılda iki kez uzun geceli kış dönemi yaşaması","Yıl boyunca gece ile gündüzü eşit yaşaması"],
cel=[None,"Mevsimleri Güneş'e uzaklıkla açıklar; iki kutup bölgesi de Güneş'e Dünya'nın öteki yerlerinden belirgin biçimde yakın değildir.",
"Yarım kürelerin mevsimlerini tersine çevirir; Haziran'da Kuzey, Aralık'ta Güney Yarım Küre'de yaz yaşanır.",
"Gece ile gündüzün eşitliğini kutuplara taşır; bu durum yıl boyunca yalnız Ekvator'da görülür."],
coz="Haziran'da Kuzey Yarım Küre Güneş'e doğru eğiktir; Kuzey Kutbu çevresinde yaz yaşanır ve gündüzler çok uzundur. Aralık'ta ise Güney Yarım Küre Güneş'e doğru eğiktir; bu kez Antarktika'da yaz ve uzun gündüzler vardır. Kuş, mevsimlere göre yarım küre değiştirerek bir yılda iki yaz geçirir. Uzun gündüzler ona beslenmek için daha çok zaman kazandırır.")

# 9
CIZ["P08"]=kure_ciz(egim=-EG,isaret={"K":70,"L":40,"M":0,"N":-23.44},et_par=False)
q("cizim_yorumlama","görselli","orta",
"Bir astronomi kulübü, 21 Aralık'ta Dünya'nın Güneş'e göre durumunu bir modelde gösteriyor ve modelin üzerinde K, L, M ve N noktalarını işaretliyor.\n\n**Bu tarihte öğle vakti birim yüzeye en çok güneş enerjisi düşen nokta hangisidir?**",
["N","M","L","K"],
[None,"Ekvator'a ışınlar yalnız 21 Mart ve 23 Eylül'de dik gelir; 21 Aralık'ta ışınlar Ekvator'a biraz eğik gelir.",
 "L Kuzey Yarım Küre'dedir; 21 Aralık'ta bu yarım küreye ışınlar eğik gelir.",
 "K Kuzey Kutup Dairesi'nin kuzeyindedir; bu tarihte orada 24 saat gece yaşanır."],
"Modelde Kuzey Kutbu Güneş'ten uzağa eğiktir; bu 21 Aralık durumudur. Güneş ışınları bu tarihte Oğlak Dönencesi'ne dik gelir; modelde bu paralelde N noktası vardır. Işınların dik geldiği yerde aynı ışık en küçük alana düştüğü için birim yüzeye düşen enerji en fazladır. M seçeneği, Ekvator'u her zaman en çok enerji alan yer sanan öğrencinin seçeneğidir.","P08")
# 10
CIZ["P09"]=kure_ciz(egim=EG)
q("onculu","görselli","zor",
"Bir öğretmen, Dünya'nın yılın belirli bir gündeki konumunu gösteren modeli tahtaya çiziyor. Modelde gece yaşanan yarı koyu renkle boyanmıştır.\n\nI. Kuzey Kutup Dairesi'nin kuzeyindeki yerlerde 24 saat gündüz yaşanır.\nII. Ekvator'da gece ve gündüz süreleri eşittir.\nIII. Güney Yarım Küre'de gündüzler gecelerden uzundur.\n\n**Öğretmenin modelindeki gün için yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; Ekvator her tarihte yarısı aydınlık, yarısı karanlık kalır.",
 None,
 "III yanlıştır; Güney Yarım Küre Güneş'ten uzağa eğik olduğu için orada geceler uzundur.",
 "I de doğrudur; Kuzey Kutup Dairesi'nin kuzeyi modelde tamamen aydınlık bölgededir."],
"Modelde Kuzey Kutbu Güneş'e doğru eğiktir; bu, 21 Haziran durumudur. Kuzey Kutup Dairesi'nin kuzeyi Dünya dönse de aydınlık bölgeden çıkmaz ve 24 saat gündüz yaşanır (I). Ekvator'un tam yarısı aydınlık kaldığından orada gece ile gündüz eşittir (II). Güney Yarım Küre'deki paralellerin büyük kısmı karanlık bölgededir; bu yüzden orada geceler gündüzlerden uzundur ve III yanlıştır.","P09",sira=True,dogru="I ve II")
# 11
CIZ["P10"]=kure_ciz(egim=0,baslik="Ekseni eğik olmayan hayalî bir Dünya")
q("varsayim","görselli","zor",
"Bir bilim kurgu dizisinde, dönme ekseni dolanma düzlemine tam dik olan hayalî bir gezegen anlatılıyor. Gezegen Dünya ile aynı uzaklıkta, aynı sürede Güneş'in çevresinde dolanıyor.\n\n**Dizideki gezegenle ilgili hangi tahmin doğrudur?**",
["Her yerde yıl boyunca gece ve gündüz süreleri eşit olur, belirgin mevsimler oluşmaz.",
 "Kuzey Yarım Küre'de yıl boyunca yaz, Güney Yarım Küre'de yıl boyunca kış yaşanır.",
 "Gezegenin her yerine güneş ışınları yıl boyunca dik gelir.",
 "Mevsimler yine oluşur, ancak her mevsim iki kat uzun sürer."],
[None,"Eksen dik olduğunda iki yarım küre Güneş'e göre aynı durumdadır; biri sürekli yazı, öteki sürekli kışı yaşamaz.",
 "Işınlar yalnız Ekvator'a dik gelir; kutuplara doğru gidildikçe eğik gelmeye devam eder.",
 "Mevsimlerin oluşması eksen eğikliğine bağlıdır; dolanma süresi aynı olduğundan mevsimlerin uzaması söz konusu değildir."],
"Çizimde eksen dik olduğu için aydınlık ile karanlığı ayıran çizgi her zaman kutuplardan geçer; bu, bütün paralellerin yarısının aydınlık kalması ve her yerde gece ile gündüzün eşit olması demektir. Işınların dik geldiği yer de yıl boyunca hep Ekvator olur; bir yere düşen enerji yıl içinde değişmez ve belirgin mevsimler oluşmaz. C seçeneği Ekvator'daki durumu bütün gezegene genelleyen öğrencinin seçeneğidir.","P10")
# 12
q("varsayim","bağlam","orta",
"Bir gezegen bilimci, öğrencilerine \"Dünya'nın eksen eğikliği 23° 27' yerine yalnız 10° olsaydı Türkiye'de ne değişirdi?\" diye soruyor.\n\n**Bu soruya verilebilecek en doğru cevap aşağıdakilerden hangisidir?**",
["Yaz ile kış arasındaki sıcaklık ve gündüz süresi farkları azalırdı.",
 "Yaz ile kış arasındaki sıcaklık farkı artardı.",
 "Türkiye'de mevsimler tersine döner, Haziran'da kış yaşanırdı.",
 "Türkiye'de yıl boyunca 24 saat gündüz yaşanırdı."],
[None,"Eksen eğikliği azalınca güneş ışınlarının geliş açısı yıl içinde daha az değişir; fark artmaz, azalır.",
 "Eksen yine aynı yöne eğik kalacağı için mevsimlerin sırası değişmez.",
 "Eksen eğikliği azalınca kutup dairelerinin kapladığı alan küçülür; Türkiye'de 24 saat gündüz oluşmaz."],
"Mevsimler arasındaki farkı, yıl içinde güneş ışınlarının geliş açısının ve gündüz süresinin ne kadar değiştiği belirler. Eksen eğikliği azalsaydı ışınların dik geldiği paraleller Ekvator'a yaklaşır, Türkiye'de yaz ile kıştaki geliş açıları birbirine yakın olurdu. Bu yüzden yaz ile kış arasındaki sıcaklık ve gündüz süresi farkları azalır, mevsimler daha az belirgin olurdu.")
# 13
CIZ["P11"]=tablo(["Şehir","Yaklaşık enlem","21 Haziran'da gündüz süresi"],
                 [["Singapur","1° Kuzey",ss_dk(gun_suresi(1,EG))],["Antalya","37° Kuzey",ss_dk(gun_suresi(37,EG))],["Oslo","60° Kuzey",ss_dk(gun_suresi(60,EG))],["Melbourne","38° Güney",ss_dk(gun_suresi(-38,EG))]],gen=(5.2,1.9))
q("veri_yorumlama","tablolu","orta",
"Bir gezi rehberi, turistlere 21 Haziran'da dört farklı şehirde gündüzün ne kadar sürdüğünü gösteren bir tablo hazırlıyor.\n\n**Rehberin tablosuna göre aşağıdaki çıkarımlardan hangisi doğrudur?**",
["Bu tarihte Kuzey Yarım Küre'de Ekvator'dan uzaklaştıkça gündüz süresi uzar.",
 "Bu tarihte bütün şehirlerde gündüz süresi geceden uzundur.",
 "Gündüz süresi yalnız şehrin Ekvator'a uzaklığına bağlıdır; yarım küre fark etmez.",
 "Bu tarihte Ekvator'a yakın şehirlerde gündüz en uzundur."],
[None,"Melbourne'da gündüz yaklaşık 9 saat 20 dakikadır; gece daha uzundur.",
 "Antalya ve Melbourne Ekvator'a hemen hemen eşit uzaklıktadır ama gündüz süreleri çok farklıdır; yarım küre belirleyicidir.",
 "Singapur'da gündüz yaklaşık 12 saatle Antalya ve Oslo'dan kısadır."],
"Tabloda Kuzey Yarım Küre'deki şehirler Ekvator'dan uzaklaştıkça (Singapur → Antalya → Oslo) gündüz süresi yaklaşık 12 saatten 14,5 ve 18,5 saate çıkmaktadır. Bunun nedeni, 21 Haziran'da Kuzey Yarım Küre'nin Güneş'e doğru eğik olmasıdır. Güney Yarım Küre'deki Melbourne'da ise aynı gün gündüz yaklaşık 9 saat 20 dakikadır. C seçeneği, Antalya ile Melbourne'un yakın enlemlerde olmasına rağmen çok farklı gündüz süreleri olduğunu gözden kaçırır.","P11")
# 14
def _p12(ax):
    ay=["21 Mar","21 Nis","21 May","21 Haz","21 Tem","21 Ağu","21 Eyl","21 Eki","21 Kas","21 Ara","21 Oca","21 Şub"]
    dek=[0,11.6,20.1,23.4,20.4,12.1,0.5,-11.5,-20.2,-23.4,-20.1,-11.2]
    ax.bar(range(12),[90-40+d for d in dek],color="#ffb74d",ec="#333",width=.65)
    ax.set_xticks(range(12)); ax.set_xticklabels(ay,rotation=45,fontsize=8.5); ax.set_ylabel("Öğle vakti Güneş'in\nufuktan yüksekliği (°)"); ax.set_ylim(0,80)
    ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",alpha=.3)
CIZ["P12"]=(_p12,(5.6,3.0))
q("grafik_yorumlama","grafikli","kolay",
"Ankara'daki bir okulun bahçesinde bayrak direğinin gölgesini inceleyen öğrenciler, her ayın 21'inde öğle vakti Güneş'in ufuktan yüksekliğini bir uygulamadan bulup grafiğe işliyor.\n\n**Grafiğe göre bayrak direğinin öğle vakti gölgesi hangi tarihte en uzun olur?**",
["21 Aralık","21 Haziran","21 Mart","21 Eylül"],
[None,"21 Haziran'da Güneş en yüksektedir; ışınlar dike en yakın açıyla geldiği için gölge en kısadır.",
 "21 Mart'ta Güneş'in yüksekliği orta değerdedir; gölge en uzun değildir.",
 "21 Eylül'de de Güneş'in yüksekliği 21 Mart'takine yakındır; gölge en uzun değildir."],
"Güneş ufka ne kadar yakınsa ışınlar o kadar eğik gelir ve gölge o kadar uzar. Grafikte öğle yüksekliği en küçük değerine, yaklaşık 27°'ye, 21 Aralık'ta iner; bu tarihte gölge yılın en uzun hâlindedir. B seçeneği yüksekliği en büyük olan tarihi en uzun gölgeyle eşleştiren, ilişkiyi ters kuran öğrencinin seçeneğidir.","P12")
# 15
GEM["P13"]=("""Two panels side by side showing the same house with a flat roof and the same single solar panel on an adjustable metal frame on the roof, side view, the Sun drawn at the top left. Panel 1 (summer): the Sun is HIGH in the sky; the solar panel is tilted only slightly from horizontal (about 15 degrees), facing the Sun, so the sunlight hits it perpendicularly; a few straight parallel sunbeams from the Sun meet the panel at a right angle. Panel 2 (winter): the Sun is LOW near the horizon on the left; the same panel is tilted steeply (about 60 degrees from horizontal), facing the low Sun, so the sunlight again hits it perpendicularly; parallel sunbeams meet it at a right angle. Snow on the roof edge in panel 2, green tree next to the house in panel 1. No text, no numbers.""",["Yaz ayarı","Kış ayarı"])
q("karar_tercih","görselli","orta",
"Bir elektrik teknisyeni, müşterisinin evinin çatısına eğimi ayarlanabilen bir güneş paneli kuruyor. Müşterisine panelin eğimini yaz ve kış aylarında farklı ayarlamasını öneriyor.\n\n**Teknisyenin kış ayarında paneli daha dik konuma getirmesinin amacı aşağıdakilerden hangisidir?**",
["Güneş ufka yakınken ışınların panele dike yakın açıyla gelmesini sağlamak",
 "Panelin Güneş'e olan uzaklığını azaltarak daha çok enerji almasını sağlamak",
 "Panelin üzerine düşen gölgeyi uzatarak paneli soğuk havadan korumak",
 "Kışın gündüz süresini uzatmak"],
[None,"Panelin eğimini değiştirmek Güneş'e olan uzaklığı fark edilir biçimde değiştirmez; enerji artışı geliş açısıyla ilgilidir.",
 "Gölgeyi uzatmak amaç değildir; amaç panele düşen ışığın birim yüzeye daha çok enerji aktarmasıdır.",
 "Gündüz süresi Dünya'nın konumuna bağlıdır; panelin eğimi gündüz süresini değiştiremez."],
"Kışın Güneş öğle vakti bile ufka yakın olduğundan ışınlar yatay bir yüzeye çok eğik gelir ve birim yüzeye düşen enerji azalır. Teknisyenin kış ayarında panel dikleştirilmiş ve alçaktaki Güneş'e döndürülmüştür; böylece ışınlar panele dik açıyla gelir. Yazın Güneş yüksekte olduğu için panel daha yatık tutulur. B seçeneği mevsimleri uzaklıkla açıklayan yanılgıya dayanır.","P13")
# 16
CIZ["P14"]=yorunge4(et=("K","L","M","N"),aci=(180,90,0,270))
q("surec_siralama","görselli","zor",
"Bir fen kitabındaki çizimde Dünya'nın yörüngesindeki dört konumu K, L, M ve N harfleriyle karışık olarak adlandırılmıştır. Dünya, oklarla gösterilen yönde dolanmaktadır.\n\n**21 Aralık'taki konumdan başlayarak Dünya'nın bu konumlardan geçiş sırası aşağıdakilerden hangisidir?**",
["K, N, M, L","K, L, M, N","M, L, K, N","M, N, K, L"],
[None,"Sıralama doğru konumdan başlıyor ama okların gösterdiği dolanma yönünün tersine ilerliyor.",
 "M konumunda Kuzey Kutbu Güneş'e eğiktir; bu 21 Haziran'dır, başlangıç konumu değildir.",
 "Hem başlangıç konumu hem de dolanma yönü yanlıştır."],
"21 Aralık'ta Kuzey Kutbu Güneş'ten uzağa eğiktir. Çizimde eksen hep sola eğik olduğundan Dünya Güneş'in solundaki K konumundayken Kuzey Kutbu Güneş'ten uzaktadır; başlangıç K'dir. Oklar izlendiğinde Dünya K'den alttaki N'ye (21 Mart, eksen Güneş'e göre yana eğik), oradan Güneş'in sağındaki M'ye (21 Haziran, Kuzey Kutbu Güneş'e eğik) ve son olarak üstteki L'ye (23 Eylül) gider. B seçeneği doğru başlangıcı seçip harf sırasını izleyen, okları dikkate almayan öğrencinin seçeneğidir.","P14")
# 17
q("dy_dizisi","D-Y","orta",
"Bir etkinlikte öğrencilerden aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak değerlendirmeleri isteniyor.\n\n1. Dünya'nın dönme ekseni, dolanma düzlemine dik doğruyla 23° 27'lik açı yapar.\n2. 21 Haziran'da Güney Yarım Küre'de kış mevsimi başlar.\n3. Mevsimlerin oluşmasının temel nedeni Dünya'nın Güneş'e uzaklığının değişmesidir.\n4. 21 Mart ve 23 Eylül'de güneş ışınları Ekvator'a dik gelir.\n5. Türkiye'de güneş ışınları yıl boyunca hiçbir zaman dik açıyla gelmez.\n\n**İfadeleri doğru değerlendiren öğrencinin cevapları sırasıyla hangisidir?**",
["D, D, Y, D, D","D, Y, Y, D, D","D, D, D, D, D","D, D, Y, D, Y"],
[None,"21 Haziran'da Güney Yarım Küre Güneş'ten uzağa eğiktir ve orada kış başlar; 2. ifade doğrudur.",
 "Mevsimlerin temel nedeni uzaklık değil eksen eğikliğidir; 3. ifade yanlıştır.",
 "Türkiye Yengeç Dönencesi'nin kuzeyindedir; ışınlar en çok 21 Haziran'da dike yaklaşır ama hiç dik gelmez, 5. ifade doğrudur."],
"1. ifade eksen eğikliğinin tanımıdır (D). 21 Haziran'da Güney Yarım Küre'de kış başlar (D). Mevsimleri uzaklık değil eksen eğikliği ile dolanma oluşturur (Y). 21 Mart ve 23 Eylül'de ışınlar Ekvator'a dik gelir (D). Güneş ışınları yalnız iki dönence arasına dik gelebilir; Türkiye Yengeç Dönencesi'nin kuzeyinde olduğu için ışınlar buraya hiç dik gelmez (D). Son ifadeyi yanlış sanan öğrenci, yazın ışınların Türkiye'ye dik geldiğini düşünmektedir.")
# 18
CIZ["P15"]=agac(["21 Aralık'ta Türkiye'de yılın en uzun gecesi yaşanır.",
                 "21 Aralık'ta güneş ışınları Yengeç Dönencesi'ne dik gelir.","21 Aralık'ta Kuzey Kutup Dairesi'nde 24 saat gündüz yaşanır.",
                 "Eksen eğikliği olmasaydı mevsimler belirginleşirdi.","23 Eylül'de Ekvator'da öğle vakti gölge oluşmaz.",
                 "Mevsimler, Dünya'nın Güneş'e uzaklığıyla oluşur.","Ekvator'da gece ile gündüz yıl boyunca eşittir."])
T.append(dict(tip="dallanmis_agac",kalip="görselli",z="zor",g="P15",kurgu="KG8",
 k="Kutup araştırma gemisinin eğlence gecesinde ekip üyeleri, duvara yansıtılan şemada ilk kutudan başlayıp doğru buldukları ifadede D, yanlış buldukları ifadede Y okunu izliyor.\n\n**Hiçbir ifadede yanılmayan ekip üyesi şemada hangi çıkışa varır?**",
 s=["3",
 "2",
 "4",
 "8"],
 cel=[None,
 "21 Aralık'ta ışınların Yengeç Dönencesi'ne dik geldiğini sanan öğrenci ikinci kutuda D okunu izler; eksen eğikliğiyle ilgili ifadeye doğru olarak Y deyip 2. çıkışa ulaşır.",
 "23 Eylül'de Ekvator'da gölge oluşacağını sanan öğrenci son kutuda Y'yi seçer ve 4. çıkışa ulaşır.",
 "İlk ifadeye Y diyen ve Ekvator'da gece ile gündüzün eşit olduğunu da yanlış sanan öğrenci 8. çıkışa ulaşır."],
 coz="İlk ifade doğrudur (D): 21 Aralık'ta Kuzey Yarım Küre'de, dolayısıyla Türkiye'de yılın en uzun gecesi yaşanır. D oku \"21 Aralık'ta güneş ışınları Yengeç Dönencesi'ne dik gelir.\" kutusuna gider; bu tarihte ışınlar Oğlak Dönencesi'ne dik geldiği için ifade yanlıştır (Y). Y oku \"23 Eylül'de Ekvator'da öğle vakti gölge oluşmaz.\" kutusuna ulaşır; ışınlar o gün Ekvator'a dik geldiği için bu ifade doğrudur ve D oku 3. çıkışa çıkar. 2. çıkış, ışınların dik geldiği dönenceyi karıştıran öğrencinin ulaştığı en güçlü çeldiricidir.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 19
q("neden_sonuc","bağlam","kolay",
"Norveç'in kuzeyinde, Kuzey Kutup Dairesi'nin içindeki bir kasabayı Haziran sonunda ziyaret eden bir gezgin, gece yarısı bile Güneş'in ufkun üzerinde olduğunu görüyor.\n\n**Gezginin gözlemlediği durumun nedeni aşağıdakilerden hangisidir?**",
["Bu dönemde Kuzey Yarım Küre'nin Güneş'e doğru eğik olması",
 "Bu dönemde Dünya'nın Güneş'e en yakın konumda olması",
 "Norveç'in Güneş'e diğer ülkelerden daha yakın olması",
 "Bu dönemde Dünya'nın kendi ekseni çevresinde daha yavaş dönmesi"],
[None,"Dünya Güneş'e Ocak başında en yakındır; ayrıca uzaklık gece yarısı güneşini açıklamaz.",
 "Dünya üzerindeki yerlerin Güneş'e uzaklık farkı önemsizdir; durum eksen eğikliğiyle açıklanır.",
 "Dünya'nın kendi ekseni çevresindeki dönüş hızı mevsimlere göre değişmez."],
"Haziran sonunda Kuzey Yarım Küre Güneş'e doğru eğiktir. Bu nedenle Kuzey Kutup Dairesi'nin kuzeyindeki yerler Dünya kendi çevresinde dönerken bile aydınlık bölgeden çıkmaz ve Güneş gece yarısı da görülür. Uzaklık seçenekleri, mevsimlerin uzaklıkla oluştuğu yanılgısına dayanır.")
# 20
def _p16(ax):
    ax.add_patch(Circle((0,0),.42,fc="#fff59d",ec="#f9a825",lw=1.5)); ax.text(0,-.75,"Lamba",ha="center",fontsize=9)
    A=2.6
    for e,a in zip(("1","2","3","4"),(0,90,180,270)):
        r=math.radians(a); x,y=A*math.cos(r),A*math.sin(r)
        ax.add_patch(Circle((x,y),.3,fc="#64b5f6",ec="#1f4f7f"))
        d=(-math.cos(r),-math.sin(r))
        ax.plot([x-.48*d[0],x+.48*d[0]],[y-.48*d[1],y+.48*d[1]],c="#333",lw=1.6); ax.text(x+.62*d[0],y+.62*d[1],"K",fontsize=8,weight="bold",ha="center",va="center")
        ax.text(x+.72*math.cos(r),y+.72*math.sin(r),e,fontsize=11,weight="bold",color="#b71c1c",ha="center",va="center")
    t=np.linspace(0,2*np.pi,200); ax.plot(A*np.cos(t),A*np.sin(t),c="#888",ls="--",lw=1)
    ax.annotate("",(A*math.cos(.95),A*math.sin(.95)),(A*math.cos(.6),A*math.sin(.6)),arrowprops=dict(arrowstyle="-|>",lw=1.5,connectionstyle="arc3,rad=.15"))
    ax.set_xlim(-3.4,3.4); ax.set_ylim(-3.2,3.3); ax.set_aspect("equal"); ax.axis("off")
CIZ["P16"]=(_p16,(3.4,3.2))
q("hata_bulma","görselli","orta",
"Elif, masadaki bir lambanın çevresinde ayaklı bir küreyi dolaştırarak mevsimleri modelliyor. Küreyi her konuma getirdiğinde kürenin K ile gösterilen kuzey ucunu lambaya doğru çeviriyor; modelin üstten görünüşü çizimdeki gibidir.\n\n**Elif'in modelindeki hata aşağıdakilerden hangisidir?**",
["Dolanma boyunca eksenin hep aynı yöne eğik kalması gerekirken eksen her konumda lambaya döndürülmüştür.",
 "Kürenin lambaya olan uzaklığı her konumda aynı tutulmuştur.",
 "Küre lambanın çevresinde dolaştırılmış, olduğu yerde döndürülmemiştir.",
 "Kürenin ekseni dik değil eğik tutulmuştur."],
[None,"Dünya'nın Güneş'e uzaklığı yıl içinde çok az değişir; uzaklığın sabit tutulması modelin hatası değildir.",
 "Mevsimlerin modellenmesi için kürenin lambanın çevresinde dolaştırılması gerekir; bu doğru bir adımdır.",
 "Eksenin eğik tutulması doğrudur; dik tutulsaydı mevsimler oluşmazdı."],
"Gerçekte Dünya'nın ekseni dolanma boyunca uzayda hep aynı yöne eğik kalır; yarım kürelerden birinin Güneş'e doğru, ötekinin uzağa eğik olması bu sayede yıl içinde değişir. Elif ise her konumda kuzey ucunu lambaya çevirmiştir; bu modelde Kuzey Yarım Küre hep Güneş'e eğik kalacağı için sürekli yaz yaşanırdı. D seçeneği eğikliğin kendisini hata sanan öğrencinin seçeneğidir; hata eğiklikte değil, eğikliğin yönünün değiştirilmesindedir.","P16")
# 21
CIZ["P17"]=tablo(["Tarih","Ali'nin yazdığı olay"],[["21 Mart","Güneş ışınları Ekvator'a dik gelir; her yerde gece ve gündüz eşittir."],
                 ["21 Haziran","Kuzey Yarım Küre'de en uzun gündüz yaşanır; Güney'de kış başlar."],
                 ["23 Eylül","Güneş ışınları Yengeç Dönencesi'ne dik gelir."],
                 ["21 Aralık","Türkiye'de öğle vakti gölgeler yılın en uzun hâlindedir."]],gen=(6,2.0))
q("hata_bulma","tablolu","orta",
"Ali, defterine dört önemli tarihi ve bu tarihlerde yaşanan olayları tablo hâlinde yazıyor. Öğretmeni tablodaki satırlardan birinde bir yanlış olduğunu söylüyor.\n\n**Ali'nin tablosunda hangi tarihin karşısındaki bilgi yanlıştır?**",
["23 Eylül","21 Mart","21 Haziran","21 Aralık"],
[None,"21 Mart'ta ışınlar Ekvator'a dik gelir ve her yerde gece ile gündüz eşittir; bilgi doğrudur.",
 "21 Haziran'da Kuzey Yarım Küre'de en uzun gündüz yaşanır, Güney Yarım Küre'de kış başlar; bilgi doğrudur.",
 "21 Aralık'ta Güneş Türkiye'de öğle vakti yılın en alçak konumundadır; gölgeler en uzundur, bilgi doğrudur."],
"23 Eylül de 21 Mart gibi bir ekinoks tarihidir; bu tarihte güneş ışınları Ekvator'a dik gelir ve her yerde gece ile gündüz eşit olur. Ali ise bu tarihte ışınların Yengeç Dönencesi'ne dik geldiğini yazmıştır; bu durum 21 Haziran'a aittir. Diğer satırlardaki bilgiler doğrudur. 21 Haziran satırını hatalı sanan öğrenci, iki yarım kürede aynı anda farklı mevsim yaşandığını gözden kaçırmıştır.","P17")
# 22
q("olumsuz_kok","bağlam","kolay",
"Fen öğretmeni, mevsimlerin oluşumuyla ilgili bir kavram haritası hazırlayan öğrencisine haritaya yanlışlıkla eklenen bir kutuyu çıkarmasını söylüyor.\n\n**Öğrencinin kavram haritasından çıkarması gereken kutu hangisi olmalıdır?**",
["Dünya ile Güneş arasındaki uzaklığın değişmesi","Dünya'nın dönme ekseninin eğik olması","Dünya'nın Güneş etrafında dolanması","Güneş ışınlarının yere geliş açısının değişmesi"],
[None,"Eksen eğikliği mevsimlerin oluşmasının temel nedenidir.","Dolanma olmasaydı eğiklik yıl içinde yarım kürelerin Güneş'e göre durumunu değiştirmezdi.",
 "Geliş açısı birim yüzeye düşen enerjiyi belirler; mevsimlerin doğrudan sonucudur."],
"Mevsimler, ekseni eğik olan Dünya'nın Güneş etrafında dolanması sonucu güneş ışınlarının geliş açısının ve gündüz süresinin yıl içinde değişmesiyle oluşur. Dünya ile Güneş arasındaki uzaklık yıl içinde biraz değişse de mevsimleri belirlemez; Dünya Güneş'e en yakınken Kuzey Yarım Küre'de kış yaşanır. Bu yüzden kavram haritasından çıkarılması gereken kutu uzaklıkla ilgili olandır.")
# 23
def _p18(ax):
    for i,(et,alt) in enumerate((("1",50),("2",73.5),("3",26.5))):
        x0=i*3.6; L=1/math.tan(math.radians(alt))
        ax.plot([x0,x0+3.0],[0,0],c="#6d4c41",lw=1.6); ax.plot([x0+.3,x0+.3],[0,1],c="#333",lw=3)
        ax.plot([x0+.3,x0+.3+L],[0,0],c="#424242",lw=6,alpha=.75)
        ax.text(x0+1.5,-.35,et,fontsize=12,weight="bold",ha="center",va="top")
        for k in range(0,7): ax.plot([x0+.3+k*.5,x0+.3+k*.5],[-.07,.07],c="#555",lw=.8)
    ax.text(0,1.15,"Çubuk boyu 1 m; zemindeki çentikler 0,5 m aralıklıdır.",fontsize=8.5)
    ax.set_xlim(-.2,10.6); ax.set_ylim(-.8,1.35); ax.set_aspect("equal"); ax.axis("off")
CIZ["P18"]=(_p18,(5.8,1.6))
q("esleştirme","görselli","orta",
"Ankara'da yaşayan Emre, bahçeye dik olarak çaktığı 1 metrelik çubuğun öğle vaktindeki gölgesini yıl içinde üç farklı günde aynı ölçekle çiziyor. Çizimleri 21 Mart, 21 Haziran ve 21 Aralık'ta yapmış ama hangisinin hangi güne ait olduğunu yazmayı unutmuş.\n\n**Emre'nin 1, 2 ve 3 numaralı çizimleri sırasıyla hangi tarihlerde yapılmıştır?**",
["21 Mart, 21 Haziran, 21 Aralık","21 Haziran, 21 Mart, 21 Aralık","21 Aralık, 21 Haziran, 21 Mart","21 Mart, 21 Aralık, 21 Haziran"],
[None,"En kısa gölge 2 numaralı çizimdedir; Güneş en yüksekte olduğu 21 Haziran'a aittir.",
 "En uzun gölge 3 numaralıdır ve 21 Aralık'a aittir; 1 numaralı orta uzunluktaki gölge 21 Mart'a aittir.",
 "Gölge boyu ile Güneş'in yüksekliği ilişkisi ters kurulmuştur."],
"Öğle vakti Güneş ne kadar yüksekse gölge o kadar kısa olur. Çizimlerde en kısa gölge yaklaşık 0,3 m (2), orta gölge yaklaşık 0,85 m (1), en uzun gölge yaklaşık 2 m'dir (3). Ankara'da Güneş öğle vakti en yüksek 21 Haziran'da, en alçak 21 Aralık'ta olur; 21 Mart ara değerdir. Bu yüzden sıralama 21 Mart, 21 Haziran, 21 Aralık'tır.","P18")
# 24
def _p19(ax):
    en=[0,20,40,60]; x=np.arange(4)
    h=[gun_suresi(e,EG) for e in en]; k=[gun_suresi(e,-EG) for e in en]
    ax.bar(x-.18,h,.36,color="#ffb74d",ec="#333",label="21 Haziran"); ax.bar(x+.18,k,.36,color="#64b5f6",ec="#333",label="21 Aralık")
    for i in range(4): ax.text(i-.18,h[i]+.2,f"{h[i]:.1f}".replace(".",","),ha="center",fontsize=8); ax.text(i+.18,k[i]+.2,f"{k[i]:.1f}".replace(".",","),ha="center",fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels([f"{e}° Kuzey" if e else "0° (Ekvator)" for e in en],fontsize=8.5); ax.set_ylabel("Gündüz süresi (saat)"); ax.set_ylim(0,21)
    ax.legend(fontsize=8.5,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
CIZ["P19"]=(_p19,(5.4,3.0))
q("hipotez_sinama","grafikli","zor",
"Mehmet, \"Ekvator'dan kutba doğru gidildikçe gündüz süresi her zaman uzar.\" hipotezini kuruyor. Kuzey Yarım Küre'de farklı enlemlerdeki yerlerin 21 Haziran ve 21 Aralık'taki gündüz sürelerini bir veri tabanından bulup grafikte gösteriyor.\n\n**Mehmet'in grafiğindeki hangi veri onun hipotezini çürütür?**",
["21 Aralık'ta 60° Kuzey'deki gündüz süresinin Ekvator'dakinden kısa olması",
 "21 Haziran'da 60° Kuzey'deki gündüz süresinin Ekvator'dakinden uzun olması",
 "Ekvator'da iki tarihte de gündüz süresinin yaklaşık 12 saat olması",
 "21 Haziran'da 40° Kuzey'deki gündüz süresinin 20° Kuzey'dekinden uzun olması"],
[None,"Bu veri hipotezle uyumludur; 21 Haziran'da kuzeye gidildikçe gündüz uzar.",
 "Ekvator'daki gündüz süresinin sabit kalması, kuzeye gidildikçe ne olduğu hakkında bilgi vermez.",
 "Bu veri de 21 Haziran'a aittir ve hipotezi destekler."],
"Hipotez \"her zaman\" dediği için, kutba doğru gidildikçe gündüzün kısaldığı tek bir durum onu çürütmeye yeter. Grafikte 21 Aralık'ta gündüz süresi Ekvator'da yaklaşık 12 saat, 60° Kuzey'de ise yaklaşık 5,5 saattir; kuzeye gidildikçe gündüz kısalmıştır. 21 Haziran verileri hipotezle uyumlu olduğu için B ve D seçenekleri onu çürütemez; hipotez yalnız yılın bir bölümü için doğrudur.","P19")
# 25
q("karsilastirma","uzun şıklı","kolay",
"Ankara'da yaşayan bir fotoğrafçı, 21 Haziran ve 21 Aralık günlerinde aynı noktadan fotoğraf çekiyor ve iki günü karşılaştıran bir not yazıyor.\n\n**Fotoğrafçının notunda iki günle ilgili yazdığı karşılaştırmalardan hangisi doğrudur?**",
["21 Haziran'da gündüz daha uzun, öğle gölgesi daha kısa; 21 Aralık'ta gündüz daha kısa, öğle gölgesi daha uzundur.",
 "21 Haziran'da gündüz daha uzun, öğle gölgesi daha uzun; 21 Aralık'ta gündüz daha kısa, öğle gölgesi daha kısadır.",
 "İki günde de gündüz süresi eşittir; yalnız öğle gölgelerinin uzunluğu farklıdır.",
 "21 Haziran'da Dünya Güneş'e daha yakın olduğundan gündüz daha uzun, gölge daha kısadır."],
[None,"Gündüzün uzun olduğu gün Güneş daha yükseğe çıkar; öğle gölgesi kısalır, uzamaz.",
 "Gündüz ile gecenin eşit olduğu günler 21 Mart ve 23 Eylül'dür.",
 "Karşılaştırma doğru olsa da gerekçe yanlıştır; Dünya 21 Haziran'da Güneş'e daha uzaktır."],
"21 Haziran'da Kuzey Yarım Küre Güneş'e doğru eğik olduğundan Ankara'da gündüz yılın en uzun hâlindedir ve Güneş öğle vakti en yükseğe çıkar; gölgeler kısalır. 21 Aralık'ta ise tersi yaşanır: gündüz en kısa, Güneş en alçakta, öğle gölgesi en uzundur. D seçeneği karşılaştırmayı doğru yapsa da nedeni uzaklıkla açıkladığı için yanlıştır.")
# 26

def _p70(ax):
    s=math.sin(math.radians(EG)); y=np.linspace(-1,1,200); e=s*np.sqrt(1-y*y); dd=np.sqrt(1-y*y)
    ax.add_patch(Circle((0,0),1,fc="#bfe3ff",ec="#1f4f7f",lw=1.5,zorder=1)); ax.fill_betweenx(y,e,dd,color="#1a237e",alpha=.5,lw=0,zorder=2)
    for r,ec in ((.31,"#b71c1c"),(.60,"#555"),(.80,"#555")): ax.add_patch(Circle((0,0),r,fc="none",ec=ec if r<0 else "#555",ls="--",lw=1,zorder=3))
    ax.plot(0,0,"+",c="k",ms=9,mew=1.6,zorder=4); ax.text(-.02,-.13,"Kuzey Kutbu",fontsize=7.6,ha="center",zorder=5)
    for t_,r,a in (("K",.31,35),("L",.60,165),("M",.80,250),("N",1,200)):
        x_,y_=r*math.cos(math.radians(a)),r*math.sin(math.radians(a)); ax.plot(x_,y_,"o",c="#ffeb3b",mec="#333",ms=8,zorder=6); ax.text(x_-.03,y_+.1 if t_!="N" else y_-.13,t_,fontsize=11,weight="bold",color="#b71c1c",ha="center",va="center",zorder=7)
    for k in range(-4,5):
        yy=k*.22; ax.annotate("",(-math.sqrt(1-yy*yy)-.03,yy),(-1.75,yy),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=1.1))
    ax.text(-1.75,1.12,"Güneş ışınları",fontsize=9,color="#e65100"); ax.annotate("",(.55,1.1),(.95,.82),arrowprops=dict(arrowstyle="-|>",lw=1.4,color="#444",connectionstyle="arc3,rad=.25")); ax.text(.98,1.08,"Dönme yönü",fontsize=8.5,ha="left",va="center")
    ax.set_xlim(-1.8,1.75); ax.set_ylim(-1.1,1.25); ax.set_aspect("equal"); ax.axis("off")
CIZ["P70"]=(_p70,(4.8,3.2))
q(tip="cizim_yorumlama",kalip="görselli",z="zor",g="P70",kurgu="KG16",islev="Öğrenci noktaların bir tam dönüşte gece bölgesine girip girmediğini yalnız görselden alır.",
k="Bir belgeselde Dünya, yılın belirli bir gününde Kuzey Kutbu'nun tam üstünden bakılarak gösteriliyor. Koyu bölgede gece yaşanıyor. Kesikli çemberler, Dünya kendi ekseni çevresinde dönerken K, L ve M noktalarının izlediği yolları gösteriyor; N noktası ise Ekvator üzerindedir.\n\n**Belgeseldeki gün Güneş'in hiç batmadığı yer hangi harfle gösterilmiştir?**",
sira=True,dogru="K",s=["K","L","M","N"],
cel=[None,"Noktanın o anda Güneş'e dönük olmasına bakar; Dünya döndükçe L'nin yolu koyu bölgeden geçer.",
"Yarıçapı büyük yolun daha çok ışık aldığını düşünür; M'nin yolu koyu bölgenin içinden uzun süre geçer.",
"Işınların önce Ekvator'a ulaştığını düşünüp N'yi seçer; Ekvator'da gece ile gündüz eşittir."],
coz="Dünya bir günde kendi ekseni çevresinde bir tam dönüş yapar; noktalar da kesikli çemberler boyunca ilerler. L, M ve N'nin yolları koyu bölgenin içinden geçer, yani bu yerlerde gece yaşanır. K'nin yolu ise bütünüyle aydınlık bölgede kalır; bu yüzden orada Güneş hiç batmaz. Kuzey Kutbu'nun aydınlıkta olması, Kuzey Yarım Küre'nin Güneş'e doğru eğik olduğunu, yani yaz mevsiminde bulunulduğunu gösterir.")

# 27
GEM["P21"]=("""Four panels in a row showing the SAME deciduous tree (same trunk, same branches, same position) in a park in the Northern Hemisphere, with a park bench beside it, at four different times of the year. Panel 1: the tree is bare with snow on the branches and on the ground, a child in a winter coat. Panel 2: the tree is covered with fresh light-green leaves and white-pink blossoms, green grass. Panel 3: the tree has dense dark-green leaves, bright sun, a child in shorts eating an ice cream. Panel 4: the tree has orange, red and yellow leaves, many fallen leaves on the ground, a child in a light jacket. The panels are NOT in seasonal order; keep exactly this order. No text, no numbers.""",["1","2","3","4"])
q("cizim_yorumlama","görselli","kolay",
"Kuzey Yarım Küre'deki bir parkta yaşayan bir ressam, aynı ağacın yılın dört farklı zamanındaki görünümünü dört tablosunda resmediyor.\n\n**Güney Yarım Küre'de yaz mevsimi başladığı gün bu ağaç hangi tablodaki görünüme en yakındır?**",
["1","2","3","4"],
[None,"2. tablo ilkbaharı gösterir; Güney Yarım Küre'de yaz başlarken Kuzey'de ilkbahar değil kış başlar.",
 "3. tablo yazı gösterir; iki yarım kürede aynı anda yaz yaşanmaz.",
 "4. tablo sonbaharı gösterir; Güney Yarım Küre'de ilkbahar başlarken Kuzey'de sonbahar başlar."],
"Güney Yarım Küre'de yaz 21 Aralık'ta başlar; aynı gün Kuzey Yarım Küre'de kış başlar. Kuzey Yarım Küre'deki parktaki ağaç bu tarihte yapraksız ve karlıdır; bu görünüm 1. tablodadır. 3. tabloyu seçen öğrenci iki yarım kürede aynı anda aynı mevsimin yaşandığını düşünmektedir.","P21",sira=True,dogru="1")
# 28
q("onculu","öncüllü","orta",
"Bir takvim uygulaması, 21 Aralık gününe ait bilgi kartını kullanıcılarına gösteriyor.\n\nI. Türkiye'de yılın en uzun gecesi yaşanır.\nII. Kuzey Kutup Dairesi'nin kuzeyinde 24 saat gündüz yaşanır.\nIII. Güneş ışınları Oğlak Dönencesi'ne dik gelir.\n\n**Bilgi kartındaki ifadelerden hangileri doğrudur?**",
ONC,["III de doğrudur; 21 Aralık'ta güneş ışınları öğle vakti Oğlak Dönencesi'ne dik gelir.",
 "II yanlıştır; 21 Aralık'ta Kuzey Kutup Dairesi'nin kuzeyinde 24 saat gece yaşanır.",
 None,
 "I de doğrudur; ayrıca II yanlıştır."],
"21 Aralık'ta Kuzey Yarım Küre Güneş'ten uzağa eğiktir; Türkiye'de yılın en uzun gecesi yaşanır (I). Güneş ışınları bu tarihte Oğlak Dönencesi'ne dik gelir (III). Kuzey Kutup Dairesi'nin kuzeyi ise Dünya dönse de karanlık bölgeden çıkamaz ve 24 saat gece yaşanır; II yanlıştır.",sira=True,dogru="I ve III")
# 29

CIZ["P71"]=tablo(["Yer","21 Haziran'da gündüz süresi","21 Aralık'ta gündüz süresi"],[[f"{e}° Kuzey",ss_dk(gun_suresi(e,EG)),ss_dk(gun_suresi(e,-EG))] for e in (30,40,50)],gen=(5.6,1.7))
q(tip="veri_yorumlama",kalip="tablolu",z="zor",g="P71",kurgu="KG14",islev="Öğrenci üç enlemdeki gündüz sürelerini yalnız görselden alır.",
k="Arjantin'de 40° Güney enlemindeki bir çiftliği yöneten Nazlı, 21 Haziran'da seraların kaç saat gün ışığı alacağını bilmek istiyor. Elinde yalnız Kuzey Yarım Küre'deki üç yerin gündüz süreleri var. Nazlı, iki yarım küre arasındaki ilişkiden yararlanarak aradığı değeri buluyor.\n\n**Nazlı'nın bulduğu gündüz süresi aşağıdakilerden hangisidir?**",
s=[ss_dk(gun_suresi(40,-EG)),ss_dk(gun_suresi(40,EG)),ss_dk(gun_suresi(30,-EG)),"12 sa 00 dk"],
cel=[None,"Enlemi doğru bulur ama yarım küreyi önemsemez; 21 Haziran'da Güney Yarım Küre'de kış vardır.",
"Mevsimin ters olduğunu düşünür ama 40° yerine 30° satırını okur.",
"İki yarım küreyi birbirini dengeleyen yerler sayıp ortalamayı alır; eşitlik yalnız 21 Mart ve 23 Eylül'de görülür."],
coz="21 Haziran'da Kuzey Yarım Küre Güneş'e doğru, Güney Yarım Küre ise Güneş'ten uzağa eğiktir. Altı ay sonra durum tersine döner. Bu yüzden 40° Güney'de 21 Haziran'da yaşanan durum, 40° Kuzey'de 21 Aralık'ta yaşanan durumla aynıdır. Tabloda 40° Kuzey'in 21 Aralık değeri "+ss_dk(gun_suresi(40,-EG))+" olduğuna göre seralar 21 Haziran'da bu kadar gün ışığı alır.")

# 30
q("karar_tercih","bağlam","kolay",
"Denizde yüzmeyi çok seven bir aile, Aralık ayının sonunda iki haftalık tatile çıkacak. Aile, yaz mevsiminin yaşandığı bir ülkeye gitmek istiyor.\n\n**Ailenin tatil için seçmesi en uygun ülke aşağıdakilerden hangisidir?**",
["Güney Yarım Küre'de, orta enlemdeki Arjantin","Kuzey Yarım Küre'de, orta enlemdeki İtalya","Kuzey Yarım Küre'de, yüksek enlemdeki Norveç","Kuzey Yarım Küre'de, orta enlemdeki Japonya"],
[None,"İtalya Kuzey Yarım Küre'dedir; Aralık sonunda orada kış yaşanır.","Norveç'te Aralık'ta kış en sert hâlindedir ve gündüzler çok kısadır.","Japonya da Kuzey Yarım Küre'dedir; Aralık'ta kış yaşanır."],
"21 Aralık'ta Güney Yarım Küre Güneş'e doğru eğiktir ve orada yaz mevsimi başlar. Bu yüzden Aralık sonunda yaz yaşayan ülke Güney Yarım Küre'deki Arjantin'dir. Kuzey Yarım Küre'deki ülkelerde aynı dönemde kış yaşanır.")
# 31
CIZ["P23"]=yorunge4(et=("","","",""),aci=(0,90,180,270),elips=.75,en_yakin=[("Temmuz başı: Güneş'e en uzak",0),("Ocak başı: Güneş'e en yakın",180)])
q("hipotez_sinama","görselli","orta",
"Ceren, \"Dünya Güneş'e yaklaştığında yaz, uzaklaştığında kış olur.\" hipotezini savunuyor. Öğretmeni ona Dünya'nın yörüngesini abartılı biçimde gösteren bir çizim veriyor.\n\n**Çizimdeki bilgiyle birlikte kullanıldığında Ceren'in hipotezini çürüten gözlem aşağıdakilerden hangisidir?**",
["Dünya Güneş'e en yakınken Türkiye'de kış yaşanması","Dünya'nın yörüngesinin tam bir çember olmaması","Dünya'nın Güneş çevresindeki bir turunun bir yıl sürmesi","Temmuz'da Kuzey Yarım Küre'de günlerin uzun olması"],
[None,"Yörüngenin elips olması uzaklığın değiştiğini gösterir ama mevsimlerin uzaklıkla oluşup oluşmadığını sınamaz.",
 "Dolanma süresi hipotezle çelişmez; mevsimlerin bir yılda bir kez tekrarlandığını açıklar.",
 "Temmuz'da günlerin uzun olması doğrudur ama uzaklıkla ilgili hipotezi tek başına çürütmez."],
"Çizime göre Dünya Ocak başında Güneş'e en yakın, Temmuz başında en uzaktır. Ceren'in hipotezi doğru olsaydı Türkiye'de Ocak'ta yaz yaşanmalıydı. Oysa Dünya Güneş'e en yakınken Türkiye'de kış yaşanır; bu gözlem hipotezi çürütür. D seçeneğindeki bilgi doğrudur ama günlerin uzunluğunu uzaklıkla ilişkilendirmediği için hipotezi sınamaz.","P23",kurgu="KG10",islev="Öğrenci Dünya'nın Güneş'e en yakın ve en uzak olduğu dönemler bilgisini yalnız görselden alır.")
# 32
CIZ["P24"]=gunes_yolu([("1",2.2,2.9),("2",1.55,2.25),("3",.85,1.6)])
q("karsilastirma","görselli","orta",
"Kayseri'de yaşayan Zeynep, yılın üç farklı gününde Güneş'in gökyüzünde doğudan batıya izlediği yolu güneye bakarak gözlemliyor ve çiziyor.\n\n**Zeynep'in 1 numaralı yolu çizdiği gün için hangisi doğrudur?**",
["Gündüz süresi en uzun, öğle vakti gölgeler en kısadır.","Gündüz süresi en kısa, öğle vakti gölgeler en uzundur.","Gece ile gündüz süreleri eşittir.","Güneş ışınları öğle vakti Kayseri'ye dik gelir."],
[None,"1 numaralı yol en yüksek ve en uzun yoldur; bu gün gündüz en uzun, gölgeler en kısadır.",
 "Gece ile gündüzün eşit olduğu gün ortadaki 2 numaralı yola karşılık gelir.",
 "Türkiye Yengeç Dönencesi'nin kuzeyinde olduğu için ışınlar Kayseri'ye hiçbir zaman dik gelmez."],
"1 numaralı yol hem en uzun hem de öğle vakti en yüksek olan yoldur. Güneş'in gökyüzünde uzun bir yol izlemesi gündüzün uzun olduğunu, öğle vakti yüksekte olması ise ışınların dike yakın gelip gölgelerin kısa olduğunu gösterir; bu, Haziran sonuna ait bir gözlemdir. D seçeneği Güneş'in yüksekte olmasını dik gelmesiyle karıştıran öğrencinin seçeneğidir.","P24")
# 33
q(tip="varsayim",kalip="bağlam",z="orta",kurgu="KG2",
k="Bir çizgi film ekibi, Dünya'nın 21 Haziran'dan 21 Aralık'a kadar Güneş çevresindeki hareketini canlandırıyor. Ekip, bilgisayarda bazı özellikleri \"değişken\", bazılarını \"sabit\" olarak işaretleyecek.\n\n**Ekibin \"sabit\" olarak işaretlemesi gereken özellik hangisidir?**",
s=["Dönme ekseninin uzayda eğik olduğu yön","Güneş'e doğru eğik olan yarım küre","Güneş ışınlarının dik geldiği enlem","Türkiye'de gündüzün kaç saat sürdüğü"],
cel=[None,"Eksenin yönü ile Güneş'e göre konumunu karıştırır; Haziran'da Kuzey, Aralık'ta Güney Yarım Küre Güneş'e doğru eğiktir.",
"Işınların hep Ekvator'a dik geldiğini düşünür; dik gelinen enlem Yengeç ile Oğlak dönenceleri arasında yer değiştirir.",
"Gündüz süresini yalnız Dünya'nın kendi çevresindeki dönüşüne bağlar; süre Haziran'dan Aralık'a kısalır."],
coz="Dünya Güneş'in çevresinde dolanırken dönme ekseni hep aynı yöne doğru eğik kalır. Eksenin yönü değişmediği hâlde Dünya yörüngenin karşı tarafına geçtiği için bu kez öteki yarım küre Güneş'e doğru eğik olur. Bunun sonucunda ışınların dik geldiği enlem ve gündüz süreleri değişir. Yani mevsimleri değiştiren, eksenin dönmesi değil, Dünya'nın eğik eksenle dolanmasıdır.")

# 34
q(tip="hata_bulma",kalip="uzun şıklı",z="orta",kurgu="KG4",
k="Emre, Türkiye'de kışın neden soğuk olduğunu dört adımda açıklıyor:\n1. adım: 21 Aralık'ta Kuzey Yarım Küre Güneş'ten uzağa doğru eğiktir.\n2. adım: Bu nedenle güneş ışınları Türkiye'ye eğik gelir.\n3. adım: Eğik gelen ışınlar yeryüzünde daha dar bir alana yayılır.\n4. adım: Birim yüzeye düşen enerji azaldığı için hava soğur.\n\n**Emre'nin açıklamasındaki hatanın bulunduğu adım ve düzeltilmiş hâli hangi seçenekte verilmiştir?**",
s=["3. adım; eğik gelen ışınlar daha geniş bir alana yayılır.","1. adım; Kuzey Yarım Küre Güneş'e doğru eğiktir.","2. adım; güneş ışınları Türkiye'ye dik gelir.","4. adım; birim yüzeye düşen enerji arttığı için hava soğur."],
cel=[None,"21 Haziran'daki durumu 21 Aralık'a taşır; Kuzey Yarım Küre'nin Güneş'e doğru eğik olması yaza karşılık gelir.",
"Işınların Türkiye'ye dik gelebildiğini düşünür; Türkiye Yengeç Dönencesi'nin kuzeyinde olduğundan ışınlar hiçbir gün dik gelmez.",
"3. adımdaki yanlış bilgiyi doğru kabul edip son adımı ona uydurur; enerjinin artması havayı soğutmaz, ısıtır."],
coz="1. ve 2. adımlar doğrudur: Kuzey Yarım Küre 21 Aralık'ta Güneş'ten uzağa eğiktir ve ışınlar Türkiye'ye eğik gelir. Eğik gelen ışık demeti dar değil, daha geniş bir alana yayılır; hata 3. adımdadır. Aynı enerji geniş alana dağıldığı için birim yüzeye düşen enerji azalır. 4. adım da bu doğru bilginin sonucudur.")

# 35
q("neden_sonuc","bağlam","kolay",
"Antarktika'da çalışan bir araştırma ekibi, yazın bile hava sıcaklığının çoğu zaman sıfırın altında kaldığını raporuna yazıyor.\n\n**Kutup bölgelerinin yıl boyunca soğuk olmasının temel nedeni aşağıdakilerden hangisidir?**",
["Güneş ışınlarının bu bölgelere yıl boyunca çok eğik gelmesi","Kutupların Güneş'e Ekvator'dan çok daha uzak olması","Kutuplarda yıl boyunca hiç gündüz yaşanmaması","Kutuplarda Güneş'in hiç doğmaması"],
[None,"Kutuplar ile Ekvator'un Güneş'e uzaklık farkı önemsizdir.","Kutuplarda yılın bir döneminde aylarca süren gündüzler yaşanır.","Yazın kutuplarda Güneş batmadan günlerce gökyüzünde kalır."],
"Dünya'nın küre biçimi nedeniyle güneş ışınları kutuplara her mevsimde çok eğik gelir; aynı ışık çok geniş bir alana yayılır ve birim yüzeye düşen enerji azdır. Yazın kutuplarda aylarca gündüz yaşansa da ışınlar eğik geldiği için hava soğuk kalır. B seçeneği uzaklık yanılgısına, öteki iki seçenek ise kutuplardaki uzun gündüzlerin bilinmemesine dayanır.",kurgu="KG17")
# 36
q("olumsuz_kok","bağlam","zor",
"Ekvator üzerindeki Ekvador'a giden bir gezgin, gezi blogunda bu bölgeyle ilgili notlar paylaşıyor.\n\n**Gezginin notlarından hangisi <u>yanlıştır</u>?**",
["Ekvator'da yıl boyunca öğle vakti dik çubukların gölgesi oluşmaz.","Ekvator'da yıl boyunca gece ve gündüz süreleri birbirine eşittir.","Güneş ışınları Ekvator'a yılda iki kez dik gelir.","Ekvator'da yıl içinde mevsimler arasındaki sıcaklık farkı azdır."],
[None,"Ekvator her tarihte yarısı aydınlık kalan tek paraleldir; gece ve gündüz hep eşittir.",
 "Işınlar 21 Mart ve 23 Eylül'de Ekvator'a dik gelir; ifade doğrudur.",
 "Ekvator'da ışınların geliş açısı yıl boyunca dike yakın kalır; sıcaklık farkı azdır."],
"Güneş ışınları Ekvator'a yalnız 21 Mart ve 23 Eylül'de dik gelir; o günlerde öğle vakti dik bir çubuğun gölgesi oluşmaz. Yılın diğer günlerinde ışınlar dönencelerden birine doğru kaydığı için Ekvator'da da öğle vakti kısa bir gölge oluşur. Bu yüzden gölgenin yıl boyunca oluşmadığını söyleyen not yanlıştır. B seçeneği güçlü bir çeldiricidir ama Ekvator'da gece ile gündüz gerçekten yıl boyunca eşittir.",kurgu="KG10")
# 37
q("varsayim","bağlam","zor",
"Bir düşünce deneyinde Dünya'nın ekseninin bugünkü gibi eğik kaldığı, ancak Dünya'nın Güneş çevresinde dolanmayı durdurup hep 21 Haziran'daki konumunda kaldığı varsayılıyor. Dünya kendi ekseni çevresinde dönmeye devam ediyor.\n\n**Bu durumda Türkiye'de nasıl bir değişiklik olurdu?**",
["Mevsimler değişmez, yıl boyunca yaz yaşanırdı.","Yıl boyunca gece ve gündüz süreleri eşit olurdu.","Gece ve gündüz oluşmaz, sürekli gündüz yaşanırdı.","Mevsimler yine sırayla yaşanmaya devam ederdi."],
[None,"Gece ile gündüzün eşit olması ekinoks konumuna özgüdür; 21 Haziran konumunda Türkiye'de gündüzler uzundur.",
 "Dünya kendi ekseni çevresinde dönmeye devam ettiği için gece ve gündüz oluşmaya devam eder.",
 "Mevsimlerin değişmesi için Dünya'nın Güneş çevresinde dolanması gerekir; dolanma olmazsa mevsim değişmez."],
"Mevsimlerin birbirini izlemesi, eksen eğikliğinin yanı sıra Dünya'nın Güneş çevresinde dolanmasına bağlıdır. Dünya 21 Haziran konumunda kalsaydı Kuzey Yarım Küre hep Güneş'e eğik kalır, Türkiye'de ışınlar yıl boyunca bugünkü yaz açısıyla gelir ve sürekli yaz yaşanırdı. Dünya kendi çevresinde döndüğü için gece ve gündüz oluşmaya devam ederdi; C seçeneği dönme ile dolanmayı karıştırır.")
# 38
q(tip="veri_yorumlama",kalip="bağlam",z="orta",kurgu="KG15",
k="Sinop'taki bir deniz fenerinin bekçisi, fenerin yanma saatini ayarlamak için gündüz süresini not ediyor. Defterinde önce \"10 saat 5 dakika\", bir hafta sonra \"10 saat 20 dakika\" yazıyor. Notların tarihleri silinmiştir.\n\n**Bekçi bu notları hangi tarihler arasında almış olabilir?**",
s=["21 Aralık – 21 Mart","21 Mart – 21 Haziran","21 Haziran – 23 Eylül","23 Eylül – 21 Aralık"],
cel=[None,"Gündüzün uzadığını doğru görür ama süreye bakmaz; bu dönemde Türkiye'de gündüz 12 saatten uzundur.",
"Uzun bir süre geçtiğini düşünüp yaz dönemini seçer; bu dönemde gündüz kısalmaktadır ve 12 saatten uzundur.",
"Gündüzün 12 saatten kısa olmasına bakar ama değişimin yönünü atlar; bu dönemde gündüz her gün kısalır."],
coz="Notlardan iki bilgi çıkar: Gündüz 12 saatten kısadır ve bir haftada 15 dakika uzamıştır. Türkiye'de gündüz 23 Eylül ile 21 Mart arasında geceden kısadır. Bu sürenin 21 Aralık'a kadar olan bölümünde gündüz kısalır, 21 Aralık'tan sonra uzamaya başlar. İki koşulu birden sağlayan dönem 21 Aralık ile 21 Mart arasıdır.")

# 39
def _p25(ax):
    ay=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]
    M=[0,2,6,11,16,20,23,23,18,12,6,2]; N=[26,26,24,21,17,14,13,14,16,19,22,25]
    ax.plot(ay,M,"-o",ms=4,label="M şehri"); ax.plot(ay,N,"-s",ms=4,label="N şehri")
    ax.set_ylabel("Aylık ortalama sıcaklık (°C)"); ax.set_ylim(-2,30); ax.grid(alpha=.3); ax.legend(fontsize=8.5,loc="lower center",ncol=2)
    ax.tick_params(axis="x",labelsize=8.5); ax.spines[["top","right"]].set_visible(False)
CIZ["P25"]=(_p25,(5.6,3.0))
q("grafik_yorumlama","grafikli","zor",
"Bir meteoroloji öğrencisi, M ve N şehirlerinin uzun yıllar boyunca ölçülmüş aylık ortalama sıcaklıklarını aynı grafikte gösteriyor.\n\n**Grafiğe göre aşağıdaki çıkarımlardan hangisi doğrudur?**",
["M ve N farklı yarım kürelerdedir; Ocak'ta N'ye güneş ışınları M'ye göre daha dik gelir.",
 "M ve N aynı yarım kürededir; N, Ekvator'a daha yakın olduğu için hep daha sıcaktır.",
 "M ve N farklı yarım kürelerdedir; Temmuz'da N'de yaz yaşanır.",
 "M ve N aynı yarım kürededir; ikisinde de en sıcak ay Temmuz'dur."],
[None,"Temmuz'da M, N'den sıcaktır; N hep daha sıcak değildir ve iki şehrin en sıcak ayları farklıdır.",
 "Temmuz'da N'de sıcaklık yılın en düşük değerine yakındır; N'de bu ayda kış yaşanır.",
 "N'de en sıcak ay Ocak, en soğuk ay Temmuz'dur; şehirler farklı yarım kürelerdedir."],
"Grafikte M şehrinde en sıcak aylar Temmuz-Ağustos, N şehrinde ise Ocak-Şubat'tır; iki şehrin mevsimleri terstir. Bu, M'nin Kuzey, N'nin Güney Yarım Küre'de olduğunu gösterir. Ocak'ta Güney Yarım Küre Güneş'e doğru eğik olduğu için N'ye ışınlar M'ye göre daha dik gelir. C seçeneği yarım küreleri doğru ayırır ama Temmuz'da N'de kış yaşandığını gözden kaçırır.","P25")
# 40
GEM["P26"]=("""Two panels side by side showing the same small Antarctic research station (three red prefabricated huts, a white radar dome, a snowcat vehicle, snow everywhere), same viewpoint, at the same clock time around noon. Panel 1: total polar night — dark navy sky with stars and a green aurora, no Sun anywhere, the windows of the huts lit from inside, researchers using head torches. Panel 2: bright polar day — the Sun visible low above the horizon, blue sky, snow glittering, researchers in sunglasses outside. No text, no numbers, no clocks.""",["1. fotoğraf","2. fotoğraf"])
q("gozlem_yorumlama","görselli","zor",
"Antarktika'daki bir araştırma istasyonunda görevli bir bilim insanı, istasyonun yılın iki farklı gününde öğle saatinde çekilmiş fotoğraflarını paylaşıyor.\n\n**1. fotoğrafın çekildiği güne en yakın tarih ve o tarihte Türkiye'deki durum hangi seçenekte doğru verilmiştir?**",
["21 Haziran — Türkiye'de yılın en uzun gündüzü yaşanır.","21 Aralık — Türkiye'de yılın en uzun gecesi yaşanır.","21 Haziran — Türkiye'de yılın en uzun gecesi yaşanır.","21 Mart — Türkiye'de gece ile gündüz eşittir."],
[None,"21 Aralık'ta Güney Yarım Küre Güneş'e eğiktir; Antarktika'da öğle saatinde Güneş görünür, 2. fotoğraftaki durum yaşanır.",
 "Tarih doğru ama Türkiye ile ilgili bilgi terstir; 21 Haziran'da Türkiye'de en uzun gündüz yaşanır.",
 "21 Mart'ta her yerde gece ile gündüz eşittir; kutup bölgesinde öğle saatinde tamamen karanlık olmaz."],
"1. fotoğrafta öğle saatinde bile Güneş görünmemekte, kutup gecesi yaşanmaktadır. Antarktika'da bu durum Güney Yarım Küre'nin Güneş'ten uzağa eğik olduğu 21 Haziran civarında görülür. Aynı tarihte Kuzey Yarım Küre Güneş'e eğiktir ve Türkiye'de yılın en uzun gündüzü yaşanır. B seçeneği Antarktika'yı Kuzey Kutbu gibi düşünen öğrencinin seçeneğidir.","P26")
# 41
q(tip="onculu",kalip="öncüllü",z="zor",kurgu="KG9",
k="Bir ada ülkesine ait eski bir günlüğü inceleyen tarihçi, adanın hangi yarım kürede olduğunu bulmaya çalışıyor. Günlükten birbirinden bağımsız üç bilgi elde ediyor.\n\nI. 21 Haziran'da gündüz 10 saat sürmüştür.\nII. 21 Mart'ta gece ile gündüz eşit sürmüştür.\nIII. 21 Aralık'ta gündüz, yılın en uzun gündüzüdür.\n\n**Bu bilgilerden hangileri, adanın Güney Yarım Küre'de olduğunu göstermek için tek başına yeterlidir?**",
sira=True,dogru="I ve III",s=["Yalnız I","I ve III","II ve III","I, II ve III"],
cel=["Gündüzün uzunluğunu saatle görmek ister; en uzun gündüzün Aralık'ta yaşanmasının da yarım küreyi gösterdiğini atlar.",None,
"21 Mart'ı Güney Yarım Küre'ye özgü bir gün sanır ve Haziran'daki kısa gündüzü kışla ilişkilendirmez.",
"Her doğru bilgiyi yeterli sayar; 21 Mart'taki eşitlik iki yarım kürede de yaşandığı için ayırt edici değildir."],
coz="21 Haziran'da Kuzey Yarım Küre'de gündüz 12 saatten uzun, Güney Yarım Küre'de kısadır; 10 saatlik gündüz adanın güneyde olduğunu tek başına gösterir (I yeterli). 21 Mart'ta gece ile gündüz her iki yarım kürede de eşittir; bu bilgi ayırt etmez (II yetersiz). En uzun gündüz Güney Yarım Küre'de 21 Aralık'ta yaşanır; bu da yeterlidir (III). Cevap I ve III'tür.")

# 42
CIZ["P27"]=kure_ciz(egim=EG,isaret={"K":25,"L":55},et_par=True)
q("karsilastirma","görselli","zor",
"Aynı boylam üzerinde bulunan K ve L şehirlerinde yaşayan iki arkadaş, modeldeki gün öğle vakti bahçelerine aynı boyda dik birer çubuk dikip gölge boylarını ve o günkü gündüz sürelerini karşılaştırıyor.\n\n**İki arkadaşın ölçümleri için hangisi doğrudur?**",
["L'de gölge daha uzun, gündüz süresi daha uzundur.","K'de gölge daha uzun, gündüz süresi daha uzundur.","L'de gölge daha kısa, gündüz süresi daha kısadır.","İki şehirde de gölge boyları ve gündüz süreleri eşittir."],
[None,"K, ışınların dik geldiği Yengeç Dönencesi'ne daha yakındır; orada Güneş daha yüksektir ve gölge daha kısadır.",
 "L daha kuzeydedir; ışınlar oraya daha eğik gelir ve gölge uzar.",
 "İki şehir aynı yarım kürede farklı enlemlerdedir; ışınların geliş açısı ve gündüz süreleri farklıdır."],
"Modelde Kuzey Kutbu Güneş'e eğiktir; 21 Haziran yaşanmaktadır ve ışınlar Yengeç Dönencesi'ne dik gelir. K bu dönenceye yakın, L ise daha kuzeydedir; ışınlar L'ye daha eğik geldiği için L'deki çubuğun gölgesi daha uzundur. Aynı gün kuzeye gidildikçe paralellerin aydınlık kısmı büyüdüğünden L'de gündüz de daha uzundur. B seçeneği gölgeyi ve gündüzü birbirine ters değişen nicelikler sanan öğrencinin seçeneğidir.","P27")
# 43
def _p28(ax):
    ay=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]; v=[2.0,2.8,4.0,5.0,6.2,6.9,6.8,6.1,5.0,3.5,2.4,1.8]
    ax.bar(ay,v,color="#ffca28",ec="#333",width=.65)
    ax.set_ylabel("Birim yüzeye düşen\ngünlük güneş enerjisi\n(kWh/m²)"); ax.set_ylim(0,8); ax.tick_params(axis="x",labelsize=8.5); ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",alpha=.3)
CIZ["P28"]=vir((_p28,(5.6,2.9)))
q("grafik_yorumlama","grafikli","kolay",
"Konya'da çatısına güneş paneli kurdurmak isteyen bir aile, şehirde metrekare başına düşen günlük güneş enerjisinin aylara göre ortalama değerlerini gösteren grafiği inceliyor.\n\n**Grafiğe göre panelin en az enerji üreteceği dönem ve bunun nedeni hangi seçenekte doğru verilmiştir?**",
["Aralık-Ocak; güneş ışınları eğik gelir ve gündüzler kısadır.","Haziran-Temmuz; Dünya Güneş'ten en uzak konumdadır.","Aralık-Ocak; Dünya Güneş'ten en uzak konumdadır.","Mart-Nisan; gece ile gündüz eşit olduğu için enerji azdır."],
[None,"Haziran-Temmuz'da enerji en fazladır; ayrıca uzaklık mevsimleri belirlemez.",
 "Dönem doğru seçilmiş ama gerekçe yanlıştır; Dünya Ocak başında Güneş'e en yakındır.",
 "Mart-Nisan'da enerji orta değerdedir; en düşük değil."],
"Grafikte en düşük değerler Aralık (1,8) ve Ocak'tadır (2,0). Kışın Kuzey Yarım Küre Güneş'ten uzağa eğik olduğu için ışınlar Konya'ya eğik gelir ve birim yüzeye düşen enerji azalır; gündüzlerin kısa olması da günlük toplam enerjiyi düşürür. C seçeneği doğru dönemi seçse de uzaklık yanılgısına dayanır; Dünya Ocak'ta Güneş'e en yakındır.","P28")
# 44
def _p29(ax):
    R=2.0; ax.add_patch(Circle((0,0),R,fc="#bfe3ff",ec="#1f4f7f",lw=1.4)); ax.plot([-R,R],[0,0],c="#c62828",lw=1); ax.text(R+.05,0,"Ekvator",fontsize=8.5,va="center")
    for (y0,et) in ((-.35,"1"),(1.45,"2")):
        h=.5
        for yy in (y0,y0+h): ax.annotate("",(-math.sqrt(R*R-yy*yy),yy),(-4.4,yy),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=1.4))
        x1,x2=-math.sqrt(R*R-y0**2),-math.sqrt(R*R-(y0+h)**2)
        ax.add_patch(Polygon([(-4.4,y0),(x1,y0),(x2,y0+h),(-4.4,y0+h)],fc="#fff59d",alpha=.6,ec="none"))
        ax.plot([x1,x2],[y0,y0+h],c="#e65100",lw=5); ax.text(-4.6,y0+h/2,et,fontsize=11,weight="bold",ha="right",va="center")
    ax.text(-4.4,2.2,"Eşit genişlikte iki güneş ışını demeti",fontsize=8.5,color="#e65100")
    ax.set_xlim(-5,3.1); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
CIZ["P29"]=(_p29,(4.4,2.6))
q("model_benzetme","görselli","kolay",
"Bir ders kitabındaki modelde, eşit genişlikteki iki güneş ışını demetinin Dünya'nın farklı bölgelerine geldiği ve yüzeyde aydınlattığı alanlar turuncu çizgilerle gösterilmiştir.\n\n**Modele göre 2 numaralı demetin geldiği bölge için hangisi doğrudur?**",
["Işık daha geniş alana yayıldığı için birim yüzeye düşen enerji daha azdır.","Işık daha geniş alana yayıldığı için birim yüzeye düşen enerji daha fazladır.","Güneş'e daha uzak olduğu için hiç enerji almaz.","İki demet aynı genişlikte olduğu için iki bölge eşit ısınır."],
[None,"Aynı enerji daha geniş alana yayılınca birim alana düşen pay azalır, artmaz.",
 "Bölge enerji alır; yalnız birim yüzeye düşen enerji azdır. Uzaklık farkı da belirleyici değildir.",
 "Demetler eşit enerji taşısa da yüzeyde farklı büyüklükte alanlara yayılır; birim yüzeye düşen enerji farklıdır."],
"Modelde iki demet eşit genişliktedir, yani aynı miktarda enerji taşır. 1 numaralı demet Ekvator'a yakın bölgeye dike yakın gelip dar bir alanı, 2 numaralı demet yüksek enlemlere eğik gelip daha geniş bir alanı aydınlatır. Aynı enerji daha geniş alana dağıldığı için 2. bölgede birim yüzeye düşen enerji azdır; bu yüzden yüksek enlemler daha soğuktur.","P29")
# 45
GEM["P30"]=("""Two panels side by side, the same pedestrian street in a Turkish city with the same row of three-storey buildings, the same street lamp, the same bench and the same two people standing at exactly the same spots, both scenes at noon on a clear day, sun from the left side. Panel 1: the Sun is LOW (winter), people wear coats and scarves, bare street tree; the shadows of the people, the lamp post and the tree are very long, stretching far to the right across the pavement. Panel 2: the Sun is HIGH (summer), people wear T-shirts, the street tree has full green leaves; the shadows of the people, lamp post and tree are very short, almost under them. No text, no numbers, no shop signs with writing.""",["1. fotoğraf","2. fotoğraf"])
q("gozlem_yorumlama","görselli","kolay",
"Bir şehir fotoğrafçısı, aynı caddede aynı saatte (öğle vakti) yılın iki farklı ayında iki fotoğraf çekiyor. Fotoğrafların tarihlerini yazmayı unutuyor.\n\n**Fotoğraflardaki hangi ipucu 1. fotoğrafın kış mevsiminde çekildiğini en iyi gösterir?**",
["Gölgelerin çok uzun olması, yani güneş ışınlarının eğik gelmesi","Gölgelerin çok kısa olması, yani güneş ışınlarının dike yakın gelmesi","Fotoğrafın öğle vakti çekilmiş olması","Caddede iki kişinin bulunması"],
[None,"Kısa gölgeler 2. fotoğraftadır ve yaz mevsimine işaret eder.","İki fotoğraf da öğle vakti çekilmiştir; bu bilgi mevsimleri ayırt etmez.","İki fotoğrafta da aynı iki kişi vardır; mevsimi göstermez."],
"Fotoğraflar aynı saatte çekildiği için gölge boylarındaki farkı Güneş'in mevsime bağlı yüksekliği belirler. 1. fotoğrafta gölgeler çok uzundur; Güneş alçaktadır ve ışınlar eğik gelmektedir. Türkiye'de öğle vakti ışınların en eğik geldiği dönem kıştır. Giysiler ve ağacın yapraksız olması da bu çıkarımı destekler, ancak fiziksel ipucu gölge boyudur.","P30")
# 46
CIZ["P31"]=tablo(["İfade","Ece'nin cevabı"],[["21 Haziran'da Kuzey Yarım Küre'de en uzun gündüz yaşanır.","D"],["Ekvator'a güneş ışınları yıl boyunca dik gelir.","D"],
                 ["Eksen eğikliği olmasaydı mevsimler oluşmazdı.","D"],["23 Eylül'de Güney Yarım Küre'de ilkbahar başlar.","Y"],["Türkiye'de en kısa gölgeler 21 Aralık'ta oluşur.","Y"]],gen=(6,2.3))
q("hata_bulma","tablolu","zor",
"Ece, mevsimlerle ilgili bir doğru-yanlış etkinliğinde ifadeleri tablodaki gibi işaretliyor. Öğretmeni her doğru cevaba bir yıldız veriyor.\n\n**Ece kaç yıldız kazanır?**",
["3","2","4","5"],
[None,"Ece 1., 3. ve 5. ifadeleri doğru değerlendirmiştir; yalnız iki doğru sayan öğrenci 5. ifadedeki Y cevabının doğru olduğunu gözden kaçırmıştır.",
 "23 Eylül'de Güney Yarım Küre'de ilkbahar başlar; Ece'nin bu ifadeye Y demesi hatalıdır.",
 "Ekvator'a ışınlar yalnız 21 Mart ve 23 Eylül'de dik gelir; 2. ifadeye D demek hatalıdır."],
"1. ifade doğrudur ve Ece D demiştir (yıldız). 2. ifade yanlıştır; ışınlar Ekvator'a yılda yalnız iki kez dik gelir, Ece'nin D cevabı hatalıdır. 3. ifade doğrudur ve D denmiştir (yıldız). 4. ifade doğrudur; 23 Eylül'de Kuzey'de sonbahar, Güney'de ilkbahar başlar, Ece'nin Y cevabı hatalıdır. 5. ifade yanlıştır, çünkü en kısa gölgeler 21 Haziran'da oluşur; Ece doğru olarak Y demiştir (yıldız). Toplam 3 yıldız kazanır.","P31",sira=True,dogru="3")
# 47
q("deney_tasarimi","uzun şıklı","zor",
"Bora, \"Işık bir yüzeye dike yakın açıyla geldikçe yüzey daha çok ısınır.\" hipotezini sınamak istiyor. Elinde bir lamba, termometreler, açıölçer ve farklı renklerde kartonlar var.\n\n**Bora'nın hipotezini sınamak için kuracağı en uygun düzenek aşağıdakilerden hangisidir?**",
["Aynı renkteki iki kartonu lambaya eşit uzaklıkta, biri dik biri eğik gelecek biçimde koyup sıcaklıklarını ölçmek",
 "Biri siyah biri beyaz iki kartonu lambaya eşit uzaklıkta ve dik gelecek biçimde koyup sıcaklıklarını ölçmek",
 "Aynı renkteki iki kartonu biri lambaya yakın biri uzak, ikisi de dik gelecek biçimde koyup sıcaklıklarını ölçmek",
 "Biri siyah biri beyaz iki kartonu biri dik biri eğik gelecek biçimde koyup sıcaklıklarını ölçmek"],
[None,"Bu düzenekte geliş açısı değil kartonun rengi değiştirilmiştir; hipotez sınanamaz.",
 "Bu düzenekte değiştirilen uzaklıktır; geliş açısının etkisi araştırılmamıştır.",
 "İki değişken (renk ve geliş açısı) birlikte değiştiği için farkın nedeni anlaşılamaz."],
"Hipotezde bağımsız değişken ışığın geliş açısıdır; yalnız bu değişken değiştirilmeli, kartonun rengi ve lambaya uzaklığı gibi diğer değişkenler sabit tutulmalıdır. A seçeneğindeki düzenek bu koşulu sağlar. D seçeneği geliş açısını değiştirdiği için çekicidir, ancak rengi de değiştirdiği için sonuç güvenilir olmaz.")
# 48
q("surec_siralama","öncüllü","orta",
"Bir gazete, Ankara'da 21 Mart'tan başlayarak bir yıl boyunca yaşanacak bazı olayları karışık sırayla listeliyor.\n\n1. Yılın en uzun gecesi yaşanır.\n2. Gece ve gündüz ikinci kez eşitlenir; sonbahar başlar.\n3. Gece ve gündüz eşittir; ilkbahar başlar.\n4. Yılın en uzun gündüzü yaşanır.\n\n**Olayların oluş sırası aşağıdakilerden hangisidir?**",
["3, 4, 2, 1","3, 1, 2, 4","4, 3, 2, 1","3, 2, 4, 1"],
[None,"21 Mart'tan sonra önce 21 Haziran gelir; en uzun gece 21 Aralık'tadır ve sona kalır.",
 "Başlangıç 21 Mart'tır; en uzun gündüz (21 Haziran) ilk olay olamaz.",
 "Sonbahar (23 Eylül), yazın başladığı 21 Haziran'dan sonra gelir."],
"21 Mart'ta gece ile gündüz eşittir ve ilkbahar başlar (3). 21 Haziran'da yılın en uzun gündüzü yaşanır (4). 23 Eylül'de gece ile gündüz ikinci kez eşitlenir ve sonbahar başlar (2). 21 Aralık'ta yılın en uzun gecesi yaşanır (1). D seçeneği iki ekinoksu art arda sanan öğrencinin seçeneğidir.")
# 49
q("gorus_degerlendirme","bağlam","zor",
"Mevsimler konusundaki bir sınıf tartışmasında üç öğrenci Ekvator ve kutuplarla ilgili görüşlerini söylüyor.\nAli: \"Ekvator Güneş'e kutuplardan daha yakın olduğu için sıcaktır.\"\nElif: \"Kutuplarda yazın aylarca gündüz yaşanır ama ışınlar çok eğik geldiği için hava yine soğuktur.\"\nDeniz: \"Ekvator'da ışınlar yıl boyunca dike yakın geldiği için belirgin mevsimler yaşanmaz.\"\n\n**Hangi öğrencilerin görüşleri bilimsel olarak doğrudur?**",
["Elif ve Deniz","Ali ve Elif","Yalnız Deniz","Ali, Elif ve Deniz"],
[None,"Ali'nin görüşü uzaklık yanılgısına dayanır; Ekvator'u sıcak yapan, ışınların dike yakın gelmesidir.",
 "Elif'in görüşü de doğrudur; kutuplarda uzun gündüzlere rağmen ışınlar çok eğik gelir.",
 "Güneş'e yakınlığı sıcaklığın nedeni sayıp Ali'yi de ekler; oysa sıcaklığı belirleyen, ışınların geliş açısıdır."],
"Ekvator ile kutupların Güneş'e uzaklık farkı önemsizdir; Ali'nin görüşü yanlıştır. Elif, kutuplarda uzun gündüzlere rağmen ışınların eğik gelmesi nedeniyle birim yüzeye düşen enerjinin az kaldığını doğru belirtmiştir. Deniz de Ekvator'da ışınların yıl boyunca dike yakın gelmesi nedeniyle mevsimler arası farkın az olduğunu doğru söylemiştir.",kurgu="KG18")
# 50
q("deney_yorumlama","bağlam","zor",
"Bir öğrenci, ayaklı bir küreyi masanın ortasındaki lambanın çevresinde dolaştırıyor. Kürenin eksenini hep aynı yöne eğik tutuyor ve kürede Türkiye'nin üzerine küçük bir termometre yapıştırıyor. Kürenin kuzey ucu lambaya doğru eğik olduğu konumda termometre en yüksek değeri gösteriyor.\n\n**Öğrencinin bu gözlemi gerçekte hangi durumu modellemektedir?**",
["21 Haziran'da Türkiye'ye güneş ışınlarının yılın en dik açısıyla gelmesi",
 "21 Aralık'ta Türkiye'nin Güneş'e en yakın konumda olması",
 "21 Mart'ta güneş ışınlarının Türkiye'ye dik gelmesi",
 "Türkiye'de gündüz süresinin yıl boyunca sabit olması"],
[None,"Kuzey ucu lambaya eğikken kürede Kuzey Yarım Küre Güneş'e yönelmiştir; bu 21 Aralık değil 21 Haziran'dır.",
 "21 Mart'ta eksen Güneş'e göre yana eğiktir; ayrıca ışınlar Türkiye'ye hiçbir zaman dik gelmez.",
 "Eksen eğik olduğu için gündüz süresi yıl boyunca değişir."],
"Modelde kürenin kuzey ucu lambaya doğru eğikken Kuzey Yarım Küre ışığı daha dik alır; bu konum 21 Haziran'ı temsil eder. Termometrenin en yüksek değeri göstermesi, Türkiye'ye güneş ışınlarının yılın en dik açısıyla gelmesine ve birim yüzeye düşen enerjinin artmasına karşılık gelir. B seçeneği hem tarihi hem de nedeni (uzaklık) yanlış veren öğrencinin seçeneğidir.")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None,**e):
    d=dict(tip=tip,z=z,k=k,p=p); d.update(e)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P32"]=("""One panel: materials laid out on a white classroom table, seen from slightly above. In the centre a desk lamp with a bare bright bulb. Next to it a small school globe on a stand whose axis is tilted (the stand can be carried around), two small identical stick thermometers, a roll of tape, a protractor, a pencil and a sheet of white paper with a large circle drawn on it (the path to carry the globe around the lamp). All objects clearly separated. No people, no text, no numbers readable.""",[])
o("deney_tasarimi","orta",
"Bir fen kulübünün malzeme masasında lamba, ekseni eğik ayaklı bir küre, iki küçük termometre, bant, açıölçer ve üzerine büyük bir çember çizilmiş kâğıt bulunuyor. Kulüp, \"Eksen eğikliği, bir yarım kürenin aldığı enerjiyi yıl içinde nasıl değiştirir?\" sorusunu bu malzemelerle modellemek istiyor.",
[("Modeldeki lambanın, kürenin ve kâğıttaki çemberin neyi temsil ettiğini yazınız.","Lamba Güneş'i, küre Dünya'yı, çember Dünya'nın Güneş çevresindeki yörüngesini (dolanma yolunu) temsil eder.",2,
  "Üç öğeden ikisini doğru eşleştiren cevap 1 puan."),
 ("Termometreleri nereye yapıştırmalı ve küreyi çember üzerinde nasıl dolaştırmalıdır? Eksenin yönüne dikkat ederek yazınız.","Termometrelerden biri kürede Kuzey Yarım Küre'deki bir noktaya (örneğin Türkiye), diğeri Güney Yarım Küre'de aynı enlemdeki bir noktaya yapıştırılır. Küre çember üzerinde dört konuma götürülürken eksen hep aynı yöne (örneğin sınıfın kapısına doğru) eğik tutulur, lambaya döndürülmez.",3,
  "Termometrelerin iki yarım küreye konacağını ve eksenin hep aynı yönde tutulacağını belirtip ölçümün nasıl yapılacağını yazmayan cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
 ("Kürenin kuzey ucunun lambaya doğru eğik olduğu konumda termometrelerde gözlenecek farkı tahmin ediniz. Bu konumun gerçekte karşılık geldiği tarihi yazınız.","Kuzey Yarım Küre'deki termometrenin daha çok ısınması beklenir; çünkü ışık bu bölgeye dike yakın gelir. Bu konum 21 Haziran'a karşılık gelir.",2,
  "Beklenen gözlemi doğru yazıp tarihi yanlış veren ya da tarihi doğru verip gözlemi açıklamayan cevap 1 puan.")],"P32",kurgu="KG12",islev="Öğrenci masadaki malzemelerin özellikleri bilgisini yalnız görselden alır.")
# O2

o(tip="gozlem_yorumlama",z="zor",kurgu="KG6",
k="Dünya turuna çıkan bir denizci, teknenin konumunu yazmayı unuttuğu seyir defterinde yalnız şu gözlemleri bırakmıştır:\n21 Haziran – Gündüz 9 saat 30 dakika sürdü.\n23 Eylül – Gece ile gündüz eşitti.\n21 Aralık – Öğle vakti direğin gölgesi hiç oluşmadı, Güneş tam tepedeydi.",
p=[("Teknenin 21 Haziran'da hangi yarım kürede olduğunu gerekçesiyle belirleyiniz.",
"Güney Yarım Küre'dedir; çünkü 21 Haziran'da bu yarım küre Güneş'ten uzağa eğiktir ve gündüzler 12 saatten kısadır.",2,
"'Güney' yazıp gündüz süresiyle ilişki kurmayan cevap 1 puan."),
("Teknenin 21 Aralık'ta hangi paralel üzerinde olduğunu bulunuz. Cevabınızı güneş ışınlarının geliş açısıyla açıklayınız.",
"Oğlak Dönencesi üzerindedir. Güneş'in öğle vakti tam tepede olması ışınların dik geldiğini gösterir; 21 Aralık'ta ışınlar yalnız Oğlak Dönencesi'ne dik gelir.",3,
"Işınların dik geldiğini yazıp dönenceyi yanlış belirten cevap 1 puan; dönenceyi doğru yazıp gerekçe göstermeyen cevap 2 puan."),
("23 Eylül kaydından teknenin yarım küresinin bulunup bulunamayacağını nedeniyle yazınız.",
"Bulunamaz; 23 Eylül'de Dünya'nın her yerinde gece ile gündüz eşittir, bu bilgi iki yarım küreyi ayırt etmez.",2,
"'Bulunamaz' deyip eşitliğin her yerde yaşandığını belirtmeyen cevap 1 puan.")])

# O3
CIZ["P34"]=tablo(["Ölçüm","Öğle vakti gölge boyu (1 m çubuk)","Gündüz süresi"],[["A","2,00 m","9 sa 10 dk"],["B","0,84 m","12 sa"],["C","0,30 m","14 sa 50 dk"],["D","0,84 m","12 sa"]],gen=(5.2,1.9))
o("veri_yorumlama","orta",
"Ankara'da bir öğrenci, bahçeye dik çaktığı 1 metrelik çubuğun öğle vakti gölgesini ve o günün gündüz süresini 21 Mart, 21 Haziran, 23 Eylül ve 21 Aralık'ta kaydediyor; ancak tablodaki ölçümleri tarihlere göre sıralamayı unutuyor.",
[("A ve C ölçümleri hangi tarihlere aittir? Gerekçesiyle yazınız.","A: 21 Aralık (gölge en uzun, gündüz en kısa). C: 21 Haziran (gölge en kısa, gündüz en uzun).",2,
  "İki tarihi doğru verip gerekçe yazmayan ya da yalnız bir tarihi gerekçesiyle veren cevap 1 puan."),
 ("B ve D ölçümlerinin aynı çıkmasının nedenini açıklayınız.","B ve D, 21 Mart ile 23 Eylül'e aittir; bu tarihlerde güneş ışınları Ekvator'a dik gelir. Ankara'ya ışınlar iki tarihte de aynı açıyla gelir ve her yerde gece ile gündüz eşittir.",2,
  "Ekinoks tarihlerini belirtip ışınların aynı açıyla geldiğini ya da gece-gündüz eşitliğini açıklamayan cevap 1 puan."),
 ("Gölge boyu ile gündüz süresi arasında nasıl bir ilişki vardır? Bu ilişkinin nedenini eksen eğikliğiyle açıklayınız.","Gölge kısaldıkça gündüz uzar (ters ilişki). Kuzey Yarım Küre Güneş'e eğik olduğunda ışınlar Ankara'ya daha dik gelir (gölge kısalır) ve paralelin aydınlık kısmı büyür (gündüz uzar).",3,
  "İlişkiyi doğru yazıp eksen eğikliğiyle bağlantısını yalnız gölge ya da yalnız gündüz için kuran cevap 2 puan; yalnız ilişkiyi yazan cevap 1 puan.")],"P34")
# O4
def _p35(ax):
    ay=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]; dek=[-20.1,-11.2,0,11.6,20.1,23.4,20.4,12.1,0,-11.5,-20.2,-23.4]
    for e,s,l in ((0,"-^","X şehri"),(40,"-o","Y şehri"),(-40,"-s","Z şehri")): ax.plot(ay,[gun_suresi(e,d) for d in dek],s,ms=4,label=l)
    ax.set_ylabel("Gündüz süresi (saat)"); ax.set_ylim(8,16.5); ax.grid(alpha=.3); ax.legend(fontsize=8.5,ncol=3,loc="upper center"); ax.tick_params(axis="x",labelsize=8.5); ax.spines[["top","right"]].set_visible(False)

def _p72(ax):
    ay=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]; v=[435,400,360,320,290,275,285,310,360,395,430,445]
    ax.bar(range(12),v,color="#ffe082",ec="#333"); ax.set_xticks(range(12)); ax.set_xticklabels(ay,fontsize=9); ax.set_ylim(0,500)
    for i,b in enumerate(v): ax.text(i,b+8,str(b),ha="center",fontsize=8)
    ax.set_ylabel("Lambaların aylık yanma süresi (saat)",fontsize=8.8); ax.spines[["top","right"]].set_visible(False)
CIZ["P72"]=(_p72,(5.8,3.1))
o(tip="grafik_yorumlama",z="zor",g="P72",kurgu="KG3",islev="Öğrenci lambaların aylara göre yanma sürelerini yalnız görselden alır.",
k="Kayseri'deki bir parkın lambaları gün batınca kendiliğinden yanıyor, gün doğunca sönüyor. Belediyede çalışan bir mühendis, lambaların her ay toplam kaç saat yandığını grafiğe aktarıyor.",
p=[("Lambaların en uzun ve en kısa süre yandığı ayları yazınız. Bu farkı eksen eğikliğiyle ilişkilendirerek açıklayınız.",
"En uzun Aralık (445 saat), en kısa Haziran (275 saat). Eksen eğikliği nedeniyle Kuzey Yarım Küre Aralık'ta Güneş'ten uzağa eğiktir ve geceler uzundur; Haziran'da Güneş'e doğru eğiktir ve geceler kısadır.",3,
"Ayları doğru yazıp nedeni yalnız 'geceler uzun' diye açıklayan cevap 2 puan; yalnız ayları yazan cevap 1 puan."),
("Mart ve Eylül değerlerinin birbirine eşit olmasının nedenini yazınız.",
"Bu ayların içinde 21 Mart ve 23 Eylül vardır; bu tarihlerde gece ile gündüz eşittir. İki ayda da geceler ortalama yaklaşık 12 saat sürdüğü için lambalar aynı süre yanmıştır.",2,
"Gece ile gündüzün eşitliğini yazıp lambaların yanma süresiyle ilişkilendirmeyen cevap 1 puan."),
("Aynı lambalar, Kayseri ile Ekvator'a eşit uzaklıkta olan Güney Yarım Küre'deki bir kente takılsaydı en çok hangi ayda yanacağını gerekçesiyle tahmin ediniz.",
"Haziran'da; çünkü Haziran'da Güney Yarım Küre Güneş'ten uzağa eğiktir, orada kış başlar ve yılın en uzun geceleri yaşanır.",2,
"'Haziran' yazıp yarım kürelerin ters mevsimler yaşadığını belirtmeyen cevap 1 puan.")])

# O5 — çözüm tasarlatan
GEM["P36"]=("""Two panels side by side, the same small one-storey house in cross-section side view, with a large south-facing window on the left wall and a horizontal roof overhang (eave) sticking out above the window. The Sun is on the left. Panel 1 (summer noon): the Sun is HIGH; a few straight parallel sunbeams come steeply from the upper left and are blocked by the roof overhang, so only a small strip of sunlight falls just inside the window on the floor; the room is shaded. Panel 2 (winter noon): the Sun is LOW; parallel sunbeams come at a low angle, pass under the overhang through the window and reach deep into the room, lighting the floor up to the back wall. A sofa and a plant inside the room. No text, no numbers.""",["Yaz öğlesi","Kış öğlesi"])
o("karar_tercih","zor",
"Bir mimar, Türkiye'de inşa edeceği bir evin güneye bakan penceresinin üstüne belirli uzunlukta bir çatı saçağı tasarlıyor. Çizimde aynı evin yaz ve kış öğlesindeki durumu gösterilmiştir.",
[("Saçağın yazın güneş ışığını engelleyip kışın engellememesinin nedenini açıklayınız.","Yazın Güneş öğle vakti yüksekte olduğu için ışınlar dike yakın bir açıyla gelir ve saçak onları keser. Kışın Güneş alçakta olduğu için ışınlar eğik gelir ve saçağın altından geçerek odaya girer.",3,
  "Güneş'in yaz ve kıştaki yüksekliğini karşılaştırıp saçakla ilişkisini yalnız bir mevsim için açıklayan cevap 2 puan; yalnız \"yazın Güneş yüksektedir\" diyen cevap 1 puan."),
 ("Bu tasarımın evde yaşayanlara yazın ve kışın sağlayacağı birer yararı yazınız.","Yazın odanın doğrudan güneş almaması evin aşırı ısınmasını önler (soğutma ihtiyacını azaltır); kışın odaya giren güneş ışığı evi ısıtır ve ısınma giderini azaltır.",2,
  "Yararlardan yalnız birini yazan cevap 1 puan."),
 ("Aynı ev Güney Yarım Küre'de, örneğin Avustralya'da yapılsaydı pencere ve saçak hangi yöne bakmalıydı? Gerekçesini yazınız.","Kuzeye bakmalıydı; Güney Yarım Küre'de öğle vakti Güneş kuzey gökyüzünde görülür.",2,
  "\"Kuzeye\" deyip gerekçe yazmayan cevap 1 puan.")],"P36",kurgu="KG5",islev="Öğrenci ışınların saçağa göre izlediği yol bilgisini yalnız görselden alır.")
# O6
CIZ["P37"]=yorunge4(et=("21 Haziran","21 Aralık","23 Eylül","21 Mart"),aci=(0,90,180,270),gen=(6,3.4))
o("hata_bulma","orta",
"Ödevi için Dünya'nın yörüngesini çizen bir öğrenci, dört konumun yanına tarih yazıyor. Çizimde eksen hep aynı yöne eğiktir ve Dünya oklarla gösterilen yönde dolanır. Öğretmeni, tarihlerden bazılarının yanlış yazıldığını söylüyor.",
[("Hangi konumların tarihleri yanlış yazılmıştır? Doğru tarihlerini yazınız.","Güneş'in solundaki konum (öğrencinin 23 Eylül yazdığı) 21 Aralık olmalıdır; çünkü orada Kuzey Kutbu Güneş'ten uzağa eğiktir. Üstteki konum (öğrencinin 21 Aralık yazdığı) ise 23 Eylül olmalıdır. Sağdaki 21 Haziran ve alttaki 21 Mart doğrudur.",4,
  "İki hatalı konumu bulup yalnız birinin doğru tarihini veren cevap 3 puan; iki hatalı konumu bulup tarihlerini düzeltmeyen cevap 2 puan; yalnız bir hatalı konumu bulan cevap 1 puan."),
 ("Doğru tarihleri belirlerken hangi ipucunu kullandınız?","Eksenin kuzey ucunun Güneş'e göre durumunu: Güneş'e doğru eğikse 21 Haziran, Güneş'ten uzağa eğikse 21 Aralık, Güneş'e göre yana eğikse ekinoks; ekinokslar arasındaki sıra da okların yönüne göre belirlenir.",2,
  "Eksenin Güneş'e göre durumunu yazıp okların yönünü dikkate almayan cevap 1 puan.")],"P37",kurgu="KG4",islev="Öğrenci konumlara yazılan tarihler ve eksenin yönü bilgisini yalnız görselden alır.")
# O7
def _p38(ax):
    for p,(x0,ang,et) in enumerate(((0,90,"1. durum"),(7.5,30,"2. durum"))):
        ax.add_patch(Rectangle((x0,-.25),6.5,.25,fc="#eeeeee",ec="#888"))
        for i in range(14): ax.plot([x0+i*.5,x0+i*.5],[-.25,0],c="#bbb",lw=.5)
        a=math.radians(ang); half=.5/math.sin(a); cx=x0+3.25; d=3.0
        poly=[(cx-half,0),(cx+half,0),(cx+half-d*math.cos(a),d*math.sin(a)),(cx-half-d*math.cos(a),d*math.sin(a))]
        ax.add_patch(Polygon(poly,fc="#fff176",ec="#f9a825",alpha=.85)); ax.plot([cx-half,cx+half],[0,0],c="#e65100",lw=4)
        ax.text(cx,-.6,et,ha="center",fontsize=10,weight="bold")
    ax.text(0,3.3,"Eşit genişlikteki ışık demetleri; zemindeki her kare 0,5 birimdir.",fontsize=8.5)
    ax.set_xlim(-.3,14.3); ax.set_ylim(-.95,3.6); ax.set_aspect("equal"); ax.axis("off")

o(tip="model_benzetme",z="orta",kurgu="KG12",
k="Rüzgârsız bir günde yağmur dik yağarken Deniz, bahçeye özdeş iki tepsi bırakıyor. Birini yatay, ötekini bir takozla eğik yerleştiriyor. Yağmur dinince yatay tepside 600 mL, eğik tepside 300 mL su biriktiğini ölçüyor. Deniz bu gözlemi, güneş ışınlarının yeryüzünü ısıtmasını anlatan bir model olarak kullanmak istiyor.",
p=[("Yağmurun, tepsilerin ve biriken su miktarının modelde neye karşılık geldiğini yazınız.",
"Yağmur güneş ışınlarını, tepsiler ışınların düştüğü yeryüzü parçalarını, biriken su miktarı aynı büyüklükteki yüzeye düşen enerjiyi temsil eder.",3,
"Her doğru karşılık 1 puandır."),
("Türkiye'nin Aralık ayındaki durumunu temsil eden tepsiyi seçiniz. Seçiminizi ölçüm sonuçlarıyla gerekçelendiriniz.",
"Eğik tepsi. Aynı büyüklükteki tepside yatay olanın yarısı kadar su birikmiştir; Aralık'ta da ışınlar Türkiye'ye eğik geldiği için birim yüzeye düşen enerji azalır.",2,
"Eğik tepsiyi seçip ölçüm sonuçlarını kullanmayan cevap 1 puan."),
("Yaz ile kış arasındaki sıcaklık farkını etkileyen, ancak bu modelin gösteremediği bir etkeni yazınız.",
"Gündüz süresi. Yazın gündüzler uzun olduğu için yeryüzü daha uzun süre ısınır; model yalnız geliş açısının etkisini gösterir.",2,
"Gündüz süresini yazıp ısınmayla ilişkisini kurmayan cevap 1 puan; 'Güneş'e uzaklık' yazan cevaba puan verilmez.")])

# O8 — deney tasarlatan
GEM["P39"]=("""One panel, a sunny school yard at noon, side view. Two middle-school students (a boy and a girl, normal proportions, school uniforms) are measuring the shadow of a straight vertical wooden stick fixed in a flat sandy patch of ground: the girl holds a measuring tape along the shadow on the ground, the boy writes in a notebook. A plumb line hangs next to the stick to show it is vertical. The school building is in the background. No text, no numbers.""",[])
o("deney_tasarimi","zor",
"Ankara'daki bir okulda iki öğrenci, okul bahçesine dik olarak sabitledikleri bir çubuğun gölgesini ölçüyor. Öğrenciler, gölge boyunun yıl boyunca nasıl değiştiğini bir yıl süren bir gözlem projesiyle incelemek istiyor.",
[("Bu projede gölge boyunu her seferinde hangi koşullarda ölçmeleri gerekir? En az iki koşul yazınız ve nedenini açıklayınız.","Her ölçüm günün aynı saatinde (öğle vakti) ve aynı çubukla, aynı yerde yapılmalıdır; çünkü gölge boyu gün içinde de değişir, yalnız mevsimin etkisinin görülmesi için diğer koşullar sabit tutulmalıdır.",3,
  "İki koşulu yazıp nedenini açıklamayan cevap 2 puan; yalnız bir koşul yazan cevap 1 puan."),
 ("Ölçümlerin hangi aralıklarla yapılacağını ve verilerin nasıl gösterileceğini planlayınız.","Örneğin her ayın 21'inde (ya da her hafta) ölçüm yapıp sonuçları ay-gölge boyu tablosuna ve çizgi grafiğine aktarmalıdırlar.",2,
  "Düzenli bir ölçüm aralığı önerip veri gösterimini yazmayan ya da yalnız gösterimi yazan cevap 1 puan."),
 ("Ölçümlerin sonunda grafikte gölge boyunun en kısa ve en uzun olduğu tarihleri tahmin ediniz.","En kısa 21 Haziran civarında, en uzun 21 Aralık civarında olur.",2,
  "İki tarihten yalnız birini doğru tahmin eden cevap 1 puan.")],"P39",kurgu="KG11",islev="Öğrenci ölçümün nasıl yapıldığı bilgisini yalnız görselden alır.")
# O9
CIZ["P40"]=kure_ciz(egim=45,par=False,baslik="Ekseni 45° eğik hayalî bir gezegen")
o("varsayim","zor",
"Bir bilim kurgu romanında, dönme ekseni dolanma düzlemine dik doğruyla 45°'lik açı yapan, Dünya'ya benzeyen bir gezegen anlatılıyor. Çizimde gezegenin kuzey ucunun yıldızına doğru eğik olduğu konum verilmiştir.",
[("Bu gezegende yaz ile kış arasındaki fark Dünya'dakine göre nasıl olur? Gerekçesiyle yazınız.","Daha büyük olur; eksen daha çok eğik olduğu için bir yere gelen ışınların geliş açısı ve gündüz süresi yıl içinde Dünya'dakinden çok daha fazla değişir.",3,
  "Farkın büyüyeceğini yazıp yalnız geliş açısını ya da yalnız gündüz süresini gerekçe olarak veren cevap 2 puan; yalnız \"daha büyük olur\" diyen cevap 1 puan."),
 ("Çizimdeki konumda 24 saat gündüz yaşanan bölge Dünya'dakine göre daha büyük mü, daha küçük mü olur? Açıklayınız.","Daha büyük olur; eksen eğikliği 45° olduğunda kuzey kutbundan itibaren 45. paralele kadar olan bölge sürekli aydınlıkta kalır, Dünya'da bu sınır yaklaşık 66,5. paraleldir.",2,
  "\"Daha büyük\" deyip gerekçe yazmayan cevap 1 puan.")],"P40")
# O10
def _p41(ax):
    ay=["21 Mar","21 Haz","23 Eyl","21 Ara"]; dek=[0,EG,0,-EG]; x=np.arange(4)
    a=[90-36+d for d in dek]; b=[90-42+d for d in dek]
    ax.bar(x-.18,a,.36,color="#ffb74d",ec="#333",label="Anamur (36° K)"); ax.bar(x+.18,b,.36,color="#90caf9",ec="#333",label="Sinop (42° K)")
    for i in range(4): ax.text(i-.18,a[i]+1,f"{a[i]:.0f}°",ha="center",fontsize=8); ax.text(i+.18,b[i]+1,f"{b[i]:.0f}°",ha="center",fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels(ay); ax.set_ylabel("Öğle vakti Güneş'in\nufuktan yüksekliği (°)"); ax.set_ylim(0,90); ax.legend(fontsize=8.5,loc="upper right"); ax.spines[["top","right"]].set_visible(False)
CIZ["P41"]=(_p41,(5.4,3.0))
o("karsilastirma","orta",
"Bir astronomi kulübü, Anamur ve Sinop'ta dört önemli tarihte öğle vakti Güneş'in ufuktan yüksekliğini hesaplayıp grafiğe aktarıyor.",
[("Aynı tarihte hangi şehirde öğle vakti dik bir çubuğun gölgesi daha uzun olur? Grafikten bir veriyle açıklayınız.","Sinop'ta; örneğin 21 Aralık'ta Güneş Sinop'ta 25°, Anamur'da 31° yüksekliktedir. Güneş daha alçakta olduğu için ışınlar daha eğik gelir ve gölge daha uzun olur.",2,
  "Sinop'u seçip grafikten veri kullanmayan cevap 1 puan."),
 ("Her iki şehirde de 21 Haziran ile 21 Aralık arasındaki yükseklik farkı yaklaşık kaç derecedir? Bu farkın nedenini yazınız.","Yaklaşık 47°'dir; bu fark eksen eğikliğinin (yaklaşık 23,5°) iki katıdır. Işınların dik geldiği paralel Yengeç ve Oğlak dönenceleri arasında yer değiştirdiği için öğle yüksekliği yaz ile kış arasında bu kadar değişir.",3,
  "Farkı doğru bulup nedenini eksen eğikliğine bağlamayan cevap 2 puan; farkı yaklaşık doğru bulan ama hesabı göstermeyen cevap 1 puan.")],"P41",kurgu="KG3",islev="Öğrenci iki şehirde Güneş'in öğle yüksekliği bilgisini yalnız görselden alır.")
# O11
o(tip="gorus_degerlendirme",z="orta",kurgu="KG18",
k="Bir spor kulübü, Şili'nin orta enlemlerindeki bir kayak merkezinde yarış düzenleyecek. Yarışın doğal karla yapılması isteniyor.\nArda: \"Yarışı Ocak'ta yapalım; Ocak Dünya'nın her yerinde kış ayıdır.\"\nBeren: \"Yarışı Temmuz'da yapalım; Şili'de o ayda kış yaşanır.\"",
p=[("Hangi öğrencinin önerisinin uygun olduğunu eksen eğikliğinden yararlanarak açıklayınız.",
"Beren'in önerisi uygundur. Temmuz'da Kuzey Yarım Küre Güneş'e doğru, Şili'nin bulunduğu Güney Yarım Küre Güneş'ten uzağa eğiktir; bu yüzden Şili'de kış yaşanır.",3,
"Beren'i seçip yalnız 'orada mevsimler terstir' yazan cevap 2 puan; gerekçesiz seçim 1 puan."),
("Yarış Arda'nın önerdiği ayda yapılsaydı Şili'deki gündüz süresi ile ışınların geliş açısının nasıl olacağını yazınız.",
"Ocak'ta Şili'de yaz yaşanır: gündüzler geceden uzundur ve güneş ışınları yılın diğer zamanlarına göre dike yakın gelir.",2,
"İki özellikten yalnız birini doğru yazan cevap 1 puan."),
("Arda'nın sözünü bilimsel olarak doğru olacak biçimde yeniden yazınız.",
"Örnek: 'Ocak Kuzey Yarım Küre'de kış, Güney Yarım Küre'de yaz ayıdır.'",2,
"Yalnız bir yarım küreden söz eden doğru cümle 1 puan.")])

# O12

GEM["P73"]=("Two equal panels side by side showing the same simple living room in side view, same furniture, same grey cat, at noon, with one tall window on the left wall. Panel 1: outside the window a bare snowy tree; the sunlight comes in at a very low slanting angle and makes a long bright patch that reaches across the whole floor to the back wall on the right; the cat sleeps in the bright patch near the back wall. Panel 2: outside the window a green leafy tree; the sunlight comes in very steeply and makes only a short bright patch on the floor right next to the window; the cat sleeps in that short patch by the window. The Sun itself is not visible. No text, letters or numbers; leave an empty band under the panels.",["1. gün","2. gün"])
o(tip="gozlem_yorumlama",z="kolay",g="P73",kurgu="KG3",islev="Öğrenci güneş ışığının odanın neresine kadar ulaştığını yalnız görselden alır.",
k="Kedisi Boncuk'un hep güneş alan yerde uyuduğunu fark eden Ela, yılın iki farklı gününde öğle vakti aynı odanın resmini çiziyor. Odanın penceresi güneye bakıyor ve ev Eskişehir'de bulunuyor.",
p=[("Hangi günde güneş ışınlarının daha eğik geldiğini, odadaki aydınlık bölgeden yararlanarak açıklayınız.",
"1. günde. Işınlar eğik geldiği için pencereden giren ışık odanın içine, arka duvara kadar ulaşmış ve uzun bir aydınlık bölge oluşturmuştur.",3,
"1. günü seçip aydınlık bölgenin uzunluğuna değinmeyen cevap 1 puan."),
("Bu iki günün 21 Haziran ve 21 Aralık olduğu bilindiğine göre her resmi tarihiyle eşleştiriniz.",
"1. gün 21 Aralık, 2. gün 21 Haziran'dır.",2,
"Yalnız ağaç ve kar ipucuna dayanarak doğru eşleştiren cevap da tam puan alır; tarihleri ters yazan cevaba puan verilmez."),
("Boncuk'un uyuma yerinin 21 Aralık'tan 21 Haziran'a kadar nasıl değişeceğini nedeniyle yazınız.",
"Arka duvarın yanından pencereye doğru yaklaşır; çünkü Güneş öğle vakti her gün biraz daha yükselir, ışınlar daha dik gelir ve aydınlık bölge kısalır.",2,
"Yer değiştirmenin yönünü yazıp ışınların geliş açısındaki değişmeye bağlamayan cevap 1 puan.")])

# O13

def _p74(ax):
    x=[0,10,EG,40,50,60,80]; y=[90-abs(l-EG) for l in x]
    ax.plot([0,EG,80],[90-EG,90,90-(80-EG)],c="#ef6c00",lw=1.8); ax.plot(x,y,"o",c="#ef6c00",ms=5)
    for a,b in zip(x,y): ax.text(a+(1.2 if a>=EG else -1.2),b+2.5,f"{b:.0f}°",fontsize=8.8,ha="left" if a>=EG else "center")
    ax.set_xticks([0,10,EG,40,50,60,80]); ax.set_xticklabels(["0°\n(Ekvator)","10°","23,5°","40°","50°","60°","80°"],fontsize=8.8)
    ax.set_xlim(-4,86); ax.set_ylim(0,100); ax.set_xlabel("Kuzey enlemi",fontsize=9.5); ax.set_ylabel("Öğle vakti Güneş'in\nufuktan yüksekliği (°)",fontsize=9.5); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
CIZ["P74"]=(_p74,(5.6,3.2))
o(tip="veri_yorumlama",z="zor",g="P74",kurgu="KG3",islev="Öğrenci farklı enlemlerde Güneş'in öğle yüksekliğini yalnız görselden alır.",
k="Aynı boylam üzerindeki gözlem evlerinde çalışan araştırmacılar, yılın belirli bir gününde öğle vakti Güneş'in ufuktan yüksekliğini aynı anda ölçüyor. Ölçümler, Ekvator'dan kuzeye doğru sıralanarak grafiğe aktarılıyor.",
p=[("Güneş ışınlarının dik geldiği enlemi grafikten bulunuz. Ölçümlerin yapıldığı tarihi bu bilgiye dayanarak belirleyiniz.",
"Işınlar 23,5° Kuzey enlemine, yani Yengeç Dönencesi'ne dik (90°) gelmektedir. Bu durum yalnız 21 Haziran'da yaşanır.",3,
"Enlemi doğru bulup tarihi yazmayan cevap 2 puan; en yüksek değeri okuyup enlemi dönenceyle ilişkilendirmeyen cevap 1 puan."),
("40° enlemindeki 1 metrelik çubuğun öğle gölgesi ile 60° enlemindekini karşılaştırınız ve nedenini yazınız.",
"60° enlemindeki gölge daha uzundur; Güneş orada yaklaşık 53° yükseklikte, 40° enleminde ise yaklaşık 73° yüksekliktedir. Işınlar daha eğik geldiği için gölge uzar.",2,
"Gölgeyi doğru karşılaştırıp grafikteki yüksekliklerden yararlanmayan cevap 1 puan."),
("Ölçümler altı ay sonra yinelenseydi 40° enlemindeki değerin nasıl değişeceğini gerekçesiyle tahmin ediniz.",
"Azalırdı (yaklaşık 27° olurdu); çünkü 21 Aralık'ta Kuzey Yarım Küre Güneş'ten uzağa eğiktir ve ışınlar çok daha eğik gelir.",2,
"'Azalır' yazıp eksen eğikliğine değinmeyen cevap 1 puan; sayısal değer istenmez.")])

# O14 — çözüm tasarlatan
CIZ["P75"]=cubuk(["21 Mart","21 Haziran","23 Eylül","21 Aralık"],[8.4,3.0,8.4,20.0],"Binanın öğle vakti gölgesi (m)",ylim=(0,24))
o(tip="karar_tercih",z="orta",g="P75",kurgu="KG8",islev="Öğrenci binanın dört tarihteki gölge boyunu yalnız görselden alır.",
k="Ankara'da 10 metre yüksekliğindeki bir okul binasının kuzeyine çocuk parkı yapılacak. Şehir plancısı Aylin Hanım, binanın öğle vakti kuzeye doğru uzanan gölgesinin boyunu dört tarih için hesaplayıp grafiğe aktarıyor. Park, binaya 6 metre ya da 14 metre uzaklıktaki bir alana kurulabilir.",
p=[("Yazın öğle vakti gölgede kalması istenen bir kum havuzunun 6 metre uzağa kurulmasının uygun olup olmadığını grafikteki veriyle değerlendiriniz.",
"Uygun değildir; 21 Haziran'da gölge yalnız 3 metreye ulaşır, 6 metre uzaktaki kum havuzu güneşte kalır.",2,
"'Uygun değildir' yazıp grafikteki değeri kullanmayan cevap 1 puan."),
("14 metre uzaktaki alanın hangi tarihlerde öğle vakti güneş alacağını belirleyiniz. Kışın gölgede kalmasının nedenini açıklayınız.",
"21 Mart, 21 Haziran ve 23 Eylül'de güneş alır; gölge 14 metreden kısadır. 21 Aralık'ta gölge 20 metreye uzar, çünkü ışınlar Ankara'ya yılın en eğik açısıyla gelir.",3,
"Tarihleri doğru belirleyip nedeni açıklamayan cevap 2 puan; yalnız 21 Aralık'ı ayıran cevap 1 puan."),
("Aynı bina Güney Yarım Küre'de aynı enlemde yapılsaydı gölgenin en uzun olacağı tarihi ve gölgenin uzanacağı yönü yazınız.",
"21 Haziran'da en uzun olur ve güneye doğru uzanır; çünkü o tarihte orada kış başlar ve Güneş öğle vakti kuzey yönünde görülür.",2,
"Tarih ya da yönden yalnız birini doğru yazan cevap 1 puan.")])

# O15
o("varsayim","zor",
"Bir gezegen bilimci, Mars'ın dönme ekseninin dolanma düzlemine dik doğruyla yaklaşık 25°'lik açı yaptığını ve Mars'ın Güneş çevresindeki bir turunu yaklaşık 687 Dünya gününde tamamladığını anlatıyor.",
[("Mars'ta mevsimler oluşur mu? Gerekçesiyle tahmin ediniz.","Oluşur; çünkü Mars'ın da ekseni eğiktir (yaklaşık 25°) ve Güneş çevresinde dolanır. Bu nedenle yarım kürelerine düşen güneş ışınlarının açısı yıl içinde değişir.",2,
  "\"Oluşur\" deyip yalnız eksen eğikliğini ya da yalnız dolanmayı gerekçe olarak yazan cevap 1 puan."),
 ("Mars'taki bir mevsim Dünya'dakine göre daha uzun mu, daha kısa mı sürer? Açıklayınız.","Daha uzun sürer; Mars'ın bir yılı yaklaşık 687 gün olduğundan dört mevsim bu uzun süreye yayılır, her mevsim Dünya'dakinin yaklaşık iki katı sürer.",2,
  "\"Daha uzun\" deyip gerekçe olarak dolanma süresini kullanmayan cevap 1 puan."),
 ("Mars'ta yaz ile kış arasındaki farkı eksen eğikliği bakımından Dünya'dakiyle karşılaştırınız.","Evet; Mars'ın eksen eğikliği (yaklaşık 25°) Dünya'nınkine (yaklaşık 23,5°) çok yakındır. Bu yüzden geliş açısındaki yıllık değişim benzerdir.",2,
  "Benzer olacağını söyleyip iki eğikliği karşılaştırmayan cevap 1 puan.")],kurgu="KG14")
