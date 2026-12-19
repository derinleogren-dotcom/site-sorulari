KOD="FB.7.3.7"; AD="Solunum sisteminin sağlığı ile ilgili araştırma yapabilme ve farkındalık oluşturabilme"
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
def co2_grafik():
    x=[0,40,50,90,100,140,150,190]; y=[600,1800,700,1850,1900,2700,800,1900]
    def f(ax):
        for a,b,t,c in ((40,50,"Pencere\naçık","#c8e6c9"),(90,100,"Pencere\nkapalı","#ffcdd2"),(140,150,"Pencere\naçık","#c8e6c9")):
            ax.axvspan(a,b,color=c,zorder=0); ax.text((a+b)/2,3050,t,ha="center",va="center",fontsize=8)
        ax.plot(x,y,"-o",c="#37474f",ms=4)
        ax.set_xticks([0,40,90,140,190]); ax.set_xticklabels(["08.30","09.10","10.00","10.50","11.40"],fontsize=8.5)
        ax.set_ylim(0,3400); ax.set_ylabel("Sınıf havasındaki\nkarbondioksit (birim)",fontsize=9.5); ax.set_xlabel("Saat (renkli bantlar teneffüs)",fontsize=9.5)
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.8,3.1))

def kapasite_grafik():
    x=list(range(7)); a=[2.6,2.7,2.85,2.95,3.05,3.15,3.25]; b=[2.6,2.62,2.64,2.65,2.67,2.68,2.70]
    def f(ax):
        ax.plot(x,a,"-o",c="#1565c0",label="Haftada 3 gün yüzen grup",ms=4.5); ax.plot(x,b,"-s",c="#ef6c00",label="Düzenli spor yapmayan grup",ms=4.5)
        ax.set_xticks(x); ax.set_ylim(2.4,3.4); ax.set_xlabel("Ölçüm ayı",fontsize=9.5); ax.set_ylabel("Bir solukta verilebilen\nen fazla hava (L)",fontsize=9.5)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:.1f}".replace(".",",")))
        ax.legend(fontsize=8.5,loc="upper left"); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,3.0))

def pm_aylik():
    ay=["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]; d=[95,88,70,48,40,35,33,34,42,60,85,100]
    def f(ax):
        ax.bar(ay,d,color=["#ef9a9a" if v>50 else "#a5d6a7" for v in d],ec="k")
        ax.axhline(50,ls="--",c="#c62828",lw=1.2); ax.text(6,53,"Sınır değer",ha="center",fontsize=8.5,color="#c62828")
        for i,v in enumerate(d): ax.text(i,v+2,str(v),ha="center",fontsize=8)
        ax.set_ylim(0,115); ax.set_ylabel("Havadaki toz parçacığı\n(aylık ortalama, birim)",fontsize=9.5); ax.tick_params(axis="x",labelsize=8.5)
        ax.spines[["top","right"]].set_visible(False)
    return (f,(5.8,3.0))

def ekran_sacilim():
    x=[1,2,2.5,3,4,5,6,7]; y=[7,6,5,4,3,2,1,.5]
    def f(ax):
        ax.scatter(x,y,s=40,c="#6a1b9a",zorder=3)
        ax.set_xlim(0,8); ax.set_ylim(0,8); ax.set_xticks(range(0,9)); ax.set_yticks(range(0,9))
        ax.set_xlabel("Günlük ekran süresi (saat)",fontsize=9.5); ax.set_ylabel("Haftalık açık havada\nspor süresi (saat)",fontsize=9.5)
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.0,3.0))

def oyss_pm_hafta():
    g=["Pzt","Sal","Çar","Per","Cum","Cmt","Paz"]; d=[78,82,90,30,35,70,85]
    def f(ax):
        ax.plot(g,d,"-o",c="#5d4037",ms=5); ax.axhline(50,ls="--",c="#c62828",lw=1.2); ax.text(6.2,53,"Sınır değer",ha="right",fontsize=8.5,color="#c62828")
        ax.axvspan(2.6,4.4,color="#bbdefb",zorder=0); ax.text(3.5,103,"Yağmurlu ve rüzgârlı",ha="center",fontsize=8.5)
        for i,v in enumerate(d): ax.text(i,v+4,str(v),ha="center",fontsize=8.5)
        ax.set_ylim(0,112); ax.set_ylabel("Havadaki toz parçacığı\n(günlük ortalama, birim)",fontsize=9.5)
        ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.6,3.0))

CIZ={
 "P02":co2_grafik(),
 "P03":tb(["Kaynak","Yazarı ya da kurumu belli mi?","Güncellenme tarihi","Bilimsel dayanak gösteriyor mu?"],
          [["Sağlık Bakanlığının resmî sitesi","Evet, bakanlık","2026","Evet"],["Adı bilinmeyen bir sosyal medya hesabı","Hayır","Yok","Hayır"],
           ["Fen bilimleri ders kitabı","Evet, yazarlar ve yayımlayan kurum","2026","Evet"],["Elektronik sigara satan bir şirketin sitesi","Evet, şirket","2025","Hayır"]]),
 "P04":yilan(["Merak edilen soruyu belirleme","Bilgi toplama araçlarını belirleme","Bilgi toplama","Bilgileri kaydetme","Bilgileri doğrulama","Farkındalık çalışması hazırlama"],
             sutun=3,gen=(6.0,2.2),w=16),
 "P05":agac(["Sigara dumanı yalnız içen kişiye zarar verir.","Düzenli spor solunum kaslarını güçlendirir.","Sınıfı teneffüslerde havalandırmak solunum sağlığını destekler.",
             "Egzoz dumanı solunum yollarına zarar vermez.","Tozlu ortamda maske takmak soluk yolunu korur.","Yeşilay, bağımlılıkla mücadele eden bir kuruluştur.",
             "Dengeli beslenme vücudun direncini destekler."]),
 "P07":cubuk(["Sigara\niçilmeyen ev","Balkonda sigara\niçilen ev","Salonda sigara\niçilen ev"],[12,35,160],"Ev havasındaki duman\nparçacıkları (birim)",renk="#b0bec5",ylim=(0,185)),
 "P09":kapasite_grafik(),
 "P10":tb(["Sınıf","Pencerenin açıldığı teneffüs sayısı (haftada)","Derste uyku hâli bildiren öğrenci sayısı (haftalık ortalama)"],
          [["7-A","30","3"],["7-B","15","8"],["7-C","5","14"],["7-D","0","19"]]),
 "P12":kartlar([("1","Hazırlanan afişi okul koridoruna asmak"),("2","Konuyu seçip merak edilen soruyu yazmak"),
                ("3","Toplanan bilgileri fen öğretmenine ve okul hemşiresine danışarak doğrulamak"),("4","Güvenilir sitelerden ve kitaplardan bilgi toplamak")],gen=(6.0,2.2),w=30),
 "P14":tb(["Cam","Konulduğu yer","Bekleme süresi","Vazelin katı"],
          [["1","Penceresi açık sınıf","1 gün","İnce"],["2","Penceresi kapalı sınıf","1 gün","İnce"],["3","Yol kenarındaki balkon","3 gün","Kalın"]]),
 "P16":cift_cubuk(["Dumanın çevreye\nzararını bilen","Havalandırmanın\nönemini bilen","Yeşilay'ın görevini\nbilen"],[12,18,9],[27,29,26],"Etkinlikten önce","Etkinlikten sonra","Öğrenci sayısı (30 kişide)"),
 "P17":kartlar([("1","Sigarayı bırakmak isteyen Hasan Bey, telefonla ücretsiz danışmanlık almak istiyor."),
                ("2","Okul müdürü, bağımlılıkla ilgili öğrencilere seminer verecek gönüllü eğitmenler arıyor."),
                ("3","Sık sık nefesi daralan Eda, kendi sağlık durumunu bir hekime kontrol ettirmek istiyor.")],sutun=1,gen=(6.0,2.3),w=58),
 "P19":tb(["Gün","Spor süresi (dk)","Sınıf havalandırıldı mı?","Dumanlı ortamda bulundu mu?"],
          [["Pazartesi","60","Evet","Hayır"],["Salı","0","Hayır","Evet"],["Çarşamba","45","Evet","Hayır"],["Perşembe","0","Evet","Evet"],["Cuma","30","Hayır","Hayır"]]),
 "P21":pm_aylik(),
 "P23":tb(["Sınıf","Haftada 3 saatten çok spor yapan","Teneffüste bahçeye çıkan","Evde sigara dumanına maruz kalan"],
          [["7-A","20","25","4"],["7-B","8","10","15"],["7-C","18","12","6"],["7-D","15","22","9"]]),
 "P24":tb(["No","İfade","Yasemin'in cevabı"],
          [["1","Bağımlılık, kişinin bir madde ya da davranış için isteğini kontrol edememesidir.","D"],
           ["2","Kapalı alanda sigara içilirken pencere açmak, içerideki kişileri dumandan tamamen korur.","D"],
           ["3","Bulunan bir bilgiyi doğrulamak için alan uzmanına danışılabilir.","D"],
           ["4","Sosyal ve sportif etkinlikler solunum sisteminin sağlığını olumsuz etkiler.","D"],
           ["5","Güvenilir kaynak, yazarı ya da kurumu belli olan ve bilimsel dayanak gösteren kaynaktır.","Y"]]),
 "P26":yilan(["Merak ve özenme","Teklifi kabul edip ilk kez deneme","Ara sıra kullanma","Sık kullanma","İsteği kontrol edememe"],sutun=3,gen=(6.0,2.2),w=16,fc="#fce4ec",ec="#ad1457"),
 "P27":kartlar([("1","Teneffüste pencereyi aç, sınıfına temiz hava kat!"),("2","Hareket et, nefesin güçlensin: Haftada en az üç gün spor!"),
                ("3","Sigara içenlerin akciğerleri kararır; hastanelik olmak istemiyorsan uzak dur!"),("4","Dumansız ev, rahat nefes: Ailene dumansız ev sözü ver!")],gen=(6.0,2.3),w=28),
 "P32":tb(["Öğrenci","Kaydedilen bilgi","Kaynak","Tarih","Doğrulama"],
          [["Ece","Düzenli spor solunum kaslarını güçlendirir.","Sağlık Bakanlığı sitesi","12.11.2026","Fen öğretmeniyle doğrulandı"],
           ["Mert","Nargile, sigaradan daha az zararlıdır.","Bir arkadaşın mesajı","Yazılmamış","Doğrulanmadı"],
           ["Selin","Havalandırma sınıftaki karbondioksiti azaltır.","Ders kitabı","Yazılmamış","Doğrulanmadı"]]),
 "P33":tb(["Ölçüm","Sınıfın durumu","İki ders sonra karbondioksit (birim)"],
          [["1","Bitki yok, pencere kapalı","2550"],["2","Beş saksı bitki var, pencere kapalı","2500"],["3","Bitki yok, teneffüslerde pencere açık","700"],
           ["4","Beş saksı bitki var, teneffüslerde pencere açık","690"]]),
 "P34":ekran_sacilim(),
 # OYSS
 "P37":tb(["Ders","Teneffüste pencere","Ders sonunda karbondioksit (birim)"],
          [["1. ders","Açıldı","1500"],["2. ders","Açıldı","1550"],["3. ders","Kapalı kaldı","2400"],["4. ders","Kapalı kaldı","3100"],["5. ders","Açıldı","1600"]]),
 "P39":tb(["Soru","Evet diyen öğrenci (120 kişide)"],
          [["Teneffüslerde sınıfın penceresini açıyor musunuz?","35"],["Haftada en az 3 gün spor yapıyor musunuz?","50"],
           ["Sigara içilen ortamda bulunduğunuzda oradan uzaklaşıyor musunuz?","40"],["Yeşilay'ın ne iş yaptığını biliyor musunuz?","30"]]),
 "P42":oyss_pm_hafta(),
 "P44":yilan(["07.30: Kapıda motoru çalışan servise biner","08.30-12.30: Teneffüslerde pencere hiç açılmaz","13.00: Öğle arasını tozlu bir depoda maskesiz top oynayarak geçirir",
              "16.00: Sigara içilen kapalı bir kafede ders çalışır","19.00-24.00: Ekran başında hareketsiz oturur"],sutun=3,gen=(6.2,2.5),w=22,fs=8.3,fc="#fff8e1",ec="#f57f17"),
 "P46":tb(["Günlük hayattaki yanlış uygulama","Sıklık (bir sınıfta yapılan ankette)"],
          [["Kapalı ve kalabalık ortamı havalandırmamak","Her gün"],["Tozlu temizlik yaparken maske takmamak","Haftada 2-3 kez"],
           ["Sigara içilen arabada yolculuk etmek","Hafta sonları"],["Ekran başında saatlerce hareketsiz oturmak","Her gün"]]),
}

# ---------------------------------------------------------------- Gemini istemleri
GEM={
 "P01":("Three equal panels side by side, each showing the same simple middle-school classroom from the same viewpoint during break time, with two large windows on the left wall. Panel 1: both windows are tightly closed, about twelve students in plain clothes sit and chat at their desks, the air looks slightly hazy. Panel 2: both windows are wide open, curtains moving in the breeze, the classroom is empty, chairs pushed in. Panel 3: both windows are closed, the room is empty except one student spraying a large can of air freshener into the air, a visible mist cloud near the can. No text, letters or numbers; leave an empty band under the panels.",["K sınıfı","L sınıfı","M sınıfı"]),
 "P06":("Two equal panels side by side, magnified textbook schematic of the inner surface of the trachea cut lengthwise, larynx end at the TOP of each panel. Panel 1 (healthy): a dense row of upright, evenly spaced hair-like cilia; a thin pale-yellow mucus layer on top carrying a few dark dust particles; four small dark arrows along the mucus all pointing UPWARD. Panel 2: the same surface after long exposure to cigarette smoke: most cilia are short, broken or lying flat, there are bare gaps; a much thicker, darker, brownish sticky mucus layer full of black soot particles; NO arrows. Same scale in both panels. No text, letters or numbers; leave an empty band under the panels.",["1. kesit","2. kesit"]),
 "P08":("Single simple bird's-eye view map illustration in flat style: a house in the lower left corner and a school in the upper right corner. Route 1 (drawn as a dashed orange line) goes straight along a wide busy road full of cars, buses and trucks with grey exhaust puffs, beside a small factory with a smoking chimney. Route 2 (drawn as a dashed blue line) is slightly longer and goes through a green park with many trees and a quiet pedestrian path. Mark the start of the orange line with a small orange circle and the start of the blue line with a small blue circle next to the house. No text, letters or numbers; leave an empty band under the image.",["1. yol: turuncu","2. yol: mavi"]),
 "P11":("Two equal panels side by side, each a close-up of the same rectangular metal mesh grease filter taken out of a kitchen cooker hood, lying flat on a white counter. Panel 1: a new filter, shiny grey mesh, all holes clearly open. Panel 2: the same filter after a long time without cleaning: the mesh is covered with a thick dark brown sticky layer, most holes are clogged, a few dark drips. No text, letters or numbers; leave an empty band under the panels.",["Yeni filtre","Uzun süre kullanılmış filtre"]),
 "P13":("Single scene on a school lab bench, side view, a teacher demonstration WITHOUT people: two identical clear glass tubes lie horizontally on stands, each holding a ball of white cotton wool in its middle; each tube is connected at its right end by a rubber hose to the same kind of squeezable rubber hand pump bulb. At the left end of tube 1 there is nothing (room air enters). At the left end of tube 2 a lit cigarette is fixed in a small rubber holder, with a thin wisp of smoke entering the tube. The cotton in tube 1 is clean white. The cotton in tube 2 is clearly stained yellow-brown. No people, no hands. No text, letters or numbers; leave an empty band under the image.",["1. tüp","2. tüp"]),
 "P15":("Single outdoor scene in a city park on a windy day, side view. On the LEFT, an adult man sits on a park bench smoking a cigarette; the smoke trail is clearly blown toward the RIGHT. The wind direction is also shown by the leaves of the trees and a small flag on a pole, all bending to the RIGHT. On the RIGHT side, a mother and two small children are on a playground slide and sandbox, directly in the path of the drifting smoke. On the far LEFT behind the bench, an empty second playground with swings. No text, letters or numbers.",[]),
 "P18":("Two equal panels side by side, each showing the same small living room in winter with an old iron wood-burning stove in the corner, its chimney pipe going into the wall; a family of three sits on a sofa. Panel 1: the upper part of one window is tilted open a little and fresh air arrows are not drawn; the air in the room looks clear. Panel 2: all windows are closed and their edges are sealed with wide tape; a faint grey haze fills the upper part of the room. Everything else identical. No text, letters or numbers; leave an empty band under the panels.",["1. ev","2. ev"]),
 "P20":("Two equal panels side by side in a dusty attic full of old boxes, a middle-school girl in plain clothes sweeping the floor with a broom; a visible cloud of dust rises around her. Panel 1: she wears a well-fitting face mask over her nose and mouth, and the small attic window behind her is open. Panel 2: she wears no mask, her mouth is open, and the window is closed. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum"]),
 "P22":("Three equal panels side by side, each a top view of a white school lunch tray on a table. Tray 1: grilled chicken, a bowl of lentil soup, a salad with tomato, cucumber and green leaves, a slice of whole-grain bread, an orange and a glass of buttermilk (ayran). Tray 2: a large hamburger, a big portion of french fries, a can of fizzy drink and a chocolate bar. Tray 3: only a slice of cream cake, a packet of crisps and a glass of fruit juice. No text, letters or numbers; leave an empty band under the panels.",["Kerem","Nil","Tuna"]),
 "P25":("Two equal panels side by side showing the same middle-school boy on a Saturday afternoon. Panel 1: indoors in a dim room with closed curtains, he is slouched on a sofa playing a video game with a controller, snack packets around him, a clock on the wall showing a late afternoon time (draw clock hands only, no numbers). Panel 2: outdoors on a sunny school sports field, he is running with friends during a football game, trees in the background. No text, letters or numbers; leave an empty band under the panels.",["1. cumartesi","2. cumartesi"]),
 "P28":("Single scene in front of a middle-school gate in the early morning, side view. Three yellow school service minibuses are parked in a row right next to the school gate with their engines running; clear grey exhaust puffs come out of their exhaust pipes, which point toward the pavement where many students with backpacks are walking into the school. No drivers visible. No text, letters, numbers or logos.",[]),
 "P29":("Single scene in a quiet hospital office: a friendly female chest doctor in a white coat sits behind a desk and talks; across from her a middle-school girl in plain clothes holds a small voice recorder toward the doctor and writes in an open notebook; a printed plastic model of the human lungs and trachea stands on the desk. No text, letters, numbers or logos on any object.",[]),
 "P30":("Two equal panels side by side, side view cut-away of the same family car with a father driving and two children in the back seat. Panel 1: the father holds a lit cigarette and all windows are fully closed; grey smoke fills the inside of the car and reaches the children. Panel 2: the father holds a lit cigarette and his window is open a little; much of the smoke still swirls to the back seat around the children, a small part leaves through the open window. No text, letters or numbers; leave an empty band under the panels.",["1. yolculuk","2. yolculuk"]),
 "P31":("Single wide landscape illustration of a valley seen from the side. On the LEFT edge of the valley stands a factory with two tall chimneys releasing thick grey smoke. A strong wind blows from LEFT to RIGHT, shown by the smoke plume bending to the right and by tree tops bending to the right. Three empty flat plots for a new school are marked on the ground with large solid geometric symbols: a star just to the RIGHT of the factory, directly under the drifting smoke; a triangle in the middle of the valley, still under the thinner part of the plume; a circle on the far LEFT side of the valley, upwind of the factory, near a pine forest. No text, letters or numbers.",[]),
 "P35":("Two equal panels side by side in a classroom at the end of a lesson. Panel 1: a student stands INSIDE the classroom next to the closed board and claps two chalk board erasers together near his face; a cloud of white chalk dust surrounds him and other students sitting nearby. Panel 2: the same student stands OUTSIDE in the school yard, far from other students, wearing a face mask, and taps the erasers together with outstretched arms; the dust drifts away from him. No text, letters or numbers; leave an empty band under the panels.",["1. durum","2. durum"]),
 # OYSS
 "P36":("Single scene at a busy school entrance in the morning, front view: a line of four parked school service minibuses with engines running right in front of the gate, exhaust puffs toward the pavement; students with backpacks walking past them; a teacher on duty standing at the gate covering her nose with a hand; a small empty parking area with trees about thirty metres away on the left side of the image. No text, letters, numbers or logos.",[]),
 "P38":("Three equal panels side by side showing three ways a middle-school student gathers information. Panel 1: a girl at a school library table reading a thick science book and taking notes. Panel 2: a boy talking face to face with a doctor in a white coat in a clinic, holding a notebook. Panel 3: a girl looking at a smartphone showing a colourful social media post with many emoji-like icons and a share arrow (no readable text). No text, letters or numbers; leave an empty band under the panels.",["1. kaynak","2. kaynak","3. kaynak"]),
 "P40":("Single scene at home: a middle-school girl dusts a bookshelf with a dry feather duster in a small bedroom with closed windows, a big cloud of dust around her face; she is coughing slightly and wears no mask. On the bed lie a damp cloth, a face mask and a spray bottle of water, unused. No text, letters or numbers.",[]),
 "P41":("Single scene in an apartment: a father stands on the balcony smoking a cigarette with the balcony door left half open behind him; the smoke drifts back through the open door into the living room, where a toddler plays with blocks on the carpet near the door. The grandmother sits in an armchair nearby. No text, letters or numbers.",[]),
 "P43":("Single scene in a school gym: a middle-school boy blows one long breath into a round balloon after a deep breath in; a classmate beside him holds a soft tape measure ready to measure the balloon's circumference; on a table lie several identical unused balloons of the same size and colour and a notebook. No text, letters or numbers.",[]),
 "P45":("Single scene in a school assembly hall: a middle-school girl stands at a podium speaking into a microphone; behind her a large blank poster board on an easel shows only simple pictures (an open window with fresh air, a running child, a crossed-out cigarette, a bowl of fruit and vegetables); in the audience sit students and some parents. No text, letters, numbers or logos.",[]),
}

# ---------------------------------------------------------------- TEST
T=[]
def t(**k): T.append(k)

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P01",
  k="Okul sağlık kulübü, teneffüs sırasında üç sınıfın durumunu gözlemleyip çizdi.\n\n**Çizimdeki sınıflardan hangisinde solunum sisteminin sağlığına uygun bir uygulama yapılmaktadır?**",
  s=["L sınıfı","K sınıfı","M sınıfı","K ve M sınıfları"],
  cel=[None,"K sınıfında pencereler kapalıdır ve öğrenciler teneffüste de içeride kalmıştır; sınıfın havası yenilenmez.",
       "M sınıfında pencereler kapalıdır; oda spreyi havayı temizlemez, havaya yeni maddeler katar.",
       "İki sınıfta da pencereler kapalıdır; sınıfın havası yenilenmemektedir."],
  coz="L sınıfında pencereler teneffüste ardına kadar açılmış ve öğrenciler sınıftan çıkmıştır; böylece sınıftaki kirli hava temiz havayla yer değiştirir. M sınıfı en güçlü çeldiricidir: oda spreyi güzel koku verse de karbondioksiti ve tozu uzaklaştırmaz, üstelik solunan havaya yeni maddeler ekler. Kapalı ortamların düzenli havalandırılması solunum sağlığı için temel bir davranıştır.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P02",
  k="Fen kulübü, bir sınıfın havasındaki karbondioksit miktarını sabah boyunca ölçtü. Grafikteki renkli bantlar teneffüsleri gösteriyor; bazı teneffüslerde pencere açıldı, bazılarında açılmadı.\n\n**Ölçüm grafiğine göre aşağıdaki yorumlardan hangisi doğrudur?**",
  s=["Pencerenin açıldığı teneffüslerde karbondioksit belirgin biçimde azalmış, kapalı kaldığı teneffüste azalmamıştır.",
     "Karbondioksit miktarı her teneffüste, pencere açılsın ya da açılmasın, azalmıştır.",
     "Karbondioksit en çok, pencerenin açıldığı teneffüslerden sonra artmıştır.",
     "Ders sürelerinde karbondioksit miktarı değişmemiş, yalnız teneffüslerde değişmiştir."],
  cel=[None,"10.00-10.10 teneffüsünde pencere kapalı kalmış, karbondioksit 1850'den 1900'e çıkmıştır.",
       "En yüksek değer (2700), pencerenin kapalı kaldığı teneffüsü izleyen derste ölçülmüştür.",
       "Her ders boyunca karbondioksit artmıştır; örneğin 08.30-09.10 arasında 600'den 1800'e çıkmıştır."],
  coz="Grafikte pencerenin açık olduğu iki teneffüste karbondioksit 1800'den 700'e ve 2700'den 800'e inmiştir. Pencerenin kapalı kaldığı teneffüste ise değer 1850'den 1900'e çıkmış, sonraki derste 2700'e ulaşmıştır. Ders boyunca öğrencilerin verdiği soluk karbondioksiti artırır; havalandırma bu birikimi giderir. 'Her teneffüste azalmıştır' çeldiricisi, kırmızı banttaki değişimi okumayan öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P03",
  k="\"Temiz hava ve solunum\" konulu poster hazırlayan Kaan, bulduğu kaynakları bazı ölçütlere göre karşılaştırıp tabloya yazdı.\n\n**Kaan'ın tablosuna göre posterde kullanması en uygun olan iki kaynak hangileridir?**",
  s=["Sağlık Bakanlığının resmî sitesi ve fen bilimleri ders kitabı",
     "Elektronik sigara satan şirketin sitesi ve Sağlık Bakanlığının resmî sitesi",
     "Adı bilinmeyen sosyal medya hesabı ve fen bilimleri ders kitabı",
     "Elektronik sigara satan şirketin sitesi ve adı bilinmeyen sosyal medya hesabı"],
  cel=[None,"Şirketin adı belli olsa da bilimsel dayanak göstermemektedir; ürün sattığı konuda tarafsız da değildir.",
       "Sosyal medya hesabının yazarı belli değildir, tarih ve bilimsel dayanak da yoktur.",
       "İki kaynak da bilimsel dayanak göstermemektedir."],
  coz="Güvenilir bir kaynağın yazarı ya da kurumu belli olmalı, güncel olmalı ve bilimsel dayanak göstermelidir. Tabloda üç ölçütü de karşılayan kaynaklar Sağlık Bakanlığının resmî sitesi ile fen bilimleri ders kitabıdır. Şirket sitesi en güçlü çeldiricidir: kurumu bellidir ama bilimsel dayanak göstermez ve sattığı ürün hakkında tarafsız bilgi vermesi beklenemez.")

t(tip="görüş değerlendirme",kalip="bağlam",z="orta",
  k="Sınıf tartışmasında öğrenciler, evde sigara içilmesinin çocuklara etkisini konuşuyor.\nEmre: \"Sigarayı babam içiyor, ben içmediğime göre bana bir zararı yok.\"\nDefne: \"Odada sigara içilmediği sürece dumanın evin başka yerlerine yayılmasının önemi yoktur.\"\nAslı: \"Sigara içilen ortamdaki duman, içmeyenlerin de solunum yollarına ulaşır; bu yüzden ev tamamen dumansız olmalıdır.\"\nBaran: \"Duman yalnız göze zarar verir, solunum sistemine etkisi yoktur.\"\n\n**Hangi öğrencinin görüşü bilimsel olarak doğrudur?**",
  s=["Aslı","Emre","Defne","Baran"],
  cel=[None,"Sigara içilen ortamda bulunan kişi dumanı solur; içmese de solunum yolları etkilenir.",
       "Duman kapı aralıklarından ve havayla evin diğer odalarına yayılır.",
       "Duman soluk yoluyla akciğerlere kadar ulaşır; yalnız gözü etkilemez."],
  coz="Sigara dumanı, ortamda bulunan herkes tarafından solunur; buna dumana maruz kalma denir ve içmeyen kişilerin solunum yolları da zarar görür. Duman odalar arasında yayıldığı için evin tamamen dumansız olması gerekir; Aslı'nın görüşü doğrudur. Emre'nin görüşü en yaygın yanılgıdır; zararın yalnız içen kişiye ait olduğunu düşünür.")

t(tip="hata bulma",kalip="görselli",z="orta",g="P04",
  k="Solunum sistemi sağlığı üzerine araştırma yapacak olan Melis, çalışma basamaklarını bir akış şemasıyla planladı. Öğretmeni şemada bir sıralama hatası olduğunu söyledi.\n\n**Melis'in akış şemasında yapılması gereken düzeltme hangisidir?**",
  s=["Bilgiler önce doğrulanmalı, sonra kaydedilmelidir.",
     "Bilgi toplama araçları, merak edilen sorudan önce belirlenmelidir.",
     "Farkındalık çalışması, bilgi toplamadan önce hazırlanmalıdır.",
     "Bilgiler kaydedildikten sonra yeniden toplanmalıdır."],
  cel=[None,"Hangi aracın kullanılacağı, cevabı aranan soruya göre seçilir; önce soru belirlenmelidir.",
       "Farkındalık çalışması, doğrulanmış bilgilere dayanmalıdır; bu yüzden en sona gelir.",
       "Bilgilerin yeniden toplanması gerekmez; sorun doğrulama ile kaydetmenin sırasındadır."],
  coz="Bir araştırmada önce merak edilen soru belirlenir, buna uygun bilgi toplama araçları seçilir ve bilgi toplanır. Toplanan bilgiler uzman görüşü ya da başka güvenilir kaynaklarla doğrulandıktan sonra kaydedilir; doğrulanmamış bilgi kaydedilirse yanlış bilgiler farkındalık çalışmasına taşınabilir. Melis'in şemasında kaydetme doğrulamadan önce gelmektedir. 'Araçlar sorudan önce belirlenmeli' çeldiricisi, aracın soruya göre seçildiğini gözden kaçıran öğrenciyi yakalar.")

t(tip="D-Y değerlendirme",kalip="görselli",z="zor",g="P05",
  k="Sağlık bilgisi dersinde öğretmen bir tanılayıcı dallanmış ağaç hazırladı. Öğrenci ilk ifadeden başlıyor; doğru bulduğu ifadede D, yanlış bulduğunda Y okunu izliyor.\n\n**Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?**",
  s=["5","6","7","2"],
  cel=[None,"Yeşilay'ın bağımlılıkla mücadele eden bir kuruluş olduğunu bilmeyen öğrenci son ifadede Y der ve 6. çıkışa ulaşır.",
       "Havalandırmanın önemini bilmeyen öğrenci ikinci basamakta Y der, sonra beslenme ifadesine D diyerek 7. çıkışa ulaşır.",
       "Sigara dumanının yalnız içene zarar verdiğini düşünen öğrenci ilk ifadede D der; spor ifadesine D, egzoz ifadesine Y diyerek 2. çıkışa ulaşır."],
  coz="'Sigara dumanı yalnız içen kişiye zarar verir.' ifadesi yanlıştır; duman ortamdaki herkese ulaşır. Y okuyla 'Sınıfı teneffüslerde havalandırmak solunum sağlığını destekler.' ifadesine geçilir; bu doğrudur. D okuyla 'Yeşilay, bağımlılıkla mücadele eden bir kuruluştur.' ifadesine ulaşılır; bu da doğru olduğu için D okuyla 5. çıkışa varılır. 2. çıkış en güçlü çeldiricidir; dumanın çevredekilere etkisini bilmeyen öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P06",
  k="Bir sağlık belgeselinde, soluk borusunun iç yüzeyi iki farklı kişide büyütülerek gösterildi: biri temiz havada yaşayan bir kişiye, diğeri yıllarca sigara dumanı soluyan bir kişiye aittir.\n\n**Kesitlere göre sigara dumanı soluyan kişide sabahları öksürüğün sık görülmesinin nedeni hangisidir?**",
  s=["Tüy benzeri yapılar zarar gördüğü için tozlu ve koyu sıvı yukarı taşınamaz, vücut onu öksürükle atmaya çalışır.",
     "Tüy benzeri yapılar çoğaldığı için sıvı tabakası çok hızlı taşınır ve boğazı tahriş eder.",
     "Sıvı tabakası tamamen kaybolduğu için soluk borusu kurur ve kapanır.",
     "Duman, soluk borusundaki kıkırdak halkaları erittiği için hava yolu daralır."],
  cel=[None,"2. kesitte tüy benzeri yapılar çoğalmamış, kırılmış ve yatmıştır.",
       "2. kesitte sıvı tabakası kaybolmamış, tersine kalınlaşmış ve koyulaşmıştır.",
       "Kesitlerde kıkırdak halkalar gösterilmemiştir; duman halkaları eritmez."],
  coz="1. kesitte tüy benzeri yapılar dik ve sıktır; oklar, tozları taşıyan sıvının gırtlağa doğru taşındığını gösterir. 2. kesitte bu yapıların çoğu kırılmış ya da yatmış, sıvı tabakası kalınlaşıp kurum parçacıklarıyla dolmuş ve taşıma okları kaybolmuştur. Temizleme sistemi çalışmadığı için biriken sıvı öksürükle atılmaya çalışılır. 'Sıvı tabakası kaybolmuştur' çeldiricisi, kesitteki kalın ve koyu tabakayı gözden kaçıran öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P07",
  k="Bir çevre mühendisi, üç farklı evin salonunda havadaki duman parçacıklarını ölçüp sütun grafiğinde gösterdi.\n\n**Ölçüm sonuçlarına göre aşağıdaki çıkarımlardan hangisi yapılabilir?**",
  s=["Sigara balkonda içilse bile evin içindeki duman parçacıkları artmaktadır.",
     "Sigara balkonda içilirse evin havası sigara içilmeyen evdeki kadar temiz olur.",
     "Salonda sigara içilmesi duman parçacıklarını yalnız iki katına çıkarmaktadır.",
     "Sigara içilmeyen evin havasında hiç duman parçacığı yoktur."],
  cel=[None,"Balkonda içilen evde değer 35, içilmeyen evde 12'dir; ev havası aynı temizlikte değildir.",
       "Salonda içilen evde değer 160'tır; bu, içilmeyen evdekinin (12) on katından fazladır.",
       "Sigara içilmeyen evde de 12 birim parçacık ölçülmüştür; bu parçacıklar başka kaynaklardan gelir."],
  coz="Grafikte sigara içilmeyen evde 12, balkonda içilen evde 35, salonda içilen evde 160 birim duman parçacığı ölçülmüştür. Balkonda içilen evdeki değerin içilmeyen evdekinin yaklaşık üç katı olması, dumanın kapı ve pencerelerden eve girdiğini gösterir. 'Balkonda içmek yeterlidir' çeldiricisi, en sık karşılaşılan yanlış uygulamayı temsil eder.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="kolay",sira=True,dogru="I ve III",
  k="Okul panosu için \"Nefesine iyi bak\" köşesi hazırlayan Gizem, şu davranışları listeledi:\nI. Tozlu ortamda temizlik yaparken maske takmak\nII. Kış aylarında evin pencerelerini hiç açmamak\nIII. Hafta sonları açık havada yürüyüş ve bisiklet gibi etkinliklere katılmak\n\n**Gizem'in listesindeki davranışlardan hangileri solunum sisteminin sağlığını destekler?**",
  s=ONC,
  cel=["III de doğru bir davranıştır; açık havadaki sportif etkinlikler solunum kaslarını çalıştırır.",
       "II yanlış bir uygulamadır; kışın da ortam kısa sürelerle havalandırılmalıdır.",None,
       "II yanlış bir uygulamadır; ayrıca I doğru olduğu hâlde bu seçenekte yer almaz."],
  coz="Maske, tozlu ortamda soluk yoluna giren parçacıkları azaltır (I). Açık havada yürüyüş ve bisiklet gibi etkinlikler hem temiz hava solunmasını sağlar hem de solunum kaslarını çalıştırır (III). Kışın pencerelerin hiç açılmaması iç ortamda karbondioksit, toz ve kirli havanın birikmesine yol açar; II yanlış bir uygulamadır. 'I ve II' çeldiricisi, ısınmayı solunum sağlığının önüne koyan öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="kolay",g="P08",
  k="Her sabah okula yürüyerek giden Ozan'ın evinden okuluna iki farklı yol bulunuyor. Ozan, yolları gösteren bir harita çizdi.\n\n**Ozan solunum sistemi sağlığını göz önünde bulundurursa hangi yolu seçmeli ve neden?**",
  s=["2. yolu; yol ağaçlık parktan geçtiği için egzoz ve fabrika dumanından uzaktır.",
     "1. yolu; daha kısa olduğu için solunan kirli hava miktarı daha azdır.",
     "1. yolu; araçların çok olduğu yolda rüzgâr dumanı hemen dağıtır.",
     "2. yolu; yol daha uzun olduğu için daha az soluk alınır."],
  cel=[None,"1. yol kısa olsa da egzoz ve fabrika dumanının yoğun olduğu yerden geçer; yürüyüş boyunca kirli hava solunur.",
       "Haritada 1. yol boyunca araçlardan ve fabrikadan çıkan duman görülmektedir; havanın temiz olduğu söylenemez.",
       "Uzun yolda daha az değil, daha çok soluk alınır; tercih nedeni havanın temizliğidir."],
  coz="Haritada turuncu yol, yoğun trafiğin ve dumanı tüten bir fabrikanın yanından geçer; mavi yol ise ağaçlık bir parkın içinden ilerler. Biraz daha uzun olsa da mavi yol (2. yol) egzoz ve fabrika dumanından uzak olduğu için solunum sağlığına daha uygundur. 1. yolu kısalığı nedeniyle seçen çeldirici, yolun uzunluğunu havanın temizliğinden önemli sayan öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P09",
  k="Bir spor bilimci, aynı yaştaki iki öğrenci grubunda bir solukta verilebilen en fazla hava miktarını altı ay boyunca her ay ölçtü. Gruplardan biri haftada üç gün yüzdü, diğeri düzenli spor yapmadı.\n\n**Bilimcinin çizgi grafiğine dayanarak hangi sonuca varılabilir?**",
  s=["Düzenli yüzme, bir solukta verilebilen hava miktarını spor yapmamaya göre daha çok artırmıştır.",
     "İki grubun ölçümleri altı ay boyunca birbirine eşit kalmıştır.",
     "Spor yapmayan grubun değerleri altı ayda azalmıştır.",
     "Yüzen grubun değerleri ilk aydan sonra artmayı bırakmıştır."],
  cel=[None,"Başlangıçta iki grup da 2,6 L iken 6. ayda yüzen grup 3,25 L, spor yapmayan grup 2,7 L'ye ulaşmıştır.",
       "Spor yapmayan grubun değerleri azalmamış, çok az (2,6'dan 2,7'ye) artmıştır.",
       "Yüzen grubun değerleri her ay artmayı sürdürmüştür."],
  coz="Grafikte iki grup da 0. ayda 2,6 L ile başlamıştır. Altı ay sonunda yüzen grup 3,25 L'ye çıkarken spor yapmayan grup yalnız 2,7 L'ye ulaşmıştır. Aradaki fark, düzenli sporun solunum kaslarını güçlendirip bir solukta verilebilen hava miktarını artırdığını gösterir. 'Spor yapmayan grubun değerleri azalmıştır' çeldiricisi, küçük artışı gözden kaçıran öğrenciyi yakalar.")

t(tip="hipotez sınama",kalip="görselli",z="zor",g="P10",
  k="Okul rehberlik servisi, dört sınıfta bir hafta boyunca teneffüslerde pencerenin kaç kez açıldığını ve derste uyku hâli bildiren öğrenci sayısını kaydetti.\n\n**Kayıtlar aşağıdaki hipotezlerden hangisini destekler?**",
  s=["Sınıfın teneffüslerde havalandırılma sıklığı azaldıkça derste uyku hâli bildiren öğrenci sayısı artar.",
     "Derste uyku hâli yalnız öğrencilerin gece geç yatmasından kaynaklanır.",
     "Pencerenin açılma sıklığı derste uyku hâlini etkilemez.",
     "Sınıf mevcudu arttıkça derste uyku hâli bildiren öğrenci sayısı artar."],
  cel=[None,"Kayıtlarda uyku düzeniyle ilgili bir veri yoktur; bu hipotez bu verilerle sınanamaz.",
       "Pencere açılma sayısı 30'dan 0'a indikçe uyku hâli bildiren öğrenci 3'ten 19'a çıkmıştır; bir ilişki görülmektedir.",
       "Tabloda sınıf mevcutları verilmemiştir; bu hipotez sınanamaz."],
  coz="Tabloda pencerenin açıldığı teneffüs sayısı 7-A'dan 7-D'ye doğru 30, 15, 5 ve 0'a inerken, uyku hâli bildiren öğrenci sayısı 3, 8, 14 ve 19'a çıkmıştır. Bu düzenli ilişki, havalandırma azaldıkça uyku hâlinin arttığı hipotezini destekler; havalandırılmayan sınıfta karbondioksit birikir. Uyku düzeni ve sınıf mevcudu çeldiricileri, tabloda verisi olmayan değişkenlere dayanır.")

t(tip="olumsuz kök",kalip="bağlam",z="kolay",
  k="Solunum sisteminin sağlığıyla ilgili bir araştırma yapacak olan Sude, bilgi toplayabileceği yerleri sıraladı.\n\n**Sude'nin sıraladığı yerlerden hangisi güvenilir bir bilgi kaynağı değildir?**",
  s=["Kimin yazdığı belli olmayan ve elden ele dolaşan bir mesaj zinciri",
     "Sağlık Bakanlığının resmî internet sitesi",
     "Okul kütüphanesindeki güncel fen bilimleri kitapları",
     "Göğüs hastalıkları uzmanı bir hekimle yapılan görüşme"],
  cel=[None,"Resmî kurum siteleri, uzmanlarca hazırlanan güvenilir bilgiler sunar.",
       "Güncel ve yayımlayanı belli kitaplar güvenilir basılı kaynaklardır.",
       "Alan uzmanıyla görüşme, bilgiye ulaşmanın ve bilgiyi doğrulamanın güvenilir yollarındandır."],
  coz="Güvenilir bir kaynağın yazarı ya da kurumu belli olmalı ve bilgisi bilimsel dayanağa sahip olmalıdır. Resmî kurum siteleri, güncel ders ve kütüphane kitapları ile alan uzmanları bu özellikleri taşır. Yazarı belli olmayan, elden ele dolaşan mesajlar ise kontrol edilmemiş bilgi içerebilir; bu yüzden güvenilir kaynak sayılmaz.")

t(tip="model-benzetme",kalip="görselli",z="orta",g="P11",
  k="Aşçılık atölyesindeki ocak davlumbazının filtresi, yeni hâliyle ve uzun süre temizlenmeden kullanıldıktan sonraki hâliyle çizildi. Fen öğretmeni, filtreyi solunum yolundaki temizleyici yapılara benzetti.\n\n**Bu benzetmeye göre aşağıdaki açıklamalardan hangisi en uygundur?**",
  s=["Dumanlı ortamda sürekli bulunmak, solunum yolundaki temizleyici yapıların kirle dolup görevini yapamamasına benzer.",
     "Filtrenin kirlenmesi, solunum yolunun her soluktan sonra kendini tamamen temizlediğini gösterir.",
     "Filtre kirlendikçe daha iyi süzdüğü gibi, duman solunum yolunun temizleme gücünü artırır.",
     "Filtrenin yeni hâli, sigara dumanı soluyan bir kişinin solunum yoluna benzer."],
  cel=[None,"Kirlenmiş filtre kendini temizlememiştir; çizim, kirin biriktiğini gösterir.",
       "Çizimde kirlenen filtrenin delikleri tıkanmıştır; tıkalı filtre daha iyi değil, daha kötü süzer.",
       "Yeni filtre temiz ve açıktır; sigara dumanı soluyan kişinin yolu ise kirlenmiş filtreye benzer."],
  coz="Çizimde yeni filtrenin delikleri açık, uzun süre kullanılanın ise koyu ve yapışkan bir tabakayla tıkalıdır. Solunum yolundaki kıllar, mukus ve tüy benzeri yapılar da havayı süzen bir filtre gibi çalışır; dumanlı ortamlarda sürekli kalınırsa bu yapılar kirle dolar ve görevini yapamaz. 'Filtre kirlendikçe daha iyi süzer' çeldiricisi, tıkanmanın süzme işini bozduğunu gözden kaçıran öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="görselli",z="kolay",g="P12",
  k="Grup çalışmasında \"Temiz hava kampanyası\" düzenleyen öğrenciler, yapacakları işleri kartlara yazdı ama kartlar karıştı.\n\n**Grubun çalışmayı doğru yürütmesi için kartları hangi sırayla uygulaması gerekir?**",
  s=["2 - 4 - 3 - 1","4 - 2 - 3 - 1","2 - 4 - 1 - 3","2 - 3 - 4 - 1"],
  cel=[None,"Bilgi toplamaya başlamadan önce hangi sorunun araştırılacağı belirlenmelidir.",
       "Afiş asıldıktan sonra yapılan doğrulama, yanlış bilginin yayılmasını önleyemez.",
       "Henüz toplanmamış bilgiler doğrulanamaz; bilgi toplama (4) doğrulamadan (3) önce gelir."],
  coz="Çalışma, konunun seçilip merak edilen sorunun yazılmasıyla başlar (2). Ardından güvenilir sitelerden ve kitaplardan bilgi toplanır (4), toplanan bilgiler öğretmene ve okul hemşiresine danışılarak doğrulanır (3), en son hazırlanan afiş okul koridoruna asılır (1). '2 - 4 - 1 - 3' çeldiricisi, doğrulanmadan yayımlanan bilginin farkındalık çalışmasına zarar verebileceğini gözden kaçıran öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P13",
  k="Biyoloji öğretmeni, iki özdeş cam tüpün içine pamuk yerleştirip pompa yardımıyla tüplerden hava geçirdi. Gösterinin sonundaki durum çizimde verilmiştir.\n\n**Gösterideki gözleme dayanarak aşağıdakilerden hangisi söylenebilir?**",
  s=["Sigara dumanındaki bazı maddeler geçtiği yüzeylere yapışarak birikir.",
     "Sigara dumanı tüpteki pamuğu temizlemiştir.",
     "Oda havası pamuğu sigara dumanından daha çok kirletmiştir.",
     "İki tüpten geçen hava aynı maddeleri taşımaktadır."],
  cel=[None,"2. tüpteki pamuk beyazlığını kaybedip sararmıştır; temizlenmemiştir.",
       "Oda havası geçen 1. tüpteki pamuk beyaz kalmıştır.",
       "Pamukların farklı renge dönmesi, iki havanın farklı maddeler taşıdığını gösterir."],
  coz="Çizimde oda havası geçirilen 1. tüpteki pamuk beyaz kalmış, ucuna yanan sigara takılan 2. tüpteki pamuk sarı-kahverengiye dönmüştür. Bu gözlem, sigara dumanındaki bazı maddelerin geçtiği yüzeylere yapışıp biriktiğini gösterir; solunum yolunda da duman benzer biçimde iz bırakır. 'İki tüpten geçen hava aynı maddeleri taşır' çeldiricisi, iki pamuk arasındaki renk farkını yorumlamayan öğrenciyi yakalar.")

t(tip="deney tasarımı",kalip="görselli",z="zor",g="P14",
  k="Hande, \"Yol kenarındaki havada sınıf havasından daha çok toz vardır.\" hipotezini sınamak için vazelin sürülmüş camları farklı yerlere bırakıp camlara yapışan tozu karşılaştırmayı planladı. Planını tabloya yazdı.\n\n**Hande'nin deney planındaki hata hangisidir?**",
  s=["3. camda bekleme süresi ve vazelin katı diğerlerinden farklı olduğu için karşılaştırma güvenilir olmaz.",
     "Camların farklı yerlere konulması hatalıdır; hepsi aynı yere konulmalıdır.",
     "Deneyde camlara vazelin sürülmesi gerekmez; toz kuru cama da aynı biçimde yapışır.",
     "1. ve 2. camların bekleme süreleri birbirinden farklıdır."],
  cel=[None,"Camların konulduğu yer, deneyde bilerek değiştirilen bağımsız değişkendir; değişmesi gerekir.",
       "Vazelin tozun cama tutunmasını sağlar; asıl sorun vazelin miktarının camlar arasında farklı olmasıdır.",
       "Tabloda 1. ve 2. camların bekleme süreleri aynıdır (1 gün)."],
  coz="Hipotezde sınanan değişken camın konulduğu yerdir; bunun dışındaki bütün koşullar aynı tutulmalıdır. Tabloda 3. cam 3 gün beklemekte ve kalın vazelin katına sahiptir; bu cama daha çok toz yapışsa bile bunun yerden mi, süreden mi, vazelin miktarından mı kaynaklandığı anlaşılamaz. 'Camlar aynı yere konulmalı' çeldiricisi, bağımsız değişkeni sabit tutulması gereken bir koşul sanan öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="orta",g="P15",
  k="Rüzgârlı bir günde parka giden bir anne, iki çocuğuyla oyun alanında oynuyor. Yakındaki bankta oturan bir kişi sigara içiyor.\n\n**Çizimdeki duruma göre annenin çocukların solunum sağlığı için yapabileceği en uygun davranış hangisidir?**",
  s=["Çocuklarıyla dumanın gelmediği, rüzgârın geldiği taraftaki oyun alanına geçmek",
     "Dumanın rüzgârla dağılacağını düşünerek aynı yerde oynamaya devam etmek",
     "Çocukların ağızlarından soluk almalarını söyleyerek aynı yerde kalmak",
     "Dumanın geldiği yöndeki bankın hemen yanına giderek oyunu orada sürdürmek"],
  cel=[None,"Çizimde rüzgâr dumanı doğrudan çocukların bulunduğu alana taşımaktadır.",
       "Ağızdan soluk almak dumanı engellemez; tersine, burnun süzme işlevini devre dışı bırakır.",
       "Bankın yanına gitmek dumanın kaynağına yaklaşmak demektir."],
  coz="Çizimde ağaçlar, bayrak ve duman izi rüzgârın soldan sağa estiğini gösterir; banktaki kişinin dumanı da sağdaki oyun alanına, çocukların üzerine taşınmaktadır. Sol taraftaki boş salıncaklar rüzgârın geldiği yöndedir ve duman oraya ulaşmaz. 'Duman rüzgârla dağılır' çeldiricisi, dumanın rüzgârla çocuklara doğru taşındığını gözden kaçıran öğrenciyi yakalar.")

t(tip="bilgi doğrulama",kalip="bağlam",z="orta",
  k="Sosyal medyada \"Elektronik sigaradan çıkan şey yalnızca su buharıdır, akciğerlere hiçbir zararı yoktur.\" yazılı bir paylaşım gören Kerem, bu bilginin doğru olup olmadığını öğrenmek istiyor.\n\n**Kerem'in bu bilgiyi doğrulamak için yapması gereken en uygun davranış hangisidir?**",
  s=["Bilgiyi Sağlık Bakanlığı gibi resmî kaynaklardan araştırıp bir uzmana ya da öğretmenine danışmak",
     "Paylaşımın çok beğeni aldığını görüp bilgiyi doğru kabul etmek",
     "Paylaşımı arkadaşlarına gönderip ne düşündüklerini sormak",
     "Elektronik sigara satan bir mağazanın görevlisine bilginin doğruluğunu sormak"],
  cel=[None,"Beğeni sayısı bir bilginin doğruluğunu göstermez.",
       "Arkadaşların düşünceleri uzman görüşü yerine geçmez; bilgi doğrulanmadan yayılmış olur.",
       "Ürünü satan kişi bu konuda tarafsız bir kaynak değildir."],
  coz="Bir bilgiyi doğrulamak için güvenilir kaynaklara (resmî kurum siteleri, bilimsel kitaplar) başvurmak ve uzman görüşü almak gerekir. Elektronik sigara buharında akciğerlere zarar verebilen maddeler bulunduğu resmî sağlık kaynaklarında yer alır. Satıcıya sormak en güçlü çeldiricidir; satış yapan kişi ürün hakkında tarafsız bilgi vermeyebilir.")

t(tip="veri yorumlama",kalip="grafikli",z="kolay",g="P16",
  k="Bir ortaokulda solunum sağlığı farkındalık haftası düzenlendi. Etkinlikten önce ve sonra 30 öğrenciye aynı sorular soruldu ve doğru cevap verenlerin sayısı sütun grafiğine aktarıldı.\n\n**Anket grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
  s=["Etkinlikten sonra üç konuda da doğru cevap veren öğrenci sayısı artmıştır.",
     "Etkinlikten önce en az bilinen konu havalandırmanın önemidir.",
     "Etkinlik, Yeşilay'ın görevini bilen öğrenci sayısını değiştirmemiştir.",
     "Etkinlikten sonra bütün öğrenciler üç soruya da doğru cevap vermiştir."],
  cel=[None,"Etkinlikten önce en az bilinen konu Yeşilay'ın görevidir (9 öğrenci); havalandırmayı 18 öğrenci bilmektedir.",
       "Yeşilay'ın görevini bilen öğrenci sayısı 9'dan 26'ya çıkmıştır.",
       "Etkinlikten sonraki değerler 27, 29 ve 26'dır; 30 öğrencinin hepsi doğru cevap vermemiştir."],
  coz="Grafikte etkinlikten önceki değerler 12, 18 ve 9; sonraki değerler 27, 29 ve 26'dır. Üç konuda da doğru cevap veren öğrenci sayısı artmıştır; en büyük artış Yeşilay'ın görevini bilenlerde (9'dan 26'ya) görülmüştür. 'Bütün öğrenciler doğru cevap vermiştir' çeldiricisi, artışı tamamlanmış sanan öğrenciyi yakalar.")

t(tip="eşleştirme",kalip="görselli",z="kolay",g="P17",
  k="Sağlık hizmetlerini tanıtan bir sınıf etkinliğinde üç farklı kişinin ihtiyacı kartlara yazıldı.\n\n**Kartlardaki ihtiyaçlar sırasıyla hangi kurum ya da hizmetle karşılanabilir?**",
  s=["1: ALO 171 Sigara Bırakma Danışma Hattı, 2: Yeşilay, 3: Aile hekimi",
     "1: Yeşilay, 2: Aile hekimi, 3: ALO 171 Sigara Bırakma Danışma Hattı",
     "1: Aile hekimi, 2: ALO 171 Sigara Bırakma Danışma Hattı, 3: Yeşilay",
     "1: ALO 171 Sigara Bırakma Danışma Hattı, 2: Aile hekimi, 3: Yeşilay"],
  cel=[None,"Okullara gönüllü eğitmenlerle seminer veren kuruluş Yeşilay'dır; aile hekimi seminer düzenlemez.",
       "Telefonla sigara bırakma danışmanlığı ALO 171 hattından alınır; aile hekimi yüz yüze muayene yapar.",
       "Kendi sağlık durumunu kontrol ettirmek isteyen kişi hekime başvurmalıdır; Yeşilay muayene yapmaz."],
  coz="Sağlık Bakanlığının ALO 171 Sigara Bırakma Danışma Hattı, sigarayı bırakmak isteyenlere telefonla ücretsiz destek verir (1). Yeşilay, bağımlılıkla mücadele eden ve okullarda farkındalık eğitimleri düzenleyen bir kuruluştur (2). Kişinin kendi sağlık durumunu kontrol ettirmesi için başvuracağı ilk yer aile hekimidir (3). Son seçenek en güçlü çeldiricidir; Yeşilay'ın muayene hizmeti verdiğini sanan öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="uzun şıklı",z="orta",
  k="Ayten'in dedesi 40 yıldır sigara içiyor ve artık bırakmak istiyor; ancak birkaç kez tek başına denediğini ve başaramadığını söylüyor.\n\n**Ayten'in dedesine yapabileceği en uygun öneri hangisidir?**",
  s=["Aile hekimine ya da sigara bırakma polikliniğine başvurmasını ve ALO 171 hattından destek almasını önermek",
     "Sigarayı birden bırakmak zor olduğu için sigara yerine nargile içmeye başlamasını önermek",
     "Bırakmayı denemekten vazgeçip yalnız sigarayı balkonda içmesini önermek",
     "İnternette gördüğü, yazarı belli olmayan bir \"kesin bırakma\" ürününü satın almasını önermek"],
  cel=[None,"Nargile de tütün içerir ve bağımlılık yapar; bir bağımlılık başka biriyle değiştirilmiş olur.",
       "Balkonda içmek dumanı evden tamamen uzaklaştırmaz ve dedenin kendi sağlığını korumaz.",
       "Kaynağı belli olmayan ürünler güvenilir değildir; bırakma desteği sağlık kuruluşlarından alınmalıdır."],
  coz="Bağımlılık, kişinin isteğini tek başına kontrol etmesini zorlaştırır; bu yüzden uzman desteği önemlidir. Sağlık Bakanlığına bağlı sigara bırakma poliklinikleri, aile hekimleri ve ALO 171 Sigara Bırakma Danışma Hattı ücretsiz destek sunar. Nargileyi öneren seçenek en güçlü çeldiricidir; nargile sigaranın zararsız bir yerine geçmez, kendisi de bağımlılık yapar.")

t(tip="varsayım",kalip="görselli",z="zor",g="P18",
  k="Kış aylarında sobayla ısınan iki evin salonu çizildi. Evlerde aynı soba yanıyor ve aynı sayıda kişi bulunuyor; tek fark pencerelerin durumudur.\n\n**2. evdeki aile pencereleri aynı biçimde bütün kış kapalı tutarsa ne olması beklenir?**",
  s=["Evin havasında duman, karbondioksit ve tozlar birikir; solunan havanın kalitesi düşer.",
     "Kapalı pencereler dışarıdaki kirli havayı engellediği için ev havası giderek temizlenir.",
     "Evdeki oksijen miktarı artar, çünkü dışarıya hava kaçmaz.",
     "Soba evdeki havayı yaktığı için hava kendiliğinden yenilenir."],
  cel=[None,"İçeride oluşan karbondioksit ve duman dışarı çıkamadığı için ev havası temizlenmez, kirlenir.",
       "Hava değişmeyen ortamda kişiler ve soba oksijeni kullanır; oksijen artmaz.",
       "Sobanın yanması ev havasını yenilemez; tersine havayı kirletir."],
  coz="Çizimde 1. evde pencerenin üst kısmı aralanmış ve ev havası berrak görünmektedir; 2. evde pencerelerin kenarları bantlanmış ve odanın üst kısmında gri bir pus birikmiştir. Kişilerin verdiği soluk ve sobanın yanması havaya karbondioksit ve duman katar; havalandırılmayan evde bunlar birikir. 'Kapalı pencere havayı temizler' çeldiricisi, iç ortam kirliliğini gözden kaçıran öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="orta",g="P19",sira=True,dogru="I ve III",
  k="Selim bir hafta boyunca bazı alışkanlıklarını bir tabloya kaydetti. Rehber öğretmeni tabloyu okuyup şu yorumları yaptı:\nI. Salı, solunum sistemi sağlığı açısından haftanın en olumsuz günüdür.\nII. Selim'in sınıfı haftanın her günü havalandırılmıştır.\nIII. Selim'in spor yaptığı günlerin hiçbirinde dumanlı ortamda bulunmamıştır.\n\n**Selim'in tablosu bu yorumlardan hangilerini destekler?**",
  s=ONC,
  cel=["III de desteklenir; spor yapılan pazartesi, çarşamba ve cuma günlerinde dumanlı ortam 'Hayır' yazılıdır.",
       "II desteklenmez; salı ve cuma günleri sınıf havalandırılmamıştır.",None,
       "II desteklenmez; ayrıca I desteklendiği hâlde bu seçenekte yer almaz."],
  coz="Salı günü spor yapılmamış, sınıf havalandırılmamış ve dumanlı ortamda bulunulmuştur; üç olumsuzluğun bir arada olduğu tek gün salıdır (I). Tabloda salı ve cuma günleri havalandırma 'Hayır' olduğundan II desteklenmez. Spor yapılan pazartesi, çarşamba ve cuma günlerinin hepsinde dumanlı ortamda bulunulmamıştır (III). 'I ve II' çeldiricisi, havalandırma sütununu dikkatle okumayan öğrenciyi yakalar.")

t(tip="gözlem yorumlama",kalip="görselli",z="kolay",g="P20",
  k="Evin çatı katını temizleyen Ceren'in iki farklı günde temizlik yaparken çizilmiş durumu görülüyor.\n\n**Hangi durumda Ceren solunum sistemini daha iyi korumaktadır ve neden?**",
  s=["1. durumda; maske takmış ve pencereyi açmış olduğu için daha az toz solur.",
     "2. durumda; ağzından soluk aldığı için toz burnuna girmez.",
     "1. durumda; pencere açık olduğu için tozun hepsi kendiliğinden dışarı çıkar.",
     "2. durumda; pencere kapalı olduğu için dışarıdan toz girmez."],
  cel=[None,"Ağızdan alınan hava burunda süzülmez; toz doğrudan soluk yollarına ulaşır.",
       "Açık pencere tozun bir kısmının dağılmasını sağlar ama hepsini uzaklaştırmaz; asıl koruyucu maskedir.",
       "Tozun kaynağı içerideki eşyalardır; kapalı pencere içerideki tozu odada tutar."],
  coz="Çizimde 1. durumda Ceren burnunu ve ağzını kapatan bir maske takmış, küçük pencere açıktır; 2. durumda maske yoktur, ağzı açıktır ve pencere kapalıdır. Maske soluk yoluna giren toz miktarını azaltır, açık pencere ise odadaki tozlu havanın yenilenmesine yardım eder. 'Pencere açık olduğu için tozun hepsi çıkar' çeldiricisi, maskenin asıl koruyucu olduğunu gözden kaçıran öğrenciyi yakalar.")

t(tip="hipotez sınama",kalip="uzun şıklı",z="orta",
  k="Okul spor kulübündeki Efe, \"Düzenli spor yapan öğrenciler soluklarını daha uzun süre tutabilir.\" hipotezini sınamak istiyor.\n\n**Efe'nin hipotezini sınamak için yapacağı en uygun çalışma hangisidir?**",
  s=["Aynı yaştaki, düzenli spor yapan ve yapmayan öğrencilerin soluk tutma sürelerini aynı koşullarda kronometreyle ölçüp karşılaştırmak",
     "Yalnız düzenli spor yapan öğrencilerin soluk tutma sürelerini ölçüp en uzun süreyi kaydetmek",
     "Öğrencilere soluklarını ne kadar tutabildiklerini tahmin etmelerini söyleyip tahminleri karşılaştırmak",
     "Spor yapan öğrencilerin soluk tutma sürelerini havuzda, yapmayanlarınkini sınıfta ölçmek"],
  cel=[None,"Spor yapmayan öğrenciler ölçülmediği için karşılaştırma yapılamaz.",
       "Tahminler ölçüm değildir; hipotez ölçülebilir verilerle sınanır.",
       "Ölçümlerin farklı ortamlarda yapılması, sonucun spordan mı ortamdan mı kaynaklandığını belirsizleştirir."],
  coz="Hipotezde karşılaştırılan iki grup vardır: düzenli spor yapanlar ve yapmayanlar. Doğru bir çalışmada iki grubun soluk tutma süresi, yaş ve ortam gibi diğer koşullar aynı tutularak ölçülmeli ve karşılaştırılmalıdır. Son seçenek en güçlü çeldiricidir; iki grubu ölçer ama ortamı da değiştirdiği için sonuç güvenilir olmaz.")

t(tip="veri yorumlama",kalip="grafikli",z="zor",g="P21",
  k="Kömürle ısınmanın yaygın olduğu bir ilçede havadaki toz parçacıklarının aylık ortalaması sütun grafiğiyle gösterildi. Kesikli çizgi, sağlık için önerilen sınır değeri gösteriyor.\n\n**Grafiğe dayanarak ilçedeki okullara yapılabilecek en uygun öneri hangisidir?**",
  s=["Kasım-mart döneminde hava kirliliğinin yüksek olduğu günlerde açık havadaki uzun koşu etkinlikleri ertelensin.",
     "Haziran-ağustos döneminde değerler en yüksek olduğu için açık hava etkinlikleri yazın kaldırılsın.",
     "Değerler bütün yıl sınırın altında olduğu için herhangi bir önlem alınmasına gerek yok.",
     "Değerler nisan ayında en yüksek olduğu için bahar şenlikleri kapalı alanda yapılsın."],
  cel=[None,"Haziran-ağustos döneminde değerler (33-35) yılın en düşük değerleridir.",
       "Ocak, şubat, mart, kasım ve aralık aylarında değerler sınırın (50) üstündedir.",
       "Nisan ayındaki değer (48) sınırın altındadır ve en yüksek değer değildir."],
  coz="Grafikte kasım (85), aralık (100), ocak (95), şubat (88) ve mart (70) değerleri sınır değerin (50) üstündedir; bu aylar ısınma için kömür yakılan soğuk aylardır. Hava kirliliğinin yüksek olduğu günlerde açık havada uzun süre yoğun spor yapmak daha çok kirli hava solunmasına yol açar; bu nedenle bu dönemde etkinliklerin hava durumuna göre planlanması uygundur. Yaz aylarını seçen çeldirici, grafiği ters okuyan öğrenciyi yakalar.")

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P22",
  k="Okul kantininde aynı gün öğle yemeği alan üç öğrencinin tepsileri çizildi.\n\n**Tepsilere göre vücut direncini destekleyerek solunum sisteminin sağlığına en çok katkı sağlayan beslenme hangi öğrenciye aittir?**",
  s=["Kerem","Nil","Tuna","Nil ve Tuna"],
  cel=[None,"Nil'in tepsisinde sebze, meyve ve baklagil yoktur; yağlı ve şekerli yiyecekler ağırlıktadır.",
       "Tuna'nın tepsisi tatlı, cips ve meyve suyundan oluşur; dengeli bir öğün değildir.",
       "İki tepside de sebze ve meyve gibi besin öğeleri eksiktir."],
  coz="Kerem'in tepsisinde et, mercimek çorbası, sebzeli salata, tam tahıllı ekmek, portakal ve ayran vardır; bu öğün farklı besin gruplarını içerdiği için yeterli ve dengelidir. Yeterli ve dengeli beslenme vücudun direncini destekleyerek solunum sisteminin sağlığına katkı sağlar. Tuna'nın tepsisindeki meyve suyu çeldiricidir; tek başına meyve suyu sebze ve meyvenin yerini tutmaz.")

t(tip="varsayım",kalip="bağlam",z="zor",
  k="Bir okulun önünde servis araçları her sabah 20 dakika boyunca motorları çalışır hâlde bekliyor. Okul aile birliği, servislerin okul kapısının 30 metre uzağındaki ağaçlık alanda motorlarını kapatarak beklemesini kararlaştırdı.\n\n**Bu karar uygulanırsa okul kapısında sabah saatlerinde beklenen değişim hangisidir?**",
  s=["Öğrencilerin okula girerken soludukları egzoz dumanı azalır.",
     "Servislerin uzakta beklemesiyle okul kapısındaki hava kirliliği artar.",
     "Okul kapısındaki hava değişmez, çünkü egzoz dumanı havada hemen kaybolur.",
     "Öğrencilerin solunum sistemi sağlığı yalnız akşam saatlerinde iyileşir."],
  cel=[None,"Motorlar kapatılıp araçlar uzaklaştırıldığında kapıdaki egzoz kaynağı ortadan kalkar; kirlilik artmaz.",
       "Egzoz dumanı havada hemen kaybolmaz; çalışan motorların yakınında birikir.",
       "Değişim, servislerin beklediği sabah saatlerinde ve kapının önünde beklenir."],
  coz="Çalışır hâlde bekleyen motorlar, öğrencilerin geçtiği kapının önüne sürekli egzoz dumanı verir. Servisler motorlarını kapatıp kapıdan uzakta bekledikçe bu kaynak ortadan kalkar ve öğrencilerin okula girerken soludukları kirli hava azalır. 'Egzoz havada hemen kaybolur' çeldiricisi, kirliliğin kaynağın yakınında biriktiğini gözden kaçıran öğrenciyi yakalar.")

t(tip="karar-tercih",kalip="görselli",z="zor",g="P23",
  k="Okul sağlık kulübü, 7. sınıflarda yaptığı anketin sonuçlarını tabloya aktardı. Her sınıfta 30 öğrenci vardır. Kulüp, ilk farkındalık çalışmasını en çok ihtiyaç duyan sınıfta yapacak.\n\n**Anket tablosuna göre ilk çalışmanın yapılacağı sınıf ve konusu hangisi olmalıdır?**",
  s=["7-B; spor, açık havada vakit geçirme ve dumansız ortam",
     "7-A; evde sigara dumanından korunma",
     "7-C; yalnız teneffüste bahçeye çıkma",
     "7-D; yalnız düzenli spor yapma"],
  cel=[None,"7-A'da dumana maruz kalan öğrenci yalnız 4'tür; spor ve bahçeye çıkma oranları da en yüksektir.",
       "7-C'de bahçeye çıkan öğrenci (12) azdır ama spor yapan (18) ve dumandan uzak olan öğrenci çoktur; en çok ihtiyaç duyan sınıf değildir.",
       "7-D'de değerler 7-B'den daha iyidir; ayrıca tek bir konuya odaklanmak sorunun bütününü kapsamaz."],
  coz="7-B'de haftada 3 saatten çok spor yapan (8) ve teneffüste bahçeye çıkan (10) öğrenci sayısı en azdır; evde sigara dumanına maruz kalan öğrenci sayısı (15) ise en fazladır. Üç göstergede de en olumsuz sonuçlar bu sınıftadır; bu yüzden ilk çalışma 7-B'de, üç konuyu birlikte ele alarak yapılmalıdır. 7-C seçeneği tek bir göstergeye bakarak karar veren öğrenciyi yakalar.")

t(tip="D-Y değerlendirme",kalip="görselli",z="orta",g="P24",
  k="Yasemin, solunum sağlığı ünitesinin sonunda verilen doğru-yanlış etkinliğini cevapladı; cevapları tabloda verilmiştir.\n\n**Yasemin kaç ifadeyi doğru değerlendirmiştir?**",
  s=["2","3","1","4"],
  cel=[None,"2. ve 4. ifadeler yanlıştır ama Yasemin bunlara D demiştir; 5. ifade doğrudur ama Y demiştir. Doğru sayısı 3 olamaz.",
       "1. ve 3. ifadelerin ikisi de doğrudur ve Yasemin ikisine de D demiştir; doğru sayısı 1 değildir.",
       "Yasemin yalnız 1. ve 3. ifadeleri doğru değerlendirmiştir."],
  coz="1. ifade doğrudur (D doğru). 2. ifade yanlıştır; pencere açmak dumanı tamamen uzaklaştırmaz (D yanlış). 3. ifade doğrudur (D doğru). 4. ifade yanlıştır; sosyal ve sportif etkinlikler solunum sağlığını olumlu etkiler (D yanlış). 5. ifade doğrudur (Y yanlış). Yasemin yalnız 1. ve 3. ifadeleri doğru değerlendirmiştir. '3' çeldiricisi, 5. ifadenin doğru olduğunu gözden kaçıran öğrenciyi yakalar.")

t(tip="karşılaştırma",kalip="görselli",z="kolay",g="P25",
  k="Ders kitabındaki bir etkinlikte, aynı öğrencinin iki farklı cumartesi gününü nasıl geçirdiği çizilmiştir.\n\n**Hangi cumartesi solunum sistemi sağlığı açısından daha uygundur ve neden?**",
  s=["2. cumartesi; açık havada arkadaşlarıyla spor yapması solunum kaslarını çalıştırır.",
     "1. cumartesi; evde dinlenmek akciğerlerin daha az yorulmasını sağlar.",
     "2. cumartesi; koşmak soluk sayısını azalttığı için akciğerleri dinlendirir.",
     "1. cumartesi; kapalı odada dışarıdaki kirli havadan korunur."],
  cel=[None,"Uzun süre hareketsiz kalmak solunum kaslarını güçlendirmez; kapalı odada hava da yenilenmez.",
       "Koşarken soluk sayısı azalmaz, artar; solunum kaslarının çalışması onları güçlendirir.",
       "Çizimdeki oda perdeleri kapalı, havasız bir ortamdır; dışarıdaki hava parkta temizdir."],
  coz="1. cumartesi öğrenci perdeleri kapalı bir odada saatlerce hareketsiz oturup oyun oynamaktadır; 2. cumartesi ise açık havada arkadaşlarıyla futbol oynamaktadır. Sportif ve sosyal etkinlikler solunum kaslarını çalıştırır, açık havada vakit geçirmek de temiz hava solunmasını sağlar. 'Koşmak soluk sayısını azaltır' çeldiricisi, egzersizde soluk sayısının arttığını bilmeyen öğrenciyi yakalar.")

t(tip="neden-sonuç",kalip="görselli",z="zor",g="P26",
  k="Rehberlik dersinde, bir maddeye bağımlı hâle gelme sürecinin aşamaları bir akış şemasıyla gösterildi.\n\n**Şemaya göre bağımlılıktan korunmanın en etkili yolu aşağıdakilerden hangisidir?**",
  s=["Zinciri en başta kırmak; merak ya da özenmeyle gelen ilk teklife hayır demek",
     "Ara sıra kullanmaya başladıktan sonra kullanım sıklığını kendi isteğiyle ayarlamak",
     "Sık kullanma aşamasına gelince bırakmayı denemek",
     "Bir kez denemenin zararsız olduğunu düşünüp ilk denemeden sonra durmak"],
  cel=[None,"Şemada ara sıra kullanma, sık kullanmaya ve isteği kontrol edememeye götüren bir basamaktır.",
       "Sık kullanma aşamasında isteği kontrol etmek zorlaşır; bu, korunmanın en etkili yolu değildir.",
       "Şemaya göre ilk deneme zincirin ikinci halkasıdır; bağımlılığa giden süreç ilk denemeyle başlar."],
  coz="Şemada süreç merak ve özenmeyle başlar, ilk denemeyle sürer, ara sıra ve sık kullanmaya dönüşür, sonunda kişi isteğini kontrol edemez hâle gelir. Her basamakta bir sonrakine geçmek kolaylaşır, geri dönmek zorlaşır; bu nedenle en etkili korunma yolu zinciri en başta, ilk teklife hayır diyerek kırmaktır. 'Bir kez denemek zararsızdır' çeldiricisi, bağımlılığa götüren en yaygın düşünceyi temsil eder.")

t(tip="olumsuz kök",kalip="görselli",z="orta",g="P27",
  k="Fen öğretmeni, solunum sağlığı afişlerinde hastalıklara ve korkutmaya yer verilmeden sağlıklı yaşama yönelik olumlu mesajlar kullanılmasını istedi. Öğrenciler dört afiş sloganı hazırladı.\n\n**Hangi afiş öğretmenin istediği ölçüte uygun değildir?**",
  s=["3. afiş","1. afiş","2. afiş","4. afiş"],
  cel=[None,"1. afiş havalandırma gibi olumlu bir davranışı teşvik etmektedir.",
       "2. afiş düzenli sporu olumlu bir dille önermektedir.",
       "4. afiş dumansız ev sözü vermeyi olumlu bir dille teşvik etmektedir."],
  coz="1, 2 ve 4. afişler havalandırma, spor ve dumansız ev gibi sağlıklı davranışları olumlu bir dille önermektedir. 3. afişte ise hastalanma ve hastanelik olma gibi korkutucu bir dil kullanılmıştır; bu, öğretmenin hastalıklara girmeden olumlu mesaj verme ölçütüne uymaz. Bu soruda doğru bilginin de uygun bir dille verilmesi gerektiği gözden kaçırılmamalıdır.")

t(tip="neden-sonuç",kalip="görselli",z="kolay",g="P28",
  k="Okul aile birliği, sabahları okul kapısında yaşanan bir sorunu fotoğraflayıp çizdirdi.\n\n**Çizimdeki durumun öğrencilerin solunum sağlığı açısından yarattığı sorun hangisidir?**",
  s=["Kapının önünde motoru çalışan servislerin egzoz dumanını öğrencilerin soluması",
     "Servislerin sarı renkte olması nedeniyle öğrencilerin dikkatinin dağılması",
     "Öğrencilerin çantalarının ağır olması nedeniyle soluk sayılarının azalması",
     "Okul kapısının önünde ağaç bulunması nedeniyle havanın oksijeninin azalması"],
  cel=[None,"Araçların rengi solunum sağlığını etkilemez.",
       "Ağır çanta soluk sayısını azaltmaz; çizimde öne çıkan sorun egzoz dumanıdır.",
       "Çizimde kapı önünde ağaç yoktur; ağaçlar havaya oksijen verir, azaltmaz."],
  coz="Çizimde servisler okul kapısının hemen yanında motorları çalışır hâlde beklemekte, egzoz dumanları da öğrencilerin yürüdüğü kaldırıma doğru çıkmaktadır. Öğrenciler her sabah okula girerken bu dumanı solumaktadır. Egzoz dumanı solunum yollarını tahriş eder; bu nedenle servislerin motorlarını kapatması ve kapıdan uzakta beklemesi gerekir.")

t(tip="sıralama-süreç",kalip="görselli",z="orta",g="P29",
  k="Okul gazetesi için solunum sağlığı haberi hazırlayan Esra, bir göğüs hastalıkları uzmanıyla görüşme yaptı. Görüşme sırasında çizilen resimde Esra'nın kullandığı araçlar görülüyor.\n\n**Esra'nın bilgi toplama yöntemi ve görüşmeden sonra yapması gereken ilk iş hangisidir?**",
  s=["Uzman görüşmesi; ses kaydını dinleyip notlarıyla karşılaştırarak bilgileri düzenli biçimde kaydetmek",
     "Anket; aldığı cevapları sayıp grafiğe dökmek",
     "Deney; ölçüm sonuçlarını tabloya yazmak",
     "Uzman görüşmesi; bilgileri doğrulamadan sosyal medyada paylaşmak"],
  cel=[None,"Çizimde soru formu dağıtılan bir grup yoktur; tek bir uzmanla yüz yüze konuşulmaktadır.",
       "Görüşmede ölçüm ya da deney yapılmamaktadır.",
       "Yöntem doğrudur; ancak bilgiler kaydedilip gerekiyorsa doğrulanmadan paylaşılmamalıdır."],
  coz="Çizimde Esra, beyaz önlüklü bir hekime ses kayıt cihazını uzatmış ve deftere not almaktadır; bu, alan uzmanıyla görüşme yöntemidir. Görüşmeden sonra ses kaydı ile notlar karşılaştırılarak bilgiler eksiksiz ve düzenli biçimde kaydedilmelidir. Son seçenek en güçlü çeldiricidir; yöntemi doğru bilir ama bilgiyi kaydetmeden ve doğrulamadan paylaşır.")

t(tip="görüş değerlendirme",kalip="görselli",z="zor",g="P30",
  k="Bir trafik güvenliği broşüründe, aynı ailenin iki araba yolculuğu çizilmiştir. Çizimi inceleyen öğrenciler şunları söyledi:\nOrhan: \"İki yolculukta da arka koltuktaki çocuklar dumanı solumaktadır.\"\nMeral: \"2. yolculukta pencere açık olduğu için çocuklar dumandan tamamen korunmuştur.\"\nCem: \"Çocukları korumanın yolu, araç içinde hiç sigara içilmemesidir.\"\n\n**Çizime göre hangi öğrencilerin görüşleri doğrudur?**",
  s=["Orhan ve Cem","Yalnız Meral","Meral ve Cem","Yalnız Orhan"],
  cel=[None,"2. yolculukta da dumanın çoğu arka koltuktaki çocukların çevresinde dönmektedir.",
       "Meral'in görüşü çizimle çelişir; açık pencere dumanın yalnız bir kısmını dışarı atmıştır.",
       "Cem de haklıdır; dumanın çocuklara hiç ulaşmaması için araçta sigara içilmemelidir."],
  coz="1. yolculukta pencereler kapalıdır ve duman bütün aracı doldurmuştur. 2. yolculukta pencere biraz açıktır; dumanın küçük bir kısmı dışarı çıkmış, çoğu ise arka koltukta çocukların çevresinde kalmıştır. Bu yüzden iki yolculukta da çocuklar duman solumaktadır (Orhan doğru) ve onları korumanın yolu araçta hiç sigara içilmemesidir (Cem doğru). Meral'in görüşü, pencere açmanın yeterli olduğu yanılgısına dayanır.")

t(tip="gözlem yorumlama",kalip="görselli",z="zor",g="P31",
  k="Belediye, bir vadide yeni bir okul yapmak için üç arsayı değerlendiriyor. Vadinin solunda dumanı tüten bir fabrika vardır; çizimde arsalar yıldız, üçgen ve daire ile gösterilmiştir.\n\n**Öğrencilerin solunum sağlığı göz önünde bulundurulursa okul için en uygun arsa hangisidir ve neden?**",
  s=["Daire; rüzgârın geldiği yönde, fabrika dumanının ulaşmadığı ağaçlık alandadır.",
     "Yıldız; fabrikaya en yakın arsa olduğu için ulaşımı kolaydır.",
     "Üçgen; vadinin ortasında olduğu için duman buraya ulaşmaz.",
     "Yıldız; duman yükseğe çıktığı için fabrikanın hemen yanı en temiz yerdir."],
  cel=[None,"Yıldızlı arsa fabrikanın hemen sağında, dumanın doğrudan geçtiği yerdedir; ulaşım kolaylığı solunum sağlığının önüne konulamaz.",
       "Çizimde duman bulutunun ince kısmı üçgenli arsanın üstünden geçmektedir.",
       "Çizimde duman rüzgârla sağa doğru eğilip yıldızlı arsanın üzerinden geçmektedir."],
  coz="Çizimde fabrika dumanı ve ağaçların tepeleri sağa eğilmiştir; rüzgâr soldan sağa esmektedir. Yıldızlı arsa dumanın tam altında, üçgenli arsa da dumanın ince kısmının altındadır. Daireyle gösterilen arsa ise fabrikanın solunda, rüzgârın geldiği yönde ve çam ormanının yanındadır; duman buraya ulaşmaz. Üçgen en güçlü çeldiricidir; uzaklığın tek başına yeterli olduğunu düşünüp rüzgâr yönünü gözden kaçıran öğrenciyi yakalar.")

t(tip="deney tasarımı",kalip="bağlam",z="orta",
  k="Aras, kumaş maskenin havadaki tozu tutup tutmadığını görmek istiyor. Bunun için tozlu bir odada iki özdeş boş kavanozun ağzına, birine kumaş maske gerip diğerini açık bırakacak ve kavanozları bir saat bekletecek.\n\n**Aras'ın deneyinde açık bırakılan kavanozun görevi nedir?**",
  s=["Maskesiz durumda kavanoza giren toz miktarını göstererek karşılaştırma yapılmasını sağlamak",
     "Deneyde bağımsız değişkeni oluşturan maskenin kalınlığını ölçmek",
     "Odadaki tozun miktarını artırmak",
     "Deneyin süresini kısaltmak"],
  cel=[None,"Açık kavanozda maske yoktur; maskenin kalınlığı bu kavanozla ölçülemez.",
       "Açık kavanoz odadaki tozu artırmaz; yalnız havadaki tozun kavanoza girmesine izin verir.",
       "Deneyin süresi iki kavanoz için de bir saattir; açık kavanoz süreyi değiştirmez."],
  coz="Deneyde değiştirilen tek koşul kavanozun ağzında maske olup olmamasıdır. Açık kavanoz kontrol düzeneğidir: maske olmadığında kavanoza ne kadar toz girdiğini gösterir. Maskeli kavanozla karşılaştırılınca maskenin tozu ne ölçüde tuttuğu anlaşılır. 'Maskenin kalınlığını ölçmek' çeldiricisi, kontrol düzeneğini bağımsız değişkenle karıştıran öğrenciyi yakalar.")

t(tip="öncüllü çıkarım",kalip="öncüllü",z="zor",sira=True,dogru="I, II ve III",
  k="Bağımlılık konulu bir söyleşide psikolojik danışman şu bilgileri verdi:\nI. Bağımlılık, kişinin bir maddeye ya da davranışa karşı isteğini kontrol edememesidir.\nII. Bağımlı bireyler sağlık, aile ilişkileri ve okul başarısı gibi pek çok alanda sorun yaşayabilir.\nIII. Ekran ve oyun gibi davranışlar da bağımlılık hâline gelebilir.\n\n**Danışmanın verdiği bilgilerden hangileri doğrudur?**",
  s=ONC2,
  cel=["I ve III de doğrudur; bağımlılık yalnız maddelerle sınırlı değildir.",
       "II de doğrudur; bağımlılık kişinin yaşamının birçok alanını etkiler.",
       "I de doğrudur; bağımlılığın tanımı kişinin isteğini kontrol edememesine dayanır.",None],
  coz="Bağımlılık, kişinin bir madde ya da davranış için duyduğu isteği kontrol edememesidir (I). Bağımlı bireyler sağlıklarının bozulmasının yanında aile ve arkadaş ilişkilerinde, okul ya da iş yaşamında da sorunlar yaşayabilir (II). Ekran ve oyun gibi davranışlar da kontrol edilemez hâle gelirse bağımlılık oluşur (III). 'II ve III' çeldiricisi, bağımlılığın tanımını yalnız maddelerle ilişkilendiren öğrenciyi yakalar.")

t(tip="hata bulma",kalip="uzun şıklı",z="orta",
  k="Okul radyosunda okunacak bir konuşma metni hazırlayan Bora'nın metnindeki cümlelerden biri bilimsel olarak hatalıdır:\n(1) Kapalı ortamları düzenli havalandırmak, solunan havanın temiz kalmasını sağlar. (2) Sigara içilen ortamda bulunmak, sigara içmeyenlerin solunum yollarına da zarar verir. (3) Nargile, dumanı su içinden geçtiği için solunum sistemine zarar vermez. (4) Düzenli spor, solunum kaslarını güçlendirir.\n\n**Bora'nın metnindeki hatalı cümle ve doğru düzeltmesi hangi seçenekte verilmiştir?**",
  s=["3. cümle; nargile dumanı su içinden geçse de zararlı maddeleri taşır ve solunum sistemine zarar verir.",
     "1. cümle; kapalı ortamları havalandırmak, soğuk hava nedeniyle solunum sistemine zarar verir.",
     "2. cümle; sigara içilen ortamda bulunmak yalnız sigara içenlere zarar verir.",
     "4. cümle; düzenli spor, solunum kaslarını yorup zayıflatır."],
  cel=[None,"Havalandırma, iç ortamda biriken karbondioksit ve kirli havayı uzaklaştırır; 1. cümle doğrudur.",
       "Duman ortamdaki herkese ulaşır; 2. cümle doğrudur, önerilen düzeltme yeni bir hata ekler.",
       "Düzenli spor solunum kaslarını güçlendirir; 4. cümle doğrudur."],
  coz="Bora'nın 1, 2 ve 4. cümleleri solunum sağlığıyla ilgili doğru bilgiler içerir. 3. cümlede nargilenin zararsız olduğu söylenmiştir; oysa nargile dumanı su içinden geçse de zararlı maddeleri ve tütünü taşır, solunum sistemine zarar verir ve bağımlılık yapar. Bu soruda en yaygın yanılgı, suyun dumanı temizlediği düşüncesidir.")

t(tip="karşılaştırma",kalip="görselli",z="orta",g="P32",
  k="Fen öğretmeni, solunum sağlığıyla ilgili bulduğu bir bilgiyi doğru biçimde kaydetmeyi öğretmek için üç öğrencinin kayıt kartlarını tabloda karşılaştırdı.\n\n**Kayıt tablosuna göre bilgiyi eksiksiz ve doğru biçimde kaydeden öğrenci kimdir?**",
  s=["Ece","Mert","Selin","Mert ve Selin"],
  cel=[None,"Mert'in kaynağı bir arkadaş mesajıdır, tarihi yazılmamıştır ve bilgi doğrulanmamıştır.",
       "Selin'in kaynağı güvenilirdir ama tarih yazılmamış ve bilgi doğrulanmamıştır.",
       "İki öğrencinin kaydında da tarih ve doğrulama eksiktir."],
  coz="Bilgi kaydedilirken bilginin kendisi, güvenilir kaynağı, tarihi ve doğrulanıp doğrulanmadığı yazılmalıdır. Tabloda bu dört bilginin hepsini eksiksiz veren tek öğrenci Ece'dir; kaynağı resmî bir sitedir, tarih yazılmış ve bilgi öğretmenle doğrulanmıştır. Selin en güçlü çeldiricidir; kaynağı güvenilir olsa da tarih ve doğrulama bilgisi eksiktir.")

t(tip="hipotez sınama",kalip="görselli",z="zor",g="P33",
  k="Sınıfına saksı bitkileri getiren Damla, \"Bitkiler sınıfın havalandırılmasına gerek bırakmaz.\" düşüncesini sınamak için dört farklı günde ölçüm yaptı.\n\n**Damla'nın ölçüm tablosu hangi sonucu destekler?**",
  s=["Teneffüslerde pencereyi açmak karbondioksiti bitkilerden çok daha fazla azaltır; bitkiler havalandırmanın yerini tutmaz.",
     "Bitkiler sınıftaki karbondioksiti havalandırma kadar azaltır.",
     "Pencere açıldığında bitkiler karbondioksiti artırır.",
     "Bitki koymak ile pencereyi açmak karbondioksiti hiç etkilememiştir."],
  cel=[None,"Bitki eklenince değer yalnız 2550'den 2500'e düşmüş, pencere açılınca ise 700'e inmiştir.",
       "3. ve 4. ölçümlerde bitki eklenince değer 700'den 690'a düşmüştür, artmamıştır.",
       "Pencerenin açılması değeri 2550'den 700'e düşürmüştür; bu büyük bir etkidir."],
  coz="Pencere kapalıyken bitki eklemek karbondioksiti yalnız 50 birim (2550'den 2500'e) azaltmıştır. Bitki yokken teneffüslerde pencere açmak ise değeri 2550'den 700'e indirmiştir. Bu sonuç, bitkilerin havalandırmanın yerini tutmadığını gösterir; Damla'nın düşüncesi desteklenmez. 'Bitkiler havalandırma kadar azaltır' çeldiricisi, iki etkinin büyüklüğünü karşılaştırmayan öğrenciyi yakalar.")

t(tip="veri yorumlama",kalip="grafikli",z="orta",g="P34",
  k="Okul spor kulübü sekiz öğrencinin günlük ekran süresini ve haftalık açık havada spor süresini sorup sonuçları bir serpme grafiğine işaretledi; her nokta bir öğrenciyi gösteriyor.\n\n**Serpme grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
  s=["Günlük ekran süresi arttıkça haftalık açık havada spor süresi azalmaktadır.",
     "Günlük ekran süresi arttıkça haftalık açık havada spor süresi de artmaktadır.",
     "Günlük ekran süresi 7 saat olan öğrenci haftada 7 saat spor yapmaktadır.",
     "Öğrencilerin hepsi haftada en az 3 saat açık havada spor yapmaktadır."],
  cel=[None,"Noktalar soldan sağa doğru aşağı inmektedir; iki değer aynı yönde artmamaktadır.",
       "Günlük ekran süresi 7 saat olan öğrencinin spor süresi yarım saattir.",
       "Ekran süresi 5, 6 ve 7 saat olan öğrencilerin spor süreleri 3 saatin altındadır."],
  coz="Grafikte günde 1 saat ekran başında kalan öğrenci haftada 7 saat, 7 saat kalan öğrenci ise yarım saat açık havada spor yapmaktadır; noktalar soldan sağa düzenli biçimde aşağı inmektedir. Bu durum, ekran başında geçen sürenin artmasının sportif etkinliklere ayrılan zamanı azalttığını düşündürür. 'Ekran süresi 7 saat olan öğrenci 7 saat spor yapar' çeldiricisi, eksenleri karıştıran öğrenciyi yakalar.")

t(tip="olumsuz kök",kalip="bağlam",z="zor",
  k="Sağlık Bakanlığının solunum sağlığıyla ilgili uygulamalarını tanıtan bir sunum hazırlayan Pelin, sunuma eklemek için bazı bilgiler topladı.\n\n**Pelin'in topladığı bilgilerden hangisi bu sunuma eklenmemelidir?**",
  s=["Sigarayı bırakmak isteyenler için ilaç satan özel bir şirketin reklam broşüründeki iddialar",
     "ALO 171 Sigara Bırakma Danışma Hattının ücretsiz destek verdiği",
     "Sigara bırakma polikliniklerine başvurulabileceği",
     "Aile hekiminin, kişinin sağlık durumunu değerlendirip yönlendirme yapabileceği"],
  cel=[None,"ALO 171, Sağlık Bakanlığının sigara bırakmak isteyenlere sunduğu bir hizmettir.",
       "Sigara bırakma poliklinikleri Sağlık Bakanlığına bağlı hastanelerde hizmet verir.",
       "Aile hekimleri Sağlık Bakanlığına bağlı birinci basamak sağlık hizmeti sunar."],
  coz="ALO 171 Sigara Bırakma Danışma Hattı, sigara bırakma poliklinikleri ve aile hekimleri, Sağlık Bakanlığının sunduğu ve vatandaşların ücretsiz yararlanabildiği hizmetlerdir. Özel bir şirketin reklam broşüründeki iddialar ise hem bakanlığın uygulaması değildir hem de satış amacı taşıdığı için tarafsız ve doğrulanmış bilgi sayılmaz. Bu soruda kurumların resmî hizmetleri ile ticari reklamlar birbirinden ayırt edilmelidir.")

t(tip="neden-sonuç",kalip="görselli",z="kolay",g="P35",
  k="Sınıf başkanı Çağan, ders bitince tahta silgilerini temizlemek için iki farklı yol denedi. İki durum çizimde gösteriliyor.\n\n**Çağan 2. durumdaki gibi davrandığında solunum sistemini neden daha iyi korur?**",
  s=["Tebeşir tozunu maske takarak ve açık havada, arkadaşlarından uzakta silkelediği için daha az toz solur.",
     "Silgileri dışarıda silkelemek tebeşir tozunu yok ettiği için hiç toz oluşmaz.",
     "Maske takınca soluk almasına gerek kalmadığı için toz akciğerlerine ulaşamaz.",
     "Sınıfta silkelemek tozu tahtaya geri yapıştırdığı için 1. durum daha sağlıklıdır."],
  cel=[None,"Çizimde 2. durumda da toz oluşmuştur; fark, tozun yüzden ve arkadaşlardan uzakta dağılmasıdır.",
       "Maske soluk almayı engellemez; havadaki tozun bir kısmını tutar.",
       "1. durumda toz bulutu Çağan'ı ve yakındaki arkadaşlarını sarmıştır."],
  coz="Çizimde 1. durumda Çağan silgileri sınıfın içinde, yüzüne yakın silkelemekte ve toz bulutu hem onu hem yakındaki arkadaşlarını sarmaktadır. 2. durumda ise bahçede, arkadaşlarından uzakta, maske takıp kollarını uzatarak silkelemekte; toz ondan uzağa dağılmaktadır. Böylece hem kendisi hem arkadaşları daha az toz solur. 'Dışarıda hiç toz oluşmaz' çeldiricisi, tozun yok olmadığını, yalnız uzaklaştırıldığını gözden kaçıran öğrenciyi yakalar.")

t(tip="model-benzetme",kalip="bağlam",z="zor",
  k="Bir yazar, bağımlılığı \"Başta yalnızca ayakkabının ucunu ıslatan, ama adım attıkça insanı daha çok içine çeken bir bataklık\" olarak anlatıyor.\n\n**Bu benzetmenin bağımlılıkla ilgili vurguladığı düşünce hangisidir?**",
  s=["Bağımlılık küçük bir denemeyle başlar; ilerledikçe kişinin kendi isteğiyle çıkması zorlaşır.",
     "Bağımlılık her zaman ilk denemede başlar ve sonra kendiliğinden sona erer.",
     "Bataklıktan nasıl kolayca çıkılabiliyorsa bağımlılık da kolayca bırakılır.",
     "Bağımlılık yalnız uzun süre yalnız kalan kişilerde görülür."],
  cel=[None,"Benzetmede bataklığın kendiliğinden bırakmadığı, tersine adım attıkça daha çok içine çektiği anlatılmaktadır.",
       "Benzetmede çıkışın kolaylığından değil, giderek zorlaşmasından söz edilmektedir.",
       "Benzetme bağımlılığın kimlerde görüldüğünü değil, nasıl ilerlediğini anlatır."],
  coz="Benzetmede bataklık önce yalnız ayakkabının ucunu ıslatır; bu, bağımlılığın 'bir kezden bir şey olmaz' denilen küçük bir denemeyle başlamasına karşılık gelir. Her adımda daha çok içine çekmesi, kullanım sürdükçe isteğin kontrol edilmesinin ve bırakmanın zorlaştığını anlatır. Bu yüzden bağımlılıktan korunmanın en etkili yolu hiç başlamamaktır. 'Kolayca bırakılır' çeldiricisi benzetmeyi ters okuyan öğrenciyi yakalar.")

t(tip="bilgi doğrulama",kalip="bağlam",z="zor",
  k="Araştırma yapan Ilgın, iki kaynakta birbiriyle çelişen bilgiler buldu. Bir blogda \"Kışın pencere açmak hasta eder, kapalı tutun.\" yazarken ders kitabında \"Kapalı ortamlar kışın da kısa sürelerle havalandırılmalıdır.\" yazıyordu.\n\n**Ilgın'ın bu durumda yapması gereken en uygun davranış hangisidir?**",
  s=["İki kaynağın güvenilirliğini karşılaştırıp bilgiyi okul hemşiresi ya da bir hekim gibi bir uzmana danışarak doğrulamak",
     "Daha yeni tarihli olduğu için blogdaki bilgiyi doğru kabul etmek",
     "Çelişkili bilgileri araştırmasından tamamen çıkarıp konuyu değiştirmek",
     "Hangi bilginin doğru olduğunu belirlemek için sınıfta oylama yapmak"],
  cel=[None,"Bir bilginin yeni olması onu doğru yapmaz; yazarın ve bilimsel dayanağın belli olması gerekir.",
       "Çelişkili bilgiler doğrulanarak açıklığa kavuşturulmalıdır; konudan vazgeçmek bilgi toplamayı yarım bırakır.",
       "Bilimsel bir bilginin doğruluğu oylamayla belirlenmez."],
  coz="İki kaynak çeliştiğinde önce kaynakların güvenilirliği (yazarı, kurumu, bilimsel dayanağı) karşılaştırılmalı, sonra bilgi uzman görüşüyle doğrulanmalıdır. Ders kitabı yayımlayanı belli ve denetlenmiş bir kaynaktır; kısa süreli havalandırma, iç ortamda biriken kirli havayı uzaklaştırır. Oylama yapmayı öneren seçenek, bilimsel doğrunun çoğunluğun görüşüyle belirlendiğini sanan öğrenciyi yakalar.")

t(tip="sıralama-süreç",kalip="bağlam",z="kolay",
  k="Okulda dağıtılacak bir broşür için bilgi toplayan Barış'a öğretmeni şu işleri verdi:\n1. Bulduğu bilgiyi uzman görüşüyle doğrulamak\n2. Doğrulanan bilgiyi kaynağı ve tarihiyle kaydetmek\n3. Güvenilir kaynaklardan bilgi bulmak\n4. Hangi kaynakları kullanacağını belirlemek\n\n**Barış bu işleri hangi sırayla yapmalıdır?**",
  s=["4 - 3 - 1 - 2","3 - 4 - 1 - 2","4 - 3 - 2 - 1","3 - 1 - 4 - 2"],
  cel=[None,"Bilgi bulmadan önce hangi kaynakların kullanılacağı belirlenmelidir.",
       "Bilgi doğrulanmadan kaydedilirse yanlış bilgi broşüre taşınabilir.",
       "Kaynaklar belirlenmeden bilgi bulunamaz; 4. iş başa gelmelidir."],
  coz="Bilgi toplama sürecinde önce kullanılacak araçlar ve kaynaklar belirlenir (4), bu kaynaklardan bilgi bulunur (3), bulunan bilgi uzman görüşüyle doğrulanır (1) ve doğrulanan bilgi kaynağı ve tarihiyle kaydedilir (2). '4 - 3 - 2 - 1' çeldiricisi, doğrulamadan önce kaydetmeyi seçen öğrenciyi yakalar.")

t(tip="görüş değerlendirme",kalip="uzun şıklı",z="kolay",
  k="Okulda halk oyunları, voleybol ve doğa yürüyüşü kulüpleri açıldı. Kulübe katılıp katılmamayı tartışan öğrencilerden birinin görüşü bilimsel olarak doğrudur.\n\n**Bilimsel olarak doğru olan görüş hangisidir?**",
  s=["\"Sosyal ve sportif etkinlikler hem solunum kaslarımı çalıştırır hem de açık havada vakit geçirmemi sağlar; solunum sağlığım için yararlıdır.\"",
     "\"Spor yaparken çok soluk aldığım için akciğerlerim yıpranır; solunum sağlığım için hareketsiz kalmalıyım.\"",
     "\"Solunum sistemi yalnız beslenmeden etkilenir; spor yapmak ya da yapmamak bir şey değiştirmez.\"",
     "\"Arkadaşlarla birlikte yapılan etkinlikler yalnız eğlencelidir; sağlığa hiçbir etkisi yoktur.\""],
  cel=[None,"Spor sırasında soluk sayısının artması akciğerleri yıpratmaz; solunum kaslarını güçlendirir.",
       "Beslenmenin yanında spor ve açık havada geçirilen zaman da solunum sağlığını etkiler.",
       "Sosyal ve sportif etkinlikler hem ruh sağlığına hem de solunum sistemine katkı sağlar."],
  coz="Halk oyunları, voleybol ve doğa yürüyüşü gibi etkinliklerde solunum kasları çalışır ve güçlenir; açık havada yapılan etkinlikler temiz hava solunmasını da sağlar. Bu nedenle sosyal ve sportif etkinlikler solunum sisteminin sağlığına katkıda bulunur. 'Spor akciğerleri yıpratır' çeldiricisi, egzersizde artan soluk sayısını zarar sanan öğrenciyi yakalar.")

# ---------------------------------------------------------------- OYSS
O=[]
def o(**k): O.append(k)

o(tip="örnek olay",z="orta",g="P36",
  k="Okul aile birliği toplantısında, sabahları okul kapısında yaşanan bir durumun çizimi gösterildi. Nöbetçi öğretmen, öğrencilerin kapıdan girerken öksürdüğünü ve kötü koku aldığını söyledi.",
  p=[("Çizimdeki durumun öğrencilerin solunum sağlığını nasıl etkilediğini açıklayınız.",
      "Servisler kapının hemen önünde motorları çalışır hâlde beklediği için egzoz dumanı öğrencilerin yürüdüğü kaldırıma yayılır; öğrenciler okula girerken bu dumanı solur, soluk yolları tahriş olur.",3,
      "Egzoz dumanını belirtip öğrencilerin bu dumanı soluduğunu açıklamayan öğrenciye 1 puan; yalnız 'hava kirlenir' yazana 1 puan verilir."),
     ("Çizimdeki ipuçlarından yararlanarak bu soruna iki çözüm önerisi yazınız.",
      "Örnek: Servisler kapıdan uzaktaki ağaçlık park alanında beklemeli; beklerken motorlarını kapatmalı; servislerin geliş saatleri kapıda yığılma olmayacak biçimde düzenlenmeli.",4,
      "Uygun tek bir çözüm yazan öğrenciye 2 puan; çizimdeki park alanını kullanmadan iki genel öneri ('hava temizlensin' gibi) yazan öğrenciye 2 puan verilir."),
     ("Aile birliği önerilerini velilere sunmadan önce bilgisini hangi iki güvenilir kaynaktan doğrulayabilir?",
      "Örnek: Sağlık Bakanlığının resmî sitesi ya da yayınları, il sağlık müdürlüğü, okul hemşiresi veya aile hekimi gibi bir sağlık uzmanı, çevre ve hava kalitesiyle ilgili resmî kurumların siteleri.",3,
      "Bir güvenilir kaynak yazan öğrenciye 2 puan; kaynak olarak yalnız sosyal medya ya da tanıdıkları gösteren öğrenciye puan verilmez.")])

o(tip="deney tasarımı",z="zor",g="P37",
  k="Fen kulübü, sınıftaki karbondioksit miktarını bir gün boyunca her ders sonunda ölçtü. Bazı teneffüslerde pencere açıldı, bazılarında açılmadı. Sınıf mevcudu gün boyunca değişmedi.",
  p=[("Tablodaki verileri yorumlayınız: Pencerenin açık ya da kapalı kalması karbondioksit miktarını nasıl etkilemiştir?",
      "Pencerenin açıldığı teneffüslerden sonraki derslerin sonunda karbondioksit 1500-1600 birim civarında kalmıştır. Pencerenin kapalı kaldığı 3. ve 4. derslerde değer 2400 ve 3100'e çıkmış, biriken karbondioksit artmıştır. Havalandırma karbondioksitin birikmesini önlemektedir.",4,
      "Açık ve kapalı durumları karşılaştırıp değerlere değinmeyen öğrenciye 2 puan; yalnız bir durumu değerlerle açıklayan öğrenciye 2 puan verilir."),
     ("Kulüp, \"Teneffüste pencerenin açık kalma süresi arttıkça ders sonundaki karbondioksit azalır.\" hipotezini sınamak istiyor. Bu hipotezi sınayacak bir deney tasarlayınız; bağımsız, bağımlı ve sabit tutulacak değişkenleri belirtiniz.",
      "Farklı günlerde, aynı sınıfta ve aynı ders saatinde teneffüste pencereyi 0, 3, 5 ve 10 dakika açık tutup ders sonunda karbondioksiti aynı ölçerle ölçmek. Bağımsız değişken: pencerenin açık kalma süresi. Bağımlı değişken: ders sonundaki karbondioksit miktarı. Sabit: sınıf mevcudu, ders saati ve süresi, açılan pencere sayısı, ölçüm cihazı ve ölçüm yeri.",4,
      "Deneyi doğru kurup değişkenlerden yalnız ikisini doğru belirten öğrenciye 3 puan; yalnız değişkenleri doğru yazıp deney basamaklarını yazmayan öğrenciye 2 puan verilir."),
     ("Sonuçlara dayanarak sınıf için bir havalandırma kuralı yazınız.",
      "Örnek: Her teneffüste sınıfın pencereleri açılmalı ve öğrenciler teneffüste sınıftan çıkmalı; kışın da pencere kısa süreliğine de olsa açılmalıdır.",2,
      "Kuralı yazıp ne zaman uygulanacağını belirtmeyen öğrenciye 1 puan verilir.")])

o(tip="kaynak değerlendirme",z="orta",g="P38",
  k="Solunum sağlığı üzerine performans görevi hazırlayan üç öğrenci, bilgiye üç farklı yoldan ulaşıyor. Öğrencilerin kullandığı kaynaklar çizimde gösterilmiştir.",
  p=[("Çizimdeki kaynakları güvenilirliklerine göre karşılaştırınız. Hangi kaynağın bilgisi mutlaka doğrulanmalıdır? Nedenini yazınız.",
      "1. kaynak (kütüphanedeki bilimsel kitap) ve 2. kaynak (hekimle yüz yüze görüşme) güvenilirdir; yazarı ve uzmanı bellidir. 3. kaynaktaki sosyal medya paylaşımının yazarı ve bilimsel dayanağı belli olmayabilir; bu bilgi mutlaka doğrulanmalıdır.",4,
      "3. kaynağı doğrulanması gereken kaynak olarak seçip gerekçe yazmayan öğrenciye 2 puan; yalnız güvenilir kaynakları belirten öğrenciye 2 puan verilir."),
     ("3. kaynaktaki bilgiyi doğrulamak için izlenecek iki yol yazınız.",
      "Örnek: Bilgiyi Sağlık Bakanlığının resmî sitesinde ya da ders kitabında aramak; fen öğretmenine, okul hemşiresine veya bir hekime danışmak; paylaşımın kaynağını ve tarihini araştırmak.",3,
      "Tek bir uygun yol yazan öğrenciye 2 puan verilir."),
     ("2. kaynaktan elde edilen bilgilerin nasıl kaydedilmesi gerektiğini açıklayınız.",
      "Görüşme ses kaydı ya da notlarla tutulmalı; uzmanın adı, unvanı, görüşmenin tarihi ve sorulan sorularla verilen cevaplar düzenli biçimde yazılmalıdır.",3,
      "Kayıtta bulunması gereken öğelerden (uzman, tarih, soru-cevap) yalnız birini yazan öğrenciye 1 puan, ikisini yazana 2 puan verilir.")])

o(tip="deney tasarımı",z="orta",
  k="Barış, \"Okul bahçesinin yol tarafındaki havada, arka bahçedeki havadan daha fazla toz vardır.\" hipotezini sınamak istiyor. Elinde cam lameller, vazelin, büyüteç ve bant var.",
  p=[("Barış'ın hipotezini sınayacak deneyin basamaklarını yazınız.",
      "1) Aynı büyüklükteki iki lamelin birer yüzüne aynı incelikte vazelin sürmek. 2) Lamellerden birini bahçenin yol tarafına, diğerini arka bahçeye aynı yükseklikte bantla sabitlemek. 3) İki lameli aynı gün, aynı süre (örneğin 24 saat) bekletmek. 4) Lamelleri büyüteçle inceleyip yapışan toz miktarını karşılaştırmak ve kaydetmek.",5,
      "Basamakları doğru sırada yazıp vazelin miktarının ya da sürenin eşit tutulmasına değinmeyen öğrenciye 3 puan; deneyi kurup karşılaştırma basamağını yazmayan öğrenciye 3 puan verilir."),
     ("Deneyde bağımsız ve bağımlı değişkenleri yazınız.",
      "Bağımsız değişken: lamelin konulduğu yer (yol tarafı ya da arka bahçe). Bağımlı değişken: lamele yapışan toz miktarı.",3,
      "Değişkenlerden yalnız birini doğru yazan öğrenciye 1 puan verilir."),
     ("Hipotez desteklenirse okul yönetimine solunum sağlığı için ne önerirsiniz?",
      "Örnek: Teneffüs ve beden eğitimi etkinlikleri arka bahçede yapılmalı; yol tarafına ağaç ve çalı dikilmeli; yol tarafındaki sınıfların pencereleri trafiğin yoğun olmadığı saatlerde açılmalıdır.",2,
      "Öneriyi yazıp deney sonucuyla ilişkilendirmeyen öğrenciye 1 puan verilir.")])

o(tip="farkındalık tasarımı",z="zor",g="P39",
  k="Okul sağlık kulübü 120 öğrenciye solunum sağlığıyla ilgili bir anket uyguladı ve \"Evet\" cevaplarının sayısını tabloya yazdı. Kulüp, sonuçlara göre bir farkındalık çalışması tasarlayacak.",
  p=[("Tabloya göre öğrencilerin en çok hangi iki konuda farkındalığa ihtiyacı vardır? Gerekçenizi tablodaki sayılarla yazınız.",
      "Yeşilay'ın görevini bilme (120 öğrenciden yalnız 30'u) ve teneffüste pencere açma (yalnız 35'i). Bu iki soruda 'Evet' diyen öğrenci sayısı en azdır.",3,
      "İki konuyu doğru seçip sayıları yazmayan öğrenciye 2 puan; yalnız bir konuyu sayısıyla doğru belirten öğrenciye 2 puan verilir."),
     ("Bu iki konu için bir farkındalık çalışması tasarlayınız: hangi yöntemi (poster, broşür, konuşma metni, kısa video vb.) seçeceğinizi, hedef kitlenizi ve iletmek istediğiniz iki mesajı yazınız.",
      "Örnek: Yöntem: okul koridorlarına asılacak poster ve tören konuşması. Hedef kitle: okuldaki tüm öğrenciler ve öğretmenler. Mesajlar: 'Her teneffüste pencereyi aç, sınıfa temiz hava kat!'; 'Yeşilay bağımlılıkla mücadelede yanında; gönüllü ol, bilgi al!'",5,
      "Yöntem, hedef kitle ve iki mesajdan birini eksik bırakan öğrenciye 3 puan; mesajları hastalık ve korkutma diliyle yazan öğrenciye o kısım için puan verilmez."),
     ("Çalışmanın işe yarayıp yaramadığını nasıl anlarsınız?",
      "Çalışmadan birkaç hafta sonra aynı anketi aynı öğrencilere yeniden uygulayıp 'Evet' cevaplarının sayısını ilk sonuçlarla karşılaştırırım.",2,
      "Yeniden anket yapacağını yazıp sonuçları karşılaştıracağını belirtmeyen öğrenciye 1 puan verilir.")])

o(tip="örnek olay",z="kolay",g="P40",
  k="Toz almayı çok seven Hazal, odasını temizlerken öksürmeye başladı. Annesi onun temizlik yaptığı sırada çizdiği resmi aile grubunda paylaştı.",
  p=[("Çizimde Hazal'ın solunum sağlığı açısından yaptığı iki yanlış uygulamayı yazınız.",
      "Pencereler kapalıyken toz almaktadır; maske takmamıştır; tozu kuru tüy süpürgeyle havaya kaldırmaktadır.",4,
      "Tek bir yanlış uygulama yazan öğrenciye 2 puan verilir."),
     ("Yatağın üzerindeki malzemeleri kullanarak Hazal'a doğru bir temizlik yöntemi öneriniz.",
      "Pencereyi açmalı, maskesini takmalı ve tozu su püskürtülmüş nemli bezle silmelidir; nemli bez tozu havaya kaldırmadan tutar.",4,
      "Malzemelerden yalnız birini doğru kullanan öğrenciye 2 puan; ikisini doğru kullanan öğrenciye 3 puan verilir."),
     ("Burnun yapısı, Hazal'ı tozdan nasıl korumaya çalışır?",
      "Burundaki kıllar ve mukus havadaki tozu tutar; böylece tozun bir kısmı akciğerlere ulaşmadan durdurulur.",2,
      "Kıllar ya da mukustan yalnız birini yazan öğrenciye 1 puan verilir.")])

o(tip="örnek olay",z="orta",
  k="Ortaokul öğrencisi Arda, mahalledeki büyük çocukların \"Bir kere denemekle bir şey olmaz, herkes içiyor.\" diyerek elektronik sigara teklif ettiğini anlatıyor. Arda ne yapacağını bilemediğini söylüyor.",
  p=[("Büyük çocukların söylediği iki ifadedeki yanlışlıkları açıklayınız.",
      "'Bir kere denemekle bir şey olmaz' ifadesi yanlıştır; bağımlılık çoğunlukla merak ve ilk denemeyle başlar. 'Herkes içiyor' ifadesi de yanlıştır; gençlerin çoğu içmez ve bir davranışın yaygın görünmesi onu zararsız yapmaz.",4,
      "İfadelerden yalnız birinin yanlışlığını açıklayan öğrenciye 2 puan verilir."),
     ("Arda'nın bu durumda gösterebileceği iki doğru davranışı yazınız.",
      "Örnek: Kararlı biçimde 'Hayır, istemiyorum.' deyip ortamdan uzaklaşmak; durumu ailesine, öğretmenine ya da okul rehber öğretmenine anlatmak; spor ya da sanat gibi etkinliklere katılan arkadaşlarla vakit geçirmek.",4,
      "Tek bir doğru davranış yazan öğrenciye 2 puan verilir."),
     ("Arda bağımlılık hakkında güvenilir bilgi ve destek almak isterse hangi kuruluşa başvurabilir?",
      "Yeşilay; ayrıca okul rehberlik servisi ve Sağlık Bakanlığının danışma hatları.",2,
      "Yalnız 'öğretmenime sorarım' yazan öğrenciye 1 puan verilir.")])

o(tip="neden-sonuç",z="orta",g="P41",
  k="Bir apartman dairesinde çizilen resimde, sigara içen babanın balkonda durduğu, balkon kapısının ise yarı açık kaldığı görülüyor.",
  p=[("Babanın sigarasını balkonda içmesi evdekileri dumandan korumakta mıdır? Çizimdeki ipucuyla açıklayınız.",
      "Korumamaktadır. Balkon kapısı yarı açık olduğu için duman salona geri girmekte ve halıda oynayan çocuğa ve babaanneye ulaşmaktadır.",3,
      "'Korumaz' deyip çizimdeki açık kapı ve dumanın içeri girmesine değinmeyen öğrenciye 1 puan verilir."),
     ("Salondaki küçük çocuğun bu dumandan daha çok etkilenebilmesinin bir nedenini yazınız.",
      "Çocuk yere yakın oynamaktadır ve küçük çocuklar dakikada daha sık soluk alır; solunum sistemi de gelişmekte olduğu için dumandan daha çok etkilenir.",3,
      "Uygun bir nedeni gerekçesiz yazan öğrenciye 1 puan verilir."),
     ("Ailenin evdeki herkesin solunum sağlığını korumak için yapabileceği iki şeyi ve sigarayı bırakmak isteyen babanın başvurabileceği bir hizmeti yazınız.",
      "Örnek: Evde ve balkonda sigara içilmemesi, evin dumansız ev olması; evin düzenli havalandırılması. Baba ALO 171 Sigara Bırakma Danışma Hattı'ndan, aile hekiminden ya da sigara bırakma polikliniğinden destek alabilir.",4,
      "İki öneriyi yazıp hizmeti yazmayan öğrenciye 3 puan; tek öneri ve hizmet yazan öğrenciye 3 puan; yalnız hizmeti yazana 1 puan verilir.")])

o(tip="veri yorumlama",z="orta",g="P42",
  k="Kışın kömürle ısınılan bir ilçede, bir hafta boyunca havadaki toz parçacıklarının günlük ortalaması grafikte gösterildi. Kesikli çizgi sağlık için önerilen sınır değeri, mavi bant ise yağmurlu ve rüzgârlı günleri gösteriyor.",
  p=[("Grafiğe göre hangi günlerde değer sınırın altındadır? Bu günlerde havanın temizlenmesinin nedeni ne olabilir?",
      "Perşembe (30) ve cuma (35). Bu günler yağmurlu ve rüzgârlıdır; yağmur havadaki tozları yere indirir, rüzgâr kirli havayı dağıtır.",4,
      "Günleri doğru yazıp nedeni açıklamayan öğrenciye 2 puan; nedeni yalnız yağmur ya da yalnız rüzgârla açıklayan öğrenciye 3 puan verilir."),
     ("Hafta sonu değerlerin yeniden yükselmesini ilçedeki ısınma biçimiyle ilişkilendirerek açıklayınız.",
      "Yağmur ve rüzgâr durunca kömür sobalarından ve kaloriferlerden çıkan duman yeniden havada birikmiş, değerler cumartesi 70'e, pazar 85'e çıkmıştır.",3,
      "Değerlerin arttığını belirtip ısınmayla ilişkilendirmeyen öğrenciye 1 puan verilir."),
     ("Değerin sınırın üstünde olduğu bir günde, beden eğitimi öğretmeni dersi nasıl planlamalıdır? Gerekçesiyle yazınız.",
      "Yoğun koşu gibi etkinlikler açık havada değil spor salonunda ya da daha hafif tempoda yapılmalıdır; yoğun egzersizde soluk sayısı arttığı için kirli havadan daha fazla toz solunur.",3,
      "Öneriyi gerekçesiz yazan öğrenciye 1 puan verilir.")])

o(tip="deney tasarımı",z="zor",g="P43",
  k="Okul spor kulübündeki öğrenciler, bir solukta verilebilen hava miktarını basitçe karşılaştırmak için bir yöntem geliştirdi: Derin bir soluk alan öğrenci tek nefeste balonu şişiriyor, arkadaşı da balonun çevresini mezurayla ölçüyor.",
  p=[("Kulüp, \"Düzenli spor yapan öğrenciler bir solukta daha fazla hava verebilir.\" hipotezini sınamak istiyor. Bu yöntemle yapılacak bir deney tasarlayınız.",
      "Aynı yaştaki, düzenli spor yapan bir grup öğrenci ile düzenli spor yapmayan bir grup öğrenci seçilir. Her öğrenci derin soluk alıp tek nefeste özdeş bir balonu şişirir; balonun çevresi ölçülür. Her öğrenci ölçümü üç kez tekrarlar ve ortalaması alınır; iki grubun ortalamaları karşılaştırılır.",5,
      "İki grubu karşılaştıran bir deney yazıp tekrar ya da ortalama almaya değinmeyen öğrenciye 3 puan; tek grupla deney tasarlayan öğrenciye 1 puan verilir."),
     ("Çizimdeki masada aynı büyüklükte ve renkte balonların bulunmasının deney için önemi nedir?",
      "Balonların özdeş olması sabit tutulan değişkendir; farklı balonlar farklı kolaylıkta şişebileceği için sonuç balondan değil öğrencinin verdiği havadan kaynaklanmalıdır.",3,
      "'Balonlar aynı olmalı' deyip nedenini açıklamayan öğrenciye 1 puan verilir."),
     ("Ölçüm sonuçlarını kaydetmek için nasıl bir tablo hazırlarsınız? Sütun başlıklarını yazınız.",
      "Örnek sütunlar: Öğrenci, Grup (spor yapan / yapmayan), 1. ölçüm (cm), 2. ölçüm (cm), 3. ölçüm (cm), Ortalama (cm).",2,
      "Grup ve ölçüm sütunlarından birini eksik bırakan öğrenciye 1 puan verilir.")])

o(tip="örnek olay",z="kolay",g="P44",
  k="Kerem'in bir günü akış şemasıyla gösterilmiştir. Rehber öğretmeni, Kerem'in solunum sistemi sağlığı açısından günlük hayatta birçok yanlış uygulama yaptığını söyledi.",
  p=[("Şemadaki yanlış uygulamalardan üçünü yazınız.",
      "Motoru çalışan serviste egzoz dumanı solumak; teneffüslerde pencereyi hiç açmamak; tozlu depoda maskesiz top oynamak; sigara içilen kapalı kafede ders çalışmak; akşam saatlerce ekran başında hareketsiz kalmak (herhangi üçü).",3,
      "Her doğru uygulama 1 puandır; aynı uygulamayı farklı sözcüklerle iki kez yazan öğrenciye bir kez puan verilir."),
     ("Seçtiğiniz üç yanlış uygulamanın her biri için doğru davranışı yazınız.",
      "Örnek: Servise kapıdan uzakta, motoru kapalıyken binmek; teneffüslerde pencereyi açıp bahçeye çıkmak; top oynamak için açık havayı seçmek; dumansız ortamlarda ders çalışmak; ekran süresini sınırlayıp spor ya da yürüyüş yapmak.",4,
      "Üç doğru davranıştan ikisini yazan öğrenciye 3 puan, birini yazana 1 puan verilir."),
     ("Kerem'in günündeki en uzun süren yanlış uygulama hangisidir? Bunun solunum sistemine etkisini açıklayınız.",
      "19.00-24.00 arasında beş saat ekran başında hareketsiz oturmaktır. Hareketsizlik solunum kaslarının çalışmasını ve güçlenmesini engeller; kapalı ortamda uzun süre kalmak temiz hava almayı azaltır.",3,
      "Uygulamayı doğru seçip etkisini açıklamayan öğrenciye 1 puan verilir.")])

o(tip="görüş değerlendirme",z="zor",
  k="Sınıf tartışmasında iki öğrenci şu görüşleri savundu:\nOsman: \"Nargilede duman sudan geçtiği için temizlenir; sigara kadar zararlı değildir.\"\nTülin: \"Elektronik sigarada yalnız su buharı vardır; sigarayı bırakmanın en iyi yolu odur.\"",
  p=[("Osman'ın görüşünü değerlendiriniz; hatalıysa düzelterek yazınız.",
      "Yanlıştır. Su, dumandaki zararlı maddeleri temizlemez; nargile dumanı da tütün ve zararlı maddeler taşır. Nargile oturumları uzun sürdüğü için çok miktarda duman solunur ve bağımlılık gelişebilir.",4,
      "'Yanlış' deyip suyun dumanı temizlemediğini belirtmeyen öğrenciye 1 puan; zararlı madde ve bağımlılıktan yalnız birine değinen öğrenciye 3 puan verilir."),
     ("Tülin'in görüşünü değerlendiriniz.",
      "Yanlıştır. Elektronik sigara buharında yalnız su yoktur; bağımlılık yapan ve soluk yollarına zarar veren maddeler bulunur. Sigarayı bırakmak için sağlık kuruluşlarından (sigara bırakma polikliniği, aile hekimi, ALO 171) destek alınmalıdır.",4,
      "'Yanlış' deyip yalnız buharın içeriğine ya da yalnız bırakma desteğine değinen öğrenciye 2 puan verilir."),
     ("İki öğrencinin bilgilerini nasıl doğrulamaları gerektiğini yazınız.",
      "Bilgilerini Sağlık Bakanlığı ya da Yeşilay gibi kurumların resmî kaynaklarından araştırmalı, bir hekime ya da öğretmenlerine danışarak doğrulamalıdırlar.",2,
      "Yalnız 'araştırmalılar' yazıp kaynağı belirtmeyen öğrenciye 1 puan verilir.")])

o(tip="farkındalık tasarımı",z="orta",g="P45",
  k="Okul töreninde solunum sağlığı farkındalık konuşması yapacak olan Nehir'in hazırlık sürecinden bir an çizimde görülüyor. Nehir, arkasındaki panodaki resimleri konuşmasında kullanacak.",
  p=[("Panodaki dört resmin her biri için konuşmaya ekleyebileceği birer öneri cümlesi yazınız.",
      "Örnek: Açık pencere: 'Teneffüslerde sınıfı havalandıralım.' Koşan çocuk: 'Haftada birkaç gün spor yapalım.' Üzeri çizili sigara: 'Sigaradan ve sigara içilen ortamlardan uzak duralım.' Meyve-sebze kâsesi: 'Dengeli beslenerek vücut direncimizi destekleyelim.'",4,
      "Her doğru öneri 1 puandır; korkutucu ya da hastalık odaklı yazılan cümleye puan verilmez."),
     ("Nehir'in konuşmasında hastalıklardan söz etmeden olumlu bir dil kullanmasının dinleyiciler üzerindeki etkisini açıklayınız.",
      "Olumlu dil, dinleyicileri korkutmak yerine sağlıklı davranışlara özendirir; ne yapmaları gerektiğini açıkça gösterdiği için önerilerin uygulanma olasılığını artırır.",3,
      "Yalnız 'daha güzel olur' gibi gerekçesiz cevap veren öğrenciye puan verilmez; özendirmeye değinen öğrenciye 2 puan verilir."),
     ("Nehir konuşmasında kullanacağı bilgilerin güvenilir olduğunu dinleyicilere nasıl gösterebilir?",
      "Bilgilerin kaynağını söyleyebilir (ör. Sağlık Bakanlığı, ders kitabı) ve bilgileri hangi uzmanla doğruladığını belirtebilir.",3,
      "Kaynak ya da doğrulamadan yalnız birini belirten öğrenciye 2 puan verilir.")])

o(tip="yanlış uygulama-doğru davranış",z="kolay",g="P46",
  k="Bir sınıfta yapılan ankette öğrencilerin günlük hayatta sık yaptığı dört yanlış uygulama ve bunların sıklığı tabloda verilmiştir.",
  p=[("Tablodaki her yanlış uygulama için yapılması gereken doğru davranışı yazınız.",
      "Kapalı ve kalabalık ortamları düzenli aralıklarla havalandırmak; tozlu temizlikte maske takmak ve nemli bezle silmek; sigara içilen araca binmemek, aileden araçta sigara içmemesini istemek; ekran süresini sınırlayıp ara vererek hareket etmek ve spor yapmak.",4,
      "Her doğru davranış 1 puandır."),
     ("Tablodaki sıklıkları dikkate alarak sınıf için önce hangi iki uygulamanın değiştirilmesi gerektiğini gerekçesiyle yazınız.",
      "Havalandırmama ve ekran başında hareketsiz oturma; ikisi de her gün yapılmaktadır, bu yüzden solunum sistemine etkisi en sürekli olan uygulamalardır.",3,
      "İki uygulamayı doğru seçip sıklığa dayanan gerekçe yazmayan öğrenciye 2 puan verilir."),
     ("Sigara içilen arabada yolculuk etmenin, pencere açılsa bile neden zararlı olduğunu açıklayınız.",
      "Araç içi dar bir alandır; pencere açılsa da dumanın büyük bölümü araçta kalır ve yolcular tarafından solunur.",3,
      "Dumanın araçta kaldığını belirtip yolcuların soluduğuna değinmeyen öğrenciye 2 puan verilir.")])

o(tip="varsayım",z="zor",
  k="Fen öğretmeni solunum sağlığıyla ilgili iki varsayım kartı hazırladı.\n1. kart: Bir şehirde bütün kapalı alanlarda sigara içilmesi yasaklanırsa\n2. kart: Bir öğrenci bir yıl boyunca haftada üç gün yüzmeye giderse",
  p=[("1. karttaki durumun, sigara içmeyen insanların solunum sağlığına etkisini açıklayınız.",
      "Kapalı alanlarda dumana maruz kalma azalır; sigara içmeyen kişiler kafe, lokanta ve iş yerlerinde duman solumaz, solunum yolları dumandan korunur.",4,
      "Dumana maruz kalmanın azalacağını yazıp içmeyenlerle ilişkilendirmeyen öğrenciye 2 puan verilir."),
     ("2. karttaki öğrencinin solunum sisteminde bir yıl sonra beklenen değişimi ve nedenini yazınız.",
      "Solunum kasları (diyafram ve kaburgalar arası kaslar) güçlenir; bir solukta alınıp verilebilen hava miktarı artar, öğrenci daha geç yorulur. Nedeni, düzenli egzersizde solunum kaslarının sürekli çalışmasıdır.",4,
      "Değişimi doğru yazıp nedeni açıklamayan öğrenciye 2 puan verilir."),
     ("İki karttaki durumları, kişinin kendi davranışına bağlı olan ve topluma bağlı olan olarak sınıflandırınız.",
      "1. kart toplumsal bir düzenlemedir (yasal kural); 2. kart kişinin kendi davranışına bağlıdır.",2,
      "Yalnız birini doğru sınıflandıran öğrenciye 1 puan verilir.")])
