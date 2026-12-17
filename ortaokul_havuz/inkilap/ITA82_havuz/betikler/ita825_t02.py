from arac import *
S = []
TEL = [("Örgütlenme", 40), ("Protesto", 35), ("Diğer", 25)]
KON = ("gk", "tablo_svg", ["Özellik", "Erzurum Kongresi", "Sivas Kongresi"],
       [["Toplanış", "Bölgesel", "Ulusal"], ["Kararlar", "Ulusal", "Ulusal"], ["Delegeler", "Doğu illerinden", "Yurdun her yerinden"], ["Temsil Heyeti", "Seçildi", "Genişletildi"]],
       [120, 134, 134])
KES = ["“İstanbul hükûmeti millî iradeye karşı gelmektedir. Temsil Heyeti'nin kararı gereğince bu hükûmetle bütün yazışmalar kesilmiştir.” (temsilî)"]

# 1 K2 Karadeniz haritası · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Mustafa Kemal'in Samsun'dan sonra izlediği yol gösterilmiştir (1 Samsun, 2 Havza, 3 Amasya, 4 Tokat).\n\n<b>3 numaralı yerde yayımlanan genelgenin Millî Mücadele açısından önemi aşağıdakilerden hangisidir?</b>",
 ["Millî Mücadele'nin gerekçesi, amacı ve yöntemi ilk kez açıklanmıştır.", "Bütün cemiyetler tek çatı altında birleştirilmiştir.",
  "TBMM'nin açılış tarihi belirlenmiştir.", "Misakımillî kararları kabul edilmiştir."],
 ["Karıştırılan gelişme: Cemiyetler Sivas Kongresi'nde birleştirilmiştir.", "Kronoloji: TBMM 1920'de açılmıştır.", "Karıştırılan gelişme: Misakımillî İstanbul'da kabul edilmiştir."],
 "Amasya Genelgesi'nde vatanın ve milletin içinde bulunduğu tehlike (gerekçe), bağımsızlık (amaç) ve milletin azim ve kararı (yöntem) ilk kez açıklanmıştır.", "Amasya → gerekçe, amaç, yöntem.", cevap="A",
 g=("ust", "V23", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Mustafa Kemal'in Mayıs 1919'da yayımladığı Havza Genelgesi'yle ilgili şu bilgiler verilmiştir:\n\n"
 "I. İşgallerin mitinglerle protesto edilmesi istenmiştir.\nII. Protesto telgrafları çekilmesi istenmiştir.\nIII. Sivas'ta millî bir kongre toplanacağı duyurulmuştur.\n\n"
 "<b>Bunlardan hangileri Havza Genelgesi'yle ilgilidir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Telgraflar da Havza Genelgesi'ndedir.", "Karıştırılan genelge: Sivas'ta kongre kararı Amasya Genelgesi'ndedir.", "Karıştırılan genelge: III Amasya Genelgesi'ne aittir."],
 "Havza Genelgesi'nde işgallerin mitinglerle ve telgraflarla protesto edilmesi istenmiştir; Sivas'ta kongre toplanacağı Amasya Genelgesi'nde duyurulmuştur.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 yakınsak · orta
S.append(q("görselli", "orta", "K3",
 "Şemada Temsil Heyeti'nin Aralık 1919'da Ankara'ya gelmesinin bazı nedenleri verilmiş, bir neden boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılamaz?</b>",
 ["Batı Cephesi'ne yakın olması", "Haberleşmenin kolay olması", "Güvenli bir yerde bulunması", "Osmanlı Devleti'nin başkenti olması"],
 ["Gerçek neden: Ankara Batı Cephesi'ne yakındı.", "Gerçek neden: Telgraf ve demiryolu haberleşmeyi kolaylaştırıyordu.", "Gerçek neden: Ankara işgalden uzak ve güvenliydi."],
 "Osmanlı Devleti'nin başkenti İstanbul'dur; Ankara bu nedenle seçilmemiştir. Ankara demiryolu bağlantısı, cepheye yakınlığı ve güvenliği nedeniyle tercih edilmiştir.", "Başkent → İstanbul.", cevap="D",
 g=("ust", "V20", ["Demiryolu bağlantısının olması", "İşgal bölgelerine uzak olması", "?", "Temsil Heyeti Ankara'ya geldi."], [], 34),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Mayıs–Aralık 1919 arasında çekilen bazı telgrafların konularına göre dağılımı verilmiştir (temsilî).\n\n<b>Toplam 600 telgraf çekildiğine göre protesto konulu telgrafların sayısı kaçtır?</b>",
 ["150", "180", "210", "240"],
 ["Hesap hatası: Diğer oranı alınmış.", "Hesap hatası: Oran %30 alınmış.", "Hesap hatası: Örgütlenme oranı alınmış."],
 "Mustafa Kemal, hazırlık döneminde telgrafı halkı örgütlemek ve işgalleri protesto ettirmek için etkili biçimde kullanmıştır.", "600 × %35 = 210.", cevap="C",
 g=("pasta", "Telgraf konuları", TEL), beceri="hesaplama"))

# 5 K5 tablo · kolay
S.append(q("görselli", "kolay", "K5",
 "Tabloda Erzurum ve Sivas kongreleri bazı özellikleri bakımından karşılaştırılmıştır.\n\n<b>Tabloya göre iki kongrenin ortak özelliği aşağıdakilerden hangisidir?</b>",
 ["Kararlarının ulusal nitelikte olması", "Toplanışlarının bölgesel olması",
  "Delegelerin yalnızca Doğu illerinden gelmesi", "Temsil Heyeti'nin ilk kez seçilmesi"],
 ["Tablo okuma hatası: Sivas ulusal toplanmıştır.", "Tablo okuma hatası: Sivas'a her yerden delege gelmiştir.", "Tablo okuma hatası: Sivas'ta Temsil Heyeti genişletilmiştir."],
 "İki kongrede de alınan kararlar bütün yurdu ilgilendirdiği için ulusal niteliktedir.", "Ortak → ulusal kararlar.", cevap="A",
 g=KON, kok_tipi="karşılaştırma", beceri="tablo okuma"))

# 6 K6 eşleştirme 3+4 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda bazı kişiler, sağ sütununda hazırlık dönemindeki görevleri verilmiştir. Sağ sütundaki bilgilerden biri fazladır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-d, 3-c", "1-d, 2-a, 3-c", "1-d, 2-c, 3-a", "1-b, 2-a, 3-c"],
 ["Karıştırılan kişi: Ali Fuat Paşa ile Salih Paşa yer değiştirmiş.", "Karıştırılan kişi: Salih Paşa ile Kâzım Karabekir yer değiştirmiş.", "Karıştırılan kişi: Havza Genelgesi'ni Mustafa Kemal yayımlamıştır."],
 "Ali Fuat Paşa Sivas Kongresi'nden sonra Batı Anadolu Kuvâ-yı Millîye Komutanlığına getirilmiş, Salih Paşa Amasya Görüşmeleri'nde İstanbul hükûmetini temsil etmiş, Kâzım Karabekir 15. Kolordu komutanı olarak Doğu'da destek vermiştir.", "1-d, 2-a, 3-c.", cevap="B",
 g=("ust", "V34", ["Ali Fuat Paşa", "Salih Paşa", "Kâzım Karabekir", "Amasya Görüşmeleri'nde İstanbul hükûmetini temsil etti.", "Havza Genelgesi'ni yayımladı.",
                   "15. Kolordu komutanı olarak Doğu'da destek verdi.", "Batı Anadolu Kuvâ-yı Millîye Komutanlığına getirildi."], [], 30, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 iki telgrafhane · orta
S.append(q("görselli", "orta", "K7",
 "Görselde Havza (I) ve Amasya (II) telgrafhanelerinden yurda duyurulan iki genelge canlandırılmıştır.\n\n<b>Amasya Genelgesi'ni Havza Genelgesi'nden ayıran özellik aşağıdakilerden hangisidir?</b>",
 ["İşgallere tepki göstermesi", "Telgrafla yurda duyurulması", "Millî bir kongrenin toplanacağını bildirmesi", "Mustafa Kemal tarafından yayımlanması"],
 ["Ortak özellik: İki genelge de işgallere tepkidir.", "Ortak özellik: İki genelge de telgrafla duyurulmuştur.", "Ortak özellik: İki genelgeyi de Mustafa Kemal yayımlamıştır."],
 "Amasya Genelgesi'nde Sivas'ta millî bir kongre toplanacağı duyurulmuştur; Havza Genelgesi ise protesto mitinglerini istemiştir.", "Fark → kongre çağrısı.", cevap="C",
 g=("ust", "V05", ["I · Havza", "II · Amasya"], [], 36), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 merdiven · kolay
S.append(q("görselli", "kolay", "K8",
 "Merdivenin basamaklarına Mustafa Kemal'in hazırlık dönemindeki çalışmaları oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Erzurum Kongresi", "Amasya Görüşmeleri", "Misakımillî'nin kabulü", "TBMM'nin açılışı"],
 ["Kronoloji: Amasya Görüşmeleri Sivas'tan sonradır.", "Kronoloji: Misakımillî 1920'dedir.", "Kronoloji: TBMM 1920'de açılmıştır."],
 "Samsun'a çıkıştan sonra Havza ve Amasya genelgeleri yayımlanmış, ardından Erzurum ve Sivas kongreleri toplanmıştır.", "Amasya → Erzurum → Sivas.", cevap="A",
 g=("ust", "V31", ["Samsun'a çıkış", "Havza Genelgesi", "Amasya Genelgesi", "?", "Sivas Kongresi"], [], 34), beceri="kronoloji"))

# 9 K9 D/Y Ankara yolu · orta
S.append(q("görselli", "orta", "K9",
 "Haritada dört yer numaralarla gösterilmiş ve oklarla birleştirilmiştir (1 Sivas, 2 Kayseri, 3 Kırşehir, 4 Ankara).\n\n"
 "I. Oklar Temsil Heyeti'nin Sivas'tan Ankara'ya gidişini gösterir.\nII. 1 numaralı yerde ulusal nitelikte bir kongre toplanmıştır.\n"
 "III. Temsil Heyeti 4 numaralı yere 1921'de ulaşmıştır.\nIV. Oklar Mustafa Kemal'in Samsun'dan Erzurum'a yolculuğunu gösterir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "Y - D - Y - D", "D - D - Y - Y"],
 ["Kronoloji: Temsil Heyeti Ankara'ya Aralık 1919'da gelmiştir.", "Bilgi eksikliği: Sivas Kongresi ulusaldır.", "Harita okuma: Oklar Sivas'tan Ankara'ya uzanır."],
 "Temsil Heyeti Sivas'tan Kayseri ve Kırşehir üzerinden 27 Aralık 1919'da Ankara'ya gelmiştir; Sivas'ta ulusal bir kongre toplanmıştır.", "D, D, Y, Y.", cevap="D",
 g=("ust", "V24", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 10 K10 kongre notları · orta
S.append(q("görselli", "orta", "K10",
 "Görselde Eylül 1919'da toplanan bir kongre canlandırılmıştır. Bir öğrenci bu kongreyle ilgili şu notları almıştır:\n\n"
 "(I) Kongre ulusal nitelikteydi. (II) Cemiyetler Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti adıyla birleştirildi. "
 "(III) Kongrede manda ve himaye kabul edildi. (IV) İrade-i Milliye gazetesi çıkarıldı.\n\n"
 "<b>Öğrencinin notlarındaki numaralı cümlelerden hangisi yanlıştır?</b>",
 ["I", "II", "III", "IV"],
 ["Doğru not: Sivas Kongresi ulusaldır.", "Doğru not: Cemiyetler birleştirilmiştir.", "Doğru not: İrade-i Milliye Sivas'ta çıkarılmıştır."],
 "Sivas Kongresi'nde manda ve himaye kesin olarak reddedilmiştir.", "III yanlış.", cevap="C",
 g=("ust", "V27", ["Sivas Kongresi, Eylül 1919 (temsilî)"], [], 40), kok_tipi="hata", beceri="hata bulma"))

# 11 K11 hipotez telgraf · zor
S.append(q("görselli", "zor", "K11",
 "Görselde Sivas Kongresi'nden sonra bir telgrafhaneden gönderilen bir mesaj canlandırılmıştır. Bir öğrenci “Temsil Heyeti, İstanbul hükûmetine karşı bir yaptırım uygulamıştır.” hipotezini kurmuştur.\n\n<b>Mesajdaki hangi ifade bu hipotezi en güçlü biçimde destekler?</b>",
 ["“İstanbul hükûmeti millî iradeye karşı gelmektedir.”", "“bu hükûmetle bütün yazışmalar kesilmiştir.”", "“Temsil Heyeti'nin kararı gereğince”", "“(temsilî)”"],
 ["Zayıf kanıt: Gerekçeyi gösterir, yaptırımı göstermez.", "Zayıf kanıt: Kararın kime ait olduğunu gösterir.", "İlgisiz kanıt: Canlandırma olduğunu belirtir."],
 "Temsil Heyeti İstanbul hükûmetiyle haberleşmeyi kesmiş, bu yaptırım sonunda Damat Ferit hükûmeti istifa etmek zorunda kalmıştır.", "Yazışmaları kesme → yaptırım.", cevap="B",
 g=("ust", "V26", KES, [], 36), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 K12 ağaç yatay · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: İrade-i Milliye Sivas'ta çıkarılmıştır.", "Kavram yanılgısı: İrade-i Milliye Sivas'ta çıkarılmış, istifa Erzurum'dan öncedir.", "Kavram yanılgısı: Mustafa Kemal Erzurum Kongresi'nden önce istifa etmiştir."],
 "Amasya Görüşmeleri'nde İstanbul hükûmeti Temsil Heyeti'ni tanımıştır (D). İrade-i Milliye gazetesi Sivas'ta çıkarılmıştır (Y). Mustafa Kemal Temmuz 1919'da, Erzurum Kongresi'nden önce askerlikten istifa etmiştir (D).", "D → Y → D = 3.", cevap="C",
 g=("gk", "agac", ["Amasya Görüşmeleri'nde İstanbul hükûmeti Temsil Heyeti'ni tanıdı.", "İrade-i Milliye gazetesi Ankara'da çıkarıldı.",
                   "Mustafa Kemal, Erzurum Kongresi'nden önce askerlikten istifa etti."]), beceri="değerlendirme"))

# 13 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "Eylül 1919'da Sivas Kongresi toplanırken Temsil Heyeti, İstanbul hükûmetinin kongreyi engellemek için girişimlerde bulunduğunu öğrenmiştir. Heyet, millî iradeye dayanan bir yol izlemeyi esas almaktadır.\n\n"
 "<b>Temsil Heyeti'nin bu durumda alacağı karar aşağıdakilerden hangisi olur?</b>",
 ["Kongreyi dağıtarak delegeleri memleketlerine göndermek", "İstanbul hükûmetinden af dileyerek çalışmalara son vermek",
  "Bir büyük devletin mandasını isteyerek koruma talep etmek", "İstanbul hükûmetiyle haberleşmeyi keserek hükûmet üzerinde baskı kurmak"],
 ["Ters tutum: Millî iradeden vazgeçmektir.", "Ters tutum: Mücadeleyi bırakmaktır.", "Ters tutum: Sivas'ta manda reddedilmiştir."],
 "Temsil Heyeti İstanbul hükûmetiyle haberleşmeyi kesmiş; bu baskı sonucunda Damat Ferit hükûmeti istifa etmiştir.", "Millî irade → baskı ve direnç.", cevap="D",
 kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Haritada Mustafa Kemal'in Samsun'dan sonra izlediği yol gösterilmiştir (1 Samsun, 2 Havza, 3 Amasya, 4 Tokat).",
    [("2 numaralı yerde yayımlanan genelgenin adını yazınız.", 5, "Havza Genelgesi."),
     ("Havza Genelgesi'nden sonra İstanbul hükûmetinin Mustafa Kemal'e karşı tutumunu açıklayınız.", 10, "İngilizlerin baskısıyla Mustafa Kemal İstanbul'a geri çağrıldı; Mustafa Kemal dönmeyerek çalışmalarını sürdürdü.")],
    g=("ust", "V23", [], ["1", "2", "3", "4"], 44)),
 oy("Grafikte Mayıs–Aralık 1919 arasında çekilen bazı telgrafların konularına göre dağılımı verilmiştir (temsilî).",
    [("Toplam 600 telgraftan kaçının örgütlenme konulu olduğunu hesaplayınız.", 5, "600 × %40 = 240."),
     ("Telgrafın hazırlık döneminde neden bu kadar önemli olduğunu açıklayınız.", 10, "Geniş bir ülkede halka ve komutanlara hızla ulaşmayı sağladı; genelgeler, kongre çağrıları ve protestolar telgrafla yayıldı.")],
    g=("pasta", "Telgraf konuları", TEL)),
 oy("Tabloda Erzurum ve Sivas kongreleri bazı özellikleri bakımından karşılaştırılmıştır.",
    [("Toplanış bakımından bölgesel olan kongreyi yazınız.", 5, "Erzurum Kongresi."),
     ("Sivas Kongresi'nde Temsil Heyeti'nin genişletilmesinin önemini açıklayınız.", 10, "Temsil Heyeti yalnız Doğu'yu değil bütün yurdu temsil eder hâle geldi; millî hareket tek merkezden yönetilmeye başlandı.")],
    g=KON),
 oy("Görselde Sivas Kongresi'nden sonra bir telgrafhaneden gönderilen bir mesaj canlandırılmıştır.",
    [("Mesajda İstanbul hükûmetine karşı alınan önlemi yazınız.", 5, "Bütün yazışmaların (haberleşmenin) kesilmesi."),
     ("Bu önlemin sonucunu ve millî egemenlik açısından anlamını açıklayınız.", 10, "Damat Ferit hükûmeti istifa etti; Temsil Heyeti millet adına hükûmeti etkileyebilecek bir güç olduğunu gösterdi.")],
    g=("ust", "V26", KES, [], 36)),
]
if __name__ == "__main__": set_kaydet("5", 2, S, O, tohum=2)
