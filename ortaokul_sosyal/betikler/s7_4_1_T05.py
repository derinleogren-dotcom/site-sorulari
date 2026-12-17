from s7_4_1_ortak import *
G = {}; S = []; T = "T05"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = v01()
S.append(Q("Görselde seçim günü oy kullanmak için sıraya girmiş bir anne, bir dede ve bir nine ile oy kabini ve sandık gösterilmiştir.\n\nGörseldeki seçmenlerin farklı yaş ve cinsiyetten olmasıyla aşağıdaki seçim ilkelerinden hangisi vurgulanmaktadır?",
    ["Genel oy: Belirli yaşa gelen bütün vatandaşlar oy kullanabilir.", "Gizli oy: Oy kimseye gösterilmeden kullanılır.", "Açık sayım: Oylar herkesin önünde sayılır.", "Serbest seçim: Seçmen baskı altında kalmadan oy verir."], "A", "orta", "Tip4b", "görselli + ilke", "resim", g(1), "a",
    "Genel oy ilkesine göre belirli yaşa gelen her vatandaş, cinsiyet ve servet ayrımı olmadan oy kullanır.", "Farklı yaş ve cinsiyetten seçmenlerin birlikte oy kullanması genel oy ilkesini gösterir. Cevap A.",
    {"B": "Gizli oy kabinle ilgilidir; kişilerin farklılığıyla ilgili değildir.", "C": "Görselde sayım yoktur.", "D": "Serbestlik kişilerin farklılığıyla gösterilmez."}, cizim=cz("sahne", "Sandık başı (V01)")))

G[f"{T}_02"] = v03()
S.append(Q("Kartlarda numaralarla şu simgeler gösterilmiştir: 1 Anayasa kitabı, 2 terazi, 3 adliye binası.\n\nTBMM'nin çıkardığı bütün kanunların uymak zorunda olduğu en üst hukuk kuralları hangi numaralı kartta temsil edilmiştir?",
    ["1", "2", "3", "2 ve 3"], "A", "kolay", "Tip2a", "görselli + kavram eşleştirme", "kart", g(2), "a",
    "Anayasa, devletin temel kanunudur; hiçbir kanun anayasaya aykırı olamaz.", "Kanunların uymak zorunda olduğu en üst kurallar anayasadır; 1 numaralı kartta gösterilmiştir. Cevap A.",
    {"B": "Terazi adaletin simgesidir.", "C": "Adliye, yargılamanın yapıldığı yerdir.", "D": "İkisi de anayasayı temsil etmez."}, cizim=cz("kartlar", "Hukuk simgeleri (V03)")))

G[f"{T}_03"] = v06()
S.append(Q("Kartlarda numaralarla şu simgeler gösterilmiştir: 1 okul, 2 hastane, 3 gazete, 4 otobüs, 5 ev, 6 seçim sandığı.\n\n\"Herkes, yurt içinde dilediği yere seyahat edebilir.\" özgürlüğünü temsil eden kart hangisidir?",
    ["4", "1", "3", "5"], "A", "kolay", "Tip2b", "görselli + hak eşleştirme", "kart", g(3), "a",
    "Yerleşme ve seyahat özgürlüğü temel hak ve özgürlüklerdendir.", "Dilediği yere gitme, otobüsle temsil edilen seyahat özgürlüğüdür. Cevap A.",
    {"B": "Okul eğitim hakkıdır.", "C": "Gazete basın özgürlüğüdür.", "D": "Ev mülkiyet hakkı ve konut dokunulmazlığıdır."}, cizim=cz("kartlar", "Hak kartları (V06)")))

G[f"{T}_04"] = v07("Hukuk devleti")
S.append(Q("Kavram haritasının merkezinde Türk bayrağı, çevresinde seçim sandığı, terazi, hastane, cami-kilise-havra ve kitap simgeleri vardır. Bir öğrenci sağ alttaki boş kutuya \"Hukuk devleti\" yazmıştır. Öğretmen, bu niteliğin haritada zaten bir simgeyle temsil edildiğini söylemiştir.\n\nÖğretmenin kastettiği simge ve boş kutuya yazılabilecek doğru bir nitelik aşağıdakilerden hangisinde birlikte verilmiştir?",
    ["Terazi – Atatürk milliyetçiliğine bağlı", "Hastane – Sosyal devlet", "Seçim sandığı – Laik devlet", "Kitap – Demokratik devlet"], "A", "zor", "Tip2i", "görselli + uzun şıklı değerlendirme", "kavram haritası", g(4), "b",
    "Anayasa'nın 2. maddesinde sayılan nitelikler arasında Atatürk milliyetçiliğine bağlılık da vardır.", "Hukuk devleti terazi ile temsil edilir. Boş kutuya haritada olmayan bir nitelik, örneğin Atatürk milliyetçiliğine bağlılık yazılabilir. Cevap A.",
    {"B": "Hastane sosyal devlettir ve haritada zaten vardır.", "C": "Sandık demokrasiyi temsil eder; laiklik haritada vardır.", "D": "Demokratik devlet haritada sandıkla temsil edilir."}, cizim=cz("kavram haritası", "Nitelikler haritası (V07)")))

G[f"{T}_05"] = v11()
S.append(Q("Grafikte öğrencilerin hazırlamak istediği panonun konusu simgelerle gösterilmiştir: seçim sandığı (demokratik devlet) 10, terazi (hukuk devleti) 8, hastane (sosyal devlet) 6, cami-kilise-havra (laik devlet) 5, kitap (anayasa) 3.\n\nÖğretmen, en az tercih edilen iki konunun tek bir panoda birleştirilmesine karar vermiştir. Bu panoda kaç öğrenci çalışacaktır?",
    ["8", "9", "11", "13"], "A", "orta", "Tip5a", "grafikli + karar", "grafik", g(5), "a",
    "Grafikten en küçük değerler belirlenerek işlem yapılır.", "En az tercih edilenler kitap (3) ve ibadethanelerdir (5). 3 + 5 = 8. Cevap A.",
    {"B": "Kitap ve hastane toplamıdır (3 + 6).", "C": "Laiklik ve hastane toplamıdır (5 + 6).", "D": "Kitap ve sandık toplamıdır (3 + 10)."}, cizim=cz("sütun grafik", "Pano tercihi (V11)")))

G[f"{T}_06"] = v12h(("Nitelik", "Örnek uygulama"), {(0, 0): "Demokratik devlet", (0, 1): "Basın özgürlüğü", (1, 0): "Hukuk devleti", (1, 1): "Hâkim güvencesi", (2, 0): "Sosyal devlet", (2, 1): "Seçme hakkı", (3, 0): "Laik devlet", (3, 1): "İbadete zorlanmama"})
S.append(Q("Tabloda Türkiye Cumhuriyeti'nin niteliklerine birer örnek uygulama yazılmıştır. Satırlardan birindeki örnek uygulama niteliğe uygun değildir.\n\nYanlış yazılan örnek hangi satırdadır?",
    ["Sosyal devlet satırında", "Demokratik devlet satırında", "Hukuk devleti satırında", "Laik devlet satırında"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", g(6), "b",
    "Her nitelik kendine özgü uygulamalarla tanınır.", "Seçme hakkı demokratik devletin örneğidir; sosyal devlete sağlık, eğitim, sosyal yardım örnek verilmelidir. Cevap A.",
    {"B": "Basın özgürlüğü demokrasi örneğidir.", "C": "Hâkim güvencesi bağımsız yargının, yani hukuk devletinin örneğidir.", "D": "Kimsenin ibadete zorlanamaması laikliğin örneğidir."}, cizim=cz("tablo", "Nitelik tablosu (V12)")))

S.append(Q("Demokratik, laik, sosyal ve hukuk devleti niteliklerinin her biri bir anahtar kavramla eşleştirilmiştir:\n\nI. Demokratik devlet – Millî egemenlik\nII. Laik devlet – Din ve vicdan özgürlüğü\nIII. Sosyal devlet – Bağımsız yargı\n\nBu eşleştirmelerden hangileri doğrudur?",
    ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + eşleştirme", "metin", None, "b",
    "Her nitelik bir temel kavramla özetlenebilir.", "I ve II doğrudur. Bağımsız yargı hukuk devletinin kavramıdır; III yanlıştır. Cevap B.",
    {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Devletin, vatandaşlarının insanca yaşaması için sağlık, eğitim, barınma ve çalışma gibi alanlarda gerekli tedbirleri almasına ne ad verilir?",
    ["Sosyal devlet", "Hukuk devleti", "Laik devlet", "Üniter devlet"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
    "Sosyal devlet, toplumda refahı ve dengeyi sağlamayı amaçlar.", "Vatandaşların insanca yaşaması için tedbir alınması sosyal devlet niteliğidir. Cevap A.",
    {"B": "Hukuk devleti hukukun üstünlüğüdür.", "C": "Laiklik din ve vicdan özgürlüğüdür.", "D": "Üniter devlet tek merkezden yönetilen bütünlüktür."}))

G[f"{T}_09"] = karsilastir(("Laik devlette", ["Devlet bütün inançlara eşit uzaklıktadır", "Kimse ibadete zorlanamaz", "Kanunlar akıl ve bilime dayanır"]), ("Laik olmayan devlette", ["Devlet bir inancı resmî kabul eder", "?", "Kanunlar din kurallarına dayanır"]))
S.append(Q("Görselde laik bir devletle laik olmayan bir devlet karşılaştırılmıştır. Sağ sütundaki bir madde boş bırakılmıştır.\n\nBoş bırakılan yere aşağıdakilerden hangisi yazılmalıdır?",
    ["Vatandaşlar belirli ibadetleri yapmaya zorlanabilir", "Herkes dilediği inanca sahip olabilir", "Bütün inançlar eşit kabul edilir", "Kanunlar akıl ve bilime dayanır"], "A", "orta", "Tip3l", "görselli + karşılaştırma", "şema", g(9), "b",
    "Karşılaştırmada karşı sütundaki madde, aynı konunun zıt durumunu anlatır.", "Laik devlette kimse ibadete zorlanamaz; laik olmayan devlette vatandaşlar ibadete zorlanabilir. Cevap A.",
    {"B": "Laik devletin özelliğidir.", "C": "Laik devletin özelliğidir.", "D": "Laik devletin özelliğidir."}, cizim=cz("karşılaştırma", "Laik/laik olmayan", "kod (svg)")))

G[f"{T}_10"] = balonlar([("Ömer", "Benim ailem farklı bir şehirden taşındı diye çocukları okula kaydedilmedi.", dict(kiz=False, giysi=PAL[1], sac=1))])
S.append(Q("Görselde Ömer'in anlattığı, hayalî bir ülkede yaşanan bir durum verilmiştir.\n\nBu durumda aşağıdakilerden hangisinin ihlal edildiği söylenebilir?",
    ["Eğitim hakkı ve kanun önünde eşitlik", "Seçme ve seçilme hakkı", "Din ve vicdan özgürlüğü", "Basın özgürlüğü"], "A", "orta", "Tip3q", "görselli + ihlal tespiti", "konuşma", g(10), "c",
    "Sosyal ve hukuk devletinde her çocuk, ayrım yapılmadan eğitim hakkından yararlanır.", "Çocukların okula kaydedilmemesi eğitim hakkının, taşındıkları yer nedeniyle ayrım yapılması eşitliğin ihlalidir. Cevap A.",
    {"B": "Durum seçimle ilgili değildir.", "C": "Durum inançla ilgili değildir.", "D": "Durum basınla ilgili değildir."}, cizim=cz("konuşma balonu", "Ömer'in anlattığı", "kod (svg)")))

G[f"{T}_11"] = daire_grafik("Bir belediyenin sosyal hizmet bütçesi", ["Engelli bakımı (%40)", "Burs (%25)", "Gıda yardımı (%20)", "Kreş (%15)"], [40, 25, 20, 15])
S.append(Q("Grafikte bir belediyenin sosyal hizmetler için ayırdığı bütçenin dağılımı gösterilmiştir. Toplam bütçe 1.000.000 TL'dir.\n\nBurs ve kreş hizmetleri için toplam kaç TL ayrılmıştır?",
    ["400.000", "150.000", "250.000", "600.000"], "A", "zor", "Tip5e", "grafikli + yüzde", "grafik", g(11), "a",
    "Yüzdeler toplam bütçe üzerinden tutara çevrilir.", "Burs %25 + kreş %15 = %40. 1.000.000 TL'nin %40'ı 400.000 TL'dir. Cevap A.",
    {"B": "Yalnız kreş payıdır.", "C": "Yalnız burs payıdır.", "D": "Kalan hizmetlerin payıdır."}, cizim=cz("daire grafik", "Bütçe", "kod (svg)")))

S.append(Q("\"Seçimle göreve gelen bir belediye başkanı, belediye arazisini kanunlara aykırı olarak bir yakınına satmıştır. Bunun üzerine dava açılmış ve mahkeme satışı iptal etmiştir.\"\n\nBu olayla ilgili aşağıdaki yorumlardan hangisi yapılabilir?",
    ["Seçimle göreve gelmek, yöneticiye kanunların dışında hareket etme hakkı vermez.", "Belediye başkanları halkın oyuyla seçilerek geldikleri için hiçbir mahkemede yargılanamaz.", "Mahkemenin seçilmiş bir yöneticinin işlemini iptal etmesi demokratik devlet anlayışına aykırıdır.", "Belediye arazileri, seçimi kazanan belediye başkanının kişisel malı olarak kabul edilir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam yorum", "metin", None, "c",
    "Hukuk devletinde seçilmiş yöneticiler de kanunlarla bağlıdır.", "Mahkemenin satışı iptal etmesi, seçilmiş yöneticilerin de kanunlara uymak zorunda olduğunu gösterir. Cevap A.",
    {"B": "Seçilmiş yöneticiler de yargılanabilir.", "C": "Karar hukuk devletinin gereğidir; demokrasiyle çelişmez.", "D": "Belediye arazileri kamuya aittir."}))

S.append(Q("Aşağıdakilerden hangisi Türkiye Cumhuriyeti'nin temel niteliklerinden biri değildir?",
    ["Teokratik devlet", "Demokratik devlet", "Sosyal devlet", "Hukuk devleti"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
    "Anayasa'nın 2. maddesi devletin niteliklerini sayar.", "Teokratik devlet din kurallarına göre yönetilen devlettir; laik Türkiye Cumhuriyeti'nin niteliği değildir. Cevap A.",
    {"B": "Anayasa'nın 2. maddesinde yer alır.", "C": "Anayasa'nın 2. maddesinde yer alır.", "D": "Anayasa'nın 2. maddesinde yer alır."}, kok_tipi="olumsuz"))

G[f"{T}_14"] = kartlar([("Proje 1", "Okulda öğrenci meclisi seçimi düzenlemek", {}), ("Proje 2", "Huzurevine ziyaret ve yardım kampanyası", {}), ("Proje 3", "Sınıf kurallarını birlikte yazıp herkesin uymasını sağlamak", {}), ("Proje 4", "Farklı inançlara saygı konulu afiş hazırlamak", {})], sutun=2, baslik="Okul projeleri")
S.append(Q("Kartlarda bir okulda öğrencilerin yürüteceği dört proje verilmiştir. Her proje Türkiye Cumhuriyeti'nin bir niteliğini okul hayatında yaşatmayı amaçlamaktadır.\n\nProjeler sırasıyla hangi niteliklerle eşleştirilmelidir?",
    ["Demokratik – Sosyal – Hukuk – Laik", "Demokratik – Hukuk – Sosyal – Laik", "Sosyal – Demokratik – Laik – Hukuk", "Hukuk – Sosyal – Demokratik – Laik"], "A", "orta", "Tip2e", "görselli + eşleştirme", "kart", g(14), "b",
    "Nitelikler okul hayatında da uygulanabilir.", "Öğrenci meclisi seçimi demokrasi, huzurevi yardımı sosyal devlet, herkesin uyduğu kurallar hukuk, inançlara saygı laikliktir. Cevap A.",
    {"B": "2. ve 3. proje yer değiştirmiştir.", "C": "Seçim demokrasidir; kurallar hukuktur.", "D": "Seçim demokrasidir; kurallar hukuktur."}, cizim=cz("kartlar", "Okul projeleri", "kod (svg)")))

anahtar_s(S, 3775, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
