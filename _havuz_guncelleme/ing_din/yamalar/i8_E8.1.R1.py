# İngilizce 8 · E8.1.R1 · arkadaşlık üzerine kısa metinler
BO = []
BT = [1, 3, 5, 8, 14, 16, 17, 18]
T = {
2: dict(karar="onar", istem="Four equal panels in a 2 by 2 grid with thin borders, the same four 13-year-old students in different places. Top left: on a school yard bench a boy with curly hair and a purple hoodie holds out half of his sandwich to a boy in a green striped T-shirt. Top right: two girls sit at a living room table with open notebooks, one girl points at the other girl's exercise. Bottom left: a girl sits on a park bench looking sad, another girl sits next to her with an arm around her shoulder. Bottom right: the two boys run after a ball on a football pitch. Leave an empty white strip under each panel."),
6: dict(karar="onar", istem="A photo album page with four equal photos in a 2 by 2 grid. Top left: two 13-year-old boys build a sand castle on a beach. Top right: two 13-year-old girls sit on a blanket in a park with a basket of fruit. Bottom left: a boy with a guitar and a red-haired girl with a microphone perform on a school stage with red curtains. Bottom right: a girl and a boy in aprons take a cake out of the oven in a kitchen. Leave an empty white strip under each photo.",
  celdiriciler={"A": "Parktaki iki kızı gösteren II. fotoğrafın yazısını III'e verir.", "C": "Denizi gösteren I. fotoğrafı III sanıp yazısını seçer.", "D": "Mutfakta geçen IV. fotoğrafın yazısını sahneyle eşler."}),
7: dict(karar="onar", istem="Three equal panels in a row with thin borders, a comic about the same two 13-year-old boys, one with a purple hoodie and one with a green striped T-shirt. Panel 1: on a football pitch they stand face to face and argue angrily, a ball lies on the grass between them. Panel 2: the boy with the purple hoodie sits alone on his bed and thinks, an empty thought bubble with only a small wrapped present in it. Panel 3: at a front door the boy in the striped T-shirt opens the present and both boys smile. Leave an empty white strip under each panel.",
  celdiriciler={"A": "Hediye düşüncesini kavgadan önceye koyar; ilk resimdeki kızgın yüzleri atlar.", "B": "Barışmayı hediye düşüncesinden önceye koyar; II. resmi III sanır.", "D": "Son resimden başlayıp olayları tersine doğru sıralar."}),
9: dict(karar="onar", celdiriciler={"A": "Can'ın dairesindeki satrancı Defne'nin sanır.", "B": "Defne'nin dairesindeki boya paletini Can'a ait sanır.", "C": "Yalnız sol dairede duran gitarı ortak ilgi sayar."}),
10: dict(karar="onar", celdiriciler={"A": "İzmir'in deniz kenarında olmasından gerekçe üretir; gönderide böyle bir istek yazmaz.", "C": "'I miss her' ifadesini küslük sanır; oysa her akşam konuşuyorlar.", "D": "Gelecek yaz yapılacak ziyareti taşınmanın nedeni sanır."},
  gorsel_islev="Taşınmanın nedeni yalnız gönderide yazar.",
  g=lambda y: K8.sosyal(y, "Elif Kaya", "elif", "My best friend Defne moved to İzmir last week because her father got a new job there. I miss her a lot, but we talk on the phone every evening. Next summer, I'm going to visit her!", begeni="34 likes", yorumlar=[("Defne", "I miss you too! See you in July.")], zaman="2 days ago")),
19: dict(karar="onar", celdiriciler={"A": "'Drawing' sözcüğünü görüp mesajı resim kursu daveti sanır.", "B": "'Best friend' sözünü bir hediyeye teşekkür gibi okur.", "D": "'Laughed at your drawing' ifadesini komik bir resim anlatımı sanır."}),
4: dict(karar="yenile", kurgu="KG18", baglam_alani="dergi yazısı, arkadaş tanıtımı", neden="7 ve 19 ile aynı küsme ve barışma olayı",
  kok="Yusuf wrote four sentences about his friend Mert for the class magazine. Ms. Yıldız says, \"You can call Mert a laid-back friend, but only one of your sentences shows this.\"\n\n**Which sentence is Ms. Yıldız talking about?**",
  **sec("C", "sentence 3", [
    ("sentence 1", "Uzun süredir tanışmayı rahat olmakla karıştırır; cümle kişiliği anlatmaz."),
    ("sentence 2", "Dış görünüşü anlatan cümleyi kişilik özelliği sanır."),
    ("sentence 4", "Her şeye kendi karar vermek isteyen kişiyi rahat biri sanır; bu tersini gösterir.")]),
  ilke="'Laid-back' kolay sinirlenmeyen, rahat kişidir; kanıt, bu davranışı gösteren cümledir.",
  veri="Yusuf yarım saat gecikiyor, Mert kızmadan gülümsüyor ve kitabını okuduğunu söylüyor.", sonuc="Rahat kişiliği gösteren cümle 3. cümledir.",
  uyaran="belge", gorsel_islev="Dört cümle yalnız dergi sayfasındadır.",
  g=lambda y: F.belge(y, "MY FRIEND MERT", "(1) Mert and I have known each other for six years.\n(2) He is tall, and he always wears a blue cap.\n(3) Last week I was thirty minutes late for the cinema, but he just smiled and said, \"No problem. I read my book.\"\n(4) He always wants to choose the film that we watch.", boy=40, alt="by Yusuf, 8/B")),
11: dict(karar="yenile", kurgu="KG8", baglam_alani="öğrenci değişimi, ev sahibi seçimi", neden="2, 13 ve 14 ile aynı sandviç paylaşma",
  kok="Lena is coming from Germany to stay with a Turkish friend for a week. She writes to the school: \"I like quiet hobbies. Cats make me ill, so I can't stay in a house with a cat. I don't speak Turkish, so I need a friend who speaks good English.\"\n\n**Which student is the best friend for Lena to stay with?**",
  **sec("C", "Selin", [
    ("Ece", "Hobiyi ve İngilizceyi uygun bulur, evde kedi olduğunu gözden kaçırır."),
    ("Defne", "Evcil hayvan ve İngilizce koşuluna bakar, sporun sakin bir uğraş olmadığını atlar."),
    ("Naz", "Hobi ve hayvan koşuluna bakar, İngilizcesinin az olduğunu atlar.")]),
  ilke="Üç ölçüt birlikte aranır: sakin hobi, evde kedi olmaması, iyi İngilizce.",
  veri="Ece'de kedi var, Defne spor yapıyor, Naz az İngilizce biliyor. Selin: balık, satranç ve resim, çok iyi İngilizce.", sonuc="Üç koşulu da sağlayan öğrenci Selin'dir.",
  uyaran="tablo", gorsel_islev="Öğrencilerin üç özelliği yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "Students for the visitor programme", ["Name", "Pets at home", "Free time", "English"], [["Ece", "a cat", "reading, painting", "very good"], ["Defne", "no pets", "basketball, running", "very good"], ["Selin", "two goldfish", "chess, drawing", "very good"], ["Naz", "no pets", "reading, the piano", "just a little"]], ilk_gen=0.17, renk="yesil", H=820)),
12: dict(karar="yenile", kurgu="KG3", baglam_alani="arkadaşlığın zaman çizelgesi", neden="öncüller metinde aynı sözlerle duruyordu, resim süstü",
  kok="Kerem and Ali are making a page about their friendship for the school yearbook. Kerem writes the important years on a line.\nI. They were already friends when Ali moved to Bursa.\nII. They went to the same school after Ali came back.\nIII. They didn't lose contact while Ali was in Bursa.\n\n**Which of the statements are correct according to the page?**",
  **sec("A", "I and III", [
    ("I only", "Bursa yıllarında her pazar çevrimiçi satranç oynamalarını iletişim saymaz."),
    ("II and III", "Aynı yüzme takımını aynı okul sanır ve 2019'daki tanışmayı atlar."),
    ("I, II and III", "'A different school' bilgisini kaçırıp II. öncülü de doğru sayar.")]),
  ilke="Her öncül çizelgedeki yıl ve olayla karşılaştırılır; önce–sonra ilişkisi yıllardan çıkar.",
  veri="2019 tanışma, 2021 taşınma ve çevrimiçi satranç, 2023 dönüş ama farklı okul, 2025 aynı takım.", sonuc="I ve III doğru; farklı okullara gittikleri için II yanlış.",
  uyaran="zaman çizelgesi", gorsel_islev="Olayların yılı ve sırası yalnız çizelgededir.",
  g=lambda y: F.zaman(y, "Kerem and Ali", [("2019", "We met at a swimming course."), ("2021", "Ali moved to Bursa. We played chess online every Sunday."), ("2023", "Ali came back, but he started a different school."), ("2025", "We joined the same swimming team.")], boy=34)),
13: dict(karar="yenile", kurgu="KG14", baglam_alani="atasözü ve okur öyküsü", neden="2, 11 ve 14 ile aynı paylaşma konusu; tek bakışta bulunuyordu", gorsel=None,
  kok="A teen magazine has a page called \"Sayings and Stories\". This month's saying is: \"A friend in need is a friend indeed.\" (in need: when you have a problem)\nThe magazine chooses the reader's story which shows the meaning of the saying.\n\n**Which story should the magazine choose?**",
  **sec("D", "After the storm damaged our house, Mert came every day to help us.", [
    ("Ali lends me his comic books, and I lend him mine every weekend.", "Paylaşmayı atasözünün anlamı sanır; öyküde zor bir durum yoktur."),
    ("Ece and I love the same songs, so we often sing together at school.", "Ortak ilgi alanını gerçek dostluğun ölçüsü sayar, 'in need' koşulunu atlar."),
    ("Naz tells everybody in our class that I'm her best friend.", "Dost olduğunu söylemeyi, zor günde yardım etmekle karıştırır.")]),
  ilke="Atasözü gerçek dostun zor günde belli olduğunu söyler; öyküde hem sorun hem yardım bulunmalıdır.",
  veri="D öyküsünde sorun fırtınanın verdiği zarar, yardım Mert'in her gün gelmesidir.", sonuc="Atasözünü örnekleyen öykü D'dir.", uyaran="metin"),
15: dict(karar="yenile", kurgu="KG8", baglam_alani="dergi danışma köşesi", neden="5. soru ve OYSS 5 ile aynı 'dürüst arkadaş' fikri",
  kok="Aunt Betty answers young readers' letters in a magazine. She doesn't want to suggest something that the reader has already tried.\n\n**Which is the most suitable advice for the writer of this letter?**",
  **sec("B", "Ask him to play one game with you, and then go for a walk together.", [
    ("Tell him that you miss your walks, because he may not know it.", "Yazarın bunu zaten söylediğini ('I've told him') gözden kaçırır."),
    ("Say sorry to him for the argument, and then try to make peace.", "Uzaklaşmayı kavga sanır; mektupta tartışma yoktur."),
    ("Invite him out in the evenings, because he has free time then.", "Arkadaşının akşamları oyun oynadığını kaçırır.")]),
  ilke="Uygun öneri mektuptaki soruna uymalı ve daha önce denenmemiş olmalıdır.",
  veri="Sorun: arkadaşı akşamları oyun oynuyor, dışarı çıkmıyor. Denenen: özlediğini söylemek. Kavga yok.", sonuc="Onun ilgisinden başlayıp yürüyüşe geçen B önerisi uygundur.",
  uyaran="belge", gorsel_islev="Sorun ve daha önce denenen yol yalnız mektuptadır.",
  g=lambda y: K8.sayfa(y, "Dear Aunt Betty,", "My friend Can and I always got on well, and we went for a walk every evening. But now he plays online games all evening and he doesn't want to go out. I've told him that I miss our walks, but he only says, \"Maybe tomorrow.\" We have never had an argument. What can I do?", tur="mektup", imza="Lonely in Sinop")),
20: dict(karar="yenile", kurgu="KG15", baglam_alani="aynı günün iki günlüğü", neden="16 ve OYSS 4 ile aynı 'yalnız öğrenci yeni arkadaş bulur' öyküsü",
  kok="Ece and Naz are friends. They wrote these notes in their diaries on the same evening.\n\n**What can we understand when we read the two notes together?**",
  **sec("A", "Naz couldn't see Ece well, so Ece has got the wrong idea about her.", [
    ("Naz is angry with Ece because Ece broke her glasses the day before.", "'Broke' ve 'angry' sözcüklerini birleştirir; gözlüğü kıran Naz'ın kendisidir."),
    ("Ece saw Naz in the morning, but she didn't want to say hello to her.", "Selam vermeyen kişiyi karıştırır; Ece selam bekleyen taraftır."),
    ("Naz stayed at home that day because she couldn't see without glasses.", "Gözlüksüz görememekten okula gitmediği sonucunu çıkarır; Naz okuldaydı.")]),
  ilke="Bir olayın gerçek nedeni, iki kişinin anlattıkları birleştirilince ortaya çıkar.",
  veri="Ece: Naz selam vermedi, kızgın sanıyorum. Naz: gözlüğüm kırıldı, okulda Ece'yi bulamadım.", sonuc="Naz kızgın değildir, Ece'yi görememiştir; Ece yanılmaktadır.",
  uyaran="belge", gorsel_islev="İki kişinin anlattıkları yalnız günlük sayfalarındadır.",
  g=lambda y: K8.kartlar(y, [("Ece's diary", "ece", "Naz walked past me at the school gate this morning, but she didn't say hello. I waved, and she didn't wave back. I think she is angry with me."), ("Naz's diary", "ikon:gunes_gozlugu", "I broke my glasses last night, and without them everybody looks the same to me. I looked for Ece at school all day, but I couldn't find her. I miss her!")], sutun=2, etiket=False, boy=38)),
}
O = {
1: dict(karar="onar", kurgu="KG17", istem="In front of a school building two 13-year-old boys walk side by side. The boy on the left wears a green striped T-shirt and carries two school bags, one on each shoulder. The boy on the right wears a purple hoodie and has his left arm in a white sling, he carries nothing. Both boys smile at each other. No other people.", parts=[
  ("Write what happened to Can.", "He hurt his arm (in a basketball game).", 2, (1, "Yalnız \"arm\" ya da \"basketball\" yazan cevap 1 puan alır.")),
  ("Explain how Can's problem changed Emre's mornings. Write one or two sentences.", "Emre waits for Can at the bus stop and carries his school bag every morning.", 3, (2, "Çantayı taşıdığını yazıp bunun her sabah olduğunu belirtmeyen cevap 2 puan alır.")),
  ("Next month Can's arm is fine, but Emre is ill at home. Write one thing that Can can do to be a true friend.", "He can take Emre's homework to him. / He can visit him.", 3, (1, "\"Help him\" gibi genel yazıp ne yapacağını söylemeyen cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write why Defne can't go to the cinema.", "She has to look after her little brother.", 2, (1, "Yalnız \"her brother\" yazan cevap 1 puan alır.")),
  ("Explain how Elif solves the problem. Write one sentence.", "She will take a film to Defne's house, so they can watch it together.", 3, (2, "Yalnız filmi ya da yalnız eve gideceğini yazan cevap 2 puan alır.")),
  ("Choose ONE adjective for Elif (caring / stubborn / arrogant). Explain your choice with her words from the messages.", "Caring, because she says \"No problem! I'll bring a film to your house.\"", 3, (1, "\"Caring\" sözcüğünü seçip mesajdan kanıt vermeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Write how many students have three close friends.", "Seven students.", 1, None),
  ("Compare the students with one close friend and the students with two close friends. Use the numbers in the graph.", "Four students have one close friend, but nine students have two. / Five more students have two close friends than one.", 3, (2, "Hangi grubun kalabalık olduğunu yazıp 4 ve 9 sayılarını kullanmayan cevap 2 puan alır.")),
  ("Ali says, \"Most students in 8/D have three or more close friends.\" Decide if he is right. Use the graph.", "He isn't right. 7 + 3 = 10 students have three or more, but 4 + 9 = 13 students have one or two.", 4, (2, "\"He isn't right\" yazıp 10 ile 13'ü ya da 10 ile 23'ü karşılaştırmayan cevap 2 puan alır."))]),
4: dict(karar="yenile", kurgu="KG10", baglam_alani="komşu dede ile arkadaşlık röportajı", neden="T16 ile aynı 'yeni okulda Ali ile tanışma' öyküsü",
  kok="Selin is 13 years old. She wrote about her neighbour Mr. Hasan (82) for the school magazine:\n\"Mr. Hasan was alone in the afternoons, and I was bored after school. One day I saw his chess board, and he taught me how to play. Then I showed him how to make video calls on his phone. Now he talks to his son in Canada every night, and I'm in the school chess team. We tell each other everything.\"",
  parts=[
  ("Write what Mr. Hasan and Selin taught each other.", "Mr. Hasan taught Selin (how to play) chess, and Selin taught him (how to make) video calls.", 3, (2, "İki öğretilenden yalnız birini doğru kişiyle yazan cevap 2 puan alır.")),
  ("Explain how this friendship changed Mr. Hasan's life. Write one sentence.", "He was alone, but now he has a friend and he talks to his son every night.", 3, (1, "Yalnız \"He is happy\" yazıp metindeki değişikliği göstermeyen cevap 1 puan alır.")),
  ("Ali says, \"Real friends must be the same age.\" Decide if Selin's story supports Ali's idea. Give a reason from the text.", "It doesn't support it. Selin is 13 and Mr. Hasan is 82, but they help each other and tell each other everything.", 4, (2, "Desteklemediğini yazıp yaşlardan ya da davranışlardan kanıt vermeyen cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG18", parts=[
  ("Explain the difference between the two texts. Write one sentence.", "In Text A a friend always agrees with you, but in Text B a friend is honest.", 3, (1, "Yalnız bir metnin görüşünü yazan cevap 1 puan alır.")),
  ("Your friend wants to copy your homework. Write what the friend in Text B says to him or her.", "\"I don't think that's a good idea. You won't learn anything. Let's do it together.\"", 3, (1, "Yalnız \"No\" yazıp dürüst bir açıklama yapmayan cevap 1 puan alır.")),
  ("Decide which text describes a better friend. Give ONE reason.", "Text B, because an honest friend helps me see my mistakes. (Text A da gerekçesi tutarlıysa kabul edilir.)", 3, (1, "Metni seçip gerekçe yazmayan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
