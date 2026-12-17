from arac import *
from ita828_ortak import *
S = []
# 1 K2 kalan toprak · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Sevr Antlaşması'na göre Türklere bırakılan alan koyu renkle temsilî olarak gösterilmiştir. Bu alanın dışındaki toprakların büyük bölümü yabancı devletlerin yönetimine ya da etkisine bırakılmıştır.\n\n"
 "<b>Bu durum Sevr Antlaşması'nın aşağıdaki özelliklerinden hangisini gösterir?</b>",
 ["Türk yurdunu paylaştırmayı amaçladığını", "Türklere geniş topraklar bıraktığını", "Kapitülasyonları kaldırdığını", "TBMM'yi tanıdığını"],
 ["Haritayla çelişir: Türklere küçük bir alan bırakılmıştır.", "Konu dışı ve yanlış: Sevr kapitülasyonları genişletmiştir.", "Konu dışı ve yanlış: Sevr TBMM'yi tanımamıştır."],
 "Haritada Türklere yalnızca Orta Anadolu'da küçük bir alan bırakıldığı, toprakların büyük bölümünün başka devletlere verildiği görülür; bu Sevr'in Türk yurdunu paylaştırmayı amaçladığını gösterir.", "Paylaştırma.", cevap="A",
 g=("ust", "V03", ["Sevr'e göre Türklere bırakılan alan (temsilî)"], [], 40), beceri="harita okuma"))

# 2 K1 öncüllü Saltanat Şurası · orta
S.append(q("öncüllü", "orta", "K1",
 "Temmuz 1920'de İstanbul'da toplanan Saltanat Şurası hakkında şunlar söylenmiştir:\n\nI. Padişah Vahdettin'in başkanlığında toplanmıştır.\nII. Üyeleri halk tarafından seçilmiştir.\nIII. Sevr Antlaşması'nın imzalanmasına onay vermiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: III de doğrudur.", "Ters bilgi: Şura üyeleri seçimle gelmemiştir.", "Ters bilgi: II yanlıştır."],
 "Saltanat Şurası padişah Vahdettin'in başkanlığında toplanmış (I) ve Sevr'in imzalanmasına onay vermiştir (III). Üyeleri halk tarafından seçilmemiş, padişahın çağrısıyla toplanmıştır (II yanlış).", "I ve III.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 miting sonuçları · kolay
S.append(q("görselli", "kolay", "K3",
 "Görselde 1920'de Sevr Antlaşması'na karşı cami önünde düzenlenen bir protesto mitingi canlandırılmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi bu tür mitinglerin sonuçlarından biri olamaz?</b>",
 ["Halkın Millî Mücadele'ye desteğinin artması", "Kamuoyunun Sevr'e karşı birleşmesi",
  "Halkın tepkisinin İtilaf devletlerine duyurulması", "Sevr'in Mebusan Meclisi'nde onaylanması"],
 ["Mitinglerin sonucu: Halkın mücadeleye desteği artmıştır.", "Mitinglerin sonucu: Kamuoyu ortak bir tutum almıştır.", "Mitinglerin sonucu: Protestolar İtilaf temsilcilerine de bildirilmiştir."],
 "Sevr Mebusan Meclisi'nde hiç onaylanmamıştır; mitingler de antlaşmanın reddine yöneliktir. Diğerleri mitinglerin sonuçlarıdır.", "Onay → olamaz.", cevap="D",
 g=("ust", "V24", ["Sevr'e karşı miting, 1920 (temsilî)"], [], 40), kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 pasta telgraf kesimleri · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920'de Sevr'e karşı TBMM'ye bağlılık bildiren telgrafların gönderen kesimlere göre dağılımı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre çiftçilerin gönderdiği telgrafların payı, din adamlarının gönderdiği telgrafların payının kaç katıdır?</b>",
 ["2", "3", "4", "5"],
 ["Grafik okuma hatası: Çiftçilerin payı esnafınkiyle karıştırılmış.", "Hesap hatası: Pay yanlış bölünmüş.", "Hesap hatası: Pay yanlış bölünmüş."],
 "Sevr'e karşı tepki toplumun bütün kesimlerinden gelmiştir; telgraflar halkın TBMM etrafında birleştiğini gösterir.", "45 ÷ 15 = 3.", cevap="B",
 g=("pasta", "Telgrafları gönderen kesimler (temsilî)", [("Çiftçiler", 45), ("Esnaf", 25), ("Din adamları", 15), ("Memurlar", 15)]), beceri="hesaplama"))

# 5 K5 tablo Mondros-Sevr · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda bazı konularda Mondros Ateşkes Antlaşması ile Sevr Antlaşması'nın hükümleri karşılaştırılmıştır.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Sevr, Mondros'la başlayan egemenlik kayıplarını kalıcı hâle getirmeyi amaçlamıştır.", "Sevr, Mondros'un getirdiği bütün kısıtlamaları kaldırmıştır.",
  "Mondros bir barış antlaşması, Sevr ise bir ateşkes antlaşmasıdır.", "İki antlaşmada da Boğazlar Türk denetiminde bırakılmıştır."],
 ["Tablo okuma hatası: Sevr kısıtlamaları kaldırmamış, kalıcılaştırmıştır.", "Bilgi hatası: Mondros ateşkes, Sevr barış antlaşmasıdır.", "Tablo okuma hatası: Boğazlar iki antlaşmada da Türk denetiminden çıkarılmıştır."],
 "Mondros'la ordu terhis edilmiş, Boğazlar açılmış ve işgallere yol açılmıştı. Sevr ordunun sınırlanmasını, Boğazların komisyona bırakılmasını ve yurdun paylaştırılmasını kesinleştirerek bu kayıpları kalıcı kılmayı amaçlamıştır.", "Sevr = kayıpların kalıcılaşması.", cevap="A",
 g=("gk", "tablo_svg", ["Konu", "Mondros (1918)", "Sevr (1920)"],
    [["Ordu", "Terhis edilecek", "50.000 kişiyle sınırlanacak"], ["Boğazlar", "İtilaf devletlerine açılacak", "Uluslararası komisyona bırakılacak"],
     ["Toprak", "İtilaf devletleri gerekli gördükleri yeri işgal edebilecek", "Yurt yabancı devletler arasında paylaştırılacak"]], [92, 140, 156]),
 beceri="karşılaştırma"))

# 6 K6 eşleştirme cephe · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Millî Mücadele'deki bazı cepheler, sağ sütununda bu cephelerde mücadele edilen taraflar karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-c, 3-a", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"],
 ["Karıştırılan cephe: Doğu'da Ermenilere karşı savaşılmıştır.", "Karıştırılan cephe: Güney'de Fransızlara karşı savaşılmıştır.", "Karıştırılan cephe: Batı'da Yunan ordusuna karşı savaşılmıştır."],
 "Doğu Cephesi'nde Ermenilere (1-b), Güney Cephesi'nde Fransızlara ve onlarla iş birliği yapan Ermeni birliklerine (2-c), Batı Cephesi'nde Yunan ordusuna (3-a) karşı mücadele edilmiştir. Bu mücadeleler Sevr'in ilgili hükümlerini geçersiz kılmıştır.", "1-b, 2-c, 3-a.", cevap="B",
 g=("ust", "V31", ["Doğu Cephesi", "Güney Cephesi", "Batı Cephesi",
                   "Yunan ordusu", "Ermeniler", "Fransızlar ve Ermeni birlikleri"], [], 30, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="ilişkilendirme"))

# 7 K7 zaman6 · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde bazı gelişmeler oluş sırasına göre verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Misakımillî kabul edildi.", "Saltanat Şurası toplandı.", "Mondros Ateşkesi imzalandı.", "Sakarya Meydan Muharebesi kazanıldı."],
 ["Kronoloji: Misakımillî Ocak 1920'dedir.", "Kronoloji: Saltanat Şurası Temmuz 1920'dedir.", "Kronoloji: Mondros Ekim 1918'dedir."],
 "Londra Konferansı Şubat-Mart 1921'de toplanmış, Sakarya Meydan Muharebesi Ağustos-Eylül 1921'de kazanılmıştır. Diğer seçeneklerdeki gelişmeler şeritteki ilk olaydan da öncedir.", "Mart 1921'den sonra → Sakarya.", cevap="D",
 g=("ust", "V16", ["10 Ağustos 1920 · Sevr imzalandı", "Ekim 1920 · Kars geri alındı", "Aralık 1920 · Gümrü Antlaşması", "Ocak 1921 · I. İnönü Muharebesi", "Şubat 1921 · Londra Konferansı", "?"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk nüfuz · kolay
S.append(q("bağlam", "kolay", "K8",
 "Sevr Antlaşması'na göre Antalya ve Konya'nın güneyi İtalya'nın, Adana ve çevresi ise Fransa'nın ---- bırakılmıştı.\n\n"
 "<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["nüfuz bölgesine", "halkoylamasına", "Boğazlar Komisyonu'na", "Ermeni devletine"],
 ["Karıştırılan kavram: Halkoylaması İzmir için öngörülmüştü.", "Karıştırılan kavram: Komisyon Boğazlar için kurulacaktı.", "Karıştırılan kavram: Ermeni devleti Doğu Anadolu'da öngörülmüştü."],
 "Sevr'e göre İtalya ve Fransa'ya Anadolu'nun güneyinde nüfuz bölgeleri bırakılmıştı; bu bölgelerde bu devletlerin çıkarları öncelikli olacaktı.", "nüfuz bölgesi.", cevap="A",
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y Doğu haritası · zor
S.append(q("görselli", "zor", "K9",
 "Haritada Doğu Anadolu ve çevresindeki bazı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sarıkamış, 3 Kars, 4 Gümrü).\n\n"
 "I. Sevr'e göre haritadaki bölgenin bir kısmında Ermeni devleti kurulması öngörülmüştü.\nII. 4 numaralı yerde imzalanan antlaşmanın tarafları TBMM ve Fransa'dır.\n"
 "III. 2 ve 3 numaralı yerler Doğu Cephesi'nde geri alınmıştır.\nIV. Bu bölgede kazanılan başarı, Sevr'in uygulanamayacağını gösteren ilk askerî başarılardandır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - D - Y - D", "D - Y - D - D", "Y - Y - D - D"],
 ["Bilgi hatası: Gümrü Antlaşması Ermenilerle imzalanmıştır.", "Bilgi hatası: Sarıkamış ve Kars Doğu Cephesi'nde geri alınmıştır.", "Bilgi hatası: Sevr'e göre Doğu'da Ermeni devleti öngörülmüştü."],
 "Sevr Doğu'da Ermeni devleti öngörmüştü (I D). Gümrü Antlaşması Fransa ile değil Ermenilerle imzalanmıştır (II Y). Sarıkamış ve Kars Kâzım Karabekir komutasında geri alınmıştır (III D). Doğu'daki başarı TBMM'nin ilk askerî başarısı olup Sevr'in uygulanamayacağını göstermiştir (IV D).", "D, Y, D, D.", cevap="C",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "3", "4", "6"],
 ["Kavram yanılgısı: Sevr'e göre İzmir İtalya'ya değil Yunan yönetimine bırakılmıştır.", "Kavram yanılgısı: Sevr Mebusan Meclisi'nde onaylanmamıştır.", "Kavram yanılgısı: Sevr'i İstanbul hükûmetinin heyeti imzalamıştır."],
 "Sevr'i İstanbul hükûmetinin heyeti imzalamıştır (D). İzmir İtalya'ya değil Yunan yönetimine bırakılmıştır (Y). Mebusan Meclisi dağıtılmış olduğu için Sevr onaylanmamıştır (Y).", "D → Y → Y = 4.", cevap="C",
 g=("ust", "V12", ["Sevr'i İstanbul hükûmetinin heyeti imzaladı.", "Sevr'e göre İzmir İtalya'ya bırakıldı.", "Sevr'i TBMM imzaladı.",
                   "Sevr'e göre Boğazlar komisyona bırakıldı.", "Sevr'i Mebusan Meclisi onayladı.",
                   "Sevr'e göre kapitülasyonlar kaldırıldı.", "Sevr'e göre Türk ordusu güçlendirildi."], [], 26, agac_ek()),
 beceri="değerlendirme"))

# 11 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "1920 yazında Sevr'e dayanarak Doğu Anadolu'yu almak isteyen Ermeniler saldırılarını artırmış, Batı'da ise Yunan ordusu ilerlemeye devam etmiştir. TBMM'nin sınırlı askerî gücü vardır ve doğudaki komşusu Sovyet Rusya ile ilişkileri iyidir. TBMM, gücünü nasıl kullanacağına karar vermek durumundadır.\n\n"
 "<b>Bu koşullarda TBMM'nin en uygun kararı aşağıdakilerden hangisidir?</b>",
 ["Bütün cephelerde savaşı durdurup Sevr'i kabul etmek",
  "Önce Doğu'da harekât başlatarak Ermeni sorununu çözmek, böylece buradaki birlikleri daha sonra Batı'ya kaydırabilmek",
  "Batı'daki birlikleri dağıtarak bütün gücü İstanbul'a göndermek",
  "Kararı İtilaf devletlerinin onayına sunmak"],
 ["Misakımillî ile çelişir: Sevr'i kabul etmek bağımsızlıktan vazgeçmek demektir.", "Koşullarla çelişir: Batı'daki birliklerin dağıtılması Yunan ilerleyişini kolaylaştırır.", "Millî egemenlikle çelişir: TBMM kararlarını İtilaf devletlerine onaylatmaz."],
 "Doğu'da arkası güvende olan TBMM, Eylül 1920'de Doğu harekâtını başlatmış, Gümrü Antlaşması'yla bu cepheyi kapatmış ve buradaki silah ve cephaneyi Batı'ya aktarabilmiştir. Bu karar sınırlı gücün en verimli kullanımıdır.", "Önce Doğu.", cevap="B",
 kok_tipi="karar", beceri="karar verme"))

# 12 K10 hata tablo · orta
S.append(q("görselli", "orta", "K10",
 "Bir öğrenci Sevr Antlaşması'na göre bazı bölgelerin durumunu gösteren bir tablo hazırlamıştır.\n\n<b>Tablodaki hangi numaralı satırda yanlış bilgi vardır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru bilgi: İzmir ve çevresi Yunan yönetimine bırakılmıştı.", "Doğru bilgi: Antalya ve Konya'nın güneyi İtalya'nın nüfuz bölgesiydi.", "Doğru bilgi: Boğazlar uluslararası komisyona bırakılmıştı."],
 "Sevr'e göre Güneydoğu Anadolu'da özerk bir yönetim kurulması öngörülmüştü; bölge İtalya'ya bırakılmamıştı. Diğer satırlardaki bilgiler doğrudur.", "5 → özerk bölge.", cevap="D",
 g=("gk", "tablo_svg", ["No", "Bölge", "Sevr'e göre durumu"],
    [["1", "Doğu Trakya", "Yunanistan'a bırakılacak"], ["2", "İzmir ve çevresi", "Yunan yönetimine bırakılacak"], ["3", "Antalya ve Konya'nın güneyi", "İtalya'nın nüfuz bölgesi olacak"],
     ["4", "Boğazlar", "Uluslararası komisyona bırakılacak"], ["5", "Güneydoğu Anadolu", "İtalya'ya bırakılacak"]], [50, 160, 178]),
 kok_tipi="hata", beceri="hata bulma"))

O = [
 oy("Görselde 1921'de Londra'da yayımlanan bir gazete haberi temsilî olarak canlandırılmıştır.",
    [("Haberde sözü edilen, Fransa'nın Ankara hükûmetiyle imzaladığı antlaşmanın adını yazınız.", 5, "Ankara Antlaşması (20 Ekim 1921)."),
     ("Bu antlaşmanın İtilaf devletlerinin birliğine ve Sevr'in geleceğine etkisini açıklayınız.", 10, "Fransa'nın TBMM'yi tanıyarak ayrı bir antlaşma imzalaması İtilaf devletlerinin birliğini bozmuştur. Fransa Güney'den çekilerek Sevr'in bu bölgeyle ilgili hükmünü kendisi geçersiz kılmış, Sevr'in bütünüyle uygulanamayacağı açıkça görülmüştür.")],
    g=("ust", "V07", ["Sevr uygulanamıyor", "Londra, Kasım 1921 (temsilî)", "Anadolu'daki millî hükûmetin direnişi karşısında Sevr'i uygulamak imkânsız hâle gelmiştir. Fransa da Ankara ile ayrı bir antlaşma imzalamıştır."], [], 26)),
 oy("Şemada Sevr Antlaşması ile Lozan Antlaşması karşılaştırılmış, ortak alan boş bırakılmıştır.",
    [("Ortak alana yazılabilecek bir özellik yazınız.", 5, "İkisi de Birinci Dünya Savaşı'ndan sonra İtilaf devletleriyle imzalanmış barış antlaşmalarıdır."),
     ("Lozan'ın Sevr'e göre Türk milleti için anlamını açıklayınız.", 10, "Sevr Türk yurdunu paylaştıran ve bağımsızlığı yok eden bir antlaşmaydı. Lozan'da kapitülasyonlar kaldırılmış, Türkiye'nin bağımsızlığı ve sınırları uluslararası alanda tanınmıştır; böylece Sevr kesin olarak ortadan kalkmış, Millî Mücadele'nin kazanımları belgelenmiştir.")],
    g=("gk", "venn", "Sevr", "Lozan", ["İstanbul hükûmeti imzaladı", "Kapitülasyonlar genişletildi"], ["?"], ["TBMM hükûmeti imzaladı", "Kapitülasyonlar kaldırıldı"])),
 oy("Grafikte 1920 sonbaharında Sevr'e karşı bazı bölgelerde düzenlenen protesto mitinglerinin sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre en çok mitingin düzenlendiği bölgeyi yazınız.", 5, "İç Anadolu."),
     ("Sevr'e karşı düzenlenen mitinglerin Millî Mücadele açısından önemini açıklayınız.", 10, "Mitingler halkın Sevr'i tanımadığını İtilaf devletlerine ve dünya kamuoyuna duyurmuş, halkı TBMM etrafında birleştirmiş ve Millî Mücadele'ye katılımı artırmıştır.")],
    g=("bar", "Sevr'e karşı miting sayısı (temsilî)", ["İç Anadolu", "Karadeniz", "Doğu Anadolu", "Güney"], [42, 30, 18, 24], "miting")),
]
if __name__ == "__main__": set_kaydet("8", 10, S, O, tohum=10)
