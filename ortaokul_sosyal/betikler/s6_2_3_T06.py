from s6_2_3_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V08", isaret=N(5), bant={0: ""}, isaret_ok=V08_OK)
S.append(Q("Görselde Türkiye'den yapılan bir televizyon yayınının numaralarla gösterilen Türk devletlerine ulaştığı gösterilmiştir.\n\nNumaralı ülkelerden hangisi başkentiyle doğru eşleştirilmiştir?",
           ["2 – Astana", "1 – Taşkent", "3 – Aşkabat", "5 – Bakü"], "A", "orta", "Tip2b", "görselli + eşleştirme", "harita", f"gorseller/{T}_01.svg", "a",
           "Kazakistan'ın başkenti Astana, Azerbaycan'ınki Bakü, Kırgızistan'ınki Bişkek, Özbekistan'ınki Taşkent, Türkmenistan'ınki Aşkabat'tır.", "Haritada 2 numara en kuzeydeki büyük ülke Kazakistan'dır; başkenti Astana'dır. 1 Azerbaycan, 3 Kırgızistan, 4 Özbekistan, 5 Türkmenistan'dır. Cevap A.",
           {"B": "1 numara Azerbaycan'dır; başkenti Bakü'dür.", "C": "3 numara Kırgızistan'dır; başkenti Bişkek'tir.", "D": "5 numara Türkmenistan'dır; başkenti Aşkabat'tır."}, cizim=cz("harita", "Yayın ve ülkeler (V08)")))

G[f"{T}_02"] = vv("V05")
S.append(Q("Görselde Türk devletlerini temsil eden renkli bayrakçıkların bulunduğu bir masada, ortak bir \"Türk Dünyası Masalları\" kitabının hazırlanması için toplantı yapılmaktadır. Toplantıya farklı Türk devletlerinden temsilciler katılmıştır.\n\nToplantıya farklı ülkelerden temsilci katılmasının en önemli nedeni aşağıdakilerden hangisidir?",
           ["Kitapta her ülkenin masallarına yer verilip kararların birlikte alınması", "Kitabın basım masraflarının yalnızca bir ülke tarafından karşılanacak olması", "Masalların yalnızca Türkiye'de okunmasının istenmesi", "Her ülkenin kendi masal kitabını ayrı ayrı basmak istemesi"], "A", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_02.svg", "a",
           "Ortak bir ürün hazırlanırken her ortağın görüşü ve katkısı alınır.", "Kitap ortak olduğu için her ülkenin masalları seçilmeli ve kararlar birlikte alınmalıdır; bu yüzden farklı ülkelerden temsilciler katılır. Cevap A.",
           {"B": "Masrafı tek ülke karşılasa bile bu, diğer ülkelerin temsilci göndermesini açıklamaz.", "C": "Ortak kitap bütün Türk dünyası için hazırlanır.", "D": "Ayrı kitaplar basmak ortak çalışma amacıyla çelişir."}, cizim=cz("sahne", "Toplantı (V05)")))

G[f"{T}_03"] = vv("V10", bant={0: "Türkiye", 1: "Azerbaycan"}, kutu=[(260, 260, 240, 120, "Karagöz", True, 40), (260, 430, 240, 120, "Nevruz", True, 40), (1100, 260, 240, 120, "Mugam", True, 40)])
S.append(Q("Görseldeki şemada sol daire yalnızca Türkiye'de, sağ daire yalnızca Azerbaycan'da görülen kültür unsurlarını; kesişim bölgesi ise iki ülkede ortak olan unsurları göstermektedir. Şemadaki unsurlardan biri yanlış bölgeye yazılmıştır.\n\nYanlış yazılan unsur ve yazılması gereken bölge aşağıdakilerden hangisinde birlikte verilmiştir?",
           ["Nevruz – kesişim bölgesi", "Karagöz – kesişim bölgesi", "Mugam – Türkiye bölgesi", "Çay – Azerbaycan bölgesi"], "A", "orta", "Tip3d", "görselli + düzeltme", "şema", f"gorseller/{T}_03.svg", "c",
           "Nevruz Türk dünyasının ortak bayramıdır.", "Nevruz hem Türkiye'de hem Azerbaycan'da kutlanır; ortak unsurdur ve kesişim bölgesine yazılmalıdır. Cevap A.",
           {"B": "Karagöz Türkiye'ye özgü bir gölge oyunudur; yeri doğrudur.", "C": "Mugam Azerbaycan'a özgü bir müzik türüdür; yeri doğrudur.", "D": "Çay iki ülkede de ortaktır; kesişimde olması doğrudur."}, cizim=cz("Venn şeması", "Türkiye–Azerbaycan (V10)")))

G[f"{T}_04"] = v11_adlar(["Ayşe", "Kerem"])
S.append(Q("Görselde okul bahçesinde kurulan Türk Dünyası Festivali'nde bir otağ ve bir kilim tezgâhı yer almaktadır. Ayşe ve Kerem festivali gezmektedir.\n\nGörseldeki bu unsurlara bakarak aşağıdakilerden hangisi çıkarılabilir?",
           ["Festivalde Türk dünyasının ortak yaşam ve el sanatı unsurları tanıtılmaktadır.", "Festivalde yalnızca Türkiye'ye özgü kültür unsurları tanıtılmaktadır.", "Festivalde Türk dünyasının ortak müzik aletleri tanıtılmaktadır.", "Festivalde öğrencilere çadır kurup kamp yapmak öğretilmektedir."], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_04.svg", "a",
           "Otağ ve kilim, Türk dünyasında ortak kültür unsurlarıdır.", "Otağ Türk dünyasının ortak yaşam kültürünü, kilim tezgâhı ortak el sanatlarını gösterir. Cevap A.",
           {"B": "Otağ ve kilim Türk dünyasının birçok ülkesinde ortaktır; yalnızca Türkiye'ye özgü değildir.", "C": "Görselde müzik aleti yoktur.", "D": "Otağ kamp çadırı olarak değil, kültür unsuru olarak sergilenmektedir."}, cizim=cz("sahne", "Okul festivali (V11)")))

G[f"{T}_05"] = vv("V12", bant={0: "K", 1: "L", 2: "M", 3: "N"})
S.append(Q("Şemada bir kültürel iş birliğinin aşamaları K, L, M ve N kutularıyla sırasıyla gösterilmiştir. Türk devletleri ortak bir çocuk dergisi çıkarmak istemektedir. Bu çalışmanın aşamaları karışık olarak verilmiştir:\n\nI. Dergi basılır.\nII. Ortak dergi fikri ortaya atılır.\nIII. Dergi okullara dağıtılıp radyoda tanıtılır.\nIV. Ülkelerden editörlerle ortak kurul oluşturulur.\n\nBu aşamalar K'den N'ye doğru hangi sırayla yazılmalıdır?",
           ["II, IV, I, III", "II, I, IV, III", "IV, II, I, III", "II, IV, III, I"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_05.svg", "b",
           "Bir iş birliği fikir, ortak kurul, ortak ürün ve paylaşım aşamalarıyla ilerler.", "Önce fikir ortaya atılır (II), sonra kurul oluşturulur (IV), dergi basılır (I) ve dağıtılıp tanıtılır (III). Cevap A.",
           {"B": "Dergi kurul oluşmadan basılamaz.", "C": "Kurul ancak fikir ortaya çıktıktan sonra oluşur.", "D": "Dergi basılmadan dağıtılamaz."}, cizim=cz("akış şeması", "Aşamalar K–N (V12)")))

G[f"{T}_06"] = tablo_svg(["Çalışma", "Alanı"], [["TRT Avaz", "X"], ["Büyük Öğrenci Projesi", "Y"], ["TÜRKSOY", "Z"]], genis=[560, 300], ust="İş birlikleri ve alanları")
S.append(Q("Tabloda Türkiye'nin Türk dünyasıyla yaptığı bazı iş birlikleri verilmiş, alanları X, Y ve Z ile gösterilmiştir.\n\nX, Y ve Z yerine yazılacak alanlar hangi seçenekte doğru verilmiştir?\n\n(Seçenekler X / Y / Z sırasıyla verilmiştir.)",
           ["Yayın / Eğitim / Kültür ve sanat", "Eğitim / Yayın / Kültür ve sanat", "Kültür ve sanat / Eğitim / Yayın", "Yayın / Kültür ve sanat / Eğitim"], "A", "orta", "Tip4b", "tablolu + sütunlu", "tablo", f"gorseller/{T}_06.svg", "a",
           "TRT Avaz yayın, Büyük Öğrenci Projesi eğitim, TÜRKSOY kültür ve sanat alanında çalışır.", "TRT Avaz bir televizyon kanalıdır (yayın); Büyük Öğrenci Projesi öğrencilere burs verir (eğitim); TÜRKSOY kültür ve sanat teşkilatıdır. Cevap A.",
           {"B": "X ile Y yer değiştirmiştir.", "C": "X ile Z yer değiştirmiştir.", "D": "Y ile Z yer değiştirmiştir."}, cizim=cz("tablo", "Alanlar", "kod (svg)")))

S.append(Q("Büyük Öğrenci Projesi ile ilgili şu ifadeler verilmiştir:\n\nI. 1992 yılında başlamıştır.\nII. Türk devletlerinden gelen gençlere Türkiye'de okuma olanağı sağlamıştır.\nIII. Yalnızca Türkiye'deki öğrencileri yurt dışına gönderir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Büyük Öğrenci Projesi 1992'de Türk devletlerinden öğrencileri Türkiye'de okutmak için başlatılmıştır.", "Proje 1992'de başlamıştır (I) ve Türk devletlerinden gelen gençlere Türkiye'de okuma olanağı sağlar (II). III yanlıştır; proje öğrencileri Türkiye'ye getirir. Cevap C.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "III yanlıştır."}))

S.append(Q("Türkiye ile Türk devletleri arasındaki eğitim alanındaki iş birlikleri çeşitli sonuçlar doğurmaktadır.\n\nAşağıdakilerden hangisi bu iş birliklerinin sonuçlarından biri DEĞİLDİR?",
           ["Türk devletleri arasındaki sınırların kaldırılması", "Gençlerin birbirinin kültürünü tanıması", "Ülkeler arasında dostlukların güçlenmesi", "Farklı ülkelerden öğrencilerin birlikte okuması"], "A", "kolay", "Tip3a", "olumsuz + sonuç", "metin", None, "b",
           "Eğitim iş birlikleri tanışmayı ve dostluğu artırır; ülkelerin sınırlarını değiştirmez.", "Eğitim iş birlikleri sınırları kaldırmaz; sınırlar devletlerin egemenlik konusudur. Cevap A.",
           {"B": "Birlikte okuyan gençler birbirinin kültürünü tanır.", "C": "Ortak eğitim dostlukları güçlendirir.", "D": "Öğrenci değişimi birlikte okumayı sağlar."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Pano için Türk devletlerinin futbol takımlarının fotoğraflarını asalım.", dict(kiz=True, giysi=PAL[0], sac=1)), ("Burak", "Türk devletlerinden birer masal seçip ortak bir masal panosu hazırlayalım.", dict(kiz=False, giysi=PAL[2], sac=0)), ("İpek", "Yalnızca Türkiye'nin masallarını panoya asalım.", dict(kiz=True, giysi=PAL[3], sac=2))])
S.append(Q("Bir sınıfa, \"Türk dünyasının ortak kültürünü tanıtan ve Türk devletlerinin hepsini kapsayan bir pano hazırlayınız.\" ödevi verilmiştir. Görselde üç öğrencinin önerileri yer almaktadır.\n\nÖdevin iki ölçütü vardır: (1) ortak kültürü tanıtmak, (2) bütün Türk devletlerini kapsamak. Hangi öğrencinin ya da öğrencilerin önerisi iki ölçütü de karşılar?",
           ["Burak", "Ece", "İpek", "Ece ve İpek"], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Ölçütler: ortak kültürü tanıtmak ve bütün Türk devletlerini kapsamak.", "Burak'ın önerisi masallarla kültürü tanıtır ve her Türk devletinden masal içerir; iki ölçütü de karşılar. Ece'nin önerisi kültürle ilgili değildir, İpek'inki yalnızca Türkiye'yi kapsar. Cevap A.",
           {"B": "Futbol takımları ortak kültürü tanıtmaz.", "C": "Yalnızca Türkiye'nin masalları bütün Türk devletlerini kapsamaz.", "D": "İkisi de ölçütlerden en az birini karşılamaz."}, cizim=cz("konuşma balonları", "Pano önerileri", "kod (svg)")))

S.append(Q("TÜRKSOY, Türk dünyasındaki sanatçıları ortak konserlerde, sergilerde ve festivallerde bir araya getirmektedir.\n\nTÜRKSOY hiç kurulmamış olsaydı aşağıdakilerden hangisi beklenirdi?",
           ["Türk dünyasından sanatçıların bir araya geldiği ortak etkinliklerin azalması", "Türk devletleri arasındaki bütün iş birliklerinin sona ermesi", "Türk dünyası sanatçılarının ortak konserlerinin artması", "Türk dünyasında ortak geleneklerin hemen unutulması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "TÜRKSOY ortak kültür ve sanat etkinliklerini düzenler.", "TÜRKSOY sanatçıları ortak etkinliklerde buluşturmaktadır; kurulmasaydı bu ortak etkinlikler azalırdı. Cevap A.",
           {"B": "Eğitim ve yayın gibi başka iş birlikleri sürebilirdi.", "C": "Konserleri düzenleyen kuruluş olmasaydı konserler artmaz, azalırdı.", "D": "Gelenekler halk arasında yaşar; bir kuruluş olmadan hemen unutulmaz."}))

S.append(Q("Dede Korkut mirası 2018 yılında Azerbaycan, Kazakistan ve Türkiye'nin ortak başvurusuyla UNESCO'nun İnsanlığın Somut Olmayan Kültürel Mirası Temsilî Listesi'ne alınmıştır.\n\nBu bilgiye dayanarak yapılabilecek nesnel ve doğru yorum aşağıdakilerden hangisidir?",
           ["Azerbaycan, Kazakistan ve Türkiye ortak kültür miraslarını korumak için birlikte çalışarak bu mirası dünyaya tanıtmıştır.", "Dede Korkut hikâyeleri yalnızca Türkiye'ye aittir, bu yüzden diğer ülkelerin başvuruya katılması bence gereksizdir.", "UNESCO listesine alınan bu hikâyeler dünyanın en güzel hikâyeleridir ve başka hiçbir eser onlarla yarışamaz.", "Başvuruyu yalnızca Kazakistan yapmıştır; Azerbaycan ve Türkiye bu çalışmada hiçbir rol üstlenmemiştir."], "A", "zor", "Tip3f", "uzun şıklı + yeniden ifade", "metin", None, "c",
           "Nesnel ifade kişisel beğeni içermez ve bilgiyle tutarlıdır.", "Başvuru üç ülkenin ortak çalışmasıdır; doğru seçenek bilgiyi nesnel ve doğru aktarır. Çeldiricilerin ikisi kişisel yargı (\"bence\", \"en güzel\") içerir, biri bilgiyle çelişir. Cevap A.",
           {"B": "Hikâyeler Türk dünyasının ortak mirasıdır ve ifade kişisel yargı içerir.", "C": "\"En güzel\" ifadesi öznel bir yargıdır.", "D": "Başvuru üç ülkenin ortak başvurusudur."}))

S.append(Q("Türk devletlerinin kültür alanında yaptığı ortak çalışmalarla, birbirlerinin gelenek, sanat ve yaşam biçimlerini tanıması ve benimsemesi bir kavramla açıklanır.\n\nBu kavram aşağıdakilerden hangisidir?",
           ["Kültürel etkileşim", "Göç", "Ticaret", "Nüfus artışı"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Toplumların birbirinin kültüründen etkilenmesine kültürel etkileşim denir.", "Ortak çalışmalarla toplumların birbirinin kültürünü tanıması ve benimsemesi kültürel etkileşimdir. Cevap A.",
           {"B": "Göç insanların yer değiştirmesidir.", "C": "Ticaret mal ve hizmet alışverişidir.", "D": "Nüfus artışı insan sayısının artmasıdır."}))

G[f"{T}_13"] = sutun_grafik("Türk Dünyası Haftası'nda okunan masal sayısı", ["6-A", "6-B", "6-C", "6-D"], [12, 18, 9, 15], eksen="Masal sayısı", ymax=20, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir okulun 6. sınıf şubelerinde Türk Dünyası Haftası boyunca okunan Türk dünyası masallarının sayısı verilmiştir.\n\nEn çok masal okuyan şube ile en az masal okuyan şube arasındaki fark kaçtır?",
           ["9", "3", "6", "18"], "A", "orta", "Tip5d", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "En büyük ve en küçük değer bulunup çıkarılır.", "En çok 6-B (18), en az 6-C (9) okumuştur. 18 − 9 = 9. Cevap A.",
           {"B": "6-B ile 6-D arasındaki farktır.", "C": "6-B ile 6-A arasındaki farktır.", "D": "Bu, en çok okuyan şubenin değeridir."}, cizim=cz("sütun grafik", "Masal sayıları", "kod (svg)")))

G[f"{T}_14"] = kavram("TRT Avaz", [("Kuruluş", "2009"), ("Alan", "Yayın"), ("Hedef", "Türk dünyası"), ("Yayın türü", "Gazete")])
S.append(Q("Görseldeki kavram haritasında TRT Avaz ile ilgili bilgiler verilmiştir.\n\nKavram haritasının hangi dalında yanlış bilgi vardır?",
           ["Yayın türü", "Kuruluş", "Alan", "Hedef"], "A", "orta", "Tip3h", "görselli + hata bulma", "şema", f"gorseller/{T}_14.svg", "a",
           "TRT Avaz Türk dünyasına yönelik yayın yapan bir televizyon kanalıdır.", "TRT Avaz bir televizyon kanalıdır; gazete değildir. Cevap A.",
           {"B": "TRT Avaz 2009'da kurulmuştur.", "C": "TRT Avaz yayın alanındadır.", "D": "TRT Avaz Türk dünyasına yönelik yayın yapar."}, cizim=cz("kavram haritası", "TRT Avaz", "kod (svg)")))

anahtar_s(S, 2306, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
