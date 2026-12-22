KOD="F.8.2.2.2"; AD="Tek karakter çaprazlamaları ile ilgili problemler çözerek sonuçlar hakkında yorum yapar."
from ciz import *
def tablo(baslik,satir,gen=(5.4,2.2),renk=None,fs=9):
    """Çok satırlı (\\n içeren) hücrelerde satır yüksekliğini büyüten tablo."""
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs); t.auto_set_column_width(list(range(len(baslik)))); t.scale(1,1.6)
        satirlar=[baslik]+[list(r) for r in satir]
        for (i,j),c in t.get_celld().items():
            n=max(str(x).count("\n")+1 for x in satirlar[i])
            if n>1: c.set_height(c.get_height()*(0.62*n+.15))
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
# ---------------------------------------------------------------- genetik çizim yardımcıları (yalnız bu kazanım)
import textwrap
import matplotlib.patches as mp
RN={"sarı":"#f4d03f","yeşil":"#7cb342","mor":"#8e44ad","beyaz":"#ffffff","pembe":"#f48fb1","kırmızı":"#e53935"}
def _kt(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",z=3,**k):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=z,**k)
def _ok(ax,a,b,et=None,fs=8,c="#444",dy=0,dx=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2+dx,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)
def tohum(ax,x,y,r=.28,renk="sarı",bur=False,z=4):
    th=np.linspace(0,2*np.pi,90); rr=r*(1+(.09*np.sin(9*th) if bur else 0))
    ax.add_patch(mp.Polygon(np.c_[x+rr*np.cos(th),y+rr*np.sin(th)],fc=RN.get(renk,renk),ec="#4e4e2a",lw=1,zorder=z))
    if not bur: ax.add_patch(mp.Circle((x-.3*r,y+.3*r),.18*r,fc="white",ec="none",alpha=.6,zorder=z+1))
    else:
        for a in (0.6,2.2,4.0): ax.plot([x,x+.6*r*np.cos(a)],[y,y+.6*r*np.sin(a)],c="#4e4e2a",lw=.7,zorder=z+1)
def cicek(ax,x,y,r=.32,renk="mor",z=4):
    for i in range(5):
        a=np.pi/2+2*np.pi*i/5
        ax.add_patch(mp.Ellipse((x+.55*r*np.cos(a),y+.55*r*np.sin(a)),r*.9,r*.62,angle=np.degrees(a),fc=RN.get(renk,renk),ec="#444",lw=.9,zorder=z))
    ax.add_patch(mp.Circle((x,y),r*.22,fc="#f9e79f",ec="#444",lw=.8,zorder=z+1))
def bitki(ax,x,boy=2.0,renk="mor",y0=0,cicek_var=True):
    ax.plot([x,x],[y0,y0+boy],c="#2e7d32",lw=2.2,zorder=3)
    for i,h in enumerate(np.linspace(.35,boy-.35,max(2,int(boy/0.55)))):
        sgn=1 if i%2 else -1
        ax.add_patch(mp.Ellipse((x+sgn*.22,y0+h),.42,.2,angle=sgn*25,fc="#81c784",ec="#2e7d32",lw=.8,zorder=3))
    if cicek_var: cicek(ax,x,y0+boy+.12,renk=renk)
def bakla(ax,x,y,tohumlar,boy=None,acik=True,renk="#9ccc65"):
    """Açık bakla: tohumlar = [(renk,bur), ...] soldan sağa."""
    n=len(tohumlar); L=boy or (.62*n+.5)
    ax.add_patch(mp.FancyBboxPatch((x,y-.32),L,.64,boxstyle="round,pad=.02,rounding_size=.32",fc=renk,ec="#33691e",lw=1.3,zorder=2))
    ax.add_patch(mp.FancyBboxPatch((x+.12,y-.2),L-.24,.4,boxstyle="round,pad=.02,rounding_size=.2",fc="#f1f8e9",ec="#558b2f",lw=.8,zorder=3))
    for i,(c,b) in enumerate(tohumlar): tohum(ax,x+.25+.31+i*(L-.5)/n,y,.24,c,b,z=5)
def kart(ax,x,y,w,h,baslik,satir,fc="#fffde7",ec="#8d6e63",fs=9,bfs=10):
    ax.add_patch(mp.FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.04,rounding_size=.15",fc=fc,ec=ec,lw=1.4,zorder=1))
    ax.text(x+w/2,y+h-.25,baslik,ha="center",va="top",fontsize=bfs,weight="bold",zorder=2)
    for i,s in enumerate(satir): ax.text(x+w/2,y+h-.75-i*.42,s,ha="center",va="top",fontsize=fs,zorder=2)
def kartlar(liste,w=2.3,h=2.0,gen=None,fs=9,ncol=None):
    """liste: (başlık, [satırlar]); ncol verilirse ızgara."""
    def f(ax):
        nc=ncol or len(liste); nr=(len(liste)+nc-1)//nc
        for i,(b,s_) in enumerate(liste):
            r,c=divmod(i,nc); kart(ax,c*(w+.3),(nr-1-r)*(h+.3),w,h,b,s_,fs=fs)
        ax.set_xlim(-.15,nc*(w+.3)-.15); ax.set_ylim(-.15,nr*(h+.3)-.15); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(1.55*(ncol or len(liste))+.4,6),1.9))
def punnett(ust,sol,hucre,baslik="",ust_et="",sol_et="",tohumlar=None,gen=(3.4,3.0),fs=12,vurgu=()):
    """2x2 (ya da 1x2/2x1) çaprazlama tablosu. hucre[i][j]: satır i, sütun j. tohumlar[i][j]: (renk,bur) ya da None."""
    def f(ax):
        nr,nc=len(sol),len(ust)
        for j,g in enumerate(ust):
            ax.add_patch(mp.Circle((j+1.5,nr+.5),.3,fc="#e3f2fd",ec="#1565c0",lw=1.3)); ax.text(j+1.5,nr+.5,g,ha="center",va="center",fontsize=fs,weight="bold")
        for i,g in enumerate(sol):
            ax.add_patch(mp.Circle((.5,nr-i-.5),.3,fc="#fce4ec",ec="#ad1457",lw=1.3)); ax.text(.5,nr-i-.5,g,ha="center",va="center",fontsize=fs,weight="bold")
        for i in range(nr):
            for j in range(nc):
                ax.add_patch(mp.Rectangle((j+1,nr-i-1),1,1,fc="#fff59d" if (i,j) in vurgu else "white",ec="#333",lw=1.3))
                t=hucre[i][j] if hucre else ""
                if tohumlar and tohumlar[i][j]:
                    tohum(ax,j+1.5,nr-i-.62,.2,*tohumlar[i][j]); ax.text(j+1.5,nr-i-.2,t,ha="center",va="center",fontsize=fs-2,weight="bold")
                else: ax.text(j+1.5,nr-i-.5,t,ha="center",va="center",fontsize=fs,weight="bold")
        if ust_et: ax.text(1+nc/2,nr+1.05,ust_et,ha="center",va="bottom",fontsize=9)
        if sol_et: ax.text(-.05,nr/2,sol_et,ha="right",va="center",fontsize=9,rotation=90)
        if baslik: ax.set_title(baslik,fontsize=9.5)
        ax.set_xlim(-.4 if sol_et else -.05,nc+1.1); ax.set_ylim(-.1,nr+1.45 if ust_et else nr+.95); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def kromozom(ax,x,y,tip="X",h=.9,c="#7e57c2",lw=7):
    a=h/2
    if tip=="X":
        ax.plot([x-a*.45,x+a*.45],[y-a,y+a],c=c,lw=lw,solid_capstyle="round",zorder=3)
        ax.plot([x-a*.45,x+a*.45],[y+a,y-a],c=c,lw=lw,solid_capstyle="round",zorder=3)
    else:
        ax.plot([x,x],[y-a,y+a*.15],c=c,lw=lw,solid_capstyle="round",zorder=3)
        ax.plot([x-a*.4,x],[y+a*.6,y+a*.15],c=c,lw=lw,solid_capstyle="round",zorder=3)
        ax.plot([x+a*.4,x],[y+a*.6,y+a*.15],c=c,lw=lw,solid_capstyle="round",zorder=3)
def agac(ifade,gen=(6,6.2)):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.1,12.6); ax.set_ylim(.0,8.0); ax.axis("off")
        X=[1.45,5.15,8.85]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kt(ax,X[lv],y,ifade[k],w=17,fs=9); k+=1
                hed=[(X[lv+1]-1.4,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.5,y+.42),(11.5,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.4,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.22 if et=="D" else -.22),et,ha="center",va="center",fontsize=9,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.5,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(12.0,7.85,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,gen)
def sutun(ad,de,yl,renk=None,ylim=None,baslik="",gen=(5,3),xl=""):
    def f(ax):
        ax.bar(ad,de,color=renk or "#64b5f6",ec="#333")
        for i,v in enumerate(de): ax.text(i,v+max(de)*.02,f"{v:g}".replace(".",","),ha="center",va="bottom",fontsize=9)
        ax.set_ylabel(yl); ax.spines[["top","right"]].set_visible(False)
        if xl: ax.set_xlabel(xl)
        ax.set_ylim(0,ylim or max(de)*1.18)
        if baslik: ax.set_title(baslik,fontsize=9.5)
    return (f,gen)
def gruplu(kat,seriler,etik,yl,renk=("#f4d03f","#7cb342","#8e44ad","#bdbdbd"),ylim=None,baslik="",gen=(5.6,3)):
    def f(ax):
        n=len(seriler); w=.8/n; x=np.arange(len(kat))
        for k,(s,e) in enumerate(zip(seriler,etik)):
            ax.bar(x+(k-(n-1)/2)*w,s,w,label=e,color=renk[k],ec="#333")
            for i,v in enumerate(s): ax.text(x[i]+(k-(n-1)/2)*w,v+(ylim or max(max(s) for s in seriler)*1.2)*.015,f"{v:g}",ha="center",va="bottom",fontsize=9)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9); ax.set_ylabel(yl); ax.legend(fontsize=9,frameon=False)
        ax.spines[["top","right"]].set_visible(False); ax.set_ylim(0,ylim or max(max(s) for s in seriler)*1.2)
        if baslik: ax.set_title(baslik,fontsize=9.5)
    return (f,gen)
def kusak(satirlar,gen=(5.6,3.4),ok_et=None,ara=2.9):
    """satirlar: [(başlık, [(tür, renk, alt yazı), ...]), ...] yukarıdan aşağı; tür: 'bitki' (renk=çiçek), 'kisa' (kısa bitki), 'tohum', 'bur' (buruşuk tohum), '×'."""
    def f(ax):
        n=len(satirlar); Y=[(n-1-i)*ara for i in range(n)]; mx=max(len(o) for _,o in satirlar); xl=-(mx-1)/2*1.25-.9
        for i,(bas,ogeler) in enumerate(satirlar):
            y=Y[i]; m=len(ogeler); xs=[(j-(m-1)/2)*1.25 for j in range(m)]
            ax.text(xl,y+.5,bas,ha="right",va="center",fontsize=9.5,weight="bold")
            for x,(tur,renk,alt) in zip(xs,ogeler):
                if tur=="×": ax.text(x,y+.5,"×",ha="center",va="center",fontsize=16,weight="bold"); continue
                if tur in("bitki","kisa"): bitki(ax,x,1.2 if tur=="bitki" else .6,renk,y0=y-.1)
                else: tohum(ax,x,y+.5,.3,renk,tur=="bur")
                if alt: ax.text(x,y-.25,alt,ha="center",va="top",fontsize=9)
            if i<n-1:
                ust=y-.75; alt_=Y[i+1]+(1.55 if any(tt in("bitki","kisa") for tt,_,_ in satirlar[i+1][1]) else .95)
                _ok(ax,(xl+.3,ust),(xl+.3,alt_))
                if ok_et: ax.text(xl+.5,(ust+alt_)/2,ok_et[i],ha="left",va="center",fontsize=9,style="italic",color="#333")
        ax.set_xlim(xl-2.3,(mx-1)/2*1.25+.7); ax.set_ylim(-.8,Y[0]+1.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def torbalar(t1,t2,et=("1. torba","2. torba"),gen=(5.4,2.6)):
    """t1,t2: [(renk, adet), ...]"""
    def f(ax):
        for k,(tt,e) in enumerate(zip((t1,t2),et)):
            x0=k*4.2
            ax.add_patch(mp.FancyBboxPatch((x0,0),3.4,2.4,boxstyle="round,pad=.05,rounding_size=.5",fc="#efebe9",ec="#6d4c41",lw=1.5))
            ax.plot([x0+1.2,x0+1.7,x0+2.2],[2.45,2.2,2.45],c="#6d4c41",lw=2)
            top=[c for c,a in tt for _ in range(a)]
            for i,c in enumerate(top):
                r,cc=divmod(i,6); ax.add_patch(mp.Circle((x0+.45+cc*.5,.4+r*.5),.2,fc=RN.get(c,c),ec="#333",lw=1))
            ax.text(x0+1.7,-.25,e,ha="center",va="top",fontsize=10,weight="bold")
        ax.set_xlim(-.2,7.8); ax.set_ylim(-.75,2.7); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def baklalar(liste,gen=(6,2.2),dikey=False):
    """liste: (etiket, [(renk,bur), ...])"""
    def f(ax):
        L=max(.62*len(t)+.5 for _,t in liste)
        for i,(e,t) in enumerate(liste):
            y=-i*1.0
            bakla(ax,.8,y,t,boy=L); ax.text(.45,y,e,ha="right",va="center",fontsize=11,weight="bold")
        ax.set_xlim(-.2,L+1.0); ax.set_ylim(-len(liste)+.4,.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
CIZ={}; GEM={}; T=[]; O=[]
def t(**k): T.append(k)
def o(**k): O.append(k)

# ===================== TEST =====================
# 1
GEM["P01"]=("""Three panels side by side, left to right, close-up side view of garden pea plants (Pisum sativum) with clear textbook-like flower anatomy. Panel 1: two adult hands; one hand gently opens the petals of a still-closed WHITE pea flower and the other hand uses fine metal tweezers to pull out the small stamens (anthers) from inside it; a few removed stamens lie on a small dish below. Panel 2: a small soft paintbrush whose tip is covered with yellow pollen is moved from an open PURPLE pea flower (left, on its own plant) toward the same white pea flower (right, on another plant); the purple and white flowers are clearly different colours. Panel 3: the same white pea flower is now completely enclosed in a small white paper bag tied with a thin string around the flower stalk; the plant is otherwise unchanged. Same plants, same scale in all panels. No faces, no text, no numbers, no arrows.""",["1","2","3"])
t(tip="deney_tasarimi",kalip="görselli",z="kolay",g="P01",
k="Bir ziraat mühendisi, mor çiçekli bir bezelyenin polenleriyle beyaz çiçekli bir bezelyeyi tozlaştırmak istiyor. Bunun için görseldeki üç adımı sırasıyla uyguluyor.\n\n**Mühendisin 1. ve 3. adımları uygulamasının amacı aşağıdakilerden hangisidir?**",
s=["Beyaz çiçeğin yalnız seçilen mor çiçeğin polenleriyle tozlaşmasını sağlamak",
   "Beyaz çiçekten oluşacak tohumların daha çabuk olgunlaşmasını sağlamak",
   "Mor çiçek renginin yavrularda baskın olarak görünmesini sağlamak",
   "Beyaz çiçeğin polenlerinin mor çiçeğe taşınmasını kolaylaştırmak"],
cel=[None,"Erkek organların alınması ve çiçeğin torbalanması tozlaşmayı denetlemek içindir; tohumların olgunlaşma hızıyla ilgili değildir.",
     "Hangi rengin baskın olduğunu genler belirler; mühendisin yaptığı işlemler baskınlığı değiştiremez.",
     "Polen mor çiçekten beyaz çiçeğe taşınmaktadır; 1. adımda beyaz çiçeğin kendi erkek organları alındığı için beyazın poleni kullanılmaz."],
coz="1. adımda beyaz çiçeğin erkek organları polen olgunlaşmadan alınır; böylece çiçek kendi poleniyle tozlaşamaz. 3. adımda torba, rüzgârın ya da böceklerin başka bitkilerden polen getirmesini engeller. Bu iki önlem sayesinde oluşan tohumların yalnız mor ve beyaz atalardan geldiği kesinleşir. C seçeneği çekicidir; ancak yavruda hangi rengin görüneceğini atalardan gelen genler belirler, tozlaşma tekniği belirlemez.")
# 2
CIZ["P02"]=kusak([("Atalar",[("bitki","mor","saf döl mor"),("×","",""),("bitki","beyaz","saf döl beyaz")]),
                  ("Yavrular",[("bitki","mor","")]*6)],gen=(5.4,3.3))
t(tip="deney_yorumlama",kalip="görselli",z="kolay",g="P02",
k="Okul bahçesindeki bezelye tarhında çalışan bir grup, saf döl mor çiçekli bir bezelyeyi saf döl beyaz çiçekli bir bezelyeyle çaprazlıyor. Oluşan tohumları ekip yetişen bitkileri bir şemada gösteriyor.\n\n**Şemadaki yavruların çiçek rengine bakılarak hangi sonuca ulaşılır?**",
s=["Mor çiçek rengi, beyaz çiçek rengine baskındır.",
   "Beyaz çiçek rengi geni yavrulara hiç aktarılmamıştır.",
   "Yavru bitkilerin hepsi saf döl mor çiçeklidir.",
   "Beyaz çiçek rengi sonraki kuşaklarda hiç görülmez."],
cel=[None,"Yavrular beyaz atadan da bir gen almıştır; bu gen yalnızca baskın mor gen yanında kendini göstermez.",
     "Her yavru genlerden birini mor, birini beyaz atadan alır; bu nedenle yavruların hepsi melez döldür.",
     "Melez yavrular kendi aralarında çaprazlanırsa beyaz çiçekli bitkiler yeniden ortaya çıkabilir."],
coz="Şemada atalardan biri saf döl mor, diğeri saf döl beyazdır; yetişen altı yavrunun hepsi mor çiçeklidir. Yavrular iki atadan da gen aldığı hâlde yalnız mor renk görüldüğüne göre mor renk baskın, beyaz renk çekiniktir. B seçeneği güçlü bir çeldiricidir: beyaz renk geni kaybolmamış, melez yavrularda çekinik olarak saklı kalmıştır.")
# 3
CIZ["P03"]=torbalar([("mor",6),("beyaz",6)],[("beyaz",12)],et=("1. torba","2. torba"))
t(tip="model_benzetme",kalip="görselli",z="orta",g="P03",
k="Fen bilimleri öğretmeni, çaprazlamayı modellemek için iki torbaya boncuk koyuyor. Mor boncuk mor çiçek genini (M), beyaz boncuk beyaz çiçek genini (m) temsil ediyor. Öğrenciler her seferinde iki torbadan rastgele birer boncuk çekip bir yavru oluşturuyor, sonra boncukları torbalarına geri koyuyor. Mor çiçek rengi beyaza baskındır.\n\n**Öğretmenin torbalarıyla modellenen çaprazlamada yavruların yaklaşık yüzde kaçının beyaz çiçekli olması beklenir?**",
s=["%50","%25","%75","%100"],
cel=[None,"Bu oran iki melez atanın (Mm × Mm) çaprazlanmasında beklenir; 2. torbada mor boncuk yoktur.",
     "İki torbadaki beyaz boncukların toplam boncuklara oranıdır (18/24); bir yavru her torbadan yalnız bir boncuk aldığı için bu hesap yanlıştır.",
     "2. torbadan her zaman beyaz boncuk gelir; ancak 1. torbadan mor boncuk gelirse yavru mor çiçekli olur."],
coz="Torbalar atalarının gametlerini temsil eder: 1. torbada eşit sayıda M ve m olduğundan bu ata melez döldür (Mm); 2. torbada yalnız m bulunduğundan bu ata beyaz çiçeklidir (mm). Mm × mm çaprazlamasında yavruların yarısı Mm (mor), yarısı mm (beyaz) olur. %75 seçeneği, iki torbadaki beyaz boncukları toplayıp oran bulan öğrencinin tuzağıdır.")
# 4
CIZ["P04"]=sutun(["Mor çiçekli","Beyaz çiçekli"],[612,205],"Bitki sayısı",renk=["#8e44ad","#f5f5f5"],gen=(4.2,3))
t(tip="veri_yorumlama",kalip="grafikli",z="orta",g="P04",
k="Bir tohum firmasının araştırma bahçesinde iki mor çiçekli bezelye çaprazlanıyor. Elde edilen tohumlar ekiliyor ve yetişen bitkiler çiçek rengine göre sayılıyor. Mor çiçek geni (M), beyaz çiçek genine (m) baskındır.\n\n**Grafikteki bitki sayılarına göre çaprazlanan mor çiçekli bezelyelerin genotipleri hangisidir?**",
s=["Mm ve Mm","MM ve Mm","MM ve MM","Mm ve mm"],
cel=[None,"MM genotipli ata her yavruya M geni verir; bu çaprazlamada beyaz çiçekli yavru oluşmaz.",
     "İki ata da yalnız M geni verebildiği için yavruların hepsi mor çiçekli olurdu.",
     "mm genotipli ata beyaz çiçekli olur; oysa iki ata da mor çiçeklidir. Ayrıca bu çaprazlamada oran yaklaşık 1:1 olurdu."],
coz="Grafikte 612 mor ve 205 beyaz çiçekli bitki vardır; 612/205 yaklaşık 3'e eşittir, yani oran 3 mor : 1 beyazdır. Mor atalardan beyaz yavru çıktığına göre iki ata da çekinik m genini taşır; ikisi de melezdir (Mm). MM ve Mm seçeneği, atalardan birinin melez olmasını yeterli sanan öğrencinin seçimidir; oysa beyaz yavru için iki atadan da m gelmesi gerekir.")
# 5
CIZ["P05"]=gruplu(["1. çaprazlama","2. çaprazlama","3. çaprazlama","4. çaprazlama"],[[400,204,298,0],[0,196,102,400]],["Uzun boylu","Kısa boylu"],"Yavru sayısı",renk=("#43a047","#ffb74d"),ylim=470,gen=(6,3))
t(tip="veri_yorumlama",kalip="grafikli",z="zor",g="P05",
k="Bir genetik laboratuvarında gövde boyu bakımından dört ayrı bezelye çaprazlaması yapılıyor ve her çaprazlamadan 400 yavru yetiştiriliyor. Uzun boy geni (U), kısa boy genine (u) baskındır.\n\n**Grafiğe göre atalarından en az biri saf döl uzun boylu olan çaprazlama hangisidir?**",
s=["1. çaprazlama","3. çaprazlama","2. çaprazlama","4. çaprazlama"],
cel=[None,"İki ata da uzun boylu olabilir ama kısa yavruların çıkması iki atanın da u geni taşıdığını gösterir; atalar melezdir.",
     "Yavruların yaklaşık yarısı kısadır; bu, Uu × uu çaprazlamasının sonucudur ve saf döl uzun ata yoktur.",
     "Bütün yavrular kısadır; atalar uu genotiplidir."],
coz="Saf döl uzun (UU) bir ata her yavruya U geni verir; bu yüzden diğer ata ne olursa olsun bütün yavrular uzun boylu olur. Grafikte 400 yavrunun hepsinin uzun olduğu tek çaprazlama 1'dir. 3. çaprazlamada oran yaklaşık 3 uzun : 1 kısadır; burada iki ata da melezdir (Uu × Uu). En güçlü çeldirici 3'tür; uzun yavruların çok olması saf döl ata bulunduğunu göstermez.")
# 6
CIZ["P06"]=punnett(["s","s"],["S","s"],[["Ss","Ss"],["ss","ss"]],tohumlar=[[("sarı",False),("sarı",False)],[("yeşil",False),("yeşil",False)]],ust_et="2. atanın gametleri",sol_et="1. atanın gametleri")
t(tip="onculu",kalip="öncüllü",z="orta",g="P06",sira=True,dogru="I ve II",
k="Sınıf panosuna asılan çaprazlama tablosunda tohum rengi bakımından iki bezelyenin gametleri ve oluşabilecek yavruların genotipleri gösterilmiştir. Sarı tohum geni (S), yeşil tohum genine (s) baskındır.\n\nI. Atalardan biri melez döl sarı tohumludur.\nII. Yavruların yarısının yeşil tohumlu olması beklenir.\nIII. Sarı tohumlu yavruların bir kısmı saf döldür.\n\n**Panodaki tabloya göre yukarıdaki yargılardan hangileri doğrudur?**",
s=ONC,
cel=["II de doğrudur; tablodaki dört hücreden ikisi ss'dir.",None,
    "III yanlıştır; sarı tohumlu yavruların hepsi Ss genotiplidir, SS yavru oluşmaz.",
    "I doğrudur, III yanlıştır; sarı yavruların hiçbiri saf döl değildir."],
coz="Tabloda 1. atanın gametleri S ve s olduğundan bu ata Ss, yani melez döl sarıdır; 2. atanın iki gameti de s olduğundan o ata yeşil tohumludur (I doğru). Dört hücrenin ikisi Ss, ikisi ss'dir; yavruların yarısı yeşil beklenir (II doğru). Sarı yavruların hepsi Ss olduğundan aralarında saf döl yoktur (III yanlış).")
# 7
CIZ["P07"]=tablo(["Çaprazlama","Atalar","Sarı tohum","Yeşil tohum"],[["1","Sarı × Sarı","120","0"],["2","Sarı × Yeşil","62","58"],["3","Sarı × Sarı","91","29"],["4","Yeşil × Yeşil","0","120"]],gen=(5.4,2.0))
t(tip="hipotez_sinama",kalip="tablolu",z="zor",g="P07",
k="Bir öğrenci \"Atalardan en az biri sarı tohumlu ise yavruların hepsi sarı tohumlu olur.\" hipotezini sınamak için tarım müdürlüğünün deneme bahçesinden dört çaprazlamanın sonuçlarını alıyor.\n\n**Tablodaki hangi çaprazlamalar öğrencinin hipotezini çürütür?**",
s=["2 ve 3","Yalnız 3","Yalnız 2","1 ve 4"],
cel=[None,"2. çaprazlamada da atalardan biri sarı tohumludur ama yeşil tohumlu yavrular çıkmıştır; bu da hipotezi çürütür.",
     "3. çaprazlamada iki ata da sarı olduğu hâlde yeşil yavrular çıkmıştır; bu çaprazlama da hipotezle çelişir.",
     "1. çaprazlama hipotezle uyumludur; 4. çaprazlamada sarı ata yoktur, hipotez bu durumu kapsamaz."],
coz="Hipotezi çürütmek için atalarından en az biri sarı olduğu hâlde yeşil yavru veren bir çaprazlama gerekir. Tabloda 2. çaprazlamada (Sarı × Yeşil) 58, 3. çaprazlamada (Sarı × Sarı) 29 yeşil yavru vardır. 1. çaprazlama hipotezle uyumludur; 4. çaprazlamada sarı ata olmadığı için hipotezi sınamaz. Yalnız 3 seçeneği, sarı × yeşil çaprazlamasını gözden kaçıran öğrencinin seçimidir.")
# 8
CIZ["P08"]=kusak([("Atalar",[("tohum","sarı","saf döl sarı"),("×","",""),("tohum","yeşil","saf döl yeşil")]),
                  ("1. kuşak",[("tohum","sarı","")]*5),
                  ("2. kuşak",[("tohum","sarı",""),("tohum","sarı",""),("tohum","yeşil",""),("tohum","sarı",""),("tohum","sarı",""),("tohum","sarı",""),("tohum","yeşil",""),("tohum","sarı","")])],
                 ok_et=["çaprazlama","1. kuşak kendi arasında"],gen=(5.8,4.0))
t(tip="neden_sonuc",kalip="görselli",z="orta",g="P08",
k="Mendel'in deneylerini tekrarlayan bir üniversite öğrencisi, tohum rengi bakımından iki kuşak boyunca elde ettiği sonuçları şemaya işliyor.\n\n**Şemaya göre 2. kuşakta yeşil tohumların yeniden ortaya çıkmasının nedeni aşağıdakilerden hangisidir?**",
s=["1. kuşaktaki bitkilerin yeşil tohum genini taşıyıp gametlerinin bir kısmına aktarması",
   "1. kuşaktaki bitkilerde sarı tohum geninin zamanla yeşil tohum genine dönüşmesi",
   "Yeşil tohum geninin 1. kuşakta hiç bulunmaması, 2. kuşakta yeniden oluşması",
   "1. kuşaktaki bitkilerin saf döl yeşil tohumlu başka bitkilerle tozlaşması"],
cel=[None,"Genler kuşaktan kuşağa kendiliğinden başka bir gene dönüşmez; yeşil gen zaten 1. kuşakta vardı.",
     "1. kuşak bitkileri yeşil atadan bir s geni almıştır; gen kaybolup yeniden oluşmamıştır.",
     "Şemada 1. kuşak bitkilerinin kendi aralarında çaprazlandığı belirtilmiştir; başka bitki kullanılmamıştır."],
coz="Şemada 1. kuşaktaki tohumların hepsi sarıdır ama bu bitkiler bir geni sarı, bir geni yeşil atadan almıştır (Ss). Bu melez bitkilerin gametlerinin yarısı s taşır; iki s'li gamet birleştiğinde ss genotipli yeşil tohum oluşur. 2. kuşaktaki sekiz tohumun ikisinin yeşil olması da bu yaklaşık 3:1 oranıyla uyumludur. C seçeneği, görünmeyen genin yok olduğunu sanan yaygın yanılgıya dayanır.")
# 9
CIZ["P09"]=punnett(["M","m"],["M","m"],[["MM","Mm"],["Mm","mm"]],baslik="Nehir'in defteri: Mm × Mm\nSonuç: Yavruların 3/4'ü beyaz çiçekli olur.",ust_et="",sol_et="",gen=(3.6,3.2))
t(tip="hata_bulma",kalip="görselli",z="orta",g="P09",
k="Nehir, çiçek rengi bakımından melez iki bezelyenin çaprazlamasını defterine tablo olarak çiziyor ve altına bir sonuç yazıyor. Mor çiçek geni (M), beyaz çiçek genine (m) baskındır.\n\n**Nehir'in defterindeki tablo ve sonuç için aşağıdakilerden hangisi doğrudur?**",
s=["Tablo doğrudur; Nehir m geni taşıyan her yavruyu beyaz sanarak sonuçta hata yapmıştır.",
   "Tablo yanlıştır; melez bir bitkinin her gametinde iki gen birlikte bulunmalıdır.",
   "Tablo yanlıştır; MM hücresinin yerinde mm, mm hücresinin yerinde MM olmalıdır.",
   "Tablo ve sonuç doğrudur; çekinik gen taşıyan yavrular çoğunlukta olduğu için beyaz baskındır."],
cel=[None,"Gametler her karakter için genlerden yalnız birini taşır; tablodaki tek harfli gametler doğrudur.",
     "Hücreler, üstteki ve soldaki gametlerin birleşimidir; M ile M'nin birleştiği hücre MM olur.",
     "Baskınlık yavruların sayısına göre değil, melez bireyde hangi özelliğin görüldüğüne göre belirlenir; Mm bitkiler mordur."],
coz="Defterdeki tablo doğrudur: MM, Mm, Mm ve mm hücreleri melez iki atanın gametlerinin birleşmesinden oluşur. Ancak Mm genotipli yavrular baskın M geni taşıdığı için mor çiçeklidir; yalnız mm olan yavru beyazdır. Doğru sonuç yavruların 3/4'ünün mor, 1/4'ünün beyaz olmasıdır. Nehir, m geni bulunan üç hücreyi beyaz saymıştır.")
# 10
t(tip="gorus_degerlendirme",kalip="bağlam",z="kolay",
k="Komşularının üç kız çocuğu olduğunu öğrenen üç arkadaş, ailenin bekleyeceği dördüncü bebek hakkında konuşuyor.\nBora: \"Üç kızdan sonra erkek bebek olma olasılığı artık daha yüksektir.\"\nAsya: \"Her doğumda bebeğin erkek olma olasılığı yarı yarıyadır.\"\nEce: \"Bebeğin cinsiyeti anneden gelen eşey kromozomuyla belirlenir.\"\n\n**Arkadaşlardan hangisinin söylediği bilimsel olarak doğrudur?**",
s=["Yalnız Asya","Yalnız Bora","Asya ve Ece","Bora ve Ece"],
cel=[None,"Önceki doğumlar sonrakini etkilemez; her döllenme birbirinden bağımsızdır.",
     "Annenin bütün yumurtaları X kromozomu taşır; cinsiyeti babadan gelen sperm belirler.",
     "İki görüş de yanlıştır: olasılık önceki doğumlarla değişmez, cinsiyeti anne belirlemez."],
coz="Babanın spermlerinin yaklaşık yarısı X, yarısı Y kromozomu taşır; annenin yumurtaları ise hep X taşır. Bu nedenle her doğumda bebeğin erkek olma olasılığı 1/2'dir ve önceki çocukların cinsiyeti bu olasılığı değiştirmez. Bora'nın düşüncesi \"sıra erkeğe geldi\" yanılgısıdır; Ece ise cinsiyeti belirleyen ebeveyni karıştırmıştır.")
# 11
def _cinsiyet():
    def f(ax):
        _kt(ax,1.2,4.3,"Anne",fc="#fce4ec",ec="#ad1457",fs=10); _kt(ax,6.8,4.3,"Baba",fc="#e3f2fd",ec="#1565c0",fs=10)
        kromozom(ax,.85,3.3,"X"); kromozom(ax,1.55,3.3,"X"); kromozom(ax,6.45,3.3,"X"); kromozom(ax,7.15,3.3,"Y",c="#26a69a")
        for x,tt,c,ad in ((0,"X","#7e57c2","Yumurta"),(2.4,"X","#7e57c2","Yumurta"),(5.6,"X","#7e57c2","Sperm"),(8.0,"Y","#26a69a","Sperm")):
            ax.add_patch(mp.Circle((x,1.75),.5,fc="#fff8e1",ec="#8d6e63",lw=1.2)); kromozom(ax,x,1.75,tt,h=.55,c=c,lw=5)
            ax.text(x,1.1,ad,ha="center",va="top",fontsize=9)
        for a,b in (((1.0,2.75),(0.2,2.3)),((1.4,2.75),(2.2,2.3)),((6.6,2.75),(5.8,2.3)),((7.0,2.75),(7.8,2.3))): _ok(ax,a,b)
        ax.text(4,4.3,"Döllenmede bir yumurta\nbir spermle birleşir.",ha="center",va="center",fontsize=9,style="italic")
        ax.set_xlim(-.7,8.7); ax.set_ylim(.6,4.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5.6,2.8))
CIZ["P10"]=_cinsiyet()
t(tip="model_benzetme",kalip="görselli",z="kolay",g="P10",
k="Biyoloji kulübü, insanda cinsiyetin belirlenmesini anlatmak için okul koridoruna eşey kromozomlarını gösteren bir şema asıyor.\n\n**Kulübün şemasına göre bir bebeğin erkek olmasını belirleyen durum aşağıdakilerden hangisidir?**",
s=["Yumurtanın Y kromozomu taşıyan bir spermle döllenmesi",
   "Annenin yumurtasının Y kromozomu taşıması",
   "Yumurtanın X kromozomu taşıyan bir spermle döllenmesi",
   "Zigotta iki tane X kromozomunun bulunması"],
cel=[None,"Şemada annenin iki eşey kromozomu da X'tir; anneden gelen yumurtalar her zaman X taşır.",
     "X taşıyan sperm yumurtayı döllerse zigot XX olur ve bebek kız olur.",
     "İki X kromozomu taşıyan zigottan kız birey gelişir."],
coz="Şemada annenin eşey kromozomları XX, babanınkiler XY'dir; yumurtaların hepsi X taşırken spermlerin bir kısmı X, bir kısmı Y taşır. Yumurtayı Y taşıyan bir sperm döllerse zigot XY olur ve bebek erkek olur. Bu yüzden cinsiyeti babadan gelen eşey kromozomu belirler; B seçeneği bu bilginin tersine dayanan yaygın bir yanılgıdır.")
# 12
CIZ["P11"]=tablo(["Ay","Doğan kız bebek","Doğan erkek bebek"],[["Ocak","46","50"],["Şubat","52","49"],["Mart","47","51"],["Nisan","50","48"]],gen=(4.8,2.0))
t(tip="olumsuz_kok",kalip="tablolu",z="orta",g="P11",
k="Bir devlet hastanesinin kayıt biriminde çalışan memur, dört ay boyunca doğan bebeklerin cinsiyetlerini tabloya işliyor.\n\n**Kayıt tablosu ve cinsiyetin belirlenmesiyle ilgili bilgiler dikkate alındığında aşağıdakilerden hangisi <u>söylenemez</u>?**",
s=["Kız bebek doğan bir ailenin bir sonraki bebeğinin erkek olma olasılığı daha yüksektir.",
   "Her ay doğan kız ve erkek bebek sayıları birbirine yakındır.",
   "Dört ayda doğan erkek bebeklerin sayısı kız bebeklerden biraz fazladır.",
   "Sonuçlar, her doğumda kız ya da erkek bebek olma olasılığının eşit olmasıyla uyumludur."],
cel=[None,"Tabloda her ay iki sayı arasındaki fark birkaç bebektir; sayılar birbirine yakındır.",
     "Erkekler 50+49+51+48 = 198, kızlar 46+52+47+50 = 195'tir; bu yargı tablodan çıkar.",
     "Kız ve erkek sayılarının her ay yaklaşık eşit olması, olasılıkların eşit olduğu bilgisiyle örtüşür."],
coz="Tabloda dört ayda 195 kız ve 198 erkek bebek doğmuştur; her ay iki sayı birbirine çok yakındır. Bu sonuç, babanın spermlerinin yaklaşık yarısının X, yarısının Y taşımasıyla uyumludur. Ancak her döllenme ayrı bir olaydır; bir ailenin önceki çocuğunun kız olması sonrakinin cinsiyet olasılığını değiştirmez. Bu yüzden A seçeneğindeki yargı söylenemez.")
# 13
CIZ["P12"]=kartlar([("1. çaprazlama",["Sarı × Sarı","Ss × Ss"]),("2. çaprazlama",["Sarı × Yeşil","Ss × ss"]),("3. çaprazlama",["Sarı × Yeşil","SS × ss"]),("4. çaprazlama",["Yeşil × Yeşil","ss × ss"])],w=2.3,h=1.7,gen=(6,1.6))
t(tip="karsilastirma",kalip="görselli",z="orta",g="P12",
k="Bir tarım lisesi öğretmeni, sera çalışması öncesinde dört çaprazlamayı kartlara yazıp öğrencilerine dağıtıyor. Sarı tohum geni (S), yeşil tohum genine (s) baskındır.\n\n**Kartlardaki çaprazlamaların yeşil tohumlu yavru verme olasılıkları büyükten küçüğe nasıl sıralanır?**",
s=["4, 2, 1, 3","4, 1, 2, 3","1, 2, 4, 3","2, 4, 1, 3"],
cel=[None,"1. çaprazlamada yeşil olasılığı 1/4, 2. çaprazlamada 1/2'dir; 2 ile 1'in yeri karışmıştır.",
     "4. çaprazlamada iki ata da ss olduğundan bütün yavrular yeşildir; en büyük olasılık 4'tedir.",
     "2. çaprazlamada olasılık 1/2'dir; 4. çaprazlamadaki 1 (%100) olasılıktan küçüktür."],
coz="Yeşil tohum için yavrunun iki atadan da s alması gerekir. 4. kartta (ss × ss) bütün yavrular yeşildir (%100); 2. kartta (Ss × ss) yarısı (%50); 1. kartta (Ss × Ss) dörtte biri (%25) yeşil beklenir. 3. kartta SS'li ata her yavruya S verdiği için yeşil yavru oluşmaz (%0). Sıralama 4, 2, 1, 3'tür.")
# 14

CIZ["P70"]=kartlar([("1. kayıt",["Atalarından biri","kısa boyludur."]),("2. kayıt",["Atalarının ikisi de","uzun boyludur."]),("3. kayıt",["Kardeşlerinin çoğu","uzun boyludur."]),("4. kayıt",["Saf döl uzun bir bitkiyle","çaprazlanınca 80 yavrunun","hepsi uzun olmuştur."])],w=3.1,h=2.1,gen=(5.4,3.6),ncol=2)
t(tip="karar",kalip="görselli",z="zor",g="P70",kurgu="KG9",islev="Öğrenci bitkiyle ilgili dört kaydın içeriğini yalnız görselden alır.",
k="Bir gen bankasında çalışan Rüya Hanım, etiketi silinmiş uzun boylu bir bezelyenin melez döl olduğunu kanıtlamak istiyor. Arşivde bu bitkiyle ilgili dört kayıt buluyor. Uzun boy geni (U), kısa boy genine (u) baskındır.\n\n**Rüya Hanım'ın amacına ulaşması için hangi kayıt tek başına yeterlidir?**",
s=["1. kayıt","2. kayıt","3. kayıt","4. kayıt"],
cel=[None,"İki uzun boylu atadan UU genotipli yavru da oluşabilir; bu kayıt bitkinin melez olduğunu kesinleştirmez.",
     "Uzun boylu kardeşler UU da Uu da olabilir; kardeşlerin boyu bu bitkinin hangi genleri aldığını göstermez.",
     "Saf döl uzun bitki her yavruya U verir; incelenen bitki melez de olsa saf döl de olsa yavrular uzun olurdu."],
coz="Kısa boylu ata uu genotiplidir ve her yavrusuna u geni verir. İncelenen bitki uzun boylu olduğuna göre diğer atasından U almıştır; genotipi kesin olarak Uu'dur. Bu nedenle 1. kayıt tek başına yeterlidir. 2 ve 3. kayıtlarda bitki UU da Uu da olabilir. 4. kayıttaki çaprazlamada ise iki durumda da yalnız uzun boylu yavru oluşacağından sonuç ayırt edici değildir.")
# 15
CIZ["P14"]=kartlar([("K",["Zigot gelişerek","tohumu oluşturur."]),("L",["Polen ile yumurta","birleşir."]),("M",["Melez bitkide genlerden","yalnız biri gamete geçer."]),("N",["Tohum çimlenir; bitkinin","özellikleri ortaya çıkar."])],w=3.4,h=1.6,gen=(5.2,2.7),fs=9,ncol=2)
t(tip="surec_siralama",kalip="görselli",z="orta",g="P14",
k="Ela, melez bir bezelyeden yeni bir bitkinin oluşmasına kadar geçen olayları kartlara yazmış ama kartları karıştırmıştır.\n\n**Ela'nın kartlarındaki olayların doğru sıralaması aşağıdakilerden hangisidir?**",
s=["M, L, K, N","L, M, K, N","M, K, L, N","L, K, M, N"],
cel=[None,"Gametler döllenmeden önce oluşur; polen ile yumurtanın birleşmesi gamet oluşumundan sonra gelir.",
     "Zigot döllenmeyle oluşur; zigotun tohuma dönüşmesi döllenmeden önce olamaz.",
     "Döllenme için önce gametlerin oluşması gerekir; gamet oluşumu sona yerleştirilemez."],
coz="Önce melez bitkinin gametleri oluşur ve her gamete tohum rengi genlerinden yalnız biri geçer (M). Ardından polen ile yumurta birleşerek zigotu oluşturur (L). Zigot gelişerek tohumu meydana getirir (K); tohum çimlenince bitkinin genotipine bağlı özellikleri ortaya çıkar (N). B seçeneği döllenmeyi gamet oluşumundan önceye koyan öğrencinin seçimidir.")
# 16
t(tip="dy_dizi",kalip="bağlam",z="orta",
k="Fen bilimleri dersinde Kuzey, öğretmeninin tahtaya yazdığı ifadeleri doğru (D) ya da yanlış (Y) olarak işaretleyecek. Gövde uzunluğunda uzun boy geni (U), kısa boy genine (u) baskındır.\n\n• Uu genotipli bir bezelye uzun boyludur.\n• İki kısa boylu bezelyenin yavruları arasında uzun boylu birey çıkabilir.\n• Bezelyenin gövde uzunluğu, fenotipine bir örnektir.\n• Uzun boylu her bezelyenin genotipi UU'dur.\n\n**Kuzey'in ifadeleri yukarıdan aşağıya doğru işaretlemesi aşağıdakilerden hangisinde verilmiştir?**",
s=["D, Y, D, Y","D, D, D, Y","Y, Y, D, D","D, Y, Y, Y"],
cel=[None,"Kısa boylu bezelyeler uu'dur; ikisi de yalnız u verebildiği için uzun yavru çıkamaz.",
     "Uu bitkide baskın U geni bulunduğundan bitki uzundur; ayrıca uzun boylu bezelye Uu da olabilir.",
     "Gövde uzunluğu gözle görülen bir özellik olduğu için fenotiptir; bu ifade doğrudur."],
coz="Uu bitkide baskın U geni bulunduğu için bitki uzundur (D). Kısa boylu bezelyeler uu'dur ve yalnız u geni aktarabilir; yavruları da kısa olur (Y). Gövde uzunluğu dışarıdan gözlenen bir özelliktir, yani fenotiptir (D). Uzun boylu bezelye UU ya da Uu olabilir; \"her\" uzun bezelyenin UU olduğu söylenemez (Y).")
# 17
CIZ["P15"]=agac(["Melez döl bir bitkinin gametlerinin hepsi aynı geni taşır.",
  "Ss × ss çaprazlamasında yavruların yarısı yeşil tohumlu olabilir.","Saf döl yeşil tohumlu bir bezelyenin genotipi ss'dir.",
  "Sarı tohumlu iki bezelyeden yeşil tohumlu yavru oluşamaz.","Ss genotipli bir bezelye sarı tohumludur.",
  "Fenotip, bir canlının gözlenebilen özelliğidir.","Genotip, bitkinin tohum renginin görünüşüdür."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P15",kurgu="KG8",
 k="Tohum firmasının işe alım sınavında adaylar ekrandaki ağaçta ilerliyor; ifadeye \"doğru\" diyen D, \"yanlış\" diyen Y okuna geçiyor. Firmanın bezelyelerinde sarı tohum geni (S), yeşil tohum genine (s) baskındır.\n\n**Sınavdan tam puan alan aday ağacın hangi çıkışına ulaşmıştır?**",
 s=["5",
 "4",
 "6",
 "3"],
 cel=[None,
 "Bu çıkışa ilk ifadeyi doğru sayıp ardından iki doğru ifadeyi (Ss × ss ve Ss genotipli bezelyeyle ilgili) yanlış değerlendiren öğrenci ulaşır.",
 "Yol doğru başlamıştır ama \"Fenotip gözlenebilen özelliktir.\" ifadesi yanlış sayılmıştır; bu ifade doğrudur.",
 "İlk ifade doğru sanılmış ve \"Ss × ss\" ifadesi yanlış sayılmıştır; melez bitkinin gametlerinin yarısı S, yarısı s taşır."],
 coz="İlk ifade yanlıştır: melez (Ss) bitkinin gametlerinin yarısı S, yarısı s taşır; Y oku izlenir. Sonraki ifade \"Saf döl yeşil tohumlu bezelyenin genotipi ss'dir.\" doğrudur; D oku izlenir. Ardından gelen \"Fenotip, bir canlının gözlenebilen özelliğidir.\" ifadesi de doğrudur ve öğrenci 5. çıkışa ulaşır. 6. çıkış en güçlü çeldiricidir; fenotip tanımını genotiple karıştıran öğrenci oraya gider.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 18
GEM["P16"]=("""One panel, top view of a light wooden tray on a laboratory bench. On the tray lie four opened green pea pods side by side, each pod split open along its seam so that all seeds inside are clearly visible. Every seed in every pod is round, smooth and the same bright YELLOW colour; pod 1 has 6 seeds, pod 2 has 7 seeds, pod 3 has 6 seeds, pod 4 has 5 seeds. There are absolutely no green seeds. Beside the tray: a small glass petri dish and a pair of tweezers. No people, no text, no numbers.""",[])
t(tip="varsayim",kalip="görselli",z="zor",g="P16",
k="Bir tohum ıslahı laboratuvarında sarı tohumlu bir bezelye ile yeşil tohumlu bir bezelye çaprazlanıyor. Çaprazlamadan elde edilen baklalar açılıp tepsiye diziliyor. Sarı tohum geni (S), yeşil tohum genine (s) baskındır.\n\n**Çaprazlamadaki sarı tohumlu ata melez döl olsaydı, tepsideki baklalarda nasıl bir sonuç beklenirdi?**",
s=["Tohumların yaklaşık yarısı sarı, yarısı yeşil olurdu.",
   "Tohumların hepsi yine sarı olurdu.",
   "Tohumların yaklaşık dörtte biri yeşil olurdu.",
   "Tohumların hepsi yeşil olurdu."],
cel=[None,"Tepsideki sonuç sarı atanın saf döl (SS) olmasıyla açıklanır; ata melez olsaydı yarısı s geni aktarırdı.",
     "Dörtte bir oranı iki melez atanın (Ss × Ss) çaprazlanmasında beklenir; burada atalardan biri yeşildir.",
     "Melez ata gametlerinin yarısına S geni verir; bu gametlerden oluşan tohumlar sarı olur."],
coz="Tepsideki dört baklada 24 tohumun hepsi sarıdır; bu, sarı atanın her yavruya S verdiğini, yani saf döl (SS) olduğunu güçlü biçimde destekler. Sarı ata melez (Ss) olsaydı Ss × ss çaprazlamasında yavruların yarısı Ss (sarı), yarısı ss (yeşil) olurdu. Dörtte bir seçeneği en güçlü çeldiricidir; bu oran iki melez ata için geçerlidir.")
# 19
GEM["P17"]=("""One panel, a cosy rabbit hutch with straw on the floor, side view. Two adult rabbits stand at the back: both have completely BLACK fur. In front of them four young rabbits (kits) sit in a row: the first, second and fourth kits have completely black fur, the third kit has completely WHITE fur with pink eyes. All rabbits are of the same breed and body shape; the kits are clearly smaller than the adults. No people, no text, no numbers.""",["Anne ve baba tavşanlar arkada, yavrular önde"])
t(tip="deney_yorumlama",kalip="görselli",z="kolay",g="P17",
k="Bir hayvan barınağında çalışan veteriner, aynı ana ve babadan doğan yavru tavşanların tüy renklerini gözlemliyor ve gözlemini kalıtım konusunu işleyen bir sınıfla paylaşıyor.\n\n**Veterinerin gözlemi, bezelye çaprazlamalarından elde edilen hangi sonucun başka canlılar için de geçerli olduğunu düşündürür?**",
s=["Atalarda görülmeyen bir özellik, atalardan gelen genler sayesinde yavrularda ortaya çıkabilir.",
   "Yavrular her zaman ana ve babasının özelliklerinin karışımı olan bir görünüşe sahip olur.",
   "Bir özelliğin yavrularda görülmesi için o özelliğin mutlaka atalarda da görülmesi gerekir.",
   "Kalıtım kuralları yalnız bitkilerde geçerlidir; hayvanlarda özellikler rastgele ortaya çıkar."],
cel=[None,"Yavrular gri gibi ara bir renk göstermemiştir; her yavru ya siyah ya beyazdır.",
     "Siyah ana ve babadan beyaz yavru doğmuştur; özellik atalarda görülmediği hâlde yavruda ortaya çıkmıştır.",
     "Tavşanlarda da özellikler atalardan gelen genlerle aktarılır; bezelyedekine benzer bir sonuç gözlenmiştir."],
coz="Görüntüde ana ve babanın ikisi de siyahtır ama dört yavrudan biri beyazdır. Bu durum, melez bezelyelerden çekinik özellikli yavruların oluşmasına benzer: beyaz tüy geni atalarda saklı (çekinik) olarak bulunmuş ve yavruya iki atadan da geçmiştir. Karakterlerin aktarımı tavşan gibi başka canlılarda da benzer biçimde gerçekleşir; C seçeneği bu gözlemle doğrudan çelişir.")
# 20
CIZ["P18"]=punnett(["U","u"],["u","u"],[["Uu","uu"],["Uu","uu"]],ust_et="Uu atanın gametleri",sol_et="uu atanın gametleri")
t(tip="oran_hesabi",kalip="görselli",z="kolay",g="P18",
k="Bir fidancı, uzun boylu melez bir bezelye ile kısa boylu bir bezelyeyi çaprazlıyor ve elde ettiği 240 tohumu ekiyor. Çaprazlamanın tablosunu fide serasının girişine asıyor. Uzun boy geni (U), kısa boy genine (u) baskındır.\n\n**Seradaki tabloya göre yetişecek 240 bitkiden yaklaşık kaç tanesinin kısa boylu olması beklenir?**",
s=["120","60","180","240"],
cel=[None,"Bu sayı 1/4 oranına karşılık gelir; tablodaki dört hücreden ikisi uu'dur.",
     "180, 3/4 oranıdır; Uu × Uu çaprazlamasında uzun boylu yavrular için beklenen sayıdır.",
     "Atalardan biri U geni taşıdığı için yavruların bir kısmı uzun boylu olur."],
coz="Tabloda Uu atanın gametleri U ve u, uu atanınkiler u ve u'dur. Dört hücrenin ikisi Uu (uzun), ikisi uu (kısa) olduğundan yavruların yarısının kısa boylu olması beklenir. 240 tohumun yarısı 120'dir. 60 seçeneği, tablodaki oranı 1/4 sanan öğrencinin hatasıdır.")
# 21
GEM["P19"]=("""One panel, a school greenhouse bench seen from the front. Four identical young pea plants grow in four identical terracotta pots placed in a row. Plant 1 and plant 3 carry PURPLE flowers; plant 2 and plant 4 carry WHITE flowers. All four plants have the same height and leaf shape; the flower colours are clearly distinguishable. A small watering can stands at the end of the bench. No people, no text, no numbers.""",["1","2","3","4"])
t(tip="neden_sonuc",kalip="görselli",z="orta",g="P19",
k="Duru, çiçek rengi bakımından melez iki bezelyeyi çaprazlıyor ve bu çaprazlamadan aldığı dört tohumu okul serasında saksılara ekiyor ve bitkiler çiçek açınca saksıların fotoğrafını çekiyor. Mor çiçek geni (M), beyaz çiçek genine (m) baskındır.\n\n**Fotoğraftaki sonucun beklenen 3 mor : 1 beyaz oranından farklı çıkmasının nedeni aşağıdakilerden hangisidir?**",
s=["Çaprazlama tablosundaki oranlar olasılık bildirir; az sayıda yavruda beklenenden farklı sonuçlar çıkabilir.",
   "Duru'nun çaprazladığı bitkilerden biri melez değil, saf döl beyaz çiçeklidir.",
   "Melez bitkilerde beyaz çiçek geni mor çiçek genine baskın hâle gelmiştir.",
   "Serada sıcaklık değiştiği için bazı bitkilerin çiçek rengi beyaza dönmüştür."],
cel=[None,"Atalar melez döl olarak verilmiştir; ayrıca dört yavruluk bir sonuç atanın genotipini değiştiremez.",
     "Baskınlık ilişkisi bitkiden bitkiye değişmez; M geni her zaman m'ye baskındır.",
     "Çaprazlama sonuçlarındaki sapma, az sayıda tohum kullanılmasından kaynaklanır; seradaki koşullar bu sorunun konusu değildir."],
coz="Fotoğrafta dört saksıdan ikisinde (2 ve 4) beyaz çiçek vardır. Mm × Mm çaprazlamasında her yavrunun beyaz çiçekli olma olasılığı 1/4'tür; 3:1 oranı çok sayıda yavrudan beklenen bir ortalamadır. Duru'nun saksılarında yalnız dört yavru vardır; bu kadar az yavruda iki beyaz çiçekli bitki çıkması olasıdır. Tohum sayısı artırılırsa sonuçların 3:1 oranına yaklaşması beklenir. B seçeneği çekicidir ama soruda atalar melez olarak verilmiştir.")
# 22
CIZ["P20"]=kartlar([("Batu'nun çözümü",["1. adım: Atalar  Ss × Ss","2. adım: Gametler  S, s ve S, s","3. adım: Yavrular  SS, Ss, Ss, ss","4. adım: Yeşil olma olasılığı  2/4"])],w=5.2,h=2.5,gen=(4.6,2.3),fs=9.5)
t(tip="hata_bulma",kalip="görselli",z="zor",g="P20",
k="Batu, tohum rengi bakımından melez iki bezelyenin çaprazlamasında yeşil tohumlu yavru oluşma olasılığını hesaplıyor ve çözümünü kâğıda yazıyor. Sarı tohum geni (S), yeşil tohum genine (s) baskındır.\n\n**Batu'nun kâğıdındaki çözümde hata hangi adımdadır ve doğrusu ne olmalıdır?**",
s=["4. adımda; yeşil olma olasılığı 1/4 olmalıdır.","2. adımda; her atanın gameti Ss olmalıdır.",
   "3. adımda; yavrular SS, SS, ss, ss olmalıdır.","4. adımda; yeşil olma olasılığı 3/4 olmalıdır."],
cel=[None,"Gametlere genlerden yalnız biri geçer; S ve s gametleri doğru yazılmıştır.",
     "S ve s gametlerinin birleşmesiyle Ss oluşur; 3. adımdaki dört genotip doğrudur.",
     "Hata 4. adımdadır ama 3/4 sarı tohumlu yavruların olasılığıdır."],
coz="Batu'nun ilk üç adımı doğrudur: melez iki atanın gametleri S ve s'dir; birleşmeden SS, Ss, Ss ve ss oluşur. Yeşil tohum yalnız ss genotipinde görülür ve bu dört olasılıktan biridir; olasılık 1/4'tür. Batu, s geni taşıyan Ss yavrularından birini de yeşil saymış ya da ss'i iki kez saymıştır. D seçeneği adımı doğru bulup sarı tohumların olasılığını yazmıştır.")
# 23
t(tip="varsayim",kalip="bağlam",z="orta",
k="Bir belgeselde Mendel'in mor çiçekli ve beyaz çiçekli saf döl bezelyeleri çaprazladığı, birinci kuşakta bütün bitkilerin mor çiçekli olduğu anlatılıyor. Belgeseli izleyen Mira, bezelyede beyaz çiçek rengi mora baskın olsaydı sonucun ne olacağını merak ediyor.\n\n**Mira'nın düşündüğü durumda aynı çaprazlamanın birinci kuşağında nasıl bir sonuç beklenirdi?**",
s=["Bütün bitkiler beyaz çiçekli olurdu.","Bütün bitkiler yine mor çiçekli olurdu.",
   "Bitkilerin yarısı mor, yarısı beyaz çiçekli olurdu.","Bitkilerin çiçekleri mor ile beyaz arası bir renkte olurdu."],
cel=[None,"Bütün yavrular melez döldür; melezde hangi özellik baskınsa o görülür. Varsayımda baskın olan beyazdır.",
     "Saf döl atalardan oluşan yavruların hepsi aynı genotiptedir (melez); yarı yarıya ayrılma beklenmez.",
     "Bezelye çaprazlamalarında melez bireyde baskın özellik tam olarak görülür; ara renk oluşmaz."],
coz="Saf döl mor ve saf döl beyaz atalardan oluşan bütün yavrular bir geni mordan, bir geni beyazdan alır; yani hepsi melez döldür. Melez bireyde baskın olan özellik görülür. Varsayımda baskın renk beyaz olduğundan birinci kuşaktaki bütün bitkiler beyaz çiçekli olurdu. Yarı yarıya seçeneği, saf döl atalarla melez × çekinik çaprazlamasını karıştıran öğrencinin tuzağıdır.")
# 24
CIZ["P21"]=tablo(["Bitki","Tohum rengi","Genotip"],[["K","Sarı","SS"],["L","Sarı","Ss"],["M","Yeşil","ss"],["N","Sarı","SS"]],gen=(3.8,2.0))
t(tip="karar",kalip="tablolu",z="orta",g="P21",
k="Bir tohum firması, satışa sunacağı tohumların hepsinin sarı ve saf döl olmasını istiyor. Firmanın serasındaki dört bitkinin genotipleri daha önceki çaprazlamalarla belirlenip tabloya yazılmıştır.\n\n**Firmanın isteğini karşılamak için tablodaki bitkilerden hangi ikisini çaprazlaması gerekir?**",
s=["K ve N","K ve L","K ve M","L ve N"],
cel=[None,"Yavruların hepsi sarı olur ama yarısı Ss genotiplidir; tohumların hepsi saf döl olmaz.",
     "Yavruların hepsi sarı olur ama hepsi Ss, yani melez döl olur.",
     "L'nin gametlerinin yarısı s taşıdığı için yavruların yarısı melez döl olur."],
coz="Bütün yavruların SS olması için iki atanın da her yavruya S geni vermesi gerekir; bu da ancak iki atanın da SS olmasıyla mümkündür. Tabloda SS genotipli bitkiler K ve N'dir. K × L ve K × M çaprazlamalarında da bütün tohumlar sarı olur; ancak bu tohumların bir kısmı ya da hepsi Ss olacağı için firmanın saf döl şartı karşılanmaz.")
# 25

CIZ["P73"]=punnett(["?","?"],["?","?"],[["DD","?"],["?","dd"]],ust_et="1. atanın gametleri",sol_et="2. atanın gametleri")
t(tip="dy_dizi",kalip="görselli",z="zor",g="P73",kurgu="KG6",islev="Öğrenci tabloda silinmeden kalan iki genotipi ve yerlerini yalnız görselden alır.",
k="Kütüphanedeki eski bir genetik kitabının sayfası ıslanmış, tohum şekliyle ilgili bir çaprazlama tablosunun bazı bölümleri silinmiştir. Alp, geriye kalan iki kutudan yararlanarak silinen yerleri tamamlamaya çalışıyor. Düz tohum geni (D), buruşuk tohum genine (d) baskındır.\n\n**Alp'in ataların genotipleri ve silinen iki kutu için ulaşması gereken sonuç hangisidir?**",
s=["Atalar Dd ve Dd; silinen kutular Dd ve Dd","Atalar DD ve dd; silinen kutular Dd ve Dd","Atalar Dd ve dd; silinen kutular Dd ve dd","Atalar DD ve Dd; silinen kutular DD ve Dd"],
cel=[None,"DD ve dd atalardan yalnız Dd yavrular oluşur; tabloda görülen DD ve dd kutuları bu atalardan çıkamaz.",
     "dd atası hiçbir yavruya D veremez; bu durumda tablodaki DD kutusu oluşamazdı.",
     "DD atası her yavruya D verir; bu durumda tablodaki dd kutusu oluşamazdı."],
coz="DD yavru iki atadan da D, dd yavru iki atadan da d almıştır. Buna göre iki ata da hem D hem d taşıyan gamet oluşturur; ikisi de Dd'dir. DD kutusu D gametlerinin, dd kutusu d gametlerinin kesiştiği yerdedir. Silinen iki kutuda ise birinden D, diğerinden d gelir; ikisi de Dd olur. B seçeneği Dd kutularını doğru bulup görünen kutuları hesaba katmayan öğrencinin sonucudur.")
# 26
GEM["P23"]=("""One panel: a monastery vegetable garden in the 19th century, side view, with several rows of garden pea plants climbing on simple wooden stakes. The pea plants clearly show contrasting forms: in the left row very TALL plants and in the next row SHORT plants; some plants have PURPLE flowers and others WHITE flowers; on some plants hang GREEN pods and on others YELLOW pods. In the foreground, a monk in a simple dark robe kneels and opens a pea pod, with a small basket of round peas beside him. Calm, realistic proportions. No text, no numbers.""",[])
t(tip="olumsuz_kok",kalip="görselli",z="kolay",g="P23",
k="Bir bilim tarihi kitabında Mendel'in kalıtım deneylerini yaptığı manastır bahçesinin bir çizimi yer alıyor. Kitapta Mendel'in bu çalışmalarda bezelyeyi seçmesinin nedenleri de anlatılıyor.\n\n**Manastır bahçesinin çizimi ve bezelye bitkisinin özellikleri düşünüldüğünde aşağıdakilerden hangisi bezelyenin tercih edilme nedenlerinden biri <u>değildir</u>?**",
s=["Bütün bezelye bitkilerinin aynı özellikleri göstermesi",
   "Özelliklerinin kolayca ayırt edilebilen belirgin farklar göstermesi",
   "Kısa sürede çok sayıda tohum vermesi",
   "Tozlaşmasının istenen bitkiler arasında kolayca denetlenebilmesi"],
cel=[None,"Çizimde uzun-kısa, mor-beyaz ve yeşil-sarı gibi açıkça ayırt edilen özellikler görülmektedir; bu bir tercih nedenidir.",
     "Bezelye kısa sürede yetişip çok sayıda tohum verir; bu da çok sayıda yavruyla oran bulmayı kolaylaştırır.",
     "Bezelye çiçeği genellikle kendi kendini tozlaştırır ve yapay tozlaşma kolaydır; bu da bir tercih nedenidir."],
coz="Çizimde bezelyelerin uzun ya da kısa gövdeli, mor ya da beyaz çiçekli, yeşil ya da sarı baklalı olduğu görülmektedir; yani bitkiler aynı özellikleri göstermez. Mendel tam da bu belirgin farklılıklar sayesinde özelliklerin aktarımını izleyebilmiştir. Kısa sürede çok tohum vermesi ve tozlaşmanın denetlenebilmesi de diğer nedenlerdir. Bütün bitkiler aynı olsaydı kalıtım izlenemezdi.")
# 27

def _karsilikli():
    def fn(ax):
        ax.set_xlim(-.3,10.6); ax.set_ylim(-.6,4.4); ax.set_aspect("equal"); ax.axis("off")
        for x,b in ((1.6,"Polen veren"),(4.1,"Polen alan"),(8.2,"Yavrular")): ax.text(x,4.0,b,ha="center",fontsize=9.5,weight="bold")
        for y,(e,a,b) in zip((2.7,.7),(("1.","mor","beyaz"),("2.","beyaz","mor"))):
            ax.text(.1,y,e,ha="center",va="center",fontsize=11,weight="bold")
            cicek(ax,1.6,y,.6,a); cicek(ax,4.1,y,.6,b)
            _ok(ax,(2.35,y),(3.35,y)); _ok(ax,(4.95,y),(6.0,y))
            for i in range(5): cicek(ax,6.5+i*.85,y,.42,"mor")
    return (fn,(6,2.8))
CIZ["P71"]=_karsilikli()
t(tip="hipotez_sinama",kalip="görselli",z="orta",g="P71",kurgu="KG10",islev="Öğrenci hangi bitkinin polen verdiğini ve yavruların rengini yalnız görselden alır.",
k="Bir botanik öğrencisi \"Yavruların çiçek rengini yalnız polen veren bitki belirler.\" hipotezini sınamak istiyor. Saf döl mor ve saf döl beyaz çiçekli bezelyeleri iki denemede çaprazlıyor; ikinci denemede polen veren bitki ile polen alan bitkinin yerini değiştiriyor.\n\n**Denemelerin çizimle gösterilen sonuçları hipotez hakkında ne söyler?**",
s=["2. deneme çürütür; polen beyaz çiçekten geldiği hâlde yavrular mordur.",
   "1. deneme çürütür; polen mor çiçekten geldiği hâlde yavrular mordur.",
   "İki deneme de destekler; yavruların rengi polen veren bitkiyle aynıdır.",
   "Denemeler bilgi vermez; iki denemede kullanılan bitki renkleri aynıdır."],
cel=[None,"1. denemede polen mor çiçekten gelmiş ve yavrular mor olmuştur; bu sonuç hipotezin öngörüsüyle uyumludur.",
     "2. denemede polen veren bitki beyaz, yavrular ise mordur; iki renk aynı değildir.",
     "Aynı renkler kullanılsa da polen veren bitki değiştirilmiştir; hipotezi sınayan da bu değişikliktir."],
coz="Hipotez doğru olsaydı 2. denemede polen beyaz çiçekten geldiği için yavruların beyaz olması gerekirdi. Çizimde iki denemenin yavruları da mordur; 2. deneme hipotezi çürütür. Yavru, polenden de yumurtadan da birer gen alır ve iki denemede de Mm genotipli olur. Baskın mor özellik, genin hangi atadan geldiğine bağlı olmadan görülür. 1. deneme tek başına yapılsaydı hipotez yanlış olduğu hâlde desteklenmiş görünürdü.")
# 28
CIZ["P25"]=punnett(["Y","y"],["Y","y"],[["YY","Yy"],["Yy","yy"]],ust_et="Atalardan birinin gametleri",sol_et="Diğer atanın gametleri")
t(tip="gorus_degerlendirme",kalip="görselli",z="orta",g="P25",
k="Bakla rengi bakımından yeşil bakla geni (Y), sarı bakla genine (y) baskındır. Fen kulübündeki üç öğrenci, panoya asılan çaprazlama tablosunu yorumluyor.\nİpek: \"Yavruların dörtte üçü yeşil baklalı olur.\"\nÇınar: \"Yeşil baklalı yavruların hepsi melez döldür.\"\nMelis: \"Yavruların yarısı atalar gibi melez döldür.\"\n\n**Panodaki tabloya göre hangi öğrencilerin yorumu doğrudur?**",
s=["İpek ve Melis","Yalnız İpek","İpek ve Çınar","Çınar ve Melis"],
cel=[None,"Melis'in yorumu da doğrudur; dört hücrenin ikisi Yy'dir.",
     "Yeşil baklalı yavrulardan biri YY, ikisi Yy'dir; hepsinin melez olduğu söylenemez.",
     "Çınar'ın yorumu yanlıştır; yeşil baklalı yavruların üçte biri YY genotiplidir."],
coz="Tabloda YY, Yy, Yy ve yy hücreleri vardır. YY ve Yy'ler yeşil baklalı olduğundan yavruların 3/4'ü yeşil baklalıdır (İpek doğru). Yy hücreleri dörtte iki, yani yarıdır ve atalar da Yy'dir (Melis doğru). Yeşil baklalıların içinde YY genotipli saf döl bir yavru da bulunduğundan Çınar'ın yorumu yanlıştır.")
# 29
GEM["P26"]=("""Four panels side by side, each showing one potted garden pea plant of the same size and shape, side view, with several hanging pea pods clearly visible. Panel 1: all pods are bright GREEN. Panel 2: all pods are clearly YELLOW. Panel 3: all pods are bright GREEN. Panel 4: all pods are clearly YELLOW. Flowers, leaves, pots and plant heights are identical in all panels so that only pod colour differs. No text, no numbers, no arrows.""",["1 (saf döl)","2 (saf döl)","3 (melez döl)","4 (saf döl)"])
t(tip="deney_tasarimi",kalip="görselli",z="kolay",g="P26",
k="Kerem, bezelyede yeşil bakla rengi ile sarı bakla renginden hangisinin baskın olduğunu bulmak istiyor. Okul serasında genotipleri bilinen dört bitki bulunuyor; bitkilerin saf döl ya da melez döl olduğu saksılarına yazılmış.\n\n**Kerem'in amacına ulaşmak için saksılardaki bitkilerden hangi ikisini çaprazlaması en uygundur?**",
s=["1 ve 2","1 ve 3","2 ve 4","3 ve 4"],
cel=[None,"İki bitkinin baklası da yeşildir; yavruların sarı mı yeşil mi olacağına bakarak hangi rengin baskın olduğu anlaşılamaz.",
     "İki bitki de saf döl sarı baklalıdır; yavruların hepsi sarı olur ve karşılaştırma yapılamaz.",
     "3. bitki melez olduğundan yavrular iki renkte çıkar; hangi rengin baskın olduğu bu çaprazlamadan kesin çıkarılamaz."],
coz="Baskın özelliği bulmanın en açık yolu, iki farklı özelliği gösteren saf döl atayı çaprazlamaktır; yavruların hepsi melez olur ve melezlerde görülen renk baskın renktir. Saksılarda saf döl yeşil baklalı bitki 1, saf döl sarı baklalı bitki 2 ve 4'tür. 1 ile 2 çaprazlanırsa yavruların bakla rengi doğrudan baskın özelliği gösterir. 3 ve 4 çaprazlamasında yavrular hem yeşil hem sarı olabileceğinden sonuç kesin değildir.")
# 30
t(tip="onculu",kalip="bağlam",z="kolay",kurgu="KG2",
k="Bir tohum kooperatifi, melez iki sarı tohumlu bezelyeyi (Ss × Ss) çaprazlayarak geçen yıl 200, bu yıl aynı çaprazlamayla 1000 tohum elde ediyor. Kooperatifin defterinde iki yıl için şu başlıklar yer alıyor:\n\nI. Yeşil tohumların yaklaşık sayısı\nII. Tek bir tohumun yeşil olma olasılığı\nIII. Tohumlarda beklenen genotip çeşidi sayısı\n\n**Tohum sayısının artmasıyla defterdeki başlıklardan hangilerinin değişmesi beklenir?**",
s=ONC,sira=True,dogru="Yalnız I",
cel=[None,"Bir tohumun yeşil olma olasılığı ataların genotipine bağlıdır; kaç tohum elde edilirse edilsin 1/4'tür.",
     "Genotip çeşitleri iki yılda da SS, Ss ve ss'dir; tohum sayısının artması yeni bir çeşit oluşturmaz.",
     "II ve III ataların genotipine bağlı olduğu için aynı kalır; değişmesi beklenen, yeşil tohumların sayısıdır."],
coz="İki yılda da ataların genotipi Ss × Ss'dir. Bu yüzden her tohumun yeşil olma olasılığı 1/4, beklenen genotip çeşitleri de SS, Ss ve ss olarak kalır. Yeşil tohum sayısı ise toplamın dörtte biri olduğu için yaklaşık 50'den 250'ye çıkar. Sayı ile olasılık karıştırılırsa II de değişecekmiş gibi görünür.")
# 31
CIZ["P27"]=tablo(["Karakter","Baskın özellik (sayı)","Çekinik özellik (sayı)"],[["Tohum şekli","Düz (5474)","Buruşuk (1850)"],["Tohum rengi","Sarı (6022)","Yeşil (2001)"],["Çiçek rengi","Mor (705)","Beyaz (224)"],["Gövde uzunluğu","Uzun (787)","Kısa (277)"]],gen=(5.6,2.1))
t(tip="veri_yorumlama",kalip="tablolu",z="zor",g="P27",
k="Bilim tarihi dersinde öğretmen, Mendel'in saf döl atalardan başlayan çaprazlamalarında 2. kuşakta saydığı bitki ve tohum sayılarını tabloyla gösteriyor.\n\n**Mendel'in sayımlarından oluşan tabloya göre aşağıdaki yargılardan hangisine ulaşılabilir?**",
s=["Dört karakterde de baskın özellikli bireyler, çekinik özellikli bireylerin yaklaşık üç katıdır.",
   "Sayılan birey sayısı arttıkça çekinik özellikli bireylerin oranı da düzenli olarak artmıştır.",
   "Çiçek rengi karakterinde baskınlık, tohum rengi karakterine göre daha zayıftır.",
   "Dört karakterde de 2. kuşaktaki bireylerin yaklaşık yarısı çekinik özelliktedir."],
cel=[None,"Tohum rengi en çok sayılan karakterdir ama çekinik oranı yine yaklaşık dörtte birdir; oran sayıya göre artmamıştır.",
     "Çiçek renginde de oran yaklaşık 3:1'dir (705/224 ≈ 3,1); daha az birey sayılması baskınlığın zayıf olduğunu göstermez.",
     "Çekinik bireyler yarı değil, yaklaşık dörtte birdir; örneğin 1850, 7324'ün dörtte birine yakındır."],
coz="Tablodaki her satırda baskın sayıyı çekinik sayıya bölmek yeterlidir: 5474/1850 ≈ 3,0; 6022/2001 ≈ 3,0; 705/224 ≈ 3,1; 787/277 ≈ 2,8. Yani dört karakterde de 2. kuşakta yaklaşık 3 baskın : 1 çekinik oranı görülür. Bu tutarlılık, karakterlerin aynı kalıtım kuralına göre aktarıldığını gösterir. C seçeneği az sayıda bitki sayılan satırı farklı yorumlayan öğrencinin tuzağıdır.")
# 32
def _iki_tablo():
    p1,_=punnett(["S","s"],["S","s"],[["SS","Ss"],["Ss","ss"]],baslik="1. çaprazlama: Ss × Ss")
    p2,_=punnett(["S","s"],["s","s"],[["Ss","ss"],["Ss","ss"]],baslik="2. çaprazlama: Ss × ss")
    def f(ax):
        fig=ax.figure; ax.remove(); a1=fig.add_subplot(1,2,1); a2=fig.add_subplot(1,2,2); p1(a1); p2(a2)
    return (f,(5.8,2.9))
CIZ["P28"]=_iki_tablo()
t(tip="karsilastirma",kalip="görselli",z="zor",g="P28",
k="Bir ders kitabında tohum rengi bakımından iki çaprazlamanın tabloları yan yana verilmiştir. Sarı tohum geni (S), yeşil tohum genine (s) baskındır.\n\n**Yan yana verilen tablolara göre iki çaprazlama için aşağıdakilerden hangisi ortaktır?**",
s=["Sarı tohumlu yavruların içinde melez döl bireyler bulunur.",
   "Yeşil tohumlu yavru oluşma olasılığı aynıdır.",
   "Sarı tohumlu yavruların bir kısmı saf döldür.",
   "Yavrularda iki farklı genotip oluşur."],
cel=[None,"1. çaprazlamada yeşil olasılığı 1/4, 2. çaprazlamada 1/2'dir.",
     "2. çaprazlamada SS genotipli yavru yoktur; sarı yavruların hepsi Ss'dir.",
     "1. çaprazlamada SS, Ss ve ss olmak üzere üç genotip oluşur."],
coz="1. tabloda sarı yavrular SS ve Ss, 2. tabloda yalnız Ss'dir; iki çaprazlamada da sarı yavruların arasında melez döl (Ss) bireyler vardır. Yeşil olasılıkları farklıdır (1/4 ve 1/2). Saf döl sarı (SS) yavru yalnız 1. çaprazlamada, üç farklı genotip de yalnız 1. çaprazlamada görülür. B seçeneği, iki tabloda da ss hücresi bulunmasını eşit olasılık sanan öğrencinin seçimidir.")
# 33
GEM["P29"]=("""One panel, close-up top view of a single long green garden pea pod lying on a white plate, split open along its seam so that all seeds inside are visible in one row. Inside there are exactly 8 round smooth peas: from left to right the colours are yellow, yellow, green, yellow, yellow, yellow, green, yellow. The yellow and green colours must be clearly different. Nothing else on the plate. No people, no text, no numbers.""",[])
t(tip="neden_sonuc",kalip="görselli",z="zor",g="P29",
k="Pazardan aldığı bezelyeleri ayıklayan Sude, bir baklanın içinden hem sarı hem yeşil tohumlar çıktığını fark ediyor. Baklanın tek bir ana bitkiye ait olduğunu bilen Sude, bu durumun nedenini merak ediyor.\n\n**Baklanın içindeki tohumların farklı renklerde olmasının nedeni aşağıdakilerden hangisidir?**",
s=["Her tohumun ayrı bir polen ile ayrı bir yumurtanın birleşmesinden oluşması ve gametlerin farklı genler taşıyabilmesi",
   "Baklanın bir kısmının güneş alıp bir kısmının gölgede kalması nedeniyle tohumların farklı olgunlaşması",
   "Aynı baklanın tohumlarının tek bir döllenmeyle oluşup daha sonra genlerini değiştirmesi",
   "Ana bitkinin baklasındaki tohumların yarısına sarı, yarısına yeşil renk genini dağıtması"],
cel=[None,"Tohum rengi bu bezelyelerde atalardan gelen genlerle belirlenir; baklanın güneş alması tohumun genotipini değiştirmez.",
     "Baklanın içindeki her tohum ayrı bir döllenmeyle oluşur; genler sonradan değişmez.",
     "Ana bitki her tohuma bir gen verir, diğer gen polenden gelir; ayrıca sekiz tohumdan altısı sarıdır, yarı yarıya bir dağılım yoktur."],
coz="Bir baklanın içindeki her tohum, ayrı bir polenin ayrı bir yumurtayı döllemesiyle oluşur. Ana bitki melezse yumurtalarının bir kısmı S, bir kısmı s taşır; polenler de farklı genler taşıyabilir. Bu nedenle aynı baklada sarı (SS ya da Ss) ve yeşil (ss) tohumlar bir arada bulunabilir. Baklada sekiz tohumdan ikisinin yeşil olması da melez ataların 3:1 oranıyla uyumludur.")
# 34
t(tip="hata_bulma",kalip="bağlam",z="kolay",
k="Ece, \"İnsanda cinsiyet nasıl belirlenir?\" başlıklı sunumu için dört slayt hazırlıyor.\n1. slayt: Kadınlarda eşey kromozomları XX, erkeklerde XY'dir.\n2. slayt: Annenin yumurtaları X ya da Y kromozomu taşıyabilir.\n3. slayt: Babanın spermlerinin bir kısmı X, bir kısmı Y kromozomu taşır.\n4. slayt: Bebeğin cinsiyetini babadan gelen eşey kromozomu belirler.\n\n**Ece'nin sunumundaki bilimsel hata hangi slayttadır?**",
s=["2. slayt","1. slayt","3. slayt","4. slayt"],
cel=[None,"Kadınların eşey kromozomları XX, erkeklerinki XY'dir; bu slayt doğrudur.",
     "Erkekte X ve Y bulunduğu için spermlerin yaklaşık yarısı X, yarısı Y taşır; bu slayt doğrudur.",
     "Yumurta her zaman X taşıdığından cinsiyeti spermin taşıdığı kromozom belirler; bu slayt doğrudur."],
coz="Annenin eşey kromozomları XX olduğundan oluşturduğu bütün yumurtalar X kromozomu taşır; Y kromozomu taşıyan yumurta oluşmaz. Bu nedenle 2. slayttaki bilgi yanlıştır. Babada X ve Y bulunduğu için spermler X ya da Y taşır ve bebeğin cinsiyetini babadan gelen kromozom belirler. 4. slayt, 2. slayttaki hatayı fark etmeyen öğrenciye yanlış gibi görünebilir ama doğrudur.")
# 35
t(tip="karar",kalip="bağlam",z="orta",kurgu="KG13",
k="Bir belediyenin park ekibi, aynı tarhta en az 120 mor ve en az 120 beyaz çiçekli bezelye yetiştirmek istiyor. Ekibin elinde melez döl mor (Mm) ve beyaz (mm) bitkiler var. Tarhta yer az olduğu için ekilecek tohum sayısının olabildiğince küçük tutulması gerekiyor.\n\n**Beklenen oranlar düşünüldüğünde ekibin isteğini en az tohumla karşılayan plan hangisidir?**",
s=["Mm × mm çaprazlamasından 240 tohum","Mm × Mm çaprazlamasından 240 tohum","Mm × Mm çaprazlamasından 480 tohum","mm × mm çaprazlamasından 240 tohum"],
cel=[None,"Bu çaprazlamada beyaz çiçekli olasılığı 1/4'tür; 240 tohumdan yaklaşık 60 beyaz çıkar ve istenen sayıya ulaşılamaz.",
     "480 tohumun yaklaşık 120'si beyaz, 360'ı mor olur; istek karşılanır ama gerekenin iki katı tohum ekilir.",
     "İki beyaz bitkinin bütün yavruları mm olur; tarhta mor çiçekli bitki yetişmez."],
coz="Mm × mm çaprazlamasında yavruların yaklaşık yarısı mor, yarısı beyazdır; 240 tohumdan 120 mor ve 120 beyaz beklenir. Mm × Mm çaprazlamasında beyazlar dörtte bir olduğundan 120 beyaz için 480 tohum gerekir. mm × mm çaprazlamasından ise hiç mor çıkmaz. İsteği en az tohumla karşılayan plan Mm × mm'dir. C seçeneği de yeterli sayıyı verir ama \"en az\" koşuluna uymaz.")
# 36
CIZ["P30"]=tablo(["Çaprazlama","Sarı yavru","Yeşil yavru"],[["X × yeşil","96","0"],["Y × yeşil","51","49"],["Z × yeşil","88","0"],["W × yeşil","47","53"]],gen=(4.2,2.0))
t(tip="deney_yorumlama",kalip="tablolu",z="zor",g="P30",
k="Bir ziraat fakültesi öğrencisi, sarı tohumlu X, Y, Z ve W bitkilerinin her birini yeşil tohumlu bir bezelyeyle çaprazlıyor ve yavruları sayıyor. Sarı tohum yeşile baskındır.\n\n**Tablodaki sonuçlara göre sarı tohumlu bitkilerden hangileri melez döldür?**",
s=["Y ve W","X ve Z","Yalnız Y","X, Y, Z ve W"],
cel=[None,"X ve Z'nin yavrularının hepsi sarıdır; bu bitkiler her yavruya baskın gen vermiştir, yani saf döldür.",
     "W'nin yavrularının da yaklaşık yarısı yeşildir; W de melez döldür.",
     "Dört bitki de sarıdır ama yavru sonuçları farklıdır; sarı görünüş melez olmayı tek başına göstermez."],
coz="Yeşil tohumlu bezelye yalnız çekinik gen aktarır. Bu bitkiyle çaprazlanan sarı bitki melezse gametlerinin yarısı çekinik gen taşır ve yavruların yaklaşık yarısı yeşil olur. Tabloda Y'nin (51 sarı : 49 yeşil) ve W'nin (47 sarı : 53 yeşil) sonuçları bu duruma uyar. X ile Z hiç yeşil yavru vermediği için saf döldür; D seçeneği sarı görünüşün genotipi belirlediğini sanan öğrencinin seçimidir.")
# 37
def _kutu_model():
    def f(ax):
        for k,(ad,kartlar_) in enumerate((("1. kutu",["X"]*8),("2. kutu",["X"]*4+["Y"]*4))):
            x0=k*4.4
            ax.add_patch(mp.Rectangle((x0,0),3.6,2.4,fc="#fff3e0",ec="#e65100",lw=1.5))
            for i,c in enumerate(kartlar_):
                r,cc=divmod(i,4); ax.add_patch(mp.FancyBboxPatch((x0+.3+cc*.8,.35+r*1.0),.55,.75,boxstyle="round,pad=.02,rounding_size=.08",fc="white",ec="#555",lw=1))
                ax.text(x0+.575+cc*.8,.725+r*1.0,c,ha="center",va="center",fontsize=11,weight="bold",color="#6a1b9a" if c=="X" else "#00897b")
            ax.text(x0+1.8,-.2,ad,ha="center",va="top",fontsize=10,weight="bold")
        ax.set_xlim(-.2,8.2); ax.set_ylim(-.7,2.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5,2.1))
CIZ["P31"]=_kutu_model()
t(tip="model_benzetme",kalip="görselli",z="orta",g="P31",
k="Azra, insanda cinsiyetin belirlenmesini modellemek için iki kutuya üzerinde X ya da Y yazan kartlar koyuyor. Her denemede iki kutudan rastgele birer kart çekip bir \"bebek\" oluşturuyor ve kartları kutularına geri atıyor.\n\n**Azra'nın kutularıyla kurduğu model için aşağıdakilerden hangisi doğrudur?**",
s=["2. kutu babanın spermlerini temsil eder; modelde her denemede erkek bebek oluşma olasılığı 1/2'dir.",
   "1. kutu babanın spermlerini temsil eder; modelde her denemede kız bebek oluşma olasılığı 1/2'dir.",
   "2. kutu annenin yumurtalarını temsil eder; modelde erkek bebek oluşma olasılığı 1/4'tür.",
   "İki kutu da babayı temsil eder; modelde çekilen Y kartı sayısı her zaman X kartı sayısına eşittir."],
cel=[None,"Yalnız X kartı bulunan kutu, hep X taşıyan yumurtaları temsil eder; baba hem X hem Y taşıyan gametler oluşturur.",
     "Annenin yumurtaları Y taşımaz; Y kartı bulunan kutu anneyi temsil edemez. Erkek olasılığı da 1/2'dir.",
     "Bebek her ebeveynden bir gamet alır; iki kutunun ayrı ebeveynleri temsil etmesi gerekir. Rastgele çekilişte sayılar her zaman eşit çıkmaz."],
coz="1. kutuda yalnız X kartları vardır; bu kutu bütün yumurtaları X taşıyan anneyi temsil eder. 2. kutuda yarı yarıya X ve Y kartları vardır; bu kutu babanın spermlerini temsil eder. Bebeğin erkek (XY) olması için 2. kutudan Y çekilmesi gerekir ve bu olasılık 4/8 = 1/2'dir. D seçeneğindeki \"her zaman eşit\" ifadesi, olasılığı kesin sonuç sanan yanılgıdır.")
# 38
GEM["P32"]=("""One panel, side view of a sunny school greenhouse shelf. Six identical terracotta pots stand in a row; each contains one TALL garden pea plant climbing a thin bamboo stick, all six plants are clearly tall and of equal height (about the height of the sticks). Next to the row, on the left, one separate pot holds a clearly SHORT pea plant, about one third the height of the others, set slightly apart as the parent plant. No people, no text, no numbers, no arrows.""",["Kısa boylu ata","Altı yavru"])
t(tip="hipotez_sinama",kalip="görselli",z="zor",g="P32",
k="Yiğit, uzun boylu bir bezelyenin saf döl olup olmadığını anlamak için bu bitkiyi kısa boylu bir bezelyeyle çaprazlıyor. Elde ettiği tohumlardan bir kısmını ekiyor ve yetişen yavruları görünce \"Bitkim kesinlikle saf döldür.\" sonucuna varıyor. Uzun boy kısa boya baskındır.\n\n**Yiğit'in serasındaki sonuca göre vardığı yargı için aşağıdakilerden hangisi söylenebilir?**",
s=["Yavru sayısı az olduğu için yargı kesin değildir; daha çok tohum ekilerek sınanmalıdır.",
   "Yargı kesindir; çünkü melez bir bitkiden uzun boylu yavru oluşamaz.",
   "Yargı yanlıştır; çünkü kısa boylu atadan gelen gen yavruları kısa yapmalıydı.",
   "Yargı kesindir; çünkü yavruların hepsi atalarından biriyle aynı görünüştedir."],
cel=[None,"Melez (Uu) bitki de gametlerinin yarısıyla U aktarır; bu gametlerden uzun boylu yavrular oluşur.",
     "Kısa boy geni çekiniktir; yanında U geni bulunan yavrular uzun olur. Sonucun yanlış olduğu kanıtlanmamıştır.",
     "Yavruların bir atayla aynı görünmesi, o atanın saf döl olduğunu tek başına kanıtlamaz."],
coz="Serada yalnız altı yavru vardır ve hepsi uzun boyludur. Yiğit'in bitkisi melez (Uu) olsaydı her yavrunun kısa olma olasılığı 1/2 olurdu; altı yavrunun hepsinin şans eseri uzun çıkması düşük olasılıklı ama mümkündür. Bu yüzden altı yavruya dayanarak \"kesinlikle\" demek doğru değildir. Daha çok tohum ekildiğinde yine hiç kısa yavru çıkmazsa bitkinin saf döl olduğu güçlü biçimde desteklenir. B seçeneği melez bitkinin baskın geni de aktardığını unutan öğrencinin seçimidir.")
# 39
t(tip="karar",kalip="bağlam",z="kolay",
k="Bir peyzaj mimarı, bir parkın çiçek tarhında gelecek yıl yalnız beyaz çiçekli bezelyeler görmek istiyor. Bu yıl tarhta mor ve beyaz çiçekli bezelyeler birlikte yetişiyor. Mor çiçek rengi beyaza baskındır.\n\n**Mimarın gelecek yıl için tohumları hangi bitkilerden alması uygundur?**",
s=["Kendi aralarında tozlaşan beyaz çiçekli bitkilerden",
   "Kendi aralarında tozlaşan mor çiçekli bitkilerden",
   "Mor ve beyaz çiçekli bitkilerin birbiriyle tozlaştığı bitkilerden",
   "Hangi renkte olursa olsun en uzun boylu bitkilerden"],
cel=[None,"Mor çiçekliler MM ya da Mm olabilir; tohumlarından mor çiçekli bitkiler çıkar.",
     "Mor bitkinin M geni aktarabileceği için yavruların bir kısmı ya da hepsi mor olur.",
     "Gövde uzunluğu çiçek rengini belirlemez; bu seçim çiçek rengini denetlemez."],
coz="Beyaz çiçek çekinik bir özelliktir; beyaz çiçekli her bezelyenin genotipi mm'dir. İki beyaz çiçekli bitki tozlaşırsa ikisi de yalnız m geni aktarır ve bütün yavrular mm, yani beyaz çiçekli olur. Mor çiçeklilerin tohumlarında M geni bulunabileceği için mor çiçekli bitkiler çıkabilir. C seçeneği beyaz ile morun karışmasından beyaz çıkacağını sanan öğrencinin seçimidir.")
# 40
t(tip="olumsuz_kok",kalip="bağlam",z="zor",
k="Sarı tohum geni (S), yeşil tohum genine (s) baskındır. Bir tarım kooperatifinde, tohum rengi bakımından melez iki bezelye çaprazlanarak 800 tohum elde ediliyor.\n\n**Bu çaprazlamayla ilgili aşağıdakilerden hangisi <u>söylenemez</u>?**",
s=["Elde edilen sarı tohumların hepsi melez döldür.",
   "Tohumların yaklaşık 200 tanesinin yeşil olması beklenir.",
   "Tohumların yaklaşık 400 tanesinin melez döl olması beklenir.",
   "Sarı tohumların bir kısmı, atalarından farklı olarak saf döldür."],
cel=[None,"Ss × Ss çaprazlamasında yeşil olasılığı 1/4'tür; 800'ün dörtte biri 200'dür.",
     "Yavruların yarısının Ss olması beklenir; 800'ün yarısı 400'dür.",
     "SS genotipli sarı tohumlar atalardan farklı olarak saf döldür; bu söylenebilir."],
coz="Ss × Ss çaprazlamasında yavruların 1/4'ü SS, 2/4'ü Ss ve 1/4'ü ss olur. 800 tohumun yaklaşık 200'ü SS (sarı, saf döl), 400'ü Ss (sarı, melez) ve 200'ü ss (yeşil) beklenir. Sarı tohumların içinde SS genotipliler de bulunduğundan \"sarı tohumların hepsi melez döldür\" yargısı söylenemez. D seçeneği tam olarak bu SS tohumları anlatır ve doğrudur.")
# 41
GEM["P33"]=("""One panel, a village market stall seen from the front. On the wooden counter stand two identical open wooden crates full of dried round peas: the LEFT crate is filled only with bright YELLOW peas, the RIGHT crate only with GREEN peas. Behind the counter a friendly middle-aged woman vendor in an apron and headscarf holds a small metal scoop. A few green pea pods lie on the counter. No price tags, no signs, no text, no numbers.""",["Sarı tohumlar","Yeşil tohumlar"])
t(tip="gorus_degerlendirme",kalip="görselli",z="kolay",g="P33",
k="Pazarda iki kasa kuru bezelyeyi gören üç arkadaş, tohumların genotipleri hakkında tartışıyor. Sarı tohum geni (S), yeşil tohum genine (s) baskındır.\nKaan: \"Sarı kasadaki tohumların hepsinin genotipi SS'dir.\"\nLina: \"Yeşil kasadaki tohumların hepsinin genotipi ss'dir.\"\nTuna: \"Sarı tohumların genotipi yalnız görünüşüne bakılarak kesin olarak bilinemez.\"\n\n**Pazardaki kasalar hakkında hangi arkadaşların söyledikleri doğrudur?**",
s=["Lina ve Tuna","Kaan ve Lina","Yalnız Tuna","Kaan ve Tuna"],
cel=[None,"Kaan yanılmaktadır; sarı tohum SS olabileceği gibi Ss de olabilir.",
     "Lina da haklıdır; yeşil özellik çekinik olduğu için yeşil tohumların genotipi kesin olarak ss'dir.",
     "Kaan ile Tuna birbirine zıt şeyler söylemiştir; sarı tohumun genotipi görünüşten kesin anlaşılamaz."],
coz="Yeşil renk çekinik olduğundan yeşil bir tohumda baskın S geni bulunamaz; yeşil kasadaki tohumların hepsi ss'dir (Lina haklı). Sarı tohumlar SS ya da Ss olabilir; görünüşleri aynı olduğu için genotipleri yalnız bakarak bilinemez (Tuna haklı). Kaan, baskın özellik gösteren her bireyin saf döl olduğunu sanmıştır.")
# 42
GEM["P34"]=("""One panel, a long greenhouse table seen from the front. Back row: two larger potted parent pea plants side by side, the left one with PURPLE flowers and the right one with WHITE flowers. Front row: eight smaller potted young pea plants in a straight line, ALL with PURPLE flowers, none white. All pots identical terracotta. No people, no text, no numbers, no arrows.""",["Arka sıra: atalar · Ön sıra: 1. kuşak"])
t(tip="varsayim",kalip="görselli",z="kolay",g="P34",
k="Bir botanik bahçesinin serasında arka sıradaki mor çiçekli ve beyaz çiçekli iki bezelye çaprazlanmış; elde edilen yavrular ön sıradaki saksılarda yetiştirilmiştir. Mor çiçek rengi beyaza baskındır.\n\n**Ön sıradaki bitkilerden biri beyaz çiçekli bir bezelyeyle çaprazlansaydı, yavruların yaklaşık yüzde kaçı beyaz çiçekli olurdu?**",
s=["%50","%0","%25","%100"],
cel=[None,"Ön sıradaki bitkiler melezdir (Mm); gametlerinin yarısı m taşır ve beyaz yavrular oluşabilir.",
     "%25, iki melez bitki çaprazlandığında beklenen orandır; burada atalardan biri beyazdır.",
     "Ön sıradaki bitki her yavruya m vermez; yarısına M gen geçer ve bu yavrular mor olur."],
coz="Seradaki ön sıradaki sekiz yavrunun hepsi mor çiçeklidir; beyaz atadan m geni aldıkları hâlde mor olmaları, mor atanın saf döl (MM) olduğunu güçlü biçimde destekler. Mor yavruların hepsi melezdir (Mm); çünkü beyaz atadan m geni almışlardır. Mm × mm çaprazlamasında yavruların yarısı Mm (mor), yarısı mm (beyaz) olur; beyaz oranı %50'dir. %25 seçeneği, iki melez atanın çaprazlanmasıyla karıştıran öğrencinin seçimidir.")
# 43

def _kocan():
    def fn(ax):
        sari={3,7,8,14,18,23,25,30,33,38,41,46}
        ax.add_patch(mp.Ellipse((6.2,2.0),14.6,5.0,fc="#f5e6c4",ec="#8d6e63",lw=1.4,zorder=1))
        for dy,a in ((1.5,14),(-1.5,-14)): ax.add_patch(mp.Ellipse((-1.2,2+dy*.55),4.6,1.5,angle=a,fc="#aed581",ec="#558b2f",lw=1.2,zorder=2))
        for i in range(48):
            r,c=divmod(i,12)
            ax.add_patch(mp.FancyBboxPatch((c*.98+.45,(3-r)*.98+.1),.72,.72,boxstyle="round,pad=.04,rounding_size=.25",fc="#fdd835" if i in sari else "#6a1b9a",ec="#3e2723",lw=.9,zorder=3))
        ax.set_xlim(-3.7,13.8); ax.set_ylim(-.8,4.8); ax.set_aspect("equal"); ax.axis("off")
    return (fn,(6,2.0))
CIZ["P72"]=_kocan()
t(tip="veri_yorumlama",kalip="görselli",z="zor",g="P72",kurgu="KG3",islev="Öğrenci mor ve sarı tanelerin sayısını yalnız görselden alır.",
k="Bir tarım fuarında aynı koçan üzerinde iki renk tane bulunan bir mısır sergileniyor. Koçandaki her tane, atalardan gelen genlerle oluşmuş ayrı bir yavrudur. Mor tane geni (M), sarı tane genine (m) baskındır. Koçanın görünen yüzünde 48 tane sayılıyor.\n\n**Mor ve sarı tanelerin oranı beklenen orana uyduğuna göre, bu yüzdeki mor tanelerden yaklaşık kaçının melez döl olması beklenir?**",
s=["12","18","24","36"],sira=True,dogru="24",
cel=["12, saf döl mor (MM) tanelerin ya da sarı tanelerin beklenen sayısıdır; melezler bunun iki katıdır.",
     "Mor tanelerin yarısı melez sayılmıştır; oysa mor taneler içinde bir MM'ye karşılık iki Mm beklenir.",None,
     "36, bütün mor tanelerin sayısıdır; bunların bir bölümü saf döl mordur (MM)."],
coz="Koçanın görünen yüzünde 36 mor ve 12 sarı tane vardır; oran 3:1'dir. Bu oran iki atanın da melez (Mm × Mm) olduğunu gösterir. Böyle bir çaprazlamada yavruların 1/4'ü MM, 2/4'ü Mm, 1/4'ü mm olur. 48 tanenin yarısı, yani yaklaşık 24'ü melezdir ve mor görünür. Kalan 12 mor tane saf döldür; 36'yı seçen öğrenci mor görünen her taneyi melez saymıştır.")
# 44
t(tip="neden_sonuc",kalip="bağlam",z="kolay",
k="Mendel, çaprazlama deneylerine başlamadan önce kullanacağı bezelyeleri birkaç kuşak boyunca kendi kendine tozlaştırmış ve her kuşakta yavruların hep atalarıyla aynı özelliği gösterdiğinden emin olmuştur.\n\n**Mendel'in deneylerinden önce bu işlemi yapmasının nedeni aşağıdakilerden hangisidir?**",
s=["Kullanacağı bitkilerin incelediği karakter bakımından saf döl olduğundan emin olmak",
   "Bitkilerin daha uzun boylu ve daha verimli olmasını sağlamak",
   "Bitkilerin çekinik genlerini tamamen ortadan kaldırmak",
   "Bitkilerdeki baskın genleri çekinik genlere dönüştürmek"],
cel=[None,"Kendi kendine tozlaşma verimi artırmak için yapılmamıştır; amaç ataların genotipini bilmektir.",
     "Saf döl yeşil tohumlu bir bitki çekinik genleri taşır; işlem genleri yok etmez.",
     "Tozlaşma genlerin baskınlık ilişkisini değiştirmez."],
coz="Bir bitki kuşaklar boyunca kendi kendine tozlaştığında yavruların hep aynı özelliği göstermesi, o bitkinin karakter bakımından saf döl olduğunu gösterir. Mendel atalarının saf döl olduğundan emin olunca, çaprazlamalardan çıkan sonuçları güvenle yorumlayabilmiştir. C seçeneği çekicidir; ancak saf döl çekinik bir bitki (ör. ss) çekinik genleri taşımaya devam eder.")
# 45
CIZ["P36"]=kusak([("Atalar",[("bitki","mor","saf döl mor"),("×","",""),("bitki","beyaz","saf döl beyaz")]),
                  ("1. kuşak",[("bitki","mor",""),("bitki","beyaz",""),("bitki","mor",""),("bitki","beyaz","")])],gen=(5,3.3))
t(tip="hata_bulma",kalip="görselli",z="zor",g="P36",
k="Poyraz, saf döl mor çiçekli ve saf döl beyaz çiçekli iki bezelyenin çaprazlanmasından oluşacak yavruları tahmin edip bir şema çiziyor. Mor çiçek rengi beyaza baskındır.\n\n**Poyraz'ın şemasındaki hata ve bu hatanın düzeltilmiş hâli hangi seçenekte doğru verilmiştir?**",
s=["Yavruların hepsi Mm olacağı için 1. kuşaktaki bütün bitkiler mor çiçekli çizilmelidir.",
   "Beyaz çiçek baskın olmadığı için 1. kuşakta hiç yavru oluşmaz; şema boş bırakılmalıdır.",
   "Yavruların dörtte biri beyaz olacağı için dört bitkiden yalnız biri beyaz çizilmelidir.",
   "Yavrular ara renk göstereceği için 1. kuşaktaki bitkiler pembe çiçekli çizilmelidir."],
cel=[None,"Çekinik özellikli atalar da yavru verir; çekinik olmak üremeyi engellemez.",
     "Dörtte bir oranı melez iki atanın çaprazlanmasında beklenir; saf döl atalardan melezler oluşur.",
     "Bezelyenin çiçek renginde ara renk oluşmaz; melez bitkide baskın mor renk görülür."],
coz="Saf döl mor (MM) atanın bütün gametleri M, saf döl beyaz (mm) atanın bütün gametleri m taşır. Bu nedenle bütün yavrular Mm olur ve baskın M geni sayesinde mor çiçeklidir. Poyraz'ın şemasında yavruların yarısı beyaz çizilmiştir; bu dağılım ancak atalardan biri melez olsaydı (Mm × mm) görülebilirdi. C seçeneği melez × melez çaprazlamasının sonucunu bu duruma taşır.")
# 46
t(tip="varsayim",kalip="bağlam",z="zor",
k="Bir bilim kulübü, Mendel'in saf döl sarı ve saf döl yeşil tohumlu bezelyelerle başlayan çaprazlamalarını tartışıyor. Kulüp üyesi Arda, melez döl 1. kuşak bitkilerinin bütün gametlerinin yalnız sarı tohum genini (S) taşıdığı bir durumu düşünüyor.\n\n**Arda'nın düşündüğü durum gerçekleşseydi, 1. kuşak bitkileri kendi aralarında çaprazlandığında 2. kuşakta ne gözlenirdi?**",
s=["Bütün tohumlar sarı olur, yeşil tohum hiç ortaya çıkmazdı.",
   "Tohumların yaklaşık dörtte biri yeşil olurdu.",
   "Tohumların yaklaşık yarısı yeşil olurdu.",
   "Bütün tohumlar yeşil olurdu."],
cel=[None,"Dörtte bir yeşil, gametlerin yarısının s taşıdığı gerçek durumda beklenir; varsayımda s taşıyan gamet yoktur.",
     "Yeşil tohum için iki gametin de s taşıması gerekir; varsayımda hiçbir gamet s taşımaz.",
     "Gametlerin hepsi S taşıdığına göre her yavruda iki S bulunur ve tohumlar sarı olur."],
coz="Gerçekte melez (Ss) bitkilerin gametlerinin yarısı S, yarısı s taşır; iki s'li gamet birleşince yeşil tohum oluşur. Arda'nın varsayımında bütün gametler S taşıdığı için her yavru SS olur ve 2. kuşakta yeşil tohum hiç görülmez. Bu düşünce deneyi, gametlerin genlerden yalnız birini rastgele almasının çekinik özelliğin yeniden ortaya çıkmasındaki önemini gösterir.")
# 47
CIZ["P37"]=punnett(["U","u"],["U","u"],[["UU","Uu"],["Uu","uu"]],ust_et="Uzun boylu atanın gametleri",sol_et="Uzun boylu atanın gametleri")
t(tip="onculu",kalip="öncüllü",z="zor",g="P37",sira=True,dogru="I ve III",
k="Bir fide üreticisi, gövde uzunluğu bakımından yaptığı çaprazlamanın tablosunu hazırlıyor ve bu çaprazlamadan 400 fide yetiştirmeyi planlıyor. Uzun boy geni (U), kısa boy genine (u) baskındır.\n\nI. Fidelerden yaklaşık 300 tanesinin uzun boylu olması beklenir.\nII. Uzun boylu fidelerin yaklaşık 200 tanesi saf döl olur.\nIII. Fidelerin yaklaşık 100 tanesi kısa boylu ve saf döl olur.\n\n**Üreticinin tablosuna göre yukarıdakilerden hangileri doğrudur?**",
s=ONC,
cel=["III de doğrudur; uu fideler hem kısa boylu hem saf döldür ve 400'ün dörtte biri 100'dür.",
     "II yanlıştır; saf döl uzun (UU) fideler 400'ün dörtte biri, yani yaklaşık 100'dür.",None,
     "I doğrudur; UU ve Uu fideler birlikte 400'ün dörtte üçü olan 300'ü oluşturur."],
coz="Tabloda UU, Uu, Uu ve uu olmak üzere dört eşit olasılık vardır. Uzun boylu fideler (UU ve Uu) 400'ün 3/4'ü, yani yaklaşık 300'dür (I doğru). Bunlardan saf döl olanlar yalnız UU'lar, yani yaklaşık 100'dür (II yanlış). uu fideler kısa boylu ve saf döldür; 400'ün 1/4'ü olan yaklaşık 100'dür (III doğru). II'deki 200, Uu genotipli melez fidelerin sayısıdır.")
# 48
CIZ["P38"]=tablo(["Genotip","Fide sayısı","Çiçek rengi"],[["MM","51","Mor"],["Mm","98","Mor"],["mm","49","Beyaz"]],gen=(3.8,1.6))
t(tip="karsilastirma",kalip="tablolu",z="kolay",g="P38",
k="Bir genetik laboratuvarında melez iki mor çiçekli bezelyenin yavrularının genotipleri özel bir testle belirlenip tabloya yazılıyor.\n\n**Laboratuvarın tablosuna göre genotip ve fenotip oranları karşılaştırıldığında aşağıdakilerden hangisi doğrudur?**",
s=["Üç çeşit genotip ama iki çeşit fenotip vardır.","Genotip ve fenotip çeşitlerinin sayısı eşittir.",
   "İki çeşit genotip ama üç çeşit fenotip vardır.","Genotip ve fenotip çeşitlerinin sayısı birer tanedir."],
cel=[None,"MM ve Mm farklı genotiplerdir ama ikisi de mor çiçeklidir; fenotip çeşidi genotipten azdır.",
     "Tabloda üç genotip (MM, Mm, mm) ve iki çiçek rengi (mor, beyaz) vardır; sayılar ters verilmiştir.",
     "Tabloda birden çok genotip ve iki farklı çiçek rengi açıkça görülmektedir."],
coz="Tabloda MM, Mm ve mm olmak üzere üç farklı genotip vardır. MM ve Mm genotipli fideler aynı fenotipi (mor çiçek) gösterir; mm fideler beyaz çiçeklidir. Bu nedenle fenotip çeşidi ikidir. Sayılar da yaklaşık 1 MM : 2 Mm : 1 mm ve 3 mor : 1 beyaz oranlarına uyar.")
# 49
t(tip="deney_tasarimi",kalip="öncüllü",z="orta",sira=True,dogru="I, II ve III",
k="Bir öğrenci, gövde uzunluğu bakımından yaptığı çaprazlamadan aldığı tohumları ekerek yavruların uzun mu kısa mı olduğunu belirleyecek. Bitkilerin boyunun yalnız genlerden değil, çevre koşullarından da etkilenebileceğini biliyor.\n\nI. Bütün tohumları aynı toprakla doldurulmuş özdeş saksılara ekmek\nII. Bütün saksıları aynı ışık ve sıcaklık koşullarında tutmak\nIII. Bütün bitkilere aynı zamanlarda aynı miktarda su vermek\n\n**Öğrencinin sonuçlarını güvenilir kılmak için yukarıdaki önlemlerden hangilerini alması gerekir?**",
s=ONC2,
cel=["Yalnız ışık ve sıcaklığı sabit tutmak yetmez; toprak ve su da bitkinin boyunu etkileyebilir.",
     "Işık ve sıcaklık da sabitlenmelidir; II gereklidir.",
     "Saksıların aynı toprakla doldurulmaması boy farkına yol açabilir; I de gereklidir.",None],
coz="Bu deneyde yavruların gövde uzunluğu genlere göre belirlenecektir; çevre koşulları farklı olursa kısa bir bitkinin az ışık ya da sudan dolayı kısa kaldığı sanılabilir. Bu nedenle toprak (I), ışık ve sıcaklık (II) ile su miktarı (III) bütün bitkilerde aynı tutulmalıdır. Bu üç önlemden biri eksik olursa boy farkının nedeni kesin olarak genlere bağlanamaz.")
# 50
GEM["P39"]=("""Four panels side by side, each a close-up of a garden pea plant feature, white background, side view. Panel 1: an open pea pod with round GREEN seeds. Panel 2: a pea flower with WHITE petals on its stalk. Panel 3: a SHORT, compact pea plant in a pot next to a measuring stick (no numbers on the stick). Panel 4: a pea plant in a pot whose stem is clearly BENT and broken to one side, with a small crack at the bend, as if damaged by a strong wind or a fallen object; the rest of the plant looks normal. No text, no numbers, no arrows.""",["1","2","3","4"])
t(tip="olumsuz_kok",kalip="görselli",z="orta",g="P39",
k="Bir tarım fuarındaki standa, aynı türden dört bezelye bitkisine ait özelliklerin çizimleri asılmış. Stant görevlisi ziyaretçilere bu özelliklerden hangilerinin atalardan yavrulara genlerle aktarıldığını soruyor.\n\n**Stanttaki çizimlerde gösterilen özelliklerden hangisi atalardan yavrulara genlerle aktarılan bir karakter <u>değildir</u>?**",
s=["4. çizimdeki eğilip kırılmış gövde","1. çizimdeki yeşil tohum rengi","2. çizimdeki beyaz çiçek rengi","3. çizimdeki kısa gövde"],
cel=[None,"Tohum rengi Mendel'in incelediği kalıtsal karakterlerdendir; yeşil renk çekinik genle aktarılır.",
     "Çiçek rengi kalıtsal bir karakterdir; beyaz renk çekinik genle belirlenir.",
     "Gövde uzunluğu kalıtsal bir karakterdir; kısa boy çekinik genle aktarılır."],
coz="Çizimlerdeki yeşil tohum, beyaz çiçek ve kısa gövde Mendel'in bezelyede incelediği kalıtsal karakterlerdir; bu özellikler genlerle atalardan yavrulara geçer. 4. çizimdeki gövde ise dış etkiyle (rüzgâr, darbe) eğilip kırılmıştır; bu değişiklik genlerde değil bitkinin bedeninde oluşmuştur ve tohumlarla yeni bitkilere aktarılmaz. 3. çizim, kısa boyu çevreye bağlayan öğrenciyi yanıltabilir; bezelyede gövde uzunluğu genlerle belirlenen bir karakterdir.")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P40"]=("""One panel: materials laid out neatly on a white laboratory table, seen from slightly above. Left: two potted garden pea plants in flower; the left pot's plant has open pods showing bright YELLOW round seeds, the right pot's plant has open pods showing GREEN round seeds. Middle: a pair of fine metal tweezers, a small soft paintbrush, a roll of thin string and several small white paper bags. Right: a stack of small empty seed envelopes and a magnifying glass. No people, no text, no numbers.""",["Sarı tohumlu bitki","Yeşil tohumlu bitki"])
o(tip="deney_tasarimi",z="orta",g="P40",
k="Bir tohum araştırma enstitüsünde çalışan Nil, tohum rengi bakımından saf döl olduğu bilinen iki bezelye ile masadaki malzemeleri kullanarak sarı ve yeşil tohum renklerinden hangisinin baskın olduğunu bulmak istiyor.",
p=[("Nil'in bu araştırma için kurabileceği bir hipotezi yazınız.","Örnek: Saf döl sarı ve saf döl yeşil tohumlu bezelyeler çaprazlanırsa yavruların hepsi sarı tohumlu olur; çünkü sarı renk baskındır. (Yeşilin baskın olduğunu öne süren ve sınanabilir biçimde yazılmış hipotez de kabul edilir.)",2,
    "Hangi rengin baskın olduğunu söyleyen ama bunu çaprazlama sonucuna (yavruların rengi) bağlamayan cevap 1 puan."),
   ("Masadaki malzemeleri kullanarak çaprazlamanın adımlarını sırasıyla yazınız.","1) Sarı tohumlu bitkinin bir çiçeğinin erkek organlarını polen olgunlaşmadan cımbızla almak. 2) Yeşil tohumlu bitkinin polenlerini fırçayla bu çiçeğin dişicik tepesine sürmek. 3) Çiçeği kâğıt torbayla kapatıp iple bağlamak. 4) Baklalar olgunlaşınca tohumları toplayıp renklerine göre saymak.",3,
    "Erkek organların alınması ile torbayla kapatma adımlarından biri eksik ama tozlaştırma ve sayım doğru sıralanmışsa 2 puan; yalnız \"iki bitkiyi tozlaştırıp tohumlara bakarım\" düzeyinde kalan cevap 1 puan."),
   ("Yavru tohumların hepsi sarı çıkarsa Nil hangi sonuca ulaşır? Gerekçesiyle yazınız.","Sarı renk yeşile baskındır. Yavruların hepsi bir geni sarı, bir geni yeşil atadan alarak melez olmuştur; melezde görülen renk baskın renktir.",2,
    "\"Sarı baskındır\" deyip yavruların melez olduğunu gerekçe olarak kullanmayan cevap 1 puan.")])
# O2
CIZ["P41"]=sutun(["Düz baklalı","Boğumlu baklalı"],[882,299],"Bitki sayısı",renk=["#9ccc65","#d4e157"],gen=(4.2,3))
o(tip="veri_yorumlama",z="orta",g="P41",
k="Bir ziraat mühendisi, bakla şekli bakımından saf döl düz baklalı ve saf döl boğumlu baklalı iki bezelyeyi çaprazlıyor. Birinci kuşakta bütün bitkiler düz baklalı oluyor. Mühendis birinci kuşak bitkilerini kendi aralarında çaprazlayıp ikinci kuşaktaki bitkileri sayıyor ve grafiği çiziyor. Düz bakla geni (B), boğumlu bakla genine (b) baskındır.",
p=[("Grafikteki sayılara göre ikinci kuşaktaki düz baklalı bitkilerin boğumlu baklalılara oranı yaklaşık kaçtır? İşleminizi gösteriniz.","Yaklaşık 3'tür (3:1). 882 / 299 ≈ 2,95.",2,
    "Oranı doğru bulup işlem göstermeyen ya da işlemi doğru kurup sonucu yuvarlamadan bırakan cevap 1 puan."),
   ("Birinci kuşaktaki bitkilerin genotipini yazınız ve bu genotipi grafikten nasıl çıkardığınızı açıklayınız.","Bb (melez döl). Birinci kuşak düz baklalı olduğu hâlde kendi aralarında çaprazlanınca boğumlu (bb) yavrular çıkmıştır; bu, her iki atanın da b geni taşıdığını gösterir.",2,
    "Genotipi doğru yazıp gerekçe olarak boğumlu yavruların çıkmasını kullanmayan cevap 1 puan."),
   ("İkinci kuşaktaki düz baklalı bitkilerden yaklaşık kaç tanesi saf döldür? Gerekçesiyle yazınız.","Yaklaşık 294. Toplam 1181 bitkinin yaklaşık 1/4'ü BB'dir (1181 / 4 ≈ 295); bu bitkiler düz baklalıların yaklaşık üçte birini oluşturur (882 / 3 = 294).",3,
    "BB oranını (1/4 ya da düz baklalıların 1/3'ü) doğru belirtip hesabı yanlış yapan cevap 2 puan; düz baklalıların hepsini saf döl sayan cevap 0 puan, yalnız \"bir kısmı\" diyen cevap 1 puan.")])
# O3 — model
CIZ["P42"]=torbalar([("sarı",6),("yeşil",6)],[("sarı",6),("yeşil",6)],et=("1. torba","2. torba"))
o(tip="model_benzetme",z="orta",g="P42",
k="Fen kulübü, iki torbaya eşit sayıda sarı ve yeşil boncuk koyarak bir çaprazlamayı modelliyor. Sarı boncuk sarı tohum genini (S), yeşil boncuk yeşil tohum genini (s) temsil ediyor. Her denemede iki torbadan rastgele birer boncuk çekilip yavrunun genotipi not ediliyor, ardından boncuklar torbalarına geri konuyor.",
p=[("Torbalar hangi genotipteki ataları temsil etmektedir? Torbalardaki boncuklara dayanarak açıklayınız.","İki torba da Ss (melez döl sarı) atayı temsil eder; çünkü her torbada sarı (S) ve yeşil (s) boncuklar eşit sayıdadır, yani gametlerin yarısı S, yarısı s taşır.",2,
    "Genotipi doğru yazıp boncukların eşit sayıda olduğunu gerekçe olarak göstermeyen cevap 1 puan."),
   ("Kulüp 200 deneme yaparsa yaklaşık kaç yavrunun yeşil tohumlu olması beklenir? Açıklayınız.","Yaklaşık 50. Yeşil yavru için iki torbadan da yeşil boncuk çekilmelidir; olasılık 1/2 × 1/2 = 1/4, 200'ün dörtte biri 50'dir.",2,
    "50 sonucunu gerekçesiz veren ya da olasılığı 1/4 olarak belirtip sayıyı yanlış hesaplayan cevap 1 puan."),
   ("Her denemeden sonra boncukların torbaya geri konmasının çaprazlamada neyi temsil ettiğini yazınız.","Her döllenmenin bir öncekinden bağımsız olduğunu, atanın her seferinde S ya da s taşıyan gameti aynı olasılıkla oluşturduğunu temsil eder.",2,
    "\"Olasılıklar değişmesin diye\" deyip bunu gametlerin/döllenmenin bağımsızlığıyla ilişkilendirmeyen cevap 1 puan.")])
# O4 — hata bulma
CIZ["P43"]=kartlar([("Umut'un çözümü",["Soru: Uu × uu çaprazlamasında kısa","boylu yavru olasılığı nedir?","1) Gametler: Uu ve uu","2) Yavru: Uuuu","3) Kısa boylu olma olasılığı: 3/4"])],w=5.6,h=2.9,gen=(4.6,2.5),fs=9.5)
o(tip="hata_bulma",z="zor",g="P43",
k="Umut, gövde uzunluğu bakımından bir çaprazlama sorusunu çözerken defterine aşağıdaki adımları yazıyor. Uzun boy geni (U), kısa boy genine (u) baskındır.",
p=[("Umut'un 1. adımdaki hatasını açıklayınız.","Gametler bir karakter için genlerden yalnız birini taşır. Uu atanın gametleri U ve u, uu atanın gametleri u ve u olmalıdır.",2,
    "Hatanın gametlerde olduğunu söyleyip doğru gametleri yazmayan cevap 1 puan."),
   ("Bu çaprazlamanın doğru çaprazlama tablosunu kurarak yavruların genotiplerini yazınız.","Tablo: üstte U ve u, solda u ve u; hücreler Uu, uu, Uu, uu. Yavruların yarısı Uu, yarısı uu genotiplidir.",3,
    "Gametleri doğru yazıp hücrelerden birini yanlış dolduran cevap 2 puan; yalnız gametleri doğru yazan cevap 1 puan."),
   ("Kısa boylu yavru olma olasılığını doğru hesaplayınız ve Umut'un 3/4 sonucuna nasıl ulaşmış olabileceğini yazınız.","Olasılık 1/2'dir (dört hücrenin ikisi uu). Umut, 2. adımdaki \"Uuuu\" ifadesindeki dört harften üçünün u olduğunu sayarak 3/4 bulmuş olabilir.",2,
    "Doğru olasılığı (1/2) bulup Umut'un hatasının kaynağını açıklamayan cevap 1 puan.")])
# O5 — cinsiyet
def _aile():
    def f(ax):
        def kare(x,y,c="#bbdefb"): ax.add_patch(mp.Rectangle((x-.35,y-.35),.7,.7,fc=c,ec="#333",lw=1.3))
        def daire(x,y,c="#f8bbd0"): ax.add_patch(mp.Circle((x,y),.36,fc=c,ec="#333",lw=1.3))
        kare(0,3); daire(1.6,3); daire(4.4,3); kare(6,3)
        ax.plot([.35,1.24],[3,3],c="#333"); ax.plot([4.76,5.65],[3,3],c="#333")
        ax.plot([.8,.8],[3,2.2],c="#333"); ax.plot([5.2,5.2],[3,2.2],c="#333")
        kare(.8,1.8); daire(5.2,1.8); ax.plot([1.15,4.84],[1.8,1.8],c="#333"); ax.plot([3,3],[1.8,1.0],c="#333")
        ax.plot([1.8,4.2],[1.0,1.0],c="#333"); ax.plot([1.8,1.8],[1.0,.75],c="#333"); ax.plot([4.2,4.2],[1.0,.75],c="#333")
        kare(1.8,.4); daire(4.2,.4)
        for x,y,e in ((0,3,"Ali Dede"),(1.6,3,"Babaanne"),(4.4,3,"Anneanne"),(6,3,"Rıza Dede"),(.8,1.8,"Baba"),(5.2,1.8,"Anne"),(1.8,.4,"Can"),(4.2,.4,"Elif")):
            ax.text(x,y-.45 if y>.5 else y-.45,e,ha="center",va="top",fontsize=9)
        ax.add_patch(mp.Rectangle((6.7,1.25),.4,.4,fc="#bbdefb",ec="#333")); ax.text(7.2,1.45,"Erkek",va="center",fontsize=9)
        ax.add_patch(mp.Circle((6.9,.75),.2,fc="#f8bbd0",ec="#333")); ax.text(7.2,.75,"Kadın",va="center",fontsize=9)
        ax.text(.8+.0,2.45,"",fontsize=9)
        ax.set_xlim(-.6,8.1); ax.set_ylim(-.35,3.5); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5.6,2.6))
CIZ["P44"]=_aile()
o(tip="neden_sonuc",z="orta",g="P44",
k="Can ve Elif kardeşler, aile büyükleriyle birlikte üç kuşağı gösteren bir aile şeması hazırlıyor. Şemada erkekler kareyle, kadınlar daireyle gösterilmiştir.",
p=[("Can'ın Y kromozomunu hangi aile büyüğünden almış olduğunu şemadaki bağlantıları izleyerek açıklayınız.","Can, Y kromozomunu babasından almıştır; babası da Y kromozomunu kendi babasından, yani Ali Dede'den almıştır. Y kromozomu yalnız babadan oğula geçer.",3,
    "Y kromozomunun babadan geldiğini yazıp dedeye kadar izlemeyen cevap 2 puan; Anneanne'yi ya da Rıza Dede'yi gösteren cevap 0 puan, yalnız \"babadan\" diyen cevap 1 puan."),
   ("Elif'in iki X kromozomundan birinin babasından geldiği söylenebilir mi? Gerekçesiyle yazınız.","Evet. Elif kız olduğu için babasından Y değil X kromozomu almıştır; diğer X kromozomunu annesinden almıştır.",2,
    "\"Evet\" deyip gerekçe olarak babanın kız çocuğa X verdiğini belirtmeyen cevap 1 puan."),
   ("Anne ve baba üçüncü bir çocuk sahibi olursa bu çocuğun kız olma olasılığı nedir? Can ve Elif'in cinsiyetlerinin bu olasılığı etkileyip etkilemediğini açıklayınız.","1/2 (%50). Her döllenme bağımsızdır; babanın spermlerinin yarısı X, yarısı Y taşır. Önceki çocukların cinsiyeti olasılığı değiştirmez.",2,
    "Olasılığı doğru verip bağımsızlığı açıklamayan cevap 1 puan.")])
# O6 — deney tasarlatan (kontrol çaprazlaması)
GEM["P45"]=("""One panel, a small family farm greenhouse seen from the front. In the centre, one potted garden pea plant with PURPLE flowers stands on a small wooden stool, slightly apart from the others, as the plant being investigated. On a bench behind it are three groups of potted pea plants: on the left several plants with PURPLE flowers, in the middle several plants with WHITE flowers, on the right several plants with PURPLE flowers. All plants are the same height. No people, no text, no numbers.""",["İncelenecek mor çiçekli bitki","Arka sıra: mor, beyaz ve mor çiçekli bitki grupları"])
o(tip="deney_tasarimi",z="zor",g="P45",
k="Bir çiftçi, yıllardır yetiştirdiği mor çiçekli bir bezelyenin çiçek rengi bakımından saf döl mü melez döl mü olduğunu öğrenmek istiyor. Serasında mor ve beyaz çiçekli başka bezelyeler de bulunuyor. Mor çiçek geni (M), beyaz çiçek genine (m) baskındır.",
p=[("Çiftçinin incelenecek bitkiyi seradaki hangi renkteki bitkilerle çaprazlaması gerektiğini gerekçesiyle yazınız.","Beyaz çiçekli bitkilerle. Beyaz çiçekli bitkiler kesin olarak mm genotiplidir ve yavrulara yalnız m geni verir; böylece yavruların rengi yalnız incelenen bitkiden gelen gene bağlı olur.",2,
    "\"Beyaz çiçekli\" deyip beyazın genotipinin kesin bilindiğini gerekçe göstermeyen cevap 1 puan."),
   ("Bitki saf döl ve melez döl ise bu çaprazlamada yavrularda hangi sonuçlar beklenir? İkisini de yazınız.","Saf döl (MM) ise yavruların hepsi mor (Mm) olur. Melez döl (Mm) ise yavruların yaklaşık yarısı mor (Mm), yarısı beyaz (mm) olur.",3,
    "İki durumdan yalnız birini doğru yazan cevap 2 puan; sonuçları ters ilişkilendiren cevap 0 puan, yalnız \"yavrulara bakılır\" diyen cevap 1 puan."),
   ("Sonucun güvenilir olması için çiftçinin dikkat etmesi gereken iki noktayı yazınız.","1) Çok sayıda tohum elde edip ekmek (az sayıda yavruda şans eseri hep mor çıkabilir). 2) Tozlaşmayı denetlemek: incelenen çiçeğin erkek organlarını almak, çiçeği torbalamak.",2,
    "İki noktadan yalnız birini doğru açıklayan cevap 1 puan.")])
# O7 — varsayım
CIZ["P46"]=punnett(["S","s"],["S","s"],[["SS","Ss"],["Ss","ss"]],tohumlar=[[("sarı",False),("sarı",False)],[("sarı",False),("yeşil",False)]],ust_et="1. atanın gametleri",sol_et="2. atanın gametleri")
o(tip="varsayim",z="zor",g="P46",
k="Bir ders kitabındaki çaprazlama tablosunda, tohum rengi bakımından iki bezelyenin gametleri ve yavruların tohum renkleri gösterilmiştir. Tabloda sarı tohum geni (S), yeşil tohum genine (s) baskındır.",
p=[("Tabloya göre ataların genotiplerini ve fenotiplerini yazınız.","İki ata da Ss genotiplidir (melez döl) ve sarı tohumludur.",2,
    "Genotipleri doğru yazıp fenotipi yazmayan ya da fenotipi doğru verip genotipi SS yazan cevap 1 puan."),
   ("Yeşil renk sarıya baskın olsaydı aynı genotiplerle yavruların tohum renklerinin oranı ne olurdu? Açıklayınız.","3 yeşil : 1 sarı olurdu. Baskın gen yeşili belirleseydi yeşil geni taşıyan Ss ve ss yavrular yeşil, yalnız SS yavrular sarı olurdu.",3,
    "Oranı doğru verip hangi genotiplerin hangi rengi göstereceğini açıklamayan cevap 2 puan; baskınlığın değişmesinin oranı değiştirmeyeceğini (3 sarı : 1 yeşil) yazan cevap 0 puan."),
   ("Tablodaki çaprazlamadan 120 tohum elde edilirse kaç tanesinin saf döl olması beklenir? İşleminizi gösteriniz.","Yaklaşık 60. SS (1/4) ve ss (1/4) saf döldür; 1/4 + 1/4 = 1/2, 120'nin yarısı 60'tır.",2,
    "Yalnız SS ya da yalnız ss tohumları saf döl sayıp 30 bulan cevap 1 puan.")])
# O8 — hipotez sınama
CIZ["P47"]=tablo(["Deneme","Atalar (çiçek rengi)","Mor yavru","Beyaz yavru"],[["1","Beyaz × Beyaz","0","180"],["2","Mor × Mor","152","48"],["3","Mor × Beyaz","200","0"],["4","Mor × Beyaz","98","102"]],gen=(5.4,2.0))
o(tip="hipotez_sinama",z="zor",g="P47",
k="Defne, \"İki mor çiçekli bezelyenin yavrularının hepsi mor çiçekli olur.\" hipotezini sınamak için kooperatifin deneme kayıtlarındaki dört çaprazlamayı inceliyor.",
p=[("Hangi deneme Defne'nin hipotezini sınamak için uygundur ve bu deneme hipotezi destekler mi? Açıklayınız.","2. deneme uygundur; çünkü iki ata da mordur. Bu denemede 48 beyaz yavru çıktığı için hipotez desteklenmez (çürütülür).",2,
    "Uygun denemeyi bulup sonucu yorumlamayan ya da hipotezin desteklenmediğini söyleyip denemeyi belirtmeyen cevap 1 puan."),
   ("2. denemedeki ataların genotiplerini yazınız ve beyaz yavruların nasıl oluştuğunu açıklayınız.","İki ata da Mm'dir. Her ata gametlerinin yarısına m geni verir; iki m'li gamet birleşince mm genotipli beyaz yavru oluşur.",3,
    "Genotipleri doğru yazıp beyaz yavruların oluşumunu gametlerle açıklamayan cevap 2 puan; yalnız \"atalar beyaz gen taşıyor\" diyen cevap 1 puan."),
   ("3 ve 4. denemelerdeki mor atalardan hangisi saf döldür? Verilerle gerekçelendiriniz.","3. denemedeki mor ata saf döldür (MM); beyaz atayla çaprazlandığı hâlde 200 yavrunun hepsi mordur. 4. denemedeki mor ata melezdir; yavruların yaklaşık yarısı beyazdır.",2,
    "Saf döl atayı doğru seçip veriyle gerekçelendirmeyen cevap 1 puan.")])
# O9 — günlük yaşam / karar
GEM["P48"]=("""One panel, the storage room of a seed company: on wooden pallets stand four large identical cloth seed sacks in a row, each sack open at the top so the seeds inside are visible. Sack 1 contains only YELLOW round peas. Sack 2 contains only GREEN round peas. Sack 3 contains only YELLOW round peas. Sack 4 contains a mixture of mostly YELLOW and some GREEN round peas. A worker in overalls stands beside the sacks holding a clipboard (nothing readable on it). No text, no numbers, no logos.""",["1","2","3","4"])
o(tip="karar",z="orta",g="P48",
k="Bir tohum firmasının deposunda tohum rengi bakımından farklı çaprazlamalardan elde edilmiş dört çuval bezelye bulunuyor. Firma, müşterilerine \"Bu tohumlardan yetişen bitkilerin tohumları da hep aynı renkte olur.\" diye garanti vermek istiyor. Sarı tohum yeşile baskındır.",
p=[("Hangi çuvaldaki tohumlar için firma bu garantiyi kesinlikle verebilir? Gerekçesiyle yazınız.","2. çuval. Yeşil tohumlar ss genotiplidir; kendi aralarında tozlaşan ss bitkilerin tohumları da hep yeşil olur.",2,
    "2. çuvalı seçip yeşilin çekinik olduğunu (genotipinin kesin ss olduğunu) gerekçe göstermeyen cevap 1 puan."),
   ("1. ve 3. çuvallardaki sarı tohumlar için aynı garantinin verilip verilemeyeceğini gerekçesiyle değerlendiriniz.","Kesin olarak verilemez. Sarı tohumlar SS ya da Ss olabilir; Ss genotipli tohumlardan yetişen bitkiler kendi aralarında tozlaşırsa yeşil tohumlar da oluşabilir. Görünüşten genotip anlaşılamaz.",2,
    "Sarı tohumların melez olabileceğini söyleyip bunun sonucunu (yeşil tohum çıkabilmesi) açıklamayan cevap 1 puan."),
   ("Firma 1. çuvaldaki sarı tohumların saf döl olup olmadığını nasıl belirleyebilir? Kısaca yazınız.","Çuvaldan alınan tohumlardan yetişen bitkiler yeşil tohumlu (ss) bitkilerle çaprazlanır. Yavruların hepsi sarı olursa tohumlar saf döldür; yeşil yavru çıkarsa melez tohumlar vardır.",3,
    "Yeşil tohumlu bitkiyle çaprazlamayı önerip sonuçların nasıl yorumlanacağını eksik yazan cevap 2 puan; yalnız \"ekip bakarım\" diyen cevap 1 puan.")])
# O10 — kuşaklar

def _yigin():
    def fn(ax):
        k=["1. kuşak","2. kuşak","3. kuşak"]; m=[100,50,25]; d=[0,50,75]
        ax.bar(k,m,.55,color="#ffb74d",ec="#333",label="Melez döl"); ax.bar(k,d,.55,bottom=m,color="#90a4ae",ec="#333",label="Saf döl")
        for i,(a,b) in enumerate(zip(m,d)):
            ax.text(i,a/2,f"%{a}",ha="center",va="center",fontsize=10)
            if b: ax.text(i,a+b/2,f"%{b}",ha="center",va="center",fontsize=10)
        ax.set_ylim(0,125); ax.set_yticks([0,25,50,75,100]); ax.set_ylabel("Bitkilerin yüzdesi"); ax.legend(fontsize=9,frameon=False,ncol=2,loc="upper center"); ax.spines[["top","right"]].set_visible(False)
    return (fn,(5,3.2))
CIZ["P74"]=_yigin()
o(tip="veri_yorumlama",z="zor",g="P74",kurgu="KG14",islev="Öğrenci her kuşaktaki melez ve saf döl oranlarını yalnız görselden alır.",
k="Bir tohum üreticisi, melez döl sarı tohumlu (Ss) bezelyeleri seraya ekiyor ve her kuşakta bütün bitkilerin yalnız kendi kendine tozlaşmasını sağlıyor. Her bitkiden eşit sayıda tohum alıp yeniden ekiyor. Üretici, kuşaklardaki melez ve saf döl bitkilerin beklenen oranlarını grafiğe döküyor.",
p=[("Grafikteki melez döl oranının kuşaktan kuşağa nasıl değiştiğini belirleyerek 4. kuşaktaki oranı tahmin ediniz.","Melez oranı her kuşakta yarıya iner: %100, %50, %25. 4. kuşakta %12,5 olması beklenir.",2,
    "Oranın yarıya indiğini yazıp %12,5 değerini bulamayan cevap 1 puan; yalnız \"azalır\" diyen cevap 0 puan."),
   ("Melez döl oranındaki bu değişimin nedenini, Ss ve SS bitkilerin kendi kendine tozlaşmasından oluşan yavruları kullanarak açıklayınız.","Ss bitkinin yavrularının yarısı Ss, yarısı saf döl (SS ya da ss) olur. SS bitkinin bütün yavruları SS'dir; ss bitkininki de ss'dir. Melez yavru yalnız melezlerden oluştuğu ve onların da yarısı melez olduğu için oran her kuşakta yarıya iner.",3,
    "Ss × Ss sonucunu doğru yazıp saf döllerin yalnız saf döl yavru verdiğini belirtmeyen cevap 2 puan; yalnız saf döllerin durumunu yazan cevap 1 puan."),
   ("Üreticinin \"3. kuşaktaki bütün saf döl bitkiler sarı tohumludur.\" yargısını değerlendiriniz.","Yargı yanlıştır. Saf döl bitkilerin yaklaşık yarısı SS (sarı), yarısı ss (yeşil) genotiplidir; grafik saf dölleri renklerine göre ayırmamaktadır.",2,
    "Yargının yanlış olduğunu yazıp ss genotipli yeşil tohumlu saf dölleri belirtmeyen cevap 1 puan.")])
# O11 — görüş değerlendirme
o(tip="gorus_degerlendirme",z="kolay",
k="Bir sınıf tartışmasında öğrenciler, saf döl uzun boylu ve saf döl kısa boylu bezelyelerin çaprazlanmasından oluşacak yavruları konuşuyor. Uzun boy geni (U), kısa boy genine (u) baskındır.\nEren: \"Yavruların hepsi orta boylu olur; çünkü iki atanın özellikleri karışır.\"\nBeren: \"Yavruların hepsi uzun boylu olur ama kısa boy genini de taşırlar.\"",
p=[("Hangi öğrencinin görüşü doğrudur? Yavruların genotipini yazarak açıklayınız.","Beren'in görüşü doğrudur. Yavruların hepsi Uu'dur; baskın U geni bulunduğu için uzun boyludurlar ve çekinik u genini taşırlar.",2,
    "Beren'i seçip genotipi yazmayan cevap 1 puan."),
   ("Eren'in görüşündeki yanılgıyı açıklayınız.","Bezelyede gövde uzunluğu bakımından özellikler karışmaz; melez bireyde baskın özellik tam olarak görülür, çekinik özellik saklı kalır.",2,
    "\"Karışmaz\" deyip baskın özelliğin görüldüğünü açıklamayan cevap 1 puan."),
   ("Beren'in görüşünü sınamak için yavrularla nasıl bir çaprazlama yapılabileceğini ve beklenen sonucu yazınız.","Yavrular kendi aralarında (ya da kısa boylu uu bitkilerle) çaprazlanır. Yavrular u taşıyorsa kendi aralarındaki çaprazlamada yaklaşık 1/4 (uu ile çaprazlamada 1/2) kısa boylu bitki çıkar.",3,
    "Uygun çaprazlamayı önerip beklenen oranı vermeyen cevap 2 puan; yalnız \"çaprazlarım\" diyen cevap 1 puan.")])
# O12 — deney tasarlatan (örneklem)
o(tip="deney_tasarimi",z="zor",
k="İpek, melez iki sarı tohumlu bezelyenin (Ss × Ss) çaprazlanmasından yalnız 8 tohum elde ediyor ve bunların 4'ünün yeşil olduğunu görünce \"Bu çaprazlamada yavruların yarısı yeşil olur.\" diyor. Sarı tohum yeşile baskındır.",
p=[("Bu çaprazlamada yeşil tohum için beklenen oranı yazınız ve İpek'in sonucunun bu orandan neden farklı çıkmış olabileceğini açıklayınız.","Beklenen oran 1/4'tür (8 tohumdan yaklaşık 2'si). Çaprazlama oranları olasılık bildirir; 8 gibi az sayıda tohumda şans eseri beklenenden farklı sonuçlar çıkabilir.",2,
    "Oranı doğru verip farkın nedenini tohum sayısının azlığına bağlamayan cevap 1 puan."),
   ("İpek'in sonucunu sınamak için tasarlayacağı yeni deneyde neleri değiştirmesi ve neleri aynı tutması gerektiğini yazınız.","Değiştirmesi gereken: tohum sayısını artırmak (ör. birkaç yüz tohum, birden çok bitkiden). Aynı tutması gereken: ataların genotipi (Ss × Ss), tozlaşmanın denetlenmesi, tohumların aynı koşullarda olgunlaştırılması.",3,
    "Tohum sayısını artırmayı yazıp sabit tutulacaklardan birini yazan cevap 2 puan; yalnız \"daha çok tohum\" diyen cevap 1 puan."),
   ("Yeni deneyde 400 tohum elde edilirse beklenen yeşil tohum sayısını bulunuz ve bu sonucu kullanarak İpek'in yargısını değerlendiriniz.","Yaklaşık 100 yeşil tohum beklenir; bu, yeşil oranının yarı değil dörtte bir olduğunu gösterir ve İpek'in yargısını çürütür.",2,
    "100 sonucunu bulup yargıyla ilişkilendirmeyen cevap 1 puan.")])
# O13 — karşılaştırma
CIZ["P50"]=kartlar([("1. çaprazlama",["Uzun × Kısa","UU × uu"]),("2. çaprazlama",["Uzun × Kısa","Uu × uu"]),("3. çaprazlama",["Uzun × Uzun","Uu × Uu"])],w=2.4,h=1.7,gen=(5.4,1.6))
o(tip="karsilastirma",z="orta",g="P50",
k="Bir tarım lisesinin sera defterinde gövde uzunluğu bakımından yapılacak üç çaprazlama kartlara yazılmıştır. Uzun boy geni (U), kısa boy genine (u) baskındır.",
p=[("Her çaprazlamada kısa boylu yavru oluşma olasılığını yazınız.","1. çaprazlama: 0 (%0). 2. çaprazlama: 1/2 (%50). 3. çaprazlama: 1/4 (%25).",3,
    "Üç olasılıktan ikisini doğru yazan cevap 2 puan; birini doğru yazan cevap 1 puan."),
   ("1. ve 2. çaprazlamalarda beklenen sonuçları, uzun boylu ataların oluşturduğu gametleri kullanarak karşılaştırınız.","Sonuçlar farklıdır. Fenotip aynı olsa da uzun boylu ataların genotipleri farklıdır: 1. çaprazlamada uzun ata UU'dur ve her yavruya U verir; 2. çaprazlamada Uu'dur ve gametlerinin yarısı u taşır.",2,
    "Genotiplerin farklı olduğunu söyleyip bunun gametlere etkisini açıklamayan cevap 1 puan."),
   ("Hangi çaprazlamanın yavrularında üç farklı genotip görülür? Genotipleri yazınız.","3. çaprazlama; UU, Uu ve uu.",2,
    "Çaprazlamayı doğru seçip genotiplerden birini eksik yazan cevap 1 puan.")])
# O14 — diğer canlılarda kalıtım
GEM["P51"]=("""Two panels side by side showing dog families in a garden, side view. Panel 1: two adult Labrador dogs, both with completely BLACK coats, stand behind four puppies; three puppies have BLACK coats and one puppy has a clearly YELLOW (light golden) coat. Panel 2: two adult Labrador dogs, both with YELLOW (light golden) coats, stand behind four puppies; ALL four puppies have YELLOW coats. Same breed and body shape in all dogs; puppies clearly smaller. No people, no text, no numbers.""",["1. aile","2. aile"])
o(tip="deney_yorumlama",z="orta",g="P51",
k="Bir köpek yetiştiricisi, aynı ırktan iki köpek ailesindeki yavruların tüy renklerini kaydediyor ve kalıtım konusunu işleyen bir sınıfa gözlemlerini anlatıyor.",
p=[("1. ailedeki gözleme göre siyah ve sarı tüy renginden hangisi çekiniktir? Gerekçesiyle yazınız.","Sarı tüy rengi çekiniktir; çünkü iki siyah ebeveynden sarı bir yavru doğmuştur. Bu, sarı geninin ebeveynlerde saklı (çekinik) olarak bulunduğunu gösterir.",2,
    "Sarı rengi çekinik olarak belirleyip gerekçeyi ebeveynlerde görülmemesine bağlamayan cevap 1 puan."),
   ("2. ailedeki yavruların hepsinin sarı olması 1. ailede ulaştığınız sonuçla uyumlu mudur? Açıklayınız.","Uyumludur. Sarı renk çekinik olduğuna göre sarı ebeveynler yalnız sarı genini taşır ve yavrulara yalnız bu geni aktarır; yavruların hepsi sarı olur.",2,
    "\"Uyumludur\" deyip çekinik özellikli ebeveynlerin yalnız çekinik gen aktardığını açıklamayan cevap 1 puan."),
   ("Bu gözlemlerden, bezelyelerle yapılan çaprazlamaların sonuçlarının başka canlılara genellenmesi hakkında ulaşılabilecek sonucu yazınız.","Karakterlerin atalardan yavrulara aktarımı yalnız bezelyede değil, köpek gibi başka canlılarda da benzer biçimde gerçekleşir; atalarda görülmeyen çekinik özellik yavrularda ortaya çıkabilir.",2,
    "Aktarımın başka canlılarda da benzer olduğunu söyleyip gözlemle ilişkilendirmeyen cevap 1 puan.")])
# O15 — baklalar
CIZ["P52"]=baklalar([("1",[("sarı",False)]*8),("2",[("sarı",False),("yeşil",False),("sarı",False),("yeşil",False),("yeşil",False),("sarı",False),("yeşil",False),("sarı",False)]),
                     ("3",[("sarı",False),("sarı",False),("yeşil",False),("sarı",False),("sarı",False),("sarı",False),("sarı",False),("yeşil",False)]),("4",[("yeşil",False)]*8)],gen=(4.6,3.0))
o(tip="veri_yorumlama",z="zor",g="P52",
k="Okul laboratuvarında dört farklı çaprazlamadan elde edilen birer bakla açılıp tohumlar incelenmiştir. Çaprazlamalar SS × ss, Ss × Ss, Ss × ss ve ss × ss'dir; ancak hangi baklanın hangi çaprazlamaya ait olduğu karışmıştır. Sarı tohum geni (S), yeşil tohum genine (s) baskındır.",
p=[("Baklaları tohumlarına bakarak çaprazlamalarla eşleştiriniz.","1: SS × ss (hepsi sarı). 2: Ss × ss (4 sarı, 4 yeşil). 3: Ss × Ss (6 sarı, 2 yeşil). 4: ss × ss (hepsi yeşil).",4,
    "Dört eşleştirmeden üçünü doğru yapan cevap 3 puan, ikisini doğru yapan 2 puan, birini doğru yapan 1 puan."),
   ("1. baklanın SS × SS çaprazlamasından değil SS × ss çaprazlamasından geldiğini yalnız tohumların rengine bakarak kesin söyleyebilir misiniz? Açıklayınız.","Hayır. İki çaprazlamada da bütün tohumlar sarı olur (SS ya da Ss); genotipler farklı olsa da renk aynı göründüğü için yalnız renge bakarak ayırt edilemez.",2,
    "\"Hayır\" deyip iki çaprazlamanın da yalnız sarı tohum verdiğini açıklamayan cevap 1 puan."),
   ("Tek bir baklaya bakarak çaprazlamanın oranı hakkında kesin yargıya varılıp varılamayacağını gerekçesiyle değerlendiriniz.","Varılamaz. Bir baklada az sayıda tohum vardır; oranlar olasılık bildirdiği için az sayıda tohumda beklenenden sapma olabilir. Güvenilir sonuç için çok sayıda baklanın tohumları sayılmalıdır.",2,
    "Tohum sayısının azlığını belirtip çok sayıda tohum sayılması gerektiğini yazmayan cevap 1 puan.")])
