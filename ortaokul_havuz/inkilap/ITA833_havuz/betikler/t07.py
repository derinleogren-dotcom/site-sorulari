from o833 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Millî Mücadele döneminde kongre toplanan bazı şehirler numaralandırılmıştır.\n\n"
 "<b>Maarif Kongresi'nin toplandığı şehir ve bu kongrenin, haritadaki diğer şehirlerde 1919'da toplanan kongrelerden farkı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["III · Eğitim konularını görüşmesi", "II · Eğitim konularını görüşmesi", "III · Manda ve himayeyi reddetmesi", "I · Heyet-i Temsiliye'yi seçmesi"], "A",
 "Erzurum ve Sivas kongreleri 1919'da Millî Mücadele'nin siyasi kararlarını almış; Maarif Kongresi 1921'de Ankara'da eğitim konularını görüşmüştür.",
 "I Erzurum · II Sivas · III Ankara. Manda ve himayenin reddi Erzurum ve Sivas'ın, Heyet-i Temsiliye Erzurum ve Sivas'ın konusudur.",
 "Cevap A.",
 {"B": "Yer hatası: Sivas'ta 1919'da siyasi bir kongre toplanmıştır.", "C": "Konu hatası: Manda ve himayenin reddi 1919 kongrelerinin kararıdır.",
  "D": "Yer ve konu hatası: Maarif Kongresi Erzurum'da toplanmamıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(TR, [("I", S_["Erzurum"], "Erzurum"), ("II", S_["Sivas"], "Sivas"), ("III", S_["Ankara"], "Ankara")],
               yazilar=[("Karadeniz", (35.0, 41.75), 36), ("Akdeniz", (31.0, 36.15), 36)]), baz="harita:tr"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Mustafa Kemal, Maarif Kongresi'nin açılış konuşmasında millî eğitim programının eski devrin boş inançlarından ve Doğu'dan ya da Batı'dan gelen yabancı etkilerden uzak, "
 "millî karaktere ve tarihe uygun olması gerektiğini söylemiştir.\n\n"
 "Bu konuşmaya göre,\nI. Mustafa Kemal hem Doğu'dan hem Batı'dan gelen yabancı etkilere karşı çıkmıştır.\nII. Mustafa Kemal bilim ve tekniği reddetmiştir.\n"
 "III. Mustafa Kemal'e göre eğitim millî karaktere dayanmalıdır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
 "Mustafa Kemal yabancı etkilere kapalı ama bilime açık bir eğitim istemiştir; eğitimin çağdaş olmasını da savunmuştur.",
 "I: 'Doğu'dan ya da Batı'dan gelen yabancı etkiler' · III: 'millî karaktere uygun' · II: Yabancı etkiye karşı çıkmak bilimi reddetmek değildir.",
 "I ve III. Cevap B.",
 {"A": "Eksik çıkarım: III de konuşmadan çıkarılabilir.", "C": "Aşırı genelleme: Yabancı etkilere karşı çıkmak bilim ve tekniği reddetmek değildir.",
  "D": "Aşırı genelleme: II çıkarılamaz."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Maarif Kongresi temsilî olarak canlandırılmıştır. Kongreye Anadolu'nun çeşitli yerlerinden gelen kadın ve erkek öğretmenler katılmıştır.\n\n"
 "<b>Kongrenin katılımcıları dikkate alındığında aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
 ["Eğitim konularında bu alanda çalışanların görüşlerine başvurulmuştur.", "Kongreye yalnızca askerler katılmıştır.",
  "Kongre yabancı temsilcilerle yapılmıştır.", "Kongrede yalnızca Ankara'nın eğitim sorunları görüşülmüştür."], "A",
 "Kongreye eğitimin içindeki öğretmenler katılmış, eğitim programı onların görüşleriyle tartışılmıştır.",
 "Görsel: öğretmenler, kürsü, bayrak.",
 "Cevap A.",
 {"B": "Görselle çelişir: Katılımcılar öğretmendir.", "C": "Bilgiyle çelişir: Katılımcılar Anadolu'dan gelen öğretmenlerdir.",
  "D": "Bilgiyle çelişir: Anadolu'nun çeşitli yerlerinden katılım vardır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=kongre("Maarif Kongresi · 1921"), baz="ITA833_V01"))

# 4 · K3 · olumsuz · orta · uzun şıklı
S.append(Q("K3", "orta", "metin",
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Maarif Kongresi'ni toplamasının amaçları arasında gösterilemez?</b>",
 ["Millî bir eğitim programının esaslarını belirlemek", "Öğretmenleri bir araya getirerek eğitimle ilgili görüşlerini almak",
  "Savaş sonrasında uygulanacak eğitim anlayışına yön vermek", "Kongre aracılığıyla İtilaf devletleriyle barış görüşmelerine başlamak"], "D",
 "Maarif Kongresi bir eğitim kongresidir; diplomatik görüşmelerle ilgisi yoktur.",
 "A, B, C eğitimle ilgili amaçlardır. D diplomatik bir amaçtır.",
 "D. Cevap D.",
 {"A": "Amaçtır: Millî eğitim programı tartışılmıştır.", "B": "Amaçtır: Öğretmenler kongreye katılmıştır.", "C": "Amaçtır: Geleceğin eğitimine yön verilmiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · çizgi grafik · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte, Maarif Kongresi'ne katılmak için Kastamonu'dan Ankara'ya yola çıkan temsilî bir öğretmenin her günün sonunda toplam aldığı yol gösterilmiştir.\n\n"
 "<b>Grafiğe göre öğretmen günde ortalama kaç km yol almıştır?</b>",
 ["30", "40", "48", "60"], "B",
 "O yıllarda yolculuklar at arabası ya da kağnıyla günlerce sürüyordu.",
 "6 günde toplam 240 km → 240 ÷ 6 = 40 km.",
 "40 km. Cevap B.",
 {"A": "İşlem hatası: Toplam yol 8 güne bölünmüş.", "C": "İşlem hatası: Toplam yol 5 güne bölünmüş.",
  "D": "Okuma hatası: Toplam yol 4 güne bölünmüş."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cizgi(["1. gün", "2. gün", "3. gün", "4. gün", "5. gün", "6. gün"], [("Toplam alınan yol", [40, 85, 125, 165, 205, 240])],
              ybas="km", baslik="Kastamonu'dan Ankara'ya yolculuk (temsilî)", ylim=(0, 280)), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Maarif Kongresi'nde rol alanlar, sağda bu rollerle ilgili bilgiler verilmiştir. Sağdaki bilgilerden biri açıkta kalacaktır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-d, 2-b, 3-c"], "A",
 "Mustafa Kemal açılış konuşmasını yaptı; öğretmenler eğitim programı üzerine görüş bildirdi; kongreyi TBMM Hükûmeti'nin Maarif Vekâleti düzenledi.",
 "1 → a · 2 → b · 3 → c · d açıkta (kongre İstanbul'dan yönetilmedi).",
 "Cevap A.",
 {"B": "Kayma: Mustafa Kemal ile öğretmenlerin rolleri yer değiştirmiş.", "C": "Kayma: Öğretmenler ile hükûmetin rolleri yer değiştirmiş.",
  "D": "Hatalı bilgi: Kongre İstanbul'dan yönetilmemiştir."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Mustafa Kemal", "Öğretmenler", "TBMM Hükûmeti"], ["Açılış konuşmasını yaptı.", "Eğitim programı üzerine görüş bildirdi.",
                                                                  "Maarif Vekâleti aracılığıyla kongreyi düzenledi.", "Kongreyi İstanbul'dan yönetti."], fs=32), baz="ITA833_V15"))

# 7 · K7 · neden-sonuç sıralama · orta
S.append(Q("K7", "orta", "metin",
 "I. Tevhid-i Tedrisat Kanunu ile eğitimde birlik sağlandı.\nII. Eski eğitim yöntemlerinin milleti geri bıraktığı düşünüldü.\n"
 "III. Harf İnkılabı ile okuma yazma öğrenmek kolaylaştı.\nIV. Maarif Kongresi'nde millî bir eğitim programının gerekliliği vurgulandı.\n\n"
 "<b>Yukarıdaki gelişmelerin neden-sonuç ilişkisine ve kronolojiye göre doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - III", "IV - II - I - III", "II - IV - III - I", "II - I - IV - III"], "A",
 "Eski yöntemlerin eleştirisi → kongrede millî eğitim (1921) → Tevhid-i Tedrisat (1924) → Harf İnkılabı (1928).",
 "Zincirin başı düşüncedir (II); kongre (IV) onu dile getirir; uygulamalar 1924 ve 1928'dedir.",
 "Cevap A.",
 {"B": "Neden-sonuç: Kongredeki vurgu, eski yöntemlerin eleştirisinin sonucudur.", "C": "Kronoloji: Tevhid-i Tedrisat Harf İnkılabı'ndan öncedir.",
  "D": "Kronoloji: Tevhid-i Tedrisat kongreden sonradır."},
 kalip="", beceri="neden-sonuç", sira_sabit=True))

# 8 · K8 · terazi boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki terazinin bir kefesine “Askerî zafer” yazılmış, diğer kefesi boş bırakılmıştır. Terazinin dengede olması, Mustafa Kemal'e göre iki unsurun birbirini tamamlaması gerektiğini anlatmaktadır.\n\n"
 "<b>Mustafa Kemal'in görüşlerine göre boş kefeye aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Eğitim alanındaki başarı", "Yabancı eğitim programları", "Saltanat yönetimi", "Ezbere dayalı öğretim"], "A",
 "Mustafa Kemal askerî zaferin eğitim alanındaki başarıyla tamamlanması gerektiğini söylemiştir.",
 "Askerî zafer ↔ eğitim (asıl zafer).",
 "Cevap A.",
 {"B": "Ters anlam: Yabancı etkilerden uzak bir eğitim istenmiştir.", "C": "Konu dışı: Saltanat eğitimle tamamlanacak bir unsur değildir.",
  "D": "Ters anlam: Ezberci eğitim eleştirilmiştir."},
 kalip="görselli", beceri="kavram",
 gorsel=terazi_("Askerî zafer", "?", fs=40), baz="ITA833_V06"))

# 9 · K10 · zaman şeridi hata · kolay
S.append(Q("K10", "kolay", "şema",
 "Bir öğrenci eğitimle ilgili bazı gelişmeleri yukarıdaki zaman şeridine yerleştirmiştir.\n\n<b>Öğrencinin zaman şeridinde yanlış yere koyduğu gelişme aşağıdakilerden hangisidir?</b>",
 ["TBMM'nin açılması", "Maarif Vekâleti'nin kurulması", "Tevhid-i Tedrisat Kanunu", "Maarif Kongresi"], "C",
 "Tevhid-i Tedrisat Kanunu 3 Mart 1924'te kabul edilmiştir; Ocak 1921'e yerleştirilemez.",
 "Nisan 1920 ✓ · Mayıs 1920 ✓ · Ocak 1921 Tevhid-i Tedrisat ✗ · Temmuz 1921 ✓ · Ağustos 1921 ✓.",
 "Cevap C.",
 {"A": "Doğru yer: TBMM Nisan 1920'de açılmıştır.", "B": "Doğru yer: Maarif Vekâleti Mayıs 1920'de kurulmuştur.",
  "D": "Doğru yer: Kongre Temmuz 1921'de toplanmıştır."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=zaman(["Nisan 1920\nTBMM açıldı", "Mayıs 1920\nMaarif Vekâleti", "Ocak 1921\nTevhid-i Tedrisat", "Temmuz 1921\nMaarif Kongresi", "Ağustos 1921\nSakarya"], fs=32), baz="ITA833_V17"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["3", "5", "7", "8"], "C",
 "Kongre Büyük Taarruz'dan önce toplanmış, savaş planları değil eğitimin millî esaslara göre düzenlenmesi konuşulmuştur.",
 "Kök Y → sağ kutu 'savaş planları görüşüldü' Y → d kutusu 'eğitimin millî esaslara göre düzenlenmesi konuşuldu' D → 7.",
 "7 numaralı çıkış. Cevap C.",
 {"A": "Hatalı başlangıç: Kongrenin Büyük Taarruz'dan sonra toplandığı doğru sanılmış.", "B": "Hatalı değerlendirme: Savaş planlarının görüşüldüğü doğru sanılmış.",
  "D": "Hatalı değerlendirme: Son yargı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Maarif Kongresi Büyük Taarruz'dan sonra toplanmıştır.",
             ["Kongre İzmir'de toplanmıştır.", "Kongrede savaş planları görüşülmüştür."],
             ["Kongreye yabancılar katılmıştır.", "Kongre 1923'te toplanmıştır.",
              "Kongre ertelenmiştir.", "Eğitimin millî esaslara göre düzenlenmesi konuşulmuştur."]), baz="ITA833_V14"))

# 11 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Mustafa Kemal 1922'de TBMM'de “Hükûmetin en verimli ve en önemli görevi eğitim işleridir.” demiştir. Yukarıdaki balonlarda üç öğrencinin bu sözle ilgili yorumları verilmiştir.\n\n"
 "<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Elif ve Defne", "Elif ve Ali", "Yalnız Defne", "Elif, Ali ve Defne"], "A",
 "Söz eğitimin devletin öncelikli görevi olduğunu anlatır; bu da eğitime kaynak ayrılmasını gerektirir. Ordunun önemsiz olduğu söylenmemiştir.",
 "Elif (D) · Ali (Y) · Defne (D).",
 "Elif ve Defne. Cevap A.",
 {"B": "Hatalı değerlendirme: Ali'nin yorumu sözde yoktur.", "C": "Eksik değerlendirme: Elif'in yorumu da doğrudur.",
  "D": "Aşırı yorum: Söz ordunun önemsiz olduğunu göstermez."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["elif", "ali", "defne"], ["Eğitim, devletin öncelikli görevi sayılmıştır.", "Bu söz, ordunun önemsiz olduğunu gösterir.",
                                             "Devletin eğitime kaynak ayırması gerektiği sonucu çıkar."], fs=36), baz="ITA833_V12"))

# 12 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Osmanlı Devleti'nin son döneminde medreseler, mektepler, azınlık ve yabancı okulları gibi farklı eğitim kurumları bir arada bulunuyordu. "
 "Bir öğrenci şu yorumu yapmıştır: “Mustafa Kemal'in Maarif Kongresi'nde millî bir eğitim programı istemesi, eğitimdeki dağınıklığı gidermeye yönelikti.”\n\n"
 "<b>Öğrencinin bu yorumu yapabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Bu kurumların farklı programlar uyguladığını ve ortak bir millî amaç taşımadığını", "Kongrenin 16 Temmuz 1921'de açıldığını",
  "Kongreye kadın öğretmenlerin de katıldığını", "Mustafa Kemal'in açılış konuşmasını cepheden gelerek yaptığını"], "A",
 "Farklı kurumların farklı programları eğitimde birliği engelliyordu; millî program bu dağınıklığa çözüm olarak görülmüştür.",
 "Yorumun anahtarı 'dağınıklık'; kurumların farklı programlar uyguladığı bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Tarih bilgisi dağınıklığı açıklamaz.", "C": "Doğru ama ilgisiz: Katılımcılar dağınıklıkla ilgili değildir.",
  "D": "Doğru ama ilgisiz: Zamanlamayla ilgilidir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3d · düzeltme · kolay
S.append(Q("Tip3d", "kolay", "metin",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Maarif Kongresi'ne yalnızca Ankara'daki öğretmenler katılmıştır.”\n\n"
 "<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“yalnızca Ankara'daki” yerine “Anadolu'nun çeşitli yerlerinden gelen” yazılmalıdır.", "“Maarif Kongresi'ne” yerine “Sivas Kongresi'ne” yazılmalıdır.",
  "“öğretmenler” yerine “milletvekilleri” yazılmalıdır.", "“Ankara'daki” yerine “İstanbul'daki” yazılmalıdır."], "A",
 "Kongreye Anadolu'nun çeşitli yerlerinden kadın ve erkek öğretmenler katılmıştır.",
 "Hata katılımcıların geldiği yerde.",
 "Cevap A.",
 {"B": "Yeni hata: Sivas Kongresi'ne delegeler katılmıştır.", "C": "Yeni hata: Katılımcılar öğretmenlerdir.", "D": "Hata sürer: Katılım tek bir şehirden değildir."},
 kalip="", beceri="düzeltme"))

# 14 · S1 · belge (gündem) · zor
S.append(Q("S1", "zor", "belge",
 "Yukarıda Maarif Kongresi'nde görüşülmek üzere hazırlandığı varsayılan temsilî bir gündem verilmiştir.\n\n<b>Bu gündeme göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Eğitimin farklı kademeleri birlikte ele alınmıştır.", "Öğretmenlerin durumu önemsenmiştir.",
  "Eğitimin millî esaslara dayanması hedeflenmiştir.", "Kongrede askerî konulara öncelik verilmiştir."], "D",
 "Gündemde yalnız eğitimle ilgili maddeler vardır.",
 "Gündem: millî eğitim programının esasları · ilk ve orta öğretim · öğretmenlerin yetiştirilmesi ve durumları.",
 "D. Cevap D.",
 {"A": "Söylenebilir: İlk ve orta öğretim birlikte ele alınmıştır.", "B": "Söylenebilir: Öğretmenlerin durumu gündemdedir.",
  "C": "Söylenebilir: Millî eğitim programının esasları gündemdedir."},
 kalip="görselli", beceri="belge yorumlama", kok_tipi="olumsuz",
 gorsel=belge_("resmi", ["MAARİF KONGRESİ GÜNDEMİ (temsilî)",
                         "1. Millî eğitim programının esasları\n2. İlk ve orta öğretimin düzenlenmesi\n3. Öğretmenlerin yetiştirilmesi ve durumları"], fs=38), baz="ITA833_V07"))

# 15 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir yapının temeli sağlam atılmazsa üzerine kat çıkılamaz; temel atıldıktan sonra katlar birer birer yükselir.\n\n"
 "<b>Bu benzetmeye en uygun düşen gelişme aşağıdakilerden hangisidir?</b>",
 ["Maarif Kongresi'nde belirlenen esasların sonraki yıllardaki eğitim düzenlemelerine zemin hazırlaması", "Kuvayımilliye birliklerinin düzenli orduya katılması",
  "TBMM heyetinin Londra Konferansı'na gönderilmesi", "Ordunun Sakarya Nehri'nin doğusuna çekilmesi"], "A",
 "Kongrede eğitim anlayışının temeli atılmış; Tevhid-i Tedrisat ve Harf İnkılabı gibi düzenlemeler bunun üzerine yükselmiştir.",
 "Temel = kongrede belirlenen esaslar · katlar = sonraki eğitim düzenlemeleri.",
 "Cevap A.",
 {"B": "Yüzeysel benzerlik: Askerî bir düzenlemedir; eğitimle ilgili temel-kat ilişkisi yoktur.", "C": "Benzerlik yok: Diplomatik bir girişimdir.",
  "D": "Benzerlik yok: Askerî bir harekettir."},
 kalip="uzun şıklı", beceri="analoji", uzun=True))

set_yaz(K, 7, S)
