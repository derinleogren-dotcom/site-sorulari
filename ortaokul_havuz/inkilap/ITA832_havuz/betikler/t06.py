from o832 import *
from ita83 import _yz
S = []
GENIS = (25.9, 36.2, 34.3, 42.0)

def meclis_pano(ust, alt=None):
    s = meclis_ic()
    s.ekle(_yz(520, 135, 560, 110, ust, 36, KOYU, True))
    if alt: s.ekle(_yz(520, 245, 560, 120, alt, 30))
    return s

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Mondros Ateşkes Antlaşması'ndan sonra işgal edilen bazı yerler numaralandırılmıştır.\n\n"
 "<b>II. İnönü zaferinden sonra haritada numaralandırılan yerlerden hangilerindeki işgal kuvvetleri çekilmeye başlamıştır?</b>",
 ["I ve II", "II ve III", "III ve IV", "I ve IV"], "A",
 "II. İnönü'den sonra İtalyanlar Antalya ve Konya çevresinden çekilmeye başlamıştır. İzmir Yunan, İstanbul İtilaf işgalindedir.",
 "İtalyan işgal bölgesi: I (Antalya) ve II (Konya). III İzmir (Yunan) ve IV İstanbul (İtilaf) 1922-1923'e kadar işgal altında kalmıştır.",
 "I ve II. Cevap A.",
 {"B": "Karıştırılan işgalci: İzmir'i Yunanistan işgal etmiştir; 1922'de kurtarılmıştır.", "C": "Karıştırılan işgalci: İzmir ve İstanbul İtalyan bölgesi değildir.",
  "D": "Kısmen doğru: Antalya İtalyan bölgesidir ama İstanbul 1923'e kadar işgalde kalmıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(GENIS, [("I", S_["Antalya"], "Antalya"), ("II", S_["Konya"], "Konya"), ("III", S_["İzmir"], "İzmir"), ("IV", S_["İstanbul"], "İstanbul")],
               yazilar=[("Akdeniz", (29.0, 36.5), 36), ("Ege Denizi", (26.3, 39.25), 34)]), baz="harita:genis"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "I. İnönü zaferinden sonraki birkaç ay içinde TBMM, Teşkilat-ı Esasiye Kanunu'nu kabul etti. İtilaf devletleri TBMM'yi Londra Konferansı'na çağırdı. "
 "TBMM; Afganistan ve Sovyet Rusya ile de antlaşmalar imzaladı.\n\n"
 "Bu bilgilere göre,\nI. Askerî başarı diplomatik kazanımlara zemin hazırlamıştır.\nII. TBMM, savaş sürerken hukuki düzenlemeler de yapmıştır.\n"
 "III. TBMM'nin uluslararası ilişkileri genişlemiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D",
 "I. İnönü sonrası iç (anayasa) ve dış (Londra, Afganistan, Moskova) gelişmeler yaşanmıştır.",
 "I: Zaferden sonra konferansa çağrı ve antlaşmalar. II: Teşkilat-ı Esasiye. III: Farklı devletlerle antlaşmalar.",
 "I, II ve III. Cevap D.",
 {"A": "Eksik çıkarım: Anayasa (II) ve antlaşmalar (III) da metinde vardır.", "B": "Eksik çıkarım: Afganistan ve Sovyet Rusya ile antlaşmalar III'ü destekler.",
  "C": "Eksik çıkarım: Zaferin ardından gelen davet I'i destekler."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · meclis sahnesi · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde, I. İnönü zaferinden kısa süre sonra TBMM'de kabul edilen bir kanun canlandırılmıştır. Panoda kanunun ilk maddesinin sadeleştirilmiş hâli yazılıdır.\n\n"
 "<b>Görselde canlandırılan kanun aşağıdakilerden hangisidir?</b>",
 ["Teşkilat-ı Esasiye Kanunu", "Başkomutanlık Kanunu", "Tekalif-i Millîye Emirleri", "Misakımillî"], "A",
 "20 Ocak 1921'de kabul edilen Teşkilat-ı Esasiye'nin ilk maddesi 'Egemenlik kayıtsız şartsız milletindir.' ilkesidir.",
 "Pano: TBMM, Ocak 1921 · 'Egemenlik kayıtsız şartsız milletindir.'",
 "Cevap A.",
 {"B": "Kronoloji: Başkomutanlık Kanunu Ağustos 1921'dedir; konusu yetki devridir.", "C": "Kronoloji: Tekalif-i Millîye Ağustos 1921'dedir; ordunun ihtiyaçlarıyla ilgilidir.",
  "D": "Kronoloji ve kurum: Misakımillî Ocak 1920'de Mebusan Meclisi'nde kabul edilmiştir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=meclis_pano("TBMM · Ocak 1921", "“Egemenlik kayıtsız şartsız milletindir.”"), baz="meclis_ic"))

# 4 · K3 · olumsuz · kolay
S.append(Q("K3", "kolay", "metin",
 "Millî Mücadele'de Doğu, Güney ve Batı olmak üzere üç cephede savaşılmıştır.\n\n<b>Aşağıdakilerden hangisi Batı Cephesi'nin özelliklerinden biri değildir?</b>",
 ["Düzenli ordunun ilk zaferlerini kazandığı cephe olması", "Yunan ordusuna karşı savaşılması",
  "Millî Mücadele'nin en uzun ve en zorlu cephesi olması", "Ermenilere karşı savaşılan cephe olması"], "D",
 "Ermenilere karşı Doğu Cephesi'nde savaşılmıştır. Batı Cephesi'nde Yunan ordusuna karşı savaşılmış, düzenli ordunun ilk zaferleri kazanılmıştır.",
 "A, B, C Batı Cephesi'ne aittir; D Doğu Cephesi'ne aittir.",
 "D. Cevap D.",
 {"A": "Batı'ya ait: İnönü zaferleri Batı'dadır.", "B": "Batı'ya ait: Düşman Yunan ordusudur.", "C": "Batı'ya ait: Savaş Eylül 1922'ye kadar sürmüştür."},
 kalip="", kok_tipi="olumsuz"))

# 5 · K4 · grafik · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte Batı Cephesi'ndeki savaşların, TBMM'nin açılışından (23 Nisan 1920) kaç ay sonra başladığı gösterilmiştir.\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["TBMM açıldıktan sonra bir yıl dolmadan düzenli ordu iki zafer kazanmıştır.", "Kütahya-Eskişehir Savaşları TBMM'nin açılışından iki yıl sonra yapılmıştır.",
  "I. İnönü ile II. İnönü arasında altı ay vardır.", "Üç savaş da 1920 yılında yapılmıştır."], "A",
 "I. İnönü (Ocak 1921) açılıştan 9 ay, II. İnönü (Mart 1921) 11 ay, Kütahya-Eskişehir (Temmuz 1921) 15 ay sonradır.",
 "9 ve 11 → 12'den küçük: bir yıl dolmadan iki zafer. 15 ay ≠ 24 ay. 11 - 9 = 2 ay.",
 "Cevap A.",
 {"B": "İşlem hatası: 15 ay, yaklaşık bir buçuk yıldır.", "C": "İşlem hatası: Aradaki fark 2 aydır.", "D": "Kronoloji: Üç savaş da 1921'dedir."},
 kalip="grafikli", beceri="grafik okuma",
 gorsel=cubuk(["I. İnönü", "II. İnönü", "Kütahya-Eskişehir"], [9, 11, 15], "TBMM'nin açılışından sonra geçen ay", baslik="Savaşların başlangıcı (TBMM'nin açılışından itibaren)", ylim=(0, 18)), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda bazı kavramlar, sağda açıklamalar verilmiştir. Açıklamalardan biri açıkta kalacaktır.\n\n<b>Kavramlar ile açıklamalar nasıl eşleştirilmelidir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-a, 3-d", "1-b, 2-a, 3-c"], "A",
 "Kuvayımilliye halkın bölgesel birlikleri; düzenli ordu tek merkezli disiplinli güç; Megali İdea Büyük Yunanistan hayalidir.",
 "1 → c · 2 → a · 3 → b · d (Sevr: paylaşım planı) açıkta.",
 "Cevap A.",
 {"B": "Yer değiştirme: Kuvayımilliye ile düzenli ordu karıştırılmış.", "C": "Kavram karışıklığı: Megali İdea Sevr ile karıştırılmış.",
  "D": "Kayma: Kuvayımilliye Megali İdea ile, Megali İdea Kuvayımilliye ile eşleştirilmiş."},
 kalip="görselli", beceri="kavram",
 gorsel=eslestir(["Kuvayımilliye", "Düzenli ordu", "Megali İdea"],
                 ["Tek merkezden yönetilen disiplinli askerî güç", "Büyük Yunanistan'ı kurma hayali",
                  "Halkın işgallere karşı kurduğu bölgesel silahlı birlikler", "İtilaf devletlerinin Anadolu'yu paylaşma planı"]), baz="ITA832_V17"))

# 7 · K7 · sıralama · zor
S.append(Q("K7", "zor", "metin",
 "I. TBMM ile Afganistan arasında dostluk antlaşması imzalandı.\nII. TBMM ile Sovyet Rusya arasında Moskova Antlaşması imzalandı.\n"
 "III. Londra Konferansı toplandı.\nIV. Fransa, TBMM ile görüşmek üzere Ankara'ya bir temsilci gönderdi.\n\n"
 "<b>1921 yılında yaşanan yukarıdaki diplomatik gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - I - II - IV", "I - III - II - IV", "III - II - I - IV", "IV - III - I - II"], "A",
 "Londra Konferansı (21 Şubat) → Afganistan (1 Mart) → Moskova (16 Mart) → Fransız temsilci (Haziran 1921, II. İnönü'den sonra).",
 "Şubat → 1 Mart → 16 Mart → Haziran.",
 "Cevap A.",
 {"B": "Kronoloji: Afganistan Antlaşması konferans açıldıktan sonra imzalanmıştır.", "C": "Kronoloji: Moskova, Afganistan'dan sonradır.",
  "D": "Kronoloji: Fransız temsilci II. İnönü'den sonra gelmiştir."},
 kalip="", beceri="kronoloji", sira_sabit=True))

# 8 · K8 · eksik halka (kavram) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında Londra Konferansı ile ilgili bilgiler verilmiş, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["TBMM, İtilaf devletlerince ilk kez muhatap alındı.", "Saltanat kaldırıldı.", "Doğu sınırı kesinleşti.", "Düzenli ordu kurulmaya başlandı."], "A",
 "Londra Konferansı'nda İtilaf devletleri TBMM'yi ilk kez bir konferansa çağırarak muhatap almıştır.",
 "Diğer dallar: tarih, heyet başkanı, sonuç. Boş dal konferansın bir özelliği olmalı.",
 "Cevap A.",
 {"B": "Kronoloji: Saltanat 1922'de kaldırılmıştır.", "C": "Karıştırılan antlaşma: Doğu sınırı Kars Antlaşması ile kesinleşmiştir.",
  "D": "Kronoloji: Düzenli ordu Kasım 1920'de kurulmaya başlamıştır."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("Londra Konferansı", ["Şubat-Mart 1921", "Bekir Sami Bey", "?", "Sonuçsuz kaldı"], fs=40), baz="ITA832_V20"))

# 9 · K9 · D/Y (kartlar) · orta
S.append(Q("K9", "orta", "şema",
 "Yukarıdaki kartlarda düzenli ordunun kuruluşu ile ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - Y - D - D", "D - Y - D - Y", "D - D - D - Y", "Y - Y - D - D"], "A",
 "Çerkez Ethem düzenli orduya katılmayı reddetmiştir; isyan Batı Anadolu'da (Kütahya) çıkmıştır; Kuvayımilliye bölgeseldir; Batı Cephesi ikiye ayrılmıştır.",
 "1 D · 2 Y (isyan Batı'da) · 3 D · 4 D.",
 "D - Y - D - D. Cevap A.",
 {"B": "Hatalı değerlendirme: Batı Cephesi'nin ikiye ayrıldığı yanlış sanılmış.", "C": "Hatalı değerlendirme: İsyanın Doğu Cephesi'nde çıktığı doğru sanılmış.",
  "D": "Hatalı değerlendirme: Çerkez Ethem'in reddi yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Çerkez Ethem, birliklerini düzenli orduya katmayı reddetti.", "Çerkez Ethem isyanı Doğu Cephesi'nde çıktı.",
                 "Kuvayımilliye birlikleri bölgesel olarak kurulmuştu.", "Düzenli orduya geçişte Batı Cephesi ikiye ayrıldı."], etiketler=["1", "2", "3", "4"], fs=36), baz="ITA832_V15"))

# 10 · K10 · hata (zaman şeridi) · orta
S.append(Q("K10", "orta", "şema",
 "Bir öğrenci 1921 yılında Batı Cephesi'nde yaşanan gelişmeleri yukarıdaki zaman şeridine yerleştirmiştir. Ancak iki gelişmenin yerini karıştırmıştır.\n\n"
 "<b>Yerleri karıştırılan iki gelişme aşağıdakilerden hangisidir?</b>",
 ["II. İnönü Savaşı ve Kütahya-Eskişehir Savaşları", "I. İnönü Savaşı ve Londra Konferansı",
  "Londra Konferansı ve II. İnönü Savaşı", "I. İnönü Savaşı ve Kütahya-Eskişehir Savaşları"], "A",
 "Doğru sıra: I. İnönü (Ocak) → Londra (Şubat-Mart) → II. İnönü (Mart-Nisan) → Kütahya-Eskişehir (Temmuz).",
 "Şeritte Mart-Nisan durağına Kütahya-Eskişehir, Temmuz durağına II. İnönü yazılmış.",
 "Cevap A.",
 {"B": "Doğru yerleştirme: I. İnönü ve Londra doğru yerdedir.", "C": "Kısmen: II. İnönü yanlış yerdedir ama Londra doğru yerdedir.",
  "D": "Kısmen: Kütahya-Eskişehir yanlış yerdedir ama I. İnönü doğru yerdedir."},
 kalip="görselli", beceri="hata bulma",
 gorsel=zaman(["Ocak 1921\nI. İnönü", "Şubat-Mart 1921\nLondra Konferansı", "Mart-Nisan 1921\nKütahya-Eskişehir", "Temmuz 1921\nII. İnönü"]), baz="ITA832_V18"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["2", "3", "4", "6"], "C",
 "TBMM Londra'ya çağrılmıştır; I. İnönü Ocak 1921'dedir; Gediz baskını başarısız olmuştur.",
 "Kök D → sol kutu 'I. İnönü Temmuz 1921'de yapılmıştır.' Y → b kutusu 'Gediz baskını düzenli ordunun ilk zaferidir.' Y → 4.",
 "4. Cevap C.",
 {"A": "Hatalı değerlendirme: I. İnönü'nün Temmuz 1921'de yapıldığı doğru sanılmış.", "B": "Hatalı değerlendirme: Gediz baskını zafer sanılmış.",
  "D": "Hatalı başlangıç: TBMM'nin Londra'ya çağrıldığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Londra Konferansı'na TBMM de çağrılmıştır.",
             ["I. İnönü Savaşı Temmuz 1921'de yapılmıştır.", "Konferansta Sevr aynen kabul edilmiştir."],
             ["II. İnönü Ocak 1921'dedir.", "Gediz baskını düzenli ordunun ilk zaferidir.", "Konferans Paris'te toplanmıştır.", "TBMM heyeti Misakımillî'yi savunmuştur."]), baz="ITA832_V16"))

# 12 · Tip3d · düzelt · orta
S.append(Q("Tip3d", "orta", "metin",
 "Bir öğrencinin sunumunda şu cümle yer almaktadır: “Kütahya-Eskişehir Savaşları'nda Türk ordusu Yunan ordusunu yenerek Afyon'u geri aldı.”\n\n"
 "<b>Bu cümlenin tarihsel olarak doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“Yunan ordusunu yenerek Afyon'u geri aldı” yerine “Yunan ordusuna yenilerek Afyon'u kaybetti” yazılmalıdır.",
  "“Kütahya-Eskişehir” yerine “Sakarya” yazılmalıdır ve cümlenin geri kalanı aynen kalmalıdır.",
  "“Türk ordusu” yerine “Kuvayımilliye birlikleri” yazılmalıdır ve cümlenin geri kalanı aynen kalmalıdır.",
  "“Afyon” yerine “İzmir” yazılmalıdır ve cümlenin geri kalanı aynen kalmalıdır."], "A",
 "Kütahya-Eskişehir'de Türk ordusu yenilmiş; Eskişehir, Kütahya ve Afyon kaybedilmiştir.",
 "Hatalı olan savaşın sonucudur; savaşın adı ve taraflar doğrudur.",
 "Cevap A.",
 {"B": "Kronoloji: Sakarya'dan sonra Afyon geri alınmamış; Afyon Büyük Taarruz'da kurtarılmıştır.", "C": "Kavram yanılgısı: 1921'de savaşan düzenli ordudur.",
  "D": "Kronoloji: İzmir 1922'de kurtarılmıştır."},
 kalip="uzun şıklı", beceri="hatalı ifade düzeltme", uzun=True))

# 13 · S1 · belge (gazete) · zor
S.append(Q("S1", "zor", "belge",
 "Yukarıdaki gazete haberi, II. İnönü zaferinden sonra Avrupa'da yayımlanmış gibi düzenlenmiş temsilî bir metindir.\n\n<b>Bu haberden aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["II. İnönü zaferinin Avrupa kamuoyunun TBMM'ye bakışını değiştirmeye başladığı", "Yunan ordusunun Anadolu'dan tamamen çekildiği",
  "İtilaf devletlerinin TBMM'ye savaş açtığı", "Ankara Hükûmeti'nin barış için Sevr'i kabul ettiği"], "A",
 "İnönü zaferleri, TBMM ordusunun hafife alınamayacağını göstermiş; İtilaf devletlerinin tutumunu değiştirmiştir.",
 "Haber: 'sanıldığından çok daha güçlü', 'kolay zafer düşüncesi geçerliliğini yitirdi'.",
 "Cevap A.",
 {"B": "Aşırı genelleme: Haber Yunan ordusunun çekildiğini söylemiyor.", "C": "Ters çıkarım: Haber bir savaş ilanından söz etmiyor.",
  "D": "Tarihî hata: TBMM Sevr'i hiçbir zaman kabul etmemiştir."},
 kalip="görselli + bağlam", beceri="belge yorumlama", baglam=True,
 gorsel=gazete(["ANKARA ORDUSU SANILDIĞINDAN GÜÇLÜ", "İnönü'deki ikinci yenilgi Atina'yı sarstı",
                          "Yunan ordusunun Anadolu'da kolay bir zafer kazanacağı düşüncesi artık geçerliliğini yitirmiştir."], parca_adi="osmanli_asker", yukseklik=420), baz="belge:gazete"))

# 14 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir ligde küçük bir kulüp, herkesin şampiyon gözüyle baktığı güçlü bir takımı yenince lig yöneticileri bu kulübü ilk kez önemli bir toplantıya çağırdı.\n\n"
 "<b>Bu durum, Batı Cephesi'ndeki aşağıdaki gelişmelerden hangisine en çok benzemektedir?</b>",
 ["I. İnönü zaferinden sonra TBMM'nin Londra Konferansı'na çağrılması", "Kütahya-Eskişehir'den sonra ordunun Sakarya'nın doğusuna çekilmesi",
  "Çerkez Ethem'in düzenli orduya katılmayı reddetmesi", "Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi"], "A",
 "I. İnönü zaferi, İtilaf devletlerinin TBMM'yi bir konferansa çağırmasına yol açmıştır.",
 "Ortak öğeler: Beklenmedik başarı → güçlülerin onu muhatap alması.",
 "Cevap A.",
 {"B": "Benzerlik yok: Bir yenilginin ardından geri çekilmedir.", "C": "Benzerlik yok: İç karışıklıktır.",
  "D": "Benzerlik yok: İç hukuk düzenlemesidir; başkaları tarafından muhatap alınma yoktur."},
 kalip="", beceri="analoji"))

# 15 · S3 · tablo kodlama · kolay
S.append(Q("S3", "kolay", "şema",
 "Yukarıdaki tabloda Batı Cephesi'ndeki bazı savaşlar harflerle kodlanmıştır.\n\n"
 "<b>Türk ordusunun zaferle sonuçlanan savaşlarının kodları oluş sırasına göre yazılırsa aşağıdaki şifrelerden hangisi elde edilir?</b>",
 ["A - B - D", "A - B - C", "A - B - C - D", "B - A - D"], "A",
 "I. İnönü, II. İnönü ve Sakarya zaferdir; Kütahya-Eskişehir yenilgidir.",
 "Zaferler: A (Ocak 1921), B (Mart-Nisan 1921), D (Ağustos-Eylül 1921). C yenilgi.",
 "A - B - D. Cevap A.",
 {"B": "Hatalı değerlendirme: Kütahya-Eskişehir zafer sayılmış, Sakarya atlanmış.", "C": "Hatalı değerlendirme: Yenilgi de zaferlere katılmış.",
  "D": "Sıralama hatası: I. İnönü, II. İnönü'den öncedir."},
 kalip="görselli", beceri="tablo okuma", sira_sabit=True,
 gorsel=tablo(["Kod", "Savaş", "Tarih"], [["A", "I. İnönü", "Ocak 1921"], ["B", "II. İnönü", "Mart-Nisan 1921"], ["C", "Kütahya-Eskişehir", "Temmuz 1921"],
                                        ["D", "Sakarya", "Ağustos-Eylül 1921"]], fs=34), baz="ITA832_V12"))

set_yaz(K, 6, S)
