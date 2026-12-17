from arac import *
S = []
# 1 K2 boğaz mayın · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Çanakkale Boğazı'nda Nusret mayın gemisinin Mart 1915'te Erenköy koyuna döşediği mayın hattı (siyah noktalar) ve boğaza giren İtilaf zırhlıları temsilî olarak gösterilmiştir.\n\n"
 "<b>Harita ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Osmanlı Devleti, boğazın denizden geçilmesini zorlaştıracak önlemler almıştır.", "İtilaf donanması boğazı kolayca geçerek İstanbul'a ulaşmıştır.",
  "Mayınlar boğazın Karadeniz'e açılan kuzey ağzına döşenmiştir.", "Çanakkale'de yalnızca kara savaşları yapılmıştır."],
 ["Ters bilgi: 18 Mart'ta donanma boğazı geçememiştir.", "Harita okuma: Mayınlar Ege tarafındaki Erenköy koyundadır.", "Ters bilgi: Haritada deniz savaşı unsurları vardır."],
 "Nusret'in döşediği mayınlar 18 Mart 1915'te İtilaf zırhlılarının batmasında etkili olmuştur.", "Mayın hattı → boğaz savunması.",
 g=("ust", "V04", []), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Çanakkale Savaşları ile ilgili şu bilgiler verilmiştir:\n\n"
 "I. Boğazlar kapalı kaldığı için İtilaf devletleri Rusya'ya yardım ulaştıramamıştır.\nII. Savaşın birkaç yıl daha uzadığı kabul edilmektedir.\n"
 "III. Mustafa Kemal, kazandığı başarılarla ordu ve halk arasında tanınmıştır.\nIV. Osmanlı Devleti, bu zaferin ardından savaştan çekilmiştir.\n\n"
 "<b>Bunlardan hangileri Çanakkale Savaşları'nın sonuçları arasında gösterilebilir?</b>",
 ["I, II ve III", "I ve IV", "II ve IV", "I, III ve IV"],
 ["Ters bilgi: Osmanlı savaşa 1918'e kadar devam etmiştir.", "Ters bilgi: IV yanlıştır; I ve III de sonuçtur.", "Ters bilgi: IV yanlıştır."],
 "Çanakkale Zaferi Rusya'ya yardımı engellemiş, savaşı uzatmış ve Mustafa Kemal'i tanıtmıştır; Osmanlı savaşı Mondros'a kadar sürdürmüştür.", "I, II, III doğru; IV yanlış.",
 beceri="neden-sonuç"))

# 3 K5 çok sütunlu tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Osmanlı Devleti'nin bazı cepheleri ile ilgili bilgiler “+” (var) ve “−” (yok) işaretleriyle gösterilmiştir.\n\n"
 "<b>Tabloya göre hem savunma cephesi olan hem de Mustafa Kemal'in görev yaptığı cepheler hangileridir?</b>",
 ["Çanakkale ve Suriye-Filistin", "Kafkas ve Çanakkale", "Kanal ve Irak", "Irak ve Suriye-Filistin"],
 ["Tablo okuma: Kafkas saldırı cephesidir.", "Tablo okuma: Kanal saldırı cephesidir; ikisinde de Mustafa Kemal yoktur.", "Tablo okuma: Irak'ta Mustafa Kemal görev yapmamıştır."],
 "Mustafa Kemal Çanakkale, Kafkas ve Suriye-Filistin cephelerinde görev yapmıştır.", "Savunma + MK: Çanakkale, Suriye-Filistin.",
 g=("gk", "tablo_svg", ["Cephe", "Saldırı amaçlı", "Savunma", "Mustafa Kemal"],
    [["Kafkas", "+", "−", "+"], ["Kanal", "+", "−", "−"], ["Çanakkale", "−", "+", "+"], ["Irak", "−", "+", "−"], ["Suriye-Filistin", "−", "+", "+"]]),
 beceri="tablo okuma"))

# 4 K3 olumsuz tabya · kolay
S.append(q("görselli", "kolay", "K3",
 "Görselde Çanakkale'de bir kıyı tabyası ve boğaza giren İtilaf zırhlıları canlandırılmıştır.\n\n<b>Bu görselle ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Çanakkale'de çatışmalar yalnızca karada yapılmıştır.", "Boğaz, kıyıya yerleştirilen toplarla savunulmuştur.",
  "İtilaf devletleri boğazı donanmayla geçmeye çalışmıştır.", "Kıyı tabyaları, düşman gemilerinin ilerleyişini zorlaştırmıştır."],
 ["Görsel okuma: Kıyıdaki top bunu gösterir.", "Görsel okuma: Zırhlılar boğazdadır.", "Görsel okuma: Top-gemi karşılaşması görülmektedir."],
 "Çanakkale'de önce 18 Mart deniz savaşı, ardından kara savaşları yapılmıştır.", "Deniz + kara; 'yalnızca karada' yanlış.",
 g=("ust", "V26", ["18 Mart 1915"], [], 56), kok_tipi="olumsuz", beceri="görsel yorumlama"))

# 5 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Çanakkale Savaşları ile ilgili bazı gelişmeler şunlardır:\n\nI. Kara savaşlarının başlaması\nII. 18 Mart deniz savaşı\nIII. İtilaf kuvvetlerinin Gelibolu'dan çekilmesi\nIV. İtilaf donanmasının boğaz girişindeki tabyaları bombalamaya başlaması\n\n"
 "<b>Bu gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["IV - II - I - III", "II - IV - I - III", "IV - I - II - III", "I - II - IV - III"],
 ["Kronoloji: Bombardıman 18 Mart'tan öncedir.", "Kronoloji: Deniz savaşı kara savaşından öncedir.", "Kronoloji: Kara savaşları en son başlamıştır, çekilme Ocak 1916'dır."],
 "Şubat 1915 bombardıman, 18 Mart 1915 deniz savaşı, 25 Nisan 1915 çıkarma, Ocak 1916 çekilme.", "IV → II → I → III.", kok_tipi="sıralama", beceri="kronoloji"))

# 6 K13 görüş kartları · orta
S.append(q("görselli", "orta", "K13",
 "Yukarıda üç öğrencinin Çanakkale Savaşları'nın önemi hakkındaki görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Ayşe ve Kerem", "Yalnız Ayşe", "Ayşe ve Yusuf", "Kerem ve Yusuf"],
 ["Eksik değerlendirme: Kerem'in görüşü de doğrudur.", "Ters bilgi: Osmanlı Devleti savaştan yenik çıkmıştır.", "Ters bilgi: Yusuf'un görüşü yanlıştır."],
 "Çanakkale'nin geçilememesi Rusya'yı zor durumda bırakmış, zafer Türk milletine özgüven kazandırmıştır; ancak Osmanlı Devleti savaşı kaybetmiştir.",
 "Ayşe D, Kerem D, Yusuf Y.",
 g=("gk", "kartlar", [("Ayşe", "Boğazın geçilememesi Rusya'yı yardımsız bıraktı ve oradaki ihtilali kolaylaştırdı.", 0),
                      ("Kerem", "Çanakkale Zaferi, Türk milletine daha sonraki mücadeleler için inanç ve güven kazandırdı.", 1),
                      ("Yusuf", "Çanakkale Zaferi ile Osmanlı Devleti Birinci Dünya Savaşı'ndan galip çıktı.", 2)]),
 kok_tipi="görüş", beceri="değerlendirme"))

# 7 K11 hipotez-kanıt grafik · zor
S.append(q("grafikli", "zor", "K11",
 "Tarih öğretmeni öğrencilerine şu hipotezi vermiştir: “Birinci Dünya Savaşı yıllarında Osmanlı Devleti'nde halk ağır ekonomik sıkıntılar yaşamıştır.”\n"
 "Grafikte İstanbul'da ekmek fiyatının 1914 yılına göre kaç kat arttığı temsilî olarak verilmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["Ekmek fiyatının savaş boyunca her yıl artarak 1918'de 1914'ün yaklaşık yirmi katına çıkması", "Mustafa Kemal'in Anafartalar'da önemli bir başarı kazanması",
  "Bulgaristan'ın 1915'te İttifak devletlerinin yanında savaşa girmesi", "Kutülamare'de bir İngiliz ordusunun teslim alınması"],
 ["İlgisiz kanıt: Askerî bir başarıdır, ekonomik durumu göstermez.", "İlgisiz kanıt: Diplomatik bir gelişmedir.", "İlgisiz kanıt: Askerî bir başarıdır."],
 "Savaş yıllarında üretimin düşmesi, karaborsa ve kıtlık halkın geçimini zorlaştırmıştır.", "Fiyat 1 → 20 kat; hipotezle doğrudan ilgili.",
 g=("cizgi", "İstanbul'da ekmek fiyatı (1914 = 1, temsilî)", ["1914", "1915", "1916", "1917", "1918"], [("Fiyat (kat)", [1, 2, 5, 12, 20], 0)], "kat"),
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 8 K6 eşleştirme 4+4 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda bazı cepheler, sağ sütununda bu cephelerle ilgili bilgiler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-d, 3-b, 4-a", "1-b, 2-d, 3-a, 4-c"],
 ["Karıştırılan cephe: Kanal ile Kafkas yer değiştirmiş.", "Karıştırılan cephe: Hicaz ile Irak yer değiştirmiş.", "Karıştırılan cephe: Kanal ile Irak yer değiştirmiş."],
 "Kanal: İngiltere'nin sömürge yolu; Kafkas: Sarıkamış; Hicaz-Yemen: Medine savunması; Irak: Basra'dan ilerleme.", "1-c, 2-d, 3-a, 4-b.",
 g=("ust", "V34", ["Kanal Cephesi", "Kafkas Cephesi", "Hicaz-Yemen Cephesi", "Irak Cephesi",
                   "Kutsal yerler korunmaya çalışıldı; Medine uzun süre savunuldu.", "İngilizler Basra'dan kuzeye ilerleyerek petrol bölgelerine ulaşmak istedi.",
                   "İngiltere'nin Hindistan'a giden yolunu kesmek amaçlandı.", "Sarıkamış'ta ağır kış koşullarında büyük kayıplar verildi."], [], 40, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 9 Tip3d düzeltme · kolay
S.append(q("bağlam", "kolay", "Tip3d",
 "Emre, ödevine şu cümleyi yazmıştır: “Osmanlı Devleti, Birinci Dünya Savaşı'na İtilaf devletlerinin yanında girmiş ve İngiltere ile Fransa'nın müttefiki olmuştur.”\n\n"
 "<b>Emre'nin cümlesini doğru hâle getirmek için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“İtilaf” yerine “İttifak”, “İngiltere ile Fransa'nın” yerine “Almanya ile Avusturya-Macaristan'ın” yazılmalıdır.",
  "Yalnızca “Fransa” yerine “Rusya” yazılmalıdır.", "“Birinci” yerine “İkinci” yazılmalıdır.", "Yalnızca “İngiltere” yerine “İtalya” yazılmalıdır."],
 ["Eksik düzeltme: Rusya da İtilaf'tadır.", "İlgisiz düzeltme: Savaş adı doğrudur.", "Eksik düzeltme: İtalya da 1915'te İtilaf'a katılmıştır."],
 "Osmanlı Devleti, Almanya ve Avusturya-Macaristan ile aynı blokta (İttifak) savaşmıştır.", "Blok ve müttefikler değişmeli.", kok_tipi="düzeltme", beceri="hata düzeltme"))

# 10 K4 hesap Sarıkamış · orta
S.append(q("görselli", "orta", "K4",
 "Görselde Kafkas Cephesi'nde karlı dağlarda ilerleyen askerler canlandırılmıştır. Bir kaynakta, yaklaşık 90 bin askerle başlanan Sarıkamış harekâtında yaklaşık 60 bin askerin soğuk ve salgın hastalıklar nedeniyle hayatını kaybettiği belirtilmektedir.\n\n"
 "<b>Bu bilgilere göre harekâta katılan askerlerin yaklaşık ne kadarı hayatını kaybetmiştir ve bu kaybın temel nedeni nedir?</b>",
 ["Üçte ikisi - Ağır kış koşulları ve yetersiz hazırlık", "Yarısı - Düşmanla yapılan deniz savaşları", "Üçte biri - Çöl sıcağı ve susuzluk", "Dörtte üçü - Mayınlı sularda batan gemiler"],
 ["Hesap ve neden hatası: Kara cephesidir.", "Hesap ve neden hatası: Çöl Kanal Cephesi'dir.", "Hesap ve neden hatası: 60/90 = 2/3."],
 "Sarıkamış harekâtında kış şartları ve hazırlıksızlık yüzünden çok sayıda asker şehit olmuştur.", "60/90 = 2/3; soğuk.",
 g=("ust", "V05", []), beceri="hesaplama"))

# 11 K2 kağnı · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Çanakkale Savaşları sırasında cepheye top mermisi taşıyan bir kağnı ve yanında duran bir kadın canlandırılmıştır.\n\n<b>Görsel, aşağıdakilerden hangisine örnek gösterilebilir?</b>",
 ["Cephe gerisindeki halkın da savaşa destek verdiğine", "Osmanlı ordusunun modern taşıtlarla donatıldığına",
  "Çanakkale'de savaşın yalnızca denizde yapıldığına", "Kadınların savaş yıllarında üretimden uzak kaldığına"],
 ["Görsel okuma: Kağnı ilkel bir taşıttır.", "İlgisiz: Görsel kara taşımacılığını gösterir.", "Ters çıkarım: Kadın cephane taşımaya katılmaktadır."],
 "Kastamonu ve çevresinden kadınlar ve yaşlılar kağnılarla cepheye cephane taşımıştır.", "Kağnı + kadın → halk desteği.",
 g=("ust", "V29", []), beceri="görsel yorumlama"))

# 12 H1 telgraf · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 25 Nisan 1915'te Çanakkale'de bir karargâha ulaşan telgraf temsilî olarak verilmiştir.\n\n<b>Bu belgeye göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["İtilaf devletleri, 18 Mart'ta denizden geçemedikleri boğazı karaya asker çıkararak ele geçirmeye çalışmıştır.",
  "İtilaf devletleri 25 Nisan'da boğazı geçerek İstanbul'a ulaşmış, Osmanlı ordusu geri çekilmiştir.",
  "Osmanlı ordusu, Çanakkale'de yalnızca deniz kuvvetleriyle savunma yapmayı tercih etmiştir.",
  "Telgrafta sözü edilen çıkarmalar, Kafkas Cephesi'nde Ruslara karşı yapılan bir saldırıdır."],
 ["Ters bilgi: Belgede düşmanın durdurulduğu yazılıdır.", "Ters bilgi: Belgede tümenlerin karada savaştığı anlatılır.", "Konum hatası: Arıburnu ve Seddülbahir Çanakkale'dedir."],
 "Kara savaşları 25 Nisan 1915'te Arıburnu ve Seddülbahir çıkarmalarıyla başlamıştır.", "Çıkarma → karadan ele geçirme girişimi.",
 g=("ust", "V16", ["TELGRAF · 25 NİSAN 1915", "Düşman sabahleyin Arıburnu ve Seddülbahir'e asker çıkardı.", "Düşman tepelere doğru ilerlemeye çalışıyor.",
                   "19. Tümen Arıburnu'na sevk edildi.", "Tümen düşmanı tepelerde durdurdu.", "Çarpışmalar sürüyor, takviye isteniyor.", "(temsilî belge)"], [], 34),
 beceri="kaynak yorumlama"))

# 13 Tip3k karar · zor
S.append(q("uzun şıklı", "zor", "Tip3k",
 "Bir öğretmen, okul koridorunda Çanakkale Savaşları'nın Türk milletine kazandırdıklarını anlatan bir pano hazırlayacaktır. "
 "Panoda zaferin ordunun ve halkın kendine güvenini artırdığı, Mustafa Kemal'in önderliğinin görüldüğü ve bu ruhun Millî Mücadele'ye taşındığı anlatılacaktır.\n\n"
 "<b>Öğretmenin panoya koyacağı başlık aşağıdakilerden hangisi olursa amacına en uygun olur?</b>",
 ["Çanakkale: Bir milletin kendine güveninin yeniden doğuşu", "Çanakkale: Osmanlı Devleti'nin Birinci Dünya Savaşı'nı kazandığı yer",
  "Çanakkale: Rusya'ya yardımın ulaştırıldığı yol", "Çanakkale: Yalnızca denizde kazanılan bir zafer"],
 ["Ters bilgi: Osmanlı savaşı kaybetmiştir.", "Ters bilgi: Yardım ulaştırılamamıştır.", "Eksik bilgi: Kara savaşları da vardır."],
 "Çanakkale Zaferi, Millî Mücadele'nin manevi temellerinden biri sayılır.", "Güven + önderlik + Millî Mücadele → özgüvenin doğuşu.", kok_tipi="karar", beceri="karar verme"))

O = [
 oy("18 Mart 1915'te İtilaf donanması Çanakkale Boğazı'nı geçmek için büyük bir saldırı başlattı. Erenköy koyuna gizlice döşenen mayınlar ve kıyı topları nedeniyle birçok zırhlı battı ya da ağır hasar gördü.",
    [("18 Mart saldırısının hangi tarafın zaferiyle sonuçlandığını yazınız.", 5, "Osmanlı Devleti (Türk tarafı)."),
     ("Bu başarısızlıktan sonra İtilaf devletlerinin yöntemini nasıl değiştirdiğini açıklayınız.", 10, "Boğazı denizden geçemeyince Gelibolu Yarımadası'na asker çıkararak kara savaşlarına başladılar (25 Nisan 1915).")],
    g=("ust", "V04", [])),
 oy("Çanakkale Savaşları'nda Osmanlı ordusunda Anadolu'nun her yöresinden, Rumeli'den ve Arap topraklarından askerler birlikte savaştı. Pek çok okulun o yılki mezun listesi, öğrenciler cepheye gittiği için boş kaldı.",
    [("Bu bilgilerin Çanakkale Savaşları hakkında gösterdiği bir durumu yazınız.", 5, "Toplumun bütün kesimleri savaşa katıldı / büyük fedakârlık yapıldı."),
     ("Eğitimli gençlerin cephede hayatını kaybetmesinin sonraki yıllara etkisini açıklayınız.", 10, "Yetişmiş insan gücü azaldı; savaş sonrası ülkenin kalkınması ve yeniden yapılanması zorlaştı.")]),
 oy("Grafikte İstanbul'da ekmek fiyatının 1914 yılına göre kaç kat arttığı temsilî olarak verilmiştir.",
    [("Grafiğe göre fiyatın en fazla arttığı yıl aralığını yazınız.", 5, "1917-1918 (veya 1916-1917; 7-8 katlık artış)."),
     ("Savaş yıllarında fiyatların bu kadar artmasının iki nedenini açıklayınız.", 10, "Erkekler cepheye gittiği için üretim düştü; ulaşım ve ticaret aksadı; karaborsacılık arttı (her neden 5 puan).")],
    g=("cizgi", "İstanbul'da ekmek fiyatı (1914 = 1, temsilî)", ["1914", "1915", "1916", "1917", "1918"], [("Fiyat (kat)", [1, 2, 5, 12, 20], 0)], "kat")),
 oy("Sarıkamış harekâtı Aralık 1914'te ağır kış koşullarında başlatıldı. Askerlerin önemli bir kısmının kışlık giysisi yoktu ve yollar karla kaplıydı.",
    [("Sarıkamış harekâtının hangi cephede yapıldığını yazınız.", 5, "Kafkas Cephesi."),
     ("Harekâtın başarısız olmasının nedenlerini ve sonucunu açıklayınız.", 10, "Kış şartları, hazırlıksızlık ve salgın hastalıklar yüzünden çok sayıda asker şehit oldu; Ruslar Doğu Anadolu'da ilerledi.")]),
]
if __name__ == "__main__": set_kaydet("2", 2, S, O, tohum=0)
