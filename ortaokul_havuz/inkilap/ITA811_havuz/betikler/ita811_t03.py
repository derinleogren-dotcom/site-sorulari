import sys; sys.path.insert(0, "/home/claude/fw/standart/araclar")
from hv import *
import gkit as G
from grafik import Grafik, Y_
KL = "ITA811/T03"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
S = []

# 1 sıralama · orta
b, h = G.olay_kartlari(["Kanun-i Esasi kabul edildi.", "III. Selim, Nizam-ı Cedid ordusunu kurdu.", "Tanzimat Fermanı ilan edildi.", "II. Mahmut, Yeniçeri Ocağı'nı kaldırdı."])
G.save(g / "1.svg", b, h)
S.append(Q(1, "görselli", "orta", "şema",
 "Osmanlı Devleti, Avrupa karşısında gerilediğini fark edince önce orduda, sonra yönetimde ve hukukta yenilikler yapmaya başladı. "
 "Bir öğrenci bu yeniliklerden bazılarını yukarıdaki kartlara yazmış, ancak kartları karışık sırayla dizmiştir.\n\n"
 "<b>Kartlardaki yeniliklerin eskiden yeniye doğru sıralanışı aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["II - IV - III - I", "IV - II - III - I", "II - III - IV - I", "II - IV - I - III"],
 "A", "Önce askerî (Nizam-ı Cedid 1793, Yeniçeri 1826), sonra yönetim-hukuk (Tanzimat 1839, Kanun-i Esasi 1876) yenilikleri yapılmıştır.",
 "II (1793) → IV (1826) → III (1839) → I (1876).", "Cevap A.",
 {"B": "Kronoloji: Nizam-ı Cedid Yeniçeri Ocağı'nın kaldırılmasından öncedir.",
  "C": "Kronoloji: Yeniçeri Ocağı Tanzimat'tan önce kaldırılmıştır.",
  "D": "Kronoloji: Tanzimat Kanun-i Esasi'den öncedir."},
 beceri="kronoloji", mantik="K7", cizim=ciz("olay kartları", "Tarihsiz 4 olay kartı I–IV."), gorsel="gorseller/1.svg"))

# 2 sütun grafiği (temsilî) · zor
gr = Grafik((0, 3), (0, 100), "Yıl", "Müslüman nüfusun oranı (%, temsilî)", yt=[(y, str(y)) for y in range(0, 101, 20)], W=320, H=225, altb=40)
for i, (k, v) in enumerate([("1844", 64), ("1897", 74), ("1914", 81)]):
    x = gr.X(i + .5) - 18
    gr.on += f'<rect x="{x:.1f}" y="{gr.Y(v):.1f}" width="36" height="{gr.b[3]-gr.Y(v):.1f}" fill="#f5cdc9" stroke="#c8201a" stroke-width="1"/>'
    gr.yazi += Y_(x + 18, gr.Y(v) - 5, f"%{v}", 10.5, kalin=True) + Y_(gr.X(i + .5), gr.b[3] + 14.5, k, 10.5)
open(g / "2.svg", "w").write(gr.svg("sütun grafiği").replace('<svg class="g"', '<svg xmlns="http://www.w3.org/2000/svg" class="g"', 1))
S.append(Q(2, "grafikli", "zor", "grafik",
 "Yukarıdaki temsilî grafikte, Osmanlı Devleti'nde Müslüman nüfusun toplam nüfus içindeki oranının yıllara göre değişimi gösterilmiştir. "
 "Bu dönemde Osmanlı Devleti Balkanlarda ve adalarda pek çok toprak kaybetmiş, bu bölgelerden Anadolu'ya büyük göçler yaşanmıştır.\n\n"
 "<b>Grafikteki değişim, aşağıdaki fikir akımlarından hangisinin etkisini yitirmesinde en çok rol oynamıştır?</b>",
 ["Batıcılık", "İslamcılık", "Türkçülük", "Osmanlıcılık"],
 "D", "Gayrimüslim toplulukların ayrılmasıyla bütün toplulukları birleştirmeyi amaçlayan Osmanlıcılık etkisini yitirmiştir.",
 "Müslüman oranı %64 → %81: gayrimüslim nüfusun yaşadığı topraklar elden çıkmıştır.",
 "Bütün tebaayı birleştirme hedefi anlamını yitirdi: Osmanlıcılık. Cevap D.",
 {"A": "Doğru ama ilgisiz: Batıcılık bir birlik temeli önermez; nüfus yapısıyla doğrudan ilgili değildir.",
  "B": "Ters ilişki: Müslüman oranının artması İslamcılığı bir süre güçlendirmiştir.",
  "C": "Ters ilişki: Türkçülük bu süreçte güç kazanmıştır."},
 beceri="grafik yorumlama", cizim=ciz("sütun grafiği", "1844 %64, 1897 %74, 1914 %81 (temsilî).", "grafik.py"), gorsel="gorseller/2.svg"))

# 3 kavram haritası · kolay
b, h = G.kavram("", ["Tanzimat döneminde ortaya çıktı.", "Din ve dil farkı gözetmez.",
                     "Bütün halkı ortak bir kimlikte birleştirmek ister.", "Balkan Savaşları'ndan sonra etkisini yitirdi."], merkez_q=True)
G.save(g / "3.svg", b, h)
S.append(Q(3, "görselli", "kolay", "şema",
 "19. yüzyılda Osmanlı aydınları, devletin dağılmasını önlemek için farklı fikirler ileri sürdüler. Bir öğrenci, bu fikir akımlarından "
 "birinin özelliklerini yukarıdaki kavram haritasında toplamış, ancak akımın adını merkezdeki kutuya yazmamıştır.\n\n"
 "<b>Kavram haritasının merkezine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Osmanlıcılık", "İslamcılık", "Türkçülük", "Batıcılık"],
 "A", "Osmanlıcılık, din ve dil ayrımı gözetmeden bütün halkı Osmanlı kimliğinde birleştirmeyi amaçlar.",
 "Din-dil farkı gözetmeme + ortak kimlik + Balkan Savaşları'yla çöküş.", "Akım Osmanlıcılıktır. Cevap A.",
 {"B": "Karıştırılan kavram: İslamcılık din birliğini esas alır.",
  "C": "Karıştırılan kavram: Türkçülük Balkan Savaşları'ndan sonra güçlenmiştir.",
  "D": "Karıştırılan kavram: Batıcılık bir birlik temeli değil, Batı'yı örnek alma önerisidir."},
 beceri="kavram tanıma", cizim=ciz("kavram haritası", "Merkez boş, 4 özellik."), gorsel="gorseller/3.svg"))

# 4 öncüllü metin · orta
S.append(Q(4, "öncüllü", "kolay", "metin",
 "1789'da Fransa'da halk, kralın sınırsız yetkilerine ve ayrıcalıklı sınıflara karşı ayaklandı. İhtilalden sonra yayımlanan İnsan ve "
 "Vatandaş Hakları Bildirisi'nde egemenliğin millete ait olduğu ve bütün insanların eşit haklarla doğduğu ilan edildi. Bu fikirler, "
 "Napolyon'un savaşlarıyla kısa sürede bütün Avrupa'ya yayıldı.\n\n"
 "Buna göre,\nI. Avrupa'da kralların sınırsız yetkilerine dayanan yönetimler sarsılmaya başlamıştır.\n"
 "II. Avrupa devletleri ham madde bulmak için sömürge yarışına girmiştir.\n"
 "III. Aynı dili ve kültürü paylaşan toplulukların kendi devletlerini kurma isteği güçlenmiştir.\n\n"
 "<b>yargılarından hangileri Fransız İhtilali'nin Avrupa'daki sonuçları arasında gösterilebilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 "C", "Fransız İhtilali mutlak monarşileri sarsmış, milliyetçiliği yaymıştır; sömürgecilik Sanayi İnkılabı'nın sonucudur.",
 "Egemenlik millete ait → mutlak yönetim sarsıldı (I). Milliyetçilik → ulus devlet (III, alan bilgisi). Sömürge → Sanayi (II).",
 "I ve III. Cevap C.",
 {"A": "Eksik adım: Milliyetçiliğin de İhtilal'in sonucu olduğu bilinmiyor.",
  "B": "Karıştırılan kavram: Sömürge yarışı Sanayi İnkılabı'na bağlıdır.",
  "D": "Karıştırılan kavram: II yanlıştır; I göz ardı edilmiş."}, kok_tipi="öncüllü"))

# 5 bağlam + uzun şıklı · zor
S.append(Q(5, "bağlam + uzun şıklı", "zor", "metin",
 "1856 yılının Şubat ayında İstanbul'da yayımlanan bir gazetede şu haber yer almıştır: “Kırım Savaşı'nı sona erdirecek barış görüşmeleri "
 "Paris'te başlamak üzereyken Padişahımız, Hristiyan ve Yahudi tebaanın devlet memurluklarına girebileceğini, askerlik ve vergi işlerinde "
 "Müslümanlarla aynı haklara sahip olacağını ve kendi okullarını, kiliselerini serbestçe açabileceğini bildiren yeni bir ferman yayımladı.”\n\n"
 "<b>Bu fermanın, barış görüşmeleri başlamadan hemen önce ilan edilmesinin temel amacı aşağıdakilerden hangisidir?</b>",
 ["Gayrimüslimlere geniş haklar tanıyarak Avrupa devletlerinin bu toplulukları bahane edip Osmanlı'nın iç işlerine karışmasını önlemek",
  "Halkın seçtiği temsilcilerden oluşan bir meclis kurarak padişahın yetkilerini anayasa ile sınırlandırmak ve meşrutiyete geçmek",
  "Avrupa'dan alınan dış borçları ödeyebilmek için yabancı alacaklılara bazı vergileri doğrudan toplama yetkisi vermek",
  "Kırım Savaşı'nda Osmanlı'ya karşı savaşan devletlerle ittifak kurarak Rusya'ya karşı yeni bir cephe oluşturmak"],
 "A", "Islahat Fermanı, Avrupa'nın azınlıklar bahanesiyle iç işlere karışmasını önlemek için Paris Konferansı öncesinde ilan edilmiştir.",
 "Zamanlama: Paris barış görüşmeleri. İçerik: gayrimüslimlere haklar.", "Amaç Avrupa müdahalesini önlemektir. Cevap A.",
 {"B": "Karıştırılan kavram: Meclis ve anayasa 1876 Kanun-i Esasi ile gelmiştir.",
  "C": "Karıştırılan kavram: Vergi toplama yetkisi Düyun-ı Umumiye'ye (1881) aittir.",
  "D": "Tarih yanılgısı: Kırım Savaşı'nda İngiltere ve Fransa Osmanlı'nın yanında, Rusya karşısındaydı."},
 baglam=True, beceri="çıkarım"))

# 6 harita · orta
b64, ih = gemini_img("/mnt/project-files/gemini_kuyruk/inkilap/ITA811_LGS_11.png", 750)
L = [("#f4a6a6", "İngiltere"), ("#9cc3f0", "Fransa"), ("#c8b8a0", "Almanya"), ("#f6c08a", "Belçika"), ("#a8d8a0", "Portekiz"),
     ("#c9b3e6", "İtalya"), ("#f3e38a", "İspanya"), ("#ffffff", "Bağımsız devlet")]
leg = "".join(f'<rect x="770" y="{560+i*52}" width="40" height="34" fill="{c}" stroke="#333" stroke-width="{3.5 if n.startswith("Bağ") else 1.2}"/>'
              f'<text x="822" y="{588+i*52}" font-size="34" fill="#1d2a33">{n}</text>' for i, (c, n) in enumerate(L))
body = (f'<image href="data:image/jpeg;base64,{b64}" x="0" y="0" width="750" height="{ih}"/>'
        '<rect x="785" y="20" width="290" height="70" rx="8" fill="#fff" stroke="#5e0f22" stroke-width="2.5"/>'
        '<text x="930" y="68" font-size="42" font-weight="bold" fill="#5e0f22" text-anchor="middle">Afrika (1914)</text>'
        + leg + isaret(215, 235, "I", 40, 38) + isaret(372, 258, "II", 40, 38) + isaret(492, 268, "III", 40, 34))
open(g / "6.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1110 {ih}" font-family="Arial, Helvetica, sans-serif"><rect width="1110" height="{ih}" fill="#fff"/>{body}</svg>')
S.append(Q(6, "görselli", "orta", "şema",
 "Yukarıdaki haritada Afrika'nın 1914 yılındaki siyasi durumu gösterilmiştir. Haritada numaralandırılan üç bölge, 19. yüzyılın başında "
 "Osmanlı Devleti'ne bağlıydı; ancak sömürge yarışı sırasında birer birer Avrupa devletlerinin eline geçti.\n\n"
 "<b>Haritaya göre numaralandırılan bölgeleri 1914 yılında yöneten devletler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["I: Fransa · II: İtalya · III: İngiltere", "I: İngiltere · II: İtalya · III: Fransa",
  "I: Fransa · II: İngiltere · III: İtalya", "I: İtalya · II: Fransa · III: İngiltere"],
 "A", "Cezayir Fransa'nın, Trablusgarp İtalya'nın, Mısır İngiltere'nin eline geçmiştir.",
 "Renkler: I mavi (Fransa), II mor (İtalya), III pembe (İngiltere).", "Cevap A.",
 {"B": "Veri okuma: I ve III'ün renkleri karıştırılmış.", "C": "Veri okuma: II ve III'ün renkleri karıştırılmış.",
  "D": "Veri okuma: I ve II'nin renkleri karıştırılmış."},
 beceri="harita okuma", cizim=ciz("tarihî harita", "Afrika 1914 (Gemini, yazısız) + lejant + I Cezayir, II Trablusgarp, III Mısır işaretleri.",
 "Gemini (yazısız) + Claude vektör etiket"), gorsel="gorseller/6.svg"))

# 7 görüş kartları · zor
b, h = G.kartlar([("Ali", "Devletin kurtuluşu için Avrupa'nın bilimini, tekniğini, kurumlarını ve yaşam tarzını bir bütün olarak almalıyız.", 0),
                  ("Ece", "Avrupa'nın yalnızca bilim ve tekniğini almalı, kendi inancımızı ve geleneklerimizi korumalıyız.", 1),
                  ("Kaan", "Dünyanın her yerindeki Müslümanlar halifenin çevresinde birleşirse devlet yeniden güçlenir.", 2)])
G.save(g / "7.svg", b, h)
S.append(Q(7, "bağlam", "zor", "şema",
 "Bir tarih dersinde öğrenciler, 20. yüzyılın başında İstanbul'da toplanan bir grup aydını canlandırıyor. Her öğrenci, canlandırdığı aydının "
 "“Devlet nasıl kurtulur?” sorusuna verdiği cevabı yukarıdaki kartlarda olduğu gibi sınıfa anlatıyor.\n\n"
 "<b>Buna göre hangi öğrencinin canlandırdığı aydın Batıcılık akımını savunmaktadır?</b>",
 ["Yalnız Ali", "Yalnız Ece", "Ali ve Ece", "Ece ve Kaan"],
 "A", "Batıcılar Batı medeniyetinin bir bütün olarak alınmasını savunur; İslamcılar yalnız bilim ve tekniğin alınmasını ister.",
 "Ali: bütün olarak al → Batıcılık. Ece: yalnızca bilim-teknik → İslamcı görüş. Kaan: halife etrafında birlik → İslamcılık.",
 "Yalnız Ali Batıcıdır. Cevap A.",
 {"B": "Kavram yanılgısı: Batı'dan bir şey almak isteyen herkes Batıcı sanılmış; Ece yalnız bilim-teknik istiyor.",
  "C": "Kavram yanılgısı: Ece'nin görüşü İslamcıların 'bilim ve teknik alınsın' görüşüdür.",
  "D": "Karıştırılan kavram: Kaan İslamcılığı savunur."},
 baglam=True, beceri="kavram ilişkilendirme", cizim=ciz("görüş kartları", "Üç vektör öğrenci ve konuşma balonları."), gorsel="gorseller/7.svg"))

# 8 akış · orta
b, h = G.akis(["Sanayi İnkılabı ile Avrupa'da fabrika sayısı hızla arttı.", "Fabrikalar için ucuz ham maddeye ve yeni pazarlara ihtiyaç duyuldu.",
               "Avrupa devletleri Afrika'yı paylaşmak için yarışa girdi.", "?"])
G.save(g / "8.svg", b, h)
S.append(Q(8, "görselli", "orta", "şema",
 "Yukarıdaki akış şemasında Avrupa'daki ekonomik gelişmelerin Osmanlı Devleti'ne nasıl yansıdığı gösterilmek istenmiş, ancak son basamak boş bırakılmıştır.\n\n"
 "<b>Akış şemasındaki “?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Sırplar, milliyetçilik fikrinin etkisiyle Osmanlı'ya karşı ayaklandı.", "Osmanlı Devleti, Islahat Fermanı ile gayrimüslimlere yeni haklar tanıdı.",
  "İtalya, Osmanlı Devleti'nin elindeki Trablusgarp'ı işgal etti.", "Yunanistan, Osmanlı Devleti'nden ayrılarak bağımsızlığını kazandı."],
 "C", "Sömürgecilik, Osmanlı'nın Kuzey Afrika topraklarını kaybetmesine yol açmıştır.",
 "Şema: sanayi → ham madde/pazar → Afrika'nın paylaşılması → Osmanlı'nın Afrika toprağı kaybı.", "Trablusgarp'ın işgali. Cevap C.",
 {"A": "Karıştırılan kavram: Sırp isyanı milliyetçiliğin (Fransız İhtilali) sonucudur.",
  "B": "Doğru ama ilgisiz: Islahat Fermanı bir iç düzenlemedir, sömürge yarışının sonucu değildir.",
  "D": "Karıştırılan kavram: Yunan bağımsızlığı milliyetçiliğin sonucudur ve Afrika'yla ilgisi yoktur."},
 beceri="neden-sonuç", cizim=ciz("akış şeması", "4 basamak; son basamak boş."), gorsel="gorseller/8.svg"))

# 9 tablo öncüllü · kolay
S.append(Q(9, "öncüllü", "kolay", "tablo",
 "Bir öğrenci, Osmanlı Devleti'nin son döneminde ortaya çıkan fikir akımlarını ve bu akımları savunan bazı aydınları tabloda eşleştirmiştir.\n\n"
 "<b>Tablodaki eşleştirmelerden hangileri doğrudur?</b>",
 ["I ve II", "I ve III", "II ve III", "I, II ve III"],
 "B", "Ziya Gökalp Türkçülüğün, Mehmet Akif İslamcılığın, Abdullah Cevdet Batıcılığın temsilcisidir.",
 "I doğru. II yanlış: Ziya Gökalp Türkçüdür. III doğru.", "I ve III doğrudur. Cevap B.",
 {"A": "Karıştırılan kavram: Ziya Gökalp Batıcı sanılmış.", "C": "Karıştırılan kavram: II yanlıştır; I göz ardı edilmiş.",
  "D": "Karıştırılan kavram: II yanlıştır."}, beceri="eşleştirme", kok_tipi="öncüllü",
 tablo={"baslik": ["", "Fikir akımı", "Temsilcisi"],
        "satirlar": [["I", "İslamcılık", "Mehmet Akif Ersoy"], ["II", "Batıcılık", "Ziya Gökalp"], ["III", "Batıcılık", "Abdullah Cevdet"]]}))

# 10 resim (Gemini) · orta
S.append(Q(10, "görselli", "orta", "resim",
 "Yukarıdaki görselde 19. yüzyılın ortalarında Avrupa'da bir sanayi şehri canlandırılmıştır. Bu dönemde köylerden şehirlere iş bulmak "
 "için büyük göçler yaşanmıştır.\n\n<b>Görselden ve verilen bilgiden hareketle aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Fabrikaların çevresinde kalabalık işçi mahalleleri oluşmuştur.", "Üretimde insan ve hayvan gücünün yerini makine gücü almaya başlamıştır.",
  "Şehirlerde nüfus artmış, çevre ve sağlık sorunları ortaya çıkmıştır.", "Avrupa'da tarım yeniden ekonominin tek kaynağı hâline gelmiştir."],
 "D", "Sanayi İnkılabı şehirleşmeyi, işçi sınıfını ve makineleşmeyi getirmiştir.",
 "Görsel: bacalı fabrikalar, duman, sıkışık işçi evleri, kalabalık.", "Tarım tek kaynak olmamış, sanayi öne çıkmıştır. Cevap D.",
 {"A": "Doğru yargı: görseldeki işçi evleri.", "B": "Doğru yargı: buharlı makine ve fabrika bacaları.", "C": "Doğru yargı: duman ve kalabalık."},
 kok_tipi="olumsuz", beceri="görsel yorumlama",
 cizim=ciz("resim", "19. yy Avrupa sanayi şehri: bacalı fabrikalar, duman, sıkışık işçi evleri, işe giden kalabalık. Kaynak istem: gemini_kuyruk/inkilap/ITA811_T03_10.txt",
 "Gemini (yazısız)", durum="bekliyor"), gorsel="gorseller/10.svg"))

# 11 hata bulma · orta
b, h = G.numarali("Osmanlı'nın son döneminde kadınlar (Selin'in notları)", ["1858'de İstanbul'da ilk kız rüştiyesi açıldı.",
    "1870'te kız öğretmen yetiştirmek için Darülmuallimat kuruldu.", "1890'lardan itibaren kadınlar için çıkarılan dergilerin sayısı arttı.",
    "1908'de kadınlar Meclis-i Mebusan seçimlerinde oy kullanmaya başladı."])
G.save(g / "11.svg", b, h)
S.append(Q(11, "görselli", "orta", "şema",
 "Selin, Osmanlı Devleti'nin son döneminde Batılılaşma hareketlerinin kadınların hayatına yansımalarını araştırmış ve yukarıdaki notları "
 "hazırlamıştır. Öğretmeni, notlardan birinin bu döneme ait olmadığını söylemiştir.\n\n"
 "<b>Selin'in notlarındaki numaralı bilgilerden hangisi hatalıdır?</b>",
 ["1", "2", "3", "4"],
 "D", "Batılılaşmayla kadınların eğitim ve sosyal hayattaki yeri genişlemiş; siyasi haklar Cumhuriyet döneminde (1930-1934) verilmiştir.",
 "1, 2, 3 Osmanlı dönemine ait doğru bilgiler. 4: Kadınlar seçme hakkını 1930'da (yerel) ve 1934'te (milletvekili) almıştır.", "Cevap D.",
 {"A": "Kavram yanılgısı: Kız rüştiyesinin 1858'de açıldığı bilinmiyor.",
  "B": "Kavram yanılgısı: Darülmuallimatın kız öğretmen okulu olduğu bilinmiyor.",
  "C": "Kavram yanılgısı: Kadın dergilerinin Osmanlı döneminde çıktığı bilinmiyor."},
 beceri="hata bulma", mantik="K10", cizim=ciz("numaralı not kartı", "Başlık + 4 numaralı bilgi."), gorsel="gorseller/11.svg"))

# 12 iki kaynaklı şema · zor
o = ""
o += G.tbox(10, 8, 180, "Fransız İhtilali", G.PAL[1], G.PAL_K[1], 15, True, minh=34)[0]
o += G.tbox(210, 8, 180, "Sanayi İnkılabı", G.PAL[3], G.PAL_K[3], 15, True, minh=34)[0]
o += G.text(200, 74, "Osmanlı Devleti'ne etkileri", 15, G.KOYU, True)
ef = ["1. Azınlıklar bağımsızlık için ayaklandı.", "2. El tezgâhları ve küçük atölyeler kapandı.",
      "3. Meşrutiyet ve hürriyet fikirleri aydınlar arasında yayıldı.", "4. Osmanlı, ham madde satıp hazır mal alan bir ülke oldu."]
y = 86
for e in ef:
    bb, hh = G.tbox(10, y, 380, e, "#fff", G.KONTUR, 14); o += bb; y += hh + 8
G.save(g / "12.svg", o, y + 4)
S.append(Q(12, "görselli", "zor", "şema",
 "Yukarıdaki şemada Avrupa'da yaşanan iki büyük gelişme ile bu gelişmelerin Osmanlı Devleti'ne olan bazı etkileri numaralandırılarak "
 "verilmiştir. Öğretmen, öğrencilerden her etkiyi doğru gelişmeyle eşleştirmelerini istemiştir.\n\n"
 "<b>Buna göre numaralandırılmış etkilerden hangileri Fransız İhtilali ile ilişkilendirilmelidir?</b>",
 ["1 ve 2", "1 ve 3", "2 ve 4", "3 ve 4"],
 "B", "Fransız İhtilali siyasi (milliyetçilik, meşrutiyet, hürriyet), Sanayi İnkılabı ekonomik sonuçlar doğurmuştur.",
 "1 milliyetçilik, 3 hürriyet ve meşrutiyet → Fransız İhtilali. 2 ve 4 → Sanayi İnkılabı.", "1 ve 3. Cevap B.",
 {"A": "Karıştırılan kavram: 2 ekonomik bir sonuçtur.", "C": "Ters ilişki: 2 ve 4 Sanayi İnkılabı'nın etkileridir.",
  "D": "Karıştırılan kavram: 4 ekonomik bir sonuçtur."}, beceri="sınıflama",
 cizim=ciz("şema", "İki başlık kutusu, numaralı dört etki."), gorsel="gorseller/12.svg"))

# 13 metin · olumsuz · kolay
S.append(Q(13, "bağlam", "kolay", "metin",
 "23 Aralık 1876'da İstanbul'da toplar atılarak Osmanlı Devleti'nin ilk anayasası olan Kanun-i Esasi'nin ilan edildiği duyuruldu. "
 "Anayasaya göre halkın seçtiği temsilcilerden oluşan Meclis-i Mebusan ile padişahın atadığı üyelerden oluşan Meclis-i Âyan birlikte "
 "çalışacaktı. Padişah ise meclisi açma, kapatma ve kanunları onaylama yetkisini elinde tutuyordu.\n\n"
 "<b>Bu metne göre Kanun-i Esasi ile ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Halk, seçtiği temsilciler aracılığıyla yönetime katılmıştır.", "Osmanlı Devleti'nde ilk kez anayasalı bir düzene geçilmiştir.",
  "Meclis, iki ayrı bölümden oluşmuştur.", "Padişahın bütün yetkileri meclise devredilmiştir."],
 "D", "I. Meşrutiyet'te padişah geniş yetkilerini korumuştur.",
 "Padişah meclisi açma-kapama ve kanun onaylama yetkisini elinde tutuyor.", "D söylenemez. Cevap D.",
 {"A": "Doğru yargı: Meclis-i Mebusan seçimle oluşur.", "B": "Doğru yargı: 'ilk anayasası'.",
  "C": "Doğru yargı: Mebusan ve Âyan."}, kok_tipi="olumsuz", baglam=True, beceri="metin yorumlama"))

for n, h in [(10, "C"), (5, "B"), (3, "B")]: tasi(S[n-1], h)
M = {2: "K2", 3: "K8", 4: "K1", 5: "K2", 6: "K6", 7: "K13", 8: "K8", 9: "K1", 10: "K3", 12: "K6", 13: "K3"}
for q in S: q.setdefault("mantik", M.get(q["no"]))
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 3, S, eski=True)
