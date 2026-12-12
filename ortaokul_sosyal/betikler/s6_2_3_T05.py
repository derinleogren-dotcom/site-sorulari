from s6_2_3_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V06", bant=V06B)
S.append(Q("Bir okulda düzenlenen Türk Dünyası Haftası'nda öğrencilerin katıldığı etkinlikler resimli grafikte gösterilmiştir.\n\nYemek ve çay etkinliğine katılan öğrenci sayısı, halk müziği etkinliğine katılanlardan kaç fazladır?",
           ["5", "10", "15", "35"], "A", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_01.svg", "a",
           "Resimli grafikte simge sayısı anahtardaki değerle çarpılır.", "Yemek ve çay 3,5 simge (35), halk müziği 3 simge (30) öğrencidir. 35 − 30 = 5. Cevap A.",
           {"B": "Yarım simge 10 öğrenci sayılmıştır.", "C": "Kitap okuma ile otağ sergisi arasındaki farktır.", "D": "Bu, yemek ve çay etkinliğine katılanların sayısıdır."}, cizim=cz("resimli grafik", "Türk Dünyası Haftası (V06)")))

G[f"{T}_02"] = vv("V02", isaret=N(5), bant={0: ""})
S.append(Q("Haritada Ankara'dan Türk devletlerinin başkentlerine uzanan uçuş çizgileri gösterilmiş, başkentler numaralandırılmıştır.\n\nKazakistan'dan Büyük Öğrenci Projesi ile Türkiye'ye gelen bir öğrenci, ülkesinin başkentinden uçağa binmiştir.\n\nBu öğrencinin yola çıktığı başkent haritada hangi numarayla gösterilmiştir?",
           ["2", "1", "3", "5"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_02.svg", "a",
           "Kazakistan'ın başkenti Astana'dır.", "2 numara Kazakistan'ın başkenti Astana'dır; haritadaki en kuzeydeki başkenttir. Cevap A.",
           {"B": "1 numara Azerbaycan'ın başkenti Bakü'dür.", "C": "3 numara Kırgızistan'ın başkenti Bişkek'tir.", "D": "5 numara Türkmenistan'ın başkenti Aşkabat'tır."}, cizim=cz("harita", "Uçuş yayları (V02)")))

G[f"{T}_03"] = vv("V07", bant=V07B)
S.append(Q("Görseldeki şeritte Türkiye'nin Türk dünyasıyla yaptığı kültürel iş birliklerinden örnekler gösterilmiştir. Şeridin son örneği, radyo ve televizyon gibi araçlarla yapılan ortak yayınlardır.\n\nAşağıdakilerden hangisi bu son örneğe uygun bir çalışmadır?",
           ["TRT Avaz'ın yayına başlaması", "TÜRKSOY'un kurulması", "Büyük Öğrenci Projesi'nin başlaması", "Ortak ders kitabı çalışmaları"], "A", "kolay", "Tip3e", "görselli + kavram", "şema", f"gorseller/{T}_03.svg", "a",
           "Ortak yayınlar televizyon ve radyo gibi araçlarla yapılır.", "TRT Avaz Türk dünyasına yönelik yayın yapan bir televizyon kanalıdır; ortak yayınlara örnektir. Cevap A.",
           {"B": "TÜRKSOY bir kültür teşkilatıdır.", "C": "Büyük Öğrenci Projesi eğitim alanındadır.", "D": "Ortak ders kitapları şeridin üçüncü örneğidir."}, cizim=cz("zaman şeridi", "İş birlikleri (V07)")))

G[f"{T}_04"] = v09_adlar(["Zeynep", "Can"])
S.append(Q("Görselde Zeynep ve Can kütüphanede ödev hazırlamaktadır. Bir kaynakta şu cümleyi bulmuşlardır: \"Türk dünyası için hazırlanan ortak tarih kitabı, Türk devletlerinden tarihçilerin birlikte çalışmasıyla oluşturulmuştur.\"\n\nCan bu cümleyi ödevine kendi sözleriyle yazacaktır. Aşağıdakilerden hangisi cümlenin anlamını değiştirmeden aktarmaktadır?",
           ["Ortak tarih kitabı, Türk devletlerinin tarihçileri tarafından birlikte hazırlanmıştır.", "Ortak tarih kitabını Türk devletlerinden tek bir tarihçi hazırlamıştır.", "Ortak tarih kitabı, Türkiye'deki tarihçilerin diğer ülkelerin kaynaklarını incelemesiyle yazılmıştır.", "Türk devletlerinin tarihçileri ortak bir tarih dergisi çıkarmak için birlikte çalışmıştır."], "A", "orta", "Tip3k", "görselli + yeniden ifade", "resim", f"gorseller/{T}_04.svg", "c",
           "Bir cümle kendi sözlerimizle yazılırken anlamı korunmalıdır.", "Kaynakta kitabın farklı Türk devletlerinden tarihçilerin birlikte çalışmasıyla hazırlandığı söylenmektedir. Doğru seçenek bu anlamı korur. Cevap A.",
           {"B": "Kaynakta birden çok tarihçinin birlikte çalıştığı yazar.", "C": "Kaynakta farklı ülkelerden tarihçilerin birlikte çalıştığı yazar; yalnızca Türkiye'dekilerden söz edilmez.", "D": "Kaynakta dergiden değil, kitaptan söz edilir."}, cizim=cz("sahne", "Kütüphane (V09)")))

G[f"{T}_05"] = tablo_svg(["No", "Kavram", "Selin'in açıklaması"], [["1", "Nevruz", "İlkbaharın gelişini kutlayan ortak bayram"], ["2", "Otağ", "Hükümdarların kullandığı büyük, süslü çadır"], ["3", "Manas", "Kazak Türklerinin destanı"], ["4", "Dede Korkut", "Türk dünyasının ortak edebî eseri"]], genis=[80, 260, 660], ust="Selin'in tablosu")
S.append(Q("Selin, Türk dünyasının ortak kültürüyle ilgili bazı kavramları açıklayan bir tablo hazırlamıştır.\n\nTablonun hangi satırında hata yapılmıştır?",
           ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Manas Destanı Kırgız Türklerinin destanıdır.", "Manas, Kırgız Türklerinin destanıdır; Kazak Türklerine ait değildir. Cevap A.",
           {"B": "Nevruz ilkbaharın gelişini kutlayan ortak bayramdır.", "C": "Otağ hükümdarların kullandığı büyük, süslü çadırdır.", "D": "Dede Korkut hikâyeleri ortak edebî eserdir."}, cizim=cz("tablo", "Kavramlar", "kod (svg)")))

G[f"{T}_06"] = kavram("İş birliği alanları", [("Eğitim", "Burslu öğrenciler"), ("Yayın", "Ortak TV kanalı"), ("Kültür ve sanat", "Ortak tiyatro"), ("Dil", "Gümrük anlaşması")])
S.append(Q("Görseldeki kavram haritasında Türkiye'nin Türk dünyasıyla kültürel iş birliği alanları ve örnekleri verilmiştir.\n\nKavram haritasının hangi dalında yanlış bir örnek verilmiştir?",
           ["Dil", "Eğitim", "Yayın", "Kültür ve sanat"], "A", "orta", "Tip3h", "görselli + hata bulma", "şema", f"gorseller/{T}_06.svg", "a",
           "Gümrük anlaşmaları ekonomik iş birliğidir.", "Gümrük anlaşması ekonomik bir iş birliğidir; dil alanına örnek değildir. Cevap A.",
           {"B": "Burslu öğrenciler eğitim alanına örnektir.", "C": "Ortak TV kanalı yayın alanına örnektir.", "D": "Ortak tiyatro kültür ve sanat alanına örnektir."}, cizim=cz("kavram haritası", "Hatalı dal", "kod (svg)")))

S.append(Q("Türk Dünyası Kültür Başkenti uygulamasıyla ilgili şu ifadeler verilmiştir:\n\nI. Kültür başkenti TÜRKSOY tarafından seçilir.\nII. Seçilen şehir o yıl kültür ve sanat etkinliklerine ev sahipliği yapar.\nIII. Seçilen şehir bulunduğu ülkenin yeni başkenti olur.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "II ve III", "I ve II"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Kültür başkenti bir kültürel unvandır.", "Kültür başkentini TÜRKSOY seçer (I); şehir o yıl etkinliklere ev sahipliği yapar (II). Ülkenin başkenti değişmez (III). Cevap D.",
           {"A": "II de doğrudur.", "B": "III yanlıştır.", "C": "III yanlıştır."}))

S.append(Q("Türkiye ile Türk devletleri arasındaki kültürel bağlar çeşitli çalışmalarla güçlenmektedir.\n\nAşağıdakilerden hangisi kültürel bağların güçlenmesine katkı sağlayan çalışmalardan biri DEĞİLDİR?",
           ["Türk devletleriyle iletişimin kesilmesi", "Ortak müzik festivalleri düzenlenmesi", "Ortak kitaplar yayımlanması", "Karşılıklı sanatçı ziyaretleri yapılması"], "A", "kolay", "Tip3a", "olumsuz + ilişki", "metin", None, "b",
           "İletişim ve ortak çalışmalar kültürel bağları güçlendirir.", "İletişimin kesilmesi bağları zayıflatır; katkı sağlamaz. Cevap A.",
           {"B": "Festivaller halkları bir araya getirir.", "C": "Ortak kitaplar ortak kültürü yaşatır.", "D": "Ziyaretler tanışmayı sağlar."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Defne", "TÜRKSOY'u tanıtan bir afiş hazırlayacağım. Afişe teşkilatın amacını anlatan kısa bir slogan yazacağım.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("TÜRKSOY'un amacı, Türk dünyasının ortak kültür ve sanatını korumak, tanıtmak ve gelecek kuşaklara aktarmaktır.\n\nGörselde Defne bu amacı bir afiş sloganına dönüştürmek istemektedir. Aşağıdaki sloganlardan hangisi amacın anlamını korumaktadır?",
           ["Ortak mirasımızı yaşatıyor, dünyaya tanıtıyor, çocuklarımıza bırakıyoruz!", "Her ülke yalnızca kendi kültürünü tanısın!", "Ortak sınırlarımızı birlikte çiziyoruz!", "Ortak kültürümüzü koruyoruz, onu kimseyle paylaşmıyoruz!"], "A", "orta", "Tip4d", "görselli + dönüştürme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Bir bilgi farklı bir biçime dönüştürülürken anlamı korunmalıdır.", "Yaşatmak korumayı, dünyaya tanıtmak tanıtmayı, çocuklara bırakmak gelecek kuşaklara aktarmayı anlatır; slogan amaçla aynı anlamı taşır. Cevap A.",
           {"B": "TÜRKSOY ortak kültürü tanıtır; yalnızca kendi kültürünü değil.", "C": "TÜRKSOY sınırlarla ilgili değildir.", "D": "Amaç kültürü tanıtmak ve aktarmaktır; paylaşmamak amaçla çelişir."}, cizim=cz("konuşma balonu", "Afiş sloganı", "kod (svg)")))

S.append(Q("Ankara'dan Türk devletlerinin başkentlerine doğrudan uçuşlar yapılmaktadır. Öğrenciler, sanatçılar ve bilim insanları bu uçuşlarla kolayca seyahat edebilmektedir.\n\nBu doğrudan uçuşlar olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Öğrenci ve sanatçı ziyaretlerinin zorlaşması", "Türk devletleriyle bütün kültürel iş birliklerinin sona ermesi", "Sanatçıların Türk devletlerine daha sık gitmesi", "Türkiye ile Türk devletleri arasındaki yolculukların kısalması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Ulaşım olanakları kültürel iş birliklerini kolaylaştırır.", "Doğrudan uçuşlar seyahati kolaylaştırır; bunlar olmasaydı öğrenci ve sanatçı ziyaretleri zorlaşırdı. Cevap A.",
           {"B": "Uçuşlar olmasa da ortak yayın gibi başka iş birlikleri sürerdi.", "C": "Doğrudan uçuşlar olmasaydı ziyaretler artmaz, azalırdı.", "D": "Doğrudan uçuşlar olmasaydı yolculuklar kısalmaz, uzardı."}))

S.append(Q("Türk Dünyası Kültür Başkenti seçilen bir şehirde yaşayan bir öğrenci için bu durumun anlamını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Öğrenci yıl boyunca şehrinde düzenlenen etkinliklerde Türk dünyasının farklı ülkelerinden sanatçıları ve kültürlerini tanıma fırsatı bulur.", "Öğrenci yıl boyunca yalnızca kendi şehrinin geleneklerini tanıtan etkinliklere katılır ve kendi kültürünü daha iyi öğrenir.", "Öğrenci şehrine gelen turistlerin artmasıyla şehrinin ekonomisinin geliştiğini görür ve ticaretle ilgili bilgi edinir.", "Öğrenci, şehrinin o yıl Türk dünyasındaki bütün ülkelerin ortak başkenti olarak yönetildiğini öğrenir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Kültür başkentlerinde Türk dünyasından sanatçıların katıldığı etkinlikler yapılır.", "Kültür başkentinde yıl boyunca Türk dünyasından sanatçıların katıldığı etkinlikler düzenlenir; öğrenci farklı kültürleri tanıma fırsatı bulur. Cevap A.",
           {"B": "Etkinlikler yalnızca o şehrin değil, Türk dünyasının kültürlerini tanıtır.", "C": "Bu ekonomik bir sonuçtur; unvanın anlamı kültüreldir.", "D": "Kültür başkenti bir unvandır; şehir ülkelerin ortak başkenti olmaz."}))

S.append(Q("İki ya da daha fazla devletin ortak amaçlar için kurduğu ve birlikte yönettiği kuruluşlar bir adla anılır. TÜRKSOY da bu kuruluşlardan biridir.\n\nBu ad aşağıdakilerden hangisidir?",
           ["Uluslararası kuruluş", "Sivil toplum kuruluşu", "Belediye", "Bakanlık"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Birden çok devletin kurduğu kuruluşlar uluslararası kuruluşlardır.", "TÜRKSOY birden çok Türk devletinin birlikte kurduğu uluslararası bir kuruluştur. Cevap A.",
           {"B": "Sivil toplum kuruluşlarını devletler değil, vatandaşlar kurar.", "C": "Belediye bir şehrin yerel yönetimidir.", "D": "Bakanlık tek bir devletin yönetim birimidir."}))

G[f"{T}_13"] = yatay_grafik("Kitap fuarında satılan Türk dünyası kitapları", ["Masal", "Destan", "Roman", "Şiir"], [45, 30, 25, 20], eksen="Satılan kitap sayısı", xmax=50, adim=10)
S.append(Q("Grafikte bir kitap fuarında satılan Türk dünyası kitaplarının türlerine göre sayıları verilmiştir.\n\nMasal ve destan kitaplarının toplamı, roman ve şiir kitaplarının toplamından kaç fazladır?",
           ["30", "20", "45", "75"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikte istenen değerler toplanıp karşılaştırılır.", "Masal + destan = 45 + 30 = 75. Roman + şiir = 25 + 20 = 45. 75 − 45 = 30. Cevap A.",
           {"B": "Masal ile roman arasındaki farktır.", "C": "Roman ve şiir toplamıdır.", "D": "Masal ve destan toplamıdır."}, cizim=cz("çubuk grafik", "Kitap satışları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Ortak albüm fikri"), ("2", "Sanatçılar buluşur"), ("3", "?"), ("4", "Albüm radyoda çalınır")], yon='yatay')
S.append(Q("Görseldeki akışta Türk devletlerinden sanatçıların ortak bir müzik albümü hazırlama süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Şarkılar birlikte kaydedilir", "Albüm fikri ortaya atılır", "Sanatçılar ülkelerine döner", "Radyo yayını durdurulur"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Bir iş birliği fikir, buluşma, ortak ürün ve paylaşım aşamalarıyla ilerler.", "Sanatçılar buluştuktan sonra şarkıları birlikte kaydeder; ardından albüm radyoda çalınır. Cevap A.",
           {"B": "Fikir ilk aşamadır.", "C": "Sanatçılar ülkelerine dönerse ortak ürün oluşmaz.", "D": "Son kutuda albüm radyoda çalınmaktadır."}, cizim=cz("akış", "Ortak albüm", "kod (svg)")))

anahtar_s(S, 2305, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
