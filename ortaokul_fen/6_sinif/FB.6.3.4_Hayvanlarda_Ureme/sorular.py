KOD="FB.6.3.4"; AD="Hayvanlarda üreme, büyüme ve gelişme hakkında bilimsel çıkarım yapabilme"
from ciz import *
import textwrap
import matplotlib.patches as mp

# ---- yardımcı çizimler (sütun genişliğinde yaklaşık 8 punto okunacak ölçüde)
def tb(bas,sat,en,fs=10,w=4.0,sol=(),renk="#dbe8f5"):
    """Satır sonu kaydıran tablo. en: sütun payları; sol: sola yaslanan sütunlar."""
    T=sum(en); E=[w*e/T for e in en]; cw=.0885*fs/10
    def sar(t,i,k): return textwrap.wrap(str(t),max(4,int((E[i]-.1)/(cw*(1.12 if k else 1)))),break_long_words=False) or [""]
    R=[[sar(t,i,True) for i,t in enumerate(bas)]]+[[sar(t,i,False) for i,t in enumerate(r)] for r in sat]
    H=[max(len(c) for c in r)*.172*fs/10+.15 for r in R]
    def f(ax):
        ax.set_xlim(0,w); ax.set_ylim(sum(H),0); ax.axis("off"); y=0
        for k,(r,h) in enumerate(zip(R,H)):
            x=0
            for i,c in enumerate(r):
                ax.add_patch(mp.Rectangle((x,y),E[i],h,fc=renk if k==0 else ("#fff" if k%2 else "#f7f9fb"),ec="#445",lw=.9))
                s=i in sol and k>0
                ax.text(x+(.06 if s else E[i]/2),y+h/2,"\n".join(c),ha="left" if s else "center",va="center",fontsize=fs,weight="bold" if k==0 else None,linespacing=1.12)
                x+=E[i]
            y+=h
    return (f,(w+.12,sum(H)+.12))
def kt(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=10,stil="round,pad=.3",**k):
    ax.text(x,y,t,ha="center",va="center",fontsize=fs,bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3,**k)
def okk(ax,a,b,et=None,dx=0,dy=0,fs=9.5,c="#444"):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.4,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2+dx,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,bbox=dict(fc="white",ec="none",pad=.8),zorder=4)
def temiz(ax): ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
def tuv(ax,w,h): ax.set_xlim(0,w); ax.set_ylim(0,h); ax.axis("off")

def sut(ad,de,yl,xl="",renk="#4a90d9",ust=None,gen=(4.0,2.9),ek=""):
    def f(ax):
        ax.bar(ad,de,color=renk,ec="#333",width=.62); m=max(de)
        for i,v in enumerate(de): ax.text(i,v+m*.025,f"{v}".replace(".",",")+ek,ha="center",fontsize=10)
        ax.set_ylim(0,ust or m*1.15); ax.set_ylabel(yl,fontsize=10); ax.set_xlabel(xl,fontsize=10); ax.tick_params(labelsize=9.5); ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
def cz(x,Y,ad,xl,yl,ust,renk=("#1565c0","#e65100"),gen=(4.0,3.0),deg=True,kay=None):
    def f(ax):
        for i,(y,a,s) in enumerate(zip(Y,ad,("-o","--s"))): 
            ax.plot(x,y,s,c=renk[i],label=a,ms=5)
            for u,v in zip(x,y):
                j=x.index(u); ha="center"; va="bottom"
                if len(Y)>1:
                    if v==Y[1-i][j] and i: continue
                    if v<Y[1-i][j] and v>5: va="top"
                elif j<len(x)-1 and y[j+1]>v*1.15: ha="right"
                elif j==len(x)-1 and v<y[j-1]: va="top"
                ax.text(u,v+(ust*.025 if va=="bottom" else -ust*.03),f"{v}".replace(".",","),ha=ha,va=va,fontsize=9,color=renk[i])
        ax.set_xticks(x); ax.set_ylim(0,ust); ax.set_xlabel(xl,fontsize=10); ax.set_ylabel(yl,fontsize=10); ax.tick_params(labelsize=9.5); temiz(ax)
        if len(ad)>1: ax.legend(fontsize=9.5,loc="upper left" if kay is None else kay,framealpha=.9)
    return (f,gen)
def anahtar():
    def f(ax):
        tuv(ax,4,3.1)
        kt(ax,1.25,2.8,"Yavru yumurtadan mı çıkar?"); kt(ax,1.25,1.75,"Yavru, erginden çok\nfarklı mı görünür?"); kt(ax,1.25,.62,"Hareketsiz kılıf (pupa)\nevresi var mı?")
        for y,n in ((2.8,"1. kutu"),(1.75,"2. kutu"),(.62,"3. kutu")):
            okk(ax,(2.22,y),(3.05,y),"Hayır"); kt(ax,3.5,y,n,fc="#fff9c4",ec="#555")
        okk(ax,(1.25,2.62),(1.25,2.0),"Evet"); okk(ax,(1.25,1.49),(1.25,.87),"Evet")
        ax.plot([1.25,1.25],[.37,.1],c="#444",lw=1.4); okk(ax,(1.25,.1),(3.05,.1),"Evet"); kt(ax,3.5,.1,"4. kutu",fc="#fff9c4",ec="#555")
    return (f,(4.1,3.2))
def dort_grafik():
    t=[0,2,2,4,4,6,6,8]
    G=[("K",[0,8],[1,4]),("L",t,[1,1,2,2,3,3,4,4]),("M",[0,2,4,6,8],[1,2.6,3.4,3.8,4]),("N",t,[4,4,3,3,2,2,1,1])]
    def f(ax):
        ax.axis("off")
        for i,(a,x,y) in enumerate(G):
            b=ax.inset_axes([.07+.52*(i%2),.60-.55*(i//2),.40,.36]); b.plot(x,y,c="#1565c0",lw=2); b.set_ylim(0,4.6); b.set_xlim(0,8.3)
            b.set_xticks([]); b.set_yticks([]); b.spines[["top","right"]].set_visible(False); b.set_xlabel("Zaman",fontsize=9.5,labelpad=2); b.set_ylabel("Boy",fontsize=9.5,labelpad=2)
            b.text(.4,4.05,a,fontsize=11,weight="bold")
    return (f,(4.1,3.2))
def serit_evre(sat,xl,son,gen=(4.1,2.3)):
    R={"Yumurta":"#fff3b0","Larva":"#b7dfa8","Yavru":"#b7dfa8","Yavru (toprak altında)":"#b7dfa8","Pupa":"#d7c0e8","Ergin":"#a9cbea"}
    def f(ax):
        for i,(ad,ev) in enumerate(sat):
            x=0; y=len(sat)-1-i
            for a,s,yaz in ev:
                ax.barh(y,s,left=x,height=.5,color=R[a],ec="#333")
                if yaz=="ust": ax.text(x if x==0 else x+s/2,y+.33,a,ha="left" if x==0 else "center",va="bottom",fontsize=9.5)
                else: ax.text(x+s/2,y,yaz or a,ha="center",va="center",fontsize=9.5)
                x+=s
        ax.set_yticks(range(len(sat))); ax.set_yticklabels([a for a,_ in sat][::-1],fontsize=9.5); ax.set_ylim(-.5,len(sat)-.2); ax.set_xlim(0,son)
        ax.set_xlabel(xl,fontsize=10); ax.tick_params(labelsize=9.5); ax.tick_params(axis="y",length=0); ax.spines[["top","right","left"]].set_visible(False)
    return (f,gen)
def yavru_ergin():
    ad=["1. yıl","2. yıl","3. yıl","4. yıl","5. yıl","6. yıl"]
    return sut(ad,[40,38,42,55,68,80],"Yuva sayısı",renk=["#c9ced6"]*3+["#5aa9a2"]*3,gen=(4.1,2.9))

CIZ={
 "P02":cz([0,2,4,6,8],[[4,8,13,18,24],[4,7,10,13,16]],["Bol süt alan","Az süt alan"],"Hafta","Ortalama kütle (kg)",27),
 "P04":sut(["Bıldırcın","Tavuk","Ördek","Devekuşu"],[18,21,28,42],"Kuluçka süresi (gün)",renk="#ffcc80"),
 "P06":tb(["Böcek","Yumurta evresi (gün)","Larva evresi (gün)","Pupa evresi (gün)"],[["Karasinek","1","6","5"],["Uğur böceği","4","14","6"],["İpek böceği","12","28","14"]],(1.1,1,1,1)),
 "P08":tb(["Hayvan","Çoğalma biçimi","Yavrunun ilk besini"],[["Keçi","Doğurarak","Anne sütü"],["Ördek","Yumurtayla","Yem, bitki, küçük böcek"],["Tavşan","Yumurtayla","Anne sütü"],["Hindi","Yumurtayla","Yem, küçük böcek"]],(.85,1.2,1.5)),
 "P09":anahtar(),
 "P10":tb(["Makine","Sıcaklık (°C)","Nem (%)","Yumurtaları çevirme"],[["K","37,6","55","Günde 4 kez"],["L","37,7","56","Hiç çevirmiyor"],["M","41,0","54","Günde 5 kez"],["N","37,5","20","Günde 4 kez"]],(.95,1.1,.85,1.5)),
 "P13":cz([0,2,4,6,8,10,12],[[10,20,28,30,22,8,0],[0,0,2,8,18,26,32]],["Kuyruk","Arka bacak"],"Hafta","Uzunluk (mm)",44,gen=(4.0,3.0)),
 "P15":tb(["Yavru","Doğduğunda (kg)","İki aylıkken (kg)"],[["Tavşan","0,05","1"],["Kedi","0,1","0,9"],["Köpek","0,4","4"],["Keçi","3","12"]],(1,1.3,1.3)),
 "P16":sut(["Yumurta","Yumurtadan\nçıkan","Denize\nulaşan","1 yaşına\ngelen"],[1000,800,500,100],"Sayı",renk="#80cbc4",gen=(4.1,3.0)),
 "P18":sut(["18 °C","21 °C","25 °C","28 °C"],[19,14,10,9],"Ergin olma süresi (gün)","Ortam sıcaklığı",renk="#aed581"),
 "P20":tb(["Hayvan","Yumurtadan çıkar","Yavrusu erginine benzer","Pupa evresi geçirir"],[["K","✓","✓","–"],["L","✓","–","✓"],["M","✓","–","–"],["N","–","✓","–"]],(.9,1.15,1.2,1.1)),
 "P23":dort_grafik(),
 "P24":tb(["Gözlem","Not"],[["1","Yaprağın altında küçük, sarı yumurtalar gördüm."],["2","Yumurtadan çıkan larvalar yaprak biti yiyordu."],["3","Yaprağa tutunmuş pupalar gezinerek yaprak biti yiyordu."],["4","Pupadan çıkan kanatlı erginler yaprak biti yiyordu."]],(.75,3),sol=(1,)),
 "P26":cz([4,6,8,10,12,14],[[72,83,92,94,81,58]],[""],"Su sıcaklığı (°C)","100 yumurtadan çıkan yavru",105),
 "P28":tb(["Hayvan","Gebelik süresi (gün)","Bir doğumdaki yavru sayısı (ortalama)"],[["Ev faresi","20","8"],["Kedi","65","4"],["İnek","280","1"],["Fil","660","1"]],(.95,1.2,1.75)),
 "P30":serit_evre([("Ağustos\nböceği",[("Yumurta",2,"ust"),("Yavru (toprak altında)",48,None),("Ergin",2,"ust")])],"Ay",54,(4.1,1.75)),
 "P32":tb(["Harf","İfade"],[["K","Yarasa doğurarak çoğalır."],["A","Tırtıl, kelebeğin yavrusudur."],["I","Civciv, tavuk olmadan önce pupa evresi geçirir."],["Z","İribaş, kurbağanın suda yaşayan yavrusudur."],["R","Kedi yavrusu başkalaşım geçirerek ergin olur."]],(.55,3.2),sol=(1,)),
 "P47":tb(["Kutu","Sıcaklık (°C)","Günlük yem (g)","Nem (%)"],[["1","22","10","50"],["2","30","10","50"],["3","22","15","50"],["4","30","10","70"]],(.8,1.15,1.2,.9)),
 # OYSS
 "P36":cz([0,5,10,15,20,25,30],[[0,.1,.3,.9,2.3,4.6,2.0]],[""],"Yumurtadan çıktıktan sonraki gün","Kütle (g)",5.2),
 "P38":tb(["Kuş","Yumurta sayısı","Kuluçka süresi (gün)","Yuvada bakım süresi (gün)"],[["Serçe","5","13","15"],["Leylek","4","33","60"],["Kaya kartalı","2","43","75"]],(1,1.05,1.1,1.15)),
 "P40":tb(["Sayfa","Albümdeki not"],[["Kelebek","Tırtıl çok yaprak yer. Pupa evresinde de yaprak yemeyi sürdürür."],["Yarasa","Kanatları vardır. Bu yüzden yumurtayla çoğalır."],["Tavuk","Civciv başkalaşım geçirmeden büyüyüp tavuk olur."],["Kurbağa","İribaş karada yaşar ve akciğerleriyle solur."]],(.85,3),sol=(1,)),
 "P42":yavru_ergin(),
 "P44":serit_evre([("K böceği",[("Yumurta",1,"ust"),("Larva",3,None),("Pupa",2,None),("Ergin",2,None)]),("L böceği",[("Yumurta",2,"ust"),("Yavru",6,None),("Ergin",4,None)])],"Hafta",12.5,(4.1,2.5)),
 "P45":tb(["Kafes","Yavru sayısı","Sıcaklık (°C)","Günlük yem (g)","30 günde kütle artışı (g)"],[["1","5","10","30","250"],["2","5","18","40","520"],["3","5","26","50","610"]],(.8,.8,1.05,.85,1.3)),
}
_Y="No text, letters or numbers anywhere in the image."
_I="Markers are small solid dark-grey geometric symbols placed outside the drawing, each with a thin leader line whose end touches the part it marks; each symbol is used once."
GEM={
 "P01":("Four equal square panels in one row, left to right, thin grey borders, each showing one stage of the silkworm moth, all drawn at similar size. Panel 1: a white oval silk cocoon attached to a twig, with a cut-away window on its front showing a brown motionless pupa inside. Panel 2: a cluster of about twenty tiny round pale-yellow eggs on a mulberry leaf. Panel 3: a creamy-white furry silk moth with short wings and feathery antennae. Panel 4: a fat white caterpillar eating the edge of a mulberry leaf, with a bitten notch. No arrows. "+_Y+" Leave an empty band under the panels.",["K","L","M","N"]),
 "P03":("Four equal panels in a 2 by 2 grid, thin grey borders; each panel shows an adult animal on the left and its young on the right, side by side. Top left: a goat and its kid. Top right: an orange butterfly and a green striped caterpillar. Bottom left: a green adult frog and a black legless tadpole with a long tail in a small patch of water. Bottom right: a pigeon and its young squab with short feathers. Adults and young are clearly visible, similar drawing size. No arrows. In the lower right corner of each panel put one small dark-grey symbol: star (top left), triangle (top right), circle (bottom left), square (bottom right). "+_Y,[]),
 "P05":("Two equal panels side by side, each a cross-section view of a shallow pond that is drying out, with cracked mud around the water. The water level is equally low in both panels. Panel 1: the pond holds six small black tadpoles with long tails and NO legs, with visible feathery gills at the sides of the head; no adult frogs. Panel 2: the pond holds four small frogs with four well-developed legs and only a very short tail stub, two of them sitting on the mud at the edge of the water, breathing air. No other animals. "+_Y+" Leave an empty band under the panels.",["1. gölet","2. gölet"]),
 "P07":("Top view of a round white paper plate on a plain light table, divided by two thin lines into four equal quarters, a school craft about the butterfly life cycle. Curved arrows drawn on the plate go clockwise from quarter to quarter. Top right quarter: a few grains of white rice glued on a green paper leaf. Bottom right quarter: one long spiral (fusilli) pasta on a green paper leaf. Bottom left quarter: one single shell-shaped (conchiglie) pasta hanging from a glued twig. Top left quarter: one bow-tie (farfalle) pasta next to a paper flower. "+_I+" Star points at the rice, triangle at the spiral pasta, circle at the shell pasta, square at the bow-tie pasta. No real insects. "+_Y,[]),
 "P11":("Two horizontal rows with three small pictures each, connected by arrows from left to right; honeybee development in wax cells shown in cross-section. The first picture of both rows is identical: one tiny white egg standing in a wax cell. Row 1, second picture: a white curved larva lying in a cell with a thick layer of milky-white jelly under it, and a nurse bee pouring more white jelly; third picture: a large adult bee with a very long abdomen and short wings (queen). Row 2, second picture: an identical-size white larva in a cell with a small yellow pollen lump, and a nurse bee placing yellow pollen; third picture: a small ordinary worker bee with a short abdomen. The queen is clearly longer than the worker, both drawn at the same scale. "+_Y,[]),
 "P12":("A student's hand-made poster showing a circular cycle of four pictures on white cardboard, connected clockwise by four curved arrows. Top: a clump of transparent jelly frog eggs with black dots in water. Right: a small frog with four legs that still has a long tail. Bottom: a legless black tadpole with a long tail in water. Left: a green adult frog without a tail sitting on a stone. Next to each picture there is one small dark-grey symbol: star at the top, triangle at the right, circle at the bottom, square at the left. "+_Y,[]),
 "P14":("Two identical clear plastic boxes with ventilated lids stand side by side on a laboratory bench, front view. Under both boxes the same type of heating mat, and behind each box the same lamp at the same height. Each box contains exactly five green caterpillars of the same size. Left box: a large pile of about twelve fresh green leaves of one plant. Right box: only two fresh green leaves of the same plant. Everything else is identical. No people. "+_Y+" Leave an empty band under the boxes.",["1. kutu","2. kutu"]),
 "P17":("Four equal panels in one row, thin grey borders. Panel 1: a mother cat lying on a blanket nursing three kittens. Panel 2: a crocodile next to a mound nest with several white eggs, one egg hatching with a baby crocodile's head coming out. Panel 3: a mother dolphin swimming under water with her calf suckling at her belly. Panel 4: an ostrich standing beside a ground nest with six very large eggs. "+_Y+" Leave an empty band under the panels.",["1","2","3","4"]),
 "P19":("Three equal panels in one row, each showing a chicken egg cut lengthwise at the same size with a visible white shell. Panel 1: a very large round yellow yolk fills most of the inside, with a tiny curled embryo and thin red blood vessels on top of it. Panel 2: the yolk is about half of its first size; a clearly larger embryo with a big eye, small wings and legs is attached to the yolk by a stalk. Panel 3: a fully formed chick with wet feathers and a beak fills the whole shell; only a very small bit of yolk remains near its belly. "+_Y+" Leave an empty band under the panels.",["Başta","Ortada","Çıkmadan hemen önce"]),
 "P21":("Three equal panels in one row showing the same grey tabby cat at three ages, drawn at the same scale on one ground line, side view. Panel 1: a newborn kitten with closed eyes and folded ears lying on its belly. Panel 2: a two-month kitten standing, open eyes, playing with a ball of wool. Panel 3: a large adult cat standing. In all three panels the four legs, the tail and the striped coat are clearly visible. "+_Y+" Leave an empty band under the panels.",["Yeni doğmuş","İki aylık","Ergin"]),
 "P22":("Three equal circular microscope views side by side with black ring edges, same magnification. View 1: a single green tube-shaped hydra with thin tentacles, attached to a water plant, with a small rounded bump on the side of its body. View 2: the same hydra, the bump has grown into a small tube with tiny tentacles, still attached to the body. View 3: the same hydra with a smooth side, and next to it a separate small hydra attached to the water plant by itself. Only one parent hydra in every view, no eggs. "+_Y+" Leave an empty band under the views.",["1. gün","3. gün","5. gün"]),
 "P25":("Four equal panels in a 2 by 2 grid with thin grey borders, only eggs and their surroundings, no adult or young animals. Top left: a floating clump of transparent jelly-like eggs with black dots among pond plants under water. Top right: a grass-and-twig nest in a tree fork with four hard-shelled speckled blue eggs. Bottom left: a cut-away view of a sandy beach showing a hole with many round white eggs under the sand, the sea in the background. Bottom right: a cluster of tiny ribbed yellow butterfly eggs glued to the underside of a cabbage leaf. In the lower right corner of each panel one small dark-grey symbol: star (top left), triangle (top right), circle (bottom left), square (bottom right). "+_Y,[]),
 "P27":("Two equal panels side by side with the same adult kangaroo standing in side view; the pouch is drawn with a cut-away window. Panel 1: inside the pouch a tiny pink hairless newborn, bean-sized compared with the mother, attached to a teat. Panel 2: in the same pouch a large furry joey with long ears whose head and front paws stick out of the pouch, its mouth touching grass. "+_Y+" Leave an empty band under the panels.",["Doğumdan hemen sonra","Aylar sonra"]),
 "P29":("Two horizontal rows separated by a thin line. Row 1: on the left a small green grasshopper young without wings, on the right a large green adult grasshopper with long wings; both have the same body shape, long jumping hind legs and antennae. Row 2: on the left a soft green striped caterpillar without wings, on the right a colourful adult butterfly with four large wings and thin legs. One arrow in each row points from the young to the adult. No other stages are shown. "+_Y,[]),
 "P31":("Two equal panels side by side. Panel 1: a bird's nest in a tree with exactly three chicks with wide open beaks while a parent bird puts an insect in one beak and the other parent arrives with a worm. Panel 2: an underwater river scene, a female carp swimming away from a water plant on which hundreds of tiny transparent eggs are stuck; two small fish are eating some of the eggs; no parent stays near the eggs. "+_Y+" Leave an empty band under the panels.",["Kuş","Sazan"]),
 "P33":("Four equal panels in one row, thin grey borders, stages of the loggerhead sea turtle at night or by day. Panel 1: several baby turtles crawling on the sand toward the sea. Panel 2: a large adult sea turtle swimming under water. Panel 3: a cut-away view of beach sand with a hole full of round white eggs. Panel 4: a half-grown young sea turtle swimming among floating seaweed, clearly smaller than the adult but with the same shell shape. No arrows. "+_Y+" Leave an empty band under the panels.",["K","L","M","N"]),
 # OYSS
 "P35":("One continuous side-view scene of a rain barrel cut open to show the still water inside, with the life stages of a mosquito. On the water surface: a small dark raft of tiny eggs. Hanging head-down from the water surface: three thin segmented larvae with breathing tubes. Near the surface: two comma-shaped dark pupae. Above the water: one adult mosquito with long legs and wings flying away from a split empty pupal skin on the surface. "+_I+" Star points at the egg raft, triangle at a larva, circle at a pupa, square at the flying adult. "+_Y,[]),
 "P37":("Three identical rectangular glass aquariums in one row on a laboratory table, front view. Each contains exactly six identical small black legless tadpoles and the same small bunch of water plant and the same thin layer of gravel. The only difference is the water level: left tank almost full, middle tank half full, right tank only one quarter full. No heaters, no lamps, no people. "+_Y+" Leave an empty band under the tanks.",["1. düzenek","2. düzenek","3. düzenek"]),
 "P39":("Antarctic ice scene with many blurred penguins in the background. In front, one large emperor penguin parent stands upright on the ice; a cut-away view shows a single egg resting on top of its feet, not touching the ice, covered by a thick fold of warm belly skin and feathers. A second adult penguin arrives from the sea on the right with a full belly. Snow is blown by the wind. "+_Y,[]),
 "P41":("One school garden corner scene, front view: a cabbage plant, a low bush with a bare twig, and a patch of purple flowers. On the underside of a cabbage leaf a cluster of tiny yellow eggs; on another leaf two green caterpillars with large bitten holes in the leaf; on the twig one hanging brown-green pupa; on a purple flower a white butterfly drinking with its long tongue. "+_I+" Star points at the eggs, triangle at a caterpillar, circle at the pupa, square at the butterfly. "+_Y,[]),
 "P43":("Two equal panels side by side. Panel 1: a mother bat hanging upside down from a cave ceiling with folded wings, her furry pup clinging to her chest and suckling. Panel 2: a swallow at a mud nest under a roof, with two white speckled eggs and one open-beaked chick in the nest. Both animals have clearly visible wings. "+_Y+" Leave an empty band under the panels.",["Yarasa","Kırlangıç"]),
 "P46":("Top view of a round cardboard wheel made by a student for the life cycle of a frog, divided into five equal sectors like a pie, with a brass pin in the middle and clockwise arrows around the rim. Going clockwise from the top: sector 1 shows jelly frog eggs; sector 2 shows a legless tadpole with a long tail; sector 3 is completely EMPTY white cardboard; sector 4 shows a small frog with four legs and a short tail; sector 5 shows an adult frog without a tail. A small dark-grey star is placed on the empty sector. "+_Y,[]),
}
T=[]
def t(**k): T.append(k)

t(tip="süreç sıralama",kalip="görselli",z="kolay",g="P01",kurgu="KG17",islev="Öğrenci dört evrenin görünüşünü yalnız görselden alır.",
  k="Bursa'da bir ipek böceği yetiştiricisi, dört evrenin fotoğraf kartlarını karıştırdı. Kartları yumurtadan başlayarak yeniden dizmek istiyor.\n\n**Kartların gelişim sırasına uygun dizilişi hangisidir?**",
  s=["L - N - K - M","L - K - N - M","N - L - K - M","L - N - M - K"],
  cel=[None,"Koza içindeki pupayı tırtıldan önceye koyar; oysa kozayı ören tırtıldır.","Tırtılı yumurtadan önceye koyar; tırtıl yumurtadan çıkar.","Kelebeği kozadan önceye koyar; kelebek kozadaki pupadan çıkar."],
  coz="L kartında yaprağın üzerindeki yumurtalar vardır. Yumurtadan N kartındaki tırtıl çıkar ve bol yaprak yiyerek büyür. Tırtıl koza örer ve K kartındaki pupa evresine girer. Son olarak kozadan M kartındaki kanatlı ergin çıkar.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P02",kurgu="KG1",islev="Öğrenci iki grubun kütle değerlerini yalnız grafikten okur.",
  k="Bir koyun çiftliğinde aynı gün doğan kuzular iki gruba ayrıldı. Gruplar farklı miktarda süt aldı, öteki koşullar aynı tutuldu. Kuzuların ortalama kütlesi sekiz hafta boyunca izlendi.\n\n**Grafiğe göre iki grubun kütleleri arasındaki fark hangi haftalar arasında en çok artmıştır?**",
  s=["0 - 2","2 - 4","4 - 6","6 - 8"],sira=True,dogru="6 - 8",
  cel=["Farkın ilk kez ortaya çıktığı aralığı seçer; fark burada 0 kg'dan 1 kg'a çıkar, artış 1 kg'dır.","Fark 1 kg'dan 3 kg'a çıkar; artış 2 kg'dır, 6 - 8. haftalardaki artıştan azdır.","Fark 3 kg'dan 5 kg'a çıkar; 13'ten 18'e 5 kg'lık kütle artışını fark artışıyla karıştırır.",None],
  coz="İki grubun kütle farkı 0. haftada 0 kg, 2. haftada 8 − 7 = 1 kg, 4. haftada 13 − 10 = 3 kg, 6. haftada 18 − 13 = 5 kg, 8. haftada 24 − 16 = 8 kg'dır. Fark sırasıyla 1, 2, 2 ve 3 kg artmıştır. En büyük artış 6 - 8. haftalar arasındadır; bu veri, süt miktarının büyümeyi etkilediğini gösterir.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P03",kurgu="KG14",islev="Öğrenci yavru ile erginin benzeyip benzemediğini yalnız görselden görür.",
  k="Doğa kampına katılan öğrenciler dört hayvanın erginini ve yavrusunu yan yana çizdi. Kamp görevlisi, yavrusu başkalaşım geçirerek ergine dönüşen hayvanların işaretlenmesini istedi.\n\n**Öğrencilerin seçmesi gereken işaretler hangileridir?**",
  s=["Üçgen ve daire","Yıldız ve kare","Yalnız üçgen","Daire ve kare"],
  cel=[None,"Keçi ile güvercinin yavrusunu seçer; bu yavrular erginine benzer, yalnız küçüktür.","Başkalaşımı yalnız böceklere özgü sanır; iribaş da kuyruğunu yitirip bacak geliştirerek kurbağaya dönüşür.","Kuş yavrusunun tüylerinin farklı olmasını başkalaşım sanır."],
  coz="Başkalaşımda yavru erginden çok farklı görünür ve gelişirken vücut yapısı değişir. Üçgenle gösterilen tırtıl kelebeğe, daireyle gösterilen iribaş kurbağaya dönüşür. Oğlak ile güvercin yavrusu ise erginine benzer; büyüyüp gelişirken başkalaşım geçirmez.")

t(tip="deney tasarımı",kalip="bağlam",z="zor",g="P47",kurgu="KG11",islev="Öğrenci kutuların koşullarını yalnız tablodan karşılaştırır.",
  k="Üniversitedeki bir araştırma grubu, ortam sıcaklığının çekirge yavrularının ergin olma süresini etkileyip etkilemediğini sınayacak. Dört kutuya yumurtadan aynı gün çıkmış yirmişer yavru koydular.\n\n**Bu soruyu yanıtlamak için hangi iki kutu karşılaştırılmalıdır?**",
  s=["1 ve 2","1 ve 3","2 ve 4","3 ve 4"],sira=True,dogru="1 ve 2",
  cel=[None,"Bu kutularda sıcaklık aynıdır, yem miktarı farklıdır; karşılaştırma sıcaklığın değil yemin etkisini gösterir.","Bu kutularda sıcaklık aynıdır, yalnız nem değişmiştir; sıcaklıkla ilgili sonuç çıkmaz.","Bu kutularda sıcaklıkla birlikte yem ve nem de farklıdır; sonucun hangisinden kaynaklandığı bilinemez."],
  coz="Adil bir deneyde yalnız etkisi araştırılan koşul değiştirilir. 1. ve 2. kutuda yem 10 g ve nem %50'dir; yalnız sıcaklık 22 °C ile 30 °C olarak farklıdır. Bu yüzden sürede görülecek fark sıcaklığa bağlanabilir. 3. ve 4. kutuda üç koşul birden değiştiği için karşılaştırma adil olmaz.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",kurgu="KG10",
  k="Bilim kulübünde Toprak şu genellemeyi yaptı: \"Yumurtadan çıkan bütün hayvanlar ergin olana kadar başkalaşım geçirir.\" Arkadaşları bu cümleyi örneklerle sınamak istedi.\n\n**Toprak'ın genellemesinin yanlış olduğunu gösteren örnek hangisidir?**",
  s=["Civcivin büyüyerek tavuk olması","Tırtılın değişerek kelebek olması","İribaşın değişerek kurbağa olması","Buzağının büyüyerek inek olması"],
  cel=[None,"Kelebek yumurtadan çıkar ve başkalaşım geçirir; bu örnek genellemeyi çürütmez, ona uyar.","Kurbağa yumurtadan çıkar ve başkalaşım geçirir; genellemeye uyan bir örnektir.","Buzağı başkalaşım geçirmez ama yumurtadan da çıkmaz; genelleme yalnız yumurtadan çıkanlarla ilgilidir."],
  coz="Bir genellemeyi çürütmek için koşulu sağlayan ama sonucu sağlamayan bir örnek gerekir. Civciv yumurtadan çıkar, erginine benzer ve başkalaşım geçirmeden tavuk olur. Kelebek ve kurbağa genellemeye uyar. İnek ise doğurarak çoğaldığı için bu genellemenin konusu değildir.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P04",kurgu="KG6",islev="Öğrenci türlerin kuluçka sürelerini yalnız grafikten okur.",
  k="Bir kuş üretme merkezi, dört türün yavrularının yumurtadan aynı gün çıkmasını istiyor. Görevliler yumurtaları kuluçka makinelerine farklı günlerde koyacak.\n\n**Grafikteki sürelere göre makineye ilk ve son konması gereken yumurtalar hangileridir?**",
  s=["İlk devekuşu, son bıldırcın","İlk bıldırcın, son devekuşu","İlk devekuşu, son tavuk","İlk ördek, son bıldırcın"],
  cel=[None,"Süresi kısa olanın önce konacağını düşünür; o zaman bıldırcınlar devekuşlarından haftalarca önce çıkar.","Tavuğun 21 günlük süresini en kısa sanır; bıldırcın 18 günde çıkar.","Devekuşunun 42 günlük süresini gözden kaçırır; ördeğin süresi 28 gündür."],
  coz="Yavruların aynı gün çıkması için kuluçka süresi en uzun olan yumurta en önce konmalıdır. Grafikte en uzun süre 42 günle devekuşuna, en kısa süre 18 günle bıldırcına aittir. Bu yüzden ilk devekuşu, son bıldırcın yumurtaları konur.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P05",kurgu="KG5",islev="Öğrenci yavruların hangi gelişim aşamasında olduğunu yalnız görselden belirler.",
  k="Kurak geçen bir yazda aynı köydeki iki gölet hızla küçülüyor. Birkaç gün içinde iki gölette de su kalmayacağı tahmin ediliyor.\n\n**Hangi göletteki yavruların yaşama olasılığı daha düşüktür ve bunun nedeni nedir?**",
  s=["1. gölet; yavrular hâlâ suda yaşayan evrededir.","2. gölet; yavruların kuyruğu kısalmaya başlamıştır.","1. gölet; yavruların sayısı öbür gölettekinden fazladır.","2. gölet; yavrular artık yalnız suda soluyabilir."],
  cel=[None,"Kuyruğun kısalması yavrunun zayıfladığını değil, karada yaşayabilen ergine dönüştüğünü gösterir.","Sayının fazla olması yaşama olasılığını düşürmez; belirleyici olan karaya çıkabilecek duruma gelip gelmedikleridir.","Bacakları gelişmiş yavrular akciğerleriyle solur; yalnız suda soluyan yavrular öbür gölettedir."],
  coz="1. göletteki yavrular bacaksız, kuyruklu ve solungaçlıdır; yani iribaş evresindedir ve su bitince yaşayamaz. 2. göletteki yavruların bacakları gelişmiş, kuyrukları kısalmıştır; bunlar karaya çıkabilir. Aynı kuraklık, gelişimin hangi evresinde olduklarına göre yavruları farklı etkiler.")

t(tip="veri yorumlama",kalip="görselli",z="orta",g="P06",kurgu="KG3",islev="Öğrenci evre sürelerini yalnız tablodan alır.",
  k="Böcek evi kuran bir bilim merkezi, üç böceğin yumurtadan ergine kadar geçirdiği evrelerin yaklaşık sürelerini kaydetti.\n\n**Tablodaki sürelere dayanarak hangi sonuca varılabilir?**",
  s=["Üç böcekte de en uzun süren evre larva evresidir.","Üç böcekte de en uzun süren evre pupa evresidir.","Yumurtadan ergine en kısa sürede uğur böceği ulaşır.","Yumurta evresi uzadıkça pupa evresi kısalır."],
  cel=[None,"Pupa evresi hiçbir satırda en büyük değer değildir; örneğin uğur böceğinde 6 gün, larva evresi 14 gündür.","Uğur böceğinin toplamı 24 gündür; karasineğin toplamı 12 gün olduğundan en kısa süre ona aittir.","Yumurta evresi 1, 4 ve 12 gün iken pupa evresi 5, 6 ve 14 gündür; süreler birlikte uzamıştır."],
  coz="Her satırda üç süre karşılaştırılır: karasinekte 6, uğur böceğinde 14, ipek böceğinde 28 günle larva evresi en uzundur. Toplam süreler 12, 24 ve 54 gün olduğundan ergine en çabuk ulaşan karasinektir. Yumurta evresi uzun olan böceklerin pupa evresi de uzundur.")

t(tip="model-benzetme",kalip="görselli",z="kolay",g="P07",kurgu="KG12",islev="Öğrenci hangi makarnanın hangi işaretle gösterildiğini yalnız görselden alır.",
  k="Deniz, kelebeğin yaşam döngüsünü bir tabak üzerinde pirinç ve makarnalarla modelledi. Okların yönü gelişim sırasını gösteriyor.\n\n**Canlının beslenmediği, vücudunun kelebeğe dönüştüğü evre hangi işaretle gösterilmiştir?**",
  s=["Daire","Üçgen","Yıldız","Kare"],
  cel=[None,"Üçgen burgu makarnayı, yani tırtılı gösterir; tırtıl çok beslenir ve büyür.","Yıldız pirinç tanelerini, yani yumurtayı gösterir; kelebeğe dönüşüm yumurtanın içinde olmaz.","Kare kelebek biçimli makarnayı, yani ergini gösterir; dönüşüm tamamlanmıştır, ergin çiçekten beslenir."],
  coz="Oklar izlendiğinde pirinç yumurtayı, burgu makarna tırtılı, dala asılı kabuk makarna pupayı, kelebek makarna ergini temsil eder. Pupa beslenmez; tırtılın vücudu bu evrede kelebeğe dönüşür. Pupa dairenin gösterdiği makarnadır.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P08",kurgu="KG4",islev="Öğrenci kayıtlardaki yanlış satırı yalnız tablodan bulabilir.",
  k="Köy veterinerinin yanında staj yapan Irmak, çiftlikteki hayvanların çoğalma biçimlerini bir deftere geçirdi. Veteriner bir satırda yanlış bilgi olduğunu söyledi.\n\n**Irmak hangi hayvanın satırını düzeltmelidir?**",
  s=["Tavşan","Keçi","Ördek","Hindi"],
  cel=[None,"Keçi doğurarak çoğalır ve yavrusu anne sütüyle beslenir; satırdaki iki bilgi de doğrudur.","Ördek yumurtayla çoğalır; yüzebilmesi çoğalma biçimini değiştirmez, satır doğrudur.","Hindi bir kuştur ve yumurtayla çoğalır; satırda düzeltilecek bilgi yoktur."],
  coz="Tavşan satırında yavrunun ilk besini anne sütü yazılmış, çoğalma biçimi ise yumurtayla diye belirtilmiştir. Yavrusunu sütle besleyen tavşan doğurarak çoğalır. Keçi doğurarak, ördek ve hindi yumurtayla çoğaldığı için öteki satırlar doğrudur.")

t(tip="karar-tercih",kalip="görselli",z="zor",g="P09",kurgu="KG14",islev="Öğrenci izleyeceği soruları ve kutu numaralarını yalnız şemadan alır.",
  k="Doğa müzesindeki bir oyunda ziyaretçiler, seçtikleri hayvan için şemadaki soruları yanıtlayıp bir kutuya ulaşıyor. Umut kartlardan kurbağayı çekti.\n\n**Soruları doğru yanıtlayan Umut kaçıncı kutuya ulaşır?**",
  s=["1","2","3","4"],sira=True,dogru="3",
  cel=["Kurbağanın yavrusunun doğduğunu düşünür; iribaş yumurtadan çıkar.","İribaşın kurbağaya benzediğini düşünür; iribaşın bacağı yoktur, kuyruğu ve solungaçları vardır.",None,"Her başkalaşımda pupa evresi bulunduğunu sanır; kurbağada hareketsiz bir kılıf evresi yoktur."],
  coz="Kurbağa yavrusu yumurtadan çıkar, bu yüzden ilk soruya \"Evet\" denir. İribaş erginden çok farklı görünür; ikinci soruya da \"Evet\" denir. Kurbağa pupa evresi geçirmediği için üçüncü soruya \"Hayır\" denir ve 3. kutuya ulaşılır. 4. kutuya kelebek gibi pupa evresi olan hayvanlar gider.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",kurgu="KG2",
  k="Bir hayvan bakıcısı büyüme ile gelişmeyi ayırt etmek için gözlemlerini yazdı. Büyümeyi boy ve kütledeki artış, gelişmeyi ise yeni yapı ve becerilerin kazanılması olarak tanımladı.\nI. Kuzunun kütlesinin 4 kg'dan 13 kg'a çıkması büyümedir.\nII. İribaşta arka bacakların oluşması gelişmedir.\nIII. Köpek yavrusunun boyunun uzaması gelişmedir.\n\n**Bakıcının tanımlarına göre hangi ifadeler doğrudur?**",
  s=["Yalnız I","I ve II","II ve III","I, II ve III"],sira=True,dogru="I ve II",
  cel=["Bacak oluşumunu da boy artışı gibi düşünür; bacak yeni bir yapıdır, II de doğrudur.",None,"Kütle artışının büyüme olduğunu atlar; boy uzamasını ise gelişme sayar.","Boy uzaması da bir değişim olduğu için III'ü doğru sayar; oysa tanıma göre boydaki artış büyümedir."],
  coz="I doğrudur; kütlenin 4 kg'dan 13 kg'a çıkması ölçülebilir bir artıştır, yani büyümedir. II doğrudur; iribaşta daha önce bulunmayan bir yapı oluşmuştur. III yanlıştır; boyun uzaması bakıcının tanımına göre büyümedir.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P10",kurgu="KG8",islev="Öğrenci makinelerin ayarlarını yalnız tablodan alır.",
  k="Köyünde tavuk yetiştirmek isteyen Meryem, ikinci el dört kuluçka makinesini inceledi. Uzman ona sıcaklığın 37 - 38 °C, nemin %50 - 60 olması ve yumurtaların günde en az 3 kez çevrilmesi gerektiğini söyledi.\n\n**Üç koşulu birden sağlayan makine hangisidir?**",
  s=["K","L","M","N"],sira=True,dogru="K",
  cel=[None,"Sıcaklık ve nem uygundur; ancak yumurtaların hiç çevrilmediğini gözden kaçırır.","Nem ve çevirme uygundur; 41,0 °C ise istenen aralığın üstündedir.","Sıcaklık ve çevirme uygundur; %20 nem istenen aralığın çok altındadır."],
  coz="K makinesinde sıcaklık 37,6 °C, nem %55 ve çevirme günde 4 kezdir; üç koşul da sağlanır. L'de çevirme, M'de sıcaklık, N'de nem uygun değildir. Yumurtadaki yavrunun sağlıklı gelişmesi için koşulların hepsi birlikte gereklidir.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P11",kurgu="KG3",islev="Öğrenci iki larvaya verilen besinin farklı olduğunu yalnız görselden görür.",
  k="Arıcı Hasan Bey, aynı kraliçe arının yumurtladığı birbirine benzer iki yumurtanın gelişimini öğrencilere iki sıra çizimle anlattı. Üst sıradaki yumurtadan kraliçe, alt sıradakinden işçi arı gelişti.\n\n**Çizimlere göre iki arının farklı gelişmesinde etkili olan durum hangisidir?**",
  s=["Larvaların farklı besinle beslenmesi","Yumurtaların farklı büyüklükte olması","Üstteki yumurtanın larva evresini atlaması","Larvaların farklı sayıda bacakla doğması"],
  cel=[None,"İlk çizimlerde iki yumurta aynı büyüklüktedir; fark yumurtada başlamamıştır.","Üst sırada da yumurta ile ergin arasında bir larva görülür; evre atlanmamıştır.","Çizimlerde iki larva da kıvrık ve bacaksızdır; bacak sayısında bir fark yoktur."],
  coz="İki sıranın ilk çizimi aynıdır: petek gözünde birer yumurta vardır. İkinci çizimde bakıcı arı üstteki larvaya beyaz, sütümsü bir besin, alttakine sarı bir besin vermektedir. Yumurtalar benzer olduğu hâlde erginler farklı olduğundan, besinin gelişmeyi etkilediği sonucuna varılır.")

t(tip="hata bulma",kalip="görselli",z="orta",g="P12",kurgu="KG4",islev="Öğrenci çizimlerin sırasını ve işaretlerini yalnız görselden alır.",
  k="Eylül, kurbağanın yaşam döngüsünü anlatan bir afiş hazırladı. Arkadaşı okları izleyince iki çizimin birbirinin yerine konduğunu fark etti.\n\n**Afişin doğru olması için hangi işaretlerin yanındaki çizimler yer değiştirmelidir?**",
  s=["Üçgen ve daire","Yıldız ve üçgen","Daire ve kare","Yıldız ve kare"],
  cel=[None,"Yumurtayı ikinci sıraya koyar; oysa döngü yumurtayla başlar, yıldız doğru yerdedir.","Ergini yumurtaya geri bağlayan yeri bozar; kuyruksuz ergin son basamaktadır ve doğru yerdedir.","Yumurta ile ergini değiştirir; bu iki basamak zaten doğru sıradadır."],
  coz="Yumurtadan önce bacaksız ve uzun kuyruklu iribaş çıkar, sonra bacaklar gelişir ve kuyruk kısalır. Afişte yumurtadan sonra üçgenin yanında bacaklı ve kuyruklu yavru, ardından dairenin yanında bacaksız iribaş çizilmiştir. Bu iki çizim yer değiştirirse sıra doğru olur.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P13",kurgu="KG3",islev="Öğrenci kuyruk ve bacak uzunluklarının haftalara göre değişimini yalnız grafikten okur.",
  k="Bir biyoloji öğrencisi, laboratuvardaki iribaşın kuyruk ve arka bacak uzunluğunu iki haftada bir ölçtü.\n\n**Grafikteki ölçümler aşağıdaki sonuçlardan hangisini destekler?**",
  s=["Arka bacaklar, kuyruk kısalmaya başlamadan önce oluşmaya başlamıştır.","Kuyruk tamamen yok olduktan sonra arka bacaklar oluşmaya başlamıştır.","Arka bacaklar oluşmaya başladığı anda kuyruğun uzaması durmuştur.","Kuyruk ile arka bacak ölçüm süresince aynı miktarda uzamıştır."],
  cel=[None,"Kuyruk 12. haftada sıfıra iner; arka bacak ise 4. haftada 2 mm olarak ölçülmüştür.","Bacağın görüldüğü 4. haftada kuyruk 28 mm'dir ve 6. haftada 30 mm'ye uzamıştır.","Bacak hep uzarken kuyruk 6. haftadan sonra kısalmıştır; değişimler aynı değildir."],
  coz="Arka bacak ilk kez 4. haftada ölçülmüştür. Kuyruk ise 6. haftaya kadar uzamış, 8. haftada 22 mm'ye kısalmıştır. Demek ki bacaklar oluşurken kuyruk henüz kısalmamıştır. Kuyruk 12. haftada yok olduğunda bacak 32 mm'ye ulaşmıştır.")

t(tip="süreç sıralama",kalip="bağlam",z="kolay",kurgu="KG6",
  k="Bahçede yürüyen Yağız, bir dala asılı boş bir kılıf ve hemen yanında kanatları henüz buruşuk, uçamayan bir kelebek gördü.\n\n**Yağız'ın gördüğü kelebek bundan hemen önce hangi evredeydi?**",
  s=["Pupa","Tırtıl","Yumurta","Ergin"],
  cel=[None,"Tırtıl önce kılıfa girer; kılıftan çıkan canlı ise kanatlıdır, arada pupa evresi vardır.","Boş kılıfı yumurta kabuğu sanır; yumurtadan kelebek değil tırtıl çıkar.","Canlının şu anki evresini söyler; soruda bundan önceki evre istenmektedir."],
  coz="Kelebek, dala asılı kılıfın içindeki pupa evresinden çıkar. Kanatlar kılıftan yeni çıktığında buruşuktur, kısa süre sonra açılıp sertleşir. Boş kılıf ve buruşuk kanatlar, pupa evresinin yeni bittiğini gösterir.")

t(tip="deney tasarımı",kalip="görselli",z="orta",g="P14",kurgu="KG11",islev="Öğrenci kutular arasındaki tek farkı yalnız görselden bulur.",
  k="Aylin, bilim fuarı için iki kutuya aynı yaşta tırtıllar yerleştirdi. Her gün tırtılların boyunu ölçüp ortalamasını yazacak.\n\n**Aylin bu düzenekle hangi sorunun yanıtını arayabilir?**",
  s=["Yaprak miktarı tırtılların büyümesini etkiler mi?","Ortam sıcaklığı tırtılların büyümesini etkiler mi?","Tırtıl sayısı kutudaki büyümeyi etkiler mi?","Yaprak türü tırtılların büyümesini etkiler mi?"],
  cel=[None,"İki kutunun altındaki ısıtıcı ve üstündeki lamba aynıdır; sıcaklık değiştirilmemiştir.","İki kutuda da beşer tırtıl vardır; sayı eşit olduğundan etkisi araştırılamaz.","Yapraklar aynı bitkinindir; kutular arasında tür farkı yoktur."],
  coz="Bir düzenekte araştırılan koşul, düzenekler arasında farklı olan koşuldur. İki kutuda tırtıl sayısı, ısıtıcı, lamba ve yaprak türü aynıdır; yalnız yaprak miktarı farklıdır. Ölçülecek sonuç tırtılların boyu olduğundan araştırılan ilişki, besin miktarı ile büyüme arasındadır.")

t(tip="varsayım",kalip="uzun şıklı",z="zor",kurgu="KG5",
  k="Bir kelebek türünün tırtılları yalnız geven bitkisinin yapraklarını yer; erginleri ise birçok çiçekten beslenir. Yol çalışması sırasında bu bölgedeki gevenlerin tamamının sökülmesi planlanıyor, öteki çiçekler ise yerinde kalacak.\n\n**Gevenler sökülürse bu kelebek türü için beklenen sonuç hangisidir?**",
  s=["Yumurtadan çıkan tırtıllar beslenemeyeceği için sonraki yıllarda ergin sayısı azalır.","Erginler çiçeklerden beslenmeyi sürdürdüğü için kelebek sayısında bir değişiklik olmaz.","Tırtıllar besin bulamayınca pupa evresini atlayarak doğrudan ergin olmaya başlar.","Pupalar beslenemeyeceği için yalnız pupa evresindeki canlılar bu durumdan etkilenir."],
  cel=[None,"Yalnız ergin evreyi düşünür; ergin olabilmek için önce tırtıl evresinde beslenmek gerekir.","Evrelerin atlanabileceğini sanır; tırtıl yeterince beslenmeden pupa evresine geçemez.","Pupanın beslendiğini düşünür; pupa beslenmez, yaprakla beslenen evre tırtıldır."],
  coz="Evrelerin besini farklıdır: tırtıl geven yaprağı yer, ergin birçok çiçekten beslenir. Gevenler sökülünce tırtıllar beslenip büyüyemez, pupa evresine geçen canlı sayısı azalır ve ergin sayısı düşer. Erginlerin besin bulması, yaşam döngüsünün tamamlanması için yeterli değildir.")

t(tip="veri yorumlama",kalip="bağlam",z="zor",g="P15",kurgu="KG1",islev="Öğrenci yavruların iki kütlesini yalnız tablodan alır.",
  k="Bir hayvan hastanesi, dört yavrunun doğduğu günkü ve iki aylıkkenki kütlesini karşılaştırıyor. Hekim hem kaç kilogram arttığına hem de kaç katına çıktığına bakıyor.\n\n**Kütlesi en çok artan ve kütlesi en çok katına çıkan yavrular sırasıyla hangileridir?**",
  s=["Keçi - Tavşan","Tavşan - Keçi","Keçi - Köpek","Keçi - Keçi"],
  cel=[None,"İki ölçütün sırasını ters çevirir; en çok kilogram artışı 9 kg ile keçidedir.","Köpeğin 10 katına çıktığını bulur; tavşanın 0,05 kg'dan 1 kg'a, yani 20 katına çıktığını gözden kaçırır.","Farkı en büyük olanın katı da en büyük sanır; keçi 3 kg'dan 12 kg'a, yalnız 4 katına çıkmıştır."],
  coz="Artışlar: tavşan 0,95 kg, kedi 0,8 kg, köpek 3,6 kg, keçi 9 kg; en çok artan keçidir. Katlar: tavşan 1 ÷ 0,05 = 20, kedi 0,9 ÷ 0,1 = 9, köpek 4 ÷ 0,4 = 10, keçi 12 ÷ 3 = 4. En çok katına çıkan tavşandır. Aynı veri, kullanılan ölçüte göre farklı sonuç verir.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P16",kurgu="KG3",islev="Öğrenci her aşamadaki sayıyı yalnız grafikten okur.",
  k="Dalyan'da çalışan gönüllüler, bir yaz boyunca izledikleri deniz kaplumbağası yuvalarındaki sayıları grafiğe aktardı.\nI. Yumurtadan çıkan yavruların tamamı denize ulaşmıştır.\nII. En büyük kayıp, denize ulaşma ile 1 yaş arasında yaşanmıştır.\nIII. Yumurtaların 200 tanesinden yavru çıkmamıştır.\n\n**Grafiğe göre bu ifadelerden hangileri doğrudur?**",
  s=["Yalnız II","I ve III","II ve III","I, II ve III"],sira=True,dogru="II ve III",
  cel=["III'ü gözden kaçırır; 1000 yumurtadan 800 yavru çıkmıştır, 200'ünden çıkmamıştır.","800 yavrudan 500'ünün denize ulaştığını atlar; I yanlıştır.",None,"Çıkan 800 yavrunun hepsinin denize vardığını sanır; grafikte bu sayı 500'dür."],
  coz="Yumurtadan 800 yavru çıkmış, 500'ü denize ulaşmıştır; I yanlıştır. Kayıplar sırasıyla 200, 300 ve 400'dür; en büyük kayıp denize ulaştıktan sonradır, II doğrudur. 1000 − 800 = 200 yumurtadan yavru çıkmamıştır, III doğrudur. Bu kayıplar, bir türün neden çok yumurta bıraktığını anlamaya yardım eder.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P17",kurgu="KG14",islev="Öğrenci hangi hayvanın yavrusunu emzirdiğini, hangisinin yumurtası olduğunu yalnız görselden görür.",
  k="Belgesel izleyen Ada, dört sahneyi defterine çizdi. Hayvanları çoğalma biçimlerine göre iki gruba ayırmak istiyor.\n\n**Ada'nın \"doğurarak çoğalanlar\" grubuna yazması gereken sahneler hangileridir?**",
  s=["1 ve 3","1 ve 2","Yalnız 1","2 ve 4"],
  cel=[None,"Timsahı da bu gruba katar; sahnede timsah yavrusu yumurtadan çıkmaktadır.","Yunusu denizde yaşadığı için balık sayıp dışarıda bırakır; yunus yavrusunu emzirmektedir.","Yuvasında yumurta bulunan timsah ile devekuşunu seçer; bunlar yumurtayla çoğalır."],
  coz="1. sahnede kedi, 3. sahnede yunus yavrusunu emzirmektedir; ikisi de yavrusunu doğurur ve sütle besler. 2. ve 4. sahnelerde yuvada yumurtalar vardır; timsah ve devekuşu yumurtayla çoğalır. Hayvanın suda ya da karada yaşaması çoğalma biçimini tek başına göstermez.")

t(tip="hipotez sınama",kalip="grafikli",z="zor",g="P18",kurgu="KG18",islev="Öğrenci sıcaklık ile süre arasındaki ilişkiyi yalnız grafikten çıkarır.",
  k="Araştırmacılar \"Ortam sıcaklığı arttıkça meyve sineği yumurtadan ergine daha kısa sürede ulaşır.\" hipotezini sınadı. Besin ve ışık bütün gruplarda aynıydı.\n\n**Grafik bu hipotez için nasıl değerlendirilmelidir?**",
  s=["18 - 28 °C arasında destekler; daha yüksek sıcaklıklar için ayrıca deney gerekir.","Tamamen destekler; 45 °C'de sürenin birkaç güne ineceği kesindir.","Çürütür; sıcaklık arttıkça sütunların boyu düzenli olarak kısalmıştır.","Karar verilemez; sıcaklık değişirken besin ve ışık da değiştirilmiştir."],
  cel=[None,"Ölçülmemiş bir sıcaklık için kesin sonuç söyler; grafik 28 °C'den sonrasını göstermez, çok yüksek sıcaklık canlıya zarar verebilir.","Kısalan sütunu ters yorumlar; sütun boyu süreyi gösterir ve kısalması gelişmenin hızlandığını anlatır.","Metindeki bilgiyi ters okur; besin ve ışık bütün gruplarda aynı tutulmuştur."],
  coz="Sıcaklık 18, 21, 25 ve 28 °C olduğunda süre 19, 14, 10 ve 9 gün ölçülmüştür. Sıcaklık arttıkça süre kısaldığı için veriler hipotezi destekler. Ancak sonuç yalnız ölçülen aralık için söylenebilir. 45 °C'de ölçüm yapılmamıştır; bu sıcaklık için kesin konuşulamaz.")

t(tip="karar-tercih",kalip="uzun şıklı",z="orta",kurgu="KG8",
  k="Her bahar yüzlerce kara kurbağası, yumurta bırakacağı gölete ulaşmak için köy yolunu geçiyor ve birçoğu araçların altında kalıyor. Muhtar, hem kurbağaların üremesini sürdürecek hem de yolun kullanılmasını engellemeyecek bir çözüm arıyor.\n\n**Bu iki koşulu birlikte sağlayan öneri hangisidir?**",
  s=["Yolun altına, kurbağaların gölete geçebileceği alçak tüneller yapmak","Yolu bütün yıl boyunca araç trafiğine tamamen kapatmak","Göletin suyunu boşaltarak kurbağaların yola çıkmasını önlemek","Kurbağaları toplayıp gölet bulunmayan bir tepeye taşımak"],
  cel=[None,"Kurbağaları korur ama yolun kullanılmasını engeller; ikinci koşul sağlanmaz.","Yola çıkan kurbağa kalmaz; ancak yumurta bırakacak su da kalmadığından üreme durur.","Yol kazalarını önler; fakat yumurtaların bırakılacağı su bulunmadığı için üreme sürmez."],
  coz="Kurbağalar yumurtalarını suya bırakır ve iribaşlar suda gelişir; bu yüzden gölete ulaşmaları gerekir. Tünel, kurbağaların yola çıkmadan geçmesini sağlar ve araçlar yolu kullanmayı sürdürür. Göletin boşaltılması ya da kurbağaların susuz bir yere taşınması yaşam döngüsünü keser.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P19",kurgu="KG3",islev="Öğrenci yavru büyürken yumurta sarısının küçüldüğünü yalnız görselden görür.",
  k="Bir müze, tavuk yumurtasının içindeki yavrunun üç hafta boyunca gelişimini kesit maketlerle sergiliyor. Ziyaretçi bir çocuk, yavrunun bu sürede ne yediğini merak ediyor.\n\n**Maketlerdeki değişime dayanarak çocuğa hangi yanıt verilebilir?**",
  s=["Yumurta sarısındaki besini kullanır; yavru büyürken sarı azalmıştır.","Tavuğun getirdiği yemi yer; kabuk yavrunun gagasıyla açılmıştır.","Hiç besin kullanmaz; yavru yumurtanın içinde büyümemiştir.","Kabuğun kendisini yer; kabuk son makette tamamen yok olmuştur."],
  cel=[None,"Yumurtadan çıktıktan sonraki beslenmeyi düşünür; maketlerde kabuk kapalıdır, dışarıdan yem giremez.","Yavrunun küçük bir oluşumdan kabuğu dolduran civcive dönüştüğünü gözden kaçırır.","Son makette de kabuk durmaktadır; küçülen bölüm kabuk değil sarıdır."],
  coz="İlk makette sarı çok büyük, yavru çok küçüktür. İkinci makette yavru büyümüş, sarı küçülmüştür; son makette yavru kabuğu doldurmuş, sarıdan çok az kalmıştır. Yavru büyüdükçe sarının azalması, büyümek için gereken besinin sarıdan karşılandığını düşündürür.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P20",kurgu="KG7",islev="Öğrenci hayvanların özelliklerini yalnız tablodaki işaretlerden alır.",
  k="Doğa dergisinin bulmaca sayfasında adları gizlenen dört hayvanın bazı özellikleri işaretlenmiş. Bulmacayı çözen Ege önce L ve M'yi bulmak istiyor.\n\n**Tabloya göre L ve M hangi hayvanlar olabilir?**",
  s=["L: kelebek, M: kurbağa","L: kurbağa, M: kelebek","L: tavuk, M: kurbağa","L: kelebek, M: kedi"],
  cel=[None,"Pupa evresinin kurbağada olduğunu sanır; pupa evresi geçiren kelebektir.","Civcivin tavuğa benzediğini unutur; L'nin yavrusu erginine benzememektedir.","M'nin yumurtadan çıktığını atlar; kedi doğurarak çoğalır ve yavrusu erginine benzer."],
  coz="L yumurtadan çıkar, yavrusu erginine benzemez ve pupa evresi geçirir; bu özellikler kelebeğe uyar. M de yumurtadan çıkar ve yavrusu erginine benzemez, ancak pupa evresi yoktur; bu özellikler kurbağaya uyar. K tavuğu, N ise doğurarak çoğalan bir hayvanı gösterebilir.")

t(tip="olumsuz kök",kalip="görselli",z="kolay",g="P21",kurgu="KG2",islev="Öğrenci kedinin değişen ve aynı kalan özelliklerini yalnız görselden karşılaştırır.",
  k="Veteriner kliniğinin duvarında, aynı kedinin üç farklı yaştaki çizimi asılıdır. Bekleyen çocuklar kedinin neyinin değiştiğini bulmaya çalışıyor.\n\n**Çizimlere göre kedi büyüyüp gelişirken hangi özelliği <u>değişmemiştir</u>?**",
  s=["Dört bacaklı ve kuyruklu oluşu","Vücudunun büyüklüğü","Gözlerinin açık olup olmaması","Ayakta durabilmesi"],
  cel=[None,"İlk çizimdeki yavru çok küçük, son çizimdeki kedi büyüktür; büyüklük değişmiştir.","Yeni doğan yavrunun gözleri kapalı, iki aylık yavrununki açıktır; bu özellik değişmiştir.","Yeni doğan yavru karnının üzerinde yatar, iki aylık yavru ayaktadır; bu beceri sonradan kazanılmıştır."],
  coz="Üç çizimde de kedinin dört bacağı ve kuyruğu vardır; bu özellik aynı kalmıştır. Büyüklük artmış, gözler açılmış ve yavru ayakta durmaya başlamıştır. Kedi yavrusu erginine benzediği için gelişirken başkalaşım geçirmez.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P22",kurgu="KG3",islev="Öğrenci yeni canlının ana canlının vücudundan geliştiğini yalnız görselden görür.",
  k="Tatlı suda yaşayan bir hidrayı mikroskopla izleyen Bora, üç ayrı günde gördüklerini çizdi. Kapta yalnız bir hidra vardı.\n\n**Bora'nın çizimlerine göre bu hidranın üremesi için ne söylenebilir?**",
  s=["Tek canlıdan, vücudunda oluşan çıkıntıyla yeni bir hidra gelişmiştir.","İki hidranın üreme hücrelerinin birleşmesiyle yavru oluşmuştur.","Hidra ortadan ikiye ayrılmış ve iki eşit parça oluşturmuştur.","Hidra yumurta bırakmış ve yavru bu yumurtadan çıkmıştır."],
  cel=[None,"Bütün hayvanların eşeyli ürediğini sanır; kapta ve çizimlerde tek bir ana canlı vardır.","Çıkıntının büyüyüp ayrılmasını ikiye bölünme sanır; ana hidranın boyu değişmemiştir.","Çizimlerin hiçbirinde yumurta yoktur; yeni canlı vücuttaki çıkıntıdan gelişmiştir."],
  coz="İlk çizimde hidranın yanında küçük bir çıkıntı vardır. Çıkıntı büyümüş, kolları oluşmuş ve son çizimde ayrılarak ayrı bir hidra olmuştur. Tek ana canlı bulunduğu için bu, eşeysiz bir üremedir. Hayvanların çoğu eşeyli ürer; hidra eşeysiz de üreyebilen hayvanlara örnektir.")

t(tip="model-benzetme",kalip="bağlam",z="zor",kurgu="KG12",
  k="Selim, pupa evresini vitrinine \"Tadilat nedeniyle kapalıyız\" yazan bir dükkâna benzetti. Dükkânda dışarıdan gelen ustalar, dışarıdan getirilen malzemelerle içeriyi yeniliyor.\n\n**Bu benzetme pupa evresinin hangi yönünü doğru <u>anlatmaz</u>?**",
  s=["Değişimin canlının kendi vücudunda, kendi yapılarıyla gerçekleşmesini","Bu süre boyunca canlının dışarıdan bakıldığında durgun görünmesini","Evre bittiğinde canlının öncekinden farklı bir görünüşle ortaya çıkmasını","Değişim tamamlanana kadar canlının bir kılıfın içinde kalmasını"],
  cel=[None,"Kapalı dükkânda da dışarıdan hareket görülmez; benzetme bu yönü doğru anlatır.","Tadilattan sonra dükkân yenilenmiş olarak açılır; bu yön pupaya uygundur.","Dükkânın kapalı kalması kılıfın içinde kalmaya benzer; bu yön doğru anlatılmıştır."],
  coz="Benzetmede değişimi dışarıdan gelen ustalar ve malzemeler yapar. Pupada ise dışarıdan biri ya da yeni bir besin gelmez; tırtılın vücudu kendi içinde değişerek kelebeğe dönüşür. Durgun görünme, kapalı kalma ve değişmiş olarak çıkma yönleri ise benzetmeyle uyumludur.")

t(tip="karşılaştırma",kalip="grafikli",z="zor",g="P23",kurgu="KG7",islev="Öğrenci boyun zamanla nasıl değiştiğini yalnız grafiklerin biçiminden okur.",
  k="Çekirge yavrusunun sert dış örtüsü esnemez. Yavru yalnız örtüsünü değiştirdiğinde birden uzar, bir sonraki değişime kadar boyu aynı kalır.\n\n**Bu bilgiyi gösteren boy - zaman grafiği hangisidir?**",
  s=["K","L","M","N"],sira=True,dogru="L",
  cel=["Boyun her an eşit miktarda arttığını düşünür; örtü esnemediği için sürekli uzama olmaz.",None,"Boyun önce hızlı, sonra yavaş ama kesintisiz arttığını gösterir; aynı kalan bölümler yoktur.","Basamakları doğru bulur ama yönü ters okur; bu grafikte boy zamanla kısalmaktadır."],
  coz="Boyun aynı kaldığı süreler grafikte yatay çizgiyle, birden uzama ise dik çizgiyle gösterilir. Yatay ve yukarı dik çizgilerin art arda geldiği grafik L'dir. K ve M'de uzama hiç durmaz, N'de ise boy basamak basamak azalır.")

t(tip="deney tasarımı",kalip="bağlam",z="orta",kurgu="KG9",
  k="Tavuk yetiştiren Kemal Usta, günlük aydınlık süresinin yumurta sayısını etkilediğini düşünüyor. Aynı ırktan ve aynı yaşta yirmişer tavuğu iki kümese ayırdı. İlk kümesi 10 saat, ikincisini 15 saat aydınlattı.\n\n**Güvenilir bir sonuç için Kemal Usta iki kümeste neyi aynı tutmalıdır?**",
  s=["Verilen yemin türünü ve miktarını","Günlük aydınlık süresini","Toplanan yumurtaların sayısını","Yalnız kümeslerin duvar rengini"],
  cel=[None,"Etkisi araştırılan koşulu eşitler; aydınlık süresi aynı olursa karşılaştırılacak fark kalmaz.","Ölçülecek sonucu sabit tutmaya çalışır; yumurta sayısı deneyin sonunda sayılacak değerdir.","Sonucu etkilemesi beklenen yemi serbest bırakıp tek başına yeterli olmayan bir özelliği seçer."],
  coz="Deneyde değiştirilen koşul aydınlık süresi, ölçülen sonuç yumurta sayısıdır. Yem de yumurta sayısını etkileyebileceği için iki kümeste aynı olmalıdır. Yem farklı verilirse, sayıdaki değişimin ışıktan mı yemden mi kaynaklandığı anlaşılamaz.")

t(tip="hata bulma",kalip="görselli",z="kolay",g="P24",kurgu="KG4",islev="Öğrenci hatalı gözlem notunu yalnız tablodan bulur.",
  k="Rüya, okul bahçesinde uğur böceklerini haftalarca izleyip dört not yazdı. Öğretmeni notlardan birinin gözleme değil tahmine dayandığını anladı.\n\n**Öğretmenin hatalı bulduğu not hangisidir?**",
  s=["1. not","2. not","3. not","4. not"],sira=True,dogru="3. not",
  cel=["Yumurtaların yaprağın altında olmasını hatalı sanır; uğur böceği yumurtalarını yaprakların altına bırakır.","Larvanın beslenmediğini düşünür; uğur böceğinin larvası yaprak bitiyle beslenir.",None,"Yalnız larvanın avlandığını sanır; ergin uğur böceği de yaprak biti yer."],
  coz="Pupa evresindeki canlı bir yere tutunur, gezinmez ve beslenmez; bu evrede larva ergine dönüşür. 3. notta pupaların gezinerek yaprak biti yediği yazılıdır, bu görülmüş olamaz. Larva ve ergin ise yaprak bitiyle beslenir, öteki notlar doğrudur.")

t(tip="neden-sonuç",kalip="bağlam",z="zor",kurgu="KG17",
  k="Bir ormanda izlenen olaylar zinciri şöyledir: İlkbahar çok soğuk geçti. → Meşe yaprakları geç açıldı. → ( … ) → Baştankara kuşları yuvadaki yavrularına yeterli besin getiremedi. Baştankaralar yavrularını tırtıllarla besler.\n\n**Zincirin boş bırakılan halkasına hangi olay gelmelidir?**",
  s=["Yaprakla beslenen tırtılların sayısı azaldı.","Baştankaralar yumurta bırakmaktan vazgeçti.","Ergin kelebekler daha çok çiçek buldu.","Tırtıllar yaprak yemeden pupa evresine geçti."],
  cel=[None,"Zincirin sonunda yuvada yavrular vardır; demek ki yumurtalar bırakılmış ve yavrular çıkmıştır.","Soğuk ilkbaharla uyuşmaz ve yavruların besinsiz kalmasını açıklamaz.","Tırtılın beslenmeden pupa olabileceğini sanır; tırtıl önce yaprak yiyerek büyümek zorundadır."],
  coz="Yaprakların geç açılması, yaprak yiyen tırtılları besinsiz bırakır ve sayılarını azaltır. Tırtıl azalınca yavrularını tırtılla besleyen baştankaralar yeterli besin bulamaz. Eksik halka, yaprak ile kuş arasındaki bu bağı kuran olaydır.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P25",kurgu="KG15",islev="Öğrenci yumurtaların bulunduğu ortamı ve özelliklerini yalnız görselden alır.",
  k="Doğa yürüyüşünde dört ayrı yerde yumurta bulan öğrenciler, yumurtalara dokunmadan fotoğraf çekti. Rehber, bu yumurtaların kurbağa, kuş, deniz kaplumbağası ve kelebeğe ait olduğunu söyledi.\n\n**Çıkacak yavruların erginine hiç benzemeyeceği yumurtalar hangi işaretlerle gösterilmiştir?**",
  s=["Yıldız ve kare","Yıldız ve daire","Üçgen ve daire","Üçgen ve kare"],
  cel=[None,"Kumdaki yumurtaları da seçer; deniz kaplumbağası yavrusu erginin küçük bir benzeridir.","Kuş ile kaplumbağayı seçer; ikisinin yavrusu da başkalaşım geçirmez.","Yuvadaki yumurtaları da seçer; kuş yavrusu gagası, kanatları ve bacaklarıyla erginine benzer."],
  coz="Su içindeki jölemsi yumurtalar kurbağaya aittir ve iribaş çıkar. Yaprağın altındaki küçük yumurtalar kelebeğe aittir ve tırtıl çıkar. İribaş ve tırtıl erginine benzemez, başkalaşım geçirir. Ağaçtaki yuvadan kuş, kumdan deniz kaplumbağası yavrusu çıkar; bunlar erginine benzer.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P26",kurgu="KG13",islev="Öğrenci sıcaklıklara göre çıkan yavru sayılarını yalnız grafikten okur.",
  k="Alabalık çiftliğinde her havuza 100 yumurta kondu ve havuzların suyu farklı sıcaklıklarda tutuldu. Çiftlik sahibi her 100 yumurtadan en az 90 yavru çıkmasını istiyor.\n\n**Grafikteki ölçümlere göre su hangi sıcaklık aralığında tutulmalıdır?**",
  s=["4 - 6 °C","6 - 8 °C","8 - 10 °C","12 - 14 °C"],sira=True,dogru="8 - 10 °C",
  cel=["Suyun soğuk olmasını yeterli sayar; bu sıcaklıklarda 72 ve 83 yavru çıkmıştır.","Aralığın yalnız bir ucunun koşulu sağladığını gözden kaçırır; 6 °C'de 83 yavru çıkmıştır.",None,"Sıcaklık arttıkça yavru sayısının hep artacağını sanır; 12 °C'de 81, 14 °C'de 58 yavru çıkmıştır."],
  coz="Grafikte en az 90 değerine ulaşan noktalar 8 °C'de 92 ve 10 °C'de 94 yavrudur. Sıcaklık 10 °C'nin üstüne çıkınca sayı düşmüştür. Bu veriler, sıcaklığın hayvanların gelişmesini etkilediğini ve uygun bir aralığın bulunduğunu gösterir.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P27",kurgu="KG3",islev="Öğrenci yavrunun iki dönemdeki büyüklüğünü ve beslenme biçimini yalnız görselden görür.",
  k="Avustralya'daki bir hayvan parkında bakıcı, kanguru yavrusunun kesedeki iki farklı dönemini kesit çizimlerle anlatıyor.\n\n**Çizimlerden kanguru yavrusunun gelişimiyle ilgili hangi sonuç çıkarılabilir?**",
  s=["Çok küçük doğar; büyümesini kesede süt emerek sürdürür.","Yumurtadan çıkar; kese yumurtayı sıcak tutmak içindir.","Doğduğunda annesi gibi ot yer; süt emmeden büyür.","Kesede başkalaşım geçirir; tüyleri çıkınca pupadan ayrılır."],
  cel=[None,"Kesenin görevini kuluçkayla karıştırır; ilk çizimde yumurta değil memeye tutunmuş bir yavru vardır.","İkinci çizimdeki ot yemeyi doğum anına taşır; yeni doğan yavru memeye tutunmuştur.","Tüylenmeyi başkalaşım sanır; yavru büyür ve gelişir, hareketsiz bir kılıf evresi geçirmez."],
  coz="İlk çizimde yavru annesine göre çok küçük ve tüysüzdür, kesedeki memeye tutunmuştur. Aylar sonra tüylenmiş, büyümüş ve ot yemeye başlamıştır. Kanguru doğurarak çoğalır; yavru, büyüme ve gelişmesinin önemli bir bölümünü kesede sürdürür.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",g="P28",kurgu="KG3",islev="Öğrenci gebelik sürelerini ve yavru sayılarını yalnız tablodan alır.",
  k="Hayvanat bahçesinin eğitim görevlisi, doğurarak çoğalan dört hayvanın verilerini bir panoda topladı.\nI. Gebelik süresi en uzun olan hayvan bir doğumda en çok yavruyu dünyaya getirir.\nII. Filin gebelik süresi, ineğin gebelik süresinin iki katından uzundur.\nIII. Bir doğumda ikiden çok yavrusu olan hayvanların gebeliği 70 günden kısa sürer.\n\n**Panodaki verilere göre hangi ifadeler doğrudur?**",
  s=["Yalnız III","I ve II","II ve III","I, II ve III"],sira=True,dogru="II ve III",
  cel=["II'yi hesaplamadan eler; ineğin süresinin iki katı 560 gündür, fil 660 gün gebe kalır.","Uzun gebeliğin çok yavru demek olduğunu düşünür; fil bir doğumda 1 yavru doğurur.",None,"I'i de doğru sayar; en çok yavruyu, gebeliği en kısa süren fare doğurur."],
  coz="Gebeliği en uzun süren fil 1 yavru, en kısa süren fare 8 yavru doğurur; I yanlıştır. 2 × 280 = 560 ve 660 > 560 olduğundan II doğrudur. İkiden çok yavrusu olan fare 20, kedi 65 gün gebe kalır; ikisi de 70 günden kısadır, III doğrudur.")

t(tip="görüş değerlendirme",kalip="bağlam",z="kolay",kurgu="KG18",
  k="Bahçede tırtıl gören dört kardeş konuşuyor.\nMert: Bu tırtıl büyüyünce daha uzun bir tırtıl olur ve hep öyle kalır.\nSude: Bu tırtıl bir kelebeğin yavrusudur, ileride kanatlanacaktır.\nKaan: Bu tırtılın kanatları şimdiden vardır ama göremiyoruz.\nNaz: Bu tırtıl yumurta bırakınca kelebek olur.\n\n**Hangi kardeşin düşüncesi kelebeğin yaşam döngüsüne uygundur?**",
  s=["Sude","Mert","Kaan","Naz"],
  cel=[None,"Yavrunun yalnız boyca büyüdüğünü sanır; tırtıl pupa evresinden sonra kelebeğe dönüşür.","Tırtılın dışarıdan görünen kanatları yoktur; kanatlı kelebek pupa evresinin sonunda ortaya çıkar.","Yumurtayı tırtılın bıraktığını düşünür; yumurtayı ergin kelebek bırakır."],
  coz="Kelebeğin yumurtasından tırtıl çıkar. Tırtıl beslenip büyür, pupa evresine girer ve kanatlı ergin olarak çıkar. Yani tırtıl ayrı bir hayvan değil, kelebeğin yavru evresidir. Yumurta bırakan evre ise ergindir.")

t(tip="deney tasarımı",kalip="bağlam",z="kolay",kurgu="KG9",
  k="Mahalledeki yavru köpeğe bakan Barış, yavrunun düzenli olarak büyüyüp büyümediğini iki ay boyunca izlemek istiyor.\n\n**Barış'ın amacına en uygun veri toplama yolu hangisidir?**",
  s=["Yavruyu her hafta aynı tartıyla tartıp sonucu yazmak","Yavrunun her gün kaç kez havladığını sayıp yazmak","Yavruyu yalnız ilk gün tartıp sonucu yazmak","Her hafta mahalledeki başka bir yavruyu tartıp yazmak"],
  cel=[None,"Büyümeyle ilgisi olmayan bir davranışı sayar; havlama sayısı kütle ya da boy artışını göstermez.","Tek ölçümle değişimi görmeye çalışır; büyümeyi anlamak için ölçümler karşılaştırılmalıdır.","Farklı yavruların verisini karıştırır; aynı canlının değişimi izlenmiş olmaz."],
  coz="Büyüme boy ve kütledeki artışla anlaşılır. Aynı yavruyu aynı tartıyla, eşit aralıklarla ölçmek sonuçların karşılaştırılmasını sağlar. Tek ölçüm ya da farklı yavruların ölçümü, bu yavrunun büyüyüp büyümediğini göstermez.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P29",kurgu="KG1",islev="Öğrenci iki böceğin yavrusu ile erginini yalnız görselden karşılaştırır.",
  k="Böcek sergisini gezen Zehra, iki böceğin yavrusunu ve erginini gösteren levhayı inceliyor. Levhada aradaki evreler gösterilmemiş.\n\n**Zehra levhaya bakarak hangi karşılaştırmayı yapabilir?**",
  s=["Çekirge yavrusu erginine kanatları dışında benzer, tırtıl ise erginine benzemez.","Çekirge yavrusu erginine benzemez, tırtıl ise erginin kanatsız bir benzeridir.","İki böceğin yavrusu da erginine benzer, yalnız boyları daha kısadır.","İki böceğin yavrusu da kanatlıdır, kanatlar ergin olunca yok olur."],
  cel=[None,"İki böceği birbiriyle karıştırır; vücut biçimi ergininki gibi olan çekirge yavrusudur.","Tırtılın kelebekten yalnız boyca farklı olduğunu sanır; vücut biçimi ve bacakları da farklıdır.","Kanatların yönünü ters düşünür; levhada yavruların ikisi de kanatsız, erginlerin ikisi de kanatlıdır."],
  coz="Çekirge yavrusunda erginin uzun sıçrama bacakları ve vücut biçimi görülür, yalnız kanatları yoktur. Tırtılın yumuşak ve uzun vücudu ise kanatlı kelebeğe hiç benzemez. İki böcekte de ergin kanatlıdır; ama yavru ile ergin arasındaki benzerlik farklıdır.")

t(tip="karar-tercih",kalip="bağlam",z="zor",kurgu="KG15",
  k="Bir çiftçi, lahanalarına zarar veren böceği ilaçsız azaltmak istiyor. Böceğin tırtılları yazın yaprak yer, pupaları kışı toprağın hemen altında geçirir, erginleri ilkbaharda çıkıp yumurtalarını yaprağa bırakır.\n\n**Kışın toprağı kazıp havalandırmak böceğin hangi evresini doğrudan azaltır?**",
  s=["Pupa","Tırtıl","Ergin","Yumurta"],
  cel=[None,"Ürüne zarar veren evreyi seçer; tırtıllar kışın değil yazın yaprakların üzerindedir.","Erginler ilkbaharda ortaya çıkar; kışın toprakta ergin bulunmaz.","Yumurtalar toprağa değil yaprağa ve ilkbaharda bırakılır."],
  coz="Metne göre kışın toprağın altında bulunan evre pupadır. Toprak kazılınca pupalar yüzeye çıkar, soğuktan ya da kuşlardan zarar görür. Pupa azalınca ilkbaharda çıkan ergin, bırakılan yumurta ve yazın yaprak yiyen tırtıl da azalır.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P30",kurgu="KG3",islev="Öğrenci her evrenin süresini yalnız grafikten okur.",
  k="Köyde yazın birkaç hafta boyunca ağustos böceklerinin sesi duyuluyor, sonra ses kesiliyor. Defne, bu böceklerin yılın kalanında nerede olduğunu araştırıp bir evre çizelgesi hazırladı.\n\n**Çizelge ağustos böceğinin yaşamıyla ilgili neyi gösterir?**",
  s=["Yaşamının çoğunu toprak altında yavru olarak geçirir.","Yaşamının çoğunu ağaçlarda ergin olarak geçirir.","Yumurta evresi ile yavru evresi eşit sürer.","Yavru evresi ergin evresinden daha kısa sürer."],
  cel=[None,"Sesini duyduğumuz evreyi en uzun evre sanır; ergin evre çizelgede yalnız 2 aydır.","Yumurta evresi 2 ay, yavru evresi 48 aydır; süreler eşit değildir.","Çubukların uzunluğunu ters okur; yavru evresi 48 ay, ergin evre 2 aydır."],
  coz="Çizelgede yavru evresi 2. aydan 50. aya kadar, yani 48 ay sürer. Yumurta ve ergin evreleri ise ikişer aydır. Sesi duyulan böcekler erginlerdir; ses kesildiğinde türün yavruları toprak altında gelişmeyi sürdürür.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P31",kurgu="KG15",islev="Öğrenci yavru bakımı yapılıp yapılmadığını yalnız görselden görür.",
  k="Su ürünleri mühendisi Aslı, bir sazanın yüz binlerce yumurta bıraktığını, aynı göldeki bir kuşun ise üç yumurta bıraktığını kaydetti. İki türün de sayısı yıllardır pek değişmiyor.\n\n**Çizimlere göre sazanın çok sayıda yumurta bırakmasının türü için yararı nedir?**",
  s=["Korunmayan yumurtaların çoğu yok olsa da birkaçının ergin olma olasılığı artar.","Çok sayıda yumurta olduğu için bütün yavrular ergin olana kadar yaşar.","Ergin sazan, yavrularının hepsini aynı anda besleyebilir.","Yumurta sayısı arttıkça her yumurta daha hızlı gelişir."],
  cel=[None,"Bütün yavrular yaşasaydı sazan sayısı hızla artardı; oysa sayı değişmiyor ve yumurtaların bir bölümü yeniyor.","Çizimde ergin sazan yumurtalardan uzaklaşmaktadır; yavrularını besleyen canlı kuştur.","Sayı ile gelişme hızı arasında bağ kurar; çizimlerde ve verilerde bunu gösteren bir bilgi yoktur."],
  coz="Kuş çiziminde ana ve baba üç yavruyu besleyip korumaktadır; az yavrunun yaşama olasılığı yüksektir. Sazan çiziminde yumurtalar yalnız bırakılmış, bir bölümü başka balıklarca yenmektedir. Çok yumurta bırakılması, kayıplara karşın birkaç yavrunun ergin olmasını sağlar ve tür devam eder.")

t(tip="D-Y değerlendirme",kalip="görselli",z="orta",g="P32",kurgu="KG18",islev="Öğrenci ifadeleri ve harfleri yalnız tablodan alır.",
  k="Okuldaki kaçış oyununda kapının şifresi, tabloda doğru olan ifadelerin harflerinin yukarıdan aşağıya okunmasıyla bulunuyor.\n\n**Oyuncuların kapıyı açmak için söylemesi gereken şifre hangisidir?**",
  s=["KAZ","KIZ","AZ","KAR"],
  cel=[None,"Tırtıl ile ilgili doğru ifadeyi eler, civcivin pupa evresi geçirdiğini sanıp I harfini alır.","Yarasa uçtuğu için yumurtayla çoğaldığını sanır ve K harfini almaz.","İribaşın suda yaşadığını atlar, kedinin başkalaşım geçirdiğini sanıp R harfini alır."],
  coz="K doğrudur; yarasa uçabilir ama yavrusunu doğurur ve emzirir. A doğrudur; tırtıl kelebeğin yavrusudur. Z doğrudur; iribaş suda yaşar. I yanlıştır, çünkü civciv pupa evresi geçirmez. R yanlıştır, çünkü kedi yavrusu erginine benzer ve başkalaşım geçirmez. Şifre KAZ olur.")

t(tip="süreç sıralama",kalip="görselli",z="zor",g="P33",kurgu="KG17",islev="Öğrenci dört dönemin görünüşünü ve yavrunun ergine benzediğini yalnız görselden alır.",
  k="Akdeniz kıyısındaki bir müze, deniz kaplumbağasının yaşamını anlatan dört resmi yan yana asmış; ancak resimlerin sırası karışmış.\n\n**Resimlerin yumurtadan başlayan doğru sırası ve kaplumbağanın başkalaşım geçirip geçirmediği hangisinde doğrudur?**",
  s=["M - K - N - L; başkalaşım geçirmez.","M - K - N - L; başkalaşım geçirir.","K - M - N - L; başkalaşım geçirmez.","M - N - K - L; başkalaşım geçirir."],
  cel=[None,"Sırayı doğru bulur ama yumurtadan çıkmayı başkalaşım sayar; yavru erginin küçük bir benzeridir.","Denize yürüyen yavruları yumurtadan önceye koyar; yavrular kumdaki yumurtalardan çıkar.","Genç kaplumbağayı sahildeki yeni çıkmış yavrulardan önceye koyar; ayrıca başkalaşım geçirdiğini düşünür."],
  coz="Yumurtalar kumdaki çukurdadır (M). Çıkan yavrular denize yürür (K), denizde büyüyüp genç kaplumbağa olur (N) ve ergin hâle gelir (L). Yavruda da kabuk ve yüzgeç biçimli bacaklar bulunur. Yavru erginine benzediği için bu süreçte başkalaşım yoktur.")

t(tip="karar-tercih",kalip="bağlam",z="orta",kurgu="KG8",
  k="Gül bahçesini yaprak bitleri saran Nermin Hanım, uğur böceği satın alacak. Satıcı üç paket gösteriyor: yumurta, larva ve pupa. Uğur böceğinin larvası ve ergini yaprak bitiyle beslenir. Nermin Hanım, bitlerin paket açılır açılmaz azalmaya başlamasını istiyor.\n\n**Nermin Hanım hangi paketi seçmelidir ve seçiminin gerekçesi ne olmalıdır?**",
  s=["Larva; çünkü bu evrede canlı beslenir.","Pupa; çünkü ergin olmaya en yakın evredir.","Yumurta; çünkü içinden çok sayıda canlı çıkar.","Pupa; çünkü bu evrede canlı en çok beslenir."],
  cel=[None,"Pupadan ergin çıkana kadar günler geçer; pupa bu sürede yaprak biti yemez.","Yumurtadaki canlı yaprak biti yiyemez; önce larvanın çıkması beklenir.","Pupanın beslendiğini sanır; pupa hareketsizdir ve beslenmez."],
  coz="İstenen etki hemen başlamalıdır; bu yüzden paketteki canlı o anda besleniyor olmalıdır. Yumurta ve pupa beslenmez. Larva ise yaprak bitiyle beslenip büyüdüğünden etkisi hemen görülür. Ergin de yaprak biti yer ama paketlerde ergin yoktur.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",kurgu="KG11",
  k="Ada, sıcaklığın un kurdu larvalarının pupa olma süresini etkileyip etkilemediğini araştıracak. Üç kutuyu 18 °C, 24 °C ve 30 °C'de tutacak. Deney planına şunları yazdı:\nI. Her kutuya aynı yaşta ve eşit sayıda larva koyacağım.\nII. Sıcak kutudaki larvalara daha çok yem vereceğim.\nIII. Her kutudaki larvaları her gün aynı saatte sayıp yazacağım.\n\n**Planın hangi maddeleri adil bir karşılaştırma yapılmasını sağlar?**",
  s=["Yalnız I","I ve II","I ve III","II ve III"],sira=True,dogru="I ve III",
  cel=["Ölçümün her kutuda aynı biçimde yapılmasının önemini gözden kaçırır; III de gereklidir.","Yemi değiştirmenin sonucu etkilemeyeceğini sanır; o zaman sıcaklık ve yem birlikte değişmiş olur.",None,"Başlangıçta yaşları ve sayıları eşit olmayan larvaların karşılaştırılamayacağını atlar."],
  coz="Araştırılan koşul yalnız sıcaklıktır; öteki koşullar aynı tutulmalıdır. I. madde larvaların başlangıç durumunu, III. madde ölçüm biçimini eşitler. II. maddede sıcaklıkla birlikte yem miktarı da değiştiği için sonucun hangisinden kaynaklandığı anlaşılamaz.")

t(tip="olumsuz kök",kalip="uzun şıklı",z="orta",kurgu="KG2",
  k="Köpek yavrusu sahiplenen bir aile, yavrudaki değişimleri bir ay boyunca not etti. Notların bir bölümü yavrunun yeni bir yapı ya da beceri kazandığını, yani geliştiğini gösteriyor.\n\n**Hangi not yavrunun geliştiğini değil, yalnız büyüdüğünü gösterir?**",
  s=["Bir ay önce 2 kg olan yavru, bu hafta 3 kg ölçüldü.","Doğduğunda kapalı olan gözleri ikinci haftanın sonunda açıldı.","Önce sürünen yavru, üçüncü haftadan sonra yürümeye başladı.","Dişleri çıkan yavru, sütün yanında kuru mama yemeye başladı."],
  cel=[None,"Gözlerin açılmasıyla yavru görme becerisi kazanır; bu bir gelişmedir.","Yürüme sonradan kazanılan bir beceridir; not gelişmeyi gösterir.","Diş çıkması yeni bir yapının oluşmasıdır; not gelişmeyi gösterir."],
  coz="Büyüme, boy ve kütledeki artıştır; kütlenin 2 kg'dan 3 kg'a çıkması buna örnektir. Gözlerin açılması, yürümeye başlama ve diş çıkması ise yeni yapı ve becerilerin kazanıldığını, yani gelişmeyi gösterir. Büyüme ve gelişme yavruda birlikte ilerler.")

t(tip="karar-tercih",kalip="bağlam",z="kolay",kurgu="KG15",
  k="Parkta tek başına oturan bir yaban tavşanı yavrusu bulan çocuklar, park görevlisini aradı. Görevli, anne tavşanın yavruyu tehlikeden korumak için ondan uzak durduğunu ve günde yalnız birkaç kez emzirmeye geldiğini anlattı.\n\n**Çocukların yavrunun sağlıklı gelişmesi için yapması gereken nedir?**",
  s=["Yavruya dokunmadan oradan uzaklaşmak","Yavruyu eve götürüp inek sütüyle beslemek","Yavruyu daha güvenli buldukları bir yere taşımak","Annesi gelene kadar yavrunun başında beklemek"],
  cel=[None,"Yavruyu terk edilmiş sanır; annesi onu kendi sütüyle beslemeye gelecektir.","Yeri değişen yavruyu annesinin bulamayabileceğini düşünmez.","Yanında insan varken annenin yaklaşmayacağını hesaba katmaz."],
  coz="Görevlinin açıklamasına göre yavru terk edilmemiştir; annesi günde birkaç kez gelip emzirir. Yavrunun gelişmesi için anne sütüne gereksinimi vardır. Çocuklar uzaklaşırsa anne yavrusuna rahatça dönebilir.")

t(tip="öncüllü çıkarım",kalip="uzun şıklı",z="kolay",kurgu="KG14",
  k="Bir ansiklopedide şu bilgiler yer alıyor: Yunus suda yaşar ve doğurur. Sazan suda yaşar ve yumurta bırakır. Yarasa uçar ve doğurur. Serçe uçar ve yumurta bırakır.\n\n**Bu dört örnek birlikte düşünüldüğünde hangi sonuca ulaşılır?**",
  s=["Yaşanan yer ya da uçabilmek, çoğalma biçimini tek başına belirlemez.","Suda yaşayan hayvanların tamamı yumurta bırakarak çoğalır.","Uçabilen hayvanların tamamı yumurta bırakarak çoğalır.","Doğurarak çoğalan hayvanların tamamı karada yaşar."],
  cel=[None,"Yalnız sazanı dikkate alır; suda yaşayan yunus doğurarak çoğalır.","Yalnız serçeyi dikkate alır; uçabilen yarasa doğurarak çoğalır.","Yunusu gözden kaçırır; yunus suda yaşadığı hâlde doğurur."],
  coz="Suda yaşayan iki hayvandan biri doğurur, öteki yumurta bırakır. Uçan iki hayvanda da durum aynıdır. Aynı yerde yaşayan ya da ikisi de uçan hayvanlar farklı biçimde çoğaldığına göre bu özellikler çoğalma biçimini tek başına belirlemez.")

O=[]
def o(**k): O.append(k)
o(tip="yapı-süreç",z="orta",g="P35",
  k="Yazlık evinin bahçesinde sivrisineklerin arttığını gören Tolga, yağmur suyu biriken varili inceledi. Gördüğü dört evreyi çizip yanlarına işaret koydu.",
  p=[("Üçgen, daire ve kare ile gösterilen evrelerin adlarını yazınız.","Üçgen: larva (kurtçuk da kabul edilir), daire: pupa, kare: ergin sivrisinek.",3,
      "Her doğru ad 1 puandır; larva ile pupayı birbirinin yerine yazan öğrenci yalnız erginden 1 puan alır."),
     ("Varilin kapağını sıkıca kapatmanın ya da suyu haftada bir boşaltmanın sivrisinek sayısını nasıl etkileyeceğini, çizimdeki evrelerin bulunduğu yeri kullanarak açıklayınız.",
      "Sayı azalır. Yumurta, larva ve pupa durgun suda bulunur. Su boşaltılınca bu evreler tamamlanamaz, yeni erginler oluşamaz; kapak kapalıyken de erginler suya yumurta bırakamaz.",4,
      "Sayının azalacağını yazıp nedenini belirtmeyen cevap 1 puan; evrelerin suda geçtiğini söyleyip yeni erginlerin oluşamayacağına bağlamayan cevap 2 puan alır."),
     ("Yalnız uçan sivrisinekleri yok etmenin sorunu kalıcı olarak çözüp çözmeyeceğini gerekçesiyle değerlendiriniz.",
      "Kalıcı olarak çözmez; suda kalan yumurta, larva ve pupalardan birkaç gün içinde yeni erginler çıkar.",3,
      "Çözmeyeceğini yazıp suda kalan evrelerden söz etmeyen cevap 1 puan alır.")])
o(tip="veri yorumlama",z="zor",g="P36",
  k="İpek böceği yetiştiren bir kooperatif, aynı gün yumurtadan çıkan canlıları besledi ve ortalama kütlelerini beş günde bir ölçtü. Canlılar 25. günden sonra yaprak yemeyi bırakıp koza ördü.",
  p=[("Beş günlük aralıklardan kütle artışının en çok olduğu aralığı, artış miktarını hesaplayarak belirleyiniz.",
      "20 - 25. günler arasıdır; kütle 2,3 g'dan 4,6 g'a çıkmış, 2,3 g artmıştır.",3,
      "Aralığı doğru yazıp artış miktarını yazmayan cevap 2 puan; en büyük kütle değerini (4,6 g) artış miktarı olarak yazan cevap 1 puan alır."),
     ("25. günden sonra kütlenin azalmasının nedenini, canlının bulunduğu evreyle ilişkilendirerek açıklayınız.",
      "Canlı yaprak yemeyi bırakıp koza örmüş ve pupa evresine geçmiştir. Beslenmediği, koza için vücudundaki maddeleri kullandığı için kütlesi azalmıştır.",4,
      "Pupa evresine geçtiğini yazıp beslenmenin durduğunu belirtmeyen ya da yalnız beslenmediğini yazan cevap 2 puan alır."),
     ("Tırtıllara 10. günden sonra çok az yaprak verilseydi grafikteki 25. gün değerinin nasıl değişeceğini gerekçesiyle tahmin ediniz.",
      "4,6 g'dan daha küçük olurdu; tırtıl evresi beslenip büyüme evresidir, besin azalınca kütle artışı da azalır.",3,
      "Değerin küçüleceğini yazıp besin ile büyüme arasındaki bağı kurmayan cevap 1 puan alır.")])
o(tip="deney tasarımı",z="zor",g="P37",
  k="Yaz aylarında göletlerin suyu azalıyor. Bilim kulübü, bu durumun iribaşların kurbağaya dönüşme süresini etkileyip etkilemediğini merak ederek üç akvaryumlu bir düzenek hazırladı.",
  p=[("Bu düzenekle yanıtı aranabilecek araştırma sorusunu yazınız.",
      "Su miktarı (su yüksekliği) iribaşların kurbağaya dönüşme süresini etkiler mi?",3,
      "Yalnız su miktarını ya da yalnız dönüşme süresini içeren soru 1 puan; iki değişkeni içerdiği hâlde soru cümlesi olmayan ifade 2 puan alır."),
     ("Deney boyunca üç akvaryumda aynı tutulması gereken üç koşulu yazınız.",
      "Örnek: iribaş sayısı ve yaşı, besin miktarı, su sıcaklığı, bitki miktarı, ışık (üçü yeterlidir).",3,
      "Her uygun koşul 1 puandır; su miktarını aynı tutulacak koşul olarak yazan öğrenciye o madde için puan verilmez."),
     ("Sonuçları kaydetmek için kullanılacak tablonun sütun başlıklarını, ölçülecek değeri gösterecek biçimde tasarlayınız.",
      "Örnek: Düzenek - Su yüksekliği (cm) - Arka bacakların görüldüğü gün - Kuyruğun tamamen kaybolduğu gün (dönüşme süresi).",4,
      "Yalnız düzenek ve su yüksekliği sütunlarını yazan cevap 2 puan; süreyi yazıp düzenekleri ayırt eden sütunu koymayan cevap 2 puan alır.")])
o(tip="veri yorumlama",z="orta",g="P38",
  k="Kuş gözlemcisi Leyla, üç kuşun yuvasını birkaç yıl izleyip ortalama değerleri kaydetti.",
  p=[("Kartal yavrusunun, yumurtanın bırakılmasından yuvadan ayrılmasına kadar geçen süresini hesaplayınız.",
      "43 + 75 = 118 gün.",2,
      "Yalnız kuluçka ya da yalnız bakım süresini yazan cevap 0 puan; toplama işlemini doğru kurup sonucu yanlış bulan cevap 1 puan alır."),
     ("Tablodaki yumurta sayısı ile yuvada bakım süresi arasındaki ilişkiyi, iki kuşun verisini kullanarak yazınız.",
      "Yumurta sayısı azaldıkça bakım süresi uzamıştır. Örneğin serçede 5 yumurta ve 15 gün, kartalda 2 yumurta ve 75 gün vardır.",3,
      "İlişkiyi doğru yazıp veri göstermeyen cevap 2 puan; yalnız iki kuşun verisini yazıp ilişki kurmayan cevap 1 puan alır."),
     ("Uzun süre bakılmanın yavrunun gelişmesine sağladığı iki yararı yazınız.",
      "Örnek: Düzenli beslenir ve büyür; düşmanlardan korunur; soğuktan ve sıcaktan korunur; uçmayı ve avlanmayı öğrenir (ikisi yeterlidir).",4,
      "Beslenme ve korunma gibi iki ayrı yarardan yalnız birini yazan cevap 2 puan alır.")])
o(tip="neden-sonuç",z="orta",g="P39",
  k="İmparator penguenler buzun üzerinde yuva yapmaz. Yumurtayı ergin penguenlerden biri haftalarca taşır, bu sırada öteki denizde beslenir.",
  p=[("Ergin penguenin yumurtayı nerede ve nasıl tuttuğunu çizime bakarak yazınız.",
      "Yumurtayı ayaklarının üstünde tutar, karnındaki deri kıvrımı ve tüylerle örter; yumurta buza değmez.",3,
      "Yalnız ayaklarının üstünde ya da yalnız karın derisinin altında tuttuğunu yazan cevap 2 puan alır."),
     ("Yumurtanın birkaç dakika buza değmesinin içindeki yavruyu nasıl etkileyeceğini, gelişmeyi etkileyen koşulu belirterek açıklayınız.",
      "Yavru zarar görür ya da ölür. Yumurtadaki yavrunun gelişmesi için uygun sıcaklık gerekir; buza değen yumurta hızla soğur.",3,
      "Yavrunun zarar göreceğini yazıp sıcaklığın gelişme için gerekli olduğunu belirtmeyen cevap 1 puan alır."),
     ("İki erginden birinin denizden zamanında dönememesinin yavru için doğuracağı sorunu açıklayınız.",
      "Yumurtayı bekleyen ergin aç kalır, sonunda beslenmek için yumurtayı ya da yavruyu bırakmak zorunda kalır; yavru soğukta ve besinsiz kalır.",3,
      "Yalnız yavrunun aç kalacağını yazan, bekleyen erginin durumundan ya da soğuktan söz etmeyen cevap 2 puan alır.")])
o(tip="hata bulma",z="orta",g="P40",
  k="İlkokula giden kardeşi için bir hayvan albümü hazırlayan Doruk, dört hayvanın yanına notlar yazdı. Notların bazılarında bilgi hatası var.",
  p=[("Hatasız olan sayfayı belirleyiniz.","Tavuk sayfası; civciv erginine benzer, başkalaşım geçirmeden büyür ve gelişir.",2,
      "Tavuk sayfasıyla birlikte hatalı bir sayfayı da seçen cevap 1 puan alır."),
     ("Kelebek ve kurbağa sayfalarındaki hataları düzelterek yeniden yazınız.",
      "Kelebek: Pupa evresinde beslenmez, tırtılın vücudu kelebeğe dönüşür. Kurbağa: İribaş suda yaşar ve solungaçlarıyla solur; akciğer solunumu ergin olurken başlar.",4,
      "Her hayvan 2 puandır; iribaşın yalnız suda yaşadığını yazıp solunumu düzeltmeyen cevap kurbağa için 1 puan alır."),
     ("Yarasa sayfasındaki \"bu yüzden\" sözüyle kurulan bağlantının doğru olup olmadığını bir örnekle açıklayınız.",
      "Doğru değildir. Kanatlı olmak yumurtayla çoğalmayı gerektirmez; yarasa uçar ama yavrusunu doğurur ve sütle besler.",3,
      "Yarasanın doğurduğunu yazıp kanat ile çoğalma biçimi arasında zorunlu bağ olmadığını belirtmeyen cevap 2 puan alır.")])
o(tip="çözüm tasarımı",z="orta",g="P41",
  k="Okulun arka bahçesinde kelebeklerin bütün yaşamını geçirebileceği bir köşe kurulacak. Öğrenciler bahçede gördükleri evreleri işaretleyerek işe başladı.",
  p=[("Üçgen ve kare ile gösterilen evrelerin besinlerini ayrı ayrı yazınız.","Üçgen (tırtıl): lahana yaprağı. Kare (kelebek): çiçeğin özü (nektar).",2,
      "Her evrenin besini 1 puandır; ikisine de çiçek ya da ikisine de yaprak yazan cevap 1 puan alır."),
     ("Köşeye yalnız çiçek dikilip yapraklı bitki konmazsa kelebeklerin sonraki yıllarda görülüp görülmeyeceğini gerekçesiyle tahmin ediniz.",
      "Görülmez ya da çok azalır. Kelebekler yumurta bırakacak, tırtıllar beslenecek yaprak bulamaz; tırtıl büyüyemeyince pupa ve yeni kelebek oluşmaz.",3,
      "Azalacağını yazıp yalnız tırtılın aç kalacağını belirten, döngünün sürmeyeceğine bağlamayan cevap 2 puan alır."),
     ("Dört evrenin de tamamlanabilmesi için köşede bulunması gereken üç ögeyi, hangi evreye yaradığını belirterek tasarlayınız.",
      "Örnek: Yapraklarını tırtılın yediği bitki (yumurta ve tırtıl), dalları olan çalı ya da çubuk (pupa), nektarlı çiçekler (ergin), ilaç kullanılmaması (bütün evreler).",3,
      "Öge ile evreyi doğru eşleyen her madde 1 puandır; ögeleri evre belirtmeden sıralayan cevap toplam 1 puan alır.")])
o(tip="iddia sınama",z="orta",g="P42",
  k="Bir kumsalda 4. yılın başında geceleri ışıklar kapatılmaya ve yuvaların çevresi çitle korunmaya başlandı. Belediye, \"Aldığımız önlemler yuva sayısını artırdı.\" dedi.",
  p=[("İlk üç yıldaki ve son üç yıldaki ortalama yuva sayısını hesaplayınız.",
      "İlk üç yıl: (40 + 38 + 42) ÷ 3 = 40. Son üç yıl: (55 + 68 + 80) ÷ 3 ≈ 68 (67,7).",3,
      "Ortalamalardan birini doğru bulan cevap 2 puan; yalnız toplamları (120 ve 203) yazan cevap 1 puan alır."),
     ("Grafiğin belediyenin iddiasını destekleyip desteklemediğini gerekçesiyle değerlendiriniz.",
      "Destekler; önlemden önce sayı 40 dolayında kalmış, önlemden sonra her yıl artmıştır. Ancak artışta başka etkenler de olabilir; kesin konuşmak için önlem alınmayan bir kumsalla karşılaştırmak gerekir.",4,
      "Desteklediğini yazıp veri gösteren ama başka etkenlerden söz etmeyen cevap 3 puan; veri göstermeden destekler diyen cevap 1 puan alır."),
     ("Kaplumbağa yavrularının yaşama olasılığını artıracak bir önlem daha öneriniz.",
      "Örnek: Gece kumsala araç ve insan girişini sınırlamak, kumsaldaki çöpleri toplamak, yavrular denize yürürken yolu açık tutmak.",2,
      "Yavruyla ilgisi kurulmamış genel bir çevre önerisi (örneğin ağaç dikmek) 1 puan alır.")])
o(tip="karşılaştırma",z="kolay",g="P43",
  k="Mağara gezisinden dönen Asel, gördüğü iki hayvanı defterine çizdi. Kardeşi, \"İkisi de uçtuğuna göre ikisi de kuştur ve yumurtlar.\" dedi.",
  p=[("İki hayvanın çoğalma biçimini çizimdeki birer kanıtla yazınız.",
      "Yarasa doğurarak çoğalır; yavrusunu emzirmektedir. Kırlangıç yumurtayla çoğalır; yuvasında yumurtalar vardır.",4,
      "Her hayvan 2 puandır; çoğalma biçimini doğru yazıp kanıt göstermeyen cevap o hayvan için 1 puan alır."),
     ("İki hayvanın yavrusunu besleme biçimleri arasındaki farkı yazınız.",
      "Yarasa yavrusunu sütle besler; kırlangıç yavrusuna böcek gibi besinleri gagasıyla getirir.",2,
      "Yalnız birinin beslenme biçimini doğru yazan cevap 1 puan alır."),
     ("Kardeşinin genellemesini, uçamayan ama yumurtayla çoğalan bir hayvandan da yararlanarak değerlendiriniz.",
      "Yanlıştır. Yarasa uçar ama doğurur; devekuşu, penguen ya da tavuk iyi uçamaz ama yumurtlar. Uçmak çoğalma biçimini belirlemez.",3,
      "Yanlış olduğunu yalnız yarasayla gösteren cevap 2 puan; örnek vermeden yanlış diyen cevap 1 puan alır.")])
o(tip="veri karşılaştırma",z="zor",g="P44",
  k="Böcek evinde görevli iki öğrenci, K ve L böceklerinin yumurtadan başlayarak geçirdiği evreleri haftalara göre bir çizelgeye aktardı.",
  p=[("İki böceğin yumurtadan ergin olana kadar geçirdiği süreyi ayrı ayrı hesaplayınız.",
      "K: 1 + 3 + 2 = 6 hafta. L: 2 + 6 = 8 hafta.",2,
      "Ergin evrenin süresini de toplama katan cevap (8 ve 12 hafta) 1 puan alır."),
     ("K ve L'nin kelebek mi, çekirge mi olabileceğini gerekçesiyle belirleyiniz.",
      "K kelebek olabilir; larva ile ergin arasında pupa evresi vardır. L çekirge olabilir; pupa evresi yoktur, yavru büyüyerek ergin olur.",4,
      "Eşleştirmeyi doğru yapıp gerekçede pupa evresinden söz etmeyen cevap 2 puan alır."),
     ("5. haftada iki kutuya da yaprak konduğunda hangi böceğin bu yapraklarla beslenmesinin bekleneceğini nedeniyle yazınız.",
      "L böceği; çizelgede 5. haftada L yavru evresindedir ve beslenir. K ise 4 - 6. haftalar arasında pupa evresindedir, beslenmez.",3,
      "L'yi seçip yalnız K'nin ya da yalnız L'nin evresini belirten cevap 2 puan; nedensiz seçim 1 puan alır.")])
o(tip="görüş değerlendirme",z="orta",
  k="Kreşteki küçük kardeşlerini konuşan iki arkadaş, konuyu evdeki hayvanlara getirdi.\nHelin: \"Büyüme ile gelişme aynı şeydir; canlının boyu uzuyorsa gelişmiştir.\"\nOnur: \"Bir canlı, kütlesi azalırken de gelişebilir. İpek böceği kozadayken böyledir.\"",
  p=[("Helin'in görüşünü, kedi yavrusundan bir büyüme ve bir gelişme örneği vererek değerlendiriniz.",
      "Yanlıştır. Kedi yavrusunun kütlesinin ya da boyunun artması büyüme; gözlerinin açılması, yürümeye başlaması ya da dişlerinin çıkması gelişmedir.",4,
      "Görüşün yanlış olduğunu yazıp örneklerden yalnız birini doğru veren cevap 2 puan alır."),
     ("Onur'un görüşünü pupa evresinde olanları kullanarak değerlendiriniz.",
      "Doğrudur. Pupa beslenmediği için kütlesi biraz azalır; ama bu sırada kanat ve uzun bacak gibi yeni yapılar oluşur, yani canlı gelişir.",4,
      "Doğru deyip yalnız kelebeğe dönüştüğünü yazan, kütlenin neden azaldığını belirtmeyen cevap 2 puan alır.")])
o(tip="deney değerlendirme",z="zor",g="P45",
  k="Tavşan yetiştiren Hakan, sıcaklığın yavruların büyümesini nasıl etkilediğini araştırmak için üç kafes kurdu. Sonunda, \"Sıcaklık arttıkça yavrular daha çok büyür.\" sonucuna vardı.",
  p=[("Hakan'ın bu sonuca varmasını şüpheli kılan durumu tablodan belirleyiniz.",
      "Kafeslerde sıcaklıkla birlikte günlük yem de değişmiştir (30 g, 40 g, 50 g). Kütle artışı yemden de kaynaklanmış olabilir.",3,
      "Yemin farklı olduğunu yazıp bunun sonucu nasıl etkilediğini belirtmeyen cevap 2 puan; yalnız sıcaklıkların farklı olduğunu yazan cevap 0 puan alır."),
     ("Deneyi, yalnız sıcaklığın etkisini gösterecek biçimde yeniden tasarlayınız.",
      "Üç kafese aynı yaşta beşer yavru konur, hepsine aynı tür ve miktarda (örneğin 40 g) yem ve su verilir; yalnız sıcaklık 10, 18 ve 26 °C yapılır, 30 günde kütle artışı ölçülür.",4,
      "Yemi eşitleyip ölçülecek değeri yazmayan cevap 3 puan; yalnız sıcaklıkların farklı olacağını yazan cevap 1 puan alır."),
     ("Yeni deneyde 26 °C'deki yavrular 18 °C'dekilerle aynı miktarda büyürse ulaşılacak sonucu yazınız.",
      "18 °C ile 26 °C arasında sıcaklığın büyümeye belirgin bir etkisi yoktur; ilk deneydeki fark yemden kaynaklanmış olabilir.",3,
      "Sıcaklığın etkisi olmadığını yazıp bunu ölçülen aralıkla ya da ilk deneyle ilişkilendirmeyen cevap 2 puan alır.")])
o(tip="çözüm tasarımı",z="orta",
  k="Hayvan barınağına, annesi bulunamayan üç haftalık dört kedi yavrusu getirildi. Gönüllüler havalar soğukken yavruların sağlıklı büyüyüp gelişmesi için iki haftalık bir bakım planı yapacak.",
  p=[("Yavruların büyüme ve gelişmesini etkileyen üç etmeni yazınız.","Örnek: Besin, uygun sıcaklık, temiz su, temiz ortam, sağlık kontrolü ve aşı (üçü yeterlidir).",3,
      "Her uygun etmen 1 puandır; oyuncak rengi gibi etkisi olmayan bir öge için puan verilmez."),
     ("Bu etmenlerden ikisi için barınakta yapılacak uygulamayı tasarlayınız.",
      "Örnek: Yavrulara uygun kedi maması ve yavru sütü günde birkaç kez verilir (besin); kutuya battaniye serilir ve ısıtıcıyla sıcak tutulur (sıcaklık).",4,
      "Her uygulama 2 puandır; yalnız \"iyi bakılır, ısıtılır\" gibi nasıl yapılacağı belli olmayan uygulama 1 puan alır."),
     ("Planın işe yarayıp yaramadığını anlamak için toplanacak bir veriyi, ölçme sıklığıyla birlikte yazınız.",
      "Örnek: Her yavru iki günde bir (ya da haftada iki kez) aynı tartıyla tartılır, sonuç yazılır; kütle düzenli artıyorsa plan işe yarıyordur.",3,
      "Veriyi yazıp ne sıklıkla ölçüleceğini belirtmeyen cevap 2 puan alır.")])
o(tip="model tasarımı",z="kolay",g="P46",
  k="Bilge, kurbağanın yaşam döngüsünü gösteren döner bir karton model yaptı. Yıldızla gösterdiği bölmeyi, arkadaşlarının tamamlaması için boş bıraktı.",
  p=[("Boş bölmeye çizilmesi gereken yavruyu, bacak ve kuyruk durumunu belirterek tarif ediniz.",
      "Uzun kuyruklu, arka bacakları çıkmış (ön bacakları henüz olmayan ya da yeni çıkan) iribaş çizilmelidir.",3,
      "Yalnız iribaş yazıp bacak ve kuyruk durumunu belirtmeyen cevap 1 puan; yalnız bacakların çıktığını yazan cevap 2 puan alır."),
     ("Tarifinizin doğru olduğunu, boş bölmenin iki yanındaki çizimleri kullanarak açıklayınız.",
      "Önceki bölmede bacaksız ve uzun kuyruklu iribaş, sonrakinde dört bacaklı ve kısa kuyruklu yavru vardır. Aradaki evrede bacaklar oluşmaya başlamış, kuyruk henüz kısalmamış olmalıdır.",3,
      "Komşu çizimlerden yalnız birini kullanan cevap 2 puan alır."),
     ("Bu modelin göstermediği bir bilgiyi yazıp modele nasıl eklenebileceğini öneriniz.",
      "Örnek: Evrelerin ne kadar sürdüğü gösterilmemiştir; her bölmeye süresi yazılabilir ya da bölme genişliği süreye göre çizilebilir. Yaşanan ortam (su, kara) da renkle gösterilebilir.",3,
      "Eksik bilgiyi yazıp nasıl ekleneceğini belirtmeyen cevap 2 puan alır.")])
o(tip="varsayım",z="zor",
  k="Bir gölde ilkbahar aylarında balık avı yasaktır. Ayrıca yılın her günü, boyu 40 cm'den kısa sazanların tutulması yasaktır. Bu göldeki sazanlar yaklaşık 40 cm uzunluğa ulaştığında ilk kez ürer ve yumurtalarını ilkbaharda bırakır.",
  p=[("İlkbahardaki av yasağının nedenini sazanın üremesiyle ilişkilendirerek açıklayınız.",
      "Sazanlar yumurtalarını ilkbaharda bırakır. Bu dönemde avlanırlarsa yumurta bırakamadan ölürler, yeni yavrular oluşmaz ve balık sayısı azalır.",3,
      "Üreme dönemi olduğunu yazıp balık sayısına etkisini belirtmeyen cevap 2 puan alır."),
     ("Boy sınırı 25 cm'ye indirilirse göldeki sazan sayısının birkaç yıl sonra nasıl değişeceğini gerekçesiyle tahmin ediniz.",
      "Azalır; 25 - 40 cm arasındaki sazanlar henüz hiç ürememiştir. Bunlar tutulursa yumurta bırakacak ergin sayısı düşer.",4,
      "Azalacağını yazıp tutulan balıkların henüz ürememiş olduğunu belirtmeyen cevap 2 puan alır."),
     ("Yasakları gereksiz bulan bir balıkçıyı, uzun dönemdeki kendi yararını kullanarak ikna edecek bir açıklama yazınız.",
      "Örnek: Bugün küçük balıklar ve yumurtalı balıklar bırakılırsa her yıl yeni balıklar yetişir; gölde balık bitmez, sen de her yıl balık tutabilirsin.",3,
      "Yalnız doğanın korunmasını yazıp balıkçının yararına değinmeyen cevap 2 puan alır.")])
