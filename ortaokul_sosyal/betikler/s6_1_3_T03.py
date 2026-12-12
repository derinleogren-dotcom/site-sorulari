from s6_1_3_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V01", isaret=N4, bant={0: "Lale Sokak"})
S.append(Q("Görselde bir sokakta fark edilen dört sorun numaralarla gösterilmiştir. Mahalle sakinleri bu sorunlar için muhtarlığa birer öneri sunmuştur.\n\nAşağıdaki önerilerden hangisi 4 numaralı soruna yöneliktir?",
           ["Sahipsiz hayvanlar için mama ve su noktaları kurulması", "Sokağa daha büyük çöp konteynerleri konması", "Yaya geçidine park etmeyi önleyen dubalar konması", "Apartmanlarda gece sessizlik saatleri belirlenmesi"], "A", "kolay", "Tip2a", "görselli + sorun-çözüm", "resim", f"gorseller/{T}_01.svg", "c",
           "Çözüm önerisi, fark edilen soruna yönelik olmalıdır.", "4 numarada sokakta yalnız ve aç bir kedi görülmektedir. Mama ve su noktaları bu soruna yöneliktir. Cevap A.",
           {"B": "1 numaralı çöp sorununa yöneliktir.", "C": "2 numaralı yaya geçidi sorununa yöneliktir.", "D": "3 numaralı gürültü sorununa yöneliktir."}, cizim=cz("sahne", "Sokakta dört sorun (V01)")))

G[f"{T}_02"] = vv("V05", bant={0: "Çöp kutusu az", 1: "Geç toplanıyor", 2: "Bilinç eksik", 3: "?", 4: "Çöp sorunu"})
S.append(Q("Görseldeki balık kılçığı şemasında okul çevresindeki çöp sorununun nedenleri yazılmaktadır. Kutulardan biri boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılabilir?",
           ["Kantin ambalajlarının bahçeye atılması", "Okul bahçesine çöp kutusu konmalıdır.", "Okul çevresi temiz ve düzenlidir.", "Çevre kirliliği hastalıklara yol açar."], "A", "orta", "Tip3e", "görselli + neden", "şema", f"gorseller/{T}_02.svg", "a",
           "Bir sorunun nedeni, sonucu ve çözümü birbirinden ayırt edilmelidir.", "Şemaya sorunun nedenleri yazılır. Kantin ambalajlarının bahçeye atılması çöp sorununun nedenlerindendir. Cevap A.",
           {"B": "Bu bir çözüm önerisidir.", "C": "Bu, sorunun olmadığını söyler.", "D": "Bu, kirliliğin bir sonucudur."}, cizim=cz("balık kılçığı", "Çöp sorununun nedenleri (V05)")))

G[f"{T}_03"] = vv("V08", bant={0: "Dilek-Öneri Kutusu", 1: ["1. Kütüphane", "teneffüste açılsın."], 2: ["2. Kantinde", "meyve olsun."], 3: ["3. Kütüphane", "öğlen açılsın."], 4: ["4. Bahçeye", "çeşme yapılsın."]})
S.append(Q("Görselde bir okulun dilek-öneri kutusundan çıkan dört öneri kartı gösterilmiştir. Öğrenci meclisi benzer önerileri birleştirerek okul yönetimine tek bir öneri olarak sunmak istemektedir.\n\nBirleştirilmesi gereken iki öneri hangileridir?",
           ["1 ve 3", "1 ve 2", "2 ve 4", "3 ve 4"], "A", "kolay", "Tip3h", "görselli + düzenleme", "belge", f"gorseller/{T}_03.svg", "ç",
           "Benzer öneriler birleştirilerek daha düzenli ve güçlü bir öneri hazırlanabilir.", "1. ve 3. kart kütüphanenin daha uzun süre açık olmasını istemektedir; bu iki öneri birleştirilebilir. Cevap A.",
           {"B": "Kütüphane ile kantin farklı konulardır.", "C": "Kantin ile çeşme farklı konulardır.", "D": "Kütüphane ile çeşme farklı konulardır."}, cizim=cz("belge", "Dilek-öneri kartları (V08)")))

G[f"{T}_04"] = vv("V09", isaret=N4, bant={0: "", 1: "", 2: "", 3: ""})
S.append(Q("Bir gazetede şu haber yer almıştır:\n\n\"Şehrimizde kişi başına düşen park ve yeşil alan miktarı çok düşük kaldı. Uzmanlar bu durumun hava kalitesini de olumsuz etkilediğini belirtiyor.\"\n\nGörseldeki çözüm önerilerinden hangisi bu haberdeki soruna en doğrudan yöneliktir?",
           ["4", "1", "2", "3"], "A", "kolay", "Tip4c", "görselli + uygunluk", "resim", f"gorseller/{T}_04.svg", "c",
           "Çözüm önerisi sorunun kendisine yönelik olmalıdır.", "Haberdeki sorun yeşil alanların azlığıdır. 4 numaralı görselde fidan dikilmektedir; ağaçlandırma bu soruna en doğrudan çözümdür. Cevap A.",
           {"B": "Geri dönüşüm atık sorununa yöneliktir.", "C": "Bisiklet ulaşım ve trafik sorununa yöneliktir.", "D": "Toplu taşıma trafik sorununa yöneliktir."}, cizim=cz("2×2", "Dört çözüm (V09)")))

G[f"{T}_05"] = vv("V12", bant={0: "Arda", 1: "Can", 2: "Öğretmen", 3: "Ece", 4: "Selin", 5: ["Telefon okulda", "tamamen yasak olsun."], 6: ["Telefon yalnızca", "derste kapalı olsun."]})
S.append(Q("Görselde bir sınıfta \"Okulda cep telefonu kullanımı\" konusunda öğretmen yönetiminde yapılan müzakere gösterilmiştir. Balonlarda iki grubun görüşü yazılıdır.\n\nİki grubun görüşleri dikkate alınarak hazırlanan uzlaşı önerisi aşağıdakilerden hangisidir?",
           ["Telefonlar ders saatlerinde kapalı tutulsun, teneffüste yalnızca acil durumlarda kullanılsın.", "Telefonlar okulda her zaman ve her yerde serbestçe kullanılsın.", "Telefonlar okula hiçbir şekilde getirilmesin ve bu konu bir daha konuşulmasın.", "Telefon kullanımına yalnızca soldaki grubun istediği gibi karar verilsin."], "A", "orta", "Tip3d", "görselli + uzlaşma", "resim", f"gorseller/{T}_05.svg", "ç",
           "Uzlaşı önerisi, farklı görüşlerin haklı yanlarını birleştirir.", "Soldaki grup tam yasak, sağdaki grup derste kapalı tutmayı istemektedir. Derste kapalı tutup teneffüste yalnızca acil durumda kullanmak iki görüşü de dikkate alır. Cevap A.",
           {"B": "İki grubun görüşüne de aykırıdır.", "C": "Yalnızca birinci grubun görüşüdür; tartışmayı da kapatır.", "D": "İkinci grubun görüşünü yok sayar."}, cizim=cz("sahne", "Sınıf müzakeresi (V12)")))

G[f"{T}_06"] = tablo_svg(["Okula geliş şekli", "Öğrenci sayısı"], [["Yürüyerek", "120"], ["Okul servisiyle", "80"], ["Ailesinin otomobiliyle", "150"], ["Bisikletle", "30"]], genis=[550, 450], ust="Okulumuzda ulaşım anketi")
S.append(Q("Okul önünde sabahları trafik sıkışıklığı yaşanmaktadır. Sorunun nedenini araştıran öğrenciler görseldeki anketi yapmıştır.\n\nÖğrenciler bu tablodan aşağıdaki sonuçlardan hangisine ulaşabilir?",
           ["Öğrencilerin en çok otomobille getirilmesi, okul önünde araç yoğunluğunun nedenlerindendir.", "Okula bisikletle gelen öğrenci sayısı, servisle gelenlerden fazladır.", "Okula yürüyerek gelenler, trafik sıkışıklığının en önemli nedenidir.", "Okul servisi kullanan öğrenci sayısı, toplam öğrencilerin yarısından fazladır."], "A", "orta", "Tip5b", "tablolu + neden", "tablo", f"gorseller/{T}_06.svg", "b",
           "Bir sorunun nedenleri veriye dayanarak araştırılabilir.", "En büyük grup 150 öğrenciyle otomobille gelenlerdir. Çok sayıda otomobilin aynı saatte okul önüne gelmesi sıkışıklığın nedenlerindendir. Cevap A.",
           {"B": "Bisikletle 30, servisle 80 öğrenci gelir.", "C": "Yürüyenler araç trafiği oluşturmaz.", "D": "Toplam 380 öğrencinin 80'i servisle gelir."}, cizim=cz("tablo", "Ulaşım anketi", "kod (svg)")))

S.append(Q("Bir sınıfta müzakere yapılırken uyulması gereken bazı kurallar şunlardır:\n\nI. Söz alarak konuşmak\nII. Farklı görüşlere saygı göstermek\nIII. Görüşünü gerekçe ve kanıtlarla desteklemek\n\nBu kurallardan hangileri müzakereye uygundur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "kolay", "Tip1", "öncüllü + kural", "metin", None, "ç",
           "Müzakere; saygı, söz hakkı ve gerekçeli konuşmayla yürür.", "Söz alarak konuşmak, farklı görüşlere saygı ve gerekçeli konuşmak müzakerenin temel kurallarıdır. Cevap D.",
           {"A": "II ve III de müzakere kuralıdır.", "B": "III de müzakere kuralıdır.", "C": "I de müzakere kuralıdır."}))

S.append(Q("Okul meclisinde bir öğrenci okul bahçesine gölgelik yapılmasını önermiştir.\n\nBu öğrencinin önerisini savunurken kullandığı aşağıdaki gerekçelerden hangisi uygun DEĞİLDİR?",
           ["Herkes böyle düşünüyor, öyleyse bu öneri doğrudur.", "Haziranda teneffüslerde güneş altında kalan öğrenciler başının ağrıdığını söylüyor.", "Okul hemşiresinin kaydına göre geçen ay 12 öğrenci güneş çarpması nedeniyle revire gitti.", "Bahçede şu anda gölgede durulabilecek hiçbir yer bulunmuyor."], "A", "orta", "Tip3a", "olumsuz + gerekçe", "metin", None, "d",
           "Bir öneri kanıta ve somut duruma dayalı gerekçelerle savunulur.", "\"Herkes böyle düşünüyor\" demek kanıt sunmaz; kişiyi düşünmeden kabul etmeye zorlar. Diğerleri somut durum ve verilere dayanır. Cevap A.",
           {"B": "Öğrencilerin yaşadığı somut bir durumdur.", "C": "Kayda dayalı bir kanıttır.", "D": "Gözlenebilen bir durumdur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = sutun_grafik("Bisikletle işe giden kişi sayısı", ["2021", "2022", "2023", "2024"], [200, 450, 700, 900], eksen="Kişi sayısı", ymax=1000, adim=200, deger_yaz=True)
S.append(Q("Bir ilçede 2022 yılında ana caddeye bisiklet yolu yapılmıştır. Grafikte yıllara göre bu ilçede bisikletle işe giden kişi sayısı verilmiştir.\n\nBu grafik aşağıdaki önerilerden hangisini savunurken kanıt olarak kullanılabilir?",
           ["Bisiklet yolunun ilçenin diğer caddelerine de yapılması", "Ana caddedeki bisiklet yolunun kaldırılması", "Bisiklet yolu yerine yeni bir otopark yapılması", "İlçede bisiklet kullanımının yasaklanması"], "A", "orta", "Tip5a", "grafikli + savunma", "grafik", f"gorseller/{T}_09.svg", "d",
           "Çözüm önerileri veriyle desteklenerek savunulur.", "Bisiklet yolu yapıldıktan sonra bisikletle işe gidenler her yıl artmış, 200'den 900'e çıkmıştır. Bu veri, bisiklet yollarının artırılması önerisini destekler. Cevap A.",
           {"B": "Veri bisiklet yolunun işe yaradığını gösterir.", "C": "Grafik otoparkla ilgili bilgi vermez.", "D": "Veri bisiklet kullanımının arttığını gösterir."}, cizim=cz("sütun grafiği", "200-450-700-900", "kod (svg)")))

S.append(Q("Toplumsal sorunlara çözüm bulmanın ilk adımı, sorunu fark etmektir.\n\nBir mahallede yaşayanlar mahallelerindeki sorunları fark etmeseydi aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Sorunların büyüyerek daha çok insanı etkilemesi", "Sorunların kendiliğinden ortadan kalkması", "Çözüm önerilerinin sayısının artması", "Mahallede iş birliğinin güçlenmesi"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Fark edilmeyen sorunlara çözüm üretilemez.", "Sorun fark edilmezse çözüm için hiçbir şey yapılmaz; sorun büyüyerek daha çok insanı etkileyebilir. Cevap A.",
           {"B": "Toplumsal sorunlar kendiliğinden kaybolmaz.", "C": "Fark edilmeyen soruna öneri üretilmez.", "D": "Sorun fark edilmezse iş birliği için bir neden olmaz."}))

S.append(Q("Bir sokakta her cumartesi semt pazarı kurulmaktadır. Sokakta oturanlar, pazar kurulan gün araçlarını çıkaramadıklarını ve pazardan sonra sokağın çok kirli kaldığını söyleyerek pazarın kaldırılmasını istemiştir. Pazarcılar ise pazar kaldırılırsa geçimlerinin zorlaşacağını belirtmiştir. Belediye, pazarın sokağın hemen yanındaki boş alana taşınmasını ve pazardan sonra temizlik ekibinin artırılmasını önermiştir.\n\nBelediyenin önerisiyle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Hem sokakta oturanların hem de pazarcıların kaygılarını dikkate alan bir öneridir.", "Yalnızca sokakta oturanların isteğini karşılayan ve pazarcıları yok sayan bir öneridir.", "Yalnızca pazarcıların isteğini karşılayan ve sokaktaki kirliliği göz ardı eden bir öneridir.", "Pazarcıların geçim kaygısını dikkate alan ama sokaktaki kirlilik sorununa çözüm getirmeyen bir öneridir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "ç",
           "İyi bir çözüm önerisi farklı tarafların kaygılarını birlikte dikkate alır.", "Pazarın yan alana taşınması sokakta oturanların araç sorununu, temizlik ekibinin artırılması kirlilik sorununu çözer; pazar sürdüğü için pazarcıların geçimi de korunur. Cevap A.",
           {"B": "Pazar kaldırılmamış, taşınmıştır.", "C": "Temizlik ekibinin artırılması kirliliğe yöneliktir.", "D": "Temizlik ekibinin artırılması kirlilik sorununa yöneliktir."}))

S.append(Q("Bir sorun üzerinde anlaşamayan tarafların, isteklerinin bir kısmından vazgeçerek herkesin kabul edebileceği ortak bir noktada buluşmasına ne ad verilir?",
           ["Uzlaşma", "Şikâyet", "Önyargı", "Oylama"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "ç",
           "Uzlaşma, tarafların ortak bir noktada buluşmasıdır.", "Tarafların karşılıklı olarak bazı isteklerinden vazgeçip ortak noktada buluşması uzlaşmadır. Cevap A.",
           {"B": "Şikâyet, bir sorundan duyulan rahatsızlığı bildirmektir.", "C": "Önyargı, bilmeden önceden yargıya varmaktır.", "D": "Oylamada çoğunluğun isteği kabul edilir; taraflar vazgeçmek zorunda değildir."}))

G[f"{T}_13"] = balonlar([("Ali", "Mahallemizdeki parkta salıncakların zinciri kopmuş, kaydırak da kırık. Küçük çocuklar yaralanabilir.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Ali'nin mahallesindeki parkla ilgili fark ettiği sorun verilmiştir.\n\nBu sorunun çözümü için başvurulacak en uygun kurum aşağıdakilerden hangisidir?",
           ["Belediye", "Hastane", "Nüfus müdürlüğü", "Okul kantini"], "A", "kolay", "Tip4b", "görselli + kurum", "konuşma", f"gorseller/{T}_13.svg", "c",
           "Toplumsal sorunların çözümünde ilgili kurumlara başvurulur.", "Parkların yapımı ve bakımı belediyenin görevidir. Kırık oyun araçları için belediyeye başvurulur. Cevap A.",
           {"B": "Hastane sağlık hizmeti verir.", "C": "Nüfus müdürlüğü kimlik ve kayıt işleriyle ilgilenir.", "D": "Kantin okulda yiyecek satılan yerdir."}, cizim=cz("konuşma balonu", "Ali", "kod (svg)")))

G[f"{T}_14"] = kartlar([("1", "Öneriler oylandı.", {}), ("2", "Bahçedeki çöp sorunu fark edildi.", {}), ("3", "Geri dönüşüm kutuları yerleştirildi.", {}), ("4", "Sorunun nedenleri tartışıldı.", {}), ("5", "Çözüm önerileri hazırlandı.", {})], sutun=3, numara=False, baslik="Karışık adımlar")
S.append(Q("Görselde bir sınıfın okul bahçesindeki çöp sorununu çözerken yaptığı çalışmalar karışık olarak verilmiştir.\n\nBu çalışmaların doğru sıralanışı aşağıdakilerden hangisidir?",
           ["2 - 4 - 5 - 1 - 3", "2 - 5 - 4 - 3 - 1", "4 - 2 - 1 - 5 - 3", "2 - 4 - 1 - 5 - 3"], "A", "orta", "Tip3i", "görselli + sıralama", "kart", f"gorseller/{T}_14.svg", "ç",
           "Sorun çözme süreci fark etme, tartışma, çözüm üretme, karar verme ve uygulama adımlarıyla ilerler.", "Önce sorun fark edilir (2), nedenleri tartışılır (4), öneriler hazırlanır (5), oylanır (1) ve seçilen çözüm uygulanır (3). Cevap A.",
           {"B": "Nedenler tartışılmadan öneri hazırlanmaz; uygulama oylamadan sonra gelir.", "C": "Sorun fark edilmeden nedenleri tartışılamaz.", "D": "Öneriler hazırlanmadan oylanamaz."}, cizim=cz("kartlar", "Beş karışık adım", "kod (svg)")))

anahtar(S, "DBCABDDACBADCA")
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
