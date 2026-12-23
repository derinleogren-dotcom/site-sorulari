KOD="F.8.3.1.1"; AD="Katı basıncını etkileyen değişkenleri deneyerek keşfeder."
from ciz import *
# ---- bu kazanıma özgü çizim yardımcıları (ölçekli kum/sünger düzeneği, kareli taban izi, çizgi grafiği)
import matplotlib.colors as mc
from matplotlib.patches import Rectangle, Polygon
ZR={"kum":"#f0d9a0","sünger":"#f7e47a","hamur":"#b9dd9a","kar":"#e6eef8","masa":"#c8a27a"}
def _ton(c,f): r,g,b=mc.to_rgb(c); return (min(1,r*f),min(1,g*f),min(1,b*f)) if f<1 else (r+(1-r)*(f-1),g+(1-g)*(f-1),b+(1-b)*(f-1))
def kutu(ax,x,y,w,h,dz,c="#d9774a",yazi=None,fs=9):
    ox,oy=dz*.5,dz*.35
    ax.add_patch(Polygon([(x,y+h),(x+ox,y+h+oy),(x+w+ox,y+h+oy),(x+w,y+h)],fc=_ton(c,1.35),ec="#333",lw=1,zorder=3))
    ax.add_patch(Polygon([(x+w,y),(x+w+ox,y+oy),(x+w+ox,y+h+oy),(x+w,y+h)],fc=_ton(c,.75),ec="#333",lw=1,zorder=3))
    ax.add_patch(Rectangle((x,y),w,h,fc=c,ec="#333",lw=1,zorder=3))
    if yazi: ax.text(x+w/2,y+h/2,yazi,ha="center",va="center",fontsize=fs,weight="bold",zorder=5,color="white" if sum(mc.to_rgb(c))<1.9 else "#222")
def duzenek(paneller,zemin="kum",D=5,s=.25,olc=True,baslik="",gen=None,cetvel_et="cm"):
    """panel: w,h,dz (çizim birimi), n (üst üste blok), yazi (her blokta), d (batma cm), et, alt (altta yazı), c (renk),
       kupler: [(i,j)] birim küp yerleşimi (i yatay, j dikey) w=h=dz küp kenarı, olcu: (w_et,dz_et,h_et)"""
    def f(ax):
        x=0; ust=0; Dz=D*s
        for p in paneller:
            w=p.get("w",1); dz=p.get("dz",.5)
            gw=w*(max(i for i,j in p["kupler"])+1) if "kupler" in p else w
            W=max(gw+dz*.5,1)+(1.3 if olc else .8)
            ax.add_patch(Rectangle((x,-Dz),W,Dz,fc=ZR[zemin],ec="#7a6a50",lw=1.2,zorder=1))
            d=p.get("d",0)*s; bx=x+.35
            if "kupler" in p:
                k=p["w"]
                for (i,j) in sorted(p["kupler"],key=lambda t:(t[1],t[0])): kutu(ax,bx+i*k,-d+j*k,k,k,k,p.get("c","#7fa7d9"))
                hy=-d+(max(j for i,j in p["kupler"])+1)*k+k*.35
            else:
                h=p.get("h",.5)
                for i in range(p.get("n",1)): kutu(ax,bx,-d+i*h,w,h,dz,p.get("c","#d9774a"),p.get("yazi"))
                hy=-d+p.get("n",1)*h+dz*.35
                if p.get("olcu"):
                    a,b,c3=p["olcu"]
                    ax.text(bx+w/2,-d-.12 if d==0 else hy+.12,a,ha="center",va="top" if d==0 else "bottom",fontsize=8,zorder=6)
                    ax.text(bx+w+dz*.5+.08,-d+p.get("n",1)*h+dz*.2,b,ha="left",va="center",fontsize=8,zorder=6)
                    ax.text(bx-.06,-d+h/2,c3,ha="right",va="center",fontsize=8,zorder=6)
            ust=max(ust,hy)
            if d>0: ax.add_patch(Rectangle((bx-.02,-d),w+.04,d,fc=ZR[zemin],ec="none",alpha=.55,zorder=4))
            ax.plot([x,x+W],[0,0],c="#7a6a50",lw=1.2,zorder=4)
            if olc:
                rx=x+W-.3; ax.plot([rx,rx],[0,-Dz],c="#333",lw=1,zorder=6)
                for t in range(0,int(D*2)+1):
                    y=-t*s/2; L=.12 if t%2==0 else .06; ax.plot([rx-L,rx],[y,y],c="#333",lw=.8,zorder=6)
                    if t%2==0: ax.text(rx+.05,y,str(t//2),fontsize=6.5,va="center",zorder=6)
                ax.plot([bx+w,rx],[-d,-d],"--",c="#c62828",lw=1,zorder=6)
            if p.get("alt"): ax.text(x+W/2,-Dz-.22,p["alt"],ha="center",va="top",fontsize=8.5)
            ax.text(x+W/2,-Dz-(.55 if p.get("alt") else .22),p.get("et",""),ha="center",va="top",fontsize=12,weight="bold")
            x+=W+.45
        if olc: ax.text(x-.45,-Dz-.05,f"(cetvel: batma derinliği, {cetvel_et})",ha="right",va="top",fontsize=6.5,color="#555")
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.set_xlim(-.2,x-.25); ax.set_ylim(-Dz-1.0,ust+.25); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (max(2.2*len(paneller),4.5),3.0))
def kareli(sekiller,nx=16,ny=6,baslik="",gen=(6,2.8)):
    """sekiller: (et, [(i,j)...], yazi, renk)"""
    def f(ax):
        for i in range(nx+1): ax.plot([i,i],[0,ny],c="#bbb",lw=.6)
        for j in range(ny+1): ax.plot([0,nx],[j,j],c="#bbb",lw=.6)
        for et,hc,yazi,c in sekiller:
            for (i,j) in hc: ax.add_patch(Rectangle((i,j),1,1,fc=c,ec="#333",lw=1))
            xs=[i for i,j in hc]; ys=[j for i,j in hc]
            ax.text((min(xs)+max(xs)+1)/2,max(ys)+1.15,et,ha="center",fontsize=11,weight="bold")
            ax.text((min(xs)+max(xs)+1)/2,min(ys)-.25,yazi,ha="center",va="top",fontsize=9)
        if baslik: ax.set_title(baslik,fontsize=9.5)
        ax.set_xlim(-.3,nx+.3); ax.set_ylim(-1.2,ny+1.9); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def _cizgi2(x,ys,etik,xl,yl,baslik="",stil=("-o","-s"),ylim=None,gen=(5.2,3)):
    def f(ax):
        for y,e,s_ in zip(ys,etik,stil): ax.plot(x,y,s_,label=e)
        ax.set_xticks(x); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.35)
        if ylim: ax.set_ylim(*ylim)
        if len(ys)>1: ax.legend(fontsize=8)
        if baslik: ax.set_title(baslik,fontsize=9.5)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
def cizgi2(*a,**k): return vir(_cizgi2(*a,**k))

import re as _re, matplotlib.ticker as _mt
def vir(c):
    """Grafiklerde ondalık ayırıcıyı virgül yapar (eksen ve çubuk üstü yazılar)."""
    fn,gen=c
    def f(ax):
        fn(ax); ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        for t in ax.texts:
            if _re.fullmatch(r"-?\d+\.\d+",t.get_text()): t.set_text(t.get_text().replace(".",","))
    return (f,gen)
# ---- tuğla duruşları (20 cm x 10 cm x 5 cm; çizimde 1 birim = 10 cm): kuma değen yüz 50 / 100 / 200 cm²
UST=dict(w=1,h=2,dz=.5); YAN=dict(w=2,h=1,dz=.5); YAT=dict(w=2,h=.5,dz=1)
def tg(dur,**k): p=dict(dur); p.update(k); return p
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
CIZ["P01"]=duzenek([tg(UST,yazi="20 N",d=4,et="1"),tg(YAN,yazi="20 N",d=2,et="2"),tg(YAT,yazi="20 N",d=1,et="3")])
q("deney_tasarimi","görselli","kolay",
"Bir inşaat ustası, çırağına tuğlaların kuma nasıl yerleştirileceğini anlatmak için üç tuğlayı ıslak kum havuzuna görseldeki gibi koyuyor. Bir süre bekledikten sonra her tuğlanın kuma batma derinliğini havuzun kenarındaki cetvelden okuyor.\n\n**Ustanın bu düzenekte değiştirdiği ve ölçtüğü değişkenler hangi seçenekte doğru eşleştirilmiştir?**",
["Değiştirilen: tuğlanın kuma değen yüzeyi — Ölçülen: batma derinliği",
 "Değiştirilen: tuğlanın ağırlığı — Ölçülen: batma derinliği",
 "Değiştirilen: batma derinliği — Ölçülen: tuğlanın kuma değen yüzeyi",
 "Değiştirilen: kumun cinsi — Ölçülen: tuğlanın ağırlığı"],
[None,"Görselde üç tuğlanın da üzerinde 20 N yazar; ağırlık değiştirilmemiş, sabit tutulmuştur.",
 "Değişkenler ters çevrilmiştir: batma derinliği deneyin sonucudur, ustanın elle ayarladığı değişken değildir.",
 "Üç tuğla aynı havuzdaki aynı kuma konmuştur; kumun cinsi değişmemiş, ağırlık da ölçülmemiştir."],
"Görselde üç tuğlanın üzerinde de 20 N yazmaktadır, yani ağırlık sabit tutulmuştur; değişen, tuğlanın kuma hangi yüzüyle değdiğidir. Cetvelden okunan 4 cm, 2 cm ve 1 cm'lik batma derinlikleri ölçülen (bağımlı) değişkendir. B seçeneğini işaretleyen öğrenci tuğlaların farklı duruşlarını ağırlık farkı sanmıştır; oysa duruş ağırlığı değiştirmez.","P01")
# 2
GEM["P02"]=("""Three panels side by side, left to right, each showing an identical rectangular yellow kitchen sponge (same length, same width, same uncompressed thickness) lying flat on a white table, drawn in straight side view at eye level so the thickness of the sponge is clearly visible. On each sponge stands an identical transparent 1.5-litre plastic water bottle with a blue screw cap. Panel 1: the bottle is completely full of water and stands upright on its flat bottom; the sponge under it is pressed down by about one third of its thickness, the dent exactly as wide as the bottle bottom. Panel 2: the bottle is completely full of water but turned upside down, standing on its small cap; the sponge is pressed down by about two thirds of its thickness in a narrow deep dent only as wide as the cap. Panel 3: the bottle is filled only to half of its height (the water level clearly visible in the middle of the bottle) and stands upright on its flat bottom; the sponge is pressed down by only about one sixth of its thickness. The uncompressed parts of the three sponges must look exactly equal so the dents can be compared. No hands, no people, no text, no numbers, no arrows.""",["1","2","3"])
q("deney_tasarimi","görselli","orta",
"Defne, mutfakta bulduğu malzemelerle basıncı incelemek istiyor. Özdeş pet şişeleri özdeş bulaşık süngerlerinin üzerine görseldeki gibi yerleştiriyor ve süngerlerin ne kadar çöktüğünü karşılaştırıyor.\n\n**Defne, ağırlığın basınca etkisini göstermek için hangi düzenekleri karşılaştırmalıdır?**",
["1 ve 3","1 ve 2","2 ve 3","1, 2 ve 3"],
[None,"1 ve 2'deki şişelerde su miktarı aynıdır; değişen, şişenin süngere değen yüzeyidir. Bu çift ağırlığın değil yüzeyin etkisini gösterir.",
 "2 ile 3 arasında hem su miktarı hem şişenin duruşu farklıdır; iki değişken birlikte değiştiğinden ağırlığın etkisi ayrılamaz.",
 "Üç düzenek birlikte alınınca iki değişken birden değişmiş olur; ağırlığın etkisi tek başına görülemez."],
"Ağırlığın etkisini görmek için şişelerin süngere değen yüzeyi aynı, su miktarı farklı olmalıdır. Görselde 1 ve 3'te şişeler dik durur (tabanları süngere değer); 1 ağzına kadar, 3 yarıya kadar doludur. 1-2 çifti en güçlü çeldiricidir; bu çiftte su miktarı aynı olduğundan yalnız yüzey alanının etkisi görülür.","P02",kurgu="KG11",islev="Öğrenci şişelerdeki su miktarı ve duruş bilgisini yalnız görselden alır.")
# 3
CIZ["P03"]=tablo(["Deneme","Ağırlık (N)","Taban alanı (cm²)","Batma derinliği (cm)"],[["1","10","50","2"],["2","20","50","4"],["3","20","100","2"],["4","30","50","6"]],gen=(5.6,2.0))
q("hipotez_sinama","tablolu","orta",
"Kerem, laboratuvar dersinde \"Bir cismin kuma batma derinliği yalnızca cismin ağırlığına bağlıdır.\" hipotezini sınamak için farklı tahta bloklarla ölçüm yapıyor ve sonuçları tabloya yazıyor.\n\n**Tablodaki denemelerden hangi ikisi Kerem'in hipotezini çürütmek için yeterlidir?**",
["2 ve 3","1 ve 2","2 ve 4","1 ve 4"],
[None,"1 ve 2'de taban alanı aynıdır; ağırlık artınca derinlik artmıştır. Bu çift hipotezle çelişmez.",
 "2 ve 4'te taban alanı aynıdır, yalnız ağırlık değişmiştir; sonuç hipotezle uyumludur, onu çürütmez.",
 "1 ve 4'te taban alanı aynıdır; ağırlık arttıkça derinlik artmıştır, hipotez çürütülmez."],
"Hipotez \"yalnızca ağırlık\" dediği için, ağırlığı aynı olduğu hâlde farklı derinlikte batan iki deneme onu çürütür. Tabloda 2 ve 3. denemelerde ağırlık 20 N'dur ama derinlikler 4 cm ve 2 cm'dir; fark taban alanından kaynaklanır. Diğer çiftlerin hepsinde taban alanı 50 cm²'dir ve ağırlık arttıkça derinlik artmıştır; bu çiftler hipotezle çelişmediği için onu çürütemez.","P03")
# 4
CIZ["P04"]=duzenek([tg(YAT,n=1,yazi="15 N",d=1,et="K",c="#a1887f"),tg(YAT,n=2,yazi="15 N",d=2,et="L",c="#a1887f"),tg(YAT,n=3,yazi="15 N",d=3,et="M",c="#a1887f")],D=4)
q("deney_yorumlama","görselli","kolay",
"Okul bahçesindeki kum havuzunda çalışan bir grup, özdeş tahta blokları görseldeki gibi yerleştiriyor. Bir dakika bekledikten sonra her düzenekte en alttaki bloğun kuma batma derinliğini cetvelden okuyorlar.\n\n**Bu deneyin sonuçları aşağıdaki yargılardan hangisini desteklemek için yeterlidir?**",
["Kuma değen yüzey aynıyken ağırlık arttıkça basınç artar.",
 "Ağırlık aynıyken kuma değen yüzey küçüldükçe basınç artar.",
 "Basınç, cismin kuma değen yüzeyinin alanından etkilenmez.",
 "Kumun cinsi değiştikçe aynı cismin batma derinliği değişir."],
[None,"Bilimsel olarak doğrudur ama bu deneyde blokların kuma değen yüzü hiç değiştirilmemiştir; yargı bu verilerle sınanmamıştır.",
 "Yüzey alanı sabit tutulduğu için deney onun etkisi hakkında bilgi vermez; \"etkilenmez\" demek aşırı genellemedir.",
 "Üç düzenekte de aynı kum kullanılmıştır; zeminin cinsi deneyde değişken değildir."],
"Görselde K'de bir, L'de iki, M'de üç blok vardır; her blok 15 N olduğundan ağırlıklar 15, 30 ve 45 N'dur. Üç düzenekte de blokların aynı geniş yüzü kuma değer ve cetvel 1, 2, 3 cm'lik batma gösterir; yani yalnız ağırlık değişmiş, derinlik artmıştır. B seçeneği doğru bir bilgi olsa da bu deneyde yüzey değiştirilmediği için bu verilerle desteklenemez.","P04")
# 5
CIZ["P05"]=duzenek([tg(UST,yazi="20 N",d=4,et="K"),tg(YAT,n=2,yazi="20 N",d=2,et="L"),tg(YAN,yazi="20 N",d=2,et="M")])
q("varsayim","görselli","zor",
"Bir yapı marketinin bahçesinde, aynı fabrikadan çıkmış özdeş tuğlalar nemli kum zemine görseldeki K, L ve M düzenlerinde bırakılmıştır.\n\n**L'deki üstteki tuğla alınıp K'deki tuğlanın üzerine konsaydı, düzeneklerin kuma uyguladığı basınçların büyükten küçüğe sıralaması ne olurdu?**",
["K > M > L","K > L > M","M > K > L","L > M > K"],
[None,"L'nin tabanının en büyük yüz olduğu gözden kaçırılmıştır; L'de tek tuğla kalınca basıncı M'ninkinden küçük olur.",
 "K'ye eklenen tuğlanın ağırlığı hesaba katılmamıştır; K hem en küçük yüzeyde durur hem de iki tuğla taşır.",
 "Şu anda L iki tuğla taşıdığı için en büyük basıncın onda kalacağı sanılmıştır; değişiklikten sonra durum tersine döner."],
"Görselde K'deki tuğla en küçük yüzü, M'deki tuğla orta büyüklükteki yüzü, L'deki tuğlalar en büyük yüzü üzerinde durmaktadır. Değişiklikten sonra K'de iki tuğlanın ağırlığı (40 N) en küçük yüzeye biner ve basıncı en büyük olur. L ile M'de tek tuğla (20 N) kalır; ağırlık eşit olduğundan tabanı küçük olan M'nin basıncı L'ninkinden büyüktür.","P05")
# 6
CIZ["P06"]=duzenek([tg(UST,yazi="10 N",d=2,et="K",c="#8d6e63"),tg(YAN,yazi="20 N",d=2,et="L",c="#8d6e63"),tg(YAT,yazi="30 N",d=1.5,et="M",c="#8d6e63")],D=4)
q("hata_bulma","görselli","orta",
"Bilim şenliği için \"Yüzey alanı basıncı nasıl etkiler?\" sorusunu araştıran Ece, üç tahta bloğu kum havuzuna görseldeki gibi koyuyor. Batma derinlikleri birbirine yakın çıkınca defterine \"Yüzey alanının basınca etkisi azdır.\" diye not alıyor.\n\n**Ece'nin düzeneğindeki hata aşağıdakilerden hangisidir?**",
["Yüzey alanı değiştirilirken blokların ağırlıkları eşit tutulmamıştır.",
 "Batma derinliği yerine blokların yükseklikleri ölçülmelidir.",
 "Bloklar aynı kum yerine farklı zeminlere konmalıdır.",
 "Blokların hepsi aynı yüzü üzerine konmalıdır."],
[None,"Basıncın etkisi zemindeki çökmeden anlaşılır; blokların yüksekliği deneyin sonucu değildir.",
 "Zemini değiştirmek deneye yeni bir değişken ekler; sorunu çözmez, büyütür.",
 "Bu durumda araştırılan yüzey alanı da sabitlenir ve bağımsız değişken ortadan kalkar."],
"Görseldeki blokların üzerinde 10 N, 20 N ve 30 N yazar; yüzeye değen alan büyüdükçe ağırlık da artırılmıştır. Büyük yüzeyin basıncı azaltan etkisi artan ağırlığın basıncı artıran etkisiyle örtüştüğü için derinlikler 2 cm, 2 cm ve 1,5 cm gibi yakın çıkmıştır. Yüzey alanının etkisini görmek için ağırlıklar eşit olmalıdır; D seçeneği ise bağımsız değişkeni yok ettiği için doğru düzeltme değildir.","P06")
# 7
GEM["P07"]=("""Two panels side by side. Both show the same flat field of deep fresh snow in side view; the snow layer is drawn as a cut-away cross-section so the depth of each footprint is clearly visible. Panel 1 (left): a tall, heavily built adult man standing still, wearing large oval snowshoes (each snowshoe frame about three times longer and twice wider than a boot); his snowshoes sink only slightly, leaving a shallow dent about as deep as the thickness of a boot sole. Panel 2 (right): a slim child about half the height of the man, wearing ordinary narrow winter boots and no snowshoes, standing still; the boots sink deep into the snow, up to the middle of the shin. The undisturbed snow surface is at exactly the same height in both panels. Both people wear winter jackets and hats, neutral faces. The man must clearly look heavier than the child. No text, no numbers, no arrows.""",["1","2"])
q("gorus_degerlendirme","görselli","orta",
"Kış kampındaki rehber, karda yürüyen iki kişinin görseldeki izlerini gösterip öğrencilerden yorum istiyor.\nKaan: \"Daha ağır olan kişi karda her zaman daha derin iz bırakır.\"\nLina: \"Karda batma, kişinin ağırlığı kadar ayağın kara değen yüzeyine de bağlıdır.\"\nTuna: \"Kar ayakkabısı, giyen kişinin ağırlığını azalttığı için daha az batılır.\"\n\n**Görseldeki durum dikkate alındığında hangi öğrencinin yorumu doğrudur?**",
["Yalnız Lina","Yalnız Kaan","Lina ve Tuna","Kaan ve Tuna"],
[None,"Görselde daha ağır olan yetişkin daha sığ batmıştır; Kaan'ın yorumu gözlemle çelişir.",
 "Tuna'nın yorumu yanlıştır; kar ayakkabısı ağırlığı azaltmaz, aynı ağırlığı daha geniş yüzeye dağıtır.",
 "İki yorum da yanlıştır: gözlem Kaan'ı çürütür, Tuna ise ağırlık ile basıncı karıştırır."],
"Görselde iri yapılı ve daha ağır olan yetişkin kar ayakkabısıyla sığ bir iz bırakırken, daha hafif çocuk dar botlarla bacağının ortasına kadar batmıştır. Bu durum batmanın yalnız ağırlıkla açıklanamayacağını, kara değen yüzeyin de etkili olduğunu gösterir; Lina haklıdır. Tuna'nın yorumu yaygın bir yanılgıdır: kar ayakkabısı ağırlığı değiştirmez, onu daha büyük alana yayarak basıncı küçültür.","P07")
# 8
GEM["P08"]=("""Two panels side by side showing a soft, muddy ploughed farm field; the soil is drawn as a cut-away cross-section so the depth of the wheel tracks is visible. Each panel shows the same model of green farm tractor (identical size and body, no trailer, no load), drawn in the same three-quarter rear view so that the width of the rear tyres is clearly visible. Panel 1: the tractor has narrow, tall tyres; the wheels have sunk into the mud to about one quarter of the wheel height, leaving deep narrow ruts behind. Panel 2: the identical tractor has very wide twin tyres on each side, each wheel set clearly about three times as wide as in panel 1; the wheels sink only slightly, leaving shallow wide tracks. The undisturbed field surface is at the same height in both panels. A driver may be seen from behind only. No text, no numbers.""",["1","2"])
q("gunluk_yasam","uzun şıklı","kolay",
"Yağışlı geçen bir haftanın ardından bir çiftçi, tarlasını sürmek için kiralayabileceği iki traktörü deniyor ve traktörlerin tarlada bıraktığı izleri görseldeki gibi gözlemliyor. Traktörler aynı modeldir ve ek lastiklerin ağırlığı önemsenmeyecek kadar azdır. Çiftçi, toprağın sıkışıp verimin düşmesini istemiyor.\n\n**Çiftçinin hangi traktörü seçmesi uygundur ve bunun gerekçesi nedir?**",
["2. traktör; çift lastikleri toprağa değen yüzeyi büyüttüğünden toprağa daha az basınç uygular.",
 "1. traktör; tek lastikleri toprağa daha küçük kuvvet uyguladığından toprağı daha az sıkıştırır.",
 "2. traktör; çift lastikleri traktörün ağırlığını azalttığından toprağa daha az basınç uygular.",
 "1. traktör; bıraktığı derin iz, toprağa uyguladığı basıncın küçük olduğunu gösterir."],
[None,"Traktörler aynı modeldir; ağırlıkları eşit kabul edilir. Toprağa değen yüzeyi küçük olan tek lastik basıncı artırır.",
 "Seçim doğru, gerekçe yanlış: çift lastik ağırlığı azaltmaz, ağırlığı daha büyük alana dağıtır.",
 "Derin iz büyük basıncın göstergesidir; iz derinliği ile basınç ters değil aynı yönde ilişkilidir."],
"Traktörler aynı model olduğundan ağırlıkları eşit kabul edilir; görselde farklı olan, lastiklerin tek ya da çift takılmasıdır. 1. traktörün tek lastikleri çamurda derin iz, 2. traktörün çift lastikleri sığ iz bırakmıştır; iz derinliği toprağa uygulanan basıncı gösterir. 2. traktör aynı ağırlığı daha büyük alana dağıttığı için toprağı daha az sıkıştırır; C seçeneği doğru traktörü seçse de \"ağırlığı azaltır\" gerekçesi yanlıştır.","P08",kurgu="KG8",islev="Öğrenci lastiklerin tek ya da çift olduğu ve iz derinliği bilgisini yalnız görselden alır.")
# 9
CIZ["P09"]=kareli([("K",[(1,2),(2,2)],"12 N","#90caf9"),("L",[(4,1),(5,1),(4,2),(5,2)],"12 N","#ffcc80"),
                   ("M",[(7,2),(8,2),(9,2),(10,2)],"24 N","#a5d6a7"),("N",[(12,1),(13,1),(14,1),(12,2),(13,2),(14,2)],"24 N","#ce93d8")],nx=16,ny=4,gen=(6.4,2.4))
q("oran_karsilastirma","görselli","orta",
"Bir mimarlık öğrencisi, maket binalarının zemine oturan tabanlarını eşit karelere bölünmüş kâğıda görseldeki gibi çiziyor ve her maketin ağırlığını tabanının altına yazıyor.\n\n**Hangi iki maket zemine eşit basınç uygular?**",
["K ve M","L ve N","K ve L","M ve N"],
[None,"L'de bir kareye 3 N, N'de 4 N düşer; değerler yakın olsa da eşit değildir.",
 "Ağırlıkları eşittir (12 N) ama L'nin tabanı K'ninkinin iki katıdır; eşit ağırlık eşit basınç demek değildir.",
 "Ağırlıkları eşittir (24 N) ama M'nin tabanı N'ninkinden küçük olduğu için basıncı daha büyüktür."],
"Her maketin ağırlığı kare sayısına bölünürse bir kareye düşen kuvvet bulunur. Görselden K: 12 N/2 kare = 6 N, L: 12 N/4 kare = 3 N, M: 24 N/4 kare = 6 N, N: 24 N/6 kare = 4 N elde edilir. Birim alana düşen kuvvet K ve M'de eşit olduğundan bu iki maketin basıncı eşittir; ağırlığı eşit olan K-L ve M-N çiftleri tabanları farklı olduğu için eşit basınç uygulamaz.","P09")
# 10
CIZ["P10"]=cizgi2([5,10,15,20,25],[[1,2,3,4,5],[.5,1,1.5,2,2.5]],["X cismi","Y cismi"],"Cismin ağırlığı (N)","Batma derinliği (cm)",ylim=(0,5.5))
q("grafik_yorumlama","grafikli","zor",
"Ziraat fakültesinde staj yapan bir öğrenci, X ve Y adlı iki metal ağırlığın üzerine sırayla ek yükler koyuyor. Her yükte cisimlerin nemli toprağa batma derinliğini ölçüp sonuçları grafikte gösteriyor.\n\n**Grafiğe göre X ve Y'nin toprağa değen yüzeylerinin alanları için ne söylenebilir?**",
["X'in yüzey alanı Y'ninkinin yarısıdır.","X'in yüzey alanı Y'ninkinin iki katıdır.","X ile Y'nin yüzey alanları eşittir.","Ağırlıklar değiştiği için yüzey alanları karşılaştırılamaz."],
[None,"Daha çok batan cismin yüzeyinin büyük olduğunu düşünen, basınç ile yüzeyi doğru orantılı sanan yanılgıdır.",
 "İki doğru da artan olduğu için alanlar eşit sanılmıştır; eğimlerin farklı olması alanların farklı olduğunu gösterir.",
 "Grafikte her ağırlık değerinde iki cisim aynı yükle ölçülmüştür; bu noktalar karşılaştırmaya olanak verir."],
"Grafikte aynı ağırlıkta, örneğin 20 N'da X 4 cm, Y 2 cm batmıştır; her ağırlık değerinde X'in derinliği Y'ninkinin iki katıdır. Ağırlıklar eşitken basınç iki kat büyükse X'in toprağa değen yüzeyi Y'ninkinin yarısıdır. B seçeneği, daha derin batan cismin daha geniş yüzeyli olduğunu sanan öğrencinin seçeceği güçlü çeldiricidir.","P10")
# 11
CIZ["P11"]=kareli([("K",[(1,2),(2,2)],"","#bcaaa4"),("L",[(4,2),(5,2),(6,2)],"","#bcaaa4"),
                   ("M",[(8,1),(9,1),(8,2),(9,2)],"","#bcaaa4"),("N",[(11,1),(12,1),(13,1),(11,2),(12,2),(13,2)],"","#bcaaa4")],nx=15,ny=4,gen=(6,2.3))
q("karar_tasarim","görselli","zor",
"Ağırlığı 1200 N olan taş bir heykel, ahşap zeminli yeni bir müze salonuna taşınacak. Restorasyon uzmanı, zeminin zarar görmemesi için kaidenin zemine değen her bir karelik alanına en fazla 300 N düşmesi gerektiğini belirliyor. Seçilebilecek dört kaidenin zemine oturan tabanları kareli planda gösterilmiştir. (Kaidelerin kendi ağırlıkları önemsenmeyecektir.)\n\n**Zemine zarar vermeyen en küçük tabanlı kaide hangisidir?**",
["M","N","L","K"],
[None,"N ile de zemin zarar görmez (kare başına 200 N) ama soru en küçük uygun tabanı istemektedir.",
 "L'de kare başına 1200/3 = 400 N düşer; sınır aşılır.",
 "K'de kare başına 600 N düşer; küçük tabanın basıncı azaltacağını sanmak ters bir yanılgıdır."],
"Heykelin 1200 N'luk ağırlığı kaidenin tabanındaki karelere eşit dağılır. Görselde K 2, L 3, M 4, N 6 kare kaplar; kare başına düşen kuvvetler sırasıyla 600, 400, 300 ve 200 N'dur. Sınırı aşmayanlar M ve N'dir; bunlardan tabanı daha küçük olan M seçilir. N de güvenlidir ama gereğinden büyüktür.","P11")
# 12
q("olumsuz_kok","bağlam","kolay",
"Buz pateni pistinde çalışan Rana, iki patenin üzerinde hareketsiz dururken buzda oluşan izleri inceliyor. Ardından duruşunu ya da üzerindekileri değiştirerek buza uyguladığı basıncın nasıl etkileneceğini düşünüyor.\n\n**Rana'nın yapacağı değişikliklerden hangisi buza uyguladığı basıncı <u>değiştirmez</u>?**",
["Ayaklarını yana açıp yine iki paten üzerinde durması",
 "Bir patenini kaldırıp öteki paten üzerinde durması",
 "Eline ağır bir kupa alıp iki paten üzerinde durması",
 "Patenlerini çıkarıp düz tabanlı ayakkabıyla durması"],
[None,"Ağırlık aynı kalırken buza değen yüzey yarıya iner; basınç artar.",
 "Buza değen yüzey aynı kalırken buza etki eden ağırlık artar; basınç büyür.",
 "Düz taban, paten demirinden çok daha geniş bir yüzeyle buza değer; basınç azalır."],
"Buza uygulanan basınç, etki eden ağırlığa ve buza değen yüzeye bağlıdır. Rana ayaklarını yana açtığında ne ağırlığı ne de iki paten demirinin buza değen yüzeyi değişir; basınç aynı kalır. Tek patene geçmek yüzeyi küçültür, kupa almak ağırlığı artırır, ayakkabı giymek ise yüzeyi büyütür; üçü de basıncı değiştirir.",kurgu="KG2")

# 13
GEM["P13"]=("""One close-up panel, side view. A wooden hexagonal pencil is held horizontally and squeezed between the tip of a left index finger and the tip of a right index finger (only the two fingertips and part of the fingers are visible). The pencil's LEFT end is the sharpened conical point, the RIGHT end is the flat, unsharpened end. The left fingertip shows a small but clearly deep, pointed dent where the pencil tip presses; the right fingertip shows a wide, very shallow flat dent. Make the difference in dent depth clearly visible. No text, no numbers, no arrows.""",["Sol parmak","Sağ parmak"])
q("deney_yorumlama","uzun şıklı","kolay",
"Duru, bir kurşun kalemi iki işaret parmağının arasında tutup kalemi hareket ettirmeden iki ucundan sıkıştırıyor. Bir süre sonra parmaklarında oluşan izler görseldeki gibidir.\n\n**Duru'nun gözlemine ait aşağıdaki açıklamalardan hangisi doğrudur?**",
["Sol parmaktaki iz daha derindir; çünkü aynı kuvvet daha küçük bir yüzeye etki etmiştir.",
 "Sağ parmaktaki iz daha derindir; çünkü kalemin küt ucu parmağa daha büyük kuvvet uygulamıştır.",
 "Sol parmaktaki iz daha derindir; çünkü kalemin sivri ucu parmağa daha büyük kuvvet uygulamıştır.",
 "İki parmaktaki izin derinliği aynıdır; çünkü iki uca uygulanan kuvvetler eşittir."],
[None,"Görselde küt uca değen sağ parmaktaki iz sığdır; ayrıca kalem durgun olduğundan kuvvetler eşittir.",
 "Sonuç doğru, gerekçe yanlıştır: kalem hareketsiz olduğundan iki uçtaki kuvvetler eşittir; fark basınçtadır.",
 "Kuvvet eşitliğini basınç eşitliği sanan yanılgıdır; görseldeki izler açıkça farklıdır."],
"Kalem hareketsiz kaldığına göre iki parmak kaleme eşit büyüklükte kuvvet uygular, kalem de parmaklara eşit kuvvet uygular. Görselde kalemin sivri ucu sol parmağa değer ve bu parmakta küçük ama derin bir iz oluşur; sağdaki küt uç geniş ve sığ bir iz bırakmıştır. Eşit kuvvet küçük yüzeyde daha büyük basınç oluşturur; C seçeneği sonucu doğru verse de farkı kuvvete bağladığı için yanlıştır.","P13")
# 14
CIZ["P14"]=tablo(["Deneme","Ağırlık (N)","Taban alanı (cm²)","Batma derinliği (mm)"],[["1","10","20","15"],["2","20","20","30"],["3","20","40","15"],["4","40","40","30"],["5","40","80","15"]],gen=(5.6,2.3))
q("hipotez_sinama","öncüllü","zor",
"Bir araştırma grubu katı basıncıyla ilgili üç hipotez kuruyor ve yumuşak kil üzerinde yaptığı ölçümleri tabloya yazıyor.\n\nI. Taban alanı sabitken ağırlık iki katına çıkarsa batma derinliği de iki katına çıkar.\nII. Ağırlık sabitken taban alanı yarıya inerse batma derinliği de yarıya iner.\nIII. Ağırlığı ve taban alanı aynı oranda artırılan bir cismin batma derinliği değişmez.\n\n**Tablodaki veriler bu hipotezlerden hangilerini destekler?**",
ONC,["III'ü destekleyen 1, 3 ve 5. denemeler gözden kaçırılmıştır.","II'deki ilişki ters kurulmuştur; 3 ve 2. denemelerde alan yarıya inince derinlik iki katına çıkmıştır.",None,"II tablodaki verilerle çelişir; ağırlık sabitken alan küçülünce derinlik artar."],
"I için taban alanı aynı olan 1 ve 2. denemelere bakılır: ağırlık 10 N'dan 20 N'a çıkınca derinlik 15 mm'den 30 mm'ye çıkmıştır. II için ağırlığı aynı olan 3 ve 2. denemeler karşılaştırılır: alan 40 cm²'den 20 cm²'ye inince derinlik yarıya inmemiş, iki katına çıkmıştır; II desteklenmez. III için 1, 3 ve 5. denemelere bakılır: ağırlık ve alan birlikte iki katına çıktığında derinlik hep 15 mm kalmıştır.","P14",sira=True,dogru="I ve III")
# 15
GEM["P15"]=("""Two panels side by side, kitchen counter scene, side view. In each panel an identical ripe red tomato sits on an identical wooden cutting board, and an identical adult hand presses an identical-looking kitchen knife straight down on the tomato with the same posture. Panel 1: the knife blade has a visibly thick, rounded, dull edge (show a small circular zoom inset next to the blade with the thick rounded edge); the tomato is squashed and flattened, juice squeezed out at the sides, the skin not cut. Panel 2: the blade edge is freshly sharpened and very thin (zoom inset showing a thin sharp edge); the blade has cut cleanly halfway down into the tomato, which keeps its round shape. No text, no numbers.""",["1","2"])
q("gunluk_yasam","bağlam","orta",
"Bir lokantada çalışan aşçı yamağı, aynı boyuttaki iki bıçakla eşit kuvvet uygulayarak domates doğruyor; sonuçlar görseldeki gibi oluyor. Şef, ona bıçaklardan birini bileylemesini, yani ağzını inceltmesini söylüyor.\n\n**Şefin bileylenmesini istediği bıçak ve bu işlemin amacı hangi seçenekte doğru verilmiştir?**",
["1. bıçak; ağzın domatese değen yüzeyini küçültüp basıncı artırmak",
 "2. bıçak; ağzın domatese değen yüzeyini büyütüp basıncı artırmak",
 "1. bıçak; bıçağı ağırlaştırıp domatese uygulanan kuvveti artırmak",
 "2. bıçak; ağzın domatese değen yüzeyini küçültüp basıncı azaltmak"],
[None,"2. bıçak zaten keskindir; ayrıca yüzeyi büyütmek basıncı artırmaz, azaltır.",
 "Bıçak doğru seçilmiş ama bileylemek bıçağı ağırlaştırmaz; etki kuvvetten değil yüzeyin küçülmesinden gelir.",
 "Yüzey küçülünce basınç azalmaz, artar; ayrıca keskin olan bıçak 2. bıçaktır."],
"Görselde 1. bıçağın ağzı kalın ve yuvarlaktır; domatesi kesemeyip ezmiştir. 2. bıçağın ince ağzı aynı kuvvetle domatesi temizce kesmiştir. Bileylemek ağzı incelterek domatese değen yüzeyi küçültür; el kuvveti değişmeden basınç artar. C seçeneği doğru bıçağı gösterse de etkiyi ağırlığa bağladığı için yanlıştır; bileylerken metal aşındığından bıçak ağırlaşmaz.","P15")
# 16
CIZ["P16"]=duzenek([dict(w=.5,kupler=[(0,0),(1,0),(2,0),(3,0)],et="K"),dict(w=.5,kupler=[(0,0),(1,0),(0,1),(1,1)],et="L"),dict(w=.5,kupler=[(0,0),(0,1),(0,2),(0,3)],et="M")],zemin="sünger",olc=False,gen=(6,2.6))
q("oran_karsilastirma","görselli","zor",
"Bir oyuncak tasarımcısı, her biri 5 N ağırlığındaki özdeş tahta küplerle görseldeki K, L ve M yapılarını oluşturuyor ve bunları özdeş süngerlerin üzerine koymayı planlıyor.\n\n**M yapısının süngere uygulayacağı basınç, K yapısınınkinin kaç katı olur?**",
["4 katı","2 katı","Eşit","Dörtte biri"],
[None,"M ile L karıştırılmıştır; L'nin basıncı K'ninkinin 2 katıdır, M'ninki ise 4 katıdır.",
 "Toplam ağırlıklar eşit olduğu için basınçların da eşit olduğunu sanan yanılgıdır.",
 "Basıncı taban alanıyla doğru orantılı sanan yanılgıdır; taban küçülünce basınç artar."],
"Görselde K, L ve M'nin her biri dört küpten oluşur; ağırlıkları eşittir (20 N). K'de dört küpün tamamı süngere değer, M'de ise yalnız en alttaki tek küp değer; M'nin taban alanı K'ninkinin dörtte biridir. Ağırlık aynıyken taban alanı dörtte birine inerse basınç 4 katına çıkar. \"Eşit\" seçeneği, ağırlık eşitliğini basınç eşitliği sanan öğrencinin yanılgısıdır.","P16")
# 17
CIZ["P71"]=vir((lambda ax:(ax.plot([0,1,2,3,4,4,5,6,7,8],[1,2,3,4,5,2.5,3,3.5,4,4.5],"-o",ms=4,lw=2,color="#1565c0"),ax.set_xlabel("Zaman (dakika)",fontsize=9.5),ax.set_ylabel("Süngerin çökme miktarı (cm)",fontsize=9.5),ax.set_xticks(range(9)),ax.set_ylim(0,6),ax.grid(alpha=.35),ax.spines[["top","right"]].set_visible(False)),(5.2,3)))
q("grafik_yorumlama","grafikli","zor",
"Bir laboratuvarda kalın ve esnek bir süngerin üzerine konan kova, musluktan sabit hızla akan suyla dolduruluyor. Süngerin çökme miktarı sürekli ölçülüyor. Dördüncü dakikada görevli düzenekte tek bir değişiklik yapıyor.\n\n**Grafikteki değişime göre görevlinin yaptığı işlem hangisi olabilir?**",
["Kovanın altına, kovanın tabanından geniş bir tahta koymuştur.",
 "Kovadaki suyun yarısını boşaltıp aynı hızla doldurmayı sürdürmüştür.",
 "Musluğu biraz daha açarak suyun akış hızını artırmıştır.",
 "Musluğu kapatıp kovayı süngerin üzerinde bekletmiştir."],
[None,"Su boşaltılsaydı çökme azalırdı ama taban aynı kaldığı için çökme sonra eski hızıyla, dakikada 1 cm artardı.",
 "Akış hızının artması çökmeyi birden azaltmaz; çizginin daha dik yükselmesine yol açardı.",
 "Musluk kapansaydı ağırlık değişmez, grafik dördüncü dakikadan sonra yatay ilerlerdi."],
"Grafikte ilk dört dakikada çökme dakikada 1 cm artmış, dördüncü dakikada 5 cm'den 2,5 cm'ye inmiş, sonra dakikada 0,5 cm artmıştır. Çökmenin birden yarıya inmesi ve aynı su eklendiği hâlde daha yavaş artması, ağırlığın daha büyük bir yüzeye dağıldığını gösterir. Bunu kovanın altına geniş tahta konması sağlar. B seçeneğinde ani azalma açıklanır ama sonraki yavaş artış açıklanamaz.","P71",kurgu="KG17",islev="Öğrenci çökmenin zamanla değişimi bilgisini yalnız görselden alır.")

# 18
GEM["P18"]=("""Two panels side by side, side view, each showing a dump truck parked on a freshly laid, still-soft black asphalt road; the asphalt is drawn as a cut-away cross-section so the depth of the wheel dents is visible. Both trucks have the same cab and the same cargo body design. Panel 1: a truck with 3 axles (3 wheels visible on this side); its open cargo bed is filled with grey gravel only to about one third of its height. Panel 2: a longer truck of the same design with 5 axles (5 wheels visible on this side); its cargo bed is filled with gravel completely to the top, heaped. All wheels and tyres in both trucks are identical in size and width. The wheels of both trucks sink to exactly the same small depth into the soft asphalt. No driver details, no text, no numbers.""",["1","2"])
q("varsayim","bağlam","orta",
"Yeni dökülen ve henüz soğumamış asfaltta park eden iki kamyonun tekerleklerinin asfaltta bıraktığı izler görseldeki gibidir. Kamyonların boş ağırlıkları eşittir ve lastikleri aynı boyuttadır.\n\n**2. kamyonun yükü 1. kamyonunki kadar olsaydı, bu kamyonun asfaltta bıraktığı izler 1. kamyonunkine göre nasıl olurdu?**",
["Daha sığ olurdu; aynı ağırlık daha çok tekerleğe dağıldığından basınç küçülürdü.",
 "Aynı olurdu; iki kamyonun ağırlığı eşitleneceğinden basınçları da eşit olurdu.",
 "Daha derin olurdu; tekerlek sayısı fazla olan kamyon asfaltı daha çok ezerdi.",
 "Aynı olurdu; şu anda izler eşit derinlikte olduğundan yük değişse de izler değişmezdi."],
[None,"Eşit ağırlığı eşit basınç sanan yanılgıdır; tekerlek sayısı farklı olduğu için yüzeyler farklıdır.",
 "Tekerlek sayısının artması zemine değen yüzeyi büyütür; basıncı artırmaz, azaltır.",
 "İzler şu an eşittir çünkü 2. kamyon hem daha ağır hem daha çok tekerleklidir; yük azalınca bu denge bozulur."],
"Görselde iki kamyonun izleri eşit derinliktedir; ancak 2. kamyon tam dolu ve beş dingilli, 1. kamyon ise üçte bir dolu ve üç dingillidir. 2. kamyonun yükü 1. kamyonunki kadar olsaydı iki kamyonun ağırlığı eşitlenirdi; fakat bu ağırlık 2. kamyonda daha çok tekerleğe, yani daha büyük bir toplam yüzeye dağılırdı. Bu yüzden basınç ve iz derinliği 1. kamyonunkinden küçük olurdu; B seçeneği eşit ağırlığı eşit basınç sanan yanılgıdır.","P18")
# 19
CIZ["P19"]=tablo(["Deneme","Ağırlık (N)","Taban alanı (cm²)","Batma derinliği (cm)"],[["1","10","50","1"],["2","20","50","2"],["3","20","100","1"],["4","40","100","4"],["5","40","200","1"]],gen=(5.6,2.3))
q("hata_bulma","tablolu","zor",
"Asya, aynı kum havuzunda farklı blokları kullanarak yaptığı beş ölçümü tabloya yazıyor. Öğretmeni, denemelerden birinde ölçüm hatası yapılmış olabileceğini söylüyor.\n\n**Tablodaki hangi deneme, diğer denemelerle tutarsız olduğu için hatalı ölçülmüş olabilir?**",
["4. deneme","2. deneme","3. deneme","5. deneme"],
[None,"1 ve 2'de alan aynıdır; ağırlık iki katına çıkınca derinlik de iki katına çıkmıştır, tutarlıdır.",
 "2 ve 3'te ağırlık aynıdır; alan iki katına çıkınca derinlik yarıya inmiştir, tutarlıdır.",
 "Ağırlık ve alan 3. denemeye göre birlikte iki katına çıkmış, derinlik aynı kalmıştır; tutarlıdır."],
"Tutarlılığı sınamak için yalnız bir değişkeni farklı olan denemeler karşılaştırılır. 3 ve 4. denemelerde alan 100 cm²'dir ve ağırlık iki katına çıkmıştır; derinliğin 1 cm'den 2 cm'ye çıkması beklenirken tabloda 4 cm yazar. 4 ve 5. denemelerde ağırlık aynıyken alan iki katına çıkınca derinliğin yarıya inmesi gerekirken 4 cm'den 1 cm'ye inmiştir; iki karşılaştırma da 4. denemeyi işaret eder.","P19")
# 20
GEM["P20"]=("""Three panels side by side, each showing the same girl (same clothes, same shoes) on a flat area of soft wet beach sand; the sand is drawn as a cut-away cross-section so the depth of her imprint is visible. Panel 1: the girl stands normally on both feet; her shoes sink slightly into the sand (a shallow dent). Panel 2: the same girl stands on one foot only, the other leg raised and bent; that single shoe sinks clearly deeper, about twice as deep as in panel 1. Panel 3: the same girl lies flat on her back on the sand with arms by her sides; her body makes only a very shallow, barely visible imprint. The undisturbed sand surface is at the same height in all panels. No text, no numbers.""",["1","2","3"])
q("gorus_degerlendirme","görselli","kolay",
"Sahilde ıslak kumda oynayan bir çocuğun üç farklı duruşta bıraktığı izler görselde verilmiştir. Görseli inceleyen üç öğrenci şunları söylüyor:\nEla: \"Tek ayak üstünde dururken ağırlığı arttığı için daha çok batmış.\"\nUmut: \"Tek ayakta durunca ağırlığı aynı kalmış, kuma değen yüzey küçüldüğü için daha çok batmış.\"\nNil: \"Kumun üzerine uzandığında kuma uyguladığı basınç en küçük olmuş.\"\n\n**Hangi öğrencilerin yorumları gözlemle uyumludur?**",
["Umut ve Nil","Ela ve Umut","Yalnız Ela","Ela ve Nil"],
[None,"Ela'nın yorumu yanlıştır; çocuk ayağını kaldırınca ağırlığı değişmez.",
 "Ela, basınçtaki artışı ağırlık artışı sanmıştır; görseldeki üç durumda da çocuk aynıdır.",
 "Nil haklıdır ama Ela'nın yorumu ağırlıkla basıncı karıştırır."],
"Görseldeki üç durumda da aynı çocuk vardır, yani ağırlık değişmemiştir. 2. durumda tek ayakla kuma değen yüzey küçüldüğü için iz derinleşmiş, 3. durumda vücudun tamamı kuma değdiği için iz en sığ olmuştur; Umut ve Nil'in yorumları bu gözlemle uyumludur. Ela'nın yorumu, basıncın artmasını ağırlığın artması sanan yaygın yanılgıya dayanır.","P20")
# 21
GEM["P21"]=("""Two panels side by side, side cross-section view of two identical small two-storey houses standing on the same soft, clayey ground; the ground is drawn as a cut-away so the foundations are visible. Panel 1: the house rests on narrow strip foundations only slightly wider than the walls; the house has sunk noticeably into the soil, is slightly tilted, and visible cracks run diagonally across its front wall. Panel 2: the identical house rests on one wide, thick concrete slab (raft foundation) that extends well beyond the walls on both sides; the house stands perfectly level, with no sinking and no cracks. No people, no text, no numbers.""",["1","2"])
q("gunluk_yasam","uzun şıklı","orta",
"Yumuşak killi bir arazide yapılan iki özdeş evden birinde birkaç yıl sonra çatlaklar oluşuyor. Bir inşaat mühendisi, iki evin temellerini kesit olarak görseldeki gibi çiziyor ve bu arazide yapılacak yeni evlerde 2. evdeki temelin kullanılmasını öneriyor.\n\n**Mühendisin önerisinin bilimsel gerekçesi hangisidir?**",
["Geniş temel, evin ağırlığını büyük bir alana dağıttığından zemine uygulanan basıncı azaltır.",
 "Geniş temel, evin ağırlığını azalttığından zemine uygulanan kuvveti küçültür.",
 "Geniş temel, evin ağırlığını küçük bir alanda topladığından zemine uygulanan basıncı azaltır.",
 "Geniş temel, zemine değen alanı büyüttüğünden zemine uygulanan basıncı artırır."],
[None,"Temel evin ağırlığını azaltmaz; tersine, geniş beton levha evi daha da ağırlaştırır.",
 "Geniş temel ağırlığı küçük değil büyük bir alana yayar; ifade kendi içinde çelişkilidir.",
 "Yüzey alanı ile basıncı doğru orantılı sanan yanılgıdır."],
"Görselde 1. ev duvarlardan biraz geniş dar temeller üzerindedir; zemine gömülmüş, eğilmiş ve çatlamıştır. 2. ev ise duvarların dışına taşan geniş bir beton levha üzerindedir ve dengededir. Aynı ağırlık daha büyük alana dağılınca birim yüzeye düşen kuvvet, yani basınç küçülür ve yumuşak zemin daha az çöker. B seçeneği basıncın azalmasını ağırlığın azalması sanan yanılgıdır.","P21")
# 22
CIZ["P22"]=cizgi2([25,50,100,200],[[32,16,8,4],[64,32,16,8]],["20 N'luk silindir","40 N'luk silindir"],"Plakanın alanı (cm²)","Gömülme derinliği (mm)",ylim=(0,70))
q("grafik_yorumlama","grafikli","zor",
"Bir malzeme laboratuvarında 20 N ve 40 N ağırlığındaki iki metal silindirin altına farklı alanlarda ince plakalar takılıyor ve silindirlerin özel bir köpüğe gömülme derinlikleri ölçülerek grafik çiziliyor. Plakaların ağırlığı önemsizdir.\n\n**20 N'luk silindirin 50 cm²'lik plakayla oluşturduğu gömülme derinliği, 40 N'luk silindirle hangi plaka kullanılarak elde edilir?**",
["100 cm²'lik plaka","50 cm²'lik plaka","25 cm²'lik plaka","200 cm²'lik plaka"],
[None,"Aynı plaka seçilirse 40 N'luk silindir iki kat derine (32 mm) gömülür.",
 "Ağırlık artınca alanı küçültmek gerektiğini sanan ters yanılgıdır; derinlik 64 mm olur.",
 "Alan gereğinden fazla büyütülmüştür; derinlik 8 mm olur."],
"Grafikte 20 N'luk silindir 50 cm²'lik plakayla 16 mm gömülmüştür. 40 N'luk silindirin eğrisinde 16 mm'ye karşılık gelen alan 100 cm²'dir. Ağırlık iki katına çıktığında aynı basıncı elde etmek için alanın da iki katına çıkması gerekir; 50 cm²'lik plakayı seçen öğrenci ağırlığın da basıncı değiştirdiğini gözden kaçırmıştır.","P22")
# 23
CIZ["P23"]=duzenek([tg(YAN,yazi="20 N",d=1,et="K",c="#78909c"),tg(YAN,yazi="40 N",d=2,et="L",c="#78909c"),tg(YAN,yazi="60 N",d=3,et="M",c="#78909c"),tg(YAT,yazi="40 N",d=1,et="N",c="#78909c")],D=4,s=.25,gen=(8,3))
q("olumsuz_kok","görselli","orta",
"Bir fen kulübü, ağırlığın katı basıncına etkisini incelemek için farklı ağırlıktaki metal blokları ıslak kuma koyuyor ve görseldeki dört düzeneği kuruyor.\n\n**Kulübün amacına göre hangi iki düzeneğin karşılaştırılması uygun değildir?**",
["L ve N","K ve L","K ve M","L ve M"],
[None,"K ve L'de kuma değen yüzeyler aynıdır, yalnız ağırlık farklıdır; amaca uygun bir karşılaştırmadır.",
 "K ve M'de yüzeyler aynı, ağırlıklar farklıdır; ağırlığın etkisi bu çiftle incelenebilir.",
 "L ve M'de yüzeyler aynıdır; ağırlık 40 N'dan 60 N'a çıkınca derinliğin arttığı görülür."],
"Ağırlığın etkisi için kuma değen yüzeyi aynı, ağırlığı farklı düzenekler karşılaştırılmalıdır. Görselde K, L ve M aynı yüzleri üzerinde durur ve ağırlıkları 20, 40, 60 N'dur; bu üçünden oluşan her çift uygundur. L ve N'nin ağırlıkları aynıdır (40 N), değişen kuma değen yüzeydir; bu çift ağırlığın değil yüzey alanının etkisini gösterir.","P23")
# 24
q("deney_tasarimi","öncüllü","kolay",
"Ağırlığın katı basıncına etkisini araştıracak olan Göktuğ, deney planına şu maddeleri yazıyor:\n\nI. Tüm denemelerde tuğlaların kuma değen yüzü aynı olmalı.\nII. Her denemede üst üste konan özdeş tuğla sayısı değiştirilmeli.\nIII. Tüm denemelerde aynı nem oranındaki kum kullanılmalı.\n\n**Göktuğ'un planındaki maddelerden hangileri doğrudur?**",
ONC2,["I ve III kontrol değişkenlerini sabit tutar; bunlar olmadan sonuç güvenilir olmaz.","Ağırlık değiştirilmezse bağımsız değişken ortadan kalkar; II gereklidir.","Kuma değen yüz sabit tutulmazsa ağırlığın etkisi yüzeyin etkisinden ayrılamaz.",None],
"Bu deneyde bağımsız değişken ağırlıktır; özdeş tuğla sayısını değiştirmek (II) ağırlığı değiştirmenin kolay yoludur. Kuma değen yüz (I) ve kumun nemi (III) batma derinliğini etkileyebileceği için sabit tutulması gereken kontrol değişkenleridir. Üç madde de doğru bir plan için gereklidir; yalnız II'yi seçen öğrenci kontrol değişkenlerinin önemini gözden kaçırmıştır.",None,sira=True,dogru="I, II ve III")
# 25
GEM["P25"]=("""Two panels side by side, desert sand drawn as a cut-away cross-section so the depth of the footprints is visible. Panel 1: a large adult dromedary camel standing on the sand; its broad, flat, padded round feet sink only very slightly, leaving shallow wide prints. Panel 2: a slimmer horse standing on the same sand; its small hard hooves sink clearly deeper, leaving narrow prints about three times as deep as the camel's. The camel must look clearly bigger and heavier than the horse. A small circular close-up next to each animal shows the underside of one foot: the camel's sole is wide and round, the horse's hoof is small. No people, no text, no numbers.""",["1","2"])
q("hipotez_sinama","görselli","orta",
"Çölde safari rehberliği yapan Kaya Bey, turistlerden \"Daha ağır olan hayvan kumda her zaman daha derin iz bırakır.\" hipotezini görseldeki gözleme göre değerlendirmelerini istiyor. Devenin ağırlığı atınkinden fazladır.\n\n**Bu gözlem, turistlerin hipotezi hakkında ne gösterir?**",
["Hipotezi desteklemez; daha ağır olan devenin izi daha sığdır, çünkü ayak tabanı daha geniştir.",
 "Hipotezi destekler; daha ağır olan devenin izi daha derindir.",
 "Hipotezi desteklemez; çünkü iz derinliği hayvanın ağırlığına hiç bağlı değildir.",
 "Hipotezi destekler; atın izinin derin olması atın daha ağır olduğunu gösterir."],
[None,"Görsel yanlış okunmuştur; derin iz atındır, devenin izi sığdır.",
 "Ağırlık da basıncı etkiler; bu gözlem yalnızca ağırlığın tek etken olmadığını gösterir, \"hiç bağlı değildir\" aşırı genellemedir.",
 "Kökte devenin daha ağır olduğu verilmiştir; derin izi ağırlığın kanıtı saymak, yüzey alanının etkisini yok sayar."],
"Görselde atın çok daha derin iz bıraktığı, devenin ise geniş tabanlı ayaklarıyla kumda sığ bir iz bıraktığı görülür. Devenin daha ağır olduğu bilindiğine göre, daha ağır hayvanın daha sığ batması hipotezle çelişir. Bunun nedeni deve ayağının kuma değen yüzeyinin geniş olmasıdır. C seçeneği hipotezi doğru reddetse de ağırlığın etkisini tümüyle yok saydığı için yanlış bir genellemedir.","P25")
# 26
CIZ["P26"]=vir(cift_cubuk(["K modeli","L modeli","M modeli"],[4,2,1],[6,3,1.5],"500 N'luk üye","750 N'luk üye","Karda iz derinliği (cm)"))
q("grafik_yorumlama","grafikli","zor",
"Dağ yürüyüşü kulübü, 500 N ve 750 N ağırlığındaki iki üyesine K, L ve M ayakkabı modellerini sırayla giydiriyor. Üyelerin aynı kar alanında hareketsiz dururken bıraktıkları izlerin derinlikleri grafikte verilmiştir.\n\n**750 N'luk üyenin, 500 N'luk üyenin K modeliyle bıraktığı izden daha sığ iz bırakması için hangi modeller uygundur?**",
["L ve M","Yalnız M","K ve L","Yalnız K"],
[None,"750 N'luk üye L modeliyle 3 cm iz bırakır; bu da 4 cm'den sığdır, L de uygundur.",
 "750 N'luk üye K modeliyle 6 cm batar; K, 4 cm'den daha derin iz bırakır.",
 "Aynı modeli giyince daha ağır kişinin daha az batacağını sanan yanılgıdır; K ile 6 cm iz oluşur."],
"Grafikte 500 N'luk üyenin K modeliyle bıraktığı iz 4 cm'dir. 750 N'luk üyenin izleri K ile 6 cm, L ile 3 cm, M ile 1,5 cm'dir; 4 cm'den sığ olanlar L ve M'dir. Daha ağır kişi, tabanı daha geniş bir ayakkabı giyerek daha hafif kişiden bile daha küçük basınç uygulayabilir. Yalnız M'yi seçen öğrenci L'deki 3 cm'lik değeri gözden kaçırmıştır.","P26")
# 27
GEM["P27"]=("""Three thumbtacks shown side by side in side view, drawn large and clearly on a white background, each hovering just above the edge of a cork board (not pushed in). Thumbtack 1: a very wide, flat round head and a short, blunt, rounded tip. Thumbtack 2: a very small, narrow head (barely wider than its pin) and a medium-sharp tip. Thumbtack 3: a medium-sized round head and a long, needle-sharp tip. Apart from the tip shape, the pins have the same length and thickness. Head diameters must be clearly different: 1 the largest, 2 the smallest, 3 in between. No hands, no text, no numbers.""",["1","2","3"])
q("varsayim","görselli","kolay",
"Sınıf panosuna duyuru asacak olan Alp, kutuda görseldeki üç farklı raptiyeyi buluyor.\n\n**Alp her raptiyeye başparmağıyla eşit kuvvetle bastırsaydı, parmağına en büyük basıncı uygulayan ve panoya en kolay giren raptiyeler hangileri olurdu?**",
["Parmağa: 2 — Panoya: 3","Parmağa: 1 — Panoya: 3","Parmağa: 2 — Panoya: 1","Parmağa: 3 — Panoya: 2"],
[None,"1. raptiyenin başı en geniştir; parmağa en küçük basıncı uygular.",
 "1. raptiyenin ucu küttür; panoya değen yüzeyi büyük olduğundan zor girer.",
 "3. raptiyenin başı orta büyüklüktedir; ucu en sivri olan da 2 değil 3'tür."],
"Kuvvetler eşit olduğundan basıncı belirleyen, kuvvetin etki ettiği yüzeydir. Görselde başı en küçük olan 2. raptiyedir; parmağa değen yüzeyi en küçük olduğu için parmağa en büyük basıncı o uygular. Ucu en sivri olan 3. raptiyedir; panoya değen yüzeyi en küçük olduğundan panoya en büyük basıncı uygular ve en kolay o girer. 1. raptiye geniş başlı ve küt uçlu olduğu için parmağı en az acıtır ama panoya da en zor girer.","P27")
# 28
q("karar_tasarim","uzun şıklı","orta",
"Berk, \"Aynı ağırlıktaki cisimlerden yüzeye değen alanı küçük olan, yüzeye daha büyük basınç uygular.\" önermesini sınamak için dört deney tasarısı hazırlıyor.\n\n**Berk'in önermesini sınamak için en uygun tasarı hangisidir?**",
["Özdeş üç tuğlayı aynı kum havuzuna farklı yüzleri üzerine koyup her birinin batma derinliğini ölçmek",
 "Farklı sayıda tuğlayı aynı yüzleri üzerine üst üste koyup kumdaki batma derinliklerini ölçmek",
 "Özdeş üç tuğlayı farklı nemdeki üç kum havuzuna aynı yüzleri üzerine koyup batma derinliklerini ölçmek",
 "Farklı ağırlıktaki üç tuğlayı farklı yüzleri üzerine koyup kuma batma derinliklerini ölçmek"],
[None,"Bu tasarıda yüzey sabit, ağırlık değişkendir; önermedeki ilişki değil ağırlığın etkisi sınanır.",
 "Bu tasarıda değişen kumun nemidir; yüzey alanının etkisi sınanmaz.",
 "Ağırlık ve yüzey birlikte değiştiği için sonuçtaki fark hangisinden kaynaklandığı ayırt edilemez."],
"Önermede ağırlık sabit, yüzeye değen alan değişkendir; bu yüzden ağırlıkları eşit (özdeş) cisimler farklı yüzleri üzerine konmalı ve aynı zemin kullanılmalıdır. A tasarısı bunu sağlar; batma derinliği basıncın göstergesi olarak ölçülür. D tasarısı en güçlü çeldiricidir: yüzeyi değiştirir ama ağırlığı da değiştirdiği için iki etkiyi birbirinden ayıramaz.")
# 29
GEM["P29"]=("""Two panels side by side, each showing a student seen from behind, carrying an identical large school backpack packed full with the same heavy books. Panel 1: the backpack hangs on two very thin, narrow cord straps that dig deeply into the shoulders, pressing visible deep grooves into the T-shirt and shoulders; the student leans forward with an uncomfortable posture. Panel 2: the same backpack hangs on two very wide, thick padded straps that lie flat on the shoulders without digging in; the student stands upright comfortably. Same student, same clothes. No text, no numbers.""",["1","2"])
q("gunluk_yasam","görselli","kolay",
"Okul sağlığı haftasında hemşire Selin Hanım, aynı kitaplarla doldurulmuş özdeş iki çantanın öğrencilerin omuzlarını nasıl etkilediğini görseldeki çizimle anlatıyor.\n\n**Görsele göre omuzlara daha küçük basınç uygulayan çanta düzeni ve bunun nedeni hangisidir?**",
["2. düzen; geniş askılar çantanın ağırlığını omuzda daha büyük bir alana yayar.",
 "1. düzen; ince askılar omuza daha küçük bir kuvvet uygular.",
 "2. düzen; geniş askılar çantanın ağırlığını azaltır.",
 "1. düzen; ince askılar omuza küçük bir alanda değdiğinden basıncı azaltır."],
[None,"İki çanta da aynı kitaplarla doludur; omza etki eden kuvvet eşittir.",
 "Askının genişliği çantanın ağırlığını değiştirmez; düzen doğru, gerekçe yanlıştır.",
 "Küçük alan basıncı azaltmaz, artırır; görselde ince askılar omza gömülmüştür."],
"Görselde iki çanta da aynı kitaplarla doludur, yani omuzlara etki eden kuvvet (çantanın ağırlığı) eşittir. 1. düzende ince askılar omza gömülmüş, 2. düzende geniş askılar omuz üzerinde düz durmaktadır. Geniş askı aynı ağırlığı daha büyük alana yaydığından basınç küçülür; C seçeneği doğru düzeni seçse de basıncın azalmasını ağırlığın azalması sandığı için yanlıştır.","P29")
# 30
CIZ["P30"]=duzenek([tg(YAN,yazi="20 N",d=2,et="K",alt="taban 100 cm²",c="#607d8b"),tg(UST,yazi="? N",d=6,et="L",alt="taban 50 cm²",c="#8d6e63")],D=7,s=.2,gen=(5,3.2))
q("oran_karsilastirma","görselli","zor",
"Bir okulun fen laboratuvarında ağırlığı bilinmeyen L bloğunun ağırlığı, kum havuzundaki batma derinliğinden bulunmak isteniyor. Bunun için ağırlığı bilinen K bloğu da aynı havuza konuyor. Blokların taban alanları ve batma derinlikleri görselde verilmiştir. Batma derinliğinin basınçla doğru orantılı olduğu kabul edilecektir.\n\n**L bloğunun ağırlığı kaç N'dur?**",
["30 N","60 N","15 N","10 N"],
[None,"Derinlik 3 katı diye ağırlık da 3 katı sanılmıştır; L'nin tabanının K'ninkinin yarısı olduğu unutulmuştur.",
 "Taban alanı yarıya indiği için basıncın artması gerekirken azalacağı düşünülerek ters oran kurulmuştur.",
 "Taban alanı yarı olduğu için ağırlığın da yarı olduğu sanılmış; batma derinlikleri hiç kullanılmamıştır."],
"Görselde K'nin 20 N'luk ağırlığı 100 cm²'lik tabana yayılarak 2 cm batma oluşturmuştur. L'nin tabanı 50 cm² olduğundan L de 20 N olsaydı basıncı iki katına çıkar ve 4 cm batardı. L 6 cm batmıştır; bu 4 cm'nin 1,5 katı olduğundan L'nin ağırlığı 20 N'un 1,5 katı, yani 30 N'dur. 60 N cevabı, taban alanlarının farklı olduğunu hesaba katmayan öğrencinin bulacağı değerdir.","P30")
# 31
CIZ["P31"]=duzenek([tg(UST,yazi="20 N",et="K",alt="50 cm²",c="#5c6bc0"),tg(YAN,yazi="20 N",et="L",alt="100 cm²",c="#5c6bc0"),tg(YAN,yazi="30 N",et="M",alt="100 cm²",c="#26a69a"),
                    tg(YAT,yazi="20 N",et="N",alt="200 cm²",c="#5c6bc0"),tg(YAT,yazi="10 N",et="P",alt="200 cm²",c="#ef6c00")],zemin="masa",D=1.4,olc=False,gen=(8.5,2.6))
q("deney_tasarimi","görselli","orta",
"Burak, yüzey alanının katı basıncına etkisini araştıracak. Laboratuvar dolabında bulduğu blokların ağırlıkları ve kuma değecek yüzlerinin alanları görselde verilmiştir.\n\n**Burak'ın deneyinde kullanması gereken üç blok hangileridir?**",
["K, L ve N","K, M ve P","L, M ve N","K, L ve M"],
[None,"Bu üç bloğun hem ağırlıkları hem yüzey alanları farklıdır; iki değişken birlikte değişir.",
 "L ve M'nin yüzey alanları aynıdır, ağırlıkları farklıdır; yüzeyin etkisi bu bloklarla ayrıştırılamaz.",
 "M'nin ağırlığı 30 N'dur; ağırlık sabit tutulmamış olur."],
"Yüzey alanının etkisi araştırılırken ağırlık sabit, yüzey alanı farklı olmalıdır. Görselde 20 N ağırlığındaki bloklar K (50 cm²), L (100 cm²) ve N (200 cm²)'dir; üçünün yüzey alanları farklıdır. M 30 N, P 10 N olduğu için bunlardan herhangi biri seçilirse ağırlık da değişmiş olur. K, L ve M seçeneği güçlü bir çeldiricidir: yüzeyler farklı görünse de M'nin ağırlığı diğerlerinden farklıdır.","P31")
# 32
CIZ["P32"]=tablo(["Deneme","Kişinin ağırlığı (N)","Ayakkabı taban alanı (cm²)","Karda batma (cm)"],[["1","400","800","5"],["2","800","800","10"],["3","400","1600","2,5"],["4","800","3200","2,5"]],gen=(6.8,2.0))
q("gorus_degerlendirme","tablolu","zor",
"Bir kar ayakkabısı üreticisinin test sonuçları tabloda verilmiştir. Tabloyu inceleyen üç öğrenci şu yorumları yapıyor:\nDoruk: \"Taban alanı aynıyken ağırlık iki katına çıkınca batma da iki katına çıkıyor.\"\nFeyza: \"Ağırlık aynıyken taban alanı iki katına çıkınca batma yarıya iniyor.\"\nHira: \"Ağırlık ve taban alanı birlikte iki katına çıkınca batma değişmiyor.\"\n\n**Tablodaki veriler hangi öğrencilerin yorumunu doğrudan destekler?**",
["Doruk ve Feyza","Yalnız Doruk","Feyza ve Hira","Doruk, Feyza ve Hira"],
[None,"Feyza'nın yorumu 1 ve 3. denemelerle doğrudan desteklenir.",
 "Hira'nın yorumunu sınayacak bir deneme çifti tabloda yoktur; 1 ile 4'te alan dört katına çıkmıştır.",
 "Hira'nın yorumu bilimsel olarak doğru olsa da bu tablodaki verilerle doğrudan gösterilemez."],
"Doruk için alanı aynı olan 1 ve 2. denemelere bakılır: ağırlık 400 N'dan 800 N'a çıkınca batma 5 cm'den 10 cm'ye çıkmıştır. Feyza için ağırlığı aynı olan 1 ve 3. denemelere bakılır: alan iki katına çıkınca batma 5 cm'den 2,5 cm'ye inmiştir. Hira'nın yorumu için ağırlığı ve alanı birlikte iki katına çıkan bir çift gerekir; 1 ve 4. denemelerde ağırlık iki, alan dört katına çıktığı için bu yorum tablodan doğrudan desteklenemez.","P32")
# 33
q("hipotez_sinama","bağlam","orta",
"Fosil bilimci Nil, eskiden çamur olan aynı kaya tabakasında iki dinozorun ayak izlerini buluyor. İki dinozor da iz bırakırken tek ayağının üzerinde durmuştur. İzlerin derinlikleri eşittir; 1. izin alanı 2. izinkinin iki katıdır. Nil'in yardımcısı \"Derinlikler eşit olduğuna göre dinozorların ağırlıkları da eşittir.\" hipotezini kuruyor.\n\n**Bulgular bu hipotez hakkında ne gösterir?**",
["Hipotez çürür; 1. izi bırakan dinozor daha ağırdır.",
 "Hipotez çürür; 2. izi bırakan dinozor daha ağırdır.",
 "Hipotez desteklenir; iki dinozor eşit ağırlıktadır.",
 "Hipotez sınanamaz; iki dinozorun boyu bilinmemektedir."],
[None,"Küçük iz alanı, eşit basınç için daha küçük ağırlığın yettiğini gösterir; ilişki ters kurulmuştur.",
 "Eşit derinlik eşit basınç demektir; alanlar farklı olduğu için ağırlıklar eşit olamaz.",
 "Ağırlıkları karşılaştırmak için iz derinliği ile iz alanı yeterlidir; boy bilgisi gerekmez."],
"Aynı çamurda eşit derinlikte iz bırakan iki dinozor çamura eşit basınç uygulamıştır. 1. izin alanı iki kat büyük olduğundan, aynı basıncı oluşturmak için 1. dinozorun ağırlığı da iki kat büyük olmalıdır. Ağırlıklar farklı çıktığı için hipotez çürür. C seçeneği eşit basıncı eşit ağırlık sanan öğrencinin seçimidir.",kurgu="KG6")

# 34
CIZ["P34"]=cizgi2([1,2,3,4,5],[[1,2,3,4,5],[3,6,9,12,15]],["Geniş yüzü üzerinde","Dar yüzü üzerinde"],"Üst üste konan takoz sayısı","Süngerin ezilmesi (mm)",ylim=(0,17))
q("grafik_yorumlama","grafikli","orta",
"Kütüphanede gönüllü çalışan İrem, özdeş tahta takozları bir süngerin üzerine önce geniş yüzleri, sonra dar yüzleri üzerine üst üste koyuyor. Takoz sayısını artırarak süngerin ezilme miktarını ölçüyor ve sonuçları grafikte gösteriyor.\n\n**Grafikteki verilere göre aşağıdakilerden hangisi söylenebilir?**",
["Aynı sayıda takozla dar yüzdeki ezilme, geniş yüzdekinin 3 katıdır.",
 "Takoz sayısı arttıkça iki duruş arasındaki ezilme farkı azalır.",
 "Geniş yüzdeki ezilme miktarı takoz sayısından etkilenmez.",
 "Dar yüzde 2 takozun ezmesi, geniş yüzde 3 takozunkine eşittir."],
[None,"Grafikte iki doğru arasındaki fark takoz sayısı arttıkça büyür (2 mm'den 10 mm'ye).",
 "Geniş yüzde de ezilme 1 mm'den 5 mm'ye artar; takoz sayısından etkilenir.",
 "Dar yüzde 2 takoz 6 mm, geniş yüzde 3 takoz 3 mm ezer; değerler eşit değildir."],
"Grafikte her takoz sayısında dar yüzdeki ezilme geniş yüzdekinin 3 katıdır (1 takozda 3 mm ve 1 mm, 5 takozda 15 mm ve 5 mm). Ağırlık aynıyken dar yüz süngere daha küçük bir alanla değdiği için basınç büyüktür. B seçeneği grafiğin yanlış okunmasından doğar: iki doğru birbirinden uzaklaştığı için fark azalmaz, büyür.","P34")
# 35
GEM["P35"]=("""Four panels side by side, each showing the same rescuer in an orange jacket on a frozen lake covered with thin ice; the ice is drawn as a thin light-blue layer with dark water visible beneath its edge. Panel 1: the rescuer standing upright on both feet. Panel 2: the rescuer kneeling on one knee. Panel 3: the rescuer lying flat on his stomach on top of a long, wide wooden board, arms stretched forward. Panel 4: the rescuer crawling on hands and knees. Same person, same size in all panels. No cracks, no text, no numbers.""",["1","2","3","4"])
q("karar_tasarim","görselli","kolay",
"İnce buzla kaplı bir gölde, buz kırıldığı için suya düşen birine ulaşmaya çalışan kurtarma ekibi, buz üzerinde ilerlemek için görseldeki konumları değerlendiriyor.\n\n**Buzun kırılma riskini en aza indirmek için kurtarıcının hangi konumu tercih etmesi gerekir?**",
["3. konum","1. konum","2. konum","4. konum"],
[None,"Ayakta dururken ağırlık yalnız iki ayak tabanına biner; basınç büyüktür.",
 "Diz çökünce ağırlık bir diz ve bir ayağın küçük yüzeyine biner; basınç yine büyüktür.",
 "Emeklemek ayakta durmaktan iyidir ama eller ve dizlerin değdiği alan, geniş tahta üzerine uzanmanın sağladığı alandan çok küçüktür."],
"Kurtarıcının ağırlığı dört konumda da aynıdır; buzu kırabilecek olan, ağırlığın ne kadar büyük bir yüzeye dağıldığıdır. Görseldeki 3. konumda kurtarıcı uzun ve geniş bir tahtanın üzerine yüzüstü uzanmıştır; ağırlık hem vücuda hem tahtanın tüm yüzeyine yayılır ve basınç en küçük olur. 4. konum en güçlü çeldiricidir: emeklemek basıncı azaltır ama eller ve dizlerin değdiği yüzey tahtanınkinden çok küçüktür.","P35")
# 36
CIZ["P36"]=duzenek([dict(w=1,h=.9,dz=1,yazi="20 N",d=2,et="K",c="#90a4ae"),dict(w=1,h=2,dz=1,yazi="20 N",d=2,et="L",c="#90a4ae"),dict(w=1,h=2,dz=1,yazi="40 N",d=4,et="M",c="#90a4ae")],zemin="hamur",D=5)
q("deney_yorumlama","görselli","orta",
"Bir heykeltıraş, atölyesindeki yumuşak kil zemine görseldeki üç metal bloğu yerleştiriyor ve blokların kile gömülme derinliklerini cetvelle ölçüyor.\n\n**Bu gözlemlerden aşağıdaki sonuçlardan hangisine ulaşılabilir?**",
["Ağırlığı ve taban alanı aynı olan cisimlerin boyları farklı olsa da zemine uyguladıkları basınçlar eşittir.",
 "Boyu uzun olan cisimler, boyu kısa olanlara göre zemine daha büyük basınç uygular.",
 "Taban alanı aynı olan cisimlerin zemine uyguladığı basınç ağırlıklarından etkilenmez.",
 "Bir cismin zemine uyguladığı basınç yalnızca cismin boyuna bağlıdır."],
[None,"K ve L'nin boyları farklıdır ama ikisi de 2 cm gömülmüştür; boy basıncı değiştirmemiştir.",
 "L ve M'nin tabanları aynıdır ama 40 N'luk M daha derine gömülmüştür; ağırlık basıncı etkiler.",
 "L ve M'nin boyları aynı olduğu hâlde gömülmeleri farklıdır; basınç boya bağlı değildir."],
"Görselde K ve L'nin tabanları aynı büyüklükte ve ağırlıkları 20 N'dur; boyları farklı olduğu hâlde ikisi de 2 cm gömülmüştür. Bu, ağırlık ve taban alanı aynıysa cismin boyunun basıncı değiştirmediğini gösterir. L ile M'nin boyları ve tabanları aynı, ağırlıkları farklıdır; M'nin 4 cm gömülmesi ağırlığın etkisini gösterdiği için C ve D seçenekleri bu verilerle çelişir.","P36")
# 37
q("gunluk_yasam","öncüllü","kolay",
"Aşağıda günlük yaşam ve teknolojiden üç uygulama verilmiştir:\n\nI. Ağır iş makinelerinde tekerlek yerine geniş palet kullanılması\nII. Kâğıt delgecin delici uçlarının keskin kenarlı yapılması\nIII. Tır dorselerinde çok sayıda tekerlek bulunması\n\n**Bu uygulamalardan hangilerinde amaç zemine ya da yüzeye uygulanan basıncı azaltmaktır?**",
ONC,["III de ağırlığı çok sayıda tekerleğe yayarak basıncı azaltır.","Delgecin keskin kenarları kâğıda değen yüzeyi küçültür; amaç basıncı artırmaktır.",None,"Delgecin keskin uçları basıncı artırmak içindir; I de basıncı azaltan bir uygulamadır."],
"I'de geniş paletler iş makinesinin ağırlığını büyük bir yüzeye dağıtarak zemine batmayı önler. III'te çok sayıda tekerlek tırın ağırlığını daha büyük toplam yüzeye yayar ve yola uygulanan basıncı küçültür. II'de ise delgecin keskin kenarları kâğıda değen yüzeyi küçültür; aynı el kuvvetiyle büyük basınç oluşturarak kâğıdı kolay deler.",None,sira=True,dogru="I ve III")
# 38
q("oran_karsilastirma","öncüllü","zor",
"Sahne görevlisi Tolga, üç özdeş ayağı olan bir hoparlörün ahşap sahneyi çizmemesi için değişiklikler planlıyor. Ayakların ve eklenecek parçaların ağırlığı önemsenmeyecek kadar azdır. Tolga şu öngörüleri yazıyor:\n\nI. Her ayağın altına, ayak tabanının iki katı alanda sert plaka konursa sahneye uygulanan basınç yarıya iner.\nII. Hoparlöre aynı ayaklardan üç tane daha takılırsa basınç yarıya iner.\nIII. Özdeş ikinci hoparlör birincinin yanına, kendi ayakları üzerine konursa basınç iki katına çıkar.\n\n**Tolga'nın öngörülerinden hangileri doğrudur?**",
ONC,["II de doğrudur; ayak sayısı iki katına çıkınca ağırlık iki kat büyük yüzeye dağılır.",None,"III yanlıştır; ikinci hoparlör ağırlıkla birlikte sahneye değen yüzeyi de iki katına çıkarır.","I de doğrudur; ayrıca III'te yalnız ağırlığın arttığı düşünülmüş, yüzey unutulmuştur."],
"Plakalar sahneye değen toplam yüzeyi iki katına çıkarır; ağırlık aynı kaldığından basınç yarıya iner, I doğrudur. Üç ayak daha takılınca da toplam yüzey iki katına çıkar, II doğrudur. İkinci hoparlör eklenince ağırlık da yüzey de iki katına çıkar; basınç değişmez, III yanlıştır.",sira=True,dogru="I ve II",kurgu="KG5")

# 39
GEM["P39"]=("""Two panels side by side showing a school sandbox with damp sand drawn as a cut-away cross-section so the depth of the bricks in the sand is visible. Identical red clay bricks are used, drawn with clear proportions (length twice the width, width twice the thickness). Panel 1: a single brick standing upright on its smallest end face, sunk into the sand to a clearly visible depth. Panel 2: two identical bricks stacked on top of each other, both lying flat on their largest face; the bottom brick has sunk into the sand to exactly the SAME depth as the brick in panel 1. No people, no text, no numbers.""",["1","2"])
q("hata_bulma","görselli","orta",
"Batu, ağırlığın katı basıncına etkisini araştırmak için özdeş tuğlalarla görseldeki iki düzeneği kuruyor. Batma derinliklerinin birbirine çok yakın çıktığını görünce \"Ağırlık, katı basıncını etkilemez.\" sonucuna varıyor.\n\n**Batu'nun vardığı sonucun hatalı olmasının nedeni hangisidir?**",
["Kuma değen yüzler farklı olduğundan ağırlığın etkisi tek başına görülemez.",
 "İki düzenekte aynı kum kullanıldığından zeminin etkisi görülememiştir.",
 "Tuğlaların batma derinliği yerine yükseklikleri ölçülmesi gerekirdi.",
 "Tuğlalar özdeş olduğundan iki düzenekteki ağırlıklar da eşittir."],
[None,"Aynı kumun kullanılması doğru bir uygulamadır; zemin kontrol değişkenidir.",
 "Tuğlaların yüksekliği deneyin sonucu değildir; basıncın etkisi batma derinliğinden anlaşılır.",
 "2. düzenekte iki tuğla vardır; ağırlık 1. düzenektekinin iki katıdır."],
"Görselde 1. düzenekte tek tuğla dar bir yüzü üzerinde dik durur; 2. düzenekte iki tuğla daha geniş yüzleri üzerinde üst üste yatar. Ağırlık iki katına çıkmış ama kuma değen yüzey de büyümüştür; biri basıncı artırırken öteki azalttığı için derinlikler birbirine yakın çıkmıştır. Ağırlığın etkisini görmek için tuğlaların kuma aynı yüzleriyle değmesi gerekirdi; D seçeneği 2. düzenekteki ikinci tuğlayı gözden kaçırır.","P39",kurgu="KG4",islev="Öğrenci tuğla sayısı ve tuğlaların duruşu bilgisini yalnız görselden alır.")
# 40
CIZ["P40"]=cizgi2([20,40,80,160],[[8,4,2,1]],["15 N"],"Taban alanı (cm²)","İz derinliği (mm)",baslik="Cismin ağırlığı tüm denemelerde 15 N",stil=("-o",),ylim=(0,9))
q("olumsuz_kok","grafikli","zor",
"Bir öğretmen, 15 N ağırlığındaki bir cismin altına farklı alanlarda tabanlar takarak cismi oyun hamuruna bastırıyor ve hamurda oluşan izin derinliğini grafiğe geçiriyor.\n\n**Grafiğe göre aşağıdaki ifadelerden hangisi yanlıştır?**",
["Taban alanı 40 cm²'den 80 cm²'ye çıkınca iz derinliği iki katına çıkar.",
 "Taban alanı 20 cm² iken iz en derindir.",
 "Taban alanı 160 cm² iken iz derinliği 1 mm'dir.",
 "Taban alanı dört katına çıkınca iz derinliği dörtte birine iner."],
[None,"Grafikte 20 cm²'de iz 8 mm'dir ve en büyük değerdir; ifade doğrudur.",
 "Grafikteki son noktada 160 cm²'ye karşılık 1 mm okunur; ifade doğrudur.",
 "20 cm²'den 80 cm²'ye çıkınca iz 8 mm'den 2 mm'ye iner; ifade doğrudur."],
"Grafikte 40 cm²'lik tabanla iz 4 mm, 80 cm²'lik tabanla 2 mm'dir; alan iki katına çıkınca iz yarıya inmiştir, iki katına çıkmamıştır. Diğer ifadeler grafikle uyumludur: en derin iz (8 mm) en küçük tabanda, 160 cm²'de 1 mm'lik iz vardır ve alan 20'den 80 cm²'ye dört katına çıkınca iz 8 mm'den 2 mm'ye, yani dörtte birine inmiştir. A'daki yanılgı, alan ile basıncı doğru orantılı sanmaktır.","P40")
# 41
CIZ["P41"]=tablo(["Deneme","Tuğla sayısı","Kuma değen yüz (cm²)","Kumun durumu","Batma (cm)"],[["1","2","50","ıslak","8"],["2","2","100","ıslak","4"],["3","2","200","ıslak","2"]],gen=(6,1.7))
q("deney_tasarimi","tablolu","orta",
"Tarım lisesinde okuyan Sude, ağır makinelerin toprağı nasıl sıkıştırdığını anlamak için tuğlalarla bir deney yapıyor ve sonuçlarını tabloya yazıyor.\n\n**Sude'nin deneyindeki kontrol değişkenleri hangi seçenekte birlikte verilmiştir?**",
["Tuğla sayısı ve kumun durumu","Kuma değen yüz ve kumun durumu","Batma derinliği ve tuğla sayısı","Kuma değen yüz ve batma derinliği"],
[None,"Kuma değen yüzün alanı denemeden denemeye değişmiştir; bu deneyin bağımsız değişkenidir.",
 "Batma derinliği ölçülen bağımlı değişkendir; kontrol değişkeni olamaz.",
 "Bu ikisi sırasıyla bağımsız ve bağımlı değişkendir; sabit tutulan değişkenler değildir."],
"Tabloda üç denemede de tuğla sayısı 2 ve kum ıslaktır; bu iki değişken sabit tutulduğu için kontrol değişkenidir. Kuma değen yüzün alanı 50, 100, 200 cm² olarak değiştirilmiştir (bağımsız değişken), batma derinliği ise 8, 4, 2 cm olarak ölçülmüştür (bağımlı değişken). B seçeneğini seçen öğrenci, tabloda yer alan her sütunu sabit sanmıştır; oysa yüz alanı denemeden denemeye değişir.","P41")
# 42
CIZ["P42"]=duzenek([dict(w=4,h=1,dz=2,yazi="20 N",d=1,et="",olcu=("20 cm","10 cm","5 cm"),c="#d9774a")],D=3,s=.2,gen=(5.5,3.0))
q("varsayim","öncüllü","zor",
"Ölçüleri görselde verilen bir tuğla ıslak kuma konduğunda görseldeki kadar batıyor. Batma derinliğinin basınçla doğru orantılı olduğu kabul ediliyor ve aşağıdaki değişiklikler ayrı ayrı deneniyor:\n\nI. Tuğla, ölçüleri 20 cm ve 5 cm olan yüzü üzerine çevriliyor.\nII. Tuğlanın üzerine özdeş bir tuğla daha konuyor.\nIII. Tuğla en küçük yüzü üzerine dikiliyor ve üzerine özdeş bir tuğla konuyor.\n\n**Bu değişikliklerden hangileri yapılırsa tuğlanın batma derinliği 2 cm olur?**",
ONC,["II'de ağırlık iki katına çıkar, alan aynı kalır; derinlik de 2 cm olur.",None,"III'te ağırlık iki katına çıkarken alan dörtte birine iner; basınç 8 katına çıkar, tuğla 8 cm batar.","I'de alan yarıya iner ve derinlik 2 cm olur; III ise 8 cm batma oluşturur."],
"Görselde tuğla 20 cm × 10 cm'lik (200 cm²) yüzü üzerindedir ve cetvel 1 cm batma gösterir. I'de yüz 20 cm × 5 cm = 100 cm² olur; alan yarıya indiği için basınç ve derinlik iki katına, 2 cm'ye çıkar. II'de ağırlık iki katına çıkar, alan değişmez; derinlik yine 2 cm olur. III'te 10 cm × 5 cm = 50 cm²'lik yüze iki tuğlanın ağırlığı biner; basınç 8 katına çıkar ve tuğla 8 cm batar.","P42",sira=True,dogru="I ve II")
# 43
q("gorus_degerlendirme","bağlam","kolay",
"Fen dersinde basınç konusunu tartışan üç arkadaş şunları söylüyor:\nYağmur: \"Basınç ile kuvvet aynı şeydir; kuvvet aynıysa basınç da her zaman aynıdır.\"\nÇınar: \"Aynı kuvvet farklı büyüklükteki yüzeylere uygulanırsa farklı basınçlar oluşur.\"\nMelis: \"Bir cismin yüzeye uyguladığı basınç, ağırlığı değişmeden de değiştirilebilir.\"\n\n**Hangi arkadaşların söyledikleri bilimsel olarak doğrudur?**",
["Çınar ve Melis","Yalnız Yağmur","Yağmur ve Çınar","Yalnız Melis"],
[None,"Basınç kuvvetle aynı şey değildir; aynı kuvvet farklı yüzeylerde farklı basınç oluşturur.",
 "Yağmur ile Çınar'ın ifadeleri birbiriyle çelişir; Yağmur'unki yanlıştır.",
 "Çınar'ın ifadesi de doğrudur; Melis'in söylediğinin nedeni zaten budur."],
"Basınç, yüzeye dik etki eden kuvvetin o yüzeyin büyüklüğüne göre ne kadar yoğunlaştığını anlatır; kuvvetle aynı kavram değildir. Çınar'ın dediği gibi aynı kuvvet küçük yüzeyde büyük, büyük yüzeyde küçük basınç oluşturur. Melis de haklıdır: bir tuğlayı farklı yüzü üzerine çevirmek ağırlığı değiştirmeden basıncı değiştirir. Yağmur'un ifadesi \"basınç ile kuvvet aynıdır\" yanılgısını yansıtır.")
# 44
def _dort(ax):
    X=[0,1,2,3,4]
    for i,Yk in enumerate([[0,1,2,3,4],[1,1.75,2.5,3.25,4],[2.5]*5,[4,3.25,2.5,1.75,1]]):
        x0=(i%2)*7.6; y0=-(i//2)*6.6
        ax.annotate("",(x0+5,y0),(x0,y0),arrowprops=dict(arrowstyle="-|>",lw=1.3)); ax.annotate("",(x0,y0+4.8),(x0,y0),arrowprops=dict(arrowstyle="-|>",lw=1.3))
        ax.plot([x0+a for a in X],[y0+b for b in Yk],lw=2.2,color="#c62828")
        ax.text(x0+2.5,y0-.35,"Çuval sayısı",ha="center",va="top",fontsize=9); ax.text(x0-.3,y0+2.3,"Basınç",ha="right",va="center",rotation=90,fontsize=9)
        ax.text(x0+4.4,y0+4.6,str(i+1),fontsize=12,weight="bold",ha="center",va="center"); ax.text(x0-.15,y0-.1,"0",fontsize=8.5,ha="right",va="top")
    ax.set_xlim(-1.3,13); ax.set_ylim(-7.7,5.2); ax.axis("off")
CIZ["P72"]=(_dort,(5.4,4))
q("grafik_yorumlama","grafikli","orta",
"Bir yem deposunda işçi, ahşap bir paleti beton zemine koyuyor. Ardından eşit ağırlıktaki çuvalları tek tek paletin üzerine diziyor. Depo sorumlusu, paletin zemine uyguladığı basıncın çuval sayısına göre değişimini gösteren grafiği arıyor.\n\n**Depo sorumlusunun seçmesi gereken grafik hangisidir?**",
["1","2","3","4"],
["Palet boşken de ağırlığı nedeniyle zemine basınç uygular; çizgi sıfırdan başlayamaz.",None,
 "Paletin zemine değen yüzeyi değişmez ama ağırlık her çuvalla artar; basınç sabit kalamaz.",
 "Çuval eklendikçe ağırlık artar; basınç azalmaz, büyür."],
"Paletin zemine değen yüzeyi değişmediği için basınç yalnız toplam ağırlığa bağlı olarak değişir. Eşit ağırlıktaki her çuval basıncı aynı miktarda artırır; çizgi düzgün biçimde yükselir. Çuval yokken paletin kendi ağırlığı zemine basınç uyguladığından çizgi sıfırın üzerinden başlar. 1. grafiği seçen öğrenci paletin ağırlığını unutmuştur.","P72",sira=True,dogru="2",kurgu="KG7",islev="Öğrenci grafiklerin biçimi ve başlangıç noktası bilgisini yalnız görselden alır.")

# 45
q("oran_karsilastirma","bağlam","zor",
"Bir uzay ajansı, gezegen araştırma aracını kum pistinde deniyor. 150 N ağırlığındaki araçta altı tekerlek vardır ve her tekerleğin kuma değen yüzeyi 25 cm²'dir. Araca yeni cihazlar eklenince ağırlığı 300 N oluyor. Mühendisler, aracın kuma uyguladığı basıncın eski değerinde kalmasını istiyor.\n\n**Mühendislerin araca takması gereken tekerlekler hangisidir?**",
["Kuma değen yüzeyi 50 cm² olan altı tekerlek",
 "Kuma değen yüzeyi 50 cm² olan üç tekerlek",
 "Kuma değen yüzeyi 25 cm² olan sekiz tekerlek",
 "Kuma değen yüzeyi 100 cm² olan altı tekerlek"],
[None,"Toplam yüzey yine 150 cm² olur; ağırlık iki katına çıktığı için basınç da iki katına çıkar.",
 "Toplam yüzey 200 cm² olur; 300 N için gereken 300 cm²'ye ulaşılamaz.",
 "Toplam yüzey 600 cm² olur; basınç eski değerinin yarısına iner, aynı kalmaz."],
"İlk durumda toplam yüzey 6 × 25 = 150 cm²'dir ve her 1 cm²'ye 1 N düşer. Ağırlık 300 N olunca basıncın değişmemesi için toplam yüzey de iki katına, 300 cm²'ye çıkmalıdır. 50 cm²'lik altı tekerlek 6 × 50 = 300 cm² sağlar. B seçeneği tek tekerleğin yüzeyini büyütür ama tekerlek sayısını azalttığı için toplam yüzey değişmez.",kurgu="KG5")

# 46
GEM["P46"]=("""Two panels side by side. In each, an identical slab of soft grey modelling clay lies on a table, drawn as a cut-away cross-section so the depth of the imprint is visible. Above each slab, a football boot is shown lifted just after being pressed into the clay, sole facing down, side view. Panel 1: a boot with a completely flat rubber sole; the clay shows a wide, very shallow sole-shaped imprint. Panel 2: a boot of the same size with six short conical studs under the sole; the clay shows six narrow, clearly deep holes and no imprint of the flat part of the sole. No people, no text, no numbers.""",["1","2"])
q("hipotez_sinama","görselli","orta",
"Bir futbol takımının antrenörü \"Kramponların altındaki dişler, ayakkabının zemine değen yüzeyini küçültür ve zemine uygulanan basıncı artırır.\" hipotezini oyuncularına göstermek istiyor. Aynı oyuncu, eşit kuvvet uygulayarak iki ayakkabıyı kile bastırıyor ve görseldeki izler oluşuyor.\n\n**Bu gözlem antrenörün hipotezini nasıl değerlendirir?**",
["Destekler; dişli ayakkabı kilde daha dar ve derin izler bırakmıştır.",
 "Destekler; dişli ayakkabı kilde daha geniş ve sığ bir iz bırakmıştır.",
 "Desteklemez; iki ayakkabının ağırlıkları farklı olduğundan izler farklıdır.",
 "Desteklemez; düz tabanlı ayakkabı kile daha büyük basınç uygulamıştır."],
[None,"Görsel ters okunmuştur; geniş ve sığ iz düz tabanlı ayakkabıya aittir.",
 "Kuvvet eşit uygulanmıştır; izlerin farkı yüzeyden kaynaklanır, ağırlıktan değil.",
 "Düz tabanın izi sığdır; daha küçük basınç uygulamıştır."],
"Görselde düz tabanlı ayakkabı kilde geniş ve sığ bir iz bırakırken dişli ayakkabı altı dar ve derin delik açmıştır. Kuvvet eşit olduğuna göre derin izler, dişlerin kile değen yüzeyinin küçük olmasından, yani basıncın büyük olmasından kaynaklanır; bu gözlem hipotezi destekler. C seçeneği, kuvvetin eşit tutulduğunu gözden kaçırarak farkı ağırlığa bağlar.","P46")
# 47
CIZ["P47"]=tablo(["Ayakkabı","Taban alanı (cm²)","Bir tekinin ağırlığı (N)","Kumda iz derinliği (cm)"],[["K","180","6","3,3"],["L","320","9","1,9"],["M","400","14","1,5"],["N","240","8","2,5"]],gen=(6.8,2.0))
q("karar_tasarim","tablolu","zor",
"Çöl yürüyüşüne hazırlanan bir ekip, aynı kişiye dört farklı ayakkabıyı sırayla giydirip kumda bıraktığı izin derinliğini ölçüyor. Ekip, kumdaki izi 2 cm'yi geçmeyen ayakkabılar arasından en hafif olanını seçmek istiyor.\n\n**Ekibin seçmesi gereken ayakkabı hangisidir?**",
["L","M","K","N"],
[None,"M de 2 cm şartını sağlar ama L'den ağırdır (14 N).",
 "K en hafif ayakkabıdır ama tabanı küçük olduğu için 3,3 cm iz bırakır; şartı sağlamaz.",
 "N, 2,5 cm iz bırakır; şartı sağlamaz."],
"Önce şart uygulanır: tabloda izi 2 cm'yi geçmeyenler L (1,9 cm) ve M'dir (1,5 cm); ikisi de tabanı büyük ayakkabılardır. Bu ikisinden tek ayakkabısı daha hafif olan L'dir (9 N). K en hafif ayakkabı olsa da taban alanı küçük olduğu için kişinin ağırlığını küçük bir yüzeye toplar ve en derin izi bırakır; ekip için uygun değildir.","P47")
# 48
GEM["P48"]=("""Four panels side by side. Each shows the same tray of damp sand drawn as a cut-away cross-section so the sinking depth of the block is visible. Identical rectangular wooden blocks of exactly the same size and shape (length twice the height), painted different colours, are used. Panel 1: a red block lying flat on its largest face, sunk slightly into the sand (shallow). Panel 2: a blue block lying flat on its largest face, sunk to exactly the same shallow depth as in panel 1. Panel 3: a green block lying flat on its largest face, sunk to exactly the same shallow depth. Panel 4: a blue block standing upright on its smallest end face, sunk clearly deeper, about four times as deep as the others. The undisturbed sand surface is at the same height in all panels. No text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Kumsalda tatil yapan Eymen, aynı boyutta ve eşit ağırlıkta olan, farklı renklere boyanmış tahta blokları ıslak kuma koyuyor ve görseldeki gözlemleri yapıyor.\n\n**Eymen'in gözlemlerinden aşağıdaki sonuçlardan hangisi çıkarılamaz?**",
["Bloğun ağırlığı arttıkça kuma batma derinliği artar.",
 "Bloğun rengi kuma batma derinliğini etkilemez.",
 "Aynı blok küçük yüzü üzerinde daha derine batar.",
 "Kuma değen yüzeyin alanı batma derinliğini etkiler."],
[None,"1, 2 ve 3'te renkler farklı ama derinlikler aynıdır; bu sonuç çıkarılabilir.",
 "2 ve 4'te aynı mavi blok farklı yüzleri üzerindedir ve 4'te daha derine batmıştır; bu sonuç çıkarılabilir.",
 "4. düzenekte yüzey küçülünce derinlik artmıştır; bu sonuç çıkarılabilir."],
"Görseldeki 1, 2 ve 3. düzeneklerde renkleri farklı bloklar aynı yüzleri üzerinde aynı derinliğe batmıştır; renk etkisizdir. 2 ve 4'te aynı mavi blok küçük yüzü üzerine dikilince daha derine batmıştır; yüzey alanının etkisi görülür. Eymen'in bütün blokları eşit ağırlıktadır, yani ağırlık hiç değiştirilmemiştir. Ağırlıkla ilgili sonuç bilimsel olarak doğru olsa da bu gözlemlerden çıkarılamaz.","P48")
# 49
GEM["P49"]=("""Two panels side by side. In each, an identical thick slab of soft green play dough lies on a table, drawn as a cut-away cross-section so the depth of the imprints is visible. An identical small wooden four-legged stool and an identical heavy book are used in both panels. Panel 1: the stool stands on its four thin legs with the book lying on its seat; the legs have sunk deep into the play dough, about half the slab thickness. Panel 2: the same stool is turned upside down so its flat seat rests on the play dough, and the same book lies on the stool's underside between the upturned legs; the seat makes only a very shallow, wide imprint. No people, no text, no numbers.""",["1","2"])
q("deney_yorumlama","görselli","kolay",
"Nehir, aynı kitabı taşıyan özdeş tabureleri oyun hamuru üzerine görseldeki iki farklı biçimde koyuyor ve hamurda oluşan izleri karşılaştırıyor.\n\n**Nehir'in gözlemi, aşağıdaki tasarım önerilerinden hangisine bilimsel dayanak oluşturur?**",
["Halı üzerine konan ağır mobilyaların ayaklarının altına geniş altlıklar yerleştirmek",
 "Mobilya ayaklarını daha ince yaparak halıya daha az iz bırakmasını sağlamak",
 "Halıyı korumak için mobilyaların ayaklarını daha uzun yapmak",
 "Halıda iz kalmaması için mobilyayı daha ağır bir malzemeden yapmak"],
[None,"Gözleme göre ince ayak yüzeyi küçültür ve izi derinleştirir; öneri tam tersini sağlar.",
 "Ayakların uzunluğu hamura değen yüzeyi değiştirmez; gözlemle ilişkisi yoktur.",
 "Ağırlığı artırmak basıncı artırır ve izi derinleştirir."],
"Görselde aynı tabure ve kitap kullanıldığından ağırlık iki düzenekte eşittir. Tabure dört ince ayağı üzerinde durunca hamura derin izler, oturağı üzerinde ters çevrilince sığ ve geniş bir iz bırakmıştır; ağırlık geniş yüzeye yayılınca basınç azalır. Geniş altlıklar da mobilyanın ağırlığını halıda daha büyük alana yayarak iz oluşmasını azaltır. B seçeneği gözlemin tersini önerir: ince ayak basıncı artırır.","P49")
# 50
GEM["P50"]=("""Two panels side by side in a school laboratory, cut-away side view. Panel 1: an orange clay brick lying flat on its largest face in a glass tank filled with damp sand; the brick has sunk only slightly into the sand. Panel 2: an identical orange clay brick, also lying flat on its largest face, placed on a thick, soft yellow foam sponge block of about the same width as the tank; the sponge is compressed much more, about three times deeper than the dent in the sand. Both bricks are clearly the same size and in the same orientation. No people, no text, no numbers.""",["1","2"])
q("hata_bulma","görselli","zor",
"Beren, özdeş iki tuğlayı görseldeki gibi yerleştiriyor. 2. düzenekteki çökme daha fazla olduğu için \"2. düzenekteki tuğla, zemine daha büyük basınç uygular.\" sonucuna varıyor.\n\n**Beren'in karşılaştırmasındaki yöntem hatası hangisidir?**",
["Basınçlar, farklı zeminlerdeki çökme miktarlarına bakılarak karşılaştırılmıştır.",
 "Tuğlaların ağırlıkları farklı seçilmiştir.",
 "Tuğlalar zemine farklı yüzleri üzerine konmuştur.",
 "Çökme miktarı yerine tuğlaların boyutları ölçülmüştür."],
[None,"Görselde tuğlalar özdeştir; ağırlıkları eşittir.",
 "Görselde iki tuğla da en geniş yüzü üzerinde durmaktadır.",
 "Beren çökme miktarlarını karşılaştırmıştır; boyut ölçmemiştir."],
"Görselde iki tuğla özdeştir ve ikisi de en geniş yüzü üzerindedir; ağırlık ve yüzey alanı aynı olduğundan uyguladıkları basınç da eşittir. Çökmenin farklı olmasının nedeni zeminlerin farklı olmasıdır: yumuşak sünger, aynı basınç altında kumdan çok daha fazla ezilir. Çökme miktarı ancak aynı zemin kullanıldığında basıncın göstergesi olabilir; B ve C seçenekleri görseldeki özdeşliği gözden kaçırır.","P50")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: laboratory materials laid out neatly on a white table, seen from slightly above. Left: a shallow transparent plastic tray filled with damp, levelled sand. Middle: six identical rectangular wooden blocks (each with length twice its width and width twice its thickness) in a neat row. Right: a 30-centimetre plastic ruler and a small flat wooden spatula for levelling sand. Nothing else on the table. No people, no text, no numbers, no scale markings readable.""",[])
o("deney_tasarimi","orta",
"Görselde bir öğrencinin laboratuvarda kullanabileceği malzemeler verilmiştir. Öğrenci bu malzemelerle \"Bir cismin ağırlığı, kuma uyguladığı basıncı nasıl etkiler?\" sorusunu araştıracaktır.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Blokların kuma değen yüzü aynı kalırsa, üst üste konan blok sayısı (ağırlık) arttıkça blokların kuma batma derinliği artar.",2,
  "Ağırlık ile batma derinliği arasındaki ilişkinin yönünü doğru verip kuma değen yüzün sabit kalacağını belirtmeyen cevap 1 puan; \"ağırlık basıncı etkiler\" gibi yön içermeyen ifade 0 puan."),
 ("Görseldeki malzemeleri kullanarak deneyin bağımsız, bağımlı ve kontrol değişkenlerini yazınız.","Bağımsız: üst üste konan özdeş blok sayısı (ağırlık). Bağımlı: cetvelle ölçülen batma derinliği. Kontrol: blokların kuma değen yüzü, kumun nemi ve düzlüğü, bekleme süresi.",3,
  "Bağımsız değişkeni blok sayısı/ağırlık olarak veren 1 puan, bağımlı değişkeni cetvelle ölçülen batma derinliği olarak veren 1 puan, kontrol değişkenleri arasında \"blokların kuma değen yüzü\"nü yazan 1 puan alır; kontrol olarak yalnız \"kum\" yazana bu son puan verilmez."),
 ("Deneyin adımlarını sırasıyla yazınız.","1) Kumu spatulayla düzlemek. 2) Bir bloğu en geniş yüzü üzerine koyup bir süre beklemek ve batma derinliğini cetvelle ölçmek. 3) Kumu yeniden düzleyip aynı yüz üzerine 2, sonra 3 bloğu üst üste koyarak ölçümü tekrarlamak. 4) Sonuçları tabloya yazıp karşılaştırmak.",3,
  "Blok sayısının artırıldığı ve derinliğin ölçüldüğü adımlar doğru sıralanmış ama her denemede aynı yüzün kullanıldığı ya da kumun yeniden düzlendiği belirtilmemişse 2 puan; yalnız \"blokları koyup ölçerim\" düzeyinde kalan cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=duzenek([tg(YAT,yazi="20 N",d=1,et="K",c="#a1887f"),tg(YAN,yazi="20 N",d=2,et="L",c="#a1887f"),tg(YAN,n=2,yazi="20 N",d=4,et="M",c="#a1887f")],zemin="hamur",D=5,s=.25,gen=(6.4,3.2))
o("deney_yorumlama","orta",
"Bir seramik atölyesinde özdeş tuğlalar, yumuşak kil zemine görseldeki K, L ve M düzenlerinde konmuş ve gömülme derinlikleri ölçülmüştür. Gömülme derinliğinin basınçla doğru orantılı olduğu kabul edilecektir.",
[("K ve L düzeneklerinin karşılaştırılmasından hangi sonuca ulaşılır? Görseldeki verilerle açıklayınız.","Ağırlık aynıyken (20 N) zemine değen yüzey küçülünce basınç artar; L'nin kile değen yüzü K'ninkinden küçüktür ve L 2 cm, K 1 cm gömülmüştür.",2,
  "Sonucu doğru yazıp K ile L'nin ağırlıklarının eşit olduğunu ya da derinlik değerlerini kullanmayan cevap 1 puan."),
 ("L ve M düzeneklerinin karşılaştırılması hangi değişkenin etkisini gösterir? Gerekçesiyle yazınız.","Ağırlığın etkisini gösterir; iki düzenekte tuğlalar kile aynı yüzle değer, M'de ağırlık iki katı (40 N) olduğu için gömülme 2 cm'den 4 cm'ye çıkmıştır.",2,
  "\"Ağırlık\" cevabını verip yüzeyin aynı olduğunu gerekçe olarak göstermeyen cevap 1 puan."),
 ("M'deki iki tuğla en küçük yüzü kile değecek biçimde dik olarak üst üste konsaydı gömülme derinliği kaç cm olurdu? İşlem yolunu gösteriniz.","8 cm. K'de 20 N en büyük yüze (200 cm²) 1 cm gömülme oluşturur; en küçük yüz (50 cm²) dörtte bir alandır, ağırlık 40 N iki kattır; basınç 4 × 2 = 8 katına çıkar, gömülme 8 cm olur.",3,
  "Alanın dörtte birine indiğini ve ağırlığın iki katına çıktığını belirtip sonucu yanlış hesaplayan cevap 2 puan; yalnız birini hesaba katarak 4 cm ya da 2 cm bulan cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=cizgi2([10,20,30,40],[[4,8,12,16],[2,4,6,8],[1,2,3,4]],["1. taban","2. taban","3. taban"],"Cismin ağırlığı (N)","Batma derinliği (cm)",stil=("-o","-s","-^"),ylim=(0,17))
o("grafik_yorumlama","zor",
"Bir öğrenci, aynı cismin altına üç farklı taban takıp cismin üzerine yük ekleyerek her ağırlıkta kuma batma derinliğini ölçüyor ve grafiği çiziyor.",
[("Alanı en küçük olan tabanı bulunuz ve grafikten bir veriyle gerekçelendiriniz.","1. taban; örneğin 20 N'da 1. taban 8 cm, 2. taban 4 cm, 3. taban 2 cm batmıştır. Aynı ağırlıkta en çok batan tabanın alanı en küçüktür.",2,
  "\"1. taban\" cevabını verip grafikten değer okumadan yalnız \"en dik çizgi\" diyen cevap 1 puan."),
 ("2. tabanın alanı 50 cm² olduğuna göre 1. ve 3. tabanların alanlarını nasıl bulduğunuzu göstererek yazınız.","1. taban 25 cm², 3. taban 100 cm². Aynı ağırlıkta 1. taban 2. tabanın iki katı derine battığı için alanı yarısıdır; 3. taban yarısı kadar battığı için alanı iki katıdır.",3,
  "İki alanı da doğru bulup gerekçe yazmayan cevap 2 puan; alanlardan yalnız birini doğru bulan ya da ilişkiyi ters kurup 100 ve 25 cm² diyen cevap 1 puan."),
 ("3. tabanlı cismin, 10 N'luk 1. tabanlı cisimle aynı derinlikte batması için gereken ağırlığını grafikten bulunuz.","40 N. 10 N'luk cisim 1. tabanla 4 cm batar; grafikte 3. tabanın 4 cm'lik batması 40 N'a karşılık gelir.",2,
  "Grafikten 1. tabanın 10 N'daki derinliğini (4 cm) doğru okuyup 3. taban için yanlış değer bulan cevap 1 puan.")],"P53")
# O4
GEM["P54"]=("""Three panels side by side showing the same mountain hiker (same person, same clothes, same large backpack) standing still on deep fresh snow; the snow is drawn as a cut-away cross-section so the sinking depth is visible. Panel 1: wearing ordinary hiking boots, he has sunk into the snow up to the knees. Panel 2: wearing wide oval snowshoes, he has sunk only to the ankles. Panel 3: wearing long cross-country skis, he has sunk only a few centimetres, the skis barely below the snow surface. The undisturbed snow surface is at the same height in all panels. No text, no numbers.""",["1","2","3"])
o("gunluk_yasam","kolay",
"Görselde aynı dağcının karda üç farklı ekipmanla dururken bıraktığı izler gösterilmiştir.",
[("Dağcının kara uyguladığı basınçları büyükten küçüğe sıralayınız ve sıralamayı neye göre yaptığınızı yazınız.","1 > 2 > 3. Sıralama, görseldeki batma derinliğine göre yapılır; en çok 1'de (dizlerine kadar), en az 3'te (kayaklarla) batmıştır.",2,
  "Sıralamayı doğru verip ölçütü (batma derinliği) belirtmeyen cevap 1 puan."),
 ("Üç durumda dağcının kara uyguladığı kuvvetleri karşılaştırınız ve gerekçenizi yazınız.","Eşittir; çünkü aynı kişi aynı çantayla durmaktadır, kara uygulanan kuvvet dağcının (ve yükünün) ağırlığıdır ve ekipman bu ağırlığı değiştirmez.",2,
  "\"Eşittir\" deyip gerekçe yazmayan cevap 1 puan; kayakla kuvvetin azaldığını söyleyen cevap 0 puan."),
 ("Dağcı sırt çantasını bırakıp 1. durumdaki botlarla yürüseydi batma derinliğinin nasıl değişeceğini nedeniyle açıklayınız.","Azalırdı; çantayı bırakınca kara uygulanan ağırlık azalır, botların kara değen yüzeyi ise aynı kalır, bu nedenle basınç küçülür.",2,
  "\"Azalır\" deyip yalnız ağırlığın azaldığını ya da yalnız yüzeyin aynı kaldığını belirten cevap 1 puan.")],"P54")
# O5
CIZ["P55"]=tablo(["Deneme","Ağırlık (N)","Kuma değen yüz (cm²)","Kumun durumu","Batma (cm)"],[["1","20","100","ıslak","2,0"],["2","40","100","kuru","1,5"],["3","60","150","ıslak","4,0"]],gen=(6,1.7))
o("hata_bulma","zor",
"Ağırlığın katı basıncına etkisini incelemek isteyen bir öğrencinin yaptığı ölçümler tabloda verilmiştir. Öğrenci sonuçlara bakarak \"Ağırlık ile basınç arasında düzenli bir ilişki yoktur.\" yorumunu yapıyor.",
[("Öğrencinin amacına göre tabloda hatalı kurulan denemeleri bulunuz ve her birinin hatasını yazınız.","2. deneme: kum kuru, diğerlerinde ıslak; zemin değişmiştir. 3. deneme: kuma değen yüz 150 cm², diğerlerinde 100 cm²; yüzey alanı değişmiştir.",3,
  "İki hatalı denemeyi de belirleyip yalnız birinin hatasını doğru açıklayan cevap 2 puan; yalnız bir hatalı denemeyi hatasıyla birlikte bulan cevap 1 puan."),
 ("Bu deneyin doğru yapılabilmesi için 2 ve 3. denemelerde yapılması gereken değişiklikleri yazınız.","2. denemede ıslak kum kullanılmalı; 3. denemede blok 100 cm²'lik yüzü kuma değecek biçimde konmalıdır.",2,
  "Değişikliklerden yalnız birini doğru yazan cevap 1 puan."),
 ("Düzeltilmiş deneyde 3. denemede beklenen batma derinliğini gerekçesiyle hesaplayınız.","6 cm. 1. denemede 20 N 100 cm²'de 2 cm batma oluşturur; yüz aynı kalıp ağırlık 3 katına (60 N) çıkınca batma da 3 katına çıkar.",2,
  "6 cm sonucunu gerekçesiz veren ya da ağırlıkla batmanın doğru orantılı olduğunu yazıp hesabı yanlış yapan cevap 1 puan.")],"P55")
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Bir halı üreticisi, üzerine konan eşyaların ağırlığı arttıkça halıda kalan izin nasıl değiştiğini araştırmak istiyor. Laboratuvarda aynı halıdan kesilmiş parçalar, özdeş boş kavanozlar, pirinç, terazi, cetvel ve kronometre bulunuyor.",
[("Üreticinin amacına uygun bir deneyin adımlarını sırasıyla yazınız.","1) Özdeş kavanozlara terazide tartarak farklı miktarlarda pirinç koymak. 2) Kavanozları aynı halının parçaları üzerine dik olarak yerleştirmek. 3) Kronometreyle eşit süre beklemek. 4) Kavanozları kaldırıp izlerin derinliğini cetvelle ölçmek ve karşılaştırmak.",3,
  "Kavanozlara farklı miktarda pirinç koymayı yazan 1 puan, kavanozları aynı biçimde yerleştirip eşit süre beklemeyi yazan 1 puan, iz derinliğini ölçmeyi yazan 1 puan alır."),
 ("Bu deneyde değiştirilen ve ölçülen değişkenleri yazınız.","Değiştirilen: kavanozun toplam ağırlığı (pirinç miktarı). Ölçülen: halıdaki izin derinliği.",2,
  "Değişkenlerden yalnız birini doğru yazan ya da ikisini ters yazan cevap 1 puan."),
 ("Bir çalışan, pirinç dolu kavanozlardan birini halıya dar kapağı üzerinde ters koymuştur. Bu ölçümün diğerleriyle neden karşılaştırılamayacağını açıklayınız.","Kapağın halıya değen yüzeyi kavanozun tabanından küçüktür; ağırlıkla birlikte halıya değen yüzey de değişmiştir. İzin derinleşmesinin ağırlıktan mı yüzeyden mi kaynaklandığı anlaşılamaz.",2,
  "Halıya değen yüzeyin değiştiğini yazıp iki değişkenin etkisinin ayrılamayacağını belirtmeyen cevap 1 puan.")])

# O7
GEM["P56"]=("""Two panels side by side showing a mobile crane truck lifting the same heavy grey concrete block, parked on soft grassy ground drawn as a cut-away cross-section. The crane has four extended outrigger legs. Panel 1: each outrigger leg ends in a small foot standing directly on the soil; the feet have sunk deep into the ground and the crane leans slightly. Panel 2: the identical crane lifts the identical block, but under each outrigger foot there is a large, thick square wooden pad, clearly about four times wider than the foot; the pads sink only slightly and the crane stands level. No people, no text, no numbers.""",["1","2"])
o("gunluk_yasam","orta",
"Görselde aynı vincin aynı beton bloğu yumuşak zeminde kaldırdığı iki durum gösterilmiştir.",
[("2. durumda ayakların altına konan tahta altlıkların görevini basınç kavramıyla açıklayınız.","Altlıklar vincin ve yükün ağırlığını daha büyük bir yüzeye dağıtır; zemine değen alan büyüdüğü için basınç azalır ve ayaklar zemine gömülmez.",2,
  "\"Basıncı azaltır\" deyip bunu yüzey alanının büyümesine bağlamayan cevap 1 puan."),
 ("1. durumda vinç kaldırdığı bloğu yere bırakırsa ayakların zemine uyguladığı basıncın nasıl değişeceğini nedeniyle yazınız.","Azalır; blok bırakılınca ayaklara binen ağırlık azalır, ayakların zemine değen yüzeyi ise değişmez.",2,
  "\"Azalır\" deyip yalnız ağırlığın azaldığını ya da yalnız yüzeyin değişmediğini belirten cevap 1 puan."),
 ("Operatörün yanında altlık yoksa, ayakların zemine gömülmesini önlemek için başka hangi önlemi alabileceğini bilimsel gerekçesiyle yazınız.","Yükü daha küçük parçalar hâlinde kaldırmak (ağırlığı azaltarak basıncı düşürmek) ya da ayakların altına geniş metal plaka gibi başka geniş bir malzeme koymak (yüzeyi büyütmek).",2,
  "Geçerli bir önlem yazıp gerekçesini ağırlık ya da yüzey alanıyla ilişkilendirmeyen cevap 1 puan.")],"P56")
# O8
CIZ["P57"]=kareli([("R",[(1,2),(2,2)],"40 N","#90caf9"),("S",[(4,1),(5,1),(4,2),(5,2)],"40 N","#ffcc80"),("T",[(7,2),(8,2),(9,2),(10,2)],"80 N","#a5d6a7"),
                   ("U",[(12,1),(13,1),(14,1),(15,1),(12,2),(13,2),(14,2),(15,2)],"120 N","#ce93d8")],nx=17,ny=4,gen=(6.6,2.4))
o("oran_karsilastirma","zor",
"Bir depo görevlisi, raflara yerleştireceği R, S, T ve U kutularının zemine oturan tabanlarını eşit karelere bölünmüş plana çiziyor ve her kutunun ağırlığını yazıyor.",
[("Kutuları zemine uyguladıkları basınca göre büyükten küçüğe sıralayınız ve karşılaştırmayı nasıl yaptığınızı gösteriniz.","R = T > U > S. Bir kareye düşen kuvvet: R 40/2 = 20 N, S 40/4 = 10 N, T 80/4 = 20 N, U 120/8 = 15 N.",3,
  "Kare başına düşen kuvvetleri doğru bulup sıralamada R ile T'nin eşitliğini göstermeyen cevap 2 puan; yalnız ağırlığa göre sıralama yapan cevap 0 puan, yalnız kare sayısına göre sıralama yapan cevap 0 puan."),
 ("S kutusunun basıncını R'ninkine eşitlemek için S'nin içine eklenmesi gereken yükü hesaplayınız.","40 N. S'nin bir karesine 20 N düşmesi için toplam ağırlığı 4 × 20 = 80 N olmalı; 80 − 40 = 40 N eklenir.",2,
  "S'nin toplam ağırlığının 80 N olması gerektiğini bulup eklenecek yükü hesaplamayan cevap 1 puan."),
 ("U kutusu ağırlığı değişmeden tabanı 6 kare olacak biçimde yeniden şekillendirilseydi, basıncının hangi kutularınkine eşit olacağını bulunuz.","R ve T'ninkine; 120/6 = 20 N kare başına düşer, bu R ve T'nin değeriyle aynıdır.",2,
  "Kare başına 20 N'u doğru bulup yalnız R'yi ya da yalnız T'yi yazan cevap 1 puan.")],"P57")
# O9
GEM["P58"]=("""Two panels side by side, side view on a white background. Panel 1: a red balloon is pressed down by a flat wooden board with a stack of five books on it onto a SINGLE upright steel nail fixed in a wooden base; the balloon is bursting at the contact point (small burst lines). Panel 2: an identical red balloon is pressed down by the same board and the same stack of five books onto a bed of about forty closely spaced, identical upright steel nails; the balloon is only slightly flattened and remains intact. No people, no text, no numbers.""",["1","2"])
o("deney_yorumlama","orta",
"Bir bilim gösterisinde sunucu, görseldeki iki düzeneği hazırlıyor ve izleyicilerden sonucu tahmin etmelerini istiyor.",
[("İki durumda balonlara uygulanan toplam kuvvet için ne söylenebilir? Gerekçesiyle yazınız.","Eşittir; iki durumda da balonun üzerinde aynı tahta ve aynı beş kitap vardır.",2,
  "\"Eşittir\" deyip tahta ve kitapların aynı olduğunu gerekçe olarak göstermeyen cevap 1 puan."),
 ("1. durumda balonun patlayıp 2. durumda patlamamasını basınç kavramıyla açıklayınız.","1. durumda kuvvetin tamamı tek çivinin çok küçük ucuna etki eder, basınç çok büyük olur ve balon patlar. 2. durumda aynı kuvvet kırk çivinin uçlarına dağılır; balona değen toplam alan büyüdüğü için basınç küçülür.",3,
  "Yalnız 1. durumu ya da yalnız 2. durumu doğru açıklayan cevap 2 puan; \"çivi sayısı fazla\" deyip basınç veya yüzey alanından söz etmeyen cevap 1 puan."),
 ("2. durumda balonun patlaması için deneyde hangi değişiklik yapılabilir? Bir öneri yazıp gerekçesini veriniz.","Tahtanın üzerine daha çok kitap konabilir (ağırlık artar) ya da çivi sayısı azaltılabilir (balona değen yüzey küçülür); her iki durumda da basınç artar.",2,
  "Geçerli bir değişiklik önerip bunu basıncın artmasına bağlamayan cevap 1 puan.")],"P58")
# O10
CIZ["P59"]=cubuk(["Ördek","Tavuk","Keçi","At"],[.5,2,3,4],"Çamurdaki iz derinliği (cm)",renk="#6d4c41",ylim=(0,4.6))
o("grafik_yorumlama","orta",
"Bir veteriner hekim, çiftlikteki ıslak çamurlu alanda hayvanların ayak izi derinliklerini ölçüp grafiğe geçiriyor. Hayvanların yaklaşık ağırlıkları şöyledir: ördek 15 N, tavuk 20 N, keçi 400 N, at 5000 N.",
[("Ördek ile tavuğun ağırlıkları birbirine yakın olduğu hâlde ördeğin izinin daha sığ olmasını açıklayınız.","Ördeğin perdeli ayakları çamura değen yüzeyi büyütür; ağırlık büyük alana yayıldığı için basınç küçük olur ve iz sığ kalır (0,5 cm), tavuğun ince parmakları ise 2 cm iz bırakır.",2,
  "Perdeli ayağı ya da geniş ayak yüzeyini belirtip bunu basınçla ilişkilendirmeyen cevap 1 puan."),
 ("Atın ağırlığı keçininkinin yaklaşık on iki katı olduğu hâlde izlerinin derinlikleri arasındaki farkın küçük olmasının nedenini açıklayınız.","Atın toynaklarının çamura değen toplam alanı keçinin ayaklarınınkinden çok büyüktür; ağırlık daha geniş alana dağıldığı için basıncı keçininkinden çok fazla büyük olmaz.",2,
  "Yalnız \"atın ayakları büyük\" diyip basınç ya da ağırlığın dağılmasından söz etmeyen cevap 1 puan."),
 ("Grafiğe göre çamura en küçük basıncı uygulayan hayvanı gerekçesiyle yazınız.","Ördek; grafikte en sığ izi (0,5 cm) ördek bırakmıştır ve iz derinliği basıncın göstergesidir.",1,
  "Bu madde tam ya da sıfır puanlanır; \"ördek\" cevabı gerekçesiz verilirse puan verilmez.")],"P59")
# O11 — deney tasarlatan
GEM["P60"]=("""One panel: materials laid out on a classroom table, seen from slightly above. From left to right: a thick rectangular yellow foam sponge block; a small square wooden board about the size of a book; four identical short round wooden pegs lying next to the board (they can be fitted under the board as legs); three identical small metal weights; a plastic ruler. Nothing else. No people, no text, no numbers.""",[])
o("deney_tasarimi","zor",
"Görseldeki malzemeleri kullanan bir öğrenci, \"Bir cismin yüzeye değen alanı, yüzeye uyguladığı basıncı nasıl etkiler?\" sorusunu araştıran bir deney tasarlayacaktır. Tahta plakanın altına çubuklar ayak olarak takılabilmektedir.",
[("Görseldeki malzemelerle yapılacak deneyde değiştirilecek, ölçülecek ve sabit tutulacak değişkenleri yazınız.","Değiştirilen: plakanın süngere değen yüzeyi (plakanın düz konması ya da dört ayak üzerinde durması). Ölçülen: süngerin çökme derinliği (cetvelle). Sabit: plakanın üzerine konan metal ağırlık sayısı, aynı sünger, bekleme süresi.",3,
  "Değiştirilen değişkeni plakanın düz/ayaklı durması olarak veren 1 puan, ölçülen değişkeni cetvelle ölçülen çökme olarak veren 1 puan, sabit tutulanlar arasında metal ağırlık sayısını yazan 1 puan alır."),
 ("Deneyin adımlarını yazınız.","1) Plakayı süngerin üzerine düz koyup üzerine üç metal ağırlığı yerleştirmek ve çökmeyi ölçmek. 2) Ağırlıkları kaldırıp süngerin eski hâline dönmesini beklemek. 3) Dört çubuğu plakanın altına ayak olarak takıp aynı üç ağırlıkla süngerin üzerine koymak ve çökmeyi ölçmek. 4) İki ölçümü karşılaştırmak.",3,
  "İki düzenek doğru kurulup ölçüm yapılmış ama ağırlıkların iki denemede aynı tutulduğu belirtilmemişse 2 puan; yalnız bir düzeneği anlatan cevap 1 puan."),
 ("Beklenen sonucu ve bu sonucu gösterecek gözlemi yazınız.","Ayaklı plaka süngeri daha derin çökertir; çünkü aynı ağırlık dört küçük ayağın yüzeyine biner, basınç büyür. Ayaklı düzenekte çökmenin daha derin olması, yüzey küçüldükçe basıncın arttığını gösterir.",2,
  "Beklenen sonucu doğru yazıp hangi gözlemin (çökme derinliği farkı) bunu göstereceğini belirtmeyen cevap 1 puan.")],"P60")
# O12
CIZ["P61"]=duzenek([dict(w=.6,kupler=[(0,0),(1,0)],d=1,et="K",c="#4db6ac"),dict(w=.6,kupler=[(0,0),(0,1)],d=2,et="L",c="#4db6ac"),dict(w=.6,kupler=[(0,0),(1,0),(0,1),(1,1)],d=2,et="M",c="#4db6ac")],zemin="sünger",D=4,s=.3,gen=(6.2,3.0))
o("varsayim","orta",
"Bir oyuncak mağazasında her biri 10 N ağırlığındaki özdeş tahta küplerle K, L ve M yapıları kurulup kalın bir süngerin üzerine konuyor. Süngerin çökme derinlikleri görseldeki cetvellerle ölçülüyor.",
[("K ile L karşılaştırıldığında hangi değişkenin etkisi görülür? Açıklayınız.","Süngere değen yüzey alanının etkisi; ikisinde de iki küp (20 N) vardır ama L'de tek küp tabanı süngere değdiği için L 2 cm, K 1 cm çökmüştür.",2,
  "\"Yüzey alanı\" cevabını verip ağırlıkların eşit olduğunu belirtmeyen cevap 1 puan."),
 ("L ve M'nin süngeri aynı derinlikte çökertmesinin nedenini açıklayınız.","M'nin ağırlığı (40 N) L'ninkinin (20 N) iki katıdır, süngere değen tabanı da iki katıdır; taban başına düşen ağırlık eşit olduğundan basınçları eşittir.",2,
  "Yalnız ağırlık ya da yalnız taban farkını belirtip ikisinin aynı oranda değiştiğini söylemeyen cevap 1 puan."),
 ("K, L ve M'deki küplerin hepsi (8 küp) süngerin üzerine yan yana tek sıra hâlinde dizilseydi süngerin çökmesi kaç cm olurdu? Gerekçesini yazınız.","1 cm; her küpün altında yine tek küp olur, taban başına düşen ağırlık K'deki gibi 10 N'dur ve basınç K'ninkine eşit olur.",2,
  "\"1 cm\" sonucunu gerekçesiz veren ya da basıncın K'ninkine eşit olacağını söyleyip derinliği yazmayan cevap 1 puan.")],"P61")
# O13
GEM["P62"]=("""Two panels side by side, close-up side view of a soft varnished wooden museum floor drawn as a cut-away cross-section. Panel 1: a woman's foot in a high-heeled shoe with a very thin stiletto heel; under the heel the wood shows a small but clearly deep dent, while the front of the sole leaves no mark. Panel 2: the same woman (same leg, same trousers) wearing flat ballet shoes; there is no visible dent under the sole. No text, no numbers.""",["1","2"])
o("gunluk_yasam","kolay",
"Ahşap zeminli bir müze, ziyaretçilerin ince topuklu ayakkabıyla girmesini yasaklıyor. Görselde aynı ziyaretçinin iki farklı ayakkabıyla zeminde bıraktığı izler gösterilmiştir.",
[("Müzenin bu yasağı neden koyduğunu görseldeki gözleme dayanarak açıklayınız.","İnce topuğun zemine değen yüzeyi çok küçüktür; ziyaretçinin ağırlığının önemli bir kısmı bu küçük alana bindiği için basınç çok büyük olur ve ahşapta göçük oluşur. Düz ayakkabı ağırlığı geniş tabana yayar, iz bırakmaz.",3,
  "Topuğun yüzeyinin küçük olduğunu ve basıncın büyüdüğünü söyleyip görseldeki göçükten söz etmeyen cevap 2 puan; yalnız \"topuk zemine zarar verir\" diyen cevap 1 puan."),
 ("İki durumda ziyaretçinin zemine uyguladığı toplam kuvveti karşılaştırınız.","Eşittir; ziyaretçi aynı kişidir, ayakkabı türü ağırlığını değiştirmez (ayakkabıların ağırlık farkı önemsizdir).",1,
  "Bu madde tam ya da sıfır puanlanır; topuklu ayakkabıda kuvvetin büyük olduğunu söyleyen cevap 0 puandır."),
 ("Müze yönetimi yasak yerine hangi çözümü uygulayabilir? Bilimsel gerekçesiyle yazınız.","Girişte topuklara geçirilen geniş lastik başlıklar dağıtılabilir ya da zemine sert ve geniş koruyucu paneller/halı serilebilir; böylece ağırlık daha geniş alana yayılır, ahşaba düşen basınç azalır.",2,
  "Geçerli bir çözüm önerip gerekçesini yüzey alanı ve basınçla ilişkilendirmeyen cevap 1 puan.")],"P62")
# O14
o("gorus_degerlendirme","orta",
"Bir otoyol şantiyesinde çalışan üç işçi, ağır yük taşıyan tırların neden çok sayıda tekerleği olduğunu tartışıyor.\nCeren: \"Tekerlek sayısı artınca tırın ağırlığı tekerleklere bölünür, böylece tırın toplam ağırlığı azalır.\"\nOğuz: \"Tekerlek sayısı artınca tırın yola değen toplam yüzeyi büyür, yola uygulanan basınç azalır.\"\nPınar: \"Tekerlek sayısı basıncı etkilemez; basıncı yalnızca tırın taşıdığı yük belirler.\"",
[("Hangi işçinin görüşü bilimsel olarak doğrudur? Gerekçesiyle yazınız.","Oğuz; tırın ağırlığı değişmez ama bu ağırlık daha çok tekerleğe, yani daha büyük bir toplam yüzeye dağılır ve yola uygulanan basınç küçülür.",2,
  "Oğuz'u seçip gerekçe yazmayan cevap 1 puan."),
 ("Ceren'in görüşündeki yanılgıyı açıklayınız.","Tekerlek sayısı tırın toplam ağırlığını azaltmaz; ağırlık aynı kalır. Değişen, ağırlığın dağıldığı yüzeyin büyüklüğüdür; Ceren ağırlık ile basıncı karıştırmaktadır.",2,
  "Ağırlığın değişmediğini söyleyip ağırlık ile basıncın karıştırıldığını belirtmeyen cevap 1 puan."),
 ("Pınar'ın görüşünü çürütmek için yapılabilecek basit bir deney öneriniz.","Aynı oyuncak kamyon aynı yükle önce az tekerlekle, sonra çok tekerlekle aynı ıslak kuma konur; çok tekerlekli durumda izlerin daha sığ olması tekerlek sayısının (yüzeyin) basıncı etkilediğini gösterir.",3,
  "Yükü sabit tutup yalnız tekerlek sayısını değiştiren bir deney önerip sonucun nasıl gözleneceğini yazmayan cevap 2 puan; yükü de değiştiren bir deney öneren cevap 1 puan.")])
# O15
CIZ["P63"]=tablo(["Lastik tipi","Bir lastiğin alanı (cm²)","Lastik sayısı","İz derinliği (cm)"],[["Dar","600","4","12"],["Geniş","1200","4","6"],["İkiz geniş","1200","8","3"]],gen=(6.4,1.7))
o("karar_tasarim","zor",
"Bir tarım kooperatifi, aynı traktöre takılabilecek üç lastik tipini ıslak tarlada deniyor. Traktörün ağırlığı her denemede aynıdır ve ölçüm sonuçları tabloda verilmiştir.",
[("Tablodaki verilerden lastiklerin toprağa değen toplam alanı ile iz derinliği arasındaki ilişkiyi yazınız.","Toplam alan arttıkça iz derinliği azalır; toplam alan 2400, 4800 ve 9600 cm² iken iz 12, 6 ve 3 cm'dir, alan iki katına çıkınca iz yarıya iner.",2,
  "İlişkiyi doğru yazıp toplam alanı (bir lastiğin alanı × lastik sayısı) hesaplamadan yalnız bir lastiğin alanını kullanan cevap 1 puan."),
 ("Kooperatif toprakta 5 cm'den derin iz oluşmasını istemiyorsa seçmesi gereken lastik tipini gerekçesiyle yazınız.","İkiz geniş lastik; tabloda 5 cm'nin altında iz bırakan tek tip odur (3 cm).",1,
  "Bu madde tam ya da sıfır puanlanır; \"geniş\" lastiği seçen cevap 0 puandır, çünkü 6 cm iz bırakır."),
 ("Traktöre ağır bir römork bağlanıp lastiklere binen ağırlık iki katına çıkarsa ikiz geniş lastikle oluşacak iz derinliğini bulunuz ve kooperatife bir öneri yazınız.","6 cm olur; yüzey aynıyken ağırlık iki katına çıkınca basınç ve iz de iki katına çıkar. 5 cm sınırı aşılacağı için römorkun yükü azaltılmalı ya da römorka da geniş lastikler takılarak toplam yüzey artırılmalıdır.",3,
  "6 cm'yi doğru bulup öneri yazmayan cevap 2 puan; öneriyi doğru yazıp derinliği yanlış hesaplayan cevap 1 puan.")],"P63")
