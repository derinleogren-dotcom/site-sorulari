from s6_1_1_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V03", bant={0: "Geçen yıl", 1: "Bu yıl"})
S.append(Q("Görselde okul futbol takımının geçen yılki ve bu yılki durumundan birer an gösterilmiştir. Bu yıl Defne'nin kolunda kaptanlık bandı (sarı bant) vardır ve yanında takıma yeni katılan bir öğrenci bulunmaktadır. Antrenör bu yılki görselde görünmese de takımı çalıştırmayı sürdürmektedir.\n\nGörsele göre bu takımla ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Takımın bütün üyeleri bu yıl değişmiştir.", "Takımda antrenörlük rolü kaldırılmıştır.", "Takıma bu yıl hiç yeni üye katılmamıştır.", "Takımın üyeleri ve üyelerin rolleri bir yıl içinde değişmiştir."], "D", "orta", "Tip4c", "görselli + değişim", "resim", f"gorseller/{T}_01.svg", "c",
           "Gruplara yeni üyeler katılır, üyelerin rolleri de zamanla değişir.", "Defne takımda kalmış ama rolü oyunculuktan kaptanlığa genişlemiştir; takıma da yeni bir öğrenci katılmıştır. Cevap D.",
           {"A": "Defne iki yılda da takımdadır.", "B": "Görselden antrenörlüğün kaldırıldığı anlaşılmaz; yalnızca o an antrenör görünmemektedir.", "C": "Yanında yeni bir oyuncu vardır."}, cizim=cz("önce/sonra", "Defne oyuncu → kaptan (V03)")))

G[f"{T}_02"] = vv("V04", bant={0: "Geçmiş", 1: "Bugün", 2: "Gelecek"})
S.append(Q("Tabloda Zeynep'in geçmişte, bugün ve gelecekte dâhil olduğu ya da olmayı planladığı gruplar ✓ ile gösterilmiştir. Satırlardaki simgeler yukarıdan aşağıya aile, okul, futbol takımı ve hastaneyi göstermektedir.\n\nZeynep'in geçmişten geleceğe kadar dâhil olduğu grup aşağıdakilerden hangisidir?",
           ["Okul", "Aile", "Futbol takımı", "Hastane"], "B", "kolay", "Tip5c", "görselli + tablo okuma", "tablo", f"gorseller/{T}_02.svg", "c",
           "Aile grubu hayat boyu sürer.", "Yalnızca aile satırında üç sütunun hepsinde ✓ vardır. Cevap B.",
           {"A": "Okul gelecek sütununda işaretli değildir.", "C": "Futbol takımı yalnız bugün işaretlidir.", "D": "Hastane yalnız gelecekte işaretlidir."}, cizim=cz("tablo", "Zeynep geçmiş-bugün-gelecek (V04)")))

G[f"{T}_03"] = vv("V05", bant={0: "Üniversite", 1: "Hastane", 2: "Gönüllü kuruluş", 3: "Kendi ailesi"})
S.append(Q("Şemada Can ile gelecekte dâhil olabileceği dört grup kesik çizgilerle birbirine bağlanmıştır.\n\nCan şemadaki \"Kendi ailesi\" grubuna dâhil olduğunda aşağıdaki rollerden hangilerini kazanabilir?",
           ["Eş ve ebeveyn", "Torun ve kardeş", "Öğrenci ve gönüllü", "Doktor ve hemşire"], "A", "kolay", "Tip4a", "görselli + rol", "şema", f"gorseller/{T}_03.svg", "ç",
           "Kişi kendi ailesini kurduğunda eş ve ebeveyn rollerini kazanır.", "Evlenen kişi eş olur, çocuk sahibi olunca ebeveyn olur. Cevap A.",
           {"B": "Torunluk ve kardeşlik doğuştan kazanılır.", "C": "Bunlar üniversite ve gönüllü kuruluşla ilgilidir.", "D": "Bunlar hastane grubuyla ilgilidir."}, cizim=cz("şema", "Can'ın gelecekteki grupları (V05)")))

G[f"{T}_04"] = vv("V06", isaret=N6)
S.append(Q("Görselde altı meslek grubundan birer kişi numaralandırılmıştır.\n\nNumaralı kişilerden hangi ikisinin mesleği doğrudan insanların sağlığını ve can güvenliğini korumakla ilgilidir?",
           ["2 ve 4", "3 ve 6", "1 ve 5", "1 ve 3"], "C", "orta", "Tip4b", "görselli + listeleme", "resim", f"gorseller/{T}_04.svg", "b",
           "Meslek grupları farklı toplumsal ihtiyaçları karşılar.", "1 numaralı doktor hastaları tedavi eder; 5 numaralı itfaiyeci yangın ve afetlerde insanları kurtarır. Cevap C.",
           {"A": "Bilim insanı ve çiftçidir.", "B": "Öğretmen ve esnaftır.", "D": "3 numara öğretmendir."}, cizim=cz("kartlar", "Altı meslek (V06)")))

G[f"{T}_05"] = vv("V12", isaret=N4, bant={0: "Aile", 1: "Okul", 2: "Futbol takımı", 3: "İzci grubu"})
S.append(Q("Görselde Emre'nin dâhil olduğu dört grup numaralandırılmıştır. Emre gelecek yıl izci grubunda ekip başı olmak istemektedir.\n\nEmre ekip başı olursa hangi numaralı gruptaki rolü değişir?",
           ["1", "2", "3", "4"], "D", "kolay", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_05.svg", "a",
           "Kişinin rolü, o gruptaki yeni görevlerle değişir.", "Ekip başılık izci grubundaki bir roldür; izci grubu 4 numarayla gösterilmiştir. Cevap D.",
           {"A": "1 numara ailedir.", "B": "2 numara okuldur.", "C": "3 numara futbol takımıdır."}, cizim=cz("2×2", "Emre'nin grupları (V12)")))

G[f"{T}_06"] = sutun_grafik("Tuna'nın dâhil olduğu grup sayısı", ["1. sınıf", "3. sınıf", "5. sınıf", "6. sınıf"], [3, 4, 5, 6], eksen="Grup sayısı", ymax=8, adim=2, deger_yaz=True)
S.append(Q("Grafikte Tuna'nın farklı sınıflardayken dâhil olduğu grup sayısı verilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Okul yılları ilerledikçe Tuna'nın grup sayısı artmıştır.", "Tuna 1. sınıfta hiçbir gruba dâhil değildir.", "Tuna'nın grup sayısı her yıl iki katına çıkmıştır.", "Tuna 6. sınıfta bazı gruplarından ayrılmıştır."], "A", "kolay", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_06.svg", "c",
           "Yaş ve eğitim ilerledikçe dâhil olunan grup sayısı genellikle artar.", "Grup sayısı 3, 4, 5, 6 diye düzenli olarak artmıştır. Cevap A.",
           {"B": "1. sınıfta 3 gruba dâhildir.", "C": "Her seferinde yalnızca 1 artmıştır.", "D": "6. sınıfta sayı artmıştır; ayrılık görülmez."}, cizim=cz("sütun grafiği", "3-4-5-6", "kod (svg)")))

S.append(Q("Aşağıda bazı roller verilmiştir:\n\nI. Kız evlat\nII. Torun\nIII. Sınıf başkanı\n\nBu rollerden hangileri doğuştan kazanılır?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + sınıflama", "metin", None, "b",
           "Aile içindeki bazı roller doğuştan, diğer gruplardaki roller sonradan kazanılır.", "Kız evlat ve torun rolleri kişi doğduğunda kazanılır. Sınıf başkanlığı seçimle sonradan kazanılır. Cevap B.",
           {"A": "Torunluk da doğuştandır.", "C": "Sınıf başkanlığı seçimle kazanılır.", "D": "Sınıf başkanlığı seçimle kazanılır."}))

S.append(Q("Kişi zaman içinde bazı gruplardan ayrılabilir.\n\nAşağıdakilerden hangisi kişinin bir gruptan ayrılmasına örnek DEĞİLDİR?",
           ["Hasan Bey'in emekli olarak iş yerinden ayrılması", "Selin'in ortaokuldan mezun olması", "Kerem'in kardeşinin doğmasıyla ağabey olması", "Ece'nin yüzme takımını bırakması"], "C", "orta", "Tip3a", "olumsuz + örnek", "metin", None, "b",
           "Bir gruptan ayrılmak o gruptaki rolün sona ermesidir; yeni rol kazanmak ayrılma değildir.", "Kerem aile grubundan ayrılmamış, aynı grupta yeni bir rol (ağabey) kazanmıştır. Diğerlerinde bir gruptan ayrılma vardır. Cevap C.",
           {"A": "İş yerinden ayrılmıştır.", "B": "Ortaokul grubundan ayrılmıştır.", "D": "Yüzme takımından ayrılmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Defne", "Geçen yıl bir yüzme kursundaydım. Bu yıl okulun yüzme takımına seçildim.", dict(kiz=True, giysi=PAL[0], sac=2)),
                         ("Ali", "Geçen yıl kütüphane kulübünün üyesiydim. Bu yıl kulübün başkanı oldum.", dict(giysi=PAL[5], sac=1))])
S.append(Q("Görselde Defne ile Ali'nin konuşmaları verilmiştir.\n\nİki konuşmada da görülen ortak durum aşağıdakilerden hangisidir?",
           ["İlgi alanlarıyla ilgili gruplarda yeni roller kazanmışlardır.", "İkisi de okul dışındaki bütün gruplarından ayrılmıştır.", "İkisi de aynı kulübün üyesidir.", "İkisinin de rolleri bir yıl içinde hiç değişmemiştir."], "A", "orta", "Tip3h", "görselli + ortak nokta", "resim", f"gorseller/{T}_09.svg", "c",
           "İlgi alanlarındaki deneyim, aynı alanda yeni gruplara ve rollere yol açar.", "Defne yüzme kursundan okul takımına geçmiş, Ali kütüphane kulübünde üyelikten başkanlığa yükselmiştir. İkisi de ilgi alanlarıyla ilgili gruplarda yeni roller kazanmıştır. Cevap A.",
           {"B": "Defne'nin kursu okul dışındaydı; bütün gruplarından ayrıldığı söylenemez.", "C": "Biri yüzme takımında, öteki kütüphane kulübündedir.", "D": "İkisinin de rolü değişmiştir."}, cizim=cz("konuşma balonu", "Defne ve Ali", "kod (svg)")))

G[f"{T}_10"] = kartlar([("1 · Selin", "Kardeşim doğdu, abla oldum.", {}), ("2 · Bora", "Yeni bir okula geçtim, yeni sınıfımın öğrencisi oldum.", {}), ("3 · Ece", "Bu yıl on iki yaşıma girdim, saçlarımı kısa kestirdim.", {}), ("4 · Tuna", "Okul meclisine seçildim, sınıf temsilcisi oldum.", {})], sutun=2, numara=False, baslik="\"Değişen rollerim\" kartları")
S.append(Q("Öğretmen, öğrencilerden son bir yılda grup ya da rollerinde olan bir değişikliği karta yazmalarını istemiştir. Görselde dört öğrencinin kartı verilmiştir.\n\nHangi kartta öğretmenin isteğine uygun bir örnek yazılmamıştır?",
           ["1", "2", "3", "4"], "C", "orta", "Tip3d", "görselli + hata bulma", "kart", f"gorseller/{T}_10.svg", "b",
           "Rol değişikliği, kişinin bir gruptaki yerinin ve sorumluluklarının değişmesidir.", "Yaşın bir artması ve saç kestirmek, Ece'nin herhangi bir gruptaki rolünü değiştirmez. Diğer kartlarda yeni bir rol ya da grup vardır. Cevap C.",
           {"A": "Abla rolü kazanılmıştır.", "B": "Yeni bir okul grubuna katılmıştır.", "D": "Temsilcilik rolü kazanılmıştır."}, cizim=cz("kartlar", "Dört öğrenci kartı", "kod (svg)")))

G[f"{T}_11"] = karsilastir(("Dedemin gençliğinde mahalle", ["Komşular bayram hazırlığını birlikte yapar.", "Mahalle kahvesinde toplanılır.", "Sorunlar muhtarla yüz yüze konuşulur."]), ("Bugün yaşadığımız site", ["Site yönetimine üyeler seçilir.", "Komşular mesajlaşma grubunda haberleşir.", "Sorunlar site toplantısında konuşulur."]))
S.append(Q("Görselde Elif'in, dedesinin gençliğindeki mahalle yaşamıyla bugün yaşadıkları sitedeki yaşamı karşılaştırdığı bilgiler verilmiştir.\n\nBu karşılaştırmadan ulaşılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Komşuluk grubu bugün tamamen ortadan kalkmış, yerini hiçbir şey almamıştır.", "Toplumsal değişmeyle birlikte komşuluk grubunda yeni roller ve yollar ortaya çıkmıştır.", "Geçmişte komşular bayramlarda bile hiçbir zaman bir araya gelmezdi.", "Site yaşamında komşuların sorunları hiçbir toplantıda konuşulmamaktadır."], "B", "zor", "Tip5d", "görselli + karşılaştırma", "kart", f"gorseller/{T}_11.svg", "d",
           "Toplum değiştikçe gruplar ve gruplardaki roller de değişir.", "Komşuluk iki dönemde de vardır; ama bugün site yönetimi üyeliği, mesajlaşma grubu ve site toplantısı gibi yeni roller ve haberleşme yolları ortaya çıkmıştır. Cevap B.",
           {"A": "Sitede de komşuluk vardır.", "C": "Geçmişte bayram hazırlığı birlikte yapılırdı.", "D": "Sorunlar site toplantısında konuşulur."}, cizim=cz("karşılaştırma", "Mahalle ve site", "kod (svg)")))

S.append(Q("Hüseyin Bey gençliğinde daktilo tamircisiydi. Bilgisayarlar yaygınlaşınca daktilolar kullanılmaz oldu. Hüseyin Bey de kurslara katılarak bilgisayar onarmayı öğrendi ve bugün bir teknik serviste bilgisayar teknisyeni olarak çalışmaktadır.\n\nBu metinden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Teknoloji, kişilerin meslek gruplarını hiçbir zaman etkilemez.", "Kişi bir mesleği öğrendiğinde onu hayat boyu hiç değiştirmez.", "Kurslar yalnızca öğrenciler içindir; yetişkinler katılamaz.", "Teknolojik gelişmeler, kişilerin meslek gruplarını ve rollerini değiştirebilir."], "D", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "d",
           "Teknolojik ve toplumsal değişmeler meslek grupları ile rolleri de değiştirir.", "Daktiloların yerini bilgisayarların alması, Hüseyin Bey'in yeni şeyler öğrenip başka bir meslek grubuna geçmesine yol açmıştır. Cevap D.",
           {"A": "Metindeki örnek bunun tersini gösterir.", "B": "Hüseyin Bey mesleğini değiştirmiştir.", "C": "Hüseyin Bey yetişkinken kursa katılmıştır."}))

S.append(Q("Kemal Bey geçen ay emekli oldu. Aynı hafta oğlunun bir çocuğu dünyaya geldi. Kemal Bey artık sabahları torununu parka götürmektedir.\n\nKemal Bey ile ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Bir rolü sona ererken yeni bir rol kazanmıştır.", "Bütün rolleri aynı kalmıştır.", "Aile grubundan ayrılmıştır.", "İş yerindeki rolünü sürdürmektedir."], "A", "kolay", "Tip3b", "bağlam + çıkarım", "metin", None, "c",
           "Hayattaki olaylar bazı rolleri bitirir, yeni roller kazandırır.", "Emeklilikle çalışan rolü sona ermiş, torununun doğmasıyla dede rolünü kazanmıştır. Cevap A.",
           {"B": "Çalışan rolü bitmiş, dede rolü eklenmiştir.", "C": "Aile grubunda yeni rol kazanmıştır.", "D": "Emekli olmuştur."}))

S.append(Q("Aşağıdaki rol gruplarından hangisinde verilen rollerin tamamı sonradan kazanılan rollerdir?",
           ["Torun, eş, öğrenci", "Eş, öğretmen, kulüp başkanı", "Kız evlat, kulüp üyesi, kaptan", "Kardeş, torun, sınıf temsilcisi"], "B", "orta", "Tip2a", "bağlam + sınıflama", "metin", None, "b",
           "Evlat ve torun rolleri doğuştandır; eşlik, meslek ve seçimle gelen roller sonradan kazanılır.", "Eş (evlilikle), öğretmen (meslekle) ve kulüp başkanı (seçimle) sonradan kazanılan rollerdir. Diğer seçeneklerde doğuştan gelen roller vardır. Cevap B.",
           {"A": "Torunluk doğuştandır.", "C": "Kız evlatlık doğuştandır.", "D": "Torunluk doğuştandır."}))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
