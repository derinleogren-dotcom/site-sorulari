from arac import *
S = []
ASK = (["İngiltere", "Fransa", "İtalya", "Yunanistan"], [25, 15, 5, 5])
M7 = ("MADDE 7 (sadeleştirilmiş)", "İtilaf devletleri, güvenliklerini tehdit edecek bir durum ortaya çıkarsa herhangi bir stratejik noktayı işgal etme hakkına sahip olacaktır.")

# 1 K2 İstanbul gemiler · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Kasım 1918'de İstanbul'a gelen İtilaf gemileri ve bunları izleyen bir Osmanlı subayı canlandırılmıştır. 13 Kasım 1918'de bu manzarayı gören Mustafa Kemal “Geldikleri gibi giderler.” demiştir.\n\n"
 "<b>Bu söz Mustafa Kemal'in hangi özelliğini en iyi yansıtır?</b>",
 ["İşgallerin geçici olduğuna inanan kararlı bir tutum içinde olduğunu", "İtilaf devletleriyle iş birliği yapmak istediğini",
  "İstanbul hükûmetinin politikasını desteklediğini", "Mondros'un maddelerini adil bulduğunu"],
 ["Ters tutum: Mustafa Kemal iş birliğine karşıdır.", "Ters tutum: Hükûmetin uzlaşmacı politikasına karşıdır.", "Ters tutum: Mondros'un haksız uygulamalarına karşı çıkmıştır."],
 "Mustafa Kemal işgal gemilerini görünce bu sözüyle işgallerin kalıcı olmayacağına olan inancını ve kararlılığını dile getirmiştir.", "Geldikleri gibi giderler → kararlılık.",
 g=("ust", "V04", [], [], 40), beceri="çıkarım"))

# 2 K1 öncüllü · zor
S.append(q("öncüllü", "zor", "K1",
 "Mondros'tan sonra bazı aydınlar, Osmanlı Devleti'nin ABD ya da İngiltere gibi büyük bir devletin mandası altına girmesini savunmuştur.\n\n"
 "I. Osmanlı Devleti'nin tek başına kurtulamayacağı düşüncesi\nII. Wilson İlkeleri'nin Türklerin haklarını koruyacağına duyulan güven\nIII. Kuvâ-yı Millîye birliklerinin düşmanı yurttan çıkarmış olması\n\n"
 "<b>Bunlardan hangileri manda ve himaye düşüncesinin ortaya çıkmasında etkili olmuştur?</b>",
 ["I ve II", "Yalnız I", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Wilson İlkeleri'ne güven de etkilidir.", "Kronoloji: Kuvâ-yı Millîye düşmanı yurttan çıkarmamıştı.", "Kronoloji: III, o dönemde gerçekleşmemiş bir durumdur."],
 "Manda ve himaye düşüncesi, devletin tek başına kurtulamayacağı inancından ve Wilson İlkeleri'ne duyulan güvenden doğmuştur.", "I ve II.", cevap="A", beceri="neden-sonuç"))

# 3 K3 üç panel · orta
S.append(q("görselli", "orta", "K3",
 "Yukarıdaki üç panel, Mondros'tan sonra Osmanlı yönetimini, orduyu ve halkı temsil etmektedir.\n\n<b>Panellerde temsil edilen kesimlerin tutumu ile ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["III numaralı paneldeki kesim, İtilaf devletlerinin kararlarını beklemeyi en doğru yol olarak görmüştür.",
  "I numaralı paneldeki kesim, İtilaf devletleriyle iyi geçinmeye çalışmıştır.",
  "II numaralı paneldeki kesimden bazı komutanlar silahların teslimini geciktirmiştir.",
  "III numaralı paneldeki kesim, işgallere karşı cemiyetler kurmuştur."],
 ["Doğru bilgi: Osmanlı yönetimi uzlaşmayı seçmiştir.", "Doğru bilgi: Mustafa Kemal gibi komutanlar terhisi geciktirmiştir.", "Doğru bilgi: Halk millî cemiyetler kurmuştur."],
 "Bekleme tutumu Osmanlı yönetimine aittir; halk ise mitingler, cemiyetler ve silahlı direnişle tepki göstermiştir.", "Bekleme → I, halk değil.",
 g=("ust", "V05", ["I · Yönetim", "II · Ordu", "III · Halk"], [], 36), kok_tipi="olumsuz", beceri="sınıflama"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1919 başında İstanbul'da bulunan İtilaf askerlerinin devletlere göre sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre İngiliz askerleri, İstanbul'daki İtilaf askerlerinin yüzde kaçını oluşturmaktadır?</b>",
 ["%25", "%30", "%45", "%50"],
 ["Hesap hatası: Dört devlete eşit pay verilmiş.", "Hesap hatası: Fransız askerlerinin payı alınmış.", "Hesap hatası: Toplam yanlış hesaplanmış."],
 "Mondros'tan sonra İstanbul fiilen İtilaf devletlerinin, özellikle İngilizlerin denetimine girmiştir.", "Toplam 50; 25 ÷ 50 = %50.", cevap="D",
 g=("bar", "İstanbul'daki İtilaf askerleri (temsilî)", ASK[0], ASK[1], "bin asker"), beceri="hesaplama"))

# 5 K7 venn · orta
S.append(q("görselli", "orta", "K7",
 "Venn şemasında Mondros'tan sonra Osmanlı yönetiminin ve Mustafa Kemal'in tutumuna ait bazı özellikler verilmiş, ortak alan boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılabilir?</b>",
 ["Devleti içinde bulunduğu durumdan kurtarmak istemesi", "İtilaf devletleriyle iyi geçinmeyi seçmesi",
  "Ordunun terhisini geciktirmeye çalışması", "Meclis-i Mebusan'ı kapatması"],
 ["Farklılık: Bu, yalnız Osmanlı yönetiminin tutumudur.", "Farklılık: Bu, yalnız Mustafa Kemal'in tutumudur.", "Farklılık: Bu, yalnız padişahın uygulamasıdır."],
 "İki taraf da devleti kurtarmak istemiş, ancak farklı yollar seçmiştir: yönetim uzlaşmayı, Mustafa Kemal direnişi.", "Amaç ortak, yöntem farklı.",
 g=("gk", "venn", "Osmanlı yönetimi", "Mustafa Kemal", ["İtilaf ile iyi geçinme", "Meclisi kapatma"], ["?"], ["Terhisi geciktirme", "İşgallere karşı çıkma"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 6 K8 kavram kartları · kolay
S.append(q("görselli", "kolay", "K8",
 "Numaralı kartlara Mondros dönemiyle ilgili bazı kavramlar yazılmıştır.\n\n"
 "“Mondros'un 24. maddesinde Doğu Anadolu'daki altı vilayetten ………… olarak söz edilmiş, bu bölgede bir Ermeni devleti kurulmasına zemin hazırlanmıştır.”\n\n<b>Cümledeki boşluğa hangi numaralı karttaki kavram yazılmalıdır?</b>",
 ["1", "2", "3", "5"],
 ["Yanlış kavram: Terhis ordunun dağıtılmasıdır.", "Yanlış kavram: Agamemnon antlaşmanın imzalandığı gemidir.", "Yanlış kavram: Manda bir devletin başka bir devletin yönetimine girmesidir."],
 "Mondros'un 24. maddesinde Doğu Anadolu'daki altı vilayetten Vilayet-i Sitte olarak söz edilmiştir.", "Altı vilayet → Vilayet-i Sitte (2).", cevap="B",
 g=("ust", "V32", ["Terhis", "Vilayet-i Sitte", "Agamemnon", "Redd-i İlhak", "Manda", "Limni"], [], 36, kart_ek(6)), beceri="kavram bilgisi"))

# 7 K10 telgraf metni · orta
S.append(q("görselli", "orta", "K10",
 "Görselde bir öğrencinin telgraf biçiminde yazdığı ödev metni verilmiştir. Metindeki cümleler numaralandırılmıştır.\n\n<b>Hangi numaralı cümlede tarihî bir hata vardır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru cümle: Mondros 30 Ekim 1918'de imzalanmıştır.", "Doğru cümle: Ordu terhis edilmiştir.", "Doğru cümle: Mustafa Kemal silahların teslimine karşı çıkmıştır."],
 "Meclis-i Mebusan'ı İtilaf devletleri değil Padişah Vahdettin kapatmıştır.", "3. cümle hatalı.", cevap="C",
 g=("ust", "V24", ["(1) Mondros 30 Ekim 1918'de imzalandı. (2) Antlaşmaya göre ordu terhis edildi. (3) Meclis-i Mebusan'ı İtilaf devletleri kapattı. (4) Mustafa Kemal silahların teslimine karşı çıktı."], [], 40),
 beceri="hata bulma"))

# 8 K9 D/Y Boğaz haritası · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Ege Denizi'nden İstanbul'a uzanan bir ok ile bazı yerler gösterilmiştir (1 Limni Adası, 2 Çanakkale, 3 İstanbul).\n\n"
 "I. 1 numaralı yer Ege Denizi'ndedir.\nII. Ok, Mondros'tan sonra İtilaf donanmasının İstanbul'a geliş yolunu gösterebilir.\n"
 "III. 2 numaralı yerdeki tabyalar Mondros ile İtilaf devletlerince işgal edilmiştir.\nIV. 3 numaralı şehir Mondros'tan hemen sonra Yunanistan'a bağlanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - D - Y - Y", "D - Y - D - Y", "D - D - D - D"],
 ["Kavram yanılgısı: Boğaz tabyaları işgal edilmiştir.", "Harita okuma: Ok İstanbul'a uzanır.", "Kavram yanılgısı: İstanbul Yunanistan'a bağlanmamıştır."],
 "Limni Ege'dedir; İtilaf donanması Çanakkale'den geçerek İstanbul'a gelmiş, Boğaz tabyaları işgal edilmiştir; İstanbul Yunanistan'a bağlanmamıştır.", "D, D, D, Y.", cevap="A",
 g=("ust", "V20", [], ["1", "2", "3"], 44), beceri="harita okuma"))

# 9 K13 görüş · kolay
S.append(q("bağlam", "kolay", "K13",
 "Mondros'tan sonra halkın tutumu hakkında üç öğrenci şunları söylemiştir:\n\n"
 "Arda: “Halk, işgal edilen bölgelerde Müdafaa-i Hukuk cemiyetleri kurdu.”\nSelin: “Halk, işgalleri İstanbul'da ve Anadolu'da mitinglerle protesto etti.”\nBerk: “Halk, işgalcilere karşı hiçbir tepki göstermedi.”\n\n"
 "<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Arda ve Selin", "Yalnız Arda", "Selin ve Berk", "Arda, Selin ve Berk"],
 ["Eksik değerlendirme: Selin'in sözü de doğrudur.", "Ters bilgi: Berk'in sözü yanlıştır.", "Ters bilgi: Halk işgallere tepki göstermiştir."],
 "Halk cemiyetler kurmuş, mitingler düzenlemiş ve silahlı direnişe başlamıştır.", "Arda D, Selin D, Berk Y.", kok_tipi="görüş", beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "5", "6", "8"],
 ["Kavram yanılgısı: Mondros Agamemnon zırhlısında imzalanmıştır.", "Kavram yanılgısı: Trakya-Paşaeli Edirne'de kurulmuştur.", "Kavram yanılgısı: Musul İngilizlerce işgal edilmiştir."],
 "Mondros Agamemnon zırhlısında imzalanmıştır (D). Trakya-Paşaeli Edirne merkezlidir (D). Musul İngilizlerce işgal edilmiştir (D).", "D → D → D = 1.", cevap="A",
 g=("gk", "agac", ["Mondros, Agamemnon adlı İngiliz zırhlısında imzalandı.", "Trakya-Paşaeli Cemiyeti Edirne merkezli kuruldu.",
                   "Musul, Mondros'tan sonra İngilizlerce işgal edildi."]), beceri="değerlendirme"))

# 11 K11 yakınsak şema · kolay
S.append(q("görselli", "kolay", "K11",
 "Şemada Mondros'un bazı maddeleri ve bunların ortak sonucu verilmiştir. Bir öğrenci şemadaki sonucu destekleyecek bir kanıt daha eklemek istemektedir.\n\n<b>Öğrenci aşağıdakilerden hangisini eklemelidir?</b>",
 ["Savaş gemilerinin İtilaf devletlerine teslim edilmesi", "Sultanahmet'te miting düzenlenmesi",
  "Redd-i İlhak Cemiyeti'nin kurulması", "Mustafa Kemal'in İstanbul'a gelmesi"],
 ["İlgisiz kanıt: Miting halkın tepkisidir.", "İlgisiz kanıt: Cemiyet halkın örgütlenmesidir.", "İlgisiz kanıt: Bu, savunma gücünü göstermez."],
 "Ordunun terhisi, silahların ve gemilerin teslimi Osmanlı Devleti'nin savunma gücünü ortadan kaldırmıştır.", "Gemilerin teslimi → savunma gücü azalır.",
 g=("ust", "V11", ["Ordunun terhis edilmesi", "Silah ve cephanenin teslimi", "Haberleşmenin İtilaf denetimine girmesi", "Osmanlı Devleti savunma gücünü yitirdi."], [], 34),
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 H1 madde metni · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde Mondros Ateşkes Antlaşması'nın 7. maddesi sadeleştirilerek verilmiştir.\n\n<b>Bu maddenin hangi özelliği İtilaf devletlerine Anadolu'nun istedikleri yerini işgal etme imkânı vermiştir?</b>",
 ["Güvenliği tehdit eden durumun ne olduğunun açıkça belirtilmemesi ve kararın İtilaf devletlerine bırakılması",
  "Maddenin yalnızca Boğazlar bölgesini kapsayacak biçimde sınırlandırılması",
  "İşgal için Osmanlı hükûmetinin onayının şart koşulması",
  "Maddenin Paris Barış Konferansı'ndan sonra yürürlüğe girmesi"],
 ["Ters bilgi: Madde herhangi bir stratejik noktadan söz eder.", "Dayanaksız: Maddede Osmanlı onayı yoktur.", "Ters bilgi: Ateşkes hükümleri hemen yürürlüğe girmiştir."],
 "7. maddedeki belirsiz ifade, İtilaf devletlerinin istedikleri her yeri işgal etmelerine hukuki dayanak oluşturmuştur.", "Belirsiz ifade + karar İtilaf'ta.",
 g=("ust", "V08", [M7[0], M7[1]], [], 38), beceri="kaynak yorumlama"))

O = [
 oy("Venn şemasında Mondros'tan sonra Osmanlı yönetiminin ve Mustafa Kemal'in tutumuna ait bazı özellikler verilmiştir.",
    [("Osmanlı yönetiminin tutumuna bir örnek yazınız.", 5, "İtilaf ile iyi geçinme, Meclis-i Mebusan'ı kapatma, direnişi engelleme (biri)."),
     ("İki tutum arasındaki temel farkı açıklayınız.", 10, "Osmanlı yönetimi kurtuluşu İtilaf devletleriyle uzlaşmada ararken Mustafa Kemal haksız işgallere karşı direnilmesi ve ordunun korunması gerektiğini savundu.")],
    g=("gk", "venn", "Osmanlı yönetimi", "Mustafa Kemal", ["İtilaf ile iyi geçinme", "Meclisi kapatma"], ["?"], ["Terhisi geciktirme", "İşgallere karşı çıkma"])),
 oy("Grafikte 1919 başında İstanbul'da bulunan İtilaf askerlerinin devletlere göre sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre İstanbul'daki toplam İtilaf askeri sayısını yazınız.", 5, "50 bin."),
     ("İstanbul'un İtilaf askerleriyle dolmasının Osmanlı yönetiminin kararlarına etkisini açıklayınız.", 10, "Yönetim İtilaf'ın baskısı altında kaldı, bağımsız karar alamadı; bu da millî direnişin merkezinin Anadolu olmasını gerekli kıldı.")],
    g=("bar", "İstanbul'daki İtilaf askerleri (temsilî)", ASK[0], ASK[1], "bin asker")),
 oy("Mondros'un 7. maddesi (sadeleştirilmiş): “İtilaf devletleri, güvenliklerini tehdit edecek bir durum ortaya çıkarsa herhangi bir stratejik noktayı işgal etme hakkına sahip olacaktır.”",
    [("Bu maddeye dayanılarak işgal edilen iki yer yazınız.", 6, "Örnek: Musul, İskenderun, Antep, Urfa, Maraş, Samsun, Antalya (her biri 3 puan)."),
     ("Bu maddenin Osmanlı Devleti'nin geleceğini nasıl tehdit ettiğini açıklayınız.", 9, "Belirsiz ifadesiyle her yerin işgaline yol açtı; ülkenin tamamen paylaşılması tehlikesini doğurdu.")]),
 oy("15 Mayıs 1919'da İzmir'e çıkan Yunan askerlerine gazeteci Hasan Tahsin ilk kurşunu attı.",
    [("Hasan Tahsin'in bu davranışının hangi kesimin tutumunu yansıttığını yazınız.", 5, "Halkın (millî direnişin) tutumunu."),
     ("“İlk kurşun” olayının halk üzerindeki etkisini açıklayınız.", 10, "İşgale karşı silahlı direnişin simgesi oldu; halkı direnmeye özendirdi, Batı Anadolu'da Kuvâ-yı Millîye'nin doğmasına öncülük etti.")]),
]
if __name__ == "__main__": set_kaydet("3", 8, S, O, tohum=1)
