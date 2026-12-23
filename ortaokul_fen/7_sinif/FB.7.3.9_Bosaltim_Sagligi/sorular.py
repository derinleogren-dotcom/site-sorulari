KOD="FB.7.3.9"; AD="Boşaltım sisteminin sağlığı için yapılması gerekenler konusunda bilgi toplayabilme"
from ciz import *
import textwrap
import matplotlib.patches as mp

# ---------------------------------------------------------------- ortak yardımcılar (yalnız bu kazanım)
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",**kw):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=3,**kw)
def _ok(ax,a,b,et=None,fs=8,c="#444",dy=0,cs="arc3,rad=0"):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=1.3,color=c,connectionstyle=cs),zorder=2)
    if et: ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",color="#333",
                   bbox=dict(fc="white",ec="none",pad=.6),zorder=4)

def agac(ifade,gen=(6.4,4.6)):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.1,12.6); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.55,5.15,8.75]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=19,fs=7.6,stil="round,pad=.3"); k+=1
                hed=[(X[lv+1]-1.5,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.3,y+.42),(11.3,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.5,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.0,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.22 if et=="D" else -.22),et,ha="center",va="center",fontsize=8,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.22",fc="#fff9c4",ec="#555"))
        ax.text(11.75,7.7,"Çıkış",ha="center",fontsize=8.5,weight="bold")
    return (f,gen)

def kartlar(kart,sutun=2,gen=(6,2.6),fc="#fffde7",ec="#f9a825",w=34,fs=9):
    """kart: [(etiket, metin)] ızgara hâlinde numaralı kartlar"""
    def f(ax):
        n=len(kart); sat=(n+sutun-1)//sutun; ax.set_xlim(0,sutun); ax.set_ylim(0,sat); ax.axis("off")
        for i,(e,m) in enumerate(kart):
            r,c=divmod(i,sutun); x=c+.5; y=sat-r-.5
            ax.add_patch(mp.FancyBboxPatch((c+.04,sat-r-.92),.92,.84,boxstyle="round,pad=0,rounding_size=.06",fc=fc,ec=ec,lw=1.3))
            ax.text(c+.1,y,e,ha="left",va="center",fontsize=fs+1.5,weight="bold")
            ax.text(c+.56,y,textwrap.fill(m,w),ha="center",va="center",fontsize=fs)
    return (f,gen)

def yilan(adim,sutun=3,gen=(6,2.6),fc="#e3f2fd",ec="#1565c0",fs=9,w=16):
    """Akış: kutular satır satır, oklar sırayı izler (satır sonunda aşağı iner)."""
    def f(ax):
        n=len(adim); sat=(n+sutun-1)//sutun; ax.set_xlim(-.1,sutun*2-.2); ax.set_ylim(-.15,sat*1.2-.25); ax.axis("off")
        P=[]
        for i,a in enumerate(adim):
            r,c=divmod(i,sutun); c=c if r%2==0 else sutun-1-c; x=c*2+.85; y=(sat-1-r)*1.2+.45; P.append((x,y))
            _kutu(ax,x,y,a,fc=fc,ec=ec,fs=fs,w=w)
        for (x1,y1),(x2,y2) in zip(P,P[1:]):
            if y1==y2: s=1 if x2>x1 else -1; _ok(ax,(x1+s*.72,y1),(x2-s*.72,y2))
            else: _ok(ax,(x1,y1-.3),(x2,y2+.3))
    return (f,gen)

def grafik(x,seriler,xl,yl,gen=(5.6,3.0),ylim=None,xt=None,deger=False,leg=True,isaret=None):
    """seriler: [(y, ad, stil, renk)]"""
    def f(ax):
        for y,ad,st,rk in seriler:
            ax.plot(x,y,st,label=ad,color=rk,ms=4.5)
            if deger:
                for a,b in zip(x,y): ax.text(a,b+(ylim[1]-ylim[0])*.035 if ylim else b,f"{b:g}".replace(".",","),ha="center",fontsize=8.5,color=rk)
        if ylim: ax.set_ylim(*ylim)
        if xt is not None: ax.set_xticks(xt)
        if isaret:
            for xx,t in isaret: ax.axvline(xx,ls="--",c="#999",lw=.9); ax.text(xx,ax.get_ylim()[1],t,ha="center",va="bottom",fontsize=8.5)
        ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
        if leg and len(seriler)>1: ax.legend(fontsize=8.5)
    return (f,gen)

def harita(dugum,bag,gen=(6,3.4),xlim=(0,10),ylim=(0,6)):
    """dugum: {ad: (x, y, metin, harf_mi)}, bag: [(a, b, etiket)]"""
    def f(ax):
        ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off")
        for a,b,et in bag:
            (x1,y1),(x2,y2)=dugum[a][:2],dugum[b][:2]; d=np.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/d,(y2-y1)/d
            _ok(ax,(x1+ux*.75,y1+uy*.45),(x2-ux*.75,y2-uy*.45),et,fs=7.8,dy=.3)
        for k,(x,y,t,h) in dugum.items():
            ax.text(x,y,t,ha="center",va="center",fontsize=12 if h else 9,weight="bold",
                    bbox=dict(boxstyle="circle,pad=.35" if h else "round4,pad=.35",fc="#fff59d" if h else "#e1f5fe",ec="#555",lw=1.2),zorder=3)
    return (f,gen)

def tb(baslik,satir,gen=(6,None),fs=9,sar=None):
    """Genişliğe sığan tablo: uzun sütunlar sarılır, sütun genişliği içerikle orantılı, yükseklik satır sayısından."""
    butce=int(gen[0]*72/(fs*.62))-3*len(baslik)
    K=[[str(b)]+[str(r[j]) for r in satir] for j,b in enumerate(baslik)]
    gw=[None]*len(K)
    def uzun(j):
        return max(max(len(l)*(1.2 if i==0 else 1) for l in (textwrap.fill(x,gw[j]) if gw[j] else x).split("\n")) for i,x in enumerate(K[j]))
    for _ in range(200):
        uz=[uzun(j) for j in range(len(K))]
        if sum(uz)<=butce: break
        j=uz.index(max(uz)); ham=max(len(l) for x in K[j] for l in (textwrap.fill(x,gw[j]) if gw[j] else x).split("\n")); gw[j]=max(5,ham-2)
        if gw[j]==5 and ham<=5: break
    C=[[textwrap.fill(x,gw[j]) if gw[j] else x for x in K[j]] for j in range(len(K))]
    uz=[uzun(j)+2 for j in range(len(K))]; W=[u/sum(uz) for u in uz]
    B=[c[0] for c in C]; S=[[C[j][i] for j in range(len(C))] for i in range(1,len(C[0]))]
    sat=[max(x.count("\n")+1 for x in r) for r in [B]+S]; H=sum(sat)+.45*len(sat)
    def f(ax):
        ax.axis("off")
        t=ax.table(cellText=S,colLabels=B,colWidths=W,cellLoc="center",bbox=[0,0,1,1])
        t.auto_set_font_size(False); t.set_fontsize(fs)
        for (i,j),c in t.get_celld().items():
            c.set_height((sat[i]+.45)/H)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,(gen[0],0.21*H+.1))

# ---------------------------------------------------------------- bu kazanıma özgü çizimler
def _virgul(ax):
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))

def su_haftalik():
    g=["Pzt","Sal","Çar","Per","Cum","Cmt","Paz"]; d=[1.0,1.2,0.8,1.6,0.9,1.8,1.7]
    def f(ax):
        ax.bar(g,d,color=["#90caf9" if v>=1.5 else "#ffcc80" for v in d],ec="k")
        for i,v in enumerate(d): ax.text(i,v+.04,f"{v:g}".replace(".",","),ha="center",fontsize=8.5)
        ax.axhline(1.5,ls="--",c="#1565c0",lw=1.2); ax.text(-.45,1.56,"Önerilen en az miktar",ha="left",va="bottom",fontsize=8.5,color="#1565c0")
        ax.set_ylim(0,2.3); ax.set_ylabel("İçilen su (L)",fontsize=9.5); _virgul(ax); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,3.0))

_RENK=["#fdfbe3","#fbf5b8","#f8ec85","#f3dc55","#e9c437","#d9a628","#c58a1f","#a86c18"]
def renk_skala():
    def f(ax):
        ax.set_xlim(0,8.2); ax.set_ylim(-.9,1.5); ax.axis("off")
        for i,c in enumerate(_RENK):
            ax.add_patch(mp.FancyBboxPatch((i+.15,0),.9,1.2,boxstyle="round,pad=0,rounding_size=.08",fc=c,ec="#555",lw=1))
            ax.text(i+.6,-.3,str(i+1),ha="center",va="center",fontsize=10,fontweight="bold")
        ax.annotate("",xy=(8.05,-.7),xytext=(.15,-.7),arrowprops=dict(arrowstyle="-|>",color="#555",lw=1.3))
        ax.text(.15,-.85,"Açık",ha="left",va="top",fontsize=9); ax.text(8.05,-.85,"Koyu",ha="right",va="top",fontsize=9)
    return (f,(5.8,1.9))

def ekran_su():
    x=[1,2,2.5,3,4,5,6,7]; y=[8,7,7,6,5,4,4,3]
    def f(ax):
        ax.scatter(x,y,s=40,c="#0277bd",zorder=3)
        ax.set_xlim(0,8); ax.set_ylim(0,9); ax.set_xticks(range(0,9)); ax.set_yticks(range(0,10))
        ax.set_xlabel("Günlük ekran süresi (saat)",fontsize=9.5); ax.set_ylabel("Günde içilen su (bardak)",fontsize=9.5)
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.0,3.0))

def yatay_cubuk(ad,de,xl,renk="#80cbc4",xlim=None,gen=(5.8,2.8)):
    def f(ax):
        y=np.arange(len(ad))[::-1]
        ax.barh(y,de,color=renk,ec="k"); ax.set_yticks(y); ax.set_yticklabels(ad,fontsize=9)
        for yy,v in zip(y,de): ax.text(v+max(de)*.02,yy,f"{v:g}".replace(".",","),va="center",fontsize=8.5)
        if xlim: ax.set_xlim(*xlim)
        ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
        ax.set_xlabel(xl,fontsize=9.5); ax.spines[["top","right"]].set_visible(False)
    return (f,gen)

def su_saat():
    a=["07.00-10.00","10.00-13.00","13.00-16.00","16.00-19.00","19.00-22.00"]; d=[0.0,0.1,0.2,0.3,1.2]
    def f(ax):
        ax.bar(range(5),d,color="#4fc3f7",ec="k")
        for i,v in enumerate(d): ax.text(i,v+.03,f"{v:g}".replace(".",","),ha="center",fontsize=8.5)
        ax.set_xticks(range(5)); ax.set_xticklabels(a,fontsize=8.5); ax.set_ylim(0,1.45)
        ax.set_ylabel("İçilen su (L)",fontsize=9.5); ax.set_xlabel("Saat aralığı",fontsize=9.5); _virgul(ax); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.8,2.9))

def kantin():
    u=["Cips","Gazlı içecek","Şişe su","Meyve"]; o=[120,100,80,40]; s=[70,60,140,75]
    def f(ax):
        x=np.arange(4); w=.38
        ax.bar(x-w/2,o,w,color="#ffab91",ec="k",label="Kampanyadan önceki ay"); ax.bar(x+w/2,s,w,color="#a5d6a7",ec="k",label="Kampanyadan sonraki ay")
        for i,(a,b) in enumerate(zip(o,s)): ax.text(i-w/2,a+2,str(a),ha="center",fontsize=8.5); ax.text(i+w/2,b+2,str(b),ha="center",fontsize=8.5)
        ax.set_xticks(x); ax.set_xticklabels(u,fontsize=9.5); ax.set_ylim(0,175); ax.set_ylabel("Satış (adet)",fontsize=9.5)
        ax.legend(fontsize=8.5,loc="upper left"); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.8,3.0))

def icecek_pay():
    u=["Su","Gazlı\niçecek","Meyve\nsuyu","Ayran","Çay"]; d=[35,25,20,10,10]
    def f(ax):
        ax.bar(u,d,color=["#4fc3f7","#ef9a9a","#ffcc80","#e0e0e0","#bcaaa4"],ec="k")
        for i,v in enumerate(d): ax.text(i,v+.8,f"% {v}",ha="center",fontsize=8.5)
        ax.set_ylim(0,42); ax.set_ylabel("Tüketilen sıvıdaki payı (%)",fontsize=9.5); ax.tick_params(axis="x",labelsize=9); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.4,2.9))

def xetiket(c,xl):
    f0,g=c
    def f(ax): f0(ax); ax.set_xlabel(xl,fontsize=9.5)
    return (f,g)

CIZ={
 "P02":su_haftalik(),
 "P03":renk_skala(),
 "P04":tb(["Kaynak","Yazarı ya da kurumu belli mi?","Yayın tarihi","Bilimsel dayanak gösteriyor mu?"],
          [["Sağlık Bakanlığının resmî sitesi","Evet","2026","Evet"],["Adı bilinmeyen bir video kanalı","Hayır","Belli değil","Hayır"],
           ["Bir su markasının reklam broşürü","Evet","2025","Hayır"],["Üniversite hastanesinin bilgilendirme kitapçığı","Evet","2025","Evet"]]),
 "P06":kartlar([("1","Doğruladığı bilgileri kaynaklarıyla birlikte bir tabloya kaydetmek"),("2","Bilgiye ulaşmak için hangi araçları kullanacağına karar vermek"),
                ("3","Bulduğu bilgileri farklı güvenilir kaynaklarla karşılaştırarak doğrulamak"),("4","\"Böbreklerimi korumak için ne yapmalıyım?\" sorusunu belirlemek"),
                ("5","Seçtiği araçları kullanarak bilgi toplamak")],sutun=2,gen=(6.0,3.3),w=30),
 
 "P09":ekran_su(),
 "P10":yatay_cubuk(["Tuvaletler temiz değil","Oyunu bırakmak istemiyor","Teneffüs kısa, sıra uzun","Derste izin istemekten çekiniyor"],[14,8,6,4],"Öğrenci sayısı",xlim=(0,17)),
 "P12":agac(["Susamadan da gün içinde düzenli su içilmelidir.","İdrarı uzun süre tutmak boşaltım sistemini zorlar.","Gazlı içecekler suyun yerini tutar.",
             "Yemeklere tadına bakmadan tuz eklemek doğru bir alışkanlıktır.","Spor yapan kişi terle kaybettiği suyu yerine koymalıdır.",
             "Bilgiyi doğrulamak için tek bir sosyal medya paylaşımı yeterlidir.","Tuvaletten sonra eller sabunla yıkanmalıdır."]),
 "P14":tb(["No","İfade","Nehir'in cevabı"],
          [["1","Gün boyunca az az ve düzenli su içmek boşaltım sisteminin sağlığını destekler.","D"],
           ["2","Çok tuzlu besinler tüketmek böbreklerin işini kolaylaştırır.","D"],
           ["3","Ekran başında uzun süre kalmak, su içmeyi ve tuvalete gitmeyi geciktirebilir.","D"],
           ["4","Bir bilgi bir kez bulunduğunda doğrulamaya gerek yoktur.","Y"],
           ["5","Okul tuvaletlerinin temiz tutulması boşaltım sisteminin sağlığı için önemlidir.","D"]]),
 "P16":su_saat(),
 "P17":harita({"su":(1.3,5.2,"Yeterli su tüketimi",False),"hub":(5.2,3.4,"Boşaltım sisteminin\nsağlığı",False),"K":(9.0,5.2,"K",True),
               "bes":(1.3,1.6,"Dengeli beslenme",False),"L":(1.3,.2,"L",True),"spor":(9.0,1.6,"Sportif etkinlikler",False),"M":(9.0,.2,"M",True)},
              [("su","hub","destekler"),("K","hub","olumsuz etkiler"),("bes","hub","destekler"),("bes","L","az tüketilmesini sağlar"),
               ("spor","hub","destekler"),("spor","M","yerine konmalıdır")],gen=(6.0,3.6),xlim=(-.8,10.8),ylim=(-.5,6)),
 "P19":tb(["Bölüm","Ilgın'ın yazdığı"],
          [["Araştırma sorusu","Günde ne kadar su içmeliyim?"],["Kullanılan araç","Genel ağ"],
           ["Bulunan bilgi","İhtiyaç yaşa, etkinliğe ve havaya göre değişir; susamayı beklemeden düzenli su içilmelidir."],
           ["Kaynağın adı ve adresi","(boş bırakılmış)"],["Bilginin bulunduğu tarih","12 Kasım 2026"]],gen=(6,None)),
 "P20":tb(["Konu","1. kaynak: Fen bilimleri ders kitabı","2. kaynak: Sosyal medya paylaşımı"],
          [["Günlük su ihtiyacı","Yaşa, etkinliğe ve havaya göre değişir.","Herkes günde tam 5 litre su içmelidir."],
           ["Gazlı içecekler","Su yerine tüketilmemelidir.","Su ile aynı etkiyi yapar."],
           ["İdrarı tutmak","Uzun süre tutulmamalıdır.","İdrar kesesini güçlendirmek için tutulmalıdır."]]),
 
 "P24":xetiket(cubuk(["0-2","3-4","5-6","7-8","9 ve üzeri"],[3,9,10,6,2],"Öğrenci sayısı",renk="#81d4fa",ylim=(0,12)),"Günde içilen su (bardak)"),
 
 "P28":kantin(),
 "P30":tb(["Öğrenci","Günde içilen su (bardak)","Tuzlu atıştırmalık","Günlük ekran süresi","Haftalık spor"],
          [["Ayşe","8","Haftada 1","1 saat","3 gün"],["Barış","3","Her gün","5 saat","Hiç"],["Cem","7","Her gün","2 saat","2 gün"]]),
 "P33":tb(["Antrenman süresi (dk)","Terle kaybedilen yaklaşık su (mL)","Antrenmanda içilen su (mL)","Antrenmandan sonra idrar rengi (skala no.)"],
          [["30","300","300","2"],["60","600","300","5"],["90","900","900","2"]]),
 "P35":tb(["Plan","Su içme zamanı","İçecek"],
          [["K","Sabah 1 bardak, akşam eve dönünce 6 bardak","Su"],["L","Her molada birkaç yudum, gün boyu şişeyi doldurarak","Su"],
           ["M","Susadıkça","Gazlı içecek"],["N","Yalnız öğle yemeğinde 2 bardak","Meyve suyu"]]),
 "P36":icecek_pay(),
 # OYSS
 "P38":tb(["Günde içilen su (bardak)","Öğrenci sayısı","Bu öğrencilerden su şişesi taşıyanlar"],
          [["0-3","8","1"],["4-6","12","5"],["7 ve üzeri","10","9"]]),
 "P40":tb(["Araç","Örnek","Hızlı ulaşılır mı?","Güvenilirliği nasıl kontrol edilir?"],
          [["Basılı kaynak","Fen bilimleri ders kitabı","Orta","Yayınevi ve basım yılı kontrol edilir."],
           ["Genel ağ","Resmî kurum siteleri","Evet","Sitenin hangi kuruma ait olduğuna bakılır."],
           ["Alan uzmanı","Aile hekimi ya da okul hemşiresi","Hayır, randevu gerekir","Uzmanlık alanı konuyla ilgili olmalıdır."]]),
 "P41":tb(["Gün","İçilen su (bardak)","Hava","Akşam idrar rengi (skala no.)"],
          [["1. gün","3","Sıcak","7"],["2. gün","8","Sıcak","2"],["3. gün","6","Serin","2"]]),
 
 "P45":tb(["Tarih","Bilgi","Kaynak"],
          [["3 Aralık","Gün içinde düzenli su içmek böbreklerin çalışmasını destekler.","Okul hemşiresi ile görüşme"],
           ["4 Aralık","Tuzlu yiyecekler az tüketilmelidir.","—"],
           ["5 Aralık","İdrar kesesini güçlendirmek için idrar tutulmalıdır.","Bir video yorumu"]]),
 "P48":tb(["Aile üyesi","Günde içilen su (bardak)","En çok tükettiği içecek","Günde ekran başında geçen süre"],
          [["Anne","6","Su","2 saat"],["Baba","3","Çay","3 saat"],["Abla","4","Gazlı içecek","6 saat"],["Zehra","7","Su","1 saat"]]),
}

# ---------------------------------------------------------------- Gemini istemleri
_ISARET="Markers are small solid dark-grey geometric symbols (star, triangle, circle, square), each placed outside the object with a thin dark-grey leader line whose end touches the part; use each symbol only once."
GEM={
 "P01":("Four equal square panels in a 2 x 2 grid, thin grey borders, flat friendly textbook illustration style, each showing a different middle-school child. Panel 1: a boy at a dinner table pouring a lot of salt from a salt shaker onto a big plate of potato chips. Panel 2: a girl in sports clothes drinking water from a reusable water bottle in a school garden after playing. Panel 3: a boy sitting on a sofa at night playing a video game, crossing his legs and squirming uncomfortably because he needs the toilet but keeps playing. Panel 4: a girl at a desk drinking a can of fizzy soda, with several empty soda cans beside her and an untouched glass of water. No text, letters, numbers or logos; leave an empty band under each panel.",["1","2","3","4"]),
 "P05":("Four equal square panels in one row, thin grey borders, flat textbook illustration style, each showing one way a student gathers information, no people's faces in close-up. Panel 1: a stack of printed school textbooks and an encyclopedia on a library table. Panel 2: a laptop screen showing a plain official-looking website layout with a small government building icon and no readable text. Panel 3: a smartphone screen showing a social media video post by an anonymous account with a blank grey profile picture, with many heart and comment icons and no readable text. Panel 4: a girl talking with a smiling family doctor in a white coat in a clinic, holding a notebook. No text, letters, numbers or logos; leave an empty band under the panels.",["K","L","M","N"]),
 "P08":("Single scene: a middle-school boy sitting in a dim bedroom late at night in front of a computer screen, wearing headphones and holding a game controller, leaning forward and looking tired. Beside the keyboard there is a full glass of water that has not been touched and two empty bags of salty chips. A wall clock shows a late hour with hands only (no numbers). The bedroom window shows a dark night sky. No text, letters, numbers or logos.",[]),
 "P11":("Two equal panels side by side, top view of two school lunch trays on a table, flat textbook illustration style. Tray 1: french fries with lots of visible salt crystals, two sausages, a small bowl of pickles, a can of fizzy soda and a chocolate bar. Tray 2: a piece of oven-baked chicken, a portion of bulgur pilaf, a bowl of fresh green salad with tomato, a glass of water and a fresh apple. No text, letters, numbers or logos; leave an empty band under the panels.",["1. tepsi","2. tepsi"]),
 "P13":("Single image: a colourful school wall poster made by students, pinned on a corridor wall (only the poster), flat cheerful style, with four simple drawings arranged around the poster: a refillable water bottle with water drops, a plate with vegetables and fruit, a child running on a sports field, and a clean school toilet sign shape with a hand-washing sink and soap. In the centre there is an empty white banner area with nothing written on it. No text, letters, numbers or logos anywhere.",[]),
 "P15":("Single scene inside a long-distance school trip bus, side view: a middle-school girl sitting by the window refuses the water bottle her friend offers by pushing it away with her hand and shaking her head; on the seat back in front there is a small window showing a highway rest stop sign shape with a toilet symbol only (no letters). Other students on the bus are relaxed. No text, letters, numbers or logos.",[]),
 "P18":("Two equal panels side by side, flat textbook illustration of a school toilet area. Panel 1: a dirty school toilet sink area with an empty soap dispenser, a broken paper towel holder, puddles on the floor and an overflowing trash bin. Panel 2: a clean, bright school toilet sink area with a full soap dispenser, paper towels, a dry floor and a student washing her hands with soap foam. No text, letters, numbers or logos; leave an empty band under the panels.",["1. tuvalet","2. tuvalet"]),
 "P21":("Single scene at a family dinner table, flat textbook style: a father shakes a salt shaker heavily over his soup before tasting it, holding the spoon in his other hand without having tried the soup; his middle-school son watches him with a worried look; on the table there are bread, salad and a jug of water. No text, letters, numbers or logos.",[]),
 
 
 
 "P29":("Single scene in a school corridor: a water dispenser stands against the wall, its water bottle is empty and a piece of tape crosses its tap; a short queue of thirsty students waits in front of it, one student holding an empty cup and looking disappointed. No text, letters, numbers or logos.",[]),
 "P31":("Single scene, top view of a family dinner table, flat textbook illustration: a large plate of pickles, a bowl of salty olives, a block of white salty cheese, a bowl of salty snack crackers and a salt shaker, and only one small glass of water for four plates. No people. No text, letters, numbers or logos.",[]),
 
 
 # OYSS
 
 
 "P42":("Single scene of a school toilet entrance during a short break: a long queue of students waits in front of the door, the floor near the sinks is wet and dirty, the soap dispenser is empty, and two students walk away without using the toilet. No text, letters, numbers or logos.",[]),
 "P44":("Single flat illustration of a class on a full-day nature trip in hot sunny weather: middle-school students walk on a forest path with backpacks; a teacher in front points to a shaded resting area with a wooden table and a water fountain; one student is drinking from a refillable bottle, another student has no bottle. No text, letters, numbers or logos.",[]),
 "P46":("Single wide scene of a school sports day: middle-school students run a relay race on a field, others cheer; at the side there is a shaded water station with a big jug and cups where several students drink water during the break. No text, letters, numbers or logos.",[]),
 "P47":("Single scene in a school library: a group of three middle-school students sit at a table with an open laptop, a stack of books and a notebook; one student is writing in a ruled notebook with columns, another compares a page of a book with the laptop screen; a family doctor visiting the school sits with them and explains something. No text, letters, numbers or logos.",[]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P01",
  k="Okul sağlık kulübü, \"Böbreklerimizi koruyalım\" panosu için dört öğrencinin davranışını resimledi.\n\n**Resimlerden hangisinde boşaltım sisteminin sağlığını destekleyen bir davranış gösterilmektedir?**",
  s=["2","1","3","4"],
  cel=[None,"1. resimde cipse fazladan tuz eklenmektedir; fazla tuz böbreklerin işini zorlaştırır.",
       "3. resimdeki öğrenci tuvalet ihtiyacını oyun yüzünden ertelemektedir.",
       "4. resimde su yerine gazlı içecek tüketilmekte, su bardağına dokunulmamaktadır."],
  coz="2. resimdeki öğrenci oyundan sonra terle kaybettiği suyu kendi su şişesinden içerek yerine koymaktadır. Yeterli ve düzenli su içmek, böbreklerin atıkları vücuttan uzaklaştırmasını kolaylaştırır. Diğer resimlerde aşırı tuz tüketimi, idrarı tutma ve su yerine gazlı içecek tercih etme gibi yanlış uygulamalar vardır.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P02",
  k="Bir hafta boyunca içtiği suyu ölçen Mete, sonuçları sütun grafiğinde gösterdi; grafiğe okul hemşiresinin önerdiği en az miktarı da kesikli çizgiyle ekledi.\n\n**Mete'nin sütun grafiğine göre aşağıdaki yorumlardan hangisi doğrudur?**",
  s=["Mete hafta içi günlerin çoğunda önerilen miktarın altında, hafta sonu ise üzerinde su içmiştir.",
     "Mete haftanın her günü önerilen miktarda ya da daha fazla su içmiştir.",
     "Mete'nin haftada en az su içtiği gün cuma günüdür.",
     "Mete hafta içi günlerde, hafta sonuna göre daha çok su içmiştir."],
  cel=[None,"Pazartesi, salı, çarşamba ve cuma günleri içilen su 1,5 L'lik çizginin altındadır.",
       "En az su çarşamba günü (0,8 L) içilmiştir; cuma günü 0,9 L'dir.",
       "Hafta sonu iki günde de (1,8 L ve 1,7 L) hafta içi günlerin çoğundan fazla su içilmiştir."],
  coz="Grafikte pazartesi (1,0 L), salı (1,2 L), çarşamba (0,8 L) ve cuma (0,9 L) değerleri önerilen 1,5 L'nin altında; perşembe, cumartesi ve pazar değerleri ise üstündedir. Mete okul günlerinde su içmeyi ihmal etmektedir. Su ihtiyacının her gün düzenli olarak karşılanması, böbreklerin atıkları uzaklaştırması için önemlidir.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P03",
  k="Okul hemşiresi, idrar renginin vücudun su durumu hakkında ipucu verdiğini anlatmak için bir renk skalası gösterdi. Sıcak bir günde beden eğitimi dersinden sonra Elif, idrarının skaladaki 7 numaraya yakın renkte olduğunu fark etti.\n\n**Renk skalasına göre Elif'in yapması gereken en uygun davranış hangisidir?**",
  s=["Gün içinde düzenli aralıklarla su içmek","Ertesi gün içtiği suyu azaltmak","Su yerine gazlı içecek tüketmek","Tuvalete gitmeyi geciktirmek"],
  cel=[None,"Koyu idrar, vücudun suya ihtiyacı olduğunu gösterir; suyu azaltmak durumu kötüleştirir.",
       "Gazlı içecekler susuzluğu gidermek için suyun yerini tutmaz.",
       "Tuvalet ihtiyacını ertelemek idrar kesesini zorlar; su eksikliğini de gidermez."],
  coz="Skalada idrar rengi açıktan koyuya doğru sıralanmıştır. Koyu renkli idrar, vücudun yeterince su almadığını ve böbreklerin atıkları az suyla atmak zorunda kaldığını gösterir. Sıcak havada terle su kaybeden Elif, gün içinde düzenli aralıklarla su içerek kaybettiği suyu yerine koymalıdır.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",
  k="Bilgisayar oyununa dalan Kerem, tuvalete gitme ihtiyacı duyduğu hâlde saatlerce idrarını tuttu ve oyun bitene kadar tuvalete gitmedi. Bunu neredeyse her hafta sonu tekrarlıyor.\n\n**Kerem'in bu alışkanlığının boşaltım sistemi üzerindeki etkisi aşağıdakilerden hangisidir?**",
  s=["İdrar kesesi uzun süre aşırı gerilir ve boşaltım sistemi zorlanır.",
     "Böbrekler idrar oluşturmayı durdurur ve sistem dinlenir.",
     "İdrar kesede beklerken yeniden kana karışarak vücuttan uzaklaşır.",
     "İdrar kesesi güçlenir ve daha çok idrar depolayabilir hâle gelir."],
  cel=[None,"Böbrekler idrar tutulsa da idrar oluşturmayı sürdürür; bu yüzden kese giderek dolar.",
       "Kesede biriken idrar kana geri dönmez; vücuttan yalnız üretra yoluyla atılır.",
       "İdrarı tutmak keseyi güçlendirmez; aşırı gerilerek zorlanmasına yol açar."],
  coz="Böbrekler kanı sürekli süzdüğü için idrar tutulsa bile kese dolmaya devam eder. İdrarın uzun süre tutulması idrar kesesini aşırı gerer ve boşaltım sistemini zorlar. Bu nedenle tuvalet ihtiyacı ertelenmemelidir. 'Kese güçlenir' çeldiricisi, idrarı tutmayı bir egzersiz gibi gören yaygın yanılgıyı yakalar.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P04",
  k="\"Böbreklerimizi nasıl koruruz?\" konulu bir sunum hazırlayan Selin, bulduğu kaynakları bazı ölçütlere göre karşılaştırıp tabloya yazdı.\n\n**Selin'in tablosuna göre sunumunda kullanması en uygun iki kaynak hangileridir?**",
  s=["Sağlık Bakanlığının resmî sitesi ve üniversite hastanesinin bilgilendirme kitapçığı",
     "Su markasının reklam broşürü ve Sağlık Bakanlığının resmî sitesi",
     "Adı bilinmeyen video kanalı ve üniversite hastanesinin bilgilendirme kitapçığı",
     "Su markasının reklam broşürü ve adı bilinmeyen video kanalı"],
  cel=[None,"Reklam broşürünün kurumu belli olsa da bilimsel dayanak göstermez; ürün sattığı için tarafsız da değildir.",
       "Video kanalının yazarı ve yayın tarihi belli değildir, bilimsel dayanak da göstermez.",
       "İki kaynak da bilimsel dayanak göstermez."],
  coz="Güvenilir bir kaynağın yazarı ya da kurumu belli olmalı, güncel olmalı ve bilimsel dayanak göstermelidir. Tabloda üç ölçütü de karşılayan kaynaklar Sağlık Bakanlığının resmî sitesi ile üniversite hastanesinin bilgilendirme kitapçığıdır. Reklam broşürü en güçlü çeldiricidir: kurumu ve tarihi bellidir ama bilimsel dayanak göstermez.")

t(tip="kaynak değerlendirme",kalip="görselli",z="kolay",g="P05",
  k="Performans görevi için bilgi toplayacak olan Arda, kullanabileceği dört aracı resimledi.\n\n**Resimdeki araçlardan hangisi, doğrulanmadan kullanılmaması gereken bir kaynaktır?**",
  s=["M","K","L","N"],
  cel=[None,"K'deki ders kitabı ve ansiklopedi, yazarı ve yayınevi belli basılı kaynaklardır.",
       "L'de resmî bir kurumun sitesi gösterilmektedir; kurumu belli olan bu tür siteler güvenilir araçlardandır.",
       "N'de bir aile hekimiyle görüşülmektedir; alan uzmanıyla görüşme güvenilir bir bilgi toplama yoludur."],
  coz="M'deki paylaşım, kim olduğu bilinmeyen bir hesaba aittir; beğeni ve yorum sayısının çok olması bilginin doğru olduğunu göstermez. Bu tür bir bilgi ancak güvenilir kaynaklarla karşılaştırılıp doğrulandıktan sonra kullanılabilir. Basılı kaynaklar, resmî kurum siteleri ve alan uzmanlarıyla görüşme daha güvenilir bilgi toplama araçlarıdır.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P06",
  k="Boşaltım sisteminin sağlığı hakkında araştırma yapan Zeynep, araştırmasının basamaklarını kartlara yazdı; ancak kartların sırası karıştı.\n\n**Zeynep'in araştırma basamakları hangi sırayla olmalıdır?**",
  s=["4 – 2 – 5 – 3 – 1","2 – 4 – 5 – 1 – 3","4 – 5 – 2 – 3 – 1","4 – 2 – 5 – 1 – 3"],
  cel=[None,"Araç seçimi, neyin araştırılacağı belirlenmeden yapılamaz; ayrıca bilgiler doğrulanmadan kaydedilmemelidir.",
       "Bilgi toplamadan önce hangi araçların kullanılacağına karar verilmelidir.",
       "Bilgiler kaydedilmeden önce doğrulanmalıdır; doğrulanmamış bilgi kaydedilirse yanlış bilgi saklanmış olur."],
  coz="Araştırma bir soruyla başlar (4). Ardından bilgiye ulaşmak için kullanılacak araçlar belirlenir (2) ve bu araçlarla bilgi toplanır (5). Bulunan bilgiler farklı güvenilir kaynaklarla doğrulanır (3) ve doğrulanan bilgiler kaynaklarıyla birlikte kaydedilir (1). '4 – 2 – 5 – 1 – 3' çeldiricisi, doğrulamayı kaydetmeden sonraya bırakan öğrenciyi yakalar.")

CIZ["P70"]=tb(["Atıştırmalık","100 gramındaki tuz (g)","Paketin kütlesi (g)"],
              [["Patates cipsi","1,4","50"],["Tuzlu çubuk kraker","2,4","25"],["Peynirli kraker","1,6","30"],["Yulaflı bisküvi","0,9","60"]],gen=(5.8,1.9))
t(tip="karar-tercih",kalip="görselli",z="zor",g="P70",kurgu="KG1",islev="Öğrenci ürünlerin tuz oranını ve paket kütlesini yalnız görselden alır.",
  k="Böbreklerinin yükünü artırmamak için daha az tuz almaya karar veren Kaan, kantinden bir paket atıştırmalık alıp tamamını yiyecek. Karar vermeden önce paketlerin arkasındaki bilgileri tabloya aktardı.\n\n**Kaan'ın en az tuz alması için seçmesi gereken paket hangisidir?**",
  s=["Peynirli kraker","Yulaflı bisküvi","Tuzlu çubuk kraker","Patates cipsi"],
  cel=[None,"Yalnız 100 gramdaki tuza bakar; paket 60 g olduğu için alınan tuz 0,9 × 0,6 = 0,54 g'dır.",
       "Yalnız en küçük paketi seçer; 25 gramlık pakette 2,4 × 0,25 = 0,60 g tuz vardır.",
       "100 gramdaki tuzu 25 gramlık çubuk krakerden az bulunca durur; 50 gramlık pakette 0,70 g tuz vardır."],
  coz="Alınan tuz hem ürünün tuz oranına hem de paketin kütlesine bağlıdır. Paketlerdeki tuz: cips 1,4 × 0,50 = 0,70 g; çubuk kraker 2,4 × 0,25 = 0,60 g; peynirli kraker 1,6 × 0,30 = 0,48 g; bisküvi 0,9 × 0,60 = 0,54 g. En az tuz peynirli krakerdedir. Fazla tuz böbreklerin daha çok çalışmasına yol açtığı için karşılaştırmanın paketteki tuz üzerinden yapılması gerekir.")


t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="II ve III",
  k="Okul radyosunda \"Sağlıklı boşaltım\" konulu konuşma yapacak Esra, konuşmasında anlatmak için şu davranışları seçti:\nI. Gün boyunca su yerine gazlı içecek tüketmek\nII. İdrar gelince bekletmeden tuvalete gitmek\nIII. Tuzlu yiyecekleri sınırlı tüketmek\n\n**Esra'nın seçtiği davranışlardan hangileri boşaltım sisteminin sağlığını destekler?**",
  s=ONC,
  cel=["I yanlış bir davranıştır; gazlı içecekler suyun yerini tutmaz.",
       "I yanlış bir davranıştır; ayrıca III doğru olduğu hâlde bu seçenekte yer almaz.",
       "I yanlış bir davranıştır; ayrıca II doğru olduğu hâlde bu seçenekte yer almaz.",None],
  coz="İdrar ihtiyacını ertelemeden tuvalete gitmek idrar kesesinin aşırı gerilmesini önler (II). Tuzlu yiyecekleri sınırlı tüketmek, böbreklerin fazla tuzu atmak için zorlanmasını önler (III). Gazlı içecekler suyun yerini tutmaz; su yerine tüketilmeleri boşaltım sisteminin sağlığını desteklemez, bu yüzden I yanlıştır.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P08",
  k="Hafta sonu saatlerce bilgisayar oyunu oynayan Ozan'ın odası, gece geç saatte çizildi.\n\n**Çizimdeki ipuçlarına göre Ozan'ın boşaltım sisteminin sağlığı için değiştirmesi gereken iki alışkanlık hangi seçenekte birlikte verilmiştir?**",
  s=["Su içmeyi ihmal etmek ve tuzlu atıştırmalık tüketmek",
     "Su içmeyi ihmal etmek ve kulaklık takmak",
     "Tuzlu atıştırmalık tüketmek ve oyun kolu kullanmak",
     "Kulaklık takmak ve odayı karanlık tutmak"],
  cel=[None,"Su içmeyi ihmal etmek doğru bir tespittir; ancak kulaklık takmanın boşaltım sistemiyle ilgisi yoktur.",
       "Tuzlu atıştırmalık doğru bir tespittir; ancak oyun kolu kullanmak boşaltım sistemini etkilemez.",
       "Kulaklık ve karanlık oda işitme ve göz sağlığıyla ilgilidir; boşaltım sistemiyle ilgili değildir."],
  coz="Çizimde Ozan'ın masasındaki su bardağı dolu durmaktadır; Ozan saatlerdir su içmemiştir. Masadaki boş cips paketleri de çok tuz tükettiğini gösterir. Az su içmek ve fazla tuz tüketmek, böbreklerin atıkları uzaklaştırmasını zorlaştırır. Seçeneklerdeki diğer alışkanlıklar başka sistemleri ilgilendirir.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P09",
  k="Bir okulda sekiz öğrencinin günlük ekran süresi ve günde içtiği su miktarı ölçülerek bir saçılım grafiğinde gösterildi.\n\n**Saçılım grafiğine dayanarak yapılabilecek en uygun yorum aşağıdakilerden hangisidir?**",
  s=["Ekran süresi uzun olan öğrencilerin içtiği su genellikle daha azdır; bu ilişkinin nedeni ayrıca araştırılmalıdır.",
     "Ekran süresinin tek başına su içmeyi azalttığı bu verilerle kesin olarak kanıtlanmıştır.",
     "Ekran süresi ile içilen su miktarı arasında herhangi bir ilişki görülmemektedir.",
     "Günde 7 saat ekran başında kalan öğrenci, 1 saat kalandan daha çok su içmiştir."],
  cel=[None,"Sekiz öğrenciyle yapılan bir ölçüm ilişkiyi gösterir ama nedeni kanıtlamaz; başka etkenler de rol oynayabilir.",
       "Noktalar sağa doğru düzenli olarak aşağı inmektedir; ekran süresi arttıkça içilen su azalmaktadır.",
       "7 saat ekran başında kalan öğrenci 3 bardak, 1 saat kalan öğrenci 8 bardak su içmiştir."],
  coz="Grafikte ekran süresi 1 saatten 7 saate çıktıkça içilen su 8 bardaktan 3 bardağa inmektedir; iki değişken arasında ters yönlü bir ilişki vardır. Ancak az sayıda öğrenciyle yapılan bu ölçüm, ekran süresinin su içmeyi azaltan tek neden olduğunu kanıtlamaz. 'Kesin olarak kanıtlanmıştır' çeldiricisi, ilişki ile nedeni karıştıran öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P10",
  k="Okul meclisi, teneffüste tuvalete gitmediğini söyleyen 32 öğrenciye nedenini sordu ve sonuçları bir grafiğe aktardı.\n\n**Meclisin grafiğine göre öncelikli olarak uygulanması gereken çözüm hangisidir?**",
  s=["Okul tuvaletlerinin temizliğinin düzenli olarak sağlanması","Teneffüs sürelerinin kısaltılması","Ders sırasında tuvalete gitmenin yasaklanması","Teneffüslerde oyun oynanmasının yasaklanması"],
  cel=[None,"Teneffüslerin kısaltılması tuvalet sırasını uzatır; sorunu artırır.",
       "Yasak, öğrencilerin idrarını daha uzun süre tutmasına yol açar.",
       "Oyunu bırakmak istememek 8 öğrencinin nedenidir; en sık belirtilen neden tuvaletlerin temizliğidir."],
  coz="Grafikte en sık belirtilen neden 14 öğrenciyle tuvaletlerin temiz olmamasıdır. Öğrencilerin tuvalet ihtiyacını ertelememesi için öncelikle bu sorun giderilmelidir. Temiz ve hijyenik tuvaletler, idrarın uzun süre tutulmasını önleyerek boşaltım sisteminin sağlığını destekler.")

t(tip="karar-tercih",kalip="bağlam",z="orta",kurgu="KG15",
  k="Okul gezisi için otobüs 09.00'da yola çıkıp 16.30'da varacak. Öğretmen Ayten Hanım, kimsenin idrarını 3 saatten uzun tutmaması için yalnız iki mola vermek istiyor. Yoldaki tesislere 10.30, 11.45, 13.30 ve 15.00'te ulaşılıyor. 11.45'te ulaşılan tesisin tuvaleti onarımda olduğundan kullanılamıyor.\n\n**Ayten Hanım molaları hangi saatlerde vermelidir?**",
  s=["10.30 ve 13.30","11.45 ve 13.30","10.30 ve 15.00","13.30 ve 15.00"],
  cel=[None,"Saat aralıklarını doğru hesaplar ama 11.45'teki tesisin tuvaletinin kullanılamadığını gözden kaçırır.",
       "İlk ve son tesisi seçip aradaki süreye bakmaz; iki mola arasında 4,5 saat geçer.",
       "Molaları yolun ikinci yarısına koyar; ilk molaya kadar 4,5 saat geçtiğini hesaplamaz."],
  coz="İdrarı uzun süre tutmamak için yola çıkış, molalar ve varış arasındaki sürelerin hiçbiri 3 saati aşmamalıdır. 11.45'teki tesisin tuvaleti kullanılamadığı için elenir. İlk mola en geç 12.00'de olmalıdır; bu koşula uyan tek yer 10.30'dur. 10.30'dan sonra en geç 13.30'da durulmalıdır. 13.30 ile 16.30 arası da tam 3 saattir; plan uygundur.")


t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P11",
  k="Okul yemekhanesinde iki öğrencinin seçtiği öğle yemeği tepsileri resimlendi.\n\n**Tepsiler boşaltım sisteminin sağlığı açısından karşılaştırıldığında aşağıdakilerden hangisi doğrudur?**",
  s=["2. tepside tuzlu ve şekerli yiyecekler daha az, içecek olarak da su bulunduğu için bu tepsi daha uygundur.",
     "1. tepside yiyecek çeşidi daha fazla olduğu için bu tepsi daha uygundur.",
     "İki tepsideki yiyeceklerin tuz miktarı aynı olduğu için aralarında fark yoktur.",
     "1. tepsideki gazlı içecek suyun yerini tuttuğu için bu tepsi daha uygundur."],
  cel=[None,"Çeşidin fazla olması tek başına sağlıklı olduğunu göstermez; 1. tepsideki yiyecekler çok tuzludur.",
       "1. tepside tuzlanmış patates, sosis ve turşu vardır; 2. tepsiden çok daha tuzludur.",
       "Gazlı içecekler suyun yerini tutmaz."],
  coz="1. tepside tuzlanmış patates kızartması, sosis, turşu, gazlı içecek ve çikolata vardır; bu tepsi çok tuzlu ve şekerlidir. 2. tepside fırında tavuk, bulgur pilavı, salata, meyve ve su bulunur. Dengeli beslenme ve tuzu az tüketmek böbreklerin zorlanmasını önlediği için 2. tepsi daha uygundur.")

T.append(dict(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P12",kurgu="KG4",
 k="Sağlık kulübünün koridora astığı ağaçta Lara 1. çıkışa, Kağan 4. çıkışa ulaşıyor. Nöbetçi öğretmen, \"İkinizin de hatası var ama yollarınızın ayrıldığı yerde biriniz doğru karar vermiş.\" diyor.\n\n**Yolların ayrıldığı ifade ve orada doğru karar veren öğrenci hangisidir?**",
 s=["İdrarı uzun süre tutma ifadesi – Lara",
 "İdrarı uzun süre tutma ifadesi – Kağan",
 "Yemeğe tuz ekleme ifadesi – Kağan",
 "Susamadan su içme ifadesi – Lara"],
 cel=[None,
 "Ayrılma yeri doğrudur, ama Kağan burada Y demiştir; idrarı uzun süre tutmak sistemi zorladığı için kararı hatalıdır.",
 "Tuz ifadesi Lara'nın hata yaptığı yerdir; Kağan bu kutuya hiç gelmemiştir.",
 "İlk ifadeye ikisi de D demiştir; yolları burada ayrılmamıştır."],
 coz="1. çıkışın yolu D, D, D; 4. çıkışın yolu D, Y, Y'dir. İkisi ilk ifadeden birlikte geçip idrar tutma ifadesinde ayrılmıştır. İdrarı uzun süre tutmak boşaltım sistemini zorlar; D diyen Lara doğru karar vermiştir. Lara daha sonra tadına bakmadan tuz ekleme ifadesinde yanılmıştır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))

t(tip="hipotez sınama",kalip="bağlam",z="orta",kurgu="KG10",
  k="Sinema kulübünde Batu, \"Tuzlu yiyecek yiyenler daha çok su içmek ister.\" hipotezini sınıyor. Birbirine benzer iki gruptan birine tuzlu, diğerine aynı miktarda tuzsuz patlamış mısır veriyor. Film boyunca iki grubun içtiği suyu ölçüyor.\n\n**Batu'nun elde edeceği sonuçlardan hangisi hipoteziyle çelişir?**",
  s=["İki grubun kişi başına eşit miktarda su içmesi","Tuzsuz mısır yiyenlerin daha az su içmesi","Tuzlu mısır yiyenlerin daha erken su istemesi","Tuzlu mısır yiyenlerin iki kat su içmesi"],
  cel=[None,"Cümledeki \"az\" sözcüğünü olumsuz sonuç sayar; bu sonuç hipotezin öngördüğü durumun aynısıdır.",
       "Ölçülmeyen süreyi çelişki sanır; erken su istemek hipotezle uyumlu bir davranıştır.",
       "Farkın büyük olmasını hipoteze aykırı bulur; büyük fark hipotezi destekler."],
  coz="Hipotez doğruysa tuzlu mısır yiyen grubun daha çok su içmesi beklenir. İki grup eşit miktarda su içerse yenen tuzun su isteğini değiştirmediği görülür ve sonuç hipotezle çelişir. Tuzsuz grubun az, tuzlu grubun çok su içmesi aynı durumun iki anlatımıdır ve hipotezi destekler. Gecikme ya da miktar farkının büyüklüğü de hipotezin karşıtı değildir.")


t(tip="karar-tercih",kalip="görselli",z="orta",g="P13",
  k="Sağlık kulübü öğrencileri bir afiş hazırladı ve ortadaki boş alana yazılacak slogan için öneriler getirdi.\n\n**Afişteki resimlerin tümünü en iyi özetleyen slogan aşağıdakilerden hangisidir?**",
  s=["\"Su iç, dengeli beslen, hareket et, temiz kal!\"",
     "\"Yalnız suyunu iç, gerisini hiç dert etme!\"",
     "\"Spor yap, madalyaları topla, hep kazan!\"",
     "\"Meyve ye, sebze ye, ekrandan uzak dur!\""],
  cel=[None,"Bu slogan yalnız su içmeyi öne çıkarır; afişteki beslenme, spor ve temizlik resimlerini dışarıda bırakır.",
       "Bu slogan yalnız sporu ve yarışmayı anlatır; boşaltım sistemiyle bağ kurmaz.",
       "Afişte ekranla ilgili bir resim yoktur; su ve temizlik resimleri de slogana yansımamıştır."],
  coz="Afişte su şişesi, sebze ve meyve tabağı, koşan bir çocuk ve el yıkama lavabosu bulunan temiz bir tuvalet yer almaktadır. Bu resimler sırasıyla yeterli su tüketimini, dengeli beslenmeyi, sportif etkinlikleri ve hijyeni anlatır. Su, beslenme, hareket ve temizliğin dördünü birlikte anlatan slogan bu yüzden en uygunudur.",kurgu="KG8",islev="Öğrenci afişte hangi davranışların resimlendiği bilgisini yalnız görselden alır.")

t(tip="D-Y değerlendirme",kalip="görselli",z="orta",g="P14",
  k="Sınıf içi değerlendirmede Nehir, tablodaki ifadeleri doğru (D) ya da yanlış (Y) olarak işaretledi.\n\n**Nehir kaç ifadeyi doğru değerlendirmiştir?**",
  s=["4","3","5","2"],
  cel=[None,"1., 3., 4. ve 5. ifadeler doğru değerlendirilmiştir; 5. ifadedeki 'D' de doğrudur.",
       "2. ifade yanlış olduğu hâlde Nehir 'D' yazmıştır; bu yüzden beş ifadenin hepsi doğru değerlendirilmemiştir.",
       "Yalnız 2. ifadede Nehir'in cevabı hatalıdır."],
  coz="1., 3. ve 5. ifadeler doğrudur ve Nehir 'D' yazmıştır. 4. ifade yanlıştır, Nehir 'Y' yazarak doğru değerlendirmiştir. 2. ifade yanlıştır, çünkü çok tuzlu beslenme böbreklerin işini kolaylaştırmaz, zorlaştırır; Nehir ise 'D' yazmıştır. Nehir 4 ifadeyi doğru değerlendirmiştir.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P15",
  k="Okul gezisinde uzun bir otobüs yolculuğu yapan Ece, yolda tuvalete gitmek zorunda kalmamak için arkadaşının uzattığı suyu geri çevirdi.\n\n**Ece'ye boşaltım sisteminin sağlığı açısından verilebilecek en uygun öneri hangisidir?**",
  s=["Az az ve düzenli su içmeli, tuvalet ihtiyacını mola yerlerinde gidermelidir.",
     "Yolculuk boyunca hiç su içmemeli, eve varınca bol su içmelidir.",
     "Su yerine gazlı içecek içmeli, tuvalet ihtiyacını eve kadar ertelemelidir.",
     "Tuzlu atıştırmalık yiyerek susuzluğunu bastırmalıdır."],
  cel=[None,"Saatlerce su içmeyip sonra bir anda bol su içmek, gün boyu düzenli su içmenin yerini tutmaz.",
       "Gazlı içecek suyun yerini tutmaz; tuvalet ihtiyacını ertelemek de idrar kesesini zorlar.",
       "Tuzlu yiyecekler susuzluğu artırır ve böbreklerin işini zorlaştırır."],
  coz="Uzun yolculuklarda su içmemek vücudun susuz kalmasına ve idrarın koyulaşmasına yol açar. Ece az az ve düzenli su içmeli, tuvalet ihtiyacını mola yerlerinde ertelemeden gidermelidir. Resimde koltuğun arkasındaki ekranda görünen tuvalet işareti de mola yerinin yaklaştığını göstermektedir.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P16",
  k="Emre, bir gün boyunca hangi saat aralıklarında ne kadar su içtiğini kaydedip sütun grafiğine aktardı.\n\n**Emre'nin sütun grafiğine göre su içme alışkanlığıyla ilgili en uygun değerlendirme hangisidir?**",
  s=["Emre suyun büyük kısmını akşam içmiştir; gün boyunca düzenli aralıklarla su içmesi daha uygundur.",
     "Emre gün içinde toplam 3 litreden fazla su içtiği için alışkanlığı uygundur.",
     "Emre en çok suyu sabah saatlerinde içmiştir; akşam da aynı miktarda içmelidir.",
     "Toplam miktar yeterli olduğu sürece suyun ne zaman içildiğinin hiçbir önemi yoktur."],
  cel=[None,"Emre'nin gün boyu içtiği su 0 + 0,1 + 0,2 + 0,3 + 1,2 = 1,8 L'dir.",
       "Emre 07.00-10.00 arasında hiç su içmemiştir; en çok suyu 19.00-22.00 arasında içmiştir.",
       "Gün içinde uzun süre su içmemek, vücudun saatlerce susuz kalmasına yol açar; zamanlama da önemlidir."],
  coz="Grafikte Emre sabah hiç su içmemiş, gün boyu çok az içmiş ve 1,8 L'lik suyun 1,2 L'sini akşam 19.00-22.00 arasında içmiştir. Bu durumda Emre okulda saatlerce susuz kalır, akşam ise bir anda çok su içer. Su ihtiyacı gün boyunca düzenli aralıklarla karşılanmalıdır. Yalnız toplam miktara bakmak, suyun günün hangi bölümünde içildiğini gizler.",kurgu="KG3",islev="Öğrenci saat aralıklarında içilen su miktarı bilgisini yalnız görselden alır.")

t(tip="kavram ilişkilendirme",kalip="görselli",z="zor",g="P17",
  k="Proje ödevi için kavram haritası hazırlayan Tuna, haritadaki bazı kavramların yerine harf yazdı.\n\n**Kavram haritasında K, L ve M yerine sırasıyla hangi kavramlar yazılmalıdır?**",
  s=["İdrarı uzun süre tutmak – Tuzlu yiyecekler – Terle kaybedilen su",
     "Tuzlu yiyecekler – İdrarı uzun süre tutmak – Terle kaybedilen su",
     "İdrarı uzun süre tutmak – Terle kaybedilen su – Tuzlu yiyecekler",
     "Düzenli su içmek – Tuzlu yiyecekler – Terle kaybedilen su"],
  cel=[None,"Dengeli beslenme 'idrarı tutmanın' az tüketilmesini sağlamaz; L yerine bir besin gelmelidir.",
       "Sportif etkinliklerde yerine konması gereken şey tuzlu yiyecekler değil, terle kaybedilen sudur.",
       "Düzenli su içmek boşaltım sisteminin sağlığını olumsuz etkilemez, destekler."],
  coz="K, boşaltım sisteminin sağlığını olumsuz etkileyen bir davranıştır: idrarı uzun süre tutmak. Dengeli beslenme, tuzlu yiyeceklerin (L) az tüketilmesini sağlar. Sportif etkinlikler sırasında terle kaybedilen su (M) yerine konmalıdır. Harita, oklar ve bağlantı sözcükleri birlikte okunduğunda yalnız bu sıralama anlamlı cümleler kurar.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P18",
  k="Okul meclisi temsilcisi Sude, iki farklı okulun tuvaletlerini inceleyip gördüklerini resimledi.\n\n**Resimlere göre 2. tuvaleti boşaltım sisteminin sağlığı açısından 1. tuvaletten daha uygun yapan özellik hangisidir?**",
  s=["Sabun ve kâğıt havlu bulunması, zeminin temiz ve kuru olması","Lavabonun daha büyük olması","Duvarların farklı renkte boyanmış olması","Çöp kutusunun kapağının açık olması"],
  cel=[None,"Lavabonun büyüklüğü hijyeni belirlemez; resimlerde fark sabun, havlu ve temizliktedir.",
       "Duvar rengi hijyenle ilgili bir özellik değildir.",
       "Çöp kutusunun açık ya da taşmış olması hijyen açısından bir sorundur; bu 1. tuvalette görülür."],
  coz="1. tuvalette sabunluk boştur, kâğıt havlu yoktur, zemin ıslak ve çöp kutusu taşmıştır. 2. tuvalette sabun ve havlu vardır, zemin temiz ve kurudur, öğrenci ellerini sabunla yıkamaktadır. Temiz tuvaletler öğrencilerin tuvalet ihtiyacını ertelemeden gidermesini kolaylaştırır ve hijyeni sağlar.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Sınıfta \"Su içme alışkanlıklarımız\" üzerine bir tartışma yapıldı.\nAlp: \"Susamadıysak su içmemize gerek yoktur.\"\nBerra: \"Çay ve gazlı içecekler de sıvı olduğu için suyun yerini tamamen tutar.\"\nCan: \"Spor yaptığımız ya da havanın sıcak olduğu günlerde daha çok su içmeliyiz.\"\nDuru: \"Günlük su ihtiyacımızı akşam tek seferde içmemiz yeterlidir.\"\n\n**Tartışmadaki hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
  s=["Can","Alp","Berra","Duru"],
  cel=[None,"Susama, vücudun suya ihtiyacının geç bir işaretidir; susamayı beklemeden su içilmelidir.",
       "Gazlı ve şekerli içecekler suyun yerini tutmaz; susuzluğu gidermek için su tercih edilmelidir.",
       "Su ihtiyacı gün boyunca düzenli aralıklarla karşılanmalıdır; akşam bir anda içmek yeterli değildir."],
  coz="Spor yapılan ya da havanın sıcak olduğu günlerde terle daha çok su kaybedilir; bu suyun yerine konması gerekir. Bu nedenle Can'ın görüşü doğrudur. Alp'in görüşü en yaygın yanılgıdır: susama hissi geç bir uyarıdır ve gün içinde susamayı beklemeden düzenli su içilmelidir.")

t(tip="hata bulma",kalip="görselli",z="zor",g="P19",
  k="Araştırmasının sonuçlarını bir kayıt formuna yazan Ilgın'ın formunda önemli bir eksik bulunuyor.\n\n**Ilgın'ın kayıt formundaki eksik, araştırmasını en çok hangi yönden zayıflatır?**",
  s=["Kaynağın adı yazılmadığı için bilginin nereden alındığı ve güvenilir olup olmadığı kontrol edilemez.",
     "Araştırma sorusu yazılmadığı için neyin araştırıldığı anlaşılamaz.",
     "Bilginin bulunduğu tarih yazılmadığı için bilginin güncelliği bilinemez.",
     "Kullanılan araç belirtilmediği için bilginin hangi yolla toplandığı anlaşılamaz."],
  cel=[None,"Formda araştırma sorusu ('Günde ne kadar su içmeliyim?') yazılmıştır.",
       "Formda bilginin bulunduğu tarih (12 Kasım 2026) yazılmıştır.",
       "Formda kullanılan araç (genel ağ) belirtilmiştir."],
  coz="Formda araştırma sorusu, kullanılan araç, bulunan bilgi ve tarih yazılmış; ancak kaynağın adı ve adresi boş bırakılmıştır. Genel ağda çok sayıda güvenilir ve güvenilmez kaynak bulunur; kaynağı yazılmayan bir bilginin güvenilirliği ve doğruluğu sonradan kontrol edilemez. Bu nedenle bilgi kaydedilirken kaynağı mutlaka belirtilmelidir.")

t(tip="kaynak değerlendirme",kalip="uzun şıklı",z="orta",
  k="Sosyal medyada \"Günde 10 litre su içmek böbrekleri temizler.\" yazan bir paylaşım gören Yağmur, bu bilginin doğru olup olmadığını öğrenmek istiyor.\n\n**Yağmur'un bu bilgiyi doğrulamak için izlemesi gereken en uygun yol aşağıdakilerden hangisidir?**",
  s=["Bilgiyi Sağlık Bakanlığının sitesi gibi güvenilir kaynaklarla karşılaştırmalı, aile hekimi ya da okul hemşiresi gibi bir uzmana danışmalıdır.",
     "Paylaşımın çok beğeni aldığına bakarak bilginin doğru olduğuna karar vermeli ve bilgiyi arkadaşlarıyla hemen paylaşmalıdır.",
     "Aynı paylaşımı yapan başka hesapları bulmalı, paylaşım sayısı çoksa bilgiyi doğru kabul edip defterine kaydetmelidir.",
     "Bilgiyi birkaç gün kendi üzerinde denemeli, kendini iyi hissederse bilginin doğru olduğu sonucuna varmalıdır."],
  cel=[None,"Beğeni sayısı bir bilginin bilimsel olarak doğru olduğunu göstermez.",
       "Aynı bilginin çok kişi tarafından paylaşılması, onu doğrulamaz; kaynakların güvenilir olması gerekir.",
       "Sağlıkla ilgili bir bilgiyi kendi üzerinde denemek tehlikeli olabilir ve bilimsel bir doğrulama yolu değildir."],
  coz="Bir bilgiyi doğrulamak için onu güvenilir kaynaklarla karşılaştırmak ve alanında uzman bir kişiye danışmak gerekir. Resmî sağlık kurumlarının siteleri ile aile hekimi ya da okul hemşiresi bu konuda güvenilir başvuru noktalarıdır. Beğeni ya da paylaşım sayısı ise bir bilginin doğruluğunu göstermez.")

t(tip="kaynak değerlendirme",kalip="görselli",z="zor",g="P20",
  k="Defne, boşaltım sisteminin sağlığıyla ilgili üç konuyu iki farklı kaynaktan araştırdı ve kaynakların verdiği bilgileri bir tabloda karşılaştırdı.\n\n**Defne'nin tablosuna göre bir sonraki adımda yapması gereken en uygun işlem hangisidir?**",
  s=["Çelişen bilgileri üçüncü bir güvenilir kaynakla ya da bir sağlık uzmanıyla doğrulayıp doğrulanan bilgileri kaydetmek",
     "İki kaynaktaki bilgilerin hepsini, birbiriyle çelişseler de aynı kayıt tablosuna yazmak",
     "Sosyal medya paylaşımı daha yeni olduğu için yalnız o kaynaktaki bilgileri kaydetmek",
     "Kaynaklar birbiriyle çeliştiği için bu konuyu araştırmaktan vazgeçmek"],
  cel=[None,"Çelişen bilgiler doğrulanmadan kaydedilirse hangisinin doğru olduğu belirsiz kalır.",
       "Bir kaynağın yeni olması güvenilir olduğunu göstermez; paylaşımın yazarı ve dayanağı belli değildir.",
       "Kaynakların çelişmesi araştırmayı bırakmak için değil, bilgiyi doğrulamak için bir nedendir."],
  coz="Tabloda üç konuda da iki kaynak birbiriyle çelişmektedir. Ders kitabındaki bilgiler bilimsel olarak doğru olsa da Defne, çelişen bilgileri üçüncü bir güvenilir kaynakla ya da bir sağlık uzmanıyla doğrulamalı, ardından doğrulanan bilgileri kaynaklarıyla birlikte kaydetmelidir. Bilgi toplama süreci bulma, doğrulama ve kaydetme basamaklarından oluşur.")

t(tip="neden-sonuç",kalip="görselli",z="kolay",g="P21",
  k="Akşam yemeğinde babasının çorbayı tadına bakmadan tuzladığını gören Yusuf, babasını uyarmak istedi.\n\n**Yusuf'un babasını uyarırken kullanabileceği en uygun gerekçe hangisidir?**",
  s=["Fazla tuz tüketmek, böbreklerin fazla tuzu atmak için daha çok çalışmasına yol açar.",
     "Tuz, çorbanın içindeki suyu buharlaştırarak yemeği bozar.",
     "Tuz yalnız diş sağlığını etkiler, boşaltım sistemiyle bir ilgisi yoktur.",
     "Tuzlu yiyecekler idrar kesesini büyüterek daha çok idrar depolanmasını sağlar."],
  cel=[None,"Tuzun çorbadaki suyu buharlaştırması söz konusu değildir; bu gerekçe sağlıkla da ilgili değildir.",
       "Vücuttaki fazla tuz böbreklerle atılır; tuz boşaltım sistemini doğrudan ilgilendirir.",
       "Tuz idrar kesesini büyütmez; fazla tuz böbreklerin işini zorlaştırır."],
  coz="Vücuda fazla tuz alındığında böbrekler bu fazlalığı idrarla atmak için daha çok çalışır. Yemeklere tadına bakmadan tuz eklemek gereğinden fazla tuz tüketilmesine yol açar. Bu nedenle Yusuf'un gerekçesi, fazla tuzun böbreklerin işini zorlaştırması olmalıdır.")

CIZ["P71"]=yatay_cubuk(["Zeytin","Beyaz peynir","Çorbaya eklenen tuz","Ekmek","Turşu","Cips"],[1.2,0.8,1.5,0.9,1.4,0.7],"Bir günde alınan tuz (g)",renk="#ffcc80",xlim=(0,2))
t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P71",kurgu="KG13",islev="Öğrenci yiyeceklerden alınan tuz miktarlarını yalnız görselden alır.",
  k="Diyetisyen, bir yetişkinin günde en fazla 5 g tuz almasını öneriyor. Bir gün boyunca yediklerini kaydeden Aşçı Hasan Usta, aldığı tuzu hesaplayıp grafiğini çizdi. Hasan Usta, alışkanlıklarından yalnız birini değiştirerek öneriye uymak istiyor.\n\n**Hasan Usta bunun için hangi değişikliği yapmalıdır?**",
  s=["Çorbayı tuz eklemeden pişirmek","Öğünlerden turşuyu çıkarmak","Kahvaltıda zeytin yememek","Atıştırmalık olarak cips yememek"],
  cel=[None,"Toplamı 6,5 g bulur ama kalan tuzu hesaplamaz: 6,5 − 1,4 = 5,1 g ile sınır yine aşılır.",
       "Her gün yenen yiyeceği çıkarmanın yeteceğini düşünür; 6,5 − 1,2 = 5,3 g tuz kalır.",
       "En sağlıksız bulduğu yiyeceği çıkarır; cipsteki tuz yalnız 0,7 g olduğundan 5,8 g kalır."],
  coz="Grafikteki değerlerin toplamı 1,2 + 0,8 + 1,5 + 0,9 + 1,4 + 0,7 = 6,5 gramdır. Öneriye uymak için en az 6,5 − 5 = 1,5 g azaltma gerekir. Tek değişiklikle bunu sağlayan, çorbaya eklenen 1,5 g tuzdur; toplam 5,0 grama iner. Tuz azaldığında böbreklerin vücuttan uzaklaştırması gereken fazla tuz da azalır.")


t(tip="deney tasarımı",kalip="bağlam",z="orta",
  k="Sena, okulundaki öğrencilerin su içme alışkanlıklarını belirlemek için bir anket hazırlıyor. Sena, spor yapan öğrencilerin spor yapmayanlara göre daha çok su içip içmediğini öğrenmek istiyor.\n\n**Sena'nın bu amaçla anketine eklemesi gereken iki soru hangi seçenekte birlikte verilmiştir?**",
  s=["\"Haftada kaç gün spor yapıyorsun?\" ve \"Günde kaç bardak su içiyorsun?\"",
     "\"En sevdiğin spor hangisi?\" ve \"En sevdiğin içecek hangisi?\"",
     "\"Haftada kaç gün spor yapıyorsun?\" ve \"Kaç kardeşin var?\"",
     "\"Günde kaç bardak su içiyorsun?\" ve \"Günde kaç saat ekran başındasın?\""],
  cel=[None,"Sevilen spor ve içecek, spor yapma sıklığını ve içilen su miktarını ölçmez.",
       "Kardeş sayısı Sena'nın araştırdığı ilişkiyle ilgili değildir; içilen su sorulmamıştır.",
       "Ekran süresi başka bir değişkendir; spor yapma durumu sorulmamıştır."],
  coz="Sena iki değişken arasındaki ilişkiyi araştırmaktadır: spor yapma durumu ve içilen su miktarı. Anketteki sorular bu iki değişkeni ölçülebilir biçimde sormalıdır. 'Haftada kaç gün spor yapıyorsun?' ve 'Günde kaç bardak su içiyorsun?' soruları sayısal cevaplar verdiği için karşılaştırma yapmayı da kolaylaştırır.")

GEM["P72"]=("Single top-view illustration of a kitchen counter with a pot of vegetable soup in the middle and four clearly separate small groups of ingredients around it. Upper left: a halved lemon, a sprig of fresh mint and a small heap of dried thyme on a wooden board. Upper right: an open glass jar of pickled cucumbers in cloudy brine. Lower left: a bowl of black olives covered with visible coarse salt crystals. Lower right: a block of white cheese standing in salty brine in a glass dish. "+_ISARET+" Place a star pointing at the lemon-and-herbs group, a triangle pointing at the pickle jar, a circle pointing at the olives, and a square pointing at the cheese. No people. No text, letters, numbers or logos.",[])
t(tip="karar-tercih",kalip="görselli",z="kolay",g="P72",kurgu="KG8",islev="Öğrenci malzeme gruplarının neler olduğunu yalnız görselden alır.",
  k="Dedesinin doktoru, böbreklerini korumak için yemeklerdeki tuzu azaltmasını istedi. Rüzgâr, dedesinin çorbasını tuz koymadan pişirdi. Şimdi tuz miktarını artırmadan çorbaya lezzet verecek bir malzeme grubu seçecek.\n\n**Rüzgâr'ın seçmesi gereken malzeme grubu hangi işaretle gösterilmiştir?**",
  s=["Yıldız","Üçgen","Daire","Kare"],
  cel=[None,"Turşuyu sebze olduğu için uygun bulur; turşu tuzlu suda bekletilir ve çorbaya tuz ekler.",
       "Zeytini bitkisel ve doğal olduğu için seçer; sofralık zeytin tuzlanarak hazırlanır.",
       "Peynirin besleyici olmasına bakar; salamura peynir tuzlu suda bekletildiğinden tuz miktarını artırır."],
  coz="Aranan malzemenin iki koşulu sağlaması gerekir: çorbaya lezzet vermeli ve tuz eklememelidir. Turşu, zeytin ve salamura peynir lezzet verir ama üçü de tuzla hazırlanır; çorbadaki tuzu artırırlar. Limon, nane ve kekik ise tuz eklemeden lezzet katar. Bu grup yıldızla gösterilmiştir.")


t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P24",
  k="Fen kulübü, 30 kişilik bir sınıfta öğrencilere günde kaç bardak su içtiklerini sordu ve cevapları sütun grafiğine aktardı.\n\n**Sütun grafiğine göre günde en fazla 4 bardak su içen öğrenci sayısı kaçtır?**",
  s=["12","9","3","22"],
  cel=[None,"Yalnız 3-4 bardak içenler sayılmıştır; 0-2 bardak içen 3 öğrenci de eklenmelidir.",
       "Yalnız 0-2 bardak içen öğrenciler sayılmıştır.",
       "\"En fazla 4\" sınırına 5-6 bardak içenleri de katar ve 3 + 9 + 10 = 22 der."],
  coz="Günde en fazla 4 bardak su içen öğrenciler 0-2 bardak (3 öğrenci) ve 3-4 bardak (9 öğrenci) gruplarındadır; toplam 12 öğrencidir. Bu, sınıfın beşte ikisinin az su içtiğini gösterir. Fen kulübü bu sonuca göre sınıfta su içmeyi özendiren bir çalışma başlatabilir.",kurgu="KG3",islev="Öğrenci su miktarına göre öğrenci sayısı bilgisini yalnız görselden alır.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",sira=True,dogru="I ve III",
  k="Bilgi toplama sürecini anlatan rehber öğretmen Gül Hanım, öğrencilerine şunları söyledi:\nI. Alan uzmanıyla görüşme, bilgiye ulaşmak için kullanılabilecek araçlardan biridir.\nII. Bir bilgi birçok sosyal medya hesabında paylaşılmışsa doğru olduğu kesindir.\nIII. Doğrulanan bilgiler, kaynaklarıyla birlikte kaydedilmelidir.\n\n**Gül Hanım'ın söylediklerinden hangileri doğrudur?**",
  s=ONC2,
  cel=["II yanlıştır; paylaşım sayısı bir bilginin doğru olduğunu göstermez.",None,
       "II yanlıştır; ayrıca I doğru olduğu hâlde bu seçenekte yer almaz.",
       "II yanlıştır; çok paylaşılan bir bilgi de güvenilir kaynaklarla doğrulanmalıdır."],
  coz="Alan uzmanıyla görüşme; basılı kaynaklar ve güvenilir genel ağ adresleri gibi bilgiye ulaşmak için kullanılan araçlardandır (I). Doğrulanan bilgiler kaynaklarıyla birlikte kaydedilmelidir; böylece sonradan kontrol edilebilir (III). Bir bilginin çok paylaşılması doğru olduğunu göstermez, bu yüzden II yanlıştır. 'I, II ve III' çeldiricisi, paylaşım sayısını güvenilirlik ölçütü sanan öğrenciyi yakalar.")

GEM["P73"]=("Single winter scene at a ski slope: a middle-school girl on skis has stopped to rest halfway down a sunny snowy slope. Her thick jacket is unzipped, there are visible sweat drops on her forehead and a clear white cloud of breath in front of her mouth. In the open side pocket of her backpack there is a transparent water bottle that is completely full and still sealed. Other skiers are small in the background. No text, letters, numbers or logos.",[])
t(tip="neden-sonuç",kalip="görselli",z="orta",g="P73",kurgu="KG15",islev="Öğrenci kayakçının vücudundan su kaybettiğini gösteren ipuçlarını yalnız görselden alır.",
  k="Kayak merkezinde sabahtan beri kayan Lale, \"Hava çok soğuk, su içmeme gerek yok.\" diyerek öğleye kadar su içmedi. Antrenörü, Lale'nin molada çizilen görünümündeki ipuçlarına dayanarak ona su içmesini söyledi.\n\n**Antrenörün bu uyarısının nedeni aşağıdakilerden hangisidir?**",
  s=["Lale'nin soğukta da ter ve solukla su kaybetmesi","Lale'nin soğukta böbreklerinin su üretememesi","Lale'nin ısınmak için bol suya gereksinim duyması","Lale'nin içtiği suyun tamamını solukla vermesi"],
  cel=[None,"Böbrekleri su üreten organ sanır; böbrekler kanı süzer, su üretmez.",
       "Suyun görevini ısıtmak olarak düşünür; uyarının nedeni ısınmak değil kaybedilen suyu yerine koymaktır.",
       "Solukla su kaybını doğru fark eder ama abartır; suyun bir bölümü ter ve idrarla da atılır."],
  coz="Resimde Lale'nin alnındaki ter damlaları ve ağzından çıkan buğu, soğuk havada da vücuttan su çıktığını gösterir. Şişesinin hiç açılmamış olması bu suyun yerine konmadığını anlatır. Su kaybı karşılanmazsa böbrekler atıkları daha az suyla uzaklaştırmak zorunda kalır. Bu yüzden soğuk havada spor yaparken de düzenli su içilmelidir.")


CIZ["P74"]=cubuk(["Hiç","Bir kez","İki kez","Üç ya da\ndaha çok"],[3,8,9,6],"Öğrenci sayısı",renk="#90caf9",ylim=(0,12))
t(tip="hata bulma",kalip="grafikli",z="zor",g="P74",kurgu="KG6",islev="Öğrenci her gruptaki öğrenci sayısını yalnız görselden alır.",
  k="Pelin, 30 arkadaşına okulda günde kaç kez tuvalete gittiklerini sordu ve cevapları bir çubuk grafiğe aktardı. Aktarırken çubuklardan yalnız birini yanlış yükseklikte çizdi. Defterinde şu notlar vardı: \"Hiç gitmeyenler ankete katılanların onda biri. En kalabalık grup, iki kez gidenler.\"\n\n**Pelin'in yanlış çizdiği çubuk ve olması gereken değer hangi seçenekte verilmiştir?**",
  s=["İki kez – 13","Bir kez – 12","Üç ya da daha çok – 10","Hiç – 7"],
  cel=[None,"Eksik 4 kişiyi ikinci en uzun çubuğa ekler; bu durumda en kalabalık grup bir kez gidenler olur.",
       "Eksik 4 kişiyi son çubuğa ekler; 10 kişi, iki kez gidenlerin 9 kişisini geçer ve not yanlış çıkar.",
       "Yalnız ikinci notu denetler; hiç gitmeyenler 7 kişi olsaydı 30 kişinin onda biri olmazdı."],
  coz="Grafikteki değerlerin toplamı 3 + 8 + 9 + 6 = 26'dır; ankete 30 öğrenci katıldığına göre bir çubuk 4 eksik çizilmiştir. Hiç gitmeyenler 30'un onda biri, yani 3 kişidir; bu çubuk doğrudur. 4 kişi \"bir kez\" ya da \"üç ya da daha çok\" çubuğuna eklenirse (12 ya da 10) en kalabalık grup iki kez gidenler olmaz. Bu yüzden yanlış çubuk iki kez gidenlerindir; değeri 9 + 4 = 13 olmalıdır.")


t(tip="varsayım",kalip="bağlam",z="zor",
  k="Sınıfta \"Bir öğrenci bir hafta boyunca ihtiyacından çok daha az su içerse ne olur?\" sorusu tartışıldı. Öğretmen, öğrencilerden boşaltım sistemiyle ilgili bilgilerini kullanmalarını istedi.\n\n**Bu varsayıma göre gözlenmesi beklenen değişim aşağıdakilerden hangisidir?**",
  s=["İdrar miktarı azalır ve rengi koyulaşır; böbrekler atıkları daha az suyla atmak zorunda kalır.",
     "İdrar miktarı artar ve rengi açılır; böbrekler daha rahat çalışır.",
     "İdrar miktarı değişmez; böbrekler eksik suyu vücuttaki tuzdan üretir.",
     "Böbrekler tamamen durur; atıkların tamamı ter yoluyla atılmaya başlar."],
  cel=[None,"Az su içildiğinde idrar artmaz; vücut suyu korumak için daha az su içeren idrar oluşturur.",
       "Böbrekler tuzdan su üretemez; idrar miktarı içilen sudan etkilenir.",
       "Böbrekler durmaz; ayrıca deri atıkların yalnız küçük bir kısmını atabilir."],
  coz="Vücuda az su girdiğinde böbrekler vücuttaki suyu korumak için daha az su içeren idrar oluşturur; idrar azalır ve koyulaşır. Atıkların daha az suyla uzaklaştırılması böbreklerin işini zorlaştırır. Bu nedenle su ihtiyacı her gün düzenli olarak karşılanmalıdır.")

GEM["P75"]=("Two equal panels side by side, each showing the empty office desk of a different person at the end of the working day, same desk type, evening light, nobody present. Panel 1: a large transparent water bottle that is almost empty, a drinking glass with a little water, an apple core on a small plate, walking shoes under the desk. Panel 2: an identical large transparent water bottle that is completely full and still sealed, two empty crumpled salty snack bags with crumbs, two empty plain soft-drink cans, a game controller lying in front of the monitor. No people. No text, letters, numbers, logos or brand marks; leave an empty band under the panels.",["1. masa","2. masa"])
t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P75",kurgu="KG3",islev="Öğrenci masalardaki su, yiyecek ve içecek izlerini yalnız görselden alır.",
  k="Bir ofiste sağlıklı yaşam çalışması yapan Efe, mesai bitince iki çalışanın masasını olduğu gibi çizdi. Çalışanları gün içinde görmediği için yalnız masalarda gördüklerinden çıkarım yapacak.\n\n**Efe'nin çizimdeki ipuçlarına dayanarak yapabileceği çıkarım hangisidir?**",
  s=["2. masadaki kişi gün içinde şişesindeki suyu içmemiştir.","2. masadaki kişinin böbrekleri görevini yapamamaktadır.","1. masadaki kişi gün boyunca hiç tuz almamıştır.","1. masadaki kişi tuvalet ihtiyacını hiç ertelememiştir."],
  cel=[None,"Uygun olmayan alışkanlıktan doğrudan organın bozulduğu sonucunu çıkarır; masada bunu gösteren bir ipucu yoktur.",
       "Tuzlu paket görmeyince tuz alınmadığını varsayar; kişinin öğünlerde ne yediği çizimden bilinemez.",
       "Suyun içilmiş olmasını tuvalet alışkanlığına genişletir; çizimde bununla ilgili bir ize rastlanmaz."],
  coz="Çıkarımın çizimdeki bir ipucuna dayanması gerekir. 2. masadaki su şişesi dolu ve kapağı açılmamıştır; bu yüzden kişinin bu şişeden su içmediği söylenebilir. Böbreklerin çalışması, gün boyunca alınan tuz ya da tuvalet alışkanlığı masadaki eşyalardan anlaşılamaz; bunlar için ayrı bilgi toplanmalıdır.")


t(tip="hata bulma",kalip="uzun şıklı",z="zor",
  k="Sağlık kulübü bültenine yazı hazırlayan Hira'nın metnindeki cümlelerden biri bilimsel olarak hatalıdır:\n(1) Yeterli su içmek, böbreklerin atıkları vücuttan uzaklaştırmasını kolaylaştırır. (2) Susama hissi vücudun suya ihtiyaç duyduğunun geç bir işaretidir; bu yüzden susamayı beklemeden su içilmelidir. (3) Gazlı ve şekerli içecekler suyun yerini tutar, bu yüzden su yerine tüketilebilir. (4) Spor yaparken terle kaybedilen su yerine konmalıdır.\n\n**Hira'nın metnindeki hatalı cümle ve doğru düzeltmesi hangi seçenekte verilmiştir?**",
  s=["3. cümle; gazlı ve şekerli içecekler suyun yerini tutmaz, susuzluğu gidermek için su tercih edilmelidir.",
     "1. cümle; yeterli su içmek böbreklerin çalışmasını yavaşlattığı için gün içinde az su içilmelidir.",
     "2. cümle; susama hissi ortaya çıkmadan içilen su vücuda gereksiz yük bindirdiği için beklenmelidir.",
     "4. cümle; spor sırasında içilen su böbrekleri zorladığı için su ancak antrenmandan sonra içilmelidir."],
  cel=[None,"Yeterli su içmek böbreklerin çalışmasını yavaşlatmaz, kolaylaştırır; 1. cümle doğrudur.",
       "Susama geç bir işarettir; susamayı beklemeden düzenli su içmek doğrudur.",
       "Spor sırasında kısa molalarda su içmek, terle kaybedilen suyu yerine koymak için uygundur."],
  coz="Gazlı ve şekerli içecekler sıvı olsa da suyun yerini tutmaz; susuzluğu gidermek için su tercih edilmelidir. Bu nedenle Hira'nın 3. cümlesi hatalıdır. Diğer cümleler doğrudur ve onlar için önerilen 'düzeltmeler' doğru bilgiyi bozmaktadır. Soru, hatayı bulmanın yanında doğru düzeltmeyi seçmeyi de gerektirir.")

t(tip="hipotez sınama",kalip="grafikli",z="zor",g="P28",
  k="Okul sağlık kulübü, kantinde bir ay boyunca \"Su iç, tuzu azalt\" kampanyası yürüttü. Kulüp, \"Kampanya, öğrencilerin tuzlu atıştırmalık ve gazlı içecek yerine su ve meyve tercih etmesini sağlar.\" hipotezini sınamak için kampanyadan önceki ve sonraki ayın satışlarını karşılaştırdı.\n\n**Sütun grafiğindeki veriler ve hipotez için aşağıdakilerden hangisi söylenebilir?**",
  s=["Veriler hipotezi destekler; ancak iki ay arasındaki hava sıcaklığı gibi başka etkenler de satışları etkilemiş olabilir.",
     "Veriler hipotezi destekler ve kampanyanın satışları değiştiren tek etken olduğunu kesin olarak kanıtlar.",
     "Şişe su satışı kampanyadan sonra azaldığı için veriler hipotezle çelişir.",
     "Meyve satışı değişmediği için veriler hipotezi desteklemez."],
  cel=[None,"Önce-sonra karşılaştırması tek başına kesin kanıt sağlamaz; mevsim gibi başka etkenler kontrol edilmemiştir.",
       "Şişe su satışı 80'den 140'a artmıştır.",
       "Meyve satışı 40'tan 75'e artmıştır."],
  coz="Kampanyadan sonra cips (120'den 70'e) ve gazlı içecek (100'den 60'a) satışı azalmış, şişe su (80'den 140'a) ve meyve (40'tan 75'e) satışı artmıştır; veriler hipotezi destekler. Ancak iki ay arasında hava sıcaklığı gibi başka etkenler de değişmiş olabilir; bu yüzden sonuç kesin bir kanıt sayılmaz. 'Kesin olarak kanıtlar' çeldiricisi, desteklemek ile kanıtlamayı karıştıran öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P29",
  k="Okul koridorundaki su sebilinin bir haftadır bozuk olduğunu fark eden öğrenci temsilcisi Kuzey, bu durumla ilgili ne yapacağını düşünüyor.\n\n**Kuzey'in boşaltım sisteminin sağlığını da göz önünde bulundurarak yapacağı en uygun davranış hangisidir?**",
  s=["Durumu okul yönetimine bildirmek ve sorun giderilene kadar öğrencilere evden su şişesi getirmelerini önermek",
     "Sebil onarılana kadar öğrencilere kantinden gazlı içecek almalarını önermek",
     "Sebil bozuk olduğu için okulda bir süre su içilmemesinin sakıncası olmadığını söylemek",
     "Sebilin kapağını açarak onu kendi başına onarmaya çalışmak"],
  cel=[None,"Gazlı içecekler suyun yerini tutmaz.",
       "Okul gününün tamamında su içmemek vücudun susuz kalmasına yol açar.",
       "Elektrikli bir cihazı kendi başına onarmaya çalışmak güvenli değildir; sorun yetkililere bildirilmelidir."],
  coz="Öğrencilerin okulda gün boyu suya ulaşabilmesi boşaltım sisteminin sağlığı için önemlidir. Kuzey, sorunu çözebilecek kişilere, yani okul yönetimine bildirmeli ve bu süre içinde öğrencilerin su ihtiyacını karşılayabilecekleri bir çözüm önermelidir. Gazlı içecek önermek ya da su içmeyi ertelemek doğru değildir.")

t(tip="olumsuz kök",kalip="uzun şıklı",z="orta",
  k="Araştırma sonuçlarını kaydetmeyi öğrenen Mina'ya öğretmeni bazı öneriler verdi; Mina da bu önerileri bir listeye yazdı.\n\n**Aşağıdakilerden hangisi bilgi kaydetme sürecinde doğru bir uygulama değildir?**",
  s=["Doğrulanmamış bilgileri, doğrulanmış bilgilerle ayırt etmeden aynı listeye yazmak",
     "Her bilginin yanına kaynağının adını ve bilgiye ulaşılan tarihi yazmak",
     "Bilgileri konu başlıklarına göre bir tablo hâlinde düzenleyerek kaydetmek",
     "Uzmanla yapılan görüşmede alınan notları görüşmenin tarihiyle birlikte saklamak"],
  cel=[None,"Kaynağın ve tarihin yazılması bilginin sonradan kontrol edilebilmesini sağlar; doğru bir uygulamadır.",
       "Bilgileri başlıklara göre düzenlemek kaydı okunur ve kullanışlı yapar; doğru bir uygulamadır.",
       "Görüşme notlarının tarihiyle saklanması bilgiyi belgelemenin doğru bir yoludur."],
  coz="Bilgi kaydetmenin amacı, doğrulanan bilgilerin kaynaklarıyla birlikte düzenli biçimde saklanmasıdır. Doğrulanmamış bir bilgi, doğrulanmış bilgilerle aynı listeye ayırt edilmeden yazılırsa yanlış bilginin doğruymuş gibi kullanılmasına yol açabilir. Diğer üç uygulama, bilginin kontrol edilebilir ve düzenli kaydedilmesini sağlar.")

t(tip="karşılaştırma",kalip="görselli",z="zor",g="P30",
  k="Sağlıklı yaşam haftasında üç arkadaş, boşaltım sistemlerini ne kadar koruduklarını görmek istedi. Günlük ve haftalık alışkanlıklarını aynı tabloya yazıp birbirlerine öneri verdiler.\n\n**Tablodaki verilere göre aşağıdaki değerlendirmelerden hangisi doğrudur?**",
  s=["Cem yeterli su içse de tuzlu atıştırmalık tüketimini azaltmalıdır; Barış ise su, ekran ve spor alışkanlıklarının tümünü değiştirmelidir.",
     "Ayşe'nin alışkanlıkları, üç öğrenci içinde boşaltım sisteminin sağlığı açısından en az uygun olanıdır.",
     "Cem'in alışkanlıklarında boşaltım sisteminin sağlığı açısından değiştirmesi gereken hiçbir şey yoktur.",
     "Barış'ın yalnız ekran süresini azaltması, boşaltım sisteminin sağlığı için yeterlidir."],
  cel=[None,"Ayşe en çok su içen, tuzlu atıştırmalığı en az tüketen, ekran süresi en kısa ve en çok spor yapan öğrencidir.",
       "Cem her gün tuzlu atıştırmalık tüketmektedir; bu alışkanlık böbreklerin işini zorlaştırır.",
       "Barış günde yalnız 3 bardak su içmekte, her gün tuzlu atıştırmalık tüketmekte ve hiç spor yapmamaktadır."],
  coz="Ayşe'nin alışkanlıkları en uygun olanıdır. Cem yeterli su içmekte ve spor yapmaktadır ama her gün tuzlu atıştırmalık tüketmektedir. Barış az su içmekte, her gün tuzlu atıştırmalık tüketmekte, günde 5 saat ekran başında kalmakta ve hiç spor yapmamaktadır. Bu nedenle Barış'ın birden çok alışkanlığını birlikte değiştirmesi gerekir.",kurgu="KG8",islev="Öğrenci öğrencilerin alışkanlıkları bilgisini yalnız görselden alır.")

t(tip="gözlem yorumlama",kalip="görselli",z="orta",g="P31",
  k="Bayram ziyaretinde misafir olarak gittiği evde Yiğit, kurulan akşam sofrasını dikkatle inceledi. Sofra yukarıdan resimlendi.\n\n**Resimdeki sofra boşaltım sisteminin sağlığı açısından değerlendirildiğinde en belirgin sorun hangisidir?**",
  s=["Tuzlu yiyeceklerin çok, suyun ise çok az olması","Sofrada yalnız süt ürünlerinin bulunması","Yiyeceklerin büyük bölümünün şekerli olması","Tabak sayısının kişi sayısından az olması"],
  cel=[None,"Sofrada peynirin yanında turşu, zeytin ve kraker de vardır; sofra yalnız süt ürünlerinden oluşmaz.",
       "Sofradaki turşu, zeytin, peynir ve kraker tuzlu yiyeceklerdir; şekerli değildir.",
       "Sofrada dört tabak bulunmaktadır; asıl sorun tabak sayısı değil, yiyeceklerin tuzlu olmasıdır."],
  coz="Sofrada turşu, zeytin, beyaz peynir, tuzlu kraker ve tuzluk bulunmakta; dört kişilik sofrada yalnız bir bardak su yer almaktadır. Fazla tuz böbreklerin işini zorlaştırır, tuzlu yiyecekler susuzluğu da artırır. Bu yüzden sofranın en belirgin sorunu tuzlu yiyeceklerin çok, suyun ise az olmasıdır.")

t(tip="deney tasarımı",kalip="bağlam",z="zor",
  k="Okul hemşiresi Neslihan Hanım, telefonlarına su içme hatırlatıcısı kuran öğrencilerin daha çok su içip içmediğini araştırmak istiyor. Bunun için gönüllü 40 öğrenciyi iki gruba ayırdı.\n\n**Neslihan Hanım'ın kuracağı deney düzeneği için aşağıdakilerden hangisi doğru bir planlamadır?**",
  s=["Bir gruba hatırlatıcı kurdurup diğerine kurdurmamak; grupların yaşını, etkinliğini ve suya ulaşımını benzer tutup içilen suyu aynı yöntemle ölçmek",
     "İki gruba da hatırlatıcı kurdurmak ve iki gruptan hangisinin daha çok su içtiğine bakmak",
     "Hatırlatıcı kurulan gruba spor yaptırıp diğer grubu sınıfta tutmak ve iki grubun içtiği suyu karşılaştırmak",
     "Yalnız hatırlatıcı kurulan grubun içtiği suyu ölçmek ve sonucu tüm okula genellemek"],
  cel=[None,"İki gruba da hatırlatıcı kurulursa hatırlatıcının etkisi karşılaştırılamaz.",
       "Spor yapma da içilen suyu etkiler; iki değişken birlikte değiştirilirse etkiler ayırt edilemez.",
       "Karşılaştırma grubu olmadan hatırlatıcının etkisi anlaşılamaz; az sayıda öğrenciyle tüm okula genelleme de yapılamaz."],
  coz="Deneyde bağımsız değişken hatırlatıcının kurulup kurulmamasıdır; bağımlı değişken ise içilen su miktarıdır. Bir grup hatırlatıcı kurmalı, diğer grup karşılaştırma için kurmamalıdır. Yaş, etkinlik düzeyi ve suya ulaşma imkânı gibi içilen suyu etkileyebilecek diğer değişkenler iki grupta benzer tutulmalı, ölçüm de aynı yöntemle yapılmalıdır.")

t(tip="kaynak değerlendirme",kalip="bağlam",z="kolay",kurgu="KG18",
  k="Asya'nın teyzesine telefonla şu ileti geldi: \"Böbreklerinizi üç günde temizleyen bitki çayı! Boşaltım sistemi vücut için çok önemlidir. Kullananlar çok memnun. Son 20 kutu, hemen sipariş verin!\" Asya, iletinin bilgilendirmek için değil satış yapmak için yazıldığını teyzesine göstermek istiyor.\n\n**Asya bunun için iletinin hangi bölümünü göstermelidir?**",
  s=["\"Son 20 kutu, hemen sipariş verin!\"","\"Kullananlar çok memnun.\"","\"Boşaltım sistemi vücut için çok önemlidir.\"","\"Böbreklerinizi üç günde temizleyen bitki çayı!\""],
  cel=[None,"Kanıtsız bir görüşü satışın göstergesi sayar; bu cümle iletinin güvenilirliğini zayıflatır ama bir şey satıldığını söylemez.",
       "İletideki doğru bilgiyi seçer; bu cümle konuyu tanıtır, yazılma amacını göstermez.",
       "Abartılı iddiaya yönelir; iddianın kanıta gereksinimi vardır ama tek başına alışverişe çağırmaz."],
  coz="Bir iletinin amacını, okuyandan ne yapmasını istediği gösterir. \"Son 20 kutu, hemen sipariş verin!\" cümlesi okuyanı aceleyle satın almaya çağırır; bu, satış amacını doğrudan ortaya koyar. Üç günde temizleme ve memnuniyet cümleleri kanıt gösterilmeyen iddialardır. Böyle bir bilgi, güvenilir sağlık kaynaklarından ya da bir uzmandan doğrulanmadan kullanılmamalıdır.")


t(tip="hipotez sınama",kalip="görselli",z="zor",g="P33",
  k="Basketbol takımındaki Taylan, üç antrenman gününe ait verilerini tabloya yazdı. İdrar rengini, okul hemşiresinin gösterdiği açıktan koyuya 1-8 numaralı renk skalasına göre belirledi.\n\n**Taylan'ın tablosundaki verilerle desteklenen hipotez aşağıdakilerden hangisidir?**",
  s=["Terle kaybedilen su yerine konmadığında idrar koyulaşır.",
     "Antrenman süresi arttıkça idrar her zaman koyulaşır.",
     "İçilen su miktarı idrar rengini etkilemez.",
     "Terle kaybedilen su miktarı antrenman süresinden bağımsızdır."],
  cel=[None,"90 dakikalık antrenmanda idrar rengi 2'dir; süre uzun olsa da kaybedilen su yerine konmuştur.",
       "60 dakikalık antrenmanda kaybedilen sudan az su içilmiş ve idrar koyulaşmıştır; içilen su rengi etkilemiştir.",
       "Antrenman süresi 30, 60 ve 90 dakika olduğunda terle kaybedilen su 300, 600 ve 900 mL'dir; süre arttıkça artmıştır."],
  coz="30 ve 90 dakikalık antrenmanlarda terle kaybedilen su kadar su içilmiş ve idrar rengi açık (2) kalmıştır. 60 dakikalık antrenmanda 600 mL su kaybedilmiş ama yalnız 300 mL içilmiş, idrar rengi 5'e koyulaşmıştır. Veriler, terle kaybedilen su yerine konmadığında idrarın koyulaştığı hipotezini destekler.")

t(tip="neden-sonuç",kalip="bağlam",z="kolay",kurgu="KG17",
  k="Defne, yazın öğleden sonraları atıştırmalık olarak tuzlu kraker yerine karpuz ve salatalık yemeye başladı. Annesi bu değişikliğin boşaltım sistemini de desteklediğini söyledi.\n\n**Annesinin bu sözünün gerekçesi aşağıdakilerden hangisidir?**",
  s=["Su oranı yüksek, tuzu az besinlerin seçilmesi","Bu besinlerdeki suyun doğrudan keseye geçmesi","Bu besinlerin böbreğin yerine kanı süzmesi","Bu besinler yenince su içmeye gerek kalmaması"],
  cel=[None,"Besinlerdeki suyun kana karışmadığını düşünür; su önce kana geçer, sonra böbreklerde süzülür.",
       "Besinlerin organların görevini üstlendiğini sanır; kanı süzen organ böbrektir.",
       "Besinlerin su desteğini abartır; sulu besinler katkı sağlar ama su içmenin yerini tutmaz."],
  coz="Karpuz ve salatalığın büyük bölümü sudur ve tuz oranları düşüktür; tuzlu kraker ise vücuda fazladan tuz alınmasına yol açar. Defne bu değişiklikle daha az tuz ve daha çok su almış olur. Böylece böbreklerin uzaklaştırması gereken fazla tuz azalır, atıkların suyla atılması kolaylaşır. Yine de düzenli su içmek gerekir.")


t(tip="görüş değerlendirme",kalip="bağlam",z="orta",kurgu="KG18",
  k="Pazardan turşu alan dört arkadaş, turşunun boşaltım sistemine etkisini konuşuyor.\nOya: \"Turşunun suyu da sudur, içersek su ihtiyacımızı karşılar.\"\nEmre: \"Turşuyu suda bekletmek tuzunun bir bölümünü azaltır ama yine de az yemeliyiz.\"\nNaz: \"Turşudan sonra çok su içersek tuzun böbreklerle işi kalmaz.\"\nCem: \"Turşu sebzeden yapıldığı için tuzu böbreklere yük olmaz.\"\n\n**Bilimsel bilgilere uygun konuşan öğrenci hangisidir?**",
  s=["Emre","Oya","Naz","Cem"],
  cel=[None,"Turşu suyunun çok tuzlu olduğunu atlar; bu sıvı vücuda su kadar fazla tuz da verir.",
       "Suyun tuzu yok ettiğini düşünür; fazla tuzu kandan süzüp idrarla atan yine böbreklerdir.",
       "Besinin kaynağına bakıp eklenen tuzu önemsemez; tuzun böbreklere etkisi hangi besinle alındığına göre değişmez."],
  coz="Suda bekletilen turşunun tuzunun bir bölümü suya geçer; bu yüzden turşu daha az tuzlu olur ama içinde yine tuz kalır. Emre'nin hem azaltma yolunu hem de az yeme gereğini söylemesi doğrudur. Turşu suyu çok tuzludur, su içmek tuzu yok etmez, sebzeye eklenen tuz da böbreklerden atılır; bu nedenle diğer üç görüş yanlıştır.")


t(tip="karar-tercih",kalip="görselli",z="zor",g="P35",
  k="Sıcak bir günde tam gün sürecek bir doğa gezisine çıkacak öğrenciler, su içme planlarını tabloya yazdı.\n\n**Boşaltım sisteminin sağlığı açısından tablodaki planlardan hangisi en uygundur?**",
  s=["L","K","M","N"],
  cel=[None,"K planında toplam 7 bardak su içilse de gün boyu neredeyse hiç su içilmemekte, su akşam bir anda içilmektedir.",
       "M planında susamak beklenmekte ve su yerine gazlı içecek tüketilmektedir.",
       "N planında yalnız öğle yemeğinde içilmekte, içecek olarak da su yerine meyve suyu seçilmektedir."],
  coz="Sıcak bir günde gün boyu terle su kaybedilir; bu su düzenli aralıklarla yerine konmalıdır. L planında her molada su içilmekte ve şişe gün boyunca doldurulmaktadır. K planı en güçlü çeldiricidir: toplam miktar yeterli görünse de öğrenci gün boyunca susuz kalır; su ihtiyacının zamanında karşılanması da önemlidir.")

t(tip="görüş değerlendirme",kalip="uzun şıklı",z="zor",
  k="Sınıf panosundaki \"Teknoloji bağımlılığı boşaltım sisteminin sağlığını nasıl etkiler?\" sorusuna öğrenciler farklı cevaplar yazdı.\n\n**Panodaki cevaplardan hangisi bilimsel olarak en doğrusudur?**",
  s=["Uzun süre ekran başında kalan kişi su içmeyi ve tuvalete gitmeyi erteleyebilir, hareketsiz kalabilir; bu alışkanlıklar boşaltım sisteminin sağlığını olumsuz etkiler.",
     "Ekranlardan yayılan ışık doğrudan böbreklere ulaşarak idrar oluşumunu durdurur; bu yüzden ekran başındayken vücutta hiç idrar oluşmaz.",
     "Teknoloji bağımlılığı yalnız gözleri ve uyku düzenini etkiler; su içme ve tuvalet alışkanlıklarıyla hiçbir ilgisi yoktur.",
     "Ekran başında geçen süre arttıkça vücut daha az atık üretir; bu yüzden boşaltım sistemi daha az çalışır ve dinlenmiş olur."],
  cel=[None,"Ekran ışığı böbreklere ulaşmaz; idrar ekran başında da oluşmaya devam eder.",
       "Teknoloji bağımlılığı göz ve uyku sağlığının yanında su içme, hareket ve tuvalet alışkanlıklarını da etkiler.",
       "Hücreler ekran başında da atık üretir; böbrekler çalışmayı sürdürür."],
  coz="Teknoloji bağımlılığı kişinin ekran başında uzun süre kalmasına yol açar. Bu sırada su içmek ve tuvalete gitmek ertelenebilir, kişi hareketsiz kalır ve çoğu zaman tuzlu atıştırmalıklar tüketilir. Bu alışkanlıklar boşaltım sisteminin sağlığını dolaylı olarak olumsuz etkiler. Diğer cevaplar ekranla böbrekler arasında doğrudan ve bilimsel olmayan bağlar kurar.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P36",
  k="Bir sınıftaki öğrencilerin bir günde tükettiği sıvıların türü belirlendi ve her içeceğin toplam sıvı içindeki payı sütun grafiğine aktarıldı.\n\n**Sütun grafiğine göre bu sınıf için hazırlanacak bilgilendirme afişinin ana mesajı aşağıdakilerden hangisi olmalıdır?**",
  s=["Tüketilen sıvıların yarısından azı sudur; gazlı içecek ve meyve suyu yerine daha çok su tercih edilmelidir.",
     "En çok tüketilen içecek gazlı içecek olduğu için sınıfta su içmeye gerek kalmamıştır.",
     "Tüketilen sıvıların tamamına yakını su olduğu için sınıfın alışkanlığı uygundur.",
     "Çay ve ayranın payı en yüksek olduğu için öncelikle bu içecekler azaltılmalıdır."],
  cel=[None,"En çok tüketilen içecek sudur (% 35); ayrıca gazlı içecek suyun yerini tutmaz.",
       "Suyun payı % 35'tir; tamamına yakını değil, yarısından azıdır.",
       "Çay ve ayranın payı % 10 ile en düşüktür."],
  coz="Grafikte suyun payı % 35'tir; tüketilen sıvıların yarısından azını oluşturur. Gazlı içecek (% 25) ve meyve suyu (% 20) birlikte suyun payını geçmektedir. Şekerli içecekler suyun yerini tutmadığı için afişin ana mesajı, bu içecekler yerine daha çok su içilmesi olmalıdır.")

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

o(tip="örnek olay",z="kolay",kurgu="KG4",
  k="Sınav haftasında kütüphanede çalışan Derin, bir gününü günlüğüne şöyle yazdı:\n08.30 – Kahvaltıda bol zeytin yedim, bir bardak çay içtim.\n09.00-13.00 – Ders çalıştım. 11.00'de tuvalete gitmem gerekti ama yerimi kaptırmamak için bekledim.\n13.00 – Hazır çorba ve gazlı içecekle öğle yemeği yedim.\n13.30-18.00 – Hiç kalkmadan çalıştım.\n18.30 – İdrarımın koyu renkli olduğunu fark ettim.",
  p=[("Derin'in boşaltım sisteminin sağlığını olumsuz etkileyen üç davranışını günlükten yazınız.",
      "Gün boyunca su içmemesi (çay ve gazlı içecekle yetinmesi), tuvalet ihtiyacını iki saat ertelemesi, tuzlu yiyecekler (bol zeytin, hazır çorba) tüketmesi. Uzun süre hareketsiz kalması da kabul edilir.",3,
      "Her doğru davranış 1 puandır; 'ders çalışması' gibi boşaltımla ilgisi kurulmayan cevaplar puan almaz."),
     ("Derin'in idrar renginin koyulaşmasını böbreklerin çalışmasıyla ilişkilendirerek açıklayınız.",
      "Vücuda yeterince su alınmadığı için böbrekler atıkları daha az suyla uzaklaştırır. Aynı atık daha az suda bulunduğundan idrar koyu renkli olur.",3,
      "'Su içmediği için' yazıp idrardaki su ve atık ilişkisini kurmayan öğrenciye 1 puan; ilişkiyi böbrekten söz etmeden kurana 2 puan verilir."),
     ("Derin'in günlüğündeki iki satırı, çalışma süresini kısaltmadan boşaltım sistemini destekleyecek biçimde yeniden yazınız.",
      "Örnek: 09.00-13.00 – Yanımda su şişesiyle çalıştım, saat başı birkaç yudum içtim; 11.00'de kısa bir ara verip tuvalete gittim. 13.00 – Ev yemeği ve ayranla, yanında su içerek öğle yemeği yedim.",4,
      "Her uygun satır 2 puandır; davranışı değiştirip boşaltım sistemiyle ilgisi olmayan bir öneri yazılan satıra 1 puan verilir.")])


o(tip="veri analizi",z="orta",g="P38",
  k="Fen kulübü, 30 kişilik bir sınıfta öğrencilerin günde içtiği su miktarını ve yanlarında su şişesi taşıyıp taşımadıklarını araştırdı. Sonuçlar tabloya yazıldı.",
  p=[("Tabloya göre günde 3 bardak ya da daha az su içen öğrencilerin kaçının su şişesi taşıdığını yazınız. Bu sonucu 7 bardak ve üzeri su içen grupla karşılaştırınız.",
      "Günde 0-3 bardak su içen 8 öğrenciden yalnız 1'i su şişesi taşımaktadır. 7 bardak ve üzeri içen 10 öğrenciden 9'u şişe taşımaktadır. Çok su içen grupta şişe taşıyanlar çok daha fazladır.",4,
      "İki gruptaki sayıları doğru yazıp karşılaştırma cümlesi kurmayan öğrenciye 2 puan; yalnız bir grubu doğru yazan öğrenciye 1 puan verilir."),
     ("Kulüp bu verilere dayanarak \"Su şişesi taşımak, su içmeyi kesin olarak artırır.\" sonucuna varabilir mi? Gerekçenizle açıklayınız.",
      "Kesin olarak varamaz. Veriler şişe taşıma ile çok su içme arasında bir ilişki olduğunu gösterir; ancak su içmeye zaten önem veren öğrenciler şişe taşıyor olabilir. Kesin sonuç için şişe dağıtılan ve dağıtılmayan gruplarla bir deney yapılmalıdır.",3,
      "'Varamaz' cevabını verip ilişki ile neden arasındaki farkı açıklamayan öğrenciye 1 puan; gerekçeyi açıklayıp deney önermeyen öğrenciye 2 puan verilir."),
     ("Kulübün bu araştırmanın sonuçlarını okul panosunda paylaşmadan önce yapması gereken iki işlemi yazınız.",
      "Örnek: Sonuçları ve yorumları fen öğretmeni ya da okul hemşiresiyle kontrol etmek (doğrulamak); verileri, tarihleri ve araştırmayı yapanları belirterek bir tablo ya da grafik hâlinde kaydetmek.",3,
      "Doğrulama ya da kaydetme işlemlerinden yalnız birini yazan öğrenciye 2 puan verilir.")])

o(tip="deney tasarımı",z="zor",
  k="Okul hemşiresi, öğrencilerin sınıfta yeterince su içmediğini fark etti. Sağlık kulübü, \"Sıralarında kendi su şişesi bulunan öğrenciler gün içinde daha çok su içer.\" hipotezini sınamak istiyor. Kulübün elinde 60 su şişesi, ölçekli bir sürahi ve iki 7. sınıf şubesi bulunuyor.",
  p=[("Bu hipotezi sınayacak bir deney tasarlayınız. Deneyin basamaklarını yazınız.",
      "İki şubeden birindeki öğrencilere su şişesi verilir, diğer şubeye verilmez. İki hafta boyunca okul saatlerinde her öğrencinin içtiği su ölçekli sürahi ve şişelerle ölçülüp kaydedilir (şişesi olmayanlar için sebilden alınan bardaklar sayılır). Sonunda iki şubenin günlük ortalama su tüketimi karşılaştırılır.",4,
      "Deney ve karşılaştırma grubunu kurup ölçüm yöntemini yazmayan öğrenciye 2 puan; yalnız 'şişe dağıtılır' diyerek karşılaştırma grubu kurmayan öğrenciye 1 puan verilir."),
     ("Deneyinizdeki bağımsız, bağımlı ve sabit tutulması gereken değişkenleri yazınız.",
      "Bağımsız değişken: sırasında su şişesi bulunup bulunmaması. Bağımlı değişken: gün içinde içilen su miktarı. Sabit tutulacaklar: sınıf düzeyi, ders programı ve beden eğitimi saatleri, ölçüm süresi ve yöntemi, suya ulaşma imkânı.",3,
      "Bağımsız ve bağımlı değişkeni doğru yazıp en az bir sabit değişken yazmayan öğrenciye 2 puan verilir."),
     ("Deney sonunda şişe verilen şubede su tüketiminin arttığı görülürse kulüp bu sonucu okul geneline nasıl duyurabilir? Bir öneri yazınız.",
      "Örnek: Sonuçları grafikle gösteren bir afiş hazırlanıp okul panosuna asılabilir ya da okul radyosunda kısa bir sunum yapılabilir; duyuruda verilerin kaynağı ve tarihi belirtilmelidir.",3,
      "Uygun bir duyuru yolu önerip verilerin kaynağına ya da tarihine değinmeyen öğrenciye 2 puan verilir.")])

o(tip="problem çözme",z="orta",kurgu="KG13",
  k="Yemek kulübünde Burak dört kişilik çorba tarifi yazıyor. Tarifte 6 g sofra tuzu, 5 g tuz içeren bir hazır et suyu tableti ve 1 g tuz içeren peynir var. Kulüp danışmanı, bir yetişkinin günlük toplam tuzunun en fazla 5 g olması gerektiğini hatırlatıyor.",
  p=[("Bir tabak çorbayla alınan tuzu hesaplayınız. Sonucu günlük sınırla karşılaştırınız.",
      "Tarifteki tuz 6 + 5 + 1 = 12 gramdır; bir tabağa 12 ÷ 4 = 3 g düşer. Tek tabak çorba, günlük 5 gramlık sınırın yarısından fazlasını (%60'ını) doldurur.",4,
      "Toplam 12 gramı bulup kişi sayısına bölmeyen öğrenciye 1 puan; 3 gramı bulup sınırla karşılaştırmayan öğrenciye 3 puan verilir."),
     ("Her gün fazla tuz alınmasının böbreklerin çalışmasını nasıl etkileyeceğini açıklayınız.",
      "Fazla tuz kana geçer; böbrekler bu tuzu süzüp idrarla atmak için daha çok çalışır ve bunun için daha fazla suya gereksinim duyulur.",3,
      "'Böbrekler yorulur' yazıp fazla tuzun kandan süzülerek atıldığını belirtmeyen öğrenciye 1 puan verilir."),
     ("Tarifi, bir tabaktaki tuz 1 gramı geçmeyecek biçimde değiştiriniz. Değişikliğinizin yettiğini işlemle gösteriniz.",
      "Örnek: Tablet çıkarılıp sofra tuzu 3 grama indirilir, lezzet limon ve naneyle artırılır. Toplam tuz 3 + 1 = 4 g olur; bir tabağa 4 ÷ 4 = 1 g düşer.",3,
      "Uygun bir değişiklik önerip işlemle göstermeyen öğrenciye 1 puan; işlemi doğru olup toplamı 4 gramın üzerinde bırakan öğrenciye 2 puan verilir.")])


o(tip="kaynak değerlendirme",z="orta",g="P40",
  k="\"Böbreklerimizi koruyalım\" konulu bir afiş hazırlayacak olan Nisa, bilgi toplamak için kullanabileceği araçları bir tabloda karşılaştırdı.",
  p=[("Tablodaki araçların her birinin bir üstün yönünü yazınız.",
      "Basılı kaynak: yazarı ve yayınevi belli olduğu için güvenilirdir. Genel ağ (resmî siteler): bilgiye hızlı ulaşılır ve güncel olabilir. Alan uzmanı: sorulara doğrudan ve konuya özel cevap verebilir.",3,
      "Her doğru üstün yön 1 puandır; genel ağ için yalnız 'her şey var' yazan öğrenciye bu bölümden puan verilmez."),
     ("Nisa genel ağda bulduğu bir bilginin doğru olup olmadığını nasıl kontrol edebilir? İki yol yazınız.",
      "Bilgiyi ders kitabı gibi basılı bir kaynakla ya da başka bir resmî kurum sitesiyle karşılaştırabilir; bilgiyi aile hekimine ya da okul hemşiresine danışabilir. Sitenin hangi kuruma ait olduğunu ve yayın tarihini kontrol edebilir.",4,
      "Bir doğrulama yolu yazan öğrenciye 2 puan; beğeni ya da paylaşım sayısına bakmayı doğrulama yolu olarak yazan öğrenciye o bölüm için puan verilmez."),
     ("Nisa'nın doğruladığı bilgileri kaydetmek için kullanabileceği bir kayıt tablosunun sütun başlıklarını yazınız.",
      "Örnek: Bilgi, kaynağın adı ve adresi, bilgiye ulaşılan tarih, doğrulandığı ikinci kaynak ya da uzman.",3,
      "Bilgi ve kaynak sütunlarını yazıp tarih ya da doğrulama sütununu unutan öğrenciye 2 puan verilir.")])

o(tip="tasarım",z="zor",
  k="Okulda \"Boşaltım Sistemi Sağlığı Haftası\" düzenlenecek. 7. sınıf öğrencilerinden, okul girişine asılacak bir afiş tasarlamaları ve afişin etkili olup olmadığını ölçmeleri isteniyor. Öğrencilerin hastalık adı kullanmadan, sağlıklı davranışları öne çıkarmaları bekleniyor.",
  p=[("Afişte yer alması gereken dört sağlıklı davranışı yazınız ve her birinin boşaltım sistemiyle ilişkisini kısaca açıklayınız.",
      "Gün boyu düzenli su içmek (böbreklerin atıkları uzaklaştırmasını kolaylaştırır); tuzu az tüketmek (böbreklerin fazla tuzu atmak için zorlanmasını önler); idrarı tutmamak (idrar kesesinin aşırı gerilmesini önler); düzenli spor yapıp terle kaybedilen suyu yerine koymak; temiz tuvalet ve el yıkama alışkanlığı; ekran süresini sınırlamak.",4,
      "Dört davranışı yazıp ilişkilerini açıklamayan öğrenciye 2 puan; iki davranışı ilişkileriyle açıklayan öğrenciye 2 puan verilir."),
     ("Afişin içeriği için bilgiyi nereden toplayıp nasıl doğrulayacağınızı yazınız.",
      "Bilgiler ders kitabı, Sağlık Bakanlığının resmî sitesi gibi güvenilir kaynaklardan toplanır; okul hemşiresi ya da aile hekimine danışılarak doğrulanır ve kaynaklarıyla birlikte kaydedilir.",3,
      "Kaynakları yazıp doğrulama yolunu belirtmeyen öğrenciye 2 puan verilir."),
     ("Afişin öğrencilerin su içme alışkanlığını değiştirip değiştirmediğini anlamak için bir ölçme yöntemi tasarlayınız.",
      "Afiş asılmadan önceki bir hafta ve asıldıktan sonraki bir hafta, aynı sınıflarda öğrencilere günde kaç bardak su içtikleri sorulur ya da kantindeki su satışları sayılır; iki haftanın sonuçları karşılaştırılır.",3,
      "Önce-sonra karşılaştırması kurup ölçülecek değişkeni belirtmeyen öğrenciye 2 puan; yalnız 'öğrencilere sorulur' yazan öğrenciye 1 puan verilir.")])

o(tip="veri analizi",z="orta",g="P41",
  k="İdrar renginin su ihtiyacı hakkında ipucu verdiğini öğrenen Arif, üç gün boyunca içtiği suyu, havanın durumunu ve akşam idrarının rengini okul hemşiresinin verdiği 1-8 numaralı renk skalasına göre kaydetti. Skalada 1 en açık, 8 en koyu renktir.",
  p=[("1. ve 2. günlerin verilerini karşılaştırınız. İdrar rengindeki farkın nedenini açıklayınız.",
      "İki gün de hava sıcaktır. 1. gün 3 bardak su içilmiş ve idrar rengi 7 (koyu), 2. gün 8 bardak su içilmiş ve idrar rengi 2 (açık) olmuştur. Az su içildiğinde vücut suyu korumak için daha az su içeren, koyu idrar oluşturur.",4,
      "Değerleri doğru karşılaştırıp nedeni açıklamayan öğrenciye 2 puan; nedeni açıklayıp havanın iki günde aynı olduğuna değinmeyen öğrenciye 3 puan verilir."),
     ("3. günde 2. güne göre daha az su içildiği hâlde idrar renginin aynı kalmasını açıklayınız.",
      "3. gün hava serindir; terle daha az su kaybedildiği için 6 bardak su vücudun ihtiyacını karşılamış ve idrar açık renkte kalmıştır.",3,
      "Havanın serin olduğunu belirtip terle su kaybını açıklamayan öğrenciye 2 puan verilir."),
     ("Arif'in bu kayıtlarını bir sağlık uzmanına göstermeden önce kayıtlarına eklemesi gereken bir bilgiyi yazınız.",
      "Örnek: Kayıtların tarihi, gün içinde yapılan etkinlik ya da spor, tüketilen diğer içecekler, renk skalasının kaynağı.",3,
      "Kaydı geliştirecek uygun bir bilgi yazıp neden gerekli olduğunu belirtmeyen öğrenciye 2 puan verilir.")])

o(tip="problem çözme",z="orta",g="P42",
  k="Okul meclisi temsilcisi Efe, teneffüslerde okul tuvaletlerinin önünde yaşanan durumu resimledi. Bazı öğrencilerin tuvaleti kullanmadan geri döndüğünü fark etti.",
  p=[("Resimdeki durumun öğrencilerin boşaltım sisteminin sağlığını nasıl etkileyebileceğini açıklayınız.",
      "Uzun kuyruk ve kirli, sabunsuz tuvaletler nedeniyle öğrenciler tuvalete gitmeyi erteleyip idrarını tutar. İdrarın uzun süre tutulması idrar kesesini aşırı gerer ve boşaltım sistemini zorlar; hijyen eksikliği de sağlığı olumsuz etkiler.",3,
      "Tuvalete gitmeyi ertelemeyi belirtip bunun boşaltım sistemine etkisini açıklamayan öğrenciye 1 puan; idrar tutmanın etkisini açıklayıp hijyene değinmeyen öğrenciye 2 puan verilir."),
     ("Efe'nin okul yönetimine sunabileceği iki çözüm önerisi tasarlayınız.",
      "Örnek: Tuvaletlerin her teneffüs sonrası temizlenmesi ve sabun, kâğıt havlu eksiklerinin düzenli kontrol edilmesi; kuyruğu azaltmak için farklı katlardaki tuvaletlerin kullanılmasının duyurulması ya da sınıfların teneffüse çıkış saatlerinin düzenlenmesi; derste tuvalet izninin kolaylaştırılması.",4,
      "Bir uygulanabilir çözüm yazan öğrenciye 2 puan; resimdeki sorunlarla ilgisiz bir öneri yazan öğrenciye puan verilmez."),
     ("Önerilerin işe yarayıp yaramadığını anlamak için Efe'nin hangi verileri toplaması gerektiğini yazınız.",
      "Örnek: Uygulamadan önce ve sonra teneffüste tuvaleti kullanmadan dönen öğrenci sayısı, kuyruk süresi, sabun ve havlu bulunma durumu; öğrencilere tuvalete gitmeyi erteleyip ertelemedikleri sorulabilir.",3,
      "Ölçülebilir bir veri yazıp önce-sonra karşılaştırmasından söz etmeyen öğrenciye 2 puan verilir.")])

CIZ["P76"]=grafik([1,2,3,4,5,6],[([11,10.5,8.5,8,6,5.5],"Aile ortalaması","-o","#c62828"),([5]*6,"Önerilen en fazla miktar","--","#2e7d32")],
                  "Hafta","Kişi başına günlük tuz (g)",gen=(5.8,3.0),ylim=(0,12),deger=False)
o(tip="veri analizi",z="zor",g="P76",kurgu="KG3",islev="Öğrenci haftalık tuz miktarlarını ve önerilen sınırı yalnız görselden alır.",
  k="Annesinin böbreklerini korumak isteyen İlker, ailesiyle altı haftalık bir \"tuz günlüğü\" tuttu. Aile üçüncü haftanın başında hazır çorbayı bıraktı, beşinci haftanın başında sofradan tuzluğu kaldırdı. İlker, kişi başına düşen günlük tuzu grafiğe aktardı.",
  p=[("Tuzdaki en büyük iki düşüşün hangi haftalar arasında olduğunu belirleyiniz. Bu düşüşleri ailenin yaptığı değişikliklerle ilişkilendiriniz.",
      "En büyük düşüşler 2. ve 3. haftalar arasında (10,5 → 8,5; 2 g) ve 4. ve 5. haftalar arasındadır (8 → 6; 2 g). İlki hazır çorbanın bırakılmasıyla, ikincisi tuzluğun sofradan kaldırılmasıyla aynı zamana denk gelir.",4,
      "Her düşüşü doğru haftalarla bulmak 1, ilgili değişiklikle eşleştirmek 1 puandır."),
     ("Ailenin hedefe ulaşıp ulaşmadığını grafikteki verilerle değerlendiriniz.",
      "Ulaşmamıştır. Tuz 11 gramdan 5,5 grama, yani yarıya inmiştir ama altıncı haftada bile 5 gramlık sınırın 0,5 g üzerindedir.",3,
      "Hedefe ulaşılamadığını sayı kullanmadan yazan öğrenciye 1 puan; azalmaya bakıp 'ulaştı' diyen öğrenciye 0 puan verilir."),
     ("Bu grafiğin, annenin böbreklerinin daha sağlıklı olduğunu kanıtlayıp kanıtlamayacağını gerekçesiyle açıklayınız.",
      "Kanıtlamaz. Grafik yalnız alınan tuzu gösterir; tuzun azalması böbreklerin yükünü azaltır ama böbreklerin durumu için ayrıca sağlık incelemesi gerekir. Değerler aile ortalaması olduğundan annenin kendi miktarı da bilinmemektedir.",3,
      "Kanıtlamayacağını yazıp grafiğin neyi ölçtüğünü belirtmeyen öğrenciye 1 puan; iki gerekçeden birini yazan öğrenciye 3 puan verilir.")])


o(tip="planlama",z="orta",g="P44",
  k="7. sınıflar, sıcak bir yaz gününde sabahtan akşama sürecek bir doğa yürüyüşüne çıkacak. Rehber öğretmen, öğrencilerden boşaltım sisteminin sağlığını gözeten bir gezi planı hazırlamalarını istedi.",
  p=[("Resimde elini alnına götüren öğrencinin su şişesi yoktur. Bu öğrencinin gezi boyunca karşılaşabileceği sorunu boşaltım sistemiyle ilişkilendirerek açıklayınız.",
      "Sıcakta yürürken terle çok su kaybeder; kaybettiği suyu yerine koyamazsa vücudu susuz kalır, idrarı azalır ve koyulaşır, böbrekler atıkları daha az suyla atmak zorunda kalır.",3,
      "Susuz kalacağını yazıp bunun idrara ya da böbreklere etkisini açıklamayan öğrenciye 1 puan verilir."),
     ("Gezi için su içme, beslenme ve tuvalet ihtiyacını kapsayan bir plan hazırlayınız.",
      "Örnek: Her öğrenci dolu bir su şişesi taşır ve her molada birkaç yudum su içer; şişeler resimdeki çeşmede doldurulur. Atıştırmalık olarak tuzlu yiyecekler yerine meyve ve sandviç alınır. Molalar tuvalet bulunan dinlenme alanlarında verilir ve öğrenciler tuvalet ihtiyacını ertelemez.",4,
      "Üç bileşenden ikisini içeren plan yazan öğrenciye 3 puan; yalnız su içmeyi planlayan öğrenciye 2 puan verilir."),
     ("Planınızdaki bilgilerin doğruluğunu gezi öncesinde kime ya da nereye danışarak kontrol edebilirsiniz?",
      "Örnek: Okul hemşiresi, aile hekimi, fen bilimleri öğretmeni ya da Sağlık Bakanlığının resmî sitesi.",3,
      "Bir güvenilir kaynak yazan öğrenciye 2 puan; yalnız 'internette ararım' yazan öğrenciye 1 puan verilir.")])

o(tip="veri analizi",z="orta",g="P45",
  k="Boşaltım sisteminin sağlığıyla ilgili bilgi toplayan Selim, üç gün boyunca bulduğu bilgileri bir kayıt tablosuna yazdı.",
  p=[("Selim'in kayıt tablosundaki hangi bilgi bilimsel olarak yanlıştır? Doğrusunu yazınız.",
      "5 Aralık'taki 'İdrar kesesini güçlendirmek için idrar tutulmalıdır.' bilgisi yanlıştır. Doğrusu: İdrar uzun süre tutulmamalıdır; idrarı tutmak keseyi güçlendirmez, aşırı gerer ve boşaltım sistemini zorlar.",4,
      "Yanlış bilgiyi bulup düzeltmeyi yazmayan öğrenciye 2 puan; düzeltmeyi yazıp nedenini açıklamayan öğrenciye 3 puan verilir."),
     ("Tablodaki kayıtlardan eksik tutulmuş olanı belirleyiniz. Bu eksikliğin araştırmada yol açacağı sorunu açıklayınız.",
      "4 Aralık'taki kayıtta kaynak yazılmamıştır. Kaynağı belli olmayan bir bilginin güvenilirliği ve doğruluğu sonradan kontrol edilemez.",3,
      "Eksik kaydı bulup neden sorun olduğunu açıklamayan öğrenciye 1 puan verilir."),
     ("Selim'in 5 Aralık'taki bilgiyi kaydetmeden önce izlemesi gereken adımları sırasıyla yazınız.",
      "Video yorumunun güvenilir bir kaynak olmadığını fark edip bilgiyi ders kitabı ya da resmî sağlık kurumlarının siteleri gibi güvenilir kaynaklarla karşılaştırmalı, okul hemşiresine danışarak doğrulamalı, ancak ondan sonra kaydetmeliydi.",3,
      "Doğrulama gerektiğini yazıp nasıl doğrulanacağını belirtmeyen öğrenciye 2 puan verilir.")],kurgu="KG4",islev="Öğrenci kayıtlardaki bilgi ve kaynaklar bilgisini yalnız görselden alır.")

o(tip="gözlem yorumlama",z="kolay",g="P46",
  k="Okulun spor şenliğinde bayrak yarışı düzenlendi. Öğretmenler, yarış aralarında öğrencilerin gölgedeki su istasyonuna gitmesini istedi.",
  p=[("Spor şenliğinde öğrencilerin vücudundan su kaybı hangi yolla olur? Bu kaybın boşaltım sistemiyle ilişkisini açıklayınız.",
      "Öğrenciler koşarken terler ve terle su ile tuz kaybeder. Kaybedilen su yerine konmazsa böbrekler daha az su içeren idrar oluşturur; idrar azalır ve koyulaşır.",4,
      "Terle su kaybını yazıp böbrek ve idrarla ilişkisini kurmayan öğrenciye 2 puan verilir."),
     ("Öğretmenlerin su istasyonunu gölgeye kurmasının ve öğrencilere yarış aralarında su içirmesinin yararını yazınız.",
      "Gölge, öğrencilerin dinlenirken daha az terlemesini sağlar. Yarış aralarında az az su içmek, terle kaybedilen suyun zamanında yerine konmasını sağlar.",3,
      "İki uygulamadan yalnız birinin yararını açıklayan öğrenciye 2 puan verilir."),
     ("Sosyal ve sportif etkinliklerin boşaltım sisteminin sağlığına katkısını, teknoloji bağımlılığıyla karşılaştırarak yazınız.",
      "Sportif ve sosyal etkinlikler kişiyi hareket ettirir, ekran başında geçen süreyi azaltır ve düzenli su içme alışkanlığını destekler. Teknoloji bağımlılığında ise kişi uzun süre hareketsiz kalabilir, su içmeyi ve tuvalete gitmeyi erteleyebilir.",3,
      "Yalnız sportif etkinliklerin katkısını yazıp karşılaştırma yapmayan öğrenciye 2 puan verilir.")])

o(tip="kaynak değerlendirme",z="orta",kurgu="KG18",
  k="Kaya, araştırma ödevi için bir yapay zekâ sohbet uygulamasına boşaltım sisteminin sağlığını sordu. Uygulama kaynak göstermeden şu cevabı verdi: \"Herkes günde tam 12 bardak su içmelidir. Gazlı içecekler su ihtiyacının tamamını karşılar. Tuvalet ihtiyacı uzun süre ertelenmemelidir.\" Kardeşi Leyla, \"Uygulama yazdıysa doğrudur, ödevine geçir.\" dedi.",
  p=[("Cevaptaki üç cümleden bilimsel olarak uygun olanı ve hatalı olan iki cümleyi belirleyiniz. Hatalı cümlelerin nedenini yazınız.",
      "Uygun cümle, tuvalet ihtiyacının uzun süre ertelenmemesidir. Su miktarı cümlesi hatalıdır, çünkü ihtiyaç yaşa, etkinliğe ve sıcaklığa göre değişir. Gazlı içecek cümlesi hatalıdır, çünkü şekerli gazlı içecekler suyun yerini tutmaz.",4,
      "Uygun cümleyi seçmek 1, hatalı cümleleri seçmek 1, her doğru gerekçe 1 puandır."),
     ("Leyla'nın görüşünü bilgi kaynağının güvenilirliği açısından değerlendiriniz.",
      "Görüş uygun değildir. Uygulama yanlış bilgi de üretebilir; kaynak göstermediği için bilginin nereden geldiği kontrol edilemez. Bilgi doğrulanmadan ödeve yazılmamalıdır.",3,
      "Görüşü uygun bulmayıp gerekçe olarak yalnız 'uygulama yanlış yapabilir' yazan öğrenciye 2 puan verilir."),
     ("Kaya'nın bu cevabı ödevinde kullanmadan önce izlemesi gereken iki doğrulama basamağını yazınız.",
      "Bilgiyi ders kitabı ya da resmî sağlık kurumlarının sitesi gibi güvenilir kaynaklarla karşılaştırmalı; çelişen bilgiyi okul hemşiresi ya da aile hekimi gibi bir uzmana sormalı ve kullandığı kaynağı ödevine yazmalıdır.",3,
      "Bir basamağı doğru yazan öğrenciye 2 puan; aynı soruyu uygulamaya yeniden sormayı öneren öğrenciye o basamak için puan verilmez.")])


o(tip="örnek olay",z="zor",g="P47",
  k="Okul kütüphanesinde boşaltım sisteminin sağlığıyla ilgili rapor hazırlayan bir grup öğrenci, okulu ziyaret eden aile hekimiyle de görüştü. Grup; ders kitabı, bir resmî kurum sitesi ve hekimden aldığı bilgileri bir defterde topluyor.",
  p=[("Resimdeki öğrencilerin kullandığı bilgi toplama araçlarını yazınız.",
      "Basılı kaynak (kitaplar), genel ağ (bilgisayardaki resmî site) ve alan uzmanıyla görüşme (aile hekimi).",3,
      "Her doğru araç 1 puandır; 'defter' kayıt aracı olduğu için bilgi toplama aracı olarak sayılmaz."),
     ("Bir öğrencinin kitaptaki bilgiyi bilgisayardaki bilgiyle karşılaştırmasının araştırmaya katkısını açıklayınız.",
      "Bilgiyi farklı kaynaklarla karşılaştırmak, bilginin doğruluğunu kontrol etmeyi sağlar. Kaynaklar aynı bilgiyi veriyorsa bilgi doğrulanmış olur; çelişiyorsa uzmana danışmak gerekir.",3,
      "Karşılaştırmanın doğrulama sağladığını yazıp çelişki durumunda ne yapılacağını belirtmeyen öğrenciye 2 puan verilir."),
     ("Grubun aile hekimine sorabileceği, boşaltım sisteminin sağlığıyla ilgili iki araştırma sorusu yazınız. Bu soruların cevaplarını nasıl kaydetmeleri gerektiğini açıklayınız.",
      "Örnek sorular: 'Bizim yaşımızdaki öğrenciler günde ne kadar su içmeli?', 'Tuzlu yiyecekler böbreklerimizi nasıl etkiler?', 'İdrarı tutmak neden zararlıdır?' Cevaplar görüşme tarihi ve hekimin unvanıyla birlikte, soru-cevap biçiminde bir tabloya kaydedilmelidir.",4,
      "Uygun iki soru yazıp kaydetme biçimini açıklamayan öğrenciye 2 puan; hastalık tanısı soran sorular yerine sağlıklı davranışlara yönelik sorular beklenir, yalnız bir uygun soru yazana 1 puan verilir.")])

o(tip="veri analizi",z="zor",g="P48",
  k="Ailesinin alışkanlıklarını inceleyen Zehra, aile üyelerinin günlük su tüketimini, en çok tükettikleri içeceği ve ekran başında geçirdikleri süreyi bir tabloya yazdı.",
  p=[("Tabloya göre boşaltım sisteminin sağlığı açısından alışkanlıkları en çok değişmesi gereken aile üyesi kimdir? Gerekçenizi tablodaki verilerle yazınız.",
      "Abla. Günde yalnız 4 bardak su içmekte, en çok gazlı içecek tüketmekte ve günde 6 saat ekran başında kalmaktadır. Baba da az su (3 bardak) içse de en çok tükettiği içecek çaydır ve ekran süresi abladan kısadır.",4,
      "Ablayı seçip tablodan yalnız bir veriyle gerekçelendiren öğrenciye 2 puan; babayı az su içtiği için seçip gerekçesini verilerle açıklayan öğrenciye 2 puan verilir."),
     ("Babanın su tüketimini artırmak için Zehra'nın önerebileceği iki uygulama yazınız.",
      "Örnek: Babanın masasına ya da çantasına bir su şişesi koymak; telefonuna su içme hatırlatıcısı kurmak; her çay bardağının yanında bir bardak su içmeyi alışkanlık hâline getirmek.",3,
      "Uygulanabilir bir öneri yazan öğrenciye 2 puan verilir; 'daha çok su içsin' gibi genel ifadeye 1 puan verilir."),
     ("Zehra, \"Ekran süresi uzun olan aile üyeleri daha az su içiyor.\" yorumunu yapıyor. Bu yorumu tablodaki verilere göre değerlendiriniz.",
      "Tabloda ekran süresi en kısa olan Zehra (1 saat) en çok su (7 bardak), ekran süresi en uzun olan abla (6 saat) az su (4 bardak) içmektedir; bu yorumu destekler. Ancak baba 3 saat ekran süresiyle en az suyu (3 bardak) içmektedir; dört kişilik veriyle kesin bir genelleme yapılamaz.",3,
      "Yorumu destekleyen verileri yazıp istisnayı ya da veri sayısının azlığını belirtmeyen öğrenciye 2 puan verilir.")])
