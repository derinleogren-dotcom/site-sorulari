from arac import *
from ita827_ortak import *
S = []
# 1 K2 V01 · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada TBMM'ye karşı ayaklanmaların çıktığı bazı yerler numaralarla gösterilmiştir " + HARITA7 + ".\n\n<b>5 numaralı yerde çıkan ayaklanmayı kışkırtan devlet aşağıdakilerden hangisidir?</b>",
 ["Fransa", "İngiltere", "İtalya", "Yunanistan"],
 ["Karıştırılan devlet: Fransızlar Güney Cephesi'nde işgalci olarak bulunmuştur.", "Karıştırılan devlet: İtalya Antalya-Konya çevresinde işgal yapmıştır.", "Karıştırılan devlet: Yunanistan Batı Anadolu'da işgalcidir."],
 "Zara (5) çevresindeki Koçgiri ayaklanması İngilizlerin kışkırtmasıyla çıkmıştır.", "Zara → İngiltere.", cevap="B",
 g=("ust", "V01", [], [str(i) for i in range(1, 8)], 36), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Nisan 1920'de Ankara'da yayımlanan fetvayla ilgili şunlar söylenmiştir:\n\nI. Halifenin düşman elinde esir olduğunu belirtmiştir.\nII. İstanbul'dan verilen fetvayı geçersiz saymıştır.\nIII. TBMM'ye karşı ayaklanmaları desteklemiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Ankara fetvası ayaklanmaları değil, Millî Mücadele'yi desteklemiştir.", "Ters bilgi: III yanlıştır."],
 "Ankara fetvası halifenin esir olduğunu, baskı altında verilen İstanbul fetvasının geçersiz sayılacağını belirtmiş; ayaklanmalara değil, Millî Mücadele'ye destek vermiştir.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 · kolay
S.append(q("bağlam", "kolay", "K3",
 "İstanbul hükûmeti, 1920'de Anadolu halkını TBMM'ye karşı kışkırtmak için çeşitli yollara başvurmuştur.\n\n<b>Aşağıdakilerden hangisi İstanbul hükûmetinin bu amaçla başvurduğu yollardan biri değildir?</b>",
 ["Şeyhülislama fetva yayımlatmak", "Kuvâ-yı İnzibatiye'yi kurmak", "Anadolu'ya propagandacılar göndermek", "Hıyanet-i Vataniye Kanunu'nu çıkarmak"],
 ["Doğru bilgi: İstanbul hükûmeti fetva yayımlatmıştır.", "Doğru bilgi: Kuvâ-yı İnzibatiye'yi İstanbul hükûmeti kurmuştur.", "Doğru bilgi: Propagandacılar halkı kışkırtmıştır."],
 "Hıyanet-i Vataniye Kanunu'nu TBMM, ayaklanmalara karşı bir tedbir olarak çıkarmıştır; İstanbul hükûmetinin kışkırtma yolu değildir.", "Hıyanet-i Vataniye → TBMM.", cevap="D",
 kok_tipi="olumsuz", beceri="sınıflama"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920 yılında Anadolu'dan TBMM'ye gönderilen bağlılık telgraflarının sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Mayıs-Temmuz arasındaki artış, Nisan-Mayıs arasındaki artışın kaç katıdır?</b>",
 ["2", "3", "4", "5"],
 ["Hesap hatası: Yalnızca Mayıs-Haziran farkı alınmış.", "Hesap hatası: Temmuz değeri Nisan'a bölünmüş.", "Hesap hatası: Farklar yanlış hesaplanmış."],
 "Ankara fetvası ve alınan tedbirlerden sonra halkın TBMM'ye bağlılığı artmıştır.", "(200 − 80) ÷ (80 − 40) = 120 ÷ 40 = 3.", cevap="B",
 g=("cizgi", "Bağlılık telgrafları (1920)", BAGLILIK[0], [("Telgraf", BAGLILIK[1], 0)], "telgraf"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda TBMM'ye karşı çıkan bazı ayaklanmaların bölgeleri ve çıkış nedenleri verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Ayaklanmaların hepsi yabancı devletlerin kışkırtmasıyla çıkmıştır.", "Ayaklanmalar yalnızca Batı Anadolu'da görülmüştür.",
  "Ayaklanmaların çıkmasında dış etkenlerin yanı sıra iç etkenler de rol oynamıştır.", "Ayaklanmaların hepsini azınlıklar çıkarmıştır."],
 ["Tablo okuma hatası: Bozkır ve Çerkez Ethem ayaklanmalarında yabancı kışkırtma yoktur.", "Tablo okuma hatası: Karadeniz ve Sivas da tabloda yer alır.", "Tablo okuma hatası: Azınlık ayaklanması yalnızca Pontus'tur."],
 "Tabloda İngiliz kışkırtması gibi dış etkenlerin yanında İstanbul hükûmetinin kışkırtması, ayrılıkçı istekler ve düzenli orduya katılmama gibi iç etkenler de görülmektedir.", "Dış + iç etkenler.", cevap="C",
 g=("gk", "tablo_svg", ["Ayaklanma", "Bölge", "Nedeni"],
    [["Pontus", "Karadeniz", "Ayrılıkçı istek"], ["Koçgiri", "Sivas", "İngiliz kışkırtması"],
     ["Bozkır", "Konya", "İstanbul'un kışkırtması"], ["Çerkez Ethem", "Kütahya", "Düzenli orduya katılmama"]], [104, 92, 192]),
 beceri="tablo okuma"))

# 6 K6 eşleştir 3+3 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda 1920'de alınan bazı kararlar, sağ sütununda bu kararları alan kurumlar karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-b, 3-c", "1-c, 2-a, 3-b", "1-b, 2-a, 3-c", "1-b, 2-c, 3-a"],
 ["Karıştırılan kurum: Hıyanet-i Vataniye Kanunu'nu TBMM çıkarmıştır.", "Karıştırılan kurum: Hıyanet-i Vataniye Kanunu bir mahkeme kararı değildir.", "Karıştırılan kurum: Fetvayı şeyhülislam vermiştir, idam kararını mahkeme."],
 "Hıyanet-i Vataniye Kanunu'nu TBMM çıkarmış; Kuvâ-yı Millîye aleyhine fetvayı İstanbul'daki şeyhülislam vermiş; Mustafa Kemal hakkındaki idam kararını İstanbul'daki Divan-ı Harp vermiştir.", "1-b, 2-a, 3-c.", cevap="C",
 g=("ust", "V14", ["Hıyanet-i Vataniye Kanunu", "Kuvâ-yı Millîye aleyhine fetva", "Mustafa Kemal hakkında idam kararı",
                   "İstanbul'daki şeyhülislamlık makamı", "Türkiye Büyük Millet Meclisi", "İstanbul'daki Divan-ı Harp"], [], 30, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K7 zaman5 · kolay
S.append(q("görselli", "kolay", "K7",
 "Zaman şeridinde bazı gelişmeler oluş sırasına göre verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Kuvâ-yı İnzibatiye kuruldu.", "Koçgiri ayaklanması bastırıldı.", "Sevr Antlaşması imzalandı.", "Sakarya Savaşı kazanıldı."],
 ["Kronoloji: Koçgiri 1921'de bastırılmıştır.", "Kronoloji: Sevr Ağustos 1920'de, Haziran'dan sonra imzalanmıştır.", "Kronoloji: Sakarya Savaşı 1921'dedir."],
 "Kuvâ-yı İnzibatiye Nisan 1920'de kurulmuş, Haziran 1920'de dağılmıştır; bu nedenle Ekim 1919 ile Haziran 1920 arasına yazılmalıdır.", "Nisan 1920 → Kuvâ-yı İnzibatiye kuruldu.", cevap="A",
 g=("ust", "V16", ["Ekim 1919 · Birinci Anzavur", "?", "Haziran 1920 · Kuvâ-yı İnzibatiye dağıldı", "Eylül 1920 · İstiklal Mahkemeleri", "Ocak 1921 · Çerkez Ethem yenildi"], [], 28),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "Millî Mücadele sırasında askerlikten kaçan kişilere ---- denirdi. TBMM, Eylül 1920'de kurduğu İstiklal Mahkemeleriyle bu kişileri yargılamıştır.\n\n<b>Bu metindeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["firari", "mebus", "müftü", "mutasarrıf"],
 ["Karıştırılan kavram: Mebus milletvekili demektir.", "Karıştırılan kavram: Müftü din görevlisidir.", "Karıştırılan kavram: Mutasarrıf bir yönetim görevlisidir."],
 "Askerlikten kaçan kişilere firari denir; firarilerin artması İstiklal Mahkemelerinin kurulmasının temel nedenlerindendir.", "firari.", cevap="A",
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y belge · zor
S.append(q("görselli", "zor", "K9",
 "Belgede 1920'de İstanbul'da verilen bir karardan bir bölüm verilmiştir.\n\n"
 "I. Karar İstanbul hükûmetinin kurduğu bir mahkemece verilmiştir.\nII. Karar, Millî Mücadele'yi yürütenleri yıldırmaya yöneliktir.\n"
 "III. Karar uygulanmış ve Mustafa Kemal yakalanmıştır.\nIV. Karar, TBMM'nin çıkardığı Hıyanet-i Vataniye Kanunu'na dayanmaktadır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "Y - D - Y - Y", "D - D - Y - Y"],
 ["Ters bilgi: Karar gıyabidir ve uygulanamamıştır.", "Bilgi eksikliği: Karar Millî Mücadele'yi yıldırmaya yöneliktir.", "Bilgi eksikliği: Kararı İstanbul'daki Divan-ı Harp vermiştir."],
 "Kararı İstanbul'daki Divan-ı Harp vermiştir (D). Amaç Millî Mücadele'yi yıldırmaktır (D). Karar gıyabidir, Mustafa Kemal Ankara'da olduğu için uygulanamamıştır (Y). Hıyanet-i Vataniye Kanunu TBMM'nindir ve İstanbul'un bu kararıyla ilgisi yoktur (Y).", "D, D, Y, Y.", cevap="D",
 g=("ust", "V06", DIVAN, [], 30), beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Anzavur'u Kuvâ-yı İnzibatiye bastırmamıştır.", "Kavram yanılgısı: Anzavur'u Kuvâ-yı İnzibatiye bastırmamıştır.", "Kavram yanılgısı: Kuvâ-yı Seyyare ayaklanmaların bastırılmasında kullanılmıştır."],
 "Anzavur İstanbul hükûmetinin kışkırtmasıyla ayaklanmıştır (D). Anzavur'u Kuvâ-yı İnzibatiye değil, Çerkez Ethem komutasındaki millî kuvvetler bastırmıştır (Y). Kuvâ-yı Seyyare ayaklanmaların bastırılmasında kullanılmıştır (D).", "D → Y → D = 3.", cevap="C",
 g=("ust", "V13", ["Anzavur İstanbul hükûmetinin kışkırtmasıyla ayaklandı.", "Anzavur ayaklanmasını Kuvâ-yı İnzibatiye bastırdı.", "Anzavur Ermeni çetelerinin lideridir.",
                   "Delibaş Mehmet Karadeniz'de ayaklandı.", "Kuvâ-yı Seyyare ayaklanmaların bastırılmasında kullanıldı.",
                   "Koçgiri ayaklanması Konya'da çıktı.", "Pontus Rumları TBMM'yi destekledi."], [], 28, agac_ek()),
 beceri="değerlendirme"))

# 11 H1 kaynak · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede 1920 sonunda Ankara'da dile getirilen bir görüş temsilî olarak verilmiştir.\n\n<b>Bu görüşe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Düzenli ordunun kurulması zorunlu görülmüştür.", "Millî kuvvetlerin dağınık hareket etmesi desteklenmiştir.",
  "İstanbul hükûmetiyle ortak ordu kurulması önerilmiştir.", "Düşmana karşı savaşmaktan vazgeçilmesi istenmiştir."],
 ["Metinle çelişir: Görüş dağınık hareketin sonuç vermeyeceğini söylemektedir.", "Metinde dayanağı yok: İstanbul hükûmetinden söz edilmemektedir.", "Metinle çelişir: Görüş kesin sonuç almak için ordu kurulmasını istemektedir."],
 "Görüş, dağınık millî kuvvetlerle kesin sonuç alınamayacağını ve düzenli bir ordunun kurulması gerektiğini vurgulamaktadır.", "Düzenli ordu zorunlu.", cevap="A",
 g=("ust", "V33", ["“Düzenli bir ordu kurulmadıkça millî kuvvetlerin dağınık hareketleriyle düşmana karşı kesin bir sonuç alınamaz.” (temsilî)"], [], 30),
 kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 12 Tip3d düzeltme · orta
S.append(q("bağlam", "orta", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Çerkez Ethem, kuvvetlerinin düzenli orduya katılmasını istemediği için Konya'da TBMM'ye karşı ayaklanmıştır.”\n\n<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“düzenli orduya” yerine “Kuvâ-yı İnzibatiye'ye” yazılmalıdır.", "“Çerkez Ethem” yerine “Anzavur” yazılmalıdır.",
  "“istemediği” yerine “istediği” yazılmalıdır.", "“Konya'da” yerine “Kütahya çevresinde” yazılmalıdır."],
 ["Yanlış düzeltme: Çerkez Ethem düzenli orduya katılmayı reddetmiştir.", "Yanlış düzeltme: Anzavur'un ayaklanma nedeni İstanbul'un kışkırtmasıdır.", "Yanlış düzeltme: Ethem katılmayı istememiştir."],
 "Çerkez Ethem düzenli orduya katılmak istemediği için Kütahya çevresinde ayaklanmıştır; Konya'da ayaklanan Delibaş Mehmet'tir.", "Konya → Kütahya.", cevap="D",
 kok_tipi="düzeltme", beceri="hata düzeltme"))

O = [
 oy("Şemada Kuvâ-yı İnzibatiye'nin kurulmasının bazı sonuçları verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir sonuç yazınız.", 5, "Kuvâ-yı İnzibatiye millî kuvvetler karşısında dağıldı / askerlerinin bir kısmı millî kuvvetlere katıldı."),
     ("İstanbul hükûmetinin Kuvâ-yı Millîye'ye karşı ordu kurmasının Millî Mücadele açısından ne anlama geldiğini açıklayınız.", 10, "İstanbul hükûmeti TBMM'yi ve Millî Mücadele'yi tanımadığını açıkça göstermiş, işgalcilerle aynı safta yer alarak Türk'ü Türk'e kırdırmaya çalışmıştır; bu durum halkın gözünde İstanbul hükûmetinin itibarını azaltmıştır.")],
    g=("ust", "V09", ["Kuvâ-yı İnzibatiye'nin kurulması", "Kuvâ-yı Millîye ile çatışmalar yaşandı.", "Hendek-Bolu çevresi karıştı.", "Kardeş kavgası yaşandı.", "?"], [], 28)),
 oy("Basamaklara TBMM'nin 1920'de aldığı bazı tedbirler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.",
    [("Boş basamağa yazılması gereken tedbiri yazınız.", 5, "İstiklal Mahkemelerinin kurulması (Eylül 1920)."),
     ("Bu tedbirlerin hukuki, dinî ve askerî alanlarda alınmasının nedenini açıklayınız.", 10, "Ayaklanmaların nedenleri çok yönlüydü: dinî kışkırtma, meclisin meşruluğunun tanınmaması ve silahlı isyanlar. TBMM bu nedenle her soruna kendi alanında karşılık vermiştir.")],
    g=("ust", "V29", ["Anadolu Ajansı (6 Nisan 1920)", "Ankara fetvası (Nisan 1920)", "Hıyanet-i Vataniye Kanunu (29 Nisan 1920)", "?", "Düzenli ordu (Kasım 1920)"], [], 30)),
 oy("Bir öğretmen derste “TBMM'ye karşı çıkan ayaklanmalar, meclisin karşılaştığı en zor sınavlardan biriydi.” demiştir.",
    [("Öğretmenin bu yargısını destekleyen iki gerekçe yazınız.", 5, "Ayaklanmalar Ankara'ya yakın yerlerde çıkmıştır; aynı anda düşmanla da savaşılmaktadır / kuvvetler bölünmüştür."),
     ("TBMM'nin bu sınavdan güçlenerek çıkmasının nedenlerini açıklayınız.", 10, "TBMM kanun, mahkeme, fetva ve askerî tedbirlerle ayaklanmaları bastırmış, halkın desteğini kazanmış ve düzenli orduyu kurmuştur; böylece otoritesi bütün Anadolu'da kabul görmüştür.")]),
 oy("Görselde 1920 sonunda Batı Cephesi'nde düzenli ordunun karargâhı canlandırılmıştır.",
    [("Düzenli ordunun Batı Cephesi'nde kazandığı ilk zaferi yazınız.", 5, "I. İnönü Muharebesi (Ocak 1921)."),
     ("Düzenli ordunun kurulmasıyla TBMM'ye karşı ayaklanmalar arasındaki ilişkiyi açıklayınız.", 10, "Ayaklanmalar düzensiz kuvvetlerin yetersizliğini ve bazı liderlerin TBMM'ye karşı çıkabileceğini göstermiştir; bu nedenle TBMM bütün kuvvetleri düzenli ordu çatısında toplamış, bu ordu kısa sürede I. İnönü'de başarı kazanmıştır.")],
    g=("ust", "V27", ["Batı Cephesi karargâhı, 1920 (temsilî)"], [], 40)),
]
if __name__ == "__main__": set_kaydet("7", 8, S, O, tohum=8)
