import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T10"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K3 Çanakkale yakın harita · orta
h = I.Harita((25.95, 39.95, 26.75, 40.45), 1600).ulkeler(veri="ne_10m_admin_0_countries_tur")
for (lo, la), r, (dx, dy) in (((26.19, 40.05), "1", (0, 0)), ((26.28, 40.24), "2", (-150, 30)), ((26.32, 40.25), "3", (130, 60)), ((26.36, 40.31), "4", (0, 0))):
    x, y = h.xy(lo, la)
    if dx or dy: h.ham(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="#7a1f3d" stroke-width="5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#7a1f3d"/>')
    h.ham(I.halka_yazi(x + dx, y + dy, r, r=64, fs=60))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada Gelibolu Yarımadası'ndaki bazı yerler numaralarla gösterilmiştir. Mustafa Kemal, 25 Nisan 1915'te 19. Tümen Komutanı olarak bir çıkarma bölgesinde düşmanı durdurmuş, 10 Ağustos 1915'te ise bir tepede düşmana karşı saldırıyı bizzat yönetmiştir.\n\n"
 "<b>Bu çıkarma bölgesi ve tepe haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["2 – 3", "1 – 3", "3 – 2", "1 – 4"],
 "A", "25 Nisan'da Arıburnu (2) çıkarması durdurulmuş, 10 Ağustos'ta Conkbayırı (3) taarruzu yönetilmiştir.", "Arıburnu = 2, Conkbayırı = 3.", "Cevap 2 – 3.",
 {"B": "1 Seddülbahir'dir; orada 19. Tümen savaşmamıştır.", "C": "Sıra ters verilmiştir.", "D": "1 Seddülbahir, 4 Anafartalar'dır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Gelibolu Yarımadası; dört numaralı halka.", "Claude (vektorkit harita)")))

# 2 K2 disiplin V06 · kolay
s = V.V06()
S.append(Q(2, "görselli", "kolay", "resim",
 "Yukarıdaki görselde bir karargâh canlandırılmıştır. Mustafa Kemal görev yaptığı birliklerde eğitime büyük önem verir, tatbikatları bizzat izlerdi. Subaylarından görevlerini zamanında ve eksiksiz yapmalarını, kurallara titizlikle uymalarını isterdi.\n\n"
 "<b>Bu bilgiler Mustafa Kemal'in hangi özelliğini en açık biçimde yansıtır?</b>",
 ["Disiplinli ve düzenli çalışmaya önem veren bir komutan olması", "Yeni askerî yöntemleri öğrenmek için yabancı orduları yakından incelemesi",
  "Olayların gidişini önceden kestirerek yöneticileri uyarması", "Yerel halkı örgütleyerek savunmaya katması"],
 "A", "Kurallara uyma, zamanında ve eksiksiz görev isteği disiplindir.", "Tatbikat + kurallar + zamanında görev → disiplin.", "Cevap: disiplinli ve düzenli çalışma.",
 {"B": "Kendini geliştirmedir; metinde anlatılmaz.", "C": "İleri görüşlülüktür; metinde anlatılmaz.", "D": "Teşkilatçılıktır; metinde anlatılmaz."},
 beceri="kişilik özelliği çıkarımı", mantik="K2", gorsel=kay(s, 2), cizim=ciz("sahne", "Karargâh çadırı ve masa (V06).", "Claude (sahneler V06)")))

# 3 K7 olay kartları 1915-1916 · orta
b, hh = G.olay_kartlari(["Anafartalar Grubu Komutanı oldu.", "19. Tümen'i Tekirdağ'da kurdu.", "Muş ve Bitlis'i Ruslardan geri aldı.",
                         "Arıburnu'nda düşmanın ilerleyişini durdurdu.", "General rütbesine yükseldi."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in 1915–1916 yıllarına ait bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - V - III", "II - IV - I - III - V", "IV - II - I - V - III", "II - I - IV - V - III"],
 "A", "19. Tümen (Şubat 1915), Arıburnu (25 Nisan 1915), Anafartalar Grubu (Ağustos 1915), generallik (1 Nisan 1916), Muş-Bitlis (Ağustos 1916).", "II → IV → I → V → III.", "Cevap II - IV - I - V - III.",
 {"B": "Generallik Muş-Bitlis'ten öncedir.", "C": "Tümen çıkarmadan önce kurulmuştur.", "D": "Arıburnu Anafartalar Grubu'ndan öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş numaralı kart.")))

# 4 K1 öncüllü Conkbayırı · zor
S.append(Q(4, "öncüllü", "zor", "metin",
 "Mustafa Kemal, 10 Ağustos 1915'teki Conkbayırı taarruzundan önce bütün gece uyumadan birlikleri dolaştı. Saldırının yerini ve saatini kendisi belirledi. Şafak vakti askerlerinin önünde yürüyerek saldırıyı başlattı.\n\n"
 "<b>Bu bilgilere göre Mustafa Kemal ile ilgili aşağıdaki yargılardan hangilerine ulaşılabilir?</b>\n\n"
 "I. Saldırıyı planlayıp sorumluluğunu üstlenmiştir.\n"
 "II. Askerlerinin dinlenmesi için saldırıyı ertelemiştir.\n"
 "III. Davranışlarıyla askerlerine örnek olmuştur.",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 "C", "Yer ve saati belirlemek planlama ve sorumluluk, önde yürümek örnek olmaktır; erteleme yoktur.", "I ✓, II ✗, III ✓.", "Cevap I ve III.",
 {"A": "III de metinde vardır.", "B": "II metinde yoktur.", "D": "II metinde yoktur."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 İstanbul'a uzaklık · orta
fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=280)
yer = ["Gelibolu", "Sofya", "Halep", "Şam", "Derne", "Muş"]; km = [206, 505, 889, 1055, 1075, 1096]
bars = ax.barh(yer[::-1], km[::-1], color="#5b7db1", height=0.6)
for bb, v in zip(bars, km[::-1]): ax.text(v + 15, bb.get_y() + bb.get_height() / 2, f"{v}", va="center", fontsize=11)
ax.set_xlim(0, 1250); ax.set_xlabel("İstanbul'a kuş uçuşu uzaklık (km, yaklaşık)", fontsize=11); ax.tick_params(axis="y", labelsize=12); [ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("Mustafa Kemal'in görev yaptığı bazı yerlerin İstanbul'a uzaklığı", fontsize=12)
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in görev yaptığı bazı yerlerin İstanbul'a yaklaşık uzaklıkları verilmiştir.\n\n<b>Grafik ve Mustafa Kemal'in askerlik hayatı birlikte değerlendirildiğinde aşağıdakilerden hangisi söylenebilir?</b>",
 ["I. Dünya Savaşı'nda Mustafa Kemal'in görev yaptığı cepheler arasında İstanbul'a en yakın olanı Çanakkale Cephesi'dir.", "Derne'nin İstanbul'a uzaklığı, Sofya'nın İstanbul'a uzaklığının iki katından azdır.",
  "Muş, Şam'a göre İstanbul'a çok daha yakındır.", "Grafikteki yerler arasında İstanbul'a en uzak olanı Halep'tir."],
 "A", "Gelibolu (Çanakkale) 206 km ile en yakındır ve I. Dünya Savaşı cephesidir.", "En kısa çubuk Gelibolu.", "Cevap: Çanakkale en yakın cephe.",
 {"B": "1075 km, 505 km'nin iki katından fazladır.", "C": "Muş (1096) Şam'dan (1055) daha uzaktır.", "D": "En uzak Muş'tur."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("yatay çubuk grafik", "Altı yerin İstanbul'a uzaklığı.", "matplotlib")))

# 6 K13 kartlar Pikardi · kolay
b, hh = G.kartlar([("Elif", "1910'da Fransa'daki Pikardi manevralarına Osmanlı heyetiyle katılmıştır.", 1),
                   ("Can", "Pikardi manevraları sırasında Fransız ordusunda komutanlık yapmıştır.", 0),
                   ("Defne", "Bu gezi, onun Avrupa ordularını yakından tanımasına katkı sağlamıştır.", 3)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "kolay", "şema",
 "Öğrenciler, Mustafa Kemal'in 1910'daki Fransa gezisiyle ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Can ve Defne"],
 "C", "Pikardi manevralarını Osmanlı heyetinde izlemiş, Avrupa ordularını tanımıştır; Fransız ordusunda görev yapmamıştır.", "Elif ✓, Can ✗, Defne ✓.", "Cevap Elif ve Defne.",
 {"A": "Defne de doğrudur.", "B": "Can yanlıştır.", "D": "Can yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 7 Tip3c emir beklemeden · zor
S.append(Q(7, "bağlam", "zor", "metin",
 "25 Nisan 1915 sabahı düşmanın Arıburnu'na çıktığını öğrenen Mustafa Kemal, üst komutanlıktan emir gelmesini beklemeden bir alayını bölgeye yöneltti. Birlikleriyle Conkbayırı'na ulaşarak bölgeye hâkim tepelere ilerleyen düşmanı durdurdu.\n\n"
 "<b>Mustafa Kemal'in emir beklemeden harekete geçmesinin temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Zaman kaybedilirse düşmanın bölgeye hâkim tepeleri ele geçireceğini düşünmesi", "Üst komutanlıkla aralarında anlaşmazlık bulunması",
  "Alayının zaten Arıburnu sahilinde nöbet tutuyor olması", "Savaşın kısa sürede sona ereceğini düşünmesi"],
 "A", "Hâkim tepeler kaybedilirse savunma çökecekti; hızlı karar zaman kazandırmıştır.", "Tepeler + zaman → hızlı karar.", "Cevap: zaman kaybının tepeleri kaybettireceği.",
 {"B": "Metinde böyle bir bilgi yoktur.", "C": "Alay bölgeye yöneltilmiştir; sahilde değildir.", "D": "Savaş aylarca sürmüştür."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç Y-D-Y · orta
b, hh = G.agac(["Mustafa Kemal, Sofya'dan Trablusgarp'a gitmiştir.", "Mustafa Kemal, 1916'da general rütbesine yükselmiştir.",
                "Zabit ve Kumandan ile Hasbıhal'i Trablusgarp'ta yazmıştır."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "7"], "C", "Trablusgarp'a İstanbul'dan gitmiş, Sofya'ya sonra atanmıştır; generallik 1916'dır; Hasbıhal Sofya'da yazılmıştır.", "Y → D → Y.", "Cevap 6. çıkış.",
 {"A": "Y1 doğru sanılmış.", "B": "Y1 doğru, Y2 yanlış sanılmış.", "D": "Y3 doğru sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K9 D/Y Çanakkale notları · kolay
b, hh = G.numarali("Defne'nin notları: Çanakkale", ["19. Tümen Komutanı olarak Arıburnu'nda düşmanı durdurdu.", "Conkbayırı'nda göğsüne gelen şarapnel parçasını cebindeki saat durdurdu.",
                   "Çanakkale'den sonra Suriye-Filistin Cephesi'ne gönderildi.", "Anafartalar'da kazandığı başarılarla tanındı."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "kolay", "şema",
 "Defne, Mustafa Kemal'in Çanakkale Cephesi'ndeki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Notlar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D, D, Y, D", "D, Y, Y, D", "D, D, D, D", "Y, D, Y, D"],
 "A", "Arıburnu, saat olayı ve Anafartalar doğrudur; Çanakkale'den sonra Kafkas Cephesi'ne gönderilmiştir.", "D, D, Y, D.", "Cevap D, D, Y, D.",
 {"B": "Saat olayı doğrudur.", "C": "3. not yanlıştır.", "D": "1. not doğrudur."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı Balkan · zor
S.append(Q(10, "uzun şıklı", "zor", "metin",
 "Balkan Savaşları (1912–1913), Osmanlı Devleti'nin Rumeli'deki topraklarının büyük bölümünü kaybettiği savaşlardır. Mustafa Kemal de bu dönemde önemli görevler üstlenmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Balkan Savaşları dönemindeki gelişmeler arasında gösterilemez?</b>",
 ["Trablusgarp'tan dönerek Gelibolu Yarımadası'ndaki Bolayır Kolordusu'nda kurmay subay olarak görev alması",
  "II. Balkan Savaşı sırasında Edirne'nin Bulgarlardan geri alınması harekâtına katılması",
  "Savaşların ardından Sofya'ya askerî ataşe olarak atanarak Bulgaristan'ı yakından gözlemleme fırsatı bulması",
  "Selanik'te savunmayı bizzat yöneterek doğduğu şehri Yunan kuvvetlerine karşı kaybetmeden korumayı başarması"],
 "D", "Selanik Kasım 1912'de savaşmadan Yunanlılara teslim edilmiştir; Mustafa Kemal o sırada Trablusgarp'tan dönüş yolundadır.", "D yanlıştır.", "Cevap: Selanik'i koruması.",
 {"A": "Bolayır'da görev yapmıştır.", "B": "Edirne'nin geri alınmasında bulunmuştur.", "C": "1913'te Sofya'ya atanmıştır."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 döneme uygun gazete başlığı · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Ali, Ağustos 1916'da yayımlanmış gibi düşündüğü hayalî bir gazete için Mustafa Kemal'le ilgili bir manşet yazacaktır.\n\n<b>Ali'nin yazacağı manşet, döneme uygun ve doğru olması için aşağıdakilerden hangisi olmalıdır?</b>",
 ["“Muş ve Bitlis Ruslardan Geri Alındı!”", "“Mondros Ateşkes Antlaşması İmzalandı!”",
  "“Trablusgarp'ta İtalyanlara Karşı Savaş Başladı!”", "“Hareket Ordusu İstanbul'a Girdi!”"],
 "A", "Muş ve Bitlis Ağustos 1916'da geri alınmıştır.", "Ağustos 1916 = Muş ve Bitlis.", "Cevap: Muş ve Bitlis.",
 {"B": "1918'dedir.", "C": "1911'dedir.", "D": "1909'dadır."},
 beceri="kronolojik düşünme", mantik="H1", baglam=True))

# 12 Tip3k analoji önden yönetme · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, Conkbayırı'nda saldırıyı karargâhtan emir vererek değil, askerlerinin en önünde yürüyerek başlatmış; tehlikeyi askerleriyle birlikte göğüslemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu davranışına en çok benzemektedir?</b>",
 ["Bir itfaiye amirinin, yangın sırasında ekibine dışarıdan talimat vermekle yetinmeyip en önde binaya girerek kurtarma çalışmasını başlatması",
  "Bir itfaiye amirinin, yangın bölgesine gitmeden merkezden telefonla talimat vermesi",
  "Bir itfaiyecinin, yangın söndükten sonra olay yerine gelerek rapor hazırlaması",
  "Bir itfaiye amirinin, tehlikeli görevleri her zaman en deneyimsiz çalışanlarına vermesi"],
 "A", "Liderin tehlikede en önde olup ekibine örnek olması.", "Önde yürüyen komutan ↔ önde giren itfaiye amiri.", "Cevap: en önde binaya giren amir.",
 {"B": "Uzaktan yönetmedir.", "C": "Olay sonrası katılımdır.", "D": "Tehlikeyi başkalarına yüklemedir."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn iki eser · orta
b, hh = G.venn("I. eser", "II. eser", ["1908", "Almancadan çeviri"], ["?"], ["1918'de yayımlandı", "Kendi tecrübelerine dayanır"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "orta", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in iki eserine ait bazı bilgiler verilmiştir. I. eser Takımın Muharebe Talimi, II. eser Zabit ve Kumandan ile Hasbıhal'dir. Şemada iki eserin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Ordunun ve subayların yetiştirilmesine katkı sağlamak amacıyla hazırlanmış askerî eserler olması", "Savaş yıllarında yayımlanmış olması",
  "Yabancı dilden çevrilmiş olması", "Mustafa Kemal'in yalnızca kendi tecrübelerini anlatması"],
 "A", "İki eser de askerî eğitime yöneliktir.", "Ortak: askerî eğitim amacı.", "Cevap: ordunun yetiştirilmesine katkı.",
 {"B": "1908 savaş yılı değildir.", "C": "Hasbıhal çeviri değildir.", "D": "Takımın Muharebe Talimi çeviridir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 yer-olay eşleştirme · kolay
b, hh = G.eslestir([("I", "Bolayır"), ("II", "Conkbayırı"), ("III", "Derne"), ("IV", "Halep")],
                   [("a", "Trablusgarp'ta İtalyanlara karşı komutanlık"), ("b", "Balkan Savaşı'nda kolordu kurmaylığı"),
                    ("c", "1918'de kurulan savunma hattı"), ("d", "10 Ağustos 1915 taarruzu")], "Yer", "Olay")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "kolay", "şema",
 "Yukarıda bazı yerler ile Mustafa Kemal'in bu yerlerle ilgili askerî görevleri karışık olarak verilmiştir.\n\n<b>Yerler ile olaylar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-b, II-d, III-a, IV-c", "I-d, II-b, III-a, IV-c", "I-b, II-d, III-c, IV-a", "I-a, II-d, III-b, IV-c"],
 "A", "Bolayır Balkan Savaşı, Conkbayırı 10 Ağustos taarruzu, Derne Trablusgarp, Halep 1918 savunma hattı.", "I-b, II-d, III-a, IV-c.", "Cevap I-b, II-d, III-a, IV-c.",
 {"B": "Bolayır ile Conkbayırı karıştırılmış.", "C": "Derne ile Halep karıştırılmış.", "D": "Bolayır ile Derne karıştırılmış."},
 beceri="eşleştirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört yer, dört olay.")))

for n, hd in [(1, "B"), (3, "B"), (5, "B"), (9, "B"), (12, "D"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 10, S, eski=True)
