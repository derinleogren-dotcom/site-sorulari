"""8 · T.8.4.3 · Hikâye edici metin yazma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.3"; MET = "Hikâye edici metin yazar."; H = "Yazma · hikâye edici metin"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Hikâye edici metin; serim (kişi, yer, zaman tanıtımı), düğüm (sorun, merak) ve çözüm bölümlerinden oluşur. Olay örgüsü neden-sonuç ilişkisiyle kurulur; kahramanlar, mekân, zaman ve anlatıcı (1. kişi ya da 3. kişi) belirlenir; betimleme ve diyaloglar anlatımı canlandırır. Taslak yazılıp düzeltilir."
q, t = yapici(K, ILKE, "hikâye edici metin", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["üç kare"], "V01", "", "<b>Üç karelik hikâyede düğüm bölümü hangi olayla oluşur?</b>",
  ["Zeynep'in merdiveni kuramaması ve kedinin daha yukarı tırmanması", "Kedinin ağaçta görülmesi", "İtfaiyecinin kediyi indirmesi", "Zeynep'in bahçeye çıkması"], "Sorun büyüyor.",
  {"B": "Serim.", "C": "Çözüm.", "D": "Serim."}, "K1 düğüm"))
S.append(q("O", ["olay dağı"], "V02", "", "<b>Olay örgüsü dağının tepe noktası hikâyenin hangi anını temsil eder?</b>",
  ["Merak ve gerilimin en yüksek olduğu doruk noktasını", "Kişilerin tanıtıldığı başlangıcı", "Hikâyenin bittiği son cümleyi", "Başlığın yazıldığı yeri"], "Doruk.",
  {"B": "Başlangıç.", "C": "Son.", "D": "İlgisiz."}, "K2 doruk noktası"))
S.append(q("Z", ["iki panel"], "V03", "", "<b>İki panel hikâye türü bakımından karşılaştırıldığında hangisi doğrudur?</b>",
  ["Soldaki gerçekçi, sağdaki olağanüstü ögeler içeren hayalî bir hikâyeye uygundur.", "İkisi de gerçekçi hikâyedir.", "Soldaki hayalî, sağdaki gerçekçidir.", "İkisi de bilgilendirici metindir."], "Konuşan ağaç.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K3 gerçekçi-hayalî"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrencilerin en az eksik bıraktığı öge zamandır.", "En çok eksik bırakılan bölüm çözümdür.", "Mekânı eksik bırakanlar, düğümü eksik bırakanlardan fazladır.", "Kahraman tanıtımını eksik bırakan öğrenci sayısı 2'dir."], "Kahraman 2.",
  {"B": "11.", "C": "5>4.", "D": "2."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["zarlar"], "V05", "\"Can'ın attığı zarlarda kale, anahtar ve harita geldi.\"", "<b>Bu üç simgeyle kurulabilecek en uygun hikâye düğümü hangisidir?</b>",
  ["Eski bir kalede bulunan haritadaki gizli odanın anahtarının kaybolması", "Roketle Mars'a giden bir astronotun yolculuğu", "Yağmurlu bir günde evde kalan bir kedi", "Okulda yapılan bir matematik sınavı"], "Kale-anahtar-harita.",
  {"B": "Roket.", "C": "Kedi, bulut.", "D": "Yok."}, "K5 simgeden düğüm"))
S.append(q("Z", ["pasta"], "V06", "", "<b>Grafiğe göre sınıftaki hikâyelerle ilgili hangisi doğrudur?</b>",
  ["Hikâyeler en çok, olayların kahramanın kendi ağzından anlatıldığı birinci kişili anlatıcıyla yazılmıştır.", "Her şeyi bilen anlatıcı en çok tercih edilendir.", "Üçüncü kişili anlatıcı hiç kullanılmamıştır.", "Anlatıcı türleri eşit dağılmıştır."], "%45.",
  {"B": "%20.", "C": "%55.", "D": "Değil."}, "K6 pasta anlatıcı", tur="grafikli"))
S.append(q("K", ["harita"], "V07", "", "<b>Hikâye haritası formundaki şimşek simgeli kutuya hangisi yazılmalıdır?</b>",
  ["Kahramanın karşılaştığı sorun", "Hikâyenin geçtiği şehir", "Kahramanın adı ve yaşı", "Olayın gerçekleştiği yıl"], "Düğüm.",
  {"B": "Mekân.", "C": "Şahıs.", "D": "Zaman."}, "K7 form-öge"))
S.append(q("O", ["gerilim"], "V08", "", "<b>Grafiğe göre bu hikâyenin yapısıyla ilgili hangisi söylenebilir?</b>",
  ["Gerilim 4. bölümde doruğa ulaşmış, 5. bölümde çözümle birlikte düşmüştür.", "Gerilim en yüksek 1. bölümdedir.", "Gerilim hikâye boyunca hep aynıdır.", "Hikâye çözümsüz bitmiştir."], "9→3.",
  {"B": "2.", "C": "Değişir.", "D": "Düşüş çözüm."}, "K8 gerilim eğrisi", tur="grafikli"))
S.append(q("Z", ["kartlar"], "V09", "\"Hikâyemiz, yıldızlı bir gecede, dünyadan binlerce kilometre uzaktaki bir istasyonda geçiyor.\"\n\nI. Zaman: yıldızlı gece\nII. Mekân: uzay istasyonu\nIII. Mekân: sahil", "<b>Bu girişte görseldeki kartlardan hangileri kullanılmıştır?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "Sahil yok.",
  {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K9 öncüllü zaman-mekân"))
S.append(q("K", ["hayal"], "V10", "", "<b>Elif'in düşünce balonundaki görüntüyle başlayan bir hikâyenin serimine en uygun cümle hangisidir?</b>",
  ["Ay ışığının ağaçları gümüşe boyadığı bir gece, kamp ateşinin başında üç arkadaş oturuyordu.", "Sonunda herkes evine döndü ve mutlu oldu.", "Kamp çadırları naylondan yapılır.", "Ormanların korunması gerektiğini düşünüyorum."], "Kişi-yer-zaman.",
  {"B": "Çözüm.", "C": "Bilgi.", "D": "Görüş."}, "K10 serim cümlesi"))
S.append(q("O", ["karakter"], "V11", "", "<b>Karakter kartlarının altındaki boş bantlara özellik yazmanın hikâyeye katkısı hangisidir?</b>",
  ["Kahramanların kişiliğini belirgin kılarak davranışlarını inandırıcı yapmak", "Hikâyeyi kısaltmak", "Mekânı betimlemek", "Hikâyenin başlığını bulmak"], "Karakterizasyon.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 karakter özellikleri"))
S.append(q("Z", ["gruplu"], "V12", "", "<b>Grafiğe göre ilk taslaktan son taslağa en çok gelişen ölçüt hangisidir?</b>",
  ["Kurgu ve yazım-noktalama (3'er puan)", "Zaman-mekân uyumu (3 puan)", "Akıcılık (4 puan)", "Hiçbiri gelişmemiştir."], "5→8, 4→7.",
  {"B": "+2.", "C": "+2.", "D": "Gelişti."}, "K12 gruplu gelişim", tur="grafikli"))
S.append(q("K", ["sıralama"], "V13", "\"Emre, yaz tatilinde köydeki dedesini ziyarete gidiyordu.\"", "<b>Bu hikâyeye uygun olarak karışık kareler hangi sırayla dizilmelidir?</b>",
  ["2 – 1 – 4 – 3", "1 – 2 – 3 – 4", "3 – 4 – 1 – 2", "4 – 3 – 2 – 1"], "Valiz, otobüs, varış, buluşma.",
  {"B": "Valizden önce otobüs.", "C": "Ters.", "D": "Ters."}, "K13 olay sırası"))
S.append(t("O", ["anlatıcı"], "\"Kapıyı açtığımda karşımda yıllardır görmediğim arkadaşım duruyordu.\"\n\n<b>Bu cümleyi üçüncü kişili anlatıcıyla yeniden yazan seçenek hangisidir?</b>",
  ["Ali kapıyı açtığında karşısında yıllardır görmediği arkadaşı duruyordu.", "Kapıyı açtığımızda karşımızda arkadaşımız duruyordu.", "Kapıyı açtığında karşında arkadaşın duruyordu.", "Kapıyı açtım, arkadaşım geldi."], "O.",
  {"B": "1. çoğul.", "C": "2. kişi.", "D": "1. kişi."}, "K14 anlatıcı dönüştürme"))
S.append(t("Z", ["diyalog"], "<b>Hikâyede diyalog kullanmanın en önemli katkısı hangisidir?</b>",
  ["Kişileri konuşturarak anlatımı canlı ve inandırıcı kılmak", "Hikâyeyi bilgilendirici metne dönüştürmek", "Olay örgüsünü ortadan kaldırmak", "Mekânı gereksiz kılmak"], "Canlılık.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K15 diyalog işlevi"))
S.append(t("K", ["olumsuz"], "<b>Hikâye edici metin yazarken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Düğümü çözümsüz bırakıp olayları neden-sonuç ilişkisi kurmadan sıralamak", "Kişi, yer ve zamanı tanıtmak", "Merak uyandıran bir sorun oluşturmak", "Betimlemelerle anlatımı canlandırmak"], "Kopuk.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["çözüm"], "\"Serim: Defne, okul gezisinde müzede gruptan ayrıldı. Düğüm: Koridorlarda yolunu kaybetti ve telefonunun şarjı bitti.\"\n\n<b>Bu hikâye için en uygun ve inandırıcı çözüm hangisidir?</b>",
  ["Defne, danışma masasındaki görevliye durumu anlattı; görevli anons yaptırarak öğretmenine ulaştı.", "Defne bir anda kuşa dönüşüp uçarak okula gitti.", "Müze yok oldu.", "Hikâye burada biter, Defne hâlâ kayıptır."], "Gerçekçi çözüm.",
  {"B": "Tür uyumsuz.", "C": "Anlamsız.", "D": "Çözümsüz."}, "K17 inandırıcı çözüm"))
S.append(t("Z", ["betimleme"], "<b>Hikâyede mekânı en canlı betimleyen cümle hangisidir?</b>",
  ["Rüzgârın uğuldadığı eski konağın tozlu merdivenleri, her adımda gıcırdıyordu.", "Konak eskiydi.", "Konağın üç katı vardı.", "Konağa gittik."], "Duyusal.",
  {"B": "Yalın.", "C": "Bilgi.", "D": "Olay."}, "K18 betimleme gücü"))
S.append(t("K", ["başlık"], "\"Kaybolan köpeğini günlerce arayan Kerem, sonunda onu barınakta bulur; köpeğin boynundaki tasma sayesinde tanınır.\"\n\n<b>Bu hikâyeye merak uyandıran en uygun başlık hangisidir?</b>",
  ["Tasmadaki İpucu", "Köpekler", "Barınak Kuralları", "Kerem'in Okulu"], "Merak.",
  {"B": "Genel.", "C": "İlgisiz.", "D": "İlgisiz."}, "K19 başlık"))
S.append(t("O", ["uzun şıklı"], "<b>Hikâye yazacak bir öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Kahramanları, mekânı, zamanı ve anlatıcıyı belirler; serimde bunları tanıtıp düğümde merak uyandıran bir sorun kurar; olayları neden-sonuç ilişkisiyle doruğa taşıyıp inandırıcı bir çözüme bağlar; betimleme ve diyaloglarla anlatımı canlandırır, taslağını okuyup düzeltir.", "Yalnızca sonu yazar.", "Olayları rastgele sıralar.", "Kişi ve mekân belirlemeden yazar."], "Süreç.",
  {"B": "Eksik.", "C": "Kopuk.", "D": "Eksik."}, "K20 hikâye yazma süreci"))
O = []
O.append(om("K", "V14", [("a", "Kendi tasarladığınız bir hikâye için tablodaki beş ögeyi doldurunuz.", "Uygun", 8), ("b", "Hikâyenizin düğümünü bir cümleyle yazınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Kapak resmine uygun bir hikâye başlığı yazınız.", "Uygun", 4), ("b", "Bu hikâyenin serim bölümünü yazınız (en az üç cümle).", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V01", [("a", "Üç kareyi serim, düğüm ve çözüm olarak birer cümleyle anlatınız.", "Uygun", 9), ("b", "Hikâyeye uygun bir başlık yazınız.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V04", [("a", "En çok eksik bırakılan iki ögeyi sayılarıyla yazınız.", "Çözüm 11, zaman 8", 5), ("b", "Çözümün eksik kalmasının hikâyeye etkisini açıklayınız.", "Merak giderilmez, eksik kalır", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Beklenmedik bir misafir\" başlıklı bir hikâye yazınız. Hikâyenizde serim, düğüm ve çözüm bölümleri açıkça bulunsun; kahraman, mekân ve zamanı tanıtınız, en az bir diyalog ve bir betimleme kullanınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Serim-düğüm-çözüm (18); kişi-yer-zaman (10); diyalog ve betimleme (12); yazım ve akıcılık (13).", "Metin yok.",
  puan=53, beklenen="Üç bölümlü, diyalog ve betimleme içeren hikâye.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_3", "Hikâye edici metin", S, O, kok)
