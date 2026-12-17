import sys; sys.path.insert(0, "/home/claude/fw/standart/araclar")
from hv import *
import gkit as G
from grafik import Grafik, Y_
KL = "ITA811/T07"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
S = []

# 1 K8 kavram · kolay
b, h = G.kavram("", ["En önemli temsilcisi Ziya Gökalp'tir.", "Türk dilini, tarihini ve kültürünü öne çıkarır.",
                     "Balkan Savaşları'ndan sonra güç kazandı.", "Cumhuriyet'in kuruluşunda etkili oldu."], merkez_q=True)
G.save(g / "1.svg", b, h)
S.append(Q(1, "görselli", "kolay", "şema",
 "Osmanlı Devleti'nin son döneminde ortaya çıkan fikir akımlarından birinin özellikleri yukarıdaki kavram haritasında verilmiş, akımın adı ise yazılmamıştır.\n\n"
 "<b>Kavram haritasının merkezine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Türkçülük", "Osmanlıcılık", "İslamcılık", "Batıcılık"],
 "A", "Türkçülük, Ziya Gökalp'in öncülüğünde Türk kimliğini esas alan ve Balkan Savaşları'ndan sonra güçlenen akımdır.",
 "Ziya Gökalp + Türk dili ve tarihi + Balkan Savaşları sonrası.", "Cevap A.",
 {"B": "Karıştırılan kavram: Osmanlıcılık Balkan Savaşları'yla zayıflamıştır.",
  "C": "Karıştırılan kavram: İslamcılık din birliğini esas alır.", "D": "Karıştırılan kavram: Batıcılık Batı'yı örnek almayı önerir."},
 beceri="kavram tanıma", mantik="K8", cizim=ciz("kavram haritası", "Merkez boş."), gorsel="gorseller/1.svg"))

# 2 K6 eşleştirme · orta
b, h = G.eslestir([("I", "Osmanlıcılık"), ("II", "İslamcılık"), ("III", "Türkçülük")],
                  [("a", "Bazı Müslüman toplulukların Osmanlı'ya karşı ayaklanmasıyla zayıfladı."),
                   ("b", "Cumhuriyet döneminde milliyetçilik ilkesinin temelini oluşturdu."),
                   ("c", "Balkan Savaşları'nda Hristiyan toplulukların ayrılmasıyla etkisini yitirdi.")], "Fikir akımı", "Gelişme")
G.save(g / "2.svg", b, h)
S.append(Q(2, "görselli", "orta", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'nin son döneminde ortaya çıkan üç fikir akımı ve bu akımların geçirdiği gelişmeler karışık olarak verilmiştir.\n\n"
 "<b>Fikir akımları ile gelişmelerin doğru eşleştirilmesi aşağıdakilerin hangisinde verilmiştir?</b>",
 ["I-a, II-c, III-b", "I-c, II-b, III-a", "I-b, II-a, III-c", "I-c, II-a, III-b"],
 "D", "Osmanlıcılık Balkan Savaşları, İslamcılık Müslüman toplulukların isyanlarıyla zayıflamış; Türkçülük Cumhuriyet'e temel olmuştur.",
 "I-c, II-a, III-b.", "Cevap D.",
 {"A": "Karıştırılan kavram: Osmanlıcılık ile İslamcılığın zayıflama nedenleri karıştırılmış.",
  "B": "Karıştırılan kavram: İslamcılık ile Türkçülük karıştırılmış.", "C": "Karıştırılan kavram: Üç eşleştirme de kaydırılmış."},
 beceri="eşleştirme", mantik="K6", cizim=ciz("eşleştirme şeması", "Akım ve gelişme kutuları."), gorsel="gorseller/2.svg"))

# 3 K2 grafik · zor
gr = Grafik((0, 5), (0, 5), "Yıl", "Kanaldan geçen gemi (bin, temsilî)", yt=[(y, str(y)) for y in range(0, 6, 1)], W=330, H=225, altb=40)
gr.egri([(0.5, 0.5), (1.5, 2), (2.5, 3.4), (3.5, 3.5), (4.5, 4.5)], "mavi", isaret="daire")
for i, k in enumerate(["1870", "1880", "1890", "1900", "1910"]): gr.yazi += Y_(gr.X(i + .5), gr.b[3] + 14.5, k, 10.5)
open(g / "3.svg", "w").write(gr.svg("çizgi grafiği").replace('<svg class="g"', '<svg xmlns="http://www.w3.org/2000/svg" class="g"', 1))
S.append(Q(3, "grafikli", "zor", "grafik",
 "1869'da açılan Süveyş Kanalı, Akdeniz'i Kızıldeniz'e bağlayarak Avrupa ile Asya arasındaki deniz yolunu binlerce kilometre kısalttı. Yukarıdaki "
 "temsilî grafikte kanaldan geçen gemi sayısının değişimi gösterilmiştir. Bu gemilerin yaklaşık üçte ikisi İngiliz bayrağı taşıyordu.\n\n"
 "Bir öğrenci bu bilgilerden yola çıkarak “İngiltere, 1882'de Mısır'ı Hindistan yolunu korumak için işgal etti.” sonucuna varmıştır.\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için verilen bilgilere ek olarak aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Süveyş Kanalı'nın yapımında Fransız mühendislerin çalıştığını", "Hindistan'ın bu dönemde İngiltere'nin sömürgesi olduğunu",
  "Almanya'nın Osmanlı topraklarında Bağdat Demiryolu'nu yaptığını", "Rusya'nın Balkanlarda Panslavizm politikası izlediğini"],
 "B", "İngiltere, sömürgesi Hindistan'a giden yolun güvenliği için Süveyş Kanalı'nı ve Mısır'ı denetim altına almıştır.",
 "Gemi trafiği artıyor, çoğu İngiliz; Hindistan İngiliz sömürgesi bilinirse kanalın Hindistan yolu olduğu anlaşılır.", "Cevap B.",
 {"A": "Doğru ama ilgisiz: Kanalı kimin yaptığı İngiltere'nin amacını açıklamaz.", "C": "Doğru ama ilgisiz: Almanya'nın projesi İngiltere'nin Mısır'ı işgalini açıklamaz.",
  "D": "Doğru ama ilgisiz: Rusya'nın Balkan politikası Mısır'la ilgili değildir."}, beceri="varsayım", mantik="Tip3c",
 cizim=ciz("çizgi grafiği", "1870 0,5 → 1910 4,5 (temsilî).", "grafik.py"), gorsel="gorseller/3.svg"))

# 4 K1 · orta
S.append(Q(4, "öncüllü", "orta", "metin",
 "1877-1878 Osmanlı-Rus Savaşı'ndan sonra toplanan Berlin Kongresi'nde şu kararlar alınmıştır:\n"
 "• Sırbistan, Karadağ ve Romanya bağımsız olacaktır.\n• Bulgaristan, Osmanlı'ya bağlı bir prenslik olacaktır.\n"
 "• Bosna-Hersek'in yönetimi Avusturya-Macaristan'a bırakılacaktır.\n• Kars, Ardahan ve Batum Rusya'ya verilecektir.\n\n"
 "Buna göre,\nI. Balkan topluluklarının milliyetçilik mücadelesi önemli bir sonuç almıştır.\n"
 "II. Osmanlı Devleti'nin Balkanlardaki toprakları genişlemiştir.\n"
 "III. Savaşa katılmayan Avrupa devletleri de Osmanlı topraklarının paylaşılmasından pay almıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 "C", "Berlin Antlaşması Balkan milliyetçiliğine bağımsızlık getirmiş, Avrupa devletleri Osmanlı topraklarını paylaşmıştır.",
 "Üç bağımsız devlet → I. Avusturya-Macaristan savaşmadan Bosna-Hersek'i aldı → III. Osmanlı toprak kaybetti → II Y.", "Cevap C.",
 {"A": "Eksik adım: Avusturya-Macaristan'ın savaşmadan toprak aldığı görülmemiş.", "B": "Ters ilişki: Osmanlı toprak kaybetmiştir.",
  "D": "Ters ilişki: II yanlıştır."}, kok_tipi="öncüllü", mantik="K1"))

# 5 K12 · zor
b, h = G.agac(["Osmanlıcılık, en çok Tanzimat döneminde etkili olmuştur.",
               "İslamcılık, Balkan Savaşları'nda Hristiyan toplulukların ayrılmasıyla etkisini yitirmiştir.",
               "Türkçülüğün en önemli temsilcisi Ziya Gökalp'tir."])
G.save(g / "5.svg", b, h)
S.append(Q(5, "görselli", "zor", "şema",
 "Yukarıdaki etkinlikte Osmanlı Devleti'nin son dönemindeki fikir akımlarıyla ilgili üç yargı (Y1, Y2, Y3) verilmiştir. Öğrenci her yargıyı "
 "doğru (D) ya da yanlış (Y) olarak değerlendirip okları izleyerek bir çıkışa ulaşacaktır.\n\n"
 "<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "3", "7"],
 "C", "Balkan Savaşları Osmanlıcılığı zayıflatmıştır; İslamcılık Müslüman toplulukların isyanlarıyla zayıflamıştır.",
 "Y1 D → Y2 Y → Y3 D → 3. çıkış.", "Cevap C.",
 {"A": "Karıştırılan kavram: Balkan Savaşları'nın zayıflattığı akım İslamcılık sanılmış.",
  "B": "Kavram yanılgısı: Y2 doğru, Y3 yanlış sanılmış.", "D": "Kronoloji: Osmanlıcılığın Tanzimat'la doğduğu bilinmiyor."},
 beceri="değerlendirme", mantik="K12", cizim=ciz("dallanmış ağaç", "Y1–Y3 ve 8 çıkış."), gorsel="gorseller/5.svg"))

# 6 K9 tablo · orta
S.append(Q(6, "öncüllü", "orta", "tablo",
 "Öğretmen, Sanayi İnkılabı'nın sonuçlarıyla ilgili üç yargı yazmış; Can da her yargıyı doğru (D) ya da yanlış (Y) olarak işaretlemiştir.\n\n"
 "<b>Can hangi yargılarda yanlış işaretleme yapmıştır?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "D", "Sanayi İnkılabı şehirleşmeyi ve burjuvayı güçlendirmiş, Osmanlı el tezgâhlarını geriletmiştir.",
 "I doğru, Can D → doğru. II doğru, Can Y → hatalı. III yanlış, Can D → hatalı.", "Cevap D.",
 {"A": "Kavram yanılgısı: I doğru işaretlenmiştir.", "B": "Eksik adım: Burjuvanın güçlendiği bilinmiyor.",
  "C": "Kavram yanılgısı: I doğru işaretlenmiş, III gözden kaçmıştır."}, beceri="değerlendirme", mantik="K9",
 tablo={"baslik": ["", "Yargı", "Can'ın işareti"],
        "satirlar": [["I", "Avrupa'da köyden şehre göç artmış, şehir nüfusu büyümüştür.", "D"],
                     ["II", "Fabrika sahibi ve tüccarlardan oluşan burjuva sınıfı güçlenmiştir.", "Y"],
                     ["III", "Osmanlı Devleti'ndeki el tezgâhları ve küçük atölyeler gelişmiştir.", "D"]]}))

# 7 K10 · kolay
b, h = G.numarali("Fransız İhtilali'nin Osmanlı'ya yansımaları (Ayşe'nin notları)", ["Eşitlik fikri: Tanzimat'la herkes kanun önünde eşit sayıldı.",
    "Hürriyet fikri: Genç Osmanlılar gazetelerde hürriyeti savundu.", "Millî egemenlik fikri: Kanun-i Esasi ile seçilmiş meclis açıldı.",
    "Milliyetçilik fikri: Osmanlı Devleti Balkanlarda yeni topraklar kazandı."])
G.save(g / "7.svg", b, h)
S.append(Q(7, "görselli", "kolay", "şema",
 "Ayşe, Fransız İhtilali ile yayılan fikirlerin Osmanlı Devleti'ne yansımalarını yukarıdaki gibi not etmiştir. Öğretmeni notlardan birinin hatalı olduğunu söylemiştir.\n\n"
 "<b>Ayşe'nin notlarındaki numaralı bilgilerden hangisi hatalıdır?</b>",
 ["1", "2", "3", "4"],
 "D", "Milliyetçilik Osmanlı'da isyanlara ve toprak kayıplarına yol açmıştır.",
 "4: milliyetçilik toprak kaybettirmiştir.", "Cevap D.",
 {"A": "Kavram yanılgısı: Tanzimat'ın eşitlik ilkesi bilinmiyor.", "B": "Kavram yanılgısı: Genç Osmanlıların hürriyet savunusu bilinmiyor.",
  "C": "Kavram yanılgısı: Seçilmiş meclisin millî egemenlikle ilişkisi bilinmiyor."}, beceri="hata bulma", mantik="K10",
 cizim=ciz("numaralı not kartı", "Başlık + 4 bilgi."), gorsel="gorseller/7.svg"))

# 8 K5 · zor
S.append(Q(8, "bağlam", "zor", "metin",
 "19. yüzyılın sonlarında İngiliz, Fransız ve Alman şirketleri Osmanlı topraklarında İzmir-Aydın, İstanbul-Ankara gibi demiryolu hatları inşa etti. "
 "Bu hatlar çoğunlukla verimli tarım bölgelerini limanlara bağlıyordu. Şirketlere hattın her iki yanındaki madenleri işletme hakkı da verildi.\n\n"
 "<b>Bu demiryollarının, Anadolu'dan Avrupa'ya ham madde taşınması ile Avrupa mallarının Anadolu'nun iç bölgelerine ulaşması üzerindeki etkisi hangisinde doğru verilmiştir?</b>",
 ["Ham madde taşınması: Kolaylaştı · Avrupa mallarının ulaşması: Kolaylaştı", "Ham madde taşınması: Kolaylaştı · Avrupa mallarının ulaşması: Zorlaştı",
  "Ham madde taşınması: Zorlaştı · Avrupa mallarının ulaşması: Kolaylaştı", "Ham madde taşınması: Zorlaştı · Avrupa mallarının ulaşması: Zorlaştı"],
 "A", "Yabancı demiryolları Anadolu'yu Avrupa'nın ham madde kaynağı ve pazarı hâline getirmeyi kolaylaştırmıştır.",
 "Tarım bölgesi ↔ liman: ham madde dışarı, mamul mal içeri iki yönde de kolay.", "Cevap A.",
 {"B": "Eksik adım: Hattın iki yönlü kullanıldığı görülmemiş.", "C": "Ters ilişki: Hatlar ham maddeyi limana taşımak için yapılmıştır.",
  "D": "Ters ilişki: Demiryolu ulaşımı kolaylaştırır."}, baglam=True, mantik="K5"))

# 9 K7 · orta
b, h = G.olay_kartlari(["Mısır, İngiltere tarafından işgal edildi.", "Trablusgarp, İtalya'ya bırakıldı.",
                        "Cezayir, Fransa tarafından işgal edildi.", "Tunus, Fransa'nın yönetimine girdi."])
G.save(g / "9.svg", b, h)
S.append(Q(9, "görselli", "orta", "şema",
 "Sanayileşen Avrupa devletlerinin sömürge yarışı, Osmanlı Devleti'nin Kuzey Afrika'daki topraklarını birer birer kaybetmesine yol açtı. "
 "Yukarıdaki kartlarda bu kayıplar karışık olarak verilmiştir.\n\n"
 "<b>Kartlardaki gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["III - I - IV - II", "III - IV - I - II", "IV - III - I - II", "III - IV - II - I"],
 "B", "Cezayir 1830, Tunus 1881, Mısır 1882, Trablusgarp 1912.",
 "III (1830) → IV (1881) → I (1882) → II (1912).", "Cevap B.",
 {"A": "Kronoloji: Tunus (1881) Mısır'dan (1882) öncedir.", "C": "Kronoloji: Cezayir en önce kaybedilmiştir.",
  "D": "Kronoloji: Trablusgarp en son kaybedilmiştir."}, beceri="kronoloji", mantik="K7",
 cizim=ciz("olay kartları", "Tarihsiz 4 kart."), gorsel="gorseller/9.svg"))

# 10 K3 akış · kolay
b, h = G.akis(["Osmanlı ordusu Avrupa ordularına karşı yenilgiler aldı.", "III. Selim, Avrupa tarzında Nizam-ı Cedid ordusunu kurdu.",
               "Yeniçeriler yeni orduya karşı çıktı.", "Kabakçı Mustafa İsyanı sonunda Nizam-ı Cedid kaldırıldı."])
G.save(g / "10.svg", b, h)
S.append(Q(10, "görselli", "kolay", "şema",
 "Yukarıdaki akış şemasında 18. yüzyılın sonunda Osmanlı Devleti'nde orduda yapılmak istenen bir yeniliğin hikâyesi verilmiştir.\n\n"
 "<b>Akış şemasına göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Yenilik ihtiyacı askerî başarısızlıklardan doğmuştur.", "Yeniliklerde Avrupa örnek alınmıştır.",
  "Yenilikler bazı çevrelerin direnciyle karşılaşmıştır.", "Nizam-ı Cedid ordusu Osmanlı'nın bütün savaşları kazanmasını sağlamıştır."],
 "D", "Osmanlı'da yenilik hareketleri askerî alanda başlamış, yeniçerilerin direnciyle karşılaşmıştır.",
 "Ordu kaldırılmış; zafer bilgisi yok.", "Cevap D.",
 {"A": "Doğru yargı: 1. basamak.", "B": "Doğru yargı: 2. basamak.", "C": "Doğru yargı: 3-4. basamak."},
 kok_tipi="olumsuz", beceri="çıkarım", mantik="K3", cizim=ciz("akış şeması", "4 basamak."), gorsel="gorseller/10.svg"))

# 11 K13 metin · orta
S.append(Q(11, "bağlam", "orta", "metin",
 "Öğretmen, 1876'da ilan edilen Kanun-i Esasi'yi tartışmaya açmış, üç öğrenci şu değerlendirmeleri yapmıştır:\n\n"
 "Ece: “Halk, ilk kez seçtiği temsilciler aracılığıyla yönetime katılmıştır.”\n"
 "Ali: “Kanun-i Esasi ile padişahın bütün yetkileri kaldırılmıştır.”\n"
 "Kaan: “Avrupa'daki anayasal gelişmeler ve hürriyet fikirleri bu anayasanın hazırlanmasında etkili olmuştur.”\n\n"
 "<b>Buna göre hangi öğrencilerin değerlendirmesi doğrudur?</b>",
 ["Yalnız Ece", "Ece ve Ali", "Ece ve Kaan", "Ali ve Kaan"],
 "C", "Kanun-i Esasi halkı yönetime katmış, ancak padişah geniş yetkilerini korumuştur.",
 "Ece D, Kaan D, Ali Y (padişah meclisi kapatma yetkisini kullanmıştır).", "Cevap C.",
 {"A": "Eksik adım: Avrupa etkisi görülmemiş.", "B": "Kavram yanılgısı: Padişahın yetkileri kaldırılmamıştır.",
  "D": "Kavram yanılgısı: Ali'nin hatalı değerlendirmesi doğru sanılmış."}, baglam=True, beceri="değerlendirme", mantik="K13"))

# 12 K2 uzun şıklı · zor
S.append(Q(12, "bağlam + uzun şıklı", "zor", "metin",
 "Türkçülük akımının en önemli temsilcisi Ziya Gökalp, Balkan Savaşları'ndan sonra yazdığı eserlerinde devletin kurtuluşu için “Türkleşmek, "
 "İslamlaşmak, Muasırlaşmak” formülünü önermiştir. Muasır, “çağdaş” demektir.\n\n<b>Ziya Gökalp'in bu formülle savunduğu görüş aşağıdakilerden hangisidir?</b>",
 ["Türk kimliğini temel alıp İslam'ın değerlerini korurken bilim ve teknikte çağdaş medeniyetin düzeyine ulaşmak gerektiğini savunmuştur.",
  "Din ve dil farkı gözetmeden Osmanlı topraklarındaki bütün toplulukları ortak bir Osmanlı kimliğinde birleştirmek gerektiğini savunmuştur.",
  "Avrupa'nın bilimini, tekniğini, kurumlarını ve yaşam tarzını hiçbir değişiklik yapmadan bir bütün olarak almak gerektiğini savunmuştur.",
  "Bütün Müslümanları halifenin çevresinde birleştirerek devletin Avrupa'ya karşı yeniden güçlenmesini sağlamak gerektiğini savunmuştur."],
 "A", "Gökalp'in formülü Türk kimliği, İslam ahlakı ve çağdaş medeniyeti birleştirir.",
 "Türkleşmek + İslamlaşmak + Muasırlaşmak = üç unsur birlikte.", "Cevap A.",
 {"B": "Karıştırılan kavram: Osmanlıcılık tanımı.", "C": "Karıştırılan kavram: Batıcılık tanımı.", "D": "Karıştırılan kavram: İslamcılık tanımı."},
 baglam=True, mantik="K2"))

# 13 resim · kolay
S.append(Q(13, "görselli", "kolay", "resim",
 "Yukarıdaki görselde 19. yüzyılın sonunda İzmir limanı canlandırılmıştır. Rıhtımda Anadolu'nun iç bölgelerinden gelen pamuk ve tütün çuvalları "
 "Avrupa gemilerine yüklenirken aynı gemilerden fabrikada dokunmuş kumaş topları indirilmektedir.\n\n"
 "<b>Görselde yansıtılan durum, Osmanlı ekonomisinin hangi özelliğini gösterir?</b>",
 ["Avrupa'ya ham madde satıp ondan işlenmiş mal alan bir pazar hâline geldiğini", "Avrupa'ya fabrika ürünleri satan bir sanayi ülkesi olduğunu",
  "Dış ticareti tamamen yasaklayıp kendi ürünleriyle yetindiğini", "Pamuk ve tütün üretimini bırakıp yalnızca kumaş ürettiğini"],
 "A", "Osmanlı, ham madde ihraç edip mamul mal ithal eden açık pazara dönüşmüştür.",
 "Çuvallar (ham madde) çıkıyor, kumaş (mamul) giriyor.", "Cevap A.",
 {"B": "Ters ilişki: Fabrika ürünü Avrupa'dan geliyor.", "C": "Ters ilişki: Görselde canlı bir dış ticaret var.",
  "D": "Ters ilişki: Pamuk ve tütün ihraç ediliyor."}, beceri="görsel yorumlama", mantik="K2",
 cizim=ciz("resim", "19. yy İzmir limanı: çuval yüklenen ve kumaş topu indirilen buharlı gemi. Kaynak istem: gemini_kuyruk/inkilap/ITA811_T07_13.txt",
 "Gemini (yazısız)", durum="bekliyor"), gorsel="gorseller/13.svg"))

for n, h in [(12, "B"), (13, "C"), (8, "A")]: tasi(S[n-1], h)
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 7, S, eski=True)
