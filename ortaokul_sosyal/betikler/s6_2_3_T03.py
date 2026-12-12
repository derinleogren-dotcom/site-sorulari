from s6_2_3_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V06", bant=V06B)
S.append(Q("Bir okulda düzenlenen Türk Dünyası Haftası'nda öğrencilerin katıldığı etkinlikler resimli grafikte gösterilmiştir.\n\nEn çok öğrencinin katıldığı etkinlik ile en az öğrencinin katıldığı etkinlik arasındaki fark kaçtır?",
           ["15", "10", "5", "40"], "A", "orta", "Tip5d", "grafikli + karşılaştırma", "grafik", f"gorseller/{T}_01.svg", "a",
           "Resimli grafikte simge sayısı anahtardaki değerle çarpılır.", "En çok katılım kitap okumadadır (4 simge = 40), en az otağ sergisindedir (2,5 simge = 25). 40 − 25 = 15. Cevap A.",
           {"B": "Kitap okuma ile halk müziği arasındaki farktır.", "C": "Kitap okuma ile yemek ve çay arasındaki farktır.", "D": "Bu, kitap okumaya katılan öğrenci sayısıdır."}, cizim=cz("resimli grafik", "Türk Dünyası Haftası (V06)")))

G[f"{T}_02"] = v09_adlar(["Zeynep", "Can"])
S.append(Q("Görselde Zeynep ve Can kütüphanede ödev hazırlamaktadır. Ödevlerinde Türk dünyasına ait destanlardan birini tanıtacaklardır.\n\nZeynep ve Can ödevlerinde aşağıdaki destanlardan hangisini tanıtabilir?",
           ["Manas Destanı", "İlyada Destanı", "Ramayana Destanı", "Gılgamış Destanı"], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "a",
           "Manas Destanı Kırgız Türklerinin destanıdır ve Türk dünyasının ortak mirasındandır.", "Manas Destanı Türk dünyasına ait bir destandır. Cevap A.",
           {"B": "İlyada eski Yunan destanıdır.", "C": "Ramayana Hint destanıdır.", "D": "Gılgamış Mezopotamya destanıdır."}, cizim=cz("sahne", "Kütüphane (V09)")))

G[f"{T}_03"] = vv("V10", bant={0: "Türkiye", 1: "Azerbaycan"})
S.append(Q("Görseldeki şemada Türkiye'yi ve Azerbaycan'ı gösteren iki daire kesişmektedir. Kesişim bölgesinde iki ülkede ortak olan kültür unsurları (davul-zurna, halı, çay) gösterilmiştir.\n\nKesişim bölgesine aşağıdakilerden hangisi de eklenebilir?",
           ["Nevruz kutlamaları", "Başkentin Ankara olması", "Para biriminin manat olması", "Başkentin Bakü olması"], "A", "orta", "Tip3g", "görselli + sınıflama", "şema", f"gorseller/{T}_03.svg", "b",
           "Ortak bölgeye yalnızca iki ülkede de bulunan unsurlar yazılır.", "Nevruz hem Türkiye'de hem Azerbaycan'da kutlanır; ortak bölgeye yazılabilir. Cevap A.",
           {"B": "Ankara yalnızca Türkiye'nin başkentidir.", "C": "Manat yalnızca Azerbaycan'ın para birimidir.", "D": "Bakü yalnızca Azerbaycan'ın başkentidir."}, cizim=cz("Venn şeması", "Türkiye-Azerbaycan (V10)")))

G[f"{T}_04"] = v11_adlar(["Defne", "Emre"])
S.append(Q("Görselde okul bahçesinde düzenlenen Türk Dünyası Festivali için bir otağ kurulmuş ve kilim tezgâhı yerleştirilmiştir. Defne ve Emre festivali gezmektedir.\n\nBu festivalin amacını en doğru açıklayan ifade aşağıdakilerden hangisidir?",
           ["Öğrencilerin Türk dünyasının ortak kültür unsurlarını tanımasını sağlamak", "Kilim satışı yaparak okula gelir sağlamak", "Öğrencilere yalnızca Türkiye'ye özgü gelenekleri tanıtmak", "Öğrencilere çadır kurmayı ve kamp yapmayı öğretmek"], "A", "kolay", "Tip4d", "görselli + değerlendirme", "resim", f"gorseller/{T}_04.svg", "b",
           "Kültürel etkinlikler ortak kültürün tanınmasını sağlar.", "Otağ ve kilim tezgâhı Türk dünyasının ortak kültür unsurlarıdır. Festival bunları öğrencilere tanıtmak için düzenlenmiştir. Cevap A.",
           {"B": "Görselde satış yapıldığına dair bir öge yoktur.", "C": "Festival Türk dünyası festivalidir; otağ ve kilim Türk dünyasında ortaktır.", "D": "Otağ kamp çadırı değil, kültür unsuru olarak sergilenmektedir."}, cizim=cz("sahne", "Okul festivali (V11)")))

G[f"{T}_05"] = tablo_svg(["İş birliği", "Başlangıç yılı", "Alanı"], [["Büyük Öğrenci Projesi", "1992", "Eğitim"], ["TÜRKSOY", "1993", "Kültür ve sanat"], ["TRT Avaz", "2009", "Yayın"]], genis=[420, 260, 320], ust="Kültürel iş birlikleri")
S.append(Q("Tabloda Türkiye'nin Türk dünyasıyla yaptığı bazı kültürel iş birlikleri, başlangıç yılları ve alanları verilmiştir.\n\nTabloya göre aşağıdakilerden hangisi söylenebilir?",
           ["Tablodaki iş birliklerinin en eskisi eğitim alanındadır.", "TRT Avaz, TÜRKSOY'dan önce kurulmuştur.", "Tablodaki iş birliklerinin hepsi aynı yıl başlamıştır.", "Tabloda yayın alanında bir iş birliği yoktur."], "A", "orta", "Tip5c", "tablolu + çıkarım", "tablo", f"gorseller/{T}_05.svg", "a",
           "Tablo okunurken satır ve sütunlardaki bilgiler karşılaştırılır.", "En eski iş birliği 1992'de başlayan Büyük Öğrenci Projesi'dir ve eğitim alanındadır. Cevap A.",
           {"B": "TRT Avaz 2009'da, TÜRKSOY 1993'te kurulmuştur.", "C": "Başlangıç yılları farklıdır.", "D": "TRT Avaz yayın alanındadır."}, cizim=cz("tablo", "İş birlikleri", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Türkiye", ["Nevruz kutlanır.", "Halı ve kilim dokunur.", "Konuklara çay ikram edilir."]), ("Kazakistan", ["Nevruz kutlanır.", "Halı dokunur, keçe yapılır.", "Konuklara çay ikram edilir."]))
S.append(Q("Görselde Türkiye ve Kazakistan'daki bazı gelenekler karşılaştırılmıştır.\n\nBu karşılaştırmadan çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["İki ülkenin bazı gelenekleri ortaktır.", "İki ülkenin hiçbir ortak geleneği yoktur.", "Kazakistan'da Nevruz kutlanmaz.", "İki ülkenin bütün gelenekleri tamamen aynıdır."], "A", "orta", "Tip3d", "görselli + karşılaştırma", "tablo", f"gorseller/{T}_06.svg", "c",
           "Sonuç çıkarılırken verilen bilgilerin ötesine geçilmemelidir.", "Nevruz, dokumacılık ve çay ikramı iki ülkede de vardır; bazı gelenekler ortaktır. Yalnızca üç gelenek karşılaştırıldığı için bütün geleneklerin aynı olduğu söylenemez. Cevap A.",
           {"B": "Tabloda ortak gelenekler vardır.", "C": "Tabloya göre Kazakistan'da da Nevruz kutlanır.", "D": "Yalnızca üç gelenek karşılaştırılmıştır; bunda da küçük farklar vardır."}, cizim=cz("iki sütun", "Türkiye-Kazakistan", "kod (svg)")))

S.append(Q("TÜRKSOY ile ilgili şu ifadeler verilmiştir:\n\nI. Türk dünyasının kültür ve sanatını tanıtmak için çalışır.\nII. Her yıl bir şehri Türk Dünyası Kültür Başkenti seçer.\nIII. Üye ülkelerin ordularını yönetir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "TÜRKSOY kültür ve sanat alanında çalışan uluslararası bir teşkilattır.", "TÜRKSOY kültür ve sanatı tanıtır (I) ve Türk Dünyası Kültür Başkenti seçer (II). Ordularla ilgili bir görevi yoktur (III). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Türkiye, Türk dünyasıyla eğitim, kültür ve yayın gibi farklı alanlarda iş birliği yapmaktadır.\n\nAşağıdakilerden hangisi eğitim alanındaki iş birliklerinden biri DEĞİLDİR?",
           ["Ortak bir televizyon kanalında haber yayımlanması", "Türk devletlerinden burslu öğrenci kabul edilmesi", "Öğretmen değişim programları düzenlenmesi", "Ortak ders kitabı çalışmaları yapılması"], "A", "orta", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Eğitim iş birlikleri öğrenci, öğretmen ve ders kitabı gibi alanlarda yapılır.", "Televizyonda haber yayımlamak yayın alanında bir iş birliğidir; eğitim alanında değildir. Cevap A.",
           {"B": "Burslu öğrenci kabulü eğitim iş birliğidir.", "C": "Öğretmen değişimi eğitim iş birliğidir.", "D": "Ortak ders kitabı eğitim iş birliğidir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Emre", "Kültür başkentinde yalnızca konser düzenlenir.", dict(giysi=PAL[0], sac=1)),
                         ("Defne", "Kültür başkentinde Türk dünyasından sanatçıların katıldığı çeşitli kültür ve sanat etkinlikleri yapılır.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Bir gazetede şu bilgi yer almıştır: \"Türk Dünyası Kültür Başkenti seçilen şehirde yıl boyunca konserler, sergiler ve şiir dinletileri düzenlenir. Türk dünyasından sanatçılar bu etkinliklere katılır.\"\n\nGörselde Emre ve Defne bu bilgiyi kendi cümleleriyle aktarmıştır. Hangi öğrencinin ifadesi bilgiyi anlamını değiştirmeden aktarmaktadır?",
           ["Defne", "Emre", "İkisi de", "İkisi de aktaramamıştır"], "A", "orta", "Tip3k", "görselli + yeniden ifade", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Bir bilgi aktarılırken eksiltilmemeli, abartılmamalı ve anlamı değiştirilmemelidir.", "Gazetede konser, sergi ve şiir dinletisi gibi çeşitli etkinliklerden söz edilmiştir. Defne bunu doğru aktarmıştır. Emre'nin \"yalnızca konser\" demesi anlamı değiştirmiştir. Cevap A.",
           {"B": "Emre etkinlikleri yalnızca konserle sınırlamıştır.", "C": "Emre'nin ifadesi anlamı değiştirmiştir.", "D": "Defne bilgiyi doğru aktarmıştır."}, cizim=cz("konuşma balonu", "Aktarma", "kod (svg)")))

S.append(Q("TÜRKSOY, Türk dünyasındaki kültür ve sanat etkinliklerini bir araya getiren ortak bir teşkilattır.\n\nTÜRKSOY kurulmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Ortak kültür etkinliklerinin düzenlenmesinin zorlaşması", "Türk devletleri arasındaki bütün iş birliklerinin sona ermesi", "Türk dünyasından sanatçıların ortak konserlerinin artması", "Türk Dünyası Kültür Başkenti etkinliklerinin her yıl daha çok yapılması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Ortak teşkilatlar iş birliğini kolaylaştırır.", "TÜRKSOY ortak kültür etkinliklerini düzenler. Bu teşkilat olmasaydı bu etkinlikleri düzenlemek zorlaşırdı. Cevap A.",
           {"B": "Eğitim ve yayın gibi başka iş birlikleri sürebilirdi; bütün iş birlikleri sona ermezdi.", "C": "Ortak konserleri düzenleyen teşkilat olmasaydı konserler artmaz, azalırdı.", "D": "Kültür başkentini TÜRKSOY seçer; teşkilat olmasaydı bu etkinlikler artmazdı."}))

S.append(Q("Türkiye, Büyük Öğrenci Projesi ile Türk devletlerinden gelen gençlere Türkiye'de okuma olanağı sağlamıştır.\n\nBu projenin Türk dünyasıyla kültürel bağlara katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Öğrenciler Türkiye'nin kültürünü tanır, ülkelerine döndüklerinde de iki ülke arasındaki dostluğu ve kültürel bağları güçlendirir.", "Öğrenciler Türkiye'de meslek öğrenir ve bu sayede ülkelerine döndüklerinde yalnızca kendi ülkelerinin ekonomisine ve iş hayatına önemli katkı sağlar.", "Öğrenciler Türkiye'de okudukları için kendi ülkelerinin dilini ve geleneklerini zamanla unutarak Türkiye'nin kültürünü benimser.", "Projeyle Türkiye'deki üniversitelerin öğrenci sayısı artar ve böylece üniversitelerde yeni bölümler açılır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Eğitim iş birlikleri kültürel bağları uzun süreli olarak güçlendirir.", "Öğrenciler Türkiye'nin kültürünü tanır ve döndüklerinde ülkeler arasında köprü olur. Cevap A.",
           {"B": "Bu bir katkıdır ama ekonomiyle ilgilidir; kültürel bağlara katkıyı açıklamaz.", "C": "Kültürel etkileşim kişinin kendi kültürünü unutması anlamına gelmez.", "D": "Bu, üniversitelerle ilgili bir sonuçtur; kültürel bağları açıklamaz."}))

S.append(Q("Bir milletin geçmiş kuşaklardan devraldığı ve gelecek kuşaklara aktardığı dil, destan, gelenek ve el sanatları gibi değerlerin bütünü bir kavramla ifade edilir.\n\nBu kavram aşağıdakilerden hangisidir?",
           ["Kültürel miras", "Göç", "Teknoloji", "Ticaret"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Kültürel miras kuşaktan kuşağa aktarılan değerlerdir.", "Kuşaktan kuşağa aktarılan dil, destan, gelenek ve el sanatları kültürel mirası oluşturur. Cevap A.",
           {"B": "Göç yer değiştirmektir.", "C": "Teknoloji araç ve yöntemlerle ilgilidir.", "D": "Ticaret alışveriştir."}))

G[f"{T}_13"] = yatay_grafik("Bir televizyon kanalının haftalık yayınları", ["Müzik", "Haber", "Belgesel", "Çocuk", "Spor"], [30, 25, 20, 15, 10], eksen="Yayın süresi (saat)", xmax=35, adim=5)
S.append(Q("Grafikte Türk dünyasına yönelik yayın yapan bir televizyon kanalının bir haftalık yayın süreleri program türlerine göre verilmiştir.\n\nMüzik ve belgesel programlarının toplam süresi kaç saattir?",
           ["50", "45", "30", "55"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikte istenen değerler okunup toplanır.", "Müzik 30, belgesel 20 saattir. 30 + 20 = 50. Cevap A.",
           {"B": "Müzik ve çocuk programlarının toplamıdır.", "C": "Yalnızca müzik programlarının süresidir.", "D": "Müzik ve haber programlarının toplamıdır."}, cizim=cz("çubuk grafik", "Yayın süreleri", "kod (svg)")))

G[f"{T}_14"] = kavram("Ortak kültür unsurları", [("Bayram", "Nevruz"), ("El sanatı", "Halı ve kilim"), ("Edebî eser", "?"), ("Müzik aleti", "Davul ve zurna")])
S.append(Q("Görseldeki kavram haritasında Türk dünyasının ortak kültür unsurlarından örnekler verilmiştir. \"Edebî eser\" dalı boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Dede Korkut hikâyeleri", "Pinokyo masalı", "Robinson Crusoe", "Define Adası"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "a",
           "Dede Korkut hikâyeleri Türk dünyasının ortak edebî mirasıdır.", "Dede Korkut hikâyeleri Türk dünyasının ortak edebî eserlerindendir. Cevap A.",
           {"B": "Pinokyo İtalyan bir yazarın eseridir.", "C": "Robinson Crusoe İngiliz bir yazarın romanıdır.", "D": "Define Adası İskoç bir yazarın romanıdır."}, cizim=cz("kavram haritası", "Ortak kültür unsurları", "kod (svg)")))

anahtar_s(S, 2303, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
