KOD="F.8.2.3.1"; AD="Örneklerden yola çıkarak mutasyonu açıklar."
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
def cizgi_g(x,ys,etik,xl,yl,stil=("-o","-s"),ylim=None,gen=(5.4,3),renk=("#c62828","#1565c0"),iki_eksen=False):
    def f(ax):
        if iki_eksen:
            ax.plot(x,ys[0],stil[0],c=renk[0],label=etik[0]); ax.set_ylabel(etik[0],color=renk[0])
            a2=ax.twinx(); a2.plot(x,ys[1],stil[1],c=renk[1],label=etik[1]); a2.set_ylabel(etik[1],color=renk[1])
            a2.spines[["top"]].set_visible(False); a2.set_ylim(0,max(ys[1])*1.25); ax.set_ylim(0,max(ys[0])*1.25)
        else:
            for y,e,s_,c in zip(ys,etik,stil,renk): ax.plot(x,y,s_,c=c,label=e)
            ax.legend(fontsize=9,frameon=False); ax.set_ylabel(yl)
            if ylim: ax.set_ylim(*ylim)
        ax.set_xticks(x); ax.set_xlabel(xl); ax.grid(alpha=.3); ax.spines[["top"]].set_visible(False)
        if not iki_eksen: ax.spines[["right"]].set_visible(False)
    return (f,gen)
BZ={"A":"#66bb6a","T":"#ef5350","G":"#ffca28","C":"#42a5f5"}
def dna_dizi(diziler,vurgu=(),gen=(5.6,2.0),lejant=True):
    """diziler: [(etiket, "ATGC...")]; vurgu: [(satır, sütun)] kesik çerçeve."""
    def f(ax):
        n=len(diziler); L=max(len(d) for _,d in diziler)
        for i,(et,d) in enumerate(diziler):
            y=(n-1-i)*1.0
            ax.text(-.25,y+.35,et,ha="right",va="center",fontsize=9.5,weight="bold")
            for j,b in enumerate(d):
                ax.add_patch(mp.FancyBboxPatch((j*.72,y),.6,.7,boxstyle="round,pad=.02,rounding_size=.1",fc=BZ[b],ec="#333",lw=1))
                ax.text(j*.72+.3,y+.35,b,ha="center",va="center",fontsize=11,weight="bold")
                if (i,j) in vurgu: ax.add_patch(mp.Rectangle((j*.72-.08,y-.08),.76,.86,fc="none",ec="#c62828",lw=2,ls="--"))
        if lejant:
            for k,(b,ad) in enumerate((("A","Adenin"),("T","Timin"),("G","Guanin"),("C","Sitozin"))):
                ax.add_patch(mp.Rectangle((k*2.2,-.95),.35,.35,fc=BZ[b],ec="#333")); ax.text(k*2.2+.45,-.78,b+": "+ad,va="center",fontsize=9)
        ax.set_xlim(-3.2,max(L*.72,8.6)+.1); ax.set_ylim(-1.2 if lejant else -.2,n-.1); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def kromozom_seti(gruplar,gen=(5.8,2.2),baslik=""):
    """gruplar: [(etiket, adet, boy, vurgu_mu)] — homolog kromozom grupları."""
    def f(ax):
        x=0
        for et,adet,boy,vur in gruplar:
            for k in range(adet):
                xx=x+k*.42
                ax.add_patch(mp.FancyBboxPatch((xx,0),.26,boy,boxstyle="round,pad=.02,rounding_size=.12",fc="#b39ddb" if not vur else "#ef9a9a",ec="#4527a0",lw=1))
                ax.add_patch(mp.Rectangle((xx,boy*.62),.26,.06,fc="#4527a0",ec="none"))
            if vur: ax.add_patch(mp.Rectangle((x-.15,-.15),adet*.42+.12,boy+.3,fc="none",ec="#c62828",lw=1.8,ls="--"))
            ax.text(x+(adet*.42-.16)/2,-.3,et,ha="center",va="top",fontsize=9)
            x+=adet*.42+.55
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.set_xlim(-.3,x); ax.set_ylim(-.8,max(g[2] for g in gruplar)+.35); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def akis2(satirlar,gen=(6,2.6),fs=9,w=2.4):
    """satirlar: [[kutu metinleri...], ...] her satır soldan sağa oklarla bağlı."""
    def f(ax):
        for i,sat in enumerate(satirlar):
            y=-i*1.6
            for j,tx in enumerate(sat):
                _kt(ax,j*(w+.9),y,tx,w=int(w*7.5),fs=fs,fc="#fff8e1" if j==0 else "#e3f2fd",ec="#8d6e63" if j==0 else "#1565c0")
                if j<len(sat)-1: _ok(ax,(j*(w+.9)+w/2+.08,y),((j+1)*(w+.9)-w/2-.08,y))
        m=max(len(s_) for s_ in satirlar)
        ax.set_xlim(-w/2-.2,(m-1)*(w+.9)+w/2+.2); ax.set_ylim(-1.6*(len(satirlar)-1)-.8,.8); ax.axis("off")
    return (f,gen)
CIZ={}; GEM={}; T=[]; O=[]
def t(**k): T.append(k)
def o(**k): O.append(k)

# ===================== TEST =====================
# 1
CIZ["P01"]=dna_dizi([("Ebeveyn","ATGCCTGAA"),("Yavru","ATGCATGAA")])
t(tip="model_benzetme",kalip="görselli",z="kolay",g="P01",
k="Biyoloji kulübü, bir genin bir bölümündeki baz dizilişini renkli kartlarla modelliyor. Modelde bir ebeveynden ve onun yavrusundan alınan aynı gen bölümü alt alta dizilmiştir.\n\n**Kulübün modelindeki iki dizi karşılaştırıldığında yavruda görülen durum aşağıdakilerden hangisidir?**",
s=["Bir bazın değişmesiyle DNA'da kalıcı bir değişiklik, yani mutasyon oluşmuştur.",
   "Dizide yeni bir baz eklenmiş ve gen uzamıştır.",
   "Dizideki bazlardan biri silinmiş ve gen kısalmıştır.",
   "İki dizi birbirinin aynısıdır; herhangi bir değişiklik yoktur."],
cel=[None,"İki dizide de dokuz baz vardır; baz sayısı artmamıştır.",
     "İki dizinin baz sayıları eşittir; eksilen baz yoktur.",
     "Beşinci bazlar farklıdır: ebeveynde C, yavruda A bulunur."],
coz="Modelde iki dizinin de dokuz bazı vardır ve bazlar soldan sağa karşılaştırıldığında yalnız beşinci baz farklıdır: ebeveynde sitozin (C), yavruda adenin (A) bulunur. DNA'nın baz dizilişinde meydana gelen bu kalıcı değişikliğe mutasyon denir. B ve C seçenekleri baz sayısının değiştiğini varsayar; oysa sayılar eşittir, değişen bir bazın türüdür.")
# 2
CIZ["P02"]=sutun(["0","10","20","30"],[2,8,15,24],"Mutant koloni sayısı",renk="#ba68c8",xl="UV ışınına maruz kalma süresi (saniye)",gen=(4.8,3))
t(tip="deney_yorumlama",kalip="grafikli",z="orta",g="P02",
k="Bir mikrobiyoloji laboratuvarında aynı tür bakterilerle hazırlanan dört kap, morötesi (UV) ışına farklı sürelerde maruz bırakılıyor. Bir gün sonra kaplarda DNA'sı değişmiş (mutant) bakteri kolonileri sayılıyor.\n\n**Laboratuvarın grafiğine göre aşağıdaki yargılardan hangisine ulaşılabilir?**",
s=["UV ışınına maruz kalma süresi arttıkça mutant koloni sayısı artmıştır.",
   "Mutasyonlar yalnız UV ışınına maruz kalan bakterilerde oluşur.",
   "UV ışını bakterilerin hepsinde mutasyona neden olmuştur.",
   "UV ışınına maruz kalma süresi mutant koloni sayısını etkilememiştir."],
cel=[None,"Hiç ışın verilmeyen (0 saniye) kapta da 2 mutant koloni vardır; mutasyonlar kendiliğinden de oluşabilir.",
     "Grafik yalnız mutant koloni sayısını gösterir; bakterilerin hepsinin değiştiği söylenemez.",
     "Mutant koloni sayısı 2'den 24'e çıkmıştır; süre sonucu açıkça etkilemiştir."],
coz="Grafikte maruz kalma süresi 0, 10, 20 ve 30 saniye iken mutant koloni sayısı sırasıyla 2, 8, 15 ve 24'tür; süre arttıkça sayı artmıştır. Bu, UV ışınının mutasyona yol açabilen bir etken olduğunu gösterir. Işın verilmeyen kapta da 2 koloni bulunduğundan mutasyonların kendiliğinden de oluşabildiği anlaşılır; B seçeneği bu veriyi gözden kaçırır.")
# 3
CIZ["P03"]=cizgi_g([0,1,2,3,4],[[1,3,6,9,12]],["Meyve sineği yavruları"],"Ataların üreme organlarına uygulanan ışın dozu (birim)","Değişiklik görülen yavru (%)",stil=("-o",),ylim=(0,14),gen=(5.2,3))
t(tip="hipotez_sinama",kalip="grafikli",z="zor",g="P03",
k="Bir genetik laboratuvarında araştırmacılar \"Ataların üreme hücrelerine etki eden ışınlar, yavrularda kalıtsal değişikliklerin görülme sıklığını artırır.\" hipotezini sınıyor. Meyve sineklerinin üreme organlarına farklı dozlarda ışın uygulanıyor ve yavrular inceleniyor.\n\n**Grafikteki sonuçlar araştırmacıların hipotezi için ne gösterir?**",
s=["Hipotezi destekler; doz arttıkça değişiklik görülen yavruların yüzdesi artmıştır.",
   "Hipotezi çürütür; ışın uygulanmayan grupta da değişiklik görülen yavrular vardır.",
   "Hipotezi çürütür; değişiklik görülen yavruların yüzdesi en yüksek dozda bile %50'nin altındadır.",
   "Hipotez hakkında bilgi vermez; ışın yavrulara değil atalara uygulanmıştır."],
cel=[None,"Hipotez değişikliklerin yalnız ışınla oluştuğunu söylemez; sıklığın arttığını söyler. Doz 0'da %1 olması kendiliğinden mutasyonları gösterir.",
     "Hipotez sıklığın artacağını öne sürer; artışın belirli bir yüzdeye ulaşması gerekmez.",
     "Hipotez zaten atalara uygulanan ışının yavruları nasıl etkilediğini sorar; deney bunu sınamak için uygun kurulmuştur."],
coz="Grafikte doz 0'dan 4 birime çıktıkça değişiklik görülen yavruların yüzdesi %1'den %12'ye yükselmiştir; bu düzenli artış hipotezi destekler. Işın atalara uygulandığı hâlde değişikliğin yavrularda görülmesi, üreme hücrelerinde oluşan mutasyonların kalıtsal olduğunu gösterir. Doz 0'daki %1'lik değer kendiliğinden oluşan mutasyonlardır; hipotezle çelişmez.")
# 4
GEM["P04"]=("""One panel, a city park lawn in autumn with a large oak tree. Five red squirrels of the same species are visible on the grass and on the lower branches: four have normal reddish-brown fur and dark eyes, and one squirrel in the centre has completely WHITE fur and pinkish-red eyes (albino). All squirrels have the same body size and shape. A park bench in the background. No people, no text, no numbers.""",[])
t(tip="neden_sonuc",kalip="görselli",z="kolay",g="P04",
k="Doğa fotoğrafçısı Aslı, bir şehir parkında aynı türden sincapları fotoğraflarken aralarında farklı görünen bir sincap fark ediyor. Bir biyolog, bu sincabın vücudunda renk maddesi üretimini sağlayan genin değişmiş olduğunu söylüyor.\n\n**Fotoğraftaki farklı görünen sincabın bu özelliğinin nedeni aşağıdakilerden hangisidir?**",
s=["Renk maddesiyle ilgili gende oluşan bir mutasyon","Sonbaharda havanın soğumasıyla tüylerin açılması",
   "Sincabın parkta farklı besinlerle beslenmesi","Sincabın diğerlerinden daha yaşlı olması"],
cel=[None,"Diğer sincaplar aynı ortamdadır ve renkleri değişmemiştir; ayrıca biyolog genin değiştiğini belirtmiştir.",
     "Beslenme farkı gözün kırmızımsı görünmesine ve renk maddesinin hiç üretilmemesine yol açmaz; neden gendeki değişikliktir.",
     "Yaşlanma, renk maddesini üreten genin değişmesi anlamına gelmez."],
coz="Fotoğrafta aynı türden beş sincaptan dördü kızıl kahverengi, biri bembeyaz tüylü ve kırmızımsı gözlüdür. Biyoloğun belirttiği gibi bu sincapta renk maddesi üretimini sağlayan gen değişmiştir; DNA'daki bu kalıcı değişiklik bir mutasyondur ve albinizme yol açar. Diğer sincaplar aynı ortamda yaşadığı hâlde normal renkte olduğundan soğuk ya da beslenme gibi çevre etkileri bu farkı açıklamaz.")
# 5
CIZ["P05"]=akis2([["1. koyun: deri hücresinde mutasyon","Koyunun sırtında küçük renkli bir leke","Yavruları normal"],
                  ["2. koyun: yumurta hücresinde mutasyon","Koyunun kendisi normal","Bu yumurtadan gelişen yavruda yeni özellik"]],gen=(6,2.6),w=2.6)
t(tip="karsilastirma",kalip="görselli",z="orta",g="P05",
k="Bir hayvancılık fakültesinde iki koyunda gözlenen DNA değişiklikleri ve sonuçları akış şemasıyla gösteriliyor.\n\n**Akış şemasındaki iki koyun karşılaştırıldığında hangi sonuca ulaşılır?**",
s=["Mutasyonun yavrulara aktarılması, mutasyonun üreme hücresinde oluşmasına bağlıdır.",
   "Vücut hücrelerinde oluşan mutasyonlar yavruların hepsine aktarılır.",
   "Üreme hücresinde oluşan mutasyon, önce canlının kendisinde görülür.",
   "Mutasyonlar canlının yalnız dış görünüşünü değiştirir; kalıtsal değildir."],
cel=[None,"1. koyunun deri hücresindeki mutasyon yavrularına geçmemiştir; yavruları normaldir.",
     "2. koyunun kendisi normaldir; mutasyon yalnız o yumurtadan gelişen yavruda görülmüştür.",
     "2. koyunun yumurta hücresindeki mutasyon yavruya geçmiştir; üreme hücresindeki mutasyonlar kalıtsaldır."],
coz="Şemada 1. koyunun mutasyonu deri hücresinde oluşmuş, koyunun sırtında leke oluşturmuş ama yavrulara geçmemiştir. 2. koyunun mutasyonu yumurta hücresinde oluşmuş, koyunun kendisinde görülmemiş, bu yumurtadan gelişen yavruda yeni bir özellik ortaya çıkmıştır. Mutasyonun kalıtsal olup olmaması oluştuğu hücreye bağlıdır; yalnız üreme hücresindeki mutasyonlar yavrulara aktarılır.")
# 6
t(tip="olumsuz_kok",kalip="bağlam",z="kolay",
k="Sağlık bilgisi dersinde öğretmen, DNA'da kalıcı değişikliklere yol açabilen etkenleri tahtaya yazdırmak istiyor. Öğrenciler sırayla bir etken söylüyor.\n\n**Öğrencilerin söylediklerinden hangisi mutasyona yol açabilen etkenlere örnek <u>değildir</u>?**",
s=["Dengeli ve düzenli beslenme","Güneşten gelen morötesi (UV) ışınlar","Röntgen cihazından yayılan X ışınları","Sigara dumanındaki bazı kimyasal maddeler"],
cel=[None,"UV ışınları deri hücrelerinin DNA'sında değişikliğe yol açabilir.",
     "X ışınları yüksek enerjili ışınlardır; DNA'ya zarar verebilir.",
     "Sigara dumanındaki bazı kimyasallar DNA'da değişikliklere yol açabilir."],
coz="Morötesi (UV) ışınlar, X ışınları gibi radyasyon türleri ve sigara dumanındaki bazı kimyasal maddeler DNA'nın yapısını değiştirerek mutasyona yol açabilir. Dengeli ve düzenli beslenme ise vücudun sağlıklı kalmasına katkı sağlar; DNA'da kalıcı değişikliklere yol açan bir etken değildir.")
# 7
GEM["P06"]=("""One panel, a sunny beach in summer. A teenage girl sits on a towel under a large beach umbrella; she wears a wide-brimmed sun hat, sunglasses and a light long-sleeved shirt, and is applying sunscreen lotion from a tube to her arm. Next to her: a water bottle. The bright sun is visible in the upper corner of the sky. Other beachgoers far in the background. No text, no numbers, no logos on the tube.""",[])
t(tip="karar",kalip="görselli",z="kolay",g="P06",
k="Yaz tatilinde denize giden Defne'nin, güneşin en yakıcı olduğu öğle saatlerinde aldığı önlemler fotoğrafta görülüyor.\n\n**Defne'nin fotoğraftaki önlemleri almasının bilimsel açıdan en önemli nedeni aşağıdakilerden hangisidir?**",
s=["Güneşin UV ışınlarının deri hücrelerinin DNA'sında mutasyona yol açmasını önlemek",
   "Deri hücrelerindeki mutasyonların çocuklarına aktarılmasını kesin olarak engellemek",
   "Vücudunun güneşte ürettiği D vitaminini artırmak",
   "Terlemeyi azaltarak vücudundaki suyu korumak"],
cel=[None,"Deri hücresinde oluşan mutasyonlar zaten yavrulara aktarılmaz; önlemin amacı kişinin kendi deri sağlığıdır.",
     "Şapka, şemsiye ve güneş kremi deriye ulaşan ışığı azaltır; D vitamini üretimini artırmaz.",
     "Önlemlerin temel amacı su kaybını önlemek değil, deriyi UV ışınlarından korumaktır."],
coz="Fotoğrafta Defne şemsiyenin altında oturmakta, şapka, güneş gözlüğü ve uzun kollu giysi kullanmakta ve güneş kremi sürmektedir. Bu önlemler deriye ulaşan UV ışınlarını azaltır. UV ışınları deri hücrelerinin DNA'sında mutasyonlara yol açabilir ve bu da deri kanseri riskini artırır. B seçeneği çekicidir; ancak deri hücresindeki mutasyonlar kalıtsal değildir.")
# 8
CIZ["P07"]=kartlar([("Oya'nın notları",["1. Mutasyon, DNA'da meydana gelen kalıcı bir değişikliktir.","2. Mutasyonlar kendiliğinden de oluşabilir.","3. Deri hücresindeki mutasyonlar yavrulara aktarılır.","4. Mutasyonlar bütün canlılarda görülebilir."])],w=8.2,h=2.7,gen=(5.8,2.1),fs=9.5)
t(tip="hata_bulma",kalip="görselli",z="orta",g="P07",
k="Oya, mutasyon konusunu tekrar ederken dört bilgiyi not kâğıdına yazıyor. Öğretmeni notlardan birinin hatalı olduğunu söylüyor.\n\n**Oya'nın notlarındaki hatalı bilgi hangisidir?**",
s=["3. bilgi","1. bilgi","2. bilgi","4. bilgi"],
cel=[None,"Mutasyon DNA'nın yapısında meydana gelen kalıcı değişikliktir; bilgi doğrudur.",
     "Mutasyonlar hiçbir dış etken olmadan, DNA eşlenirken kendiliğinden de oluşabilir; bilgi doğrudur.",
     "Mutasyonlar bakterilerden bitkilere ve hayvanlara kadar bütün canlılarda görülebilir; bilgi doğrudur."],
coz="Deri hücresi bir vücut hücresidir; vücut hücrelerinde oluşan mutasyonlar yalnız o bireyi etkiler ve yavrulara aktarılmaz. Yavrulara yalnız üreme hücrelerinde (sperm ve yumurta) oluşan mutasyonlar geçer. Bu nedenle 3. bilgi hatalıdır. 2. bilgi, mutasyonun mutlaka bir dış etkenle oluşacağını düşünen öğrenciye yanlış gibi görünebilir.")
# 9
t(tip="onculu",kalip="öncüllü",z="orta",kurgu="KG18",
k="19. yüzyılda yaşamış bir bilim insanı, yirmiden fazla kuşak boyunca farelerin kuyruklarını kesmiş ve bu fareleri kendi aralarında çiftleştirmiştir. Her kuşakta doğan yavruların kuyrukları yine normal uzunlukta olmuştur. Bu deneyi okuyan Sarp, şu yargıları yazıyor:\n\nI. Kuyruğun kesilmesi farelerde bir mutasyona yol açmıştır.\nII. Kuyruğu kesilen farelerin kuyruk gelişimini sağlayan genleri değişmemiştir.\nIII. Kuyruksuzluk, üreme hücrelerindeki bir mutasyondan kaynaklansaydı yavrulara aktarılabilirdi.\n\n**Deneyin sonucu Sarp'ın yargılarından hangilerini destekler ya da onlarla uyumludur?**",
s=["Yalnız II","I ve II","I ve III","II ve III"],sira=True,dogru="II ve III",
cel=["III de uygundur; üreme hücrelerindeki gen değişiklikleri döllenmeyle yavrulara geçebilir.",
     "I uygun değildir; kuyruğun kesilmesi DNA'yı değiştirmez, yavruların kuyruklu doğması da bunu gösterir.",
     "I yanlıştır; kesilme sonucu oluşan kayıp bir yaralanmadır, DNA'daki kalıcı bir değişiklik değildir.",None],
coz="Yavruların hepsi normal kuyrukla doğduğuna göre kuyruk gelişimini sağlayan genler kesilme işleminden etkilenmemiştir (II). Mutasyon DNA'daki kalıcı değişikliktir; bir organın kesilmesi DNA'yı değiştirmez (I uygun değil). Kuyruksuzluğa bir gen değişikliği yol açsaydı ve bu değişiklik üreme hücrelerinde bulunsaydı yavrulara aktarılabilirdi (III). Canlıda görülen her değişikliğin mutasyon sayılması yaygın bir yanılgıdır.")
# 10
GEM["P08"]=("""One panel, close-up of a grey tabby mother cat lying on a blanket with four kittens in front of her. The mother cat's front paws are clearly visible and each front paw has an EXTRA toe (six toes instead of five, so the paws look wide like mittens). Of the four kittens, kitten 1 and kitten 3 also have clearly visible extra toes on their front paws; kitten 2 and kitten 4 have normal paws. All front paws facing the viewer so the toes can be counted. No people, no text, no numbers.""",["Anne kedi ve dört yavrusu"])
t(tip="varsayim",kalip="görselli",z="zor",g="P08",
k="Bir veteriner kliniğinde, ön patilerinde fazladan parmak bulunan bir kedi ile yavruları muayene ediliyor. Veteriner, bu özelliğin annenin atalarından birinin üreme hücresinde oluşan bir mutasyondan kaynaklandığını söylüyor.\n\n**Bu mutasyon, atadaki üreme hücresi yerine yalnız annenin pati derisindeki hücrelerde oluşmuş olsaydı fotoğraftaki yavrularda ne gözlenirdi?**",
s=["Yavruların hiçbirinde fazladan parmak görülmezdi.","Yavruların hepsinde fazladan parmak görülürdü.",
   "Yavruların yine yarısında fazladan parmak görülürdü.","Yalnız dişi yavrularda fazladan parmak görülürdü."],
cel=[None,"Vücut hücresindeki bir değişiklik yumurtalara geçmez; yavrular bu özelliği alamaz.",
     "Fotoğraftaki dağılım, özelliğin genlerle aktarılmasının sonucudur; deri hücresindeki mutasyon yavrulara geçmez.",
     "Vücut hücresindeki mutasyonun yavrulara aktarılması cinsiyete göre değişmez; hiçbir yavruya geçmez."],
coz="Fotoğrafta anne kedide ve dört yavrudan ikisinde fazladan parmak vardır; özellik genlerle yavrulara aktarılmıştır. Bunun mümkün olması, mutasyonun üreme hücresinde oluşup kuşaklar boyunca aktarılmasıyla açıklanır. Mutasyon yalnız pati derisi gibi vücut hücrelerinde oluşsaydı yumurta hücrelerine geçmez, yavruların hiçbirinde fazladan parmak görülmezdi.")
# 11
CIZ["P09"]=sutun(["Zararlı","Etkisiz","Yararlı"],[70,25,5],"Mutasyonların yüzdesi (%)",renk=["#e57373","#bdbdbd","#81c784"],ylim=82,gen=(4.4,3))
t(tip="veri_yorumlama",kalip="grafikli",z="orta",g="P09",
k="Bir genetik araştırma merkezi, incelediği çok sayıda mutasyonun canlıya etkisini temsilî verilerle grafikte özetliyor.\n\n**Grafiğe göre mutasyonlarla ilgili aşağıdakilerden hangisi söylenebilir?**",
s=["Mutasyonların çoğu zararlıdır; ancak etkisiz ya da yararlı olanları da vardır.",
   "Mutasyonların hepsi canlıya zarar verir.",
   "Mutasyonların yarıdan fazlası canlıya yarar sağlar.",
   "Zararlı mutasyonlar ile etkisiz mutasyonların sayısı eşittir."],
cel=[None,"Grafikte mutasyonların %25'i etkisiz, %5'i yararlıdır; hepsi zararlı değildir.",
     "Yararlı mutasyonların payı yalnız %5'tir.",
     "Zararlıların payı %70, etkisizlerin %25'tir; eşit değildir."],
coz="Grafikte mutasyonların %70'i zararlı, %25'i etkisiz ve %5'i yararlıdır. Buna göre mutasyonların çoğu canlıya zarar verir; ancak bir kısmı hiçbir etki göstermez, çok azı da canlıya yarar sağlar. B seçeneği \"mutasyon her zaman kötüdür\" yanılgısına dayanır.")
# 12
GEM["P10"]=("""One panel, a school laboratory bench seen from the front. Four identical transparent petri dishes with a pale yellow agar layer are lined up in a row; small white bacterial colonies are visible in all four. Above the row hangs a small bench lamp emitting violet ultraviolet light (shown as a violet glow). The FIRST dish on the left is completely wrapped in shiny aluminium foil so no light reaches it; the other three dishes are open to the lamp. Beside them: a digital timer and a pair of protective goggles. No people, no text, no numbers.""",["1","2","3","4"])
t(tip="deney_tasarimi",kalip="görselli",z="orta",g="P10",
k="Elif, UV ışınının bakterilerde mutasyon oluşturup oluşturmadığını araştırmak için dört petri kabı hazırlıyor. 2, 3 ve 4 numaralı kapları farklı sürelerde UV lambasının altında bekletecek; 1 numaralı kabı ise düzenekteki gibi hazırlıyor.\n\n**Elif'in düzeneğinde 1 numaralı kabın görevi aşağıdakilerden hangisidir?**",
s=["Kendiliğinden oluşan mutasyonları göstererek karşılaştırma sağlamak",
   "Bakterilerin UV ışınından daha çok etkilenmesini sağlamak",
   "Kaptaki bakterilerin sayısını artırarak sonucu hızlandırmak",
   "Deneyde bağımlı değişkenin ölçülmesini engellemek"],
cel=[None,"Folyo ışığı engeller; bakteriler ışından daha az değil, hiç etkilenmez.",
     "Folyonun bakteri sayısını artırmak gibi bir görevi yoktur.",
     "1. kapta da mutant koloniler sayılacaktır; bağımlı değişken bu kapta da ölçülür."],
coz="Düzenekte 1 numaralı kap alüminyum folyoyla tamamen sarılmıştır; bu kaba UV ışını ulaşmaz. Bu kap kontrol grubudur: ışın almadığı hâlde içinde oluşan mutant koloniler, kendiliğinden oluşan mutasyonların sayısını gösterir. Diğer kaplardaki koloni sayıları bununla karşılaştırılınca UV ışınının etkisi ayırt edilebilir.")
# 13
CIZ["P11"]=kromozom_seti([("19",2,1.0,False),("20",2,.95,False),("21",3,.8,False),("22",2,.8,False),("X",2,1.4,False)],gen=(5,2.0))
t(tip="model_benzetme",kalip="görselli",z="zor",g="P11",
k="Bir genetik laboratuvarında Down sendromlu bir çocuğun hücresindeki kromozomların bir bölümü sıralanarak modellenmiştir. Model, kromozomları numaralarına göre gruplar hâlinde göstermektedir; insanda normal bir vücut hücresinde 46 kromozom bulunur.\n\n**Kromozom modeline göre bu çocuğun hücrelerindeki durum için aşağıdakilerden hangisi doğrudur?**",
s=["21. kromozomdan üç tane bulunduğu için hücrede 47 kromozom vardır; bu bir mutasyondur.",
   "21. kromozomdan bir tane eksik olduğu için hücrede 45 kromozom vardır; bu bir mutasyondur.",
   "X kromozomundan iki tane bulunduğu için hücrede 48 kromozom vardır; bu bir modifikasyondur.",
   "Kromozomların hepsi çift hâlindedir; hücrede kromozom sayısı bakımından bir değişiklik yoktur."],
cel=[None,"Modelde 21. grupta üç kromozom vardır; eksik değil fazla kromozom bulunur.",
     "İki X kromozomu bir kızda olağan durumdur; kromozom sayısını 48 yapmaz.",
     "Modeldeki 21. grupta çift değil üç kromozom bulunmaktadır."],
coz="Modelde 19, 20 ve 22. kromozomlar ikişer tanedir; 21. grupta ise üç kromozom vardır. Normalde 46 olan kromozom sayısı bu fazla kromozomla 47'ye çıkar. Kromozom sayısındaki bu kalıcı değişiklik bir mutasyondur ve Down sendromuna yol açar. C seçeneğindeki iki X kromozomu kız bireylerde olağandır; değişiklik 21. kromozom grubundadır.")
# 14
t(tip="surec_siralama",kalip="bağlam",z="orta",kurgu="KG17",
k="Bir tarım enstitüsü, kısa saplı ve rüzgârda yatmayan yeni bir arpa çeşidini mutasyondan yararlanarak geliştiriyor. Enstitünün tanıtım yazısındaki adımlar baskı sırasında karışmıştır.\nK: Seçilen bitkilerin tohumları ekilip kısa saplı olma özelliğinin yavrularda da görülüp görülmediğine bakılır.\nL: Arpa tohumlarına belirli dozda gama ışını uygulanır.\nM: Özelliğin kuşaklar boyunca korunduğu bitkilerin tohumları çiftçilere dağıtılır.\nN: Işın uygulanan tohumlardan yetişen bitkiler arasından kısa saplı olanlar seçilir.\n\n**Enstitünün yeni çeşidi geliştirirken izlediği yol hangi sırayla ilerler?**",
s=["L, N, K, M","L, K, N, M","N, L, K, M","L, N, M, K"],
cel=[None,"K'de \"seçilen bitkilerin\" tohumları ekilir; seçim yapılan N basamağı bundan önce gelmelidir.",
     "Kısa saplı bitkiler ışın uygulanan tohumlardan yetişenler arasından seçilir; ışın uygulaması önce yapılır.",
     "Özelliğin yavrulara aktarıldığı görülmeden dağıtım yapılmaz; kısalık çevre koşullarından da kaynaklanmış olabilir."],
coz="Önce tohumlara gama ışını uygulanarak mutasyon oluşma olasılığı artırılır (L). Mutasyonlar rastlantısal olduğundan yetişen bitkiler arasından istenen özelliği gösterenler seçilir (N). Kısalığın genlerden mi çevreden mi kaynaklandığını anlamak için bu bitkilerin yavruları incelenir (K). Özelliğin aktarıldığı görülünce tohumlar çiftçilere verilir (M). D seçeneği, kısa görünen her bitkiyi mutant sayarak sınama basamağını sona bırakır.")
# 15
t(tip="gorus_degerlendirme",kalip="bağlam",z="kolay",kurgu="KG12",
k="Bir filmde laboratuvardaki kazada radyasyona maruz kalan genç, birkaç saniye içinde duvarlara tırmanma gücü kazanıyor. Filmden çıkan üç arkadaş bu sahneyi tartışıyor.\nEge: \"Radyasyon DNA'yı değiştirebilir ama hangi genin nasıl değişeceği önceden belirlenemez.\"\nSıla: \"Radyasyon, canlının o anda ihtiyaç duyduğu özelliği kazandıran mutasyonları oluşturur.\"\nArda: \"Radyasyon alan bir kişinin bütün hücrelerinde aynı mutasyon oluşur.\"\n\n**Film sahnesini değerlendiren arkadaşlardan hangisinin sözü bilimsel olarak doğrudur?**",
s=["Yalnız Ege","Yalnız Arda","Ege ve Sıla","Sıla ve Arda"],
cel=[None,"Radyasyon hücrelerin DNA'sında farklı yerlerde değişiklik oluşturabilir; bütün hücrelerde aynı mutasyon beklenmez.",
     "Sıla yanılmaktadır; mutasyonlar canlının ihtiyacına göre değil, rastlantısal olarak ortaya çıkar.",
     "İki söz de yanlıştır; mutasyonlar ne ihtiyaca göre oluşur ne de her hücrede aynıdır."],
coz="Radyasyon mutasyona yol açabilen bir etkendir ancak DNA'nın neresinin değişeceği rastlantıya bağlıdır; Ege'nin sözü doğrudur. Mutasyonlar canlının ihtiyaç duyduğu özelliği kazandırmak için oluşmaz ve her hücrede farklı olabilir. Radyasyonun yol açtığı mutasyonların çoğu zararlı ya da etkisizdir. Filmdeki gibi bir anda yararlı bir güç kazanılması bilimsel bilgiyle uyuşmaz.")
# 16
t(tip="dy_dizi",kalip="bağlam",z="orta",
k="Kaan, mutasyon konusunun sonunda kendini değerlendirmek için aşağıdaki ifadeleri doğru (D) ya da yanlış (Y) olarak işaretleyecek.\n\n• Üreme hücresinde oluşan bir mutasyon yavruya aktarılabilir.\n• Güneşte yanan deri hücresindeki mutasyon çocuklara geçer.\n• Down sendromu, kromozom sayısındaki bir değişiklikle ilgilidir.\n• Mutasyonlar yalnız insanlarda görülür.\n\n**Kaan'ın ifadeleri yukarıdan aşağıya doğru işaretlemesi hangisi olmalıdır?**",
s=["D, Y, D, Y","D, D, D, Y","Y, Y, D, D","D, Y, Y, Y"],
cel=[None,"Deri hücresi vücut hücresidir; buradaki mutasyon çocuklara geçmez.",
     "Üreme hücresindeki mutasyonlar yavrulara geçebilir; ayrıca mutasyonlar bütün canlılarda görülür.",
     "Down sendromunda 21. kromozomdan bir fazla bulunur; üçüncü ifade doğrudur."],
coz="Üreme hücresinde oluşan mutasyon, bu hücrenin katıldığı döllenmeyle yavruya geçebilir (D). Deri hücresi vücut hücresidir; buradaki mutasyon yalnız kişiyi etkiler (Y). Down sendromu 21. kromozomdan üç tane bulunmasıyla, yani kromozom sayısındaki bir değişiklikle ilgilidir (D). Mutasyonlar bütün canlılarda görülebilir (Y).")
# 17
CIZ["P12"]=agac(["Mutasyon, DNA'da meydana gelen kalıcı bir değişikliktir.",
  "Vücut hücresindeki mutasyonlar yavrulara aktarılır.","Mutasyonlar yalnız insanlarda görülür.",
  "Mutasyonların hepsi canlıya zarar verir.","X ışınları mutasyona yol açabilir.",
  "Mutasyonlar kendiliğinden oluşamaz.","Albinizm bir mutasyon örneğidir."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P12",kurgu="KG4",
 k="Röntgen bölümünde çalışan iki teknisyen, dinlenme odasındaki dergide bulunan dallanmış ağacı ayrı ayrı çözüyor. Ceylin 4. çıkışa, Mert Ali 1. çıkışa ulaşıyor.\n\n**İki teknisyenin yolları hangi ifadede ayrılmıştır ve o ifadeyi doğru değerlendiren kimdir?**",
 s=["Vücut hücresindeki mutasyonlar ifadesi – Ceylin",
 "Vücut hücresindeki mutasyonlar ifadesi – Mert Ali",
 "X ışınları ifadesi – Ceylin",
 "Mutasyonların hepsinin zararlı olması ifadesi – Mert Ali"],
 cel=[None,
 "Ayrılma yeri doğrudur, ama vücut hücresindeki mutasyonların yavruya geçtiği sanılmıştır.",
 "X ışınları ifadesine yalnız Ceylin gelmiştir; yollar daha önce ayrılmıştır, üstelik Ceylin orada yanılmıştır.",
 "Bu kutuya yalnız Mert Ali gelmiştir; zararsız mutasyonlar da olduğu için D kararı hatalıdır."],
 coz="4. çıkışın yolu D, Y, Y; 1. çıkışın yolu D, D, D'dir. İkisi mutasyonun tanımında birleşmiş, \"Vücut hücresindeki mutasyonlar yavrulara aktarılır.\" ifadesinde ayrılmıştır. Yavruya yalnız üreme hücrelerindeki mutasyonlar geçebilir; Y diyen Ceylin burada doğru karar vermiştir. Ceylin'in X ışınlarıyla ilgili sonraki hatası bu sonucu değiştirmez.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 18
GEM["P13"]=("""One panel, a hospital X-ray room, side view. A teenage patient stands in front of an upright chest X-ray panel. The patient wears a heavy dark-grey lead apron that covers the lower abdomen and pelvis (the area of the reproductive organs). The radiographer stands in a separate small control area behind a protective wall with a lead-glass window, pressing a button on the control panel. A yellow-black radiation warning trefoil symbol (the standard three-blade symbol, without any text) hangs on the door. No other text, no numbers.""",[])
t(tip="neden_sonuc",kalip="görselli",z="orta",g="P13",
k="Göğüs röntgeni çekilecek bir hastaya, görüntülenecek bölge göğsü olduğu hâlde karnının alt kısmını ve kalçasını örten kurşun bir önlük giydiriliyor. Görevli ise çekim sırasında odadaki koruyucu duvarın arkasına geçiyor.\n\n**Röntgen odasında hastaya kurşun önlüğün bu bölgeyi örtecek biçimde giydirilmesinin en önemli nedeni aşağıdakilerden hangisidir?**",
s=["Üreme hücrelerini X ışınlarının yol açabileceği mutasyonlardan korumak",
   "Hastanın vücut ısısının çekim sırasında düşmesini engellemek",
   "Röntgen görüntüsünün daha net çıkmasını sağlamak",
   "X ışınlarının göğüs bölgesine ulaşmasını tamamen engellemek"],
cel=[None,"Kurşun önlük ısı yalıtımı için değil, ışınlardan korunmak için kullanılır.",
     "Önlük görüntülenen bölgeyi değil, görüntülenmeyen bölgeyi örter; görüntü netliğiyle ilgisi yoktur.",
     "Göğüs görüntülenecek bölgedir; önlük göğsü değil, karnın alt kısmını örtmektedir."],
coz="Görselde kurşun önlük, görüntülenecek göğüs bölgesini değil, üreme organlarının bulunduğu karnın alt kısmını ve kalçayı örtmektedir. X ışınları DNA'da mutasyonlara yol açabilir; üreme hücrelerinde oluşan mutasyonlar ileride çocuklara aktarılabileceği için bu bölge özellikle korunur. Görevlinin koruyucu duvarın arkasına geçmesi de tekrarlanan ışın almadan korunmak içindir.")
# 19
CIZ["P14"]=tablo(["Olay","Değişikliğin\noluştuğu hücre"],[["K: Güneşte uzun süre kalan\nbirinin derisinde leke oluşması","Deri hücresi"],["L: Bir babanın spermindeki gen değişikliği","Sperm hücresi"],["M: Bir annenin yumurtasındaki\nkromozom değişikliği","Yumurta hücresi"],["N: Sigara içen birinin akciğer\nhücrelerindeki değişiklik","Akciğer hücresi"]],gen=(5.6,2.6))
t(tip="karsilastirma",kalip="tablolu",z="orta",g="P14",
k="Bir genetik ders kitabında, DNA'da değişiklik oluşan dört olay ve değişikliğin oluştuğu hücreler tabloyla verilmiştir.\n\n**Kitaptaki tabloya göre hangi olaylardaki değişiklikler yavrulara aktarılabilir?**",
s=["L ve M","K ve N","K, L ve M","Yalnız M"],
cel=[None,"Deri ve akciğer hücreleri vücut hücresidir; bu hücrelerdeki değişiklikler yavrulara aktarılmaz.",
     "K'deki değişiklik deri hücresindedir; yalnız kişinin kendisini etkiler.",
     "Sperm hücresi de bir üreme hücresidir; L'deki değişiklik de yavruya aktarılabilir."],
coz="Yavruya yalnız döllenmeye katılan üreme hücrelerindeki değişiklikler aktarılır. Tabloda L'deki değişiklik sperm, M'deki yumurta hücresinde oluşmuştur; bu ikisi yavruya geçebilir. K'deki deri ve N'deki akciğer hücreleri vücut hücresidir; buralardaki mutasyonlar kişinin sağlığını etkileyebilir ama çocuklara geçmez. D seçeneği sperm hücresinin de üreme hücresi olduğunu gözden kaçırır.")
# 20
GEM["P15"]=("""Two panels side by side, each showing a transparent laboratory vial with a foam stopper containing about eight fruit flies (Drosophila) drawn large enough to see details. Panel 1: all flies have RED eyes and normal long, flat, straight wings. Panel 2: the flies come from parents that were exposed to X-rays; about half of the flies have WHITE eyes instead of red, and some have small, crumpled, curly wings; the rest look normal with red eyes and straight wings. Same vial size and fly size in both panels. No text, no numbers.""",["1. tüp","2. tüp"])
t(tip="deney_yorumlama",kalip="görselli",z="zor",g="P15",
k="Bir üniversite laboratuvarında meyve sinekleri iki gruba ayrılıyor. 1. tüpteki sineklerin atalarına hiçbir işlem yapılmamış, 2. tüpteki sineklerin atalarının üreme organlarına X ışını uygulanmıştır. Tüplerdeki yavru sinekler büyüteçle inceleniyor.\n\n**Tüplerdeki yavru sineklere göre aşağıdaki yargılardan hangisine ulaşılabilir?**",
s=["Atalarının üreme organlarına uygulanan X ışınları, yavrularda kalıtsal değişikliklere yol açmıştır.",
   "X ışınları yalnız ışın uygulanan sineklerin kendisini etkiler; yavrulara etkisi olmaz.",
   "X ışınları bütün yavruların göz rengini ve kanat şeklini değiştirmiştir.",
   "Tüplerdeki farklılıklar sineklerin farklı besinlerle beslenmesinden kaynaklanır."],
cel=[None,"2. tüpteki yavruların bir kısmında beyaz göz ve kıvrık kanat görülmüştür; ışının etkisi yavrulara geçmiştir.",
     "2. tüpteki sineklerin bir kısmı normal kırmızı gözlü ve düz kanatlıdır; değişiklik bütün yavrularda görülmemiştir.",
     "Deneyde iki grup arasındaki tek fark atalara X ışını uygulanmasıdır; beslenmeyle ilgili bir bilgi yoktur."],
coz="1. tüpteki bütün yavrular kırmızı gözlü ve düz kanatlıdır; 2. tüpteki yavruların bir kısmında beyaz göz ve kıvrık kanat vardır. İki grup arasındaki fark atalara X ışını uygulanmasıdır. Işın atalara uygulandığı hâlde değişikliğin yavrularda görülmesi, üreme hücrelerinde mutasyon oluştuğunu ve bu mutasyonların kalıtsal olarak aktarıldığını gösterir. C seçeneği \"bütün\" ifadesiyle görüntüdeki normal yavruları yok sayar.")
# 21
CIZ["P16"]=tablo(["Tohum\ngrubu","Gama ışını\ndozu","Çimlenen\nfide","Yapraklarında anormallik\ngörülen fide"],[["1","Yok","100","1"],["2","Düşük","98","9"],["3","Orta","95","22"],["4","Yüksek","90","41"]],gen=(5.8,2.0))
t(tip="hipotez_sinama",kalip="tablolu",z="orta",g="P16",
k="Bir ziraat araştırma enstitüsünde \"Tohumlara uygulanan gama ışını dozu arttıkça fidelerde DNA değişikliklerinden kaynaklanan anormallikler artar.\" hipotezi sınanıyor. Dört grup tohum farklı dozlarda ışınlanıp ekiliyor.\n\n**Tablodaki sonuçlar enstitünün hipotezi için ne gösterir?**",
s=["Hipotezi destekler; doz arttıkça anormallik görülen fide sayısı 1'den 41'e çıkmıştır.",
   "Hipotezi çürütür; ışın verilmeyen grupta da bir fidede anormallik görülmüştür.",
   "Hipotezi çürütür; doz arttıkça çimlenen fide sayısı azalmıştır.",
   "Hipotez hakkında bilgi vermez; her grupta farklı sayıda fide çimlenmiştir."],
cel=[None,"Işınsız gruptaki tek anormal fide kendiliğinden oluşan bir mutasyonla açıklanabilir; hipotez artışı sınar.",
     "Çimlenen fidelerin azalması hipotezle çelişmez; hipotez anormallik sayısıyla ilgilidir.",
     "Çimlenen fide sayıları birbirine yakındır (90-100); anormallikteki artış bu farkla açıklanamayacak kadar büyüktür."],
coz="Tabloda doz yokken 100 fidenin 1'inde, düşük dozda 98'in 9'unda, orta dozda 95'in 22'sinde, yüksek dozda 90'ın 41'inde anormallik görülmüştür. Doz arttıkça anormal fide sayısı da oranı da belirgin biçimde artmıştır; bu sonuç hipotezi destekler. Işın verilmeyen gruptaki tek anormal fide, mutasyonların kendiliğinden de oluşabildiğini gösterir; hipotezi çürütmez.")
# 22
t(tip="varsayim",kalip="bağlam",z="orta",
k="Atmosferdeki ozon tabakası, güneşten gelen morötesi (UV) ışınların büyük bölümünü tutarak yeryüzüne ulaşmasını engeller. Bir belgeselde ozon tabakasının inceldiği bölgelerden söz ediliyor.\n\n**Ozon tabakası tamamen ortadan kalksaydı yeryüzündeki canlılar için aşağıdakilerden hangisi beklenirdi?**",
s=["Canlıların hücrelerinde UV ışınlarının yol açtığı mutasyonlar artardı.",
   "Canlılarda mutasyonlar tamamen ortadan kalkardı.",
   "UV ışınları yalnız bitkileri etkiler, hayvanlarda bir değişiklik olmazdı.",
   "Canlıların DNA'ları güneş ışığına karşı kendiliğinden dayanıklı hâle gelirdi."],
cel=[None,"Ozonun kalkması UV ışınlarının artması demektir; UV mutasyon etkenidir, mutasyonlar azalmaz artar.",
     "UV ışınları bütün canlıların DNA'sına zarar verebilir; yalnız bitkileri etkilemez.",
     "DNA kısa sürede kendiliğinden dayanıklı hâle gelmez; artan UV daha çok hasara yol açar."],
coz="Ozon tabakası UV ışınlarının büyük bölümünü tutar. Bu tabaka ortadan kalksaydı yeryüzüne ulaşan UV ışınları artar ve canlıların hücrelerinde, özellikle ışığa açık deri gibi dokularda, DNA'da kalıcı değişiklikler daha sık oluşurdu. UV ışını bütün canlıların DNA'sını etkileyebilir; C seçeneği bu etkiyi tek gruba indirger.")
# 23
GEM["P17"]=("""One panel, a vegetable field on a sunny day. A middle-aged farmer sprays pesticide from a backpack sprayer onto tomato plants; a fine mist of spray drifts around him and toward his face. The farmer wears an ordinary short-sleeved T-shirt, shorts and sandals, with NO mask, NO gloves and NO goggles. Next to the field edge stands a plastic pesticide canister with a skull-and-crossbones style hazard pictogram (no words). No text, no numbers.""",[])
t(tip="karar",kalip="görselli",z="kolay",g="P17",
k="Bir ziraat mühendisi, köyde tarlasına her yıl uzun saatler boyunca tarım ilacı püskürten bir çiftçiyi fotoğraftaki gibi çalışırken görüyor. Bazı tarım ilaçlarının içindeki kimyasalların DNA'da değişikliklere yol açabildiğini biliyor.\n\n**Mühendisin çiftçiye vereceği en uygun öneri aşağıdakilerden hangisidir?**",
s=["İlaçlama sırasında maske, eldiven, gözlük ve vücudunu örten koruyucu giysi kullanması",
   "İlaçlamayı daha sık ama daha kısa sürelerde yapması",
   "İlacı püskürttükten hemen sonra güneşte kalarak üzerindeki ilacı kurutması",
   "İlaçlama yaparken kısa kollu ve ince giysiler giyerek terlemeyi azaltması"],
cel=[None,"İlaçlamayı sıklaştırmak kimyasala maruz kalma süresini azaltmaz; korunmasız temas devam eder.",
     "Güneşte kalmak ilacı vücuttan uzaklaştırmaz; ayrıca UV ışınları da ek bir etkendir.",
     "Fotoğraftaki kısa kollu giysiler cildi kimyasala açık bırakır; sorun tam da budur."],
coz="Fotoğrafta çiftçi kısa kollu tişört, şort ve sandaletle, maske, eldiven ve gözlük olmadan ilaçlama yapmaktadır; püskürtülen damlacıklar yüzüne ve derisine ulaşmaktadır. Bazı tarım ilaçlarındaki kimyasallar mutasyona yol açabildiği için çiftçinin solunum ve deri yoluyla bu maddelere maruz kalmasını önlemesi gerekir. En uygun öneri koruyucu donanım kullanmasıdır.")
# 24
CIZ["P18"]=kartlar([("1. kart",["Gözlerinde ve tüylerinde","renk maddesi olmayan","albino bir tavşan"]),("2. kart",["21. kromozomdan","üç tane taşıyan","bir birey"]),("3. kart",["Yazın güneşte kalınca","derisi bronzlaşan","bir çocuk"]),("4. kart",["Alyuvarları orak biçimli","olan, kalıtsal kan","hastalığı taşıyan biri"])],w=2.9,h=2.25,gen=(5.4,3.7),ncol=2)
t(tip="olumsuz_kok",kalip="görselli",z="zor",g="P18",
k="Fen bilimleri öğretmeni dört durumu kartlara yazıp öğrencilerinden mutasyon örneklerini ayırmalarını istiyor.\n\n**Öğretmenin kartlarındaki durumlardan hangisi bir mutasyon örneği <u>değildir</u>?**",
s=["3. kart","1. kart","2. kart","4. kart"],
cel=[None,"Albinizm, renk maddesi üretimini sağlayan gendeki değişiklikten kaynaklanır; mutasyon örneğidir.",
     "Kromozom sayısının 47'ye çıkması (Down sendromu) bir mutasyondur.",
     "Orak hücre anemisi, bir gendeki baz değişikliğinden kaynaklanan kalıtsal bir hastalıktır; mutasyon örneğidir."],
coz="Albinizm, Down sendromu ve orak hücre anemisi DNA'da ya da kromozomlarda meydana gelen kalıcı değişikliklerden kaynaklanır; bunlar mutasyon örnekleridir. Güneşte bronzlaşma ise deri hücrelerinin güneş ışığına tepki olarak daha çok renk maddesi üretmesidir; DNA'nın yapısı değişmez ve güneşten uzak kalınca bronzluk geçer. Bu nedenle 3. kart mutasyon örneği değildir.")
# 25
CIZ["P19"]=tablo(["Grup","İncelenen kişi","Akciğer hücrelerinde DNA hasarı\n(100 hücrede ortalama)"],[["Sigara içmeyen","200","2"],["Günde 10 sigara","200","7"],["Günde 20 sigara","200","13"]],gen=(5.4,1.7))
t(tip="veri_yorumlama",kalip="tablolu",z="zor",g="P19",
k="Bir göğüs hastalıkları kliniğinde, sigara içme alışkanlığı farklı olan kişilerden alınan akciğer hücreleri incelenmiş ve DNA'sında hasar bulunan hücre sayıları temsilî verilerle tabloya yazılmıştır.\n\n**Kliniğin tablosuna göre aşağıdakilerden hangisi söylenebilir?**",
s=["Günlük içilen sigara sayısı arttıkça akciğer hücrelerinde DNA hasarı görülme sıklığı artmıştır.",
   "Sigara içmeyen kişilerin akciğer hücrelerinde hiç DNA hasarı görülmez.",
   "Sigara dumanındaki maddelerin yol açtığı DNA hasarları bu kişilerin çocuklarına aktarılır.",
   "Günde 20 sigara içenlerde DNA hasarı, sigara içmeyenlere göre yaklaşık 2 kat fazladır."],
cel=[None,"Sigara içmeyen grupta da 100 hücrede ortalama 2 hasarlı hücre vardır.",
     "Akciğer hücreleri vücut hücresidir; buradaki değişiklikler çocuklara aktarılmaz. Tabloda bu konuda veri de yoktur.",
     "13, 2'nin yaklaşık 6,5 katıdır; fark 2 kattan çok daha büyüktür."],
coz="Tabloda üç grupta da 200 kişi incelenmiştir; 100 hücrede ortalama DNA hasarı sigara içmeyenlerde 2, günde 10 sigara içenlerde 7, günde 20 sigara içenlerde 13'tür. Sigara sayısı arttıkça hasar sıklığı artmıştır; bu da sigara dumanındaki bazı maddelerin mutasyona yol açabildiği bilgisiyle uyumludur. C seçeneği vücut hücresindeki değişikliklerin kalıtsal olduğunu sanan yanılgıya dayanır.")
# 26
t(tip="model_benzetme",kalip="bağlam",z="orta",
k="Bir öğretmen mutasyonu şu benzetmeyle anlatıyor: \"Bir aşçının tarif defterindeki bir yemeğin tarifinde 'iki kaşık tuz' yerine yanlışlıkla 'iki kaşık şeker' yazılıyor. Bu tariften çoğaltılan bütün kopyalarda da aynı yanlışlık bulunuyor ve yemek her seferinde farklı bir tatta pişiyor.\"\n\n**Öğretmenin benzetmesinde tarifteki yanlış yazılan kelime ve kopyalar neyi temsil eder?**",
s=["Yanlış kelime DNA'daki kalıcı değişikliği, kopyalar ise bu değişikliği taşıyan yeni hücreleri temsil eder.",
   "Yanlış kelime besinlerle alınan bir maddeyi, kopyalar ise vücuttaki organları temsil eder.",
   "Yanlış kelime çevre koşullarının yol açtığı geçici bir değişikliği, kopyalar ise bu değişikliğin kaybolmasını temsil eder.",
   "Yanlış kelime hücrenin enerji üretimini, kopyalar ise hücredeki mitokondrileri temsil eder."],
cel=[None,"Tarif defteri hücredeki kalıtsal bilgiyi, yani DNA'yı temsil eder; besin ya da organlarla ilgili değildir.",
     "Benzetmedeki yanlışlık kopyalarda da sürmektedir; değişiklik geçici değil, kalıcıdır.",
     "Benzetme kalıtsal bilgiyi ve onun kopyalanmasını anlatır; enerji üretimiyle ilgisi yoktur."],
coz="Tarif defteri canlının kalıtsal bilgisini taşıyan DNA'ya benzetilmiştir. Tarifteki yanlış yazılmış kelime, DNA'daki bir bazın değişmesi gibi kalıcı bir değişikliği, yani mutasyonu temsil eder. Tariften çoğaltılan kopyaların hepsinde aynı yanlışlığın bulunması, hücre bölünürken DNA eşlendiğinde mutasyonun yeni hücrelere de geçmesine karşılık gelir. Yemeğin farklı tatta pişmesi ise değişen genin canlının özelliğini değiştirmesidir.")
# 27
t(tip="hata_bulma",kalip="bağlam",z="zor",
k="Bir yazar, bilim sitesindeki yazısında mutasyonla ilgili düşüncesini adım adım açıklıyor.\n1. adım: Güneşin UV ışınları deri hücrelerinin DNA'sında değişikliğe yol açabilir.\n2. adım: Bu değişiklik kişinin derisinde lekelere ve hastalıklara neden olabilir.\n3. adım: Bu nedenle güneşte çok kalan anne ve babaların çocukları da bu değişikliklerle doğar.\n4. adım: Güneş koruyucu önlemler bu değişikliklerin oluşma olasılığını azaltır.\n\n**Yazarın açıklamasındaki hatalı adım hangisidir?**",
s=["3. adım","1. adım","2. adım","4. adım"],
cel=[None,"UV ışınları deri hücrelerinin DNA'sında mutasyona yol açabilir; adım doğrudur.",
     "Deri hücrelerindeki mutasyonlar lekelere ve deri kanserine yol açabilir; adım doğrudur.",
     "Şapka, şemsiye ve güneş kremi deriye ulaşan UV ışınını azaltır; adım doğrudur."],
coz="UV ışınlarının etkilediği deri hücreleri vücut hücresidir. Bu hücrelerde oluşan mutasyonlar kişinin kendi derisini etkiler ama yumurta ya da sperm hücrelerine geçmediği için çocuklara aktarılmaz. Bu nedenle 3. adım hatalıdır. Diğer adımlar UV ışınlarının deri hücrelerindeki etkisini ve korunmanın önemini doğru anlatır.")
# 28
GEM["P20"]=("""One panel, a fish market counter covered with crushed ice. In a large shallow tray lie six live lobsters of the same species and the same size: five have the usual dark greenish-brown shells, and one in the middle has a bright, vivid BLUE shell from head to tail. A fishmonger's hands in rubber gloves are visible at the edge. No price tags, no text, no numbers.""",[])
t(tip="gorus_degerlendirme",kalip="görselli",z="orta",g="P20",
k="Balık halinde aynı kasadaki ıstakozlardan birinin farklı göründüğünü fark eden üç arkadaş yorum yapıyor. Balıkçı, bu ıstakozun kabuk renginin doğduğundan beri böyle olduğunu ve aynı kafeste aynı besinlerle beslendiğini söylüyor.\nCem: \"Bu ıstakozun kabuk rengi, renk maddesiyle ilgili bir gende oluşan mutasyondan kaynaklanıyor olabilir.\"\nDuru: \"Balıkçı onu satılsın diye boyamıştır.\"\nBerk: \"Diğerlerinden farklı besinler yediği için rengi değişmiştir.\"\n\n**Kasadaki ıstakozlar ve balıkçının verdiği bilgiler dikkate alındığında hangi arkadaşın yorumu bilimsel olarak en uygundur?**",
s=["Cem","Duru","Berk","Duru ve Berk"],
cel=[None,"Balıkçı rengin doğuştan olduğunu söylemiştir; bu bilgi boyama düşüncesini desteklemez.",
     "Istakozların hepsi aynı kafeste aynı besinlerle beslenmiştir; besin farkı yoktur.",
     "İki yorum da balıkçının verdiği bilgilerle çelişir."],
coz="Fotoğrafta aynı tür ve büyüklükteki altı ıstakozdan biri parlak mavi, diğerleri koyu yeşilimsi kahverengidir. Balıkçının bilgisine göre rengin doğuştan olması ve bütün ıstakozların aynı besinle beslenmesi, farkın çevreden değil kalıtsal bilgiden kaynaklandığını düşündürür. Renk maddesiyle ilgili bir gendeki mutasyon bu farkı açıklayabilir; Cem'in yorumu en uygundur.")
# 29
t(tip="neden_sonuc",kalip="bağlam",z="zor",
k="Orak hücre anemisi olan bir kişide, alyuvarlardaki oksijen taşıyıcı molekülü yapan gende tek bir baz değişmiştir. Bu kişinin alyuvarları yuvarlak yerine orak biçimindedir ve ince damarlarda kolayca ilerleyemez.\n\n**Bu hastalıkta olayların neden-sonuç ilişkisi aşağıdakilerin hangisinde doğru verilmiştir?**",
s=["Gendeki baz değişir → oksijen taşıyıcı molekülün yapısı değişir → alyuvar orak biçimini alır → dokulara oksijen taşınması zorlaşır",
   "Alyuvar orak biçimini alır → gendeki baz değişir → oksijen taşıyıcı molekülün yapısı değişir → dokulara oksijen taşınması zorlaşır",
   "Dokulara oksijen taşınması zorlaşır → alyuvar orak biçimini alır → gendeki baz değişir → molekülün yapısı değişir",
   "Oksijen taşıyıcı molekülün yapısı değişir → gendeki baz değişir → dokulara oksijen taşınması zorlaşır → alyuvar orak biçimini alır"],
cel=[None,"Alyuvarın biçiminin değişmesi gendeki değişikliğin sonucudur; gen değişikliğinden önce gelemez.",
     "Oksijen taşınmasının zorlaşması zincirin sonucudur; başlangıcı DNA'daki değişikliktir.",
     "Molekülün yapısı genin taşıdığı bilgiye göre oluşur; gen değişmeden molekül değişmez."],
coz="Zincirin başında DNA'daki değişiklik, yani mutasyon vardır: gende tek bir baz değişir. Gen, oksijen taşıyıcı molekülün yapısını belirlediği için bu molekülün yapısı da değişir. Değişen molekül alyuvarın orak biçimini almasına yol açar; orak hücreler ince damarlarda ilerleyemediği için dokulara oksijen taşınması zorlaşır. Diğer seçenekler sonucu nedenin önüne koymuştur.")
# 30
t(tip="deney_tasarimi",kalip="uzun şıklı",z="zor",
k="Bir araştırmacı, yeni üretilen bir boya maddesinin bakterilerde mutasyona yol açıp açmadığını öğrenmek istiyor. Elinde aynı tür bakterilerle hazırlanmış özdeş petri kapları ve boya maddesi var.\n\n**Araştırmacının kuracağı en uygun deney düzeneği aşağıdakilerden hangisidir?**",
s=["Kapların yarısına boya maddesi ekleyip yarısına eklemeden aynı koşullarda bekletmek ve iki gruptaki mutant koloni sayılarını karşılaştırmak",
   "Bütün kaplara boya maddesi ekleyip mutant koloni sayısını saymak",
   "Kapların yarısına boya maddesi ekleyip bu kapları sıcak, diğerlerini soğuk bir ortamda bekletmek",
   "Hiçbir kaba boya maddesi eklemeden kapları farklı ışık koşullarında bekletmek"],
cel=[None,"Karşılaştırma (kontrol) grubu yoktur; kendiliğinden oluşan mutasyonlar ile boyanın etkisi ayırt edilemez.",
     "Sıcaklık da değiştirildiği için iki değişken birlikte değişmiştir; sonuç boyaya bağlanamaz.",
     "Bu düzenekte boya maddesi hiç kullanılmamıştır; araştırılan değişken sınanmaz."],
coz="Bu deneyde bağımsız değişken boya maddesinin varlığı, bağımlı değişken mutant koloni sayısıdır. Doğru düzenekte kapların bir kısmına boya eklenir, diğerleri kontrol grubu olarak boyasız bırakılır ve bütün kaplar aynı sıcaklık, ışık ve sürede bekletilir. Boyalı kaplarda mutant koloni sayısı kontrolden belirgin biçimde fazla çıkarsa boyanın mutasyona yol açtığı sonucuna varılır. B seçeneği kontrol grubunu atladığı için yetersizdir.")
# 31

CIZ["P71"]=tablo(["Özellik","Ana çeşit","Mutasyonlu çeşit"],[["Meyvedeki çekirdek","10-15 tane","Yok"],["Meyvenin satış fiyatı","Düşük","Yüksek"],["Tohumla çoğalma","Çoğalabilir","Çoğalamaz"],["Aşıyla çoğaltma","Yapılabilir","Yapılabilir"]],gen=(5,2.1))
t(tip="karsilastirma",kalip="tablolu",z="orta",g="P71",kurgu="KG1",islev="Öğrenci iki portakal çeşidinin özelliklerini yalnız görselden alır.",
k="Bir portakal bahçesinde yıllar önce tek bir ağacın dalında mutasyon sonucu farklı meyveler oluşmuş, bu daldan alınan aşılarla yeni bir çeşit üretilmiştir. Ziraat öğrencisi Nil, ana çeşit ile mutasyonlu çeşidi tabloda karşılaştırıyor.\n\n**Nil'in tablosundan mutasyonun etkisiyle ilgili hangi sonuç çıkarılabilir?**",
s=["Üretici için yararlı olan bir mutasyon, bitkinin kendi başına üremesini engelleyebilir.",
   "Mutasyon, bitkinin hem insan yardımı olmadan üremesini hem satış değerini artırmıştır.",
   "Mutasyon, yeni çeşidin insanlar tarafından çoğaltılmasını olanaksız hâle getirmiştir.",
   "Mutasyon meyvede bir değişikliğe yol açmadığı için etkisiz mutasyonlara örnektir."],
cel=[None,"Satış değeri artmıştır; ancak yeni çeşit çekirdeksiz olduğundan tohumla çoğalamaz.",
     "Tabloda mutasyonlu çeşidin aşıyla çoğaltılabildiği görülmektedir; insanlar bu çeşidi üretebilir.",
     "Çekirdek sayısı ve satış fiyatı değişmiştir; meyvede gözlenen bir etki vardır."],
coz="Tabloda mutasyonlu çeşidin çekirdeksiz olduğu ve daha yüksek fiyata satıldığı görülür; bu, üretici için yararlıdır. Aynı çeşit tohum oluşturamadığı için kendi başına çoğalamaz; bu ise bitkinin üremesi bakımından olumsuzdur. Çeşidin sürmesi insanların aşı yapmasına bağlıdır. Bir mutasyonun yararlı mı zararlı mı olduğu, hangi ölçüte göre bakıldığına bağlı olarak değişebilir.")
# 32

GEM["P70"]=("""One panel, an apple orchard in autumn, a single mature apple tree seen from the front so that the whole crown is clearly visible. The tree has several main branches carrying many ripe RED apples. Exactly ONE main branch, on the right side of the tree, carries only bright YELLOW apples; no red apple is on that branch and no yellow apple is on any other branch. Leaves, bark and the size of the apples look the same on all branches, sunlight is even over the whole tree. Do not show graft scars, tape, tools, labels, sprayers, disease spots or any sign that hints at the cause of the difference. No people, no text, no numbers, no letters.""",[])
t(tip="onculu",kalip="öncüllü",z="zor",g="P70",kurgu="KG3",islev="Öğrenci farklı meyvelerin ağacın yalnız bir dalında bulunduğunu görselden alır.",
k="Meyve üreticisi Halil Bey, hiç aşı yapılmamış elma ağacındaki farklılığı fark edip ağacı fotoğraflıyor. İncelemede, farklı meyvelerin kabuk rengini sağlayan gende bir mutasyon bulunuyor. Aynı gen, ağacın öteki dallarında değişmemiştir. Halil Bey şu yargıları yazıyor:\n\nI. Mutasyon, farklı meyve veren dalı oluşturan hücrelerden birinde başlamıştır.\nII. Bu daldan alınan bir parça başka bir ağaca aşılanırsa aşılı dal da farklı renkte meyve verebilir.\nIII. Mutasyon öteki dallara yayılacağı için gelecek yıl bütün elmalar farklı renkte olur.\n\n**Fotoğrafa ve inceleme sonucuna göre Halil Bey'in yargılarından hangileri doğrudur?**",
s=ONC,sira=True,dogru="I ve II",
cel=["II de doğrudur; aşılanan parçanın hücreleri değişmiş geni taşır ve bölünerek aynı geni aktarır.",None,
     "III yanlıştır; vücut hücresindeki mutasyon yalnız o hücrenin bölünmesiyle oluşan hücrelerde bulunur.",
     "I doğrudur; farklı elmalar yalnız bir daldadır. III ise yanlıştır, mutasyon komşu dallara bulaşmaz."],
coz="Fotoğrafta sarı elmalar yalnız bir daldadır; öteki dallar kırmızı elma verir. Bu durum, mutasyonun o dalı oluşturan bir hücrede başladığını ve bölünmeyle dalın hücrelerine geçtiğini gösterir (I). Daldan alınan parça değişmiş geni taşıdığı için aşılandığı yerde de sarı elma verebilir (II). Mutasyon hücreden hücreye bulaşmaz; öteki dalların hücreleri bu hücreden oluşmadığından onların meyvesi değişmez (III yanlış).")
# 33
CIZ["P23"]=kartlar([("K",["Yavru, değişmiş","geni taşır."]),("L",["X ışını, babanın","sperm hücresine ulaşır."]),("M",["Bu sperm yumurtayı","döller."]),("N",["Sperm hücresinin","DNA'sı değişir."])],w=3.0,h=1.5,gen=(5,2.6),ncol=2)
t(tip="surec_siralama",kalip="görselli",z="kolay",g="P23",
k="Ece, bir babanın üreme hücresinde oluşan mutasyonun yavruya nasıl aktarıldığını dört kartla anlatacak; ancak kartlar karışmıştır.\n\n**Ece'nin kartlarının doğru sıralaması aşağıdakilerden hangisidir?**",
s=["L, N, M, K","N, L, M, K","L, M, N, K","M, L, N, K"],
cel=[None,"DNA'daki değişiklik, X ışınının hücreye ulaşmasının sonucudur; ondan önce gelemez.",
     "Değişmiş genin yavruya geçmesi için döllenmeden önce spermin DNA'sının değişmiş olması gerekir.",
     "Döllenme, sperm hücresindeki değişiklikten sonra gerçekleşmelidir."],
coz="Önce X ışını babanın sperm hücresine ulaşır (L) ve bu hücrenin DNA'sında kalıcı bir değişiklik oluşur (N). Değişmiş DNA'yı taşıyan sperm yumurtayı döller (M) ve oluşan yavru değişmiş geni taşır (K). C seçeneği döllenmeyi DNA'daki değişiklikten önceye koymuştur.")
# 34
CIZ["P24"]=tablo(["Fare grubu","Atalara uygulanan işlem","Yavru sayısı","Kalıtsal anomali\ngörülen yavru"],[["1","Hiçbir işlem","200","1"],["2","Kuyruklarına radyasyon","200","1"],["3","Üreme organlarına radyasyon","200","14"]],gen=(5.8,1.6))
t(tip="deney_yorumlama",kalip="tablolu",z="kolay",g="P24",
k="Bir araştırma enstitüsünde üç grup farenin atalarına farklı işlemler uygulanıyor ve doğan yavrular inceleniyor.\n\n**Enstitünün tablosuna göre aşağıdaki sonuçlardan hangisine ulaşılabilir?**",
s=["Radyasyonun yavrularda kalıtsal anomali sıklığını artırması için atalardaki üreme organlarını etkilemesi gerekir.",
   "Radyasyon vücudun hangi bölümüne uygulanırsa uygulansın yavrularda anomali sıklığı artar.",
   "Radyasyon uygulanmayan farelerin yavrularında hiçbir zaman anomali görülmez.",
   "Radyasyon atalarda değil, yalnız yavrularda değişikliğe yol açar."],
cel=[None,"Kuyruğa radyasyon uygulanan grupta anomali sayısı işlem yapılmayan grupla aynıdır (1).",
     "İşlem yapılmayan grupta da 1 yavruda anomali görülmüştür; mutasyonlar kendiliğinden de oluşabilir.",
     "Radyasyon atanın hücrelerini etkiler; yavruya, atanın üreme hücresindeki değişiklik aktarılır."],
coz="Tabloda işlem yapılmayan grupta ve kuyruklarına radyasyon uygulanan grupta 200 yavrudan yalnız 1'inde anomali görülmüştür. Üreme organlarına radyasyon uygulanan grupta ise bu sayı 14'tür. Kuyruk hücreleri vücut hücresidir; buradaki değişiklikler yavrulara geçmez. Üreme hücrelerindeki mutasyonlar ise yavrulara aktarılır; bu nedenle anomali sıklığı yalnız 3. grupta artmıştır.")
# 35
GEM["P25"]=("""One panel, a dental clinic. A young pregnant woman (visibly pregnant belly) sits in the dental chair and speaks to the dentist, holding one hand on her belly. The dentist, wearing a white coat and mask pulled down, listens and has paused next to a wall-mounted dental X-ray device whose arm is pulled toward the chair. A dark lead apron hangs on a hook beside the chair. Calm atmosphere. No text, no numbers.""",[])
t(tip="karar",kalip="görselli",z="kolay",g="P25",
k="Diş ağrısıyla kliniğe giden Selma Hanım, diş hekimi röntgen çekmeye hazırlanırken durumu hakkında hekime bilgi veriyor.\n\n**Fotoğraftaki durumda Selma Hanım'ın hekime bilgi vermesi ve hekimin buna göre önlem alması neden önemlidir?**",
s=["X ışınları gelişmekte olan bebeğin hücrelerinin DNA'sında değişikliklere yol açabilir.",
   "X ışınları diş çürüğünü artırarak bebeğin dişlerinin çürük çıkmasına yol açar.",
   "X ışınları yalnız gebe kadınlarda görüntünün bulanık çıkmasına neden olur.",
   "Gebelikte vücut ısısı yükseldiği için röntgen cihazı doğru çalışmaz."],
cel=[None,"X ışınlarının etkisi diş çürüğü değil, hücrelerin DNA'sında oluşabilecek değişikliklerdir.",
     "Gebelik görüntü kalitesini değiştirmez; önlem bebeği korumak içindir.",
     "Röntgen cihazının çalışması kişinin vücut ısısından etkilenmez."],
coz="Fotoğrafta hamile olan Selma Hanım röntgen cihazı hazırlanırken hekime durumunu anlatmaktadır. X ışınları hücrelerin DNA'sında mutasyonlara yol açabilir; hızla bölünen ve gelişen bebek hücreleri bu etkiye karşı özellikle hassastır. Bu yüzden gebelikte röntgen ancak gerekliyse ve kurşun önlük gibi koruyucularla çekilir.")
# 36
t(tip="varsayim",kalip="bağlam",z="orta",kurgu="KG5",
k="DNA eşlenirken bazen kendiliğinden küçük hatalar oluşur; ayrıca UV ışınları, radyasyon ve bazı kimyasallar da DNA'yı değiştirebilir. Bir bilim kulübü, DNA'nın her zaman hatasız eşlendiği ama öteki etkenlerin bugünkü gibi sürdüğü hayalî bir dünyayı tartışıyor.\n\n**Kulübün tartıştığı hayalî dünyada mutasyonlar için aşağıdakilerden hangisi beklenirdi?**",
s=["Mutasyonlar azalırdı ama tamamen ortadan kalkmazdı.","Mutasyonlar tamamen ortadan kalkardı.","Mutasyonların görülme sıklığı bugünküyle aynı kalırdı.","Yalnız üreme hücrelerinde mutasyon görülmezdi."],
cel=[None,"Eşlenme hataları tek kaynak değildir; UV ışınları, radyasyon ve bazı kimyasallar DNA'yı değiştirmeyi sürdürürdü.",
     "Mutasyonların bir bölümü eşlenme hatalarından oluşur; bu kaynak ortadan kalkınca toplam sayı azalırdı.",
     "Hatasız eşlenme bütün hücreleri etkiler; radyasyon ise üreme hücrelerinde de mutasyon oluşturabilir."],
coz="Mutasyonların iki kaynağı vardır: DNA eşlenirken kendiliğinden oluşan hatalar ve UV ışını, radyasyon, bazı kimyasallar gibi dış etkenler. Hayalî dünyada yalnız ilk kaynak yoktur. Bu nedenle kendiliğinden oluşan mutasyonlar görülmez, dış etkenlerin yol açtığı mutasyonlar sürer; toplam azalır ama sıfır olmaz. B seçeneği, eşlenme hatalarını mutasyonların tek nedeni sayan öğrencinin seçimidir.")
# 37
CIZ["P26"]=sutun(["Düzenli güneş\nkoruyucu kullanan","Bazen\nkullanan","Hiç\nkullanmayan"],[3,7,12],"Deri kanseri vakası\n(her 1000 kişide)",renk=["#81c784","#ffb74d","#e57373"],gen=(4.8,3.1))
t(tip="veri_yorumlama",kalip="grafikli",z="kolay",g="P26",
k="Bir dermatoloji derneği, güneşli bir sahil kentinde yaşayan yetişkinlerin güneş koruyucu kullanma alışkanlıklarını ve deri kanseri vakalarını temsilî verilerle grafikte gösteriyor.\n\n**Derneğin grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
s=["Güneş koruyucuyu hiç kullanmayanlarda deri kanseri en sık görülmüştür.",
   "Güneş koruyucu kullananlarda deri kanseri hiç görülmemiştir.",
   "Güneş koruyucu kullanma alışkanlığı deri kanseri sıklığını etkilememiştir.",
   "Deri kanseri yalnız güneş koruyucuyu bazen kullananlarda görülmüştür."],
cel=[None,"Düzenli kullananlarda da her 1000 kişide 3 vaka vardır; korunma riski azaltır ama sıfırlamaz.",
     "Vaka sayısı 3'ten 12'ye kadar değişmiştir; alışkanlık sonucu etkilemiştir.",
     "Üç grupta da vaka vardır; en çok hiç kullanmayanlardadır."],
coz="Grafikte her 1000 kişide deri kanseri vakası düzenli kullananlarda 3, bazen kullananlarda 7, hiç kullanmayanlarda 12'dir. En yüksek değer güneş koruyucuyu hiç kullanmayan gruptadır. Bu sonuç, UV ışınlarının deri hücrelerinde mutasyonlara yol açabildiği ve korunmanın bu riski azalttığı bilgisiyle uyumludur.")
# 38
GEM["P27"]=("""Two panels side by side, each showing a tray of twelve young bean seedlings of the same age growing in small square pots, front view. Panel 1: all twelve seedlings are healthy with normal, evenly green, heart-shaped first leaves of equal size. Panel 2: the seedlings grew from seeds that had been irradiated; five of the twelve seedlings show clearly abnormal leaves (some with white or yellow streaks, some twisted or much smaller), the other seven look normal and green. Same tray, same pots, same lighting in both panels. No people, no text, no numbers.""",["1. tepsi: ışınlanmamış tohumlar","2. tepsi: ışınlanmış tohumlar"])
t(tip="hipotez_sinama",kalip="görselli",z="zor",g="P27",
k="Ziraat fakültesi öğrencisi Mert Can, \"Radyasyon bitki tohumlarının DNA'sında değişikliklere yol açarak fidelerde anormalliklere neden olur.\" hipotezini sınıyor. Aynı fasulye çeşidinden tohumların yarısını ışınlıyor, yarısını ışınlamıyor; iki grubu aynı toprak, su ve ışık koşullarında yetiştiriyor.\n\n**Tepsilerdeki fidelere göre Mert Can'ın hipotezi ve deneyi için aşağıdakilerden hangisi söylenebilir?**",
s=["Sonuçlar hipotezi destekler; deneyde tek değişen tohumların ışınlanmasıdır ve anormallikler yalnız ışınlanmış grupta görülmüştür.",
   "Sonuçlar hipotezi çürütür; ışınlanmış tohumlardan gelen fidelerin bir kısmı normal görünmektedir.",
   "Sonuçlar hipotez hakkında bilgi vermez; iki tepside farklı sayıda fide vardır.",
   "Sonuçlar hipotezi destekler; ancak fidelerdeki anormallikler toprağın farklı olmasından kaynaklanır."],
cel=[None,"Hipotez radyasyonun bütün tohumları değiştireceğini söylemez; değişikliklerin oluşabileceğini söyler. Yedi fidenin normal olması bununla çelişmez.",
     "İki tepside de on iki fide vardır; sayılar eşittir.",
     "Deneyde iki grup aynı toprakta yetiştirilmiştir; toprak farkı yoktur."],
coz="1. tepside ışınlanmamış tohumlardan gelen on iki fidenin hepsi normaldir; 2. tepside ışınlanmış tohumlardan gelen fidelerin beşinde beyaz-sarı çizgili, kıvrık ya da küçük yapraklar vardır. İki grup arasındaki tek fark tohumların ışınlanmasıdır; bu nedenle anormallikler radyasyona bağlanabilir ve hipotez desteklenir. B seçeneği, hipotezin \"bütün\" tohumların değişeceğini öngördüğünü sanan öğrencinin seçimidir.")
# 39
def _venn_hata():
    def f(ax):
        ax.set_xlim(-3.6,3.6); ax.set_ylim(-2.2,2.6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.95,0),1.95,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((.95,0),1.95,fc="#f8bbd0",ec="#ad1457",alpha=.55,lw=1.5))
        ax.text(-1.7,2.2,"Üreme hücresindeki\nmutasyon",ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.2,"Vücut hücresindeki\nmutasyon",ha="center",fontsize=9.5,weight="bold")
        for x,y,t_,n in ((-1.85,.5,"Yavruya\naktarılabilir","1"),(-1.85,-.7,"Döllenmeye\nkatılan hücrede\noluşur","2"),(0,.3,"DNA'da kalıcı\ndeğişikliktir","3"),(1.85,.5,"Yavruya\naktarılır","4"),(1.85,-.7,"Yalnız bireyi\netkiler","5")):
            ax.text(x,y,f"{n}) {t_}",ha="center",va="center",fontsize=9)
    return (f,(5.6,3.7))
CIZ["P28"]=_venn_hata()
t(tip="hata_bulma",kalip="görselli",z="kolay",g="P28",
k="Melike, üreme hücresinde ve vücut hücresinde oluşan mutasyonları karşılaştırmak için bir Venn şeması hazırlıyor. Öğretmeni şemadaki bir bilginin yanlış yerde olmasının yanı sıra bilimsel olarak da hatalı olduğunu söylüyor.\n\n**Melike'nin Venn şemasındaki hatalı bilgi hangisidir?**",
s=["4","1","3","5"],
cel=[None,"Üreme hücresindeki mutasyon döllenmeyle yavruya geçebilir; bilgi doğru yerdedir.",
     "Her iki mutasyon türü de DNA'daki kalıcı değişikliktir; bilgi ortak bölgede doğru yerdedir.",
     "Vücut hücresindeki mutasyonlar yalnız bireyi etkiler; bilgi doğrudur."],
coz="Vücut hücresinde oluşan mutasyonlar döllenmeye katılan hücrelerde bulunmadığı için yavrulara aktarılmaz; yalnız o bireyi etkiler. Bu yüzden vücut hücresi bölümündeki 4 numaralı \"Yavruya aktarılır.\" bilgisi hatalıdır. 1 ve 2 numaralı bilgiler üreme hücresindeki mutasyonlara, 5 numaralı bilgi vücut hücresindeki mutasyonlara, 3 numaralı bilgi ise ikisine ortaktır.")
# 40
t(tip="olumsuz_kok",kalip="bağlam",z="orta",
k="Bir televizyon programında genetik uzmanı mutasyonlar hakkında soruları yanıtlıyor. Program sonunda izleyicilere bilgilerini sınayan bir soru yöneltiliyor.\n\n**Mutasyonlarla ilgili aşağıdakilerden hangisi <u>söylenemez</u>?**",
s=["Mutasyon geçiren her hücre kısa sürede kanser hücresine dönüşür.",
   "Mutasyonlar DNA'nın baz dizilişinde ya da kromozomların sayısında olabilir.",
   "Bazı mutasyonlar canlıda gözle görülür bir değişikliğe yol açmaz.",
   "Üreme hücrelerindeki mutasyonlar sonraki kuşaklara aktarılabilir."],
cel=[None,"Baz değişiklikleri (ör. orak hücre anemisi) ve kromozom sayısındaki değişiklikler (ör. Down sendromu) mutasyondur.",
     "Mutasyonların bir kısmı etkisizdir; canlıda fark edilir bir değişiklik oluşturmaz.",
     "Yumurta ya da spermdeki mutasyon döllenmeyle yavruya geçebilir."],
coz="Mutasyonlar DNA'nın baz dizilişinde ya da kromozom sayısında görülebilir; bir kısmı etkisizdir ve üreme hücrelerinde oluşanlar yavrulara aktarılabilir. Ancak mutasyon geçiren her hücre kanser hücresine dönüşmez; kanser, hücre bölünmesini denetleyen genlerde belirli değişiklikler biriktiğinde ortaya çıkabilir. Bu yüzden A seçeneği söylenemez; bu ifade \"mutasyon = kanser\" yanılgısını yansıtır.")
# 41
t(tip="gorus_degerlendirme",kalip="bağlam",z="zor",
k="Nükleer santral kazalarının çevreye etkilerini anlatan bir belgeselin ardından üç öğrenci tartışıyor.\nYağmur: \"Radyasyon yalnız ışına doğrudan maruz kalan canlıları etkiler; onların yavrularında hiçbir değişiklik görülmez.\"\nTaha: \"Radyasyon üreme hücrelerinde mutasyona yol açarsa bu değişiklikler sonraki kuşaklarda da görülebilir.\"\nLeyla: \"Radyasyonun yol açtığı mutasyonların bir kısmı canlının sağlığını olumsuz etkileyebilir.\"\n\n**Öğrencilerden hangilerinin görüşü bilimsel olarak doğrudur?**",
s=["Taha ve Leyla","Yalnız Taha","Yağmur ve Leyla","Yalnız Yağmur"],
cel=[None,"Leyla da haklıdır; mutasyonların çoğu zararlıdır ve canlının sağlığını olumsuz etkileyebilir.",
     "Yağmur yanılmaktadır; üreme hücrelerindeki mutasyonlar yavrulara aktarılabilir.",
     "Yağmur'un görüşü, üreme hücrelerindeki mutasyonların kalıtsal olduğunu göz ardı eder."],
coz="Radyasyon vücut hücrelerinde mutasyona yol açarsa yalnız o canlıyı etkiler; ancak üreme hücrelerinde mutasyona yol açarsa bu değişiklikler yavrulara ve sonraki kuşaklara geçebilir. Bu nedenle Taha haklı, Yağmur ise yanılmaktadır. Mutasyonların çoğu zararlı olduğundan radyasyonun yol açtığı mutasyonlar canlının sağlığını olumsuz etkileyebilir; Leyla da haklıdır.")
# 42
GEM["P29"]=("""One panel, top view of a seedling tray in a greenhouse with twenty young corn (maize) seedlings of the same age in a grid of small cells. Seventeen seedlings are normal, healthy and bright GREEN. Three seedlings scattered in the tray are completely WHITE (albino), with no green colour at all, and look slightly weaker. Same size soil cells, same lighting. No people, no text, no numbers.""",[])
t(tip="neden_sonuc",kalip="görselli",z="kolay",g="P29",
k="Bir tohum firmasının serasında aynı paketten çıkan mısır tohumları ekiliyor. Bir süre sonra fidelerin bazılarının farklı göründüğü fark ediliyor; bu fideler tohumdaki besin tükenince birkaç gün içinde kuruyup ölüyor. İnceleme, bu fidelerde klorofil yapımını sağlayan genin değişmiş olduğunu gösteriyor.\n\n**Seradaki farklı görünen fidelerin kısa sürede ölmesinin nedeni aşağıdakilerden hangisidir?**",
s=["Klorofil yapamadıkları için besin üretememeleri",
   "Diğer fidelerden daha az su almaları",
   "Seradaki ışığın bu fidelere ulaşmaması",
   "Tohumlarının diğerlerinden daha büyük olması"],
cel=[None,"Bütün fideler aynı tepside aynı koşullarda yetişmiştir; su farkından söz edilmemektedir.",
     "Bu fideler diğerleriyle aynı ışığı almaktadır; sorun ışık değil, klorofil eksikliğidir.",
     "Tohum büyüklüğü klorofil üretimini belirlemez; neden gendeki değişikliktir."],
coz="Fotoğrafta yirmi fideden üçü tamamen beyazdır; bu fidelerde klorofil yapımını sağlayan gen değişmiştir. Klorofili olmayan bitki fotosentez yapamaz ve kendi besinini üretemez; tohumdaki besin bitince ölür. Bu örnek, mutasyonların canlı için zararlı, hatta öldürücü olabileceğini gösterir. Bütün fideler aynı ışık ve su koşullarında yetiştiği için B ve C seçenekleri farkı açıklamaz.")
# 43
CIZ["P30"]=dna_dizi([("Normal dizi","ATGCCTGAA"),("1. birey","ATGCATGAA"),("2. birey","ATGCTGAA"),("3. birey","ATGCCTGAA")],gen=(5.6,3.0))
t(tip="karsilastirma",kalip="görselli",z="orta",g="P30",
k="Genetik danışmanlık merkezinde çalışan Zeynep, aynı genin belirli bir bölümünü üç kişide inceliyor ve her kişinin baz dizisini sağlıklı insanlarda bulunan normal diziyle karşılaştırıyor.\n\n**Zeynep'in hazırladığı baz dizisi şemasına göre aşağıdakilerden hangisi doğrudur?**",
s=["1. bireyde bir baz değişmiş, 2. bireyde bir baz eksilmiş, 3. bireyde değişiklik yoktur.",
   "1. bireyde bir baz eksilmiş, 2. bireyde bir baz değişmiş, 3. bireyde değişiklik yoktur.",
   "1. ve 2. bireylerde aynı türde değişiklik vardır, 3. bireyde bir baz eklenmiştir.",
   "Üç bireyin dizisi de normal diziden farklıdır."],
cel=[None,"1. bireyin dizisi de dokuz bazdır; bir baz eksilmemiş, beşinci bazdaki C yerine A gelmiştir.",
     "1. bireyde bir baz yer değiştirmiş, 2. bireyde ise bir baz kaybolmuştur; değişiklik türleri farklıdır. 3. bireyin dizisi normal diziyle aynıdır.",
     "3. bireyin dizisi normal diziyle baz baz aynıdır."],
coz="Normal dizi dokuz bazdan oluşur. 1. bireyde baz sayısı aynıdır, ancak beşinci sıradaki C yerine A bulunur; bir baz değişmiştir. 2. bireyin dizisi sekiz bazdır; beşinci sıradaki C kaybolmuştur. 3. bireyin dizisi normal diziyle aynıdır. Bazın değişmesi de eksilmesi de DNA'daki kalıcı değişiklik, yani mutasyondur.")
# 44
t(tip="onculu",kalip="öncüllü",z="zor",kurgu="KG14",
k="Bakterileri inceleyen bir ekip, belirli bir gende DNA her eşlendiğinde yaklaşık milyonda 1 olasılıkla mutasyon oluştuğunu biliyor. Karanlıkta ve mutajen madde içermeyen bir ortamda tutulan bakteri topluluğunda aynı anda 10 milyon hücrenin DNA'sı eşleniyor. Ekipteki görevli şu tahminleri yapıyor:\n\nI. Bu eşlenmelerde söz konusu gende yaklaşık 10 yeni mutasyon beklenir.\nII. Ortamda dış etken bulunmadığı için hiç mutasyon beklenmez.\nIII. Topluluk UV ışığı altında tutulsaydı yeni mutasyon sayısının artması beklenirdi.\n\n**Görevlinin tahminlerinden hangileri verilen bilgilerle uyumludur?**",
s=ONC,sira=True,dogru="I ve III",
cel=["III de uyumludur; UV ışığı mutasyona yol açabilen bir etkendir ve mutasyon sıklığını artırır.",
     "II uyumlu değildir; verilen milyonda 1 olasılığı, dış etken yokken eşlenme sırasında oluşan hataları anlatır.",None,
     "II uyumlu değildir; I ise uyumludur, 10 milyon eşlenmede milyonda 1 olasılıkla yaklaşık 10 mutasyon beklenir."],
coz="Her milyon eşlenmede yaklaşık 1 mutasyon olduğuna göre 10 milyon eşlenmede yaklaşık 10 yeni mutasyon beklenir (I). Bu mutasyonlar dış etken olmadan, DNA eşlenirken oluşan hatalardan kaynaklanır; dolayısıyla II uyumlu değildir. UV ışığı DNA'yı değiştirebildiği için sayıyı artırması beklenir (III). Olasılığın çok küçük olması, hücre sayısı çok büyükken mutasyon görülmeyeceği anlamına gelmez.")
# 45
CIZ["P72"]=tablo(["Görev planı","Uçuş süresi\n(saat)","Bir saatte alınan\nradyasyon (birim)"],[["K","12","6"],["L","9","6"],["M","20","3"],["N","7","8"]],gen=(4.8,2.2))
t(tip="karar",kalip="tablolu",z="zor",g="P72",kurgu="KG13",islev="Öğrenci uçuş sürelerini ve saatlik radyasyon miktarlarını yalnız görselden alır.",
k="Uzaydan gelen ışınlar yükseklere çıkıldıkça daha güçlüdür; bu nedenle uçuş görevlileri yeryüzündekilerden daha çok radyasyon alır. Bir hava yolu şirketi, radyasyonun yol açabileceği mutasyon riskini en düşük düzeyde tutmak için dört görev planını karşılaştırıyor. Veriler temsilîdir.\n\n**Şirketin amacına göre bir görevli için seçilmesi gereken plan hangisidir?**",
s=["L planı","N planı","M planı","K planı"],
cel=[None,"Uçuş süresi en kısa plandır; ancak saatlik radyasyon yüksek olduğundan toplam 7 × 8 = 56 birim alınır.",
     "Saatlik radyasyonu en düşük plandır; ancak uçuş uzun sürdüğü için toplam 20 × 3 = 60 birim alınır.",
     "Saatlik radyasyon L ile aynıdır ama uçuş daha uzundur; toplam 12 × 6 = 72 birimle en yüksek değerdir."],
coz="Radyasyonun mutasyona yol açma riski alınan toplam miktarla artar. Toplam, uçuş süresi ile saatlik miktarın çarpımıdır: K 72, L 54, M 60, N 56 birimdir. En düşük toplam L planındadır. Yalnız süreye bakan öğrenci N'yi, yalnız saatlik miktara bakan öğrenci M'yi seçer; oysa iki değer birlikte değerlendirilmelidir.")
# 46

t(tip="deney_tasarimi",kalip="uzun şıklı",z="zor",kurgu="KG11",
k="Bir bahçıvan, ayçiçekleri arasında ötekilerden çok daha kısa bir bitki görüyor. Bu bitkinin büyüdüğü köşede toprak taşlı ve kurudur. Bahçıvan, kısalığın bir mutasyondan mı yoksa kötü yetişme koşullarından mı kaynaklandığını bulmak istiyor.\n\n**Bahçıvanın sorusuna en güvenilir cevabı veren deney aşağıdakilerden hangisidir?**",
s=["Kısa bitkinin ve normal bitkilerin tohumlarını aynı verimli toprakta, aynı koşullarda yetiştirmek",
   "Kısa bitkinin tohumlarını taşlı toprakta, normal bitkilerin tohumlarını verimli toprakta yetiştirmek",
   "Kısa bitkinin tohumlarını yeniden aynı taşlı ve kuru köşeye ekip bitkilerin boyunu ölçmek",
   "Yalnız normal bitkilerin tohumlarını verimli toprağa ekip bitkilerin boyunu ölçmek"],
cel=[None,"Hem tohum hem toprak farklı olur; boy farkının hangisinden kaynaklandığı anlaşılamaz.",
     "Bitkiler yine kısa kalırsa nedenin toprak mı gen mi olduğu ayırt edilemez.",
     "Kısa bitkinin yavruları yetiştirilmediği için kısalığın aktarılıp aktarılmadığı görülemez."],
coz="Mutasyon genlerdeki kalıcı değişikliktir; koşullar iyileşse de etkisi yavrularda görülebilir. Kötü koşulların yol açtığı kısalık ise iyi koşullarda yetişen yavrularda görülmez. İki grubun tohumları aynı verimli toprakta yetiştirilirse tek fark tohumların geldiği bitkidir. Kısa bitkinin yavruları yine kısa kalırsa mutasyon olasılığı güçlenir, normal boya ulaşırlarsa neden çevredir. B seçeneğinde iki değişken birden değiştiği için sonuç yorumlanamaz.")
# 47
CIZ["P32"]=tablo(["Bölge","Santrale\nuzaklık (km)","İncelenen\nkırlangıç","Beyaz tüy lekesi\nolan kırlangıç"],
                 [["A","5","120","18"],["B","50","300","18"],["C","250","250","5"]],gen=(5.6,1.9))
t(tip="veri_yorumlama",kalip="tablolu",z="zor",g="P32",
k="Bir ornitoloji ekibi, nükleer kaza yaşanmış bir santralin çevresindeki ahır kırlangıçlarını inceliyor. Tüylerinde renk maddesi yapılamadığı için beyaz lekeler bulunan kırlangıçların sayısını üç bölgede belirliyor. Veriler temsilîdir.\n\n**Ekibin tablosundaki verilere göre aşağıdakilerden hangisi söylenebilir?**",
s=["Santrale yaklaştıkça beyaz tüy lekesi olan kırlangıçların oranı artmaktadır.",
   "A ve B bölgelerinde beyaz tüy lekesinin görülme oranı eşittir.",
   "C bölgesindeki kırlangıçlarda hiç mutasyon oluşmamaktadır.",
   "Santralden uzaklaştıkça beyaz tüy lekesi olan kırlangıçların oranı artmaktadır."],
cel=[None,"İki bölgede de 18 lekeli kırlangıç vardır, ancak incelenen sayılar farklıdır: A'da 120'de 18 (%15), B'de 300'de 18 (%6).",
     "C bölgesinde de 5 lekeli kırlangıç vardır; mutasyonlar radyasyon olmadan da kendiliğinden oluşabilir.",
     "Oranlar A'dan C'ye doğru %15, %6 ve %2'dir; uzaklaştıkça azalır."],
coz="Oranları karşılaştırmak için lekeli kırlangıç sayısını incelenen sayıya bölmek gerekir: A'da 18/120 = %15, B'de 18/300 = %6, C'de 5/250 = %2. Santrale yaklaştıkça oran artmaktadır; bu da radyasyonun mutasyon sıklığını artırdığı düşüncesiyle uyumludur. B seçeneği yalnız sayıları karşılaştırıp incelenen kırlangıç sayısını hesaba katmayan öğrencinin seçimidir.")
# 48
def _bolunme():
    def f(ax):
        Y=[3.3,2.2,1.1,0]; et=["Başlangıç","1. bölünme\nsonrası","2. bölünme\nsonrası","3. bölünme\nsonrası"]
        poz=[[3.5]]
        for d in range(1,4):
            poz.append([x for p in poz[-1] for x in (p-1.75/2**(d-1),p+1.75/2**(d-1))])
        mut={(2,1)}
        for d in range(1,4):
            for i,x in enumerate(poz[d]):
                ax.plot([poz[d-1][i//2],x],[Y[d-1]-.18,Y[d]+.18],c="#888",lw=1,zorder=1)
                if (d-1,i//2) in mut: mut.add((d,i))
        for d in range(4):
            ax.text(-1.3,Y[d],et[d],ha="center",va="center",fontsize=9)
            for i,x in enumerate(poz[d]):
                m=(d,i) in mut
                ax.add_patch(mp.Ellipse((x,Y[d]),.62,.32,fc="#ef5350" if m else "#81c784",ec="#333",lw=1,zorder=3))
        ax.annotate("Mutasyon oluşuyor",xy=(poz[2][1]+.12,Y[2]+.2),xytext=(3.45,1.72),fontsize=9,ha="center",va="center",
                    arrowprops=dict(arrowstyle="-|>",color="#c62828"),color="#c62828",weight="bold")
        ax.add_patch(mp.Ellipse((5.1,3.45),.5,.26,fc="#81c784",ec="#333")); ax.text(5.45,3.45,"Normal bakteri",va="center",fontsize=9)
        ax.add_patch(mp.Ellipse((5.1,3.05),.5,.26,fc="#ef5350",ec="#333")); ax.text(5.45,3.05,"Mutasyonu taşıyan",va="center",fontsize=9)
        ax.set_xlim(-2.1,7.6); ax.set_ylim(-.4,3.8); ax.axis("off")
    return (f,(6,2.9))
CIZ["P33"]=_bolunme()
t(tip="varsayim",kalip="görselli",z="zor",g="P33",
k="Bora, bakterilerin ikiye bölünerek çoğalmasını ve bölünme sırasında oluşan bir mutasyonun yeni hücrelere aktarılmasını şemayla gösteriyor. Bölünmede bir hücrenin DNA'sı eşlenir ve iki yeni hücreye birer kopya geçer.\n\n**Bora'nın şemasında mutasyon bir kuşak önce, 1. bölünmeden sonra oluşan iki bakteriden birinde meydana gelseydi 3. bölünme sonunda kaç bakteri mutasyonu taşırdı?**",
s=["4","2","8","1"],
cel=[None,"Bu, şemadaki mevcut durumdur; mutasyon bir kuşak önce oluşsaydı daha fazla bakteriye aktarılırdı.",
     "Sekiz bakterinin hepsinin mutasyon taşıması için mutasyonun başlangıçtaki bakteride oluşması gerekirdi.",
     "Mutasyonlu bakteri bölündükçe mutasyon yeni hücrelerin hepsine aktarılır; tek bakteride kalmaz."],
coz="Şemada mutasyon 2. bölünmeden sonra oluşan dört bakteriden birinde ortaya çıkmış ve bu bakterinin 3. bölünmede oluşturduğu iki bakteriye aktarılmıştır; sekiz bakteriden ikisi mutasyonu taşır. Mutasyon bir kuşak önce, 1. bölünmeden sonraki iki bakteriden birinde oluşsaydı bu bakteriden türeyen bakterilerin hepsi mutasyonu taşırdı: 1 → 2 → 4. Böylece 3. bölünme sonunda sekiz bakteriden dördü mutasyonlu olurdu.")
# 49
def _boncuk():
    def f(ax):
        renk=["#e53935","#fb8c00","#fdd835","#43a047","#1e88e5","#8e24aa"]; harf="ABCDEF"
        for sat,(et,idx) in enumerate((("1. tel: normal kromozom modeli",range(6)),("2. tel: değişmiş kromozom modeli",[0,1,4,5])) ):
            y=1.6-sat*1.6
            ax.text(-.2,y+.55,et,fontsize=9.5,weight="bold")
            n=len(idx); ax.plot([0,(n-1)*.8+.8],[y,y],c="#795548",lw=3,zorder=1)
            for j,i in enumerate(idx):
                ax.add_patch(mp.Circle((.4+j*.8,y),.32,fc=renk[i],ec="#333",lw=1,zorder=3))
                ax.text(.4+j*.8,y,harf[i],ha="center",va="center",fontsize=10,weight="bold",zorder=4)
        ax.set_xlim(-.4,5.4); ax.set_ylim(-.6,2.4); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5,2.4))
CIZ["P34"]=_boncuk()
t(tip="model_benzetme",kalip="görselli",z="orta",g="P34",
k="İpek, bir kromozomu modellemek için tele boncuklar diziyor; her boncuk kromozom üzerindeki bir gen bölgesini temsil ediyor. Ardından ikinci bir tel hazırlayarak bir hücrede oluşan değişikliği gösteriyor.\n\n**İpek'in boncuk modelinde gösterdiği değişiklik için aşağıdakilerden hangisi söylenebilir?**",
s=["Kromozomun C ve D gen bölgelerini taşıyan parçası kaybolmuştur; bu, kromozomun yapısında oluşan bir mutasyondur.",
   "Hücredeki kromozom sayısı artmıştır; bu, kromozom sayısında oluşan bir mutasyondur.",
   "Kromozoma yeni gen bölgeleri eklenmiştir; bu değişiklik canlıya yeni özellikler kazandırır.",
   "Gen bölgelerinin sırası değişmiş, ancak bütün gen bölgeleri kromozomda kalmıştır."],
cel=[None,"Modelde tek bir tel, yani tek bir kromozom vardır; değişen kromozom sayısı değil, kromozomun yapısıdır.",
     "2. telde yeni boncuk yoktur; tersine C ve D boncukları eksiktir.",
     "A, B, E ve F boncuklarının sırası aynıdır; C ve D boncukları ise modelde bulunmamaktadır."],
coz="1. telde A, B, C, D, E, F gen bölgeleri vardır; 2. telde ise A, B, E, F bulunur. C ve D'yi taşıyan parça kopup kaybolmuştur. Bu durum kromozomun yapısında oluşan kalıcı bir değişikliktir, yani mutasyondur. Kaybolan bölgedeki genlerin taşıdığı bilgiler de kaybolduğu için bu tür mutasyonlar genellikle canlıya zarar verir.")
# 50
def _petri():
    import random; random.seed(7)
    def f(ax):
        for cx,n,et in ((0,70,"1. kap:\nantibiyotiksiz besin"),(3.2,3,"2. kap:\nantibiyotikli besin")):
            ax.add_patch(mp.Circle((cx,0),1.3,fc="#fff3c4",ec="#8d6e63",lw=2))
            k=0
            while k<n:
                x,y=random.uniform(-1.1,1.1),random.uniform(-1.1,1.1)
                if x*x+y*y<1.1**2: ax.add_patch(mp.Circle((cx+x,y),.06,fc="#f5f5f5",ec="#757575",lw=.7)); k+=1
            ax.text(cx,-1.55,et,ha="center",va="top",fontsize=9.5)
        ax.set_xlim(-1.6,4.8); ax.set_ylim(-2.3,1.5); ax.set_aspect("equal"); ax.axis("off")
    return (f,(4.6,2.8))
CIZ["P35"]=_petri()
t(tip="deney_yorumlama",kalip="görselli",z="kolay",g="P35",
k="Bir mikrobiyoloji laboratuvarında aynı bakteri kültüründen eşit miktarda örnek iki kaba ekiliyor. Kaplardan biri yalnız besin, diğeri besinle birlikte bakterileri öldüren bir antibiyotik içeriyor. İki gün sonra kaplardaki koloniler (beyaz noktalar) inceleniyor.\n\n**Kapların çizimine göre 2. kapta üreyen kolonilerle ilgili en uygun açıklama aşağıdakilerden hangisidir?**",
s=["Bu kolonilerin bakterilerinde, antibiyotiğin etkisinden kurtulmalarını sağlayan bir mutasyon bulunmaktadır.",
   "Bu bakteriler antibiyotiği besin olarak kullanıp daha hızlı çoğalmıştır.",
   "2. kaptaki bütün bakteriler antibiyotiğe karşı dayanıklıdır.",
   "Antibiyotik, 1. kaptaki bakterileri de etkileyerek sayılarını azaltmıştır."],
cel=[None,"Antibiyotik bakterileri öldüren bir maddedir; 2. kapta koloni sayısının çok az olması bunu gösterir.",
     "2. kapta yalnız üç koloni vardır; ekilen bakterilerin büyük çoğunluğu ölmüştür.",
     "1. kapta antibiyotik yoktur ve koloni sayısı çok fazladır."],
coz="1. kapta çok sayıda koloni ürerken antibiyotikli 2. kapta yalnız üç koloni üremiştir; bakterilerin büyük çoğunluğu antibiyotikle ölmüştür. Üreyebilen az sayıdaki bakterinin DNA'sında, antibiyotiğin etkisinden kurtulmalarını sağlayan bir değişiklik, yani mutasyon bulunduğu düşünülür. Bu örnek, mutasyonların bazen canlıya yarar sağlayabildiğini de gösterir.")

# ===================== OYSS =====================
# O1 — deney tasarımı
o(tip="deney_tasarimi",z="orta",
k="Bir bilim kulübü, güneşten gelen UV ışınlarının canlılarda mutasyonlara yol açıp açmadığını araştırmak istiyor. Kulübün elinde bir maya türü, besin ortamlı petri kapları, bir UV lambası ve alüminyum folyo var. Bu maya türünde mutasyon geçiren hücreler kırmızı renkli koloniler oluşturuyor.",
p=[("Kulübün sınayabileceği bir hipotez yazınız.","Örnek: Maya hücrelerinin UV ışığına maruz kalma süresi arttıkça kırmızı renkli koloni sayısı artar.",2,
    "UV ile mutasyon arasında ilişki kurup ölçülecek sonucu (kırmızı koloni sayısı) belirtmeyen hipotez 1 puan."),
   ("Deneyin nasıl kurulacağını kontrol grubunu da belirterek açıklayınız.","Eşit miktarda maya aynı besin ortamlı kaplara ekilir. Bir kap folyoya sarılarak UV almaz (kontrol grubu); diğer kaplar farklı sürelerde (ör. 10, 20, 30 saniye) UV lambası altında tutulur. Kaplar aynı sıcaklıkta bekletilir ve kırmızı koloniler sayılır.",3,
    "Farklı UV süreleri kurup kontrol grubunu belirtmeyen cevap 2 puan; yalnız \"mayayı UV'ye tutarız\" diyen cevap 1 puan."),
   ("Sabit tutulması gereken iki değişken yazınız ve neden sabit tutulmaları gerektiğini açıklayınız.","Maya miktarı, besin ortamı, sıcaklık, bekletme süresi. Bunlar değişirse koloni sayısındaki farkın UV'den mi yoksa bu etkenlerden mi kaynaklandığı anlaşılamaz.",2,
    "İki değişkeni doğru yazıp nedenini açıklamayan cevap 1 puan.")])
# O2 — grafik
CIZ["P36"]=cizgi_g([0,1,2,3,4],[[3,4,3,4,3],[3,9,16,24,31]],["Normal besin ortamı","Katkı maddesi eklenmiş ortam"],"Bekletme süresi (gün)","Mutant koloni sayısı",ylim=(0,36),gen=(5.4,3.1))
o(tip="deney_yorumlama",z="orta",g="P36",
k="Bir gıda güvenliği laboratuvarı, bir boya katkı maddesinin bakterilerde mutasyona yol açıp açmadığını inceliyor. Aynı bakteri türü, biri normal besin ortamı, diğeri katkı maddesi eklenmiş besin ortamı olan iki kapta yetiştiriliyor ve her gün mutant koloniler sayılıyor. Veriler temsilîdir.",
p=[("İki ortamdaki mutant koloni sayılarının zamanla nasıl değiştiğini karşılaştırınız.","Normal ortamda mutant koloni sayısı 3-4 civarında sabit kalmıştır; katkı maddesi eklenmiş ortamda ise 3'ten 31'e kadar düzenli olarak artmıştır.",2,
    "Yalnız bir ortamdaki değişimi doğru yazan cevap 1 puan."),
   ("Normal besin ortamında da birkaç mutant koloni görülmesinin nedenini açıklayınız.","Mutasyonlar hiçbir dış etken olmadan, DNA eşlenirken oluşan hatalarla kendiliğinden de ortaya çıkabilir.",2,
    "\"Ortam kirlenmiştir\" gibi kanıta dayanmayan bir neden yazan cevap 0 puan; kendiliğinden oluşmayı belirtip DNA eşlenmesiyle ilişkilendirmeyen cevap 1 puan."),
   ("Bu sonuçlara göre laboratuvar katkı maddesi hakkında nasıl bir öneride bulunmalıdır? Gerekçesiyle yazınız.","Katkı maddesi bakterilerde mutasyon sıklığını artırdığı için gıdalarda kullanılmamalı ya da kullanılmadan önce ayrıntılı olarak araştırılmalıdır; mutasyona yol açan maddeler insan hücrelerinde de DNA'yı değiştirebilir.",2,
    "Öneriyi yazıp gerekçesini grafikteki artışa ya da DNA'ya etkisine dayandırmayan cevap 1 puan.")])
# O3 — beyaz kaplan
GEM["P37"]=("""One panel, a zoo enclosure with green grass and a small pond. An adult Bengal tiger mother with normal ORANGE fur and black stripes lies on the grass. Beside her play three cubs: two cubs have normal orange fur with black stripes, and one cub has WHITE fur with dark stripes and blue eyes. A wooden shelter in the background. No people, no text, no numbers.""",[])
o(tip="neden_sonuc",z="zor",g="P37",
k="Bir hayvanat bahçesinde turuncu tüylü iki Bengal kaplanının yavrularından biri beyaz tüylü doğuyor. Uzmanlar beyaz tüyün, turuncu renk maddesinin yapımını sağlayan gendeki bir değişiklikten kaynaklandığını ve bu genin çekinik olarak aktarıldığını açıklıyor.",
p=[("Beyaz tüylü yavrudaki bu farklılığın bir mutasyon örneği olduğunu iki gerekçeyle açıklayınız.","Farklılık gendeki (DNA'daki) kalıcı bir değişiklikten kaynaklanmaktadır ve yavruya ebeveynlerinden kalıtsal olarak aktarılmıştır; çevre koşullarıyla oluşmuş geçici bir değişiklik değildir.",2,
    "Yalnız bir gerekçe (gen değişikliği ya da kalıtsal aktarım) yazan cevap 1 puan."),
   ("Anne ve babası turuncu olduğu hâlde yavrunun beyaz doğmasını açıklayınız.","Anne ve baba değişmiş çekinik geni taşımaktadır ama baskın turuncu gen nedeniyle turuncudur. Yavru her birinden değişmiş geni alınca beyaz tüy ortaya çıkmıştır.",3,
    "Ebeveynlerin taşıyıcı olduğunu söyleyip yavrunun iki çekinik gen aldığını açıklamayan cevap 2 puan; yalnız \"genler değişmiş\" diyen cevap 1 puan."),
   ("Beyaz tüyün doğada yaşayan bir kaplan için yararlı mı zararlı mı olabileceğini gerekçesiyle tartışınız.","Zararlı olabilir; beyaz tüy ormanda kaplanın gizlenmesini zorlaştırır, avına fark edilmeden yaklaşamaz ve besin bulmakta zorlanabilir.",2,
    "Gerekçe yazmadan yalnız \"zararlı\" diyen cevap 0 puan; gerekçeyi kamuflajla ilişkilendirmeden genel bir ifadeyle yazan cevap 1 puan.")])
# O4 — orak hücre baz dizisi
CIZ["P38"]=dna_dizi([("Normal gen","CTGAGGAG"),("Orak hücre geni","CTGTGGAG")],gen=(5.6,2.3))
o(tip="karsilastirma",z="orta",g="P38",
k="Orak hücre anemisinde alyuvarlar yuvarlak yerine orak biçiminde olur; bu hücreler damarlarda tıkanmalara yol açabilir ve oksijen taşıma yetenekleri azalır. Hastalık, kanda oksijen taşıyan proteinin yapımını sağlayan gendeki bir değişiklikten kaynaklanır.",
p=[("Normal gen ile orak hücre genindeki baz dizilerini karşılaştırarak farkı yazınız.","İki dizi de sekiz bazdır; dördüncü sıradaki A bazı orak hücre geninde T bazıyla yer değiştirmiştir.",2,
    "Bir baz farkını görüp hangi bazın hangisine dönüştüğünü yazmayan cevap 1 puan."),
   ("Tek bir bazın değişmesinin hastalığa nasıl yol açtığını açıklayınız.","Gendeki baz dizisi proteinin yapısını belirler. Tek bir bazın değişmesi oksijen taşıyan proteinin yapısını değiştirir; bu değişmiş protein alyuvarların orak biçimini almasına ve oksijen taşımanın aksamasına neden olur.",3,
    "Baz değişikliğini proteinle ilişkilendirip alyuvarların biçimine bağlamayan cevap 2 puan; yalnız \"gen bozulmuştur\" diyen cevap 1 puan."),
   ("Bu mutasyonun kuşaktan kuşağa aktarılabilmesi için hangi hücrelerde bulunması gerektiğini açıklayınız.","Üreme hücrelerinde (sperm ya da yumurta) bulunmalıdır; döllenmeyle oluşan yavru bu hücrelerdeki DNA'yı alır.",2,
    "\"Kan hücrelerinde\" gibi vücut hücresi yazan cevap 0 puan; üreme hücresini yazıp nedenini açıklamayan cevap 1 puan.")])
# O5 — deney tasarımı (güneş kremi)
o(tip="deney_tasarimi",z="zor",
k="Bir kozmetik firması, yeni geliştirdiği güneş kreminin UV ışınlarının yol açtığı DNA değişikliklerine karşı koruyup korumadığını sınamak istiyor. Firma, UV ışığıyla mutasyon geçirdiğinde renk değiştiren koloniler oluşturan bir bakteri türü, saydam plastik kapaklı petri kapları ve bir UV lambası kullanacak.",
p=[("Kremin koruyucu etkisini sınamak için deney düzeneğini açıklayınız.","Eşit miktarda bakteri ekilmiş kaplar hazırlanır. Bir grubun saydam kapağına ince bir krem tabakası sürülür, diğer grubun kapağına krem sürülmez. İki grup aynı UV lambası altında aynı süre bekletilir; renk değiştiren koloniler sayılır.",3,
    "Kremli ve kremsiz grupları kurup UV süresinin ve uzaklığının eşit olacağını belirtmeyen cevap 2 puan; yalnız \"kremi sürüp bakarız\" diyen cevap 1 puan."),
   ("Deneye hiç UV ışığı almayan üçüncü bir grup eklenmesinin neden yararlı olacağını açıklayınız.","UV almayan grupta görülen renk değiştiren koloniler kendiliğinden oluşan mutasyonları gösterir; kremli gruptaki sonuç bununla karşılaştırılarak kremin UV etkisini ne kadar azalttığı anlaşılır.",2,
    "Grubun kontrol amaçlı olduğunu söyleyip kendiliğinden oluşan mutasyonlarla ilişkilendirmeyen cevap 1 puan."),
   ("Krem etkiliyse sonuçların nasıl olmasını beklersiniz? Gruplar arası karşılaştırma yaparak yazınız.","Kremli gruptaki renk değiştiren koloni sayısı kremsiz gruptakinden belirgin biçimde az olur ve UV almayan gruptaki sayıya yaklaşır.",2,
    "Yalnız \"kremli grupta daha az koloni olur\" diyen cevap 1 puan.")])
# O6 — baba yaşı tablosu
CIZ["P39"]=tablo(["Babanın yaşı\n(yıl)","İncelenen\naile sayısı","Çocukta bulunan yeni\nmutasyon (ortalama)"],
                 [["20","25","25"],["30","25","45"],["40","25","65"]],gen=(5.4,1.9))
o(tip="veri_yorumlama",z="zor",g="P39",
k="Genetik araştırmacılar, anne ve babanın DNA'sında bulunmayıp çocukta ilk kez ortaya çıkan yeni mutasyonları sayıyor. Çalışmada babaların yaşı ile çocuklardaki yeni mutasyon sayısı arasındaki ilişki inceleniyor. Veriler temsilîdir.",
p=[("Babanın yaşı ile çocukta bulunan yeni mutasyon sayısı arasındaki ilişkiyi yazınız.","Babanın yaşı arttıkça çocukta bulunan yeni mutasyon sayısı artmaktadır; her 10 yılda ortalama 20 mutasyon artış vardır.",2,
    "İlişkiyi doğru yazıp tablodaki artış miktarını belirtmeyen cevap 1 puan."),
   ("Erkeklerde sperm hücreleri yaşam boyunca bölünmeyle üretilir. Bu bilgiyi kullanarak tablodaki ilişkiyi açıklayınız.","Her bölünmede DNA eşlenir ve eşlenme sırasında kendiliğinden hatalar oluşabilir. Yaşlı babaların sperm üreten hücreleri daha fazla bölünmüş olduğu için bu hücrelerde daha fazla mutasyon birikmiş olur ve bunlar çocuğa aktarılır.",3,
    "Bölünme sayısının yaşla arttığını söyleyip DNA eşlenmesindeki hatalarla ilişkilendirmeyen cevap 2 puan; yalnız \"yaşlandıkça hücreler yıpranır\" diyen cevap 1 puan."),
   ("Çocuklarda yeni mutasyonların çoğu hiçbir hastalığa yol açmaz. Bunun olası nedenini açıklayınız.","Mutasyonların bir kısmı etkisizdir; DNA'nın protein yapımında görev almayan bölgelerinde oluşabilir ya da proteinin işlevini değiştirmeyebilir.",2,
    "\"Etkisiz mutasyonlar vardır\" deyip nedenini açıklamayan cevap 1 puan.")])
# O7 — deri kanseri süreci
CIZ["P40"]=akis2([["Güneşten gelen UV ışınları","Deri hücresinin DNA'sında hasar","Hasar onarılamaz: ?","Hücre denetimsiz bölünür","Ben ya da tümör oluşur"]],gen=(6,1.4),fs=9,w=1.75)
o(tip="surec_siralama",z="orta",g="P40",
k="Bir dermatoloji kliniği, uzun süre korunmasız güneşlenmenin deri kanserine nasıl yol açabileceğini hastalarına bir akış şemasıyla anlatıyor. Şemanın ortasındaki kutuda bir kavramın adı eksik bırakılmıştır.",
p=[("Akış şemasındaki \"?\" yerine gelmesi gereken kavramı yazınız ve tanımlayınız.","Mutasyon; DNA'nın yapısında meydana gelen kalıcı değişikliktir.",2,
    "Kavramı doğru yazıp tanımlamayan cevap 1 puan."),
   ("Bu süreçle oluşan deri kanserinin hastanın çocuklarına kalıtsal olarak geçip geçmeyeceğini açıklayınız.","Geçmez. Mutasyon deri hücresinde, yani bir vücut hücresinde oluşmuştur; üreme hücrelerinde bulunmadığı için çocuklara aktarılmaz.",3,
    "\"Geçmez\" deyip vücut hücresi-üreme hücresi ayrımını yapmayan cevap 1 puan; vücut hücresi olduğunu belirtip üreme hücresiyle karşılaştırmayan cevap 2 puan."),
   ("Şemadaki sürecin başlamasını önlemek için iki önlem yazınız.","Güneşin en etkili olduğu saatlerde güneşe çıkmamak; güneş koruyucu krem, şapka ve uzun kollu giysi kullanmak; solaryumdan kaçınmak.",2,
    "Tek önlem yazan cevap 1 puan.")])
# O8 — afiş hataları
CIZ["P41"]=kartlar([("Mutasyon afişi",["1. Mutasyon, DNA'da meydana gelen kalıcı değişikliktir.","2. Bütün mutasyonlar canlıya zarar verir.","3. Radyasyon ve bazı kimyasallar mutasyona yol açabilir.","4. Mutasyonlar yalnız dış etkenlerle oluşur.","5. Üreme hücresindeki mutasyonlar yavruya geçebilir."])],w=6.4,h=3.1,gen=(5.4,2.5),fs=9.5)
o(tip="hata_bulma",z="orta",g="P41",
k="Sınıf panosuna asılmak üzere hazırlanan mutasyon afişini inceleyen öğretmen, afişte iki bilginin yanlış olduğunu söylüyor.",
p=[("Afişteki yanlış iki bilginin numarasını yazınız.","2 ve 4.",2,
    "Yalnız birini doğru yazan ya da iki yanlışın yanına doğru bir bilgiyi de ekleyen cevap 1 puan."),
   ("Yanlış bilgileri doğru biçimde yeniden yazınız.","2: Mutasyonların bir kısmı zararlı, bir kısmı etkisiz, az bir kısmı ise yararlı olabilir. 4: Mutasyonlar dış etkenlerle oluşabildiği gibi DNA eşlenirken kendiliğinden de oluşabilir.",3,
    "Bir bilgiyi doğru düzeltip diğerini yalnız olumsuz yaparak (\"zarar vermez\" gibi) değiştiren cevap 2 puan; yalnız bir bilgiyi düzelten cevap 1 puan."),
   ("Düzelttiğiniz 2 numaralı bilgiyi destekleyen bir örnek yazınız.","Antibiyotiğe direnç kazandıran mutasyon bakteri için yararlıdır; klorofil yapamayan albino fide için mutasyon zararlıdır; bazı mutasyonlar hiçbir değişikliğe yol açmaz.",2,
    "Örneği yazıp mutasyonun etkisini (yararlı/zararlı/etkisiz) belirtmeyen cevap 1 puan.")])
# O9 — kısa bacaklı kuzu
GEM["P42"]=("""One panel, a green meadow on a small farm with a low wooden fence. A flock of eight white woolly sheep grazes. In the foreground stands one lamb with clearly very SHORT, bent legs (its belly almost touches the grass) next to its mother, which has normal long legs. Another normal lamb with long legs stands nearby for comparison. A wooden fence in the background. No people, no text, no numbers.""",[])
o(tip="varsayim",z="zor",g="P42",
k="1791 yılında bir çiftlikte normal bacaklı koyunların yavruları arasında çok kısa bacaklı bir kuzu doğuyor. Çiftçiler bu koyunun çit üstünden atlayamadığını fark ediyor ve onu çiftleştiriyor; yavrularının bir kısmı da kısa bacaklı oluyor.",
p=[("Kısa bacaklı kuzunun ortaya çıkışının bir mutasyonla açıklanabileceğini iki gerekçeyle yazınız.","Özellik ebeveynlerde yokken birdenbire ortaya çıkmıştır ve yavrulara aktarılmıştır; bu, DNA'da oluşmuş kalıtsal bir değişikliği gösterir.",2,
    "Yalnız bir gerekçe yazan cevap 1 puan."),
   ("Bu mutasyonun ebeveynlerin hangi hücrelerinde oluşmuş olabileceğini açıklayınız.","Kuzunun oluşmasını sağlayan sperm ya da yumurtada, yani ebeveynlerden birinin üreme hücresinde oluşmuştur; bu yüzden kuzunun bütün hücrelerinde bulunur ve yavrularına aktarılabilmiştir.",3,
    "Üreme hücresini yazıp kuzunun bütün hücrelerinde bulunmasıyla ya da aktarılmasıyla ilişkilendirmeyen cevap 2 puan; \"kuzunun bacak hücrelerinde\" yazan cevap 0 puan."),
   ("Bu koyunlar doğada, çitsiz bir otlakta yırtıcılarla birlikte yaşasaydı mutasyon onlar için yararlı mı olurdu? Gerekçesiyle yazınız.","Zararlı olurdu; kısa bacaklı koyunlar hızlı koşamaz ve yırtıcılardan kaçamaz. Mutasyon yalnız çiftçinin işine yarayan bir özellik kazandırmıştır.",2,
    "Gerekçeyi koşma ya da kaçmayla ilişkilendirmeyen cevap 1 puan.")])
# O10 — harf modeli
def _harf():
    def f(ax):
        satir=(("Normal cümle","ALİBALYER",None),("1. değişiklik","ALİBELYER",4),("2. değişiklik","AİBALYER",None))
        for i,(et,d,v) in enumerate(satir):
            y=-i*1.05
            ax.text(-.3,y+.3,et,ha="right",va="center",fontsize=9.5,weight="bold")
            for j,h in enumerate(d):
                x=j*.62+(j//3)*.3
                ax.add_patch(mp.FancyBboxPatch((x,y),.52,.6,boxstyle="round,pad=.02,rounding_size=.08",fc="#fffde7" if (j//3)%2==0 else "#e3f2fd",ec="#555"))
                ax.text(x+.26,y+.3,h,ha="center",va="center",fontsize=11,weight="bold")
                if j==v: ax.add_patch(mp.Rectangle((x-.06,y-.06),.64,.72,fc="none",ec="#c62828",lw=2,ls="--"))
        ax.text(2.9,-2.75,"Kutular soldan sağa üçerli gruplar hâlinde okunur.",ha="center",fontsize=9,style="italic")
        ax.set_xlim(-2.6,6.2); ax.set_ylim(-3.0,.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5.6,2.6))
CIZ["P43"]=_harf()
o(tip="model_benzetme",z="zor",g="P43",
k="Bir öğretmen, DNA'daki bazların belirli bir sırayla okunduğunu göstermek için harflerle bir model hazırlıyor. Modelde harfler DNA'daki bazları, üç harflik kelimeler ise birlikte okunan baz gruplarını temsil ediyor. Normal cümle \"ALİ BAL YER\" olarak okunuyor.",
p=[("1. ve 2. değişiklikte cümlede ne olduğunu ayrı ayrı yazınız.","1. değişiklikte beşinci harf olan A, E ile yer değiştirmiştir; cümle \"ALİ BEL YER\" olmuştur. 2. değişiklikte ikinci harf olan L silinmiştir; cümle \"AİB ALY ER\" olmuştur.",2,
    "Yalnız bir değişikliği doğru açıklayan cevap 1 puan."),
   ("Hangi değişiklik cümlenin anlamını daha çok bozmuştur? Nedenini açıklayınız.","2. değişiklik; harf silinince sonraki bütün harfler kaymış ve üç kelime de anlamsız olmuştur. 1. değişiklikte ise yalnız bir kelime değişmiştir.",3,
    "2. değişikliği seçip harflerin kaymasını açıklamayan cevap 2 puan; yalnız \"daha çok harf değişti\" diyen cevap 1 puan."),
   ("Bu modelin DNA'daki mutasyonları temsil etmede bir eksik yönünü yazınız.","Gerçek DNA'da dört çeşit baz (A, T, G, C) vardır, modelde ise birçok harf kullanılmıştır; ayrıca gerçek bir mutasyonun etkisi cümle anlamıyla değil, oluşan proteinin işleviyle ortaya çıkar.",2,
    "Eksikliği yazıp DNA'daki gerçek durumla karşılaştırmayan cevap 1 puan.")])
# O11 — mutasyon ıslahı tablosu
CIZ["P44"]=tablo(["Buğday hattı","Dekara verim\n(kg)","Bitki boyu\n(cm)","Pas hastalığına\ndayanıklılık"],
                 [["Ana çeşit (ışınlanmamış)","420","110","Düşük"],["1. hat","450","75","Düşük"],["2. hat","300","105","Yüksek"],["3. hat","440","90","Yüksek"]],gen=(6,2.2))
o(tip="karar",z="orta",g="P44",
k="Bir tarım enstitüsü, bir buğday çeşidinin tohumlarını ışınlayarak mutasyonlu yeni hatlar elde ediyor. Bölgede pas hastalığı yaygın olduğu için çiftçilere önerilecek hat seçilecek. Veriler temsilîdir.",
p=[("Enstitünün çiftçilere hangi hattı önermesi gerektiğini tablodaki verilere dayanarak açıklayınız.","3. hat; verimi ana çeşide yakın, hatta biraz yüksektir (440 kg) ve pas hastalığına dayanıklılığı yüksektir. 2. hat dayanıklıdır ama verimi çok düşüktür; 1. hattın dayanıklılığı düşüktür.",3,
    "3. hattı seçip yalnız bir ölçüte (verim ya da dayanıklılık) dayandıran cevap 2 puan; gerekçesiz seçim 1 puan."),
   ("Işınlamanın tohumlarda yeni özellikler ortaya çıkarmasını açıklayınız.","Radyasyon tohum hücrelerinin DNA'sında mutasyonlara yol açar; değişen genler bitkide boy, verim ya da hastalığa dayanıklılık gibi özelliklerin değişmesine neden olur.",2,
    "Radyasyonun DNA'yı değiştirdiğini söyleyip özelliklerin değişmesiyle ilişkilendirmeyen cevap 1 puan."),
   ("Tabloya göre mutasyonların yalnız yararlı ya da yalnız zararlı olduğu söylenebilir mi? Bir hattan örnek vererek açıklayınız.","Söylenemez. Örneğin 2. hatta dayanıklılık artmış (yararlı) ama verim düşmüştür (zararlı); mutasyonların etkileri farklı olabilir.",2,
    "\"Söylenemez\" deyip tablodan örnek vermeyen cevap 1 puan.")])
# O12 — iki durum kartı
CIZ["P45"]=kartlar([("1. durum",["Selin'in annesinin sırtında,","yıllarca güneşte çalıştıktan","sonra koyu renkli bir ben","oluştu. Benin hücrelerinde","DNA değişikliği bulundu."]),
                    ("2. durum",["Anne ve babası normal renkli","olan bir tavşan yavrusu","beyaz tüylü ve kırmızı gözlü","(albino) doğdu. Yavrunun","tüm hücrelerinde aynı gen","değişikliği bulundu."])],w=2.9,h=3.5,gen=(6,3.6),fs=9.5)
o(tip="karsilastirma",z="orta",g="P45",
k="Bir fen öğretmeni, mutasyonların vücutta nerede oluştuğunun sonuçlarını önemli ölçüde değiştirdiğini göstermek için iki durumu kartlara yazıyor.",
p=[("Her iki durumdaki mutasyonun hangi tür hücrede oluştuğunu yazınız.","1. durum: vücut hücresi (deri hücresi). 2. durum: üreme hücresi; mutasyon anne ya da babanın sperm veya yumurtasında oluşmuş ve döllenmeyle yavruya geçmiştir.",2,
    "Yalnız bir durumu doğru yazan cevap 1 puan."),
   ("2. durumda gen değişikliğinin yavrunun bütün hücrelerinde bulunmasını açıklayınız.","Yavru, değişmiş geni taşıyan üreme hücresinin döllenmesiyle oluşan tek bir hücreden gelişmiştir. Bu hücre bölündükçe DNA'sı eşlenip bütün yeni hücrelere aktarılmıştır.",3,
    "Döllenmeyi belirtip bölünmeyle bütün hücrelere aktarılmayı açıklamayan cevap 2 puan; yalnız \"kalıtsaldır\" diyen cevap 1 puan."),
   ("Hangi durumdaki değişiklik sonraki kuşaklara aktarılabilir? Gerekçesiyle yazınız.","2. durum; değişiklik yavrunun üreme hücrelerinde de bulunduğu için onun yavrularına aktarılabilir. 1. durumdaki değişiklik yalnız deri hücrelerindedir, aktarılmaz.",2,
    "Doğru durumu seçip gerekçeyi üreme hücreleriyle ilişkilendirmeyen cevap 1 puan.")])
# O13 — kafein hipotezi
CIZ["P46"]=gruplu(["1. tekrar","2. tekrar","3. tekrar"],[[6,5,7],[6,7,5]],["Kafeinsiz ortam","Kafeinli ortam"],"Mutant koloni sayısı",renk=("#90caf9","#a1887f"),ylim=10,gen=(5.4,3))
o(tip="hipotez_sinama",z="zor",g="P46",
k="Arda, \"Kafein bakterilerde mutasyona yol açar.\" hipotezini sınamak için bir deney yapıyor. Aynı bakteri türünü kafeinsiz ve kafeinli besin ortamlarında yetiştiriyor; deneyi üç kez tekrarlayarak mutant kolonileri sayıyor.",
p=[("Arda'nın sonuçları hipotezini destekliyor mu? Grafikteki verileri kullanarak açıklayınız.","Desteklemiyor. Üç tekrarda da iki ortamdaki mutant koloni sayıları birbirine çok yakındır (toplam 18 ve 18); kafein mutant koloni sayısını artırmamıştır.",3,
    "\"Desteklemiyor\" deyip verilerden karşılaştırma yapmayan cevap 1 puan; yalnız bir tekrara dayanan cevap 2 puan."),
   ("Kafeinsiz ortamda da mutant koloniler görülmesini açıklayınız.","Mutasyonlar herhangi bir etken olmadan, DNA eşlenirken oluşan hatalarla kendiliğinden de oluşur.",2,
    "Kendiliğinden oluşmayı belirtip DNA eşlenmesiyle ilişkilendirmeyen cevap 1 puan."),
   ("Deneyin üç kez tekrarlanmasının sonuca katkısını açıklayınız.","Tek bir denemede rastlantısal farklar yanıltıcı olabilir; tekrarlarda benzer sonuçların elde edilmesi sonucun güvenilir olduğunu gösterir.",2,
    "Yalnız \"daha doğru olur\" diyen cevap 1 puan.")])
# O14 — saç boyası deney tasarımı
o(tip="neden_sonuc",z="orta",kurgu="KG17",
k="UV ışınları deri hücrelerinin DNA'sında sık sık değişiklik oluşturur; hücreler bu değişikliklerin çoğunu onarır. Çok seyrek görülen kalıtsal bir hastalıkta onarımı sağlayan gen, bir mutasyon yüzünden çalışmaz. Bu hastalığa sahip çocuklar gündüz koruyucu giysi olmadan dışarı çıkamadığı için \"ay çocukları\" olarak anılır.",
p=[("Aynı süre güneşte kalan iki çocuktan ay çocuğunun deri hücrelerinde daha çok mutasyon birikmesinin nedenini açıklayınız.","İki çocuğun DNA'sında da UV ışınları değişiklik oluşturur. Sağlıklı çocukta bunların çoğu onarılır; ay çocuğunda onarımı sağlayan gen çalışmadığı için değişiklikler kalıcı hâle gelir ve birikir.",2,
    "Onarımın yapılamadığını yazıp bunu değişikliklerin kalıcı olmasıyla ilişkilendirmeyen cevap 1 puan."),
   ("Bu çocukların deri hücrelerinde güneş nedeniyle oluşan mutasyonlar ile onarım genindeki mutasyonu, sonraki kuşaklara aktarılabilme bakımından karşılaştırınız.","Güneşin deri hücrelerinde oluşturduğu mutasyonlar vücut hücrelerindedir, çocuklara aktarılmaz. Onarım genindeki mutasyon ise anne ve babadan üreme hücreleriyle gelmiştir; vücudun bütün hücrelerinde bulunur ve üreme hücreleriyle aktarılabilir.",3,
    "İki mutasyonun aktarılma durumunu doğru yazıp hücre türüyle açıklamayan cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
   ("Okula giden bir ay çocuğu için sınıfta alınabilecek bir önlem önerip bu önlemin hangi etkeni azalttığını yazınız.","Örnek: Sınıf pencereleri UV ışınlarını geçirmeyen filmle kaplanabilir. Böylece deri hücrelerine ulaşan ve DNA'yı değiştiren UV ışınları azalır.",2,
    "Uygun bir önlem yazıp UV ışınlarıyla ilişkisini belirtmeyen cevap 1 puan.")])
# O15 — görüş değerlendirme
o(tip="gorus_degerlendirme",z="kolay",
k="Okulun bilim gününde düzenlenen bir münazarada bir öğrenci, \"Mutasyonlar her zaman canlıya zarar verir; bu yüzden mutasyonlardan hiçbir canlı yarar sağlamaz.\" görüşünü savunuyor.",
p=[("Bu görüşe katılıp katılmadığınızı yazınız ve görüşün hangi bölümünün doğru olduğunu belirtiniz.","Katılmıyorum. Mutasyonların önemli bir kısmının zararlı olduğu doğrudur; ancak bazıları etkisiz, bazıları ise yararlıdır.",2,
    "Katılmadığını yazıp görüşteki doğru kısmı belirtmeyen cevap 1 puan."),
   ("Görüşü çürüten bir mutasyon örneği yazınız ve neden yararlı olduğunu açıklayınız.","Antibiyotiğe direnç sağlayan mutasyon bakterinin antibiyotikli ortamda yaşamasını sağlar; ya da ışınlamayla elde edilen hastalığa dayanıklı buğday hattı daha yüksek ürün verir.",3,
    "Örneği yazıp kime ve neden yarar sağladığını açıklamayan cevap 2 puan; yalnız \"bazı mutasyonlar yararlıdır\" diyen cevap 1 puan."),
   ("Zararlı bir mutasyon örneği yazınız.","Orak hücre anemisi, albino fidelerin klorofil üretememesi, Down sendromu.",1,
    "Kısmi puan yoktur; modifikasyon örneği (ör. bronzlaşma) yazan cevap 0 puandır.")])
