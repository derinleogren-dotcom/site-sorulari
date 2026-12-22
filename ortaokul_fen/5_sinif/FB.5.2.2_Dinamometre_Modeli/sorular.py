KOD="FB.5.2.2"; AD="Basit araç gereçle bilimsel bir dinamometre modeli oluşturabilme"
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
def virgul(ax): ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v,_: vir(round(v,3))))
# ---- kodla çizilen görseller
CIZ["P02"]=tab(["Düzenek","Lastiğin kalınlığı","Lastiğin boyu","Asılan yük"],[["K","ince","10 cm","2 N"],["L","kalın","10 cm","2 N"],["M","kalın","20 cm","2 N"],["N","ince","10 cm","5 N"]])
def _c2(ax):
    ax.plot(range(8),[0,2,4,6,8,10,13,17],"-o",c=MV); ax.set_xticks(range(8)); ax.set_yticks(range(0,19,2)); ax.grid(alpha=.35); sade(ax)
    ax.set_xlabel("Asılan yük (N)",fontsize=10); ax.set_ylabel("Yayın uzaması (cm)",fontsize=10)
CIZ["P04"]=(_c2,(5,3.4))
CIZ["P05"]=tab(["Şerit","1 N ile uzama","5 N ile uzama","Yük alınınca"],[["K","6 cm","32 cm","eski boyuna döner"],["L","3 cm","16 cm","eski boyuna döner"],["M","fark edilmez","1 cm","eski boyuna döner"],["N","3 cm","15 cm","uzun kalır"]])
def _c4(ax):
    bos(ax,(0,9),(-.6,9.2)); ax.set_aspect("auto")
    ax.add_patch(Rectangle((.6,.2),1.2,8.2,fc="#fff6d6",ec="k"))
    Y=lambda c: 8.2-(c)*.48
    for c in range(0,17):
        b=c%5==0; ax.plot([1.8-(.55 if b else .3),1.8],[Y(c)]*2,c="k",lw=1)
        if b: ax.text(1.1,Y(c),str(c),ha="right",va="center",fontsize=10)
    ax.text(1.2,8.65,"cm",ha="center",fontsize=10)
    for x,c,yk in ((3.2,None,"Yük yok"),(5.2,11,"3 N yük"),(7.2,15,"5 N yük")):
        ax.text(x+.4,8.65,yk,ha="center",fontsize=10,weight="bold")
        if c is None:
            ax.add_patch(Rectangle((x-.35,Y(16)),1.5,Y(0)-Y(16),fc="#e6e6e6",ec=GR,ls="--")); ax.text(x+.4,Y(8),"kayıt\nsilinmiş",ha="center",va="center",fontsize=9.5)
        else:
            ax.plot([x+.4]*2,[8.3,Y(c)],c=KR,lw=3); ax.add_patch(matplotlib.patches.Polygon([(x-.1,Y(c)),(x+.5,Y(c)+.22),(x+.5,Y(c)-.22)],fc="k"))
            ax.plot([1.8,x-.1],[Y(c)]*2,":",c=GR,lw=1.2)
CIZ["P07"]=(_c4,(5.2,4))
CIZ["P08"]=tab(["Adım","Yapılan iş"],[["1","Lastiğin üst ucunu mukavvaya sabitledim."],["2","Boş bardak dururken göstergenin hizasına 0 yazdım."],["3","1 N'lik yükü koydum; bardak sallanırken 1 yazdım."],["4","İkinci 1 N'lik yükü ekledim; bardak durunca 2 yazdım."]],gen=(5.8,2.1),fs=9.5)
def _c6(ax):
    v=[2,2,2.1,2.3,2.6]; ax.bar(range(1,6),v,color="#8fb7e3",ec="k",width=.6); ax.plot([.4,5.38],[2,2],c=KR,ls="--",lw=1.2); virgul(ax); ax.set_ylim(0,3.2); ax.set_xlim(.4,6.4)
    for i,a in enumerate(v,1): ax.text(i,a+.07,vir(a),ha="center",fontsize=10)
    ax.text(5.42,2,"asılan\nyük",color=KR,fontsize=9.5,va="center"); ax.set_xticks(range(1,6)); ax.set_xlabel("Hafta",fontsize=10); ax.set_ylabel("Modelden okunan (N)",fontsize=10); sade(ax)
CIZ["P10"]=(_c6,(5,3))
def _c7(ax):
    bos(ax,(-.6,9.6),(-.6,9.4)); ax.set_aspect("auto"); Y=lambda c:8-c
    for c in range(0,9): ax.plot([.5,.8],[Y(c)]*2,c="k",lw=1); ax.text(.35,Y(c),str(c),ha="right",va="center",fontsize=9.5)
    ax.plot([.8,.8],[0,8],c="k"); ax.text(.4,8.6,"cm",ha="center",fontsize=10)
    for x,ad,p in ((1.8,"K",[0,1,2,3,4]),(3.8,"L",[0,2,4,6,8]),(5.8,"M",[0,1,3,6]),(7.8,"N",[2,4,6,8])):
        ax.add_patch(Rectangle((x-.5,-.5),1.4,9,fc="#f3e3c3",ec="k")); ax.text(x+.2,8.8,ad,ha="center",fontsize=12,weight="bold")
        for i,c in enumerate(p): ax.plot([x-.5,x+.1],[Y(c)]*2,c="k",lw=1.6); ax.text(x+.45,Y(c),str(i),va="center",ha="center",fontsize=11)
CIZ["P12"]=(_c7,(5,4))
def _c8(ax):
    for ad,x,y,s,c in (("K",[0,1,2,3],[0,4,8,12],"-o",KR),("L",[0,1,2,3,4,5,6],[0,2,4,6,8,10,12],"--s",MV),("M",[0,2,4,6],[0,1,2,3],"-.^",YS)):
        ax.plot(x,y,s,c=c); ax.text(x[-1]+.12,y[-1],ad,fontsize=12,weight="bold",va="center")
    ax.set_xlim(0,6.7); ax.set_yticks(range(0,14,2)); ax.grid(alpha=.35); sade(ax); ax.set_xlabel("Uygulanan kuvvet (N)",fontsize=10); ax.set_ylabel("Uzama (cm)",fontsize=10)
CIZ["P13"]=(_c8,(5,3.2))
def _c9(ax):
    D=[("1. grup",[3.0,3.1,2.9,3.0,3.0]),("2. grup",[4.0,4.1,4.0,3.9,4.0]),("3. grup",[2.0,3.4,4.1,2.6,3.5])]
    ax.plot([.5,3.7],[3,3],c=KR,ls="--",lw=1.4); ax.text(3.75,3,"asılan\nyük",color=KR,va="center",fontsize=9.5)
    for i,(a,v) in enumerate(D): ax.scatter([i+1+d for d in (-.24,-.12,0,.12,.24)],v,s=45,marker="osD"[i],color="#444",zorder=3)
    ax.set_xticks([1,2,3],[a for a,_ in D],fontsize=10); ax.set_xlim(.5,4.5); ax.set_ylim(0,5); ax.set_ylabel("Ölçülen değer (N)",fontsize=10); ax.grid(axis="y",alpha=.35); sade(ax)
CIZ["P15"]=(_c9,(5,3))
def _c10(ax):
    bos(ax,(0,7),(-.4,4.6)); ax.set_aspect("auto"); ax.add_patch(Rectangle((1.8,-.2),2,4.6,fc="#f3e3c3",ec="k")); Y=lambda n:4.1-n*.65
    for i in range(0,13):
        n=i/2; b=i%4==0; ax.plot([1.8,2.7 if b else 2.3],[Y(n)]*2,c="k",lw=2 if b else 1.2)
        if b: ax.text(3.1,Y(n),f"{n:g} N",va="center",fontsize=11)
    ax.add_patch(matplotlib.patches.Polygon([(1.75,Y(3.5)),(1.05,Y(3.5)+.16),(1.05,Y(3.5)-.16)],fc=KR)); ax.text(.95,Y(3.5),"gösterge",ha="right",va="center",fontsize=9.5)
CIZ["P17"]=(_c10,(4,3.8))
def _c11(ax):
    bos(ax,(0,10),(0,5)); ax.set_aspect("auto")
    for (x,y),h,tx in (((.1,2.7),"K","Modeli değeri bilinen\nyüklerle dene."),((5.1,2.7),"L","Sorunu ve\nsınırlılıkları belirle."),((.1,.2),"M","Sonuçlara göre modeli\ndeğiştir, yeniden dene."),((5.1,.2),"N","Malzemeyi seç,\nmodeli çiz ve kur.")):
        ax.add_patch(matplotlib.patches.FancyBboxPatch((x+.1,y),4.5,1.9,boxstyle="round,pad=0.05",fc="#eef4fb",ec=MV)); ax.text(x+.5,y+.95,h,fontsize=15,weight="bold",va="center",ha="center",color=MV); ax.text(x+2.75,y+.95,tx,fontsize=9.5,va="center",ha="center")
CIZ["P18"]=(_c11,(5.8,2.8))
def _c12(ax):
    bos(ax,(0,12),(0,7)); ax.set_aspect("auto")
    def k(x,y,s,w=5.4): ax.add_patch(matplotlib.patches.FancyBboxPatch((x-w/2,y-.7),w,1.4,boxstyle="round,pad=0.05",fc="#eef4fb",ec=MV)); ax.text(x,y,s,ha="center",va="center",fontsize=9.5)
    k(6,6.1,"Esnemeyen bir ip, modelde\nlastiğin görevini yapabilir.",6.6); k(3,3.5,"Kalın lastik, ince lastikten\ndaha kolay uzar."); k(9,3.5,"Ölçek, değeri bilinen\nkuvvetlerle işaretlenir.")
    for a,b,h in (((5,5.35),(3.2,4.3),"D"),((7,5.35),(8.8,4.3),"Y"),((2.4,2.7),(1.5,1.1),"D"),((3.6,2.7),(4.5,1.1),"Y"),((8.4,2.7),(7.5,1.1),"D"),((9.6,2.7),(10.5,1.1),"Y")):
        ok(ax,a,b); ax.text((a[0]+b[0])/2+(-.4 if b[0]<a[0] else .4),(a[1]+b[1])/2+.05,h,fontsize=11,weight="bold",ha="center",va="center")
    for i,x in enumerate((1.5,4.5,7.5,10.5),1): ax.text(x,.6,f"{i}. çıkış",ha="center",fontsize=10.5,weight="bold")
CIZ["P20"]=(_c12,(6,3.4))
def _c13(ax):
    x=np.arange(4); a=[1.0,.8,.5,.2]; b=[.5,.2,.1,.4]
    ax.bar(x-.19,a,.36,color="#c9d6e8",ec="k",label="Yenilemeden önce"); ax.bar(x+.19,b,.36,color=MV,ec="k",hatch="//",label="Yenilemeden sonra")
    for i in range(4): ax.text(i-.19,a[i]+.02,vir(a[i]),ha="center",fontsize=9.5); ax.text(i+.19,b[i]+.02,vir(b[i]),ha="center",fontsize=9.5)
    ax.set_xticks(x,list("KLMN"),fontsize=11); ax.set_ylim(0,1.35); virgul(ax); ax.set_ylabel("Ölçme hatası (N)",fontsize=10); ax.set_xlabel("Model",fontsize=10); ax.legend(fontsize=9,ncol=2,loc="upper center",frameon=False); sade(ax)
CIZ["P22"]=(_c13,(5.4,3.2))
CIZ["P23"]=tab(["Kontrol ölçütü","K","L","M"],[["Esnek parça var.","evet","evet","evet"],["Gösterge var.","evet","evet","hayır"],["Yük yokken 0 gösteriyor.","evet","hayır","evet"],["Çizgiler bilinen yüklerle bulundu.","hayır","evet","evet"]],gen=(5.8,2.2))
def _c15(ax):
    x=np.arange(4); ax.bar(x-.19,[10]*4,.36,color="#e2e2e2",ec="k",label="Yük asılmadan önce"); ax.bar(x+.19,[10,10,11,13],.36,color="#e8a87c",ec="k",hatch="..",label="Yük alındıktan sonra")
    for i,v in enumerate([10,10,11,13]): ax.text(i-.19,10.2,"10",ha="center",fontsize=9.5); ax.text(i+.19,v+.2,str(v),ha="center",fontsize=9.5)
    ax.set_xticks(x,["2 N","4 N","6 N","8 N"],fontsize=10); ax.set_ylim(0,17); ax.set_xlabel("Bir gün asılı kalan yük",fontsize=10); ax.set_ylabel("Yüksüz lastiğin boyu (cm)",fontsize=10); ax.legend(fontsize=9,frameon=False,loc="upper left",ncol=2); sade(ax)
CIZ["P25"]=(_c15,(5.4,3.3))
def _c16(ax):
    bos(ax,(0,12),(-.2,8.6)); ax.set_aspect("auto")
    for x,ad,c,kal in ((1.7,"Tek lastik",4,1),(5.9,"Yan yana iki lastik",2,2),(10.1,"Uç uca iki lastik",8,3)):
        ax.text(x,8.1,ad,ha="center",fontsize=10,weight="bold"); ax.plot([x-1,x+1],[7.5]*2,c="k",lw=4)
        if kal==1: ax.plot([x,x],[7.5,3.4],c=KR,lw=3); alt=3.4
        elif kal==2:
            for d in (-.35,.35): ax.plot([x+d,x+d],[7.5,3.9],c=KR,lw=3)
            ax.plot([x-.5,x+.5],[3.9]*2,c="k",lw=2); alt=3.9
        else: ax.plot([x,x],[7.5,5],c=KR,lw=3); ax.add_patch(Circle((x,4.9),.13,fc="k")); ax.plot([x,x],[4.8,2.6],c=KR,lw=3); alt=2.6
        ax.add_patch(Rectangle((x-.6,alt-1),1.2,1,fc="#ccd8e6",ec="k")); ax.text(x,alt-.5,"2 N",ha="center",va="center",fontsize=10); ax.text(x,.3,f"Uzama: {c} cm",ha="center",fontsize=10.5)
CIZ["P26"]=(_c16,(5.8,3.4))
def _c17(ax):
    bos(ax,(0,10),(-.3,6.6)); ax.set_aspect("auto"); Y=lambda n:5.2-n*.95
    for x,ad,n in ((2.4,"Bardak boşken",1),(7.2,"Taş bardaktayken",4)):
        ax.add_patch(Rectangle((x-.7,0),1.9,5.6,fc="#f3e3c3",ec="k")); ax.text(x+.2,6.1,ad,ha="center",fontsize=10.5,weight="bold")
        for i in range(6): ax.plot([x-.7,x-.1],[Y(i)]*2,c="k",lw=1.4); ax.text(x+.45,Y(i),f"{i} N",va="center",ha="center",fontsize=10)
        ax.add_patch(matplotlib.patches.Polygon([(x-.75,Y(n)),(x-1.5,Y(n)+.25),(x-1.5,Y(n)-.25)],fc=KR))
CIZ["P28"]=(_c17,(5,3.3))
CIZ["P30"]=tab(["Asılan yük","0 N","1 N","2 N","3 N","4 N","5 N"],[["Göstergenin yeri","4 cm","6 cm","8 cm","11 cm","12 cm","14 cm"]],gen=(5.9,1.1),olcek=2.1)
def _c19(ax):
    bos(ax,(-1.1,17.5),(-1.6,2.6)); ax.set_aspect("auto"); ax.add_patch(Rectangle((-.9,0),18.1,1.6,fc="#f3e3c3",ec="k"))
    p=[0,2,5,9,14]
    for i,c in enumerate(p): ax.plot([c,c],[0,.8],c="k",lw=2); ax.text(c,1.2,f"{i} N",ha="center",va="center",fontsize=10.5)
    for a,b in zip(p,p[1:]):
        ax.annotate("",(b,-.45),(a,-.45),arrowprops=dict(arrowstyle="<->",lw=1)); ax.text((a+b)/2,-1.15,f"{b-a} cm",ha="center",fontsize=10)
CIZ["P31"]=(_c19,(5.8,1.7))
# OYSS
CIZ["P36"]=tab(["Malzeme","Fiyatı","Özelliği"],[["Kalın paket lastiği","5 TL","5 N ile 4 cm uzar"],["İnce lastik","3 TL","2 N ile kopar"],["Naylon ip","4 TL","uzamaz"],["Çelik yay","30 TL","5 N ile 5 cm uzar"],["Mukavva, bardak, ataş","12 TL","takım hâlinde satılır"]],gen=(5.8,2.5))
def _c37(ax):
    ax.plot([0,1,2,3,4,5],[0,1.5,3,4.5,6,7.5],"-o",c=MV); ax.plot([0,1,2,3,4,5],[0,1,2.5,5,9,14],"--s",c=KR); ax.text(5.12,7.5,"Yay",fontsize=11,va="center"); ax.text(5.12,14,"Lastik",fontsize=11,va="center")
    ax.set_xlim(0,5.9); ax.set_yticks(range(0,16,2)); ax.grid(alpha=.35); sade(ax); ax.set_xlabel("Asılan yük (N)",fontsize=10); ax.set_ylabel("Uzama (cm)",fontsize=10)
CIZ["P37"]=(_c37,(5,3.4))
CIZ["P39"]=tab(["Tarih","Bardak boşken","3 N'lik yükle"],[["2 Kasım","0 N","3,0 N"],["9 Kasım","0 N","3,0 N"],["16 Kasım","0,5 N","3,5 N"],["23 Kasım","1 N","4,0 N"]],gen=(5,2.2))
def _c40(ax):
    bos(ax,(-.6,10.6),(-.6,4.4)); ax.set_aspect("auto")
    for y,ad,p in ((2.6,"Zehra",[(0,"0"),(3,"1"),(6,"2"),(9,"3")]),(.2,"Ozan",[(0,"0"),(1,"1"),(2,"2"),(3,"3"),(4,"4"),(5,"5"),(6,"6"),(7,"7"),(8,"8"),(9,"9")])):
        ax.add_patch(Rectangle((-.4,y),10.6,1,fc="#f3e3c3",ec="k")); ax.text(-.4,y+1.2,f"{ad}'"+("nın" if ad=="Zehra" else "ın")+" şeridi (birimi N yazılmış)",fontsize=10)
        for c,e in p: ax.plot([c,c],[y,y+.4],c="k",lw=1.6); ax.text(c,y+.7,e,ha="center",va="center",fontsize=10.5)
    for c in range(0,10): ax.plot([c,c],[-.15,-.02],c=GR,lw=1)
    ax.text(4.9,-.5,"Alttaki ince çizgiler 1 cm aralıklıdır.",ha="center",fontsize=9,color="#444")
CIZ["P40"]=(_c40,(5.6,2.6))
def _c42(ax):
    ax.plot([.5,5.3],[2,2],c="k",ls="--",lw=1.2); ax.text(5.35,2,"gerçek\ndeğer",fontsize=9.5,va="center")
    ax.plot(range(1,6),[2.1,2,2,1.9,2],"o",c=MV,ms=8,label="Azra'nın modeli"); ax.plot(range(1,6),[1.2,2.7,2,2.9,1.4],"^",c=KR,ms=8,label="Kuzey'in modeli")
    ax.set_xlim(.5,6.3); ax.set_ylim(0,4.2); ax.set_xticks(range(1,6)); ax.set_xlabel("Deneme",fontsize=10); ax.set_ylabel("Okunan değer (N)",fontsize=10); ax.grid(alpha=.3); ax.legend(fontsize=9,loc="upper center",ncol=2,frameon=False); sade(ax)
CIZ["P42"]=(_c42,(5.2,3.2))
CIZ["P44"]=tab(["Ölçüt","1 puan","2 puan","3 puan"],[["Doğruluk\n(3 N'lik yükle)","hata 1 N\nya da çok","hata 1 N'dan az","hata yok"],["Sağlamlık\n(20 ölçümde)","parça koptu","parça gevşedi","değişmedi"],["Okunurluk","çizgi yok","çizgi var,\nsayı yok","çizgi ve\nsayı var"]],gen=(5.8,2.8),olcek=2.5,fs=9.5)
# ---- Gemini istemleri
GEM["P01"]=("""One single home-made force-measuring model, front view, filling the picture. A tall beige cardboard board hangs from a wall hook. From a push-pin at the top centre of the board hangs one red rubber band, vertical, slightly stretched. At the lower end of the rubber band a horizontal metal paper clip is attached, its tip pointing to the right. Right beside the paper-clip tip, a white paper strip is glued vertically on the board and carries ten plain, evenly spaced short black lines with nothing written next to them. Below the paper clip a small transparent plastic cup hangs on two threads and holds three glass marbles. Four small solid blue marker shapes, each connected by a thin straight leader line to one part: a STAR to the rubber band, a TRIANGLE to the paper clip, a CIRCLE to the white strip with lines, a SQUARE to the plastic cup. Each marker appears exactly once. No text, no letters, no numbers, no hands.""",[])
GEM["P03"]=("""A grid of four columns and two rows with thin grey dividers. Each column shows one material hanging from the same kind of nail. Top row: a hand pulls the lower end of the material downward. Bottom row: the same material after the hand has let go. All four materials have exactly the same original length, shown by one pale horizontal dashed line across the whole bottom row. Column 1: a strip of green modelling clay; top: visibly longer and thinner; bottom: stays long and thin, ending well below the dashed line. Column 2: a steel coil spring; top: visibly stretched, coils apart; bottom: exactly back at the dashed line, coils close together. Column 3: a thick white cotton string; top: same length as the dashed line, not stretched; bottom: same length. Column 4: a strip of thin transparent plastic bag; top: visibly longer; bottom: stays long and wrinkled, ending clearly below the dashed line. No text, no numbers, no arrows.""",["K","L","M","N"])
GEM["P06"]=("""Two panels side by side showing the very same home-made model from the front at the same scale: a cardboard board fixed to a wall, a blue rubber band hanging from its top, a small pointer made of a matchstick at the end of the rubber band, a white strip with ten evenly spaced plain lines glued to the board, and a yellow paper cup hanging below. Panel 1: the cup is empty; the rubber band is short and the matchstick points at the first line from the top. Panel 2: a small wooden toy car sits in the cup; the rubber band is twice as long and clearly thinner, the matchstick points at the sixth line, the cup hangs lower. The board, the strip and its lines are at exactly the same place in both panels. No text, no numbers, no arrows, no hands.""",["1","2"])
GEM["P09"]=("""Two panels side by side. Left panel: a traditional metal hand-held spring scale used at markets, front view, with a ring at the top, a slim metal body cut open at the front so that the steel coil spring inside is visible, a small red pointer moving along a slot with plain unlabelled lines, and a hook at the bottom carrying a net bag of onions. Four small blue marker shapes with thin leader lines: STAR to the coil spring, TRIANGLE to the red pointer, CIRCLE to the unlabelled lines, SQUARE to the hook. Right panel: a home-made model on a wooden ruler: a rubber band hangs from the top of the ruler, a drinking-straw piece stuck to its lower end serves as pointer, the ruler carries a paper strip with plain lines, and a small basket made of a bottle cap hangs below. No markers in the right panel. No text, no letters, no numbers, no people.""",["El kantarı","Öğrenci modeli"])
GEM["P11"]=("""Three panels side by side, each a side view of the same home-made spring model standing vertically at the left edge: a spring, a horizontal pointer, and a vertical strip with plain lines a few centimetres BEHIND the pointer. In each panel the head of the same girl with a ponytail is seen in profile at the right, looking at the pointer, and a thin dashed line of sight runs from her eye past the tip of the pointer to the strip. Panel 1: her eye is clearly higher than the pointer, the dashed line slopes downward and meets the strip two lines BELOW the pointer level. Panel 2: her eye is exactly level with the pointer, the dashed line is horizontal and meets the strip at the pointer level. Panel 3: her eye is clearly lower than the pointer, the dashed line slopes upward and meets the strip two lines ABOVE the pointer level. Model identical in all panels. No text, no numbers.""",["1","2","3"])
GEM["P14"]=("""One side-view scene. A home-made rubber-band model hangs from the edge of a bookshelf: cardboard strip with plain evenly spaced lines, a rubber band, a pointer made from a toothpick and a large paper cup. A smooth grey stone is in the cup. The bottom of the cup rests completely on the seat of a stool standing below, the two threads that hold the cup are visibly slack and curved, and the rubber band is almost unstretched, the pointer near the first line. The rest of the room is plain. No people, no text, no numbers, no arrows.""",[])
GEM["P16"]=("""Two panels side by side, front view, same home-made model made of a long narrow cardboard box lid, a steel spring, a cork pointer and a hanging bag with the same red apple. Panel 1: the box lid hangs tilted about thirty degrees to the side; the spring hangs vertically, leans on the raised side edge of the lid and is bent where it touches the edge; the cork is pressed against that edge; the spring is only a little stretched. Panel 2: the box lid hangs exactly vertical; the spring hangs freely in the middle without touching any edge and is stretched about twice as much. A plain strip with lines is glued inside the lid in both panels. No text, no numbers, no arrows, no hands.""",["1","2"])
GEM["P19"]=("""Three panels side by side, front view. In each panel a rubber band hangs from an identical nail and carries an identical closed opaque brown cloth bag. Before loading all bands had the same length. In all three panels the rubber bands are now stretched to EXACTLY the same length, so the three bags hang at exactly the same height. The only difference is the band: panel 1 a very thin orange band, panel 2 a band about three times thicker, panel 3 a very wide and thick band about six times thicker. The bags are the same size and closed, so the contents cannot be seen. No text, no numbers, no arrows, no hands.""",["K","L","M"])
GEM["P21"]=("""Two panels side by side showing a pushing-type force model in front view. A transparent plastic tube stands upright on a table; inside it, at the bottom, stands a small coil spring from a ball-point pen; a wooden stick with a flat round button on top rests on the spring; the top end of the spring carries a thin red ring that is visible through the tube. A blank white paper strip without any lines is stuck along the tube. Panel 1: nobody touches the stick; the spring is long and the red ring is high in the tube. Panel 2: a fingertip presses the button downward; the spring is squeezed to about half its length and the red ring is low in the tube. The tube and the strip are the same in both panels. No text, no numbers, no lines on the strip, no arrows.""",["1","2"])
GEM["P24"]=("""One home-made model, front view. A wooden stand holds a hanging steel spring at the left side; from the spring hangs a small bucket with five hazelnuts. About ten centimetres to the right of the spring stands a separate vertical white strip fixed on the same stand, with evenly spaced plain lines. Between the lower end of the spring and the strip there is only empty space: no pointer, no clip, no stick, no thread. The spring hangs freely and does not touch anything. No text, no numbers, no arrows, no hands.""",[])
GEM["P27"]=("""Three panels side by side, the same red rubber band hanging from the same nail, front view, one pale horizontal dashed line across all panels at the original lower end of the band. Panel 1: nothing hangs on it; the band ends exactly at the dashed line, smooth and shiny. Panel 2: a big full school backpack hangs on it; the band is stretched extremely long and very thin. Panel 3: the backpack has been removed; the band hangs loose, clearly longer than in panel 1, ending well below the dashed line, with tiny cracks on its surface. No text, no numbers, no arrows, no hands.""",["1","2","3"])
GEM["P29"]=("""Two panels side by side, front view of the same model: a rubber band hangs from a hook and carries a small bucket; next to the rubber band a thin white string is tied between the SAME hook and the SAME bucket handle. Panel 1: three walnuts in the bucket; the rubber band is moderately stretched and straight, the white string is longer than the band and hangs in a loose curve. Panel 2: the bucket is full of stones; the bucket hangs lower, the rubber band is stretched further, and the white string is now completely straight and tight, exactly as long as the stretched band. No text, no numbers, no arrows, no hands.""",["1","2"])
GEM["P32"]=("""Two panels side by side, front view of the same model made on a cereal-box cardboard. A spring hangs from the top. A pointer cut from red paper is attached to the lower end of the spring. A narrow white strip with evenly spaced plain lines is ALSO tied with thread to the lower end of the spring, hanging next to the pointer and not glued to the cardboard. Panel 1: an empty small net bag hangs from the spring; the red pointer is level with the third line of the strip. Panel 2: two lemons in the net bag; the spring is clearly longer; pointer AND strip have moved down together, and the red pointer is still level with the third line of the strip. No text, no numbers, no arrows, no hands.""",["1","2"])
GEM["P33"]=("""Two panels side by side, each showing one finished home-made model lying ready, front view. Both have the same cardboard body, the same rubber band, the same paper-clip pointer and the same strip with plain lines. Panel 1: at the lower end of the rubber band hangs an open paper cup on threads. Panel 2: at the lower end of the rubber band there is a strong bent-wire hook instead of a cup, and at the top of the cardboard there is a loop of cord to hold with the hand. Below both panels, one wide strip shows a closed wooden desk drawer with a ring-shaped metal handle. No text, no numbers, no arrows, no people.""",["1. model","2. model"])
GEM["P34"]=("""Two panels side by side with the same spring model and the same pear hanging in a net. Panel 1: a boy holds the top of the model in his raised hand; faint ghost outlines to the left, right, above and below show that the pear and the pointer keep swinging and bouncing. Panel 2: the top of the same model is tied to a firm metal bar between two chairs, the pear hangs completely still, no ghost outlines, and the boy stands next to it with his hands at his sides, looking at the pointer at eye level. No text, no numbers, no arrows.""",["1","2"])
GEM["P35"]=("""One home-made model with construction mistakes, front view. A rubber band hangs from a nail on a wall. A cardboard piece with plain lines is fastened beside it but it hangs crooked, tilted about twenty-five degrees. The lines on it are clearly unevenly spaced: some very close together, some far apart. At the lower end of the rubber band there is no pointer at all. A large mug is tied to the rubber band, and the bottom of the mug stands on a wooden box, its thread slack. No text, no numbers, no arrows, no hands.""",[])
GEM["P38"]=("""Two panels side by side: an early and an improved version of the same student model, both carrying the same small green bottle. Panel 1: a hand holds the top end; a single very thin rubber band is stretched so far that the bottle hangs below the end of the lined strip; there is no pointer. Panel 2: the model is hung on a fixed wall hook; two identical rubber bands side by side are stretched only half as far; a bright toothpick pointer is attached to their lower end and points to a line in the middle of the strip; the bottle hangs freely. The strip with plain lines is identical in both panels. No text, no numbers, no arrows.""",["İlk model","Yenilenen model"])
GEM["P41"]=("""A tidy top-down view of recyclable household items on a light table, each item exactly once and not overlapping: an empty tall milk carton, the coil spring of a broken ball-point pen, two wide rubber bands, a yoghurt cup, a piece of string, a wooden ice-cream stick, a metal paper clip, a marker pen, and a transparent bag with ten identical glass marbles. No assembled model, no ruler, no text, no numbers, no hands.""",[])
GEM["P43"]=("""Two panels side by side on the same green hill. In both panels the same girl holds the string of the same red diamond-shaped kite, and between her hand and the string there is the same small home-made model: a rubber band with a paper-clip pointer on a short cardboard strip with plain lines. Each panel has a large round zoom inset of this model. Panel 1: grass almost upright, the kite is low, the rubber band in the inset is short and the pointer is at the second line. Panel 2: grass strongly bent by the wind, the kite is high with a tight string, the rubber band in the inset is long and the pointer is past the last line, beyond the end of the strip. No text, no numbers, no arrows.""",["Sabah","Öğleden sonra"])
GEM["P45"]=("""Two panels side by side, front view. In each panel a coil spring with the same number of coils and the same original length hangs from an identical bar and carries an identical small bucket with exactly four identical glass marbles. Panel 1: the spring is made of thin wire and is stretched a lot, its coils far apart. Panel 2: the spring is made of wire about three times thicker and is stretched only slightly, its coils close together. The buckets therefore hang at clearly different heights. No text, no numbers, no arrows, no hands.""",["K yayı","L yayı"])
# ---- TEST 1-25
t("model-gerçek eşleme","görselli","KG12","kolay","""Yağız, bilim şenliği için evdeki malzemelerle bir dinamometre modeli yapmış ve modelin dört parçasını şekillerle işaretlemiştir.

**Kuvvet uygulanınca uzayıp kuvvet kalkınca eski hâline dönen parça hangi şekille işaretlenmiştir?**""",
["Yıldız","Üçgen","Daire","Kare"],[None,"Üçgen ataşı gösterir; ataş uzamaz, yalnızca değerin okunacağı yeri belirtir.","Daire çizgili şeridi gösterir; şerit ölçektir ve ölçüm sırasında boyu değişmez.","Kare bardağı gösterir; bardak yükü taşır, esneyerek ölçüm yapmaz."],
"Uzayıp eski hâline dönen parça esnek olan parçadır. Modelde yıldızın çizgisi lastiğe gitmektedir; lastik, yük asılınca uzar ve yük alınınca kısalır. Ataş gösterge, şerit ölçek, bardak ise yükün konduğu yerdir.","P01","Öğrenci hangi şeklin hangi parçayı gösterdiğini yalnız görselden alır.",sira=True)
t("deney tasarımı","tablolu","KG11","orta","""Dinamometre modeli için lastik seçen bir grup, lastiğin kalınlığının uzamayı etkileyip etkilemediğini merak ediyor. Bunun için dört düzenek hazırlıyor.

**Grup, yalnızca kalınlığın etkisini görmek için tablodaki hangi iki düzeneği karşılaştırmalıdır?**""",
["K ve L","K ve N","L ve M","M ve N"],[None,"K ile N'de lastikler aynı kalınlıktadır; değişen asılan yüktür.","L ile M'de iki lastik de kalındır; değişen lastiğin boyudur.","M ile N'de kalınlık, boy ve yük birlikte değişir; hangisinin etkili olduğu anlaşılmaz."],
"Kalınlığın etkisini görmek için yalnız kalınlık farklı, öteki koşullar aynı olmalıdır. K ve L'de lastiklerin boyu 10 cm, asılan yük 2 N'dur; biri ince, öteki kalındır. Diğer çiftlerde ya kalınlık aynıdır ya da birden çok koşul değişmiştir.","P02","Öğrenci düzeneklerin kalınlık, boy ve yük bilgisini yalnız tablodan alır.",sira=True)
t("karar verme","görselli","KG8","kolay","""Elif, modelinde kullanacağı esnek parçayı seçmek için dört malzemeyi önce çekiyor, sonra bırakıyor. Kesikli çizgi, malzemelerin çekilmeden önceki boyunu gösteriyor.

**Elif'in denemesine göre modelin esnek parçası olarak hangi malzeme seçilmelidir?**""",
["K","L","M","N"],["Oyun hamuru uzamış ama bırakılınca kısalmamıştır; gösterge sıfıra dönemez.",None,"Pamuk ip çekilince uzamamıştır; gösterge yer değiştirmez.","Poşet şeridi uzamış ama bırakılınca eski boyuna dönmemiştir."],
"Esnek parça iki koşulu birden sağlamalıdır: çekilince uzamalı, bırakılınca eski boyuna dönmelidir. Üst sırada K, L ve N uzamış; alt sırada bunlardan yalnız L kesikli çizgiye geri dönmüştür. L çelik yaydır ve modele uygundur.","P03","Öğrenci hangi malzemenin uzadığını ve eski boyuna döndüğünü yalnız görselden alır.",sira=True)
t("veri yorumlama","grafikli","KG3","orta","""Bora, bulduğu bir yayı dinamometre modelinde kullanmak istiyor. Yaya sırayla yükler asıyor ve yayın ne kadar uzadığını ölçüyor.

**Grafiğe göre Bora, ölçeğin çizgilerini en çok kaç N'a kadar eşit aralıklı çizebilir?**""",
["5","6","7","10"],[None,"5 N'dan 6 N'a geçişte uzama 2 cm değil 3 cm artar; bu artış da eşit sanılmıştır.","Grafikteki son noktayı ölçüm sınırı sayar, artışların eşitliğini denetlemez.","5 N'daki 10 cm'lik uzamayı kuvvet değeri olarak okur."],
"Çizgilerin eşit aralıklı olması için her 1 N'da uzamanın aynı miktarda artması gerekir. Grafikte 0'dan 5 N'a kadar uzama her seferinde 2 cm artar. 6 N'da artış 3 cm, 7 N'da 4 cm olur; bu yüzden eşit aralık 5 N'da biter.","P04","Öğrenci her yükteki uzama değerini yalnız grafikten okur.",sira=True)
t("karar verme","uzun şıklı","KG8","zor","""Ada'nın yapacağı model 0 ile 5 N arasındaki kuvvetleri ölçecek. Modelin arkasındaki şerit 20 cm uzunluğunda. Ada, denediği dört esnek şeridin sonuçlarını not ediyor.

**Tabloya göre Ada'nın seçimi ve gerekçesi hangisi olmalıdır?**""",
["L; uzaması rahat görüldüğü, şeride sığdığı ve eski boyuna döndüğü için","K; en çok uzayan şeridin çizgileri birbirinden en uzak olacağı için","M; en az uzayan şerit en dayanıklısı ve en doğru ölçeni olacağı için","N; 5 N'da şeride sığdığı ve 1 N'da L kadar uzadığı için"],[None,"K, 5 N'da 32 cm uzar; bu uzama 20 cm'lik şeride sığmaz.","M'nin 1 N'daki uzaması fark edilmez; küçük kuvvetler okunamaz.","N yük alınınca uzun kalır; gösterge sıfıra dönmediği için sonraki ölçümler yanlış olur."],
"Üç koşul birlikte aranır: uzama görülebilmeli, 5 N'da 20 cm'yi aşmamalı ve şerit eski boyuna dönmelidir. L, 1 N'da 3 cm, 5 N'da 16 cm uzar ve geri döner. K şeride sığmaz, M'nin uzaması fark edilmez, N ise uzun kalır.","P05","Öğrenci dört şeridin uzama ve geri dönme bilgisini yalnız tablodan alır.")
t("deney yorumlama","görselli","KG2","kolay","""Mina, modelindeki bardağa oyuncak arabasını koymadan önce ve koyduktan sonra modelinin fotoğrafını çekiyor. İki fotoğrafı yan yana getirip inceliyor.

**Araba bardağa konunca modelde değişen ve değişmeyen özellikler hangisinde doğru verilmiştir?**""",
["Değişen: lastiğin boyu — Değişmeyen: çizgilerin aralığı","Değişen: çizgilerin aralığı — Değişmeyen: lastiğin boyu","Değişen: çizgilerin sayısı — Değişmeyen: göstergenin yeri","Değişen: göstergenin yeri — Değişmeyen: lastiğin kalınlığı"],[None,"Uzayan parçayı şerit sanır; iki fotoğrafta da çizgiler aynı yerdedir.","Şeritte iki durumda da on çizgi vardır; yer değiştiren ise göstergedir.","Göstergenin yeri değişmiştir ama lastik uzarken aynı zamanda incelmiştir."],
"İki fotoğrafta mukavva, şerit ve şeridin çizgileri aynı kalmıştır. Araba konunca lastik uzayıp incelmiş, gösterge birinci çizgiden altıncı çizgiye inmiştir. Ölçüm, değişmeyen çizgilere bakılarak yapılır.","P06","Öğrenci iki durum arasındaki farkı yalnız görselden bulur.")
t("veri yorumlama","görselli","KG6","zor","""Modelini hazırlayan Tuna, göstergenin yerini cetvelle ölçüp not ediyor. Ancak yük yokken aldığı ilk kayıt silinmiştir. Yay, her 1 N'da eşit miktarda uzamaktadır.

**Çizimdeki öteki iki kayda göre "0" çizgisi cetvelin kaçıncı santimetresine çizilmelidir?**""",
["0","5","7","8"],["Sıfır çizgisini cetvelin başlangıcı ile aynı sanır; yayın yüksüz hâlde de bir boyu vardır.",None,"2 N'daki 4 cm'lik artışı 1 N'un artışı sanıp 11'den bir kez 4 çıkarır.","1 N'un 1 cm uzama yaptığını sanıp 11'den 3 çıkarır."],
"3 N'da gösterge 11 cm'de, 5 N'da 15 cm'dedir. 2 N'luk artış 4 cm uzama yaptığına göre 1 N, 2 cm uzama yapar. 3 N'un uzaması 6 cm'dir; yük yokken gösterge 11 − 6 = 5 cm'de durur.","P07","Öğrenci göstergenin 3 N ve 5 N'daki yerini yalnız çizimdeki cetvelden okur.",sira=True)
t("hata bulma","tablolu","KG4","orta","""Selin'in modeli 1 N'lik yükü ölçerken yanlış değer gösteriyor. Selin sorunu bulmak için ölçeği hazırlarken tuttuğu notlara dönüyor.

**Tablodaki notlara göre ilk hatalı adım hangisidir?**""",
["1. adım","2. adım","3. adım","4. adım"],["Lastiğin üst ucunun sabit olması gerekir; bu adım doğrudur.","Boş bardak da lastiği biraz uzatır; sıfırın bardak takılıyken yazılması doğrudur.",None,"İkinci yükte bardağın durması beklenmiştir; hata daha önce yapılmıştır."],
"Göstergenin yeri, bardak hareketsiz kalınca işaretlenmelidir. Selin 3. adımda bardak sallanırken 1 yazmıştır; gösterge o anda durması gereken yerde değildir. 2. adımda boş bardak dururken sıfır yazılmış, 4. adımda bardağın durması beklenmiştir.","P08","Öğrenci hangi adımda ne yapıldığını yalnız tablodaki notlardan öğrenir.",sira=True)
t("model-gerçek eşleme","görselli","KG12","orta","""Pazarda soğan satan dedesinin el kantarını inceleyen Kerem, pipet, tahta cetvel, lastik ve şişe kapağıyla kendi modelini yapıyor. Sonra kantarın işaretli parçalarını kendi modelindeki parçalarla eşleştiriyor.

**Aşağıdaki eşleştirmelerden hangisi doğrudur?**""",
["Yıldız: lastik — Üçgen: pipet parçası","Yıldız: pipet parçası — Üçgen: lastik","Daire: şişe kapağı — Kare: çizgili şerit","Daire: lastik — Kare: şişe kapağı"],[None,"Yıldız yayı, üçgen ibreyi gösterir; iki parçanın görevi yer değiştirmiştir.","Daire çizgileri, kare kancayı gösterir; ölçek ile taşıyan parça karıştırılmıştır.","Kare doğru eşleştirilmiştir ama daire çizgilerdir; karşılığı lastik değil çizgili şerittir."],
"Kantarda yıldız yayı, üçgen kırmızı ibreyi, daire çizgileri, kare kancayı gösterir. Modelde yayın görevini lastik, ibrenin görevini pipet parçası yapar. Çizgili şerit ölçeğin, şişe kapağı da kancanın karşılığıdır.","P09","Öğrenci işaretlerin kantarda hangi parçaları gösterdiğini yalnız görselden alır.")
t("kanıt seçme","uzun şıklı","KG18","zor","""Ege, lastikli modeline beş hafta boyunca her pazartesi aynı 2 N'lik yükü asıyor. Modelden okuduğu değerleri grafiğe işliyor.

**Grafikteki hangi kanıt, Ege'nin modelini yenilemesi gerektiğini gösterir?**""",
["Aynı yükte okunan değer üçüncü haftadan sonra 2 N'dan uzaklaşmıştır.","Okunan değerler beş hafta boyunca hep 2 N'un üzerinde kalmıştır.","Asılan yük haftalar geçtikçe büyüdüğü için sütunlar uzamıştır.","İlk iki haftada aynı değerin okunması lastiğin bozulduğunu gösterir."],[None,"İlk iki haftada tam 2 N okunmuştur; bu ifade grafikle uyuşmaz.","Yük her hafta aynıdır; değişen, modelin gösterdiği değerdir.","Aynı yükte aynı değerin okunması modelin düzgün çalıştığını gösterir."],
"Yük hep 2 N olduğuna göre model de hep 2 N göstermelidir. İlk iki hafta böyledir; üçüncü haftada 2,1 N, dördüncüde 2,3 N, beşincide 2,6 N okunmuştur. Lastik gevşediği için lastiği değiştirip ölçeği yeniden hazırlamak gerekir.","P10","Öğrenci haftalara göre okunan değerleri yalnız grafikten alır.")
t("neden-sonuç","görselli","KG16","orta","""Asya, modelindeki göstergeyi üç farklı yükseklikten bakarak okuyor. Yük aynı olduğu hâlde her seferinde başka bir çizgi görüyor. Şeritteki sayılar yukarıdan aşağıya doğru büyümektedir.

**Çizimdeki bakış çizgilerine göre Asya, gerçek değerden daha büyük değeri hangi durumda okur?**""",
["Yalnız 1","Yalnız 2","Yalnız 3","1 ve 3"],[None,"2. durumda göz gösterge ile aynı hizadadır; gerçek değer okunur.","3. durumda bakış çizgisi göstergenin üstündeki çizgiye gider; daha küçük değer okunur.","İki durumda da okuma yanlıştır ama 3. durumda değer büyük değil küçük çıkar."],
"Sayılar aşağı doğru büyüdüğü için bakış çizgisi göstergenin altındaki bir çizgiye giderse büyük değer okunur. 1. durumda göz yukarıdadır ve çizgi göstergenin altına ulaşır. 3. durumda ise üstteki çizgi görülür; doğru okuma 2. durumdadır.","P11","Öğrenci bakış çizgisinin şeride nerede ulaştığını yalnız görselden görür.",sira=True)
t("veri yorumlama","görselli","KG7","orta","""Bir yaya 1 N asılınca 2 cm, 2 N asılınca 4 cm, 3 N asılınca 6 cm uzadığı ölçülüyor. Bu yayla yapılacak model için dört öğrenci birer ölçek şeridi çiziyor. Yük yokken gösterge cetvelin 0 çizgisi hizasındadır.

**Yayın ölçümlerine uyan şerit hangisidir?**""",
["K","L","M","N"],["K'de çizgiler 1 cm aralıklıdır; 1 N'un 1 cm uzama yaptığı sanılmıştır.",None,"M'de aralıklar aşağı doğru açılmaktadır; oysa yay her 1 N'da eşit uzamıştır.","N'de aralıklar doğrudur ama sıfır çizgisi göstergenin yüksüz yerinden 2 cm aşağıdadır."],
"Yay her 1 N'da 2 cm uzadığı için çizgiler 0, 2, 4, 6 ve 8 cm'de olmalıdır. L şeridi bu yerleri gösterir. N'de çizgiler 2 cm aralıklı olsa da sıfır yanlış yerdedir; bu şeritle her ölçüm 1 N eksik çıkar.","P12","Öğrenci şeritlerdeki çizgilerin yerini yalnız çizimdeki cetvelden okur.",sira=True)
t("karar verme","grafikli","KG15","orta","""Zeynep'in modeli silgi, anahtar ve kalem gibi 1 N'dan küçük kuvvet uygulayan eşyaları karşılaştıracak. Zeynep, küçük farkların da şeritte kolay görülmesini istiyor.

**Grafikteki esnek parçalardan hangisi, hangi nedenle seçilmelidir?**""",
["K; küçük kuvvette bile çok uzadığı için","L; 6 N'a kadar düzgün uzadığı için","M; aynı kuvvette en az uzadığı için","M; en büyük kuvveti en az uzamayla ölçtüğü için"],[None,"Zeynep'in 6 N'a ihtiyacı yoktur; L aynı kuvvette K'nin yarısı kadar uzar.","Az uzayan parçada küçük kuvvetlerin farkı görülmez; amaç bunun tersidir.","Büyük kuvvet ölçmek amaç değildir; M 1 N'da yalnız yarım santimetre uzar."],
"Küçük farkların görülebilmesi için parça küçük kuvvette çok uzamalıdır. Grafikte 1 N'da K 4 cm, L 2 cm, M ise yalnız 0,5 cm uzar. K'nin ölçüm aralığı dardır ama eşyalar 1 N'dan küçük olduğu için bu sorun olmaz.","P13","Öğrenci parçaların aynı kuvvetteki uzamasını yalnız grafikten okur.")
t("hata bulma","görselli","KG17","kolay","""Umut, bahçede bulduğu taşı modelinin bardağına koyuyor. Taş elinde ağır geldiği hâlde gösterge neredeyse hiç inmiyor.

**Umut'un modelinde göstergenin inmemesinin nedeni aşağıdakilerden hangisidir?**""",
["Bardağın tabureye oturması","Göstergenin kürdandan yapılması","Şeritteki çizgilerin eşit aralıklı olması","Taşın bardağa göre küçük olması"],[None,"Kürdan hafif ve ince bir göstergedir; lastiğin uzamasını engellemez.","Eşit aralıklı çizgiler okumayı kolaylaştırır, uzamayı engellemez.","Taşın küçük olması önemli değildir; bardağı aşağı çeken kuvvet lastiğe ulaşmamaktadır."],
"Bardağın tabanı tabureye değmekte, bardağı tutan ipler gevşek durmaktadır. Taşı tabure taşıdığı için lastik çekilmemekte ve uzamamaktadır. Model yükseğe asılıp bardak serbest bırakılırsa gösterge iner.","P14","Öğrenci bardağın tabureye değdiğini ve iplerin gevşek olduğunu yalnız görselden görür.")
t("kanıt seçme","uzun şıklı","KG15","zor","""Üç grup, yaptıkları modelleri aynı 3 N'lik yükle beşer kez deniyor. Sınıf, sonuçlara bakarak her gruba bir yenileme önerisi verecek.

**Grafikteki ölçümlere göre 2. gruba verilecek en uygun öneri hangisidir?**""",
["Ölçümler birbirine yakın ama 1 N fazla; ölçek çizgilerini bilinen yüklerle yeniden belirleyin.","Ölçümler birbirinden çok farklı; gevşeyen parçaları sıkıca bağlayıp yeniden deneyin.","Ölçümler hem birbirine hem 3 N'a yakın; modelde değişiklik yapmanıza gerek yok.","Ölçümler birbirine yakın ama 1 N az; daha kolay uzayan bir lastik takın."],[None,"Birbirinden uzak ölçümler 3. grubundur; 2. grubun noktaları bir aradadır.","3 N çizgisine yakın olan 1. grubun ölçümleridir; 2. grup 4 N çevresinde ölçmüştür.","Değerler az değil fazladır; daha kolay uzayan lastik okunan değeri iyice büyütür."],
"2. grubun beş ölçümü 3,9 ile 4,1 N arasındadır; model her seferinde aynı sonucu verir ama yükün gerçek değeri 3 N'dur. Hata hep 1 N olduğuna göre sorun çizgilerin yerindedir. Bilinen yüklerle ölçeği yeniden hazırlamak bu kaymayı giderir.","P15","Öğrenci grupların ölçümlerini ve gerçek değerden farkını yalnız grafikten görür.")
t("neden-sonuç","görselli","KG5","orta","""Bir öğrenci aynı elmayı aynı modelle iki kez ölçüyor. İki ölçümde modelin asılışı farklı oluyor. Ekin, 1. ölçümde okunan değerin gerçeğinden farklı çıktığını söylüyor.

**1. ölçümde ne olmuştur?**""",
["Yay kenara sürtündüğü için az uzamış, okunan değer küçük çıkmıştır.","Yay kenara sürtündüğü için çok uzamış, okunan değer büyük çıkmıştır.","Kutu eğik durduğu için elmanın yaya uyguladığı kuvvet artmıştır.","Kutu eğik durduğu için şeridin çizgileri birbirine yaklaşmıştır."],[None,"Kenara değen yay daha çok değil daha az uzamıştır; iki yayın boyu karşılaştırılmamıştır.","Elma aynıdır; 1. ölçümde yay daha az uzadığı için artan bir kuvvetten söz edilemez.","Şerit kutuya yapışıktır; kutunun eğilmesi çizgilerin aralığını değiştirmez."],
"1. ölçümde kutu eğiktir; yay kutunun kenarına yaslanmış ve bükülmüştür. Kenar yayı tuttuğu için yay 2. ölçümdekinin yarısı kadar uzamıştır. Az uzama küçük değer okutur; model dik asılmalı ve yay serbest sarkmalıdır.","P16","Öğrenci yayın kenara değdiğini ve iki ölçümdeki uzama farkını yalnız görselden görür.")
t("veri yorumlama","görselli","KG7","kolay","""Çınar, okul çantasındaki kalem kutusunu dinamometre modeline asıyor. Modelin ölçeğinde bazı çizgilere sayı yazılmış, aradaki çizgiler boş bırakılmıştır.

**Çınar'ın ölçeğine göre kalem kutusunun uyguladığı kuvvet kaç N'dur?**""",
["2,3","3","3,5","5"],["2'den sonraki üç çizgiyi 0,3 olarak okur; bir aralığın değerini hesaplamaz.","2 çizgisinden sonra üç yerine iki aralık sayar.",None,"2'den sonraki her aralığı 1 N sayıp üç aralık ekler."],
"2 N ile 4 N arasında dört eşit aralık vardır. 4 − 2 = 2 N dörde bölününce bir aralık 0,5 N olur. Gösterge 2 N'un üç aralık altındadır: 2 + 3 · 0,5 = 3,5 N.","P17","Öğrenci göstergenin yerini ve ara çizgi sayısını yalnız çizimden alır.",sira=True)
t("süreç sıralama","görselli","KG17","kolay","""Bilim kulübü bir dinamometre modeli tasarlayacak. Kulüp öğretmeni, tasarım sürecinin dört basamağını kartlara yazıp karıştırıyor.

**Kartlardaki basamaklar hangi sırayla uygulanmalıdır?**""",
["L – N – K – M","L – K – N – M","N – L – K – M","N – K – L – M"],[None,"Model kurulmadan denenemez; K kartı N'den önce gelemez.","Sorun ve sınırlılıklar bilinmeden malzeme seçilemez; L en başta olmalıdır.","Hem sorunu belirlemek sona bırakılmış hem de malzeme gelişigüzel seçilmiştir."],
"Önce sorun ve sınırlılıklar belirlenir (L). Sonra uygun malzeme seçilir, model çizilip kurulur (N). Kurulan model bilinen yüklerle denenir (K); sonuçlara göre değiştirilip yeniden denenir (M).","P18","Öğrenci hangi harfin hangi basamağı anlattığını yalnız kartlardan öğrenir.")
t("karşılaştırma","görselli","KG6","zor","""Boyları eşit olan üç lastiğe içi görünmeyen birer torba asılıyor. Lastikler aynı maddeden yapılmıştır, yalnızca kalınlıkları farklıdır. Torbalar asıldıktan sonra lastiklerin boyları görseldeki gibi oluyor.

**Torbaların lastiklere uyguladığı kuvvetler için ne söylenebilir?**""",
["En büyük kuvveti M'deki torba uygulamaktadır.","En büyük kuvveti K'deki torba uygulamaktadır.","Üç torbanın uyguladığı kuvvet birbirine eşittir.","Torbaların içi görünmediği için kuvvetler karşılaştırılamaz."],[None,"İnce lastik kolay uzar; K'yi bu boya getirmek için küçük bir kuvvet yeterlidir.","Boyların eşitliğini kuvvetlerin eşitliği sanır; lastiklerin kalınlığını hesaba katmaz.","İçi görünmese de lastiğin kalınlığı ile uzaması birlikte bilgi verir."],
"Üç lastik de aynı boya kadar uzamıştır. Aynı maddeden ve aynı boydaki lastiklerden kalın olan daha zor uzar. En kalın lastik M'dir; onu ince lastik kadar uzatmak için en büyük kuvvet gerekir.","P19","Öğrenci lastiklerin kalınlığını ve eşit uzadığını yalnız görselden görür.")
t("genelleme","görselli","KG14","orta","""Fen dersinde her öğrenci, dinamometre modelleriyle ilgili bir ağaç etkinliği yapıyor. En üstteki kutudan başlanıyor; ifade doğruysa D, yanlışsa Y yolundan gidiliyor.

**Bütün kararları doğru veren bir öğrenci kaçıncı çıkışa ulaşır?**""",
["1","2","3","4"],["Hem esnemeyen ipin uygun olduğunu hem de kalın lastiğin kolay uzadığını doğru sayar.","İkinci kararı doğrudur ama ilk ifadeyi doğru sayarak yanlış yola girmiştir.",None,"İlk kararı doğrudur; ölçeğin bilinen kuvvetlerle işaretlenmesini ise yanlış saymıştır."],
"Esnemeyen ip uzamaz, bu yüzden lastiğin görevini yapamaz; ilk ifade yanlıştır ve Y yoluna gidilir. Sağdaki kutuda ölçeğin değeri bilinen kuvvetlerle işaretlendiği yazar; bu doğrudur. D yolu 3. çıkışa götürür.","P20","Öğrenci ifadeleri ve çıkış numaralarını yalnız ağaçtan okur.",sira=True)
t("model-gerçek eşleme","görselli","KG16","zor","""Nehir, tükenmez kalemden çıkardığı yayla parmağının itme kuvvetini ölçen bir model yapıyor. Tüpün üzerindeki şeride henüz çizgi çizmemiştir. Kırmızı halka gösterge olarak kullanılacaktır.

**Nehir ölçeğini nasıl hazırlamalıdır?**""",
["0'ı halkanın 1. durumdaki yerine yazmalı, sayıları aşağı doğru büyütmelidir.","0'ı halkanın 2. durumdaki yerine yazmalı, sayıları yukarı doğru büyütmelidir.","0'ı halkanın 1. durumdaki yerine yazmalı, sayıları yukarı doğru büyütmelidir.","0'ı tüpün en alt ucuna yazmalı, sayıları yukarı doğru büyütmelidir."],[None,"2. durumda parmak kuvvet uygulamaktadır; kuvvet varken halkanın yeri sıfır olamaz.","Sıfırın yeri doğrudur ama kuvvet artınca halka yukarı değil aşağı gider.","Yük yokken halka tüpün altında değildir; bu ölçekte model boşken de değer gösterir."],
"1. durumda kimse çubuğa dokunmaz; kuvvet yoktur ve halka yukarıdadır, sıfır buraya yazılır. Parmak ittikçe yay sıkışır ve halka aşağı iner. Bu yüzden büyük kuvvetlerin çizgileri sıfırın altında yer almalıdır.","P21","Öğrenci halkanın kuvvet yokken ve varken nerede olduğunu yalnız görselden görür.")
t("karşılaştırma","grafikli","KG1","zor","""Dört grup, modellerini aynı yükle deneyip ölçme hatasını buluyor. Ardından her grup modelini yeniliyor ve aynı denemeyi tekrarlıyor.

**Grafiğe göre hatasını en çok azaltan model ile son durumda en az hata yapan model hangi seçenekte sırasıyla verilmiştir?**""",
["L, M","K, M","L, N","K, L"],[None,"K'nin hatası 0,5 N azalmıştır; L'deki azalma 0,6 N'dur. İlk hatası en büyük olan seçilmiştir.","N, yenilemeden önce en az hata yapan modeldir; son durumda hatası 0,4 N'a çıkmıştır.","K ilk hatası en büyük olandır; L'nin son hatası 0,2 N, M'ninki 0,1 N'dur."],
"Azalmalar K'de 1,0 − 0,5 = 0,5 N; L'de 0,8 − 0,2 = 0,6 N; M'de 0,5 − 0,1 = 0,4 N'dur. N'de hata artmıştır. En çok azalma L'dedir; son durumda en küçük hata ise 0,1 N ile M'dedir.","P22","Öğrenci modellerin önceki ve sonraki hatalarını yalnız grafikten okur.")
t("karar verme","tablolu","KG8","orta","""Sınıfta üç model, dört ölçütlü bir kontrol listesiyle değerlendiriliyor. Her grup, listede "hayır" yazan özelliği düzeltecek.

**Kontrol listesine göre hangi eşleştirme doğrudur?**""",
["K: çizgilerin yerini 1 N'lik yüklerle belirlemek","L: lastiğin ucuna kâğıttan bir ok yapıştırmak","M: ip yerine esnek bir yay takmak","K: göstergeyi yük yokken 0 hizasına getirmek"],[None,"L'nin göstergesi vardır; eksik olan sıfır ayarıdır.","M'de esnek parça vardır; bu modelin eksiği göstergedir.","K yük yokken zaten 0 göstermektedir; bu ayar L için gereklidir."],
"K'nin tek eksiği çizgilerin bilinen yüklerle bulunmamış olmasıdır; 1 N'lik yükler asılarak bu düzeltilir. L'de sıfır ayarı, M'de gösterge eksiktir. Öteki seçeneklerde öneriler bu eksiklere uymaz.","P23","Öğrenci hangi modelde hangi özelliğin eksik olduğunu yalnız listeden görür.")
t("hata bulma","görselli","KG9","kolay","""İrem'in modelindeki yay, kovaya konan fındıklarla uzuyor. Yine de İrem, yayın hangi çizgiye kadar uzadığını kesin olarak söyleyemiyor.

**İrem modeline ne eklerse değeri kolayca okur?**""",
["Yayın alt ucuna, şeride kadar uzanan ince bir çubuk","Kovanın yanına, aynı büyüklükte ikinci bir kova","Yayın üst ucuna, yayı daha sıkı tutan bir düğüm","Şeridin arkasına, daha kalın bir tahta parçası"],[None,"İkinci kova yükü artırır; yay ucunun hizasını göstermez.","Düğüm yayı sağlamlaştırır ama yay ile şerit arasındaki boşluğu kapatmaz.","Tahta şeridi sağlamlaştırır; değerin nerede okunacağını göstermez."],
"Yay ile çizgili şerit arasında boşluk vardır ve modelde gösterge yoktur. Yayın alt ucuna takılacak ince bir çubuk şeride kadar uzanır ve hangi çizginin okunacağını gösterir. Diğer eklemeler bu eksiği gidermez.","P24","Öğrenci modelde göstergenin bulunmadığını ve şeridin uzakta olduğunu yalnız görselden görür.")
t("deney yorumlama","grafikli","KG13","orta","""Modelinin ölçüm sınırını belirlemek isteyen Mira, dört yeni ve özdeş lastiğin her birine bir gün boyunca farklı bir yük asıyor. Yükleri alınca lastiklerin boyunu yeniden ölçüyor.

**Grafiğe göre lastiğin esnekliğine zarar vermediği görülen en büyük yük kaç N'dur?**""",
["2","4","6","8"],["2 N'da da boy değişmemiştir ama 4 N daha büyük ve yine zararsızdır.",None,"6 N'dan sonra lastik 11 cm kalmıştır; 1 cm'lik fark önemsiz sayılmıştır.","En büyük yükü sınır sayar; bu yükten sonra lastik 3 cm uzun kalmıştır."],
"Zarar görmeyen lastik, yük alınınca 10 cm'lik ilk boyuna döner. 2 N ve 4 N'dan sonra boy yine 10 cm'dir. 6 N'dan sonra 11 cm, 8 N'dan sonra 13 cm kalmıştır; geri dönen en büyük yük 4 N'dur.","P25","Öğrenci yük alındıktan sonraki boyları yalnız grafikten okur.",sira=True)
# ---- TEST 26-50
t("genelleme","görselli","KG14","zor","""Bir grubun tek lastikli modeli büyük kuvvetlerde fazla uzuyor ve gösterge şeridin dışına çıkıyor. Grup, özdeş lastikleri farklı biçimde bağlayıp aynı yükle deniyor.

**Denemenin sonucuna göre grup, aynı şeritle daha büyük kuvvetleri ölçmek için ne yapmalıdır?**""",
["İki lastiği yan yana bağlamalı; çünkü aynı yükte uzama azalır.","İki lastiği uç uca bağlamalı; çünkü aynı yükte uzama artar.","İki lastiği uç uca bağlamalı; çünkü yük iki lastiğe paylaştırılır.","Tek lastiği kullanmalı; çünkü bağlanış uzamayı etkilemez."],[None,"Uç uca bağlamada uzama 8 cm olur; gösterge şeridin dışına daha çabuk çıkar.","Yükü paylaşan, yan yana bağlanan lastiklerdir; uç uca bağlıyken uzama artmıştır.","Aynı yükte 2, 4 ve 8 cm uzama ölçülmüştür; bağlanış uzamayı etkilemektedir."],
"Göstergenin şeritte kalması için aynı yükte uzama küçük olmalıdır. 2 N'da tek lastik 4 cm, yan yana iki lastik 2 cm, uç uca iki lastik 8 cm uzamıştır. Yan yana bağlanınca uzama azalır; böylece şeride daha büyük kuvvetler sığar.","P26","Öğrenci bağlanış biçimlerini ve uzamaları yalnız çizimden alır.")
t("deney yorumlama","görselli","KG3","kolay","""Doruk, lastikli modelinin çalışıp çalışmadığını anlamak için ona dolu sırt çantasını asıyor. Çantayı aldıktan sonra lastiği yeniden inceliyor. Kesikli çizgi lastiğin ilk boyunu gösteriyor.

**Doruk'un gözleminden hangi sonuç çıkar?**""",
["Çanta lastiğe zarar vermiştir; lastik değiştirilmelidir.","Lastik eski boyuna dönmüştür; model güvenle kullanılabilir.","Çanta lastiği uzatmamıştır; daha ince bir lastik takılmalıdır.","Lastik kısalmıştır; göstergenin sıfırı yukarı alınmalıdır."],[None,"Son durumda lastiğin ucu kesikli çizginin altındadır; eski boyuna dönmemiştir.","2. durumda lastik çok uzamıştır; ince lastik bu yükte daha da çabuk bozulur.","Lastik kısalmamış, uzun kalmıştır; ayrıca üzerinde çatlaklar oluşmuştur."],
"Esnek bir lastik, yük alınınca ilk boyuna dönmelidir. 3. durumda lastiğin ucu kesikli çizginin altında kalmış ve yüzeyi çatlamıştır. Çanta bu lastik için fazla ağırdır; lastik yenilenmeli ve daha küçük yüklerle çalışılmalıdır.","P27","Öğrenci lastiğin yükten sonraki boyunu ve çatlakları yalnız görselden görür.")
t("veri yorumlama","görselli","KG15","orta","""Poyraz ölçüme başlamadan önce boş modeline bakmayı unutuyor. Taşı ölçtükten sonra bardağı boşaltıp modelini yeniden inceliyor. Yay her 1 N'da eşit uzamaktadır.

**İki duruma göre taşın yaya uyguladığı kuvvet kaç N'dur?**""",
["1","3","4","5"],["Boş bardakta okunan başlangıç değerini taşın değeri sanır.",None,"Yalnız son değeri okur; boşken 1 N gösterdiğini hesaba katmaz.","Başlangıç değerini çıkarmak yerine 4'e ekler."],
"Bardak boşken gösterge 0'da olmalıdır ama 1 N'dadır; model her ölçümü 1 N fazla gösterir. Taş varken okunan değer 4 N'dur. Taşın uyguladığı kuvvet 4 − 1 = 3 N'dur; ölçümden önce sıfır ayarı yapılmalıdır.","P28","Öğrenci göstergenin iki durumdaki yerini yalnız çizimden okur.",sira=True)
t("neden-sonuç","görselli","KG5","zor","""Deneme sırasında lastiği iki kez kopan Lara, modeline beyaz bir ip ekliyor. İpi, lastiğin bağlı olduğu kanca ile kovanın sapı arasına bağlıyor.

**Beyaz ipin bu modeldeki görevi nedir?**""",
["Lastik fazla uzayınca gerilip yükü taşımak ve lastiği korumak","Küçük yüklerde lastiğin yerine uzayıp değeri göstermek","Lastiği sıkıştırıp her yükte aynı boyda kalmasını sağlamak","Kovadaki yükün uyguladığı kuvveti azaltıp ölçümü küçültmek"],[None,"Küçük yükte ip gevşek durmaktadır; ip uzamaz ve değer göstermez.","İki durumda lastiğin boyu farklıdır; ip lastiği sabit boyda tutmaz.","İp yükün kendisini değiştirmez; yalnız yük fazla olunca onu taşımaya başlar."],
"1. durumda az yük vardır; ip gevşektir ve ölçümü yalnız lastik yapar. 2. durumda kova ağırlaşmış, ip gerilmiştir; bundan sonra kova daha aşağı inemez. İp böylece lastiğin sınırını aşıp kopmasını önler.","P29","Öğrenci ipin hangi yükte gevşek, hangi yükte gergin olduğunu yalnız görselden görür.")
t("kanıt seçme","tablolu","KG18","orta","""Ölçeğini hazırlayan Alya, her yükte göstergenin cetveldeki yerini yazıyor. Yayın her 1 N'da eşit miktarda uzadığını biliyor. Kayıtlarını okuyunca ölçümlerden birinde yanlış yaptığını anlıyor.

**Alya, tablodaki hangi yükün ölçümünü tekrarlamalıdır?**""",
["0 N","2 N","3 N","5 N"],["Yük yokken yayın da bir boyu vardır; göstergenin 4 cm'de olması hata değildir.","1 N'dan 2 N'a geçişte artış 2 cm'dir; bu ölçüm düzene uyar.",None,"4 N'dan 5 N'a geçişte artış yine 2 cm'dir; bu ölçüm düzene uyar."],
"Göstergenin yeri her 1 N'da 2 cm artmalıdır: 4, 6, 8, 10, 12, 14 cm. Tabloda 3 N için 10 cm yerine 11 cm yazılıdır; önceki artış 3 cm, sonraki artış 1 cm olmuştur. Tekrarlanacak ölçüm 3 N'dur.","P30","Öğrenci göstergenin her yükteki yerini yalnız tablodan alır.",sira=True)
t("karar verme","görselli","KG10","zor","""Lastikli modelinin ölçeğini 1 N'lik yüklerle hazırlayan Rüzgâr, 4 N'a kadar olan çizgileri bulmuştur. Şimdi 5 N çizgisini eklemek istiyor.

**Rüzgâr'ın şeridine göre 5 N çizgisi için en güvenilir yol hangisidir?**""",
["Beşinci yükü de ekleyip göstergenin durduğu yeri işaretlemek","4 N çizgisinin 2 cm sonrasına çizmek; çünkü ilk aralık 2 cm'dir","4 N çizgisinin 5 cm sonrasına çizmek; çünkü son aralık 5 cm'dir","14 cm'yi dörde bölüp bulunan uzunluk kadar sonrasına çizmek"],[None,"Aralıklar 2, 3, 4, 5 cm diye büyümektedir; ilk aralık sonrakiler için kullanılamaz.","Her aralık bir öncekinden büyüktür; son aralığın aynen süreceği söylenemez.","Bütün aralıkları eşit sayar; oysa bu lastik her 1 N'da farklı uzamıştır."],
"Şeritte aralıklar 2, 3, 4 ve 5 cm'dir; lastik her 1 N'da aynı miktarda uzamamıştır. Bu yüzden yeni çizginin yeri eski aralıklara bakılarak kesin bilinemez. En güvenilir yol, 5 N'luk yükü asıp göstergenin yerini görmektir.","P31","Öğrenci çizgiler arasındaki farklı aralıkları yalnız şeritten okur.")
t("hata bulma","görselli","KG4","zor","""Defne'nin modelinde yay limonlar konunca uzuyor. Fakat Defne hem boş hem dolu file için hep aynı değeri okuyor.

**Defne modelini nasıl düzeltmelidir?**""",
["Çizgili şeridi yaydan ayırıp mukavvaya yapıştırmalıdır.","Kırmızı göstergeyi yaydan ayırıp mukavvaya yapıştırmalıdır.","Yayı daha kolay uzayan ince bir yayla değiştirmelidir.","Çizgili şeride daha sık aralıklı yeni çizgiler eklemelidir."],[None,"Gösterge mukavvaya yapışırsa yay uzasa da yeri değişmez; sorun sürer.","Yay zaten uzamaktadır; ince yayda da şerit gösterge ile birlikte iner.","Şerit gösterge ile birlikte indiği sürece kaç çizgi olursa olsun aynı çizgi okunur."],
"Şerit, gösterge gibi yayın alt ucuna bağlanmıştır; limonlar konunca ikisi birlikte inmiştir. Bu yüzden gösterge hep üçüncü çizgide kalır. Ölçek yerinde durmalı, yalnız gösterge hareket etmelidir; bunun için şerit mukavvaya yapıştırılır.","P32","Öğrenci şeridin de yayla birlikte aşağı indiğini yalnız görselden görür.")
t("karar verme","görselli","KG9","kolay","""Deniz, evdeki çalışma masasının çekmecesini açmak için kaç N kuvvet gerektiğini ölçecek. Elinde kendi yaptığı iki model vardır.

**Deniz'in bu ölçüm için seçeceği model ve nedeni hangisidir?**""",
["2. model; kancası çekmecenin kulpuna takılabildiği için","1. model; bardağı ağır yükleri taşıyabildiği için","2. model; lastiği 1. modelinkinden daha çok uzadığı için","1. model; şeridindeki çizgiler daha sık olduğu için"],[None,"Çekmece bardağa konamaz; ölçülecek kuvvet bir çekme kuvvetidir.","İki modelde aynı lastik kullanılmıştır; farkları uçlarındaki parçadır.","İki modelin şeridi aynıdır; çizgilerin aralığı seçimi etkilemez."],
"Çekmeceyi açma kuvvetini ölçmek için model kulpa takılıp çekilmelidir. İki modelin lastiği, göstergesi ve şeridi aynıdır; 1. modelin ucunda bardak, 2. modelin ucunda kanca vardır. Kulpa takılabilen 2. modeldir.","P33","Öğrenci iki modelin ucundaki farklı parçaları yalnız görselden görür.")
t("neden-sonuç","görselli","KG17","kolay","""Can, armudu modeline asınca gösterge bir türlü yerinde durmuyor. Öğretmeni modeli asma biçimini değiştirmesini öneriyor. Can ikinci denemede tek bir değer okuyabiliyor.

**Can'ın ikinci denemede yaptığı hangi değişiklik göstergenin durmasını sağlamıştır?**""",
["Modeli elinde tutmak yerine sabit bir çubuğa bağlaması","Modele daha hafif ve daha küçük bir armut asması","Modelin yayını daha kalın bir yayla değiştirmesi","Göstergeye bakarken modelden daha uzakta durması"],[None,"İki denemede de aynı armut kullanılmıştır; yük değişmemiştir.","İki denemede de aynı yaylı model vardır; değişen modelin asıldığı yerdir.","Can'ın durduğu yer armudun sallanmasını önlemez; sallanma elin hareketinden gelir."],
"1. denemede model Can'ın elindedir; el oynadıkça armut sallanır ve gösterge inip çıkar. 2. denemede model sabit bir metal çubuğa bağlanmıştır ve armut hareketsizdir. Gösterge durduğu için değer güvenle okunur.","P34","Öğrenci iki denemede modelin nereye asıldığını yalnız görselden görür.")
t("varsayım","uzun şıklı","KG5","orta","""Barış'ın ince lastikli modeli bilinen yüklerle hazırlanmıştır ve doğru ölçmektedir. Barış, lastik eskiyince yerine aynı boyda ama daha kalın bir lastik takıyor. Şeritteki çizgileri değiştirmiyor.

**Barış bu modelle 3 N'lik bir yükü ölçerse ne olur?**""",
["Kalın lastik daha az uzayacağı için 3 N'dan küçük değer okur.","Kalın lastik daha çok uzayacağı için 3 N'dan büyük değer okur.","Lastiklerin boyu eşit olduğu için yine tam 3 N okur.","Kalın lastik hiç uzamayacağı için gösterge hep 0'da kalır."],[None,"Kalın lastik daha zor uzar; aynı yükte ince lastikten çok uzaması beklenmez.","Boy aynı olsa da kalınlık uzamayı değiştirir; eski çizgiler yeni lastiğe uymaz.","Kalın lastik de esnektir; 3 N'da az da olsa uzar."],
"Ölçekteki çizgiler ince lastiğin uzamasına göre bulunmuştur. Kalın lastik aynı yükte daha az uzar ve gösterge 3 N çizgisine inemez. Bu nedenle esnek parça değişince ölçek de bilinen yüklerle yeniden hazırlanmalıdır.")
t("genelleme","bağlam","KG10","kolay","""Masal, ödevine şu cümleyi yazıyor: "Çekilince uzayan her malzeme, dinamometre modelinde esnek parça olarak kullanılabilir." Arkadaşı bu cümlenin yanlış olduğunu bir örnekle göstermek istiyor.

**Hangi örnek Masal'ın genellemesini çürütür?**""",
["Çekilince uzayan ama bırakılınca kısalmayan sakız","Çekilince uzayan ve bırakılınca kısalan saç lastiği","Çekilince uzamayan ve sert duran tahta çubuk","Çekilince uzayan ve bırakılınca kısalan kalem yayı"],[None,"Saç lastiği uzar ve geri döner; genellemeyi çürütmez, onu destekler.","Tahta çubuk uzamaz; cümle yalnız uzayan malzemelerle ilgilidir.","Kalem yayı uzar ve geri döner; modelde kullanılabilir."],
"Genellemeyi çürütmek için uzayan ama modelde kullanılamayan bir malzeme gerekir. Sakız çekilince uzar, bırakılınca uzun kalır; gösterge sıfıra dönemez. Saç lastiği ile kalem yayı cümleyi destekler, tahta çubuk ise uzamadığı için cümlenin konusu değildir.")
t("öncüllü değerlendirme","öncüllü","KG8","orta","""Okulun model yarışmasında üç sınırlılık vardır: model en çok 30 cm boyunda olacak, atık malzemeden yapılacak ve 4 N'a kadar ölçecektir. Üç grup tasarımını anlatıyor:

I. 25 cm'lik süt kutusu ve 6 N'da kopan eski bir lastik kullandık.
II. 28 cm'lik ayakkabı kutusu ve mağazadan yeni alınmış bir yay kullandık.
III. 20 cm'lik karton rulo ve 2 N'da kopan eski bir lastik kullandık.

**Bu tasarımlardan hangileri sınırlılıkların tümüne uyar?**""",
["Yalnız I","Yalnız III","I ve II","I ve III"],[None,"III'teki lastik 2 N'da kopar; 4 N ölçülemez.","II'deki yay atık değil yeni alınmıştır; malzeme koşulu sağlanmaz.","I uygundur ama III'te lastiğin 4 N'a dayanmadığı gözden kaçmıştır."],
"I: 25 cm, 30 cm'yi aşmaz; malzemeler atıktır; lastik 6 N'a kadar dayandığı için 4 N ölçülür. II: boyu uygundur ama yay yeni alınmıştır. III: boyu ve malzemesi uygundur ama lastik 2 N'da kopar. Yalnız I üç koşulu da sağlar.",sira=True)
t("öncüllü değerlendirme","öncüllü","KG18","orta","""Yaman, yaptığı modelin güvenilir olduğunu sınıfa kanıtlamak istiyor. Bunun için üç deneme yapıyor:

I. Değeri 2 N olan yükü astı, model 2 N gösterdi.
II. Aynı silgiyi beş kez astı, her seferinde aynı değeri okudu.
III. Yükleri aldı, gösterge her seferinde 0'a döndü.

**Bu denemelerden hangileri modelin iyi çalıştığına kanıt olur?**""",
["Yalnız I","I ve II","II ve III","I, II ve III"],["Doğru değer bulmayı tek kanıt sayar; tekrar edilebilirliği ve sıfıra dönmeyi göz ardı eder.","Göstergenin sıfıra dönmesinin lastiğin bozulmadığını gösterdiğini atlar.","Bilinen bir yükün doğru okunmasının da kanıt olduğunu atlar.",None],
"I, modelin bilinen bir kuvveti doğru gösterdiğini kanıtlar. II, aynı cisimde hep aynı sonucu verdiğini gösterir. III, esnek parçanın eski boyuna döndüğünü gösterir. Üçü de modelin iyi çalıştığını destekler.",sira=True)
t("süreç sıralama","bağlam","KG17","orta","""Aylin, modeline bir oyuncak astığında olanları slayta yazıyor. Slayttaki dört olay karışık sıradadır: (1) Gösterge aşağı iner. (2) Oyuncak lastiği aşağı çeker. (3) Şeritten değer okunur. (4) Lastik uzar.

**Olayların neden-sonuç sırası hangisidir?**""",
["2 – 4 – 1 – 3","2 – 1 – 4 – 3","4 – 2 – 1 – 3","4 – 1 – 2 – 3"],[None,"Gösterge kendiliğinden inmez; önce bağlı olduğu lastiğin uzaması gerekir.","Lastik, bir kuvvet çekmeden uzamaz; çekme ilk sırada olmalıdır.","Hem uzama çekmeden önceye konmuş hem de çekme göstergeden sonra yazılmıştır."],
"Oyuncak lastiğe kuvvet uygular (2), bu kuvvetle lastik uzar (4). Lastiğin ucuna bağlı gösterge aşağı iner (1). Gösterge durunca hizasındaki değer okunur (3).")
t("varsayım","bağlam","KG9","kolay","""Bir öğrencinin dolabında geçen yıldan kalma bir dinamometre modeli bulunuyor. Modelin lastiği sağlam, göstergesi yerinde, çizgileri eşit aralıklıdır; ama çizgilere sayı yazılmamıştır.

**Modeli kullanarak kuvvetleri N cinsinden söyleyebilmek için hangi bilgi gereklidir?**""",
["Bir çizgi aralığının kaç N'a karşılık geldiği","İki çizgi arasının kaç santimetre olduğu","Modelin hangi gün ve kaç dakikada yapıldığı","Lastiğin modelde hangi renkte seçildiği"],[None,"Santimetre uzunluk birimidir; uzamayı verir, kuvvetin değerini vermez.","Yapım süresi çizgilerin değerini göstermez.","Lastiğin rengi ölçülen kuvveti belirlemez."],
"Çizgiler eşit aralıklı olsa da her aralığın kaç N olduğu bilinmeden kuvvet okunamaz. Bu bilgi, değeri bilinen bir yük asılıp göstergenin kaç aralık indiğine bakılarak bulunur. Aralığın santimetre değeri yalnız uzamayı söyler.")
t("öncüllü değerlendirme","öncüllü","KG12","orta","""Laboratuvardaki yaylı dinamometre ile öğrencilerin lastikli karton modeli yan yana duruyor. Gülce iki aracı karşılaştırıp şunları yazıyor:

I. İkisi de esnek bir parçanın uzamasıyla ölçüm yapar.
II. Karton modelin parçaları kullanıldıkça daha çabuk yıpranabilir.
III. Karton model kuvveti değil, asılan cismin boyunu ölçer.

**Gülce'nin yazdıklarından hangileri doğrudur?**""",
["Yalnız I","I ve II","I ve III","II ve III"],["Karton ve lastiğin metal gövde ile çelik yaydan dayanıksız olduğunu atlar.",None,"Ölçeği bilinen yüklerle hazırlanan model kuvveti ölçer; III yanlıştır.","Ortak çalışma biçimini atlar, cismin boyunun ölçüldüğünü sanır."],
"I doğrudur: birinde yay, ötekinde lastik kuvvetle uzar. II doğrudur: karton yırtılabilir, lastik gevşeyebilir. III yanlıştır: ölçeği bilinen yüklerle hazırlanan model, cismin uyguladığı kuvveti N olarak gösterir; cismin boyuyla ilgisi yoktur.",sira=True)
t("kanıt seçme","bağlam","KG18","zor","""Nil, "Modelim aynı kuvvet için her zaman aynı değeri gösterir." diyor. Sınıf bu iddiayı desteklemek için gereken kanıtı tartışıyor.

**Nil'in iddiasını en iyi hangi deneme destekler?**""",
["Aynı kitabı on kez asıp her seferinde okunan değeri yazmak","On farklı kitabı birer kez asıp okunan değerleri yazmak","Aynı kitabı bir kez asıp değeri bir dinamometreyle karşılaştırmak","Kitap asmadan göstergenin 0'da durduğunu göstermek"],[None,"Her kitabın uyguladığı kuvvet farklı olabilir; değerlerin değişmesi modeli sınamaz.","Bir ölçüm değerin doğruluğunu sınar ama hep aynı sonucun çıkıp çıkmadığını göstermez.","Sıfır ayarı gereklidir; yük varken sonucun tekrar edip etmediğini göstermez."],
"İddia, aynı kuvvette aynı değerin yeniden elde edilmesiyle ilgilidir. Bunu görmek için yük aynı kalmalı ve ölçüm çok kez yapılmalıdır. Tek ölçüm ya da farklı kitaplarla yapılan ölçümler sonucun tekrarlandığını göstermez.")
t("görüş değerlendirme","bağlam","KG18","zor","""Üç arkadaş, boş bardağın modeldeki etkisini tartışıyor.
Arda: "Boş bardak da lastiği biraz uzatır; 0'ı bardak takılıyken yazmalıyız."
Beril: "Bardak boşken kuvvet uygulamaz; 0'ı bardak takılmadan da yazabiliriz."
Cemre: "0'ı bardak takılmadan yazarsak her ölçüm gerçeğinden büyük çıkar."

**Hangi öğrencilerin düşüncesi doğrudur?**""",
["Yalnız Arda","Yalnız Beril","Arda ve Cemre","Beril ve Cemre"],["Cemre'nin söylediğinin Arda'nın düşüncesinin sonucu olduğunu fark etmez.","Bardağın hafif de olsa lastiği aşağı çektiğini göz ardı eder.",None,"Beril ile Cemre birbirine karşıt şeyler söyler; ikisi birden doğru olamaz."],
"Boş bardak da lastiği aşağı çeker ve biraz uzatır; Arda haklıdır. Sıfır bardaksız yazılırsa bardak takılınca gösterge sıfırın altına iner. Her ölçüme bardağın etkisi de eklenir ve değerler büyük çıkar; Cemre de haklıdır.",sira=True)
t("varsayım","bağlam","KG2","orta","""Sude, doğru çalışan modelindeki küçük bardağı çıkarıp yerine daha ağır bir bardak takıyor. Yay, her 1 N'da eşit uzamaya devam ediyor.

**Bu değişiklikten sonra Sude modelinde neyi yeniden ayarlamalıdır?**""",
["Yalnızca 0'ın göstergeyle aynı hizaya gelmesini","Yalnızca çizgiler arasındaki uzaklığı","Hem 0'ın yerini hem çizgiler arasındaki uzaklığı","Yalnızca yayın bağlandığı kancanın kalınlığını"],[None,"Yay değişmemiştir; her 1 N'daki uzama aynı olduğu için aralıklar da aynı kalır.","0'ın yeri değişir ama yay aynı olduğu için çizgi aralıkları değişmez.","Kancanın kalınlığı ölçümü değiştirmez; değişen göstergenin yüksüz yeridir."],
"Ağır bardak yayı biraz daha uzatır; gösterge boşken artık 0'ın altındadır. Yay aynı kaldığı için 1 N'un yaptığı uzama değişmez. Bu yüzden şeridi kaydırıp 0'ı göstergenin hizasına getirmek yeterlidir.")
t("görüş değerlendirme","uzun şıklı","KG15","kolay","""Modeller sergilenirken bir öğrenci Duru'ya şu notu bırakıyor: "Modelin düzgün ölçüyor ama çizgilerin çok ince, uzaktan göremedim." Duru bu notu modelini geliştirmek için kullanacak.

**Duru'nun nota uygun davranışı hangisidir?**""",
["Çizgileri kalınlaştırıp ölçümün değişmediğini bir yükle denetlemek","Lastiği daha kalın bir lastikle değiştirip çizgileri aynı bırakmak","Model düzgün ölçtüğü için nottaki öneriyi dikkate almamak","Çizgilerin yarısını silip kalan çizgilere yeni sayılar yazmak"],[None,"Not lastikle ilgili değildir; lastik değişirse eski çizgiler de yanlış olur.","Model doğru ölçse de okunması zordur; not geliştirilecek bir yön gösterir.","Çizgileri silmek modeli daha az duyarlı yapar ve okunurluk sorununu çözmez."],
"Notta iki bilgi vardır: ölçüm doğrudur, çizgiler zor görülür. Bu yüzden yalnız çizgiler belirginleştirilmelidir. Değişiklikten sonra bilinen bir yükle denemek, ölçeğin yerinden kaymadığını gösterir.")
t("deney tasarımı","bağlam","KG11","zor","""Kaan, "Lastiğin boyu uzadıkça aynı yükte uzaması da artar mı?" sorusunu araştıracak. Elinde farklı boy ve kalınlıkta lastikler ile farklı yükler vardır.

**Kaan'ın planı hangisi olmalıdır?**""",
["Aynı kalınlıkta, farklı boyda lastiklere eşit yükler asmak","Aynı boyda, farklı kalınlıkta lastiklere eşit yükler asmak","Aynı boyda ve kalınlıkta lastiklere farklı yükler asmak","Farklı boyda ve kalınlıkta lastiklere eşit yükler asmak"],[None,"Bu planda değişen kalınlıktır; lastik boyunun etkisi görülmez.","Bu planda değişen yüktür; araştırılan lastik boyu hep aynı kalır.","Boy ile kalınlık birlikte değişir; uzama farkının hangisinden geldiği anlaşılmaz."],
"Araştırılan özellik lastiğin boyudur; yalnız o değiştirilmelidir. Kalınlık ve asılan yük aynı kalırsa uzamadaki farkın boydan geldiği söylenebilir. Birden çok özelliğin değiştiği planda neden belirlenemez.")
t("hata bulma","bağlam","KG4","kolay","""Emir, modelinin çizgilerini cetvele bakarak 1 cm arayla çizmiş ve 1, 2, 3 yazmıştır. Lastiğe bilinen hiçbir yük asmamıştır. Sonra taş için "3 N" sonucunu yazmıştır.

**Emir'in sonucu için hangisi söylenebilir?**""",
["Lastik 3 cm uzamıştır ama kuvvetin 3 N olduğu bilinemez.","Kuvvet 3 N'dur; çünkü 1 cm uzama hep 1 N demektir.","Lastik 3 cm uzadığı için taşın uzunluğu 3 cm'dir.","Çizgiler eşit aralıklı olduğu için sonuç kesin doğrudur."],[None,"1 N'un lastiği ne kadar uzattığı lastiğe göre değişir; hep 1 cm değildir.","Ölçülen lastiğin uzamasıdır; taşın uzunluğuyla ilgisi yoktur.","Eşit aralık yeterli değildir; çizgilerin kaç N olduğu bilinen yüklerle bulunmalıdır."],
"Emir'in sayıları santimetreyi gösterir; 1 cm'lik uzamanın kaç N olduğu denenmemiştir. Bu yüzden yalnız uzamanın 3 cm olduğu söylenebilir. Değeri bilinen yükler asılıp göstergenin yeri işaretlenirse model N ölçer.")
t("varsayım","bağlam","KG13","zor","""Ela'nın modelinde yay her 1 N'da 3 cm uzamaktadır. Ela, 0 çizgisinden başlayarak ölçeği 20 cm uzunluğundaki şeride çizecek ve yalnız tam sayılı değerleri gösterecektir.

**Bu şeritte gösterilebilecek en büyük kuvvet kaç N'dur?**""",
["6","7","17","20"],[None,"20 : 3 işleminde artan 2 cm'yi de 1 N sayar; 7 N için 21 cm gerekir.","20'den 3 çıkarır; her newtonun 3 cm yer kapladığını hesaba katmaz.","1 N'un 1 cm uzama yaptığını sanır; şeridin boyunu kuvvet sayar."],
"Her 1 N için 3 cm gerekir: 6 N için 18 cm, 7 N için 21 cm. Şerit 20 cm olduğu için 7 N çizgisi sığmaz. Gösterilebilecek en büyük tam sayılı değer 6 N'dur.",sira=True)
t("olumsuz kök","bağlam","KG2","kolay","""Öykü, lastiği gevşediği için yanlış ölçen modelini yenileyecek. Bir kâğıda yapabileceği işleri yazıyor.

**Öykü'nün yazdıklarından hangisi ölçümlerin düzelmesini <u>sağlamaz</u>?**""",
["Mukavvayı daha canlı bir renge boyamak","Gevşeyen lastiğin yerine yeni bir lastik takmak","Yeni lastikten sonra çizgileri yüklerle yeniden bulmak","Yük yokken göstergenin 0'da durduğunu denetlemek"],[None,"Yeni lastik yük alınınca eski boyuna döner; bu adım sorunu giderir.","Yeni lastik farklı uzayabilir; ölçeği yeniden hazırlamak ölçümü düzeltir.","Sıfır denetimi, ölçümlerin baştan kaymasını önler."],
"Sorun lastiğin gevşemesidir; lastiği değiştirmek, ölçeği yeniden hazırlamak ve sıfırı denetlemek ölçümü düzeltir. Mukavvanın rengi yalnız görünüşü değiştirir, lastiğin uzamasını etkilemez.")
t("öncüllü değerlendirme","öncüllü","KG17","kolay","""Toprak, modelinin ipini, bardağını ve lastiğini kontrol ettikten sonra bir oyuncağı ölçecek. Ölçüm sırasında yapacaklarını not ediyor:

I. Oyuncağı bardağa koyar koymaz ilk gördüğüm değeri yazacağım.
II. Göz hizamı göstergeyle aynı yüksekliğe getireceğim.
III. Bardağın duvara ya da masaya değmediğine bakacağım.

**Toprak'ın notlarından hangileri doğru ölçüm yapmasını sağlar?**""",
["Yalnız II","I ve II","I ve III","II ve III"],["Bardak bir yere değerse lastiğin yeterince uzamayacağını atlar.","Gösterge sallanırken okunan ilk değer gerçek değer olmayabilir.","İlk değeri yazmayı doğru sayar, göz hizasının önemini atlar.",None],
"I yanlıştır: bardak sallanırken gösterge inip çıkar, durması beklenmelidir. II doğrudur: göstergeye aynı hizadan bakılmazsa başka çizgi okunur. III doğrudur: bardak bir yere değerse yükün bir bölümünü o yüzey taşır.",sira=True)
# ---- OYSS
o("hata düzeltme","orta","""Tarık, evde yaptığı dinamometre modeliyle bir kupanın uyguladığı kuvveti ölçmek istiyor. Ancak hiçbir değer okuyamıyor ve modelini sınıfa getirip arkadaşlarından yardım istiyor.""",
[("Tarık'ın düzeneğinde ölçümü engelleyen üç hatayı yazınız.","1) Lastiğin ucunda gösterge yoktur. 2) Çizgiler eşit aralıklı değildir ve şerit eğik durmaktadır. 3) Kupa kutuya oturduğu için lastiği çekmemektedir. (Eğik şerit ile düzensiz çizgiler ayrı hatalar olarak da yazılabilir.)",3,"Gösterge eksikliği, şeridin eğikliği ya da çizgilerin düzensizliği ve kupanın kutuya değmesi hatalarından her biri 1 puan; \"lastik çok ince\" gibi görülmeyen hatalara puan verilmez."),
("Kupanın lastiği çekebilmesi için düzenekte yapılacak değişikliği nedeniyle açıklayınız.","Kutu çekilmeli ya da model daha yükseğe asılmalıdır; kupa serbest sarkınca yükü kutu değil lastik taşır ve lastik uzar.",2,"\"Kutu kaldırılmalı\" ya da \"yükseğe asılmalı\" deyip lastiğin yükü taşıyacağını söylemeyen cevap 1 puan.")],"P35")
o("tasarım ve karar","zor","""Bir grubun görevi 0-5 N arasını ölçen bir dinamometre modeli yapmaktır. Grubun 20 TL'si vardır. Ölçek şeridi 15 cm uzunluğunda olacaktır. Kırtasiyede satılan malzemeler aşağıdadır.""",
[("Grubun alması gereken esnek parçayı, iki koşulu da kullanarak seçiniz.","Kalın paket lastiği. 5 N ile 4 cm uzar, 15 cm'lik şeride sığar. 12 TL'lik takımla birlikte 17 TL tutar ve 20 TL'yi aşmaz.",3,"Kalın paket lastiğini seçen 1 puan; 5 N'a dayanıp şeride sığdığını yazan 1 puan; toplamın 17 TL olduğunu bulan 1 puan."),
("Çelik yay ile naylon ipin bu görev için neden uygun olmadığını açıklayınız.","Çelik yay ölçüm yapabilir ama 30 TL'dir, bütçeyi aşar. Naylon ip ucuzdur ama uzamaz; kuvvet uygulanınca gösterge yer değiştirmez.",2,"Yayın bütçeyi aştığını yazan 1 puan, ipin uzamadığını yazan 1 puan; \"yay ölçemez\" diyen cevaba yay için puan verilmez.")],"P36")
o("veriyi yorumlama","zor","""Aynı boydaki bir yay ile bir lastiğe sırayla aynı yükler asılıyor. Uzamalar ölçülüp aşağıdaki grafik çiziliyor. İki parçayla ayrı ayrı dinamometre modeli yapılacaktır.""",
[("Yayın ve lastiğin 1 N ile 2 N arasında ve 4 N ile 5 N arasında kaçar santimetre uzadığını grafikten bulunuz.","Yay: 1-2 N arasında 1,5 cm, 4-5 N arasında 1,5 cm. Lastik: 1-2 N arasında 1,5 cm, 4-5 N arasında 5 cm.",2,"Dört artıştan en az ikisini doğru bulan cevap 1 puan; uzamanın son değerini (7,5 ve 14) artış diye yazan cevaba puan verilmez."),
("Bulduğunuz değerlerden yararlanarak iki modelin ölçek çizgilerini karşılaştırınız.","Yaylı modelde çizgiler eşit aralıklıdır, çünkü yay her 1 N'da 1,5 cm uzar. Lastikli modelde aralıklar aşağı doğru büyür, çünkü lastik her 1 N'da daha çok uzar.",2,"Yayın çizgilerinin eşit, lastiğinkilerin eşit olmayan aralıklı olduğunu yazıp uzama değerleriyle açıklamayan cevap 1 puan."),
("Lastiğin 0 ile 5 N arasında ölçüm yapan bir modelde kullanılıp kullanılamayacağına gerekçesiyle karar veriniz.","Kullanılabilir. Her yük için göstergenin yeri tek tek işaretlenirse çizgiler eşit aralıklı olmasa da doğru değer okunur.",2,"\"Kullanılabilir\" deyip çizgilerin bilinen yüklerle tek tek bulunacağını söylemeyen cevap 1 puan; \"kullanılamaz, çizgiler eşit olmaz\" cevabı 0 puan.")],"P37")
o("karşıt görüşleri değerlendirme","orta","""İki arkadaş, modelleri 5 N'a kadar ölçerken ona 9 N'luk bir su damacanası pompası asmak istiyor.
Sarp: "Lastik esnektir, ne asarsak asalım eski boyuna döner."
Hira: "Her lastiğin bir sınırı vardır; sınırı aşarsak model bozulabilir."
""",
[("Bilimsel bilgiye uygun olan görüşü gerekçesiyle belirleyiniz.","Hira'nın görüşü uygundur. Esnek cisimler belli bir kuvvete kadar eski boyuna döner; sınır aşılırsa lastik uzun kalabilir ya da kopabilir.",2,"Hira'yı seçip gerekçe olarak yalnız \"9, 5'ten büyüktür\" yazan cevap 1 puan."),
("Pompayı ölçebilmek için modelin esnek parçasında yapılabilecek bir değişikliği ve ardından yapılacak ayarı yazınız.","Daha kalın bir lastik ya da daha kalın telli bir yay takılır (veya lastikler yan yana bağlanır). Sonra ölçek bilinen yüklerle yeniden hazırlanır.",2,"Uygun esnek parça değişikliğini yazan 1 puan, ölçeğin yeniden hazırlanacağını yazan 1 puan.")])
o("önce-sonra karşılaştırma","kolay","""Eylül'ün ilk modeli küçük bir şişeyi ölçememiştir. Eylül, sınıf arkadaşlarının önerilerini dinleyip modelini yenilemiştir.""",
[("Eylül'ün modelinde yaptığı üç değişikliği yazınız.","1) Tek ince lastik yerine yan yana iki lastik kullanmıştır. 2) Lastiklerin ucuna gösterge takmıştır. 3) Modeli elde tutmak yerine kancaya asmıştır.",3,"Lastik sayısı, gösterge ve kancaya asma değişikliklerinin her biri 1 puan; şişenin değiştiğini yazan cevaba o madde için puan verilmez."),
("Bu değişikliklerden birini seçip ölçümü nasıl iyileştirdiğini açıklayınız.","Örnek: İki lastik yan yana olunca şişe lastikleri daha az uzatır ve gösterge şeridin içinde kalır. (Gösterge okunacak çizgiyi belli eder; kanca modelin sallanmasını önler.)",2,"Seçtiği değişikliğin yaptığı işi söyleyip ölçüme etkisini belirtmeyen cevap 1 puan (ör. yalnız \"daha sağlam olur\").")],"P38")
o("kayıt inceleme","orta","""Bir sınıf, köşede asılı duran yaylı modelini dört hafta boyunca aynı 3 N'lik yükle denetliyor ve sonuçları tabloya yazıyor.""",
[("Modelde değişikliğin ilk görüldüğü tarihi ve bu tarihteki iki farklı değeri yazınız.","16 Kasım. Bardak boşken 0 yerine 0,5 N, 3 N'lik yükle 3,0 yerine 3,5 N okunmuştur.",2,"Yalnız tarihi doğru yazan ya da tarihle birlikte iki değerden yalnız birini veren cevap 1 puan."),
("23 Kasım'da ölçülen bir oyuncak için 6 N okunduğuna göre oyuncağın uyguladığı gerçek kuvveti bulunuz ve nasıl bulduğunuzu açıklayınız.","5 N. O gün model boşken 1 N göstermekte ve 3 N'u 4 N okumaktadır; yani her ölçüm 1 N fazladır. 6 − 1 = 5 N.",3,"Modelin 1 N fazla gösterdiğini yazıp çıkarma yapmayan cevap 1 puan; 5 N'u bulup nedenini yazmayan cevap 2 puan; 16 Kasım'daki 0,5 N'u çıkarıp 5,5 N bulan cevap 1 puan.")],"P39")
o("deney kurma","zor","""Bir grup, modellerinde kullanacakları lastiği seçmeden önce şu soruya cevap arıyor: "Aynı yükte ince lastik mi, kalın lastik mi daha çok uzar?" Ellerinde aynı boyda ince ve kalın birer lastik, 1 N'lik yükler, bir cetvel ve bir askı vardır.""",
[("Bu soruyu cevaplayacak deneyin yapılışını sırasıyla yazınız.","İki lastik askıya bağlanır ve ilk boyları ölçülür. Her birine aynı sayıda 1 N'lik yük asılır. Yükler durunca lastiklerin boyu yeniden ölçülür, ilk boy çıkarılarak uzamalar karşılaştırılır.",3,"İlk boyu ölçme, iki lastiğe eşit yük asma ve son boyu ölçüp karşılaştırma basamaklarının her biri 1 puan."),
("Deneyde değiştirilen, ölçülen ve aynı tutulan özellikleri birer tane yazınız.","Değiştirilen: lastiğin kalınlığı. Ölçülen: uzama miktarı. Aynı tutulan: asılan yük (ya da lastiğin ilk boyu).",3,"Üç özellikten doğru yazılan her biri 1 puan; değiştirilen ile ölçüleni birbirinin yerine yazan cevap yalnız aynı tutulandan puan alır.")])
o("hatalı ürünü sınama","orta","""Zehra ile Ozan özdeş yaylarla model yapmıştır. İki yay da her 1 N'da 3 cm uzamaktadır. İki öğrencinin ölçek şeritleri aşağıdadır.""",
[("Ölçeği yayın uzamasına uymayan öğrenciyi belirleyiniz ve hatasını açıklayınız.","Ozan. Çizgileri 1 cm arayla çizip her birini 1 N saymıştır; oysa yay 1 N'da 3 cm uzar, çizgilerin 3 cm arayla olması gerekir.",2,"Ozan'ı belirleyip yalnız \"çizgileri çok sık\" diyen, 3 cm'lik uzamayı kullanmayan cevap 1 puan."),
("Ozan'ın modeline 2 N'lik bir yük asıldığında okunacak değeri hesaplayınız.","2 N yayı 2 · 3 = 6 cm uzatır; Ozan'ın şeridinde 6 cm'nin karşısında 6 N yazar. Ozan 6 N okur.",2,"Yayın 6 cm uzayacağını bulup şeritteki karşılığını yazmayan cevap 1 puan; 2 N yazan cevap 0 puan.")],"P40")
o("model tasarlama","zor","""Mahallenizdeki geri dönüşüm kutusundan aşağıdaki malzemeler toplanmıştır. Bu malzemelerle bir dinamometre modeli yapacaksınız. Bir bilyenin 0,1 N'luk kuvvet uyguladığı bilinmektedir.""",
[("Modelinizi çiziniz ve esnek parçayı, göstergeyi, ölçeği, yük kabını çizim üzerinde gösteriniz.","Örnek: Süt kutusu gövde, kalem yayı ya da lastik esnek parça, ataş veya dondurma çubuğu gösterge, kutunun üzerine kalemle çizilen çizgiler ölçek, yoğurt kabı yük kabıdır. Esnek parça üstten sabitlenir, kap serbest sarkar.",4,"Esnek parça, gösterge, ölçek ve yük kabından çizimde doğru yerde gösterilen her biri 1 puan; ip esnek parça olarak kullanılmışsa o parçaya puan verilmez."),
("Bilyeleri kullanarak ölçeği nasıl hazırlayacağınızı yazınız.","Kap boşken göstergenin hizasına 0 yazılır. Kaba 5 bilye konur, gösterge durunca 0,5 N; 10 bilye konunca 1 N yazılır. (Bilyeler birer birer eklenip 0,1 N arayla da işaretlenebilir.)",2,"Yalnız sıfırı işaretlemeyi ya da yalnız bilye ekleyip işaretlemeyi yazan cevap 1 puan.")],"P41")
o("iki modeli karşılaştırma","orta","""Azra ile Kuzey, modellerini aynı 2 N'lik yükle beşer kez denemiştir. Sonuçlar grafikte noktalarla gösterilmiştir.""",
[("İki modelin ölçümlerini birbirine ve gerçek değere yakınlık bakımından karşılaştırınız.","Azra'nın ölçümleri 1,9 ile 2,1 N arasındadır; hem birbirine hem 2 N'a yakındır. Kuzey'inkiler 1,2 ile 2,9 N arasında dağılmıştır; yalnız bir ölçümü tam 2 N'dur.",2,"İki modelden yalnız birini grafikteki değerlerle anlatan ya da değer vermeden \"Azra'nınki daha iyi\" diyen cevap 1 puan."),
("Kuzey'in \"Üçüncü ölçümüm tam 2 N çıktı, modelim doğru çalışıyor.\" sözünün kabul edilip edilemeyeceğini gerekçesiyle değerlendiriniz.","Kabul edilemez. Aynı yükte öteki ölçümler 1,2; 2,7; 2,9 ve 1,4 N çıkmıştır. Bir ölçümün tutması rastlantı olabilir; model aynı yükte hep yakın sonuç vermelidir.",2,"\"Kabul edilemez\" deyip öteki ölçümlerin farklı olduğunu belirtmeyen cevap 1 puan.")],"P42")
o("raporu düzeltme","kolay","""Bir öğrencinin tasarım raporundan alınan bölüm şöyledir: "Önce lastiği mukavvaya bağladım. Sonra çizgileri gözümle, aralarında istediğim kadar boşluk bırakarak çizdim. Çizgilere 1, 2, 3 yazdım. En son bardağı taktım ve gösterge 1'in hizasına indi. Ölçüme hemen başladım."
""",
[("Raporda ölçümlerin yanlış çıkmasına yol açacak iki işlemi belirleyiniz.","1) Çizgileri bilinen yükler kullanmadan gözle çizmesi. 2) Bardak takılınca gösterge 1'e indiği hâlde sıfır ayarı yapmadan ölçüme başlaması.",2,"İki işlemden her biri 1 puan; lastiği mukavvaya bağlamayı hata sayan cevap o madde için puan alamaz."),
("Belirlediğiniz işlemlerin doğrusunu bir rapor cümlesi olarak yeniden yazınız.","Örnek: Boş bardağı taktım, göstergenin hizasına 0 yazdım. Bardağa 1 N'lik yükleri birer birer ekleyip göstergenin durduğu yerlere 1, 2, 3 yazdım.",2,"Yalnız sıfır ayarını ya da yalnız bilinen yüklerle işaretlemeyi düzelten cevap 1 puan.")])
o("koşul değişince modeli yenileme","orta","""Ceylin, uçurtmasının ipini çeken kuvveti ölçmek için ipe küçük bir model bağlamıştır. Sabah ve öğleden sonra yaptığı iki ölçümde modelin durumu yuvarlak içinde büyütülmüştür.""",
[("Öğleden sonra kuvvetin neden okunamadığını modelin durumuna bakarak açıklayınız.","Rüzgâr güçlenince uçurtma ipi daha büyük kuvvetle çekmiştir. Lastik çok uzamış, gösterge şeridin son çizgisini geçmiştir; bu yüzden karşısında değer yoktur.",2,"Yalnız \"rüzgâr çok esmiş\" yazıp göstergenin şeridin dışına çıktığını belirtmeyen cevap 1 puan."),
("Ceylin'in modelinin her iki havada da ölçüm yapabilmesi için bir tasarım önerisi yazınız.","Örnek: Daha kalın bir lastik ya da yan yana iki lastik kullanılır ve ölçek bilinen yüklerle yeniden hazırlanır. (Şeridi uzatıp yeni çizgileri bilinen yüklerle bulmak da kabul edilir.)",2,"Uygun öneriyi yazıp ölçeğin yeniden hazırlanmasından ya da yeni çizgilerin bulunmasından söz etmeyen cevap 1 puan.")],"P43")
o("ölçütle puanlama","zor","""Dinamometre modelleri aşağıdaki puanlama tablosuyla değerlendirilecektir. Bir modelle ilgili notlar şöyledir: 3 N'lik yükte 3,5 N göstermiştir. 20 ölçümden sonra göstergesi gevşemiştir. Çizgileri ve sayıları tamdır.""",
[("Modelin her ölçütten alacağı puanı ve toplam puanını belirleyiniz.","Doğruluk: hata 0,5 N, 2 puan. Sağlamlık: parça gevşemiş, 2 puan. Okunurluk: çizgi ve sayı var, 3 puan. Toplam 7 puan.",3,"Üç ölçütten ikisinin puanını doğru yazan cevap 2, birini doğru yazan cevap 1 puan; ölçütler doğru ama toplam yanlışsa 2 puan."),
("Modelin toplam puanını 9'a çıkaracak iki değişiklik öneriniz.","1) Çizgilerin yerini bilinen yüklerle yeniden belirlemek (doğruluk). 2) Göstergeyi yapıştırarak ya da sıkı bağlayarak sağlamlaştırmak (sağlamlık).",2,"Doğruluk ve sağlamlık için verilen her uygun öneri 1 puan; okunurluk için verilen öneriye puan verilmez, çünkü bu ölçüt zaten tam puandır.")],"P44")
o("kuralı çıkarma ve uygulama","kolay","""Oyuncak onarım atölyesinde, tel sayısı ve boyu aynı olan iki yayın ucuna eşit sayıda özdeş bilye taşıyan kovalar asılıyor.""",
[("Yayların telinin kalınlığı ile uzaması arasındaki ilişkiyi yazınız.","Aynı yükte ince telli K yayı çok, kalın telli L yayı az uzamıştır; tel kalınlaştıkça yay daha zor uzar.",2,"\"K daha çok uzadı\" deyip telin kalınlığıyla ilişki kurmayan cevap 1 puan."),
("Bir tüyün ve dolu bir okul çantasının kuvvetini ölçecek modeller için uygun yayları seçiniz ve seçiminizi açıklayınız.","Tüy için K yayı: küçük kuvvette bile uzadığı için fark görülür. Çanta için L yayı: büyük kuvvette az uzar, bozulmadan ölçebilir.",3,"İki eşleştirmeyi doğru yapan 1 puan; K için küçük kuvvette uzama gerekçesi 1 puan, L için büyük kuvvete dayanma gerekçesi 1 puan.")],"P45")
o("genelleme sınama","kolay","""Bir öğrenci poster hazırlarken şu cümleyi yazmıştır: "Dinamometre modeli bir kez doğru hazırlanırsa bir daha denetlemeye gerek kalmaz." Öğretmeni, cümleyi lastiğin zamanla gevşeyebileceğini düşünerek yeniden değerlendirmesini istemiştir.""",
[("Posterdeki cümlenin doğru olup olmadığını gerekçesiyle değerlendiriniz.","Doğru değildir. Lastik zamanla gevşer ya da yıpranır; aynı yükte daha çok uzar ve model gerçek değerden büyük gösterir.",2,"\"Doğru değil\" deyip lastiğin gevşemesinin okunan değeri nasıl etkilediğini açıklamayan cevap 1 puan."),
("Modelin düzenli denetlenmesi için sınıfta uygulanabilecek bir yöntem yazınız.","Örnek: Her hafta değeri bilinen aynı yük asılır, okunan değer yazılır. Değer değişirse lastik yenilenir ve ölçek yeniden hazırlanır.",2,"Yalnız \"ara sıra kontrol edilir\" yazan cevap puan alamaz; bilinen yük kullanılacağını yazıp değer değişince ne yapılacağını belirtmeyen cevap 1 puan.")])
