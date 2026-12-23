KOD="FB.5.3.1"; AD="Bitki ve hayvan hücrelerini temel kısımları ve özellikleri açısından karşılaştırabilme"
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
def kutucuk(ax,x,y,w,h,t,c="#eef4fb",fs=9.5,**k):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=.05",fc=c,ec="#456",lw=1.1,zorder=3)); yazi(ax,x,y,t,fs,zorder=4,**k)
def agac(kok,sol,sag,cik):
    def f(ax):
        bos(ax,(0,12),(0,7.2))
        for a,b in [((6,6.4),(3,4.0)),((6,6.4),(9,4.0)),((3,4),(1.5,1)),((3,4),(4.5,1)),((9,4),(7.5,1)),((9,4),(10.5,1))]: ax.plot([a[0],b[0]],[a[1],b[1]],c="#567",lw=1.4)
        kutucuk(ax,6,6.4,8.6,1.2,kok); kutucuk(ax,3,3.8,5.2,1.35,sol); kutucuk(ax,9,3.8,5.2,1.35,sag)
        for x,t in zip((1.5,4.5,7.5,10.5),cik): kutucuk(ax,x,.8,2.0,.8,t,"#fdeec7",weight="bold")
        for x,y,t in [(4.0,5.2,"Evet"),(8.0,5.2,"Hayır"),(1.75,2.25,"Evet"),(4.25,2.25,"Hayır"),(7.75,2.25,"Evet"),(10.25,2.25,"Hayır")]: ax.text(x,y,t,fontsize=10,weight="bold",ha="center",va="center",bbox=dict(fc="white",ec="none",pad=1),zorder=5)
    return (f,(6,3.7))
def grid(h,gen=(5.8,2.4),nx=3,W=4.4):
    def f(ax):
        ny=len(h)//nx; bos(ax,(0,nx*W),(0,ny*2))
        for i,t in enumerate(h):
            x=(i%nx)*W; y=(ny-1-i//nx)*2; ax.add_patch(Rectangle((x+.04,y+.04),W-.08,1.92,fc="#f7f9fc",ec="#456",lw=1.2)); yazi(ax,x+.35,y+1.62,str(i+1),10,weight="bold",color="#c0392b"); yazi(ax,x+W/2,y+.85,t,9.5)
    return (f,gen)
def ikili(ad,a,b,ea,eb,yl,gen=(5.2,3),yt=None):
    def f(ax):
        x=np.arange(len(ad)); 
        for dx,v,e,c,h in [(-.19,a,ea,"#8ec5f0",""),(.19,b,eb,"#f2b872","//")]:
            ax.bar(x+dx,v,.36,color=c,ec="#333",label=e,hatch=h)
            for i,q in enumerate(v): ax.text(i+dx,q+max(a+b)*.02,str(q).replace(".",","),ha="center",fontsize=9.5)
        ax.set_xticks(x,ad); ax.set_ylabel(yl,fontsize=9.5); ax.set_ylim(0,max(a+b)*1.3); ax.legend(fontsize=9,ncol=2,loc="upper right"); ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
YES="#3c9a3c"; MOR="#b38bd1"; TUR="#e98a3a"; SU="#bfe3f7"
def oz(ax,k,x,y,s=1.0):
    """organel çizimi: n çekirdek, k kloroplast, m mitokondri, v küçük koful, s sentrozom"""
    if k=="n": ax.add_patch(Circle((x,y),.42*s,fc=MOR,ec="#333",zorder=4)); ax.add_patch(Circle((x+.08*s,y),.13*s,fc="#6d4594",ec="none",zorder=5))
    elif k=="k":
        ax.add_patch(Ellipse((x,y),.62*s,.34*s,fc=YES,ec="#1d4d1d",zorder=4))
        for d in (-.14,0,.14): ax.plot([x+d*s]*2,[y-.09*s,y+.09*s],c="#1d4d1d",lw=1.2,zorder=5)
    elif k=="m":
        ax.add_patch(Ellipse((x,y),.62*s,.32*s,fc=TUR,ec="#7a3d0a",zorder=4)); xs=np.linspace(-.22,.22,9); ax.plot(x+xs*s,y+np.where(np.arange(9)%2==0,-.07,.07)*s,c="#7a3d0a",lw=1.1,zorder=5)
    elif k=="v": ax.add_patch(Circle((x,y),.19*s,fc=SU,ec="#3a7ca5",zorder=4))
    elif k=="s":
        ax.add_patch(Rectangle((x-.2*s,y-.05*s),.3*s,.12*s,fc="#222",zorder=4)); ax.add_patch(Rectangle((x+.12*s,y-.12*s),.12*s,.3*s,fc="#222",zorder=4))
def bit(ax,x,y,w=4.4,h=3.0,kl=True,duvar=True,koful=True,ck=True,s=1.0,mt=True):
    if duvar: ax.add_patch(Rectangle((x-w/2-.14,y-h/2-.14),w+.28,h+.28,fc="#9ac36b",ec="#3a6b1f",lw=1.2))
    ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc="#f1f8e4",ec="#7a5",lw=1.4))
    if koful: ax.add_patch(FancyBboxPatch((x-w*.12,y-h*.27),w*.42,h*.54,boxstyle="round,pad=.08",fc=SU,ec="#3a7ca5",lw=1.2))
    if ck: oz(ax,"n",x-w*.31,y+h*.18,s)
    if kl:
        for a,b in [(-.05,.4),(.3,.4),(.42,-.1),(.1,-.4),(-.36,-.38)]: oz(ax,"k",x+a*w,y+b*h,s*.85)
    if mt:
        for a,b in [(-.33,-.12),(.36,-.4)]: oz(ax,"m",x+a*w,y+b*h,s*.8)
def hay(ax,x,y,r=1.7,ck=True,kl=False,duvar=False,sn=True,s=1.0,bk=False):
    t=np.linspace(0,2*np.pi,120); R=r*(1+.05*np.sin(4*t+.6))
    if duvar: ax.add_patch(Rectangle((x-r*1.4,y-r*1.12),r*2.8,r*2.24,fc="#9ac36b",ec="#3a6b1f",lw=1.2))
    ax.fill(x+1.22*R*np.cos(t),y+R*np.sin(t),fc="#fbe6e3",ec="#a04a4a",lw=1.6)
    if ck: oz(ax,"n",x-.1*r,y+.1*r,s)
    if bk: ax.add_patch(Ellipse((x+.55*r,y),r*.75,r*1.0,fc=SU,ec="#3a7ca5",zorder=3))
    else:
        for a,b in [(.6,.45),(-.7,-.35),(.15,.72)]: oz(ax,"v",x+a*r,y+b*r,s)
    for a,b in [(-.72,.3),(.1,-.62),(.72,-.3)]: oz(ax,"k" if kl and a>.5 else "m",x+a*r,y+b*r,s*.8)
    if sn: oz(ax,"s",x-.35*r,y-.52*r,s)
def etk(ax,h,p,t): ax.annotate(h,p,t,fontsize=11,weight="bold",ha="center",va="center",zorder=8,arrowprops=dict(arrowstyle="-",lw=1.2,color="#b71c1c")); ax.plot(*p,"o",ms=4,c="#b71c1c",zorder=9)
def c1(ax):
    bos(ax,(0,9),(0,4.4)); bit(ax,4.5,2.2,5.2,3.2)
    etk(ax,"K",(1.83,1.5),(.7,1.5)); etk(ax,"L",(2.9,2.8),(.7,3.2)); etk(ax,"M",(5.2,2.2),(8.3,2.2)); etk(ax,"N",(6.06,3.48),(8.3,3.6)); etk(ax,"P",(2.78,1.82),(.7,2.4))
CIZ["P01"]=(c1,(5.2,2.7))
def c2(ax):
    bos(ax,(0,12),(0,6.4)); ax.add_patch(Ellipse((4.3,2.9),7.2,5,fc="#9ccc6555",ec="#33691e",lw=1.5)); ax.add_patch(Ellipse((7.7,2.9),7.2,5,fc="#ef9a9a55",ec="#8e2a1a",lw=1.5))
    yazi(ax,2.9,5.9,"Bitki hücresi",10,weight="bold"); yazi(ax,9.1,5.9,"Hayvan hücresi",10,weight="bold")
    for i,t in enumerate(["hücre duvarı","kloroplast"]): yazi(ax,2.45,3.5-i,t)
    for i,t in enumerate(["hücre zarı","sitoplazma","çekirdek"]): yazi(ax,6,3.9-i,t)
    for i,t in enumerate(["sentrozom","mitokondri"]): yazi(ax,9.55,3.5-i,t)
CIZ["P02"]=(c2,(5.6,3.1))
CIZ["P03"]=tab(["Yapı","K","L","M","N"],[["Hücre duvarı","Var","Var","Yok","Yok"],["Kloroplast","Var","Yok","Yok","Yok"],["Çekirdek","Var","Var","Var","Var"],["Koful","Büyük","Büyük","Küçük","Küçük"]],(5.0,2.4),sut=[.32,.16,.16,.16,.16])
CIZ["P04"]=sut(["Hücre\nzarı","Çekirdek","Hücre\nduvarı","Kloroplast"],[20,20,12,7],"Yapının görüldüğü örnek sayısı",gen=(5,3))
CIZ["P05"]=sut(["K","L","M","N"],[8,85,40,5],"Kofulların hücrede\nkapladığı yer (%)",gen=(4.8,2.8),xl="Hücre")
def c6(ax):
    bos(ax,(0,13),(-1.1,5)); K=[("K",0.3),("L",6.9)]
    for et,x in K:
        yy=[("#eef6fb",1.4)]+([("#9ac36b",.7)] if et=="L" else [])+[("#e0a19b",.35),("#fdf6df",2.2)]
        y=4.6
        for i,(c,h) in enumerate(yy): ax.add_patch(Rectangle((x,y-h),5.4,h,fc=c,ec="#555",lw=1)); y-=h
        ax.add_patch(Circle((x+1.2,4.0),.2,fc="#2b7bba",ec="#123")); ok(ax,(x+1.2,3.75),(x+1.2,1.3),"#2b7bba")
        yazi(ax,x+3.6,3.9,"hücre dışı"); yazi(ax,x+3.6,.9,"hücre içi"); yazi(ax,x+2.7,-.6,et,12,weight="bold")
    
CIZ["P06"]=(c6,(5.8,2.7))
CIZ["P07"]=agac("Hücre duvarı var mı?","Kloroplast var mı?","Kloroplast var mı?",["1. çıkış","2. çıkış","3. çıkış","4. çıkış"])
def c8(ax):
    bos(ax,(0,13),(0,9)); V=[("K",3.4,6.7,{}),("L",9.8,6.7,dict(kl=True)),("M",3.4,2.1,dict(ck=False)),("N",9.8,2.1,dict(duvar=True))]
    for et,x,y,k in V: hay(ax,x,y,1.55,**k); yazi(ax,x-2.75,y+1.4,et,13,weight="bold")
CIZ["P08"]=(c8,(5.6,3.9))
CIZ["P09"]=sut(["Yaprağın\nüst yüzü","Yeşil gövde","Toprak\naltındaki kök","Kırmızı\ntaç yaprak"],[60,18,0,0],"Bir hücredeki ortalama\nkloroplast sayısı",gen=(5.6,3))
def c10(ax):
    bos(ax,(0,13),(-.7,4.2)); 
    for i,(et,w,h) in enumerate([("K",1.3,.8),("L",3.6,2.2),("M",.62,.4)]):
        cx=2.1+4.4*i; cl=Circle((cx,2.1),1.95,fc="#fdfbef",ec="#222",lw=2.2); ax.add_patch(cl)
        for a in range(-9,10):
            for b in range(-9,10):
                x=cx+a*w+(b%2)*w/2-w*.35; y=2.1+b*h-h*.4
                if abs(x-cx)>2.6+w or abs(y-2.1)>2.4+h: continue
                p=Rectangle((x,y),w,h,fc="#efe3f3",ec="#7b4a8c",lw=1); ax.add_patch(p); p.set_clip_path(cl)
                q=Circle((x+w*.3,y+h*.55),h*.17,fc="#6d4594",ec="none"); ax.add_patch(q); q.set_clip_path(cl)
        yazi(ax,cx,-.35,et,12,weight="bold")
CIZ["P10"]=(c10,(5.8,2.3))
CIZ["P11"]=tab(["Kart","Kartta yazan görev"],[["1","Hücrenin yaşamsal olaylarını yönetir."],["2","Hücreye enerji sağlar."],["3","Işık yardımıyla besin üretir."],["4","Su ve atık maddeleri depolar."]],(5,2.4),sut=[.13,.72],sol=False)
CIZ["P12"]=tab(["Fabrikadaki bölüm","Benzetilen hücre yapısı"],[["Müdür odası","Çekirdek"],["Kontrollü giriş kapısı","Hücre zarı"],["Elektrik santrali","Koful"],["Üretim yapan güneş panelli mutfak","Kloroplast"]],(5.4,2.4),sut=[.58,.42])
CIZ["P13"]=grid(["mitokondri","hücre duvarı","çekirdek","sentrozom","sitoplazma","kloroplast"],gen=(5.2,2.1),W=4.0)
def c14(ax):
    bos(ax,(0,13),(0,8)); L=[((6.5,7.2),(3,5)),((6.5,7.2),(10,5)),((3,5),(1.7,1.4)),((3,5),(5,1.4)),((10,5),(8.2,1.4)),((10,5),(11.4,1.4))]
    for i,(a,b) in enumerate(L):
        ax.plot([a[0],b[0]],[a[1],b[1]],c="#456",lw=1.4); 
        if i>1: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2,str(i-1),fontsize=10,weight="bold",ha="center",va="center",bbox=dict(boxstyle="circle",fc="#fff3c4",ec="#a80"),zorder=6)
    kutucuk(ax,6.5,7.2,3,.9,"HÜCRE",weight="bold"); kutucuk(ax,3,5,3.8,.9,"Bitki hücresi","#e3f1d3"); kutucuk(ax,10,5,3.8,.9,"Hayvan hücresi","#fbe3df")
    for x,t in [(1.7,"hücre duvarı\nşekil ve destek\nverir"),(5,"büyük koful\nsu depolar"),(8.2,"kloroplast\nbesin üretir"),(11.4,"mitokondri\nenerji üretir")]: kutucuk(ax,x,1.1,2.9,1.75,t,"#f7f9fc")
CIZ["P14"]=(c14,(6,3.7))
CIZ["P15"]=cizg([0,1,2,3,4,5],[[80,68,55,40,78,80]],[""],"Gün","Kofulun hücrede kapladığı yer (%)",gen=(5.2,3.1),yt=[0,20,40,60,80,100])
CIZ["P16"]=tab(["Malzeme","1. grup","2. grup","3. grup"],[["Poşet (hücre zarı)","+","+","+"],["Jöle (sitoplazma)","+","+","+"],["Ceviz (çekirdek)","+","–","+"],["Karton kutu (hücre duvarı)","–","+","+"],["Yeşil düğme (kloroplast)","–","+","+"]],(5.6,2.8),sut=[.46,.16,.16,.16],sol=True)
GEM["P17"]=("One large clear illustration of a school light microscope in side view on a plain background, with four simple solid markers next to thin leader lines. Star: the eyepiece lens at the top of the tube. Triangle: the lowest objective lens on the rotating nosepiece. Circle: the flat stage with clips holding a glass slide. Square: the lamp under the stage. All four parts must be distinct and correctly placed. No person, no other marker.",[])
GEM["P18"]=("One circular microscope field of view on a black background: about seven separate cells scattered with gaps between them, each cell with an irregular, softly rounded outline, thin edge, pale blue-stained grainy interior and one darker blue round nucleus near the middle. No regular rows, no thick walls, no green bodies, no straight edges. No pointer.",[])
GEM["P19"]=("Two circular microscope fields of view side by side on black background. Left field: tightly packed brick-like rectangular cells with thick walls, each cell crowded with many small bright green oval bodies along the edges. Right field: tightly packed long rectangular cells with equally thick walls, one round dark nucleus pushed to the side in each, completely colourless interior with NO green bodies. Same magnification.",["K","L"])
GEM["P20"]=("A pupil's 3D cell model photographed from above at an angle: a green open cardboard shoebox, inside it a transparent plastic sheet lining the walls, clear jelly filling the box, one large blue water balloon in the middle, one purple plum near a corner, four orange bean-shaped candies. There is clearly NOTHING small and green inside the jelly. Next to the box on the table lies an unopened small bag of green peas. No hands.",[])
GEM["P21"]=("A historical style illustration inspired by early cork observations under an old microscope: one round field filled with a honeycomb-like sheet of many small empty box-shaped chambers with thick brown walls. All chambers are totally empty: no nucleus, no liquid, no green bodies. Beside the field an old brass microscope with an oil lamp and a piece of bottle cork. No person, no handwriting.",[])
GEM["P22"]=("Bird's-eye view of a small fictional walled town used as an analogy, with five simple solid markers. Star: a guarded gate in the thin town border fence where some carts are let in and others are stopped. Triangle: the town hall with a round clock tower in the centre. Circle: a power station with chimneys and cables. Square: a very large water tower and storage tank. Heart: a glass greenhouse under the sun where bread and fruit are produced. A thick stone wall surrounds the outside of the fence. No people close-up, no letters.",[])
GEM["P23"]=("Four numbered-free step panels in a two by two grid, close-up of gloved hands preparing a slide. Top left (marked with a star): lowering a thin square cover glass over the sample at an angle. Top right (marked with a triangle): peeling a thin transparent skin from an onion piece with tweezers. Bottom left (marked with a circle): the finished slide clipped on a microscope stage under the lens. Bottom right (marked with a square): spreading the thin onion skin in a drop of water on a glass slide, no cover glass yet.",[])
GEM["P24"]=("Two panels showing one animal cell each, same size, soft rounded outline, one purple nucleus each. Left cell: exactly three orange bean-shaped mitochondria with folded inner lines. Right cell: exactly twelve identical orange bean-shaped mitochondria spread through the cell. No green bodies, no walls, no other differences.",["K hücresi","L hücresi"])
GEM["P25"]=("Two cells drawn in an exploded peeled-off view, layers floating apart from outside to inside. Left cell: outermost a stiff thick green box-like shell, then a thin flexible film, then a block of clear gel containing a nucleus, one very large blue sac and green oval bodies. Right cell: outermost only a thin flexible film, then a rounded mass of clear gel containing a nucleus and several tiny blue sacs, no stiff shell. A star marker next to the thick green shell, a triangle next to each of the two thin films.",["1. hücre","2. hücre"])
GEM["P26"]=("Two panels. Left panel: a sealed transparent bag full of water gel lying on a table, a finger presses it from the side and the bag clearly bulges and changes shape. Right panel: an identical bag of water gel placed tightly inside a stiff transparent plastic box, a finger presses the box from the side in the same way, the box and bag keep their straight shape. Same finger, same size.",["1. model","2. model"])
GEM["P27"]=("Two circular views through the same school microscope placed side by side with a small inset of the microscope under each view. Left: the circular view is completely dark, the inset shows the lamp under the stage switched off (grey bulb), a slide is correctly clipped on the stage, lens in place. Right: the circular view is bright and shows purple-stained rectangular onion cells, the inset shows the same microscope with the lamp glowing yellow. Everything else identical.",["1. bakış","2. bakış"])
GEM["P28"]=("Four separate nature photos in a two by two grid, each with a simple marker in the corner. Star: a ginger cat sitting. Triangle: a round spiny cactus in a pot. Circle: a butterfly with orange wings resting on a grey stone (no plant visible). Square: a fern with large curled green leaves. Plain soft backgrounds, no other living things in any photo.",[])
GEM["P29"]=("Four isolated organelle drawings in a row on white, each with a marker under it. Star: an orange bean-shaped body cut open with wavy inner folds. Triangle: a green oval body cut open with stacks of green coins inside. Circle: a purple sphere with a smaller dark ball inside and tiny pores on its surface. Square: a large transparent blue water-filled sac. Similar drawing size, no whole cell, no arrows.",[])
GEM["P30"]=("One single composite cell drawing split by a vertical dashed line. Left half is half of a plant cell: straight thick green wall, thin membrane inside it, half of a very large blue sac, green oval bodies. Right half is half of an animal cell: rounded thin membrane, tiny blue sacs, no wall. One purple nucleus sits exactly on the dashed line, clear jelly continues in both halves. Markers with leader lines: star on the thick green wall, triangle on the nucleus, circle on a green oval body, square on the clear jelly.",[])
GEM["P31"]=("Three round microscope fields side by side showing crumbs of a sandwich. Left field: irregular rounded cells without walls, each with one dark nucleus, no green. Middle field: brick-like cells with thick walls packed with green oval bodies. Right field: long colourless brick-like cells with thick walls and one nucleus each, no green bodies at all.",["1","2","3"])
GEM["P32"]=("A raw hen's egg cracked onto a clear glass plate, seen from above, used as a cell model. Markers with leader lines: star on the round yellow yolk, triangle on the transparent egg white around it, circle on the thin whitish skin peeled from the inside of the shell, square on a piece of the hard broken shell lying at the edge. Clean table, nothing else.",[])
# ================= TEST 1-25
Q("model_benzetme","görselli","KG8","kolay","Bir kütüphane, girişine asacağı büyük hücre posterinde beş yapıyı harflerle gösteriyor. Afişte \"Bu yapı hücreyi yönetir.\" cümlesinin yanına bir harf yazılacaktır.\n\n**Cümlenin yanına hangi harf yazılmalıdır?**",
 ["L","K","M","P"],
 ["En dıştaki kalın hücre duvarını seçer; duvar hücreye şekil ve destek verir.","Kapladığı yer büyük diye kofulu yönetici sanır; koful su ve atık depolar.","Turuncu mitokondriyi seçer; mitokondri hücreyi yönetmez, enerji üretir."],
 "Hücreyi yöneten yapı çekirdektir. Posterde çekirdek, içinde küçük koyu bir yuvarlak bulunan mor yapıdır ve L ile gösterilmiştir. M büyük kofulu, K hücre duvarını, P mitokondriyi gösterir.",
 "P01","Öğrenci harflerin hangi yapıyı gösterdiğini yalnız posterden okur.")
Q("siniflandirma","görselli","KG18","kolay","Doğa fotoğrafları yarışmasında dört fotoğrafın köşesine birer işaret konmuştur. Jüri, fotoğraftaki canlıların hücrelerini mikroskopla incelemeyi planlıyor.\n\n**Hangi işaretli fotoğraflardaki canlıların hücrelerinde hücre duvarı görülmesi beklenir?**",
 ["Üçgen ve kare","Yıldız ve daire","Yıldız ve üçgen","Daire ve kare"],
 ["İki hayvanı seçer; kedi ile kelebeğin hücrelerinde hücre duvarı bulunmaz.","Dikenleri nedeniyle kaktüsü doğru bulur; kedinin hayvan olduğunu gözden kaçırır.","Eğrelti otunu doğru bulur; kelebeğin renkli kanadını bitki yaprağı gibi düşünür."],
 "Hücre duvarı bitki hücrelerinde bulunur. Üçgen işaretli fotoğrafta kaktüs, kare işaretlide eğrelti otu vardır; ikisi de bitkidir. Yıldız işaretli kedi ve daire işaretli kelebek hayvandır, hücrelerinde duvar yoktur.",
 "P28","Öğrenci işaretli canlıları yalnız fotoğraflardan tanır.")
Q("veri_yorumlama","tablolu","KG8","orta","Bir araştırmacı dört hücreyi inceleyip bulgularını çizelgeye işliyor. Hücrelerden birinin, ışık alan yeşil bir yapraktan alındığını biliyor.\n\n**Yeşil yapraktan alınan hücre hangisidir?**",
 ["K","L","M","N"],
 ["Hücre duvarına ve büyük kofula bakar ama kloroplast bulunmadığını atlar; kök hücresi olabilir.","Çekirdeğin varlığını yeterli sayar; duvarı ve kloroplastı olmayan hücre hayvana aittir.","Kofulun varlığına bakar; küçük koful ve duvarın olmaması hayvan hücresini gösterir."],
 "Yeşil yaprak hücresinde hem hücre duvarı hem kloroplast bulunmalıdır. İkisi birden yalnız K'de vardır. L'de duvar vardır ama kloroplast yoktur; toprak altındaki bir bitki bölümünden gelebilir. M ve N hayvan hücresidir.",
 "P03","Öğrenci hücrelerdeki yapıları yalnız çizelgeden okur.",sira=0)
Q("hata_bulma","görselli","KG4","orta","Bir öğrenci, bitki ve hayvan hücrelerini iki halkayla karşılaştırıyor. Ortak yapıları halkaların kesiştiği yere yazıyor. Yapılardan biri yanlış bölgededir.\n\n**Şemada hangi yapı kesişim bölgesine taşınmalıdır?**",
 ["Mitokondri","Sentrozom","Kloroplast","Hücre duvarı"],
 ["Sentrozomu iki hücrede ortak sanır; şemadaki yeri doğrudur, hayvan hücresinde bulunur.","Kloroplastın her hücrede olduğunu düşünür; bitki tarafında olması doğrudur.","Hücre duvarını hücre zarıyla karıştırır; ortak olan yapı zardır."],
 "Mitokondri yalnız hayvan hücresi bölgesine yazılmıştır. Oysa bitki hücreleri de enerjiye ihtiyaç duyar ve mitokondri taşır; bu yapı ortaktır. Hücre duvarı ile kloroplastın bitki, sentrozomun hayvan bölgesinde olması doğrudur.",
 "P02","Öğrenci yapıların hangi bölgeye yazıldığını yalnız şemadan görür.")
Q("model_benzetme","görselli","KG12","orta","Bir öğretmen, hücreyi surlarla çevrili bir kasabaya benzeten bir maket yaptırıyor. Öğrencilerden biri aynı maketi hayvan hücresine uyarlamak istiyor.\n\n**Bu öğrenci kasabadan taş sur ile birlikte hangi işaretli yapıyı da kaldırmalıdır?**",
 ["Kalp","Yıldız","Üçgen","Daire"],
 ["Kontrollü kapıyı kaldırır; kapı hücre zarı gibidir ve zar hayvan hücresinde de vardır.","Belediye binasını kaldırır; bina çekirdeğe benzer, hayvan hücresinde çekirdek bulunur.","Elektrik santralini kaldırır; santral mitokondriye benzer ve iki hücrede de bulunur."],
 "Taş sur hücre duvarına, kalp işaretli sera ise ışıkla besin ürettiği için kloroplasta benzer. Bu iki yapı hayvan hücresinde yoktur. Kapı zarı, belediye çekirdeği, santral mitokondriyi, su deposu kofulu temsil eder; bunlar hayvan hücresinde de bulunur.",
 "P22","Öğrenci işaretlerin gösterdiği yapıları yalnız maket çiziminden öğrenir.")
Q("onculu","öncüllü","KG3","orta","Bir belgeselde sunucu, elma ağacı ile onu gagalayan ağaçkakanın hücrelerini karşılaştırıyor.\n\n**Buna göre**\nI. İkisinin hücrelerinde de çekirdek ve sitoplazma bulunur.\nII. Ağaçkakanın hücrelerinde hücre zarı yerine hücre duvarı bulunur.\nIII. İkisinin hücreleri de mitokondride enerji üretir.\n**ifadelerinden hangileri doğrudur?**",
 ["Yalnız I","I ve II","I ve III","II ve III"],
 ["Bitkilerde mitokondri olmadığını sanır; bitki hücreleri de enerji üretir.","Zar ile duvarı birbirinin yerine geçen yapılar sanır; hayvanda duvar yoktur.","Çekirdek ve sitoplazmanın ortak olduğunu gözden kaçırır, duvarı da hayvana verir."],
 "I doğrudur: çekirdek ve sitoplazma iki hücrede de vardır. II yanlıştır: hayvan hücresinde hücre zarı bulunur, hücre duvarı bulunmaz. III doğrudur: elma ağacının hücreleri de yaşamak için enerjiye ihtiyaç duyar ve mitokondri taşır.",sira=2)
Q("veri_yorumlama","grafikli","KG6","zor","Bir laboratuvara 20 hücre örneği gelmiştir. Her örnekte dört yapının bulunup bulunmadığına bakılmış, yapının görüldüğü örnekler sayılmıştır. Örneklerin hepsi bitki ya da hayvan hücresidir.\n\n**Grafiğe göre kloroplastı bulunmayan bitki hücresi sayısı kaçtır?**",
 ["5","7","8","13"],
 ["Kloroplastı olan bitki hücrelerini sayar; soruda bulunmayanlar istenmiştir.","Hücre duvarı olmayanları hesaplar; 20 − 12 = 8, hayvan hücrelerinin sayısıdır.","20 − 7 = 13 işlemini yapar; bu sayıya hayvan hücreleri de karışmıştır."],
 "Hücre duvarı yalnız bitki hücrelerinde bulunduğu için 12 örnek bitki hücresidir. Bunların 7'sinde kloroplast görülmüştür. 12 − 7 = 5 bitki hücresinde kloroplast yoktur; bu hücreler kök ya da soğan gibi ışık almayan bölümlerden gelebilir.",
 "P04","Öğrenci yapıların görülme sayılarını yalnız grafikten okur.",sira=0)
Q("surec_siralama","görselli","KG17","orta","Biyoloji kulübünde bir üye, soğan zarını mikroskopta incelemek için yaptığı işlemlerin fotoğraflarını karıştırmıştır. Fotoğrafları doğru sıraya dizmek istiyor.\n\n**İşlemlerin doğru sırası hangi seçenekte verilmiştir?**",
 ["Üçgen, kare, yıldız, daire","Kare, üçgen, yıldız, daire","Üçgen, yıldız, kare, daire","Yıldız, üçgen, kare, daire"],
 ["Zarı suya, soğandan ayırmadan önce yerleştirir; önce ince zar soyulmalıdır.","Lameli zar yayılmadan kapatır; örnek önce su damlasına serilir.","Örnek hazırlanmadan ince cam kapatılır; camın altında inceleyecek bir şey olmaz."],
 "Önce soğandan ince zar soyulur (üçgen). Zar, lam üzerindeki su damlasına yayılır (kare). Üstüne ince cam eğik biçimde kapatılır (yıldız). Hazır örnek mikroskobun tablasına yerleştirilir (daire).",
 "P23","Öğrenci her işaretin hangi işlemi gösterdiğini yalnız fotoğraflardan anlar.")
Q("neden_sonuc","görselli","KG3","kolay","Spor bilimleri merkezinde iki hayvan hücresi inceleniyor. Hücrelerden biri sürekli çalışan bir kastan, öteki az enerji harcayan bir bölümden alınmıştır.\n\n**Kastan alınan hücre hangisidir ve bunu gösteren kanıt nedir?**",
 ["L; daha çok mitokondrisi vardır, daha çok enerji üretir.","K; daha az mitokondrisi vardır, daha çok enerji üretir.","L; daha çok kloroplastı vardır, daha çok besin üretir.","K; daha büyük çekirdeği vardır, daha çok enerji üretir."],
 ["Mitokondri azaldıkça enerjinin arttığını sanır; enerjiyi üreten yapı mitokondridir.","Turuncu yapıları kloroplast sanır; hayvan hücresinde kloroplast bulunmaz.","Çekirdeklerin eşit olduğunu görmez; ayrıca enerji üreten yapı çekirdek değildir."],
 "Mitokondri hücreye enerji sağlar. K'de 3, L'de 12 mitokondri vardır. Sürekli çalışan kas daha çok enerjiye ihtiyaç duyduğu için çok mitokondrili L hücresi kastan alınmıştır.",
 "P24","Öğrenci iki hücredeki mitokondri sayısını yalnız görselden sayar.")
Q("karsilastirma","görselli","KG1","orta","Bir akvaryumcu, su bitkisinin yaprağından ve mutfaktaki soğandan aldığı ince zarları mikroskopta yan yana inceliyor.\n\n**İki görüntünün ortak yönü ve farkı hangi seçenekte doğru verilmiştir?**",
 ["Ortak: hücre duvarı — Fark: kloroplast yalnız K'de vardır.","Ortak: kloroplast — Fark: hücre duvarı yalnız K'de vardır.","Ortak: hücre duvarı — Fark: kloroplast yalnız L'de vardır.","Ortak: sentrozom — Fark: çekirdek yalnız L'de vardır."],
 ["İki özelliğin yerini değiştirir; kalın duvar ikisinde, yeşil yapılar birinde görülür.","Ortak yönü doğru bulur ama yeşil yapıların hangi görüntüde olduğunu karıştırır.","Bitki hücrelerinde görülmeyen sentrozomu ortak sayar; çekirdek de iki hücrede bulunur."],
 "İki görüntüde de hücreler tuğla gibi dizilmiştir ve kalın duvarlıdır; ikisi de bitkidir. Yeşil kloroplastlar yalnız K'dedir. Soğan toprak altında, ışıktan uzakta geliştiği için L'de kloroplast görülmez.",
 "P19","Öğrenci yeşil yapıların hangi görüntüde bulunduğunu yalnız görselden görür.")
Q("hipotez_sinama","bağlam","KG10","zor","Mira, birkaç yaprak hücresi inceledikten sonra şu genellemeyi yazıyor: \"Kloroplastı olmayan her hücre hayvan hücresidir.\" Öğretmeni, bu genellemeyi sınaması için yeni bir örnek seçmesini istiyor.\n\n**Mira hangi örneği incelerse genellemesinin yanlış olduğunu görür?**",
 ["Toprak altındaki havuç kökünden alınan hücreyi","Kurbağanın derisinden alınan hücreyi","Güneş gören nane yaprağından alınan hücreyi","İnsan yanağının içinden alınan hücreyi"],
 ["Kloroplastı yoktur ve hayvandır; bu örnek genellemeyi çürütmez, destekler.","Kloroplastı olan bir bitki hücresidir; genelleme kloroplastı olmayanlar içindir.","Kloroplastsız bir hayvan hücresidir; genellemeyle uyumlu bir sonuç verir."],
 "Genellemeyi çürütmek için kloroplastı olmayan ama hayvana ait olmayan bir hücre gerekir. Havuç kökü toprak altındadır, hücrelerinde kloroplast bulunmaz; hücre duvarı ise bitki olduğunu gösterir. Kurbağa ve yanak hücreleri genellemeye uyar.")
Q("tanilayici_agac","görselli","KG15","orta","Bir öğrenci, hücreleri ayırmak için sorulardan oluşan bir anahtar hazırlıyor. Mikroskobundaki örnek, köşeli biçimli bir patates yumrusu hücresidir ve içinde yeşil yapı görülmemektedir.\n\n**Bu hücre anahtarın hangi çıkışına ulaşır?**",
 ["1. çıkış","2. çıkış","3. çıkış","4. çıkış"],
 ["Her bitki hücresinde kloroplast bulunduğunu sanır; örnekte yeşil yapı görülmemiştir.","Köşeli biçimi hücre duvarıyla bağdaştırmaz ve olmayan kloroplastı var sayar.","Yeşil yapı olmayınca hücreyi hayvana ait sanır; köşeli biçim duvarı gösterir."],
 "Patates bir bitkinin bölümüdür ve hücreleri köşelidir; ilk soruya \"Evet\" denir. Yumru toprak altındadır, hücrede yeşil yapı yoktur; ikinci soruya \"Hayır\" denir. Bu yol 2. çıkışa götürür.",
 "P07","Öğrenci soruların sırasını ve çıkış numaralarını yalnız anahtardan okur.",sira=1)
Q("hata_bulma","görselli","KG12","kolay","Bir öğrenci, bitki hücresi maketini sergiye götürmek üzere hazırlamıştır. Kutunun içine her yapı için bir malzeme koymuş, ancak bir paketi açmayı unutmuştur.\n\n**Öğrencinin maketinde hangi yapı eksiktir?**",
 ["Kloroplast","Çekirdek","Koful","Hücre duvarı"],
 ["Mor eriği görmez; erik makette çekirdeği temsil etmektedir.","Ortadaki su dolu büyük balonu atlar; balon kofulu temsil eder.","Yeşil karton kutunun kenarlarını hesaba katmaz; kutu hücre duvarını temsil eder."],
 "Karton kutu hücre duvarını, saydam örtü hücre zarını, jöle sitoplazmayı, erik çekirdeği, su balonu kofulu temsil eder. Turuncu şekerler mitokondridir. Bezelye paketi masada kapalı kalmıştır; yeşil kloroplastlar eksiktir.",
 "P20","Öğrenci makette hangi malzemenin bulunmadığını yalnız görselden saptar.")
Q("veri_yorumlama","grafikli","KG15","zor","Bir ders kitabında şu bilgi yer alıyor: \"Bitki hücresi olgunlaştıkça kofulu büyür. Hayvan hücresinin kofulları ise küçüktür.\" İki hayvan hücresi, bir genç ve bir olgun bitki hücresi ölçülüyor.\n\n**Bilgi ile grafik birlikte kullanıldığında genç bitki hücresi hangisidir?**",
 ["K","L","M","N"],
 ["Küçük kofulu gençlik işareti sanır; %8'lik koful, %5'lik gibi hayvan hücresine uyar.","En büyük kofulu genç hücreye verir; bilgiye göre koful olgunlaştıkça büyür.","En küçük değeri en genç hücre sayar; bu değer hayvan hücresinin özelliğidir."],
 "Kofulu çok az yer kaplayan K (%8) ve N (%5) hayvan hücreleridir. Geriye L (%85) ve M (%40) kalır. Bitkide koful olgunlaştıkça büyüdüğüne göre olgun hücre L, genç hücre M'dir.",
 "P05","Öğrenci kofulların kapladığı yeri yalnız grafikten okur.",sira=2)
Q("karar_verme","görselli","KG8","kolay","Mikroskobu ilk kez kullanan bir öğrenciye arkadaşı şunu söylüyor: \"Hazırladığın camı ışığın üstündeki düz bölüme koy ve iki kıskaçla sabitle.\"\n\n**Arkadaşının anlattığı bölüm hangi işaretle gösterilmiştir?**",
 ["Daire","Yıldız","Üçgen","Kare"],
 ["Gözle bakılan merceği seçer; örnek oraya konmaz, oradan bakılır.","Örneğe yakın duran merceği seçer; bu mercek görüntüyü büyütür, camı taşımaz.","Işık kaynağını seçer; ışık örneğin altından gelir ama örnek lambaya konmaz."],
 "Örneğin konduğu düz bölüm tabladır; kıskaçlar camı burada tutar. Çizimde daire tablayı gösterir. Yıldız bakılan merceği, üçgen örneğe yakın merceği, kare ışık kaynağını gösterir.",
 "P17","Öğrenci işaretlerin hangi bölümü gösterdiğini yalnız görselden görür.")
Q("kanit_secme","görselli","KG18","kolay","Bir hemşirelik okulunda öğrenciler, boyanmış bir örneği mikroskopta inceliyor. Örneğin bitkiden mi hayvandan mı alındığı yazılmamıştır.\n\n**Örneğin hayvandan alındığını destekleyen gözlem hangisidir?**",
 ["Hücreler yuvarlağımsıdır ve kalın bir duvarları görülmez.","Hücrelerin ortasında koyu boyanmış bir çekirdek görülür.","Hücrelerin içinde soluk mavi bir bölüm görülür.","Örnekte birden çok hücre yan yana görülür."],
 ["Çekirdek bitki hücresinde de bulunur; iki canlıyı ayırmaya yaramaz.","Boyanan bölüm sitoplazmadır; sitoplazma iki hücrede de vardır.","Bitki örneklerinde de çok hücre görülebilir; sayı ayırt edici değildir."],
 "Ayırt edici kanıt, yalnız bir hücre türünde görülen özelliktir. Görüntüdeki hücrelerin kenarı ince, biçimi yuvarlağımsı ve düzensizdir; hücre duvarı yoktur. Çekirdek ve sitoplazma ise bitki hücresinde de bulunur.",
 "P18","Öğrenci hücrelerin biçimini ve duvarının olmadığını yalnız görüntüden görür.")
Q("neden_sonuc","grafikli","KG17","zor","Bir çiçekçi, saksıdaki bitkiyi birkaç gün sulamıyor; sonra yeniden suluyor. Her gün bir yaprak hücresi incelenip kofulun kapladığı yer ölçülüyor. Bitkinin yaprakları bir süre pörsüyor, sonra eski hâline dönüyor.\n\n**Grafikten yola çıkarak bitkinin ne zaman sulandığı ve kofulun görevi için ne söylenebilir?**",
 ["3. günden sonra sulanmıştır; koful su depolar.","1. günden sonra sulanmıştır; koful su depolar.","3. günden sonra sulanmıştır; koful besin üretir.","5. günden sonra sulanmıştır; koful enerji üretir."],
 ["İlk düşüşü sulama sanır; 1. günden sonra koful küçülmeyi sürdürmüştür.","Günü doğru bulur ama görevi karıştırır; besin üreten yapı kloroplasttır.","Kofulun en son büyük olduğu günü seçer; enerji üreten yapı ise mitokondridir."],
 "Kofulun kapladığı yer 0. günden 3. güne kadar %80'den %40'a iner. 3. günden sonra hızla %78'e çıkar; su bu sırada verilmiştir. Kofulun susuzlukta küçülüp sulanınca büyümesi, su depoladığını gösterir.",
 "P15","Öğrenci kofulun ne zaman küçülüp ne zaman büyüdüğünü yalnız grafikten izler.")
Q("deney_yorumlama","görselli","KG5","orta","Bir öğrenci, içi su jeli dolu iki saydam poşetle hücreleri modelliyor. Poşetlerden birini sert bir kutuya yerleştiriyor ve iki modele de aynı biçimde bastırıyor.\n\n**Bu deneme bitki hücresinin hangi özelliğini açıklar?**",
 ["Hücre duvarı sayesinde biçimini korumasını","Kloroplast sayesinde besin üretmesini","Çekirdek sayesinde yönetilmesini","Mitokondri sayesinde enerji üretmesini"],
 ["Modelde ışık ya da besin yoktur; denenen şey yalnız biçim değişikliğidir.","Modelde yönetici bir parça bulunmaz; poşet ve kutu çekirdeği temsil etmez.","Enerjiyle ilgili bir ölçüm yapılmamıştır; yalnız bastırınca ne olduğu gözlenmiştir."],
 "1. modelde yalnız poşet vardır; bastırılınca biçimi değişir. 2. modelde poşet sert kutunun içindedir ve biçimi korunur. Kutu hücre duvarını temsil eder; bitki hücresinin köşeli biçimini koruması bu sayededir.",
 "P26","Öğrenci iki modelin bastırılınca ne olduğunu yalnız görselden görür.")
Q("gorus_degerlendirme","bağlam","KG18","orta","Üç kardeş, bahçedeki salatalık fidesi hakkında konuşuyor.\nNil: \"Fidenin yaprak hücreleri besini kloroplastta üretir.\"\nOzan: \"Fidenin hücrelerinde hücre zarı yoktur, çünkü duvarı vardır.\"\nPelin: \"Fidenin kök hücreleri de mitokondri taşır.\"\n\n**Kardeşlerden hangilerinin söylediği doğrudur?**",
 ["Nil ve Pelin","Yalnız Nil","Nil ve Ozan","Ozan ve Pelin"],
 ["Kök hücresinin enerjiye ihtiyacı olmadığını sanır; bütün bölümler yaşamak için enerji kullanır.","Duvar varsa zarın olmayacağını düşünür; zar, duvarın hemen iç yanında bulunur.","Fidenin besin ürettiği yapıyı bilmez ve zarla duvarı aynı yapı sanır."],
 "Nil doğru söyler: yeşil bitki besinini kloroplastta üretir. Ozan yanlış söyler: bitki hücresinde hem hücre duvarı hem hücre zarı vardır. Pelin doğru söyler: kök hücresi de canlıdır, enerjisini mitokondride üretir.")
Q("karsilastirma","görselli","KG2","kolay","Bir animasyoncu, iki hücreyi katman katman açılmış hâlde çiziyor. Yıldız ve üçgen işaretleriyle bazı katmanları gösteriyor.\n\n**İşaretli katmanlar için hangi yorum doğrudur?**",
 ["Üçgen iki hücrede de vardır, yıldız yalnız bitki hücresindedir.","Yıldız iki hücrede de vardır, üçgen yalnız bitki hücresindedir.","Üçgen de yıldız da yalnız bitki hücresinde bulunur.","Üçgen de yıldız da iki hücrede ortak olarak bulunur."],
 ["Sert kabuk ile ince zarı karıştırır; sert kabuk yalnız 1. hücrededir.","2. hücrenin en dışındaki ince zarı görmez; zar her iki çizimde de vardır.","2. hücrede sert kabuğun olmadığını atlar; hayvan hücresinde duvar bulunmaz."],
 "Yıldız, 1. hücrenin en dışındaki sert hücre duvarını gösterir; 2. hücrede böyle bir katman yoktur. Üçgen ince hücre zarını gösterir ve iki hücrede de vardır. Bu nedenle 1. hücre bitkiye, 2. hücre hayvana aittir.",
 "P25","Öğrenci hangi katmanın kaç hücrede bulunduğunu yalnız çizimden görür.")
Q("hata_bulma","görselli","KG4","zor","Bir öğretmen, öğrencilerinden hayvan hücresinin çizimini istemiştir. Dört çizimden yalnız biri eksiksiz ve doğrudur.\n\n**Öteki üç çizimdeki hatalar hangi seçenekte doğru verilmiştir?**",
 ["L: kloroplast var, M: çekirdek yok, N: hücre duvarı var","L: mitokondri var, M: çekirdek yok, N: hücre duvarı var","K: sentrozom var, L: kloroplast var, M: çekirdek yok","L: kloroplast var, M: hücre zarı yok, N: çekirdek yok"],
 ["Turuncu mitokondriyi hata sayar; hayvan hücresinde bulunur, L'deki hata yeşil yapıdır.","Sentrozomu hata sayar; hayvan hücresinde bulunur. N'deki hücre duvarını ise görmez.","M'nin zarı çizilmiştir, eksik olan çekirdektir; N'de ise çekirdek bulunmaktadır."],
 "K'de zar, çekirdek, küçük kofullar, mitokondri ve sentrozom vardır; çizim doğrudur. L'ye hayvan hücresinde bulunmayan yeşil kloroplast eklenmiştir. M'de çekirdek unutulmuştur. N'nin çevresine hücre duvarı çizilmiştir.",
 "P08","Öğrenci dört çizimdeki farkları yalnız görselden bulur.")
Q("genelleme","bağlam","KG14","orta","Bir öğrenci gözlemlerini şöyle yazıyor: \"Marul, elma kabuğu ve gül yaprağının hücreleri köşeliydi, hepsinde duvar vardı. Balık, tavuk ve kedi hücrelerinde duvar yoktu, biçimleri yuvarlağımsıydı.\" Sırada zeytin yaprağı ve kaplumbağa var.\n\n**Öğrencinin gözlemlerine uyan tahmin hangisidir?**",
 ["Zeytinde duvar görülür, kaplumbağada görülmez.","Kaplumbağada duvar görülür, zeytinde görülmez.","İkisinde de duvar görülür, çünkü ikisi de serttir.","İkisinde de duvar görülmez, çünkü ikisi de küçüktür."],
 ["Kaplumbağanın sert kabuğunu hücre duvarı sanır; kabuk, hücrenin bir bölümü değildir.","Canlının sertliğine bakar; gözlemlerdeki ayrım bitki ve hayvan ayrımıdır.","Canlının büyüklüğünü ölçüt alır; gözlemlerde büyüklükle ilgili bir bilgi yoktur."],
 "Gözlemlerdeki örüntü şudur: bitkilerin hücreleri duvarlı ve köşeli, hayvanlarınki duvarsız ve yuvarlağımsıdır. Zeytin bitki, kaplumbağa hayvandır. Bu yüzden duvar yalnız zeytin yaprağında beklenir; kaplumbağanın kabuğu ayrı bir yapıdır.")
Q("karsilastirma","görselli","KG16","zor","Bir öğrenci aynı soğan zarını üç farklı büyütmeyle inceliyor ve gördüklerini olduğu gibi çiziyor. Örneği hiç değiştirmiyor.\n\n**Çizimlerin büyütmesi az olandan çok olana doğru sıralaması hangisidir?**",
 ["M, K, L","L, K, M","K, L, M","M, L, K"],
 ["Çok hücre görmeyi çok büyütme sanır; büyütme arttıkça görülen hücre sayısı azalır.","Çizimleri diziliş sırasıyla yazar; en küçük görünen hücreler M'dedir.","En az büyütmeyi doğru bulur; L'deki tek büyük hücreye rağmen K'yi en çok büyütülmüş sayar."],
 "Örnek aynı olduğuna göre hücrelerin büyük görünmesi, büyütmenin çok olduğunu gösterir. M'de çok sayıda küçük hücre, K'de daha az ve orta büyüklükte hücre, L'de neredeyse tek bir hücre görülür. Büyütme M, K, L sırasında artar.",
 "P10","Öğrenci hücrelerin görünen büyüklüğünü yalnız çizimlerden karşılaştırır.")
Q("model_benzetme","tablolu","KG12","kolay","Bir öğrenci, hücreyi fabrikaya benzettiği bir sunum hazırlıyor. Hazırladığı çizelgedeki dört benzetmeden birinde hücre yapısını yanlış seçiyor.\n\n**Çizelgede hangi bölümün karşısındaki yapı değiştirilmelidir?**",
 ["Elektrik santrali","Müdür odası","Kontrollü giriş kapısı","Güneş panelli mutfak"],
 ["Müdür fabrikayı yönetir, çekirdek de hücreyi; bu benzetme doğrudur.","Kapı giriş çıkışı denetler, hücre zarı da aynı işi yapar; benzetme doğrudur.","Mutfak güneş yardımıyla yiyecek hazırlar; kloroplast da ışıkla besin üretir."],
 "Elektrik santrali fabrikaya enerji sağlar. Hücrede enerji sağlayan yapı mitokondridir; karşısına yazılan koful ise depo görevi yapar. Çekirdek, hücre zarı ve kloroplast doğru bölümlerle eşleştirilmiştir.",
 "P12","Öğrenci hangi bölüme hangi yapının yazıldığını yalnız çizelgeden okur.")
Q("neden_sonuc","grafikli","KG3","orta","Bir ziraat öğrencisi, aynı bitkinin dört bölümünden hücre alıp kloroplastları sayıyor. Arkadaşı, bitkinin besini en çok nerede ürettiğini soruyor.\n\n**Grafiğe göre arkadaşına hangi cevabı vermelidir?**",
 ["Yaprağın üst yüzünde; kloroplast en çok oradadır.","Yeşil gövdede; kloroplast en çok oradadır.","Kırmızı taç yaprakta; renkli bölümler besin üretir.","Bütün bölümlerde eşit; hepsi aynı bitkiye aittir."],
 ["Çubukların yüksekliğini karşılaştırmaz; gövdede 18, yaprağın üst yüzünde 60 kloroplast vardır.","Her rengi besin üretimine bağlar; taç yaprakta kloroplast görülmemiştir.","Hücrelerin aynı bitkiden gelmesine bakar; kloroplast sayıları 60, 18 ve 0'dır."],
 "Besin, ışık yardımıyla kloroplastta üretilir. Kloroplast sayısı yaprağın üst yüzünde 60, yeşil gövdede 18, kök ve taç yaprakta sıfırdır. Kloroplastı en çok olan ve ışık alan yaprağın üst yüzünde en çok besin üretilir.",
 "P09","Öğrenci bölümlere göre kloroplast sayılarını yalnız grafikten okur.")
# ================= TEST 26-50
Q("karsilastirma","görselli","KG12","orta","Bir müze, tek çizimde iki hücreyi birleştiriyor: Kesikli çizginin solunda bitki hücresinin, sağında hayvan hücresinin yarısı var. Ziyaretçi, işaretlerden iki hücrede de bulunanları seçecek.\n\n**Ziyaretçi hangi işaretleri seçmelidir?**",
 ["Üçgen ve kare","Yıldız ve daire","Üçgen ve daire","Yıldız ve kare"],
 ["Yalnız bitkiye ait olanları seçer; duvar ve kloroplast sağ yarıda yoktur.","Çekirdeği doğru seçer; yeşil kloroplastın yalnız sol yarıda bulunduğunu görmez.","Sitoplazmayı doğru seçer; kalın duvarın sağ yarıda sürmediğini görmez."],
 "Üçgen, kesikli çizginin üstündeki çekirdeği; kare iki yarıyı da dolduran sitoplazmayı gösterir. İkisi de ortaktır. Yıldız hücre duvarını, daire kloroplastı gösterir ve bunlar yalnız sol yarıda, yani bitki hücresindedir.",
 "P30","Öğrenci işaretlerin gösterdiği yapıları ve hangi yarıda olduklarını yalnız çizimden görür.")
Q("siniflandirma","görselli","KG8","kolay","Bir bilgi oyununda altı kutucuk bulunuyor. Oyuncu, yazan yapı yalnız bitki hücresinde bulunuyorsa kutucuğa dokunuyor, ötekileri boş bırakıyor.\n\n**Oyunu hatasız bitiren kişi hangi kutucuklara dokunur?**",
 ["2 ve 6","1 ve 3","2 ve 4","4 ve 6"],
 ["Mitokondri ile çekirdeği seçer; ikisi de hayvan hücresinde de bulunur.","Hücre duvarını doğru seçer; sentrozom ise hayvan hücresinde bulunan bir yapıdır.","Kloroplastı doğru seçer; sentrozomu da bitkiye ait sanır."],
 "2 numarada hücre duvarı, 6 numarada kloroplast yazar; ikisi hayvan hücresinde bulunmaz. Mitokondri, çekirdek ve sitoplazma iki hücrede de vardır. Sentrozom ise hayvan hücresinde görülür.",
 "P13","Öğrenci yapıların numaralarını yalnız kutucuklardan okur.")
Q("deney_yorumlama","görselli","KG9","zor","Üç kişi, bir sandviçten dökülen kırıntıları mikroskopta inceliyor. Sandviçte marul yaprağı, soğan ve tavuk ciğeri olduğu biliniyor.\n\n**Kırıntılar hangi seçenekte doğru eşleştirilmiştir?**",
 ["1: tavuk ciğeri, 2: marul, 3: soğan","1: tavuk ciğeri, 2: soğan, 3: marul","1: soğan, 2: marul, 3: tavuk ciğeri","1: marul, 2: tavuk ciğeri, 3: soğan"],
 ["Ciğeri doğru bulur; iki bitkiyi ayırırken yeşil kloroplastların hangi görüntüde olduğuna bakmaz.","Marulu doğru bulur; duvarsız hücreleri soğan, duvarlıları ciğer sanır.","Renge ve biçime bakmadan sıralar; duvarsız hücreler yaprağa ait olamaz."],
 "1. görüntüde hücre duvarı yoktur; bu hayvana ait tavuk ciğeridir. 2. görüntüde duvarla birlikte çok sayıda kloroplast vardır; bu yeşil marul yaprağıdır. 3. görüntüde duvar vardır ama kloroplast yoktur; bu soğandır.",
 "P31","Öğrenci her görüntüde duvar ve kloroplast bulunup bulunmadığını yalnız görselden belirler.")
Q("neden_sonuc","görselli","KG17","kolay","Okul laboratuvarında iki arkadaş, aynı soğan örneğine bakıyor. Birinci bakışta hiçbir şey görünmüyor, ikinci bakışta hücreler görünüyor.\n\n**Birinci bakışta hücrelerin görünmemesinin nedeni nedir?**",
 ["Işık kaynağının kapalı olması","Örneğin tablaya konmamış olması","Mercek parçasının takılmamış olması","Örnekte hiç hücre bulunmaması"],
 ["Cam ilk bakışta da tabladadır; kıskaçla sabitlendiği görülmektedir.","Mercek iki durumda da yerindedir; değişen parça mercek değildir.","Aynı örnekte ikinci bakışta hücreler görünmüştür; hücreler baştan beri oradadır."],
 "İki durumda da örnek tablada ve mercek yerindedir. Tek fark, tablanın altındaki lambadır: birincide sönük, ikincide yanıktır. Işık örneğin içinden geçmeyince görüntü karanlık kalır.",
 "P27","Öğrenci iki durum arasındaki tek farkı yalnız görselden bulur.")
Q("model_benzetme","görselli","KG12","zor","Bir aşçılık programında hücre, tavuk yumurtasına benzetiliyor: Sarısı çekirdeğe, akı sitoplazmaya, içteki ince zar hücre zarına karşılık geliyor. Sunucu, modelin hayvan hücresini göstermesini istiyor.\n\n**Modelin hayvan hücresine uyması için hangi işaretli parça modele katılmamalıdır?**",
 ["Kare","Yıldız","Üçgen","Daire"],
 ["Yumurtanın sarısını çıkarır; sarı çekirdeği temsil eder, hayvan hücresinde çekirdek vardır.","Yumurtanın akını çıkarır; ak sitoplazmayı temsil eder ve bütün hücrelerde gereklidir.","İnce zarı çıkarır; zar, hayvan hücresinin en dışındaki yapıyı temsil eder."],
 "Kare, sert kabuk parçasını gösterir. En dışta sert bir örtünün bulunması bitki hücresindeki hücre duvarına benzer; hayvan hücresinde duvar yoktur. Sarı, ak ve ince zar ise çekirdek, sitoplazma ve hücre zarını temsil eder.",
 "P32","Öğrenci işaretlerin yumurtanın hangi parçasını gösterdiğini yalnız görselden görür.")
Q("karar_verme","tablolu","KG15","orta","Bir öğretmen üç gruba hücre maketi ödevi veriyor. Gruplardan biri hayvan hücresi, biri bitki hücresi yapmıştır. Kalan grubun maketinde ise iki hücrede de bulunması gereken bir yapı unutulmuştur.\n\n**Unutulan yapı ve maketi eksik olan grup hangisidir?**",
 ["Çekirdek, 2. grup","Çekirdek, 1. grup","Hücre duvarı, 1. grup","Hücre zarı, 3. grup"],
 ["Yapıyı doğru bulur ama ceviz satırındaki artıları yanlış izler; 1. grupta ceviz vardır.","1. grubun hayvan hücresi yaptığını fark etmez; bu makette duvarın olmaması doğrudur.","Zarı temsil eden poşet üç grupta da kullanılmıştır; eksik olan zar değildir."],
 "1. grupta kutu ve yeşil düğme yoktur; bu hayvan hücresidir. 3. grupta bütün malzemeler vardır; bu bitki hücresidir. 2. grup kutu ve düğme kullanmış ama cevizi, yani çekirdeği koymamıştır.",
 "P16","Öğrenci hangi grubun hangi malzemeyi kullandığını yalnız çizelgeden okur.")
Q("onculu","görselli","KG18","zor","Bir bilim tarihi dergisi, şişe mantarından kesilen ince bir parçanın eski bir mikroskopta nasıl göründüğünü canlandırıyor. Mantar, bir ağacın kabuğundan elde edilir.\n\n**Canlandırmadaki görüntüden**\nI. Mantar bitkiden geldiği için odacıkların kalın kenarları hücre duvarıdır.\nII. Görüntüde çekirdek bulunduğu için hücreler canlıdır.\nIII. Odacıkların içinde yeşil kloroplastlar vardır.\n**yargılarından hangilerine ulaşılabilir?**",
 ["Yalnız I","I ve II","I ve III","II ve III"],
 ["Her hücre görüntüsünde çekirdek olacağını sanır; odacıkların içi boş çizilmiştir.","Her bitki hücresinde kloroplast görüleceğini düşünür; görüntüde yeşil yapı yoktur.","Duvarı gözden kaçırır ve boş odacıklara iki yapıyı birden yerleştirir."],
 "I doğrudur: ağaç kabuğundan gelen parçada kalın kenarlar hücre duvarıdır. II yanlıştır: odacıkların içi boştur, çekirdek görülmez. III yanlıştır: görüntüde yeşil yapı yoktur; mantar kahverengidir.",
 "P21","Öğrenci odacıkların içinin boş olduğunu yalnız görselden görür.",sira=0)
Q("tanima","görselli","KG7","kolay","Bir yapboz kutusundan çıkan dört parçada birer hücre yapısı çizilidir. Kutunun üzerinde şu ipucu yazıyor: \"Aradığın yapı enerji üretir. Bitki hücresinde de hayvan hücresinde de vardır.\"\n\n**İpucuna uyan parça hangi işaretle gösterilmiştir?**",
 ["Yıldız","Üçgen","Daire","Kare"],
 ["Yeşil kloroplastı seçer; kloroplast besin üretir ve hayvan hücresinde bulunmaz.","Çekirdeği seçer; iki hücrede de vardır ama enerji üretmez, hücreyi yönetir.","Kofulu seçer; iki hücrede de bulunabilir ama görevi depolamadır."],
 "İpucu mitokondriyi anlatır. Mitokondri fasulye biçimlidir ve içinde kıvrımlar bulunur; yıldız bunu gösterir. Üçgen kloroplastı, daire çekirdeği, kare kofulu gösterir.",
 "P29","Öğrenci dört yapıyı yalnız çizimlerinden tanır.",sira=0)
Q("hata_bulma","görselli","KG4","orta","Bir öğrenci, hücre konusunu kavram haritasıyla özetliyor ve kurduğu bağlantıları numaralandırıyor. Bağlantılardan biri yanlış bilgi veriyor.\n\n**Haritada hangi numaralı bağlantı silinmelidir?**",
 ["1","2","3","4"],
 ["Hücre duvarının görevini hücre zarınınkiyle karıştırır; duvar şekil ve destek verir.","Büyük kofulu hayvan hücresine ait sanır; bitki hücresinin kofulu büyüktür.","Mitokondrinin yalnız bitkide bulunduğunu düşünür; hayvan hücresi de enerji üretir."],
 "3 numaralı çizgi hayvan hücresini kloroplasta bağlar. Kloroplast hayvan hücresinde bulunmaz; hayvanlar besini hazır alır. 1, 2 ve 4 numaralı bağlantılardaki yapı ve görevler doğrudur.",
 "P14","Öğrenci bağlantıların neyi neye bağladığını yalnız haritadan görür.",sira=2)
Q("karsilastirma","görselli","KG2","orta","Bir öğretmen, tuzlu suda çözünmüş bir maddenin iki hücreye girişini tahtaya çiziyor. Mavi yuvarlak maddeyi, ok ise izlediği yolu gösteriyor.\n\n**Çizime göre K ve L hücreleri için hangi yorum doğrudur?**",
 ["L bitki hücresidir; madde önce hücre duvarından, sonra hücre zarından geçer.","K bitki hücresidir; madde önce hücre duvarından, sonra hücre zarından geçer.","L bitki hücresidir; madde önce hücre zarından, sonra hücre duvarından geçer.","L hayvan hücresidir; madde yalnız hücre zarından geçerek içeri girer."],
 ["Tek katmanlı hücreyi bitkiye ait sanır; K'de duvar değil yalnız zar vardır.","İki katmanı doğru bilir ama sırasını karıştırır; duvar zarın dışındadır.","L'de iki katman olduğunu gözden kaçırır; tek katmanı olan hücre K'dir."],
 "K'de maddenin geçtiği tek katman vardır; bu hücre zarıdır ve K hayvan hücresidir. L'de önce kalın bir katman, sonra ince zar bulunur. Kalın katman hücre duvarıdır; bu yüzden L bitki hücresidir.",
 "P06","Öğrenci maddenin kaç katmandan geçtiğini yalnız çizimden görür.")
Q("tanima","tablolu","KG7","zor","Bir kart oyununda oyuncu, görevi yazan kartları yapılarla eşleştiriyor. Elinde yalnız iki yapı kartı kalmıştır: biri iki hücrede de bulunan ve bitkide çok büyük olan yapı, öteki yalnız bitkide bulunan bir organel.\n\n**Oyuncu bu iki yapı kartını sırasıyla hangi numaralı görev kartlarıyla eşleştirmelidir?**",
 ["4 ve 3","3 ve 4","4 ve 2","1 ve 3"],
 ["Yapıları doğru bulur ama sırayı ters verir; ilk tarif edilen yapı kofuldur.","Kofulu doğru eşleştirir; enerji kartı mitokondriye aittir ve o yalnız bitkide bulunmaz.","Büyük olanı çekirdek sanır; yönetim kartı çekirdeğindir, bitkide çok büyük olan kofuldur."],
 "İlk tarif kofuldur; iki hücrede de bulunur, bitkide büyüktür ve depolama yapar. Bu 4 numaralı karttır. İkinci tarif kloroplasttır; yalnız bitkide bulunur ve besin üretir. Bu da 3 numaralı karttır.",
 "P11","Öğrenci kart numaralarını ve görevleri yalnız çizelgeden okur.")
Q("onculu","öncüllü","KG8","orta","Bir ansiklopedi yazarı, bitki hücresini tanıtan paragrafa yalnız \"hayvan hücresinde görülmeyen\" özellikleri koyacak. Elindeki notlar şunlardır:\n\n**Notlardan**\nI. Işık yardımıyla besin üreten organeli vardır.\nII. En dışında sert bir duvarı vardır.\nIII. Hücreyi yöneten bir çekirdeği vardır.\n**hangileri paragrafa yazılmalıdır?**",
 ["Yalnız II","I ve II","II ve III","I, II ve III"],
 ["Kloroplastın hayvan hücresinde bulunmadığını gözden kaçırır; I. not da ayırt edicidir.","Çekirdeği bitkiye özgü sanır ve besin üreten organeli atlar.","Bütün notlar bitki hücresi için doğrudur; ancak çekirdek hayvan hücresinde de vardır."],
 "I yazılmalıdır: kloroplast hayvan hücresinde yoktur. II yazılmalıdır: hücre duvarı da yalnız bitkidedir. III bitki hücresi için doğrudur ama hayvan hücresinde de çekirdek vardır; ayırt edici değildir.",sira=1)
Q("varsayim","bağlam","KG5","zor","Bir romanda bilim insanı, bir bitkinin bütün hücrelerindeki mitokondrileri durduran bir madde buluyor. Madde kloroplastlara hiç etki etmiyor. Bitki bol ışık alıyor.\n\n**Bu maddenin verildiği bitkide ilk olarak ne beklenir?**",
 ["Besin üretilse bile hücreler ondan yeterince enerji elde edemez.","Işık olsa bile hücreler artık hiç besin üretemez.","Hücreler sert duvarını yitirir ve yuvarlak biçim alır.","Hücreler yönetilemez, çünkü çekirdekleri de yok olur."],
 ["Mitokondri ile kloroplastın görevini karıştırır; besin üreten kloroplast çalışmaktadır.","Enerji üretimini hücrenin sert kabuğuyla karıştırır; madde duvara etki etmemiştir.","Yönetim görevini mitokondriye bağlar; maddenin çekirdeği yok ettiği söylenmemiştir."],
 "Kloroplast çalıştığı için ışıkta besin üretimi başlangıçta sürer. Ancak besinden enerji elde eden yapı mitokondridir. Mitokondriler durunca hücreler yeterli enerji elde edemez. Hücre duvarı ve çekirdek bu maddeden etkilenmemiştir.")
Q("dy_dizisi","bağlam","KG18","orta","Radyo programında dinleyicilere dört cümle okunuyor. Dinleyici doğru cümleye D, yanlış cümleye Y yazıyor.\n1. Hücre zarı canlıdır ve madde geçişini denetler.\n2. Hayvan hücresinin kofulları küçüktür.\n3. Bitki hücresinde sitoplazma bulunmaz.\n4. Kloroplast, bitkiye yeşil rengini verir.\n\n**Bütün cümleleri doğru değerlendiren dinleyicinin cevapları hangisidir?**",
 ["D, D, Y, D","D, Y, Y, D","Y, D, D, D","D, D, D, Y"],
 ["Hayvan hücresinde büyük koful olduğunu sanır; büyük koful bitki hücresindedir.","Zarın denetleme görevini bilmez ve sitoplazmanın yalnız hayvanda olduğunu düşünür.","Sitoplazmayı bitki hücresinden çıkarır ve yeşil rengin kaynağını başka yapıda arar."],
 "1 doğrudur: hücre zarı neyin girip çıkacağını denetler. 2 doğrudur: hayvan hücresinde kofullar küçüktür. 3 yanlıştır: sitoplazma iki hücrede de vardır. 4 doğrudur: yaprakların yeşili kloroplastlardan gelir.")
Q("karar_verme","uzun şıklı","KG13","zor","Bir bilgisayar oyununda her hücre yapısı bir altındır. Oyuncu, içine en az sayıda altın harcayarak temel kısımları tamam, üstelik kendi besinini üretebilen ve biçimini koruyan bir bitki hücresi kuracaktır. Koful bu oyunda isteğe bağlıdır, enerji ise hücreye dışarıdan verilmektedir.\n\n**Oyuncu hangi yapıları satın almalıdır?**",
 ["Hücre zarı, sitoplazma, çekirdek, kloroplast ve hücre duvarı","Hücre zarı, sitoplazma, çekirdek, kloroplast ve sentrozom","Hücre zarı, sitoplazma, çekirdek, koful ve hücre duvarı","Hücre duvarı, sitoplazma, kloroplast, koful ve mitokondri"],
 ["Sentrozomun biçim koruduğunu sanır; bu işi hücre duvarı yapar.","Besin üretimi koşulunu atlar; kloroplast yerine isteğe bağlı kofulu alır.","Duvarın zarın yerini tuttuğunu düşünür; zar ve çekirdek olmadan temel kısımlar eksiktir."],
 "Temel kısımlar hücre zarı, sitoplazma ve çekirdektir; üç altın eder. Besin üretmek için kloroplast, biçimi korumak için hücre duvarı gerekir; toplam beş altın olur. Koful isteğe bağlıdır, enerji dışarıdan geldiği için mitokondri de alınmaz.")
Q("gorus_degerlendirme","uzun şıklı","KG2","orta","Bir sınıfta \"Fil, fareden büyüktür; öyleyse fil ile farenin deri hücreleri arasındaki en önemli fark nedir?\" sorusu tartışılıyor. Öğretmen, canlı büyüdükçe hücrelerin sayısının arttığını hatırlatıyor.\n\n**Tartışmada hangi görüş öğretmenin bilgisine ve hücre yapısına uygundur?**",
 ["Fildeki hücre sayısı daha çoktur; iki hayvanın hücrelerinde aynı temel kısımlar bulunur.","Fildeki hücre sayısı aynıdır; ama filin hücrelerinde büyük olduğu için hücre duvarı bulunur.","Fildeki hücre sayısı daha azdır; çünkü filin her hücresi bir fare kadar büyüktür.","Fildeki hücre sayısı daha çoktur; bu yüzden hücrelerinin çekirdeğe ihtiyacı yoktur."],
 ["Büyük canlının duvara ihtiyaç duyduğunu sanır; hayvan hücresinde duvar bulunmaz.","Büyüklüğü hücrelerin dev olmasına bağlar; öğretmen hücre sayısının arttığını söylemiştir.","Sayının artmasını doğru bilir; ancak çekirdek iki hayvanın deri hücresinde de vardır."],
 "Öğretmenin bilgisine göre fili büyük yapan, hücre sayısının çok olmasıdır. Fil de fare de hayvandır; deri hücrelerinde hücre zarı, sitoplazma ve çekirdek bulunur. Canlının büyük olması hücreye duvar kazandırmaz.")
Q("olumsuz_kok","bağlam","KG10","kolay","Bir yayınevi, \"Hayvan Hücresi\" başlıklı kart serisini basmadan önce son kontrolü yapıyor. Kartlardan biri bu seriye uymuyor.\n\n**Hangi kart hayvan hücresi serisinde yer <u>almamalıdır</u>?**",
 ["\"Güneş ışığıyla besin üretirim.\"","\"Hücreye enerji sağlarım.\"","\"Hücreye giren maddeleri denetlerim.\"","\"Hücrenin yaşamını yönetirim.\""],
 ["Kart mitokondriyi anlatır; mitokondri hayvan hücresinde bulunan bir organeldir.","Kart hücre zarını anlatır; hayvan hücresinin en dışında hücre zarı vardır.","Kart çekirdeği anlatır; hayvan hücresini de çekirdek yönetir."],
 "Işıkla besin üreten yapı kloroplasttır ve hayvan hücresinde bulunmaz. Enerji sağlayan mitokondri, geçişi denetleyen hücre zarı ve yöneten çekirdek ise hayvan hücresinde vardır. Seriye uymayan kart kloroplast kartıdır.")
Q("neden_sonuc","bağlam","KG17","kolay","Nine torununa, \"Ağaçların iskeleti yok ama gövdeleri dimdik duruyor.\" diyor. Torunu bu durumu okulda öğrendiği hücre bilgisiyle açıklıyor.\n\n**Torunun açıklamasında hangi yapı yer almalıdır?**",
 ["Hücrelere destek veren hücre duvarı","Hücrelere enerji sağlayan mitokondri","Hücreleri yöneten çekirdek","Hücreleri dolduran sitoplazma"],
 ["Enerji üretimi hücrenin çalışmasını sağlar; sertlik ve destek vermez.","Çekirdek yaşamsal olayları yönetir; ağaca sertlik kazandıran bir örtü değildir.","Sitoplazma jöle gibi yumuşaktır; gövdeyi dik tutacak desteği veremez."],
 "Bitki hücrelerinin en dışında sert hücre duvarı bulunur. Yan yana dizilen duvarlı hücreler gövdeye destek verir. Mitokondri, çekirdek ve sitoplazma hayvan hücrelerinde de vardır ama böyle bir destek sağlamaz.")
Q("kanit_secme","bağlam","KG9","zor","Bir gümrük görevlisi, küçük bir pakette ne olduğu belirsiz bir toz buluyor. Uzman, tozun bitkiden mi hayvandan mı geldiğini anlamak için mikroskopla tek bir özelliğe bakabilecek.\n\n**Uzman hangi soruyu sorarsa aldığı cevap ne olursa olsun kaynağa karar verebilir?**",
 ["Hücrelerde hücre duvarı var mı?","Hücrelerde kloroplast var mı?","Hücrelerde çekirdek var mı?","Hücrelerde koful var mı?"],
 ["\"Yok\" cevabı kesin değildir; kök gibi bitki bölümlerinde de kloroplast bulunmaz.","Çekirdek bitki ve hayvan hücrelerinde ortaktır; cevap iki kaynağı ayırmaz.","Koful iki hücre türünde de bulunabilir; varlığı tek başına karar verdirmez."],
 "Hücre duvarı varsa örnek bitkiden, yoksa hayvandan gelmiştir; iki cevap da karar verdirir. Kloroplast varsa bitkidir ama yoksa karar verilemez, çünkü kök hücrelerinde de kloroplast yoktur. Çekirdek ve koful ise iki hücrede de bulunabilir.")
Q("olumsuz_kok","bağlam","KG1","kolay","**Hangi yapı çifti hem bitki hem hayvan hücresinde ortak olarak <u>bulunmaz</u>?**",
 ["Kloroplast ve hücre duvarı","Çekirdek ve sitoplazma","Hücre zarı ve mitokondri","Sitoplazma ve hücre zarı"],
 ["Çekirdek ve sitoplazma hücrenin temel kısımlarıdır; iki hücrede de bulunur.","Zar ve mitokondri iki hücrede de vardır; yalnız bitkiye özgü değildir.","İki yapı da temel kısımdır; zarın içini sitoplazma doldurur."],
 "Kloroplast ve hücre duvarı yalnız bitki hücresinde görülür; hayvan hücresinde ikisi de yoktur. Hücre zarı, sitoplazma ve çekirdek hücrenin temel kısımlarıdır. Mitokondri de iki hücrede ortak olan bir organeldir.",baglam=False)
Q("tanima","bağlam","KG7","kolay","**\"İçi sıvı doludur, organeller içinde yüzer, zarla çekirdek arasını doldurur.\" cümlesi hücrenin hangi kısmını anlatır?**",
 ["Sitoplazmayı","Kofulu","Hücre duvarını","Çekirdeği"],
 ["Koful da sıvı içerir ama kendisi sitoplazmanın içindeki bir organeldir.","Duvar serttir ve hücrenin dışındadır; organeller onun içinde yüzmez.","Çekirdek tarifte sınır olarak anılmıştır; hücreyi yöneten kısımdır."],
 "Hücre zarı ile çekirdek arasını dolduran akıcı kısım sitoplazmadır. Mitokondri, koful gibi organeller sitoplazmanın içinde bulunur. Koful sıvı taşısa da organelleri içinde barındırmaz.",baglam=False)
Q("genelleme","bağlam","KG14","kolay","**Kelebek, serçe, köpek ve insanın hücreleri için ortak olarak ne söylenebilir?**",
 ["Hücre zarı ile çevrilidir ve duvarları yoktur.","Kloroplast taşır ve besin üretirler.","Hücre duvarı ile çevrilidir ve köşelidir.","Bir tane çok büyük kofulları vardır."],
 ["Hayvanların besin ürettiğini sanır; hayvan hücrelerinde kloroplast bulunmaz.","Bitki hücresinin özelliklerini söyler; sayılan canlıların hepsi hayvandır.","Büyük kofulu hayvana verir; hayvan hücresinde kofullar küçük olur."],
 "Sayılan dört canlı da hayvan hücresine sahiptir. Hayvan hücresinin en dışında ince ve esnek hücre zarı bulunur, hücre duvarı bulunmaz. Kloroplast, köşeli biçim ve büyük koful bitki hücresinin özellikleridir.",baglam=False)
Q("surec_siralama","bağlam","KG17","kolay","**Yeşil bitki hücresinde besinin üretilip enerjiye dönüştürülmesinde görev alan organeller hangi sırayla çalışır?**",
 ["Önce kloroplast, sonra mitokondri","Önce mitokondri, sonra kloroplast","Önce koful, sonra kloroplast","Önce sentrozom, sonra mitokondri"],
 ["Sırayı ters kurar; mitokondrinin kullanacağı besin önce üretilmelidir.","Depolama yapan kofulu üretici sanır; enerji üreten mitokondriyi de atlar.","Sentrozomun besin üretmediğini bilmez; besini kloroplast üretir."],
 "Önce kloroplastta ışık yardımıyla besin üretilir. Sonra bu besin mitokondride kullanılarak enerji elde edilir. Bu yüzden yeşil bitki hücresinde iki organel de gereklidir; biri ötekinin yerini tutmaz.",baglam=False)
Q("deney_tasarimi","bağlam","KG11","zor","Bir öğrenci, \"Işık, yaprak hücrelerindeki kloroplast sayısını etkiler mi?\" sorusunu araştıracak. Elinde aynı türden, aynı yaşta iki fide var.\n\n**Öğrencinin fidelere nasıl davranması uygundur?**",
 ["Birini ışıkta, birini karanlıkta tutmalı; ikisine eşit su vermelidir.","İkisini de ışıkta tutmalı; birine az, birine çok su vermelidir.","Birini ışıkta bol suyla, birini karanlıkta susuz tutmalıdır.","İkisini de karanlıkta tutmalı; ikisine eşit su vermelidir."],
 ["Suyun etkisini araştırmış olur; ışık iki fidede de aynı kalmıştır.","Işıkla birlikte suyu da değiştirir; farkın nedeni anlaşılamaz.","İki fidenin koşulları tamamen aynıdır; ışığın etkisini gösterecek bir fark kalmaz."],
 "Araştırılan etken ışıktır; yalnız ışık farklı olmalıdır. Su, bitkinin türü ve yaşı aynı tutulur. Birkaç gün sonra iki fidenin yaprak hücrelerindeki kloroplastlar mikroskopla sayılıp karşılaştırılır.")
Q("karar_verme","uzun şıklı","KG6","zor","Bir yazılımcı, hücre fotoğraflarını ayıran bir program yapıyor. Programın kuralı şudur: \"Hücre köşeli görünüyorsa bitkidir.\" Program, birbirine sıkıştığı için köşeli görünen bir hayvan hücresine yanlışlıkla \"bitki\" diyor.\n\n**Hatanın hem bu fotoğrafta hem soğan zarında yinelenmemesi için kural nasıl değiştirilmelidir?**",
 ["\"Hücrenin en dışında hücre duvarı varsa bitkidir.\"","\"Hücrenin içinde kloroplast varsa bitkidir, yoksa hayvandır.\"","\"Hücrenin içinde çekirdek varsa bitkidir, yoksa hayvandır.\"","\"Hücre yuvarlak görünüyorsa bitkidir, köşeliyse hayvandır.\""],
 ["Hayvan hücresini doğru ayırır; ancak kloroplastı olmayan soğan zarına \"hayvan\" der.","Çekirdeği ayırt edici sanır; çekirdek iki hücrede de vardır, program hepsine bitki der.","Eski kuralı ters çevirir; köşeli soğan hücresi bu kez hayvan diye ayrılır."],
 "Hatanın kaynağı, biçimin tek başına ölçüt olmasıdır. Ayırt edici yapı hücre duvarıdır: sıkışmış hayvan hücresinde duvar yoktur, soğan zarında vardır. Kloroplast ölçütü soğanda işe yaramaz, çünkü soğan zarında kloroplast bulunmaz.")
# ================= OYSS
CIZ["P33"]=tab(["Örnek","Hücre biçimi","Yeşil yapı","En dıştaki yapı"],[["1. tüp","Köşeli","Var","Sert duvar"],["2. tüp","Yuvarlağımsı","Yok","İnce zar"],["3. tüp","Köşeli","Yok","Sert duvar"]],(5.4,2.0))
CIZ["P34"]=sut(["Kalp kası","Bacak kası","Deri","Yağ dokusu"],[35,20,6,2],"Mitokondrinin hücrede\nkapladığı yer (%)",gen=(5.2,2.9))
def o6(ax):
    bos(ax,(0,13),(-.2,5)); bit(ax,6.5,2.4,5.4,3.6)
    def e(t,p,q): ax.annotate(t,p,q,fontsize=10,ha="center",va="center",zorder=8,arrowprops=dict(arrowstyle="-",lw=1.2,color="#b71c1c")); ax.plot(*p,"o",ms=4,c="#b71c1c",zorder=9)
    e("hücre duvarı",(3.73,3.9),(1.5,4.3)); e("koful",(4.83,3.05),(1.5,3.05)); e("mitokondri",(4.72,1.97),(1.5,1.4)); e("çekirdek",(7.0,2.4),(11.6,2.4)); e("kloroplast",(8.12,3.84),(11.6,4.1))
CIZ["P35"]=(o6,(5.8,2.4))
CIZ["P36"]=cizg([0,2,4,6,8],[[50,51,50,52,51],[50,41,30,18,8]],["Işıkta duran fide","Karanlıkta duran fide"],"Gün","Yaprak hücresindeki kloroplast",yt=[0,10,20,30,40,50,60,70],gen=(5.3,3.1))
CIZ["P37"]=grid(["Hücreyi\nyönetir.","Bitkiye yeşil\nrengini verir.","Enerji\nüretir.","Hücrenin dışına\nsert destek verir.","Madde geçişini\ndenetler.","Organellerin içinde\nbulunduğu kısımdır."],gen=(5.6,2.3),W=4.3)
def o14(ax):
    bos(ax,(0,12),(0,6)); bit(ax,6.6,2.6,8,4,kl=False,koful=False,mt=False,s=1.3); oz(ax,"m",4.6,1.6,1.2)
    t=np.linspace(-.3,6.3,24); xs=6.6+np.where(np.arange(24)%2==0,.25,-.25); ax.add_patch(Polygon(list(zip(xs,t))+[(12,6.3),(12,-.3)],fc="white",ec="#555",lw=1.2,zorder=7)); yazi(ax,9.3,2.9,"yırtılıp kaybolan\nbölüm",10,zorder=8,color="#555")
CIZ["P38"]=(o14,(5,2.6))
GEM["P39"]=("One wide textbook illustration with two complete cells side by side, drawn as soft 3D cut-aways seen from above at an angle. Left: box-shaped cell with thick green outer wall, one huge central blue sac, one purple nucleus pushed to the corner, many green oval bodies, a few orange bean-shaped bodies. Right: rounded cell with thin membrane, purple nucleus in the middle, several tiny blue sacs, a few orange bean-shaped bodies, two tiny crossed rods near the nucleus. Markers with leader lines: star on the huge blue sac of the left cell, triangle on a tiny blue sac of the right cell, circle on an orange body in the left cell, square on an orange body in the right cell.",["1. hücre","2. hücre"])
GEM["P40"]=("A single imaginary alien cell on a dark space background, clearly fantastic: hexagonal shape with a thick stiff violet outer wall, a thin film just inside it, pink gel filling, exactly two round nuclei, exactly six orange bean-shaped mitochondria, several tiny blue sacs, and absolutely no green bodies and no large sac. Soft glow, no creature, no spaceship.",[])
GEM["P41"]=("A recycling corner of a classroom with exactly these clean items neatly spaced on a low shelf, front view: a square cardboard cake box, a transparent plastic bag, a jar of clear hair gel, a purple ping-pong ball, a big blue balloon, a handful of tiny blue beads, a string of green beans, five orange peanuts in shells. No finished model, no people.",[])
GEM["P42"]=("Macro nature scene: a green aphid insect sitting on the edge of a fresh rose leaf with visible veins; two thin leader lines go from the insect and from the leaf to two empty round magnifier circles at the top; a star next to the circle connected to the insect, a triangle next to the circle connected to the leaf. The circles are completely empty white, no cells drawn.",[])
GEM["P43"]=("Two panels in a classroom. Left panel: a tall straight tower made by stacking twelve water balloons, each fitted inside its own stiff small carton box, the tower stands upright. Right panel: twelve identical water balloons without boxes lie in a low spread-out squashed heap on the floor, some flattened. Same balloons, same floor, no people.",["1. dizilim","2. dizilim"])
A("gözlem kaydı","orta","Bir doğa merkezinde üç tüpe dut yaprağı, dut kökü ve ipek böceği örneği konmuştur. Tüplerin etiketleri düşünce görevli, hücrelere mikroskopla bakıp gördüklerini yazmıştır.\n\n**Tüplerdeki örnekleri gözlem kaydından yararlanarak bulunuz.**",
 [("**Her tüpte hangi örneğin bulunduğunu yazınız.**","1. tüp: dut yaprağı; 2. tüp: ipek böceği; 3. tüp: dut kökü.",3,"Doğru eşleştirilen her tüp 1 puandır."),
  ("**1. ve 3. tüpü ayırırken kullandığınız ölçütü nedeniyle açıklayınız.**","Yeşil yapı, yani kloroplast. İkisi de bitkidir ama kök toprak altındadır, ışık almaz ve kloroplast taşımaz.",3,"Kloroplastı yazıp kökün ışık almadığını belirtmeyen cevap 2 puan; \"biri yeşil\" diyen cevap 1 puan alır.")],"P33","Hücrelerin özellikleri yalnız gözlem kaydındadır.")
A("çizim karşılaştırma","orta","Bir sergide iki hücrenin üç boyutlu çizimi yan yana duruyor. Hücrelerin adları yazılmamış, bazı yapılar işaretlenmiştir.\n\n**Çizimlerdeki hücreleri karşılaştırınız.**",
 [("**Yıldız ve üçgenin gösterdiği yapının adını ve görevini yazınız.**","Koful; su, besin ve atık maddeleri depolar.",2,"Yalnız adı ya da yalnız görevi doğru yazan cevap 1 puan alır."),
  ("**Bu yapının iki hücredeki farkını büyüklük ve sayı yönünden açıklayınız.**","1. hücrede (bitki) bir tane ve çok büyüktür; 2. hücrede (hayvan) küçük ve birden çoktur.",2,"Yalnız büyüklüğü ya da yalnız sayıyı karşılaştıran cevap 1 puan alır."),
  ("**Daire ve karenin gösterdiği yapının iki hücrede de bulunmasının nedenini yazınız.**","Yapı mitokondridir. Bitki de hayvan da yaşamak için enerjiye ihtiyaç duyar.",2,"\"Mitokondri\" yazıp enerjiden söz etmeyen cevap 1 puan alır.")],"P39","İşaretli yapıların büyüklük ve sayısı yalnız çizimdedir.")
A("grafik yorumlama","orta","Bir araştırma ekibi, insan vücudunun dört bölümünden aldığı hücrelerde mitokondrilerin kapladığı yeri ölçmüştür.\n\n**Ölçüm sonuçlarını hücrelerin görevleriyle ilişkilendiriniz.**",
 [("**Enerji ihtiyacı en fazla olan hücreyi grafikteki değeri kullanarak belirleyiniz.**","Kalp kası hücresi; mitokondriler hücrenin %35'ini kaplar.",2,"Kalp kasını yazıp değeri kullanmayan cevap 1 puan alır."),
  ("**Kalp kası ile yağ dokusu arasındaki farkın nedenini açıklayınız.**","Kalp hiç durmadan çalışır ve çok enerji harcar; yağ dokusunun işi daha az enerji ister. Mitokondri enerji ürettiği için kalpte çok yer kaplar.",3,"Kalbin çok çalıştığını yazıp mitokondrinin enerji ürettiğini belirtmeyen cevap 2 puan; yalnız sayıları karşılaştıran cevap 1 puan alır.")],"P34","Değerler yalnız grafiktedir.")
A("iki karşıt görüş","orta","Teneffüste iki öğrenci tartışıyor.\nSarp: \"Ayçiçeği besinini kendi üretiyor. Mitokondriye ihtiyacı yok.\"\nElçin: \"Ayçiçeğinin her hücresinde mitokondri olmalı, ama her hücresinde kloroplast olması gerekmez.\"\n\n**Öğrencilerin görüşlerini organellerin görevlerine göre değerlendiriniz.**",
 [("**Sarp'ın görüşünün doğru olup olmadığını gerekçesiyle belirtiniz.**","Doğru değildir. Kloroplast besin üretir, ama bu besinden enerji elde eden organel mitokondridir.",2,"\"Doğru değildir\" deyip iki organelin görevini ayırmayan cevap 1 puan alır."),
  ("**Elçin'in ikinci cümlesini destekleyen bir ayçiçeği bölümünü nedeniyle yazınız.**","Kök. Toprak altında ışık almaz, hücrelerinde kloroplast bulunmaz.",2,"\"Kök\" yazıp ışık almadığını belirtmeyen cevap 1 puan alır.")])
A("hayali model inceleme","zor","Bir çizgi roman yazarı, uzak bir gezegendeki canlının hücresini tasarlıyor. Yazar bu hücrenin hem Dünya'daki bitki hücresine hem hayvan hücresine benzemesini istiyor.\n\n**Tasarlanan hücreyi Dünya'daki hücrelerle karşılaştırınız.**",
 [("**Hücrenin yalnız bitki hücresine benzeyen bir özelliğini ve hayvan hücresine benzeyen bir özelliğini yazınız.**","Bitkiye: en dışında sert hücre duvarı vardır. Hayvana: kofulları küçüktür (kloroplastının olmaması da kabul edilir).",2,"İki benzerlikten yalnız birini doğru yazan cevap 1 puan alır."),
  ("**Bu canlının kendi besinini üretip üretemeyeceğini kanıt göstererek tahmin ediniz.**","Üretemez; hücresinde kloroplast görülmemektedir.",2,"\"Üretemez\" yazıp kloroplastı anmayan cevap 1 puan alır."),
  ("**Yazar canlının besin üretmesini isterse çizimde yapılacak değişikliği yazınız.**","Hücrenin içine yeşil kloroplastlar eklenmelidir.",1,"Bu alt soruda kısmi puan yoktur.")],"P40","Hücrenin yapıları yalnız çizimdedir.")
A("hatalı öğrenci ürünü","kolay","Beşinci sınıf öğrencisi, bitki hücresi çizip yapıların adlarını yazmıştır. Öğretmeni, iki adın birbiriyle yer değiştirdiğini fark eder.\n\n**Öğrencinin çizimini düzeltiniz.**",
 [("**Yer değiştirmiş iki adı belirleyerek her birinin görevini yazınız.**","Koful ile çekirdek yer değiştirmiştir. Koful su ve atık depolar, çekirdek hücreyi yönetir.",4,"İki adı bulan 2 puan alır; doğru yazılan her görev 1 puan ekler."),
  ("**Çizimde bitki hücresine özgü olup adı yazılmış iki yapıyı belirtiniz.**","Hücre duvarı ve kloroplast.",2,"İki yapıdan yalnız birini yazan cevap 1 puan alır.")],"P35","Öğrencinin yazdığı adlar yalnız çizimdedir.")
A("model tasarlama","zor","Bir sınıf, geri dönüşüm köşesindeki malzemelerle iki maket yapacak: biri bitki, biri hayvan hücresi. Sert kutudan yalnız bir tane vardır.\n\n**Maketler için malzemeleri kullanarak bir plan hazırlayınız.**",
 [("**Yalnız bitki hücresi maketinde kullanılacak üç malzemeyi, gösterdikleri yapılarla birlikte yazınız.**","Karton kutu: hücre duvarı; yeşil fasulyeler: kloroplast; büyük mavi balon: büyük koful.",3,"Doğru yapıyla birlikte yazılan her malzeme 1 puandır."),
  ("**Hayvan hücresi maketini nasıl yapacağınızı en az dört malzeme kullanarak açıklayınız.**","Poşet (zar) jöleyle (sitoplazma) doldurulur; içine mor top (çekirdek), küçük mavi boncuklar (küçük kofullar) ve fıstıklar (mitokondri) konur.",4,"Doğru yapıyı gösteren her malzeme 1 puandır; kutu ya da yeşil fasulye eklenirse 1 puan düşülür.")],"P41","Kullanılabilecek malzemeler yalnız görseldedir.")
A("grafikten tahmin","zor","Aynı türden iki fideden biri pencere önüne, biri kapalı dolaba konuyor; ikisi de düzenli sulanıyor. İki günde bir yaprak hücrelerindeki kloroplastlar sayılıyor.\n\n**Işığın fidelere etkisini grafikle inceleyiniz.**",
 [("**Dolaptaki fidede 8 günde kaç kloroplast azaldığını hesaplayınız.**","50 − 8 = 42 azalmıştır.",1,"Bu alt soruda kısmi puan yoktur."),
  ("**Dolaptaki fidenin yaprak renginin nasıl değişeceğini nedeniyle tahmin ediniz.**","Yeşil rengi solar, sararır; yaprağa yeşil rengi veren kloroplastlar azalmıştır.",2,"Rengin solacağını yazıp kloroplastla ilişkisini kurmayan cevap 1 puan alır."),
  ("**Dolaptaki fidenin besin üretiminin neden zorlaştığını açıklayınız.**","Besin, ışık yardımıyla kloroplastta üretilir. Işık yoktur, kloroplast sayısı da azalmıştır.",2,"Yalnız ışığı ya da yalnız kloroplast azalmasını yazan cevap 1 puan alır.")],"P36","Kloroplast sayıları yalnız grafiktedir.")
A("tahmin ve çizim","orta","Bir gül bahçesinde aynı karede iki canlı görülüyor. İkisi de yeşil renklidir ve ikisinden de hücre örneği alınacaktır.\n\n**İşaretli iki büyüteçte görülecek hücreleri tahmin ediniz.**",
 [("**Yıldız ve üçgen işaretli büyüteçlere birer hücre çiziniz.**","Yıldız: yuvarlağımsı, duvarsız, zar, sitoplazma ve çekirdeği olan hücre. Üçgen: köşeli, duvarlı, çekirdekli ve kloroplastlı hücre.",4,"Her çizimde doğru en dış yapı 1, doğru iç yapılar 1 puandır."),
  ("**\"Böcek de yeşil olduğu için hücrelerinde kloroplast vardır.\" görüşünün doğru olup olmadığını nedeniyle belirtiniz.**","Doğru değildir. Böcek hayvandır; hayvan hücresinde kloroplast bulunmaz. Rengi başka bir maddeden gelir.",2,"\"Doğru değildir\" deyip hayvan hücresi özelliğini yazmayan cevap 1 puan alır.")],"P42","Hangi büyütecin hangi canlıya ait olduğu yalnız görseldedir.")
A("rapor denetleme","zor","Bir öğrencinin mikroskop raporu: \"Kurbağa derisine baktım. Hücrelerin en dışında ince bir zar gördüm. Ortalarında koyu bir çekirdek vardı. Hücrelerin sert duvarı biçimlerini koruyordu. Aralarda yeşil kloroplastlar gördüm.\"\n\n**Raporu hayvan hücresi bilgilerinize göre denetleyiniz.**",
 [("**Rapordaki iki yanlış gözlemi yazarak nedenini açıklayınız.**","Sert duvar ve kloroplast. Kurbağa hayvandır; hayvan hücresinde hücre duvarı ve kloroplast bulunmaz.",3,"İki yanlışı bulan 2 puan, nedeni yazan 1 puan alır; yalnız bir yanlış bulan cevap 1 puan alır."),
  ("**Raporda sözü edilmeyen, hayvan hücresinde bulunan bir yapıyı göreviyle birlikte yazınız.**","Mitokondri, enerji üretir. (Sitoplazma ya da koful da göreviyle yazılırsa kabul edilir.)",2,"Yalnız yapının adını yazan cevap 1 puan alır.")])
A("sınıflandırma","kolay","Bir öğretmen, üzerlerinde görev yazan altı kartı üç kutuya ayırtıyor: \"yalnız bitki\", \"yalnız hayvan\" ve \"ortak\".\n\n**Kartları bulunduğu hücrelere göre ayırınız.**",
 [("**\"Yalnız bitki\" kutusuna konacak kartların numaralarını ve anlattığı yapıları yazınız.**","2: kloroplast, 4: hücre duvarı.",2,"Kartlardan birini yapısıyla doğru yazan ya da yalnız iki numarayı yazan cevap 1 puan alır."),
  ("**\"Ortak\" kutusuna konacak dört kartın hangi yapıları anlattığını yazınız.**","1: çekirdek, 3: mitokondri, 5: hücre zarı, 6: sitoplazma.",4,"Doğru adlandırılan her kart 1 puandır."),
  ("**\"Yalnız hayvan\" kutusu için bir organel adı yazınız.**","Sentrozom.",1,"Bu alt soruda kısmi puan yoktur.")],"P37","Görevler ve numaraları yalnız kartlardadır.")
A("model yorumlama","orta","Bir öğrenci on iki su balonunu iki farklı biçimde diziyor ve bitkilerin iskeleti olmadan nasıl dik durduğunu anlatmaya çalışıyor.\n\n**Dizilimleri bitki ve hayvan hücreleriyle ilişkilendiriniz.**",
 [("**Hangi dizilimin bitki hücrelerini gösterdiğini nedeniyle belirleyiniz.**","1. dizilim; balonların çevresindeki sert kutular hücre duvarını gösterir.",2,"1. dizilimi yazıp kutunun hücre duvarı olduğunu belirtmeyen cevap 1 puan alır."),
  ("**Modelin, ağacın dik durmasını nasıl açıkladığını yazınız.**","Kutular balonların biçimini korur ve üst üste durmalarını sağlar. Hücre duvarları da hücrelere destek vererek gövdeyi dik tutar.",3,"Modelde kutuların kuleyi tuttuğunu yazıp hücre duvarıyla bağ kurmayan cevap 1 puan; bağı kurup desteği anmayan cevap 2 puan alır.")],"P43","İki dizilimin nasıl durduğu yalnız görseldedir.")
A("araştırma planlama","zor","Bir öğrenci pazarda hem kocaman hem minicik kuru soğanlar görüyor ve \"Büyük soğanın hücreleri de mi büyüktür, yoksa hücre sayısı mı çoktur?\" diye merak ediyor.\n\n**Öğrencinin merakını giderecek bir araştırma planlayınız.**",
 [("**Mikroskop kullanılan araştırmanın adımlarını yazınız.**","Büyük ve küçük soğandan ince zar alınır. Su damlasına konup camla kapatılır. İkisi de aynı büyütmeyle incelenir. Görüş alanındaki hücrelerin büyüklüğü karşılaştırılır.",3,"Örnek alma, hazırlayıp mikroskopla bakma ve hücreleri karşılaştırma adımlarının her biri 1 puandır."),
  ("**Araştırmada aynı tutulması gereken bir koşulu nedeniyle yazınız.**","Büyütme aynı olmalıdır; farklı büyütmede aynı hücre bile büyük ya da küçük görünür. (Soğanın türü ya da zarın alındığı kat da nedeniyle kabul edilir.)",2,"Koşulu yazıp nedenini belirtmeyen cevap 1 puan alır.")])
A("eksik kanıt","zor","Eski bir okul defterinden çıkan hücre çiziminin yarısı yırtılmıştır. Çizimin altındaki yazı da okunmamaktadır.\n\n**Çizimin kalan bölümündeki kanıtları kullanarak hücreyi tanıyınız.**",
 [("**Hücrenin bitkiye mi hayvana mı ait olduğunu çizimdeki kanıtla belirleyiniz.**","Bitkiye aittir; en dışında, zarın dışında kalın bir hücre duvarı vardır ve hücre köşelidir.",3,"Bitki yazıp yalnız \"köşeli\" diyen cevap 2 puan; kanıtsız \"bitki\" yazan cevap 1 puan alır."),
  ("**\"Bu hücrede kesinlikle kloroplast yoktu.\" sonucuna varılıp varılamayacağını nedeniyle açıklayınız.**","Varılamaz. Kalan bölümde kloroplast görülmüyor ama yırtılan bölümde bulunabilir.",2,"\"Varılamaz\" yazıp yırtılan bölümü gerekçe göstermeyen cevap 1 puan alır.")],"P38","Kalan bölümdeki yapılar yalnız çizimdedir.")
A("varsayım tartışma","orta","Bir bilim kurgu filminde insanların deri hücrelerine kloroplast yerleştiriliyor. Kahraman, \"Artık hiç yemek yememe gerek yok.\" diyor. Film, güneş görmeyen bir yer altı kentinde geçiyor.\n\n**Kahramanın sözünü hücre bilgisiyle değerlendiriniz.**",
 [("**Kloroplastın deri hücresine kazandıracağı yeteneği yazınız.**","Işık yardımıyla besin üretme yeteneği.",1,"Bu alt soruda kısmi puan yoktur."),
  ("**Kahramanın yer altında bu yeteneği kullanıp kullanamayacağını nedeniyle açıklayınız.**","Kullanamaz; kloroplast besin üretmek için ışığa ihtiyaç duyar, kentte güneş ışığı yoktur.",2,"\"Kullanamaz\" yazıp ışıktan söz etmeyen cevap 1 puan alır."),
  ("**Kloroplast eklenen hücrenin bitki hücresine dönüşüp dönüşmediğini bir kanıtla belirtiniz.**","Dönüşmez; hücre duvarı yoktur (büyük kofulunun olmaması da kabul edilir).",2,"\"Dönüşmez\" yazıp kanıt göstermeyen cevap 1 puan alır.")])
