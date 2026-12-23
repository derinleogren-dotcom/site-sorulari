# İngilizce 6 · ENG.6.3_Konusma
def R(c, ilke, veri, sonuc, **k): return dict(karar="onar", **(c if "secenekler" in c else {"celdiriciler": c}), ilke=ilke, veri=veri, sonuc=sonuc, **k)
def N(kg, alan, neden, kok, s, ilke, veri, sonuc, **k):
    if "g" not in k and not k.pop("kal", 0): k["gorsel"] = None
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
def P(kg, parts, **k): return dict(karar="onar", kurgu=kg, parts=parts, **k)
def Y(kg, alan, neden, kok, parts, **k):
    if "g" not in k and not k.pop("kal", 0): k["gorsel"] = None
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, parts=parts, **k)
BT = []
BO = []
T = {
1: R(sec("B", "Words for the character's appearance and personality", [("The time and channel of her favourite cartoon", "'Favourite cartoon' sözüne takılır; kartta program saati istenmiyor."), ("A long text to read aloud to the class", "Konuşmayı metin okumak sanır; kart konuşma için maddeler veriyor."), ("Pictures of the clothes in her own wardrobe", "'Clothes' maddesini kendi giysileri sanır; kartta karakterin giysisi isteniyor.")]),
  "Konuşmaya hazırlık, görev kartının istediği bilgilere uygun sözcük toplamakla başlar.", "Kart görünüş (hair, eyes, clothes), kişilik (two adjectives) ve neden istiyor.", "Elif önce karakterin görünüşü ve kişiliği için sözcük hazırlamalıdır.", kurgu="KG9"),
2: N("KG18", "aile üzerine sınıf oyunu", "Kart okuyarak 'look like' cevabı bulma işi 14 ve Sözcük birimindeki sorularla aynı",
  "In a speaking game, each student takes a question card and answers it with a reason. Elif's card says: <i>\"Who is the most patient person in your family?\"</i>\n\n**Which answer gives the best reason for the question on Elif's card?**",
  sec("B", "My grandpa. He answers all my questions calmly.", [("My grandpa. He's 72 and he's got grey hair.", "Kişiyi tanıtmayı gerekçe sanır; yaş ve saç rengi sabrı göstermez."), ("My sister. She's taller than my mum and dad.", "'The most' ile karşılaştırma bekler ama kişilik yerine boyu karşılaştırır."), ("My uncle. He gets angry in long queues.", "Davranış anlatan cevabı seçer; kuyrukta kızan kişi sabırlı değildir.")]),
  "Kişilik sıfatı, o özelliği gösteren bir davranışla desteklenir.", "'Patient' sabırlı demektir; bütün sorulara sakince cevap vermek sabır gösterir.", "En uygun gerekçe B'dedir.",
  uyaran="metin"),
3: N("KG8", "tahmin oyunu kartları", "2 ile aynı kart okuma işi; 'What is he like?' sorusu Dil Bilgisi biriminde de var",
  "Zeynep and Can play a guessing game. Can chooses one character, and Zeynep asks questions:\n\nZeynep: \"Has he got curly hair?\" – Can: \"Yes, he has.\"\nZeynep: \"Is he wearing glasses?\" – Can: \"No, he isn't.\"\nZeynep: \"Is he wearing a hat?\" – Can: \"Yes, he is.\"\n\n**Which character did Can choose?**",
  sec("A", "Tom", [("Max", "İlk ve son cevabı kullanır, 'glasses' sorusunun olumsuz cevabını atlar."), ("Leo", "Son soruyu hesaba katmaz; bu karakterin şapkası yoktur."), ("Sam", "Saç sorusunu atlar; bu karakterin saçı düzdür.")]),
  "Her soru–cevap çifti bazı karakterleri eler; üç cevaba birden uyan kişi kalır.", "Kıvırcık saç: Tom, Max, Leo. Gözlüksüz: Tom, Leo. Şapkalı: Tom.", "Üç cevaba da uyan karakter Tom'dur.",
  uyaran="tablo", gorsel_islev="Karakterlerin özellikleri yalnız oyun tablosundadır.",
  g=lambda y: F.tablo(y, "Guess the Character!", ["Character", "Hair", "glasses", "hat"], [["Tom", "curly", "N", "Y"], ["Max", "curly", "Y", "Y"], ["Leo", "curly", "N", "N"], ["Sam", "straight", "N", "Y"]], boy=38)),
4: R({"A": "Can'ın öneriyi, Ece sorununu söylemeden önce verdiğini düşünür.", "B": "Soruyu doğru yere koyar ama öneriyi Ece'nin cevabından önceye alır.", "C": "'Thanks, I will' cevabını önerinin önüne koyar; teşekkür öneriden sonra gelir."},
  "Konuşmada sıra şöyledir: sorma, sorunu söyleme, öneri, teşekkür.", "2 soru → 4 sorun ('I've got a terrible headache') → 1 öneri → 3 teşekkür.", "Doğru sıra 2 – 4 – 1 – 3'tür.", kurgu="KG17"),
5: N("KG9", "okul servisinde unutulan mont", "17 ile aynı 'havaya uygun giysi' önerisi; resimde mont yolun ortasında duruyor",
  "Kerem has left his jacket on the school bus. There are four jackets in the driver's box, and number 2 is Kerem's. He calls the driver and describes his jacket.\n\n**What should Kerem say so that the driver finds the right jacket?**",
  sec("A", "It's blue. It's got a hood and two pockets.", [("It's blue. It's got a hood and a zip.", "Renk ve kapüşonu yeterli sayar; bu tarif 1 numaraya da uyar."), ("It's blue. It's got two pockets and a zip.", "Kapüşonu söylemez; bu tarif 3 numaraya da uyar."), ("It's got a hood, two pockets and a zip.", "Rengi söylemez; bu tarif 4 numaraya da uyar.")]),
  "İyi bir tarif, eşyayı benzerlerinden ayıran bilgilerin hepsini içerir.", "Mavi + kapüşon: 1 ve 2. Mavi + iki cep: 2 ve 3. Kapüşon + iki cep: 2 ve 4.", "Üç özelliği birden söyleyen A cümlesi yalnız 2 numarayı gösterir.",
  uyaran="tablo", gorsel_islev="Montların ortak ve farklı özellikleri yalnız tablodadır.",
  g=lambda y: F.tablo(y, "Jackets on the School Bus", ["Number", "Colour", "Hood", "Pockets", "Zip"], [["1", "blue", "yes", "four", "yes"], ["2 (Kerem's)", "blue", "yes", "two", "yes"], ["3", "blue", "no", "two", "yes"], ["4", "green", "yes", "two", "yes"]], boy=36)),
6: R(sec("D", "I don't like water, so I never swim.", [("I've got long black hair and brown eyes.", "Afişin ilk maddesini okumaz; bu cümle oradaki bilgiyle aynıdır."), ("I study hard, and I'm friendly.", "'Hard-working' ile 'study hard' arasındaki anlam yakınlığını görmez."), ("I love drawing, and my hero is my grandma.", "'Grandma' ile 'grandmother' sözcüklerinin aynı kişiyi anlattığını bilmez.")]),
  "Sunumdaki cümleler afişteki bilgilerle aynı anlamı taşımalıdır.", "Afişte 'I love drawing and swimming.' yazıyor.", "'I never swim' bu bilgiyle çelişir; D cümlesi uygun değildir.", kurgu="KG15",
  kok="Zeynep is presenting her \"Who Am I?\" poster to the class.\n\n**Which sentence is NOT suitable for her talk?**"),
7: R(sec("B", "No, I'm not. He's a bit taller than me.", [("Yes, I am. I'm the tallest in my family.", "Kerem'in başının babasından yukarıda olduğunu sanır; en uzun kişi annedir."), ("No, I haven't. He's got longer legs.", "'Are you' sorusuna 'haven't' ile kısa cevap verir."), ("Yes, he is. He's taller than my mum.", "Soru Kerem'i sorarken 'he' ile cevap verir; anne babadan uzundur.")]),
  "'Are you …?' sorusunun kısa cevabı 'I am / I'm not' ile kurulur; bilgi çizelgeden alınır.", "Çizelgede en uzun anne, sonra baba, en kısa Kerem.", "Kerem babasından kısa olduğu için B cevabı doğrudur.", kurgu="KG15",
  kok="Kerem's family made a height chart on the wall at home. Can looks at it and asks: \"Kerem, are you taller than your dad?\"\n\n**Which reply is correct according to the height chart?**"),
8: R(sec("C", "In this picture, a girl is walking in the rain with an umbrella.", [("In this picture, a girl is waiting for the school bus at home.", "Yaya geçidini otobüs durağı sanır; kız evde değil sokaktadır."), ("In this picture, the traffic light is next to the houses.", "Küçük bir ayrıntıyla başlar; ana kişiyi ve olayı söylemez."), ("In this picture, a girl is buying an umbrella from a shop.", "Şemsiyeyi görür ama kızın ne yaptığını yanlış söyler.")]),
  "Resim anlatmaya resmin tamamını veren genel bir cümleyle başlanır: kim, nerede, ne yapıyor.", "Kız sokakta, açık şemsiyesiyle karşıya geçiyor.", "Kişiyi ve olayı birlikte söyleyen C cümlesi başlangıca uygundur.", kurgu="KG8",
  istem="A town street on a grey rainy day with clear rain lines and puddles on a zebra crossing. One girl aged 11 with short dark hair, a green jacket, a brown skirt and black tights walks across the street under an open blue umbrella. A row of houses and one traffic light in the background. Do not show other people, shops or a bus."),
9: R(sec("C", "Don't worry. You can do better next time.", [("OK smarty pants, stop showing off!", "Deyimi övgü sanır; bu söz bilgiçlik taslayan kişiye söylenir."), ("You're full of beans this morning!", "Deyimin 'çok enerjiksin' anlamını bilmez; Ali üzgündür."), ("I got 95. It was very easy for me.", "Notları konuşmayı destek sanır; bu söz Ali'yi daha çok üzer.")]),
  "Üzgün bir arkadaşa söylenen kibar söz onu anlar ve cesaret verir.", "Ali 45 almış ve üzgün; öğretmen notunda 'You can do it!' yazıyor.", "Ali'yi destekleyen cümle C'dir.", kurgu="KG8"),
10: R(sec("D", "Most students think a friend should be honest.", [("Most students think a friend should be funny.", "Grafikteki en kısa sütunu (6) en uzun sanır."), ("More students chose funny than kind.", "'More … than' yönünü ters kurar; kind 8, funny 6 kişidir."), ("Fewer students chose honest than kind.", "'Fewer' sözcüğünü 'more' anlamında kullanır; honest 12 kişidir.")]),
  "Grafik anlatılırken 'most', 'more than' ve 'fewer than' sütun uzunluklarına uymalıdır.", "honest 12, kind 8, funny 6 öğrenci.", "En uzun sütun 'honest' olduğu için D cümlesi doğrudur.", kurgu="KG7"),
11: R({"A": "Yalnız içecek önerisini tavsiye sayar; dinlenme ve mont önerilerini atlar.", "B": "Dondurmanın boğaza iyi geldiğini düşünür; kartta boğaz ağrısı ve ateş var.", "D": "Cümle yapısı doğru olan her öneriyi uygun sayar, anlamına bakmaz."},
  "Öneri hem hastalık kartına hem de o günkü havaya uygun olmalıdır.", "Boğaz ağrısı ve ateş: ılık su, yatak. Kar ve 2 °C: montsuz dışarı çıkmama. Dondurma boğaza uygun değil.", "Uygun öneriler I, II ve III'tür.", kurgu="KG15"),
12: R(sec("A", "Yes, please. I'm looking for a red jumper, size S.", [("Yes, please. I'm looking for a red jumper, size L.", "Listedeki 'size S' bilgisini okumaz, başka bir beden söyler."), ("Yes, please. I'd like a pair of red socks, size S.", "Listedeki iki ürünü karıştırır; çorabın rengi siyahtır."), ("No, thanks. I've already got a red jumper.", "Kazağı alınacak değil, sahip olunan eşya sanır.")]),
  "Mağazada istek, listedeki ürün, renk ve bedenle birlikte söylenir.", "Liste: a red jumper (size S), black socks, a birthday card.", "Listeye tam uyan cevap A'dır.", kurgu="KG15"),
13: N("KG9", "okul radyosunda oyuncuyla söyleşi", "Kökteki 'hair' sözcüğünü şıkta bulunca çözülüyordu; öteki üç soru konu dışıydı",
  "A young actor visits Defne's school. Defne is going to talk to him on the school radio. The listeners want to learn about his <b>personality</b>.\n\n**Which question should Defne ask?**",
  sec("A", "How do your friends describe your character?", [("How tall are you, and what size are your shoes?", "Kişiliği dış görünüşle karıştırır; boy ve ayakkabı numarası sorar."), ("What are you wearing in your new film?", "Oyuncuya uygun diye seçer; soru giysisini öğrenmek içindir."), ("Whose photo have you got in your wallet?", "Kişisel görünen her soruyu kişilik sorusu sayar.")]),
  "Kişilik sorusu, kişinin nasıl biri olduğunu öğrenmeyi sağlar; 'character' ile 'personality' yakın anlamlıdır.", "B boy ve numara, C giysi, D cüzdandaki fotoğraf; A arkadaşlarının karakterini nasıl anlattığı.", "Defne A sorusunu sormalıdır.",
  uyaran="metin"),
14: R(sec("C", "I felt happy on Monday, but I was tired on Friday.", [("I was tired on Monday, but I felt happy on Friday.", "Pazartesi ile cumanın duygularını yer değiştirir."), ("I felt calm on Monday, and I was sad on Friday.", "Çarşamba satırını pazartesi sanır; tabloda 'sad' yoktur."), ("I was happy on Wednesday, but I felt calm on Friday.", "Satırları bir gün kaydırarak okur; çarşamba 'calm' yazar.")]),
  "Tablodaki her duygu, kendi günüyle birlikte söylenir.", "Pazartesi happy, çarşamba calm, cuma tired.", "Tabloya uyan cümle C'dir.", kurgu="KG7"),
15: R(sec("D", "who he/she is → what he/she looks like → why I admire him/her", [("what he/she looks like → who he/she is → why I admire him/her", "Kahramanın kim olduğunu söylemeden görünüşünü anlatır."), ("who he/she is → what he/she looks like → where he/she lives", "Son adımı değiştirir; kart hayranlık nedenini istiyor."), ("who he/she is → why I admire him/her → my favourite clothes", "Görünüş adımını atlar, kendi giysilerini ekler.")]),
  "Konuşma planı, görev kartındaki adımları aynı sırayla izler.", "Kart: 1 kim, 2 nasıl görünür, 3 neden hayransın.", "Üç adımı sırasıyla içeren plan D'dir.", kurgu="KG17"),
16: R(sec("B", "Sorry, what does \"generous\" mean?", [("Sorry, how do you spell \"generous\"?", "Anlam sormak yerine sözcüğün yazılışını sorar."), ("Sorry, can you speak more loudly?", "Kerem'in duymadığını sanır; sorun sözcüğün anlamıdır."), ("Sorry, can you share your lunch?", "Öğretmenin örneğindeki 'shares her lunch' sözüne takılır.")]),
  "Bilinmeyen sözcüğün anlamı 'What does … mean?' ile sorulur.", "Öğretmen 'generous' diyor; Kerem sözcüğün anlamını bilmiyor.", "Kerem'in sorusu B'dir.", kurgu="KG9"),
17: N("KG7", "küçük kardeşe sözcük açıklama", "5 ile aynı 'havaya uygun giysi' işi; resimde şapka ve gözlük havada duruyor",
  "Kerem's little sister, Duru, is six. She hears in a cartoon: <i>\"The rabbit is very independent.\"</i> She asks Kerem what the word means. Kerem wants to give an easy example.\n\n**What should Kerem say to Duru?**",
  sec("D", "It gets dressed and ties its shoes without any help.", [("It shares its food and toys with all its friends.", "'Independent' sözcüğünü 'generous' (cömert) ile karıştırır."), ("It jumps and tells jokes, so everyone laughs.", "Sözcüğü 'funny' (komik) anlamında açıklar."), ("It always asks its mum before it does something.", "Sözcüğün tersini anlatır; annesine soran kişi bağımsız davranmaz.")]),
  "'Independent' kendi işini başkasına gerek duymadan yapan demektir.", "'Without any help' yardımsız demektir; giyinmek ve ayakkabı bağlamak küçük bir çocuğun anlayacağı örnektir.", "Doğru açıklama D'dir.",
  uyaran="metin"),
18: R({"B": "Yakınlık sözcüğüne bakar; notlarda 'short' ve 'grey hair' yazıyor.", "C": "Son notu söylemekle yetinir, görünüş notlarını atlar.", "D": "İlk iki nottan birini kullanır, 'kind' yerine başka sıfat ekler."},
  "Not kartındaki her madde konuşma cümlesinde yer almalıdır.", "Notlar: short, grey hair, kind.", "Üç notu da kullanan cümle A'dır.", kurgu="KG15"),
19: R(sec("B", "I spoke clearly, but I need to look at the class more.", [("My friend's talk was funny, and everyone laughed.", "Bir değerlendirme görür ama bu Elif'in değil arkadaşının konuşmasıdır."), ("My talk was about my cousin, and she's very social.", "Konuşmanın konusunu söylemeyi değerlendirme sanır."), ("My next talk is on Monday, and it's about clothes.", "Gelecek planını, geliştirilecek yön sanır.")]),
  "Öz değerlendirme, kişinin kendi konuşmasındaki iyi yönü ve geliştireceği yönü söyler.", "'I spoke clearly' iyi yön, 'I need to look at the class more' geliştirilecek yöndür.", "Öz değerlendirme cümlesi B'dir.", kurgu="KG8"),
20: R({"A": "Buluşma yerini duyup park hakkında konuşur, soruya cevap vermez.", "B": "Kendini tanıtır ama yaş, uzaktan bakan birinin görebileceği bilgi değildir.", "D": "Resimdeki başka bir kızın giysilerini Defne'ninki sanır."},
  "'How can I find you?' sorusu, uzaktan görülebilen bir özellik ister.", "Resimde adı yazan Defne kırmızı ceket ve mavi kot giyiyor.", "Ayşe'nin onu bulmasını sağlayan cevap C'dir.", kurgu="KG15"),
}
O = {
1: P("KG7", [
  ("Write three sentences that you will say: one about his appearance, one about his clothes and one about his personality.", "He has got a moustache. He is wearing a cap, a checked shirt and boots. I think he is hard-working.", 6, (4, "Doğru ve resme uygun her cümle 2 puandır; iki cümle yazan cevap 4 puan alır.")),
  ("Explain why you chose that personality adjective. Use one detail in the picture.", "I think he is hard-working because he is in the field and he is wearing work boots.", 3, (1, "Sıfatı yineleyip resimden bir ayrıntı göstermeyen cevap 1 puan alır."))]),
2: P("KG17", [
  ("Write why Kerem has got a stomachache. Use his second message.", "Because he ate two burgers, a big bag of chips and three ice creams yesterday.", 3, (1, "Yalnız \"food\" gibi genel bir neden yazan cevap 1 puan alır.")),
  ("Write two pieces of advice for Kerem. Use \"should\" and \"shouldn't\".", "You should drink some water and rest. You shouldn't eat junk food today.", 4, (2, "Doğru ve uygun her öneri 2 puandır; yalnız birini yazan cevap 2 puan alır."))]),
3: P("KG2", [
  ("Write your answer to: \"What does Ayşe look like?\"", "She has got long brown hair and green eyes.", 2, (1, "Yalnız saçı ya da yalnız gözü yazan cevap 1 puan alır.")),
  ("Write your answer to: \"What is Ayşe like?\"", "She is helpful and shy.", 2, (1, "Karttaki iki kişilik özelliğinden birini yazan cevap 1 puan alır.")),
  ("Your friend says, \"The two questions are the same.\" Explain the difference between them.", "The first question asks about appearance, but the second question asks about personality.", 4, (2, "Yalnız bir sorunun neyi sorduğunu açıklayan cevap 2 puan alır."))]),
4: Y("KG1", "okul gezisi için ayakkabı seçimi", "Mağaza konuşması T12'de var; soru yalnız kalıp cümle istiyordu",
  "Yusuf needs trainers for a two-day walking trip with his class. His feet are size 38, and he has got 900 liras. You are with him in the shop. The shop has got two pairs in the window.",
  [("Compare the two pairs. Write two sentences with comparative adjectives.", "The blue trainers are cheaper than the white trainers. The white trainers are heavier than the blue trainers.", 4, (2, "Tabloya uygun ve doğru kurulan her karşılaştırma 2 puandır.")),
   ("Tell Yusuf which pair he should buy. Give two reasons from the table.", "You should buy the blue trainers because they are lighter, and you've got 900 liras.", 4, (2, "Doğru çifti seçip yalnız bir neden yazan cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Ayakkabıların fiyatı ve ağırlığı yalnız tablodadır.",
  g=lambda y: F.tablo(y, "Trainers · Size 38", ["", "Blue trainers", "White trainers"], [["Price", "850 liras", "1,200 liras"], ["Weight", "450 grams", "700 grams"], ["Pocket for a key", "no", "yes"]], boy=36)),
5: P("KG8", [
  ("Write one thing that you did well in your talk.", "I used many adjectives. / I spoke clearly.", 2, (1, "\"It was good\" gibi, neyin iyi olduğunu söylemeyen cevap 1 puan alır.")),
  ("Write one thing that you want to improve. Explain how you will do it.", "I want to speak more slowly. I will practise with my sister at home.", 4, (2, "Geliştirilecek yönü yazıp nasıl yapacağını açıklamayan cevap 2 puan alır."))]),
}
