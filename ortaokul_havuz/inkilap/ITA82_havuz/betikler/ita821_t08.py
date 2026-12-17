from arac import *
import arac
S = []
# 1 K2 renkli blok haritası · orta
S.append(q("görselli", "orta", "K2",
 "Haritada mavi ve kırmızı noktalar savaştan önce kurulan iki karşıt bloğun başkentlerini, beyaz halka ise savaşın başlamasına yol açan olayın yaşandığı şehri göstermektedir.\n\n"
 "<b>Haritaya göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Kırmızı noktalarla gösterilen devletler, Avrupa'nın ortasında yer aldıkları için karşı bloğun devletleri arasında kalmıştır.",
  "Beyaz halkayla gösterilen şehir, mavi bloğun başkentlerinden biridir.",
  "Mavi noktalarla gösterilen devletlerin hepsi birbirine komşudur.",
  "Kırmızı noktalarla gösterilen devletlerin hiçbirinin denize kıyısı yoktur."],
 ["Veri okuma: Saraybosna bir başkent noktası değildir.", "Veri okuma: Londra, Paris ve Petersburg arasında komşuluk yoktur.", "Veri okuma: Roma'nın ve Almanya'nın denize kıyısı vardır."],
 "İttifak devletleri (Almanya, Avusturya-Macaristan, İtalya) Avrupa'nın ortasında, İtilaf devletleri (İngiltere, Fransa, Rusya) onları batıdan ve doğudan çevreliyordu.",
 "Kırmızı: Berlin, Viyana, Roma (orta); mavi: Londra, Paris (batı), Petersburg (doğu).",
 g=("ust", "V01", [], [""]), beceri="harita okuma"))

# 2 K11 hipotez-kanıt · orta
S.append(q("bağlam", "orta", "K11",
 "Can, tarih ödevinde şu hipotezi araştırmaktadır: “Sömürge ve deniz rekabeti, İngiltere'yi Almanya'ya karşı bir bloğun içine itmiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi Can'ın hipotezini destekleyen bir kanıttır?</b>",
 ["Almanya donanmasını büyütüp sömürge aramaya başladıktan sonra İngiltere'nin Fransa (1904) ve Rusya (1907) ile anlaşma yapması",
  "Fransa'nın 1871'de Alsas-Loren'i Almanya'ya bırakması", "Rusya'nın Balkan Slavlarını Pan-Slavizm politikasıyla desteklemesi",
  "İtalya'nın Avusturya-Macaristan'dan Trento ve Trieste'yi istemesi"],
 ["İlgisiz kanıt: İngiltere ile ilgili değildir.", "İlgisiz kanıt: Rusya'nın Balkan politikasıdır.", "İlgisiz kanıt: İtalya'nın toprak isteğidir."],
 "Bir hipotezi destekleyen kanıt, hipotezdeki iki değişkeni (rekabet ve bloklaşma) birbirine bağlamalıdır.",
 "Alman donanması ve sömürge arayışı → İngiltere'nin anlaşmaları.", beceri="kanıt değerlendirme"))

# 3 Tip3k terazi · orta
S.append(q("görselli + bağlam", "orta", "Tip3k",
 "İngiltere, yüzyıllar boyunca Avrupa'da tek bir devletin ya da bloğun aşırı güçlenmesine izin vermeyen “denge politikası” izledi. "
 "Yukarıdaki terazide 20. yüzyılın başında Avrupa'daki güç durumu temsilî olarak gösterilmiştir.\n\n"
 "<b>Denge politikasına göre İngiltere'nin bu durumda vereceği karar aşağıdakilerden hangisidir?</b>",
 ["Hafif kalan kefedeki Fransa ve Rusya'nın yanında yer almak", "Ağır basan kefedeki Almanya'nın yanında yer almak",
  "İki kefedeki devletlerin hepsiyle savaşa girmek", "Avrupa'daki bütün sömürgelerini Almanya'ya bırakmak"],
 ["Ters ilişki: Ağır kefeye katılmak dengeyi daha çok bozar.", "İlgisiz: Denge politikası tek tarafı destekler.", "İlgisiz: Sömürgeleri bırakmak denge politikası değildir."],
 "İngiltere, Almanya'nın güçlenmesine karşı Fransa ve Rusya ile Üçlü İtilaf'ı oluşturmuştur.", "Sol kefe (Almanya ve müttefikleri) ağır → İngiltere sağ kefeye geçer.",
 g=("ust", "V07", ["Almanya ve müttefikleri", "Fransa ve Rusya"], [], 46), beceri="karar"))

# 4 K9 iraksak D/Y · kolay
S.append(q("görselli", "kolay", "K9",
 "Yukarıdaki şemada bir gelişme ve bu gelişmeye bağlanan üç sonuç verilmiştir. Sonuç kutularındaki bilgiler yukarıdan aşağıya doğru (D) ya da yanlış (Y) olarak değerlendirilecektir.\n\n"
 "<b>Doğru değerlendirme aşağıdakilerden hangisidir?</b>",
 ["D - D - Y", "D - Y - Y", "Y - D - Y", "D - D - D"],
 ["Kavram yanılgısı: Batı'da cephe açılması doğrudur.", "Kavram yanılgısı: İngiltere'nin savaşa girmesi doğrudur.", "Kronoloji: Rusya 1917'de, başka sebeplerle savaştan çekilmiştir."],
 "Belçika'nın işgali İngiltere'yi savaşa soktu ve Batı Cephesi'ni açtı; Rusya'nın savaştan çekilmesi 1917 ihtilaliyle ilgilidir.", "D, D, Y.",
 cevap="A", sabit=True, g=("ust", "V09", ["Almanya'nın tarafsız Belçika'yı işgal etmesi (Ağustos 1914)", "İngiltere, Almanya'ya savaş ilan etti.", "Fransa ile Almanya arasında Batı Cephesi açıldı.", "Rusya hemen savaştan çekildi."], [], 44),
 beceri="neden-sonuç"))

# 5 H1 söz · zor
S.append(q("bağlam", "zor", "H1",
 "Belçika'nın tarafsızlığı 1839'da İngiltere, Fransa ve Prusya'nın (Almanya) da imzaladığı bir antlaşmayla güvence altına alınmıştı. "
 "Ağustos 1914'te Alman başbakanı, İngiliz elçisine “Bir kâğıt parçası için mi savaşa gireceksiniz?” demiştir.\n\n<b>Bu sözden aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["Almanya, askerî çıkarları söz konusu olduğunda imzaladığı uluslararası antlaşmaları önemsememiştir.", "Almanya, Belçika'nın tarafsızlığını korumak için İngiltere ile ittifak yapmıştır.",
  "İngiltere, antlaşmayı imzalamadığı için Belçika'yı korumak zorunda değildir.", "Belçika, 1839 antlaşmasıyla Almanya'nın sömürgesi olmuştur."],
 ["Metinle çelişir: Almanya Belçika'yı işgal etmiştir.", "Metinle çelişir: İngiltere antlaşmayı imzalamıştır.", "Metinle çelişir: Antlaşma tarafsızlığı güvenceye alır."],
 "Almanya'nın Belçika'nın tarafsızlığını çiğnemesi, antlaşmanın güvencesini veren İngiltere'nin savaşa girmesine yol açmıştır.",
 "“Kâğıt parçası” = antlaşmayı küçümseme.", beceri="kaynak yorumlama"))

# 6 K4 hesap grafik · zor
S.append(q("grafikli", "zor", "K4",
 "Grafikte 1914'te bazı devletlerin sömürgeleriyle birlikte yaklaşık nüfusları temsilî olarak verilmiştir. İngiltere, Fransa ve Rusya İtilaf; Almanya, Avusturya-Macaristan ve Osmanlı Devleti İttifak bloğunda yer almıştır.\n\n"
 "<b>Grafiğe göre İtilaf bloğundaki üç devletin toplam nüfusu, İttifak bloğundaki üç devletin toplam nüfusunun yaklaşık kaç katıdır?</b>",
 ["3", "4", "5", "7"],
 ["İşlem hatası: Toplamlar yanlış alınmış.", "İşlem hatası: Bir devlet unutulmuş.", "Veri okuma: Yalnız İngiltere toplam alınmış ya da bölme yanlış."],
 "İtilaf devletleri geniş sömürgeleri sayesinde insan ve ham madde kaynakları bakımından üstündü.",
 "İtilaf 440 + 90 + 170 = 700; İttifak 70 + 50 + 20 = 140; 700 ÷ 140 = 5.", cevap="C", sabit=True,
 g=("bar", "Sömürgeleriyle birlikte nüfus, 1914 (temsilî)", ["İngiltere", "Fransa", "Rusya", "Almanya", "Avusturya-Macaristan", "Osmanlı"], [440, 90, 170, 70, 50, 20], "milyon kişi",
    dict(renkler=["#2f6496", "#2f6496", "#2f6496", "#9b1d3a", "#9b1d3a", "#9b1d3a"])), beceri="grafik yorumlama"))

# 7 K8 kavram tablosu (V31) · kolay
S.append(q("görselli", "kolay", "K8",
 "Yukarıdaki tabloda savaşın başlamasıyla ilgili bazı kavramlar, anlamları ve örnekleri verilmiş; bir hücre boş bırakılmıştır.\n\n<b>Tablodaki boş hücreye aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Rusya'nın Temmuz 1914'te ordusunu savaşa hazırlaması", "Avusturya-Macaristan'ın Sırbistan'a verdiği nota", "Bosna-Hersek'in 1908'de Avusturya-Macaristan'a katılması", "Fas krizlerinin yaşanması"],
 ["Karıştırılan kavram: Ültimatom örneğidir.", "Karıştırılan kavram: İlhak örneğidir.", "İlgisiz: Sömürge krizidir."],
 "Seferberlik, devletin ordusunu ve kaynaklarını savaşa hazırlamasıdır.", "Boş hücre seferberlik satırındadır.",
 g=("gk", "tablo_svg", ["Kavram", "Anlamı", "Örnek"], [["Ültimatom", "Son uyarı niteliğindeki nota", "Avusturya-Macaristan'ın Sırbistan'a verdiği nota"], ["Seferberlik", "Orduyu savaşa hazırlama", "?"], ["İlhak", "Bir toprağı ülkesine katma", "Bosna-Hersek'in Avusturya-Macaristan'a katılması"]], [84, 116, 188]),
 beceri="kavram"))

# 8 K3 olumsuz harita · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada bazı başkentler numaralarla gösterilmiştir: 1 Berlin, 2 Viyana, 3 Roma, 4 Londra, 5 Paris, 6 Petersburg, 7 Brüksel, 8 İstanbul.\n\n"
 "<b>Savaş başladığında, Ağustos 1914'te tarafsızlığını ilan eden devletlerin başkentleri arasında aşağıdakilerden hangisi <u>yoktur</u>?</b>",
 ["1", "3", "7", "8"],
 ["Doğru bilgi: İtalya başlangıçta tarafsız kalmıştır.", "Doğru bilgi: Belçika tarafsız bir ülkeydi.", "Doğru bilgi: Osmanlı Devleti Ağustos 1914'te tarafsızlığını ilan etmişti."],
 "Almanya savaşın başından itibaren savaşan taraftı; İtalya, Belçika ve Osmanlı Devleti başlangıçta tarafsızdı.", "1 Berlin → Almanya savaşmaktadır.", cevap="A", sabit=True,
 g=("ust", "V21", [], ["1", "2", "3", "4", "5", "6", "7", "8"]), beceri="harita okuma"))

# 9 K13 görüş (kartlar) · orta
S.append(q("görselli + bağlam", "orta", "K13",
 "Sınıfta “Birinci Dünya Savaşı'nın sorumlusu kimdir?” konulu bir tartışma yapılmış, üç öğrencinin görüşü yukarıda verilmiştir.\n\n"
 "<b>Hangi öğrenci kanıta dayanmayan bir aşırı genelleme yapmıştır?</b>",
 ["Zeynep", "Can", "Elif", "Can ve Elif"],
 ["Kavram yanılgısı: Bloklaşma bilgisiyle desteklenen bir görüştür.", "Kavram yanılgısı: Almanya'nın destek sözü bilinen bir olgudur.", "Kavram yanılgısı: İki görüş de kanıta dayanır."],
 "Savaşın birçok uzun vadeli sebebi ve birçok devletin payı vardır; tek bir devleti sorumlu tutmak aşırı genellemedir.", "Zeynep'in “hiçbir payı yoktur” ifadesi aşırı genellemedir.",
 g=("gk", "kartlar", [("Can", "Bloklar yüzünden sorumluluk birçok devlete aittir.", 0), ("Elif", "Almanya'nın Avusturya'ya koşulsuz destek vermesi krizi büyüttü.", 1),
                      ("Zeynep", "Savaşın tek sorumlusu Sırbistan'dır; diğer devletlerin hiçbir payı yoktur.", 2)]), beceri="değerlendirme"))

# 10 Tip3c uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Almanya'nın savaş planı, Fransa'yı Belçika üzerinden kuzeyden kuşatarak birkaç hafta içinde yenmeye ve ardından ordusunu Rusya'ya çevirmeye dayanıyordu. "
 "Bu plan nedeniyle Belçika'yı işgal eden Almanya, İngiltere'yi de karşısında buldu.\n\n<b>Almanya Belçika'nın tarafsızlığını çiğnemeseydi aşağıdakilerden hangisi gerçekleşebilirdi?</b>",
 ["İngiltere'nin savaşa girmesi için doğrudan bir gerekçe ortadan kalkacağından İngiltere savaşa daha geç katılabilir ya da katılmayabilirdi.",
  "Rusya, Sırbistan'ı desteklemekten vazgeçerek Almanya ile ittifak kurardı.",
  "Saraybosna suikastı yaşanmaz ve Avusturya-Macaristan Sırbistan'a savaş açmazdı.",
  "Fransa, Alsas-Loren'i geri almak için Almanya'nın yanında savaşa girerdi."],
 ["Dayanaksız: Rusya'nın tutumu Belçika ile ilgili değildir.", "Kronoloji: Suikast Belçika'nın işgalinden önce olmuştur.", "Ters ilişki: Fransa Almanya'nın düşmanıdır."],
 "Belçika'nın işgali, İngiltere'nin savaşa girmesinin doğrudan gerekçesi olmuştur.", "Varsayım Belçika işgalini kaldırır → İngiltere'nin doğrudan gerekçesi kalkar.",
 beceri="varsayım"))

# 11 K1 öncüllü sahne · orta
S.append(q("öncüllü + görselli", "orta", "K1",
 "Yukarıdaki görselde 1914 öncesinde Avrupa'daki iki bloğun durumu temsilî olarak canlandırılmıştır.\n\n"
 "Görsele göre,\nI. Bloklar birbirine karşı silahlanmıştır.\nII. Silah yığınları, devletler arasındaki güvensizliği yansıtmaktadır.\n"
 "III. Silahlanma yarışı, Avrupa'da kalıcı barışı güvence altına almıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 ["Eksik adım: Karşılıklı yığınak güvensizliği gösterir.", "Ters ilişki: Silahlanma barışı değil savaşı yaklaştırmıştır.", "Ters ilişki: III yanlıştır."],
 "Silahlı barış döneminde bloklar arasındaki güvensizlik silahlanmayı, silahlanma da savaş tehlikesini artırmıştır.", "İki tarafta top ve mermi → I, II; III yanlış.",
 cevap="C", sabit=True, g=("ust", "V05", ["Üçlü İtilaf", "Üçlü İttifak"], [], 50), beceri="görsel yorumlama"))

# 12 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Birinci Dünya Savaşı öncesinde Balkanlarda ve Kuzey Afrika'da bazı gelişmeler yaşanmıştır:\n\n"
 "I. Balkan Savaşları'nın başlaması\nII. Avusturya-Macaristan'ın Bosna-Hersek'i ilhak etmesi\nIII. Saraybosna suikastı\nIV. İtalya'nın Trablusgarp'a saldırması\n\n"
 "<b>Bu gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "II - IV - III - I"],
 ["Kronoloji: İlhak (1908) Trablusgarp'tan (1911) öncedir.", "Kronoloji: Trablusgarp (1911) Balkan Savaşları'ndan (1912) öncedir.", "Kronoloji: Suikast (1914) en son olaydır."],
 "1908 Bosna-Hersek'in ilhakı, 1911 Trablusgarp Savaşı, 1912 Balkan Savaşları, 1914 Saraybosna suikastı.", "1908 → 1911 → 1912 → 1914.",
 kok_tipi="sıralama", beceri="kronoloji"))

O = [
 oy("İngiltere, Avrupa'da tek bir devletin ya da bloğun aşırı güçlenmesine izin vermeyen bir “denge politikası” izlemiştir.",
    [("Bu politikaya göre İngiltere'nin 20. yüzyılın başında kime karşı tavır aldığını yazınız.", 5, "Hızla güçlenen Almanya'ya (ve müttefiklerine)."),
     ("Denge politikasının Üçlü İtilaf'ın oluşmasına etkisini açıklayınız.", 10, "İngiltere, Almanya'yı dengelemek için eski rakipleri Fransa (1904) ve Rusya (1907) ile anlaştı; böylece Üçlü İtilaf tamamlandı.")]),
 oy("Alman başbakanı, Belçika'nın tarafsızlığını güvenceye alan 1839 antlaşması için “Bir kâğıt parçası için mi savaşacaksınız?” demiştir.",
    [("Bu sözün söylendiği sırada Almanya'nın yaptığı askerî hareketi yazınız.", 5, "Fransa'ya ulaşmak için tarafsız Belçika'yı işgal etmesi."),
     ("Bu olayın İngiltere'nin savaşa girmesine etkisini açıklayınız.", 10, "İngiltere, antlaşmanın güvencesini veren devlet olarak tarafsızlığın çiğnenmesini savaş sebebi saydı ve 4 Ağustos 1914'te Almanya'ya savaş ilan etti.")]),
 oy("Grafikte 1914'te sömürgeleriyle birlikte nüfuslar verilmiştir: İngiltere 440, Fransa 90, Rusya 170, Almanya 70, Avusturya-Macaristan 50, Osmanlı 20 (milyon).",
    [("İtilaf ve İttifak bloklarındaki bu üçer devletin toplam nüfuslarını hesaplayınız.", 5, "İtilaf 700 milyon, İttifak 140 milyon."),
     ("Sömürgelerin İtilaf devletlerine savaşta sağladığı iki avantajı yazınız.", 10, "Asker (insan gücü), ham madde, gıda, para/kaynak, stratejik üsler… herhangi ikisi (5+5).")],
    g=("bar", "Sömürgeleriyle birlikte nüfus, 1914 (temsilî)", ["İngiltere", "Fransa", "Rusya", "Almanya", "Avusturya-Macaristan", "Osmanlı"], [440, 90, 170, 70, 50, 20], "milyon kişi",
       dict(renkler=["#2f6496", "#2f6496", "#2f6496", "#9b1d3a", "#9b1d3a", "#9b1d3a"]))),
 oy("Bir öğrenci, “Savaşın tek sorumlusu Sırbistan'dır; diğer devletlerin hiçbir payı yoktur.” demiştir.",
    [("Bu görüşün neden aşırı genelleme olduğunu açıklayınız.", 10, "Savaşın sömürgecilik, milliyetçilik, bloklaşma ve silahlanma gibi uzun vadeli sebepleri ve birçok devletin kararları vardır; tek devlete yüklenemez."),
     ("Savaşın genişlemesinde payı olan iki devlet ve bu devletlerin birer kararını yazınız.", 10, "Örnek: Avusturya-Macaristan (savaş ilanı), Almanya (koşulsuz destek, Belçika'nın işgali), Rusya (seferberlik)… doğru iki eşleştirme (5+5).")]),
]
if __name__ == "__main__": set_kaydet("1", 8, S, O, tohum=0)
