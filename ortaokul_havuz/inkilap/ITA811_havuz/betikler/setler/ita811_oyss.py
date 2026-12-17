"""İTA.8.1.1 OYSS havuzunu 15 maddeye tamamlar (5-15). Mevcut 1-4 korunur."""
import json
P = "/home/claude/fw/ortaokul/inkilap/8_ITA811_Yazili/sorular.json"
d = json.load(open(P)); OC = d["sorular"][0]["ogrenme_ciktisi"]
eski = [q for q in d["sorular"] if q["no"] <= 4]

def M(no, zorluk, uyaran, kok, parts, ilke, sonuc, **ek):
    q = dict(zorluk=zorluk, uyaran=uyaran, kok_tipi="olumlu", kok=kok, parts=[dict(label=l, kok=k, puan=p, beklenen=b) for l, k, p, b in parts],
             ilke=ilke, sonuc=sonuc, ogrenme_ciktisi=OC, baglam=uyaran != "uyaransız", uyaranlar=[], surum=1, tur="açık uçlu", no=no)
    q["puan"] = sum(p["puan"] for p in q["parts"])
    q["beklenen"] = " ".join(f'{p["label"]}) {p["beklenen"]}' for p in q["parts"])
    q.update(ek); return q

Y = [
M(5, "kolay", "tablo", "Osmanlı aydınları, 19. yüzyılda devleti dağılmaktan kurtarmak için farklı fikirler ortaya attı. Aşağıdaki tabloda bu fikir akımlarının savunduğu görüşler verilmiş, akımların adları boş bırakılmıştır.\n\nTabloda boş bırakılan akım adlarını yazınız.",
  [("a", "Birinci satırdaki görüşü savunan fikir akımının adını yazınız.", 5, "Osmanlıcılık."),
   ("b", "İkinci satırdaki görüşü savunan fikir akımının adını yazınız.", 5, "İslamcılık (Ümmetçilik)."),
   ("c", "Üçüncü satırdaki görüşü savunan fikir akımının adını yazınız.", 5, "Türkçülük.")],
  "Osmanlıcılık, İslamcılık ve Türkçülük devleti dağılmaktan kurtarma amacıyla ortaya çıkmıştır.", "a) Osmanlıcılık b) İslamcılık c) Türkçülük",
  tablo=dict(baslik=["Fikir akımı", "Savunduğu görüş"], satirlar=[["a) ……………………", "Dil, din ve soy farkı gözetmeden devletteki bütün toplulukları eşit vatandaşlar olarak birleştirmek"],
             ["b) ……………………", "Bütün Müslümanları halifenin etrafında toplayarak devleti ayakta tutmak"], ["c) ……………………", "Devletin temeline Türk milletini koymak, Türklerin dil ve kültür birliğini sağlamak"]])),
M(6, "kolay", "resim", "Yukarıdaki haritada 1908 yılındaki Osmanlı toprakları üzerinde dört bölge numaralarla gösterilmiştir. Osmanlı Devleti, 1911-1913 yılları arasında yaptığı savaşlar sonunda bu bölgelerin bir kısmını kaybetti.\n\nHaritaya göre aşağıdaki soruları yanıtlayınız.",
  [("a", "I numaralı bölgenin Osmanlı Devleti'nden hangi savaş sonunda koptuğunu yazınız.", 5, "Trablusgarp Savaşı (1911-1912)."),
   ("b", "II numaralı bölgenin Osmanlı Devleti'nden hangi savaşlar sonunda koptuğunu yazınız.", 5, "Balkan Savaşları (I. Balkan Savaşı, 1912-1913)."),
   ("c", "Bu toprak kayıplarının ardından kaybedilen bölgelerdeki Türk ve Müslüman halkın yaşadığı bir sonucu yazınız.", 6, "Anadolu'ya ve İstanbul'a göç etmek zorunda kalmaları; yurtlarını, mallarını kaybetmeleri ya da baskıya uğramaları doğrultusundaki yanıtlar doğru kabul edilir.")],
  "1911-1913 savaşlarıyla Osmanlı, Kuzey Afrika'daki son toprağını ve Balkanlar'ın büyük kısmını kaybetmiştir.", "a) Trablusgarp Savaşı b) Balkan Savaşları c) Anadolu'ya göç",
  gorsel="gorseller/6.svg", cizim=dict(tur="harita", tarif="1908 Osmanlı haritası (yazısız) + I–IV işaretleri: I Trablusgarp, II Makedonya, III Anadolu, IV Hicaz.", etiketler=[], veri={}, sizdirma="Görselde bölge adı yazılı değil.", durum="cizildi", cizen="Gemini + Claude")),
M(7, "kolay", "metin", "1908 yılında İttihat ve Terakki Cemiyeti'nin baskısıyla Kanun-i Esasi yeniden yürürlüğe girdi ve Meclis-i Mebusan yeniden açıldı. Bir yıl sonra İstanbul'da meşrutiyet yönetimine karşı 31 Mart Olayı çıktı. Selanik'ten gelen Hareket Ordusu ayaklanmayı bastırdı. Ardından II. Abdülhamit tahttan indirildi ve Kanun-i Esasi'de padişahın yetkilerini azaltan değişiklikler yapıldı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Metinde anlatılan, 1908 yılında meclisin yeniden açılmasıyla başlayan dönemin adını yazınız.", 5, "II. Meşrutiyet."),
   ("b", "31 Mart Olayı'nı bastıran ordunun adını yazınız.", 5, "Hareket Ordusu."),
   ("c", "31 Mart Olayı'ndan sonra yapılan değişikliklerin padişahın gücü üzerindeki etkisini yazınız.", 6, "Padişahın yetkilerinin azaldığı, meclisin yetkilerinin arttığı doğrultusundaki yanıtlar doğru kabul edilir.")],
  "II. Meşrutiyet ve 31 Mart sonrası düzenlemeler padişahın yetkilerini sınırlamıştır.", "a) II. Meşrutiyet b) Hareket Ordusu c) Padişahın yetkileri azaldı"),
M(8, "kolay", "tablo", "Aşağıdaki tabloda 19. yüzyıl ile 20. yüzyıl başında Balkanlar'da yaşanan bazı gelişmeler yıllarıyla verilmiştir.\n\nTabloya göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Tablodaki gelişmelerin Osmanlı Devleti açısından ortak sonucunu yazınız.", 5, "Osmanlı Devleti'nin toprak kaybetmesi, Balkanlar'da yeni devletlerin kurulması doğrultusundaki yanıtlar doğru kabul edilir."),
   ("b", "Bu gelişmelerde etkili olan, Fransız İhtilali ile yayılan fikir akımını yazınız.", 5, "Milliyetçilik."),
   ("c", "Osmanlı Devleti'nin bu fikir akımının etkisini azaltmak için benimsediği düşünce akımını yazınız.", 5, "Osmanlıcılık.")],
  "Milliyetçilik akımı çok uluslu Osmanlı Devleti'nde bağımsızlık hareketlerine yol açmıştır.", "a) Toprak kaybı, yeni devletler b) Milliyetçilik c) Osmanlıcılık",
  tablo=dict(baslik=["Yıl", "Gelişme"], satirlar=[["1804", "Sırplar, Osmanlı Devleti'ne karşı ayaklandı."], ["1830", "Yunanistan bağımsızlığını kazandı."],
             ["1878", "Sırbistan, Karadağ ve Romanya bağımsız oldu."], ["1908", "Bulgaristan bağımsızlığını ilan etti."]])),
M(9, "orta", "belge", "Tanzimat Dönemi'nde bazı devlet adamları şu görüşü savunmuştur:\n\n“Devletin topraklarında yaşayan herkes, dini ve dili ne olursa olsun, kanun önünde eşit bir vatandaştır. Hepimizi birbirimize bağlayan bağ, ortak vatanımızdır.”\n\nBu görüş, Balkan Savaşları'nda devletteki bazı Hristiyan toplulukların Balkan devletlerinin yanında yer almasıyla büyük ölçüde etkisini yitirdi. Birinci Dünya Savaşı sırasında bazı Arap topluluklarının Osmanlı Devleti'ne karşı İngilizlerle iş birliği yapması ise başka bir fikir akımının etkisini zayıflattı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Belgede savunulan görüşün hangi fikir akımına ait olduğunu yazınız.", 5, "Osmanlıcılık."),
   ("b", "Bu fikir akımının hangi olayla etkisini yitirdiğini metinden hareketle yazınız.", 5, "Balkan Savaşları'nda Hristiyan toplulukların Balkan devletlerini desteklemesi."),
   ("c", "Arap topluluklarının İngilizlerle iş birliği yapmasının hangi fikir akımını zayıflattığını gerekçesiyle açıklayınız.", 10, "İslamcılık (5 puan). Müslüman Araplar halifeye bağlı kalmayıp Osmanlı'ya karşı savaştığı için din birliği devleti bir arada tutamamıştır (5 puan).")],
  "Osmanlıcılık Balkan Savaşları'yla, İslamcılık I. Dünya Savaşı'ndaki Arap isyanlarıyla etkisini yitirmiştir.", "a) Osmanlıcılık b) Balkan Savaşları c) İslamcılık; din birliği devleti tutamadı"),
M(10, "orta", "tablo", "Aşağıdaki tabloda 19. yüzyılın sonlarında Osmanlı Devleti'nin Avrupa ile ticaretinde öne çıkan ürünler verilmiştir.\n\nTabloya göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Tablodan hareketle Osmanlı ekonomisinin Avrupa karşısındaki durumu hakkında bir çıkarımda bulununuz.", 6, "Osmanlı'nın ham madde satan, işlenmiş (fabrika) ürünü satın alan bir ülke ya da Avrupa için açık pazar durumunda olduğu doğrultusundaki yanıtlar doğru kabul edilir."),
   ("b", "Bu ticaretin Osmanlı'daki el tezgâhları ve küçük üreticiler üzerindeki etkisini açıklayınız.", 7, "Avrupa'nın ucuz fabrika mallarıyla rekabet edemedikleri için kapanmaları, gerilemeleri doğrultusundaki yanıtlar doğru kabul edilir."),
   ("c", "Kapitülasyonların bu durumu nasıl ağırlaştırdığını açıklayınız.", 7, "Yabancı tüccarlara tanınan düşük gümrük vergisi ve ayrıcalıkların yabancı malları daha da ucuzlatması, yerli üreticinin korunamaması doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Sanayi İnkılabı ve kapitülasyonlar Osmanlı'yı ham madde satan, mamul alan bir pazara dönüştürmüştür.", "a) Ham madde satıcısı, açık pazar b) El tezgâhları geriledi c) Düşük gümrük, yerli üretim korunamadı",
  tablo=dict(baslik=["Osmanlı Devleti'nin Avrupa'ya sattığı ürünler", "Osmanlı Devleti'nin Avrupa'dan aldığı ürünler"], satirlar=[["Pamuk, yün", "Fabrika kumaşı"], ["Tütün, kuru üzüm", "Şeker"], ["Ham ipek", "Makine ve araç gereç"]])),
M(11, "orta", "metin", "19. yüzyılda Osmanlı Devleti'nde eğitim tek çatı altında değildi. Medreseler ve mahalle mektepleri eski usulle öğretime devam ederken devlet, Batı tarzında rüştiye, idadi ve askerî okullar açtı. Bunların yanında azınlıkların kendi okulları ile yabancı devletlerin açtığı okullar da vardı. Yabancı okullarda bazı öğrenciler, kendi milletlerinin Osmanlı'dan ayrılması gerektiği fikriyle yetiştirildi.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Metinde Osmanlı eğitim sistemindeki temel sorun olarak hangi durum anlatılmaktadır? Yazınız.", 5, "Eğitimde birlik olmaması, farklı türde okulların bir arada bulunması (eğitimde çok başlılık) doğrultusundaki yanıtlar doğru kabul edilir."),
   ("b", "Yabancı okulların Osmanlı Devleti'nin bütünlüğüne etkisini açıklayınız.", 7, "Azınlıklar arasında milliyetçilik ve ayrılıkçı düşünceleri yayarak devletin dağılmasını hızlandırdığı doğrultusundaki yanıtlar doğru kabul edilir."),
   ("c", "Batı tarzı okullarda yetişen gençlerin Osmanlı'nın siyasi hayatına bir etkisini yazınız.", 6, "Özgürlük, meşrutiyet gibi yeni fikirleri benimseyip yönetimin değişmesi için çalışmaları (ör. Jön Türkler, İttihat ve Terakki) doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Eğitimdeki çok başlılık toplumsal birliği zayıflatmış, Batı tarzı okullar yeni fikirlerin yayılmasını sağlamıştır.", "a) Eğitimde çok başlılık b) Ayrılıkçılık yayıldı c) Yeni fikirler, meşrutiyet hareketi"),
M(12, "zor", "metin", "Sınıfta Osmanlı Devleti'nin 20. yüzyıl başındaki durumu tartışılıyor.\n\nAli: “Osmanlı Devleti'nin zayıflamasının asıl nedeni dış etkenlerdir.”\nZeynep: “Bence asıl neden devletin kendi içindeki sorunlardır.”\n\nBu tartışmaya göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Ali'nin görüşünü destekleyen iki kanıt yazınız.", 8, "Avrupa devletlerinin sömürgecilik ve toprak paylaşımı hesapları; Fransız İhtilali'yle yayılan milliyetçilik; Sanayi İnkılabı sonrası Avrupa malları karşısında rekabet edilememesi; Avrupa'nın azınlıkları kışkırtması gibi yanıtlardan herhangi ikisi (her biri 4 puan)."),
   ("b", "Zeynep'in görüşünü destekleyen iki kanıt yazınız.", 8, "Dış borçlar ve Düyun-ı Umumiye; kapitülasyonlar; ordunun siyasete karışması; eğitimde çok başlılık; sanayileşememe; yönetimdeki aksaklıklar gibi yanıtlardan herhangi ikisi (her biri 4 puan)."),
   ("c", "Siz hangi görüşe katılıyorsunuz? Görüşünüzü bir gerekçeyle açıklayınız.", 9, "Öğrenci bir görüşü seçip tarihî bir gerekçeye dayandırırsa tam puan; iki etkenin birlikte etkili olduğunu gerekçesiyle yazarsa da tam puan; gerekçesiz seçimde 3 puan.")],
  "Osmanlı'nın zayıflamasında iç ve dış etkenler birlikte rol oynamıştır.", "a) Sömürgecilik, milliyetçilik… b) Borçlar, kapitülasyonlar… c) Gerekçeli değerlendirme"),
M(13, "zor", "metin", "1911 yılında İtalya, Osmanlı Devleti'nin Kuzey Afrika'daki son toprağı olan Trablusgarp'a saldırdı. Osmanlı Devleti bölgeye denizden asker gönderemedi; karadan ulaşım ise İngiltere'nin denetimindeki Mısır'dan geçtiği için mümkün olmadı. Bölgeye ancak az sayıda gönüllü subay gizlice gidebildi ve yerli halkı örgütleyerek direniş gösterdi. 1912'de Balkan devletlerinin savaş hazırlığı başlayınca Osmanlı Devleti, İtalya ile Uşi Antlaşması'nı imzaladı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Osmanlı Devleti'nin Trablusgarp'a yeterli asker gönderememesinin iki nedenini metinden hareketle yazınız.", 8, "Donanmanın İtalya karşısında zayıf olması (denizden gönderilememe) ve Mısır'ın İngiltere'nin denetiminde olması (karadan geçilememe); her biri 4 puan."),
   ("b", "Osmanlı Devleti'nin Uşi Antlaşması'nı imzalamak zorunda kalmasının nedenini açıklayınız.", 7, "Balkan devletlerinin savaş hazırlığı yüzünden iki cephede savaşmamak, gücünü Balkanlar'a yöneltmek istemesi doğrultusundaki yanıtlar doğru kabul edilir."),
   ("c", "Trablusgarp Savaşı'nın sonucunun Balkan devletlerinin tutumuna etkisini yorumlayınız.", 10, "Osmanlı'nın zayıflığını gören Balkan devletlerinin cesaretlenip birleşerek Osmanlı'ya saldırması (I. Balkan Savaşı) doğrultusundaki yanıtlar doğru kabul edilir. Yalnızca 'savaş çıktı' yazılırsa 4 puan.")],
  "Trablusgarp'ın kaybı Osmanlı'nın zayıflığını göstermiş, Balkan Savaşları'nın önünü açmıştır.", "a) Deniz gücü zayıf, Mısır İngiliz denetiminde b) Balkan tehlikesi c) Balkan devletleri cesaretlendi"),
M(14, "zor", "tablo", "Aşağıdaki tabloda Balkan Savaşları ile ilgili bazı bilgiler verilmiştir.\n\nTabloya göre aşağıdaki soruları yanıtlayınız.",
  [("a", "I. Balkan Savaşı'nda Osmanlı ordusunun yenilmesinin bir nedenini tablodan hareketle yazınız.", 6, "Ordunun siyasete karışarak bölünmesi ya da deneyimli askerlerin terhis edilmesi (hazırlıksız yakalanma) doğrultusundaki yanıtlar doğru kabul edilir."),
   ("b", "Osmanlı Devleti'nin II. Balkan Savaşı'nda Edirne'yi geri alabilmesini sağlayan durumu açıklayınız.", 7, "Balkan devletlerinin toprak paylaşımı yüzünden Bulgaristan'a karşı kendi aralarında savaşması, Bulgaristan'ın yalnız kalması doğrultusundaki yanıtlar doğru kabul edilir."),
   ("c", "Balkan Savaşları'nın Osmanlı aydınlarının benimsediği fikir akımları üzerindeki etkisini yorumlayınız.", 10, "Hristiyan toplulukların ayrılmasıyla Osmanlıcılığın geçerliliğini yitirmesi, Türkçülüğün güç kazanması doğrultusundaki yanıtlar doğru kabul edilir (5 + 5 puan).")],
  "Balkan Savaşları Osmanlıcılığı sona erdirmiş, Türkçülüğü güçlendirmiştir.", "a) Siyasete karışan, hazırlıksız ordu b) Balkan devletlerinin kendi aralarında savaşması c) Osmanlıcılık bitti, Türkçülük güçlendi",
  tablo=dict(baslik=["", "I. Balkan Savaşı (1912-1913)", "II. Balkan Savaşı (1913)"], satirlar=[["Taraflar", "Balkan devletleri birleşerek Osmanlı Devleti'ne saldırdı.", "Sırbistan, Yunanistan, Karadağ ve Romanya, Bulgaristan'a karşı savaştı; Osmanlı Devleti de savaşa girdi."],
             ["Osmanlı ordusu", "Subayların bir kısmı siyasi gruplara ayrılmıştı; savaş öncesinde deneyimli askerlerin bir kısmı terhis edilmişti.", "Bulgaristan'ın yalnız kalmasından yararlandı."], ["Sonuç", "Osmanlı Devleti, Edirne dahil Balkanlar'daki topraklarının çoğunu kaybetti.", "Osmanlı Devleti Edirne'yi geri aldı."]])),
M(15, "zor", "metin", "Balkan Savaşları sırasında ve sonrasında yüz binlerce Türk ve Müslüman, Balkanlar'daki yurtlarını bırakarak İstanbul'a ve Anadolu'ya göç etti. Göçmenlerin önemli bir kısmı yollarda salgın hastalıklar ve açlıkla karşılaştı. Devlet, savaşların ve borçların yük getirdiği bir dönemde göçmenleri Anadolu'nun farklı bölgelerine yerleştirmeye çalıştı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Bu göçlerin Anadolu'nun nüfus yapısına etkisini yazınız.", 6, "Anadolu'da Türk ve Müslüman nüfusun oranının artması, nüfusun daha türdeş hâle gelmesi doğrultusundaki yanıtlar doğru kabul edilir."),
   ("b", "Devletin göçmenleri yerleştirirken karşılaştığı iki sorunu metinden hareketle yazınız.", 8, "Salgın hastalıklar, açlık ve beslenme, barınma, savaş ve borç nedeniyle ekonominin zayıf olması gibi yanıtlardan herhangi ikisi (her biri 4 puan)."),
   ("c", "Bu göçlerin, ilerleyen yıllarda Anadolu'nun savunulması açısından nasıl bir etkisi olmuş olabilir? Yorumlayınız.", 10, "Yurdunu kaybetmiş insanların Anadolu'yu son vatan olarak görmesi, millî birlik ve direniş bilincinin güçlenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Balkan göçleri Anadolu'nun nüfus yapısını değiştirmiş, Anadolu'yu Türk milletinin son yurdu hâline getirmiştir.", "a) Türk-Müslüman nüfus arttı b) Salgın, açlık, barınma, ekonomi c) Son vatan bilinci, millî direniş"),
]
d["sorular"] = eski + Y
d["baslik"] = "İTA.8.1.1 · Avrupa'daki Gelişmeler ve Osmanlı · OYSS havuzu (15 madde)"
json.dump(d, open(P, "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(len(d["sorular"]), Counter(q["zorluk"] for q in d["sorular"]), Counter(q["uyaran"] for q in d["sorular"]))
