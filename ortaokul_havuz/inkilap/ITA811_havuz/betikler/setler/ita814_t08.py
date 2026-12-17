import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T08"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K3 Balkan haritası · zor
h = I.Harita((21.6, 39.6, 29.4, 43.4), 1600).kara()
for (lo, la), r in (((26.67, 40.41), "1"), ((26.56, 41.68), "2"), ((23.32, 42.70), "3"), ((22.94, 40.64), "4")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=80, fs=74))
s = h.sahne(0)
S.append(Q(1, "görselli", "zor", "resim",
 "Yukarıdaki haritada Balkanlardaki bazı yerler numaralarla gösterilmiştir. Mustafa Kemal, I. Balkan Savaşı sırasında bir yarımadada görev yapmış, 1913 yılının sonunda ise askerî ataşe olarak bir başkente atanmıştır.\n\n"
 "<b>Mustafa Kemal'in görev yaptığı bu yarımada ve atandığı başkent haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["1 – 3", "2 – 3", "1 – 4", "4 – 2"],
 "A", "Balkan Savaşı'nda Gelibolu Yarımadası'nda (Bolayır) görev yapmış, 1913'te Sofya'ya ataşe olmuştur.", "Gelibolu = 1, Sofya = 3.", "Cevap 1 – 3.",
 {"B": "2 Edirne'dir; yarımada değildir.", "C": "4 Selanik'tir; başkent değildir.", "D": "Sıra ve yerler yanlıştır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Balkanlar kara haritası; dört numaralı halka.", "Claude (vektorkit harita)")))

# 2 K2 siper V05 askerlerle ilgi · kolay
s = V.V05()
S.append(Q(2, "görselli", "kolay", "resim",
 "Yukarıdaki görselde bir cephedeki siper ve nöbet tutan askerler canlandırılmıştır. Mustafa Kemal görev yaptığı cephelerde sık sık siperleri dolaşır, askerlerinin yiyecek, giyecek ve sağlık durumlarıyla bizzat ilgilenir, onların sıkıntılarını dinlerdi.\n\n"
 "<b>Mustafa Kemal'in bu tutumu onun hangi özelliğini en açık biçimde yansıtır?</b>",
 ["Askerlerinin sorunlarıyla yakından ilgilenerek onlarla güçlü bir bağ kuran bir komutan olması", "Savaş tekniklerini öğrenmek için yabancı ülkelerin ordularını yakından incelemesi",
  "Askerî bilgisini genç subaylara aktarmak için eserler yazması", "Düşmanın saldıracağı yeri önceden tahmin ederek birliklerini hazırlaması"],
 "A", "Askerin ihtiyaçlarıyla bizzat ilgilenmek, onlarla bağ kuran insancıl liderliktir.", "Siperleri dolaşma + ihtiyaçlarla ilgilenme → askerleriyle bağ.", "Cevap: askerleriyle yakından ilgilenmesi.",
 {"B": "Doğru bir bilgi ama metinde anlatılmaz.", "C": "Doğru bir bilgi ama metinde anlatılmaz.", "D": "İleri görüşlülüktür; metinde anlatılmaz."},
 beceri="kişilik özelliği çıkarımı", mantik="K2", gorsel=kay(s, 2), cizim=ciz("sahne", "Siper ve iki nöbetçi asker (V05).", "Claude (sahneler V05)")))

# 3 K7 olay kartları 1905-1911 · orta
b, hh = G.olay_kartlari(["Fransa'daki Pikardi manevralarını izledi.", "Kurmay yüzbaşı olarak Şam'daki 5. Ordu'ya atandı.", "Hareket Ordusu'nun kurmay başkanı oldu.",
                         "Gönüllü olarak Trablusgarp'a gitti.", "Selanik'teki 3. Ordu'ya atandı."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in 1905–1911 yılları arasındaki askerlik hayatına ait bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - V - III - I - IV", "II - III - V - I - IV", "II - V - I - III - IV", "V - II - III - I - IV"],
 "A", "Şam (1905), Selanik 3. Ordu (1907), Hareket Ordusu (1909), Pikardi manevraları (1910), Trablusgarp (1911).", "II → V → III → I → IV.", "Cevap II - V - III - I - IV.",
 {"B": "Selanik'e atanma Hareket Ordusu'ndan öncedir.", "C": "Hareket Ordusu (1909) Pikardi'den (1910) öncedir.", "D": "İlk görev yeri Şam'dır."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş numaralı kart.")))

# 4 K1 öncüllü Çanakkale görevleri · zor
S.append(Q(4, "öncüllü", "zor", "metin",
 "Emre, Mustafa Kemal'in Çanakkale Cephesi'ndeki görevleriyle ilgili bir sunum hazırlamış ve sunumuna şu bilgileri yazmıştır:\n\n"
 "I. Ağustos 1915'te Anafartalar Grubu Komutanlığına getirilmiştir.\n"
 "II. 18 Mart 1915'teki deniz savaşında Osmanlı donanmasını yönetmiştir.\n"
 "III. Bu cephede savaşırken albaylığa yükselmiştir.\n\n"
 "<b>Emre'nin yazdığı bilgilerden hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 "C", "Anafartalar Grubu Komutanlığı Ağustos 1915, albaylık 1 Haziran 1915'tir; 18 Mart zaferi kıyı topçusu ve mayınlarla kazanılmış, Mustafa Kemal o sırada 19. Tümen Komutanıdır.", "I ✓, II ✗, III ✓.", "Cevap I ve III.",
 {"A": "III de doğrudur.", "B": "II yanlıştır.", "D": "II yanlıştır."},
 beceri="bilgi değerlendirme", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 görev yerleri zaman çizelgesi · orta
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=280)
gy = [("Şam", 1905.1, 1907.7), ("Selanik", 1907.7, 1911.7), ("Trablusgarp", 1911.8, 1912.8), ("Gelibolu", 1912.8, 1913.8),
      ("Sofya", 1913.8, 1915.0), ("Çanakkale", 1915.1, 1915.95), ("Kafkas Cephesi", 1916.15, 1917.5), ("Suriye-Filistin", 1917.6, 1918.85)]
for i, (ad, b0, b1) in enumerate(gy):
    ax.barh(len(gy) - 1 - i, b1 - b0, left=b0, color="#5b7db1", height=0.6)
ax.set_yticks(range(len(gy))); ax.set_yticklabels([x[0] for x in gy][::-1], fontsize=12)
ax.set_xticks(range(1905, 1920)); ax.tick_params(axis="x", labelsize=9.5); ax.set_xlim(1904.8, 1919.2); ax.grid(axis="x", color="#ddd", lw=.8); ax.set_axisbelow(True)
[ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("Mustafa Kemal'in görev yerleri (yaklaşık süreler)", fontsize=12)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in 1905–1918 yılları arasında görev yaptığı bazı yerler ve bu yerlerde yaklaşık olarak bulunduğu süreler gösterilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Selanik'te bulunduğu süre, grafikteki diğer görev yerlerinin her birinde bulunduğu süreden daha uzundur.", "Trablusgarp'taki görevinden hemen sonra Sofya'ya gitmiştir.",
  "Çanakkale'ye gelmeden önce Kafkas Cephesi'nde görev yapmıştır.", "Suriye bölgesinde yalnızca I. Dünya Savaşı yıllarında görev yapmıştır."],
 "A", "Selanik çubuğu yaklaşık dört yıl ile en uzun çubuktur.", "En uzun çubuk Selanik.", "Cevap: Selanik'te en uzun süre bulunmuştur.",
 {"B": "Arada Gelibolu vardır.", "C": "Kafkas Çanakkale'den sonradır.", "D": "1905–1907'de Şam'da da görev yapmıştır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("yatay zaman çubukları", "Sekiz görev yeri ve yaklaşık süreleri.", "matplotlib")))

# 6 K13 kartlar kendini geliştirme · kolay
b, hh = G.kartlar([("Elif", "Takımın Muharebe Talimi adlı eseri Almancadan Türkçeye çevirmiştir.", 1),
                   ("Can", "Fransızca öğrenerek yabancı kaynakları okumuştur.", 0),
                   ("Defne", "Zabit ve Kumandan ile Hasbıhal adlı eserini Balkan Savaşları başlamadan önce yazmıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in kendini geliştirme çabalarıyla ilgili yukarıdaki bilgileri paylaşmıştır.\n\n<b>Hangi öğrencilerin paylaştığı bilgi doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Can ve Defne", "Elif, Can ve Defne"],
 "B", "Takımın Muharebe Talimi Almancadan çeviridir; Fransızcayı Selanik'te öğrenmiştir; Hasbıhal 1914'te Sofya'da yazılmış, 1918'de yayımlanmıştır; Balkan Savaşları'ndan sonradır.", "Elif ✓, Can ✓, Defne ✗.", "Cevap Elif ve Can.",
 {"A": "Can da doğrudur.", "C": "Defne yanlıştır.", "D": "Defne yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci bilgisi.")))

# 7 Tip3c 1917 istifa · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "Mustafa Kemal, 1917'de 7. Ordu Komutanı olarak Alman General Falkenhayn'ın yönettiği Yıldırım Orduları Grubu'na bağlandı. Hazırladığı raporda ordunun çok yıprandığını, saldırı yerine savunmaya geçilmesi gerektiğini "
 "ve Türk birliklerinin ülkenin çıkarlarına uygun biçimde kullanılmadığını yazdı. Önerileri kabul görmeyince Mustafa Kemal 7. Ordu Komutanlığından ayrıldı.\n\n"
 "<b>Mustafa Kemal'in bu görevden ayrılmasının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Ülke çıkarlarına aykırı bulduğu savaş planlarının uygulanmasına ortak olmak istememesi", "Rütbesinin yükseltilmemesi nedeniyle kırgınlık duyması",
  "Sağlık sorunları nedeniyle tedavi görmek istemesi", "Almanya'ya giderek orada yeni bir görev almak istemesi"],
 "A", "Önerileri reddedilince ülke çıkarına aykırı bulduğu planların sorumluluğunu almamak için görevden ayrılmıştır.", "Rapor → öneriler reddedildi → ayrılık.", "Cevap: ülke çıkarlarına aykırı planlara ortak olmamak.",
 {"B": "Metinde rütbe sorunu yoktur.", "C": "Tedavi 1918'dedir; metinde neden olarak geçmez.", "D": "Almanya gezisi sonradır ve görev amacı taşımaz."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç D-D-D · orta
b, hh = G.agac(["Mustafa Kemal, 1905'te kurmay yüzbaşı olarak Şam'a atanmıştır.", "Mustafa Kemal, I. Balkan Savaşı'nda Gelibolu Yarımadası'nda görev yapmıştır.",
                "19. Tümen, Tekirdağ'da kurulmuştur."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "5", "8"], "A", "Şam 1905, Gelibolu (Bolayır) Balkan Savaşı, 19. Tümen Tekirdağ'da kurulmuştur; üçü de doğrudur.", "D → D → D.", "Cevap 1. çıkış.",
 {"B": "Y3 yanlış sanılmış.", "C": "Y1 yanlış sanılmış.", "D": "Hepsi yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K9 D/Y Trablusgarp notları · kolay
b, hh = G.numarali("Elif'in notları: Trablusgarp Savaşı", ["İtalya'nın saldırısı üzerine gönüllü olarak bölgeye gitti.", "Tobruk'ta İtalyanlara karşı başarı kazandı.",
                   "Derne'de komutanlık yaptı.", "Bu savaştan sonra Kafkas Cephesi'ne gönderildi."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Elif, Mustafa Kemal'in Trablusgarp Savaşı'ndaki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Notlar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D, D, D, Y", "D, Y, D, Y", "D, D, Y, Y", "Y, D, D, D"],
 "A", "Gönüllü gitmiş, Tobruk'ta başarı kazanmış, Derne'de komutanlık yapmıştır; savaştan sonra Balkan Savaşı için Gelibolu'ya gitmiştir.", "D, D, D, Y.", "Cevap D, D, D, Y.",
 {"B": "Tobruk başarısı doğrudur.", "C": "Derne komutanlığı doğrudur.", "D": "Gönüllü gitmiştir; 4 yanlıştır."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı Kafkas · orta
S.append(Q(10, "uzun şıklı", "orta", "metin",
 "Mustafa Kemal, Çanakkale Savaşları'ndan sonra 1916'da Kafkas Cephesi'ne gönderildi ve burada önemli görevler üstlendi.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Kafkas Cephesi'ndeki görevleri arasında gösterilemez?</b>",
 ["16. Kolordu Komutanı olarak Doğu Anadolu'da Rus kuvvetlerine karşı mücadele ederek onların ilerleyişini durdurmaya çalışması",
  "Ağustos 1916'da Rus işgalindeki Muş ile Bitlis'i kısa süre içinde geri alarak halkın ve ordunun moralini yükseltmesi",
  "1917 yılında 2. Ordu Komutan Vekilliğine getirilerek cephedeki daha büyük bir birliğin sorumluluğunu üstlenmesi",
  "1914 kışında Sarıkamış Harekâtı'nı bizzat planlayıp yöneterek ağır kış koşullarında Rus kuvvetlerine saldırması"],
 "D", "Sarıkamış Harekâtı'nı Enver Paşa yönetmiştir; Mustafa Kemal o sırada Sofya'dadır.", "D Mustafa Kemal'e ait değildir.", "Cevap: Sarıkamış Harekâtı.",
 {"A": "16. Kolordu komutanlığı doğrudur.", "B": "Muş ve Bitlis'i geri almıştır.", "C": "2. Ordu Komutan Vekili olmuştur."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 anakronizm · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Ali, 1915'te Anafartalar'da savaşan bir askerin ağzından şu hikâyeyi yazmıştır:\n\n"
 "I. Komutanımız Mustafa Kemal sabah siperleri dolaşıp bizimle tek tek konuştu.\n"
 "II. Cephedeki gelişmeler karargâha telgrafla bildiriliyordu.\n"
 "III. Akşam annemi cep telefonumla arayıp iyi olduğumu söyledim.\n"
 "IV. Gece nöbetinde düşman siperlerini dikkatle gözledik.\n\n"
 "<b>Ali'nin hikâyesindeki hangi numaralı cümle dönemin koşullarına uygun değildir?</b>",
 ["I", "II", "III", "IV"],
 "C", "1915'te cep telefonu yoktur; haberleşme telgraf ve mektupla yapılırdı.", "III anakronizm.", "Cevap III.",
 {"A": "Siperleri dolaşması döneme uygundur.", "B": "Telgraf dönemin haberleşme aracıdır.", "D": "Nöbet ve gözetleme döneme uygundur."},
 beceri="dönem bağlamını değerlendirme", mantik="H1", baglam=True))

# 12 Tip3k analoji 19. Tümen · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, 1915 başında Tekirdağ'da 19. Tümen'i kurmakla görevlendirildi. Farklı yerlerden gelen, birbirini tanımayan askerleri kısa sürede eğiterek uyumlu ve savaşa hazır bir birlik hâline getirdi.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu çalışmasına en çok benzemektedir?</b>",
 ["Bir orkestra şefinin, farklı şehirlerden gelen ve birlikte hiç çalmamış müzisyenleri kısa sürede çalışarak uyumlu bir konsere hazırlaması",
  "Bir müzisyenin, yıllardır birlikte çaldığı orkestradan ayrılıp tek başına konser vermeye başlaması",
  "Bir orkestra şefinin, hazır ve deneyimli bir orkestrayı devralıp eski programı aynen sürdürmesi",
  "Bir dinleyicinin, farklı orkestraların konserlerini izleyerek beğendiği eserlerin listesini çıkarması"],
 "A", "Dağınık unsurları eğitip uyumlu bir bütün hâline getirmek teşkilatçılıktır.", "Farklı yerlerden gelenler + kısa sürede uyum = yeni orkestra.", "Cevap: orkestra şefi ve yeni müzisyenler.",
 {"B": "Birlik kurma değil, ayrılmadır.", "C": "Hazır bir birlik devralınmaktadır.", "D": "Kurma ve eğitme yoktur."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Edirne – Muş-Bitlis · orta
b, hh = G.venn("Edirne", "Muş ve Bitlis", ["1913", "Bulgarlara karşı"], ["?"], ["1916", "Ruslara karşı"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev aldığı iki askerî harekâta ait bazı bilgiler verilmiş, iki harekâtın ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Daha önce kaybedilen toprakların geri alındığı harekâtlar olması", "I. Dünya Savaşı içinde yapılan harekâtlar olması",
  "Aynı düşmana karşı yapılan harekâtlar olması", "Mustafa Kemal'in general rütbesindeyken katıldığı harekâtlar olması"],
 "A", "Edirne Bulgarlardan, Muş ve Bitlis Ruslardan geri alınmıştır.", "Ortak: kaybedilen toprağın geri alınması.", "Cevap: kaybedilen toprakların geri alınması.",
 {"B": "Edirne 1913'te, savaştan öncedir.", "C": "Bulgarlar ve Ruslar farklıdır.", "D": "1913'te general değildir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 görev-yer eşleştirme · kolay
b, hh = G.eslestir([("I", "19. Tümen Komutanlığı"), ("II", "16. Kolordu Komutanlığı"), ("III", "7. Ordu Komutanlığı"), ("IV", "Askerî ataşelik")],
                   [("a", "Sofya"), ("b", "Arıburnu (Çanakkale)"), ("c", "Suriye-Filistin"), ("d", "Doğu Anadolu (Kafkas)")], "Görev", "Görev yeri")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıda Mustafa Kemal'in üstlendiği bazı görevler ile bu görevleri yaptığı yerler karışık olarak verilmiştir.\n\n<b>Görevler ile yerler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-d, III-c, IV-a", "I-d, II-b, III-c, IV-a", "I-b, II-c, III-d, IV-a", "I-a, II-d, III-c, IV-b"],
 "A", "19. Tümen Arıburnu, 16. Kolordu Kafkas, 7. Ordu Suriye-Filistin, ataşelik Sofya.", "I-b, II-d, III-c, IV-a.", "Cevap I-b, II-d, III-c, IV-a.",
 {"B": "19. Tümen ile 16. Kolordu karıştırılmış.", "C": "16. Kolordu ile 7. Ordu karıştırılmış.", "D": "19. Tümen ile ataşelik karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört görev, dört yer.")))

for n, hd in [(2, "B"), (3, "C"), (5, "D"), (9, "D"), (10, "B"), (12, "D"), (14, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 8, S, eski=True)
