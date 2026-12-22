KOD="FB.5.2.3"; AD="Kütle ve ağırlık kavramlarını karşılaştırabilme"
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../_arac")); from ciz import *
import matplotlib.pyplot as plt
CIZ={}; GEM={}; T=[]; O=[]
MV,SR,YS,KR,GR="#2f6db5","#e0a100","#3a8f5a","#b9543f","#8a8a8a"
def t(tip,kalip,kurgu,z,k,s,cel,coz,g=None,islev=None,sira=False,baglam=True):
    i=cel.index(None); q=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k,s=s,cel=cel,coz=coz)
    if sira or i: q["sira"]=True; q["dogru"]=s[i]
    if g: q["g"]=g; q["islev"]=islev
    if not baglam: q["baglam"]=False
    T.append(q)
def o(tip,z,k,p,g=None):
    q=dict(tip=tip,z=z,k=k,p=p)
    if g: q["g"]=g
    O.append(q)
def tab(baslik,satir,gen=(5.6,2.2),olcek=1.7,fs=10,sol=False):
    def f(ax):
        ax.axis("off"); tb=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center")
        tb.auto_set_font_size(False); tb.set_fontsize(fs); tb.auto_set_column_width(list(range(len(baslik)))); tb.scale(1,olcek)
        for (i,j),c in tb.get_celld().items():
            c.set_edgecolor("#7a8aa0")
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
            elif sol and j==len(baslik)-1: c.set_text_props(ha="left")
    return (f,gen)
def sade(ax): ax.spines[["top","right"]].set_visible(False)
def vir(v): return f"{v:g}".replace(".",",")
Poly=matplotlib.patches.Polygon; Kutu=matplotlib.patches.FancyBboxPatch
# ---- kodla çizilen görseller
def _ter(ax,x,y,sol,sag,eg=0,g=1.75):
    """x,y: tepe noktası; sol/sag: [(yazı, genişlik, renk)]; eg>0 sol kefe aşağı"""
    dy=.32*eg; ax.plot([x,x],[y,y-2.5],c="k",lw=3); ax.add_patch(Rectangle((x-.7,y-2.65),1.4,.18,fc="#666",ec="k")); ax.plot([x-g,x+g],[y-dy,y+dy],c="k",lw=3); ax.add_patch(Circle((x,y),.09,fc="w",ec="k",zorder=5))
    for sx,sy,L in ((x-g,y-dy,sol),(x+g,y+dy,sag)):
        ky=sy-1.75; ax.plot([sx-.8,sx,sx+.8],[ky,sy,ky],c="k",lw=1); ax.plot([sx-1.1,sx+1.1],[ky,ky],c="k",lw=3.5)
        top=sum(w for _,w,_ in L); cx=sx-top/2
        for yz,w,r in L: ax.add_patch(Rectangle((cx+.03,ky+.05),w-.06,.62,fc=r,ec="k",zorder=4)); ax.text(cx+w/2,ky+.36,yz,ha="center",va="center",fontsize=9,zorder=6); cx+=w
CM="#f2d9a0"; MT="#d3d8de"
def _c2(ax):
    bos(ax,(-.2,18.2),(-.4,3.5)); ax.set_aspect("auto")
    for x,s,e,ad in ((3,[("1 kg",1.1,MT)],1,"1. deneme"),(9,[("1 kg",1.1,MT),("500 g",1.4,MT)],1,"2. deneme"),(15,[("2 kg",1.3,MT)],-1,"3. deneme")):
        _ter(ax,x,3,[("kavun",1.5,CM)],s,e); ax.text(x,-.2,ad,ha="center",fontsize=10,weight="bold")
CIZ["P02"]=(_c2,(6,2.2))
def _c3(ax):
    bos(ax,(0,9),(0,4.6)); ax.set_aspect("auto")
    M=["Birimi newtondur.","Eşit kollu\nteraziyle ölçülür.","Bir kuvvettir.","Dünya'da ve\nAy'da aynıdır.","Dinamometreyle\nölçülür.","Madde miktarıdır."]
    for i,m in enumerate(M):
        x,y=(i%3)*3,2.3*(1-i//3); ax.add_patch(Rectangle((x+.05,y+.05),2.9,2.2,fc="#f4f8f0",ec="#4b6b3c")); ax.text(x+.4,y+1.85,str(i+1),fontsize=12,weight="bold",color="#4b6b3c",ha="center",va="center"); ax.text(x+1.5,y+.95,m,ha="center",va="center",fontsize=10)
CIZ["P03"]=(_c3,(5.8,2.5))
def _c5(ax):
    x=np.arange(0,7); ax.plot(x,10*x,"-o",c=MV); ax.plot(x,10*x/6,"--s",c=KR); ax.text(6.15,60,"K",fontsize=13,weight="bold",va="center"); ax.text(6.15,10,"L",fontsize=13,weight="bold",va="center")
    ax.set_xlim(0,6.7); ax.set_ylim(0,66); ax.grid(alpha=.35); sade(ax); ax.set_xlabel("Kütle (kg)",fontsize=10); ax.set_ylabel("Ağırlık (N)",fontsize=10)
CIZ["P05"]=(_c5,(5,3.2))
def _c6(ax):
    bos(ax,(-1.7,4.6),(-1.4,1.4)); ax.add_patch(Circle((0,0),1.15,fc="#cfe3f5",ec="#1f4f7f",lw=1.5)); ax.plot([-1.15,1.15],[0,0],"--",c="#1f4f7f",lw=1.2)
    a=np.radians(40)
    for px,py,ty,ad,v in ((0,1.15,1.15,"Kutup bölgesi","983 N"),(1.15*np.cos(a),1.15*np.sin(a),.62,"Ankara","980 N"),(1.15,0,0,"Ekvator","978 N")):
        ax.add_patch(Circle((px,py),.06,fc=KR,ec="k",zorder=5)); ax.plot([px,1.75],[py,ty],c=GR,lw=1); ax.text(1.85,ty,f"{ad}: {v}",fontsize=11,va="center")
    ax.text(-.25,-.55,"Dünya",ha="center",fontsize=10.5)
CIZ["P06"]=(_c6,(5.6,2.6))
def _c8(ax):
    x=np.arange(3); d,a=[60,24,36],[10,4,6]; ax.bar(x-.19,d,.36,color="#9cc3e6",ec="k",label="Dünya'da"); ax.bar(x+.19,a,.36,color="#e6e6e6",ec="k",hatch="///",label="Ay'da")
    for i in range(3): ax.text(i-.19,d[i]+1,d[i],ha="center",fontsize=10); ax.text(i+.19,a[i]+1,a[i],ha="center",fontsize=10)
    ax.set_xticks(x,["Matkap","Fotoğraf makinesi","Kürek"],fontsize=10); ax.set_ylim(0,72); ax.set_ylabel("Ağırlık (N)",fontsize=10); ax.legend(fontsize=9.5,frameon=False); sade(ax)
CIZ["P08"]=(_c8,(5.2,3))
def _c9(ax):
    bos(ax,(0,12),(0,3)); ax.set_aspect("auto")
    for i,(a,b) in enumerate((("Pirinç","2 kg"),("Kitap","5 N"),("Peynir","400 g"),("Çekiç","12 N"))):
        x=i*3; ax.add_patch(Kutu((x+.25,.3),2.5,2.3,boxstyle="round,pad=0.08",fc="#fffbea",ec="#8a6d1c")); ax.add_patch(Circle((x+1.5,2.35),.13,fc="w",ec="#8a6d1c")); ax.text(x+1.5,1.65,a,ha="center",va="center",fontsize=10.5); ax.text(x+1.5,.85,b,ha="center",va="center",fontsize=14,weight="bold")
CIZ["P09"]=(_c9,(5.8,1.5))
def _c11(ax):
    bos(ax,(0,11),(-.5,3.5)); ax.set_aspect("auto")
    _ter(ax,2.7,3,[("X",.7,CM)],[("Y",.7,"#bcd9c0"),("Y",.7,"#bcd9c0")],0); _ter(ax,8.3,3,[("Y",.7,"#bcd9c0")],[("Z",.7,"#e3bcbc")],1)
    ax.text(2.7,-.3,"1. ölçüm",ha="center",fontsize=10,weight="bold"); ax.text(8.3,-.3,"2. ölçüm",ha="center",fontsize=10,weight="bold")
CIZ["P11"]=(_c11,(5.2,2.4))
def _c12(ax):
    bos(ax,(0,20),(-1.6,6.2)); ax.set_aspect("auto")
    for i,(ad,v) in enumerate((("K",(4,2,4,2)),("L",(4,4,4,.7)),("M",(4,.7,4,4)),("N",(2,2,2,4)))):
        x=i*5+.4; ax.plot([x,x,x+4.2],[5,0,0],c="k",lw=1.2); ax.text(x+2.1,5.5,ad,ha="center",fontsize=13,weight="bold")
        for j,h in enumerate(v): ax.add_patch(Rectangle((x+.25+j*.85+(.35 if j>1 else 0),0),.75,h,fc="#9cc3e6" if j%2==0 else "#eee",ec="k",hatch=None if j%2==0 else "///"))
        ax.text(x+1.05,-.6,"kütle",ha="center",fontsize=9.5); ax.text(x+3.15,-.6,"ağırlık",ha="center",fontsize=9.5)
    ax.add_patch(Rectangle((5,-1.55),.6,.45,fc="#9cc3e6",ec="k")); ax.text(5.8,-1.35,"Dünya'da",fontsize=9.5,va="center"); ax.add_patch(Rectangle((10.8,-1.55),.6,.45,fc="#eee",ec="k",hatch="///")); ax.text(11.6,-1.35,"Ay'da",fontsize=9.5,va="center")
CIZ["P12"]=(_c12,(5.9,2.6))
def _c14(ax):
    bos(ax,(-1.7,6.1),(-1.7,1.9))
    for x,ad,yer in ((0,"K cismi","Dünya'da ölçüldü"),(4.4,"L cismi","Ay'da ölçüldü")):
        ax.add_patch(Circle((x,0),1.2,fc="w",ec="k",lw=2))
        for n in range(0,21,1):
            t=np.radians(225-n*13.5); r=1.0 if n%4==0 else 1.08; ax.plot([r*np.cos(t)+x,1.18*np.cos(t)+x],[r*np.sin(t),1.18*np.sin(t)],c="k",lw=1)
            if n%4==0: ax.text(x+.8*np.cos(t),.8*np.sin(t),str(n),ha="center",va="center",fontsize=9.5)
        t=np.radians(225-12*13.5); ax.plot([x,x+.62*np.cos(t)],[0,.62*np.sin(t)],c=KR,lw=2.5); ax.add_patch(Circle((x,0),.07,fc="k")); ax.text(x,-.55,"N",ha="center",fontsize=11,weight="bold"); ax.text(x,1.45,ad,ha="center",fontsize=11,weight="bold"); ax.text(x,-1.55,yer,ha="center",fontsize=10)
CIZ["P14"]=(_c14,(5.2,2.6))
def _c15(ax):
    bos(ax,(0,14),(0,6.4)); ax.set_aspect("auto")
    for x,c in ((5,"#cfe0f3"),(9,"#f6dcc6")): ax.add_patch(matplotlib.patches.Ellipse((x,2.9),8.6,5.4,fc=c,ec="k",alpha=.55))
    ax.text(3.6,6,"KÜTLE",ha="center",fontsize=11,weight="bold"); ax.text(10.4,6,"AĞIRLIK",ha="center",fontsize=11,weight="bold")
    for x,y,s in ((2.7,3.9,"I. Birimi\nkilogramdır."),(2.7,1.9,"II. Bir\nkuvvettir."),(7,4,"III. Ölçülebilir."),(7,1.9,"IV. Sayı ve birimle\nbelirtilir."),(11.4,2.9,"V. Bulunulan yere\ngöre değişebilir.")): ax.text(x,y,s,ha="center",va="center",fontsize=9.5)
CIZ["P15"]=(_c15,(5.9,2.8))
def _c17(ax):
    bos(ax,(0,14),(0,7)); ax.set_aspect("auto")
    def k(x,y,s,w=2.8,c="#fff"): ax.add_patch(Kutu((x-w/2,y-.5),w,1,boxstyle="round,pad=0.06",fc=c,ec="#444")); ax.text(x,y,s,ha="center",va="center",fontsize=10)
    k(7,6.2,"cismin özellikleri",4.4,"#e5e0f2"); k(3.3,3.9,"madde miktarı"); k(10.7,3.9,"1",1.4,"#fdeec2"); k(1.8,.8,"2",1.4,"#fdeec2"); k(5.2,.8,"gram"); k(9,.8,"dinamometre",3); k(12.5,.8,"3",1.4,"#fdeec2")
    for a,b,s in (((6,5.6),(3.6,4.5),""),((8,5.6),(10.4,4.5),""),((2.8,3.3),(1.9,1.4),"ölçme\naracı"),((3.9,3.3),(5,1.4),"birimi"),((10.2,3.3),(9.2,1.4),"ölçme\naracı"),((11.2,3.3),(12.3,1.4),"birimi")):
        ok(ax,a,b); m=((a[0]+b[0])/2,(a[1]+b[1])/2); ax.text(m[0]+(-.95 if b[0]<a[0] else .95),m[1]+.05,s,ha="center",va="center",fontsize=9)
CIZ["P17"]=(_c17,(5.9,3.2))
CIZ["P18"]=tab(["Eşya","Kütle\n(Dünya)","Kütle\n(Ay)","Ağırlık\n(Dünya)","Ağırlık\n(Ay)"],[["Tornavida","300 g","300 g","3 N","0,5 N"],["Termos","600 g","600 g","6 N","1 N"],["Defter","1200 g","200 g","12 N","2 N"],["Kamera","1800 g","1800 g","18 N","3 N"]],gen=(5.4,2.7),olcek=2)
def _c20(ax):
    ax.bar([1,2,3],[30,180,180],color=["#d9d9d9"]*3,ec="k",width=.55)
    for x,v in ((1,30),(2,180),(3,180)): ax.text(x,v+4,f"{v} N",ha="center",fontsize=10.5)
    ax.set_xticks([1,2,3],["1. ölçüm","2. ölçüm","3. ölçüm"],fontsize=10); ax.set_ylim(0,215); ax.set_ylabel("Kayanın ağırlığı (N)",fontsize=10); sade(ax)
CIZ["P20"]=(_c20,(4.6,2.8))
def _c22(ax):
    ax.barh([2,1,0],[60,80,95],color="#b7d3b0",ec="k",height=.55); ax.set_yticks([2,1,0],["K çantası","L çantası","M çantası"],fontsize=10.5); ax.set_xlim(0,112); ax.set_xticks(range(0,101,20))
    for y,v in ((2,60),(1,80),(0,95)): ax.text(v+2,y,f"{v} N",va="center",fontsize=10.5)
    ax.set_xlabel("Dinamometrede okunan değer (N)",fontsize=10); sade(ax)
CIZ["P22"]=(_c22,(5,2.4))
def _c24(ax):
    bos(ax,(0,12),(-.3,7)); ax.set_aspect("auto"); ax.add_patch(Poly([(0,0),(2,0),(4,1.4),(5.2,2.6),(6.6,3.2),(8.6,5.8),(9.4,4.6),(12,0)],fc="#d8ccb8",ec="#6b5b43",lw=1.5)); ax.add_patch(Rectangle((0,-.3),12,.3,fc="#8fb7d8"))
    for x,y,s,dx in ((2,0,"0 m: 980,0 N",-.3),(5.2,2.6,"2000 m: 979,4 N",-2.9),(8.6,5.8,"4000 m: 978,8 N",-3.2)):
        ax.add_patch(Circle((x,y),.14,fc=KR,ec="k",zorder=5)); ax.text(x+dx,y+.75,s,ha="center",fontsize=10.5)
CIZ["P24"]=(_c24,(5.6,2.8))
def _c26(ax):
    bos(ax,(0,16),(0,17.6)); ax.set_aspect("auto")
    for i in range(0,14): ax.plot([.3,15.7],[i+.5]*2,c="#d5dfe8",lw=.8)
    def yay(x,n,ad,yer):
        t0=15.5; y0=13.5; ys=np.linspace(t0,y0-n,60*(n+2)); xs=x+.32*np.sin(np.linspace(0,2*np.pi*8,len(ys))); ax.plot(xs,ys,c="#444",lw=1.5); ax.plot([x-.6,x+.6],[t0]*2,c="k",lw=3); ax.text(x,16.2,yer,ha="center",fontsize=10)
        if ad: ax.add_patch(Rectangle((x-.55,y0-n-1),1.1,1,fc=CM,ec="k")); ax.text(x,y0-n-.5,ad,ha="center",va="center",fontsize=10.5)
    ax.plot([.3,15.7],[13.5]*2,c=KR,lw=1.5,ls="--"); yay(1.7,0,"","Boş yay"); yay(4.9,6,"P","Dünya'da"); yay(7.9,1,"P","Ay'da"); yay(10.9,2,"R","Ay'da"); ax.text(13.9,16.2,"Dünya'da",ha="center",fontsize=10); ax.text(13.9,8.5,"R henüz\nölçülmedi",ha="center",va="center",fontsize=10,color="#444"); ax.plot([13.3,14.5],[15.5]*2,c="k",lw=3)
CIZ["P26"]=(_c26,(5.4,3.4))
CIZ["P28"]=tab(["Öğrenci","Ölçülecek özellik","Seçtiği araç","Yazdığı sonuç"],[["Alp","karpuzun kütlesi","dinamometre","4 kg"],["Beste","karpuzun ağırlığı","dinamometre","40 N"],["Cihan","karpuzun ağırlığı","eşit kollu terazi","40 N"],["Derya","karpuzun kütlesi","eşit kollu terazi","4 N"]],gen=(5.8,2.2))
def _c30(ax):
    bos(ax,(0,12),(0,5.4)); ax.set_aspect("auto")
    for x,ad,L in ((.2,"İnci",["Kütle (Dünya): 30 kg","Ağırlık (Dünya): 300 N","Kütle (Ay): 30 kg","Ağırlık (Ay): 50 N"]),(6.2,"Kaya",["Kütle (Dünya): 36 kg","Ağırlık (Dünya): 360 N","Kütle (Ay): ...","Ağırlık (Ay): ..."])):
        ax.add_patch(Kutu((x+.1,.2),5.3,4.9,boxstyle="round,pad=0.08",fc="#1d2b44",ec="k")); ax.text(x+2.75,4.55,ad,ha="center",va="center",fontsize=12,weight="bold",color="w")
        for i,s in enumerate(L): ax.text(x+.4,3.6-i*.95,s,fontsize=10,color="#ffe9a8" if i>1 else "w",va="center")
CIZ["P30"]=(_c30,(5.8,2.4))
# OYSS
CIZ["P33"]=tab(["Cisim","Kütle","Ağırlık"],[["Limon","100 g","1 N"],["Bardak","250 g","2,5 N"],["Sözlük","500 g","5 N"],["Kavanoz","1000 g","10 N"]],gen=(4.4,2.2))
CIZ["P35"]=tab(["Ölçüm yeri","Kütle","Ağırlık"],[["Ekvator","50 kg","489 N"],["Ankara","50 kg","490 N"],["Kutup bölgesi","50 kg","491,5 N"],["Ay","50 kg","81 N"]],gen=(4.8,2.2))
def _c36(ax):
    bos(ax,(0,14),(0,7.4)); ax.set_aspect("auto")
    for x in (3.7,7.0): ax.add_patch(matplotlib.patches.Ellipse((x+.4,2.6),6.6,4.9,fc="none",ec="k",lw=1.6))
    ax.text(2.4,5.5,"Yalnız kütle",ha="center",fontsize=10); ax.text(8.9,5.5,"Yalnız ağırlık",ha="center",fontsize=10); ax.text(5.75,6.2,"Ortak",ha="center",fontsize=10); ax.plot([5.75,5.75],[6,4.2],c=GR,lw=1)
    for i,s in enumerate(["1 Ölçülebilir.","2 Birimi newtondur.","3 Madde miktarıdır.","4 Yere göre değişir."]): ax.text(11,4.4-i*1.05,s,fontsize=9.5,va="center")
CIZ["P36"]=(_c36,(6,2.9))
CIZ["P38"]=tab(["Cümle","Doğru / Yanlış"],[["1. Eşit kollu terazi kütleyi ölçer.","Doğru"],["2. Ay'da cismin madde miktarı azalır.","Doğru"],["3. Ağırlık, yer çekimi kuvvetiyle ilgilidir.","Doğru"],["4. Aynı yerde kütlesi büyük olanın ağırlığı da büyüktür.","Yanlış"]],gen=(5.9,2.2))
CIZ["P39"]=tab(["Deneme","Sağ kefeye konan kütleler","Terazinin durumu"],[["1","200 g","oyuncak kefesi aşağıda"],["2","200 g + 100 g","oyuncak kefesi yukarıda"],["3","200 g + 50 g","denge"]],gen=(5.8,1.9))
def _c41(ax):
    ax.plot([0,2,4,6],[0,20,40,60],"-o",c=MV,label="Dünya"); ax.set_xlim(0,6.4); ax.set_ylim(0,66); ax.set_xticks(range(0,7)); ax.grid(alpha=.35); sade(ax); ax.set_xlabel("Numunenin kütlesi (kg)",fontsize=10); ax.set_ylabel("Dünya'daki ağırlığı (N)",fontsize=10)
CIZ["P41"]=(_c41,(4.8,3))
# ---- Gemini istemleri
GEM["P01"]=("""A two-by-two grid with thin grey dividers showing four measuring instruments, one per cell, each large and centred on a plain white background. Top left: a classic equal-arm balance with two empty pans hanging at the same height. Top right: a school spring dynamometer in a transparent tube, with a coil spring inside, a ring on top and a hook at the bottom, hanging vertically. Bottom left: a transparent measuring cylinder standing on a table, half filled with blue water. Bottom right: a rolled-up yellow tailor's measuring tape. In the upper corner of each cell there is one small solid blue shape: STAR top left, TRIANGLE top right, CIRCLE bottom left, SQUARE bottom right. The scale lines are plain, no numbers, no letters, no text, no people.""",[])
GEM["P04"]=("""Two panels side by side. In both panels the same grey stone with a white stripe hangs from an identical coil spring, and the spring hangs from an identical wooden stand of the same height. Neutral light-grey background in both panels, nothing that shows the place. Panel 1: the spring is stretched only slightly, about one sixth of the stretch in panel 2, the stone is high. Panel 2: the spring is stretched very much, its coils far apart, the stone is low, close to the base of the stand. The stone has exactly the same size and shape in both. No planets, no sky, no text, no numbers, no arrows, no people.""",["1","2"])
GEM["P07"]=("""One equal-arm balance in front view, perfectly horizontal beam, both pans at exactly the same height. On the left pan lies a round smooth ball of blue modelling clay. On the right pan lies the same amount of blue modelling clay, rolled out into a long thin coiled snake shape that covers most of the pan and looks much bigger. Next to the balance, on the table, a wooden rolling pin. No text, no numbers, no arrows, no hands, no weights.""",[])
GEM["P10"]=("""One equal-arm balance in front view with a perfectly horizontal beam, both pans at the same height. On the left pan sits a very large fluffy heap of white cotton, higher than the balance arm and overflowing the pan. On the right pan sits one small dark shiny iron cube, about as big as a walnut. The size difference is striking, but the balance is exactly level. No text, no numbers, no arrows, no hands, no other objects.""",[])
GEM["P13"]=("""One playground seesaw in a park on a sunny day, side view, the support exactly in the middle of the plank. Two children sit at the very ends, at equal distances from the support, feet not touching the ground. The child on the left, wearing a red T-shirt, is DOWN; the child on the right, wearing a yellow T-shirt, is UP. Trees and grass in the background. No adults, no text, no numbers, no arrows.""",[])
GEM["P16"]=("""Two panels side by side. The same astronaut in the same white spacesuit with the same backpack has just jumped straight up from standing. Panel 1: a training hall on Earth with a concrete floor and a window showing trees; the soles of the boots are only slightly above the floor, about the height of a brick. Panel 2: the grey cratered surface of the Moon, black sky; the soles of the boots are far above the ground, about six times higher than in panel 1. In both panels a pale horizontal dashed line marks the level of the soles. No text, no numbers, no arrows, no flags, no logos.""",["Dünya","Ay"])
GEM["P19"]=("""Two panels side by side on a white laboratory background. In each panel an identical coil spring hangs from an identical bar at the same height. Panel 1: a very large block of white polystyrene foam, as big as a microwave oven, hangs on the spring; the spring is stretched only a little. Panel 2: a small solid steel ball, as big as a tangerine, hangs on the spring; the spring is stretched about four times as much, coils far apart. No text, no numbers, no arrows, no hands.""",["K","L"])
GEM["P21"]=("""Two panels side by side, front view, each with an equal-arm balance that is exactly level. Panel 1: on the left pan one small wooden toy train; on the right pan exactly three identical glass marbles. Panel 2: on the left pan one rubber duck, visibly bigger than the train; on the right pan exactly two marbles identical to those in panel 1. The marbles are clearly separated so that they can be counted. No text, no numbers, no arrows, no hands.""",["Tren","Ördek"])
GEM["P23"]=("""A round drawing of the Earth seen from space, blue oceans and green continents, filling the centre. Four tiny children in different clothes stand on its surface at four places: top, right side, bottom, left side; each child's feet touch the surface and the head points outward. Each child holds a string with a small metal ball hanging from it. Children at the top, right and bottom: the string points exactly toward the centre of the Earth. The child on the left side: the string does NOT point to the centre; it points toward the bottom edge of the picture, parallel to the surface. Next to the children one small solid shape each: STAR top, TRIANGLE right, CIRCLE bottom, SQUARE left. No text, no numbers, no arrows, no stars, no Moon.""",[])
GEM["P25"]=("""Two panels side by side. In both panels the same equal-arm balance with a level beam: on the left pan a brown leather boot, on the right pan the same two brass weights, one large and one small. Panel 1: the balance stands on a wooden school desk in front of a window with trees. Panel 2: the balance stands on a flat metal box on the grey cratered Moon surface under a black sky, inside a transparent dome. The beam is exactly horizontal in both panels. No people, no text, no numbers, no arrows.""",["Dünya","Ay"])
GEM["P27"]=("""Two panels side by side with the same equal-arm balance, front view. Panel 1: both pans are empty, but a lump of pink chewing gum is stuck underneath the LEFT pan; the beam is tilted, the left pan is clearly lower than the right pan. Panel 2: the gum is still stuck under the left pan; on the left pan lies a wedge of yellow cheese, on the right pan stand two brass weights; now the beam is perfectly horizontal. No text, no numbers, no arrows, no hands.""",["1","2"])
GEM["P29"]=("""Two panels side by side in a fish market, plain tiled background. Panel 1: a silver sea bream lies on the left pan of an equal-arm balance and one brass weight stands on the right pan; the beam is level. Panel 2: the same silver sea bream hangs by a cord from the hook of a round-bodied spring dynamometer whose coil spring is visible and stretched. No people, no text, no numbers, no arrows.""",["1","2"])
GEM["P31"]=("""Three panels side by side, front view. In each panel an identical transparent plastic bottle with a green cap hangs from an identical coil spring on an identical bar. Panel 1: the bottle is empty, the spring is almost unstretched. Panel 2: the bottle is half full of water, the spring is clearly stretched. Panel 3: the bottle is completely full of water, the spring is stretched twice as much as in panel 2. The three bottles hang at three clearly different heights. No text, no numbers, no arrows, no hands.""",["1","2","3"])
GEM["P32"]=("""Two panels side by side showing the same strong adult person and the same large barbell with two thick black discs on each side. Panel 1: a gym on Earth; the person, in sports clothes, bends and pulls the bar with both hands, but the barbell stays on the floor. Panel 2: the grey Moon surface under a black sky; the person, now in a white spacesuit, holds the same barbell above the head with both arms. Barbell size and number of discs are identical. Correct number of arms and fingers. No text, no numbers, no arrows, no flags.""",["Dünya","Ay"])
GEM["P34"]=("""One classroom scene. A boy in a green sweater measures a pineapple in a wrong way: a spring dynamometer lies FLAT on the table, its hook is not attached to anything, the spring inside is unstretched, and the pineapple simply lies on top of the dynamometer's body. Next to it stands an unused equal-arm balance with a small set of brass weights in a wooden box. The boy looks at the dynamometer and holds a pencil and an empty notebook. No text, no numbers, no arrows.""",[])
GEM["P37"]=("""A workbench inside a transparent dome on the Moon, black sky and grey craters outside, no people. On the bench, clearly separated, each exactly once: an equal-arm balance with empty level pans, an open wooden box with five brass weights of different sizes, a spring dynamometer with a hook, a loop of string, and one rough dark Moon rock as big as a fist. No text, no numbers, no arrows, no flags.""",[])
GEM["P40"]=("""Two panels side by side, front view, plain background. In each panel two identical coil springs hang from the same bar. Panel 1 on Earth, with a small green hill and a tree in the lower corner: a net bag with three oranges hangs on the left spring, which is stretched a lot; one single orange hangs on the right spring, stretched only one third as much. Panel 2 on the Moon, with small craters in the lower corner: the same two springs hang from the bar but nothing hangs on them; the net bag with three oranges and the single orange lie on the ground below. No text, no numbers, no arrows, no hands.""",["Dünya","Ay"])
GEM["P42"]=("""A child's coloured-pencil poster divided into two halves. Left half: a green Earth landscape with an equal-arm balance; a teapot on the left pan, three identical metal blocks on the right pan, the beam level. Right half: a grey Moon landscape with the same balance, the same teapot on the left pan and the same three metal blocks on the right pan, but the beam is tilted: the teapot side is clearly UP and the metal blocks side is DOWN. Drawn in the simple style of a ten-year-old, but every object is easy to recognise. No text, no numbers, no arrows.""",["Dünya'da","Ay'da"])
# ---- TEST
t("özellik belirleme","görselli","KG12","kolay","""Fen dersliğindeki dolapta dört ölçme aracı bulunuyor. Pelin, bir vazonun ağırlığını ölçmek için bu araçlardan birini alacaktır.

**Pelin hangi şekille işaretlenmiş aracı almalıdır?**""",
["Yıldız","Üçgen","Daire","Kare"],["Yıldız eşit kollu teraziyi gösterir; bu araç kütleyi ölçer.",None,"Daire dereceli silindiri gösterir; bu araçla sıvının hacmi ölçülür.","Kare mezurayı gösterir; bu araçla uzunluk ölçülür."],
"Ağırlık bir kuvvettir ve dinamometreyle ölçülür. Üçgenle işaretlenen araç, içinde yay ve ucunda kanca bulunan dinamometredir. Eşit kollu terazi kütleyi ölçtüğü için vazonun ağırlığını vermez.","P01","Öğrenci hangi şeklin hangi aracı gösterdiğini yalnız görselden alır.",sira=True)
t("veri yorumlama","görselli","KG13","orta","""Manav çırağı Salih, bir kavunun kütlesini eşit kollu teraziyle bulmaya çalışıyor. Sağ kefeye sırayla farklı kütleler koyuyor ama teraziyi dengeye getiremiyor.

**Salih'in üç denemesine göre kavunun kütlesi hangisi olabilir?**""",
["900 g","1400 g","1700 g","2100 g"],["1. denemede kavun kefesi 1 kg'dan aşağıdadır; kavun 1000 g'dan fazladır.","2. denemede kavun kefesi 1500 g karşısında da aşağıdadır; 1500 g'dan az olamaz.",None,"3. denemede 2 kg'lık kefe aşağıdadır; kavun 2000 g'dan az olmalıdır."],
"Aşağıda kalan kefedeki kütle daha büyüktür. 2. denemeye göre kavun 1 kg + 500 g = 1500 g'dan fazladır. 3. denemeye göre 2000 g'dan azdır. İki değerin arasında yalnız 1700 g vardır.","P02","Öğrenci her denemede hangi kefenin aşağıda olduğunu yalnız çizimden görür.",sira=True)
t("özellik belirleme","görselli","KG8","kolay","""Sınıfta altı kutulu bir bilgi panosu hazırlanıyor. Nöbetçi öğrenci, ağırlıkla ilgili kutuları sarıya boyayacak, öteki kutulara dokunmayacaktır.

**Hangi numaralı kutular sarıya boyanmalıdır?**""",
["1, 3 ve 5","1, 2 ve 6","2, 4 ve 6","3, 4 ve 5"],[None,"1 ağırlıkla ilgilidir ama eşit kollu terazi ve madde miktarı kütleyle ilgilidir.","Bu üç kutunun hepsi kütlenin özelliğidir; iki kavram yer değiştirmiştir.","4 numaralı kutu kütleyi anlatır; ağırlık Dünya'da ve Ay'da aynı değildir."],
"Ağırlık bir kuvvettir (3), birimi newtondur (1) ve dinamometreyle ölçülür (5). 2, 4 ve 6 numaralı kutular kütlenin özellikleridir: eşit kollu teraziyle ölçülür, Dünya'da ve Ay'da aynıdır, madde miktarıdır.","P03","Öğrenci kutulardaki özellikleri ve numaraları yalnız panodan okur.")
t("deney yorumlama","görselli","KG3","kolay","""Bir belgeselde aynı taş, özdeş yaylara bir kez Dünya'da, bir kez Ay'da asılıyor. Ancak görüntülerde ölçümün nerede yapıldığı yazmıyor.

**Yayların durumuna göre hangi görüntü Ay'da çekilmiştir ve bunun nedeni nedir?**""",
["1; taşın ağırlığı Ay'da daha küçük olduğu için","2; taşın ağırlığı Ay'da daha büyük olduğu için","1; taşın kütlesi Ay'da daha küçük olduğu için","2; taşın kütlesi Ay'da daha büyük olduğu için"],[None,"Ay'da ağırlık azalır; çok uzayan yay Dünya'daki ölçümü gösterir.","Görüntü doğrudur ama kütle değişmez; yayın az uzamasının nedeni ağırlığın azalmasıdır.","Kütle bulunulan yere göre değişmez; ayrıca yay Ay'da daha az uzar."],
"Yayı uzatan taşın ağırlığıdır. Ay'da ağırlık Dünya'dakinden küçük olduğu için yay daha az uzar. 1. görüntüde yay az uzamıştır; bu görüntü Ay'dadır. Taş aynı olduğundan madde miktarı, yani kütlesi iki yerde de aynıdır.","P04","Öğrenci hangi yayın az uzadığını yalnız görselden görür.")
t("veri yorumlama","grafikli","KG7","orta","""Bir uzay müzesinde ziyaretçiler, cisimlerin kütlesiyle ağırlığı arasındaki ilişkiyi gösteren bir grafik inceliyor. Çizgilerden biri Dünya, öteki Ay için hazırlanmıştır; ama yerlerin adı yazılmamıştır.

**Grafiğe göre aşağıdakilerden hangisi doğrudur?**""",
["L Ay'dır; aynı kütlede ağırlık daha küçüktür.","K Ay'dır; aynı kütlede ağırlık daha büyüktür.","L Ay'dır; cisimlerin kütlesi L'de daha küçüktür.","K Dünya'dır; kütle arttıkça ağırlık azalmaktadır."],[None,"Ay'da ağırlık Dünya'dakinden küçüktür; üstteki çizgi Ay olamaz.","İki çizgide de aynı kütleler vardır; farklı olan kütle değil ağırlıktır.","K Dünya'dır ama çizgi yükselmektedir; kütle artınca ağırlık da artar."],
"Aynı kütleye bakılır: 6 kg için K'de ağırlık 60 N, L'de 10 N'dur. Ay'da ağırlık daha küçük olduğundan L Ay'ı gösterir. İki çizgide de kütle arttıkça ağırlık artar.","P05","Öğrenci aynı kütledeki iki ağırlığı yalnız grafikten okur.")
t("deney yorumlama","görselli","KG2","orta","""Kütlesi 100 kg olan bir metal blok, Dünya'nın üç ayrı yerine götürülüp ağırlığı ölçülüyor. Blok yolculukta hiç zarar görmüyor.

**Ölçüm sonuçlarından hangisi çıkarılır?**""",
["Blokun ağırlığı Dünya'da bulunduğu yere göre az da olsa değişir.","Blokun kütlesi kutup bölgesinde artmış, ekvatorda azalmıştır.","Blokun ağırlığı Dünya'nın her yerinde birbirine eşittir.","Blokun ağırlığı ekvatordan kutba gidildikçe azalmıştır."],[None,"Blok aynıdır ve madde kaybetmemiştir; kütlesi üç yerde de 100 kg'dır.","Üç yerde 978, 980 ve 983 N ölçülmüştür; değerler eşit değildir.","Ekvatorda 978 N, kutup bölgesinde 983 N ölçülmüştür; ağırlık azalmamış, artmıştır."],
"Şekilde ağırlık ekvatorda 978 N, Ankara'da 980 N, kutup bölgesinde 983 N'dur. Aynı blokun ağırlığı Dünya'daki konuma göre küçük farklar gösterir. Blokta madde eksilmediği için kütlesi değişmemiştir.","P06","Öğrenci üç yerdeki ağırlık değerlerini yalnız çizimden okur.")
t("deney yorumlama","görselli","KG2","kolay","""Tülay iki özdeş mavi hamur topu alıyor. Birini olduğu gibi bırakıyor, ötekini yuvarlayıp uzatıyor. Sonra ikisini terazinin kefelerine koyuyor.

**Tülay'ın gözlemi hangi bilgiyi destekler?**""",
["Bir cismin şekli değişince kütlesi değişmez.","Bir cisim uzatılınca kütlesi artar.","Bir cisim top hâlindeyken kütlesi en büyüktür.","Bir cismin kütlesi kapladığı yüzeye bağlıdır."],[None,"Uzatılan hamur daha büyük görünse de kefesi aşağı inmemiştir.","Top hâlindeki hamurun kefesi ötekiyle aynı yüksekliktedir; daha büyük değildir.","Uzun hamur daha çok yer kaplar ama terazi dengededir."],
"Terazinin kolu yatay, kefeler aynı yüksekliktedir; iki hamurun kütlesi eşittir. Başta özdeş olan hamurlardan birinin yalnız şekli değişmiştir. Hamur eklenip çıkarılmadığı için madde miktarı aynı kalır.","P07","Öğrenci terazinin dengede olduğunu yalnız görselden görür.")
t("karşılaştırma","grafikli","KG1","orta","""Bir uzay ekibi, Ay'da kullanacağı üç eşyanın ağırlığını hem Dünya hem Ay için hesaplıyor.

**Grafiğe göre kütlesi en büyük olan eşya ile Ay'da en küçük kuvvetle taşınabilecek eşya sırasıyla hangisidir?**""",
["Matkap – fotoğraf makinesi","Matkap – kürek","Kürek – fotoğraf makinesi","Fotoğraf makinesi – matkap"],[None,"Kürek Ay'da 6 N'dur; fotoğraf makinesi 4 N ile daha hafiftir.","Kürek 36 N'dur; aynı yerde 60 N gelen matkabın kütlesi daha büyüktür.","İki özellik ters eşleştirilmiştir; matkap iki yerde de en ağır eşyadır."],
"Aynı yerde ağırlığı en büyük olan cismin kütlesi de en büyüktür. Dünya'da matkap 60 N ile en ağırdır; kütlesi en büyük olan odur. Ay'da en küçük ağırlık 4 N ile fotoğraf makinesinindir; en kolay o taşınır.","P08","Öğrenci eşyaların iki yerdeki ağırlığını yalnız grafikten okur.")
t("özellik belirleme","görselli","KG8","kolay","""Okul kermesinde görevli iki öğrenci, eşyaların etiketlerine ölçüm sonuçlarını yazıyor. Etiketlerin bir kısmında kütle, bir kısmında ağırlık bilgisi vardır.

**Hangi iki eşyanın etiketinde kütle yazmaktadır?**""",
["Pirinç ve peynir","Kitap ve çekiç","Pirinç ve çekiç","Kitap ve peynir"],[None,"5 N ve 12 N ağırlık bildirir; newton kuvvet birimidir.","2 kg kütledir ama 12 N ağırlıktır; büyük sayılar seçilmiştir.","400 g kütledir ama 5 N ağırlıktır; birimlere bakılmamıştır."],
"Kütlenin birimi gram ya da kilogram, ağırlığın birimi newtondur. Pirinç 2 kg ve peynir 400 g olarak yazılmıştır; bunlar kütledir. Kitapta 5 N, çekiçte 12 N yazar; bunlar ağırlıktır.","P09","Öğrenci eşyaların birimlerini yalnız etiketlerden okur.")
t("genelleme sınama","görselli","KG10","orta","""Bir öğrenci "Demir, pamuktan her zaman daha büyük kütlelidir." diyor. Öğretmen masadaki teraziyi gösterip bu cümleyi yeniden düşünmesini istiyor.

**Terazinin durumu öğrencinin cümlesi hakkında ne gösterir?**""",
["Cümle yanlıştır; yeterince pamuğun kütlesi demirinkine eşit olabilir.","Cümle doğrudur; demir küçük olsa da kefesi daha aşağıdadır.","Cümle yanlıştır; pamuk daha çok yer kapladığı için kütlesi büyüktür.","Cümle doğrudur; terazi yalnız cisimlerin büyüklüğünü karşılaştırır."],[None,"Terazinin kolu yataydır; demirin kefesi aşağıda değildir.","Kefeler dengededir; çok yer kaplamak kütlenin daha büyük olduğunu göstermez.","Eşit kollu terazi büyüklüğü değil kütleyi karşılaştırır; iki cismin büyüklüğü çok farklıdır."],
"Terazi dengede olduğuna göre büyük pamuk yığını ile küçük demir küpün kütleleri eşittir. Bu tek örnek \"her zaman\" diyen cümleyi çürütür. Kütle, cismin kapladığı yere değil madde miktarına bağlıdır.","P10","Öğrenci terazinin dengede olduğunu yalnız görselden görür.")
t("karşılaştırma","görselli","KG15","zor","""Kütleleri bilinmeyen X, Y ve Z cisimleri Dünya'da eşit kollu teraziyle karşılaştırılıyor. Aynı harfli cisimler özdeştir. Cisimler daha sonra Ay'a götürülüp dinamometreyle ölçülecektir.

**Cisimlerin Ay'daki ağırlıklarının büyükten küçüğe sıralanışı hangisidir?**""",
["X > Y > Z","Y > X > Z","Z > Y > X","Y > Z > X"],[None,"1. ölçümde bir X, iki Y'yi dengeler; X, Y'den büyüktür.","Ay'da sıralamanın tersine döndüğünü sanır; bütün ağırlıklar aynı oranda azalır.","Y'yi sağ kefede iki tane olduğu için en büyük sanır, X'i en sona koyar."],
"1. ölçümde bir X, iki Y'ye denktir; X'in kütlesi Y'den büyüktür. 2. ölçümde Y'nin kefesi aşağıdadır; Y, Z'den büyüktür. Kütleler Ay'da değişmez ve aynı yerde kütlesi büyük olanın ağırlığı da büyüktür: X > Y > Z.","P11","Öğrenci terazilerin durumunu ve cisim sayısını yalnız çizimden alır.")
t("veri yorumlama","grafikli","KG7","orta","""Bir belgesel ekibi, Dünya'dan Ay'a götürülen aynı kameranın kütle ve ağırlığındaki değişimi tek bir grafikle anlatacak. Ekip dört taslak hazırlıyor.

**Taslaklardan hangisi kullanılmalıdır?**""",
["K","L","M","N"],["K'de kütle de azalmıştır; oysa kütle Ay'da değişmez.",None,"M'de kütle azalmış, ağırlık aynı kalmıştır; iki kavram yer değiştirmiştir.","N'de ağırlık Ay'da artmıştır; Ay'da ağırlık daha küçüktür."],
"Doğru taslakta kütle sütunları eşit, Ay'daki ağırlık sütunu ise kısa olmalıdır. Bu iki koşulu yalnız L sağlar. K'de iki özellik de azalmış, M'de kavramlar karışmış, N'de ağırlık artmıştır.","P12","Öğrenci dört taslaktaki sütunların uzunluğunu yalnız görselden karşılaştırır.",sira=True)
t("varsayım","görselli","KG5","orta","""Parktaki tahterevallide iki çocuk desteğe eşit uzaklıkta oturuyor. Aynı tahterevallinin ve aynı çocukların uygun giysilerle Ay'da olduğunu düşünelim. Giysilerin kütleleri eşittir.

**Çocuklar aynı yerlere oturursa Ay'da ne gözlenir?**""",
["Kırmızı tişörtlü çocuk yine aşağıda kalır.","Sarı tişörtlü çocuk aşağıya iner.","Kütleler sıfırlandığı için tahterevalli dengede kalır.","Ağırlıklar eşitlendiği için tahterevalli dengede kalır."],[None,"Ay'da iki çocuğun da ağırlığı azalır; hangisinin ağır olduğu değişmez.","Kütle Ay'da değişmez; kütlenin sıfırlanması söz konusu değildir.","Ağırlıklar azalır ama eşitlenmez; kütlesi büyük olanın ağırlığı yine büyüktür."],
"Dünya'da kırmızı tişörtlü çocuk aşağıdadır; onun kütlesi ve ağırlığı daha büyüktür. Ay'da iki çocuğun ağırlığı da aynı oranda küçülür, kütleleri değişmez. Büyük olan yine büyük kaldığı için aynı taraf aşağıda durur.","P13","Öğrenci hangi çocuğun aşağıda olduğunu yalnız görselden görür.")
t("karşılaştırma","görselli","KG15","zor","""K cismi Dünya'da, L cismi Ay'da ibreli bir dinamometreye asılıyor. Ölçümü yapan ekip, iki cismin kütlesini karşılaştırmak istiyor.

**Dinamometrelerin gösterdiği değerlere göre hangisi doğrudur?**""",
["L'nin kütlesi K'ninkinden büyüktür.","K'nin kütlesi L'ninkinden büyüktür.","K ile L'nin kütleleri eşittir.","K'nin ağırlığı L'ninkinden büyüktür."],[None,"Dünya'da ağırlığın büyük olduğunu bilir ama buradan kütleyi ters yönde çıkarır.","Ağırlıkların eşitliğini kütlelerin eşitliği sayar; ölçüm yerlerinin farkını atlar.","İki dinamometre de 12 N göstermektedir; ölçülen ağırlıklar eşittir."],
"İki dinamometre de 12 N gösterir. Ay'da cisimler Dünya'dakinden daha hafiftir. L, Ay'da bile 12 N geldiğine göre Dünya'da 12 N'dan çok daha ağır olur; öyleyse L'nin madde miktarı K'ninkinden fazladır.","P14","Öğrenci iki ağırlığı ve ölçüm yerlerini yalnız çizimden okur.")
t("hata bulma","görselli","KG4","kolay","""Bir öğrenci grubu, kütle ile ağırlığın benzer ve farklı yönlerini gösteren bir çalışma kâğıdı hazırlıyor. Kesişen iki halkadan ortadaki bölüme iki kavramın ortak özellikleri yazılıyor.

**Halkalara yazılan özelliklerden hangisi yanlış bölümdedir?**""",
["I","II","III","V"],["Kilogram kütlenin birimidir; yalnız kütle bölümünde olması doğrudur.",None,"Kütle de ağırlık da ölçülebilir; ortak bölümde olması doğrudur.","Ağırlık bulunulan yere göre değişebilir, kütle değişmez; yeri doğrudur."],
"Kuvvet olan özellik ağırlıktır; kütle madde miktarıdır. II numaralı \"Bir kuvvettir.\" ifadesi kütle bölümüne yazılmıştır, ağırlık bölümünde olmalıdır. Ölçülebilmek ile sayı ve birimle belirtilmek ise iki kavramın ortak yönüdür.","P15","Öğrenci hangi ifadenin hangi bölüme yazıldığını yalnız çizimden görür.",sira=True)
t("neden-sonuç","görselli","KG17","kolay","""Bir astronot, görevden önce Dünya'daki salonda, görev sırasında da Ay'da olduğu yerde zıplıyor. İki zıplamada giysisi ve çantası aynıdır, kaslarıyla uyguladığı kuvvet de eşittir.

**Kesikli çizgilerin yüksekliği arasındaki farkın nedeni nedir?**""",
["Astronotun ağırlığı Ay'da daha küçüktür.","Astronotun kütlesi Ay'da daha küçüktür.","Astronotun kütlesi Ay'da daha büyüktür.","Astronotun ağırlığı Ay'da daha büyüktür."],[None,"Astronotun madde miktarı değişmez; kütlesi iki yerde de aynıdır.","Kütle yere göre değişmez; büyük kütle de daha yükseğe zıplamayı açıklamaz.","Ağırlık büyüseydi astronot aynı kuvvetle daha az yükselirdi."],
"Aynı astronot Ay'da daha yükseğe çıkmıştır. Ay, cisimleri Dünya'dan daha küçük bir kuvvetle çektiği için astronotun ağırlığı orada daha küçüktür. Giysi, çanta ve astronot aynı olduğundan kütle değişmemiştir.","P16","Öğrenci astronotun nerede daha çok yükseldiğini yalnız görselden görür.")
t("özellik belirleme","görselli","KG12","orta","""Öğrenciler ünite sonunda bir kavram haritası hazırlıyor. Haritadaki üç kutu, öteki kutulara ve okların üzerindeki sözcüklere bakılarak doldurulacaktır.

**Haritada 1, 2 ve 3 numaralı kutulara sırasıyla ne yazılmalıdır?**""",
["ağırlık – eşit kollu terazi – newton","ağırlık – newton – eşit kollu terazi","kütle – eşit kollu terazi – newton","kütle – dinamometre – kilogram"],[None,"2 numaralı oka \"ölçme aracı\", 3 numaralı oka \"birimi\" yazılmıştır; ikisi yer değiştirmiştir.","Madde miktarı zaten kütledir; dinamometreyle ölçülen 1 numara ağırlık olmalıdır.","Dinamometre kütleyi ölçmez; ayrıca 1 numaraya giden ok dinamometreye bağlanmıştır."],
"Madde miktarı kütledir; birimi gram, ölçme aracı eşit kollu terazidir (2). Öteki daldaki kavram dinamometreyle ölçülmektedir; bu ağırlıktır (1). Ağırlığın birimi newtondur (3).","P17","Öğrenci kutular arasındaki bağlantıları ve oklardaki sözcükleri yalnız haritadan okur.")
t("hata bulma","tablolu","KG18","orta","""Ay'a gönderilecek dört eşyanın bilgileri bir çizelgeye giriliyor. Kontrol görevlisi, eşyalardan birinin satırında bilimsel olarak olamayacak bir değer görüyor.

**Çizelgede hangi eşyanın satırı düzeltilmelidir?**""",
["Tornavida","Termos","Defter","Kamera"],["Tornavidanın kütlesi iki yerde de 300 g, ağırlığı Ay'da daha küçüktür; satır doğrudur.","Termosta kütle 600 g kalmış, ağırlık 6 N'dan 1 N'a inmiştir; satır doğrudur.",None,"Kameranın kütlesi iki yerde de 1800 g'dır; en büyük değerler hata göstermez."],
"Bir eşyanın kütlesi Dünya'da ve Ay'da aynı olmalıdır; yalnız ağırlığı azalır. Defterin kütlesi Dünya'da 1200 g, Ay'da 200 g yazılmıştır; kütle de ağırlık gibi azaltılmıştır. Doğrusu iki yerde de 1200 g'dır.","P18","Öğrenci eşyaların kütle ve ağırlık değerlerini yalnız çizelgeden okur.",sira=True)
t("genelleme sınama","görselli","KG10","kolay","""Kargo deposunda çalışan bir görevli "Büyük görünen cisim daha ağırdır." diyor. Arkadaşı özdeş yaylara iki cisim asarak bu düşünceyi sınıyor.

**Yapılan deneme görevliye ne gösterir?**""",
["Küçük olan L cismi, büyük olan K cisminden daha ağırdır.","Büyük olan K cismi, küçük olan L cisminden daha ağırdır.","Büyüklükleri farklı olsa da K ile L'nin ağırlıkları eşittir.","Cisimlerin büyüklüğü farklı olduğu için ağırlıkları karşılaştırılamaz."],[None,"K'nin yayı az uzamıştır; büyük görünmesi onu daha ağır yapmaz.","Yayların uzaması farklıdır; ağırlıklar eşit olsaydı yaylar eşit uzardı.","Yaylar özdeştir; uzamalarına bakılarak ağırlıklar karşılaştırılabilir."],
"Özdeş yaylardan çok uzayana asılan cisim daha ağırdır. L küçük bir bilye olmasına rağmen yayını, büyük köpük blok olan K'den daha çok uzatmıştır. Demek ki bir cismin ağırlığı görünüşündeki büyüklüğe bakılarak bilinemez.","P19","Öğrenci hangi yayın daha çok uzadığını yalnız görselden görür.")
t("veri yorumlama","grafikli","KG6","zor","""Bir araştırma ekibi, bir kaya örneğini üç farklı günde dinamometreyle ölçüyor. Kaya bu sürede bir kez Dünya ile Ay arasında taşınmış, hiç parça kaybetmemiştir. Ölçümlerin yapıldığı yerler rapora yazılmamıştır.

**Grafiğe göre aşağıdakilerden hangisi doğrudur?**""",
["Kaya 1. ölçümde Ay'dadır; kütlesi üç ölçümde de aynıdır.","Kaya 1. ölçümde Dünya'dadır; kütlesi üç ölçümde de aynıdır.","Kaya 2. ölçümde Dünya'dadır; kütlesi 1. ölçümden sonra artmıştır.","Kaya 3. ölçümde Ay'dadır; kütlesi 1. ölçümden sonra artmıştır."],[None,"Dünya'daki ağırlık Ay'dakinden büyüktür; 30 N'luk ölçüm Dünya'da yapılmış olamaz.","Yer doğrudur ama artan ağırlıktır; parça eklenmeyen kayanın kütlesi değişmez.","180 N'luk büyük değer Dünya'dadır; ayrıca kütle artmamıştır."],
"Aynı kayanın ağırlığı Ay'da küçük, Dünya'da büyüktür. 1. ölçümde 30 N, sonraki ikisinde 180 N okunmuştur; kaya önce Ay'dadır, sonra Dünya'ya getirilmiştir. Kaya parça kaybetmediği için kütlesi hep aynıdır.","P20","Öğrenci üç ölçümün ağırlık değerini yalnız grafikten okur.")
t("karşılaştırma","görselli","KG15","kolay","""Oyuncak tren ile oyuncak ördek, özdeş bilyeler kullanılarak eşit kollu teraziyle ölçülüyor. Sonra iki oyuncak Ay'da özdeş dinamometrelere asılacaktır.

**Terazilerin durumuna göre Ay'da hangi sonuç beklenir?**""",
["Trenin ağırlığı ördeğinkinden büyük çıkar.","Ördeğin ağırlığı treninkinden büyük çıkar.","Tren ile ördeğin ağırlıkları eşit çıkar.","İki dinamometre de hiçbir değer göstermez."],[None,"Ördek daha büyük görünür ama yalnız iki bilyeyi dengeler.","İki terazi de dengededir ama kefelerdeki bilye sayıları farklıdır.","Ay da cisimleri çeker; ağırlık azalır ama yok olmaz."],
"Tren üç bilyeyi, ördek iki bilyeyi dengeler; trenin kütlesi daha büyüktür. Kütleler Ay'da değişmez. Aynı yerde kütlesi büyük olan cismin ağırlığı da büyük olduğu için Ay'da da tren daha ağırdır.","P21","Öğrenci dengeleyen bilye sayılarını yalnız görselden sayar.")
t("karar verme","grafikli","KG8","zor","""Bir otobüs firması, yolcuların kabine alacağı çantaların kütlesini en çok 8 kg ile sınırlamıştır. Görevlinin elinde yalnız dinamometre vardır. Dünya'da 1 kg kütleli bir cismin ağırlığı yaklaşık 10 N'dur.

**Dinamometrede okunan değerlere göre hangi çantalar kabine alınabilir?**""",
["Yalnız K","Yalnız M","K ve L","K, L ve M"],["80 N, tam 8 kg'a karşılık gelir; \"en çok 8 kg\" sınırına 8 kg da girer.","Sınırı aşan çantayı seçer; 95 N, 9,5 kg'a karşılık gelir.",None,"M'nin 8 kg'dan fazla olduğunu atlar; değerleri 100 N'un altında olduğu için hepsini uygun sayar."],
"8 kg'lık bir çantanın ağırlığı yaklaşık 8 · 10 = 80 N'dur. K 60 N, L 80 N olduğu için sınırı aşmaz. M 95 N'dur; kütlesi 8 kg'dan büyüktür ve kabine alınamaz.","P22","Öğrenci çantaların ağırlıklarını yalnız grafikten okur.",sira=True)
t("hata bulma","görselli","KG16","zor","""Dört çocuk, Dünya'nın farklı yerlerinde ucuna metal bilye bağlı ipler tutuyor. Bilye, ağırlığının etkisiyle ipi gerer ve ipin doğrultusunu belirler. Çizimi yapan kişi çocuklardan birinin ipini yanlış çizmiştir.

**Hangi şekille işaretlenen çocuğun ipi yanlış çizilmiştir?**""",
["Yıldız","Üçgen","Daire","Kare"],["Yıldızın yanındaki çocuğun ipi Dünya'nın merkezine yöneliktir; çizim doğrudur.","Yandaki çocuğun ipi merkeze doğrudur; sayfaya göre yatay görünmesi hata değildir.","Alttaki çocuğun ipi de merkeze doğrudur; sayfada yukarı görünmesi hata değildir.",None],
"Yer çekimi kuvveti cisimleri her yerde Dünya'nın merkezine doğru çeker. Yıldız, üçgen ve dairenin yanındaki ipler merkeze yöneliktir. Karenin yanındaki ip ise sayfanın altına doğru çizilmiştir; bu yanlıştır.","P23","Öğrenci iplerin hangi yöne gerildiğini yalnız görselden görür.",sira=True)
t("genelleme","görselli","KG14","orta","""Bir bilim gezisinde, kütlesi 100 kg olan aynı araç kutusunun ağırlığı üç farklı yükseklikte ölçülüyor. Kutunun içindekilere hiç dokunulmuyor.

**Ölçümlerden hangi genellemeye ulaşılır?**""",
["Yükseğe çıkıldıkça cismin ağırlığı az miktarda azalır.","Yükseğe çıkıldıkça cismin ağırlığı az miktarda artar.","Yükseğe çıkıldıkça cismin kütlesi az miktarda azalır.","Yükseklik değişse de cismin ağırlığı aynı kalır."],[None,"4000 m'deki değer 978,8 N'dur; deniz kıyısındaki 980 N'dan küçüktür.","Ölçülen değerlerin birimi newtondur; azalan kütle değil ağırlıktır.","Üç yükseklikte üç farklı değer ölçülmüştür; fark küçüktür ama vardır."],
"Deniz kıyısında 980,0 N, 2000 m'de 979,4 N, 4000 m'de 978,8 N ölçülmüştür. Yükseldikçe ağırlık az da olsa azalır. Kutudan bir şey alınmadığı için kütlesi hep 100 kg'dır.","P24","Öğrenci yüksekliklere göre ağırlık değerlerini yalnız çizimden okur.")
t("neden-sonuç","görselli","KG17","zor","""Bir çift ayakkabının teki, aynı metal kütlelerle önce Dünya'da, sonra Ay'da eşit kollu teraziye konuyor. İki ölçümde de terazinin kolunun durumu gözleniyor.

**Terazinin Ay'daki durumunun nedeni hangisidir?**""",
["Ayakkabının da metal kütlelerin de ağırlığı aynı oranda azalmıştır.","Ayakkabının da metal kütlelerin de kütlesi aynı oranda azalmıştır.","Ay'da cisimlerin ağırlığı olmadığı için kollar hareket etmemiştir.","Ay'da yalnız metal kütlelerin ağırlığı değişmeden kalmıştır."],[None,"Kütle Ay'da azalmaz; azalan, cisimlere etki eden çekim kuvvetidir.","Ay da cisimleri çeker; ağırlık küçüktür ama yok değildir.","Yalnız biri değişseydi kefelerden biri aşağı inerdi; oysa kol yataydır."],
"Terazi Ay'da da dengededir. Ay iki kefedeki cisimleri de daha küçük kuvvetle çeker; ağırlıklar aynı oranda azaldığı için denge bozulmaz. Bu yüzden eşit kollu terazi iki yerde de aynı kütleyi bulur.","P25","Öğrenci terazinin iki yerde de dengede olduğunu yalnız görselden görür.")
t("genelleme","görselli","KG14","zor","""P ve R cisimleri özdeş yaylara asılıyor. Arkadaki çizgiler eşit aralıklıdır ve yay, ağırlıkla aynı oranda uzamaktadır. Uzama, boş yayın alt ucundaki kesikli çizgiden başlanarak sayılır. R cismi henüz yalnız Ay'da ölçülmüştür.

**P'nin ölçümlerinden yararlanılırsa R, Dünya'da yayı kaç aralık uzatır?**""",
["2","7","8","12"],["Yayın iki yerde de aynı uzayacağını sanır; ağırlığın değiştiğini hesaba katmaz.","P'deki 5 aralıklık farkı R'nin 2 aralığına ekler; oran yerine fark kullanır.","R'nin 2 aralığı ile P'nin Dünya'daki 6 aralığını toplar.",None],
"P yayı Dünya'da 6, Ay'da 1 aralık uzatmıştır; Dünya'daki uzama Ay'dakinin 6 katıdır. Aynı ilişki R için de geçerlidir. R Ay'da 2 aralık uzattığına göre Dünya'da 2 · 6 = 12 aralık uzatır.","P26","Öğrenci yayların kaç aralık uzadığını yalnız çizimden sayar.",sira=True)
t("hata bulma","görselli","KG5","zor","""Laboratuvardaki terazinin bir kefesinin altına sakız yapışmıştır. Bunu fark etmeyen Hakan, peyniri o kefeye koyup karşısına 500 g'lık kütleler yerleştiriyor ve terazi dengeye geliyor.

**Hakan'ın "Peynirin kütlesi 500 g'dır." sonucu için ne söylenebilir?**""",
["Peynirin kütlesi 500 g'dan azdır; sakız da o kefeyi aşağı çeker.","Peynirin kütlesi 500 g'dan fazladır; sakız karşı kefeyi aşağı çeker.","Peynirin kütlesi tam 500 g'dır; dengedeki terazi hep doğru sonuç verir.","Peynirin kütlesi bulunamaz; sakız terazinin birimini değiştirir."],[None,"Sakız karşı kefede değil, peynirin konduğu kefenin altındadır.","Terazi boşken eğiktir; ölçümden önce dengede olmayan terazi yanlış sonuç verir.","Birim yine gramdır; sakızın kütlesi bilinirse peynirinki de bulunabilir."],
"Boş terazide sakızlı sol kefe aşağıdadır. Peynir de bu kefeye konmuştur; 500 g'lık kütleler peynir ile sakızı birlikte dengelemektedir. Bu yüzden peynirin kütlesi 500 g'dan azdır.","P27","Öğrenci sakızın hangi kefede olduğunu ve boş terazinin eğikliğini yalnız görselden görür.")
t("özellik belirleme","tablolu","KG8","kolay","""Dört öğrenci aynı karpuzun kütlesini ya da ağırlığını ölçmüş, kullandığı aracı ve sonucu yazmıştır.

**Tablodaki hangi öğrencinin araç seçimi de sonuç birimi de doğrudur?**""",
["Alp","Beste","Cihan","Derya"],["Kilogram kütle birimidir ama Alp kütleyi dinamometreyle ölçmeye çalışmıştır.",None,"Newton ağırlık birimidir ama Cihan ağırlık için eşit kollu terazi seçmiştir.","Araç doğrudur ama Derya kütlenin birimini newton yazmıştır."],
"Ağırlık dinamometreyle ölçülür ve newton ile yazılır. Beste karpuzun ağırlığını dinamometreyle ölçüp 40 N yazmıştır. Alp ile Cihan aracı, Derya ise birimi yanlış seçmiştir.","P28","Öğrenci araç ve birim bilgilerini yalnız tablodan okur.",sira=True)
t("varsayım","görselli","KG5","orta","""Balık halinde aynı çipura iki farklı araçla ölçülüyor. Bu iki ölçümün aynı araçlarla ve aynı balıkla Ay'da tekrarlandığını düşünelim.

**Ay'da hangi ölçümün sonucu Dünya'dakinden farklı çıkar?**""",
["Yalnız 1","Yalnız 2","Hem 1 hem 2","Ne 1 ne 2"],["1. araç eşit kollu terazidir; kütleyi ölçer ve kütle Ay'da aynıdır.",None,"Balığın ağırlığı değişir ama kütlesi değişmez; iki sonuç birden farklı çıkmaz.","Kütlenin değişmediğini ağırlığa da uygular; dinamometre Ay'da daha küçük değer gösterir."],
"1. ölçümde eşit kollu terazi balığın kütlesini, 2. ölçümde dinamometre ağırlığını bulur. Kütle Ay'da değişmez. Ay'ın çekim kuvveti daha küçük olduğundan dinamometre daha küçük değer gösterir.","P29","Öğrenci hangi ölçümde hangi aracın kullanıldığını yalnız görselden görür.",sira=True)
t("veri yorumlama","görselli","KG6","zor","""Bilim merkezindeki dijital bir ekran, ziyaretçilerin Dünya'daki ve Ay'daki değerlerini gösteriyor. İnci'nin kartı tamamlanmıştır; Kaya'nın kartında Ay'la ilgili satırlar henüz boştur.

**İnci'nin kartından yararlanılırsa Kaya'nın boş satırlarına sırasıyla hangi değerler gelir?**""",
["36 kg ve 60 N","6 kg ve 60 N","36 kg ve 360 N","6 kg ve 360 N"],[None,"Ağırlık doğrudur ama kütleyi de 6'ya böler; İnci'nin kütlesi 30 kg kalmıştır.","Kütle doğrudur ama ağırlığın Ay'da azaldığını hesaba katmaz.","İki kavramı karıştırır; kütleyi azaltır, ağırlığı değiştirmez."],
"İnci'nin kütlesi iki yerde de 30 kg, ağırlığı ise 300 N ve 50 N'dur; Ay'daki ağırlık altıda bire inmiştir. Kaya'nın kütlesi de 36 kg kalır. Ağırlığı 360 : 6 = 60 N olur.","P30","Öğrenci iki ziyaretçinin değerlerini yalnız ekrandan okur.")
t("öncüllü değerlendirme","öncüllü","KG3","orta","""Bir su bidonu hazırlanırken aynı şişe üç farklı durumda özdeş yaylara asılıyor. Gözlemi yapan öğrenci şunları yazıyor:

I. Şişeye su eklendikçe kütlesi artmıştır.
II. Şişeye su eklendikçe ağırlığı artmıştır.
III. 2. ve 3. durumda şişelerin ağırlığı eşittir.

**Yaylara ve şişelere bakılarak hangi ifadelerin doğru olduğu söylenir?**""",
["Yalnız II","I ve II","I ve III","II ve III"],["Suyun da maddesi olduğunu, eklenince madde miktarının arttığını atlar.",None,"III yanlıştır; 3. durumda yay daha çok uzamıştır.","Son iki yayın uzaması farklıdır; ağırlıklar eşit olamaz."],
"Şişedeki su çoğaldıkça madde miktarı, yani kütle artar; I doğrudur. Yay her durumda biraz daha uzadığı için ağırlık da artmıştır; II doğrudur. 3. durumda yay 2. durumdakinden çok uzadığı için III yanlıştır.","P31","Öğrenci su miktarlarını ve yayların uzamasını yalnız görselden görür.",sira=True)
t("öncüllü değerlendirme","öncüllü","KG18","kolay","""Bir öğrenci, "kütle" sözcüğü için sözlük kartı hazırlıyor ve karta şunları yazıyor:

I. Bir cismin madde miktarıdır.
II. Eşit kollu teraziyle ölçülür.
III. Dünya'dan Ay'a gidince azalır.

**Karttaki bilgilerden hangileri doğrudur?**""",
["Yalnız I","I ve II","II ve III","I, II ve III"],["Kütlenin ölçme aracının eşit kollu terazi olduğunu atlar.",None,"Ay'da azalan kütle değil ağırlıktır; ayrıca kütlenin tanımı atlanmıştır.","III'ü de doğru sayar; ağırlığın özelliğini kütleye yükler."],
"Kütle madde miktarıdır ve eşit kollu teraziyle ölçülür; I ve II doğrudur. Cisim Ay'a gidince madde kaybetmez, kütlesi aynı kalır. Ay'da azalan ağırlıktır; bu nedenle III yanlıştır.",sira=True)
t("öncüllü değerlendirme","öncüllü","KG8","orta","""Kütle ile ağırlığın benzerlikleri üzerine konuşan bir grup, ortak listeye şu cümleleri yazmak istiyor:

I. İkisi de sayı ve birimle belirtilir.
II. Aynı yerde biri büyükse öteki de büyüktür.
III. İkisi de cisimlerin ölçülebilen özelliğidir.

**Bu cümlelerden hangileri ortak listeye yazılabilir?**""",
["Yalnız I","I ve III","II ve III","I, II ve III"],["Ölçülebilir olmayı ve aynı yerdeki ilişkiyi ortak yön olarak görmez.","Aynı yerde kütlesi büyük olan cismin ağırlığının da büyük olduğunu atlar.","Kütlenin kilogramla, ağırlığın newtonla belirtildiğini, ikisinin de birimi olduğunu atlar.",None],
"Kütle kilogramla, ağırlık newtonla yazılır; birimleri farklı olsa da ikisi de sayı ve birimle belirtilir. İkisi de ölçülür. Aynı yerde kütlesi büyük olan cismin ağırlığı da büyüktür. Üç cümle de ortak yönü anlatır.",sira=True)
t("öncüllü değerlendirme","öncüllü","KG11","zor","""Bir öğrenci, "Cismin ağırlığı bulunduğu yere bağlı mıdır?" sorusu için bir uzay görevine deney önerecek. Planına şu maddeleri yazıyor:

I. Dünya'da ve Ay'da aynı cisim ölçülecek.
II. Ölçümler dinamometreyle yapılacak.
III. Ay'da cisme bir parça daha eklenecek.

**Plandaki maddelerden hangileri sorunun cevabını bulmaya uygundur?**""",
["Yalnız I","Yalnız III","I ve II","II ve III"],["Ağırlığı ölçmek için dinamometre gerektiğini atlar.","Parça eklemek kütleyi de değiştirir; yerin etkisi tek başına görülmez.",None,"II uygundur ama III ile hem yer hem cisim değişir; karşılaştırma bozulur."],
"Araştırılan, yerin etkisidir; bu yüzden yalnız ölçüm yeri değişmeli, cisim aynı kalmalıdır (I). Ağırlık dinamometreyle ölçülür (II). Ay'da parça eklenirse değişimin yerden mi eklenen parçadan mı geldiği anlaşılmaz; III uygun değildir.",sira=True)
t("kanıt seçme","uzun şıklı","KG18","orta","""Leyla, "Kütle bulunulan yere göre değişmez." cümlesini bir gözlemle desteklemek istiyor. Uzay görevlerinin kayıtlarını okuyup işine yarayacak olanı arıyor.

**Leyla'nın cümlesini destekleyen kayıt hangisidir?**""",
["Aynı alet, Dünya'da da Ay'da da eşit kollu terazide aynı kütlelerle dengelenmiştir.","Aynı alet, dinamometrede Dünya'da 60 N, Ay'da 10 N olarak ölçülmüştür.","İki farklı alet, Dünya'da eşit kollu terazide birbirini dengelemiştir.","Aynı alet, Ay'da Dünya'dakinden daha kolay kaldırılmıştır."],[None,"Bu kayıt ağırlığın değiştiğini gösterir; kütle hakkında ölçüm vermez.","Ölçüm yalnız Dünya'da yapılmıştır; yer değişince ne olduğunu göstermez.","Kolay kaldırılması ağırlığın azaldığını gösterir; kütlenin durumu ölçülmemiştir."],
"Cümleyi desteklemek için aynı cismin kütlesi iki farklı yerde ölçülmeli ve aynı çıkmalıdır. Eşit kollu terazi kütleyi ölçer; alet iki yerde de aynı kütlelerle dengelenmiştir. Dinamometre kaydı ise ağırlıkla ilgilidir.")
t("görüş değerlendirme","bağlam","KG15","orta","""Pazarcı "Bu karpuz 5 kilo." deyince üç arkadaş aralarında konuşuyor.
Ferit: "Söylenen, karpuzun kütlesidir."
Gonca: "Söylenen, karpuzun ağırlığıdır; kütlesi 5 N'dur."
Halil: "Karpuzun ağırlığını newton ile söylemek gerekir."

**Hangi arkadaşların söylediği bilimsel olarak doğrudur?**""",
["Yalnız Ferit","Yalnız Gonca","Ferit ve Halil","Gonca ve Halil"],["Halil'in söylediği de doğrudur; ağırlık kuvvettir ve birimi newtondur.","Gonca iki kavramın birimini karıştırmıştır; kilo kütleyi, newton ağırlığı bildirir.",None,"Halil doğru söyler ama Gonca kütlenin birimini newton sanmaktadır."],
"Günlük dilde \"5 kilo\" denince 5 kilogram, yani kütle söylenir; Ferit doğrudur. Ağırlık bir kuvvettir ve newton ile belirtilir; Halil de doğrudur. Gonca ise birimleri ters kullanmıştır.",sira=True)
t("genelleme sınama","bağlam","KG10","zor","""Bir yarışmada şu cümle okunuyor: "Bir cismin ağırlığı değişmişse kütlesi de kesinlikle değişmiştir." Yarışmacılardan bu cümleyi çürüten bir örnek vermeleri isteniyor.

**Hangi örnek cümleyi çürütür?**""",
["Dünya'dan Ay'a götürülen bir çekicin durumu","Bir dilimi yenen bir pastanın durumu","İçine kitap konan bir çantanın durumu","Aynı masada duran bir bardağın durumu"],[None,"Pastanın hem kütlesi hem ağırlığı azalır; örnek cümleyle uyumludur.","Çantanın hem kütlesi hem ağırlığı artar; örnek cümleyle uyumludur.","Bardağın ağırlığı değişmemiştir; cümle ağırlığı değişen cisimlerle ilgilidir."],
"Cümleyi çürütmek için ağırlığı değişen ama kütlesi aynı kalan bir cisim gerekir. Ay'a götürülen çekicin ağırlığı azalır, madde miktarı değişmediği için kütlesi aynı kalır. Pasta ile çantada iki özellik de birlikte değişir.")
t("varsayım","uzun şıklı","KG5","zor","""Bir bilim kurgu öyküsünde Dünya'nın cisimleri çeken kuvveti bir sabah yarıya iniyor. Öyküdeki fırıncı, her gün kullandığı un çuvalını yeniden ölçüyor.

**Fırıncı un çuvalı için hangi sonucu bulur?**""",
["Ağırlığı yarıya iner, kütlesi değişmez; çünkü içindeki un aynıdır.","Kütlesi yarıya iner, ağırlığı değişmez; çünkü içindeki un aynıdır.","Hem ağırlığı hem kütlesi yarıya iner; çünkü çekim kuvveti azalmıştır.","Ne ağırlığı ne kütlesi değişir; çünkü çuvaldan un alınmamıştır."],[None,"Un aynı kaldığı için değişmeyen kütledir; iki kavram yer değiştirmiştir.","Çekim kuvveti ağırlığı etkiler; un miktarı azalmadığı için kütle aynı kalır.","Un alınmasa da onu çeken kuvvet azalmıştır; ağırlık bu kuvvettir."],
"Ağırlık, cisme etki eden yer çekimi kuvvetidir; çekim yarıya inerse ağırlık da yarıya iner. Çuvaldaki un miktarı değişmediği için kütle aynı kalır. Dinamometre daha küçük, eşit kollu terazi ise aynı sonucu gösterir.")
t("karar verme","bağlam","KG9","orta","""Ay'a gidecek bir araca besin paketleri yüklenecek. Görevli, astronotlara yolculuk boyunca ve Ay'da aynı miktarda besin kalacağından emin olmak istiyor.

**Görevlinin paketlere hangi bilgiyi yazması en uygundur?**""",
["Kütlesini; çünkü Ay'da da aynı değerde kalır.","Dünya'daki ağırlığını; çünkü Ay'da da aynı kalır.","Ay'daki ağırlığını; çünkü Dünya'dakinden büyüktür.","Dünya'daki ağırlığını; çünkü madde miktarını gösterir."],[None,"Ağırlık Ay'da küçülür; paketin Dünya'daki değeri orada geçerli olmaz.","Ay'daki ağırlık Dünya'dakinden büyük değil küçüktür.","Madde miktarını gösteren ağırlık değil kütledir."],
"Besinin miktarı, madde miktarıyla yani kütleyle anlatılır. Kütle Dünya'da ve Ay'da aynı olduğu için paketin üzerindeki değer her yerde geçerlidir. Ağırlık ise yere göre değişir.")
t("neden-sonuç","bağlam","KG17","kolay","""Bir tatilci, dalından düşen cevizi izlerken "Ceviz neden yukarı değil de aşağı gitti?" diye soruyor. Ablası bunu yer çekimi kuvvetiyle açıklıyor.

**Cevize etki eden yer çekimi kuvvetine ne ad verilir?**""",
["Cevizin ağırlığı","Cevizin kütlesi","Cevizin hacmi","Cevizin madde miktarı"],[None,"Kütle bir kuvvet değildir; cevizin madde miktarını anlatır.","Hacim cevizin kapladığı yerdir; onu aşağı çeken kuvvet değildir.","Madde miktarı kütledir; kuvvet olmadığı için birimi newton değildir."],
"Dünya, cevizi kendine doğru çeker. Bir cisme etki eden yer çekimi kuvvetine o cismin ağırlığı denir. Ağırlık bir kuvvet olduğu için birimi newtondur; kütle ise madde miktarıdır.")
t("olumsuz kök","bağlam","KG2","kolay","""Kampa giden Okan, sırt çantasının kütlesini evde ölçmüştür. Yolda ve kamp yerinde çantasıyla ilgili bazı işler yapıyor.

**Okan'ın yaptıklarından hangisi çantasının kütlesini <u>değiştirmez</u>?**""",
["Çantayı deniz kıyısından dağa taşımak","Çantadaki suyun yarısını içmek","Çantaya topladığı kozalakları koymak","Çantadan uyku tulumunu çıkarmak"],[None,"Su içilince çantadaki madde miktarı azalır; kütle küçülür.","Kozalaklar çantadaki madde miktarını artırır; kütle büyür.","Tulum çıkarılınca çantadaki madde miktarı azalır; kütle küçülür."],
"Kütle, cisme madde eklenince ya da cisimden madde çıkarılınca değişir. Çantayı başka bir yere taşımak içindekileri değiştirmez; kütle aynı kalır. Dağda yalnız ağırlık çok az azalır.")
t("hata bulma","bağlam","KG4","orta","""Bir öğrenci, defterine kütle ile ağırlığı karşılaştıran dört cümle yazıyor: (1) Kütle kilogramla, ağırlık newtonla ölçülür. (2) Kütle terazide, ağırlık dinamometrede ölçülür. (3) Bir cisim Ay'a götürülünce ağırlığı azalır. (4) Ağırlığı azaldığı için madde miktarı da azalır.

**Öğrencinin ilk yanlış cümlesi hangisidir?**""",
["1. cümle","2. cümle","3. cümle","4. cümle"],["Birimler doğru eşleştirilmiştir; kilogram kütlenin, newton ağırlığın birimidir.","Araçlar doğru eşleştirilmiştir; eşit kollu terazi kütleyi, dinamometre ağırlığı ölçer.","Ay'ın çekim kuvveti daha küçüktür; ağırlığın azaldığı bilgisi doğrudur.",None],
"İlk üç cümle birimleri, araçları ve Ay'daki değişimi doğru anlatır. 4. cümlede ağırlığın azalmasından madde miktarının azaldığı sonucu çıkarılmıştır. Oysa cisim Ay'da parça kaybetmez; kütlesi aynı kalır.",sira=True)
t("karar verme","uzun şıklı","KG9","orta","""Kütleleri birbirine yakın iki deniz kabuğundan hangisinin daha çok maddesi olduğunu merak eden Irmak'ın elinde ölçü takımı yoktur. Dolapta yalnız boş bir eşit kollu terazi vardır.

**Irmak bu teraziyle merak ettiği soruyu cevaplayabilir mi?**""",
["Evet; kabukları ayrı kefelere koyar, aşağı inen kefedekinin kütlesi büyüktür.","Evet; kabukları aynı kefeye koyar, kefe aşağı inerse kütleleri eşittir.","Hayır; ölçü takımı olmadan eşit kollu terazi hiçbir karşılaştırma yapamaz.","Hayır; eşit kollu terazi yalnız cisimlerin ağırlığını newton olarak gösterir."],[None,"Aynı kefeye konan kabuklar birbiriyle karşılaştırılmaz; toplamları kefeyi aşağı indirir.","Ölçü takımı kütlenin değerini bulmak için gerekir; hangisinin büyük olduğu onsuz da görülür.","Newton gösteren araç dinamometredir; eşit kollu terazi kütleleri karşılaştırır."],
"Soru, kütlenin kaç gram olduğunu değil hangisinin büyük olduğunu sorar. İki kabuk ayrı kefelere konur; aşağı inen kefedeki kabuğun madde miktarı daha çoktur. Değeri gram olarak bulmak için ise ölçü takımı gerekir.")
t("genelleme","bağlam","KG14","kolay","""Bir ekip, kütleleri 1 kg, 2 kg ve 3 kg olan un paketlerini aynı sınıfta dinamometreye asıyor. Sırasıyla yaklaşık 10 N, 20 N ve 30 N okuyor.

**Ekip bu ölçümlerden hangi sonuca ulaşır?**""",
["Aynı yerde kütle arttıkça ağırlık da artar.","Aynı yerde kütle arttıkça ağırlık azalır.","Aynı yerde kütle değişse de ağırlık aynı kalır.","Kütle ile ağırlığın birimleri birbirinin aynısıdır."],[None,"1 kg'da 10 N, 3 kg'da 30 N okunmuştur; ağırlık azalmamıştır.","Üç pakette üç farklı ağırlık ölçülmüştür; değer sabit değildir.","Kütle kilogramla, ağırlık newtonla yazılmıştır; birimler farklıdır."],
"Kütle 1 kg'dan 3 kg'a çıkarken ağırlık 10 N'dan 30 N'a çıkmıştır. Ölçümler aynı yerde yapıldığı için madde miktarı arttıkça Dünya'nın paketi çeken kuvvetinin de arttığı söylenebilir.")
t("karşılaştırma","bağlam","KG6","zor","""Ay'da yapılan bir ölçümde bir numune torbasının ağırlığı 5 N çıkıyor. Dünya'ya getirilen torba, aynı dinamometreyle ölçülünce 30 N okunuyor. Torba yol boyunca hiç açılmamıştır.

**Torbanın kütlesi Dünya'da 3 kg olarak ölçüldüğüne göre Ay'daki kütlesi kaç kilogramdır?**""",
["0,5","3","5","18"],["3'ü 6'ya böler; ağırlıktaki azalmayı kütleye de uygular.",None,"Ay'da okunan 5 N'luk ağırlığı kilogram sanır.","3'ü 6 ile çarpar; ağırlıktaki 6 katlık farkı kütleye ters yönde uygular."],
"Torba hiç açılmadığı için içindeki madde miktarı değişmemiştir. Ağırlığın 5 N'dan 30 N'a çıkması Dünya'nın torbayı daha büyük kuvvetle çekmesindendir. Kütle iki yerde de aynıdır: 3 kg.",sira=True)
t("deney tasarımı","bağlam","KG11","zor","""Yaren, "Kalem ucu açılınca kalemin kütlesi değişir mi?" sorusunu araştırmak istiyor. Kalemin çok az değişeceğini, bu yüzden dikkatli çalışması gerektiğini düşünüyor.

**Yaren'in uygulayacağı plan hangisi olmalıdır?**""",
["Aynı kalemi açmadan önce ve açtıktan sonra eşit kollu teraziyle ölçmek","Açılmış bir kalem ile açılmamış başka bir kalemi cetvelle ölçmek","Aynı kalemi açmadan önce Dünya'da, açtıktan sonra dağda ölçmek","Açılmış kalemi iki kez üst üste eşit kollu teraziyle ölçmek"],[None,"Cetvel uzunluğu ölçer; ayrıca iki farklı kalem başta da farklı olabilir.","Ölçüm yeri de değiştirilmiştir; ayrıca kütleyi ölçecek araç belirtilmemiştir.","Açılmadan önceki ölçüm olmadan değişim bulunamaz."],
"Soru aynı kalemin kütlesindeki değişimi araştırır. Bu yüzden aynı kalem, açılmadan önce ve sonra ölçülmelidir. Kütleyi ölçen araç eşit kollu terazidir; iki sonuç karşılaştırılınca değişim görülür.")
t("karar verme","bağlam","KG12","kolay","""Bir öğretmen, "Çekim kuvveti Ay'da daha küçüktür." bilgisini sınıfta canlandırmak istiyor. Bir öğrenci kitabı temsil ediyor; bir başkası onu kolundan hafifçe çekerek Ay'ı, bir diğeri daha güçlü çekerek Dünya'yı canlandırıyor.

**Bu canlandırmada kitabın kütlesini gösteren nedir?**""",
["Kitabı temsil eden öğrencinin hep aynı kişi olması","Dünya'yı canlandıran öğrencinin güçlü çekmesi","Ay'ı canlandıran öğrencinin hafifçe çekmesi","İki öğrencinin çekme kuvvetlerinin farklı olması"],[None,"Güçlü çekme, kitabın Dünya'daki ağırlığını temsil eder.","Hafif çekme, kitabın Ay'daki ağırlığını temsil eder.","Kuvvetlerin farklı olması ağırlığın yere göre değiştiğini gösterir."],
"Canlandırmada çekme kuvvetleri ağırlığı temsil eder; Dünya'da büyük, Ay'da küçüktür. Kitabı temsil eden öğrenci ise iki durumda da aynıdır. Değişmeyen bu özellik, kitabın madde miktarını yani kütlesini gösterir.")
t("özellik belirleme","bağlam","KG12","kolay","""**Kütle ile ağırlık arasındaki farkı doğru veren ifade hangisidir?**""",
["Kütle madde miktarıdır, ağırlık ise bir kuvvettir.","Kütle bir kuvvettir, ağırlık ise madde miktarıdır.","Kütle newtonla, ağırlık ise kilogramla ölçülür.","Kütle yere göre değişir, ağırlık ise hiç değişmez."],[None,"İki kavramın tanımı yer değiştirmiştir; kuvvet olan ağırlıktır.","Birimler yer değiştirmiştir; kütle kilogramla, ağırlık newtonla belirtilir.","Yere göre değişebilen ağırlıktır; kütle Dünya'da ve Ay'da aynıdır."],
"Kütle, bir cismin madde miktarıdır ve birimi kilogramdır. Ağırlık, cisme etki eden yer çekimi kuvvetidir ve birimi newtondur. Yer değişince değişebilen de ağırlıktır.",baglam=False)
t("karşılaştırma","bağlam","KG1","orta","""Bir aşçı üç malzeme hazırlıyor: 2 kg un, 1500 g şeker ve ağırlığı yaklaşık 10 N olan tuz. Mutfakta 1 kg kütleli bir cismin ağırlığı yaklaşık 10 N'dur.

**Malzemelerin kütleleri büyükten küçüğe nasıl sıralanır?**""",
["un > şeker > tuz","şeker > tuz > un","tuz > un > şeker","şeker > un > tuz"],[None,"Birimlere bakmadan 1500, 10 ve 2 sayılarını sıralar.","10 N'u 10 kg sanır; ağırlığı kütle gibi okur.","1500 g'ı 2 kg'dan büyük sanır; gramı kilograma çevirmez."],
"Hepsi aynı birimle yazılmalıdır. Un 2 kg, yani 2000 g'dır; şeker 1500 g'dır. 1 kg'ın ağırlığı 10 N olduğundan 10 N'luk tuzun kütlesi 1 kg, yani 1000 g'dır. Sıralama un, şeker, tuz olur.")
t("görüş değerlendirme","uzun şıklı","KG15","zor","""Uzay kampında bir çocuk şöyle diyor: "Ay'da 60 kilogramlık bir sandığı kolayca kaldırabilirim, demek ki orada sandığın kütlesi azalıyor." Kamp rehberi bu cümlenin bir bölümünün doğru, bir bölümünün yanlış olduğunu söylüyor.

**Rehberin açıklaması hangisi olmalıdır?**""",
["Sandık daha kolay kalkar; ama azalan ağırlığıdır, kütlesi 60 kg kalır.","Sandık daha kolay kalkar; ama azalan kütlesidir, ağırlığı aynı kalır.","Sandığın kütlesi azalır; ama kaldırmak Dünya'daki kadar zordur.","Sandığın kütlesi artar; ama ağırlığı azaldığı için kolay kalkar."],[None,"Çocuğun yanlışı tekrarlanmıştır; Ay'da değişen kütle değil ağırlıktır.","Cümlenin doğru ve yanlış bölümleri yer değiştirmiştir.","Ağırlık azalır ama kütle artmaz; sandığa madde eklenmemiştir."],
"Sandığın Ay'da daha kolay kaldırılacağı doğrudur, çünkü Ay sandığı daha küçük kuvvetle çeker ve ağırlığı azalır. Kütlenin azaldığı ise yanlıştır. Sandığın madde miktarı aynıdır; kütlesi Ay'da da 60 kg'dır.")
# ---- OYSS
o("gözlemi açıklama","kolay","""Bir uzay müzesinin duvarında, aynı sporcunun aynı halteri iki farklı yerde kaldırmaya çalıştığını gösteren bir çizim vardır.""",
[("Sporcunun halteri Ay'da kaldırabilmesinin nedenini açıklayınız.","Ay, halteri Dünya'dan daha küçük bir kuvvetle çeker; halterin ağırlığı Ay'da daha küçüktür, bu yüzden daha küçük bir kuvvetle kaldırılır.",2,"\"Ay'da daha hafiftir\" deyip çekim kuvvetinin küçük olduğunu belirtmeyen cevap 1 puan; \"kütlesi azalır\" cevabı 0 puan."),
("Halterin kütlesinin Ay'da değişip değişmediğini çizimdeki bir ayrıntıyı kullanarak belirleyiniz.","Değişmez. İki çizimde de halterin demir diskleri aynı sayıda ve aynı büyüklüktedir; madde miktarı aynıdır.",2,"\"Değişmez\" deyip disklerin aynı olduğunu göstermeyen cevap 1 puan.")],"P32")
o("ilişki kurma ve tahmin","orta","""Bir öğrenci dört cismin kütlesini eşit kollu teraziyle, ağırlığını dinamometreyle sınıfta ölçmüş ve sonuçları yazmıştır.""",
[("Tablodaki en az iki cismi karşılaştırarak kütle ile ağırlık arasındaki ilişkiyi yazınız.","Kütle arttıkça ağırlık da artar. Örneğin bardak 250 g ve 2,5 N, sözlük 500 g ve 5 N'dur; kütle iki katına çıkınca ağırlık da iki katına çıkmıştır.",2,"İlişkiyi doğru yazıp tablodan iki cismin değerini kullanmayan cevap 1 puan."),
("Aynı sınıfta kütlesi 750 g olan bir cismin ağırlığını tahmin ediniz ve nasıl bulduğunuzu yazınız.","7,5 N. 250 g'da 2,5 N ve 500 g'da 5 N ölçülmüştür; 750 g = 500 g + 250 g olduğu için 5 + 2,5 = 7,5 N. (100 g'ın 1 N olmasından gitmek de kabul edilir.)",2,"7,5 N yazıp yolunu göstermeyen ya da yolu kurup toplamayı yanlış yapan cevap 1 puan.")],"P33")
o("karşıt görüşleri değerlendirme","orta","""Bir alışveriş sırasında iki kardeş tartışıyor.
Mina: "Torbayı terazide ölçtük, 3 kg çıktı. Demek ki torbanın ağırlığı 3 kg."
Yusuf: "3 kg torbanın kütlesidir. Ağırlığını söylemek için başka bir araç ve başka bir birim gerekir."
""",
[("Bilimsel dile uygun konuşan kardeşi gerekçesiyle belirleyiniz.","Yusuf. Kilogram kütle birimidir; ağırlık bir kuvvettir ve newton ile belirtilir.",2,"Yusuf'u belirleyip yalnız birimden ya da yalnız kuvvet olmasından söz etmeyen, gerekçesiz cevap 1 puan."),
("Yusuf'un sözünü ettiği aracı ve birimi yazınız.","Araç dinamometre, birim newtondur (N).",2,"Dinamometre 1 puan, newton 1 puan.")])
o("hatalı ölçümü düzeltme","kolay","""Ananasın ağırlığını ölçmek isteyen bir öğrenci, masada aşağıdaki gibi çalışıyor. Bir süre bekliyor ama araçta hiçbir değer göremiyor.""",
[("Öğrencinin ölçümde yaptığı yanlışı belirleyip nedenini açıklayınız.","Dinamometre yatık durmakta, ananas üzerine konmuştur. Ananas kancaya asılmadığı için yayı çekmez; yay uzamaz ve değer okunmaz.",2,"\"Kancaya asmamış\" deyip yayın uzamadığını belirtmeyen cevap 1 puan."),
("Masadaki öteki araçla ananasın hangi özelliğinin nasıl ölçüleceğini yazınız.","Eşit kollu teraziyle kütlesi ölçülür. Ananas bir kefeye, metal kütleler öteki kefeye konur; denge sağlanınca metal kütlelerin toplamı ananasın kütlesidir.",3,"Kütle özelliğini yazan 1 puan; ananas ile metal kütlelerin ayrı kefelere konduğunu yazan 1 puan; dengedeki toplamı kütle olarak yorumlayan 1 puan.")],"P34")
o("veriyi yorumlama","orta","""Aynı metal kutunun kütlesi ve ağırlığı dört farklı yerde ölçülmüş, sonuçlar aşağıdaki gibi kaydedilmiştir.""",
[("Kutunun yere göre değişen ve değişmeyen özelliğini tablodaki değerlerle belirleyiniz.","Kütle değişmemiştir, dört yerde de 50 kg'dır. Ağırlık değişmiştir; ekvatorda 489 N, kutup bölgesinde 491,5 N, Ay'da 81 N'dur.",2,"İki özelliği doğru ayırıp tablodan değer yazmayan cevap 1 puan."),
("\"Dünya'nın her yerinde bir cismin ağırlığı aynıdır.\" cümlesini tablodaki verilerle değerlendiriniz.","Cümle yanlıştır. Dünya'daki üç yerde 489 N, 490 N ve 491,5 N ölçülmüştür; ağırlık konuma göre az da olsa değişir.",2,"\"Yanlış\" deyip yalnız Ay'daki değeri kanıt gösteren cevap 1 puan; çünkü cümle Dünya ile ilgilidir.")],"P35")
o("deney kurma","zor","""Kırılan bisküvilerin satıldığı bir büfede bir çocuk "Bisküvi kırılınca kütlesi azalır." diyor. Bu düşünceyi sınamak için elinizde bütün bir bisküvi, bir tabak, eşit kollu terazi ve gram takımı vardır.""",
[("Çocuğun düşüncesini sınayacak bir deneyi basamaklarıyla yazınız.","Bütün bisküvi terazinin bir kefesine konur, öteki kefeye gram takımı konarak kütlesi bulunur. Bisküvi tabakta kırılır; kırıntılar dâhil bütün parçalar aynı kefeye konur ve kütle yeniden ölçülür. İki sonuç karşılaştırılır.",3,"Kırmadan önce ölçme, bütün parçaları ve kırıntıları toplayarak yeniden ölçme, iki sonucu karşılaştırma basamaklarının her biri 1 puan."),
("Deneyde beklediğiniz sonucu nedeniyle yazınız.","Kütle değişmez; bisküvi yalnız parçalara ayrılmıştır, hiçbir parçası eksilmediği için madde miktarı aynıdır.",2,"\"Kütle aynı çıkar\" deyip madde miktarının değişmediğini belirtmeyen cevap 1 puan.")])
o("sınıflandırma","kolay","""Kütle ile ağırlığın benzer ve farklı yönleri kesişen iki halkayla gösterilecektir. Yanda numaralı dört özellik verilmiştir.""",
[("Numaraları halkaların uygun bölümlerine yerleştiriniz.","Yalnız kütle: 3. Ortak: 1. Yalnız ağırlık: 2 ve 4.",4,"Doğru bölüme yerleştirilen her numara 1 puan; aynı numarayı iki bölüme birden yazan cevap o numaradan puan alamaz."),
("Ortak bölüme ve yalnız kütle bölümüne kendi bulduğunuz birer özellik ekleyiniz.","Örnek ortak: Sayı ve birimle belirtilir. (Aynı yerde biri büyükse öteki de büyüktür.) Örnek yalnız kütle: Birimi kilogramdır. (Eşit kollu teraziyle ölçülür, Ay'da değişmez.)",2,"Uygun bir ortak özellik 1 puan, uygun bir kütle özelliği 1 puan; verilen dört özelliği tekrar eden cevap puan alamaz.")],"P36")
o("ölçüm planlama","zor","""Ay'daki bir araştırma üssünde çalıştığınızı düşünün. Çalışma masanızda gördüğünüz araçlarla yeni bulunan bir kaya parçasını inceleyeceksiniz.""",
[("Kayanın kütlesini ve ağırlığını ölçmek için yapacaklarınızı ayrı ayrı yazınız.","Kütle: Kaya terazinin bir kefesine konur, öteki kefeye metal kütleler eklenip denge sağlanır; kütleler toplanır. Ağırlık: Kaya iple bağlanıp dinamometrenin kancasına asılır, kaya durunca değer newton olarak okunur.",4,"Kütle için doğru araç 1, dengeyle okuma 1 puan; ağırlık için doğru araç 1, kancaya asıp okuma 1 puan."),
("Kaya Dünya'ya getirilip ölçümler tekrarlanırsa iki sonucun nasıl değişeceğini tahmin ediniz.","Kütle aynı kalır, ağırlık büyür; çünkü Dünya kayayı Ay'dan daha büyük bir kuvvetle çeker.",2,"Kütlenin aynı kalacağı 1 puan, ağırlığın büyüyeceği 1 puan; \"ikisi de artar\" cevabı 0 puan.")],"P37")
o("hatayı düzeltme","kolay","""Bir çalışma kâğıdında dört cümle vardır. Bir öğrenci cümlelerin doğru mu yanlış mı olduğunu aşağıdaki gibi işaretlemiştir.""",
[("Öğrencinin yanlış işaretlediği iki cümlenin numarasını yazınız.","2 ve 4 numaralı cümleler yanlış işaretlenmiştir.",2,"İki numaradan yalnız birini doğru yazan cevap 1 puan; dört numarayı birden yazan cevap 0 puan."),
("Yanlış işaretlenen cümlelerin doğru cevabını nedenleriyle açıklayınız.","2. cümle yanlıştır; cisim Ay'da madde kaybetmez, azalan ağırlığıdır. 4. cümle doğrudur; aynı yerde madde miktarı büyük olan cisim daha büyük kuvvetle çekilir.",2,"İki cümleden yalnız birinin nedenini doğru açıklayan cevap 1 puan.")],"P38")
o("haberi sınama","zor","""Bir haber sitesinde şu yazı yer alıyor: "Ay'a gönderilecek yeni aracın kütlesi Dünya'da 180 kilogram, ağırlığı 1800 newton. Araç Ay'a inince kütlesi 30 kilograma düşecek, ağırlığı ise yine 1800 newton olacak."
""",
[("Haberdeki bilimsel yanlışları belirleyip gerekçesini yazınız.","Kütlenin 30 kg'a düşeceği yanlıştır; araçtan parça eksilmez, kütle 180 kg kalır. Ağırlığın 1800 N kalacağı da yanlıştır; Ay'ın çekim kuvveti daha küçük olduğundan ağırlık azalır.",3,"İki yanlışı belirleyen 1 puan; kütleyle ilgili gerekçe 1 puan, ağırlıkla ilgili gerekçe 1 puan."),
("Ay'daki ağırlığın Dünya'dakinin yaklaşık altıda biri olduğunu kullanarak haberin son cümlesini yeniden yazınız.","Araç Ay'a inince kütlesi yine 180 kilogram, ağırlığı ise yaklaşık 300 newton olacak. (1800 : 6 = 300)",2,"180 kg 1 puan, 300 N 1 puan; işlemi doğru kurup sonucu yanlış bulan cevap ağırlıktan puan alamaz ama kütleden alır.")])
o("ölçümden sonuç çıkarma","orta","""Oyuncakçı çırağı, bir oyuncağın kütlesini eşit kollu teraziyle bulmak için oyuncağı sol kefeye koymuş, sağ kefedeki kütleleri değiştirerek üç deneme yapmıştır.""",
[("İlk iki denemeden oyuncağın kütlesinin hangi iki değer arasında olduğunu bulunuz ve açıklayınız.","200 g ile 300 g arasındadır. 1. denemede oyuncağın kefesi aşağıda olduğu için kütlesi 200 g'dan fazla, 2. denemede yukarıda olduğu için 300 g'dan azdır.",2,"200 g ile 300 g'ı yazıp kefelerin durumundan söz etmeyen ya da sınırlardan yalnız birini açıklayan cevap 1 puan."),
("Oyuncağın kütlesini ve aynı denemenin Ay'da yapılması durumunda bulunacak sonucu yazınız.","250 g. Ay'da da 250 g bulunur; çünkü kütle bulunulan yere göre değişmez.",2,"250 g'ı bulan 1 puan, Ay'da da aynı çıkacağını nedeniyle yazan 1 puan.")],"P39")
o("model çizme ve uygulama","zor","""Dünya'da özdeş iki yaydan birine üç portakallık bir file, ötekine tek portakal asılmıştır. Ay'daki yaylara ise henüz hiçbir şey asılmamıştır. Portakallar özdeştir, filenin ağırlığı önemsenmeyecektir.""",
[("Portakallar Ay'daki yaylara asılırsa iki yayın nasıl görüneceğini çiziniz.","Çizimde Ay'daki iki yay da Dünya'dakinden çok daha az uzamıştır; üç portakallık filenin yayı, tek portakalın yayından daha çok uzamıştır.",2,"Yayların Dünya'dakinden az uzadığını gösteren 1 puan; filenin yayını tek portakalınkinden daha uzun çizen 1 puan."),
("Çiziminizi kütle ve ağırlık kavramlarını kullanarak açıklayınız.","Portakalların kütlesi Ay'da değişmez ama ağırlıkları azalır, bu yüzden yaylar daha az uzar. Üç portakalın kütlesi büyük olduğundan ağırlığı Ay'da da tek portakaldan büyüktür.",2,"Yalnız Ay'da ağırlığın azaldığını ya da yalnız üç portakalın daha ağır olduğunu açıklayan cevap 1 puan.")],"P40")
o("grafik çizme","orta","""Bir laboratuvarda Ay'dan getirilen numunelerin kütlesi ile Dünya'daki ağırlığı arasındaki ilişki grafikle gösterilmiştir. Aynı numunelerin Ay'daki ağırlığı, Dünya'dakinin yaklaşık altıda biridir.""",
[("Kütlesi 6 kg olan numunenin Dünya'daki ve Ay'daki ağırlığını bulunuz.","Dünya'da 60 N (grafikten), Ay'da 60 : 6 = 10 N.",2,"60 N 1 puan, 10 N 1 puan; Ay için kütleyi 6'ya bölüp 1 N yazan cevap yalnız Dünya değerinden puan alır."),
("Ay için çizilecek çizgiyi grafiğe ekleyip iki çizginin farkını yazınız.","Ay çizgisi 0'dan başlar, 6 kg'da 10 N'dan geçer ve Dünya çizgisinin altında kalır. Aynı kütlede Ay'daki ağırlık daha küçüktür.",2,"Çizgiyi doğru çizen 1 puan, aynı kütlede ağırlığın küçük olduğunu yazan 1 puan; Dünya çizgisinin üstüne çizen cevap çizimden puan alamaz.")],"P41")
o("çizimi değerlendirme","orta","""On yaşındaki bir çocuk, Uzay Haftası için bir çaydanlığın Dünya'daki ve Ay'daki ölçümünü gösteren iki bölümlü bir poster yapmıştır. İki bölümde de aynı çaydanlık ve aynı metal bloklar vardır.""",
[("Posterin Ay bölümündeki bilimsel hatayı açıklayınız.","Terazi Ay'da eğik çizilmiştir; oysa dengede kalmalıdır. Çaydanlığın ve blokların kütleleri Ay'da değişmez, ağırlıkları da aynı oranda azalır.",3,"Terazinin dengede olması gerektiğini yazan 1 puan; kütlelerin değişmediğini yazan 1 puan; iki kefede ağırlığın aynı oranda azaldığını yazan 1 puan."),
("Ay'da ağırlığın azaldığını doğru gösterecek yeni bir poster çizimi öneriniz.","Aynı çaydanlık Dünya'da ve Ay'da özdeş dinamometrelere (ya da yaylara) asılı çizilir; Ay'daki yay daha az uzar.",2,"Dinamometre ya da yay kullanılmasını öneren 1 puan, Ay'da uzamanın daha az olacağını belirten 1 puan.")],"P42")
o("araştırma sorusu yazma","kolay","""Bir sınıf, dağ eteğindeki okullarında aynı taşı dinamometreyle ölçmüştür. Öğrenciler, taş dağın tepesinde ölçülürse sonucun çok az farklı çıkabileceğini öğrenmiş ve bunu araştırmak istemiştir.""",
[("Sınıfın araştırabileceği bir soru yazınız.","Örnek: Aynı taşın ağırlığı dağın eteğinde ve tepesinde aynı mıdır? (Yükseklik arttıkça taşın ağırlığı nasıl değişir?)",2,"Ağırlıktan söz edip yer ya da yükseklik değişimini belirtmeyen soru 1 puan."),
("Bu araştırmada aynı tutulması gereken iki şeyi nedeniyle yazınız.","Aynı taş kullanılmalıdır; başka taşın kütlesi farklı olabilir. Aynı dinamometre kullanılmalıdır; araç değişirse fark araçtan gelebilir.",2,"Aynı tutulacak iki şeyi yazıp nedenini belirtmeyen ya da yalnız birini nedeniyle yazan cevap 1 puan.")])
