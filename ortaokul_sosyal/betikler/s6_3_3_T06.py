from s6_3_3_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V05", isaret={0: "1", 1: "2"}, bant={0: "İslamiyet'ten önce", 1: "İslamiyet'ten sonra"})
S.append(Q("Görselde Türklerin İslamiyet'i kabul etmeden önceki ve sonraki yaşam alanları temsilî olarak gösterilmiştir. Önceki bölümde otağ ve çadırlar, sonraki bölümde cami ve kervansaray yer almaktadır.\n\nGörselin İslamiyet'ten sonraki bölümünde yer alan yapı türlerinden biri, ticaretin gelişmesiyle doğrudan ilgilidir.\n\nBu yapı türü aşağıdakilerden hangisidir?",
           ["Kervansaray", "Cami", "Medrese", "Kümbet"], "A", "kolay", "Tip2c", "görselli + sınıflama", "resim", f"gorseller/{T}_01.svg", "b",
           "Kervansaraylar ticaret yolları üzerinde kervanların konakladığı yapılardır.", "Kervansaraylar tüccarların ve kervanların güvenle konaklaması için yapılmıştır; ticaretle doğrudan ilgilidir. Cevap A.",
           {"B": "Cami ibadet yeridir.", "C": "Medrese eğitim kurumudur.", "D": "Kümbet mezar yapısıdır."}, cizim=cz("önce-sonra", "Yaşam alanları (V05)")))

G[f"{T}_02"] = v07(["Selçuklu kervansaraylarında yolcular ve tüccarlar konaklardı.", "Kervansaraylar bugünkü otellere ve dinlenme tesislerine benziyor.", "Kervansaraylar ticaret yollarının üzerine yapılırdı."])
S.append(Q("Görselde Zeynep, Emre ve Defne kervansaraylarla ilgili düşüncelerini söylemektedir.\n\nHangi öğrenci geçmişteki bir yapıyı günümüz koşullarıyla karşılaştırmıştır?",
           ["Emre", "Zeynep", "Defne", "Zeynep ve Defne"], "A", "orta", "Tip4c", "görselli + yargı", "konuşma", f"gorseller/{T}_02.svg", "c",
           "Karşılaştırma, geçmişteki bir uygulamanın bugünkü benzeriyle ilişkilendirilmesidir.", "Emre, kervansarayları bugünkü otel ve dinlenme tesislerine benzetmiştir. Zeynep ve Defne yalnızca geçmişe ait bilgi vermiştir. Cevap A.",
           {"B": "Zeynep yalnızca geçmişteki bir bilgiyi söylemiştir.", "C": "Defne yalnızca geçmişteki bir bilgiyi söylemiştir.", "D": "İkisi de günümüzle karşılaştırma yapmamıştır."}, cizim=cz("sınıf sahnesi", "Kervansaray (V07)")))

G[f"{T}_03"] = v08_bos("Medrese", fs=60)
S.append(Q("Şemanın ortasında cami, çevresinde ise İslamiyet'in kabulünden sonra Türk kültüründe yaygınlaşan kitap, kervansaray, hat sanatı ve medrese yer almaktadır.\n\nBu şemadan aşağıdaki sonuçlardan hangisine ulaşılabilir?",
           ["İslamiyet'in kabulü Türklerin mimari, eğitim ve sanat alanlarını etkilemiştir.", "İslamiyet'in kabulü yalnızca Türklerin ibadetlerini etkilemiştir.", "Türkler İslamiyet'ten sonra ticaretle hiç uğraşmamıştır.", "Türkler İslamiyet'ten önce yazı kullanmamıştır."], "A", "orta", "Tip3b", "şemalı + çıkarım", "şema", f"gorseller/{T}_03.svg", "a",
           "Şemadaki ögeler farklı alanlara aittir.", "Kervansaray mimariye, medrese eğitime, hat sanata, kitap bilgi ve kültüre aittir. Değişim pek çok alanda yaşanmıştır. Cevap A.",
           {"B": "Şemada ibadet dışında pek çok alan vardır.", "C": "Kervansaray ticaretin sürdüğünü gösterir.", "D": "Şemada önceki döneme ait bilgi yoktur; Türkler İslamiyet'ten önce de yazı kullanmıştır."}, cizim=cz("şema", "Değişim alanları (V08)")))

G[f"{T}_04"] = v12_adlar()
S.append(Q("Görselde Ali ve Elif sınıfta, öğretmenlerinin getirdiği bir Büyük Selçuklu sikkesinin kopyasını büyüteçle incelemektedir. Sikkenin üzerinde Arap harfleriyle İslam dininin temel inancını bildiren bir cümle ve sultanın adı yazılıdır.\n\nBu sikkeden yola çıkarak ulaşılabilecek en doğru yargı aşağıdakilerden hangisidir?",
           ["Sikkenin basıldığı devlette İslamiyet benimsenmiştir.", "Sikkenin basıldığı yıl devlet bir savaş kazanmıştır.", "Devletteki bütün halk zengindir.", "Sikke Kök Türk döneminde basılmıştır."], "A", "orta", "Tip3g", "görselli + kaynak", "resim", f"gorseller/{T}_04.svg", "a",
           "Sikkelerdeki yazılar, bir devletin inancı ve yönetimi hakkında bilgi verir.", "Sikkede İslam'ın temel inancını bildiren cümlenin bulunması, devletin İslamiyet'i benimsediğini gösterir. Cevap A.",
           {"B": "Sikkede savaşla ilgili bir bilgi verilmemiştir.", "C": "Bir sikke halkın tamamının zenginliğini göstermez.", "D": "Sikke Büyük Selçuklulara aittir ve Arap harfleriyle yazılmıştır."}, cizim=cz("sahne", "Sikke inceleme (V12)")))

G[f"{T}_05"] = tablo_svg(["", "Eser", "Yazarı", "Yazıldığı dil"], [["1", "Kutadgu Bilig", "Yusuf Has Hacib", "Türkçe"], ["2", "Divanü Lügati't-Türk", "Kaşgarlı Mahmut", "Türkçe-Arapça (sözlük)"], ["3", "Divan-ı Hikmet", "Ahmet Yesevi", "Türkçe"], ["4", "Atabetü'l-Hakayık", "Edip Ahmet Yükneki", "Arapça"]], genis=[60, 300, 290, 320], ust="Selin'in tablosu")
S.append(Q("Selin, İslamiyet'in kabulünden sonra yazılan bazı eserlerle ilgili bir tablo hazırlamıştır. Tablonun bir satırında eserin yazıldığı dili yanlış yazmıştır.\n\nSelin hangi numaralı satırda hata yapmıştır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Divanü Lügati't-Türk Araplara Türkçe öğretmek amacıyla Arapça yazılmıştır; diğer üç eser Türkçedir.", "Atabetü'l-Hakayık Türkçe yazılmıştır; 4. satırdaki \"Arapça\" bilgisi yanlıştır. Cevap A.",
           {"B": "Kutadgu Bilig'i Yusuf Has Hacib Türkçe yazmıştır.", "C": "Divanü Lügati't-Türk, Araplara Türkçe öğretmek için hazırlanmış Türkçe-Arapça bir sözlüktür.", "D": "Divan-ı Hikmet Ahmet Yesevi'nin Türkçe şiirlerinden oluşur."}, cizim=cz("tablo", "Eserler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Bir tüccarın kararı", "Zengin bir tüccar, sahip olduğu dükkânların gelirini bir çeşme, bir imaret ve bir medresenin giderleri için ayırdı. Bu yapıların kendisinden sonra da sürekli hizmet vermesini istedi.", {})], sutun=1, baslik="Bir kentte")
S.append(Q("Kartta bir tüccarın yaptığı bir uygulama anlatılmıştır.\n\nTüccarın kurduğu bu yapıyı tanımlamak için aşağıdaki kavramlardan hangisi en uygundur?",
           ["Vakıf", "Divan", "Kurultay", "Ahilik"], "A", "orta", "Tip4d", "görselli + kavram", "kart", f"gorseller/{T}_06.svg", "ç",
           "Vakıf, bir malın gelirinin toplum yararına sürekli olarak ayrılmasıdır.", "Gelirin çeşme, imaret ve medrese gibi toplum yararına yapılara sürekli olarak ayrılması vakıf kurmaktır. Cevap A.",
           {"B": "Divan devlet işlerinin görüşüldüğü kuruldur.", "C": "Kurultay eski Türklerde devlet işlerinin görüşüldüğü meclistir.", "D": "Ahilik esnaf ve zanaatkârların dayanışma örgütüdür."}, cizim=cz("bilgi kartı", "Tüccarın kararı", "kod (svg)")))

S.append(Q("İslamiyet'in kabulünden sonra Türk dili ve yazısıyla ilgili şu ifadeler verilmiştir:\n\nI. Arapça ve Farsça bazı kelimeler Türkçeye girmiştir.\nII. Türkçe eserler yazılmaya devam etmiştir.\nIII. Arap alfabesi kullanılmaya başlanmıştır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "ç",
           "İslamiyet'in kabulü Türk dilini ve yazısını etkilemiştir.", "Türkçeye Arapça ve Farsça kelimeler girmiş (I), Kutadgu Bilig gibi Türkçe eserler yazılmış (II), Arap alfabesi kullanılmaya başlanmıştır (III). Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Talas Savaşı, Türk-İslam tarihinde önemli bir dönüm noktası sayılır.\n\nTalas Savaşı ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Selçuklular ile Gazneliler arasında yapılmıştır.", "751 yılında yapılmıştır.", "Abbasiler ile Çin arasında yapılmıştır.", "Karluklar savaşta Abbasilere yardım etmiştir."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "b",
           "Talas Savaşı'ndan sonra Türk-Arap ilişkileri artmıştır.", "Selçuklular ile Gazneliler arasında yapılan savaş 1040'taki Dandanakan Savaşı'dır. Talas Savaşı 751'de Abbasiler ile Çin arasında yapılmıştır. Cevap A.",
           {"B": "Talas Savaşı 751'de yapılmıştır.", "C": "Savaş Abbasiler ile Çin arasındadır.", "D": "Karluklar Abbasilerin yanında yer almıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Can", "İslamiyet'in kabulünden sonra Türk şehirleri büyüdü ve gelişti.", dict(kiz=False, giysi=PAL[3], sac=2))])
S.append(Q("Görselde Can'ın bir görüşü verilmiştir.\n\nAşağıdakilerden hangisi Can'ın görüşünü destekleyen bir kanıttır?",
           ["Şehirlerde cami, medrese, çarşı ve kervansarayların yapılması", "Ölülerin kurganlara gömülmesi", "Kök Türk yazıtlarının dikilmesi", "Yaylak ve kışlak arasında göç edilmesi"], "A", "orta", "Tip3k", "görselli + kanıt seçme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "Şehirlerdeki yeni yapılar şehir hayatının geliştiğini gösterir.", "Cami, medrese, çarşı ve kervansaray gibi yapılar şehirlerde yapılmış ve şehirlerin büyümesini sağlamıştır. Cevap A.",
           {"B": "Kurgan İslamiyet'ten önceki mezar geleneğidir.", "C": "Kök Türk yazıtları İslamiyet'ten önceye aittir.", "D": "Yaylak-kışlak göçü göçebe hayatla ilgilidir."}, cizim=cz("konuşma balonu", "Can'ın görüşü", "kod (svg)")))

S.append(Q("Ahmet Yesevi, İslamiyet'in öğütlerini göçebe Türklerin kolayca anlayabileceği sade bir Türkçeyle, şiirler (hikmetler) hâlinde anlatmıştır.\n\nAhmet Yesevi öğütlerini yalnızca Arapça anlatsaydı aşağıdakilerden hangisi beklenirdi?",
           ["Göçebe Türklerin bu öğütleri anlaması zorlaşır, İslamiyet'in onlar arasında yayılması yavaşlardı.", "Türkler hiç şiir yazmazdı.", "Arapça tamamen unutulurdu.", "Türk boyları hiç devlet kuramazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "ç",
           "Halkın anladığı dilde anlatılan düşünceler daha kolay yayılır.", "Göçebe Türklerin çoğu Arapça bilmiyordu. Öğütler Arapça anlatılsaydı anlaşılması zorlaşır, İslamiyet'in yayılması yavaşlardı. Cevap A.",
           {"B": "Türklerin şiir geleneği Ahmet Yesevi'den öncesine dayanır.", "C": "Arapçanın unutulmasıyla bir ilgisi yoktur.", "D": "Türkler İslamiyet'ten önce de devletler kurmuştur."}))

S.append(Q("Kaşgarlı Mahmut, Divanü Lügati't-Türk'ü Araplara Türkçe öğretmek amacıyla yazmıştır.\n\nBu amacın günümüzle karşılaştırılmasıyla ilgili en uygun ifade aşağıdakilerden hangisidir?",
           ["Günümüzde de Türkçe, sözlükler ve Yunus Emre Enstitüsü gibi kurumlar aracılığıyla başka ülkelerdeki insanlara öğretilmektedir.", "Günümüzde Türkçe yalnızca Türkiye'de konuşulduğu için başka ülkelerde Türkçe öğrenmek isteyen hiç kimse bulunmamaktadır.", "Günümüzde sözlükler yalnızca kâğıt kitap olarak basıldığı için Türkçe öğretmek eskisine göre çok daha zorlaşmıştır.", "Günümüzde Türkçe yalnızca Araplara öğretilmekte, başka dilleri konuşan insanlara öğretilmemektedir."], "A", "zor", "Tip3f", "uzun şıklı + karşılaştırma", "metin", None, "c",
           "Geçmişteki bir amaç günümüzdeki benzer uygulamalarla karşılaştırılabilir.", "Kaşgarlı Mahmut gibi günümüzde de Türkçe; sözlükler, dil kursları ve Yunus Emre Enstitüsü gibi kurumlarla yabancılara öğretilmektedir. Cevap A.",
           {"B": "Türkçe birçok ülkede konuşulur ve öğrenilmek istenir.", "C": "Günümüzde dijital sözlükler de vardır; Türkçe öğretmek kolaylaşmıştır.", "D": "Türkçe pek çok farklı dili konuşan insana öğretilmektedir."}))

S.append(Q("Ahmet Yesevi gibi Allah sevgisini ve güzel ahlakı öğütleyerek insanlara yol gösteren, tasavvuf yolundaki kişilere ne ad verilir?",
           ["Mutasavvıf", "Kadı", "Vezir", "Atabey"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "b",
           "Mutasavvıflar İslamiyet'in Türkler arasında yayılmasında etkili olmuştur.", "Tasavvuf yolunda insanlara yol gösteren kişilere mutasavvıf denir. Cevap A.",
           {"B": "Kadı mahkemede yargılama yapan görevlidir.", "C": "Vezir hükümdara yardımcı olan yöneticidir.", "D": "Atabey, Selçuklularda şehzadeleri yetiştiren görevlidir."}))

G[f"{T}_13"] = sutun_grafik("Öğrencilerin gezmek istediği yapılar", ["Kervansaray", "Medrese", "Kümbet", "Cami"], [14, 10, 6, 8], eksen="Öğrenci sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıftaki öğrencilerin gezi için seçtiği Türk-İslam yapıları gösterilmiştir.\n\nEn çok seçilen yapı ile en az seçilen yapıyı seçen öğrenci sayıları arasındaki fark kaçtır?",
           ["8", "4", "6", "20"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Fark, büyük değerden küçük değer çıkarılarak bulunur.", "En çok kervansaray (14), en az kümbet (6) seçilmiştir. 14 − 6 = 8. Cevap A.",
           {"B": "Kervansaray ile medrese arasındaki farktır.", "C": "Kervansaray ile cami arasındaki farktır.", "D": "İki değer toplanmıştır."}, cizim=cz("sütun grafik", "Gezi tercihi", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Talas Savaşı"), ("2", "Türk-Arap ilişkilerinin artması"), ("3", "?"), ("4", "Türk-İslam devletlerinin kurulması")], yon='yatay')
S.append(Q("Görseldeki akışta Türklerin İslamiyet'le tanışma sürecinin aşamaları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Türk boylarının İslamiyet'i benimsemeye başlaması", "Kök Türk Devleti'nin kurulması", "Orhun Yazıtlarının dikilmesi", "Türklerin Arap alfabesini bırakması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Talas Savaşı'ndan sonra Türkler İslamiyet'i daha yakından tanımıştır.", "Artan ilişkiler sonucunda Türk boyları İslamiyet'i benimsemeye başlamış, ardından Türk-İslam devletleri kurulmuştur. Cevap A.",
           {"B": "Kök Türk Devleti Talas Savaşı'ndan önce kurulmuştur.", "C": "Orhun Yazıtları Talas Savaşı'ndan önce dikilmiştir.", "D": "Türkler Arap alfabesini İslamiyet'ten sonra kullanmaya başlamıştır."}, cizim=cz("akış", "İslamiyet'le tanışma", "kod (svg)")))

anahtar_s(S, 3306, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
