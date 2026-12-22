# İngilizce 6 · ENG.6.3_Yazma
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
1: R(sec("B", "old, short, grey hair, glasses, kind", [("old, tall, grey hair, glasses, kind", "'Height: short' satırını okumaz, öteki sözcükleri yeterli bulur."), ("old, short, grey hair, a beard, funny", "Resimdeki yüze bakıp karttaki 'glasses' ve 'kind' bilgisini atlar."), ("young, short, blond hair, glasses, kind", "Yaş (72) ve saç satırlarını karttan kontrol etmez.")]),
  "Yazmadan önce hazırlanan sözcük listesi, karttaki bilgilerin her birini karşılar.", "Kart: 72 yaş → old; short; hair grey; glasses; kind.", "Beş bilgiyi de karşılayan liste B'dir.", kurgu="KG7"),
2: R(sec("A", "Jeans and a green jacket", [("Jeans and a brown jacket", "Saç ve göz rengi olan 'brown' sözcüğünü cekete taşır."), ("A green skirt and a jacket", "'Green' sıfatını yanlış giysiyle eşler; metinde etek yok."), ("A long green jacket and trainers", "'Long' sıfatını saçtan alıp cekete verir; ayakkabıdan söz edilmiyor.")]),
  "'Usually wears' ile başlayan cümle, kişinin çoğu zaman ne giydiğini söyler.", "Model metin: 'She usually wears jeans and a green jacket.'", "Elif genellikle kot ve yeşil ceket giyer.", kurgu="KG3"),
3: R({"A": "'Cheerful and generous' sıfatlarının kişiliği anlattığını görmez.", "C": "Kuzenle ilgili bilgi verildiği için adresinin de yazıldığını varsayar.", "D": "Metni sonuna kadar okumadan üç bilgiyi de var sayar."},
  "İyi bir betimleme görünüşü, giysiyi, kişiliği ve duyguyu anlatır; özel bilgi (adres) gerekmez.", "Görünüş: short, curly red hair, green eyes. Kişilik: cheerful, generous. Adres yok.", "Metin için I ve II doğrudur.", kurgu="KG3"),
4: R({"A": "Cümleleri numara sırasıyla bırakır; kişi tanıtılmadan giysi anlatılmaz.", "B": "Sevme nedenini görünüşten önce yazar; plan onu son adıma koyuyor.", "D": "Görünüşle başlar; okur 'She' ile kimin anlatıldığını bilemez."},
  "Her cümle, plandaki bir adımın sorusuna cevap verir.", "Adım 1 kim → (2); adım 2 görünüş → (4); adım 3 giysi → (1); adım 4 neden → (3).", "Plana uyan sıra 2 – 4 – 1 – 3'tür.", kurgu="KG17"),
5: R(sec("B", "My favourite clothes are my blue T-shirt and my red trainers.", [("I bought my red trainers from a small shop last month.", "Bir ayrıntıyla başlar; paragrafın konusunu söylemez."), ("Blue and red are two of the most popular colours in the world.", "Renk sözcüklerini görüp konunun renkler olduğunu sanır."), ("My blue T-shirt is on my bed, next to my teddy bear.", "Resimdeki eşyanın yerini yazar; en sevdiği giysiyi belirtmez.")]),
  "Konu cümlesi, paragrafın bütününde ne anlatılacağını söyler.", "Konu 'my favourite clothes'; resimde mavi tişört ve kırmızı spor ayakkabı var.", "İki giysiyi de konu olarak tanıtan cümle B'dir.", kurgu="KG8"),
6: R({"A": "Noktalamayı düzeltir ama tekil 'brother' ile 'have got' bırakır.", "B": "'Has got' biçimini düzeltir; büyük harfi ve 'wears' ekini unutur.", "C": "'Wears' yerine yardımcı fiili olmayan 'wearing' yazar."},
  "Düzeltmede büyük harf, özne–fiil uyumu ve nokta birlikte kontrol edilir.", "Taslaktaki hatalar: my → My, have got → has got, wear → wears, sonda nokta yok.", "Bütün hataları düzelten cümle D'dir.", kurgu="KG4"),
7: R({"B": "Resimde soldaki kız olan Ece'yi Ayşe sanır.", "C": "En sağdaki Defne'nin giysilerini Ayşe'ye verir.", "D": "Lacivert montlu Yusuf'un giysilerini yazar."},
  "Kişi, resmin altındaki adla bulunur; sonra giysi ve renk sözcükleri eşlenir.", "Ayşe'nin üstünde kahverengi mont, kahverengi etek ve bot var.", "Ayşe'yi doğru anlatan cümle A'dır.", kurgu="KG7"),
8: R(sec("A", "Emre has got short black hair and brown eyes. He is hard-working.", [("Emre has got short black hair and brown eyes. He is a bit lazy.", "Görünüşü doğru aktarır, 'hard-working' sözcüğünün tersini yazar."), ("Emre has got short brown hair and black eyes. He is hard-working.", "Saç ile göz renklerini birbirinin yerine yazar."), ("Emre has got long black hair and brown eyes. He is hard-working.", "Karttaki 'short' bilgisini kontrol etmez.")]),
  "Karttaki her bilgi, yazıda aynı anlamla yer almalıdır.", "Kart: hair short, black; eyes brown; personality hard-working.", "Üç bilgiyi de doğru aktaran cümle A'dır.", kurgu="KG7"),
9: R(sec("C", "but", [("and", "İki bilgi arasındaki zıtlığı fark etmez, yalnız ekler."), ("because", "İkinci cümleyi utangaçlığın nedeni sanır."), ("so", "İkinci cümleyi utangaçlığın sonucu sanır.")]),
  "Birbirine zıt iki bilgi 'but' ile bağlanır.", "Sınıfta 'shy and quiet', yakın arkadaşlarıyla 'very friendly, talks a lot'.", "Zıtlık olduğu için boşluğa 'but' gelir.", kurgu="KG15",
  kok="Elif's classmates wrote two facts about her on a card. Ece wants to join the two facts in one sentence:\n\n\"Elif is shy in class, ______ she is very friendly with her best friends.\"\n\n**Which word joins the two facts on the card best?**"),
10: R({"A": "Panodaki her notun paragrafa girmesi gerektiğini düşünür.", "B": "Görünüş notlarını birleştirir ama hava notunun konu dışı olduğunu görmez.", "D": "Öğretmenin bütün önerilerini doğru sayar, notun konusuna bakmaz."},
  "Paragrafta aynı konudaki notlar bir araya gelir, konu dışı not çıkarılır.", "'She has got long black hair' ve 'She is tall and slim' görünüş; 'It is sunny today' konu dışı; 'I love her because …' son cümledir.", "Yararlı öneriler I ve III'tür.", kurgu="KG8"),
11: R(sec("D", "Most students need help with personality words.", [("Most students need help with clothes words.", "En kısa sütunu (4) en uzun sanır."), ("More students need help with clothes than appearance.", "'More … than' yönünü ters kurar; 4, 8'den azdır."), ("The same number need help with appearance and clothes.", "Yan yana olmayan iki sütunu eşit görür; 8 ve 4'tür.")]),
  "Sınıfın yazılarındaki ortak gereksinim, en uzun sütundan okunur.", "personality 12, appearance 8, clothes 4 öğrenci.", "En çok kişilik sözcüklerinde yardıma gerek var.", kurgu="KG3"),
12: R({"A": "'Name: Pamuk' satırını okumaz.", "C": "Son satırdaki 'Call: 555 01 23' bilgisini telefon numarası saymaz.", "D": "'Last seen: Green Park' ifadesinin yer bildirdiğini anlamaz."},
  "Kayıp ilanı, hayvanı tanıtan en belirgin özelliği içermelidir.", "İlanda ad, son görüldüğü yer, kuyruk, burun ve telefon var; renk yok.", "Eksik bilgi kedinin rengidir.", kurgu="KG9"),
13: N("KG9", "sokağın en yardımsever kişisi", "Resme bakıp konuyu söyleme işi; sahil sahnesi ve havada duran şapka Konuşma ile aynı",
  "Emre is going to write a paragraph with the title \"The Most Helpful Person in My Street\". He hasn't chosen the person yet.\n\n**What should Emre do before he starts to write?**",
  sec("B", "Ask his neighbours who helps them and how", [("Describe the houses and trees in his street", "Başlıktaki 'street' sözcüğüne takılır; konu bir kişidir."), ("Check the full stops and capital letters", "Yazı bittikten sonra yapılacak işi hazırlık sanır."), ("Read his friend's paragraph about a pet", "Örnek okumayı hazırlık sayar ama metnin konusu farklıdır.")]),
  "Yazmaya hazırlık, konu için gerekli bilgiyi toplamaktır.", "'Most helpful' kararı için kimin, nasıl yardım ettiği bilinmelidir.", "Emre önce komşularından bilgi toplamalıdır.",
  uyaran="metin"),
14: N("KG15", "iki kuzen bilgi kartı", "Sıfat–isim sırası Dil Bilgisi T10'da da var; resim cümleyi çözmeye katkı vermiyor",
  "Ece writes about her two cousins. She wants to use the ages <b>and</b> the heights on her card in one sentence.\n\n**Which sentence is correct?**",
  sec("C", "Mert is older than Kaan, but Kaan is taller.", [("Mert is older and taller than Kaan.", "Yaşı büyük olanın boyunun da uzun olacağını varsayar."), ("Kaan is older than Mert, but Mert is taller.", "İki kuzenin bilgilerini yer değiştirir."), ("Mert is younger than Kaan, but he is taller.", "'Younger' sözcüğünü büyük yaş için kullanır, boyu da ters okur.")]),
  "İki bilgi zıt yönde ise iki karşılaştırma 'but' ile bağlanır.", "Yaş: Mert 13, Kaan 12. Boy: Mert 149 cm, Kaan 152 cm.", "Mert yaşça büyük, Kaan boyca uzundur; C doğrudur.",
  uyaran="tablo", gorsel_islev="Kuzenlerin yaşı ve boyu yalnız karttadır.",
  g=lambda y: F.tablo(y, "My Cousins", ["", "Mert", "Kaan"], [["Age", "13", "12"], ["Height", "149 cm", "152 cm"]], boy=40)),
15: R(sec("D", "I'm tall and I've got curly brown hair. I'll wear a yellow jacket.", [("I'm twelve years old and I live with my parents and my sister.", "Kendini tanıtır; Tom'un uzaktan göreceği bir bilgi vermez."), ("I'm friendly and funny. We can visit lots of places together.", "Kişiliğini anlatır; havaalanında tanınmayı sağlamaz."), ("I'm very excited too! My dad and I will come by car at 3 p.m.", "Saat ve araç bilgisi verir, nasıl göründüğünü yazmaz.")]),
  "Yanıt, e-postadaki soruya göre yazılır: 'How can I find you at the airport?'", "Tom hiç görmediği birini bulacak; görünüş ve giysi bilgisi gerekir.", "Soruyu cevaplayan yanıt D'dir.", kurgu="KG8"),
16: R(sec("A", "I described my friend well, but next time I will use more adjectives.", [("My friend has got green eyes, and she always wears colourful clothes.", "Yazının içinden bir cümleyi, yazı hakkında düşünce sanır."), ("My friend read my paragraph, and then she read it to her brother.", "Yazıyla ilgili bir olay anlatır; değerlendirme yapmaz."), ("Next time we will write about our favourite animals in the lesson.", "'Next time' sözünü görür; bu bir hedef değil ders bilgisidir.")]),
  "Kendi yazısını değerlendiren cümle, iyi yönü ve gelecek hedefini söyler.", "'I described my friend well' iyi yön, 'next time I will use more adjectives' hedeftir.", "Yazı üzerine düşünen cümle A'dır.", kurgu="KG8"),
17: R({"A": "Karttaki 'tall' ve 'moustache' bilgilerini 'short' ve 'beard' ile karıştırır.", "B": "Boyu doğru bulur ama 'Hair: short' satırını okumaz.", "C": "Kişilik notunu görünüş başlığına yazar."},
  "'Appearance' başlığının altına yalnız dış görünüşle ilgili notlar gelir.", "Kart: height tall; hair short, black; face a moustache; personality patient.", "Karta ve başlığa uyan not 'tall, with a moustache'dır.", kurgu="KG15"),
18: N("KG7", "ressam teyzeyi tanıtan pano yazısı", "Evcil hayvan tablosu tema dışı; virgül kuralı Tema 4 Yazma T18'de de var",
  "Zeynep writes a text for the family board: <i>\"My aunt is a painter. My aunt has got brilliant ideas. Everybody loves my aunt.\"</i> Her brother says, \"You use 'my aunt' three times. Change the second and the third.\"\n\n**Which text follows her brother's advice correctly?**",
  sec("A", "My aunt is a painter. She has got brilliant ideas. Everybody loves her.", [("My aunt is a painter. She has got brilliant ideas. Everybody loves she.", "Fiilden sonra gelen sözcüğü de 'she' olarak bırakır."), ("My aunt is a painter. Her has got brilliant ideas. Everybody loves her.", "'Her' sözcüğünü cümlenin öznesi olarak kullanır."), ("My aunt is a painter. It has got brilliant ideas. Everybody loves it.", "Türkçede tek olan 'o' sözcüğünü 'it' ile karşılar.")]),
  "Kadın bir kişi için özne 'she', fiilden sonra gelen nesne 'her' olur.", "2. cümlede 'my aunt' özne → She; 3. cümlede fiilden sonra → her.", "Tekrarı doğru gideren metin A'dır.",
  uyaran="metin"),
19: N("KG7", "bilgisayar oyunu karakteri", "Yatakta hasta çocuk sahnesi Dinleme T15 ile aynı; cevap resme bakınca hemen bulunuyordu",
  "Kerem designs a character for his computer game. Now he is writing one sentence about him for the first screen. He wants to use the strong side <b>and</b> the weak side on his character sheet.\n\n**Which sentence should Kerem write?**",
  sec("B", "Rüzgar runs faster than a car, but he can't wait for his friends.", [("Rüzgar runs faster than a car, and he waits calmly for everybody.", "'Impatient' sözcüğünü 'sabırlı' diye anlar."), ("Rüzgar has got the strongest arms in the city, but he isn't tidy.", "Güçlü yanı bacak yerine kola verir, zayıf yanı değiştirir."), ("Rüzgar wears a blue suit, and he has got a silver chain.", "Karakterin güçlü ve zayıf yanını değil görünüşünü yazar.")]),
  "Karakter kartındaki sıfatlar, örnek davranışlarla cümleye dönüştürülür; zıt yanlar 'but' ile bağlanır.", "Strong side: very fast legs → runs faster than a car. Weak side: impatient → can't wait.", "İki yanı da doğru anlatan cümle B'dir.",
  uyaran="tablo", gorsel_islev="Karakterin özellikleri yalnız karakter kartındadır.",
  g=lambda y: F.tablo(y, "CHARACTER SHEET", ["Name", "Rüzgar"], [["Appearance", "a blue suit, a silver chain"], ["Strong side", "very fast legs"], ["Weak side", "impatient"]], boy=38, renk="#C9503F")),
20: N("KG18", "öğretmen geri bildirimi", "3 ve 10 ile aynı üç öncüllü biçim; 'en büyük el yazısı' öncülü bariz yanlıştı",
  "Can writes about his friend: <i>\"Elif has got long brown hair. She usually wears a green jacket. I like her a lot.\"</i> Ms Kaya writes under his text: <i>\"I can see Elif, but I don't know her character. Add one example.\"</i>\n\n**Which sentence should Can add to his text?**",
  sec("B", "She listens to me and never tells my secrets.", [("She has got a new pair of white trainers.", "Yeni bir örnek ekler ama yine giysiyi anlatır."), ("She is the tallest girl in our class.", "'Character' sözcüğünü görünüş sanıp boyu yazar."), ("She is in 6A, and she sits next to Naz.", "Kişiyi tanıtan her bilgiyi kişilik örneği sayar.")]),
  "'Character' kişilik demektir; kişilik, yapılan davranışlarla gösterilir.", "Metinde saç, giysi ve duygu var; kişiliği gösteren davranış yok.", "Güvenilir bir arkadaş olduğunu gösteren B cümlesi eklenmelidir.",
  uyaran="metin"),
}
O = {
1: P("KG7", [
  ("Write a paragraph (4–5 sentences) about the woman in the picture. Include her appearance, her clothes and her personality.", "This is my grandmother. She is short and she has got grey hair. She is wearing a long skirt, a purple cardigan and glasses. She is kind and patient. She always makes tea for us.", 10, (6, "İçerik (görünüş, giysi, kişilik) 6, dil 2, düzen 2 puandır. Üç içerik ögesinin her biri 2 puan; yalnız içerik ögelerini yazıp dil ve düzeni zayıf olan cevap en çok 6 puan alır.")),
  ("Choose one personality adjective in your paragraph. Write an example that shows it.", "She is patient. She teaches me to cook and never gets angry.", 2, (1, "Sıfatı yazıp örnek davranışı eksik bırakan cevap 1 puan alır."))],
  kok="Defne is visiting her grandmother, and she takes a photo of her for the family album. She wants a short text under the photo."),
2: P("KG15", [
  ("Write your answer to Ayşe in 3 sentences: your size, your favourite colour in the poster and the reason.", "I'm size M. I'd like the green one, please. Green is my favourite colour because it's calm.", 6, (4, "Beden, renk ve nedenin her biri 2 puandır; iki bilgiyi yazan cevap 4 puan alır.")),
  ("Ayşe wants to go to the shop at 9 a.m. Write one sentence to warn her.", "The shop isn't open at nine; it opens at ten.", 2, (1, "\"Don't go at nine\" yazıp açılış saatini belirtmeyen cevap 1 puan alır."))]),
3: Y("KG1", "robot yapan tasarımcıya iki tarif", "Afişten sözcük kopyalama işi; gerekçe istemiyordu",
  "Two students want a robot friend. They write to a designer, and the designer has to draw the robots from these texts:\n\nText A: <i>\"My robot is nice. It is good and beautiful. I love it.\"</i>\nText B: <i>\"My robot is shorter than me. It has got a round head, four thin arms and red shoes. It is very polite.\"</i>",
  [("Write which text helps the designer more. Give two examples from the text.", "Text B, because it says \"a round head\" and \"four thin arms\".", 4, (2, "B metnini seçip yalnız bir örnek yazan cevap 2 puan alır.")),
   ("Improve Text A. Write two new sentences about the robot's body and clothes.", "It has got long legs and a square head. It is wearing a yellow hat.", 4, (2, "Doğru ve ayrıntılı her cümle 2 puandır; \"It is very nice\" gibi genel cümle puan almaz."))]),
4: P("KG9", [
  ("Write notes about your best friend under three headings: appearance, clothes, personality.", "Appearance: short, curly hair. Clothes: jeans, a cap. Personality: funny.", 3, (2, "Doğru doldurulan her başlık 1 puandır; iki başlık 2 puan alır.")),
  ("Use your notes. Write two sentences, and join two notes with \"and\" or \"but\".", "My best friend is short and he has got curly hair. He looks serious, but he is very funny.", 4, (2, "Doğru cümleler yazıp bağlaç kullanmayan cevap 2 puan alır."))]),
5: P("KG8", [
  ("Write one strong side of your paragraph and an example from it.", "I used good adjectives, for example \"generous\" and \"cheerful\".", 3, (1, "Güçlü yönü yazıp paragraftan örnek vermeyen cevap 1 puan alır.")),
  ("Write one goal for your next paragraph and explain why you need it.", "I will use \"because\" more, because I didn't give reasons for my ideas.", 3, (1, "Hedefi yazıp nedenini açıklamayan cevap 1 puan alır."))]),
}
