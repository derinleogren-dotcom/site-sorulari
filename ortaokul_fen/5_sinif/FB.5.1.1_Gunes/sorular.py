KOD="FB.5.1.1"; AD="Güneş’in yapısı ve dönme hareketi ile ilgili bilgileri toplayabilme"
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../_arac"))
from ciz import *
from matplotlib.patches import FancyBboxPatch, Ellipse, Polygon, Arc
_SIRA=["Yalnız I","Yalnız II","Yalnız III","I ve II","I ve III","II ve III","I, II ve III"]
def _anahtar(v):
    if v in _SIRA: return _SIRA.index(v)
    m=re.search(r"\d[\d ]*(?:,\d+)?",v)
    return float(m.group(0).replace(" ","").replace(",",".")) if m else v
def Q(tip,kalip,kurgu,z,k,dogru,cel,coz,g=None,islev=None,sira=False,baglam=True):
    """dogru: doğru şık; cel: [(çeldirici, gerekçe) x3]; sira=True: şıklar küçükten büyüğe / öncül sırasıyla sabit"""
    c=[(dogru,None)]+list(cel)
    if sira: c.sort(key=lambda t:_anahtar(t[0]))
    d=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k.strip(),s=[a for a,_ in c],cel=[b for _,b in c],coz=coz,baglam=baglam)
    if sira: d["sira"]=True; d["dogru"]=dogru
    if g: d["g"]=g; d["islev"]=islev
    return d
def A(tip,z,k,p,g=None,islev=None):
    d=dict(tip=tip,z=z,k=k.strip(),p=p)
    if g: d["g"]=g; d["islev"]=islev
    return d
def tab(baslik,satir,gen=(5.4,2.2),fs=10.5,y=1.7,sol=False,ilk=True):
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs); t.auto_set_column_width(list(range(len(baslik)))); t.scale(1,y)
        for (i,j),c in t.get_celld().items():
            if i==0 and any("\n" in str(b) for b in baslik): c.set_height(c.get_height()*1.55)
            c.PAD=.06; c.set_edgecolor("#7a8a99")
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
            elif j==0 and ilk: c.set_text_props(weight="bold")
    return (f,gen)
def agac(kok,ust,alt,gen=(5.8,3.3)):
    """Tanılayıcı dallanmış ağaç: kök D ise üst dal, Y ise alt dal; çıkışlar 1-4"""
    def f(ax):
        ax.set_xlim(0,11.6); ax.set_ylim(0,6.6); ax.axis("off")
        def kt(x,y,t,w=3.7,h=1.5): ax.add_patch(FancyBboxPatch((x,y-h/2),w,h,boxstyle="round,pad=.05",fc="#eef5fb",ec="#35618e",lw=1.3)); ax.text(x+w/2,y,t,ha="center",va="center",fontsize=9.5)
        kt(.1,3.3,kok); kt(5,5.0,ust); kt(5,1.6,alt)
        for (x1,y1,x2,y2,h) in [(3.9,3.6,4.9,4.8,"D"),(3.9,3.0,4.9,1.8,"Y"),(8.8,5.2,9.9,5.8,"D"),(8.8,4.8,9.9,4.2,"Y"),(8.8,1.8,9.9,2.4,"D"),(8.8,1.4,9.9,.8,"Y")]:
            ok(ax,(x1,y1),(x2,y2),c="#555"); ax.text((x1+x2)/2-.05,(y1+y2)/2+(.38 if y2>y1 else -.42),h,fontsize=10,weight="bold",ha="center",va="center")
        for i,y in enumerate((5.8,4.2,2.4,.8)): ax.text(10,y,f"{i+1}. çıkış",fontsize=10,weight="bold",va="center")
    return (f,gen)
GU="#f5c518"; DU="#4a90d9"
def _yay(ax,x,y,r,a,b,c="#c0392b",lw=1.9,ry=None):
    """a'dan b dereceye yay ve ucunda ok (b>a: saat yönünün tersi)"""
    ry=ry or r; t=np.radians(np.linspace(a,b,40)); X=x+r*np.cos(t); Y=y+ry*np.sin(t); ax.plot(X[:-3],Y[:-3],c=c,lw=lw,zorder=6)
    ax.add_patch(FancyArrowPatch((X[-6],Y[-6]),(X[-1],Y[-1]),arrowstyle="-|>",mutation_scale=14,color=c,lw=lw,zorder=6))
def _disk(ax,x,y,r,lek=(),fc="#ffd65a"):
    ax.add_patch(Circle((x,y),r,fc=fc,ec="#b8860b",lw=1.3,zorder=2))
    for a,b,s in lek:  # kenara yaklaştıkça daralan leke
        w=s*max(.35,np.sqrt(max(0,1-a*a-b*b))); ax.add_patch(Ellipse((x+a*r,y+b*r),2*w*r,2*s*r,fc="#5b3a1a",ec="#a8702a",lw=1.2,zorder=3))
def _sade(ax): ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=10)
def kesitler():
    def f(ax):
        bos(ax,(-1.3,11.5),(-2.75,1.45)); G1,G2,G3="#ffe680","#ffb93c","#f58220"; K="#8d6e63"; S="#5aa7dd"
        for i,(ad,hal) in enumerate([("K",[(1,G2)]),("L",[(1,K),(.72,G2),(.4,G1)]),("M",[(1,G3),(.72,G2),(.4,G1)]),("N",[(1,G2),(.72,S),(.4,K)])]):
            for r,c in hal:
                ax.add_patch(Circle((i*3.4,0),1.15*r,fc=c,ec="#333",lw=1.2)); 
            ax.text(i*3.4,-1.65,ad,ha="center",fontsize=12,weight="bold")
        for x,c,t in [(-.9,[G1,G2,G3],"çok sıcak gaz"),(4.9,[K],"kaya"),(8.0,[S],"su")]:
            for j,q in enumerate(c): ax.add_patch(Rectangle((x+j*.5,-2.6),.5,.45,fc=q,ec="#333"))
            ax.text(x+len(c)*.5+.2,-2.38,t,fontsize=10.5,va="center")
    return (f,(5.9,2.1))
def uzaklik_gun():
    def f(ax):
        g=[1,3,5,7,9]; y=[1.0,2.7,5.0,7.3,9.0]; ax.plot(g,y,"-o",c="#b5541c"); ax.set_xticks(range(1,16,2)); ax.set_xlim(0,16); ax.set_ylim(0,10.6); ax.set_yticks(range(0,11,2)); ax.axhline(10,c="#777",ls="--",lw=1)
        ax.text(.3,9.35,"sağ kenar",fontsize=9.5,color="#555"); ax.text(12.4,.35,"sol kenar: 0",fontsize=9.5,color="#555"); ax.grid(alpha=.3); _sade(ax)
        ax.set_xlabel("Gözlem günü",fontsize=10.5); ax.set_ylabel("Lekenin sol kenara\nuzaklığı (cm)",fontsize=10.5)
    return (f,(5.2,3))
def drone():
    def f(ax):
        x=[10,20,30,40,60]; ax.plot(x,[12,6,4,3,2],"-o",c="#2c6e9b"); ax.set_xticks([0,10,20,30,40,50,60]); ax.set_ylim(0,13.5); ax.set_yticks(range(0,13,2)); ax.grid(alpha=.35); _sade(ax)
        ax.set_xlabel("Dronun depoya uzaklığı (m)",fontsize=10.5); ax.set_ylabel("Deponun fotoğraftaki\nboyu (cm)",fontsize=10.5)
    return (f,(5,2.9))
def donus_esyalari():
    def f(ax):
        bos(ax,(-1.4,11.6),(-1.95,1.6))
        for i,ad in enumerate(["Saat","Kavanoz kapağı","Vida","Musluk"]):
            x=i*3.4; r=.85
            if i==0:
                ax.add_patch(Circle((x,0),r,fc="#fff",ec="#333",lw=2))
                for k in range(12): q=np.radians(30*k); ax.plot([x+.7*np.cos(q),x+.8*np.cos(q)],[.7*np.sin(q),.8*np.sin(q)],c="#333",lw=1)
                ax.plot([x,x],[0,.62],c="#333",lw=2.5); ax.plot([x,x+.4],[0,0],c="#333",lw=3)
            elif i==1:
                ax.add_patch(Circle((x,0),r,fc="#8fc3a0",ec="#2e5d3f",lw=2)); ax.add_patch(Circle((x,0),.66,fc="none",ec="#2e5d3f"))
                for k in range(36): q=np.radians(10*k); ax.plot([x+.76*np.cos(q),x+.85*np.cos(q)],[.76*np.sin(q),.85*np.sin(q)],c="#2e5d3f",lw=.8)
            elif i==2:
                ax.add_patch(Circle((x,0),r,fc="#c9ccd1",ec="#444",lw=2)); ax.add_patch(Rectangle((x-.55,-.1),1.1,.2,fc="#555")); ax.add_patch(Rectangle((x-.1,-.55),.2,1.1,fc="#555"))
            else:
                for q in (0,90,180,270): s=np.radians(q+45); ax.add_patch(Circle((x+.6*np.cos(s),.6*np.sin(s)),.24,fc="#7fb0e0",ec="#1f4f7f")); ax.plot([x,x+.5*np.cos(s)],[0,.5*np.sin(s)],c="#1f4f7f",lw=5)
                ax.add_patch(Circle((x,0),.28,fc="#dfeaf5",ec="#1f4f7f",zorder=5))
            _yay(ax,x,0,1.2,*((25,155) if i==1 else (155,25))); ax.text(x,-1.6,ad,ha="center",fontsize=10.5,weight="bold")
    return (f,(6,1.8))
def leke_cizgi():
    def f(ax):
        x=[0,1,2,3,4]; ax.plot(x,[5500,5500,5200,3700,5500],"-o",c="#c0392b"); ax.set_xticks(x); ax.set_xticklabels(list("PRSTU")); ax.set_ylim(0,6600); ax.set_yticks(range(0,6001,1000)); ax.set_yticklabels([f"{v:,}".replace(","," ") for v in range(0,6001,1000)]); ax.grid(alpha=.35); _sade(ax)
        ax.set_xlabel("Güneş’in yüzeyindeki noktalar",fontsize=10.5); ax.set_ylabel("Sıcaklık (°C)",fontsize=10.5)
    return (f,(4.9,2.9))
def dogrulama():
    def f(ax):
        ad=["Ders kitabı","Ansiklopedi","Video","Sosyal medya"]; a=[8,12,10,20]; b=[8,9,4,5]; x=np.arange(4)
        for dx,v,c,l in [(-.2,a,"#b7c4d1","Bulunan bilgi"),(.2,b,"#3b7ea1","Doğrulanan bilgi")]:
            ax.bar(x+dx,v,.38,color=c,ec="#333",label=l)
            for i,q in enumerate(v): ax.text(i+dx,q+.4,str(q),ha="center",fontsize=10)
        ax.set_xticks(x); ax.set_xticklabels(ad); ax.set_ylim(0,25.5); ax.set_ylabel("Bilgi sayısı",fontsize=10.5); ax.legend(fontsize=10,loc="upper left"); _sade(ax)
    return (f,(5.4,3))
def araclar():
    def f(ax):
        ax.set_aspect("equal"); ax.set_xlim(-.2,29.2); ax.set_ylim(-1.9,9.2); ax.axis("off")
        for i in range(30): ax.plot([i,i],[0,9],c="#cfd8dc",lw=.7,zorder=0)
        for j in range(10): ax.plot([0,29],[j,j],c="#cfd8dc",lw=.7,zorder=0)
        for x,dm,ad in [(4,2,"K"),(12,8,"L"),(20,1,"M"),(26,4,"N")]:
            x=x if dm>1 else x+.5; ax.add_patch(Circle((x,dm/2 if dm>1 else .5),dm/2,fc=GU,ec="#8a6500",lw=1.1)); ax.text(x,-1.5,ad,ha="center",fontsize=12,weight="bold")
    return (f,(6,2.5))
def bolgeler():
    def f(ax):
        bos(ax,(-2.4,2.4),(-2.75,1.5))
        for h,a,c in [("K",270,"#ffe08a"),("L",0,"#ffc04d"),("M",90,"#ffe08a"),("N",180,"#ffc04d")]:
            ax.add_patch(Wedge((0,0),1.3,a-45,a+45,fc=c,ec="#7a5a00",lw=1.2)); q=np.radians(a); ax.text(.8*np.cos(q),.8*np.sin(q),h,ha="center",va="center",fontsize=14,weight="bold")
        dunya(ax,0,-2.2,.26); ax.text(.45,-2.2,"Dünya",fontsize=10.5,va="center"); ax.text(1.35,1.1,"Güneş",fontsize=10.5); ax.plot([0,0],[-1.88,-1.4],c="#666",lw=1,ls=":")
    return (f,(3.4,2.9))
def kavram():
    def f(ax):
        bos(ax,(0,12.2),(0,6.4))
        def kt(x,y,w,t,c): ax.add_patch(FancyBboxPatch((x-w/2,y-.42),w,.84,boxstyle="round,pad=.06",fc=c,ec="#444",lw=1.2,zorder=3)); ax.text(x,y,t,ha="center",va="center",fontsize=10.5,weight="bold",zorder=4)
        kt(6.1,5.7,2.2,"GÜNEŞ","#ffd65a")
        kt(1.9,2.7,3.5,"Çok sıcak gazlar","#fbe9c6"); kt(6.1,2.7,3.6,"İç içe katmanlar","#fbe9c6"); kt(10.3,2.7,3.3,"Koyu lekeler","#fbe9c6"); kt(10.3,.55,3.5,"Çevresi","#e8eef4")
        for a,b,n,t,(tx,ty) in [((5,5.2),(2.4,3.25),"1","oluşur",(2.3,4.55)),((6.1,5.2),(6.1,3.25),"2","yapısında vardır",(6.15,4.0)),((7.2,5.2),(9.9,3.25),"3","yüzeyinde görülür",(10.0,4.55)),((10.3,2.2),(10.3,1.08),"4","daha sıcaktır",(8.5,1.65))]:
            ok(ax,a,b,c="#555"); ax.text(tx,ty,f"{n}  {t}",ha="center",va="center",fontsize=10.5,bbox=dict(fc="white",ec="none",pad=1.5),zorder=5)
    return (f,(5.9,3.1))
def karisik():
    def f(ax):
        bos(ax,(-1.3,10.7),(-1.85,1.2))
        P=dict(M=[(-.77,.35,.12)],K=[(-.17,.35,.12),(-.93,-.3,.16)],N=[(.5,.35,.12),(-.6,-.3,.16)],L=[(.91,.35,.12),(0,-.3,.16)])
        for i,h in enumerate("KLMN"): _disk(ax,i*3.1,0,1.1,P[h]); ax.text(i*3.1,-1.7,h,ha="center",fontsize=12,weight="bold")
    return (f,(6,1.6))
def sicaklik_cubuk():
    def f(ax):
        ad=["Su kaynar","Demir erir","Lekenin ortası","Lekenin çevresi"]; v=[100,1500,3700,5500]
        b=ax.barh(ad[::-1],v[::-1],color=["#f3b13f","#8a5a2b","#8f9aa5","#7fb0e0"],ec="#333",height=.6)
        for i,q in enumerate(v[::-1]): ax.text(q+90,i,f"{q:,}".replace(","," "),va="center",fontsize=10.5)
        ax.set_xlim(0,6600); ax.set_xticks([0,2000,4000,6000]); ax.set_xticklabels(["0","2 000","4 000","6 000"]); ax.set_xlabel("Yaklaşık sıcaklık (°C)",fontsize=10.5); _sade(ax)
    return (f,(5.3,2.6))
def not_karti():
    def f(ax):
        bos(ax,(0,10),(0,5.4)); ax.add_patch(FancyBboxPatch((.2,.2),9.6,5,boxstyle="round,pad=.05",fc="#fffbea",ec="#b08a3c",lw=1.5))
        for y,a,b in [(4.5,"Konu:","Güneş’in dönmesi"),(3.5,"Bilgi:","Güneş’in ekvatoru yaklaşık 25 günde\nbir tur döner."),(2.15,"Kendi cümlem:","Güneş’in bir turu, Dünya’nın\nbir turundan çok daha uzun sürer."),(1.0,"Yazan:","Zeynep, 5-B")]:
            ax.text(.6,y,a,fontsize=10.5,weight="bold",va="center"); ax.text(3.75,y,b,fontsize=9.8,va="center")
        for y in (4.0,2.7,1.55): ax.plot([.5,9.5],[y,y],c="#e4d3a0",lw=1)
    return (f,(5.8,2.7))
def iki_gozlemci():
    def f(ax):
        bos(ax,(-3.6,4.2),(-2.6,2.6)); ax.add_patch(Circle((0,0),1.25,fc=GU,ec="#a87400",lw=1.4)); ax.plot([0,0],[1.25,1.75],c="#333",lw=2); ax.plot([0,0],[-1.25,-1.75],c="#333",lw=2)
        _yay(ax,0,.12,1.15,205,335,ry=.42)
        for s,t in ((1,"Duru\n(kuzeyden bakıyor)"),(-1,"Ege\n(güneyden bakıyor)")):
            ax.add_patch(Ellipse((0,s*2.2),.62,.34,fc="white",ec="k",lw=1.4)); ax.add_patch(Circle((0,s*2.13),.12,fc="#2c5d8a")); ax.text(.55,s*2.2,t,fontsize=10.5,va="center")
        ax.text(-2.6,1.0,"Kuzey",fontsize=10.5,ha="center"); ax.text(-2.6,-1.0,"Güney",fontsize=10.5,ha="center"); ok(ax,(-2.6,.1),(-2.6,.85),c="#555"); ok(ax,(-2.6,.0),(-2.6,-.72),c="#555")
    return (f,(4.4,3))
def mini_grafik():
    def f(ax):
        ax.set_xlim(0,24); ax.set_ylim(-2.6,8.2); ax.axis("off")
        for i,(h,v) in enumerate([("K",[2,6,6,4]),("L",[4,6,6,2]),("M",[4,6,5,2]),("N",[4,2,2,6])]):
            x=i*6.1+.7; ax.plot([x,x],[0,7.2],c="#333",lw=1); ax.plot([x,x+4.7],[0,0],c="#333",lw=1)
            for t in (2,4,6): ax.plot([x-.12,x+4.6],[t,t],c="#ccd",lw=.6); ax.text(x-.25,t,str(t),ha="right",va="center",fontsize=9)
            for j,q in enumerate(v): ax.add_patch(Rectangle((x+.3+j*1.1,0),.8,q,fc="#d9853b",ec="#333",lw=.8)); ax.text(x+.7+j*1.1,-.75,["Pt","Sa","Ça","Pe"][j],ha="center",fontsize=9)
            ax.text(x+2.35,-2.35,h,ha="center",fontsize=12,weight="bold")
    return (f,(6,2.3))
def icindekiler():
    def f(ax):
        bos(ax,(0,10),(0,6.2)); ax.add_patch(Rectangle((.2,.15),9.6,5.9,fc="#fdfaf2",ec="#777",lw=1.3)); ax.text(5,5.5,"İÇİNDEKİLER",ha="center",va="center",fontsize=11,weight="bold")
        for i,(a,b) in enumerate([("Gökyüzü gözlem araçları","6"),("Güneş’in katmanları ve lekeleri","14"),("Güneş’in dönmesi","22"),("Güneş’ten elektrik üretimi","30"),("Güneş’le ilgili masallar","38")]):
            y=4.6-i*.92; ax.text(.7,y,a,fontsize=10.5,va="center"); ax.text(9.2,y,b,fontsize=10.5,va="center",ha="right"); ax.plot([7.3,8.4],[y-.12]*2,":",c="#888",lw=1.2)
    return (f,(4.8,2.8))
def yillar():
    def f(ax):
        x=list(range(2010,2025,2)); ax.plot(x,[25,85,113,40,7,9,83,155],"-o",c="#b5541c"); ax.set_xticks(x); ax.set_ylim(0,175); ax.grid(alpha=.35); _sade(ax); ax.tick_params(labelsize=9.5)
        ax.set_xlabel("Yıl",fontsize=10.5); ax.set_ylabel("Leke sayısı\n(yıllık ortalama)",fontsize=10.5)
    return (f,(5.3,2.8))
def uc_gozlemevi():
    def f(ax):
        bos(ax,(-1.4,8.0),(-1.95,1.55)); L=[(-.45,.35,.13),(.35,.1,.1),(.1,-.5,.07)]
        for i,t in enumerate(["1. gözlemevi","2. gözlemevi","3. gözlemevi"]):
            x=i*3.3; _disk(ax,x,0,1.2,L)
            for (a,b,s),h in zip(L,"KLM"): ax.text(x+a*1.2+.27,b*1.2+.12,h,fontsize=10.5,weight="bold",ha="center",zorder=5)
            if i==1: ax.add_patch(Circle((x+.62*1.2,.55*1.2),.1,fc="#5b3a1a",ec="#a8702a",zorder=4)); ax.text(x+.62*1.2-.24,.55*1.2+.1,"N",fontsize=10.5,weight="bold",ha="center",zorder=5)
            ax.text(x,-1.75,t,ha="center",fontsize=10.5)
    return (f,(5.6,2.2))
def takvim():
    def f(ax):
        bos(ax,(0,14.4),(-1.2,9.4))
        for i,g in enumerate(["Pt","Sa","Ça","Pe","Cu","Ct","Pz"]): ax.text(1.2+i*2,8.0,g,ha="center",va="center",fontsize=10.5,weight="bold")
        ax.text(7.2,9.0,"MAYIS",ha="center",va="center",fontsize=11.5,weight="bold")
        for d in range(1,32):
            k=d-1+4; x,y=k%7,k//7; X,Y=.2+x*2,6.1-y*1.45  # 1 Mayıs cuma
            ax.add_patch(Rectangle((X,Y),2,1.45,fc="#fff",ec="#999",lw=.8)); ax.text(X+.15,Y+1.12,str(d),fontsize=9.5,va="center")
            m={3:(-.98,"K"),10:(0,"K"),16:(.93,"K"),21:(-.4,"L"),30:(-.98,"M")}.get(d)
            if m:
                ax.add_patch(Circle((X+1.35,Y+.62),.5,fc="#ffd65a",ec="#b8860b",zorder=3)); w=.15*max(.45,np.sqrt(max(0,1-m[0]**2))); ax.add_patch(Ellipse((X+1.35+m[0]*.42,Y+.62),2*w,.3,fc="#5b3a1a",zorder=4)); ax.text(X+.4,Y+.4,m[1],fontsize=10.5,weight="bold",ha="center",va="center")
    return (f,(5.6,3.8))
def plan():
    def f(ax):
        bos(ax,(0,12),(0,3.5))
        for i,(b,t) in enumerate([("1. Soru","Güneş, kendi\nçevresinde kaç\ngünde bir tur\ndöner?"),("2. Araçlar","…"),("3. Doğrulama","…"),("4. Kayıt","Öğrenme\ngünlüğü")]):
            x=.1+i*3; ax.add_patch(FancyBboxPatch((x+.05,.3),2.45,2.8,boxstyle="round,pad=.05",fc="#eef5fb" if t!="…" else "#fff",ec="#35618e",lw=1.3)); ax.text(x+1.27,2.7,b,ha="center",va="center",fontsize=9.5,weight="bold"); ax.text(x+1.27,1.35,t,ha="center",va="center",fontsize=9.2 if t!="…" else 15)
            if i<3: ok(ax,(x+2.56,1.7),(x+3.02,1.7),c="#555")
    return (f,(6,1.8))
def notlar():
    def f(ax):
        bos(ax,(0,12),(0,5.6))
        for i,t in enumerate(["Çok sıcak gazlardan\noluşur.","Kuzeyden bakılınca saat\nyönünün tersine döner.","Teleskobun önüne\ngüneş filtresi takılır.","İç içe katmanları\nvardır.","Lekelerin görüntüsü\nbeyaz ekrana düşürülür.","Ekvatoru yaklaşık\n25 günde bir tur atar."]):
            x,y=.15+(i%3)*4,2.95-(i//3)*2.75; ax.add_patch(Rectangle((x,y),3.7,2.4,fc="#fff3b0",ec="#777")); ax.text(x+.3,y+2.0,str(i+1),fontsize=11,weight="bold",ha="center",va="center"); ax.text(x+1.9,y+1.0,t,fontsize=9.5,ha="center",va="center")
    return (f,(6,2.9))
CIZ={
"P02":kesitler(),"P03":uzaklik_gun(),"P04":drone(),
"P06":tab(["Sayfa","Başlık","Hazırlayan"],[["1","Güneş Kremi Nasıl Seçilir?","Kozmetik mağazası"],["2","Güneş’in Büyük Sırrı!","Adı yazmıyor"],["3","Güneş’in Yapısı ve Lekeleri","Üniversite gözlemevi"],["4","Güneş Topla, Puan Kazan","Oyun sitesi"]],gen=(5.7,2.3)),
"P07":donus_esyalari(),"P08":leke_cizgi(),"P10":dogrulama(),
"P12":tab(["Biliyorum","Merak ediyorum","Öğrendim"],[["1. Güneş ışık yayar.","2. Güneş kaç günde\nbir tur döner?","3. Güneş’in katmanları\nvardır."],["4. Güneş bir\nyıldızdır.","5. Güneş nelerden\noluşur?","6. Lekeler neden\nkoyu görünür?"]],gen=(5.9,2.1),fs=10,y=3.0,ilk=False),
"P13":araclar(),"P16":bolgeler(),
"P17":tab(["Bilgi","Bilim kurumu\nsitesi","Ansiklopedi","İmzasız\nblog"],[["K: Güneş gazlardan oluşur.","Var","Var","Var"],["L: Güneş katmanlıdır.","Var","Var","Yok"],["M: Lekeler kaya çukurudur.","Yok","Yok","Var"],["N: Güneş döner.","Var","Var","Yok"]],gen=(5.9,2.6),fs=10),
"P19":kavram(),
"P20":tab(["Gök cismi","Ekvatorunun\nbir turu","Kutup çevresinin\nbir turu"],[["Dünya","Yaklaşık 1 gün","Yaklaşık 1 gün"],["Mars","Yaklaşık 1 gün","Yaklaşık 1 gün"],["Güneş","Yaklaşık 25 gün","Yaklaşık 36 gün"]],gen=(5.2,2.2)),
"P22":karisik(),
"P24":agac("Güneş, katı kayalardan\noluşur.","Güneş’in lekeleri\nçevresinden soğuktur.","Güneş, kendi\nçevresinde döner."),
"P26":sicaklik_cubuk(),
"P27":tab(["Yıldız","Çapı","Bize uzaklığı"],[["Güneş","1","1"],["Proxima","0,15","270 000"],["Sirius","1,7","540 000"],["Vega","2,5","1 580 000"]],gen=(4.4,2.2)),
"P28":not_karti(),"P30":iki_gozlemci(),"P31":mini_grafik(),"P33":icindekiler(),
"P34":tab(["Satır","Özellik","Güneş","Dünya"],[["1","Çok sıcak gazlardan oluşur.","✗","✗"],["2","İç içe katmanları vardır.","✓","✓"],["3","Kendi çevresinde döner.","✗","✓"],["4","Kendi ışığını yayar.","✓","✗"]],gen=(5,2.3)),
"P37":yillar(),"P39":uc_gozlemevi(),
"P40":tab(["Gözlenen özellik","K noktası","L noktası"],[["Diski baştan başa geçme süresi","Yaklaşık 6 saat","Yaklaşık 13 gün"],["Diskin ortasındaki biçimi","Düzgün daire","Düzensiz"],["Diskin kenarındaki biçimi","Düzgün daire","Daralmış"]],gen=(5.7,1.9)),
"P42":tab(["","K sayfası","L sayfası"],[["Hazırlayan","Uzay bilimleri enstitüsü","“GezginKedi” adlı kullanıcı"],["Son güncelleme","Kasım 2026","Yazmıyor"],["Kaynakça","5 bilimsel kaynak","Yok"],["Beğeni sayısı","140","25 000"]],gen=(5.9,2.3),fs=10),
"P45":takvim(),
"P46":tab(["Bölge","Yaklaşık sıcaklığı","Fotoğraftaki görünüşü"],[["Lekenin çevresi","5 500 °C","Parlak sarı"],["Lekenin kenarı","5 200 °C","Kahverengiye yakın"],["Lekenin ortası","3 700 °C","Siyaha yakın"]],gen=(5.5,1.9)),
"P48":plan(),"P51":notlar(),
}
_BOS=" No text, no letters, no numbers anywhere in the picture. Do NOT draw any empty box, frame or blank band under the panels; panels fill the image width."
GEM={
"P01":("Side view of a safe solar observation in a sunny school yard. The Sun is in the upper LEFT corner of the sky. In the middle a small refracting telescope stands on a tripod, its large front lens pointing up-left at the Sun and its small eyepiece at the lower right end. About one step behind the eyepiece, to the right, a square WHITE SCREEN stands on its own stand; the round bright image of the Sun with three small dark spots falls on this white screen. Four small plain red marker shapes float next to four places, each with a thin leader line: a red STAR next to the small eyepiece, a red TRIANGLE next to the white screen, a red CIRCLE next to the large front lens, a red SQUARE next to the Sun in the sky. Nobody looks into the telescope; a teacher and two pupils stand far to the right with no face turned to the Sun, simply waiting with notebooks.",[]),
"P05":("Four equal panels in one horizontal row on a plain dark-grey laboratory shelf, each panel showing one transparent sealed glass container of the same size and shape. Panel 1: container filled with rough brown pieces of rock. Panel 2: container half full of clear blue water with a visible flat surface. Panel 3: a sealed glass tube-like container in which a thin GAS glows bright orange-yellow and fills the whole container evenly, no flame, no liquid, no solid. Panel 4: container filled with fine beige sand with a sloping top. No hands, no labels.",["K","L","M","N"]),
"P09":("Four equal panels in one horizontal row, each with one child on a sunny day. Panel 1: indoors in a museum, a boy looks at a big wall screen showing a photo of the Sun with dark spots. Panel 2: outdoors, a girl stands with her BACK to the Sun; she holds a card with a tiny hole at shoulder height and looks down at a second white card in her other hand on which a small bright circle of light falls. Panel 3: outdoors, a boy wearing ordinary dark sunglasses lifts his head and looks straight up at the Sun, his gaze direction clearly toward the Sun; the scene must look clearly like a mistake: a worried teacher runs to him with a raised open hand to stop him. Panel 4: outdoors, a girl stands with a teacher at a telescope whose FRONT opening is completely covered with a large silvery solar filter cap; she looks into the eyepiece. The Sun is visible in panels 2, 3 and 4.",["K","L","M","N"]),
"P11":("Four food items, each cut exactly in half and shown with the cut face toward the viewer, in one horizontal row on a pale kitchen counter, well separated. Above each item one plain red marker shape. Item 1 (STAR): half an apple with core and seeds, no rings. Item 2 (TRIANGLE): half a big yellow onion with many clear CONCENTRIC round layers one inside another. Item 3 (CIRCLE): a square piece of layered cake whose layers are FLAT, stacked one above another. Item 4 (SQUARE): half a round loaf of bread with an even crumb with random small holes. No knife, no hands.",[]),
"P14":("Four equal panels in one horizontal row, each showing the same small white telescope on the same tripod in side view, pointing up-left at the Sun; nobody is near the telescopes. The large FRONT opening is at the upper left end, the small EYEPIECE at the lower right end. Panel 1: a tiny silvery filter is attached only to the small eyepiece; the front opening is open and the glass lens is visible. Panel 2: the whole front opening is covered with a smooth, intact, tight silvery filter cap; the eyepiece has nothing on it. Panel 3: a silvery filter cap covers the front opening but it has a long tear and two clearly visible holes in it. Panel 4: a silvery filter cap covers only the lower HALF of the front opening, it hangs crooked and the upper half of the lens is open. The difference at the front opening must be easy to see.",["K","L","M","N"]),
"P15":("Four equal panels in one horizontal row showing steps of making a layered ball model from modelling dough, only the hands of a child are visible, plain table. In the upper left corner of each panel one plain red marker shape. Panel 1 (SQUARE): a ball with an orange outer coat that is being completely wrapped with a sheet of YELLOW dough, wrapped about half. Panel 2 (STAR): a small plain WHITE ball of dough alone in the palm. Panel 3 (CIRCLE): the finished yellow ball with a wedge cut out, the cut shows three concentric layers from the inside to the outside: white, orange, yellow. Panel 4 (TRIANGLE): the small white ball being wrapped with a sheet of ORANGE dough, about half wrapped. No arrows.",[]),
"P18":("A wide view over a flat green field from behind the shoulder of a boy who looks at the horizon, Sun not visible, light clouds. Quite near the boy, on the left, a small toy kite shaped like a plane flies on a string, red TRIANGLE marker next to it. Very far away on the right, high in the hazy sky, a real passenger airliner flies, red STAR marker next to it. In the picture the toy kite and the distant airliner are drawn with EXACTLY the same length. A tiny airport tower and tiny houses under the airliner show that it is very far away and really huge.",[]),
"P21":("Four equal panels in one horizontal row, each with one source of information. In the upper left corner of each panel one plain red marker shape. Panel 1 (STAR): a thick, old, dusty encyclopedia with worn leather cover lying closed on a shelf, a small faded picture of the Sun on the cover. Panel 2 (TRIANGLE): a control room of a solar observatory with a large bright live screen showing the Sun disc with several dark spots, a dome and telescope visible through the window, daylight. Panel 3 (CIRCLE): a child's hand-made drawing of a smiling Sun pinned on a fridge door. Panel 4 (SQUARE): a framed black-and-white old photo of the Sun hanging in a museum hall with a rope barrier.",[]),
"P23":("Four equal panels in one horizontal row, all with the same long straight wooden pier seen from the side and the same camera on a tripod at the left end of the pier. A row of identical wooden posts along the pier marks equal distances (five posts in every panel). Panel 1: a BIG red beach ball lies at the SECOND post. Panel 2: a SMALL red ball, one third as wide as the big one, lies at the second post. Panel 3: the same BIG red beach ball as in panel 1 (true size identical) lies at the FIFTH post. Panel 4: a MEDIUM red ball, two thirds as wide as the big one, lies at the third post. Pure side view, no perspective shrinking, all balls same red colour.",["K","L","M","N"]),
"P25":("One wide scene inside a planetarium hall in front of a big glowing screen with a picture of the Sun with dark spots. Four children side by side, well separated, each with one plain red marker shape above the head. Child 1 (STAR) draws the Sun and its spots in an open notebook. Child 2 (TRIANGLE) takes a photo of the screen with a tablet, the picture is visible on the tablet. Child 3 (CIRCLE) sits with empty hands resting on the knees and just watches the screen, nothing else near the child. Child 4 (SQUARE) speaks into a small voice recorder held near the mouth. Friendly faces.",[]),
"P29":("Three equal panels in one horizontal row, each showing the same yellow Sun model ball and the same small grey electric motor, with one thick red motion arrow. Panel 1: the motor stands at the centre of a round table and turns a long horizontal arm; the yellow ball sits at the end of the arm; the red arrow is a large circle around the table showing that the ball travels around the table. Panel 2: the motor hangs from a bracket directly above the ball and a short vertical rod goes from the motor straight into the top of the ball; the red arrow is a small circular arrow wrapped around the rod, the ball stays at the same place. Panel 3: the motor pulls a string over a pulley and the ball hangs on the string; the red arrow is a vertical double-headed arrow.",["K","L","M"]),
"P32":("Two equal panels side by side showing the same bakery counter from behind the same seated girl; the girl, her chair and the counter are in EXACTLY the same position in both panels. On the counter a round yellow cake stands on a round cake stand with a small foot. The cake has different big sugar decorations on its side. Left panel: the decoration directly facing the girl is a red STAR; at the left edge of the visible side of the cake one part of a green TRIANGLE can be seen. Right panel: the decoration directly facing the girl is the green TRIANGLE; the red star is now at the right edge of the visible side of the cake. Nobody touches the cake, no arrows.",[]),
"P35":("A close-up of a small part of the bright orange-yellow surface of the Sun with a fine grainy texture filling the whole picture. In the centre one large irregular dark sunspot with a nearly black middle and a brown rim. For size comparison the Earth, a small blue-green globe, is placed next to the spot on the right, drawn to scale: the sunspot is about FOUR times as wide as the Earth. Nothing else.",[]),
"P36":("Two equal panels side by side, each showing one globe with a quarter cut away so that the inside is visible. Left panel: the Earth, blue oceans and green-brown land on the outside with a thin brown solid crust; inside three clearly visible concentric layers of different thickness in dark orange, orange and light yellow. Right panel: the Sun, glowing orange outside with small flame-like gas arcs along the edge and two small dark spots on its surface; inside three clearly visible concentric glowing layers of different thickness from orange to white-yellow. Both globes are drawn with the same size although they are not to scale. No lines, no arrows.",["Dünya","Güneş"]),
"P38":("A blacksmith's workshop, dim light. One long horizontal iron bar rests on two supports, with one end just taken out of the fire. The bar shows four clearly different zones from left to right, each with one small plain red marker shape above it and a thin leader line: zone 1 (STAR) shines very bright yellow-white; zone 2 (TRIANGLE), a small patch in the MIDDLE of the very bright yellow-white part, glows clearly darker, dull dark red, and is surrounded on both sides by the bright zone; zone 3 (CIRCLE) again very bright yellow; zone 4 (SQUARE), the far right end of the bar, is plain cold black-grey iron, not glowing at all, held by a gloved hand. Only the gloved hand of the blacksmith is visible.",[]),
"P41":("One large hand-made Sun model on a wooden stand in a classroom, with a quarter cut away. The outer surface is yellow sponge with four small dark brown felt patches glued on it. In the cut three concentric layers of sponge are visible: outer yellow, middle orange, innermost white. The model stands still on a fixed foot; no motor, no lamp, no arrow, no other planet.",[]),
"P43":("Side view of a school yard on a sunny day, nobody in the picture. A telescope stands on a tripod with its large front lens uncovered and pointing up-left at the Sun; the bare glass is clearly visible. Beside it a small table carries a round silvery solar filter cap of the same size as the front opening. On the grass, far from the telescope, a white square screen on a stand lies fallen flat on its side, unused. A row of empty chairs waits in the shade of a tree.",[]),
"P44":("A long straight empty street at dusk seen from the middle of the sidewalk at eye level, strong one-point perspective. Along the right side stand six street lamps of exactly the same model at equal distances; the nearest lamp fills nearly the whole height of the picture, each further lamp looks smaller, the sixth lamp near the horizon looks tiny. The lamps are off. No cars, no people, no Sun.",[]),
"P47":("A smiling boy in a sports hall balances an orange basketball on the tip of his raised index finger; the ball spins in place around a vertical axis, shown by one curved red arrow wrapped horizontally around the ball and light motion lines. The finger and the boy do not move. Nothing else in the hall.",[]),
"P49":("Top-down view of a classroom table with separate, easy to recognise craft materials for one model, each exactly once unless stated: one white polystyrene ball cut into two halves, one block of yellow modelling dough, one block of orange modelling dough, one sheet of black felt, one long thin wooden stick, one cardboard base with a hole in the middle, one pair of scissors, one plain globe of the Earth the size of a small bead. Everything is separate, nothing is assembled, no hands.",[]),
"P50":("A historical scene around the year 1610 in a dark room: an astronomer in old European clothes stands beside a long simple telescope tube fixed on a wooden stand; the tube passes through a hole in the closed window shutter, pointing outside toward the Sun. Behind the eyepiece of the telescope a sheet of white paper is fixed on a board; a bright round image of the Sun with a few dark spots falls on the paper. The astronomer looks at the PAPER, never into the telescope, and traces the spots with a quill pen. A few finished sheets with circles and dark dots hang on the wall.",[]),
"P52":("Two equal panels side by side, each showing a child outdoors who stands with the BACK to the Sun and holds a closed cardboard tube-box so that sunlight coming over the shoulder enters through a tiny hole in the back end; the side wall of the box is drawn cut away so that the inside is visible. Inside, a thin beam of light goes from the tiny hole to the white screen at the other end, where a small round bright circle appears; the child looks at this screen through a side opening. Left panel: a SHORT box, the bright circle on the screen is very small. Right panel: a box THREE times as long, the bright circle on the screen is three times as wide. The Sun is in the upper corner behind the child in both panels. The holes are identical.",["Kısa kutu","Uzun kutu"]),
}
GEM={k:(a+_BOS,b) for k,(a,b) in GEM.items()}
T=[
Q("karar_verme","görselli","KG8","kolay","""Fen kulübü, Güneş lekelerini görmek için bahçeye bir teleskop kuruyor. Teleskopta güneş filtresi yok. Bu yüzden öğretmen, teleskobun arkasına beyaz bir ekran koyuyor ve kimsenin teleskoba yaklaşmamasını istiyor.

**Öğrenciler lekeleri güvenle görmek için hangi işaretin gösterdiği yere bakmalıdır?**""",
"Üçgen",[("Yıldız","Göz merceğine bakmayı normal sayar; filtresiz teleskopta toplanan ışık göze kalıcı zarar verir."),("Daire","Ön mercekten bakılabileceğini sanır; ön mercek ışığın teleskoba girdiği yerdir, görüntü orada oluşmaz."),("Kare","Çıplak gözle Güneş’e bakmayı güvenli sanır; hiçbir gözlemde doğrudan Güneş’e bakılmaz.")],
"Üçgen, Güneş’in görüntüsünün düştüğü beyaz ekranı gösterir. Ekrana bakan kişi Güneş’e değil yalnız görüntüye bakar, lekeler de bu görüntüde koyu noktalar olarak görünür. Yıldız göz merceğini, daire ön merceği, kare gökyüzündeki Güneş’i gösterir; filtre olmadığı için bunların hiçbirine bakılmaz.","P01","Öğrenci işaretlerin düzeneğin hangi parçasını gösterdiğini yalnız görselden alır."),
Q("model_benzetme","görselli","KG12","kolay","""Bir bilim dergisinin çizeri Güneş’in içini anlatacak. Elindeki bilgi notunda “Güneş çok sıcak gazlardan oluşur ve iç içe katmanları vardır.” yazıyor. Çizer dört kesit hazırlıyor ve kullandığı renklerin anlamını altına ekliyor.

**Bilgi notundaki iki özelliği birlikte gösteren kesit hangisidir?**""",
"M",[("K","Yalnız gaz olmasına bakar; bu kesitte tek bölüm vardır, katmanlar gösterilmemiştir."),("L","Yalnız katman sayısına bakar; bu kesitin en dış katmanı kayadır."),("N","İç içe bölümleri görünce yeterli sayar; bu kesitin içinde su ve kaya vardır.")],
"Uygun kesitte birden çok katman olmalı ve bütün katmanlar gazı gösteren renklerle boyanmalıdır. M kesitinde iç içe üç bölüm vardır ve üçü de gaz rengindedir. L ve N kesitleri de katmanlıdır ama içlerinde kaya ya da su bulunur; K kesitinde ise katman yoktur.","P02","Öğrenci katman sayısını ve maddelerini yalnız kesitlerden ve renk anahtarından okur."),
Q("kaynak_secme","bağlam","KG8","kolay","""Bilgisayar laboratuvarındaki Nehir, “Güneş kendi çevresindeki bir turunu ne kadar sürede tamamlar?” sorusunun yanıtını arıyor. Arama kutusuna yazdığı ilk sözcük “Güneş” oluyor ve karşısına binlerce ilgisiz sayfa çıkıyor.

**Nehir’in aradığı bilgiye daha çabuk ulaşması için arama kutusuna ne yazması uygundur?**""",
"Güneş dönme süresi",[("Güneş doğuş saati","Dönme ile gün doğumunu karıştırır; doğuş saati bir yerdeki takvim bilgisidir."),("Güneş resimleri boyama","Yalnız “Güneş” sözcüğüne bakar; boyama sayfaları süre bilgisi vermez."),("Güneş sistemi oyunları","Konuya yakın bir söz seçer ama oyun sayfaları sorunun yanıtını vermek için hazırlanmaz.")],
"Arama sözcükleri sorunun ana kavramlarını taşımalıdır. Nehir’in sorusunda Güneş, dönme ve süre kavramları vardır; bu üçünü birlikte yazarsa ilgisiz sayfalar azalır. Gün doğumu saati Dünya’daki bir yerle ilgilidir ve Güneş’in bir turunun süresini vermez."),
Q("grafik_yorumlama","grafikli","KG5","zor","""Güneş filtreli teleskopla çalışan bir gözlemevi, bir Güneş lekesini iki günde bir çiziyor. Her çizimde Güneş’in çapı 10 cm. Görevli, lekenin sol kenara uzaklığını grafiğe işliyor. Dünya’dan bakıldığında Güneş bir turunu yaklaşık 27 günde tamamlar ve bu leke bir aydan uzun süre yok olmuyor.

**Görevli 15. gün yeni bir çizim yaparsa bu lekeyle ilgili hangi durumla karşılaşır?**""",
"Leke görünmez; Güneş’in arka yüzündedir.",[("Leke diskin tam ortasında görünür.","Lekenin sağ kenardan geri döndüğünü düşünür; Güneş hep aynı yönde döner."),("Leke sağ kenarın dibinde durmaktadır.","9. günden sonra lekenin durduğunu sanır; Güneş dönmeyi sürdürür."),("Leke yeniden sol kenarda görünür.","Turun 15 günde bittiğini sanır; bir tur yaklaşık 27 gün sürer.")],
"Grafikte leke 1. günde sol kenara 1 cm, 9. günde 9 cm uzaktadır; yani 9. günde sağ kenara çok yaklaşmıştır. Güneş aynı yönde dönmeyi sürdürdüğü için leke birkaç gün içinde sağ kenardan arka yüze geçer. Diskin önünü geçmesi yarım tur, yani yaklaşık 13-14 gün sürer; arka yüzü geçmesi de o kadar sürer. Bu yüzden 15. günde leke arkadadır, sol kenardan yeniden görünmesi için birkaç hafta geçmelidir.","P03","Öğrenci lekenin 9. günde sağ kenara vardığını yalnız grafikten çıkarır."),
Q("grafik_yorumlama","öncüllü","KG3","orta","""Bir tarım kooperatifi, su deposunu dronla fotoğraflıyor. Dron depodan uzaklaşırken aynı ayarla çekim yapılıyor ve deponun her fotoğraftaki boyu ölçülüyor.

**Bu ölçümlerle ilgili**
I. Dronun uzaklığı artınca deponun fotoğraftaki boyu küçülmüştür.
II. Dron 60 m uzaktayken deponun gerçek boyu 2 cm olmuştur.
III. Çok büyük olan Güneş’in gökyüzünde küçük görünmesi benzer biçimde açıklanabilir.

**yargılarından hangileri doğrudur?**""",
"I ve III",[("Yalnız I","Grafiği doğru okur ama uzaklık ilişkisini Güneş’e taşıyamaz; Güneş de çok uzak olduğu için küçük görünür."),("I ve II","Fotoğraftaki boyu gerçek boy sanır; deponun kendisi hiç değişmemiştir."),("II ve III","2 cm değerini deponun gerçek boyu sanır ve grafikteki azalmayı gözden kaçırır.")],
"I doğrudur: uzaklık 10 m’den 60 m’ye çıkarken fotoğraftaki boy 12 cm’den 2 cm’ye iner. II yanlıştır; 2 cm deponun yalnız fotoğraftaki boyudur, gerçek boyu değişmez. III doğrudur; Güneş de Dünya’dan çok büyüktür ama çok uzakta olduğu için küçük görünür.","P04","Öğrenci uzaklık ile fotoğraftaki boy arasındaki ilişkiyi yalnız grafikten okur.",sira=True),
Q("model_benzetme","görselli","KG12","kolay","""Kimya haftası için hazırlanan sergide dört kapalı cam kap var. Rehber, ziyaretçilere “Bunlardan yalnız birindeki madde, bulunduğu hâl bakımından Güneş’i oluşturan maddeye benzer.” diyor.

**Rehberin anlattığı kap hangisidir?**""",
"M",[("K","Güneş’in Dünya gibi kayalardan oluştuğunu sanır; Güneş’te katı bir yüzey yoktur."),("L","Güneş’in akan bir sıvıdan oluştuğunu düşünür; kaptaki su sıvı hâldedir."),("N","Parlak sarı rengi görünce kumu Güneş’e benzetir; kum taneleri katıdır.")],
"Güneş çok sıcak gazlardan oluşur. M kabında kabın her yerine yayılmış ve ışık veren bir gaz vardır, bu yüzden Güneş’e hâli bakımından benzeyen odur. Kaya parçaları ve kum katı, su ise sıvıdır.","P05","Öğrenci kaplardaki maddelerin hâlini yalnız görselden anlar."),
Q("kaynak_secme","tablolu","KG8","orta","""Güneş lekelerini araştıran Doruk, internette çıkan dört sonucu tabloya yazıyor. Yalnız birini açıp okuyacak kadar zamanı var. Seçeceği sayfanın hem konusunun uygun hem de hazırlayanının güvenilir olmasını istiyor.

**Tablodaki sayfalardan hangisi Doruk’un iki koşulunu da sağlar?**""",
"3. sayfa",[("1. sayfa","Hazırlayanın belli olmasını yeterli sayar; mağazanın sayfası krem seçimini anlatır."),("2. sayfa","Başlığın ilgi çekici olmasına kapılır; sayfayı kimin yazdığı belli değildir."),("4. sayfa","Başlıkta Güneş geçmesini yeterli bulur; bu sayfa bilgi değil oyun sunar.")],
"Önce konuya bakılır: lekelerle ilgili olan sayfa üçüncüsüdür. Sonra hazırlayana bakılır; üniversite gözlemevi bu konuda çalışan, adı belli bir kurumdur. İkinci sayfanın hazırlayanı yazmadığı için bilgisi denetlenemez, öteki iki sayfa ise konuyla ilgili değildir.","P06","Öğrenci sayfaların konusunu ve hazırlayanını yalnız tablodan alır.",sira=True),
Q("karsilastirma","görselli","KG16","kolay","""Bir öğretmen, kuzeyden bakıldığında Güneş’in hangi yönde döndüğünü evdeki eşyalarla anlatmak istiyor. Dört eşyaya üstten bakıyor ve dönme yönlerini okla çiziyor.

**Hangi eşyanın oku Güneş’in dönme yönünü anlatmak için kullanılabilir?**""",
"Kavanoz kapağı",[("Saat","Güneş’in saatle aynı yönde döndüğünü sanır; kuzeyden bakınca dönme yönü bunun tersidir."),("Vida","Sıkılan vidanın yönünü saat yönünün tersi sanır; oku saat yönünü gösterir."),("Musluk","Okun ucuna bakmadan karar verir; musluğun oku da saat yönündedir.")],
"Güneş’e kuzeyden bakıldığında saat yönünün tersine döndüğü görülür. Çizimlerde yalnız kavanoz kapağının oku saat yönünün tersini gösterir. Saatin, vidanın ve musluğun okları saat yönündedir.","P07","Öğrenci eşyaların dönme yönünü yalnız oklardan belirler."),
Q("grafik_yorumlama","grafikli","KG15","orta","""Güneş’i inceleyen bir uzay aracı, yüzeyde bir çizgi boyunca sıralanan P, R, S, T ve U noktalarının sıcaklığını ölçüyor. Bu çizgi bir Güneş lekesinin üzerinden geçiyor. Güneş’in yüzeyindeki bir yer çevresine göre ne kadar soğuksa fotoğrafta o kadar koyu görünür.

**Grafiğe göre fotoğraftaki en koyu nokta hangisidir?**""",
"T",[("P","En sıcak yerin en koyu olacağını düşünür; metindeki ilişki bunun tersidir."),("S","Sıcaklığın düşmeye başladığı ilk noktayı seçer; en düşük değer burada değildir."),("U","Çizginin son noktasına bakar; burada sıcaklık yeniden 5 500 °C’a çıkmıştır.")],
"En koyu nokta, sıcaklığı en düşük olan noktadır. Grafikte P, R ve U yaklaşık 5 500 °C, S yaklaşık 5 200 °C, T ise 4 000 °C’un altındadır. Bu yüzden en koyu görünen yer T’dir; S noktası da lekenin içindedir ama T kadar soğuk değildir.","P08","Öğrenci noktaların sıcaklığını yalnız grafikten okur."),
Q("karar_verme","görselli","KG8","kolay","""Güneş haftasında çekilen dört fotoğraf, göz sağlığı panosu için inceleniyor. Panoda üç doğru davranış ve bir yanlış davranış yer alacak. Yanlış davranışın üzerine kırmızı çarpı konacak.

**Kırmızı çarpı hangi fotoğrafın üzerine konmalıdır?**""",
"M",[("K","Ekrandaki Güneş fotoğrafına bakmayı da tehlikeli sanır; ekran görüntüsü gözü Güneş ışığı gibi etkilemez."),("L","Güneşli havada yapılan her gözlemi yanlış sayar; bu çocuk Güneş’e arkasını dönmüş, karttaki görüntüye bakmaktadır."),("N","Teleskopla bakmayı her durumda yanlış sayar; bu teleskobun önü güneş filtresiyle tümüyle kapatılmıştır.")],
"M fotoğrafındaki çocuk sıradan güneş gözlüğüyle doğrudan Güneş’e bakmaktadır; güneş gözlüğü gözü bu ışıktan korumaz, öğretmen de onu durdurmaya çalışmaktadır. Ekrandan izlemek, arkası Güneş’e dönükken karttaki görüntüye bakmak ve önü filtreli teleskobu öğretmenle kullanmak güvenlidir.","P09","Öğrenci her çocuğun nereye ve neyle baktığını yalnız görselden anlar."),
Q("dogrulama","öncüllü","KG1","zor","""Dört gruba ayrılan bir sınıf, Güneş hakkında farklı kaynaklardan bilgi topluyor. Gruplar her bilgiyi öğretmenin önerdiği bilimsel kaynaklarla karşılaştırıyor ve kaçının doğrulandığını grafikte gösteriyor.

**Sınıfın grafiğine göre**
I. Doğrulanan bilgi sayısı en çok ansiklopedidedir.
II. Bulunan bilgilerin tümü yalnız ders kitabında doğrulanmıştır.
III. Doğrulanmayan bilgi sayısı video ile sosyal medyada eşittir.

**yargılarından hangileri doğrudur?**""",
"I ve II",[("Yalnız II","En uzun sütuna bakıp sosyal medyayı birinci sanır; doğrulanan bilgi sayısı orada 5’tir."),("I ve III","Ders kitabında iki sütunun eşit olduğunu gözden kaçırır; video ile sosyal medyayı da çıkarma yapmadan eşit sayar."),("I, II ve III","Doğrulanan 4 ile 5 birbirine yakın olduğu için doğrulanmayanları da eşit sanır.")],
"I doğrudur; doğrulanan bilgiler 8, 9, 4 ve 5’tir, en büyüğü ansiklopedinin 9’udur. II doğrudur; yalnız ders kitabında bulunan ve doğrulanan sayılar eşittir, 8 ve 8. III yanlıştır; videoda 10 − 4 = 6, sosyal medyada 20 − 5 = 15 bilgi doğrulanmamıştır.","P10","Öğrenci bulunan ve doğrulanan bilgi sayılarını yalnız grafikten okur.",sira=True),
Q("model_benzetme","görselli","KG12","kolay","""Aşçılık atölyesinde sıra Güneş’i anlatan bir yiyecek tabağına geliyor. Usta, ortadan ikiye kesilmiş dört yiyeceği yan yana koyuyor ve Güneş’in iç içe katmanlarını gösterecek olanı arıyor.

**Usta hangi işaretli yiyeceği seçmelidir?**""",
"Üçgen",[("Yıldız","Çekirdekli olmasına bakar; elmada iç içe dizilmiş halkalar yoktur."),("Daire","Katman sözcüğünü üst üste dizilmek olarak anlar; pastanın katları düzdür, birbirini çevrelemez."),("Kare","Yuvarlak dış biçime bakar; ekmeğin içinde ayrı katmanlar görülmez.")],
"Güneş’in katmanları iç içedir, her katman içindekini her yandan sarar. Üçgenle işaretlenen yarım soğanda halkalar birbirini bu biçimde çevreler. Pastanın da katmanları vardır ama bunlar üst üste konmuş düz katlardır.","P11","Öğrenci yiyeceklerin iç yapısını yalnız görselden karşılaştırır."),
Q("hata_bulma","tablolu","KG4","kolay","""Öğrenme matrisi, bir konuda bilinenleri, merak edilenleri ve öğrenilenleri ayrı sütunlara yazmaya yarar. Güneş konusunu bitiren Asya, matrisini doldururken bir maddeyi yanlış sütuna yazmıştır.

**Asya’nın matrisinde yeri değişmesi gereken madde hangisidir?**""",
"6",[("2","Soru biçimindeki maddenin yanlış yerde olduğunu düşünür; bu soru merak sütunundadır, yeri doğrudur."),("3","Katman bilgisini baştan bilinen sayar; bu cümle araştırma sonunda ulaşılan bir bilgidir."),("4","Güneş’in yıldız olduğunu yanlış bilgi sanır; doğru bir ön bilgidir, yeri de uygundur.")],
"“Öğrendim” sütununda yanıtı bulunmuş bilgiler yer alır. 6. madde ise “Lekeler neden koyu görünür?” diye bir sorudur, bu yüzden “Merak ediyorum” sütununa taşınmalıdır. 2. madde de sorudur ama zaten doğru sütundadır.","P12","Öğrenci maddelerin hangi sütunda durduğunu yalnız tablodan görür.",sira=True),
Q("veri_yorumlama","görselli","KG14","zor","""Dört uzay aracı, aynı kamerayla Güneş’in birer fotoğrafını çekiyor. Fotoğraflar aynı kareli zemine yerleştiriliyor. Mühendis, uzaklık iki katına çıkınca Güneş’in fotoğraftaki çapının yarıya indiğini biliyor. N aracı Güneş’e 100 milyon km uzaktadır.

**Mühendis M aracının Güneş’e uzaklığını kaç milyon km bulur?**""",
"400",[("25","İlişkiyi ters kurar; küçük görüntünün yakından çekildiğini sanıp 100’ü 4’e böler."),("200","Çapın yalnız bir kez yarıya indiğini düşünür; 4 kareden 2 kareye inişte durur."),("300","Çaplar arasındaki 3 karelik farkı 100 ile çarpar; ilişki farkla değil katla kurulur.")],
"N fotoğrafında Güneş’in çapı 4 kare, M fotoğrafında 1 karedir. Çap 4’ten 2’ye inerken uzaklık 100’den 200’e, 2’den 1’e inerken 200’den 400’e çıkar. Demek ki M aracı Güneş’e 400 milyon km uzaktadır; Güneş’in kendisi küçülmemiş, araç uzaklaşmıştır.","P13","Öğrenci N ve M görüntülerinin çapını yalnız kareleri sayarak bulur.",sira=True),
Q("karar_verme","görselli","KG8","orta","""Bir gökyüzü topluluğu, okulda Güneş gözlemi yapmadan önce dört teleskobu denetliyor. Kurala göre güneş filtresi, ışığın girdiği ön açıklığı tümüyle kapatmalı ve üzerinde yırtık ya da delik bulunmamalıdır.

**Denetimden geçen teleskop hangisidir?**""",
"L",[("K","Filtrenin takılı olmasını yeterli sayar; filtre küçük göz merceğindedir, ön açıklık açıktır."),("M","Filtrenin yerine bakar ama sağlamlığına bakmaz; bu filtre yırtık ve deliklidir."),("N","Ön taraftaki filtreyi görünce onaylar; filtre açıklığın yalnız yarısını kapatmaktadır.")],
"İki koşul birlikte aranır: filtre ön açıklığın tamamını kapatmalı ve sağlam olmalıdır. L teleskobunda filtre önde, tam oturmuş ve yırtıksızdır. K’de filtre yanlış uçtadır, M’de delikler vardır, N’de ise ışık açık kalan yarıdan girer; bu üç teleskopla Güneş’e bakılmaz.","P14","Öğrenci filtrenin yerini ve sağlamlığını yalnız görselden denetler."),
Q("surec_siralama","görselli","KG17","kolay","""Oyun hamuruyla katmanlı bir Güneş maketi yapan Mete, her aşamada bir fotoğraf çekiyor. Fotoğrafları telefonundan aktarırken sıraları karışıyor. Mete makete en iç katmandan başlamıştı.

**Fotoğrafların doğru sırası hangisidir?**""",
"Yıldız - üçgen - kare - daire",[("Yıldız - kare - üçgen - daire","Turuncu ile sarı katmanın sırasını karıştırır; sarı hamur turuncunun üzerine sarılmaktadır."),("Daire - kare - üçgen - yıldız","Sırayı tersinden kurar; kesilmiş maket ilk değil son aşamadır."),("Yıldız - üçgen - daire - kare","Kesme işini sarı katmandan önceye koyar; kesitte sarı katman da görünmektedir.")],
"Başlangıçta yalnız küçük beyaz top vardır, bu yıldızlı fotoğraftır. Sonra beyaz top turuncu hamurla sarılır (üçgen), ardından turuncu top sarı hamurla sarılır (kare). En son bir dilim kesilir ve iç içe üç katman görünür (daire).","P15","Öğrenci her aşamada hangi katmanın eklendiğini yalnız fotoğraflardan görür."),
Q("veri_yorumlama","görselli","KG16","zor","""Bir bilgisayar programında Güneş’in yüzeyi dört eşit bölgeye ayrılıyor ve Güneş’e kuzeyden bakılıyor. Başlangıçta K bölgesinin ortası Dünya’ya dönük. Güneş, Dünya’dan bakıldığında bir turunu yaklaşık 27 günde tamamlıyor. Programda Dünya hep aynı yerde gösteriliyor.

**Yaklaşık 20 gün sonra hangi bölge Dünya’ya dönük olur?**""",
"L",[("K","Bir turun tamamlandığını düşünür; K bölgesi 27. günde yeniden Dünya’ya döner."),("M","Yarım tur hesaplar; M bölgesi yaklaşık 13-14. günde Dünya’ya dönüktür."),("N","Süreyi doğru hesaplar ama Güneş’i saat yönünde döndürür; dönme yönü bunun tersidir.")],
"20 gün, 27 günün yaklaşık dörtte üçüdür. Kuzeyden bakılınca Güneş saat yönünün tersine döner; alttaki K sağa giderken soldaki N alta, yani Dünya’nın karşısına gelir. Sıra K, N, M, L biçiminde ilerler; yaklaşık 7. günde N, 14. günde M, 20. günde L Dünya’ya dönük olur.","P16","Öğrenci bölgelerin ve Dünya’nın yerini yalnız çizimden alır."),
Q("dogrulama","tablolu","KG18","orta","""Üç kaynağı karşılaştıran Lina, bulduğu dört bilginin her kaynakta yazıp yazmadığını tabloya işliyor. Öğretmeni, imzasız bir kaynakta tek başına duran bilginin deftere geçirilmemesini söylüyor.

**Lina hangi bilgiyi defterine geçirmemelidir?**""",
"M",[("K","Blogda da yazan bilgiyi şüpheli sayar; bu bilgi iki güvenilir kaynakta da vardır."),("L","Blogda bulunmayan bilginin yanlış olduğunu sanır; öteki iki kaynak bu bilgiyi doğrular."),("N","Bir kaynakta eksik olmasını yanlışlık sayar; bilim kurumu ve ansiklopedi aynı bilgiyi verir.")],
"M bilgisi yalnız imzasız blogda vardır; bilim kurumunun sitesi ve ansiklopedi bunu desteklemez. Bu bilgi ayrıca yanlıştır, çünkü lekeler kaya çukuru değil, çevresinden daha soğuk bölgelerdir. Öteki üç bilgi en az iki güvenilir kaynakta yer aldığı için kaydedilebilir.","P17","Öğrenci hangi bilginin hangi kaynakta yazdığını yalnız tablodan okur."),
Q("neden_sonuc","görselli","KG18","kolay","""Çayırda oturan Ömer, yakınındaki oyuncak uçurtma ile ufuktaki yolcu uçağını aynı büyüklükte görüyor. Uçurtmanın yanında üçgen, uçağın yanında yıldız işareti var. Bu durum ona Güneş’in gökyüzündeki görünüşünü hatırlatıyor.

**Güneş hangi işaretli cisme ve hangi nedenle benzetilebilir?**""",
"Yıldız; çok büyük olduğu hâlde uzakta olduğu için küçük görünür.",[("Üçgen; küçük olduğu hâlde yakında olduğu için büyük görünür.","Güneş’i küçük ve yakın bir cisim sanır; Güneş çok büyük ve çok uzaktır."),("Yıldız; havada hızlı hareket ettiği için küçük görünür.","Doğru cismi seçer ama nedeni hıza bağlar; görünen büyüklüğü uzaklık değiştirir."),("Üçgen; gerçek büyüklüğü her gün azaldığı için küçük görünür.","Görünen küçüklüğü gerçek küçülme sanır; cisimlerin gerçek büyüklüğü değişmez.")],
"Yıldızla işaretlenen yolcu uçağı gerçekte uçurtmadan çok büyüktür ama ufukta olduğu için onunla aynı büyüklükte görünür. Güneş de Dünya’dan çok büyüktür; çok uzakta olduğu için gökyüzünde küçük görünür. Uçurtma ise yakında olan küçük bir cisimdir.","P18","Öğrenci hangi cismin yakında, hangisinin uzakta ve büyük olduğunu yalnız görselden anlar."),
Q("hata_bulma","görselli","KG4","orta","""Kavram haritası hazırlayan bir grup, Güneş’le ilgili kutuları numaralı oklarla birbirine bağlıyor. Okların üzerindeki sözler, iki kutu arasındaki ilişkiyi anlatıyor. Gruptan biri, bir okun sözünün bilimsel olmadığını söylüyor.

**Düzeltilmesi gereken ok hangisidir?**""",
"4",[("1","Güneş’in kayalardan oluştuğunu sanır; Güneş çok sıcak gazlardan oluşur, bu ok doğrudur."),("2","Katmanların yalnız Dünya’da bulunduğunu düşünür; Güneş’in de iç içe katmanları vardır."),("3","Güneş’in yüzünün her yerinin aynı parlaklıkta olduğunu sanır; yüzeyde koyu lekeler görülür.")],
"4 numaralı ok “Koyu lekeler çevresinden daha sıcaktır.” demektedir. Oysa lekeler çevrelerinden daha soğuk oldukları için koyu görünür; okun sözü “daha soğuktur” olmalıdır. Güneş’in gazlardan oluşması, katmanlı olması ve lekelerinin bulunması doğru ilişkilerdir.","P19","Öğrenci kutular arasındaki ilişkileri yalnız kavram haritasından okur.",sira=True),
Q("veri_yorumlama","tablolu","KG15","zor","""Gök cisimlerinin dönme sürelerini araştıran Kuzey, üç gök cismi için iki ayrı ölçüm buluyor. Katı bir top döndürüldüğünde topun her yeri bir turu aynı sürede bitirir. Kuzey, tablodaki bir satırın bu kurala uymadığını fark ediyor.

**Bu satırdaki farkın nedeni, gök cisminin hangi özelliğidir?**""",
"Katı değil, gazlardan oluşması",[("Dünya’dan çok uzakta bulunması","Uzaklığın dönme süresini değiştirdiğini sanır; uzaklık yalnız görünen büyüklüğü etkiler."),("Yüzeyinde koyu lekeler görülmesi","Lekeleri dönmenin nedeni sanır; lekeler yalnız dönmeyi izlemeye yarar."),("Gökyüzünde küçük bir daire gibi görünmesi","Görünüşü yapıyla karıştırır; küçük görünmek dönme süresini değiştirmez.")],
"Dünya’nın ve Mars’ın ekvatoru ile kutup çevresi bir turu aynı sürede tamamlar. Güneş’te ise ekvator yaklaşık 25, kutup çevresi yaklaşık 36 günde döner. Katı bir topta bu fark olamaz; Güneş çok sıcak gazlardan oluştuğu için değişik yerleri farklı sürelerde dönebilir.","P20","Öğrenci kurala uymayan gök cismini yalnız tablodaki sürelerden bulur."),
Q("kaynak_secme","görselli","KG8","kolay","""Hava kapalı olduğu için bahçede gözlem yapamayan bir sınıf, “Güneş’in yüzeyinde bugün kaç leke görülüyor?” sorusunu yanıtlamak istiyor. Öğrenciler dört bilgi kaynağını karşılaştırıyor.

**Sınıf bu soru için hangi işaretli kaynağa başvurmalıdır?**""",
"Üçgen",[("Yıldız","Ansiklopedinin güvenilir olmasını yeterli sayar; eski bir kitap bugünkü lekeleri gösteremez."),("Daire","İçinde Güneş olan her resmi kaynak sayar; bu bir çocuğun hayalinden çizdiği resimdir."),("Kare","Gerçek fotoğraf olmasına bakar; müzedeki fotoğraf yıllar önce çekilmiştir.")],
"Soru bugünkü durumu sorduğu için kaynağın hem güvenilir hem güncel olması gerekir. Üçgenle işaretli gözlemevi ekranı Güneş’in o anki görüntüsünü verir. Ansiklopedi ve eski fotoğraf doğru bilgi taşısa da lekeler zamanla değiştiği için bugünü göstermez.","P21","Öğrenci kaynakların güncel olup olmadığını yalnız görselden anlar."),
Q("surec_siralama","görselli","KG6","orta","""Teleskoba bağlı bir kamera, güneş filtresinin arkasından üçer gün arayla dört fotoğraf çekiyor. Dosyaların tarihi silindiği için fotoğraflar K, L, M ve N diye adlandırılıyor. Kuzeyin üstte olduğu bu fotoğraflarda lekeler soldan sağa doğru yer değiştirir.

**Fotoğrafların çekilme sırası hangisidir?**""",
"M - K - N - L",[("K - L - M - N","Harf sırasını çekim sırası sanır; lekelerin yerine hiç bakmaz."),("L - N - K - M","Lekeleri sağdan sola ilerletir; metinde hareketin soldan sağa olduğu yazar."),("M - N - K - L","Alttaki lekenin sol kenarda ilk görüldüğü fotoğrafı atlar; K, N’den önce çekilmiştir.")],
"Üstteki leke izlenir: M’de sol kenara yakın, K’de ortanın biraz solunda, N’de ortanın sağında, L’de sağ kenardadır. Alttaki ikinci leke de bunu doğrular; M’de yoktur, K’de sol kenarda belirir, N’de ilerler, L’de ortaya gelir. Sıra M - K - N - L olur.","P22","Öğrenci lekelerin diskteki yerini yalnız fotoğraflardan karşılaştırır."),
Q("deney_tasarimi","görselli","KG11","orta","""Kıyı kasabasındaki bir grup öğrenci, “Bir cisim uzaklaştıkça daha küçük görünür.” düşüncesini iskelede sınayacak. Özdeş direkler iskeledeki uzaklıkları gösteriyor. Kameranın yeri ve ayarı hiç değişmiyor. Öğrenciler iki fotoğrafı karşılaştıracak.

**Bu düşünceyi doğru sınamak için hangi iki düzenek seçilmelidir?**""",
"K ve M",[("K ve L","Topların aynı uzaklıkta olduğunu gözden kaçırır; bu çiftte değişen, topun büyüklüğüdür."),("L ve N","Uzaklıkların farklı olmasını yeterli sayar; bu çiftte topların büyüklüğü de farklıdır."),("M ve N","Hem uzaklığı hem topu değiştirir; küçük görünmenin nedeni ayırt edilemez.")],
"Uzaklığın etkisini görmek için yalnız uzaklık değişmeli, topun gerçek büyüklüğü aynı kalmalıdır. K ve M düzeneklerinde aynı büyük top vardır; K’de ikinci, M’de beşinci direktedir. Öteki çiftlerde topların büyüklüğü de değiştiği için sonuç yalnız uzaklığa bağlanamaz.","P23","Öğrenci topların büyüklüğünü ve hangi direkte durduğunu yalnız görselden okur."),
Q("dallanmis_agac","görselli","KG15","kolay","""Kaçış oyunu kuran bir grup, kapıların açılması için doğru yolu bulma kuralı koyuyor. Oyuncu ilk kutudan başlıyor; ifade doğruysa “D”, yanlışsa “Y” okunu izliyor. İpek hiç hata yapmadan çıkışa ulaşıyor.

**İpek hangi çıkıştan çıkmıştır?**""",
"3. çıkış",[("1. çıkış","Güneş’i Dünya gibi kayalık sanıp D okunu izler; Güneş katı kayalardan oluşmaz."),("2. çıkış","İlk ifadeyi doğru sayar, lekeleri de çevresinden sıcak sanır; iki karar da yanlıştır."),("4. çıkış","İlk kararı doğru verir ama Güneş’in dönmediğini sanır; Güneş kendi çevresinde döner.")],
"İlk ifade yanlıştır, çünkü Güneş çok sıcak gazlardan oluşur; Y oku alttaki kutuya götürür. Alttaki ifade doğrudur, Güneş kendi çevresinde döner; D okuyla 3. çıkışa ulaşılır. Lekelerle ilgili kutuya hiç gelinmez.","P24","Öğrenci ifadeleri ve okların götürdüğü çıkışı yalnız şemadan izler.",sira=True),
]
T+=[
Q("karar_verme","görselli","KG8","kolay","""Gökevi gezisinde öğretmen, ekrandaki Güneş hakkında öğrenilenlerin okula dönünce sunulacağını söylüyor. Bu yüzden herkesten gördüklerini kaydetmesini istiyor. Dört çocuktan biri bu isteği yerine getirmiyor.

**Kayıt tutmayan çocuk hangi işaretle gösterilmiştir?**""",
"Daire",[("Yıldız","Yalnız yazmayı kayıt sayar; bu çocuk gördüğü lekeleri defterine çizmektedir."),("Üçgen","Tabletle oyun oynandığını düşünür; tablette Güneş’in fotoğrafı çekilmiştir."),("Kare","Konuşmanın kayıt olmadığını sanır; bu çocuk sesini cihaza kaydetmektedir.")],
"Bilgi yazarak, çizerek, fotoğraf çekerek ya da ses alarak kaydedilebilir. Yıldızlı çocuk çizim yapar, üçgenli çocuk fotoğraf çeker, kareli çocuk ses kaydeder. Daireyle gösterilen çocuk ise yalnız izlemekte, sonra kullanabileceği bir kayıt oluşturmamaktadır.","P25","Öğrenci çocukların ne yaptığını yalnız görselden anlar."),
Q("grafik_yorumlama","grafikli","KG3","orta","""Güneş lekelerinin koyu göründüğünü öğrenen Bulut, “Demek ki lekeler buz gibi soğuktur.” diyor. Ablası ona dört sıcaklık değerini gösteren bir grafik hazırlıyor.

**Grafik, Bulut’un düşüncesini hangi bilgiyle düzeltir?**""",
"Leke çevresinden soğuktur ama demiri eritecek kadar sıcaktır.",[("Leke çevresinden sıcaktır ama demiri eritecek kadar sıcak değildir.","Çubukları ters okur; lekenin çubuğu çevresininkinden kısa, demirinkinden uzundur."),("Leke ile çevresi aynı sıcaklıktadır, yalnız renkleri farklıdır.","Renk farkının sıcaklıkla ilgisi olmadığını sanır; değerler 3 700 ve 5 500’dür."),("Leke, suyun kaynadığı sıcaklıktan daha soğuk olduğu için koyudur.","Koyu rengi çok soğuk olmak sayar; 3 700 °C, 100 °C’tan kat kat yüksektir.")],
"Grafikte lekenin ortası yaklaşık 3 700 °C, çevresi yaklaşık 5 500 °C’tır; leke çevresinden daha soğuktur. Yine de demirin eridiği 1 500 °C’tan çok daha sıcaktır. Leke, buz gibi olduğu için değil çevresi daha sıcak ve parlak olduğu için koyu görünür.","P26","Öğrenci lekenin sıcaklığını çevresiyle ve demirle karşılaştırmak için değerleri yalnız grafikten alır."),
Q("veri_yorumlama","öncüllü","KG15","zor","""Yıldız kataloğu hazırlayan bir ekip, dört yıldızın çapını ve bize uzaklığını Güneş’inkine göre yazıyor. Örneğin çapı 2 olan bir yıldızın çapı Güneş’inkinin 2 katıdır. Değerler yaklaşıktır.

**Ekibin tablosuna göre**
I. Güneş, tablodaki yıldızların en büyüğü değildir.
II. Güneş, tablodaki yıldızların bize en yakın olanıdır.
III. Vega, Güneş’ten büyük olduğu hâlde çok uzakta olduğu için gökyüzünde nokta gibi görünür.

**çıkarımlarından hangileri yapılabilir?**""",
"I, II ve III",[("I ve II","Tablodaki sayıları doğru okur ama uzaklık ile görünen büyüklük arasında bağ kurmaz; Vega’nın nokta gibi görünmesi uzaklığındandır."),("I ve III","Uzaklık sütunundaki 1 değerinin ne anlattığını anlamaz; öteki yıldızlar yüz binlerce kat uzaktadır."),("II ve III","Gökyüzünde en büyük görünen Güneş’i gerçekte de en büyük sanır; Sirius ve Vega daha büyüktür.")],
"I doğrudur; Sirius’un çapı Güneş’in 1,7, Vega’nınki 2,5 katıdır. II doğrudur; en küçük uzaklık Güneş’e aittir, öteki yıldızlar yüz binlerce kat uzaktadır. III doğrudur; Vega Güneş’ten büyüktür ama yaklaşık 1 580 000 kat uzakta olduğu için nokta gibi görünür.","P27","Öğrenci yıldızların çapını ve uzaklığını yalnız tablodan karşılaştırır.",sira=True),
Q("dogrulama","görselli","KG9","orta","""Zeynep, Güneş’in dönmesiyle ilgili bir bilgi kartını sınıf panosuna asıyor. Kartı okuyan bir arkadaşı bilginin doğruluğunu kendisi denetlemek istiyor ama nereden başlayacağını bulamıyor.

**Zeynep’in kartına arkadaşının işini kolaylaştıracak hangi satır eklenmelidir?**""",
"Bilgiyi aldığı kaynağın adı",[("Bilgiyi bulduğu günün hava durumu","Karttaki her eksiği gerekli sayar; hava durumu bilginin doğruluğunu göstermez."),("Kartı hazırlayan kişinin adı ve sınıfı","Karta yeniden bakmaz; yazanın adı ve sınıfı kartta zaten vardır."),("Bilginin kendi sözleriyle anlatımı","Karttaki satırları tek tek okumaz; “Kendi cümlem” bölümü doldurulmuştur.")],
"Kartta konu, bilgi, Zeynep’in kendi cümlesi ve yazanın adı vardır. Bilginin nereden alındığı ise yazmıyor. Kaynağın adı yazılırsa arkadaşı aynı kaynağı açıp bilgiyi denetleyebilir ve başka kaynaklarla karşılaştırabilir.","P28","Öğrenci kartta hangi satırların bulunup hangisinin eksik olduğunu yalnız görselden görür."),
Q("karar_verme","görselli","KG7","orta","""Hareketli bir Güneş maketi yapan üç arkadaş, aynı motoru sarı topa üç ayrı biçimde bağlıyor. Kırmızı oklar, motor çalışınca topun nasıl hareket ettiğini gösteriyor. Maketin, Güneş’in kendi ekseni çevresindeki hareketini göstermesi isteniyor.

**Bu istek için hangi bağlantı uygundur ve nedeni nedir?**""",
"L; çünkü top yerinden ayrılmadan kendi çevresinde döner.",[("K; çünkü top masanın çevresinde bir çember çizerek ilerler.","Dolanmayı dönme sanır; burada top başka bir noktanın çevresinde yol almaktadır."),("M; çünkü top ipin ucunda aşağı ve yukarı hareket eder.","Her hareketi dönme sayar; inip çıkan top kendi çevresinde tur atmaz."),("K; çünkü motor dönünce ona bağlı top da kendi çevresinde döner.","Motorun dönmesini topun dönmesi sanır; kolun ucundaki top çember çizerek dolaşır.")],
"Dönme, bir cismin kendi ekseni çevresindeki hareketidir. L bağlantısında çubuk topun tam üstünden girer ve top olduğu yerde döner; Güneş’in dönmesi böyle gösterilir. K bağlantısında top masanın çevresinde dolaşır, M bağlantısında ise yalnız iner çıkar.","P29","Öğrenci topun motora nasıl bağlandığını ve nasıl hareket ettiğini yalnız görselden anlar."),
Q("varsayim","görselli","KG16","zor","""Dönen bir Güneş maketine iki öğrenci aynı anda bakıyor. Duru maketin üstünde, Ege altında duruyor. Kırmızı ok, maketin bize bakan ön yüzünün hareket yönünü gösteriyor. İki öğrenci de gördüğü dönme yönünü bir saatin ibreleriyle karşılaştırıp not alıyor.

**Duru ile Ege’nin notlarında hangi yönler yazar?**""",
"Duru: saat yönünün tersi, Ege: saat yönü",[("Duru: saat yönü, Ege: saat yönünün tersi","Ön yüzdeki sağa doğru oku üstten bakışta saat yönü sanır; üstten bakınca bu ok saat yönünün tersidir."),("Duru: saat yönünün tersi, Ege: saat yönünün tersi","Dönme yönünün her yerden aynı görüneceğini sanır; bakış tarafı değişince yön de ters görünür."),("Duru: saat yönü, Ege: saat yönü","Bütün dönmeleri saat yönünde düşünür; ok yönünü ve bakış yerini hesaba katmaz.")],
"Ön yüz sağa doğru hareket eder. Üstten bakan Duru için ön taraf aşağıda kalır ve aşağıdaki nokta sağa gider; bu, saat yönünün tersidir. Alttan bakan Ege aynı dönmeyi ters taraftan gördüğü için saat yönünde görür. Kitaplarda bu yüzden “kuzeyden bakıldığında” diye yazılır.","P30","Öğrenci dönme yönünü ve gözlemcilerin yerini yalnız çizimden alır."),
Q("veri_yorumlama","grafikli","KG7","orta","""Bir gözlemevi, Güneş’in yüzeyinde görülen leke sayısını dört gün boyunca duyuruyor: pazartesi 4, salı 6, çarşamba 6, perşembe 2. Okul gazetesinin çizerleri bu verileri dört ayrı grafikle gösteriyor. Yalnız bir çizer verileri doğru aktarıyor.

**Gazetede hangi grafik basılmalıdır?**""",
"L",[("K","Yalnız ortadaki iki eşit sütuna bakar; bu grafikte pazartesi ile perşembenin değerleri yer değiştirmiştir."),("M","İlk ve son sütunu denetler; çarşambanın sütunu 6 değil 5’tir."),("N","İlk sütuna bakıp durur; öteki günlerin değerleri duyurudan farklıdır.")],
"Duyurudaki sayılar sırayla 4, 6, 6 ve 2’dir. L grafiğinde sütunlar 4’ten başlar, iki gün 6’da kalır ve 2’ye iner. K’de ilk ve son gün yer değiştirmiştir, M’de çarşamba 5’tir, N’de salıdan sonraki değerler tutmaz.","P31","Öğrenci duyurudaki sayıları grafiklerdeki sütun boylarıyla eşleştirir."),
Q("model_benzetme","görselli","KG12","zor","""Pastanedeki Mira, yerinden kalkmadan önündeki pastaya bakıyor. Birkaç dakika arayla çekilen iki fotoğrafta Mira’nın yeri aynı, karşısındaki süsler farklı. Mira bu durumu, Dünya’dan Güneş’e bakmaya benzetiyor. Benzetmede kendisi Dünya’daki gözlemci, pasta ise Güneş.

**Pastanın fotoğraflardaki hareketi Güneş’le ilgili hangi durumu açıklar?**""",
"Zamanla Güneş’in farklı yüzlerini görebilmemizi",[("Güneş’in sabah doğup akşam batmasını","Gün doğumunu Güneş’in dönmesine bağlar; bunun nedeni Dünya’nın dönmesidir."),("Güneş’in gökyüzünde küçük görünmesini","Görünen büyüklüğü dönmeyle karıştırır; pasta iki fotoğrafta da aynı büyüklüktedir."),("Güneş’in içinde katmanlar bulunmasını","Pastanın katlarını düşünür; fotoğraflarda pastanın içi görünmez, yalnız yan yüzü değişir.")],
"İki fotoğrafta Mira ve tezgâh aynı yerdedir ama önce yıldızlı, sonra üçgenli süs ona dönüktür; demek ki pasta kendi çevresinde dönmüştür. Güneş de kendi çevresinde döndüğü için Dünya’dan zamanla farklı yüzleri görülür. Güneş’in doğup batması ise Dünya’nın dönmesinin sonucudur.","P32","Öğrenci pastanın döndüğünü yalnız iki fotoğraftaki süsleri karşılaştırarak anlar."),
Q("kaynak_secme","görselli","KG7","kolay","""Kütüphaneden Güneş’le ilgili kalın bir kitap alan Alp’in tek bir sorusu var: “Güneş kendi çevresinde bir turunu kaç günde tamamlar?” Alp kitabın tamamını okumadan bu yanıta ulaşmak istiyor.

**Alp kitabın kaçıncı sayfasını açarak işe başlamalıdır?**""",
"22",[("6","Güneş’in dönmesini bulmak için gözlem aracı gerektiğini düşünür; bu bölüm teleskop gibi araçları tanıtır."),("14","Yapı ile hareketi karıştırır; bu bölüm katmanları ve lekeleri anlatır."),("30","Güneş ile ilgili ilk tanıdık başlığa gider; bu bölüm elektrik üretimi hakkındadır.")],
"Alp’in sorusu Güneş’in kendi çevresindeki hareketiyle ilgilidir. İçindekiler listesinde bu konuya ayrılan bölüm “Güneş’in dönmesi” başlığıdır ve 22. sayfada başlar. 14. sayfadaki bölüm Güneş’in yapısını, yani katmanlarını ve lekelerini anlatır.","P33","Öğrenci bölümlerin konusunu ve sayfa numarasını yalnız içindekiler listesinden okur.",sira=True),
Q("hata_bulma","tablolu","KG4","zor","""İki gök cismini karşılaştıran Elif, özellik varsa ✓, yoksa ✗ koyuyor. Tabloyu inceleyen öğretmeni, işaretlerden bazılarının yanlış olduğunu söylüyor ve Elif’ten bilgileri yeniden doğrulamasını istiyor.

**Elif tablonun hangi satırlarını düzeltmelidir?**""",
"1 ve 3",[("1 ve 2","Katmanların yalnız Dünya’da olduğunu sanır; 2. satırdaki iki işaret de doğrudur."),("2 ve 4","Dünya’nın ışık yaydığını, Güneş’in katmansız olduğunu düşünür; bu satırlarda hata yoktur."),("3 ve 4","Dönmeyle ilgili hatayı bulur ama Dünya’yı da ışık kaynağı sayar; 4. satır doğrudur.")],
"1. satırda Güneş’e ✗ konmuştur, oysa Güneş çok sıcak gazlardan oluşur. 3. satırda da Güneş’e ✗ konmuştur, oysa Güneş kendi çevresinde döner. Güneş’in de Dünya’nın da katmanları vardır; ışık yayan ise yalnız Güneş’tir, bu yüzden 2. ve 4. satırlar doğrudur.","P34","Öğrenci her satırdaki işaretleri yalnız tablodan denetler.",sira=True),
Q("veri_yorumlama","öncüllü","KG3","orta","""Bir uzay kurumu, büyük bir Güneş lekesinin fotoğrafına Dünya’nın aynı ölçekli resmini ekliyor. Böylece fotoğrafa bakanlar lekenin ne kadar geniş olduğunu anlayabiliyor.

**Kurumun hazırladığı fotoğrafa bakan biri**
I. Bu leke Dünya’dan geniştir.
II. Leke, çevresindeki yüzeyden daha koyu görünür.
III. Dünya, Güneş’in yüzeyine çok yakındır.

**sonuçlarından hangilerine ulaşabilir?**""",
"I ve II",[("Yalnız I","Yalnız büyüklüğü karşılaştırır; leke ile çevresi arasındaki parlaklık farkı da fotoğrafta görülmektedir."),("Yalnız II","Lekeyi küçük bir nokta sanır; aynı ölçekteki Dünya lekenin yanında çok daha küçüktür."),("I, II ve III","Yan yana konan iki resmi gerçek uzaklık sanır; Dünya resmi yalnız karşılaştırma için eklenmiştir.")],
"I doğrudur; aynı ölçekteki Dünya, lekenin yaklaşık dörtte biri genişliğindedir. II doğrudur; lekenin ortası çevresinden çok daha koyudur. III yanlıştır; Dünya resmi fotoğrafa sonradan eklenmiştir, gerçekte Dünya Güneş’ten yaklaşık 150 milyon km uzaktadır.","P35","Öğrenci lekenin genişliğini Dünya ile yalnız fotoğraftan karşılaştırır.",sira=True),
Q("karsilastirma","görselli","KG2","orta","""Dünya’yı daha önce öğrenen bir sınıf, bu bilgiyi Güneş’i tanımak için kullanıyor. Öğretmen iki gök cisminin kesitlerini aynı büyüklükte çizip yan yana asıyor. Öğrenciler benzeyen ve farklı olan yanları arıyor.

**Kesitlerde hem Dünya hem Güneş için gösterilen özellik hangisidir?**""",
"İç içe katmanlardan oluşma",[("En dışta katı bir kabuk bulunması","Dünya’nın kabuğunu Güneş’e de taşır; Güneş’in kesitinde kahverengi katı kabuk yoktur."),("Yüzeyinde koyu lekeler bulunması","Güneş’e ait ayrıntıyı ortak sanır; Dünya’nın yüzeyinde kara ve su çizilmiştir."),("Yüzeyinin suyla kaplı bölümleri olması","Dünya’ya ait ayrıntıyı ortak sanır; Güneş’in yüzeyinde su yoktur.")],
"İki kesitte de içten dışa doğru birbirini saran bölümler vardır; ortak özellik katmanlı yapıdır. Katı kabuk ve su yalnız Dünya’da, koyu lekeler yalnız Güneş’te çizilmiştir. Güneş’in katmanları Dünya’nınkinden farklı olarak çok sıcak gazlardan oluşur.","P36","Öğrenci iki gök cisminin ortak ve farklı yanlarını yalnız kesitlerden belirler."),
Q("grafik_yorumlama","grafikli","KG10","orta","""Güneş lekelerini konu alan bir videoda sunucu, “Güneş’teki leke sayısı her yıl bir öncekinden fazladır.” diyor. Videoyu izleyen Kayra, bir gözlemevinin iki yılda bir verilen kayıtlarını bulup grafiğe bakıyor.

**Kayra, sunucunun sözünü çürütmek için hangi yılları gösterebilir?**""",
"2014 ile 2018 arasını",[("2010 ile 2014 arasını","Yalnız büyük değerlere bakar; bu yıllarda leke sayısı artmıştır, sözle çelişmez."),("2018 ile 2020 arasını","Değerlerin küçük olmasını azalma sanır; bu aralıkta sayı 7’den 9’a çıkmıştır."),("2020 ile 2024 arasını","En yüksek noktayı kanıt sayar; bu aralıktaki hızlı artış sunucunun sözüne uyar.")],
"Sunucunun sözünü çürütmek için leke sayısının azaldığı bir dönem gerekir. Grafikte sayı 2014’te yaklaşık 113 iken 2016’da 40’a, 2018’de 7’ye inmiştir. 2010-2014 ve 2020-2024 arasında ise artış vardır; bu dönemler sözle çelişmez.","P37","Öğrenci leke sayısının azaldığı dönemi yalnız grafikten bulur."),
Q("model_benzetme","görselli","KG12","zor","""Demirci, ateşten çıkardığı çubuğun sıcak yerlerinin parlak, daha az sıcak yerlerinin koyu göründüğünü anlatıyor. Çubuğun dört bölümüne işaret konuyor. Onu dinleyen Ayaz, bu çubukla Güneş lekesini anlatmaya karar veriyor.

**Ayaz lekeyi hangi işaretli bölümle anlatmalıdır ve nedeni nedir?**""",
"Üçgen; hâlâ çok sıcaktır ama çevresinden daha az sıcaktır.",[("Kare; hiç ışık vermez ve elle tutulacak kadar soğuktur.","Koyu görünmeyi soğuk olmak sayar; Güneş lekesi binlerce derece sıcaktır."),("Yıldız; çok parlaktır ve çevresinden daha sıcaktır.","Lekenin çevresinden sıcak olduğunu sanır; leke çevresinden soğuk olduğu için koyudur."),("Daire; çok parlaktır ve soğuk bölüme komşudur.","Yalnız yerine bakar; leke parlak yüzeyin kendisi değil, ondaki koyu bölgedir.")],
"Güneş lekesi çevresinden daha soğuktur ama yine de çok sıcaktır. Üçgenle işaretlenen bölüm kızgın olduğu için hâlâ ışık verir, iki yanındaki parlak bölümlerden ise koyudur; lekeye bu yönüyle benzer. Kareli bölüm hiç ışık vermez ve soğuktur, bu yüzden lekeyi anlatmaya uygun değildir.","P38","Öğrenci bölümlerin parlaklığını ve birbirine göre yerini yalnız görselden karşılaştırır."),
Q("dogrulama","görselli","KG18","zor","""Üç ayrı kentteki gözlemevi, Güneş’in fotoğrafını önü filtreli teleskoplarla aynı anda çekiyor. Uzmanlar fotoğraflardaki koyu noktaları karşılaştırınca noktalardan birinin Güneş’te değil, teleskobun camındaki bir toz olduğunu anlıyor.

**Toz olan nokta hangisidir ve uzmanlar bunu nasıl anlamıştır?**""",
"N; yalnız bir gözlemevinin fotoğrafında vardır.",[("M; öteki noktalardan daha küçüktür.","Küçük olanı toz sayar; bu nokta üç fotoğrafta da aynı yerdedir."),("K; öteki noktalardan daha büyüktür.","Büyük noktayı kusur sanır; bu nokta üç fotoğrafta da vardır."),("L; Güneş’in ortasına yakın durur.","Noktanın yerine bakar; ortaya yakın olmak bir noktanın toz olduğunu göstermez.")],
"Güneş’teki gerçek bir leke, aynı anda çekilen bütün fotoğraflarda görülmelidir. K, L ve M üç gözlemevinin fotoğrafında da aynı yerdedir. N ise yalnız 2. gözlemevinde görülür; bu yüzden Güneş’e değil o teleskoba aittir. Bir gözlemi başka gözlemlerle karşılaştırmak, bilgiyi doğrulamanın yoludur.","P39","Öğrenci hangi noktanın tek fotoğrafta bulunduğunu yalnız görselleri karşılaştırarak bulur."),
Q("veri_yorumlama","tablolu","KG15","zor","""Filtreli bir teleskopla ayrı tarihlerde çekilen iki kayıtta, Güneş’in diskinde K ve L adlı birer koyu nokta görülüyor. Venüs, Güneş ile Dünya’nın arasına girdiğinde diskin önünden birkaç saatte geçer. Dünya’dan bakıldığında Güneş ise bir turunu yaklaşık 27 günde tamamlar.

**Tablodaki kayıtlara göre K ve L ne olabilir?**""",
"K: Venüs gezegeni, L: Güneş lekesi",[("K: Güneş lekesi, L: Venüs gezegeni","Süreleri ters eşler; Güneş’le birlikte dönen bir leke diski birkaç saatte geçemez."),("K: Güneş lekesi, L: Güneş lekesi","Diskteki her koyu noktayı leke sanır; 6 saat, 27 günlük dönmeye uymaz."),("K: Venüs gezegeni, L: Venüs gezegeni","İki kaydı aynı sayar; Venüs diski birkaç saatte geçer, L ise yaklaşık 13 gün boyunca görülür.")],
"L, diski yaklaşık 13 günde geçer; bu süre 27 günlük turun yarısına yakındır, yani L Güneş’le birlikte dönen bir lekedir. Kenarda daralmış görünmesi de yüzeyde bulunduğunu gösterir. K ise diski 6 saatte geçer ve hep düzgün daire biçimindedir; Güneş’in önünden geçen Venüs olabilir.","P40","Öğrenci iki noktanın geçiş süresini ve biçimini yalnız tablodan alır."),
Q("oncullu","öncüllü","KG8","kolay","""Gözlem gününden önce bir okulun kapısına güvenlik kuralları asılacak. Kuralları yazan öğrenciler, taslağı okul doktoruna gösteriyor.

**Taslaktaki**
I. Güneş’e hiçbir zaman çıplak gözle bakılmaz.
II. Güneş gözlüğü takan kişi Güneş’e bakabilir.
III. Filtresiz dürbün ve teleskopla Güneş’e bakılmaz.

**kurallarından hangileri asılmalıdır?**""",
"I ve III",[("Yalnız I","Dürbün ve teleskobun gözü koruduğunu sanır; bu araçlar ışığı topladığı için daha da tehlikelidir."),("I ve II","Koyu camın yeterli olduğunu düşünür; güneş gözlüğü doğrudan bakışta gözü korumaz."),("II ve III","Çıplak gözle kısa süre bakmayı zararsız sanır; bu davranış da göze kalıcı zarar verebilir.")],
"I doğrudur; Güneş ışığı kısa sürede bile göze zarar verebilir. II yanlıştır; güneş gözlüğü Güneş’e doğrudan bakmak için yapılmamıştır. III doğrudur; filtresiz dürbün ve teleskop ışığı toplayıp göze yollar. Güvenli gözlem için önü filtreyle kapalı teleskop ya da ekrana düşürme yöntemi kullanılır.",sira=True),
Q("dy_dizisi","bağlam","KG3","kolay","""Bir müzenin sesli rehberi için dört cümle hazırlanıyor: “Güneş bir yıldızdır.” “Güneş’in katı bir yüzeyi vardır.” “Güneş, kendi çevresinde döner.” “Güneş, Dünya’dan küçüktür.” Kayıttan önce metin uzmanı cümleleri denetliyor.

**Uzman cümleleri sırayla doğru (D) ya da yanlış (Y) diye işaretlerse hangi dizi oluşur?**""",
"D - Y - D - Y",[("D - D - D - Y","Güneş’te Dünya gibi basılacak bir zemin olduğunu sanır; Güneş gazlardan oluşur."),("D - Y - Y - Y","Güneş’in hareketsiz olduğunu düşünür; Güneş kendi çevresinde döner."),("D - Y - D - D","Gökyüzünde küçük görünen Güneş’i gerçekte de küçük sanır; Güneş Dünya’dan çok büyüktür.")],
"Güneş ışık yayan bir yıldızdır, ilk cümle doğrudur. Gazlardan oluştuğu için katı yüzeyi yoktur, ikinci cümle yanlıştır. Kendi çevresinde döndüğü için üçüncü cümle doğru, Dünya’dan çok büyük olduğu için dördüncü cümle yanlıştır."),
Q("varsayim","uzun şıklı","KG5","orta","""Bilim kurgu yazan bir öğrenci, öyküsünde uzay aracını dört ayağının üzerinde Güneş’in yüzeyine indiriyor. Öykünün bilim danışmanı, çok dayanıklı bir araç yapılsa bile bu inişin olamayacağını söylüyor.

**Danışmanın bu itirazının nedeni hangisidir?**""",
"Güneş gazlardan oluştuğu için aracın üzerinde duracağı katı bir zemin yoktur.",[("Güneş çok küçük olduğu için dört ayaklı bir araç yüzeyine sığmaz.","Güneş’in göründüğü kadar küçük olduğunu sanır; Güneş Dünya’dan çok büyüktür."),("Güneş döndüğü için aracın ayakları yüzeydeki kayalara takılıp kırılır.","Dönmeyi doğru söyler ama yüzeyde kaya olduğunu düşünür; Güneş’te kaya yoktur."),("Güneş’in lekeleri çukur olduğu için araç inerken bu çukurlardan birine düşer.","Lekeleri çukur sanır; lekeler yüzeyin çevresine göre daha soğuk bölgeleridir.")],
"Bir aracın ayaklarının üzerinde durması için katı bir zemin gerekir. Güneş ise çok sıcak gazlardan oluşur, Dünya’daki gibi basılabilecek bir zemini yoktur. Araç sıcaklığa dayansa bile üzerinde duracağı bir yer bulamaz."),
Q("gorus_degerlendirme","uzun şıklı","KG18","zor","""Bahçedeki gölgelerin gün boyunca yer değiştirdiğini gören Emir, “Güneş sabah doğuda, akşam batıda görünüyor. Demek ki kendi çevresinde bir günde dönüyor.” diyor. Annesi, Güneş’in gerçekten döndüğünü ama Emir’in gösterdiği kanıtın bunu göstermediğini söylüyor.

**Annesi bu görüşünü hangi açıklamayla destekleyebilir?**""",
"Güneş’in doğup batması Dünya’nın dönmesinden kaynaklanır; Güneş bir turunu günler içinde tamamlar.",[("Güneş’in doğup batması Güneş’in dönmesinden kaynaklanır; ama bu dönme bir yıl sürer.","Kanıtı doğru kabul edip yalnız süreyi değiştirir; doğup batma Güneş’in dönmesinin sonucu değildir."),("Güneş’in doğup batması Dünya’nın dolanmasından kaynaklanır; Güneş ise bir günde döner.","Dünya’nın dönmesi ile dolanmasını karıştırır; Güneş’in dönme süresini de bir gün sanır."),("Güneş’in doğup batması Dünya’ya yaklaşıp uzaklaşmasından kaynaklanır; Güneş bir ayda bir ışık verir.","Gündüz ve geceyi uzaklığa bağlar; Güneş sürekli ışık yayar.")],
"Güneş’in gökyüzünde doğudan batıya gidiyor görünmesinin nedeni, Dünya’nın kendi çevresinde dönmesidir. Bu yüzden doğup batma, Güneş’in döndüğüne kanıt olamaz. Güneş’in döndüğü yüzeyindeki lekelerin izlenmesiyle anlaşılmıştır ve ekvatorunun bir turu yaklaşık 25 gün sürer."),
Q("surec_siralama","bağlam","KG17","orta","""Araştırma günlüğüne pazartesi “Güneş neden parlak?” sorusunu yazan Selim, salı günü bir belgesel ile bir dergi seçiyor. Çarşamba günü ikisinden bilgi topluyor. Perşembe günü bu bilgileri temiz deftere geçiriyor, cuma günü sunuyor. Sunumda iki bilginin yanlış olduğu ortaya çıkıyor.

**Selim yanlışları önlemek için hangi günler arasına yeni bir adım eklemeliydi?**""",
"Çarşamba ile perşembe arasına, bilgileri doğrulama",[("Pazartesi ile salı arasına, sunumu hazırlama","Sunuma erken başlamanın yanlışı önleyeceğini sanır; o gün henüz bilgi toplanmamıştır."),("Salı ile çarşamba arasına, bilgileri kaydetme","Kaydı bilgi bulunmadan önceye koyar; kaydedilecek bilgi çarşamba günü bulunmuştur."),("Perşembe ile cuma arasına, yeni soru yazma","Sürecin başındaki adımı sona koyar; yeni soru yazmak eldeki yanlışları göstermez.")],
"Selim soruyu yazmış, araçlarını seçmiş, bilgiyi bulmuş ve doğrudan deftere geçirmiştir. Atladığı adım, bulduklarını başka güvenilir kaynaklarla ya da öğretmeniyle doğrulamaktır. Bu adım bilgi bulunduktan sonra ve kaydedilmeden önce, yani çarşamba ile perşembe arasında yapılmalıdır."),
Q("celiski_cozme","uzun şıklı","KG15","zor","""Güneş’in dönmesini araştıran Naz’ın iki güvenilir kaynağı farklı görünüyor. Birinde “Güneş’in ekvatoru bir turunu yaklaşık 25 günde tamamlar.”, ötekinde “Güneş’in kutuplarına yakın yerleri bir turunu yaklaşık 36 günde tamamlar.” yazıyor.

**Naz bu bilgileri defterine nasıl geçirmelidir?**""",
"İkisini de hangi bölgeye ait olduğunu belirterek yazmalıdır.",[("Yalnız küçük olan 25 günü yazıp öteki kaynağı silmelidir.","Farklı sayılardan birinin yanlış olduğunu sanır; süreler Güneş’in ayrı bölgelerine aittir."),("İki süreyi toplayıp Güneş’in bir turunu 61 gün diye yazmalıdır.","Süreleri art arda geçen zaman gibi toplar; iki bölge aynı anda dönmektedir."),("Kaynaklar çeliştiği için dönme süresini hiç yazmamalıdır.","Farklılığı çelişki sayar; cümleler aynı yer hakkında olmadığı için birbirini yanlışlamaz.")],
"Kaynakların anlattığı yerler farklıdır: biri ekvatoru, öteki kutuplara yakın bölgeyi anlatır. Güneş gazlardan oluştuğu için bu bölgeler bir turu farklı sürede bitirebilir. Bu yüzden iki bilgi de doğrudur ve hangi bölgeye ait olduğu yazılarak kaydedilir."),
Q("oncullu","öncüllü","KG9","kolay","""Araştırmaya başlamadan önce soru yazan bir grup, kartlarını önüne diziyor. Araştırmanın konusu, Güneş’in yapısı ve dönme hareketidir.

**Kartlardaki**
I. Güneş hangi maddelerden oluşur?
II. En güzel gün batımı hangi sahilde izlenir?
III. Güneş kendi çevresinde hangi yönde döner?

**sorularından hangileri bu araştırmaya uygundur?**""",
"I ve III",[("Yalnız I","Yapı sorusunu seçer ama dönme yönünün de araştırmanın konusu olduğunu unutur."),("I ve II","İçinde Güneş ile ilgili söz geçen soruyu uygun sayar; gün batımının güzelliği kişiden kişiye değişir."),("II ve III","Güneş’in maddelerini konu dışı sanır; bu soru doğrudan yapıyla ilgilidir.")],
"I. soru Güneş’in yapısıyla, III. soru dönme hareketiyle ilgilidir; ikisi de kaynaklardan yanıtlanabilir. II. soru ise kişinin beğenisine bağlıdır ve Güneş’in yapısını ya da hareketini anlatmaz.",sira=True),
Q("gorus_degerlendirme","uzun şıklı","KG10","zor","""Bir haber sitesinde “Güneş sönüyor: Üzerinde kararan yerler var!” başlığı yayımlanıyor. Haberde kaynak gösterilmiyor, yalnız lekeli bir Güneş fotoğrafı kullanılıyor. Gökbilimci Aylin, haberi okuyup sayfaya kısa bir düzeltme gönderiyor.

**Aylin’in düzeltmesinde hangi bilimsel açıklama yer alabilir?**""",
"Kararan yerler, çevresinden daha soğuk olan lekelerdir; zamanla oluşur ve yok olurlar.",[("Kararan yerler, Güneş’in tümüyle soğuyup katılaşan parçalarıdır; sayıları hep artar.","Koyu olmayı sönmek sayar; lekeler hâlâ binlerce derece sıcaktır ve sayıları artıp azalır."),("Kararan yerler, Dünya’nın Güneş üzerine düşen gölgesidir; geceleri büyürler.","Güneş’e gölge düşebileceğini sanır; ışık yayan Güneş’in üzerinde Dünya’nın gölgesi oluşmaz."),("Kararan yerler, fotoğraf makinesinin hatasıdır; Güneş’in yüzeyinde fark bulunmaz.","Yüzeyin her yerinin aynı olduğunu düşünür; lekeler farklı araçlarla da görülür.")],
"Fotoğraftaki koyu yerler Güneş lekeleridir. Lekeler çevrelerinden daha soğuk oldukları için koyu görünür ama hâlâ çok sıcaktır; bir süre sonra yok olur, yerlerine yenileri oluşur. Yani lekeler Güneş’in söndüğünü göstermez. Haberde kaynak bulunmaması da bilginin doğrulanması gerektiğini gösterir."),
Q("karsilastirma","bağlam","KG9","zor","""Forumda tartışan iki kişiden biri, “Güneş küçük bir top kadar, çünkü öyle görünüyor.” diye yazıyor. Yanıt yazmak isteyen Ada, Güneş’in Dünya’dan gerçekten büyük olduğunu göstermek için tek bir bilgi çifti kullanacak.

**Ada için en uygun bilgi çifti hangisidir?**""",
"Güneş’in çapı ve Dünya’nın çapı",[("Güneş’in uzaklığı ve Ay’ın uzaklığı","Görünen büyüklüğü açıklayan bilgiyi seçer; uzaklıklar gerçek büyüklüğü tek başına göstermez."),("Güneş’in sıcaklığı ve Dünya’nın sıcaklığı","Sıcak olanın büyük olduğunu sanır; sıcaklık bir cismin büyüklüğünü bildirmez."),("Güneş’in dönme süresi ve Dünya’nın dönme süresi","Yavaş dönenin büyük olması gerektiğini düşünür; dönme süresi büyüklük ölçüsü değildir.")],
"İki cismin gerçek büyüklüğü, aynı türden iki ölçüyle karşılaştırılır. Güneş’in çapı yaklaşık 1 400 000 km, Dünya’nınki yaklaşık 12 800 km’dir; bu iki sayı Güneş’in çok daha büyük olduğunu doğrudan gösterir. Uzaklık, küçük görünmenin nedenini açıklar ama büyüklüğü tek başına kanıtlamaz."),
]
O=[
A("modeli değerlendir","kolay","""Bir okulun sergisinde sünger ve keçeden yapılmış bir Güneş maketi duruyor. Ziyaretçiler maketin kesilmiş bölümünden içini de görebiliyor.""",[
("**Maketin Güneş’in yapısıyla ilgili gösterdiği iki özelliği yazınız.**","1) Güneş’in iç içe katmanları vardır (kesitte üç katman görülür). 2) Güneş’in yüzeyinde koyu lekeler vardır (dış yüzdeki koyu keçe parçaları).",4,"Katman özelliği 2 puan, leke özelliği 2 puan. Yalnız “yuvarlaktır” ya da “sarıdır” yazan cevap, yapı özelliği vermediği için 1 puanı geçemez."),
("**Bu maketin gösteremediği bir Güneş özelliğini nedeniyle açıklayınız.**","Örnek: Maket süngerden yapılmıştır, bu yüzden Güneş’in çok sıcak gazlardan oluştuğunu gösteremez. Ya da: Maket ayağında hareketsiz durur, bu yüzden Güneş’in kendi çevresinde döndüğünü gösteremez. Güneş’in ışık yaymasını ya da gerçek büyüklüğünü maketle ilişkilendiren cevaplar da kabul edilir.",3,"Gösterilemeyen özelliği doğru yazan 2 puan; bunun maketteki nedenini (sünger olması, hareketsiz durması gibi) ekleyen 1 puan daha alır.")],
"P41","Öğrenci makette neyin bulunup neyin bulunmadığını yalnız görselden anlar."),
A("karşılaştır, karar ver","orta","""Tuna, Güneş’in katmanlarını araştırırken iki internet sayfası buluyor. K sayfasında “Güneş gazlardan oluşur.”, L sayfasında “Güneş’in yüzeyi kayadır.” yazıyor. Tuna sayfaların özelliklerini bir tabloya geçiriyor.""",[
("**Tuna’nın hangi sayfaya güvenmesi gerektiğini tablodan iki kanıt göstererek belirleyiniz.**","K sayfasına güvenmelidir. Kanıtlar: hazırlayanı bilinen bir enstitüdür, yakın tarihte güncellenmiştir, bilimsel kaynakları gösterilmiştir. Bunlardan ikisi yeterlidir.",4,"K’yi seçmek 1 puan, tablodan alınan her uygun kanıt 1,5 puan. K’yi beğeni sayısıyla savunan cevap yalnız seçim puanını alır."),
("**Tuna’nın bir arkadaşı, beğenisi çok olduğu için L’yi seçiyor. Bu seçimin uygun olup olmadığını gerekçesiyle değerlendiriniz.**","Uygun değildir. Beğeni sayısı, bilginin doğruluğunu değil sayfanın kaç kişinin hoşuna gittiğini gösterir. L’nin yazarı ve kaynakları belli olmadığı için bilgisi denetlenemez; Güneş de kayadan değil gazdan oluşur.",3,"“Uygun değildir” yargısı 1 puan; beğeninin doğruluk ölçüsü olmadığını açıklayan 2 puan daha alır.")],
"P42","Öğrenci iki sayfanın özelliklerini yalnız tablodan karşılaştırır."),
A("hatayı düzelt","orta","""Bir gözlem ekibi, birazdan gelecek öğrenciler için bahçeye teleskop kuruyor. Güneş gökyüzünde parlıyor ama düzenek henüz kullanıma hazır değil. Öğretmen, hazırlık bitmeden hiç kimsenin teleskoba yaklaşmasına izin vermiyor.""",[
("**Bu düzeneğin gözlem için neden tehlikeli olduğunu, teleskopta gördüğünüz ayrıntıyı kullanarak açıklayınız.**","Teleskobun ön açıklığı açıktır, güneş filtresi takılmamıştır (filtre masada durmaktadır). Teleskop Güneş ışığını toplar; bu hâliyle göz merceğine bakan kişinin gözü kalıcı zarar görür.",4,"Filtrenin takılı olmadığını görselden belirleyen 2 puan; ışığın toplanıp göze zarar vereceğini açıklayan 2 puan alır."),
("**Görseldeki eşyaları kullanarak lekeleri güvenle görmenin iki ayrı yolunu yazınız.**","1) Masadaki güneş filtresi teleskobun ön açıklığına, onu tümüyle kapatacak biçimde takılır; öğretmen eşliğinde bakılır. 2) Beyaz ekran kaldırılıp göz merceğinin arkasına konur; Güneş’in görüntüsü ekrana düşürülür, teleskoba değil ekrana bakılır.",4,"Her yol 2 puan: eşyayı doğru seçen 1, onu doğru yere koyup nereye bakılacağını yazan 1 puan alır. Filtreyi göz merceğine takan cevap o yoldan yalnız 1 puan alır.")],
"P43","Öğrenci filtrenin ve ekranın nerede olduğunu yalnız görselden belirler."),
A("bilgiyi denetle","kolay","""Yerel bir radyoda şu metin okunuyor: “Güneş, bize en yakın yıldızdır. Dünya gibi katı kayalardan oluşur. İç içe katmanları vardır. Kuzeyden bakıldığında saatin döndüğü yönde döner.” Dinleyiciler metinde iki bilimsel hata olduğunu bildiriyor.""",[
("**Metindeki iki hatalı cümleyi belirleyiniz.**","“Dünya gibi katı kayalardan oluşur.” ve “Kuzeyden bakıldığında saatin döndüğü yönde döner.”",2,"Her doğru cümle 1 puan. Doğru bir cümleyi de hatalı diye yazan cevaptan 1 puan düşülür."),
("**Hatalı cümleleri bilimsel bilgiye uygun biçimde yeniden yazınız.**","Güneş çok sıcak gazlardan oluşur. Güneş, kuzeyden bakıldığında saat yönünün tersine döner.",4,"Her düzeltme 2 puan. Yalnız “kayalardan oluşmaz” ya da “o yönde dönmez” diyen, doğrusunu yazmayan düzeltme 1 puan alır.")]),
A("açıkla, uygula","orta","""Belediye, bir cadde boyunca özdeş sokak lambaları dikiyor. Kaldırımda duran fotoğrafçı, caddenin sonuna doğru bir fotoğraf çekiyor ve lambaların fotoğrafta aynı büyüklükte görünmediğini fark ediyor.""",[
("**Özdeş lambaların fotoğrafta neden farklı büyüklükte göründüğünü açıklayınız.**","Lambaların gerçek boyları aynıdır ama fotoğrafçıya uzaklıkları farklıdır. Bir cisim uzaklaştıkça daha küçük görünür; bu yüzden caddenin sonundaki lamba en küçük görünür.",3,"Uzaklık farkını söyleyen 2 puan; gerçek boyların değişmediğini de belirten 1 puan daha alır."),
("**Bu durumdan yararlanarak Güneş’in gökyüzünde küçük görünmesinin nedenini yazınız.**","Güneş Dünya’dan çok büyüktür ama Dünya’ya çok uzaktır. Uzaktaki lamba gibi, uzak olduğu için küçük görünür.",3,"Güneş’in çok uzak olduğunu yazan 2 puan; gerçekte Dünya’dan çok büyük olduğunu ekleyen 1 puan alır. “Güneş küçük olduğu için” diyen cevap puan almaz.")],
"P44","Öğrenci lambaların uzaklaştıkça küçülen görünüşünü yalnız fotoğraftan görür."),
A("yorumla, tahmin et","zor","""Bir gözlemevi, mayıs ayında filtreli teleskopla gördüğü lekeleri takvime çiziyor ve her birine harf veriyor. Kuzeyin üstte olduğu çizimlerde lekeler soldan sağa doğru yer değiştirir. Dünya’dan bakıldığında Güneş bir turunu yaklaşık 27 günde tamamlar. K lekesi ay boyunca yok olmamıştır.""",[
("**K lekesinin 16 Mayıs’tan birkaç gün sonra neden görülemediğini açıklayınız.**","K lekesi 16 Mayıs’ta sağ kenardadır. Güneş dönmeyi sürdürdüğü için leke Dünya’dan görülmeyen yüze geçer; yok olmamıştır.",3,"Güneş’in dönmesini neden olarak yazan 2 puan; lekenin görülmeyen yüze geçtiğini söyleyen 1 puan alır."),
("**L ve M lekelerinden hangisinin yeniden görünen K lekesi olabileceğini, takvimdeki günleri ve 27 günlük süreyi kullanarak belirleyiniz.**","M lekesidir. K, 3 Mayıs’ta sol kenardaydı. 27 gün sonra, 3 + 27 = 30 Mayıs’ta yeniden sol kenarda olması beklenir; M de o gün sol kenarda çizilmiştir. 21 Mayıs’ta K arka yüzdedir, bu yüzden L başka bir lekedir.",5,"M’yi seçen 1 puan; 3 Mayıs ile 30 Mayıs’ı eşleştiren 2 puan; 27 günlük süreyle hesabı kuran 2 puan alır. Hesabı 10 Mayıs’tan yapıp 6 Haziran’ı bulan ve bunu M’nin yeriyle ilişkilendiren cevap da tam puan alır.")],
"P45","Öğrenci lekelerin hangi gün, diskin neresinde olduğunu yalnız takvimden okur."),
A("etkinlik planla","zor","""Bir köy okulunda “Güneş’i Tanıyalım” günü düzenlenecek. Okulda bir teleskop, teleskobun ön açıklığına uyan bir güneş filtresi, internete bağlı bir bilgisayar ve küçük bir kütüphane var. Günün sonunda her öğrenci Güneş lekeleri hakkında doğru bilgilerle bir sayfa yazacak.""",[
("**Öğrencilerin leke bilgisini iki ayrı yoldan toplayacağı bir plan tasarlayınız.**","Örnek: 1) Güneş filtresi teleskobun ön açıklığına takılır, lekeler öğretmenle birlikte sırayla gözlenip çizilir. 2) Bilgisayardan bir bilim kurumunun sitesi açılır ya da kütüphanedeki ansiklopediden lekelerin ne olduğu okunur ve not alınır.",4,"Okulda bulunan araçlarla kurulmuş her yol 2 puan. Yalnız aracın adını yazıp ne yapılacağını söylemeyen yol 1 puan alır."),
("**Planınıza göz sağlığını koruyacak bir kural ile bilgilerin doğruluğunu denetleyecek bir adım ekleyiniz.**","Kural örneği: Filtresi takılmamış teleskoba kimse yaklaşmaz, Güneş’e çıplak gözle ya da güneş gözlüğüyle bakılmaz. Denetleme örneği: Yazılan bilgi ikinci bir güvenilir kaynakla karşılaştırılır ya da öğretmene danışılır.",4,"Güvenlik kuralı 2 puan, denetleme adımı 2 puan. “Dikkatli olunur” ya da “bilgiler kontrol edilir” gibi nasıl yapılacağı belli olmayan ifadeler 1 puan alır.")]),
A("ilişki kur, tahmin et","orta","""Bir araştırma ekibi, Güneş fotoğrafındaki bir lekeyi üç bölgeye ayırıyor. Her bölgenin sıcaklığını ve fotoğrafta nasıl göründüğünü tabloya yazıyor.""",[
("**Tablodaki en az iki bölgeyi karşılaştırarak sıcaklık ile görünüş arasındaki ilişkiyi yazınız.**","Sıcaklık azaldıkça bölge daha koyu görünür. Örneğin lekenin çevresi 5 500 °C ve parlak sarıdır, ortası 3 700 °C ve siyaha yakındır.",3,"İlişkiyi doğru yönde kuran 2 puan; iki bölgenin sıcaklığını kanıt olarak yazan 1 puan alır."),
("**Lekenin ortası zamanla 5 500 °C’a ısınırsa fotoğrafta ne görüleceğini nedeniyle tahmin ediniz.**","Leke görünmez olur; çünkü ortası çevresiyle aynı sıcaklığa ulaşır ve onun kadar parlak görünür, aradaki koyuluk farkı kalmaz.",3,"“Leke kaybolur” ya da “parlaklaşır” tahmini 1 puan; bunu çevresiyle sıcaklığın eşitlenmesine bağlayan 2 puan daha alır.")],
"P46","Öğrenci bölgelerin sıcaklığını ve görünüşünü yalnız tablodan alır."),
A("benzet, sınırını bul","kolay","""Basketbol antrenmanında Kaan topu parmağının ucunda tutuyor. Topun üzerindeki ok, topun nasıl hareket ettiğini gösteriyor. Kaan’ın kardeşi, bu hareketi Güneş’in hareketine benzetiyor.""",[
("**Topun hareketinin Güneş’in hangi hareketine benzediğini gerekçesiyle belirleyiniz.**","Güneş’in dönme hareketine benzer. Top parmağın ucunda yerinden ayrılmadan kendi çevresinde dönmektedir; Güneş de kendi ekseni çevresinde döner.",3,"“Dönme” yanıtı 2 puan; topun yer değiştirmeden kendi çevresinde hareket ettiğini gerekçe yazan 1 puan alır. “Dolanma” yazan cevap puan almaz."),
("**Topun Güneş’e benzemeyen iki özelliğini yazınız.**","Örnekler: Top katı bir kılıfla kaplıdır, Güneş çok sıcak gazlardan oluşur. Top bir turunu çok kısa sürede, Güneş günler içinde tamamlar. Top ışık yaymaz, Güneş ışık yayar. Top Dünya’dan çok küçük, Güneş çok büyüktür.",2,"Topu Güneş’le karşılaştıran her doğru özellik 1 puan. Yalnız topu anlatan (“top turuncudur” gibi) ifade puan almaz.")],
"P47","Öğrenci topun hangi hareketi yaptığını yalnız görseldeki oktan anlar."),
A("araştırma tasarla","zor","""Araştırma yapmayı yeni öğrenen Yağmur, çalışmasını dört kutuluk bir şemayla planlıyor. Şemanın iki kutusunu henüz doldurmamış.""",[
("**Yağmur’un sorusuna uygun iki bilgi toplama aracı yazıp her birini neden seçtiğinizi açıklayınız.**","Örnek: Fen bilimleri ders kitabı ya da ansiklopedi, uzmanlar tarafından hazırlandığı ve “Güneş’in dönmesi” başlığı bulunabildiği için. Bir bilim kurumunun internet sitesi, hazırlayanı belli ve güncel olduğu için. Belgesel, uzman görüşmesi, gözlemevi gezisi de kabul edilir.",4,"Her uygun araç 1, aracın bu soruya neden uygun olduğunu anlatan her gerekçe 1 puan. “İnternet” gibi genel bir yanıt, hangi sayfa olduğu yazılmadıkça araç puanı almaz."),
("**“Doğrulama” kutusuna, dönme süresinin doğruluğunu sınayacak bir yol tasarlayınız.**","Bulunan süre en az bir başka güvenilir kaynaktaki süreyle karşılaştırılır. Süreler farklıysa Güneş’in hangi bölgesi için verildiğine bakılır (ekvator yaklaşık 25 gün, kutup çevresi yaklaşık 36 gün) ya da öğretmene sorulur.",3,"İkinci bir güvenilir kaynakla karşılaştırmayı yazan 2 puan; sonuçlar farklı çıkarsa ne yapılacağını ekleyen 1 puan alır.")],
"P48","Öğrenci araştırma sorusunu ve eksik kutuları yalnız şemadan görür."),
A("model tasarla","zor","""Sınıfın köşesindeki masada, Güneş maketi yapmak için malzemeler duruyor. Maket, Güneş’in iç içe katmanlarını, lekelerini ve kendi çevresindeki hareketini gösterecek. Malzemelerin hepsini kullanmak gerekmiyor.""",[
("**Katmanları ve lekeleri göstermek için hangi malzemeyi nasıl kullanacağınızı yazınız.**","Örnek: Köpük kürenin bir yarısının düz yüzüne turuncu ve sarı hamurla iç içe halkalar yapılır, böylece kesitte katmanlar görünür (ya da küre önce turuncu, sonra sarı hamurla sarılıp bir dilim kesilir). Siyah keçeden küçük parçalar kesilip dış yüze yapıştırılır; bunlar lekelerdir.",4,"Katmanların nasıl gösterileceği 2, lekelerin nasıl gösterileceği 2 puan. Malzemeyi seçip nasıl kullanılacağını yazmayan bölüm 1 puan alır."),
("**Maketi kuzeyden bakan birinin doğru yönde döndüğünü göreceği biçimde nasıl hareket ettireceğinizi açıklayınız.**","Çubuk kürenin ortasından geçirilir ve tabandaki deliğe oturtulur. Üstten bakıldığında saat yönünün tersine gidecek biçimde çubuk olduğu yerde çevrilir.",4,"Çubuğu kürenin ortasından geçirip yerinde döndüren 2 puan; yönü “üstten bakınca saat yönünün tersi” diye yazan 2 puan alır. Küreyi masanın çevresinde dolaştıran cevap hareket puanını alamaz.")],
"P49","Öğrenci kullanabileceği malzemeleri yalnız görselden seçer."),
A("iddiayı sına","orta","""Mahalle bilim kulübünde iki arkadaş tartışıyor.
Yiğit: “Bir cisim dönüyorsa yer değiştirir. Güneş yerinde duruyor gibi göründüğüne göre dönmüyor.”
Sıla: “Bir cisim yerinden ayrılmadan da dönebilir.”""",[
("**Hangi arkadaşın haklı olduğunu günlük yaşamdan bir örnekle destekleyerek belirleyiniz.**","Sıla haklıdır. Örneğin topaç, tavan vantilatörü ya da çömlekçi çarkı bulunduğu yerden ayrılmadan kendi çevresinde döner.",3,"Sıla’yı seçen 1 puan; yerinde dönen gerçek bir cisim örneği veren 2 puan alır. Tekerleğiyle yol alan araba gibi yer değiştiren bir örnek 1 puan alır."),
("**Güneş’in döndüğünü gösteren bir gözlem kanıtını yazınız.**","Güneş lekelerinin günler içinde diskin bir kenarından öbür kenarına doğru birlikte yer değiştirmesi, sonra bazılarının yeniden görünmesi. (Güneş filtreli teleskop çizimlerinden ya da gözlemevi fotoğraflarından izlenir.)",3,"Lekeleri kanıt olarak yazan 1 puan; lekelerin zamanla düzenli yer değiştirdiğini belirten 2 puan daha alır. Güneş’in doğup batmasını kanıt gösteren cevap puan almaz.")]),
A("yöntemi açıkla","orta","""Bundan yaklaşık 400 yıl önce bir gökbilimci, karanlık odasındaki teleskobu pencere kapağındaki delikten dışarı uzatıyor. Güneş lekelerini böyle inceliyor ve çizimlerini duvara asıyor.""",[
("**Gökbilimcinin gözlerini nasıl koruduğunu, baktığı yeri belirterek açıklayınız.**","Teleskobun göz merceğine değil, arkadaki kâğıda bakmaktadır. Güneş’in görüntüsü kâğıda düştüğü için Güneş ışığı doğrudan gözüne girmez.",3,"Kâğıda baktığını yazan 2 puan; ışığın doğrudan göze girmediğini ekleyen 1 puan alır. Yalnız “oda karanlık” diyen cevap puan almaz."),
("**Çizimlerin yıllar sonra da işe yaraması için her kâğıda yazılması gereken iki bilgiyi nedenleriyle yazınız.**","Tarih ve saat: çizimlerin sırası ve aradan geçen süre anlaşılsın diye. Gözlemi yapanın adı, gözlem yeri, kullanılan araç ya da kâğıdın hangi yanının kuzey olduğu: bilgi denetlenebilsin ve lekelerin hareketi doğru karşılaştırılsın diye. İkisi yeterlidir.",4,"Her uygun bilgi 1, bu bilginin ne işe yaradığını anlatan her neden 1 puan alır.")],
"P50","Öğrenci gökbilimcinin nereye baktığını yalnız görselden anlar."),
A("sınıflandır","kolay","""Bir öğrenci, Güneş’i araştırırken öğrendiklerini yapışkan notlara yazıyor. Panoya asmadan önce notları “Güneş’in yapısı”, “Güneş’in dönmesi” ve “Güvenli gözlem” başlıklarına ayıracak.""",[
("**Notların numaralarını uygun başlıkların altına yazarak üç sütunlu bir tablo hazırlayınız.**","Güneş’in yapısı: 1 ve 4. Güneş’in dönmesi: 2 ve 6. Güvenli gözlem: 3 ve 5.",3,"İki notu da doğru olan her başlık 1 puan. Bir başlıkta yalnız bir not doğruysa o başlık yarım puan alır."),
("**“Güneş’in yapısı” başlığına, notlarda bulunmayan doğru bir bilgi ekleyiniz.**","Örnek: Güneş’in yüzeyinde lekeler vardır. Lekeler çevresinden daha soğuktur. Güneş bir yıldızdır, ışık yayar. Güneş Dünya’dan çok büyüktür.",2,"Notlarda olmayan doğru bir yapı bilgisi 2 puan. Doğru ama yapıyla değil dönmeyle ilgili yeni bir bilgi 1 puan alır; notlardan birinin yinelenmesi puan almaz.")],
"P51","Öğrenci notların içeriğini yalnız görselden okur."),
A("sonuç çıkar, öner","orta","""İki kardeş, Güneş’in görüntüsünü izlemek için ucunda iğne deliği olan karton kutular yapıyor. Kutuların yan yüzü, içi görünsün diye açık çizilmiştir. Delikler özdeş, kutuların uzunlukları farklıdır.""",[
("**Kutunun uzunluğu ile ekrandaki görüntünün büyüklüğü arasındaki ilişkiyi iki kutuyu karşılaştırarak yazınız.**","Kutu uzadıkça ekrandaki görüntü büyür. Uzun kutudaki parlak daire, kısa kutudakinden daha geniştir.",3,"İlişkiyi doğru yönde yazan 2 puan; iki kutudaki görüntüyü karşılaştırarak kanıt gösteren 1 puan alır."),
("**Kardeşlerin duruşunun neden güvenli olduğunu belirtip bu kutuyu kullanacaklar için bir uyarı cümlesi yazınız.**","Güneş’e arkalarını dönmüşlerdir ve delikten Güneş’e değil, kutunun içindeki ekrana bakarlar. Uyarı örneği: “Delikten Güneş’e bakmayınız, yalnız ekrandaki görüntüyü izleyiniz.”",4,"Güneş’e arkalarının dönük olduğunu ya da ekrana baktıklarını yazan 2 puan; ne yapılmaması gerektiğini açıkça söyleyen uyarı 2 puan alır. “Dikkatli olunuz” gibi genel uyarı 1 puan alır.")],
"P52","Öğrenci kutu uzunluğunu, görüntü büyüklüğünü ve çocukların duruşunu yalnız görselden alır."),
]
