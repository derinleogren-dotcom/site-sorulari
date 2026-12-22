# İngilizce 8 · E8.2.W1 · düzenli etkinlikler üzerine kısa paragraf yazma
BT = []
BO = []
T = {
2: dict(karar="onar", **sec("C", "I have a busy week, but I also have time for fun.", [
    ("My grandparents live in a small village near Konya.", "Paragrafta geçen bir ayrıntıyı konu cümlesi sanır."),
    ("I always do my homework before I help my mum.", "Yalnız hafta içini anlatan bir cümleyi bütün paragrafa genelleştirir."),
    ("Last weekend I watched a great film at the cinema.", "Geçmişteki tek olayı düzenli etkinlik paragrafının başına koyar.")]),
  ilke="Konu cümlesi paragrafta anlatılan her şeyi kapsar.", veri="Paragraf hafta içindeki işleri ve hafta sonundaki eğlenceyi anlatıyor.", sonuc="İki bölümü de kapsayan cümle C'dir."),
3: dict(karar="onar", **sec("A", "I play table tennis on Mondays and Thursdays.", [
    ("I play table tennis every day after school.", "Dolu iki günü bütün haftaya yayar."),
    ("I play table tennis three times a week.", "Cumartesi günkü sinema biletini de masa tenisi sayar."),
    ("I play table tennis on Saturday afternoons.", "Hafta sonundaki sinema simgesini tenis sanır.")]),
  ilke="Planlayıcıdaki her simge kendi günüyle eşlenir.", veri="Pazartesi ve perşembe masa tenisi, cumartesi sinema bileti var.", sonuc="Doruk pazartesi ve perşembe masa tenisi oynuyor."),
4: dict(karar="onar", celdiriciler={"A": "'Different routines' için fiilin yanlış çekildiğini düşünür; özne çoğuldur.", "C": "'Prefer sleeping' yapısındaki '-ing' ekini hata sanır.", "D": "'We both watch' cümlesinde de '-es' eki gerektiğini düşünür."},
  ilke="Geniş zamanda 'he / she / it' öznesiyle fiil '-s' ya da '-es' alır.", veri="II. cümlede özne 'she', fiil 'get'; oysa aynı cümlede 'goes' doğru çekilmiş.", sonuc="'She get up' yerine 'She gets up' yazılmalıdır."),
5: dict(karar="onar", celdiriciler={"A": "Bisiklet sütununu (4) sıfır diye okur.", "B": "Araba ile yürüme sütunlarını birbirinin yerine koyar.", "D": "Otobüsün en yaygın yol olduğunu varsayar, grafiğe bakmaz."}),
7: dict(karar="onar", celdiriciler={"A": "Paragrafa tanıtım cümlesi yerine sabah etkinliğiyle başlar.", "B": "Okul sonrasını sabah koşusundan önceye koyar.", "C": "'Finally' ile başlayan cümleyi sona bırakmaz."}),
8: dict(karar="onar", celdiriciler={"A": "Konuyu tanıtan ilk cümleyi paragraf dışı sayar.", "B": "Bahçede yardım etmeyi pazar etkinliği saymaz.", "D": "Akşam yemeğini köy konusuyla bağdaştıramaz."},
  ilke="Bir paragraftaki bütün cümleler aynı konuyu anlatmalıdır.", veri="Konu köyde geçen pazar günleri; III. cümle okulun başlama saatini veriyor.", sonuc="Konu dışı cümle III'tür."),
9: dict(karar="onar", **sec("D", "On Saturdays, I usually play chess with my dad.", [
    ("on Saturdays i usualy play chess with my dad.", "Sondaki noktaya bakar; büyük harf, virgül ve yazım yanlışlarını kaçırır."),
    ("On Saturdays I usually play chess with my dad", "Büyük harflere bakar, virgülün ve noktanın eksik olduğunu görmez."),
    ("On saturdays, I usualy play chess with my dad.", "Virgülü görür, küçük yazılan gün adını ve 'usualy' yanlışını kaçırır.")]),
  ilke="Cümle, tahtadaki dört kurala göre tek tek denetlenir.", veri="Büyük harf, 'I' ve gün adı, zaman ifadesinden sonra virgül, doğru yazım ve nokta.", sonuc="Dört kuralın hepsine uyan cümle D'dir."),
10: dict(karar="onar", celdiriciler={"A": "Özne 'Ece' olduğu hâlde fiile '-es' ekini koymaz.", "C": "İki günü 'every day' diye genelleştirir.", "D": "Düzenli bir etkinliği geçmiş zamanla anlatır."},
  ilke="Ece'nin sözleri üçüncü kişiyle ve geniş zamanla aktarılır.", veri="'On Tuesdays and Fridays' haftada iki gündür; özne 'Ece' için 'goes' kullanılır.", sonuc="Boşluklara 'goes' ve 'twice a week' gelir."),
12: dict(karar="onar", celdiriciler={"A": "'Never' zarfını 'is' fiilinden önce kullanır.", "B": "Zarfı cümlenin başına koyar.", "D": "Zarfı 'late' sözcüğünden sonraya bırakır."},
  ilke="Sıklık zarfı 'be' fiilinden sonra, öteki fiillerden önce gelir.", veri="Kayıtta beş günün hepsinde 8.00'den önce geliş ve 0 geç kalma var.", sonuc="Doğru dizim 'is never late' biçimindedir."),
13: dict(karar="onar", **sec("D", "Kaan reads and plays the guitar, but he does no sports.", [
    ("Kaan reads and plays football, but he has no guitar.", "Gitar ile futbol sütunlarını karıştırır."),
    ("Kaan plays the guitar and swims, but he never reads.", "Yüzme sütunundaki çarpıyı, okuma sütunundaki tiki ters okur."),
    ("Kaan does a lot of sports, but he doesn't like music.", "Kaan'ın satırı yerine başka bir satırdaki işaretlere bakar.")]),
  ilke="Özet cümlesi, kişinin satırındaki bütün işaretleri doğru yansıtmalıdır.", veri="Kaan: okuma ✓, gitar ✓, futbol ✗, yüzme ✗.", sonuc="Okuyor, gitar çalıyor, spor yapmıyor."),
14: dict(karar="onar", **sec("C", "I'm tired after matches, but I can't live without basketball.", [
    ("On Mondays, we have maths and science before our training.", "Antrenman sözcüğüne bakar; cümle yeni bir konu (dersler) açıyor."),
    ("Then we train three times a week in the gym after school.", "Paragrafta söylenmiş bilgiyi yineler, konuyu toparlamaz."),
    ("My brother plays volleyball, and he is taller than me.", "Spor konusunun sürdüğünü sanır; yeni bir kişiye geçiliyor.")]),
  ilke="Kapanış cümlesi yeni konu açmaz; anlatılanı bir duygu ya da genel yargıyla toparlar.", veri="Paragraf basketbol takımı, antrenmanlar ve maçları anlatıyor.", sonuc="Basketbolun yazar için önemini söyleyen C uygundur."),
15: dict(karar="onar", **sec("A", "I'd like to join the drama club because I love acting.", [
    ("I'd like to join the drama club, but I'm busy on Wednesdays.", "Kulübün çarşamba toplandığını okur, bunun katılmaya engel olduğunu görmez."),
    ("I'd like to know the day and the place of the drama club.", "Gün ve yerin duyuruda yazdığını fark etmez."),
    ("I'd like you to send me an e-mail about why I should join.", "E-postayı kimin, ne için yazacağını karıştırır.")]),
  ilke="E-posta, duyurunun istediği bilgiyi vermelidir.", veri="Duyuru: 'Send an e-mail to Ms. Arslan and tell us why you want to join.'", sonuc="Katılma isteğini ve nedenini yazan cümle A'dır."),
16: dict(karar="onar", celdiriciler={"A": "'Finally' sözcüğünü ilk olayın başına koyar.", "C": "Uyanmayı 'Then' ile başlatır; ondan önce olay yoktur.", "D": "'First' sözcüğünü son olaya verir."},
  ilke="Sıralama sözcükleri olayların zaman sırasını izler.", veri="6'da uyanma → duş ve kahvaltı → otobüsle okul.", sonuc="First – Then – After that sırası olayları doğru bağlar."),
18: dict(karar="onar", celdiriciler={"A": "Birbirini destekleyen iki bilgiyi zıt sanır.", "B": "Havuza gitmeyi yüzmeyi sevmenin nedeni sanır; neden ile sonuç ters döner.", "C": "'Or' ile iki cümleyi seçenek gibi bağlar."},
  ilke="'So' bir nedenin sonucunu, 'because' nedeni bağlar.", veri="Neden: yüzmeyi sevmesi. Sonuç: her pazar havuza gitmesi.", sonuc="Neden + 'so' + sonuç sırası doğrudur."),
20: dict(karar="onar", **sec("B", "Tuna gets up at seven and walks to school. He usually plays basketball after school. In the evenings, he reads comics.", [
    ("Tuna got up at seven and walked to school yesterday. He played basketball after school. In the evening, he read comics.", "Etkinliklere bakar, yalnız dünü anlatan geçmiş zamanı fark etmez."),
    ("Tuna get up at seven and walk to school. He usually play basketball after school. In the evenings, he read comics.", "İçeriği doğru bulur, fiillerde '-s' ekinin eksik olduğunu görmez."),
    ("Tuna is tall and friendly. He has got short dark hair and brown eyes. He is in class 8/C, and he is a good student.", "Kişiyi tanıtan metni, düzenli etkinlik anlatımı sanır.")]),
  ilke="Aranan paragraf hem düzenli etkinlikleri anlatmalı hem dil bakımından doğru olmalıdır.", veri="B: geniş zaman, 'gets, walks, plays, reads' doğru; sabah, okul sonrası ve akşam var.", sonuc="İki ölçütü birden sağlayan paragraf B'dir."),
1: dict(karar="yenile", kurgu="KG7", baglam_alani="yaşlı komşuyla röportaj notları", neden="OYSS 1 ve E8.2.SP2 ile aynı simgeli zaman şeridi",
  kok="Gül interviewed her 70-year-old neighbour Mr. Ak for the school magazine. Now she is writing a paragraph about his routine with the help of her notes.\n\n**Which sentence can Gül write in her paragraph?**",
  **sec("B", "He swims every morning and goes to the library twice a week.", [
    ("He goes to the library every morning and swims twice a week.", "İki etkinliğin sıklığını birbirinin yerine koyar."),
    ("He swims only in summer and drinks tea at the café in winter.", "'Even in winter' ifadesini 'kışın değil' diye anlar."),
    ("He meets his friends at the library and has tea with them there.", "Arkadaşlarıyla buluştuğu yeri (kafe) kütüphane sanır.")]),
  ilke="Kısa notlar cümleye çevrilirken etkinlik, yer ve sıklık birlikte korunmalıdır.",
  veri="Yüzme: her sabah 6, kışın da. Kütüphane: pazartesi ve çarşamba. Çay: kafede arkadaşlarıyla.", sonuc="Her sabah yüzüyor, haftada iki kez kütüphaneye gidiyor.",
  uyaran="belge", gorsel_islev="Mr. Ak'ın alışkanlıkları yalnız röportaj notundadır.",
  g=lambda y: K8.sayfa(y, "Notes: Mr. Ak (70)", "– swims in the sea, 6 a.m., every day, even in winter\n– tea with friends, Liman Café, 10 a.m.\n– library: Mondays and Wednesdays\n– no TV at home, listens to the radio", tur="not")),
6: dict(karar="yenile", kurgu="KG8", baglam_alani="öğretmenin yazı dönütü", neden="tek sözcüklük bağlaç boşluğu; aynı iş 16 ve 18'de de var", zorluk="orta",
  kok="Sena wrote a paragraph about her cousin Can. Her teacher read it and wrote a comment under it. Sena wants to follow the comment.\n\n**How should Sena rewrite the first two sentences?**",
  **sec("B", "Can gets up at seven, and then he has breakfast.", [
    ("Can has breakfast, and then he gets up at seven.", "Zaman sözcüğünü ekler ama olayların sırasını değiştirir."),
    ("Can gets up at seven, but he has breakfast.", "Cümleleri bağlar; 'but' zaman değil zıtlık bildirir."),
    ("Can gets up at seven. Can also has breakfast.", "Cümleleri birleştirmez, yalnız bir sözcük ekler.")]),
  ilke="Öğretmenin iki isteği birlikte yerine getirilir: zaman sözcüğüyle birleştir, sırayı değiştirme.",
  veri="Olay sırası: kalkma → kahvaltı. Zaman bağlayan söz: 'and then'.", sonuc="İki isteğe de uyan cümle B'dir.",
  uyaran="belge", gorsel_islev="Paragraf ve öğretmenin isteği yalnız kâğıttadır.",
  g=lambda y: K8.kartlar(y, [("Sena's paragraph", "ikon:kalem", "Can gets up at seven. He has breakfast. He goes to school by bike. He plays chess after school."), ("Teacher's comment", "ikon:silgi_kalem", "Good work! Join the first two sentences with a time word. Don't change the order of the actions.")], sutun=2, etiket=False, boy=38)),
11: dict(karar="yenile", kurgu="KG18", baglam_alani="konu cümlesini destekleyen ayrıntı", neden="resimdeki mutfağı söylemek tek adımdı", gorsel=None, uyaran="metin", zorluk="orta",
  kok="Yusuf is writing about his older brother. His paragraph starts with this topic sentence: \"My brother is a very tidy teenager.\" The next sentence must give an example that supports it.\n\n**Which sentence should Yusuf write next?**",
  **sec("A", "He puts his clothes away before he goes to bed.", [
    ("He wears a clean blue jacket to school every day.", "'Clean' sözcüğünü tertipli olmakla karıştırır; cümle giysiyi anlatıyor."),
    ("He plays computer games before he goes to bed.", "Düzenli bir etkinlik bulur, bunun tertiple ilgisi olmadığını atlar."),
    ("He often leaves his books on the kitchen table.", "Eşyayla ilgili cümleyi seçer; bu, tertipli olmanın tersini gösterir.")]),
  ilke="Destekleyici cümle, konu cümlesindeki özelliği bir davranışla kanıtlar.",
  veri="'Tidy' tertipli demektir; giysileri yerine koymak bunu gösterir.", sonuc="Konu cümlesini destekleyen örnek A'dır."),
17: dict(karar="yenile", kurgu="KG8", baglam_alani="gençlik sitesine yazı gönderme kuralları", neden="E8.2.SP2'deki 'aynı saat, iki gün' fotoğraflarının aynısı", secenek_sutun=None,
  kok="A website for teenagers publishes short texts from its readers. Bade reads the rules on the website before she sends her text.\n\n**Which text follows all of the rules?**",
  **sec("C", "I bake bread with my grandma every Sunday. The kitchen smells great! Do you like baking, too?", [
    ("I play tennis every Saturday. Do you want to play with me? I live at 5 Çınar Street, Flat 2.", "Düzenli etkinlik ve soruyu bulur, adres yazma yasağını kaçırır."),
    ("I went to Rize last summer with my family. The tea gardens were amazing! Have you been there?", "Sondaki soruya bakar, her hafta yapılan bir etkinlik olmadığını atlar."),
    ("I walk the dogs at the shelter every Friday. They are always happy to see me. I love that place!", "Etkinlik uygundur ama metin okurlara soruyla bitmiyor.")]),
  ilke="Metin üç kurala birden uymalıdır: haftalık etkinlik, kişisel bilgi yok, sonda soru.",
  veri="C: 'every Sunday', adres ya da telefon yok, 'Do you like baking, too?' ile bitiyor.", sonuc="Bütün kurallara uyan metin C'dir.",
  uyaran="belge", gorsel_islev="Yazı kuralları yalnız sitedeki kutulardadır.",
  g=lambda y: K8.akis(y, ["Write about something that you do every week.", "Don't write your address or your phone number.", "Finish your text with a question to the readers."], baslik="TeenPage: How to send us your text", renk="mor")),
19: dict(karar="yenile", kurgu="KG7", baglam_alani="bir haftalık yatış saatleri", neden="gönderideki 'park, bisiklet' sözlerini eşlemek tek adımdı", zorluk="orta",
  kok="Selim wrote down when he went to bed last week. He says, \"All my weeks are like this one.\" Now he is writing a sentence about his bedtime for a health project.\n\n**Which sentence should Selim write?**",
  **sec("A", "I usually go to bed at ten, but I stay up late at weekends.", [
    ("I always go to bed at ten, and I never stay up late.", "Hafta içi satırlarını bütün haftaya genelleştirir."),
    ("I usually stay up late, but I go to bed at ten at weekends.", "Hafta içi ile hafta sonunu birbirinin yerine koyar."),
    ("I hardly ever go to bed at ten, and I often stay up late.", "Geç yatılan iki günü çoğunluk sanır.")]),
  ilke="Kayıttaki sayılar sıklık zarfına ve genel bir cümleye çevrilir.",
  veri="Yedi günün beşinde 22.00; cuma ve cumartesi 23.30 ile 24.00.", sonuc="Genellikle onda yatıyor, hafta sonu geç yatıyor.",
  uyaran="tablo", gorsel_islev="Yatış saatleri yalnız kayıttadır.",
  g=lambda y: K8.tablo(y, "Selim's bedtime", ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], [["10 p.m.", "10 p.m.", "10 p.m.", "10 p.m.", "10 p.m.", "11.30 p.m.", "midnight"]], ilk_gen=0.143, renk="mavi", H=360, boy=36)),
}
O = {
1: dict(karar="yenile", kurgu="KG7", baglam_alani="okul radyosu sunucusunun cuma günü", neden="E8.2.SP2 ile aynı simgeli zaman şeridi",
  kok="The school website has a page called \"People at our school\". This week, it is about Ada, and you are going to write the paragraph. Here is Ada's information card.",
  parts=[
  ("Write a paragraph of FOUR sentences about Ada's Fridays. Use the times on the card.", "On Fridays, Ada comes to school at quarter past seven and chooses the songs. She reads the news at eight. At half past twelve, she has lunch with her team. She has a piano lesson at four.", 6, (3, "Dört etkinliği yazıp saatleri kullanmayan ya da fiillerin hepsinde \"-s\" ekini unutan cevap 3 puan alır.")),
  ("Write a concluding sentence for your paragraph. Explain what kind of person Ada is.", "Ada is a hard-working girl who loves her radio programme.", 2, (1, "Yalnız bir sıfat (\"hard-working\") yazan cevap 1 puan alır.")),
  ("Write ONE question to Ada. The answer mustn't be on the card.", "What kind of music do you play on the radio?", 2, (1, "Yanıtı kartta bulunan bir soru yazan cevap 1 puan alır."))],
  uyaran="belge", gorsel_islev="Ada'nın cuma günü yalnız bilgi kartındadır.",
  g=lambda y: K8.tablo(y, "ADA, 14 · School Radio · Fridays", ["Time", "Activity"], [["7.15 a.m.", "come to school, choose the songs"], ["8.00 a.m.", "read the school news"], ["12.30 p.m.", "have lunch with the radio team"], ["4.00 p.m.", "have a piano lesson"]], ilk_gen=0.26, renk="mor", H=760)),
2: dict(karar="onar", kurgu="KG15", kok="A new notice is on the board in the art room. You want to join the club, so you are writing an e-mail to Mr. Kaya.", parts=[
  ("Write TWO sentences. Say who you are and why you want to join the club.", "My name is Ada, and I'm in 8/B. I want to join because I love taking photos.", 3, (2, "Kendini tanıtıp neden yazmayan ya da yalnız nedenini yazan cevap 2 puan alır.")),
  ("Say if you can come on the day of the club. Use the information in the notice.", "I'm free on Thursdays, so I can come at half past three.", 2, (1, "Gelebileceğini yazıp duyurudaki gün ya da saati kullanmayan cevap 1 puan alır.")),
  ("Ask Mr. Kaya ONE polite question about the club. The answer mustn't be in the notice.", "Could you tell me if I need my own camera?", 2, (1, "Uygun bir şeyi kibar kalıp kullanmadan soran ya da duyuruda yazan bir bilgiyi soran cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG7", parts=[
  ("Write a paragraph about Nisa (at least FIVE sentences). Use all of the notes.", "Nisa is fourteen, and she lives in Bursa. She gets up at quarter to seven. She goes to school by bus. She plays volleyball twice a week after school. In the evenings, she does her homework and reads.", 6, (3, "Notların en az üçünü doğru cümleye çeviren cevap 3 puan; beş cümlede de \"-s\" ekini unutan cevap en çok 4 puan alır.")),
  ("Write a topic sentence for your paragraph. It must tell what Nisa's days are like.", "Nisa has busy but enjoyable days.", 2, (1, "Notlardan yalnız bir ayrıntıyı (\"She likes volleyball\") yazan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG7", parts=[
  ("Write FOUR sentences about Ata's week. Use \"always\", \"usually\", \"sometimes\" and \"never\".", "Ata always brushes his teeth. He usually reads. He sometimes cooks. He never plays computer games.", 4, (2, "İki etkinliğin zarfını grafiğe uygun seçen cevap 2, üç etkinlik için 3 puan alır.")),
  ("Ata writes, \"I hardly ever read.\" Decide if this sentence is correct. Use the graph.", "It isn't correct, because he reads on five days of the week.", 3, (1, "\"It isn't correct\" yazıp gün sayısını kullanmayan cevap 1 puan alır.")),
  ("Compare your week with Ata's week in ONE sentence. Use \"but\".", "Ata never plays computer games, but I play them at weekends.", 2, (1, "Yalnız kendi haftasını yazan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG7", parts=[
  ("Write your answer: a paragraph of 5–6 sentences. Include a topic sentence, at least THREE activities with times, and a concluding sentence.", "Saturdays are my favourite days. I get up at nine and have a big breakfast. At eleven, I go to my English course. In the afternoon, I play basketball with my friends. In the evening, I watch a film with my family. I love Saturdays!", 8, (4, "Konu cümlesi 2, üç etkinlik ve saatleri 3, kapanış cümlesi 1, dil doğruluğu 2 puandır. Yalnız etkinlikleri sıralayan cevap en çok 4 puan alır.")),
  ("A reader comments, \"Your Saturdays are boring!\" Write a polite answer with ONE reason.", "I don't think so. I enjoy my Saturdays because I spend time with my friends.", 2, (1, "Yalnız \"I don't agree\" yazıp neden göstermeyen cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
T[3].update(gorsel_islev="Hangi gün ne yapıldığı yalnız planlayıcıdadır.", uyaran="tablo",
  g=lambda y: K8.tablo(y, "Doruk's planner · this week", ["", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [["afternoon", "ikon:masa_tenisi_raket", "", "", "ikon:masa_tenisi_raket", "", "ikon:bilet_bos", ""]], ilk_gen=0.19, H=480))
T[11].update(**sec("A", "He puts his clothes away before he goes to bed.", [
    ("He puts on a warm jacket before he goes to school.", "'Put' fiilini görünce giysiyi toplamak sanır; cümle giyinmeyi anlatıyor."),
    ("He plays computer games before he goes to bed.", "Düzenli bir etkinlik bulur, bunun tertiple ilgisi olmadığını atlar."),
    ("He often leaves his books on the kitchen table.", "Eşyayla ilgili cümleyi seçer; bu, tertipli olmanın tersini gösterir.")]))
