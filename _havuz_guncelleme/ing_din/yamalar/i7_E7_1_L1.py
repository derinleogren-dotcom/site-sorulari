# İngilizce 7 · E7.1.L1 (metinler sesli metnin dökümüdür)
def yen(kurgu, alan, neden, kok, s, ilke, veri, sonuc, g=None, uyaran="metin", islev=None, zorluk=None, tip=None, istem=None, **k):
    d = dict(karar="yenile", kurgu=kurgu, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, uyaran=uyaran,
             gorsel_kaynak=None, cizim_tarif=None, tip=tip or ("Görselli · " if g else "Bağlam · ") + alan, kok_tipi="olumlu", **k)
    if g: d.update(g=g, gorsel_islev=islev)
    else: d["gorsel"] = None
    if zorluk: d["zorluk"] = zorluk
    if istem: d["istem"] = istem
    return d
def onar(a, b, c, harf, **k): return dict(karar="onar", celdiriciler=dict(zip([h for h in "ABCD" if h != harf], (a, b, c))), **k)
BT = [2, 3, 4, 7, 8, 10, 14, 15, 20]
BO = []
T = {
1: onar("Emre en kısadır; 'shorter than Zeynep' koşuluna bakıp 'taller than Ali' koşulunu atlar.", "Zeynep en uzundur; 'taller than Ali' koşulunu yeterli sayar.", "Ali ölçüt kişidir; kendisinden uzun olamaz, adı soruda geçtiği için seçilir.", "A",
  istem="School gym with wall bars. Four 13-year-old students stand side by side facing the viewer, all with their feet on the same floor line and in flat trainers. From left to right: a boy with short brown hair in an orange T-shirt (second shortest), a girl with a dark ponytail in a blue jumper (clearly the tallest), a boy with straight black hair in a green striped T-shirt (clearly the shortest), a girl with long red hair in a red jacket (second tallest, a little taller than the first boy and a little shorter than the ponytail girl). Heads visible, no hats. Leave an empty white strip under their feet for name labels."),
5: yen("KG9", "radyo bilgi yarışması", "eksik sohbet balonunu tamamlama; dinleme becerisi ölçmüyor",
  "Can listens to a quiz on the radio. The presenter describes one of the people in the list, and the listeners try to find the mystery guest as early as possible.\n\n<i>\"Clue 1: She is tall. Clue 2: She wears glasses. Clue 3: She has got curly hair. Clue 4: She is cheerful.\"</i>\n\n**After which clue can Can be sure about the mystery guest?**",
  sec("C", "Clue 3", [
    ("Clue 1", "İlk uzun boylu kişiyi bulunca durur; listede üç uzun boylu kadın vardır."),
    ("Clue 2", "Uzun ve gözlüklü Aylin'i bulur, aynı iki özelliği taşıyan Sude'yi görmez."),
    ("Clue 4", "Bütün ipuçları bitmeden emin olunamayacağını düşünür; tek kişi daha önce kalmıştır.")]),
  "Her ipucundan sonra uymayanlar elenir; tek kişi kaldığı anda sonuç kesindir.", "1. ipucu: Aylin, Sude, Derya kalır. 2. ipucu: Aylin, Sude kalır. 3. ipucu: yalnız Aylin kalır.", "Konuk üçüncü ipucundan sonra kesin olarak bulunur: Aylin.",
  lambda y: F.tablo(y, "Radio Quiz · Who is the mystery guest?", ["Name", "Height", "Hair", "Glasses", "Personality"], [["Aylin", "tall", "dark, curly", "Y", "cheerful"], ["Sude", "tall", "blond, straight", "Y", "shy"], ["Derya", "tall", "red, curly", "N", "cheerful"], ["Melis", "short", "dark, curly", "Y", "generous"]]),
  "tablo", "Adayların özellikleri yalnız listededir; ipuçları tabloya uygulanmadan soru çözülmez.", "zor"),
6: yen("KG5", "kukla atölyesi", "7. soruyla aynı 'tablodan kişi bul' işi",
  "Derya makes puppets for a children's theatre. The card shows the puppet that she made last week. Today the director leaves her a voice message:\n\n<i>\"The puppet is lovely, Derya, but please change two things. Her hair is too long, so make it short. Our princess is a cheerful girl, so give her a happy face. Don't touch her glasses!\"</i>\n\n**What will the puppet look like after the changes?**",
  sec("A", "short curly hair, round glasses and a happy face", [
    ("short straight hair, round glasses and a happy face", "'Make it short' isteğini saçın biçimini de değiştirmek sanır."),
    ("short curly hair, no glasses and a happy face", "'Don't touch her glasses' cümlesini gözlüğü çıkarmak olarak anlar."),
    ("long curly hair, round glasses and a happy face", "Yalnız yüzle ilgili isteği duyar, saç değişikliğini kaçırır.")]),
  "Eski özellikler karttan alınır, sesli mesajda istenen değişiklikler uygulanır; sözü edilmeyen özellik aynı kalır.", "Kart: long, curly, green hair; round glasses; sad face. Değişen: long → short, sad → happy.", "Saç kısa ama kıvırcık, gözlük aynı, yüz mutlu olur.",
  lambda y: F.belge(y, "PUPPET CARD · The Forest Princess", "Hair: long, curly, green\nGlasses: round\nFace: sad\nClothes: a yellow dress", boy=44), "belge", "Kuklanın ilk hâli yalnız karttadır."),
9: onar("'What does he like?' sorusunu duymuş gibi hobi söyler.", "'How old is he?' sorusunun cevabını verir, yaş görünüş değildir.", "'Where is he?' sorusunun cevabını verir, yer bildirir.", "D"),
11: yen("KG8", "çocuk bakıcısı seçimi", "1 ve 17 ile aynı boy çizelgesi",
  "Mrs Şahin is looking for a babysitter for her five-year-old twins. She calls the agency and says:\n\n<i>\"The twins run around all day, so I need an energetic person. They sometimes cry a lot, so the babysitter must be patient, too. And I don't want anyone under twenty.\"</i>\n\n**Which babysitter is the best for Mrs Şahin?**",
  sec("B", "Gül", [
    ("Seda", "Sabırlı ve enerjiktir ama 18 yaşındadır; yaş koşulunu atlar."),
    ("Okan", "Yaşı ve enerjisi uygundur ama çabuk kızar; sabır koşulunu gözden kaçırır."),
    ("Nil", "Yaşı uygun ve sabırlıdır ama sakin, hareketsiz işleri sever; enerji koşulunu atlar.")]),
  "Üç ölçüt birlikte aranır; kartlardaki davranışlar kişilik sıfatına çevrilir.", "Gül 24 yaşında, her sabah koşar (energetic), çocuklara hiç kızmaz (patient).", "Üç koşulu birden sağlayan tek kişi Gül'dür.",
  lambda y: F.tablo(y, "Happy Kids Agency · Babysitters", ["Name", "Age", "Free time", "With children"], [["Seda", "18", "plays basketball every day", "never gets angry"], ["Gül", "24", "runs every morning", "never gets angry"], ["Okan", "26", "swims and cycles", "gets angry quickly"], ["Nil", "31", "likes sitting and reading", "waits calmly"]], ilk_gen=220),
  "tablo", "Bakıcıların yaşı ve davranışları yalnız ajansın listesindedir."),
12: onar("Balondaki kızın yerine bir erkek çocuğu tarif eder; 'he' zamirini fark etmez.", "Saç rengini karıştırır; düşünce balonundaki kız koyu saçlıdır.", "Kızı değil yaşlı bir kadını tarif eder; 'daughter' sözcüğünü hesaba katmaz.", "A",
  secenekler=["She has got dark hair in a ponytail and a blue jumper.", "He has got short curly hair and he wears glasses.", "She has got curly red hair and a red jacket.", "She has got white hair and she is quite old."],
  istem="Inside a busy supermarket. On the left a worried mother in a coral blouse talks to a male shop assistant with a moustache and a green apron on the right. Above the mother there is a thought cloud with the head and shoulders of her daughter: a 12-year-old girl with dark hair in a ponytail and a light blue jumper, no glasses. Other customers are blurred in the background and none of them looks like the girl. Leave empty space in the upper left and upper right corners for two speech bubbles. Do not draw speech bubbles."),
13: yen("KG3", "gölge oyunu müzesi", "hobileri gösteren Venn şeması dört birimde tekrar ediyor; kişilik ölçmüyor",
  "Visitors to a theatre museum in Bursa listen to this audio guide:\n\n<i>\"On your left is Karagöz, and on your right is Hacivat. They have both got beards. Karagöz's beard is round, but Hacivat's beard is pointed. Karagöz always says what he really thinks. Hacivat speaks kindly to everybody and he never forgets to say 'please'.\"</i>\n\nI. Only one of the puppets has got a beard.\nII. Hacivat is a polite character.\nIII. Karagöz is an honest character.\n\n**According to the audio guide, which statements are correct?**",
  sec("C", "II and III", [
    ("I only", "Sakal biçimleri arasındaki farkı 'yalnız birinin sakalı var' diye anlar."),
    ("I and II", "'Both' sözcüğünü kaçırır, Karagöz'ün düşündüğünü söylemesini kişiliğe çeviremez."),
    ("I, II and III", "Kişilik cümlelerini doğru yorumlar ama 'they have both got beards' bilgisini atlar.")]),
  "Davranış anlatan cümle kişilik sıfatına çevrilir; 'both' iki kişinin ortak özelliğini bildirir.", "'says what he really thinks' → honest; 'speaks kindly, says please' → polite; 'both got beards' I'i çürütür.", "II ve III doğrudur, I yanlıştır.",
  istem="A theatre museum hall with a softly lit white screen in a wooden frame. Two traditional Turkish shadow puppets are on the screen in profile, facing each other. Left puppet: Karagoz, colourful jacket, round black beard, large turban-like hat. Right puppet: Hacivat, long coat, short pointed beard that turns up, conical hat. Two teenagers with headphones, seen from behind, listen to an audio guide. No writing on the walls, no labels."),
16: yen("KG18", "arıcı dedeyle radyo söyleşisi", "2, 12 ve 19 ile aynı 'yüzü tarife eşle' işi",
  "Yusuf talks about his grandfather on the village radio:\n\n<i>\"(I) My grandpa waits next to the bees for hours and he never gets angry. (II) He has got big hands and a long white beard. (III) He is seventy-two years old. (IV) He sells his honey at the market on Saturdays.\"</i>\n\n**Which sentence shows that Yusuf's grandfather is patient?**",
  sec("A", "Sentence I", [
    ("Sentence II", "Görünüş bilgisini (eller, sakal) kişilik bilgisiyle karıştırır."),
    ("Sentence III", "Yaşlı insanların sabırlı olduğunu varsayar; cümle yalnız yaş bildirir."),
    ("Sentence IV", "Çalışkanlığı düşündüren işi sabır kanıtı sayar.")]),
  "Bir kişilik özelliğinin kanıtı, o özelliği gösteren davranıştır.", "'waits for hours' ve 'never gets angry' sabırlı davranıştır; ötekiler görünüş, yaş ve iş bildirir.", "Sabrın kanıtı birinci cümledir."),
17: yen("KG10", "genellemeyi sınama", "1 ve 11 ile aynı boy çizelgesi",
  "Elif says, \"Tall people are always outgoing.\" Her cousin Berk doesn't agree and talks about four people he knows:\n\n<i>\"My uncle Levent is tall and he makes friends everywhere. My aunt Suna is short and very shy. My friend Kaan is short, but he talks to everyone. My neighbour Mr Tekin is taller than all of them, but he hardly says a word to anyone.\"</i>\n\n**Which person shows that Elif's idea is wrong?**",
  sec("D", "Mr Tekin", [
    ("Uncle Levent", "Uzun ve dışa dönüktür; Elif'in düşüncesini çürütmez, destekler."),
    ("Aunt Suna", "'Shy' sözcüğünü yeterli bulur; kısa boylu olduğu için kuralla ilgisi yoktur."),
    ("Kaan", "Kısa ama dışa dönük birini karşı örnek sanır; kural uzun boylular içindir.")]),
  "'Tall people are always outgoing' cümlesini ancak uzun boylu ama dışa dönük olmayan biri çürütür.", "Mr Tekin herkesten uzundur ve kimseyle konuşmaz; Levent uzun ve sosyal, Suna ile Kaan kısadır.", "Karşı örnek Mr Tekin'dir.", zorluk="zor"),
18: onar("Anlatılan davranışların tersini seçer; Kerem ödev yapar ve arkadaşına yardım eder.", "Arkadaş canlısı birini şakacı ve konuşkan sayar; konuşmada bunun kanıtı yoktur.", "'Never late' ifadesindeki 'never' yüzünden olumsuz sıfatlar arar.", "A"),
19: yen("KG1", "kamp lideri puanları", "2 ile aynı 'yüzü tarife eşle' işi",
  "After the summer camp, the students gave points to the four leaders for two qualities. A mother calls the camp office for next year:\n\n<i>\"My son needs a leader who is more patient than Berna. But the leader must also be funnier than Okan, because my son gets bored easily.\"</i>\n\n**According to the graph, which leader is suitable for the boy?**",
  sec("D", "Derya", [
    ("Berna", "En yüksek 'funny' puanına bakar; Berna sabırda ölçüt kişidir, kendini geçemez."),
    ("Okan", "En yüksek 'patient' puanına bakar; komiklikte ölçüt kişidir, kendini geçemez."),
    ("Cem", "Okan'dan komiktir ama 5 puanla Berna'dan daha az sabırlıdır; ilk koşulu atlar.")]),
  "İki karşılaştırma ayrı ayrı grafikten okunur, ikisini de sağlayan kişi seçilir.", "Berna'dan sabırlı (6'dan çok): Okan 9, Derya 8. Okan'dan komik (5'ten çok): Berna 9, Cem 8, Derya 7.", "İki listede de bulunan tek lider Derya'dır.",
  lambda y: K8.cift_cubuk(y, "Points for the camp leaders", ["Berna", "Okan", "Cem", "Derya"], ["patient", "funny"], [[6, 9, 5, 8], [9, 5, 8, 7]], 10, 2, y_adi="Points"), "grafik", "Liderlerin iki özellikteki puanı yalnız grafiktedir.", "zor"),
}
O = {
1: dict(karar="onar", kurgu="KG8", parts=[
  ("Write the name of the tallest student on the cards.", "Kerem.", 2, None),
  ("Write a sentence to compare Ayşe and Yusuf. Use \"taller\" or \"shorter\".", "Ayşe is taller than Yusuf. / Yusuf is shorter than Ayşe.", 3, (1, "Boyları doğru okuyup \"Ayşe is tall, Yusuf is short\" gibi 'than' içermeyen cümle yazan cevap 1 puan alır.")),
  ("Selin needs a classmate to put her poster on a high wall. Choose the best student and explain your choice. Use two pieces of information from the card.", "Kerem is the best student because he is the tallest (161 cm) and he is helpful.", 5, (3, "Kerem'i seçip gerekçede yalnız boyu ya da yalnız 'helpful' özelliğini yazan cevap 3 puan alır."))]),
2: dict(karar="yenile", kurgu="KG9", baglam_alani="öğrenci değişimi", neden="veli toplantısı metni; üç alt soru da sözcük kopyalama",
  kok="Leo, a student from Italy, is going to stay with the Demir family for two weeks. His mother leaves them a voice message:\n\n<i>\"Leo is thirteen. He is quite tall for his age, and he has got wavy brown hair. He will wear a yellow jacket. He is a quiet boy and he can't sleep in a noisy place.\"</i>",
  parts=[
  ("Write two things about Leo's appearance that will help the family find him at the airport.", "He is tall and he has got wavy brown hair. (He will wear a yellow jacket.)", 4, (2, "Dış görünüşle ilgili yalnız bir ipucu yazan cevap 2 puan alır.")),
  ("Mr Demir wants to give Leo the room next to the living room, because the family watches TV there every night. Decide if this is a good idea. Give a reason from the message.", "It isn't a good idea because Leo can't sleep in a noisy place.", 4, (2, "\"It isn't a good idea\" yazıp mesajdaki gürültü bilgisini kullanmayan cevap 2 puan alır.")),
  ("Write one question to ask Leo's mother about his personality.", "Is he shy? / Is he friendly? / What is he like with other children?", 2, None)]),
3: dict(karar="onar", kurgu="KG18", parts=[
  ("Write the name of the student who wears glasses and has got curly hair.", "Can.", 2, None),
  ("Compare Can and Defne in one sentence. Use \"both\" or \"but\".", "Can and Defne have both got curly hair. / Can wears glasses, but Defne doesn't.", 4, (2, "İki öğrenciyi ayrı cümlelerle doğru anlatıp 'both' ya da 'but' kullanmayan cevap 2 puan alır.")),
  ("The club needs a member to teach small children how to use a camera. Choose the best member and explain your choice with a personality word from the chart.", "Elif, because she is patient.", 4, (2, "Elif'i seçip gerekçe yazmayan cevap 2 puan alır; başka bir üyeyi tablodaki özellikle mantıklı biçimde savunan cevap (ör. \"Can, because he is funny\") tam puan alır."))]),
4: dict(karar="onar", kurgu="KG18", parts=[
  ("Write one adjective for Kerem in photo I.", "lazy (irresponsible)", 2, None),
  ("Write one adjective for Elif in photo II. Then copy the words in the note that show it.", "hard-working (studious) – \"four hours of study before the exam\"", 4, (2, "Uygun sıfatı yazıp nottan kanıt göstermeyen cevap 2 puan alır.")),
  ("Explain why Can is a kind person. Use the information in photo III.", "Can is kind because he finds a lost kitten and takes it to the vet.", 4, (2, "\"Can is kind\" yazıp kedi yavrusuyla ilgili davranışı belirtmeyen cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG6", parts=[
  ("Write question (1).", "What does she look like?", 4, (2, "\"look like\" kalıbını kullanıp 'does' yardımcı fiilini unutan cevap 2 puan alır.")),
  ("Write question (2).", "What is she like?", 4, (2, "Kişiliği tek bir sıfatla soran cevap (\"Is she friendly?\") 2 puan alır, çünkü Zeynep'in yanıtı evet ya da hayırla başlamıyor.")),
  ("Write answer (3).", "No, she isn't.", 2, None)]),
}
