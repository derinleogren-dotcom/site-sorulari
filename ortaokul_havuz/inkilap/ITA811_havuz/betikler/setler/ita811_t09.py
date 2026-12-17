import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
KL = "ITA811/T09"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = []
S = []

# 1 K3 Balkan devletleri haritası · orta
h = I.Harita((18.0, 36.5, 30.5, 46.5), 1600).kara()
for (lo, la), r in (((23.73, 37.98), "1"), ((20.46, 44.79), "2"), ((26.10, 44.43), "3"), ((23.32, 42.70), "4"), ((19.82, 41.33), "5")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=62, fs=56))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada Balkanlardaki bazı devletlerin bugünkü başkentleri numaralarla gösterilmiştir. 1878 Berlin Antlaşması ile Balkanlarda bazı devletler bağımsızlıklarını kazanmıştır.\n\n"
 "<b>Berlin Antlaşması ile bağımsız olan devletlerden ikisinin başkenti haritada hangi numaralarla gösterilmiştir?</b>",
 ["2 ve 3", "1 ve 4", "4 ve 5", "1 ve 5"],
 "A", "Berlin Antlaşması ile Sırbistan (Belgrad 2), Romanya (Bükreş 3) ve Karadağ bağımsız olmuştur; Yunanistan 1830, Bulgaristan 1908, Arnavutluk 1912'de bağımsızdır.", "Belgrad = 2, Bükreş = 3.", "Cevap 2 ve 3.",
 {"B": "Yunanistan 1830, Bulgaristan 1908'de bağımsız olmuştur.", "C": "Bulgaristan 1908, Arnavutluk 1912'de bağımsız olmuştur.", "D": "Yunanistan 1830, Arnavutluk 1912'de bağımsız olmuştur."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Balkanlar kara haritası; beş numaralı halka.", "Claude (vektorkit harita)")))

# 2 K2 II. Meşrutiyet basın · orta
S.append(Q(2, "bağlam", "orta", "metin",
 "1908'de II. Meşrutiyet ilan edilince sansür büyük ölçüde kalktı. Kısa sürede yüzlerce yeni gazete ve dergi yayımlanmaya başladı, farklı görüşleri savunan siyasi partiler ve cemiyetler kuruldu.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
 ["Düşünce ve ifade özgürlüğünün genişlemesi siyasi hayatı canlandırmıştır.", "II. Meşrutiyet ile padişahlık kaldırılmıştır.",
  "Osmanlı Devleti'nde ilk kez gazete yayımlanmıştır.", "Siyasi partilerin kurulması yasaklanmıştır."],
 "A", "Sansürün kalkması yayınların ve partilerin artmasını sağlamıştır.", "Sansür kalktı → yayın ve parti artışı.", "Cevap: ifade özgürlüğü siyasi hayatı canlandırdı.",
 {"B": "Saltanat 1922'de kaldırılmıştır.", "C": "Gazeteler daha önce de vardı.", "D": "Metnin tersidir."},
 beceri="çıkarım", mantik="K2", baglam=True))

# 3 K7 olay kartları ekonomi · orta
b, hh = G.olay_kartlari(["Düyun-ı Umumiye İdaresi kuruldu.", "Balta Limanı Ticaret Antlaşması imzalandı.", "Osmanlı Devleti ilk kez dış borç aldı.",
                         "Osmanlı Devleti borçlarını ödeyemeyeceğini açıkladı.", "Kapitülasyonlar Lozan'da tamamen kaldırıldı."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Osmanlı Devleti'nin ekonomisiyle ilgili bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - III - IV - I - V", "III - II - IV - I - V", "II - III - I - IV - V", "II - IV - III - I - V"],
 "A", "Balta Limanı 1838, ilk dış borç 1854, moratoryum 1875, Düyun-ı Umumiye 1881, Lozan 1923.", "II → III → IV → I → V.", "Cevap II - III - IV - I - V.",
 {"B": "Balta Limanı ilk borçtan öncedir.", "C": "Moratoryum Düyun-ı Umumiye'den öncedir.", "D": "İlk borç moratoryumdan öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş numaralı kart.")))

# 4 K8 kavram sömürgecilik · kolay
b, hh = G.kavram("", ["Sanayi İnkılabı ile hız kazandı.", "Ham madde ve pazar arayışından doğdu.",
                      "Afrika ve Asya'nın büyük bölümü paylaşıldı.", "Avrupa devletleri arasındaki rekabeti artırdı."], merkez_q=True)
G.save(g / "4.svg", b, hh)
S.append(Q(4, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasının merkezinde “?” ile gösterilen kavramla ilgili bazı bilgiler verilmiştir.\n\n<b>“?” ile gösterilen kavram aşağıdakilerden hangisidir?</b>",
 ["Sömürgecilik", "Meşrutiyet", "Osmanlıcılık", "Kapitülasyonlar"],
 "A", "Ham madde-pazar arayışı ve Afrika-Asya'nın paylaşılması sömürgeciliktir.", "Paylaşım + rekabet → sömürgecilik.", "Cevap: Sömürgecilik.",
 {"B": "Yönetim biçimidir.", "C": "Fikir akımıdır.", "D": "Ticari ayrıcalıklardır."},
 beceri="kavram tanıma", mantik="K8", gorsel="gorseller/4.svg", cizim=ciz("kavram haritası", "Merkez '?' ve dört bilgi.")))

# 5 K1 öncüllü Tanzimat · zor
S.append(Q(5, "öncüllü", "zor", "metin",
 "1839'da ilan edilen Tanzimat Fermanı ile herkesin can, mal ve namus güvenliği devlet güvencesine alındı. Vergilerin herkesin gelirine göre alınacağı, kimsenin yargılanmadan cezalandırılmayacağı bildirildi. Padişah da bu kurallara uyacağına söz verdi.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangilerine ulaşılabilir?</b>\n\n"
 "I. Hukukun üstünlüğü yönünde önemli bir adım atılmıştır.\n"
 "II. Padişah kendi yetkilerini sınırlamayı kabul etmiştir.\n"
 "III. Ferman ile seçimle oluşan bir meclis açılmıştır.",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 "B", "Yargısız ceza olmaması hukukun üstünlüğü (I), padişahın kurallara uyma sözü yetkisini sınırlaması (II); meclis 1876'dadır (III ✗).", "I ✓, II ✓, III ✗.", "Cevap I ve II.",
 {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 6 S1 sorun anketi · orta
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=280)
so = ["Toprak\nkayıpları", "Dış borçlar", "Kapitülasyonlar", "Milliyetçi\nayaklanmalar"]; sv = [10, 8, 6, 4]
bars = ax.bar(so, sv, color="#5b7db1", width=0.6)
for bb, v in zip(bars, sv): ax.text(bb.get_x() + bb.get_width() / 2, v + 0.2, str(v), ha="center", fontsize=12)
ax.set_ylabel("Öğrenci sayısı", fontsize=11); ax.set_ylim(0, 12); ax.tick_params(axis="x", labelsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("“20. yüzyıl başında Osmanlı'nın en önemli sorunu” anketi", fontsize=12)
fig.savefig(g / "6.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(6, "grafikli", "orta", "grafik",
 "Öğretmen, sınıfta yaptığı anketin sonuçlarını yukarıdaki grafikte göstermiştir. Öğretmen, en az oy alan sorunu açıklamak için bir örnek verecektir.\n\n<b>Öğretmenin vereceği örnek aşağıdakilerden hangisi olmalıdır?</b>",
 ["Balkanlardaki bazı toplulukların bağımsızlık için Osmanlı yönetimine karşı ayaklanması", "Osmanlı Devleti'nin borçlarını ödeyemeyince Düyun-ı Umumiye'nin kurulması",
  "Yabancı tüccarların daha az vergi ödeyerek yerli üreticiyi zor durumda bırakması", "Trablusgarp'ın İtalya'ya bırakılması"],
 "A", "En az oy milliyetçi ayaklanmalardadır; Balkan toplulukların ayaklanması bunun örneğidir.", "En kısa çubuk: milliyetçi ayaklanmalar (4).", "Cevap: Balkanlardaki ayaklanmalar.",
 {"B": "Dış borç örneğidir.", "C": "Kapitülasyon örneğidir.", "D": "Toprak kaybı örneğidir; en çok oy alandır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/6.png", cizim=ciz("sütun grafik", "Dört sorun, öğrenci sayıları.", "matplotlib")))

# 7 K13 kartlar Trablusgarp-Balkan · kolay
b, hh = G.kartlar([("Elif", "Trablusgarp Savaşı'nı Osmanlı Devleti kazanmıştır.", 1),
                   ("Can", "Balkan Savaşları sonucunda Selanik kaybedilmiştir.", 0),
                   ("Defne", "Balkan Savaşları sırasında Anadolu'ya büyük bir göç dalgası yaşanmıştır.", 3)])
G.save(g / "7.svg", b, hh)
S.append(Q(7, "görselli", "kolay", "şema",
 "Öğrenciler, 20. yüzyılın başında Osmanlı Devleti'nin yaptığı savaşlarla ilgili yukarıdaki bilgileri paylaşmıştır.\n\n<b>Hangi öğrencilerin paylaştığı bilgi doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "C", "Trablusgarp İtalya'ya bırakılmıştır; Selanik kaybedilmiş, Balkanlardan Anadolu'ya büyük göç yaşanmıştır.", "Elif ✗, Can ✓, Defne ✓.", "Cevap Can ve Defne.",
 {"A": "Elif yanlıştır.", "B": "Elif yanlıştır.", "D": "Elif yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/7.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci bilgisi.")))

# 8 Tip3c Rusya Panslavizm · zor
S.append(Q(8, "bağlam", "zor", "metin",
 "19. yüzyılda Rusya, Balkanlarda yaşayan Slav halklarını kendi koruması altında görüyor ve onların Osmanlı yönetimine karşı ayaklanmalarını destekliyordu. Rusya aynı zamanda Karadeniz'den Akdeniz'e açılan Boğazlar üzerinde söz sahibi olmak istiyordu.\n\n"
 "<b>Rusya'nın Balkanlardaki ayaklanmaları desteklemesinin temel amacı aşağıdakilerden hangisidir?</b>",
 ["Balkanlarda etkisini artırarak sıcak denizlere ulaşma hedefine yaklaşmak", "Osmanlı Devleti'nin Balkanlardaki egemenliğini güçlendirmek",
  "Balkan halklarını Osmanlı ile birlikte yaşamaya ikna etmek", "Sanayi İnkılabı'nı Balkanlarda başlatmak"],
 "A", "Slavları destekleyerek Balkanlarda nüfuz kazanmak ve Boğazlar/Akdeniz'e ulaşmak istemiştir.", "Slav desteği + Boğazlar → sıcak denizler.", "Cevap: sıcak denizlere ulaşma hedefi.",
 {"B": "Amacın tersidir.", "C": "Ayaklanmaları desteklemiştir.", "D": "Metinle ilgisi yoktur."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 9 K12 ağaç Y-D-D · orta
b, hh = G.agac(["Tanzimat Fermanı 1876'da ilan edilmiştir.", "Üçlü İttifak'ta Almanya yer almıştır.", "Kanun-ı Esasi ilk Osmanlı anayasasıdır."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["3", "5", "6", "7"], "B", "Tanzimat 1839'dadır; Almanya Üçlü İttifak'tadır; Kanun-ı Esasi ilk anayasadır.", "Y → D → D.", "Cevap 5. çıkış.",
 {"A": "Y1 doğru sanılmış.", "C": "Y3 yanlış sanılmış.", "D": "Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/9.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 10 K9 D/Y Fransız İhtilali · kolay
b, hh = G.numarali("Can'ın notları: Fransız İhtilali", ["1789'da gerçekleşti.", "Milliyetçilik düşüncesinin yayılmasında etkili oldu.",
                   "Avrupa'da mutlak krallıkları güçlendirdi.", "Özgürlük ve eşitlik gibi kavramları yaydı."])
G.save(g / "10.svg", b, hh)
S.append(Q(10, "görselli", "kolay", "şema",
 "Can, Fransız İhtilali ile ilgili yukarıdaki notları almıştır.\n\n<b>Notlar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D, D, Y, D", "D, D, D, D", "D, Y, Y, D", "Y, D, Y, D"],
 "A", "İhtilal mutlak krallıkları sarsmıştır; diğerleri doğrudur.", "D, D, Y, D.", "Cevap D, D, Y, D.",
 {"B": "3. not yanlıştır.", "C": "2. not doğrudur.", "D": "1. not doğrudur."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/10.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 11 K10 hata bulma fikir akımları · kolay
b, hh = G.numarali("Zeynep'in notları: Fikir akımları", ["Osmanlıcılık, Tanzimat döneminde öne çıktı.", "İslamcılık, II. Abdülhamit döneminde güçlendi.",
                   "Türkçülük, Balkan Savaşları'ndan sonra güç kazandı.", "Batıcılık, Avrupa'dan hiçbir şey alınmamasını savundu."])
G.save(g / "11.svg", b, hh)
S.append(Q(11, "görselli", "kolay", "şema",
 "Zeynep, Osmanlı Devleti'nin son döneminde ortaya çıkan fikir akımlarıyla ilgili yukarıdaki notları almıştır.\n\n<b>Zeynep'in notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "D", "Batıcılık, Avrupa'nın bilim, teknik ve kurumlarının alınmasını savunmuştur.", "4 yanlış.", "Cevap 4.",
 {"A": "Doğru bilgi.", "B": "Doğru bilgi.", "C": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/11.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 12 K4 olumsuz uzun Sanayi İnkılabı-Osmanlı · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Sanayi İnkılabı, Avrupa'da üretimi büyük ölçüde artırmış ve etkileri kısa sürede Osmanlı Devleti'ne de ulaşmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Sanayi İnkılabı'nın Osmanlı Devleti üzerindeki etkileri arasında gösterilemez?</b>",
 ["Ucuz Avrupa malları karşısında rekabet edemeyen yerli el tezgâhlarının ve küçük atölyelerin büyük ölçüde gerilemesi",
  "Osmanlı ülkesinin Avrupa'da üretilen sanayi mallarının satıldığı geniş bir pazar hâline gelmesi",
  "Osmanlı Devleti'nin Avrupa fabrikalarına pamuk, ipek ve yün gibi ham maddeler satan bir ülke konumuna düşmesi",
  "Osmanlı'da büyük fabrikaların hızla yayılmasıyla güçlü bir sanayi oluşması ve Avrupa'ya bol miktarda sanayi ürünü satılması"],
 "D", "Osmanlı sanayileşememiş, ham madde satıcısı ve pazar olmuştur.", "D gerçek değildir.", "Cevap: güçlü sanayi oluşması.",
 {"A": "Yerli üretim gerilemiştir.", "B": "Pazar olmuştur.", "C": "Ham madde satmıştır."},
 beceri="neden-sonuç", mantik="K4", kok_tipi="olumsuz"))

# 13 H1 kavram kartları moratoryum · kolay
b, hh = G.numarali("Kavram kartları", ["Yabancı tüccarlara tanınan ticari ayrıcalıklar", "Padişahın yanında seçimle oluşan meclisin bulunduğu yönetim",
                   "Bir devletin borçlarını ödeyemeyeceğini ilan etmesi", "Güçlü devletlerin başka bölgeleri ekonomik ve siyasi denetim altına alması"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "kolay", "şema",
 "Osmanlı Devleti, 1875'te dış borçlarının taksitlerini ödeyemeyeceğini açıklayarak “moratoryum” ilan etmiştir. Yukarıda bazı kavramların tanımları numaralandırılmıştır.\n\n<b>“Moratoryum” kavramının tanımı hangi numaralı karttadır?</b>",
 ["1", "2", "3", "4"], "C", "Moratoryum, borçların ödenemeyeceğinin ilan edilmesidir.", "3 = moratoryum.", "Cevap 3.",
 {"A": "Kapitülasyonların tanımıdır.", "B": "Meşrutiyetin tanımıdır.", "D": "Sömürgeciliğin tanımıdır."},
 beceri="kavram ayırt etme", mantik="H1", gorsel="gorseller/13.svg", cizim=ciz("numaralı kavram kartları", "Dört tanım.")))

# 14 Tip3k analoji Düyun-ı Umumiye · zor
S.append(Q(14, "uzun şıklı", "zor", "metin",
 "Osmanlı Devleti borçlarını ödeyemeyince 1881'de Düyun-ı Umumiye İdaresi kuruldu. Avrupalı alacaklıların temsilcilerinden oluşan bu idare, Osmanlı'nın bazı vergi gelirlerini doğrudan toplayarak alacaklılara aktarmaya başladı.\n\n"
 "<b>Aşağıdakilerden hangisi bu duruma en çok benzemektedir?</b>",
 ["Borcunu ödeyemeyen bir işletmenin kira gelirlerinin, alacaklıların kurduğu bir kurul tarafından doğrudan toplanıp alacaklılara dağıtılması",
  "Bir işletmenin borçlarını zamanında ödeyerek yeni yatırımlar yapması",
  "Bir işletmenin hiç borç almadan kendi kazancıyla büyümesi",
  "Bir işletmenin alacaklılarına borçlarını erteleme hakkı tanıması"],
 "A", "Alacaklıların gelir kaynaklarını doğrudan denetlemesi.", "Borç ödenemedi → gelirler alacaklı kurulunda.", "Cevap: alacaklı kurulunun gelirleri toplaması.",
 {"B": "Borç sorunu yoktur.", "C": "Borç yoktur.", "D": "İlişki tersine çevrilmiştir."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 15 K5 Venn İngiltere-Fransa · orta
b, hh = G.venn("İngiltere", "Fransa", ["Hindistan", "Mısır"], ["?"], ["Cezayir", "Fas"])
G.save(g / "15.svg", b, hh)
S.append(Q(15, "görselli", "orta", "şema",
 "Yukarıdaki şemada 20. yüzyılın başında iki Avrupa devletinin denetimi altındaki bazı yerler verilmiş, iki devletin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Geniş sömürgelere sahip olan Üçlü İtilaf devletleri olması", "Üçlü İttifak'ın kurucu devletleri olması",
  "Siyasi birliğini 1871'de kuran devletler olması", "I. Dünya Savaşı'nda Osmanlı'nın müttefiki olması"],
 "A", "İngiltere ve Fransa geniş sömürgeleri olan İtilaf devletleridir.", "Ortak: sömürge + İtilaf.", "Cevap: sömürge sahibi İtilaf devletleri.",
 {"B": "İttifak Almanya, Avusturya-Macaristan ve İtalya'dır.", "C": "Almanya'dır.", "D": "Osmanlı'ya karşı savaşmışlardır."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/15.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

for n, hd in [(1, "B"), (6, "B"), (3, "C"), (14, "C"), (12, "D"), (15, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 9, S, eski=True)
