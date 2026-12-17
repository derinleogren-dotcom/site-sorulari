from s7_4_1_ortak import *
G = {}; S = []; T = "T03"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = v03()
S.append(Q("Kartlarda numaralarla şu simgeler gösterilmiştir: 1 Anayasa kitabı, 2 terazi, 3 adliye binası. Bir öğrenci, \"Devletin bir işleminden zarar gören vatandaş, burada dava açarak hakkını arayabilir.\" cümlesini bir binanın altına yazacaktır.\n\nÖğrenci bu cümleyi hangi numaralı kartın altına yazmalıdır?",
    ["3", "1", "2", "1 ve 2"], "A", "orta", "Tip2a", "görselli + eşleştirme", "kart", g(1), "a",
    "Hukuk devletinde vatandaş, devletin işlemlerine karşı bağımsız mahkemelere başvurabilir.", "Hak arama, mahkemeye yani adliyeye başvurmakla olur. Adliye binası 3 numaralı karttadır. Cevap A.",
    {"B": "Anayasa kuralları belirler; başvuru yeri değildir.", "C": "Terazi adaletin simgesidir; başvurulan kurum değildir.", "D": "Başvuru yeri adliyedir."}, cizim=cz("kartlar", "Hukuk simgeleri (V03)")))

G[f"{T}_02"] = v04()
S.append(Q("Görselde cami, kilise ve havranın aynı caddede bulunduğu bir şehir gösterilmiştir. Bu şehirde hiç kimse inancından dolayı farklı muameleye uğramamaktadır.\n\nGörseldeki durumla ilgili aşağıdaki yorumlardan hangisi yapılabilir?",
    ["Devlet bütün inançlara eşit uzaklıkta durarak toplumsal barışa katkı sağlamaktadır.", "Devlet, şehirde yalnızca tek bir inanca ait ibadethanelerin yapılmasına ve kullanılmasına izin vermektedir.", "Bu şehirde yaşayan herkes, inancı ne olursa olsun her gün ibadet etmek zorunda tutulmaktadır.", "Bu şehirdeki bütün ibadethanelerin bakımını ve onarımını yalnızca belediye üstlenmektedir."], "A", "orta", "Tip3e", "görselli + yorum", "resim", g(2), "c",
    "Laiklik, farklı inançtan insanların barış içinde bir arada yaşamasını sağlar.", "Farklı ibadethanelerin bir arada olması ve kimseye inancı nedeniyle ayrım yapılmaması, devletin inançlara eşit uzaklıkta durduğunu ve toplumsal barışı desteklediğini gösterir. Cevap A.",
    {"B": "Görselde üç farklı inanca ait ibadethane vardır.", "C": "Laik devlette kimse ibadete zorlanamaz.", "D": "Görselde bakımla ilgili bilgi yoktur."}, cizim=cz("sahne", "İbadethaneler (V04)")))

G[f"{T}_03"] = v06()
S.append(Q("Kartlarda numaralarla şu simgeler gösterilmiştir: 1 okul, 2 hastane, 3 gazete, 4 otobüs, 5 ev, 6 seçim sandığı. Öğretmen, sosyal devletin vatandaşlarına doğrudan hizmet olarak sunduğu alanları seçmelerini istemiştir.\n\nÖğrencilerin seçmesi gereken kartlar hangileridir?",
    ["1 ve 2", "3 ve 6", "4 ve 5", "5 ve 6"], "A", "orta", "Tip2e", "görselli + sınıflama", "kart", g(3), "b",
    "Sosyal devlet, eğitim ve sağlık gibi temel hizmetleri vatandaşlara sunar.", "Okul (eğitim) ve hastane (sağlık), sosyal devletin vatandaşa sunduğu temel hizmetlerdir. Cevap A.",
    {"B": "Gazete ve sandık demokrasiyle ilgilidir.", "C": "Otobüs seyahat, ev mülkiyet özgürlüğünü temsil eder.", "D": "Ev mülkiyet, sandık seçme hakkını temsil eder."}, cizim=cz("kartlar", "Hak kartları (V06)")))

G[f"{T}_04"] = v07("?")
S.append(Q("Kavram haritasının merkezinde Türk bayrağı, çevresinde ise seçim sandığı, terazi, hastane ve cami-kilise-havra simgeleri vardır. Bu simgeler sırasıyla demokratik, hukuk, sosyal ve laik devlet niteliklerini temsil etmektedir. Kitap simgesi ise anayasayı temsil etmektedir. Soru işaretli kutu boştur.\n\nAnayasa'nın 2. maddesine göre haritadaki niteliklere ek olarak soru işaretli kutuya aşağıdakilerden hangisi yazılabilir?",
    ["İnsan haklarına saygılı", "Babadan oğula geçen yönetim", "Tek partili yönetim", "Din kurallarına dayalı yönetim"], "A", "zor", "Tip2b", "görselli + eksik nitelik", "kavram haritası", g(4), "b",
    "Anayasa'nın 2. maddesine göre Türkiye Cumhuriyeti insan haklarına saygılı, Atatürk milliyetçiliğine bağlı, demokratik, laik ve sosyal bir hukuk devletidir.", "İnsan haklarına saygı Anayasa'nın 2. maddesinde sayılan niteliklerdendir. Diğerleri cumhuriyet, demokrasi ve laiklikle çelişir. Cevap A.",
    {"B": "Saltanatın özelliğidir.", "C": "Demokrasiyle çelişir.", "D": "Laiklikle çelişir."}, cizim=cz("kavram haritası", "Nitelikler haritası (V07)")))

G[f"{T}_05"] = v09()
S.append(Q("Görselde sınıf başkanlığı seçimi gösterilmiştir. Öğrenciler oylarını sandığa atmış, öğretmen oyları herkesin önünde sayarak tahtaya çetele ile yazmıştır.\n\nOyların herkesin önünde sayılması, demokratik seçimlerin hangi ilkesine örnektir?",
    ["Açık sayım", "Gizli oy", "Tek dereceli seçim", "Serbest seçim"], "A", "orta", "Tip4b", "görselli + kavram", "resim", g(5), "a",
    "Seçimler gizli oy, açık sayım ve döküm esasına göre yapılır.", "Oyların herkesin gözü önünde sayılması açık sayım ilkesidir; seçimin güvenilirliğini sağlar. Cevap A.",
    {"B": "Gizli oy, oyun kimseye gösterilmeden kullanılmasıdır.", "C": "Tek dereceli seçimde seçmen adayı doğrudan seçer; sayımla ilgili değildir.", "D": "Serbest seçim baskı olmadan oy kullanmaktır."}, cizim=cz("sahne", "Sınıf seçimi (V09)")))

G[f"{T}_06"] = v12h(("Nitelik", "Örnek uygulama"), {(0, 0): "Demokratik devlet", (0, 1): "Yerel seçimler", (1, 0): "Hukuk devleti", (1, 1): "?", (2, 0): "Sosyal devlet", (2, 1): "Ücretsiz aşı", (3, 0): "Laik devlet", (3, 1): "İnanç özgürlüğü"})
S.append(Q("Tabloda Türkiye Cumhuriyeti'nin niteliklerine birer örnek uygulama yazılmıştır. Terazi simgesinin bulunduğu satırdaki örnek uygulama boş bırakılmıştır.\n\nBu boşluğa aşağıdakilerden hangisi yazılmalıdır?",
    ["Mahkemelerin bağımsızlığı", "Kimsesiz çocuklara bakım", "Çok partili seçimler", "İbadet yerlerinin korunması"], "A", "kolay", "Tip3i", "tablolu + tamamlama", "tablo", g(6), "b",
    "Hukuk devletinin temel dayanağı bağımsız yargıdır.", "Terazi hukuk devletini temsil eder; örneği mahkemelerin bağımsızlığıdır. Cevap A.",
    {"B": "Sosyal devlet örneğidir.", "C": "Demokrasi örneğidir.", "D": "Laiklik örneğidir."}, cizim=cz("tablo", "Nitelik tablosu (V12)")))

S.append(Q("Türkiye Cumhuriyeti'nin temel nitelikleriyle ilgili şu bilgiler verilmiştir:\n\nI. Sosyal devlet, çalışamayacak durumdaki yaşlı ve engelli vatandaşları korur.\nII. Hukuk devletinde mahkemeler bağımsızdır.\nIII. Laik devlette herkes aynı inanca sahip olmak zorundadır.\n\nBu bilgilerden hangileri doğrudur?",
    ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + doğruluk", "metin", None, "a",
    "Laiklik inanç özgürlüğünü güvenceye alır.", "I ve II doğrudur. Laik devlette herkes istediği inanca sahip olabilir; III yanlıştır. Cevap B.",
    {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

G[f"{T}_08"] = sutun_grafik("Belediyenin bir yılda sunduğu sosyal hizmetler", ["Gıda yardımı", "Evde bakım", "Burs", "Ücretsiz ulaşım"], [400, 150, 250, 300], eksen="Yararlanan kişi", ymax=500, adim=100, deger_yaz=True)
S.append(Q("Grafikte bir belediyenin bir yılda sunduğu sosyal hizmetlerden yararlanan kişi sayıları gösterilmiştir.\n\nGrafikle ilgili aşağıdaki yorumlardan hangisi doğrudur?",
    ["En çok kişiye ulaşan hizmet gıda yardımıdır.", "Burstan yararlananlar, ücretsiz ulaşımdan yararlananlardan fazladır.", "Evde bakımdan yararlananlar en kalabalık gruptur.", "Hizmetlerden toplam 1000 kişi yararlanmıştır."], "A", "orta", "Tip5c", "grafikli + yorum", "grafik", g(8), "a",
    "Grafik okunurken her sütunun değeri karşılaştırılır.", "Gıda yardımı 400 ile en yüksektir. Burs 250, ulaşım 300'dür. Evde bakım 150 ile en azdır. Toplam 1100'dür. Cevap A.",
    {"B": "Burs 250, ulaşım 300'dür.", "C": "Evde bakım en az yararlanılan hizmettir.", "D": "Toplam 400 + 150 + 250 + 300 = 1100'dür."}, cizim=cz("sütun grafik", "Sosyal hizmetler", "kod (svg)")))

S.append(Q("Bir ülkede yönetme yetkisinin kaynağı millettir ve devlet başkanı belirli bir süre için seçimle iş başına gelir. Devlet başkanlığı hiçbir aileye miras olarak geçmez.\n\nBu özellikler aşağıdaki yönetim biçimlerinden hangisini tanımlar?",
    ["Cumhuriyet", "Mutlak monarşi", "Teokrasi", "Oligarşi"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
    "Cumhuriyette egemenlik millete aittir; devlet başkanı seçimle ve belirli süre için görev yapar.", "Egemenliğin millette olması, devlet başkanının seçimle ve süreli göreve gelmesi cumhuriyetin özelliğidir. Cevap A.",
    {"B": "Mutlak monarşide yönetim hükümdarda ve hanedandadır.", "C": "Teokraside yönetim din kurallarına dayanır.", "D": "Oligarşide yönetim küçük bir grubun elindedir."}))

G[f"{T}_10"] = kartlar([("Durum 1", "Ayşe Hanım işten çıkarıldığında işsizlik maaşı aldı.", {}), ("Durum 2", "Ali Bey, belediyenin kendi arsasına yaptığı izinsiz yapıyı mahkemeye taşıdı ve davayı kazandı.", {}), ("Durum 3", "Yeni açılan bir gazete, hükümetin uygulamalarını eleştiren yazılar yayımladı.", {})], sutun=1, baslik="Günlük hayattan durumlar")
S.append(Q("Kartlarda günlük hayattan üç durum verilmiştir.\n\nHangi durum hukuk devleti niteliğine örnektir?",
    ["Durum 2", "Durum 1", "Durum 3", "Durum 1 ve Durum 3"], "A", "kolay", "Tip2d", "görselli + bağlam örnek seçme", "kart", g(10), "b",
    "Hukuk devletinde devletin kurumları da mahkemelerin denetimine tabidir.", "Belediyenin işlemine karşı mahkemeye gidip hakkını alması hukuk devletine örnektir. Cevap A.",
    {"B": "İşsizlik maaşı sosyal devlet örneğidir.", "C": "Eleştiri yazıları basın özgürlüğü, yani demokrasi örneğidir.", "D": "İkisi de hukuk devleti örneği değildir."}, cizim=cz("kartlar", "Durumlar", "kod (svg)")))

S.append(Q("Aşağıdakilerden hangisi sosyal devlet anlayışıyla yapılan bir uygulama değildir?",
    ["Milletvekili seçimlerinin beş yılda bir yapılması", "Devlet hastanelerinde tedavi hizmeti verilmesi", "Başarılı ve ihtiyaç sahibi öğrencilere burs verilmesi", "Engelli vatandaşlar için bakım merkezleri açılması"], "A", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "b",
    "Sosyal devlet vatandaşların sağlık, eğitim ve bakım ihtiyaçlarını gözetir.", "Seçimlerin düzenli yapılması demokratik devlet niteliğiyle ilgilidir. Diğerleri sosyal devlet uygulamalarıdır. Cevap A.",
    {"B": "Sağlık hizmeti sosyal devlet uygulamasıdır.", "C": "Burs sosyal devlet uygulamasıdır.", "D": "Bakım merkezi sosyal devlet uygulamasıdır."}, kok_tipi="olumsuz"))

G[f"{T}_12"] = balonlar([("Defne", "Bir ülkede seçim yapılması, o ülkenin demokratik olduğunu göstermeye yeter.", dict(kiz=True, giysi=PAL[4], sac=2))])
S.append(Q("Görselde Defne'nin demokrasiyle ilgili düşüncesi verilmiştir. Öğretmeni Defne'nin düşüncesinin eksik olduğunu söylemiştir.\n\nÖğretmen Defne'nin düşüncesini tamamlamak için aşağıdakilerden hangisini söylemiş olabilir?",
    ["Seçimin yanında düşünce, basın ve örgütlenme özgürlüklerinin de güvence altında olması gerekir.", "Demokratik ülkelerde seçimlerin her yıl yapılması zorunludur; seçim sık yapılırsa başka hiçbir şeye gerek kalmaz.", "Seçimlerde yalnızca tek bir aday bulunmalıdır; böylece seçmenler arasında karışıklık ve tartışma çıkmaz.", "Demokratik ülkelerde seçimlere yalnızca okuma yazma bilen ve belirli bir geliri olan vatandaşlar katılabilir."], "A", "zor", "Tip3d", "görselli + uzun şıklı düzeltme", "konuşma", g(12), "c",
    "Demokrasi yalnızca seçimden ibaret değildir; temel hak ve özgürlüklerle birlikte var olur.", "Seçimin demokratik sayılması için düşünce, basın, örgütlenme özgürlüğü ve çok partili yapı gerekir. Cevap A.",
    {"B": "Seçimlerin her yıl yapılması gerekmez; tek başına da yetmez.", "C": "Tek adaylı seçim demokratik değildir.", "D": "Seçme hakkı okuma yazma şartına bağlı değildir."}, cizim=cz("konuşma balonu", "Defne'nin düşüncesi", "kod (svg)")))

G[f"{T}_13"] = zaman([("1920", "TBMM açıldı", "Millî egemenlik"), ("1923", "Cumhuriyet ilan edildi", ""), ("1930", "Kadınlara belediye seçimlerinde seçme ve seçilme hakkı verildi", ""), ("1934", "Kadınlara milletvekili seçme ve seçilme hakkı verildi", "")], baslik="Demokrasi yolunda adımlar")
S.append(Q("Zaman şeridinde Türkiye'de demokrasinin gelişimine ilişkin bazı adımlar verilmiştir.\n\nŞeritteki bilgilere göre aşağıdakilerden hangisi söylenebilir?",
    ["Kadınlar önce yerel yönetimlerde, sonra ülke yönetiminde seçme ve seçilme hakkı kazanmıştır.", "Kadınlar Cumhuriyet'in ilanıyla birlikte milletvekili seçme hakkı kazanmıştır.", "TBMM, Cumhuriyet'in ilanından sonra açılmıştır.", "Kadınlara belediye seçimlerinde seçme hakkı 1934'te verilmiştir."], "A", "orta", "Tip2f", "görselli + kronoloji", "zaman şeridi", g(13), "a",
    "Haklar aşama aşama genişleyerek demokrasi güçlenmiştir.", "1930'da belediye seçimlerinde, 1934'te milletvekili seçimlerinde hak tanınmıştır. Cevap A.",
    {"B": "Milletvekili seçme hakkı 1934'te verilmiştir.", "C": "TBMM 1920'de, Cumhuriyet'ten önce açılmıştır.", "D": "Belediye seçimlerindeki hak 1930'da verilmiştir."}, cizim=cz("zaman şeridi", "Demokrasi adımları", "kod (svg)")))

S.append(Q("Anayasa'nın 10. maddesine göre herkes dil, ırk, renk, cinsiyet, siyasi düşünce, felsefi inanç, din ve mezhep ayrımı gözetilmeksizin kanun önünde eşittir.\n\nAşağıdakilerden hangisi bu maddenin doğrudan bir gereği değildir?",
    ["Devletin ihtiyaç sahiplerine sosyal yardım yapması", "Mahkemelerin herkese aynı kuralları uygulaması", "İnancı nedeniyle kimseye ayrıcalık tanınmaması", "Farklı siyasi görüştekilerin aynı haklara sahip olması"], "A", "zor", "Tip3m", "olumsuz + ilişkilendirme", "metin", None, "c",
    "Kanun önünde eşitlik; hukuk, laiklik ve demokrasi niteliklerinin ortak temelidir.", "Kanun önünde eşitlik hukuk devletinin, din ve mezhep ayrımı yapılmaması laikliğin, siyasi düşünceye göre ayrım yapılmaması demokrasinin gereğidir. Sosyal yardım ise sosyal devletin gereğidir; eşitlik maddesinden doğrudan çıkmaz. Cevap A.",
    {"B": "Aynı kuralların herkese uygulanması kanun önünde eşitliktir.", "C": "Din ayrımı yapılmaması maddede yer alır.", "D": "Siyasi düşünce ayrımı yapılmaması maddede yer alır."}, kok_tipi="olumsuz"))

anahtar_s(S, 3773, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
