KOD="FB.5.2.4"; AD="Sürtünme kuvvetinin çeşitli ortamlardaki etkilerine yönelik tümevarımsal akıl yürütebilme"
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../_arac")); from ciz import *
from matplotlib.patches import Polygon, Ellipse, FancyBboxPatch
CIZ={}; GEM={}; T=[]; O=[]
def Q(tip,kalip,kurgu,z,k,s,cel,coz,g=None,islev=None,sira=None,baglam=True):
    x=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k,s=s,coz=coz,baglam=baglam)
    if sira is None: x["cel"]=[None]+cel
    else: x["cel"]=cel[:sira]+[None]+cel[sira:]; x["sira"]=True; x["dogru"]=s[sira]
    if g: x["g"]=g; x["islev"]=islev
    T.append(x)
def A(tip,z,k,p,g=None,islev=None):
    x=dict(tip=tip,z=z,k=k,p=p)
    if g: x["g"]=g; x["islev"]=islev
    O.append(x)
# ---- çizim yardımcıları
MAVI="#7fa7d9"; GRI="#9aa5b1"
def yazi(ax,x,y,t,fs=9.5,**k): k.setdefault("ha","center"); k.setdefault("va","center"); ax.text(x,y,t,fontsize=fs,**k)
def tab(baslik,satir,gen,fs=9.5,sut=None,sol=False,h=1.75):
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center",colWidths=sut)
        t.auto_set_font_size(False); t.set_fontsize(fs); t.scale(1,h)
        if not sut: t.auto_set_column_width(list(range(len(baslik))))
        for (i,j),c in t.get_celld().items():
            c.set_edgecolor("#667")
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
            elif sol and j==0: c.set_text_props(ha="left")
    return (f,gen)
def sut(ad,de,yl,gen=(5.2,2.9),xl="",renk=MAVI,yaz=True,ust=1.15):
    def f(ax):
        ax.bar(ad,de,color=renk,ec="#333",width=.6); ax.set_ylabel(yl,fontsize=9.5); ax.set_xlabel(xl,fontsize=9.5)
        ax.set_ylim(0,max(de)*ust); ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",alpha=.35); ax.set_axisbelow(True)
        if yaz:
            for i,v in enumerate(de): ax.text(i,v+max(de)*.02,str(v).replace(".",","),ha="center",fontsize=9.5)
    return (f,gen)
def cizg(x,ys,et,xl,yl,gen=(5.2,3),yt=None,nokta=False,xt=None):
    def f(ax):
        for y,e,s in zip(ys,et,("-o","--s","-.^")): ax.plot(x,y,("o" if nokta else s),label=e,ms=6,color="#2b5c9e" if s=="-o" else "#c0561f")
        ax.set_xticks(xt or x); ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.4)
        if yt: ax.set_yticks(yt); ax.set_ylim(min(yt),max(yt))
        if len(ys)>1: ax.legend(fontsize=9)
        ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
def dinamo_cek():
    def f(ax):
        bos(ax,(0,12.4),(-.35,6.6))
        for i,(et,n) in enumerate([("K",2),("L",5),("M",3)]):
            y=4.9-2.3*i
            ax.add_patch(Rectangle((1,y-.45),11.2,.35,fc="#d9b382",ec="#6b4a24")); ax.add_patch(Rectangle((1.5,y-.1),2.2,1.1,fc="#e08b5a",ec="#333"))
            ax.plot([3.7,4.6],[y+.45]*2,c="#333",lw=1.5); ax.add_patch(Rectangle((4.6,y),6.4,.95,fc="#f5f7fa",ec="#333"))
            for t in range(7):
                x=5.1+t*.9; ax.plot([x,x],[y+.62,y+.95],c="#333",lw=1); yazi(ax,x,y+.3,str(t),9)
            x=5.1+n*.9; ax.add_patch(Polygon([(x,y+.62),(x-.17,y+1.2),(x+.17,y+1.2)],fc="#c62828",ec="#7a0000",zorder=5))
            yazi(ax,11.6,y+.45,"N",10); yazi(ax,.45,y+.3,et,13,weight="bold")
    return (f,(5.6,3.2))
CIZ["P01"]=dinamo_cek()
CIZ["P02"]=sut(["K","L","M","N"],[90,40,140,65],"Topun aldığı yol (cm)",xl="Zemin kaplaması")
CIZ["P03"]=cizg([0,2,4,6],[[4,7,10,13]],[""],"Taban dişlerinin derinliği (mm)","Botu kaydıran en küçük kuvvet (N)",yt=list(range(0,16,2)),xt=list(range(0,8)))
CIZ["P04"]=cizg([0,1,2,3,4,5],[[12,9,7,6,6,6]],[""],"Menteşeye damlatılan yağ (damla)","Kapıyı döndüren kuvvet (N)",yt=list(range(0,15,2)))
def profil():
    def f(ax):
        bos(ax,(0,12),(-.6,3.6)); r=np.random.RandomState(4)
        for i,(et,g,n) in enumerate([("K",.35,16),("L",1.35,10),("M",.05,20)]):
            x0=.3+i*4; xs=np.linspace(x0,x0+3.3,n); ys=1.3+np.where(np.arange(n)%2==0,-g/2,g/2)+r.uniform(-g*.15,g*.15,n)
            ax.add_patch(Polygon([(x0,0)]+list(zip(xs,ys))+[(x0+3.3,0)],fc="#c9ced6",ec="none")); ax.plot(xs,ys,c="#333",lw=1.6)
            ax.add_patch(Rectangle((x0,0),3.3,3.2,fc="none",ec="#333",lw=1.2)); yazi(ax,x0+1.65,-.35,et,12,weight="bold")
    return (f,(5.8,2.1))
CIZ["P05"]=profil()
CIZ["P06"]=tab(["Deneme","Zemin","Araba","Rampa yüksekliği"],[["1","Halı","Kırmızı","20 cm"],["2","Muşamba","Mavi","20 cm"],["3","Muşamba","Kırmızı","30 cm"],["4","Halı","Mavi","30 cm"],["5","Muşamba","Kırmızı","20 cm"]],(5.4,2.6))
def kutucuk(ax,x,y,w,h,t,c="#eef4fb",fs=9.5,**k):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=.05",fc=c,ec="#456",lw=1.1,zorder=3)); yazi(ax,x,y,t,fs,zorder=4,**k)
def agac(kok,sol,sag,cik):
    def f(ax):
        bos(ax,(0,12),(0,7.2))
        for a,b in [((6,6.4),(3,4.0)),((6,6.4),(9,4.0)),((3,4),(1.5,1)),((3,4),(4.5,1)),((9,4),(7.5,1)),((9,4),(10.5,1))]: ax.plot([a[0],b[0]],[a[1],b[1]],c="#567",lw=1.4)
        kutucuk(ax,6,6.4,8.6,1.2,kok); kutucuk(ax,3,3.8,5.2,1.35,sol); kutucuk(ax,9,3.8,5.2,1.35,sag)
        for x,t in zip((1.5,4.5,7.5,10.5),cik): kutucuk(ax,x,.8,2.0,.8,t,"#fdeec7",weight="bold")
        for x,y,t in [(4.0,5.2,"D"),(8.0,5.2,"Y"),(1.75,2.25,"D"),(4.25,2.25,"Y"),(7.75,2.25,"D"),(10.25,2.25,"Y")]: ax.text(x,y,t,fontsize=10,weight="bold",ha="center",va="center",bbox=dict(fc="white",ec="none",pad=1),zorder=5)
    return (f,(6,3.7))
CIZ["P07"]=agac("Yağlanan bisiklet zincirinde\nsürtünme azalır.","Suda ilerleyen balığa\nsu direnci etki eder.","Paraşüt, hava direncini\nazaltmak için kullanılır.",["1. çıkış","2. çıkış","3. çıkış","4. çıkış"])
def kilcik_ciz():
    def f(ax):
        bos(ax,(0,14),(0,8)); ax.plot([.4,10.1],[4,4],c="#345",lw=3); ax.add_patch(Polygon([(10.1,2.7),(10.1,5.3),(14,4)],fc="#dbe8f5",ec="#345",lw=1.5)); yazi(ax,11.6,4,"Sürtünme",9.5,weight="bold")
        for x,t in [(3.4,"1. Kalemin kâğıtta\niz bırakması"),(8.4,"2. Fren yapan otobüsün\ndurması")]: ax.plot([x-1,x+.6],[6.3,4],c="#345",lw=2); yazi(ax,x-1.1,6.8,t)
        for x,t in [(3.4,"3. Ayakkabı tabanının\naşınması"),(8.4,"4. Tırmanıcının\nkayaya tutunması")]: ax.plot([x-1,x+.6],[1.7,4],c="#345",lw=2); yazi(ax,x-1.1,1.1,t)
        yazi(ax,5.6,7.7,"OLUMLU ETKİLER",9.5,weight="bold",color="#1b5e20"); yazi(ax,5.6,.25,"OLUMSUZ ETKİLER",9.5,weight="bold",color="#8e2a1a")
    return (f,(6,3.5))
CIZ["P08"]=kilcik_ciz()
def grid(h,gen=(5.8,2.4),nx=3,W=4.4):
    def f(ax):
        ny=len(h)//nx; bos(ax,(0,nx*W),(0,ny*2))
        for i,t in enumerate(h):
            x=(i%nx)*W; y=(ny-1-i//nx)*2; ax.add_patch(Rectangle((x+.04,y+.04),W-.08,1.92,fc="#f7f9fc",ec="#456",lw=1.2)); yazi(ax,x+.35,y+1.62,str(i+1),10,weight="bold",color="#c0392b"); yazi(ax,x+W/2,y+.85,t,9.5)
    return (f,gen)
CIZ["P09"]=grid(["Uçurtmanın\nhavada süzülmesi","Halıda masa\nçekilmesi","Vapurun denizde\nilerlemesi","Yaprağın daldan\nyavaşça düşmesi","Zımparanın tahtayı\naşındırması","Rüzgâra karşı\npedal çevirme"])
CIZ["P10"]=tab(["Özellik","K","L","M","N"],[["Katı bir yüzeyde gerçekleşir.","+","–","–","+"],["Sıvı içinde gerçekleşir.","–","+","–","–"],["Gaz içinde gerçekleşir.","–","–","+","–"],["Sürtünmenin artması istenir.","+","–","+","–"]],(5.6,2.4),sut=[.56,.11,.11,.11,.11],sol=True)
def rota_plan():
    def f(ax):
        bos(ax,(0,13),(-1.7,8)); H={"p":("#e8f1fb",""),"h":("#e7b7a5","xx"),"t":("#d7d3c4","oo")}
        for y,et,par in [(6.4,"K","ttpphppp"),(4.5,"L","ppphhppp"),(2.6,"M","pttttppp"),(.7,"N","hpptpphp")]:
            for i,k in enumerate(par): ax.add_patch(Rectangle((2.4+i,y),1,1.1,fc=H[k][0],hatch=H[k][1],ec="#667",lw=1))
            yazi(ax,1.7,y+.55,et,12,weight="bold")
        ax.add_patch(Rectangle((.05,.4),.8,7.3,fc="#cfe3cf",ec="#345")); yazi(ax,.45,4.05,"Depo",10,rotation=90); ax.add_patch(Rectangle((10.9,.4),1.7,7.3,fc="#cfe3cf",ec="#345")); yazi(ax,11.75,4.05,"Tır",10)
        for x,k,t in [(.5,"p","cilalı beton"),(4.9,"h","halı"),(7.8,"t","çakıl")]: ax.add_patch(Rectangle((x,-1.3),.9,.7,fc=H[k][0],hatch=H[k][1],ec="#667")); yazi(ax,x+1.1,-.95,t,9.5,ha="left")
    return (f,(6,3.9))
CIZ["P11"]=rota_plan()
def ikili(ad,a,b,ea,eb,yl,gen=(5.2,3),yt=None):
    def f(ax):
        x=np.arange(len(ad)); 
        for dx,v,e,c,h in [(-.19,a,ea,"#8ec5f0",""),(.19,b,eb,"#f2b872","//")]:
            ax.bar(x+dx,v,.36,color=c,ec="#333",label=e,hatch=h)
            for i,q in enumerate(v): ax.text(i+dx,q+max(a+b)*.02,str(q).replace(".",","),ha="center",fontsize=9.5)
        ax.set_xticks(x,ad); ax.set_ylabel(yl,fontsize=9.5); ax.set_ylim(0,max(a+b)*1.3); ax.legend(fontsize=9,ncol=2,loc="upper right"); ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
CIZ["P12"]=ikili(["Bilye biçimi","Yassı disk biçimi"],[1,2],[4,9],"Havada","Suda","Dibe inme süresi (s)")
CIZ["P13"]=cizg([20,30,40,50,60],[[1.4,1.9,1.2,2.8,3.3]],[""],"Paraşüt kumaşının çapı (cm)","Yere inme süresi (s)",yt=[0,1,2,3,4],nokta=True)
def oklar_ciz():
    def f(ax):
        bos(ax,(0,12.6),(-.4,8.2))
        def cer(x,y,et): ax.add_patch(Rectangle((x,y),6.1,3.7,fc="none",ec="#567",lw=1)); yazi(ax,x+.4,y+3.25,et,12,weight="bold")
        def har(x1,y,x2,t="hareket"): ok(ax,(x1,y),(x2,y),"#1f5fa8"); 
        def su(x1,y1,x2,y2): ax.annotate("",(x2,y2),(x1,y1),arrowprops=dict(arrowstyle="-|>",lw=2.6,color="#c62828",ls="-",mutation_scale=16))
        cer(.1,4.4,"K"); ax.add_patch(Rectangle((.4,4.75),5.5,.2,fc="#b08b5a")); ax.add_patch(Rectangle((2.2,4.95),1.7,1.1,fc="#e08b5a",ec="#333")); har(2.2,6.7,3.9); su(2.2,5.2,.8,5.2)
        cer(6.4,4.4,"L"); ax.add_patch(Rectangle((6.45,4.45),6,1.0,fc="#bfe0f5")); ax.add_patch(Polygon([(8.4,5.75),(10.6,5.75),(10.1,5.1),(8.9,5.1)],fc="#8d5a2b",ec="#333")); har(10.3,6.7,8.6); su(10.6,5.35,12.0,5.35)
        cer(.1,.3,"M"); ax.add_patch(Rectangle((2.7,1.6),.9,.9,fc="#e8c65a",ec="#333")); ok(ax,(4.6,2.7),(4.6,1.3),"#1f5fa8"); su(3.15,1.6,3.15,.5)
        cer(6.4,.3,"N"); ax.add_patch(Rectangle((6.7,.65),5.5,.2,fc="#dff1fa",ec="#89a")); ax.add_patch(Rectangle((8.4,.85),1.8,.75,fc="#9b7bc8",ec="#333")); har(10.2,2.5,8.4); su(10.2,1.05,11.7,1.05)
        ok(ax,(1.2,-.15),(2.3,-.15),"#1f5fa8"); yazi(ax,2.5,-.15,"hareket yönü",9.5,ha="left"); ax.annotate("",(7.9,-.15),(6.7,-.15),arrowprops=dict(arrowstyle="-|>",lw=2.6,color="#c62828",mutation_scale=16)); yazi(ax,8.1,-.15,"çizilen direnç/sürtünme",9.5,ha="left")
    return (f,(6,4.2))
CIZ["P14"]=oklar_ciz()
def tekneler():
    def f(ax):
        bos(ax,(0,13),(0,8.4))
        V=[("K",1.1,6.1,"sivri","2 bilye"),("L",7.6,6.1,"küt","4 bilye"),("M",1.1,2.0,"küt","2 bilye"),("N",7.6,2.0,"yuvarlak","4 bilye")]
        for et,x,y,b,yk in V:
            c="#f0c987"
            if b=="sivri": P=[(x,y-.7),(x+2.6,y-.7),(x+4,y),(x+2.6,y+.7),(x,y+.7)]
            elif b=="küt": P=[(x,y-.7),(x+4,y-.7),(x+4,y+.7),(x,y+.7)]
            else:
                t=np.linspace(-np.pi/2,np.pi/2,30); P=[(x,y-.7)]+[(x+3.3+.7*np.cos(a),y+.7*np.sin(a)) for a in t]+[(x,y+.7)]
            ax.add_patch(Polygon(P,fc=c,ec="#5a3d1c",lw=1.5))
            for j in range(int(yk[0])): ax.add_patch(Circle((x+.6+.65*j,y),.24,fc="#5b6b7b",ec="#222"))
            ok(ax,(x+4.15,y),(x+5.1,y),"#1f5fa8"); yazi(ax,x-.6,y,et,13,weight="bold"); yazi(ax,x+1.9,y-1.25,f"boy 20 cm, {yk}",9.5)
        yazi(ax,6.5,7.9,"Modellerin üstten görünüşü (ok: çekilme yönü)",9.5)
    return (f,(6,3.7))
CIZ["P15"]=tekneler()
CIZ["P16"]=sut(["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran"],[9,10,9,4,3,4],"Aşındığı için değişen parça",gen=(5.6,2.9))
# ---- Gemini
GEM["P17"]=("Three panels side by side. Each panel shows ONE hiking boot turned over so that the whole sole faces the viewer, same size and same upright orientation, plain white background. Panel 1: the sole is completely flat and smooth with no grooves at all. Panel 2: the sole has deep, chunky rubber lugs with wide deep grooves between them. Panel 3: the sole has only very shallow, thin, almost worn-out lines. The depth difference must be obvious. No mud, no ground, no people.",["K","L","M"])
GEM["P18"]=("One wide scene in side view: a child stands on a low stool against a plain light wall and has just released three sheets of paper at the same moment from the same height; a thin horizontal dashed line at the top marks the release height. In mid-air at the same instant, from left to right: a completely flat open sheet, horizontal, only a little below the dashed line; a sheet folded in half twice into a small rectangle, about halfway down; a sheet crumpled into a tight ball, almost touching the floor. Under the falling papers on the floor there are three markers aligned with them: a star, a triangle, a circle. No motion lines, no clock.",[])
GEM["P19"]=("Two panels side by side showing the same flying squirrel in the air between two pine trees, side view, same size. Panel 1: all four legs stretched wide apart, the skin membrane between front and back legs fully spread like a square sheet. Panel 2: legs pulled in close to the body, membrane folded and hardly visible, body narrow like a dart, head pointing down. Neutral pale sky, no arrows, no speed lines.",["1. duruş","2. duruş"])
GEM["P20"]=("Two panels, historical scene of 1453 near Istanbul, respectful textbook illustration, people seen from a distance without detailed faces. Panel 1: a wooden galley sits directly on rough bare earth and stones; a large team pulls ropes with bodies strained backwards, the ship is not moving. Panel 2: the same galley rests on a track of evenly placed round smooth logs on a wooden plank road; two workers pour shiny grease from buckets over the wood; a clearly smaller team pulls the ropes and the ship moves uphill. No flags with symbols.",["1. durum","2. durum"])
GEM["P21"]=("Three panels side by side, each a cut-away side view of the same swimming pool lane with a child of identical size walking to the right in a swimsuit T-shirt and shorts. Panel 1: water reaches only the ankles. Panel 2: water reaches the chest. Panel 3: water reaches the knees. The water surface line must be crisp so the depth is easy to compare. Calm water, no waves, no lane numbers.",["K","L","M"])
GEM["P22"]=("Two panels stacked vertically, each a top-down view of an identical long curling ice lane with the same grey curling stone that started from the same line at the left. Top panel: the ice in front of the stone is covered with tiny frosty bumps, the stone has stopped just before the middle of the lane. Bottom panel: two broom heads (only brooms, no people) lie beside a clearly polished shiny strip of ice in front of the stone, and the stone has stopped near the far right end of the lane. Same lane length in both panels.",["üstte: 1. atış     altta: 2. atış"])
GEM["P23"]=("Three close-up panels side by side: the same short charcoal stroke drawn on three different drawing papers seen through a magnifying glass. Panel 1: slightly bumpy paper, medium grey stroke with a few white specks. Panel 2: glassy smooth paper, very pale, thin, slippery-looking stroke with almost no charcoal left on it. Panel 3: very coarse, strongly grainy paper with visible hills and pits, thick dark black grainy stroke with charcoal dust collected in the bumps. A charcoal stick of the same size lies beside each stroke.",["K","L","M"])
GEM["P24"]=("One large detailed side view of a city bicycle on a stand, plain white background. Four simple solid markers with thin leader lines point to four parts: a star to the chain on the front chainring, a triangle to the rubber brake pads touching the wheel rim, a circle to the tread of the tyre where it meets the ground, a square to the ridged rubber top of the pedal. No other markers, no person.",[])
GEM["P25"]=("Top-down view of three parallel straight roads side by side, each with an identical red car that has stopped after braking and dark skid marks behind it. All three cars started braking at the same dashed white line at the bottom. Left road: skid marks of medium length, about half of the road. Middle road: very long skid marks, the car stopped near the top. Right road: very short skid marks, the car stopped just after the dashed line. The surface texture of all roads is drawn the same plain grey so that the surface gives no clue.",["K yolu","L yolu","M yolu"])
GEM["P26"]=("Three panels side by side. In each panel the same mover pushes the same tall wooden wardrobe to the right over the same thick carpet. Panel 1: the wardrobe stands on a low trolley with four round wheels. Panel 2: the bare wooden legs of the wardrobe dig directly into the carpet. Panel 3: smooth hard plastic sliding discs are placed under each leg. The mover has the same neutral posture and expression in all panels so that effort is not shown.",["1","2","3"])
GEM["P27"]=("A classroom experiment on a long table, side view. Left set-up: a steep ramp resting on a tall stack of six books, leading onto a strip of thick shaggy carpet; a small yellow toy car at the top. Right set-up: a low ramp resting on only two books, leading onto a strip of shiny glass; an identical yellow toy car at the top. The height difference of the ramps must be very clear. A measuring tape without numbers lies in front. No students, no result shown.",["1. düzenek","2. düzenek"])
GEM["P28"]=("Two panels side by side showing the same pufferfish underwater from the front-side, same distance. Panel 1: the fish is slim and streamlined, spines flat against the body, swimming normally. Panel 2: the fish has swallowed water and is inflated like a round spiky ball, about three times wider, small fins. Plain blue water, no other animals, no arrows.",["1. hâl","2. hâl"])
GEM["P29"]=("Two close-up panels of the same pair of meshing steel gears inside an open machine box. Panel 1: dry gears, no oil, tooth edges chipped and thinned, small metal shavings at the bottom, a faint red heat glow at the contact point. Panel 2: gears covered with a thin shiny golden oil film, tooth edges sharp and complete, clean bottom, no glow. Same camera angle in both.",["1. kutu","2. kutu"])
GEM["P30"]=("Three trucks of the same model in pure side view, driving to the right, one below another, each with thin light-blue air flow lines. Top truck: the square cargo box is much taller than the cab, air lines crash into the flat front wall of the box and swirl. Middle truck: same tall box, but a smooth curved deflector on the cab roof guides the air lines smoothly over the box. Bottom truck: same tall box and a flat upright ladder and suitcases tied standing on the cab roof, air lines swirl even more. Empty road, no text.",["üst: K   orta: L   alt: M"])
GEM["P31"]=("Three identical tall glass cylinders side by side on a bench, photographed at the same instant after three identical steel marbles were released together from the rim. Left cylinder filled with clear water: marble about two thirds of the way down. Middle cylinder is empty (only air): marble already resting on the bottom. Right cylinder filled with thick amber honey: marble just below the surface. Same fill height, no bubbles that hide the marble, no hands.",["K","L","M"])
GEM["P32"]=("Cut-away view of a two-storey family house, four spots marked by simple solid markers. Star: wet shiny floor tiles in front of a bathtub. Triangle: a rusty hinge of a wooden door. Circle: worn glossy edges of a wooden staircase. Square: a stuck wooden drawer with bare wooden rails in a bedroom cabinet. Each marker sits right next to its spot. No people, no warning signs.",[])
# ================= TEST 1-25
Q("veri_yorumlama","görselli","KG3","kolay","Bir mobilya atölyesinde aynı takoz, üç tahta levhanın üzerinde dinamometreyle yavaşça çekiliyor. Usta, yüzeyi en pürüzlü olan levhayı zımparalatmak istiyor.\n\n**Dinamometrelerin gösterdiği değerlere göre zımparalanması gereken levha hangisidir?**",
 ["Yalnız K","Yalnız L","Yalnız M","K ve M"],
 ["En küçük değeri (2 N) en pürüzlü yüzey sanır; küçük değer az sürtünme demektir.","Ortadaki değeri (3 N) seçer; 5 N gösteren levhada sürtünme daha fazladır.","İki küçük değeri birleştirir; soruda en pürüzlü tek levha aranmaktadır."],
 "Takoz aynı olduğu için çekme kuvvetinin farkı levhaların yüzeyinden gelir. Göstergeler K'de 2 N, L'de 5 N, M'de 3 N değerindedir. En büyük kuvvet L'de gerektiğine göre sürtünme en çok L'dedir; en pürüzlü levha odur.",
 "P01","Öğrenci çekme kuvvetlerini yalnız dinamometrelerden okur.",sira=1)
Q("karar_verme","görselli","KG8","kolay","Bir doğa kulübü çamurlu bir patikada yürüyüş yapacak. Çantada tabanları birbirinden farklı üç bot var.\n\n**Kaymamak için hangi bot, hangi nedenle seçilmelidir?**",
 ["L; derin dişler zeminle sürtünmeyi artırır.","K; düz taban zeminle sürtünmeyi artırır.","M; ince çizgiler zeminde sürtünmeyi yok eder.","K; düz taban zeminle sürtünmeyi azaltır."],
 ["Düz ve kaygan tabanın çamurda daha iyi tutunduğunu sanır; oysa sürtünme azalır.","Sürtünme yok olsaydı bot daha çok kayardı; amaç sürtünmeyi artırmaktır.","Düz tabanın etkisini doğru söyler ama kaymayı önlemek için azalma istenmez."],
 "Çamurda kaymamak için taban ile zemin arasındaki sürtünme büyük olmalıdır. K'nin tabanı düz, M'nin çizgileri çok sığ, L'nin dişleri ise derindir. Pürüzlü yapısı en belirgin olan L zemine daha iyi tutunur.",
 "P17","Öğrenci tabanların diş derinliğini yalnız görselden görür.")
Q("karar_verme","grafikli","KG8","orta","Bir oyun parkı için mini golf pisti yapılacaktır. Aynı top, dört kaplama üzerinde aynı hızla ilerletilmiştir. Pist için topun 50 cm'den uzağa gitmesi ama 100 cm'yi geçmemesi istenir. Bu koşula uyanlardan sürtünmesi fazla olan seçilecektir.\n\n**Grafiğe göre pist hangi kaplamayla yapılmalıdır?**",
 ["K","L","M","N"],
 ["Koşula uyar; ancak top K'de 90 cm gitmiştir, yani sürtünmesi N'den azdır.","Sürtünmesi en fazla olanı seçer; 40 cm'nin 50 cm koşulunu sağlamadığını unutur.","En uzun yolu en iyi sonuç sayar; 140 cm, 100 cm sınırını aşmıştır."],
 "50 cm ile 100 cm arasında kalan kaplamalar K (90 cm) ve N (65 cm) olur. Top aynı hızla başladığı için kısa yol, fazla sürtünme demektir. Bu iki kaplamadan sürtünmesi fazla olan N'dir.",
 "P02","Öğrenci topun aldığı yolları yalnız grafikten okur.",sira=3)
Q("siniflandirma","görselli","KG8","kolay","Fen dersinde öğrenciler, içinde altı olay yazan kutucukları inceleyerek sürtünmenin hangi ortamda oluştuğunu buluyor.\n\n**Hareketi zorlaştıran etkinin hava direnci olduğu kutucuklar hangileridir?**",
 ["1, 4 ve 6","1, 3 ve 6","2, 4 ve 5","3, 4 ve 6"],
 ["Vapurun suda ilerlerken karşılaştığı temel etkiyi hava direnci sayar; o su direncidir.","Masa ve zımpara örneklerini alır; bunlarda katı yüzeyler birbirine sürtünür.","Uçurtmayı unutup vapuru ekler; vapurda aranan etki su direncidir."],
 "Uçurtma, daldan düşen yaprak ve rüzgâra karşı giden bisikletli hava içinde hareket eder. Vapurun karşılaştığı temel etki su direncidir. Masa ile halı, zımpara ile tahta arasında ise katı yüzeyler birbirine değer.",
 "P09","Öğrenci olayları ve numaralarını yalnız kutucuklardan alır.")
Q("karsilastirma","görselli","KG3","orta","Bir bilim merkezinde üç özdeş bilye, aynı yükseklikteki üç silindire aynı anda bırakılıyor. Kısa süre sonra çekilen fotoğraf inceleniyor.\n\n**Fotoğrafa göre bilyelerin karşılaştığı dirençlerin azdan çoğa sıralaması hangisidir?**",
 ["L, K, M","M, K, L","K, L, M","L, M, K"],
 ["Sıralamayı ters kurar; en geride kalan bilyenin en az dirençle karşılaştığını sanır.","Silindirleri diziliş sırasıyla yazar; bilyelerin indiği derinliğe bakmaz.","En az direnci doğru bulur ama M'deki bilyenin K'dekinden geride olduğunu görmez."],
 "Bilyeler özdeştir ve aynı anda bırakılmıştır; geride kalan daha çok dirençle karşılaşmıştır. L'deki bilye dibe varmış, K'deki yolun çoğunu almış, M'deki ise yüzeyin hemen altında kalmıştır. Direnç bu yüzden L, K, M sırasında artar.",
 "P31","Öğrenci bilyelerin aynı andaki derinliklerini yalnız fotoğraftan görür.")
Q("deney_tasarimi","tablolu","KG11","orta","Zeynep, \"Zeminin cinsi oyuncak arabanın aldığı yolu etkiler mi?\" sorusunu araştırıyor. Yaptığı beş denemenin hazırlığını çizelgeye yazıyor. Kırmızı ve mavi arabaların tekerlekleri birbirinden farklıdır.\n\n**Zeynep sorusuna cevap bulmak için hangi iki denemeyi karşılaştırmalıdır?**",
 ["1 ve 5","1 ve 2","3 ve 5","3 ve 4"],
 ["Zemin farklıdır ama araba da değişmiştir; farkın hangisinden geldiği anlaşılmaz.","Zemin iki denemede de muşambadır; değişen yalnız rampanın yüksekliğidir.","Yükseklik aynıdır; ancak zeminle birlikte arabanın da değiştiği gözden kaçar."],
 "Araştırılan etken zemindir; öteki koşullar aynı kalmalıdır. 1. denemede halı, 5. denemede muşamba vardır; ikisinde de kırmızı araba 20 cm'lik rampadan bırakılır. Yalnız zemini farklı olan çift budur.",
 "P06","Öğrenci her denemenin koşullarını yalnız çizelgeden okur.")
Q("neden_sonuc","uzun şıklı","KG17","orta","Tarih gezisindeki rehber, İstanbul'un fethinde gemilerin karadan nasıl geçirildiğini iki canlandırmayla anlatıyor. 2. durumda daha az kişi gemiyi ilerletebiliyor.\n\n**İki durum arasındaki farkın nedeni hangi seçenekte doğru açıklanmıştır?**",
 ["Yağlı kalaslar ve yuvarlak kütükler sürtünmeyi azalttığı için gemi daha kolay ilerlemiştir.","Yağlı kalaslar ve yuvarlak kütükler sürtünmeyi artırdığı için gemi daha kolay ilerlemiştir.","Kütükler geminin ağırlığını azalttığı için gemiyi daha az kişi çekebilmiştir.","Kütükler hava direncini azalttığı için gemi toprak zeminde daha kolay ilerlemiştir."],
 ["Etkinin yönünü ters kurar; sürtünme artsaydı gemiyi çekmek daha zor olurdu.","Kütükler yalnız zeminle ilişkiyi değiştirir; geminin ağırlığı iki durumda da aynıdır.","Hareketi asıl zorlaştıran etki zemindedir; kütükler havayla teması değiştirmez."],
 "1. durumda gemi taşlı toprağa doğrudan değer ve sürtünme büyüktür. 2. durumda altında yuvarlak kütükler vardır, kalaslara da yağ dökülmektedir. İkisi de sürtünmeyi azaltır; böylece daha az kişi gemiyi çekebilir. Geminin ağırlığı değişmemiştir.",
 "P20","Öğrenci iki durumda zeminde neyin değiştiğini yalnız görselden bulur.")
Q("onculu","öncüllü","KG18","kolay","Bir hentbol takımının yardımcısı maçtan önce hazırlık yapıyor. Oyuncuların parmaklarına reçine sürüyor, ıslanan sahayı kuruluyor ve top arabasının tekerleklerini yağlıyor.\n\n**Buna göre**\nI. Reçine, elle top arasındaki sürtünmeyi artırır.\nII. Sahanın kurulanması, ayakkabıyla zemin arasındaki sürtünmeyi azaltır.\nIII. Yağ, tekerleklerin dönmesini zorlaştıran sürtünmeyi azaltır.\n**ifadelerinden hangileri doğrudur?**",
 ["Yalnız I","I ve II","I ve III","I, II ve III"],
 ["Yağın sürtünmeyi azalttığını hesaba katmaz; III. ifade de doğrudur.","Islak sahanın daha kaygan olduğunu unutur; kurulanan sahada sürtünme artar.","Bütün hazırlıkları doğru sayar; oysa kurulama sürtünmeyi azaltmaz, artırır."],
 "I doğrudur: yapışkan reçine topun elden kaymasını önler. II yanlıştır: su sahayı kayganlaştırır, kurulama ise sürtünmeyi artırır. III doğrudur: yağ, temas eden parçaların birbiri üzerinde kolay kaymasını sağlar.",sira=2)
Q("genelleme","grafikli","KG14","zor","Bir bot üreticisi, taban dişlerinin derinliği dışında her şeyi aynı olan botları toprak zeminde çekiyor. Ölçülen noktalar düzenli bir artış gösteriyor. Dişleri aşınarak 5 mm'ye inen bir bot için ölçüm yapılmamıştır.\n\n**Bu botu kaydırmak için gereken en küçük kuvvet yaklaşık kaç newton olmalıdır?**",
 ["7","10","11,5","13"],
 ["2 mm için ölçülen değeri okur; aranan diş derinliği 5 mm'dir.","4 mm'nin değerini alır; diş biraz daha derin olduğundan kuvvet de büyüktür.","6 mm'nin değerini alır; aşınmış tabanda kuvvet bundan küçük olmalıdır."],
 "Diş derinliği her 2 mm arttığında kuvvet 3 N artmaktadır. 5 mm, 4 mm ile 6 mm'nin tam ortasındadır. Bu nedenle kuvvet 10 N ile 13 N'nin ortası olan yaklaşık 11,5 N olur.",
 "P03","Öğrenci artış düzenini yalnız grafikteki noktalardan çıkarır.",sira=2)
Q("karar_verme","görselli","KG2","orta","Bisiklet tamircisi, bir bisikletin dört yerini işaretleyip çırağına şunu söylüyor: \"Yağı yalnız sürtünmenin azalmasını istediğimiz yere sür. Öteki üç yerde sürtünme bize gerekir.\"\n\n**Çırak, yağı hangi işaretin gösterdiği yere sürmelidir?**",
 ["Yıldız","Üçgen","Daire","Kare"],
 ["Fren pabucunun yağlanmasını uygun bulur; yağlı fren tekerleği tutamaz ve bisiklet duramaz.","Lastiğin yola değen yüzünü seçer; yağlanırsa bisiklet yolda kayar.","Pedalın üst yüzeyini seçer; yağlanan pedalda ayak kayar ve sürücü düşebilir."],
 "Yıldız zinciri gösterir; zincirde sürtünme azalırsa pedal kolay döner ve aşınma azalır. Üçgen fren pabucunu, daire lastiği, kare pedalın üstünü gösterir. Bu üç yerde tutunma gerektiği için sürtünme azaltılmaz.",
 "P24","Öğrenci işaretlerin hangi parçayı gösterdiğini yalnız görselden öğrenir.",sira=0)
Q("hata_bulma","görselli","KG12","zor","Bir öğrenci, dört cisme etki eden sürtünme kuvvetini ya da hava ve su direncini kırmızı okla çizmiştir. Mavi oklar hareket yönünü gösterir. M'de havada düşen bir kutu vardır.\n\n**Öğrenci hangi çizimde kırmızı okun yönünü yanlış çizmiştir?**",
 ["K","L","M","N"],
 ["Kutunun sağa gittiğini, kırmızı okun sola çizildiğini görmez; bu çizim doğrudur.","Su direncinin tekneyle aynı yönde olacağını sanır; tekne sola gider, ok sağadır.","Kaygan yüzeyde sürtünme olmaz diye düşünür; sürtünme azdır ama yine harekete zıttır."],
 "Sürtünme, su direnci ve hava direnci hareketi zorlaştırır; hepsi harekete zıt yönlüdür. K, L ve N'de iki ok ters yönlere bakar. M'de kutu aşağı düşerken kırmızı ok da aşağı çizilmiştir; doğrusu yukarı olmalıydı.",
 "P14","Öğrenci okların yönlerini yalnız çizimlerden okur.",sira=2)
Q("gorus_degerlendirme","bağlam","KG10","orta","Münazara kulübünde bir öğrenci, \"Sürtünme her zaman zararlıdır; makineleri ısıtır, parçaları aşındırır.\" diyor. Arkadaşı bu genellemenin yanlış olduğunu tek bir örnekle göstermek istiyor.\n\n**Arkadaşı hangi örneği verirse genellemeyi çürütür?**",
 ["Islak elle açılamayan kavanozun kuru bezle açılması","Uzun süre çalışan matkap ucunun çok ısınması","Çekilen valizin tekerlek yatağının zamanla aşınması","Yağsız kalan makasın kâğıdı zorlanarak kesmesi"],
 ["Isınmanın istenmediği bir durumdur; genellemeyi çürütmez, destekler.","Aşınma sürtünmenin olumsuz etkisidir; öğrencinin görüşüne yeni bir örnek olur.","Sürtünmenin işi zorlaştırdığı bir durumdur; yararlı olduğunu göstermez."],
 "\"Her zaman\" diyen bir genellemeyi çürütmek için sürtünmenin yararlı olduğu tek bir durum yeter. Kuru bez, elin kapağa tutunmasını sağlayan sürtünmeyi artırır ve kavanoz açılır. Isınan matkap, aşınan yatak ve zor kesen makas ise olumsuz etkilerdir.")
Q("karsilastirma","görselli","KG2","kolay","Akvaryum görevlisi, bir balon balığının tehlike anında su yutarak biçim değiştirdiğini anlatıyor ve balığın iki hâlini gösteriyor.\n\n**Balık 2. hâldeyken yüzmeye çalışırsa ne olur?**",
 ["Suya çarpan yüzeyi büyüdüğü için su direnci artar ve yavaşlar.","Suya çarpan yüzeyi büyüdüğü için su direnci azalır ve hızlanır.","Suya çarpan yüzeyi değişmediği için su direnci aynı kalır.","Dikenleri suyu yardığı için su direnci azalır ve hızlanır."],
 ["Büyük yüzeyin direnci azalttığını sanır; geniş yüzey suyu daha çok iter.","Balığın yaklaşık üç kat genişlediğini fark etmez; yüzey açıkça büyümüştür.","Dikenlerin etkisini büyütür; asıl değişiklik gövdenin top gibi şişmesidir."],
 "1. hâlde balık ince ve uzundur, suyu kolay yarar. 2. hâlde gövde top gibi şişmiştir ve suya karşı duran yüzey büyümüştür. Bu yüzden daha büyük su direnciyle karşılaşır ve daha yavaş yüzer.",
 "P28","Öğrenci balığın biçimindeki değişimi yalnız görselden görür.")
Q("onculu","grafikli","KG1","zor","Bir öğrenci, aynı parça oyun hamurunu önce bilye, sonra yassı disk biçimine getiriyor. İki cismi eşit yükseklikten bir kez boş, bir kez su dolu silindire bırakıyor. Dibe inme sürelerini grafiğe aktarıyor.\n\n**Bu grafiğe bakılarak**\nI. Aynı cisim suda, havadakinden daha büyük dirençle karşılaşmıştır.\nII. Hem havada hem suda disk biçimi daha büyük dirençle karşılaşmıştır.\nIII. Hamurun disk biçiminde daha geç inmesinin nedeni ağırlığının artmasıdır.\n**yargılarından hangilerine varılabilir?**",
 ["Yalnız I","I ve II","II ve III","I, II ve III"],
 ["Yalnız ortamı karşılaştırır; diskin iki ortamda da daha geç indiğini gözden kaçırır.","Biçim değişince ağırlığın değiştiğini sanır ve su ile havayı karşılaştırmaz.","İlk iki yargıyı doğru okur ama hamurun aynı parça olduğunu unutur."],
 "I doğrudur: bilye 1 s yerine 4 s'de, disk 2 s yerine 9 s'de inmiştir. II doğrudur: disk havada da suda da bilyeden geç iner. III yanlıştır: hamur aynı parçadır, ağırlığı değişmez; değişen yalnız biçimidir.",
 "P12","Öğrenci iki biçimin iki ortamdaki sürelerini yalnız grafikten karşılaştırır.",sira=1)
Q("genelleme","bağlam","KG14","kolay","Defne evde üç şey fark ediyor: Kuruyan sabun elinden kaymıyor, ıslanınca kayıyor. Yağlanan fırın tepsisinde kurabiye kolay kayıyor. Losyon sürülen parmaktan yüzük kolay çıkıyor.\n\n**Defne'nin gözlemlerinden hangi genelleme çıkar?**",
 ["Yüzeylerin arasına giren sıvı ya da yağ, sürtünmeyi azaltır.","Yüzeylerin arasına giren sıvı ya da yağ, sürtünmeyi artırır.","Sürtünme yalnız elimizle tuttuğumuz cisimlerde oluşur.","Cisimler küçüldükçe yüzeyde kaymaları kolaylaşır."],
 ["Gözlemlerin yönünü ters kurar; ıslak, yağlı ve losyonlu yüzeylerde kayma kolaylaşmıştır.","Kurabiye ile tepsi örneğini atlar; o gözlemde elle tutma yoktur.","Cisimlerin büyüklüğü hiçbir gözlemde değiştirilmemiştir; ortak yön kayganlaşmadır."],
 "Üç gözlemin ortak yönü, iki yüzeyin arasına su, yağ ya da losyon girmesi ve kaymanın kolaylaşmasıdır. Kaymanın kolaylaşması sürtünmenin azaldığını gösterir. Gözlemler başka bir etkeni karşılaştırmaz.")
Q("tanilayici_agac","görselli","KG18","orta","Bir öğrenci dallanmış ağaçtaki her ifadeyi okuyor. İfade doğruysa D, yanlışsa Y yolundan ilerliyor ve bütün kararlarını doğru veriyor.\n\n**Bu öğrenci ağacın hangi çıkışına ulaşır?**",
 ["1. çıkış","2. çıkış","3. çıkış","4. çıkış"],
 ["Balığın suda kaydığını, su direnciyle karşılaşmadığını düşünürse bu çıkışa gider.","Yağın sürtünmeyi artırdığını ve paraşütün hava direncini azalttığını sanırsa buraya varır.","Yağın etkisini yanlış bilir; paraşüt cümlesinin yanlış olduğunu görse de yolu baştan şaşmıştır."],
 "İlk ifade doğrudur: yağ, zincirdeki sürtünmeyi azaltır; D yolu izlenir. Ulaşılan ikinci ifade de doğrudur: balık suda ilerlerken su direnciyle karşılaşır; yine D yolu izlenir. Böylece 1. çıkışa ulaşılır.",
 "P07","Öğrenci ifadeleri ve çıkışları yalnız ağaçtan okur.",sira=0)
Q("deney_yorumlama","görselli","KG5","orta","Buz sporlarından körlingde oyuncular, kayan taşın önündeki buzu fırçalar. Antrenör, aynı biçimde atılan iki taşın durduğu yeri karşılaştırıyor. 2. atışta buz fırçalanmıştır.\n\n**Bu karşılaştırmadan fırçalamanın etkisi için ne söylenebilir?**",
 ["Buzu pürüzsüzleştirip sürtünmeyi azaltır, taş daha uzağa gider.","Buzu pürüzlendirip sürtünmeyi artırır, taş daha uzağa gider.","Buzu pürüzsüzleştirip sürtünmeyi artırır, taş daha erken durur.","Buzdaki sürtünmeyi bütünüyle yok eder, taş hiç durmadan gider."],
 ["Parlayan buzu pürüzlü sanır; ayrıca sürtünme artsaydı taş daha erken dururdu.","Yüzeyi doğru görür ama sonucu ters kurar; fırçalanan yolda taş daha uzağa gitmiştir.","2. atışta da taşın durduğunu görmez; sürtünme azalmış ama yok olmamıştır."],
 "Üstteki yolda buz pürüzlüdür ve taş yolun ortasına varmadan durmuştur. Alttaki yolda taşın önü parlaktır ve taş yolun sonuna yaklaşmıştır. Atışlar aynı olduğuna göre fırçalama sürtünmeyi azaltmıştır; taş yine de durduğu için sürtünme yok olmamıştır.",
 "P22","Öğrenci buzun yüzeyini ve taşların durduğu yeri yalnız görselden karşılaştırır.")
Q("veri_yorumlama","uzun şıklı","KG3","zor","Gıcırdayan bir kapının menteşesine her seferinde bir damla yağ ekleniyor. Her damladan sonra kapıyı döndürmek için gereken kuvvet ölçülüyor.\n\n**Grafikteki ölçümler hangi çıkarımı destekler?**",
 ["İlk damlalar sürtünmeyi azaltır; üç damladan sonra eklenen yağ sonucu değiştirmez.","Eklenen her damla sürtünmeyi aynı miktarda azaltır; beşinci damla da kuvveti düşürür.","İlk damlalar sürtünmeyi artırır; üç damladan sonra sürtünme azalmaya başlar.","Üç damla yağ sürtünmeyi yok eder; bundan sonra kapıyı döndürmek için kuvvet gerekmez."],
 ["Düşüşün hep aynı olduğunu sanır; azalma 3 N, 2 N, 1 N olmuş, sonra durmuştur.","Kuvvetin düşmesini sürtünme artışı diye okur; 12 N'den 6 N'ye iniş azalmayı gösterir.","Çizginin yatay olmasını sıfır sanır; kapı hâlâ 6 N kuvvetle dönmektedir."],
 "Kuvvet yağsızken 12 N'dir; ilk üç damlada 9, 7 ve 6 N olur. Yani sürtünme azalmıştır. Üçüncü damladan sonra kuvvet hep 6 N kalır; fazla yağ sonucu değiştirmez. 6 N'lik kuvvet hâlâ gerektiği için sürtünme yok olmamıştır.",
 "P04","Öğrenci kuvvetin nasıl değiştiğini yalnız grafikten izler.")
Q("varsayim","bağlam","KG5","orta","Bir öğrenci kahvaltı masasında, \"Şu anda yalnız masayla tabaklar arasındaki sürtünme kalksaydı ne olurdu?\" diye düşünüyor. Masa tam yatay değil, pencereye doğru çok az eğiktir.\n\n**Bu durumda tabaklara ne olması beklenir?**",
 ["Pencere yönünde kayarlardı.","Pencerenin tersi yönünde kayarlardı.","Yerlerinde daha sıkı dururlardı.","Ağırlıklarını kaybedip havalanırlardı."],
 ["Kaymanın yokuş yukarı olacağını sanır; tabaklar masanın alçak kenarına yönelir.","Sürtünmenin cisimleri ittiğini düşünür; oysa tabağı yerinde tutan sürtünmedir.","Sürtünmeyi yer çekimiyle karıştırır; sürtünme kalkınca ağırlık değişmez."],
 "Hafif eğik masada tabakları yerinde tutan etki sürtünmedir. Sürtünme kalkarsa tabaklar masanın alçak olan pencere tarafına kayar. Yer çekimi değişmediği için tabaklar havalanmaz.")
Q("karsilastirma","görselli","KG12","kolay","Bir belgeselde uçan sincabın ağaçtan ağaca geçerken aldığı iki duruş gösteriliyor. Sincap yere yavaş yaklaşmak istediğinde bunlardan birini kullanıyor.\n\n**Sincabın yavaş inmek için aldığı duruş ve bu duruşun yaptığı iş hangisidir?**",
 ["1. duruş; paraşüt gibi hava direncini artırır.","2. duruş; paraşüt gibi hava direncini artırır.","1. duruş; ok gibi hava direncini azaltır.","2. duruş; ok gibi hava direncini azaltır."],
 ["Toplanmış gövdeyi paraşüte benzetir; bu duruşta havaya çarpan yüzey küçüktür.","Duruşu doğru seçer ama açılan derinin havayı daha çok karşıladığını görmez.","Dar gövdenin etkisini doğru söyler; ancak bu etki inişi yavaşlatmaz, hızlandırır."],
 "1. duruşta bacaklar açılmış, aradaki deri gergin bir kumaş gibi yayılmıştır. Havaya çarpan yüzey büyüdüğü için hava direnci artar ve iniş yavaşlar. 2. duruşta gövde dardır; hava direnci azdır.",
 "P19","Öğrenci hangi duruşta derinin açık olduğunu yalnız görselden görür.")
Q("veri_yorumlama","grafikli","KG6","orta","Bir dokuma fabrikasında yılın ilk altı ayında aşındığı için değiştirilen parçalar sayılmıştır. Bakım ekibi, bu aylardan birinin ilk günü makineleri düzenli yağlamaya başlamış ve sonraki aylarda da sürdürmüştür.\n\n**Grafiğe göre düzenli yağlama büyük olasılıkla hangi ayın ilk günü başlamıştır?**",
 ["Şubat","Mart","Nisan","Mayıs"],
 ["En yüksek sütunu seçer; yağlama başlasaydı parça sayısı artmaz, düşerdi.","Şubattan marta olan küçük düşüşe bakar; mart, ocakla aynı düzeydedir.","En düşük sütunu seçer; büyük düşüş bir ay önce gerçekleşmiştir."],
 "Yağlama sürtünmeyi ve aşınmayı azaltır; bu yüzden değişen parça sayısı düşmelidir. Ocak, şubat ve martta sayı 9 ile 10 arasındadır. Nisanda birden 4'e inmiş ve düşük kalmıştır; yağlama nisan başında başlamış olmalıdır.",
 "P16","Öğrenci aylara göre değişen parça sayılarını yalnız grafikten okur.",sira=2)
Q("hata_bulma","görselli","KG4","orta","Bir grup öğrenci, \"Halı mı, cam mı arabayı daha çabuk durdurur?\" sorusunu araştırmak için iki düzenek kuruyor. Öğretmenleri, arabaları bırakmadan önce düzeltme yapmalarını istiyor.\n\n**Gruptaki öğrenciler hangi düzeltmeyi yapmalıdır?**",
 ["Rampaları eşit yükseklikte kurmalıdır.","İki yolu da aynı halıyla kaplamalıdır.","1. düzenekte daha ağır bir araba kullanmalıdır.","Arabaları farklı zamanlarda bırakmalıdır."],
 ["Araştırılan etkeni ortadan kaldırır; iki yol aynı olursa zemin karşılaştırılamaz.","Düzeltme yerine yeni bir fark ekler; arabaların aynı kalması gerekir.","Bırakma zamanı alınan yolu değiştirmez; asıl fark rampalarda kalır."],
 "Araştırılan etken yolun cinsidir; bu yüzden yollar farklı, geri kalan her şey aynı olmalıdır. Arabalar aynıdır, ancak 1. düzenekte rampa altı kitabın, 2. düzenekte iki kitabın üstündedir. Rampalar eşitlenmezse sonucun nedeni anlaşılamaz.",
 "P27","Öğrenci rampaların eşit olmadığını yalnız görselden fark eder.")
Q("kanit_secme","bağlam","KG18","zor","Bir yazar, bilim dergisinde \"Bazı işlerde sürtünmeyi aynı araçta hem artırır hem azaltırız.\" görüşünü savunuyor. Yazısına bu görüşün iki yanını birden gösteren tek bir örnek koyacak.\n\n**Yazarın görüşüne en uygun kanıt hangisidir?**",
 ["Kayakçının kayağının altını cilalaması, batonunun ucunu ise sivri ve pürüzlü seçmesi","Kaykaycının tekerlek yataklarını yağlaması, sonra dönen vidaları da yağlaması","Kalecinin pürüzlü eldiven takması, ayrıca tabanı çivili ayakkabı giymesi","Kürekçinin teknenin altını cilalaması, teknenin ucunu da sivri yaptırması"],
 ["İki işlem de sürtünmeyi azaltır; görüşün artırma yanı kanıtlanmamış olur.","İki seçim de tutunmayı artırır; azaltılan bir sürtünme örnekte yoktur.","İki işlem de su direncini azaltır; aynı araçta artırılan bir sürtünme gösterilmemiştir."],
 "Görüşü desteklemek için hem azaltma hem artırma bulunmalıdır. Kayağın altı cilalanınca karla sürtünme azalır ve kayma kolaylaşır; batonun sivri, pürüzlü ucu ise kara tutunur. Öteki örneklerin her birinde iki işlem de aynı yöndedir.")
Q("model_benzetme","görselli","KG7","zor","Bir laboratuvarda K, L ve M levhalarının yüzeyleri büyütülerek çizilmiştir. Aynı kutu bu levhalarda çekildiğinde 1. ölçümde 2 N, 2. ölçümde 7 N, 3. ölçümde 4 N okunmuş; ancak levhaların adı yazılmamıştır.\n\n**Ölçümler ile levhalar hangi seçenekte doğru eşleştirilmiştir?**",
 ["1: M, 2: L, 3: K","1: L, 2: M, 3: K","1: K, 2: L, 3: M","1: M, 2: K, 3: L"],
 ["En düz yüzeyde en büyük kuvvetin gerektiğini sanır; eşleştirme ters döner.","Ölçümleri levhaların diziliş sırasıyla eşler; M'nin K'den daha düz olduğuna bakmaz.","En düz levhayı doğru bulur ama K ile L'nin çıkıntılarını karıştırır."],
 "Çizimde M neredeyse düz, K küçük çıkıntılı, L ise derin çıkıntılıdır. Yüzey ne kadar pürüzlüyse aynı kutuyu çekmek o kadar büyük kuvvet ister. Bu yüzden 2 N M'nin, 4 N K'nin, 7 N L'nin ölçümüdür.",
 "P05","Öğrenci levhaların pürüzlülüğünü yalnız büyütülmüş çizimden görür.")
Q("karsilastirma","görselli","KG1","kolay","Bir nakliyeci aynı gardırobu aynı halının üzerinde üç farklı yolla taşımayı deniyor.\n\n**Gardırobu ilerletmek için en büyük kuvvet hangi denemede, neden gerekir?**",
 ["2. denemede; çünkü ayaklar halıya doğrudan sürtünür.","1. denemede; çünkü tekerlekler halıya daha çok sürtünür.","3. denemede; çünkü plastik altlıklar halıyı pürüzlendirir.","Üçünde de eşittir; çünkü gardırop ve halı aynıdır."],
 ["Tekerleklerin dönerek sürtünmenin zorlaştırıcı etkisini azalttığını bilmez.","Kaygan plastiğin yüzeyi pürüzlendirdiğini sanır; altlık kaymayı kolaylaştırır.","Yalnız aynı kalanlara bakar; halıya değen parçaların değiştiğini gözden kaçırır."],
 "Gardırop ve halı aynıdır; değişen, halıya neyin değdiğidir. 1. denemede tekerlekler döner, 3. denemede kaygan altlıklar vardır. 2. denemede tahta ayaklar halıya gömülür; sürtünme en büyüktür ve en büyük kuvvet burada gerekir.",
 "P26","Öğrenci gardırobun altında ne olduğunu yalnız görselden bulur.")
# ================= TEST 26-50
Q("siniflandirma","tablolu","KG7","zor","Bir öğrenci dört durumu yalnız harfle adlandırıp özelliklerini çizelgeye işliyor. Artı işareti özelliğin bulunduğunu gösteriyor.\n\n**\"Paraşütçünün yavaşça yere inmesi\" ve \"makine dişlilerinin birbirine sürtünmesi\" hangi harflerle gösterilmiştir?**",
 ["Paraşütçü M, dişliler N","Paraşütçü L, dişliler K","Paraşütçü M, dişliler K","Paraşütçü L, dişliler N"],
 ["Paraşütü sıvı ortama koyar ve dişlilerde sürtünmenin artmasının istendiğini sanır.","Paraşütçüyü doğru bulur; dişlilerde sürtünmenin artırılmak istenmediğini gözden kaçırır.","Dişlileri doğru bulur; ancak L'nin sıvı içinde gerçekleştiğine dikkat etmez."],
 "Paraşütçü gaz olan havada iner ve yavaşlamak için direncin artması istenir; bu özellikler M'dedir. Dişliler katıdır; ısınıp aşınmamaları için sürtünmenin artması istenmez. Katı yüzeyde gerçekleşip son satırı eksi olan durum N'dir.",
 "P10","Öğrenci harflerin özelliklerini yalnız çizelgeden okur.")
Q("neden_sonuc","görselli","KG3","kolay","Yüzme kursunda aynı çocuk, havuzun derinliği farklı üç bölümünde aynı hızla yürümeye çalışıyor.\n\n**Çocuk en çok hangi bölümde zorlanır ve bunun nedeni nedir?**",
 ["L'de; vücudunun suya çarpan bölümü en büyüktür.","K'de; vücudunun suya çarpan bölümü en küçüktür.","M'de; ayakları suyun altındaki zemine değmez.","L'de; vücudunun havaya çarpan bölümü en büyüktür."],
 ["Az suyun daha çok direnç oluşturduğunu sanır; bilek düzeyinde direnç en azdır.","Üç bölümde de çocuğun zeminde yürüdüğünü görmez; M'de su dize kadardır.","Bölümü doğru seçer ama nedeni havaya bağlar; L'de vücudun çoğu suyun içindedir."],
 "Su K'de bileğe, M'de dize, L'de göğse kadar gelir. Vücudun suya çarpan bölümü büyüdükçe su direnci artar. Bu nedenle çocuk en çok L'de zorlanır.",
 "P21","Öğrenci suyun vücutta nereye kadar geldiğini yalnız görselden görür.")
Q("hipotez_sinama","bağlam","KG9","zor","Efe, \"Islak ip, kuru ipten daha az sürtünür.\" hipotezini sınayacak. Aynı kutuyu önce kuru, sonra ıslak iple bağlayıp aynı borunun üzerinden sarkıtıyor. İki ipin kaydığı anda dinamometrede okunan değerleri yazıyor.\n\n**Efe'nin sonucuna güvenebilmek için ayrıca hangi bilgi gerekir?**",
 ["İki ipin kalınlığının ve cinsinin aynı olup olmadığı","Dinamometrenin hangi renkte ve hangi marka olduğu","Kutunun içinde hangi eşyaların bulunduğu","Deneyin haftanın hangi gününde yapıldığı"],
 ["Aletin rengi ve markası ipin sürtünmesini değiştirmez; önemli olan aynı aletin kullanılmasıdır.","Kutu iki denemede de aynıdır; içindekileri bilmek ipleri karşılaştırmaya katkı sağlamaz.","Günün adı sonucu etkilemez; asıl karıştırıcı fark iplerin kendisinde olabilir."],
 "Efe'nin araştırdığı etken ipin ıslak ya da kuru olmasıdır. İplerin kalınlığı ya da cinsi de farklıysa sonucun nedeni bilinemez. Kutu ve boru zaten aynıdır; iplerin geri kalan özelliklerinin de aynı olduğu bilinmelidir.")
Q("model_benzetme","görselli","KG12","orta","Resim atölyesinde aynı kömür kalemle, aynı bastırmayla üç kâğıda birer çizgi çekiliyor. Çizgiler büyüteçle inceleniyor. Koyu ve gölgeli bir resim yapmak isteyen Duru, kalemin en çok sürtündüğü kâğıdı seçecek.\n\n**Duru hangi kâğıdı seçmelidir?**",
 ["M; pürüzlü yüzeyi kalemi daha çok aşındırır.","L; pürüzsüz yüzeyi kalemi daha çok aşındırır.","K; orta pürüzlü yüzeyi en koyu izi bırakır.","L; soluk izi sürtünmenin en fazla olduğunu gösterir."],
 ["Cam gibi düz kâğıtta kalem kayar; iz soluk kalmıştır, yani aşınma azdır.","K'deki izin beyaz benekli ve orta koyulukta olduğunu görmez; en koyu iz M'dedir.","Soluk izi yanlış yorumlar; kalem az sürtündüğü için az iz bırakmıştır."],
 "Kalem, kâğıda sürtünerek aşınır ve iz bırakır. M'nin yüzeyi çok pürüzlü, izi kalın ve koyudur. L'nin yüzeyi pürüzsüz, izi soluktur. Sürtünmenin en fazla olduğu kâğıt M'dir.",
 "P23","Öğrenci kâğıtların dokusunu ve izin koyuluğunu yalnız görselden karşılaştırır.")
Q("hata_bulma","görselli","KG4","orta","Bir grup, sürtünmenin olumlu ve olumsuz etkilerini balık kılçığı üzerinde göstermiştir. Öğretmenleri bir örneğin yanlış tarafa yazıldığını söyler.\n\n**Kılçıkta yeri değiştirilmesi gereken örnek hangisidir?**",
 ["1. örnek","2. örnek","3. örnek","4. örnek"],
 ["Kalemin aşınmasına takılır; iz bırakmak kalemin işidir ve burada sürtünme yararlıdır.","Durmayı olumsuz sanır; fren yapan otobüsün durabilmesi sürtünmenin yararıdır.","Aşınmayı olumlu sayar; tabanın incelmesi ayakkabıyı eskitir, yeri doğrudur."],
 "Kalemin yazması ve otobüsün durması işimize yarar; olumlu tarafta olmaları doğrudur. Tabanın aşınması zararlıdır ve olumsuz taraftadır. Tırmanıcının kayaya tutunması ise yararlıdır; olumlu tarafa yazılmalıydı.",
 "P08","Öğrenci örneklerin hangi tarafa yazıldığını yalnız kılçıktan görür.",sira=3)
Q("gorus_degerlendirme","görselli","KG2","orta","Bir öğrenci, aynı defterden kopardığı üç özdeş kâğıda farklı biçimler verip aynı anda bırakıyor. Üç arkadaşı düşüşü yorumluyor.\nIşıl: \"En geride kalan kâğıt en hafif olandır.\"\nBora: \"Havaya çarpan yüzey küçüldükçe hava direnci azalmıştır.\"\nSelim: \"Hava direnci yalnız düz kâğıda etki etmiştir.\"\n\n**Düşüşün görüntüsünü kimler doğru yorumlamıştır?**",
 ["Yalnız Bora","Yalnız Işıl","Işıl ve Selim","Bora ve Selim"],
 ["Kâğıtların özdeş olduğunu unutur; katlamak ya da buruşturmak ağırlığı değiştirmez.","İki yanlış yorumu birleştirir; ağırlıklar eşittir ve direnç bütün kâğıtlara etki eder.","Bora'yı doğru bulur; katlanmış kâğıdın da toptan geride kaldığına dikkat etmez."],
 "Açık kâğıt en yukarıda, katlanmış kâğıt ortada, top biçimindeki kâğıt en aşağıdadır. Kâğıtlar özdeş olduğundan ağırlıkları eşittir. Yüzey küçüldükçe hava direnci azalmış, düşüş hızlanmıştır. Direnç üç kâğıda da etki eder ama büyüklüğü farklıdır.",
 "P18","Öğrenci kâğıtların biçimini ve aynı andaki yerini yalnız görselden görür.")
Q("onculu","öncüllü","KG5","orta","Bir havayolu şirketi, uçakların dış yüzeyindeki eski ve kabarmış boyayı kazıtıp yerine çok düzgün bir kaplama yaptırıyor. Uçakların biçimi ve taşıdığı yük aynı kalıyor.\n\n**Kaplamadan sonra uçuşlarda**\nI. gövdeyle hava arasındaki sürtünmenin azalması,\nII. aynı yol için harcanan yakıtın azalması,\nIII. hava direncinin bütünüyle ortadan kalkması\n**durumlarından hangileri beklenir?**",
 ["Yalnız I","I ve II","I ve III","I, II ve III"],
 ["Direnç azalınca uçağı ilerletmenin kolaylaşacağını ve yakıt kullanımının düşeceğini düşünmez.","Azalmayı yok olma sanır; uçak hava içinde ilerlediği sürece dirençle karşılaşır.","İlk iki sonucu doğru bulur ama direncin sıfıra ineceğini de kabul eder."],
 "I beklenir: pürüz azalınca sürtünme azalır. II beklenir: direnç azaldığında uçağı ilerletmek için daha az yakıt gerekir. III beklenmez: uçak yine havanın içinde hareket ettiği için hava direnci azalır ama yok olmaz.",sira=1)
Q("karar_verme","görselli","KG13","zor","Depodaki sandıklar tıra kaydırılarak götürülecektir. Eş karelerden oluşan dört yoldan biri seçilecektir. Halı ve çakılda sürtünme fazla, cilalı betonda azdır. İşçiler, sürtünmenin fazla olduğu bölümün en kısa olmasını istiyor.\n\n**İşçiler plandaki yollardan hangisini seçmelidir?**",
 ["K","L","M","N"],
 ["İlk iki kareyi sayıp halı karesini atlar; pürüzlü bölüm toplam üç karedir.","Tek parça olduğu için pürüzlü bölümü kısa sanır; ardışık dört çakıl kare vardır.","Tek tek duran kareleri önemsemez; halı ve çakıl toplamı üç kareyi bulur."],
 "Her yolda halı ve çakıl kareleri birlikte sayılır. K'de 3, L'de 2, M'de 4, N'de 3 pürüzlü kare vardır. Bütün yollar sekiz kare olduğundan sürtünmesi fazla bölümü en kısa olan yol L'dir.",
 "P11","Öğrenci yolların zeminini yalnız plandan sayar.",sira=1)
Q("karar_verme","görselli","KG8","kolay","Bir aile, evde sorun yaşadığı dört yeri işaretliyor. Yıldızlı yerde ayakları kaydığı için oraya kaydırmaz kauçuk şerit yapıştırıyor.\n\n**Aynı şerit, sürtünmenin artması gereken başka hangi işaretli yere de yapıştırılmalıdır?**",
 ["Daire","Üçgen","Kare","Üçgen ve kare"],
 ["Paslı menteşede sürtünme zaten fazladır; oraya şerit değil yağ gerekir.","Sıkışan çekmecenin rayında sürtünme azaltılmalıdır; şerit çekmeceyi daha çok zorlar.","İki yerde de sürtünmenin azalması gerekir; artırmak sorunları büyütür."],
 "Daire, kenarları parlamış merdiven basamaklarını gösterir; burada kaymayı önlemek için sürtünme artırılmalıdır. Üçgen paslı menteşeyi, kare sıkışan çekmeceyi gösterir. Bu ikisinde ise sürtünmenin azaltılması gerekir.",
 "P32","Öğrenci işaretlerin gösterdiği yerleri yalnız görselden öğrenir.")
Q("dy_dizisi","bağlam","KG18","orta","Bilgi yarışmasında sunucu dört cümle okuyor. Yarışmacı doğru cümleye D, yanlış cümleye Y diyecek.\n1. Suda ilerleyen kano, su direnciyle karşılaşır.\n2. Sürtünme kuvveti hareketle aynı yöndedir.\n3. Lastiklere takılan kar zinciri sürtünmeyi artırır.\n4. Hava direnci yalnız çok hızlı cisimlere etki eder.\n\n**Bütün cümleleri doğru değerlendiren yarışmacının cevapları hangisidir?**",
 ["D, Y, D, Y","D, D, Y, D","Y, Y, D, D","D, Y, Y, D"],
 ["Sürtünmenin yönünü ters bilir ve zincirin tutunmayı artırdığını kabul etmez.","Kanonun suda dirençle karşılaşmadığını sanır; dördüncü cümleyi de doğru sayar.","Zincirin etkisini ters bilir ve yavaş cisimlerin hava direnciyle karşılaşmadığını düşünür."],
 "1 doğrudur: su, kanonun hareketini zorlaştırır. 2 yanlıştır: sürtünme harekete zıt yönlüdür. 3 doğrudur: zincir karda tutunmayı artırır. 4 yanlıştır: havada yavaşça düşen bir tüy de hava direnciyle karşılaşır.")
Q("deney_tasarimi","görselli","KG11","zor","Bir okulun maket kulübü, teknenin ön biçiminin su direncini nasıl etkilediğini araştıracak. Dört tekneyi aynı iple, aynı kuvvetle havuzda çekecekler. Tekneler aynı tahtadan yapılmıştır.\n\n**Kulüp bu soru için hangi iki tekneyi birlikte denemelidir?**",
 ["K ve M","K ve L","L ve M","M ve N"],
 ["Ön biçimle birlikte yükün de değiştiğini görmez; K'de iki, L'de dört bilye vardır.","İkisinin de önünün küt olduğunu görmez; bu çiftte yalnız yük değişir.","Ön biçimleri farklıdır ama biri iki, öteki dört bilye taşır; iki etken birden değişir."],
 "Araştırılan etken ön biçimdir; yük ve boy aynı kalmalıdır. K'nin önü sivri, M'nin önü küttür; ikisi de 20 cm'dir ve ikişer bilye taşır. L ve N dörder bilye taşıdığı için K ya da M ile eşleştirilmez.",
 "P15","Öğrenci teknelerin ön biçimini ve yükünü yalnız çizimden okur.")
Q("veri_yorumlama","görselli","KG6","kolay","Trafik eğitim alanında aynı araba üç yolda da aynı hızla giderken aynı çizgide fren yapıyor. Uzman, lastik izlerine bakarak yolların hangisinin kaygan olduğunu buluyor.\n\n**Lastik izlerine göre en kaygan yol hangisidir?**",
 ["K yolu","L yolu","M yolu","Üç yol da eşittir"],
 ["Orta uzunluktaki izi seçer; araba L yolunda daha uzun süre kaymıştır.","En kısa izi seçer; araba orada çabuk durmuştur, yani sürtünme en fazladır.","Arabanın ve hızın aynı olmasına bakar; durma yerleri açıkça farklıdır."],
 "Araba ve hız aynı olduğuna göre izlerin farkı yoldan gelir. En uzun iz L yolundadır; araba en geç orada durmuştur. Geç durmak sürtünmenin az, yani yolun kaygan olduğunu gösterir.",
 "P25","Öğrenci fren izlerinin uzunluğunu yalnız görselden karşılaştırır.",sira=1)
Q("neden_sonuc","bağlam","KG17","zor","Bir uzay kapsülünün Dünya'ya dönüşü şu olaylarla anlatılıyor:\n1. Hava direnci kapsülü yavaşlatır.\n2. Kapsül havanın içine çok hızlı girer.\n3. Paraşütler açılır, hava direnci daha da artar.\n4. Kapsül yere yumuşak iner.\n5. Kapsülün dış yüzeyi sürtünmeyle çok ısınır.\nIsınma ile yavaşlama aynı anda başlar; anlatımda ısınma yavaşlamadan önce yazılacaktır.\n\n**Olayların doğru sırası hangi seçenekte verilmiştir?**",
 ["2, 5, 1, 3, 4","5, 2, 1, 3, 4","2, 5, 3, 1, 4","2, 1, 3, 5, 4"],
 ["Isınmayı havaya girişten önce yazar; hava yokken kapsülü ısıtan sürtünme oluşmaz.","Paraşütü çok hızlıyken açtırır; kapsül önce hava direnciyle yavaşlar.","Isınmayı paraşütten sonraya koyar; ısınma kapsülün en hızlı olduğu bölümde başlar."],
 "Kapsül önce havanın içine girer (2). Hızlı hareket ederken havayla sürtünür ve ısınır (5), aynı zamanda yavaşlar (1). Yavaşlayınca paraşütler açılır (3) ve kapsül yere yumuşak iner (4).")
Q("karsilastirma","görselli","KG15","orta","Bir kargo şirketi aynı model üç kamyonu aynı hızla kullanıyor. Hava akımının kasaya yumuşak geçtiği kamyonda hava direnci az, akımın çarpıp girdap yaptığı kamyonda fazladır. Şirket en az yakıt harcayan kamyonu uzun yola gönderecek.\n\n**Şirket hangi kamyonu, hangi nedenle uzun yola göndermelidir?**",
 ["L; kabin üstündeki eğik parça hava direncini azaltır.","K; kabinin üstünün boş olması hava direncini yok eder.","M; kabin üstündeki yük hava akımını yumuşatır.","L; kabin üstündeki eğik parça hava direncini artırır."],
 ["Boş kabini avantaj sanır; hava kasanın düz ön yüzüne çarpıp girdap yapmaktadır.","Dik duran yükün akımı bozduğunu görmez; en çok girdap bu kamyondadır.","Kamyonu doğru seçer ama etkiyi ters söyler; direnç artsaydı yakıt artardı."],
 "K'de hava akımı kasanın düz yüzüne çarpar, M'de yük nedeniyle daha da karışır. L'de eğik parça havayı kasanın üstünden yumuşakça geçirir. Hava direnci azalınca aynı hız için daha az yakıt gerekir.",
 "P30","Öğrenci hava akımının hangi kamyonda yumuşak geçtiğini yalnız görselden görür.")
Q("hata_bulma","grafikli","KG4","zor","Bir öğrenci kumaş çapını büyüterek oyuncak paraşütün inme süresini ölçüyor. Paraşütleri hep aynı yükseklikten bırakıyor. Noktaları grafiğe koyunca birinin ötekilerin düzenine uymadığını görüyor.\n\n**Öğrenci hangi çaptaki paraşütün ölçümünü yinelemelidir?**",
 ["30 cm","40 cm","50 cm","60 cm"],
 ["Bu nokta, 20 cm'ninkinden biraz yukarıdadır; büyüyen çapla artan düzene uyar.","Süre büyük bir sıçrama yapmış görünür; sıçrama bir önceki noktanın çok düşük olmasındandır.","En büyük süreyi hatalı sayar; en geniş kumaşın en geç inmesi beklenen sonuçtur."],
 "Kumaş büyüdükçe hava direnci artar ve inme süresi uzar. 20, 30, 50 ve 60 cm noktaları bu artışa uyar. 40 cm'de süre 1,2 s'ye düşmüştür; bu, 20 cm'nin süresinden bile kısadır. Ölçüm yinelenmelidir.",
 "P13","Öğrenci düzene uymayan noktayı yalnız grafikten bulur.",sira=1)
Q("model_benzetme","bağlam","KG12","kolay","Bir öğretmen sürtünmeyi modellemek için iki diş fırçasını kıllı yüzleri birbirine değecek biçimde kaydırıyor. Kıllar birbirine takılıyor ve fırçalar zor hareket ediyor. Sonra fırçaları sap taraflarıyla kaydırıyor.\n\n**Modeldeki kıllar, gerçek yüzeylerde neyi temsil eder?**",
 ["Yüzeydeki küçük girinti ve çıkıntıları","Yüzeylerin arasına sürülen yağı","Cismi hareket ettiren itme kuvvetini","Cismi aşağı çeken yer çekimini"],
 ["Yağ takılmayı azaltır; modelde ise kıllar hareketi zorlaştırmaktadır.","Fırçaları iten şey öğretmenin elidir; kıllar hareketi başlatmaz, zorlaştırır.","Kılların takılması yan yana kaydırırken olur; yer çekimiyle ilgisi yoktur."],
 "Kıllar birbirine takıldığı için fırçalar zor kayar. Gerçek yüzeylerde de gözle zor görülen girinti ve çıkıntılar birbirine takılarak hareketi zorlaştırır. Pürüzsüz sap tarafı ise az pürüzlü bir yüzeyi temsil eder.")
Q("neden_sonuc","görselli","KG17","orta","Bir teknisyen, aynı süre çalışmış iki dişli kutusunun kapağını açıyor. Birinde dişler kırılıp incelmiş, tabanda metal tozu birikmiş.\n\n**1. kutudaki durumu ortaya çıkaran olaylar hangi sırayla gerçekleşmiştir?**",
 ["Yağ yok → sürtünme arttı → dişler ısındı ve aşındı","Yağ yok → sürtünme azaldı → dişler ısındı ve aşındı","Yağ var → sürtünme arttı → dişler ısındı ve aşındı","Dişler aşındı → yağ bitti → sürtünme azaldı"],
 ["Yağsız yüzeyde sürtünmenin azaldığını sanır; azalsaydı ısınma ve aşınma da az olurdu.","Kutuların durumunu karıştırır; yağla kaplı olan dişliler 2. kutudadır.","Sonucu neden yerine koyar; aşınma, yağsız çalışmanın sonucudur."],
 "1. kutuda dişliler kurudur, 2. kutuda ince bir yağ tabakasıyla kaplıdır. Yağ olmayınca metal yüzeyler birbirine daha çok sürtünür. Artan sürtünme dişlileri ısıtmış ve aşındırmıştır; metal tozu da aşınmanın izidir.",
 "P29","Öğrenci hangi kutuda yağ bulunduğunu yalnız görselden görür.")
Q("olumsuz_kok","bağlam","KG10","kolay","Bir spor mağazası, tutunmayı artıran ürünleri ayrı bir rafta topluyor. Görevli rafa dört ürün koyuyor ancak birini yanlış seçiyor.\n\n**Hangi ürün sürtünmeyi artırmak için <u>kullanılmaz</u>?**",
 ["Kaykay yatağı için ince yağ","Halter sporcusu için el tozu","Raket sapı için pütürlü bant","Kaleci için pürüzlü eldiven"],
 ["El tozu teri kurutur ve halterin elden kaymasını önler; sürtünmeyi artırır.","Pütürlü bant raketin dönmesini önler; el ile sap arasındaki sürtünmeyi artırır.","Pürüzlü eldiven topu tutmayı kolaylaştırır; bu da sürtünmenin artmasıyla olur."],
 "El tozu, pütürlü bant ve pürüzlü eldiven, el ile tutulan cisim arasındaki sürtünmeyi artırır. Yağ ise kaykay yatağındaki parçaların kolay dönmesi için sürtünmeyi azaltır. Bu rafa yanlış konan ürün yağdır.")
Q("genelleme","bağlam","KG14","kolay","Bilim kampında bir eğitmen üç örnek veriyor: Yüzücü bone takınca suda daha kolay ilerler. Uçakların burnu yuvarlak ve incedir. Yunusun gövdesi baştan kuyruğa doğru incelir.\n\n**Bu üç örneğin ortak yönü hangisidir?**",
 ["Biçim, su ya da hava direncini azaltmaya yardım eder.","Biçim, su ya da hava direncini artırmaya yardım eder.","Biçim, cismin ağırlığını azaltmaya yardım eder.","Biçim, katı yüzeye tutunmaya yardım eder."],
 ["Etkinin yönünü ters kurar; örneklerin hepsinde ilerlemek kolaylaşmaktadır.","Biçim değişince ağırlığın azaldığını sanır; bone ağırlığı azaltmaz.","Ortamı karıştırır; üç hareket de su ya da hava içinde gerçekleşir."],
 "Bone, uçağın burnu ve yunusun gövdesi suyun ya da havanın kolayca akıp geçmesini sağlar. Böylece ilerlemeyi zorlaştıran direnç azalır. Örneklerde ağırlığı azaltan ya da katı yüzeye tutunmayı sağlayan bir durum yoktur.")
Q("olumsuz_kok","bağlam","KG10","kolay","**Hangi durumda sürtünme kuvveti ya da ortamın direnci işimizi <u>zorlaştırır</u>?**",
 ["Rüzgâra karşı şemsiyeyle yürürken","Silgiyle kâğıttaki yazıyı silerken","Kibriti kutunun kenarında yakarken","Makarayı elimizle sıkıca tutarken"],
 ["Silgi kâğıda sürtündüğü için yazıyı siler; burada sürtünme işe yarar.","Kibrit, kutunun pürüzlü kenarına sürtününce ısınıp yanar; sürtünme gereklidir.","Makaranın elden kaymamasını sürtünme sağlar; bu durum işi kolaylaştırır."],
 "Şemsiye havaya karşı geniş bir yüzey oluşturur; hava direnci artar ve yürümek zorlaşır. Silgi, kibrit ve makara örneklerinde ise sürtünme olmasa iş yapılamaz. Bu nedenle zorlaştıran durum rüzgâra karşı yürümektir.",baglam=False)
Q("karar_verme","bağlam","KG8","kolay","**Sürtünmeyi hem azaltan hem de makinelerin aşınmasını önleyen işlem hangisidir?**",
 ["Dönen parçaları yağlamak","Dönen parçaları zımparalayıp pürüzlendirmek","Dönen parçaların arasına kum dökmek","Dönen parçaları birbirine daha çok bastırmak"],
 ["Pürüzlenen yüzeyler birbirine daha çok takılır; sürtünme de aşınma da artar.","Kum taneleri yüzeyleri çizer; sürtünmeyi azaltmaz, aşınmayı hızlandırır.","Sıkışan parçalar daha zor döner; ısınma ve aşınma artar."],
 "Yağ, temas eden parçaların arasına girer ve birbiri üzerinde kaymalarını kolaylaştırır. Sürtünme azalınca ısınma ve aşınma da azalır. Pürüzlendirmek, kum dökmek ya da bastırmak ise sürtünmeyi artırır.",baglam=False)
Q("kanit_secme","bağlam","KG18","kolay","**Hangi gözlem, havanın hareket eden cisimlere direnç gösterdiğini kanıtlar?**",
 ["Açık elini arabanın camından uzatan yolcunun elinin geriye itilmesi","Sıcak çayın içine konan kaşığın bir süre sonra ısınması","Halının üzerinde çekilen koltuğun zor ilerlemesi","Yağmurdan sonra toprak yolun çamurlu hâle gelmesi"],
 ["Isının kaşığa geçmesini anlatır; havanın bir harekete etkisi gözlenmez.","Koltuğu zorlayan etki halı ile arasındaki sürtünmedir; kanıt katı yüzeye aittir.","Suyun toprağa karışmasını anlatır; hareket eden bir cisim yoktur."],
 "Araba giderken el havanın içinde ilerler. Hava, elin hareketini zorlaştırır ve yolcu elinin geriye itildiğini hisseder. Bu, hava direncinin kanıtıdır. Koltuk örneği katı yüzeylerin sürtünmesini gösterir.",baglam=False)
Q("varsayim","uzun şıklı","KG5","zor","Bir bilim kurgu yazarı, okyanusundaki sıvının bizim suyumuzdan çok daha koyu kıvamlı olduğu bir gezegen hayal ediyor. Yaratıkların kolay yüzebilmesini istiyor ve gövdeleri için dört taslak düşünüyor.\n\n**Hangi taslak ve gerekçe yazarın isteğine uygundur?**",
 ["İnce, sivri burunlu ve kaygan derili gövde; çünkü koyu sıvının büyük direnci böyle azaltılabilir.","Geniş, yassı burunlu ve pürüzlü derili gövde; çünkü koyu sıvının büyük direnci böyle azaltılabilir.","İnce, sivri burunlu ve pürüzlü derili gövde; çünkü pürüzler gövdenin sıvıda kaymasını kolaylaştırır.","Geniş, yassı burunlu ve kaygan derili gövde; çünkü koyu sıvı hareket eden cisme direnç göstermez."],
 ["Geniş ve pürüzlü gövdenin direnci azalttığını sanır; iki özellik de direnci artırır.","Gövde biçimini doğru seçer ama pürüzlü derinin sürtünmeyi artırdığını unutur.","Koyu sıvının direnç göstermediğini düşünür; bal içindeki kaşık bile zor hareket eder."],
 "Koyu kıvamlı sıvı, hareketi sudan daha çok zorlaştırır. Direnci azaltmak için sıvıya çarpan yüzey küçük ve sivri, deri ise pürüzsüz olmalıdır. İki özelliği birden taşıyan ve gerekçesi doğru olan taslak ince, sivri burunlu ve kaygan derili olandır.")
Q("onculu","öncüllü","KG9","zor","Bir müfettiş, iki okulun spor salonu zeminini karşılaştırmak istiyor. Aynı ayakkabıyı iki salonda da dinamometreyle çekecek. 1. salonda 8 N, 2. salonda 5 N ölçüyor. Zeminler farklı malzemedendir.\n\n**Müfettişin \"1. salonda sürtünme daha fazladır.\" diyebilmesi için**\nI. iki zeminin de kuru olduğunu,\nII. ayakkabının içine iki salonda da aynı ağırlığın konduğunu,\nIII. salonların kaç öğrenci tarafından kullanıldığını\n**bilgilerinden hangilerini bilmesi gerekir?**",
 ["Yalnız II","I ve II","I ve III","I, II ve III"],
 ["Islak zeminin sürtünmeyi azaltabileceğini düşünmez; kuruluk da aynı olmalıdır.","Ağırlık farklıysa çekme kuvvetinin değişebileceğini gözden kaçırır, öğrenci sayısını ekler.","Bütün bilgileri gerekli sayar; öğrenci sayısı ölçüm anındaki sürtünmeyi göstermez."],
 "Karşılaştırmada yalnız zeminin malzemesi farklı olmalıdır. Zeminlerden biri ıslaksa ya da ayakkabının yükü farklıysa ölçüm farkının nedeni bilinemez; I ve II gereklidir. Salonu kaç kişinin kullandığı ölçümü açıklamaz; III gereksizdir.",sira=1)
Q("surec_siralama","uzun şıklı","KG15","zor","Rıza Usta, eğimi az bir rampaya sandık çıkarıyor. Notları şöyle: \"Rampa kuruyken sandık bırakınca kaymadı. Rampayı cilaladım, sandık geri kaydı. Cilanın üstüne kauçuk şerit çektim, sandık yine durdu.\"\n\n**Rampa ile sandık arasındaki sürtünmenin değişimi hangi seçenekte doğru verilmiştir?**",
 ["Cilalanınca azalmış, kauçuk şerit çekilince yeniden artmıştır.","Cilalanınca artmış, kauçuk şerit çekilince yeniden azalmıştır.","Cilalanınca azalmış, kauçuk şerit çekilince daha da azalmıştır.","Cilalanınca değişmemiş, kauçuk şerit çekilince artmıştır."],
 ["Sandığın geri kaymasını sürtünme artışı sanır; artsaydı sandık yerinde kalırdı.","Şeritten sonra sandığın yeniden durduğunu hesaba katmaz; durma artışı gösterir.","Cilayla birlikte sandığın kaymaya başladığını gözden kaçırır; bu bir azalmadır."],
 "Sandık kuru rampada durmuştur; sürtünme yeterlidir. Cilalı rampada kaymıştır; sürtünme azalmıştır. Kauçuk şeritten sonra yeniden durduğuna göre sürtünme artmıştır. Sandık ve eğim değişmediği için fark yalnız yüzeyden gelir.")
# ================= OYSS
CIZ["P33"]=tab(["Zemin kaplaması","Kuruyken","Islakken"],[["Parlak fayans","6 N","2 N"],["Pütürlü fayans","9 N","7 N"],["Cilalı mermer","5 N","1 N"],["Kauçuk karo","10 N","9 N"]],(5.0,2.4))
CIZ["P34"]=cizg([0,10,20,30],[[300,240,170,90]],[""],"Fren paraşütünün çapı (cm)","Durana kadar alınan yol (cm)",yt=[0,50,100,150,200,250,300,350])
CIZ["P35"]=tab(["Durum","Ortam","Etki"],[["Kürek çekme","Sıvı","Su direnci"],["Planörün süzülmesi","Sıvı","Hava direnci"],["Tahtayı rendeleme","Katı","Sürtünme"],["Dalgıcın yüzmesi","Sıvı","Hava direnci"]],(5.2,2.4))
CIZ["P36"]=ikili(["1. dakika","2. dakika","3. dakika"],[35,48,62],[26,30,33],"Yağsız","Yağlı","Matkap ucunun sıcaklığı (°C)",gen=(5.4,3))
def izler():
    def f(ax):
        bos(ax,(-2.6,11),(-1.2,5.2))
        for i,(et,L) in enumerate([("Kadife",3),("Naylon",8),("Keçe",4.5)]):
            y=4-1.5*i; ax.add_patch(Rectangle((0,y-.45),10,.9,fc="#eef1f5",ec="#667")); ax.plot([0,L],[y,y],"--",c="#c0561f",lw=1.6); ax.add_patch(Rectangle((L-.15,y-.28),.95,.56,fc="#3f7fbf",ec="#223")); yazi(ax,-1.3,y,et,10)
        ax.plot([0,10],[-.1,-.1],c="#333",lw=1.4)
        for t in range(0,11): ax.plot([t,t],[-.1,-.3 if t%2==0 else -.2],c="#333",lw=1); (t%2==0) and yazi(ax,t,-.6,str(t*10),9.5)
        yazi(ax,10.75,-.6,"cm",9.5); ax.plot([0,0],[-.1,4.7],c="#1b7f3b",lw=2); yazi(ax,0,4.95,"başlangıç",9.5)
    return (f,(5.8,2.9))
CIZ["P37"]=izler()
CIZ["P38"]=grid(["Fren pabucu jantı\niyi tutamadı.","Bisiklet yağmurda\nıslandı.","Bisiklet geç\ndurdu.","Pabuç ile jant arasında\nsürtünme azaldı."],gen=(5.4,2.6),nx=2,W=5.4)
GEM["P39"]=("Side view of a playground with two slides of exactly the same height and slope standing next to each other. Left slide: shiny polished metal surface with light reflections. Right slide: dull concrete surface covered with fine sand and small bumps. One child of the same size, in identical clothes, sits at the top of each slide, ready to go. A star marker is above the left slide and a circle marker above the right slide. Nobody is sliding yet, no result shown.",[])
GEM["P40"]=("A steep neighbourhood pavement in winter seen from the front: the whole slope is covered by a glassy ice layer, a handrail on only the upper half, an elderly person with a walking stick and a child with a school bag wait at the bottom, a mail carrier wearing smooth leather shoes stands uncertain at the top. Next to a shed at the side there are clearly visible: a heap of sand, a roll of coarse rubber matting, a bucket of soapy water and a can of oil. Nobody has fallen.",[])
GEM["P41"]=("Top-down view of a tidy school desk with exactly these objects, not touching each other: one wooden block with a hook, one spring scale (dynamometer) with a blank face, one sheet of coarse sandpaper, one sheet of aluminium foil, one piece of felt cloth, one roll of sticky tape. Nothing is assembled, no hands.",[])
GEM["P42"]=("Two underwater exploration robots side by side in blue water, side view, same length and same propeller at the back. Left robot: a square box-shaped body with a flat front, camera arms and cables sticking out in all directions, rough rivets. Right robot: a smooth torpedo-shaped body with a rounded nose, all equipment hidden inside. No arrows, no bubbles.",["K aracı","L aracı"])
GEM["P43"]=("Two panels of the same living room corner seen from above at an angle. Panel 1: a small rug has slid and wrinkled on a shiny parquet floor, one slipper lies next to it, the bottom side of the rug at a folded corner is smooth. Panel 2: the same rug lies flat and straight, a folded corner shows that a rubber net with many small bumps has been placed underneath. No people.",["önce","sonra"])
A("ölçüm tablosu","orta","Yurt müdürü, banyo zeminini yeniletmek istiyor. Aynı terlik dört kaplamanın üzerinde dinamometreyle çekiliyor ve terliği kaydıran kuvvetler yazılıyor.\n\n**Ölçümlere göre güvenli zemini belirleyiniz.**",
 [("**Islandığında sürtünmesi en çok azalan ilk iki kaplamayı, azalma miktarlarını hesaplayarak belirleyiniz.**","Parlak fayans: 6 − 2 = 4 N; cilalı mermer: 5 − 1 = 4 N azalmıştır. Ötekilerde azalma 2 N ve 1 N'dir.",3,"İki kaplamayı yazıp azalmayı hesaplamayan cevap 2 puan; yalnız birini hesabıyla bulan cevap 1 puan alır."),
  ("**Banyo için seçilmesi gereken kaplamayı tablodaki bir değeri kullanarak öneriniz.**","Kauçuk karo seçilmelidir; ıslakken de 9 N ile en büyük sürtünmeyi sağlar.",2,"\"Kauçuk karo\" yazıp ıslak zemindeki değeri kullanmayan cevap 1 puan alır.")],"P33","Kuvvet değerleri yalnız tablodadır.")
A("karşılaştırma","kolay","Belediye çocuk parkına iki kaydırak kuruyor. Eğimleri ve yükseklikleri aynı olan kaydırakların yüzeyleri farklıdır.\n\n**Kaydırakları yüzeyleri bakımından inceleyiniz.**",
 [("**Çocuğun hangi işaretli kaydırakta daha yavaş ineceğini nedeniyle açıklayınız.**","Daire işaretli kaydırakta; yüzeyi kumlu ve pürüzlüdür, sürtünme daha fazladır.",3,"Daireyi seçip yalnız \"pürüzlü\" yazan, sürtünmeyle bağ kurmayan cevap 2 puan; yalnız işareti yazan cevap 1 puan alır."),
  ("**Yıldız işaretli kaydırakta çocuğun aşağıda daha güvenli durması için bir değişiklik öneriniz.**","Kaydırağın son bölümünün daha pürüzlü bir kaplamayla kaplanması ya da bitiş yerine kum veya kauçuk serilmesi. Sürtünme artar, çocuk yavaşlar.",2,"Uygun bir değişiklik yazıp bunun sürtünmeyi artırdığını belirtmeyen cevap 1 puan alır.")],"P39","Kaydırakların yüzeyleri yalnız görseldedir.")
A("grafikten tahmin","orta","Bir model araba yarışında arabalar bitiş çizgisinden sonra arkalarında küçük bir paraşüt açıyor. Aynı arabayla, aynı hızda dört deneme yapılıyor.\n\n**Fren paraşütünün etkisini grafikle inceleyiniz.**",
 [("**Paraşütün çapı ile arabanın aldığı yol arasındaki ilişkiyi iki nokta kullanarak açıklayınız.**","Çap büyüdükçe yol kısalır. Örneğin çap 10 cm iken 240 cm, 30 cm iken 90 cm yol alınmıştır. Hava direnci artmıştır.",3,"İlişkiyi doğru yazıp nokta kullanmayan cevap 1 puan; yalnız bir nokta kullanan cevap 2 puan alır."),
  ("**Pistin bitişten sonraki bölümü 200 cm ise kullanılabilecek çaplardan birini seçerek nedenini yazınız.**","20 cm ya da 30 cm; araba 170 cm veya 90 cm'de durur ve pistten çıkmaz.",2,"20 ya da 30 cm'yi yazıp duruş yolunu 200 cm ile karşılaştırmayan cevap 1 puan alır.")],"P34","Duruş yolları yalnız grafiktedir.")
A("iki karşıt görüş","orta","Kaan ile Asya, koşu bandının bakımını tartışıyor.\nKaan: \"Bandın altındaki silindirleri ve bandın üst yüzünü yağlayalım; her yerde sürtünme azalsın.\"\nAsya: \"Yalnız silindirleri yağlayalım; bandın üst yüzü pürüzlü kalsın.\"\n\n**İki görüşü sürtünmenin yarar ve zararı yönünden değerlendiriniz.**",
 [("**Hangi öğrencinin önerisinin uygulanması gerektiğini nedeniyle belirtiniz.**","Asya'nınki. Bandın üst yüzü yağlanırsa ayakla bant arasında sürtünme azalır ve koşan kişi kayıp düşebilir.",3,"Asya'yı seçip düşme ya da kayma tehlikesini yazmayan cevap 1 puan; tehlikeyi yazıp sürtünmeyi anmayan cevap 2 puan alır."),
  ("**Silindirlerin yağlanmasının makineye sağlayacağı iki yararı yazınız.**","Silindirler kolay döner; daha az ısınır; daha az aşınır; daha az ses çıkar.",2,"Listeden yalnız bir yararı yazan cevap 1 puan alır.")])
A("çözüm tasarlama","orta","Muhtar, dondurucu bir gecenin sabahında mahalle yokuşunun kullanılamadığını görüyor. Yokuşun kenarında depodan çıkarılmış dört malzeme duruyor.\n\n**Yokuşu güvenli hâle getirecek bir plan hazırlayınız.**",
 [("**Malzemelerden işe yarayacak ikisini seçerek sürtünmeye etkilerini açıklayınız.**","Kum ve kauçuk örtü. İkisi de buzun üstünü pürüzlü yapar ve ayakkabıyla zemin arasındaki sürtünmeyi artırır.",4,"Seçilen her malzeme 1, o malzemenin sürtünmeye etkisi 1 puandır; yalnız kum ve kauçuğu yazan cevap 2 puan alır."),
  ("**Öteki iki malzemenin neden kullanılmaması gerektiğini yazınız.**","Sabunlu su ve yağ yüzeyi daha kaygan yapar; sürtünme azalır, düşme tehlikesi artar.",2,"\"Tehlikelidir\" deyip kayganlıktan söz etmeyen cevap 1 puan alır."),
  ("**Postacının ayakkabısı için bir değişiklik öneriniz.**","Tabanı derin dişli ya da çivili bir ayakkabı giymesi; tabanına kaydırmaz takması.",1,"Bu alt soruda kısmi puan yoktur.")],"P40","Malzemeler ve yokuşun durumu yalnız görseldedir.")
A("hatalı öğrenci ürünü","kolay","Bir öğrenci dört durumu, gerçekleştiği ortamı ve hareketi zorlaştıran etkiyi yazdığı bir çizelge hazırlıyor. Çizelgede iki yanlış bilgi bulunuyor.\n\n**Çizelgeyi satır satır denetleyiniz.**",
 [("**Yanlış yazılan iki bilgiyi bularak doğrularını yazınız.**","Planörün süzüldüğü ortam sıvı değil gazdır (hava). Dalgıcı zorlaştıran etki hava direnci değil su direncidir.",4,"Bulunan her yanlış 1, doğru düzeltmesi 1 puandır; yalnız planör satırını düzelten cevap 2 puan alır."),
  ("**Çizelgeye katı ortam için yeni bir örnek ekleyiniz.**","Örnek: Halıda sandalye çekmek, zımpara yapmak, kaldırımda bavul sürüklemek.",1,"Bu alt soruda kısmi puan yoktur.")],"P35","Öğrencinin yazdıkları yalnız çizelgededir.")
A("deney tasarlama","zor","Bir öğrenci, \"Yüzey pürüzlendikçe tahta takozu çekmek için gereken kuvvet artar.\" hipotezini kuruyor. Masasında hazır duran araçlardan başka bir şey kullanmayacak.\n\n**Hipotezi sınayan bir deney tasarlayınız.**",
 [("**Deneyin yapılışını en az üç adımda yazınız.**","Zımpara, folyo ve keçe masaya bantlanır. Takoz her yüzeyde dinamometreyle aynı biçimde yavaşça çekilir. Okunan kuvvetler yazılıp karşılaştırılır.",3,"Yüzeyleri hazırlama, takozu dinamometreyle çekme ve değerleri karşılaştırma adımlarının her biri 1 puandır."),
  ("**Deneyde değiştirilecek ve ölçülecek etkenleri belirtiniz.**","Değiştirilen: yüzeyin cinsi (pürüzlülüğü). Ölçülen: takozu çeken kuvvet.",2,"İki etkenden yalnız birini doğru yazan ya da ikisinin yerini değiştiren cevap 1 puan alır."),
  ("**Hipotezi destekleyecek sonucu tahmin ediniz.**","En büyük kuvvet zımparada, en küçük kuvvet folyoda okunmalıdır.",1,"Bu alt soruda kısmi puan yoktur.")],"P41","Kullanılabilecek araçlar yalnız görseldedir.")
A("grafikle iddia sınama","zor","Bir metal atölyesinde aynı matkap, özdeş iki levhayı deliyor. Birinci levha yağsız, ikinci levha yağlanarak deliniyor. Çırak, \"Yağ, matkap ucunun ısınmasını bütünüyle önler.\" diyor.\n\n**Çırağın iddiasını grafikteki sıcaklıklarla sınayınız.**",
 [("**1. dakikadan 3. dakikaya kadar iki uçtaki sıcaklık artışını hesaplayınız.**","Yağsız: 62 − 35 = 27 °C. Yağlı: 33 − 26 = 7 °C.",2,"İki artıştan yalnız birini doğru hesaplayan cevap 1 puan alır."),
  ("**Çırağın iddiasının doğru olup olmadığını hesabınıza dayanarak değerlendiriniz.**","Doğru değildir. Yağlı uç da 7 °C ısınmıştır. Yağ, sürtünmeyi ve ısınmayı azaltır ama yok etmez.",3,"\"Doğru değildir, yağlı uç da ısınmıştır\" yazıp yağın ısınmayı azalttığını belirtmeyen cevap 2 puan; gerekçesiz \"doğru değildir\" 1 puan alır.")],"P36","Sıcaklıklar yalnız grafiktedir.")
A("tasarım geliştirme","zor","Bir üniversite takımı, göl tabanını inceleyecek iki robot yapmıştır. Robotların motoru ve bataryası aynıdır. Biri, bataryası bitmeden daha uzağa gidebiliyor.\n\n**Robotların tasarımlarını su direnci yönünden inceleyiniz.**",
 [("**Daha uzağa giden aracı, gövdesindeki iki özelliğe dayanarak belirleyiniz.**","L aracı. Burnu yuvarlak, gövdesi pürüzsüzdür ve dışarı çıkan parçası yoktur; su direnci azdır.",3,"L'yi yazıp bir özellik söyleyen cevap 2 puan; yalnız L yazan cevap 1 puan alır."),
  ("**K aracını geliştirmek için iki değişiklik öneriniz.**","Ön yüzü sivri ya da yuvarlak yapılmalı; kollar ve kablolar gövdenin içine alınmalı; yüzey pürüzsüzleştirilmeli.",2,"Listeye uygun tek değişiklik yazan cevap 1 puan alır.")],"P42","Gövdelerin biçimi yalnız görseldedir.")
A("örüntüden genelleme","orta","Bir doğa yürüyüşünün günlüğünde şu notlar vardır: \"Kuru taşta rahat yürüdük. Yosunlu taşta ayağımız kaydı. Kuru kütüğün üstünde durabildik. Yağmurla ıslanan kütükten indik, çünkü kayıyorduk.\"\n\n**Günlükteki gözlemlerden bir örüntü çıkarınız.**",
 [("**Notları, yüzeyin kaygan olup olmamasına göre iki gruba ayırınız.**","Kaygan olmayan: kuru taş, kuru kütük. Kaygan olan: yosunlu taş, ıslak kütük.",2,"Dört yüzeyden en az ikisini doğru gruba koyan cevap 1 puan alır."),
  ("**Gözlemlere uyan bir genelleme yazınız.**","Yüzey ıslandığında ya da üzerini yosun kapladığında sürtünme azalır ve kaymak kolaylaşır.",2,"Kaymayı söyleyip sürtünmeden söz etmeyen cevap 1 puan alır."),
  ("**Genellemenizi kullanarak yağmurdan sonra tahta köprüden geçişin nasıl olacağını tahmin ediniz.**","Köprü ıslak olduğu için sürtünme azalmıştır; geçerken kayılabilir, yavaş ve dikkatli yürümek gerekir.",2,"\"Kaygan olur\" deyip bunu ıslanmayla ya da sürtünmeyle bağlamayan cevap 1 puan alır.")])
A("model üzerinde hipotez","orta","Üç kumaş şerit yan yana seriliyor. Aynı oyuncak araba, aynı rampadan inip başlangıç çizgisinden şeritlere giriyor ve duruyor. Kesikli çizgiler alınan yolu gösteriyor.\n\n**Kumaşların arabaya etkisini çizimdeki yollarla inceleyiniz.**",
 [("**Kumaşları sürtünmesi en az olandan en çok olana doğru sıralayınız.**","Naylon, keçe, kadife.",2,"Yalnız sürtünmesi en az olanı ya da yalnız en çok olanı doğru yere yazan cevap 1 puan alır."),
  ("**Sıralamayı yaparken kullandığınız kanıtı açıklayınız.**","Araba en uzun yolu naylonda (yaklaşık 80 cm), en kısa yolu kadifede (yaklaşık 30 cm) almıştır. Uzun yol, az sürtünme demektir.",3,"Yolları karşılaştırıp sürtünmeyle ilişkisini yazmayan cevap 2 puan; yalnız bir uzunluk yazan cevap 1 puan alır.")],"P37","Arabanın aldığı yollar yalnız çizimdedir.")
A("önce-sonra gözlemi","kolay","Babaannesi, salondaki kilime basınca kilimin kaydığını söylüyor. Torunu bir düzenleme yapıyor ve kilim artık yerinden oynamıyor.\n\n**Torunun yaptığı düzenlemeyi inceleyiniz.**",
 [("**Önce ve sonra arasındaki farkı yazarak bunun sürtünmeyi nasıl değiştirdiğini açıklayınız.**","Kilimin altına pütürlü kauçuk ağ konmuştur. Kilim ile parke arasındaki sürtünme artmıştır.",3,"Ağı yazıp sürtünmenin arttığını belirtmeyen cevap 1 puan; yalnız sürtünmenin arttığını yazan cevap 2 puan alır."),
  ("**Aynı çözümün işe yarayacağı başka bir günlük yaşam durumu yazınız.**","Örnek: Telefonun araba içinde kaymaması için altına kauçuk altlık konması; tepsiye kaydırmaz örtü serilmesi.",1,"Bu alt soruda kısmi puan yoktur.")],"P43","Kilimin altına ne konduğu yalnız görseldedir.")
A("metin denetleme","zor","Bir öğrencinin öyküsünden bir bölüm: \"O sabah dünyada sürtünme kalmamıştı. Okula koşarak gittim. Kalemle defterime tarihi yazdım. İtilen top hiç yavaşlamadan duvara kadar gitti. Ayakkabımın bağcığı kendiliğinden çözüldü.\"\n\n**Öyküyü bilimsel yönden denetleyiniz.**",
 [("**Sürtünmesiz bir dünyada gerçekleşemeyecek iki olayı nedeniyle açıklayınız.**","Koşmak: ayak yere tutunamaz, kayar. Yazmak: kalem kâğıda sürtünmeden iz bırakamaz.",4,"Bulunan her olay 1, nedeni 1 puandır; yalnız olayları yazan cevap 2 puan alır."),
  ("**Öyküde sürtünmesiz dünyaya uygun bir olayı seçerek nedenini yazınız.**","Topun yavaşlamaması; onu yavaşlatan sürtünme yoktur. Ya da bağcığın çözülmesi; düğümü tutan sürtünme yoktur.",2,"Uygun olayı yazıp nedenini belirtmeyen cevap 1 puan alır.")])
A("olay zinciri","orta","Bir öğrenci, yağmurlu günde bisikletinin neden zor durduğunu dört kartla anlatacak; ancak kartlar karışmıştır.\n\n**Kartları kullanarak olay zincirini kurunuz.**",
 [("**Kartların numaralarını nedenden sonuca doğru sıralayınız.**","2, 4, 1, 3",2,"İlk kartı 2, son kartı 3 olarak yazıp ortadaki ikisinin yerini değiştiren cevap 1 puan alır."),
  ("**Zincirin güvenli bir sonuçla bitmesi için bisikletçiye bir öneri yazarak nedenini açıklayınız.**","Yağmurda yavaş gitmeli ve frene erken basmalı; çünkü sürtünme azaldığı için bisiklet daha uzun yolda durur. Fren pabucunu ve jantı kurulamak da kabul edilir.",3,"Uygun öneriyi yazıp sürtünmeyle ilgili nedenini açıklamayan cevap 1 puan; nedeni eksik kuran cevap 2 puan alır.")],"P38","Olaylar ve numaraları yalnız kartlardadır.")
A("sanat ve sürtünme","orta","Bir ressam, yağlı pastel boyanın pürüzsüz fotoğraf kâğıdında kaydığını ve renk bırakmadığını fark ediyor. Sergiye bir gün kalmıştır ve yeni kâğıt alamamaktadır. Atölyesinde ince zımpara ve beyaz tutkal vardır.\n\n**Ressamın sorununu sürtünme bilgisiyle çözünüz.**",
 [("**Boyanın renk bırakmamasının nedenini açıklayınız.**","Kâğıt pürüzsüz olduğu için boya ile kâğıt arasındaki sürtünme azdır; boya aşınıp kâğıda geçmez.",2,"\"Kâğıt kaygan\" yazıp sürtünmeden söz etmeyen cevap 1 puan alır."),
  ("**Atölyedeki malzemelerden biriyle uygulanacak bir çözüm tasarlayınız.**","Kâğıdın yüzeyi ince zımparayla hafifçe pürüzlendirilir. Pürüzlü yüzeyde sürtünme artar ve boya iz bırakır. (Tutkalın pürüzlü kuruyacak biçimde sürülmesi de kabul edilir.)",3,"Zımparalamayı yazıp yüzeyin pürüzlendiğini söyleyen ama sürtünmeyi anmayan cevap 2 puan; yalnız malzemeyi yazan cevap 1 puan alır.")])
