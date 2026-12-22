KOD="F.8.2.3.2"; AD="Örneklerden yola çıkarak modifikasyonu açıklar."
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
            for i,v in enumerate(s): ax.text(x[i]+(k-(n-1)/2)*w,v+(ylim or max(max(s) for s in seriler)*1.2)*.015,f"{v:g}".replace(".",","),ha="center",va="bottom",fontsize=9)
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
# ---------------------------------------------------------------- bu kazanıma özgü çizimler
def ph_skala(olcum=None,et="",gen=(6,1.9)):
    """Ortanca çiçek rengi - toprak pH ölçeği."""
    def f(ax):
        bol=((4.0,5.5,"#5c6bc0","Mavi çiçek"),(5.5,6.5,"#9575cd","Mor çiçek"),(6.5,8.0,"#f48fb1","Pembe çiçek"))
        for a,b,c,e in bol:
            ax.add_patch(mp.Rectangle((a,0),b-a,.6,fc=c,ec="#333",lw=1)); ax.text((a+b)/2,.3,e,ha="center",va="center",fontsize=9.5,weight="bold",color="white" if c!="#f48fb1" else "#333")
        for v in range(4,9): ax.plot([v,v],[0,-.12],c="#333",lw=1); ax.text(v,-.2,str(v),ha="center",va="top",fontsize=9)
        ax.text(6,-.62,"Toprağın pH değeri  (← daha asidik | daha bazik →)",ha="center",va="top",fontsize=9)
        if olcum is not None:
            ax.annotate(et,xy=(olcum,.62),xytext=(olcum,1.25),ha="center",fontsize=9.5,weight="bold",arrowprops=dict(arrowstyle="-|>",lw=1.5,color="#c62828"),color="#c62828")
        ax.set_xlim(3.7,8.3); ax.set_ylim(-1.05,1.6); ax.axis("off")
    return (f,gen)
def tavsan(etiket,gen=(5.6,3.2),renkli=True,baslik=""):
    """Himalaya tavşanı şeması. etiket: {bölge: metin}; bölgeler: kulak, burun, sirt, karin, on_ayak, arka_ayak, kuyruk."""
    def f(ax):
        k="#4e342e" if renkli else "#f5f5f5"
        ax.add_patch(mp.Ellipse((0,0),3.6,2.0,fc="#f5f5f5",ec="#555",lw=1.2,zorder=2))
        ax.add_patch(mp.Ellipse((2.0,.75),1.3,1.0,fc="#f5f5f5",ec="#555",lw=1.2,zorder=3))
        for dx,a in ((1.85,100),(2.15,80)):
            ax.add_patch(mp.Ellipse((dx,1.75),.38,1.35,angle=a-90,fc=k,ec="#555",lw=1.2,zorder=1))
        ax.add_patch(mp.Ellipse((2.62,.62),.32,.26,fc=k,ec="#555",lw=1,zorder=4))
        ax.add_patch(mp.Circle((2.2,.9),.07,fc="#c62828",ec="none",zorder=4))
        ax.add_patch(mp.Ellipse((1.1,-1.02),.7,.3,fc=k,ec="#555",lw=1,zorder=3))
        ax.add_patch(mp.Ellipse((-1.2,-1.0),1.1,.36,fc=k,ec="#555",lw=1,zorder=3))
        ax.add_patch(mp.Circle((-1.85,.25),.3,fc=k,ec="#555",lw=1,zorder=1))
        P={"kulak":((2.0,2.4),(3.6,2.5)),"burun":((2.72,.6),(4.0,.9)),"sirt":((0,.75),(-.2,2.2)),"karin":((0,-.5),(.2,-1.9)),
           "on_ayak":((1.1,-1.05),(2.6,-1.6)),"arka_ayak":((-1.3,-1.05),(-2.6,-1.75)),"kuyruk":((-2.05,.3),(-3.3,1.1))}
        for b,m in etiket.items():
            p,q=P[b]; ax.annotate(m,xy=p,xytext=q,fontsize=9,ha="center",va="center",bbox=dict(boxstyle="round,pad=.25",fc="#fffde7",ec="#8d6e63"),
                                  arrowprops=dict(arrowstyle="-",lw=.9,color="#555"),zorder=6)
        if baslik: ax.set_title(baslik,fontsize=9.5)
        ax.set_xlim(-4.2,4.8); ax.set_ylim(-2.3,2.9); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)

# ===================== TEST =====================
# 1
GEM["P01"]=("""Two panels side by side showing two front gardens of neighbouring houses with similar low white fences. Each garden has one large hydrangea bush of the same size and the same leaf shape. Panel 1: the hydrangea has clearly BLUE flower heads, and the soil around it is dark and peaty. Panel 2: the hydrangea has clearly PINK flower heads, and the soil around it is pale and chalky with small white stones. Same daylight in both panels. No people, no text, no numbers.""",["1. bahçe","2. bahçe"])
t(tip="neden_sonuc",kalip="görselli",z="kolay",g="P01",
k="Komşu iki ailenin bahçelerine, aynı ortanca bitkisinden kesilen dallardan (çeliklerden) yetiştirilen fideler dikiliyor. Bu yüzden iki bitkinin genleri aynıdır. Birkaç yıl sonra iki bahçedeki bitkiler farklı renkte çiçek açıyor.\n\n**Fotoğraftaki iki ortancanın farklı renkte çiçek açmasının nedeni aşağıdakilerden hangisidir?**",
s=["Bahçelerin topraklarının farklı özellikte olması","Bitkilerin genlerinin farklı olması",
   "Bitkilerden birinin çiçek rengi geninde mutasyon oluşması","Bitkilerin farklı ana bitkilerden yetiştirilmiş olması"],
cel=[None,"İki bitki aynı ana bitkinin çeliklerinden yetiştirildiği için genleri aynıdır.",
     "Mutasyon yalnız bir bitkide ve rastlantısal olarak oluşur; toprağın farklı olduğu iki bahçedeki renk farkını açıklamaz.",
     "Metinde iki fidenin de aynı ortanca bitkisinin çeliklerinden yetiştirildiği belirtilmiştir."],
coz="Çelikle çoğaltılan bitkiler ana bitkiyle aynı genlere sahiptir. Fotoğraftaki bahçelerin toprakları farklıdır: birinde koyu renkli, asidik turba toprağı, diğerinde açık renkli, kireçli toprak vardır. Ortancanın çiçek rengi toprağın asitliğine göre değişir; bu fark genlerden değil çevreden kaynaklanır ve modifikasyon örneğidir.")
# 2
CIZ["P02"]=sutun(["15","20","25","30","35"],[100,98,90,12,0],"Kırmızı çiçek açan\nbitki (%)",renk=["#e53935","#e53935","#e57373","#ef9a9a","#eeeeee"],xl="Seranın sıcaklığı (°C)",ylim=115,gen=(5,3.1))
t(tip="deney_yorumlama",kalip="grafikli",z="orta",g="P02",
k="Bir süs bitkisi üreticisi, aynı ana bitkiden çoğaltılan çuha çiçeklerini sıcaklıkları farklı beş serada yetiştiriyor ve çiçeklenme döneminde kırmızı çiçek açan bitkileri sayıyor. Kırmızı açmayan bitkilerin çiçekleri beyazdır. Veriler temsilîdir.\n\n**Üreticinin grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
s=["Aynı genlere sahip çuhalar farklı sıcaklıklarda farklı renkte çiçek açabilir.",
   "Sıcaklık arttıkça kırmızı çiçek açan bitkilerin oranı artmaktadır.",
   "35 °C'de yetiştirilen bitkilerin genleri değişmiştir.",
   "Çiçek rengi sıcaklıktan etkilenmemektedir."],
cel=[None,"Grafikte oran 15 °C'de %100 iken 35 °C'de %0'a düşmektedir; sıcaklık arttıkça azalmaktadır.",
     "Bitkiler aynı ana bitkiden çoğaltılmıştır; renk farkı genlerin değişmesinden değil, sıcaklıktan kaynaklanır.",
     "Kırmızı çiçekli bitki oranı sıcaklığa bağlı olarak %100'den %0'a kadar değişmiştir."],
coz="Grafikte 15-25 °C'deki seralarda bitkilerin büyük çoğunluğu kırmızı çiçek açarken 30 °C'de bu oran %12'ye, 35 °C'de %0'a düşmektedir. Bitkiler aynı ana bitkiden çoğaltıldığı için genleri aynıdır; renk farkını sıcaklık oluşturmuştur. Genlerde değişiklik olmadan çevre etkisiyle oluşan bu tür farklara modifikasyon denir.")
# 3
GEM["P03"]=("""Three panels in a row showing the same white Himalayan rabbit (white body, dark brown ears, nose, feet and tail, red eyes) in a veterinary research room. Panel 1: a small square patch of fur on the rabbit's white back has been shaved, showing pink skin. Panel 2: an ice pack wrapped in cloth is fixed with a soft bandage over the shaved patch on the back. Panel 3: weeks later, new fur has grown on that patch and it is DARK BROWN, forming a clear dark square on the otherwise white back. No people, no text, no numbers.""",["1. aşama","2. aşama","3. aşama"])
t(tip="hipotez_sinama",kalip="görselli",z="zor",g="P03",
k="Himalaya tavşanlarının gövdesi beyaz, kulak, burun, ayak ve kuyruk uçları ise koyu renklidir. Veteriner hekim Sinan Bey, \"Koyu tüy rengini sağlayan gen vücudun her yerinde bulunur; ancak yalnız düşük sıcaklıkta etkisini gösterir.\" hipotezini sınıyor.\n\n**Sinan Bey'in deney aşamalarının sonucu hipotez için ne gösterir?**",
s=["Hipotezi destekler; soğutulan sırt bölgesinde yeni çıkan tüylerin koyu olması, koyu renk geninin sırt hücrelerinde de bulunduğunu ve soğukta etkin olduğunu gösterir.",
   "Hipotezi çürütür; sırtta koyu tüyler çıkması, buz uygulamasının sırt hücrelerinin genlerini değiştirdiğini gösterir.",
   "Hipotez hakkında bilgi vermez; deney yalnız bir tavşanın sırtında yapılmıştır ve tüy rengi gözlenemez.",
   "Hipotezi destekler; ancak sonuç koyu tüy geninin yalnız kulak, burun ve ayaklarda bulunduğunu gösterir."],
cel=[None,"Buz genleri değiştirmez; sıcaklık düşünce sırt hücrelerinde zaten bulunan genin etkisi ortaya çıkar.",
     "3. aşamada sırttaki tıraşlı bölgenin koyu renkli tüylerle kaplandığı açıkça görülmektedir.",
     "Sırtta da koyu tüy çıkması, genin yalnız uç bölgelerde değil sırt hücrelerinde de bulunduğunu gösterir."],
coz="1. aşamada sırttaki beyaz tüyler tıraş ediliyor, 2. aşamada bu bölge buzla soğutuluyor, 3. aşamada bölgede koyu renkli tüyler çıkıyor. Sırt hücrelerinde koyu renk geni olmasaydı soğutma koyu tüy çıkaramazdı; demek ki gen sırtta da vardır ve düşük sıcaklıkta etkisini gösterir. Hipotez desteklenir. Değişen genler değil, genin etkisini gösterdiği ortam sıcaklığıdır; bu bir modifikasyondur.")
# 4
CIZ["P04"]=kartlar([("Model",["Aynı tarifle yapılan iki kek","farklı fırınlarda pişiriliyor.","Biri kabarık ve açık renkli,","diğeri basık ve koyu oluyor."]),
                    ("Gerçek durum",["Aynı genlere sahip iki fide","farklı ortamlarda büyüyor.","Biri uzun ve yeşil,","diğeri kısa ve soluk oluyor."])],w=2.9,h=2.45,gen=(6,2.6),fs=9.5)
t(tip="model_benzetme",kalip="görselli",z="kolay",g="P04",
k="Fen bilimleri öğretmeni Gülay Hanım, modifikasyonu bir benzetmeyle anlatmak için iki kart hazırlıyor.\n\n**Gülay Hanım'ın kartlarındaki modelde kek tarifi gerçek durumdaki hangi kavramı temsil eder?**",
s=["Genler","Fırının sıcaklığı","Fidenin büyüdüğü ortam","Fidelerin boyu"],
cel=[None,"Fırının sıcaklığı, canlıyı etkileyen çevre koşullarını temsil eder.",
     "Fidenin büyüdüğü ortam modeldeki fırına karşılık gelir.",
     "Fidelerin boyu, modeldeki keklerin görünüşü gibi ortaya çıkan sonuçtur."],
coz="Modelde iki kek aynı tarifle yapılmış, farklı fırınlarda farklı görünüşte olmuştur. Gerçek durumda iki fide aynı genlere sahiptir ve farklı ortamlarda farklı görünmüştür. Bu yüzden değişmeyen tarif genleri, farklı fırınlar çevre koşullarını, keklerin görünüşü ise canlının özelliklerini temsil eder.")
# 5
CIZ["P05"]=tablo(["Özellik","Ankara'da büyüyen\nkardeş","İzmir'de büyüyen\nkardeş"],
                 [["Boy (cm)","176","171"],["Kütle (kg)","72","64"],["Ten rengi","Açık","Bronz"],["Kan grubu","A Rh+","A Rh+"]],gen=(5.4,2.5))
t(tip="karsilastirma",kalip="tablolu",z="orta",g="P05",
k="Tek yumurta ikizi iki kardeş bebekken farklı ailelerin yanına verilmiş ve farklı şehirlerde büyümüştür. Yirmi yaşında bir araştırma için ölçümleri yapılıyor.\n\n**Kardeşlerin ölçüm tablosundaki özelliklerden hangisi çevre koşullarından etkilenmeyen bir özelliktir?**",
s=["Kan grubu","Boy","Kütle","Ten rengi"],
cel=[None,"Boylar arasında 5 cm fark vardır; beslenme gibi çevre koşulları boyu etkilemiştir.",
     "Kütleler 72 ve 64 kg'dır; beslenme ve yaşam biçimi kütleyi etkilemiştir.",
     "Güneşli bir şehirde büyüyen kardeşin teni bronzlaşmıştır; ten rengi güneşten etkilenmiştir."],
coz="Tek yumurta ikizlerinin genleri aynıdır. Tabloda boy, kütle ve ten rengi farklıdır; bu farklar beslenme, yaşam biçimi ve güneş ışığı gibi çevre koşullarından kaynaklanan modifikasyonlardır. Kan grubu ise iki kardeşte de aynıdır; bu özellik genlerle belirlenir ve çevre koşullarıyla değişmez.")
# 6
t(tip="olumsuz_kok",kalip="bağlam",z="kolay",
k="Bir bilim dergisinin çocuk sayfasında, canlılarda çevre koşullarının etkisiyle görülen değişikliklere örnekler sıralanıyor. Editör, listeye yanlışlıkla genlerden kaynaklanan bir örneğin de eklendiğini fark ediyor.\n\n**Dergideki listede yer alan örneklerden hangisi modifikasyon <u>değildir</u>?**",
s=["Anne ve babası normal renkli olan bir yavrunun albino doğması",
   "Düzenli spor yapan bir kişinin kaslarının gelişmesi",
   "Yazın güneşte kalan bir çocuğun teninin bronzlaşması",
   "Arı sütüyle beslenen larvanın kraliçe arıya dönüşmesi"],
cel=[None,"Kas gelişimi spor gibi bir çevre etkisiyle oluşur ve genleri değiştirmez; modifikasyondur.",
     "Bronzlaşma güneş ışığının etkisiyle oluşur; genler değişmez, modifikasyondur.",
     "Larvanın kraliçe arı olmasını beslenme belirler; modifikasyondur."],
coz="Kas gelişimi, bronzlaşma ve larvanın kraliçe arıya dönüşmesi; spor, güneş ışığı ve beslenme gibi çevre etkileriyle ortaya çıkar ve genleri değiştirmez. Bunlar modifikasyondur. Albinizm ise renk maddesinin yapımını sağlayan gendeki bir değişiklikten kaynaklanır ve kalıtsaldır; çevre etkisiyle oluşan bir değişiklik değildir.")
# 7
CIZ["P06"]=ph_skala(7.3,"Hülya Hanım'ın\nbahçe toprağı: 7,3",gen=(6,2.1))
t(tip="karar",kalip="görselli",z="kolay",g="P06",
k="Hülya Hanım bahçesindeki ortancaların mavi çiçek açmasını istiyor. Bir fidanlıkta ortanca çiçeklerinin renginin toprağın pH değerine göre nasıl değiştiğini gösteren bir ölçek görüyor ve bahçe toprağının pH değerini ölçtürüyor.\n\n**Fidanlıktaki ölçeğe göre Hülya Hanım'ın vermesi gereken en uygun karar aşağıdakilerden hangisidir?**",
s=["Toprağın pH değerini 5,5'in altına düşürecek uygun maddeler eklemek",
   "Toprağa pH değerini 8'e çıkaracak kireç eklemek",
   "Ortancaları söküp aynı toprağa mavi çiçekli bir ortancanın tohumlarını ekmek",
   "Toprağa dokunmadan ortancaları daha fazla sulamak"],
cel=[None,"pH değerini yükseltmek toprağı daha bazik yapar; ölçeğe göre çiçekler pembe kalır.",
     "Mavi çiçekli bitkinin yavruları da pH değeri 7,3 olan toprakta pembe çiçek açar; rengi toprak belirler.",
     "Sulama toprağın pH değerini mavi çiçek aralığına getirmez."],
coz="Ölçeğe göre pH değeri 5,5'in altındaki asidik topraklarda ortancalar mavi, 6,5'in üstündeki topraklarda pembe çiçek açar. Hülya Hanım'ın toprağının pH değeri 7,3'tür; bu yüzden ortancalar pembe açmaktadır. Toprağın pH değeri 5,5'in altına düşürülürse aynı bitkiler genleri değişmeden mavi çiçek açar.")
# 8

CIZ["P72"]=tablo(["Örnek","Canlı","Etkili olan koşul","Gözlenen özellik"],[["1","Kayın ağacı","Işık miktarı","Güneş alan yapraklar kalın"],["2","Sincap","Kar yağışı","Doğuştan beyaz tüylü yavru"],["3","Ortanca","Toprağın pH değeri","Mavi ya da pembe çiçek"],["4","Bal arısı","Larvanın besini","Kraliçe ya da işçi arı"]],gen=(5.8,2.1))
t(tip="hata_bulma",kalip="tablolu",z="orta",g="P72",kurgu="KG4",islev="Öğrenci her örnekteki koşulu ve gözlenen özelliği yalnız görselden alır.",
k="Duygu, modifikasyon örneklerini bir tabloda topluyor. Öğretmeni, örneklerden birinde özelliğin çevre koşulundan değil, genlerdeki kalıcı bir değişiklikten kaynaklandığını; bu nedenle o satırın tabloya ait olmadığını söylüyor.\n\n**Duygu'nun tablodan çıkarması gereken örnek hangisidir?**",
s=["2. örnek","1. örnek","3. örnek","4. örnek"],
cel=[None,"Aynı ağacın güneş alan ve gölgede kalan yaprakları aynı genlere sahiptir; kalınlık farkını ışık oluşturur.",
     "Ortancada çiçek rengi toprağın pH değerine göre değişir; bitkinin genleri aynı kalır.",
     "Larvanın kraliçe ya da işçi arıya dönüşmesini beslenme biçimi belirler; genler değişmez."],
coz="Modifikasyonda çevre koşulu, genleri değiştirmeden canlının görünüşünü etkiler. Işık, toprağın pH değeri ve besin bu biçimde etki eder; 1, 3 ve 4. örnekler doğrudur. Sincabın doğuştan beyaz tüylü olması ise renk maddesi yapımını sağlayan gendeki bir mutasyondan kaynaklanır; kar yağışı bu özelliği oluşturmaz. Beyaz tüyü karlı ortama uyum için kazanılmış sanan öğrenci bu satırdaki hatayı fark edemez.")
# 9
t(tip="onculu",kalip="öncüllü",z="orta",sira=True,dogru="I ve III",
k="Arıcılık kursunda eğitmen, aynı kovandaki kraliçe arı ve işçi arıları anlatıyor: Kraliçe arı da işçi arılar da aynı kraliçenin döllenmiş yumurtalarından gelişir. Larva dönemi boyunca yalnız arı sütüyle beslenen larvalar kraliçe arıya, arı sütüyle kısa süre beslenip sonra bal ve polenle beslenen larvalar işçi arıya dönüşür.\n\nI. Larvanın kraliçe ya da işçi arı olmasını beslenme belirler.\nII. Kraliçe arının genleri, arı sütü nedeniyle işçi arılarınkinden farklı hâle gelir.\nIII. Kraliçe arı ile işçi arı arasındaki fark bir modifikasyon örneğidir.\n\n**Eğitmenin anlattıklarına göre yargılardan hangileri doğrudur?**",
s=ONC,
cel=["III de doğrudur; genleri değiştirmeyen, beslenmeden kaynaklanan bu fark modifikasyondur.",
    "II yanlıştır; arı sütü larvanın genlerini değiştirmez, genlerin etkisinin nasıl ortaya çıkacağını etkiler.",None,
    "II yanlıştır; arı sütü genleri değiştirmez. I ise beslenmenin etkisini doğru açıklar."],
coz="Larvaların hepsi aynı kraliçenin yumurtalarından geliştiği hâlde kraliçe ya da işçi arı olmaları larva dönemindeki beslenmeye bağlıdır (I doğru). Arı sütü larvanın DNA'sını değiştirmez; aynı genler farklı beslenme koşullarında farklı görünüş ortaya çıkarır (II yanlış). Genler değişmeden çevre etkisiyle oluşan bu fark bir modifikasyondur (III doğru).")
# 10
CIZ["P08"]=tavsan({"kulak":"Kulak: 31 °C","burun":"Burun: 32 °C","sirt":"Sırt: 36 °C","karin":"Karın: 37 °C","on_ayak":"Ayak: 31 °C","kuyruk":"Kuyruk: 32 °C"},gen=(5.8,3.4))
t(tip="varsayim",kalip="görselli",z="zor",g="P08",
k="Bir araştırmacı, Himalaya tavşanının vücudunun farklı bölgelerinde deri sıcaklığını ölçüp şemaya işliyor. Bu tavşanlarda koyu renk maddesi yalnız deri sıcaklığı 34 °C'nin altında olan bölgelerde yapılmaktadır. Veriler temsilîdir.\n\n**Araştırmacının şemasındaki tavşanın kulak tüyleri tıraş edilip kulakları yeni tüyler çıkana kadar sürekli 36 °C'de tutulsaydı kulaklarda çıkan yeni tüyler nasıl olurdu?**",
s=["Beyaz olurdu; kulak derisi 34 °C'nin üstünde tutulduğu için koyu renk maddesi yapılmazdı.",
   "Koyu olurdu; kulak hücrelerinde koyu tüy geni bulunduğu için sıcaklık sonucu değiştirmez.",
   "Koyu olurdu; tıraş edilen bölgelerde her zaman koyu tüy çıkar.",
   "Beyaz olurdu; sıcaklık kulak hücrelerindeki koyu tüy genini yok ederdi."],
cel=[None,"Gen kulak hücrelerinde bulunur; ancak yalnız 34 °C'nin altında etkisini gösterir. 36 °C'de etkisi ortaya çıkmaz.",
     "Tıraş tek başına tüy rengini belirlemez; şemadaki sırt bölgesi 36 °C'dir ve tüyleri beyazdır.",
     "Sıcaklık geni yok etmez; tavşan yeniden soğuk ortama alınırsa kulak tüyleri koyu çıkar."],
coz="Şemada kulak, burun, ayak ve kuyruk gibi uç bölgelerin sıcaklığı 31-32 °C'dir; bu bölgelerde koyu renk maddesi yapılır. Sırt ve karın 36-37 °C olduğu için bu bölgelerin tüyleri beyazdır. Kulak 36 °C'de tutulursa koyu renk maddesi yapılmaz ve yeni tüyler beyaz çıkar. Gen kulak hücrelerinden kaybolmaz; yalnız etkisini göstermez.")
# 11
CIZ["P09"]=cizgi_g([26,27,28,29,30,31,32],[[0,5,15,50,80,95,100]],["Dişi yavru"],"Yumurtaların kumda geliştiği sıcaklık (°C)","Dişi yavru oranı (%)",stil=("-o",),ylim=(0,110),gen=(5.4,3.1),renk=("#00897b",))
t(tip="veri_yorumlama",kalip="grafikli",z="orta",g="P09",
k="Deniz kaplumbağaları yumurtalarını kumsallardaki kuma gömer. Bir doğa koruma ekibi, aynı türün yumurtalarını farklı sıcaklıklarda tutup çıkan yavruların cinsiyetini belirliyor. Veriler temsilîdir.\n\n**Ekibin grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
s=["Kum sıcaklığı arttıkça çıkan yavrular arasında dişilerin oranı artmaktadır.",
   "29 °C'de geliştirilen yumurtalardan çıkan yavruların hepsi dişidir.",
   "Kum sıcaklığı yavruların cinsiyetini etkilememektedir.",
   "26 °C'de geliştirilen yumurtalardan yalnız dişi yavru çıkmaktadır."],
cel=[None,"29 °C'de dişi oranı %50'dir; yavruların yarısı dişi, yarısı erkektir.",
     "Dişi oranı 26 °C'de %0 iken 32 °C'de %100'dür; sıcaklık cinsiyeti etkilemektedir.",
     "26 °C'de dişi oranı %0'dır; yavruların hepsi erkektir."],
coz="Grafikte dişi yavru oranı 26 °C'de %0, 29 °C'de %50, 32 °C'de %100'dür; sıcaklık arttıkça dişilerin oranı artar. Deniz kaplumbağalarında yavrunun cinsiyetini kumun sıcaklığı etkiler; bu, çevre koşulunun canlının özelliğini belirlemesine bir örnektir. Bu bilgi, iklim değişikliğiyle kumsalların ısınmasının kaplumbağa popülasyonlarını nasıl etkileyebileceğini de düşündürür.")
# 12
GEM["P10"]=("""One panel, a school science classroom table seen from the front. Two identical clay pots with young bean seedlings of the same size sown on the same day. Pot 1 stands in bright light next to a window; its soil is dark and moist, and a small watering can stands right beside it. Pot 2 is placed inside an open-fronted large cardboard box so that it is in darkness (the inside of the box is shaded); its soil is pale, dry and visibly cracked. A ruler lies on the table. No people, no text, no numbers.""",["1. saksı","2. saksı"])
t(tip="deney_tasarimi",kalip="görselli",z="orta",g="P10",
k="Ozan, aynı fasulye bitkisinden alınan tohumlarla \"Işık, fidelerin boyunu ve rengini etkiler.\" hipotezini sınamak için bir deney düzeneği kuruyor. Öğretmeni düzeneğin fotoğrafına bakınca sonuçların güvenilir olmayacağını söylüyor.\n\n**Fotoğraftaki deney düzeneğinde düzeltilmesi gereken hata aşağıdakilerden hangisidir?**",
s=["Saksılara aynı miktarda su verilmemesi","Fidelerin aynı bitkinin tohumlarından yetiştirilmesi",
   "Saksılardan birinin karanlıkta tutulması","Saksıların aynı büyüklükte olması"],
cel=[None,"Fidelerin aynı bitkiden gelmesi genlerin aynı olmasını sağlar; bu, deneyin doğru yanıdır.",
     "Işığın etkisini görmek için bir saksının karanlıkta tutulması gerekir; bu bağımsız değişkendir.",
     "Saksıların aynı büyüklükte olması sabit tutulan bir değişkendir; hata değildir."],
coz="Deneyde yalnız ışık değiştirilmeli, diğer koşullar aynı tutulmalıdır. Fotoğrafta ışıklı ortamdaki saksının toprağı nemli ve yanında sulama kabı vardır; karanlıktaki saksının toprağı ise kuru ve çatlaktır. Saksılar farklı miktarda su aldığı için fideler arasındaki farkın ışıktan mı yoksa sudan mı kaynaklandığı anlaşılamaz.")
# 13

t(tip="surec_siralama",kalip="bağlam",z="orta",kurgu="KG17",
k="Kar tavşanlarının tüy rengi mevsime göre değişir. Bir doğa rehberi, sonbahardan ilkbahara kadar aynı tavşanda gözlenenleri kartlara yazıyor ancak kartlar karışıyor.\nK: Yeni çıkan tüylerde koyu renk maddesi yapılmaz, tavşan beyazlaşır.\nL: Günler uzamaya başlar ve yeni çıkan tüylerde renk maddesi yeniden yapılır.\nM: Günler kısalır, tavşanın gözleri ışık alınan sürenin azaldığını algılar.\nN: Tavşan yeniden kahverengi görünür.\n\n**Rehberin sonbahardan başlayan anlatımında kartların sırası hangisi olmalıdır?**",
s=["M, K, L, N","K, M, L, N","M, L, K, N","L, N, M, K"],
cel=[None,"Tüylerin beyazlaşması, kısalan günlerin algılanmasının sonucudur; bu yüzden M, K'den önce gelir.",
     "Günlerin uzaması kışın sonuna aittir; tavşan beyazlaşmadan önce gerçekleşmez.",
     "Bu sıra ilkbahardan başlar; rehberin anlatımı ise sonbaharda günlerin kısalmasıyla başlamaktadır."],
coz="Sonbaharda günler kısalır ve tavşan bunu algılar (M). Yeni çıkan tüylerde koyu renk maddesi yapılmadığı için tavşan beyazlaşır (K). İlkbahara doğru günler uzayınca renk maddesi yeniden yapılır (L) ve tavşan kahverengi görünür (N). Tavşanın genleri bu sürede değişmez; ışık alınan süre, genlerin etkisinin nasıl ortaya çıkacağını belirler. Değişikliğin geri dönmesi modifikasyonlarda sık görülen bir durumdur.")
# 14
t(tip="gorus_degerlendirme",kalip="bağlam",z="orta",
k="Yaz tatilini sahilde geçiren üç arkadaş, tatil dönüşü bronzlaşan tenleri hakkında konuşuyor.\nNehir: \"Bronzlaşma güneş ışığının etkisiyle oluşur; genlerimiz değişmez.\"\nTuna: \"İleride çocuklarımız olursa onlar da bronz tenli doğar.\"\nAli: \"Kışın güneş ışığı azalınca tenimiz yeniden açılır.\"\n\n**Arkadaşlardan hangilerinin görüşü bilimsel olarak doğrudur?**",
s=["Nehir ve Ali","Yalnız Nehir","Nehir ve Tuna","Tuna ve Ali"],
cel=[None,"Ali de haklıdır; modifikasyonlar kalıcı değildir, güneş ışığı azalınca ten rengi açılır.",
     "Tuna yanılmaktadır; bronzlaşma genleri değiştirmediği için çocuklara aktarılmaz.",
     "Tuna'nın görüşü, modifikasyonların kalıtsal olduğu yanılgısını yansıtır."],
coz="Bronzlaşma, güneş ışığına karşı deride renk maddesinin artmasıyla oluşur ve genleri değiştirmez (Nehir haklı). Genler değişmediği için bu özellik üreme hücreleriyle çocuklara aktarılmaz (Tuna yanılıyor). Güneş ışığı azalınca deri yeniden açılır; modifikasyonlar çevre koşulu ortadan kalkınca geri dönebilir (Ali haklı).")
# 15
t(tip="dy_dizi",kalip="bağlam",z="orta",
k="Fen bilimleri dersinde Serkan Bey, modifikasyonla ilgili dört ifadeyi tahtaya yazıp öğrencilerden her birini doğru (D) ya da yanlış (Y) olarak değerlendirmelerini istiyor.\n\n• Tek yumurta ikizlerinin genleri aynıdır.\n• Güneşte bronzlaşan bir annenin bebeği bronz tenli doğar.\n• Himalaya tavşanında koyu tüy rengi geni vücudun bütün hücrelerinde bulunur.\n• Modifikasyonlar canlının DNA'sını değiştirir.\n\n**Serkan Bey'in ifadeleri sırasıyla nasıl değerlendirilmelidir?**",
s=["D, Y, D, Y","D, D, Y, Y","Y, Y, D, D","D, Y, Y, Y"],
cel=[None,"Bronzlaşma genleri değiştirmez ve bebeğe aktarılmaz; ikinci ifade yanlıştır. Koyu tüy geni sırtta da bulunur; üçüncü ifade doğrudur.",
     "Tek yumurta ikizleri aynı döllenmiş yumurtadan geliştiği için genleri aynıdır; ilk ifade doğrudur. Modifikasyon DNA'yı değiştirmez.",
     "Sırtı soğutulan Himalaya tavşanında koyu tüy çıkması, genin bütün hücrelerde bulunduğunu gösterir; üçüncü ifade doğrudur."],
coz="Tek yumurta ikizleri aynı döllenmiş yumurtadan geliştiği için genleri aynıdır (D). Bronzlaşma bir modifikasyondur ve yavrulara aktarılmaz (Y). Himalaya tavşanının soğutulan sırtında koyu tüy çıkması, koyu renk geninin vücudun her yerinde bulunduğunu gösterir (D). Modifikasyonlar DNA'yı değiştirmez; yalnız genlerin etkisini gösterdiği koşulları değiştirir (Y).")
# 16
CIZ["P12"]=agac(["Modifikasyon, genlerde değişiklik olmadan çevre etkisiyle oluşur.",
                 "Modifikasyonlar yavrulara aktarılır.","Modifikasyonlar yalnız bitkilerde görülür.",
                 "Ortanca çiçeğinin rengi toprağın pH değerinden etkilenir.","Kraliçe arı ile işçi arının farkı beslenmeden kaynaklanır.",
                 "Bronzlaşma bir modifikasyondur.","Tek yumurta ikizlerinin genleri farklıdır."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P12",kurgu="KG5",
 k="Plajda çalışan bir cankurtaran, \"Yıllardır güneşte esmerleştim; bebeğim de benim gibi bronz doğar.\" diyor. Cankurtaran, modifikasyonun tanımını ve çiçeklerin toprağa göre renk değiştirmesini doğru biliyor.\n\n**Cankurtaran, tanılayıcı ağaçta bu düşünceyle ilerlerse hangi çıkışa ulaşır?**",
 s=["1",
 "2",
 "3",
 "8"],
 cel=[None,
 "Çevrenin ortancaya etkisini bilmediği sanılmıştır; oysa bu bilgisinin doğru olduğu verilmiştir.",
 "Cankurtaranın sözü değerlendirmeye katılmamış, aktarılma ifadesi bilimsel doğruya göre Y sayılmıştır.",
 "Yanlış düşüncenin tanımla ilgili olduğu sanılıp ilk ifadede Y oku izlenmiştir."],
 coz="Cankurtaran tanımı bildiği için ilk ifadeye D der. Bronzlaşmasının bebeğine geçeceğini düşündüğünden \"Modifikasyonlar yavrulara aktarılır.\" ifadesine de D der. Ortancanın renginin topraktan etkilendiğini bilir, yine D der ve 1. çıkışa ulaşır. Modifikasyonda genler değişmediği için bronzlaşma yavruya geçmez; doğru yol 3. çıkıştır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="1"))
# 17
GEM["P13"]=("""Two panels side by side in a zoo. Panel 1: a group of three flamingos standing in a shallow pond, with bright PINK-ORANGE feathers. Panel 2: the same kind of flamingos a year later in another enclosure, with very PALE, almost WHITE feathers; next to them is a feeding trough with plain grain pellets. Same species, same body shape and size in both panels. No people, no text, no numbers.""",["1. fotoğraf","2. fotoğraf"])
t(tip="neden_sonuc",kalip="görselli",z="orta",g="P13",
k="Flamingolar tüylerine renk veren maddeleri doğada yedikleri küçük karides ve alglerden alır. Bir hayvanat bahçesinde flamingolara bir yıl boyunca yalnız bu maddeleri içermeyen tahıl yemi verilince tüylerinde değişiklik fark ediliyor.\n\n**Fotoğraflardaki flamingoların tüy renginin değişmesinin nedeni aşağıdakilerden hangisidir?**",
s=["Tüylere renk veren maddeleri besinle alamamaları","Tüy rengini belirleyen genlerinin değişmesi",
   "Yaşlandıkça bütün flamingoların renginin açılması","Tahıl yeminin tüylerdeki renk maddesini yok eden bir mutasyona yol açması"],
cel=[None,"Flamingoların genleri değişmemiştir; renk maddesi içeren besin yeniden verilirse yeni çıkan tüyler yeniden pembeleşir.",
     "Metinde değişikliğin yaşla değil, yemin değişmesiyle başladığı belirtilmektedir.",
     "Yemde renk maddesi bulunmaması mutasyona yol açmaz; yalnız tüylere renk verecek madde alınamaz."],
coz="1. fotoğraftaki flamingolar pembe-turuncu, 2. fotoğraftakiler ise neredeyse beyazdır ve yanlarında tahıl yemi vardır. Flamingoların tüy rengi besinle aldıkları renk maddelerine bağlıdır; bu maddeler alınamayınca yeni çıkan tüyler soluk olur. Genler değişmeden beslenmeye bağlı olarak oluşan bu değişiklik bir modifikasyondur.")
# 18
CIZ["P14"]=gruplu(["1. yıl:\nfarklı topraklarda","2. yıl: tohumları\naynı toprakta"],[[62,47],[36,48]],["Gübreli toprak grubu","Gübresiz toprak grubu"],"Ortalama bitki boyu (cm)",renk=("#7cb342","#d7ccc8"),ylim=75,gen=(5.4,3.1))
t(tip="karsilastirma",kalip="grafikli",z="zor",g="P14",
k="Bir tarım öğrencisi, aynı fasulye bitkisinden alınan tohumları ikiye ayırıp ilk yıl bir grubu gübreli, diğerini gübresiz toprakta yetiştiriyor. İkinci yıl iki gruptan topladığı tohumları aynı normal toprağa ekiyor. Diğer bütün koşullar iki yıl boyunca aynıdır.\n\n**Öğrencinin grafiğindeki iki yılın sonuçları karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?**",
s=["Gübrenin oluşturduğu boy farkı sonraki kuşağa aktarılmamıştır.",
   "Gübreli toprakta büyüyen bitkilerin tohumları ikinci yıl daha uzun bitkiler oluşturmuştur.",
   "Gübre, bitkilerin boy genlerini değiştirmiştir.",
   "Gübresiz toprak grubunun bitkileri her iki yılda da daha kısa kalmıştır."],
cel=[None,"İkinci yıl iki grubun ortalama boyu 47 ve 48 cm'dir; gübreli grubun tohumları daha uzun bitki oluşturmamıştır.",
     "Gübre genleri değiştirseydi ikinci yıl da boy farkı görülürdü; fark ortadan kalkmıştır.",
     "İkinci yıl gübresiz grubun tohumlarından gelen bitkiler 48 cm'dir; kısa kalmamıştır."],
coz="1. yıl gübreli topraktaki bitkiler 62 cm, gübresiz topraktakiler 36 cm'dir. 2. yıl tohumlar aynı toprağa ekilince iki grubun boyu 47 ve 48 cm olmuş, fark ortadan kalkmıştır. İlk yıldaki fark genlerden değil, topraktaki besinden kaynaklanan bir modifikasyondur; genler değişmediği için sonraki kuşağa aktarılmamıştır.")
# 19
GEM["P15"]=("""One panel, close-up cross-section view of a honeycomb frame from a beehive. On the left, several ordinary small hexagonal wax cells each contain a small white bee larva with a little yellow pollen-and-honey food. On the right, one large, elongated peanut-shaped cell hangs downward from the comb; inside it a larger white larva floats on a thick pool of milky-white royal jelly. A few adult worker bees walk on the comb. No people, no text, no numbers.""",["İşçi arı gözleri","Kraliçe arı gözü"])
t(tip="olumsuz_kok",kalip="görselli",z="orta",g="P15",
k="Bir arıcılık belgeselinde kovandan çıkarılan petek çerçevesi yakından gösteriliyor. Anlatıcı, bütün larvaların aynı kraliçenin döllenmiş yumurtalarından çıktığını ve büyük gözdeki larvanın bütün larva dönemi boyunca arı sütüyle beslendiğini söylüyor.\n\n**Belgeseldeki petek fotoğrafıyla ilgili aşağıdakilerden hangisi <u>söylenemez</u>?**",
s=["Büyük gözdeki larvanın genleri, arı sütü nedeniyle diğer larvalarınkinden farklıdır.",
   "Büyük gözdeki larva kraliçe arıya dönüşecektir.",
   "Küçük gözlerdeki larvalar bal ve polenle beslenmektedir.",
   "Larvalar arasındaki farkı beslenme biçimi oluşturacaktır."],
cel=[None,"Arı sütüyle bütün larva dönemi boyunca beslenen larva kraliçe arıya dönüşür.",
     "Fotoğrafta küçük gözlerde larvaların yanında sarı bal ve polen bulunmaktadır.",
     "Larvaların hepsi aynı kraliçenin yumurtalarından çıkmıştır; aralarındaki fark beslenmeden kaynaklanır."],
coz="Fotoğrafta küçük gözlerdeki larvaların yanında bal ve polen, büyük gözdeki larvanın altında ise arı sütü vardır. Larvaların hepsi aynı kraliçenin yumurtalarından çıktığı için genleri benzerdir; arı sütü genleri değiştirmez, larvanın kraliçe arıya dönüşmesini sağlayan çevre koşuludur. Bu nedenle A seçeneği söylenemez.")
# 20
t(tip="karar",kalip="uzun şıklı",z="zor",
k="Arıcı Kemal Bey'in kovanındaki yaşlı kraliçe arı ölmüştür. Kovanda yeni bırakılmış döllenmiş yumurtalardan çıkan genç larvalar ve kraliçe yetiştirme için kullanılan büyük gözler bulunmaktadır. Komşu arıcı, \"Kraliçe olacak larvanın özel genleri olmalı; dışarıdan kraliçe arı yumurtası satın almalısın.\" diyor.\n\n**Kemal Bey için bilimsel bilgiye en uygun karar aşağıdakilerden hangisidir?**",
s=["Kovandaki genç larvalardan birini büyük göze alıp larva dönemi boyunca arı sütüyle beslenmesini sağlamak",
   "Dışarıdan özel genlere sahip kraliçe arı yumurtası satın almak",
   "Larvaların hepsini bal ve polenle besleyip aralarından en büyüğünün kraliçe olmasını beklemek",
   "Kraliçe arı olmadan kovanın kendiliğinden yeni bir kraliçe yetiştireceğini düşünüp larvaları arı sütü yerine şekerli suyla beslemek"],
cel=[None,"Kraliçe ve işçi arılar aynı kraliçenin yumurtalarından gelişir; kraliçe olmak için özel genler gerekmez.",
     "Bal ve polenle beslenen larvalar işçi arıya dönüşür; büyüklük kraliçe olmayı sağlamaz.",
     "Kraliçe arıyı arı sütüyle beslenme oluşturur; şekerli su bu işlevi görmez."],
coz="Kraliçe arı ile işçi arı arasındaki fark genlerden değil, larva dönemindeki beslenmeden kaynaklanır. Kovandaki döllenmiş yumurtalardan çıkan genç larvalardan biri larva dönemi boyunca arı sütüyle beslenirse kraliçe arıya dönüşür. Komşunun önerisi, kraliçeliğin özel genlerle belirlendiği yanılgısına dayanır.")
# 21
t(tip="hata_bulma",kalip="bağlam",z="zor",
k="Elif, haltercilik yapan babasının kaslarının neden geliştiğini adım adım açıklıyor:\n\n1. adım: Babam yıllardır düzenli olarak ağırlık kaldırdı.\n2. adım: Kaslarındaki gelişme, çevre etkisiyle oluşan bir değişikliktir.\n3. adım: Bu nedenle babamın kas hücrelerindeki genler değişti.\n4. adım: Babamın gelişmiş kasları bana doğuştan aktarılmamıştır.\n\n**Elif'in açıklamasındaki hatalı adım hangisidir?**",
s=["3. adım","1. adım","2. adım","4. adım"],
cel=[None,"Düzenli ağırlık kaldırmak, kas gelişimini sağlayan çevre etkisidir; bu adımda hata yoktur.",
     "Spor gibi bir etkiyle oluşan kas gelişimi modifikasyondur; bu adım doğrudur.",
     "Modifikasyonlar genleri değiştirmediği için çocuklara aktarılmaz; bu adım doğrudur."],
coz="Düzenli spor yapmak kasların gelişmesine yol açar; bu, çevre etkisiyle oluşan bir modifikasyondur. Modifikasyonda canlının görünüşü değişir ama genleri değişmez; bu nedenle 3. adım hatalıdır. Genler değişmediği için gelişmiş kaslar çocuğa aktarılmaz; 4. adım doğrudur.")
# 22
t(tip="varsayim",kalip="bağlam",z="orta",
k="Uzay ajansının iki astronotu tek yumurta ikizidir. Kardeşlerden biri uzay istasyonunda bir yıl kalırken diğeri Dünya'da kalıyor. Uzaydaki astronotun yer çekiminin azlığı nedeniyle boyu birkaç santimetre uzuyor, kas ve kemikleri zayıflıyor. Dünya'ya döndükten birkaç ay sonra bu değişikliklerin çoğu ortadan kalkıyor.\n\n**Uzaydaki astronotun dönüşünden sonra bir çocuğu olsaydı, çocukla ilgili aşağıdakilerden hangisi beklenirdi?**",
s=["Babasının uzayda geçirdiği değişiklikler çocuğa aktarılmazdı.",
   "Çocuk, babasının uzaydaki boy uzamasını doğuştan taşırdı.",
   "Çocuğun kas ve kemikleri doğuştan zayıf olurdu.",
   "Çocuğun genleri, amcasının çocuklarınınkinden tamamen farklı olurdu."],
cel=[None,"Boy uzaması yer çekimine bağlı geçici bir değişikliktir; genler değişmediği için çocuğa geçmez.",
     "Kas ve kemik zayıflaması çevre etkisiyle oluşmuştur; üreme hücreleriyle aktarılmaz.",
     "İkizlerin genleri aynıdır; uzayda kalmak genleri değiştirmediği için böyle bir fark beklenmez."],
coz="Uzayda boyun uzaması ve kas-kemik zayıflaması, yer çekiminin azlığı gibi çevre koşullarından kaynaklanır; Dünya'ya dönülünce de çoğu ortadan kalkmıştır. Bu değişiklikler genleri değiştirmeyen modifikasyonlardır; üreme hücrelerine geçmez. Bu nedenle astronotun çocuğuna aktarılmaz.")
# 23

GEM["P71"]=("""One panel, a cross-section side view of a calm clear pond, the water surface as a horizontal line across the middle. A single flowering water-crowfoot plant (Ranunculus aquatilis) is rooted in the muddy bottom; one continuous stem rises to the surface so it is clear that it is ONE plant. All leaves UNDER the water are finely divided into thin hair-like threads. All leaves FLOATING on the surface are broad, flat, green and lobed. Two small white flowers with yellow centres stand just above the surface. Botanically accurate textbook illustration, both leaf shapes large and clearly visible. Do not show arrows, magnifying circles, sun rays, thermometers, genes or DNA. No fish, no people, no text, no numbers, no letters.""",[])
t(tip="deney_yorumlama",kalip="görselli",z="orta",g="P71",kurgu="KG3",islev="Öğrenci su altındaki ve su yüzeyindeki yaprakların biçim farkını yalnız görselden alır.",
k="Bir gölette bitki örtüsünü inceleyen Defne, su düğün çiçeğinin tek bir bitkisini kökünden çiçeğine kadar çiziyor. Daha sonra bitkinin suyun altından yeni çıkan bir sürgünü gölet kuruyunca havada büyümeye devam ediyor ve bu sürgünde yüzeydekilere benzeyen yapraklar oluşuyor.\n\n**Defne'nin çizimi ve gözlemi birlikte değerlendirildiğinde hangi sonuca ulaşılır?**",
s=["Yaprağın biçimini, geliştiği ortamın koşulları etkilemektedir.",
   "Su altındaki yapraklar ile yüzeydekilerin genleri birbirinden farklıdır.",
   "Yaprakların biçimi bitkinin yaşına bağlıdır, ortamdan etkilenmez.",
   "Göletin kuruması bitkinin genlerinde kalıcı bir değişiklik oluşturmuştur."],
cel=[None,"Yapraklar tek bir bitkiye aittir; bir bitkinin vücut hücreleri aynı genleri taşır.",
     "Yeni sürgün havada kalınca yaprak biçimi değişmiştir; aynı zamanda çıkan yapraklar ortama göre farklı olabilir.",
     "Bitki yüzeyde zaten geniş yapraklar oluşturuyordu; bunu sağlayan genler gölet kurumadan önce de vardı."],
coz="Çizimde aynı bitkinin su altındaki yaprakları ince ve iplik gibi, yüzeydeki yaprakları geniş ve yassıdır. Tek bir bitkinin yaprakları aynı genlere sahip olduğundan fark genlerden kaynaklanmaz. Su çekildiğinde yeni sürgünün geniş yapraklar oluşturması, biçimi ortam koşullarının etkilediğini gösterir. Genler değişmeden çevre etkisiyle ortaya çıkan bu farklılık bir modifikasyondur. D seçeneği, ortam değişince genlerin de değiştiğini sanan yanılgıya dayanır.")
# 24
GEM["P17"]=("""Three panels side by side showing aquatic buttercup plants (white five-petalled flowers with yellow centres). Panel 1: a natural pond, one plant with two kinds of leaves on the same stem: the leaves floating on the water surface are broad, rounded and lobed; the leaves under the water are finely divided, thin and thread-like. Panel 2: a glass aquarium completely filled with water, a cutting of the same plant fully submerged, all of its leaves thread-like. Panel 3: a pot of wet mud outside water, a cutting of the same plant growing in air, all of its leaves broad, rounded and lobed. No people, no text, no numbers.""",["1. gölet","2. akvaryum","3. saksı"])
t(tip="deney_yorumlama",kalip="görselli",z="zor",g="P17",
k="Bir göletteki su düğünçiçeğinin aynı gövdesinde iki farklı biçimde yaprak bulunduğunu gören botanikçi Cansu Hanım, bu bitkiden kestiği çelikleri iki farklı ortamda yetiştiriyor.\n\n**Cansu Hanım'ın fotoğraflarındaki sonuçlardan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?**",
s=["Aynı genlere sahip bitkide yaprakların biçimini, yaprağın gelişirken su altında ya da havada bulunması belirlemektedir.",
   "Su altındaki yapraklar mutasyon geçirdiği için ince ve iplik biçimli olmuştur.",
   "Su, bitkinin genlerini değiştirerek bütün yaprakların iplik biçimli olmasını sağlamıştır.",
   "Yaprak biçimi genlerden hiç etkilenmez; yalnız çevreye bağlıdır."],
cel=[None,"Akvaryumdaki çelikte bütün yaprakların iplik biçimli olması rastlantısal bir mutasyonla açıklanamaz; aynı ortamdaki bütün yapraklar aynı biçimdedir.",
     "Çelikler aynı bitkiden alınmıştır ve genleri aynıdır; ortam değişince yaprak biçimi de değişmektedir.",
     "Bitkinin oluşturabileceği yaprak biçimlerini genler belirler; çevre bu biçimlerden hangisinin ortaya çıkacağını etkiler."],
coz="1. fotoğrafta aynı bitkinin su üstündeki yaprakları geniş ve loblu, su altındakiler ise iplik biçimlidir. Çelikler tamamen su altında yetiştirilince bütün yapraklar iplik biçimli, havada yetiştirilince geniş ve loblu olmuştur. Genler aynı olduğu hâlde yaprak biçimi ortama göre değişmiştir; bu bir modifikasyondur. Genler bitkinin hangi biçimleri oluşturabileceğini, çevre ise hangisinin ortaya çıkacağını belirler.")
# 25
def _aralik():
    def f(ax):
        for y,ad,a,b,noktalar in ((1.6,"Ayşe",152,178,((156,"Yetersiz\nbeslenme"),(175,"Dengeli\nbeslenme"))),
                                  (0,"Zehra",140,162,((143,"Yetersiz\nbeslenme"),(160,"Dengeli\nbeslenme")))):
            ax.add_patch(mp.FancyBboxPatch((a,y-.18),b-a,.36,boxstyle="round,pad=0,rounding_size=.15",fc="#c5e1a5",ec="#33691e",lw=1.2))
            ax.text(a-1.2,y,ad,ha="right",va="center",fontsize=10,weight="bold")
            ax.text(a,y-.32,str(a),ha="center",va="top",fontsize=9); ax.text(b,y-.32,str(b),ha="center",va="top",fontsize=9)
            for v,e in noktalar:
                ax.plot(v,y,"v",ms=10,c="#c62828",zorder=4,transform=ax.transData)
                ax.text(v,y+.3,f"{e}\n{v} cm",ha="center",va="bottom",fontsize=9,color="#b71c1c")
        ax.add_patch(mp.Rectangle((131,-1.3),3,.3,fc="#c5e1a5",ec="#33691e")); ax.text(135,-1.15,"Genlerin izin verdiği boy aralığı (cm)",va="center",fontsize=9)
        ax.plot(166,-1.15,"v",ms=9,c="#c62828"); ax.text(168,-1.15,"Ulaşılan boy",va="center",fontsize=9)
        ax.set_xlim(124,186); ax.set_ylim(-1.5,3.0); ax.axis("off")
    return (f,(6,3.0))
CIZ["P18"]=_aralik()
t(tip="model_benzetme",kalip="görselli",z="orta",g="P18",
k="Biyoloji öğretmeni Tarık Bey, genlerle çevre koşullarının boy üzerindeki etkisini göstermek için iki hayalî kişi üzerinden bir model çiziyor. Modelde yeşil bantlar her kişinin genlerinin izin verdiği boy aralığını, kırmızı işaretler ise farklı beslenme koşullarında ulaşılabilecek boyları gösteriyor.\n\n**Tarık Bey'in modeli aşağıdaki düşüncelerden hangisini en iyi açıklar?**",
s=["Çevre koşulları, bir özelliği genlerin belirlediği sınırlar içinde değiştirebilir.",
   "Dengeli beslenen herkes aynı boya ulaşır.",
   "Boy yalnız beslenmeyle belirlenir; genlerin boya etkisi yoktur.",
   "Yetersiz beslenme genleri değiştirerek boyun kısa kalmasına yol açar."],
cel=[None,"Dengeli beslenmede Ayşe 175 cm'ye, Zehra 160 cm'ye ulaşmaktadır; aralıkları farklı olduğu için boyları da farklıdır.",
     "İki kişinin bantları farklıdır; genler ulaşılabilecek boyun sınırlarını belirlemektedir.",
     "Beslenme genleri değiştirmez; yalnız genlerin izin verdiği aralıkta hangi boya ulaşılacağını etkiler."],
coz="Modelde Ayşe'nin genleri 152-178 cm, Zehra'nın genleri 140-162 cm arasında bir boya izin vermektedir. Her kişi dengeli beslendiğinde aralığın üst kısmına, yetersiz beslendiğinde alt kısmına yakın bir boya ulaşmaktadır. Yani çevre koşulları özelliği değiştirir ama genlerin belirlediği sınırların dışına çıkaramaz. Modifikasyonlar bu sınırlar içinde görülür.")
# 26
CIZ["P19"]=tablo(["Grup","Fidelerin bulunduğu ortam","Fide rengi\n(11. gün)","Fide boyu\n(11. gün, cm)"],
                 [["1","11 gün ışıkta","Yeşil","9"],["2","11 gün karanlıkta","Sarı","17"],["3","7 gün karanlıkta,\nsonra 4 gün ışıkta","Yeşil","14"]],gen=(5.8,2.2))
t(tip="hipotez_sinama",kalip="tablolu",z="orta",g="P19",
k="Fatih, \"Fidelerin yeşil renk kazanması ışığa bağlıdır; ışık olmadığında aynı genlere sahip fideler yeşil olmaz.\" hipotezini sınıyor. Aynı bitkinin tohumlarından çimlenen fideleri üç gruba ayırıyor; su, sıcaklık ve toprak bütün gruplarda aynıdır.\n\n**Fatih'in tablosundaki sonuçlar hipotezi için ne gösterir?**",
s=["Hipotezi destekler; karanlıktaki fideler sarı kalmış, ışığa çıkarılan fideler yeşillenmiştir.",
   "Hipotezi çürütür; karanlıktaki fideler ışıktakilerden daha uzun olmuştur.",
   "Hipotezi çürütür; 3. gruptaki fideler karanlıkta başladığı hâlde yeşil olmuştur.",
   "Hipotez hakkında bilgi vermez; fidelerin boyları birbirinden farklıdır."],
cel=[None,"Hipotez fidelerin boyuyla değil, rengiyle ilgilidir; boy farkı hipotezi çürütmez.",
     "3. gruptaki fideler ışığa çıkarıldıktan sonra yeşillenmiştir; bu sonuç hipotezi destekler.",
     "Hipotez renkle ilgilidir ve renk sonuçları gruplar arasında açıkça farklıdır."],
coz="Işıkta kalan fideler yeşil, karanlıkta kalanlar sarıdır. Karanlıkta başlayıp ışığa çıkarılan fideler de yeşillenmiştir. Fidelerin genleri aynı olduğu hâlde renk ışığa göre değişmiştir; bu sonuçlar hipotezi destekler. 3. grubun yeşillenmesi, karanlıkta genlerin değişmediğini, yalnız etkisini gösteremediğini de ortaya koyar.")
# 27
t(tip="onculu",kalip="öncüllü",z="zor",kurgu="KG2",
k="Bir maraton koşucusu, oksijenin az olduğu yüksek bir dağ kampında altı hafta çalışıyor. Kamp sonunda kanındaki alyuvar sayısının arttığı, deniz kıyısındaki evine döndükten birkaç hafta sonra ise eski değerine yaklaştığı belirleniyor. Antrenörü şu değerlendirmeleri yapıyor:\n\nI. Alyuvar sayısındaki artışa, dağdaki çevre koşulları yol açmıştır.\nII. Eve dönünce sayının azalması, değişen genlerin eski hâline dönmesinden kaynaklanmıştır.\nIII. Koşucunun kamptan sonra doğacak çocuğuna bu artış aktarılmaz.\n\n**Antrenörün değerlendirmelerinden hangileri doğrudur?**",
s=ONC,sira=True,dogru="I ve III",
cel=["III de doğrudur; çevre etkisiyle oluşan bu artış genlere işlenmediği için çocuğa geçmez.",
     "II yanlıştır; genler kampta da değişmemiştir, sayı oksijen miktarına bağlı olarak azalmıştır.",None,
     "I doğrudur; artış oksijenin az olduğu dağda ortaya çıkmıştır. II ise genlerin değiştiğini varsaydığı için yanlıştır."],
coz="Dağda oksijen az olduğu için vücut daha çok alyuvar üretmiştir; artışın nedeni çevre koşuludur (I). Kıyıya dönünce bu koşul ortadan kalktığı için sayı azalmıştır; genler ne kampta ne dönüşte değişmiştir (II yanlış). Çevre etkisiyle oluşan ve genleri değiştirmeyen bu özellik çocuğa aktarılmaz (III). II'yi seçen öğrenci, geri dönen her değişikliğin genlerin geri dönmesi olduğunu düşünmektedir.")
# 28
GEM["P20"]=("""Two panels side by side showing two neighbouring wheat fields at harvest time under the same sky. Panel 1: a dense, tall, golden wheat field with large, full ears of grain, dark and moist soil visible between the rows, and a drip irrigation pipe. Panel 2: a sparse, short wheat field with small, thin ears of grain, many gaps between the plants, and pale, dry, cracked sandy soil. No people, no text, no numbers.""",["Ahmet Bey'in tarlası","Hasan Bey'in tarlası"])
t(tip="karar",kalip="görselli",z="orta",g="P20",
k="Komşu çiftçiler Ahmet Bey ve Hasan Bey, geçen sonbaharda aynı tohum çuvalından aldıkları buğday tohumlarını kendi tarlalarına ekiyor. Hasan Bey hasatta tarlalar arasındaki farkı görünce gelecek yıl daha iyi ürün almak istiyor.\n\n**Tarlaların fotoğraflarına göre Hasan Bey'in vermesi gereken en uygun karar aşağıdakilerden hangisidir?**",
s=["Tarlasının toprağını iyileştirip sulama düzenini kurmak",
   "Ahmet Bey'in tarlasındaki iri başaklardan tohum alıp aynı koşullarda kendi tarlasına ekmek",
   "Kendi tarlasındaki en küçük başakların tohumlarını seçip ekmek",
   "Hiçbir şeyi değiştirmeden aynı tohumu ekip başakların zamanla kendiliğinden irileşmesini beklemek"],
cel=[None,"Tohumlar aynı çuvaldan gelmiştir; iri başaklar toprak ve sudan kaynaklanır, genlerde fark yoktur. Aynı koşullarda bu tohumlar da küçük başak verir.",
     "Küçük başaklar kötü koşullardan kaynaklanır; bu tohumlar da iyi koşullarda normal başak verebilir, ancak tohum seçimi sorunu çözmez.",
     "Koşullar değişmezse aynı tohumlar yine küçük başaklar verir."],
coz="İki tarlaya aynı çuvaldan alınan tohumlar ekildiği için bitkilerin genleri benzerdir. Fotoğrafta Ahmet Bey'in tarlasında nemli koyu toprak ve sulama borusu, Hasan Bey'in tarlasında ise kuru, çatlak, kumlu toprak vardır. Başaklar arasındaki fark toprak ve suyun yol açtığı bir modifikasyondur ve tohumla aktarılmaz. Bu yüzden Hasan Bey toprağını ve sulamayı iyileştirmelidir.")
# 29
CIZ["P21"]=kartlar([("Kerem",["\"Çelikler pembe açar;","çünkü ana bitki","pembe çiçeklidir.\""]),("Nazlı",["\"Çelikler, dikildikleri","toprağın pH değerine","göre renk açar.\""]),("Umut",["\"Çelikler mavi açarsa","ana bitkinin genleri","de değişmiş olur.\""])],w=2.15,h=2.2,gen=(6,2.3),fs=9)
t(tip="gorus_degerlendirme",kalip="görselli",z="zor",g="P21",
k="Pembe çiçek açan bir ortancadan kesilen çelikler, pH değeri 5 olan asidik toprağın bulunduğu bir bahçeye dikilecek. Üç öğrenci, çeliklerin hangi renkte çiçek açacağını tartışıyor.\n\n**Öğrencilerin kartlardaki görüşlerinden hangileri bilimsel olarak doğrudur?**",
s=["Yalnız Nazlı","Kerem ve Nazlı","Nazlı ve Umut","Yalnız Kerem"],
cel=[None,"Kerem yanılmaktadır; ana bitkinin pembe açması o bitkinin bulunduğu toprağın özelliğinden kaynaklanır.",
     "Umut yanılmaktadır; çeliklerin mavi açması ne ana bitkinin ne de çeliklerin genlerini değiştirir.",
     "Ortancanın çiçek rengi genlerle değil, toprağın pH değeriyle belirlenir; Kerem'in gerekçesi yanlıştır."],
coz="Çelikler ana bitkiyle aynı genlere sahiptir; ancak ortancanın çiçek rengi toprağın pH değerine göre değişir. Asidik toprağa dikilen çelikler mavi çiçek açacaktır; bu yüzden Nazlı haklıdır. Kerem rengin ana bitkiden aktarılacağını, Umut ise renk değişince genlerin değişeceğini düşünmektedir; ikisi de modifikasyonun genleri değiştirmediğini göz ardı etmektedir.")
# 30
CIZ["P22"]=tablo(["Kap","Suya eklenen","Kasklı doğan\nyavru (%)"],
                 [["1","Hiçbir şey eklenmedi","4"],["2","Kafes içinde yırtıcı\nböcek larvaları","76"],["3","Yırtıcı larvaların yaşadığı su\n(larva eklenmedi)","71"]],gen=(5.4,2.4))
t(tip="neden_sonuc",kalip="tablolu",z="zor",g="P22",
k="Su pireleri, gölcüklerde yaşayan küçük kabuklu canlılardır ve dişiler döllenme olmadan kendileriyle aynı genlere sahip yavrular doğurabilir. Bir araştırmacı tek bir dişinin bu yolla doğan yavrularını üç kaba ayırıyor; yırtıcı eklenen kapta larvalar ince delikli bir kafestedir ve su pirelerine ulaşamıyor. Bazı yavruların başında yırtıcıların yakalamasını zorlaştıran sivri bir kask oluşuyor. Veriler temsilîdir.\n\n**Araştırmacının tablosuna göre 2. ve 3. kaplarda kasklı yavruların çok olmasının en olası nedeni aşağıdakilerden hangisidir?**",
s=["Suda yırtıcıların bıraktığı kimyasal izlerin bulunması",
   "Bu kaplardaki su pirelerinin genlerinin farklı olması",
   "Yırtıcı larvaların su pirelerini kaskı olmayanlardan başlayarak yemesi",
   "Kasklı yavruların mutasyon geçirmiş olması"],
cel=[None,"Su pirelerinin hepsi tek bir dişiden döllenme olmadan doğmuştur; genleri aynıdır.",
     "2. kaptaki larvalar kafestedir, 3. kapta ise larva yoktur; iki kapta da su pireleri yenmemiştir.",
     "Mutasyon rastlantısaldır; iki farklı kapta yavruların büyük çoğunluğunda aynı anda ortaya çıkmaz."],
coz="Su pirelerinin hepsi aynı genlere sahiptir. 1. kapta kasklı yavru oranı %4'tür. 2. kapta kafes içindeki larvalar, 3. kapta yalnız larvaların yaşadığı su vardır; iki kapta da oran %70'in üstündedir. 3. kapta larva olmadığı hâlde oranın yüksek çıkması, larvaların suya bıraktığı kimyasal izlerin kask oluşumuna yol açtığını gösterir. Genler değişmeden çevre koşuluyla oluşan bu değişiklik bir modifikasyondur.")
# 31
CIZ["P23"]=akis2([["Güneş ışığı deriye ulaşır","\u2003\u2003?\u2003\u2003\n\u2003","Deri koyulaşır (bronzlaşma)","Güneş ışığı azalınca deri açılır"]],gen=(6,1.4),fs=9,w=2.0)
t(tip="surec_siralama",kalip="görselli",z="orta",g="P23",
k="Sağlık bilgisi öğretmeni Nurten Hanım, yaz aylarında derinin neden bronzlaştığını bir akış şemasıyla anlatıyor. Şemadaki bir kutuyu öğrencilerin doldurması için boş bırakıyor.\n\n**Nurten Hanım'ın akış şemasında boş bırakılan kutuya aşağıdakilerden hangisi yazılmalıdır?**",
s=["Deri hücreleri daha fazla renk maddesi üretir.","Deri hücrelerindeki genler değişir.",
   "Deri hücreleri renk maddesi üretmeyi bırakır.","Ten rengi geni üreme hücrelerine geçer."],
cel=[None,"Bronzlaşmada genler değişmez; genlerin etkisiyle üretilen renk maddesinin miktarı artar.",
     "Renk maddesi üretimi azalsaydı deri koyulaşmaz, açılırdı.",
     "Bronzlaşma üreme hücrelerini etkilemez ve çocuklara aktarılmaz."],
coz="Güneş ışığı deriye ulaşınca deri hücreleri koruyucu renk maddesini daha fazla üretir ve deri koyulaşır. Güneş ışığı azalınca bu üretim de azalır ve deri açılır. Bu süreçte genler değişmez; çevre koşuluna bağlı olarak ortaya çıkan ve geri dönebilen bu değişiklik bir modifikasyondur.")
# 32
t(tip="deney_tasarimi",kalip="uzun şıklı",z="zor",
k="Çiçekçi Hande Hanım, sattığı çuha çiçeklerinin bazen beyaz açtığını fark ediyor ve \"Çuha çiçeğinin çiçek rengini yetiştirildiği ortamın sıcaklığı belirler.\" hipotezini sınamak istiyor.\n\n**Hande Hanım'ın hipotezini sınamak için kurabileceği en uygun deney aşağıdakilerden hangisidir?**",
s=["Aynı ana bitkiden alınan çelikleri iki gruba ayırıp birini 20 °C'lik, diğerini 35 °C'lik serada; ışık, su ve toprak aynı olacak şekilde yetiştirmek",
   "Kırmızı çiçekli bir çeşidi 20 °C'lik, beyaz çiçekli başka bir çeşidi 35 °C'lik serada aynı ışık, su ve toprakla yetiştirmek",
   "Aynı ana bitkiden alınan çelikleri iki gruba ayırıp birini 20 °C'lik ve aydınlık, diğerini 35 °C'lik ve karanlık serada yetiştirmek",
   "Aynı ana bitkiden alınan bütün çelikleri 35 °C'lik serada yetiştirip açan çiçeklerin renklerini kaydetmek"],
cel=[None,"Çeşitler farklı olduğunda genler de farklıdır; renk farkının sıcaklıktan mı genlerden mi kaynaklandığı anlaşılamaz.",
     "Sıcaklıkla birlikte ışık da değiştirilmiştir; iki değişken aynı anda değiştiği için sonuç yorumlanamaz.",
     "Tek bir sıcaklık kullanılırsa karşılaştırma yapılamaz; sıcaklığın etkisi anlaşılamaz."],
coz="Hipotezi sınamak için yalnız sıcaklık değiştirilmeli, genler ve diğer koşullar aynı tutulmalıdır. Aynı ana bitkiden alınan çelikler aynı genlere sahiptir; bu çelikler yalnız sıcaklığı farklı iki serada aynı ışık, su ve toprakla yetiştirilirse renk farkı sıcaklığa bağlanabilir. B'de genler, C'de ışık da değişmiştir; D'de ise karşılaştırma yapılacak ikinci bir grup yoktur.")
# 33
CIZ["P24"]=gruplu(["Tek yumurta ikizleri","Çift yumurta ikizleri"],[[1.6,4.6],[2.9,5.3]],["Aynı evde büyüyenler","Ayrı evlerde büyüyenler"],"Kardeşler arasındaki ortalama\nboy farkı (cm)",renk=("#90caf9","#ffcc80"),ylim=7,gen=(5.4,3.1))
t(tip="veri_yorumlama",kalip="grafikli",z="zor",g="P24",
k="Tek yumurta ikizleri aynı döllenmiş yumurtadan, çift yumurta ikizleri ise iki ayrı döllenmiş yumurtadan gelişir. Bir araştırmada yetişkin ikiz kardeşler arasındaki boy farkları, kardeşlerin aynı evde ya da ayrı evlerde büyümesine göre karşılaştırılıyor. Veriler temsilîdir.\n\n**Araştırmanın grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
s=["Tek yumurta ikizleri arasındaki boy farkı çevreden kaynaklanır ve kardeşler ayrı ortamlarda büyüyünce bu fark artar.",
   "Ayrı evlerde büyüyen tek yumurta ikizlerinin genleri birbirinden farklılaşmıştır.",
   "Çift yumurta ikizleri arasındaki boy farkının tamamı çevre koşullarından kaynaklanır.",
   "Boy farkı yalnız genlerle belirlenir; büyünülen ev boy farkını etkilemez."],
cel=[None,"Büyünülen ortam genleri değiştirmez; tek yumurta ikizlerinin genleri ömür boyu aynıdır.",
     "Çift yumurta ikizlerinin genleri farklıdır; aynı evde büyüyünce bile aralarında 4,6 cm fark kalması genlerin de etkili olduğunu gösterir.",
     "Ayrı evlerde büyüyen kardeşler arasındaki fark, aynı evde büyüyenlerden daha büyüktür; ortam boyu etkilemektedir."],
coz="Tek yumurta ikizlerinin genleri aynı olduğu için aralarındaki boy farkı yalnız çevreden kaynaklanabilir; bu fark aynı evde 1,6 cm iken ayrı evlerde 2,9 cm'ye çıkmıştır. Çift yumurta ikizlerinde ise fark her iki durumda da daha büyüktür; çünkü bu kardeşlerin genleri de farklıdır. Ortam genleri değiştirmez, genlerin belirlediği sınırlar içinde boyu etkiler.")
# 34
GEM["P25"]=("""Two panels side by side, each showing a whole dandelion plant dug out of the ground so both the leaves and the roots are visible against a plain background. Panel 1: a lowland garden plant: tall flower stalk with a yellow flower, large long toothed leaves, and a medium-length root. Panel 2: a mountain plant of the same species grown high on a cold, windy rocky slope: a very short, flat rosette of small leaves pressed close to the ground, a short flower stalk with a yellow flower, and a very long, thick root. Same scale in both panels. No people, no text, no numbers.""",["Ovada yetişen parça","Dağda yetişen parça"])
t(tip="olumsuz_kok",kalip="görselli",z="zor",g="P25",
k="Bir botanikçi, tek bir karahindiba bitkisinin kökünü ikiye bölüyor. Parçalardan birini ovadaki bir bahçeye, diğerini soğuk ve rüzgârlı bir dağ yamacına dikiyor. İki yıl sonra iki bitkiyi topraktan çıkarıp fotoğraflıyor.\n\n**Botanikçinin fotoğraflarına göre aşağıdakilerden hangisi <u>söylenemez</u>?**",
s=["Dağda yetişen bitkinin tohumları ovaya ekilirse bodur ve uzun köklü bitkiler oluşur.",
   "İki bitkinin genleri aynıdır.",
   "Bitkilerin boy, yaprak ve kök farkları çevre koşullarından kaynaklanmıştır.",
   "Dağda yetişen bitkinin kökleri ovadakinden daha uzundur."],
cel=[None,"İki bitki tek bir bitkinin bölünmesiyle elde edildiği için genleri aynıdır; bu söylenebilir.",
     "Genler aynı olduğuna göre farkları sıcaklık, rüzgâr ve toprak gibi koşullar oluşturmuştur; bu söylenebilir.",
     "Fotoğrafta dağdaki bitkinin kökü daha uzun ve kalındır; bu söylenebilir."],
coz="İki bitki aynı bitkinin parçalarından geliştiği için genleri aynıdır. Fotoğrafta dağdaki bitki bodur, küçük yapraklı ve uzun köklü; ovadaki bitki ise uzun saplı ve büyük yapraklıdır. Bu farklar çevre koşullarından kaynaklanan modifikasyonlardır ve genleri değiştirmez. Bu yüzden dağdaki bitkinin tohumları ovada bodur bitkiler oluşturmaz; ova koşullarında ovadaki bitkiye benzer bitkiler gelişir.")
# 35
CIZ["P26"]=tablo(["Modifikasyon örneği","Etkili olan çevre koşulu"],
                 [["1. Himalaya tavşanının tüy rengi","Sıcaklık"],["2. Ortancanın çiçek rengi","Toprağın pH değeri"],["3. Kraliçe arının oluşması","Işık"],["4. Fidenin yeşil renk kazanması","Işık"]],gen=(5,2.3))
t(tip="hata_bulma",kalip="tablolu",z="kolay",g="P26",
k="Merve, modifikasyon örneklerini ve bu örneklerde etkili olan çevre koşullarını bir tabloda eşleştiriyor. Öğretmeni eşleştirmelerden birinin yanlış olduğunu söylüyor.\n\n**Merve'nin tablosundaki yanlış eşleştirme hangisidir?**",
s=["3","1","2","4"],
cel=[None,"Himalaya tavşanında koyu tüyler, vücudun soğuk olan uç bölgelerinde çıkar; etkili koşul sıcaklıktır.",
     "Ortancalar asidik toprakta mavi, bazik toprakta pembe çiçek açar; etkili koşul toprağın pH değeridir.",
     "Karanlıkta sarı kalan fideler ışığa çıkınca yeşillenir; etkili koşul ışıktır."],
coz="Kraliçe arının oluşmasında etkili olan çevre koşulu ışık değil, beslenmedir: larva dönemi boyunca arı sütüyle beslenen larvalar kraliçe arıya dönüşür. Bu nedenle 3. eşleştirme yanlıştır. Diğer eşleştirmelerde tavşan için sıcaklık, ortanca için toprağın pH değeri, fide için ışık doğru verilmiştir.")
# 36
def _iki_asama():
    def fn(ax):
        def saksi(x,y,b):
            ax.add_patch(mp.Polygon([(x-.45,y),(x+.45,y),(x+.33,y-.6),(x-.33,y-.6)],fc="#bcaaa4",ec="#5d4037",lw=1.2)); bitki(ax,x,b,"mor",y0=y)
        ax.text(2.6,5.6,"Bulundukları yerde",ha="center",fontsize=9.5,weight="bold"); ax.text(8.0,5.6,"Yavruları verimli toprakta",ha="center",fontsize=9.5,weight="bold")
        for y,e,b in ((3.3,"K",1.7),(.0,"L",.8)):
            ax.text(.6,y+.5,e,ha="center",va="center",fontsize=13,weight="bold"); bitki(ax,2.6,.8,"mor",y0=y)
            ax.plot([1.8,3.4],[y,y],c="#6d4c41",lw=2); _ok(ax,(3.9,y+.5),(5.5,y+.5))
            for i in range(3): saksi(6.7+i*1.3,y,b)
        ax.set_xlim(0,10.4); ax.set_ylim(-.8,6); ax.set_aspect("equal"); ax.axis("off")
    return (fn,(5.6,3.4))
CIZ["P73"]=_iki_asama()
t(tip="karsilastirma",kalip="görselli",z="orta",g="P73",kurgu="KG18",islev="Öğrenci K ve L bitkilerinin yavrularının boyunu yalnız görselden alır.",
k="Kayalık bir yamaçta aynı türden kısa boylu iki bitki bulan botanikçi, bunlara K ve L adını veriyor. İki bitkinin kendi kendine tozlaşmasıyla oluşan tohumları toplayıp aynı verimli toprakta, aynı koşullarda yetiştiriyor. Bu türün bitkileri verimli toprakta genellikle uzun boylu olur.\n\n**Botanikçinin çizimine göre K ve L bitkilerinin kısa boylu olmasıyla ilgili hangi yorum en uygundur?**",
s=["K'nin kısalığı modifikasyon, L'ninki kalıtsal olabilir.","K'nin kısalığı kalıtsal, L'ninki modifikasyon olabilir.","İki bitkinin kısalığı da kayalık yamaçtan kaynaklanmıştır.","İki bitkinin kısalığı da yavrularına aktarılmıştır."],
cel=[None,"K'nin yavruları uzun, L'nin yavruları kısadır; yavrulara aktarılan özellik L'nin kısalığıdır, yorum ters kurulmuştur.",
     "L'nin yavruları verimli toprakta da kısa kalmıştır; bu bitkinin kısalığı yalnız yamaçla açıklanamaz.",
     "K'nin yavruları uzun boylu olmuştur; K'nin kısalığı yavrularına aktarılmamıştır."],
coz="K'nin yavruları verimli toprakta uzun boylu olmuştur; demek ki K'nin kısalığı yamaçtaki koşullardan kaynaklanmış ve yavrulara aktarılmamıştır. Bu bir modifikasyondur. L'nin yavruları aynı verimli toprakta kısa kalmıştır; kısalık genlerle aktarılıyor olabilir. Yamaçta iki bitki aynı göründüğü için nedeni yalnız dış görünüşe bakarak anlamak mümkün değildir; yavruların ortak koşullarda yetiştirilmesi gerekir.")
# 37

_p74=sutun(["6 ay\nyumuşak besin","6 ay\nsert besin","6 ay sert, sonra\n6 ay yumuşak"],[8,14,10],"Çene genişliği (mm)",renk=["#90caf9","#ffcc80","#a5d6a7"],ylim=17,gen=(5.2,3.1))
CIZ["P74"]=(lambda ax:(_p74[0](ax),ax.set_yticks(range(0,17,4))),_p74[1])
t(tip="veri_yorumlama",kalip="grafikli",z="orta",g="P74",kurgu="KG1",islev="Öğrenci üç gruptaki balıkların çene genişliğini yalnız görselden alır.",
k="Bir akvaryum araştırmacısı, aynı anne ve babadan gelen, çene genişlikleri eşit yetişkin balıkları üç gruba ayırıyor. Gruplara aynı miktarda ama sertliği farklı besinler veriyor. İki grubun çene genişliğini altıncı ayda, besini değiştirilen grubunkini on ikinci ayda ölçüyor. Veriler temsilîdir.\n\n**Araştırmacının grafiği balıkların çene genişliği hakkında hangi sonucu destekler?**",
s=["Besinin sertliğiyle artan genişlik, besin değişince azalabilir.","Sert besin, balıkların çene genişliğini kalıcı olarak belirler.","Yumuşak besinle beslenen balıkların çeneleri daha geniş olur.","Çene genişliği yalnız balıkların genlerine bağlıdır."],
cel=[None,"Sert besinden yumuşak besine geçen grupta genişlik 14 mm değil 10 mm'dir; etki bütünüyle kalıcı değildir.",
     "Yalnız yumuşak besin alan grupta genişlik 8 mm ile en düşük değerdedir.",
     "Kardeş balıkların genleri benzer olduğu hâlde gruplar arasında besine bağlı belirgin farklar oluşmuştur."],
coz="Grafikte yumuşak besin alan balıkların çenesi 8 mm, sert besin alanların 14 mm'dir; besinin sertliği genişliği artırmıştır. Altı ay sert besinden sonra yumuşak besine geçen grupta değer 10 mm'dir. Bu değer altı ay sert besin alan grubunkinden düşüktür; besin değişince genişlik azalmıştır. Genler değişmeden çevre koşuluyla oluşan bu farklar modifikasyondur. B seçeneği üçüncü sütunu dikkate almayan öğrencinin sonucudur.")
# 38
GEM["P28"]=("""One panel, a veterinary clinic table. A cream-coloured Siamese cat with dark brown ears, face mask, paws and tail sits calmly. On the outer side of its pale cream thigh there is a clearly visible rectangular patch where the fur was shaved for an earlier operation and has regrown DARK BROWN, contrasting with the surrounding cream fur. A vet's stethoscope lies on the table. No people, no text, no numbers.""",[])
t(tip="varsayim",kalip="görselli",z="kolay",g="P28",
k="Pelin'in Siyam kedisi kış aylarında bacağından ameliyat oluyor ve ameliyat bölgesindeki tüyler tıraş ediliyor. Veteriner, tıraşlı derinin soğuk havada daha serin kaldığını, bu yüzden yeni tüylerin farklı renkte çıktığını açıklıyor.\n\n**Fotoğraftaki kedinin yavruları olsaydı yavrularla ilgili aşağıdakilerden hangisi beklenirdi?**",
s=["Yavruların bacaklarında doğuştan koyu bir leke bulunmazdı.",
   "Yavruların hepsinin bacağında doğuştan aynı koyu leke bulunurdu.",
   "Yavruların hepsi tamamen koyu renkli doğardı.",
   "Yavruların yarısının bacağında koyu leke bulunurdu."],
cel=[None,"Bacaktaki koyu leke soğuğun etkisiyle oluşmuştur; genler değişmediği için yavrulara aktarılmaz.",
     "Annenin tıraşlı bölgesindeki tüy rengi yavruların vücut rengini belirlemez.",
     "Leke kalıtsal değildir; yavruların bir kısmına ya da yarısına aktarılması da beklenmez."],
coz="Fotoğrafta kedinin açık renkli bacağında, tıraş edilen bölgede koyu renkli tüyler çıkmıştır. Tıraşlı deri daha serin kaldığı için orada koyu renk maddesi yapılmıştır. Bu değişiklik genleri değiştirmeyen bir modifikasyondur; üreme hücrelerine geçmediği için yavrularda bu leke doğuştan görülmez.")
# 39
t(tip="hipotez_sinama",kalip="bağlam",z="zor",
k="Aras, \"Arı sütü larvaların genlerini değiştirir; kraliçe arı bu yüzden işçi arılardan farklıdır.\" hipotezini ileri sürüyor. Öğretmeni hipotezini sınamak için bazı bulguları araştırmasını öneriyor.\n\n**Aras'ın hipotezini çürüten bulgu aşağıdakilerden hangisi olur?**",
s=["Kraliçe arı ile işçi arıların DNA'larında arı sütüne bağlı bir fark bulunmaması",
   "Larva dönemi boyunca arı sütüyle beslenen larvaların kraliçe arıya dönüşmesi",
   "Kraliçe arının işçi arılardan daha büyük olması",
   "Kraliçe arının yumurta bırakabilmesi, işçi arıların ise bırakamaması"],
cel=[None,"Bu bulgu, beslenmenin kraliçe olmayı sağladığını gösterir; ancak bunun genler değişerek mi değişmeden mi olduğunu göstermez.",
     "Boyut farkı kraliçe ile işçi arının farklı olduğunu gösterir; farkın genlerden mi kaynaklandığını göstermez.",
     "Yumurta bırakma farkı da yalnız iki arının farklı olduğunu gösterir; genlerin değişip değişmediği hakkında bilgi vermez."],
coz="Hipotez arı sütünün genleri değiştirdiğini öne sürmektedir. Bunu sınamanın yolu genleri doğrudan karşılaştırmaktır. Aynı kraliçenin yumurtalarından gelişen kraliçe ve işçi arıların DNA'larında arı sütüne bağlı bir fark bulunmazsa hipotez çürür. Diğer bulgular yalnız iki arı tipinin farklı olduğunu gösterir; farkın genlerden mi beslenmeden mi kaynaklandığını ayırt etmez.")
# 40
t(tip="model_benzetme",kalip="bağlam",z="zor",
k="Gizem, modifikasyonu bir müzik benzetmesiyle anlatıyor: \"Bir şarkının nota kâğıdı genlere benzer. Aynı şarkı yankılı bir salonda farklı, açık havada farklı duyulur. Konser bitince nota kâğıdı değişmeden bir sonraki konsere götürülür; salonun yankısı nota kâğıdına yazılmaz.\"\n\n**Gizem'in benzetmesindeki \"salonun yankısı nota kâğıdına yazılmaz\" bölümü modifikasyonun hangi özelliğini temsil eder?**",
s=["Çevre etkisiyle oluşan değişikliklerin genlere işlenmediği için sonraki kuşaklara aktarılmaması",
   "Çevre koşullarının canlının görünüşünü değiştirebilmesi",
   "Aynı genlere sahip canlıların farklı ortamlarda farklı görünebilmesi",
   "Genlerin canlının hangi özellikleri gösterebileceğinin sınırlarını belirlemesi"],
cel=[None,"Bu özelliği benzetmede şarkının farklı salonlarda farklı duyulması temsil eder.",
     "Bu özellik de aynı şarkının yankılı salonda ve açık havada farklı duyulmasıyla temsil edilir.",
     "Benzetmede genlerin sınır belirlemesine karşılık gelen bir bölüm yoktur; yankının kâğıda yazılmaması kalıtımla ilgilidir."],
coz="Benzetmede nota kâğıdı genleri, salon ise çevre koşullarını temsil eder. Şarkının farklı salonlarda farklı duyulması çevrenin görünüşü değiştirmesine karşılık gelir. Yankının nota kâğıdına yazılmaması ve kâğıdın değişmeden bir sonraki konsere götürülmesi ise modifikasyonların genleri değiştirmediğini ve sonraki kuşaklara aktarılmadığını temsil eder.")
# 41
t(tip="karar",kalip="bağlam",z="orta",
k="Yıldız Hanım, büyüme çağındaki oğlunun boyunun arkadaşlarından kısa kaldığını düşünüyor. Çocuk doktoru, oğlunun boyunun sağlıklı sınırlar içinde olduğunu ve boyun hem genlerden hem de yaşam koşullarından etkilendiğini söylüyor.\n\n**Doktorun açıklamasına göre Yıldız Hanım'ın vermesi gereken en uygun karar aşağıdakilerden hangisidir?**",
s=["Oğlunun dengeli beslenmesine, yeterli uyumasına ve düzenli spor yapmasına özen göstermek",
   "Oğlunun boyu genlerle belirlendiği için hiçbir şeyi değiştirmemek",
   "Oğlunun boyunun yalnız beslenmeyle istenen her uzunluğa ulaşabileceğini düşünüp aşırı miktarda yemek yedirmek",
   "Oğlunun genlerinin değişmesi için doktordan ilaç istemek"],
cel=[None,"Boy yalnız genlerle belirlenmez; beslenme, uyku ve spor gibi koşullar genlerin izin verdiği sınırlar içinde boyu etkiler.",
     "Beslenme boyu genlerin belirlediği sınırların dışına çıkaramaz; aşırı beslenme sağlığa da zarar verir.",
     "Doktor çocuğun sağlıklı olduğunu söylemiştir; yaşam koşulları genleri değiştirmez, genleri değiştirmek de bir çözüm değildir."],
coz="Boy, genlerin belirlediği sınırlar içinde beslenme, uyku ve spor gibi çevre koşullarından etkilenir. Yıldız Hanım'ın yapabileceği en uygun şey, oğlunun bu sınırlar içinde en iyi gelişimi göstermesi için dengeli beslenme, yeterli uyku ve düzenli sporu sağlamaktır. Aşırı beslenme boyu sınırsız artırmaz, sağlığa zarar verir.")
# 42
CIZ["P29"]=sutun(["Antrenman\nöncesi","3 ay\nantrenman","6 ay\nantrenman","Antrenman\nbırakıldıktan\n6 ay sonra"],[30,33,36,31],"Kas kütlesi (kg)",renk=["#bdbdbd","#64b5f6","#1e88e5","#bdbdbd"],ylim=42,gen=(5.4,3.2))
t(tip="neden_sonuc",kalip="grafikli",z="kolay",g="P29",
k="Spor bilimleri öğrencisi Burak, bir yıl boyunca düzenli ağırlık antrenmanı yapan bir gönüllünün kas kütlesini ölçüyor. Gönüllü altıncı aydan sonra antrenmanı tamamen bırakıyor.\n\n**Burak'ın grafiğinde antrenman bırakıldıktan sonra kas kütlesinin azalmasının nedeni aşağıdakilerden hangisidir?**",
s=["Kas gelişimine yol açan çevre etkisinin, yani antrenmanın ortadan kalkması",
   "Gönüllünün kas genlerinin antrenmanla değişip daha sonra kaybolması",
   "Gönüllünün kas hücrelerinde mutasyon oluşması",
   "Antrenmanın kasları kalıcı olarak küçültmesi"],
cel=[None,"Antrenman genleri değiştirmez; kas gelişimi genler değişmeden oluşan bir modifikasyondur.",
     "Kas kütlesindeki azalma, etkenin ortadan kalkmasıyla açıklanır; mutasyonla ilgili bir bulgu yoktur.",
     "Antrenman süresince kas kütlesi 30 kg'dan 36 kg'a artmıştır; küçülme antrenman bırakılınca başlamıştır."],
coz="Grafikte kas kütlesi antrenmanla 30 kg'dan 36 kg'a çıkmış, antrenman bırakıldıktan 6 ay sonra 31 kg'a düşmüştür. Kas gelişimi düzenli sporun yol açtığı bir modifikasyondur; genleri değiştirmez. Bu yüzden değişikliğe yol açan etki ortadan kalkınca kas kütlesi de eski değerine yaklaşmıştır.")
# 43
t(tip="onculu",kalip="öncüllü",z="kolay",kurgu="KG3",
k="Meşe ağacında yaşayan bir kelebek türünün aynı anneden gelen tırtılları iki gruba ayrılıyor. Meşe çiçeğiyle beslenen tırtıllar sarı ve pürüzlü olup çiçeğe, meşe yaprağıyla beslenenler ise gri-yeşil ve düz olup ince bir dala benziyor. Araştırmacı şu yargıları tartışıyor:\n\nI. İki gruptaki tırtıllar farklı türlere aittir.\nII. Tırtılların görünüşünü, yedikleri besin etkilemektedir.\nIII. Çiçekle beslenen tırtılların yavruları yaprakla beslenirse dala benzeyebilir.\n\n**Araştırmacının yargılarından hangileri doğrudur?**",
s=["Yalnız II","I ve II","I ve III","II ve III"],sira=True,dogru="II ve III",
cel=["III de doğrudur; besinin etkisi genleri değiştirmediği için yavruların görünüşü kendi besinlerine göre oluşur.",
     "I yanlıştır; tırtılların hepsi aynı anneden gelmiştir, görünüşleri farklı olsa da türleri aynıdır.",
     "I yanlıştır; görünüş farkı farklı tür olmaktan değil, farklı besin almaktan kaynaklanır.",None],
coz="Tırtıllar aynı anneden geldiği için aynı türdendir (I yanlış). Gruplar arasındaki tek fark besindir; görünüşleri de besine göre değişmiştir (II doğru). Bu değişiklik genlere işlenmez. Bu nedenle çiçekle beslenen tırtılların yavruları yaprakla beslenirse dala benzeyebilir (III doğru). Çevre koşulunun genleri değiştirmeden görünüşü değiştirmesine modifikasyon denir.")
# 44
GEM["P30"]=("""One panel, a wooden laboratory table with a white sheet of paper and a ruler. Two leaves from the same large beech tree lie side by side on the paper. Leaf 1, taken from the sunny top of the tree, is small, thick, dark green and slightly leathery. Leaf 2, taken from deep shade inside the lower crown, is clearly about twice as large, thin, lighter green and almost translucent. A small hand lens lies next to the leaves. No people, no text, no numbers.""",["1. yaprak: ağacın güneş alan tepesinden","2. yaprak: ağacın gölgede kalan iç kısmından"])
t(tip="deney_yorumlama",kalip="görselli",z="zor",g="P30",
k="Batuhan, okul bahçesindeki büyük bir kayın ağacının tepesinden ve gölgede kalan iç kısmından yirmişer yaprak topluyor. Yaprakları ölçüp karşılaştırdığında iki grup arasında belirgin farklar buluyor ve fotoğrafta her gruptan bir yaprağı örnek olarak gösteriyor.\n\n**Batuhan'ın fotoğrafındaki yapraklara göre çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?**",
s=["Aynı ağacın yapraklarında büyüklük ve kalınlık farkını yaprağın geliştiği yerdeki ışık miktarı oluşturmuştur.",
   "Ağacın tepesindeki dalların hücrelerinin genleri iç kısımdaki dallarınkinden farklıdır.",
   "Gölgedeki yapraklar daha çok ışık aldığı için daha büyük olmuştur.",
   "Yaprak büyüklüğü kalıtsal değildir; bütün kayın ağaçlarının yaprakları aynı büyüklüktedir."],
cel=[None,"Yapraklar aynı ağaca aittir; ağacın bütün hücreleri aynı genleri taşır.",
     "Gölgedeki yapraklar daha az ışık almaktadır; az ışıkta yapraklar geniş ve ince gelişmiştir.",
     "Aynı ağaçta bile farklı büyüklükte yapraklar vardır; ayrıca yaprak büyüklüğünün sınırlarını genler belirler."],
coz="Fotoğrafta güneş alan tepeden alınan yaprak küçük, kalın ve koyu yeşil; gölgedeki yaprak ise büyük, ince ve açık yeşildir. Yaprakların hepsi aynı ağaca ait olduğu için genleri aynıdır; fark, yaprağın geliştiği yerdeki ışık miktarından kaynaklanır. Bu bir modifikasyon örneğidir. Az ışıkta geniş ve ince yapraklar, ışığı daha iyi yakalamaya yardımcı olur.")
# 45
def _iki_tavsan():
    a=tavsan({},renkli=True)[0]; b=tavsan({},renkli=False)[0]
    def f(ax):
        ax.axis("off")
        for i,(fn,et) in enumerate(((a,"1. yavru: 10 °C'de büyütüldü"),(b,"2. yavru: 30 °C'de büyütüldü"))):
            s_=ax.inset_axes([i*.5,.08,.5,.9]); fn(s_); s_.set_xlim(-2.6,3.3); s_.set_ylim(-1.6,2.7)
            ax.text(i*.5+.25,.02,et,ha="center",va="center",fontsize=9.5,weight="bold",transform=ax.transAxes)
    return (f,(6,2.5))
CIZ["P31"]=_iki_tavsan()
t(tip="karsilastirma",kalip="görselli",z="orta",g="P31",
k="Bir çiftlikte aynı anne ve babadan doğan iki Himalaya tavşanı yavrusundan biri 10 °C'lik, diğeri 30 °C'lik bir ortamda büyütülüyor. Yavrular yetişkin olunca çizimleri yapılıyor.\n\n**Çizimdeki iki tavşan karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?**",
s=["Koyu tüy rengi geni iki tavşanda da vardır; bu genin etkisi yalnız soğuk ortamda büyüyen tavşanda ortaya çıkmıştır.",
   "30 °C'de büyüyen tavşanda koyu tüy rengi geni yoktur.",
   "10 °C'de büyüyen tavşanın yavruları da sıcak ortamda kulakları koyu olarak doğar.",
   "İki tavşan arasındaki farkı anne ve babadan aldıkları farklı genler oluşturmuştur."],
cel=[None,"Bu tavşan soğuk ortama alınıp tüyleri tıraş edilirse uç bölgelerinde koyu tüy çıkar; gen vardır ama etkisini göstermemiştir.",
     "Yavruların kulak rengi kendi büyüdükleri ortamın sıcaklığına bağlıdır; annenin büyüdüğü ortam aktarılmaz.",
     "Yavrular aynı ırktan, aynı anne ve babadan gelmektedir; aralarındaki belirgin fark büyüdükleri ortamın sıcaklığına bağlıdır."],
coz="Çizimde 10 °C'de büyüyen tavşanın kulak, burun, ayak ve kuyruğu koyu; 30 °C'de büyüyen tavşanın ise bütün vücudu beyazdır. Himalaya tavşanlarında koyu tüy geni düşük sıcaklıkta etkisini gösterir. Sıcak ortamdaki tavşanda da bu gen vardır, ancak sıcaklık yüksek olduğu için etkisi ortaya çıkmamıştır. Bu fark bir modifikasyondur.")
# 46
CIZ["P32"]=tablo(["Saksı","Toprağın\npH değeri","Toprakta\nalüminyum","Çiçek rengi"],
                 [["A","5,0","Var","Mavi"],["B","5,0","Yok","Pembe"],["C","7,5","Var","Pembe"]],gen=(5,1.9))
t(tip="varsayim",kalip="tablolu",z="kolay",g="P32",
k="Esra, aynı ortanca bitkisinden aldığı çelikleri özellikleri farklı topraklarla doldurduğu üç saksıda yetiştiriyor ve açan çiçeklerin rengini kaydediyor.\n\n**Esra'nın tablosuna göre B saksısının toprağına alüminyum eklenseydi bitkinin yeni açan çiçekleri hangi renkte olurdu?**",
s=["Mavi","Pembe","Beyaz","Kırmızı"],
cel=[None,"Tabloda alüminyumun bulunduğu ve pH değeri 5,0 olan A saksısındaki bitki mavi açmaktadır; B'nin koşulları A'ya benzerdir.",
     "Tabloda beyaz çiçek açan bir ortanca yoktur; alüminyum eklenmesi beyaz renge yol açmaz.",
     "Tablodaki ortancalar mavi ya da pembe açmaktadır; kırmızıya ilişkin bir veri yoktur."],
coz="A saksısında pH değeri 5,0 ve alüminyum vardır; çiçekler mavidir. B'de pH değeri aynıdır ama alüminyum yoktur; çiçekler pembedir. C'de alüminyum vardır ama toprak bazik olduğu için çiçekler pembedir. B'ye alüminyum eklenirse koşulları A'ya benzer ve yeni çiçekler mavi açar. Çeliklerin genleri aynı olduğu için renk farkı topraktan kaynaklanır.")
# 47
CIZ["P33"]=cizgi_g([5,10,15,20,25,30],[[42,35,26,17,8,0]],["Himalaya tavşanı"],"Yavruların büyütüldüğü ortamın sıcaklığı (°C)","Koyu tüylerle kaplı vücut yüzeyi (%)",stil=("-o",),ylim=(0,50),gen=(5.4,3.1),renk=("#5d4037",))
t(tip="veri_yorumlama",kalip="grafikli",z="kolay",g="P33",
k="Bir araştırma çiftliğinde aynı ırktan Himalaya tavşanı yavruları sıcaklıkları farklı altı ortamda büyütülüyor. Yetişkin olduklarında vücutlarının ne kadarının koyu tüylerle kaplı olduğu ölçülüyor. Veriler temsilîdir.\n\n**Çiftliğin grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
s=["Ortamın sıcaklığı azaldıkça koyu tüylerle kaplı vücut yüzeyi artmaktadır.",
   "Ortamın sıcaklığı arttıkça koyu tüylerle kaplı vücut yüzeyi artmaktadır.",
   "30 °C'de büyütülen tavşanların vücudunun yarısı koyu tüylüdür.",
   "Ortamın sıcaklığı tüy rengini etkilememektedir."],
cel=[None,"Grafikte sıcaklık 5 °C'den 30 °C'ye çıktıkça koyu yüzey %42'den %0'a düşmektedir.",
     "30 °C'de koyu tüylü vücut yüzeyi %0'dır; tavşanların tamamı beyazdır.",
     "Koyu yüzey oranı sıcaklığa bağlı olarak %0 ile %42 arasında değişmektedir."],
coz="Grafikte koyu tüylerle kaplı vücut yüzeyi 5 °C'de %42, 15 °C'de %26, 30 °C'de %0'dır; sıcaklık azaldıkça artmaktadır. Himalaya tavşanında koyu tüy geni düşük sıcaklıkta etkisini gösterir. Bu değişiklik genleri değiştirmeyen bir modifikasyondur.")
# 48
CIZ["P34"]=kartlar([("Arda'nın deney planı",["1. Aynı anneden doğan 20 yavru japon balığı seçeceğim.","2. Balıkların hepsini aynı akvaryuma koyacağım.","3. Hepsine renk maddesi içeren yem vereceğim.","4. İki ay sonra balıkların rengini ölçeceğim."])],w=6.6,h=2.7,gen=(5.4,2.2),fs=9.5)
t(tip="deney_tasarimi",kalip="görselli",z="kolay",g="P34",
k="Arda, \"Japon balıklarının turuncu rengi yedikleri yemdeki renk maddesinden etkilenir.\" hipotezini sınamak için bir plan hazırlıyor. Öğretmeni planda önemli bir eksik olduğunu söylüyor.\n\n**Arda'nın deney planına eklenmesi gereken aşağıdakilerden hangisidir?**",
s=["Renk maddesi içermeyen yemle beslenen ikinci bir balık grubu",
   "Farklı türden balıklardan oluşan ikinci bir grup",
   "Balıkların sayısını 20'den 10'a indirmek",
   "Balıklara iki farklı sıcaklıkta su vermek"],
cel=[None,"Farklı türden balıklar farklı genlere sahiptir; renk farkının yemden mi genlerden mi kaynaklandığı anlaşılamaz.",
     "Balık sayısını azaltmak karşılaştırma eksikliğini gidermez, sonuçların güvenilirliğini de azaltır.",
     "Sıcaklığı değiştirmek ikinci bir değişken ekler; yemin etkisi anlaşılamaz."],
coz="Arda'nın planında bütün balıklar aynı yemi almaktadır; karşılaştırma yapılacak bir grup yoktur. Yemin etkisini görmek için aynı anneden doğan balıklardan bir kısmı renk maddesi içermeyen yemle, diğer koşullar aynı olacak şekilde beslenmelidir. Bu kontrol grubu sayesinde renk farkı yeme bağlanabilir.")
# 49
t(tip="gorus_degerlendirme",kalip="bağlam",z="kolay",
k="Bir hayvancılık fuarında, özel yemle beslenip çok iri hâle gelen bir buzağı sergileniyor. Üç ziyaretçi buzağı hakkında konuşuyor.\nCemal: \"Buzağının iri olmasında beslenmenin etkisi var.\"\nSevgi: \"Bu buzağının yavruları, normal yemle beslense de aynı irilikte olur.\"\nOkan: \"Beslenme buzağının genlerini değiştirmemiştir.\"\n\n**Ziyaretçilerden hangilerinin görüşü bilimsel olarak doğrudur?**",
s=["Cemal ve Okan","Yalnız Cemal","Sevgi ve Okan","Cemal ve Sevgi"],
cel=[None,"Okan da haklıdır; beslenme vücut büyüklüğünü etkiler ama genleri değiştirmez.",
     "Sevgi yanılmaktadır; beslenmeyle kazanılan irilik genlere işlenmediği için yavrulara aktarılmaz.",
     "Sevgi'nin görüşü, çevre etkisiyle kazanılan özelliklerin kalıtsal olduğu yanılgısını yansıtır."],
coz="Buzağının iriliğinde özel yemle beslenmenin etkisi vardır (Cemal haklı). Beslenme genleri değiştirmez (Okan haklı). Genler değişmediği için bu irilik yavrulara aktarılmaz; yavrular normal yemle beslenirse kendi genlerinin ve koşullarının izin verdiği büyüklüğe ulaşır (Sevgi yanılıyor).")
# 50

CIZ["P70"]=tablo(["Kafes","Toplam\nçekirge","Kahverengi\nçekirge"],[["1","10","2"],["2","40","12"],["3","120","96"]],gen=(4.2,1.9))
t(tip="oran_hesabi",kalip="tablolu",z="orta",g="P70",kurgu="KG7",islev="Öğrenci kafeslerdeki toplam ve kahverengi çekirge sayılarını yalnız görselden alır.",
k="Bazı çöl çekirgeleri tek başına yaşarken yeşil, kalabalıkta büyüdüklerinde ise kahverengi olur. Bir araştırmacı aynı anne ve babadan gelen yavruları eşit büyüklükteki üç kafese farklı sayılarda yerleştiriyor. Kalabalığın etkisini belirlemek için kahverengi çekirgelerin kafesteki oranlarını hesaplıyor. Veriler temsilîdir.\n\n**Araştırmacının verilerine göre en kalabalık kafesteki kahverengi çekirge oranı, en az çekirge bulunan kafestekinin kaç katıdır?**",
s=["4","8","12","48"],sira=True,dogru="4",
cel=[None,"3. kafesteki kahverengi sayısı 2. kafestekine bölünmüştür; istenen, 3 ve 1. kafeslerdeki oranların karşılaştırılmasıdır.",
     "12, toplam çekirge sayılarının birbirine bölümüdür; kahverengi olanların oranını göstermez.",
     "48, kahverengi çekirge sayılarının birbirine bölümüdür; kafeslerdeki toplam sayıların farklı olduğu hesaba katılmamıştır."],
coz="1. kafeste 10 çekirgenin 2'si kahverengidir; oran %20'dir. 3. kafeste 120 çekirgenin 96'sı kahverengidir; oran %80'dir. 80 / 20 = 4 olduğundan oran 4 katına çıkmıştır. Toplam sayılar farklı olduğu için kahverengi çekirge sayılarını doğrudan bölmek yanıltır. Kardeş çekirgelerin rengi kalabalığın etkisiyle, genler değişmeden farklılaşmıştır; bu bir modifikasyondur.")

# ===================== OYSS =====================
# O1 — deney tasarımı (Himalaya tavşanı)
o(tip="deney_tasarimi",z="orta",
k="Bir öğrenci, Himalaya tavşanlarının gövdesindeki beyaz tüylerin, gövde hücrelerinde koyu renk geni bulunmadığı için beyaz olduğunu düşünüyor. Öğretmeni ise genin gövde hücrelerinde de bulunduğunu, ancak gövde sıcak olduğu için etkisini göstermediğini söylüyor. Araştırma ekibinin elinde sağlıklı Himalaya tavşanları, tıraş makinesi, buz torbaları ve yumuşak sargı bezi var.",
p=[("Öğretmenin görüşünü sınamak için bir hipotez yazınız.","Örnek: Himalaya tavşanının gövdesindeki bir bölge tıraş edilip soğuk tutulursa bu bölgede koyu tüyler çıkar.",2,
    "Hipotezde soğutma ile tüy rengi arasında ilişki kurup hangi bölgenin soğutulacağını belirtmeyen cevap 1 puan."),
   ("Deneyin aşamalarını kontrol grubunu da belirterek yazınız.","İki tavşanın sırtında aynı büyüklükte bölgeler tıraş edilir. Birinin tıraşlı bölgesine sargı bezine sarılı buz torbası bağlanır ve tüyler çıkana kadar düzenli olarak yenilenir; diğerinin tıraşlı bölgesine buz konmaz (kontrol). Yeni çıkan tüylerin rengi karşılaştırılır.",3,
    "Aşamaları doğru yazıp kontrol grubunu belirtmeyen cevap 2 puan; yalnız \"sırta buz koyarız\" diyen cevap 1 puan."),
   ("Buz konan bölgede koyu tüy çıkarsa bu sonuç hangi görüşü destekler? Açıklayınız.","Öğretmenin görüşünü destekler. Koyu tüy çıkması, gövde hücrelerinde koyu renk geninin bulunduğunu ve düşük sıcaklıkta etkisini gösterdiğini kanıtlar; gen yoksa soğutma koyu tüy oluşturamazdı.",2,
    "Doğru görüşü seçip gerekçesinde genin varlığını belirtmeyen cevap 1 puan.")])
# O2 — kaplumbağa kumsalları
CIZ["P36"]=gruplu(["2016","2019","2022"],[[58,64,71],[82,91,97]],["Ağaçlarla gölgelenen kumsal","Açık kumsal"],"Dişi yavru oranı (%)",renk=("#80cbc4","#ffb74d"),ylim=115,gen=(5.6,3.1))
o(tip="veri_yorumlama",z="zor",g="P36",
k="Deniz kaplumbağalarında yumurtaların geliştiği kumun sıcaklığı arttıkça dişi yavru oranı artar. Bir doğa koruma ekibi, aynı kaplumbağa topluluğunun yumurta bıraktığı iki kumsalda üç farklı yılda çıkan yavruların cinsiyetini belirliyor. Veriler temsilîdir.",
p=[("İki kumsaldaki dişi yavru oranlarını karşılaştırınız ve yıllar içindeki değişimi yazınız.","Açık kumsalda dişi oranı her yıl gölgeli kumsaldakinden yüksektir. İki kumsalda da oran yıllar içinde artmıştır (gölgeli: %58'den %71'e; açık: %82'den %97'ye).",3,
    "Yalnız kumsalları karşılaştırıp yıllar içindeki değişimi yazmayan ya da yalnız yıllık değişimi yazan cevap 2 puan; tek bir değeri karşılaştıran cevap 1 puan."),
   ("Kumsallar arasındaki farkın genlerden değil çevreden kaynaklandığını gerekçesiyle açıklayınız.","Yumurtalar aynı kaplumbağa topluluğuna aittir; iki kumsal arasındaki fark kumun sıcaklığıdır. Açık kumsalın kumu daha sıcak olduğu için daha fazla dişi yavru çıkmıştır.",2,
    "Kum sıcaklığını belirtip yumurtaların aynı topluluktan geldiğini kullanmayan cevap 1 puan."),
   ("Açık kumsalda dişi oranının %97'ye ulaşması kaplumbağa topluluğu için neden sorun olabilir? Ekibe bir çözüm önerisi yazınız.","Erkek yavru çok az olursa ileride çiftleşecek erkek bulmak zorlaşır ve topluluk küçülebilir. Yuvaların üzerine gölgelik kurmak ya da yumurtaları daha serin bölgelere taşımak önerilebilir.",2,
    "Sorunu doğru açıklayıp çözüm önermeyen ya da yalnız çözüm yazan cevap 1 puan.")])
# O3 — ikizler
GEM["P37"]=("""Two head-and-shoulders portraits side by side of two identical twin sisters, both about 60 years old, with the same face shape, nose, eye shape and eye colour. Portrait 1: the sister who spent decades working outdoors in the sun: tanned, deeply wrinkled skin with sun spots on the cheeks and forehead, grey hair tied back. Portrait 2: the sister who worked indoors and used sun protection: lighter, smoother skin with only fine lines, grey hair tied back. Same plain background and lighting. No text, no numbers.""",["1. kardeş","2. kardeş"])
o(tip="neden_sonuc",z="orta",g="P37",
k="Bir dergide yayımlanan fotoğraflardaki iki kız kardeş tek yumurta ikizidir. Kardeşlerden biri yıllarca açık havada tarım işçisi olarak çalışmış, diğeri kapalı bir ortamda çalışıp güneşten korunmuştur. Fotoğraflar kardeşler altmış yaşındayken çekilmiştir.",
p=[("Kardeşlerin yüz şekli ve göz renginin aynı olmasının nedenini açıklayınız.","Tek yumurta ikizleri aynı döllenmiş yumurtadan geliştiği için genleri aynıdır; yüz şekli ve göz rengi genlerle belirlenmiştir.",2,
    "\"Kardeş oldukları için\" deyip aynı döllenmiş yumurtadan gelişmeyi belirtmeyen cevap 1 puan."),
   ("Kardeşlerin derileri arasındaki farkın nedenini açıklayınız ve bu farkın türünü belirtiniz.","Birinci kardeşin uzun yıllar güneş ışığına maruz kalması derisinin koyulaşmasına, kırışmasına ve lekelenmesine yol açmıştır. Genleri aynı olduğu için bu fark çevreden kaynaklanan bir modifikasyondur.",3,
    "Farkı güneşe bağlayıp modifikasyon olduğunu belirtmeyen cevap 2 puan; yalnız \"yaşam koşulları farklı\" diyen cevap 1 puan."),
   ("Birinci kardeşin çocukları olsaydı derisindeki bu değişikliklerin çocuklarına aktarılıp aktarılmayacağını açıklayınız.","Aktarılmaz; bu değişiklikler genleri değiştirmeyen modifikasyonlardır ve üreme hücreleriyle çocuklara geçmez.",2,
    "\"Aktarılmaz\" deyip nedenini açıklamayan cevap 1 puan.")])
# O4 — pH ölçeği

CIZ["P75"]=tablo(["Sera","Işık","Sıcaklık\n(°C)","Kırmızılık\npuanı (1-10)","Bir marulun\nkütlesi (g)"],[["1","Az","24","2","260"],["2","Çok","24","6","290"],["3","Çok","16","8","240"],["4","Çok","8","9","130"]],gen=(5.4,2.2))
o(tip="karar",z="orta",g="P75",kurgu="KG8",islev="Öğrenci seraların koşullarını, marulların renk puanını ve kütlesini yalnız görselden alır.",
k="Zeynep Hanım, aynı marul çeşidinin tohumlarını koşulları farklı dört serada yetiştiriyor. Bir lokanta, kırmızılık puanı en az 7 ve kütlesi en az 200 g olan marullar istiyor. Zeynep Hanım deneme sonuçlarını temsilî verilerle tabloya yazıyor.",
p=[("Lokantanın iki ölçütünü de karşılayan serayı belirleyip kararınızı tablodaki değerlerle gerekçelendiriniz.","3. sera. Kırmızılık puanı 8, marul kütlesi 240 g'dır. 1 ve 2. seralarda renk puanı 7'nin altında, 4. serada kütle 200 g'ın altındadır.",2,
    "3. serayı seçip gerekçede yalnız bir ölçütü kullanan cevap 1 puan."),
   ("Seralardaki marulların renklerinin farklı olmasını genler ve çevre koşulları bakımından açıklayınız.","Marullar aynı çeşidin tohumlarından yetiştiği için genleri benzerdir. Işık ve sıcaklık, kırmızı renk maddesinin ne kadar yapılacağını etkilemiştir. Genler değişmeden çevre etkisiyle oluşan bu fark bir modifikasyondur.",3,
    "Farkı çevre koşullarına bağlayıp genlerin değişmediğini belirtmeyen cevap 2 puan; yalnız \"modifikasyondur\" diyen cevap 1 puan."),
   ("Komşusunun \"4. seradaki en kırmızı marulların tohumlarını 1. serada yetiştirirsen yine çok kırmızı marul alırsın.\" önerisini değerlendiriniz.","Öneri uygun değildir. 4. seradaki koyu kırmızılık bol ışık ve düşük sıcaklıktan kaynaklanmıştır, tohumla aktarılmaz. 1. seranın koşullarında yetişen marulların kırmızılık puanı yine düşük olur.",2,
    "Önerinin uygun olmadığını yazıp rengin çevre koşullarından kaynaklandığını belirtmeyen cevap 1 puan.")])
# O5 — deney tasarımı (ışık ve fide rengi)
o(tip="deney_tasarimi",z="kolay",kurgu="KG11",
k="Rüzgârlı tepelerdeki bitkilerin genellikle kısa ve kalın gövdeli olduğunu fark eden bir okul kulübü, \"Gövdesi her gün hafifçe sallanan fasulye fideleri, sallanmayanlardan daha kısa olur.\" hipotezini sınayacak. Kulübün elinde aynı bitkiden alınmış fasulye tohumları, aynı büyüklükte saksılar, toprak ve cetvel var.",
p=[("Deneyin bağımsız ve bağımlı değişkenlerini yazınız.","Bağımsız değişken: fidelerin gövdesinin sallanıp sallanmaması. Bağımlı değişken: fidelerin boyu.",2,
    "Yalnız bir değişkeni doğru yazan cevap 1 puan."),
   ("Deneyin nasıl yapılacağını, aynı tutulacak koşulları da belirterek açıklayınız.","Tohumlar saksılara ekilir, benzer boydaki fideler iki gruba ayrılır. Bir grubun gövdeleri her gün aynı süre hafifçe sallanır, diğer gruba dokunulmaz. Işık, su, sıcaklık ve toprak aynı tutulur; birkaç hafta sonra boylar ölçülür.",3,
    "İki grubu doğru kurup aynı tutulacak koşullardan en az ikisini yazmayan cevap 2 puan; yalnız bir grubun yapılışını yazan cevap 1 puan."),
   ("Sallanan fidelerin daha kısa kaldığını varsayarak bu özelliğin tohumlarla sonraki kuşağa geçip geçmeyeceğini açıklayınız.","Geçmez. Kısalık, sallanmanın yani çevrenin etkisiyle oluşmuş bir modifikasyondur; fidelerin genleri değişmemiştir. Tohumlardan yetişen fideler sallanmazsa normal boya ulaşır.",2,
    "\"Geçmez\" deyip genlerin değişmediğini belirtmeyen cevap 1 puan.")])
# O6 — arıcı tablosu
CIZ["P39"]=tablo(["Larva","1-3. gün besini","4-6. gün besini","Yetişkin olduğunda"],
                 [["1","Arı sütü","Arı sütü","Kraliçe arı"],["2","Arı sütü","Bal ve polen","İşçi arı"],["3","Arı sütü","Bal ve polen","İşçi arı"]],gen=(5.6,1.9))
o(tip="karsilastirma",z="orta",g="P39",
k="Bir arıcılık kooperatifi, aynı kraliçenin döllenmiş yumurtalarından çıkan üç larvanın beslenmesini ve yetişkin olduklarında hangi arıya dönüştüklerini kaydediyor.",
p=[("Tablodaki larvalardan hangisinin farklı bir arıya dönüştüğünü ve bunun nedenini yazınız.","1. larva kraliçe arıya dönüşmüştür; çünkü larva döneminin tamamında arı sütüyle beslenmiştir. 2. ve 3. larvalar 4. günden sonra bal ve polenle beslenip işçi arı olmuştur.",2,
    "Larvayı doğru seçip nedeni beslenmeye bağlamayan cevap 1 puan."),
   ("Üç larvanın genlerinin benzer olduğu hâlde farklı arılara dönüşmesini açıklayınız ve bu değişikliğin türünü belirtiniz.","Larvaların hepsi aynı kraliçenin yumurtalarından gelişmiştir. Beslenme genleri değiştirmez; ancak hangi özelliklerin ortaya çıkacağını etkiler. Bu, çevre etkisiyle oluşan bir modifikasyondur.",3,
    "Beslenmenin genleri değiştirmediğini açıklayıp modifikasyon olduğunu belirtmeyen cevap 2 puan; yalnız \"beslenme farklı\" diyen cevap 1 puan."),
   ("Kraliçe arısı ölen bir kovanda yeni kraliçe yetiştirmek isteyen arıcıya tablodaki verilere göre öneride bulununuz.","Genç larvalardan biri larva döneminin tamamında arı sütüyle beslenmelidir.",2,
    "Arı sütüyle beslenmeyi önerip bunun larva döneminin tamamında sürmesi gerektiğini belirtmeyen cevap 1 puan.")])
# O7 — afişteki hatalar
CIZ["P40"]=kartlar([("Modifikasyon afişi",["1. Modifikasyon, çevre koşullarının etkisiyle oluşur.","2. Modifikasyonda canlının genleri değişir.","3. Güneşte bronzlaşma bir modifikasyon örneğidir.","4. Modifikasyonlar yavrulara aktarılır.","5. Aynı genlere sahip canlılar farklı ortamlarda farklı görünebilir."])],w=6.8,h=3.1,gen=(5.6,2.5),fs=9.5)
o(tip="hata_bulma",z="kolay",g="P40",
k="Bilim şenliğinde sergilenecek modifikasyon afişini inceleyen jüri üyesi, afişte iki bilginin yanlış olduğunu söylüyor.",
p=[("Afişteki yanlış iki bilginin numarasını yazınız.","2 ve 4.",2,
    "Yalnız birini doğru yazan ya da iki yanlışın yanında doğru bir bilgiyi de yanlış sayan cevap 1 puan."),
   ("Yanlış bilgileri doğru biçimde yeniden yazınız.","2: Modifikasyonda canlının genleri değişmez; yalnız görünüşü değişir. 4: Modifikasyonlar genleri değiştirmediği için yavrulara aktarılmaz.",2,
    "Yalnız bir bilgiyi doğru düzelten cevap 1 puan."),
   ("Afişteki 5 numaralı bilgiyi destekleyen bir örnek yazınız.","Aynı ortanca bitkisinden alınan çelikler asidik toprakta mavi, bazik toprakta pembe çiçek açar; ya da aynı anne-babadan doğan Himalaya tavşanları soğukta ve sıcakta farklı renkte tüy oluşturur.",2,
    "Örneği yazıp genlerin aynı ve ortamların farklı olduğunu belirtmeyen cevap 1 puan.")])
# O8 — harita kelebeği
GEM["P41"]=("""Two panels side by side, each showing one European map butterfly (Araschnia levana) with open wings photographed from above on a green leaf. Panel 1: the spring form: wings mainly bright ORANGE with small black spots and patches. Panel 2: the summer form of the same species: wings mainly BLACK with a clear creamy-WHITE band across both wings and thin orange lines. Same size, same wing shape in both panels. No people, no text, no numbers.""",["İlkbahar bireyi","Yaz bireyi"])
o(tip="varsayim",z="zor",g="P41",
k="Avrupa harita kelebeği yılda iki kuşak verir. Sonbaharda günler kısayken gelişen larvalardan ilkbaharda çıkan kelebekler ile yazın uzun günlerde gelişen larvalardan çıkan kelebekler çok farklı görünür. Bu iki tip bir zamanlar farklı türler sanılmıştır.",
p=[("İki kelebeğin aynı türden olduğu hâlde farklı görünmesini açıklayınız.","Kelebeklerin genleri aynı türe özgüdür; kanat deseni larvanın geliştiği dönemdeki gün uzunluğu (ışık süresi) gibi çevre koşullarına göre farklı ortaya çıkar. Bu bir modifikasyondur.",3,
    "Farkı çevre koşuluna bağlayıp genlerin değişmediğini belirtmeyen cevap 2 puan; yalnız \"mevsimleri farklı\" diyen cevap 1 puan."),
   ("Yaz bireyinin larvaları laboratuvarda yapay olarak kısa gün koşullarında geliştirilseydi nasıl kelebekler oluşmasını beklersiniz? Gerekçesiyle yazınız.","Turuncu desenli (ilkbahar tipi) kelebekler oluşur; çünkü kanat desenini belirleyen, larvanın geliştiği dönemdeki ışık süresidir.",2,
    "Doğru tahmini yapıp gerekçeyi ışık süresine bağlamayan cevap 1 puan."),
   ("Bilim insanlarının bu iki tipi önceleri farklı türler sanmalarının nedenini ve bu yanılgının nasıl düzeltilebileceğini yazınız.","İki tipin görünüşü çok farklı olduğu için farklı türler sanılmıştır. Aynı çiftin yumurtalarından çıkan larvaları farklı ışık sürelerinde geliştirip iki tipin de oluştuğunu göstermek yanılgıyı düzeltir.",2,
    "Nedeni yazıp düzeltme yolunu yazmayan cevap 1 puan.")])
# O9 — hatalı sera düzeneği
CIZ["P42"]=kartlar([("1. sera",["Çuha çiçeği çeşidi: kırmızı çiçekli","Sıcaklık: 20 °C","Işık: günde 14 saat","Su: günde 200 mL"]),
                    ("2. sera",["Çuha çiçeği çeşidi: beyaz çiçekli","Sıcaklık: 35 °C","Işık: günde 8 saat","Su: günde 200 mL"])],w=3.1,h=2.4,gen=(6,2.4),fs=9.5)
o(tip="deney_tasarimi",z="zor",g="P42",
k="Bir öğrenci, \"Çuha çiçeğinin çiçek rengini yetiştirildiği ortamın sıcaklığı belirler.\" hipotezini sınamak için iki serada deney kuruyor. Deney sonunda 1. seradaki bitkiler kırmızı, 2. seradaki bitkiler beyaz çiçek açıyor ve öğrenci hipotezinin doğrulandığını söylüyor.",
p=[("Öğrencinin deney düzeneğindeki iki hatayı yazınız.","1) Seralarda farklı çeşitler kullanılmıştır; bitkilerin genleri farklıdır. 2) Sıcaklığın yanında ışık süresi de farklıdır; birden fazla değişken değiştirilmiştir.",2,
    "Yalnız bir hatayı yazan cevap 1 puan."),
   ("Hipotezi doğru biçimde sınayacak bir düzenek tasarlayınız.","Aynı ana bitkiden alınan çelikler iki seraya ayrılır. Seralardan biri 20 °C'de, diğeri 35 °C'de tutulur; ışık süresi (ör. günde 14 saat), su miktarı ve toprak iki serada aynıdır. Çiçeklenmede renkler karşılaştırılır.",3,
    "Aynı genli bitkileri kullanıp diğer değişkenleri sabitlemeyen ya da diğer değişkenleri sabitleyip aynı genli bitki kullanmayan cevap 2 puan; yalnız sıcaklığı farklı iki sera öneren cevap 1 puan."),
   ("Öğrencinin \"hipotezim doğrulandı\" sonucuna neden güvenilemeyeceğini açıklayınız.","Renk farkı sıcaklıktan, ışık süresinden ya da çeşitlerin genlerinin farklı olmasından kaynaklanabilir; hangisinin etkili olduğu bu düzenekle anlaşılamaz.",2,
    "Yalnız bir olası nedeni yazan cevap 1 puan.")])
# O10 — Siyam kedisi yavrusu
CIZ["P43"]=akis2([["Yavru anne karnında sıcak ortamda gelişir","Yavru tamamen açık renkli doğar","Büyüdükçe kulak, burun, ayak ve kuyruk uçları serinler","Bu bölgelerde koyu tüyler çıkar"]],gen=(6,1.5),fs=9,w=2.0)
o(tip="surec_siralama",z="orta",g="P43",
k="Bir kedi barınağında yeni doğan Siyam kedisi yavrularının neredeyse beyaz olduğu, birkaç hafta içinde kulak, burun, pati ve kuyruklarının koyulaştığı görülüyor. Barınak veterineri bu süreci bir akış şemasıyla anlatıyor.",
p=[("Yavruların doğduklarında açık renkli olmasının nedenini açıklayınız.","Anne karnındaki sıcaklık vücudun her yerinde yüksektir; koyu renk geni yalnız düşük sıcaklıkta etkisini gösterdiği için hiçbir bölgede koyu tüy oluşmaz.",2,
    "Anne karnının sıcak olduğunu yazıp genin düşük sıcaklıkta etkili olmasıyla ilişkilendirmeyen cevap 1 puan."),
   ("Akış şemasındaki süreçte genlerin değişip değişmediğini ve bu değişikliğin türünü gerekçesiyle yazınız.","Genler değişmez; koyu renk geni doğumdan önce de vücudun bütün hücrelerinde vardır. Değişen yalnız vücut bölgelerinin sıcaklığıdır; bu bir modifikasyondur.",3,
    "Genlerin değişmediğini yazıp modifikasyon olduğunu belirtmeyen cevap 2 puan; yalnız \"modifikasyon\" yazıp gerekçe vermeyen cevap 1 puan."),
   ("Bu yavrulardan biri sürekli çok sıcak bir evde, diğeri serin bir evde büyürse yetişkinlikte aralarında nasıl bir fark beklersiniz?","Serin evde büyüyen kedinin koyu bölgeleri daha geniş ve daha koyu, sıcak evde büyüyen kedininki daha açık ve dar olur.",2,
    "Farkın yönünü doğru yazıp sıcaklıkla ilişkilendirmeyen cevap 1 puan.")])
# O11 — civanperçemi
CIZ["P44"]=tablo(["Dikim yeri","Denizden\nyükseklik (m)","Ortalama\nbitki boyu (cm)","Çiçek sayısı\n(ortalama)"],
                 [["Kıyı bahçesi","30","82","45"],["Orta yükseklikteki bahçe","1400","48","22"],["Dağ bahçesi","3000","17","6"]],gen=(5.8,1.9))
o(tip="hipotez_sinama",z="zor",g="P44",
k="Botanikçiler, tek bir civanperçemi bitkisinin köklerini parçalara ayırarak aynı genlere sahip bitkiler elde ediyor ve bunları yüksekliği farklı üç bahçeye dikiyor. Ekipteki bir araştırmacı, \"Bitkilerin boyunu genler belirler; dikildikleri yer boyu değiştirmez.\" hipotezini savunuyor. Veriler temsilîdir.",
p=[("Tablodaki sonuçlar araştırmacının hipotezini destekliyor mu? Verilerle açıklayınız.","Desteklemiyor. Genleri aynı olan bitkilerin boyu kıyıda 82 cm, orta yükseklikte 48 cm, dağda 17 cm'dir; dikildikleri yer boyu açıkça etkilemiştir.",3,
    "\"Desteklemiyor\" deyip yalnız iki bahçeyi karşılaştıran cevap 2 puan; veri kullanmadan yalnız \"desteklemiyor\" diyen cevap 1 puan."),
   ("Botanikçilerin tohum yerine kök parçaları kullanmasının deneye katkısını açıklayınız.","Tek bitkinin kök parçalarından gelişen bitkilerin genleri aynıdır. Böylece bitkiler arasındaki farkların genlerden değil, yalnız çevre koşullarından kaynaklandığı söylenebilir.",2,
    "Genlerin aynı olduğunu yazıp bunun sonucu yorumlamaya katkısını açıklamayan cevap 1 puan."),
   ("Dağ bahçesindeki kısa bitkilerden alınan bir kök parçası kıyı bahçesine dikilirse nasıl bir bitki gelişmesini beklersiniz? Gerekçesiyle yazınız.","Kıyıdaki diğer bitkiler gibi uzun ve çok çiçekli bir bitki gelişir; çünkü dağdaki kısa boy genlerin değişmesinden değil, dağın soğuk ve zorlu koşullarından kaynaklanan bir modifikasyondur.",2,
    "Doğru tahmini yapıp modifikasyonun genleri değiştirmediğini belirtmeyen cevap 1 puan.")])
# O12 — at yetiştiricisi
o(tip="gorus_degerlendirme",z="zor",
k="Bir at yetiştiricisi, yıllarca yoğun antrenmanla hızlandırdığı şampiyon kısrağının taylarının da antrenman yapmadan hızlı olacağını söylüyor. Bir veteriner ise \"Taylar hızlı olabilir; ancak bunun nedeni annenin antrenmanı değil, annenin genleridir.\" diyor.",
p=[("Yetiştiricinin görüşündeki yanlışlığı açıklayınız.","Antrenmanla kasların ve dayanıklılığın gelişmesi bir modifikasyondur; genleri değiştirmez ve taylara aktarılmaz. Taylar antrenman yapmadan annelerinin kazandığı hıza ulaşamaz.",3,
    "Antrenman etkisinin aktarılmadığını yazıp modifikasyonun genleri değiştirmediğini açıklamayan cevap 2 puan; yalnız \"yanlıştır\" diyen cevap 0 puan, gerekçe olarak yalnız \"kalıtsal değil\" diyen cevap 1 puan."),
   ("Veterinerin görüşünü açıklayınız: Tayların hızlı olabilmesi hangi durumda mümkündür?","Kısrağın genlerinde hızlı koşmaya yatkınlık sağlayan özellikler varsa bu genler taylara aktarılabilir; taylar bu genlerle birlikte iyi antrenman alırsa hızlı olabilir.",2,
    "Genlerin aktarıldığını yazıp antrenmanın da gerektiğini belirtmeyen cevap 1 puan."),
   ("Yetiştiriciye taylarının hızlı at olması için bir öneride bulununuz.","Taylara uygun beslenme ve düzenli antrenman sağlanmalıdır; çünkü genlerin izin verdiği hıza ancak uygun çevre koşullarıyla ulaşılabilir.",2,
    "Öneriyi yazıp gerekçesini yazmayan cevap 1 puan.")])
# O13 — yumurta sarısı
CIZ["P45"]=cizgi_g([0,10,20,30,40],[[3,6,8,10,12]],["Yumurta sarısı renk puanı"],"Yemdeki sarı mısır oranı (%)","Yumurta sarısı renk puanı\n(1: açık sarı, 15: koyu turuncu)",stil=("-o",),ylim=(0,15),gen=(5.4,3.2),renk=("#ef6c00",))
o(tip="veri_yorumlama",z="orta",g="P45",
k="Bir tavuk çiftliğinde aynı ırktan tavuklar beş gruba ayrılıyor ve gruplara sarı mısır oranı farklı yemler veriliyor. Sarı mısır, yumurta sarısına renk veren maddeler içerir. Bir ay sonra yumurta sarılarının rengi 1-15 arasında puanlanıyor. Veriler temsilîdir.",
p=[("Yemdeki sarı mısır oranı ile yumurta sarısı rengi arasındaki ilişkiyi yazınız.","Yemdeki sarı mısır oranı arttıkça yumurta sarısının renk puanı artmakta, yani sarı daha koyu turuncu olmaktadır (puan 3'ten 12'ye çıkmıştır).",2,
    "İlişkiyi doğru yazıp grafikten değer kullanmayan cevap 1 puan."),
   ("Yumurta sarısı rengindeki bu farkın tavukların genlerinden kaynaklanmadığını nasıl söyleyebilirsiniz?","Tavukların hepsi aynı ırktandır ve aynı koşullarda tutulmuştur; gruplar arasındaki tek fark yemdir. Renk farkı yemdeki renk maddelerinden kaynaklanan bir modifikasyondur.",3,
    "Tek farkın yem olduğunu yazıp tavukların aynı ırktan olduğunu kullanmayan cevap 2 puan; yalnız \"yemden kaynaklanır\" diyen cevap 1 puan."),
   ("Koyu turuncu sarılı yumurtalardan çıkan civcivler mısırsız yemle beslenirse yumurtalarının sarısı nasıl olur? Açıklayınız.","Açık sarı olur; yumurta sarısının rengi annenin yemiyle ilgilidir ve genlerle aktarılmaz. Civcivler büyüyünce kendi yedikleri yeme göre renkli yumurta yaparlar.",2,
    "Doğru tahmini yapıp gerekçe yazmayan cevap 1 puan.")])
# O14 — geri dönebilen / dönemeyen
CIZ["P46"]=kartlar([("1. örnek",["Yazın güneşte bronzlaşan","bir çocuğun teni,","kışın yeniden açılıyor."]),
                    ("2. örnek",["Arı sütüyle beslenip","kraliçe arıya dönüşen bir arı,","ömrünün sonuna kadar","kraliçe arı olarak kalıyor."])],w=2.9,h=2.5,gen=(6,2.6),fs=9.5)
o(tip="karsilastirma",z="zor",g="P46",
k="Fen bilimleri öğretmeni, modifikasyonların her zaman aynı biçimde sonuçlanmadığını göstermek için iki örneği kartlara yazıyor.",
p=[("İki örneğin modifikasyon olarak ortak özelliğini yazınız.","İkisinde de değişiklik çevre koşullarının (güneş ışığı, beslenme) etkisiyle oluşmuştur ve canlının genleri değişmemiştir.",2,
    "Ortak özelliği yalnız \"çevre etkisi\" ya da yalnız \"genler değişmez\" biçiminde yazan cevap 1 puan."),
   ("İki örnek arasındaki farkı açıklayınız.","1. örnekte değişiklik geri dönebilmektedir; güneş ışığı azalınca ten eski rengine döner. 2. örnekte ise larva döneminde beslenmeyle oluşan değişiklik kalıcıdır; yetişkin arı işçi arıya dönüşmez.",3,
    "Geri dönebilme farkını belirtip örneklerle açıklamayan cevap 2 puan; yalnız \"biri insan biri arı\" gibi yüzeysel bir fark yazan cevap 0 puan."),
   ("2. örnekteki değişiklik kalıcı olduğu hâlde neden kalıtsal değildir? Açıklayınız.","Kraliçe arının genleri işçi arılarınkinden farklılaşmamıştır; değişiklik genlere işlenmediği için yumurtalarından çıkan larvalar da beslenmelerine göre kraliçe ya da işçi arı olur.",2,
    "Genlerin değişmediğini yazıp larvaların beslenmesiyle ilişkilendirmeyen cevap 1 puan.")])
# O15 — iki renkli ortanca
GEM["P47"]=("""One panel, a single large hydrangea bush growing in a garden bed right next to a new grey concrete garden wall. The half of the bush closest to the concrete wall has clearly PINK flower heads; the other half of the same bush, further from the wall and next to a pile of dark pine-needle mulch, has clearly BLUE flower heads. The bush is one single plant with one main stem base. No people, no text, no numbers.""",["Beton duvar tarafı","Çam iğnesi malçı tarafı"])
o(tip="neden_sonuc",z="orta",g="P47",
k="Bahçesine yeni bir beton duvar ördüren Murat Bey, duvarın hemen yanındaki tek bir ortanca bitkisinin iki farklı renkte çiçek açtığını fark ediyor. Bir ziraat mühendisi, betondan toprağa karışan kireçli maddelerin toprağın pH değerini yükselttiğini, çam iğnelerinin ise toprağı asitleştirdiğini söylüyor.",
p=[("Tek bir bitkinin iki farklı renkte çiçek açmasını açıklayınız.","Bitkinin bütün hücrelerinde aynı genler bulunur; ancak köklerin bir kısmı duvarın yanındaki bazik toprakta, bir kısmı çam iğneli asidik toprakta bulunur. Bazik tarafta pembe, asidik tarafta mavi çiçekler açar.",3,
    "Toprağın iki tarafta farklı olduğunu yazıp genlerin aynı olduğunu belirtmeyen cevap 2 puan; yalnız \"toprak farklı\" diyen cevap 1 puan."),
   ("Bu örneğin, renk farkının genlerden kaynaklanmadığını gösteren güçlü bir kanıt olmasının nedenini yazınız.","Farklı renkler aynı bitkide görülmektedir; aynı bitkinin genleri her yerde aynı olduğu için renk farkı ancak çevre koşullarıyla açıklanabilir.",2,
    "Yalnız \"aynı bitki\" yazıp genlerin aynı olmasıyla ilişkilendirmeyen cevap 1 puan."),
   ("Murat Bey bitkinin tamamen mavi çiçek açmasını istiyor. Ona bir öneri yazınız.","Duvar tarafındaki toprağa da çam iğnesi malçı ya da asitlendirici bir madde ekleyerek toprağın pH değerini düşürmelidir.",2,
    "Öneriyi yazıp pH değerinin düşürülmesi gerektiğini belirtmeyen cevap 1 puan.")])
