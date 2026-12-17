from arac import *
import arac
S = []
AF = [("Fransa", 35), ("İngiltere", 30), ("Almanya", 9), ("Belçika", 8), ("Portekiz", 7), ("İtalya", 7), ("Bağımsız", 4)]
# 1 K1 öncüllü pasta · orta
S.append(q("grafikli + öncüllü", "orta", "K1",
 "Grafikte 1914 yılında Afrika kıtasının topraklarının sömürgeci devletler arasında yaklaşık paylaşımı verilmiştir.\n\n"
 "Grafiğe göre,\nI. Afrika topraklarının büyük bölümü Avrupa devletlerinin denetimindedir.\nII. Almanya'nın Afrika'daki payı İngiltere ve Fransa'nın paylarından azdır.\n"
 "III. Afrika'da bağımsızlığını koruyabilen hiçbir ülke kalmamıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 ["Eksik adım: Almanya %9 < İngiltere %30, Fransa %35.", "Veri okuma: %4 bağımsız toprak vardır.", "Veri okuma: III yanlıştır."],
 "Afrika'nın büyük kısmını İngiltere ve Fransa paylaşmış, geç kalan Almanya küçük bir pay alabilmiştir.", "Sömürge toplamı %96 → I; 9 < 30, 35 → II; bağımsız %4 → III Y.",
 cevap="C", sabit=True, g=("pasta", "Afrika'nın paylaşımı, 1914 (yaklaşık, toprak)", AF), beceri="grafik yorumlama"))

# 2 K6 konum harita · kolay
S.append(q("görselli", "kolay", "K6",
 "Haritada İngiltere'nin Hindistan'a uzanan deniz yolu (mavi kesikli çizgi) ve Berlin-Bağdat demiryolu (kırmızı çizgi) gösterilmiş, bazı yerler numaralandırılmıştır.\n\n"
 "<b>Süveyş Kanalı ve demiryolunun ulaşmak istediği Basra Körfezi hangi numaralarla gösterilmiştir?</b>",
 ["Süveyş: 3 · Basra: 5", "Süveyş: 3 · Basra: 4", "Süveyş: 5 · Basra: 3", "Süveyş: 2 · Basra: 5"],
 ["Konum: 4 Hindistan'dır.", "Ters ilişki: Yerler yer değiştirmiş.", "Konum: 2 Berlin'dir."],
 "Süveyş Kanalı ve Basra Körfezi, İngiltere'nin Hindistan yolunun en önemli noktalarıydı.", "Kanal Akdeniz ile Kızıldeniz arasında (3); demiryolunun ucu Basra (5).",
 g=("ust", "V19", [], ["1", "2", "3", "4", "5"]), beceri="harita okuma"))

# 3 K13 görüş (balon) · orta
S.append(q("görselli + bağlam", "orta", "K13",
 "Öğretmen, “Fransa ile Almanya arasındaki düşmanlığı nasıl açıklarsınız?” diye sormuş; soldan sağa Ali, Defne ve Emre'nin cevapları yukarıda verilmiştir.\n\n<b>Hangi öğrencinin cevabı yanlıştır?</b>",
 ["Yalnız Ali", "Yalnız Defne", "Yalnız Emre", "Defne ve Emre"],
 ["Kavram yanılgısı: Alsas-Loren'in kaybı düşmanlığın sebebidir.", "Kavram yanılgısı: Almanya'nın güçlenmesi Fransa'yı müttefik aramaya itmiştir.", "Kavram yanılgısı: İki doğru cevap yanlış sanılmış."],
 "Fransa, 1871'de kaybettiği Alsas-Loren'i ancak savaştan sonra (1919) geri alabilmiştir.", "Ali yanlış; Defne ve Emre doğru.",
 g=("ust", "V11", ["Fransa, Alsas-Loren'i 1914'ten önce barış yoluyla geri aldı.", "Fransa, kaybettiği toprakları geri almak istiyordu.", "Güçlenen Almanya, Fransa'yı müttefik aramaya yöneltti."], [], 54),
 beceri="değerlendirme"))

# 4 K3 olumsuz · kolay
S.append(q("bağlam", "kolay", "K3",
 "İngiltere, Ağustos 1914'te Almanya'ya savaş ilan ederek Birinci Dünya Savaşı'na katıldı.\n\n<b>Aşağıdakilerden hangisi İngiltere'nin savaşa girmesinde etkili olan gelişmelerden biri <u>değildir</u>?</b>",
 ["Boğazları ele geçirerek sıcak denizlere inme isteği", "Almanya'nın tarafsız Belçika'yı işgal etmesi",
  "Almanya'nın donanmasını hızla büyütmesi", "Almanya ile sömürge ve ticaret alanında yaşanan rekabet"],
 ["Doğru yargı: Belçika işgali savaş ilanının doğrudan sebebidir.", "Doğru yargı: Donanma yarışı İngiltere'yi kaygılandırmıştır.", "Doğru yargı: Ekonomik rekabet önemli bir sebeptir."],
 "Boğazlar ve sıcak denizler Rusya'nın amacıdır.", "Boğazlar → Rusya."))

# 5 K4 hesap zaman şeridi · zor
S.append(q("görselli", "zor", "K4",
 "Yukarıdaki zaman şeridinde Alsas-Loren bölgesiyle ilgili gelişmeler verilmiştir.\n\n"
 "<b>Buna göre Alsas-Loren'in Almanya'nın elinde kaldığı süre ile bölgenin Almanya'ya geçmesinden savaşın başlamasına kadar geçen süre aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["48 yıl · 43 yıl", "43 yıl · 48 yıl", "47 yıl · 43 yıl", "48 yıl · 4 yıl"],
 ["Ters ilişki: Süreler yer değiştirmiş.", "İşlem hatası: 1918 bitiş alınmış (1918 − 1871 = 47).", "Veri okuma: Savaşın süresi (1914-1918) hesaplanmış."],
 "Alsas-Loren 1871'de Almanya'ya geçmiş, Birinci Dünya Savaşı'ndan sonra Versay Antlaşması (1919) ile Fransa'ya dönmüştür.",
 "1919 − 1871 = 48; 1914 − 1871 = 43.", cevap="A", sabit=True,
 g=("ust", "V29", ["1871\nAlsas-Loren Almanya'ya geçti.", "1914\nSavaş başladı.", "1918\nSavaş sona erdi.", "1919\nAlsas-Loren Fransa'ya geri verildi."], [], 40), beceri="kronoloji"))

# 6 Tip3d düzeltme · orta
S.append(q("bağlam", "orta", "Tip3d",
 "Bir öğrenci ödevine şu cümleyi yazmıştır:\n\n“Rusya, <u>Pan-Germenizm</u> politikasıyla Balkanlardaki Slav halklarını desteklemiş ve Avusturya-Macaristan ile karşı karşıya gelmiştir.”\n\n"
 "<b>Cümlenin doğru olması için altı çizili kavramın yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Pan-Slavizm", "Sömürgecilik", "Silahlı barış", "Kapitülasyon"],
 ["Kapsam: Sömürgecilik Balkan Slavlarıyla ilgili değildir.", "Karıştırılan kavram: Silahlanma dönemini anlatır.", "Karıştırılan kavram: Ticari ayrıcalıktır."],
 "Pan-Slavizm Rusya'nın, Pan-Germenizm Almanya'nın politikasıdır.", "Slav halkları → Pan-Slavizm.", beceri="düzeltme"))

# 7 K8 boşluk kavram haritası (V34) · kolay
S.append(q("görselli", "kolay", "K8",
 "Yukarıdaki kavram haritasının merkezinde Birinci Dünya Savaşı'nın sebeplerinden biri, dallarda ise bu sebebin örnekleri yer almaktadır. Dallardan biri boş bırakılmıştır.\n\n"
 "<b>Boş dala aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Sırp milliyetçilerinin Saraybosna'da veliahdı öldürmesi", "Berlin-Bağdat demiryolunun planlanması", "İngiliz-Alman donanma yarışı", "Fas'ta yaşanan krizler"],
 ["Karıştırılan kavram: Sömürgecilikle ilgilidir.", "Karıştırılan kavram: Silahlanmayla ilgilidir.", "Karıştırılan kavram: Sömürgecilikle ilgilidir."],
 "Milliyetçilik; Balkan bağımsızlıkları, Pan-Slavizm, Pan-Germenizm ve Sırp milliyetçiliği gibi örneklerle görülür.", "Merkez milliyetçilik → Sırp milliyetçiliği.",
 g=("ust", "V34", ["Balkan devletlerinin bağımsızlığı", "Pan-Slavizm", "Pan-Germenizm", "?", "Çok uluslu imparatorlukların zayıflaması", "MİLLİYETÇİLİK"], [], 44), beceri="kavram"))

# 8 K9 D/Y kartlar · orta
S.append(q("görselli", "orta", "K9",
 "Yukarıdaki kartlarda verilen bilgiler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirilecektir.\n\n<b>Doğru değerlendirme aşağıdakilerden hangisidir?</b>",
 ["Y - D - D - Y", "D - D - D - Y", "Y - D - Y - Y", "Y - Y - D - D"],
 ["Kavram yanılgısı: 1. kart yanlıştır; İtalya 1915'te İtilaf'a geçmiştir.", "Kavram yanılgısı: Avusturya'nın notası bilgisi doğrudur.", "Kavram yanılgısı: Japonya Almanya'ya karşı savaşmıştır; 4. kart yanlış."],
 "İtalya savaşın başında tarafsızdı; Avusturya Sırbistan'a ağır şartlı nota verdi; Rusya Sırbistan'ı destekledi; Japonya İtilaf yanında savaştı.",
 "1 Y, 2 D, 3 D, 4 Y.", cevap="A", sabit=True,
 g=("ust", "V12", ["İtalya, savaşın ilk gününden itibaren Almanya'nın yanında savaştı.", "Avusturya-Macaristan, Sırbistan'a ağır şartlar içeren bir nota verdi.",
                    "Rusya, Sırbistan'ı korumak için harekete geçti.", "Japonya, Almanya'nın yanında savaşa girdi."], [], 46, arac.kart_ek(4)), beceri="değerlendirme"))

# 9 K2 bağlam uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "K2",
 "Balkan Savaşları'ndan güçlenerek çıkan Sırbistan'da, bütün Sırpları ve Güney Slavlarını tek bir devlette toplama düşüncesi yaygınlaştı. Ancak bu toplulukların önemli bir kısmı Avusturya-Macaristan'ın sınırları içinde yaşıyordu.\n\n"
 "<b>Bu durumun Avusturya-Macaristan açısından doğurduğu sonuç aşağıdakilerden hangisidir?</b>",
 ["Sırbistan'ın amaçları, Avusturya-Macaristan'ın toprak bütünlüğünü tehdit ettiği için iki devlet arasındaki düşmanlık derinleşmiştir.",
  "Avusturya-Macaristan, Güney Slavlarını Sırbistan'a bırakarak Balkanlardaki bütün sorunları çözmüştür.",
  "Avusturya-Macaristan, Sırbistan ile ittifak kurarak Rusya'ya karşı Balkanlarda ortak hareket etmiştir.",
  "Sırbistan'daki bu düşünce, Avusturya-Macaristan'da yaşayan Slavların milliyetçilikten uzaklaşmasını sağlamıştır."],
 ["Metinle çelişir: Avusturya topraklarını bırakmamıştır.", "Ters ilişki: İki devlet düşmandır; Rusya Sırbistan'ı desteklemiştir.", "Ters ilişki: Bu düşünce milliyetçiliği güçlendirmiştir."],
 "Sırp milliyetçiliği, çok uluslu Avusturya-Macaristan'ın varlığını tehdit etmiş ve Saraybosna krizinin zeminini hazırlamıştır.",
 "Slavlar Avusturya sınırında + Sırbistan hepsini istiyor → Avusturya'nın toprak bütünlüğü tehlikede.", beceri="neden-sonuç"))

# 10 H1 söz · zor
S.append(q("bağlam", "zor", "H1",
 "İngiltere Dışişleri Bakanı, 3 Ağustos 1914 akşamı penceresinden sokak lambalarının yakılışını izlerken “Bütün Avrupa'da lambalar sönüyor; ömrümüzde onların yeniden yandığını göremeyeceğiz.” demiştir.\n\n"
 "<b>Bu söz, Ağustos 1914'te yayımlanan “Askerlerimiz yılbaşından önce evlerine dönecek.” manşetiyle karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bakan, savaşın birçok kişinin sandığından daha uzun ve yıkıcı olacağını düşünmüştür.", "Bakan ile gazete, savaşın kısa süreceği konusunda aynı görüştedir.",
  "Bakan, İngiltere'nin savaşa katılmayacağını müjdelemektedir.", "Bakan, Avrupa'da elektrik kesintisi yaşandığını haber vermektedir."],
 ["Kaynakla çelişir: İki görüş birbirine zıttır.", "Kaynakla çelişir: İngiltere ertesi gün savaşa girmiştir.", "Mecaz-gerçek karışıklığı: Lambalar mecazdır."],
 "1914'te savaşın kısa süreceği beklentisi yaygındı; bazı devlet adamları ise uzun ve yıkıcı bir savaştan endişe ediyordu.", "“Lambalar sönüyor” = uzun karanlık dönem; manşet kısa savaş bekliyor.",
 beceri="kaynak yorumlama"))

# 11 Tip3k karar (kitap kapakları) · kolay
S.append(q("görselli", "kolay", "Tip3k",
 "Yukarıdaki üç kitap, okul kütüphanesinin tarih rafında yer almaktadır. Elif, iki farklı ödev için bu kitaplardan yararlanacaktır.\n\n"
 "<b>Elif'in “Üçlü İtilaf'ın oluşumu” ve “Sırp milliyetçiliği” ödevleri için seçmesi gereken kitaplar sırasıyla aşağıdakilerden hangisidir?</b>",
 ["II · III", "I · III", "III · II", "II · I"],
 ["Karıştırılan kavram: I sanayi ve sömürgelerle ilgilidir.", "Ters ilişki: Kitaplar yer değiştirmiş.", "Karıştırılan kavram: Sırp milliyetçiliği I'de değildir."],
 "Bloklaşma ittifaklarla, Sırp milliyetçiliği Balkan milletlerinin bağımsızlık mücadelesiyle ilgilidir.", "İtilaf → II (İttifaklar); Sırp milliyetçiliği → III.",
 g=("ust", "V32", ["I\nSanayi ve Sömürgeler", "II\nAvrupa'da İttifaklar", "III\nBalkan Milletlerinin Bağımsızlık Mücadelesi"], [], 40), beceri="karar"))

# 12 K7 sıralama olay kartları · orta
S.append(q("görselli", "orta", "K7",
 "Yukarıdaki kartlarda “Temmuz Krizi” olarak bilinen sürecin dört aşaması karışık olarak verilmiştir.\n\n<b>Kartların eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["III - I - IV - II", "I - III - IV - II", "III - I - II - IV", "III - IV - I - II"],
 ["Neden-sonuç: Nota suikasttan sonra verilmiştir.", "Neden-sonuç: Rusya'nın seferberliği Avusturya'nın savaş ilanından sonradır.", "Neden-sonuç: Sırbistan notayı aldıktan sonra cevap verebilir."],
 "Suikast (28 Haziran) → nota (23 Temmuz) → Sırbistan'ın kısmi reddi (25 Temmuz) → savaş ilanı (28 Temmuz) → Rusya seferberliği (30 Temmuz).",
 "III suikast → I nota → IV Sırbistan'ın cevabı → II savaş ilanı.",
 g=("gk", "olay_kartlari", ["Avusturya-Macaristan Sırbistan'a ağır şartlar içeren bir nota verdi.", "Avusturya-Macaristan Sırbistan'a savaş ilan etti.",
                            "Saraybosna'da Avusturya-Macaristan veliahdı öldürüldü.", "Sırbistan notanın bir maddesini kabul etmedi."]), kok_tipi="sıralama", beceri="kronoloji"))

O = [
 oy("Grafikte 1914'te Afrika topraklarının paylaşımı verilmiştir: Fransa %35, İngiltere %30, Almanya %9, Belçika %8, Portekiz %7, İtalya %7, bağımsız %4.",
    [("Afrika'da en çok toprağa sahip iki devleti yazınız.", 5, "Fransa ve İngiltere."),
     ("Almanya'nın payının az olmasının nedenini ve bunun Almanya'nın dış politikasına etkisini açıklayınız.", 15,
      "Almanya siyasi birliğini geç (1871) kurduğu için sömürge yarışına geç katıldı (7); yeni sömürge ve pazar arayışı İngiltere ve Fransa ile rekabeti ve gerginliği artırdı (8).")],
    g=("pasta", "Afrika'nın paylaşımı, 1914 (yaklaşık, toprak)", AF)),
 oy("Temmuz 1914'te sırasıyla şunlar yaşandı: Avusturya-Macaristan Sırbistan'a nota verdi; Sırbistan bir maddeyi kabul etmedi; Avusturya-Macaristan savaş ilan etti; Rusya seferberlik ilan etti.",
    [("Avusturya-Macaristan'ın notası hangi olayın ardından verilmiştir?", 5, "Saraybosna suikastı (28 Haziran 1914)."),
     ("Rusya'nın seferberlik ilan etmesinin nedenini açıklayınız.", 10, "Pan-Slavizm politikası gereği Slav Sırbistan'ı korumak ve Avusturya'nın Balkanlarda güçlenmesini engellemek.")]),
 oy("Bir öğrenci şöyle yazmıştır: “Rusya, Pan-Germenizm politikasıyla Balkanlardaki Slav halklarını desteklemiştir.”",
    [("Cümledeki kavram yanlışını düzelterek cümleyi yeniden yazınız.", 5, "Rusya, Pan-Slavizm politikasıyla Balkanlardaki Slav halklarını desteklemiştir."),
     ("Pan-Germenizm politikasını izleyen devleti ve bu politikanın amacını yazınız.", 10, "Almanya; Almanca konuşan toplulukları tek devlet çatısı altında toplamak.")]),
 oy("Sırbistan'da bütün Sırpları ve Güney Slavlarını tek devlette toplama düşüncesi yaygınlaştı; bu toplulukların önemli bir kısmı Avusturya-Macaristan'da yaşıyordu.",
    [("Bu düşüncenin hangi akımın etkisiyle ortaya çıktığını yazınız.", 5, "Milliyetçilik."),
     ("Bu düşüncenin Saraybosna suikastıyla ilişkisini açıklayınız.", 10, "Suikastı bir Sırp milliyetçisi gerçekleştirdi; Sırp milliyetçiliği Avusturya'nın Bosna'daki yönetimine karşıydı ve suikast savaşın bahanesi oldu.")]),
]
if __name__ == "__main__": set_kaydet("1", 7, S, O, tohum=3)
