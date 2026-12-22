KOD="F.8.2.3.3"; AD="Mutasyonla modifikasyon arasındaki farklar ile ilgili çıkarımda bulunur."
from ciz import *
# ---- bu kazanıma özgü çizim yardımcıları (kart, tablo, akış, D-Y ağacı, Venn, grafikler, baz dizisi)
import textwrap, matplotlib.patches as mp, matplotlib.ticker as _mt, re as _re
def _w(t,n): return "\n".join(textwrap.fill(p,n,break_long_words=False) if p else "" for p in str(t).split("\n"))
def vir(c):
    fn,gen=c
    def f(ax):
        fn(ax); ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        for t in ax.texts:
            if _re.fullmatch(r"-?\d+\.\d+",t.get_text()): t.set_text(t.get_text().replace(".",","))
    return (f,gen)
def tab(baslik,satir,gen=None,w=None,fs=9,vurgu=None):
    """Tablo: hücre metinleri w (sütun başına karakter) ile sarılır; satır yükseklikleri satır sayısına göre ayarlanır."""
    n=len(baslik); w=w or [max(8,min(28,max(len(str(r[j])) for r in [baslik]+satir))) for j in range(n)]
    B=[_w(b,w[j]) for j,b in enumerate(baslik)]; S=[[_w(c,w[j]) for j,c in enumerate(r)] for r in satir]
    sat=[max(x.count("\n")+1 for x in r) for r in [B]+S]
    H=sum(.26*k+.1 for k in sat)+.15; Wd=sum(.085*x+.25 for x in w)
    gen=gen or (min(6,Wd),H)
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=S,colLabels=B,loc="center",cellLoc="center",colWidths=[x/sum(w) for x in w])
        t.auto_set_font_size(False); t.set_fontsize(fs)
        tot=sum(.26*k+.1 for k in sat)
        for (i,j),c in t.get_celld().items():
            c.set_height((.26*sat[i]+.1)/tot*.98)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
            if vurgu and (i,j) in vurgu: c.set_facecolor("#fff3c4")
    return (f,gen)
def kartlar(liste,ncol=3,w=24,renk="#e3f2fd",ec="#1565c0",fs=9,baslik="",kw=None):
    """liste: (etiket, metin). Numaralı/harfli kartlar ızgarası."""
    n=len(liste); nr=(n+ncol-1)//ncol; kw=kw or min(1.95,5.9/ncol-.12)
    T=[_w(m,w) for _,m in liste]; L=[t.count("\n")+1 for t in T]
    kh=max(L)*.19+.42
    W=ncol*(kw+.12); H=nr*(kh+.14)+(.35 if baslik else .05)
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
        if baslik: ax.text(W/2,H-.17,baslik,ha="center",va="center",fontsize=fs+.5,weight="bold")
        for i,((et,_),t) in enumerate(zip(liste,T)):
            r,c=divmod(i,ncol); x=c*(kw+.12)+.06; y=H-(.35 if baslik else .05)-(r+1)*(kh+.14)+.07
            ax.add_patch(mp.FancyBboxPatch((x,y),kw,kh,boxstyle="round,pad=0,rounding_size=.08",fc=renk,ec=ec,lw=1.2))
            ax.text(x+.1,y+kh-.15,et,ha="left",va="center",fontsize=fs+.5,weight="bold",color=ec)
            ax.text(x+kw/2,y+(kh-.25)/2,t,ha="center",va="center",fontsize=fs)
    return (f,(W,H))
def akis(adim,w=16,renk="#e3f2fd",ec="#1565c0",fs=9,ok_et=None):
    """Yatay akış (en çok 4 adım) ya da 5+ adımda dikey akış."""
    n=len(adim); T=[_w(a,w) for a in adim]; L=max(t.count("\n")+1 for t in T)
    if n<=4 and w<=20:
        bw=min(1.3,(5.9-.38*(n-1))/n); bh=L*.19+.3; W=n*bw+(n-1)*.38; H=bh+.5
        def f(ax):
            ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
            for i,t in enumerate(T):
                x=i*(bw+.38); ax.add_patch(mp.FancyBboxPatch((x,.25),bw,bh,boxstyle="round,pad=0,rounding_size=.07",fc=renk,ec=ec,lw=1.2))
                ax.text(x+bw/2,.25+bh/2,t,ha="center",va="center",fontsize=fs)
                if i<n-1:
                    ax.annotate("",(x+bw+.36,.25+bh/2),(x+bw+.02,.25+bh/2),arrowprops=dict(arrowstyle="-|>",lw=1.4,color="#444"))
                    if ok_et: ax.text(x+bw+.19,.25+bh/2+.17,ok_et[i],ha="center",fontsize=8.5,weight="bold")
        return (f,(W,H))
    bw=4.2; bh=L*.19+.22; H=n*bh+(n-1)*.3+.1; W=bw+.2
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
        for i,t in enumerate(T):
            y=H-.05-(i+1)*bh-i*.3; ax.add_patch(mp.FancyBboxPatch((.1,y),bw,bh,boxstyle="round,pad=0,rounding_size=.07",fc=renk,ec=ec,lw=1.2))
            ax.text(.1+bw/2,y+bh/2,t,ha="center",va="center",fontsize=fs)
            if i<n-1: ax.annotate("",(.1+bw/2,y-.28),(.1+bw/2,y-.02),arrowprops=dict(arrowstyle="-|>",lw=1.4,color="#444"))
    return (f,(W,H))
def agac(ifade,w=19):
    """Tanılayıcı dallanmış ağaç: 7 ifade (1 + 2 + 4), D/Y dalları, 8 çıkış."""
    def f(ax):
        ax.set_xlim(0,6.0); ax.set_ylim(.1,8.0); ax.axis("off")
        X=[.85,2.75,4.65]; ys=[[4],[6,2],[7,5,3,1]]; k=0; bw=1.6
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                ax.text(X[lv],y,_w(ifade[k],w),ha="center",va="center",fontsize=9,bbox=dict(boxstyle="round,pad=.3",fc="#e3f2fd",ec="#1565c0")); k+=1
                hed=[(X[lv+1]-bw/2-.05,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(5.62,y+.45),(5.62,y-.45)]
                for nn,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+bw/2+.02,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.22 if et=="D" else -.22),et,ha="center",va="center",fontsize=9,weight="bold",color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.2,ty,str(2*j+nn+1),ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="circle,pad=.2",fc="#fff9c4",ec="#555"))
        ax.text(5.8,7.85,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,(6.0,5.6))
def venn(sol,orta,sag,b1,b2,w=16):
    def f(ax):
        ax.set_xlim(-3.6,3.6); ax.set_ylim(-2.3,2.6); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-1.0,0),2.05,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((1.0,0),2.05,fc="#f8bbd0",ec="#ad1457",alpha=.55,lw=1.5))
        ax.text(-1.6,2.3,b1,ha="center",fontsize=10,weight="bold"); ax.text(1.6,2.3,b2,ha="center",fontsize=10,weight="bold")
        for xs,L,ww in ((-2.0,sol,w),(0,orta,11),(2.0,sag,w)):
            y=.95
            for t in L:
                tt=_w(t,ww if xs else 14); ax.text(xs,y,tt,ha="center",va="top",fontsize=9); y-=.32*(tt.count("\n")+1)+.25
    return (f,(5.8,4.0))
def cizgi2(x,ys,etik,xl,yl,stil=("-o","-s","-^","-D"),ylim=None,gen=(5.2,3),xt=None,leg="best"):
    def f(ax):
        for y,e,s_ in zip(ys,etik,stil): ax.plot(x,y,s_,label=e)
        ax.set_xticks(xt if xt is not None else x); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.35)
        if ylim: ax.set_ylim(*ylim)
        if len(ys)>1: ax.legend(fontsize=9,loc=leg)
        ax.spines[["top","right"]].set_visible(False)
    return vir((f,gen))
def cubuk2(gruplar,seriler,etik,yl,renk=("#4a90d9","#f39c4a","#6abf69","#b07cc6"),ylim=None,gen=(5.4,3),deger=True,xl=None,leg="best"):
    def f(ax):
        n=len(seriler); bw=.8/n; X=np.arange(len(gruplar))
        for i,(s,e) in enumerate(zip(seriler,etik)):
            xs=X-.4+bw*(i+.5); ax.bar(xs,s,bw,label=e,color=renk[i],ec="#333")
            if deger:
                for a,b in zip(xs,s): ax.text(a,b+(ylim[1] if ylim else max(max(z) for z in seriler))*.015,f"{b:g}",ha="center",va="bottom",fontsize=8.5)
        ax.set_xticks(X); ax.set_xticklabels(gruplar,fontsize=9); ax.set_ylabel(yl)
        if xl: ax.set_xlabel(xl)
        if ylim: ax.set_ylim(*ylim)
        if n>1 or etik[0]: ax.legend(fontsize=9,loc=leg)
        ax.spines[["top","right"]].set_visible(False)
    return vir((f,gen))
BZ={"A":"#ef9a9a","T":"#90caf9","G":"#a5d6a7","C":"#ffe082","-":"#eeeeee"}
def dizi(satirlar,vurgu=(),baslik=""):
    """satirlar: (ad, 'ATGC...'); vurgu: (satır, sütun) kalın kırmızı çerçeve."""
    n=max(len(s) for _,s in satirlar); kb=.27
    W=1.05+n*kb+.1; H=len(satirlar)*.55+(.35 if baslik else .1)
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
        if baslik: ax.text(W/2,H-.17,baslik,ha="center",va="center",fontsize=9.5,weight="bold")
        for r,(ad,s) in enumerate(satirlar):
            y=H-(.35 if baslik else .1)-(r+1)*.55+.12
            ax.text(.98,y+kb/2,ad,ha="right",va="center",fontsize=9,weight="bold")
            for c,b in enumerate(s):
                x=1.05+c*kb; v=(r,c) in vurgu
                ax.add_patch(mp.Rectangle((x,y),kb-.03,kb,fc=BZ.get(b,"#fff"),ec="#c62828" if v else "#555",lw=2.2 if v else .8))
                ax.text(x+kb/2-.015,y+kb/2,b if b!="-" else "",ha="center",va="center",fontsize=9,weight="bold")
    return (f,(min(6,W),H))
def diyalog(liste,w=46,fs=9):
    """liste: (ad, söz). Konuşma balonları."""
    T=[_w(s,w) for _,s in liste]; hs=[t.count("\n")*.19+.42 for t in T]; H=sum(hs)+.12*len(T)+.05; W=5.9
    def f(ax):
        ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off"); y=H-.05
        for (ad,_),t,h in zip(liste,T,hs):
            y-=h; ax.add_patch(mp.Circle((.42,y+h/2),.3,fc="#fff3e0",ec="#e65100",lw=1.2))
            ax.text(.42,y+h/2,ad[:2] if len(ad)>6 else ad,ha="center",va="center",fontsize=8.5,weight="bold")
            ax.add_patch(mp.FancyBboxPatch((.9,y),W-1.0,h,boxstyle="round,pad=0,rounding_size=.1",fc="#f5f5f5",ec="#777",lw=1))
            ax.text(1.0,y+h/2,t,ha="left",va="center",fontsize=fs); y-=.12
    return (f,(W,H))
def dy_tablo(ifade,cevap=None,baslik=("No","İfade","D / Y")):
    sat=[[str(i+1),s,(cevap[i] if cevap else "")] for i,s in enumerate(ifade)]
    return tab(list(baslik),sat,w=[3,52,6])

def petri(kaplar,gen=(5.8,2.6)):
    """kaplar: (etiket, koloni sayısı, alt yazı, renk)."""
    def f(ax):
        n=len(kaplar); ax.set_xlim(0,3*n); ax.set_ylim(-1.25,2.9); ax.set_aspect("equal"); ax.axis("off")
        for i,(et,k,alt,c) in enumerate(kaplar):
            x=1.5+3*i; ax.add_patch(mp.Circle((x,1.2),1.25,fc="#fbf6e3",ec="#555",lw=1.6)); ax.add_patch(mp.Circle((x,1.2),1.12,fc="none",ec="#999",lw=.8))
            rng=np.random.RandomState(7+i*13); m=0
            while m<k:
                a,b=rng.uniform(-1,1,2)
                if a*a+b*b<.8: ax.add_patch(mp.Circle((x+a,1.2+b),.07,fc=c,ec="#555",lw=.5)); m+=1
            ax.text(x,2.68,et,ha="center",fontsize=11,weight="bold"); ax.text(x,-.25,_w(alt,20),ha="center",va="top",fontsize=9)
    return (f,gen)

CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)

# ===================== TEST =====================
# 1
GEM["P01"]=("""Four panels side by side in one row, each showing one adult rabbit in plain side view standing on a flat ground strip, same size and pose in every panel. Above panels 1 and 2 a small pale-blue snowflake-free cool room is suggested only by a light blue background band; above panels 3 and 4 a warm room is suggested by a light orange background band. Panel 1 (cool band): a completely white albino rabbit with clearly pink-red eyes. Panel 2 (cool band): a Himalayan rabbit: white body, but the ears, the nose tip, all four feet and the tail are distinctly dark brown-black, eyes pink-red. Panel 3 (warm band): an albino rabbit identical to panel 1, completely white, pink-red eyes. Panel 4 (warm band): a Himalayan rabbit raised in the warm room: completely white everywhere including ears, nose, feet and tail, pink-red eyes, so it looks almost like the albino rabbit. Make the dark extremities in panel 2 very obvious and the absence of dark fur in panels 1, 3 and 4 equally obvious. No thermometers, no text, no numbers.""",["1 (serin)","2 (serin)","3 (sıcak)","4 (sıcak)"])
q("karsilastirma","görselli","kolay",
"Bir tavşan çiftliğinde bir albino tavşan ve bir Himalaya tavşanı serin bölmede; bunların kardeşleri olan bir albino tavşan ile bir Himalaya tavşanı da sıcak bölmede doğup büyütülüyor. Tavşanların yetişkin hâlleri görseldeki gibidir.\n\n**Fotoğraflardaki tavşanlar karşılaştırıldığında hangi sonuca ulaşılır?**",
["Himalaya tavşanının tüy rengi ortam sıcaklığına göre değişir, albino tavşanınki değişmez.",
 "Albino tavşanın tüy rengi ortam sıcaklığına göre değişir, Himalaya tavşanınki değişmez.",
 "İki tavşan türünün de tüy rengi ortam sıcaklığından etkilenmez.",
 "Sıcak bölmede büyüyen Himalaya tavşanının tüy rengi genleri değişmiştir."],
[None,"Albino tavşanlar 1. ve 3. fotoğrafta, yani hem serin hem sıcak bölmede bembeyazdır; renkleri ortama göre değişmemiştir.",
 "2. ve 4. fotoğraftaki Himalaya tavşanları farklı görünür; sıcaklığın tüy rengine etkisi açıktır.",
 "Sıcaklık genleri değiştirmez, genlerin işleyişini etkiler; bu tavşanın yavruları serin ortamda yine koyu uçlu olur."],
"Albino tavşanlar (1 ve 3) iki bölmede de tamamen beyazdır; bu renk genlerdeki bir değişiklikten (mutasyon) kaynaklanır ve ortama göre değişmez. Himalaya tavşanı serin bölmede (2) kulak, burun, ayak ve kuyruk uçlarında koyu tüy taşırken sıcak bölmede (4) tamamen beyazdır. D seçeneği güçlü bir çeldiricidir; ancak sıcaklık genleri değiştirmez, yalnız onların işleyişini etkiler (modifikasyon).","P01")
# 2
GEM["P02"]=("""Two panels side by side showing the same Himalayan rabbit (white body with dark brown-black ears, nose, feet and tail) lying calmly on a veterinary examination table, side view. Panel 1 (start of the experiment): a small rectangular patch on the middle of the rabbit's back has been shaved so pink skin shows; a light-blue gel ice pack is held on this patch with a soft white elastic bandage wrapped around the body. Panel 2 (several weeks later): the bandage and ice pack are removed; on exactly the same rectangular patch on the back, new fur has grown that is dark brown-black, clearly contrasting with the white fur around it; ears, nose, feet and tail still dark. Same rabbit size, same pose in both panels. No people, no text, no numbers.""",["Başlangıç","Birkaç hafta sonra"])
q("hipotez_sinama","görselli","orta",
"Veteriner hekim Selin Hanım, bir Himalaya tavşanının sırtındaki beyaz tüylü bölgeden küçük bir alanı tıraş ediyor ve tüyler yeniden çıkana kadar bu alana buz kesesi bağlıyor. Deneyin başı ve sonu görseldeki gibidir.\n\n**Selin Hanım'ın bu deneyle sınadığı hipotez aşağıdakilerden hangisi olabilir?**",
["Düşük sıcaklık, tavşanın yeni çıkan tüylerinin koyu renkli olmasına yol açar.",
 "Tıraş edilen bölgede yeniden çıkan tüyler her koşulda koyu renkli olur.",
 "Soğuk, tavşanın tüy rengini belirleyen genleri kalıcı olarak değiştirir.",
 "Tavşanın tüy rengi yaşına bağlıdır; yaşlandıkça tüyleri koyulaşır."],
[None,"Deneyde tıraş edilen alana buz kesesi de bağlanmıştır; bu hipotezi sınamak için buz kesesi bağlanmayan bir tıraş alanı gerekirdi, deneyin odağı soğuktur.",
 "Deney tüy renginin değiştiğini gösterir ama genlerin değiştiğine dair bir veri sunmaz; bu tavşanın yavruları normal desenle doğar.",
 "Görsel birkaç haftalık bir değişimi gösterir; yalnız soğutulan alan koyulaştığı için değişim yaşla açıklanamaz."],
"Deneyde değiştirilen tek koşul, sırttaki küçük alanın buz kesesiyle soğutulmasıdır; ölçülen ise o alanda yeniden çıkan tüylerin rengidir. İkinci fotoğrafta yalnız soğutulan alanda koyu tüy çıkmıştır; bu da düşük sıcaklığın koyu renge yol açtığı hipoteziyle uyumludur. C seçeneği yaygın bir yanılgıdır: sıcaklık genlerin işleyişini etkiler, genleri değiştirmez.","P02")
# 3
CIZ["P03"]=tab(["Saksı","Tohumun alındığı bitki","Yetiştirme sıcaklığı","Toprak ve sulama"],
   [["K","Sıcak seradaki beyaz çiçekli bitki","20 °C","Aynı"],["L","Sıcak seradaki beyaz çiçekli bitki","35 °C","Aynı"],
    ["M","Serin seradaki kırmızı çiçekli bitki","20 °C","Aynı"],["N","Serin seradaki kırmızı çiçekli bitki","35 °C","Aynı"]],w=[6,22,11,10])
q("deney_tasarimi","tablolu","zor",
"Bir çuha çiçeği türü 20 °C'de kırmızı, 35 °C'de beyaz çiçek açabilmektedir. Botanikçi Leyla Hanım, sıcak serada beyaz açan bir bitkinin bu renginin kalıtsal olup olmadığını öğrenmek istiyor ve tablodaki saksıları hazırlıyor.\n\n**Leyla Hanım'ın sorusunu yanıtlamak için hangi iki saksının karşılaştırılması en uygundur?**",
["K ve M","K ve L","L ve N","M ve N"],
[None,"K ile L'de tohum kaynağı aynı, sıcaklık farklıdır; bu çift sıcaklığın etkisini gösterir, beyazlığın kalıtsal olup olmadığını göstermez.",
 "35 °C'de iki bitki de beyaz açabilir; bu sıcaklıkta renk farkı oluşmayacağı için tohum kaynağının etkisi görülemez.",
 "M ile N'de tohumlar aynı bitkiden alınmıştır; bu çift yalnız sıcaklığın etkisini verir."],
"Beyazlığın kalıtsal olup olmadığını anlamak için iki farklı bitkinin tohumları aynı koşullarda yetiştirilmelidir. Tabloda K ve M'de tohumlar farklı bitkilerden alınmış, sıcaklık (20 °C), toprak ve sulama aynı tutulmuştur. K'deki bitki 20 °C'de de beyaz açarsa renk kalıtsal (mutasyon), kırmızı açarsa sıcaklık kaynaklı (modifikasyon) demektir. L-N çifti en güçlü çeldiricidir; 35 °C'de bütün bitkiler beyaz açabileceğinden bu çift ayırt edici değildir.","P03")
# 4
CIZ["P04"]=cizgi2([15,20,25,30,35],[[100,100,100,100,100],[0,0,10,70,100]],["X bitkisinin tohumları","Y bitkisinin tohumları"],"Yetiştirme sıcaklığı (°C)","Beyaz çiçekli bitki oranı (%)",ylim=(-5,115),leg="center left")
q("veri_yorumlama","grafikli","orta",
"Bir tohum firmasının laboratuvarında beyaz çiçek açmış X ve Y bitkilerinin tohumları farklı sıcaklıklarda yetiştiriliyor. Her sıcaklıkta açan çiçeklerden beyaz olanların oranı grafikte gösterilmiştir.\n\n**Grafiğe göre X ve Y bitkilerinin beyaz renkleri için hangisi söylenebilir?**",
["X'in beyazlığı genlerden, Y'ninki ortam sıcaklığından kaynaklanır.",
 "X'in beyazlığı ortam sıcaklığından, Y'ninki genlerden kaynaklanır.",
 "İki bitkinin beyazlığı da genlerdeki bir değişiklikten kaynaklanır.",
 "İki bitkinin beyazlığı da yalnız ortam sıcaklığından kaynaklanır."],
[None,"İlişki ters kurulmuştur: X'in yavruları her sıcaklıkta beyaz açtığı için onun rengi ortama bağlı değildir.",
 "Y'nin yavruları 15-20 °C'de hiç beyaz açmamıştır; bu bitkinin beyazlığı yavrulara her koşulda geçmemiştir.",
 "X'in yavruları serin ortamda da %100 beyaz açmıştır; X'in rengi sıcaklıkla açıklanamaz."],
"Grafikte X'in tohumlarından gelişen bitkilerin tamamı her sıcaklıkta beyaz açmıştır; bu renk ortamdan bağımsızdır ve yavrulara geçmiştir, yani genlerden kaynaklanır. Y'nin tohumlarında beyaz oranı 15-20 °C'de %0 iken 35 °C'de %100'e çıkmıştır; Y'nin beyazlığı sıcaklığın etkisiyle ortaya çıkan bir modifikasyondur. B seçeneği iki eğriyi karıştıran öğrencinin seçeceği çeldiricidir.","P04")
# 5
GEM["P05"]=("""Two panels side by side, each showing one large flowering hydrangea shrub planted in a garden bed, front view, same size and same shape in both panels. Panel 1: the soil of the bed is dark brown and peaty (acidic soil look, with a few pine needles on it); all the round flower heads of the hydrangea are clearly blue. Panel 2: the soil of the bed is pale, light grey-beige and chalky with small white limestone pebbles (lime-rich soil look); all the round flower heads of the hydrangea are clearly pink. Leaves are the same green in both panels. A low wooden garden fence in the background of both panels. No people, no text, no numbers.""",["1. bahçe (asitli toprak)","2. bahçe (kireçli toprak)"])
q("varsayim","görselli","orta",
"Bahçıvan Rıza Usta, aynı ortanca bitkisinden aldığı iki çeliği toprakları farklı iki bahçeye dikiyor. Bir yıl sonra bitkiler görseldeki gibi çiçek açıyor.\n\n**Rıza Usta, 2. bahçedeki ortancadan yeni bir çelik alıp 1. bahçeye dikseydi bu çelikten gelişen bitkinin çiçekleri hangi renkte olurdu?**",
["Mavi; çünkü çiçek rengini bitkinin yetiştiği toprak belirlemektedir.",
 "Pembe; çünkü çelik, alındığı bitkinin çiçek rengini korur.",
 "Pembe; çünkü kireçli toprak çiçek rengi genini kalıcı olarak değiştirmiştir.",
 "Mavi; çünkü asitli toprak bitkide mutasyon oluşturur."],
[None,"Çelikle çoğaltılan bitki ana bitkinin genlerini taşır ama bu ortancada renk genle birlikte toprağa göre ortaya çıkar; 1. bahçenin toprağında pembe kalmaz.",
 "Kireçli toprak genleri değiştirmez; iki bitki aynı bitkiden alındığı hâlde farklı renk açmıştır.",
 "Renk doğru ama gerekçe yanlıştır; toprak DNA'yı değiştirmez, genlerin işleyişini etkiler (modifikasyon)."],
"İki ortanca aynı bitkiden alınan çeliklerden geliştiği için genetik yapıları aynıdır; görseldeki renk farkı yalnız topraktan kaynaklanır. Asitli topraktaki 1. bahçede çiçekler mavi açmıştır; bu nedenle 2. bahçeden alınan çelik de 1. bahçede mavi açar. D seçeneği rengi doğru tahmin etse de farkı mutasyona bağladığı için yanlıştır; bu bir modifikasyondur.","P05")
# 6
CIZ["P06"]=tab(["Canlı ve değişiklik","DNA'da değişiklik var mı?","Değişiklik yavrularda görüldü mü?"],
   [["K: Kulak uçları soğukta koyulaşan tavşan","Yok","Görülmedi"],["L: Güneş yanığından sonra deri kanseri gelişen kişi","Var (deri hücrelerinde)","Görülmedi"],
    ["M: Anne babası normal renkli olan albino kuzu","Var (tüm hücrelerinde)","Görüldü"],["N: Karides yedikçe pembeleşen flamingo","Yok","Görülmedi"]],w=[26,14,14])
q("siniflandirma","tablolu","kolay",
"Bir doğa belgeseli hazırlayan ekip, çekimlerde karşılaştığı dört değişikliği araştırıp tabloya not ediyor.\n\n**Tablodaki bilgilere göre hangi değişiklikler modifikasyondur?**",
["K ve N","K, L ve N","Yalnız M","L ve M"],
[None,"L'de DNA değişmiştir; yavrulara geçmemesi deri hücresinde oluşmasındandır, bu bir vücut hücresi mutasyonudur.",
 "M'de DNA değişmiş ve değişiklik yavrulara geçmiştir; bu bir mutasyondur.",
 "L ve M'nin ikisinde de DNA değişmiştir; ikisi de mutasyondur."],
"Modifikasyonu mutasyondan ayıran temel ölçüt DNA'nın değişip değişmediğidir. Tabloda DNA'sı değişmeyen K (soğukta koyulaşan tavşan kulağı) ve N (besinle pembeleşen flamingo) modifikasyondur. En güçlü çeldirici B'dir: L'deki değişiklik yavruya geçmediği için modifikasyon sanılabilir; oysa DNA değişmiştir ve bu, deri hücresinde oluşan bir mutasyondur.","P06")
# 7
CIZ["P07"]=dizi([("1. kişi","GTGCACCTGACTCCTGAG"),("2. kişi","GTGCACCTGACTCCTGTG"),("3. kişi","GTGCACCTGACTCCTGAG")],baslik="Hemoglobin geninin başlangıç bölümü")
q("karsilastirma","görselli","orta",
"Bir hastanede üç kişinin hemoglobin geni inceleniyor. 2. kişide alyuvarların orak biçimli olduğu bir kansızlık hastalığı var. 3. kişi ise deniz seviyesinde doğup büyümüş bir dağcıdır; 2500 metrede iki ay kamp yaptıktan sonra kanındaki alyuvar sayısı artmıştır.\n\n**Gen dizileri ve bilgiler birlikte değerlendirildiğinde hangisi doğrudur?**",
["2. kişinin farklılığı mutasyon, 3. kişininki modifikasyondur.",
 "2. ve 3. kişinin farklılıkları mutasyondur; ikisinde de kan özellikleri değişmiştir.",
 "2. kişinin farklılığı modifikasyon, 3. kişininki mutasyondur.",
 "İki farklılık da modifikasyondur; dizilerdeki baz sayıları eşittir."],
[None,"3. kişinin dizisi 1. kişininkiyle aynıdır; kan özelliği değişse de DNA değişmemiştir.",
 "İlişki ters kurulmuştur: dizisi değişen 2. kişidir, 3. kişinin dizisi değişmemiştir.",
 "Baz sayısının aynı kalması DNA'nın değişmediğini göstermez; 2. kişide bir baz başka bir bazla yer değiştirmiştir."],
"Diziler baz baz karşılaştırıldığında 2. kişide 17. sıradaki A bazının yerinde T bulunduğu görülür; bu, gende oluşmuş kalıcı bir değişikliktir, yani mutasyondur. 3. kişinin dizisi 1. kişininkiyle birebir aynıdır; yüksek yerde alyuvar sayısının artması çevreye bağlı bir modifikasyondur. D seçeneğini işaretleyen öğrenci baz sayısının aynı kalmasını DNA'nın değişmediği biçiminde yorumlamıştır.","P07")
# 8
q("neden_sonuc","bağlam","kolay",
"Halterci Ozan, üç yıldır düzenli antrenman yaparak kol ve bacak kaslarını belirgin biçimde geliştirmiştir. Ozan, ileride doğacak çocuğunun da kendisi gibi güçlü kaslarla doğacağını düşünüyor.\n\n**Ozan'ın kas gelişimiyle ilgili aşağıdakilerden hangisi doğrudur?**",
["Antrenmanın etkisiyle oluşmuştur; çocuğuna kalıtımla geçmez.",
 "Kas hücrelerinin DNA'sı değiştiği için çocuğuna geçer.",
 "Bir mutasyon olduğu için antrenmanı bıraksa da hiç azalmaz.",
 "Yalnız erkek çocuklarına kalıtımla aktarılır."],
[None,"Antrenman kas hücrelerinin DNA'sını değiştirmez; ayrıca kas hücreleri yavruya aktarılan hücreler değildir.",
 "Kas gelişimi bir modifikasyondur; antrenman bırakılınca kaslar zamanla küçülebilir.",
 "Kazanılmış bir özellik ne erkek ne kız çocuğa kalıtımla geçer."],
"Ozan'ın kasları spor gibi bir çevre etkisiyle gelişmiştir; DNA'sında bir değişiklik olmamıştır, bu nedenle bu bir modifikasyondur. Modifikasyonlar üreme hücrelerine aktarılmadığı için çocuklara geçmez. B seçeneğindeki \"kas hücrelerinin DNA'sı değişti\" düşüncesi, kazanılmış özelliklerin kalıtsal olduğu yanılgısına dayanır.")
# 9
CIZ["P09"]=cizgi2([0,2,4,6,8,10,12,14,16],[[2,4,6,7,8,6,4,3,2]],[""],"Hafta","Ten koyuluk düzeyi (1-10)",ylim=(0,10),gen=(5.4,3))
q("veri_yorumlama","grafikli","kolay",
"Melis, yaz tatilinin ilk 8 haftasını sahilde açık havada geçiriyor; sonraki 8 hafta okulun başlamasıyla neredeyse hiç güneşe çıkmıyor. Doktoru, ten koyuluğundaki değişimi grafikteki gibi kaydediyor.\n\n**Grafikteki değişime göre Melis'in bronzlaşmasıyla ilgili hangisi söylenebilir?**",
["Etken ortadan kalkınca değişiklik zamanla kaybolduğu için bir modifikasyondur.",
 "8. haftadan sonra ten rengi geninde mutasyon oluştuğu için koyuluk azalmıştır.",
 "Ten koyuluğu en yüksek değerine 16. haftada ulaşmıştır.",
 "Değişiklik kalıcı olduğu için Melis'in ileride doğacak çocuklarına geçer."],
[None,"Koyuluğun azalması güneşin kesilmesiyle açıklanır; genlerde bir değişiklik olduğuna dair veri yoktur.",
 "Grafik yanlış okunmuştur; en yüksek değer (8) 8. haftadadır, 16. haftada koyuluk başlangıçtaki 2 düzeyine dönmüştür.",
 "Grafik değişikliğin kalıcı olmadığını, 16. haftada başlangıç düzeyine döndüğünü gösterir."],
"Grafikte ten koyuluğu güneşte kalınan ilk 8 haftada 2'den 8'e çıkmış, güneşe çıkılmayan sonraki haftalarda azalarak 16. haftada yeniden 2'ye inmiştir. Değişikliğin etken ortadan kalkınca geri dönmesi, DNA'nın değişmediğini ve bunun bir modifikasyon olduğunu gösterir. C seçeneği grafiği okurken eksenleri karıştıran öğrencinin seçeceği çeldiricidir.","P09")
# 10
CIZ["P10"]=kartlar([("K","Karides ve kırmızı alglerle beslenen flamingonun tüylerinin pembeleşmesi"),("L","Su düğünçiçeğinin su altındaki yapraklarının ince, su üstündekilerin geniş olması"),
                    ("M","Anne babası normal renkli olan bir koyun sürüsünde albino bir kuzu doğması"),("N","Arı sütüyle beslenen dişi larvanın kraliçe arı olarak gelişmesi")],ncol=2,w=34,kw=2.85)
q("olumsuz_kok","görselli","kolay",
"Fen öğretmeni Kemal Bey, \"Genler aynı, ortam farklı\" başlıklı panoya asmak için dört örnek kartı hazırlıyor. Öğrencilerden birinin, kartlardan birinin bu panoya uymadığını fark etmesi bekleniyor.\n\n**Kemal Bey'in kartlarından hangisi bu panoya <u>asılmamalıdır</u>?**",
["M","K","L","N"],
[None,"Flamingonun pembeliği besinlerdeki renk maddelerinden kaynaklanır; besin değişince renk soluklaşır, bu bir modifikasyondur.",
 "Aynı bitkinin yaprakları aynı genleri taşır; yaprak biçimindeki fark suyun etkisiyle oluşur.",
 "Kraliçe ve işçi arı aynı tür yumurtalardan gelişir; farkı larvanın beslenmesi oluşturur."],
"Panonun başlığı genlerin aynı kalıp ortamın farklılık oluşturduğu örnekleri, yani modifikasyonları istemektedir. K'de besin, L'de su, N'de larvanın beslenmesi görünüşü değiştirmiştir; genler değişmemiştir. M'de ise anne babası normal olan bir kuzu albino doğmuştur; bu, renk maddesi üretimini sağlayan gendeki bir değişiklikten, yani mutasyondan kaynaklanır.","P10")
# 11
GEM["P11"]=("""Two panels side by side, each showing one 14-year-old girl standing in full body front view on a flat ground strip, both wearing plain identical school uniforms (white shirt, navy skirt or trousers). The two girls are identical twins: exactly the same face, same eye colour, same hair colour and hairstyle. Panel 1: the girl is clearly shorter (about one head shorter than panel 2) and slimmer, with light skin tone. Panel 2: the girl is clearly taller and broader-shouldered, with a visibly darker, sun-tanned skin tone on face, arms and hands. A faint horizontal height grid line in the background (no numbers) makes the height difference easy to compare. No text, no numbers.""",["Ela","Ece"])
q("gorus_degerlendirme","görselli","orta",
"Tek yumurta ikizi Ela ile Ece, bebekken farklı ailelerin yanına verilmiş ve farklı şehirlerde büyümüştür. İkizlerin 14 yaşındaki hâllerini gören öğrenciler şu yorumları yapıyor:\nArda: \"İkizlerin genleri aynı olduğu için aralarındaki boy ve ten rengi farkı yaşam koşullarından kaynaklanır.\"\nBora: \"Uzun boylu olan ikizin boyunu belirleyen genlerde mutasyon oluşmuştur.\"\nCansu: \"Ten rengi farkı, Ece'nin daha çok güneş görmesiyle açıklanabilir; bu fark çocuklarına geçmez.\"\n\n**Fotoğraflar dikkate alındığında hangi öğrencilerin yorumu doğrudur?**",
["Arda ve Cansu","Yalnız Arda","Bora ve Cansu","Arda, Bora ve Cansu"],
[None,"Cansu'nun yorumu da doğrudur; güneşle oluşan ten rengi farkı bir modifikasyondur ve kalıtsal değildir.",
 "Tek yumurta ikizlerinin genleri aynıdır; boy farkını açıklamak için mutasyon varsaymaya gerek yoktur.",
 "Bora'nın yorumu yanlıştır; ikizler arasındaki farkı ortam açıklar."],
"Fotoğraflarda yüzleri, göz ve saç renkleri aynı olan ikizlerden Ece daha uzun ve daha esmer görünmektedir. Tek yumurta ikizleri aynı zigottan geliştiği için genleri aynıdır; bu nedenle aradaki farklar beslenme, güneş gibi çevre koşullarından kaynaklanan modifikasyonlardır (Arda ve Cansu doğru). Bora, görünüşteki her farkın gen değişikliği olduğu yanılgısına düşmüştür.","P11")
# 12
q("hipotez_sinama","uzun şıklı","zor",
"Tuba, mutasyon ile modifikasyonu ayırt etmek için şu kuralı kullanıyor: \"Bir değişiklik canlının ömrü boyunca kalıcıysa mutasyondur, geçiciyse modifikasyondur.\"\n\n**Aşağıdaki örneklerden hangisi Tuba'nın kuralının yanlış olduğunu gösterir?**",
["Larvayken arı sütüyle beslenen arının, genleri değişmeden ömür boyu kraliçe olarak kalması",
 "Yazın güneşte koyulaşan tenin kışın güneş görmeyince yeniden açılması",
 "Albino bir tavşanın sıcak ortamda da soğuk ortamda da beyaz kalması",
 "Ortancanın toprağı değiştirildiğinde çiçek renginin de değişmesi"],
[None,"Geçici olan bu değişiklik zaten modifikasyondur; örnek Tuba'nın kuralıyla çelişmez, onu destekler.",
 "Kalıcı olan bu değişiklik zaten mutasyondur; kural bu örnekte doğru sonuç verir.",
 "Ortama göre geri dönebilen bu değişiklik modifikasyondur; kuralla çelişmez."],
"Bir kuralı çürütmek için kuralın yanlış sonuç verdiği bir örnek gerekir. Kraliçe arı larva döneminde arı sütüyle beslenmenin etkisiyle oluşur; genleri işçi arılarınkinden farklı değildir, yani bu bir modifikasyondur. Buna karşın kraliçe olma durumu ömür boyu sürer; kural bu kalıcı değişikliği yanlışlıkla mutasyon sayar. Diğer üç örnekte kural doğru sonuç verdiği için onu çürütmez.")
# 13
CIZ["P13"]=kartlar([("1","Döllenmeyle oluşan zigot bölünerek bebeğin bütün hücrelerini oluşturur."),("2","Bir babanın testislerinde oluşan bir sperm hücresinin DNA'sında değişiklik olur."),
                    ("3","Çocukta, ailede daha önce görülmemiş bir özellik ortaya çıkar."),("4","Baba, korunmasız biçimde yoğun radyasyona maruz kalır."),("5","DNA'sı değişmiş sperm bir yumurtayı döller.")],ncol=3,w=22)
q("surec_siralama","görselli","orta",
"Bir genetik danışmanlık merkezinin broşüründe, bir mutasyonun çocuğa nasıl geçebileceği numaralı kartlarla anlatılmış; ancak kartlar karışık sırada basılmıştır.\n\n**Kartlardaki olayların oluş sırası aşağıdakilerden hangisidir?**",
["4 - 2 - 5 - 1 - 3","2 - 4 - 5 - 1 - 3","4 - 2 - 1 - 5 - 3","4 - 5 - 2 - 1 - 3"],
[None,"Mutasyona yol açan etken (radyasyon) DNA'daki değişiklikten önce gelir; sebep sonuçtan sonra yazılmıştır.",
 "Zigot döllenmeyle oluşur; zigotun bölünmesi döllenmeden önce olamaz.",
 "Döllenmeyi yapacak spermin DNA'sı önce değişmiş olmalıdır; değişiklik döllenmeden sonra yazılmıştır."],
"Önce mutasyona yol açan etken ortaya çıkar (4: radyasyon), ardından üreme hücresinin DNA'sı değişir (2). Değişmiş sperm yumurtayı döller (5), oluşan zigot bölünerek bebeğin bütün hücrelerini oluşturur (1) ve değişiklik çocukta yeni bir özellik olarak görülür (3). Değişikliğin çocuğa geçmesinin nedeni, mutasyonun bir üreme hücresinde oluşmasıdır.","P13")
# 14
GEM["P14"]=("""Two panels side by side showing the same adult Siamese cat sitting in side view: cream-white body with dark brown ears, face mask, tail and paws. Panel 1: the cat's right front leg is in a white plaster cast from the paw up to the elbow; the other three paws are dark brown. Panel 2 (several weeks later): the cast has been removed; on the right front leg the fur that grew under the cast is clearly light cream-white, from paw to elbow, while the other three paws, ears, face mask and tail remain dark brown. Same cat, same pose in both panels, plain background. No people, no text, no numbers.""",["Alçılıyken","Alçı çıkarıldıktan sonra"])
q("neden_sonuc","görselli","zor",
"Siyam kedilerinde koyu tüy rengi, vücudun daha serin kalan uç bölgelerinde ortaya çıkar. Ön bacağı kırılan bir Siyam kedisinin bacağı haftalarca alçıda kalıyor; alçı çıkınca kedinin görünüşü görseldeki gibi oluyor. Kedi kısa süre sonra yavruluyor.\n\n**Bu kedinin yavrularının patileri için hangisi beklenir?**",
["Yavruların dört patisi de normal koşullarda koyu renkli olur.",
 "Yavruların sağ ön patisi açık, diğer patileri koyu renkli olur.",
 "Yavruların dört patisi de açık renkli olur.",
 "Yavruların patilerinde koyu renk hiçbir koşulda görülmez."],
[None,"Alçının altındaki deri ısındığı için tüy açık çıkmıştır; bu çevresel değişiklik yavrulara aktarılmaz.",
 "Annenin tek bacağında oluşan değişiklik, yavruların bütün patilerini etkileyemez; ayrıca kalıtsal da değildir.",
 "Annenin genleri değişmemiştir; yavrular serin uçlarında koyu tüy oluşturabilir."],
"İkinci fotoğrafta alçının altında kalan bacakta açık renkli tüy çıkmış, diğer üç pati koyu kalmıştır; alçı deriyi sıcak tuttuğu için koyu renk ortaya çıkmamıştır. Bu bir modifikasyondur: kedinin DNA'sı ve üreme hücreleri değişmemiştir. Bu nedenle yavrular normal Siyam deseniyle doğar ve dört patileri de koyu olur. B seçeneği kazanılmış bir özelliğin yavruya geçtiği yanılgısını yansıtır.","P14")
# 15
q("karar_tasarim","uzun şıklı","orta",
"Çiftçi Hüseyin Bey, tarlasının kompost yığınına yakın köşesindeki bir domates bitkisinin diğerlerinden çok daha iri meyveler verdiğini görüyor. Gelecek yıl tarlanın tamamında böyle bitkiler yetiştirmek istiyor.\n\n**Hüseyin Bey'in ilk olarak yapması gereken en uygun iş aşağıdakilerden hangisidir?**",
["Bu bitkinin tohumlarını diğer bitkilerin tohumlarıyla aynı toprak, gübre ve sulama koşullarında yetiştirip meyveleri karşılaştırmak",
 "Bu bitkinin tohumlarını hemen bütün tarlaya ekmek; çünkü iri meyve veren her bitkinin tohumları da iri meyve verir",
 "Bitkiyi kompost yığınının yanından alıp tarlanın ortasına dikmek ve meyvelerinin iriliğini tek başına ölçmek",
 "Bütün bitkileri kompost yığınının yanına taşıyarak her yıl iri meyve almayı beklemek"],
[None,"İrilik kompostun sağladığı besinden kaynaklanıyorsa tohumlar normal meyve verir; önce kalıtsal olup olmadığı anlaşılmalıdır.",
 "Tek bitkinin karşılaştırma yapılmadan ölçülmesi, iriliğin genden mi ortamdan mı kaynaklandığını göstermez.",
 "Bütün bitkileri bir köşeye taşımak uygulanabilir değildir ve iriliğin nedenini açıklamaz."],
"Bitki kompost yığınına, yani besince zengin bir ortama yakın olduğundan meyvelerin iriliği bir modifikasyon olabilir. Bunu anlamak için bitkinin tohumları diğerlerininkiyle aynı koşullarda yetiştirilmelidir; yavrular da iri meyve verirse özellik kalıtsaldır. B seçeneği her farklılığın kalıtsal olduğu yanılgısına dayanır ve Hüseyin Bey'i yanlış bir yatırıma götürebilir.")
# 16
CIZ["P16"]=kartlar([("1","Tarif defterinde \"2 yumurta\" silinip \"3 yumurta\" yazılıyor; defter fotokopiyle çoğaltılınca yeni kopyalarda da \"3 yumurta\" yazıyor."),
                    ("2","Aynı tarifle yapılan kek, fırın çok sıcak olduğu gün daha koyu pişiyor; ertesi gün normal fırında yine açık renkli oluyor."),
                    ("3","Tarif defterinin bir kopyası, aşçının kızına hediye ediliyor."),("4","Aşçı, tarifi okurken bir kelimeyi yanlış okuyor ama defterdeki yazıya dokunmuyor.")],ncol=2,w=34,kw=2.85)
q("model_benzetme","görselli","orta",
"Aşçı Nermin Hanım, öğrencilerine genlerin ve çevrenin etkisini anlatmak için tarif defterini DNA'ya, pişen keki canlının görünüşüne benzetiyor ve dört kart hazırlıyor.\n\n**Nermin Hanım'ın kartlarından hangisi modifikasyonu temsil eder?**",
["2","1","3","4"],
[None,"Defterdeki yazının değişmesi ve bu değişikliğin kopyalara geçmesi DNA'daki kalıcı değişikliği, yani mutasyonu temsil eder.",
 "Defterin kopyasının kıza verilmesi, genlerin üreme yoluyla yavruya aktarılmasını temsil eder.",
 "Bu kartta defter de kek de değişmemiştir; görünüşte bir fark oluşmadığı için modifikasyona benzemez."],
"Modelde tarif defteri DNA'yı, kek canlının görünüşünü temsil eder. 2. kartta tarif değişmeden fırın sıcaklığı yani çevre kekin rengini değiştirmiş, ertesi gün koşul düzelince renk normale dönmüştür; bu modifikasyonun karşılığıdır. 1. kartta ise defterin kendisi değişmiş ve değişiklik kopyalara geçmiştir; bu da mutasyona karşılık gelir.","P16")
# 17
CIZ["P17"]=tab(["Kap","Ekilen bakteriler","Sıcaklık","Oluşan kolonilerin rengi"],
   [["1","Kırmızı kolonilerden","25 °C","Kırmızı"],["2","Kırmızı kolonilerden","37 °C","Beyaz"],["3","2. kaptaki beyaz kolonilerden","25 °C","Kırmızı"],
    ["4","UV ışını uygulanmış beyaz bir koloniden","25 °C","Beyaz"]],w=[4,26,9,13])
q("deney_yorumlama","tablolu","zor",
"Mikrobiyoloji laboratuvarında çalışan Nihan Hanım, kırmızı renk maddesi üretebilen bir bakteri türüyle tablodaki ekimleri yapıyor ve iki gün sonra kolonilerin rengini kaydediyor.\n\n**Tablodaki sonuçlara göre aşağıdakilerden hangisi söylenebilir?**",
["2. kaptaki beyazlık modifikasyondur; çünkü bu bakterilerin yavruları 25 °C'de yeniden kırmızı koloni oluşturmuştur.",
 "2. kaptaki beyazlık mutasyondur; çünkü bakteriler 37 °C'de renk maddesi üretme özelliğini kaybetmiştir.",
 "4. kaptaki beyazlık modifikasyondur; çünkü bu kap da kırmızı koloni oluşan 1. kapla aynı sıcaklıktadır.",
 "Yüksek sıcaklık, bakterilerin renk maddesi genini kalıcı olarak değiştirmiştir."],
[None,"2. kaptaki bakterilerin yavruları 25 °C'de kırmızıya dönmüştür; özelliğin kaybolmadığı, yalnız 37 °C'de ortaya çıkmadığı görülür.",
 "4. kaptaki koloni 25 °C'de bile beyaz kalmıştır; aynı sıcaklıkta farklı renk, farkın ortamdan değil genden kaynaklandığını gösterir.",
 "3. kaptaki sonuç bu yargıyla çelişir; gen kalıcı değişseydi 25 °C'de de beyaz koloniler oluşurdu."],
"Bir değişikliğin türünü anlamak için değişikliğe uğrayan canlının yavruları eski koşullara döndürülür. 2. kaptaki beyaz koloniler 25 °C'ye alınınca (3. kap) yeniden kırmızı koloni oluşturmuştur; beyazlık sıcaklıktan kaynaklanan bir modifikasyondur. 4. kaptaki UV uygulanmış koloni ise 25 °C'de de beyaz kalmıştır; bu beyazlık bir mutasyondur. C seçeneği aynı sıcaklığı \"aynı sonuç\" sanan öğrencinin çeldiricisidir.","P17")
# 18
CIZ["P18"]=diyalog([("Emir","Albinizm, deri renk maddesinin üretimiyle ilgili bir gendeki değişiklikten kaynaklanır; bu yüzden anne babadan çocuğa geçebilir."),
                    ("Zehra","Albino bir kişi uzun süre güneşte kalırsa teni yavaş yavaş koyulaşır ve albinizmi geçer."),
                    ("Tolga","Albino bir tavşan sıcak ortamda da soğuk ortamda da beyaz kalır.")])
q("gorus_degerlendirme","görselli","kolay",
"Okulun bilim kulübünde albinizm konusu tartışılıyor. Konuşmanın bir bölümü öğretmen tarafından not edilmiştir.\n\n**Notlardaki konuşmaya göre hangi öğrencilerin söyledikleri bilimsel olarak doğrudur?**",
["Emir ve Tolga","Yalnız Emir","Emir ve Zehra","Zehra ve Tolga"],
[None,"Tolga da haklıdır; albinizm ortama bağlı olmayan bir mutasyondur, tavşan her ortamda beyaz kalır.",
 "Zehra'nın düşüncesi yanlıştır; albino kişide renk maddesini üretecek gen işlemediği için güneş teni koyulaştıramaz.",
 "Zehra albinizmi bronzlaşma gibi bir modifikasyon sanmıştır."],
"Albinizm, renk maddesi üretimini sağlayan bir gendeki değişiklikten, yani mutasyondan kaynaklanır; kalıtsaldır (Emir doğru) ve ortam koşullarıyla değişmez (Tolga doğru). Zehra'nın yorumu, mutasyonla oluşan bir özelliğin çevre etkisiyle geri döneceği yanılgısına dayanır; albino bir kişi güneşte bronzlaşamaz, aksine güneş yanığı riski yüksektir.","P18")
# 19
CIZ["P19"]=agac(["Mutasyonlar DNA'da oluşan değişikliklerdir.",
 "     ?     ",
 "Bronzlaşma DNA'yı değiştirir.",
 "Ortancanın rengi topraktan etkilenmez.",
 "Deri hücresindeki mutasyon yavruya geçmez.",
 "Albinizm bir modifikasyondur.",
 "Mutasyonlar yalnız radyasyonla oluşur."])
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P19",kurgu="KG9",
 k="Dijital oyun hazırlayan Alya, tanılayıcı ağacının ikinci basamağındaki bir kutuyu boş bırakmış. Bilgileri tam olan oyuncunun 2. çıkışta altın yıldız kazanmasını planlıyor.\n\n**Alya'nın planına uyan ifade hangisidir?**",
 s=["Bazı mutasyonlar canlıya yarar sağlayabilir.",
 "Modifikasyonda genlerin yapısı değişir.",
 "Vücut hücresindeki her mutasyon yavruya geçer.",
 "Çuha çiçeğinin sıcaklıkla renk değiştirmesi mutasyondur."],
 cel=[None,
 "Modifikasyonda yalnız genlerin işleyişi değişir; bu yanlış ifade oyuncuyu Y okuyla 3 ve 4. çıkışların koluna götürür.",
 "Yalnız üreme hücrelerindeki mutasyonlar yavruya geçebilir; ifade yanlış olduğundan oyuncu üst kola geçemez.",
 "Çuha çiçeğindeki değişim modifikasyondur; ifade yanlış olduğundan 2. çıkışın yolu kapanır."],
 coz="2. çıkışa ulaşmak için ilk kutuda D, boş kutuda D, ortanca kutusunda Y denmelidir. Mutasyonlar DNA'da oluşur; ortancanın rengi topraktan etkilendiği için üçüncü karar da doğrudur. Boş kutuya doğru bir ifade gelmelidir. Mutasyonların bir bölümü zararlı, bir bölümü yararlı olabilir; doğru olan tek ifade budur.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))
# 20
CIZ["P20"]=cubuk2(["Verimsiz toprak","Orta verimli toprak","Verimli toprak"],[[60,80,95],[120,160,190]],["X çeşidi","Y çeşidi"],"Ortalama bitki boyu (cm)",ylim=(0,215),leg="upper left")
q("veri_yorumlama","grafikli","zor",
"Ziraat mühendisi Deniz Hanım, iki mısır çeşidinin tohumlarını verimlilikleri farklı üç tarlaya ekiyor ve hasat zamanında bitkilerin ortalama boyunu ölçüyor.\n\n**Grafikteki sonuçlardan hangi çıkarım yapılabilir?**",
["Toprak verimliliği boyu artırsa da X çeşidi hiçbir toprakta Y'nin boyuna ulaşamamıştır; boyun değişebileceği aralığı genler sınırlar.",
 "Verimli toprakta yetişen X bitkilerinin tohumları, verimsiz toprağa ekilse de 95 cm boyunda bitkiler verir.",
 "İki çeşit arasındaki boy farkının tek nedeni tarlaların toprak verimliliğidir.",
 "Verimsiz toprak, Y çeşidinde boyu belirleyen genleri değiştirerek bitkileri kısaltmıştır."],
[None,"Verimli toprağın sağladığı ek boy bir modifikasyondur; tohumlara geçmez, yavrular kendi topraklarına göre boylanır.",
 "Aynı toprakta bile Y, X'ten belirgin biçimde uzundur; çeşitler arasındaki farkta genlerin de payı vardır.",
 "Toprak genleri değiştirmez; aynı çeşidin boyu toprağa göre değişse de bu modifikasyondur."],
"Grafikte her iki çeşidin boyu toprak verimliliği arttıkça artmaktadır (X: 60-95 cm, Y: 120-190 cm); bu, çevrenin görünüşü etkilediğini gösterir. Ancak en verimli toprakta bile X'in boyu (95 cm), Y'nin en verimsiz topraktaki boyuna (120 cm) ulaşamamıştır. Modifikasyonla oluşan değişiklik, genlerin izin verdiği sınırlar içinde kalır. B seçeneği, toprağın sağladığı kazancın yavrulara geçeceği yanılgısına dayanır.","P20")
# 21
GEM["P21"]=("""Two panels side by side. Each panel shows one identical small terracotta pot of the same size with the same amount of dark soil and one bean seedling of the same age. Panel 1: the pot stands inside an open dark wooden cupboard (dark interior); the seedling is tall, thin and spindly with small pale yellow-white leaves and a pale stem. Panel 2: the pot stands on a bright windowsill with sunlight; the seedling is shorter, sturdy, with broad bright green leaves and a green stem. Next to each pot stands an identical small watering can, showing both plants are watered the same way. No people, no text, no numbers.""",["Karanlık dolap","Aydınlık pencere önü"])
q("deney_tasarimi","görselli","kolay",
"Öykü, aynı paketten aldığı iki fasulye tohumunu özdeş saksılara ekiyor ve iki hafta boyunca eşit miktarda suluyor. Saksıların durduğu yerler ve iki hafta sonraki fideler görseldeki gibidir.\n\n**Öykü'nün deneyindeki bağımsız değişken hangisidir?**",
["Fidelerin aldığı ışık","Fidelerin yaprak rengi","Fasulyenin çeşidi","Verilen su miktarı"],
[None,"Yaprak rengi deneyin sonunda gözlenen, yani bağımlı değişkendir.",
 "İki tohum aynı paketten alınmıştır; çeşit sabit tutulan kontrol değişkenidir.",
 "İki saksının yanında özdeş sulama kapları vardır ve tohumlar eşit sulanmıştır; su miktarı sabit tutulmuştur."],
"Bağımsız değişken, deneyi yapanın bilerek değiştirdiği koşuldur. Görselde saksılardan biri karanlık dolapta, diğeri aydınlık pencere önündedir; değiştirilen koşul ışıktır. Yaprak ve gövde rengi deneyin sonunda gözlenen bağımlı değişkendir; tohum çeşidi, saksı ve su miktarı ise kontrol değişkenleridir. B seçeneği bağımlı ile bağımsız değişkeni karıştıran öğrencinin çeldiricisidir.","P21")
# 22
q("varsayim","bağlam","kolay",
"Bir hastanede röntgen çeken teknisyenler, çalışırken X ışınlarından korunmak için kurşun önlük giyer. Uzun yıllar önlük giymeden çalışan bir teknisyenin üreme hücrelerinden birinde X ışınlarının etkisiyle bir mutasyon oluştuğunu varsayalım.\n\n**Bu mutasyonla ilgili aşağıdakilerden hangisi gerçekleşebilir?**",
["Mutasyon, bu üreme hücresinden oluşan çocuğa aktarılabilir.",
 "Mutasyon yalnız teknisyenin derisinde görülür, çocuğa geçmez.",
 "Teknisyen X ışınından uzaklaşınca mutasyon kendiliğinden düzelir.",
 "Mutasyon, modifikasyona dönüşerek geçici bir değişiklik olur."],
[None,"Mutasyon deri hücresinde değil, üreme hücresinde oluşmuştur; üreme hücresi çocuğun ilk hücresini oluşturabilir.",
 "Mutasyon DNA'da kalıcı bir değişikliktir; etken ortadan kalkınca geri dönmez.",
 "Mutasyon ile modifikasyon birbirine dönüşmez; DNA değişikliği kalıcıdır."],
"X ışını mutasyona yol açabilen etkenlerdendir. Mutasyon bir üreme hücresinde oluşmuşsa ve bu hücre döllenmeye katılırsa değişiklik zigotla birlikte çocuğun bütün hücrelerine geçer; yani kalıtsal olur. B seçeneği vücut hücresiyle üreme hücresini karıştıran öğrencinin çeldiricisidir; vücut hücresindeki mutasyonlar çocuğa geçmez ama üreme hücresindekiler geçebilir.")
# 23
CIZ["P23"]=venn(["DNA değişir","Üreme hücresinde oluşursa yavruya geçer","Ortam eski hâline gelince kaybolur"],["Görünüşü değiştirebilir","Çevre etkenleri yol açabilir"],
                ["DNA değişmez","Yavrulara aktarılmaz"],"Mutasyon","Modifikasyon")
q("hata_bulma","görselli","kolay",
"Nazlı, mutasyon ile modifikasyonu karşılaştırmak için defterine bir Venn şeması çiziyor. Öğretmeni, şemada bir ifadenin yanlış bölüme yazıldığını söylüyor.\n\n**Nazlı'nın şemasında yanlış bölüme yazılan ifade hangisidir?**",
["Ortam eski hâline gelince kaybolur","Çevre etkenleri yol açabilir","Üreme hücresinde oluşursa yavruya geçer","Görünüşü değiştirebilir"],
[None,"Radyasyon, UV ışını, bazı kimyasallar mutasyona; sıcaklık, ışık, besin modifikasyona yol açabilir; ifade ortak bölüm için doğrudur.",
 "Bu ifade yalnız mutasyona aittir ve doğru yerdedir.",
 "Hem mutasyon (ör. albinizm) hem modifikasyon (ör. bronzlaşma) görünüşü değiştirebilir; ifade ortak bölümde doğru yerdedir."],
"Şemada mutasyon bölümüne \"Ortam eski hâline gelince kaybolur\" yazılmıştır; oysa bu özellik modifikasyona aittir (ör. bronzlaşmanın kışın kaybolması). Mutasyonlar DNA'da kalıcı değişiklik oluşturduğu için ortam değişince kaybolmaz. B seçeneği güçlü çeldiricidir; mutasyonlara da radyasyon, UV ışını gibi çevresel etkenler yol açabildiği için bu ifade ortak bölüme uygundur.","P23")
# 24
GEM["P24"]=("""Two panels side by side, textbook-style cut-away view of honeybee comb cells, each panel showing the development of one female bee from a larva to an adult. Panel 1: top half shows one large, elongated, peanut-shaped queen cell hanging vertically from the comb edge, cut open, containing a white curled larva floating in a thick pool of milky-white royal jelly; bottom half shows the adult that develops: a queen bee with a long, slender abdomen extending well beyond the wings. Panel 2: top half shows one ordinary small hexagonal worker cell in the comb, cut open, containing a white curled larva with a small amount of yellow pollen and amber honey beside it; bottom half shows the adult that develops: a smaller worker bee with a short abdomen and pollen baskets on its hind legs. Adults drawn at correct relative size (queen clearly longer). No text, no numbers, no arrows.""",["1. petek gözü","2. petek gözü"])
q("neden_sonuc","görselli","kolay",
"Arıcı Yusuf Bey, aynı kraliçenin bıraktığı döllenmiş yumurtalardan çıkan iki dişi larvanın gelişimini kesitli bir kovanda izliyor. Larvaların büyüdüğü petek gözleri ve gelişen ergin arılar görseldeki gibidir.\n\n**Larvaların farklı ergin arılara dönüşmesinin nedeni aşağıdakilerden hangisidir?**",
["Larvaların beslenmesinin farklı olması","Larvalardan birinin DNA'sının değişmesi","Larvaların farklı türden arılar olması","Larvalardan birinin erkek olması"],
[None,"Kraliçe ve işçi arının farkı genlerinden değil, larva döneminde aldıkları besinden kaynaklanır.",
 "İki larva aynı kraliçenin yumurtalarından çıkmıştır; aynı türdendir.",
 "Soruda iki larvanın da dişi olduğu belirtilmiştir; kraliçe ve işçi arılar dişidir."],
"Görselde 1. petek gözündeki larva arı sütü içinde, 2. gözdeki larva ise polen ve balla beslenmektedir; birincisinden kraliçe, ikincisinden işçi arı gelişmiştir. İki larva aynı kraliçenin döllenmiş yumurtalarından çıkan dişi larvalardır; aralarındaki fark, larva dönemindeki beslenmenin etkisiyle ortaya çıkan bir modifikasyondur. B seçeneği görünüşteki büyük farkı mutasyona bağlayan yanılgıdır.","P24")
# 25
CIZ["P25"]=dy_tablo(["Mutasyon, bir etken olmadan kendiliğinden de oluşabilir.","Modifikasyonda canlının genetik yapısı değişir.","Deri hücresinde UV ışınıyla oluşan mutasyon çocuklara geçer.",
                     "Çevre koşulları genlerin işleyişini etkileyebilir.","Modifikasyonla oluşan değişiklik, genlerin izin verdiği sınırlar içinde kalır."])
q("dy_dizisi","tablolu","orta",
"Sınav öncesi tekrar yapan Barış, kendini denemek için beş ifadeden oluşan bir doğru-yanlış etkinliği hazırlıyor.\n\n**Etkinlikteki ifadeleri doğru değerlendiren bir öğrencinin D / Y sütununa yukarıdan aşağıya yazacağı sıra hangisidir?**",
["D - Y - Y - D - D","D - Y - D - D - D","Y - Y - Y - D - D","D - D - Y - D - Y"],
[None,"3. ifade yanlıştır; deri hücresi gibi vücut hücrelerindeki mutasyonlar üreme hücrelerine geçmez.",
 "1. ifade doğrudur; mutasyonlar DNA eşlenmesi sırasındaki hatalarla kendiliğinden de oluşabilir.",
 "2. ifade yanlış, 5. ifade doğrudur; modifikasyon genetik yapıyı değiştirmez ve genlerin sınırı içinde kalır."],
"1. ifade doğrudur; mutasyonlar mutajen etken olmadan kendiliğinden de oluşabilir. 2. ifade yanlıştır; modifikasyonda DNA değişmez. 3. ifade yanlıştır; vücut hücresindeki mutasyon çocuklara geçmez. 4. ve 5. ifadeler doğrudur: çevre genlerin işleyişini etkiler ama genlerin belirlediği sınırları aşamaz. Sıra D - Y - Y - D - D olur.","P25")
# 26
GEM["P26"]=("""Two panels side by side. Panel 1: three flamingos standing in a shallow salty lagoon in the wild, bright deep-pink plumage, heads down filtering water; small red shrimps and reddish algae visible in the clear water near their beaks. Panel 2: three flamingos of the same species and same size standing in a zoo enclosure with a concrete pool; their plumage is very pale, almost white with only a faint pink tint; in front of them is a metal feeding trough filled with pale beige grain pellets. Same flamingo pose and size in both panels. No people, no text, no numbers.""",["Doğal yaşam alanı","Hayvanat bahçesi"])
q("karar_tasarim","görselli","orta",
"Bir hayvanat bahçesine getirilen flamingolar birkaç ay sonra soluklaşmaya başlıyor. Bakıcı Şule Hanım, flamingoların doğal yaşam alanındaki ve hayvanat bahçesindeki durumlarını fotoğraflarla karşılaştırıyor.\n\n**Flamingoların yeniden pembeleşmesi için Şule Hanım'ın uygulaması gereken en uygun çözüm hangisidir?**",
["Yemlerine karides ve renk maddesi içeren algler eklemek","Soluk flamingoları pembe flamingolarla çiftleştirip yavrularını beklemek",
 "Flamingoları güneş alan daha sıcak bir bölüme taşımak","Flamingoların renk genlerini düzelten bir tedavi uygulamak"],
[None,"Soluk flamingoların genleri değişmemiştir; sorun beslenmededir ve yavrular da aynı yemle soluk olur.",
 "Fotoğraflarda sıcaklık değil, yem farkı dikkat çekmektedir; sıcaklık rengi belirleyen etken değildir.",
 "Soluklaşma bir mutasyon değildir; genlerde düzeltilecek bir değişiklik yoktur."],
"Fotoğraflar karşılaştırıldığında doğadaki flamingoların karides ve kırmızı alglerin bulunduğu sularda beslendiği, hayvanat bahçesindekilerin ise tahıl yemiyle beslendiği görülür. Flamingoların pembeliği besinlerdeki renk maddelerinden kaynaklanan bir modifikasyondur; yemlerine bu besinler eklenirse yeni çıkan tüyler pembeleşir. B ve D seçenekleri soluklaşmayı genlere bağlayan yanılgıya dayanır.","P26")
# 27
q("olumsuz_kok","bağlam","orta",
"Bir balık çiftliğinde, aynı havuzdaki balıklardan birinin yüzgeçlerinin diğerlerinden farklı olarak kırmızı renkte olduğu görülüyor. Araştırmacılar bu farklılığın mutasyondan kaynaklandığını kanıtlamak için veri topluyor.\n\n**Aşağıdaki verilerden hangisi tek başına bu farklılığın mutasyon olduğunu <u>göstermez</u>?**",
["Kırmızı yüzgeç renginin balığın görünüşünü belirgin biçimde değiştirmesi",
 "Balığın yavrularının, normal balıkların yavrularıyla aynı havuzda büyütüldüğünde de kırmızı yüzgeçli olması",
 "Balığın DNA'sı incelendiğinde yüzgeç rengiyle ilgili bir gende baz değişikliği bulunması",
 "Balığın yavrularının farklı yem ve sıcaklıktaki havuzlarda büyütüldüğünde de kırmızı yüzgeçli olması"],
[None,"Aynı ortamda yetiştirilen yavrularda da görülmesi özelliğin kalıtsal olduğunu, yani mutasyon olduğunu gösterir.",
 "DNA'da bir değişiklik bulunması mutasyonun doğrudan kanıtıdır.",
 "Özelliğin farklı ortamlarda büyüyen yavrularda da görülmesi, çevreden değil kalıtılan bir değişiklikten kaynaklandığını gösterir."],
"Mutasyonu modifikasyondan ayırmak için DNA'nın değişip değişmediğine, değişikliğin normal balıklarla aynı ya da farklı koşullarda yetişen yavrularda görülüp görülmediğine bakılır. Görünüşün değişmesi ise iki değişiklikte de görülebilir; bronzlaşma da albinizm de görünüşü değiştirir. Bu nedenle A tek başına bir kanıt değildir.")
# 28
CIZ["P28"]=cizgi2([0,5,10,15,20],[[1,4,9,15,22]],[""],"UV ışınına maruz kalma süresi (saniye)","Mutant koloni sayısı",ylim=(0,25),gen=(5.2,3))
q("neden_sonuc","grafikli","zor",
"Bir üniversite laboratuvarında eşit sayıda bakteri içeren beş kap, farklı sürelerde UV ışınına tutuluyor. Daha sonra her kapta renk maddesi üretemeyen (mutant) kolonilerin sayısı belirleniyor.\n\n**Grafikte UV ışını uygulanmayan kapta da mutant koloni bulunması en iyi hangi bilgiyle açıklanır?**",
["Mutasyonlar, mutasyona yol açan bir etken olmadan da kendiliğinden oluşabilir.",
 "UV ışını uygulanmayan kaptaki değişiklikler modifikasyondur.",
 "UV ışınının etkisi bakteriler çoğaldıkça diğer kaplara da yayılır.",
 "Bakteriler UV ışınına alışarak renk maddesi üretmeyi bırakmıştır."],
[None,"Mutant koloniler renk maddesini kalıtsal olarak üretemeyen bakterilerden oluşur; bu fark ortamdan kaynaklanmaz.",
 "Kaplar ayrı tutulmuştur; 0 saniyelik kapa UV ulaşmamıştır.",
 "UV uygulanmayan kapta \"alışma\"dan söz edilemez; ayrıca mutasyonlar canlının ihtiyacına göre oluşmaz."],
"Grafikte UV süresi arttıkça mutant koloni sayısı 1'den 22'ye çıkmıştır; UV ışını mutasyon sıklığını artıran bir etkendir. Ancak hiç UV ışını almayan kapta da 1 mutant koloni vardır. Bu durum, mutasyonların DNA eşlenmesi sırasında oluşan hatalarla kendiliğinden de ortaya çıkabileceğini gösterir. D seçeneği, mutasyonları canlının ortama \"alışması\" sanan yaygın bir yanılgıdır.","P28")
# 29
GEM["P29"]=("""One panel: textbook cross-section of a shallow clear pond, side view. A single water crowfoot plant (Ranunculus aquatilis) is rooted in the muddy bottom; one continuous stem rises up to the water surface. Below the water surface, the leaves on this same stem are finely divided into many thin, thread-like, hair-fine segments that spread like feathers. At the water surface, the leaves on the same stem are broad, rounded, lobed and floating flat, and a few small white flowers with yellow centres rise just above the surface. Make it clearly visible that both leaf types grow on the same stem of one plant. A small fish and a few pebbles at the bottom. No text, no numbers, no arrows.""",[])
q("karsilastirma","görselli","kolay",
"Bir doğa yürüyüşünde Kerim, gölette yetişen bir su düğünçiçeğini inceliyor ve bitkinin kesit görünüşünü rehber kitaptan buluyor.\n\n**Kesit görünüşündeki iki yaprak tipiyle ilgili hangisi doğrudur?**",
["İki yaprak tipi aynı genlere sahip hücrelerden oluşur; biçim farkı suyun etkisinden kaynaklanır.",
 "Su altındaki ince yapraklar mutasyon geçirmiş hücrelerden gelişmiştir.",
 "İki yaprak tipi farklı genlere sahip olduğu için farklı biçimdedir.",
 "Bitkinin tohumlarından gelişen bitkilerde yalnız ince yapraklar oluşur."],
[None,"Aynı gövdedeki yapraklar aynı zigottan gelen hücrelerden oluşur; su altındaki yapraklar mutant değildir.",
 "Görselde iki yaprak tipi aynı gövde üzerindedir; bir bitkinin hücrelerindeki genler aynıdır.",
 "Yavru bitkiler de su altında ince, su üstünde geniş yapraklar oluşturur; biçimi ortam belirler."],
"Kesitte aynı gövde üzerinde, su altında ince şeritli, su yüzeyinde ise geniş ve yuvarlak yapraklar bulunmaktadır. Aynı bitkinin hücreleri aynı genleri taşıdığından aradaki fark yaprağın gelişirken su altında ya da üstünde bulunmasından, yani çevreden kaynaklanır; bu bir modifikasyondur. C seçeneği görünüşteki her farkı gen farkı sanan öğrencinin çeldiricisidir.","P29")
# 30
q("hata_bulma","bağlam","zor",
"Ahmet, ablasının yazın bronzlaşan teninin bir mutasyon olduğunu düşünüyor. Gerekçesini şöyle açıklıyor: \"Güneş ışığında UV ışını vardır. UV ışını mutasyona yol açar. Öyleyse güneşte oluşan bronzlaşma bir mutasyondur.\"\n\n**Ahmet'in akıl yürütmesindeki hata aşağıdakilerden hangisidir?**",
["Bir etkenin mutasyona yol açabilmesi, o etkenin oluşturduğu her değişikliğin mutasyon olduğunu göstermez.",
 "UV ışını hiçbir koşulda mutasyona yol açmaz; yalnız X ışını mutasyon oluşturur.",
 "Güneş ışığında UV ışını bulunmaz; bronzlaşmaya görünür ışık yol açar.",
 "Bronzlaşma bir mutasyondur ama yalnız üreme hücrelerinde oluştuğu için görünmez."],
[None,"UV ışını deri hücrelerinde mutasyona yol açabilir (ör. deri kanseri); Ahmet'in ikinci öncülü doğrudur.",
 "Güneş ışığı UV ışını içerir; Ahmet'in ilk öncülü doğrudur.",
 "Bronzlaşma bir mutasyon değildir ve deride açıkça görülür."],
"Ahmet'in iki öncülü de doğrudur: güneş ışığı UV ışını içerir ve UV ışını mutasyona yol açabilir. Hata, sonuç çıkarılırken yapılmıştır: UV ışını deride renk maddesi üretimini artırarak DNA'yı değiştirmeyen bir değişiklik de oluşturabilir. Bronzlaşma güneşten uzak kalınca kaybolduğu için modifikasyondur; aynı etken farklı türde değişikliklere yol açabilir.")
# 31
CIZ["P31"]=petri([("K",60,"Antibiyotiksiz besi ortamı","#e0b04a"),("L",3,"Antibiyotikli besi ortamı","#e0b04a"),("M",55,"L'deki kolonilerden antibiyotikli ortama","#e0b04a")])
q("deney_yorumlama","görselli","orta",
"Tıp öğrencisi Burak, aynı bakteri kültüründen eşit miktarda örneği K ve L kaplarına ekiyor. İki gün sonra L'de üreyen kolonilerden aldığı bakterileri yeniden antibiyotikli bir kaba (M) ekiyor. Kapların son durumu görseldeki gibidir.\n\n**Kaplardaki sonuçlara göre L'de üreyen bakterilerle ilgili hangisi söylenebilir?**",
["Antibiyotiğe direnç sağlayan ve yavrularına geçen bir farklılığa sahiptirler.",
 "Antibiyotikle karşılaşınca direnç kazanmışlardır; bu direnç yavrularına geçmez.",
 "Antibiyotik ortamdan kaldırılırsa dirençlerini hemen kaybederler.",
 "K kabındaki bakterilerin tamamı da antibiyotiğe dirençlidir."],
[None,"M kabında L'den alınan bakterilerin yavruları da antibiyotikli ortamda çoğalmıştır; direnç yavrulara geçmiştir.",
 "Deneyde antibiyotiksiz ortama geri dönüş denenmemiştir; ayrıca direnç kalıtsal bir özelliktir.",
 "K'deki bakteriler antibiyotikle karşılaşmamıştır; aynı kültürden L'ye ekilenlerin çoğu ölmüştür, hepsi dirençli değildir."],
"Görselde K'de çok sayıda, antibiyotikli L'de ise yalnız 3 koloni vardır; bakterilerin çoğu antibiyotikle ölmüş, birkaç bakteri hayatta kalmıştır. L'deki kolonilerden alınan bakteriler M'de antibiyotiğe rağmen yeniden çok sayıda koloni oluşturmuştur; direnç yavrulara geçen kalıtsal bir farklılıktır, yani mutasyonla ortaya çıkmıştır. B seçeneği, direncin antibiyotikle karşılaşınca sonradan kazanıldığı yanılgısına dayanır.","P31")
# 32
CIZ["P32"]=tab(["Kişi","Gözlenen özellik","Vücut hücrelerindeki kromozom sayısı"],
   [["A","Düzenli yüzme antrenmanıyla gelişmiş omuz kasları","46"],["B","Down sendromu","47"],["C","Yaz boyunca tarlada çalışınca koyulaşan ten","46"],["D","Doğuştan albinizm","46"]],w=[5,32,16])
q("veri_yorumlama","tablolu","kolay",
"Bir aile sağlığı merkezinde dört kişinin özellikleri ve kromozom sayıları kayıt altına alınıyor.\n\n**Tablodaki kişilerden hangilerinin özelliği mutasyonla açıklanır?**",
["B ve D","Yalnız B","A ve C","A, B ve D"],
[None,"D'nin kromozom sayısı 46 olsa da albinizm bir gendeki değişiklikten kaynaklanır; mutasyon kromozom sayısı değişmeden de oluşabilir.",
 "A ve C'deki özellikler antrenman ve güneş gibi çevre etkileriyle oluşmuştur; ikisi de modifikasyondur.",
 "A'daki kas gelişimi antrenmanla oluşan bir modifikasyondur."],
"B'de kromozom sayısı 47'dir; Down sendromu kromozom sayısındaki bir değişiklikten kaynaklanan bir mutasyondur. D'deki albinizmde kromozom sayısı normaldir ama renk maddesi üretimiyle ilgili bir gen değişmiştir; bu da bir mutasyondur. A ve C'deki özellikler çevre etkisiyle oluşan modifikasyonlardır. Yalnız B'yi seçen öğrenci, mutasyonun yalnız kromozom sayısını değiştiren bir olay olduğunu sanmıştır.","P32")
# 33
q("gorus_degerlendirme","bağlam","zor",
"Bir münazara kulübünde \"Mutasyonlar canlılar için her zaman zararlıdır.\" önermesi tartışılıyor.\nIrmak: \"Mutasyonların çoğu zararlıdır ama bazıları canlıya yarar sağlayabilir; bakterilerde antibiyotik direnci buna örnektir.\"\nOkan: \"Bir canlı zor koşullarla karşılaştığında, ihtiyaç duyduğu yararlı mutasyonu kendisi oluşturur.\"\nSu: \"Modifikasyonlar, canlının yaşamı boyunca değişen koşullara kısa sürede uyum sağlamasına yardım edebilir.\"\n\n**Hangi öğrencilerin görüşleri bilimsel bilgilerle uyumludur?**",
["Irmak ve Su","Yalnız Irmak","Irmak ve Okan","Okan ve Su"],
[None,"Su'nun görüşü de doğrudur; örneğin bronzlaşma deriyi UV ışınına karşı korur.",
 "Mutasyonlar canlının ihtiyacına göre oluşmaz; rastgele oluşur, Okan'ın görüşü yanlıştır.",
 "Okan'ın görüşü yaygın bir yanılgıdır; canlı istediği mutasyonu oluşturamaz."],
"Mutasyonların çoğu zararlı ya da etkisizdir; ancak bazıları canlıya yarar sağlayabilir, antibiyotiğe direnç kazandıran mutasyonlar bakterinin hayatta kalmasını sağlar (Irmak doğru). Modifikasyonlar da canlının değişen koşullara kısa sürede uyum sağlamasına yardım eder; güneşte bronzlaşan deri UV ışınından daha iyi korunur (Su doğru). Okan'ın görüşü yanlıştır; mutasyonlar canlının ihtiyacına göre değil, rastgele oluşur.")
# 34
GEM["P34"]=("""One panel: close-up side view of an adult farmer's left forearm and hand resting on a wooden fence rail in a sunny field. The skin of the forearm and the back of the hand is clearly sun-tanned medium brown. A wristwatch has just been taken off and is lying on the fence rail next to the hand; where the watch strap used to be, a clearly visible band of much lighter, pale skin encircles the wrist, exactly as wide as the strap. Short-sleeved shirt cuff visible. No text, no numbers on the watch face.""",[])
q("neden_sonuc","görselli","kolay",
"Bütün yaz tarlada çalışan Recep Amca, akşam saatini çıkardığında bileğinde görseldeki gibi bir iz fark ediyor.\n\n**Recep Amca'nın bileğindeki açık renkli izin nedeni aşağıdakilerden hangisidir?**",
["Saatin altındaki deri güneş ışığı almadığı için renk maddesi üretimi artmamıştır.",
 "Saatin altındaki deri hücreleri farklı genler taşıdığı için açık renkte kalmıştır.",
 "Saat, altındaki deri hücrelerinde mutasyon oluşturarak rengi açmıştır.",
 "Güneş ışığı, kolun saat dışındaki bölgelerinde renk genini değiştirmiştir."],
[None,"Bir kişinin deri hücrelerinin hepsi aynı genleri taşır; renk farkı güneş ışığından kaynaklanır.",
 "Saat yalnız ışığı engellemiştir; DNA'da bir değişiklik oluşturmamıştır.",
 "Bronzlaşma genleri değiştirmez; güneş, renk maddesi üretimini artırır."],
"Kolun güneş gören bölgelerinde deri, UV ışınının etkisiyle daha çok renk maddesi üretmiş ve koyulaşmıştır. Saatin altındaki deri ise güneş görmediği için açık renkte kalmıştır. Kolun bütün deri hücreleri aynı genleri taşır; renk farkı ortamın etkisiyle oluşmuş bir modifikasyondur. C ve D seçenekleri bronzlaşmayı gen değişikliği sanan yanılgıya dayanır.","P34")
# 35
CIZ["P35"]=akis(["Güneş yanığı sırasında bir deri hücresinin DNA'sı değişir","Hücre bölünerek kendisi gibi hücreler oluşturur","Deride, değişmiş hücrelerden oluşan bir leke belirir"],w=17)
q("varsayim","görselli","zor",
"Bir dermatoloji kitabında, deri hücresinde oluşan bir mutasyonun etkisi akış şemasıyla anlatılmıştır.\n\n**Akış şemasındaki değişiklik bir deri hücresi yerine bir yumurta hücresinde oluşsaydı ve bu yumurta döllenseydi aşağıdakilerden hangisi beklenirdi?**",
["Değişiklik bebeğin bütün hücrelerinde bulunur ve bebeğin ileride doğacak çocuklarına da geçebilirdi.",
 "Değişiklik yalnız bebeğin derisinde, tek bir lekede görülür ve başka hücrelere geçmezdi.",
 "Değişiklik döllenme sırasında kendiliğinden düzelir ve bebekte hiç görülmezdi.",
 "Değişiklik bebekte modifikasyona dönüşür ve zamanla kaybolurdu."],
[None,"Şemadaki leke, değişikliğin yalnız bir deri hücresinden çoğalanlarla sınırlı kaldığını gösterir; yumurtadaki değişiklik ise zigotun bütün hücrelerine geçer.",
 "Döllenme DNA'daki değişiklikleri düzeltmez; değişmiş DNA zigota aktarılır.",
 "Mutasyon modifikasyona dönüşmez; DNA'daki değişiklik kalıcıdır."],
"Şemada mutasyon tek bir deri hücresinde oluşmuş ve yalnız o hücrenin bölünmesiyle oluşan hücrelerde, deride bir leke olarak görülmüştür; bu değişiklik çocuklara geçmez. Mutasyon yumurta hücresinde oluşsaydı, döllenmeyle oluşan zigot ve onun bölünmesiyle oluşan bütün hücreler değişmiş DNA'yı taşırdı. Bebeğin üreme hücreleri de bu değişikliği taşıyacağından mutasyon sonraki kuşaklara da geçebilirdi.","P35")
# 36
CIZ["P36"]=tab(["Hat","Ata bitkinin yetiştiği tarla","Ata bitkinin verimi (kg/dekar)","Yavruların kurak tarladaki verimi (kg/dekar)"],
   [["K","Kurak tarla","310","305"],["L","Sulanan tarla","330","185"],["M","Kurak tarla","175","180"],["N","Gübrelenmiş kurak tarla","300","190"]],w=[4,16,13,17])
q("karar_tasarim","tablolu","orta",
"Bir tohum firması kurak bölgelerdeki çiftçiler için yeni bir buğday tohumu üretmek istiyor. Firma, dört bitki hattının ata bitkilerinden aldığı tohumları aynı kurak tarlada, aynı bakımla yetiştiriyor. Bu bölgede yetişen sıradan buğdayın verimi yaklaşık 180 kg/dekardır.\n\n**Tablodaki sonuçlara göre firmanın tohum üretimi için seçmesi gereken hat hangisidir?**",
["K","L","M","N"],
[None,"L'nin ata bitkisinin yüksek verimi sulamadan kaynaklanmıştır; yavruları kurakta sıradan buğday kadar verim vermiştir.",
 "M'nin hem atası hem yavruları sıradan buğday düzeyinde verim vermiştir; seçmek için bir üstünlüğü yoktur.",
 "N'nin atasının yüksek verimi gübreden kaynaklanan bir modifikasyondur; yavruları kurakta 190 kg/dekar verim vermiştir."],
"Firmanın aradığı özellik, kurakta yüksek verimin yavrulara geçmesidir. Tabloda yalnız K hattının yavruları kurak tarlada da 305 kg/dekar ile atalarına yakın ve sıradan buğdaydan çok yüksek verim vermiştir; bu özellik kalıtsaldır. L ve N'nin atalarındaki yüksek verim sulama ve gübreleme gibi çevre etkilerinden kaynaklandığı için yavrulara geçmemiştir. L seçeneği, en yüksek ata verimine bakan öğrencinin çeldiricisidir.","P36")
# 37
GEM["P37"]=("""Two panels side by side. Panel 1: a single black pine tree standing alone on a bare, rocky, windswept hilltop by the sea; the tree is short and its trunk and all branches are bent strongly to one side, with branches growing only on the sheltered side, like a flag; a few grass tufts also lean the same way. Panel 2: a sheltered green valley between hills, with a tall, straight black pine tree of the same species growing upright with a symmetrical crown, branches evenly on all sides; a small wooden sign post without any writing stands next to it. Same tree species, same needle colour in both panels. No people, no text, no numbers.""",["Rüzgârlı tepe","Korunaklı vadi"])
q("deney_yorumlama","görselli","kolay",
"Orman mühendisi Fatih Bey, rüzgârlı bir tepede tek başına büyüyen eğri bir çam ağacının tohumlarını toplayıp korunaklı bir vadideki fidanlığa ekiyor. Yıllar sonra iki ağaç görseldeki gibidir.\n\n**Fatih Bey'in gözlemine göre tepedeki ağacın eğik biçimi için hangisi söylenebilir?**",
["Rüzgârın etkisiyle oluşmuş, kalıtsal olmayan bir değişikliktir.",
 "Rüzgâr ağacın genlerini değiştirmiş, eğiklik tohumlara geçmiştir.",
 "Vadideki ağaç bir mutasyon geçirdiği için düz büyümüştür.",
 "Ağaç rüzgâra dayanmak için kendinde yeni bir gen oluşturmuştur."],
[None,"Tohumdan gelişen ağaç vadide düz büyümüştür; eğiklik yavruya geçmemiştir.",
 "Vadideki ağacın düz büyümesi, rüzgârın olmadığı ortamda beklenen normal büyümedir; mutasyon gerekmez.",
 "Canlılar ihtiyaç duydukları için gen oluşturmaz; eğiklik rüzgârın etkisiyle oluşmuştur."],
"Tepedeki ağaç sürekli rüzgâr aldığı için eğik ve tek yöne dallanmış biçimde büyümüştür. Bu ağacın tohumlarından gelişen ağaç korunaklı vadide düz ve simetrik büyümüştür; yani eğiklik yavruya geçmemiştir. Bu, rüzgârın etkisiyle ortaya çıkan bir modifikasyondur. B seçeneği gözlemle çelişir; gen değişseydi vadideki ağaç da eğik büyürdü.","P37")
# 38
q("karsilastirma","uzun şıklı","zor",
"Güneş ışığındaki UV ışınları deride iki farklı değişikliğe yol açabilir: Yazın tenin koyulaşması (bronzlaşma) ve yıllarca korunmadan güneşte kalan bazı kişilerde deri kanseri gelişmesi.\n\n**Bu iki değişikliğin karşılaştırması hangi seçenekte doğru verilmiştir?**",
["İkisinin de nedeni UV ışınıdır; yalnız deri kanserinde DNA değişir ve ikisi de çocuklara aktarılmaz.",
 "İkisinde de DNA değişir; ikisi de deri hücrelerinde oluştuğu için çocuklara aktarılmaz.",
 "Yalnız deri kanserinde DNA değişir ve deri kanseri çocuklara kalıtımla aktarılır.",
 "İkisinin de nedeni UV ışınıdır; ikisi de güneşten uzak durulunca kendiliğinden kaybolur."],
[None,"Bronzlaşmada DNA değişmez; renk maddesi üretimi artar, güneş azalınca ten açılır.",
 "Deri kanseri vücut hücrelerindeki mutasyonlarla oluşur; üreme hücreleri etkilenmediği için kalıtımla aktarılmaz.",
 "Deri kanseri DNA değişikliğinden kaynaklandığı için güneşten uzak durmakla kaybolmaz."],
"Bronzlaşma, UV ışınının renk maddesi üretimini artırmasıyla oluşan ve güneş azalınca kaybolan bir modifikasyondur; DNA değişmez. Deri kanseri ise UV ışınının deri hücrelerinin DNA'sında oluşturduğu mutasyonlardan kaynaklanır. İki değişiklik de vücut (deri) hücrelerinde oluştuğu için çocuklara kalıtımla aktarılmaz. C seçeneği, DNA'sı değişen her değişikliğin kalıtsal olduğu yanılgısını taşır.")
# 39
GEM["P39"]=("""Two panels side by side, each showing one identical rectangular plastic seedling tray seen from slightly above, with a grid of 24 young pea seedlings (4 rows of 6) of the same age and height growing in the same dark soil, inside the same greenhouse with even daylight. Panel 1: all 24 seedlings are normal bright green. Panel 2: 19 seedlings are normal bright green, but 5 seedlings scattered at different positions in the tray are completely white-yellowish (albino seedlings with no green colour), same height as the others. Same light, same watering can beside both trays. No text, no numbers.""",["1. tepsi","2. tepsi"])
q("deney_yorumlama","görselli","zor",
"Bir tarım enstitüsünde araştırmacılar, bir grup bezelye bitkisini çiçeklenme döneminde X ışınına tutuyor; başka bir grubu ise hiç ışınlamıyor. Bu bitkilerin tohumları aynı serada, aynı koşullarda çimlendiriliyor. Işınlanmayan bitkilerin tohumları 1. tepsiye, ışınlananlarınki 2. tepsiye ekilmiştir.\n\n**Tepsilerdeki fidelere göre aşağıdakilerden hangisi söylenebilir?**",
["X ışını, ata bitkilerin üreme hücrelerinde yavrulara geçen değişikliklere yol açmıştır.",
 "2. tepsideki beyaz fideler serada daha az ışık aldıkları için renk değiştirmiştir.",
 "X ışını yalnız ışınlanan bitkiyi etkiler; yavrularda bir etkisi görülmez.",
 "Beyaz fideler birkaç gün güneşte kalırsa yeşil renk kazanır."],
[None,"İki tepsi aynı seradadır ve aynı ışığı almıştır; beyaz fideler tepsi içinde de dağınık durmaktadır.",
 "Yavrularda (2. tepsi) beyaz fideler görülmüştür; ışınlanmayan bitkilerin yavrularında görülmemiştir.",
 "Bu fideler zaten ışık almaktadır; renk eksikliği ışıktan değil, kalıtsal bir değişiklikten kaynaklanır."],
"İki tepsi aynı serada, aynı ışık ve sulamayla yetiştirilmiştir; tek fark ata bitkilerin X ışınına tutulup tutulmamasıdır. Işınlanmayanların yavrularının (1. tepsi) tamamı yeşildir; ışınlananların yavrularından (2. tepsi) beşi beyazdır. Değişiklik yavrularda ortaya çıktığına göre X ışını ata bitkilerin üreme hücrelerinde mutasyona yol açmıştır. B seçeneği, ortam farkı olmayan bir durumda farklılığı ortama bağlayan çeldiricidir.","P39")
# 40
q("siniflandirma","öncüllü","orta",
"Biyoloji öğretmeni Aslı Hanım, tahtaya üç durum yazıyor:\n\nI. Bir ağacın gölgede kalan yapraklarının, güneş alan yapraklarından daha geniş ve ince olması\nII. Bir bebeğin bir elinde doğuştan altı parmak bulunması; aynı özelliğin bebeğin dedesinde de görülmesi\nIII. Dağlık bir bölgeye taşınan bir kişinin kanındaki alyuvar sayısının birkaç hafta içinde artması\n\n**Bu durumlardan hangileri modifikasyona örnektir?**",
ONC,["III'teki artış yüksek yerdeki koşullarla oluşur ve kişi alçak bölgeye dönünce azalır; o da modifikasyondur.",
     "II'deki altı parmaklılık doğuştandır ve dededen aktarılmıştır; kalıtsal bir mutasyondur.",None,"II kalıtsal bir özelliktir; ayrıca I de modifikasyondur."],
"I'de aynı ağacın, yani aynı genlere sahip yaprakları ışık koşuluna göre farklı gelişmiştir; bu bir modifikasyondur. III'te alyuvar sayısındaki artış yükseklikteki koşullara karşı oluşmuştur ve kişi eski bölgesine dönünce zamanla azalır; bu da modifikasyondur. II'deki altı parmaklılık doğuştan olup dededen torununa aktarılmıştır; kalıtsal bir değişiklik, yani mutasyondur.",sira=True,dogru="I ve III")
# 41
CIZ["P41"]=tab(["Grup","Tohumların alındığı bitki","Yetiştirildiği yer","Kırmızı yapraklı bitki oranı"],
   [["1","Dağ yamacındaki kırmızı yapraklı bitki","Ovadaki sera","%0"],["2","Dağ yamacındaki kırmızı yapraklı bitki","Dağ yamacı","%90"],
    ["3","Ovadaki yeşil yapraklı bitki","Dağ yamacı","%88"],["4","Ovadaki yeşil yapraklı bitki","Ovadaki sera","%0"]],w=[5,22,14,12])
q("hipotez_sinama","öncüllü","zor",
"Bir bitki türünün güneşi çok güçlü olan dağ yamaçlarında kırmızı, ovalarda yeşil yapraklı olduğu biliniyor. Araştırmacı Ercan Bey üç hipotez kuruyor ve tablodaki deneyi yapıyor.\n\nI. Yaprakların kırmızı rengi güçlü güneş ışığıyla ilişkilidir.\nII. Kırmızı renk, dağ yamacındaki bitkilerde oluşmuş bir mutasyondan kaynaklanır.\nIII. Kırmızı yapraklı bitkilerin tohumları her ortamda kırmızı yapraklı bitki verir.\n\n**Tablodaki sonuçlar bu hipotezlerden hangilerini destekler?**",
["Yalnız I","I ve II","I ve III","II ve III"],
[None,"Ovadaki yeşil bitkinin tohumları da dağda kırmızı yapraklı olmuştur (3. grup); renk kalıtsal değildir, II desteklenmez.",
 "1. grupta kırmızı bitkinin tohumları ovada hiç kırmızı yapraklı bitki vermemiştir; III çürütülür.",
 "II ve III aynı yanılgıya dayanır; tablo rengin yetiştirilen yere bağlı olduğunu gösterir."],
"Tabloda tohum kaynağı ne olursa olsun dağ yamacında yetişen bitkilerin büyük çoğunluğu kırmızı (%90 ve %88), ovadaki serada yetişenler ise yeşil (%0 kırmızı) yapraklıdır; I desteklenir. Kırmızı bitkinin tohumları ovada yeşil yapraklı olduğundan renk yavrulara geçmemiştir; bu nedenle II ve III desteklenmez. Kırmızı renk, güçlü güneşin etkisiyle ortaya çıkan bir modifikasyondur.","P41",sira=True,dogru="Yalnız I")
# 42
CIZ["P42"]=kartlar([("K","Uzun yüzgeçli balığın yavrularını ve kısa yüzgeçli balıkların yavrularını aynı akvaryumda, aynı yemle büyütüp yüzgeç uzunluklarını karşılaştırmak"),
                    ("L","Uzun yüzgeçli balığı daha büyük bir akvaryuma alıp bir ay sonra yüzgeç uzunluğunu ölçmek"),
                    ("M","Uzun yüzgeçli balığın yavrularını sıcak, kısa yüzgeçlilerin yavrularını soğuk akvaryumda büyütüp karşılaştırmak"),
                    ("N","Yalnız uzun yüzgeçli balığın yavrularını büyütüp yüzgeçlerinin uzunluğunu ölçmek")],ncol=2,w=34,kw=2.85)
q("deney_tasarimi","görselli","zor",
"Akvaryum balığı yetiştiren Tarık Bey, yavru balıklar arasında yüzgeçleri diğerlerinden çok daha uzun olan bir balık fark ediyor. Bu özelliğin kalıtsal olup olmadığını öğrenmek için dört plan hazırlıyor.\n\n**Tarık Bey'in sorusunu yanıtlamaya en uygun plan hangisidir?**",
["K","L","M","N"],
[None,"Bu plan yalnız bir balıkta ortamın etkisini gösterebilir; özelliğin yavrulara geçip geçmediği sınanmaz.",
 "Yavrular farklı sıcaklıklarda büyütüldüğü için yüzgeç farkının kalıtımdan mı sıcaklıktan mı kaynaklandığı ayırt edilemez.",
 "Karşılaştırma grubu olmadığı için yavruların yüzgeçlerinin uzun olup olmadığına karar verilemez."],
"Bir özelliğin kalıtsal olup olmadığını anlamak için farklı ebeveynlerin yavruları aynı koşullarda büyütülüp karşılaştırılmalıdır. K planında uzun yüzgeçli balığın yavruları ile kısa yüzgeçlilerin yavruları aynı akvaryumda, aynı yemle büyütülür; tek fark ebeveyndir. Uzun yüzgeç yavrularda da görülürse özellik kalıtsaldır. M planı yavruları karşılaştırsa da ortamı da değiştirdiği için iki değişkenin etkisini ayıramaz.","P42")
# 43
q("deney_tasarimi","bağlam","orta",
"Rizeli çay üreticisi Havva Hanım, bahçesindeki bir çay fidesinin yapraklarında beyaz çizgiler olduğunu görüyor. Çizgiler topraktaki magnezyum eksikliğinden de bir mutasyondan da kaynaklanabilir. Ziraat mühendisi, bu fideden ve yaprakları yeşil bir fideden birer çelik alarak bir deneme kurmayı öneriyor.\n\n**Çizgilerin nedenini ayırt etmek için çelikler nasıl yetiştirilmelidir?**",
["İki çelik de magnezyumu yeterli, aynı toprakta yetiştirilip yeni çıkan yaprakları karşılaştırılmalıdır.",
 "İki çelik de magnezyumu eksik, aynı toprakta yetiştirilip yeni çıkan yaprakları karşılaştırılmalıdır.",
 "Çizgili fidenin çeliği magnezyumu eksik, yeşil fideninki magnezyumu yeterli toprakta yetiştirilmelidir.",
 "Yalnız çizgili fidenin çeliği yetiştirilip bir ay sonra yapraklarının uzunluğu ölçülmelidir."],
[None,"Magnezyum eksikse yeşil fidenin çeliğinde de çizgi çıkabilir; iki neden birbirinden ayrılamaz.",
 "Hem fidenin kalıtsal yapısı hem toprak değişir; çizginin hangisinden kaynaklandığı anlaşılamaz.",
 "Yaprak uzunluğu çizgilerin nedeni hakkında bilgi vermez; ayrıca karşılaştırılacak bir çelik de yoktur."],
"Çevreden gelebilecek neden magnezyum eksikliğidir; bu neden ortadan kaldırılınca çizgilerin sürüp sürmediğine bakılır. İki çelik de magnezyumu yeterli toprakta büyütülür. Çizgili fidenin çeliği yine çizgili yaprak verirse neden kalıtsaldır, yeşil yaprak verirse çizgiler modifikasyondur. C seçeneğinde iki etken birlikte değiştiği için sonuç yorumlanamaz.",kurgu="KG11")
# 44
CIZ["P44"]=kartlar([("1","Farklı canlının ve normal canlıların yavrularını aynı ortamda yetiştirmek"),("2","Bir canlıda dikkat çeken bir farklılık gözlemlemek"),
                    ("3","Yavruların özelliklerini karşılaştırıp sonuca varmak"),("4","\"Bu farklılık kalıtsaldır.\" diye bir hipotez kurmak"),
                    ("5","Farklı canlıdan ve normal canlılardan yavrular elde etmek")],ncol=3,w=22)
q("surec_siralama","görselli","kolay",
"Bir genetik araştırma grubu, canlılarda gözlenen bir farklılığın mutasyon mu yoksa modifikasyon mu olduğunu belirlemek için izlediği adımları kartlara yazıyor; ancak kartlar karışmıştır.\n\n**Kartlardaki adımların doğru sıralaması aşağıdakilerden hangisidir?**",
["2 - 4 - 5 - 1 - 3","4 - 2 - 5 - 1 - 3","2 - 4 - 1 - 5 - 3","2 - 5 - 4 - 1 - 3"],
[None,"Hipotez, gözlenen bir farklılığa dayanılarak kurulur; gözlem hipotezden önce gelir.",
 "Yavrular elde edilmeden onları yetiştirmek mümkün değildir; 5 numaralı adım 1'den önce gelir.",
 "Yavru elde etmek deneyin bir adımıdır; deney hipotez kurulduktan sonra planlanır."],
"Bilimsel süreç gözlemle başlar (2); ardından gözleme dayalı bir hipotez kurulur (4). Hipotezi sınamak için farklı canlıdan ve normal canlılardan yavrular elde edilir (5), bu yavrular aynı ortamda yetiştirilir (1) ve özellikleri karşılaştırılarak sonuca varılır (3). Aynı ortamda yetiştirme adımı, farkın ortamdan kaynaklanma olasılığını ortadan kaldırdığı için en önemli adımdır.","P44")
# 45
CIZ["P45"]=tab(["Olay","Modeldeki durum"],
   [["1","Uygulamanın ana kodunda bir satır değişiyor; değişen kod, bundan sonraki bütün yeni yüklemelere aktarılıyor."],
    ["2","Tek bir telefondaki uygulama dosyası bozuluyor; bu telefondan başka telefona kopya gönderilmiyor."],
    ["3","Uygulama karanlık odada ekranı kendiliğinden koyulaştırıyor; aydınlıkta eski hâline dönüyor."]],w=[5,60])
q("model_benzetme","tablolu","orta",
"Bilgisayar öğretmeni Sevgi Hanım, bir telefon uygulamasının ana kodunu DNA'ya, uygulamanın telefonlara yüklenen kopyalarını hücrelere benzeterek bir model kuruyor ve üç olayı tabloya yazıyor.\n\n**Tablodaki olaylar sırasıyla hangi değişiklikleri temsil eder?**",
["Üreme hücresinde mutasyon - vücut hücresinde mutasyon - modifikasyon",
 "Vücut hücresinde mutasyon - üreme hücresinde mutasyon - modifikasyon",
 "Üreme hücresinde mutasyon - modifikasyon - vücut hücresinde mutasyon",
 "Modifikasyon - vücut hücresinde mutasyon - üreme hücresinde mutasyon"],
[None,"1. olayda değişiklik bütün yeni kopyalara geçmektedir; bu, yavrulara aktarılan üreme hücresi mutasyonuna karşılık gelir.",
 "2. olayda dosya (kod) değişmiştir; modifikasyonda DNA değişmez, bu olay bir mutasyonu temsil eder.",
 "3. olayda kod değişmeden ortama göre geçici bir değişiklik olmuştur; bu modifikasyondur, üreme hücresi mutasyonu değildir."],
"Modelde kod DNA'yı temsil eder. 1. olayda kod değişmiş ve değişiklik bütün yeni kopyalara aktarılmıştır; bu, yavrulara geçen üreme hücresi mutasyonuna benzer. 2. olayda kod tek bir kopyada değişmiş ama başka kopyalara geçmemiştir; bu, vücut hücresi mutasyonuna karşılık gelir. 3. olayda kod değişmeden ortama göre geçici bir değişiklik olmuştur; bu da modifikasyondur.","P45")
# 46
CIZ["P46"]=tab(["Özellik","Ne zaman ortaya çıktı?","Ailede başka kimde görülüyor?"],
   [["Kırmızı-yeşil renk körlüğü","Doğuştan","Dayısında"],["Kısa ve kalın başparmak","Doğuştan","Annesinde ve teyzesinde"],
    ["Koyu ten rengi","Yaz boyunca açık havada inşaatta çalışınca","Kimsede görülmüyor"],["Ellerinde altı parmak","Doğuştan","Dedesinde"]],w=[22,22,18])
q("olumsuz_kok","tablolu","kolay",
"Bir aile hekimi, 25 yaşındaki Efe'nin bazı özelliklerini ve bu özelliklerin ailede kimlerde görüldüğünü tabloya kaydediyor.\n\n**Tablodaki özelliklerden hangisi Efe'nin çocuklarına kalıtımla <u>geçemez</u>?**",
["Koyu ten rengi","Renk körlüğü","Kısa başparmak","Altı parmaklılık"],
[None,"Doğuştan olan ve ailede başka kişilerde de görülen bu özellik kalıtsaldır.",
 "Doğuştandır ve annesiyle teyzesinde de görülür; kalıtsal bir özelliktir.",
 "Fazla parmak doğuştandır ve dedede de görülmüştür; çalışma ya da güneş etkisiyle oluşmamıştır."],
"Tablodaki renk körlüğü, kısa başparmak ve altı parmaklılık doğuştan olan ve ailede başka kişilerde de görülen özelliklerdir; bunlar genlerden kaynaklanır ve çocuklara geçebilir. Koyu ten rengi ise Efe'nin yaz boyunca güneş altında çalışmasıyla sonradan ortaya çıkmıştır; ailede kimsede görülmez. Bu bir modifikasyondur ve DNA'yı değiştirmediği için çocuklara kalıtımla geçmez.","P46")
# 47
CIZ["P47"]=tab(["Grup","Tohumlar","Yetiştirildiği yer","Fidelerin yaprak rengi"],
   [["1","Işınlanmamış","Güneşli sera","Koyu yeşil"],["2","X ışınıyla ışınlanmış","Gölgeli oda","Soluk sarı"],["3","X ışınıyla ışınlanmış","Gölgeli oda","Soluk sarı"]],w=[5,20,14,16])
q("hata_bulma","tablolu","zor",
"Gizem, proje ödevinde X ışınının bitkilerde mutasyona yol açtığını göstermek istiyor. Fide yetiştirme sonuçlarını tabloya yazıyor ve raporuna \"Fidelerdeki soluk renk, X ışınının oluşturduğu bir mutasyondur.\" sonucunu ekliyor. Öğretmeni bu sonucun bu verilerle çıkarılamayacağını söylüyor.\n\n**Gizem'in sonucunu güvenilir kılmak için deneye hangi grubun eklenmesi gerekir?**",
["X ışınıyla ışınlanmış tohumların güneşli serada yetiştirildiği bir grup",
 "Işınlanmamış tohumların güneşli serada yetiştirildiği ikinci bir grup",
 "Daha uzun süre X ışınıyla ışınlanmış tohumların gölgeli odada yetiştirildiği bir grup",
 "X ışınıyla ışınlanmış tohumların karanlık dolapta yetiştirildiği bir grup"],
[None,"Bu grup 1. grubun tekrarıdır; ışınlanmış tohumların güneşli ortamdaki durumu hakkında bilgi vermez.",
 "Gruplarda hem ışınlama hem ortam değişmeye devam eder; soluk rengin nedeni yine ayırt edilemez.",
 "Karanlıkta yetişen fideler ışık eksikliğinden de soluk olur; bu grup sorunu çözmez, artırır."],
"Tabloda 1. grup ile 2-3. gruplar arasında iki değişken birden farklıdır: tohumların ışınlanması ve yetiştirildiği yer. Gölgede yetişen fideler ışık eksikliğinden de soluk olabileceği için (modifikasyon) soluk rengin X ışınından kaynaklandığı söylenemez. Işınlanmış tohumlar güneşli serada yetiştirilirse ve fideler yine soluk olursa renk farkı ışınlamaya bağlanabilir. C seçeneği ortam sorununu çözmeden ışınlamayı artırdığı için yanlıştır.","P47")
# 48
GEM["P48"]=("""Two panels side by side showing two dandelion plants that were produced by cutting ONE dandelion root lengthwise into two halves. Each plant is drawn as a textbook cross-section with soil cut away so the root is visible. Panel 1 (lowland garden): a large dandelion with long, broad, upright toothed leaves, a tall flower stalk with a yellow flower head, and a moderately long tap root; green meadow ground strip. Panel 2 (high mountain): a very small, compact dandelion with short leaves pressed flat to the ground in a tight rosette, a very short flower stalk with a yellow flower head, and a very long, thick tap root reaching deep into rocky soil; rocky mountain ground strip with a few small stones. The flowers have the same colour in both panels. No people, no text, no numbers.""",["Ova bahçesi","Yüksek dağ"])
q("gorus_degerlendirme","görselli","zor",
"Bir botanikçi, tek bir karahindiba bitkisinin kökünü boyuna ikiye bölüyor; parçalardan birini ova bahçesine, diğerini yüksek bir dağa dikiyor. Bir süre sonra gelişen bitkiler görseldeki gibidir. Öğrenciler şu yorumları yapıyor:\nPelin: \"Dağdaki bitkinin tohumları ovaya ekilirse büyük yapraklı ve uzun saplı bitkiler gelişir.\"\nUmut: \"Dağ koşulları bitkinin genlerini değiştirerek onu küçültmüştür.\"\nSena: \"İki bitkinin genleri aynıdır; görünüş farkı ortam koşullarından kaynaklanır.\"\n\n**Hangi öğrencilerin yorumu doğrudur?**",
["Pelin ve Sena","Yalnız Sena","Umut ve Sena","Pelin ve Umut"],
[None,"Pelin'in yorumu da doğrudur; değişiklik kalıtsal olmadığı için dağdaki bitkinin tohumları ovada normal gelişir.",
 "Umut'un yorumu yanlıştır; iki bitki aynı kökten geldiği hâlde farklı görünmektedir, fark ortamdandır.",
 "Umut yanılmaktadır; Pelin'in yorumu ise Umut'unkiyle çelişir, ikisi birlikte doğru olamaz."],
"İki bitki aynı kökün parçalarından geliştiği için genleri aynıdır. Görselde dağdaki bitki küçük, yere yapışık yapraklı ve kısa saplı; ovadaki bitki ise büyük yapraklı ve uzun saplıdır. Bu fark ortam koşullarından kaynaklanan bir modifikasyondur (Sena doğru) ve yavrulara geçmez; dağdaki bitkinin tohumları ovada normal bitkiler verir (Pelin doğru). Umut, ortamın genleri değiştirdiği yanılgısına düşmüştür.","P48")
# 49
CIZ["P49"]=cubuk2(["K ağacı","L ağacı"],[[30,28],[55,52]],["Güneş alan yapraklar","Gölgede kalan yapraklar"],"Ortalama yaprak alanı (cm²)",ylim=(0,78),gen=(4.8,3),leg="upper center")
q("varsayim","grafikli","orta",
"Bir park bahçeleri teknisyeni, aynı türden K ve L ağaçlarının güneş alan güney yüzündeki ve gölgede kalan kuzey yüzündeki yaprakların alanlarını ölçüyor.\n\n**K ağacının gölgede kalan bir dalından alınan çelik güneşli bir alana dikilseydi, bu çelikten yeni çıkan yaprakların ortalama alanı yaklaşık kaç cm² olurdu?**",
["30","55","85","15"],
[None,"Çelik gölge yaprağının özelliğini taşımaz; yeni yapraklar yeni ortamın etkisiyle gelişir.",
 "Güneş ve gölgenin etkisi toplanmaz; güneşte yetişen yaprak güneş yaprağı gibi gelişir.",
 "Yaprakların yarıya inmesi için bir neden yoktur; grafikte güneş yaprakları yaklaşık 30 cm²'dir."],
"Grafikte aynı ağacın güneş alan yaprakları yaklaşık 30 cm², gölgede kalan yaprakları yaklaşık 55 cm²'dir; aynı genlere sahip yapraklar ışığa göre farklı gelişmiştir. Bu bir modifikasyondur; gölgedeki daldan alınan çelik güneşli bir alana dikilince yeni yaprakları güneş yaprakları gibi, yaklaşık 30 cm² olur. B seçeneği, çeliğin alındığı dalın özelliğini koruyacağı yanılgısına dayanır.","P49")
# 50
CIZ["P50"]=tab(["Tarla bölümü","Bitki sayısı","Ortalama boy (cm)","Ortalama tabla çapı (cm)","Çiçek rengi"],
   [["Sulanan","200","210","30","199 bitki sarı, 1 bitki kırmızı"],["Sulanmayan","200","140","18","Hepsi sarı"],["Sulanan ve gübrelenen","200","240","34","Hepsi sarı"]],w=[12,7,9,10,16])
q("deney_yorumlama","tablolu","kolay",
"Aynı tohum torbasından ekilen ayçiçekleri, tarlanın farklı bakım uygulanan üç bölümünde yetiştiriliyor. Ziraat teknikeri Halil Bey, hasattan önce yaptığı gözlemleri tabloya yazıyor.\n\n**Tablodaki gözlemlerden hangisi bir mutasyon olabileceği için en çok araştırılmaya değerdir?**",
["Sulanan bölümdeki kırmızı çiçekli tek bitki","Sulanmayan bölümdeki bitkilerin kısa kalması",
 "Gübrelenen bölümdeki tablaların daha büyük olması","Sulanan bölümdeki bitkilerin sulanmayanlardan uzun olması"],
[None,"Bu bölümdeki 200 bitkinin hepsi kısadır; fark sulama eksikliğiyle açıklanan bir modifikasyondur.",
 "Gübrelenen bölümdeki bütün bitkilerde görülen bu fark, gübreden kaynaklanan bir modifikasyondur.",
 "Bölümdeki bütün bitkiler uzundur; farkı sulama açıklar."],
"Tabloda boy ve tabla çapındaki farklar, bir bölümdeki bitkilerin hepsinde görülmekte ve bölümlerin bakımıyla açıklanabilmektedir; bunlar modifikasyondur. Sulanan bölümde ise aynı koşullardaki 200 bitkiden yalnız biri kırmızı çiçek açmıştır. Koşullar aynıyken tek bir bitkide görülen farklılık ortamla açıklanamaz; bu nedenle mutasyon olabilir ve tohumları aynı koşullarda yetiştirilerek araştırılmalıdır.","P50")

# ===================== OYSS =====================
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: a bean field in summer seen from the side at eye level. On the left two thirds of the field, rows of bean plants are tall (about waist height), bushy and dark green. On the right third of the field, a large walnut tree stands at the field edge and casts a wide dark shadow over the bean rows there; the bean plants in this shaded area are clearly shorter (about knee height), thinner and paler yellowish-green. The rows continue without a gap so it is clear all plants belong to the same field. No people, no text, no numbers.""",[])
o("deney_tasarimi","orta",
"Çiftçi Nuri Bey'in fasulye tarlasında bazı bitkilerin diğerlerinden kısa ve soluk kaldığını fark eden bir ziraat öğrencisi, tarlanın görünüşünü fotoğraflıyor. Öğrenci, kısa bitkilerin farklılığının nedenini araştırmak istiyor.",
[("Bu farklılık için biri mutasyona, diğeri modifikasyona dayanan iki hipotez yazınız.","Mutasyon hipotezi: Kısa bitkilerde boyla ilgili genlerde değişiklik vardır ve bu özellik yavrularına geçer. Modifikasyon hipotezi: Bitkiler ceviz ağacının gölgesinde kaldığı için az ışık almış, bu yüzden kısa ve soluk kalmıştır.",2,
  "Yalnız birini doğru yazan ya da iki hipotezi de \"bitkiler farklıdır\" gibi neden belirtmeden yazan cevap 1 puan; gölgeyi fotoğraftan fark edip modifikasyon hipotezinde kullanan ama mutasyon hipotezinde kalıtsallığı belirtmeyen cevap da 1 puan."),
 ("Hangi hipotezin doğru olduğunu anlamak için bir deney tasarlayınız; deneyde neleri aynı tutacağınızı belirtiniz.","Gölgedeki kısa bitkilerin ve güneşteki uzun bitkilerin tohumları toplanır; aynı güneşli ortamda, aynı toprak, aynı saksı, aynı sulama ve aynı sürede yetiştirilir. Yavru bitkilerin boyları ve renkleri ölçülüp karşılaştırılır.",3,
  "İki grubun tohumlarını aynı ortamda yetiştirmeyi öneren ama sabit tutulacak koşullardan en az ikisini yazmayan cevap 2 puan; yalnız kısa bitkileri güneşe taşımayı öneren cevap 1 puan."),
 ("Deneyde iki gruptan gelişen yavru bitkilerin boyları birbirine yakın çıkarsa hangi sonuca varırsınız? Gerekçesiyle yazınız.","Kısalık modifikasyondur; aynı koşullarda yetiştirilen yavrularda fark kaybolduğuna göre kısalık kalıtsal değildir, gölgeden kaynaklanmıştır.",2,
  "\"Modifikasyon\" deyip yavrularda farkın kaybolmasını gerekçe olarak göstermeyen cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=cizgi2([0,2,4,6,8,10,12,14],[[4.8,5.2,5.6,5.9,6.0,5.5,5.0,4.8]],[""],"Hafta","Alyuvar sayısı (milyon / mm³)",ylim=(4.5,6.3),gen=(5.4,3))
o("veri_yorumlama","orta",
"Deniz seviyesinde yaşayan dağcı Sinan Bey, 6 hafta boyunca 3500 metre yükseklikteki bir kampta kalıyor, sonra evine dönüyor. Doktoru Sinan Bey'in kanındaki alyuvar sayısını 14 hafta boyunca izleyip grafiğe döküyor.",
[("Grafiğe göre Sinan Bey'in alyuvar sayısı kamptayken ve döndükten sonra nasıl değişmiştir? Değerlerle açıklayınız.","Kampta kaldığı ilk 6-8 haftada alyuvar sayısı yaklaşık 4,8'den 6,0 milyon/mm³'e çıkmış; döndükten sonra azalarak 14. haftada yeniden 4,8'e inmiştir.",2,
  "Artış ve azalışı doğru belirtip grafikten değer okumayan cevap 1 puan."),
 ("Bu değişiklik mutasyon mu, modifikasyon mu? Grafikten bir kanıtla gerekçelendiriniz.","Modifikasyondur; yüksek yerdeki koşullar ortadan kalkınca alyuvar sayısı eski değerine dönmüştür. DNA değişseydi değişiklik kalıcı olurdu.",2,
  "\"Modifikasyon\" deyip gerekçeyi grafikteki geri dönüşe değil yalnız \"çevreden kaynaklanır\" ifadesine dayandıran cevap 1 puan."),
 ("Sinan Bey dağdan döndükten bir yıl sonra bir çocuğu olursa, çocuğun alyuvar sayısı için ne beklenir? Açıklayınız.","Çocuğun alyuvar sayısı, babasının dağda kazandığı artıştan etkilenmez; normal ortamda yaşayan bir çocuğun değerlerinde olur. Modifikasyonlar üreme hücrelerine geçmediği için kalıtsal değildir.",2,
  "Çocuğun normal değerde olacağını söyleyip modifikasyonun kalıtsal olmadığını belirtmeyen cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=kartlar([("1","DNA'nın baz dizisi değişir."),("2","Canlının görünüşünü değiştirebilir."),("3","Etken ortadan kalkınca geri dönebilir."),
                    ("4","Üreme hücresinde oluşursa yavruya geçer."),("5","Sıcaklık, ışık ya da besin gibi koşullar yol açar."),("6","Radyasyon ve bazı kimyasallar yol açabilir.")],ncol=3,w=21)
o("karsilastirma","kolay",
"Fen öğretmeni Hakan Bey, tahtaya bir Venn şeması çiziyor: sol daire \"Yalnız mutasyon\", sağ daire \"Yalnız modifikasyon\", kesişim bölümü \"İkisi de\" başlıklıdır. Öğrencilerden numaralı kartları uygun bölümlere yerleştirmelerini istiyor.",
[("Kartları \"Yalnız mutasyon\", \"İkisi de\" ve \"Yalnız modifikasyon\" bölümlerine ayırınız.","Yalnız mutasyon: 1, 4, 6. İkisi de: 2. Yalnız modifikasyon: 3, 5.",3,
  "Altı karttan beşini doğru bölüme yerleştiren cevap 2 puan; 6. kartı modifikasyona ya da 2. kartı yalnız bir bölüme koyan, toplam dört kartı doğru yerleştiren cevap 1 puan."),
 ("4. kartta \"Üreme hücresinde oluşursa\" ifadesinin neden önemli olduğunu bir örnekle açıklayınız.","Vücut hücresinde oluşan mutasyonlar yavruya geçmez; örneğin UV ışınıyla deri hücresinde oluşan mutasyon çocuklara aktarılmaz. Yalnız üreme hücresindeki mutasyonlar yavruya geçer.",2,
  "Vücut hücresi-üreme hücresi farkını yazıp örnek vermeyen cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=tab(["Grup","Yumurtaların alındığı kelebekler","Tırtılların büyütüldüğü sıcaklık","Ergin kelebeklerin kanat lekeleri"],
   [["1","Yağışlı mevsim kelebekleri (büyük lekeli)","27 °C","Büyük"],["2","Yağışlı mevsim kelebekleri (büyük lekeli)","17 °C","Küçük"],
    ["3","Kurak mevsim kelebekleri (küçük lekeli)","27 °C","Büyük"],["4","Kurak mevsim kelebekleri (küçük lekeli)","17 °C","Küçük"]],w=[5,24,13,13])
o("deney_yorumlama","zor",
"Tropik bir kelebek türünde sıcak ve yağışlı mevsimde kanatlarında büyük göz lekeleri olan, serin ve kurak mevsimde küçük lekeli kelebekler görülüyor. Bir araştırma ekibi bu iki görünüşün nedenini anlamak için tablodaki deneyi yapıyor.",
[("Tablodaki hangi gruplar karşılaştırıldığında leke büyüklüğünün tırtılların büyüdüğü sıcaklığa bağlı olduğu anlaşılır? Gerekçesiyle yazınız.","1 ve 2 (ya da 3 ve 4). Bu gruplarda yumurtalar aynı kelebeklerden alınmış, yalnız sıcaklık değiştirilmiştir; 27 °C'de büyük, 17 °C'de küçük lekeli kelebekler gelişmiştir.",2,
  "Doğru grup çiftini verip yumurta kaynağının aynı olduğunu belirtmeyen cevap 1 puan."),
 ("Kurak mevsim kelebeklerinin küçük lekeleri kalıtsal mıdır? 3. gruptan yararlanarak açıklayınız.","Kalıtsal değildir; küçük lekeli kelebeklerin yumurtalarından gelişen tırtıllar 27 °C'de büyütülünce büyük lekeli kelebekler olmuştur. Leke büyüklüğü bir modifikasyondur.",3,
  "\"Kalıtsal değildir\" deyip 3. gruptaki sonucu kullanmayan cevap 1 puan; 3. grubu kullanıp sonucu \"modifikasyon\" olarak adlandırmayan cevap 2 puan."),
 ("Bu deneyde sabit tutulması gereken iki değişken yazınız.","Tırtılların besini (bitki türü ve miktarı), ışık süresi, nem, kapların büyüklüğü, tırtıl sayısı.",2,
  "Tek bir uygun kontrol değişkeni yazan cevap 1 puan; sıcaklığı sabit tutulacak değişken olarak yazan cevaba puan verilmez.")],"P54")
# O5
CIZ["P55"]=diyalog([("Deniz","Babaannemin deri kanseri olmuştu; deri kanseri kalıtsal bir hastalık, bende de mutlaka olacak."),
                    ("Kerem","Deri kanseri genellikle UV ışınının deri hücrelerinde oluşturduğu mutasyonlarla ortaya çıkar."),
                    ("Elif","Kanser hücrelerinin DNA'sı değiştiği için kanser bir modifikasyondur.")])
o("gorus_degerlendirme","orta",
"Sağlık kulübü toplantısında öğrenciler deri kanseri hakkında konuşuyor. Konuşmanın bir bölümü kulüp defterine not edilmiştir.",
[("Kerem'in söylediği bilimsel olarak doğru mudur? Mutasyonun oluştuğu hücre türünü belirterek açıklayınız.","Doğrudur; deri kanseri çoğunlukla UV ışınının deri hücrelerinin, yani vücut hücrelerinin DNA'sında oluşturduğu mutasyonlarla ortaya çıkar.",2,
  "\"Doğru\" deyip mutasyonun vücut (deri) hücresinde oluştuğunu belirtmeyen cevap 1 puan."),
 ("Deniz'in düşüncesindeki yanlışlığı açıklayınız.","Babaannesinin deri hücrelerinde UV ile oluşan mutasyonlar üreme hücrelerine geçmediği için kalıtsal değildir; Deniz'de kanser \"mutlaka\" olacak diye bir şey yoktur. Güneşten korunmak riski azaltır.",2,
  "Vücut hücresindeki mutasyonun kalıtsal olmadığını belirtmeden yalnız \"mutlaka olmaz\" diyen cevap 1 puan."),
 ("Elif'in cümlesindeki kavram yanlışını düzelterek cümleyi yeniden yazınız.","Kanser hücrelerinin DNA'sı değiştiği için kanser bir mutasyonla ilişkilidir (modifikasyon değildir); modifikasyonda DNA değişmez.",2,
  "Cümlede yalnız \"mutasyon\" sözcüğünü yerine koyup modifikasyonda DNA'nın değişmediğini belirtmeyen cevap 1 puan.")],"P55")
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Bir tarım ilacının mutasyona yol açıp açmadığı merak ediliyor. Laboratuvarda kısa sürede çok sayıda kuşak veren meyve sinekleri, sinek besini, ilaç, kavanozlar ve büyüteç bulunmaktadır. Meyve sineklerinde normal kanatlar düzdür; kıvrık kanatlı sinekler nadiren görülür.",
[("Bu araştırma için sınanabilir bir hipotez yazınız.","Besine ilaç katılan meyve sineklerinin yavrularında kıvrık kanatlı sinek sayısı, ilaç katılmayanların yavrularındakinden fazla olur.",2,
  "İlaç ile kanat değişikliği arasında ilişki kuran ama karşılaştırma ya da yavrulardan söz etmeyen hipotez 1 puan."),
 ("Deneyde kontrol grubunu ve sabit tutulacak üç değişkeni yazınız.","Kontrol grubu: ilaçsız besinle beslenen sinekler. Sabit: başlangıçtaki sinek sayısı, besin türü ve miktarı, kavanoz büyüklüğü, sıcaklık, ışık, süre.",3,
  "Kontrol grubunu doğru belirtip yalnız iki sabit değişken yazan cevap 2 puan; kontrol grubunu belirtmeyip üç sabit değişken yazan cevap 1 puan."),
 ("Kanat biçimindeki bir değişikliğin mutasyon olduğundan emin olmak için yavrularla yapılması gerekeni açıklayınız.","Kıvrık kanatlı sinekler ilaçsız besinle beslenen kavanozlara alınıp çoğaltılmalı; onların yavrularında da kıvrık kanat görülürse değişiklik kalıtsaldır, yani mutasyondur.",2,
  "Yavruların incelenmesi gerektiğini yazıp ilaçsız ortamda yetiştirilmesi gerektiğini belirtmeyen cevap 1 puan.")])
# O7
GEM["P57"]=("""One panel: a hospital X-ray room seen from the side. On the left, a radiology technician stands behind a protective wall with a small window, wearing a heavy lead apron that covers the chest, abdomen and upper legs, and a thyroid collar around the neck. In the centre, a patient lies on the X-ray table; a lead apron is placed over the patient's lower abdomen and pelvis while the X-ray machine head points at the patient's knee. A yellow-black radiation warning symbol (trefoil only, no letters) is on the door on the right. No text, no numbers.""",[])
o("neden_sonuc","kolay",
"Bir hastanenin röntgen odasında çalışan teknisyen, bir hastanın diz röntgenini çekmeye hazırlanıyor. Odadaki düzenleme görseldeki gibidir.",
[("Teknisyenin ve hastanın kurşun önlük kullanmasının nedenini açıklayınız.","X ışınları DNA'da değişikliğe, yani mutasyona yol açabilir; kurşun önlük X ışınlarının vücuda ulaşmasını engelleyerek mutasyon riskini azaltır.",2,
  "\"Zararlı ışınlardan korur\" deyip X ışınının mutasyona yol açabildiğini belirtmeyen cevap 1 puan."),
 ("Hastanın dizi çekilirken önlüğün özellikle karın ve kalça bölgesine konmasının nedeni ne olabilir? Açıklayınız.","Üreme organları bu bölgededir; üreme hücrelerinde oluşacak bir mutasyon çocuklara geçebileceği için bu bölge özellikle korunur.",3,
  "Üreme organlarının korunduğunu yazıp mutasyonun çocuklara geçebileceğini belirtmeyen cevap 2 puan; yalnız \"önemli organlar orada\" diyen cevap 1 puan."),
 ("X ışını dışında mutasyona yol açabilecek iki etken yazınız.","UV ışını, radyoaktif maddelerden yayılan ışınlar, sigara dumanındaki bazı kimyasallar, bazı tarım ilaçları.",2,
  "Tek bir doğru etken yazan cevap 1 puan; sıcaklık, ışık, beslenme gibi modifikasyon etkenlerini yazan cevaba bu etkenler için puan verilmez.")],"P57")
# O8
CIZ["P58"]=tab(["Fotokopi modeli","Temsil ettiği yapı ya da olay"],
   [["Asıl belge","DNA"],["Asıl belgede bir kelimenin değiştirilmesi; sonraki bütün fotokopilerde aynı kelimenin görünmesi","(1)"],
    ["Asıl belge aynıyken fotokopilerin, makinenin toner ayarına göre açık ya da koyu çıkması","(2)"],["Bir fotokopinin üzerine kahve dökülmesi; asıl belgenin temiz kalması","(3)"]],w=[44,20])
o("model_benzetme","orta",
"Bir öğrenci, mutasyon ve modifikasyonu açıklamak için fotokopi makinesini model olarak kullanıyor ve modeldeki durumları tabloya yazıyor. Tablodaki (1), (2) ve (3) numaralı yerler doldurulacaktır.",
[("(1) ve (2) numaralı yerlere yazılması gereken olayları gerekçesiyle belirtiniz.","(1) Mutasyon: asıl belge (DNA) değişmiş ve değişiklik kopyalara aktarılmıştır. (2) Modifikasyon: asıl belge (DNA) değişmeden ortam (toner ayarı) görünüşü değiştirmiştir.",3,
  "İki eşleştirmeyi doğru yapıp gerekçe yazmayan cevap 2 puan; yalnız birini doğru yapıp gerekçelendiren cevap 1 puan."),
 ("(3) numaralı durumun vücut hücresinde oluşan mutasyona neden benzetilebileceğini açıklayınız.","Değişiklik yalnız bir kopyada (bir hücrede) olmuş, asıl belge ve diğer kopyalar etkilenmemiştir; vücut hücresindeki mutasyon da yalnız o hücreyi ve ondan bölünen hücreleri etkiler, yavrulara geçmez.",2,
  "Değişikliğin yalnız bir kopyada kaldığını belirtip yavrulara geçmemeyle ilişkilendirmeyen cevap 1 puan."),
 ("Bu modelin mutasyonu açıklamada eksik kaldığı bir yönü yazınız.","Fotokopide değişikliği bilerek bir kişi yapar; mutasyonlar ise rastgele oluşur. Ayrıca fotokopi makinesi canlı değildir, kopyalar kendi kendine çoğalmaz.",2,
  "Model ile gerçek arasında bir fark yazan ama farkı mutasyonla ilişkilendirmeyen cevap 1 puan.")],"P58")
# O9
CIZ["P59"]=akis(["Annenin bir yumurta ana hücresinde DNA değişir","Değişmiş DNA'yı taşıyan yumurta oluşur","Yumurta döllenir ve zigot oluşur","Zigot bölünerek bebeğin bütün hücrelerini oluşturur","Bebekte ailede görülmemiş bir özellik ortaya çıkar"],w=44)
o("surec_siralama","orta",
"Bir genetik danışman, ailede daha önce görülmemiş bir özelliğin bebekte nasıl ortaya çıkabileceğini akış şemasıyla anlatıyor.",
[("Şemadaki değişiklik mutasyon mudur, modifikasyon mudur? Şemadan bir bilgiyle gerekçelendiriniz.","Mutasyondur; çünkü şemanın ilk adımında DNA değişmiş ve bu değişiklik yumurta yoluyla bebeğe aktarılmıştır.",2,
  "\"Mutasyon\" deyip şemadan DNA değişikliğini ya da aktarımı gerekçe olarak göstermeyen cevap 1 puan."),
 ("İlk adımdaki değişiklik annenin bir deri hücresinde oluşsaydı şemadaki hangi adımların gerçekleşmeyeceğini nedeniyle yazınız.","2-5. adımlar gerçekleşmezdi; deri hücresi yumurta oluşturmaz, bu yüzden değişiklik zigota ve bebeğe aktarılmaz.",3,
  "Değişikliğin bebeğe geçmeyeceğini yazıp hangi adımların gerçekleşmeyeceğini belirtmeyen cevap 2 puan; yalnız \"bebekte görülmez\" diyen cevap 1 puan."),
 ("Bu bebek büyüyüp çocuk sahibi olduğunda özellik onun çocuklarına geçebilir mi? Açıklayınız.","Geçebilir; değişiklik zigotta bulunduğu için bebeğin üreme hücreleri dahil bütün hücrelerinde vardır.",2,
  "\"Geçebilir\" deyip üreme hücrelerinin de değişmiş DNA'yı taşıdığını belirtmeyen cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=cubuk2(["0","1","2","3","4","5"],[[0,0,5,20,70,100]],[""],"Kraliçe arı olarak gelişen larva (%)",ylim=(0,112),xl="İlk 3 günden sonra arı sütü verilen ek gün sayısı",gen=(5.6,3))
o("veri_yorumlama","zor",
"Arı yetiştiricileri kovanlarda dişi larvaların hepsine ilk 3 gün arı sütü verildiğini biliyor. Bir araştırma ekibi, bu 3 günden sonra larvalara kaç gün daha arı sütü verildiğini değiştirerek her grupta kraliçe olarak gelişen larvaların yüzdesini belirliyor (temsilî veriler). Gruplardaki larvalar aynı kraliçenin yumurtalarından çıkmıştır.",
[("Grafiğe göre larvaya verilen arı sütü süresi ile kraliçe olarak gelişme arasında nasıl bir ilişki vardır? Değerlerle açıklayınız.","Arı sütü verilen gün sayısı arttıkça kraliçe olarak gelişen larvaların oranı artmıştır; 0-1 gün verildiğinde %0, 3 gün verildiğinde %20, 5 gün verildiğinde %100 larva kraliçe olmuştur.",2,
  "İlişkiyi doğru yazıp grafikten en az iki değer kullanmayan cevap 1 puan."),
 ("Kraliçe arı ile işçi arı arasındaki fark mutasyon mudur, modifikasyon mudur? Deneyden bir kanıtla açıklayınız.","Modifikasyondur; larvalar aynı kraliçenin yumurtalarından çıkmıştır, yalnız beslenme süresi değiştirilerek kraliçe ya da işçi olmaları değişmiştir.",3,
  "\"Modifikasyon\" deyip larvaların aynı kraliçeden geldiğini ya da yalnız beslenmenin değiştiğini kanıt olarak göstermeyen cevap 1 puan; iki kanıttan yalnız birini kullanan cevap 2 puan."),
 ("Bir kraliçe arının \"kraliçe olma\" özelliği yumurtalarından çıkan larvalara geçer mi? Gerekçesiyle yazınız.","Geçmez; kraliçe olma beslenmeyle oluşan bir modifikasyondur, DNA'yı değiştirmez. Larvalar kendi beslenmelerine göre kraliçe ya da işçi olur.",2,
  "\"Geçmez\" deyip modifikasyonun kalıtsal olmadığını belirtmeyen cevap 1 puan.")],"P60")
# O11
CIZ["P61"]=tab(["Çiftlik","İnek ırkı","Yem","Günlük ortalama süt (L)"],
   [["1","Yerli ırk","Kaba yem (saman)","6"],["2","Yerli ırk","Dengeli yem (saman + tahıl + yeşil ot)","10"],
    ["3","Kültür ırkı","Kaba yem (saman)","14"],["4","Kültür ırkı","Dengeli yem (saman + tahıl + yeşil ot)","28"]],w=[7,11,24,12])
o("karar_tasarim","orta",
"Bir köy kooperatifi süt verimini artırmak istiyor. Kooperatif başkanı, bölgedeki dört çiftlikten topladığı bilgileri tabloya yazıyor.",
[("Tablodaki hangi iki çiftliğin karşılaştırılması yemin süt verimine etkisini gösterir? Gerekçesiyle yazınız.","1 ve 2 (ya da 3 ve 4); bu çiftliklerde inek ırkı aynı, yalnız yem farklıdır.",2,
  "Doğru çifti verip ırkın aynı olduğunu belirtmeyen cevap 1 puan."),
 ("Yerli ırk ineklere en iyi yem verildiğinde bile süt veriminin kaba yemle beslenen kültür ırkına ulaşamamasının nedenini açıklayınız.","Süt verimi ırkın genleriyle sınırlıdır; yem (çevre) verimi artırabilir ama genlerin izin verdiği sınırın ötesine taşıyamaz.",2,
  "Genlerin etkisinden söz edip modifikasyonun sınırlı olduğunu belirtmeyen cevap 1 puan."),
 ("Kooperatif yalnız yerli ırk inekler besliyor ve kısa sürede verimi artırmak istiyor. Tabloya dayanarak bir öneri yazınız ve bu önerinin yavru buzağıların verimini değiştirip değiştirmeyeceğini açıklayınız.","Yerli ırk ineklere dengeli yem verilmesi önerilir; verim 6 L'den 10 L'ye çıkabilir. Bu artış yemden kaynaklanan bir modifikasyon olduğu için buzağılara kalıtımla geçmez; buzağılar da iyi beslenirse yüksek verim verir.",3,
  "Doğru öneriyi yazıp artışın kalıtsal olmadığını belirtmeyen cevap 2 puan; yalnız \"daha çok yem verilmeli\" diyen cevap 1 puan.")],"P61")
# O12
CIZ["P62"]=kartlar([("1","Mutasyon, DNA'da oluşan kalıcı bir değişikliktir."),("2","Güneşte bronzlaşma kalıtsal olduğu için bir mutasyondur."),
                    ("3","Modifikasyonla oluşan değişiklikler genlerin izin verdiği sınırlar içinde kalır."),("4","Mutasyonlar yalnız radyasyon gibi dış etkenlerle oluşur; kendiliğinden oluşmaz.")],ncol=2,w=32,kw=2.85)
o("hata_bulma","orta",
"Meltem, konu tekrarı için mutasyon ve modifikasyonla ilgili dört cümleyi kartlara yazıyor. Öğretmeni kartlardan ikisinde bilimsel hata bulunduğunu söylüyor.",
[("Hatalı olan kartları belirleyiniz.","2 ve 4 numaralı kartlar.",2,
  "Hatalı kartlardan yalnız birini doğru belirleyen cevap 1 puan; doğru kartlardan birini hatalı sayan cevaptan 1 puan düşülür."),
 ("Hatalı kartların her birini doğru biçimde yeniden yazınız.","2: Güneşte bronzlaşma DNA'yı değiştirmez ve kalıtsal değildir; bu bir modifikasyondur. 4: Mutasyonlar radyasyon, UV ışını, bazı kimyasallar gibi etkenlerle oluşabildiği gibi DNA eşlenmesindeki hatalarla kendiliğinden de oluşabilir.",3,
  "İki kartı da düzeltip yalnız birinde gerekçe veren cevap 2 puan; yalnız bir kartı doğru düzelten cevap 1 puan."),
 ("3 numaralı karttaki bilgiyi destekleyen bir örnek yazınız.","Yerli ırk bir inek en iyi yemle beslense de kültür ırkı kadar süt veremez; kısa boylu bir bitki çeşidi en verimli toprakta da uzun çeşidin boyuna ulaşamaz.",2,
  "Örnek yerine yalnız kartı açıklayan cevap 1 puan.")],"P62")
# O13 — çözüm tasarlatan
GEM["P63"]=("""One panel: a busy sunny public beach at midday in summer, side view. On the left, a lifeguard tower with a red-and-white flag. In the centre, a family: a father with clearly sunburned red shoulders sleeping on a towel without a hat or shirt; two children playing in the sand without hats or shirts. On the right, a woman sitting under a striped beach umbrella wearing a wide-brimmed hat and sunglasses. A strong round sun high in the sky. An empty notice board on a post near the tower with a blank white panel (no writing). No text, no numbers.""",[])
o("cozum_tasarimi","zor",
"Bir belediyenin sağlık birimi, yazın plajlarda güneş yanığı ve ileride deri kanseri riskini azaltmak için bir çalışma başlatıyor. Birim çalışanları plajda gördükleri durumu fotoğraflıyor; plaj girişindeki pano boştur.",
[("Fotoğraftaki kişilerden hangilerinin deri kanseri açısından risk altında olduğunu belirtiniz ve bunun nedenini mutasyon kavramıyla açıklayınız.","Şapkasız, tişörtsüz uyuyan ve omuzları yanmış baba ile şapkasız oynayan çocuklar risk altındadır. Güneşteki UV ışını deri hücrelerinin DNA'sında mutasyona yol açabilir; bu mutasyonlar birikince deri kanseri gelişebilir.",3,
  "Risk altındaki kişileri doğru belirleyip UV-mutasyon ilişkisini kurmayan cevap 1 puan; ilişkiyi kurup kişilerden yalnız birini belirten cevap 2 puan."),
 ("Plaj girişindeki boş panoya asılmak üzere UV ışınlarının zararını azaltacak üç önlem yazınız.","Öğle saatlerinde (11.00-16.00) güneşe çıkmamak; şapka, gölgelik ve güneş gözlüğü kullanmak; uygun koruma faktörlü güneş kremini sık sık sürmek; açık havada vücudu örten giysiler giymek.",2,
  "Yalnız iki uygun önlem yazan cevap 1 puan."),
 ("Bir vatandaş \"Ben her yaz bronzlaşırım, kışın geçer; demek ki güneş bana kalıcı bir şey yapmaz.\" diyor. Bu düşünceyi değerlendiriniz.","Bronzlaşma bir modifikasyondur ve kışın kaybolur; ancak aynı UV ışını deri hücrelerinde kalıcı mutasyonlar da oluşturabilir. Bronzluğun geçmesi DNA'daki hasarın da geçtiği anlamına gelmez.",2,
  "Bronzlaşmanın modifikasyon olduğunu belirtip UV'nin kalıcı mutasyon riskinden söz etmeyen cevap 1 puan.")],"P63")
# O14
CIZ["P64"]=tab(["Grup","Su pirelerinin kaynağı","Yaşadığı su","Ortalama başlık uzunluğu (mm)"],
   [["1","Tek bir dişinin yavruları","Temiz su","0,2"],["2","Aynı dişinin yavruları","Yırtıcı kokulu su","0,9"],["3","2. gruptakilerin torunları","Temiz su","0,2"],["4","1. gruptakilerin torunları","Yırtıcı kokulu su","0,9"]],w=[6,18,14,14])
o("hipotez_sinama","zor",
"Göllerde yaşayan bazı su piresi türlerinde başın üstünde sivri bir başlık uzayabilir; uzun başlık, su piresinin böcek larvalarınca yutulmasını zorlaştırır. Araştırmacı Elvan Hanım, eşeysiz üreyen tek bir dişi su piresinin soyunu, içinde larva beklemiş (yırtıcı kokulu) suda ve temiz suda yetiştiriyor. Ölçümleri tablodadır.",
[("\"Uzun başlık, su pirelerinde kalıtsal bir değişiklik sonucu oluşmuştur.\" hipotezinin desteklenip desteklenmediğini, karşılaştırdığınız grupları belirterek açıklayınız.","Desteklenmez; uzun başlıklı 2. grubun torunları (3. grup) temiz suda 0,2 mm başlıklı, yani 1. gruptakiler gibi gelişmiştir. Uzun başlık sonraki kuşaklara kalıtılmamıştır. (1 ve 2. grupları karşılaştıran yanıt da doğrudur: aynı dişinin eşeysiz oluşan yavruları aynı genleri taşır, fark yaşadıkları sudan kaynaklanır.)",3,
  "2 ve 3. grupları karşılaştırıp özelliğin kalıtılmadığını yazmayan cevap 2 puan; grup belirtmeden \"desteklenmez\" diyen cevap 1 puan."),
 ("Araştırmacının deneye 4. grubu eklemesinin hangi bilgiyi sağladığını yazınız.","Kısa başlıklı bireylerin torunlarının da yırtıcı kokulu suda uzun başlık geliştirebildiğini gösterir; başlık uzunluğunu belirleyen kalıtsal bir fark değil, ortamdır.",2,
  "4. grubun başlığının uzadığını yazıp bunu ortamın etkisiyle ilişkilendirmeyen cevap 1 puan."),
 ("Uzun başlıklı su pireleri daha az yavru verir. Başlığın yalnız yırtıcı kokulu suda uzamasının su pirelerine sağladığı yararı açıklayınız.","Yırtıcı varken uzun başlık yutulmayı zorlaştırıp hayatta kalmayı artırır; yırtıcı yokken başlık kısa kaldığı için daha çok yavru verilebilir.",2,
  "Yalnız yırtıcıdan korunmayı ya da yalnız yavru sayısını açıklayan cevap 1 puan.")],"P64")
# O15 — deney tasarlatan
GEM["P65"]=("""One panel: laboratory materials laid out neatly on a white table, seen from slightly above. From left to right: six identical small empty plastic plant pots in a row; one pot-grown pink hydrangea mother plant with several stems; a pair of garden pruning shears; a bag of neutral potting soil; a small bottle of plain white vinegar; a small sack of garden lime (white powder); a roll of pH indicator paper strips; a watering can. Nothing else on the table. No people, no text, no numbers, no labels readable.""",[])
o("deney_tasarimi","orta",
"Bir lisenin bahçe kulübü, ortanca çiçeklerinin renginin topraktan etkilenip etkilenmediğini araştırmak istiyor. Kulübün kullanabileceği malzemeler görseldeki gibidir; sirke toprağı asitli, bahçe kireci kireçli yapmak için kullanılabilir.",
[("Bu araştırmanın bağımsız ve bağımlı değişkenlerini yazınız.","Bağımsız değişken: toprağın asitli ya da kireçli olması (toprağın yapısı). Bağımlı değişken: ortancaların açtığı çiçeklerin rengi.",2,
  "Değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Görseldeki malzemeleri kullanarak deneyin adımlarını yazınız.","1) Ana ortanca bitkisinden makasla eşit büyüklükte altı çelik kesilir. 2) Altı saksıya aynı topraktan eşit miktarda konur. 3) Üç saksının toprağına sirkeli su, üçüne kireç karıştırılır; pH kâğıdıyla toprakların asitli ve kireçli olduğu doğrulanır. 4) Çelikler dikilir, aynı ışık ve sulamayla yetiştirilir. 5) Çiçek açınca renkler karşılaştırılır.",3,
  "Çeliklerin aynı bitkiden alınması ile toprakların farklı hazırlanması adımlarını yazıp sabit tutulacak koşulları (ışık, sulama) belirtmeyen cevap 2 puan; yalnız \"farklı topraklara dikip bakarım\" diyen cevap 1 puan."),
 ("Çeliklerin aynı ana bitkiden alınmasının deney için önemini açıklayınız.","Çeliklerin genleri aynı olur; böylece çiçek rengindeki farkın genlerden değil topraktan kaynaklandığı anlaşılır.",2,
  "\"Aynı bitki olsun diye\" deyip genlerin aynı olmasının önemini açıklamayan cevap 1 puan.")],"P65")
