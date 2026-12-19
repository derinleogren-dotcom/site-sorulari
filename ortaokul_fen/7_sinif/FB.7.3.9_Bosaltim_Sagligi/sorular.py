KOD="FB.7.3.9"; AD="Boşaltım sisteminin sağlığı ile ilgili araştırma yapabilme"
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
        for yy,v in zip(y,de): ax.text(v+max(de)*.02,yy,str(v),va="center",fontsize=8.5)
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
 "P07":tb(["Atıştırmalık","100 gramındaki tuz (g)"],[["Cips","1,5"],["Tuzlu kraker","2,0"],["Turşu","2,5"],["Peynirli sandviç","1,2"],["Elma","0"]],gen=(4.6,None)),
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
 "P22":tb(["Bölüm","A menüsü","B menüsü"],
          [["Ana yemek","Kızarmış patates ve sosis","Fırında tavuk ve bulgur pilavı"],["Yanında","Turşu","Mevsim salatası"],
           ["İçecek","Gazlı içecek","Su"],["Tatlı","Çikolatalı gofret","Mevsim meyvesi"]]),
 "P24":xetiket(cubuk(["0-2","3-4","5-6","7-8","9 ve üzeri"],[3,9,10,6,2],"Öğrenci sayısı",renk="#81d4fa",ylim=(0,12)),"Günde içilen su (bardak)"),
 "P26":tb(["Gün","İçilen su (bardak)","Ekran süresi (saat)","Açık havada etkinlik (dk)"],
          [["Pazartesi","7","1","60"],["Salı","4","4","0"],["Çarşamba","8","1","90"],["Perşembe","3","5","0"],["Cuma","6","2","45"]]),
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
 "P43":grafik([1,2,3,4,5,6,7],[([2,3,3,5,6,5,4],"Ekran süresi (saat)","-o","#8e24aa"),([7,6,6,4,3,4,5],"İçilen su (bardak)","-s","#0288d1")],
              "Gün","Miktar",gen=(5.6,3.0),ylim=(0,8.5),xt=[1,2,3,4,5,6,7],deger=True),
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
 "P23":("Single scene: a middle-school boy in sports clothes, sweaty after a football match, standing in front of a small school canteen refrigerator. The refrigerator has three clearly separated shelves: the top shelf holds bottles of plain still water, the middle shelf holds colourful fizzy soda cans, and the bottom shelf holds sweet energy-drink cans. The boy is thinking, with his hand on his chin. No text, letters, numbers or logos on any product.",[]),
 "P25":("Single classroom scene, flat textbook illustration: during a lesson a middle-school girl raises her hand politely and the smiling teacher nods and points toward the classroom door, giving her permission to go to the toilet; other students continue working at their desks. No text, letters, numbers or logos.",[]),
 "P27":("Two equal panels side by side showing two middle-school boys playing in a sunny schoolyard on a very hot day (bright sun in the sky). Panel 1: a boy who is red-faced and sweating heavily, with no water bottle anywhere. Panel 2: a boy who takes a short break in the shade and drinks from his own refillable water bottle. No text, letters, numbers or logos; leave an empty band under the panels.",["1. öğrenci","2. öğrenci"]),
 "P29":("Single scene in a school corridor: a water dispenser stands against the wall, its water bottle is empty and a piece of tape crosses its tap; a short queue of thirsty students waits in front of it, one student holding an empty cup and looking disappointed. No text, letters, numbers or logos.",[]),
 "P31":("Single scene, top view of a family dinner table, flat textbook illustration: a large plate of pickles, a bowl of salty olives, a block of white salty cheese, a bowl of salty snack crackers and a salt shaker, and only one small glass of water for four plates. No people. No text, letters, numbers or logos.",[]),
 "P32":("Single scene in a quiet clinic office: a middle-school girl sits across a desk from a family doctor in a white coat; the girl holds a notebook and a small voice recorder and is asking a question; a model of a human urinary system stands on the desk. No text, letters, numbers or logos.",[]),
 "P34":("Single wide scene of a school garden during a sports and social activity day, flat friendly style: groups of middle-school students play volleyball, skip rope and plant saplings; there is a shaded table with a large water jug and cups where students take short drink breaks; a clean toilet building stands at the side. No text, letters, numbers or logos.",[]),
 # OYSS
 "P37":("Single scene in a living room in the evening: a middle-school girl sits cross-legged on the sofa playing a game on a tablet, pressing her knees together and squirming because she needs the toilet but does not stop playing; an empty glass and a half-eaten bag of salty chips are on the table; through the window the sky is getting dark. No text, letters, numbers or logos.",[]),
 "P39":("Single scene at a family dinner table, flat textbook style: a mother puts a plate of homemade food in front of her middle-school son; on the table there are a bowl of pickles, a salt shaker, a plate of salty cheese, a bottle of fizzy soda and no water. The son looks at the table thoughtfully. No text, letters, numbers or logos.",[]),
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

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P07",
  k="Teneffüste yemek için atıştırmalık seçen Kaan, kantindeki bazı ürünlerin etiketlerinden tuz miktarlarını okuyup tabloya yazdı.\n\n**Kaan boşaltım sisteminin sağlığını göz önünde bulundurursa tablodaki atıştırmalıklardan hangisini seçmelidir?**",
  s=["Elma","Peynirli sandviç","Cips","Tuzlu kraker"],
  cel=[None,"Peynirli sandviçte 100 gramda 1,2 g tuz vardır; elmaya göre çok fazladır.",
       "Cipste 100 gramda 1,5 g tuz vardır.",
       "Tuzlu krakerde 100 gramda 2,0 g tuz vardır."],
  coz="Fazla tuz tüketildiğinde böbrekler vücuttaki fazla tuzu uzaklaştırmak için daha çok çalışır. Tabloda tuz içermeyen tek atıştırmalık elmadır. Turşu ve tuzlu kraker en tuzlu ürünlerdir; peynirli sandviç ise tuzu daha az olsa da elmaya göre yine fazladır.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="II ve III",
  k="Okul radyosunda \"Sağlıklı boşaltım\" konulu konuşma yapacak Esra, konuşmasında anlatmak için şu davranışları seçti:\nI. Gün boyunca su yerine gazlı içecek tüketmek\nII. İdrar gelince bekletmeden tuvalete gitmek\nIII. Tuzlu yiyecekleri sınırlı tüketmek\n\n**Esra'nın seçtiği davranışlardan hangileri boşaltım sisteminin sağlığını destekler?**",
  s=ONC,
  cel=["I yanlış bir davranıştır; gazlı içecekler suyun yerini tutmaz.",
       "I yanlış bir davranıştır; ayrıca III doğru olduğu hâlde bu seçenekte yer almaz.",
       "I yanlış bir davranıştır; ayrıca II doğru olduğu hâlde bu seçenekte yer almaz.",None],
  coz="İdrar ihtiyacını ertelemeden tuvalete gitmek idrar kesesinin aşırı gerilmesini önler (II). Tuzlu yiyecekleri sınırlı tüketmek, böbreklerin fazla tuzu atmak için zorlanmasını önler (III). Gazlı içecekler suyun yerini tutmaz; su yerine tüketilmeleri boşaltım sisteminin sağlığını desteklemez, bu yüzden I yanlıştır.")

t(tip="neden-sonuç",kalip="görselli",z="orta",g="P08",
  k="Hafta sonu saatlerce bilgisayar oyunu oynayan Ozan'ın odası, gece yarısına doğru çizildi.\n\n**Çizimdeki ipuçlarına göre Ozan'ın boşaltım sisteminin sağlığı için değiştirmesi gereken iki alışkanlık hangi seçenekte birlikte verilmiştir?**",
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

t(tip="olumsuz kök",kalip="bağlam",z="kolay",
  k="Aile hekimi Ayten Hanım, okulda velilere boşaltım sisteminin sağlığını korumak için öneriler sundu.\n\n**Aşağıdakilerden hangisi Ayten Hanım'ın önerebileceği davranışlardan biri değildir?**",
  s=["Susama hissi oluşana kadar hiç su içmemek","Gün içinde düzenli aralıklarla su içmek","Yemeklere tadına bakmadan tuz eklememek","Tuvalet ihtiyacını uzun süre ertelememek"],
  cel=[None,"Düzenli su içmek boşaltım sisteminin sağlığını destekler.",
       "Tuzu az tüketmek böbreklerin zorlanmasını önler.",
       "İdrarı tutmamak idrar kesesinin aşırı gerilmesini önler."],
  coz="Susama hissi, vücudun suya ihtiyaç duymaya başladığını gösteren geç bir işarettir; susamayı beklemeden gün içinde düzenli su içilmelidir. Tuzu az tüketmek ve tuvalet ihtiyacını ertelememek de boşaltım sisteminin sağlığı için önerilen davranışlardır. Bu yüzden önerilmeyecek davranış, susayana kadar hiç su içmemektir.")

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

t(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P12",
  k="Konuyu tekrar eden Melis, tanılayıcı dallanmış ağaçtaki ifadeleri ilk ifadeden başlayarak doğru (D) ya da yanlış (Y) olarak değerlendirdi ve bütün değerlendirmelerini doğru yaptı.\n\n**Melis tanılayıcı ağaçta hangi çıkışa ulaşmıştır?**",
  s=["2","1","3","5"],
  cel=[None,"1. çıkışa, tadına bakmadan tuz eklemenin doğru olduğu kabul edildiğinde ulaşılır.",
       "3. çıkışa, idrarı uzun süre tutmanın sistemi zorlamadığı kabul edildiğinde ulaşılır.",
       "5. çıkışa, ilk ifade yanlış kabul edildiğinde ulaşılır; oysa susamadan da düzenli su içilmelidir."],
  coz="İlk ifade doğrudur: susama hissi geç bir işarettir, gün içinde düzenli su içilmelidir. D yolundan gelinen 'İdrarı uzun süre tutmak boşaltım sistemini zorlar.' ifadesi de doğrudur. Ardından gelen 'Yemeklere tadına bakmadan tuz eklemek doğru bir alışkanlıktır.' ifadesi yanlış olduğu için Melis 2. çıkışa ulaşır.")

t(tip="hipotez sınama",kalip="bağlam",z="orta",
  k="Sınıfına su şişesi getiren arkadaşlarının gün içinde daha sık su içtiğini fark eden Batu, bu gözlemini bir araştırmayla sınamak istiyor.\n\n**Batu'nun gözlemine dayanarak kurabileceği en uygun hipotez aşağıdakilerden hangisidir?**",
  s=["Yanında su şişesi taşıyan öğrenciler gün içinde daha fazla su içer.",
     "Su şişesi taşıyan öğrencilerin hepsi düzenli spor yapar.",
     "Su şişesinin rengi, öğrencinin içtiği su miktarını belirler.",
     "Öğrenciler yalnız susadıklarında su içer."],
  cel=[None,"Batu'nun gözlemi spor yapmakla ilgili değildir; bu ifade gözlemden çıkmaz.",
       "Gözlemde şişenin rengiyle ilgili bir ipucu yoktur.",
       "Bu ifade, şişe taşıma ile su içme arasındaki ilişkiyi ele almaz."],
  coz="Hipotez, bir gözlemi açıklayan ve sınanabilen bir önermedir. Batu'nun gözleminde değişen şey öğrencilerin yanında su şişesi olup olmamasıdır; bu nedenle hipotez şişe taşıma ile içilen su miktarı arasındaki ilişkiyi kurmalıdır. Bu hipotez, şişe taşıyan ve taşımayan öğrencilerin günlük su tüketimi karşılaştırılarak sınanabilir.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P13",
  k="Sağlık kulübü öğrencileri bir afiş hazırladı ve ortadaki boş alana yazılacak slogan için öneriler getirdi.\n\n**Afişteki resimlerin tümünü en iyi özetleyen slogan aşağıdakilerden hangisidir?**",
  s=["\"Su iç, dengeli beslen, hareket et, temiz kal: Boşaltım sistemini koru!\"",
     "\"Yalnız suyunu iç, gerisini hiç dert etme!\"",
     "\"Spor yap, madalyaları topla, hep kazan!\"",
     "\"Meyve ye, sebze ye, ekrandan uzak dur!\""],
  cel=[None,"Bu slogan yalnız su içmeyi öne çıkarır; afişteki beslenme, spor ve temizlik resimlerini dışarıda bırakır.",
       "Bu slogan yalnız sporu ve yarışmayı anlatır; boşaltım sistemiyle bağ kurmaz.",
       "Afişte ekranla ilgili bir resim yoktur; su ve temizlik resimleri de slogana yansımamıştır."],
  coz="Afişte su şişesi, sebze ve meyve tabağı, koşan bir çocuk ve el yıkama lavabosu bulunan temiz bir tuvalet yer almaktadır. Bu resimler sırasıyla yeterli su tüketimini, dengeli beslenmeyi, sportif etkinlikleri ve hijyeni anlatır. Dördünü birlikte özetleyen ve boşaltım sistemiyle ilişkilendiren slogan ilk seçenektir.")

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
  coz="Uzun yolculuklarda su içmemek vücudun susuz kalmasına ve idrarın koyulaşmasına yol açar. Ece az az ve düzenli su içmeli, tuvalet ihtiyacını mola yerlerinde ertelemeden gidermelidir. Resimde otobüsün yaklaştığı mola yerindeki tuvalet işareti de bu fırsatı göstermektedir.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P16",
  k="Emre, bir gün boyunca hangi saat aralıklarında ne kadar su içtiğini kaydedip sütun grafiğine aktardı.\n\n**Emre'nin sütun grafiğine göre su içme alışkanlığıyla ilgili en uygun değerlendirme hangisidir?**",
  s=["Emre suyun büyük kısmını akşam içmiştir; gün boyunca düzenli aralıklarla su içmesi daha uygundur.",
     "Emre gün içinde toplam 3 litreden fazla su içtiği için alışkanlığı uygundur.",
     "Emre en çok suyu sabah saatlerinde içmiştir; akşam da aynı miktarda içmelidir.",
     "Toplam miktar yeterli olduğu sürece suyun ne zaman içildiğinin hiçbir önemi yoktur."],
  cel=[None,"Emre'nin gün boyu içtiği su 0 + 0,1 + 0,2 + 0,3 + 1,2 = 1,8 L'dir.",
       "Emre 07.00-10.00 arasında hiç su içmemiştir; en çok suyu 19.00-22.00 arasında içmiştir.",
       "Gün içinde uzun süre su içmemek, vücudun saatlerce susuz kalmasına yol açar; zamanlama da önemlidir."],
  coz="Grafikte Emre sabah hiç su içmemiş, gün boyu çok az içmiş ve 1,8 L'lik suyun 1,2 L'sini akşam 19.00-22.00 arasında içmiştir. Bu durumda Emre okulda saatlerce susuz kalır, akşam ise bir anda çok su içer. Su ihtiyacı gün boyunca düzenli aralıklarla karşılanmalıdır. Son çeldirici, yalnız toplam miktara bakan öğrenciyi yakalar.")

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

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P22",
  k="Okul kantininin haftalık menüsünü hazırlayan aşçı, iki öğle menüsü seçeneğini öğrenci meclisine sundu.\n\n**Öğrenci meclisi boşaltım sisteminin sağlığını göz önünde bulundurursa hangi menüyü seçmeli ve neden?**",
  s=["B menüsünü; tuzu daha az, sebze ve meyvesi bol ve içeceği su olduğu için",
     "A menüsünü; turşu ve gazlı içecek vücuttaki suyu artırdığı için",
     "A menüsünü; kızarmış yiyecekler daha hızlı sindirildiği için",
     "B menüsünü; içindeki yiyeceklerde hiç tuz bulunmadığı için"],
  cel=[None,"Turşu çok tuzludur, gazlı içecek de suyun yerini tutmaz.",
       "Kızarmış yiyecekler daha sağlıklı değildir; bu gerekçe boşaltım sistemiyle de ilgili değildir.",
       "B menüsü daha az tuzludur ama tavuk ve pilavda da bir miktar tuz bulunur; seçimin gerekçesi tuzun hiç olmaması değildir."],
  coz="A menüsünde kızarmış patates, sosis, turşu, gazlı içecek ve çikolatalı gofret vardır; menü tuzlu ve şekerlidir. B menüsünde fırında tavuk, bulgur pilavı, salata, su ve meyve yer alır. Dengeli beslenmeye uygun, tuzu daha az ve içeceği su olan B menüsü boşaltım sisteminin sağlığını daha iyi destekler.")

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

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P23",
  k="Sıcak bir günde futbol maçından çıkan Rüzgâr, kantin dolabının önünde ne içeceğine karar vermeye çalışıyor.\n\n**Rüzgâr'ın dolaptaki içeceklerden hangisini seçmesi en uygundur?**",
  s=["Üst raftaki suyu","Orta raftaki gazlı içeceği","Alt raftaki enerji içeceğini","Orta ve alt raftaki içecekleri birlikte"],
  cel=[None,"Gazlı içecekler şekerlidir ve suyun yerini tutmaz.",
       "Enerji içecekleri şekerli ve uyarıcıdır; terle kaybedilen suyu yerine koymak için uygun değildir.",
       "İki içecek de suyun yerini tutmaz; birlikte tüketilmeleri de uygun değildir."],
  coz="Maçta terle çok su kaybeden Rüzgâr'ın bu suyu yerine koyması gerekir. Susuzluğu gidermek ve böbreklerin çalışmasını desteklemek için en uygun içecek sudur. Gazlı ve enerji içecekleri şekerlidir ve suyun yerini tutmaz.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P24",
  k="Fen kulübü, 30 kişilik bir sınıfta öğrencilere günde kaç bardak su içtiklerini sordu ve cevapları sütun grafiğine aktardı.\n\n**Sütun grafiğine göre günde en fazla 4 bardak su içen öğrenci sayısı kaçtır?**",
  s=["12","9","3","22"],
  cel=[None,"Yalnız 3-4 bardak içenler sayılmıştır; 0-2 bardak içen 3 öğrenci de eklenmelidir.",
       "Yalnız 0-2 bardak içen öğrenciler sayılmıştır.",
       "Bu sayı, 3-8 bardak arası içen öğrencilerin toplamıdır."],
  coz="Günde en fazla 4 bardak su içen öğrenciler 0-2 bardak (3 öğrenci) ve 3-4 bardak (9 öğrenci) gruplarındadır; toplam 12 öğrencidir. Bu, sınıfın beşte ikisinin az su içtiğini gösterir. Fen kulübü bu sonuca göre sınıfta su içmeyi özendiren bir çalışma başlatabilir.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",sira=True,dogru="I ve III",
  k="Bilgi toplama sürecini anlatan rehber öğretmen Gül Hanım, öğrencilerine şunları söyledi:\nI. Alan uzmanıyla görüşme, bilgiye ulaşmak için kullanılabilecek araçlardan biridir.\nII. Bir bilgi birçok sosyal medya hesabında paylaşılmışsa doğru olduğu kesindir.\nIII. Doğrulanan bilgiler, kaynaklarıyla birlikte kaydedilmelidir.\n\n**Gül Hanım'ın söylediklerinden hangileri doğrudur?**",
  s=ONC2,
  cel=["II yanlıştır; paylaşım sayısı bir bilginin doğru olduğunu göstermez.",None,
       "II yanlıştır; ayrıca I doğru olduğu hâlde bu seçenekte yer almaz.",
       "II yanlıştır; çok paylaşılan bir bilgi de güvenilir kaynaklarla doğrulanmalıdır."],
  coz="Alan uzmanıyla görüşme; basılı kaynaklar ve güvenilir genel ağ adresleri gibi bilgiye ulaşmak için kullanılan araçlardandır (I). Doğrulanan bilgiler kaynaklarıyla birlikte kaydedilmelidir; böylece sonradan kontrol edilebilir (III). Bir bilginin çok paylaşılması doğru olduğunu göstermez, bu yüzden II yanlıştır. 'I, II ve III' çeldiricisi, paylaşım sayısını güvenilirlik ölçütü sanan öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="görselli",z="kolay",g="P25",
  k="Ders sırasında tuvalet ihtiyacı duyan Lale, öğretmeninden izin istedi ve öğretmeni izin verdi.\n\n**Öğretmenin bu davranışı boşaltım sisteminin sağlığı açısından neden doğrudur?**",
  s=["İdrarın uzun süre tutulmasını önleyerek boşaltım sisteminin zorlanmasını engeller.",
     "Böbreklerin idrar üretmesini hızlandırarak sistemi güçlendirir.",
     "İdrar kesesinin büyümesini sağlayarak daha çok idrar depolanmasına yardım eder.",
     "Öğrencinin daha az su içmesine fırsat vererek tuvalet ihtiyacını azaltır."],
  cel=[None,"Tuvalete gitmek böbreklerin idrar üretme hızını değiştirmez.",
       "Tuvalete gitmek keseyi boşaltır; keseyi büyütmez.",
       "İzin verilmesi su içmeyi azaltmaz; su içmeyi azaltmak zaten doğru bir davranış değildir."],
  coz="Tuvalet ihtiyacı duyulduğunda idrarı uzun süre tutmak idrar kesesini aşırı gerer ve boşaltım sistemini zorlar. Öğretmen izin vererek Lale'nin ihtiyacını ertelemeden gidermesini sağlamıştır. Okulda öğrencilerin tuvalet ihtiyacını rahatça giderebilmesi boşaltım sisteminin sağlığı için önemlidir.")

t(tip="veri yorumlama",kalip="görselli",z="zor",g="P26",
  k="Alışkanlıklarını bir hafta boyunca kaydeden Pelin, okul günlerine ait verileri bir tabloya yazdı.\n\n**Pelin'in tablosundaki verilerle desteklenen yorum aşağıdakilerden hangisidir?**",
  s=["Ekran süresinin uzun olduğu ve açık havada etkinlik yapılmayan günlerde içilen su miktarı azalmıştır.",
     "Açık havada etkinlik yapılan günlerde ekran süresi de artmıştır.",
     "En çok su içilen gün, ekran süresinin en uzun olduğu gündür.",
     "Ekran süresi ile içilen su miktarı arasında hiçbir ilişki görülmemektedir."],
  cel=[None,"Açık havada etkinlik yapılan pazartesi ve çarşamba ekran süresi 1 saattir; ekran süresi en kısadır.",
       "En çok su (8 bardak) çarşamba içilmiştir; o gün ekran süresi 1 saattir.",
       "Ekran süresi 4-5 saat olan günlerde 3-4 bardak, 1 saat olan günlerde 7-8 bardak su içilmiştir."],
  coz="Tabloda ekran süresinin 4 ve 5 saat olduğu salı ve perşembe günleri açık havada hiç etkinlik yapılmamış, içilen su 4 ve 3 bardağa inmiştir. Ekran süresinin 1 saat olduğu pazartesi ve çarşamba günleri ise 60-90 dakika açık havada etkinlik yapılmış, 7-8 bardak su içilmiştir. Bu veriler, teknoloji kullanımının artmasının su içme ve hareket alışkanlıklarını olumsuz etkileyebileceğini düşündürür.")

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

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P27",
  k="Çok sıcak bir günde okul bahçesinde oynayan iki öğrencinin durumu resimlendi.\n\n**Resimdeki öğrenciler karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?**",
  s=["2. öğrenci terle kaybettiği suyu yerine koyduğu için boşaltım sistemini daha az zorlar.",
     "1. öğrenci daha çok terlediği için böbrekleri daha az çalışır ve daha sağlıklıdır.",
     "İki öğrenci aynı ortamda oynadığı için davranışlarının boşaltım sistemine etkisi aynıdır.",
     "2. öğrenci gölgede durduğu için vücudundan hiç su kaybetmez."],
  cel=[None,"Çok terleyip su içmemek, vücudun susuz kalmasına ve böbreklerin zorlanmasına yol açar.",
       "Aynı ortamda olsalar da biri su içip gölgede dinlenmekte, diğeri susuz kalmaktadır.",
       "Gölgede dinlenmek su kaybını azaltır ama ortadan kaldırmaz; 2. öğrenci de terler."],
  coz="Sıcak havada iki öğrenci de terle su kaybeder. 1. öğrenci çok terlediği hâlde su içmemektedir; vücudu susuz kalır ve böbrekler atıkları daha az suyla atmak zorunda kalır. 2. öğrenci gölgede kısa bir mola verip su içerek kaybettiği suyu yerine koymaktadır. Bu nedenle 2. öğrencinin davranışı boşaltım sisteminin sağlığına daha uygundur.")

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
  k="Okul koridorundaki su sebilinin bir haftadır boş ve bozuk olduğunu fark eden öğrenci temsilcisi Kuzey, bu durumla ilgili ne yapacağını düşünüyor.\n\n**Kuzey'in boşaltım sisteminin sağlığını da göz önünde bulundurarak yapacağı en uygun davranış hangisidir?**",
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
  k="Sağlıklı yaşam haftasında üç öğrenci, bazı alışkanlıklarını bir tabloya yazdı.\n\n**Tablodaki verilere göre aşağıdaki değerlendirmelerden hangisi doğrudur?**",
  s=["Cem yeterli su içse de tuzlu atıştırmalık tüketimini azaltmalıdır; Barış ise su, ekran ve spor alışkanlıklarının tümünü değiştirmelidir.",
     "Ayşe'nin alışkanlıkları, üç öğrenci içinde boşaltım sisteminin sağlığı açısından en az uygun olanıdır.",
     "Cem'in alışkanlıklarında boşaltım sisteminin sağlığı açısından değiştirmesi gereken hiçbir şey yoktur.",
     "Barış'ın yalnız ekran süresini azaltması, boşaltım sisteminin sağlığı için yeterlidir."],
  cel=[None,"Ayşe en çok su içen, tuzlu atıştırmalığı en az tüketen, ekran süresi en kısa ve en çok spor yapan öğrencidir.",
       "Cem her gün tuzlu atıştırmalık tüketmektedir; bu alışkanlık böbreklerin işini zorlaştırır.",
       "Barış günde yalnız 3 bardak su içmekte, her gün tuzlu atıştırmalık tüketmekte ve hiç spor yapmamaktadır."],
  coz="Ayşe'nin alışkanlıkları en uygun olanıdır. Cem yeterli su içmekte ve spor yapmaktadır ama her gün tuzlu atıştırmalık tüketmektedir. Barış az su içmekte, her gün tuzlu atıştırmalık tüketmekte, günde 5 saat ekran başında kalmakta ve hiç spor yapmamaktadır. Bu nedenle Barış'ın birden çok alışkanlığını birlikte değiştirmesi gerekir.")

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

t(tip="kaynak değerlendirme",kalip="görselli",z="kolay",g="P32",
  k="Boşaltım sisteminin sağlığı üzerine bir rapor hazırlayan Asya, bilgi toplamak için aile hekimini ziyaret etti.\n\n**Resimde Asya'nın bilgiye ulaşmak için kullandığı yöntem aşağıdakilerden hangisidir?**",
  s=["Alan uzmanıyla görüşme","Basılı kaynak tarama","Genel ağda arama yapma","Deney yapma"],
  cel=[None,"Resimde kitap ya da dergi incelenmemektedir.",
       "Resimde bilgisayar ya da telefonla arama yapılmamaktadır.",
       "Resimde bir deney düzeneği yoktur; Asya hekime sorular sormaktadır."],
  coz="Resimde Asya, elinde not defteri ve ses kayıt cihazıyla aile hekimine sorular sormaktadır. Bu, bilgiye ulaşmak için kullanılan araçlardan biri olan alan uzmanıyla görüşmedir. Görüşmede alınan notlar tarih ve kişinin unvanıyla birlikte kaydedilirse bilgi sonradan kontrol edilebilir.")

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

t(tip="neden-sonuç",kalip="bağlam",z="kolay",
  k="Okulda \"Temiz tuvalet, sağlıklı öğrenci\" kampanyası düzenleyen sağlık kulübü, tuvaletlere sabun ve kâğıt havlu konmasını, tuvaletlerin her teneffüs sonrası kontrol edilmesini istedi.\n\n**Bu kampanya boşaltım sisteminin sağlığını nasıl destekler?**",
  s=["Temiz tuvaletler, öğrencilerin tuvalet ihtiyacını ertelemeden gidermesini kolaylaştırır.",
     "Sabun kullanımı böbreklerin daha çok idrar üretmesini sağlar.",
     "Kâğıt havlu kullanımı vücuttaki tuz miktarını azaltır.",
     "Temiz tuvaletler öğrencilerin daha az su içmesine yardım eder."],
  cel=[None,"Sabun hijyen sağlar; böbreklerin idrar üretmesini etkilemez.",
       "Kâğıt havlunun vücuttaki tuz miktarıyla bir ilgisi yoktur.",
       "Daha az su içmek boşaltım sisteminin sağlığını desteklemez; amaç bu değildir."],
  coz="Öğrenciler kirli tuvaletleri kullanmak istemediği için tuvalet ihtiyaçlarını erteleyebilir. Temiz, sabunu ve havlusu olan tuvaletler hem hijyeni sağlar hem de öğrencilerin ihtiyaçlarını zamanında gidermesini kolaylaştırır. Böylece idrarın uzun süre tutulması önlenir ve boşaltım sisteminin sağlığı desteklenir.")

t(tip="görüş değerlendirme",kalip="görselli",z="kolay",g="P34",
  k="Okulun \"Sağlıklı yaşam şenliği\" resmedildi. Şenliği izleyen öğrenciler şu görüşleri belirtti:\nOya: \"Şenlikte su içmek için mola verilmesi, terle kaybedilen suyun yerine konmasını sağlar.\"\nPolat: \"Sportif etkinlikler yalnız kasları etkiler, boşaltım sistemiyle bir ilgisi yoktur.\"\nRana: \"Şenlik boyunca tuvalete gitmek zorunda kalmamak için su içmemek gerekir.\"\nSarp: \"Etkinlikler açık havada yapıldığı için vücuttan hiç su kaybı olmaz.\"\n\n**Hangi öğrencinin görüşü resimdeki uygulamayı bilimsel olarak doğru açıklar?**",
  s=["Oya","Polat","Rana","Sarp"],
  cel=[None,"Sportif etkinliklerde terle su ve tuz kaybedilir; bu, boşaltım sistemini de ilgilendirir.",
       "Su içmemek vücudun susuz kalmasına yol açar; tuvalet ihtiyacı ertelenmemeli, giderilmelidir.",
       "Açık havada hareket eden kişi terle su kaybeder."],
  coz="Resimde öğrenciler spor yapmakta ve gölgedeki masada su içmek için mola vermektedir. Sportif etkinliklerde terle kaybedilen su bu molalarda yerine konur; bu nedenle Oya'nın görüşü doğrudur. Bahçedeki temiz tuvalet de öğrencilerin ihtiyacını ertelemeden gidermesini sağlar.")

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

o(tip="örnek olay",z="kolay",g="P37",
  k="Akşam saatlerinde salonda tablet oyunu oynayan Derin, tuvalete gitme ihtiyacı duyduğu hâlde oyunu bırakmak istemedi. Annesi, Derin'in öğleden beri neredeyse hiç su içmediğini ve tuzlu cips yediğini fark etti.",
  p=[("Resimde Derin'in boşaltım sisteminin sağlığını olumsuz etkileyen üç davranışını belirleyiniz.",
      "İdrarını tutup tuvalete gitmeyi ertelemesi; uzun süredir su içmemesi (boş bardak); tuzlu cips yemesi. Uzun süre ekran başında hareketsiz kalması da kabul edilir.",3,
      "Her doğru belirlenen davranış 1 puandır; 'tablet ekranı gözü yorar' gibi boşaltım sistemiyle ilgisi olmayan davranışlara puan verilmez."),
     ("Derin'in idrarını tutmasının boşaltım sistemini nasıl etkilediğini açıklayınız.",
      "Böbrekler idrar oluşturmayı sürdürdüğü için idrar kesesi dolmaya devam eder. İdrarın uzun süre tutulması kesenin aşırı gerilmesine ve boşaltım sisteminin zorlanmasına yol açar.",3,
      "Kesenin zorlandığını yazıp böbreklerin idrar oluşturmayı sürdürdüğünü belirtmeyen öğrenciye 2 puan; 'idrar geri kana karışır' yazan öğrenciye puan verilmez."),
     ("Derin'in ekran kullanırken boşaltım sisteminin sağlığını korumak için uygulayabileceği bir günlük plan öneriniz.",
      "Örnek: Ekran süresini sınırlamak ve her yarım saatte bir ara vermek; aralarda su içmek ve tuvalet ihtiyacını hemen gidermek; tuzlu atıştırmalık yerine meyve yemek; günün bir bölümünde açık havada hareket etmek.",4,
      "Su, tuvalet ve beslenmeden yalnız ikisine değinen öğrenciye 3 puan; uygulanabilir olmayan genel öneriler ('sağlıklı yaşasın') yazan öğrenciye 1 puan verilir.")])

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

o(tip="örnek olay",z="orta",g="P39",
  k="Akşam yemeğinde annesinin hazırladığı sofraya oturan Burak, sofradaki yiyecek ve içecekleri dikkatle inceledi. Burak, fen dersinde boşaltım sisteminin sağlığıyla ilgili öğrendiklerini düşündü.",
  p=[("Resimdeki sofrada boşaltım sisteminin sağlığı açısından uygun olmayan iki durumu yazınız ve nedenlerini açıklayınız.",
      "Turşu, tuzlu peynir ve tuzluk ile sofrada fazla tuz bulunması: fazla tuz böbreklerin işini zorlaştırır. Su yerine gazlı içecek bulunması: gazlı içecekler suyun yerini tutmaz ve sofrada hiç su yoktur.",4,
      "İki durumu belirleyip yalnız birinin nedenini açıklayan öğrenciye 3 puan; yalnız bir durumu nedeniyle açıklayan öğrenciye 2 puan verilir."),
     ("Burak, sofrayı daha sağlıklı hâle getirmek için annesine hangi değişiklikleri önerebilir? İki öneri yazınız.",
      "Örnek: Sofraya gazlı içecek yerine bir sürahi su konması; turşu ve tuzlu peynir yerine salata ya da mevsim sebzesi konması; yemeklere tadına bakmadan tuz eklenmemesi.",3,
      "Bir uygun öneri yazan öğrenciye 2 puan; boşaltım sistemiyle ilişkisiz öneri (tabakları değiştirmek) yazana puan verilmez."),
     ("Burak'ın önerilerini annesine bilimsel bir kaynağa dayanarak sunabilmesi için hangi bilgi toplama araçlarını kullanabileceğini yazınız.",
      "Örnek: Fen bilimleri ders kitabı, Sağlık Bakanlığının resmî sitesi, aile hekimi ya da okul hemşiresiyle görüşme.",3,
      "Bir güvenilir araç yazan öğrenciye 2 puan; yalnız sosyal medya ya da reklamları gösteren öğrenciye puan verilmez.")])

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

o(tip="veri analizi",z="zor",g="P43",
  k="Ekran süresini ve içtiği suyu yedi gün boyunca kaydeden İlker, verilerini çizgi grafiğinde gösterdi.",
  p=[("Grafikte ekran süresinin en uzun olduğu gün ile en kısa olduğu günü bulunuz. Bu günlerde içilen su miktarlarını karşılaştırınız.",
      "Ekran süresi en uzun 5. gündür (6 saat); o gün 3 bardak su içilmiştir. Ekran süresi en kısa 1. gündür (2 saat); o gün 7 bardak su içilmiştir. Ekran süresinin uzun olduğu gün daha az su içilmiştir.",3,
      "Günleri doğru bulup su miktarlarını karşılaştırmayan öğrenciye 2 puan verilir."),
     ("Grafikteki iki değişken arasındaki ilişkiyi yazınız. Bu ilişkinin olası bir nedenini açıklayınız.",
      "Ekran süresi arttıkça içilen su azalmış, ekran süresi azalınca su yeniden artmıştır; ters yönlü bir ilişki vardır. Ekran başında uzun süre kalan kişi oyuna ya da videoya dalarak su içmeyi unutabilir ve hareketsiz kaldığı için susuzluğunu fark etmeyebilir.",4,
      "İlişkinin yönünü doğru yazıp neden açıklamayan öğrenciye 2 puan; nedeni açıklayıp ilişkinin yönünü yanlış yazana 1 puan verilir."),
     ("İlker'in bu iki değişken arasında neden-sonuç ilişkisi olduğunu kesin olarak söyleyebilmesi için ne yapması gerekir?",
      "Tek kişinin bir haftalık verileri ilişkiyi gösterir ama nedeni kanıtlamaz. İlker daha uzun süre ve daha çok kişiyle veri toplamalı ya da ekran süresini bilinçli olarak değiştirip diğer koşulları (hava, etkinlik) sabit tutarak içilen suyu ölçmelidir.",3,
      "Daha fazla veri toplamayı önerip değişken kontrolünden söz etmeyen öğrenciye 2 puan verilir.")])

o(tip="planlama",z="orta",g="P44",
  k="7. sınıflar, sıcak bir yaz gününde sabahtan akşama sürecek bir doğa yürüyüşüne çıkacak. Rehber öğretmen, öğrencilerden boşaltım sisteminin sağlığını gözeten bir gezi planı hazırlamalarını istedi.",
  p=[("Resimdeki öğrencilerden su şişesi olmayanın gezi boyunca karşılaşabileceği sorunu boşaltım sistemiyle ilişkilendirerek açıklayınız.",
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
     ("Tablodaki kayıtlardan hangisinde kaydetme eksikliği vardır? Bu eksiklik neden sorun oluşturur?",
      "4 Aralık'taki kayıtta kaynak yazılmamıştır. Kaynağı belli olmayan bir bilginin güvenilirliği ve doğruluğu sonradan kontrol edilemez.",3,
      "Eksik kaydı bulup neden sorun olduğunu açıklamayan öğrenciye 1 puan verilir."),
     ("Selim'in 5 Aralık'taki bilgiyi kaydetmeden önce hangi adımları izlemesi gerekirdi?",
      "Video yorumunun güvenilir bir kaynak olmadığını fark edip bilgiyi ders kitabı ya da resmî sağlık kurumlarının siteleri gibi güvenilir kaynaklarla karşılaştırmalı, okul hemşiresine danışarak doğrulamalı, ancak ondan sonra kaydetmeliydi.",3,
      "Doğrulama gerektiğini yazıp nasıl doğrulanacağını belirtmeyen öğrenciye 2 puan verilir.")])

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

o(tip="görüş değerlendirme",z="orta",
  k="Sınıfta \"Su içmek için susamayı beklemek gerekir mi?\" sorusu tartışıldı.\nKaya: \"Vücudumuz suya ihtiyaç duyunca bizi susatarak uyarır; susamadan su içmek gereksizdir.\"\nLeyla: \"Susama geç bir uyarıdır; özellikle sıcakta ve spor yaparken susamayı beklemeden düzenli su içmeliyiz.\"",
  p=[("Hangi öğrencinin görüşü bilimsel olarak doğrudur? Gerekçenizi yazınız.",
      "Leyla'nın görüşü doğrudur. Susama hissi, vücut su kaybetmeye başladıktan bir süre sonra ortaya çıkan geç bir uyarıdır. Susamayı beklemek, vücudun bir süre susuz kalmasına ve böbreklerin atıkları daha az suyla atmasına yol açar.",4,
      "Doğru öğrenciyi seçip gerekçe yazmayan öğrenciye 1 puan; gerekçeyi açıklayıp boşaltım sistemiyle ilişkilendirmeyen öğrenciye 3 puan verilir."),
     ("Kaya'nın görüşünü bilimsel olarak düzelten bir cümle yazınız.",
      "Örnek: Susama vücudun suya ihtiyacının geç bir işaretidir; bu yüzden susamayı beklemeden gün içinde düzenli aralıklarla su içmeliyiz.",3,
      "Kaya'nın yanlış olduğunu yazıp düzeltme cümlesi kurmayan öğrenciye 1 puan verilir."),
     ("İki öğrencinin tartışmayı bilimsel bir sonuca bağlayabilmesi için hangi bilgi toplama yollarını kullanabileceğini yazınız.",
      "Örnek: Fen bilimleri ders kitabını incelemek, Sağlık Bakanlığının resmî sitesini okumak, okul hemşiresi ya da aile hekimiyle görüşmek; bulunan bilgileri birbiriyle karşılaştırıp doğrulamak.",3,
      "Bir güvenilir yol yazan öğrenciye 2 puan; doğrulama adımından söz etmeden iki yol yazan öğrenciye 2 puan verilir.")])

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
