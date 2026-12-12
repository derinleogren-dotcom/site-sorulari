from s6_1_1_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V05", bant={0: "Üniversite", 1: "Hastane", 2: "Gönüllü kuruluş", 3: "Kendi ailesi"})
S.append(Q("Şemada Can ile gelecekte dâhil olabileceği dört grup kesik çizgilerle birbirine bağlanmıştır.\n\nŞemaya göre Can'ın gelecekte üstlenebileceği roller aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["Üniversite öğrencisi, sağlık çalışanı, gönüllü, ebeveyn", "İlkokul öğrencisi, sağlık çalışanı, gönüllü, torun", "Üniversite öğrencisi, futbolcu, kaptan, ebeveyn", "İlkokul öğrencisi, hasta, gönüllü, kardeş"], "A", "orta", "Tip2a", "görselli + rol çıkarma", "şema", f"gorseller/{T}_01.svg", "ç",
           "Kişi gelecekte yükseköğrenim, meslek, gönüllülük ve kendi ailesini kurma gibi yollarla yeni roller üstlenebilir.", "Üniversitede öğrenci, hastanede sağlık çalışanı, gönüllü kuruluşta gönüllü, kendi ailesinde anne ya da baba (ebeveyn) olabilir. Cevap A.",
           {"B": "İlkokul geçmişte kalmıştır; torunluk gelecekte kazanılan bir rol değildir.", "C": "Şemada futbol takımı yoktur.", "D": "İlkokul ve kardeşlik şemadaki gelecek gruplarıyla ilgili değildir."}, cizim=cz("şema", "Can'ın gelecekteki grupları (V05)")))

G[f"{T}_02"] = vv("V01", bant=EVRE)
S.append(Q("Görsel, bir insanın hayat evrelerini ve her evreyi simgeleyen birer nesneyi göstermektedir.\n\nBu kişinin okul çağından yetişkinliğe geçerken grupları ve rollerinde aşağıdaki değişikliklerden hangisinin olması beklenir?",
           ["Aile grubundan ayrılıp hiçbir gruba dâhil olmaması", "Okuldaki öğrenci rolünü bırakıp bir meslek grubunda çalışması", "Oyun grubuna yeniden katılarak çocuk rolüne dönmesi", "Emekli olarak iş yerindeki görevinden ayrılması"], "B", "kolay", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_02.svg", "a",
           "Eğitim tamamlandığında meslek grubuna geçilir.", "Okul çantası öğrenciliği, kitaplar ise yetişkinlikteki meslek ve çalışma hayatını simgeler. Bu geçişte öğrencilik biter, çalışan rolü başlar. Cevap B.",
           {"A": "Aile grubu yetişkinlikte de sürer.", "C": "Çocukluk evresine dönülmez.", "D": "Emeklilik yaşlılık evresiyle ilgilidir."}, cizim=cz("zaman şeridi", "Hayat evreleri (V01)")))

G[f"{T}_03"] = vv("V06", isaret=N6)
S.append(Q("Görselde altı meslek grubundan birer kişi numaralandırılmıştır. Elif'in annesi yirmi yıldır tarlasında buğday ve sebze yetiştirmektedir; bu yıl köyün tarım kooperatifine başkan seçilmiştir.\n\nElif'in annesinin dâhil olduğu meslek grubu kaç numarayla gösterilmiştir?",
           ["1", "2", "4", "6"], "C", "kolay", "Tip4b", "görselli + eşleştirme", "resim", f"gorseller/{T}_03.svg", "b",
           "Kişi aynı meslek grubunda kalarak yeni görevler üstlenebilir.", "Tarlada ürün yetiştiren kişi çiftçidir; görseldeki 4 numaralı kişi kasketi, ekose gömleği ve çizmeleriyle çiftçidir. Kooperatif başkanlığı ise çiftçilerin oluşturduğu grupta seçimle kazanılan yeni bir roldür. Cevap C.",
           {"A": "1 numara steteskoplu doktordur.", "B": "2 numara laboratuvar önlüklü bilim insanıdır.", "D": "6 numara önlüklü esnaftır."}, cizim=cz("kartlar", "Altı meslek (V06)")))

G[f"{T}_04"] = vv("V08", isaret=N4)
S.append(Q("Görseldeki numaralı fotoğraflar bir ailenin yıllar içindeki hâlini sırasıyla göstermektedir.\n\n1 numaralı fotoğraftan 2 numaralı fotoğrafa geçerken anne ve babanın aile grubunda kazandığı yeni rol aşağıdakilerden hangisidir?",
           ["Dede ve nine olmak", "Eş olmak", "Kardeş olmak", "Anne ve baba olmak"], "D", "kolay", "Tip3b", "görselli + yeni rol", "resim", f"gorseller/{T}_04.svg", "c",
           "Aileye yeni bir üyenin katılması, diğer üyelere yeni roller kazandırır.", "2 numaralı fotoğrafta aileye bir çocuk katılmıştır. Eş olan iki kişi, çocuğun doğmasıyla anne ve baba rolünü de kazanmıştır. Cevap D.",
           {"A": "Dede ve nine olmak için torun gerekir.", "B": "Eş olmak 1 numaralı fotoğrafta zaten vardır.", "C": "Kardeşlik çocuklar arasındaki roldür."}, cizim=cz("4 fotoğraf", "Ailenin değişimi (V08)")))

G[f"{T}_05"] = vv("V12", isaret=N4, bant={0: "Aile", 1: "Okul", 2: "Futbol takımı", 3: "İzci grubu"})
S.append(Q("Görselde Emre'nin dâhil olduğu dört grup numaralandırılmıştır.\n\nEmre'nin bu gruplardaki rolleri 1'den 4'e doğru sırasıyla aşağıdakilerin hangisinde verilmiştir?",
           ["Öğrenci – evlat – izci – oyuncu", "Evlat – öğrenci – oyuncu – izci", "Evlat – oyuncu – öğrenci – izci", "Oyuncu – öğrenci – evlat – izci"], "B", "kolay", "Tip2c", "görselli + listeleme", "resim", f"gorseller/{T}_05.svg", "b",
           "Kişi her grupta o gruba uygun bir rol üstlenir.", "Ailede evlat (1), okulda öğrenci (2), futbol takımında oyuncu (3), izci grubunda izcidir (4). Cevap B.",
           {"A": "1 ile 2 ve 3 ile 4 yer değiştirmiştir.", "C": "Okul ile futbol takımındaki roller yer değiştirmiştir.", "D": "Aile ile futbol takımındaki roller yer değiştirmiştir."}, cizim=cz("2×2", "Emre'nin grupları (V12)")))

G[f"{T}_06"] = tablo_svg(["Grup", "1995 yılı", "2025 yılı"], [["Aile", "Evlat, ağabey", "Evlat, ağabey, baba"], ["Okul", "Öğrenci", "—"], ["Mahalle", "Komşu, mahalle takımında oyuncu", "Komşu, dernek üyesi"], ["Fabrika", "—", "Usta"]], genis=[220, 390, 390], ust="Murat Bey'in grupları ve rolleri")
S.append(Q("Tabloda Murat Bey'in 1995 ve 2025 yıllarındaki grupları ve rolleri verilmiştir.\n\nTabloya göre aşağıdakilerden hangisi söylenemez?",
           ["Murat Bey 2025'te okul grubunda yer almamaktadır.", "Murat Bey'in aile grubundaki rollerine yenisi eklenmiştir.", "Murat Bey 1995'te fabrikada usta olarak çalışmaktadır.", "Murat Bey'in mahalledeki rolleri zamanla değişmiştir."], "C", "orta", "Tip5c", "tablolu + karşılaştırma", "tablo", f"gorseller/{T}_06.svg", "c",
           "Zaman içinde bazı gruplardan ayrılınır, bazı gruplarda yeni roller kazanılır.", "Fabrika satırında 1995 sütunu boştur; Murat Bey fabrikaya sonradan girmiştir. Diğer yargılar tabloyla uyumludur. Cevap C.",
           {"A": "2025'te okul satırı boştur.", "B": "Aileye baba rolü eklenmiştir.", "D": "Mahalle takımındaki oyunculuğu bitmiş, dernek üyeliği eklenmiştir."}, kok_tipi="olumsuz", cizim=cz("tablo", "1995 – 2025", "kod (svg)")))

S.append(Q("Sevgi şöyle demiştir: \"Geçen yıl okul korosundaydım. Bu yıl koroyu bırakıp tiyatro kulübüne katıldım. Ayrıca sınıfımı temsil etmek için okul meclisine seçildim.\"\n\nSevgi'nin söylediklerine göre;\n\nI. Bir gruptan ayrılmıştır.\nII. Yeni gruplara katılmıştır.\nIII. Okulundan ayrılmıştır.\n\nyargılarından hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"], "C", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Aynı okulda kalarak bile grupları değiştirmek mümkündür.", "Sevgi koroyu bırakmıştır (I) ve tiyatro kulübü ile okul meclisine katılmıştır (II). Okulundan ayrılmamıştır (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "Sevgi aynı okuldadır."}))

S.append(Q("Öğretmen, öğrencilerden gelecekte dâhil olabilecekleri gruplarla ilgili birer önerme yazmalarını istemiştir.\n\nAşağıdaki öğrencilerden hangisinin yazdığı bu isteğe uygun DEĞİLDİR?",
           ["Kerem: \"Lisede bir bilim kulübüne katılabilirim.\"", "Zeynep: \"Geçen yıl okulun voleybol takımındaydım.\"", "Can: \"Büyüyünce bir gönüllü kuruluşta görev alabilirim.\"", "Elif: \"Üniversitede bir öğrenci topluluğuna üye olabilirim.\""], "B", "kolay", "Tip3a", "olumsuz + önerme", "metin", None, "ç",
           "Gelecekle ilgili önerme, olabilecek bir durumu anlatır.", "Zeynep geçmişte dâhil olduğu bir grubu anlatmaktadır; bu gelecekle ilgili bir önerme değildir. Cevap B.",
           {"A": "Gelecekteki bir gruptan söz eder.", "C": "Gelecekteki bir gruptan söz eder.", "D": "Gelecekteki bir gruptan söz eder."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Nine", "Ben çocukken köyümüzde okul yalnızca ilkokula kadardı. İlkokulu bitirince evde ve tarlada ailemize yardım ettim.", dict(kiz=True, yetiskin=True, gozluk=True, giysi=PAL[3])),
                         ("Elif", "Ben ortaokuldayım. Okulun robotik kulübündeyim. Liseden sonra üniversitede mühendislik okumak istiyorum.", dict(kiz=True, giysi=PAL[2], sac=2))])
S.append(Q("Görselde Elif ile ninesinin çocukluklarını anlattıkları konuşmalar verilmiştir.\n\nBu konuşmalardan ulaşılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["Ninesi ile Elif aynı okulda okumuştur.", "Robotik kulübü her dönemde vardı.", "Ninesi hiçbir gruba dâhil olmamıştır.", "Dönemin koşulları kişilerin dâhil olabileceği grupları etkiler."], "D", "zor", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_09.svg", "d",
           "Toplumdaki değişmeler (eğitim olanakları, teknoloji) insanların grup ve rollerini etkiler.", "Ninesinin döneminde köyde yalnızca ilkokul vardı ve o ailesine yardım etmiştir. Elif ise ortaokulda, robotik kulübünde ve üniversiteyi planlamaktadır. Eğitim ve teknoloji olanakları grupları değiştirmiştir. Cevap D.",
           {"A": "Biri köyde, öteki ortaokuldadır.", "B": "Ninesi böyle bir kulüpten söz etmez.", "C": "Ninesi aile ve okul gruplarına dâhildir."}, cizim=cz("konuşma balonu", "Nine ve Elif", "kod (svg)")))

G[f"{T}_10"] = akis([("07.30", "Evde kardeşini kahvaltıya hazırlar."), ("08.30", "Okulda derse katılır."), ("16.00", "Takımıyla antrenman yapar."), ("19.00", "Dedesiyle satranç oynar.")], yon='yatay')
S.append(Q("Görseldeki akışta Kerem'in bir gününde yaptığı işler saatleriyle verilmiştir.\n\nAkışa göre Kerem'in gün içinde üstlendiği roller sırasıyla aşağıdakilerin hangisinde verilmiştir?",
           ["Ağabey – öğrenci – oyuncu – torun", "Öğrenci – ağabey – torun – oyuncu", "Ağabey – oyuncu – öğrenci – torun", "Torun – öğrenci – oyuncu – ağabey"], "A", "orta", "Tip3g", "görselli + rol sıralama", "şema", f"gorseller/{T}_10.svg", "b",
           "Kişi bir gün içinde bile farklı gruplarda farklı roller üstlenir.", "Kardeşini hazırlarken ağabey, derste öğrenci, antrenmanda oyuncu, dedesiyle satranç oynarken torundur. Cevap A.",
           {"B": "İlk iki ve son iki rol yer değiştirmiştir.", "C": "Öğrenci ile oyuncu yer değiştirmiştir.", "D": "Ağabey ile torun yer değiştirmiştir."}, cizim=cz("akış", "Kerem'in günü", "kod (svg)")))

G[f"{T}_11"] = kartlar([("1", "Çocukluk", {}), ("2", "Okul çağı", {}), ("3", "Yetişkinlik", {}), ("4", "Yaşlılık", {})], sutun=4, numara=False, baslik="Hayat evreleri")
S.append(Q("Görseldeki kartlarda dört hayat evresi numaralandırılmıştır. Aşağıda ise bu evrelerde dâhil olunabilecek gruplardan birer örnek harflerle verilmiştir.\n\na) Emekliler derneği\nb) Mahalledeki oyun arkadaşları\nc) İş yerindeki çalışma arkadaşları\nd) Ortaokul öğrencileri\n\nEvreler ile en uygun gruplar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-d, 2-b, 3-c, 4-a", "1-b, 2-c, 3-d, 4-a", "1-b, 2-d, 3-c, 4-a", "1-b, 2-d, 3-a, 4-c"], "C", "kolay", "Tip2b", "görselli + eşleştirme", "kart", f"gorseller/{T}_11.svg", "b",
           "Her hayat evresine özgü gruplar vardır.", "Çocuklukta oyun arkadaşları (b), okul çağında ortaokul (d), yetişkinlikte iş yeri (c), yaşlılıkta emekliler derneği (a) en uygun eşleştirmedir. Cevap C.",
           {"A": "Çocukluk ile okul çağı yer değiştirmiştir.", "B": "Okul çağı ile yetişkinlik grupları kaymıştır.", "D": "Yetişkinlik ile yaşlılık yer değiştirmiştir."}, cizim=cz("kartlar", "Dört evre", "kod (svg)")))

S.append(Q("Mehmet Bey Rize'de çay üreticisiydi ve köyündeki çay kooperatifinin üyesiydi. Çocuklarının eğitimi için ailesiyle İstanbul'a göç etti. İstanbul'da bir fabrikada çalışmaya başladı, aynı zamanda Rizelilerin kurduğu bir hemşehri derneğine üye oldu.\n\nMetne göre göçün Mehmet Bey'in grupları üzerindeki etkisi aşağıdakilerden hangisidir?",
           ["Bütün gruplarından ayrılıp hiçbir yeni gruba katılmamıştır.", "Gruplarında hiçbir değişiklik olmadan hayatını sürdürmüştür.", "Yalnızca aile grubundan ayrılarak yeni bir aile kurmuştur.", "Bazı gruplarından ayrılmış, yeni gruplara katılmıştır."], "D", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Göç, kişinin grup ve rollerini değiştiren önemli bir etkendir.", "Göçle Mehmet Bey kooperatiften ve çay üreticiliğinden ayrılmış; fabrika çalışanlarına ve hemşehri derneğine katılmıştır. Ailesiyle birlikte göç ettiği için aile grubu sürmektedir. Cevap D.",
           {"A": "Fabrikaya ve derneğe katılmıştır.", "B": "Kooperatiften ayrılmıştır.", "C": "Ailesiyle birlikte göç etmiştir."}))

G[f"{T}_13"] = sutun_grafik("Emekliler derneğinin üye sayısı", ["2010", "2015", "2020", "2025"], [40, 65, 90, 120], eksen="Üye sayısı", ymax=140, adim=20, deger_yaz=True)
S.append(Q("Grafikte bir ilçedeki emekliler derneğinin yıllara göre üye sayısı verilmiştir. Bu derneğe yalnızca emekli olan kişiler üye olabilmektedir.\n\nGrafikten çıkarılabilecek en doğru yargı aşağıdakilerden hangisidir?",
           ["Emekliler hiçbir gruba dâhil olmak istememektedir.", "Emekli olduktan sonra yeni bir gruba katılan kişi sayısı artmıştır.", "Derneğin üye sayısı her beş yılda iki katına çıkmıştır.", "Dernek üyelerinin çoğu hâlâ iş yerlerinde çalışmaktadır."], "B", "orta", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "d",
           "Emeklilik bir rolün sona ermesidir; kişi yeni gruplara katılarak yeni roller üstlenebilir.", "Üye sayısı 40'tan 120'ye çıkmıştır. Derneğe yalnızca emekliler üye olabildiğine göre emeklilikten sonra yeni bir gruba katılanlar artmıştır. Cevap B.",
           {"A": "Üye sayısının artması bunun tersini gösterir.", "C": "40'tan 65'e çıkış iki kat değildir.", "D": "Üyeler emeklidir, iş yerlerinde çalışmamaktadır."}, cizim=cz("sütun grafiği", "40-65-90-120", "kod (svg)")))

S.append(Q("Defne ileride bir hayvan koruma derneğinde gönüllü olarak çalışmak istemektedir.\n\nDefne'nin bu amacına ulaşmak için şimdiden yapabileceği en uygun davranış aşağıdakilerden hangisidir?",
           ["Okulundaki doğa ve hayvan sevgisi kulübüne katılmak", "Okuldaki bütün kulüplerden ayrılmak", "Gönüllülükle ilgili hiçbir bilgi edinmemek", "Bu kararı yalnızca yetişkin olunca düşünmek"], "A", "kolay", "Tip3k", "bağlam + karar", "metin", None, "ç",
           "Bugünkü grup ve rollerimiz, gelecekte dâhil olacağımız grupları hazırlayabilir.", "Okuldaki doğa ve hayvan sevgisi kulübü, Defne'nin ilgi alanında deneyim kazanmasını sağlar ve onu gelecekteki gönüllülüğe hazırlar. Cevap A.",
           {"B": "Kulüplerden ayrılmak deneyim kazanmasını engeller.", "C": "Bilgi edinmek hazırlığın parçasıdır.", "D": "Hazırlığa şimdiden başlanabilir."}))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
