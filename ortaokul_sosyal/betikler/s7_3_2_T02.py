from s7_3_2_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = v04(acik=("Matbaa", "Nizam-ı Cedit", "Tanzimat Fermanı", "Telgraf", "Kanun-ı Esasi"))
S.append(Q("Zaman şeridinde Osmanlı Devleti'nde yapılan bazı yenilikler yıllarıyla birlikte gösterilmiştir.\n\nZaman şeridine dayanarak aşağıdakilerden hangisi söylenebilir?",
           ["Osmanlı Devleti, Kanun-ı Esasi'yi ilan etmeden önce haberleşme alanında da yenilik yapmıştır.", "Matbaa, Nizam-ı Cedit ordusundan sonra kurulmuştur.", "Tanzimat Fermanı, telgrafın kullanılmaya başlanmasından sonra ilan edilmiştir.", "Şeritteki yeniliklerin hepsi 19. yüzyılda yapılmıştır."], "A", "orta", "Tip3b", "görselli + çıkarım", "zaman şeridi", f"gorseller/{T}_01.svg", "b",
           "Zaman şeridi olayların sırasını ve aralarındaki süreyi gösterir.", "Telgraf 1855'te, Kanun-ı Esasi 1876'da yer almaktadır. Yani Kanun-ı Esasi'den önce haberleşme alanında telgraf yeniliği yapılmıştır. Cevap A.",
           {"B": "Matbaa 1727'de, Nizam-ı Cedit 1793'te yer alır; matbaa önce gelir.", "C": "Tanzimat Fermanı 1839'da, telgraf 1855'te yer alır; ferman önce gelir.", "D": "1727 ve 1793, 18. yüzyıla aittir."}, cizim=cz("zaman şeridi", "Yenilikler (V04)")))

G[f"{T}_02"] = v06(("Kanun önünde eşitlik ilan edildi", "Halkın temsilcileri meclise girdi", "?"))
S.append(Q("Şemada soldaki görseller Avrupa'daki üç gelişmeyi temsil etmektedir: Coğrafi Keşifler (harita), Sanayi İnkılabı (fabrika) ve yeni fikir akımları (kitap). Ortadaki bina, Osmanlı Devleti'nin bu gelişmeler karşısında yönetim alanında yaptığı yenilikleri temsil etmektedir. Sağdaki kutulara bu yeniliklerin sonuçları yazılmış, üçüncü kutu boş bırakılmıştır.\n\nÜçüncü kutuya aşağıdakilerden hangisi yazılabilir?",
           ["Padişahın yetkileri ilk kez bir anayasayla sınırlandı", "Avrupalılar Hindistan'a yeni bir deniz yolu buldu", "Avrupa'da buhar gücüyle çalışan fabrikalar kuruldu", "Avrupa'da yeni fikirler kitaplarla yayıldı"], "A", "orta", "Tip5c", "görselli + neden-sonuç", "şema", f"gorseller/{T}_02.svg", "ç",
           "Bir şemada nedenler, yenilik ve sonuçlar ayrı yerlerde gösterilir.", "Sağdaki kutular Osmanlı yönetim yeniliklerinin sonuçlarıdır. Kanun-ı Esasi ile padişahın yetkileri ilk kez bir anayasayla sınırlanmıştır; bu bir sonuçtur. Cevap A.",
           {"B": "Bu, Coğrafi Keşiflerle ilgili bir gelişmedir; şemanın sol tarafındaki nedenlerden biridir.", "C": "Bu, Sanayi İnkılabı'dır; sol taraftaki nedenlerden biridir.", "D": "Bu, yeni fikir akımlarıyla ilgilidir; sol taraftaki nedenlerden biridir."}, cizim=cz("şema", "Neden-yenilik-sonuç (V06)")))

G[f"{T}_03"] = v07()
S.append(Q("Haritada Osmanlı Devleti döneminde yapılan iki demiryolu hattı temsilî olarak gösterilmiştir. 1 numaralı nokta İstanbul, 3 numaralı nokta Şam, 4 numaralı nokta Medine'dir.\n\nAşağıdaki sorulardan hangisinin cevabı bu haritadan bulunabilir?",
           ["Hicaz Demiryolu hangi iki şehir arasında uzanmaktadır?", "Hicaz Demiryolu'nun yapımında kaç işçi çalışmıştır?", "Trenle Şam'dan Medine'ye yolculuk kaç gün sürmüştür?", "Hicaz Demiryolu'nun yapımına kimler para yardımı yapmıştır?"], "A", "kolay", "Tip3h", "görselli + soru sorma", "harita", f"gorseller/{T}_03.svg", "b",
           "Bir kaynaktan, yalnızca o kaynağın gösterdiği bilgilerle cevaplanabilen sorulara cevap bulunur.", "Haritada mor hat 3 numaralı nokta (Şam) ile 4 numaralı nokta (Medine) arasında uzanmaktadır. Bu soru haritadan cevaplanabilir. Cevap A.",
           {"B": "Haritada işçi sayısı yoktur.", "C": "Haritada yolculuk süresi yoktur.", "D": "Haritada yardım yapanlarla ilgili bilgi yoktur."}, cizim=cz("harita", "Demiryolları (V07)")))

G[f"{T}_04"] = v10(hucre={(0, 0): "Bilgiyi hızlı çoğaltmak", (0, 1): "Kültür ve eğitim", (0, 2): "Kitap sayısı arttı",
                          (1, 0): "Savaşlarda alınan yenilgiler", (1, 1): "Ordu", (1, 2): "Yeni düzen ordusu kuruldu",
                          (2, 0): "Yönetime katılma isteği", (2, 1): "Yönetim", (2, 2): "Meclis açıldı",
                          (3, 0): "Uzak yerlere hızlı ulaşmak", (3, 1): "?", (3, 2): "Yolculuk süresi kısaldı"})
S.append(Q("Tabloda Osmanlı Devleti'nde yapılan bazı yenilikler simgelerle gösterilmiş, her yeniliğin nedeni, etkilediği alan ve sonucu yazılmıştır. Bir hücre boş bırakılmış ve \"?\" ile gösterilmiştir.\n\n\"?\" yerine aşağıdakilerden hangisi yazılmalıdır?",
           ["Ulaşım", "Eğitim", "Hukuk", "Sanat"], "A", "kolay", "Tip2b", "görselli + tamamlama", "tablo", f"gorseller/{T}_04.svg", "b",
           "Her yenilik belirli bir alanı doğrudan etkiler.", "Son satırdaki simge lokomotiftir. Nedeni uzak yerlere hızlı ulaşmak, sonucu yolculuk süresinin kısalmasıdır. Etkilediği alan ulaşımdır. Cevap A.",
           {"B": "Eğitimle ilgili satır baskı makinesidir.", "C": "Lokomotif hukukla ilgili bir yenilik değildir.", "D": "Lokomotif sanatla ilgili bir yenilik değildir."}, cizim=cz("tablo", "Yenilik tablosu (V10)")))

G[f"{T}_05"] = tablo_svg(["Yenilik", "", "Alan"], [["I. Nizam-ı Cedit", "", "a. Haberleşme"], ["II. Tanzimat Fermanı", "", "b. Eğitim"], ["III. Telgraf", "", "c. Ordu"], ["IV. Darülfünun (yükseköğretim kurumu)", "", "ç. Hukuk ve yönetim"]], genis=[470, 20, 330], ust="Eşleştirme")
S.append(Q("Tablonun sol sütununda Osmanlı Devleti'nde yapılan bazı yenilikler, sağ sütununda ise bu yeniliklerin etkilediği alanlar verilmiştir.\n\nYenilikler ve alanlar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?",
           ["I-c, II-ç, III-a, IV-b", "I-a, II-b, III-c, IV-ç", "I-c, II-b, III-a, IV-ç", "I-ç, II-c, III-b, IV-a"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Yenilikler etkiledikleri alanlara göre gruplandırılabilir.", "Nizam-ı Cedit yeni bir ordudur (c). Tanzimat Fermanı hukuk ve yönetimle ilgilidir (ç). Telgraf haberleşme aracıdır (a). Darülfünun bir eğitim kurumudur (b). Cevap A.",
           {"B": "Nizam-ı Cedit haberleşmeyle ilgili değildir.", "C": "Tanzimat Fermanı eğitimle, Darülfünun hukukla eşleşmez.", "D": "Telgraf eğitimle, Darülfünun haberleşmeyle ilgili değildir."}, cizim=cz("tablo", "Eşleştirme", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Coğrafi Keşiflerden önce", ["Baharat ve ipek Osmanlı topraklarından geçerek Avrupa'ya ulaşır.", "Osmanlı Devleti bu yollardan geçen mallardan gümrük vergisi alır."]),
                           ("Coğrafi Keşiflerden sonra", ["Avrupalı tüccarlar Afrika'yı dolaşarak Hindistan'a gider.", "Akdeniz limanlarına gelen mal miktarı azalır."]))
S.append(Q("Görselde Coğrafi Keşiflerden önceki ve sonraki ticaret durumu karşılaştırılmıştır.\n\nBu karşılaştırmaya göre Coğrafi Keşiflerin Osmanlı Devleti'ne etkisi aşağıdakilerden hangisidir?",
           ["Ticaret yollarından elde edilen gümrük gelirleri azalmıştır.", "Osmanlı Devleti'nin gümrük gelirleri artmıştır.", "Akdeniz limanları daha önemli hâle gelmiştir.", "Avrupalı tüccarlar Hindistan'a hiç gidememiştir."], "A", "orta", "Tip3g", "görselli + karşılaştırma", "karşılaştırma", f"gorseller/{T}_06.svg", "c",
           "Ticaret yollarının yön değiştirmesi, yol üzerindeki devletlerin gelirlerini azaltır.", "Önceden mallar Osmanlı topraklarından geçiyor ve gümrük vergisi alınıyordu. Sonra tüccarlar Afrika'yı dolaşmaya başladı, Akdeniz'e gelen mal azaldı. Bu durum gümrük gelirlerini azaltmıştır. Cevap A.",
           {"B": "Osmanlı topraklarından geçen mal azalınca gelir de azalır.", "C": "Akdeniz limanlarına gelen mal azalmıştır.", "D": "Tüccarlar Afrika'yı dolaşarak Hindistan'a gitmiştir."}, cizim=cz("karşılaştırma", "Keşiflerden önce ve sonra", "kod (svg)")))

S.append(Q("Lale Devri (1718-1730) ile ilgili şu bilgiler verilmiştir:\n\nI. İstanbul'da ilk Türk matbaası kurulmuştur.\nII. Lale yetiştirmek ve bahçe düzenlemek yaygınlaşmıştır.\nIII. Yeniçeri Ocağı kaldırılmıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["I ve II", "Yalnız I", "Yalnız III", "I, II ve III"], "A", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "Lale Devri'nde Avrupa ile ilişkiler gelişmiş, kültürel yenilikler yapılmıştır.", "İlk Türk matbaası 1727'de, yani Lale Devri'nde kurulmuştur (I). Bu dönemde lale yetiştirmek ve bahçe düzenlemek yaygınlaşmıştır (II). Yeniçeri Ocağı ise 1826'da II. Mahmut döneminde kaldırılmıştır (III yanlış). Cevap A.",
           {"B": "II de doğrudur.", "C": "III yanlıştır; Yeniçeri Ocağı 1826'da kaldırılmıştır.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi Sanayi İnkılabı'nın sonuçlarından biri değildir?",
           ["Üretimin tamamen elle yapılmaya başlanması", "Avrupalı devletlerin hammadde ve pazar arayışına girmesi", "Fabrikalarda çok sayıda ürünün kısa sürede üretilmesi", "Fabrikaların bulunduğu şehirlerin nüfusunun artması"], "A", "kolay", "Tip3a", "olumsuz + sonuç", "metin", None, "ç",
           "Sanayi İnkılabı ile makineli üretim yaygınlaşmıştır.", "Sanayi İnkılabı ile el emeğinin yerini makineler almıştır. Üretimin tamamen elle yapılması bunun tersidir. Cevap A.",
           {"B": "Fabrikalar hammadde ve ürünlerini satacak pazar aramıştır.", "C": "Makinelerle seri üretim yapılmıştır.", "D": "İş bulmak için şehirlere göç artmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ela", "Telgraf, haberlerin uzak yerlere çok daha hızlı ulaşmasını sağladı.", dict(kiz=True, giysi=PAL[3], sac=2)),
                         ("Baran", "Telgraf, mektupları gemilerle taşıyan bir ulaşım aracıydı.", dict(kiz=False, giysi=PAL[1], sac=0))])
S.append(Q("Görselde iki öğrencinin telgrafla ilgili söyledikleri verilmiştir.\n\nÖğrencilerin söyledikleri değerlendirildiğinde aşağıdakilerden hangisi doğrudur?",
           ["Yalnız Ela'nın söylediği doğrudur.", "Yalnız Baran'ın söylediği doğrudur.", "İkisinin söylediği de doğrudur.", "İkisinin söylediği de yanlıştır."], "A", "orta", "Tip3k", "görselli + doğruluk değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Bilgilerin doğruluğu, yeniliğin ne işe yaradığı bilinerek değerlendirilir.", "Telgraf haberleri tellerle, hızla ulaştırmıştır; Ela doğrudur. Telgraf bir ulaşım aracı değil, haberleşme aracıdır; mektup ya da gemi taşımaz. Baran yanlıştır. Cevap A.",
           {"B": "Telgraf bir ulaşım aracı değildir.", "C": "Baran'ın söylediği yanlıştır.", "D": "Ela'nın söylediği doğrudur."}, cizim=cz("konuşma balonu", "Ela ve Baran", "kod (svg)")))

S.append(Q("19. yüzyılın sonlarından itibaren Osmanlı Devleti'nde demiryolları yapılmıştır. Trenler, tarım ürünlerini limanlara ve askerleri uzak bölgelere at arabalarına göre çok daha kısa sürede taşımıştır.\n\nOsmanlı Devleti demiryolları yapmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Askerlerin ve malların uzak bölgelere ulaştırılması daha uzun sürerdi.", "Ürünler limanlara daha kısa sürede ulaşırdı.", "At arabalarına hiç ihtiyaç kalmazdı.", "Uzak bölgelerin korunması kolaylaşırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Ulaşım yenilikleri ekonomik ve askerî hayatı etkilemiştir.", "Demiryolu olmasaydı mallar ve askerler yine at arabalarıyla, daha uzun sürede taşınırdı. Cevap A.",
           {"B": "Demiryolu olmasaydı taşıma yavaşlardı.", "C": "Demiryolu olmasaydı at arabalarına daha çok ihtiyaç olurdu.", "D": "Askerler geç ulaşınca korumak zorlaşır."}))

S.append(Q("\"1839'da ilan edilen Tanzimat Fermanı ile padişah kendi yetkilerinin bir kısmını sınırlandırdı. Fermanda herkesin can, mal ve namus güvenliğinin sağlanacağı, vergilerin herkesin gelirine göre alınacağı ve kimsenin yargılanmadan cezalandırılmayacağı belirtildi.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Tanzimat Fermanı ile kanunların herkese eşit uygulanması amaçlanmıştır.", "Tanzimat Fermanı'ndan sonra hiç kimse vergi ödememiştir.", "Tanzimat Fermanı'nı halkın seçtiği temsilciler hazırlamış olabilir; çünkü ferman halkın haklarını korumaktadır.", "Tanzimat Fermanı ile padişahın yetkileri artırılmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "ç",
           "Tanzimat Fermanı, hukukun üstünlüğü fikrinin Osmanlı'ya girişidir.", "Can ve mal güvenliği, gelire göre vergi ve yargılanmadan ceza verilmemesi herkes için geçerlidir. Bu, kanunların herkese eşit uygulanmasının amaçlandığını gösterir. Cevap A.",
           {"B": "Metinde vergilerin gelire göre alınacağı yazmaktadır; kaldırıldığı yazmaz.", "C": "Metinde fermanı kimin hazırladığına dair bilgi yoktur; ferman padişahın buyruğudur. Bu ihtimal metne dayanmaz.", "D": "Metinde padişahın yetkilerini sınırlandırdığı yazmaktadır."}))

S.append(Q("Bir devletin başka bir ülkede kendisini sürekli olarak temsil etmesi ve o ülkeyle ilişkilerini yürütmesi için açtığı kuruma ne ad verilir?",
           ["Daimî elçilik", "Lonca", "Tersane", "Medrese"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Avrupa'yı yakından tanımak, Osmanlı yeniliklerinin amaçlarından biridir.", "Bir devleti başka bir ülkede sürekli temsil eden kurum daimî elçiliktir. Cevap A.",
           {"B": "Lonca, esnaf ve zanaatkâr örgütüdür.", "C": "Tersane, gemi yapılan yerdir.", "D": "Medrese, eski bir eğitim kurumudur."}))

G[f"{T}_13"] = sutun_grafik("Bir okul müzesindeki 19. yüzyıl eserleri", ["Telgraf makinesi", "Gazete", "Ders kitabı", "Harita"], [6, 18, 10, 8], eksen="Eser sayısı", ymax=20, adim=4, deger_yaz=True)
S.append(Q("Grafikte bir okul müzesinde sergilenen 19. yüzyıla ait eserlerin sayısı gösterilmiştir. Telgraf makinesi ve gazete haberleşmeyle, ders kitabı ve harita eğitimle ilgili eserlerdir.\n\nHaberleşmeyle ilgili eserlerin sayısı, eğitimle ilgili eserlerin sayısından kaç fazladır?",
           ["6", "24", "18", "2"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Grafikteki veriler gruplandırılıp karşılaştırılabilir.", "Haberleşme: 6 + 18 = 24. Eğitim: 10 + 8 = 18. 24 − 18 = 6. Cevap A.",
           {"B": "Haberleşmeyle ilgili eserlerin toplamıdır.", "C": "Eğitimle ilgili eserlerin toplamıdır.", "D": "Ders kitabı ile harita arasındaki farktır."}, cizim=cz("sütun grafik", "Okul müzesi", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Orduya yeni bilgilere sahip subaylar gerekir"), ("2", "?"), ("3", "Öğrenciler yeni okullarda eğitim alır"), ("4", "Yetişen subaylar orduda görev alır")], yon='yatay')
S.append(Q("Görseldeki akışta, Osmanlı Devleti'nde askerî alandaki yeniliklerin eğitimi nasıl etkilediği adım adım gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Mühendishane gibi askerî okullar açılır", "Bütün medreseler kapatılır", "Subaylar orduda görev almaya başlar", "Ordu yeni okullara ihtiyaç duymaz"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Askerî yenilikler, eğitimde yeni okulların açılmasına yol açmıştır.", "Yeni bilgilere sahip subay ihtiyacı doğunca mühendishane gibi askerî okullar açılır; öğrenciler bu okullarda eğitim alır. Cevap A.",
           {"B": "Medreseler bu dönemde kapatılmamış, yeni okullar onların yanında açılmıştır.", "C": "Subayların görev alması son adımdır.", "D": "Akış, yeni okullara ihtiyaç duyulduğunu göstermektedir."}, cizim=cz("akış", "Askerî okullar", "kod (svg)")))

anahtar_s(S, 3752, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
