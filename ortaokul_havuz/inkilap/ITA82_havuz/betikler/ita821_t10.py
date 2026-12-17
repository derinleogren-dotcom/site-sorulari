from arac import *
import arac
S = []
# 1 K2 · orta
S.append(q("bağlam", "orta", "K2",
 "İngiltere ile Fransa, Afrika'daki sömürgeler yüzünden uzun süre anlaşmazlık yaşamıştı. 1904'te imzaladıkları anlaşmayla Fransa, İngiltere'nin Mısır'daki; İngiltere de Fransa'nın Fas'taki üstünlüğünü tanıdı.\n\n"
 "<b>Bu anlaşmanın Birinci Dünya Savaşı öncesindeki gelişmelere etkisi aşağıdakilerden hangisidir?</b>",
 ["Sömürge sorunlarını çözen İngiltere ile Fransa, Almanya'ya karşı yakınlaşmıştır.", "İngiltere ile Fransa, Mısır ve Fas'ı Almanya'ya bırakmıştır.",
  "Fransa, Alsas-Loren'i İngiltere'nin desteğiyle 1904'te geri almıştır.", "İngiltere, bu anlaşmayla Üçlü İttifak'a katılmıştır."],
 ["Metinle çelişir: Bölgeler İngiltere ve Fransa'da kalmıştır.", "Kronoloji: Alsas-Loren 1919'da Fransa'ya dönmüştür.", "Karıştırılan kavram: İngiltere İtilaf bloğunu oluşturmuştur."],
 "Eski rakiplerin sömürge sorunlarını çözmesi, Almanya'ya karşı Üçlü İtilaf'ın temelini atmıştır.", "Karşılıklı tanıma → anlaşmazlık bitti → yakınlaşma."))

# 2 K5 · orta
S.append(q("bağlam", "orta", "K5",
 "Asya'da uzun süre rekabet eden İngiltere ve Rusya, 1907'de bir anlaşma imzaladı. Buna göre İran, kuzeyde Rusya'nın, güneyde (Basra Körfezi kıyısında) İngiltere'nin nüfuz bölgesi olarak ayrıldı; ortası tarafsız bırakıldı.\n\n"
 "<b>Anlaşmaya göre İran'ın kuzeyi ve güneyi ile anlaşmanın bloklaşmaya etkisi aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Kuzey: Rusya · Güney: İngiltere · Etkisi: Üçlü İtilaf tamamlandı", "Kuzey: İngiltere · Güney: Rusya · Etkisi: Üçlü İtilaf tamamlandı",
  "Kuzey: Rusya · Güney: İngiltere · Etkisi: Üçlü İttifak kuruldu", "Kuzey: Rusya · Güney: Almanya · Etkisi: Üçlü İtilaf dağıldı"],
 ["Ters ilişki: Bölgeler yer değiştirmiş.", "Kronoloji: Üçlü İttifak 1882'de kurulmuştu.", "Metinle çelişir: Almanya anlaşmada yoktur."],
 "1907 İngiliz-Rus anlaşmasıyla Üçlü İtilaf tamamlanmıştır.", "Kuzey Rusya, güney İngiltere; İngiltere'nin Fransa (1904) ve Rusya (1907) ile anlaşması → İtilaf.",
 beceri="neden-sonuç"))

# 3 K11 hipotez-kanıt · orta
S.append(q("bağlam", "orta", "K11",
 "Elif'in tarih projesindeki hipotez şudur: “20. yüzyılın başında petrol, büyük devletlerin Orta Doğu'ya ilgisini artırmıştır.”\n\n<b>Aşağıdakilerden hangisi Elif'in hipotezini destekleyen bir kanıt olarak kullanılabilir?</b>",
 ["İngiltere'nin 1912'de savaş gemilerinde kömür yerine petrol kullanmaya başlaması ve Basra çevresindeki petrol imtiyazlarıyla ilgilenmesi",
  "Fransa'nın Alsas-Loren'deki kömür ve demir madenlerini kaybetmesi", "Rusya'nın Balkan Slavlarını desteklemesi", "İtalya'nın Trablusgarp'ı işgal etmesi"],
 ["İlgisiz kanıt: Avrupa'daki madenlerle ilgilidir.", "İlgisiz kanıt: Petrol ve Orta Doğu ile ilgili değildir.", "İlgisiz kanıt: Kuzey Afrika ile ilgilidir; petrolle bağlantı kurulmamıştır."],
 "Kanıt, hipotezdeki iki öğeyi (petrol ve Orta Doğu'ya ilgi) birlikte içermelidir.", "Gemilerde petrol + Basra imtiyazları.", beceri="kanıt değerlendirme"))

# 4 K7 karşılaştırma çizgi grafiği · zor
S.append(q("grafikli", "zor", "K7",
 "Grafikte İngiltere ve Almanya'nın sahip olduğu sömürge topraklarının 1880-1914 yılları arasındaki değişimi temsilî olarak verilmiştir.\n\n"
 "<b>Grafikteki iki devletin durumu karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?</b>",
 ["Almanya 1880'den sonra sömürge edinmeye başlamış, ancak İngiltere ile arasındaki büyük fark kapanmamıştır.", "Almanya 1914'te İngiltere'den daha fazla sömürge toprağına sahip olmuştur.",
  "İngiltere'nin sömürge toprakları 1880-1914 arasında sürekli azalmıştır.", "İki devlet de 1900'den sonra hiç yeni toprak edinmemiştir."],
 ["Veri okuma: Almanya 3, İngiltere 33'tür.", "Veri okuma: İngiltere'nin toprakları artmıştır.", "Veri okuma: İki çizgi de 1900'den sonra yükselir."],
 "Sömürge yarışına geç katılan Almanya'nın küçük payı, onu yeni topraklar aramaya ve İngiltere ile rekabete itmiştir.", "Almanya 0 → 3; İngiltere 22 → 33; fark 22'den 30'a çıkmış.",
 g=("cizgi", "Sömürge toprakları (milyon km², temsilî)", ["1880", "1890", "1900", "1914"], [("İngiltere", [22, 27, 30, 33], 0), ("Almanya", [0, 2.5, 2.7, 3], 1)], "milyon km²"),
 beceri="grafik yorumlama"))

# 5 K10 basamak · kolay
S.append(q("görselli", "kolay", "K10",
 "Yukarıdaki basamaklarda Sanayi İnkılabı'ndan savaşa giden süreç soldan sağa doğru verilmiştir. Basamaklardan birine yanlış bilgi yazılmıştır.\n\n<b>Yanlış bilgi hangi basamaktadır?</b>",
 ["2", "3", "4", "5"],
 ["Kavram yanılgısı: Ham madde ve pazar ihtiyacı doğrudur.", "Kavram yanılgısı: Sömürge rekabeti doğrudur.", "Kavram yanılgısı: Bloklaşma ve silahlanma doğrudur."],
 "Sanayi İnkılabı üretimi artırmıştır; artan üretim ham madde ve pazar ihtiyacını doğurmuştur.", "2. basamak “üretim azaldı” yanlıştır.", cevap="A", sabit=True,
 g=("ust", "V28", ["1. Sanayi İnkılabı", "2. Avrupa'da üretim azaldı.", "3. Ham madde ve pazar ihtiyacı arttı.", "4. Sömürge rekabeti başladı.", "5. Bloklaşma ve silahlanma hızlandı."], [], 40),
 beceri="hata bulma"))

# 6 K3 olumsuz yakınsak · kolay
S.append(q("görselli", "kolay", "K3",
 "Yukarıdaki şemada Almanya'nın sömürge arayışına yol açan sebepler sonuç kutusuna bağlanmıştır.\n\n<b>Şemadaki sebep kutularından hangisi Almanya'nın sömürge arayışının sebebi olarak <u>gösterilemez</u>?</b>",
 ["Alsas-Loren'i kaybetmesi", "Siyasi birliğini geç kurması", "Hızla sanayileşmesi", "Ham madde ihtiyacının artması"],
 ["Doğru sebep: Geç birlik sömürge yarışına geç kalmaya yol açmıştır.", "Doğru sebep: Sanayi sömürge ihtiyacını doğurmuştur.", "Doğru sebep: Ham madde sömürge arayışının temelidir."],
 "Alsas-Loren'i kaybeden Almanya değil Fransa'dır; Almanya bölgeyi 1871'de almıştır.", "Alsas-Loren → Fransa'nın kaybı.",
 g=("ust", "V35", ["Siyasi birliğini geç kurması", "Hızla sanayileşmesi", "Nüfusunun artması", "Ham madde ihtiyacının artması", "Alsas-Loren'i kaybetmesi", "Almanya'nın sömürge arayışı"], [], 46),
 beceri="neden-sonuç"))

# 7 K13 görüş kartlar · orta
S.append(q("görselli + bağlam", "orta", "K13",
 "Öğretmen, “Milliyetçilik akımı 19. ve 20. yüzyılda Avrupa'yı nasıl etkiledi?” diye sormuş; üç öğrencinin cevabı yukarıda verilmiştir.\n\n<b>Hangi öğrencilerin cevabı doğrudur?</b>",
 ["Can ve Elif", "Yalnız Can", "Yalnız Kerem", "Elif ve Kerem"],
 ["Eksik adım: Elif'in cevabı da doğrudur.", "Aşırı genelleme: Milliyetçilik yalnız Balkanları etkilememiştir.", "Aşırı genelleme: Kerem'in cevabı yanlıştır."],
 "Milliyetçilik, Almanya ve İtalya'da birleştirici; Osmanlı, Avusturya-Macaristan ve Rusya gibi çok uluslu devletlerde parçalayıcı olmuştur.", "Can D, Elif D, Kerem Y.",
 g=("gk", "kartlar", [("Can", "Milliyetçilik, Almanya ve İtalya'nın siyasi birliğini kurmasını sağladı.", 0), ("Elif", "Milliyetçilik, çok uluslu imparatorlukları parçalanma tehlikesiyle karşı karşıya bıraktı.", 1),
                      ("Kerem", "Milliyetçilik yalnız Balkanları etkiledi; Avrupa'nın geri kalanında hiçbir etkisi olmadı.", 3)]), beceri="değerlendirme"))

# 8 K12 ağaç (V15) · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak aşağıdaki yargılar doğru (D) ya da yanlış (Y) olarak değerlendirilecektir.\n\n"
 "Y1: İngiltere ile Fransa, 1904'te sömürgelerle ilgili anlaşmazlıklarını çözdü.\nY2: İngiltere ile Rusya, 1907'de Asya'daki rekabetleri konusunda anlaştı.\n"
 "Y3: Bu iki anlaşma, Almanya'yı Üçlü İtilaf'a kattı.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "4", "6"],
 ["Kavram yanılgısı: Y3 doğru sanılmış (D-D-D).", "Kavram yanılgısı: Y2 yanlış sanılmış (D-Y-Y).", "Kavram yanılgısı: Y1 yanlış sanılmış (Y-D-Y)."],
 "1904 ve 1907 anlaşmaları Üçlü İtilaf'ı Almanya'ya karşı tamamlamıştır; Almanya İttifak'tadır.", "D → D → Y = 2.",
 cevap="B", sabit=True, g=("ust", "V15", ["Y1", "Y2", "Y2", "Y3", "Y3", "Y3", "Y3"], [], 60, arac.agac_ek()), beceri="değerlendirme"))

# 9 K9 D/Y kartlar · kolay
S.append(q("görselli", "kolay", "K9",
 "Yukarıdaki kartlarda silahlanma yarışıyla ilgili bilgiler verilmiştir. Bilgiler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirilecektir.\n\n<b>Doğru değerlendirme aşağıdakilerden hangisidir?</b>",
 ["D - Y - D", "D - D - D", "Y - Y - D", "D - Y - Y"],
 ["Kavram yanılgısı: Almanya donanma yarışının taraflarından biridir.", "Kavram yanılgısı: Dretnot bilgisi doğrudur.", "Kavram yanılgısı: Askerî harcamalar artmıştır."],
 "İngiltere 1906'da yeni tip zırhlı Dretnot'u denize indirdi; Almanya da benzer gemiler yaparak yarışa katıldı; askerî harcamalar arttı.", "D, Y, D.",
 cevap="A", sabit=True, g=("ust", "V30", ["İngiltere 1906'da “Dretnot” adlı yeni tip büyük savaş gemisini denize indirdi.", "Almanya, deniz silahlanma yarışına hiç katılmadı.",
                                          "Silahlanma yarışında devletlerin askerî harcamaları arttı."], [], 46, arac.kart_ek(3, "123")), beceri="değerlendirme"))

# 10 K1 öncüllü gazete · orta
S.append(q("öncüllü + görselli", "orta", "K1",
 "Yukarıda Ekim 1914'te yayımlanan bir gazete haberi canlandırılmıştır.\n\n"
 "Habere göre,\nI. Savaş, Avrupa dışındaki halkları da etkilemiştir.\nII. İngiltere, sömürgelerinin insan gücünden yararlanmıştır.\n"
 "III. Hindistan, İttifak devletlerinin yanında savaşmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 ["Eksik adım: Askerlerin İngiltere ordusunda olması II'yi gösterir.", "Belgeyle çelişir: Hint askerleri İngiltere'nin yanında, Almanya'ya karşı savaşmıştır.", "Belgeyle çelişir: III yanlıştır."],
 "Sömürgeler, İtilaf devletlerine asker ve ham madde sağlamış; savaş dünyanın her yerinden insanları etkilemiştir.", "Hint askerleri İngiliz ordusunda Fransa'da → I, II.",
 cevap="C", sabit=True, g=("ust", "V16", ["HİNT ASKERLERİ CEPHEDE", "Sömürgelerden gelen birlikler Fransa'ya ulaştı",
                                          "İngiltere'nin Hindistan'dan getirdiği on binlerce asker, Almanya'ya karşı savaşmak üzere Fransa'daki cepheye gönderildi."], [], 42),
 beceri="kaynak yorumlama"))

# 11 Tip3c uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Almanya siyasi birliğini 1871'de kurdu. Bu tarihte Asya ve Afrika'daki toprakların önemli bir kısmı İngiltere ve Fransa tarafından paylaşılmıştı.\n\n"
 "<b>Almanya siyasi birliğini 19. yüzyılın başında kurmuş olsaydı aşağıdakilerden hangisi beklenebilirdi?</b>",
 ["Sömürge yarışına erken katılarak paylaşımdan daha büyük pay alabilir, yeni sömürge arayışı daha az gerginlik yaratabilirdi.",
  "Sanayileşmeyi tamamen bırakır, ham madde ve pazar ihtiyacı duymazdı.", "Fransa ile Alsas-Loren sorunu hiç yaşanmaz, Fransa Almanya'nın müttefiki olurdu.",
  "Pan-Slavizm politikasını benimseyerek Rusya ile birlikte Balkanlara yönelirdi."],
 ["İlgisiz: Erken birlik sanayileşmeyi engellemez.", "Dayanaksız: Alsas-Loren ayrı bir savaşın sonucudur.", "Karıştırılan kavram: Pan-Slavizm Rusya'nın politikasıdır."],
 "Almanya'nın sömürge yarışına geç katılması, onu paylaşılmış dünyada yeni toprak arayan saldırgan bir güce dönüştürmüştür.",
 "Varsayım geç birliği kaldırır → erken paylaşım → daha büyük pay.", beceri="varsayım"))

# 12 K6 eşleştirme (V13) · kolay
S.append(q("görselli", "kolay", "K6",
 "Yukarıdaki şemanın solunda Birinci Dünya Savaşı öncesinde imzalanan bazı antlaşmalar, sağında bu antlaşmaların tarafları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-a, 3-d, 4-c", "1-b, 2-d, 3-c, 4-a"],
 ["Karıştırılan kavram: 1882 ve 1894 antlaşmalarının tarafları karıştırılmış.", "Karıştırılan kavram: 1894 ile 1904 karıştırılmış.", "Karıştırılan kavram: 1904 ile 1907 karıştırılmış."],
 "1882 Almanya-Avusturya-İtalya; 1894 Fransa-Rusya; 1904 İngiltere-Fransa; 1907 İngiltere-Rusya.", "1-b, 2-d, 3-a, 4-c.",
 g=("ust", "V13", ["1882 Antlaşması", "1894 Antlaşması", "1904 Anlaşması", "1907 Anlaşması", "İngiltere - Fransa", "Almanya - Avusturya-Macaristan - İtalya", "İngiltere - Rusya", "Fransa - Rusya"], [], 46, arac.eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="eşleştirme"))

O = [
 oy("1904'te İngiltere ile Fransa, 1907'de İngiltere ile Rusya sömürge sorunlarını çözen anlaşmalar imzaladı.",
    [("Bu anlaşmalar sonucunda oluşan bloğun adını yazınız.", 5, "Üçlü İtilaf."),
     ("Uzun süre birbirinin rakibi olan bu devletleri yakınlaştıran ortak kaygıyı açıklayınız.", 10, "Hızla güçlenen, donanmasını büyüten ve sömürge arayan Almanya'nın Avrupa'daki dengeyi bozma tehlikesi.")]),
 oy("Grafikte 1914'te İngiltere'nin yaklaşık 33, Almanya'nın yaklaşık 3 milyon km² sömürge toprağı olduğu görülmektedir.",
    [("İki devletin sömürge toprakları arasındaki farkı hesaplayınız.", 5, "30 milyon km²."),
     ("Bu farkın iki devlet arasındaki ilişkiye etkisini açıklayınız.", 10, "Almanya yeni sömürge, pazar ve ham madde ararken İngiltere üstünlüğünü korumak istedi; ekonomik ve deniz rekabeti düşmanlığa dönüştü.")],
    g=("cizgi", "Sömürge toprakları (milyon km², temsilî)", ["1880", "1890", "1900", "1914"], [("İngiltere", [22, 27, 30, 33], 0), ("Almanya", [0, 2.5, 2.7, 3], 1)], "milyon km²")),
 oy("Milliyetçilik akımı Almanya ve İtalya'da farklı, Osmanlı Devleti ve Avusturya-Macaristan'da farklı sonuçlar doğurmuştur.",
    [("Milliyetçiliğin Almanya ve İtalya'daki etkisini yazınız.", 5, "Birleştirici oldu; siyasi birliklerini kurdular (1870-1871)."),
     ("Milliyetçiliğin Avusturya-Macaristan'daki etkisini ve bunun savaşın çıkmasıyla ilişkisini açıklayınız.", 15, "Çok uluslu yapıda ayrılıkçı hareketleri güçlendirdi (5); Sırp milliyetçiliği Avusturya ile çatıştı (5); Saraybosna suikastı savaşı başlattı (5).")]),
]
if __name__ == "__main__": set_kaydet("1", 10, S, O, tohum=2)
