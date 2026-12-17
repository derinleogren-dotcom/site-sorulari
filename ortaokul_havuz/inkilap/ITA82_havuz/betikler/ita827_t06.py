from arac import *
from ita827_ortak import *
S = []
# 1 K2 V20 · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 Hendek, 3 Bolu, 4 Ankara). Kesik ok, İstanbul hükûmetinin 1920'de Kuvâ-yı Millîye'ye karşı bölgeye gönderdiği kuvveti göstermektedir.\n\n<b>Bu kuvvete halk arasında verilen ad aşağıdakilerden hangisidir?</b>",
 ["Kuvâ-yı Seyyare", "Hilafet Ordusu", "Kuvâ-yı Millîye", "Düzenli ordu"],
 ["Karıştırılan kavram: Kuvâ-yı Seyyare TBMM'nin gezici kuvvetidir.", "Karıştırılan kavram: Kuvâ-yı Millîye halkın kurduğu millî kuvvetlerdir.", "Karıştırılan kavram: Düzenli ordu TBMM'nin ordusudur."],
 "İstanbul hükûmetinin kurduğu Kuvâ-yı İnzibatiye, halifenin adına savaştığını ileri sürdüğü için halk arasında Hilafet Ordusu olarak da anılmıştır.", "Hilafet Ordusu.", cevap="B",
 g=("ust", "V20", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "TBMM'ye karşı çıkan ayaklanmalarla ilgili şunlar söylenmiştir:\n\nI. TBMM'nin otoritesini hedef almışlardır.\nII. Hepsi aynı bölgede ve aynı ayda çıkmıştır.\nIII. Bastırılmalarında TBMM'nin askerî gücünden yararlanılmıştır.\n\n"
 "<b>Bunlardan hangileri ayaklanmaların ortak özellikleri arasında gösterilebilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: III de ortak özelliktir.", "Ters bilgi: Ayaklanmalar farklı yerlerde ve farklı zamanlarda çıkmıştır.", "Ters bilgi: II yanlıştır; I eksik bırakılmıştır."],
 "Ayaklanmaların hepsi TBMM'nin otoritesine yönelmiş ve TBMM'nin askerî gücüyle (Kuvâ-yı Seyyare, düzenli birlikler) bastırılmıştır; ancak farklı bölgelerde ve farklı zamanlarda çıkmışlardır.", "I ve III.", cevap="C",
 beceri="genelleme"))

# 3 K3 V18 · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Biga, 2 Kütahya, 3 Denizli; kırmızı nokta Ankara).\n\n<b>Bu yerlerle ilgili aşağıdakilerden hangisi yanlıştır?</b>",
 ["1 numaralı yer çevresinde Anzavur ayaklanmıştır.", "2 numaralı yer çevresinde Çerkez Ethem ayaklanmıştır.",
  "3 numaralı yer Ege Bölgesi'nde bulunmaktadır.", "Üç yer de Doğu Anadolu'da bulunmaktadır."],
 ["Doğru bilgi: Anzavur Balıkesir-Biga çevresinde ayaklanmıştır.", "Doğru bilgi: Çerkez Ethem Kütahya çevresinde ayaklanmıştır.", "Doğru bilgi: Denizli Ege Bölgesi'ndedir."],
 "Haritadaki üç yer de Batı Anadolu'dadır; bu nedenle “Doğu Anadolu'da bulunmaktadır” yargısı yanlıştır.", "Batı Anadolu.", cevap="D",
 g=("ust", "V18", [], ["1", "2", "3"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 çift çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920-1921 yıllarında Batı Cephesi'ndeki düzenli ordu ile Kuvâ-yı Seyyare'nin asker sayıları temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Ocak 1921'de düzenli ordudaki asker sayısı Ekim 1920'ye göre kaç artmıştır?</b>",
 ["14000", "16000", "18000", "20000"],
 ["Hesap hatası: Aralık değeri alınmış.", "Hesap hatası: Çıkarma yanlış yapılmış.", "Okuma hatası: Ekim değeri çıkarılmadan yuvarlanmış."],
 "Grafikte düzenli ordu büyürken Kuvâ-yı Seyyare'nin küçüldüğü görülmektedir; Çerkez Ethem ayaklanmasından sonra millî kuvvetler düzenli ordu içinde toplanmıştır.", "28000 − 10000 = 18000.", cevap="C",
 g=("cizgi", "Asker sayısı (temsilî)", ORDU[0], ORDU[1], "asker"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Anzavur ayaklanmalarıyla ilgili bazı bilgiler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Anzavur, TBMM açılmadan önce de Millî Mücadele'ye karşı ayaklanmıştır.", "Anzavur yalnızca bir kez ayaklanmıştır.",
  "Anzavur ayaklanmalarını düzenli ordu bastırmıştır.", "İkinci ayaklanma birinci ayaklanmadan önce bastırılmıştır."],
 ["Tablo okuma hatası: Tabloda iki ayaklanma vardır.", "Tablo okuma hatası: Bastıran kuvvetler millî kuvvetlerdir.", "Tablo okuma hatası: Tarihler bu sıralamaya uymaz."],
 "Birinci Anzavur ayaklanması Ekim 1919'da çıkmıştır; TBMM ise 23 Nisan 1920'de açılmıştır. Bu nedenle Anzavur, TBMM açılmadan önce de Millî Mücadele'ye karşı ayaklanmıştır.", "1919 < Nisan 1920.", cevap="A",
 g=("gk", "tablo_svg", ["Ayaklanma", "Tarih", "Bastıran kuvvet"],
    [["Birinci Anzavur", "Ekim-Kasım 1919", "Kuvâ-yı Millîye"], ["İkinci Anzavur", "Şubat-Nisan 1920", "Ethem'in millî kuvvetleri"]], [130, 130, 128]),
 beceri="tablo okuma"))

# 6 K6 eşleştir 4+4 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda TBMM'nin ayaklanmalara karşı aldığı bazı tedbirler, sağ sütununda bu tedbirlerin alanları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-b, 3-c, 4-d", "1-c, 2-d, 3-b, 4-a", "1-b, 2-c, 3-d, 4-a", "1-c, 2-b, 3-d, 4-a"],
 ["Karıştırılan alan: Hıyanet-i Vataniye Kanunu askerî değil hukuki bir tedbirdir.", "Karıştırılan alan: Ankara fetvası dinî bir tedbirdir.", "Karıştırılan alan: Hıyanet-i Vataniye Kanunu dinî değil hukuki bir tedbirdir."],
 "Hıyanet-i Vataniye Kanunu hukuki, Ankara fetvası dinî, Anadolu Ajansı haberleşme alanında, Kuvâ-yı Seyyare ise askerî alanda alınmış bir tedbirdir.", "1-c, 2-b, 3-d, 4-a.", cevap="D",
 g=("ust", "V32", ["Hıyanet-i Vataniye Kanunu", "Ankara fetvası", "Anadolu Ajansı", "Kuvâ-yı Seyyare",
                   "Askerî", "Dinî", "Hukuki", "Haberleşme"], [], 30, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K7 merdiven · kolay
S.append(q("görselli", "kolay", "K7",
 "Basamaklara TBMM'ye ve Millî Mücadele'ye karşı çıkan bazı ayaklanmalar çıkış sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Düzce ayaklanması", "Koçgiri ayaklanması", "Sakarya Savaşı", "Mudanya Ateşkesi"],
 ["Kronoloji: Koçgiri ayaklanması 1921'dedir, Çerkez Ethem'den sonradır.", "Kronoloji ve konu: Sakarya Savaşı 1921'de yapılmış bir savaştır.", "Kronoloji ve konu: Mudanya Ateşkesi 1922'dedir."],
 "Birinci Anzavur ayaklanması Ekim 1919'da, Düzce ayaklanması Nisan 1920'de, Çapanoğulları Haziran 1920'de, Delibaş Mehmet Ekim 1920'de, Çerkez Ethem ise Aralık 1920'de ayaklanmıştır.", "Ekim 1919 ile Haziran 1920 arası → Düzce.", cevap="A",
 g=("ust", "V29", ["Birinci Anzavur (Ekim 1919)", "?", "Çapanoğulları (Haziran 1920)", "Delibaş Mehmet (Ekim 1920)", "Çerkez Ethem (Aralık 1920)"], [], 30),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 yakinsak · kolay
S.append(q("görselli", "kolay", "K8",
 "Şemada TBMM'nin düzenli orduya geçmesine yol açan nedenler verilmiş, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Şeyhülislam fetvasının yayımlanması", "Misakımillî'nin kabul edilmesi", "Düzensiz birliklerin disiplinsiz hareket etmesi", "Anadolu Ajansı'nın kurulması"],
 ["Konu dışı: Fetva ayaklanmaların nedenidir, düzenli orduya geçişin değil.", "Konu dışı: Misakımillî bir millî ant belgesidir.", "Konu dışı: Ajans haberleşme için kurulmuştur."],
 "Ayaklanmaların bastırılmasındaki güçlükler, Çerkez Ethem'in tutumu, Yunan ilerleyişi ve düzensiz birliklerin disiplinsizliği düzenli orduya geçişi zorunlu kılmıştır.", "Disiplinsizlik.", cevap="C",
 g=("ust", "V08", ["Ayaklanmaların bastırılmasındaki güçlükler", "Çerkez Ethem'in tutumu", "Yunan ordusunun ilerlemesi", "?", "Düzenli orduya geçiş"], [], 28),
 beceri="neden-sonuç"))

# 9 K9 D/Y gazete · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de yayımlanan bir gazete haberi canlandırılmıştır.\n\n"
 "I. Haberdeki ordu İstanbul hükûmetine bağlıdır.\nII. Haber, İstanbul hükûmetinin millî kuvvetleri askerî yolla durdurma girişiminin başarısız olduğunu gösterir.\n"
 "III. Haberdeki ordu TBMM'nin düzenli ordusudur.\nIV. Haberdeki gelişme Sevr Antlaşması'nın imzalanmasından sonra yaşanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - D - Y - Y", "D - Y - Y - Y", "Y - D - Y - D"],
 ["Kavram yanılgısı: Hilafet Ordusu TBMM'nin değil İstanbul hükûmetinin ordusudur.", "Bilgi eksikliği: Haber girişimin başarısız olduğunu gösterir.", "Kronoloji ve kavram: Haziran 1920, Sevr'den (Ağustos 1920) öncedir; ordu İstanbul'a bağlıdır."],
 "Hilafet Ordusu (Kuvâ-yı İnzibatiye) İstanbul hükûmetinindir (D). Dağılması İstanbul'un askerî girişiminin başarısız olduğunu gösterir (D). TBMM'nin ordusu değildir (Y). Haziran 1920, Sevr'in imzalandığı 10 Ağustos 1920'den öncedir (Y).", "D, D, Y, Y.", cevap="B",
 g=("ust", "V07", ["Hilafet Ordusu dağıldı", "Geyve, Haziran 1920", "Millî kuvvetler karşısında tutunamayan Kuvâ-yı İnzibatiye birlikleri dağılmış, askerlerin bir kısmı millî kuvvetlere katılmıştır."], [], 30),
 beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "3", "4", "6"],
 ["Kavram yanılgısı: Kuvâ-yı İnzibatiye millî kuvvetleri yenememiştir.", "Kavram yanılgısı: Kuvâ-yı İnzibatiye'ye Hilafet Ordusu da denmiştir.", "Kavram yanılgısı: Kuvâ-yı İnzibatiye'yi İstanbul hükûmeti kurmuştur."],
 "Kuvâ-yı İnzibatiye'yi İstanbul hükûmeti kurmuştur (D). Millî kuvvetleri yenememiş, dağılmıştır (Y). Halk arasında Hilafet Ordusu olarak anılmıştır (D).", "D → Y → D = 3.", cevap="B",
 g=("gk", "agac", ["Kuvâ-yı İnzibatiye İstanbul hükûmetince kuruldu.", "Kuvâ-yı İnzibatiye millî kuvvetleri yendi.", "Kuvâ-yı İnzibatiye'ye Hilafet Ordusu da denmiştir."]),
 beceri="değerlendirme"))

# 11 H1 hatıra · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede 1920'de TBMM'de bulunan bir milletvekilinin hatıralarından bir bölüm temsilî olarak verilmiştir.\n\n<b>Bu metinden aşağıdaki sonuçlardan hangisine ulaşılabilir?</b>",
 ["TBMM zor koşullara rağmen ayaklanmalarla mücadelede kararlı davranmıştır.", "Ayaklanmalar yalnızca Ankara şehrinde görülmüştür.",
  "Meclis ayaklanmalar nedeniyle İstanbul'a taşınmıştır.", "Ayaklanmalar TBMM açılmadan önce sona ermiştir."],
 ["Metinle çelişir: Metinde Düzce, Yozgat ve Konya da geçmektedir.", "Metinle çelişir: Metne göre meclis dağılmamış, Ankara'da çalışmıştır.", "Metinle çelişir: Haberler meclis açıldıktan sonra gelmektedir."],
 "Metne göre Ankara'nın çevresi ayaklanmalarla sarılmış olmasına rağmen meclis dağılmamış, kanun çıkarıp mahkeme kurarak mücadeleyi sürdürmüştür.", "Kararlılık.", cevap="A",
 g=("ust", "V33", ["“Meclis açıldığında Ankara'nın etrafı ateş çemberi gibiydi; Düzce'den, Yozgat'tan, Konya'dan isyan haberleri geliyordu. Buna rağmen meclis dağılmadı, kanunlar çıkardı, mahkemeler kurdu.” (temsilî)"], [], 30),
 kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 12 Tip3c varsayım · orta
S.append(q("görselli", "orta", "Tip3c",
 "Görselde 1920'de Anadolu Ajansı'nın çalışmaları canlandırılmıştır. Ajansın kuruluşunda şu düşünce etkili olmuştur: “Millî Mücadele'ye ilişkin doğru haberler, en uzak köye kadar hızla ulaştırılmalıdır.”\n\n<b>Bu düşüncenin dayandığı varsayım aşağıdakilerden hangisidir?</b>",
 ["Haberleşme yalnızca askerî amaçlarla kullanılmalıdır.", "Köylerde yaşayanlar Millî Mücadele'yle ilgilenmemektedir.",
  "İstanbul basını tarafsız haber vermektedir.", "Doğru bilgilenen halkın kışkırtmalara kapılma olasılığı azalır."],
 ["Metinde dayanağı yok: Düşünce halkın bilgilenmesini amaçlar.", "Ters yorum: Düşünce köylerin de bilgilendirilmesini önemser.", "Ters yorum: Ajans İstanbul basınının yanlış haberlerine karşı kurulmuştur."],
 "Doğru haberin hızla yayılmasının istenmesi, halkın doğru bilgilenirse yanlış haberlerle kışkırtılamayacağı varsayımına dayanır.", "Doğru bilgi → kışkırtmaya karşı.", cevap="D",
 g=("ust", "V23", ["Anadolu Ajansı, 1920 (temsilî)"], [], 40), kok_tipi="varsayım", beceri="çıkarım"))

O = [
 oy("Görselde 1920'de İstanbul'da ve Ankara'da verilen iki fetva temsil edilmiştir.",
    [("Ankara fetvasında halifenin durumunun nasıl tanımlandığını yazınız.", 5, "Halifenin düşman elinde esir olduğu belirtilmiştir."),
     ("İki fetvanın Anadolu halkı üzerindeki etkilerini karşılaştırınız.", 10, "İstanbul fetvası halkın bir kısmını dinî gerekçelerle TBMM'ye karşı kışkırtmış ve ayaklanmaları artırmıştır; Ankara fetvası ise bu fetvanın geçersiz olduğunu göstererek halkın Millî Mücadele'ye desteğini güçlendirmiştir.")],
    g=("ust", "V04", ["İstanbul, Nisan 1920", "Ankara, Nisan 1920", "Millî kuvvetlerle savaşmak gereklidir.", "Halife esirdir; baskıyla verilen fetva geçersizdir."], [], 26)),
 oy("Görselde TBMM'nin 1920'de kurduğu bir mahkeme canlandırılmıştır.",
    [("Bu mahkemelerin kurulmasına yol açan, orduda görülen sorunu yazınız.", 5, "Askerlikten kaçma (firarilik)."),
     ("Mahkeme kararlarının kesin olmasının savaş koşullarında neden gerekli görüldüğünü açıklayınız.", 10, "Savaş sürerken yargılamaların uzaması caydırıcılığı azaltırdı; kesin ve hemen uygulanan kararlar firarileri ve isyancıları kısa sürede cezalandırarak düzeni hızla sağlamıştır.")],
    g=("ust", "V03", [], [], 40)),
 oy("Şemada 1920'de verilen iki fetva karşılaştırılmış, ortak alan boş bırakılmıştır.",
    [("Ortak alana yazılabilecek bir özellik yazınız.", 5, "İkisi de dinî bir hüküm (fetva) niteliğindedir / İkisi de 1920'de verilmiştir."),
     ("Ankara'daki din adamlarının fetva yayımlamasının Millî Mücadele için önemini açıklayınız.", 10, "Halkın dinî duyguları kullanılarak kışkırtılması önlenmiş, Millî Mücadele'nin dine aykırı olmadığı gösterilmiş ve halkın TBMM'ye bağlılığı artmıştır.")],
    g=("gk", "venn", "İstanbul fetvası", "Ankara fetvası", ["Millî Mücadele'ye karşıdır", "Şeyhülislam vermiştir"], ["?"], ["Millî Mücadele'yi destekler", "Müftüler vermiştir"])),
 oy("Zaman şeridinde TBMM'ye ve Millî Mücadele'ye karşı çıkan bazı ayaklanmalar verilmiş, kesik çizgili kutu boş bırakılmıştır.",
    [("Boş kutuya yazılması gereken ayaklanmayı yazınız.", 5, "Çapanoğulları ayaklanması (Haziran 1920)."),
     ("Ayaklanmaların 1920 yılında yoğunlaşmasının nedenlerini açıklayınız.", 10, "TBMM yeni açılmış ve otoritesi henüz yerleşmemişti; İstanbul hükûmeti fetva ve propaganda ile halkı kışkırtmış, İtilaf devletleri de Millî Mücadele'yi içeriden zayıflatmak için ayaklanmaları desteklemişti.")],
    g=("ust", "V30", ["Ekim 1919 · Birinci Anzavur", "Şubat 1920 · İkinci Anzavur", "Nisan 1920 · Düzce", "?",
                      "Ekim 1920 · Delibaş Mehmet", "Aralık 1920 · Çerkez Ethem"], [], 26)),
]
if __name__ == "__main__": set_kaydet("7", 6, S, O, tohum=6)
