# İngilizce 8 · E8.5.R1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Ana fikir, yazıdaki bütün örneklerin ortak noktasıdır.", "İspanyolca, yemek tarifi, bilim videosu; 'Every day I learn something new online!'", "Elif interneti en çok yeni şeyler öğrenmek için kullanıyor.",
  **sec("B", "Elif uses the Internet mostly to learn new things.", [("Elif uses the Internet mostly to talk to Spanish friends.", "'Spanish' sözcüğünü bulur; Elif dili uygulamayla öğreniyor."), ("Elif uses the Internet mostly for her cooking blog.", "Tek bir örneği (tarifler) yazının bütünü sanır."), ("Elif uses the Internet mostly in her classroom.", "'Big classroom' benzetmesini gerçek sınıf diye okur.")])),
2: X("Ana fikir, hem alışkanlığı hem de sonucunu kapsamalıdır.", "Uyanınca telefona bakma → mesaj, fotoğraf, video → bazıları okula geç kalıyor.", "Yaygın bir sabah alışkanlığı ve yol açtığı sorun anlatılıyor.",
  **sec("D", "Checking phones in the morning is a common habit that can cause problems.", [("Watching short videos before breakfast helps teenagers wake up for school.", "Videoyu bulur; metinde yararından değil sorundan söz ediliyor."), ("Many teenagers are late for school because they have breakfast at home.", "Geç kalma sonucunu bulur, nedenini kahvaltıya bağlar."), ("Teenagers read messages at school because they have no time at home.", "Okunan mesajları okula taşır; bunlar kahvaltıdan önce okunuyor.")])),
3: X("Forum gönderisinin ana fikri, yazarın yardım istediği konudur.", "Günde beş saat oyun, düşen notlar, 'How can I play less?'", "Ali daha az oyun oynamak istiyor.",
  **sec("A", "He wants to spend less time playing online games.", [("He wants to find a new game to play after school.", "'Games' sözcüğünü bulur, 'less' sözcüğünü atlar."), ("He wants to help other teenagers with their marks.", "Yardım isteyen ile yardım edeni karıştırır."), ("He wants to learn how to use a timer for his exams.", "Yanıttaki zamanlayıcı önerisini gönderinin konusu sanır.")])),
4: X("Metin ile grafik aynı değişimi gösterir; ana fikir bu değişimin yönüdür.", "2015: 1, 2018: 2, 2021: 3, 2025: 5 saat. 'The time is getting longer every year.'", "Gençler çevrim içi daha çok zaman geçiriyor.",
  **sec("C", "Teenagers spend more and more time online.", [("Teenagers spend less and less time online.", "Grafiği sağdan sola okuyup azalma görür."), ("Teenagers spend the same time online every year.", "Her yıl artan sayıları aynı sanır, 'getting longer' ifadesini atlar."), ("Teenagers started to go online only five years ago.", "'Five hours' bilgisini beş yıl diye okur.")])),
5: X("Başlık, metindeki öğüdü en kısa biçimde söyler.", "'Think twice', 'can stay there forever', 'be careful about what you share'.", "En uygun başlık 'Think Before You Post'tur.",
  **sec("A", "Think Before You Post", [("Look Good in Your Photos", "'Photo' sözcüğünü bulur; metin güzel görünmeyi anlatmıyor."), ("How to Find a New Job", "'Employers' sözcüğüne takılır; bu yalnız bir örnektir."), ("Photos Stay in Your Phone", "'Stay there forever' ifadesini telefonla ilgili sanır.")])),
6: X("Destekleyici cümle, ana fikrin neden doğru olduğunu gösterir.", "Ana fikir: internet okul işlerine yardım eder. I: projeye bilgi; II: ücretsiz dersler; III: gece oyunu.", "I ve II destekler, III desteklemez.",
  dict(A="I'i bulur, çevrim içi derslerin de okul işi olduğunu düşünmez.", C="II'yi bulur, internet geçen her cümlenin destek sayıldığını sanır.", D="Üç cümle de internetle ilgili olduğu için hepsini destek sayar.")),
7: X("Ana fikir, ailelerin yaptığı iş ile elde ettikleri sonucu birleştirir.", "Hafta sonu ekranları kapatıyorlar; daha mutlular ve daha iyi uyuyorlar.", "Ekranlardan uzaklaşmak insanlara iyi geliyor.",
  **sec("D", "Taking a break from screens is good for people.", [("Families should buy fewer computers and phones.", "'Turning off' ifadesini cihaz almamak diye yorumlar."), ("Walking every day helps people to sleep better.", "Yürüyüş ayrıntısını yazının bütün mesajı sanır."), ("Families don't talk to each other at weekends.", "Metnin söylediğinin tersini seçer; birlikte konuşuyorlar.")])),
8: X("Ana fikir, deneyimin başını ve sonunu birlikte anlatmalıdır.", "'The first two days were hard. But then I read three books… It was fun!'", "İnternetsiz hafta önce zor, sonra keyifliydi.",
  **sec("C", "A week without the Internet was difficult at first, but then it was enjoyable.", [("A week without the Internet was enjoyable at first, but then it was difficult.", "Doğru sıfatları bulur, sıralarını ters çevirir."), ("A week without the Internet was difficult because he had to read three books.", "Kitap okumayı zorluğun nedeni sanır; keyifli bölüme aittir."), ("A week without the Internet was fun because he watched football every day.", "'Played' fiilini 'watched' ile karıştırır, ilk iki günü atlar.")])),
9: X("Yazarın amacı, okura ne yaptırmak istediğinden anlaşılır.", "Soru: 'Do you want to protect your eyes?' Ardından uygulanacak kural geliyor.", "Amaç göz sağlığı için öğüt vermektir.",
  **sec("D", "To give advice about eye health", [("To teach students the number 20", "Yinelenen sayıya takılır; sayı kuralın adıdır."), ("To explain how far students can see", "'20 feet away' ayrıntısını konu sanır."), ("To tell students to close the lab", "Afişin bulunduğu yeri metnin konusuyla karıştırır.")])),
10: N("KG3", "kullanıcı yorumları", "üç arkadaşın tik/çarpı tablosu; metin tabloyu okumadan yetiyordu",
  "Elif wants to use a website called MathStar for her homework. First, she reads what other students write about it.\n\n**What is the main idea of the comments?**",
  "A", "MathStar teaches well, but it opens slowly.", [("MathStar is fast, but its lessons are boring.", "Olumlu ve olumsuz yönü yanlış özelliklere bağlar."), ("MathStar is good, but students must pay for it.", "Olumlu görüşü bulur; hiçbir yorumda ücret geçmiyor."), ("MathStar opens slowly, and nobody understands it.", "Ortak şikâyeti bulur, derslerin övüldüğünü atlar.")],
  "Birden çok yorumun ana fikri, hepsinde yinelenen olumlu ve olumsuz noktadır.", "Üçü de dersleri övüyor (clear, understood, best); üçü de sayfanın geç açıldığını söylüyor.", "Site iyi öğretiyor ama yavaş açılıyor.",
  uyaran="belge", gorsel_islev="Yorumların içeriği yalnız sayfadadır.",
  g=lambda y: K8.kartlar(y, [("Can, 14", "can", "The lessons are very clear. But I waited three minutes for the first page!"), ("Zeynep, 13", "zeynep", "I finally understood fractions. The videos start late, so be patient."), ("Mert, 14", None, "The best site for maths. You can make a sandwich before it opens, though!")], sutun=3, etiket=False)),
11: X("Özet, başlangıçtaki durumu ve bugünkü sonucu birlikte verir.", "Önce hata yapmaktan korkuyordu; şimdi görüntülü arama, haber, alışveriş; 'more interesting'.", "Büyükanne interneti öğrendi ve hayatı ilginçleşti.",
  **sec("C", "The writer's grandmother learned to use the Internet, and now it makes her life more interesting.", [("The writer's grandmother is afraid of the Internet, so her grandchildren make video calls for her.", "'At first' ifadesini atlayıp eski durumu bugünkü sanır."), ("The writer's grandmother reads the news online, but she thinks shopping online is a mistake.", "'Mistakes' sözcüğünü alışverişle yanlış ilişkilendirir."), ("The writer's grandmother taught her grandchildren to use the Internet, and they are happier now.", "Öğrenen ile öğreten kişiyi yer değiştirir.")])),
12: X("Ana bulgu, 'more than half' ifadesiyle ve en büyük dilimle verilir.", "Telefon %60, bilgisayar %30, e-okuyucu %10.", "Öğrenciler internete en çok telefonla giriyor.",
  **sec("B", "Phones are the most common way students go online.", [("Computers are the most common way students go online.", "'Second' ifadesini birinci sıra sanır."), ("Phones and computers are equally common at school.", "%60 ile %30'u yakın görüp eşit sayar."), ("Only a few students at the school go online.", "'Only a few' ifadesini e-okuyucu yerine internete bağlar.")])),
13: X("Ana fikir cümlesi geneldir; öteki cümleler onu örneklerle destekler.", "I: 'many advantages'. II, III ve IV bu yararların örnekleridir.", "Ana fikir I. cümlededir.",
  dict(B="İlk örneği ana fikir sanır; yalnız alışveriş saatini söyler.", C="Sıra beklememe ayrıntısını seçer; bu tek bir yarardır.", D="Son cümlenin sonuç bildirdiğini düşünür; teslimat ayrıntısıdır.")),
14: N("KG3", "kayıp kedi gönderisi", "dedeye görüntülü arama öğretme olayı L1'de de var",
  "Defne wrote a post on the town's web page last week. This evening she gets a message from her neighbour, Mr. Uz.\n\n**What is Mr. Uz's message mainly about?**",
  "D", "Defne's online post helped him to find his cat.", [
    ("He wants Defne to write an online post about his cat.", "Gönderinin zaten yazıldığını ve işe yaradığını atlar."),
    ("He is going to give his cat to a girl in the next street.", "Kediyi bulan kızın onu aldığını sanır; geri getirmiş."),
    ("He is angry because Defne shared a photo of his cat.", "'Shared' sözcüğünü şikâyet diye okur; mesaj teşekkürle bitiyor.")],
  "Mesajın ana fikri, olayın nedeni ile sonucunu birleştirir.", "'Your post worked!' → bir kız okudu → kediyi buldu → eve getirdi.", "Gönderi sayesinde kedi bulunmuştur.",
  uyaran="belge", gorsel_islev="Olay yalnız telefon ekranındaki mesajdadır.",
  g=lambda y: K8.telefon(y, "Mr. Uz", [("sol", "Hello Defne! Your post worked!", "19:12"), ("sol", "A girl in the next street read it this morning. She saw Boncuk in her garden and brought her home. Thank you for sharing the photo!", "19:13"), ("sag", "That's great news, Mr. Uz! I'm so happy for you both.", "19:20")])),
15: N("KG3", "tarayıcı geçmişi", "telefon–bilgisayar–tablet simgeleri yalnız süstü",
  "For a class survey about Internet habits, Yusuf shows the list of the pages that he opened yesterday.\n\n**What does the list mainly show about Yusuf?**",
  "B", "He uses the Internet for different needs during the day.", [
    ("He uses the Internet only for his school subjects.", "Matematik sayfasına bakar; hava, bisiklet ve kitabı atlar."),
    ("He spends the whole evening on the Internet.", "Son sayfanın saatini görüp aradaki boşlukları süre sanır."),
    ("He uses the Internet to talk to his friends.", "Yaygın bir kullanımı varsayar; listede sohbet sayfası yok.")],
  "Listenin ana fikri, farklı satırların ortak bir cümlede toplanmasıyla bulunur.", "Sabah hava ve otobüs, öğleden sonra matematik, akşamüstü bisiklet onarımı, gece e-kitap.", "Yusuf interneti gün boyunca farklı ihtiyaçları için kullanıyor.",
  uyaran="belge", gorsel_islev="Yusuf'un hangi saatte ne yaptığı yalnız listededir.",
  g=lambda y: K8.ekran(y, "Yesterday · Pages", [["7.30", "Weather and bus times"], ["16.10", "School website: maths exercises"], ["17.45", "Video: How to repair a bike tyre"], ["21.00", "E-library: The Sea Wolf, chapter 3"]], tur="tahta", H=760)),
16: N("KG7", "gençlik sitesinin menüsü", "aslan–top–pizza–gitar resimleri dört birimde aynı",
  "Ece sends this text to a website for teenagers:\n\"I check the weather and my messages at breakfast. After school, I watch one nature film, never two! At nine, my phone goes to sleep in the kitchen, and I read a book.\"\nThe website has four pages.\n\n**On which page should the website put Ece's text?**",
  "C", "My Online Day", [("Film Club", "'Nature film' ayrıntısına takılır; film tanıtılmıyor."), ("Phone Doctor", "'My phone goes to sleep' sözünü bozuk telefon sanır."), ("Good Morning!", "'At breakfast' ile başladığı için kahvaltı sayfasını seçer.")],
  "Metnin ana konusu, sayfa açıklamasındaki konu ile aynı olmalıdır.", "Kahvaltı, okul sonrası, saat dokuz: metin bir günün internet alışkanlıklarını anlatıyor.", "Uygun sayfa 'My Online Day'dir.",
  uyaran="belge", gorsel_islev="Sayfaların neyle ilgili olduğu yalnız menüdedir.",
  g=lambda y: K8.tablo(y, "TEEN WEB · Pages", ["Page", "What is it about?"], [["Film Club", "Write about a film you liked"], ["Phone Doctor", "Solve problems with your phone"], ["My Online Day", "Tell us your Internet habits"], ["Good Morning!", "Share a healthy breakfast"]], ilk_gen=0.34, renk="yesil", H=780)),
17: X("Paragrafın her cümlesi ana fikri (siber zorbalık) desteklemelidir.", "I ana fikir; II nasıl yapıldığı; III sonucu; IV ise telefon satın alma.", "Ana fikre uymayan cümle IV'tür.",
  dict(A="Ana fikir cümlesini kısa olduğu için konu dışı sanır.", B="Kaba mesajların siber zorbalık örneği olduğunu görmez.", C="'This' sözcüğünün önceki cümleyi gösterdiğini fark etmez."),
  kok="Ali's teacher says that one sentence in his paragraph about online problems is off topic:\n(I) Cyberbullying is a big problem for young people. (II) Some students send unkind messages to others online. (III) This can make people feel sad and lonely. (IV) Many young people buy their phones on the Internet.\n\n**Which sentence does NOT fit the main idea?**"),
18: X("Duyurunun ana fikri, yeni kuralı ve başlangıç gününü söyler.", "'From Monday, phones are not allowed in lessons.' Teneffüste serbest.", "Pazartesiden sonra derslerde telefon kullanılamaz.",
  **sec("B", "Students can't use their phones in lessons from Monday.", [("Students can't bring their phones to school from Monday.", "Yasağı bütün okula genişletir; telefon çantada durabilir."), ("Students can't use their phones at break from Monday.", "'At break time' iznini yasak diye okur."), ("Students can't use their phones in lessons on Mondays.", "'From Monday' ile 'on Mondays' ifadelerini karıştırır.")])),
19: X("Yazarın görüşü, karşı çıktığı düşünceden sonra gelen cümlelerdedir.", "'I don't agree.' … 'Children only need rules and help from their parents.'", "Çocuklar kural ve yardımla interneti güvenle kullanabilir.",
  **sec("C", "Children can use the Internet safely with rules and help from parents.", [("Children should not use the Internet before their parents learn about it.", "Yazarın karşı çıktığı görüşe yakın bir sonuç çıkarır."), ("Parents should use the Internet more to find useful information for children.", "'Useful information' ifadesini anne babaların görevi sanır."), ("Children can make their own rules and use the Internet without their parents.", "'Rules' sözcüğünü bulur, anne baba yardımını atlar.")])),
20: X("'But' sözcüğünden sonra yazarın asıl vurguladığı düşünce gelir.", "'I have some nice online friends… But my school friends are more important to me.'", "Zeynep için gerçek yaşamdaki arkadaşlar daha önemlidir.",
  **sec("A", "Online friends can be nice, but real-life friends are more important to her.", [("Real-life friends can be nice, but online friends are more important to her.", "Karşılaştırmanın iki tarafını yer değiştirir."), ("Online friends can be nice, but she wants to meet them in other countries.", "'Other countries' ayrıntısını bir plana dönüştürür."), ("Online friends are important because they help each other every day.", "'Help each other' cümlesini okul arkadaşları yerine sanal arkadaşlara bağlar.")])),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the main idea of the post in ONE sentence.", "Kerem uses the Internet to learn about space.", 3, (1, "\"He watches videos\" gibi yalnız bir ayrıntı yazan cevap 1 puan alır.")),
  ("Write TWO details that support the main idea.", "He watches videos about planets and stars. / He follows a space website.", 2, (1, "Yalnız bir ayrıntı yazan cevap 1 puan alır.")),
  ("Kerem wants to add one more sentence to his post. Write a sentence that supports the main idea.", "I also talk to other space lovers on a forum. (Uzayı çevrim içi öğrenmeyle ilgili her cümle kabul edilir.)", 2, (1, "Uzayla ilgili ama internetle bağı olmayan bir cümle yazan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write the main idea of the text.", "Using screens before bed is not healthy for students.", 3, (1, "\"Students use the Internet before bed\" yazıp zararını belirtmeyen cevap 1 puan alır.")),
  ("Explain how screens cause problems at night and the next day. Use the text.", "The light makes it hard to fall asleep, so students feel tired the next day.", 3, (2, "Geceki ya da ertesi günkü sorundan yalnız birini yazan cevap 2 puan alır.")),
  ("Write ONE piece of advice for these students. Say when they should do it.", "They should turn off their phones an hour before bed.", 2, (1, "Öneri yazıp zaman belirtmeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG4", parts=[
  ("Find the mistake in the graph.", "Wednesday's bar is wrong.", 1, None),
  ("Explain how the text helps you to find the mistake.", "The text says they used screens the least on Wednesday, but in the graph Wednesday's bar is higher than Monday's and Friday's.", 4, (2, "\"Wednesday should be the lowest\" yazıp grafikteki öteki günlerle karşılaştırmayan cevap 2 puan alır.")),
  ("Write the main idea of the text in ONE sentence.", "The class uses screens most at the weekend and least on Wednesday.", 2, (1, "Yalnız hafta sonunu ya da yalnız çarşambayı yazan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG8", parts=[
  ("Write the main idea of Elif's first message.", "She checks social media too often, so she can't focus on her homework.", 3, (1, "Sosyal medyayı ya da ödevi tek başına yazan cevap 1 puan alır.")),
  ("Write Can's advice in your own words.", "She should turn off the notifications and use the app only after homework.", 2, (1, "İki öneriden yalnız birini yazan cevap 1 puan alır.")),
  ("Choose the advice that you think is more useful. Explain your choice.", "Turning off the notifications, because she won't hear the phone while she is studying.", 3, (1, "Öneriyi seçip gerekçe yazmayan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the main idea of the post.", "The Internet helps Defne to stay close to her cousin in Germany.", 3, (1, "\"Her cousin lives in Germany\" gibi yalnız ayrıntı yazan cevap 1 puan alır.")),
  ("Write a short reply to Defne (TWO sentences). Tell her how YOU use the Internet to keep in touch with someone.", "That's nice, Defne! I send voice messages to my grandparents in Trabzon every day.", 4, (2, "Yalnız gönderiye tepki veren ya da yalnız kendi alışkanlığını yazan cevap 2 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
T[3].update(uyaran="belge", gorsel_islev="Ali'nin sorunu yalnız forum gönderisindedir.",
  g=lambda y: K8.sosyal(y, "Ali_14", "ali", "I play online games for five hours every day. My marks are getting worse. How can I play less?", yorumlar=[("Mert_15", "Try a timer! Play only one hour after your homework.")], zaman="Teen Help Forum · Tuesday, 9 p.m."))
