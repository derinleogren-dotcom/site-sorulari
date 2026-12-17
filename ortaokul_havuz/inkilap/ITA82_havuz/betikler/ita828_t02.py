from arac import *
from ita828_ortak import *
S = []
# 1 K2 V18 · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Edirne, 2 İzmir, 3 Antalya, 4 Adana, 5 Erzurum; kırmızı nokta Ankara).\n\n<b>Sevr Antlaşması'na göre 3 numaralı yer ve çevresi hangi devletin nüfuz bölgesine bırakılmıştır?</b>",
 ["Yunanistan", "İtalya", "Fransa", "İngiltere"],
 ["Karıştırılan bölge: Yunanistan'a İzmir ve Doğu Trakya bırakılmıştır.", "Karıştırılan bölge: Fransa'ya Adana ve çevresi bırakılmıştır.", "Karıştırılan bölge: İngiltere'ye Anadolu'da bir nüfuz bölgesi ayrılmamıştır."],
 "Sevr Antlaşması'yla aynı gün yapılan düzenlemelere göre Antalya ve Konya'nın güneyi İtalya'nın nüfuz bölgesine bırakılmıştır.", "Antalya → İtalya.", cevap="B",
 g=("ust", "V18", [], ["1", "2", "3", "4", "5"], 40), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması ile ilgili şunlar söylenmiştir:\n\nI. İstanbul hükûmetinin temsilcileri tarafından imzalanmıştır.\nII. Osmanlı Mebusan Meclisi'nde onaylanarak yürürlüğe girmiştir.\nIII. TBMM tarafından tanınmamıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve III", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: III de doğrudur.", "Ters bilgi: Mebusan Meclisi kapalı olduğu için Sevr onaylanmamıştır.", "Ters bilgi: II yanlıştır."],
 "Sevr'i İstanbul hükûmetinin temsilcileri imzalamış, TBMM antlaşmayı tanımamıştır. Osmanlı Mebusan Meclisi kapalı olduğu için antlaşma onaylanmamış ve hukuken yürürlüğe girmemiştir.", "I ve III.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 · kolay
S.append(q("bağlam", "kolay", "K3",
 "Sevr Antlaşması'nın imzalanması Anadolu'da büyük tepkiyle karşılanmıştır.\n\n<b>Aşağıdakilerden hangisi Türk milletinin Sevr'e gösterdiği tepkilerden biri değildir?</b>",
 ["Antlaşmanın uygulanması için İtilaf devletleriyle iş birliği yapılması", "Protesto mitingleri düzenlenmesi",
  "Millî Mücadele'ye katılımın artması", "TBMM'ye desteğin güçlenmesi"],
 ["Doğru tepki: Anadolu'da protesto mitingleri düzenlenmiştir.", "Doğru tepki: Millî Mücadele'ye katılım artmıştır.", "Doğru tepki: Halkın TBMM'ye desteği güçlenmiştir."],
 "Türk milleti Sevr'i kabul etmemiş, mitinglerle protesto etmiş ve Millî Mücadele'ye daha güçlü destek vermiştir; antlaşmanın uygulanması için iş birliği yapılmamıştır.", "İş birliği yok.", cevap="A",
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Sevr Antlaşması'na göre Anadolu ve Trakya topraklarının paylaşımı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Türklere bırakılmayan toprakların toplam payı yüzde kaçtır?</b>",
 ["40", "50", "60", "70"],
 ["Okuma hatası: Türklere bırakılan pay alınmış.", "Hesap hatası: Toplama yanlış yapılmış.", "Hesap hatası: Bir dilim iki kez toplanmış."],
 "Sevr, Türklere Anadolu'nun ancak küçük bir bölümünü bırakmış; topraklarının büyük kısmını yabancı devletlerin ve azınlıkların yönetimine vermiştir.", "100 − 40 = 60.", cevap="C",
 g=("pasta", "Sevr'e göre paylaşım (temsilî)", TOPRAK), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Misakımillî kararları ile Sevr Antlaşması'nın bazı konulardaki hükümleri karşılaştırılmıştır.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Sevr, Misakımillî kararlarını aynen kabul etmiştir.", "Misakımillî kapitülasyonların genişletilmesini istemiştir.",
  "Sevr, Boğazları Türklerin tam denetimine bırakmıştır.", "Sevr, Misakımillî'nin bağımsızlık anlayışıyla çelişmektedir."],
 ["Tablo okuma hatası: İki belgenin hükümleri farklıdır.", "Tablo okuma hatası: Misakımillî kapitülasyonların kaldırılmasını istemiştir.", "Tablo okuma hatası: Sevr Boğazları uluslararası komisyona bırakmıştır."],
 "Misakımillî kapitülasyonların kaldırılmasını ve egemenliğin korunmasını isterken Sevr kapitülasyonları genişletmiş, Boğazları uluslararası komisyona bırakmıştır; iki belge birbiriyle çelişir.", "Sevr ↔ Misakımillî çelişir.", cevap="D",
 g=("gk", "tablo_svg", ["Konu", "Misakımillî", "Sevr"],
    [["Kapitülasyonlar", "Kaldırılacak", "Genişletilecek"], ["Boğazlar", "İstanbul'un güvenliği sağlanırsa ticarete açık", "Uluslararası komisyona"],
     ["Azınlık hakları", "Komşu ülkelerdeki Müslümanlara tanınan ölçüde", "Geniş haklar ve yabancı denetimi"]], [114, 137, 137]),
 beceri="karşılaştırma"))

# 6 K6 eşleştir 3+3 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda 1920'deki bazı taraflar, sağ sütununda bu tarafların Sevr Antlaşması karşısındaki tutumları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-c, 3-a", "1-a, 2-b, 3-c", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"],
 ["Karıştırılan tutum: Saltanat Şurası protesto etmemiş, onay vermiştir.", "Karıştırılan tutum: Saltanat Şurası antlaşmayı tanımamazlık etmemiş, onay vermiştir.", "Karıştırılan tutum: TBMM miting değil, tanımama kararıyla tepki göstermiştir."],
 "Saltanat Şurası Sevr'in imzalanmasına onay vermiş, TBMM antlaşmayı tanımamış, Türk halkı ise mitinglerle protesto etmiştir.", "1-b, 2-c, 3-a.", cevap="A",
 g=("ust", "V31", ["Saltanat Şurası", "TBMM", "Türk halkı",
                   "Mitinglerle protesto etti", "İmzalanmasına onay verdi", "Antlaşmayı tanımadı"], [], 30, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K7 sıralama · orta
S.append(q("öncüllü", "orta", "K7",
 "Aşağıda Sevr Antlaşması ile ilgili bazı gelişmeler karışık olarak verilmiştir:\n\nI. Gümrü Antlaşması'nın imzalanması\nII. Sevr Antlaşması'nın imzalanması\nIII. Saltanat Şurası'nın toplanması\nIV. Lozan Antlaşması'nın imzalanması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - II - I - IV", "II - III - I - IV", "III - I - II - IV", "III - II - IV - I"],
 ["Kronoloji: Saltanat Şurası (Temmuz 1920) Sevr'den (Ağustos 1920) önce toplanmıştır.", "Kronoloji: Gümrü (Aralık 1920) Sevr'den sonradır.", "Kronoloji: Lozan (1923) en sondadır."],
 "Saltanat Şurası Temmuz 1920'de toplanmış, Sevr 10 Ağustos 1920'de imzalanmış, Gümrü Antlaşması 3 Aralık 1920'de, Lozan Antlaşması ise 24 Temmuz 1923'te imzalanmıştır.", "III → II → I → IV.", cevap="A",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "Sevr Antlaşması'nın imzalanıp imzalanmamasını görüşmek için Temmuz 1920'de padişahın başkanlığında İstanbul'da toplanan kurula ---- denir. Bu kurul, bir üye dışında antlaşmanın imzalanmasına onay vermiştir.\n\n<b>Bu metindeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["Heyet-i Temsiliye", "Saltanat Şurası", "Mebusan Meclisi", "Divan-ı Harp"],
 ["Karıştırılan kurum: Heyet-i Temsiliye Millî Mücadele'yi yöneten kuruldur.", "Karıştırılan kurum: Mebusan Meclisi Mart 1920'de dağılmıştır.", "Karıştırılan kurum: Divan-ı Harp bir mahkemedir."],
 "Saltanat Şurası Temmuz 1920'de padişah Vahdettin'in başkanlığında toplanmış ve Topçu Rıza Paşa dışındaki üyeler Sevr'in imzalanmasına onay vermiştir.", "Saltanat Şurası.", cevap="B",
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y gazete · zor
S.append(q("görselli", "zor", "K9",
 "Görselde Ağustos 1920'de İstanbul'da yayımlanan bir gazete haberi temsilî olarak canlandırılmıştır.\n\n"
 "I. Haber, antlaşmanın Fransa'da imzalandığını göstermektedir.\nII. Haberdeki hükümler Türk egemenliğini sınırlayıcı niteliktedir.\n"
 "III. Haber, TBMM'nin antlaşmayı onayladığını göstermektedir.\nIV. Haber, antlaşmanın Mebusan Meclisi'nde onaylandığını göstermektedir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "D - D - Y - Y", "Y - D - Y - Y"],
 ["Okuma hatası: Haberde TBMM'nin onayından söz edilmez; TBMM Sevr'i tanımamıştır.", "Bilgi eksikliği: Boğazların komisyona verilmesi ve ordunun sınırlanması egemenliği kısıtlar.", "Okuma hatası: Sevr, Paris yakınlarında yani Fransa'da imzalanmıştır."],
 "Sevr, Paris yakınlarındaki Sevr kasabasında imzalanmıştır (D). Boğazların komisyona bırakılması ve ordunun sınırlandırılması egemenliği kısıtlar (D). TBMM antlaşmayı onaylamamış, tanımamıştır (Y). Haberde Mebusan Meclisi onayından söz edilmez; meclis kapalı olduğu için onay da yoktur (Y).", "D, D, Y, Y.", cevap="C",
 g=("ust", "V07", ["Sevr'de antlaşma imzalandı", "İstanbul, 11 Ağustos 1920 (temsilî)", "Dün Paris yakınlarındaki Sevr'de imzalanan antlaşmayla Boğazlar uluslararası bir komisyona bırakılmış, ordumuzun asker sayısı sınırlandırılmıştır."], [], 30),
 beceri="değerlendirme"))

# 10 K10 hata kart6 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Sevr Antlaşması ile ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "5", "6"],
 ["Doğru bilgi: Boğazlar uluslararası komisyona bırakılmıştır.", "Doğru bilgi: Kapitülasyonlar genişletilmiştir.", "Doğru bilgi: Doğu'da bir Ermeni devleti öngörülmüştür."],
 "Osmanlı Mebusan Meclisi Mart 1920'de dağılmış olduğundan Sevr mecliste onaylanmamıştır; bu nedenle 5 numaralı kart yanlıştır.", "5 yanlış.", cevap="C",
 g=("ust", "V30", ["Sevr 10 Ağustos 1920'de imzalandı.", "Sevr'e göre Boğazlar uluslararası komisyona bırakıldı.", "Sevr'e göre kapitülasyonlar genişletildi.",
                   "TBMM Sevr'i tanımadı.", "Sevr'i Osmanlı Mebusan Meclisi onayladı.", "Sevr'e göre Doğu'da Ermeni devleti kurulacaktı."], [], 26, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K11 hipotez-kanıt grafik · zor
S.append(q("grafikli", "zor", "K11",
 "Bir öğrenci şu hipotezi kurmuştur: “Sevr'in ağır hükümleri, halkın Millî Mücadele'ye desteğini artırmıştır.” Grafikte 1920 yılının bazı aylarında millî kuvvetlere katılan gönüllü sayısı temsilî olarak verilmiştir.\n\n<b>Aşağıdakilerden hangisi bu hipotezi en iyi destekleyen kanıttır?</b>",
 ["Saltanat Şurası'nın Temmuz 1920'de toplanması", "Grafikte gönüllü sayısının Ağustos'tan itibaren belirgin biçimde artması",
  "Sevr'in Paris yakınlarında imzalanması", "Misakımillî'nin Ocak 1920'de kabul edilmesi"],
 ["İlgisiz kanıt: Şuranın toplanması halkın desteğini göstermez.", "İlgisiz kanıt: İmza yeri halkın tepkisini göstermez.", "İlgisiz kanıt: Misakımillî Sevr'den öncedir."],
 "Sevr Ağustos 1920'de imzalanmıştır; grafikte bu aydan itibaren gönüllü sayısının hızla artması, antlaşmanın halkın desteğini artırdığı hipotezini destekler.", "Ağustos sonrası artış.", cevap="B",
 g=("bar", "Gönüllü sayısı (1920, temsilî)", GONULLU[0], GONULLU[1], "kişi"), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 Tip3d düzeltme · orta
S.append(q("bağlam + uzun şıklı", "orta", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “TBMM, Sevr Antlaşması'nı imzalayanları ve Saltanat Şurası'nda antlaşmaya onay verenleri kahraman ilan etmiştir.”\n\n<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“TBMM” yerine “İstanbul hükûmeti” yazılmalıdır.", "“Sevr Antlaşması'nı” yerine “Lozan Antlaşması'nı” yazılmalıdır.",
  "“Saltanat Şurası'nda” yerine “TBMM'de” yazılmalıdır.", "“kahraman” yerine “vatan haini” yazılmalıdır."],
 ["Yanlış düzeltme: Kararı TBMM almıştır; İstanbul hükûmeti imzalayanları cezalandırmamıştır.", "Yanlış düzeltme: Lozan'ı TBMM imzalamıştır.", "Yanlış düzeltme: Onay Saltanat Şurası'nda verilmiştir."],
 "TBMM, Sevr'i imzalayanları ve Saltanat Şurası'nda onay verenleri vatan haini ilan etmiştir; cümledeki tek yanlış “kahraman” sözcüğüdür.", "kahraman → vatan haini.", cevap="D",
 kok_tipi="düzeltme", beceri="hata düzeltme"))

# 13 K13 görüş · zor
S.append(q("görselli", "zor", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) Saltanat Şurası ve Sevr Antlaşması hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Ali", "Ali ve Defne", "Elif ve Defne"],
 ["Eksik değerlendirme: Defne'nin söylediği de doğrudur.", "Hatalı bilgi kabulü: Şurada yalnızca Topçu Rıza Paşa karşı çıkmıştır.", "Hatalı bilgi kabulü: Ali'nin söylediği yanlıştır."],
 "Saltanat Şurası'nın onayı İstanbul yönetiminin halkın isteğinden koptuğunu gösterir (Elif doğru). Şurada yalnızca Topçu Rıza Paşa karşı çıkmıştır (Ali yanlış). Sevr'in imzalanması İstanbul hükûmetine olan güveni azaltmıştır (Defne doğru).", "Elif ve Defne.", cevap="D",
 g=("ust", "V33", ["Şuranın kararı, İstanbul yönetiminin halktan koptuğunu gösterir.", "Şuradaki üyelerin hepsi imzaya karşı çıktı.", "Sevr'in imzalanması İstanbul hükûmetine güveni azalttı."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Haritada taralı alan, Sevr Antlaşması'na göre uluslararası bir komisyonun yönetimine bırakılan Boğazlar bölgesini göstermektedir (1 Çanakkale, 2 İstanbul, 3 Edirne).",
    [("Boğazlar bölgesinde yer alan ve Osmanlı Devleti'nin başkenti olan şehrin numarasını ve adını yazınız.", 5, "2 – İstanbul."),
     ("Sevr'in Boğazlarla ilgili hükmünün Türk egemenliği açısından ne anlama geldiğini açıklayınız.", 10, "Boğazların yönetimi Türklerden alınıp uluslararası bir komisyona verilmiş, başkentin bulunduğu bölge yabancı denetimine girmiştir; bu durum Türk egemenliğini ve güvenliğini ortadan kaldırıyordu.")],
    g=("ust", "V19", [], ["1", "2", "3"], 44)),
 oy("Görselde 1920'de Anadolu'da Sevr Antlaşması'na karşı yazılar yayımlayan gazeteler canlandırılmıştır.",
    [("Sevr Antlaşması'nın imzalandığı tarihi yazınız.", 5, "10 Ağustos 1920."),
     ("Anadolu basınının Sevr'e karşı yayınlarının halk üzerindeki etkisini açıklayınız.", 10, "Gazeteler antlaşmanın ağır hükümlerini halka duyurmuş, Sevr'in Türk milletinin varlığına yönelik bir tehdit olduğunu anlatarak halkı Millî Mücadele etrafında birleştirmiştir.")],
    g=("ust", "V23", ["Anadolu gazeteleri, 1920 (temsilî)"], [], 40)),
 oy("Şemada halkın Millî Mücadele'ye desteğinin artmasına yol açan nedenler verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir neden yazınız.", 5, "Protesto mitingleri / basının Sevr'e karşı yayınları / Anadolu Ajansı'nın haberleri."),
     ("Sevr'in imzalanmasının Millî Mücadele'yi güçlendirmesinin nedenini açıklayınız.", 10, "Sevr'in ağır hükümleri, İtilaf devletlerinin ve İstanbul hükûmetinin gerçek niyetini açıkça göstermiş; halk kurtuluşun ancak TBMM önderliğinde verilecek mücadeleyle mümkün olduğunu anlamıştır.")],
    g=("ust", "V35", ["Sevr'in ağır hükümleri", "İstanbul hükûmetinin antlaşmayı imzalaması", "TBMM'nin kararlı tutumu", "?", "Halkın Millî Mücadele'ye desteğinin artması"], [], 28)),
 oy("Sevr Antlaşması imzalanmış ancak hiçbir zaman uygulanamamıştır. Bu nedenle bazı tarihçiler Sevr'i “ölü doğmuş bir antlaşma” olarak nitelendirir.",
    [("Sevr'i hukuken geçersiz kılan eksikliği yazınız.", 5, "Osmanlı Mebusan Meclisi'nde onaylanmamış olması."),
     ("Sevr'in uygulanamamasında Millî Mücadele'nin rolünü açıklayınız.", 10, "TBMM önderliğinde kazanılan zaferlerle Doğu'da Gümrü, Batı'da İnönü ve Sakarya, ardından Büyük Taarruz ile Sevr'in hükümleri fiilen ortadan kalkmış; Lozan Antlaşması ile Sevr kesin olarak geçersiz hâle gelmiştir.")]),
]
if __name__ == "__main__": set_kaydet("8", 2, S, O, tohum=2)
