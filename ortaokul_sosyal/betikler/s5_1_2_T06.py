import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "T06"

S.append(Q("Bir toplumun yaşayış biçimi, gelenekleri, dili, sanatı ve inançlarının bütününe ne ad verilir?",
           ["Kültür", "İklim", "Nüfus", "Ekonomi"], "A", "kolay", "Tip3h", "bilgi", "yok", None, "a",
           "Kültür, bir toplumun maddi ve manevi değerlerinin bütünüdür.", "Tanım kültürü anlatır. Cevap A.",
           {"B": "İklim doğal bir özelliktir.", "C": "Nüfus insan sayısıdır.", "D": "Ekonomi üretim ve tüketimle ilgilidir."}, baglam=False))

G[f"{T}_02"] = vg("SB.5.1.2_V01", bant={0: "Elif", 1: "Kerem", 2: "Zeynep", 3: "Emre", 4: "Ece", 5: "Öğretmen"})
S.append(Q("Görselde okulun kültür şenliği için kurulan stantlar görülmektedir. Öğretmen, şenliğe yurt dışından değişim programıyla gelen ve Türkçe bilmeyen öğrencilerin de katılacağını söylemiştir.\n\nStanttaki öğrencilerin misafirler için yapacağı en uygun hazırlık aşağıdakilerden hangisidir?",
           ["Stantları misafirler gelmeden kapatmak", "Misafirleri stantlarda yalnız bırakmak", "Stantlardaki ögeleri anlatan kısa İngilizce kartlar hazırlamak", "Misafirlere stantlarda yalnızca Türkçe konuşulacağını söylemek"],
           "C", "orta", "Tip3k", "görselli + karar", "resim", f"gorseller/{T}_02.svg", "b",
           "Kültürel özelliklerini paylaşırken karşıdakinin anlayabileceği yollar seçmek saygının ve paylaşmanın gereğidir.", "Kısa İngilizce kartlar, misafirlerin çini, ebru, davul-zurna ve çayı tanımasını sağlar. Cevap C.",
           {"A": "Kapatmak paylaşmayı engeller.", "B": "Yalnız bırakmak misafirperverliğe aykırıdır.", "D": "Misafirlerin anlamasını engeller."}, cizim=cz("resim", "Kültür şenliği (V01)")))

G[f"{T}_03"] = vg("SB.5.1.2_V02", bant={0: "Annesi", 1: "Elif", 2: "Nazmiye Nine"})
S.append(Q("Görselde Elif ile annesi, mahallelerine yeni taşınan Nazmiye Nine'ye ikram götürmektedir. Birkaç gün sonra Nazmiye Nine onlara şu notu göndermiştir:\n\n\"Erzurum'dan geldiğimde burada kimseyi tanımıyordum. Getirdiğiniz ikram için çok teşekkür ederim. Cumartesi günü sizi kendi yöremin kadayıf dolmasıyla ağırlamak isterim.\"\n\nGörsele ve nota göre aşağıdakilerden hangisi söylenebilir?",
           ["Nazmiye Nine, komşuluk ilişkisini kendi yöresinin ikramıyla sürdürmek istemektedir.", "Nazmiye Nine, kendisine yapılan ikramdan rahatsız olmuştur.",
            "Nazmiye Nine, Erzurum'a geri dönmeye karar vermiştir.", "Nazmiye Nine, kendi yöresinin yemeklerini unutmuştur."], "A", "orta", "Tip3b", "görselli + belge", "resim", f"gorseller/{T}_03.svg", "a",
           "Karşılıklı ikram, komşuluk bağlarını güçlendirir ve kültürlerin tanınmasını sağlar.", "Nine teşekkür etmiş ve kendi yöresinin tatlısıyla karşılık vermek istemiştir. Cevap A.",
           {"B": "Teşekkür etmiştir.", "C": "Dönmekten söz etmez.", "D": "Kadayıf dolması yapacaktır."}, cizim=cz("resim", "Komşuya ikram (V02)")))

G[f"{T}_04"] = daire_grafik("Okul korosunun söylediği türkülerin yöreleri", ["Karadeniz: 5 türkü", "Ege: 3 türkü", "İç Anadolu: 4 türkü", "Doğu Anadolu: 4 türkü"], [5, 3, 4, 4])
S.append(Q("Farklı yörelerden öğrencilerin bulunduğu okul korosu, her öğrencinin yöresinden türkü söylemeye karar vermiştir. Koronun söylediği türkülerin yöreleri grafikte verilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi doğrudur?",
           ["Koronun söylediği türkülerin yarısı Karadeniz türküsüdür.", "İç Anadolu ve Doğu Anadolu türkülerinin sayısı eşittir.",
            "Koronun en az söylediği türküler İç Anadolu yöresine aittir.", "Koro yalnızca tek bir yörenin türkülerini söylemektedir."], "B", "zor", "Tip5c", "grafikli", "grafik", f"gorseller/{T}_04.svg", "a",
           "Farklı yörelerin türkülerine yer vermek, kültürel özelliklere saygının göstergesidir.", "Toplam 16; Karadeniz 5 (yarısı 8 değildir). İç Anadolu 4 = Doğu Anadolu 4. En az Ege (3). Dört yöre vardır. Cevap B.",
           {"A": "5, 16'nın yarısı değildir.", "C": "En az türkü Ege'dendir.", "D": "Dört yörenin türküsü vardır."}, cizim=cz("daire grafiği", "5, 3, 4, 4", "kod (svg)")))

S.append(Q("Bir ülkede yöresel kıyafetlerin, yemeklerin, oyunların ve türkülerin yasaklandığını ve herkesin tamamen aynı biçimde yaşamasının istendiğini düşünelim.\n\nBöyle bir durumda aşağıdakilerden hangisinin yaşanması beklenir?",
           ["Herkes aynı biçimde yaşayacağı için insanlar birbirini daha çok merak eder ve farklı yörelerin geleneklerini öğrenmek için daha fazla çaba gösterirdi.",
            "Yöresel yemekler, oyunlar ve kıyafetler yasaklanınca bunlar daha çok sevilir ve her evde eskisinden çok daha sık yaşatılmaya başlanırdı.",
            "İnsanlar arasındaki bütün anlaşmazlıklar kendiliğinden sona erer, herkes kendini eskisinden çok daha değerli ve mutlu hissederdi.",
            "Ülkenin kültürel zenginliği azalır, kendi kültürünü yaşayamayan insanlar kendilerini dışlanmış ve değersiz hissedebilirdi."],
           "D", "zor", "Tip3c", "uzun şıklı + varsayım", "metin", None, "c",
           "Kültürel farklılıklar bir zenginliktir; bunlara saygı gösterilmezse insanlar kendini dışlanmış hisseder.", "Yasak, kültürel çeşitliliği yok eder ve insanların kendini değerli hissetmesini engeller. Cevap D.",
           {"A": "Farklılık kalmadığı için öğrenilecek gelenek de kalmaz.", "B": "Yasaklanan gelenekler yaşatılamaz.", "C": "Zorla aynılaştırma kırgınlık yaratır."}))

G[f"{T}_06"] = vg("SB.5.1.2_V03", bant={0: "Dedesi", 1: "Ninesi", 2: "Ali", 3: "Ayşe", 4: "Babası"})
S.append(Q("Görselde bayram sabahı Ali, ninesinin önünde eğilerek elini öpmek üzeredir. Küçük kardeşi Ayşe de onu dikkatle izlemektedir.\n\nAyşe'nin bu geleneği öğrenmesinin temel yolu aşağıdakilerden hangisidir?",
           ["Ailesindeki büyükleri gözlemlemek", "Televizyonda bir yarışma izlemek", "Yabancı bir dil öğrenmek", "Bilgisayar oyunu oynamak"], "A", "kolay", "Tip3j", "görselli", "resim", f"gorseller/{T}_06.svg", "a",
           "Kültürel özellikler aile içinde gözlem ve taklitle kuşaktan kuşağa aktarılır.", "Ayşe ağabeyini izleyerek bayramlaşma geleneğini öğrenmektedir. Cevap A.",
           {"B": "Görselde televizyon yoktur.", "C": "Dil öğrenmekle ilgisi yoktur.", "D": "Görselde bilgisayar yoktur."}, cizim=cz("resim", "Bayram ziyareti (V03)")))

G[f"{T}_07"] = vg("SB.5.1.2_V14", bant={0: "Fadime Nine", 1: "Zeynep", 2: "Ali", 3: "Öğretmen"})
S.append(Q("Görselde Fadime Nine kilim dokumaktadır. Fadime Nine öğrencilere kilimin hazırlanma aşamalarını anlatmıştır:\n\nK: Elde edilen ipleri bitki köklerinden yapılan boyalarla boyamak\nL: Koyunların yününü kırkmak\nM: Yünü yıkayıp eğirerek ip hâline getirmek\nN: Boyalı ipleri tezgâhta dokumak\n\nBu aşamaların doğru sıralaması aşağıdakilerden hangisidir?",
           ["K, L, M, N", "L, K, M, N", "L, M, K, N", "M, L, K, N"], "C", "orta", "Tip3i", "görselli + sıralama", "resim", f"gorseller/{T}_07.svg", "a",
           "Geleneksel el sanatları aşama aşama ve emekle üretilir.", "Önce yün kırkılır (L), ip yapılır (M), boyanır (K), dokunur (N). Cevap C.",
           {"A": "İp elde edilmeden boyanamaz.", "B": "Boyanacak ip henüz yoktur.", "D": "Yün kırkılmadan eğrilemez."}, kok_tipi="sıralama", cizim=cz("resim", "Kilim dokuyan nine (V14)")))

G[f"{T}_08"] = vg("SB.5.1.2_V09", bant={0: "Öğretmen", 1: "Zeynep", 2: "Kerem", 3: "Elif"})
S.append(Q("Görseldeki gezi sırasında camide ibadet edenler vardır. Kerem, gezi için defterine şu notu yazmıştır:\n\n\"Öğretmenimiz bize camiyi gösterdi. Caminin iki minaresi görünüyordu. Avluya girerken hepimiz koşup yüksek sesle konuştuk.\"\n\nNotun hem görselle hem de kültürel özelliklere saygıyla uyumlu olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?",
           ["\"iki minaresi\" yerine \"dört minaresi\" yazılmalıdır.", "\"koşup yüksek sesle konuştuk\" yerine \"sıra hâlinde ve sessizce bekledik\" yazılmalıdır.",
            "\"Öğretmenimiz bize camiyi gösterdi\" yerine \"Öğretmenimiz bizimle gelmedi\" yazılmalıdır.", "\"Caminin\" yerine \"Müzenin\" yazılmalıdır."], "B", "orta", "Tip3d", "görselli + düzeltme", "resim", f"gorseller/{T}_08.svg", "a",
           "İbadet yerlerinde sessiz ve düzenli davranmak saygının gereğidir.", "Görselde öğrenciler sıra hâlinde ve sakin durmaktadır; ibadet edenler varken koşmak ve konuşmak saygısızlıktır. Cevap B.",
           {"A": "Görselde iki minare görünmektedir.", "C": "Görselde öğretmen öğrencilerle birliktedir ve camiyi göstermektedir.", "D": "Görseldeki yapı bir camidir."}, cizim=cz("resim", "Cami önünde öğrenciler (V09)")))

G[f"{T}_09"] = kartlar([("Kütahya", "Ege Bölgesi'nin iç kesiminde bir il", None), ("Gaziantep", "Güneydoğu Anadolu Bölgesi'nde bir il", None), ("Trabzon", "Karadeniz Bölgesi'nde bir il", None), ("Konya", "İç Anadolu Bölgesi'nde bir il", None)], 2)
S.append(Q("Görseldeki numaralı kartlarda bazı il adları verilmiştir. Aşağıda ise bu illerle özdeşleşmiş bazı kültürel ögeler harflerle sıralanmıştır.\n\na) Etli ekmek\nb) Kemençe\nc) Çini\nd) Baklava\n\nİller ile kültürel ögeler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-d, 3-b, 4-c", "1-c, 2-b, 3-d, 4-a", "1-d, 2-c, 3-b, 4-a", "1-c, 2-d, 3-b, 4-a"], "D", "kolay", "Tip2c", "görselli + eşleştirme", "şema", f"gorseller/{T}_09.svg", "a",
           "Her yörenin kendine özgü yemek, müzik ve sanat ögeleri vardır.", "Kütahya çini, Gaziantep baklava, Trabzon kemençe, Konya etli ekmekle bilinir. Cevap D.",
           {"A": "Kütahya çiniyle bilinir.", "B": "Gaziantep baklavayla, Trabzon kemençeyle bilinir.", "C": "Kütahya çiniyle, Gaziantep baklavayla bilinir."}, kok_tipi="eşleştirme", cizim=cz("kartlar", "Dört il", "kod (svg)")))

S.append(Q("1. Halk oyunları\n2. Dağlar\n3. Yöresel yemekler\n4. İklim\n5. El sanatları\n\nYukarıdakilerin kültürel özellik ve doğal özellik olarak sınıflandırılması aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1, 3", "2, 4, 5"], ["1, 3, 5", "2, 4"], ["1, 2, 5", "3, 4"], ["3, 5", "1, 2, 4"]], "B", "kolay", "Tip3l", "sütunlu", "yok", None, "a",
           "Kültürel özellikleri insanlar oluşturur; doğal özellikler doğada kendiliğinden bulunur.", "Halk oyunları, yemekler ve el sanatları kültürel; dağlar ve iklim doğaldır. Cevap B.",
           {"A": "El sanatları kültüreldir.", "C": "Dağlar doğal, yemekler kültüreldir.", "D": "Halk oyunları kültüreldir."}, sutun=["Kültürel özellik", "Doğal özellik"], baglam=False))

G[f"{T}_11"] = zaman([("Eylül", "Selin, ailesiyle Van'dan Bursa'ya taşındı.", None), ("Ekim", "Komşuları Selin'in ailesine hoş geldin ziyareti yaptı.", None),
                      ("Kasım", "Selin, okulda Van kahvaltısını tanıtan bir sunum yaptı.", None), ("Aralık", "Selin, mahalle şenliğinde yöresel kıyafetlerin tanıtıldığı stantta görev aldı.", None)])
S.append(Q("Görselde Selin'in yeni şehrindeki ilk ayları verilmiştir.\n\nGörsele göre,\nI. Selin önce komşularıyla tanışmış, sonra yöresini okulda tanıtmıştır.\nII. Selin, Bursa'ya taşınmadan önce mahalle şenliğinde görev almıştır.\nIII. Selin'in kültürel özelliklerini paylaştığı ortamlar zamanla genişlemiştir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız III", "I ve III", "I, II ve III"], "C", "orta", "Tip4a", "görselli öncüllü", "şema", f"gorseller/{T}_11.svg", "a",
           "Kültürel özelliklere saygı, yeni gelenlerin önce yakın çevresine, sonra topluma katılmasını kolaylaştırır.", "Ekim ziyaret, Kasım okul (I). Şenlik Aralık'tadır, taşınmadan sonra (II yanlış). Önce sınıf, sonra mahalle (III). Cevap C.",
           {"A": "III de doğrudur.", "B": "I de doğrudur.", "D": "II zaman şeridiyle çelişir."}, kok_tipi="öncüllü", cizim=cz("zaman şeridi", "Selin'in dört ayı", "kod (svg)")))

G[f"{T}_12"] = balonlar([("Ayşe", "Farklı yörelerden gelen arkadaşlarımız sayesinde yeni oyunlar öğrendik.", dict(kiz=True, giysi=PAL[2])),
                         ("Bora", "Komşumuzun bayramına katılmak onunla aramızdaki bağı güçlendirdi.", dict(giysi=PAL[0], sac=1)),
                         ("Cem", "Yöresel kıyafetlerle yapılan gösteri, kültürleri tanımamızı sağladı.", dict(giysi=PAL[3], ten=2)),
                         ("Duru", "Herkes aynı biçimde konuşup giyinse birlikte yaşamak daha kolay olurdu.", dict(kiz=True, giysi=PAL[1], sac=2))], sutun=2)
S.append(Q("Sosyal bilgiler dersinde öğrenciler birlikte yaşama ile ilgili görüşlerini görseldeki gibi paylaşmıştır.\n\nHangi öğrencinin görüşü, kültürel özelliklere saygının birlikte yaşamaya etkisiyle çelişmektedir?",
           ["Ayşe", "Bora", "Cem", "Duru"], "D", "zor", "K13", "görselli + görüş", "belge", f"gorseller/{T}_12.svg", "c",
           "Birlikte yaşamak farklılıkları yok etmek değil, farklılıklara saygı göstermektir.", "Duru farklılıkların ortadan kalkmasını savunmaktadır; diğerleri farklılıkların zenginlik kattığını söyler. Cevap D.",
           {"A": "Ayşe tanımanın yararını anlatır.", "B": "Bora katılımın yararını anlatır.", "C": "Cem tanıtımın yararını anlatır."}, cizim=cz("konuşma balonları", "Dört görüş", "kod (svg)")))

S.append(Q("Edirne'de her yıl mayıs ayında baharın gelişini kutlayan bir şenlik düzenlenmektedir. Şenliğe kentte yaşayan farklı topluluklardan insanlar ile başka şehirlerden gelen ziyaretçiler birlikte katılmakta, aynı ateşin çevresinde müzik eşliğinde eğlenmektedir.\n\nBuna göre,\nI. Şenlikler farklı kültürlerden insanları bir araya getirebilir.\nII. Kültürel özellikler yalnızca o kültüre mensup kişilerce yaşatılabilir.\nIII. Farklı kültürel etkinliklere katılmak birlikte yaşamayı güçlendirir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "C", "zor", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Ortak şenlikler kültürlerin paylaşılmasını ve toplumsal birliği güçlendirir.", "Farklı topluluklar ve ziyaretçiler birlikte kutlamaktadır (I, III). Başka şehirlerden gelenler de katıldığı için II yanlıştır. Cevap C.",
           {"A": "III de çıkar.", "B": "II metinle çelişir.", "D": "II metinle çelişir."}, kok_tipi="öncüllü"))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · Test 06", OC, S, G)
