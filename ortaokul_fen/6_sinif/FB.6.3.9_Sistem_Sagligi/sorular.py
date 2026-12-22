KOD="FB.6.3.9"; AD="Denetleyici ve düzenleyici sistemlerin sağlığı için yapılması gerekenlerle ilgili bilgi toplayabilme"
from ciz import *
import textwrap
from matplotlib.patches import FancyBboxPatch, Ellipse, Polygon
MV,AC,TR,GR="#1f4e8c","#dfeaf7","#e08a2e","#555555"
def tuval(w,h):
    """0-10w x 0-10h birimlik boş çizim alanı (1 birim = 0,1 inç)"""
    def sar(f):
        def g(ax): ax.set_xlim(0,10*w); ax.set_ylim(0,10*h); ax.axis("off"); f(ax)
        return (g,(w,h))
    return sar
def yz(ax,x,y,s,fs=10,n=0,**k):
    k.setdefault("ha","center"); k.setdefault("va","center")
    ax.text(x,y,"\n".join(textwrap.fill(p,n) for p in s.split("\n")) if n else s,fontsize=fs,**k)
def kutu(ax,x,y,w,h,s="",fs=10,n=0,fc="white",ec="#333",r=.8,**k):
    ax.add_patch(FancyBboxPatch((x+r,y+r),w-2*r,h-2*r,boxstyle=f"round,pad={r}",fc=fc,ec=ec,lw=1.3))
    if s: yz(ax,x+w/2,y+h/2,s,fs,n,**k)
def cizelge(bas,sat,gen,fs=9.5,n=None,sol=True):
    """bas: başlıklar, sat: satırlar, gen: sütun genişlikleri (birim), n: sütun başına sarma"""
    n=n or [0]*len(bas); W=sum(gen)
    def sar(v,j): return textwrap.fill(v,n[j]) if n[j] else v
    hs=[max(sar(v,j).count("\n")+1 for j,v in enumerate(r))*1.75+1.5 for r in [bas]+sat]; H=sum(hs)
    @tuval(W/10+.1,H/10+.1)
    def f(ax):
        y=H+.5
        for i,(r,h) in enumerate(zip([bas]+sat,hs)):
            x=.5; y-=h
            for j,(v,g) in enumerate(zip(r,gen)):
                ax.add_patch(Rectangle((x,y),g,h,fc="#cfe0f3" if i==0 else ("#f6f9fd" if i%2==0 else "white"),ec="#444",lw=.9))
                a="left" if sol and j==0 and i>0 else "center"
                ax.text(x+(1 if a=="left" else g/2),y+h/2,sar(v,j),ha=a,va="center",fontsize=fs,weight="bold" if i==0 else "normal")
                x+=g
    return f
def konusma(liste,n=52,w=5.8):
    """liste: [(ad, söz)] sıra ile konuşma balonları"""
    b=[textwrap.fill(s,n) for _,s in liste]; hs=[(t.count("\n")+1)*1.8+2.2 for t in b]; H=sum(h+1.2 for h in hs)
    @tuval(w,H/10)
    def f(ax):
        y=H
        for (ad,_),t,h in zip(liste,b,hs):
            y-=h+1.2
            ax.add_patch(Circle((3.6,y+h/2+.8),1.5,fc="#b9cde4",ec="#333")); yz(ax,3.6,y+h/2-1.7,ad,9,weight="bold")
            kutu(ax,8.5,y+.3,10*w-9.5,h,t,9.5,fc="#fbfbf4"); ax.add_patch(Polygon([(8.7,y+h/2+1.2),(8.7,y+h/2-.2),(6.6,y+h/2+.5)],fc="#fbfbf4",ec="#333",lw=1))
    return f
def eks(ax,xl="",yl=""):
    ax.spines[["top","right"]].set_visible(False); ax.set_xlabel(xl,fontsize=10); ax.set_ylabel(yl,fontsize=10); ax.tick_params(labelsize=9.5)
def okc(ax,a,b,c="#333",rad=0): ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=14,color=c,lw=1.6,shrinkA=0,shrinkB=0,connectionstyle=f"arc3,rad={rad}"))
def agac(kok,alt,cik=("1. çıkış","2. çıkış","3. çıkış","4. çıkış"),n=(44,24)):
    """tanılayıcı dallanmış ağaç: kök ifade, (doğru dalı, yanlış dalı) ifadeleri"""
    @tuval(5.8,3.5)
    def f(ax):
        kutu(ax,12,27.5,34,6,kok,9.5,n[0],fc="#eaf2fb")
        for i,(x,h) in enumerate([(1,"D"),(30,"Y")]):
            kutu(ax,x,13,27,8.6,alt[i],9.5,n[1],fc="#fdf6ea"); okc(ax,(29,27.5),(x+13.5,21.7)); yz(ax,19 if i==0 else 39,25.6,h,11,weight="bold")
            for j in (0,1):
                cx=x+6.5+14*j; okc(ax,(x+13.5,13),(cx,6)); yz(ax,cx+(-.6 if j==0 else .6)*1.5+(0),9.6,"DY"[j],11,weight="bold",ha="right" if j==0 else "left"); kutu(ax,cx-5.5,1.5,11,4.3,cik[2*i+j],9.5,fc="#eeeeee")
    return f
def q(tip,kalip,kurgu,z,k,s,cel,coz,g=None,islev=None,dogru=None,baglam=True):
    d=dict(tip=tip,kalip=kalip,kurgu=kurgu,z=z,k=k,s=s,cel=cel,coz=coz)
    if g: d.update(g=g,islev=islev)
    if dogru: d.update(sira=True,dogru=dogru)
    if not baglam: d["baglam"]=False
    return d
def o(tip,kurgu,z,k,p,g=None,islev=None):
    d=dict(tip=tip,kurgu=kurgu,z=z,k=k,p=p)
    if g: d.update(g=g,islev=islev)
    return d
CIZ,GEM,T,O={},{},[],[]
# ---- kodla çizilen görseller
@tuval(5.8,3.7)
def _arama(ax):
    ax.add_patch(Rectangle((.3,.3),57.4,36.4,fc="white",ec="#444",lw=1.4)); kutu(ax,2,31,54,4.4,"ergenlikte uyku neden önemlidir",10,fc="#f2f2f2")
    for i,(b,t) in enumerate([("1  Uyku Kaçıran Teyze'nin Günlüğü","Bence çocuklar az uyusa da olur. (Yazar adı ve kaynak yok)"),("2  Süper Yastık Mağazası","Uykunuz yastığımızla düzelir! Hemen satın alın."),("3  Üniversite Hastanesi - Çocuk Sağlığı Bölümü","Yazan: çocuk doktoru. Kaynaklar listesi var. Tarih: 2026"),("4  Sohbet Forumu - \"uyku\" başlığı","Takma adlı 48 kişi görüşünü yazdı.")]):
        y=27.2-7*i; yz(ax,3,y,b,10,ha="left",weight="bold",color="#1a3f8a"); yz(ax,3,y-2.7,t,9.5,ha="left"); ax.plot([2,56],[y-4.6]*2,c="#ccc",lw=.8) if i<3 else None
CIZ["P02"]=_arama
CIZ["P04"]=cizelge(["Ölçüt (0-2 puan)","K","L","M","N"],[["Yazan kişi konunun uzmanı mı?","2","0","2","1"],["Bilgi güncel mi?","2","2","1","2"],["Kaynak gösterilmiş mi?","0","2","2","1"],["Satış amacı taşımıyor mu?","2","2","1","1"]],[28,7,7,7,7])
@tuval(5.8,3)
def _haber(ax):
    ax.add_patch(Rectangle((.5,1),27,27,fc="#fdf3e4",ec="#444",lw=1.3)); ax.add_patch(Rectangle((30.5,1),27,27,fc="#eef5fc",ec="#444",lw=1.3))
    yz(ax,14,25,"HABER SİTESİ",10,weight="bold"); yz(ax,44,25,"ARAŞTIRMA RAPORU",10,weight="bold")
    yz(ax,14,13,"\"Bilim kanıtladı: Ceviz yiyen her çocuğun hafızası güçleniyor, sınavlarda başarısızlık sona eriyor!\"",10,22); yz(ax,44,13,"\"Sekiz hafta ceviz yiyen 40 öğrenciden 22'sinin hafıza testi puanı biraz arttı. Daha çok kişiyle araştırma yapılmalıdır.\"",10,23)
CIZ["P06"]=_haber
def _seker(ax):
    a=["Kola","Soğuk çay","Limonata","Meyveli süt","Ayran"]; d=[35,20,16,8,0]; ax.bar(a,d,color="#e9b7a0",ec="k",width=.6)
    for i,v in enumerate(d): ax.text(i,v+.8,v,ha="center",fontsize=10)
    ax.set_ylim(0,41); eks(ax,"","Bir bardaktaki\neklenmiş şeker (g)")
CIZ["P07"]=(_seker,(5.5,2.7))
def _tepki(ax):
    ax.plot([5,6,7,8,9],[.42,.38,.33,.29,.27],"-o",c=MV); ax.set_xticks([5,6,7,8,9]); ax.set_ylim(.2,.46); ax.set_yticks([.2,.25,.3,.35,.4,.45]); ax.set_yticklabels(["0,20","0,25","0,30","0,35","0,40","0,45"]); ax.grid(alpha=.3)
    for x,v in zip([5,6,7,8,9],[.42,.38,.33,.29,.27]): ax.text(x+.08,v+.012,f"{v:.2f}".replace(".",","),fontsize=9.5)
    ax.set_xlim(4.7,9.5); eks(ax,"Gece uyku süresi (saat)","Işığa tepki süresi (s)")
CIZ["P08"]=(_tepki,(5.4,2.9))
def _gece(ax):
    for a,b,t,c in [(20,21.5,"Ödev","#cfe3c0"),(21.5,23.5,"Telefon ve\noyun","#f3c48b"),(23.5,30.5,"Uyku","#9db9dc"),(30.5,32,"Kahvaltı\nve yol","#e8e8e8")]:
        ax.barh(0,b-a,left=a,color=c,ec="k",height=.6); ax.text((a+b)/2,0,t,ha="center",va="center",fontsize=9.5)
    ax.set_yticks([]); ax.set_xticks(range(20,33)); ax.set_xticklabels([f"{h%24:02d}.00" for h in range(20,33)],rotation=45); ax.set_xlim(20,32); ax.set_ylim(-.45,.45); eks(ax,"Saat"); ax.spines["left"].set_visible(False)
CIZ["P09"]=(_gece,(5.9,1.9))
def _yan(ax):
    ax.bar([0,1],[72,76],color=["#d9d9d9","#e08a2e"],ec="k",width=.55); ax.set_xticks([0,1]); ax.set_xticklabels(["İçmeyenler","FIRTINA içenler"]); ax.set_ylim(70,77.6); ax.set_yticks(range(70,78)); ax.set_xlim(-.6,1.6)
    ax.set_title("FIRTINA enerji içeceği dikkati ÜÇE KATLAR!",fontsize=11,weight="bold"); eks(ax,"","Dikkat puanı")
CIZ["P10"]=(_yan,(4.6,3.1))
@tuval(5.8,2.4)
def _kart(ax):
    for i,(s,t) in enumerate([("K","Doğrulanan bilgileri tabloya yazdı."),("L","Hekimle görüşmeye ve hastane sitesine bakmaya karar verdi."),("M","Bilgileri başka bir kaynakla kontrol etti."),("N","Kaynaklardan guatr hakkında bilgiler buldu.")]):
        x=.6+14.4*i; kutu(ax,x,1,13.4,21,fc="#fffbe9"); yz(ax,x+6.7,19,s,12,weight="bold"); yz(ax,x+6.7,9.5,t,9.2,13,)
CIZ["P11"]=_kart
@tuval(5.8,4.2)
def _karar(ax):
    kutu(ax,14,34,30,7,"Bilgiyi bir uzman ya da resmî kurum mu veriyor?",9.8,28,fc="#eaf2fb"); kutu(ax,1,20,26,7.5,"İkinci bir güvenilir kaynak aynı bilgiyi veriyor mu?",9.8,24,fc="#eaf2fb"); kutu(ax,34,20,23,7.5,"Bilgi bir ürün satışıyla ilgili mi?",9.8,22,fc="#eaf2fb")
    okc(ax,(24,34),(14,27.7)); okc(ax,(34,34),(45.5,27.7)); yz(ax,16,31.6,"Evet",10,weight="bold"); yz(ax,43,31.6,"Hayır",10,weight="bold")
    for x,t,a,h in [(0.3,"KAYDET",9,"Evet"),(14.8,"UZMANA SOR",19,"Hayır"),(29.3,"KULLANMA",40,"Evet"),(43.8,"YENİ KAYNAK ARA",51,"Hayır")]:
        kutu(ax,x,3,13.7,7,t,9.8,11,fc="#fdf6ea",weight="bold"); okc(ax,(a,20),(x+6.8,10.2)); yz(ax,(a+x+6.8)/2+(3.2 if a in(19,51) else -3.2),15.6,h,10,weight="bold")
CIZ["P12"]=_karar
@tuval(5,3)
def _not(ax):
    ax.add_patch(Rectangle((1,1),48,28,fc="#fffdf0",ec="#444",lw=1.4)); yz(ax,25,26,"BİLGİ NOTU",11,weight="bold")
    for i,(a,b) in enumerate([("Konu:","Tiroit bezinin sağlığı"),("Bilgi:","İyot eksikliği tiroit bezinin büyümesine yol açabilir."),("Kaynağın adı:","Bölge Hastanesi Sağlık Sayfası"),("Yazan kişi:","Dr. Selda Akın, iç hastalıkları uzmanı")]):
        y=20.5-5.2*i; yz(ax,3,y,a,9.5,ha="left",weight="bold"); yz(ax,15.5 if i>1 else 9,y,textwrap.fill(b,42 if i<2 else 46),9.5,ha="left"); ax.plot([3,47],[y-2.6]*2,c="#aac",lw=.7)
CIZ["P13"]=_not
def _sac(ax):
    x=[.5,1,1.5,2,2.5,3,3.5,4,4.5,5]; y=[9.5,10,9.2,9,8.6,8.4,8.8,7.5,7.8,6.8]
    ax.plot(x,y,"o",c=MV,ms=8); ax.set_xlim(0,5.6); ax.set_ylim(6,11); ax.grid(alpha=.35); eks(ax,"Yatmadan önceki ekran süresi (saat)","Uyku süresi (saat)")
CIZ["P14"]=(_sac,(5.3,2.9))
def _kaza(ax):
    x=np.arange(3); k=[8,30,24]; m=[27,31,23]; ax.bar(x-.19,k,.36,color="#7fa6d3",ec="k",label="Kask takanlar (100 kişi)"); ax.bar(x+.19,m,.36,color="#f3c48b",ec="k",hatch="//",label="Kask takmayanlar (100 kişi)")
    for i in range(3): ax.text(i-.19,k[i]+.7,k[i],ha="center",fontsize=9.5); ax.text(i+.19,m[i]+.7,m[i],ha="center",fontsize=9.5)
    ax.set_xticks(x); ax.set_xticklabels(["Baş","Kol","Bacak"]); ax.set_ylim(0,45); eks(ax,"Yaralanan bölge","Yaralanan kişi sayısı"); ax.legend(fontsize=9.5,frameon=False,loc="upper left")
CIZ["P16"]=(_kaza,(5.5,3))
def _guatr(ax):
    ax.plot(range(1,9),[30,31,30,24,17,11,8,6],"-o",c=MV); ax.axvline(3,c="#b00020",ls="--",lw=1.4); ax.text(3.12,37,"İyotlu tuz dağıtımı başladı",fontsize=9.5,color="#b00020",va="center")
    ax.set_ylim(0,41); ax.set_xticks(range(1,9)); ax.grid(alpha=.3); eks(ax,"Yıl","Guatr görülen kişi\n(100 kişide)")
CIZ["P17"]=(_guatr,(5.4,2.8))
CIZ["P18"]=cizelge(["Tarih","Yapılan iş"],[["3 Aralık","Araştırma sorusunu yazdım: Kafein uykuyu nasıl etkiler?"],["4 Aralık","Kaynaklarımı seçtim: ders kitabı, hastane sitesi, okul doktoru."],["6 Aralık","Bir videoda \"Kafein uykuyu derinleştirir.\" bilgisini buldum."],["7 Aralık","Bu bilgiyi araştırma raporuma yazdım."],["9 Aralık","Bilgiyi doktora sordum; \"Kafein uykuyu bozar.\" dedi."]],[11,46],n=[0,60])
CIZ["P19"]=konusma([("Öğrenci","Beynimiz için uyku neden önemli?"),("Hekim","Uyurken beyin gün içinde öğrenilenleri düzenler. Az uyuyunca dikkat azalır."),("Öğrenci","Hafta içi 5 saat uyuyup hafta sonu uzun uyusam olur mu?"),("Hekim","Önermem. Senin yaşında her gece düzenli olarak 9-12 saat uyumak gerekir.")])
@tuval(4.6,3)
def _etiket(ax):
    kutu(ax,2,1,17,28,fc="#e6eef8"); yz(ax,10.5,24,"ENERJİ\nİÇECEĞİ",11,weight="bold"); yz(ax,10.5,14,"500 mL",13,weight="bold"); yz(ax,10.5,6,"1 kutu",10)
    ax.add_patch(Rectangle((22,4),22.5,22,fc="white",ec="#333",lw=1.3)); yz(ax,33.2,23,"250 mL'de",10.5,weight="bold"); ax.plot([22,44.5],[20.5]*2,c="k",lw=1)
    for i,(a,b) in enumerate([("Kafein","80 mg"),("Şeker","27 g"),("Enerji","115 kcal")]): yz(ax,23.5,17.5-5*i,a,10.5,ha="left"); yz(ax,43,17.5-5*i,b,10.5,ha="right")
CIZ["P21"]=_etiket
@tuval(5.8,3)
def _esle(ax):
    sol=["Bisiklete kaskla binme","İyotlu tuz kullanma","Aşırı şekerden kaçınma","Boya yaparken odayı havalandırma"]; sag=["Pankreas","Beyin","Tiroit bezi","Böbrek üstü bezi"]; b=[1,2,0,3]
    for i in range(4):
        kutu(ax,.5,23-7*i,24,6,sol[i],9.5,21,fc="#f6f9fd"); kutu(ax,43,23-7*i,14.5,6,sag[i],9.5,12,fc="#fdf6ea")
        ax.plot([24.5,43],[26-7*i,26-7*b[i]],c=MV,lw=1.8); t=.16; yz(ax,24.5+18.5*t,26-7*i+(7*(i-b[i]))*t,"KLMN"[i],10.5,weight="bold",bbox=dict(fc="white",ec=MV,boxstyle="circle,pad=.22"))
CIZ["P23"]=_esle
# OYSS
CIZ["P51"]=cizelge(["Gün","Yatmadan önce ekran (saat)","Uyku (saat)","Dikkat testi (10 puan)"],[["Pazartesi","0,5","9,5","9"],["Salı","2","8","7"],["Çarşamba","3","6,5","5"],["Perşembe","1","9","8"],["Cuma","3,5","6","4"]],[12,17,10,14],fs=9.5,n=[0,16,0,13])
def _kamp(ax):
    a=["Eylül","Ekim","Kasım","Aralık","Ocak"]; ax.plot(a,[18,42,55,61,38],"-o",c=MV)
    for i,v in enumerate([18,42,55,61,38]): ax.text(i,v+4,v,ha="center",fontsize=10)
    ax.axvspan(.5,3.5,color="#e4efe0",zorder=0); ax.text(2,80,"Haftalık hatırlatma yapıldı",ha="center",fontsize=9.5); ax.set_ylim(0,90); eks(ax,"","Kask takan öğrenci\n(bisikletli 100 kişide)")
CIZ["P54"]=(_kamp,(5.5,2.8))
@tuval(5.8,3)
def _iki(ax):
    for x,b,t,a,c in [(.5,"1. KAYNAK","Şeker hastalığı yalnız çok tatlı yiyenlerde görülür. Bu tozu içen hasta ilacını bırakabilir!","Yazan: \"ŞifacıUsta\"\nTarih: yok\nToz: 450 TL","#fdf3e4"),(30,"2. KAYNAK","Şeker hastalığının farklı türleri vardır. Kalıtım, beslenme ve hareketsizlik etkili olabilir. İlaçlar hekime danışılmadan bırakılmaz.","Yazan: hormon hastalıkları hekimi\nTarih: Mart 2026","#eef5fc")]:
        ax.add_patch(Rectangle((x,.6),27.5,28.6,fc=c,ec="#444",lw=1.3)); yz(ax,x+13.7,26.6,b,10.5,weight="bold"); yz(ax,x+13.7,17.3,t,9.8,25); ax.plot([x+1,x+26.5],[9.2]*2,c="#888",lw=.8); yz(ax,x+13.7,4.9,a,9.3)
CIZ["P55"]=_iki
@tuval(5.4,3.4)
def _rapor(ax):
    ax.add_patch(Rectangle((1,.8),52,32.4,fc="white",ec="#444",lw=1.4)); yz(ax,27,30.2,"ARAŞTIRMA RAPORU: Kafein ve Sinir Sistemi",10.5,weight="bold")
    for i,s in enumerate(["Sorum: Kafein uykuyu nasıl etkiler?","Bulduğum bilgi: Akşam alınan kafein uykuya dalmayı zorlaştırabilir. Bir videoda kafeinin zekâyı iki kat artırdığı söyleniyordu, onu da yazdım.","Kaynaklarım: İnternet, bir video, bir kitap","Doğrulama: Videonun çok izlendiğini gördüm, bu yüzden doğru kabul ettim.","Sonuç: Kafein hem uykuyu bozar hem de zekâyı artırır."]):
        yz(ax,3,[26.2,20.8,15.4,10.8,5.2][i],textwrap.fill(s,60),9.3,ha="left")
CIZ["P58"]=_rapor
def _gun(ax):
    d=[7,7,1.5,.5,5,3]; l=["Uyku\n7 saat","Okul\n7 saat","Ödev 1,5 saat","Hareket 0,5 saat","Ekran\n5 saat","Yemek, yol, dinlenme\n3 saat"]
    ax.pie(d,labels=l,colors=["#9db9dc","#e8e8e8","#cfe3c0","#f6e27a","#f3c48b","white"],startangle=90,counterclock=False,labeldistance=1.16,wedgeprops=dict(ec="k"),textprops=dict(fontsize=9.5))
CIZ["P60"]=(_gun,(5.2,3.4))
CIZ["P61"]=konusma([("Cemre","Boyum kısa. Spor salonundaki bir abi büyüme hormonu iğnesi satıyor. Hormon doğal bir madde, zararı olmaz."),("Taylan","Hormonlar çok az miktarda bile vücudu etkiler. Böyle bir iğneyi ancak hekim gerekli görürse kullanabilirsin.")])
CIZ["P62"]=cizelge(["Kaynak","Kim hazırlamış?","Ne zaman?","Ne anlatıyor?"],[["K kitabı","Sinir hastalıkları uzmanı","1987","Beyin sarsıntısının belirtileri ve bakımı"],["L sayfası","Resmî sağlık kurumu","2026","Beyin sarsıntısının belirtileri ve bakımı"],["M videosu","Bisiklet mağazası","2026","Kask modelleri ve indirimli fiyatları"],["N röportajı","Okul doktoru","2025","Beyin sarsıntısında ilk yapılacaklar"]],[12,15,10,20],n=[0,15,0,22])
def _test(ax):
    x=np.arange(2); a=[12,12]; b=[9,14]; ax.bar(x-.19,a,.36,color="#d9d9d9",ec="k",label="İlk gün"); ax.bar(x+.19,b,.36,color="#7fa6d3",ec="k",label="Bir hafta sonra")
    for i in x: ax.text(i-.19,a[i]+.3,a[i],ha="center",fontsize=10); ax.text(i+.19,b[i]+.3,b[i],ha="center",fontsize=10)
    ax.set_xticks(x); ax.set_xticklabels(["1. grup\n(her gece 6 saat uyku)","2. grup\n(her gece 10 saat uyku)"]); ax.set_ylim(0,19); ax.set_yticks(range(0,17,4)); eks(ax,"","Akılda tutulan\nsözcük (20 sözcükte)"); ax.legend(fontsize=9.5,frameon=False,ncol=2,loc="upper center")
CIZ["P65"]=(_test,(5.4,3))
# ---- Gemini / ChatGPT görselleri
GEM["P01"]=("Four equal panels in one row, each showing a different child riding a bicycle on the same park path, three-quarter front view, heads clearly visible. Panel 1: a helmet worn level, low on the forehead, chin strap fastened under the chin. Panel 2: the same type of helmet pushed far back so the whole forehead is bare, strap fastened. Panel 3: the helmet sits level but the chin strap hangs loose and open on both sides. Panel 4: the helmet hangs on the handlebar and the child's head is bare. All four children smile. No text, no check marks, no crosses.",["1","2","3","4"])
GEM["P03"]=("Four small bedroom scenes at night in one row, equal size, a moon visible only through the windows of rooms 2, 3 and 4. Room 1: dark room, thick curtains fully closed, no moon visible, a child asleep, nothing else in use, a closed book on the bedside table. Room 2: a child lying in bed awake, face lit by a tablet held close. Room 3: a child asleep but a television is switched on, brightly lighting the room, with sound waves suggested by curved lines. Room 4: a child sitting up in bed awake with a large cup of dark coffee on the bedside table, the lamp off. No text, no clocks.",["1. oda","2. oda","3. oda","4. oda"])
GEM["P05"]=("Science class experiment, two panels side by side, same scale. In each panel a ruler-straight wooden stand holds a release clip at exactly the same height above the same grey floor tile, and an egg has just been dropped. Left panel: the egg lies cracked on the floor with yolk leaking, no covering. Right panel: an identical egg lies whole on the floor inside a small round cup-shaped shell lined with thick white foam, fastened with a strip of tape. Nothing else on the floor. No text, no numbers.",["1. deneme","2. deneme"])
GEM["P28"]=("Summer seaside pier, side view with the water shown as a transparent cut-away so that the depth is visible. A teenage boy in a swimming T-shirt and shorts is in mid-air, diving head first with arms at his sides. The water under him is very shallow, only knee-deep compared with a smaller child who stands in it nearby, and the sandy bottom with flat rocks is clearly visible just below the surface. On the pier an adult runs towards him with a raised open palm. No text, no warning signs.",[])
GEM["P29"]=("Four kitchen storage scenes for table salt in one row, equal size, same white salt in each. Scene 1: a glass jar without lid standing next to a lit stove burner with steam from a pot around it. Scene 2: a dark brown jar with a tight lid inside a closed-looking cool cupboard with the door drawn half transparent. Scene 3: a clear glass jar with a lid on a window sill in strong direct sunlight. Scene 4: an open paper bag of salt beside a wet sink with water drops on it. No text or labels on any container.",["1","2","3","4"])
GEM["P30"]=("Medical textbook style illustration, two panels side by side, head-and-neck front view of two adult women wearing collared blouses. Left panel: a normal slender neck. Right panel: a clearly visible smooth, wide swelling at the front lower part of the neck, just above the collarbones, on both sides of the windpipe. In both panels the butterfly-shaped gland in the lower front of the neck is drawn as a semi-transparent pink overlay: small on the left, about three times larger on the right. Faces calm, skin otherwise healthy. No text, no arrows.",["1. kişi","2. kişi"])
GEM["P31"]=("Living room, afternoon. Two elderly neighbours sit on a sofa with tea glasses. One woman, smiling helpfully, hands her own opened blister pack of small tablets to her neighbour, who holds out her hand to take one while touching her throat with the other hand. On the wall hangs a landscape picture. A telephone stands unused on a side table. No doctor in the scene. No text on the medicine pack.",[])
GEM["P15"]=("Three equal panels in one row, each showing the same house painter painting a metal door in the same small room with the same open can of solvent paint and visible light vapour. Panel 1: the window is closed and the painter wears no mask. Panel 2: the window is wide open with the curtain blowing, and the painter wears no mask. Panel 3: the window is wide open with the curtain blowing, and the painter wears a respirator mask with two round filters. Everything else is identical: same clothes, same can size, same door. No text.",["1","2","3"])
GEM["P20"]=("Four equal scenes in one row, each showing a sixth-grade student collecting information in a different way. Scene 1: a girl reading a thick encyclopedia in a library. Scene 2: a boy with a small voice recorder sitting opposite a doctor in a white coat with a stethoscope. Scene 3: a girl handing out identical sheets of paper to many classmates sitting at desks, several already filling them in with pencils. Scene 4: a boy looking through a microscope at a glass slide. No readable text anywhere.",["1","2","3","4"])
GEM["P22"]=("Reaction-time experiment, two panels side by side, same camera angle. In both panels the same adult hand has released the same long wooden ruler (plain, no numbers, coloured bands only: from the bottom up green, yellow, orange, red) and the same twelve-year-old boy sitting at the same table catches it between thumb and finger. Left panel: the boy looks fresh and catches the ruler low, in the green band near its bottom end. Right panel: the boy has tired half-closed eyes and dark circles, and catches the ruler high, in the red band near the top. No text, no numbers.",["1. gün","2. gün"])
GEM["P24"]=("Living room in winter with one window open only a hand's width. A grandfather sits in an armchair by the window holding a lit cigarette, blowing smoke towards the window; clearly drawn grey smoke still drifts through the room and reaches a six-year-old girl playing with blocks on the carpet and a baby in a cradle. The girl rubs her eyes. No ashtray brand, no text.",[])
GEM["P25"]=("Cut-away side view of a family car on a road, four passengers visible, all awake. Seat 1 (driver's seat): a woman with the seat belt correctly over her shoulder and hips. Seat 2 (front passenger): a man with the shoulder belt tucked under his arm instead of over the shoulder. Seat 3 (back seat left): a small child sitting in a child car seat with the harness fastened. Seat 4 (back seat right): a boy kneeling on the seat without a belt, looking out of the rear window. Draw a small star marker above seat 1, a triangle above seat 2, a circle above seat 3 and a square above seat 4. No text.",[])
GEM["P26"]=("A phone screen shown large, held by a child's hand. On the screen a live video: a man in a white coat with a toy-like stethoscope holds up a shiny jar of green powder and winks. Behind him, clearly visible, a home kitchen, a ring light, stacks of identical jars and cardboard shipping boxes, and a colourful shopping-basket icon beside the jar. Floating hearts and thumbs-up icons rise at the side of the screen. No readable text, no numbers, no real app logo.",[])
GEM["P27"]=("Four equal scenes in one row about a twelve-year-old girl who wants to follow her sleep. Scene 1: morning light, she sits on her bed and fills one row of a hand-drawn table on a clipboard; several earlier rows are already filled with scribbles. Scene 2: she chats and laughs with a friend on a school bench, no paper. Scene 3: she takes a photo of her made bed with a phone. Scene 4: she sits at a desk looking up, scratching her head, trying to remember, in front of a completely blank page, with a wall calendar whose many days are crossed out behind her. No readable text.",["1","2","3","4"])
GEM["P52"]=("A student's bedroom study corner late at night, one detailed scene. A thirteen-year-old girl works at a desk, yawning. On the desk: two empty tall soft-drink cans and an open packet of sweets; a phone lit up beside her notebook; the only lamp is on. A wall clock without numerals shows the hands at half past twelve. Under the desk, a skateboard and, in the corner under a pile of clothes and covered with dust, an unused helmet with cobweb. The bed is made and empty. No text, no brand names.",[])
GEM["P56"]=("Two transparent round plastic containers with lids standing on a school laboratory bench, same size, same camera angle, side by side. In the left container a brain-shaped pink jelly floats in the middle of clear water that fills the container completely. In the right container an identical brain-shaped pink jelly lies on the bottom of the dry, empty container. A hand holds each lid, ready to shake; the jellies are still whole. Beside them lie a stopwatch without numbers and an extra pink jelly on a plate. No text.",["1. kap","2. kap"])
GEM["P59"]=("Open-air market stall scene. A salesman with a microphone headset praises plain glass bottles of brown herbal liquid piled into a pyramid. In front of the stall an elderly man, wearing a small round blood-sugar sensor patch on his upper arm, holds a bottle in one hand and with the other hand is dropping his own medicine box into a rubbish bin. His twelve-year-old granddaughter holds his sleeve with a worried face and points across the street, where a health centre building with a plain red crescent symbol stands. No readable text.",[])
GEM["P63"]=("School library corner prepared for an interview. A female doctor in a white coat sits at a round table speaking. Four sixth-grade students sit around her: the first student looks at the doctor and holds a sheet with a neat list of handwritten scribble lines; the second student writes notes in a notebook; the third student plays a game on a phone under the table; the fourth student interrupts by talking loudly to the third with an open mouth. On the table a voice recorder lies switched off, its cable unplugged. No readable text.",["1. öğrenci","2. öğrenci","3. öğrenci","4. öğrenci"])
# ---- TEST
T+=[
q("karar","görselli","KG8","kolay","Bisiklet turuna çıkacak dört çocuğun kaskını tur rehberi tek tek denetliyor. Kaskın düştüğünde başı koruyabilmesi için alnı örtmesi, düz durması ve kayışının çene altında bağlı olması gerekiyor.\n\n**Rehber hangi çocuğun olduğu gibi yola çıkmasına izin vermelidir?**",
 ["1. çocuk","2. çocuk","3. çocuk","4. çocuk"],
 [None,"Kayışı bağlıdır ama kask arkaya itilmiştir; alnı açıkta kaldığı için koşulu sağlamaz.","Kaskın yeri doğrudur; ancak kayış açık olduğundan düşme sırasında kask başından çıkabilir.","Kaskı yanında bulundurmayı yeterli sayar; gidonda asılı kask başı koruyamaz."],
 "Üç koşul birlikte aranır: alnı örtme, düz durma ve bağlı kayış. Bunların hepsini yalnız 1. çocuk sağlar. Kask, beyni darbelere karşı korumaya yardım eder; yanlış takıldığında bu koruma azalır.",
 "P01","Öğrenci her çocuğun kaskı nasıl taktığını yalnız görselden görür.",dogru="1. çocuk"),
q("karar","görselli","KG18","kolay","Araştırma ödevi için arama yapan İpek, ekrana gelen dört sonuçtan ilk olarak en güvenilir olanı açmak istiyor. Yazarın uzman olmasına ve kaynak gösterilmesine dikkat ediyor.\n\n**İpek ilk olarak hangi sonucu açmalıdır?**",
 ["1. sonuç","2. sonuç","3. sonuç","4. sonuç"],
 ["Yazarın adı ve kaynağı yoktur; \"bence\" sözü kişisel görüş olduğunu gösterir.","Sayfanın amacı bilgi vermek değil, yastık satmaktır.",None,"Yazan kişi sayısının çok olmasını güven sayar; oysa kişiler takma adlıdır ve uzman oldukları bilinmez."],
 "3. sonuç bir üniversite hastanesine aittir; yazıyı çocuk doktoru hazırlamış, kaynaklar ve tarih belirtilmiştir. Öteki sonuçlarda kişisel görüş, satış amacı ya da kimliği bilinmeyen yazarlar vardır. İlk sırada çıkmak bir sayfayı güvenilir yapmaz.",
 "P02","Öğrenci sonuçların yazarını ve amacını yalnız arama ekranından okur.",dogru="3. sonuç"),
q("oncullu_cikarim","öncüllü","KG8","orta","Uyku uzmanı, dört çocuğun gece odasını inceliyor ve uykuyu bozan etkenleri not alıyor.\n\nI. 1. odada ışık, ses ya da kafein kaynağı görülmemektedir.\nII. 3. odadaki çocuk uyuduğu için uykusunu bozan bir etken yoktur.\nIII. 4. odadaki çocuk, kafeinli içecek nedeniyle uykuya dalmakta zorlanıyor olabilir.\n\n**Uzmanın notlarından hangileri doğrudur?**",
 ["Yalnız I","I ve II","I ve III","II ve III"],
 ["4. odadaki kahveyi gözden kaçırır; kahve kafein içerir ve uykuya dalmayı zorlaştırabilir.","Uyuyor olmayı yeterli sayar; açık televizyonun ışığı ve sesi uyku kalitesini düşürebilir.",None,"1. odanın uygun olduğunu atlar, 3. odadaki açık televizyonu ise dikkate almaz."],
 "1. oda karanlıktır ve kullanılan bir araç yoktur; I doğrudur. 3. odada televizyon açıktır; ışık ve ses, çocuk uyusa da uykuyu bozabilir, II yanlıştır. 4. odada çocuk uyanıktır ve yanında kahve vardır; III doğrudur. Yeterli ve kesintisiz uyku sinir sistemi için gereklidir.",
 "P03","Öğrenci odalardaki etkenleri yalnız görselden belirler.",dogru="I ve III"),
q("karar","tablolu","KG15","zor","Proje ekibi, hormonların sağlığı hakkında bulduğu K, L, M ve N kaynaklarına puan veriyor. Bir kaynak ancak toplam puanı en az 6 ise ve hiçbir ölçütten 0 almamışsa kullanılacaktır.\n\n**Ekip hangi kaynağı kullanabilir?**",
 ["K","L","M","N"],
 ["Toplamı 6'dır; ancak kaynak gösterme ölçütünden 0 aldığı için ikinci koşulu sağlamaz.","Toplam puana bakıp durur; uzmanlık ölçütünden 0 almıştır.",None,"Hiç 0 almamıştır ama toplamı 1 + 2 + 1 + 1 = 5'tir; ilk koşulu sağlamaz."],
 "Toplamlar K: 6, L: 6, M: 6 ve N: 5'tir; N elenir. K kaynak göstermediği, L uzman tarafından yazılmadığı için birer 0 almıştır. M'nin toplamı 2 + 1 + 2 + 1 = 6'dır ve hiç 0'ı yoktur; iki koşulu da yalnız M sağlar.",
 "P04","Öğrenci kaynakların puanlarını yalnız tablodan alır.",dogru="M"),
q("model_benzetme","görselli","KG12","orta","Trafik haftasında bir sınıf, kaza anında başın nasıl korunduğunu göstermek için yumurtalarla deney yapıyor. Özdeş iki yumurta aynı yükseklikten aynı zemine bırakılıyor.\n\n**2. denemede yumurtanın çevresindeki köpüklü kap, gerçek yaşamda neyin görevini gösterir?**",
 ["Kaskın darbeyi azaltmasının","Beynin vücudu yönetmesinin","Omuriliğin uyarı iletmesinin","Beyinciğin dengeyi sağlamasının"],
 [None,"Modelde korunan yapı yumurtadır; köpüklü kap ise onu dışarıdan sarar.","Köpüklü kap uyarı taşımaz; yalnız çarpmanın etkisini azaltır.","Yumurtanın devrilmeden durması değil, kırılmaması sınanmaktadır."],
 "Yükseklik, zemin ve yumurta aynıdır; değişen yalnız köpüklü kaptır. Kapsız yumurta kırılmış, kaplı olan sağlam kalmıştır. Kask da benzer biçimde darbenin etkisini azaltarak başı ve beyni korumaya yardım eder.",
 "P05","Öğrenci iki denemenin farkını ve sonucunu yalnız görselden görür."),
q("hata_bulma","uzun şıklı","KG4","zor","Hafıza hakkında bilgi toplayan Yağız, bir haber okuyor. Sonra haberin dayandığı araştırma raporunu bulup ikisini karşılaştırıyor.\n\n**Haber, rapordaki bilgiyi hangi yönden değiştirmiştir?**",
 ["Öğrencilerin bir bölümünde görülen küçük artışı herkes için kesin sonuç gibi vermiştir.","Araştırmaya katılan öğrenci sayısını gerçekte olduğundan daha az göstermiştir.","Cevizin hafızayı zayıflattığını bulan araştırmayı tam tersi bir sonuçla duyurmuştur.","Bütün öğrencilerde görülen büyük artışı küçük ve önemsiz bir sonuç gibi vermiştir."],
 [None,"Haberde öğrenci sayısı hiç verilmemiştir; 40 kişi bilgisi yalnız raporda bulunur.","Raporda zayıflama değil, 22 öğrencide biraz artış bildirilmiştir; yön değişmemiş, ölçü abartılmıştır.","Haber ile raporun rollerini karıştırır; küçük artıştan söz eden rapor, abartan haberdir."],
 "Raporda 40 öğrencinin 22'sinde \"biraz\" artış olduğu ve daha çok araştırma gerektiği yazar. Haber ise \"kanıtladı\", \"her çocuğun\" ve \"sona eriyor\" sözleriyle sonucu genellemiş ve kesinleştirmiştir. Sağlık bilgisini asıl kaynağından doğrulamak bu yüzden önemlidir.",
 "P06","Öğrenci haber ile raporun sözlerini yalnız görselden karşılaştırır."),
q("grafik_yorumlama","grafikli","KG13","orta","Okul kantinindeki içeceklerin eklenmiş şeker miktarı grafikte verilmiştir. Pankreasın sağlığı için hekim, Zerrin'e bir günde içeceklerden en çok 25 g eklenmiş şeker almasını söylüyor. Zerrin bugün iki farklı içecekten birer bardak içecektir.\n\n**Zerrin hangi iki içeceği seçerse sınırı aşmaz?**",
 ["Limonata ile meyveli süt","Soğuk çay ile meyveli süt","Kola ile ayran","Soğuk çay ile limonata"],
 [None,"20 + 8 = 28 g eder; sınır 3 g aşılır.","Ayranda şeker olmamasına bakar; kola tek başına 35 g içerir.","İki içecek de tek başına sınırın altındadır ama birlikte 36 g eder."],
 "Seçilen iki bardağın şekeri toplanır. Limonata ile meyveli süt 16 + 8 = 24 g eder ve 25 g sınırının altında kalır. Her içeceğin tek başına sınırın altında olması yetmez; soğuk çay ile limonatanın toplamı 36 g'dır.",
 "P07","Öğrenci içeceklerin şeker miktarını yalnız grafikten okur."),
q("veri_yorumlama","grafikli","KG3","orta","Bisiklet takımının antrenörü, sporcuların uyku süresi ile yanan ışığa tepki verme süresini bir ay boyunca kaydediyor.\n\n**Kayıtlara göre antrenör sporculara ne söylemelidir?**",
 ["Az uyuduğunuzda tehlikeyi görüp fren yapmanız gecikebilir.","Az uyuduğunuzda ışığa daha hızlı tepki verirsiniz.","Uyku süreniz ne olursa olsun tepki süreniz aynı kalır.","Beş saat uyuduğunuzda tepki süreniz en kısa olur."],
 [None,"Tepki süresinin büyük olmasını hızlı tepki sanır; süre uzadıkça tepki yavaşlar.","Grafikte 5 saatte 0,42 s, 9 saatte 0,27 s'dir; değerler aynı değildir.","Beş saatteki 0,42 s en kısa değil, en uzun tepki süresidir."],
 "Uyku 5 saatten 9 saate çıktıkça tepki süresi 0,42 s'den 0,27 s'ye inmiştir; yani iyi uyuyan sporcu daha çabuk tepki vermiştir. Az uyuyan sporcunun tepkisi geciktiğinden fren yapması da gecikebilir. Düzenli uyku sinir sisteminin iyi çalışmasına katkı sağlar.",
 "P08","Öğrenci uyku ve tepki sürelerini yalnız grafikten okur."),
q("veri_yorumlama","görselli","KG6","zor","Okul doktoru, altıncı sınıf öğrencisi Çınar'dan bir gecesini zaman çizelgesinde göstermesini istiyor. Doktor, Çınar'ın sabah aynı saatte kalkarak en az 9 saat uyumasını öneriyor.\n\n**Çınar en geç saat kaçta uyumuş olmalıdır?**",
 ["20.30","21.30","22.30","23.30"],
 ["Önerilen en az süreyi 10 saat gibi hesaplar; soru en geç saati istemektedir.",None,"7 saatlik uykuya 1 saat eklemeyi yeterli sayar; bu durumda uyku 8 saat olur.","Çizelgedeki şimdiki uyku saatini yazar; bu durumda yalnız 7 saat uyur."],
 "Çizelgede uyku 23.30'da başlayıp 06.30'da bitmektedir; bu 7 saattir. Kalkış saati değişmeyeceği için 06.30'dan 9 saat geriye gidilir ve 21.30 bulunur. Çınar bunun için gece 21.30-23.30 arasındaki telefon ve oyun süresini kaldırmalıdır.",
 "P09","Öğrenci uykunun başlangıç ve bitiş saatini yalnız çizelgeden okur.",dogru="21.30"),
q("hata_bulma","grafikli","KG7","zor","Bir firma, enerji içeceğinin reklamında bir dikkat testinin sonuçlarını kullanıyor. Test 100 puan üzerindendir. Matematik öğretmeni, \"Grafik doğru sayılarla çizilmiş ama yanıltıcı.\" diyor.\n\n**Grafiği yanıltıcı yapan durum hangisidir?**",
 ["Puan ekseni 70'ten başladığı için 4 puanlık fark çok büyük görünmektedir.","Sütunların rengi farklı olduğu için iki grup birbiriyle karşılaştırılamamaktadır.","Puan ekseni 0'dan başladığı için gruplar arasındaki fark gizlenmektedir.","İçmeyenlerin puanı daha yüksek olduğu hâlde sütunu kısa çizilmiştir."],
 [None,"Renk farkı sütunların okunmasını engellemez; yanılgı sütun boylarının oranından doğar.","Eksende ilk değer 0 değil 70'tir; fark gizlenmemiş, tersine büyütülmüştür.","İçmeyenler 72, içenler 76 puan almıştır; kısa sütun daha küçük değere aittir."],
 "Puanlar 72 ve 76'dır; aradaki fark yalnız 4 puandır, \"üçe katlama\" yoktur. Eksen 70'ten başladığı için sütunların görünen boyları 2 ve 6 birimdir; bu yüzden biri ötekinin üç katı gibi durur. Eksen 0'dan başlasaydı sütunlar neredeyse aynı boyda olurdu.",
 "P10","Öğrenci eksenin başlangıcını ve puanları yalnız grafikten okur."),
q("surec_siralama","görselli","KG17","kolay","Guatr hastalığını araştıran bir öğrenci, yaptığı dört işi ayrı kartlara yazmış ancak kartları düşürüp karıştırmıştır.\n\n**Kartlar bilgi toplama sürecine göre nasıl sıralanmalıdır?**",
 ["L - N - M - K","N - L - M - K","L - N - K - M","M - L - N - K"],
 [None,"Bilgiyi bulmayı, kaynak seçmeden önceye koyar; önce hangi araçların kullanılacağı belirlenir.","Kaydetmeyi doğrulamadan önce yapar; K kartında ise \"doğrulanan\" bilgilerden söz edilir.","Kontrol edilecek bilgi henüz bulunmadan doğrulama yapılamaz."],
 "Önce kullanılacak kaynaklar belirlenir (L), sonra bu kaynaklardan bilgi bulunur (N). Bulunan bilgi başka bir kaynakla kontrol edilerek doğrulanır (M). En son doğrulanan bilgi kaydedilir (K).",
 "P11","Öğrenci yapılan işleri yalnız kartlardan okur."),
q("karar","görselli","KG15","zor","Sınıf, bulduğu bilgilerle ne yapacağına bir karar şemasıyla karar veriyor.\n1. bilgi: Bir beyin cerrahının yazısında yer alıyor; bakılan ikinci güvenilir kaynak ise farklı bir şey söylüyor.\n2. bilgi: Kim olduğu bilinmeyen bir gezginin sayfasında yer alıyor; sayfada satılan bir ürün yok.\n\n**Şemaya göre bu iki bilgi için sırasıyla ne yapılmalıdır?**",
 ["Uzmana sor - Yeni kaynak ara","Kaydet - Kullanma","Uzmana sor - Kullanma","Kaydet - Yeni kaynak ara"],
 [None,"Uzman yazısını tek başına yeterli sayar; ikinci bilgide ise satış olmadığını gözden kaçırır.","İlk karar doğrudur; ikinci sayfada satış olmadığı için şema \"kullanma\" kutusuna götürmez.","İkinci karar doğrudur; ancak iki kaynak farklı şey söylediği için ilk bilgi hemen kaydedilemez."],
 "1. bilgiyi uzman vermektedir (Evet) ama ikinci kaynak aynı bilgiyi vermemektedir (Hayır); şema \"uzmana sor\" kutusuna ulaşır. 2. bilgiyi uzman vermemektedir (Hayır), satışla da ilgisi yoktur (Hayır); şema \"yeni kaynak ara\" kutusuna ulaşır.",
 "P12","Öğrenci karar yollarını yalnız şemadan izler."),
q("arastirma_tasarimi","görselli","KG9","kolay","Fen öğretmeni, toplanan her bilgi için bir not kartı doldurulmasını istiyor. Kartta bilginin kendisi, kaynağın adı, yazan kişi ve bilginin yayımlandığı tarih bulunmalıdır. Hazal'ın kartı öğretmene ulaşmıştır.\n\n**Hazal'ın kartında hangi bilgi eksiktir?**",
 ["Yayımlanma tarihi","Yazan kişinin mesleği","Kaynağın adı","Bezin sağlığıyla ilgili bilgi"],
 [None,"Kartta yazan kişinin iç hastalıkları uzmanı olduğu açıkça belirtilmiştir.","\"Bölge Hastanesi Sağlık Sayfası\" yazılarak kaynağın adı verilmiştir.","İyot eksikliğinin etkisini anlatan cümle kartta bulunmaktadır."],
 "Kartta konu, bilgi, kaynağın adı ve yazan kişi vardır; bilginin ne zaman yayımlandığı yazmaz. Tarih, sağlık bilgisinin güncel olup olmadığını anlamak için gereklidir.",
 "P13","Öğrenci hangi bölümlerin dolu olduğunu yalnız karttan görür."),
q("grafik_yorumlama","grafikli","KG3","zor","On öğrenci, yatmadan önce ekrana baktıkları süreyi ve o gece kaç saat uyuduklarını kaydediyor. Grafikteki her nokta bir öğrenciyi göstermektedir.\n\n**Grafikteki veriler hangi cümleyi doğrular?**",
 ["Ekrana 2 saatten az bakanların hepsi 9 saatten çok uyumuştur.","Ekrana en az bakan öğrenci, en uzun uyuyan öğrencidir.","Ekrana 4 saat ve daha çok bakanların hepsi 7 saatten az uyumuştur.","Ekran süresi daha uzun olan her öğrenci daha az uyumuştur."],
 [None,"En az bakan (0,5 saat) 9,5 saat uyumuştur; en uzun uyuyan ise 1 saat bakan öğrencidir.","4 saat ve üstündeki üç öğrenciden yalnız biri 7 saatten az uyumuştur.","Genel eğilimi kesin kural sayar; 3,5 saat bakan öğrenci, 3 saat bakandan daha çok uyumuştur."],
 "2 saatten az ekrana bakan üç öğrenci (0,5; 1 ve 1,5 saat) 9 saatin üzerinde uyumuştur. Noktalar genel olarak aşağı doğru ilerler; ancak her noktada bu kural geçerli değildir. Bu yüzden \"her\" ve \"hepsi\" sözlerini noktalarla tek tek denetlemek gerekir.",
 "P14","Öğrenci öğrencilerin ekran ve uyku sürelerini yalnız grafikten okur."),
q("arastirma_tasarimi","görselli","KG11","zor","İş güvenliği uzmanı, boya buharının sinir sistemine etkisini azaltan önlemleri inceliyor. Baş ağrısı kayıtlarını kullanarak yalnız havalandırmanın etkisini görmek istiyor.\n\n**Uzman hangi durumların kayıtlarını karşılaştırmalıdır?**",
 ["1 ve 2","1 ve 3","2 ve 3","1, 2 ve 3"],
 [None,"İki durumda hem pencere hem maske farklıdır; hangisinin etkili olduğu anlaşılamaz.","İkisinde de pencere açıktır; bu karşılaştırma maskenin etkisini gösterir.","Üç kayıt birlikte alınınca pencere ve maske aynı anda değişmiş olur."],
 "Yalnız havalandırmanın etkisi için pencere farklı, maske durumu aynı olmalıdır. 1. durumda pencere kapalı, 2. durumda açıktır ve ikisinde de maske yoktur. 2 ve 3 karşılaştırılırsa pencere aynı kaldığı için maskenin etkisi görülür.",
 "P15","Öğrenci pencere ve maske durumunu yalnız görselden belirler.",dogru="1 ve 2"),
q("grafik_yorumlama","grafikli","KG2","zor","Bir hastane, bisiklet kazası geçiren 100 kasklı ve 100 kasksız kişinin yaralanan bölgelerini karşılaştırıyor.\n\n**Bu verilerden kaskla ilgili hangi sonuç çıkarılır?**",
 ["Baş yaralanmasını azaltmış, kol ve bacağı belirgin etkilememiştir.","Baş, kol ve bacak yaralanmalarının hepsini aynı ölçüde azaltmıştır.","Kaza sayısını azaltmış, yaralanan bölgeleri ise değiştirmemiştir.","Baş yaralanmasını tümüyle önlemiş, bacak yaralanmasını artırmıştır."],
 [None,"Kolda 30-31, bacakta 24-23 değerleri neredeyse eşittir; azalma yalnız başta belirgindir.","İki grupta da kaza geçiren 100'er kişi incelenmiştir; grafik kaza sayısını göstermez.","Kasklı 8 kişide de baş yaralanması vardır; bacaktaki 1 kişilik fark ise anlamlı değildir."],
 "Baş yaralanması kask takmayanlarda 27, takanlarda 8 kişidir. Kol (30-31) ve bacak (24-23) değerleri neredeyse aynıdır. Kask, sardığı bölgeyi yani başı korumaya yardım eder; 8 kişide yaralanma görülmesi korumanın tam olmadığını da gösterir.",
 "P16","Öğrenci bölgelere göre yaralı sayılarını yalnız grafikten okur."),
q("hipotez_sinama","grafikli","KG18","zor","Dağlık bir ilçede guatr sık görülmektedir. Araştırmacılar \"İyot eksikliği giderilirse guatr azalır.\" hipotezini sınamak için ilçede iyotlu tuz dağıtıp sekiz yıl boyunca kayıt tutuyor.\n\n**Kayıtlar hipotezle ilgili hangi sonuca götürür?**",
 ["Destekler; guatr dağıtımdan önce değişmezken sonra düzenli olarak azalmıştır.","Çürütür; guatr dağıtımdan önce de aynı hızla azalmaya devam etmiştir.","Destekler; guatr dağıtımın başladığı yıl yarıya inmiş, sonra değişmemiştir.","Çürütür; sekizinci yılda guatr görülen kişiler hâlâ bulunmaktadır."],
 [None,"İlk üç yılda değerler 30, 31 ve 30'dur; dağıtımdan önce azalma yoktur.","Azalma bir yılda olmamıştır; değer üçüncü yıldan sonra yıllar içinde 30'dan 6'ya inmiştir.","Hipotez guatrın biteceğini değil azalacağını söyler; 30'dan 6'ya inmesi bununla uyumludur."],
 "Dağıtımdan önceki üç yılda 100 kişide yaklaşık 30 kişi guatrlıdır. Dağıtımdan sonra sayı 24, 17, 11, 8 ve 6'ya düşmüştür. Değişim dağıtımdan sonra başladığı için veriler hipotezi destekler. İyot, tiroit bezinin hormon üretmesi için gereklidir.",
 "P17","Öğrenci dağıtımdan önceki ve sonraki değerleri yalnız grafikten okur."),
q("hata_bulma","tablolu","KG4","orta","Berat, araştırmasını bitirdiğinde raporundaki bilginin yanlış olduğunu öğreniyor. Hatanın nerede başladığını bulmak için araştırma günlüğünü inceliyor.\n\n**Berat'ın çalışma sırasındaki hatası hangisidir?**",
 ["Bilgiyi doğrulamadan önce raporuna yazması","Araştırma sorusunu bilgiyi bulduktan sonra yazması","Kaynaklarını bilgiyi bulduktan sonra seçmesi","Bilgiyi bulmadan önce doktora danışması"],
 [None,"Araştırma sorusu 3 Aralık'ta, yani bütün işlerden önce yazılmıştır.","Kaynaklar 4 Aralık'ta seçilmiş, bilgi 6 Aralık'ta bulunmuştur; sıra doğrudur.","Doktora 9 Aralık'ta sorulmuştur; bu, bilginin bulunmasından üç gün sonradır."],
 "Berat bilgiyi 6 Aralık'ta bulmuş, 7 Aralık'ta rapora yazmış, doktora ise ancak 9 Aralık'ta sormuştur. Doğrulama, kaydetmeden önce yapılmalıydı. Doktora önce danışsaydı yanlış bilgi rapora girmeyecekti.",
 "P18","Öğrenci işlerin tarih sırasını yalnız günlükten okur."),
q("oncullu_cikarim","öncüllü","KG3","kolay","Altıncı sınıfa giden Ferhat, uyku konusunda bir hekimle röportaj yapıyor ve konuşmayı yazıya geçiriyor.\n\nI. Uyku sırasında beyin çalışmayı bırakır.\nII. Ferhat için hafta içi 5 saat uyku yeterli değildir.\nIII. Az uyumak dikkati azaltabilir.\n\n**Hekimin sözlerinden hangi bilgilere ulaşılır?**",
 ["Yalnız II","I ve III","II ve III","I, II ve III"],
 ["Hekimin az uyuyunca dikkatin azaldığını söylediği cümleyi atlar.","Uyumayı beynin durması sanır; hekim, beynin uykuda bilgileri düzenlediğini söylemektedir.",None,"I'i de doğru sayar; oysa bu cümle hekimin ilk açıklamasıyla çelişir."],
 "Hekim, uyurken beynin öğrenilenleri düzenlediğini söyler; demek ki beyin çalışmayı sürdürür ve I yanlıştır. Düzenli olarak 9-12 saat uyku önerdiği için 5 saat yetersizdir (II). Az uyuyunca dikkatin azaldığını da belirtmiştir (III).",
 "P19","Öğrenci hekimin açıklamalarını yalnız röportaj metninden okur.",dogru="II ve III"),
q("arastirma_tasarimi","görselli","KG9","kolay","\"Okulumuzdaki öğrenciler gece ortalama kaç saat uyuyor?\" sorusuna yanıt arayan bir ekip, bilgi toplamanın dört yolunu düşünüyor.\n\n**Ekibin sorusuna en uygun yol hangisidir?**",
 ["1. yol","2. yol","3. yol","4. yol"],
 ["Ansiklopedi genel bilgi verir; bu okuldaki öğrencilerin uyku süresini içermez.","Doktor önerilen uyku süresini söyleyebilir ama okuldaki her öğrencinin kaç saat uyuduğunu bilemez.",None,"Mikroskop çok küçük yapıları incelemeye yarar; uyku süresi mikroskopla ölçülmez."],
 "Sorulan, okuldaki öğrencilere ait bir bilgidir; bu bilgi ancak öğrencilerin kendisinden toplanabilir. 3. yolda çok sayıda öğrenciye aynı form dağıtılmaktadır, yani anket yapılmaktadır. Uygun araç, araştırma sorusuna göre seçilir.",
 "P20","Öğrenci bilgi toplama yollarını yalnız görselden belirler.",dogru="3. yol"),
q("veri_yorumlama","görselli","KG15","zor","Hekim, 40 kg kütleli bir çocuğun bir günde en çok 100 mg kafein almasını, enerji içeceklerinden ise uzak durmasını öneriyor. Bu çocuk, etiketi verilen kutunun tamamını içerse ne olacağını merak ediyor.\n\n**Etikete göre çocuğun alacağı kafein için hangisi doğrudur?**",
 ["160 mg alır; sınırı 60 mg aşar.","80 mg alır; sınırın altında kalır.","40 mg alır; sınırın altında kalır.","240 mg alır; sınırı 140 mg aşar."],
 [None,"Etiketteki 80 mg'ı kutunun tamamına ait sanır; bu değer 250 mL içindir.","Kutu 500 mL olduğu hâlde 80 mg'ı ikiye katlamak yerine ikiye böler.","Kutuda iki yerine üç tane 250 mL varmış gibi 80 mg'ı 3 ile çarpar."],
 "Etikette kafein 250 mL için 80 mg olarak verilmiştir; kutu ise 500 mL'dir. 500 mL'de iki tane 250 mL bulunduğundan 2 × 80 = 160 mg kafein alınır. Sınır 100 mg olduğundan 60 mg aşılır. Fazla kafein çarpıntıya ve uykusuzluğa yol açabilir.",
 "P21","Öğrenci kutunun hacmini ve kafein miktarını yalnız etiketten okur."),
q("neden_sonuc","görselli","KG5","orta","Asrın, bırakılan renkli çubuğu yakalama deneyini iki farklı günde yapıyor. Birinci günden önceki gece 9 saat, ikinci günden önceki gece 5 saat uyumuştur. Çubuk iki günde de aynı yükseklikten bırakılmıştır.\n\n**Asrın'ın sonuçları nasıl yorumlanmalıdır?**",
 ["Az uyuduğu gün çubuğu daha geç yakalamış, tepkisi yavaşlamıştır.","Az uyuduğu gün çubuğu daha erken yakalamış, tepkisi hızlanmıştır.","İki gün de çubuğu aynı renkten yakalamış, tepkisi değişmemiştir.","Çok uyuduğu gün çubuğu daha geç yakalamış, tepkisi yavaşlamıştır."],
 [None,"Üstteki renkten yakalamayı erken yakalama sanır; çubuk o ana kadar daha çok düşmüştür.","Görselde ilk gün alttaki yeşil, ikinci gün üstteki kırmızı bölüm tutulmaktadır.","Günleri karıştırır; 9 saat uyuduğu birinci gün çubuğun alt ucuna yakın yerden yakalamıştır."],
 "Çubuk düşerken parmakların arasından önce alt, sonra üst bölümü geçer. İlk gün alttaki yeşil bölüm, ikinci gün üstteki kırmızı bölüm yakalanmıştır; ikinci gün çubuk daha uzun süre düşmüştür. Az uyku, sinir sisteminin tepkisini yavaşlatmıştır.",
 "P22","Öğrenci çubuğun hangi bölümden yakalandığını yalnız görselden görür."),
q("hata_bulma","görselli","KG4","kolay","Sağlık panosu için hazırlanan eşleştirme oyununda her alışkanlık, en doğrudan koruduğu organ ya da beze çizgiyle bağlanmıştır. Çizgilerden biri yanlıştır.\n\n**Yanlış çizilen çizgi hangisidir?**",
 ["K","L","M","N"],
 ["Kask, başı ve içindeki beyni darbelerden korumaya yardım eder; çizgi doğrudur.","İyot, tiroit bezinin hormon üretimi için gereklidir; çizgi doğrudur.","Aşırı şeker, kan şekerini düzenleyen pankreası zorlayabilir; çizgi doğrudur.",None],
 "Boya buharındaki bazı maddeler solunduğunda baş dönmesine ve baş ağrısına yol açabilir, yani sinir sistemini etkiler. Bu yüzden N çizgisi böbrek üstü bezine değil beyne gitmelidir. Kask-beyin, iyot-tiroit ve şeker-pankreas eşleştirmeleri doğrudur.",
 "P23","Öğrenci hangi alışkanlığın nereye bağlandığını yalnız çizimden izler.",dogru="N"),
q("neden_sonuc","görselli","KG17","kolay","İskelede bir genç, uyarıya aldırmadan denize atlıyor. Cankurtaran, bu davranışın sinir sistemi açısından çok tehlikeli olduğunu anlatıyor.\n\n**Cankurtaranın en çok korktuğu sonuç hangisidir?**",
 ["Başın dibe çarpmasıyla boyun ve omuriliğin zedelenmesi","Deniz suyunun yutulmasıyla tiroit bezinin büyümesi","Güneş ışığı nedeniyle beyinciğin küçülmesi","Soğuk su nedeniyle büyüme hormonunun bitmesi"],
 [None,"Tiroit bezinin büyümesi iyot eksikliği gibi nedenlerle uzun sürede oluşur; atlayışla ilgisi yoktur.","Güneş ışığı kısa sürede beyinciği küçültmez; tehlike suyun derinliğindedir.","Soğuk suya girmek büyüme hormonunun bitmesine yol açmaz; asıl tehlike çarpmadır."],
 "Su, yanındaki küçük çocuğun ancak dizine gelecek kadar sığdır ve genç baş üstü atlamaktadır. Başı dibe çarparsa boyun omurları ve içinden geçen omurilik zedelenebilir. Omurilik beyin ile vücut arasında bilgi taşıdığı için bu zedelenme felce yol açabilir.",
 "P28","Öğrenci suyun sığ olduğunu ve baş üstü atlandığını yalnız görselden görür."),
q("karar","görselli","KG8","orta","Tuzdaki iyot; ışık, ısı ve nem nedeniyle zamanla azalmaktadır. Diyetisyen, tiroit bezinin sağlığı için iyotlu tuz kullanan ailelerin mutfaklarını geziyor.\n\n**Tuzunu iyodu en iyi koruyacak biçimde saklayan aile hangisidir?**",
 ["1. aile","2. aile","3. aile","4. aile"],
 ["Kavanoz kapaksızdır ve yanan ocağın yanındadır; ısı ile buhar iyodu azaltır.",None,"Kapaklı olması yeterli değildir; saydam kavanoz doğrudan güneş ışığı almaktadır.","Ağzı açık kâğıt torba ıslak lavabonun yanındadır; tuz nem almaktadır."],
 "Işık, ısı ve nemin üçünden de korunan tuz aranır. 2. ailenin tuzu koyu renkli, sıkı kapaklı kapta ve serin dolaptadır. 3. ailenin kavanozu kapaklı olsa da güneş altındadır; tek koşulu sağlamak yetmez.",
 "P29","Öğrenci tuzun hangi koşullarda saklandığını yalnız görselden görür.",dogru="2. aile"),
]
T+=[
q("neden_sonuc","uzun şıklı","KG18","orta","Muayeneye gelen iki kişinin boyun bölgesi çizimle gösterilmiştir. Hekim, 2. kişinin kan sonucuna bakarak sorunun iyot eksikliğinden kaynaklandığını söylüyor.\n\n**Hekimin 2. kişiyle ilgili açıklaması hangisi olabilir?**",
 ["Tiroit beziniz büyümüş; size uygun iyot kullanımını birlikte planlayalım.","Pankreasınız büyümüş; şekerli besinleri artırarak bezi küçültebilirsiniz.","Tiroit beziniz küçülmüş; bir süre iyotlu tuz kullanmayı bırakmalısınız.","Hipofiz beziniz büyümüş; boynunuza masaj yaparak iyileşebilirsiniz."],
 [None,"Büyüyen bez boynun ön alt bölümündedir; pankreas ise karın bölgesinde yer alır.","1. ve 2. kişinin bezlerini karıştırır; 2. kişide bez daha küçük değil, belirgin biçimde büyüktür.","Hipofiz beynin altındadır, boyunda görülmez; ayrıca masaj iyot eksikliğini gidermez."],
 "2. kişinin boynunda, kelebek biçimindeki tiroit bezi 1. kişininkinden çok daha büyüktür. İyot eksikliğinde tiroit bezi büyüyebilir; buna guatr denir. Tedaviyi ve iyot miktarını hekim belirler.",
 "P30","Öğrenci büyüyen bezin yerini yalnız çizimden belirler."),
q("hata_bulma","görselli","KG8","kolay","İki komşu, çay içerken sağlık sorunlarından konuşuyor. Birinin tiroit bezi için hekimin yazdığı hapları vardır. Öteki, boğazındaki rahatsızlığın aynı hastalıktan olduğunu düşünüyor.\n\n**Bu olaydaki yanlış davranış hangisidir?**",
 ["Başkasına yazılan hormon ilacını kullanmaya kalkmak","Rahatsızlığını güvendiği komşusuna anlatmak","Hekimin yazdığı ilacı evinde bulundurmak","Boğazındaki rahatsızlığı önemseyip çözüm aramak"],
 [None,"Rahatsızlığı paylaşmak zararlı değildir; yanlış olan, muayene olmadan ilaç almaktır.","İlaç sahibine hekim tarafından yazılmıştır; evde bulundurması olağandır.","Belirtiyi önemsemek doğrudur; ancak çözüm komşunun ilacı değil, hekime başvurmaktır."],
 "Görselde bir kadın kendi ilacından bir tane komşusuna vermektedir. Hormon ilaçlarının türünü ve miktarını hekim, muayene ve kan testiyle belirler. Aynı belirti farklı hastalıklardan kaynaklanabilir; başkasının ilacı hormon dengesini bozabilir.",
 "P31","Öğrenci ilacın komşuya verildiğini yalnız görselden görür."),
q("gorus_degerlendirme","görselli","KG10","orta","Evde sigara içen bir dede, \"Pencerenin yanında içiyorum, dumanın çocuklara zararı olmaz.\" diyor. Ailesi, bu sözün doğru olup olmadığını aile sağlığı merkezindeki hemşireye soruyor.\n\n**Hemşire, odanın durumuna bakarak ne söylemelidir?**",
 ["Yanlış; duman odada yayılmış, çocuklar da onu solumaktadır.","Doğru; pencere açık olduğundan dumanın tümü dışarı çıkmaktadır.","Doğru; dumandan yalnız sigarayı içen kişinin sinir sistemi etkilenir.","Yanlış; duman ancak çocuklar sigaraya dokunursa zarar verir."],
 [None,"Pencere yalnız aralıktır; dumanın odada kaldığı ve çocuklara ulaştığı görülmektedir.","Dumanı soluyan herkes etkilenebilir; buna pasif içicilik denir.","Yargısı doğrudur ama gerekçesi yanlıştır; zararlı maddeler dokunmakla değil, solunan havayla alınır."],
 "Görselde pencere aralık olduğu hâlde duman odanın içinde, küçük kızın ve bebeğin çevresindedir. Sigara içmeyenlerin dumanı soluması pasif içiciliktir. Dumandaki zararlı maddeler çocukların sinir sistemi sağlığını da olumsuz etkileyebilir; en doğrusu evde sigara içilmemesidir.",
 "P24","Öğrenci dumanın çocuklara ulaştığını yalnız görselden görür."),
q("olumsuz_kok","görselli","KG8","kolay","Ani bir frende başın ve omurganın korunması için arabadaki herkesin emniyet kemerini doğru takması ya da kendisine uygun koltukta oturması gerekir. Yola çıkmış bir arabadaki dört kişi işaretlerle gösterilmiştir.\n\n**Hangi kişiler yeterince korunmamaktadır?**".replace("**Hangi kişiler yeterince korunmamaktadır?**","**Hangi kişiler yeterince <u>korunmamaktadır</u>?**"),
 ["Üçgen ve kare","Yıldız ve daire","Üçgen ve daire","Yıldız ve kare"],
 [None,"Olumsuz soruyu gözden kaçırır; bu iki kişi doğru biçimde bağlanmıştır.","Üçgen için doğrudur; ancak dairedeki çocuk, kayışları bağlı çocuk koltuğunda oturmaktadır.","Kare için doğrudur; ancak yıldızdaki sürücünün kemeri omzundan ve kalçasından geçmektedir."],
 "Üçgenle gösterilen kişinin kemeri omzunun yerine kolunun altından geçmektedir. Kareyle gösterilen çocuk kemersizdir ve koltukta diz çökmüştür. Bu iki kişi ani frende öne savrulabilir; baş ve omurilik zedelenmesi tehlikesi taşırlar.",
 "P25","Öğrenci kemerlerin nasıl takıldığını yalnız görselden görür."),
q("gorus_degerlendirme","görselli","KG18","kolay","Ninesi telefonda canlı yayın izlerken Lale'ye dönüp \"Bak, beyaz önlüklü doktor bu tozun hafızayı güçlendirdiğini söylüyor, hemen alalım.\" diyor. Lale, ekrandaki ayrıntılara dikkatle bakıyor.\n\n**Lale'nin bilgiye güvenmemesi için en güçlü neden hangisidir?**",
 ["Konuşan kişinin tanıttığı ürünü satıyor olması","Yayının televizyonda değil telefonda izlenmesi","Yayını beğenen kişilerin sayısının az olması","Kavanozdaki tozun renginin yeşil olması"],
 [None,"Bilginin güvenilirliği izlenen araca değil, kaynağına ve kanıtlarına bağlıdır.","Beğeni sayısı güvenilirliğin ölçütü değildir; ayrıca ekranda bol bol beğeni işareti görülmektedir.","Bir ürünün rengi, hafızaya etkisi hakkında bilgi vermez."],
 "Yayın bir mutfaktan yapılmakta, arkada satılacak kavanozlar, kargo kutuları ve ekranda alışveriş sepeti görülmektedir. Kişinin satıştan kazanç sağlaması bilgiyi kuşkulu yapar; beyaz önlük giymesi doktor olduğunu kanıtlamaz. Bilgi, hekime ya da resmî sağlık kurumuna sorulmalıdır.",
 "P26","Öğrenci satış ipuçlarını yalnız ekrandaki ayrıntılardan bulur."),
q("karar","görselli","KG9","kolay","Uyku düzenindeki değişimi bir ay boyunca izlemek isteyen Zehra, topladığı bilgilerin eksiksiz ve karşılaştırılabilir olmasını istiyor.\n\n**Zehra'nın amacına en uygun kayıt hangi sahnededir?**",
 ["1. sahne","2. sahne","3. sahne","4. sahne"],
 [None,"Anlatılan bilgi yazıya geçmediği için bir ay sonra karşılaştırılamaz.","Yatağın fotoğrafı kaç saat uyunduğunu ya da nasıl uyanıldığını göstermez.","Günler geçtikten sonra hatırlamaya çalışmak eksik ve yanlış kayda yol açar."],
 "1. sahnede Zehra her sabah çizelgenin bir satırını doldurmaktadır. Böylece bilgi unutulmadan yazılır ve günler birbiriyle karşılaştırılabilir. 4. sahnede takvimde birçok gün geçmiş olmasına karşın sayfa boştur; akılda kalanlarla yapılan kayıt güvenilir olmaz.",
 "P27","Öğrenci kaydın nasıl ve ne zaman yapıldığını yalnız görselden görür.",dogru="1. sahne"),
q("karar","bağlam","KG8","kolay","Kar yağışı nedeniyle dağ köyünde internet kesilmiş, okul kütüphanesi de kapanmıştır. Köydeki sağlık evi ise açıktır. Rojda, dedesinin şeker hastalığında nelere dikkat etmesi gerektiğini bugün öğrenmek istiyor.\n\n**Rojda bilgi toplamak için hangi yolu seçmelidir?**",
 ["Sağlık evindeki hemşireyle görüşmek","Sağlık kurumunun internet sitesine bakmak","Kütüphanedeki sağlık kitaplarını taramak","Şeker hastası olmayan komşularına sormak"],
 [None,"Güvenilir bir araçtır ama internet kesik olduğu için bugün kullanılamaz.","Kitaplar yararlı olabilir; ancak okul kütüphanesi kapalıdır.","Komşulara ulaşılabilir fakat bu konuda uzman değillerdir."],
 "Seçilecek araç hem ulaşılabilir hem güvenilir olmalıdır. İnternet kesik ve kütüphane kapalı olduğundan bu iki yol bugün kullanılamaz. Açık olan sağlık evindeki hemşire, konuyu bilen ve yüz yüze soru sorulabilecek bir uzmandır."),
q("oncullu_cikarim","öncüllü","KG8","kolay","Tuğba, \"Omurilik zedelenirse kendi kendine birkaç günde iyileşir.\" cümlesini bir paylaşımda görüyor ve doğru olup olmadığını anlamak istiyor.\n\nI. Fizik tedavi uzmanına sormak\nII. Cümleyi üniversite hastanesinin yazısıyla karşılaştırmak\nIII. Paylaşımın kaç kez beğenildiğine bakmak\n\n**Tuğba bu yollardan hangilerini kullanmalıdır?**",
 ["Yalnız I","I ve II","II ve III","I, II ve III"],
 ["Uzmana sormayı yeterli bulup güvenilir yazılı kaynakla karşılaştırmayı dışarıda bırakır.",None,"Beğeni sayısını kanıt sayar, uzman görüşünü ise atlar.","Çok beğenilen bilginin doğru olduğunu sanır; beğeni bilgiyi doğrulamaz."],
 "Bilgiyi doğrulamak için uzman görüşüne ve güvenilir kaynaklara başvurulur; I ve II uygundur. Beğeni sayısı yalnız kaç kişinin hoşuna gittiğini gösterir. Omurilik zedelenmeleri çoğunlukla kalıcı sorunlara yol açtığından bu tür yanlış bilgiler tehlikelidir.",dogru="I ve II"),
q("karar","uzun şıklı","KG18","orta","Şeker hastası olan bir teyze, her gün insülin iğnesi olmaktadır. Yeğeni, internette \"Tarçınlı su şeker hastalığını bitirir, iğneye gerek kalmaz!\" yazan bir paylaşım gösterir.\n\n**Teyzenin yapması gereken en uygun davranış hangisidir?**",
 ["İğnesini sürdürüp paylaşımı hekimine sormalıdır.","İğnesini bırakıp bir hafta tarçınlı su denemelidir.","İğnesinin miktarını kendisi yarıya indirmelidir.","Paylaşımı doğru sayıp başka hastalara göndermelidir."],
 [None,"İnsülini bırakmak kan şekerini tehlikeli biçimde yükseltebilir; deneme bile zararlı olabilir.","İnsülin miktarını yalnız hekim belirler; kendi başına azaltmak kan şekeri dengesini bozar.","Doğrulanmamış sağlık bilgisini yaymak başka hastaların da zarar görmesine yol açabilir."],
 "İnsülin kan şekerinin düzenlenmesini sağlar; teyzenin hekimi bu tedaviyi gerekli görmüştür. Paylaşımda ne uzman ne kanıt vardır. Uygun olan, tedaviyi aksatmadan bilgiyi hekimle doğrulamaktır."),
q("karar","bağlam","KG9","orta","Evdeki kitaplıkta 1978 basımı bir sağlık ansiklopedisi bulan Doğa, burada \"Beyin sarsıntısı geçiren kişi bir hafta karanlık odada tutulmalıdır.\" cümlesini okuyor. Ansiklopediyi hekimler hazırlamıştır.\n\n**Doğa bu bilgiyi ödevine yazmadan önce ne yapmalıdır?**",
 ["Aynı konuda yeni tarihli, güvenilir bir kaynağa bakmalıdır.","Hekimler yazdığı için bilgiyi olduğu gibi kullanmalıdır.","Ansiklopedi eski olduğu için konuyu tümüyle değiştirmelidir.","Bilgiyi aynı ansiklopedinin başka bir cildinde aramalıdır."],
 [None,"Yazanların uzman olmasına bakar, tarihi gözden kaçırır; sağlık önerileri zamanla değişebilir.","Kaynağın eski olması konunun araştırılamayacağı anlamına gelmez; güncel kaynak bulmak yeterlidir.","Öteki ciltler de aynı yıl basılmıştır; bilginin güncel olup olmadığını göstermez."],
 "Kaynak uzmanlarca hazırlanmıştır ama çok eskidir. Tıp bilgileri yeni araştırmalarla değişebilir; bu yüzden bilginin güncelliği de denetlenir. Doğa, yeni tarihli bir hastane yayınına bakarak ya da hekime sorarak bilgiyi doğrulamalıdır."),
q("hata_bulma","bağlam","KG10","zor","Eylül, \"Mavi ışık beyni büyütür.\" bilgisini üç ayrı internet sitesinde görüp \"Üç kaynak aynı şeyi söylüyor, demek ki doğru.\" diyor. Öğretmeni sitelerin altındaki notları okutuyor. Üç sitede de \"Bu yazı IşıkSever adlı günlükten alınmıştır.\" yazmaktadır.\n\n**Öğretmen Eylül'e neyi göstermek istemiştir?**",
 ["Üç site de aynı yazıyı kopyaladığından gerçekte tek kaynağı vardır.","Bilgi üç sitede birden yer aldığından doğrulama tamamlanmıştır.","İnternet sitelerinin hiçbirindeki sağlık bilgisi doğru olamaz.","Bilginin doğru sayılması için en az on site bulunması gerekir."],
 [None,"Site sayısını kaynak sayısıyla karıştırır; siteler birbirinden bağımsız değildir.","Bütün siteleri aynı sayar; resmî sağlık kurumlarının siteleri güvenilir bilgi verebilir.","Aynı günlükten kopyalanan on site de bulunsa bilgi yine doğrulanmış olmaz."],
 "Doğrulama, birbirinden bağımsız ve güvenilir kaynaklarla yapılır. Üç site de aynı günlükten alıntı yaptığı için ortada tek ve uzman olmayan bir kaynak vardır. Eylül bilgiyi bir hekime ya da bilimsel bir kuruma dayanan ayrı kaynaklarda aramalıdır."),
q("arastirma_tasarimi","bağlam","KG9","zor","Mina'nın grubu bir haftada araştırma yapıp sonuçlarını iki sayfada anlatacaktır. \"Sinir sistemi sağlığı\" konusunu aratınca binlerce sayfa çıkıyor. Öğretmen, konuyu tek bir neden ve tek bir sonuç içeren, sınıfta veri toplanabilecek bir soruya dönüştürmelerini istiyor.\n\n**Grup hangi soruyu seçmelidir?**",
 ["Yatma saati, sınıfımızdaki öğrencilerin derse dikkatini nasıl etkiler?","Sinir sistemi sağlığı dünyada geçmişten bugüne nasıl değişmiştir?","Beslenme, uyku, spor ve stres bütün organlarımızı nasıl etkiler?","Uzun süre uzayda kalmak astronotların beynini nasıl etkiler?"],
 [None,"Çok geniş bir zaman ve yeri kapsar; bir haftada iki sayfada yanıtlanamaz, tek bir neden de içermez.","Dört neden ve pek çok sonuç birlikte sorulmuştur; istenen tek neden-tek sonuç koşulu sağlanmaz.","Tek neden ve tek sonuç içerir ama sınıfta astronotlardan veri toplanamaz."],
 "Koşullar tek neden, tek sonuç ve sınıfta veri toplayabilmektir. Yatma saati nedeni, derse dikkat ise sonucu oluşturur ve sınıf arkadaşlarından veri alınabilir. Astronot sorusu dar kapsamlı olsa da veriye ulaşılamadığı için uygun değildir."),
q("karsilastirma","bağlam","KG1","orta","Bir öğretmen, hormonların sağlığını araştıran dört öğrencinin bilgiyi nasıl kaydettiğini dinliyor. Kaydın öğrencinin kendi cümleleriyle yazılmasını ve kaynağın belirtilmesini istemiştir.\n\n**Öğretmenin iki isteğini de hangi öğrenci yerine getirmiştir?**",
 ["Hamza: Okuduğumu kısaca özetledim, altına kitabın adını yazdım.","Buğlem: Sayfadaki yazıyı aynen kopyaladım, altına adresini yazdım.","Meryem: Okuduğumu kendi sözlerimle yazdım, nereden aldığımı unuttum.","Ensar: Bir arkadaşımın notunu aldım, kimden aldığımı yazmadım."],
 [None,"Kaynağı belirtmiştir ama yazıyı kendi cümlelerine dönüştürmemiştir.","Kendi cümleleriyle yazmıştır; ancak kaynağı belirtmediği için bilgi sonradan denetlenemez.","Ne kendi cümlelerini kurmuş ne de notun kaynağını göstermiştir."],
 "İki ölçüt birlikte aranır: kendi cümleleri ve kaynak. Özet çıkarıp kitabın adını yazan öğrenci ikisini de sağlar. Kopyalamak bilgiyi anlamayı göstermez; kaynağın yazılmaması ise bilginin doğrulanmasını engeller."),
q("varsayim","bağlam","KG5","zor","Dört kişilik bir grupta Işıl kaynakları seçiyor, Tarık bilgileri buluyor, Nur bilgileri uzmana sorup kontrol ediyor, Oğuz ise posteri yazıyor. Poster gününden önce Nur hastalanıyor ve işi yapılamıyor. Tarık'ın bulduğu bilgilerden biri yanlıştır.\n\n**Gruptaki hiç kimse Nur'un görevini üstlenmezse en olası sonuç ne olur?**",
 ["Yanlış bilgi fark edilmeden postere yazılır.","Kaynak seçilmediği için hiç bilgi bulunamaz.","Bilgiler bulunur ama posteri yazan kimse kalmaz.","Yanlış bilgi, poster yazılınca kendiliğinden düzelir."],
 [None,"Kaynakları Işıl seçmektedir; onun görevi yapılmıştır.","Posteri yazma işi Oğuz'undur; Nur'un yokluğu bu görevi durdurmaz.","Yazıya geçirmek bilgiyi denetlemek değildir; yanlış, ancak doğrulama yapılırsa bulunur."],
 "Nur'un görevi bilgiyi doğrulamaktır. Bu adım atlanırsa Tarık'ın bulduğu yanlış bilgi denetlenmeden Oğuz'a geçer ve postere yazılır. Kaynak seçme, bilgi bulma ve kaydetme adımları ise başka kişilerce yapılmaktadır."),
q("neden_sonuc","bağlam","KG17","zor","Sınav haftasında Yusuf şöyle bir döngüye giriyor: Gündüz uykulu olduğu için akşam enerji içeceği içiyor. Enerji içeceği yüzünden gece geç uyuyor. Geç uyuduğu için ertesi gün yine uykulu oluyor ve dikkati azalıyor.\n\n**Döngüyü nedeninden kırmak için Yusuf'un önce yapması gereken hangisidir?**",
 ["Akşamları enerji içeceği içmeyi bırakmak","Enerji içeceğini gece yarısından sonra içmek","Uykulu olduğu günlerde iki kutu içmek","Sabahları ders dinlerken gözlerini dinlendirmek"],
 [None,"İçeceği daha geç almak uykuya dalmayı daha da geciktirir, döngüyü güçlendirir.","Daha çok kafein, dikkati kalıcı olarak düzeltmez; uykuyu daha çok bozar.","Yalnız sonucu hafifletmeye çalışır; uykunun gecikmesine yol açan neden sürer."],
 "Zincir şöyledir: enerji içeceği → geç uyku → ertesi gün uykulu olma → yeniden enerji içeceği. İçecekteki kafein uykuya dalmayı geciktirdiği için bu halka çıkarılırsa uyku düzelir, gündüz uykululuğu azalır ve içeceğe duyulan istek de kalkar."),
q("arastirma_tasarimi","bağlam","KG9","kolay","Beren, sinir hastalıkları uzmanıyla yalnız on dakika görüşebilecektir. Araştırdığı konu \"Baş çarpmasından sonra ne yapılmalı?\"dır ve uzmanın ayrıntılı bilgi vermesini istemektedir.\n\n**Beren'in soracağı en uygun soru hangisidir?**",
 ["Başını çarpan birinde hangi belirtileri görünce hastaneye gitmeliyiz?","Siz çocukken hiç başınızı bir yere çarpmış mıydınız?","Başını çarpan kişi hastaneye gitmelidir, değil mi?","Hastanenizde bugün kaç kişi muayene oldu?"],
 [None,"Uzmanın çocukluk anısını sorar; konuyla ilgili sağlık bilgisi kazandırmaz.","Yanıtı sorunun içinde verir; uzman yalnız \"evet\" ya da \"hayır\" der, ayrıntı öğrenilmez.","Muayene sayısı, baş çarpmasından sonra yapılacaklarla ilgili değildir."],
 "Süre kısıtlı olduğu için soru konuya doğrudan yönelmeli ve açıklama istemelidir. Hangi belirtilerde hastaneye gidileceğini sormak uzmanın ayrıntılı bilgi vermesini sağlar. Yanıtı içinde olan ya da kişisel sorular araştırmaya katkı sağlamaz."),
q("siniflandirma","bağlam","KG2","kolay","**Hangi alışkanlık hem sinir sisteminin hem de hormonların sağlığına katkı sağlar?**",
 ["Her gece düzenli ve yeterli uyumak","Yemeklerde tuz miktarını çok artırmak","Yorulunca enerji içeceği tüketmek","Sık sık hekime sormadan ilaç almak"],
 [None,"İyotlu tuz gereklidir ama aşırısı zararlıdır; \"çok tuz\" sağlığı korumaz.","Enerji içecekleri kafein ve şeker içerir; uykuyu ve kan şekerini olumsuz etkileyebilir.","Gereksiz ilaç kullanımı sinir sistemine ve hormon dengesine zarar verebilir."],
 "Yeterli uyku beynin dinlenmesini ve bilgileri düzenlemesini sağlar. Büyüme hormonu gibi bazı hormonların salgılanması da uykuyla ilişkilidir. Bu nedenle düzenli uyku iki sistemin sağlığını birlikte destekler.",baglam=False),
q("oncullu_cikarim","öncüllü","KG14","kolay","I. Alkol ve sigara kullanmak\nII. Düzenli yürüyüş yapmak\nIII. Uzun süre uykusuz kalmak\n\n**Bunlardan hangileri sinir sisteminin sağlığını olumsuz etkiler?**",
 ["Yalnız I","I ve II","I ve III","II ve III"],
 ["Uzun süreli uykusuzluğun dikkat ve hafızaya zararını gözden kaçırır.","Yürüyüşü yorucu olduğu için zararlı sayar; oysa hareket sinir sistemine yarar sağlar.",None,"Alkol ve sigaranın beyne zararını atlar, düzenli yürüyüşü ise zararlı sanır."],
 "Alkol ve sigaradaki maddeler beyin hücrelerine zarar verebilir (I). Uzun süre uykusuz kalmak dikkati, hafızayı ve tepki süresini bozar (III). Düzenli yürüyüş ise kan dolaşımını destekler ve stresi azaltır; olumlu bir alışkanlıktır.",dogru="I ve III",baglam=False),
q("olumsuz_kok","bağlam","KG8","orta","Bilişim kulübü, sağlık sitelerini değerlendirmek için bir kontrol listesi hazırlıyor. Listede yalnız bilginin güvenilirliğini gösteren maddeler yer alacaktır.\n\n**Bu listeye hangi maddenin yazılmasına gerek <u>yoktur</u>?**",
 ["Sayfa renkli ve hareketli resimlerle süslenmiş mi?","Yazıyı hazırlayanın adı ve mesleği belirtilmiş mi?","Bilginin hangi araştırmadan alındığı gösterilmiş mi?","Yazının ne zaman güncellendiği yazılmış mı?"],
 [None,"Yazarın kimliği ve uzmanlığı, bilginin kime dayandığını gösteren önemli bir ölçüttür.","Kaynak gösterilmesi, bilginin denetlenebilmesini sağladığı için listede olmalıdır.","Sağlık bilgileri değişebildiğinden güncelleme tarihi güvenilirlik için gereklidir."],
 "Güvenilirlik; yazanın uzmanlığı, kaynak gösterilmesi ve güncellikle değerlendirilir. Sayfanın renkli ve hareketli olması ilgiyi çekebilir ama bilginin doğru olduğunu göstermez. Yanlış bilgi de çok güzel tasarlanmış bir sayfada yer alabilir."),
q("gorus_degerlendirme","uzun şıklı","KG18","orta","Basketbol oynayan Utku'nun boyu yaşıtlarının ortalamasına yakındır. Bir arkadaşı ona, internetten satılan ve \"boy uzatan hormon\" denilen bir iğneyi öneriyor.\n\n**Bu öneriyle ilgili en doğru değerlendirme hangisidir?**",
 ["Hormon tedavisi ancak hekim gerekli görürse uygulanır; iğne kullanılmamalıdır.","Hormonlar vücutta zaten bulunduğu için iğnenin hiçbir zararı olmaz.","İğne sporculara satıldığı için basketbol oynayanlar güvenle kullanabilir.","Boyu ortalamaya yakın olanlarda iğne zararsızdır; kısa olanlarda tehlikelidir."],
 [None,"Hormonlar çok az miktarda bile etkilidir; dışarıdan gereksiz almak dengeyi bozabilir.","Satılan kişi grubu güvenliği göstermez; satış amacı taşıyan bilgi doğrulanmalıdır.","Gereksiz hormon herkes için tehlikelidir; boyu ortalamaya yakın olan Utku'nun ihtiyacı da görünmemektedir."],
 "Hormonlar vücutta çok küçük miktarlarda görev yapar ve belirli bir denge içindedir. Dışarıdan gereksiz alınan büyüme hormonu bu dengeyi bozup sağlık sorunlarına yol açabilir. Böyle bir tedaviye yalnız hekim, gerekli incelemelerden sonra karar verir."),
q("genelleme","bağlam","KG14","orta","Bilişim öğretmeni şu bilgileri veriyor: \"Adresinin sonu gov.tr olan siteler kamu kurumlarına, edu.tr olanlar eğitim kurumlarına aittir. Sonu .com ya da .net olan bir adresi ise herkes satın alabilir. Adresin ortasındaki sözcüklere aldanmayın, sonuna bakın.\"\n\n**Bir kamu sağlık kurumuna ait olduğu anlaşılan adres hangisidir?**",
 ["ilsaglikmudurlugu.gov.tr","beyinsagligi-gov.com","gercekdoktorlar.com","hormon-edu-tr.net"],
 [None,"Ortadaki \"gov\" sözcüğüne bakar; adresin sonu .com olduğu için herkes satın almış olabilir.","Adında \"doktorlar\" geçmesini yeterli sayar; adresin sonu .com'dur.","\"edu\" ve \"tr\" sözcükleri adresin sonunda değil ortasındadır; adres .net ile bitmektedir."],
 "Öğretmenin verdiği kurala göre adresin sonuna bakılır. Yalnız ilsaglikmudurlugu.gov.tr adresi gov.tr ile bitmektedir. Adresin ortasına \"gov\", \"edu\" ya da \"doktor\" sözcüğünü yazmak siteyi resmî yapmaz."),
q("siniflandirma","bağlam","KG7","orta","Azra, sinir sistemi sağlığı projesinde pazartesi günü okul doktoruyla görüşmeye karar veriyor. Salı günü doktordan \"Sırt üstü düşen kişinin omurgası zedelenmiş olabilir, kişi yerinden oynatılmamalıdır.\" bilgisini alıyor. Çarşamba günü bu bilgiyi ilk yardım kitabıyla karşılaştırıyor. Perşembe günü bilgiyi rapora yazıyor.\n\n**Azra hangi gün bilgi doğrulama işini yapmıştır?**",
 ["Pazartesi","Salı","Çarşamba","Perşembe"],
 ["Pazartesi yalnız kullanacağı aracı, yani uzman görüşmesini belirlemiştir.","Uzmandan bilgi almayı doğrulama sayar; salı günü bilgi ilk kez bulunmuştur.",None,"Perşembe günü bilgi denetlenmemiş, yalnız rapora kaydedilmiştir."],
 "Pazartesi araç belirlenmiş, salı bilgi bulunmuştur. Çarşamba günü aynı bilgi ikinci bir güvenilir kaynakla, ilk yardım kitabıyla karşılaştırılmıştır; bu doğrulamadır. Perşembe günü ise doğrulanan bilgi kaydedilmiştir.",dogru="Çarşamba"),
q("karar","bağlam","KG15","zor","Aile sağlığı merkezinde üç kısa seminer vardır: 1. Şekerli besinler ve pankreas, 2. İyot ve tiroit bezi, 3. Kazalarda beyni koruma. Üç aile şunları anlatıyor:\nAkgül ailesi: \"Çocuğumuz her gün iki şişe gazoz içiyor, hiç hareket etmiyor.\"\nBozkurt ailesi: \"Oğlumuz motosikletle kasksız geziyor.\"\nCoşkun ailesi: \"Evde hep iyotsuz kaya tuzu kullanıyoruz.\"\n\n**Aileler sırasıyla hangi seminerlere yönlendirilmelidir?**",
 ["1 - 3 - 2","1 - 2 - 3","2 - 3 - 1","3 - 1 - 2"],
 [None,"Bozkurt ve Coşkun ailelerinin durumlarını karıştırır; kasksız gezmek kaza, iyotsuz tuz tiroit konusudur.","Gazozu tiroit beziyle, kaya tuzunu pankreasla ilişkilendirir.","Gazozu kaza seminerine, kasksız gezmeyi ise şekerli besinler seminerine gönderir."],
 "Çok gazoz içmek ve hareketsizlik kan şekerini düzenleyen pankreası zorlar: 1. seminer. Kasksız motosiklete binmek beyin yaralanması tehlikesi taşır: 3. seminer. İyotsuz tuz kullanımı iyot eksikliğine ve guatra yol açabilir: 2. seminer."),
q("hipotez_sinama","bağlam","KG10","orta","Mahallede yaygın bir inanışa göre sara (epilepsi) nöbeti geçiren kişiye soğan koklatılırsa nöbet hemen durur. İlk yardım eğitmeni ise nöbetlerin çoğunun birkaç dakikada kendiliğinden bittiğini söylüyor.\n\n**\"Soğan koklattık, nöbet durdu, demek ki işe yarıyor.\" diyen birine verilecek en uygun yanıt hangisidir?**",
 ["Soğan olmasa da nöbet bitebilirdi; bilgiyi ilk yardım eğitmenine sormalıyız.","Nöbet durduğuna göre soğanın etkisi kesindir; başka kaynağa gerek yoktur.","Soğan her nöbette denenmeli; işe yaramazsa sarımsak koklatılmalıdır.","Bu inanış çok kişi tarafından bilindiği için doğrulanmış sayılır."],
 [None,"Art arda olan iki olaydan ilkini neden sayar; nöbet kendiliğinden de bitmiş olabilir.","Doğrulanmamış bir uygulamayı hastada denemek zaman kaybettirir ve zarar verebilir.","Bir bilginin çok kişi tarafından tekrarlanması onu kanıtlamaz."],
 "Nöbetlerin çoğu birkaç dakikada kendiliğinden biter; bu yüzden soğandan sonra durması, soğan sayesinde durduğunu göstermez. Nöbet sırasında kişinin çarpabileceği eşyalar uzaklaştırılır ve sağlık ekibi aranır. Sağlıkla ilgili inanışlar uzmanla doğrulanmalıdır."),
q("arastirma_tasarimi","bağlam","KG11","zor","Bir öğrenci, \"Derste kısa yürüyüş molası vermek dikkati artırır.\" hipotezini sınayacaktır. 6-A ve 6-B sınıflarının dikkat puanları başlangıçta birbirine yakındır.\n\n**Hipotezi sınamak için en uygun plan hangisidir?**",
 ["6-A'ya mola verip 6-B'ye vermemek; ikisine de aynı saatte aynı testi uygulamak","6-A'ya mola verip 6-B'ye vermemek; 6-A'ya kolay, 6-B'ye zor test uygulamak","İki sınıfa da aynı süre mola vermek; ikisine de aynı saatte aynı testi uygulamak","6-A'ya mola verip sabah, 6-B'ye mola vermeyip akşam aynı testi uygulamak"],
 [None,"Molayla birlikte testin zorluğu da değişir; puan farkının nereden geldiği anlaşılamaz.","İki sınıf da mola yaptığı için molanın etkisini gösterecek bir karşılaştırma kalmaz.","Molayla birlikte günün saati de farklıdır; öğrenciler akşam daha yorgun olabilir."],
 "Etkisi araştırılan tek değişken yürüyüş molasıdır; bu yüzden sınıflardan yalnız biri mola yapmalıdır. Testin içeriği ve uygulama saati aynı tutulursa puan farkı molayla açıklanabilir. Test ya da saat de değişirse farkın nedeni belirsizleşir."),
]
# ---- OYSS
O+=[
o("veri_yorumlama","KG3","orta","Okul doktoru, bir öğrenciden beş gün boyunca yatmadan önceki ekran süresini ve uyku süresini yazmasını istemiş, her sabah da ona kısa bir dikkat testi uygulamıştır.",[
 ("Ekran süresi ile uyku süresi arasındaki ilişkiyi tablodaki iki günün verisini kullanarak yazınız.","Ekran süresi arttıkça uyku süresi kısalmıştır. Örneğin pazartesi 0,5 saat ekran ve 9,5 saat uyku, cuma 3,5 saat ekran ve 6 saat uyku vardır.",2,"İlişkinin yönünü doğru yazıp iki günün verisini göstermeyen cevap 1 puan."),
 ("Öğrencinin dikkat testinden en düşük puanı aldığı günü belirleyiniz ve bunun olası nedenini açıklayınız.","Cuma günü 4 puan almıştır. O gece en az (6 saat) uyumuştur; yetersiz uyku sinir sisteminin çalışmasını yavaşlatıp dikkati azaltmış olabilir.",2,"Cuma gününü bulup uyku süresiyle ilişkilendirmeyen cevap 1 puan."),
 ("Kaydın daha güvenilir olması için yapılabilecek iki değişiklik öneriniz.","Örnek: Kaydı beş gün yerine bir ay tutmak; başka öğrencilerden de veri toplamak; testi her gün aynı saatte yapmak; kafein gibi etkenleri de yazmak.",2,"Uygulanabilir tek değişiklik öneren cevap 1 puan; \"daha dikkatli yazmak\" gibi belirsiz önerilere puan verilmez.")],
 "P51","Öğrenci ekran, uyku ve dikkat değerlerini yalnız tablodan alır."),
o("hata_bulma","KG8","kolay","Ertesi gün sınavı olan bir öğrencinin gece yarısından sonraki odası görselde gösterilmiştir. Öğrenci kaykay kullanmayı da sevmektedir.",[
 ("Görselde sinir sistemi ya da hormonların sağlığını olumsuz etkileyebilecek üç durumu belirleyiniz.","Geç saatte uyanık olması; kafeinli/şekerli içecekler ve şekerleme tüketmesi; telefonun yanında açık durması; kaskını hiç kullanmaması. (Üç durum yeterlidir.)",3,"Görselden doğru belirlenen her durum 1 puandır; odanın dağınık olması gibi sağlıkla ilgisi kurulmayan ayrıntılara puan verilmez."),
 ("Belirlediğiniz durumlardan birinin hangi sistemi nasıl etkilediğini açıklayınız.","Örnek: Şekerli içecekler kan şekerini hızla yükseltir ve insülin salgılayan pankreası zorlar; hormonal sistemi etkiler. Ya da: Uykusuzluk beynin dinlenmesini engeller, dikkat azalır.",2,"Etkilenen sistemi doğru yazıp nasıl etkilendiğini açıklamayan cevap 1 puan."),
 ("Bu öğrenciye sınav gecesi için uygulanabilir iki öneri yazınız.","Örnek: Telefonu başka odaya bırakıp erken uyumak; akşam kafeinli içecek yerine su içmek; tekrarı gündüze almak.",2,"Tek uygulanabilir öneri yazan cevap 1 puan.")],
 "P52","Öğrenci odadaki riskleri yalnız görselden belirler."),
o("arastirma_tasarimi","KG17","zor","Bir videoda \"İnsan beyninin yalnız yüzde onunu kullanır.\" denilmektedir. Bir öğrenci bu cümlenin doğru olup olmadığını araştırıp sonucu sınıf gazetesinde yayımlayacaktır.",[
 ("Öğrencinin kullanabileceği iki güvenilir bilgi kaynağını yazınız ve seçme nedeninizi belirtiniz.","Örnek: Sinir hastalıkları uzmanı; çünkü beyin konusunda eğitim almıştır. Üniversite hastanesinin sitesi; çünkü bilgiler uzmanlarca hazırlanır ve kaynak gösterilir.",2,"İki kaynağı yazıp seçme nedenini belirtmeyen ya da tek kaynağı nedeniyle yazan cevap 1 puan."),
 ("Öğrencinin cümleyi doğrulamak için izleyeceği adımları sırasıyla yazınız.","1) Kullanacağı araçları belirler. 2) Kaynaklardan beynin çalışmasıyla ilgili bilgi bulur. 3) Bilgileri birbiriyle karşılaştırır, uzmana sorar. 4) Doğrulanan bilgiyi kaynağıyla birlikte kaydeder.",4,"Araç belirleme, bilgi bulma, doğrulama ve kaydetme adımlarının her biri 1 puandır; kaydetmeyi doğrulamadan önceye yazan cevapta doğrulama puanı verilmez."),
 ("İki kaynak farklı bilgi verirse öğrencinin ne yapması gerektiğini açıklayınız.","Kaynakların yazarını, tarihini ve kanıtlarını karşılaştırmalı, üçüncü bir güvenilir kaynağa ya da uzmana başvurmalı; doğrulanana kadar bilgiyi yayımlamamalıdır.",2,"\"Uzmana sorar\" deyip kaynakları karşılaştırmaktan ya da yayımı bekletmekten söz etmeyen cevap 1 puan.")]),
o("grafik_yorumlama","KG5","orta","Bir okulda bisikletle gelen öğrencilerin kask takma alışkanlığı beş ay boyunca izlenmiş, bu ayların üçünde her hafta sınıflarda hatırlatma yapılmıştır.",[
 ("Kask takan öğrenci sayısının eylülden aralığa kadar kaç kişi arttığını hesaplayınız.","61 − 18 = 43 öğrenci.",1,"Bu alt soruda kısmi puan yoktur; ocak ayını kullanıp 38 − 18 = 20 bulan cevaba puan verilmez."),
 ("Ocak ayındaki değişimi, yapılan hatırlatmayla ilişkilendirerek açıklayınız.","Ocakta hatırlatma yapılmamış, kask takanlar 61'den 38'e düşmüştür. Hatırlatma bitince öğrencilerin bir bölümü alışkanlığı sürdürmemiştir.",2,"Sayının düştüğünü yazıp hatırlatmanın bitmesiyle ilişkilendirmeyen cevap 1 puan."),
 ("Kask kullanımının kalıcı olması için okulda uygulanabilecek bir çalışma tasarlayınız ve çalışmanın başarısını nasıl ölçeceğinizi yazınız.","Örnek: Bisiklet parkının yanına kask dolabı konur, her ay sınıf temsilcileri kask denetimi yapar. Şubat-mayıs arasında kask takanlar her ay sayılır; sayı ocaktaki 38'in üstüne çıkıp orada kalırsa çalışma başarılıdır.",4,"Uygulanabilir çalışma 2 puan, ölçme yolu 1 puan, sonucun önceki verilerle karşılaştırılması 1 puandır.")],
 "P54","Öğrenci aylara göre sayıları ve hatırlatma dönemini yalnız grafikten okur."),
o("karsilastirma","KG18","orta","Dedesine şeker hastalığı tanısı konan bir öğrenci, internette aynı konuda iki farklı kaynak bulmuştur.",[
 ("Daha güvenilir olan kaynağı belirleyiniz ve kaynaktan iki kanıt gösteriniz.","2. kaynak; yazan kişi hormon hastalıkları hekimidir ve tarihi (Mart 2026) bellidir. Ürün satmaması da kanıt olarak kabul edilir.",3,"2. kaynağı seçip tek kanıt gösteren cevap 2 puan; kanıt göstermeden 2. kaynağı seçen cevap 1 puan."),
 ("1. kaynaktaki hangi cümlenin dede için tehlikeli olabileceğini nedeniyle açıklayınız.","\"Bu tozu içen hasta ilacını bırakabilir!\" cümlesi. İlacı hekime danışmadan bırakmak kan şekerinin tehlikeli biçimde yükselmesine yol açabilir.",2,"Cümleyi doğru bulup bırakılan ilacın kan şekerine etkisinden söz etmeyen cevap 1 puan."),
 ("Öğrencinin bu araştırmadan defterine kaydedebileceği doğru bir bilgiyi kendi cümlenizle yazınız.","Örnek: Şeker hastalığında kalıtım, beslenme ve hareketsizlik etkili olabilir. / İlaçlar yalnız hekim önerisiyle değiştirilir.",1,"Bu alt soruda kısmi puan yoktur; 1. kaynaktaki yanlış bilgiyi yazan cevaba puan verilmez.")],
 "P55","Öğrenci iki kaynağın içeriğini ve yazarını yalnız görselden okur."),
o("deney_tasarimi","KG11","zor","Kafatası içinde beynin çevresini saran bir sıvı bulunur. Bir öğrenci grubu, bu sıvının beyni sarsıntıdan koruyup korumadığını jöleden yapılmış beyin modelleriyle araştıracaktır.",[
 ("Bu araştırma için sınanabilir bir hipotez yazınız.","Örnek: Çevresi suyla dolu olan jöle, kap sallandığında susuz kaptaki jöleden daha az parçalanır.",2,"Su ile korunma arasındaki ilişkiden söz edip ölçülecek sonucu (parçalanma) belirtmeyen cevap 1 puan."),
 ("Görseldeki düzenekte değiştirilen, ölçülen ve sabit tutulan değişkenleri yazınız.","Değiştirilen: kapta su bulunması. Ölçülen: jölenin parçalanma miktarı. Sabit tutulan: kabın büyüklüğü, jölenin büyüklüğü, sallama süresi ve şiddeti.",3,"Doğru yazılan her değişken türü 1 puandır; sabit tutulanlara \"su\" yazan cevaba bu bölümün puanı verilmez."),
 ("Deney sonucunun, başa alınan darbelere karşı neden yine de kask takılması gerektiğiyle ilişkisini açıklayınız.","Sıvı sarsıntının etkisini azaltır ama güçlü darbelerde tek başına yeterli olmaz; kask darbenin bir bölümünü dışarıda azaltarak beyni ek olarak korur.",2,"Yalnız \"kask korur\" deyip sıvının korumasının sınırlı olduğunu belirtmeyen cevap 1 puan.")],
 "P56","Öğrenci iki kap arasındaki farkı ve ortak özellikleri yalnız görselden belirler."),
o("arastirma_tasarimi","KG9","orta","Sınıfa bu hafta bir hormon hastalıkları hekimi gelecektir. Öğrenciler, \"Hormonlarımızın sağlığını korumak için neler yapmalıyız?\" konusunda röportaj hazırlayacaktır. Görüşme süresi 20 dakikadır.",[
 ("Hekime sorulacak, konuyla ilgili ve ayrıntılı yanıt gerektiren üç soru yazınız.","Örnek: Tiroit bezimizin sağlığı için nasıl beslenmeliyiz? Çok şekerli içecekler pankreasımızı nasıl etkiler? Hangi belirtilerde hekime başvurmalıyız?",3,"Konuyla ilgili ve açıklama isteyen her soru 1 puandır; \"evet\" ya da \"hayır\" ile yanıtlanan sorulara puan verilmez."),
 ("Hekimin yanıtlarını kaydetmek için kullanılacak bir yöntemi, yararını belirterek açıklayınız.","Örnek: İzin alınarak ses kaydı yapılır; böylece sözler eksiksiz kalır ve sonradan yeniden dinlenebilir. Not tutma, soru-yanıt tablosu da kabul edilir.",2,"Uygun yöntemi yazıp yararını belirtmeyen cevap 1 puan.")]),
o("hata_bulma","KG4","zor","Kafeinin etkilerini araştıran bir öğrencinin raporu verilmiştir. Öğretmen, raporu bilgi toplama sürecinin kurallarına göre inceleyecektir.",[
 ("Raporda bilgi toplama süreciyle ilgili iki hatayı bulunuz.","Kaynaklar açıkça yazılmamıştır (hangi site, video, kitap belli değil). Doğrulama, videonun izlenme sayısına bakılarak yapılmıştır.",2,"Hatalardan yalnız birini bulan cevap 1 puan; yazım ve süsleme kusurlarına puan verilmez."),
 ("Bulduğunuz her hatanın nasıl düzeltileceğini yazınız.","Kaynakların adı, yazarı ve tarihi yazılmalıdır. Videodaki bilgi hekime sorulmalı ya da resmî sağlık kurumlarının yazılarıyla karşılaştırılmalıdır.",2,"Hatalardan yalnız birinin düzeltmesini yazan cevap 1 puan."),
 ("Raporun sonuç cümlesini yalnız güvenilebilecek bilgiyi bırakarak yeniden yazınız ve çıkarılan bölümün nedenini belirtiniz.","\"Akşam alınan kafein uykuya dalmayı zorlaştırabilir.\" Zekâyı artırdığı bölümü çıkarılır; çünkü yalnız bir videoda geçmekte ve doğrulanmamış durumdadır.",3,"Sonuç cümlesini doğru düzeltip çıkarma nedenini yazmayan cevap 2 puan; nedeni belirtip cümleyi yeniden yazmayan cevap 1 puan.")],
 "P58","Öğrenci rapordaki hataları yalnız verilen metinden bulur."),
o("karar","KG18","kolay","Pazarda kurulan bir tezgâhta, kan şekerini \"tamamen düzelttiği\" söylenen şişeler satılmaktadır. Şeker hastası bir dede ile torunu tezgâhın önündedir.",[
 ("Dedenin yaptığı tehlikeli davranışı ve bunun yol açabileceği sonucu yazınız.","Hekimin verdiği ilacı çöpe atmaktadır. İlacını almazsa kan şekeri düzensizleşir, sağlığı ciddi biçimde bozulabilir.",2,"Davranışı doğru yazıp sonucunu belirtmeyen cevap 1 puan; yalnız \"şişeyi alması\" diyen cevap da 1 puan alır."),
 ("Torunun işaret ettiği yerin neden daha doğru bir bilgi kaynağı olduğunu açıklayınız.","Sağlık merkezini göstermektedir; orada konunun uzmanı olan hekim ve hemşireler vardır, satıcı gibi ürün satma amacı taşımazlar.",2,"Yalnız sağlık merkezini yazıp uzmanlık ya da satış amacı farkından söz etmeyen cevap 1 puan."),
 ("Torunun dedesini ikna etmek için söyleyebileceği iki cümle yazınız.","Örnek: \"Dede, bu ilacı sana doktorun kan sonuçlarına bakarak verdi. Gel, bu şişedekini önce doktora soralım.\"",2,"İçinde hekime danışma önerisi ya da ilacı bırakmanın zararı bulunan tek cümle yazan cevap 1 puan.")],
 "P59","Öğrenci dedenin ve torunun davranışlarını yalnız görselden görür."),
o("model_tasarimi","KG8","orta","On iki yaşındaki bir öğrenci, okul gününün 24 saatini nasıl geçirdiğini daire grafiğiyle göstermiştir. Hekim ona günde en az 9 saat uyku, en az 1 saat hareket ve ders dışında en çok 2 saat ekran önermiştir.",[
 ("Öğrencinin gününün hekimin hangi önerilerine uymadığını, grafikteki süreleri kullanarak yazınız.","Üç öneriye de uymamaktadır: uyku 7 saat (en az 9 olmalı), hareket 0,5 saat (en az 1 olmalı), ekran 5 saat (en çok 2 olmalı).",3,"Süresiyle birlikte doğru yazılan her öneri 1 puandır; süre belirtmeden yalnız adını yazan cevap toplam 1 puan alır."),
 ("Önerilerin tümüne uyan yeni bir 24 saatlik plan hazırlayınız.","Örnek: Uyku 9, okul 7, ödev 1,5, hareket 1, ekran 2, yemek-yol-dinlenme 3,5 saat; toplam 24 saat.",3,"Üç öneriye uyup toplamı 24 saat etmeyen plan 2 puan; önerilerden yalnız ikisine uyan plan 1 puan; okul süresini azaltan planda 1 puan düşülür.")],
 "P60","Öğrenci etkinliklerin sürelerini yalnız daire grafiğinden okur."),
o("gorus_degerlendirme","KG10","zor","Cemre ile Taylan, spor salonunda satılan büyüme hormonu iğnesi hakkında konuşmaktadır.",[
 ("Cemre'nin \"doğal madde, zararı olmaz\" düşüncesini bir karşı örnekle değerlendiriniz.","Doğru değildir. Vücutta doğal olarak bulunan bir maddenin fazlası da zararlı olabilir; örneğin tiroit hormonu gereğinden çok olduğunda çarpıntı ve kilo kaybı görülebilir. Fazla insülinin kan şekerini tehlikeli biçimde düşürmesi de kabul edilir.",3,"Düşüncenin yanlış olduğunu hormon dengesiyle açıklayıp örnek vermeyen cevap 2 puan; yalnız \"yanlıştır\" diyen cevap 0 puan."),
 ("Taylan'ın görüşünü destekleyen iki gerekçe yazınız.","Hormonlar çok az miktarda bile etkilidir. Hormon eksikliği olup olmadığını ve doğru miktarı ancak hekim testlerle belirleyebilir.",2,"Gerekçelerden yalnız birini yazan cevap 1 puan."),
 ("Boyunun kısa olmasından kaygılanan Cemre'nin yapması gerekenleri iki adımda yazınız.","1) Ailesiyle konuşup hekime başvurur, büyümesi incelenir. 2) Hekimin önerisine uyar; yeterli uyur, dengeli beslenir ve hareket eder.",2,"Yalnız hekime başvurmayı ya da yalnız sağlıklı yaşam önerisini yazan cevap 1 puan.")],
 "P61","Öğrenci iki görüşü yalnız balonlardan okur."),
o("siniflandirma","KG15","orta","Bir grup, \"Beyin sarsıntısı geçiren birine nasıl yardım edilir?\" sorusunu araştırmaktadır. Bulduğu dört kaynağın özellikleri tabloya yazılmıştır.",[
 ("Araştırma sorusuna yanıt vermeyen kaynağı belirleyiniz ve nedenini yazınız.","M videosu; yalnız kask modellerini ve fiyatlarını anlatmaktadır, satış amacı taşır.",2,"M videosunu seçip konusunun soruyla ilgisiz olduğunu belirtmeyen cevap 1 puan."),
 ("K kitabının tek başına neden yeterli sayılamayacağını açıklayınız.","Uzman tarafından yazılmıştır ama 1987 tarihlidir; tıp bilgileri o zamandan beri değişmiş olabilir. Güncel kaynakla karşılaştırılmalıdır.",2,"Kitabın eski olduğunu yazıp bilgilerin değişebileceğini belirtmeyen cevap 1 puan."),
 ("Bilgiyi doğrulamak için birlikte kullanılabilecek iki kaynağı seçiniz ve seçiminizi iki ölçütle gerekçelendiriniz.","L sayfası ve N röportajı; ikisi de uzman ya da resmî kurum tarafından hazırlanmıştır ve günceldir (2026, 2025).",3,"L ve N'yi seçip tek ölçüt kullanan cevap 2 puan; ölçüt belirtmeden L ve N'yi seçen cevap 1 puan.")],
 "P62","Öğrenci kaynakların hazırlayanını, tarihini ve içeriğini yalnız tablodan alır."),
o("hata_bulma","KG2","kolay","Dört öğrenci, sinir sistemi sağlığı konusunda okula gelen bir hekimle röportaj yapmaktadır.",[
 ("Bilgi toplamaya uygun davranan iki öğrenciyi ve davranışlarını yazınız.","1. öğrenci hazırladığı soru listesiyle hekime bakmaktadır; 2. öğrenci anlatılanları not almaktadır.",2,"İki öğrenciyi yazıp davranışlarını belirtmeyen ya da yalnız bir öğrenciyi davranışıyla yazan cevap 1 puan."),
 ("3. ve 4. öğrencilerin davranışlarının toplanan bilgiyi nasıl etkileyebileceğini açıklayınız.","3. öğrenci oyun oynadığı için söylenenleri kaçırır. 4. öğrenci yüksek sesle konuştuğu için ötekilerin duymasını ve hekimin anlatmasını zorlaştırır; bilgi eksik kalır.",2,"Davranışlardan yalnız birinin etkisini açıklayan cevap 1 puan."),
 ("Masadaki aracın durumuna bakarak kaydın eksiksiz olması için yapılması gerekeni yazınız.","Hekimden izin alınıp kapalı duran ses kayıt cihazı fişe takılmalı ve çalıştırılmalıdır.",1,"Bu alt soruda kısmi puan yoktur; ses kayıt cihazından söz etmeyen cevaba puan verilmez.")],
 "P63","Öğrenci dört öğrencinin davranışını ve cihazın durumunu yalnız görselden görür."),
o("genelleme","KG14","orta","Bir öğretmen sınıfa üç bilgi vermiştir: Uzun süre yüksek sesle müzik dinlemek işitme sinirine zarar verebilir. Çok şekerli beslenmek pankreası zorlar. Başa alınan darbeler beyni zedeleyebilir. Öğrenciler bu bilgilerle okulda bir \"sağlık haftası\" düzenleyecektir.",[
 ("Öğretmenin verdiği üç bilgiyi, etkilenen sisteme göre sınıflandırınız.","Sinir sistemi: işitme sinirinin zarar görmesi, beynin zedelenmesi. Hormonal sistem: pankreasın zorlanması.",3,"Doğru sisteme yerleştirilen her bilgi 1 puandır."),
 ("Üç bilgiden yararlanarak bu sistemlerin sağlığıyla ilgili tek cümlelik bir genelleme yazınız.","Örnek: Günlük alışkanlıklarımız sinir ve hormonal sistemlerimizin sağlığını etkiler; zararlı alışkanlıklardan kaçınarak onları koruyabiliriz.",2,"Yalnız bir sistemi ya da yalnız tek alışkanlığı anlatan cümle 1 puan."),
 ("Sağlık haftası için bu bilgilerden birini uygulamalı olarak anlatan bir etkinlik tasarlayınız.","Örnek: \"Şekeri gör\" masası: Öğrenciler içecek etiketlerinden şeker miktarını okuyup o kadar küp şekeri bardağın yanına dizer ve en az şekerli içeceği seçer.",3,"Bilgiyle ilişkili ve öğrencinin yaptığı bir iş içeren etkinlik 3 puan; öğrencinin yalnız dinlediği bir etkinlik 2 puan; yalnız etkinlik adı 1 puan.")]),
o("deney_yorumlama","KG3","zor","Bir araştırmada yaşları aynı olan iki gruba 20 sözcük ezberletilmiştir. İki grubun uyku süresi bir hafta boyunca farklı tutulmuş, haftanın sonunda aynı sözcükler yeniden sorulmuştur.",[
 ("İki grubun akılda tuttuğu sözcük sayısındaki değişimleri hesaplayınız.","1. grup 12'den 9'a inmiş, 3 sözcük azalmıştır. 2. grup 12'den 14'e çıkmış, 2 sözcük artmıştır.",2,"Gruplardan yalnız birinin değişimini doğru hesaplayan cevap 1 puan."),
 ("Araştırmanın başında iki grubun eşit sayıda sözcük bilmesinin neden önemli olduğunu açıklayınız.","Başlangıç eşit olduğu için sonradan ortaya çıkan fark uyku süresiyle ilişkilendirilebilir. Eşit olmasaydı farkın hafıza gücünden kaynaklandığı da düşünülebilirdi.",2,"\"Adil olsun diye\" deyip farkın nedenini uyku süresine bağlamayan cevap 1 puan."),
 ("Araştırmanın sonucunu ve bu sonuca dayanan bir sağlık önerisini yazınız.","Sonuç: Her gece 10 saat uyuyan grup, 6 saat uyuyan gruptan daha çok sözcük hatırlamıştır; yeterli uyku hafızayı destekler. Öneri: Öğrenciler sınav haftasında da düzenli ve yeterli uyumalıdır.",3,"Sonucu grafikteki gruplarla yazıp öneri eklemeyen cevap 2 puan; yalnız öneri yazan cevap 1 puan.")],
 "P65","Öğrenci grupların başlangıç ve sonuç değerlerini yalnız grafikten okur."),
]
T.insert(5,T.pop(3))  # art arda üç aynı cevap harfi olmasın diye
