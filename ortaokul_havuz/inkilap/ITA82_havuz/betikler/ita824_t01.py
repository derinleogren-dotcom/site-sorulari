from arac import *
S = []
MUF = (["Çiftçi", "Esnaf", "Terhis edilmiş asker", "Diğer"], [40, 16, 20, 4])

# 1 K2 köy meydanı · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1919'da bir Anadolu köyünün meydanında toplanan insanlar ve cephane sandıkları yüklenmiş bir kağnı canlandırılmıştır.\n\n<b>Görseldeki durum aşağıdakilerden hangisini en iyi yansıtır?</b>",
 ["Kuvâ-yı Millîye'nin halkın gönüllü katılımıyla oluşmasını", "Osmanlı ordusunun Mondros'tan sonra güçlendirilmesini",
  "İtilaf devletlerinin köylere yardım göndermesini", "Halkın işgallere karşı tepkisiz kalmasını"],
 ["Ters bilgi: Ordu Mondros ile terhis edilmiştir.", "Dayanaksız: Görselde İtilaf yardımı yoktur.", "Ters bilgi: Halk direnişe hazırlanmaktadır."],
 "Kuvâ-yı Millîye, işgallere karşı halkın kendi imkânlarıyla ve gönüllü olarak kurduğu silahlı birliklerdir.", "Gönüllü halk + cephane → Kuvâ-yı Millîye.",
 g=("ust", "V03", [], [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Aşağıda bazı gelişmeler verilmiştir:\n\n"
 "I. Mondros ile Osmanlı ordusunun terhis edilmesi\nII. İstanbul hükûmetinin işgallere karşı etkili bir tepki göstermemesi\n"
 "III. İzmir'in Yunanlar tarafından işgal edilmesi\nIV. Türkiye Büyük Millet Meclisinin açılması\n\n"
 "<b>Bunlardan hangileri Kuvâ-yı Millîye'nin ortaya çıkmasında etkili olmuştur?</b>",
 ["I, II ve III", "I ve II", "II ve IV", "I, III ve IV"],
 ["Eksik değerlendirme: İzmir'in işgali de etkilidir.", "Kronoloji: TBMM Kuvâ-yı Millîye'den sonra açılmıştır.", "Kronoloji: IV, Kuvâ-yı Millîye'nin oluşumundan sonradır."],
 "Ordunun dağıtılması, hükûmetin halkı koruyamaması ve İzmir'in işgali halkı kendi silahlı birliklerini kurmaya yöneltmiştir.", "I, II, III; TBMM 1920.", cevap="A", beceri="neden-sonuç"))

# 3 K3 Batı Anadolu haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiş, İzmir turuncu nokta ile işaretlenmiştir (1 Ayvalık, 2 Ödemiş, 3 Aydın, 4 Balıkesir, 5 Alaşehir). Kesik oklar İzmir'den iç bölgelere uzanmaktadır.\n\n"
 "<b>Haritayla ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Bu bölgedeki Kuvâ-yı Millîye birlikleri esas olarak Fransızlara karşı savaşmıştır.", "1 numaralı yerde Yunanlara karşı ilk silahlı direnişlerden biri yapılmıştır.",
  "4 ve 5 numaralı yerlerde Kuvâ-yı Millîye'yi düzenlemek için kongreler toplanmıştır.", "Oklar, Yunanların İzmir'den iç bölgelere ilerleyişini gösterebilir."],
 ["Doğru bilgi: Ayvalık'ta Yüzbaşı Ali Bey direnişi başlatmıştır.", "Doğru bilgi: Balıkesir ve Alaşehir kongreleri toplanmıştır.", "Doğru bilgi: Yunanlar İzmir'den iç bölgelere ilerlemiştir."],
 "Batı Anadolu'daki Kuvâ-yı Millîye Yunanlara karşı savaşmıştır; Fransızlara karşı direniş Güney'dedir.", "Batı → Yunan, Fransız değil.",
 g=("ust", "V01", [], ["1", "2", "3", "4", "5"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1919'da kurulan 80 kişilik bir Kuvâ-yı Millîye müfrezesine katılanların mesleklere göre dağılımı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre terhis edilmiş askerler müfrezenin yüzde kaçını oluşturmaktadır?</b>",
 ["%15", "%20", "%25", "%40"],
 ["Hesap hatası: Esnaf oranına yakın bir değer alınmış.", "Hesap hatası: Kişi sayısı yüzde gibi okunmuş.", "Hesap hatası: Çiftçilerin oranı alınmış."],
 "Kuvâ-yı Millîye'ye çiftçisinden esnafına, terhis edilmiş askerinden memuruna kadar her kesimden gönüllüler katılmıştır.", "20 ÷ 80 = %25.", cevap="C",
 g=("bar", "Müfrezeye katılanlar (temsilî)", MUF[0], MUF[1], "kişi"), beceri="hesaplama"))

# 5 K6 eşleştirme 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Kuvâ-yı Millîye döneminde öne çıkan bazı kişiler, sağ sütununda mücadele ettikleri yerler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-d, 2-a, 3-c, 4-b"],
 ["Karıştırılan yer: Maraş ile Antep yer değiştirmiş.", "Karıştırılan yer: Ayvalık ile İzmir yer değiştirmiş.", "Karıştırılan yer: Sütçü İmam Maraş'ta mücadele etmiştir."],
 "Sütçü İmam Maraş'ta, Şahin Bey Antep'te, Yüzbaşı Ali Bey Ayvalık'ta, Hasan Tahsin İzmir'de mücadele etmiştir.", "1-c, 2-a, 3-d, 4-b.",
 g=("ust", "V15", ["Sütçü İmam", "Şahin Bey", "Yüzbaşı Ali Bey", "Hasan Tahsin", "Antep", "İzmir", "Maraş", "Ayvalık"], [], 40, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 6 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Kuvâ-yı Millîye ile ilgili bazı gelişmeler tarih sırasıyla verilmiş, ilk kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İzmir'in Yunanlar tarafından işgal edilmesi", "Türkiye Büyük Millet Meclisinin açılması", "Maraş'ın Fransızlardan kurtarılması", "Düzenli ordunun kurulması"],
 ["Kronoloji: TBMM Nisan 1920'de açılmıştır.", "Kronoloji: Maraş Şubat 1920'de kurtarılmıştır.", "Kronoloji: Düzenli ordu en sondadır."],
 "15 Mayıs 1919'da İzmir'in işgali, Batı Anadolu'da Kuvâ-yı Millîye'nin doğmasına yol açmıştır.", "Ayvalık direnişinden önce → İzmir'in işgali.",
 g=("ust", "V17", ["15 Mayıs 1919 · ?", "29 Mayıs 1919 · Ayvalık'ta ilk silahlı direniş", "1919 yazı · Balıkesir ve Alaşehir kongreleri",
                   "Şubat 1920 · Maraş Fransızlardan kurtarıldı", "1920 sonu · Düzenli ordu kurulmaya başlandı"], [], 30), beceri="kronoloji"))

# 7 K9 D/Y · orta
S.append(q("bağlam", "orta", "K9",
 "Bir öğrenci Kuvâ-yı Millîye'nin özellikleriyle ilgili şu ifadeleri doğru (D) ya da yanlış (Y) olarak işaretleyecektir:\n\n"
 "I. Gönüllülük esasına dayanır.\nII. Merkezî bir komutaya bağlı düzenli bir ordudur.\nIII. Bölgesel nitelikte kurulmuştur.\nIV. Silah, yiyecek ve asker ihtiyacını büyük ölçüde halktan karşılamıştır.\n\n"
 "<b>Doğru işaretleme aşağıdakilerden hangisidir?</b>",
 ["D - Y - D - D", "D - D - D - D", "D - Y - Y - D", "Y - Y - D - D"],
 ["Kavram yanılgısı: Kuvâ-yı Millîye düzenli ordu değildir.", "Kavram yanılgısı: Kuvâ-yı Millîye bölgeseldir.", "Kavram yanılgısı: Kuvâ-yı Millîye gönüllülerden oluşur."],
 "Kuvâ-yı Millîye gönüllü, bölgesel ve halkın desteğine dayanan düzensiz birliklerdir.", "D, Y, D, D.", cevap="A", beceri="bilgi değerlendirme"))

# 8 K10 kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Kuvâ-yı Millîye ile ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru kart: Ayvalık'ta ilk silahlı direniş yapılmıştır.", "Doğru kart: Güney'de Fransızlara karşı savaşılmıştır.", "Doğru kart: Kuvâ-yı Millîye zaman kazandırmıştır."],
 "Doğu'da Ermenilere karşı mücadele, Kâzım Karabekir komutasındaki düzenli ordu (15. Kolordu) tarafından yürütülmüştür.", "4. kart yanlış.", cevap="C",
 g=("ust", "V11", ["İzmir'in işgalinden sonra ortaya çıktı.", "Ayvalık'ta ilk silahlı direnişlerden biri yapıldı.", "Güney'de Fransızlara karşı savaştı.",
                   "Doğu'da Ermenilere karşı mücadeleyi esas olarak yürüttü.", "Düzenli ordu kurulana kadar zaman kazandırdı."], [], 32, kart_ek(5)),
 beceri="hata bulma"))

# 9 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"],
 ["Kavram yanılgısı: Kuvâ-yı Millîye'yi İstanbul hükûmeti kurmamıştır.", "Kavram yanılgısı: İlk silahlı direnişlerden biri Ayvalık'tadır.", "Kavram yanılgısı: Kuvâ-yı Millîye gönüllülüğe dayanır."],
 "Kuvâ-yı Millîye gönüllülüğe dayanır (D). Ayvalık'ta ilk silahlı direnişlerden biri yapılmıştır (D). Kuvâ-yı Millîye'yi İstanbul hükûmeti kurmamıştır (Y).", "D → D → Y = 2.", cevap="B",
 g=("ust", "V13", ["Kuvâ-yı Millîye gönüllülük esasına dayanır.", "Ayvalık'ta ilk silahlı direnişlerden biri yapıldı.", "Kuvâ-yı Millîye düzenli bir ordudur.",
                   "Kuvâ-yı Millîye'yi İstanbul hükûmeti kurdu.", "Maraş'ta direnişe Sütçü İmam öncülük etti.", "Antep'te Şahin Bey öne çıktı.", "Urfa İtalyanlarca işgal edildi."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 10 K13 görüş balon · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa Can, Zeynep ve Ali, Kuvâ-yı Millîye'nin önemi hakkındaki görüşlerini paylaşmaktadır.\n\n<b>Hangi öğrencilerin görüşü tarihî gerçeklerle uyumludur?</b>",
 ["Can ve Zeynep", "Yalnız Can", "Zeynep ve Ali", "Can, Zeynep ve Ali"],
 ["Eksik değerlendirme: Zeynep'in görüşü de doğrudur.", "Ters bilgi: Ali'nin görüşü yanlıştır.", "Ters bilgi: Kuvâ-yı Millîye düşmanı tek başına yurttan çıkarmamıştır."],
 "Kuvâ-yı Millîye düşman ilerleyişini yavaşlatmış, halkın millî bilincini güçlendirmiş, düzenli ordunun kurulması için zaman kazandırmıştır.", "Can D, Zeynep D, Ali Y.",
 g=("ust", "V10", ["Düşmanın ilerleyişini yavaşlattı.", "Düzenli ordu kurulana kadar zaman kazandırdı.", "Düşmanı tek başına yurttan tamamen çıkardı."], [], 36),
 kok_tipi="görüş", beceri="değerlendirme"))

# 11 Tip3c varsayım · zor
S.append(q("bağlam", "zor", "Tip3c",
 "Mondros'tan sonra ordu terhis edilmiş, İstanbul hükûmeti işgallere karşı bir şey yapmamıştı. İzmir'in işgalinden sonra halk, Kuvâ-yı Millîye birliklerini kurarak düşmana karşı direnmeye başladı.\n\n"
 "<b>Kuvâ-yı Millîye kurulmasaydı aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?</b>",
 ["Düşman ilerleyişi yavaşlatılamaz ve düzenli ordunun kurulması için gereken zaman kazanılamazdı.", "Mondros Ateşkes Antlaşması hiç imzalanmazdı.",
  "İtilaf devletleri Anadolu'dan kendiliğinden çekilirdi.", "Osmanlı ordusu terhis edilmeden korunmuş olurdu."],
 ["Kronoloji: Mondros zaten imzalanmıştı.", "Dayanaksız: İtilaf devletleri işgali genişletme eğilimindeydi.", "Kronoloji: Ordu zaten terhis edilmişti."],
 "Kuvâ-yı Millîye düşman ilerleyişini yavaşlatarak düzenli ordunun kurulması için zaman kazandırmıştır.", "Direniş yok → zaman kazanılamaz.", kok_tipi="varsayım", beceri="varsayım"))

# 12 H1 telgraf · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde Mayıs 1919'un sonunda Batı Anadolu'daki bir komutanın gönderdiği telgraf temsilî olarak verilmiştir.\n\n<b>Bu telgrafa göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Direniş, hükûmetten emir beklenmeden halkın desteğiyle başlatılmıştır.",
  "Komutan, düşmana karşı koymak için İstanbul hükûmetinin onayını beklemektedir.",
  "Halk, işgalcilerle iş birliği yapmayı tercih etmiştir.",
  "Direniş, İtilaf devletlerinden gelen yardımla örgütlenmiştir."],
 ["Ters bilgi: Komutan emir beklemediğini belirtir.", "Ters bilgi: Halk silah ve yiyecek getiriyor.", "Dayanaksız: Telgrafta İtilaf yardımı yoktur."],
 "Kuvâ-yı Millîye direnişi, İstanbul hükûmetinden bağımsız olarak yerel komutanlar ve halk tarafından başlatılmıştır.", "Emir beklemeden + halk desteği.",
 g=("ust", "V14", ["KOMUTANLIĞA", "", "Düşman askeri bölgemize çıkmıştır.", "Hükûmetten emir beklemeden direneceğiz.",
                   "Halk bize silah ve yiyecek getiriyor.", "", "Batı Anadolu, Mayıs 1919 (temsilî)"], [], 34), beceri="kaynak yorumlama"))

# 13 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Aşağıda bazı gelişmeler verilmiştir:\n\nI. Kuvâ-yı Millîye birliklerinin kurulması\nII. İzmir'in işgal edilmesi\nIII. Mondros Ateşkes Antlaşması'nın imzalanması\nIV. Düzenli ordunun kurulması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - II - I - IV", "II - III - I - IV", "III - I - II - IV", "III - II - IV - I"],
 ["Kronoloji: Mondros İzmir'in işgalinden öncedir.", "Kronoloji: Kuvâ-yı Millîye İzmir'in işgalinden sonra yaygınlaşmıştır.", "Kronoloji: Düzenli ordu Kuvâ-yı Millîye'den sonradır."],
 "Mondros (Ekim 1918), İzmir'in işgali (Mayıs 1919), Kuvâ-yı Millîye (1919), düzenli ordu (1920 sonu).", "III → II → I → IV.", cevap="A", kok_tipi="sıralama", beceri="kronoloji"))

O = [
 oy("Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Ayvalık, 2 Ödemiş, 3 Aydın, 4 Balıkesir, 5 Alaşehir).",
    [("Batı Anadolu'daki Kuvâ-yı Millîye birliklerinin hangi devlete karşı savaştığını yazınız.", 5, "Yunanistan'a karşı."),
     ("4 ve 5 numaralı yerlerde toplanan kongrelerin amacını açıklayınız.", 10, "Kuvâ-yı Millîye birliklerini düzene sokmak, asker, para ve malzeme toplamak, direnişi tek elden yönetmek; işgale ve ilhaka karşı millî kararlılığı göstermek.")],
    g=("ust", "V01", [], ["1", "2", "3", "4", "5"], 44)),
 oy("Grafikte 1919'da kurulan 80 kişilik bir Kuvâ-yı Millîye müfrezesine katılanların mesleklere göre dağılımı temsilî olarak verilmiştir.",
    [("Grafiğe göre çiftçilerin müfrezedeki oranını hesaplayınız.", 5, "40 ÷ 80 = %50."),
     ("Müfrezede farklı mesleklerden kişilerin bulunmasının ne anlama geldiğini açıklayınız.", 10, "Millî direniş toplumun bütün kesimlerince benimsenmiştir; Kuvâ-yı Millîye halkın ortak iradesine dayanır.")],
    g=("bar", "Müfrezeye katılanlar (temsilî)", MUF[0], MUF[1], "kişi")),
 oy("Kuvâ-yı Millîye birlikleri düşmanı yavaşlatmış, ancak zamanla bazı birliklerde disiplinsizlik ve başına buyrukluk görülmüştür.",
    [("Kuvâ-yı Millîye'nin olumsuz bir yönünü yazınız.", 5, "Disiplin eksikliği, merkezî bir komutaya bağlı olmaması, bölgesel kalması (biri)."),
     ("Bu olumsuzlukların düzenli ordunun kurulmasına nasıl yol açtığını açıklayınız.", 10, "Büyük bir düşman ordusunu yenmek için tek merkezden yönetilen, disiplinli bir ordu gerekiyordu; TBMM bu nedenle düzenli orduya geçti.")]),
]
if __name__ == "__main__": set_kaydet("4", 1, S, O, tohum=0)
